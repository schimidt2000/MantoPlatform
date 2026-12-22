"""Crédito da cliente (feature 400): criar, usar, desfazer, prorrogar, devolver, encerrar e avisar.

O crédito é partida dobrada em `event_payments` (`origem = "credito"`): negativo na festa de origem,
positivo na festa nova. Assim todo lugar que soma o recebido de uma festa já lê o líquido. O saldo é a
soma do extrato (`ClientCreditMove.amount`), nunca um campo.

Trava, sempre nesta ordem: o grupo do evento (`cancel_ops.travar_grupo`), as comissões e, por último, o
crédito (`_travar`). O crédito nasce dentro de um cancelamento ou de uma redução, na transação deles
(`criar` não faz commit); as outras ações commitam. Decisão:
`docs/decisoes/2026-12-22-credito-em-partida-dobrada.md`.
"""

from __future__ import annotations

from calendar import monthrange
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

from sqlalchemy import text

from app import db
from app.calendar.cancel_ops import CancelValidationError, _brl, _decimal, _texto, travar_grupo
from app.constants import (
    CODIGO_CREDITO,
    CREDITO_AVISO_DIAS,
    CREDITO_CRIACAO,
    CREDITO_DEVOLUCAO,
    CREDITO_ENCERRAMENTO,
    CREDITO_ESTORNO_USO,
    CREDITO_PRORROGACAO,
    CREDITO_USO,
    CREDITO_VALIDADE_MESES,
    EVENT_PAYMENT_ORIGEM_CREDITO,
    ORIGEM_CREDITO_ENCERRADO,
    now_sp,
)
from app.models import (
    CalendarEvent,
    Client,
    ClientCredit,
    ClientCreditMove,
    CommissionPayment,
    EventClient,
    EventLog,
    EventPayment,
    EventSaleReduction,
    SiteSetting,
    SpecialExpense,
    User,
)
from app.utils import audit

_CENTAVO = Decimal("0.01")
#: Trava de transação do número do certificado: dois créditos ao mesmo tempo não levam o mesmo.
_TRAVA_DO_NUMERO = 400_001
LIMITE_LISTA = 500


def _q(valor: Any) -> Decimal:
    return Decimal(str(valor or 0)).quantize(_CENTAVO, rounding=ROUND_HALF_UP)


def _dia(quando: date) -> str:
    return f"{quando:%d/%m/%Y}"


def _recusa(mensagem: str, **extras: Any) -> CancelValidationError:
    return CancelValidationError(mensagem, status=409, codigo=CODIGO_CREDITO, **extras)


# ── validade e saldo ───────────────────────────────────────────────────────────────────────────


def validade_padrao(hoje: date | None = None) -> date:
    """Hoje mais 12 meses; no dia que o mês não tem (29/02), o último dia dele."""
    hoje = hoje or now_sp().date()
    ano, mes = divmod(hoje.year * 12 + hoje.month - 1 + CREDITO_VALIDADE_MESES, 12)
    return date(ano, mes + 1, min(hoje.day, monthrange(ano, mes + 1)[1]))


def ler_validade(valor: Any) -> tuple[date | None, str | None]:
    """`(data, erro)`. Ausente vale a validade padrão; no passado ou ilegível, a frase do erro."""
    if valor in (None, ""):
        return validade_padrao(), None
    try:
        lida = date.fromisoformat(str(valor)[:10])
    except ValueError:
        return None, "Informe uma data válida."
    if lida < now_sp().date():
        return None, "A validade não pode estar no passado."
    if lida.year > now_sp().year + 10:
        return None, "Confira o ano da validade."
    return lida, None


def saldos(ids: list[int]) -> dict[int, Decimal]:
    """O saldo de cada crédito, numa consulta só."""
    if not ids:
        return {}
    somas = dict(
        db.session.query(ClientCreditMove.credit_id, db.func.sum(ClientCreditMove.amount))
        .filter(ClientCreditMove.credit_id.in_(ids))
        .group_by(ClientCreditMove.credit_id)
        .all()
    )
    return {i: _q(somas.get(i)) for i in ids}


