"""ISS retido pelo tomador (feature 397).

Shopping e associação de lojistas pagam a nota fiscal já sem o ISS: a nota o traz como "retido pelo
tomador" e são eles que o recolhem. O valor mora em cada comprovante (`EventPayment.iss_retido`) e
conta para o **saldo** da venda sem ser dinheiro recebido: quem decide "quanto falta" soma
recebido + ISS retido (`cobranca_ops.VendaResumo.coberto`). A decisão e as alternativas estão em
`docs/decisoes/2026-12-21-iss-retido-mora-no-comprovante.md`.

Não confundir com o **retido do cancelamento** (`cancel_ops`: o que a Manto fica, pago − devolvido).
O evento cancelado não lê nada daqui.

Módulo puro: não usa `flask.request` e não comita. Dinheiro em `Decimal`.
"""

from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import TYPE_CHECKING, Any

from sqlalchemy import func

from app import db
from app.constants import (
    ISS_ALIQUOTA_MAXIMA,
    MSG_ISS_RETIDO_ACIMA_DO_TETO,
    MSG_ISS_RETIDO_EM_CORTESIA,
    MSG_ISS_RETIDO_INVALIDO,
    MSG_ISS_RETIDO_NO_CANCELADO,
    MSG_ISS_RETIDO_SEM_VENDA,
)
from app.models import CalendarEvent, EventPayment
from app.money import format_brl

if TYPE_CHECKING:
    from app.financeiro.cobranca_ops import VendaResumo

CAMPO = "iss_retido"
_CENTAVO = Decimal("0.01")

# "A requisição não falou de ISS retido": o comprovante fica como está. É o que a tela antiga manda
# na janela de deploy (só o valor) — sem a sentinela, corrigir o valor apagaria a retenção. É o
# `...` do Python para ser o padrão de `cancel_ops.gravar_comprovante_no_grupo` sem import no topo.
MANTER: Any = ...


class IssRetidoInvalido(ValueError):
    """O valor informado não é dinheiro válido (texto, negativo, infinito)."""


def normalizar(bruto: Any) -> Decimal | None:
    """Valor informado → `Decimal` de 2 casas, ou `None` para "sem retenção".

    Vazio, `None` e zero viram `None`: a coluna nunca guarda zero.

    Raises:
        IssRetidoInvalido: texto que não é número, booleano, negativo ou não finito.
    """
    if bruto is None or (isinstance(bruto, str) and not bruto.strip()):
        return None
    if isinstance(bruto, bool):
        raise IssRetidoInvalido(MSG_ISS_RETIDO_INVALIDO)
    try:
        valor = Decimal(str(bruto).strip())
    except InvalidOperation as exc:
        raise IssRetidoInvalido(MSG_ISS_RETIDO_INVALIDO) from exc
    if not valor.is_finite() or valor < 0:
        raise IssRetidoInvalido(MSG_ISS_RETIDO_INVALIDO)
    valor = valor.quantize(_CENTAVO, rounding=ROUND_HALF_UP)
    return valor or None


def por_evento(ids: list[int]) -> dict[int, Decimal]:
    """ISS retido somado por evento (os comprovantes do próprio evento), numa consulta só.

    Só devolve os eventos que têm retenção: quem soma por cima confere `if mapa` e, sem retenção,
    não mexe em número nenhum (o `Decimal("0.00")` somado mudaria o expoente da DRE).
    """
    if not ids:
        return {}
    linhas = (
        db.session.query(EventPayment.event_id, func.sum(EventPayment.iss_retido))
        .filter(EventPayment.event_id.in_(ids), EventPayment.iss_retido.isnot(None))
        .group_by(EventPayment.event_id)
        .all()
    )
    return {evento_id: _dinheiro(total) for evento_id, total in linhas if total}


