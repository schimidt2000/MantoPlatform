"""Endpoints de autenticação do Portal do Artista (feature 176).

Sessão própria do talento — reaproveita a MESMA chave de sessão (`talent_id`) já usada por
`app/talent_portal/routes.py` (Jinja legado), para que um talento autenticado numa versão
continue autenticado na outra (pesquisa em `research.md` §1). Auth por decorator (só verifica
sessão, não papel — Talent não tem RBAC), paridade de propósito com `api_login_required`.
"""

from collections.abc import Callable
from functools import wraps
from typing import Any

from flask import jsonify, request, session
from werkzeug.wrappers import Response

from app import limiter
from app.api import api_bp
from app.api_utils import json_error
from app.app_celular import aparelho_ops, sessao
from app.email_service import send_async, send_password_reset_email, send_welcome_email
from app.models import Talent
from app.session_cookies import marca_para_recolher_cookie_orfao
from app.talent_portal import portal_account_ops, portal_ops
from app.talent_portal.portal_links import portal_reset_url
from app.talent_portal.portal_account_ops import PortalAccountError


def current_talent() -> Talent | None:
    """Talento da sessão atual, ou `None` se não autenticado.

    Artista com o acesso bloqueado (pediu a exclusão da conta, feature 386) também é `None`: é o que
    derruba as sessões que ele já tinha abertas, no aplicativo e no navegador.
    """
    tid = session.get("talent_id")
    if not tid:
        return None
    talent = Talent.query.get(tid)
    if talent is None or talent.acesso_bloqueado_em is not None:
        return None
    return talent


def portal_api_login_required(view: Callable[..., Any]) -> Callable[..., Any]:
    """Exige sessão de talento válida, respondendo 401 JSON (mesmo padrão de `api_login_required`)."""

    @wraps(view)
    def wrapped(*args: Any, **kwargs: Any) -> Any:
        if current_talent() is None:
            return json_error("Não autenticado", 401)
        return view(*args, **kwargs)

    return wrapped


def _talent_to_dict(talent: Talent) -> dict:
    """Identidade + etapas de conta pendentes — o React roteia o onboarding a partir daqui."""
    aceite = portal_account_ops.aceite_do_termo_para_exibir(talent)
    return {
        "id": talent.id,
        "full_name": talent.full_name,
        "artistic_name": talent.artistic_name,
        "photo_face_url": portal_ops.portal_photo_url(talent.photo_face_path),
        "photo_full_url": portal_ops.portal_photo_url(talent.photo_full_path),
        "must_change_password": bool(talent.must_change_password),
        "terms_accepted": talent.terms_accepted_at is not None,
        # Horário de parede de São Paulo, em ISO ingênuo como o resto do portal: a tela do termo
        # mostra "você aceitou em ..." (a Jinja da 091 mostrava; a migração para React perdeu).
        "terms_accepted_at": aceite.isoformat() if aceite else None,
        "pending_steps": portal_account_ops.pending_account_steps(talent),
    }


def _account_error(exc: PortalAccountError, status: int = 400) -> tuple[Response, int]:
    """Traduz um `PortalAccountError` no envelope de erro padrão da API."""
    fields = {exc.field: exc.message} if exc.field else None
    return json_error(exc.message, status, fields=fields)


def _reset_url(token: str) -> str:
    """URL absoluta da tela de redefinição de senha enviada por e-mail.

    Prefere o portal React (`PORTAL_URL`, mesma base já usada pelos demais e-mails do portal);
    sem essa variável configurada, cai na rota Jinja legada — que continua funcionando, para o
    link não quebrar em ambientes onde o front novo ainda não foi publicado.

    O fallback usa `PUBLIC_BASE_URL` (valor fixo de config) e NÃO `url_for(_external=True)`:
    esse derivava o host do header `Host` da requisição, permitindo envenenar o link de
    redefinição enviado por e-mail.
    """
    return portal_reset_url(token)