def saldo(credito: ClientCredit) -> Decimal:
    return saldos([credito.id])[credito.id]


def _situacao(credito: ClientCredit, valor: Decimal, hoje: date) -> str:
    if valor <= 0:
        return "zerado"
    if credito.valid_until < hoje:
        return "vencido"
    if credito.valid_until <= hoje + timedelta(days=CREDITO_AVISO_DIAS):
        return "vencendo"
    return "ativo"


def _travar(credito_id: int) -> ClientCredit:
    db.session.flush()
    credito = (
        ClientCredit.query.filter(ClientCredit.id == credito_id)
        .with_for_update()
        .populate_existing()
        .first()
    )
    if credito is None:
        raise CancelValidationError("Crédito não encontrado.", status=404)
    return credito


# ── criar (dentro do cancelamento ou da redução) ───────────────────────────────────────────────


def comissoes_da_venda(
    event: CalendarEvent, settings: SiteSetting | None = None
) -> list[dict[str, Any]]:
    """As comissões cheias da venda agora: a do evento e a do vendedor EducaManto (338)."""
    from app.financeiro import comissoes_ops

    settings = settings or SiteSetting.query.get(1)
    cheia, beneficiario, _taxa = comissoes_ops.comissao_cheia_do_evento(event, settings)
    saida = []
    if beneficiario and cheia > 0:
        saida.append({"user_id": beneficiario, "cheia": f"{_q(cheia)}"})
    valor, vendedor = comissoes_ops.comissao_do_vendedor_edu(event, settings)
    if vendedor is not None and valor and valor > 0:
        saida.append({"user_id": vendedor.id, "cheia": f"{_q(valor)}"})
    return saida


def erros_do_credito(
    *, valor: Decimal | None, invalido: bool, validade: Any, client_id: int | None, maximo: Decimal
) -> dict[str, str]:
    """Os campos recusados do crédito no ato. `maximo`: o que sobra do pago depois do PIX."""
    erros: dict[str, str] = {}
    if invalido or valor is None or valor <= 0:
        erros["credito_valor"] = "Informe quanto fica de crédito."
    elif valor > maximo:
        sobra = _brl(max(maximo, Decimal("0")))
        erros["credito_valor"] = f"Acima do que sobra do valor pago ({sobra})."
    _lida, erro = ler_validade(validade)
    if erro:
        erros["credito_validade"] = erro
    if not client_id:
        erros["credito_cliente"] = "Ligue a cliente ao evento antes: o crédito fica no nome dela."
    return erros


def criar(
    *,
    origem: CalendarEvent,
    guarda: CalendarEvent,
    client_id: int,
    valor: Decimal,
    validade: date,
    tipo: str,
    venda: Decimal | None,
    comissoes: list[dict[str, Any]],
    actor: User,
) -> ClientCredit:
    """Grava o crédito, o lançamento negativo e a primeira linha do extrato. Não faz commit.

    Args:
        origem: a festa que o certificado cita (o dia cancelado, no corte).
        guarda: o evento que guarda a venda, onde entra o pagamento negativo.
        venda: a venda de quando o crédito nasceu, base da comissão do encerramento.
        comissoes: `comissoes_da_venda` daquele momento.
    """
    db.session.execute(text("SELECT pg_advisory_xact_lock(:t)"), {"t": _TRAVA_DO_NUMERO})
    numero = (db.session.query(db.func.max(ClientCredit.numero)).scalar() or 0) + 1
    pagamento = EventPayment(
        event_id=guarda.id, amount=-valor, origem=EVENT_PAYMENT_ORIGEM_CREDITO
    )
    db.session.add(pagamento)
    db.session.flush()
    credito = ClientCredit(
        numero=numero,
        client_id=client_id,
        origin_event_id=origem.id,
        origin_title=(origem.title or "")[:500],
        origin_date=origem.start_at.date() if origem.start_at else None,
        kind=tipo,
        amount=valor,
        valid_until=validade,
        payment_id=pagamento.id,
        sale_base=venda if venda and venda > 0 else None,
        commissions=comissoes or None,
        created_by_id=actor.id,
        created_by_name=(actor.name or "")[:120],
        created_at=now_sp(),
    )
    db.session.add(credito)
    db.session.flush()
    _mover(credito, CREDITO_CRIACAO, valor, actor, event_id=origem.id, payment_id=pagamento.id)
    detalhe_do_ato = f"Crédito de {_brl(valor)} válido até {_dia(validade)}"
    audit("create", "client_credit", credito.id, credito.codigo, detalhe_do_ato)
    return credito


