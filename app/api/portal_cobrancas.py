"""Cobranças de material no Portal do Artista (feature 399).

A pessoa vê as cobranças aprovadas em nome dela (o que foi, quanto é, quanto já foi quitado e quanto
falta) e pode marcar "Estou ciente". RBAC = dona do recurso: toda consulta filtra pelo `talent_id`
da sessão, nunca por um id vindo do cliente; cobrança de outra pessoa responde 404, não 403, para
não confirmar que ela existe. A ciência é só registro — o desconto não espera por ela (decisão do
dono, 21/12/2026).
"""

from typing import Any

from flask import jsonify

from app import db
from app.api import api_bp
from app.api.portal_auth import current_talent, portal_api_login_required
from app.api_utils import json_error
from app.financeiro import cobranca_material_ops


@api_bp.route("/portal/cobrancas-de-material")
@portal_api_login_required
def api_portal_cobrancas_material() -> Any:
    """As cobranças aprovadas da pessoa logada, com o total em aberto."""
    return jsonify(cobranca_material_ops.do_portal(current_talent().id))


@api_bp.route("/portal/cobrancas-de-material/<int:cobranca_id>/ciente", methods=["POST"])
@portal_api_login_required
def api_portal_cobranca_material_ciente(cobranca_id: int) -> Any:
    """Grava o "Estou ciente" da pessoa. Repetir não muda a data."""
    ciente_em = cobranca_material_ops.dar_ciencia(current_talent().id, cobranca_id)
    if ciente_em is None:
        db.session.rollback()
        return json_error("Cobrança não encontrada.", 404)
    db.session.commit()
    return jsonify({"id": cobranca_id, "ciente_em": ciente_em.isoformat()})
