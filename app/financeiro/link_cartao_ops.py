"""Link de cartão da venda (feature 382, Entrega 2): gerar, cancelar, efetivar e reconhecer o repasse.

O link nasce na InfinitePay pelo valor que a Manto quer receber; a taxa do parcelamento é da cliente
(``assured_installments: 0``) e é somada pela operadora no checkout. Vale por um pagamento e vence em
7 dias ou na véspera do evento. Pertence ao **principal** da venda.

Regras que este módulo guarda (``specs/382-cotacao-e-link-de-cartao/research.md``, R9 a R19):

* **Nenhuma chamada à operadora dentro de trava de linha.** ``gerar`` valida, chama, e só então trava
  o grupo, valida de novo e grava. Se a segunda validação recusar, o link criado na operadora fica
  sem dono — ninguém o viu, ninguém paga.
* **O aviso é gatilho; a reconsulta é a prova.** ``efetivar`` só é chamada com o resultado de
  ``payment_check`` dizendo "pago" (o ramo do link em ``virtuais_ops.processar_aviso``).
* **Pagamento provado nunca é descartado.** Link cancelado ou vencido que recebe pagamento lança na
  venda e ganha ``pendencia``; em evento cancelado o "Sistema" não lança (regra da 306), então o link
  fica pago, sem lançamento, e o Financeiro é avisado.
* **Idempotência por restrição de banco**: ``transaction_nsu`` e ``pagamento_id`` únicos, sob a trava
  do grupo e da linha do link.
* **A chave de API não sai daqui**: lida da configuração do processo a cada chamada e passada ao
  cliente da operadora por parâmetro; nunca vai a JSON, log ou banco.

Sem ``flask.request``: as rotas ficam em ``app/api/link_cartao_write.py``.
"""

from __future__ import annotations

import logging
import secrets
from datetime import date, datetime, time, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from itertools import combinations
from typing import Any

from flask import current_app
from sqlalchemy import or_

from app import db
from app.constants import (
    CODIGO_ESTADO_MUDOU,
    CODIGO_EVENTO_CANCELADO,
    CODIGO_LINK_ABERTO,
    CODIGO_LINK_INDISPONIVEL,
    CODIGO_LINK_TRAVADO,
    CODIGO_OPERADORA_INDISPONIVEL,
    CODIGO_OPERADORA_RECUSOU,
    EVENT_PAYMENT_ORIGEM_LINK_CARTAO,
    FOLGA_COBRANCA,
    LINK_CARTAO_AGUARDANDO,
    LINK_CARTAO_CANCELADO,
    LINK_CARTAO_ENTIDADE,
    LINK_CARTAO_PAGO,
    LINK_CARTAO_PENDENCIA_ACIMA,
    LINK_CARTAO_PENDENCIA_APOS_CANCELAR,
    LINK_CARTAO_PENDENCIA_APOS_VENCER,
    LINK_CARTAO_PENDENCIA_EVENTO_CANCELADO,
    LINK_CARTAO_PREFIXO_NSU,
    LINK_CARTAO_REPASSE_DIAS,
    LINK_CARTAO_REPASSE_FOLGA,
    LINK_CARTAO_REPASSE_MAX_LINKS,
    LINK_CARTAO_REPASSE_SOBRA_POR_PARCELA,
    LINK_CARTAO_VALIDADE_DIAS,
    LINK_CARTAO_VALOR_MINIMO,
    LINK_CARTAO_VENCIDO,
    VIRTUAL_AVISO_DIVERGENTE,
    VIRTUAL_AVISO_DUPLICADO,
    VIRTUAL_AVISO_EFETIVADO,
    now_sp,
)
from app.models import (
    CalendarEvent,
    ContaRecebimento,
    EventLog,
    LinkCartao,
    PixRecebido,
    SiteSetting,
    User,
)
from app.money import format_brl

logger = logging.getLogger(__name__)

_CENTAVO = Decimal("0.01")
_ZERO = Decimal("0.00")
#: Fuso de São Paulo no formato que a operadora pede em `valid_until` (o país não tem horário de verão).
_FUSO_SP = "-03:00"
#: Sem o número de parcelas (resposta incompleta), a faixa do repasse supõe o máximo.
_PARCELAS_MAXIMAS = 12
#: Link que venceria em menos de uma hora ganha mais um dia: a cliente precisa de tempo para pagar.
_VALIDADE_MINIMA = timedelta(hours=1)

