"""Avisos do artista no aplicativo (feature 386, research D9; ``contracts/api.md`` §2).

Chamados de dentro das funções de e-mail que já existem (``app/email_service.py``), antes do e-mail
e independentes dele: o aviso sai mesmo sem e-mail de contato ou com o e-mail suprimido, e uma
falha no aviso nunca impede o e-mail. Só vai ao app (o Portal não tem Web Push).

Texto neutro por regra (FR-030): sem valor, CPF, cliente, nome do evento, personagem nem endereço. A
tela de bloqueio do celular é vista por qualquer um; o detalhe fica no Portal, depois da conferência
do aparelho.
"""

from __future__ import annotations

import logging

from app.push import constantes as K
from app.push import push_ops

logger = logging.getLogger(__name__)

LINK_CONVITES = "/portal/convites"
LINK_AGENDA = "/portal/agenda"


def _mandar(talent_id: int | None, titulo: str, corpo: str, link: str, tag: str) -> None:
    if not talent_id:
        return
    try:
        push_ops.despachar_para_artistas(
            [talent_id],
            push_ops.Aviso(
                titulo=titulo, corpo=corpo, link=link, tag=tag, publico=K.PUBLICO_PORTAL
            ),
        )
    except Exception:  # noqa: BLE001 — o e-mail é o caminho de hoje; o aviso não pode derrubá-lo
        logger.exception("[push] aviso %s ao artista %s não saiu", tag, talent_id)


def convite_novo(talent_id: int | None, role_id: int) -> None:
    _mandar(
        talent_id,
        "Novo convite",
        "Você tem um convite para responder.",
        LINK_CONVITES,
        f"convite-{role_id}",
    )


def convites_pendentes(talent_id: int | None) -> None:
    # Um aviso por pessoa, como o e-mail de lembrete; a tag fixa substitui o lembrete anterior.
    _mandar(
        talent_id,
        "Convite esperando resposta",
        "Você tem convites para responder.",
        LINK_CONVITES,
        "convites-pendentes",
    )


def evento_alterado(talent_id: int | None, event_id: int) -> None:
    _mandar(
        talent_id,
        "Evento alterado",
        "Um evento da sua agenda mudou. Toque para ver.",
        LINK_AGENDA,
        f"evento-{event_id}",
    )


def removido_da_escala(talent_id: int | None, event_id: int) -> None:
    # Mesma tag do "evento alterado": a remoção substitui um aviso de alteração do mesmo evento.
    _mandar(
        talent_id,
        "Escala atualizada",
        "Você não está mais na escala de um evento.",
        LINK_AGENDA,
        f"evento-{event_id}",
    )
