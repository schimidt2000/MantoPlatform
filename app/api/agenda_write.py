"""Endpoints de ESCRITA da Agenda/Eventos (feature 146). Fatia US1: escalar casting.

Cada ação reusa o núcleo em `app/calendar/casting_ops.py` (mesma lógica do handler Jinja) e
devolve o evento no formato de leitura da feature 145. As ações Jinja seguem intactas.

RBAC: **não há gate único de módulo** — cada view chama o seu, no início, e eles diferem entre si.
Os do evento vivem aqui: `_is_superadmin()` (dispensar/restaurar cargo), `_can_manage_sale()`
(COMERCIAL, FINANCEIRO, SUPERADMIN — dado de venda, inclusive o vínculo com o orçamento),
`_can_confirm()`, `_can_delete()` e `_can_request_delete()`. Ensaio e grupo têm gates próprios,
declarados junto das suas views mais abaixo. A tabela completa fica em `docs/01` §4.3.
`POST /events/<id>/devolver-ao-google` (feature 303) usa `_can_delete()`: devolver um evento
marcado ao Google é decisão do Superadmin, como excluir e cancelar.
`PATCH /events/<id>/motivo-cancelamento` (feature 306b) usa `pode_editar_motivo_do_cancelado`
(Superadmin ou Comercial pelo papel real): só o texto do motivo do cancelado; o dinheiro dele
segue com o Superadmin.

Autoria, desde a feature 301, em `PATCH /events/<id>/orcamento`: **vincular** um orçamento a
evento que ainda não tem é livre para quem tem o módulo de Orçamento (COMERCIAL ou SUPERADMIN) —
FINANCEIRO passa em `_can_manage_sale()` mas não tem o módulo, e continua levando 404 ao apontar
orçamento que não é dele. **Trocar, desvincular ou re-aplicar** sobre vínculo de outra pessoa é
409 `orcamento_de_outro`: a venda é de quem fez o orçamento que já está no evento. São os três
verbos, não dois — aplicar escreve `sale_date`, que decide o mês da comissão (hotfix 267b).
"""

from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from typing import Any
from zoneinfo import ZoneInfo

from flask import current_app, jsonify, request, session
from flask_login import current_user

from app.api import api_bp
from app.api.agenda_read import serialize_event_detail
from app.api_utils import api_login_required, json_error, trava_do_cancelado
from app.constants import CLIENT_RELATION_TIPOS, EVENT_PAYMENT_ORIGEM_PIX, RoleName
from app.models import (
    CalendarEvent,
    Client,
    ContaRecebimento,
    EventContract,
    EventLog,
    EventObservation,
    EventPayment,
    EventReimbursement,
    EventRole,
    db,
)

_TZ_SP = ZoneInfo("America/Sao_Paulo")


def _can_edit_event() -> bool:
    """Mesmo gate do POST de /events/<id> (`_CAN_EDIT_EVENT`) — paridade com o Jinja."""
    from app.calendar.routes import _CAN_EDIT_EVENT

    return any(r.name.upper() in _CAN_EDIT_EVENT for r in current_user.roles)


def _can_casting() -> bool:
    """Gate específico das ações de casting que o exigem (ex.: remover cargo)."""
    return any(
        r.name.upper() in (RoleName.CASTING, RoleName.SUPERADMIN) for r in current_user.roles
    )


def _is_superadmin() -> bool:
    """Só superadmin (dispensar/restaurar cargo)."""
    return any(r.name == RoleName.SUPERADMIN for r in current_user.roles)


def _can_manage_sale() -> bool:
    """Gate de nota fiscal: mesmo `can_vendas` de `_handle_update_comercial` (Jinja) — a nota
    fiscal hoje só é criada dentro daquele formulário, gateado a Comercial/Financeiro/Superadmin.
    """
    return any(
        r.name.upper() in (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN)
        for r in current_user.roles
    )


def _pode_trocar_vendedor() -> bool:
    """Trocar o vendedor de um evento que já tem um: Financeiro ou Superadmin (hotfix 215b).

    Paridade com `_handle_update_comercial` (Jinja). A Comercial só preenche o vazio — a regra fica
    em `event_ops.taxa_e_vendedor_negados`, que olha o que está gravado.
    """
    return any(
        r.name.upper() in (RoleName.FINANCEIRO, RoleName.SUPERADMIN) for r in current_user.roles
    )


def _erro_de_taxa_ou_vendedor(event: Any, data: dict) -> Any:
    """403 com os campos que o pedido muda sem poder (hotfix 215b), ou `None` se pode tudo."""
    from app.calendar.event_ops import taxa_e_vendedor_negados

    negados = taxa_e_vendedor_negados(
        event,
        data,
        pode_mudar_taxa=_is_superadmin(),
        pode_trocar_vendedor=_pode_trocar_vendedor(),
    )
    if not negados:
        return None
    return json_error(" ".join(negados.values()), 403, fields=negados)


def _can_confirm() -> bool:
    """Gate de confirmar/desconfirmar o evento: Comercial ou Superadmin (paridade com o Jinja)."""
    return any(
        r.name.upper() in (RoleName.COMERCIAL, RoleName.SUPERADMIN) for r in current_user.roles
    )


def _can_read_cancelamentos() -> bool:
    """Feature 312: a página de Cancelamentos abre para Superadmin e Financeiro pelo papel REAL.
    Não amplia `_CAN_DELETE` — isso daria ao Financeiro excluir e cancelar."""
    return any(r.name.upper() in (RoleName.SUPERADMIN, RoleName.FINANCEIRO) for r in current_user.roles)


def _can_delete() -> bool:
    """Gate de excluir/cancelar o evento (`_CAN_DELETE` = só Superadmin, feature 224)."""
    from app.calendar.routes import _CAN_DELETE

    return any(r.name.upper() in _CAN_DELETE for r in current_user.roles)


def _recusa_do_cancelado(exc: Any) -> Any:
    """A tradução da recusa do núcleo do cancelado (`CancelValidationError`) — fonte única em
    `api_utils.json_recusa_do_cancelado` (feature 312: os outros módulos da API também a usam)."""
    from app.api_utils import json_recusa_do_cancelado

    return json_recusa_do_cancelado(exc)


REMOVER_NO_CANCELADO = "Evento cancelado: quem tira da escala é o Casting."


def _muda_valor(data: dict, chave: str, atual: Any) -> bool:
    """O corpo tenta MUDAR o valor (feature 312)? Ausente, vazio ou igual ao gravado não muda —
    o "Salvar" de hoje sempre manda o cachê, e tirar alguém da escala não pode virar 409 por isso."""
    from app.money import parse_brl

    if data.get(chave) in (None, ""):
        return False
    novo = parse_brl(data[chave])
    return novo is not None and novo != (atual if atual is None else parse_brl(atual))
EXCLUIR_CANCELADO = (
    "Evento cancelado não se exclui: o cancelamento não tem volta. Se foi por engano, recrie o evento."
)
ORCAMENTO_DO_CANCELADO = "O orçamento de um evento cancelado não se aplica nem se troca."


def _recusa_se_cancelado(event: CalendarEvent, *, grupo: bool = False) -> Any | None:
    """A regra única das portas (a)–(h) (FR-047): trava, relê e recusa o cancelado para quem não é
    Superadmin real. `None` = segue o caminho de hoje (no vivo, já sob a trava). `grupo=True` toma
    a T1 do grupo (a aba Comercial, que recongela)."""
    from app.calendar.cancel_ops import CancelValidationError, recusar_se_cancelado

    try:
        recusar_se_cancelado(event, current_user, grupo=grupo)
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return None


def _recusa_do_banco(exc: Exception) -> Any:
    """Rollback e o 409 do deadlock (`tente_de_novo`) ou do UNIQUE (`ja_cancelado`); senão relança."""
    from app.calendar.cancel_ops import traduzir_erro_de_banco

    db.session.rollback()
    recusa = traduzir_erro_de_banco(exc)
    if recusa is None:
        raise exc
    return _recusa_do_cancelado(recusa)


def _resumo_do_cancelado(event: CalendarEvent) -> dict | None:
    """O `ResumoCancelado` com as flags de quem pede — o mesmo do `event.cancelamento` do detalhe."""
    from app.api.agenda_read import serializar_cancelamento

    return serializar_cancelamento(event, current_user, session.get("impersonate_role"))


def _can_request_delete() -> bool:
    """Gate de SOLICITAR a exclusão (`_CAN_REQUEST_DELETE` = Comercial ou Superadmin)."""
    from app.calendar.routes import _CAN_REQUEST_DELETE

    return any(r.name.upper() in _CAN_REQUEST_DELETE for r in current_user.roles)


def _can_create_event() -> bool:
    """Gate de criar evento (`_CAN_CREATE` = Comercial ou Superadmin) — paridade com o Jinja."""
    from app.calendar.routes import _CAN_CREATE

    return any(r.name.upper() in _CAN_CREATE for r in current_user.roles)


def _event_detail_json(event: Any, warnings: list[str] | None = None) -> Any:
    """Serializa o evento atualizado com o RBAC do usuário atual (resposta padrão das escritas).

    Feature 339: `warnings` (avisos não bloqueantes, como a falha do Google ao gravar o título) vai
    junto, no mesmo formato do `PATCH` do evento — chave sempre presente nas portas que a usam.
    """
    impersonate = session.get("impersonate_role")
    result = serialize_event_detail(event, current_user, impersonate)
    if warnings is not None:
        result["warnings"] = warnings
    return jsonify(result)


def _decimal_from_form(raw: str | None) -> Decimal | None:
    """Converte um campo de valor vindo de `multipart/form-data` (feature 153).

    O React envia o número puro (mesma convenção do corpo JSON — Princípio VII: o valor
    formatado em BRL é só de exibição), então o parsing aqui é direto, sem `parse_brl`
    (que espera o formato BRL "1.234,56" usado pelo Jinja).

    Args:
        raw: valor do campo de formulário, ou None.

    Returns:
        O `Decimal` correspondente, ou None se ausente/vazio/inválido.
    """
    if raw is None or not raw.strip():
        return None
    try:
        return Decimal(raw)
    except InvalidOperation:
        return None


@api_bp.route("/roles/<int:role_id>/assign", methods=["POST"])
@api_login_required
def api_assign_role(role_id: int) -> Any:
    """Escala/atualiza/desescala o talento de um cargo (data-model.md).

    Feature 312 (Q10 do dono: "pede para o casting excluir"): no evento cancelado, só Casting e
    Superadmin mexem na vaga, e só para TIRAR o artista — talento, cachê ou transporte no corpo
    caem na trava. A vaga fica, vazia, com o cachê de antes (registro do elenco do cancelado).
    """
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    event = CalendarEvent.query.get(role.event_id)
    data = request.get_json(silent=True) or {}
    cancelado = event is not None and event.is_cancelled
    if cancelado:
        if not _can_casting():
            return json_error(REMOVER_NO_CANCELADO, 403)
        if data.get("talent_id") or _muda_valor(data, "cache_value", role.cache_value) or _muda_valor(
            data, "travel_cache", role.travel_cache
        ):
            return trava_do_cancelado(event)
    elif not _can_edit_event():
        return json_error("Sem permissão", 403)

    is_superadmin = any(r.name == RoleName.SUPERADMIN for r in current_user.roles)

    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.casting_ops import _UNSET, assign_role
    from app.financeiro.valor_fechado_ops import ValorFechadoErro

    # Feature 368: a vaga que já tinha ido ao banco avisa quem salvou.
    avisos: list[str] = []
    try:
        assign_role(
            event,
            role,
            talent_id=data.get("talent_id"),
            # No cancelado o corpo é só `{talent_id: null}`: o cachê gravado fica como está.
            cache_value=role.cache_value if cancelado else data.get("cache_value"),
            # Repasse CONDICIONAL (feature 239): esta tela não edita o adicional de transporte e
            # nunca manda a chave. Passar `data.get(...)` = None fazia o `assign_role` gravar NULL
            # por cima do valor existente a cada "Salvar" — o `_UNSET` é o "não mexe nisso". No
            # cancelado, nunca mexe (312, converge): `{travel_cache: null}` apagava o adicional.
            travel_cache=data["travel_cache"] if "travel_cache" in data and not cancelado else _UNSET,
            actor_name=current_user.name,
            is_superadmin=is_superadmin,
            tz=_TZ_SP,
            autor_id=current_user.id,
            avisos=avisos,
        )
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except ValorFechadoErro as exc:
        db.session.rollback()
        return json_error(exc.mensagem, exc.status, code=exc.codigo)
    return _event_detail_json(event, avisos)


@api_bp.route("/events/<int:event_id>/roles", methods=["POST"])
@api_login_required
def api_add_role(event_id: int) -> Any:
    """Adiciona um cargo ao evento (feature 147)."""
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    data = request.get_json(silent=True) or {}
    character_name = (data.get("character_name") or "").strip()
    if not character_name:
        return json_error("Informe o nome do personagem", 400, {"character_name": "Obrigatório"})

    from app.calendar.casting_ops import add_role

    # Feature 339: a vaga nova pode pôr o nome no título (e no Google); falha do Google volta aqui.
    avisos: list[str] = []
    add_role(
        event,
        character_name=character_name,
        talent_id=data.get("talent_id"),
        cache_value=data.get("cache_value"),
        role_type=data.get("role_type", "character"),
        actor_name=current_user.name,
        tz=_TZ_SP,
        avisos=avisos,
    )
    return _event_detail_json(event, avisos)


@api_bp.route("/roles/<int:role_id>", methods=["DELETE"])
@api_login_required
def api_delete_role(role_id: int) -> Any:
    """Remove um cargo (feature 147). Cargo com convite aceito só sai por superadmin."""
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_casting():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)
    is_superadmin = any(r.name == RoleName.SUPERADMIN for r in current_user.roles)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.casting_ops import delete_role

    avisos: list[str] = []
    removed = delete_role(
        event, role, is_superadmin=is_superadmin, actor_name=current_user.name, tz=_TZ_SP,
        avisos=avisos, autor_id=current_user.id,
    )
    if not removed:
        return json_error("Cargo com convite aceito só pode ser removido pelo Superadmin", 403)
    return _event_detail_json(event, avisos)


@api_bp.route("/roles/<int:role_id>/mesmo-personagem", methods=["POST"])
@api_login_required
def api_mesmo_personagem(role_id: int) -> Any:
    """A vaga marcada como sobrando assume um nome novo do título (feature 390).

    RBAC = `_can_casting()` (Casting e Superadmin): os mesmos que recebem o aviso de vaga a mais.
    Corpo: `{"nome": "<nome como no título>"}`. Recusa da regra → 409 com o motivo.
    """
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_casting():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    nome = ((request.get_json(silent=True) or {}).get("nome") or "").strip()
    if not nome:
        return json_error("Escolha o personagem.", 400)

    from app.calendar import titulo_ops
    from app.constants import now_sp

    try:
        titulo_ops.assumir_nome_do_titulo(
            event, role, nome, autor_nome=current_user.name, autor_papel="Casting", agora=now_sp()
        )
    except titulo_ops.RecusaMesmoPersonagem as exc:
        db.session.rollback()
        return json_error(str(exc), 409)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/invite", methods=["POST"])