def _mover(
    credito: ClientCredit, kind: str, valor: Decimal, actor: User, **campos: Any
) -> ClientCreditMove:
    linha = ClientCreditMove(
        credit_id=credito.id,
        kind=kind,
        amount=valor,
        created_by_id=actor.id,
        created_by_name=(actor.name or "")[:120],
        created_at=now_sp(),
        **campos,
    )
    db.session.add(linha)
    db.session.flush()
    db.session.expire(credito, ["moves"])
    return linha


def texto_do_credito(credito: ClientCredit) -> str:
    """A frase do histórico: "crédito CR-0001 de R$ 700,00 para outra festa, válido até …"."""
    return (
        f"crédito {credito.codigo} de {_brl(credito.amount)} para outra festa, "
        f"válido até {_dia(credito.valid_until)}"
    )


# ── usar e desfazer ────────────────────────────────────────────────────────────────────────────


def _clientes_da_venda(ids: list[int]) -> set[int]:
    """As clientes ligadas aos eventos: a contratante e as outras da ficha."""
    contratantes = db.session.query(CalendarEvent.client_id).filter(CalendarEvent.id.in_(ids))
    outras = db.session.query(EventClient.client_id).filter(EventClient.event_id.in_(ids))
    return {c for (c,) in contratantes if c} | {c for (c,) in outras}


def _recebe_credito(principal: CalendarEvent) -> bool:
    from app.financeiro.vendas_ops import is_loja_virtual

    return principal.event_type != "ENSAIO" and not is_loja_virtual(principal)


def _historico(event_id: int, actor: User, mensagem: str) -> None:
    papel = ", ".join(r.name for r in actor.roles)[:60] or None
    db.session.add(
        EventLog(event_id=event_id, actor_name=actor.name, actor_role=papel, message=mensagem)
    )


def usar(credito_id: int, event: CalendarEvent, valor: Any, actor: User) -> ClientCreditMove:
    """Aplica o crédito na festa como valor já pago. Commita.

    Raises:
        CancelValidationError: 409 (outra cliente, vencido, festa cancelada) ou 400 `fields.valor`.
    """
    from app.financeiro.cobranca_ops import principal_da_venda, resumo_da_venda_do_evento

    eventos = travar_grupo(event)
    principal = principal_da_venda(event)
    if principal.is_cancelled:
        raise _recusa("Esta festa foi cancelada: o crédito não pode entrar nela.")
    if not _recebe_credito(principal):
        raise _recusa("Este evento não recebe crédito.")
    credito = _travar(credito_id)
    if credito.client_id not in _clientes_da_venda([e.id for e in eventos]):
        raise _recusa("Este crédito é de outra cliente. Ligue a cliente ao evento, se for ela.")
    if credito.valid_until < now_sp().date():
        raise _recusa(
            f"Este crédito venceu em {_dia(credito.valid_until)}: peça ao Superadmin para prorrogar."
        )
    quanto, invalido = _decimal(valor)
    disponivel = saldo(credito)
    falta = max(Decimal("0.00"), _q(resumo_da_venda_do_evento(principal).saldo))
    if invalido or quanto is None or quanto <= 0:
        raise CancelValidationError("Informe quanto usar do crédito.", field="valor")
    if quanto > disponivel:
        raise CancelValidationError(f"O saldo do crédito é {_brl(disponivel)}.", field="valor")
    if quanto > falta:
        raise CancelValidationError(f"Falta pagar {_brl(falta)} nesta festa.", field="valor")
    pagamento = EventPayment(
        event_id=principal.id, amount=quanto, origem=EVENT_PAYMENT_ORIGEM_CREDITO
    )
    db.session.add(pagamento)
    db.session.flush()
    uso = _mover(
        credito, CREDITO_USO, -quanto, actor, event_id=principal.id, payment_id=pagamento.id
    )
    _historico(principal.id, actor, f"Usou {_brl(quanto)} do crédito {credito.codigo} nesta festa")
    audit(
        "payment",
        "client_credit",
        credito.id,
        credito.codigo,
        f"Usou {_brl(quanto)} em {principal.title}"[:480],
    )
    db.session.commit()
    return uso


