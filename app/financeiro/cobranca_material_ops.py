"""Cobrança de material perdido ou danificado (feature 399).

Nasceu em 21/12/2026: uma coordenadora perdeu um figurino e não havia onde registrar a cobrança, nem
como descontar dos cachês dela, nem como acompanhar se foi paga. A equipe registra a cobrança contra
a ficha de artista, um Superadmin aprova e o saldo é quitado por lançamentos: desconto em cachê e/ou
pagamento direto com comprovante.

O desconto tem dois estados:

* **previsto** — enquanto o cachê está Não pago. É calculado a cada leitura (`prever`), nunca
  gravado: o cachê futuro muda o tempo todo (pessoa trocada, evento cancelado, valor alterado) e um
  desconto reservado teria de acompanhar cada uma dessas portas.
* **gravado** — um `CobrancaMaterialLancamento` criado quando a vaga sai de Não pago (é aí que o
  valor do Pix fica decidido) e apagado quando ela volta.

Invariantes: a soma dos lançamentos nunca passa do valor da cobrança (toda escrita trava a linha da
cobrança antes); lançamento de desconto ligado a uma vaga só existe enquanto a vaga não está Não
pago; num mesmo cachê a soma dos descontos nunca passa do cachê.

O desconto é caixa, nunca custo: DRE, custo do evento, teto de cachê e comissão continuam lendo o
`cache_value` cheio. Só o item de cachê da Planilha de Pagamentos passa a valer o líquido
(`anotar_itens`), como o salário com adiantamento.

Quem grava a situação de uma vaga chama `marcar_caches` — a função única das portas (linha e lote da
Planilha, página do evento). Decisão: `docs/decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md`.

Módulo puro: nada de `flask.request` nem `current_user`; quem age entra por `Quem`. Nada comita.
"""

from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Any

from sqlalchemy import func, or_

from app import db
from app.constants import PLANILHA_ATRASADOS_DESDE, now_sp
from app.models import (
    CalendarEvent,
    CobrancaDeMaterial,
    CobrancaMaterialLancamento,
    EventRole,
    Talent,
)
from app.money import format_brl, parse_brl
from app.utils import strip_accents_lower, unaccent_lower_sql

TIPO_PERDIDO = "perdido"
TIPO_DANIFICADO = "danificado"
TIPOS: tuple[str, ...] = (TIPO_PERDIDO, TIPO_DANIFICADO)

FORMA_DESCONTO = "desconto_cache"
FORMA_DIRETO = "pagamento_direto"
FORMAS: tuple[str, ...] = (FORMA_DESCONTO, FORMA_DIRETO)

#: Situações da cobrança. Nunca são gravadas: saem de `aprovada_em`, `cancelada_em` e do saldo.
SIT_AGUARDANDO = "aguardando_aprovacao"
SIT_ABERTA = "em_aberto"
SIT_QUITADA = "quitada"
SIT_CANCELADA = "cancelada"
SITUACOES: tuple[str, ...] = (SIT_AGUARDANDO, SIT_ABERTA, SIT_QUITADA, SIT_CANCELADA)

LANC_DESCONTO = "desconto"
LANC_PAGAMENTO = "pagamento"

#: `entity_type` na auditoria e nos avisos internos.
ENTIDADE = "cobranca_de_material"
#: Pastas em `/uploads` (papel conferido por `UPLOADS_ROLE_BY_SUBFOLDER`, `app/__init__.py`).
PASTA_FOTOS = "cobrancas_material"
PASTA_COMPROVANTES = "cobrancas_material_comprovantes"
MAX_FOTOS = 6
#: Janela dos eventos oferecidos no registro: a peça some no evento ou logo depois dele.
EVENTOS_DIAS_ATRAS = 120
EVENTOS_DIAS_A_FRENTE = 30
LIMITE_PESSOAS = 20

NAO_PAGO = "nao_pago"
#: Recusas de `marcar_caches`, por vaga.
RECUSA_DESCONTO_MUDOU = "desconto_mudou"
RECUSA_PELA_PLANILHA = "desconto_material"
#: Feature 401: a vaga é paga pelo valor fechado da pessoa, nunca sozinha.
RECUSA_VALOR_FECHADO = "valor_fechado"

MSG_DESCONTO_MUDOU = (
    "O desconto de material deste cachê mudou. Recarregue a Planilha de Pagamentos."
)
MSG_PELA_PLANILHA = (
    "Este cachê tem desconto de material. Marque o pagamento pela Planilha de Pagamentos."
)
MSG_VALOR_FECHADO = (
    "Este cachê faz parte de um valor fechado. Marque o pagamento da pessoa na Planilha de Pagamentos."
)


def mensagem_da_recusa(recusa: str | None) -> str:
    """O texto de cada recusa de `marcar_caches`, para todas as portas dizerem o mesmo."""
    return {
        RECUSA_PELA_PLANILHA: MSG_PELA_PLANILHA,
        RECUSA_VALOR_FECHADO: MSG_VALOR_FECHADO,
    }.get(recusa or "", MSG_DESCONTO_MUDOU)

_ZERO = Decimal("0.00")


class CobrancaErro(Exception):
    """Recusa de regra de negócio — o endpoint traduz em `json_error`.

    Attributes:
        mensagem: Texto pt-BR para a tela.
        status: Código HTTP (400 validação, 403 papel, 404, 409 estado).
        codigo: Código de máquina (`error.code`), quando a tela precisa agir.
        fields: Campo → mensagem, nos erros de validação.
    """

    def __init__(
        self,
        mensagem: str,
        status: int = 400,
        codigo: str | None = None,
        fields: dict[str, str] | None = None,
    ) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status
        self.codigo = codigo
        self.fields = fields


@dataclass(frozen=True)
class Quem:
    """Quem está agindo, já resolvido pelo endpoint a partir do `current_user`."""

    user_id: int | None
    nome: str
    superadmin: bool = False
    financeiro: bool = False

    @property
    def fin(self) -> bool:
        """Financeiro ou Superadmin: vê os lançamentos, registra pagamento, altera o combinado."""
        return self.superadmin or self.financeiro


@dataclass(frozen=True)
class Parte:
    """A fatia de uma cobrança no desconto de um cachê."""

    cobranca_id: int
    material: str
    valor: Decimal


@dataclass
class DescontoDaVaga:
    """O desconto de material de um cachê: previsto (vaga Não paga) ou gravado."""

    previsto: bool
    partes: list[Parte] = field(default_factory=list)

    @property
    def valor(self) -> Decimal:
        return sum((p.valor for p in self.partes), _ZERO)


@dataclass
class Marcacao:
    """O que `marcar_caches` fez com uma vaga."""

    role: Any
    anterior: str
    desconto: Decimal = _ZERO  # gravado na ida; desfeito na volta
    recusa: str | None = None  # RECUSA_* quando a vaga ficou como estava


# ── Dinheiro, saldo e situação ─────────────────────────────────────────────────────────────────


def _dinheiro(valor: Any) -> Decimal:
    return Decimal(valor or 0).quantize(Decimal("0.01"))


def _num(valor: Any) -> float | None:
    return float(valor) if valor is not None else None