@api_login_required
def api_send_invite(role_id: int) -> Any:
    """Reenvia o convite de um cargo com talento (feature 148). No-op se não há talento."""
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)

    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.casting_ops import send_invite

    try:
        send_invite(event, role, actor_name=current_user.name, tz=_TZ_SP)
    except CancelValidationError as exc:  # feature 312 (Q5): o cancelado não convida
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/figurino-done", methods=["POST"])
@api_login_required
def api_figurino_done(role_id: int) -> Any:
    """Marca o figurino de um cargo como separado (feature 148).

    RBAC = `_CAN_EDIT_EVENT` (paridade exata: no Jinja o `figurino_done` é despachado pelo POST
    de `/events/<id>`, gateado por quem pode editar o evento — não só Figurino).
    """
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.casting_ops import set_figurino_done

    set_figurino_done(event, role, actor_name=current_user.name, tz=_TZ_SP)
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/transporte", methods=["POST"])
@api_login_required
def api_marcar_transporte(role_id: int) -> Any:
    """Marca o integrante como responsável pelo transporte fora de SP (feature 239).

    RBAC = `_CAN_EDIT_EVENT` — mesmo gate de quem escala o casting (decisão 4). O marcador só
    existe em evento fora de SP: dentro de SP não há veículo a ratear, então a marcação é
    recusada em vez de virar um teto inflado sem lastro.
    """
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    if event.is_outside_sp is False:
        return json_error("O transporte só vale para evento fora de São Paulo.", 400)
    if event.is_outside_sp is None:
        # Classificação desconhecida (endereço sem CEP e que o Geocoding não resolveu). Quem escala
        # está dizendo que há carro a ratear — a marcação É a classificação (hotfix 239b), e a
        # estimativa de trajeto tenta nascer junto para o teto ter base. Dentro de SP conhecido
        # continua recusado (decisão 4 da 239).
        from app.calendar.routes import _fetch_travel_data
        from app.models import SiteSetting

        event.is_outside_sp = True
        if not event.travel_distance_km:
            _fetch_travel_data(event, SiteSetting.query.get(1))

    from app.calendar.casting_ops import set_transporte

    set_transporte(
        event, role, faz_transporte=True, actor_name=current_user.name, tz=_TZ_SP
    )
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/transporte", methods=["DELETE"])
@api_login_required
def api_desmarcar_transporte(role_id: int) -> Any:
    """Desmarca o responsável pelo transporte (feature 239) — volta do `POST` de mesma rota.

    Sem a guarda de fora-SP do POST: um evento que deixou de ser fora de SP precisa poder
    limpar a marcação que já estava lá.
    """
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(role.event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.casting_ops import set_transporte

    set_transporte(
        event, role, faz_transporte=False, actor_name=current_user.name, tz=_TZ_SP
    )
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/dismiss", methods=["POST"])
@api_login_required
def api_dismiss_role(role_id: int) -> Any:
    """Dispensa um cargo sem talento (feature 108/148). RBAC: só superadmin."""
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _is_superadmin():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(CalendarEvent.query.get(role.event_id))
    if negado:
        return negado
    from app.calendar.casting_ops import dismiss_role

    ok = dismiss_role(role, actor_name=current_user.name, dismissed_by=current_user.id)
    if not ok:
        return json_error("Só é possível dispensar cargos sem talento atribuído", 400)
    event = CalendarEvent.query.get(role.event_id)
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/restore", methods=["POST"])
@api_login_required
def api_restore_role(role_id: int) -> Any:
    """Restaura um cargo dispensado (feature 108/148). RBAC: só superadmin."""
    role = EventRole.query.get(role_id)
    if role is None:
        return json_error("Cargo não encontrado", 404)
    if not _is_superadmin():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(CalendarEvent.query.get(role.event_id))
    if negado:
        return negado
    from app.calendar.casting_ops import restore_role

    restore_role(role, actor_name=current_user.name)
    event = CalendarEvent.query.get(role.event_id)
    return _event_detail_json(event)


# ── Ações de nível-evento (feature 149) ──────────────────────────────────────


@api_bp.route("/events/<int:event_id>/confirm", methods=["POST"])
@api_login_required
def api_toggle_confirm(event_id: int) -> Any:
    """Confirma/desconfirma o evento (feature 149, toggle). RBAC: Comercial ou Superadmin."""
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_confirm():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import toggle_confirmed

    toggle_confirmed(event, actor_name=current_user.name, actor_id=current_user.id, tz=_TZ_SP)
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/logistics", methods=["PATCH"])
@api_login_required
def api_save_logistics(event_id: int) -> Any:
    """Salva a logística do evento (feature 149). RBAC: `_CAN_EDIT_EVENT` (como o POST Jinja)."""
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    data = request.get_json(silent=True) or {}

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import resolve_makeup_location, save_logistics

    save_logistics(
        event,
        makeup_time=data.get("makeup_time", ""),
        makeup_location=resolve_makeup_location(
            data.get("makeup_location"), data.get("makeup_location_custom")
        ),
        departure_time=data.get("departure_time", ""),
        departure_location=data.get("departure_location", ""),
        needs_rehearsal=bool(data.get("needs_rehearsal")),
        actor_name=current_user.name,
        tz=_TZ_SP,
    )
    return _event_detail_json(event)


# ── Observações do evento (feature 150) ──────────────────────────────────────


@api_bp.route("/events/<int:event_id>/observations", methods=["POST"])
@api_login_required
def api_add_observation(event_id: int) -> Any:
    """Adiciona uma observação (texto/link/imagem) ao evento (features 150/153).

    Sem gate de papel (paridade com o `@login_required` do Jinja). Aceita dois content-types:
    JSON para texto/link (inalterado desde a feature 150) e `multipart/form-data` para imagem
    (feature 153, exige arquivo) — endpoint único, sem duplicar rota (Princípio I).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    is_multipart = bool(request.content_type) and request.content_type.startswith("multipart/")
    file_storage = None
    if is_multipart:
        data = request.form
        obs_type = data.get("obs_type")
        file_storage = request.files.get("image")
    else:
        data = request.get_json(silent=True) or {}
        obs_type = data.get("obs_type")

    if obs_type not in ("text", "link", "image"):
        return json_error("Tipo de observação inválido", 400, {"obs_type": "Use texto, link ou imagem"})
    if obs_type == "image" and not (file_storage and file_storage.filename):
        return json_error("Insira a imagem da observação", 400, {"image": "Obrigatório"})

    from app.calendar.observation_ops import add_observation
    from app.calendar.routes import _save_file_upload
    from app.storage import ALLOWED_IMAGE_EXTENSIONS

    # Allowlist estrita de imagem: este endpoint não tem gate de papel, então é o caminho mais
    # barato para plantar um arquivo executável em `/uploads` (mesmo origin das SPAs).
    file_path = (
        _save_file_upload(
            file_storage,
            current_app.config["UPLOAD_EVENT_OBS"],
            "event_obs",
            allowed=ALLOWED_IMAGE_EXTENSIONS,
        )
        if obs_type == "image"
        else None
    )
    if obs_type == "image" and not file_path:
        return json_error(
            "Imagem inválida: envie JPG, PNG, WEBP ou GIF de até 20 MB",
            400,
            {"image": "Formato ou tamanho não aceito"},
        )

    obs = add_observation(
        event,
        obs_type=obs_type,
        content=data.get("content"),
        label=data.get("label"),
        file_path=file_path,
    )
    if obs is None:
        return json_error("Informe o conteúdo da observação", 400, {"content": "Obrigatório"})
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/observations/<int:obs_id>", methods=["DELETE"])
@api_login_required
def api_delete_observation(obs_id: int) -> Any:
    """Remove uma observação do evento (feature 150). Sem gate de papel (paridade com o Jinja)."""
    obs = EventObservation.query.get(obs_id)
    if obs is None:
        return json_error("Observação não encontrada", 404)
    event = CalendarEvent.query.get(obs.event_id)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.observation_ops import delete_observation

    if not delete_observation(event, obs_id):
        return json_error("Observação não encontrada", 404)
    return _event_detail_json(event)


# ── Excluir / sincronizar evento (feature 151) ───────────────────────────────


@api_bp.route("/events/<int:event_id>/impacto-exclusao")
@api_login_required
def api_impacto_exclusao(event_id: int) -> Any:
    """O que será perdido/afetado ao excluir ou cancelar (feature 224). RBAC: `_CAN_DELETE`.

    A tela abre o diálogo com isso: qual das duas ações vai acontecer, quanto a cliente já
    pagou, que comissão está em jogo e quem está escalado. Antes o diálogo só perguntava
    "tem certeza?", e foi assim que um evento com pagamento recebido foi parar no lixo.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    from app.api.agenda_read import _role_flags
    from app.calendar.cancel_ops import CancelValidationError, previa_cancelamento, resumo_impacto

    # Feature 306: `?devolucao=` (com `&venda_nova=`) é a prévia do ato — a mesma conta da
    # execução, sem trava e sem gravar —, e responde só `{efeito}` (contracts §2).
    if "devolucao" in request.args:
        try:
            efeito = previa_cancelamento(
                event,
                request.args.get("devolucao"),
                request.args.get("venda_nova"),
                request.args.get("credito"),
            )
        except CancelValidationError as exc:
            return _recusa_do_cancelado(exc)
        return jsonify({"efeito": efeito})
    flags = _role_flags(current_user, session.get("impersonate_role"))
    return jsonify(resumo_impacto(event, show_financeiro=flags["show_financeiro"]))


@api_bp.route("/events/<int:event_id>", methods=["DELETE"])
@api_login_required
def api_delete_event(event_id: int) -> Any:
    """Exclui o evento do banco **e do Google Agenda** (feature 151). RBAC: só Superadmin (224).

    Recusa com 409 o evento líder de grupo (desagrupar antes) e o evento que tem dinheiro preso
    — esse é caso de cancelamento, não de exclusão: apagar destruiria o pagamento recebido e a
    comissão, que são justamente o lastro da devolução.

    Evento marcado "Sumiu do Google Agenda" (feature 303): 409 com `codigo: "sumiu_do_google"`,
    recusado pelo núcleo. Por isso o 409 de "use o cancelamento" só vale para quem NÃO está
    marcado — senão o marcado com dinheiro levaria o 409 genérico, sem `codigo`, e o satélite
    marcado sem mais nada passaria por `pode_excluir`.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    from app.calendar.cancel_ops import EventoCanceladoError, EventoMarcadoError, pode_excluir
    from app.calendar.routes import _delete_event_flow
    from app.constants import CODIGO_EVENTO_CANCELADO

    # Feature 306 (FR-021): o cancelado não se exclui — antes da condição de "use o cancelamento".
    if event.is_cancelled:
        return json_error(EXCLUIR_CANCELADO, 409, codigo=CODIGO_EVENTO_CANCELADO)
    if not event.is_google_missing and not pode_excluir(event):
        return json_error(
            "Este evento tem venda, pagamento, contrato ou elenco escalado — use o "
            "cancelamento, que preserva o registro e trata a devolução.",
            409,
        )

    from app.calendar import solicitacao_ops

    # Feature 315: quem pediu é respondido depois do commit — o objeto morre nele.
    pedido = solicitacao_ops.pedido_antes_da_exclusao(event)
    try:
        deleted, aviso = _delete_event_flow(
            event,
            actor_name=current_user.name,
            actor_role=", ".join(r.name for r in current_user.roles),
        )
    except EventoCanceladoError as exc:  # cancelado entre o 403 e a trava do núcleo
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except EventoMarcadoError as exc:
        return json_error(exc.message, 409, codigo="sumiu_do_google")
    if not deleted:
        return json_error(
            "Desagrupe os eventos satélites antes de excluir este evento", 409
        )
    solicitacao_ops.responder_na_exclusao(pedido, quem_excluiu_id=current_user.id)
    return jsonify({"ok": True, "aviso": aviso})


@api_bp.route("/events/<int:event_id>/cancelar", methods=["POST"])
@api_login_required
def api_cancelar_evento(event_id: int) -> Any:
    """Cancela o evento: congela, devolve, reconcilia a comissão e tira do Google (features 224/306).

    RBAC: `_can_delete()` (Superadmin real), depois do 404. O corpo e a ordem das recusas são os
    do contracts §1; o núcleo (`cancel_ops.cancelar_evento`) trava, valida, grava e commita. Toda
    recusa sai por uma tradução só, com `fields`, `codigo` e os extras (`max_devolucao`, `dias`).
    O marcado "Sumiu do Google Agenda" passou a ser cancelado (o ato o desmarca).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import CancelValidationError, cancelar_evento

    body = request.get_json(silent=True) or {}
    try:
        resultado = cancelar_evento(event, corpo=body, actor=current_user)
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    return jsonify(
        {
            "ok": True,
            "resumo": _resumo_do_cancelado(resultado["event"]),
            "aviso": resultado["aviso"],
            "google_removido": resultado["google_removido"],
            "gasto_id": resultado["gasto_id"],
            # Feature 306, H5: os dias que o ato cancelou e, na passagem, o novo 1º dia.
            "dias_cancelados": resultado["dias_cancelados"],
            "venda_passou_para": resultado["venda_passou_para"],
            # H6: os ensaios que caíram e quantos foram avisados (e-mail, Ensaio, Casting).
            "ensaios_cancelados": resultado["ensaios_cancelados"],
            "avisados": resultado["avisados"],
            # Feature 400: o crédito que nasceu, já com os dados do certificado.
            "credito": resultado["credito"],
        }
    )


@api_bp.route("/events/<int:event_id>/devolucao", methods=["PATCH"])
@api_login_required
def api_alterar_devolucao(event_id: int) -> Any:
    """Altera o total devolvido à cliente de um cancelado (feature 306, FR-017; contracts §3).

    RBAC: `pode_editar_venda_do_cancelado` (Superadmin pelo papel real, a régua de
    `_can_delete()`), depois do 404. Corpo `{devolucao_total, nome?, pix?, observacao?,
    imposto_retido?}`. Responde `{ok, resumo}`.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import (
        CancelValidationError,
        alterar_devolucao,
        pode_editar_venda_do_cancelado,
    )

    if not pode_editar_venda_do_cancelado(current_user):
        return json_error("Sem permissão", 403)
    body = request.get_json(silent=True) or {}
    try:
        alterar_devolucao(event, corpo=body, actor=current_user)
        db.session.commit()
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    return jsonify({"ok": True, "resumo": _resumo_do_cancelado(event)})


@api_bp.route("/events/<int:event_id>/motivo-cancelamento", methods=["PATCH"])
@api_login_required
def api_editar_motivo_cancelamento(event_id: int) -> Any:
    """Troca o texto do motivo de um cancelado, no ato inteiro e no histórico (feature 306b).

    RBAC: `pode_editar_motivo_do_cancelado` (Superadmin ou Comercial pelo papel real), depois do
    404. Corpo `{motivo}`. Responde `{ok, motivo, eventos}` (os dias que receberam o texto).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import (
        CancelValidationError,
        editar_motivo_do_cancelado,
        pode_editar_motivo_do_cancelado,
    )

    if not pode_editar_motivo_do_cancelado(current_user):
        return json_error("Sem permissão", 403)
    body = request.get_json(silent=True) or {}
    try:
        eventos = editar_motivo_do_cancelado(event, corpo=body, actor=current_user)
        db.session.commit()
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    return jsonify({"ok": True, "motivo": event.cancellation_reason, "eventos": eventos})


@api_bp.route("/events/<int:event_id>/multas", methods=["POST"])
@api_login_required
def api_lancar_multas(event_id: int) -> Any:
    """Lança a multa ao elenco depois do cancelamento (feature 306, FR-072; contracts §4).

    RBAC: só o Superadmin real (`pode_editar_venda_do_cancelado`), como as outras correções do
    cancelado. Corpo `{"multas": [{"elenco_id", "valor"}]}`, pelas linhas do elenco do ato; cada
    multa vira um Gasto Extra aprovado, a pagar ao artista, com a data de hoje. Resposta: o resumo e
    os ids dos gastos.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import (
        CancelValidationError,
        lancar_multas_do_cancelado,
        pode_editar_venda_do_cancelado,
    )

    if not pode_editar_venda_do_cancelado(current_user):
        return json_error("Sem permissão", 403)
    body = request.get_json(silent=True) or {}
    try:
        gastos = lancar_multas_do_cancelado(event, corpo=body, actor=current_user)
        db.session.commit()
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    return jsonify({"ok": True, "resumo": _resumo_do_cancelado(event), "gastos": gastos})


@api_bp.route("/events/<int:event_id>/devolver-ao-google", methods=["POST"])
@api_login_required
def api_devolver_ao_google(event_id: int) -> Any:
    """Devolve ao Google Agenda um evento marcado "Sumiu do Google Agenda" (feature 303).

    RBAC: `_can_delete()` (só Superadmin), depois do 404 — a ordem dos vizinhos. Corpo vazio.
    Responde o detalhe do evento mais `devolucao_google: {resultado}`; recusa com o `codigo` do
    contrato: 409 para estado (cancelado, não marcado, venda virtual, sem data, ambiente travado),
    502 quando o Google não confirma.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    from app.calendar import sumico_ops

    try:
        feito = sumico_ops.devolver_ao_google(event_id, actor=current_user)
    except sumico_ops.DevolverAoGoogleError as exc:
        if exc.codigo == sumico_ops.CODIGO_INEXISTENTE:
            return json_error("Evento não encontrado", 404)
        do_google = {
            sumico_ops.CODIGO_GOOGLE_INCONCLUSIVO,
            sumico_ops.CODIGO_GOOGLE_DESCONECTADO,
            sumico_ops.CODIGO_GOOGLE_RECUSOU,
        }
        return json_error(exc.message, 502 if exc.codigo in do_google else 409, codigo=exc.codigo)

    # `_event_detail_json` já devolve `Response`: a chave extra entra no dict antes (molde da
    # criação de evento).
    result = serialize_event_detail(feito["event"], current_user, session.get("impersonate_role"))
    result["devolucao_google"] = {"resultado": feito["resultado"]}
    return jsonify(result)


@api_bp.route("/events/<int:event_id>/pedido-cancelamento", methods=["POST"])
@api_bp.route("/events/<int:event_id>/solicitar-exclusao", methods=["POST"])
@api_login_required
def api_solicitar_exclusao(event_id: int) -> Any:
    """O Comercial pede o cancelamento; só o Superadmin decide (features 224 e 315).

    RBAC: Comercial ou Superadmin pelo papel real (`_can_request_delete`). Corpo (contracts):
    `{motivo, alcance?, devolucao: {modo, valor?, nome?, pix?}, venda_nova?}`. O caminho velho
    (`/solicitar-exclusao`, o bundle de antes do deploy) aceita o corpo só com o motivo. Recusas
    pelo envelope do cancelado (`codigo`: cancelado, ensaio, cache_pago, pedido_pendente; 400 por
    campo). 200: o detalhe do evento.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_request_delete():
        return json_error("Sem permissão", 403)

    from app.calendar import solicitacao_ops
    from app.calendar.cancel_ops import CancelValidationError

    caminho_velho = bool(request.url_rule and request.url_rule.rule.endswith("/solicitar-exclusao"))
    try:
        solicitacao_ops.solicitar(
            event, request.get_json(silent=True), current_user, caminho_velho=caminho_velho
        )
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return jsonify(serialize_event_detail(event, current_user, session.get("impersonate_role")))


@api_bp.route("/events/<int:event_id>/pedido-cancelamento", methods=["DELETE"])
@api_bp.route("/events/<int:event_id>/solicitar-exclusao", methods=["DELETE"])
@api_login_required
def api_recusar_solicitacao(event_id: int) -> Any:
    """O Superadmin recusa o pedido de cancelamento (features 224 e 315). Corpo: `{motivo?}`.

    RBAC: só Superadmin pelo papel real (`_can_delete`) — o autor do pedido também leva 403 (Q5 = D).
    409 `sem_pedido` quando outra decisão já fechou o pedido. 200: o detalhe do evento.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_delete():
        return json_error("Sem permissão", 403)

    from app.calendar import solicitacao_ops
    from app.calendar.cancel_ops import CancelValidationError

    body = request.get_json(silent=True) or {}
    try:
        solicitacao_ops.recusar(event, actor=current_user, motivo=body.get("motivo") or "")
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return jsonify(serialize_event_detail(event, current_user, session.get("impersonate_role")))


@api_bp.route("/events/cancelamentos")
@api_login_required
def api_listar_cancelamentos() -> Any:
    """A página de Cancelamentos: pedidos pendentes + eventos cancelados (features 224 e 312).

    RBAC: Superadmin ou Financeiro pelo papel real (feature 312 — a leitura; excluir, cancelar e
    alterar devolução continuam só do Superadmin, `_can_delete`). Filtros `?mes=AAAA-MM` e
    `?devolucao=nao_pago|no_banco|pago|sem`; valor inválido → 400 no campo.
    """
    if not _can_read_cancelamentos():
        return json_error("Sem permissão", 403)

    from app.api.agenda_read import _role_flags
    from app.calendar.cancel_ops import FILTROS_DEVOLUCAO, listar_cancelamentos

    erros: dict[str, str] = {}
    mes = None
    raw_mes = (request.args.get("mes") or "").strip()
    if raw_mes:
        try:
            mes = datetime.strptime(raw_mes, "%Y-%m").date()
        except ValueError:
            erros["mes"] = "Use o mês no formato AAAA-MM."
        else:
            # Converge (312): `9999-12` passa no formato e estourava no limite do mês (500).
            if not 2000 <= mes.year <= 2999:
                erros["mes"] = "Use um mês entre 2000 e 2999."
                mes = None
    devolucao = (request.args.get("devolucao") or "").strip() or None
    if devolucao and devolucao not in FILTROS_DEVOLUCAO:
        erros["devolucao"] = "Situação da devolução desconhecida."
    if erros:
        return json_error("Corrija os filtros.", 400, fields=erros)
    impersonate = session.get("impersonate_role")
    flags = _role_flags(current_user, impersonate)
    return jsonify(
        listar_cancelamentos(
            flags=flags,
            mes=mes,
            devolucao=devolucao,
            usuario=current_user,
            impersonando=bool(impersonate),
        )
    )


@api_bp.route("/events/<int:event_id>/sync", methods=["POST"])
@api_login_required
def api_sync_event(event_id: int) -> Any:
    """Sincroniza um evento com o Google Calendar (feature 151). Sem gate de papel (paridade).

    Confere o evento no Google antes de mexer (feature 303): se ele não existe mais lá, responde
    409 e não altera nada — marcado ou não.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.routes import _sync_single_event_flow

    # O ator vai para o histórico quando o "Sincronizar" retira a marca de um evento que voltou
    # ao Google (303) — o mesmo par de `_delete_event_flow`.
    status = _sync_single_event_flow(
        event,
        actor_name=current_user.name,
        actor_role=", ".join(r.name for r in current_user.roles),
    )
    if status == "no_google_id":
        return json_error("Evento sem ID do Google Calendar — não é possível sincronizar", 400)
    if status == "ausente_no_google":
        return json_error("Este evento não está mais no Google Agenda. Nada foi alterado.", 409)
    if status == "not_found":
        return json_error("Não foi possível buscar o evento no Google Calendar", 502)
    return _event_detail_json(event)


# ── Criar evento (feature 152) ───────────────────────────────────────────────


def _dados_da_nota(body: dict) -> tuple[Any, dict[str, str]]:
    """Feature 323 — a chave `nota` do corpo, validada. Ausente = `None` (não mexe no gravado:
    a tela aberta antes do deploy não manda a chave). Devolve `(dados, erros_por_campo)`."""
    from app.calendar.pedido_de_nota_ops import NotaInvalida, ler_dados_da_nota

    try:
        return ler_dados_da_nota(body.get("nota")), {}
    except NotaInvalida as exc:
        return None, exc.fields


def _erro_de_documento_da_nota(
    event: CalendarEvent | None, data: dict, dados_nota: Any, *, card_comercial: bool = False
) -> dict[str, str]:
    """Feature 342 — pedir nota exige o CNPJ ou CPF de quem recebe, nas três portas da venda.

    A criação e o "Editar tudo" definem os clientes no mesmo corpo (vale o contratante que vai
    ficar); o card Comercial não mexe neles (vale o do evento). A regra, e por que o pedido antigo
    sem documento continua salvando, está em `pedido_de_nota_ops.erro_de_documento`.
    """
    from app.calendar import pedido_de_nota_ops

    return pedido_de_nota_ops.erro_de_documento(
        event,
        com_nota=bool(data.get("with_invoice")),
        dados=dados_nota,
        contratante_id=pedido_de_nota_ops.contratante_do_corpo(data.get("client_pairs") or []),
        usar_contratante_do_evento=card_comercial,
    )


def _client_pairs_from_json(raw: list) -> list[tuple[int, str]]:
    """Normaliza clientes vindos do corpo JSON — mesma regra de `_parse_client_pairs` (routes.py):
    dedup por cliente, ids inexistentes ignorados, relação fora da lista vira "Outros".
    """
    pairs: list[tuple[int, str]] = []
    seen: set[int] = set()
    for item in raw:
        cid = item.get("client_id")
        if not isinstance(cid, int) or cid in seen or Client.query.get(cid) is None:
            continue
        rel = (item.get("relation") or "Contratante").strip()
        if rel not in CLIENT_RELATION_TIPOS:
            rel = "Outros"
        seen.add(cid)
        pairs.append((cid, rel))
    return pairs


def _guarda_formulario_da_criacao(form_response_id: Any) -> Any:
    """409 quando o formulário da criação já tem evento; bloqueia a linha até o commit (298).

    Devolve a resposta de erro, ou ``None`` para seguir. Id ausente ou inválido não é assunto
    desta guarda: segue, e o núcleo de criação ignora o que não existir.
    """
    if form_response_id is None:
        return None
    try:
        fid = int(form_response_id)
    except (TypeError, ValueError):
        return None
    from app.formularios.formularios_ops import FormularioJaTemDestino, bloquear_formulario

    fr = bloquear_formulario(fid)
    if fr is not None and fr.event_id is not None:
        return json_error(FormularioJaTemDestino.MENSAGEM, 409, event_id=fr.event_id)
    return None


def _build_create_event_data(body: dict) -> dict:
    """Converte o corpo JSON de `POST /api/events` no `data` esperado pelo núcleo de criação
    (feature 152, `app/calendar/routes.py`). Sem nenhum campo de arquivo — money/ids já vêm como
    número do React (Princípio VII), sem precisar de `parse_brl`.
    """
    characters = [
        {
            "name": (c.get("name") or "").strip(),
            "figurino_sheet_id": c.get("figurino_sheet_id"),
            "cache_value": c.get("cache_value"),
            "needs_makeup": bool(c.get("needs_makeup")),
            "is_singer": bool(c.get("is_singer")),
            "talent_id": c.get("talent_id"),
        }
        for c in body.get("characters") or []
    ]
    observations = [
        {
            "obs_type": o.get("obs_type"),
            "content": o.get("content") or "",
            "label": o.get("label") or "",
            "file_path": None,
        }
        for o in body.get("observations") or []
        if o.get("obs_type") in ("text", "link")
    ]
    sale_date_raw = body.get("sale_date")
    payment_due_raw = body.get("payment_due_date")

    from app.calendar.event_ops import aplicar_valor_a_definir

    data = {
        "title": (body.get("title") or "").strip(),
        "event_type": (body.get("event_type") or "").strip(),
        "date_str": body.get("date") or "",
        "start_str": body.get("start") or "",
        "end_str": body.get("end") or "",
        "location": (body.get("location") or "").strip(),
        "description": (body.get("description") or "").strip(),
        "needs_rehearsal": bool(body.get("needs_rehearsal")),
        "sale_value": body.get("sale_value"),
        "sale_value_gross": body.get("sale_value_gross"),
        # Feature 299: a marca não é gravada — com ela, a venda nasce vazia ("a definir").
        "valor_a_definir": bool(body.get("valor_a_definir")),
        "transport_value": body.get("transport_value"),
        "acrescimo_value": body.get("acrescimo_value"),
        "with_invoice": bool(body.get("with_invoice")),
        "invoice_filename": None,
        "is_cortesia_permuta": bool(body.get("is_cortesia_permuta")),
        "seller_id": body.get("seller_id"),
        "sale_date": date.fromisoformat(sale_date_raw) if sale_date_raw else None,
        "payment_method": body.get("payment_method") or None,
        "payment_installments": body.get("payment_installments"),
        "payment_due_date": date.fromisoformat(payment_due_raw) if payment_due_raw else None,
        "orcamento_history_id": body.get("orcamento_history_id"),
        # Feature 348: a frente da venda e a conversa de onde ela veio (contrato da 349). Validadas em
        # `_erros_da_origem`, antes do Google.
        "frente": body.get("frente"),
        "conversa_id": body.get("conversa_id"),
        "duracao": str(body.get("duracao") or "1"),
        # Feature 305: sem a chave, a criação deduz a duração do BV pelo valor ou pela agenda — o
        # "1h" acima existe para os cachês e esconderia que ninguém escolheu.
        "duracao_informada": body.get("duracao") not in (None, ""),
        "characters": characters,
        "orc_caches": body.get("orc_caches") or [],
        # Feature 305: a lista do navegador nunca é gravada (o núcleo também ignora); o BV vem do
        # orçamento, e de quem recebe e do PIX abaixo.
        "acrescimos": [],
        "bv_recipient": body.get("bv_recipient"),
        "bv_pix": body.get("bv_pix"),
        "coordinator_talent_id": body.get("coordinator_talent_id"),
        "client_pairs": _client_pairs_from_json(body.get("clients") or []),
        "form_response_id": body.get("form_response_id"),
        "has_reembolso": bool(body.get("has_reembolso")),
        "reembolso_description": (body.get("reembolso_description") or "").strip(),
        "reembolso_amount": body.get("reembolso_amount"),
        "reembolso_invoice_file_path": None,
        "observations": observations,
    }
    aplicar_valor_a_definir(data)
    return data


def _horas_do_corpo(data: dict) -> int | None:
    """Horas do evento pelo início e fim do corpo (o evento ainda não existe), arredondadas."""
    try:
        h0, m0 = (int(x) for x in str(data.get("start_str") or "").split(":")[:2])
        h1, m1 = (int(x) for x in str(data.get("end_str") or "").split(":")[:2])
    except (TypeError, ValueError):
        return None
    minutos = (h1 * 60 + m1) - (h0 * 60 + m0)
    if minutos <= 0:
        minutos += 24 * 60
    return max(1, round(minutos / 60))


def _recusa_do_bv_da_criacao(data: dict) -> Any:
    """B8 na criação (feature 305): 400 com os campos quando o evento vai nascer com BV sem quem
    recebe ou sem PIX; `None` quando pode seguir. Pergunta à mesma função que a gravação usa."""
    orc_id = data.get("orcamento_history_id")
    if not orc_id:
        return None
    from app import db
    from app.calendar.orcamento_evento_ops import (
        MENSAGEM_PIX,
        bv_vai_nascer,
        deduzir_duracao,
        erros_do_bv,
    )
    from app.calendar.routes import _parse_duracao
    from app.models import OrcamentoHistory

    entry = db.session.get(OrcamentoHistory, orc_id)
    if entry is None:
        return json_error("Orçamento não encontrado.", 404)
    if data.get("duracao_informada", True):
        duracao = _parse_duracao(data.get("duracao")) or 1
    else:
        duracao, _origem = deduzir_duracao(
            entry,
            bruto=data.get("sale_value_gross") or data.get("sale_value"),
            horas_agenda=_horas_do_corpo(data),
        )
    vai_nascer = bv_vai_nascer(
        entry,
        venda=data.get("sale_value"),
        cortesia=bool(data.get("is_cortesia_permuta")),
        duracao=duracao,
        nota=bool(data.get("with_invoice")),
    )
    if not vai_nascer:
        return None
    erros = erros_do_bv(data.get("bv_recipient"), data.get("bv_pix"))
    return json_error(MENSAGEM_PIX, 400, fields=erros) if erros else None


def _erros_da_origem(data: dict) -> dict[str, str]:
    """Feature 348 — a frente e a conversa da criação, validadas antes do Google (nada nasce órfão).

    Normaliza ``data["frente"]`` (vazio vira ``None``). A conversa só é conferida: quem grava é o núcleo
    (`origem_ops.ao_criar_evento`).
    """
    from app.calendar import frente_ops
    from app.conversas import origem_ops

    erros: dict[str, str] = {}
    try:
        data["frente"] = frente_ops.validar(data.get("frente"))
    except frente_ops.FrenteInvalida as exc:
        erros["frente"] = str(exc)
    if data.get("conversa_id") is not None:
        try:
            origem_ops.conversa_ou_erro(data["conversa_id"])
        except origem_ops.ConversaNaoEncontrada as exc:
            erros["conversa_id"] = str(exc)
    return erros


def _erros_da_frente_na_venda(data: dict, event: CalendarEvent) -> dict[str, str]:
    """Feature 348 — a frente na aba Comercial, só quando o corpo traz a chave (o bundle antigo não traz).

    Frente fora da lista é recusada; venda de verdade sem frente nenhuma (nem no corpo nem gravada) também:
    é o que impede o social sem a palavra certa de cair em festas. ``None`` no corpo não apaga a gravada.
    """
    if "frente" not in data:
        return {}
    from app.calendar import frente_ops

    try:
        data["frente"] = frente_ops.validar(data["frente"])
    except frente_ops.FrenteInvalida as exc:
        return {"frente": str(exc)}
    cortesia = bool(data.get("is_cortesia_permuta"))
    if frente_ops.falta_na_venda(data["frente"] or event.frente, data.get("sale_value"), cortesia):
        return {"frente": frente_ops.TEXTO_FRENTE_OBRIGATORIA}
    return {}


@api_bp.route("/events", methods=["POST"])
@api_login_required
def api_create_event() -> Any:
    """Cria um evento novo (feature 152). RBAC: `_CAN_CREATE` (Comercial/Superadmin).

    Corpo JSON sem nenhum campo de arquivo (nota fiscal/contrato/comprovantes/reembolso/
    observação-imagem ficam fora nesta fatia — só o Jinja lida com upload). Sucesso devolve o
    evento no formato de leitura da 145 + `warnings` (conflitos de agenda de talento
    pré-escalado, se houver).
    """
    if not _can_create_event():
        return json_error("Sem permissão", 403)

    body = request.get_json(silent=True) or {}

    # Feature 298: "Criar evento a partir do formulário" com um formulário que já tem evento é
    # recusado ANTES de tudo — antes da validação e, sobretudo, antes do Google. O formulário fica
    # BLOQUEADO (`FOR UPDATE`) até o commit do `_create_event_core`: dois cliques, ou duas pessoas,
    # não passam juntos pela guarda e não deixam uma festa duplicada na Agenda. Custo aceito: a
    # linha fica presa durante a chamada ao Google (~1 s). Nada comita entre aqui e o núcleo.
    guarda = _guarda_formulario_da_criacao(body.get("form_response_id"))
    if guarda is not None:
        return guarda

    data = _build_create_event_data(body)

    from app.calendar.routes import _validate_event_core

    data["nota"], erros_nota = _dados_da_nota(body)
    erros_nota = erros_nota or _erro_de_documento_da_nota(None, data, data["nota"])
    errors = {**_validate_event_core(data), **erros_nota, **_erros_da_origem(data)}
    if errors:
        return json_error("Corrija os campos destacados", 400, fields=errors)

    # Feature 349: a conversa de origem ("Criar evento" na conversa) é conferida antes do Google — a recusa não
    # deixa evento órfão na Agenda. O vínculo é gravado depois do núcleo, num ponto único (`fechamento_ops`).
    from app.conversas import fechamento_ops
    from app.conversas.recusa import Recusa

    try:
        conversa_de_origem = fechamento_ops.conversa_para_evento(body.get("conversa_id"))
    except Recusa as exc:
        return json_error(exc.mensagem, exc.status, fields=exc.fields, codigo=exc.codigo)

    # Prefixo "(TIPO)" do título: a normalização virou `build_gc_title` em `event_ops`
    # (feature 239), para a criação e as duas telas de edição usarem a MESMA regra — o sync do
    # Google deriva o tipo desse prefixo.
    from app.calendar.event_ops import build_gc_title
    from app.calendar.routes import CALENDAR_ID, _build_start_end
    from app.calendar.routes import insert_event as _insert_event

    gc_title = build_gc_title(data["title"], data["event_type"])
    d = date.fromisoformat(data["date_str"])
    st, et = _build_start_end(d, data["start_str"], data["end_str"])

    # Feature 273: 1:1 entre eventos vivos também na criação — "Criar evento" duas vezes no mesmo
    # orçamento gerava dois eventos apontando para ele (e o histórico mostrava um qualquer).
    # Antes do Google, para não deixar um evento órfão na Agenda.
    orc_id = data.get("orcamento_history_id")
    if orc_id:
        from app.calendar.orcamento_evento_ops import outro_evento_vivo_do_orcamento

        outro = outro_evento_vivo_do_orcamento(orc_id, exceto_event_id=None)
        if outro is not None:
            return json_error(
                f"Este orçamento já virou o evento #{outro.id} ({outro.title}). "
                "Abra-o pelo histórico (Ver evento) ou cancele-o antes de criar outro.",
                409,
                event_id=outro.id,
            )

    # Feature 305 (B8): evento que vai nascer com BV exige quem recebe e o PIX — antes do Google,
    # para a recusa não deixar evento órfão na Agenda.
    recusa_bv = _recusa_do_bv_da_criacao(data)
    if recusa_bv is not None:
        return recusa_bv

    try:
        created = _insert_event(
            CALENDAR_ID, gc_title, st, et,
            description=data["description"], location=data["location"],
        )
    except Exception:
        return json_error(
            "Não foi possível criar o evento na Agenda do Google agora. "
            "Verifique a conexão e tente novamente.",
            502,
        )

    from app.calendar.routes import _create_event_core
    from app.formularios.formularios_ops import FormularioJaTemDestino

    try:
        event, conflicts = _create_event_core(
            data,
            google_event_id=created["id"],
            gc_title=gc_title,
            actor_name=current_user.name,
            actor_id=current_user.id,
            actor_role=", ".join(r.name for r in current_user.roles),
        )
    except FormularioJaTemDestino as exc:
        # Defesa: com o formulário bloqueado pela guarda acima, isto não deveria acontecer.
        from app import db

        db.session.rollback()
        current_app.logger.error(
            "[agenda] formulário %s ganhou destino durante a criação; evento Google %s órfão",
            data.get("form_response_id"), created.get("id"))
        return json_error(exc.message, 409)

    if conversa_de_origem is not None:
        # O núcleo já comitou o evento: o vínculo com a conversa vem numa transação curta logo depois (a ficha da
        # conversa entre as clientes e a perda apagada; a 348 grava `conversa_id` no mesmo ponto).
        from app import db

        fechamento_ops.ligar_evento_a_conversa(event, conversa_de_origem)
        db.session.commit()

    impersonate = session.get("impersonate_role")
    result = serialize_event_detail(event, current_user, impersonate)
    result["warnings"] = conflicts
    return jsonify(result), 201


def _build_update_event_data(body: dict) -> dict:
    """Converte o corpo JSON de `PATCH /api/events/<id>` no `data` esperado por
    `event_ops.update_event_core()` (feature 184). Mesmo formato de `_build_create_event_data`,
    sem os campos exclusivos de criação (`orcamento_history_id`, `duracao`, `orc_caches`,
    `acrescimos`, reembolso, observações) e com `role_id` por personagem, usado para reconciliar
    o elenco em vez de substituí-lo.
    """
    characters = [
        {
            "role_id": c.get("role_id"),
            "name": (c.get("name") or "").strip(),
            "figurino_sheet_id": c.get("figurino_sheet_id"),
            "cache_value": c.get("cache_value"),
            "needs_makeup": bool(c.get("needs_makeup")),
            "is_singer": bool(c.get("is_singer")),
            "talent_id": c.get("talent_id"),
        }
        for c in body.get("characters") or []
    ]
    sale_date_raw = body.get("sale_date")
    payment_due_raw = body.get("payment_due_date")

    from app.calendar.event_ops import aplicar_valor_a_definir

    data = {
        "title": (body.get("title") or "").strip(),
        "event_type": (body.get("event_type") or "").strip(),
        "date_str": body.get("date") or "",
        "start_str": body.get("start") or "",
        "end_str": body.get("end") or "",
        "location": (body.get("location") or "").strip(),
        "description": (body.get("description") or "").strip(),
        "needs_rehearsal": bool(body.get("needs_rehearsal")),
        "sale_value": body.get("sale_value"),
        "sale_value_gross": body.get("sale_value_gross"),
        "valor_a_definir": bool(body.get("valor_a_definir")),
        "transport_value": body.get("transport_value"),
        "acrescimo_value": body.get("acrescimo_value"),
        "with_invoice": bool(body.get("with_invoice")),
        "is_cortesia_permuta": bool(body.get("is_cortesia_permuta")),
        "seller_id": body.get("seller_id"),
        "sale_date": date.fromisoformat(sale_date_raw) if sale_date_raw else None,
        "payment_method": body.get("payment_method") or None,
        "payment_installments": body.get("payment_installments"),
        "payment_due_date": date.fromisoformat(payment_due_raw) if payment_due_raw else None,
        "characters": characters,
        "coordinator_talent_id": body.get("coordinator_talent_id"),
        "client_pairs": _client_pairs_from_json(body.get("clients") or []),
        "form_response_id": body.get("form_response_id"),
    }
    aplicar_valor_a_definir(data)
    return data


@api_bp.route("/events/<int:event_id>", methods=["PATCH"])
@api_login_required
def api_update_event(event_id: int) -> Any:
    """Atualiza em bloco os campos centrais de um evento existente (feature 184). RBAC: mesmo
    nível de `_can_create_event()` (Comercial/Superadmin) — o corpo cobre os mesmos campos
    financeiros sensíveis da criação. Núcleo em `event_ops.update_event_core()`.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_create_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    body = request.get_json(silent=True) or {}
    data = _build_update_event_data(body)

    from app.calendar.routes import _validate_event_core

    # Feature 299: o valor gravado deixa o evento de R$ 0,01 salvar outras mudanças, e o outro
    # evento de um grupo não valida (nem grava) nada da venda.
    errors = _validate_event_core(
        data,
        valor_atual=event.sale_value,
        bruto_atual=event.sale_value_gross,
        satelite=event.is_satellite,
    )
    dados_nota, erros_nota = _dados_da_nota(body)
    erros_nota = erros_nota or _erro_de_documento_da_nota(event, data, dados_nota)
    errors = {**errors, **erros_nota}
    if errors:
        return json_error("Corrija os campos destacados", 400, fields=errors)

    # Feature 306: no cancelado, a edição completa não corrige venda — para todos os papéis (a
    # correção do Superadmin é pela aba Comercial, que recongela). Os outros campos salvam.
    # Os dados da nota (323) são da venda e entram na mesma régua.
    from app.calendar.event_ops import venda_mudaria
    from app.calendar.pedido_de_nota_ops import dados_mudariam
    from app.constants import CODIGO_EVENTO_CANCELADO

    if event.is_cancelled and (venda_mudaria(event, data) or dados_mudariam(event, dados_nota)):
        return json_error(
            "Evento cancelado: corrija os dados de venda pela aba Comercial.",
            409,
            codigo=CODIGO_EVENTO_CANCELADO,
        )

    # Hotfix 215b: a edição completa também grava o vendedor (`_gravar_venda_da_edicao`). No
    # satélite a venda não é gravada, então não há o que recusar.
    if not event.is_satellite:
        negado = _erro_de_taxa_ou_vendedor(event, data)
        if negado is not None:
            return negado

    from app.calendar.event_ops import (
        EventCoreUpdateBlocked,
        EventTypeChangeBlocked,
        update_event_core,
    )
    from app.formularios.formularios_ops import FormularioJaTemDestino, bloquear_formulario

    # Feature 298: pré-contrato de OUTRO evento é recusado antes de qualquer gravação (antes era
    # ignorado em silêncio no meio do núcleo). O núcleo também recusa, como defesa.
    fid = data.get("form_response_id")
    if fid is not None:
        fr = bloquear_formulario(fid)
        if fr is not None and fr.event_id not in (None, event.id):
            return json_error(FormularioJaTemDestino.MENSAGEM, 409)

    # Por injeção, não import: `event_ops` não pode depender de `app.financeiro` (a régua de 9
    # ramos da comissão é do outro domínio). Mesmo contrato do endpoint estreito `/comercial`.
    from app.api.agenda_read import _role_flags
    from app.financeiro.routes import _sync_commission_payment

    try:
        warnings = update_event_core(
            event,
            data,
            is_superadmin=_is_superadmin(),
            actor_name=current_user.name,
            tz=_TZ_SP,
            sincronizar_comissao=_sync_commission_payment,
            dados_nota=dados_nota,
            pedida_por_id=current_user.id,
            # Feature 339: quem trocou fica fora do próprio aviso (FR-033).
            autor_id=current_user.id,
            # Hotfix 356: a MESMA regra que decide se o cachê sai na leitura (`show_casting`, com o
            # "Ver como"). Quem não recebeu o cachê na tela devolve vazio, e vazio não é "zerar".
            pode_ver_cache=_role_flags(current_user, session.get("impersonate_role"))["show_casting"],
        )
    except EventCoreUpdateBlocked as exc:
        return json_error(exc.message, 409)
    # Troca de tipo desfeita porque o título novo não chegou à Agenda (feature 239): o resto do
    # salvamento ficou gravado, mas o usuário precisa saber que o tipo continua o de antes —
    # sair de SHOW apaga ensaio e vaga de som para sempre e não pode rodar "no escuro".
    except EventTypeChangeBlocked as exc:
        return json_error(exc.message, 409)
    except FormularioJaTemDestino as exc:
        from app import db

        db.session.rollback()
        return json_error(exc.message, 409)

    result = _event_detail_json(event).get_json()
    result["warnings"] = warnings
    return jsonify(result)


# ── Edição pontual por bloco da tela de detalhe (feature 215) ────────────────
# A tela de abas edita cada bloco onde ele é exibido. Estes endpoints são o recorte estreito
# do PATCH em bloco acima: cada um valida e grava SÓ o seu conjunto de campos, então salvar o
# cabeçalho nunca mexe no elenco e salvar os valores nunca mexe nos clientes.


@api_bp.route("/events/<int:event_id>/basico", methods=["PATCH"])
@api_login_required
def api_update_event_basics(event_id: int) -> Any:
    """Título, tipo, data/horário, local e descrição (feature 215).

    RBAC igual ao PATCH em bloco (`_can_create_event`): mudar a data de um evento tem o mesmo
    peso comercial de criá-lo. Reusa `_validate_event_core` para o mesmo mapa de erros por
    campo que o formulário grande devolve.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_create_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    body = request.get_json(silent=True) or {}
    data = {
        "title": (body.get("title") or "").strip(),
        "event_type": (body.get("event_type") or "").strip(),
        "date_str": body.get("date") or "",
        "start_str": body.get("start") or "",
        "end_str": body.get("end") or "",
        "location": (body.get("location") or "").strip(),
        # Chave ausente = "não mexa na descrição". Ela é o HTML que também vive no Google
        # Agenda: um corpo sem o campo (ou de um cliente que não edita descrição) não pode
        # apagá-la de raspão — mesma cautela que a tela de edição em bloco já documenta.
        "description": (
            (body.get("description") or "").strip()
            if "description" in body
            else (event.description or "")
        ),
    }

    from app.calendar.routes import _validate_event_core

    errors = _validate_event_core(data)
    # `_validate_event_core` também cobre campos financeiros que este endpoint não recebe —
    # só os erros do recorte de cabeçalho importam aqui.
    errors = {k: v for k, v in errors.items() if k in ("title", "event_date", "event_time")}
    if errors:
        return json_error("Corrija os campos destacados", 400, fields=errors)

    from app.calendar.event_ops import EventTypeChangeBlocked, update_event_basics

    try:
        warnings = update_event_basics(
            event, data, actor_name=current_user.name, tz=_TZ_SP, autor_id=current_user.id
        )
    # Mesma trava do PATCH em bloco: sem o título novo no Google, a troca de tipo é desfeita e
    # devolvida como erro em vez de rodar a parte irreversível às cegas (feature 239).
    except EventTypeChangeBlocked as exc:
        return json_error(exc.message, 409)
    result = _event_detail_json(event).get_json()
    result["warnings"] = warnings
    return jsonify(result)


@api_bp.route("/events/<int:event_id>/comercial", methods=["PATCH"])
@api_login_required
def api_update_event_comercial(event_id: int) -> Any:
    """Valores da venda, forma de pagamento, vendedor e comissão (feature 215).

    RBAC `_can_create_event()` — mesmos campos financeiros sensíveis do PATCH em bloco.

    Recusa satélite de grupo. Isto era um buraco real: o Jinja escondia o formulário de venda para
    satélite, mas a API aceitava gravar. O valor entrava no banco e **sumia de todos os relatórios**
    — o financeiro pula satélites de propósito, porque o dinheiro do contrato mora no principal.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_create_event():
        return json_error("Sem permissão", 403)
    if event.is_satellite:
        return json_error(
            "Este evento é satélite de um grupo: os dados comerciais são do evento principal.",
            409,
            leader_id=event.group_leader_id,
        )
    recusa = _recusa_se_cancelado(event, grupo=True)
    if recusa is not None:
        return recusa

    body = request.get_json(silent=True) or {}
    sale_date_raw = body.get("sale_date")
    payment_due_raw = body.get("payment_due_date")
    try:
        data = {
            "sale_value": body.get("sale_value"),
            "sale_value_gross": body.get("sale_value_gross"),
            "transport_value": body.get("transport_value"),
            "with_invoice": bool(body.get("with_invoice")),
            "is_cortesia_permuta": bool(body.get("is_cortesia_permuta")),
            "seller_id": body.get("seller_id"),
            "sale_date": date.fromisoformat(sale_date_raw) if sale_date_raw else None,
            "commission_rate": body.get("commission_rate"),
            "payment_method": body.get("payment_method") or None,
            "payment_installments": body.get("payment_installments"),
            "payment_due_date": (
                date.fromisoformat(payment_due_raw) if payment_due_raw else None
            ),
        }
    except ValueError:
        return json_error("Data inválida (use AAAA-MM-DD)", 400)

    from app.calendar.event_ops import (
        CAMPO_COMISSAO_DO_VENDEDOR,
        erros_da_comissao_do_vendedor,
        erros_do_valor_na_aba_comercial,
        update_event_comercial,
    )
    from app.financeiro.routes import _sync_commission_payment

    # Feature 338: a comissão do vendedor EducaManto só entra quando o corpo a traz — o bundle
    # antigo (sem o campo) salva o card sem apagar o valor.
    if CAMPO_COMISSAO_DO_VENDEDOR in body:
        data[CAMPO_COMISSAO_DO_VENDEDOR] = body.get(CAMPO_COMISSAO_DO_VENDEDOR)
    # Feature 348: a frente segue a mesma regra — só entra (e só é exigida) quando o corpo a traz.
    if "frente" in body:
        data["frente"] = body.get("frente")

    # Hotfix 215b: taxa só o Superadmin; vendedor já gravado só Financeiro/Superadmin trocam.
    negado = _erro_de_taxa_ou_vendedor(event, data)
    if negado is not None:
        return negado

    from app.models import SiteSetting

    dados_nota, erros_nota = _dados_da_nota(body)
    erros_nota = erros_nota or _erro_de_documento_da_nota(event, data, dados_nota, card_comercial=True)
    erros = {
        **erros_do_valor_na_aba_comercial(data, event),
        **erros_da_comissao_do_vendedor(data, event, SiteSetting.query.get(1)),
        **erros_nota,
        **_erros_da_frente_na_venda(data, event),
    }
    if erros:
        return json_error("Corrija os campos destacados", 400, fields=erros)

    from sqlalchemy.exc import DBAPIError

    from app.calendar import cancel_ops

    def comissao_da_aba(ev: CalendarEvent, *, cortesia_antes: bool | None = None) -> None:
        """Feature 306 — o despachante: o cancelado (só o Superadmin chega aqui) recongela e
        reconcilia na mesma transação; o vivo segue com o sync de sempre."""
        if ev.is_cancelled:
            cancel_ops.recongelar_do_comercial(ev, actor=current_user, cortesia_antes=cortesia_antes)
        else:
            _sync_commission_payment(ev)

    try:
        aviso_bv = update_event_comercial(
            event,
            data,
            actor_name=current_user.name,
            tz=_TZ_SP,
            sincronizar_comissao=comissao_da_aba,
            dados_nota=dados_nota,
            pedida_por_id=current_user.id,
        )
    except cancel_ops.CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    # Feature 305 (B10): o BV a pagar acompanhou a venda — a tela diz o que mudou.
    result = _event_detail_json(event).get_json()
    result["aviso_bv"] = aviso_bv
    return jsonify(result)


@api_bp.route("/events/<int:event_id>/clients", methods=["PUT"])
@api_login_required
def api_set_event_clients(event_id: int) -> Any:
    """Substitui os clientes vinculados ao evento (feature 215).

    `PUT` porque o corpo é a lista inteira, não um delta: `{"clients": []}` desvincula todos.
    Mesma normalização de `_client_pairs_from_json` (dedup, relação fora da lista vira "Outros").
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_create_event():
        return json_error("Sem permissão", 403)

    body = request.get_json(silent=True) or {}
    pairs = _client_pairs_from_json(body.get("clients") or [])

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import set_event_clients

    set_event_clients(event, pairs)
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/form-response", methods=["PATCH"])
@api_login_required
def api_set_event_form_response(event_id: int) -> Any:
    """Vincula ou desvincula o pré-contrato do evento (feature 215).

    `{"form_response_id": null}` desvincula. Uma resposta já presa a outro evento é recusada
    com 409 — nunca roubamos o pré-contrato de outra venda.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_create_event():
        return json_error("Sem permissão", 403)

    body = request.get_json(silent=True) or {}
    raw = body.get("form_response_id")
    if raw is not None and not isinstance(raw, int):
        return json_error("form_response_id inválido", 400)

    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.event_ops import set_event_form_response
    from app.formularios.formularios_ops import FormularioJaTemDestino

    try:
        vinculou = set_event_form_response(event, raw)
    except FormularioJaTemDestino as exc:
        # Mesma mensagem de todos os caminhos de vínculo (feature 298, FR-018).
        from app import db

        db.session.rollback()
        return json_error(exc.message, 409)
    except CancelValidationError as exc:  # feature 312: o cancelado não recebe formulário
        from app import db

        db.session.rollback()
        return _recusa_do_cancelado(exc)
    if not vinculou and raw is not None:
        return json_error("Pré-contrato não encontrado", 404)
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/orcamento", methods=["PATCH"])
@api_login_required
def api_set_event_orcamento(event_id: int) -> Any:
    """Vincula (ou desvincula) o orçamento ao evento e aplica o que foi vendido (feature 273).

    Corpo: `{"orcamento_history_id": int|null, "aplicar_equipe"?: bool (padrão true),
    "aplicar_valores_duracao"?: 1|2|3|4, "sale_date"?: "AAAA-MM-DD"}`. RBAC `_can_manage_sale` (é
    dado de venda). Satélite → 409 + `leader_id` (o dinheiro mora no principal).

    Autoria, revista na feature 301 — quem manda é o **autor do orçamento que já está no evento**,
    nunca o do orçamento alvo:

    * **vincular** em evento SEM orçamento: livre para quem tem o módulo de Orçamento (COMERCIAL
      ou SUPERADMIN). FINANCEIRO passa neste gate mas não tem o módulo, e continua levando 404 ao
      apontar orçamento que não é dele — a 301 não alarga o acesso dele (spec, §Fora de escopo);
    * **trocar, desvincular ou re-aplicar** sobre vínculo de outra pessoa → 409
      `orcamento_de_outro`, nomeando o autor. Os três verbos, não só os dois primeiros: aplicar
      escreve `sale_value` e `sale_date`, e `sale_date` decide o mês da comissão (hotfix 267b).
      O caso "re-aplicar" escapava da guarda antiga (o id pedido é igual ao atual) e só não vazava
      porque o 404 do alvo vinha antes.

    Orçamento já preso a outro evento não cancelado → 409 + `event_id`. Reaplicar no próprio
    vínculo é idempotente. A resposta é o evento completo mais `relatorio_orcamento`.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)
    if event.is_satellite:
        return json_error(
            "Este evento é satélite de um grupo: o orçamento é do evento principal.",
            409,
            leader_id=event.group_leader_id,
        )
    # Feature 306: para todos os que passam no gate, o Superadmin inclusive — antes do 404 do
    # alvo, da autoria da 301 e da B8. O núcleo recusa de novo depois de travar, como cinto.
    if event.is_cancelled:
        from app.calendar.cancel_ops import EventoCanceladoError

        return _recusa_do_cancelado(EventoCanceladoError(ORCAMENTO_DO_CANCELADO))

    body = request.get_json(silent=True) or {}
    raw = body.get("orcamento_history_id")
    if raw is not None and (isinstance(raw, bool) or not isinstance(raw, int)):
        return json_error("orcamento_history_id inválido", 400)

    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.orcamento_evento_ops import OrcamentoJaVinculado, set_event_orcamento
    from app.financeiro.routes import _sync_commission_payment
    from app.models import OrcamentoHistory

    # Feature 301 — o alvo não precisa mais ser do próprio: com a visibilidade restaurada, negar
    # com "não encontrado" seria mentir sobre algo que a pessoa vê na tela (FR-010). O que fica é
    # o recorte por MÓDULO: só quem tem o de Orçamento aponta orçamento alheio. Sem esta condição
    # o FINANCEIRO — que passa no `_can_manage_sale` e hoje só é barrado por este 404 — ganharia
    # de brinde o poder de vincular a venda de qualquer vendedor (SC-005).
    tem_modulo_orcamento = _is_superadmin() or any(
        r.name.upper() == RoleName.COMERCIAL for r in current_user.roles
    )
    entry = None
    if raw is not None:
        entry = OrcamentoHistory.query.get(raw)
        if entry is None or (not tem_modulo_orcamento and entry.user_id != current_user.id):
            return json_error("Orçamento não encontrado", 404)

    duracao_raw = body.get("aplicar_valores_duracao")
    if duracao_raw is not None and (
        isinstance(duracao_raw, bool) or not isinstance(duracao_raw, int) or duracao_raw not in (1, 2, 3, 4)
    ):
        return json_error("aplicar_valores_duracao deve ser 1, 2, 3 ou 4", 400)
    duracao = duracao_raw
    sale_date_raw = body.get("sale_date")
    if sale_date_raw is not None and not isinstance(sale_date_raw, str):
        return json_error("Data inválida (use AAAA-MM-DD)", 400)
    try:
        sale_date = date.fromisoformat(sale_date_raw) if sale_date_raw else None
    except ValueError:
        return json_error("Data inválida (use AAAA-MM-DD)", 400)

    # Feature 301 — a venda é de quem fez o orçamento que está no evento. A guarda cobre os TRÊS
    # verbos: trocar (id diferente), desvincular (`null`) e RE-APLICAR (id igual ao atual). O
    # terceiro escapava da condição antiga `atual_id != entry.id`, e só não vazava porque o 404 do
    # alvo barrava antes — ao derrubá-lo, re-aplicar reescreveria `sale_value` e `sale_date` de
    # uma venda alheia, mudando o mês da comissão de outra pessoa (hotfix 267b).
    atual_id = event.orcamento_history_id
    if atual_id and not _is_superadmin():
        atual = OrcamentoHistory.query.get(atual_id)
        if atual is not None and atual.user_id != current_user.id:
            autor = (atual.user.name if atual.user else None) or "Vendedor não identificado"
            return json_error(
                f"Este evento está vinculado ao orçamento de {autor}; "
                "só ele ou o Superadmin podem trocar, desvincular ou reaplicar.",
                409,
                orcamento_de_outro=True,
            )

    # Feature 305 (B8): "Vincular e aplicar" que vai criar BV exige quem recebe e o PIX — depois da
    # autoria da 301 (quem não pode re-aplicar ouve o 409 dela, não um pedido de PIX) e antes de
    # gravar qualquer coisa (vínculo, venda, equipe).
    bv_recipient, bv_pix = body.get("bv_recipient"), body.get("bv_pix")
    if entry is not None and duracao:
        from app.calendar.orcamento_evento_ops import MENSAGEM_PIX, bv_nasce_no_vinculo, erros_do_bv

        if bv_nasce_no_vinculo(event, entry, duracao):
            erros_bv = erros_do_bv(bv_recipient, bv_pix)
            if erros_bv:
                return json_error(MENSAGEM_PIX, 400, fields=erros_bv)

    try:
        relatorio = set_event_orcamento(
            event,
            entry,
            actor_name=current_user.name,
            tz=_TZ_SP,
            aplicar_equipe=bool(body.get("aplicar_equipe", True)),
            aplicar_valores_duracao=duracao,
            sale_date=sale_date,
            sincronizar_comissao=_sync_commission_payment,
            bv_recipient=bv_recipient if isinstance(bv_recipient, str) else None,
            bv_pix=bv_pix if isinstance(bv_pix, str) else None,
        )
    except OrcamentoJaVinculado as exc:
        db.session.rollback()
        return json_error(
            "Este orçamento já está vinculado a outro evento.", 409, event_id=exc.event_id
        )
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    db.session.commit()
    resposta = serialize_event_detail(event, current_user, session.get("impersonate_role"))
    resposta["relatorio_orcamento"] = relatorio
    return jsonify(resposta)


# ── Upload e gestão de anexos do evento (feature 153) ────────────────────────
# Convenção multipart: specs/144-migracao-react-spa/contracts/api-conventions.md.


def _log_anexo(event_id: int, message: str) -> None:
    """Registra no histórico do evento uma ação de anexo (feature 153 → hotfix 257).

    O dispatcher do Jinja gravava um `EventLog` a cada anexo e a API não gravava nada, então o
    histórico do evento perdeu o rastro de quem anexou, corrigiu ou excluiu comprovante,
    contrato, reembolso e nota fiscal. Mensagens idênticas às do Jinja para o histórico ficar
    contínuo. `actor_role` fixo em "Comercial" (também por paridade: é o painel comercial).

    `created_at` em UTC como todo o resto do sistema — `_serialize_logs` converte para São Paulo
    na leitura.
    """
    db.session.add(
        EventLog(
            event_id=event_id,
            actor_name=current_user.name,
            actor_role="Comercial",
            message=message,
            created_at=datetime.utcnow(),
        )
    )

@api_bp.route("/events/<int:event_id>/invoices", methods=["POST"])
@api_login_required
def api_add_invoice(event_id: int) -> Any:
    """Adiciona uma nota fiscal ao evento (feature 153). RBAC: Comercial/Financeiro/Superadmin
    (mesmo gate de `_handle_update_comercial`, único lugar onde a nota fiscal é criada hoje).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)
    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa

    amount = _decimal_from_form(request.form.get("amount"))
    issue_date_raw = (request.form.get("issue_date") or "").strip()
    try:
        issue_date = date.fromisoformat(issue_date_raw) if issue_date_raw else None
    except ValueError:
        issue_date = None
    file_storage = request.files.get("file")

    from app.calendar.routes import _add_invoice_record

    invoice = _add_invoice_record(event, amount=amount, issue_date=issue_date, file_storage=file_storage)
    if invoice is None:
        return json_error(
            "Informe ao menos o valor, a data ou o arquivo da nota.", 400,
            {"amount": "Preencha ao menos um campo"},
        )
    _log_anexo(event.id, f"Adicionou nota fiscal: R$ {invoice.amount or 0}")
    # Mesmo motivo do comprovante de pagamento: o helper só faz `db.session.add` (quem
    # commitava era o dispatcher do Jinja), então sem esta linha o anexo some no refresh.
    db.session.commit()
    return _event_detail_json(event), 201


