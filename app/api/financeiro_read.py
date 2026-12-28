"""Endpoints de LEITURA de Financeiro/Vendas (feature 156, abre a US4; 157, dashboard DRE;
158, comissões; 159, planilha de pagamentos — fecha a leitura da US4; 196, pivot do pipeline de
vendas para Dashboard Comercial).

Reusa os cálculos já existentes em `app/financeiro/routes.py` (`_group_cost`/`_event_cost`/
`_event_commission`/`_resolve_period`/`_compute_drg`/etc.) e o núcleo comercial de
`app/financeiro/vendas_ops.py` — não duplica lógica de negócio, só serializa. Gates
(`require_vendas`/`require_financeiro`) reimplementados aqui como funções simples porque os
decorators originais são específicos de view Flask.
"""

from collections import defaultdict
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from typing import Any
from zoneinfo import ZoneInfo

from flask import jsonify, request, session
from flask_login import current_user

from app.api import api_bp
from app.api_utils import api_login_required
from app.constants import RoleName
from app.models import (
    CalendarEvent,
    EventInstallment,
    EventInvoice,
    Role,
    SiteSetting,
    User,
)

TZ_SP = ZoneInfo("America/Sao_Paulo")

PERIOD_LABELS = {
    "este_mes": "Este mês",
    "30d": "Últimos 30 dias",
    "mes_anterior": "Mês anterior",
    "custom": "Período personalizado",
}


def _has_role(*names: str) -> bool:
    upper = [n.upper() for n in names]
    return any(r.name.upper() in upper for r in current_user.roles)


def _is_educamanto_responsavel(settings: SiteSetting | None) -> bool:
    return bool(settings and settings.educamanto_seller_id == current_user.id)


def _can_view_vendas(settings: SiteSetting | None) -> bool:
    return _has_role(RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN) or (
        _is_educamanto_responsavel(settings)
    )


class _VendasScope:
    """Escopo de leitura do Dashboard Comercial, decidido no servidor (feature 196).

    Attributes:
        can_filter_seller: Gestor (Financeiro/Superadmin) — vê a empresa toda e pode filtrar.
        seller_id: Vendedor ao qual a lista está restrita (``None`` = sem restrição).
        educamanto_only: Responsável EducaManto sem papel comercial — só eventos "(EDU…".
        commission_target_id: De quem é a comissão projetada (``None`` = comissão da empresa).
    """

    def __init__(
        self,
        *,
        can_filter_seller: bool,
        seller_id: int | None,
        educamanto_only: bool,
        commission_target_id: int | None,
    ) -> None:
        self.can_filter_seller = can_filter_seller
        self.seller_id = seller_id
        self.educamanto_only = educamanto_only
        self.commission_target_id = commission_target_id


def _resolve_vendas_scope() -> _VendasScope:
    """Decide no servidor o que o usuário logado enxerga no Dashboard Comercial.

    Nunca confia no cliente: um `COMERCIAL` sem papel de gestão recebe as próprias vendas
    independentemente do ``seller_id`` que vier na query string (mesma política já usada em
    ``api_financeiro_comissoes``).
    """
    can_filter_seller = _has_role(RoleName.FINANCEIRO, RoleName.SUPERADMIN)
    is_comercial = _has_role(RoleName.COMERCIAL)
    educamanto_only = not (is_comercial or can_filter_seller)
    requested_seller_id = request.args.get("seller_id", type=int)

    if can_filter_seller:
        seller_id = requested_seller_id
    elif educamanto_only:
        seller_id = None  # o recorte já é o dos eventos EducaManto
    else:
        seller_id = current_user.id

    return _VendasScope(
        can_filter_seller=can_filter_seller,
        seller_id=seller_id,
        educamanto_only=educamanto_only,
        commission_target_id=requested_seller_id if can_filter_seller else current_user.id,
    )


def _comercial_sellers() -> list[dict[str, Any]]:
    """Vendedores selecionáveis no filtro de gestor — mesma lista de `api_financeiro_comissoes`."""
    sellers = (
        User.query.join(User.roles)
        .filter(Role.name == RoleName.COMERCIAL)
        .order_by(User.name)
        .all()
    )
    return [{"id": u.id, "name": u.name} for u in sellers]