def por_venda(principais: list[int]) -> dict[int, Decimal]:
    """ISS retido somado por venda: os comprovantes de todos os eventos do grupo, pelo principal.

    A DRE lê por aqui: a retenção informada num outro dia do grupo é imposto da venda do principal.
    """
    if not principais:
        return {}
    venda_id = func.coalesce(CalendarEvent.group_leader_id, CalendarEvent.id)
    linhas = (
        db.session.query(venda_id, func.sum(EventPayment.iss_retido))
        .join(CalendarEvent, CalendarEvent.id == EventPayment.event_id)
        .filter(EventPayment.iss_retido.isnot(None), venda_id.in_(principais))
        .group_by(venda_id)
        .all()
    )
    return {principal_id: _dinheiro(total) for principal_id, total in linhas if total}


def cobertos(recebidos: dict[int, Any], ids: list[int]) -> dict[int, Any]:
    """O recebido por evento com o ISS retido de cada um somado por cima (em `Decimal`).

    Para os painéis que têm a própria soma de comprovantes por evento (Painel Financeiro e
    Dashboard Comercial). Sem retenção em nenhum dos eventos devolve o próprio `recebidos`: nenhum
    número muda, nem de tipo.
    """
    retidos = por_evento(ids)
    if not retidos:
        return recebidos
    somado = dict(recebidos)
    for evento_id, retido in retidos.items():
        somado[evento_id] = _dinheiro(somado.get(evento_id, 0)) + retido
    return somado


def teto_da_venda(valor: Decimal) -> Decimal:
    """O máximo de ISS retido que uma venda aceita: `ISS_ALIQUOTA_MAXIMA`% do valor dela."""
    return _dinheiro(Decimal(str(valor)) * ISS_ALIQUOTA_MAXIMA / Decimal("100"))


def motivo_da_recusa(
    venda: VendaResumo,
    evento: CalendarEvent,
    novo: Decimal,
    *,
    ignorar_pagamento_id: int | None = None,
) -> str | None:
    """Por que o ISS retido `novo` não pode ser gravado num comprovante de `evento`, ou `None`.

    Chamado sob a trava do grupo (`cancel_ops.travar_grupo`): o teto é uma soma sobre todos os
    comprovantes da venda, e dois lançamentos simultâneos passariam, cada um, sozinhos.

    Args:
        venda: A venda do evento, lida depois da trava.
        evento: O evento do comprovante (pode ser um outro dia do grupo).
        novo: O valor já normalizado, maior que zero.
        ignorar_pagamento_id: O comprovante que está sendo corrigido — o valor antigo dele sai da
            soma.
    """
    if evento.is_cancelled or venda.principal.is_cancelled:
        return MSG_ISS_RETIDO_NO_CANCELADO
    if venda.cortesia:
        return MSG_ISS_RETIDO_EM_CORTESIA
    if venda.sem_valor:
        return MSG_ISS_RETIDO_SEM_VENDA
    consulta = db.session.query(func.coalesce(func.sum(EventPayment.iss_retido), 0)).filter(
        EventPayment.event_id.in_([e.id for e in venda.eventos]),
        EventPayment.iss_retido.isnot(None),
    )
    if ignorar_pagamento_id is not None:
        consulta = consulta.filter(EventPayment.id != ignorar_pagamento_id)
    outros = _dinheiro(consulta.scalar())
    teto = teto_da_venda(venda.valor)
    if outros + novo > teto:
        return MSG_ISS_RETIDO_ACIMA_DO_TETO.format(
            pct=f"{ISS_ALIQUOTA_MAXIMA.normalize():f}", teto=format_brl(teto, prefix=True)
        )
    return None


def trecho_do_historico(valor: Decimal | None) -> str:
    """O pedaço que o histórico do evento ganha quando o comprovante tem ISS retido, ou vazio."""
    return f" (ISS retido {format_brl(valor, prefix=True)})" if valor else ""


def _dinheiro(valor: Any) -> Decimal:
    return Decimal(str(valor or 0)).quantize(_CENTAVO, rounding=ROUND_HALF_UP)