@api_bp.route("/events/<int:event_id>/invoices/<int:invoice_id>", methods=["PATCH"])
@api_login_required
def api_update_invoice(event_id: int, invoice_id: int) -> Any:
    """Edita uma nota fiscal do evento (feature 251). Corpo `multipart`, como o POST irmão.

    Campos: `amount`, `issue_date` e o arquivo opcional em `file`. Anexar arquivo **emite** a
    nota; reenviar o mesmo não reescreve a data de emissão. Sem `file`, o anexo atual é
    preservado — um PATCH sem upload é edição de valor ou data, não remoção do anexo.

    Até aqui a API só sabia **adicionar** nota (`POST /invoices`): editar a lista era exclusivo do
    formulário Jinja, que a fase 6 apaga.
    """
    from app.models import EventInvoice

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)

    nota = EventInvoice.query.filter_by(id=invoice_id, event_id=event_id).first()
    if nota is None:
        return json_error("Nota fiscal não encontrada", 404)
    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa

    from app.calendar import comercial_ops
    from app.calendar.routes import _save_nf_file

    comercial_ops.atualizar_nota(
        nota,
        amount=_decimal_from_form(request.form.get("amount")),
        issue_date=(request.form.get("issue_date") or "").strip(),
        arquivo=_save_nf_file(request.files.get("file")),
        agora=datetime.now(tz=_TZ_SP),
    )
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/invoices/<int:invoice_id>", methods=["DELETE"])
@api_login_required
def api_delete_invoice(event_id: int, invoice_id: int) -> Any:
    """Remove uma nota fiscal do evento (feature 251).

    O arquivo em disco não é apagado — nota fiscal é documento contábil.
    """
    from app.models import EventInvoice

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)

    nota = EventInvoice.query.filter_by(id=invoice_id, event_id=event_id).first()
    if nota is None:
        return json_error("Nota fiscal não encontrada", 404)
    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa

    from app.calendar import comercial_ops

    comercial_ops.remover_nota(nota)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/acrescimos", methods=["PUT"])
