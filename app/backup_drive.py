"""Backup automático para o Google Drive (feature 264, pós-suspensão do Railway).

Nasceu do incidente de 28/08/2026: a conta do Railway foi suspensa e descobriu-se que os
arquivos do volume NUNCA tiveram cópia externa — só o banco tinha (dump noturno na máquina do
dono). Este módulo faz, de dentro do próprio processo web (mesmo padrão das threads `_start_*`):

- **2x/dia**: `pg_dump -Fc` do banco -> Drive (`manto_db_<data>_<hora>.dump`), retenção 14.
- **1x/dia**: tar.gz das pastas de mídia de `instance/` -> Drive (`manto_media_<data>.tar.gz`),
  retenção 2 (os arquivos pertencem à conta de serviço, que tem 15 GB — retenção curta é o que
  cabe; o dump local diário da máquina do dono continua como segunda cópia do banco).

Autenticação: conta de serviço (a mesma do Sheets/Drive de figurinos) com escopo `drive`,
enviando para uma pasta do Drive DO DONO compartilhada com ela como Editor. O id da pasta vem do
env `BACKUP_DRIVE_FOLDER_ID` ou do arquivo `instance/backup_drive_folder.txt` (gravável por SSH,
sem redeploy). Sem id configurado o backup fica desligado e loga isso uma única vez — o deploy é
seguro antes de a pasta existir.
"""
from __future__ import annotations

import datetime as _dt
import json
import logging
import os
import subprocess
import tarfile

logger = logging.getLogger(__name__)

#: Subpastas de `instance/` que entram no pacote de mídia. `credentials` vai junto de propósito:
#: é o que permite reerguer o backup do zero num desastre total.
_MEDIA_SUBDIRS = ("uploads", "nfc_media", "virtual_videos", "credentials", "conversas_midia")
_KEEP_DB = 14      # 7 dias x 2 por dia
_KEEP_MEDIA = 2    # ~6,5 GB no regime atual — o que cabe nos 15 GB da conta de serviço
_SCOPES = ["https://www.googleapis.com/auth/drive"]


def _tmp_no_disco(app, sufixo: str) -> str:
    """Caminho temporário NO DISCO PERSISTENTE — nunca em /tmp.

    No Render o /tmp é tmpfs (mora na RAM): escrever o tar de ~3 GB lá estourou os 2 GB do
    container e o kernel matou o serviço inteiro (exit 137, incidente de 28/08/2026 à noite).
    Fica na raiz de `instance/`, FORA das subpastas empacotadas — o tar só adiciona
    `_MEDIA_SUBDIRS`, então o temporário nunca entra no próprio pacote.
    """
    return os.path.join(app.instance_path, f".backup_tmp{sufixo}")


def _folder_id(app) -> str:
    env = (os.getenv("BACKUP_DRIVE_FOLDER_ID") or "").strip()
    if env:
        return env
    path = os.path.join(app.instance_path, "backup_drive_folder.txt")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            return fh.read().strip()
    return ""


def _credenciais(app, escopos: list[str] | None = None):
    """Credencial da conta de serviço; tolera o env JSON quebrado (multi-linha).

    Separada de `_drive_service` na feature 389: o download das fotos da luminária precisa da
    credencial crua (`AuthorizedSession`, em fluxo), não do cliente da API. `escopos` deixa a 389
    pedir só `drive.readonly`; o backup segue com o escopo completo de sempre.
    """
    from google.oauth2 import service_account

    escopos = escopos or _SCOPES
    env_json = os.environ.get("GOOGLE_SHEETS_CREDENTIALS") or ""
    creds = None
    if env_json.strip():
        try:
            info = json.loads(env_json)
            creds = service_account.Credentials.from_service_account_info(info, scopes=escopos)
        except ValueError:
            # .env com o JSON colado em várias linhas — o mesmo defeito que quebrava o
            # talent-sync. Cai para o arquivo em vez de morrer.
            logger.warning("[backup] GOOGLE_SHEETS_CREDENTIALS invalido; usando arquivo")
    if creds is None:
        path = os.path.join(app.instance_path, "credentials", "sheets_service_account.json")
        creds = service_account.Credentials.from_service_account_file(path, scopes=escopos)
    return creds