_TEXTO_DA_PENDENCIA = {
    LINK_CARTAO_PENDENCIA_APOS_CANCELAR: "pago depois de o link ser cancelado",
    LINK_CARTAO_PENDENCIA_APOS_VENCER: "pago depois de o link vencer",
    LINK_CARTAO_PENDENCIA_EVENTO_CANCELADO: "pago com o evento cancelado; o valor não foi lançado na venda",
    LINK_CARTAO_PENDENCIA_ACIMA: "pago acima do que faltava da venda",
}


class LinkCartaoErro(Exception):
    """Recusa de negócio do link de cartão (vira ``json_error`` na rota).

    Args:
        mensagem: a frase da recusa, pronta para a tela.
        status: 400 (forma, com ``fields``), 404, 409 (estado, com ``codigo``), 502 ou 503 (operadora).
        codigo: um ``CODIGO_*`` de ``app.constants``, para a tela agir.
        fields: campos recusados (``{"valor": "…"}``).
        **extras: chaves a mais do envelope (``link`` no 409 ``link_aberto``).
    """

    def __init__(
        self,
        mensagem: str,
        *,
        status: int = 409,
        codigo: str | None = None,
        fields: dict[str, str] | None = None,
        **extras: Any,
    ) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status
        self.codigo = codigo
        self.fields = fields
        self.extras = extras


def _brl(valor: Decimal | None) -> str:
    return format_brl(valor or _ZERO, prefix=True)


# ── configuração do processo ───────────────────────────────────────────────────────────────────
def _config() -> dict[str, Any]:
    """Chave, trava, InfiniteTag e endereço do aviso, lidos a cada chamada.

    A chave e a trava vêm do ambiente (``INFINITEPAY_API_KEY``, ``INFINITEPAY_SUPPRESS_CALLS`` —
    chave de trava ausente = travado). A InfiniteTag e o segredo do aviso são os da loja
    (``SiteSetting``): o link da venda usa a mesma caixa de avisos (feature 340).
    """
    settings = db.session.get(SiteSetting, 1)
    base = (
        current_app.config.get("INFINITEPAY_AVISO_BASE_URL")
        or current_app.config.get("PUBLIC_BASE_URL")
        or ""
    ).rstrip("/")
    return {
        "api_key": current_app.config.get("INFINITEPAY_API_KEY") or None,
        "travada": bool(current_app.config.get("INFINITEPAY_SUPPRESS_CALLS", True)),
        "handle": (settings.infinitepay_handle or "") if settings else "",
        "segredo": (settings.infinitepay_webhook_token or "") if settings else "",
        "base_aviso": base,
    }


def disponivel() -> bool:
    """Há chave de API, InfiniteTag e segredo do aviso (FR-031). Sem os três, o botão não existe."""
    cfg = _config()
    return bool(cfg["api_key"] and cfg["handle"] and cfg["segredo"] and cfg["base_aviso"])


# ── regras puras ───────────────────────────────────────────────────────────────────────────────
def ler_valor(bruto: Any) -> Decimal | None:
    """O valor do corpo da requisição em ``Decimal`` de reais, ao centavo; ``None`` se ilegível."""
    if bruto is None or isinstance(bruto, bool):
        return None
    try:
        valor = Decimal(str(bruto).strip().replace(",", "."))
    except (InvalidOperation, ValueError):
        return None
    if not valor.is_finite():
        return None
    return valor.quantize(_CENTAVO, rounding=ROUND_HALF_UP)


def validade(data_do_evento: date | None, agora: datetime) -> datetime:
    """Até quando o link vale: 7 dias ou a véspera do evento, o que vier primeiro, às 23h59.

    Evento hoje ou no passado: vale até o fim de hoje. Menos de uma hora de validade vira o fim do
    dia seguinte — a operadora exige data no futuro e a cliente precisa de tempo para pagar.
    """
    limite = agora.date() + timedelta(days=LINK_CARTAO_VALIDADE_DIAS)
    if data_do_evento is not None:
        limite = min(limite, data_do_evento - timedelta(days=1))
    limite = max(limite, agora.date())
    fim = datetime.combine(limite, time(23, 59))
    if fim - agora < _VALIDADE_MINIMA:
        fim += timedelta(days=1)
    return fim


