"""Serialização de leitura da Agenda/Eventos (feature 145, US1).

Fonte única do formato JSON de leitura consumido pela SPA React: o RESUMO do evento
(`serialize_event_summary`) e o DETALHE (`serialize_event_detail`, que já mora aqui — o
"Incremento B" prometido pela 145 foi entregue). Reaproveita os parsers e a query de mês da view
Jinja (Princípio I) — não duplica lógica.

RBAC: este módulo **não tem rota nem gate próprio** — quem gateia é a view que o chama
(`api_event_detail`, em `agenda.py`). O que ele faz é decidir, por papel, QUAIS BLOCOS entram no
JSON, e a fonte disso é `_role_flags(user, impersonate)`: `show_comercial` (COMERCIAL, FINANCEIRO
ou SUPERADMIN) libera venda/cobrança/contratos; `show_financeiro` (FINANCEIRO ou SUPERADMIN), o
bloco financeiro; `is_comercial`, quem tem o módulo de Orçamento. As flags respeitam a
impersonação do "Ver como" — o superadmin vendo "como Casting" não recebe o que Casting não vê.

Bloco ausente = seção que não renderiza: é assim que o RBAC chega à tela, nunca por decisão do
React (Princípio XIII). Desde a feature 301, `venda.orcamento` sai para quem tem o módulo de
Orçamento **seja o orçamento de quem for** — não há mais checagem de dono aqui; o que ainda depende
de autoria é `pode_gerir`, que diz se a pessoa pode mexer no vínculo. FINANCEIRO continua sem o
orçamento e só com `tem_orcamento`. Tabela de gates em `docs/01` §4.3.
"""

from datetime import UTC, date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Any
from zoneinfo import ZoneInfo

from sqlalchemy import or_

from app.calendar import pedido_de_nota_ops
from app.constants import (
    EVENT_TYPE_SHOW,
    EVENT_TYPE_VIRTUAL,
    PIX_ESTADO_LIGADO_AUTO,
    PIX_ESTADOS_LIGADOS,
    PIX_SUGESTAO_REPASSE,
    SEPARADOR_PERFIL,
    SITUACAO_EXCLUSAO_SOLICITADA,
    RoleName,
    now_sp,
)
from app.models import (
    CalendarEvent,
    ClientFeedback,
    ContaRecebimento,
    EventContract,
    EventInvoice,
    EventLog,
    EventPayment,
    EventRating,
    EventReimbursement,
    OrcamentoHistory,
    PixRecebido,
    SiteSetting,
    SpecialExpense,
    User,
)

if TYPE_CHECKING:
    from app.financeiro.cobranca_ops import VendaResumo


def _pix_dos_pagamentos(ids: list[int]) -> dict[int, dict]:
    """O PIX que criou ou conciliou cada pagamento (feature 318), para a tela dizer de onde veio."""
    if not ids:
        return {}
    alvo = set(ids)
    achados: dict[int, dict] = {}
    candidatos = PixRecebido.query.filter(
        PixRecebido.estado.in_(PIX_ESTADOS_LIGADOS),
        or_(PixRecebido.event_payment_id.in_(ids), PixRecebido.tipo_sugestao == PIX_SUGESTAO_REPASSE),
    ).all()
    for pix in candidatos:
        for pid in [pix.event_payment_id, *(pix.pagamentos_extra or [])]:
            if pid in alvo:
                achados[pid] = {
                    "id": pix.id,
                    "pagador": pix.pagador_nome,
                    "recebido_em": pix.recebido_em.isoformat(timespec="seconds"),
                    "automatico": pix.estado == PIX_ESTADO_LIGADO_AUTO,
                    "decidido_por": pix.decidido_por.name if pix.decidido_por else None,
                    "conta": pix.conta.apelido if pix.conta else None,
                }
    return achados


def _money(value: Any) -> float | None:
    """Converte Decimal/None em float (JSON não serializa Decimal)."""
    return float(value) if value is not None else None


def _event_type_serializado(event) -> str:
    """Tipo do evento como o frontend o lê.

    `parse_event_type` extrai o tipo do prefixo `(TIPO)` do título — convenção dos eventos que vêm
    do Google Calendar. Vendas da Loja de Interações Virtuais (feature 205) nascem na plataforma e
    **não** carregam esse prefixo: o tipo está na coluna. Sem este fallback, a seção da venda nunca
    renderizaria, porque o payload diria `event_type: ""`.

    O fallback é deliberadamente estreito (só `VIRTUAL`) para não mudar o que a agenda já devolve
    para os demais tipos — Princípio IV.
    """
    from app.calendar.routes import parse_event_type

    if event.event_type == EVENT_TYPE_VIRTUAL:
        return EVENT_TYPE_VIRTUAL
    return parse_event_type(event.title)


def serialize_event_summary(event: CalendarEvent, pedido_da_venda: datetime | None = None) -> dict[str, Any]:
    """Resumo de um evento para a lista/calendário da agenda (data-model.md: EventoResumo).

    Sem nenhum dado financeiro — a agenda não expõe valores. É o serializador único do mês, do
    dia e da busca, e vai a todo papel que vê a agenda (inclusive o revendedor EducaManto): a
    `situacao` (feature 303) leva só o código e a data — sem dinheiro, motivo nem autor. A
    precedência entre cancelado, sumiço e pedido de exclusão vem pronta do modelo.

    `pedido_da_venda` (feature 315): o carimbo do pedido de "todos os dias" feito no principal,
    calculado em lote por quem chama (`solicitacao_ops.solicitacoes_da_venda`) — o dia sem
    situação própria aparece como "exclusao_solicitada" desde ele.
    """
    # Import tardio: parsers vivem no blueprint calendar (evita import circular no boot).
    from app.calendar.routes import parse_characters

    situacao, desde = event.situacao, event.situacao_desde
    if situacao is None and pedido_da_venda is not None:
        situacao, desde = SITUACAO_EXCLUSAO_SOLICITADA, pedido_da_venda
    return {
        "id": event.id,
        "title": event.title,
        "event_type": _event_type_serializado(event),
        "start_at": event.start_at.isoformat() if event.start_at else None,
        "end_at": event.end_at.isoformat() if event.end_at else None,
        "location": event.location or None,
        "characters": parse_characters(event.title),
        "is_satellite": event.is_satellite,
        "group_name": event.group_name or None,
        "confirmed": event.confirmed_at is not None,
        "situacao": situacao,
        "situacao_desde": desde.isoformat() if desde else None,
    }


def _nome_usuario(user_id: int | None) -> str | None:
    """Nome do usuário pelo id, ou `None` — para os campos de autoria do cancelamento (224)."""
    if user_id is None:
        return None
    user = User.query.get(user_id)
    return user.name if user else None


def client_of_event(event: CalendarEvent) -> tuple[str | None, str | None]:
    """(nome, telefone exibível) da cliente principal do evento, para a busca da agenda.

    Preferência: EventClient "Contratante" → primeiro EventClient → `event.client`
    (denormalizado, eventos pré-feature 100). `(None, None)` quando não há cliente.
    """
    chosen = None
    for event_client in event.event_clients:
        if event_client.client is None:
            continue
        if (event_client.relationship_type or "").lower() == "contratante":
            chosen = event_client.client
            break
        if chosen is None:
            chosen = event_client.client
    if chosen is None:
        chosen = event.client
    if chosen is None:
        return None, None
    return chosen.name, chosen.phone_display or chosen.phone


def build_agenda_month(year: int, month: int) -> dict[str, Any]:
    """Monta a resposta da agenda de um mês: eventos + índice por dia (para o calendário).

    Usa a mesma query da view (`_query_month_events`), então o conjunto de eventos é idêntico
    ao que o sistema atual mostra. `by_day` espalha eventos de vários dias por todos os dias
    que eles cobrem dentro do mês (como o calendário Jinja).
    """
    from app.calendar.routes import _query_month_events
    from app.calendar.solicitacao_ops import solicitacoes_da_venda

    events = _query_month_events(year, month)
    da_venda = solicitacoes_da_venda(events)
    summaries = [serialize_event_summary(e, da_venda.get(e.id)) for e in events]

    by_day: dict[str, list[int]] = {}
    for event in events:
        if not event.start_at:
            continue
        start_day = event.start_at.date()
        end_day = event.end_at.date() if event.end_at else start_day
        cursor = start_day
        while cursor <= end_day:
            if cursor.year == year and cursor.month == month:
                by_day.setdefault(cursor.isoformat(), []).append(event.id)
            cursor = cursor.fromordinal(cursor.toordinal() + 1)

    return {"ym": f"{year:04d}-{month:02d}", "events": summaries, "by_day": by_day}