@api_login_required
def api_set_acrescimos(event_id: int) -> Any:
    """Substitui os acréscimos do evento (features 099/100). Corpo: `{"items": [...]}`.

    `PUT` porque o corpo é a lista inteira, não um delta — mesma escolha de
    `PUT /events/<id>/clients`. Mandar `{"items": []}` apaga todos, menos o BV pago ou no banco:
    com um deles, 400 e nada é apagado (feature 305).

    Cada item aceita `id` (o recebido no GET), `tipo`, `descricao` (ausente = mantém; `""` =
    apaga), `is_percent`, `value` (número ou texto à brasileira), `bv_recipient` e `bv_pix`. As
    regras do BV (feature 305) moram em `comercial_ops.substituir_acrescimos`: herança pela
    identidade, BV pago congelado, régua do % da D2, BV em reais como digitado, quem recebe e PIX
    obrigatórios. Uma linha recusada recusa a lista inteira: 400 com `fields` por índice da
    requisição (`items.<i>.<campo>`), sem apagar nada. A comissão a pagar é sincronizada na mesma
    requisição (antes só o gêmeo Jinja sincronizava — e com a coleção velha). A troca de quem
    recebe ou do PIX num BV pago deixa rastro no `AuditLog` (PIX mascarado).

    RBAC `_can_manage_sale()`: acréscimo mexe na base da comissão e o BV é repasse a terceiro —
    mesmo gate da nota fiscal, não o de editar evento.

    Feature 306: no cancelado, só o Superadmin real, e a lista grava no lugar pelo `id`
    (`comercial_ops.alterar_acrescimos_do_cancelado`): as linhas congeladas dos BVs acompanham e a
    comissão do retido se recongela na mesma transação (contracts §8).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)
    if event.is_satellite:
        return json_error(
            "Este evento é satélite de um grupo: os dados comerciais são do evento principal.",
            409,
            leader_id=event.group_leader_id,
        )

    # Feature 306: no cancelado, só o Superadmin real corrige (sem trava aqui: no vivo a 305 já
    # trava o evento dentro de `substituir_acrescimos`).
    from app.calendar.cancel_ops import EventoCanceladoError, pode_editar_venda_do_cancelado

    if event.is_cancelled and not pode_editar_venda_do_cancelado(current_user):
        return _recusa_do_cancelado(EventoCanceladoError())

    body = request.get_json(silent=True) or {}
    itens = body.get("items")
    if not isinstance(itens, list):
        return json_error("Envie a lista completa em `items`.", 400, fields={"items": "Obrigatório"})

    from sqlalchemy.exc import DBAPIError

    from app.calendar import cancel_ops, comercial_ops
    from app.constants import CODIGO_ESTADO_MUDOU
    from app.financeiro.routes import _sync_commission_payment

    cancelado = event.is_cancelled
    try:
        if cancelado:
            # Superadmin no cancelado: no lugar, com as travas T1 → T2 → T3 → T4 dentro (pelo nome
            # do módulo: o 16d troca a função por um "apaga e recria" e tem de ficar vermelho).
            trocas = comercial_ops.alterar_acrescimos_do_cancelado(event, itens, actor=current_user)
        else:
            trocas = comercial_ops.substituir_acrescimos(event, itens)
    except comercial_ops.AcrescimosRecusados as exc:
        db.session.rollback()
        return json_error("Corrija os acréscimos destacados.", 400, fields=exc.erros)
    except cancel_ops.CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    if not cancelado and event.is_cancelled:  # cancelado entre a leitura e a trava: nada gravado
        db.session.rollback()
        return json_error(
            "O evento mudou enquanto você editava: recarregue.", 409, codigo=CODIGO_ESTADO_MUDOU
        )
    if trocas:
        from app.utils import audit

        for troca in trocas:
            audit("edit", "event_bv", event.id, event.title, comercial_ops.frase_da_troca_no_bv_pago(troca))
    if not cancelado:
        _sync_commission_payment(event)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/parcelas", methods=["PUT"])
@api_login_required
def api_set_parcelas(event_id: int) -> Any:
    """Substitui o cronograma de parcelas do evento (feature 065). Corpo: `{"items": [...]}`.

    Cada item aceita `due_date` (ISO) e `amount`; parcela sem um dos dois é ignorada, como no
    editor antigo. `{"items": []}` apaga o cronograma.

    Não valida a soma contra o valor da venda de propósito — o Jinja também não valida, e a
    planilha de pagamentos existe justamente para mostrar a diferença.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_manage_sale():
        return json_error("Sem permissão", 403)
    if event.is_satellite:
        return json_error(
            "Este evento é satélite de um grupo: os dados comerciais são do evento principal.",
            409,
            leader_id=event.group_leader_id,
        )

    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa

    body = request.get_json(silent=True) or {}
    itens = body.get("items")
    if not isinstance(itens, list):
        return json_error("Envie a lista completa em `items`.", 400, fields={"items": "Obrigatório"})

    from app.calendar import comercial_ops

    comercial_ops.substituir_parcelas(event, itens)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/contracts", methods=["POST"])