def situacao_na_leitura(link: LinkCartao, agora: datetime) -> str:
    """A situação que a tela mostra: "vencido" é "aguardando" com a validade no passado."""
    if link.situacao == LINK_CARTAO_AGUARDANDO and link.valido_ate < agora:
        return LINK_CARTAO_VENCIDO
    return link.situacao


def mensagem(link: LinkCartao) -> str:
    """O texto que a equipe copia para o WhatsApp, com o link (tom de conversa — constituição XV)."""
    return (
        "Oi! Segue o link para o pagamento no cartão de crédito:\n"
        f"{link.payment_url}\n\n"
        f"Valor: {_brl(link.valor)}. As opções de parcelamento, com o valor de cada parcela, "
        "aparecem na página do pagamento.\n"
        f"O link vale até {link.valido_ate:%d/%m/%Y}."
    )


def _falta(venda: Any) -> Decimal:
    """O que falta da venda, pela conta da cobrança; zero quando não há o que cobrar."""
    if venda.motivo_fora or venda.cortesia or venda.sem_valor or venda.quitada:
        return _ZERO
    return max(venda.saldo or _ZERO, _ZERO)


def _descricao(data_do_evento: date | None) -> str:
    """O texto do item no checkout. Sem nome de cliente nem de criança: é página de terceiro."""
    if data_do_evento is None:
        return "Manto Produções - evento"
    return f"Manto Produções - evento de {data_do_evento:%d/%m/%Y}"


# ── histórico e sino ───────────────────────────────────────────────────────────────────────────
def _log(event_id: int, texto: str, usuario: User | None) -> None:
    if usuario is None:
        nome, papel = "Sistema (link de cartão)", "Sistema"
    else:
        nome = usuario.name
        papel = ", ".join(r.name for r in usuario.roles)[:60] or None
    db.session.add(
        EventLog(event_id=event_id, actor_name=nome[:100], actor_role=papel, message=texto[:500])
    )


def _parcelas_texto(link: LinkCartao) -> str:
    if link.forma == "pix":
        return " por Pix"
    return f" em {link.parcelas}x" if link.parcelas else ""


def _avisar_pago(link: LinkCartao, evento: CalendarEvent) -> None:
    from app.notificacoes import notificacoes_ops as notif

    notif.emitir(
        notif.KIND_CARTAO_LINK_PAGO,
        title=f"Cartão pago: {_brl(link.valor)}{_parcelas_texto(link)} — {evento.title or 'evento'}",
        body="Pagamento confirmado na InfinitePay pelo link de cartão.",
        link_path=f"/events/{evento.id}",
        entidade=(LINK_CARTAO_ENTIDADE, link.id),
        dedupe_key=f"{notif.KIND_CARTAO_LINK_PAGO}:{link.id}",
    )


def _avisar_a_conferir(link: LinkCartao, evento: CalendarEvent, motivo: str, marcador: str) -> None:
    from app.notificacoes import notificacoes_ops as notif

    notif.emitir(
        notif.KIND_CARTAO_LINK_A_CONFERIR,
        title=f"Link de cartão de {_brl(link.valor)} para conferir — {evento.title or 'evento'}",
        body=f"{motivo[:1].upper()}{motivo[1:]}. Confira na InfinitePay e na venda.",
        link_path=f"/events/{evento.id}",
        entidade=(LINK_CARTAO_ENTIDADE, link.id),
        dedupe_key=f"{notif.KIND_CARTAO_LINK_A_CONFERIR}:{link.id}:{marcador}",
        severity="urgent",
    )


# ── gerar ──────────────────────────────────────────────────────────────────────────────────────
def _venda(event: CalendarEvent) -> Any:
    from app.financeiro import cobranca_ops

    return cobranca_ops.resumo_da_venda_do_evento(event)


def _abertos(principal_id: int, agora: datetime) -> list[LinkCartao]:
    return (
        LinkCartao.query.filter(
            LinkCartao.event_id == principal_id,
            LinkCartao.situacao == LINK_CARTAO_AGUARDANDO,
            LinkCartao.valido_ate >= agora,
        )
        .order_by(LinkCartao.id)
        .all()
    )