@api_bp.route("/vendas/pipeline")
@api_login_required
def api_vendas_pipeline() -> Any:
    """Dashboard Comercial: KPIs de venda do período + funil fechado (feature 196).

    Substitui o pipeline plano da feature 156. Custo e lucro saíram do payload de propósito —
    são informação do Painel Financeiro, e o papel `COMERCIAL` não acessa aquele painel.
    """
    from app.financeiro import vendas_ops
    from app.financeiro.routes import _resolve_period

    settings = SiteSetting.query.get(1)
    if not _can_view_vendas(settings):
        return jsonify({"error": {"message": "Sem permissão"}}), 403

    scope = _resolve_vendas_scope()
    today = datetime.now(TZ_SP).date()
    period, start_date, end_date, _is_full_month = _resolve_period(today)

    sales = vendas_ops.list_closed_sales(
        start_date,
        end_date,
        seller_id=scope.seller_id,
        educamanto_only=scope.educamanto_only,
    )

    # Venda da Loja Virtual não tem vendedor: ela se fecha sozinha. Deixá-la no funil do time
    # comercial inflaria metas que ninguém bateu e afundaria a taxa de conversão de quem vende de
    # verdade (FR-054). Some da tela do vendedor; para o gestor, aparece **separada**, com o total
    # do canal — esconder receita de quem consolida seria o erro oposto (FR-055).
    presenciais, virtuais = vendas_ops.split_por_canal(sales)
    # FR-055: gestor pode pedir o funil consolidado com o canal dentro; o vendedor comum não —
    # para ele a loja simplesmente não existe nesta tela.
    incluir_virtual = (
        scope.can_filter_seller
        and request.args.get("incluir_loja_virtual") in ("1", "true", "sim")
    )
    funil = sales if incluir_virtual else presenciais
    # Feature 306 (D33): o retido dos cancelados do período, no mesmo escopo, conta como venda do
    # vendedor congelado — pelo mês do cancelamento.
    from app.calendar.cancel_ops import cancelados_do_periodo

    cancelados = cancelados_do_periodo(
        start_date, end_date, seller_id=scope.seller_id, educamanto_only=scope.educamanto_only
    )
    from app.api.agenda_read import _role_flags
    from app.calendar.cancel_ops import painel_de_cancelamentos

    # Feature 312 (Q1 do dono): imposto e efeito no resultado só para Superadmin e Financeiro.
    papel = _role_flags(current_user, session.get("impersonate_role"))

    payload: dict[str, Any] = {
        "period": period,
        "period_label": PERIOD_LABELS.get(period, "Este mês"),
        "start": start_date.isoformat(),
        "end": end_date.isoformat(),
        "can_filter_seller": scope.can_filter_seller,
        "seller_id": scope.seller_id,
        "scope_label": "Empresa toda" if scope.commission_target_id is None else "Minhas vendas",
        "kpis": vendas_ops.build_kpis(funil, settings, scope.commission_target_id, cancelados=cancelados),
        "eventos": vendas_ops.serialize_sales(funil, settings),
        # Feature 312: o card "Cancelamentos do período" (sempre; quantidade 0 sem cancelado), com a
        # comissão pela mesma régua do KPI acima.
        "cancelamentos": painel_de_cancelamentos(
            cancelados,
            commission_target_id=scope.commission_target_id,
            com_imposto=papel["show_financeiro"],
        ),
    }
    if scope.can_filter_seller:
        payload["sellers"] = _comercial_sellers()
        payload["loja_virtual"] = vendas_ops.resumo_loja_virtual(virtuais)
        payload["incluir_loja_virtual"] = incluir_virtual

    return jsonify(payload)


def _floatify(d: dict) -> dict:
    """Converte todo valor `Decimal` de um dict raso para `float` (JSON-safe)."""
    return {k: (float(v) if isinstance(v, Decimal) else v) for k, v in d.items()}