def desfazer_uso(move_id: int, actor: User) -> ClientCredit:
    """Tira o crédito da festa e devolve o valor ao saldo. Commita. Festa cancelada: 409."""
    from app.calendar.cancel_ops import reaplicar_por_dinheiro

    uso = db.session.get(ClientCreditMove, move_id)
    if uso is None or uso.kind != CREDITO_USO:
        raise CancelValidationError("Uso de crédito não encontrado.", status=404)
    if uso.payment is None:
        raise _recusa("Este uso já foi desfeito.")
    # O evento de agora: a passagem da venda (306) leva o pagamento para outro dia do grupo.
    event = db.session.get(CalendarEvent, uso.payment.event_id)
    travar_grupo(event)
    credito = _travar(uso.credit_id)
    db.session.refresh(uso)
    if uso.payment_id is None:
        raise _recusa("Este uso já foi desfeito.")
    if event.is_cancelled:
        raise _recusa("A festa foi cancelada: o crédito dela se decidiu no cancelamento.")
    pagamento = db.session.get(EventPayment, uso.payment_id)
    uso.payment_id = None
    db.session.flush()
    db.session.delete(pagamento)
    valor = -_q(uso.amount)
    _mover(credito, CREDITO_ESTORNO_USO, valor, actor, event_id=event.id, reverses_id=uso.id)
    reaplicar_por_dinheiro(event, actor=actor)
    _historico(event.id, actor, f"Desfez o uso de {_brl(valor)} do crédito {credito.codigo}")
    audit(
        "payment", "client_credit", credito.id, credito.codigo, f"Desfez o uso de {_brl(valor)}"
    )
    db.session.commit()
    return credito


# ── o que o Superadmin decide sobre o saldo ────────────────────────────────────────────────────


def _com_saldo(credito: ClientCredit) -> Decimal:
    valor = saldo(credito)
    if valor <= 0:
        raise _recusa("Este crédito não tem mais saldo.")
    return valor


def prorrogar(credito_id: int, validade: Any, actor: User) -> ClientCredit:
    """Muda a validade. Commita."""
    credito = _travar(credito_id)
    _com_saldo(credito)
    if validade in (None, ""):
        raise CancelValidationError("Informe a nova validade.", field="validade")
    nova, erro = ler_validade(validade)
    if erro:
        raise CancelValidationError(erro, field="validade")
    antes = credito.valid_until
    if nova == antes:
        raise CancelValidationError("Esta já é a validade do crédito.", field="validade")
    credito.valid_until = nova
    _mover(credito, CREDITO_PRORROGACAO, Decimal("0.00"), actor, valid_from=antes, valid_to=nova)
    audit(
        "edit",
        "client_credit",
        credito.id,
        credito.codigo,
        f"Validade: {_dia(antes)} → {_dia(nova)}",
    )
    db.session.commit()
    return credito