def _role_flags(user: Any, impersonate: str | None) -> dict[str, bool]:
    """Flags de visibilidade por papel, com a MESMA lógica da view `event_detail`.

    Respeita a impersonação de papel do SUPERADMIN (ver o sistema como outro papel).
    """
    is_real_sa = any(r.name == RoleName.SUPERADMIN for r in user.roles)
    active = impersonate if (impersonate and is_real_sa) else None

    def has(role: str) -> bool:
        if active:
            return active.upper() == role.upper()
        return any(r.name.upper() == role.upper() for r in user.roles)

    is_superadmin = has(RoleName.SUPERADMIN)
    return {
        "show_casting": has(RoleName.CASTING) or is_superadmin,
        "show_figurino": has(RoleName.FIGURINO) or is_superadmin,
        "show_comercial": has(RoleName.COMERCIAL) or has(RoleName.FINANCEIRO) or is_superadmin,
        # feature 246 — agrupar/desagrupar/renomear grupo. Mesmo trio do `_can_group` da escrita;
        # aqui a flag passa pela impersonação, então o superadmin vendo "como Casting" não vê o
        # painel, embora a API ainda aceitasse o comando dele.
        "can_group": has(RoleName.COMERCIAL) or has(RoleName.FINANCEIRO) or is_superadmin,
        # feature 239, revista na 301 — quem tem o módulo de Orçamento (`_require_vendas` em
        # `orcamento_read.py`: COMERCIAL ou SUPERADMIN) e por isso consegue abrir qualquer
        # orçamento do histórico, seja de quem for. Não há mais checagem de dono na leitura.
        "is_comercial": has(RoleName.COMERCIAL),
        "show_financeiro": has(RoleName.FINANCEIRO) or is_superadmin,
        "show_ensaio": has(RoleName.ENSAIO) or has(RoleName.CASTING) or is_superadmin,
        "is_superadmin": is_superadmin,
        # Escrita de nível-evento (feature 149): confirmar = Comercial/SA; logística = _CAN_EDIT_EVENT.
        "can_confirm": has(RoleName.COMERCIAL) or is_superadmin,
        "can_edit_event": (
            has(RoleName.CASTING)
            or has(RoleName.FIGURINO)
            or has(RoleName.COMERCIAL)
            or has(RoleName.FINANCEIRO)
            or is_superadmin
        ),
        # Excluir/cancelar evento: só Superadmin (feature 224 — a ação mexe em dinheiro já
        # recebido, comissão paga e devolução). O Comercial passou a SOLICITAR.
        "can_delete": is_superadmin,
        "can_request_delete": has(RoleName.COMERCIAL) or is_superadmin,
        # Editar campos centrais em bloco (feature 184): mesmo nível de _can_create_event —
        # mais restrito que can_edit_event porque cobre os mesmos campos financeiros da criação.
        "can_edit_core": has(RoleName.COMERCIAL) or is_superadmin,
        # Presentes 3D (feature 200): todo mundo que abre o evento SHOW LÊ a lista; só o
        # Artista 3D (e o Superadmin) vincula/edita/remove — mesmo gate dos endpoints
        # `/api/3d/*` e `/api/events/<id>/3d-gifts`.
        "can_manage_3d": has(RoleName.ARTISTA_3D) or is_superadmin,
    }


def flags_do_detalhe(event: CalendarEvent, user: Any, impersonate: str | None) -> dict[str, bool]:
    """As flags do detalhe: as de `_role_flags` mais as do cancelado (features 306, 306b e 312).

    - `can_edit_venda_cancelado`: cancelado e Superadmin (segue a impersonação, como `can_group`;
      o servidor confere o papel real);
    - `can_edit_pagamentos`: no vivo, `can_edit_event`; no cancelado, `can_edit_venda_cancelado`.
    - `can_edit_motivo_cancelado` (306b): cancelado e Superadmin ou Comercial.
    - Feature 312 (Q7 do dono): no cancelado, `somente_consulta` e as permissões de escrita da
      tela desligadas — a tela esconde o que grava em vez de mostrar e recusar; `desfazer` guarda
      o que o soltar presente e o desligar formulário precisam (`desfazer_*`) (a opção A da Q7 os deixa livres).

    Ficam fora de `_role_flags` porque ela também serve à agenda, que não tem evento.
    """
    flags = _role_flags(user, impersonate)
    cancelado = event.is_cancelled
    flags["can_edit_venda_cancelado"] = bool(cancelado and flags["is_superadmin"])
    flags["can_edit_pagamentos"] = (
        flags["can_edit_venda_cancelado"] if cancelado else flags["can_edit_event"]
    )
    # Feature 306b: o texto do motivo, Superadmin ou Comercial (segue o "Ver como", como as outras
    # flags; o servidor confere o papel real em `pode_editar_motivo_do_cancelado`).
    flags["can_edit_motivo_cancelado"] = bool(
        cancelado and (flags["is_superadmin"] or flags["is_comercial"])
    )
    if cancelado:
        flags["somente_consulta"] = True
        flags["desfazer_presente_3d"] = flags["can_manage_3d"]
        flags["desfazer_formulario"] = flags["can_edit_core"]
        for nome in (
            "can_edit_event",
            "can_edit_core",
            "can_confirm",
            "can_group",
            "can_manage_3d",
            "can_request_delete",
        ):
            flags[nome] = False
    return flags


def _cancelamento_do_detalhe(event: CalendarEvent, flags: dict[str, bool]) -> dict[str, Any] | None:
    """O `ResumoCancelado` (contracts §0) com as flags; `None` no evento vivo."""
    if not event.is_cancelled:
        return None
    from app.calendar.cancel_ops import (
        limites_da_devolucao,
        resumo_cancelado,
        serializar_resumo_cancelado,
    )

    resumo = resumo_cancelado(event)
    if resumo is None:
        return None
    out = serializar_resumo_cancelado(resumo, flags)
    if flags.get("can_edit_venda_cancelado"):
        from app.calendar import cancel_ops

        out["limites_devolucao"] = limites_da_devolucao(event)
        # Feature 306, H6: a lista do ato (das linhas congeladas), pelo módulo — a mutação do 45c a troca.
        # No satélite do "todos" as linhas moram na linha do principal: a dele, recortada no dia.
        from app.constants import REGIME_SATELITE

        canc = event.cancelamento
        if canc is not None and canc.regime == REGIME_SATELITE and canc.group_leader_id:
            from app.models import EventCancellation

            do_principal = EventCancellation.query.filter_by(event_id=canc.group_leader_id).one_or_none()
            out["elenco"] = cancel_ops._elenco_do_resumo(do_principal, dia_id=event.id)
        else:
            out["elenco"] = cancel_ops._elenco_do_resumo(canc)
    return out


def serializar_cancelamento(event: CalendarEvent, user: Any, impersonate: str | None) -> dict[str, Any] | None:
    """O mesmo `event.cancelamento` do detalhe, para as respostas das escritas da 306.

    Só com `show_comercial`: o Casting e os demais papéis não recebem o bloco.
    """
    flags = flags_do_detalhe(event, user, impersonate)
    if not flags["show_comercial"]:
        return None
    return _cancelamento_do_detalhe(event, flags)


def _serialize_logs(event_id: int) -> list[dict[str, Any]]:
    """Histórico do evento, mais recente primeiro, horário em São Paulo (como a view)."""
    tz_sp = ZoneInfo("America/Sao_Paulo")
    logs = []
    raw = (
        EventLog.query.filter_by(event_id=event_id)
        .order_by(EventLog.created_at.desc())
        .all()
    )
    for log in raw:
        dt = log.created_at
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=UTC)
        dt = dt.astimezone(tz_sp)
        logs.append(
            {
                "ts": dt.strftime("%d/%m/%Y %H:%M"),
                "actor_name": log.actor_name,
                "actor_role": log.actor_role,
                "message": log.message,
            }
        )
    return logs


def _serialize_talent(talent: Any, show_pii: bool) -> dict[str, Any]:
    """Talento escalado, com o que a tela de detalhe mostra no card (feature 190).

    Inclui o número de WhatsApp já pronto (`Talent.whatsapp_number` — fonte única do formato
    com DDI), as medidas de figurino exibidas no card de Figurino do evento e o rosto
    (`photo_url`, feature 215) — o mesmo avatar que a busca de casting mostra ao escalar.

    Documento e nascimento (`birth_date`/`cpf`/`rg`/`doc_photo_path`) só saem com `show_pii`:
    são os campos que o "Exportar elenco" da tela antiga oferecia, e ela só abria para
    Casting/Comercial/Superadmin. Sem o gate, Figurino/Ensaio/3D — que leem o mesmo detalhe —
    passariam a receber CPF e RG de todo mundo escalado.
    """
    data = {
        "id": talent.id,
        "name": talent.full_name,
        "artistic_name": talent.artistic_name,
        "photo_url": talent.photo_face_path,
        "first_name": (talent.full_name or "").split(" ")[0],
        "whatsapp": talent.whatsapp_number or None,
        "size_top": talent.clothing_size_top or None,
        "size_bottom": talent.clothing_size_bottom or None,
        "shoe_size": talent.shoe_size or None,
        "height_cm": talent.height_cm,
    }
    if show_pii:
        data["birth_date"] = talent.birth_date.isoformat() if talent.birth_date else None
        data["cpf"] = talent.cpf or None
        data["rg"] = talent.rg or None
        data["doc_photo_path"] = talent.doc_photo_path or None
    return data