@api_login_required
def api_add_contract(event_id: int) -> Any:
    """Adiciona um contrato ao evento (feature 153). RBAC: `_CAN_EDIT_EVENT` — o handler
    `_handle_add_contract` não checa papel por dentro, mas todo POST de `/events/<id>` no
    Jinja já é gateado por `_CAN_EDIT_EVENT` no dispatcher (`event_detail`), então esse é o
    gate efetivo hoje."""
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    file_storage = request.files.get("file")
    is_signed = request.form.get("is_signed", "false").lower() == "true"

    from app.calendar.routes import _add_contract_record

    contract = _add_contract_record(event, file_storage=file_storage, is_signed=is_signed)
    if contract is None:
        return json_error(
            "Selecione o arquivo do contrato (até 10 MB).", 400, {"file": "Obrigatório"}
        )
    _log_anexo(event.id, "Adicionou contrato assinado")
    # Mesmo motivo do comprovante de pagamento: o helper só faz `db.session.add` (quem
    # commitava era o dispatcher do Jinja), então sem esta linha o anexo some no refresh.
    db.session.commit()
    return _event_detail_json(event), 201


@api_bp.route("/contracts/<int:contract_id>", methods=["DELETE"])
@api_login_required
def api_delete_contract(contract_id: int) -> Any:
    """Exclui um contrato (feature 153). RBAC: só superadmin (paridade com `_handle_delete_contract`)."""
    contract = EventContract.query.get(contract_id)
    if contract is None:
        return json_error("Contrato não encontrado", 404)
    if not _is_superadmin():
        return json_error("Apenas o Superadmin pode excluir contratos", 403)
    event = CalendarEvent.query.get(contract.event_id)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.routes import _delete_contract_record

    _log_anexo(contract.event_id, "Excluiu contrato enviado")
    _delete_contract_record(contract)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/contracts/<int:contract_id>/toggle-signed", methods=["POST"])