@api_bp.route("/financeiro/dashboard")
@api_login_required
def api_financeiro_dashboard() -> Any:
    """Dashboard financeiro (DRE): consolidado do período (feature 157).

    Reaproveita, sem duplicar, os mesmos cálculos de `dashboard()` (`app/financeiro/routes.py`) —
    só monta a query do período e serializa. Desde a feature 306, os gastos do período e a tendência
    saem de `dre_ops` (a mesma fonte do Jinja), e o dinheiro dos cancelados do período entra pelo
    mês do cancelamento (`cancel_ops.cancelados_do_periodo`).
    """
    from app import db
    from app.calendar import group_ops
    from app.financeiro import vendas_ops
    from app.financeiro.routes import (
        FATOR_R_RATE_HIGH,
        FATOR_R_RATE_LOW,
        _compute_drg,
        _event_commission,
        _event_cost,
        _get_commission_rate,
        _get_fator_r_threshold,
        _get_tax_rate,
        _group_cost,
        _is_permuta,
        _month_refs_between,
        _pct,
        _resolve_period,
        _salary_cost,
    )
    from app.gastos.gastos_ops import ensure_recurring_entries
    from app.models import EventPayment, RecurringExpenseEntry

    if not _has_role(RoleName.FINANCEIRO, RoleName.SUPERADMIN):
        return jsonify({"error": {"message": "Sem permissão"}}), 403

    settings = SiteSetting.query.get(1)
    today = datetime.now(TZ_SP).date()
    now_naive = datetime.now(TZ_SP).replace(tzinfo=None)

    period, start_date, end_date, is_full_month = _resolve_period(today)
    start_dt = datetime.combine(start_date, datetime.min.time())
    end_dt = datetime.combine(end_date, datetime.max.time())

    events = (
        CalendarEvent.query
        .filter(
            CalendarEvent.start_at >= start_dt,
            CalendarEvent.start_at <= end_dt,
            CalendarEvent.event_type != "ENSAIO",
            # Evento cancelado não gera receita de evento (feature 224); o que a Manto reteve dele
            # entra pela linha do retido, no mês do cancelamento (feature 306).
            CalendarEvent.cancelled_at.is_(None),
        )
        .order_by(CalendarEvent.start_at.desc())
        .all()
    )

    realizados = [e for e in events if e.start_at and e.start_at < now_naive]
    projetados = [e for e in events if e.start_at and e.start_at >= now_naive]

    salary_cost = _salary_cost(start_date, end_date, is_full_month)
    # Feature 306: a fonte única com o Jinja — sem a devolução do cancelado (já está no retido).
    from app.calendar import cancel_ops
    from app.financeiro import credito_ops, dre_ops

    gastos_extras = dre_ops.gastos_extras_do_periodo(start_date, end_date)
    # Pelo módulo: a mutação do cenário 23 troca `totais_cancelamentos`.
    cancelados = cancel_ops.cancelados_do_periodo(start_date, end_date)
    cancelamentos = cancel_ops.totais_cancelamentos(cancelados)
    creditos_encerrados = credito_ops.encerrados_do_periodo(start_date, end_date)

    ensure_recurring_entries(today.year, today.month)
    gastos_recorrentes = sum(
        (Decimal(e.amount) for e in RecurringExpenseEntry.query.filter(
            RecurringExpenseEntry.month_ref.in_(_month_refs_between(start_date, end_date)),
            RecurringExpenseEntry.status != "pulado",
            RecurringExpenseEntry.amount.isnot(None),
        ).all()),
        Decimal("0"),
    )

    # O cancelado já aconteceu: o retido entra no Realizado e no Total, nunca no Projetado.
    drg_realizado = _compute_drg(
        realizados, settings, salary_cost, gastos_extras, gastos_recorrentes, cancelamentos=cancelamentos,
        creditos=creditos_encerrados,
    )
    drg_projetado = _compute_drg(projetados, settings, Decimal("0"), Decimal("0"))
    drg_total = _compute_drg(
        events, settings, salary_cost, gastos_extras, gastos_recorrentes, cancelamentos=cancelamentos,
        creditos=creditos_encerrados,
    )

    from app.financeiro.vendas_ops import is_loja_virtual, resumo_loja_virtual

    todas_com_venda = [
        e for e in events
        if not _is_permuta(e) and not e.is_satellite and e.sale_value and e.sale_value > 0
    ]
    # A receita da Loja Virtual **continua** dentro da cascata da DRE — Fator R, break-even e
    # resultado líquido seguem exatos, porque é dinheiro que entrou de verdade (FR-053).
    # O que sai são os indicadores **de evento**: ticket médio e "a receber" (FR-054). Dezenas de
    # microvendas de 10 minutos ao lado de shows completos não distorcem só a média — mudam a
    # leitura que a equipe faz do próprio desempenho.
    # FR-055: o gestor pode pedir o consolidado com o canal dentro. É opt-in explícito — o padrão
    # segrega, porque quem abre a tela sem escolher nada quer os números de evento limpos.
    incluir_virtual = request.args.get("incluir_loja_virtual") in ("1", "true", "sim")
    eventos_com_venda = (
        todas_com_venda
        if incluir_virtual
        else [e for e in todas_com_venda if not is_loja_virtual(e)]
    )
    loja_virtual = resumo_loja_virtual(todas_com_venda)

    receita_presencial = sum(
        (Decimal(e.sale_value or 0) for e in eventos_com_venda), Decimal("0")
    )
    ticket_medio = (
        (receita_presencial / Decimal(len(eventos_com_venda))).quantize(
            Decimal("1"), rounding=ROUND_HALF_UP
        )
        if eventos_com_venda else Decimal("0")
    )
    ratio_custo_talento = _pct(drg_total["cpv"], drg_total["receita_liquida"])

    fixed_cost = drg_total["pessoal"] + drg_total["comissoes"]
    breakeven_pct = _pct(drg_total["lucro_bruto"], fixed_cost)
    breakeven_atingido = bool(fixed_cost > 0 and drg_total["lucro_bruto"] >= fixed_cost)

    fator_r_threshold = _get_fator_r_threshold(settings)
    fator_r_pct = _pct(drg_total["pessoal"], drg_total["receita_bruta"])
    fator_r_protegido = bool(drg_total["receita_bruta"] > 0 and fator_r_pct >= fator_r_threshold)

    _recebido_por_evento = dict(
        db.session.query(
            EventPayment.event_id,
            db.func.coalesce(db.func.sum(EventPayment.amount), 0),
        )
        .filter(EventPayment.event_id.in_([e.id for e in eventos_com_venda] or [0]))
        .group_by(EventPayment.event_id)
        .all()
    )
    # Feature 397: o ISS que a cliente reteve não é pendência dela — conta como coberto no "a
    # receber" e na situação de cada evento. Sem retenção no período o dict é o mesmo de antes.
    from app.financeiro import iss_retido_ops

    _recebido_por_evento = iss_retido_ops.cobertos(
        _recebido_por_evento, [e.id for e in eventos_com_venda]
    )
    a_receber_clientes = sum(
        max(float(e.sale_value) - float(_recebido_por_evento.get(e.id, 0)), 0)
        for e in eventos_com_venda
    )

    # A vaga "Técnico de Som (Presença)" fica fora do "a pagar/pago a talentos", como na planilha
    # de pagamentos (feature 239, decisão 10) — quem recebe o PIX do som é a outra vaga.
    from app.calendar.casting_ops import e_vaga_de_presenca

    roles_no_periodo = [
        r for e in events for r in e.roles if r.talent_id and not e_vaga_de_presenca(r)
    ]
    pagamentos_pendentes = sum(
        float(r.cache_value or 0) for r in roles_no_periodo if r.payment_status == "nao_pago"
    )
    pagamentos_realizados = sum(
        float(r.cache_value or 0) for r in roles_no_periodo
        if r.payment_status in ("pago", "no_banco")
    )

    # A receita por tipo é onde a Loja Virtual **deve** aparecer: é a visão por canal, e omiti-la
    # aqui esconderia receita real do gestor. Entra como uma barra própria, identificada
    # (FR-053/FR-055) — o oposto de diluí-la dentro de SHOW.
    receita_por_tipo_dd = defaultdict(int)
    for e in eventos_com_venda:
        receita_por_tipo_dd[e.event_type or "Outros"] += (e.sale_value or 0)
    if loja_virtual["vendas"]:
        receita_por_tipo_dd["Loja Virtual"] += Decimal(str(loja_virtual["receita"]))
    # Feature 306: o retido do período como barra própria, antes da ordenação e do máximo.
    if cancelamentos["quantidade"] and cancelamentos["retido"]:
        receita_por_tipo_dd[dre_ops.ROTULO_RETIDO] += cancelamentos["retido"]
    if creditos_encerrados["receita"]:
        receita_por_tipo_dd[dre_ops.ROTULO_CREDITO] += creditos_encerrados["receita"]
    receita_por_tipo = {
        k: float(v) for k, v in sorted(receita_por_tipo_dd.items(), key=lambda x: -x[1])
    }
    receita_tipo_max = max(receita_por_tipo.values()) if receita_por_tipo else 0.0

    seller_revenue = defaultdict(int)
    seller_margin = defaultdict(int)
    for e in eventos_com_venda:
        if e.seller_id:
            seller_revenue[e.seller_id] += (e.sale_value or 0)
            seller_margin[e.seller_id] += (e.sale_value or 0) - _group_cost(e)
    # Feature 306 (D33): o retido conta como venda do vendedor congelado — antes do corte do top 5.
    seller_retido = {sid: r for sid, r in cancel_ops.retido_por_vendedor(cancelados).items() if r}
    for sid, retido in seller_retido.items():
        seller_revenue[sid] += retido
        seller_margin[sid] += retido
    top_sellers = []
    for sid, rev in sorted(seller_revenue.items(), key=lambda x: -x[1])[:5]:
        u = User.query.get(sid)
        if u:
            top_sellers.append({
                "user_id": u.id,
                "user_name": u.name,
                "receita": float(rev),
                "lucro": float(seller_margin[sid]),
                **({"retido": float(seller_retido[sid])} if sid in seller_retido else {}),
            })

    # Feature 306: a fonte única com o Jinja (o cancelado sai; o retido entra no mês dele).
    monthly_trend = [
        {k: (v if k in ("label", "n_eventos") else float(v)) for k, v in item.items()}
        for item in dre_ops.tendencia_mensal(today)
    ]

    auditoria = [
        {
            "event_id": e.id,
            "title": e.title,
            "start_at": e.start_at.isoformat() if e.start_at else None,
        }
        for e in events
        if not _is_permuta(e) and not e.is_satellite and not (e.sale_value and e.sale_value > 0)
    ]

    eventos_data = []
    for e in events:
        if e.is_satellite:
            continue
        custo = float(_group_cost(e) if e.is_group_leader else _event_cost(e) or 0)
        comissao = float(_event_commission(e, settings))
        recebido = float(_recebido_por_evento.get(e.id, 0))
        venda = float(e.sale_value or 0)
        # Mesma regra do Dashboard Comercial (feature 196) — fonte única em `vendas_ops`.
        status = vendas_ops.event_payment_status(venda, recebido, _is_permuta(e))
        # Feature 312: só os dias vivos, e só com dois ou mais (a régua do rótulo da lista de vendas).
        vivos = len(group_ops.dias_vivos(e)) if e.is_group_leader else 0
        eventos_data.append({
            "event_id": e.id,
            "title": e.title,
            "group_label": f"{e.group_display_name} ({vivos} eventos)" if vivos >= 2 else None,
            "start_at": e.start_at.isoformat() if e.start_at else None,
            "event_type": e.event_type or None,
            "receita": venda,
            "custo": custo,
            "lucro": (0 if _is_permuta(e) else venda) - custo,
            "comissao": comissao,
            "rate": float(_get_commission_rate(e, settings)),
            "is_projetado": bool(e.start_at and e.start_at >= now_naive),
            "status": status,
        })

    _inst_rows = (
        db.session.query(EventInstallment, CalendarEvent)
        .join(CalendarEvent, EventInstallment.event_id == CalendarEvent.id)
        .filter(
            EventInstallment.due_date >= start_date,
            EventInstallment.due_date <= end_date,
            EventInstallment.received.is_(False),
            # Feature 306: a parcela de um cancelado não vai ser recebida.
            CalendarEvent.cancelled_at.is_(None),
        )
        .order_by(EventInstallment.due_date.asc())
        .all()
    )
    recebimentos_previstos = [
        {
            "date": inst.due_date.isoformat() if inst.due_date else None,
            "event_id": ev.id,
            "event_title": ev.title,
            "amount": float(inst.amount or 0),
        }
        for inst, ev in _inst_rows
    ]
    recebimentos_previstos_total = sum(r["amount"] for r in recebimentos_previstos)

    tax_rate_nf = _get_tax_rate(settings)

    _nf_pend = (
        EventInvoice.query
        .filter(EventInvoice.status == "a_emitir")
        .join(CalendarEvent, EventInvoice.event_id == CalendarEvent.id)
        .order_by(EventInvoice.issue_date.is_(None), EventInvoice.issue_date.asc())
        .all()
    )
    # Feature 306: a nota de um cancelado continua a emitir (sobre o retido) — com o selo.
    _resumos_nf = cancel_ops.resumos_cancelados(
        sorted({inv.event_id for inv in _nf_pend if inv.event and inv.event.is_cancelled})
    )
    nf_a_emitir = [
        {
            "id": inv.id,
            "date": inv.issue_date.isoformat() if inv.issue_date else None,
            "event_id": inv.event_id,
            "event_title": inv.event.title if inv.event else "—",
            "amount": float(inv.amount or 0),
            **(
                {"cancelado": True, "retido": float(_resumos_nf[inv.event_id].retido)}
                if inv.event_id in _resumos_nf
                else {}
            ),
        }
        for inv in _nf_pend
    ]
    nf_a_emitir_total = sum(n["amount"] for n in nf_a_emitir)

    _nf_emit = (
        EventInvoice.query
        .filter(
            EventInvoice.issue_date >= start_date,
            EventInvoice.issue_date <= end_date,
        )
        .join(CalendarEvent, EventInvoice.event_id == CalendarEvent.id)
        .order_by(EventInvoice.issue_date.asc())
        .all()
    )
    custo_nota_itens = []
    for inv in _nf_emit:
        _val = Decimal(inv.amount or 0)
        _custo = (_val * tax_rate_nf / Decimal("100")).quantize(
            Decimal("0.01"), rounding=ROUND_HALF_UP
        )
        custo_nota_itens.append({
            "event_id": inv.event_id,
            "event_title": inv.event.title if inv.event else "—",
            "amount": float(_val),
            "date": inv.issue_date.isoformat() if inv.issue_date else None,
            "status": inv.status,
            "custo": float(_custo),
        })
    custo_nota_total = sum(i["custo"] for i in custo_nota_itens)

    return jsonify({
        "period": period,
        "period_label": PERIOD_LABELS.get(period, "Este mês"),
        "start": start_date.isoformat(),
        "end": end_date.isoformat(),
        "is_full_month": is_full_month,
        "dre": {
            "realizado": _floatify(drg_realizado),
            "projetado": _floatify(drg_projetado),
            "total": _floatify(drg_total),
        },
        "kpis": {
            "ticket_medio": float(ticket_medio),
            "ratio_custo_talento": float(ratio_custo_talento),
            "margem_bruta": float(drg_total["margem_bruta"]),
            "margem_ebitda": float(drg_total["margem_ebitda"]),
            "breakeven_pct": float(breakeven_pct),
            "breakeven_atingido": breakeven_atingido,
            "fixed_cost": float(fixed_cost),
            "fator_r_pct": float(fator_r_pct),
            "fator_r_threshold": float(fator_r_threshold),
            "fator_r_protegido": fator_r_protegido,
            # Rótulos fiscais (feature 189): alíquota de imposto provisionado sobre eventos com
            # nota e as duas faixas do Fator R — mesma fonte da tela Jinja legada.
            "tax_rate": float(tax_rate_nf),
            "fator_r_rate_low": FATOR_R_RATE_LOW,
            "fator_r_rate_high": FATOR_R_RATE_HIGH,
        },
        "paineis": {
            "a_receber_clientes": a_receber_clientes,
            "pagamentos_pendentes": pagamentos_pendentes,
            "pagamentos_realizados": pagamentos_realizados,
            "receita_por_tipo": receita_por_tipo,
            "receita_tipo_max": receita_tipo_max,
            # Consolidado do canal (feature 205, FR-053): a receita já está somada na cascata da
            # DRE; este bloco existe para o gestor conferir quanto dela veio da loja.
            "loja_virtual": loja_virtual,
            "incluir_loja_virtual": incluir_virtual,
            "top_sellers": top_sellers,
            "monthly_trend": monthly_trend,
            "auditoria": auditoria,
            # Feature 306: sempre, com quantidade 0 no período sem cancelado (contracts §19).
            # Feature 312: o card "Cancelamentos do período", pela função única do card (os mesmos
            # totais da cascata; os itens ganham devolvido, comissão, pago, data e vendedor).
            "cancelamentos": cancel_ops.painel_de_cancelamentos(cancelados, totais=cancelamentos),
        },
        "eventos": eventos_data,
        "pendencias": {
            "recebimentos_previstos": recebimentos_previstos,
            "recebimentos_previstos_total": recebimentos_previstos_total,
            "nf_a_emitir": nf_a_emitir,
            "nf_a_emitir_total": nf_a_emitir_total,
            "custo_nota_itens": custo_nota_itens,
            "custo_nota_total": custo_nota_total,
        },
    })


