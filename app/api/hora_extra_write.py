"""Endpoints de ESCRITA da hora extra no dia do evento (feature 374).

Cada view valida o papel real, chama `app/calendar/hora_extra_ops.py`, comita e devolve o evento no
formato de leitura (`serialize_event_detail`), com `warnings`.

RBAC (decisão do dono, 06/12/2026): o Casting calcula e marca "Elenco confirmado"; só Comercial e
Superadmin aplicam, descartam e desfazem, depois de a cliente confirmar. O Financeiro consulta e não
aplica, porque hoje ele não altera o valor da venda.
"""

from typing import Any

from flask import request
from flask_login import current_user

from app.api import api_bp
from app.api.agenda_write import _event_detail_json
from app.api.hora_extra_read import (
    _tem_papel,
    flags_de_quem_pede,
    ler_pedido,
    resposta_da_recusa,
)
from app.api_utils import api_login_required, json_error
from app.calendar import hora_extra_ops
from app.constants import RoleName
from app.models import CalendarEvent, HoraExtraDoEvento, db

_PODEM_CONFIRMAR_ELENCO = (RoleName.CASTING, RoleName.SUPERADMIN)
_PODEM_APLICAR = (RoleName.COMERCIAL, RoleName.SUPERADMIN)


def _papel() -> str:
    """O papel de quem grava, para o histórico do evento."""
    if _tem_papel(RoleName.SUPERADMIN):
        return "Superadmin"
    return "Comercial" if _tem_papel(RoleName.COMERCIAL) else "Casting"


def _conta_mudou(exc: hora_extra_ops.ContaMudou) -> Any:
    return json_error(
        "O evento mudou desde que a conta foi aberta. Confira a conta refeita.",
        409,
        codigo=hora_extra_ops.CODIGO_CONTA_MUDOU,
        conta=hora_extra_ops.serializar_conta(exc.conta, flags_de_quem_pede()),
    )


@api_bp.route("/events/<int:event_id>/hora-extra/elenco-confirmado", methods=["POST"])
@api_login_required
def api_hora_extra_elenco_confirmado(event_id: int) -> Any:
    """Guarda a conta do Casting à espera da cliente. Corpo: `{"minutos", "role_ids", "assinatura"}`.

    Não muda venda, cachê nem horário; avisa Comercial e Superadmins com o valor a cobrar.
    409 `conta_mudou` (com a conta refeita em `conta`), `antes_do_dia` ou `fora_do_escopo`.
    """
    if not _tem_papel(*_PODEM_CONFIRMAR_ELENCO):
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    body = request.get_json(silent=True) or {}
    minutos, role_ids, erro = ler_pedido(body)
    if erro is not None:
        return erro
    try:
        hora_extra_ops.confirmar_elenco(
            event,
            minutos=minutos,
            role_ids=role_ids,
            assinatura=body.get("assinatura"),
            autor_id=current_user.id,
            autor_nome=current_user.name,
        )
    except hora_extra_ops.ContaMudou as exc:
        resposta = _conta_mudou(exc)
        db.session.rollback()
        return resposta
    except hora_extra_ops.HoraExtraRecusada as exc:
        db.session.rollback()
        return resposta_da_recusa(exc)
    db.session.commit()
    return _event_detail_json(event, [])


@api_bp.route("/events/<int:event_id>/hora-extra/aplicar", methods=["POST"])
@api_login_required
def api_hora_extra_aplicar(event_id: int) -> Any:
    """Aplica a hora extra: venda, acréscimo, cachês, limites, término e registro, tudo ou nada.

    Corpo: `{"minutos", "role_ids", "assinatura", "manter_termino": false}`. Se o evento tem conta
    aguardando a cliente, ela vira a aplicada. `warnings` traz o que quem aplicou precisa saber:
    cachê que já estava no banco, BV que acompanhou, o que não acompanha sozinho, falha do Google.
    """
    if not _tem_papel(*_PODEM_APLICAR):
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    body = request.get_json(silent=True) or {}
    minutos, role_ids, erro = ler_pedido(body)
    if erro is not None:
        return erro
    from app.financeiro.routes import _sync_commission_payment

    try:
        resultado = hora_extra_ops.aplicar(
            event,
            minutos=minutos,
            role_ids=role_ids,
            assinatura=body.get("assinatura"),
            manter_termino=bool(body.get("manter_termino")),
            autor_id=current_user.id,
            autor_nome=current_user.name,
            papel=_papel(),
            sincronizar_comissao=_sync_commission_payment,
        )
    except hora_extra_ops.ContaMudou as exc:
        resposta = _conta_mudou(exc)
        db.session.rollback()
        return resposta
    except hora_extra_ops.HoraExtraRecusada as exc:
        db.session.rollback()
        return resposta_da_recusa(exc)
    db.session.commit()
    return _event_detail_json(event, hora_extra_ops.depois_do_commit(event, resultado))


def _registro_ou_erro(registro_id: int) -> tuple[Any, Any]:
    if not _tem_papel(*_PODEM_APLICAR):
        return None, json_error("Sem permissão", 403)
    registro = HoraExtraDoEvento.query.get(registro_id)
    if registro is None:
        return None, json_error("Hora extra não encontrada", 404)
    return registro, None


@api_bp.route("/horas-extras/<int:registro_id>/descartar", methods=["POST"])
@api_login_required
def api_hora_extra_descartar(registro_id: int) -> Any:
    """Descarta a conta que o Casting deixou pronta. 409 `situacao` se já não está aguardando."""
    registro, erro = _registro_ou_erro(registro_id)
    if erro is not None:
        return erro
    try:
        event = hora_extra_ops.descartar(
            registro, autor_id=current_user.id, autor_nome=current_user.name, papel=_papel()
        )
    except hora_extra_ops.HoraExtraRecusada as exc:
        db.session.rollback()
        return resposta_da_recusa(exc)
    db.session.commit()
    return _event_detail_json(event, [])


@api_bp.route("/horas-extras/<int:registro_id>/desfazer", methods=["POST"])
@api_login_required
def api_hora_extra_desfazer(registro_id: int) -> Any:
    """Desfaz uma hora extra aplicada. 409 com `codigo`: `situacao`, `cache_no_banco`, `cache_mudou`,
    `acrescimo_mudou` ou `venda_mudou` — a mensagem diz o que impede."""
    registro, erro = _registro_ou_erro(registro_id)
    if erro is not None:
        return erro
    from app.financeiro.routes import _sync_commission_payment

    try:
        event, resultado = hora_extra_ops.desfazer(
            registro,
            autor_id=current_user.id,
            autor_nome=current_user.name,
            papel=_papel(),
            sincronizar_comissao=_sync_commission_payment,
        )
    except hora_extra_ops.HoraExtraRecusada as exc:
        db.session.rollback()
        return resposta_da_recusa(exc)
    db.session.commit()
    return _event_detail_json(event, hora_extra_ops.depois_do_commit(event, resultado))