@api_login_required
def api_toggle_contract_signed(contract_id: int) -> Any:
    """Alterna `is_signed` de um contrato (feature 153). RBAC: só superadmin (paridade com
    `_handle_toggle_contract_signed`)."""
    contract = EventContract.query.get(contract_id)
    if contract is None:
        return json_error("Contrato não encontrado", 404)
    if not _is_superadmin():
        return json_error("Apenas o Superadmin pode alterar a situação do contrato", 403)
    event = CalendarEvent.query.get(contract.event_id)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.routes import _toggle_contract_signed

    _toggle_contract_signed(contract)
    db.session.commit()
    return _event_detail_json(event)


def _int_or_none(valor: Any) -> int | None:
    try:
        return int(valor) if valor not in (None, "") else None
    except (TypeError, ValueError):
        return None


def _pagamento_de_pix_sem_arquivo_do_grupo(event: CalendarEvent, pagamento: EventPayment) -> bool:
    from app.financeiro.cobranca_ops import principal_da_venda

    principal = principal_da_venda(event)
    ids = {principal.id, *(e.id for e in principal.satellites or [])}
    return (
        pagamento.origem == EVENT_PAYMENT_ORIGEM_PIX
        and not pagamento.file_path
        and pagamento.event_id in ids
    )


@api_bp.route("/events/<int:event_id>/payments", methods=["POST"])
@api_login_required
def api_add_payment(event_id: int) -> Any:
    """Registra um pagamento de cachê com comprovante (feature 153). RBAC: `_CAN_EDIT_EVENT`
    (gate efetivo do dispatcher `event_detail` no Jinja — `_handle_add_payment` não checa
    papel por dentro, mas todo POST daquela rota já passa por esse gate antes)."""
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)

    amount = _decimal_from_form(request.form.get("amount"))
    file_storage = request.files.get("file")

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import CancelValidationError, gravar_comprovante_no_grupo

    # Feature 318: o PIX lido do aviso do banco pode já ter registrado este pagamento (sem arquivo).
    # Sem a resposta explícita da tela ("anexar_a" ou "forcar_novo"), um comprovante do mesmo valor
    # é devolvido como possível duplicata — contar dobrado faria a cobrança parar de cobrar.
    conta_id = _int_or_none(request.form.get("conta_id"))
    anexar_a = _int_or_none(request.form.get("anexar_a"))
    if anexar_a is not None:
        # Decisão do dono (23/10): incluir o comprovante do PIX é de Comercial, Financeiro e
        # Superadmin (o POST de comprovante comum segue com `_CAN_EDIT_EVENT`).
        if not _can_manage_sale():
            return json_error("Sem permissão", 403)
        pagamento = db.session.get(EventPayment, anexar_a)
        if pagamento is None or not _pagamento_de_pix_sem_arquivo_do_grupo(event, pagamento):
            return json_error("Esse pagamento não aceita anexo.", 400, fields={"anexar_a": "Inválido"})
        from app.financeiro import iss_retido_ops

        iss_antes = pagamento.iss_retido
        try:
            # Feature 397: o ISS retido digitado junto vai para o pagamento que já existia.
            gravar_comprovante_no_grupo(
                event,
                "anexar",
                actor=current_user,
                arquivo=file_storage,
                comprovante=pagamento,
                iss_retido=request.form.get("iss_retido"),
            )
        except CancelValidationError as exc:
            db.session.rollback()
            return _recusa_do_cancelado(exc)
        except DBAPIError as exc:
            return _recusa_do_banco(exc)
        _log_anexo(
            event.id,
            f"Anexou o comprovante ao pagamento de PIX de R$ {pagamento.amount}"
            + (
                iss_retido_ops.trecho_do_historico(pagamento.iss_retido)
                if pagamento.iss_retido != iss_antes
                else ""
            ),
        )
        db.session.commit()
        return _event_detail_json(event), 200
    if conta_id is not None and db.session.get(ContaRecebimento, conta_id) is None:
        return json_error("Conta não encontrada.", 400, fields={"conta_id": "Inválida"})

    # Feature 306 (decisão (c)): o núcleo trava o grupo, recusa o cancelado antes de salvar o
    # arquivo, grava e refaz o principal cancelado pelo pago do grupo. Feature 318: sob a mesma
    # trava, devolve 409 `possivel_duplicata` se um PIX de mesmo valor já entrou (`checar_pix`).
    # Feature 397: o ISS que o tomador reteve neste pagamento (campo opcional; vazio = sem
    # retenção). O núcleo normaliza e valida sob a trava do grupo, antes de salvar o arquivo.
    from app.financeiro import iss_retido_ops

    try:
        pagamento = gravar_comprovante_no_grupo(
            event,
            "adicionar",
            actor=current_user,
            valor=amount,
            arquivo=file_storage,
            conta_id=conta_id,
            checar_pix=request.form.get("forcar_novo") != "1",
            iss_retido=request.form.get("iss_retido"),
        )
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    _log_anexo(
        event.id,
        f"Adicionou pagamento recebido de R$ {amount}"
        + iss_retido_ops.trecho_do_historico(pagamento.iss_retido),
    )
    # `_add_payment_record` só faz `db.session.add` — quem commitava era o dispatcher do Jinja.
    # Sem esta linha o INSERT é desfeito no fim do request e o comprovante some no refresh
    # (a resposta ainda o mostrava por causa do autoflush do serializador).
    db.session.commit()
    return _event_detail_json(event), 201


def _recusa_do_credito(payment: EventPayment) -> Any:
    """409 para o lançamento de crédito da cliente (feature 400), que não é comprovante; ou `None`."""
    from app.constants import CODIGO_CREDITO
    from app.financeiro.credito_ops import recusa_do_lancamento

    frase = recusa_do_lancamento(payment)
    return json_error(frase, 409, codigo=CODIGO_CREDITO) if frase else None