def _drive_service(app, escopos: list[str] | None = None):
    """Serviço do Drive pela conta de serviço (ver `_credenciais`)."""
    from googleapiclient.discovery import build

    return build("drive", "v3", credentials=_credenciais(app, escopos), cache_discovery=False)


def _upload(service, folder_id: str, local_path: str, name: str, mime: str) -> None:
    from googleapiclient.http import MediaFileUpload

    media = MediaFileUpload(local_path, mimetype=mime, resumable=True,
                            chunksize=10 * 1024 * 1024)
    service.files().create(
        body={"name": name, "parents": [folder_id]},
        media_body=media,
        fields="id",
        supportsAllDrives=True,
    ).execute()


def _prune(service, folder_id: str, prefix: str, keep: int) -> int:
    """Manda para a LIXEIRA os mais antigos além de ``keep``.

    Lixeira, não exclusão: a conta de serviço é "Administrador de conteúdo" no Drive
    compartilhado — pode `trash` mas não `delete` permanente (o delete devolve 404). A lixeira
    de Drive compartilhado se esvazia sozinha em 30 dias, e de quebra dá janela de
    arrependimento a um prune indevido. Os nomes carregam a data — ordenar por nome desc é
    ordenar por idade.
    """
    resp = service.files().list(
        q=f"'{folder_id}' in parents and name contains '{prefix}' and trashed=false",
        fields="files(id, name)", orderBy="name desc", pageSize=100,
        supportsAllDrives=True, includeItemsFromAllDrives=True,
    ).execute()
    velhos = resp.get("files", [])[keep:]
    for f in velhos:
        service.files().update(fileId=f["id"], body={"trashed": True},
                               supportsAllDrives=True).execute()
    return len(velhos)


def run_db_backup(app) -> str:
    """``pg_dump -Fc`` do banco direto para o Drive. Retorna o nome do arquivo enviado."""
    folder = _folder_id(app)
    if not folder:
        raise RuntimeError("BACKUP_DRIVE_FOLDER_ID nao configurado")
    db_url = app.config["SQLALCHEMY_DATABASE_URI"].replace(
        "postgresql+psycopg://", "postgresql://", 1)
    stamp = _dt.datetime.utcnow().strftime("%Y-%m-%d_%H%M")
    nome = f"manto_db_{stamp}.dump"
    caminho = _tmp_no_disco(app, ".dump")
    try:
        subprocess.run(["pg_dump", db_url, "-Fc", "-f", caminho],
                       check=True, capture_output=True, timeout=600)
        service = _drive_service(app)
        _upload(service, folder, caminho, nome, "application/octet-stream")
        removidos = _prune(service, folder, "manto_db_", _KEEP_DB)
        tam = os.path.getsize(caminho) / 1e6
        logger.info("[backup] db OK: %s (%.1f MB), %d antigos removidos", nome, tam, removidos)
        return nome
    finally:
        try:
            os.unlink(caminho)
        except OSError:
            pass


def _estado_midia_path(app) -> str:
    """Arquivo de estado com o instante (UTC ISO) do último backup de mídia bem-sucedido."""
    return os.path.join(app.instance_path, ".backup_media_last.txt")


def _arquivos_desde(app, desde: _dt.datetime) -> list[tuple[str, str]]:
    """Pares (caminho absoluto, arcname) dos arquivos de mídia modificados após ``desde``."""
    corte = desde.timestamp()
    achados: list[tuple[str, str]] = []
    for sub in _MEDIA_SUBDIRS:
        raiz = os.path.join(app.instance_path, sub)
        for dirpath, _dirs, files in os.walk(raiz):
            for f in files:
                p = os.path.join(dirpath, f)
                try:
                    if os.path.getmtime(p) > corte:
                        achados.append((p, os.path.relpath(p, app.instance_path)))
                except OSError:
                    continue
    return achados


