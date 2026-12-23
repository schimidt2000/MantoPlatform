import logging
import os
import time
from flask import (
    Flask,
    Response,
    abort,
    g,
    render_template,
    request,
    send_file,
    send_from_directory,
    session,
    redirect,
)
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_login import login_required, current_user
from flask_limiter import Limiter
from datetime import datetime
from .config import AVISOS_DE_URL, Config, PLATFORM_BASE_URL  # se seu config.py está na raiz
from .constants import RoleName

from .email_service import mail

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = None  # suprime mensagem automática de "faça login"
# Feature 310 (R8): a chave do limite é o IP do cliente informado pelo Node, não o
# `remote_addr` (que atrás do proxy é o IP da infraestrutura — limite da loja inteira).
from .api_utils import ip_do_cliente as _ip_do_cliente  # noqa: E402
from .api_utils import mascarar_url_webhook  # noqa: E402

limiter = Limiter(key_func=_ip_do_cliente, default_limits=[])


class _MascaraSegredoDoAviso(logging.Filter):
    """Segredo do aviso de pagamento fora do log de acesso do gunicorn (feature 310, R-13).

    O formato de acesso do `render.yaml` grava o caminho (`%(U)s`), e o caminho do aviso É o
    segredo. Mexer no `startCommand` para tirar o caminho já derrubou a produção; o filtro age
    dentro do processo, sem tocar no start.
    """

    def filter(self, record: logging.LogRecord) -> bool:
        from .api_utils import mascarar_url_webhook

        if isinstance(record.args, dict):
            record.args = {
                k: mascarar_url_webhook(v) if isinstance(v, str) else v
                for k, v in record.args.items()
            }
        elif isinstance(record.args, tuple):
            record.args = tuple(
                mascarar_url_webhook(v) if isinstance(v, str) else v for v in record.args
            )
        if isinstance(record.msg, str):
            record.msg = mascarar_url_webhook(record.msg)
        return True


def _is_revendedor_only(user) -> bool:
    """True se o usuário tem APENAS o perfil Revendedor EducaManto (feature 078).

    Multi-perfil (revendedor + outro) NÃO é restrito — preserva os acessos dos demais perfis.
    Usa os papéis reais (não a impersonação), por ser controle de acesso.
    """
    if not user or not getattr(user, "is_authenticated", False):
        return False
    names = {r.name.upper() for r in user.roles}
    return names == {RoleName.REVENDEDOR_EDUCAMANTO}


# Páginas que o Revendedor EducaManto pode acessar (prefixos). O resto é redirecionado à agenda.
_REVENDEDOR_ALLOWED = ("/agenda", "/events/", "/educamanto", "/auth", "/uploads", "/static", "/health")

# Mesma permissão das páginas acima, traduzida para a API que o React consome. SEM isto, todas as
# chamadas `/api/*` do revendedor caíam no `redirect("/agenda")` — inclusive `/api/auth/me` —, e
# como o front recebe o HTML da SPA com status 200 no lugar do JSON, o app inteiro morria em
# silêncio para esse perfil (a calculadora EducaManto entre outras coisas). Não amplia acesso:
# é o espelho exato do que ele já podia abrir quando as telas eram Jinja.
# `/api/busca` (feature 395): a busca geral está na barra de todo mundo. Para quem só é revendedor
# ela devolve apenas Eventos, que ele já lê pela Agenda (`Leitor.interno` em `app/busca/acesso.py`).
_REVENDEDOR_ALLOWED_API = (
    "/api/auth",
    "/api/agenda",
    "/api/events",
    "/api/educamanto",
    "/api/busca",
)


# ── Autorização por subpasta de `/uploads` ────────────────────────────────────
# `/uploads/<path>` servia a árvore INTEIRA de uploads só com `@login_required`: contrato,
# comprovante de pagamento, nota fiscal e documento de identidade de talento ficavam ao alcance
# de QUALQUER papel — inclusive REVENDEDOR_EDUCAMANTO (que tem "/uploads" na allowlist acima) e
# MARKETING. A única barreira era o nome uuid4 do arquivo, e esse nome vem de bandeja no JSON
# das telas. Agora o PRIMEIRO SEGMENTO do caminho decide qual papel é exigido.
#
# O papel de cada subpasta é o mesmo da tela que exibe o arquivo, para não trancar nada que
# já funciona: contrato/comprovante/nota fiscal saem no bloco `show_comercial` de
# `app/api/agenda_read.py::_role_flags` (Comercial/Financeiro/Superadmin) e o documento do
# talento só aparece na ficha, sob `_can_edit_talent` (Casting/Superadmin).
UPLOADS_ROLE_BY_SUBFOLDER = {
    "contracts":   (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN),
    "payments":    (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN),
    "invoices":    (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN),
    "talent_docs": (RoleName.CASTING, RoleName.SUPERADMIN),
    # Feature 399: a foto do material abre para quem registra a cobrança; o comprovante do
    # pagamento direto, só para quem cuida do dinheiro (FR-017).
    "cobrancas_material": (
        RoleName.FIGURINO, RoleName.CASTING, RoleName.FINANCEIRO, RoleName.SUPERADMIN,
    ),
    "cobrancas_material_comprovantes": (RoleName.FINANCEIRO, RoleName.SUPERADMIN),
}

# Comprovante de gasto extra: papel NÃO basta como regra. Qualquer colaborador registra um gasto
# e o próprio `GET /api/gastos` devolve `receipt_url` do gasto dele — exigir FINANCEIRO aqui
# quebraria a tela de quem enviou. Por isso esta subpasta tem checagem de DONO no banco.
UPLOADS_OWNER_CHECKED_SUBFOLDER = "expenses"
# Atestado e anexo de ausência (feature 363): dado de saúde. Abre para o dono da ausência e para
# quem gere o RH; qualquer outro papel recebe 404. As pastas conferidas por dono e a função de cada
# uma ficam em `_UPLOADS_POR_DONO`, logo abaixo das funções.
UPLOADS_ATESTADOS_SUBFOLDER = "atestados"

# Fotos de talento (feature 270): um ano de cache, mas `private` — a rota exige login, e `public`
# autorizaria um cache compartilhado (CDN/proxy) a servir a foto a quem não logou. `immutable` é
# seguro pelo mesmo motivo do catálogo: `save_file` grava cada foto com nome novo (UUID), então
# trocar a foto muda a URL. O resto de `/uploads` (contrato, comprovante, documento) segue sem
# cache longo — nome estável demais e conteúdo sensível demais.
_CACHE_FOTOS_TALENTO = 31_536_000

# Demais subpastas (talent_photos, figurino_photos, figurino_thumbs, catalog_photos,
# acervo_3d_photos, acervo_3d_files, event_obs, ensaio_materials, review, logos) seguem como
# antes — mídia operacional, liberada a qualquer usuário autenticado.


def _has_any_role(user, roles: tuple[str, ...]) -> bool:
    """True se `user` tem pelo menos um dos papéis informados.

    Args:
        user: Usuário autenticado da sessão.
        roles: Nomes de papel já em MAIÚSCULAS (constantes de `RoleName`).
    """
    return any(r.name.upper() in roles for r in user.roles)


def _can_read_expense_receipt(user, relative_path: str) -> bool:
    """True se `user` pode abrir o comprovante de gasto em `relative_path`.

    Passa FINANCEIRO/SUPERADMIN (que veem todos os gastos) ou o autor do gasto. `receipt_path`
    é gravado exatamente como ``expenses/<arquivo>`` (`gastos_ops.save_receipt`), então a
    comparação é direta — sem esse casamento, nenhum arquivo é servido.
    """
    from app.gastos.gastos_ops import is_financeiro
    from app.models import SpecialExpense

    if is_financeiro(user):
        return True
    expense = SpecialExpense.query.filter_by(receipt_path=relative_path).first()
    return expense is not None and expense.created_by_id == user.id


def _can_read_atestado(user, relative_path: str) -> bool:
    """True se `user` pode abrir o anexo de ausência em `relative_path` (feature 363, FR-025).

    Passa quem gere o RH (papel real: o "Ver como" não conta) ou o dono da ausência. `path` é
    gravado exatamente como ``atestados/<arquivo>`` (`ausencia_ops._salvar`); sem esse casamento,
    nenhum arquivo é servido.
    """
    from app.models import Ausencia, AusenciaAnexo
    from app.rh.acesso import pode_gerir_rh

    if pode_gerir_rh(user):
        return True
    dono = (
        db.session.query(Ausencia.user_id)
        .join(AusenciaAnexo, AusenciaAnexo.ausencia_id == Ausencia.id)
        .filter(AusenciaAnexo.path == relative_path)
        .first()
    )
    return dono is not None and dono[0] == user.id