@api_bp.route("/payments/<int:payment_id>", methods=["PATCH"])
@api_login_required
def api_edit_payment(payment_id: int) -> Any:
    """Corrige o valor de um comprovante de pagamento (feature 153). RBAC: só superadmin
    (paridade com `_handle_edit_payment`).

    Feature 397: a chave `iss_retido` informa, altera ou retira (`null`/zero) o ISS retido do
    comprovante; **ausente**, o gravado fica como está (a tela antiga manda só `amount`). Com ela,
    `amount` deixa de ser obrigatório.
    """
    payment = EventPayment.query.get(payment_id)
    if payment is None:
        return json_error("Comprovante não encontrado", 404)
    if not _is_superadmin():
        return json_error("Apenas o Superadmin pode editar comprovantes", 403)
    recusa = _recusa_do_credito(payment)
    if recusa is not None:
        return recusa
    event = CalendarEvent.query.get(payment.event_id)

    body = request.get_json(silent=True) or {}
    amount = Decimal(str(body["amount"])) if body.get("amount") is not None else None

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import CancelValidationError, gravar_comprovante_no_grupo
    from app.financeiro import iss_retido_ops
    from app.money import format_brl

    valor_anterior = payment.amount or 0
    iss_anterior = payment.iss_retido
    try:
        gravar_comprovante_no_grupo(
            event,
            "editar",
            actor=current_user,
            valor=amount,
            comprovante=payment,
            iss_retido=body["iss_retido"] if "iss_retido" in body else iss_retido_ops.MANTER,
        )
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    if amount is not None:
        _log_anexo(
            payment.event_id, f"Corrigiu valor de comprovante: R$ {valor_anterior} → R$ {amount}"
        )
    if payment.iss_retido != iss_anterior:
        de, para = (
            format_brl(v, prefix=True) if v else "sem retenção"
            for v in (iss_anterior, payment.iss_retido)
        )
        _log_anexo(
            payment.event_id,
            f"Corrigiu o ISS retido do comprovante de {format_brl(payment.amount, prefix=True)}: "
            f"{de} → {para}",
        )
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/payments/<int:payment_id>", methods=["DELETE"])
@api_login_required
def api_delete_payment(payment_id: int) -> Any:
    """Exclui um comprovante de pagamento (feature 153). RBAC: só superadmin (paridade com
    `_handle_delete_payment`)."""
    payment = EventPayment.query.get(payment_id)
    if payment is None:
        return json_error("Comprovante não encontrado", 404)
    if not _is_superadmin():
        return json_error("Apenas o Superadmin pode excluir comprovantes", 403)
    recusa = _recusa_do_credito(payment)
    if recusa is not None:
        return recusa
    event = CalendarEvent.query.get(payment.event_id)
    # Feature 318: pagamento ligado a um PIX lido do banco sai pelo "Desfazer" da tela PIX recebidos
    # — excluir aqui deixaria o PIX "ligado" sem dinheiro e fora da fila para sempre.
    from app.financeiro import pix_ops

    if pix_ops.pix_do_pagamento(payment.id) is not None:
        return json_error(
            "Este pagamento veio de um PIX lido do banco: use \"Desfazer\" em PIX recebidos.",
            409,
            codigo="pagamento_de_pix",
        )

    from sqlalchemy.exc import DBAPIError

    from app.calendar.cancel_ops import CancelValidationError, gravar_comprovante_no_grupo

    # O histórico depois do núcleo, como no POST e no PATCH: inserido antes, o flush da T1 tomava o
    # KEY SHARE do dia fora da ordem do grupo (plan §Travas; converge, T116).
    evento_do_comprovante, valor = payment.event_id, payment.amount or 0
    try:
        gravar_comprovante_no_grupo(event, "excluir", actor=current_user, comprovante=payment)
        _log_anexo(evento_do_comprovante, f"Excluiu comprovante de R$ {valor}")
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    except DBAPIError as exc:
        return _recusa_do_banco(exc)
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/reimbursements", methods=["POST"])
@api_login_required
def api_add_reimbursement(event_id: int) -> Any:
    """Registra um reembolso a cobrar da cliente (feature 153). RBAC: `_CAN_EDIT_EVENT` (gate
    efetivo do dispatcher `event_detail` — `_handle_add_reembolso` não checa papel por dentro)."""
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa

    description = request.form.get("description", "")
    amount = _decimal_from_form(request.form.get("amount"))
    file_storage = request.files.get("file")

    from app.calendar.routes import _add_reimbursement_record

    reimbursement = _add_reimbursement_record(
        event,
        description=description,
        amount=amount,
        file_storage=file_storage,
        created_by_id=current_user.id,
    )
    if reimbursement is None:
        return json_error(
            "Informe a descrição e o valor do reembolso.", 400,
            {"description": "Obrigatório", "amount": "Obrigatório"},
        )
    _log_anexo(event.id, f"Registrou reembolso a cobrar: {(description or '')[:200]} — R$ {amount}")
    # Mesmo motivo do comprovante de pagamento: o helper só faz `db.session.add` (quem
    # commitava era o dispatcher do Jinja), então sem esta linha o anexo some no refresh.
    db.session.commit()
    return _event_detail_json(event), 201