@api_bp.route("/financeiro/comissoes")
@api_login_required
def api_financeiro_comissoes() -> Any:
    """Comissões do mês: leitura (feature 158, reestruturada na feature 187).

    RBAC aplicado no servidor: vendedor comum (sem Financeiro/Superadmin) só recebe os
    próprios dados, independente do que for passado em `seller_id` — nunca confia no cliente
    para restringir o escopo. Reaproveita `comissoes_ops` (fonte única com a view Jinja
    legada não tocando este módulo) e `_resync_pending_commissions` (mesma reconciliação de
    `app/financeiro/routes.py`, sem duplicar).
    """
    from app.financeiro import comissoes_ops
    from app.financeiro.routes import _resync_pending_commissions

    settings = SiteSetting.query.get(1)
    if not _can_view_vendas(settings):
        return jsonify({"error": {"message": "Sem permissão"}}), 403

    _resync_pending_commissions()
    can_manage = _has_role(RoleName.FINANCEIRO, RoleName.SUPERADMIN)

    month_param = request.args.get("month")
    requested_seller_id = request.args.get("seller_id", type=int)
    seller_filter = requested_seller_id if can_manage else current_user.id

    month, _start, _end = comissoes_ops.resolve_month(month_param)
    kpis = comissoes_ops.get_month_kpis(month, seller_filter)
    by_seller = comissoes_ops.get_month_summary_by_seller(month, seller_filter)
    entries = comissoes_ops.get_month_entries(month, seller_filter)

    payload: dict[str, Any] = {
        "month": month,
        "can_manage": can_manage,
        "title": "Comissões" if can_manage else "Minhas Comissões",
        "kpis": kpis.to_dict(),
        "by_seller": [row.to_dict() for row in by_seller],
        "entries": [e.to_dict() for e in entries],
    }
    if can_manage:
        sellers = (
            User.query.join(User.roles)
            .filter(Role.name == RoleName.COMERCIAL)
            .order_by(User.name)
            .all()
        )
        payload["sellers"] = [{"id": u.id, "name": u.name} for u in sellers]

    return jsonify(payload)