def _perfil_da_vaga(role: Any) -> str | None:
    """O texto que o casting lê sob o nome do personagem (feature 322, FR-001 a FR-003).

    O tipo vendido no orçamento (`perfil_vendido`: tipo e "show"), seguido das marcas que as flags
    dizem AGORA ("cantor", "com maquiagem") — as flags mudam depois da venda (o superadmin desmarca a
    maquiagem) e o card não pode desmentir o 💄. Sem orçamento, só as marcas ("Cantor · com
    maquiagem"). Pronto aqui para a tela não montar frase nem conhecer a tabela. Vaga de apoio
    (`extra`) não tem perfil: o nome dela já diz o que é.
    """
    if role.role_type == "extra":
        return None
    partes = [role.perfil_vendido] if role.perfil_vendido else []
    # "Cantor · show" já diz que canta; repetir "cantor" seria ruído.
    if role.is_singer and not (role.perfil_vendido or "").startswith("Cantor"):
        partes.append("cantor")
    if role.needs_makeup:
        partes.append("com maquiagem")
    if not partes:
        return None
    texto = SEPARADOR_PERFIL.join(partes)
    return texto[0].upper() + texto[1:]


def _serialize_role(
    role: Any,
    show_casting: bool,
    availability: dict[int, dict[str, str]],
    show_pii: bool,
    alertas_figurino: dict[int, dict[str, Any]] | None = None,
    transporte_valor: Decimal | None = None,
    is_superadmin: bool = False,
) -> dict[str, Any]:
    """Um cargo do elenco. `cache_value` (cachê) só para casting/superadmin (dado do casting).

    Args:
        role: O `EventRole`.
        show_casting: Se quem lê enxerga os dados de casting (cachês, teto, carrinho).
        availability: Agenda do talento na janela do evento, por `talent_id`.
        show_pii: Se os dados pessoais do talento vão no payload.
        alertas_figurino: Manutenções abertas por ficha de figurino.
        transporte_valor: Parcela de UM veículo do evento (feature 239) — o MESMO número para
            todos os papéis; o chamador calcula uma vez só (`valor_transporte_papel`).
        is_superadmin: Se quem lê é superadmin. Só ele recebe o teto do orçamento (`cache_cap`)
            e a conta que o produziu (`cache_cap_note`, feature 239) — para o casting o número
            do teto continua fora do payload, ele só vê o aviso de que passou dele.
    """
    from app.calendar.casting_ops import e_vaga_de_presenca

    sheet = role.figurino_sheet
    data: dict[str, Any] = {
        "role_id": role.id,
        "character_name": role.character_name,
        "role_type": role.role_type,
        "talent": _serialize_talent(role.talent, show_pii) if role.talent else None,
        "figurino_done": role.figurino_done_at is not None,
        "invite_status": role.invite_status,
        "dismissed": role.dismissed_at is not None,
        # feature 184 — necessários para pré-preencher o formulário de edição de evento.
        "figurino_sheet_id": role.figurino_sheet_id,
        "needs_makeup": bool(role.needs_makeup),
        "is_singer": bool(role.is_singer),
        # feature 190 — densidade do card de casting/figurino da tela de detalhe.
        "figurino_sheet_name": sheet.character_name if sheet else None,
        "figurino_done_at": (
            role.figurino_done_at.isoformat() if role.figurino_done_at else None
        ),
        "assigned_at": role.assigned_at.isoformat() if role.assigned_at else None,
        "payment_status": role.payment_status or "nao_pago",
        "availability": (
            availability.get(role.talent_id) if role.talent_id else None
        ),
        # feature 225b — manutenção aberta na ficha deste personagem, ou None. `impede_uso`
        # significa que a peça não pode ir para o evento até o conserto.
        "figurino_manutencao": (
            (alertas_figurino or {}).get(role.figurino_sheet_id)
            if role.figurino_sheet_id
            else None
        ),
        # Feature 239 (decisões 9/11): a vaga de presença é somente leitura no casting — a tela
        # mostra quem está designado, sem campo de dinheiro nem ações. O flag vem SEMPRE (fora
        # do `show_casting`) porque é ele que define a anatomia do card, não a permissão.
        "is_presence": e_vaga_de_presenca(role),
        # Feature 322: o que o casting precisa saber para fechar a vaga — vai a TODO leitor do
        # elenco (não carrega dinheiro) — e de onde vieram a vaga e o talento atual.
        "perfil": _perfil_da_vaga(role),
        "criada_pelo_sistema": bool(role.criada_pelo_sistema),
        "escalado_pelo_comercial": bool(role.escalado_pelo_comercial),
        # Feature 339: o título passou a pedir este personagem menos vezes, e as vagas dele estão
        # todas ocupadas — vai a todo leitor do elenco (não carrega dinheiro).
        "sobrando": _sobra_da_vaga(role),
    }
    # Feature 401: a vaga é paga pelo valor fechado da pessoa. Sem número: o nome do pacote sai para
    # todos os papéis que veem a vaga; o cachê continua no bloco de quem vê cachê.
    fechado = role.valor_fechado_pessoa if role.valor_fechado_pessoa_id else None
    data["valor_fechado"] = (
        {"pacote_id": fechado.valor_fechado_id, "nome": fechado.pacote.nome} if fechado else None
    )
    # Nenhum dado de dinheiro sai para a vaga de presença: sem valor no payload, nenhuma tela
    # futura consegue reintroduzir o campo por descuido.
    if show_casting and not data["is_presence"]:
        data["cache_value"] = _money(role.cache_value)
        data["travel_cache"] = _money(role.travel_cache)
        # Feature 239 — decisão 18: o teto do orçamento e a conta dele saem SÓ para o
        # superadmin. `cache_cap_efetivo` (abaixo) continua indo para o casting porque é dele
        # que sai o aviso "acima do limite" da feature 238 — o aviso não cita valor na tela.
        if is_superadmin:
            data["cache_cap"] = _money(role.cache_cap)
            data["cache_cap_note"] = role.cache_cap_note
            # Feature 339: quem autorizou acima do limite, e quando — mesmo corte do `cache_cap`.
            data["teto_autorizado"] = _money(role.teto_autorizado)
            data["teto_autorizado_por"] = role.autorizador.name if role.autorizador else None
            data["teto_autorizado_em"] = (
                role.teto_autorizado_em.isoformat() if role.teto_autorizado_em else None
            )
        # Feature 239 — carrinho de transporte fora de SP. `cache_cap_efetivo` já vem pronto para
        # a tela não reimplementar a regra do servidor: a conta do teto mora em um lugar só —
        # desde a 339, `teto_ops.teto_efetivo`, a MESMA função que a trava de `assign_role` usa
        # (antes eram dois `max` escritos à mão, um em cada ponta).
        from app.calendar.teto_ops import teto_efetivo

        parcela = transporte_valor or Decimal("0")
        data["does_transport"] = bool(role.does_transport)
        data["transporte_valor"] = _money(parcela)
        data["cache_cap_efetivo"] = _money(
            teto_efetivo(role, parcela if role.does_transport else Decimal("0"))
        )
    return data


def _dados_vivos_do_aviso(n: Any, event: CalendarEvent) -> dict[str, Any]:
    """`dados` da faixa (339) com o que vale AGORA na vaga a mais (converge, T048).

    A chave do aviso guarda o nome normalizado (sem acento: "MÔNICA" viraria "MONICA") e as
    contagens do dia em que ele nasceu; a faixa mostra a grafia da vaga e quantas estão ocupadas
    hoje. Sem vaga do personagem (já resolvida), fica o que a chave diz.
    """
    from app.calendar.titulo_ops import chave_do_nome, contar_personagens
    from app.notificacoes import notificacoes_ops

    dados = notificacoes_ops.dados_do_aviso(n)
    if n.kind != notificacoes_ops.KIND_EVENTO_VAGA_SOBRANDO or not dados.get("personagem"):
        return dados
    chave = dados["personagem"]
    vagas = [
        r for r in event.roles if r.role_type != "extra" and chave_do_nome(r.character_name) == chave
    ]
    if vagas:
        dados["personagem"] = vagas[0].character_name
        dados["pedido"] = contar_personagens(event.title).get(chave, 0)
        dados["vagas"] = sum(1 for r in vagas if r.talent_id)
        # Feature 390: a faixa oferece "É o mesmo personagem" para a primeira vaga marcada. As
        # chaves só existem quando há o que oferecer — a faixa da 339 segue com o formato dela.
        marcadas = sorted((r for r in vagas if r.sobrando_desde and r.talent_id), key=lambda r: r.id)
        if marcadas:
            from app.calendar.titulo_ops import nomes_novos_da_vaga

            nomes = nomes_novos_da_vaga(event, marcadas[0])
            if nomes:
                dados["nomes_novos"] = nomes
                dados["vaga_id"] = marcadas[0].id
                dados["artista"] = marcadas[0].talent.full_name if marcadas[0].talent else None
    return dados