@api_bp.route("/reimbursements/<int:reimbursement_id>/collect", methods=["POST"])
@api_login_required
def api_collect_reimbursement(reimbursement_id: int) -> Any:
    """Marca um reembolso como cobrado (feature 153). RBAC: `_CAN_EDIT_EVENT` (gate efetivo do
    dispatcher `event_detail` — `_handle_collect_reembolso` não checa papel por dentro)."""
    reimbursement = EventReimbursement.query.get(reimbursement_id)
    if reimbursement is None:
        return json_error("Reembolso não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(reimbursement.event_id)
    # Feature 306: o 409 do cancelado vem antes do 400 de "já cobrado".
    recusa = _recusa_se_cancelado(event)
    if recusa is not None:
        return recusa
    if reimbursement.is_collected:
        return json_error("Este reembolso já foi marcado como cobrado", 400)

    collected_amount = _decimal_from_form(request.form.get("collected_amount"))
    file_storage = request.files.get("file")

    from app.calendar.routes import _collect_reimbursement_record

    ok = _collect_reimbursement_record(
        reimbursement,
        collected_amount=collected_amount,
        file_storage=file_storage,
        collected_by_id=current_user.id,
    )
    if not ok:
        return json_error(
            "Informe o valor recebido e insira o comprovante para marcar como cobrado.", 400,
            {"collected_amount": "Obrigatório", "file": "Obrigatório"},
        )
    _log_anexo(
        reimbursement.event_id,
        f"Marcou reembolso como cobrado: {reimbursement.description} — R$ {collected_amount}",
    )
    # Mesmo motivo do comprovante de pagamento: o helper só faz `db.session.add` (quem
    # commitava era o dispatcher do Jinja), então sem esta linha o anexo some no refresh.
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/reimbursements/<int:reimbursement_id>", methods=["DELETE"])
@api_login_required
def api_delete_reimbursement(reimbursement_id: int) -> Any:
    """Exclui um reembolso (feature 153). RBAC: só superadmin (paridade com
    `_handle_delete_reembolso`)."""
    reimbursement = EventReimbursement.query.get(reimbursement_id)
    if reimbursement is None:
        return json_error("Reembolso não encontrado", 404)
    if not _is_superadmin():
        return json_error("Apenas o Superadmin pode excluir reembolsos", 403)
    event = CalendarEvent.query.get(reimbursement.event_id)

    from app.calendar.routes import _delete_reimbursement_record

    _log_anexo(
        reimbursement.event_id,
        f"Excluiu reembolso: {reimbursement.description} — R$ {reimbursement.amount or 0}",
    )
    _delete_reimbursement_record(reimbursement)
    db.session.commit()
    return _event_detail_json(event)


# ── Detalhe do evento — feature 190 (refatoração da tela /events/:id) ─────────
# As ações que a tela nova precisa e que só existiam como `action=` do POST Jinja de
# `/events/<id>`. Cada uma reusa o núcleo em `app/calendar/event_ops.py` (Princípio I) e
# devolve o evento serializado, como todas as escritas desta camada.


def _can_ensaio_material() -> bool:
    """Gate dos materiais de ensaio (`_CAN_ENSAIO_MATERIAL` = Ensaio/Casting/Superadmin)."""
    from app.calendar.routes import _CAN_ENSAIO_MATERIAL

    return any(r.name.upper() in _CAN_ENSAIO_MATERIAL for r in current_user.roles)


def _role_of_event(role_id: int) -> tuple[Any, Any] | None:
    """Carrega o cargo e o evento dono. Devolve None se o cargo não existe."""
    role = EventRole.query.get(role_id)
    if role is None:
        return None
    return role, CalendarEvent.query.get(role.event_id)


@api_bp.route("/roles/<int:role_id>/payment-status", methods=["POST"])
@api_login_required
def api_set_role_payment_status(role_id: int) -> Any:
    """Grava o status de pagamento do cachê de um cargo (feature 190).

    RBAC = `_CAN_EDIT_EVENT`, o gate efetivo do `action=set_payment_status` no Jinja.
    """
    found = _role_of_event(role_id)
    if found is None:
        return json_error("Cargo não encontrado", 404)
    role, event = found
    if not _can_edit_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import set_payment_status
    from app.financeiro.cobranca_material_ops import CobrancaErro

    status = (request.get_json(silent=True) or {}).get("payment_status", "")
    try:
        gravou = set_payment_status(
            event, role, status=status, autor_id=current_user.id, autor_nome=current_user.name
        )
    except CobrancaErro as erro:
        # Feature 399: cachê com desconto de material só sai de Não pago pela Planilha.
        return json_error(erro.mensagem, erro.status, code=erro.codigo)
    if not gravou:
        return json_error(
            "Situação de pagamento inválida.", 400, {"payment_status": "Valor não aceito"}
        )
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/figurino-sheet", methods=["POST"])
@api_login_required
def api_link_figurino_sheet(role_id: int) -> Any:
    """Vincula/desvincula a ficha de figurino de um cargo (feature 190).

    Corpo: ``{"sheet_id": <int>}`` para vincular, ``{"sheet_id": null}`` para desvincular.
    RBAC = `_CAN_EDIT_EVENT`, o gate efetivo do `action=link_figurino` no Jinja.
    """
    found = _role_of_event(role_id)
    if found is None:
        return json_error("Cargo não encontrado", 404)
    role, event = found
    if not _can_edit_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import link_figurino_sheet

    raw = (request.get_json(silent=True) or {}).get("sheet_id")
    sheet_id = int(raw) if raw else None
    ok = link_figurino_sheet(
        event, role, sheet_id=sheet_id, actor_name=current_user.name, tz=_TZ_SP
    )
    if not ok:
        return json_error("Ficha de figurino não encontrada.", 404)
    return _event_detail_json(event)


@api_bp.route("/roles/<int:role_id>/figurino-done", methods=["DELETE"])
@api_login_required
def api_clear_figurino_done(role_id: int) -> Any:
    """Desmarca o figurino separado de um cargo (feature 190) — volta do `POST` de mesma rota.

    A tela nova trata "Separado" como caixa de seleção; o fluxo Jinja só tinha o caminho de ida.
    """
    found = _role_of_event(role_id)
    if found is None:
        return json_error("Cargo não encontrado", 404)
    role, event = found
    if not _can_edit_event():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import clear_figurino_done

    clear_figurino_done(event, role, actor_name=current_user.name, tz=_TZ_SP)
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/travel-estimate", methods=["POST"])
@api_login_required
def api_travel_estimate(event_id: int) -> Any:
    """Recalcula a estimativa de trajeto pelo Google Maps e devolve o evento atualizado.

    Reusa `_fetch_travel_data` (fonte única da chamada à Distance Matrix), que grava
    `travel_time_minutes`/`travel_distance_km` no evento. RBAC = `_CAN_EDIT_EVENT`.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_edit_event():
        return json_error("Sem permissão", 403)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    if not event.location:
        return json_error("Evento sem endereço de destino.", 400, {"location": "Obrigatório"})

    from app.calendar.event_ops import reclassificar_fora_de_sp
    from app.calendar.routes import _fetch_travel_data
    from app.models import SiteSetting

    # "Estimar via Google Maps" também reclassifica dentro/fora de SP (hotfix 239b): é o botão
    # que a pessoa aperta quando o trajeto (ou o carrinho) não apareceu — cura à mão.
    reclassificar_fora_de_sp(event, local_mudou=True)
    if not _fetch_travel_data(event, SiteSetting.query.get(1)):
        db.session.commit()
        return json_error(
            "Não foi possível estimar o trajeto — verifique o endereço do evento.", 400
        )
    db.session.commit()
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/materials", methods=["POST"])
@api_login_required
def api_add_material(event_id: int) -> Any:
    """Adiciona um material de ensaio ao evento (feature 190).

    Aceita dois content-types, como `api_add_observation`: `multipart/form-data` com `file`
    (+ `label` opcional) para arquivo, e JSON `{"url", "label"}` para link.
    RBAC = `_CAN_ENSAIO_MATERIAL` (paridade com as rotas Jinja de ensaio).
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_ensaio_material():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import add_ensaio_file, add_ensaio_link

    is_multipart = bool(request.content_type) and request.content_type.startswith("multipart/")
    if is_multipart:
        file_storage = request.files.get("file")
        label = (request.form.get("label") or "").strip()
        material = add_ensaio_file(
            event, file_storage=file_storage, label=label, user_id=current_user.id
        )
        if material is None:
            return json_error(
                "Selecione um arquivo de até 20 MB.", 400, {"file": "Obrigatório"}
            )
        return _event_detail_json(event), 201

    body = request.get_json(silent=True) or {}
    material = add_ensaio_link(
        event,
        url=(body.get("url") or "").strip(),
        label=(body.get("label") or "").strip(),
        user_id=current_user.id,
    )
    if material is None:
        return json_error("Informe a URL do material.", 400, {"url": "Obrigatório"})
    return _event_detail_json(event), 201


@api_bp.route("/materials/<int:material_id>", methods=["DELETE"])
@api_login_required
def api_delete_material(material_id: int) -> Any:
    """Remove um material de ensaio (arquivo físico incluído). RBAC = `_CAN_ENSAIO_MATERIAL`."""
    from app.models import EnsaioMaterial

    material = EnsaioMaterial.query.get(material_id)
    if material is None:
        return json_error("Material não encontrado", 404)
    if not _can_ensaio_material():
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(material.event_id)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    from app.calendar.event_ops import delete_ensaio_material

    delete_ensaio_material(material)
    return _event_detail_json(event)


# ── Ensaios: agendamento, edição, exclusão, vínculo e presença (restaurado na 206) ────────


def _can_ensaio() -> bool:
    """Gate das ações de ensaio (`_CAN_ENSAIO` = Ensaio/Casting/Superadmin) — paridade Jinja."""
    from app.calendar.routes import _CAN_ENSAIO

    return any(r.name.upper() in _CAN_ENSAIO for r in current_user.roles)


@api_bp.route("/events/<int:event_id>/ensaios", methods=["POST"])
@api_login_required
def api_create_ensaio(event_id: int) -> Any:
    """Agenda um ensaio para o show (Google Calendar + banco). RBAC = `_CAN_ENSAIO`.

    Corpo JSON: `{"date": "YYYY-MM-DD", "start": "HH:MM", "end": "HH:MM", "description",
    "location_type": "manto"|"outro", "location"}`.
    """
    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.event_ops import (
        EnsaioValidationError,
        create_ensaio,
        resolve_ensaio_location,
    )

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if event.event_type == "ENSAIO":
        return json_error("Um ensaio não pode ter outro ensaio.", 400)
    if not _can_ensaio():
        return json_error("Sem permissão", 403)

    body = request.get_json(silent=True) or {}
    try:
        create_ensaio(
            event,
            date_str=body.get("date") or "",
            start_str=body.get("start") or "",
            end_str=body.get("end") or "",
            description=body.get("description") or "",
            location=resolve_ensaio_location(
                body.get("location_type") or "manto", body.get("location") or ""
            ),
        )
    except EnsaioValidationError as exc:
        return json_error(exc.message, 400, fields={exc.field: exc.message})
    except CancelValidationError as exc:  # feature 312: show cancelado não ganha ensaio
        return _recusa_do_cancelado(exc)
    except RuntimeError as exc:
        return json_error(f"Não foi possível criar o ensaio no Google Calendar: {exc}", 502)
    return _event_detail_json(event), 201


@api_bp.route("/ensaios/<int:ensaio_id>", methods=["PATCH"])
@api_login_required
def api_update_ensaio(ensaio_id: int) -> Any:
    """Edita data/hora/descrição/local de um ensaio. RBAC = `_CAN_ENSAIO`."""
    from app.calendar.event_ops import EnsaioValidationError, update_ensaio

    ensaio = CalendarEvent.query.get(ensaio_id)
    if ensaio is None or ensaio.event_type != "ENSAIO":
        return json_error("Ensaio não encontrado", 404)
    if not _can_ensaio():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(ensaio)
    if negado:
        return negado
    body = request.get_json(silent=True) or {}
    try:
        warning = update_ensaio(
            ensaio,
            date_str=body.get("date") or "",
            start_str=body.get("start") or "",
            end_str=body.get("end") or "",
            description=body.get("description") or "",
            location=body.get("location") or "",
        )
    except EnsaioValidationError as exc:
        return json_error(exc.message, 400, fields={exc.field: exc.message})

    # A resposta é o detalhe do SHOW pai quando houver (é a tela que o painel refaz).
    target = ensaio.parent or ensaio
    response = serialize_event_detail(target, current_user, session.get("impersonate_role"))
    if warning:
        response["warning"] = warning
    return jsonify(response)


@api_bp.route("/ensaios/<int:ensaio_id>", methods=["DELETE"])
@api_login_required
def api_delete_ensaio(ensaio_id: int) -> Any:
    """Cancela um ensaio (Google + banco), sem afetar o show pai. RBAC = `_CAN_ENSAIO`."""
    from app.calendar.event_ops import delete_ensaio

    ensaio = CalendarEvent.query.get(ensaio_id)
    if ensaio is None or ensaio.event_type != "ENSAIO":
        return json_error("Ensaio não encontrado", 404)
    if not _can_ensaio():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(ensaio)
    if negado:
        return negado
    parent = ensaio.parent
    warning = delete_ensaio(ensaio)
    if parent is not None:
        response = serialize_event_detail(parent, current_user, session.get("impersonate_role"))
        if warning:
            response["warning"] = warning
        return jsonify(response)
    return jsonify({"ok": True, "warning": warning})


@api_bp.route("/ensaios/<int:ensaio_id>/vincular", methods=["POST"])
@api_login_required
def api_link_ensaio(ensaio_id: int) -> Any:
    """Vincula um ensaio órfão a um show (feature 063). Corpo: `{"parent_event_id": int}`."""
    from app.calendar.event_ops import link_ensaio_to_show

    ensaio = CalendarEvent.query.get(ensaio_id)
    if ensaio is None or ensaio.event_type != "ENSAIO":
        return json_error("Ensaio não encontrado", 404)
    if not _can_ensaio():
        return json_error("Sem permissão", 403)
    # Converge (312): o ensaio cancelado (legado) é a tela de um cancelado — só consulta.
    negado = trava_do_cancelado(ensaio)
    if negado:
        return negado

    body = request.get_json(silent=True) or {}
    parent_id = body.get("parent_event_id")
    parent = CalendarEvent.query.get(parent_id) if parent_id else None
    if parent is None or parent.event_type == "ENSAIO" or parent.id == ensaio.id:
        return json_error(
            "Show inválido para vínculo.", 400, fields={"parent_event_id": "Selecione um show"}
        )

    from app.calendar.cancel_ops import CancelValidationError

    try:
        link_ensaio_to_show(ensaio, parent, actor_name=current_user.name)
    except CancelValidationError as exc:  # feature 312: 400 no campo do show cancelado
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return _event_detail_json(ensaio)


@api_bp.route("/events/<int:event_id>/presenca", methods=["POST"])
@api_login_required
def api_assign_presence(event_id: int) -> Any:
    """Define (ou limpa) o Técnico de Som (Presença) — tarefa da equipe de ensaio.

    Corpo: `{"talent_id": int | null}`. RBAC = `_CAN_ENSAIO` (paridade com
    `_handle_assign_tech_presence` do Jinja).
    """
    from zoneinfo import ZoneInfo

    from app.calendar.event_ops import assign_tech_presence

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_ensaio():
        return json_error("Sem permissão", 403)

    negado = trava_do_cancelado(event)
    if negado:
        return negado
    body = request.get_json(silent=True) or {}
    raw = body.get("talent_id")
    talent_id = int(raw) if isinstance(raw, int) or (isinstance(raw, str) and raw.isdigit()) else None
    if not assign_tech_presence(event, talent_id, tz=ZoneInfo("America/Sao_Paulo")):
        return json_error("Este evento não tem a vaga de presença.", 400)
    return _event_detail_json(event)


@api_bp.route("/events/<int:event_id>/feedback-link", methods=["POST"])
@api_login_required
def api_feedback_link(event_id: int) -> Any:
    """Gera (na primeira vez) e devolve o link público de avaliação da cliente (feature 130).

    RBAC: Comercial ou Superadmin. Desde a fase 3 da remoção do Jinja este é o **único** gerador
    do link — o gêmeo `feedback.gerar_link` foi apagado junto com a superfície Jinja.
    """
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_confirm():
        return json_error("Sem permissão", 403)

    from app.calendar.cancel_ops import CancelValidationError
    from app.calendar.event_ops import ensure_feedback_token

    try:
        token = ensure_feedback_token(event)
    except CancelValidationError as exc:  # feature 312 (Q5)
        return _recusa_do_cancelado(exc)
    # PUBLIC_BASE_URL, não request.url_root: atrás do proxy reverso (206) o Host que chega
    # aqui é o do serviço backend (changeOrigin) — url_root geraria um link com o domínio
    # interno da Railway em vez do endereço público da plataforma.
    # Sem fallback para `request.url_root`: `PUBLIC_BASE_URL` tem constante pública como default
    # e é saneada no boot (hotfix 269b), então o fallback só poderia piorar o link.
    base = (current_app.config.get("PUBLIC_BASE_URL") or "").rstrip("/")
    # `/catalogo/avaliar/...` e não `/avaliar/...`: este é o endereço da página React (o bundle da
    # vitrine roda com `basename="/catalogo"`). O caminho antigo continua vivo como 302 em
    # `feedback.avaliar`, para os links já enviados às clientes — o token não expira.
    return jsonify({"url": f"{base}/catalogo/avaliar/{token}"})


# ── Agrupamento comercial de eventos (features 053/054/055) ──────────────────────────────────
#
# O núcleo (regras, snapshot, histórico) mora em `app/calendar/group_ops.py`, compartilhado com os
# handlers Jinja enquanto eles existirem. Aqui fica só o HTTP: RBAC, leitura do corpo e resposta.
#
# A busca de candidatos vive neste arquivo, e não em `agenda.py`, porque só serve ao diálogo de
# agrupar — mantê-la junto evita que alguém mude a regra de elegibilidade num lugar só.


def _can_group() -> bool:
    """Gate de mexer em grupo: Comercial, Financeiro ou Superadmin (paridade com o Jinja)."""
    from app.calendar import group_ops

    return group_ops.pode_agrupar(current_user)


def _grupo_detalhe_json(event: Any, leader_id: int | None = None) -> Any:
    """Detalhe do evento com o `leader_id` no topo, para a tela saber se precisa navegar.

    O principal pode NÃO ser o evento de onde a ação partiu — quem agrupa pode eleger outro como
    principal, e aí a página em que a pessoa está acabou de virar satélite.
    """
    payload = serialize_event_detail(event, current_user, session.get("impersonate_role"))
    if leader_id is not None:
        payload["leader_id"] = leader_id
    return jsonify(payload)


@api_bp.route("/events/<int:event_id>/grupo/candidatos", methods=["GET"])
@api_login_required
def api_grupo_candidatos(event_id: int) -> Any:
    """Eventos que podem entrar no grupo, filtrados por `?q=` no SERVIDOR.

    O Jinja carregava TODOS os eventos não-ENSAIO do banco (354 hoje) como checkbox no HTML e
    filtrava no navegador. Aqui a busca é no servidor, limitada — a tela nova não deve herdar
    aquele despejo.

    Cada item traz `blocked_reason` em vez de sumir da lista: um evento que já está em outro grupo
    precisa aparecer explicando por que não pode ser marcado, senão a pessoa procura e não acha.
    """
    from app.calendar import group_ops
    from app.calendar.event_ops import SEARCH_MIN_CHARS, search_events

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_group():
        return json_error("Sem permissão", 403)

    q = (request.args.get("q") or "").strip()
    if len(q) < SEARCH_MIN_CHARS:
        return jsonify({"items": [], "min_chars": SEARCH_MIN_CHARS})

    itens = []
    for candidato in search_events(q):
        if candidato.id == event_id or candidato.event_type == "ENSAIO":
            continue
        motivo = None
        if candidato.is_satellite:
            motivo = "já pertence a outro grupo"
        elif candidato.is_group_leader:
            motivo = "já é principal de outro grupo"
        itens.append({
            "id": candidato.id,
            "title": candidato.title,
            "start_at": candidato.start_at.isoformat() if candidato.start_at else None,
            "event_type": candidato.event_type,
            "has_sale": group_ops.has_financial_data(candidato),
            "blocked_reason": motivo,
        })
    return jsonify({"items": itens, "min_chars": SEARCH_MIN_CHARS})


@api_bp.route("/events/<int:event_id>/grupo", methods=["POST"])
@api_login_required
def api_agrupar_eventos(event_id: int) -> Any:
    """Agrupa eventos sob um principal. Corpo: `leader_event_id`, `target_event_ids`,
    `group_name`, `confirm_clear_financials`.

    Devolve **409 com `needs_confirmation`** e a lista de eventos que perderiam venda quando a
    confirmação não veio. É a única trava contra perda irreversível: agrupar apaga os 14 campos
    comerciais do satélite e desagrupar não devolve. O 409 tipado (em vez do checkbox genérico do
    Jinja) é o que deixa a tela mostrar NOMES e VALORES do que será apagado.
    """
    from app.calendar import group_ops
    from app.financeiro.routes import _sync_commission_payment

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_group():
        return json_error("Sem permissão", 403)

    body = request.get_json(silent=True) or {}
    alvos_raw = body.get("target_event_ids") or []
    alvo_ids = {int(t) for t in alvos_raw if isinstance(t, int) or str(t).isdigit()}
    if not alvo_ids:
        return json_error("Selecione ao menos um evento para agrupar.", 400)

    alvos = CalendarEvent.query.filter(CalendarEvent.id.in_(alvo_ids)).all()
    if len(alvos) != len(alvo_ids):
        return json_error("Selecione eventos válidos para agrupar.", 400)

    participantes = {event.id: event, **{a.id: a for a in alvos}}
    leader_raw = body.get("leader_event_id")
    if leader_raw is None or int(leader_raw) not in participantes:
        return json_error("Selecione qual evento é o principal do grupo.", 400)

    leader = participantes.pop(int(leader_raw))
    satellites = list(participantes.values())

    from app.calendar.cancel_ops import CancelValidationError

    try:
        # Feature 306: trava e relê em ordem de id e recusa o cancelado (409 `cancelado`).
        erro = group_ops.validar_agrupamento(leader, satellites)
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    if erro:
        return json_error(erro, 409)

    if not body.get("confirm_clear_financials"):
        com_venda = group_ops.satelites_com_venda(satellites)
        if com_venda:
            return json_error(
                "Estes eventos já têm valor de venda preenchido e vão perdê-lo.",
                409,
                needs_confirmation=True,
                events_with_sale=[
                    {"id": s.id, "title": s.title, "sale_value": str(s.sale_value)}
                    for s in com_venda
                ],
            )

    resultado = group_ops.agrupar(
        leader=leader,
        satellites=satellites,
        group_name=(body.get("group_name") or "").strip(),
        actor_name=current_user.name,
        agora=datetime.now(tz=_TZ_SP),
        sincronizar_comissao=_sync_commission_payment,
    )
    return _grupo_detalhe_json(leader, leader_id=resultado["leader_id"])


@api_bp.route("/events/<int:event_id>/grupo", methods=["DELETE"])
@api_login_required
def api_desagrupar_evento(event_id: int) -> Any:
    """Solta ESTE evento do grupo — `event_id` é o satélite (paridade com o Jinja).

    Não restaura os campos comerciais: eles foram apagados no agrupamento. O que existe é a cópia
    gravada no histórico do evento, para consulta.
    """
    from app.calendar import group_ops

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_group():
        return json_error("Sem permissão", 403)
    if not event.is_satellite:
        return json_error("Este evento não pertence a um grupo.", 409)

    from app.calendar.cancel_ops import CancelValidationError

    try:
        resultado = group_ops.desagrupar(event, current_user.name, datetime.now(tz=_TZ_SP))
    except CancelValidationError as exc:  # feature 306: o dia cancelado não sai do grupo
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    return _grupo_detalhe_json(event, leader_id=resultado["leader_id"])


@api_bp.route("/events/<int:leader_id>/grupo/satelites/<int:sat_id>", methods=["DELETE"])
@api_login_required
def api_remover_satelite(leader_id: int, sat_id: int) -> Any:
    """Tira um satélite a partir da tela do PRINCIPAL — o Jinja não tinha isto.

    Sem esta rota, dissolver o grupo de 13 satélites que existe no banco exigiria abrir os 13, um
    por um. Feature 306: o principal com satélites já se cancela (todos os dias, só o 1º dia com a
    passagem da venda, ou um dia pelo corte), e o dia cancelado não sai do grupo — 409 `cancelado`
    (antes, a recusa do núcleo virava 500).
    """
    from app.calendar import group_ops

    satelite = CalendarEvent.query.get(sat_id)
    if satelite is None:
        return json_error("Evento não encontrado", 404)
    if not _can_group():
        return json_error("Sem permissão", 403)
    if satelite.group_leader_id != leader_id:
        return json_error("Este evento não é satélite deste grupo.", 404)

    from app.calendar.cancel_ops import CancelValidationError

    try:
        group_ops.desagrupar(satelite, current_user.name, datetime.now(tz=_TZ_SP), lider_esperado=leader_id)
    except CancelValidationError as exc:
        db.session.rollback()
        return _recusa_do_cancelado(exc)
    leader = CalendarEvent.query.get(leader_id)
    return _grupo_detalhe_json(leader, leader_id=leader_id)


@api_bp.route("/events/<int:event_id>/grupo", methods=["PATCH"])
@api_login_required
def api_renomear_grupo(event_id: int) -> Any:
    """Define, edita ou limpa o nome do grupo. Corpo: `{"group_name": str | null}`.

    Só no principal — `group_name` gravado num satélite é ignorado por toda a leitura. Nome vazio
    volta ao fallback (o título do evento).
    """
    from app.calendar import group_ops

    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    if not _can_group():
        return json_error("Sem permissão", 403)
    negado = trava_do_cancelado(event)
    if negado:
        return negado
    if not event.is_group_leader:
        return json_error("Apenas o evento principal de um grupo pode ser renomeado.", 409)

    body = request.get_json(silent=True) or {}
    group_ops.renomear_grupo(
        event,
        body.get("group_name"),
        current_user.name,
        datetime.now(tz=_TZ_SP),
    )
    return _event_detail_json(event)
