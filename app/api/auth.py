"""Endpoints de autenticação da API JSON (`/api/auth/*`).

Reaproveita o mesmo mecanismo de sessão do Flask-Login usado pelo app Jinja (Q3: cookie
HttpOnly) — a única diferença é o formato de entrada/saída (JSON, sem redirect).
"""

from typing import Any

from flask import jsonify, request, session
from flask_login import current_user, login_user, logout_user
from werkzeug.wrappers import Response

from app import limiter
from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.app_celular import aparelho_ops, sessao
from app.constants import IMPERSONABLE_ROLES, RoleName
from app.models import SiteSetting, User
from app.session_cookies import marca_para_recolher_cookie_orfao


def _is_educamanto_responsavel(user: User) -> bool:
    """True se o usuário é o responsável EducaManto (feature 109).

    Mesma regra do context processor `inject_educamanto_responsavel_flag` do app
    Jinja — controla a visibilidade de Pipeline/Comissões no menu.
    """
    settings = SiteSetting.query.get(1)
    return bool(settings and settings.educamanto_seller_id == user.id)


def serialize_user(user: User) -> dict[str, Any]:
    """Serializa o usuário autenticado no formato de `data-model.md`.

    O papel efetivo respeita a impersonação de papel do SUPERADMIN (mesma semântica da
    view `home` e dos context processors do app Jinja). `is_real_superadmin` ignora a
    impersonação (controla a exibição do "Ver como" no shell — feature 173).
    """
    is_real_superadmin = any(r.name == RoleName.SUPERADMIN for r in user.roles)
    impersonate = session.get("impersonate_role") if is_real_superadmin else None
    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "roles": [r.name for r in user.roles],
        "is_superadmin": is_real_superadmin and not impersonate,
        "is_real_superadmin": is_real_superadmin,
        "impersonating": impersonate,
        "is_educamanto_responsavel": _is_educamanto_responsavel(user),
        # Feature 325: o item "Conversas" do menu só existe com o papel E o módulo ligado
        # (FR-015). Papel REAL, como o gate dos endpoints: o "Ver como" não abre a caixa.
        "conversas_ligadas": _conversas_ligadas(user),
        # Feature 363: "Meu ponto" só existe para quem tem jornada vigente, e "RH" para quem o
        # gere. Papel REAL nos dois: ninguém bate ponto nem abre atestado pelo "Ver como".
        **_flags_do_rh(user),
    }


def _flags_do_rh(user: User) -> dict[str, bool]:
    from app.rh.acesso import bate_ponto, pode_gerir_rh

    return {"bate_ponto": bate_ponto(user), "pode_gerir_rh": pode_gerir_rh(user)}


def _conversas_ligadas(user: User) -> bool:
    from app.conversas.acesso import pode_conversas
    from app.conversas.configuracao import canais_ligados

    # Feature 330: o WhatsApp ou o Instagram ligado já abre a caixa.
    return pode_conversas(user) and bool(canais_ligados())


@api_bp.route("/auth/login", methods=["POST"])
@limiter.limit("10 per minute")
def api_login() -> Any:
    """Autentica via JSON e abre a sessão de cookie."""
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""

    user = User.query.filter_by(email=email).first() if email else None
    if not user or not user.has_access or not user.check_password(password):
        return json_error("E-mail ou senha inválidos", 401)

    # Feature 386: o aplicativo de celular manda `aparelho` no próprio login, para não existir
    # sessão do app sem a linha do aparelho. Conferido antes de abrir a sessão.
    try:
        aparelho = (
            aparelho_ops.validar_aparelho(data["aparelho"])
            if data.get("aparelho") is not None
            else None
        )
    except aparelho_ops.AparelhoInvalido as exc:
        return json_error(exc.mensagem, 400, fields={exc.campo: exc.mensagem})

    session.clear()
    entrou = login_user(user)
    marca_para_recolher_cookie_orfao()
    corpo = serialize_user(user)
    if entrou:
        sessao.carimbar_senha()
        if aparelho is not None:
            corpo["app"] = sessao.abrir_no_aparelho(aparelho_ops.Dono(user_id=user.id), aparelho)
    return jsonify(corpo)


@api_bp.route("/auth/logout", methods=["POST"])
@api_login_required
def api_logout() -> Response:
    """Encerra a sessão atual. No aplicativo, cancela também o aparelho desta sessão."""
    if not sessao.soltar():
        logout_user()
    return Response(status=204)


@api_bp.route("/auth/me")
@api_login_required
def api_me() -> Any:
    """Retorna o usuário autenticado atual."""
    return jsonify(serialize_user(current_user))


def _require_real_superadmin() -> Any | None:
    """RBAC do "Ver como": só SUPERADMIN real pode simular papéis.

    Retorna a resposta de erro (403) ou ``None`` quando autorizado — padrão de
    RBAC por função das rotas de API (não reusa decorators de página).
    """
    if not any(r.name == RoleName.SUPERADMIN for r in current_user.roles):
        return json_error("Apenas administradores podem simular papéis", 403)
    return None


@api_bp.route("/auth/impersonate", methods=["POST"])
@api_login_required
def api_impersonate() -> Any:
    """Ativa a simulação de papel (feature 173 — mesmo estado do Jinja)."""
    denied = _require_real_superadmin()
    if denied is not None:
        return denied

    data = request.get_json(silent=True) or {}
    role = (data.get("role") or "").strip().upper()
    if role not in IMPERSONABLE_ROLES:
        return json_error("Papel inválido para simulação", 400)

    session["impersonate_role"] = role
    return jsonify(serialize_user(current_user))


@api_bp.route("/auth/impersonate", methods=["DELETE"])
@api_login_required
def api_impersonate_reset() -> Any:
    """Limpa a simulação de papel (idempotente)."""
    denied = _require_real_superadmin()
    if denied is not None:
        return denied

    session.pop("impersonate_role", None)
    return jsonify(serialize_user(current_user))
