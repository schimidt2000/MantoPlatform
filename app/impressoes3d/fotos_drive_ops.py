"""Leitura da pasta de fotos da festa no Google Drive (feature 389).

As fotos da luminária moram no Drive da Manto, nunca no disco do servidor: a tag guarda só o link da
pasta (`nfc_tag_deliveries`, `kind="fotos"`) e este módulo lê a pasta na hora. Três regras:

1. **Só leitura.** Nada aqui cria, altera, move ou apaga coisa alguma no Drive. A integração entra
   sem trava `_suppress_*` (constituição XIV) justamente porque não escreve.
2. **Ver vem do Google; baixar passa por aqui em fluxo.** Miniatura e foto grande são URLs do próprio
   Google, que o navegador busca direto. O download passa pelo servidor porque o Google não manda CORS
   no arquivo e o atributo `download` não vale para outro domínio — sem isso a cliente cairia na tela
   do Drive. Os bytes são repassados em pedaços e nunca gravados (research R2).
3. **Cache curto por processo.** A lista de uma pasta vale 10 minutos (1 minuto quando falha), para a
   página da luminária não chamar o Drive a cada toque nem martelar o Drive fora do ar.

As funções de rede (`_pasta_no_drive`, `_listar_no_drive`, `_sonda_publica`, `_abrir_download`) são
os únicos pontos que falam com o Google; o `verify_389.py` as substitui por um Drive simulado.
"""

from __future__ import annotations

import logging
import re
import threading
import time
from collections.abc import Iterator
from dataclasses import dataclass
from typing import Any
from urllib.parse import parse_qs, urlparse

from flask import current_app

from app.constants import (
    NFC_FOTO_MAX_BYTES,
    NFC_FOTOS_CACHE_ERRO_SEGUNDOS,
    NFC_FOTOS_CACHE_OK_SEGUNDOS,
    NFC_FOTOS_MAX,
)

logger = logging.getLogger(__name__)

MIME_PASTA = "application/vnd.google-apps.folder"
_ESCOPOS_LEITURA = ["https://www.googleapis.com/auth/drive.readonly"]
_ID_VALIDO = re.compile(r"^[A-Za-z0-9_-]{10,}$")
_HOSTS_DRIVE = {"drive.google.com", "www.drive.google.com"}
_TAMANHO_DO_PEDACO = 64 * 1024

#: Situações da pasta que o ERP mostra (a página pública só sabe "tem foto" ou "não tem").
SITUACAO_OK = "ok"
SITUACAO_VAZIA = "vazia"
SITUACAO_INACESSIVEL = "inacessivel"
SITUACAO_ERRO = "erro"


class PastaInacessivel(Exception):
    """A pasta não existe, não é pasta ou a conta de serviço não consegue lê-la."""


class DriveIndisponivel(Exception):
    """O Drive não respondeu (rede, cota, erro 5xx) — é passageiro, não culpa da pasta."""


class FotosValidationError(Exception):
    """Recusa ao salvar a pasta, com a mensagem que o ERP mostra no campo `link`."""

    def __init__(self, message: str, *, indisponivel: bool = False) -> None:
        super().__init__(message)
        self.message = message
        self.indisponivel = indisponivel


@dataclass(frozen=True)
class Foto:
    """Uma foto da pasta, como o Drive a descreve. Nada disto é gravado no banco."""

    id: str
    name: str
    mime_type: str
    size: int | None
    width: int | None
    height: int | None


# ── Link → id da pasta ───────────────────────────────────────────────────────


def extrair_folder_id(link: Any) -> str:
    """Tira o id da pasta de um link do Drive colado pela equipe.

    Aceita `drive.google.com/drive/folders/<id>`, `/drive/u/<n>/folders/<id>` e `open?id=<id>`, com ou
    sem `?usp=sharing` e espaços em volta. Recusa link de arquivo (`/file/d/`), de documento
    (`docs.google.com`) e de outro site — a galeria só sabe ler pasta.

    Raises:
        FotosValidationError: link vazio ou que não é de pasta do Drive.
    """
    texto = str(link or "").strip()
    if not texto:
        raise FotosValidationError("Informe o link da pasta do Google Drive.")
    recusa = "Use o link de uma pasta do Google Drive (não de um arquivo ou documento)."
    if "://" not in texto:
        texto = "https://" + texto
    url = urlparse(texto)
    if (url.hostname or "").lower() not in _HOSTS_DRIVE:
        raise FotosValidationError(recusa)
    partes = [p for p in url.path.split("/") if p]
    folder_id = ""
    if "folders" in partes:
        indice = partes.index("folders")
        folder_id = partes[indice + 1] if indice + 1 < len(partes) else ""
    elif partes == ["open"]:
        folder_id = (parse_qs(url.query).get("id") or [""])[0]
    if not _ID_VALIDO.match(folder_id):
        raise FotosValidationError(recusa)
    return folder_id


def link_canonico(folder_id: str) -> str:
    """O link que fica guardado na tag — um formato só, seja qual for o que a equipe colou."""
    return f"https://drive.google.com/drive/folders/{folder_id}"