def _ler_valor(bruto: Any) -> Decimal | None:
    """Número do JSON ou texto em BRL do multipart → `Decimal`; `None` se não for um valor."""
    if bruto is None or isinstance(bruto, bool):
        return None
    if isinstance(bruto, (int, float, Decimal)):
        try:
            return Decimal(str(bruto)).quantize(Decimal("0.01"))
        except InvalidOperation:
            return None
    return parse_brl(bruto)


def quitados(cobranca_ids: list[int]) -> dict[int, Decimal]:
    """A soma dos lançamentos (descontos gravados e pagamentos) de cada cobrança."""
    if not cobranca_ids:
        return {}
    linhas = (
        db.session.query(
            CobrancaMaterialLancamento.cobranca_id,
            func.coalesce(func.sum(CobrancaMaterialLancamento.valor), 0),
        )
        .filter(CobrancaMaterialLancamento.cobranca_id.in_(cobranca_ids))
        .group_by(CobrancaMaterialLancamento.cobranca_id)
        .all()
    )
    return {cid: _dinheiro(total) for cid, total in linhas}


def saldo_de(cobranca: CobrancaDeMaterial, quitado: Decimal) -> Decimal:
    return max(_ZERO, _dinheiro(cobranca.valor) - _dinheiro(quitado))


def situacao_de(cobranca: CobrancaDeMaterial, quitado: Decimal) -> str:
    if cobranca.cancelada_em is not None:
        return SIT_CANCELADA
    if cobranca.aprovada_em is None:
        return SIT_AGUARDANDO
    return SIT_QUITADA if saldo_de(cobranca, quitado) == _ZERO else SIT_ABERTA


def _travar(cobranca_id: int) -> CobrancaDeMaterial | None:
    """Trava a linha da cobrança e a relê (travar não relê: `populate_existing`)."""
    return (
        db.session.query(CobrancaDeMaterial)
        .filter(CobrancaDeMaterial.id == cobranca_id)
        .populate_existing()
        .with_for_update()
        .first()
    )


def _travada_ou_404(cobranca_id: int) -> CobrancaDeMaterial:
    cobranca = _travar(cobranca_id)
    if cobranca is None:
        raise CobrancaErro("Cobrança não encontrada.", 404)
    return cobranca


def _quitado(cobranca_id: int) -> Decimal:
    return quitados([cobranca_id]).get(cobranca_id, _ZERO)


# ── Permissões ─────────────────────────────────────────────────────────────────────────────────


def _e_autor(cobranca: CobrancaDeMaterial, quem: Quem) -> bool:
    return cobranca.autor_id is not None and cobranca.autor_id == quem.user_id


def pode_alterar(cobranca: CobrancaDeMaterial, situacao: str, quem: Quem) -> bool:
    """Aguardando: o autor e o Superadmin. Em aberto: Financeiro e Superadmin. Encerrada: ninguém."""
    if situacao == SIT_AGUARDANDO:
        return quem.superadmin or _e_autor(cobranca, quem)
    if situacao == SIT_ABERTA:
        return quem.fin
    return False


def pode_excluir(cobranca: CobrancaDeMaterial, situacao: str, quem: Quem) -> bool:
    """Só enquanto aguarda aprovação; depois cancela-se, com motivo."""
    return situacao == SIT_AGUARDANDO and (quem.superadmin or _e_autor(cobranca, quem))


# ── Validação ──────────────────────────────────────────────────────────────────────────────────


def _evento_da_pessoa(talento_id: int, event_id: Any) -> CalendarEvent:
    try:
        eid = int(event_id)
    except (TypeError, ValueError):
        raise CobrancaErro(
            "Evento inválido.", 400, fields={"event_id": "Selecione um evento da lista."}
        ) from None
    evento = (
        CalendarEvent.query.join(EventRole, EventRole.event_id == CalendarEvent.id)
        .filter(CalendarEvent.id == eid, EventRole.talent_id == talento_id)
        .first()
    )
    if evento is None:
        raise CobrancaErro(
            "A pessoa não esteve escalada neste evento.",
            400,
            fields={"event_id": "A pessoa não esteve escalada neste evento."},
        )
    return evento


def _aplicar_evento(cobranca: CobrancaDeMaterial, event_id: Any) -> None:
    if event_id in (None, "", 0):
        cobranca.event_id = cobranca.evento_titulo = cobranca.evento_data = None
        return
    evento = _evento_da_pessoa(cobranca.talento_id, event_id)
    cobranca.event_id = evento.id
    cobranca.evento_titulo = (evento.title or "")[:255] or None
    cobranca.evento_data = evento.start_at.date() if evento.start_at else None


def _ler_material(dados: dict, erros: dict[str, str]) -> str:
    material = str(dados.get("material") or "").strip()
    if not material:
        erros["material"] = "Informe o que foi perdido ou danificado."
    elif len(material) > 160:
        erros["material"] = "Use até 160 caracteres."
    return material


def _ler_tipo(dados: dict, erros: dict[str, str]) -> str:
    tipo = str(dados.get("tipo") or "").strip()
    if tipo not in TIPOS:
        erros["tipo"] = "Selecione Perdido ou Danificado."
    return tipo


def _ler_valor_total(dados: dict, erros: dict[str, str]) -> Decimal:
    valor = _ler_valor(dados.get("valor"))
    if valor is None or valor <= _ZERO:
        erros["valor"] = "Informe um valor maior que zero."
        return _ZERO
    return valor


def _ler_forma(dados: dict, erros: dict[str, str]) -> str:
    forma = str(dados.get("forma") or "").strip()
    if forma not in FORMAS:
        erros["forma"] = "Selecione como a cobrança será quitada."
    return forma


def _ler_valor_por_cache(dados: dict, forma: str, erros: dict[str, str]) -> Decimal | None:
    """`None` = o cachê inteiro. No pagamento direto o campo não tem sentido e é zerado."""
    bruto = dados.get("valor_por_cache")
    if forma != FORMA_DESCONTO or bruto in (None, ""):
        return None
    valor = _ler_valor(bruto)
    if valor is None or valor <= _ZERO:
        erros["valor_por_cache"] = "Informe um valor maior que zero, ou o cachê inteiro."
        return None
    return valor


def _recusar_se(erros: dict[str, str]) -> None:
    if erros:
        raise CobrancaErro("Confira os campos destacados.", 400, fields=erros)


def _lembrar(mudancas: list[str], rotulo: str, antes: Any, depois: Any) -> None:
    if antes != depois:
        mudancas.append(f"{rotulo}: {antes} → {depois}")


def _rotulo_forma(forma: str, valor_por_cache: Decimal | None) -> str:
    if forma == FORMA_DIRETO:
        return "pagamento direto"
    if valor_por_cache is None:
        return "desconto do cachê inteiro"
    return f"desconto de {format_brl(valor_por_cache, prefix=True)} por cachê"


# ── Escrita da cobrança ────────────────────────────────────────────────────────────────────────


