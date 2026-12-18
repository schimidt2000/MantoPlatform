"""Aviso ao grupo do WhatsApp (feature 392) — endpoints finos sobre `aviso_grupo_ops`.

RBAC: quem edita o evento (`_CAN_EDIT_EVENT`: Casting, Figurino, Comercial, Financeiro,
Superadmin), checado no início de cada view. As opções nunca levam dinheiro (o verify confere).
"""

from __future__ import annotations

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app.api import api_bp
from app.api.agenda_write import _can_edit_event
from app.api_utils import api_login_required, json_error, trava_do_cancelado
from app.calendar.aviso_grupo_ops import (
    AvisoGrupoErro,
    gravar_aviso,
    opcoes_do_aviso,
    serializar_aviso,
)
from app.models import CalendarEvent, db


@api_bp.route("/events/<int:event_id>/aviso-grupo", methods=["GET"])
@api_login_required
def api_aviso_grupo_opcoes(event_id: int) -> Any:
    """Opções da janela "Avisar grupo": personagens, fotos sugeridas, textos limpos, último aviso."""
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    return jsonify(opcoes_do_aviso(event))


@api_bp.route("/events/<int:event_id>/aviso-grupo", methods=["POST"])
@api_login_required
def api_aviso_grupo_gravar(event_id: int) -> Any:
    """Grava o aviso que foi (ou vai ser) colado no grupo. 409 no evento cancelado."""
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    try:
        aviso = gravar_aviso(
            event,
            request.get_json(silent=True),
            user_id=current_user.id,
            user_name=current_user.name,
        )
    except AvisoGrupoErro as exc:
        return json_error(str(exc), 400, exc.fields)
    db.session.commit()
    return jsonify({"aviso": serializar_aviso(aviso)}), 201