# Pastas em que o papel não basta: quem decide é o dono do registro, conferido no banco.
_UPLOADS_POR_DONO = {
    UPLOADS_OWNER_CHECKED_SUBFOLDER: _can_read_expense_receipt,
    UPLOADS_ATESTADOS_SUBFOLDER: _can_read_atestado,
}


def _subpasta_do_upload(filename: str) -> str:
    """Primeira pasta do caminho pedido em `/uploads`, normalizada (mesma regra do despacho RBAC)."""
    return filename.replace("\\", "/").lstrip("/").split("/", 1)[0].lower()


def _can_read_upload(user, filename: str) -> bool:
    """Decide se `user` pode baixar `filename` da árvore de uploads.

    Args:
        user: Usuário autenticado da sessão.
        filename: Caminho pedido, relativo à raiz de `UPLOAD_FOLDER`.

    Returns:
        True quando a subpasta é mídia operacional (regra antiga: só login), quando o papel do
        usuário cobre a subpasta sensível, ou quando ele é o dono do registro (comprovante de gasto,
        atestado).
    """
    relative_path = filename.replace("\\", "/").lstrip("/")
    subfolder = relative_path.split("/", 1)[0].lower()

    required = UPLOADS_ROLE_BY_SUBFOLDER.get(subfolder)
    if required is not None:
        return _has_any_role(user, required)
    do_dono = _UPLOADS_POR_DONO.get(subfolder)
    if do_dono is not None:
        return do_dono(user, relative_path)
    return True


def _safe_next(value, default="/"):
    """Retorna ``value`` apenas se for um destino interno seguro; senão, ``default`` (feature 074).

    Bloqueia open redirect: aceita caminho relativo interno (``/algo``) ou URL absoluta do **mesmo
    host**; rejeita esquemas/hosts externos (``http://evil``, ``//evil``).
    """
    from urllib.parse import urlparse
    if not value:
        return default
    parsed = urlparse(value)
    if not parsed.scheme and not parsed.netloc:
        # caminho relativo: precisa começar com '/' e não ser protocol-relative ('//')
        if value.startswith("/") and not value.startswith("//"):
            return value
        return default
    # URL absoluta: só aceita o mesmo host da requisição atual
    try:
        if parsed.netloc == request.host:
            return (parsed.path or "/") + (("?" + parsed.query) if parsed.query else "")
    except RuntimeError:
        pass  # fora de contexto de requisição
    return default

def _start_talent_sync(app):
    """Inicia thread de background que importa novos talentos da planilha periodicamente."""
    import threading
    import os as _os

    # Em modo debug o Werkzeug roda 2 processos: o reloader (pai) e o worker (filho).
    # WERKZEUG_RUN_MAIN="true" só existe no filho. Iniciamos a thread apenas lá.
    # Em produção (gunicorn) a variável nunca é definida, então passa direto.
    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    credentials_path = _os.path.abspath(
        _os.path.join("instance", "credentials", "sheets_service_account.json")
    )
    if not _os.path.exists(credentials_path):
        app.logger.info("[talent-sync] credenciais não encontradas — sync desativado")
        return

    SPREADSHEET_ID = app.config.get("TALENTS_SPREADSHEET_ID", "")
    SHEET_NAME     = app.config.get("TALENTS_SHEET_NAME", "Respostas")
    INTERVAL       = app.config.get("TALENTS_SYNC_INTERVAL", 900)

    if not SPREADSHEET_ID:
        app.logger.warning("[talent-sync] TALENTS_SPREADSHEET_ID não configurado — sync desativado")
        return

    def _sync_loop():
        import time
        from datetime import datetime as _dt
        time.sleep(15)  # aguarda o app estar pronto
        while True:
            try:
                from app.talents.importer import import_new_talents_from_sheet
                with app.app_context():
                    result = import_new_talents_from_sheet(
                        spreadsheet_id=SPREADSHEET_ID,
                        sheet_name=SHEET_NAME,
                        credentials_path=credentials_path,
                    )
                    imported = result.get("imported", 0)
                    # Registra o resultado no banco para exibir na UI
                    from app.models import ImportState
                    state = ImportState.query.filter_by(key="talents_form").first()
                    if state:
                        state.last_checked_at = _dt.utcnow()
                        state.last_import_count = imported
                        db.session.commit()
                    if imported > 0:
                        app.logger.info(f"[talent-sync] {imported} novo(s) talento(s) importado(s)")
                    else:
                        app.logger.debug("[talent-sync] nenhum talento novo")
            except Exception as exc:
                app.logger.warning(f"[talent-sync] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_sync_loop, daemon=True, name="talent-sync")
    t.start()
    app.logger.info(f"[talent-sync] thread iniciada (intervalo: {INTERVAL}s)")


def _start_calendar_sync(app):
    """Inicia thread de background que sincroniza a agenda com o Google Calendar.

    Substitui a dependência de um serviço Cron externo: roda dentro do próprio app,
    em intervalos regulares, o ciclo de `app.calendar.sync.run_calendar_sync` — reconfere os
    eventos marcados "Sumiu do Google Agenda" e, por mês, sincroniza e limpa conferindo no
    Google (feature 303). Não é o mesmo que o "Sincronizar agora" de /admin/sync, que não limpa.
    Um claim atômico no banco garante execução única entre os workers do gunicorn.
    """
    import threading
    import os as _os

    # Mesma guarda de dev do talent-sync: em modo debug, só roda no processo filho.
    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    INTERVAL = app.config.get("CALENDAR_SYNC_INTERVAL", 600)

    def _sync_loop():
        import time
        time.sleep(15)  # aguarda o app estar pronto
        from app.calendar.sync import run_calendar_sync, _claim_auto_sync
        while True:
            try:
                with app.app_context():
                    if _claim_auto_sync(INTERVAL):
                        result = run_calendar_sync()
                        if result["errors"]:
                            app.logger.warning(
                                f"[calendar-sync] ciclo com {result['errors']} erro(s)"
                            )
                        else:
                            app.logger.debug(
                                f"[calendar-sync] {result['months']} mês(es) sincronizado(s)"
                            )
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[calendar-sync] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_sync_loop, daemon=True, name="calendar-sync")
    t.start()
    app.logger.info(f"[calendar-sync] thread iniciada (intervalo: {INTERVAL}s)")


