"""Leituras do crédito da cliente (feature 400) — endpoints finos sobre `credito_ops` e `reducao_ops`.

RBAC: Comercial e Superadmin pelo papel real (`_can_request_delete`), a régua de quem usa o crédito.
"""

from __future__ import annotations

from typing import Any

from flask import jsonify, request

from app.api import api_bp
from app.api.agenda_write import _can_delete, _can_request_delete
from app.api_utils import api_login_required, json_error
from app.calendar import reducao_ops
from app.financeiro import credito_ops
from app.models import CalendarEvent, Client, ClientCredit, db


@api_bp.route("/creditos", methods=["GET"])
@api_login_required
def api_creditos() -> Any:
    """A página Créditos: os que vencem primeiro no topo. `?todos=1` traz também os zerados."""
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    lista = credito_ops.listar(com_saldo=request.args.get("todos") != "1")
    return jsonify({**lista, "pode_decidir": _can_delete()})


@api_bp.route("/creditos/<int:credito_id>", methods=["GET"])
@api_login_required
def api_credito(credito_id: int) -> Any:
    """O crédito com o extrato, os dados do certificado e a comissão que o encerramento geraria."""
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    credito = db.session.get(ClientCredit, credito_id)
    if credito is None:
        return json_error("Crédito não encontrado", 404)
    return jsonify({**credito_ops.detalhe(credito), "pode_decidir": _can_delete()})


@api_bp.route("/clientes/<int:client_id>/creditos", methods=["GET"])
@api_login_required
def api_creditos_da_cliente(client_id: int) -> Any:
    """Os créditos da ficha, com o saldo que ainda vale."""
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    if db.session.get(Client, client_id) is None:
        return json_error("Cliente não encontrada", 404)
    return jsonify({**credito_ops.da_cliente(client_id), "pode_decidir": _can_delete()})


@api_bp.route("/events/<int:event_id>/credito", methods=["GET"])
@api_login_required
def api_credito_do_evento(event_id: int) -> Any:
    """O bloco de crédito e o de redução da página do evento."""
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_request_delete():
        return json_error("Sem permissão", 403)
    pedido = reducao_ops.pendente(event.id)
    return jsonify(
        {
            **credito_ops.do_evento(event),
            "reducao": {
                "motivo_de_nao_reduzir": reducao_ops.motivo_de_nao_reduzir(event),
                "pedido": reducao_ops.serializar(pedido, ver_pix=True) if pedido else None,
            },
            "pode_decidir": _can_delete(),
        }
    )