def _validar(event: CalendarEvent, valor: Decimal | None) -> Any:
    """As recusas de ``gerar``, na mesma ordem antes e depois da trava. Devolve o resumo da venda."""
    venda = _venda(event)
    if event.is_cancelled or venda.principal.is_cancelled:
        raise LinkCartaoErro(
            "Evento cancelado: não é possível gerar link de cartão.",
            status=409,
            codigo=CODIGO_EVENTO_CANCELADO,
        )
    if valor is None or valor <= 0:
        raise LinkCartaoErro(
            "Informe o valor do link.",
            status=400,
            fields={"valor": "Informe um valor maior que zero."},
        )
    if valor < LINK_CARTAO_VALOR_MINIMO:
        raise LinkCartaoErro(
            "Revise o valor do link.",
            status=400,
            fields={"valor": f"O valor mínimo do link é {_brl(LINK_CARTAO_VALOR_MINIMO)}."},
        )
    falta = _falta(venda)
    if falta <= 0:
        raise LinkCartaoErro(
            "Revise o valor do link.",
            status=400,
            fields={"valor": "Esta venda não tem valor a receber."},
        )
    if valor > falta:
        raise LinkCartaoErro(
            "Revise o valor do link.",
            status=400,
            fields={"valor": f"O valor passa do que falta desta venda ({_brl(falta)})."},
        )
    return venda


def _recusa_de_link_aberto(aberto: LinkCartao) -> LinkCartaoErro:
    return LinkCartaoErro(
        "Esta venda já tem um link de cartão aguardando pagamento.",
        status=409,
        codigo=CODIGO_LINK_ABERTO,
        link={
            "id": aberto.id,
            "valor": float(aberto.valor),
            "valido_ate": aberto.valido_ate.isoformat(timespec="seconds"),
        },
    )


def _da_mesma_chave(chave: str | None, principal_id: int) -> LinkCartao | None:
    if not chave:
        return None
    existente = LinkCartao.query.filter_by(chave=chave).first()
    if existente is not None and existente.event_id != principal_id:
        raise LinkCartaoErro("Não foi possível gerar o link. Recarregue a página.", status=400)
    return existente


def _criar_na_operadora(
    cfg: dict[str, Any], *, order_nsu: str, valor: Decimal, valido_ate: datetime, descricao: str
) -> str:
    """Cria o link na InfinitePay e devolve o endereço. Toda falha vira ``LinkCartaoErro``."""
    from app.integracoes import infinitepay_client as ipc

    try:
        resposta = ipc.criar_link_pagamento(
            handle=cfg["handle"],
            order_nsu=order_nsu,
            total=valor,
            description=descricao,
            webhook_url=f"{cfg['base_aviso']}/api/webhooks/infinitepay/{cfg['segredo']}",
            travada=cfg["travada"],
            api_key=cfg["api_key"],
            valid_until=valido_ate.isoformat(timespec="seconds") + _FUSO_SP,
            parcelas_por_conta_do_vendedor=0,
        )
    except ipc.InfinitePayTravada as exc:
        raise LinkCartaoErro(
            "Nesta cópia de teste o link não é criado na InfinitePay.",
            status=503,
            codigo=CODIGO_LINK_TRAVADO,
        ) from exc
    except ipc.InfinitePayRecusou as exc:
        logger.warning("[link-cartao] a operadora recusou o link: %s (%s)", exc.code, exc.status)
        raise LinkCartaoErro(
            "A InfinitePay recusou a criação do link. Tente novamente; se continuar, avise o Superadmin.",
            status=502,
            codigo=CODIGO_OPERADORA_RECUSOU,
        ) from exc
    except ipc.InfinitePayError as exc:
        raise LinkCartaoErro(
            "Não foi possível falar com a InfinitePay. Tente novamente.",
            status=503,
            codigo=CODIGO_OPERADORA_INDISPONIVEL,
        ) from exc
    return resposta["payment_url"]