def criar(dados: dict, quem: Quem) -> CobrancaDeMaterial:
    """Registra a cobrança. Não comita.

    Nasce aguardando aprovação e avisa os Superadmins; registrada por um Superadmin, nasce aprovada.

    Raises:
        CobrancaErro: 400 com `fields` quando algum campo não passa.
    """
    from app.notificacoes.notificacoes_ops import notificar_cobranca_de_material_aguardando

    erros: dict[str, str] = {}
    talento = None
    try:
        talento = db.session.get(Talent, int(dados.get("talento_id")))
    except (TypeError, ValueError):
        talento = None
    if talento is None:
        erros["talento_id"] = "Selecione a pessoa."
    material = _ler_material(dados, erros)
    tipo = _ler_tipo(dados, erros)
    valor = _ler_valor_total(dados, erros)
    forma = _ler_forma(dados, erros)
    valor_por_cache = _ler_valor_por_cache(dados, forma, erros)
    _recusar_se(erros)

    agora = now_sp()
    cobranca = CobrancaDeMaterial(
        talento_id=talento.id,
        talento_nome=(talento.full_name or "—")[:160],
        material=material,
        tipo=tipo,
        valor=valor,
        forma=forma,
        valor_por_cache=valor_por_cache,
        observacao=(str(dados.get("observacao") or "").strip() or None),
        autor_id=quem.user_id,
        autor_nome=(quem.nome or "—")[:120],
        criado_em=agora,
        atualizado_em=agora,
    )
    _aplicar_evento(cobranca, dados.get("event_id"))
    if quem.superadmin:
        cobranca.aprovada_em = agora
        cobranca.aprovada_por = quem.user_id
        cobranca.aprovada_por_nome = cobranca.autor_nome
    db.session.add(cobranca)
    db.session.flush()
    if cobranca.aprovada_em is None:
        notificar_cobranca_de_material_aguardando(cobranca)
    return cobranca


def alterar(cobranca_id: int, dados: dict, quem: Quem) -> tuple[CobrancaDeMaterial, list[str]]:
    """Altera a cobrança (só os campos presentes em `dados`). Não comita.

    Aguardando: o autor e o Superadmin mudam tudo, menos a pessoa. Em aberto: Financeiro muda a
    forma, o valor por cachê e a observação; o valor total (nunca abaixo do já quitado), o material,
    o tipo e o evento são do Superadmin. Quitada ou cancelada não se altera.

    Returns:
        A cobrança e a lista de mudanças de valor e de forma, para a auditoria.
    """
    cobranca = _travada_ou_404(cobranca_id)
    quitado = _quitado(cobranca.id)
    situacao = situacao_de(cobranca, quitado)
    if situacao in (SIT_QUITADA, SIT_CANCELADA):
        raise CobrancaErro(
            "Esta cobrança está encerrada e não pode ser alterada.", 409, "encerrada"
        )
    if not pode_alterar(cobranca, situacao, quem):
        raise CobrancaErro("Sem permissão para alterar esta cobrança.", 403)

    so_do_superadmin = situacao == SIT_ABERTA and not quem.superadmin
    erros: dict[str, str] = {}
    mudancas: list[str] = []

    if "valor" in dados:
        valor = _ler_valor_total(dados, erros)
        if not erros.get("valor") and valor != _dinheiro(cobranca.valor):
            if so_do_superadmin:
                raise CobrancaErro("Só o Superadmin altera o valor da cobrança.", 403)
            if valor < quitado:
                erros["valor"] = (
                    f"O mínimo é o que já foi quitado: {format_brl(quitado, prefix=True)}."
                )
            else:
                _lembrar(mudancas, "valor", _dinheiro(cobranca.valor), valor)
                cobranca.valor = valor
    for campo, ler in (("material", _ler_material), ("tipo", _ler_tipo)):
        if campo not in dados:
            continue
        novo = ler(dados, erros)
        if erros.get(campo) or novo == getattr(cobranca, campo):
            continue
        if so_do_superadmin:
            raise CobrancaErro("Só o Superadmin altera estes dados depois da aprovação.", 403)
        setattr(cobranca, campo, novo)
    if "event_id" in dados and (dados.get("event_id") or None) != cobranca.event_id:
        if so_do_superadmin:
            raise CobrancaErro("Só o Superadmin altera estes dados depois da aprovação.", 403)
        _aplicar_evento(cobranca, dados.get("event_id"))

    if "forma" in dados or "valor_por_cache" in dados:
        forma = _ler_forma(dados, erros) if "forma" in dados else cobranca.forma
        base = (
            dados if "valor_por_cache" in dados else {"valor_por_cache": cobranca.valor_por_cache}
        )
        valor_por_cache = _ler_valor_por_cache(base, forma, erros)
        if not erros.get("forma") and not erros.get("valor_por_cache"):
            _lembrar(
                mudancas,
                "forma",
                _rotulo_forma(cobranca.forma, cobranca.valor_por_cache),
                _rotulo_forma(forma, valor_por_cache),
            )
            cobranca.forma = forma
            cobranca.valor_por_cache = valor_por_cache
    if "observacao" in dados:
        cobranca.observacao = str(dados.get("observacao") or "").strip() or None
    _recusar_se(erros)
    cobranca.atualizado_em = now_sp()
    return cobranca, mudancas


def excluir(cobranca_id: int, quem: Quem) -> tuple[CobrancaDeMaterial, list[str]]:
    """Exclui a cobrança que ainda aguarda aprovação. Não comita.

    Returns:
        A cobrança excluída (para a auditoria) e os arquivos a apagar depois do commit.
    """
    from app.notificacoes.notificacoes_ops import apagar_por_entidade

    cobranca = _travada_ou_404(cobranca_id)
    situacao = situacao_de(cobranca, _quitado(cobranca.id))
    if situacao == SIT_CANCELADA:
        raise CobrancaErro("Esta cobrança já foi cancelada.", 409, "encerrada")
    if situacao != SIT_AGUARDANDO:
        raise CobrancaErro(
            "Cobrança aprovada não se exclui. Cancele, informando o motivo.", 409, "ja_aprovada"
        )
    if not pode_excluir(cobranca, situacao, quem):
        raise CobrancaErro("Sem permissão para excluir esta cobrança.", 403)
    arquivos = list(cobranca.fotos_list)
    apagar_por_entidade(ENTIDADE, cobranca.id)
    db.session.delete(cobranca)
    return cobranca, arquivos