def _sobra_da_vaga(role: Any) -> dict[str, Any] | None:
    """`{pedido, vagas, nomes_novos}` da vaga marcada como sobrando (339; nomes novos da 390), ou `None`."""
    if role.sobrando_desde is None or role.role_type == "extra":
        return None
    from app.calendar.titulo_ops import chave_do_nome, contar_personagens, nomes_novos_da_vaga

    evento = role.event
    chave = chave_do_nome(role.character_name)
    vagas = sum(
        1 for r in evento.roles if r.role_type != "extra" and chave_do_nome(r.character_name) == chave
    )
    sobra: dict[str, Any] = {"pedido": contar_personagens(evento.title).get(chave, 0), "vagas": vagas}
    nomes = nomes_novos_da_vaga(evento, role)
    if nomes:
        sobra["nomes_novos"] = nomes
    return sobra


def _compute_kpi(event: CalendarEvent) -> dict[str, Any]:
    """KPIs financeiros agregados pelo grupo comercial — mesma fórmula da view `event_detail`.

    Feature 306: custo, gastos e BV pelos dias vivos (`dias_vivos`): o dia cortado já saiu da venda
    do grupo, e o cachê e os gastos dele não pesam mais no lucro do principal.
    """
    from app.calendar.casting_ops import e_vaga_de_presenca
    from app.calendar.group_ops import dias_vivos
    from app.calendar.routes import _group_events
    from app.financeiro.credito_ops import ids_de_devolucao_fora_do_resultado

    settings = SiteSetting.query.get(1)
    default_rate = Decimal(str(
        settings.default_commission_rate
        if settings and settings.default_commission_rate is not None
        else 2
    ))
    group = _group_events(event)
    kpi_event = group[0]
    vivos = dias_vivos(event) or [kpi_event]
    rate = (
        Decimal(str(kpi_event.commission_rate))
        if kpi_event.commission_rate is not None else default_rate
    )
    # A vaga de presença não custa nada (feature 239, decisão 10): incluí-la aqui distorceria
    # lucro, margem e a comissão exibida no detalhe do evento.
    cost = sum(
        (
            r.cache_value or 0
            for ge in vivos
            for r in ge.roles
            if r.talent_id and not e_vaga_de_presenca(r)
        ),
        Decimal("0"),
    )
    expenses_total = sum(
        (
            e.amount
            for e in SpecialExpense.query.filter(
                SpecialExpense.event_id.in_([ge.id for ge in vivos]),
                SpecialExpense.status == "aprovado",
                # Feature 400: a devolução da redução já saiu da venda; descontá-la aqui seria de novo.
                SpecialExpense.id.notin_(ids_de_devolucao_fora_do_resultado()),
            ).all()
        ),
        Decimal("0"),
    )
    bv_total = sum(
        (
            Decimal(a.amount_brl)
            for ge in vivos for a in ge.acrescimos if a.is_bv and a.amount_brl
        ),
        Decimal("0"),
    )
    sale = Decimal(kpi_event.sale_value or 0)
    # Feature 267: o número exibido passa a ser o que o Financeiro paga. Antes eram 2% flat
    # sobre venda−BV aqui e a régua de 9 ramos lá, e a tela do evento mostrava um valor que a
    # planilha nunca confirmava. `kpi_event` é o LÍDER do grupo — venda e comissão vivem só nele.
    from app.financeiro.comissoes_ops import (
        _commission_beneficiary,
        comissao_do_vendedor_exibida,
        comissao_exibida_do_evento,
    )

    commission, commission_source = comissao_exibida_do_evento(kpi_event, settings)
    # Feature 338: a comissão do vendedor EducaManto sai à parte — `commission` é só a do evento,
    # que no EducaManto é do responsável (o nome dele vai junto, para a tela não pôr o do vendedor).
    seller_commission, seller_commission_name = comissao_do_vendedor_exibida(kpi_event, settings)
    beneficiario = _commission_beneficiary(kpi_event, settings)
    # `lucro` segue sem descontar comissão: é o que a dica da tela declara ("venda − cachês −
    # gastos"). Mudar isso é decisão de negócio, não correção.
    lucro = sale - Decimal(cost) - expenses_total - bv_total
    return {
        "sale_value": _money(sale),
        "cost": _money(cost),
        "expenses_total": _money(expenses_total),
        "bv_total": _money(bv_total),
        "commission": _money(commission),
        "lucro": _money(lucro),
        # `rate` só descreve o número quando ele é ESTIMATIVA. Vindo da linha real ele não é
        # derivável de um percentual único (EducaManto incide sobre o lucro), e estampar
        # "Comissão (2,5%)" sobre esse valor seria uma conta que não fecha.
        "rate": float(rate),
        "commission_source": commission_source,
        "commission_beneficiary": beneficiario.name if beneficiario else None,
        "seller_commission": _money(seller_commission),
        "seller_commission_name": seller_commission_name,
        "group_size": len(vivos),
        "seller": kpi_event.seller.name if kpi_event.seller else None,
    }


def _compute_cobranca(event: CalendarEvent, venda: "VendaResumo") -> dict[str, Any]:
    """Cobrança da página do evento, pela MESMA conta da Home (feature 299, SC-003).

    O grupo é uma venda só: o valor é o do principal e o recebido soma os comprovantes de todos os
    eventos do grupo. Com cronograma, o saldo é valor menos recebido — as parcelas só dão a data.
    O "hoje" é o de São Paulo (antes era o UTC do servidor).

    As três chaves antigas (`outstanding`, `due`, `enabled`) mantêm nome e tipo: o bundle em cache e
    `_serialize_mensagens` leem só elas. As novas são opcionais no TS.
    """
    from app.financeiro import cobranca_ops

    return {
        "outstanding": _money(max(venda.saldo or Decimal("0"), Decimal("0"))),
        "due": venda.vencimento.isoformat() if venda.vencimento else None,
        "enabled": cobranca_ops.pode_copiar_cobranca(venda, event, now_sp().date()),
        "valor": _money(venda.valor),
        "recebido": _money(venda.recebido),
        # Feature 306: a devolução à cliente do grupo, à parte (o saldo já a desconta do recebido).
        "devolvido": _money(venda.devolvido),
        # Feature 397: o ISS que a cliente reteve nos comprovantes do grupo, à parte. O saldo
        # (`outstanding`), o `quitado` e o `sinal_pendente` já o descontam; o `recebido`, não.
        "iss_retido": _money(venda.iss_retido),
        "quitado": venda.quitada,
        # Cortesia ou permuta não é venda: a página não diz "falta R$ 0,00" nem "Quitado".
        "cortesia": venda.cortesia,
        "sem_valor": venda.sem_valor,
        "valor_simbolico": venda.valor_simbolico,
        "sinal_pendente": venda.sinal_pendente,
        "vencimento_origem": venda.vencimento_origem,
        "escopo": cobranca_ops.escopo_do_evento(venda, event),
        "grupo_tamanho": venda.eventos_vivos,
    }


def _serialize_ratings(event_id: int) -> dict[str, Any]:
    """Avaliações dos artistas sobre o evento (portal do talento) + média geral.

    Cada avaliação traz as sub-avaliações por categoria já rotuladas com o nome do avaliado,
    para a tela montar as tags ("Coord. · Matheus ★★★★★") sem uma segunda consulta.
    """
    ratings = (
        EventRating.query.filter_by(event_id=event_id)
        .order_by(EventRating.submitted_at.desc())
        .all()
    )
    items = [
        {
            "id": r.id,
            "talent_name": r.talent.full_name if r.talent else "—",
            "score": r.score,
            "comment": r.comment,
            "submitted_at": r.submitted_at.isoformat() if r.submitted_at else None,
            "sub_ratings": [
                {
                    "category": sub.category,
                    "subject_name": (
                        sub.subject_talent.full_name if sub.subject_talent else None
                    ),
                    "score": sub.score,
                    "comment": sub.comment,
                }
                for sub in r.sub_ratings
            ],
        }
        for r in ratings
    ]
    average = round(sum(r.score for r in ratings) / len(ratings), 1) if ratings else None
    return {"items": items, "average": average, "count": len(ratings)}


def _serialize_client_feedbacks(event_id: int) -> list[dict[str, Any]]:
    """Avaliações da cliente (link público `/avaliar/<token>`), mais recente primeiro."""
    return [
        {
            "id": f.id,
            "score": f.score,
            "comment": f.comment,
            "client_name": f.client_name,
            "tags": f.tags_list,
            "submitted_at": f.submitted_at.isoformat() if f.submitted_at else None,
        }
        for f in ClientFeedback.query.filter_by(event_id=event_id)
        .order_by(ClientFeedback.submitted_at.desc())
        .all()
    ]


