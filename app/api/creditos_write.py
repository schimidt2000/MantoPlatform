"""Escritas do crédito da cliente e da redução da festa (feature 400) — endpoints finos.

RBAC pelo papel real: usar, desfazer e pedir a redução são do Comercial e do Superadmin
(`_can_request_delete`); reduzir, recusar o pedido, prorrogar, devolver e encerrar, só do Superadmin
(`_can_delete`). O núcleo (`credito_ops`, `reducao_ops`) trava, valida, grava e commita.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from flask import jsonify, request
from flask_login import current_user
from sqlalchemy.exc import DBAPIError

from app.api import api_bp
from app.api.agenda_write import (
    _can_delete,
    _can_request_delete,
    _recusa_do_banco,
    _recusa_do_cancelado,
)
from app.api_utils import api_login_required, json_error
from app.calendar import reducao_ops
from app.calendar.cancel_ops import CancelValidationError
from app.financeiro import credito_ops
from app.models import CalendarEvent, ClientCredit, db


def _corpo() -> dict[str, Any]:
    corpo = request.get_json(silent=True)
    return corpo if isinstance(corpo, dict) else {}


def _executar(acao: Callable[[], Any]) -> Any:
    """Roda o núcleo e traduz as recusas; devolve a resposta pronta."""
    try:
        return jsonify(acao())
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)


# ── a redução da festa ─────────────────────────────────────────────────────────────────────────


@api_bp.route("/events/<int:event_id>/reducao/previa", methods=["POST"])
@api_login_required
def api_reducao_previa(event_id: int) -> Any:
    """O que a redução faria com a venda, a sobra, a comissão e o BV. Não grava."""
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    return _executar(lambda: reducao_ops.previa(event, _corpo()))


@api_bp.route("/events/<int:event_id>/reducao/pedido", methods=["POST"])
@api_login_required
def api_reducao_pedir(event_id: int) -> Any:
    """O Comercial pede a redução; nada muda na venda até o Superadmin decidir."""
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_request_delete():
        return json_error("Sem permissão", 403)

    def _pedir() -> dict[str, Any]:
        linha = reducao_ops.pedir(event, _corpo(), current_user)
        return {"ok": True, "pedido": reducao_ops.serializar(linha, ver_pix=True)}

    return _executar(_pedir)


@api_bp.route("/events/<int:event_id>/reducao/pedido", methods=["DELETE"])
@api_login_required
def api_reducao_recusar(event_id: int) -> Any:
    """O Superadmin recusa o pedido. Corpo `{motivo?}`."""
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    def _recusar() -> dict[str, Any]:
        reducao_ops.recusar(event, current_user, _corpo().get("motivo"))
        return {"ok": True}

    return _executar(_recusar)


@api_bp.route("/events/<int:event_id>/reducao", methods=["POST"])
@api_login_required
def api_reduzir(event_id: int) -> Any:
    """Reduz a festa (e fecha o pedido pendente). Corpo `{venda_nova, motivo, credito?: {valor,
    validade?}, devolucao?: {valor, nome, pix}, venda_esperada?}`."""
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    def _reduzir() -> dict[str, Any]:
        feito = reducao_ops.reduzir(event, _corpo(), current_user)
        credito = feito["credito"]
        return {
            "ok": True,
            "credito": credito_ops.serializar(credito) if credito is not None else None,
            "gasto_id": feito["gasto_id"],
            "avisos": feito["avisos"],
        }

    return _executar(_reduzir)


# ── usar o crédito ─────────────────────────────────────────────────────────────────────────────


@api_bp.route("/creditos/<int:credito_id>/usar", methods=["POST"])
@api_login_required
def api_credito_usar(credito_id: int) -> Any:
    """Aplica o crédito numa festa da mesma cliente. Corpo `{event_id, valor}`."""
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    corpo = _corpo()
    event_id = corpo.get("event_id")
    if not isinstance(event_id, int) or isinstance(event_id, bool):
        return json_error("Informe o evento.", 400, fields={"event_id": "Informe o evento."})
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    def _usar() -> dict[str, Any]:
        credito_ops.usar(credito_id, event, corpo.get("valor"), current_user)
        credito = db.session.get(ClientCredit, credito_id)
        return {"ok": True, "credito": credito_ops.serializar(credito)}

    return _executar(_usar)


@api_bp.route("/creditos/usos/<int:move_id>/desfazer", methods=["POST"])
@api_login_required
def api_credito_desfazer(move_id: int) -> Any:
    """Tira o crédito da festa; o valor volta ao saldo."""
    if not _can_request_delete():
        return json_error("Sem permissão", 403)

    def _desfazer() -> dict[str, Any]:
        credito = credito_ops.desfazer_uso(move_id, current_user)
        return {"ok": True, "credito": credito_ops.serializar(credito)}

    return _executar(_desfazer)


# ── o que o Superadmin decide sobre o saldo ────────────────────────────────────────────────────


@api_bp.route("/creditos/<int:credito_id>/prorrogar", methods=["POST"])
@api_login_required
def api_credito_prorrogar(credito_id: int) -> Any:
    """Muda a validade. Corpo `{validade}`."""
    if not _can_delete():
        return json_error("Sem permissão", 403)
    return _executar(
        lambda: credito_ops.detalhe(
            credito_ops.prorrogar(credito_id, _corpo().get("validade"), current_user)
        )
    )


@api_bp.route("/creditos/<int:credito_id>/devolver", methods=["POST"])
@api_login_required
def api_credito_devolver(credito_id: int) -> Any:
    """Devolve o saldo ou parte dele. Corpo `{valor, nome, pix, motivo?}`. O PIX sai pela Planilha."""
    if not _can_delete():
        return json_error("Sem permissão", 403)
    return _executar(
        lambda: credito_ops.detalhe(credito_ops.devolver(credito_id, _corpo(), current_user))
    )


@api_bp.route("/creditos/<int:credito_id>/encerrar", methods=["POST"])
@api_login_required
def api_credito_encerrar(credito_id: int) -> Any:
    """Encerra o saldo sem uso: vira receita e gera comissão. Corpo `{motivo}`."""
    if not _can_delete():
        return json_error("Sem permissão", 403)
    return _executar(
        lambda: credito_ops.detalhe(
            credito_ops.encerrar(credito_id, _corpo().get("motivo"), current_user)
        )
    )