def aprovar(cobranca_id: int, dados: dict, quem: Quem) -> CobrancaDeMaterial:
    """Aprova a cobrança com o valor que o Superadmin conferiu. Não comita.

    O corpo traz o valor que fica aprovado (obrigatório): quem aprova diz o número, não herda o que
    não leu. Forma e valor por cachê são opcionais.

    Raises:
        CobrancaErro: 409 `ja_aprovada` (outro Superadmin aprovou antes) ou `encerrada` (cancelada).
    """
    from app.notificacoes.notificacoes_ops import marcar_lidas_por_entidade

    cobranca = _travada_ou_404(cobranca_id)
    if cobranca.cancelada_em is not None:
        raise CobrancaErro("Esta cobrança foi cancelada.", 409, "encerrada")
    if cobranca.aprovada_em is not None:
        raise CobrancaErro("Esta cobrança já foi aprovada.", 409, "ja_aprovada")
    erros: dict[str, str] = {}
    valor = _ler_valor_total(dados, erros)
    forma = _ler_forma(dados, erros) if "forma" in dados else cobranca.forma
    base = dados if "valor_por_cache" in dados else {"valor_por_cache": cobranca.valor_por_cache}
    valor_por_cache = _ler_valor_por_cache(base, forma, erros)
    _recusar_se(erros)
    agora = now_sp()
    cobranca.valor = valor
    cobranca.forma = forma
    cobranca.valor_por_cache = valor_por_cache
    cobranca.aprovada_em = agora
    cobranca.aprovada_por = quem.user_id
    cobranca.aprovada_por_nome = (quem.nome or "—")[:120]
    cobranca.atualizado_em = agora
    marcar_lidas_por_entidade(ENTIDADE, cobranca.id)
    return cobranca


def cancelar(cobranca_id: int, motivo: Any, quem: Quem) -> CobrancaDeMaterial:
    """Cancela a cobrança (aguardando ou em aberto), com motivo. Não comita.

    O desconto previsto deixa de existir (a cobrança sai de `prever`); os lançamentos já gravados
    ficam como histórico da cobrança cancelada.
    """
    from app.notificacoes.notificacoes_ops import marcar_lidas_por_entidade

    cobranca = _travada_ou_404(cobranca_id)
    situacao = situacao_de(cobranca, _quitado(cobranca.id))
    if situacao in (SIT_QUITADA, SIT_CANCELADA):
        raise CobrancaErro("Esta cobrança já está encerrada.", 409, "encerrada")
    texto = str(motivo or "").strip()
    if not texto:
        raise CobrancaErro(
            "Informe o motivo do cancelamento.", 400, fields={"motivo": "Informe o motivo."}
        )
    agora = now_sp()
    cobranca.cancelada_em = agora
    cobranca.cancelada_por = quem.user_id
    cobranca.cancelada_por_nome = (quem.nome or "—")[:120]
    cobranca.cancelamento_motivo = texto
    cobranca.atualizado_em = agora
    marcar_lidas_por_entidade(ENTIDADE, cobranca.id)
    return cobranca


# ── Fotos ──────────────────────────────────────────────────────────────────────────────────────


def conferir_pode_anexar(cobranca_id: int, quem: Quem) -> CobrancaDeMaterial:
    """Trava a cobrança e confere papel, estado e limite ANTES de o arquivo ir para o disco."""
    cobranca = _travada_ou_404(cobranca_id)
    situacao = situacao_de(cobranca, _quitado(cobranca.id))
    if not pode_alterar(cobranca, situacao, quem):
        raise CobrancaErro("Sem permissão para alterar esta cobrança.", 403)
    if len(cobranca.fotos_list) >= MAX_FOTOS:
        raise CobrancaErro(
            f"A cobrança aceita até {MAX_FOTOS} fotos.",
            400,
            fields={"foto": f"Limite de {MAX_FOTOS} fotos."},
        )
    return cobranca


def adicionar_foto(cobranca: CobrancaDeMaterial, url: str) -> None:
    """Guarda o caminho devolvido por `storage.save_file`. A cobrança já vem travada."""
    cobranca.fotos = json.dumps([*cobranca.fotos_list, url])
    cobranca.atualizado_em = now_sp()


def remover_foto(cobranca_id: int, url: Any, quem: Quem) -> CobrancaDeMaterial:
    """Tira a foto da cobrança. Não comita; quem chama apaga o arquivo depois do commit."""
    cobranca = _travada_ou_404(cobranca_id)
    situacao = situacao_de(cobranca, _quitado(cobranca.id))
    if not pode_alterar(cobranca, situacao, quem):
        raise CobrancaErro("Sem permissão para alterar esta cobrança.", 403)
    fotos = cobranca.fotos_list
    if url not in fotos:
        raise CobrancaErro("Foto não encontrada.", 404)
    cobranca.fotos = json.dumps([f for f in fotos if f != url])
    cobranca.atualizado_em = now_sp()
    return cobranca


# ── Pagamento direto ───────────────────────────────────────────────────────────────────────────


def registrar_pagamento(
    cobranca_id: int, valor: Any, data: date, quem: Quem
) -> tuple[CobrancaDeMaterial, CobrancaMaterialLancamento]:
    """Lança um pagamento direto da pessoa à Manto. Não comita.

    O comprovante é do endpoint (`lancamento.comprovante` recebe o retorno de `save_file`).

    Raises:
        CobrancaErro: 409 quando a cobrança não está em aberto; 400 `fields.valor` quando o valor é
            zero ou passa do que falta.
    """
    cobranca = _travada_ou_404(cobranca_id)
    quitado = _quitado(cobranca.id)
    situacao = situacao_de(cobranca, quitado)
    if situacao != SIT_ABERTA:
        raise CobrancaErro(
            "Só cobrança em aberto recebe pagamento.",
            409,
            "encerrada" if situacao in (SIT_QUITADA, SIT_CANCELADA) else "nao_esta_em_aberto",
        )
    pago = _ler_valor(valor)
    saldo = saldo_de(cobranca, quitado)
    if pago is None or pago <= _ZERO:
        raise CobrancaErro(
            "Informe o valor pago.", 400, fields={"valor": "Informe um valor maior que zero."}
        )
    if pago > saldo:
        mensagem = f"Passa do que falta: {format_brl(saldo, prefix=True)}."
        raise CobrancaErro(mensagem, 400, fields={"valor": mensagem})
    lancamento = CobrancaMaterialLancamento(
        cobranca_id=cobranca.id,
        tipo=LANC_PAGAMENTO,
        valor=pago,
        data=data,
        autor_id=quem.user_id,
        autor_nome=(quem.nome or "—")[:120],
        criado_em=now_sp(),
    )
    db.session.add(lancamento)
    db.session.flush()
    return cobranca, lancamento


def excluir_pagamento(
    cobranca_id: int, lancamento_id: int
) -> tuple[CobrancaDeMaterial, CobrancaMaterialLancamento]:
    """Exclui um pagamento direto lançado por engano; a quitada reabre. Não comita.

    O desconto em cachê não sai por aqui: desfaz-se voltando o cachê a Não pago.
    """
    cobranca = _travada_ou_404(cobranca_id)
    lancamento = CobrancaMaterialLancamento.query.filter_by(
        id=lancamento_id, cobranca_id=cobranca.id
    ).first()
    if lancamento is None:
        raise CobrancaErro("Pagamento não encontrado.", 404)
    if lancamento.tipo != LANC_PAGAMENTO:
        raise CobrancaErro(
            "O desconto em cachê é desfeito voltando o cachê a Não pago na Planilha de Pagamentos.",
            409,
            "e_desconto",
        )
    if cobranca.cancelada_em is not None:
        raise CobrancaErro("Esta cobrança foi cancelada.", 409, "encerrada")
    db.session.delete(lancamento)
    db.session.flush()
    return cobranca, lancamento