def _start_review_cleanup(app):
    """Thread diária que remove os arquivos de revisão vencidos (feature 090).

    Materiais de revisão expiram em 7 dias; esta rotina apaga só o arquivo do armazenamento
    (registro e comentários permanecem). Idempotente — rodar em vários workers é inofensivo.
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    INTERVAL = app.config.get("REVIEW_CLEANUP_INTERVAL", 24 * 3600)

    def _loop():
        import time
        time.sleep(30)  # aguarda o app estar pronto
        from app.notificacoes.notificacoes_ops import limpar_antigas
        from app.revisao.cleanup import cleanup_expired_review_files
        while True:
            try:
                with app.app_context():
                    removed = cleanup_expired_review_files()
                    if removed:
                        app.logger.info(f"[review-cleanup] {removed} arquivo(s) de revisão removido(s)")
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[review-cleanup] erro: {exc}")
            try:
                # Retenção das notificações (feature 272): segunda rotina do mesmo laço diário, sem
                # claim atômico — apagar por idade é idempotente, três workers produzem o mesmo
                # resultado e nenhum efeito externo (mesma justificativa deste laço em docs/04 §7).
                with app.app_context():
                    apagadas = limpar_antigas()
                    if apagadas:
                        app.logger.info(f"[review-cleanup] {apagadas} notificação(ões) antiga(s) apagada(s)")
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[review-cleanup] erro na limpeza de notificações: {exc}")
            try:
                # Feature 400: crédito da cliente perto de vencer. Também sem claim: a chave do aviso
                # (crédito + validade) é única no banco, então dois workers não avisam duas vezes.
                with app.app_context():
                    from app.financeiro.credito_ops import avisar_vencimentos

                    avisados = avisar_vencimentos()
                    if avisados:
                        app.logger.info(f"[review-cleanup] {avisados} aviso(s) de crédito vencendo")
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[review-cleanup] erro no aviso de crédito: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="review-cleanup")
    t.start()
    app.logger.info(f"[review-cleanup] thread iniciada (intervalo: {INTERVAL}s)")


def _start_virtual_sweep(app):
    """Thread das rotinas periódicas da Loja de Interações Virtuais (feature 205).

    Mesmo padrão de `_start_calendar_sync`: thread daemon, intervalo configurável, `app_context`
    dentro do laço e `except Exception` que **nunca** deixa a thread morrer (FR-057b).

    Roda as **três** rotinas que o FR-057 nomeia — expiração de reservas, retentativa de sala e
    alerta de prazo de vídeo —, todas dentro de `virtuais_ops.ciclo_de_varredura()`. Uma thread só
    porque as três compartilham o mesmo lock de execução única.

    O claim atômico (`virtuais_ops.claim_sweep`) é obrigatório aqui, não opcional: o Railway roda
    vários workers gunicorn, e dois processos expirando a mesma reserva ao mesmo tempo é a corrida
    que o soft lock existe para evitar (FR-057a).
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    INTERVAL = app.config.get("VIRTUAL_SWEEP_INTERVAL", 60)

    def _loop():
        import time
        time.sleep(20)  # aguarda o app estar pronto
        from app.marketing.virtuais_ops import ciclo_de_varredura, claim_sweep
        while True:
            try:
                with app.app_context():
                    if claim_sweep(INTERVAL):
                        resumo = ciclo_de_varredura()
                        reservas = resumo.get("reservas") or {}
                        salas = resumo.get("salas") or {}
                        prazos = resumo.get("prazos") or 0
                        if any(reservas.values()) or any(salas.values()) or prazos:
                            app.logger.info(
                                "[virtual-sweep] reservas=%s salas=%s prazos_alertados=%s",
                                reservas, salas, prazos,
                            )
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[virtual-sweep] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="virtual-sweep")
    t.start()
    app.logger.info(f"[virtual-sweep] thread iniciada (intervalo: {INTERVAL}s)")


def _volta_da_caixa(app) -> None:
    """Uma volta do dreno da caixa de avisos (feature 340) — separada para o verify chamar só ela.

    Sem lock de execução única: a reivindicação por linha (`FOR UPDATE SKIP LOCKED` + arrendamento)
    já impede dois workers de pegarem o mesmo aviso, e cada worker drenar o que achar só encurta a
    fila.
    """
    from app.marketing.virtuais_ops import drenar_caixa_de_avisos

    with app.app_context():
        resumo = drenar_caixa_de_avisos()
        if any(resumo.values()):
            app.logger.info("[caixa-de-avisos] %s", resumo)


def _start_caixa_de_avisos(app):
    """Thread que drena a caixa de avisos de pagamento a cada 10 s (feature 340).

    O `manto-avisos` guarda o aviso da InfinitePay mesmo com este backend fora num deploy; esta
    thread o passa para a fila da 310. A varredura de 60 s também drena (primeira rotina), mas
    esperar por ela seria regressão: antes da caixa o aviso era decidido na hora.
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    INTERVAL = app.config.get("VIRTUAL_CAIXA_INTERVAL", 10)

    def _loop():
        import time
        time.sleep(20)  # aguarda o app estar pronto (e o `flask db upgrade` do start)
        while True:
            try:
                _volta_da_caixa(app)
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[caixa-de-avisos] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="caixa-de-avisos")
    t.start()
    app.logger.info(f"[caixa-de-avisos] thread iniciada (intervalo: {INTERVAL}s)")


def _passada_whatsapp(app: Flask) -> None:
    """Uma passada da varredura do WhatsApp (feature 325), só com o módulo ligado."""
    from app.conversas.configuracao import canais_ligados
    from app.conversas.varredura import ciclo_de_varredura

    with app.app_context():
        # Feature 330: o Instagram sozinho também precisa da varredura (avisos, mídia, alerta).
        if not canais_ligados():
            return
        resumo = ciclo_de_varredura()
        if any(resumo.values()):
            app.logger.info("[whatsapp-sweep] %s", resumo)


def _start_whatsapp_sweep(app: Flask) -> None:
    """Thread que refaz avisos e mídias do WhatsApp que ficaram pelo caminho (feature 325).

    O webhook grava o aviso cru e responde 200; o processamento roda numa thread que o deploy
    pode matar. Esta varredura pega o que ficou ``pendente``/``processando`` e a mídia que não
    baixou. Cada um dos 3 workers do gunicorn roda a sua cópia, sem lock de ciclo: o claim é por
    linha (``UPDATE … WHERE estado='pendente'``), então ninguém processa a mesma linha duas vezes
    (research R5). Só sobe com o módulo ligado.
    """
    import os as _os
    import threading
    import time

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    from app.conversas.constantes import VARREDURA_INTERVALO_S

    def _loop() -> None:
        time.sleep(45)  # aguarda o app estar pronto
        while True:
            try:
                _passada_whatsapp(app)
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[whatsapp-sweep] erro: {exc}")
            time.sleep(VARREDURA_INTERVALO_S)

    t = threading.Thread(target=_loop, daemon=True, name="whatsapp-sweep")
    t.start()
    app.logger.info(f"[whatsapp-sweep] thread iniciada (intervalo: {VARREDURA_INTERVALO_S}s)")


def _passada_ponto_lembretes(app: Flask) -> None:
    """Uma passada dos lembretes do ponto (feature 376). Sem push configurado, sai sem tocar o banco."""
    from app.rh import lembrete_ops

    with app.app_context():
        try:
            enviados = lembrete_ops.ciclo()
            if enviados:
                app.logger.info("[ponto-lembretes] %s lembrete(s) mandado(s)", enviados)
        finally:
            # A sessão da thread não pode segurar conexão nem transação abortada até o próximo
            # minuto (ex.: a tabela ainda não existe porque a migration não rodou).
            db.session.remove()


def _start_ponto_lembretes(app: Flask) -> None:
    """Thread de minuto que manda os lembretes do ponto no celular (feature 376, research R-8).

    Cada um dos 3 workers do gunicorn roda a sua cópia, sem lock de ciclo: a restrição única de
    ``ponto_lembretes`` decide quem manda cada lembrete (R-7). Dorme 75 s antes da primeira passada
    porque o `startCommand` roda `flask db upgrade && python seed.py` sem `MANTO_SEM_THREADS`: esses
    processos terminam antes disso, e neles a tabela pode ainda não existir. Se mesmo assim faltar,
    a passada falha, registra e tenta de novo no minuto seguinte.
    """
    import os as _os
    import threading
    import time

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    from app.rh.constantes import LEMBRETES_INTERVALO_S

    def _loop() -> None:
        time.sleep(75)  # aguarda o app estar pronto (e o `flask db upgrade` do start)
        while True:
            try:
                _passada_ponto_lembretes(app)
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[ponto-lembretes] erro: {exc}")
            time.sleep(LEMBRETES_INTERVALO_S)

    threading.Thread(target=_loop, daemon=True, name="ponto-lembretes").start()
    app.logger.info(f"[ponto-lembretes] thread iniciada (intervalo: {LEMBRETES_INTERVALO_S}s)")


def _start_nfc_video_worker(app):
    """Thread que converte os vídeos das tags NFC, um de cada vez (feature 297).

    Por que existe: os vídeos chegavam crus da câmera (4K, até 76 Mbps, 147 MB) e nenhuma cliente
    em rede móvel conseguia assistir. Converter na própria requisição prenderia quem enviou por
    minutos, então a rota só grava o arquivo e enfileira; quem converte é este laço.

    Por que UM de cada vez, e não uma piscina de trabalhadores: o contêiner do Render tem **uma
    CPU**, compartilhada com os três workers do gunicorn que atendem o ERP. Duas conversões
    simultâneas não terminariam mais rápido — apenas deixariam o sistema lento para todo mundo. O
    ffmpeg ainda roda em `nice -n 19` com uma linha de execução só (`video_ops`).

    Os três workers do gunicorn sobem esta thread cada um. Quem impede o trabalho em triplicata é
    o claim atômico de `reivindicar_proxima_entrega`, não o startup — mesmo desenho do
    `virtual-sweep` acima, com a trava na linha do trabalho em vez de em `site_settings`.

    O laço drena a fila inteira a cada ciclo: depois de converter um vídeo, tenta o próximo na
    hora. Só volta a dormir quando não há mais nada — é o que faz três envios seguidos não
    esperarem três ciclos de relógio.
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    INTERVAL = app.config.get("NFC_VIDEO_WORKER_INTERVAL", 20)

    def _loop():
        import time

        time.sleep(25)  # deixa o app subir e o `flask db upgrade` do start terminar
        from app.impressoes3d import nfc_ops, video_ops

        with app.app_context():
            if not video_ops.ffmpeg_disponivel():
                app.logger.warning(
                    "[nfc-video] ffmpeg ausente neste contêiner — os vídeos serão entregues como "
                    "vierem. Ver docs/05 (o ffmpeg não é declarado no render.yaml)."
                )
        while True:
            try:
                with app.app_context():
                    # Primeiro devolve à fila o que um deploy deixou preso no meio do caminho.
                    presas = nfc_ops.destravar_presas()
                    if presas:
                        app.logger.info(f"[nfc-video] {presas} entrega(s) destravada(s)")
                    while True:
                        entrega = nfc_ops.processar_proxima()
                        if entrega is None:
                            break
                        app.logger.info(
                            "[nfc-video] entrega %s → %s (%s bytes)",
                            entrega.id, entrega.processing_status, entrega.file_size_bytes,
                        )
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[nfc-video] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="nfc-video")
    t.start()
    app.logger.info(f"[nfc-video] thread iniciada (intervalo: {INTERVAL}s)")