def gerar(
    event: CalendarEvent,
    *,
    valor: Decimal | None,
    usuario: User,
    chave: str | None = None,
    confirmar_outro: bool = False,
) -> tuple[LinkCartao, bool]:
    """Gera o link de cartão da venda de ``event``. Não faz commit.

    Ordem (research R12): valida sem trava → chama a operadora → trava o grupo → valida de novo →
    grava. Com ``confirmar_outro``, os links que estavam aguardando são cancelados na mesma transação
    do novo — nunca antes de a operadora responder.

    Args:
        event: o evento aberto na tela; o link pertence ao principal da venda.
        valor: o que a Manto quer receber (a taxa é somada pela operadora, por conta da cliente).
        usuario: quem gerou.
        chave: uma por abertura do diálogo; a mesma chave devolve o mesmo link (dois toques).
        confirmar_outro: a pessoa já viu o aviso de link aberto e quer trocar pelo novo.

    Returns:
        ``(link, criado)`` — ``criado`` é falso quando a chave já tinha gerado o link.

    Raises:
        LinkCartaoErro: as recusas do contrato (`contracts/api-382.md`).
        CancelValidationError: 409 `grupo_mudou`, da trava do grupo.
    """
    from app.calendar.cancel_ops import travar_grupo
    from app.financeiro.cobranca_ops import principal_da_venda

    cfg = _config()
    if not (cfg["api_key"] and cfg["handle"] and cfg["segredo"] and cfg["base_aviso"]):
        raise LinkCartaoErro(
            "Não é possível gerar o link: a chave da InfinitePay não está configurada.",
            status=409,
            codigo=CODIGO_LINK_INDISPONIVEL,
        )
    chave = (chave or "").strip()[:40] or None
    principal = principal_da_venda(event)
    principal_id = principal.id
    existente = _da_mesma_chave(chave, principal_id)
    if existente is not None:
        return existente, False

    agora = now_sp()
    venda = _validar(event, valor)
    abertos = _abertos(principal_id, agora)
    if abertos and not confirmar_outro:
        raise _recusa_de_link_aberto(abertos[-1])

    order_nsu = f"{LINK_CARTAO_PREFIXO_NSU}{principal_id}-{secrets.token_hex(6)}"
    valido_ate = validade(venda.data_do_grupo, agora)
    payment_url = _criar_na_operadora(
        cfg,
        order_nsu=order_nsu,
        valor=valor,
        valido_ate=valido_ate,
        descricao=_descricao(venda.data_do_grupo),
    )

    # Daqui em diante, sob a trava do grupo: o que foi lido antes pode ter mudado.
    travar_grupo(event)
    existente = _da_mesma_chave(chave, principal_id)
    if existente is not None:
        return existente, False
    _validar(event, valor)
    agora = now_sp()
    abertos = _abertos(principal_id, agora)
    if abertos and not confirmar_outro:
        raise _recusa_de_link_aberto(abertos[-1])
    for aberto in abertos:
        _cancelar_linha(aberto, usuario, agora, motivo="trocado por um link novo")

    link = LinkCartao(
        event_id=principal_id,
        order_nsu=order_nsu,
        chave=chave,
        valor=valor,
        situacao=LINK_CARTAO_AGUARDANDO,
        payment_url=payment_url,
        valido_ate=valido_ate,
        criado_em=agora,
        criado_por_id=usuario.id,
    )
    db.session.add(link)
    db.session.flush()
    _log(
        principal_id,
        f"Gerou link de cartão de {_brl(valor)}, válido até {valido_ate:%d/%m/%Y}",
        usuario,
    )
    return link, True


# ── cancelar ───────────────────────────────────────────────────────────────────────────────────
def _cancelar_linha(link: LinkCartao, usuario: User, agora: datetime, *, motivo: str = "") -> None:
    link.situacao = LINK_CARTAO_CANCELADO
    link.cancelado_em = agora
    link.cancelado_por_id = usuario.id
    sufixo = f" ({motivo})" if motivo else ""
    _log(link.event_id, f"Cancelou o link de cartão de {_brl(link.valor)}{sufixo}", usuario)


def _travar_link(link_id: int) -> LinkCartao | None:
    return LinkCartao.query.filter_by(id=link_id).with_for_update().populate_existing().first()


