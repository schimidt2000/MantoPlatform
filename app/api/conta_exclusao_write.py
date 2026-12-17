"""Exclusão de conta pela API (feature 386, Entrega 3): o pedido nos três lugares e a lista do Superadmin.

Só RBAC e serialização; a regra mora em ``app.app_celular.exclusao_ops``. Contrato em
``specs/386-app-celular/contracts/api.md`` §3.
"""

from __future__ import annotations

from typing import Any

from flask import jsonify, request, session
from flask_login import current_user

from app import limiter
from app.api import api_bp
from app.api.auth import _require_real_superadmin
from app.api.portal_auth import current_talent
from app.api_utils import api_login_required, json_error
from app.app_celular import exclusao_ops, sessao
from app.app_celular.exclusao_ops import ErroDaExclusao


def _erro(exc: ErroDaExclusao) -> Any:
    campos = {exc.campo: exc.mensagem} if exc.campo else None
    return json_error(exc.mensagem, exc.status, fields=campos)


def _prazo(pedido) -> dict[str, str]:
    return {"prazo_em": pedido.prazo_em.date().isoformat()}


def _chave_do_artista() -> str:
    # Limite por conta, não por IP: a rede de um evento põe vários artistas no mesmo endereço.
    return f"excluir-conta:{session.get('talent_id') or request.remote_addr}"


@api_bp.route("/portal/conta/excluir", methods=["POST"])
@limiter.limit("5 per minute", key_func=_chave_do_artista)
def api_portal_excluir_conta() -> Any:
    """O artista confirma com a senha; o acesso é cortado na hora e a sessão acaba."""
    talento = current_talent()
    if talento is None:
        return json_error("Não autenticado", 401)
    corpo = request.get_json(silent=True) or {}
    senha = corpo.get("senha") if isinstance(corpo, dict) else None
    try:
        pedido = exclusao_ops.excluir_conta_do_artista(
            talento, senha if isinstance(senha, str) else ""
        )
    except ErroDaExclusao as exc:
        return _erro(exc)
    sessao.encerrar()
    return jsonify(_prazo(pedido))


@api_bp.route("/conta/pedido-de-exclusao", methods=["POST"])
@api_login_required
def api_conta_pedido_de_exclusao() -> Any:
    """Alguém da equipe pede a exclusão da própria conta. O acesso continua."""
    return jsonify(_prazo(exclusao_ops.pedir_pela_equipe(current_user)))


@api_bp.route("/publico/pedido-de-exclusao", methods=["POST"])
@limiter.limit("5 per minute")
def api_publico_pedido_de_exclusao() -> Any:
    """Página pública: mesma resposta exista a conta ou não; nunca bloqueia nem liga a ficha."""
    corpo = request.get_json(silent=True) or {}
    try:
        exclusao_ops.pedir_pela_pagina(
            corpo.get("identificacao") if isinstance(corpo, dict) else None
        )
    except ErroDaExclusao as exc:
        return _erro(exc)
    return jsonify({"recebido": True})


@api_bp.route("/admin/pedidos-de-exclusao")
@api_login_required
def api_admin_pedidos_de_exclusao() -> Any:
    negado = _require_real_superadmin()
    if negado is not None:
        return negado
    return jsonify({"pedidos": exclusao_ops.listar()})


@api_bp.route("/admin/pedidos-de-exclusao/<int:pedido_id>/<acao>", methods=["POST"])
@api_login_required
def api_admin_pedido_de_exclusao_acao(pedido_id: int, acao: str) -> Any:
    """``ligar``, ``concluir`` ou ``recusar`` um pedido. Só o Superadmin real ("Ver como" não conta)."""
    negado = _require_real_superadmin()
    if negado is not None:
        return negado
    corpo = request.get_json(silent=True) or {}
    if not isinstance(corpo, dict):
        corpo = {}
    try:
        if acao == "ligar":
            exclusao_ops.ligar(pedido_id, corpo.get("talent_id"), corpo.get("user_id"))
        elif acao == "concluir":
            exclusao_ops.concluir(pedido_id, current_user)
        elif acao == "recusar":
            exclusao_ops.recusar(pedido_id, corpo.get("motivo"))
        else:
            return json_error("Ação desconhecida.", 404)
    except ErroDaExclusao as exc:
        return _erro(exc)
    return jsonify({"ok": True})
