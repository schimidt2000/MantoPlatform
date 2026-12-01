"""Endpoints de LEITURA do ponto de cada um (feature 363).

RBAC: usuário logado com jornada vigente (`app/rh/acesso.bate_ponto`), sempre sobre os próprios
dados. Quem é "a pessoa" vem da sessão e nunca de id enviado pelo cliente; o "Ver como" não muda de
quem é o ponto (FR-044). Sem jornada vigente: 403.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.models import User
from app.rh import ausencia_ops, rh_leitura
from app.rh.acesso import bate_ponto


def _eu() -> User:
    """O usuário real da sessão, fora do proxy do Flask-Login."""
    return current_user._get_current_object()  # noqa: SLF001


def _require_ponto() -> Any | None:
    """Gate do ponto: 403 para quem não tem jornada vigente; ``None`` quando autorizado."""
    if not bate_ponto(_eu()):
        return json_error("O RH ainda não cadastrou a sua jornada.", 403)
    return None


@api_bp.route("/ponto/meu")
@api_login_required
def api_ponto_meu() -> Any:
    """O dia, a semana, o mês, os pedidos e as férias da própria pessoa."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    return jsonify(rh_leitura.meu_ponto(_eu(), request.args.get("mes")))


@api_bp.route("/ponto/eventos")
@api_login_required
def api_ponto_eventos_do_dia() -> Any:
    """Os eventos de um dia em que a própria pessoa está na escala, para vincular a um pedido de
    ajuste feito depois (sem sinal no local, batida esquecida). Sem ficha ligada: lista vazia."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    return jsonify({"eventos": rh_leitura.eventos_para_ajuste(_eu(), request.args.get("dia"))})


@api_bp.route("/ponto/ausencias")
@api_login_required
def api_ponto_ausencias() -> Any:
    """As ausências que a própria pessoa avisou (e as faltas que o RH registrou)."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    ausencias = ausencia_ops.da_pessoa(_eu().id)
    return jsonify({"ausencias": [ausencia_ops.serializar(a) for a in ausencias]})
