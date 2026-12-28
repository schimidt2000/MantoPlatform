from datetime import UTC, datetime, timedelta, date
from decimal import Decimal
import calendar as cal
import json
import os
import re
import unicodedata
import urllib.parse
import urllib.request
import uuid
from typing import TYPE_CHECKING
from zoneinfo import ZoneInfo

from flask import Blueprint, redirect, request, session, url_for, render_template, current_app, abort, flash
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from app.calendar import comercial_ops, group_ops

from .service import (
    get_authorization_url,
    build_flow,
    save_token,
    fetch_events_for_month,
    parse_event_datetime,
    insert_event,
    update_event,
    delete_event,
)
from .. import db
from app.constants import (
    EVENT_PAYMENT_ORIGEM_PIX,
    RoleName, event_requires_client, ACRESCIMO_TIPO_BV, CLIENT_RELATION_TIPOS, GCAL_KIND_KEY,
    EVENT_TYPE_SHOW, SEPARADOR_PERFIL,
)
from app.orcamento.settings import acrescimo_tipos_list
from app.money import format_brl, parse_brl, parse_brl_int
from app.models import CalendarEvent, EventRole, EventLog, Talent, EventContract, EventPayment, EventInvoice, SiteSetting, User, Role, FigurinoSheet, EnsaioMaterial, EventObservation, OrcamentoHistory, EventRating, AuditLog, SpecialExpense, ClientFeedback, EventReimbursement
from app.storage import (
    ALLOWED_DOCUMENT_EXTENSIONS,
    ALLOWED_IMAGE_EXTENSIONS,
    ALLOWED_INVOICE_EXTENSIONS,
    ALLOWED_MATERIAL_EXTENSIONS,
    ImagemNaoConvertida,
    is_allowed_extension,
    save_file,
)
# Notificadores de logística movidos para event_ops (feature 149); reimportados com alias para os
# call sites existentes (sync inclusive) seguirem inalterados. Dependência unidirecional routes→event_ops.
from app.calendar.event_ops import (
    notify_accepted_roles as _notify_accepted_roles,
    notify_ensaio_team as _notify_ensaio_team,
)

if TYPE_CHECKING:
    # Só para a anotação: `sumico_ops` importa helpers deste módulo (import tardio nos dois lados).
    from app.calendar.sumico_ops import ResultadoLimpeza

calendar_bp = Blueprint("calendar", __name__)

CALENDAR_ID = "eventos@mantoproducoes.com.br"
TZ = ZoneInfo("America/Sao_Paulo")
_CAN_ENSAIO      = {RoleName.ENSAIO, RoleName.CASTING, RoleName.SUPERADMIN}
_CAN_CREATE      = {RoleName.COMERCIAL, RoleName.SUPERADMIN}
_CAN_EDIT_EVENT  = {RoleName.CASTING, RoleName.FIGURINO, RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN}
# Excluir/cancelar evento é só do Superadmin (feature 224): a ação mexe em dinheiro já recebido,
# comissão paga e devolução ao cliente. O Comercial perdeu a permissão e passou a SOLICITAR.
_CAN_DELETE         = {RoleName.SUPERADMIN}
_CAN_REQUEST_DELETE = {RoleName.SUPERADMIN, RoleName.COMERCIAL}

# Técnico de Som padrão para eventos SHOW (Nivaldo de Andrade — recebe o PIX)
SOUND_TECH_TALENT_ID: int = 42

# Vaga do PIX do som. Nasce automaticamente com o tipo SHOW e sai junto quando o evento deixa
# de ser SHOW (feature 239) — por isso o nome virou constante, e não literal solto.
SOUND_TECH_CHARACTER: str = "Técnico de Som"

# Vaga "presença" definida pela equipe de ensaio (quem vai ao evento). É tarefa do ensaio,
# não do casting.
PRESENCE_CHARACTER: str = "Técnico de Som (Presença)"

# Nomes de equipe (não-personagens) que nunca podem aparecer no título do evento
# (feature 239, decisão 6). Constante única usada tanto pelo sync do Google (ignora
# segmentos do título que batam aqui) quanto pela reconciliação de EventRole a partir
# do título — evita que uma edição direta no Google materialize equipe como personagem.
RESERVED_TITLE_NAMES: tuple[str, ...] = (
    "Coordenador",
    SOUND_TECH_CHARACTER,
    PRESENCE_CHARACTER,
    "Maquiador",
)


def _normalize_title_name(name: str) -> str:
    """Normaliza um nome de personagem/equipe para comparação robusta.

    Remove acentos e caixa para que a denylist ``RESERVED_TITLE_NAMES`` capture
    variações como "tecnico de som" ou "MAQUIADOR" (feature 239, decisão 6).

    Args:
        name: Texto a normalizar (nome de personagem ou segmento do título).

    Returns:
        O nome em minúsculas, sem acentos e sem espaços nas pontas.
    """
    decomposed = unicodedata.normalize("NFD", name)
    without_accents = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return without_accents.strip().lower()


_RESERVED_TITLE_NAMES_NORMALIZED = frozenset(
    _normalize_title_name(name) for name in RESERVED_TITLE_NAMES
)


def _is_reserved_title_name(name: str) -> bool:
    """Verifica se ``name`` bate com a denylist de nomes de equipe reservados.

    Usado pelo sync do Google e pela reconciliação de roles a partir do título
    (feature 239, decisão 6) para evitar que Coordenador/Técnico de Som/Maquiador
    voltem a aparecer no título ou virem EventRole de personagem.

    Args:
        name: Segmento do título (ou nome de personagem) a checar.

    Returns:
        ``True`` se ``name`` bate com algum nome da denylist, ignorando acentos/caixa.
    """
    return _normalize_title_name(name) in _RESERVED_TITLE_NAMES_NORMALIZED


def _build_start_end(d: date, start_str: str, end_str: str) -> tuple[datetime, datetime]:
    """Combina data + horários de início/fim em datetimes.

    Se o horário de fim for **menor** que o de início, o evento cruza a meia-noite: o fim é
    interpretado como sendo no **dia seguinte** (feature 071). Fim igual ao início mantém a mesma
    data (duração zero — o chamador valida e rejeita).

    Args:
        d: Data de início do evento.
        start_str: Horário de início no formato ``HH:MM``.
        end_str: Horário de fim no formato ``HH:MM``.

    Returns:
        Tupla ``(start, end)`` de ``datetime``.

    Raises:
        ValueError: Se algum horário não estiver em ``HH:MM``.
    """
    st = datetime.combine(d, datetime.strptime(start_str, "%H:%M").time())
    et = datetime.combine(d, datetime.strptime(end_str, "%H:%M").time())
    if et < st:
        et += timedelta(days=1)
    return st, et


def _mark_month_synced(ym: str) -> None:
    settings = SiteSetting.query.get(1)
    if not settings:
        return
    cache = json.loads(settings.calendar_sync_cache) if settings.calendar_sync_cache else {}
    cache[ym] = datetime.utcnow().isoformat()
    if len(cache) > 24:
        for k in sorted(cache.keys())[:-24]:
            del cache[k]
    settings.calendar_sync_cache = json.dumps(cache)
    db.session.commit()