# ── Desconto nos cachês: previsto e gravado ────────────────────────────────────────────────────


def _vagas_nao_pagas(talento_ids: set[int]) -> list[Any]:
    """Os cachês Não pagos dessas pessoas que a Planilha mostra, do evento mais antigo ao mais novo.

    Mesma consulta da Planilha (`_pagamentos_roles_entre`, com import tardio pelo ciclo com
    `routes`, como o `atrasados_ops`), de `PLANILHA_ATRASADOS_DESDE` em diante: antes desse corte há
    vaga "Não paga" de dado velho que a Planilha não mostra, e ela engoliria o desconto previsto.
    Devolve colunas, não entidades — leitura sempre fresca, mesmo depois de uma trava.
    """
    from app.financeiro.routes import _pagamentos_roles_entre

    if not talento_ids:
        return []
    inicio = datetime.combine(PLANILHA_ATRASADOS_DESDE, datetime.min.time())
    return (
        _pagamentos_roles_entre(inicio, datetime(9999, 1, 1))
        .filter(
            EventRole.talent_id.in_(talento_ids),
            func.coalesce(EventRole.payment_status, NAO_PAGO) == NAO_PAGO,
        )
        .order_by(None)
        .order_by(CalendarEvent.start_at.asc(), EventRole.id.asc())
        .with_entities(
            EventRole.id, EventRole.talent_id, EventRole.cache_value, EventRole.cache_lancado
        )
        .all()
    )


def _distribuir(
    cobrancas: list[CobrancaDeMaterial], quitado: dict[int, Decimal], vagas: list[Any]
) -> dict[int, list[Parte]]:
    """Reparte o saldo das cobranças pelos cachês Não pagos de cada pessoa.

    A cobrança mais antiga desconta primeiro (aprovação, depois `id`). Cada vaga recebe de cada
    cobrança o menor entre o valor por cachê (ou o que resta do cachê), o saldo da cobrança e o que
    resta do cachê. A base do cachê é a do item da Planilha: `cache_lancado`, senão `cache_value`.
    """
    por_pessoa: dict[int, list[CobrancaDeMaterial]] = defaultdict(list)
    for c in sorted(cobrancas, key=lambda c: (c.aprovada_em, c.id)):
        por_pessoa[c.talento_id].append(c)
    saldos = {c.id: saldo_de(c, quitado.get(c.id, _ZERO)) for c in cobrancas}
    previsto: dict[int, list[Parte]] = {}
    for vaga in vagas:
        base = vaga.cache_lancado if vaga.cache_lancado is not None else vaga.cache_value
        resto = _dinheiro(base)
        for c in por_pessoa.get(vaga.talent_id, ()):
            if resto <= _ZERO:
                break
            saldo = saldos[c.id]
            if saldo <= _ZERO:
                continue
            limite = _dinheiro(c.valor_por_cache) if c.valor_por_cache is not None else resto
            valor = min(limite, saldo, resto)
            if valor <= _ZERO:
                continue
            previsto.setdefault(vaga.id, []).append(Parte(c.id, c.material, valor))
            saldos[c.id] = saldo - valor
            resto -= valor
    return previsto


def _descontam(cobrancas: list[CobrancaDeMaterial]) -> list[CobrancaDeMaterial]:
    return [
        c
        for c in cobrancas
        if c.aprovada_em is not None
        and c.cancelada_em is None
        and c.forma == FORMA_DESCONTO
        and c.talento_id is not None
    ]


def prever(talento_ids: set[int] | None = None) -> dict[int, list[Parte]]:
    """O desconto previsto de cada cachê Não pago: `{event_role_id: [Parte, …]}`.

    Args:
        talento_ids: Só estas pessoas; `None` = todas as que têm cobrança em aberto com desconto.
    """
    q = CobrancaDeMaterial.query.filter(
        CobrancaDeMaterial.aprovada_em.isnot(None),
        CobrancaDeMaterial.cancelada_em.is_(None),
        CobrancaDeMaterial.forma == FORMA_DESCONTO,
        CobrancaDeMaterial.talento_id.isnot(None),
    )
    if talento_ids is not None:
        if not talento_ids:
            return {}
        q = q.filter(CobrancaDeMaterial.talento_id.in_(talento_ids))
    cobrancas = q.all()
    if not cobrancas:
        return {}
    quitado = quitados([c.id for c in cobrancas])
    abertas = [c for c in cobrancas if saldo_de(c, quitado.get(c.id, _ZERO)) > _ZERO]
    if not abertas:
        return {}
    return _distribuir(abertas, quitado, _vagas_nao_pagas({c.talento_id for c in abertas}))


def descontos_gravados(role_ids: list[int]) -> dict[int, list[Parte]]:
    """Os descontos já gravados de cada vaga: `{event_role_id: [Parte, …]}`.

    Só conta o lançamento cuja cobrança é da pessoa que está na vaga agora: se a troca de pessoa
    escapou de `soltar_da_vaga` por alguma porta, quem entrou não herda o desconto de quem saiu.
    """
    if not role_ids:
        return {}
    linhas = (
        db.session.query(
            CobrancaMaterialLancamento.event_role_id,
            CobrancaMaterialLancamento.cobranca_id,
            CobrancaDeMaterial.material,
            CobrancaMaterialLancamento.valor,
        )
        .join(CobrancaDeMaterial, CobrancaDeMaterial.id == CobrancaMaterialLancamento.cobranca_id)
        .join(EventRole, EventRole.id == CobrancaMaterialLancamento.event_role_id)
        .filter(
            CobrancaMaterialLancamento.event_role_id.in_(role_ids),
            CobrancaMaterialLancamento.tipo == LANC_DESCONTO,
            CobrancaDeMaterial.talento_id == EventRole.talent_id,
        )
        .order_by(CobrancaMaterialLancamento.id.asc())
        .all()
    )
    gravados: dict[int, list[Parte]] = {}
    for role_id, cobranca_id, material, valor in linhas:
        gravados.setdefault(role_id, []).append(Parte(cobranca_id, material, _dinheiro(valor)))
    return gravados


def descontos_das_vagas(role_ids: list[int]) -> dict[int, DescontoDaVaga]:
    """O desconto de material de cada vaga, previsto (Não pago) ou gravado. Vaga sem desconto não vem."""
    if not role_ids:
        return {}
    vagas = (
        db.session.query(
            EventRole.id, EventRole.talent_id, func.coalesce(EventRole.payment_status, NAO_PAGO)
        )
        .filter(EventRole.id.in_(role_ids))
        .all()
    )
    nao_pagas = {rid: tid for rid, tid, situacao in vagas if situacao == NAO_PAGO and tid}
    lancadas = [rid for rid, _tid, situacao in vagas if situacao != NAO_PAGO]
    descontos: dict[int, DescontoDaVaga] = {}
    for rid, partes in descontos_gravados(lancadas).items():
        descontos[rid] = DescontoDaVaga(previsto=False, partes=partes)
    if nao_pagas:
        for rid, partes in prever(set(nao_pagas.values())).items():
            if rid in nao_pagas:
                descontos[rid] = DescontoDaVaga(previsto=True, partes=partes)
    return descontos