def run_media_backup(app, full: bool | None = None) -> str:
    """Backup de mídia INCREMENTAL por padrão; completo 1x/mês (ou quando não há estado).

    A mídia muda pouco no dia a dia — empacotar 5 GB diários desperdiçava banda (que o Render
    cobra além da franquia) e o espaço da conta de serviço. Regime desde 29/08/2026:

    - **Completo** (`manto_media_full_<data>.tar.gz`): dia 1 do mês, ou quando não existe o
      arquivo de estado (primeira execução / disco novo). Retenção: 2.
    - **Incremental** (`manto_media_inc_<data>.tar.gz`): demais dias — só arquivos modificados
      desde o último backup (com 2h de sobreposição por segurança). Retenção: 45. Sem mudanças,
      não envia nada. Restauração = último completo + incrementais posteriores, na ordem.
    """
    folder = _folder_id(app)
    if not folder:
        raise RuntimeError("BACKUP_DRIVE_FOLDER_ID nao configurado")

    agora = _dt.datetime.utcnow()
    estado = _estado_midia_path(app)
    if full is None:
        full = agora.day == 1 or not os.path.exists(estado)

    caminho = _tmp_no_disco(app, ".tar.gz")
    try:
        if full:
            nome = f"manto_media_full_{agora:%Y-%m-%d}.tar.gz"
            with tarfile.open(caminho, "w|gz") as tar:
                for sub in _MEDIA_SUBDIRS:
                    p = os.path.join(app.instance_path, sub)
                    if os.path.isdir(p):
                        tar.add(p, arcname=sub)
        else:
            ultimo = _dt.datetime.fromisoformat(open(estado, encoding="utf-8").read().strip())
            mudados = _arquivos_desde(app, ultimo - _dt.timedelta(hours=2))
            if not mudados:
                open(estado, "w", encoding="utf-8").write(agora.isoformat())
                logger.info("[backup] midia: nada mudou desde %s — nada a enviar", ultimo)
                return "(sem mudancas)"
            nome = f"manto_media_inc_{agora:%Y-%m-%d}.tar.gz"
            with tarfile.open(caminho, "w|gz") as tar:
                for p, arc in mudados:
                    tar.add(p, arcname=arc)

        service = _drive_service(app)
        _upload(service, folder, caminho, nome, "application/gzip")
        if full:
            removidos = _prune(service, folder, "manto_media_full_", _KEEP_MEDIA)
        else:
            removidos = _prune(service, folder, "manto_media_inc_", 45)
        open(estado, "w", encoding="utf-8").write(agora.isoformat())
        tam = os.path.getsize(caminho) / 1e6
        logger.info("[backup] midia OK (%s): %s (%.1f MB), %d antigos removidos",
                    "full" if full else "inc", nome, tam, removidos)
        return nome
    finally:
        try:
            os.unlink(caminho)
        except OSError:
            pass


def start_backup_thread(app) -> None:
    """Thread daemon: banco às 05h/17h UTC (02h/14h SP), mídia às 06h UTC (03h SP).

    Mesmo contrato das outras threads ``_start_*`` de ``create_app``: ``except Exception`` nunca
    deixa a thread morrer; sobe uma cópia POR WORKER do gunicorn — o conjunto ``feitos`` evita
    duplicar no mesmo processo, e execuções repetidas entre workers só custam um upload extra
    inofensivo (nomes iguais não colidem no Drive; a retenção limpa o excesso).
    """
    import threading
    import time

    if not _folder_id(app):
        app.logger.info(
            "[backup] desligado: pasta do Drive nao configurada "
            "(env BACKUP_DRIVE_FOLDER_ID ou instance/backup_drive_folder.txt)")
        return

    def _loop() -> None:
        feitos: set[str] = set()
        while True:
            try:
                agora = _dt.datetime.utcnow()
                slots: list[tuple[str, str]] = []
                if agora.hour in (5, 17):
                    slots.append(("db", f"db-{agora.date()}-{agora.hour}"))
                if agora.hour == 6:
                    slots.append(("media", f"media-{agora.date()}"))
                for tipo, chave in slots:
                    if chave in feitos:
                        continue
                    with app.app_context():
                        if tipo == "db":
                            run_db_backup(app)
                        else:
                            run_media_backup(app)
                    feitos.add(chave)
                if len(feitos) > 100:
                    feitos.clear()
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning("[backup] erro: %s", exc)
            time.sleep(300)

    threading.Thread(target=_loop, daemon=True, name="backup-drive").start()
    app.logger.info("[backup] thread iniciada (db 05h/17h UTC, midia 06h UTC)")