def _month_sync_age_minutes(ym: str) -> int | None:
    """Minutos desde a última sincronização do mês, ou None se nunca sincronizado.

    Lê a mesma fonte de `_mark_month_synced` (SiteSetting.calendar_sync_cache).
    """
    settings = SiteSetting.query.get(1)
    if not settings or not settings.calendar_sync_cache:
        return None
    cache = json.loads(settings.calendar_sync_cache)
    ts_str = cache.get(ym)
    if not ts_str:
        return None
    age_seconds = (datetime.utcnow() - datetime.fromisoformat(ts_str)).total_seconds()
    return int(age_seconds // 60)


def _query_month_events(year: int, month: int) -> list["CalendarEvent"]:
    """Eventos que aparecem no mês (fonte única da agenda — reusada pela view e pela API 145).

    Inclui eventos que começam no mês e os que atravessam o mês (fim >= início do mês). Ordena
    por início. Não chama o Google — lê só do banco.

    Evento cancelado (feature 224) fica de fora: ele não acontece mais, e deixá-lo na agenda
    faria a equipe continuar se organizando para um evento que não existe. Desde a 312, o Dia e
    a busca também o escondem; ele segue acessível pela página de Cancelamentos, pelo card do
    período e pelo link direto.
    """
    month_start_dt = datetime(year, month, 1)
    if month == 12:
        month_end_dt = datetime(year + 1, 1, 1)
    else:
        month_end_dt = datetime(year, month + 1, 1)
    return (
        CalendarEvent.query
        .filter(
            CalendarEvent.cancelled_at.is_(None),
            CalendarEvent.start_at < month_end_dt,
            db.or_(
                CalendarEvent.end_at >= month_start_dt,
                db.and_(CalendarEvent.end_at.is_(None), CalendarEvent.start_at >= month_start_dt),
            ),
        )
        .order_by(CalendarEvent.start_at)
        .all()
    )


def _build_events_from_db(
    year: int, month: int, month_start: date, month_end: date
) -> tuple[dict, dict, list]:
    """Constrói event_map, events_by_day e list_items a partir do banco (sem chamar Google)."""
    db_events = _query_month_events(year, month)

    event_map = {ev.google_event_id: ev.id for ev in db_events}
    events_by_day: dict[int, list] = {}

    for ev in db_events:
        if not ev.start_at:
            continue
        ev_start = ev.start_at.date()
        ev_end = ev.end_at.date() if ev.end_at else ev_start
        is_ensaio = ev.event_type == "ENSAIO" or "ensaio" in ev.title.lower()
        cur = max(ev_start, month_start)
        stop = min(ev_end, month_end)
        while cur <= stop:
            is_start_day = (cur == ev_start)
            if is_start_day:
                when = ev.start_at.strftime("%H:%M") if (ev.start_at.hour or ev.start_at.minute) else ""
                if ev.end_at and (ev.end_at.hour or ev.end_at.minute) and ev_end > ev_start:
                    when += f"–{ev.end_at.strftime('%d/%m %H:%M')}"
                elif ev.end_at and ev.end_at.strftime("%H:%M") != "00:00":
                    when += f"–{ev.end_at.strftime('%H:%M')}"
            else:
                when = "↪"
            events_by_day.setdefault(cur.day, []).append({
                "title": ev.title,
                "when": when,
                "event_id": ev.id,
                "is_ensaio": is_ensaio,
            })
            cur += timedelta(days=1)

    list_items = [
        {
            "id": ev.google_event_id,
            "summary": ev.title,
            "start": {"dateTime": ev.start_at.strftime("%Y-%m-%dT%H:%M:%S")} if ev.start_at else {},
            "location": ev.location or "",
        }
        for ev in db_events
    ]
    return event_map, events_by_day, list_items


def _clear_event_side_tables(event_id: int) -> None:
    """Remove os registros de um evento (ou ensaio) sem cascade automático (feature 122).

    ``EventLog``, ``EventContract``, ``EventPayment``, ``EventRating``, ``ClientFeedback``
    e ``EventReimbursement`` não têm ``cascade="all, delete-orphan"`` no relacionamento de
    ``CalendarEvent`` — sem esta limpeza, ``db.session.delete(event)`` falha com violação
    de chave estrangeira sempre que existir algum desses registros (ex.: histórico de
    ações do evento).

    ``SpecialExpense`` é o único que **não** é apagado, só desvinculado: o gasto extra é
    dinheiro que saiu de verdade da empresa e precisa continuar na DRE do mês, mesmo que o
    evento a que estava preso deixe de existir. Antes ele não era tratado de forma nenhuma, e
    excluir um evento com gasto vinculado estourava violação de chave estrangeira (feature 224).
    """
    from app.models import EventSubRating, FormResponse

    EventLog.query.filter_by(event_id=event_id).delete()
    EventContract.query.filter_by(event_id=event_id).delete()
    EventPayment.query.filter_by(event_id=event_id).delete()
    # As sub-avaliações penduram em `EventRating`, não no evento — apagar só o rating estourava
    # `event_sub_ratings_rating_id_fkey` em qualquer evento que tivesse avaliação detalhada
    # (feature 224).
    EventSubRating.query.filter(
        EventSubRating.rating_id.in_(
            db.session.query(EventRating.id).filter(EventRating.event_id == event_id)
        )
    ).delete(synchronize_session=False)
    EventRating.query.filter_by(event_id=event_id).delete()
    ClientFeedback.query.filter_by(event_id=event_id).delete()
    EventReimbursement.query.filter_by(event_id=event_id).delete()
    # Feature 392: o aviso ao grupo é registro do evento e morre com ele (o `ON DELETE CASCADE` do
    # banco é só rede: a sessão do SQLAlchemy não sabe dele).
    from app.models import EventGroupNotice

    EventGroupNotice.query.filter_by(event_id=event_id).delete()
    SpecialExpense.query.filter_by(event_id=event_id).update({"event_id": None})
    # Feature 383: a diferença de cachê ainda não paga morre com o evento; a No banco/Paga é caixa que
    # saiu e fica (o `SET NULL` do banco solta o vínculo).
    from app.financeiro.diferenca_cache_ops import apagar_abertas_do_evento

    apagar_abertas_do_evento(event_id)
    # A resposta de formulário é DESVINCULADA, nunca apagada: o pré-contrato é o registro da
    # festa da cliente e é a fonte do histórico anterior a 2026 (`list_client_form_history`) —
    # apagar junto destruiria dado que não existe em outro lugar. Limpar `event_link_source` é
    # o ponto: sem isso a resposta volta para a fila "sem evento" dizendo `auto_date` sobre um
    # evento que não existe mais.
    #
    # `event_link_locked` NÃO é tocado de propósito: quem estava travado por decisão humana
    # continua travado, e quem veio de vínculo automático volta destravado para a fila — que é
    # o certo quando o evento é recriado no mesmo dia (o caso do sync que apaga e o Google
    # devolve com id novo).
    FormResponse.query.filter_by(event_id=event_id).update(
        {"event_id": None, "event_link_source": None, "event_link_ambiguous": False}
    )
    # Feature 317: o contrato da ClickSign ligado à venda excluída volta para "a conferir" (o
    # documento existe na ClickSign e pode ser da venda recriada). `vinculo_origem` limpo: a
    # sincronização pode religar sozinha quando o evento voltar (analyze R6). Cobranças e
    # desvínculos vão pelo CASCADE.
    from app.constants import CONFERIR_VENDA_EXCLUIDA, VINCULO_A_CONFERIR, VINCULO_LIGADO
    from app.models import ClicksignDocumento

    ClicksignDocumento.query.filter(
        ClicksignDocumento.event_id == event_id, ClicksignDocumento.vinculo == VINCULO_LIGADO
    ).update(
        {
            "event_id": None,
            "vinculo": VINCULO_A_CONFERIR,
            "vinculo_origem": None,
            "vinculo_motivo": CONFERIR_VENDA_EXCLUIDA,
            "contrato_anexo_id": None,
        },
        synchronize_session=False,
    )


def _delete_event(event: CalendarEvent, also_from_google: bool = False) -> str | None:
    """Deleta um evento do banco removendo manualmente as tabelas sem cascade.

    Cascades automáticos: EventRole, EventObservation, ensaios, EnsaioMaterial.
    Sem cascade (deletados manualmente via ``_clear_event_side_tables``): EventLog,
    EventContract, EventPayment, EventRating, ClientFeedback, EventReimbursement.

    Com ``also_from_google``, remove **também do Google Agenda** — excluir só do sistema
    deixaria o evento vivo no calendário da equipe, e o próximo sync o recriaria do zero.

    Os ensaios-filhos saem por cascade do ORM, que não passa por ``_clear_event_side_tables``:
    o histórico do ensaio (``EventLog``, FK sem cascade) estourava a exclusão do pai — no sync,
    a cada ciclo (feature 303). Por isso as tabelas de cada ensaio são limpas antes. O ensaio
    não é removido do Google (dívida registrada no ``docs/05``).

    Os avisos do sino do evento são apagados junto, para não ficarem com link para um evento
    que não existe mais (feature 303) — vale para toda exclusão, do sync e do Excluir da 224.

    Returns:
        Aviso quando o banco foi limpo mas o Google recusou a remoção (o local nunca é
        revertido por falha do Google), ou ``None``. Antes esse aviso saía por ``flash``, o que
        amarrava a função a um request context e sumia inteiro na resposta da API.
    """
    for ensaio in event.ensaios:
        _clear_event_side_tables(ensaio.id)
    _clear_event_side_tables(event.id)

    # Comissões da exclusão (pendente → cancelada; paga ou no banco → estorno órfão negativo,
    # no primeiro repasse aberto). Mora em `cancel_ops`, mas só a exclusão a usa: desde a feature
    # 306 o cancelamento reconcilia a comissão pelo retido.
    from app.calendar.cancel_ops import aplicar_estorno_comissao

    aplicar_estorno_comissao(event)

    aviso: str | None = None
    if also_from_google and event.google_event_id:
        try:
            delete_event(CALENDAR_ID, event.google_event_id)
        except Exception as exc:  # noqa: BLE001 — qualquer falha do Google não pode travar a exclusão local
            current_app.logger.exception(
                "Falha ao remover evento %s do Google Agenda", event.id)
            aviso = f"Excluído do sistema, mas erro ao remover do Google Agenda: {exc}"
    from app.notificacoes import notificacoes_ops

    notificacoes_ops.apagar_por_entidade("calendar_event", event.id)
    db.session.delete(event)
    return aviso


def _cleanup_stale_events(items: list[dict], year: int, month: int) -> "ResultadoLimpeza":
    """Confere no Google cada evento do mês que não veio na lista, e decide um por um.

    Só é chamado depois que ``fetch_events_for_month()`` respondeu para o mês. Cada evento com
    ``google_event_id`` (não cancelado) que faltou na lista é consultado no próprio Google: o
    vazio que sumiu de verdade é removido; o que tem venda, comprovante, contrato, escala ou grupo
    fica e é marcado "Sumiu do Google Agenda" (feature 303); o que ainda está lá não é sumiço; na
    dúvida (Google sem resposta), o evento fica como está. Venda virtual nunca é apagada.

    A regra mora em ``sumico_ops.limpar_mes``; este nome e esta entrada ficam porque o ciclo
    automático, o "Limpar eventos fantasma" e a agenda Jinja chamam por eles.
    """
    from app.calendar import sumico_ops

    return sumico_ops.limpar_mes(items, year, month)


def _log_sync(
    action: str,
    event: CalendarEvent | None = None,
    details: str | None = None,
    actor: str | None = None,
    actor_role: str | None = None,
) -> None:
    """Registra ação da agenda no AuditLog. Não faz commit — inclua no commit do caller."""
    detail_parts = []
    if event and event.google_event_id:
        detail_parts.append(f"gcal:{event.google_event_id}")
    if details:
        detail_parts.append(details)
    db.session.add(AuditLog(
        actor_name=actor or "Sistema",
        actor_role=actor_role,
        entity_type="agenda",
        entity_id=event.id if event else None,
        entity_name=event.title if event else None,
        action=action,
        detail=" | ".join(detail_parts) if detail_parts else None,
    ))


def _oauth_redirect_uri() -> str:
    """Retorna o redirect_uri do OAuth — usa env var em produção para garantir HTTPS correto."""
    override = os.getenv("GOOGLE_OAUTH_REDIRECT_URI", "")
    if override:
        return override
    return url_for("calendar.google_callback", _external=True)


@calendar_bp.route("/google/connect")
@login_required
def google_connect():
    redirect_uri = _oauth_redirect_uri()
    auth_url, state = get_authorization_url(redirect_uri)
    session["google_oauth_state"] = state
    return redirect(auth_url)


@calendar_bp.route("/google/callback")
@login_required
def google_callback():
    redirect_uri = _oauth_redirect_uri()

    flow = build_flow(redirect_uri)
    flow.fetch_token(authorization_response=request.url)

    creds = flow.credentials
    save_token(creds)

    return redirect(url_for("calendar.agenda"))


@calendar_bp.route("/agenda")
@login_required
def agenda():
    ym = request.args.get("ym", "").strip()
    view = request.args.get("view", "calendar").strip()
    force_sync = request.args.get("force_sync") == "1"
    now = datetime.now()

    if ym:
        year, month = ym.split("-")
        year = int(year)
        month = int(month)
    else:
        year = now.year
        month = now.month
        ym = f"{year:04d}-{month:02d}"

    first_weekday, days_in_month = cal.monthrange(year, month)
    month_start = date(year, month, 1)
    month_end   = date(year, month, days_in_month)

    if force_sync:
        # Sincronização ao vivo SÓ quando o usuário pede explicitamente ("Atualizar agora").
        try:
            items = fetch_events_for_month(CALENDAR_ID, year, month)
            sync_events(items)
            _cleanup_stale_events(items, year, month)
            _mark_month_synced(ym)
            flash("Agenda atualizada.", "success")
        except RuntimeError:
            flash("Google Calendar não conectado. Use o botão 'Google' acima para conectar.", "warning")
        # Redireciona para a URL sem force_sync: evita re-sincronizar em F5 e
        # renderiza pelo caminho rápido (banco) já fresco.
        return redirect(url_for("calendar.agenda", ym=ym, view=view))

    # Caminho padrão: SEMPRE serve do banco — abertura instantânea, sem chamada de rede.
    # O frescor é mantido pelo cron externo (sync_worker.py) + botão "Atualizar agora".
    event_map, events_by_day, items = _build_events_from_db(year, month, month_start, month_end)

    first_weekday = (first_weekday + 1) % 7
    weeks = []
    week = []
    for _ in range(first_weekday):
        week.append(None)
    for d in range(1, days_in_month + 1):
        week.append(d)
        if len(week) == 7:
            weeks.append(week)
            week = []
    if week:
        while len(week) < 7:
            week.append(None)
        weeks.append(week)

    if month == 1:
        prev_ym = f"{year-1:04d}-12"
    else:
        prev_ym = f"{year:04d}-{month-1:02d}"

    if month == 12:
        next_ym = f"{year+1:04d}-01"
    else:
        next_ym = f"{year:04d}-{month+1:02d}"

    # Na view de lista, no mês atual, mostra apenas eventos de hoje em diante
    is_current_month = (year == now.year and month == now.month)
    if view == "list" and is_current_month:
        today_str = now.date().isoformat()  # "YYYY-MM-DD"
        def _event_date(item) -> str:
            start = item.get("start", {})
            return (start.get("dateTime") or start.get("date") or "")[:10]
        list_events = [i for i in items if _event_date(i) >= today_str]
    else:
        list_events = items

    sync_age_min = _month_sync_age_minutes(ym)

    return render_template(
        "calendar_list.html",
        ym=ym,
        prev_ym=prev_ym,
        next_ym=next_ym,
        events=list_events,
        event_map=event_map,
        view=view,
        month_weeks=weeks,
        events_by_day=events_by_day,
        today=now.date(),
        sync_age_min=sync_age_min,
    )


@calendar_bp.route("/agenda/day/<date_str>")
@login_required
def agenda_day(date_str: str):
    try:
        day_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return redirect(url_for("calendar.agenda"))

    day_start = datetime(day_date.year, day_date.month, day_date.day)
    day_end   = day_start + timedelta(days=1)

    # Gêmeo do Dia da API (feature 312): o cancelado não aparece.
    events = (
        CalendarEvent.query
        .filter(
            CalendarEvent.start_at >= day_start,
            CalendarEvent.start_at < day_end,
            CalendarEvent.cancelled_at.is_(None),
        )
        .order_by(CalendarEvent.start_at)
        .all()
    )

    prev_day = (day_date - timedelta(days=1)).isoformat()
    next_day = (day_date + timedelta(days=1)).isoformat()
    ym       = day_date.strftime("%Y-%m")

    return render_template(
        "calendar_day.html",
        day=day_date,
        events=events,
        ym=ym,
        prev_day=prev_day,
        next_day=next_day,
    )


# ─── Event Detail — action handlers ──────────────────────────────────────────

def _handle_assign_casting(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    # Adaptador fino: a regra vive em casting_ops.assign_role (fonte única, feature 146),
    # reusada pelo endpoint JSON POST /api/roles/<id>/assign. Aqui só lemos o form e damos flash.
    role_id_raw = request.form.get("role_id", "")
    if not role_id_raw.isdigit():
        return
    role = EventRole.query.filter_by(id=int(role_id_raw), event_id=event.id).first()
    if not role:
        return
    from app.calendar.casting_ops import assign_role
    message = assign_role(
        event,
        role,
        talent_id=request.form.get("talent_id"),
        cache_value=request.form.get("cache_value"),
        travel_cache=request.form.get("travel_cache"),
        actor_name=current_user.name,
        is_superadmin=any(r.name == RoleName.SUPERADMIN for r in current_user.roles),
        tz=tz_sp,
        # Feature 339: o teto autorizado guarda quem autorizou, também por esta porta legada.
        autor_id=current_user.id,
    )
    if message:
        flash(message, "success")


def _handle_add_role(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    # Adaptador fino — a regra vive em casting_ops.add_role (feature 147).
    character_name = request.form.get("character_name", "").strip()
    if not character_name:
        return
    from app.calendar.casting_ops import add_role
    add_role(
        event,
        character_name=character_name,
        talent_id=request.form.get("talent_id"),
        cache_value=request.form.get("cache_value"),
        role_type=request.form.get("role_type", "character"),
        actor_name=current_user.name,
        tz=tz_sp,
    )


def _handle_delete_role(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    # Adaptador fino — regra em casting_ops.delete_role. Gate CASTING/SUPERADMIN.
    can_casting = any(r.name.upper() in (RoleName.CASTING, RoleName.SUPERADMIN) for r in current_user.roles)
    if not can_casting:
        return
    role_id_raw = request.form.get("role_id", "")
    # int() explícito: filter_by(id=string) quebra em manto_local (psycopg3). Ver memória.
    if not str(role_id_raw).isdigit():
        return
    role = EventRole.query.filter_by(id=int(role_id_raw), event_id=event.id).first()
    if not role:
        return
    from app.calendar.casting_ops import delete_role
    delete_role(
        event,
        role,
        is_superadmin=any(r.name.upper() == RoleName.SUPERADMIN for r in current_user.roles),
        actor_name=current_user.name,
        tz=tz_sp,
    )


def _handle_figurino_done(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    # Adaptador fino — regra em casting_ops.set_figurino_done (feature 148).
    role_id_raw = request.form.get("role_id", "")
    # int() explícito: filter_by(id=string) quebra em manto_local (psycopg3). Ver memória.
    if not str(role_id_raw).isdigit():
        return
    role = EventRole.query.filter_by(id=int(role_id_raw), event_id=event.id).first()
    if not role:
        return
    from app.calendar.casting_ops import set_figurino_done
    set_figurino_done(event, role, actor_name=current_user.name, tz=tz_sp)


def _handle_add_contract(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    file = request.files.get("contract_file")
    if not file or not file.filename:
        flash("Selecione o arquivo do contrato para enviar.", "error")
        return
    fpath = _save_bounded_upload(
        file, current_app.config["UPLOAD_CONTRACTS"], "contracts", max_mb=10
    )
    if not fpath:
        flash("Contrato não enviado: use PDF ou imagem de até 10 MB.", "error")
        return
    db.session.add(EventContract(
        event_id=event.id,
        file_path=fpath,
        amount=None,
    ))
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message="Adicionou contrato assinado",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Contrato enviado.", "success")


def _save_bounded_upload(
    file_storage,
    upload_dir: str,
    subpath: str,
    *,
    max_mb: int = 10,
    allowed: frozenset[str] = ALLOWED_DOCUMENT_EXTENSIONS,
) -> str | None:
    """Salva um arquivo enviado por form, respeitando limite de tamanho e allowlist de extensão.

    Fonte única para "checar tamanho + secure_filename + salvar", reaproveitada por nota
    fiscal, contrato, comprovante de pagamento e comprovante de reembolso (feature 153) — antes
    duplicada inline em cada handler.

    A allowlist é obrigatória: sem ela um `.html` sobe e é servido inline por `/uploads`, no
    mesmo origin das SPAs — XSS armazenado com a sessão de quem abrir o link.

    Args:
        file_storage: o ``FileStorage`` recebido do form (ou None).
        upload_dir: mantido por compatibilidade com os 6 chamadores; o destino real vem de
            ``subpath`` (``save_file`` resolve ``UPLOAD_FOLDER/<subpath>``, que é exatamente o
            que essas constantes apontam).
        subpath: segmento usado no caminho público (``/uploads/<subpath>/<nome>``).
        max_mb: limite de tamanho em megabytes.
        allowed: allowlist de extensões (padrão: documento — imagem ou PDF).

    Returns:
        O caminho público do arquivo ou None se não houve upload válido (sem arquivo, acima do
        limite ou extensão fora da allowlist).
    """
    if not file_storage or not file_storage.filename:
        return None
    if not is_allowed_extension(file_storage.filename, allowed):
        return None
    file_storage.stream.seek(0, 2)
    size = file_storage.stream.tell()
    file_storage.stream.seek(0)
    if size > max_mb * 1024 * 1024:
        return None
    fname = secure_filename(file_storage.filename)
    # Prefixo único obrigatório: `secure_filename` puro fazia uploads homônimos ("comprovante.pdf")
    # sobrescreverem o binário anterior em silêncio — dois EventPayment apontando para o mesmo
    # arquivo e o original do primeiro perdido, sem rastro para auditoria.
    unique = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}_{fname}"
    # `save_file` e não `file_storage.save`: até a feature 292 este caminho gravava o original
    # cru, então o comprovante fotografado por um celular moderno entrava com 4 a 12 MB no volume
    # de 10 GB. PDF e XML continuam intactos — `_compress_image` devolve `None` para extensão
    # fora de `COMPRESS_EXTS` e nem abre o arquivo.
    # **Devolver o retorno**, nunca remontar a string: quando a imagem é convertida (HEIC → JPG) a
    # extensão muda, e uma URL montada à mão passaria a apontar para um arquivo inexistente.
    try:
        return save_file(file_storage, subpath, unique)
    except ImagemNaoConvertida:
        # Mesmo contrato do resto da função: upload inválido devolve None e o chamador avisa.
        # Só chega aqui HEIC/TIFF corrompido — o formato exibível nunca levanta.
        current_app.logger.warning("upload recusado: imagem ilegível em %s", subpath)
        return None


def _save_nf_file(file_storage) -> str | None:
    """Salva o arquivo de uma nota fiscal em UPLOAD_INVOICES.

    Args:
        file_storage: o ``FileStorage`` recebido do form (ou None).

    Returns:
        O caminho público do arquivo (``/uploads/invoices/<nome>``) ou None se não houve
        upload válido (sem arquivo ou acima de 10 MB).
    """
    return _save_bounded_upload(
        file_storage,
        current_app.config["UPLOAD_INVOICES"],
        "invoices",
        max_mb=10,
        allowed=ALLOWED_INVOICE_EXTENSIONS,
    )


def _add_invoice_record(
    event: CalendarEvent,
    *,
    amount: Decimal | None,
    issue_date: date | None,
    file_storage,
) -> EventInvoice | None:
    """Adiciona UMA nota fiscal ao evento (feature 153 — ação isolada, não mexe nas existentes).

    Mesma regra de "nova nota" já usada na reconciliação do formulário de venda: rejeita só se
    valor, data e arquivo vierem todos vazios. Não altera `event.with_invoice` nem qualquer
    outra nota já cadastrada — a edição completa da lista continua só no formulário de venda
    (Jinja).

    Args:
        event: evento ao qual a nota pertence.
        amount: valor da nota, ou None.
        issue_date: data de emissão, ou None.
        file_storage: arquivo da nota (``FileStorage``) ou None.

    Returns:
        A ``EventInvoice`` criada, ou None se os três campos vierem vazios.
    """
    if amount is None and issue_date is None and not (file_storage and file_storage.filename):
        return None
    file_path = _save_nf_file(file_storage)
    invoice = EventInvoice(
        event_id=event.id,
        amount=amount,
        issue_date=issue_date,
        file=file_path,
        status="emitida" if file_path else "a_emitir",
        issued_at=datetime.now(tz=ZoneInfo("America/Sao_Paulo")) if file_path else None,
    )
    db.session.add(invoice)
    return invoice


def _parse_client_pairs() -> list[tuple[int, str]]:
    """Lê client_id[]/client_relation[] do form e devolve pares (client_id, relação) válidos.

    Compartilhado entre o save da venda (features 094/100) e a criação de evento (feature
    114): dedup por cliente, ignora ids inexistentes, relação fora da lista vira "Outros".
    """
    from app.models import Client

    _cli_ids  = request.form.getlist("client_id[]")
    _cli_rels = request.form.getlist("client_relation[]")
    _pairs: list[tuple[int, str]] = []
    _seen_cli: set[int] = set()
    for _i, _cid in enumerate(_cli_ids):
        _cid = (_cid or "").strip()
        if not _cid.isdigit():
            continue
        _cid_int = int(_cid)
        if _cid_int in _seen_cli or Client.query.get(_cid_int) is None:
            continue
        _rel = (_cli_rels[_i].strip() if _i < len(_cli_rels) else "") or "Contratante"
        if _rel not in CLIENT_RELATION_TIPOS:
            _rel = "Outros"
        _seen_cli.add(_cid_int)
        _pairs.append((_cid_int, _rel))
    return _pairs


def _primary_client_id(pairs: list[tuple[int, str]]) -> int | None:
    """client_id denormalizado: o Contratante, ou o primeiro da lista (compat de telas)."""
    primary = next((c for c, r in pairs if r == "Contratante"), None)
    if primary is None and pairs:
        primary = pairs[0][0]
    return primary


def _handle_update_comercial(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    can_vendas = any(r.name.upper() in (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN) for r in current_user.roles)
    if not can_vendas:
        return

    # ── Clientes associados (features 094/100) ──────────────────────────────
    # Múltiplos clientes por evento, cada um com uma relação. Lê client_id[]/client_relation[], valida,
    # e recria as associações. Eventos elegíveis exigem ≥1 cliente. Bloqueia ANTES de qualquer alteração.
    from app.models import EventClient

    _pairs = _parse_client_pairs()

    # Só considera a seção de clientes se o editor foi enviado (marcador oculto), mesmo com zero clientes.
    _clients_submitted = request.form.get("clients_editor") == "1"

    if _clients_submitted and event_requires_client(event) and not _pairs:
        flash(
            "Associe ao menos um cliente ao evento para salvar os dados de venda. "
            "Busque na base ou cadastre um novo cliente.",
            "error",
        )
        return

    # Feature 305 (B10): o "antes" da venda, capturado ANTES de qualquer escrita — a regravação do BV
    # a pagar roda depois dos acréscimos, que este formulário reposta a cada envio. Antes também dos
    # clientes: `estado_da_venda` trava o evento, e a ordem das travas é sempre evento → dependentes.
    _venda_antes = comercial_ops.estado_da_venda(event)

    if _clients_submitted:
        EventClient.query.filter_by(event_id=event.id).delete()
        for _cid_int, _rel in _pairs:
            db.session.add(EventClient(event_id=event.id, client_id=_cid_int, relationship_type=_rel))
        # client_id denormalizado = contratante (ou o primeiro), p/ compat de telas que mostram "o cliente".
        event.client_id = _primary_client_id(_pairs)

    event.sale_value       = parse_brl(request.form.get("sale_value", ""))
    event.sale_value_gross = parse_brl(request.form.get("sale_value_gross", ""))
    event.transport_value  = parse_brl(request.form.get("transport_value", ""))
    event.acrescimo_value = parse_brl(request.form.get("acrescimo_value", ""))
    event.with_invoice    = request.form.get("with_invoice") == "1"
    event.is_cortesia_permuta = request.form.get("is_cortesia_permuta") == "1"
    if event.is_cortesia_permuta:
        # Permuta/cortesia: a venda é tratada como 0 (cachê dos talentos vira marketing).
        event.sale_value = 0
    sale_date_raw = request.form.get("sale_date", "").strip()
    try:
        event.sale_date = date.fromisoformat(sale_date_raw) if sale_date_raw else event.sale_date
    except ValueError:
        pass

    # ── Acréscimos tipados (feature 099) ─────────────────────────────────────
    # Recria a coleção a partir das linhas do form, pelo mesmo núcleo do PUT da API
    # (`comercial_ops.substituir_acrescimos`): BV em % pela régua da D2 (feature 305), BV em reais
    # como digitado, BV pago congelado, quem recebe e PIX obrigatórios.

    _acr_tipos      = request.form.getlist("acrescimo_tipo[]")
    _acr_descricoes = request.form.getlist("acrescimo_descricao[]")
    _acr_valores    = request.form.getlist("acrescimo_value[]")
    _acr_percents   = request.form.getlist("acrescimo_is_percent[]")
    _acr_bv_recip   = request.form.getlist("acrescimo_bv_recipient[]")
    _acr_bv_pix     = request.form.getlist("acrescimo_bv_pix[]")
    # Feature 305: a identidade de cada linha (vazio na linha nova). A página antiga, em cache, não
    # manda — aí o núcleo cai na heurística do bundle antigo (quem recebe + PIX).
    _acr_ids        = request.form.getlist("acrescimo_id[]")

    # Traduz as listas paralelas do formulário para o contrato de `comercial_ops`. A lista só é
    # montada quando o editor veio no POST — `None` diz ao ops "não mexa", que é o que impede um
    # salvamento de outra seção da aba apagar todos os acréscimos.
    _acrescimos = None
    if _acr_tipos:
        _acrescimos = [
            {
                "tipo": _acr_tipos[_i],
                "descricao": _acr_descricoes[_i] if _i < len(_acr_descricoes) else None,
                "is_percent": (_acr_percents[_i] == "1") if _i < len(_acr_percents) else False,
                # O texto cru: o núcleo lê o formato brasileiro e RECUSA o ambíguo. O `parse_brl`
                # daqui lia "1.500" (linha nova, sem máscara) como R$ 1,50 (feature 305).
                "value": _acr_valores[_i] if _i < len(_acr_valores) else None,
                "bv_recipient": _acr_bv_recip[_i] if _i < len(_acr_bv_recip) else None,
                "bv_pix": _acr_bv_pix[_i] if _i < len(_acr_bv_pix) else None,
            }
            for _i in range(len(_acr_tipos))
        ]
        if len(_acr_ids) == len(_acr_tipos):
            for _item, _id in zip(_acrescimos, _acr_ids, strict=True):
                _item["id"] = _id.strip() or None  # o núcleo converte (e trata lixo como linha nova)
    # Feature 305: o núcleo diz quais BVs em reais são a MESMA linha com o MESMO número (reenviados
    # sem mexer) — esses a B10 lá embaixo faz acompanhar a venda; o redigitado junto com a venda nova
    # é o combinado novo e fica. Decide BV a BV, pela identidade. A página antiga (sem ids) não tem
    # identidade: lá vale o critério por (quem recebe, PIX, unidade, valor) de antes e depois.
    _sem_ids = _acrescimos is not None and len(_acr_ids) != len(_acr_tipos)
    _bvs_antes = comercial_ops.bvs_a_pagar_por_valor(event) if _sem_ids else None
    _reenviados: list = []
    try:
        _trocas_bv_pago = comercial_ops.substituir_acrescimos(event, _acrescimos, reenviados=_reenviados)
    except comercial_ops.AcrescimosRecusados as exc:
        # Feature 305: a recusa (BV sem quem recebe ou sem PIX, valor ilegível, BV pago removido)
        # desfaz o salvamento INTEIRO da aba — venda e clientes digitados também não ficam.
        db.session.rollback()
        flash("Acréscimos não salvos: " + " ".join(dict.fromkeys(exc.erros.values())), "error")
        return
    if _trocas_bv_pago:
        from app.utils import audit

        for _troca in _trocas_bv_pago:
            audit("edit", "event_bv", event.id, event.title, comercial_ops.frase_da_troca_no_bv_pago(_troca))
    _bvs_reenviados = None
    _bv_redigitado = False
    if _acrescimos is not None:
        from collections import Counter

        _bvs_depois = comercial_ops.bvs_a_pagar_por_valor(event)
        _bvs_reenviados = (_bvs_antes & _bvs_depois) if _sem_ids else Counter(_reenviados)
        _em_reais = sum(n for chave, n in _bvs_depois.items() if not chave[2])
        _bv_redigitado = sum(n for chave, n in _bvs_reenviados.items() if not chave[2]) < _em_reais

    # ── Notas fiscais (feature 069): coleção de notas por evento (valor + data + arquivo) ──
    # Linhas do form: nf_key[] ("id_<n>" p/ existente, "new_*" p/ nova), nf_amount[], nf_date[];
    # arquivo opcional por linha em nf_file__<key>. Linha com arquivo → nota "emitida".
    # O upload fica aqui de propósito: o ops recebe o caminho já salvo, nunca o `FileStorage`.
    _nf_keys = request.form.getlist("nf_key[]")
    _nf_amounts = request.form.getlist("nf_amount[]")
    _nf_dates = request.form.getlist("nf_date[]")
    _notas = []
    for _i, _key in enumerate(_nf_keys):
        _key = (_key or "").strip()
        if not _key:
            continue
        _notas.append({
            # "id_<n>" identifica nota existente; qualquer outra chave ("new_*") é nota nova.
            "id": int(_key[3:]) if _key.startswith("id_") and _key[3:].isdigit() else None,
            "amount": parse_brl(_nf_amounts[_i]) if _i < len(_nf_amounts) else None,
            "issue_date": _nf_dates[_i] if _i < len(_nf_dates) else None,
            "file": _save_nf_file(request.files.get(f"nf_file__{_key}")),
        })
    for _aviso in comercial_ops.sincronizar_notas(event, _notas, datetime.now(tz=tz_sp)):
        flash(f"Atenção: {_aviso}", "warning")

    _VALID_METHODS = {"avista", "pix_parcelado", "faturado", "cartao", "futuro", "parcelado_datas"}
    pay_method = request.form.get("payment_method", "").strip()
    event.payment_method = pay_method if pay_method in _VALID_METHODS else None
    if pay_method == "pix_parcelado":
        _inst_raw = request.form.get("payment_installments", "").strip()
        event.payment_installments = int(_inst_raw) if _inst_raw.isdigit() else None
    if pay_method in ("faturado", "futuro"):
        due_raw = request.form.get("payment_due_date", "").strip()
        try:
            event.payment_due_date = date.fromisoformat(due_raw) if due_raw else None
        except ValueError:
            event.payment_due_date = None
        if pay_method == "futuro" and not event.payment_due_date:
            flash("Pagamento futuro: informe a data combinada de pagamento.", "error")

    # Cronograma de parcelas com data + valor (feature 065): recria as parcelas do evento.
    if pay_method == "parcelado_datas":
        _p_dates = request.form.getlist("parcela_date[]")
        _p_amounts = request.form.getlist("parcela_amount[]")
        comercial_ops.substituir_parcelas(event, [
            {
                "due_date": _p_dates[_i],
                "amount": parse_brl(_p_amounts[_i]) if _i < len(_p_amounts) else None,
            }
            for _i in range(len(_p_dates))
        ])

    if any(r.name.upper() == RoleName.COMERCIAL for r in current_user.roles):
        if not event.seller_id:
            event.seller_id = current_user.id
    if any(r.name.upper() in (RoleName.FINANCEIRO, RoleName.SUPERADMIN) for r in current_user.roles):
        seller_raw = request.form.get("seller_id", "").strip()
        event.seller_id = int(seller_raw) if seller_raw else None
    # Taxa de comissão por evento: só o super admin altera (travada para os demais).
    if any(r.name.upper() == RoleName.SUPERADMIN for r in current_user.roles):
        rate_raw = request.form.get("commission_rate", "").strip()
        try:
            event.commission_rate = float(Decimal(rate_raw)) if rate_raw else None
        except ValueError:
            event.commission_rate = None

    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Atualizou dados comerciais: venda R$ {event.sale_value or 0}{'  (com NF)' if event.with_invoice else ''}",
        created_at=datetime.now(tz=tz_sp),
    ))
    # Feature 305 (B10): depois dos acréscimos (recriados acima), o BV a pagar acompanha a venda.
    # O núcleo pula evento cancelado e satélite (este formulário não recusa nenhum dos dois). Só os
    # BVs reenviados sem mexer acompanham; o que o envio mexeu fica como digitado.
    _aviso_bv = comercial_ops.acompanhar_bv_da_venda(
        event, _venda_antes, actor_name=current_user.name, tz=tz_sp, so_os_reenviados=_bvs_reenviados
    )
    if _aviso_bv:
        flash(_aviso_bv, "warning")
    _venda_agora = (event.sale_value, bool(event.with_invoice), bool(event.is_cortesia_permuta))
    if _bv_redigitado and _venda_agora != _venda_antes:
        flash("O BV digitado agora foi salvo como digitado (a venda também mudou): confira o BV.", "warning")
    from app.financeiro.routes import _sync_commission_payment
    _sync_commission_payment(event)
    db.session.commit()


def _handle_link_figurino(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    role_id  = request.form.get("role_id")
    sheet_id = request.form.get("figurino_sheet_id")
    role = EventRole.query.filter_by(id=role_id, event_id=event.id).first()
    if not role:
        return
    role.figurino_sheet_id = int(sheet_id) if sheet_id else None
    if role.figurino_sheet_id:
        sheet = FigurinoSheet.query.get(role.figurino_sheet_id)
        db.session.add(EventLog(
            event_id=event.id,
            actor_name=current_user.name,
            actor_role="Figurino",
            message=f"Vinculou ficha '{sheet.character_name if sheet else sheet_id}' ao personagem {role.character_name}",
            created_at=datetime.now(tz=tz_sp),
        ))
    else:
        db.session.add(EventLog(
            event_id=event.id,
            actor_name=current_user.name,
            actor_role="Figurino",
            message=f"Removeu ficha de figurino do personagem {role.character_name}",
            created_at=datetime.now(tz=tz_sp),
        ))
    db.session.commit()


def _handle_set_payment_status(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    role_id = request.form.get("role_id")
    status  = request.form.get("payment_status")
    _VALID  = {"nao_pago", "pago", "no_banco", "fora_do_banco"}
    role = EventRole.query.filter_by(id=role_id, event_id=event.id).first()
    if role and status in _VALID:
        # Feature 399: mesma função das outras portas — o cachê com desconto de material previsto
        # não sai de Não pago por esta tela, e voltar a Não pago desfaz o desconto gravado.
        from app.financeiro import cobranca_material_ops

        marcacao = cobranca_material_ops.marcar_caches(
            [role.id],
            status,
            esperados=None,
            autor_id=current_user.id,
            autor_nome=current_user.name,
        ).get(role.id)
        if marcacao is not None and marcacao.recusa:
            db.session.rollback()
            flash(cobranca_material_ops.mensagem_da_recusa(marcacao.recusa), "error")
            return
        db.session.commit()


def _handle_add_payment(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    amount = parse_brl(request.form.get("payment_amount"))
    if not amount or amount <= 0:
        flash("Informe o valor recebido para adicionar o pagamento.", "error")
        return
    file = request.files.get("payment_file")
    if not file or not file.filename:
        flash("Anexe o comprovante para adicionar o pagamento.", "error")
        return
    fpath = _save_bounded_upload(
        file, current_app.config["UPLOAD_PAYMENTS"], "payments", max_mb=10
    )
    if not fpath:
        flash("Comprovante não enviado: use PDF ou imagem de até 10 MB.", "error")
        return
    db.session.add(EventPayment(
        event_id=event.id,
        file_path=fpath,
        amount=amount,
    ))
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Adicionou pagamento recebido de R$ {amount}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Pagamento registrado.", "success")


def _is_superadmin() -> bool:
    return any(r.name.upper() == RoleName.SUPERADMIN for r in current_user.roles)


def _handle_edit_payment(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    if not _is_superadmin():
        flash("Apenas o super admin pode editar comprovantes.", "error")
        return
    payment = EventPayment.query.filter_by(
        id=request.form.get("payment_id"), event_id=event.id
    ).first()
    if not payment:
        return
    from app.financeiro.credito_ops import recusa_do_lancamento

    frase = recusa_do_lancamento(payment)  # feature 400: o crédito não se mexe como comprovante
    if frase:
        flash(frase, "error")
        return
    amount = parse_brl(request.form.get("payment_amount"))
    if not amount or amount <= 0:
        flash("Informe um valor válido para o comprovante.", "error")
        return
    old_amount = payment.amount or 0
    payment.amount = amount
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Corrigiu valor de comprovante: R$ {old_amount} → R$ {amount}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Valor do comprovante atualizado.", "success")


def _handle_delete_payment(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    if not _is_superadmin():
        flash("Apenas o super admin pode excluir comprovantes.", "error")
        return
    payment = EventPayment.query.filter_by(
        id=request.form.get("payment_id"), event_id=event.id
    ).first()
    if not payment:
        return
    from app.financeiro.credito_ops import recusa_do_lancamento

    frase = recusa_do_lancamento(payment)  # feature 400: o crédito não se mexe como comprovante
    if frase:
        flash(frase, "error")
        return
    from app.financeiro import pix_ops

    if pix_ops.pix_do_pagamento(payment.id) is not None:
        # Feature 318: o pagamento de um PIX lido do banco sai pelo "Desfazer" (ver a API).
        flash('Este pagamento veio de um PIX lido do banco: use "Desfazer" em PIX recebidos.', "error")
        return
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Excluiu comprovante de R$ {payment.amount or 0}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.delete(payment)
    db.session.commit()
    flash("Comprovante excluído.", "success")


def _add_payment_record(
    event: CalendarEvent,
    *,
    amount: Decimal | None,
    file_storage,
    sem_arquivo: bool = False,
    conta_id: int | None = None,
    origem: str = EVENT_PAYMENT_ORIGEM_PIX,
    iss_retido: Decimal | None = None,
) -> EventPayment | None:
    """Adiciona um comprovante de pagamento ao evento (feature 153).

    Paridade com `_handle_add_payment`: exige valor E arquivo — exceto o pagamento de PIX lido do
    aviso do banco (feature 318, `sem_arquivo=True`), cuja prova é o próprio aviso, e o pagamento do
    link de cartão (feature 382), cuja prova é a reconsulta à operadora.

    Args:
        event: evento ao qual o pagamento pertence.
        amount: valor recebido.
        file_storage: arquivo do comprovante (``FileStorage``).
        sem_arquivo: pagamento gravado sem arquivo (origem PIX ou link de cartão).
        conta_id: conta da empresa que recebeu (feature 318), opcional.
        origem: a origem gravada no pagamento sem arquivo (o CHECK do banco só aceita as de
            `EVENT_PAYMENT_ORIGENS_SEM_ARQUIVO`).
        iss_retido: ISS que o tomador reteve neste pagamento (feature 397), já validado por
            `gravar_comprovante_no_grupo`; ``None`` = sem retenção.

    Returns:
        O ``EventPayment`` criado, ou None se faltar valor válido ou arquivo (ausente/> 10 MB).
    """
    if not amount or amount <= 0:
        return None
    if sem_arquivo:
        payment = EventPayment(
            event_id=event.id,
            file_path=None,
            amount=amount,
            origem=origem,
            conta_id=conta_id,
            iss_retido=iss_retido,
        )
        db.session.add(payment)
        return payment
    file_path = _save_bounded_upload(
        file_storage, current_app.config["UPLOAD_PAYMENTS"], "payments", max_mb=10
    )
    if not file_path:
        return None
    payment = EventPayment(
        event_id=event.id,
        file_path=file_path,
        amount=amount,
        conta_id=conta_id,
        iss_retido=iss_retido,
    )
    db.session.add(payment)
    return payment


def _attach_payment_file(payment: EventPayment, *, file_storage) -> bool:
    """Põe o arquivo num pagamento de PIX que nasceu sem arquivo (feature 318). O valor não muda."""
    file_path = _save_bounded_upload(
        file_storage, current_app.config["UPLOAD_PAYMENTS"], "payments", max_mb=10
    )
    if not file_path:
        return False
    payment.file_path = file_path
    return True


def _edit_payment_amount(payment: EventPayment, *, amount: Decimal | None) -> bool:
    """Corrige o valor de um comprovante já lançado. Paridade com `_handle_edit_payment`."""
    if not amount or amount <= 0:
        return False
    payment.amount = amount
    return True


def _delete_payment_record(payment: EventPayment) -> None:
    """Exclui um comprovante de pagamento. Paridade com `_handle_delete_payment`."""
    db.session.delete(payment)


def _handle_add_reembolso(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Registra um novo reembolso a cobrar da cliente (feature 136)."""
    description = (request.form.get("reembolso_description") or "").strip()
    amount = parse_brl(request.form.get("reembolso_amount"))
    if not description:
        flash("Informe a descrição do reembolso.", "error")
        return
    if not amount or amount <= 0:
        flash("Informe o valor do reembolso.", "error")
        return
    invoice_path = _save_nf_file(request.files.get("reembolso_invoice_file"))
    db.session.add(EventReimbursement(
        event_id=event.id,
        description=description[:200],
        amount=amount,
        invoice_file_path=invoice_path,
        created_by_id=current_user.id,
    ))
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Registrou reembolso a cobrar: {description[:200]} — R$ {amount}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Reembolso registrado.", "success")


def _handle_collect_reembolso(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Marca um reembolso como cobrado, com comprovante e valor recebido (feature 136)."""
    reembolso_id_raw = request.form.get("reembolso_id", "")
    if not reembolso_id_raw.isdigit():
        return
    reembolso = EventReimbursement.query.filter_by(
        id=int(reembolso_id_raw), event_id=event.id
    ).first()
    if not reembolso:
        return
    if reembolso.is_collected:
        flash("Esse reembolso já foi marcado como cobrado.", "error")
        return
    amount = parse_brl(request.form.get("reembolso_collected_amount"))
    if not amount or amount <= 0:
        flash("Informe o valor recebido do reembolso.", "error")
        return
    file = request.files.get("reembolso_receipt_file")
    if not file or not file.filename:
        flash("Anexe o comprovante para marcar o reembolso como cobrado.", "error")
        return
    fpath = _save_bounded_upload(
        file, current_app.config["UPLOAD_PAYMENTS"], "payments", max_mb=10
    )
    if not fpath:
        flash("Comprovante não enviado: use PDF ou imagem de até 10 MB.", "error")
        return
    reembolso.collected_at = datetime.now(tz=tz_sp)
    reembolso.collected_amount = amount
    reembolso.receipt_file_path = fpath
    reembolso.collected_by_id = current_user.id
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Marcou reembolso como cobrado: {reembolso.description} — R$ {amount}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Reembolso marcado como cobrado.", "success")


def _handle_delete_reembolso(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    if not _is_superadmin():
        flash("Apenas o super admin pode excluir reembolsos.", "error")
        return
    reembolso_id_raw = request.form.get("reembolso_id", "")
    if not reembolso_id_raw.isdigit():
        return
    reembolso = EventReimbursement.query.filter_by(
        id=int(reembolso_id_raw), event_id=event.id
    ).first()
    if not reembolso:
        return
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Excluiu reembolso: {reembolso.description} — R$ {reembolso.amount or 0}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.delete(reembolso)
    db.session.commit()
    flash("Reembolso excluído.", "success")


def _add_reimbursement_record(
    event: CalendarEvent,
    *,
    description: str,
    amount: Decimal | None,
    file_storage,
    created_by_id: int,
) -> EventReimbursement | None:
    """Registra um reembolso a cobrar da cliente (feature 153). Paridade com
    `_handle_add_reembolso` — comprovante do gasto original é opcional.

    Args:
        event: evento ao qual o reembolso pertence.
        description: descrição do gasto (obrigatória).
        amount: valor a cobrar (obrigatório).
        file_storage: comprovante do gasto original (``FileStorage``) ou None.
        created_by_id: id do usuário que registrou o reembolso.

    Returns:
        O ``EventReimbursement`` criado, ou None se faltar descrição ou valor válido.
    """
    description = (description or "").strip()
    if not description or not amount or amount <= 0:
        return None
    reimbursement = EventReimbursement(
        event_id=event.id,
        description=description[:200],
        amount=amount,
        invoice_file_path=_save_nf_file(file_storage),
        created_by_id=created_by_id,
    )
    db.session.add(reimbursement)
    return reimbursement


def _collect_reimbursement_record(
    reimbursement: EventReimbursement,
    *,
    collected_amount: Decimal | None,
    file_storage,
    collected_by_id: int,
) -> bool:
    """Marca um reembolso como cobrado (feature 153). Paridade com `_handle_collect_reembolso`
    — exige valor recebido E comprovante de recebimento; recusa se já cobrado.

    Returns:
        True se marcado com sucesso, False se já cobrado ou faltar valor/arquivo válido.
    """
    if reimbursement.is_collected:
        return False
    if not collected_amount or collected_amount <= 0:
        return False
    file_path = _save_bounded_upload(
        file_storage, current_app.config["UPLOAD_PAYMENTS"], "payments", max_mb=10
    )
    if not file_path:
        return False
    reimbursement.collected_at = datetime.now(tz=ZoneInfo("America/Sao_Paulo"))
    reimbursement.collected_amount = collected_amount
    reimbursement.receipt_file_path = file_path
    reimbursement.collected_by_id = collected_by_id
    return True


def _delete_reimbursement_record(reimbursement: EventReimbursement) -> None:
    """Exclui um reembolso. Paridade com `_handle_delete_reembolso`."""
    db.session.delete(reimbursement)


def _handle_delete_contract(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    if not _is_superadmin():
        flash("Apenas o super admin pode excluir contratos.", "error")
        return
    contract = EventContract.query.filter_by(
        id=request.form.get("contract_id"), event_id=event.id
    ).first()
    if not contract:
        return
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message="Excluiu contrato enviado",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.delete(contract)
    db.session.commit()
    flash("Contrato excluído.", "success")


def _handle_toggle_contract_signed(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    if not _is_superadmin():
        flash("Apenas o super admin pode alterar o status do contrato.", "error")
        return
    contract = EventContract.query.filter_by(
        id=request.form.get("contract_id"), event_id=event.id
    ).first()
    if not contract:
        return
    contract.is_signed = not contract.is_signed
    db.session.add(EventLog(
        event_id=event.id,
        actor_name=current_user.name,
        actor_role="Comercial",
        message=f"Marcou contrato como {'assinado' if contract.is_signed else 'pendente'}",
        created_at=datetime.now(tz=tz_sp),
    ))
    db.session.commit()
    flash("Status do contrato atualizado.", "success")


def _add_contract_record(
    event: CalendarEvent, *, file_storage, is_signed: bool = False
) -> EventContract | None:
    """Adiciona um contrato ao evento (feature 153). Paridade com `_handle_add_contract`.

    Args:
        event: evento ao qual o contrato pertence.
        file_storage: arquivo do contrato (``FileStorage``).
        is_signed: se o contrato já vem assinado no momento do envio (feature 184) — paridade
            com o checkbox "Contrato já assinado" do formulário de evento. Não usa o mesmo
            caminho de `_toggle_contract_signed` (restrito a superadmin): aqui é só o estado
            inicial do registro, informado por quem está subindo o arquivo.

    Returns:
        O ``EventContract`` criado, ou None se não houver arquivo válido (ausente ou > 10 MB).
    """
    file_path = _save_bounded_upload(
        file_storage, current_app.config["UPLOAD_CONTRACTS"], "contracts", max_mb=10
    )
    if not file_path:
        return None
    contract = EventContract(
        event_id=event.id, file_path=file_path, amount=None, is_signed=is_signed
    )
    db.session.add(contract)
    return contract


def _delete_contract_record(contract: EventContract) -> None:
    """Exclui um contrato. Paridade com `_handle_delete_contract`."""
    db.session.delete(contract)


def _toggle_contract_signed(contract: EventContract) -> None:
    """Alterna `is_signed`. Paridade com `_handle_toggle_contract_signed`."""
    contract.is_signed = not contract.is_signed


def _handle_toggle_confirmado(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Adaptador fino — regra em event_ops.toggle_confirmed (feature 149). RBAC Comercial/SA.

    Independente do botão "Confirmar dados do evento" (que só copia uma mensagem de WhatsApp):
    este é o registro persistido de que o evento foi de fato confirmado.
    """
    if not any(r.name.upper() in (RoleName.COMERCIAL, RoleName.SUPERADMIN) for r in current_user.roles):
        flash("Apenas comercial/super admin podem confirmar o evento.", "error")
        return
    from app.calendar.event_ops import toggle_confirmed
    confirmed = toggle_confirmed(
        event, actor_name=current_user.name, actor_id=current_user.id, tz=tz_sp
    )
    flash(
        "Evento marcado como confirmado." if confirmed else "Confirmação do evento desfeita.",
        "success",
    )


def _handle_send_invite(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    # Adaptador fino — regra em casting_ops.send_invite (feature 148). Aqui só form + flash.
    role_id_raw = request.form.get("role_id", "")
    # int() explícito: filter_by(id=string) quebra em manto_local (psycopg3). Ver memória.
    if not str(role_id_raw).isdigit():
        return
    role = EventRole.query.filter_by(id=int(role_id_raw), event_id=event.id).first()
    if not role or not role.talent_id:
        return
    from app.calendar.casting_ops import send_invite
    email_sent = send_invite(event, role, actor_name=current_user.name, tz=tz_sp)
    msg = f"Convite marcado como enviado para {role.talent.full_name}."
    if email_sent:
        msg += " Email enviado."
    elif role.talent.email_contact:
        msg += " (falha no envio do email)"
    flash(msg, "success")


def _handle_save_logistics(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Adaptador fino — regra em event_ops.save_logistics (feature 149)."""
    from app.calendar.event_ops import resolve_makeup_location, save_logistics
    save_logistics(
        event,
        makeup_time=request.form.get("makeup_time", ""),
        makeup_location=resolve_makeup_location(
            request.form.get("makeup_location"), request.form.get("makeup_location_custom")
        ),
        departure_time=request.form.get("departure_time", ""),
        departure_location=request.form.get("departure_location", ""),
        needs_rehearsal=bool(request.form.get("needs_rehearsal")),
        actor_name=current_user.name,
        tz=tz_sp,
    )
    flash("Logística salva.", "success")


def _handle_assign_tech_presence(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Permite à equipe de ensaio designar quem vai presencialmente como técnico de som.

    Só atualiza o talent_id da role 'Técnico de Som (Presença)'. Não altera cache nem figurino.
    """
    talent_id = request.form.get("talent_id")
    role = EventRole.query.filter_by(
        event_id=event.id,
        character_name=PRESENCE_CHARACTER,
        role_type="extra",
    ).first()
    if not role:
        return
    role.talent_id = int(talent_id) if talent_id else None
    role.assigned_at = datetime.now(tz=tz_sp) if role.talent_id else None
    db.session.commit()


# Campos comerciais zerados quando um evento se torna satélite (FR-005).
# O núcleo do agrupamento mora em `app/calendar/group_ops.py` — é de lá que a API React e estes
# handlers Jinja tiram a MESMA regra, para as duas superfícies não divergirem enquanto o Jinja
# existir. Os aliases abaixo preservam os nomes que outros módulos já importam (import tardio).
_SATELLITE_FIELDS_CLEARED = group_ops.SATELLITE_FIELDS_CLEARED
_has_financial_data = group_ops.has_financial_data
_group_events = group_ops.group_events
_apply_satellite = group_ops.apply_satellite


def _can_group_events() -> bool:
    return group_ops.pode_agrupar(current_user)


def _resolve_group_selection(
    event: CalendarEvent,
) -> tuple[CalendarEvent | None, list[CalendarEvent], str | None]:
    """Lê o formulário de agrupamento e resolve principal + satélites.

    Returns:
        (leader, satellites, error) — em caso de erro, `error` traz a mensagem amigável
        e os demais vêm vazios; do contrário `error` é None.
    """
    target_ids = [t for t in request.form.getlist("target_event_ids") if t.strip().isdigit()]
    if not target_ids:
        return None, [], "Selecione ao menos um evento para agrupar."

    targets = CalendarEvent.query.filter(CalendarEvent.id.in_([int(t) for t in target_ids])).all()
    if len(targets) != len(set(target_ids)):
        return None, [], "Selecione eventos válidos para agrupar."
    if any(t.id == event.id for t in targets):
        return None, [], "Não é possível agrupar um evento a ele mesmo."  # FR-004

    participants = {event.id: event, **{t.id: t for t in targets}}
    leader_raw = request.form.get("leader_event_id", "").strip()
    if leader_raw not in {str(pid) for pid in participants}:
        return None, [], "Selecione qual evento é o principal do grupo."  # FR-004

    leader = participants.pop(int(leader_raw))
    satellites = list(participants.values())
    return leader, satellites, None


_validate_group_satellites = group_ops.validar_agrupamento


def _handle_group_events(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Vincula `event` e os eventos selecionados sob um único grupo comercial (FR-001/FR-003)."""
    if not _can_group_events():
        flash("Apenas Comercial, Financeiro ou Super Admin podem agrupar eventos.", "error")
        return

    leader, satellites, error = _resolve_group_selection(event)
    if error:
        flash(error, "error")
        return

    from app.calendar.cancel_ops import CancelValidationError

    try:
        error = _validate_group_satellites(leader, satellites)
    except CancelValidationError as exc:  # feature 306: cancelado não entra em grupo
        db.session.rollback()
        flash(exc.message, "error")
        return
    if error:
        flash(error, "error")
        return

    if request.form.get("confirm_clear_financials") != "1":
        com_venda = [s for s in satellites if _has_financial_data(s)]
        if com_venda:
            nomes = ", ".join(f'"{s.title}"' for s in com_venda)
            flash(
                f"{nomes} já tem valor de venda preenchido. Marque a confirmação para "
                "substituí-lo pelos dados do evento principal e tente novamente.",
                "error",
            )
            return

    from app.financeiro.routes import _sync_commission_payment

    group_ops.agrupar(
        leader=leader,
        satellites=satellites,
        group_name=request.form.get("group_name", "").strip(),
        actor_name=current_user.name,
        agora=datetime.now(tz=tz_sp),
        sincronizar_comissao=_sync_commission_payment,
    )
    flash(
        f'Eventos agrupados: "{leader.title}" é o evento principal '
        f"({len(satellites)} satélite{'s' if len(satellites) != 1 else ''}).",
        "success",
    )


def _handle_ungroup_event(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Desfaz o vínculo de um evento satélite, devolvendo-o ao estado independente (FR-008)."""
    if not _can_group_events():
        flash("Apenas Comercial, Financeiro ou Super Admin podem desagrupar eventos.", "error")
        return
    if not event.is_satellite:
        flash("Este evento não pertence a um grupo.", "error")
        return

    from app.calendar.cancel_ops import CancelValidationError

    try:
        group_ops.desagrupar(event, current_user.name, datetime.now(tz=tz_sp))
    except CancelValidationError as exc:  # feature 306: o dia cancelado não sai do grupo
        db.session.rollback()
        flash(exc.message, "error")
        return
    flash("Agrupamento desfeito.", "success")


def _handle_rename_group(event: CalendarEvent, tz_sp: ZoneInfo) -> None:
    """Define/edita/limpa o nome do grupo, sempre no evento principal (feature 055)."""
    if not _can_group_events():
        flash("Apenas Comercial, Financeiro ou Super Admin podem renomear grupos.", "error")
        return
    if not event.is_group_leader:
        flash("Apenas o evento principal de um grupo pode ser renomeado.", "error")
        return

    group_ops.renomear_grupo(
        event, request.form.get("group_name", ""), current_user.name, datetime.now(tz=tz_sp)
    )
    flash("Nome do grupo atualizado.", "success")


_EVENT_ACTIONS = {
    "assign_casting":       _handle_assign_casting,
    "assign_tech_presence": _handle_assign_tech_presence,
    "add_role":             _handle_add_role,
    "delete_role":          _handle_delete_role,
    "figurino_done":        _handle_figurino_done,
    "add_contract":         _handle_add_contract,
    "update_comercial":     _handle_update_comercial,
    "update_sale":          _handle_update_comercial,
    "link_figurino":        _handle_link_figurino,
    "set_payment_status":   _handle_set_payment_status,
    "add_payment":          _handle_add_payment,
    "edit_payment":         _handle_edit_payment,
    "delete_payment":       _handle_delete_payment,
    "add_reembolso":        _handle_add_reembolso,
    "collect_reembolso":    _handle_collect_reembolso,
    "delete_reembolso":     _handle_delete_reembolso,
    "delete_contract":      _handle_delete_contract,
    "toggle_contract_signed": _handle_toggle_contract_signed,
    "toggle_confirmado":    _handle_toggle_confirmado,
    "send_invite":          _handle_send_invite,
    "save_logistics":       _handle_save_logistics,
    "group_events":         _handle_group_events,
    "ungroup_event":        _handle_ungroup_event,
    "rename_group":         _handle_rename_group,
}

# Feature 306 (contracts §21) e 312 (Q7 do dono): no Jinja o evento cancelado é só consulta — toda
# ação é recusada, para todo papel, o Superadmin inclusive. As correções de venda do cancelado (que o
# Jinja não sabe refazer, sem `reaplicar_cancelado`) são pela tela nova.
CANCELADO_NO_JINJA = (
    "Este evento foi cancelado — a tela fica só para consulta. Os dados de venda se corrigem pela "
    "tela nova, só pelo Superadmin."
)


def _recusa_jinja_do_cancelado(event: CalendarEvent):
    """`flash` + volta para a tela do evento quando ele está cancelado; `None` para seguir."""
    if event is None or not event.is_cancelled:
        return None
    db.session.rollback()
    flash(CANCELADO_NO_JINJA, "error")
    return redirect(url_for("calendar.event_detail", event_id=event.id))


@calendar_bp.route("/events/<int:event_id>", methods=["GET", "POST"])
@login_required
def event_detail(event_id: int):
    event = CalendarEvent.query.get_or_404(event_id)
    tz_sp = ZoneInfo("America/Sao_Paulo")
    raw_logs = EventLog.query.filter_by(event_id=event.id).order_by(EventLog.created_at.desc()).all()
    logs = []
    for log in raw_logs:
        dt = log.created_at
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=UTC)
        dt = dt.astimezone(tz_sp)
        logs.append(
            {
                "ts": dt.strftime("%d%m%Y_%H:%M:%S"),
                "actor_name": log.actor_name,
                "actor_role": log.actor_role,
                "message": log.message,
            }
        )

    if request.method == "POST":
        action = request.form.get("action")
        _can_edit = any(r.name.upper() in _CAN_EDIT_EVENT for r in current_user.roles)
        # Equipe de ensaio pode apenas designar o técnico de presença
        _can_tech = (
            action == "assign_tech_presence"
            and any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles)
        )
        if not _can_edit and not _can_tech:
            abort(403)
        handler = _EVENT_ACTIONS.get(action)
        eid = event.id  # capture before commit+thread expire the ORM object
        if handler:
            from app.calendar.orcamento_evento_ops import travar_evento

            # Trava e relê antes de decidir (a mesma corrida que a 306 fechou nas ações de venda).
            travar_evento(event)
            recusa = _recusa_jinja_do_cancelado(event)
            if recusa is not None:
                return recusa
        if handler:
            handler(event, tz_sp)
        return redirect(url_for("calendar.event_detail", event_id=eid))

    # Ensaio: página simplificada dedicada (feature 062) — não carrega os painéis de show.
    if event.event_type == "ENSAIO":
        can_manage_ensaio = current_user.is_authenticated and any(
            r.name.upper() in _CAN_ENSAIO for r in current_user.roles
        )
        candidate_shows = []
        if can_manage_ensaio:
            candidate_shows = (
                CalendarEvent.query
                .filter(
                    ~CalendarEvent.title.like("🟧 ENSAIO%"),
                    CalendarEvent.id != event.id,
                    CalendarEvent.cancelled_at.is_(None),  # feature 312: não se oferece o cancelado
                )
                .order_by(CalendarEvent.start_at.desc())
                .all()
            )
        # Converge (312, Q9): o Log do cancelado leva o motivo — só para Comercial, Financeiro e
        # Superadmin, seguindo o "Ver como" como o `has_role` da tela de show (definido abaixo).
        _real_sa = any(r.name == RoleName.SUPERADMIN for r in current_user.roles)
        _como = session.get("impersonate_role") if _real_sa else None
        _papeis = {_como.upper()} if _como else {r.name.upper() for r in current_user.roles}
        ve_motivo = bool(
            _papeis & {RoleName.COMERCIAL.upper(), RoleName.FINANCEIRO.upper(), RoleName.SUPERADMIN.upper()}
        )
        return render_template(
            "ensaio_detail.html",
            event=event,
            parent=event.parent,
            logs=logs if (ve_motivo or not event.is_cancelled) else [],
            show_ensaio=can_manage_ensaio,
            candidate_shows=candidate_shows,
            settings=SiteSetting.query.get(1),
        )

    talents = Talent.query.filter_by(status="active").order_by(Talent.full_name.asc()).all()
    contracts = EventContract.query.filter_by(event_id=event.id).order_by(EventContract.created_at.desc()).all()
    payments = EventPayment.query.filter_by(event_id=event.id).order_by(EventPayment.created_at.desc()).all()
    reembolsos = EventReimbursement.query.filter_by(event_id=event.id).order_by(EventReimbursement.created_at.desc()).all()
    reembolsos_pendentes_total = sum((r.amount or 0 for r in reembolsos if not r.is_collected), Decimal("0"))

    # Figurino: fichas disponíveis + sugestão automática por nome do personagem
    from app.figurino.drive_service import normalize_name as _norm_name
    figurino_sheets = FigurinoSheet.query.order_by(FigurinoSheet.character_name.asc()).all()
    sheet_by_norm = {s.character_name_norm: s for s in figurino_sheets if s.character_name_norm}
    suggested_sheets = {
        r.id: sheet_by_norm.get(_norm_name(r.character_name))
        for r in event.roles
        if not r.figurino_sheet_id
    }

    # disponibilidade por talento (mesmo dia / conflito de horario)
    def _naive(dt):
        """Remove timezone info para comparações seguras."""
        if dt is None:
            return None
        return dt.replace(tzinfo=None) if dt.tzinfo else dt

    availability = {}
    if event.start_at:
        event_start = _naive(event.start_at)
        event_end = _naive(event.end_at or (event.start_at + timedelta(hours=2)))
        # Ignora conflitos com eventos de meses anteriores ao atual — evita "fantasmas"
        # de eventos já deletados do Google Calendar que ainda existem no banco.
        _today = date.today()
        _conflict_cutoff = datetime(_today.year, _today.month, 1)
        for t in talents:
            conflicts = (
                EventRole.query.join(CalendarEvent)
                .filter(
                    EventRole.talent_id == t.id,
                    CalendarEvent.id != event.id,
                    CalendarEvent.start_at >= _conflict_cutoff,
                    CalendarEvent.cancelled_at.is_(None),  # feature 312
                )
                .all()
            )
            # Já alocado em outro personagem NESTE MESMO evento?
            same_event = EventRole.query.filter(
                EventRole.talent_id == t.id,
                EventRole.event_id == event.id,
            ).first()
            if same_event:
                availability[t.id] = {
                    "status": "conflict",
                    "info": f"{same_event.character_name} · {_naive(event.start_at).strftime('%Hh') if event.start_at else '?'} > {_naive(event.end_at).strftime('%Hh') if event.end_at else '?'}",
                }
                continue

            status = "free"
            info = ""
            for r in conflicts:
                if not r.event or not r.event.start_at:
                    continue
                other_start = _naive(r.event.start_at)
                other_end = _naive(r.event.end_at or (r.event.start_at + timedelta(hours=2)))
                if other_start.date() == event_start.date():
                    status = "same_day"
                    info = f"{r.event.title} ({other_start.strftime('%d/%m/%Y %H:%M')} - {other_end.strftime('%d/%m/%Y %H:%M')})"
                    if max(event_start, other_start) < min(event_end, other_end):
                        status = "conflict"
                        info = f"Conflito: {r.event.title} ({other_start.strftime('%d/%m/%Y %H:%M')} - {other_end.strftime('%d/%m/%Y %H:%M')})"
                        break
            availability[t.id] = {"status": status, "info": info}

    _is_real_superadmin = any(r.name == RoleName.SUPERADMIN for r in current_user.roles)
    _impersonate = session.get("impersonate_role") if _is_real_superadmin else None

    def has_role(name: str) -> bool:
        if _impersonate:
            return _impersonate.upper() == name.upper()
        return any(r.name.upper() == name.upper() for r in current_user.roles)

    settings = SiteSetting.query.get(1)
    default_commission = Decimal(str(
        settings.default_commission_rate if settings and settings.default_commission_rate is not None else 2
    ))
    # Painel financeiro agregado por grupo comercial (feature 137): um evento agrupado
    # (principal ou satélite) mostra custo/gastos/lucro do CONTRATO inteiro, não só do
    # evento aberto — venda/comissão vêm sempre do principal (`kpi_event`), que é quem
    # mantém esses campos preenchidos (satélites os têm zerados ao entrar no grupo).
    # Feature 306: o custo, os gastos e o BV pelos dias vivos (o dia cortado saiu da venda).
    from app.calendar.group_ops import dias_vivos

    kpi_event = _group_events(event)[0]
    group_events = dias_vivos(event) or [kpi_event]
    event_group_size = len(group_events)
    event_rate = (
        Decimal(str(kpi_event.commission_rate))
        if kpi_event.commission_rate is not None else default_commission
    )
    event_cost = sum(
        (r.cache_value or 0 for ge in group_events for r in ge.roles if r.talent_id), 0
    )
    # Gastos extras aprovados vinculados a qualquer evento do grupo (entram como custo:
    # lucro = venda − cachês − gastos). Feature 306: pela régua do detalhe (`dias_dos_gastos`) — o
    # dia cancelado mostra os gastos dele, e o principal vivo, os dos dias vivos.
    from app.calendar.cancel_ops import dias_dos_gastos
    from app.financeiro.credito_ops import ids_de_devolucao_fora_do_resultado

    event_expenses = (
        SpecialExpense.query
        .filter(
            SpecialExpense.event_id.in_(dias_dos_gastos(event)),
            SpecialExpense.status == "aprovado",
        )
        .order_by(SpecialExpense.expense_date.desc(), SpecialExpense.id.desc())
        .all()
    )
    # O KPI fica no mesmo grupo do custo e do BV (os dias vivos): no dia cancelado a tabela mostra
    # os gastos dele (a devolução, a multa), mas o lucro do contrato não os conta de novo.
    event_expenses_total = Decimal(
        str(
            db.session.query(db.func.coalesce(db.func.sum(SpecialExpense.amount), 0))
            .filter(
                SpecialExpense.event_id.in_([ge.id for ge in group_events]),
                SpecialExpense.status == "aprovado",
                # Feature 400: a devolução da redução já saiu da venda.
                SpecialExpense.id.notin_(ids_de_devolucao_fora_do_resultado()),
            )
            .scalar()
        )
    )
    # BV (feature 099): repasse a terceiros — sai da base de comissão e desconta do lucro.
    event_bv_total = sum(
        (
            Decimal(a.amount_brl)
            for ge in group_events for a in ge.acrescimos if a.is_bv and a.amount_brl
        ),
        Decimal("0"),
    )
    # Feature 267: mesma fonte que a tela React (`_compute_kpi`). Enquanto eram duas cópias com
    # 2% flat, o MESMO evento exibia números diferentes conforme a tela — e nenhum dos dois era
    # o que o Financeiro pagava.
    from app.financeiro.comissoes_ops import comissao_exibida_do_evento

    event_commission, _event_commission_source = comissao_exibida_do_evento(kpi_event, settings)
    sellers = User.query.join(User.roles).filter(Role.name == RoleName.COMERCIAL).order_by(User.name.asc()).all()

    show_comercial = has_role(RoleName.COMERCIAL) or has_role(RoleName.FINANCEIRO) or has_role(RoleName.SUPERADMIN)
    show_financeiro = has_role(RoleName.FINANCEIRO) or has_role(RoleName.SUPERADMIN)
    show_ensaio = has_role(RoleName.ENSAIO) or has_role(RoleName.CASTING) or has_role(RoleName.SUPERADMIN)

    has_makeup_role = any(
        r.character_name and "maquiador" in r.character_name.lower()
        for r in event.roles
    )

    event_ratings = (
        EventRating.query
        .filter_by(event_id=event.id)
        .order_by(EventRating.submitted_at.desc())
        .all()
    )

    client_feedbacks = (
        ClientFeedback.query
        .filter_by(event_id=event.id)
        .order_by(ClientFeedback.submitted_at.desc())
        .all()
    )

    # Candidatos a agrupar: todos os eventos não-ENSAIO exceto o próprio (sem janela de data,
    # feature 054). A busca/filtragem é feita no cliente; eventos já agrupados aparecem
    # desabilitados na UI (não some, para o usuário entender o porquê).
    groupable_events = []
    if show_comercial and not event.is_satellite:
        groupable_events = (
            CalendarEvent.query
            .filter(
                CalendarEvent.id != event.id,
                CalendarEvent.event_type != "ENSAIO",
                CalendarEvent.cancelled_at.is_(None),  # feature 312: não se oferece o cancelado
            )
            .order_by(CalendarEvent.start_at.desc())
            .all()
        )

    # ── Mensagens de confirmação/cobrança (feature 083) ─────────────────────
    # Dados fixos da mensagem (a saudação por horário é montada no cliente, no clique).
    confirm_characters = " + ".join(parse_characters(event.title))
    confirm_date_line = _format_event_date_ptbr(event.start_at, event.end_at)
    confirm_location = event.location or ""

    # Valor em aberto + data limite para o botão de cobrança.
    # Política padrão: o saldo vence "2 dias antes do evento" (dia inteiro). Quando não há data limite
    # explícita (faturado/futuro) nem parcelas com data, cai nessa política baseada na DATA do evento —
    # assim o botão libera a partir das 00:00 do dia 2 dias antes, e não exatamente 48h antes.
    _today = date.today()
    _policy_due = (
        event.start_at.date() - timedelta(days=2) if event.start_at else None
    )
    unreceived = [i for i in event.installments if not i.received]
    if event.installments:
        cobranca_outstanding = sum((i.amount or 0 for i in unreceived), Decimal("0"))
        _due_dates = [i.due_date for i in unreceived if i.due_date]
        cobranca_due = min(_due_dates) if _due_dates else _policy_due
    else:
        _received = sum((p.amount or 0 for p in payments), Decimal("0"))
        cobranca_outstanding = Decimal(event.sale_value or 0) - _received
        cobranca_due = event.payment_due_date or _policy_due
    cobranca_enabled = (
        cobranca_due is not None
        and cobranca_due <= _today
        and cobranca_outstanding > 0
    )
    cobranca_amount = format_brl(cobranca_outstanding, prefix=True)
    cobranca_due_line = (
        f"{cobranca_due.day:02d}/{cobranca_due.month:02d}/{cobranca_due.year}"
        if cobranca_due else ""
    )
    reembolsos_pendentes_lines = [
        f"{r.description} — {format_brl(r.amount or 0, prefix=True)}"
        for r in reembolsos if not r.is_collected
    ]

    return render_template(
        "event_detail.html",
        event=event,
        event_type=parse_event_type(event.title),
        confirm_characters=confirm_characters,
        confirm_date_line=confirm_date_line,
        confirm_location=confirm_location,
        cobranca_enabled=cobranca_enabled,
        cobranca_amount=cobranca_amount,
        cobranca_due_line=cobranca_due_line,
        talents=talents,
        # Feature 312 (Q9): o log do ato traz "Evento cancelado: <motivo>"; no cancelado, o
        # histórico só vai a quem pode ver o motivo (Comercial, Financeiro, Superadmin).
        logs=logs if (show_comercial or not event.is_cancelled) else [],
        contracts=contracts,
        payments=payments,
        received_total=sum(p.amount or 0 for p in payments),
        reembolsos=reembolsos,
        reembolsos_pendentes_total=reembolsos_pendentes_total,
        reembolsos_pendentes_lines=reembolsos_pendentes_lines,
        availability=availability,
        show_casting=has_role(RoleName.CASTING) or has_role(RoleName.SUPERADMIN),
        show_figurino=has_role(RoleName.FIGURINO) or has_role(RoleName.SUPERADMIN),
        show_comercial=show_comercial,
        show_vendas=show_comercial,
        show_financeiro=show_financeiro,
        show_ensaio=show_ensaio,
        is_superadmin=has_role(RoleName.SUPERADMIN),
        sellers=sellers,
        event_cost=event_cost,
        event_expenses=event_expenses,
        event_expenses_total=event_expenses_total,
        event_commission=event_commission,
        event_bv_total=event_bv_total,
        kpi_event=kpi_event,
        event_group_size=event_group_size,
        acrescimo_tipos=acrescimo_tipos_list(),
        acrescimo_tipo_bv=ACRESCIMO_TIPO_BV,
        client_relation_tipos=CLIENT_RELATION_TIPOS,
        event_rate=event_rate,
        default_commission=default_commission,
        figurino_sheets=figurino_sheets,
        suggested_sheets=suggested_sheets,
        settings=settings,
        has_makeup_role=has_makeup_role,
        event_ratings=event_ratings,
        client_feedbacks=client_feedbacks,
        groupable_events=groupable_events,
        client_required=event_requires_client(event),
    )


def strip_role_prefix(name: str) -> str:
    """Remove prefixo (TIPO) do início do nome do personagem. Ex: '(R&I) HOMEM ARANHA' → 'HOMEM ARANHA'."""
    return re.sub(r'^\s*\([^)]*\)\s*', '', name).strip()


def parse_event_type(title: str) -> str:
    """Extrai o tipo do evento do prefixo entre parênteses. Ex: '(R&I) HOMEM ARANHA + MARIO' → 'R&I'."""
    if not title:
        return ""
    m = re.match(r'^\s*\(([^)]*)\)', title)
    return m.group(1).strip() if m else ""


def parse_characters(title: str) -> list[str]:
    if not title:
        return []
    parts = [p.strip() for p in re.split(r"\s*\+\s*", title) if p.strip()]
    # Remove prefixo (TIPO) de cada personagem
    cleaned = [strip_role_prefix(p) for p in parts]
    # Coordenador/Técnico de Som/Maquiador nunca são personagens (feature 239, decisão 6) —
    # blindagem mesmo que o título ainda contenha esses segmentos (ex.: título antigo ainda
    # não passado pelo script retroativo, ou edição manual direta no Google).
    return [p for p in cleaned if p and not _is_reserved_title_name(p)]


def _strip_reserved_title_segments(title: str) -> str:
    """Remove segmentos de equipe reservados (``RESERVED_TITLE_NAMES``) de um título.

    Preserva o prefixo "(TIPO)" e os demais segmentos separados por "+". Usado no sync do
    Google Calendar (feature 239, decisão 6): uma edição direta no título feita no Google
    (ex.: alguém acrescenta "+ Coordenador" à mão para conferir pelo celular) não pode
    reintroduzir equipe como personagem nem permanecer no título sincronizado para a
    plataforma.

    Args:
        title: Título bruto vindo do Google Calendar (``summary``).

    Returns:
        Título sem os segmentos reservados. Retorna ``title`` sem alteração quando não há
        nenhum segmento "+" ou nenhum deles bate com a denylist.
    """
    if not title or "+" not in title:
        return title
    m = re.match(r'^(\s*\([^)]*\)\s*)?(.*)$', title, re.DOTALL)
    prefix = (m.group(1) or "") if m else ""
    rest = m.group(2) if m else title
    parts = [p.strip() for p in re.split(r"\s*\+\s*", rest) if p.strip()]
    kept = [p for p in parts if not _is_reserved_title_name(strip_role_prefix(p))]
    if len(kept) == len(parts):
        return title
    return f"{prefix}{' + '.join(kept)}".strip()


_PTBR_WEEKDAYS = [
    "Segunda-feira", "Terça-feira", "Quarta-feira", "Quinta-feira",
    "Sexta-feira", "Sábado", "Domingo",
]
_PTBR_MONTHS = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]


def _format_event_date_ptbr(start_at, end_at) -> str:
    """Formata a data/horário do evento em português para a mensagem de confirmação.

    Ex.: "Sexta-feira, 19 de junho · 19:00 – 20:00". Se não houver término, mostra só o
    horário de início. Retorna string vazia se ``start_at`` for ``None``.

    Args:
        start_at: Início do evento (datetime naïve, horário local).
        end_at: Término do evento (datetime) ou ``None``.

    Returns:
        Linha de data formatada em pt-BR, ou "" se não houver início.
    """
    if start_at is None:
        return ""
    weekday = _PTBR_WEEKDAYS[start_at.weekday()]
    month = _PTBR_MONTHS[start_at.month - 1]
    date_part = f"{weekday}, {start_at.day} de {month}"
    time_part = start_at.strftime("%H:%M")
    if end_at is not None:
        time_part = f"{time_part} – {end_at.strftime('%H:%M')}"
    return f"{date_part} · {time_part}"


def _dt_naive(dt):
    """Remove timezone para comparação segura."""
    if dt is None:
        return None
    return dt.replace(tzinfo=None) if dt.tzinfo else dt


def _talent_time_conflict(talent_id: int, start, end, exclude_event_id: int | None = None):
    """Retorna o primeiro evento que sobrepõe o horário [start, end] para o talento (ou None).

    Reaproveita a regra de conflito usada na página do evento: considera apenas eventos do mês atual em
    diante (evita "fantasmas" de eventos já removidos) e detecta sobreposição real de horário.

    Args:
        talent_id: Talento a checar.
        start: Início do evento sendo criado (naïve, Brasília).
        end: Fim do evento sendo criado.
        exclude_event_id: Evento a ignorar na busca (o próprio).

    Returns:
        O ``CalendarEvent`` conflitante mais próximo, ou ``None`` se não houver conflito.
    """
    if not start:
        return None
    end = end or (start + timedelta(hours=2))
    _today = date.today()
    cutoff = datetime(_today.year, _today.month, 1)
    rows = (
        EventRole.query.join(CalendarEvent)
        .filter(
            EventRole.talent_id == talent_id,
            CalendarEvent.id != exclude_event_id,
            CalendarEvent.start_at >= cutoff,
            CalendarEvent.cancelled_at.is_(None),  # feature 312: o cancelado não ocupa a agenda
        )
        .all()
    )
    for r in rows:
        ev = r.event
        if not ev or not ev.start_at:
            continue
        o_start = ev.start_at.replace(tzinfo=None) if ev.start_at.tzinfo else ev.start_at
        o_end = ev.end_at or (ev.start_at + timedelta(hours=2))
        o_end = o_end.replace(tzinfo=None) if o_end.tzinfo else o_end
        if max(start, o_start) < min(end, o_end):
            return ev
    return None


def _ensure_coordinator(event_id: int) -> None:
    """Garante que o evento tenha ao menos 1 role de Coordenador sem talento."""
    exists = EventRole.query.filter_by(
        event_id=event_id,
        character_name="Coordenador",
        role_type="extra",
    ).first()
    if not exists:
        db.session.add(EventRole(
            event_id=event_id,
            character_name="Coordenador",
            role_type="extra",
            criada_pelo_sistema=True,
        ))


def _ensure_sound_technician(event_id: int) -> None:
    """Para eventos SHOW: garante role de PIX (Nivaldo) e role de presença (a designar pela equipe de ensaio).

    - 'Técnico de Som': pré-atribuído ao Nivaldo (SOUND_TECH_TALENT_ID). Casting define o cache/valor.
    - 'Técnico de Som (Presença)': vaga aberta. Equipe de ensaio designa quem vai ao evento de fato.
      É essa pessoa que aparece no exportar elenco.
    """
    pix_exists = EventRole.query.filter_by(
        event_id=event_id,
        character_name=SOUND_TECH_CHARACTER,
        role_type="extra",
    ).first()
    if not pix_exists:
        db.session.add(EventRole(
            event_id=event_id,
            character_name=SOUND_TECH_CHARACTER,
            role_type="extra",
            talent_id=SOUND_TECH_TALENT_ID,
            criada_pelo_sistema=True,
        ))

    presence_exists = EventRole.query.filter_by(
        event_id=event_id,
        character_name=PRESENCE_CHARACTER,
        role_type="extra",
    ).first()
    if not presence_exists:
        db.session.add(EventRole(
            event_id=event_id,
            character_name=PRESENCE_CHARACTER,
            role_type="extra",
            criada_pelo_sistema=True,
        ))


def _detect_changes(event: CalendarEvent, new_start, new_end, new_location) -> list[str]:
    """Retorna lista de strings descrevendo o que mudou (data/hora/local)."""
    changes = []

    old_start = _dt_naive(event.start_at)
    chk_start = _dt_naive(new_start)
    if old_start != chk_start and old_start is not None:
        old_str = event.start_at.strftime("%d/%m/%Y %H:%M") if event.start_at else "—"
        new_str = new_start.strftime("%d/%m/%Y %H:%M") if new_start else "—"
        changes.append(f"Data/hora: {old_str} → {new_str}")

    old_end = _dt_naive(event.end_at)
    chk_end = _dt_naive(new_end)
    if old_end != chk_end and old_end is not None and chk_start == old_start:
        # só reporta fim se o início não mudou (evita duplicar)
        old_str = event.end_at.strftime("%H:%M") if event.end_at else "—"
        new_str = new_end.strftime("%H:%M") if new_end else "—"
        changes.append(f"Horário de término: {old_str} → {new_str}")

    old_loc = (event.location or "").strip()
    new_loc = (new_location or "").strip()
    if old_loc != new_loc and old_loc:
        changes.append(f"Local: {old_loc or '—'} → {new_loc or '—'}")

    return changes


# _notify_accepted_roles / _notify_ensaio_team → movidos para app/calendar/event_ops.py (feature 149),
# reimportados com alias no topo deste módulo (dependência unidirecional routes → event_ops).


def _sinalizar_divergencia_virtual(event, item: dict) -> None:
    """Registra que um evento de venda virtual foi mexido direto no Google (FR-029b).

    Só sinaliza — nada é propagado para o pedido. Um pedido pago não pode ser desfeito porque
    alguém arrastou o evento no calendário; o que a equipe precisa é **saber** que aconteceu.

    Idempotente na prática: só registra quando há divergência real de título ou horário, para a
    sincronização (que roda a cada 10 min) não encher os logs.
    """
    titulo_google = item.get("summary") or ""
    inicio_google, _ = parse_event_datetime(item)

    mudou_titulo = titulo_google and titulo_google != event.title
    mudou_horario = inicio_google is not None and inicio_google != event.start_at
    if not (mudou_titulo or mudou_horario):
        return

    detalhes = []
    if mudou_titulo:
        detalhes.append(f"título no Google: {titulo_google!r} (sistema: {event.title!r})")
    if mudou_horario:
        detalhes.append(f"horário no Google: {inicio_google} (sistema: {event.start_at})")

    _log_sync(
        "virtual_divergente", event,
        details="Evento de venda virtual alterado no Google — mudança NÃO aplicada. "
                + "; ".join(detalhes),
    )


def _is_virtual_event(event) -> bool:
    """True se o evento nasceu de uma venda da Loja de Interações Virtuais (feature 205).

    Esses eventos são criados pela plataforma **e** vivem no Google (é de lá que sai a sala do
    Meet), então a sincronização os encontra e trataria como qualquer outro. Não pode: a venda é a
    fonte de verdade deles. Deixar a sincronização reescrevê-los corromperia horário, título ou
    vínculo de um evento **já pago** (FR-029a).
    """
    from app.constants import EVENT_TYPE_VIRTUAL

    return event is not None and event.event_type == EVENT_TYPE_VIRTUAL


def _is_manto_task_item(item: dict) -> bool:
    """True se o item do Google é um compromisso interno da plataforma, não um evento de show.

    Hoje só a oficina de figurino cria desses (feature 225): o prazo de uma peça, de dia inteiro,
    com a pessoa responsável convidada. Ele vive no mesmo calendário dos shows — é o único que a
    conta conectada tem — e por isso a sincronização o encontraria e o importaria como se fosse
    uma venda, criando um evento fantasma na agenda, no funil e na DRE.

    A marca é `extendedProperties.private.manto_kind`, escrita por
    `calendar.service.upsert_task_event`. Não usamos prefixo no título porque título é editável
    por qualquer pessoa dentro do Google — e uma renomeação inocente traria o fantasma de volta.
    """
    private = (item.get("extendedProperties") or {}).get("private") or {}
    return bool(private.get(GCAL_KIND_KEY))


def _eh_evento_da_loja(item: dict) -> bool:
    """True se o item do Google foi criado pela loja virtual (feature 310, R11).

    A venda virtual cria o evento no Google com ``extendedProperties.private.manto_virtual_nsu``.
    Se a gravação local falhar (disputa, deploy no meio), o evento existe só no Google — e sem
    esta marca a sincronização o importaria como evento comum, com venda, funil e DRE.
    """
    private = (item.get("extendedProperties") or {}).get("private") or {}
    return bool(private.get("manto_virtual_nsu"))


def sync_events(items: list[dict]) -> None:
    for item in items:
        google_id = item.get("id")
        if not google_id:
            continue

        # Corrida com a criação pela plataforma (feature 254): o fluxo de criar evento insere no
        # Google PRIMEIRO e só depois commita a linha local. Um sync que rode nesse intervalo não
        # encontra a linha (transação alheia, invisível), importa o evento recém-nascido e commita
        # — e o commit da criação estoura a unicidade de `google_event_id` com um 500 para quem
        # está criando. Evento do Google com menos de 5 minutos de vida e ainda sem linha local
        # fica para o ciclo seguinte; quem cria direto no Google espera um ciclo, quem cria pela
        # plataforma nunca mais perde o evento no meio.
        created_raw = item.get("created")
        if created_raw:
            try:
                created_at = datetime.fromisoformat(created_raw.replace("Z", "+00:00"))
            except ValueError:
                created_at = None
            if created_at is not None:
                age = datetime.now(tz=created_at.tzinfo) - created_at
                if age < timedelta(minutes=5) and not (
                    CalendarEvent.query.filter_by(google_event_id=google_id).first()
                ):
                    continue

        # Compromisso interno (prazo de figurino): a plataforma criou, a plataforma é dona, e ele
        # nunca vira CalendarEvent. Ver `_is_manto_task_item`.
        if _is_manto_task_item(item):
            continue

        # Evento de venda virtual: a sincronização não encosta nele em nenhum caminho —
        # nem para criar, nem para atualizar (FR-029a). Edição feita direto no Google é
        # sinalizada, nunca propagada para o pedido (FR-029b).
        existente = CalendarEvent.query.filter_by(google_event_id=google_id).first()
        if _is_virtual_event(existente):
            _sinalizar_divergencia_virtual(existente, item)
            continue
        # Marca da loja SEM evento local (a gravação local falhou): nunca importar — viraria
        # evento comum, com venda, funil e DRE (feature 310). Vem depois do sinal acima para não
        # calar a divergência dos eventos da loja que existem aqui.
        if _eh_evento_da_loja(item):
            continue

        # Evento cancelado é intocável pelo sync (feature 224): se alguém recriar a linha no
        # Google com o mesmo id, atualizá-lo aqui ressuscitaria uma venda cancelada — com a
        # devolução já registrada — de volta para as métricas.
        if existente is not None and existente.is_cancelled:
            continue

        title = item.get("summary") or "Sem título"
        # Blindagem contra edição manual do título direto no Google (feature 239, decisão 6):
        # segmentos de equipe reservados (Coordenador/Técnico de Som/Maquiador) nunca chegam a
        # virar event.title nem a alimentar parse_characters/reconciliação de roles abaixo.
        title = _strip_reserved_title_segments(title)
        description = item.get("description")
        location = item.get("location")
        start_at, end_at = parse_event_datetime(item)

        event_type = parse_event_type(title)
        if title.startswith("🟧 ENSAIO"):
            event_type = "ENSAIO"

        # needs_rehearsal: automático para SHOW, ou via tag na descrição
        desc_lower = (description or "").lower()
        is_show = event_type == "SHOW"
        gc_needs_rehearsal = is_show or "#ensaio" in desc_lower or "precisa de ensaio" in desc_lower

        event = CalendarEvent.query.filter_by(google_event_id=google_id).first()
        if not event:
            event = CalendarEvent(
                google_event_id=google_id,
                google_html_link=item.get("htmlLink"),
                title=title,
                description=description,
                location=location,
                start_at=start_at,
                end_at=end_at,
                event_type=event_type,
                needs_rehearsal=gc_needs_rehearsal,
            )
            db.session.add(event)
            db.session.flush()
            db.session.add(
                EventLog(
                    event_id=event.id,
                    actor_name="Sistema",
                    actor_role="Sistema",
                    message="Evento criado",
                    created_at=datetime.now(tz=ZoneInfo("America/Sao_Paulo")),
                )
            )
            _log_sync("google_created", event)
            if not title.startswith("🟧 ENSAIO"):
                _ensure_coordinator(event.id)
                if event_type == "SHOW":
                    _ensure_sound_technician(event.id)
            if gc_needs_rehearsal:
                _notify_ensaio_team(event)
            # Determina se é fora de SP via CEP (ViaCEP) ou string
            event.is_outside_sp = _lookup_sp_status(location)
            # Auto-estima distância via Google Maps se fora de SP
            if event.is_outside_sp:
                settings = SiteSetting.query.get(1)
                _fetch_travel_data(event, settings)
        else:
            # Detecta mudanças relevantes (data, hora, local) antes de sobrescrever
            _changes = _detect_changes(event, start_at, end_at, location)
            old_needs_rehearsal = event.needs_rehearsal
            old_location = event.location
            old_title = event.title
            old_start_at = event.start_at

            event.title = title
            event.description = description
            event.location = location
            event.start_at = start_at
            event.end_at = end_at
            # O tipo vem do prefixo do título, então só é reimposto quando o título do Google
            # REALMENTE mudou em relação ao guardado (feature 239). Antes ele era reescrito em
            # toda rodada: quem trocava o tipo no Manto via o SHOW voltar sozinho no próximo
            # sync — junto com "precisa ensaio" e a vaga de som — porque a Agenda ainda não
            # tinha recebido o título novo (ou a escrita no Google falhou).
            titulo_mudou = (title or "").strip() != (old_title or "").strip()
            old_event_type = event.event_type
            if titulo_mudou:
                event.event_type = event_type
            tipo_efetivo = event.event_type
            event.google_html_link = item.get("htmlLink") or event.google_html_link
            # parent_event_id NÃO é sobrescrito — gerenciado pela plataforma
            precisa_ensaio_google = (
                tipo_efetivo == "SHOW"
                or "#ensaio" in desc_lower
                or "precisa de ensaio" in desc_lower
            )
            if precisa_ensaio_google and not old_needs_rehearsal:
                event.needs_rehearsal = True
                _notify_ensaio_team(event)

            # Reavalia se é fora de SP quando o endereço mudou. Feature 273: orçamento vinculado
            # com "fora de São Paulo" marcado decide antes do endereço — e a quilometragem vendida
            # não é zerada por um retoque no Google Agenda.
            location_changed = (location or "").strip() != (old_location or "").strip()
            orc_fora_sp = False
            if event.orcamento_history_id and (location_changed or event.is_outside_sp is None):
                from app.calendar.orcamento_evento_ops import aplicar_fora_sp_do_orcamento

                orc_fora_sp = aplicar_fora_sp_do_orcamento(
                    event, OrcamentoHistory.query.get(event.orcamento_history_id)
                )
            if not orc_fora_sp and (location_changed or event.is_outside_sp is None):
                event.is_outside_sp = _lookup_sp_status(location)

            if orc_fora_sp:
                if not event.travel_distance_km:
                    _fetch_travel_data(event, SiteSetting.query.get(1))
            elif event.is_outside_sp and (location_changed or not event.travel_distance_km):
                settings = SiteSetting.query.get(1)
                _fetch_travel_data(event, settings)
            elif not event.is_outside_sp:
                event.travel_distance_km = None

            # Notifica talentos confirmados sobre mudanças
            if _changes:
                _notify_accepted_roles(event, _changes)
                _log_sync("google_updated", event, details="; ".join(_changes))

            # Feature 375: horário mudado direto no Google Agenda — o limite de cachê das vagas de
            # evento vendido sem horário informado acompanha o início real (mesma regra da plataforma).
            from app.calendar.event_ops import ajustar_tetos_pelo_horario

            ajustar_tetos_pelo_horario(
                event, old_start_at, actor_name="Sistema", actor_role="Sistema"
            )

            # Garante técnico de som para eventos SHOW existentes (idempotente). Usa o tipo
            # EFETIVO (o que ficou gravado), não o lido do título: senão a vaga voltaria a ser
            # recriada no evento que acabou de deixar de ser SHOW.
            if tipo_efetivo == "SHOW":
                _ensure_sound_technician(event.id)

            # Feature 339 (FR-018/030): o que SAIU do título mexe nas vagas — também em evento
            # criado pela plataforma, que até aqui nunca tinha as vagas reconciliadas (caso 1423) —
            # e os ensaios futuros recebem o título novo. Roda ANTES do `continue` da plataforma.
            if titulo_mudou and not title.startswith("🟧 ENSAIO"):
                _reconciliar_titulo_no_sync(event, old_title, title, old_event_type)

        # Eventos criados pela plataforma: atualiza metadados mas preserva roles
        if event.source == "platform":
            db.session.commit()
            continue

        if title.startswith("🟧 ENSAIO"):
            for role in list(event.roles):
                db.session.delete(role)
            db.session.commit()
            continue

        characters = parse_characters(title)
        # Only sync character roles — never touch extra roles (Coordenador, Maquiador, etc.)
        existing = {r.character_name: r for r in event.roles if r.role_type != "extra"}

        # Mapa normalizado: nome sem prefixo → (nome_atual, role)
        # Permite renomear roles antigos que ainda têm o prefixo, preservando casting/figurino
        existing_norm: dict[str, tuple[str, object]] = {}
        for name, role in existing.items():
            norm = strip_role_prefix(name)
            existing_norm[norm] = (name, role)

        # Feature 393: a vaga criada pelo sistema guarda o nome como foi digitado ("Fanti"), mas o
        # título recebe o nome em maiúsculas ("FANTI", `titulo_ops.acrescentar_personagem`). A
        # comparação exata não achava a vaga e criava uma vaga vazia "FANTI" a cada rodada; o
        # Casting removia e ela voltava (evento 1407). Daí a comparação pela mesma chave do
        # `titulo_ops` (sem prefixo, sem acento, sem caixa).
        from app.calendar.titulo_ops import chave_do_nome

        chaves_existentes = {chave_do_nome(name) for name in existing}
        chaves_do_titulo = {chave_do_nome(c) for c in characters}

        # Apaga roles que não existem mais (mesmo após normalização)
        for name, role in list(existing.items()):
            nome_limpo = strip_role_prefix(name)
            if nome_limpo in characters or chave_do_nome(name) in chaves_do_titulo:
                continue
            # Equipe (Coordenador/Técnico de Som/Maquiador) nunca é personagem (feature 239,
            # decisão 6): esses nomes saem do título pela denylist, não porque alguém tirou a
            # pessoa do evento. Migrar para "extra" preserva a escalação e tira o role desta
            # reconciliação para sempre — e NENHUM e-mail de remoção é enviado, porque remoção
            # nenhuma aconteceu.
            if _is_reserved_title_name(nome_limpo):
                role.role_type = "extra"
                _log_sync(
                    "role_reservado_migrado",
                    event,
                    details=f"{role.character_name}: character → extra (nome de equipe)",
                )
                continue
            # Feature 339 (FR-023, confirmado pelo dono no clarify de 09/11): vaga com artista
            # escalado NUNCA sai pelo sync — antes saía, com e-mail de remoção, sem ninguém do
            # Casting decidir. Quem a marca e avisa é `_reconciliar_titulo_no_sync` (acima); aqui
            # só sai a vaga vazia.
            if role.talent_id:
                continue
            db.session.delete(role)

        # Cria novos ou renomeia roles com prefixo antigo
        for char in characters:
            if char in existing:
                # já existe com o nome correto, nada a fazer
                pass
            elif char in existing_norm:
                # existe mas com prefixo antigo → renomeia preservando assignment
                _, role = existing_norm[char]
                role.character_name = char
            elif chave_do_nome(char) in chaves_existentes:
                # Feature 393: a vaga já existe, só com outra caixa ou acento. O nome dela fica
                # como está: a escala, o cachê e o pagamento não mudam por causa do sync.
                pass
            else:
                db.session.add(EventRole(event_id=event.id, character_name=char))

    db.session.commit()
    _mark_talents_worked()


def _reconciliar_titulo_no_sync(
    event: CalendarEvent, old_title: str | None, title: str, old_event_type: str | None = None
) -> None:
    """Feature 339: título mudou no Google → vagas (o que saiu) e ensaios futuros (o título novo).

    E, se o prefixo trocou o tipo entrando ou saindo de SHOW (converge, T044), o teto é recalculado e
    Casting, Ensaio e Superadmin são avisados — a troca feita direto no Google Agenda era o mesmo
    silêncio do pedido. A parte destrutiva da saída de SHOW (cancelar ensaios, tirar as vagas de som)
    continua só na troca pela plataforma, como antes.

    Comita e só então empurra o título dos ensaios ao Google (`docs/00` §6 item 25). Uma falha aqui
    não pode derrubar a rodada: o SAVEPOINT desfaz só esta parte — um `rollback()` levaria junto o
    que os eventos vindos do Google já gravaram nesta rodada e ainda não foi comitado.
    """
    from app.calendar import titulo_ops
    from app.calendar.event_ops import avisar_troca_de_tipo_do_google
    from app.constants import now_sp

    agora = now_sp()
    try:
        with db.session.begin_nested():
            titulo_ops.reconciliar_vagas_pelo_titulo(
                event, old_title, title,
                autor_id=None, autor_nome="Sistema", autor_papel="Sistema", agora=agora,
            )
            avisar_troca_de_tipo_do_google(event, old_event_type, event.event_type)
            ensaios = titulo_ops.propagar_titulo_aos_ensaios(event, agora=agora)
    except Exception as exc:  # noqa: BLE001 — um evento não pode parar o sync dos demais
        current_app.logger.warning(
            "339: reconciliação do título do evento %s falhou no sync: %s", event.id, exc
        )
        return
    db.session.commit()
    if ensaios:
        titulo_ops.empurrar_titulos_ao_google(ensaios, autor_nome="Sistema", agora=agora)


def ids_de_quem_trabalhou():
    """A régua de "realizou um evento" (feature 115): a consulta dos ids, sem gravar nada.

    "Realizou" = teve talento atribuído a um cargo, em evento que não é Ensaio nem cancelado
    (feature 312: o show que não aconteceu não conta), com convite não recusado, e cuja data já
    passou. Separada de `_mark_talents_worked` para ser conferida sem ligar o selo de ninguém.
    """
    now = datetime.utcnow()
    return (
        db.session.query(EventRole.talent_id)
        .join(CalendarEvent, EventRole.event_id == CalendarEvent.id)
        .filter(
            EventRole.talent_id.isnot(None),
            db.or_(EventRole.invite_status.is_(None), EventRole.invite_status != "rejected"),
            CalendarEvent.event_type != "ENSAIO",
            CalendarEvent.cancelled_at.is_(None),
            db.func.coalesce(CalendarEvent.end_at, CalendarEvent.start_at) < now,
        )
        .distinct()
    )


def _mark_talents_worked() -> None:
    """Liga "já trabalhou com a Manto" para talentos que realizaram um evento (feature 115).

    A régua é `ids_de_quem_trabalhou`. Roda a cada sincronização da agenda (mesma função usada
    pelo botão "Sincronizar agora", pela thread automática e pelo sync de um evento). Só LIGA o
    campo — nunca desliga uma marcação existente (FR-002).
    """
    Talent.query.filter(
        Talent.id.in_(ids_de_quem_trabalhou()),
        Talent.worked_before.isnot(True),
    ).update({"worked_before": True}, synchronize_session=False)
    db.session.commit()


# ─── LOGÍSTICA / ESTIMATIVA DE VIAGEM ────────────────────────────────────────

_SP_CITY_TERMS = ("sao paulo", "são paulo")

_CEP_RE = re.compile(r'\b(\d{5})-?(\d{3})\b')


def _lookup_sp_status(location: str) -> bool | None:
    """Determina se o endereço é fora da cidade de São Paulo.

    Tenta lookup via ViaCEP se encontrar um CEP no endereço.
    Fallback: checagem por string.
    Retorna True=fora de SP | False=dentro de SP | None=desconhecido.
    """
    if not location:
        return None

    m = _CEP_RE.search(location)
    if m:
        cep = m.group(1) + m.group(2)
        import json as _json
        try:
            url = f"https://viacep.com.br/ws/{cep}/json/"
            with urllib.request.urlopen(url, timeout=5) as resp:
                data = _json.loads(resp.read())
            if "erro" not in data:
                city = data.get("localidade", "").strip().lower()
                uf   = data.get("uf", "").strip().upper()
                is_sp = city in ("são paulo", "sao paulo") and uf == "SP"
                return not is_sp
        except Exception as exc:  # noqa: BLE001 — resposta externa inesperada; cai no fallback de string
            current_app.logger.warning("[transporte] geocode fora de SP falhou, usando fallback: %s", exc)

    # Sem CEP (o caso de quase todo endereço de festa): pergunta ao Geocoding do Google qual é o
    # município (hotfix 239b). Antes daqui a resposta era "desconhecido" para "Buffet X - Alphaville"
    # ou "Fazenda Y, Porto Feliz", e o carrinho de transporte simplesmente não aparecia.
    from app import maps

    cidade, uf = maps.cidade_do_endereco(location)
    if cidade:
        return not (cidade.strip().lower() in _SP_CITY_TERMS and (uf or "SP").strip().upper() == "SP")

    # Fallback: se "São Paulo" está explicitamente no endereço, é dentro da cidade
    loc_lower = location.lower()
    if any(term in loc_lower for term in _SP_CITY_TERMS):
        return False
    # Sem CEP, sem Geocoding e sem "São Paulo" no endereço: desconhecido
    return None


def _fetch_travel_data(event: CalendarEvent, settings) -> dict:
    """Chama o Google Maps Distance Matrix e salva travel_time_minutes + travel_distance_km no evento.

    Retorna o dict com os dados ou {} em caso de falha/sem API key.
    """
    import json as _json
    import urllib.request

    if not event.location:
        return {}

    origin = (settings.manto_address if settings and settings.manto_address
              else "R. Olga Camelini, 147 - São João Climaco, São Paulo - SP")
    import os
    api_key = (settings.google_maps_api_key if settings else None) or os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        return {}

    url = (
        "https://maps.googleapis.com/maps/api/distancematrix/json"
        f"?origins={urllib.parse.quote(origin)}"
        f"&destinations={urllib.parse.quote(event.location)}"
        f"&language=pt-BR&key={api_key}"
    )
    try:
        with urllib.request.urlopen(url, timeout=8) as resp:
            data = _json.loads(resp.read())
        element = data["rows"][0]["elements"][0]
        if element["status"] != "OK":
            return {}

        duration_min = element["duration"]["value"] // 60
        distance_km  = element["distance"]["value"] / 1000.0

        event.travel_time_minutes = duration_min
        event.travel_distance_km  = distance_km
        return {
            "duration_text":  element["duration"]["text"],
            "distance_text":  element["distance"]["text"],
            "duration_minutes": duration_min,
            "distance_km":    distance_km,
        }
    except Exception as exc:  # noqa: BLE001 — cálculo de rota é opcional; segue sem estimativa
        current_app.logger.warning("[transporte] cálculo de rota falhou: %s", exc)
        return {}


# ─── ENSAIOS ──────────────────────────────────────────────────────────────────

@calendar_bp.route("/events/<int:event_id>/create-ensaio", methods=["POST"])
@login_required
def create_ensaio(event_id: int):
    event = CalendarEvent.query.get_or_404(event_id)

    if not any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles):
        abort(403)

    recusa = _recusa_jinja_do_cancelado(event)
    if recusa is not None:
        return recusa
    date_str      = request.form.get("ensaio_date", "").strip()
    start_str     = request.form.get("ensaio_start", "").strip()
    end_str       = request.form.get("ensaio_end", "").strip()
    desc          = request.form.get("ensaio_desc", "").strip()
    location_type = request.form.get("ensaio_location_type", "manto")
    custom_loc    = request.form.get("ensaio_location", "").strip()
    redirect_to   = request.form.get("redirect_to", "event")

    # Destino pós-ação (sucesso ou erro): home (quando veio da home) ou página do show.
    back = url_for("home") if redirect_to == "home" else url_for("calendar.event_detail", event_id=event_id)

    if location_type == "outro" and custom_loc:
        ensaio_loc = custom_loc
    else:
        _s = SiteSetting.query.get(1)
        ensaio_loc = (_s.manto_address or "") if _s else ""

    errors = []
    d = None
    try:
        d = date.fromisoformat(date_str)
    except ValueError:
        errors.append("Data inválida.")

    st = et = None
    if d:
        try:
            st, et = _build_start_end(d, start_str, end_str)
        except ValueError:
            errors.append("Horário inválido (use HH:MM).")

    if st and et and et == st:
        errors.append("Horário de fim deve ser diferente do início.")

    if errors:
        flash(" ".join(errors), "error")
        return redirect(back)

    title = f"🟧 ENSAIO — {event.title}"
    try:
        created = insert_event(CALENDAR_ID, title, st, et, description=desc, location=ensaio_loc)
        ensaio_ev = CalendarEvent(
            google_event_id=created["id"],
            title=title,
            description=desc or None,
            location=ensaio_loc or None,
            start_at=st,
            end_at=et,
            event_type="ENSAIO",
            parent_event_id=event.id,
        )
        db.session.add(ensaio_ev)
        db.session.commit()
        flash(f'Ensaio criado com sucesso para {d.strftime("%d/%m/%Y")}!', "success")
    except RuntimeError as exc:
        flash(str(exc), "error")

    return redirect(back)


@calendar_bp.route("/events/<int:ensaio_id>/edit-ensaio", methods=["POST"])
@login_required
def edit_ensaio(ensaio_id: int):
    """Edita data/hora/descrição de um evento de ensaio já criado."""
    ensaio = CalendarEvent.query.get_or_404(ensaio_id)

    if not any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles):
        abort(403)

    if ensaio.event_type != "ENSAIO":
        abort(400)

    recusa = _recusa_jinja_do_cancelado(ensaio)
    if recusa is not None:
        return recusa
    date_str    = request.form.get("ensaio_date", "").strip()
    start_str   = request.form.get("ensaio_start", "").strip()
    end_str     = request.form.get("ensaio_end", "").strip()
    desc        = request.form.get("ensaio_desc", "").strip()
    new_loc     = request.form.get("ensaio_location", "").strip()
    redirect_to = request.form.get("redirect_to", "home")

    errors = []
    d = None
    try:
        d = date.fromisoformat(date_str)
    except ValueError:
        errors.append("Data inválida.")

    st = et = None
    if d:
        try:
            st, et = _build_start_end(d, start_str, end_str)
        except ValueError:
            errors.append("Horário inválido (use HH:MM).")

    if st and et and et == st:
        errors.append("Horário de fim deve ser diferente do início.")

    if errors:
        flash(" ".join(errors), "error")
    else:
        ensaio.start_at    = st
        ensaio.end_at      = et
        ensaio.description = desc or None
        if new_loc:
            ensaio.location = new_loc
        db.session.commit()

        if ensaio.google_event_id:
            try:
                update_event(
                    CALENDAR_ID,
                    ensaio.google_event_id,
                    ensaio.title,
                    st,
                    et,
                    description=desc,
                    location=ensaio.location or "",
                )
            except RuntimeError as exc:
                flash(f"Salvo no banco, mas erro ao atualizar Google Calendar: {exc}", "warning")

        flash("Ensaio atualizado com sucesso!", "success")

    if redirect_to == "ensaio":
        return redirect(url_for("calendar.event_detail", event_id=ensaio.id))
    if redirect_to == "event" and ensaio.parent_event_id:
        return redirect(url_for("calendar.event_detail", event_id=ensaio.parent_event_id))
    return redirect(url_for("home"))


@calendar_bp.route("/events/<int:ensaio_id>/delete-ensaio", methods=["POST"])
@login_required
def delete_ensaio(ensaio_id: int):
    """Cancela (exclui) um ensaio sem afetar o evento pai."""
    ensaio = CalendarEvent.query.get_or_404(ensaio_id)

    if ensaio.event_type != "ENSAIO":
        abort(400)

    if not any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles):
        abort(403)

    parent_id = ensaio.parent_event_id

    recusa = _recusa_jinja_do_cancelado(ensaio)
    if recusa is not None:
        return recusa
    if ensaio.google_event_id:
        try:
            delete_event(CALENDAR_ID, ensaio.google_event_id)
        except Exception as exc:  # noqa: BLE001 — qualquer falha do Google não pode travar a exclusão local
            current_app.logger.exception(
                "Falha ao remover ensaio %s do Google Agenda", ensaio.id)
            flash(f"Salvo no banco, mas erro ao remover do Google Calendar: {exc}", "warning")

    # Feature 122: EventLog/EventContract/EventPayment/EventRating não têm cascade
    # automático — sem esta limpeza, o delete abaixo falha por violação de chave
    # estrangeira sempre que o ensaio tiver histórico de ações registrado.
    _clear_event_side_tables(ensaio.id)
    db.session.delete(ensaio)
    db.session.commit()

    flash("Ensaio cancelado com sucesso.", "success")
    if parent_id:
        return redirect(url_for("calendar.event_detail", event_id=parent_id))
    return redirect(url_for("home"))


@calendar_bp.route("/events/<int:ensaio_id>/link-parent", methods=["POST"])
@login_required
def link_ensaio_parent(ensaio_id: int):
    """Vincula um ensaio existente a um evento pai (show) — feature 063."""
    ensaio = CalendarEvent.query.get_or_404(ensaio_id)

    if ensaio.event_type != "ENSAIO":
        abort(400)
    if not any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles):
        abort(403)
    recusa = _recusa_jinja_do_cancelado(ensaio)  # converge (312): o ensaio cancelado é só consulta
    if recusa is not None:
        return recusa

    raw = request.form.get("parent_event_id", "").strip()
    if not raw.isdigit():
        flash("Selecione um show para vincular o ensaio.", "error")
        return redirect(url_for("calendar.event_detail", event_id=ensaio.id))

    parent = CalendarEvent.query.get(int(raw))
    if parent is None or parent.event_type == "ENSAIO" or parent.id == ensaio.id:
        flash("Show inválido para vínculo.", "error")
        return redirect(url_for("calendar.event_detail", event_id=ensaio.id))
    if parent.is_cancelled:  # feature 312 (Q2): o gêmeo de `link_ensaio_to_show`
        from app.calendar.event_ops import ENSAIO_VINCULO_CANCELADO

        flash(ENSAIO_VINCULO_CANCELADO, "error")
        return redirect(url_for("calendar.event_detail", event_id=ensaio.id))

    ensaio.parent_event_id = parent.id
    db.session.add(EventLog(
        event_id=ensaio.id,
        actor_name=current_user.name,
        actor_role="Ensaio",
        message=f"Vinculou o ensaio ao show: {parent.title}",
    ))
    db.session.commit()
    flash(f'Ensaio vinculado a "{parent.title}".', "success")
    return redirect(url_for("calendar.event_detail", event_id=ensaio.id))


# ─── CRIAR EVENTO (COMERCIAL) ─────────────────────────────────────────────────

# Rótulo do subtipo de ator na explicação do teto (feature 239); subtipo novo cai no fallback.
ATOR_SUBTIPO_LABELS = {
    "cara_limpa": "Ator cara-limpa",
    "boneco": "Boneco",
    "cantor": "Cantor",
}

def _perfil_do_performer(p: dict) -> str | None:
    """O que o orçamento vendeu neste personagem, para o casting ler (feature 322).

    Mesmos ingredientes da `descricao` da conta do teto (`_compute_performer_caches`), sem valor e
    sem a faixa de Natal — o casting precisa saber QUEM procurar (quem canta, quem dança, quem
    aguenta um boneco grande), não quanto se cobrou. Especial sai com a grafia da tabela de preços
    ("Boneco Grande Especial", "Homem-Aranha").

    Só entra o que as flags da vaga NÃO guardam — o tipo e o "show". "Cantor" e "com maquiagem" vêm de
    `is_singer`/`needs_makeup` na leitura (`agenda_read._perfil_da_vaga`): gravados aqui, ficariam
    congelados e o card desmentiria o 💄 depois que o superadmin mudasse a maquiagem (converge da 322).

    Args:
        p: Um performer do `form_snapshot["performers"]`.

    Returns:
        "Tipo" ou "Tipo · show", ou `None` quando o tipo não é um dos que a calculadora conhece.
    """
    ptype = p.get("type", "")
    show = bool(p.get("show", False))
    marcas: list[str] = []
    if ptype == "ator":
        subtipo = p.get("subtipo", "cara_limpa")
        tipo = ATOR_SUBTIPO_LABELS.get(subtipo, f"Ator {subtipo.replace('_', ' ')}")
        if show:
            marcas.append("show")
    elif ptype == "cantor":
        tipo = "Cantor"
        marcas.append("show")
    elif ptype == "especial":
        tipo = (p.get("personagem") or "").strip() or "Especial"
        # Mesma precedência da conta do teto: o especial que canta já é show (o "cantor" vem da flag).
        if p.get("cantor") or show:
            marcas.append("show")
    else:
        return None
    return SEPARADOR_PERFIL.join([tipo, *marcas])


def _fmt_valor_nota(valor: float) -> str:
    """Formata um valor em reais para a explicação do teto do cachê.

    Args:
        valor: Valor em reais.

    Returns:
        O valor em pt-BR (``"R$ 1.234"``, ``"R$ 66,67"``), sem centavos quando eles são zero.
    """
    if abs(valor - round(valor)) < 0.005:
        return "R$ " + f"{round(valor):,}".replace(",", ".")
    inteiro, centavos = f"{valor:,.2f}".split(".")
    return "R$ " + inteiro.replace(",", ".") + "," + centavos


def _montar_cap_note(
    descricao: str,
    base_rotulo: str,
    base_valor: float,
    adicionais: list[tuple[str, float]],
    total: float,
) -> str:
    """Monta a explicação do teto de um papel, com a conta EM VALORES (feature 239).

    Args:
        descricao: Tipo/subtipo do papel ("Ator cara-limpa (show)", "Coordenador"…).
        base_rotulo: Rótulo da parcela-base já com a régua de duração aplicada
            ("base 2h", "base 4h ÷ 4 × 6h").
        base_valor: Valor da parcela-base.
        adicionais: Pares ``(rótulo, valor)`` dos adicionais; os zerados são omitidos.
        total: O teto final — o mesmo número gravado em ``EventRole.cache_cap``.

    Returns:
        Ex.: ``"Ator cara-limpa: base 2h R$ 300 + noturno R$ 50 + fora-SP R$ 67 = R$ 417"``.
        Sem adicionais e com total igual à base, o ``"= total"`` redundante é omitido. O total
        pode diferir da soma exibida em centavos: o teto é arredondado, a conta não.
    """
    partes = [f"{base_rotulo} {_fmt_valor_nota(base_valor)}"]
    partes += [
        f"{rotulo} {_fmt_valor_nota(valor)}"
        for rotulo, valor in adicionais
        if round(valor, 2)
    ]
    conta = " + ".join(partes)
    if len(partes) == 1 and abs(total - base_valor) < 0.5:
        return f"{descricao}: {conta}"
    return f"{descricao}: {conta} = {_fmt_valor_nota(total)}"


def _compute_performer_caches(
    snapshot: dict,
    horas_extra: int | None = None,
    data_evento: str | None = None,
    inicio_evento: datetime | None = None,
) -> list[dict]:
    """Retorna lista de {label, cache_1h..cache_4h, cap_notes, needs_makeup, is_singer} para
    cada performer + coordenadores + técnico + maquiador do snapshot.

    Feature 307: a faixa de data especial (24 e 25/12 na tabela de preços) entra no teto pela data —
    ``data_evento`` (o dia em que o artista trabalha: criação e vínculo 273) ou, sem ela, a data do
    orçamento (prefill). Noel/Ajudante/Coordenador levam o cachê da faixa; os demais sobem ao piso.
    Sem isso o casting ficaria preso ao cachê normal (600) enquanto a venda já cobra o Natal.

    Inclui o acréscimo de "show customizado" (+R$50/artista) nos cachês de personagem quando
    aplicável — antes só entrava no total do orçamento, não no cachê individual (feature 172).

    Feature 236: com ``horas_extra`` > 4, cada papel de tabela ganha também ``cache_custom`` —
    a régua do dono para eventos além da tabela: **valor-base de 4h SEM adicionais ÷ 4 ×
    horas**, com os adicionais fixos somados por fora, sem escalar (delta de maquiagem,
    noturno, adicional fora-SP por pessoa e show customizado). Coordenador e técnico de som
    escalam como os demais; o maquiador não (custo por make, não por hora). Com
    ``horas_extra=None`` a saída é byte-a-byte a de sempre (paridade 1–4h).

    Feature 239: cada item traz também ``cap_notes`` — a mesma conta em TEXTO, uma nota por
    chave de cachê (``cache_1h``..``cache_4h`` e ``cache_custom``). É o que
    ``_create_roles_from_input`` grava em ``EventRole.cache_cap_note`` para o superadmin
    entender de onde saiu o teto, em vez de ver só um número que ninguém sabe explicar.

    Feature 375: ``inicio_evento`` é o início real do evento (`CalendarEvent.start_at`). Só é lido quando o
    orçamento tem a marca "Cliente não informou o horário": aí o noturno entra no teto pelo horário real,
    não pelo do orçamento (que está vazio). Sem a marca, a saída é a de sempre.
    """
    from app.orcamento import produtos as _produtos
    from app.orcamento import settings as _orc_cfg
    from app.orcamento.pricing import (
        cache_na_faixa,
        calcular_maquiador,
        compute_show_pricing,
        get_ator_prices,
        get_cantor_prices,
        get_coordenador_prices,
        get_especial_prices,
        get_tecnico_prices,
    )

    performers     = snapshot.get("performers", [])
    coordenador_qty = int(snapshot.get("coordenador_qty", 1) or 1)
    has_show, sosia_custom_add_per_artist = compute_show_pricing(
        performers, snapshot.get("show_sosia_tipo", "predefinido")
    )
    cfg_precos = _orc_cfg.load()
    faixa = _orc_cfg.faixa_especial(data_evento or snapshot.get("event_date") or "", cfg_precos)
    sufixo_faixa = f" · {faixa['rotulo']}" if faixa is not None else ""
    # Feature 309: produtos de tabela — as vagas vêm CONGELADAS no snapshot (o que foi vendido) e só o
    # valor do cachê vem da tabela na data; produto que sumiu da tabela vira vaga sem teto, nunca 0.
    # O coordenador do produto não pode nascer em dobro: a mesma regra de split da venda.
    produtos = _produtos.resolver_produtos(snapshot.get("produtos"), cfg_precos, tolerar_ausente=True)
    coordenador_qty, coord_formula, _coord_inclusos = _produtos.split_coordenadores(coordenador_qty, produtos)
    makes_produtos = _produtos.makes_dos_produtos(produtos)

    # Adicional noturno (+R$ 50 por performer/coordenador). Fonte única em `teto_ops`: pelo horário do
    # orçamento ou, quando a cliente não informou o horário (375), pelo início real do evento.
    from app.calendar.teto_ops import noturno_do_teto

    noturno_add = noturno_do_teto(snapshot, inicio_evento)

    # Adicional fora SP (parcela afsp = km×2 ÷ divisor, por pessoa)
    transport_add: float = 0.0
    if snapshot.get("fora_sp"):
        km_ida = float(snapshot.get("km_ida") or 0)
        if km_ida > 0:
            afsp_divisor = float(cfg_precos.get("transporte", {}).get("afsp_divisor", 3.0))
            transport_add = round(km_ida * 2 / afsp_divisor, 2)

    extra = int(horas_extra) if horas_extra and int(horas_extra) > 4 else None
    # Feature 391: horários separados — cada vaga com as horas que trabalha (personagem pelo turno; coordenador e
    # técnico pelo período), as mesmas nas quatro chaves; sem régua acima de 4h (o modo vai até 4h).
    from app.orcamento import turnos as _turnos

    turnos = _turnos.ler_do_snapshot(snapshot)
    if turnos is not None:
        extra = None

    def _achatar(item: dict, horas: int, rotulo: str) -> None:
        """As quatro chaves com o limite das ``horas`` da pessoa; a nota diz o horário dela."""
        valor, nota = item[f"cache_{horas}h"], item["cap_notes"][f"cache_{horas}h"]
        for h in (1, 2, 3, 4):
            item[f"cache_{h}h"] = valor
            item["cap_notes"][f"cache_{h}h"] = f"{nota} · {rotulo}"

    def _custom(base_4h: float, adicionais_fixos: float) -> int:
        """Régua >4h (feature 236): base de 4h ÷ 4 × horas + adicionais fixos, sem escalar."""
        return round(base_4h / 4 * extra + adicionais_fixos)

    # Vagas dos produtos PRIMEIRO (flat, pela tabela na data): a criação pareia personagens por posição
    # com o prefill, e os dois saem desta mesma função.
    result = _produtos.itens_do_teto(
        produtos, faixa, cfg_precos, transport_add=transport_add, noturno_add=noturno_add
    )
    num_makes_regular  = 0
    num_makes_especial = 0

    for p in performers:
        ptype      = p.get("type", "")
        show       = bool(p.get("show", False))
        makeup     = bool(p.get("makeup", False))
        makeup_tipo = p.get("makeup_tipo", "comum")
        cantor_flag = bool(p.get("cantor", False))
        nome       = p.get("nome", "").strip()
        is_singer  = False

        # `base_prices` = variante SEM maquiagem: é a base que escala na régua >4h; a diferença
        # para `prices` (o delta de make, hoje R$ 20) soma por fora como adicional fixo.
        marcas: list[str] = []
        if ptype == "ator":
            subtipo = p.get("subtipo", "cara_limpa")
            if subtipo == "cantor":
                prices = get_cantor_prices(show, makeup)
                base_prices = get_cantor_prices(show, makeup=False)
                label  = nome or "Cantor"
                is_singer = True
            else:
                prices = get_ator_prices(subtipo, show, makeup)
                base_prices = get_ator_prices(subtipo, show, makeup=False)
                label  = nome or ("Boneco" if subtipo == "boneco" else "Ator")
            descricao = ATOR_SUBTIPO_LABELS.get(subtipo, f"Ator {subtipo.replace('_', ' ')}")
            if show:
                marcas.append("show")
            if makeup:
                marcas.append("com maquiagem")
        elif ptype == "cantor":
            prices = get_cantor_prices(show=True, makeup=makeup)
            base_prices = get_cantor_prices(show=True, makeup=False)
            label  = nome or "Cantor"
            is_singer = True
            descricao = "Cantor"
            marcas.append("show")
            if makeup:
                marcas.append("com maquiagem")
        elif ptype == "especial":
            personagem = p.get("personagem", "")
            prices = get_especial_prices(personagem, show, cantor_flag, faixa=faixa)
            base_prices = prices
            label  = nome or personagem
            if cantor_flag:
                is_singer = True
            descricao = f"Especial {personagem}".strip()
            if cantor_flag:
                marcas.append("cantor")
            elif show:
                marcas.append("show")
        else:
            prices = (0, 0, 0, 0)
            base_prices = prices
            label  = nome or "Profissional"
            descricao = "Profissional"
        # Feature 307: a MESMA regra da venda (fonte única em pricing.cache_na_faixa) — sobrescrita
        # fica, o resto sobe ao piso — aplicada em `prices` e na base da régua >4h.
        prices, marca_faixa = cache_na_faixa(p, prices, faixa)
        base_prices, _ = cache_na_faixa(p, base_prices, faixa)
        descricao = f"{descricao}{sufixo_faixa}"
        if marca_faixa:
            marcas.append(marca_faixa)
        if marcas:
            descricao = f"{descricao} ({', '.join(marcas)})"

        if makeup:
            if makeup_tipo == "especial":
                num_makes_especial += 1
            else:
                num_makes_regular += 1

        item = {
            "label":       label,
            "cache_1h":    round(int(prices[0]) + noturno_add + transport_add + sosia_custom_add_per_artist),
            "cache_2h":    round(int(prices[1]) + noturno_add + transport_add + sosia_custom_add_per_artist),
            "cache_3h":    round(int(prices[2]) + noturno_add + transport_add + sosia_custom_add_per_artist),
            "cache_4h":    round(int(prices[3]) + noturno_add + transport_add + sosia_custom_add_per_artist),
            "needs_makeup": makeup,
            "is_singer":    is_singer,
            "role_type":   "character",
            "perfil":      _perfil_do_performer(p),
        }
        adicionais_papel = [
            ("noturno", float(noturno_add)),
            ("fora-SP", float(transport_add)),
            ("show customizado", float(sosia_custom_add_per_artist)),
        ]
        item["cap_notes"] = {
            f"cache_{h}h": _montar_cap_note(
                descricao,
                f"base {h}h",
                float(prices[h - 1]),
                adicionais_papel,
                float(item[f"cache_{h}h"]),
            )
            for h in (1, 2, 3, 4)
        }
        if extra:
            delta_make = int(prices[3]) - int(base_prices[3])
            item["cache_custom"] = _custom(
                int(base_prices[3]),
                delta_make + noturno_add + transport_add + sosia_custom_add_per_artist,
            )
            item["cap_notes"]["cache_custom"] = _montar_cap_note(
                descricao,
                f"base 4h ÷ 4 × {extra}h",
                float(base_prices[3]) / 4 * extra,
                [("maquiagem", float(delta_make)), *adicionais_papel],
                float(item["cache_custom"]),
            )
        if turnos is not None:
            indice = _turnos.indice_tolerante(p, turnos)
            if indice is not None:
                rotulo = turnos.rotulo_do(indice)
                _achatar(item, turnos.horas_do(indice), f"turno {rotulo}")
                # O Casting lê o perfil: o horário da vaga vai junto (o convite segue com o horário do evento).
                item["perfil"] = f"{item['perfil']} · {rotulo}" if item.get("perfil") else rotulo
        result.append(item)

    # Coordenadores — os dos produtos primeiro (pela tabela na data, sem show), depois os da fórmula.
    result.extend(_produtos.coordenadores_do_teto(
        produtos, faixa, cfg_precos, transport_add=transport_add, noturno_add=noturno_add
    ))
    coord_prices = get_coordenador_prices(has_show, coord_formula, faixa=faixa)
    per_coord    = [coord_prices[i] // max(coord_formula, 1) for i in range(4)]
    coord_desc = ("Coordenador (show)" if has_show else "Coordenador") + sufixo_faixa
    coord_adicionais = [("noturno", float(noturno_add)), ("fora-SP", float(transport_add))]
    for _ in range(coord_formula):
        item = {
            "label":       "Coordenador",
            "cache_1h":    round(int(per_coord[0]) + noturno_add + transport_add),
            "cache_2h":    round(int(per_coord[1]) + noturno_add + transport_add),
            "cache_3h":    round(int(per_coord[2]) + noturno_add + transport_add),
            "cache_4h":    round(int(per_coord[3]) + noturno_add + transport_add),
            "needs_makeup": False,
            "is_singer":    False,
            "role_type":   "extra",
        }
        item["cap_notes"] = {
            f"cache_{h}h": _montar_cap_note(
                coord_desc,
                f"base {h}h",
                float(per_coord[h - 1]),
                coord_adicionais,
                float(item[f"cache_{h}h"]),
            )
            for h in (1, 2, 3, 4)
        }
        if extra:
            item["cache_custom"] = _custom(int(per_coord[3]), noturno_add + transport_add)
            item["cap_notes"]["cache_custom"] = _montar_cap_note(
                coord_desc,
                f"base 4h ÷ 4 × {extra}h",
                float(per_coord[3]) / 4 * extra,
                coord_adicionais,
                float(item["cache_custom"]),
            )
        if turnos is not None:
            _achatar(item, turnos.periodo.horas, f"período {turnos.periodo.rotulo}")
        result.append(item)

    # Técnico de som (se houver show) — apenas regra do >500km afeta o técnico, não os adicionais por pessoa
    if has_show:
        tp = get_tecnico_prices()
        item = {
            "label":       "Técnico de Som",
            "cache_1h":    int(tp[0]),
            "cache_2h":    int(tp[1]),
            "cache_3h":    int(tp[2]),
            "cache_4h":    int(tp[3]),
            "needs_makeup": False,
            "is_singer":    False,
            "role_type":   "extra",
        }
        item["cap_notes"] = {
            f"cache_{h}h": _montar_cap_note(
                "Técnico de Som", f"base {h}h", float(tp[h - 1]), [], float(item[f"cache_{h}h"])
            )
            for h in (1, 2, 3, 4)
        }
        if extra:
            item["cache_custom"] = _custom(int(tp[3]), 0)
            item["cap_notes"]["cache_custom"] = _montar_cap_note(
                "Técnico de Som",
                f"base 4h ÷ 4 × {extra}h",
                float(tp[3]) / 4 * extra,
                [],
                float(item["cache_custom"]),
            )
        if turnos is not None:
            _achatar(item, turnos.periodo.horas, f"período {turnos.periodo.rotulo}")
        result.append(item)

    # Maquiador (se necessário) — UMA vaga por evento: as makes dos produtos (feature 309) somam às dos
    # avulsos na mesma tabela (2 Noéis = make_1 + make_2_adicional, não 2 × make_1).
    if num_makes_regular > 0 or num_makes_especial > 0 or makes_produtos > 0 or _produtos.tem_maquiador(produtos):
        num_makes_regular += makes_produtos
        mq_cost = calcular_maquiador(num_makes_regular, num_makes_especial)
        # Converge 309: a vaga Maquiador do produto sem nenhuma make contada vale ao menos a 1ª
        # maquiagem (nunca teto 0); um cachê FIXO digitado na vaga do produto é honrado (o maior).
        mq_fixo = _produtos.cache_fixo_maquiador(produtos)
        if mq_cost <= 0:
            mq_cost = mq_fixo or calcular_maquiador(1, 0)
        elif mq_fixo:
            mq_cost = max(mq_cost, mq_fixo)
        item = {
            "label":       "Maquiador",
            "cache_1h":    int(mq_cost),
            "cache_2h":    int(mq_cost),
            "cache_3h":    int(mq_cost),
            "cache_4h":    int(mq_cost),
            "needs_makeup": False,
            "is_singer":    False,
            "role_type":   "extra",
        }
        num_makes = num_makes_regular + num_makes_especial
        mq_rotulo = f"{num_makes} maquiagem" if num_makes == 1 else f"{num_makes} maquiagens"
        nota_mq = _montar_cap_note("Maquiador", mq_rotulo, float(mq_cost), [], float(mq_cost))
        item["cap_notes"] = {f"cache_{h}h": nota_mq for h in (1, 2, 3, 4)}
        if extra:
            # Maquiador cobra por make, não por hora — a régua não escala este papel.
            item["cache_custom"] = int(mq_cost)
            item["cap_notes"]["cache_custom"] = f"{nota_mq} (não escala com a duração)"
        result.append(item)

    return result


def _save_file_upload(
    file,
    upload_dir: str,
    subpath: str,
    *,
    allowed: frozenset[str] = ALLOWED_DOCUMENT_EXTENSIONS,
) -> str | None:
    """Salva um arquivo e retorna o path relativo a /uploads/, ou None.

    Args:
        file: o ``FileStorage`` recebido (ou None).
        upload_dir: diretório absoluto de destino.
        subpath: segmento do caminho público (``/uploads/<subpath>/<nome>``).
        allowed: allowlist de extensões. O padrão (documento) cobre contrato e comprovante;
            observação de evento passa `ALLOWED_IMAGE_EXTENSIONS`, porque o endpoint que a
            recebe não tem gate de papel — qualquer usuário logado sobe arquivo por ele.

    Returns:
        O caminho público, ou None se não houve arquivo, se ele excede 20 MB ou se a extensão
        está fora da allowlist (o arquivo é servido no mesmo origin das SPAs: extensão livre
        aqui é XSS armazenado).
    """
    if not file or not file.filename:
        return None
    if not is_allowed_extension(file.filename, allowed):
        return None
    file.stream.seek(0, 2)
    size = file.stream.tell()
    file.stream.seek(0)
    if size > 20 * 1024 * 1024:
        return None
    # Prefixo único: sem ele dois arquivos chamados "contrato.pdf" se sobrescreviam em silêncio.
    # O irmão `_save_bounded_upload` já resolvia isso desde a 153; aqui o conserto faltava.
    name = f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}_{secure_filename(file.filename)}"
    try:
        return save_file(file, subpath, name)
    except ImagemNaoConvertida:
        current_app.logger.warning("upload recusado: imagem ilegível em %s", subpath)
        return None


# ─── CRIAÇÃO DE EVENTO — núcleo compartilhado (feature 152) ──────────────────────
# Funções de módulo puras (sem `request`/`flash`/`current_user`), reusadas pelo wrapper Jinja
# (`create_event`, abaixo) e pelos endpoints JSON (`app/api/agenda_write.py`,
# `app/api/agenda_read.py`). Ficam em `routes.py` (não em módulo `ops` dedicado) porque reusam
# helpers já existentes aqui (`_build_start_end`, `_ensure_coordinator`,
# `_ensure_sound_technician`, `_lookup_sp_status`, `_fetch_travel_data`, `_talent_time_conflict`,
# `_compute_performer_caches`, `_parse_client_pairs`, `_primary_client_id`) que são usados por
# outras rotas — mover para um módulo novo exigiria tocar esses call sites fora de escopo (ver
# Complexity Tracking em specs/152-criar-evento-react/plan.md). Upload de arquivo (nota fiscal,
# contrato, comprovantes de pagamento, comprovante de reembolso, imagem de observação) fica FORA
# do núcleo — só o wrapper Jinja lida com isso.


def _build_event_create_options() -> dict:
    """Opções do formulário de criação de evento: fichas, vendedores, talentos, tipos de relação.

    Fonte única reusada pelo GET do wrapper Jinja e por `GET /api/events/new/options` (152).
    """
    figurino_sheets = FigurinoSheet.query.order_by(FigurinoSheet.character_name.asc()).all()
    sellers = (
        User.query.join(User.roles)
        .filter(Role.name == RoleName.COMERCIAL)
        .order_by(User.name.asc())
        .all()
    )
    # `photo_face_path` (feature 195): o avatar do talento aparece na busca de pré-escala e de
    # coordenador do formulário de evento. O Jinja legado simplesmente ignora a chave extra.
    assignable_talents = [
        {
            "id": t.id,
            "name": t.artistic_name or t.full_name,
            "photo_face_path": t.photo_face_path,
        }
        for t in Talent.query.filter_by(status="active").order_by(Talent.full_name.asc()).all()
    ]
    return {
        "figurino_sheets": [
            {"id": s.id, "character_name": s.character_name, "photo_url": s.photo_url}
            for s in figurino_sheets
        ],
        "sellers": [{"id": u.id, "name": u.name} for u in sellers],
        "assignable_talents": assignable_talents,
        "client_relation_tipos": CLIENT_RELATION_TIPOS,
    }


def _build_orcamento_prefill(orcamento_id: int | None) -> dict:
    """Pré-preenchimento a partir de um orçamento salvo (`OrcamentoHistory`), feature 152.

    Mesmo cálculo do GET de `create_event`: transporte fora-SP, acréscimo legado (snapshots
    antigos) e cachês por personagem para as 4 durações. `{}` se `orcamento_id` for `None` ou
    não existir — nunca levanta erro (paridade com o `if entry:` silencioso de hoje).
    """
    if orcamento_id is None:
        return {}
    entry = OrcamentoHistory.query.get(orcamento_id)
    if entry is None:
        return {}

    from app.calendar.orcamento_evento_ops import snapshot_do_orcamento
    from app.calendar.teto_ops import MARCA_SEM_HORARIO, sem_horario_informado

    snap = snapshot_do_orcamento(entry)
    transport_val = 0
    if snap.get("fora_sp"):
        from app.orcamento.transport import (
            aplicar_deslocamento_cliente,
            calcular_carro,
            calcular_van,
        )

        km = float(snap.get("km_ida", 0) or 0)
        if snap.get("transporte_tipo", "van") == "van":
            tb = calcular_van(
                int(snap.get("num_colaboradores", 1) or 1),
                km,
                bool(snap.get("carretinha", False)),
                entry.has_show,
            )
        else:
            tb = calcular_carro(
                int(snap.get("num_carros", 1) or 1),
                int(snap.get("num_colaboradores", 1) or 1),
                km,
                entry.has_show,
            )
        if snap.get("deslocamento_responsavel") == "cliente":
            # A cliente assumiu o deslocamento: o veículo não foi vendido e não pode entrar
            # no transporte do evento — só os adicionais da equipe.
            tb = aplicar_deslocamento_cliente(tb)
        transport_val = int(tb["total"])

    acrescimo = float(snap.get("acrescimo_valor", 0) or 0)
    acrescimo_val = int(acrescimo) if snap.get("acrescimo_tipo", "valor") == "valor" else 0

    duracao_custom = int(snap.get("duracao_custom", 0) or 0)
    # Feature 236: quando o orçamento tem duração extra (>4h), a tela de criação também recebe
    # o cachê da régua (`cache_custom`) — informativo; a criação recalcula no servidor.
    caches = _compute_performer_caches(
        snap, horas_extra=duracao_custom if duracao_custom > 4 else None
    )
    total_4h_val = float(entry.total_4h or 0)
    total_custom = None
    # Feature 313: orçamento cotado pela regra nova (versão 2) — o cheio e o final de qualquer duração saem da mesma
    # conta da calculadora (`preco_na_duracao`); o de antes segue a régua de sempre, logo abaixo.
    from app.calendar.orcamento_evento_ops import snapshot_v2
    from app.orcamento.quote_ops import preco_na_duracao

    v2 = snapshot_v2(entry)
    novas: dict = {}
    if v2 is not None:
        brutos = v2.get("brutos") or {}
        novas = {f"bruto_{d}h": float(brutos[f"{d}h"]) for d in (1, 2, 3, 4)}
        novas["desconto_pct"] = float(v2.get("desconto_aplicado") or 0) or None
        # O "Outra (h)" de 5 a 24 h pelo servidor: o acréscimo em R$ uma vez, o BV sobre tudo (Q7).
        novas["extra_por_horas"] = {
            str(h): {"bruto": conta["bruto"], "total": conta["total"]}
            for h in range(5, 25)
            if (conta := preco_na_duracao(v2, h)) is not None
        }
    if v2 is not None and duracao_custom > 4:
        conta = preco_na_duracao(v2, duracao_custom)
        if conta is not None:
            total_custom = conta["total"]
            novas["bruto_custom"] = conta["bruto"]
    elif duracao_custom > 0 and duracao_custom not in (1, 2, 3, 4):
        # Feature 309: com produto de tabela o produto fica fixo na régua — a MESMA função da
        # calculadora e de `_total_da_duracao`; sem produto, a conta de sempre.
        produtos_total = float(snap.get("produtos_total") or 0)
        if produtos_total:
            from app.orcamento.produtos import total_na_duracao

            # Personalizado (multiplicador): acréscimos e NF não entraram no total — não reaplicar.
            personalizado = bool(snap.get("personalizado_ativo"))
            total_custom = total_na_duracao(
                total_4h_val, produtos_total, duracao_custom,
                [] if personalizado else (snap.get("acrescimos") or []),
                False if personalizado else bool(snap.get("nota_fiscal")),
            )
        else:
            total_custom = round(total_4h_val / 4 * duracao_custom, 2)

    return {
        "orcamento_id": entry.id,
        "date": snap.get("event_date", ""),
        "start_time": snap.get("event_time", ""),
        "location": entry.event_location or "",
        "client_name": entry.client_name or "",
        "total_1h": float(entry.total_1h or 0),
        "total_2h": float(entry.total_2h or 0),
        "total_3h": float(entry.total_3h or 0),
        "total_4h": float(entry.total_4h or 0),
        "total_custom": total_custom,
        "duracao_custom": duracao_custom if total_custom else None,
        "has_show": entry.has_show,
        "transport_value": transport_val,
        "acrescimo_value": acrescimo_val,
        "acrescimos": snap.get("acrescimos", []),
        # Feature 305 (B5): o que cada acréscimo somou ao preço, por duração — o BV CHEIO, que o
        # quadro do Novo evento mostra. A proporção da venda é calculada ao salvar, no servidor.
        "acrescimos_do_orcamento": _acrescimos_do_prefill(entry, duracao_custom if total_custom else None),
        "with_invoice": bool(snap.get("nota_fiscal", False)),
        "caches": caches,
        # Feature 333: a ficha a que o orçamento foi ligado ao ser mandado pela conversa; a tela a soma
        # às clientes do evento como "Contratante". Sem ficha, a chave não vem.
        **({"cliente": {"id": entry.cliente.id, "nome": entry.cliente.name}} if entry.cliente else {}),
        # Feature 313 (só orçamento da versão 2; ausentes no de antes): bruto_*, desconto_pct, extra_por_horas.
        **novas,
        # Feature 375: a cliente não informou o horário — o início sai vazio (o snapshot não grava horário)
        # e a tela orienta quem cria o evento. Sem a marca, a chave não vem.
        **({MARCA_SEM_HORARIO: True} if sem_horario_informado(snap) else {}),
        # Feature 391 (D4): horários separados — o evento nasce cobrindo o período, com os turnos na descrição.
        **_turnos_do_prefill(snap),
    }


def _nome_do_performer(p: dict) -> str:
    """O nome que a proposta deu ao personagem: o digitado, o especial ou o tipo (o mesmo rótulo da calculadora)."""
    nome = (p.get("nome") or "").strip() or (p.get("personagem") or "").strip()
    if nome:
        return nome
    if p.get("type") == "cantor" or p.get("subtipo") == "cantor":
        return "Cantor"
    return "Boneco" if p.get("subtipo") == "boneco" else "Ator"


def _turnos_do_prefill(snap: dict) -> dict:
    """Início, fim, duração e o texto dos turnos para o Novo evento; ``{}`` sem turnos (feature 391)."""
    from app.orcamento import turnos as _turnos

    turnos = _turnos.ler_do_snapshot(snap)
    if turnos is None:
        return {}
    nomes: list[list[str]] = [[] for _ in turnos.turnos]
    for p in snap.get("performers") or []:
        indice = _turnos.indice_tolerante(p, turnos)
        if indice is not None:
            nomes[indice].append(_nome_do_performer(p))
    resumo = turnos.resumo()
    return {
        "turnos": resumo,
        "start_time": resumo["inicio"],
        "end_time": resumo["fim"],
        "duracao_turnos": resumo["horas"],
        "descricao_turnos": _turnos.texto_da_descricao(turnos, nomes),
    }


def _acrescimos_do_prefill(entry: OrcamentoHistory, duracao_custom: int | None) -> dict:
    """`acrescimos_do_orcamento` do prefill (feature 305): as linhas com o valor por duração.

    Leva a nota do orçamento e o divisor da nota (0,84, da fonte única): a proporção do BV é entre
    valores LÍQUIDOS, e a tela só avisa "o BV acompanha" quando o líquido da venda difere do total —
    sem isso ela comparava brutos e mostrava um BV quando o servidor gravava outro.
    """
    from app.calendar.orcamento_evento_ops import (
        _bruto_da_duracao,
        _total_da_duracao,
        acrescimos_do_orcamento,
        divisor_da_nota,
        snapshot_do_orcamento,
    )
    from app.orcamento.quote_ops import bv_que_acompanha

    snap = snapshot_do_orcamento(entry)
    nota = {"nota_do_orcamento": bool(snap.get("nota_fiscal")), "divisor_da_nota": float(divisor_da_nota())}
    if snap.get("personalizado_ativo"):
        return {"personalizado": True, "linhas": [], **nota}
    por_duracao = {d: acrescimos_do_orcamento(entry, d)["linhas"] for d in (1, 2, 3, 4)}
    custom = acrescimos_do_orcamento(entry, duracao_custom)["linhas"] if duracao_custom else None
    linhas = []
    for i, base in enumerate(por_duracao[1]):
        valores = {
            str(d): float(por_duracao[d][i]["amount_brl"]) if i < len(por_duracao[d]) else None
            for d in (1, 2, 3, 4)
        }
        valores["custom"] = float(custom[i]["amount_brl"]) if custom and i < len(custom) else None
        # Feature 313: o que a linha vale com o desconto (a venda = o total do orçamento) — a conta é do servidor,
        # pela função única da 305; o quadro do Novo evento e o vínculo só mostram.
        finais = {}
        for d in (1, 2, 3, 4):
            cheio, final = _bruto_da_duracao(entry, d), _total_da_duracao(entry, d)
            finais[str(d)] = (
                float(bv_que_acompanha(valores[str(d)], final, cheio))
                if valores[str(d)] is not None and cheio and final
                else None
            )
        if duracao_custom and valores["custom"] is not None:
            cheio, final = _bruto_da_duracao(entry, duracao_custom), _total_da_duracao(entry, duracao_custom)
            finais["custom"] = float(bv_que_acompanha(valores["custom"], final, cheio)) if cheio and final else None
        else:
            finais["custom"] = None
        linhas.append({
            "tipo": base["tipo"],
            "descricao": base["descricao"],
            "is_bv": base["is_bv"],
            "percentual": float(base["percentual"]) if base["percentual"] is not None else None,
            "valores_brl": valores,
            "valores_final": finais,
        })
    return {"personalizado": False, "linhas": linhas, **nota}


def _validate_event_core(
    data: dict,
    valor_atual: Decimal | None = None,
    bruto_atual: Decimal | None = None,
    satelite: bool = False,
) -> dict[str, str]:
    """Valida os campos essenciais/financeiros da criação de evento (feature 152).

    Espera valores já normalizados pelo adaptador (money/ids já convertidos para número —
    Princípio VII; datas/horários continuam string ISO/"HH:MM" cru, mesmo formato nos dois
    adaptadores). Devolve um mapa campo→mensagem (vazio = válido); o wrapper Jinja converte os
    valores em lista para manter o flash de hoje.

    Feature 299: valor abaixo de R$ 1,00 (inclusive vazio e zero) é recusado sem a marca "Valor a
    definir"; a edição passa `valor_atual`/`bruto_atual` para o evento de R$ 0,01 salvar outras
    mudanças sem mexer no valor (`event_ops.erros_de_valor_de_venda`). No outro evento de um grupo
    (`satelite`) nada da venda é validado — nada da venda é gravado.
    """
    from app.calendar.event_ops import erros_de_valor_de_venda

    errors: dict[str, str] = {}
    title = (data.get("title") or "").strip()
    if not title:
        errors["title"] = "Título obrigatório."
    # 480 e não 500: o banco guarda o título COM o prefixo "(TIPO) " (feature 254 — um título
    # listando o elenco inteiro estourava o varchar DEPOIS do insert no Google, deixando órfão).
    elif len(title) > 480:
        errors["title"] = f"Título com {len(title)} caracteres — o máximo é 480. Encurte a lista."
    if _parse_duracao(data.get("duracao")) is None:
        errors["duracao"] = "Duração inválida."

    date_str = (data.get("date_str") or "").strip()
    start_str = (data.get("start_str") or "").strip()
    end_str = (data.get("end_str") or "").strip()
    d = st = et = None
    if date_str:
        try:
            d = date.fromisoformat(date_str)
        except ValueError:
            errors["event_date"] = "Data inválida."
    else:
        errors["event_date"] = "Data obrigatória."

    if not start_str or not end_str:
        errors["event_time"] = "Informe o horário de início e de fim."
    elif d:
        try:
            st, et = _build_start_end(d, start_str, end_str)
        except ValueError:
            errors["event_time"] = "Horário inválido (use HH:MM)."

    if st and et and et == st:
        errors["event_time"] = "Horário de fim deve ser diferente do início."

    if not (data.get("is_cortesia_permuta") or data.get("valor_a_definir") or satelite):
        errors.update(erros_de_valor_de_venda(data, valor_atual, bruto_atual))

    if not data.get("seller_id") and not satelite:
        errors["seller_id"] = "Selecione o vendedor responsável."

    installments = data.get("payment_installments")
    if data.get("payment_method") == "pix_parcelado" and not (
        isinstance(installments, int) and 2 <= installments <= 12
    ):
        errors["payment_installments"] = "Informe o número de parcelas (2 a 12)."

    return errors


def _create_event_row(data: dict, *, google_event_id: str, gc_title: str) -> CalendarEvent:
    """Grava o `CalendarEvent` essencial + financeiro + acréscimos tipados + nota fiscal (sem
    arquivo) + detecção fora-de-SP (feature 152). Chamado depois que `insert_event` (Google) já
    rodou com sucesso — recebe o id/título já prontos, não sabe nada de Google.
    """
    from app.calendar.event_ops import resolver_data_da_venda

    d = date.fromisoformat(data["date_str"])
    st, et = _build_start_end(d, data["start_str"], data["end_str"])
    is_cortesia = bool(data.get("is_cortesia_permuta"))
    venda = 0 if is_cortesia else data.get("sale_value")
    # "SHOW sempre gera ensaio" é regra de servidor (feature 239): o React parou de somar
    # `|| event_type === "SHOW"` no payload para a regra viver num lugar só — aqui e em
    # `aplicar_troca_de_tipo`.
    precisa_ensaio = bool(data.get("needs_rehearsal")) or data.get("event_type") == EVENT_TYPE_SHOW

    event = CalendarEvent(
        google_event_id=google_event_id,
        title=gc_title,
        description=(data.get("description") or "").strip() or None,
        location=(data.get("location") or "").strip() or None,
        start_at=st,
        end_at=et,
        event_type=data.get("event_type") or None,
        needs_rehearsal=precisa_ensaio,
        source="platform",
        is_cortesia_permuta=is_cortesia,
        sale_value=venda,
        sale_value_gross=None if is_cortesia else data.get("sale_value_gross"),
        # Venda registrada sem data nasce com a data de hoje (hotfix 267b) — era o que o
        # formulário Jinja fazia pelo prefill; agora é regra de servidor, para qualquer tela.
        sale_date=resolver_data_da_venda(
            data.get("sale_date"),
            venda,
            None,
            None,
            # Feature 299: lançado com "Valor a definir" nasce com a data de hoje (a venda fechou).
            a_definir=bool(data.get("valor_a_definir")) and not is_cortesia,
            criando=True,
        ),
        transport_value=data.get("transport_value"),
        acrescimo_value=data.get("acrescimo_value"),
        with_invoice=bool(data.get("with_invoice")),
        invoice_file=data.get("invoice_filename"),
        seller_id=data.get("seller_id"),
        payment_method=data.get("payment_method"),
        payment_installments=data.get("payment_installments"),
        payment_due_date=data.get("payment_due_date"),
        orcamento_history_id=data.get("orcamento_history_id"),
    )
    db.session.add(event)
    db.session.flush()

    # Feature 305: a lista `acrescimos` vinda do corpo (API ou `acrescimos_json` do Jinja) NUNCA é
    # gravada — o valor de repasse não se aceita do navegador, e um BV dali nasceria sem quem recebe
    # e sem PIX. Os acréscimos do orçamento entram em `_create_event_core`, pela B3.

    if event.with_invoice:
        invoice_filename = data.get("invoice_filename")
        db.session.add(EventInvoice(
            event_id=event.id,
            amount=event.sale_value,
            issue_date=None,
            file=(f"/uploads/invoices/{invoice_filename}" if invoice_filename else None),
            status="emitida" if invoice_filename else "a_emitir",
            issued_at=datetime.now(tz=TZ) if invoice_filename else None,
        ))

    event.is_outside_sp = _lookup_sp_status(event.location or "")
    if event.is_outside_sp:
        settings = SiteSetting.query.get(1)
        _fetch_travel_data(event, settings)

    return event


def _parse_duracao(raw) -> int | None:
    """Duração da criação como inteiro ≥ 1 — `None` para valor inválido (feature 236).

    O mapa antigo `{"1".."4"}.get(..., 0)` engolia qualquer outra duração no índice de 1h;
    agora a duração é um inteiro livre (a régua cobre > 4h) e valor não numérico é erro de
    validação, nunca fallback silencioso.
    """
    if raw in (None, ""):
        return 1
    try:
        valor = int(str(raw).strip())
    except (TypeError, ValueError):
        return None
    return valor if valor >= 1 else None


def _create_roles_from_input(
    event: CalendarEvent,
    characters: list[dict],
    *,
    orc_caches: list[dict],
    duracao: int,
    figurino_by_name: dict[str, int],
    valid_talent_ids: set[int],
) -> list[tuple[int, str]]:
    """Grava `EventRole` por personagem informado na criação (feature 152).

    Auto-detecta a ficha de figurino pelo nome quando não selecionada manualmente; pré-escala um
    talento por vaga sem duplicar o mesmo talento no mesmo formulário. Devolve `(talent_id,
    character_name)` de cada pré-escala feita, para o aviso de conflito pós-commit.

    Feature 239: as vagas de apoio do orçamento (Coordenador/Técnico de Som/Maquiador) não vêm
    mais em `characters` — são criadas aqui, por `_create_extra_roles_from_orcamento`.
    """
    used_talent_ids: set[int] = set()
    assigned_now: list[tuple[int, str]] = []
    # 1–4h indexa a tabela; acima de 4h usa a régua da duração real (feature 236).
    cache_keys = ["cache_1h", "cache_2h", "cache_3h", "cache_4h"]
    chave_cache = "cache_custom" if duracao > 4 else cache_keys[duracao - 1]

    # Feature 239: o pré-fill do orçamento manda em `characters` só os PERSONAGENS — Coordenador,
    # Técnico de Som e Maquiador (`role_type == "extra"`) ficam fora da caixa de elenco e do
    # título (decisão 6). Por isso o pareamento posicional só pode enxergar o prefixo de
    # personagens de `orc_caches` (`_compute_performer_caches` devolve os extras sempre no fim):
    # sem esse recorte, uma linha acrescentada à mão cairia no índice do Coordenador e herdaria o
    # teto e o `role_type` dele. Fora da lista filtrada o papel nasce sem teto e como
    # "character", exatamente como antes da 239. Os extras do orçamento viram `EventRole` logo
    # depois do laço, em `_create_extra_roles_from_orcamento`.
    orc_chars = [c for c in orc_caches if (c.get("role_type") or "character") == "character"]
    roles_by_name: dict[str, list[EventRole]] = {}
    # Feature 322 (converge): o tipo vendido casa pelo NOME, como no vínculo 273 — não pela posição
    # do teto. Linha do prefill removida no formulário deslocaria o tipo dos seguintes, e o casting
    # leria "Boneco Grande Especial" no lugar de "Cantor". Cada item do orçamento serve uma vaga só.
    from app.calendar.orcamento_evento_ops import _chave

    perfis_por_nome: dict[str, list[str]] = {}
    for item in orc_chars:
        if item.get("perfil"):
            perfis_por_nome.setdefault(_chave(item.get("label")), []).append(str(item["perfil"]))

    for i, char_data in enumerate(characters):
        name = (char_data.get("name") or "").strip()
        if not name:
            continue

        sheet_id = char_data.get("figurino_sheet_id") or figurino_by_name.get(name.lower())
        # Decisão do dono (feature 236, 2ª rodada): o cachê NASCE VAZIO — o valor calculado da
        # duração real vira só o TETO (`cache_cap`, imposto por `casting_ops` a não-superadmin;
        # invisível para quem escala, exposto com a conta ao superadmin desde a feature 239).
        # Mostrar/pré-preencher a sugestão ancorava o casting no máximo — e
        # quem escala pode se escalar. O campo explícito do formulário continua valendo.
        cache_val = char_data.get("cache_value")
        cap = orc_chars[i].get(chave_cache) if i < len(orc_chars) else None
        # Todo item de `orc_chars` é personagem (o filtro acima garante), e linha acrescentada à
        # mão (índice além da lista) também nasce como personagem.
        role_type = "character"
        # Feature 239: a conta do teto em valores, para o superadmin não ver um número órfão.
        # Só existe quando o cachê veio do orçamento recalculado no servidor — no fallback sem
        # orçamento vinculado (`orc_caches` cru do cliente) não há como decompor a conta.
        notas = orc_chars[i].get("cap_notes") if i < len(orc_chars) else None
        cap_note = notas.get(chave_cache) if isinstance(notas, dict) and cap is not None else None
        # Feature 322: o tipo vendido chega ao casting, que não lê a conta do teto. Nome que não está
        # no orçamento (acrescentado ou renomeado à mão) nasce sem tipo.
        fila = perfis_por_nome.get(_chave(name))
        perfil = fila.pop(0) if fila else None

        talent_id = char_data.get("talent_id")
        pre_tid = None
        if talent_id is not None and talent_id in valid_talent_ids and talent_id not in used_talent_ids:
            pre_tid = talent_id
            used_talent_ids.add(pre_tid)
            assigned_now.append((pre_tid, name))

        role = EventRole(
            event_id=event.id,
            character_name=name,
            figurino_sheet_id=sheet_id,
            cache_value=cache_val,
            cache_cap=cap,
            cache_cap_note=cap_note,
            role_type=role_type,
            needs_makeup=bool(char_data.get("needs_makeup")) or None,
            is_singer=bool(char_data.get("is_singer")) or None,
            talent_id=pre_tid,
            assigned_at=datetime.now(tz=TZ) if pre_tid else None,
            perfil_vendido=(str(perfil)[:200] if perfil else None),
            # Feature 322: a pré-escala é do formulário do evento, a ferramenta da comercial.
            escalado_pelo_comercial=True if pre_tid else None,
        )
        db.session.add(role)
        roles_by_name.setdefault(name.lower(), []).append(role)

    _create_extra_roles_from_orcamento(
        event, orc_caches, chave_cache=chave_cache, roles_by_name=roles_by_name
    )
    return assigned_now


def _create_extra_roles_from_orcamento(
    event: CalendarEvent,
    orc_caches: list[dict],
    *,
    chave_cache: str,
    roles_by_name: dict[str, list[EventRole]],
) -> None:
    """Cria as vagas de apoio do orçamento (Coordenador/Técnico de Som/Maquiador) com teto.

    Antes da feature 239 essas vagas chegavam dentro de `characters`, porque o pré-fill copiava
    a lista de cachês inteira. Com o filtro que limpa a caixa de personagens (decisão 6) elas
    passam a nascer AQUI, no servidor — a regra de negócio deixa de depender de o cliente mandar
    a linha, e o teto/nota do orçamento (decisão 18) continua chegando em cada vaga.

    `_ensure_coordinator`/`_ensure_sound_technician` rodam depois e casam por
    `character_name` + `role_type="extra"`: como as vagas criadas aqui já estão na sessão (o
    autoflush as materializa antes do SELECT), eles encontram a vaga com teto e não duplicam.

    Args:
        event: o evento recém-criado (já com `id`).
        orc_caches: os cachês do orçamento, personagens e extras (`_compute_performer_caches`).
        chave_cache: a chave de cachê da duração real do evento (`cache_2h`, `cache_custom`…).
        roles_by_name: papéis já criados pelo laço de personagens, indexados pelo nome em
            minúsculas — cliente antigo (payload sem o filtro) manda o extra em `characters`, e
            aí a linha é corrigida no lugar em vez de duplicada.
    """
    for entry in orc_caches:
        if (entry.get("role_type") or "character") != "extra":
            continue
        label = (entry.get("label") or "").strip()
        if not label:
            continue
        cap = entry.get(chave_cache)
        notas = entry.get("cap_notes")
        cap_note = notas.get(chave_cache) if isinstance(notas, dict) and cap is not None else None

        pendentes = roles_by_name.get(label.lower())
        if pendentes:
            role = pendentes.pop(0)
            role.role_type = "extra"
            role.cache_cap = cap
            role.cache_cap_note = cap_note
            role.criada_pelo_sistema = True
            continue

        db.session.add(EventRole(
            event_id=event.id,
            character_name=label,
            role_type="extra",
            cache_cap=cap,
            cache_cap_note=cap_note,
            criada_pelo_sistema=True,
        ))


def _apply_default_roles(
    event: CalendarEvent,
    *,
    event_type: str | None,
    coordinator_talent_id: int | None,
    valid_talent_ids: set[int],
    used_talent_ids: set[int],
) -> tuple[int, str] | None:
    """Garante coordenador + (SHOW) técnico de som na criação (feature 152) — mesma regra de
    `_ensure_coordinator`/`_ensure_sound_technician`.

    Feature 239: a rede de segurança do Coordenador vale em qualquer caminho. O
    `_ensure_coordinator` é idempotente: com orçamento a vaga já nasceu em
    `_create_extra_roles_from_orcamento`, com teto, e ele não duplica — sem orçamento (ou com um
    orçamento sem coordenador) ele cria a vaga.

    Hotfix 239c: a pré-escala por `coordinator_talent_id` vale também com orçamento. Antes ela era
    descartada em silêncio quando o evento vinha do orçamento — a comercial escolhia a
    coordenadora, o campo aparecia na tela, e a vaga nascia aberta (evento 1432, 29/10/2026).
    Agora a escolha ocupa a primeira vaga de Coordenador aberta (a do orçamento, que mantém o
    teto); sem vaga aberta, nasce uma, como sempre foi sem orçamento.

    Devolve a pré-escala do coordenador (para o aviso de conflito), se houver.
    """
    assigned: tuple[int, str] | None = None
    if (
        coordinator_talent_id is not None
        and coordinator_talent_id in valid_talent_ids
        and coordinator_talent_id not in used_talent_ids
    ):
        # O autoflush materializa as vagas do orçamento, ainda só na sessão, antes deste SELECT.
        vaga = (
            EventRole.query.filter_by(
                event_id=event.id, character_name="Coordenador", role_type="extra"
            )
            .filter(EventRole.talent_id.is_(None))
            .order_by(EventRole.id)
            .first()
        )
        if vaga is not None:
            vaga.talent_id = coordinator_talent_id
            vaga.assigned_at = datetime.now(tz=TZ)
            vaga.escalado_pelo_comercial = True
        else:
            db.session.add(EventRole(
                event_id=event.id,
                character_name="Coordenador",
                role_type="extra",
                talent_id=coordinator_talent_id,
                assigned_at=datetime.now(tz=TZ),
                # Feature 322: escolhido no formulário — vaga pedida por gente, talento da comercial.
                escalado_pelo_comercial=True,
            ))
        assigned = (coordinator_talent_id, "Coordenador")
    else:
        _ensure_coordinator(event.id)

    if event_type == "SHOW":
        _ensure_sound_technician(event.id)

    return assigned


def _check_talent_conflicts(
    assigned_now: list[tuple[int, str]],
    start: datetime,
    end: datetime,
    event_id: int,
    talents: list[dict],
) -> list[str]:
    """Aviso não-bloqueante de conflito de agenda para talentos pré-escalados (feature 152)."""
    conflicts = []
    for tid, char_name in assigned_now:
        other = _talent_time_conflict(tid, start, end, exclude_event_id=event_id)
        if other:
            tname = next((t["name"] for t in talents if t["id"] == tid), f"Talento {tid}")
            conflicts.append(f"{tname} ({char_name}) — já em “{other.title}”")
    return conflicts


def _create_client_links(event: CalendarEvent, client_pairs: list[tuple[int, str]]) -> None:
    """Associa clientes ao evento na criação (feature 114/152)."""
    if not client_pairs:
        return
    from app.models import EventClient

    for cid, rel in client_pairs:
        db.session.add(EventClient(event_id=event.id, client_id=cid, relationship_type=rel))
    event.client_id = _primary_client_id(client_pairs)


def _link_form_response(form_response_id: int | None, event_id: int) -> None:
    """Vincula uma resposta de pré-contrato já recebida ao evento novo (feature 118/152).

    Marca o vínculo como decisão humana (``manual`` + ``locked``): o evento foi criado a
    partir desta resposta, então a automação nunca deve religá-la em outro lugar.

    Feature 298: passa pelo NÚCLEO (``apply_event_link``) — antes gravava os campos à mão, sem
    trazer a cliente nem apagar o aviso. Formulário já ligado a outro evento levanta
    ``FormularioJaTemDestino`` (defesa: o ``POST /api/events`` já barrou antes do Google, com o
    formulário bloqueado). A rota Jinja de criação não tem essa guarda prévia, mas `/events` não
    passa pelo `server.js` — só o host do backend a alcança.
    """
    if form_response_id is None:
        return
    from app.formularios.formularios_ops import (
        FormularioJaTemDestino,
        apply_event_link,
        bloquear_formulario,
    )

    fr = bloquear_formulario(form_response_id)
    if fr is None or fr.event_id == event_id:
        return
    if fr.event_id is not None:
        raise FormularioJaTemDestino()
    apply_event_link(fr, db.session.get(CalendarEvent, event_id), source="manual")


def _create_reembolso_entry(
    event: CalendarEvent,
    *,
    description: str | None,
    amount: float | None,
    created_by_id: int,
    invoice_file_path: str | None = None,
) -> None:
    """Reembolso a cobrar da cliente na criação, sem comprovante nesta fatia (feature 136/152)."""
    desc = (description or "").strip()
    if not desc or not amount or amount <= 0:
        return
    db.session.add(EventReimbursement(
        event_id=event.id,
        description=desc[:200],
        amount=amount,
        invoice_file_path=invoice_file_path,
        created_by_id=created_by_id,
    ))


def _create_observations_from_input(event: CalendarEvent, observations: list[dict]) -> None:
    """Observações de texto/link/imagem na criação (feature 150/152).

    Cada item já vem com `file_path` resolvido pelo wrapper Jinja quando `obs_type == "image"`
    (upload continua fora do núcleo). A API não envia imagem nesta fatia — um item de imagem sem
    `file_path` é descartado, mesmo padrão da feature 150.
    """
    for obs in observations:
        otype = obs.get("obs_type")
        content = (obs.get("content") or "").strip()
        label = (obs.get("label") or "").strip()
        file_path = obs.get("file_path")
        if otype == "image":
            if not file_path:
                continue
        elif otype in ("text", "link"):
            if not content:
                continue
        else:
            continue
        db.session.add(EventObservation(
            event_id=event.id,
            obs_type=otype,
            content=content or None,
            file_path=file_path,
            label=label or None,
        ))


def _create_event_core(
    data: dict,
    *,
    google_event_id: str,
    gc_title: str,
    actor_name: str,
    actor_id: int,
    actor_role: str,
) -> tuple[CalendarEvent, list[str]]:
    """Orquestra a criação completa do evento (feature 152) — único ponto chamado pelo wrapper
    Jinja e pela API, depois que `insert_event` (Google) já rodou com sucesso (mesmo padrão de
    `_delete_event_flow`/`_sync_single_event_flow`, 151). Devolve o evento criado e os avisos de
    conflito de agenda (pré-escala de talento), não-bloqueantes.
    """
    event = _create_event_row(data, google_event_id=google_event_id, gc_title=gc_title)

    _create_client_links(event, data.get("client_pairs") or [])
    _link_form_response(data.get("form_response_id"), event.id)
    # Feature 348: a frente da venda (a escolhida, ou só a sugestão certa) e a conversa de onde ela veio
    # (a informada pela 349, ou a do orçamento) — nunca pela ficha. A regra mora nos dois módulos.
    from app.calendar import frente_ops
    from app.conversas import origem_ops

    frente_ops.gravar_na_criacao(event, data.get("frente"))
    origem_ops.ao_criar_evento(event, data.get("conversa_id"))
    # Feature 323: depois dos vínculos — o documento informado completa o cliente contratante.
    from app.calendar import pedido_de_nota_ops

    pedido_de_nota_ops.gravar_dados_da_nota(event, data.get("nota"))
    pedido_de_nota_ops.completar_documento_do_cliente(event, data.get("nota"))

    figurino_by_name = {
        s.character_name.lower(): s.id for s in FigurinoSheet.query.all()
    }
    assignable_talents = [
        {"id": t.id, "name": t.artistic_name or t.full_name}
        for t in Talent.query.filter_by(status="active").all()
    ]
    valid_talent_ids = {t["id"] for t in assignable_talents}
    orc_caches = data.get("orc_caches") or []
    duracao = _parse_duracao(data.get("duracao")) or 1

    # Fonte única dos cachês (feature 236): com orçamento vinculado, o servidor recalcula os
    # valores AQUI para a duração real do evento — inclusive acima de 4h, pela régua
    # (base de 4h ÷ 4 × horas + adicionais fixos). Antes, a duração era mapeada por
    # `{"1".."4"}.get(..., 0)`: um evento de 6 horas nascia com CACHÊ (e teto imposto pelo
    # casting_ops) de 1 HORA — caso real do Baile do Addan (evento 1235). A lista `orc_caches`
    # do cliente permanece só como fallback de chamadas sem orçamento vinculado.
    orc_id = data.get("orcamento_history_id")
    entry = None
    frase_bv = None
    if orc_id:
        entry = OrcamentoHistory.query.get(orc_id)
        if entry is not None:
            snap = json.loads(entry.form_snapshot or "{}")
            # Feature 307: o teto segue a data do EVENTO que nasce (não a do orçamento) — a mesma
            # fonte que o vínculo 273 usa.
            from app.calendar.orcamento_evento_ops import data_do_evento

            orc_caches = _compute_performer_caches(
                snap, horas_extra=duracao if duracao > 4 else None,
                data_evento=data_do_evento(event),
                inicio_evento=event.start_at,
            )
            # Feature 273: a caixinha "evento fora de São Paulo" do orçamento vale mais que o
            # endereço — e traz a quilometragem que dá base ao carrinho de transporte.
            from app.calendar.orcamento_evento_ops import (
                _duracao_do_evento,
                aplicar_fora_sp_do_orcamento,
                deduzir_duracao,
                frase_do_bv,
                gravar_acrescimos_do_orcamento,
            )

            aplicar_fora_sp_do_orcamento(event, entry)

            # Feature 305 (B3): os acréscimos que o orçamento somou ao preço — em reais, na
            # proporção da venda, com quem recebe e o PIX (a B8 os exigiu antes do Google). Corpo
            # sem `duracao` (chamada por fora; o React sempre manda) deduz pelo valor ou pela agenda.
            if data.get("duracao_informada", True):
                duracao_bv, origem_bv = duracao, ""
            else:
                duracao_bv, origem_bv = deduzir_duracao(
                    entry,
                    bruto=data.get("sale_value_gross") or data.get("sale_value"),
                    horas_agenda=_duracao_do_evento(event),
                )
            resultado_bv = gravar_acrescimos_do_orcamento(
                event, entry, duracao_bv,
                recebedor=data.get("bv_recipient"), pix=data.get("bv_pix"), duracao_origem=origem_bv,
            )
            frase_bv = frase_do_bv(
                resultado_bv, entry, venda=event.sale_value, recebedor=data.get("bv_recipient")
            )

    assigned_now = _create_roles_from_input(
        event,
        data.get("characters") or [],
        orc_caches=orc_caches,
        duracao=duracao,
        figurino_by_name=figurino_by_name,
        valid_talent_ids=valid_talent_ids,
    )
    coord = _apply_default_roles(
        event,
        event_type=data.get("event_type"),
        coordinator_talent_id=data.get("coordinator_talent_id"),
        valid_talent_ids=valid_talent_ids,
        used_talent_ids={tid for tid, _ in assigned_now},
    )
    if coord:
        assigned_now.append(coord)
    # Feature 322: personagem com maquiagem traz o maquiador junto — o do orçamento (com teto),
    # quando ele vendeu, já está na sessão e não duplica.
    from app.calendar.casting_ops import garantir_vaga_de_maquiador

    garantir_vaga_de_maquiador(event, tz=TZ)

    if data.get("has_reembolso"):
        _create_reembolso_entry(
            event,
            description=data.get("reembolso_description"),
            amount=data.get("reembolso_amount"),
            invoice_file_path=data.get("reembolso_invoice_file_path"),
            created_by_id=actor_id,
        )
    _create_observations_from_input(event, data.get("observations") or [])

    db.session.add(EventLog(
        event_id=event.id,
        actor_name=actor_name,
        actor_role="COMERCIAL",
        message="Evento criado pela plataforma",
        created_at=datetime.now(tz=TZ),
    ))
    if frase_bv:
        db.session.add(EventLog(
            event_id=event.id, actor_name=actor_name, actor_role="COMERCIAL",
            message=frase_bv, created_at=datetime.now(tz=TZ),
        ))
    _log_sync("platform_created", event, actor=actor_name, actor_role=actor_role)
    # Feature 323: a nota que `_create_event_row` criou ganha "pedida por"; o valor acompanha a
    # venda, que o orçamento pode ter recalculado acima.
    pedido_de_nota_ops.carimbar_pedido_da_criacao(event, pedida_por_id=actor_id)
    pedido_de_nota_ops.acompanhar_pedido(event, pedida_por_id=actor_id)
    from app.financeiro.routes import _sync_commission_payment
    _sync_commission_payment(event)
    db.session.commit()
    pedido_de_nota_ops.avisar_notas_pedidas(event.id)

    if event.needs_rehearsal:
        _notify_ensaio_team(event)

    # Convite automático de quem já nasceu escalado no evento (feature 233). Sem isto o cargo
    # ficava com pessoa e `invite_status = NULL`: a produção via o cargo resolvido e a pessoa não
    # via o evento no portal. Depois do commit, e nunca para evento que já aconteceu — a regra
    # inteira está em `casting_ops.convidar_recem_escalados`.
    from app.calendar.casting_ops import convidar_recem_escalados

    convidar_recem_escalados(event, assigned_now, actor_name=actor_name, tz=TZ)

    conflicts = _check_talent_conflicts(
        assigned_now, event.start_at, event.end_at, event.id, assignable_talents
    )
    return event, conflicts


def _parse_create_event_form() -> dict:
    """Lê `request.form`/`request.files` e devolve o `data` normalizado para o núcleo (feature
    152) — money/ids já convertidos, campos de arquivo resolvidos em caminho. Só usado pelo
    wrapper Jinja (a API constrói seu próprio `data` a partir do corpo JSON).
    """
    def _int_or_none(raw: str) -> int | None:
        raw = (raw or "").strip()
        return int(raw) if raw.isdigit() else None

    sale_date_raw = request.form.get("sale_date", "").strip()
    try:
        sale_date_val = date.fromisoformat(sale_date_raw) if sale_date_raw else None
    except ValueError:
        sale_date_val = None

    payment_due_raw = request.form.get("payment_due_date", "").strip()

    char_names = request.form.getlist("character_names[]")
    sheet_ids = request.form.getlist("figurino_sheet_ids[]")
    char_makeups = request.form.getlist("char_needs_makeup[]")
    char_singers = request.form.getlist("char_is_singer[]")
    char_caches = request.form.getlist("char_cache[]")
    char_talent_ids = request.form.getlist("char_talent_id[]")
    characters = []
    for i, (char, sheet_id_raw) in enumerate(zip(char_names, sheet_ids, strict=False)):
        char = char.strip()
        if not char:
            continue
        characters.append({
            "name": char,
            "figurino_sheet_id": _int_or_none(sheet_id_raw),
            "cache_value": parse_brl(char_caches[i]) if i < len(char_caches) else None,
            "needs_makeup": (char_makeups[i] == "1") if i < len(char_makeups) else False,
            "is_singer": (char_singers[i] == "1") if i < len(char_singers) else False,
            "talent_id": _int_or_none(char_talent_ids[i]) if i < len(char_talent_ids) else None,
        })

    acr_json = request.form.get("acrescimos_json", "").strip()
    try:
        acrescimos = json.loads(acr_json) if acr_json else []
    except json.JSONDecodeError:
        acrescimos = []

    orc_caches_json = request.form.get("orc_caches_json", "")
    try:
        orc_caches = json.loads(orc_caches_json) if orc_caches_json else []
    except json.JSONDecodeError:
        orc_caches = []

    # Nota fiscal (arquivo opcional) — fora do núcleo, resolvido aqui em caminho salvo.
    invoice_filename = None
    invoice_file = request.files.get("invoice_file")
    # "Não veio arquivo" e "formato recusado" são casos diferentes: juntar os dois num único `if`
    # fazia o evento ser criado em silêncio, sem a nota que a pessoa acabou de anexar.
    if invoice_file and invoice_file.filename:
        if not is_allowed_extension(invoice_file.filename, ALLOWED_INVOICE_EXTENSIONS):
            flash("Nota fiscal não anexada: envie PDF, XML ou imagem.", "error")
            invoice_file = None
    else:
        invoice_file = None

    if invoice_file:
        inv_size = invoice_file.stream.seek(0, 2)
        invoice_file.stream.seek(0)
        if inv_size <= 20 * 1024 * 1024:
            # Nome único: `secure_filename` puro fazia duas "NFSe.pdf" se sobrescreverem em
            # silêncio. E `save_file` para a nota fotografada passar pela mesma compressão do
            # resto do sistema (PDF e XML seguem intactos).
            invoice_filename = (
                f"{datetime.utcnow().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}_"
                f"{secure_filename(invoice_file.filename)}"
            )
            try:
                invoice_filename = save_file(
                    invoice_file, "invoices", invoice_filename
                ).rsplit("/", 1)[-1]
            except ImagemNaoConvertida:
                flash("Nota fiscal não anexada: não conseguimos ler o arquivo.", "error")
                invoice_filename = None

    # Observações texto/link/imagem — imagem resolvida em caminho aqui (fora do núcleo).
    obs_types = request.form.getlist("obs_type[]")
    obs_contents = request.form.getlist("obs_content[]")
    obs_labels = request.form.getlist("obs_label[]")
    obs_images = request.files.getlist("obs_image[]")
    observations = []
    img_idx = 0
    for j, otype in enumerate(obs_types):
        file_path = None
        if otype == "image":
            if img_idx < len(obs_images):
                file_path = _save_file_upload(
                    obs_images[img_idx],
                    current_app.config["UPLOAD_EVENT_OBS"],
                    "event_obs",
                    allowed=ALLOWED_IMAGE_EXTENSIONS,
                )
                img_idx += 1
        observations.append({
            "obs_type": otype,
            "content": obs_contents[j].strip() if j < len(obs_contents) else "",
            "label": obs_labels[j].strip() if j < len(obs_labels) else "",
            "file_path": file_path,
        })

    event_type = request.form.get("event_type", "").strip()
    return {
        "title": request.form.get("title", "").strip(),
        "event_type": event_type,
        "date_str": request.form.get("event_date", "").strip(),
        "start_str": request.form.get("event_start", "").strip(),
        "end_str": request.form.get("event_end", "").strip(),
        "location": request.form.get("location", "").strip(),
        "description": request.form.get("description", "").strip(),
        "needs_rehearsal": (event_type == "SHOW") or bool(request.form.get("needs_rehearsal")),
        "sale_value": parse_brl(request.form.get("sale_value", "")),
        "sale_value_gross": parse_brl(request.form.get("sale_value_gross", "")),
        "transport_value": parse_brl(request.form.get("transport_value", "")),
        "acrescimo_value": parse_brl(request.form.get("acrescimo_value", "")),
        "with_invoice": bool(request.form.get("with_invoice")),
        "invoice_filename": invoice_filename,
        "is_cortesia_permuta": bool(request.form.get("is_cortesia_permuta")),
        "seller_id": _int_or_none(request.form.get("seller_id", "")),
        "sale_date": sale_date_val,
        "payment_method": request.form.get("payment_method", "").strip() or None,
        "payment_installments": _int_or_none(request.form.get("payment_installments", "")),
        "payment_due_date": date.fromisoformat(payment_due_raw) if payment_due_raw else None,
        "orcamento_history_id": _int_or_none(request.form.get("orcamento_history_id", "")),
        "duracao": request.form.get("duracao", "1").strip(),
        "characters": characters,
        "orc_caches": orc_caches,
        "acrescimos": acrescimos,
        "coordinator_talent_id": _int_or_none(request.form.get("coordinator_talent_id", "")),
        "client_pairs": _parse_client_pairs(),
        "form_response_id": _int_or_none(request.form.get("form_response_id", "")),
        "has_reembolso": bool(request.form.get("has_reembolso")),
        "reembolso_description": request.form.get("reembolso_description", "").strip(),
        "reembolso_amount": parse_brl(request.form.get("reembolso_amount", "")),
        "reembolso_invoice_file_path": _save_nf_file(request.files.get("reembolso_invoice_file")),
        "observations": observations,
    }


@calendar_bp.route("/events/new", methods=["GET", "POST"])
@login_required
def create_event():
    if not any(r.name.upper() in _CAN_CREATE for r in current_user.roles):
        abort(403)

    options = _build_event_create_options()

    # ── GET — pré-fill a partir do orçamento ────────────────────────────────
    if request.method == "GET":
        orc_id = request.args.get("orcamento_id", "").strip()
        prefill = _build_orcamento_prefill(int(orc_id) if orc_id.isdigit() else None)
        return render_template(
            "event_create.html",
            figurino_sheets=options["figurino_sheets"],
            sellers=options["sellers"],
            assignable_talents=options["assignable_talents"],
            errors=[],
            prefill=prefill,
            today_str=date.today().isoformat(),
            old={},
            old_chars=[],
            old_clients=[],
            old_form_response=None,
            client_relation_tipos=CLIENT_RELATION_TIPOS,
        )

    # ── POST ────────────────────────────────────────────────────────────────
    data = _parse_create_event_form()

    # Personagens enviados, p/ repopular o form se o servidor re-renderizar por erro
    # (apenas dados alinhados por linha: nome + figurino; anexos não são restauráveis).
    old_chars = [
        {"label": c["name"], "sheet_id": c["figurino_sheet_id"] or ""} for c in data["characters"]
    ]

    old_form_response = None
    if data["form_response_id"] is not None:
        from app.models import FormResponse as _FormResponse
        _fr_obj = _FormResponse.query.get(data["form_response_id"])
        if _fr_obj:
            old_form_response = {
                "id": _fr_obj.id,
                "name": _fr_obj.contact_name,
                "form_type": _fr_obj.form_type_label,
            }

    from app.models import Client as _Client
    old_clients = []
    for _cid, _rel in data["client_pairs"]:
        _cli = _Client.query.get(_cid)
        if _cli:
            old_clients.append({
                "id": _cli.id,
                "name": _cli.name,
                "phone": _cli.phone_display or _cli.phone or "",
                "relation": _rel,
            })

    def _render_error(errors: list[str]):
        return render_template(
            "event_create.html", figurino_sheets=options["figurino_sheets"],
            sellers=options["sellers"], assignable_talents=options["assignable_talents"],
            errors=errors, prefill={}, today_str=date.today().isoformat(),
            old=request.form, old_chars=old_chars, old_clients=old_clients,
            old_form_response=old_form_response, client_relation_tipos=CLIENT_RELATION_TIPOS,
        )

    validation_errors = _validate_event_core(data)
    if validation_errors:
        return _render_error(list(validation_errors.values()))

    # Feature 305 (B8): o formulário Jinja não tem os campos de quem recebe e do PIX do BV — evento
    # de orçamento com BV é recusado aqui, antes do Google (o template não muda; limpar o Jinja de
    # passagem está fora de escopo).
    _orc_id = data.get("orcamento_history_id")
    if _orc_id:
        from app.calendar.orcamento_evento_ops import bv_vai_nascer

        _entry_bv = OrcamentoHistory.query.get(_orc_id)
        if _entry_bv is not None and bv_vai_nascer(
            _entry_bv,
            venda=data.get("sale_value"),
            cortesia=bool(data.get("is_cortesia_permuta")),
            duracao=_parse_duracao(data.get("duracao")) or 1,
            nota=bool(data.get("with_invoice")),
        ):
            return _render_error([
                "Este evento tem BV no orçamento: crie pela tela nova, que pede quem recebe e o PIX do BV."
            ])

    # Remove prefixo (TIPO) que o JS já inseriu no título para não duplicar
    title = data["title"]
    event_type = data["event_type"]
    clean_title = re.sub(r'^\s*\([^)]*\)\s*', '', title).strip() if title else title
    gc_title = f"({event_type}) {clean_title}" if event_type else title
    d = date.fromisoformat(data["date_str"])
    st, et = _build_start_end(d, data["start_str"], data["end_str"])
    try:
        created = insert_event(
            CALENDAR_ID, gc_title, st, et,
            description=data["description"], location=data["location"],
        )
    except Exception as exc:
        # Qualquer falha do Google Agenda (desconectado, indisponível, erro da API) vira
        # um aviso amigável — nunca uma tela de erro técnica. Registra o erro real no log.
        current_app.logger.exception("Falha ao criar evento no Google Agenda")
        if "não conectado" in str(exc).lower() or "google não" in str(exc).lower():
            friendly = ("A Agenda do Google está desconectada. Reconecte em /google/connect e "
                        "tente novamente. Se precisar, avise o suporte.")
        else:
            friendly = ("Não foi possível criar o evento na Agenda do Google agora. "
                        "Verifique a conexão e tente novamente. Se persistir, avise o suporte.")
        return _render_error([friendly])

    event, conflicts = _create_event_core(
        data,
        google_event_id=created["id"],
        gc_title=gc_title,
        actor_name=current_user.name,
        actor_id=current_user.id,
        actor_role=", ".join(r.name for r in current_user.roles),
    )

    # ── Comprovantes de pagamento e contrato (dependem de arquivo — fora do núcleo) ──────────
    payment_files = request.files.getlist("payment_files[]")
    payment_amounts = request.form.getlist("payment_amounts[]")
    for pf, pa_raw in zip(payment_files, payment_amounts, strict=False):
        fpath = _save_file_upload(pf, current_app.config["UPLOAD_PAYMENTS"], "payments")
        if fpath:
            db.session.add(EventPayment(event_id=event.id, file_path=fpath, amount=parse_brl(pa_raw)))

    contract_file = request.files.get("contract_file")
    contract_amount = request.form.get("contract_amount", "").strip()
    is_signed = bool(request.form.get("contract_signed"))
    fpath = _save_file_upload(contract_file, current_app.config["UPLOAD_CONTRACTS"], "contracts")
    if fpath:
        db.session.add(EventContract(
            event_id=event.id, file_path=fpath,
            amount=parse_brl_int(contract_amount), is_signed=is_signed,
        ))
    if payment_files or fpath:
        db.session.commit()

    if conflicts:
        flash("Atenção: conflito de agenda na pré-escala — " + "; ".join(conflicts), "warning")

    flash("Evento criado com sucesso!", "success")
    return redirect(url_for("calendar.event_detail", event_id=event.id))

# ─── MATERIAIS DE ENSAIO ──────────────────────────────────────────────────────

_CAN_ENSAIO_MATERIAL = {RoleName.ENSAIO, RoleName.CASTING, RoleName.SUPERADMIN}

def _can_ensaio(user) -> bool:
    return any(r.name.upper() in _CAN_ENSAIO_MATERIAL for r in user.roles)


@calendar_bp.route("/events/<int:event_id>/ensaio/upload", methods=["POST"])
@login_required
def ensaio_upload_material(event_id: int):
    if not _can_ensaio(current_user):
        abort(403)
    ev = CalendarEvent.query.get_or_404(event_id)  # 404 se o evento não existe
    recusa = _recusa_jinja_do_cancelado(ev)
    if recusa is not None:
        return recusa

    file = request.files.get("material_file")
    label = request.form.get("label", "").strip()

    if not file or not file.filename:
        flash("Nenhum arquivo selecionado.", "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))

    # Allowlist antes do disco: o material é servido por `/uploads`, no mesmo origin das SPAs.
    if not is_allowed_extension(file.filename, ALLOWED_MATERIAL_EXTENSIONS):
        flash("Formato de arquivo não permitido para material de ensaio.", "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))

    file.stream.seek(0, 2)
    size = file.stream.tell()
    file.stream.seek(0)
    if size > 20 * 1024 * 1024:
        flash("Arquivo muito grande (máx 20 MB).", "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))

    filename = secure_filename(file.filename)
    # prefixo com event_id para evitar colisões
    unique_name = f"{event_id}_{int(datetime.utcnow().timestamp())}_{filename}"
    try:
        url = save_file(file, "ensaio_materials", unique_name)
    except ImagemNaoConvertida:
        flash("Não conseguimos ler esta imagem. Envie em JPG ou PNG.", "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))

    # A coluna guarda `ensaio_materials/<arquivo>` SEM o `/uploads/` neste caminho Jinja, e o
    # gêmeo JSON (`event_ops.add_ensaio_file`) guarda COM. A divergência é anterior a esta
    # feature; aqui só entra a compressão, sem mexer no formato que os leitores já esperam.
    db.session.add(EnsaioMaterial(
        event_id=event_id,
        user_id=current_user.id,
        material_type="file",
        label=label or filename,
        file_path=url[len("/uploads/"):] if url.startswith("/uploads/") else url,
    ))
    db.session.commit()
    flash("Arquivo adicionado.", "success")
    return redirect(url_for("calendar.event_detail", event_id=event_id))


@calendar_bp.route("/events/<int:event_id>/ensaio/link", methods=["POST"])
@login_required
def ensaio_add_link(event_id: int):
    if not _can_ensaio(current_user):
        abort(403)
    ev = CalendarEvent.query.get_or_404(event_id)  # 404 se o evento não existe
    recusa = _recusa_jinja_do_cancelado(ev)
    if recusa is not None:
        return recusa

    url   = request.form.get("link_url", "").strip()
    label = request.form.get("link_label", "").strip()

    if not url:
        flash("URL não pode ser vazio.", "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))

    db.session.add(EnsaioMaterial(
        event_id=event_id,
        user_id=current_user.id,
        material_type="link",
        label=label or url[:60],
        url=url,
    ))
    db.session.commit()
    flash("Link adicionado.", "success")
    return redirect(url_for("calendar.event_detail", event_id=event_id))


@calendar_bp.route("/events/<int:event_id>/ensaio/material/<int:material_id>/delete", methods=["POST"])
@login_required
def ensaio_delete_material(event_id: int, material_id: int):
    if not _can_ensaio(current_user):
        abort(403)
    material = EnsaioMaterial.query.get_or_404(material_id)
    if material.event_id != event_id:
        abort(404)
    recusa = _recusa_jinja_do_cancelado(CalendarEvent.query.get(event_id))
    if recusa is not None:
        return recusa
    # remove arquivo físico se existir
    if material.file_path:
        full = os.path.join(current_app.config["UPLOAD_FOLDER"], material.file_path)
        if os.path.exists(full):
            os.remove(full)
    db.session.delete(material)
    db.session.commit()
    flash("Material removido.", "success")
    return redirect(url_for("calendar.event_detail", event_id=event_id))


def _sync_single_event_flow(
    event: CalendarEvent, *, actor_name: str = "Sistema", actor_role: str = "Sistema"
) -> str:
    """Núcleo da sincronização de um evento com o Google (feature 151), fonte única.

    Reusado pelo wrapper Jinja e pelo endpoint JSON. Sem `flash`/`request` — o adaptador é quem
    traduz o status em mensagem/resposta.

    Confere o evento no Google antes de mexer (feature 303): o `get` do Google devolve o evento
    APAGADO com `status: cancelled`, às vezes só com o id — entregue a `sync_events`, ele virava
    "Sem título", perdia as datas e tirava a escala com e-mail de remoção. Ausência confirmada
    não toca em nada: nem evento, nem escala, nem marca. Presente e marcado: a marca sai antes do
    sync (vale o Google), com o histórico em nome de quem clicou (`actor_name`/`actor_role`).

    Returns:
        `"no_google_id"` se o evento não tem `google_event_id`; `"ausente_no_google"` se o Google
        confirma que o evento não existe mais; `"not_found"` se o Google não respondeu de forma
        conclusiva; `"ok"` quando sincroniza e commita.
    """
    from app.calendar import service as gcal
    from app.calendar import sumico_ops

    if not event.google_event_id:
        return "no_google_id"
    consulta = gcal.consultar_evento(CALENDAR_ID, event.google_event_id)
    if consulta.desfecho == gcal.DESFECHO_AUSENTE:
        return "ausente_no_google"
    if consulta.desfecho != gcal.DESFECHO_PRESENTE:
        return "not_found"
    if event.is_google_missing:
        sumico_ops.desmarcar(
            event,
            motivo=sumico_ops.MOTIVO_REAPARECEU,
            actor_name=actor_name,
            actor_role=actor_role,
        )
    sync_events([consulta.item])
    db.session.commit()
    return "ok"


def _delete_event_flow(
    event: CalendarEvent, *, actor_name: str, actor_role: str
) -> tuple[bool, str | None]:
    """Núcleo da exclusão de um evento (feature 151), fonte única.

    Reusado pelo wrapper Jinja e pelo endpoint JSON. Recusa a exclusão de um evento líder de grupo
    (é preciso desagrupar os satélites antes). Registra o log `manual_deleted`, remove do banco
    **e do Google Agenda** via `_delete_event` e commita.

    Evento marcado "Sumiu do Google Agenda" (feature 303) é recusado aqui, no núcleo dos dois
    adaptadores, antes de qualquer escrita: a rota Jinja não passa por `pode_excluir`, e por ela
    um marcado com dinheiro seria apagado de vez.

    Returns:
        `(False, None)` se o evento é líder de grupo (não excluído); `(True, aviso)` quando
        excluído — `aviso` preenchido só quando o Google recusou a remoção (feature 224).

    Raises:
        EventoMarcadoError: o evento está marcado — devolva ao Google ou cancele.
        EventoCanceladoError: o evento está cancelado (feature 306, FR-021).
    """
    from app.calendar.cancel_ops import EventoMarcadoError

    # Feature 306 (FR-036): trava o evento e relê antes de decidir. Um cancelamento (ou uma marca
    # do sync) no meio do caminho mudou o que a decisão leu.
    db.session.flush()
    db.session.refresh(event, with_for_update=True)
    # Feature 306 (FR-021): o cancelado não se exclui — antes da checagem do líder.
    if event.is_cancelled:
        from app.calendar.cancel_ops import EventoCanceladoError

        raise EventoCanceladoError(
            "Evento cancelado não se exclui: o cancelamento não tem volta. Se foi por engano, "
            "recrie o evento."
        )
    if event.is_google_missing:
        raise EventoMarcadoError()
    if event.is_group_leader:  # FR-004: desagrupar antes
        return False, None
    _log_sync(
        "manual_deleted", event,
        details="Removido do banco e do Google Calendar",
        actor=actor_name,
        actor_role=actor_role,
    )
    aviso = _delete_event(event, also_from_google=True)
    db.session.commit()
    return True, aviso


@calendar_bp.route("/events/<int:event_id>/sync", methods=["POST"])
@login_required
def sync_single_event(event_id: int):
    """Sincroniza um único evento com o Google Calendar (wrapper fino sobre
    `_sync_single_event_flow`, feature 151)."""
    event = CalendarEvent.query.get_or_404(event_id)
    recusa = _recusa_jinja_do_cancelado(event)
    if recusa is not None:
        return recusa
    status = _sync_single_event_flow(
        event,
        actor_name=current_user.name,
        actor_role=", ".join(r.name for r in current_user.roles),
    )
    if status == "no_google_id":
        flash("Evento sem ID do Google Calendar — não é possível sincronizar.", "error")
    elif status == "not_found":
        flash("Não foi possível buscar o evento no Google Calendar.", "error")
    elif status == "ausente_no_google":  # feature 303: sem isto cairia no "sincronizado"
        flash("Este evento não está mais no Google Agenda. Nada foi alterado.", "error")
    else:
        flash("Evento sincronizado com sucesso.", "success")
    return redirect(url_for("calendar.event_detail", event_id=event_id))


@calendar_bp.route("/events/<int:event_id>/observations/add", methods=["POST"])
@login_required
def add_observation(event_id: int):
    """Adiciona observações a um evento existente.

    Adaptador fino: a regra de "o que conta como observação válida" vive em
    `observation_ops.add_observation` (fonte única, feature 150). Este handler mantém o parsing dos
    arrays do form e o upload de imagem; o núcleo cria (ou ignora) cada item.
    """
    from app.calendar.observation_ops import add_observation as _add_observation

    event = CalendarEvent.query.get_or_404(event_id)

    recusa = _recusa_jinja_do_cancelado(event)
    if recusa is not None:
        return recusa
    obs_types    = request.form.getlist("obs_type[]")
    obs_contents = request.form.getlist("obs_content[]")
    obs_labels   = request.form.getlist("obs_label[]")
    obs_images   = request.files.getlist("obs_image[]")
    img_idx = 0
    added = 0
    for j, otype in enumerate(obs_types):
        content   = obs_contents[j] if j < len(obs_contents) else ""
        label     = obs_labels[j]   if j < len(obs_labels)   else ""
        file_path = None
        if otype == "image" and img_idx < len(obs_images):
            file_path = _save_file_upload(
                obs_images[img_idx],
                current_app.config["UPLOAD_EVENT_OBS"],
                "event_obs",
                allowed=ALLOWED_IMAGE_EXTENSIONS,
            )
            img_idx += 1
        if _add_observation(
            event, obs_type=otype, content=content, label=label, file_path=file_path
        ):
            added += 1

    if added:
        db.session.commit()
        flash(f"{added} observação(ões) adicionada(s).", "success")
    return redirect(url_for("calendar.event_detail", event_id=event_id))


@calendar_bp.route("/events/<int:event_id>/observations/<int:obs_id>/delete", methods=["POST"])
@login_required
def delete_observation(event_id: int, obs_id: int):
    """Remove uma observação de um evento.

    Adaptador fino sobre `observation_ops.delete_observation` (feature 150): 404 se a observação
    não pertence ao evento, exatamente como o `first_or_404` de antes.
    """
    from app.calendar.observation_ops import delete_observation as _delete_observation

    event = CalendarEvent.query.get_or_404(event_id)
    recusa = _recusa_jinja_do_cancelado(event)
    if recusa is not None:
        return recusa
    if not _delete_observation(event, obs_id):
        abort(404)
    return redirect(url_for("calendar.event_detail", event_id=event_id))


@calendar_bp.route("/agenda/log")
@login_required
def agenda_log():
    """Redireciona para a página unificada de Sincronização da Agenda (compatibilidade de links antigos)."""
    return redirect(url_for("admin.sync_status"))


@calendar_bp.route("/events/<int:event_id>/delete", methods=["POST"])
@login_required
def delete_calendar_event(event_id: int):
    """Exclui permanentemente um evento do banco e do Google Calendar (wrapper fino sobre
    `_delete_event_flow`, feature 151)."""
    if not any(r.name.upper() in _CAN_DELETE for r in current_user.roles):
        abort(403)
    event = CalendarEvent.query.get_or_404(event_id)
    title = event.title  # capturado antes da exclusão
    from app.calendar.cancel_ops import CancelValidationError

    try:
        excluido, aviso = _delete_event_flow(
            event,
            actor_name=current_user.name,
            actor_role=", ".join(r.name for r in current_user.roles),
        )
    except CancelValidationError as exc:  # marcado (303) ou cancelado (306): sem isto, 500
        db.session.rollback()
        flash(exc.message, "error")
        return redirect(url_for("calendar.event_detail", event_id=event_id))
    if not excluido:
        flash(
            f'Não é possível excluir "{title}": desagrupe os eventos satélites antes de excluir.',
            "error",
        )
        return redirect(url_for("calendar.event_detail", event_id=event_id))
    if aviso:
        flash(aviso, "warning")
    flash(f'Evento "{title}" excluído com sucesso.', "success")
    return redirect(url_for("calendar.agenda"))


def _redirect_back():
    """Volta para a página de onde veio o form (ex.: home); cai na home se não houver referrer."""
    return redirect(request.referrer or url_for("home"))


@calendar_bp.route("/roles/<int:role_id>/dismiss", methods=["POST"])
@login_required
def dismiss_role(role_id: int):
    """Dispensa um cargo de casting pendente sem excluí-lo (feature 108).

    Diferente de excluir, o cargo continua existindo — por isso a sincronização com o Google
    Agenda nunca o recria — mas para de contar como tarefa pendente de casting. Restrito ao
    super admin (mais restrito que a exclusão de cargo, que também aceita o papel Casting).
    """
    # Adaptador fino — regra em casting_ops.dismiss_role (feature 148).
    if not _is_superadmin():
        abort(403)
    role = EventRole.query.get_or_404(role_id)
    recusa = _recusa_jinja_do_cancelado(CalendarEvent.query.get(role.event_id))
    if recusa is not None:
        return recusa
    from app.calendar.casting_ops import dismiss_role as _dismiss_role
    ok = _dismiss_role(role, actor_name=current_user.name, dismissed_by=current_user.id)
    if not ok:
        flash("Só é possível dispensar cargos sem talento atribuído.", "error")
    else:
        flash("Tarefa dispensada.", "success")
    return _redirect_back()


@calendar_bp.route("/roles/<int:role_id>/restore", methods=["POST"])
@login_required
def restore_role(role_id: int):
    """Reverte a dispensa de um cargo de casting, voltando a contá-lo como pendente (feature 108)."""
    # Adaptador fino — regra em casting_ops.restore_role (feature 148).
    if not _is_superadmin():
        abort(403)
    role = EventRole.query.get_or_404(role_id)
    recusa = _recusa_jinja_do_cancelado(CalendarEvent.query.get(role.event_id))
    if recusa is not None:
        return recusa
    was_dismissed = role.dismissed_at is not None
    from app.calendar.casting_ops import restore_role as _restore_role
    _restore_role(role, actor_name=current_user.name)
    if was_dismissed:
        flash("Tarefa restaurada.", "success")
    return _redirect_back()
