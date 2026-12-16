"""Aviso no aplicativo de celular pelo FCM HTTP v1 (feature 386, research D8).

Android e iPhone recebem pelo mesmo serviço: a Apple entra pelo Firebase, com as chaves APNs
cadastradas lá. Sem biblioteca nova: ``google-auth`` assina o token da conta de serviço e
``requests`` faz o ``POST``; os dois já estão no ``requirements.txt`` (``firebase-admin`` seria uma
dependência pesada para um ``POST``).

Camada de baixo, como ``webpush``: monta a mensagem, envia e traduz o erro. Quem decide a quem vai
e se a trava está ligada é ``push_ops``. Nada aqui lê o banco.
"""

from __future__ import annotations

import logging
import os
import threading
from typing import Any

import requests
from flask import current_app

from app.push import constantes as K

logger = logging.getLogger(__name__)

ESCOPO = "https://www.googleapis.com/auth/firebase.messaging"
URL_DO_ENVIO = "https://fcm.googleapis.com/v1/projects/{projeto}/messages:send"
TIMEOUT_S = (5, 10)
# O FCM está trocando o identificador do aparelho por outro; a coluna de tipo evita migration
# quando o novo chegar. Hoje só existe um.
TIPOS = ("fcm",)
# Canal de avisos que o aplicativo cria no Android (sem canal, o Android 8+ descarta o aviso).
CANAL_DO_ANDROID = "avisos"


class AparelhoSumiu(Exception):
    """O serviço disse que o identificador não existe mais: o registro do aparelho deve ser apagado."""


class NaoEntregue(Exception):
    """Falha que não diz nada sobre o aparelho (serviço fora, limite, credencial): só se registra."""


def caminho_da_credencial(config: Any = None) -> str:
    return ((config or current_app.config).get("FCM_CREDENCIAIS_ARQUIVO") or "").strip()


def configurado(config: Any = None) -> bool:
    """O canal do app existe: o arquivo da conta de serviço está no lugar (Princípio XIV).

    Só olha se o arquivo existe; um arquivo que não serve aparece no primeiro envio, no log, e o Web
    Push continua. Não diz nada sobre a trava: com ``WEB_PUSH_SUPPRESS`` o app registra o aparelho
    e nada sai, para a tela poder ser conferida no local.
    """
    caminho = caminho_da_credencial(config)
    return bool(caminho) and os.path.isfile(caminho)


_trava = threading.Lock()
_credenciais: dict[str, Any] = {}


def _acesso() -> tuple[str, str]:
    """O projeto e um token de acesso válido. O token vale uma hora e é renovado aqui, sob trava:
    a entrega roda em threads, e duas renovações ao mesmo tempo só gastariam a cota."""
    from google.auth.transport.requests import Request
    from google.oauth2 import service_account

    caminho = caminho_da_credencial()
    with _trava:
        credencial = _credenciais.get(caminho)
        if credencial is None:
            credencial = service_account.Credentials.from_service_account_file(
                caminho, scopes=[ESCOPO]
            )
            _credenciais[caminho] = credencial
        if not credencial.valid:
            credencial.refresh(Request())
        return credencial.project_id, credencial.token


def montar_mensagem(
    token: str, aviso: dict[str, str], sem_ler: int | None = None, ttl_s: int | None = None
) -> dict[str, Any]:
    """A mensagem do contrato (``contracts/api.md`` §2).

    ``notification`` mostra o aviso mesmo com o app fechado; ``data`` leva o destino do toque. A
    ``tag`` faz avisos da mesma conversa se substituírem nos dois sistemas. O número do ícone só vai
    quando ``sem_ler`` é informado (a equipe, pelo sino); o artista não tem sino.
    """
    aps: dict[str, Any] = {"sound": "default"}
    if sem_ler is not None:
        aps["badge"] = max(0, int(sem_ler))
    return {
        "message": {
            "token": token,
            "notification": {"title": aviso["titulo"], "body": aviso["corpo"]},
            "data": {"link": aviso["link"], "tag": aviso["tag"]},
            "android": {
                "priority": "HIGH",
                "ttl": f"{int(ttl_s or K.TTL_S)}s",
                "notification": {"tag": aviso["tag"], "channel_id": CANAL_DO_ANDROID},
            },
            "apns": {
                "headers": {"apns-collapse-id": aviso["tag"], "apns-priority": "10"},
                "payload": {"aps": aps},
            },
        }
    }


def erro_do_envio(status: int, corpo: Any) -> Exception:
    """Traduz a recusa do serviço.

    Só "não existe mais" apaga o registro: ``UNREGISTERED`` ou ``INVALID_ARGUMENT`` apontando o
    próprio token. Qualquer outro erro (projeto errado, credencial, 429, 5xx) não diz nada sobre o
    aparelho; tratá-lo como sumido apagaria o registro de todo mundo numa falha de configuração.
    """
    erro = corpo.get("error") if isinstance(corpo, dict) else None
    erro = erro if isinstance(erro, dict) else {}
    situacao = str(erro.get("status") or "")
    detalhes = [d for d in (erro.get("details") or []) if isinstance(d, dict)]
    codigos = {str(d.get("errorCode")) for d in detalhes if d.get("errorCode")}
    campos = {
        str(v.get("field"))
        for d in detalhes
        for v in (d.get("fieldViolations") or [])
        if isinstance(v, dict)
    }
    resumo = " ".join(p for p in (str(status), situacao, ",".join(sorted(codigos))) if p)
    if "UNREGISTERED" in codigos:
        return AparelhoSumiu(resumo)
    if situacao == "INVALID_ARGUMENT" and "message.token" in campos:
        return AparelhoSumiu(resumo)
    return NaoEntregue(resumo[: K.ERRO_MAXIMO])


def enviar(
    token: str,
    tipo: str,
    plataforma: str,
    aviso: dict[str, str],
    sem_ler: int | None = None,
    ttl_s: int | None = None,
) -> None:
    """Envia um aviso a um aparelho. ``plataforma`` só entra no log: a mesma mensagem serve aos dois
    sistemas, e o FCM usa o bloco de cada um.

    Raises:
        AparelhoSumiu: o identificador não existe mais.
        NaoEntregue: qualquer outra falha.
    """
    if tipo not in TIPOS:
        raise NaoEntregue(f"tipo de identificador desconhecido: {tipo!r}")
    try:
        projeto, acesso = _acesso()
    except Exception as exc:  # noqa: BLE001 — credencial ruim não pode derrubar a rodada
        raise NaoEntregue(f"credencial do FCM: {str(exc)[: K.ERRO_MAXIMO]}") from exc
    try:
        resposta = requests.post(
            URL_DO_ENVIO.format(projeto=projeto),
            json=montar_mensagem(token, aviso, sem_ler=sem_ler, ttl_s=ttl_s),
            headers={"Authorization": f"Bearer {acesso}"},
            timeout=TIMEOUT_S,
        )
    except requests.RequestException as exc:
        raise NaoEntregue(f"rede ({plataforma}): {str(exc)[: K.ERRO_MAXIMO]}") from exc
    if resposta.status_code == 200:
        return
    try:
        corpo = resposta.json()
    except ValueError:
        corpo = {}
    raise erro_do_envio(resposta.status_code, corpo)
