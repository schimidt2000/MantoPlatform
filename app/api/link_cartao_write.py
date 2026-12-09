"""Endpoints de ESCRITA do link de cartão da venda (feature 382, Entrega 2).

RBAC (função no início de cada view — constituição XIII; tabela em `docs/01` §4.3), pelo papel REAL:
gerar e cancelar seguem o gate de inserir comprovante (`_CAN_EDIT_EVENT`: Casting, Figurino,
Comercial, Financeiro e Superadmin). Quem não pode lançar pagamento não gera cobrança.

O núcleo mora em `app/financeiro/link_cartao_ops.py`. As duas rotas respondem o evento atualizado,
como as outras escritas da página do evento, para a tela trocar o que mostra sem nova leitura.
"""

from typing import Any

from flask import request
from flask_login import current_user
from sqlalchemy.exc import DBAPIError, IntegrityError

from app import db
from app.api import api_bp
from app.api.agenda_write import _can_edit_event, _event_detail_json
from app.api_utils import api_login_required, json_error, json_recusa_do_cancelado
from app.calendar.cancel_ops import CancelValidationError
from app.financeiro import link_cartao_ops
from app.models import CalendarEvent, LinkCartao


def _recusa(exc: link_cartao_ops.LinkCartaoErro) -> Any:
    db.session.rollback()
    extras = dict(exc.extras)
    if exc.codigo:
        extras["codigo"] = exc.codigo
    return json_error(exc.mensagem, exc.status, fields=exc.fields, **extras)


@api_bp.route("/events/<int:event_id>/links-cartao", methods=["POST"])
@api_login_required
def api_gerar_link_cartao(event_id: int) -> Any:
    """Gera o link de cartão da venda do evento. Corpo: ``{valor, chave, confirmar_outro}``.

    201 com o evento atualizado; 200 quando a mesma ``chave`` já tinha gerado o link (dois toques).
    """
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = db.session.get(CalendarEvent, event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    data = request.get_json(silent=True) or {}
    try:
        _link, criado = link_cartao_ops.gerar(
            event,
            valor=link_cartao_ops.ler_valor(data.get("valor")),
            usuario=current_user,
            chave=str(data.get("chave") or ""),
            confirmar_outro=data.get("confirmar_outro") is True,
        )
        db.session.commit()
    except link_cartao_ops.LinkCartaoErro as exc:
        return _recusa(exc)
    except CancelValidationError as exc:
        db.session.rollback()
        return json_recusa_do_cancelado(exc)
    except IntegrityError:
        # Dois toques simultâneos com a mesma chave: o segundo perde a corrida da restrição única.
        db.session.rollback()
        return json_error("Este link acabou de ser gerado. Recarregue a página.", 409)
    except DBAPIError:
        db.session.rollback()
        return json_error("Outra pessoa mexeu nesta venda agora. Tente novamente.", 409)
    return _event_detail_json(event), (201 if criado else 200)


@api_bp.route("/links-cartao/<int:link_id>/cancelar", methods=["POST"])
@api_login_required
def api_cancelar_link_cartao(link_id: int) -> Any:
    """Cancela um link que está aguardando pagamento. Responde o evento atualizado."""
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    link = db.session.get(LinkCartao, link_id)
    if link is None:
        return json_error("Link não encontrado", 404)
    event_id = link.event_id
    try:
        link_cartao_ops.cancelar(link_id, usuario=current_user)
        db.session.commit()
    except link_cartao_ops.LinkCartaoErro as exc:
        return _recusa(exc)
    except CancelValidationError as exc:
        db.session.rollback()
        return json_recusa_do_cancelado(exc)
    except DBAPIError:
        db.session.rollback()
        return json_error("Outra pessoa mexeu nesta venda agora. Tente novamente.", 409)
    return _event_detail_json(db.session.get(CalendarEvent, event_id))