def devolver(credito_id: int, corpo: dict[str, Any], actor: User) -> ClientCredit:
    """Devolve o saldo, ou parte dele, por PIX. Vai à Planilha e fica fora da DRE. Commita."""
    credito = _travar(credito_id)
    disponivel = _com_saldo(credito)
    valor, invalido = _decimal(corpo.get("valor"))
    nome, pix, motivo = (_texto(corpo.get(c)) for c in ("nome", "pix", "motivo"))
    erros: dict[str, str] = {}
    if invalido or valor is None or valor <= 0:
        erros["valor"] = "Informe quanto devolver."
    elif valor > disponivel:
        erros["valor"] = f"O saldo do crédito é {_brl(disponivel)}."
    if not nome or len(nome) > 200:
        erros["nome"] = "Informe quem recebe, até 200 caracteres."
    if not pix or len(pix) > 120:
        erros["pix"] = "Informe o PIX, até 120 caracteres."
    if erros:
        raise CancelValidationError("Confira os campos destacados.", fields=erros)
    agora = now_sp()
    gasto = SpecialExpense(
        description=f"Devolução à cliente — crédito {credito.codigo} ({credito.origin_title})"[:200],
        category=SpecialExpense.CATEGORY_DEVOLUCAO,
        amount=valor,
        expense_date=agora.date(),
        status="aprovado",
        notes=motivo or None,
        created_by_id=actor.id,
        approved_by_id=actor.id,
        approved_at=agora,
        disbursement_type="cliente",
        supplier_name=nome,
        supplier_pix=pix,
        payment_status="nao_pago",
        paid_at_creation=False,
    )
    db.session.add(gasto)
    db.session.flush()
    _mover(
        credito,
        CREDITO_DEVOLUCAO,
        -valor,
        actor,
        special_expense_id=gasto.id,
        reason=motivo or None,
    )
    audit(
        "payment",
        "client_credit",
        credito.id,
        credito.codigo,
        f"Devolução de {_brl(valor)} do saldo",
    )
    db.session.commit()
    return credito


def comissoes_do_encerramento(credito: ClientCredit, valor: Decimal) -> list[tuple[int, Decimal]]:
    """Quem recebe e quanto se `valor` for encerrado: a mesma proporção da venda de origem.

    Sem o teto da comissão do retido: o crédito pode ser maior que a venda que ficou (FR-012).
    """
    base = _q(credito.sale_base)
    if base <= 0:
        return []
    partes = [
        (int(c["user_id"]), _q(valor * Decimal(str(c["cheia"])) / base))
        for c in credito.commissions or []
    ]
    consulta = db.session.query(User.id).filter(User.id.in_([u for u, _ in partes] or [0]))
    existem = {u for (u,) in consulta}
    return [(u, v) for u, v in partes if v > 0 and u in existem]


def encerrar(credito_id: int, motivo: Any, actor: User) -> ClientCredit:
    """Encerra o saldo sem uso: vira receita e gera comissão no mês de hoje. Commita."""
    from app.financeiro.comissoes_ops import primeiro_repasse_aberto

    motivo = _texto(motivo)
    if not motivo:
        raise CancelValidationError("Informe o motivo do encerramento.", field="motivo")
    lido = db.session.get(ClientCredit, credito_id)
    quem = sorted({int(c["user_id"]) for c in (lido.commissions or [])}) if lido else []
    if quem:  # as comissões abertas antes do crédito: a ordem de travas do módulo
        (
            CommissionPayment.query.filter(
                CommissionPayment.seller_id.in_(quem),
                CommissionPayment.status.in_(("a_pagar", "no_banco")),
            )
            .order_by(CommissionPayment.id)
            .with_for_update()
            .all()
        )
    credito = _travar(credito_id)
    valor = _com_saldo(credito)
    hoje = now_sp().date()
    partes = comissoes_do_encerramento(credito, valor)
    datas = {u: primeiro_repasse_aberto(u, hoje) for u, _ in partes}
    for user_id, comissao in partes:
        db.session.add(
            CommissionPayment(
                event_id=credito.origin_event_id,
                event_title=credito.origin_title,
                seller_id=user_id,
                sale_date=datas[user_id],
                payable_from=datas[user_id],
                amount=comissao,
                status="a_pagar",
                source=ORIGEM_CREDITO_ENCERRADO,
                notes=f"Crédito {credito.codigo} encerrado sem uso",
            )
        )
    _mover(
        credito,
        CREDITO_ENCERRAMENTO,
        -valor,
        actor,
        reason=motivo,
        commission_total=sum((v for _, v in partes), Decimal("0.00")),
    )
    resumo = f"Encerrou o crédito {credito.codigo} ({_brl(valor)}): {motivo}"
    if credito.origin_event_id:
        _historico(credito.origin_event_id, actor, resumo)
    audit("payment", "client_credit", credito.id, credito.codigo, resumo[:480])
    db.session.commit()
    return credito


