"""Endpoints de LEITURA do RH (features 166 e 363).

RBAC: Superadmin real (`app/rh/acesso.pode_gerir_rh`), por `_require_rh()` no início de cada view.
O gate lê `user.roles`: o "Ver como" não abre nem fecha o RH (atestado é dado de saúde). O gate
antigo `has_permission("rh.view")` saiu na 363: a permissão nunca foi semeada.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app import db
from app.api import api_bp
from app.api_utils import api_login_required, json_error, json_recusa_rh
from app.models import User
from app.rh import ausencia_ops, cadastro_ops, ferias_ops, folgas_ops, rh_leitura
from app.rh.acesso import pode_gerir_rh
from app.rh.erros import RhRecusa


def _require_rh() -> Any | None:
    """Gate do RH: 403 para quem não é Superadmin real; ``None`` quando autorizado."""
    if not pode_gerir_rh(current_user):
        return json_error("Sem permissão", 403)
    return None


def _pessoa(pessoa_id: int) -> User | None:
    return db.session.get(User, pessoa_id)


@api_bp.route("/rh/dashboard")
@api_login_required
def api_rh_dashboard() -> Any:
    """Painel de RH: a sede, o total de pendências e se o usuário também gerencia usuários."""
    denied = _require_rh()
    if denied is not None:
        return denied
    return jsonify(rh_leitura.painel(current_user.has_permission("user.manage")))


@api_bp.route("/rh/pendencias")
@api_login_required
def api_rh_pendencias() -> Any:
    """Só o que pede decisão: pedidos de ajuste, ausências e dias que não fecharam."""
    denied = _require_rh()
    if denied is not None:
        return denied
    return jsonify({"pendencias": rh_leitura.pendencias()})


@api_bp.route("/rh/equipe")
@api_login_required
def api_rh_equipe() -> Any:
    """Quem tem salário vigente ou jornada, com jornada, ficha, férias e pendências."""
    denied = _require_rh()
    if denied is not None:
        return denied
    return jsonify({"pessoas": rh_leitura.equipe()})


@api_bp.route("/rh/pessoas/<int:pessoa_id>")
@api_login_required
def api_rh_pessoa(pessoa_id: int) -> Any:
    """O cadastro de RH de uma pessoa: jornadas, ficha de artista e regra de férias."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return json_error("Pessoa não encontrada.", 404)
    return jsonify(rh_leitura.pessoa_detalhe(pessoa))


@api_bp.route("/rh/pessoas/<int:pessoa_id>/ponto")
@api_login_required
def api_rh_ponto_da_pessoa(pessoa_id: int) -> Any:
    """O mês de uma pessoa, com as tentativas recusadas e as marcações anuladas."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return json_error("Pessoa não encontrada.", 404)
    return jsonify(rh_leitura.ponto_da_pessoa(pessoa, request.args.get("mes")))


@api_bp.route("/rh/ausencias")
@api_login_required
def api_rh_ausencias() -> Any:
    """As ausências da equipe; filtros opcionais `situacao` e `pessoa`."""
    denied = _require_rh()
    if denied is not None:
        return denied
    ausencias = ausencia_ops.listar(
        situacao=request.args.get("situacao") or None,
        pessoa_id=request.args.get("pessoa", type=int),
    )
    return jsonify({"ausencias": [ausencia_ops.serializar(a, com_pessoa=True) for a in ausencias]})


@api_bp.route("/rh/pessoas/<int:pessoa_id>/ferias")
@api_login_required
def api_rh_ferias(pessoa_id: int) -> Any:
    """As férias de uma pessoa, com autor de cada lançamento e os removidos."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return json_error("Pessoa não encontrada.", 404)
    return jsonify({"ferias": ferias_ops.resumo(pessoa, para_o_rh=True)})


@api_bp.route("/rh/dias-sem-expediente")
@api_login_required
def api_rh_dias_sem_expediente() -> Any:
    """Feriados e recessos de um ano (padrão: o corrente)."""
    denied = _require_rh()
    if denied is not None:
        return denied
    return jsonify({"dias": cadastro_ops.dias_sem_expediente(request.args.get("ano", type=int))})


@api_bp.route("/rh/folgas")
@api_login_required
def api_rh_folgas() -> Any:
    """Quem está fora entre ``inicio`` e ``fim`` (férias, ausência aceita de dia inteiro, dia sem
    expediente), para as faixas da agenda (feature 396). Nunca leva o motivo da ausência."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        folgas = folgas_ops.no_periodo(request.args.get("inicio"), request.args.get("fim"))
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"folgas": folgas})