def cancelar(link_id: int, *, usuario: User) -> LinkCartao:
    """Cancela um link aguardando. Não faz commit.

    A operadora não oferece cancelamento: o link segue pagável lá até vencer. Se a cliente pagar, o
    pagamento entra com a pendência ``pago_apos_cancelar`` (``efetivar``).

    Raises:
        LinkCartaoErro: 404 se não existe; 409 ``estado_mudou`` se não está mais aguardando.
    """
    from app.calendar.cancel_ops import travar_grupo

    link = db.session.get(LinkCartao, link_id)
    if link is None:
        raise LinkCartaoErro("Link não encontrado.", status=404)
    travar_grupo(link.event)
    link = _travar_link(link_id)
    if link is None or link.situacao != LINK_CARTAO_AGUARDANDO:
        raise LinkCartaoErro(
            "Este link mudou agora. Recarregue a página.", status=409, codigo=CODIGO_ESTADO_MUDOU
        )
    _cancelar_linha(link, usuario, now_sp())
    return link


# ── leitura (detalhe do evento) ────────────────────────────────────────────────────────────────
def _item(link: LinkCartao, agora: datetime, pode_cancelar: bool) -> dict[str, Any]:
    situacao = situacao_na_leitura(link, agora)
    aberto = situacao == LINK_CARTAO_AGUARDANDO
    pendencia = link.pendencia
    return {
        "id": link.id,
        "valor": float(link.valor),
        "situacao": situacao,
        # O endereço só serve enquanto o link aguarda: cancelado, vencido ou pago não se reenvia.
        "url": link.payment_url if aberto else None,
        "mensagem": mensagem(link) if aberto else None,
        "criado_em": link.criado_em.isoformat(timespec="seconds"),
        "criado_por": link.criado_por.name if link.criado_por is not None else None,
        "valido_ate": link.valido_ate.isoformat(timespec="seconds"),
        "pago_em": link.pago_em.isoformat(timespec="seconds") if link.pago_em else None,
        "valor_pago": float(link.valor_pago) if link.valor_pago is not None else None,
        "parcelas": link.parcelas,
        "forma": link.forma,
        "recibo_url": link.receipt_url,
        "pagamento_id": link.pagamento_id,
        "pendencia": pendencia,
        "pendencia_texto": _TEXTO_DA_PENDENCIA.get(pendencia) if pendencia else None,
        "pode_cancelar": bool(aberto and pode_cancelar),
    }


def serializar_do_evento(event: CalendarEvent, venda: Any, *, pode_lancar: bool) -> dict[str, Any]:
    """O bloco ``links_cartao`` do detalhe do evento (contrato em `contracts/api-382.md`).

    Args:
        event: o evento aberto.
        venda: o ``VendaResumo`` do evento (o mesmo da cobrança).
        pode_lancar: ``flags.can_edit_pagamentos`` — o gate de inserir comprovante.
    """
    agora = now_sp()
    principal = venda.principal
    links = LinkCartao.query.filter_by(event_id=principal.id).order_by(LinkCartao.id.desc()).all()
    ligado = disponivel()
    falta = _falta(venda)
    vivo = not event.is_cancelled and not principal.is_cancelled
    return {
        "disponivel": ligado,
        "pode_gerar": bool(ligado and pode_lancar and vivo and falta >= LINK_CARTAO_VALOR_MINIMO),
        "falta": float(falta),
        "valido_ate_sugerido": validade(venda.data_do_grupo, agora).isoformat(timespec="seconds"),
        "items": [_item(link, agora, pode_lancar) for link in links],
    }


def dos_pagamentos(ids: list[int]) -> dict[int, dict[str, Any]]:
    """O link que originou cada lançamento, para a tela dizer "cartão pelo link, 6x" e abrir o recibo."""
    if not ids:
        return {}
    links = LinkCartao.query.filter(LinkCartao.pagamento_id.in_(ids)).all()
    return {
        link.pagamento_id: {
            "id": link.id,
            "parcelas": link.parcelas,
            "forma": link.forma,
            "recibo_url": link.receipt_url,
            "valor_pago": float(link.valor_pago) if link.valor_pago is not None else None,
            # A hora do pagamento em São Paulo (o `created_at` do lançamento é UTC).
            "pago_em": link.pago_em.isoformat(timespec="seconds") if link.pago_em else None,
        }
        for link in links
    }


# ── efetivar (chamada pelo aviso, depois da reconsulta) ────────────────────────────────────────
def por_order_nsu(order_nsu: str | None) -> LinkCartao | None:
    """O link cujo identificador voltou no aviso da operadora, ou ``None`` (não é link de venda)."""
    if not order_nsu or not order_nsu.startswith(LINK_CARTAO_PREFIXO_NSU):
        return None
    return LinkCartao.query.filter_by(order_nsu=order_nsu).first()