def _start_email_bounce_sweep(app):
    """Thread que lê as devoluções de email na caixa do remetente (feature 219).

    Quando alguém se cadastra com o email errado (`hotmail.con`) ou com a caixa lotada, a falha só
    existe como aviso do Mail Delivery Subsystem na caixa de quem enviou — o sistema nunca ficava
    sabendo. Esta varredura transforma essas devoluções em fila de contato para o casting.

    A leitura é **somente leitura** (`EXAMINE` + `BODY.PEEK`): nada é marcado como lido, movido ou
    apagado. E, como o Railway roda vários workers gunicorn, o claim atômico é obrigatório aqui —
    sem ele, cada worker abriria a própria conexão IMAP no mesmo minuto.
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    if not app.config.get("EMAIL_BOUNCE_SWEEP_ENABLED", True):
        app.logger.info("[email-bounce] varredura desativada por configuração")
        return

    username = app.config.get("MAIL_USERNAME", "")
    password = app.config.get("MAIL_PASSWORD", "")
    if not username or not password:
        app.logger.info("[email-bounce] MAIL_USERNAME/MAIL_PASSWORD ausentes — varredura desativada")
        return

    INTERVAL = app.config.get("EMAIL_BOUNCE_SWEEP_INTERVAL", 1800)
    LOOKBACK = app.config.get("EMAIL_BOUNCE_LOOKBACK_DAYS", 90)

    def _loop():
        import time
        time.sleep(45)  # depois das demais: a caixa não vai a lugar nenhum
        from app.integracoes.imap_client import ImapUnavailableError
        from app.talents import bounce_ops
        while True:
            try:
                with app.app_context():
                    if bounce_ops.claim_sweep(INTERVAL):
                        resumo = bounce_ops.sweep(username, password, LOOKBACK)
                        if resumo["novas"]:
                            app.logger.info(
                                "[email-bounce] %s devolução(ões) nova(s) na fila "
                                "(%s ignorada(s) de endereço desconhecido)",
                                resumo["novas"], resumo["ignoradas_desconhecidas"],
                            )
            except ImapUnavailableError as exc:
                # Caso esperado: App Password revogada ou IMAP desligado no Workspace. Avisa sem
                # empilhar traceback a cada 30 minutos.
                app.logger.warning(f"[email-bounce] caixa indisponível: {exc}")
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[email-bounce] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="email-bounce")
    t.start()
    app.logger.info(f"[email-bounce] thread iniciada (intervalo: {INTERVAL}s)")


def _start_pix_email_sweep(app):
    """Thread que lê os avisos de PIX recebido do Inter e liga cada PIX à venda (feature 318).

    Mesma caixa e mesma credencial do bounce (219), **só leitura**. Uma rodada por ciclo entre os
    workers (`pix_email_ops.claim_sweep`). Dois interruptores: `PIX_EMAIL_SWEEP_ENABLED` (desligado
    onde o e-mail é suprimido — o banco local, espelho com credencial real) e o da tela
    (`SiteSetting.pix_email_ativo`, nasce desligado; lido a cada rodada dentro de `rodada()`).
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return
    if not app.config.get("PIX_EMAIL_SWEEP_ENABLED", True):
        app.logger.info("[pix-email] leitura desativada por configuração")
        return
    if not app.config.get("MAIL_USERNAME") or not app.config.get("MAIL_PASSWORD"):
        app.logger.warning("[pix-email] MAIL_USERNAME/MAIL_PASSWORD ausentes — leitura desativada")
        return

    INTERVAL = app.config.get("PIX_EMAIL_SWEEP_INTERVAL", 900)

    def _loop():
        import time
        time.sleep(75)  # depois do bounce: não abrir duas conexões IMAP no mesmo instante
        from app.financeiro import pix_email_ops
        while True:
            try:
                with app.app_context():
                    if pix_email_ops.claim_sweep(INTERVAL):
                        resumo = pix_email_ops.rodada()
                        if resumo.get("novos") or resumo.get("religados"):
                            app.logger.info("[pix-email] rodada: %s", resumo)
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[pix-email] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="pix-email")
    t.start()
    app.logger.info(f"[pix-email] thread iniciada (intervalo: {INTERVAL}s)")


def _start_invite_reminders(app):
    """Thread que cobra confirmação de convite por e-mail (feature 231).

    O laço acorda de hora em hora, mas quem decide se **hoje** já teve rodada é
    `invite_reminders.rodar_lembretes()`: ele tem a trava atômica em `site_settings` (os 3 workers
    do gunicorn acordam juntos) e a trava de horário (9h–20h de Brasília). Acordar de hora em hora
    e deixar a decisão lá dentro é o que faz a rodada acontecer mesmo que o container reinicie no
    meio do dia — um laço de 24h dormiria e perderia o dia inteiro.

    Desligável por `INVITE_REMINDERS_ENABLED=false` sem deploy de código.
    """
    import os as _os
    import threading

    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return

    if not app.config.get("INVITE_REMINDERS_ENABLED", True):
        app.logger.info("[invite-reminders] cobrança automática desativada por configuração")
        return

    INTERVAL = app.config.get("INVITE_REMINDERS_INTERVAL", 3600)

    def _loop():
        import time
        time.sleep(60)  # por último: nada aqui é urgente no primeiro minuto do processo
        from app.calendar import invite_reminders
        while True:
            try:
                with app.app_context():
                    resultado = invite_reminders.rodar_lembretes()
                    if resultado["enviados"]:
                        app.logger.info(
                            "[invite-reminders] %s e-mail(s) para %s cargo(s) sem confirmação",
                            resultado["enviados"], resultado["cargos"],
                        )
                    if resultado["pulados"].get("falha_no_envio"):
                        app.logger.warning(
                            "[invite-reminders] %s envio(s) falharam",
                            resultado["pulados"]["falha_no_envio"],
                        )
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[invite-reminders] erro: {exc}")
            time.sleep(INTERVAL)

    t = threading.Thread(target=_loop, daemon=True, name="invite-reminders")
    t.start()
    app.logger.info(f"[invite-reminders] thread iniciada (intervalo: {INTERVAL}s)")