def vaga_tem_desconto(role_id: int) -> bool:
    """A vaga tem desconto de material, previsto ou gravado? (Portas Jinja: só recusam.)"""
    return role_id in descontos_das_vagas([role_id])


def _serializar_desconto(desconto: DescontoDaVaga) -> dict:
    return {
        "valor": float(desconto.valor),
        "previsto": desconto.previsto,
        "cobrancas": [
            {"id": p.cobranca_id, "material": p.material, "valor": float(p.valor)}
            for p in desconto.partes
        ],
    }


def anotar_itens(items: list[dict]) -> Decimal:
    """Põe o desconto de material no item de cachê da Planilha de Pagamentos (FR-008).

    Roda depois de todos os itens montados (os atrasados inclusive) e antes dos totais. No item com
    desconto, `cache_cheio` guarda o valor de antes e `amount` passa a ser o valor a pagar — os
    totais, a exportação e o lote do Cora somam `amount` e saem líquidos sem mudar de fórmula.
    Item sem desconto não é tocado. Muda os dicionários no lugar.

    Returns:
        A soma dos descontos dos itens (para `totals.desconto_material`).
    """
    ids = [i["id"] for i in items if i.get("type") == "cache"]
    descontos = descontos_das_vagas(ids)
    total = _ZERO
    if not descontos:
        return total
    for item in items:
        desconto = descontos.get(item.get("id")) if item.get("type") == "cache" else None
        if desconto is None or desconto.valor <= _ZERO:
            continue
        cheio = _dinheiro(item.get("amount"))
        item["cache_cheio"] = cheio
        item["amount"] = max(_ZERO, cheio - desconto.valor)
        item["desconto_material"] = _serializar_desconto(desconto)
        total += desconto.valor
    return total


def marcar_caches(
    role_ids: list[int],
    status: str,
    *,
    esperados: dict[int, Any] | None,
    autor_id: int | None,
    autor_nome: str,
    do_pacote: bool = False,
) -> dict[int, Marcacao]:
    """Grava a situação de pagamento das vagas e o desconto de material junto. Não comita.

    A função única das portas que marcam o cachê. Saindo de Não pago, o desconto previsto da vaga
    vira lançamento; voltando a Não pago, os lançamentos da vaga são apagados.

    Trava, nesta ordem e sempre por `id`, as cobranças de todas as pessoas envolvidas e depois as
    vagas; só então relê e decide (travar não relê). Travar tudo de uma vez evita o ciclo entre dois
    lotes que tocam as mesmas pessoas em ordem diferente, e é a trava da cobrança que garante que a
    soma dos lançamentos nunca passa do valor dela.

    Args:
        role_ids: As vagas.
        status: A situação nova (a mesma para todas).
        esperados: `{event_role_id: desconto que a tela mostrou}`; vaga ausente = 0. Se o previsto
            de agora é outro, a vaga é recusada (`desconto_mudou`): o Pix não pode sair com um valor
            e o sistema gravar outro. `None` = porta que não mostra desconto (página do evento): a
            vaga com desconto previsto é recusada (`desconto_material`) e vai para a Planilha.
        autor_id: Quem marcou.
        autor_nome: Nome de quem marcou.
        do_pacote: Só `valor_fechado_ops.marcar` passa `True` (feature 401), com todas as vagas da
            pessoa. Nas outras portas a vaga coberta é recusada (`valor_fechado`).

    Returns:
        `{event_role_id: Marcacao}` das vagas que existem.
    """
    ids = sorted({int(i) for i in role_ids})
    if not ids:
        return {}
    talentos = {
        tid
        for (tid,) in db.session.query(EventRole.talent_id).filter(EventRole.id.in_(ids)).all()
        if tid
    }
    travadas = _travar_cobrancas_de(talentos)
    roles = (
        EventRole.query.filter(EventRole.id.in_(ids))
        .order_by(EventRole.id.asc())
        .populate_existing()
        .with_for_update(of=EventRole)
        .all()
    )
    # A pessoa de uma vaga pode ter mudado entre a primeira leitura e a trava.
    novos = {r.talent_id for r in roles if r.talent_id} - talentos
    if novos:
        travadas += _travar_cobrancas_de(novos)

    saindo = [r for r in roles if (r.payment_status or NAO_PAGO) == NAO_PAGO and status != NAO_PAGO]
    previsto: dict[int, list[Parte]] = {}
    if saindo:
        abertas = _descontam(travadas)
        quitado = quitados([c.id for c in abertas])
        abertas = [c for c in abertas if saldo_de(c, quitado.get(c.id, _ZERO)) > _ZERO]
        if abertas:
            previsto = _distribuir(
                abertas, quitado, _vagas_nao_pagas({c.talento_id for c in abertas})
            )

    agora = now_sp()
    nome = (autor_nome or "—")[:120]
    resultado: dict[int, Marcacao] = {}
    for role in roles:
        anterior = role.payment_status or NAO_PAGO
        marcacao = Marcacao(role=role, anterior=anterior)
        resultado[role.id] = marcacao
        if role.valor_fechado_pessoa_id is not None and not do_pacote:
            marcacao.recusa = RECUSA_VALOR_FECHADO
            continue
        if anterior == NAO_PAGO and status != NAO_PAGO:
            partes = previsto.get(role.id, [])
            total = sum((p.valor for p in partes), _ZERO)
            if esperados is None:
                if total > _ZERO:
                    marcacao.recusa = RECUSA_PELA_PLANILHA
                    continue
            elif (_ler_valor(esperados.get(role.id)) or _ZERO) != total:
                marcacao.recusa = RECUSA_DESCONTO_MUDOU
                continue
            evento = role.event
            for parte in partes:
                db.session.add(
                    CobrancaMaterialLancamento(
                        cobranca_id=parte.cobranca_id,
                        tipo=LANC_DESCONTO,
                        valor=parte.valor,
                        data=agora.date(),
                        event_role_id=role.id,
                        event_id=role.event_id,
                        evento_titulo=((evento.title or "")[:255] or None) if evento else None,
                        evento_data=evento.start_at.date() if evento and evento.start_at else None,
                        personagem=(role.character_name or "")[:120] or None,
                        autor_id=autor_id,
                        autor_nome=nome,
                        criado_em=agora,
                    )
                )
            marcacao.desconto = total
        elif anterior != NAO_PAGO and status == NAO_PAGO:
            marcacao.desconto = _desfazer_da_vaga(role)
        role.payment_status = status
    db.session.flush()
    return resultado


def _travar_cobrancas_de(talento_ids: set[int]) -> list[CobrancaDeMaterial]:
    if not talento_ids:
        return []
    return (
        CobrancaDeMaterial.query.filter(CobrancaDeMaterial.talento_id.in_(talento_ids))
        .order_by(CobrancaDeMaterial.id.asc())
        .populate_existing()
        .with_for_update()
        .all()
    )