def _serialize_pagamento_item(item: dict) -> dict:
    """Serializa um item da planilha de pagamentos para o payload da API (feature 159).

    Reaproveita os campos já montados por ``_build_payment_items``/``_build_bv_items``/
    ``_build_commission_items``/``_build_recurring_items`` — só converte tipos (data→ISO,
    ``Decimal``→``float``) e re-lê os adiantamentos de ``SalaryAdvance`` como números, em vez
    da string já formatada em BRL que aquelas funções montam para o template Jinja.
    """
    from app.models import SalaryAdvance

    out: dict[str, Any] = {
        "type": item["type"],
        "id": item["id"],
        "date": item["date"].isoformat() if item.get("date") else None,
        "event_title": item.get("event_title"),
        "event_id": item.get("event_id"),
        "copy_label": item.get("copy_label"),
        "sublabel": item.get("sublabel"),
        "person_name": item.get("person_name"),
        "amount": float(item["amount"] or 0),
        "pix_key": item.get("pix_key") or "",
        "pix_key_type": item.get("pix_key_type") or "",
        "status": item["status"],
        "is_future": bool(item.get("is_future")),
        "de_mes_anterior": bool(item.get("de_mes_anterior")),
    }
    # Correção 331: o item em aberto de um mês anterior, trazido para o mês atual.
    if item.get("de_mes_anterior"):
        out["mes_origem"] = item["mes_origem"]
        out["dias_em_atraso"] = item["dias_em_atraso"]
    # Feature 368: o cachê mudou depois de ir ao banco (ou de ser pago) e ninguém conferiu ainda.
    if item.get("alteracao"):
        out["alteracao"] = item["alteracao"]
    # Feature 383: vaga com cachê alterado depois do banco (o `amount` é o lançado) e a diferença.
    if "cache_atual" in item:
        out["cache_atual"] = item["cache_atual"]
        out["pago_a_mais"] = item.get("pago_a_mais")
    if item.get("diferenca"):
        out["diferenca"] = item["diferenca"]
    # Feature 399: cachê com desconto de material — `amount` já é o valor a pagar; o cheio vai ao
    # lado, como o salário com adiantamento. Item sem desconto sai como sempre saiu.
    if item.get("desconto_material"):
        out["cache_cheio"] = float(item["cache_cheio"])
        out["desconto_material"] = item["desconto_material"]
    # Feature 401: um item por pessoa, com os eventos que ele paga.
    if item.get("valor_fechado"):
        out["valor_fechado"] = item["valor_fechado"]
        if item.get("role_descontos"):
            out["role_descontos"] = item["role_descontos"]
    if item["type"] == "salary":
        out["gross_amount"] = float(item.get("gross_amount") or 0)
        out["advance_amount"] = float(item.get("advance_amount") or 0)
        advances = (
            SalaryAdvance.query
            .filter_by(salary_payment_id=item["id"])
            .order_by(SalaryAdvance.advance_date.asc())
            .all()
        )
        out["advances"] = [
            {
                "id": a.id,
                "amount": float(a.amount or 0),
                "date": a.advance_date.isoformat() if a.advance_date else None,
                "proof": a.proof or "",
            }
            for a in advances
        ]
    if item["type"] == "bv":
        out["missing_data"] = bool(item.get("missing_data"))
    if item["type"] == "commission" and "commission_lines" in item:
        out["commission_lines"] = [
            {**linha, "amount": float(linha["amount"] or 0)} for linha in item["commission_lines"]
        ]
    return out