def _start_clicksign_sync(app):
    """Conferência periódica com a ClickSign (feature 317): cobre o aviso perdido em deploy.

    Uma passada incremental a cada 30 min (1–2 requisições), com o lock atômico de
    `sincronizar_ops` (os 3 workers acordam juntos). Sem token, não sobe e avisa no log — lido
    da config, nunca do `SiteSetting`: o `startCommand` roda `flask db upgrade && python seed.py`
    sem `MANTO_SEM_THREADS`, e nesse processo as colunas novas ainda não existem (analyze R14).
    Pelo mesmo motivo, dorme antes de tocar o banco.
    """
    import os as _os
    import threading

    if not app.config.get("CLICKSIGN_ACCESS_TOKEN"):
        app.logger.warning("[clicksign] integração desligada: CLICKSIGN_ACCESS_TOKEN vazio")
        return
    flask_env = _os.environ.get("FLASK_ENV", "")
    if flask_env == "development" and _os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        return
    if not app.config.get("CLICKSIGN_SYNC_ENABLED", True):
        app.logger.info("[clicksign] conferência periódica desativada por configuração")
        return

    INTERVAL = app.config.get("CLICKSIGN_SYNC_INTERVAL", 1800)

    def _loop():
        import time
        time.sleep(90)
        from app.contratos import sincronizar_ops
        while True:
            try:
                with app.app_context():
                    resultado = sincronizar_ops.sincronizar(motivo="periodica")
                    if resultado.get("erro"):
                        app.logger.warning(f"[clicksign] passada periódica: {resultado['erro']}")
            except Exception as exc:  # noqa: BLE001 — nunca deixar a thread morrer
                app.logger.warning(f"[clicksign] erro: {exc}")
            time.sleep(INTERVAL)

    threading.Thread(target=_loop, daemon=True, name="clicksign-sync").start()
    app.logger.info(f"[clicksign] conferência periódica iniciada (intervalo: {INTERVAL}s)")