def _desfazer_da_vaga(role: Any) -> Decimal:
    """Apaga os descontos gravados da vaga (ela voltou a Não pago). Devolve o total desfeito."""
    lancamentos = (
        CobrancaMaterialLancamento.query.join(
            CobrancaDeMaterial, CobrancaDeMaterial.id == CobrancaMaterialLancamento.cobranca_id
        )
        .filter(
            CobrancaMaterialLancamento.event_role_id == role.id,
            CobrancaMaterialLancamento.tipo == LANC_DESCONTO,
            CobrancaDeMaterial.talento_id == role.talent_id,
        )
        .all()
    )
    total = _ZERO
    for lancamento in lancamentos:
        total += _dinheiro(lancamento.valor)
        db.session.delete(lancamento)
    return total


def soltar_da_vaga(role_id: int | None) -> int:
    """Desliga da vaga os descontos gravados (pessoa trocada, tirada ou vaga excluída). Não comita.

    O Pix líquido de quem saiu já foi, então o desconto fica na cobrança, com evento, personagem e
    data guardados em texto. Sem isso, quem entra na vaga herdaria o desconto de quem saiu.
    """
    if role_id is None:
        return 0
    return CobrancaMaterialLancamento.query.filter(
        CobrancaMaterialLancamento.event_role_id == role_id
    ).update({CobrancaMaterialLancamento.event_role_id: None}, synchronize_session=False)


# ── Leitura (página interna) ───────────────────────────────────────────────────────────────────


def _serializar_lancamento(lancamento: CobrancaMaterialLancamento) -> dict:
    return {
        "id": lancamento.id,
        "tipo": lancamento.tipo,
        "valor": float(lancamento.valor),
        "data": lancamento.data.isoformat() if lancamento.data else None,
        "evento_titulo": lancamento.evento_titulo,
        "evento_data": lancamento.evento_data.isoformat() if lancamento.evento_data else None,
        "personagem": lancamento.personagem,
        "event_id": lancamento.event_id,
        "comprovante": lancamento.comprovante,
        "autor_nome": lancamento.autor_nome,
    }


def _lancamentos_de(cobranca_id: int) -> list[CobrancaMaterialLancamento]:
    return (
        CobrancaMaterialLancamento.query.filter_by(cobranca_id=cobranca_id)
        .order_by(CobrancaMaterialLancamento.data.asc(), CobrancaMaterialLancamento.id.asc())
        .all()
    )


def serializar(
    cobranca: CobrancaDeMaterial,
    quem: Quem,
    *,
    quitado: Decimal | None = None,
    sem_cache_a_pagar: bool = False,
    com_lancamentos: bool = False,
) -> dict:
    """A cobrança no formato da API interna.

    O histórico de lançamentos (e os comprovantes) só sai para Financeiro e Superadmin (FR-017):
    para os outros papéis a chave `lancamentos` nem vem.
    """
    if quitado is None:
        quitado = _quitado(cobranca.id)
    situacao = situacao_de(cobranca, quitado)
    dados: dict[str, Any] = {
        "id": cobranca.id,
        "talento_id": cobranca.talento_id,
        "talento_nome": cobranca.talento_nome,
        "material": cobranca.material,
        "tipo": cobranca.tipo,
        "event_id": cobranca.event_id,
        "evento_titulo": cobranca.evento_titulo,
        "evento_data": cobranca.evento_data.isoformat() if cobranca.evento_data else None,
        "valor": float(cobranca.valor),
        "quitado": float(quitado),
        "saldo": float(saldo_de(cobranca, quitado)) if situacao != SIT_CANCELADA else 0.0,
        "forma": cobranca.forma,
        "valor_por_cache": _num(cobranca.valor_por_cache),
        "situacao": situacao,
        "observacao": cobranca.observacao or "",
        "fotos": cobranca.fotos_list,
        "autor_nome": cobranca.autor_nome,
        "criado_em": cobranca.criado_em.isoformat() if cobranca.criado_em else None,
        "aprovada_em": cobranca.aprovada_em.isoformat() if cobranca.aprovada_em else None,
        "aprovada_por_nome": cobranca.aprovada_por_nome,
        "cancelada_em": cobranca.cancelada_em.isoformat() if cobranca.cancelada_em else None,
        "cancelada_por_nome": cobranca.cancelada_por_nome,
        "cancelamento_motivo": cobranca.cancelamento_motivo,
        "ciente_em": cobranca.ciente_em.isoformat() if cobranca.ciente_em else None,
        "sem_cache_a_pagar": sem_cache_a_pagar,
        "pode_alterar": pode_alterar(cobranca, situacao, quem),
        "pode_excluir": pode_excluir(cobranca, situacao, quem),
    }
    if com_lancamentos and quem.fin:
        dados["lancamentos"] = [_serializar_lancamento(x) for x in _lancamentos_de(cobranca.id)]
    return dados


def _sem_cache(cobrancas: list[CobrancaDeMaterial], quitado: dict[int, Decimal]) -> set[int]:
    """As cobranças em aberto com desconto cuja pessoa não tem cachê Não pago na Planilha."""
    abertas = [c for c in _descontam(cobrancas) if saldo_de(c, quitado.get(c.id, _ZERO)) > _ZERO]
    if not abertas:
        return set()
    com_cache = {
        v.talent_id
        for v in _vagas_nao_pagas({c.talento_id for c in abertas})
        if _dinheiro(v.cache_lancado if v.cache_lancado is not None else v.cache_value) > _ZERO
    }
    return {c.id for c in abertas if c.talento_id not in com_cache}


def listar(
    quem: Quem,
    *,
    situacao: str | None = None,
    talento_id: int | None = None,
    q: str | None = None,
) -> dict:
    """A lista da página "Cobranças de material", com os totais do topo e o que a pessoa pode fazer.

    Os totais são da casa inteira (não seguem o filtro): "quanto a equipe deve à Manto".
    """
    todas = CobrancaDeMaterial.query.order_by(
        CobrancaDeMaterial.criado_em.desc(), CobrancaDeMaterial.id.desc()
    ).all()
    quitado = quitados([c.id for c in todas])
    situacoes = {c.id: situacao_de(c, quitado.get(c.id, _ZERO)) for c in todas}
    abertas = [c for c in todas if situacoes[c.id] == SIT_ABERTA]
    aguardando = [c for c in todas if situacoes[c.id] == SIT_AGUARDANDO]

    termo = strip_accents_lower(q or "").strip()
    visiveis = [
        c
        for c in todas
        if (situacao not in SITUACOES or situacoes[c.id] == situacao)
        and (talento_id is None or c.talento_id == talento_id)
        and (
            not termo
            or termo in strip_accents_lower(c.talento_nome or "")
            or termo in strip_accents_lower(c.material or "")
        )
    ]
    sem_cache = _sem_cache(visiveis, quitado)
    return {
        "items": [
            serializar(
                c,
                quem,
                quitado=quitado.get(c.id, _ZERO),
                sem_cache_a_pagar=c.id in sem_cache,
            )
            for c in visiveis
        ],
        "totais": {
            "em_aberto": float(
                sum((saldo_de(c, quitado.get(c.id, _ZERO)) for c in abertas), _ZERO)
            ),
            "aguardando": float(sum((_dinheiro(c.valor) for c in aguardando), _ZERO)),
            "quantidade_em_aberto": len(abertas),
            "quantidade_aguardando": len(aguardando),
        },
        "pode": {
            "aprovar": quem.superadmin,
            "cancelar": quem.superadmin,
            "registrar_pagamento": quem.fin,
            "ver_lancamentos": quem.fin,
        },
    }