def _conta_infinitepay_id() -> int | None:
    conta = (
        ContaRecebimento.query.filter_by(banco="infinitepay").order_by(ContaRecebimento.id).first()
    )
    return conta.id if conta is not None else None


def _inteiro(valor: Any) -> int | None:
    try:
        return int(valor) if valor is not None else None
    except (TypeError, ValueError):
        return None


def efetivar(link_id: int, consulta: dict, identificadores: dict[str, Any]) -> str:
    """Lança na venda o pagamento que a operadora provou. **Faz commit.**

    Chamada só com a reconsulta (``payment_check``) em mãos; o corpo do aviso não decide nada. Trava
    o grupo e depois a linha do link, e relê a situação sob a trava: o mesmo pagamento processado
    duas vezes devolve ``duplicado`` sem lançar.

    Args:
        link_id: o link do aviso.
        consulta: o retorno de ``infinitepay_client.consultar_pagamento`` (valores em reais).
        identificadores: ``transaction_nsu``, ``invoice_slug`` e ``receipt_url`` do aviso; só vão
            para o link aqui, depois da prova.

    Returns:
        ``efetivado``, ``duplicado`` ou ``divergente`` (os desfechos do aviso da loja).

    Raises:
        CancelValidationError, DBAPIError: quem chama devolve o aviso à fila (nunca meio lançamento).
    """
    from app.calendar.cancel_ops import gravar_comprovante_no_grupo, travar_grupo

    referencia = db.session.get(LinkCartao, link_id)
    evento = db.session.get(CalendarEvent, referencia.event_id)
    travar_grupo(evento)
    link = _travar_link(link_id)
    tx = identificadores.get("transaction_nsu")

    if link.situacao == LINK_CARTAO_PAGO:
        mesmo = bool(tx) and link.transaction_nsu == tx
        db.session.rollback()
        if mesmo:
            return VIRTUAL_AVISO_DUPLICADO
        # Segunda cobrança num link de pagamento único: não lança sozinho, uma pessoa confere.
        _avisar_a_conferir(
            link, evento, "a InfinitePay avisou um segundo pagamento deste link", "segundo"
        )
        db.session.commit()
        return VIRTUAL_AVISO_DIVERGENTE

    valor_pago = consulta.get("paid_amount")
    if not consulta.get("paid") or valor_pago is None or valor_pago < link.valor:
        db.session.rollback()
        _avisar_a_conferir(
            link,
            evento,
            f"a InfinitePay confirmou {_brl(valor_pago)}, menos que o valor do link",
            "divergente",
        )
        db.session.commit()
        return VIRTUAL_AVISO_DIVERGENTE

    agora = now_sp()
    pendencia = None
    if link.situacao == LINK_CARTAO_CANCELADO:
        pendencia = LINK_CARTAO_PENDENCIA_APOS_CANCELAR
    elif link.valido_ate < agora:
        pendencia = LINK_CARTAO_PENDENCIA_APOS_VENCER

    pagamento = None
    if evento.is_cancelled:
        # O núcleo recusa lançamento do "Sistema" em evento cancelado (regra da 306). O dinheiro
        # chegou: o link fica pago, sem lançamento, e quem corrige a venda do cancelado decide.
        pendencia = LINK_CARTAO_PENDENCIA_EVENTO_CANCELADO
    else:
        if pendencia is None and link.valor > _falta(_venda(evento)) + FOLGA_COBRANCA:
            pendencia = LINK_CARTAO_PENDENCIA_ACIMA
        pagamento = gravar_comprovante_no_grupo(
            evento,
            "adicionar",
            actor=None,
            valor=link.valor,  # o valor do link, não o que a cliente pagou com a taxa (FR-025)
            origem=EVENT_PAYMENT_ORIGEM_LINK_CARTAO,
            conta_id=_conta_infinitepay_id(),
        )
        db.session.flush()

    link.situacao = LINK_CARTAO_PAGO
    link.pago_em = agora
    link.valor_pago = valor_pago
    link.parcelas = _inteiro(consulta.get("installments"))
    link.forma = (consulta.get("capture_method") or None) and str(consulta["capture_method"])[:20]
    link.transaction_nsu = tx
    link.invoice_slug = (identificadores.get("invoice_slug") or None) and str(
        identificadores["invoice_slug"]
    )[:120]
    # O recibo vira link na tela: só endereço https (o corpo do aviso é texto de fora).
    recibo = str(identificadores.get("receipt_url") or "")
    link.receipt_url = recibo[:500] if recibo.startswith("https://") else None
    link.pagamento_id = pagamento.id if pagamento is not None else None
    link.pendencia = pendencia

    if pagamento is not None:
        texto = (
            f"Pagamento de {_brl(link.valor)} registrado pelo link de cartão"
            f"{_parcelas_texto(link)} (InfinitePay) — automático"
        )
    else:
        texto = (
            f"Link de cartão de {_brl(link.valor)} pago{_parcelas_texto(link)} com o evento cancelado: "
            "o valor não foi lançado na venda"
        )
    _log(evento.id, texto, None)
    _avisar_pago(link, evento)
    if pendencia:
        _avisar_a_conferir(link, evento, _TEXTO_DA_PENDENCIA[pendencia], pendencia)
    db.session.commit()
    return VIRTUAL_AVISO_EFETIVADO