# ── DRE e gastos ───────────────────────────────────────────────────────────────────────────────


def encerrados_do_periodo(inicio: date, fim: date) -> dict[str, Any]:
    """O que os encerramentos do período somam à DRE: receita e comissão, no mês do encerramento."""
    linhas = ClientCreditMove.query.filter(
        ClientCreditMove.kind == CREDITO_ENCERRAMENTO,
        ClientCreditMove.created_at >= datetime.combine(inicio, datetime.min.time()),
        ClientCreditMove.created_at <= datetime.combine(fim, datetime.max.time()),
    ).all()
    return {
        "quantidade": len(linhas),
        "receita": sum((-_q(m.amount) for m in linhas), Decimal("0.00")),
        "comissoes": sum((_q(m.commission_total) for m in linhas), Decimal("0.00")),
    }


def ids_de_devolucao_fora_do_resultado() -> set[int]:
    """Os gastos que são devolução de saldo ou de redução: dinheiro que não está em receita alguma."""
    de_saldo = db.session.query(ClientCreditMove.special_expense_id).filter(
        ClientCreditMove.special_expense_id.isnot(None)
    )
    de_reducao = db.session.query(EventSaleReduction.special_expense_id).filter(
        EventSaleReduction.special_expense_id.isnot(None)
    )
    return {i for (i,) in de_saldo} | {i for (i,) in de_reducao}


# ── avisos ─────────────────────────────────────────────────────────────────────────────────────


def avisar_vencimentos() -> int:
    """Um aviso ao Superadmin por crédito com saldo que vence em até 30 dias. Commita.

    Idempotente: a chave leva a validade, então prorrogar permite um aviso novo mais tarde.
    """
    from app.notificacoes import notificacoes_ops as nops

    hoje = now_sp().date()
    perto = ClientCredit.query.filter(
        ClientCredit.valid_until <= hoje + timedelta(days=CREDITO_AVISO_DIAS)
    ).all()
    disponiveis = saldos([c.id for c in perto])
    enviados = 0
    for credito in perto:
        if disponiveis[credito.id] > 0:
            enviados += nops.notificar_credito_vencendo(
                credito, saldo=disponiveis[credito.id], hoje=hoje
            )
    db.session.commit()
    return enviados


# ── leituras ───────────────────────────────────────────────────────────────────────────────────


def certificado(credito: ClientCredit, disponivel: Decimal | None = None) -> dict[str, Any]:
    """Os dados da imagem. Só isto vai para ela: nada de CPF, telefone, motivo ou valor retido."""
    disponivel = saldo(credito) if disponivel is None else disponivel
    return {
        "numero": credito.codigo,
        "cliente": credito.client.name if credito.client else "",
        "saldo": float(disponivel),
        "valor_original": float(credito.amount),
        "festa_em": credito.origin_date.isoformat() if credito.origin_date else None,
        "emitido_em": credito.created_at.date().isoformat(),
        "validade": credito.valid_until.isoformat(),
        "saldo_em": now_sp().date().isoformat(),
    }