@api_bp.route("/financeiro/pagamentos")
@api_login_required
def api_financeiro_pagamentos() -> Any:
    """Planilha de pagamentos do mês: leitura (feature 159).

    Reaproveita, sem duplicar, os mesmos itens de ``pagamentos()``
    (`app/financeiro/routes.py:1088`) — só monta a mesma combinação e serializa. No mês atual,
    soma o que ficou em aberto nos meses anteriores (correção 331, `atrasados_ops`).
    """
    from app.constants import PLANILHA_ATRASADOS_DESDE
    from app.financeiro import atrasados_ops
    from app.financeiro.routes import (
        _STATUS_LABELS,
        _build_bv_items,
        _build_commission_items,
        _build_payment_items,
        _build_recurring_items,
        _ensure_salary_payments,
        _pagamentos_bvs_entre,
        _pagamentos_gastos_entre,
        _pagamentos_query,
        _resync_pending_commissions,
    )
    from app.gastos import parcela_ops
    from app.gastos.gastos_ops import ensure_recurring_entries
    from app.models import SalaryPayment

    if not _has_role(RoleName.FINANCEIRO, RoleName.SUPERADMIN):
        return jsonify({"error": {"message": "Sem permissão"}}), 403

    from app.financeiro import valor_fechado_ops

    _resync_pending_commissions()
    valor_fechado_ops.ressincronizar()
    now_sp = datetime.now(TZ_SP).replace(tzinfo=None)
    today = now_sp.date()
    month = request.args.get("month", today.strftime("%Y-%m"))
    try:
        year, mon = int(month[:4]), int(month[5:7])
    except (ValueError, IndexError):
        month = today.strftime("%Y-%m")
        year, mon = today.year, today.month

    _ensure_salary_payments(year, mon)

    roles = _pagamentos_query(month)
    salary_payments = (
        SalaryPayment.query.filter_by(month_ref=f"{year:04d}-{mon:02d}")
        .order_by(SalaryPayment.due_date.asc())
        .all()
    )

    m_start = date(year, mon, 1)
    m_end = date(year + 1, 1, 1) if mon == 12 else date(year, mon + 1, 1)
    expenses = _pagamentos_gastos_entre(m_start, m_end).all()

    items = _build_payment_items(roles, salary_payments, today, expenses, now_sp)
    # Feature 353: o gasto parcelado entra parcela a parcela, cada uma na sua data.
    items += parcela_ops.itens_da_planilha(parcela_ops.parcelas_da_planilha_entre(m_start, m_end).all(), today)
    items += _build_bv_items(_pagamentos_bvs_entre(m_start, m_end).all(), today, now_sp)
    # Feature 383: a diferença de cachê já pago, no mês do evento, como o cachê.
    from app.financeiro import diferenca_cache_ops

    items += diferenca_cache_ops.itens_da_planilha(
        diferenca_cache_ops.diferencas_entre(m_start, m_end), today, now_sp
    )

    prev_year, prev_month = (year - 1, 12) if mon == 1 else (year, mon - 1)
    prev_start = date(prev_year, prev_month, 1)
    prev_end = m_start
    # O 5 é o `DIA_DO_REPASSE` (app/constants.py, feature 306): o repasse do ciclo anterior.
    items += _build_commission_items(prev_start, prev_end, date(year, mon, 5), today)

    ensure_recurring_entries(year, mon)
    items += _build_recurring_items(year, mon, today)

    # Só o mês de hoje recebe os atrasados: o passado continua sendo o retrato dele, e o futuro
    # ainda não deve nada.
    anteriores = []
    if (year, mon) == (today.year, today.month):
        anteriores = atrasados_ops.itens_em_aberto_anteriores(m_start, today, now_sp)
    items += anteriores
    items.sort(key=lambda x: x["date"])

    # Feature 368: as alterações pendentes vêm em todo mês (a do domingo passado não pode sumir por
    # estar em outra planilha) e marcam o item de cachê da vaga, inclusive o trazido dos atrasados.
    from app.financeiro import alteracao_cache_ops

    pendentes = alteracao_cache_ops.pendentes()
    alteracao_cache_ops.anotar_itens(items, pendentes)
    # Feature 383: o cachê atual e o "pago a mais" das vagas que mudaram depois do banco.
    pago_a_mais = diferenca_cache_ops.anotar_itens(items)
    # Feature 399: o desconto de material entra por último (depois dos atrasados e do valor lançado
    # da 383) e ANTES dos totais, que somam `amount` e por isso já saem líquidos.
    from app.financeiro import cobranca_material_ops

    desconto_material = cobranca_material_ops.anotar_itens(items)
    # Feature 401: as vagas de um valor fechado viram um item por pessoa. Depois dos anotadores, que
    # trabalham por vaga, e antes dos totais, que por isso não mudam.
    items = valor_fechado_ops.agrupar_itens(items)

    def _amt(item: dict) -> Decimal:
        v = item["amount"]
        return Decimal(str(v)) if v else Decimal("0")

    # A diferença aguardando aprovação não é dinheiro a pagar ainda: fica fora de todos os totais e
    # ganha o seu (FR-007).
    aguardando = [i for i in items if i["status"] == diferenca_cache_ops.STATUS_AGUARDANDO]
    items_a_pagar = [i for i in items if i["status"] != diferenca_cache_ops.STATUS_AGUARDANDO]
    totals = {
        "total": float(sum(_amt(i) for i in items_a_pagar)),
        "pago": float(sum(_amt(i) for i in items if i["status"] == "pago")),
        "no_banco": float(sum(_amt(i) for i in items if i["status"] == "no_banco")),
        "pendente": float(
            sum(_amt(i) for i in items if i["status"] == "nao_pago" and not i["is_future"])
        ),
        "futuro": float(
            sum(_amt(i) for i in items if i["status"] == "nao_pago" and i["is_future"])
        ),
        "anteriores": float(
            sum(_amt(i) for i in anteriores if i["status"] != diferenca_cache_ops.STATUS_AGUARDANDO)
        ),
        "aguardando": float(sum(_amt(i) for i in aguardando)),
        # 399: quanto os cachês desta Planilha levam de desconto de material (já fora dos totais).
        "desconto_material": float(desconto_material),
    }

    alteracoes = []
    for a in pendentes:
        serializada = alteracao_cache_ops.serializar(a)
        serializada["pago_a_mais"] = pago_a_mais.get(a.event_role_id) if a.event_role_id else None
        alteracoes.append(serializada)

    return jsonify({
        "month": month,
        "mes_atual": today.strftime("%Y-%m"),
        "atrasados_desde": atrasados_ops.mes_de(PLANILHA_ATRASADOS_DESDE),
        "totals": totals,
        "status_labels": _STATUS_LABELS,
        "items": [_serialize_pagamento_item(i) for i in items],
        "alteracoes_pendentes": alteracoes,
        "pode_conferir_alteracoes": _has_role(RoleName.SUPERADMIN),
        "pode_aprovar_diferencas": _has_role(RoleName.SUPERADMIN),
    })
