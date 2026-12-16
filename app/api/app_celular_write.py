"""Endpoints do aplicativo de celular (feature 386): o aparelho da sessão e a entrada direta.

RBAC:
- ``GET /api/app/aparelhos/atual``: qualquer sessão (equipe com acesso ou artista). Sem sessão: 401.
- ``POST`` e ``DELETE /api/app/aparelhos/atual/entrada-direta``: o dono do aparelho da sessão. Sem
  sessão: 401. Sessão que não é do aplicativo: 409. Ligar sem login com senha nos últimos 10
  minutos: 403.
- ``PUT /api/app/aparelhos/atual/avisos``: o dono do aparelho da sessão (equipe com acesso ou artista;
  quem recebe o quê decide o filtro de público na entrega). Sem sessão: 401. Fora do app: 409.
- ``POST /api/app/entrar``: público, com limite de tentativas; toda recusa responde o mesmo 401.
- ``POST /api/app/sair``: público; nunca falha (204).

Nenhum endpoint recebe id de aparelho nem de dono: só existe "o aparelho desta sessão", que a
conferência por requisição (``app.app_celular.sessao``) já provou ser de quem está logado. O aparelho
de outra pessoa não é alcançável.
"""

from __future__ import annotations

from typing import Any

from flask import jsonify, request, session
from flask_login import current_user, login_user

from app import db, limiter
from app.api import api_bp
from app.api.auth import serialize_user
from app.api.portal_auth import _talent_to_dict, current_talent
from app.api_utils import json_error
from app.app_celular import aparelho_ops, sessao
from app.app_celular import constantes as K
from app.app_celular.aparelho_ops import AparelhoInvalido, Dono
from app.models import Talent, User
from app.push import fcm, push_ops
from app.session_cookies import marca_para_recolher_cookie_orfao


def _dono_logado() -> Dono | None:
    """Quem está logado nesta requisição: alguém da equipe ou um artista."""
    if current_user.is_authenticated:
        return Dono(user_id=current_user.id)
    talento = current_talent()
    if talento is not None:
        return Dono(talent_id=talento.id)
    return None


def _aparelho_ou_recusa() -> tuple[int | None, Any | None]:
    """Gate dos endpoints do aparelho: devolve ``(id, None)`` ou ``(None, resposta de erro)``."""
    if _dono_logado() is None:
        return None, json_error("Não autenticado", 401)
    aparelho_id = sessao.aparelho_da_sessao()
    if aparelho_id is None:
        return None, json_error(K.TEXTO_SESSAO_FORA_DO_APP, 409)
    return aparelho_id, None


def _recusa() -> Any:
    return json_error(K.TEXTO_ENTRE_COM_A_SENHA, 401)


@api_bp.route("/app/aparelhos/atual")
def api_app_aparelho_atual() -> Any:
    """Situação do celular desta sessão: registrado, entrada direta, avisos e se pode ligar."""
    dono = _dono_logado()
    if dono is None:
        return json_error("Não autenticado", 401)
    aparelho_id = sessao.aparelho_da_sessao()
    aparelho = aparelho_ops.buscar(aparelho_id) if aparelho_id is not None else None
    return jsonify(
        {
            **aparelho_ops.situacao(aparelho),
            "pode_ligar": aparelho is not None and sessao.senha_recente(),
            "avisos_configurados": fcm.configurado(),
            "avisos_para": push_ops.avisos_para(
                user=current_user._get_current_object() if dono.user_id is not None else None,
                talent=current_talent() if dono.talent_id is not None else None,
            ),
        }
    )


@api_bp.route("/app/aparelhos/atual/entrada-direta", methods=["POST"])
def api_app_ligar_entrada_direta() -> Any:
    """Liga a entrada direta: guarda o resumo do segredo que o aplicativo gerou."""
    aparelho_id, recusa = _aparelho_ou_recusa()
    if recusa is not None:
        return recusa
    if not request.is_json:
        return json_error(K.TEXTO_CORPO_INVALIDO, 400)
    if not sessao.senha_recente():
        return json_error(K.TEXTO_SENHA_RECENTE, 403)
    corpo = request.get_json(silent=True) or {}
    try:
        ligou = aparelho_ops.ligar_entrada_direta(aparelho_id, corpo.get("segredo"))
    except AparelhoInvalido as exc:
        return json_error(exc.mensagem, 400, fields={exc.campo: exc.mensagem})
    if not ligou:
        sessao.encerrar()
        return json_error("Não autenticado", 401)
    return "", 204


