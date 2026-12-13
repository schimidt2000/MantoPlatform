"""A sessão do aplicativo é presa ao aparelho (feature 386).

O cookie de sessão é assinado e sem estado: sozinho, ele sobrevive à troca de senha, ao "Sair" de
outro celular e ao cancelamento do aparelho. Por isso a sessão aberta pelo aplicativo leva o id da
linha de ``app_aparelhos`` e é conferida a cada requisição. Sessão de navegador não leva a chave e
não passa por aqui.
"""

from __future__ import annotations

import logging
import time
from typing import Any

from flask import current_app, request, session
from flask_login import logout_user
from sqlalchemy.exc import SQLAlchemyError

from app import db
from app.api_utils import json_error
from app.app_celular import aparelho_ops
from app.app_celular import constantes as K
from app.app_celular.aparelho_ops import Dono
from app.models import AppAparelho

logger = logging.getLogger(__name__)

# Endpoints que não abrem sessão nem servem dado de ninguém.
_SEM_CONFERENCIA = frozenset({"static", "health"})


def _agora() -> int:
    """Segundos desde 1970. Isolado para o verify adiantar o relógio."""
    return int(time.time())


def carimbar_senha() -> None:
    """Marca a hora do login com senha. Ligar a entrada direta só vale logo depois dela."""
    session[K.CHAVE_DA_SENHA] = _agora()


def senha_recente() -> bool:
    """Houve login com senha nesta sessão nos últimos minutos?"""
    carimbo = session.get(K.CHAVE_DA_SENHA)
    if not isinstance(carimbo, int):
        return False
    return 0 <= _agora() - carimbo <= K.SENHA_RECENTE_MIN * 60


def prender(aparelho: AppAparelho) -> None:
    """Prende a sessão que acabou de abrir ao aparelho.

    Permanente para o cookie não sumir quando o sistema do celular encerra o aplicativo (FR-015).
    """
    session[K.CHAVE_DO_APARELHO] = aparelho.id
    session[K.CHAVE_DA_CONFERENCIA] = _agora()
    session.permanent = True


def aparelho_da_sessao() -> int | None:
    """O id do aparelho preso a esta sessão, ou ``None`` em sessão de navegador."""
    valor = session.get(K.CHAVE_DO_APARELHO)
    return valor if isinstance(valor, int) else None


def dono_da_sessao() -> Dono | None:
    """Quem está logado, lido direto do cookie.

    Não usa ``current_user`` de propósito: a conferência roda antes de tudo, e carregar o usuário
    aqui o deixaria em cache na requisição mesmo depois de a sessão ser encerrada. Sessão com os
    dois donos, ou com nenhum, não é de ninguém.
    """
    usuario = session.get("_user_id")
    artista = session.get("talent_id")
    if (usuario is None) == (artista is None):
        return None
    try:
        if usuario is not None:
            return Dono(user_id=int(usuario))
        return Dono(talent_id=int(artista))
    except (TypeError, ValueError):
        return None


def encerrar() -> None:
    """Encerra a sessão inteira, dos dois lados."""
    logout_user()
    session.clear()


def abrir_no_aparelho(dono: Dono, dados: aparelho_ops.DadosDoAparelho) -> dict[str, bool]:
    """Registra o aparelho do login com senha e prende a sessão a ele.

    Returns:
        O bloco ``app`` da resposta do login: entrada direta e avisos, os dois desligados.
    """
    aparelho = aparelho_ops.registrar(dono, dados)
    prender(aparelho)
    estado = aparelho_ops.situacao(aparelho)
    return {"entrada_direta": estado["entrada_direta"], "avisos": estado["avisos"]}


def soltar(motivo: str = K.MOTIVO_SAIU) -> bool:
    """Cancela o aparelho preso a esta sessão e encerra a sessão. Falso em sessão de navegador."""
    aparelho_id = aparelho_da_sessao()
    if aparelho_id is None:
        return False
    aparelho_ops.revogar(aparelho_id, motivo)
    encerrar()
    return True


def _destravada_ha_muito() -> bool:
    carimbo = session.get(K.CHAVE_DA_CONFERENCIA)
    if not isinstance(carimbo, int):
        return True
    return _agora() - carimbo > K.SESSAO_DESTRAVADA_HORAS * 3600


def conferir_requisicao() -> Any | None:
    """``before_request``: a sessão do aplicativo ainda vale?

    Só age em cookie que traz o aparelho. Reprovada (linha revogada, vencida, de outro dono, dono
    que não pode mais entrar, ou entrada direta ligada e 12 horas sem conferir): encerra a sessão, e
    a requisição segue sem ninguém logado, para os gates responderem 401. Erro de banco não é
    reprovação: responde 503 e deixa o cookie como está, porque um soluço do banco não pode deslogar
    a equipe inteira.
    """
    if request.method == "OPTIONS" or request.endpoint is None:
        return None
    if request.endpoint in _SEM_CONFERENCIA:
        return None
    nome = current_app.config.get("SESSION_COOKIE_NAME") or "session"
    if nome not in request.cookies:
        return None
    if K.CHAVE_DO_APARELHO not in session:
        return None

    aparelho_id = aparelho_da_sessao()
    dono = dono_da_sessao()
    if aparelho_id is None or dono is None:
        encerrar()
        return None
    try:
        resultado = aparelho_ops.conferir(aparelho_id, dono)
    except SQLAlchemyError:
        db.session.rollback()
        logger.exception("[app] falha ao conferir o aparelho %s", aparelho_id)
        return json_error(K.TEXTO_INDISPONIVEL, 503)

    if not resultado.vale or (resultado.entrada_direta and _destravada_ha_muito()):
        encerrar()
        return None
    if resultado.renovar:
        try:
            aparelho_ops.tocar_ultimo_uso(aparelho_id)
        except SQLAlchemyError:
            # Renovar o prazo é manutenção: se falhar, a requisição segue.
            logger.warning("[app] não renovou o último uso do aparelho %s", aparelho_id)
    return None
