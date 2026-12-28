"""Reduzir a festa (feature 400): a venda diminui e a sobra do pago vira crédito, PIX ou os dois.

O Comercial pede (`pedir`); o Superadmin aprova ou faz direto (`reduzir`), ou recusa (`recusar`). Só o
dinheiro muda: vaga, cachê, título e horário ficam como estão. A conta é a do corte de um dia da 306
(`cancel_ops._conta_do_corte`), com a venda do próprio evento.

Travas do ato: grupo → acréscimos → comissões → devoluções → crédito.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Any

from app import db
from app.calendar.cancel_ops import (
    TZ,
    CancelValidationError,
    ContaDoCorte,
    _beneficiarios_das_linhas,
    _brl,
    _bvs_depois_do_corte,
    _conta_do_corte,
    _decimal,
    _dinheiro,
    _registrar_devolucao,
    _texto,
    _travar_acrescimos,
    _travar_devolucoes,
    _travar_linhas_de_comissao,
    exigir_evento_vivo,
    ids_do_grupo,
    travar_grupo,
)
from app.constants import (
    CODIGO_GRUPO_MUDOU,
    CODIGO_PEDIDO_PENDENTE,
    CODIGO_SEM_PEDIDO,
    CREDITO_TIPO_REDUCAO,
    EVENT_TYPE_VIRTUAL,
    MOTIVO_AJUSTE_REDUCAO,
    REDUCAO_APROVADA,
    REDUCAO_PENDENTE,
    REDUCAO_RECUSADA,
    now_sp,
)
from app.financeiro import credito_ops
from app.models import (
    CalendarEvent,
    CommissionPayment,
    EventInstallment,
    EventInvoice,
    EventLog,
    EventSaleReduction,
    SiteSetting,
    User,
)
from app.notificacoes import notificacoes_ops as nops
from app.utils import audit

CODIGO_REDUCAO = "reducao_indisponivel"


@dataclass
class PedidoDeReducao:
    """O corpo da redução, lido uma vez. A validação é de `_validar`."""

    venda_nova: Any
    credito: Decimal
    credito_invalido: bool
    validade_bruta: Any
    pix_valor: Decimal
    pix_invalido: bool
    nome: str
    pix: str
    motivo: str
    venda_esperada: Decimal | None

    @classmethod
    def ler(cls, corpo: dict[str, Any] | None) -> PedidoDeReducao:
        corpo = corpo if isinstance(corpo, dict) else {}
        credito = corpo.get("credito") if isinstance(corpo.get("credito"), dict) else {}
        dev = corpo.get("devolucao") if isinstance(corpo.get("devolucao"), dict) else {}
        valor, invalido = _decimal(credito.get("valor"))
        pix_valor, pix_invalido = _decimal(dev.get("valor"))
        return cls(
            venda_nova=corpo.get("venda_nova"),
            credito=valor or Decimal("0.00"),
            credito_invalido=invalido or (valor is not None and valor < 0),
            validade_bruta=credito.get("validade"),
            pix_valor=pix_valor or Decimal("0.00"),
            pix_invalido=pix_invalido or (pix_valor is not None and pix_valor < 0),
            nome=_texto(dev.get("nome")),
            pix=_texto(dev.get("pix")),
            motivo=_texto(corpo.get("motivo")),
            venda_esperada=_decimal(corpo.get("venda_esperada"))[0],
        )

    @property
    def validade(self) -> date | None:
        return credito_ops.ler_validade(self.validade_bruta)[0]


def motivo_de_nao_reduzir(event: CalendarEvent) -> str | None:
    """Por que este evento não se reduz, ou `None`. A tela usa para esconder o botão."""
    if event.is_cancelled:
        return "Este evento foi cancelado."
    if event.group_leader_id is not None:
        return "Este é outro dia de uma venda: reduza pelo 1º dia, que guarda o valor."
    if event.event_type in ("ENSAIO", EVENT_TYPE_VIRTUAL):
        return "Este evento não tem venda para reduzir."
    if not event.sale_value or event.sale_value <= 0 or event.is_cortesia_permuta:
        return "Este evento não tem valor de venda para reduzir."
    return None


def _recusas_de_estado(event: CalendarEvent, pedido: PedidoDeReducao) -> None:
    exigir_evento_vivo(event)
    motivo = motivo_de_nao_reduzir(event)
    if motivo:
        raise CancelValidationError(motivo, status=409, codigo=CODIGO_REDUCAO)
    venda = _dinheiro(event.sale_value)
    if pedido.venda_esperada is not None and pedido.venda_esperada != venda:
        raise CancelValidationError(
            f"A venda mudou para {_brl(venda)} enquanto você decidia: confira antes de reduzir.",
            status=409,
            codigo=CODIGO_GRUPO_MUDOU,
            venda=float(venda),
        )


def _sobra(conta: ContaDoCorte) -> Decimal:
    """O que a cliente pagou acima da venda nova: o máximo de crédito e PIX somados."""
    if conta.venda_nova is None:
        return Decimal("0.00")
    return max(Decimal("0.00"), _dinheiro(conta.pago - conta.ja_devolvido - conta.venda_nova))


def _erros_do_pix(pedido: PedidoDeReducao, sobra: Decimal, venda_valida: bool) -> dict[str, str]:
    if pedido.pix_invalido:
        return {"devolucao_valor": "O valor da devolução precisa ser um número."}
    if pedido.pix_valor <= 0:
        return {}
    erros: dict[str, str] = {}
    if not pedido.nome or len(pedido.nome) > 200:
        erros["devolucao_nome"] = "Informe quem recebe, até 200 caracteres."
    if not pedido.pix or len(pedido.pix) > 120:
        erros["devolucao_pix"] = "Informe o PIX, até 120 caracteres."
    if venda_valida and pedido.pix_valor > sobra:
        erros["devolucao_valor"] = f"Acima do que sobra do valor pago ({_brl(sobra)})."
    return erros


def _validar(event: CalendarEvent, ids: list[int], pedido: PedidoDeReducao) -> ContaDoCorte:
    """A conta e todos os campos recusados de uma vez. A mesma no pedido e no ato."""
    conta = _conta_do_corte(event, ids, pedido.pix_valor, pedido.venda_nova)
    valida = conta.venda_nova is not None
    sobra = _sobra(conta)
    erros: dict[str, str] = {}
    if not pedido.motivo:
        erros["motivo"] = "Informe o motivo da redução."
    if not valida:
        erros["venda_nova"] = (
            f"Informe o novo valor da venda: maior que zero e até {_brl(conta.venda)}."
        )
    erros.update(_erros_do_pix(pedido, sobra, valida))
    if pedido.credito_invalido:
        erros["credito_valor"] = "O valor do crédito precisa ser um número."
    elif pedido.credito > 0:
        erros.update(
            credito_ops.erros_do_credito(
                valor=pedido.credito,
                invalido=False,
                validade=pedido.validade_bruta,
                client_id=credito_ops.dono_do_credito(event),
                maximo=sobra - pedido.pix_valor if valida else pedido.credito,
            )
        )
    if valida and not {"credito_valor", "devolucao_valor"} & set(erros):
        if pedido.credito + pedido.pix_valor < conta.minima:
            erros["credito_valor"] = (
                f"A cliente pagou {_brl(conta.minima)} acima do novo valor: decida quanto vira "
                "crédito e quanto volta por PIX."
            )
        elif conta.venda_nova == conta.venda and pedido.credito <= 0:
            erros["credito_valor"] = "A venda não mudou: informe quanto da sobra vira crédito."
    if erros:
        raise CancelValidationError("Confira os campos destacados.", fields=erros)
    return conta


def previa(event: CalendarEvent, corpo: dict[str, Any] | None) -> dict[str, Any]:
    """O efeito da redução, sem gravar: a mesma conta do ato. Só `venda_nova` importa."""
    from app.financeiro import comissoes_ops, iss_retido_ops

    pedido = PedidoDeReducao.ler(corpo)
    _recusas_de_estado(event, pedido)
    ids = ids_do_grupo([event.id])[event.id]
    conta = _conta_do_corte(event, ids, pedido.pix_valor, pedido.venda_nova)
    base = {
        "venda": float(conta.venda),
        "pago": float(conta.pago),
        "ja_devolvido": float(conta.ja_devolvido),
        "valida": conta.venda_nova is not None,
        "validade_padrao": credito_ops.validade_padrao().isoformat(),
    }
    if conta.venda_nova is None:
        return base
    settings = SiteSetting.query.get(1)
    bvs = _bvs_depois_do_corte(event, conta)
    bv = _dinheiro(sum((b for _a, b, _p in bvs), Decimal("0")))
    antes, _b, _t = comissoes_ops.comissao_cheia_do_evento(event, settings)
    depois, _b, _t = comissoes_ops.comissao_cheia_do_evento(
        event, settings, venda=conta.venda_nova, bv_total=bv
    )
    # Feature 397: o ISS que a cliente reteve também não se cobra dela. Só entra no que falta: a sobra
    # continua sendo dinheiro recebido, porque crédito e PIX saem do que a Manto tem em caixa.
    iss_retido = iss_retido_ops.por_venda([event.id]).get(event.id, Decimal("0"))
    coberto = conta.pago - conta.ja_devolvido + iss_retido
    return {
        **base,
        "venda_nova": float(conta.venda_nova),
        "sobra": float(_sobra(conta)),
        "minimo_a_resolver": float(conta.minima),
        "falta_receber": float(max(Decimal("0"), conta.venda_nova - coberto)),
        "comissao_antes": float(antes),
        "comissao_depois": float(depois),
        "bvs": [
            {"recebedor": a.bv_recipient, "antes": float(a.amount_brl or 0), "depois": float(b)}
            for a, b, _p in bvs
        ],
    }


# ── o pedido ───────────────────────────────────────────────────────────────────────────────────


def pendente(event_id: int, *, travar: bool = False) -> EventSaleReduction | None:
    consulta = EventSaleReduction.query.filter_by(event_id=event_id, status=REDUCAO_PENDENTE)
    if travar:
        consulta = consulta.with_for_update().populate_existing()
    return consulta.first()


def _preencher(linha: EventSaleReduction, pedido: PedidoDeReducao, conta: ContaDoCorte) -> None:
    tem_pix = pedido.pix_valor > 0
    linha.sale_before = conta.venda
    linha.sale_after = conta.venda_nova
    linha.credit_amount = pedido.credito
    linha.credit_valid_until = pedido.validade if pedido.credito > 0 else None
    linha.refund_amount = pedido.pix_valor
    linha.refund_name = pedido.nome if tem_pix else None
    linha.refund_pix = pedido.pix if tem_pix else None
    linha.reason = pedido.motivo


def _resumo_em_texto(pedido: PedidoDeReducao, conta: ContaDoCorte) -> str:
    """O que o histórico e o sino dizem. Nunca nome nem PIX de quem recebe."""
    partes = [f"venda {_brl(conta.venda)} → {_brl(conta.venda_nova)}"]
    if pedido.credito > 0:
        partes.append(f"crédito de {_brl(pedido.credito)}")
    if pedido.pix_valor > 0:
        partes.append(f"devolução de {_brl(pedido.pix_valor)}")
    return ", ".join(partes)


def _log(event: CalendarEvent, actor: User, texto: str) -> None:
    papel = ", ".join(r.name for r in actor.roles)[:60] or None
    db.session.add(
        EventLog(event_id=event.id, actor_name=actor.name, actor_role=papel, message=texto)
    )
    audit("edit", "agenda", event.id, event.title, texto[:480])


def pedir(
    event: CalendarEvent, corpo: dict[str, Any] | None, actor: User
) -> EventSaleReduction:
    """O Comercial pede a redução; a venda só muda quando o Superadmin decide. Commita."""
    pedido = PedidoDeReducao.ler(corpo)
    travar_grupo(event)
    _recusas_de_estado(event, pedido)
    if pendente(event.id) is not None:
        raise CancelValidationError(
            "Já existe um pedido de redução aguardando o Superadmin.",
            status=409,
            codigo=CODIGO_PEDIDO_PENDENTE,
        )
    conta = _validar(event, ids_do_grupo([event.id])[event.id], pedido)
    linha = EventSaleReduction(
        event_id=event.id,
        status=REDUCAO_PENDENTE,
        requested_by_id=actor.id,
        requested_at=now_sp(),
    )
    _preencher(linha, pedido, conta)
    db.session.add(linha)
    db.session.flush()
    resumo = _resumo_em_texto(pedido, conta)
    _log(event, actor, f"Pediu para reduzir a festa ({resumo}): {pedido.motivo}")
    nops.notificar_pedido_reducao(
        event, linha_id=linha.id, autor=actor.name, resumo=resumo, motivo=pedido.motivo
    )
    db.session.commit()
    return linha


def _decidir(
    linha: EventSaleReduction,
    event: CalendarEvent,
    situacao: str,
    *,
    quem_id: int | None,
    titulo: str,
    motivo: str | None = None,
) -> None:
    """Fecha a linha, limpa o sino do Superadmin e responde a quem pediu. Sem commit."""
    linha.status = situacao
    linha.decided_by_id = quem_id
    linha.decided_at = now_sp()
    linha.refusal_reason = motivo if situacao == REDUCAO_RECUSADA else None
    nops.marcar_lidas_por_entidade("calendar_event", event.id, nops.KIND_EVENTO_PEDIDO_REDUCAO)
    autor = db.session.get(User, linha.requested_by_id) if linha.requested_by_id else None
    nops.notificar_reducao_decidida(
        autor,
        quem_decidiu_id=quem_id,
        linha_id=linha.id,
        event_id=event.id,
        title=titulo,
        body=motivo,
    )


def recusar(event: CalendarEvent, actor: User, motivo: Any = "") -> None:
    """O Superadmin recusa o pedido. Commita."""
    travar_grupo(event)
    linha = pendente(event.id, travar=True)
    if linha is None:
        raise CancelValidationError(
            "Este pedido já foi decidido. Recarregue o evento.",
            status=409,
            codigo=CODIGO_SEM_PEDIDO,
        )
    motivo = _texto(motivo) or None
    titulo = f"Redução recusada — {event.title}"
    _decidir(linha, event, REDUCAO_RECUSADA, quem_id=actor.id, titulo=titulo, motivo=motivo)
    _log(event, actor, "Recusou o pedido de redução" + (f": {motivo}" if motivo else "."))
    db.session.commit()


def fechar_no_cancelamento(event: CalendarEvent) -> None:
    """O evento foi cancelado: o pedido de redução perde o sentido. Sem commit."""
    linha = pendente(event.id)
    if linha is None:
        return
    _decidir(
        linha,
        event,
        REDUCAO_RECUSADA,
        quem_id=event.cancelled_by_id,
        titulo=f"Evento cancelado — {event.title}",
        motivo="O evento foi cancelado.",
    )


# ── o ato ──────────────────────────────────────────────────────────────────────────────────────


def reduzir(event: CalendarEvent, corpo: dict[str, Any] | None, actor: User) -> dict[str, Any]:
    """Reduz a venda e dá destino à sobra. Fecha o pedido pendente, se houver. Commita.

    Returns:
        `{"credito": ClientCredit | None, "gasto_id": int | None, "avisos": list[str]}`.
    """
    from app.financeiro import comissoes_ops

    pedido = PedidoDeReducao.ler(corpo)
    eventos = travar_grupo(event)
    _recusas_de_estado(event, pedido)
    ids = [e.id for e in eventos]
    settings = SiteSetting.query.get(1)
    _travar_acrescimos(event.id)
    beneficiario = comissoes_ops._beneficiario_comissionado(event, settings)
    _travar_linhas_de_comissao(
        ids, {getattr(beneficiario, "id", None), *_beneficiarios_das_linhas(ids)}
    )
    _travar_devolucoes(ids)
    conta = _validar(event, ids, pedido)
    comissoes = credito_ops.comissoes_da_venda(event, settings)

    if conta.venda_nova != conta.venda:  # igual: já reduzida à mão, só a sobra se resolve (FR-012)
        _seguir_a_venda(event, conta, actor, settings)
    credito = None
    if pedido.credito > 0:
        credito = credito_ops.criar(
            origem=event,
            guarda=event,
            client_id=credito_ops.dono_do_credito(event),
            valor=pedido.credito,
            validade=pedido.validade,
            tipo=CREDITO_TIPO_REDUCAO,
            venda=conta.venda,
            comissoes=comissoes,
            actor=actor,
        )
    gasto = _registrar_devolucao(
        event,
        valor=pedido.pix_valor,
        nome=pedido.nome,
        pix=pedido.pix,
        observacao=pedido.motivo,
        actor=actor,
    )
    db.session.flush()

    linha = pendente(event.id, travar=True) or EventSaleReduction(
        event_id=event.id, status=REDUCAO_APROVADA
    )
    _preencher(linha, pedido, conta)
    linha.credit_id = credito.id if credito else None
    linha.special_expense_id = gasto.id if gasto else None
    db.session.add(linha)
    db.session.flush()
    _decidir(
        linha,
        event,
        REDUCAO_APROVADA,
        quem_id=actor.id,
        titulo=f"Redução aprovada — {event.title}",
    )
    texto = f"Reduziu a festa: {_resumo_em_texto(pedido, conta)}. Motivo: {pedido.motivo}"
    if credito:
        texto += f" | {credito_ops.texto_do_credito(credito)}"
    _log(event, actor, texto)
    avisos = _avisos(event)
    db.session.expire(event, ["commission_payments"])
    db.session.commit()
    return {"credito": credito, "gasto_id": gasto.id if gasto else None, "avisos": avisos}


def _seguir_a_venda(event: CalendarEvent, conta: ContaDoCorte, actor: User, settings) -> None:
    """A venda nova, o preço cheio na proporção, o BV a pagar, a nota a emitir e a comissão."""
    from app.calendar import pedido_de_nota_ops
    from app.calendar.comercial_ops import acompanhar_bv_da_venda, estado_da_venda
    from app.financeiro import comissoes_ops

    antes = estado_da_venda(event)
    cheia_antes, _b, _t = comissoes_ops.comissao_cheia_do_evento(event, settings)
    event.sale_value = conta.venda_nova
    if conta.cheio_novo is not None:
        event.sale_value_gross = conta.cheio_novo
    acompanhar_bv_da_venda(event, antes, actor_name=actor.name, tz=TZ)
    pedido_de_nota_ops.acompanhar_pedido(event, pedida_por_id=actor.id, nota_antes=antes[1])
    db.session.flush()
    cheia, beneficiario, _taxa = comissoes_ops.comissao_cheia_do_evento(event, settings)
    tem_linha = (
        CommissionPayment.query.filter(
            CommissionPayment.event_id == event.id,
            CommissionPayment.source.is_(None),
            CommissionPayment.status != "cancelado",
        ).first()
        is not None
    )
    if not tem_linha:
        comissoes_ops._sync_commission_payment(event)
        return
    if _dinheiro(cheia) != _dinheiro(cheia_antes):
        comissoes_ops.reconciliar_comissao_do_cancelado(
            event, {beneficiario: cheia} if beneficiario else {}, motivo=MOTIVO_AJUSTE_REDUCAO
        )
    comissoes_ops._sync_comissao_do_vendedor_edu(event)


def _avisos(event: CalendarEvent) -> list[str]:
    """O que a redução não resolve sozinha e alguém precisa conferir."""
    avisos = []
    if EventInvoice.query.filter_by(event_id=event.id, status="emitida").first():
        avisos.append(
            "A nota fiscal desta festa já foi emitida com o valor antigo. Confira com o contador."
        )
    if EventInstallment.query.filter_by(event_id=event.id, received=False).first():
        avisos.append("Há parcelas a receber com o valor antigo. Confira as datas e os valores.")
    return avisos


# ── leitura ────────────────────────────────────────────────────────────────────────────────────


def serializar(linha: EventSaleReduction, *, ver_pix: bool) -> dict[str, Any]:
    validade = linha.credit_valid_until
    saida: dict[str, Any] = {
        "id": linha.id,
        "situacao": linha.status,
        "venda_antes": float(linha.sale_before),
        "venda_nova": float(linha.sale_after),
        "credito": float(linha.credit_amount or 0),
        "validade": validade.isoformat() if validade else None,
        "devolucao": float(linha.refund_amount or 0),
        "motivo": linha.reason,
        "pedido_por": linha.requested_by.name if linha.requested_by else None,
        "pedido_em": linha.requested_at.isoformat() if linha.requested_at else None,
    }
    if ver_pix:
        saida["nome"], saida["pix"] = linha.refund_name, linha.refund_pix
    return saida