@api_bp.route("/app/aparelhos/atual/avisos", methods=["PUT"])
def api_app_avisos() -> Any:
    """Liga, renova ou desliga os avisos deste celular (``{"token": null}`` desliga).

    ``configurado`` falso = o servidor está sem a credencial do serviço de avisos: o registro fica
    gravado e nada sai até o dono subir o arquivo (Princípio XIV).
    """
    aparelho_id, recusa = _aparelho_ou_recusa()
    if recusa is not None:
        return recusa
    corpo = request.get_json(silent=True) if request.is_json else None
    if not isinstance(corpo, dict) or "token" not in corpo:
        return json_error(K.TEXTO_CORPO_INVALIDO, 400)
    try:
        ligado = aparelho_ops.gravar_aviso(aparelho_id, corpo.get("token"), corpo.get("tipo"))
    except AparelhoInvalido as exc:
        return json_error(exc.mensagem, 400, fields={exc.campo: exc.mensagem})
    return jsonify({"avisos": ligado, "configurado": fcm.configurado()})


@api_bp.route("/app/aparelhos/atual/entrada-direta", methods=["DELETE"])
def api_app_desligar_entrada_direta() -> Any:
    """Desliga a entrada direta deste celular. A sessão continua."""
    aparelho_id, recusa = _aparelho_ou_recusa()
    if recusa is not None:
        return recusa
    aparelho_ops.desligar_entrada_direta(aparelho_id)
    return "", 204


@api_bp.route("/app/entrar", methods=["POST"])
@limiter.limit("60 per minute")
def api_app_entrar() -> Any:
    """Troca o segredo do aparelho por uma sessão e gira o segredo.

    O limite é por IP e folgado de propósito: com 256 bits de acaso ele não protege contra
    adivinhação, só contra abuso, e a equipe inteira divide o mesmo IP na rede de um evento.
    """
    if not request.is_json:
        return json_error(K.TEXTO_CORPO_INVALIDO, 400)
    corpo = request.get_json(silent=True) or {}
    segredo = corpo.get("segredo")
    try:
        novo = aparelho_ops.validar_segredo(corpo.get("novo"), "novo")
    except AparelhoInvalido as exc:
        return json_error(exc.mensagem, 400, fields={exc.campo: exc.mensagem})
    if novo == segredo:
        return json_error(K.TEXTO_SEGREDO_INVALIDO, 400, fields={"novo": K.TEXTO_SEGREDO_INVALIDO})
    try:
        aparelho_ops.validar_segredo(segredo)
    except AparelhoInvalido:
        return _recusa()

    aparelho = aparelho_ops.trocar(segredo, novo)
    if aparelho is None:
        return _recusa()

    sessao.encerrar()
    if aparelho.user_id is not None:
        user = db.session.get(User, aparelho.user_id)
        if user is None or not login_user(user):
            return _recusa()
        perfil = serialize_user(user)
    else:
        talento = db.session.get(Talent, aparelho.talent_id)
        if talento is None:
            return _recusa()
        session["talent_id"] = talento.id
        perfil = _talent_to_dict(talento)
    sessao.prender(aparelho)
    marca_para_recolher_cookie_orfao()
    lado = Dono(user_id=aparelho.user_id, talent_id=aparelho.talent_id).lado
    return jsonify({"lado": lado, "perfil": perfil})


@api_bp.route("/app/sair", methods=["POST"])
def api_app_sair() -> Any:
    """Sair deste celular: cancela o aparelho da sessão, ou o do segredo informado, e a sessão.

    Aceita o segredo porque a sessão pode já ter vencido quando a pessoa toca em "Sair": sem ele, o
    segredo guardado no celular continuaria valendo no servidor.
    """
    corpo = request.get_json(silent=True) or {}
    aparelho_id = sessao.aparelho_da_sessao()
    if aparelho_id is not None:
        aparelho_ops.revogar(aparelho_id, K.MOTIVO_SAIU)
    segredo = corpo.get("segredo") if isinstance(corpo, dict) else None
    if isinstance(segredo, str) and segredo:
        aparelho_ops.revogar_pelo_segredo(segredo)
    sessao.encerrar()
    return "", 204