def _serialize_gastos(group_ids: list[int]) -> list[dict[str, Any]]:
    """Gastos extras APROVADOS dos dias que o painel lê (`cancel_ops.dias_dos_gastos`).

    No evento vivo são os dos dias vivos, os mesmos que entram como custo em `_compute_kpi` — aqui
    detalhados para a grade "Gastos extras vinculados" da tela. No cancelado não há KPI: a grade
    mostra a devolução e a multa dos dias dele (feature 306).
    """
    return [
        {
            "id": e.id,
            "description": e.description,
            "category": e.category,
            "amount": _money(e.amount),
            "expense_date": e.expense_date.isoformat() if e.expense_date else None,
            "receipt_path": e.receipt_path,
        }
        for e in SpecialExpense.query.filter(
            SpecialExpense.event_id.in_(group_ids),
            SpecialExpense.status == "aprovado",
        )
        .order_by(SpecialExpense.expense_date.desc(), SpecialExpense.id.desc())
        .all()
    ]


def _bv_pendente(event: CalendarEvent) -> dict | None:
    """O alerta "BV do orçamento pendente" (feature 305). Nunca derruba o detalhe do evento."""
    from app.calendar.orcamento_evento_ops import bv_do_orcamento_pendente

    try:
        return bv_do_orcamento_pendente(event)
    except Exception:  # noqa: BLE001 — um alerta não pode deixar a página do evento em branco
        import logging

        logging.getLogger(__name__).exception("bv_do_orcamento_pendente: evento %s", event.id)
        return None


def _serialize_acrescimos(event: CalendarEvent, *, mostrar_pix: bool = True) -> list[dict[str, Any]]:
    """Acréscimos tipados do evento (feature 099) — BV marcado para a tela explicar o repasse.

    Feature 306: no cancelado, o PIX do BV só sai para quem corrige a venda do cancelado
    (`mostrar_pix`); o editor da 305 trata o PIX vazio como "mantém".
    """
    return [
        {
            "id": a.id,
            "label": a.display_label,
            "tipo": a.tipo,
            "is_percent": bool(a.is_percent),
            "value": _money(a.value),
            "amount_brl": _money(a.amount_brl),
            "is_bv": bool(a.is_bv),
            "bv_recipient": a.bv_recipient,
            "bv_payment_status": a.bv_payment_status,
            # Feature 305 — o editor devolve a origem e o PIX como estão; sem isto, salvar sem mexer
            # apagava os dois. Só sai no bloco `show_comercial` (o chamador já filtra).
            "descricao": a.descricao,
            "bv_pix": a.bv_pix if mostrar_pix else None,
        }
        for a in event.acrescimos
    ]


def _serialize_installments(event: CalendarEvent) -> list[dict[str, Any]]:
    """Cronograma de parcelas do evento (feature 065), na ordem de vencimento.

    `received` é o que a planilha de pagamentos marca — a tela do evento mostra, não edita.
    """
    return [
        {
            "id": p.id,
            "due_date": p.due_date.isoformat() if p.due_date else None,
            "amount": _money(p.amount),
            "received": bool(p.received),
        }
        for p in sorted(event.installments, key=lambda p: (p.due_date or date.max))
    ]


def _material_url(path: str | None) -> str | None:
    """Normaliza o caminho de um material: registros antigos guardam o caminho relativo a
    `UPLOAD_FOLDER` (`ensaio_materials/x.pdf`); os novos, a URL já pronta de `app.storage`
    (`/uploads/...` local ou `https://...` em S3). O cliente recebe sempre algo servível.
    """
    if not path:
        return None
    if path.startswith(("http://", "https://", "/")):
        return path
    return f"/uploads/{path}"


def _serialize_materials(event: CalendarEvent) -> list[dict[str, Any]]:
    """Materiais de ensaio (arquivos e links) anexados ao evento."""
    return [
        {
            "id": m.id,
            "material_type": m.material_type,
            "label": m.label,
            "url": m.url,
            "file_path": _material_url(m.file_path),
            "created_at": m.created_at.isoformat() if m.created_at else None,
        }
        for m in event.ensaio_materials
    ]


def _group_block(event) -> dict:
    """Estado do agrupamento comercial do evento, para a tela do detalhe (feature 246).

    Devolve os três papéis possíveis num campo só (`role`), porque a interface é excludente: ou o
    evento é satélite (e aí o que importa é o caminho de volta ao principal), ou é principal (e o
    que importa é a lista de satélites), ou é avulso (e o que importa é o botão de agrupar).

    `display_name` já resolve o fallback do modelo (`group_name` ou o título do principal), para a
    tela não repetir essa regra.
    """
    if event.is_satellite:
        leader = event.group_leader
        return {
            "role": "satellite",
            "group_name": leader.group_name if leader else None,
            "display_name": leader.group_display_name if leader else None,
            "leader": {"id": leader.id, "title": leader.title} if leader else None,
            "satellites": [],
        }
    if event.is_group_leader:
        return {
            "role": "leader",
            "group_name": event.group_name or None,
            "display_name": event.group_display_name,
            "leader": None,
            "satellites": [
                {
                    "id": s.id,
                    "title": s.title,
                    "start_at": s.start_at.isoformat() if s.start_at else None,
                    # Feature 306: o principal cancelado marca os dias que caíram junto.
                    "cancelado": s.is_cancelled,
                }
                for s in sorted(event.satellites, key=lambda s: (s.start_at or datetime.max))
                # Feature 312: no principal VIVO o dia cancelado não é item do painel (continua no
                # grupo, no banco, com a devolução dele; vê-se na página de Cancelamentos). Na tela
                # do principal cancelado, a lista mostra os dias que caíram junto.
                if event.is_cancelled or not s.is_cancelled
            ],
        }
    return {
        "role": "none",
        "group_name": None,
        "display_name": None,
        "leader": None,
        "satellites": [],
    }


def _maps_url(origin: str, destination: str) -> str:
    """URL de rota do Google Maps entre dois endereços."""
    import urllib.parse

    return (
        "https://www.google.com/maps/dir/"
        + urllib.parse.quote(origin)
        + "/"
        + urllib.parse.quote(destination)
    )


def _serialize_travel(event: CalendarEvent, settings: Any) -> dict[str, Any]:
    """Estimativa de trajeto em cache + horário de saída sugerido + link do Maps."""
    from app.calendar.event_ops import suggested_departure_time

    origin = (
        settings.manto_address
        if settings and settings.manto_address
        else "R. Olga Camelini, 147 - São João Climaco, São Paulo - SP"
    )
    return {
        "time_minutes": event.travel_time_minutes,
        "distance_km": event.travel_distance_km,
        "is_outside_sp": event.is_outside_sp,
        "suggested_departure": suggested_departure_time(event, settings),
        "maps_url": _maps_url(origin, event.location) if event.location else None,
    }


def _bloco_do_contrato(event: CalendarEvent, flags: dict[str, Any]) -> dict[str, Any] | None:
    """O bloco `contrato` (feature 317), num savepoint: falha vira `None` e fica no log."""
    from flask import current_app

    from app import db
    from app.contratos import situacao_ops

    try:
        with db.session.begin_nested():
            return situacao_ops.bloco_do_evento(
                event,
                pode_cobrar_papel=bool(flags.get("can_confirm")),
                pode_conferir_papel=bool(flags.get("can_confirm")),
                hoje=now_sp().date(),
            )
    except Exception:  # noqa: BLE001 — o contrato não pode derrubar o detalhe do evento
        current_app.logger.exception("bloco do contrato falhou no evento %s", event.id)
        return None


def _serialize_mensagens(
    event: CalendarEvent, cobranca: dict[str, Any], reembolsos: list[Any]
) -> dict[str, Any]:
    """Dados fixos das mensagens de WhatsApp copiadas pela tela (feature 083).

    A saudação por horário continua sendo montada no cliente (depende da hora de quem copia);
    aqui vão só os trechos que dependem do evento.
    """
    from app.calendar.routes import _format_event_date_ptbr, parse_characters
    from app.money import format_brl

    return {
        "characters": " + ".join(parse_characters(event.title)),
        "date_line": _format_event_date_ptbr(event.start_at, event.end_at),
        "location": event.location or "",
        "cobranca_amount": format_brl(cobranca.get("outstanding") or 0, prefix=True),
        "cobranca_due": (
            date.fromisoformat(cobranca["due"]).strftime("%d/%m/%Y")
            if cobranca.get("due")
            else ""
        ),
        "reembolso_lines": [
            f"{r.description} — {format_brl(r.amount or 0, prefix=True)}"
            for r in reembolsos
            if not r.is_collected
        ],
    }