def detalhar(cobranca_id: int, quem: Quem) -> dict | None:
    """A cobrança com o histórico (para quem pode ver), ou `None` se o id não existe."""
    cobranca = db.session.get(CobrancaDeMaterial, cobranca_id)
    if cobranca is None:
        return None
    quitado = _quitado(cobranca.id)
    return serializar(
        cobranca,
        quem,
        quitado=quitado,
        sem_cache_a_pagar=cobranca.id in _sem_cache([cobranca], {cobranca.id: quitado}),
        com_lancamentos=True,
    )


def buscar_pessoas(q: str | None) -> list[dict]:
    """Fichas de artista para o seletor do registro, pelo nome (sem acento)."""
    termo = strip_accents_lower(q or "").strip()
    consulta = Talent.query
    if termo:
        consulta = consulta.filter(
            or_(
                unaccent_lower_sql(Talent.full_name).contains(termo),
                unaccent_lower_sql(Talent.artistic_name).contains(termo),
            )
        )
    talentos = consulta.order_by(Talent.full_name.asc()).limit(LIMITE_PESSOAS).all()
    return [{"id": t.id, "nome": t.full_name, "foto": t.photo_face_path or None} for t in talentos]


def eventos_da_pessoa(talento_id: int) -> list[dict]:
    """Os eventos em que a pessoa esteve (ou está) escalada, do mais recente ao mais antigo."""
    from app.calendar.routes import PRESENCE_CHARACTER

    agora = now_sp()
    linhas = (
        db.session.query(
            CalendarEvent.id, CalendarEvent.title, CalendarEvent.start_at, EventRole.character_name
        )
        .join(EventRole, EventRole.event_id == CalendarEvent.id)
        .filter(
            EventRole.talent_id == talento_id,
            EventRole.character_name != PRESENCE_CHARACTER,
            CalendarEvent.start_at >= agora - timedelta(days=EVENTOS_DIAS_ATRAS),
            CalendarEvent.start_at <= agora + timedelta(days=EVENTOS_DIAS_A_FRENTE),
        )
        .order_by(CalendarEvent.start_at.desc(), EventRole.id.asc())
        .all()
    )
    vistos: set[int] = set()
    eventos = []
    for event_id, titulo, inicio, personagem in linhas:
        if event_id in vistos:
            continue
        vistos.add(event_id)
        eventos.append(
            {
                "event_id": event_id,
                "titulo": titulo,
                "data": inicio.date().isoformat() if inicio else None,
                "personagem": personagem,
            }
        )
    return eventos


# ── Portal do Artista ──────────────────────────────────────────────────────────────────────────


def do_portal(talento_id: int) -> dict:
    """As cobranças aprovadas da pessoa (em aberto, quitadas e canceladas depois de aprovadas).

    Sem fotos, sem comprovante e sem nome de quem é da equipe: a pessoa vê o que é dela.
    """
    cobrancas = (
        CobrancaDeMaterial.query.filter(
            CobrancaDeMaterial.talento_id == talento_id,
            CobrancaDeMaterial.aprovada_em.isnot(None),
        )
        .order_by(CobrancaDeMaterial.aprovada_em.desc(), CobrancaDeMaterial.id.desc())
        .all()
    )
    quitado = quitados([c.id for c in cobrancas])
    itens = []
    em_aberto = _ZERO
    for c in cobrancas:
        pago = quitado.get(c.id, _ZERO)
        situacao = situacao_de(c, pago)
        saldo = saldo_de(c, pago) if situacao != SIT_CANCELADA else _ZERO
        if situacao == SIT_ABERTA:
            em_aberto += saldo
        itens.append(
            {
                "id": c.id,
                "material": c.material,
                "tipo": c.tipo,
                "evento_titulo": c.evento_titulo,
                "evento_data": c.evento_data.isoformat() if c.evento_data else None,
                "valor": float(c.valor),
                "quitado": float(pago),
                "saldo": float(saldo),
                "forma": c.forma,
                "valor_por_cache": _num(c.valor_por_cache),
                "situacao": situacao,
                "aprovada_em": c.aprovada_em.isoformat() if c.aprovada_em else None,
                "ciente_em": c.ciente_em.isoformat() if c.ciente_em else None,
                "lancamentos": [
                    {
                        "tipo": x.tipo,
                        "valor": float(x.valor),
                        "data": x.data.isoformat() if x.data else None,
                        "evento_titulo": x.evento_titulo,
                        "personagem": x.personagem,
                    }
                    for x in _lancamentos_de(c.id)
                ],
            }
        )
    return {"items": itens, "em_aberto": float(em_aberto)}


def dar_ciencia(talento_id: int, cobranca_id: int) -> datetime | None:
    """Grava o "Estou ciente" da pessoa, uma vez. Não comita.

    Returns:
        A data da ciência (a primeira, se já havia), ou `None` quando a cobrança não é da pessoa ou
        ainda não foi aprovada — o endpoint responde 404 nos dois casos.
    """
    cobranca = (
        db.session.query(CobrancaDeMaterial)
        .filter(
            CobrancaDeMaterial.id == cobranca_id,
            CobrancaDeMaterial.talento_id == talento_id,
            CobrancaDeMaterial.aprovada_em.isnot(None),
        )
        .populate_existing()
        .with_for_update()
        .first()
    )
    if cobranca is None:
        return None
    if cobranca.ciente_em is None:
        cobranca.ciente_em = now_sp()
    return cobranca.ciente_em


def descontos_do_talento(talento_id: int) -> dict[int, DescontoDaVaga]:
    """O desconto de material de cada vaga da pessoa, gravado ou previsto (Portal, R8)."""
    linhas = (
        db.session.query(
            CobrancaMaterialLancamento.event_role_id,
            CobrancaMaterialLancamento.cobranca_id,
            CobrancaDeMaterial.material,
            CobrancaMaterialLancamento.valor,
        )
        .join(CobrancaDeMaterial, CobrancaDeMaterial.id == CobrancaMaterialLancamento.cobranca_id)
        .join(EventRole, EventRole.id == CobrancaMaterialLancamento.event_role_id)
        .filter(
            CobrancaDeMaterial.talento_id == talento_id,
            EventRole.talent_id == talento_id,
            CobrancaMaterialLancamento.tipo == LANC_DESCONTO,
        )
        .order_by(CobrancaMaterialLancamento.id.asc())
        .all()
    )
    descontos: dict[int, DescontoDaVaga] = {}
    for role_id, cobranca_id, material, valor in linhas:
        descontos.setdefault(role_id, DescontoDaVaga(previsto=False)).partes.append(
            Parte(cobranca_id, material, _dinheiro(valor))
        )
    for role_id, partes in prever({talento_id}).items():
        descontos.setdefault(role_id, DescontoDaVaga(previsto=True, partes=partes))
    return descontos