def create_app():
    from urllib.parse import quote as _url_quote
    app = Flask(__name__)
    app.config.from_object(Config)
    # Feature 310: máscara do segredo do aviso nos logs de acesso (gunicorn) e da aplicação. O
    # `app.logger` entra porque o "Exception on <caminho>" do Flask num 500 grava o caminho — e o
    # caminho do aviso É o segredo.
    for _log in (logging.getLogger("gunicorn.access"), logging.getLogger("gunicorn.error"),
                 logging.getLogger("werkzeug"), app.logger):
        if not any(isinstance(f, _MascaraSegredoDoAviso) for f in _log.filters):
            _log.addFilter(_MascaraSegredoDoAviso())
    app.jinja_env.filters['urlencode'] = _url_quote

    # Hotfix 269b: os endereços que saem para gente de fora ficam registrados no log do deploy —
    # foi uma variável errada e invisível (`PORTAL_URL=http://localhost:5000` no painel do Render)
    # que mandou convite e redefinição de senha para o localhost do remetente.
    for _aviso in AVISOS_DE_URL:
        app.logger.error("[config] %s", _aviso)
    app.logger.info(
        "[links externos] portal=%s plataforma=%s",
        app.config.get("PORTAL_URL"), app.config.get("PUBLIC_BASE_URL"),
    )
    # Feature 310 (constituição XIV): estado da InfinitePay no log do deploy. A API Key ausente é
    # estado válido (fluxo legado), mas precisa ser visível — foi o silêncio que fez tokens sumirem
    # na migração para o Render.
    app.logger.info(
        "[infinitepay] travada=%s api_key=%s",
        app.config.get("INFINITEPAY_SUPPRESS_CALLS"),
        "configurada" if app.config.get("INFINITEPAY_API_KEY") else "ausente (link sem validade)",
    )
    if not app.config.get("MANTO_PROXY_SECRET") and not app.config.get("TESTING"):
        app.logger.warning(
            "[proxy] MANTO_PROXY_SECRET ausente: X-Manto-Client-Ip aceito sem prova — quem chamar "
            "o backend direto escapa dos limites de taxa. Configure o mesmo valor no frontend."
        )
    # Feature 325 (XIV): o WhatsApp sem as quatro chaves é um módulo desligado — precisa aparecer
    # no log do deploy, senão some em silêncio como os tokens da migração para o Render.
    _whatsapp_minimo = ("WHATSAPP_ACCESS_TOKEN", "WHATSAPP_APP_SECRET", "WHATSAPP_VERIFY_TOKEN",
                        "WHATSAPP_PHONE_NUMBER_ID")
    _whatsapp_faltando = [k for k in _whatsapp_minimo if not app.config.get(k)]
    app.logger.info(
        "[whatsapp] ligado=%s travado=%s versao=%s",
        not _whatsapp_faltando, app.config.get("WHATSAPP_SUPPRESS_SEND"),
        app.config.get("WHATSAPP_GRAPH_VERSION"),
    )
    if _whatsapp_faltando and not app.config.get("TESTING"):
        app.logger.warning(
            "[whatsapp] Conversas desligado: faltam %s (painel do Render).", ", ".join(_whatsapp_faltando)
        )
    # Feature 330 (XIV): o Instagram Direct usa o segredo e a verificação do app do WhatsApp.
    _instagram_minimo = ("INSTAGRAM_ACCESS_TOKEN", "INSTAGRAM_PAGE_ID", "INSTAGRAM_ACCOUNT_ID",
                         "WHATSAPP_APP_SECRET", "WHATSAPP_VERIFY_TOKEN")
    _instagram_faltando = [k for k in _instagram_minimo if not app.config.get(k)]
    app.logger.info(
        "[instagram] ligado=%s travado=%s", not _instagram_faltando, app.config.get("WHATSAPP_SUPPRESS_SEND")
    )
    if _instagram_faltando and not app.config.get("TESTING"):
        app.logger.warning(
            "[instagram] Direct desligado: faltam %s (painel do Render).", ", ".join(_instagram_faltando)
        )
    # Feature 334 (XIV): a campanha do anúncio vem da Meta com o token próprio ou o do WhatsApp.
    app.logger.info(
        "[anuncios] consulta da campanha ligada=%s (token %s)",
        bool(app.config.get("META_ANUNCIOS_TOKEN") or app.config.get("WHATSAPP_ACCESS_TOKEN")),
        "próprio" if app.config.get("META_ANUNCIOS_TOKEN") else "do WhatsApp",
    )
    # Feature 332 (XIV): sem o par VAPID, ou com um par que não confere, os avisos no celular ficam
    # desligados (`push_ops.chaves`).
    from app.push.webpush import par_valido as _par_vapid_valido

    _vapid_publica = (app.config.get("WEB_PUSH_VAPID_PUBLICA") or "").strip()
    _vapid_privada = (app.config.get("WEB_PUSH_VAPID_PRIVADA") or "").strip()
    _push_completo = bool(_vapid_publica and _vapid_privada)
    _push_ligado = _push_completo and _par_vapid_valido(_vapid_publica, _vapid_privada)
    app.logger.info("[push] ligado=%s travado=%s", _push_ligado, app.config.get("WEB_PUSH_SUPPRESS"))
    if not _push_completo and not app.config.get("TESTING"):
        app.logger.warning(
            "[push] Avisos no celular desligados: faltam WEB_PUSH_VAPID_PUBLICA e WEB_PUSH_VAPID_PRIVADA."
        )
    elif _push_completo and not _push_ligado:
        app.logger.warning(
            "[push] Avisos no celular desligados: a WEB_PUSH_VAPID_PUBLICA não é a da WEB_PUSH_VAPID_PRIVADA "
            "(cole novamente as duas linhas do `flask webpush-chaves`)."
        )

    from app.money import format_brl
    app.jinja_env.filters['brl'] = format_brl

    # Absolute paths for uploads (avoids CWD resolution issues)
    _instance = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'instance'))
    app.config.setdefault("UPLOAD_FOLDER",          os.path.join(_instance, "uploads"))
    app.config.setdefault("UPLOAD_CONTRACTS",        os.path.join(_instance, "uploads", "contracts"))
    app.config.setdefault("UPLOAD_PAYMENTS",         os.path.join(_instance, "uploads", "payments"))
    app.config.setdefault("UPLOAD_INVOICES",         os.path.join(_instance, "uploads", "invoices"))
    app.config.setdefault("UPLOAD_FIGURINO_THUMBS",  os.path.join(_instance, "uploads", "figurino_thumbs"))
    app.config.setdefault("UPLOAD_FIGURINO_PHOTOS",  os.path.join(_instance, "uploads", "figurino_photos"))
    app.config.setdefault("UPLOAD_EVENT_OBS",         os.path.join(_instance, "uploads", "event_obs"))
    app.config.setdefault("UPLOAD_EXPENSES",          os.path.join(_instance, "uploads", "expenses"))
    # Vídeos da Loja de Interações Virtuais (feature 205): irmão de `uploads`, nunca dentro dele —
    # a rota `/uploads/<path>` serve qualquer coisa que caia lá, e o vídeo só pode sair pelo
    # endpoint que valida o acesso a cada requisição (FR-038e).
    if not app.config.get("VIRTUAL_VIDEO_FOLDER"):
        app.config["VIRTUAL_VIDEO_FOLDER"] = os.path.join(_instance, "virtual_videos")
    os.makedirs(app.config["VIRTUAL_VIDEO_FOLDER"], exist_ok=True)
    # Entregas de mídia das tags NFC (feature 261): mesmo racional do vídeo da 205 acima — irmã
    # de `uploads`, nunca dentro dela.
    if not app.config.get("NFC_MEDIA_FOLDER"):
        app.config["NFC_MEDIA_FOLDER"] = os.path.join(_instance, "nfc_media")
    os.makedirs(app.config["NFC_MEDIA_FOLDER"], exist_ok=True)
    # Mídia das conversas do WhatsApp (feature 325): mesmo racional — irmã de `uploads`, só sai
    # por `GET /api/conversas/midia/<id>`, e entra no backup (`_MEDIA_SUBDIRS`).
    if not app.config.get("CONVERSAS_MEDIA_FOLDER"):
        app.config["CONVERSAS_MEDIA_FOLDER"] = os.path.join(_instance, "conversas_midia")
    os.makedirs(app.config["CONVERSAS_MEDIA_FOLDER"], exist_ok=True)
    # Subpastas da conversão de vídeo (feature 297). O arquivo ENTREGUE continua na raiz de
    # `nfc_media`, com os mesmos nomes de sempre — quem muda de lugar é só o que é novo:
    #   entrada/  o arquivo cru recebido, que vive entre o envio e o fim da conversão
    #   mestres/  a versão 1080p sem moldura, origem de todo reprocessamento
    #   sistema/  a moldura PNG e o vídeo de abertura, dois arquivos únicos de toda a plataforma
    # Ficam DENTRO de `nfc_media` de propósito: o backup de mídia empacota essa pasta inteira
    # (`app/backup_drive.py`), então as três entram no pacote sem tocar em mais nada.
    app.config["NFC_ENTRADA_FOLDER"] = os.path.join(app.config["NFC_MEDIA_FOLDER"], "entrada")
    app.config["NFC_MESTRES_FOLDER"] = os.path.join(app.config["NFC_MEDIA_FOLDER"], "mestres")
    app.config["NFC_SISTEMA_FOLDER"] = os.path.join(app.config["NFC_MEDIA_FOLDER"], "sistema")
    os.makedirs(app.config["NFC_ENTRADA_FOLDER"], exist_ok=True)
    os.makedirs(app.config["NFC_MESTRES_FOLDER"], exist_ok=True)
    os.makedirs(app.config["NFC_SISTEMA_FOLDER"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_CONTRACTS"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_PAYMENTS"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_INVOICES"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FIGURINO_THUMBS"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FIGURINO_PHOTOS"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_EVENT_OBS"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_EXPENSES"], exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    mail.init_app(app)
    limiter.init_app(app)

    # ── CORS para a SPA React (feature 144) ───────────────────────────────────
    # Só habilita quando há origens configuradas (produção: domínios dos bundles React).
    # Em desenvolvimento o proxy do Vite torna as chamadas same-origin — CORS dispensável.
    # O import fica DENTRO do if e protegido de propósito: enquanto a SPA não estiver no ar,
    # esta feature é inerte, e ela nunca pode impedir o ERP inteiro de subir por causa de uma
    # dependência ausente (o start do Railway repete só 3 vezes antes de desistir).
    _cors_origins = [
        o.strip() for o in os.getenv("CORS_ALLOWED_ORIGINS", "").split(",") if o.strip()
    ]
    if _cors_origins:
        try:
            from flask_cors import CORS

            CORS(app, resources={r"/api/*": {"origins": _cors_origins}}, supports_credentials=True)
        except Exception:
            app.logger.exception(
                "[cors] flask-cors indisponível — API seguirá sem CORS (SPA cross-origin falhará)"
            )

    # ── Requisição lenta vira log, não reclamação de usuário ───────────────────
    #
    # Mede só o tempo de PROCESSAMENTO: numa resposta de arquivo o `after_request` dispara
    # quando o `send_file` monta a resposta, antes de o corpo ir pela rede — a duração real de
    # um download só aparece no access log do gunicorn. Os dois se complementam: aqui pega
    # banco/API externa travando, lá pega transferência longa.
    _SLOW_REQUEST_S = 5.0

    @app.before_request
    def _stamp_request_start():
        g._started_at = time.monotonic()

    @app.after_request
    def _log_slow_request(resp):
        started = getattr(g, "_started_at", None)
        if started is not None:
            elapsed = time.monotonic() - started
            if elapsed >= _SLOW_REQUEST_S:
                app.logger.warning(
                    f"[slow] {elapsed:.1f}s {request.method} "
                    f"{mascarar_url_webhook(request.path)} -> {resp.status_code}"
                )
        return resp

    # ── Segurança: cabeçalhos em todas as respostas (feature 074) ──────────────
    @app.after_request
    def _security_headers(resp):
        resp.headers.setdefault("X-Content-Type-Options", "nosniff")
        resp.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        resp.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        # `geolocation=(self)` desde a 363: o ponto da equipe lê a posição no toque de bater. O
        # `index.html` das SPAs sai do Node, não daqui; o valor fica coerente para a feature não
        # depender desse detalhe.
        resp.headers.setdefault(
            "Permissions-Policy", "geolocation=(self), microphone=(), camera=()"
        )
        # Sistema interno — nenhuma página deve ser indexada por buscadores (feature 127).
        resp.headers.setdefault("X-Robots-Tag", "noindex, nofollow, noarchive")
        # CSP mínima: protege clickjacking, base-tag e hijack de <form> sem restringir
        # script/style/img/font/frame-src (não quebra inline nem integrações externas).
        resp.headers.setdefault(
            "Content-Security-Policy",
            "object-src 'none'; base-uri 'self'; frame-ancestors 'self'; form-action 'self'",
        )
        # HSTS só sob HTTPS (atrás do proxy do Railway, confere X-Forwarded-Proto).
        if request.is_secure or request.headers.get("X-Forwarded-Proto") == "https":
            resp.headers.setdefault(
                "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
            )
        return resp

    # ── O cookie de sessão fantasma (feature 295) ──────────────────────────────
    #
    # A feature 144 ligou `SESSION_COOKIE_DOMAIN=".mantoproducoes.com.br"` para a SPA em
    # `beta.*` compartilhar a sessão com `app.*`. O beta saiu do ar e a variável foi
    # desligada — mas o cookie que ela criou ficou nos navegadores. Quem logou naquele
    # período carrega DOIS cookies `session`: o do domínio pai, órfão, e o host-only de
    # hoje. O navegador manda os dois na mesma requisição e o Werkzeug lê só o primeiro
    # (`request.cookies.get`), que com o mesmo `Path` é o mais ANTIGO — o órfão. Resultado:
    # o login grava o cookie bom, a requisição seguinte é lida pelo órfão e responde 401.
    # Para sempre, porque o servidor não escreve mais naquele domínio e portanto não tem
    # como sobrescrevê-lo. A única saída era apagar cookie pelo inspetor do navegador.
    #
    # Recolher o órfão é trabalho do servidor. A resposta carimba a exclusão em dois momentos:
    #
    #  a) TODO login (`marca_para_recolher_cookie_orfao`), porque ali o servidor está reescrevendo
    #     a sessão e qualquer cookie de mesmo nome em outro domínio é obsoleto por definição. Sem
    #     isto o recolhimento ainda funciona, mas só na requisição seguinte: a pessoa loga, a
    #     primeira consulta é lida pelo órfão, toma 401 e volta para o login. Cura, cobrando um
    #     login extra de quem já estava perdido.
    #  b) Fora do login, quando chegam dois `session` E ninguém se autenticou na requisição — a
    #     sessão que está funcionando nunca é tocada, e a quebrada se cura sozinha, inclusive na
    #     própria resposta 401.
    #
    # O `delete_cookie` precisa repetir nome, domínio e path do original, senão o navegador cria um
    # cookie novo em vez de apagar o velho.
    @app.after_request
    def _recolhe_cookie_de_sessao_orfao(resp):
        obsoletos = app.config.get("SESSION_COOKIE_DOMINIOS_OBSOLETOS") or []
        if not obsoletos:
            return resp

        from .session_cookies import FLAG_RECOLHER

        nome = app.config.get("SESSION_COOKIE_NAME") or "session"
        if not getattr(g, FLAG_RECOLHER, False):
            if len(request.cookies.getlist(nome)) < 2:
                return resp
            # O portal autentica por `session["talent_id"]`, fora do Flask-Login — os dois testes
            # cobrem staff e artista. Se qualquer um respondeu, a sessão desta requisição serve.
            if current_user.is_authenticated or session.get("talent_id"):
                return resp

        ativo = app.config.get("SESSION_COOKIE_DOMAIN")
        for dominio in obsoletos:
            if ativo and dominio.lstrip(".") == str(ativo).lstrip("."):
                continue  # é o cookie legítimo desta instalação, não um órfão
            resp.delete_cookie(
                nome,
                domain=dominio,
                path=app.config.get("SESSION_COOKIE_PATH") or "/",
                secure=bool(app.config.get("SESSION_COOKIE_SECURE")),
                httponly=True,
                samesite=app.config.get("SESSION_COOKIE_SAMESITE"),
            )
        app.logger.warning(
            f"[sessao] {len(request.cookies.getlist(nome))} cookies '{nome}' na mesma "
            f"requisição {request.path} — órfão recolhido de {', '.join(obsoletos)}"
        )
        return resp

    # ── Acesso restrito do Revendedor EducaManto (feature 078) ────────────────
    @app.before_request
    def _revendedor_guard():
        if not _is_revendedor_only(current_user):
            return None
        path = request.path

        # A API responde JSON, nunca redirect: um 302 para uma página HTML chega no `apiFetch`
        # como 200 + HTML e explode no `JSON.parse`, virando "não funciona" sem erro nenhum na
        # tela. Fora do que o perfil pode ver, o certo é um 403 que o front sabe ler.
        if path.startswith("/api/"):
            if any(path == p or path.startswith(p + "/") for p in _REVENDEDOR_ALLOWED_API):
                return None
            from app.api_utils import json_error
            return json_error("Sem permissão", 403)

        if path == "/":
            return redirect("/agenda")
        if any(path == p or path.startswith(p) for p in _REVENDEDOR_ALLOWED):
            return None
        return redirect("/agenda")

    @app.context_processor
    def inject_revendedor_flag():
        return {"is_revendedor_only": _is_revendedor_only(current_user)}

    @app.context_processor
    def inject_settings():
        from app.models import SiteSetting
        return {"settings": SiteSetting.query.get(1)}

    @app.context_processor
    def inject_educamanto_responsavel_flag():
        # Feature 109: o responsável EducaManto vê os links de Pipeline/Comissões no menu.
        def _flag() -> bool:
            if not current_user.is_authenticated:
                return False
            from app.models import SiteSetting
            s = SiteSetting.query.get(1)
            return bool(s and s.educamanto_seller_id == current_user.id)
        return {"is_educamanto_responsavel": _flag()}

    @app.context_processor
    def inject_roles():
        def is_real_superadmin() -> bool:
            return current_user.is_authenticated and any(
                r.name == RoleName.SUPERADMIN for r in current_user.roles
            )

        def eff_has_role(*names) -> bool:
            if not current_user.is_authenticated:
                return False
            impersonate = session.get("impersonate_role")
            if impersonate and is_real_superadmin():
                return any(n.upper() == impersonate.upper() for n in names)
            return any(
                r.name.upper() in [n.upper() for n in names]
                for r in current_user.roles
            )

        view_as_role = (
            session.get("impersonate_role")
            if current_user.is_authenticated and is_real_superadmin()
            else None
        )

        return dict(
            eff_has_role=eff_has_role,
            is_real_superadmin=is_real_superadmin,
            view_as_role=view_as_role,
        )

    # O roteamento por host do Portal do Artista saiu na fase 2 da remoção do Jinja. Ele mandava
    # `portal.mantoproducoes.com.br/<algo>` para `/portal/`, e não fazia mais efeito nenhum por dois
    # motivos somados: o proxy usa `changeOrigin`, então o Host que chega aqui é sempre o do serviço
    # backend e nunca o do portal; e `/portal/` deixou de existir no Flask junto com as telas Jinja.
    # Quem cuida desse host hoje é `PORTAL_HOSTS` em `frontend/server.js`, na porta pública.

    # ✅ Importa blueprints AQUI (depois do db existir)
    # Saíram na fase 3 da remoção do Jinja (docs/specs/PLANO_REMOCAO_JINJA.md): rh, admin, talents,
    # orcamento, gastos, revisao, clientes e formularios. As telas equivalentes vivem no React e
    # a lógica de negócio já estava (ou foi movida para) os módulos `*_ops.py`.
    from .auth.routes import auth_bp
    from .calendar.routes import calendar_bp
    from .financeiro.routes import financeiro_bp
    from .figurino.routes import figurino_bp
    from .talent_portal.routes import portal_bp
    from .educamanto.routes import educamanto_bp
    from .feedback.routes import feedback_bp
    from .catalogo.routes import catalogo_bp
    from .api import api_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(calendar_bp)
    app.register_blueprint(financeiro_bp)
    app.register_blueprint(figurino_bp)
    app.register_blueprint(portal_bp)
    app.register_blueprint(educamanto_bp)
    app.register_blueprint(feedback_bp)
    app.register_blueprint(catalogo_bp)
    app.register_blueprint(api_bp)

    def _wa_link(code: int) -> str:
        from zoneinfo import ZoneInfo
        import urllib.parse
        now = datetime.now(tz=ZoneInfo("America/Sao_Paulo")).strftime("%d/%m/%Y %H:%M")
        url = request.url
        msg = (
            f"🚨 *Erro na Manto Platform*\n"
            f"• Código: {code}\n"
            f"• Página: {url}\n"
            f"• Horário: {now} (SP)"
        )
        number = os.getenv("SUPPORT_WHATSAPP", "")
        return f"https://wa.me/{number}?text={urllib.parse.quote(msg)}" if number else ""

    # Erros dentro de /api respondem com o envelope JSON padrão: o cliente React só sabe exibir
    # mensagem vinda do envelope — HTML aqui vira um "Ocorreu um erro inesperado" sem pista.
    def _api_json_error(message: str, status: int):
        from app.api_utils import json_error

        return json_error(message, status)

    @app.errorhandler(404)
    def not_found(e):
        if request.path.startswith("/api/"):
            return _api_json_error("Recurso não encontrado.", 404)
        return render_template("404.html", wa_link=_wa_link(404)), 404

    @app.errorhandler(500)
    def internal_error(e):
        app.logger.error(f"500 error: {e}")
        if request.path.startswith("/api/"):
            return _api_json_error("Erro interno do servidor. Tente novamente.", 500)
        return render_template("500.html", wa_link=_wa_link(500)), 500

    @app.errorhandler(403)
    def forbidden(e):
        if request.path.startswith("/api/"):
            return _api_json_error("Sem permissão.", 403)
        return render_template("403.html", wa_link=_wa_link(403)), 403

    @app.errorhandler(413)
    def payload_too_large(e):
        limit_mb = int(app.config.get("MAX_CONTENT_LENGTH", 0) / (1024 * 1024)) or 512
        message = (
            f"O envio passa de {limit_mb} MB. Envie arquivos menores ou menos arquivos por vez."
        )
        if request.path.startswith("/api/"):
            return _api_json_error(message, 413)
        return message, 413

    @app.errorhandler(429)
    def too_many_requests(e):
        """Excesso de requisições — o envelope que faltava (feature 297).

        Sem este handler, o `flask-limiter` responde com o HTML padrão dele. O `parseErrorBody`
        do `@manto/api-client` tenta ler JSON, falha, e a pessoa vê "Ocorreu um erro inesperado"
        — que não diz o que fazer. As treze rotas públicas com limite de taxa (cadastro,
        formulários, avaliação, login do portal, recado da tag) sofriam disso em silêncio.
        """
        message = "Muitas tentativas em pouco tempo. Aguarde um instante e tente de novo."
        if request.path.startswith("/api/"):
            return _api_json_error(message, 429)
        return message, 429

    @app.route("/robots.txt")
    def robots_txt():
        """Nega rastreamento de tudo — sistema interno, não deve ser indexado (feature 127)."""
        return Response("User-agent: *\nDisallow: /\n", mimetype="text/plain")

    @app.route("/")
    def home():
        """Raiz do Flask: 301 para a plataforma React.

        O dashboard Jinja que vivia aqui foi aposentado — a interface primária é o bundle
        `apps/internal` servido por `frontend/server.js` em ``PLATFORM_BASE_URL``, que já faz
        proxy reverso de `/api`, `/uploads`, `/catalogo/midia`, `/portal/photo` e
        `/figurinos/<id>/print` de volta para este Flask. Esta rota existe só para capturar
        acesso residual direto ao serviço do backend (link antigo, favorito, domínio anterior)
        e devolvê-lo à URL única, de forma permanente para o browser memorizar.

        Não há laço de redirecionamento: em ``PLATFORM_BASE_URL`` quem responde `/` é o serviço
        Node, que nunca repassa a raiz para cá. Em desenvolvimento este 301 também joga para
        produção — use `http://localhost:5173` (Vite) como ponto de entrada local, não `/`.
        """
        return redirect(PLATFORM_BASE_URL, code=301)

    # ── Threads de fundo ───────────────────────────────────────────
    # `MANTO_SEM_THREADS=1` desliga TODAS elas. Existe para o Shell do Render: um `flask
    # <comando>` de manutenção chama `create_app()` e, sem esta trava, sobe junto uma importação
    # de talentos que ESCREVE no banco a partir da planilha, uma sincronização de agenda e um
    # backup que envia para o Google Drive — três efeitos colaterais que ninguém pediu ao rodar
    # `flask midia-orfa`. Em desenvolvimento o `FLASK_ENV` já segura a maioria; em produção, não.
    if os.getenv("MANTO_SEM_THREADS") == "1":
        app.logger.info("MANTO_SEM_THREADS=1 — threads de fundo desligadas neste processo")
    else:
        # ── Auto-import de talentos da planilha ────────────────────
        _start_talent_sync(app)

        # ── Sincronização automática da agenda (cron interno) ──────
        _start_calendar_sync(app)
        _start_review_cleanup(app)

        # ── Expiração das reservas da Loja de Interações Virtuais ──
        _start_virtual_sweep(app)

        # ── Caixa de avisos de pagamento (feature 340) ─────────────
        _start_caixa_de_avisos(app)

        # ── Devoluções de email viram fila de contato do casting ───
        _start_email_bounce_sweep(app)

        # ── PIX recebido (aviso do Inter) ligado à venda (feature 318) ──
        _start_pix_email_sweep(app)

        # ── Cobrança de confirmação de convite ─────────────────────
        _start_invite_reminders(app)

        # ── Conversão dos vídeos das tags NFC (feature 297) ────────
        _start_nfc_video_worker(app)

        # ── Conferência periódica com a ClickSign (feature 317) ────
        _start_clicksign_sync(app)

        # ── Reprocessamento de avisos e mídias do WhatsApp (feature 325) ──
        _start_whatsapp_sweep(app)

        # ── Lembretes do ponto no celular (feature 376) ────────────
        _start_ponto_lembretes(app)

        # ── Backup automático para o Google Drive (feature 264) ────
        from app.backup_drive import start_backup_thread
        start_backup_thread(app)

    # ── Comandos CLI de manutenção ─────────────────────────────────
    from app.cli import register_commands
    register_commands(app)

    # Import local: `app.storage` só depende do `current_app`, mas mantê-lo fora do topo do
    # pacote evita reintroduzir ciclo de import na inicialização.
    from app.catalogo.og_ops import LARGURAS_PERMITIDAS, SUBPASTAS_COM_VARIANTE, resolve_variante
    from app.storage import is_inline_safe

    @app.route("/uploads/<path:filename>")
    @login_required
    def uploaded_file(filename: str):
        """Serve um arquivo de `instance/uploads/` sem deixá-lo executar no origin da aplicação.

        `/uploads` é proxiado no MESMO domínio das SPAs (`frontend/server.js:BACKEND_PREFIXES`),
        então um arquivo de tipo perigoso (`.html`, `.svg`, `.xml`) devolvido inline rodaria
        JavaScript com a sessão de quem abre o link. Imagem, PDF, áudio e vídeo continuam inline
        (a interface os embute em `<img>`/`<video>`/visualizador de PDF); todo o resto vira
        download. O `nosniff` impede o browser de reinterpretar o tipo declarado.

        O acesso é despachado por subpasta (`_can_read_upload`): login continua sendo o piso,
        mas contrato, comprovante, nota fiscal e documento de talento exigem o papel da tela que
        os exibe. 404 em vez de 403 de propósito — não confirma a existência do arquivo a quem
        não pode vê-lo, já que o nome é o único segredo que resta.
        """
        if not _can_read_upload(current_user, filename):
            abort(404)
        inline = is_inline_safe(filename)
        resp = send_from_directory(
            app.config["UPLOAD_FOLDER"], filename, as_attachment=not inline
        )
        resp.headers["X-Content-Type-Options"] = "nosniff"
        if not inline:
            resp.headers["Content-Type"] = "application/octet-stream"
        if _subpasta_do_upload(filename) in SUBPASTAS_COM_VARIANTE:
            # Só as subpastas de foto operacional (talento na 270, figurino na 292): o nome é um
            # UUID gerado por `save_file`, então trocar a imagem troca a URL e o `immutable` é
            # seguro. Contrato, comprovante e documento continuam fora — lá o arquivo pode ser
            # substituído no mesmo caminho. Ver `_CACHE_FOTOS_TALENTO`.
            resp.headers["Cache-Control"] = f"private, max-age={_CACHE_FOTOS_TALENTO}, immutable"
        return resp

    @app.route("/uploads/t/<int:largura>/<path:filename>")
    @login_required
    def uploaded_variant(largura: int, filename: str):
        """Variante de ``largura`` px de uma foto de talento (270) ou de figurino (292).

        Só as subpastas de `SUBPASTAS_COM_VARIANTE`: `/uploads` serve documento e contrato, e
        miniatura de RG é PII espalhada sem necessidade (`talent_docs` fica de fora de propósito).
        Mesmo despacho por subpasta do `uploaded_file`; fora da allowlist de larguras ou da
        subpasta é 404 e nada é gravado.
        """
        relative_path = filename.replace("\\", "/").lstrip("/")
        subpasta, _, nome = relative_path.partition("/")
        if (
            largura not in LARGURAS_PERMITIDAS
            or subpasta not in SUBPASTAS_COM_VARIANTE
            or not nome
            or "/" in nome
            or not _can_read_upload(current_user, relative_path)
        ):
            abort(404)
        thumb = resolve_variante(
            f"/uploads/{subpasta}/{nome}", largura, app.config["UPLOAD_FOLDER"]
        )
        if not thumb:
            abort(404)
        resp = send_file(thumb.path, mimetype="image/jpeg", max_age=_CACHE_FOTOS_TALENTO)
        resp.headers["Cache-Control"] = f"private, max-age={_CACHE_FOTOS_TALENTO}, immutable"
        resp.headers["X-Content-Type-Options"] = "nosniff"
        return resp

    # A impersonação de role vive em `POST/DELETE /api/auth/impersonate` (app/api/auth.py:104,119),
    # que grava na mesma chave de sessão e valida contra a mesma `IMPERSONABLE_ROLES`. As rotas
    # `/impersonate/*` que existiam aqui só recebiam POST do layout Jinja e saíram com ele.

    @app.route("/health")
    def health():
        """Healthcheck do Railway — e sensor de saturação (incidente 26/08/2026).

        Devolvia só "ok", o que não distingue "saudável" de "todas as threads presas servindo
        vídeo". Agora carrega os dois números que teriam nomeado aquele incidente na hora:
        threads vivas no processo e conexões do pool em uso.

        **Nunca falha, por construção.** Esta rota é o que o Railway usa para decidir se o deploy
        subiu; qualquer exceção aqui derrubaria o serviço inteiro (e o serviço tem volume, então
        não há versão anterior servindo como rede). Por isso o corpo todo é best-effort e o
        retorno é sempre 200.
        """
        try:
            import threading

            info = {"status": "ok", "threads": threading.active_count()}
            try:
                pool = db.engine.pool
                info["db_pool_em_uso"] = pool.checkedout()
                info["db_pool_disponivel"] = pool.checkedin()
            except Exception as exc:  # noqa: BLE001 — diagnóstico nunca derruba o healthcheck
                info["db_pool_erro"] = str(exc)
            return info, 200
        except Exception:  # noqa: BLE001 — última linha de defesa: healthcheck sempre responde
            return "ok", 200

    return app