@api_bp.route("/portal/auth/login", methods=["POST"])
@limiter.limit("10 per minute")
def api_portal_login() -> Any:
    data = request.get_json(silent=True) or {}
    login_value = data.get("login", "")
    password = data.get("password", "")

    talent = portal_ops.find_talent_by_login(login_value)
    # Artista bloqueado responde igual à senha errada: a tela de login não confirma que a conta
    # existe nem que há um pedido de exclusão em andamento.
    if (
        not talent
        or not talent.check_password(password)
        or talent.acesso_bloqueado_em is not None
    ):
        return json_error("CPF/e-mail ou senha incorretos.", 401)

    # Feature 386: o aplicativo manda `aparelho` no próprio login (ver `api_login`).
    try:
        aparelho = (
            aparelho_ops.validar_aparelho(data["aparelho"])
            if data.get("aparelho") is not None
            else None
        )
    except aparelho_ops.AparelhoInvalido as exc:
        return json_error(exc.mensagem, 400, fields={exc.campo: exc.mensagem})

    session.clear()
    session["talent_id"] = talent.id
    session.permanent = True
    sessao.carimbar_senha()
    marca_para_recolher_cookie_orfao()

    # `must_redirect_to_classic` (fatia 176) foi removido: troca de senha e aceite de termos são
    # telas React desde a 191 (`pending_steps`), e o portal Jinja deixou de ser destino de login —
    # o talento vai sempre para `/portal/*` do bundle React.
    corpo = _talent_to_dict(talent)
    if aparelho is not None:
        corpo["app"] = sessao.abrir_no_aparelho(aparelho_ops.Dono(talent_id=talent.id), aparelho)
    return jsonify(corpo)


# ── Fluxos de conta (feature 191) ──────────────────────────────────────────────


@api_bp.route("/portal/auth/first-access", methods=["POST"])
@limiter.limit("5 per minute")
def api_portal_first_access() -> Any:
    """Gera senha temporária e envia o e-mail de boas-vindas para quem ainda não tem senha."""
    data = request.get_json(silent=True) or {}
    try:
        result = portal_account_ops.start_first_access(
            data.get("login", ""),
            lambda talent, temp_password: send_async(send_welcome_email, talent, temp_password),
        )
    except PortalAccountError as exc:
        return _account_error(exc)
    return jsonify({"email_hint": result.email_hint})


@api_bp.route("/portal/auth/forgot-password", methods=["POST"])
@limiter.limit("5 per minute")
def api_portal_forgot_password() -> Any:
    """Dispara o e-mail de redefinição. Responde sempre 200 — nunca revela se a conta existe."""
    data = request.get_json(silent=True) or {}
    portal_account_ops.request_password_reset(
        data.get("login", ""),
        data.get("email", ""),
        lambda talent, reset_url: send_async(send_password_reset_email, talent, reset_url),
        _reset_url,
    )
    return jsonify(
        {"message": "Se os dados conferem, enviamos um link de redefinição para o seu e-mail."}
    )


@api_bp.route("/portal/auth/reset-password/<token>")
def api_portal_check_reset_token(token: str) -> Any:
    """Diz se um token de redefinição ainda é válido, para a tela decidir o que mostrar."""
    talent = portal_account_ops.find_talent_by_reset_token(token)
    return jsonify({"valid": talent is not None})


@api_bp.route("/portal/auth/reset-password", methods=["POST"])
@limiter.limit("10 per minute")
def api_portal_reset_password() -> Any:
    """Redefine a senha a partir de um token válido recebido por e-mail."""
    data = request.get_json(silent=True) or {}
    try:
        portal_account_ops.reset_password_with_token(
            data.get("token", ""),
            data.get("new_password", ""),
            data.get("confirm_password", ""),
        )
    except PortalAccountError as exc:
        return _account_error(exc)
    return jsonify({"message": "Senha redefinida com sucesso. Faça login."})


@api_bp.route("/portal/auth/change-password", methods=["POST"])
@portal_api_login_required
def api_portal_change_password() -> Any:
    """Troca a senha do talento logado (usado no primeiro acesso e por escolha própria)."""
    data = request.get_json(silent=True) or {}
    talent = current_talent()
    try:
        portal_account_ops.change_password(
            talent,
            data.get("new_password", ""),
            data.get("confirm_password", ""),
            senha_atual=data.get("senha_atual"),
            aparelho_em_uso=sessao.aparelho_da_sessao(),
        )
    except PortalAccountError as exc:
        return _account_error(exc)
    return jsonify(_talent_to_dict(talent))


@api_bp.route("/portal/auth/accept-terms", methods=["POST"])
@portal_api_login_required
def api_portal_accept_terms() -> Any:
    """Registra o aceite dos termos de uso do talento logado."""
    talent = portal_account_ops.accept_terms(current_talent())
    return jsonify(_talent_to_dict(talent))


@api_bp.route("/portal/auth/logout", methods=["POST"])
def api_portal_logout() -> tuple[Response, int]:
    # No aplicativo, sair cancela também o aparelho desta sessão (feature 386).
    if not sessao.soltar():
        session.pop("talent_id", None)
    return "", 204


@api_bp.route("/portal/auth/me")
def api_portal_me() -> Any:
    talent = current_talent()
    if talent is None:
        return json_error("Não autenticado", 401)
    return jsonify(_talent_to_dict(talent))