def serializar(credito: ClientCredit, disponivel: Decimal | None = None) -> dict[str, Any]:
    disponivel = saldo(credito) if disponivel is None else disponivel
    hoje = now_sp().date()
    return {
        "id": credito.id,
        "numero": credito.codigo,
        "cliente": {
            "id": credito.client_id,
            "nome": credito.client.name if credito.client else "",
        },
        "origem": {
            "id": credito.origin_event_id,
            "titulo": credito.origin_title,
            "data": credito.origin_date.isoformat() if credito.origin_date else None,
        },
        "tipo": credito.kind,
        "valor": float(credito.amount),
        "saldo": float(disponivel),
        "validade": credito.valid_until.isoformat(),
        "situacao": _situacao(credito, disponivel, hoje),
        "faltam_dias": (credito.valid_until - hoje).days,
        "criado_em": credito.created_at.isoformat(),
        "criado_por": credito.created_by_name,
        "certificado": certificado(credito, disponivel),
    }


def serializar_varios(creditos: list[ClientCredit]) -> list[dict[str, Any]]:
    disponiveis = saldos([c.id for c in creditos])
    return [serializar(c, disponiveis[c.id]) for c in creditos]


def _movimento(m: ClientCreditMove) -> dict[str, Any]:
    return {
        "id": m.id,
        "tipo": m.kind,
        "valor": float(m.amount),
        "evento": {"id": m.event_id, "titulo": m.event.title} if m.event is not None else None,
        "de": m.valid_from.isoformat() if m.valid_from else None,
        "ate": m.valid_to.isoformat() if m.valid_to else None,
        "motivo": m.reason,
        "comissao": float(m.commission_total) if m.commission_total is not None else None,
        "por": m.created_by_name,
        "em": m.created_at.isoformat(),
        "pode_desfazer": m.kind == CREDITO_USO
        and m.payment is not None
        and not m.payment.event.is_cancelled,
    }


def detalhe(credito: ClientCredit) -> dict[str, Any]:
    """O crédito com o extrato e a comissão que o encerramento do saldo geraria."""
    disponivel = saldo(credito)
    partes = comissoes_do_encerramento(credito, disponivel)
    return {
        **serializar(credito, disponivel),
        "extrato": [_movimento(m) for m in credito.moves],
        "comissao_do_encerramento": float(sum((v for _, v in partes), Decimal("0"))),
    }


def listar(*, com_saldo: bool = True) -> dict[str, Any]:
    """A página Créditos: os que vencem primeiro no topo, com o total em aberto."""
    creditos = ClientCredit.query.order_by(ClientCredit.valid_until, ClientCredit.id).all()
    itens = serializar_varios(creditos)
    abertos = [i for i in itens if i["situacao"] != "zerado"]
    return {
        "itens": (abertos if com_saldo else itens)[:LIMITE_LISTA],
        "total_em_aberto": float(sum((_q(i["saldo"]) for i in abertos), Decimal("0"))),
        "quantidade_em_aberto": len(abertos),
        "vencidos": sum(1 for i in abertos if i["situacao"] == "vencido"),
        "vencendo": sum(1 for i in abertos if i["situacao"] == "vencendo"),
    }


def da_cliente(client_id: int) -> dict[str, Any]:
    creditos = (
        ClientCredit.query.filter_by(client_id=client_id).order_by(ClientCredit.id.desc()).all()
    )
    itens = serializar_varios(creditos)
    usavel = [_q(i["saldo"]) for i in itens if i["situacao"] != "vencido"]
    return {"itens": itens, "saldo": float(sum(usavel, Decimal("0")))}