# ── o repasse que já está na venda (feature 318 × 382) ─────────────────────────────────────────
def links_do_repasse(pix: PixRecebido) -> list[LinkCartao] | None:
    """Os links pagos que explicam um repasse da InfinitePay ao banco, ou ``None``.

    O dinheiro do link já foi lançado na venda quando a operadora confirmou; o PIX que o leva da
    conta InfinitePay ao banco é transferência entre contas próprias. Procura até 3 links pagos,
    com lançamento, pagos nos 15 dias anteriores e que ainda não explicaram outro repasse.

    Faixa por link (research R15): a Manto recebe o valor do link mais a sobra do arredondamento da
    parcela, até 1 centavo por parcela; a folga cobre o arredondamento da taxa pela operadora.
    """
    if pix.valor is None or pix.recebido_em is None:
        return None
    if pix.id is None:
        db.session.flush()
    candidatos = (
        LinkCartao.query.filter(
            LinkCartao.situacao == LINK_CARTAO_PAGO,
            LinkCartao.pagamento_id.isnot(None),
            LinkCartao.pago_em >= pix.recebido_em - timedelta(days=LINK_CARTAO_REPASSE_DIAS),
            LinkCartao.pago_em <= pix.recebido_em + timedelta(hours=1),
            or_(LinkCartao.repasse_pix_id.is_(None), LinkCartao.repasse_pix_id == pix.id),
        )
        .order_by(LinkCartao.pago_em.desc())
        .limit(20)
        .all()
    )
    valor = Decimal(str(pix.valor))
    for tamanho in range(1, LINK_CARTAO_REPASSE_MAX_LINKS + 1):
        for grupo in combinations(candidatos, tamanho):
            folga = LINK_CARTAO_REPASSE_FOLGA * tamanho
            minimo = sum((link.valor for link in grupo), _ZERO) - folga
            maximo = (
                sum(
                    (
                        link.valor
                        + LINK_CARTAO_REPASSE_SOBRA_POR_PARCELA
                        * (link.parcelas or _PARCELAS_MAXIMAS)
                        for link in grupo
                    ),
                    _ZERO,
                )
                + folga
            )
            if minimo <= valor <= maximo:
                return list(grupo)
    return None


def marcar_repasse(pix: PixRecebido, links: list[LinkCartao]) -> str:
    """Liga os links ao repasse (não servem a outro) e devolve o motivo para o PIX. Sem commit."""
    # PIX reavaliado: as marcas de uma leitura anterior dele saem antes de as novas entrarem.
    escolhidos = {link.id for link in links}
    for antigo in LinkCartao.query.filter_by(repasse_pix_id=pix.id).all():
        if antigo.id not in escolhidos:
            antigo.repasse_pix_id = None
    for link in links:
        link.repasse_pix_id = pix.id
    partes = ", ".join(f"{_brl(link.valor)} do evento #{link.event_id}" for link in links)
    return f"repasse da InfinitePay de link de cartão já lançado na venda ({partes})"