def folder_id_do_link(link_url: str | None) -> str | None:
    """Id da pasta guardada na entrega; `None` se o link guardado não for mais lido."""
    try:
        return extrair_folder_id(link_url)
    except FotosValidationError:
        return None


# ── URLs que o navegador da cliente usa ─────────────────────────────────────


def url_miniatura(file_id: str, largura: int) -> str:
    """Imagem redimensionada servida pelo próprio Google (exige a pasta pública por link)."""
    return f"https://drive.google.com/thumbnail?id={file_id}&sz=w{largura}"


# ── Rede (substituída pelo verify) ──────────────────────────────────────────


def _servico() -> Any:
    from app.backup_drive import _drive_service

    return _drive_service(current_app._get_current_object(), _ESCOPOS_LEITURA)


def _erro_do_google(exc: Exception) -> Exception:
    """Traduz o erro do cliente do Google: 403/404 é da pasta; o resto é o Drive indisponível."""
    status = getattr(getattr(exc, "resp", None), "status", None)
    if status in (403, 404):
        return PastaInacessivel(str(exc))
    return DriveIndisponivel(str(exc))


def _pasta_no_drive(folder_id: str) -> dict[str, Any] | None:
    """Metadados da pasta (`files.get`), ou `None` quando ela não existe para a conta de serviço."""
    try:
        return (
            _servico()
            .files()
            .get(fileId=folder_id, fields="id, mimeType, trashed", supportsAllDrives=True)
            .execute()
        )
    except Exception as exc:  # noqa: BLE001 — cliente do Google lança HttpError e erros de rede
        traduzido = _erro_do_google(exc)
        if isinstance(traduzido, PastaInacessivel):
            return None
        raise traduzido from exc


def _listar_no_drive(folder_id: str) -> list[dict[str, Any]]:
    """Arquivos de imagem direto na pasta, na ordem natural do nome (`files.list`, paginado)."""
    arquivos: list[dict[str, Any]] = []
    token: str | None = None
    try:
        servico = _servico()
        while len(arquivos) < NFC_FOTOS_MAX:
            resposta = (
                servico.files()
                .list(
                    q=f"'{folder_id}' in parents and trashed = false and mimeType contains 'image/'",
                    fields="nextPageToken, files(id, name, mimeType, size, imageMediaMetadata(width, height))",
                    orderBy="name_natural",
                    pageSize=200,
                    pageToken=token,
                    supportsAllDrives=True,
                    includeItemsFromAllDrives=True,
                )
                .execute()
            )
            arquivos.extend(resposta.get("files") or [])
            token = resposta.get("nextPageToken")
            if not token:
                break
    except Exception as exc:  # noqa: BLE001
        raise _erro_do_google(exc) from exc
    return arquivos


def _sonda_publica(file_id: str) -> bool:
    """A miniatura abre SEM credencial? É a prova de que a pasta está como "qualquer pessoa com o link".

    A conta de serviço não pode ler as permissões de uma pasta alheia, então a prova é a de quem
    importa: um navegador anônimo, como o da cliente.
    """
    import requests

    try:
        r = requests.get(url_miniatura(file_id, 64), timeout=10, allow_redirects=True)
    except requests.RequestException as exc:
        raise DriveIndisponivel(str(exc)) from exc
    return r.status_code == 200 and r.headers.get("Content-Type", "").startswith("image/")


def _abrir_download(file_id: str) -> tuple[Iterator[bytes], int | None]:
    """Abre o arquivo no Drive em fluxo e devolve (pedaços, tamanho). Nada é gravado em disco."""
    from google.auth.transport.requests import AuthorizedSession

    from app.backup_drive import _credenciais

    sessao = AuthorizedSession(_credenciais(current_app._get_current_object(), _ESCOPOS_LEITURA))
    try:
        r = sessao.get(
            f"https://www.googleapis.com/drive/v3/files/{file_id}",
            params={"alt": "media", "supportsAllDrives": "true"},
            stream=True,
            timeout=30,
        )
    except Exception as exc:  # noqa: BLE001
        raise DriveIndisponivel(str(exc)) from exc
    if r.status_code != 200:
        r.close()
        raise PastaInacessivel(f"download {file_id}: {r.status_code}")
    tamanho = r.headers.get("Content-Length")

    def pedacos() -> Iterator[bytes]:
        try:
            yield from r.iter_content(chunk_size=_TAMANHO_DO_PEDACO)
        finally:
            r.close()

    return pedacos(), int(tamanho) if tamanho and tamanho.isdigit() else None


# ── Cache e leitura ──────────────────────────────────────────────────────────

_cache: dict[str, tuple[float, list[Foto] | Exception]] = {}
_trava = threading.Lock()


def limpar_cache() -> None:
    """Esquece todas as pastas lidas (uso do verify e de quem acabou de salvar)."""
    with _trava:
        _cache.clear()