def do_evento(event: CalendarEvent) -> dict[str, Any]:
    """O bloco de crédito do evento: o que nasceu aqui, o que entrou e o que pode entrar."""
    from app.calendar.cancel_ops import ids_do_grupo
    from app.financeiro.cobranca_ops import principal_da_venda, resumo_da_venda_do_evento

    principal = principal_da_venda(event)
    ids = ids_do_grupo([principal.id])[principal.id]
    gerados = (
        ClientCredit.query.filter(ClientCredit.origin_event_id.in_(ids))
        .order_by(ClientCredit.id)
        .all()
    )
    usos = (
        ClientCreditMove.query.join(EventPayment, EventPayment.id == ClientCreditMove.payment_id)
        .filter(ClientCreditMove.kind == CREDITO_USO, EventPayment.event_id.in_(ids))
        .order_by(ClientCreditMove.id)
        .all()
    )
    recebe = not principal.is_cancelled and _recebe_credito(principal)
    falta = max(Decimal("0.00"), _q(resumo_da_venda_do_evento(principal).saldo))
    donas = _clientes_da_venda(ids) if recebe else set()
    dela = (
        ClientCredit.query.filter(ClientCredit.client_id.in_(donas))
        .order_by(ClientCredit.valid_until, ClientCredit.id)
        .all()
        if donas
        else []
    )
    com_saldo = [c for c in serializar_varios(dela) if c["saldo"] > 0]
    cliente = principal.client
    return {
        "cliente": {"id": cliente.id, "nome": cliente.name} if cliente else None,
        "falta_pagar": float(falta) if recebe else 0.0,
        "gerados": serializar_varios(gerados),
        "usos": [
            {
                "id": m.id,
                "valor": float(-_q(m.amount)),
                "numero": m.credit.codigo,
                "credito_id": m.credit_id,
                "em": m.created_at.isoformat(),
                "por": m.created_by_name,
                "pode_desfazer": not m.payment.event.is_cancelled,
            }
            for m in usos
        ],
        "disponiveis": [c for c in com_saldo if c["situacao"] != "vencido"],
        "vencidos": [c for c in com_saldo if c["situacao"] == "vencido"],
        "validade_padrao": validade_padrao().isoformat(),
    }


def impacto_no_cancelamento(event: CalendarEvent, ids: list[int]) -> dict[str, Any]:
    """O que o diálogo de cancelar precisa: a dona do crédito e o crédito já usado nesta festa, que
    a tela sugere devolver com a validade que ele tinha."""
    dona = dono_do_credito(event)
    cliente = db.session.get(Client, dona) if dona else None
    usos = (
        db.session.query(EventPayment.amount, ClientCredit.valid_until)
        .join(ClientCreditMove, ClientCreditMove.payment_id == EventPayment.id)
        .join(ClientCredit, ClientCredit.id == ClientCreditMove.credit_id)
        .filter(ClientCreditMove.kind == CREDITO_USO, EventPayment.event_id.in_(ids))
        .all()
    )
    original = max((v for _, v in usos), default=None)
    vale = original is not None and original >= now_sp().date()
    return {
        "cliente": {"id": cliente.id, "nome": cliente.name} if cliente else None,
        "usado": float(sum((_q(a) for a, _ in usos), Decimal("0"))),
        "validade_original": original.isoformat() if vale else None,
        "validade_padrao": validade_padrao().isoformat(),
    }


def dono_do_credito(event: CalendarEvent) -> int | None:
    """A cliente da venda: a do principal ou, sem ela, a do próprio dia."""
    from app.financeiro.cobranca_ops import principal_da_venda

    return principal_da_venda(event).client_id or event.client_id


def tem_credito(event: CalendarEvent) -> bool:
    """O evento gerou ou usou crédito: não pode ser excluído, só cancelado."""
    gerou = ClientCredit.query.filter_by(origin_event_id=event.id).first()
    lancou = EventPayment.query.filter_by(
        event_id=event.id, origem=EVENT_PAYMENT_ORIGEM_CREDITO
    ).first()
    return gerou is not None or lancou is not None


def recusa_do_lancamento(pagamento: EventPayment) -> str | None:
    """A frase de quem tenta editar ou excluir o crédito como comprovante; `None` = pode seguir."""
    if pagamento.origem != EVENT_PAYMENT_ORIGEM_CREDITO:
        return None
    if pagamento.amount is not None and pagamento.amount < 0:
        return "Este valor virou crédito da cliente: ele se resolve na página Créditos."
    return 'Este pagamento é crédito da cliente: use "Desfazer uso" no bloco do crédito.'