def serialize_event_detail(
    event: CalendarEvent, user: Any, impersonate: str | None
) -> dict[str, Any]:
    """Detalhe do evento para leitura, com RBAC (data-model.md). Blocos financeiros só
    entram no JSON conforme o papel — nunca serializados para quem não os veria (FR-003).
    """
    from app.calendar import solicitacao_ops
    from app.calendar.routes import parse_characters
    from app.financeiro.comissoes_ops import _edu_com_responsavel

    flags = flags_do_detalhe(event, user, impersonate)
    cancelado = event.is_cancelled
    is_ensaio = event.event_type == "ENSAIO"
    settings = SiteSetting.query.get(1)
    # Feature 315: o dia que herda o pedido de "todos os dias" feito no principal (só leitura).
    pedido_da_venda = solicitacao_ops.pedido_da_venda(event)

    data: dict[str, Any] = {
        "event": {
            "id": event.id,
            "title": event.title,
            "event_type": _event_type_serializado(event),
            # feature 190 — cabeçalho e bloco de cópia rápida da tela de detalhe.
            "description": event.description or None,
            # Marcado ou cancelado (feature 303): o link aponta para um evento que não existe mais
            # no Google. Nulo aqui também esconde o "Editar no Google Agenda" do bundle antigo.
            "google_html_link": (
                None
                if event.is_google_missing or event.is_cancelled
                else event.google_html_link or None
            ),
            "travel": _serialize_travel(event, settings),
            "start_at": event.start_at.isoformat() if event.start_at else None,
            "end_at": event.end_at.isoformat() if event.end_at else None,
            "location": event.location or None,
            "confirmed": event.confirmed_at is not None,
            "confirmed_by": event.confirmer.name if event.confirmer else None,
            # Cancelamento e solicitação de exclusão (feature 224). O evento cancelado continua
            # abrível pelo link direto — é onde se consulta o que foi vendido e devolvido.
            "cancelled_at": event.cancelled_at.isoformat() if event.cancelled_at else None,
            # Feature 312 (Q9 do dono: "apenas para os comercial, financeiro e admin"): quem cancelou
            # e por quê só com `show_comercial` (segue o "Ver como"); os outros veem só a data.
            "cancelled_by": _nome_usuario(event.cancelled_by_id) if flags["show_comercial"] else None,
            "cancellation_reason": (event.cancellation_reason or None) if flags["show_comercial"] else None,
            # O pedido de cancelamento (features 224 e 315) com o corte por papel: todos veem que
            # há pedido; motivo, autor e devolução, quem trata do cancelamento (`serializar_para`).
            # Chamado pelo módulo: o verify o troca para provar o corte.
            "deletion_request": solicitacao_ops.serializar_para(
                event, flags=flags, usuario=user, impersonando=bool(impersonate)
            ),
            "pedido_da_venda": pedido_da_venda,
            # Situação única (feature 303). `sumiu_do_google` só vem quando marcado E não
            # cancelado — a marca nunca aparece em evento cancelado.
            "situacao": (
                SITUACAO_EXCLUSAO_SOLICITADA
                if event.situacao is None and pedido_da_venda
                else event.situacao
            ),
            "sumiu_do_google": (
                {"desde": event.google_missing_since.isoformat()}
                if event.is_google_missing
                else None
            ),
            "is_satellite": event.is_satellite,
            "group_name": event.group_name or None,
            # Bloco do agrupamento comercial (feature 246). Antes daqui a SPA recebia só
            # `is_satellite` e `group_name` e não renderizava nenhum dos dois — dava para ver que
            # existia um grupo (pelo título do KPI) e não havia como mexer nele.
            "group": _group_block(event),
            # Personagens vêm da tabela EventRole (fonte de verdade) quando o evento já tem
            # roles de personagem cadastradas; só cai para o parse do título (texto livre)
            # em eventos sem EventRole de personagem — ex.: importados do Google antes de
            # qualquer edição pela plataforma (feature 239, decisão 6).
            "characters": (
                [r.character_name for r in event.roles if r.role_type == "character"]
                or parse_characters(event.title)
            ),
            "is_ensaio": is_ensaio,
            # Logística (feature 149) — não-financeiro, sempre presente.
            "makeup_time": event.makeup_time or None,
            "makeup_location": event.makeup_location or None,
            "departure_time": event.departure_time or None,
            "departure_location": event.departure_location or None,
            "needs_rehearsal": bool(event.needs_rehearsal),
        },
        "flags": flags,
    }

    # Feature 315: por que o menu "Solicitar cancelamento" vem desabilitado (a frase do servidor)
    # e, no principal com outro dia vivo, a escolha do alcance pronta — antes do retorno do ENSAIO.
    if flags.get("can_request_delete") and not event.has_pending_deletion_request:
        bloqueio = solicitacao_ops.bloqueio_do_proprio_dia(event)
        if bloqueio:
            data["event"]["pedido_bloqueado"] = bloqueio
        escolha = solicitacao_ops.escolha_do_alcance(event)
        if escolha:
            data["event"]["escolha_do_alcance"] = escolha

    # Histórico do evento — só SUPERADMIN (real e sem impersonação, mesma semântica de
    # flags["is_superadmin"]) recebe; chave ausente = o React não renderiza a seção (mesmo
    # padrão dos blocos financeiros). Precisa vir ANTES do early-return de ENSAIO, senão o
    # superadmin perderia os logs de ensaios.
    if flags["is_superadmin"]:
        data["logs"] = _serialize_logs(event.id)

    # Feature 339: as faixas que ESTA pessoa ainda não confirmou ("Ciente" é por pessoa). Sem gate
    # de papel: só saem linhas do próprio usuário — a caixa é da pessoa, o "Ver como" não a troca.
    from app.notificacoes import notificacoes_ops

    data["avisos"] = [
        {
            "id": n.id,
            "kind": n.kind,
            "title": n.title,
            "body": n.body,
            "severity": n.severity,
            "created_at": n.created_at.isoformat(timespec="seconds") if n.created_at else None,
            "dados": _dados_vivos_do_aviso(n, event),
        }
        for n in notificacoes_ops.avisos_pendentes_do_evento(user.id, event.id)
    ] if getattr(user, "id", None) else []

    # ENSAIO: painel simplificado (sem seções de show) + vínculo com o show pai — o painel
    # de ensaio do React usa `ensaio_pai` para mostrar/gerenciar órfãos (feature 057/063).
    if is_ensaio:
        parent = event.parent
        data["ensaio_pai"] = {"id": parent.id, "title": parent.title} if parent else None
        return data

    # Ensaios agendados do show + vaga de presença — painel da equipe de ensaio (restaurado
    # na 206; as ações de escrita são gated por `flags["show_ensaio"]` nos endpoints).
    data["ensaios"] = [
        {
            "id": en.id,
            "start_at": en.start_at.isoformat() if en.start_at else None,
            "end_at": en.end_at.isoformat() if en.end_at else None,
            "description": en.description or None,
            "location": en.location or None,
        }
        for en in sorted(event.ensaios, key=lambda x: (x.start_at is None, x.start_at))
        # Feature 312: o ensaio cancelado sozinho (legado, antes da 306) não é ensaio do show.
        if en.cancelled_at is None
    ]
    from app.calendar.routes import PRESENCE_CHARACTER

    presence_role = next(
        (
            r for r in event.roles
            if r.character_name == PRESENCE_CHARACTER and r.role_type == "extra"
        ),
        None,
    )
    data["presenca"] = (
        {
            "role_id": presence_role.id,
            "talent_id": presence_role.talent_id,
            "talent_name": presence_role.talent.full_name if presence_role.talent else None,
        }
        if presence_role
        else None
    )

    # Feature 374: hora extra no dia do evento — se a ação vale, o que o papel pode e os registros.
    # Chave ausente para quem não é Casting nem Comercial/Financeiro (e some no "Ver como" deles);
    # o Casting recebe os registros sem valor de cliente (o corte mora no núcleo).
    from app.calendar import hora_extra_ops

    hora_extra = hora_extra_ops.resumo_do_evento(event, flags)
    if hora_extra is not None:
        data["hora_extra"] = hora_extra

    from app.calendar.event_ops import talent_availability

    # `CalendarEvent.roles` não tem `order_by`, então o Postgres devolve os cargos em ordem
    # arbitrária — e ela muda depois de um UPDATE. Ordenar por id aqui mantém os cards de
    # casting/figurino no mesmo lugar entre uma mutação e outra.
    roles = sorted(event.roles, key=lambda r: r.id)
    availability = talent_availability(event, [r.talent_id for r in roles if r.talent_id])
    # Mesmo público que a tela antiga dava ao "Exportar elenco" (`CASTING`, `COMERCIAL`,
    # `SUPERADMIN`) — Comercial/Superadmin, a régua da `can_confirm`. Lida por `is_comercial`/
    # `is_superadmin` porque no cancelado a `can_confirm` vem zerada (312, só consulta) e a
    # Comercial perdia documento e nascimento do elenco junto (converge).
    show_pii = flags["show_casting"] or flags["is_comercial"] or flags["is_superadmin"]
    # Manutenção aberta na ficha de cada personagem (feature 225b). Uma consulta só para o elenco
    # inteiro: sem isto, "tem uma peça solta dentro do boneco" fica no relato de um evento e
    # ninguém lembra dele na hora de separar o figurino do próximo.
    from app.figurino.producao_ops import alertas_por_ficha

    alertas_figurino = alertas_por_ficha(
        [r.figurino_sheet_id for r in roles if r.figurino_sheet_id]
    )
    # Feature 239: a parcela de UM veículo é a mesma para o evento inteiro (cada marcado leva
    # um carro), e o cálculo relê o orçamento — uma vez só, fora do laço.
    transporte_valor = None
    if flags["show_casting"]:
        from app.calendar.casting_ops import valor_transporte_papel

        transporte_valor = valor_transporte_papel(event)
    data["elenco"] = [
        _serialize_role(
            r,
            flags["show_casting"],
            availability,
            show_pii,
            alertas_figurino,
            transporte_valor,
            is_superadmin=flags["is_superadmin"],
        )
        for r in roles
    ]
    # Feature 239 (decisão 17): resumo de maquiador para o badge do Casting — mesmo critério do
    # `has_makeup_role` legado (app/calendar/routes.py), agora exigindo também talento atribuído
    # para considerar a vaga "fechada".
    data["maquiagem"] = {
        "precisa": any(r.needs_makeup for r in roles),
        "fechado": any(
            r.character_name
            and "maquiad" in r.character_name.lower()
            and r.talent_id is not None
            for r in roles
        ),
    }
    data["materiais"] = _serialize_materials(event)
    # Presentes 3D (feature 200) — só evento SHOW tem a seção; a chave ausente é o sinal para o
    # React não renderizar nada (mesmo padrão dos blocos financeiros: o servidor decide).
    if event.event_type == EVENT_TYPE_SHOW:
        from app.impressoes3d.impressoes3d_ops import serialize_gift

        data["presentes_3d"] = [serialize_gift(g) for g in event.presentes_3d]

    # Venda da Loja de Interações Virtuais (feature 205) — a ficha que a família preencheu e o
    # acesso à sala. Mesma convenção dos blocos acima: chave ausente = o React não renderiza nada.
    # O talento escalado precisa dos dois para executar a chamada (FR-030, FR-036).
    if event.event_type == EVENT_TYPE_VIRTUAL:
        from app.marketing import virtuais_ops
        from app.models import VirtualOrder

        pedido = VirtualOrder.query.filter_by(event_id=event.id).first()
        if pedido is not None:
            data["pedido_virtual"] = {
                "order_nsu": pedido.order_nsu,
                "modality": pedido.modality,
                "child_name": pedido.child_name,
                "child_age": pedido.child_age,
                "behavior_notes": pedido.behavior_notes,
                "contact_phone_display": pedido.contact_phone_display or pedido.contact_phone,
                "contact_email": pedido.contact_email,
                "delivery_address": pedido.delivery_address,
                "meet_url": pedido.meet_url,
                "meet_pending": bool(pedido.meet_pending),
                "campaign_title": pedido.campaign.title if pedido.campaign else None,
                # Falhas de aviso e desistência da sala (feature 205, FR-039c/FR-056a). O painel do
                # evento é onde a equipe abre quando a família liga perguntando — precisa mostrar
                # que o e-mail não chegou, em vez de deixar a pessoa jurar que enviou.
                "id": pedido.id,
                "avisos_falhos": virtuais_ops.serialize_avisos_falhos(pedido),
                "meet_retry_esgotado": bool(
                    pedido.meet_pending and virtuais_ops.retry_esgotou(pedido.meet_attempts or 0)
                ),
                "meet_attempts": pedido.meet_attempts or 0,
            }
    data["ratings"] = _serialize_ratings(event.id)
    data["client_feedbacks"] = _serialize_client_feedbacks(event.id)
    data["observations"] = [
        {
            "id": o.id,
            "obs_type": o.obs_type,
            "content": o.content,
            "label": o.label,
            # URL pública do arquivo (feature 150) — só para imagem; `file_path` já é `/uploads/...`.
            "image_url": o.file_path if o.obs_type == "image" else None,
            "created_at": o.created_at.isoformat() if o.created_at else None,
        }
        for o in event.observations
    ]
    # Feature 392: o aviso que foi aos grupos do WhatsApp fica no evento para todos que o abrem.
    # Nunca tem dinheiro (validado em `aviso_grupo_ops`), por isso não há gate de papel aqui.
    from app.calendar.aviso_grupo_ops import avisos_do_evento

    data["avisos_grupo"] = avisos_do_evento(event.id)

    payments = (
        EventPayment.query.filter_by(event_id=event.id)
        .order_by(EventPayment.created_at.desc())
        .all()
    )
    reembolsos = (
        EventReimbursement.query.filter_by(event_id=event.id)
        .order_by(EventReimbursement.created_at.desc())
        .all()
    )

    # Bloco comercial (venda, contratos, cobrança) — COMERCIAL/FINANCEIRO/SUPERADMIN.
    if flags["show_comercial"]:
        form_response = event.form_responses[0] if event.form_responses else None
        # feature 239, revista na 301 (FR-009) — entra no payload para quem tem o módulo de
        # Orçamento, seja o orçamento de quem for. A checagem de dono que morava aqui era herança
        # da regressão da 177 e escondia do comercial o que o colega vendeu. FINANCEIRO passa no
        # gate deste endpoint, mas não tem o módulo: continua recebendo `null` e só `tem_orcamento`.
        orcamento_history_id: int | None = None
        if event.orcamento_history_id and (flags["is_superadmin"] or flags["is_comercial"]):
            orcamento_history_id = event.orcamento_history_id
        # Feature 273: o que o orçamento vendeu (chips da aba Comercial + botão "Aplicar").
        orcamento_resumo = None
        if orcamento_history_id:
            from app.calendar.orcamento_evento_ops import resumo_do_orcamento

            entry_orc = OrcamentoHistory.query.get(orcamento_history_id)
            if entry_orc is not None:
                orcamento_resumo = resumo_do_orcamento(entry_orc)
                # feature 301 (FR-007/FR-011) — o servidor diz se esta pessoa pode mexer no
                # vínculo; a tela não deduz. Antes ela inferia "é de outro" da AUSÊNCIA do
                # orçamento no payload, dedução que agora seria sempre falsa: os botões
                # apareceriam para todo mundo e o servidor recusaria depois do clique.
                orcamento_resumo["pode_gerir"] = bool(
                    flags["is_superadmin"] or entry_orc.user_id == user.id
                )
        from app.calendar import frente_ops
        from app.calendar.event_ops import sem_valor_de_venda, valor_a_definir, valor_simbolico
        from app.conversas import origem_ops

        # Feature 299: a aba Comercial mostra "A definir" (vazio ou zero) e marca o valor
        # simbólico. Os três ficam falsos na cortesia, que é venda zero de propósito.
        venda_de_verdade = not event.is_cortesia_permuta
        data["venda"] = {
            "source": event.source,
            "orcamento": orcamento_resumo,
            "sem_valor": venda_de_verdade and sem_valor_de_venda(event.sale_value),
            "a_definir": venda_de_verdade and valor_a_definir(event.sale_value),
            "valor_simbolico": venda_de_verdade and valor_simbolico(event.sale_value),
            "sale_value": _money(event.sale_value),
            "sale_value_gross": _money(event.sale_value_gross),
            "transport_value": _money(event.transport_value),
            "acrescimo_value": _money(event.acrescimo_value),
            "is_cortesia_permuta": bool(event.is_cortesia_permuta),
            "with_invoice": bool(event.with_invoice),
            "seller": event.seller.name if event.seller else None,
            "seller_id": event.seller_id,
            "sale_date": event.sale_date.isoformat() if event.sale_date else None,
            "commission_rate": event.commission_rate,
            # Feature 338: a comissão do vendedor EducaManto e se o card mostra o campo (evento
            # EducaManto com responsável configurado — fora dele a API recusa o valor).
            "educamanto_seller_commission": _money(event.educamanto_seller_commission),
            # Feature 348: a frente (gravada ou sugerida pelo título) e de onde a venda veio (conversa e
            # contato de origem congelado). Só neste bloco, que é de quem vê o comercial.
            "frente": frente_ops.frente_do_evento(event),
            "origem": origem_ops.origem_da_venda(event, user),
            "mostra_comissao_do_vendedor": _edu_com_responsavel(event, settings),
            # Hotfix 215b — o que a tela trava, com a mesma regra que a escrita recusa
            # (`event_ops.taxa_e_vendedor_negados`): taxa só o Superadmin; vendedor já gravado
            # só Financeiro e Superadmin trocam (a Comercial preenche o vazio).
            # Feature 306: no cancelado, só com a correção de venda do cancelado.
            "pode_mudar_taxa": flags["is_superadmin"] and (not cancelado or flags["can_edit_venda_cancelado"]),
            "pode_trocar_vendedor": flags["show_financeiro"]
            and (not cancelado or flags["can_edit_venda_cancelado"]),
            "payment_method": event.payment_method,
            "payment_installments": event.payment_installments,
            "payment_due_date": event.payment_due_date.isoformat() if event.payment_due_date else None,
            "orcamento_history_id": orcamento_history_id,
            # feature 273, revista na 301 — há vínculo, visível ou não para quem lê. Desde a
            # 301 o único caso de "há, mas você não vê" é quem não tem o módulo de Orçamento
            # (FINANCEIRO): é esta chave que faz o painel dizer "vinculado a um orçamento que o
            # seu perfil não abre", em vez de fingir que não há nada e oferecer a busca.
            "tem_orcamento": bool(event.orcamento_history_id),
            # Feature 305 (B9) — o orçamento tem BV e a venda foi digitada sem ele: a aba alerta e
            # propõe o valor em reais. Calculado pelo id real do evento (o Financeiro não recebe o
            # id do orçamento, mas recebe o alerta).
            "bv_do_orcamento_pendente": _bv_pendente(event),
            # feature 184 — necessários para pré-preencher/salvar o formulário de edição de evento.
            "clients": [
                {
                    "client_id": ec.client_id,
                    "name": ec.client.name if ec.client else None,
                    "relation": ec.relationship_type,
                }
                for ec in event.event_clients
            ],
            "form_response": (
                {"id": form_response.id, "name": form_response.contact_name, "form_type": form_response.form_type}
                if form_response
                else None
            ),
            # Feature 323: os dados da nota, para o formulário e a leitura da aba Comercial.
            "nota": pedido_de_nota_ops.serializar_dados(event),
        }
        data["contratos"] = [
            {
                "id": c.id,
                "file_path": c.file_path,
                "is_signed": c.is_signed,
                "created_at": c.created_at.isoformat() if c.created_at else None,
            }
            for c in EventContract.query.filter_by(event_id=event.id)
            .order_by(EventContract.created_at.desc())
            .all()
        ]
        data["notas_fiscais"] = [
            {
                "id": inv.id,
                "amount": _money(inv.amount),
                "issue_date": inv.issue_date.isoformat() if inv.issue_date else None,
                "status": inv.status,
                "file": inv.file,
                # Feature 323: quem pediu a emissão (legado: o vendedor da venda).
                "pedida_por": pedido_de_nota_ops.nome_de_quem_pediu(inv),
                "pedida_em": inv.pedida_em.isoformat() if inv.pedida_em else None,
            }
            for inv in EventInvoice.query.filter_by(event_id=event.id)
            .order_by(EventInvoice.created_at.desc())
            .all()
        ]
        from app.financeiro import cobranca_ops

        # Uma leitura da venda para a cobrança e para os comprovantes dos outros eventos do grupo.
        venda_do_evento = cobranca_ops.resumo_da_venda_do_evento(event)
        data["cobranca"] = _compute_cobranca(event, venda_do_evento)
        data["acrescimos"] = _serialize_acrescimos(
            event, mostrar_pix=not cancelado or flags["can_edit_venda_cancelado"]
        )
        # Feature 306: o resumo do cancelado (FR-005), só com `show_comercial`.
        if cancelado:
            data["event"]["cancelamento"] = _cancelamento_do_detalhe(event, flags)
        # Parcelas: entravam no cálculo do KPI mas nunca saíam no payload, então a tela não tinha
        # como mostrar (nem editar) o cronograma — só o formulário Jinja sabia dele (feature 253).
        data["parcelas"] = _serialize_installments(event)
        data["feedback_link_pendente"] = not data["client_feedbacks"]
        data["reembolsos_pendentes_total"] = _money(
            sum((r.amount or 0 for r in reembolsos if not r.is_collected), Decimal("0"))
        )
        data["mensagens"] = _serialize_mensagens(event, data["cobranca"], reembolsos)
        # Feature 317: situação do contrato da ClickSign, julgada pela venda. Isolado num
        # savepoint: uma falha aqui deixa `contrato: null` (a tela mostra o aviso) e não derruba o
        # detalhe inteiro. Cobrar e conferir seguem o `can_confirm` (COMERCIAL/SA, zerado no
        # cancelado), como os outros itens comerciais do menu.
        data["contrato"] = _bloco_do_contrato(event, flags)
        if data["contrato"] and data["contrato"]["documento"]:
            documento = data["contrato"]["documento"]
            data["mensagens"]["contrato_canal"] = documento["canal"]
            data["mensagens"]["contrato_prazo"] = (
                datetime.fromisoformat(documento["prazo"]).strftime("%d/%m") if documento["prazo"] else ""
            )
        # Comprovantes de pagamento e reembolsos são do bloco COMERCIAL, não do financeiro: no
        # Jinja os dois painéis ficavam dentro de `{% if show_comercial %}` (event_detail.html,
        # linhas 1982-2196). Quem vende precisa saber se a cliente já pagou — e é quem sobe o
        # comprovante (`POST /events/<id>/payments` sempre foi `_CAN_EDIT_EVENT`, que inclui
        # Comercial). As ações destrutivas continuam restritas: editar valor e excluir são
        # superadmin, checado no endpoint e escondido pelo React via `flags.is_superadmin`.
        pix_por_pagamento = _pix_dos_pagamentos([p.id for p in payments])
        # Feature 382: o link de cartão que originou o lançamento (parcelas e recibo) e o bloco dos
        # links da venda. Quem vê os pagamentos vê os links; gerar e cancelar seguem o gate de
        # inserir comprovante.
        from app.financeiro import link_cartao_ops

        link_por_pagamento = link_cartao_ops.dos_pagamentos([p.id for p in payments])
        data["links_cartao"] = link_cartao_ops.serializar_do_evento(
            event, venda_do_evento, pode_lancar=bool(flags.get("can_edit_pagamentos"))
        )
        data["pagamentos"] = {
            "items": [
                {
                    "id": p.id,
                    "amount": _money(p.amount),
                    # Feature 318: NULL no pagamento de PIX ainda sem arquivo (a prova é o aviso).
                    "file_path": p.file_path,
                    "created_at": p.created_at.isoformat() if p.created_at else None,
                    "origem": p.origem,
                    "conta_id": p.conta_id,
                    "conta": p.conta.apelido if p.conta is not None else None,
                    "pix": pix_por_pagamento.get(p.id),
                    "link_cartao": link_por_pagamento.get(p.id),
                    # Feature 397: ISS retido pelo tomador neste pagamento; `null` sem retenção.
                    "iss_retido": _money(p.iss_retido),
                }
                for p in payments
            ],
            # Feature 318: as contas para o campo opcional "Conta que recebeu" do comprovante.
            "contas": [
                {"id": c.id, "apelido": c.apelido}
                for c in ContaRecebimento.query.filter_by(ativa=True).order_by(ContaRecebimento.id)
            ],
            "received_total": _money(sum((p.amount or 0 for p in payments), Decimal("0"))),
            # Feature 397: o ISS retido dos comprovantes DESTE evento (o da venda está em `cobranca`).
            "iss_retido_total": _money(sum((p.iss_retido or 0 for p in payments), Decimal("0"))),
            # Feature 299: os comprovantes dos OUTROS eventos do grupo, um resumo por evento — o
            # "Recebido" da venda soma todos eles, e a tela diz de onde veio cada parte.
            "outros_do_grupo": cobranca_ops.outros_do_grupo(venda_do_evento, event.id),
        }
        data["reembolsos"] = {
            "items": [
                {
                    "id": r.id,
                    "description": r.description,
                    "amount": _money(r.amount),
                    "invoice_file_path": r.invoice_file_path,
                    "is_collected": r.is_collected,
                    "collected_amount": _money(r.collected_amount),
                    "receipt_file_path": r.receipt_file_path,
                    "created_at": r.created_at.isoformat() if r.created_at else None,
                }
                for r in reembolsos
            ],
            "pendentes_total": _money(
                sum((r.amount or 0 for r in reembolsos if not r.is_collected), Decimal("0"))
            ),
        }

    # KPIs e gastos do evento (lucro, cachês, despesas) — FINANCEIRO/SUPERADMIN.
    if flags["show_financeiro"]:
        # Feature 306: sem `kpi` no cancelado — ele contaria a devolução como custo e o BV
        # cheio; a aba Comercial abre pelo `venda` e mostra o resultado do cancelamento.
        if not cancelado:
            data["kpi"] = _compute_kpi(event)
        from app.calendar.cancel_ops import dias_dos_gastos

        data["gastos"] = _serialize_gastos(dias_dos_gastos(event))

    return data