def _para_foto(arquivo: dict[str, Any]) -> Foto | None:
    mime = str(arquivo.get("mimeType") or "")
    if not mime.startswith("image/") or not arquivo.get("id"):
        return None
    meta = arquivo.get("imageMediaMetadata") or {}
    tamanho = arquivo.get("size")
    return Foto(
        id=str(arquivo["id"]),
        name=str(arquivo.get("name") or "foto"),
        mime_type=mime,
        size=int(tamanho) if str(tamanho or "").isdigit() else None,
        width=meta.get("width"),
        height=meta.get("height"),
    )


def listar_fotos(folder_id: str, *, forcar: bool = False) -> list[Foto]:
    """Fotos da pasta (só imagens, direto nela, na ordem do Drive), com cache curto.

    Raises:
        PastaInacessivel: a pasta sumiu, deixou de ser pasta ou fechou o acesso.
        DriveIndisponivel: o Drive não respondeu.
    """
    agora = time.monotonic()
    if not forcar:
        with _trava:
            guardado = _cache.get(folder_id)
        if guardado and guardado[0] > agora:
            valor = guardado[1]
            if isinstance(valor, Exception):
                raise valor
            return valor
    try:
        pasta = _pasta_no_drive(folder_id)
        if pasta is None or pasta.get("mimeType") != MIME_PASTA or pasta.get("trashed"):
            raise PastaInacessivel(folder_id)
        fotos = [f for f in map(_para_foto, _listar_no_drive(folder_id)) if f][:NFC_FOTOS_MAX]
    except (PastaInacessivel, DriveIndisponivel) as exc:
        with _trava:
            _cache[folder_id] = (agora + NFC_FOTOS_CACHE_ERRO_SEGUNDOS, exc)
        raise
    with _trava:
        _cache[folder_id] = (agora + NFC_FOTOS_CACHE_OK_SEGUNDOS, fotos)
    return fotos


def fotos_ou_vazio(folder_id: str | None) -> list[Foto]:
    """Para a página pública: qualquer problema vira lista vazia (a cliente nunca vê erro)."""
    if not folder_id:
        return []
    try:
        return listar_fotos(folder_id)
    except (PastaInacessivel, DriveIndisponivel):
        return []
    except Exception:  # noqa: BLE001 — a página da luminária não cai por causa do Drive
        logger.warning("[fotos 389] falha inesperada ao ler a pasta %s", folder_id, exc_info=True)
        return []


def situacao_da_pasta(folder_id: str | None) -> tuple[str, int | None]:
    """(situação, total) para o card do ERP, pelo cache — `ok` com total, ou o motivo."""
    if not folder_id:
        return SITUACAO_INACESSIVEL, None
    try:
        fotos = listar_fotos(folder_id)
    except PastaInacessivel:
        return SITUACAO_INACESSIVEL, None
    except Exception:  # noqa: BLE001 — Drive fora do ar ou falha inesperada: o ERP mostra "erro"
        return SITUACAO_ERRO, None
    if not fotos:
        return SITUACAO_VAZIA, None
    return SITUACAO_OK, len(fotos)


def conferir_pasta_para_salvar(link: Any) -> tuple[str, int]:
    """Confere a pasta colada no ERP e devolve (id, total de fotos), lendo o Drive de novo.

    Raises:
        FotosValidationError: link inválido, pasta inexistente, vazia ou não pública; ou Drive fora
            do ar (`indisponivel=True`, que o endpoint devolve como 502).
    """
    folder_id = extrair_folder_id(link)
    try:
        fotos = listar_fotos(folder_id, forcar=True)
    except PastaInacessivel as exc:
        raise FotosValidationError("Pasta não encontrada no Google Drive. Confira o link.") from exc
    except DriveIndisponivel as exc:
        raise FotosValidationError(
            "Não foi possível conferir a pasta no Google Drive. Tente novamente.", indisponivel=True
        ) from exc
    if not fotos:
        raise FotosValidationError(
            "Nenhuma foto encontrada nesta pasta. Coloque as fotos direto nela, sem subpastas."
        )
    try:
        publica = _sonda_publica(fotos[0].id)
    except DriveIndisponivel as exc:
        raise FotosValidationError(
            "Não foi possível conferir a pasta no Google Drive. Tente novamente.", indisponivel=True
        ) from exc
    if not publica:
        raise FotosValidationError(
            "A pasta não está compartilhada como 'Qualquer pessoa com o link'. "
            "Altere o compartilhamento no Drive e salve de novo."
        )
    return folder_id, len(fotos)


def abrir_download(foto: Foto) -> tuple[Iterator[bytes], int | None]:
    """Abre a foto para repassar à cliente; recusa arquivo acima do teto.

    Raises:
        PastaInacessivel: arquivo grande demais ou que o Drive não entrega.
        DriveIndisponivel: o Drive não respondeu.
    """
    if foto.size is not None and foto.size > NFC_FOTO_MAX_BYTES:
        raise PastaInacessivel(f"foto {foto.id} acima do teto")
    pedacos, tamanho = _abrir_download(foto.id)
    if tamanho is not None and tamanho > NFC_FOTO_MAX_BYTES:
        raise PastaInacessivel(f"foto {foto.id} acima do teto")
    return pedacos, tamanho
