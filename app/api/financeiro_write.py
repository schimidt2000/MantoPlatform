"""Endpoints de ESCRITA da Planilha de Pagamentos (feature 160 — fecha a US4).

Reusa, sem duplicar, a mesma lógica de negócio hoje em `app/financeiro/routes.py`
(`set_payment_status`, `bulk_payment_action`, `salary_advance`, `salary_advance_delete`,
`export_pagamentos`) — os endpoints aqui só trocam a camada de entrada/saída (JSON/multipart em
vez de form+redirect). Gate: `_has_role(FINANCEIRO, SUPERADMIN)`, mesma paridade da 159
(`app/api/financeiro_read.py`).
"""

import csv
import io
import os
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from flask import current_app, jsonify, make_response, request
from flask_login import current_user
from werkzeug.utils import secure_filename

from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.constants import RoleName
from app.gastos import parcela_ops
from app.models import (
    EventRole,
    GastoParcela,
    RecurringExpenseEntry,
    SalaryAdvance,
    SalaryPayment,
    SpecialExpense,
    db,
)
from app.storage import (
    ALLOWED_DOCUMENT_EXTENSIONS,
    ImagemNaoConvertida,
    is_allowed_extension,
    save_file,
)

_VALID_PAYMENT_STATUS = {"nao_pago", "pago", "no_banco"}


def _has_role(*names: str) -> bool:
    upper = [n.upper() for n in names]
    return any(r.name.upper() in upper for r in current_user.roles)


def _require_financeiro() -> Any:
    if not _has_role(RoleName.FINANCEIRO, RoleName.SUPERADMIN):
        return json_error("Sem permissão", 403)
    return None


def _auditar_parcela(parcela: GastoParcela, anterior: str, origem: str) -> None:
    from app.utils import audit

    gasto = parcela.gasto
    audit(
        "payment",
        "special_expense",
        gasto.id,
        gasto.payee_name,
        f"{origem} parcela {parcela.numero} de {len(gasto.parcelas)}: {anterior} → {parcela.payment_status}"
        f" | {gasto.description} (API)",
    )


def _marcar_parcela(parcela_id: int | None, status: str) -> Any:
    """Marca uma parcela de gasto (feature 353) e rederiva a situação do gasto."""
    parcela = db.session.get(GastoParcela, parcela_id) if parcela_id else None
    if parcela is None:
        return json_error("Item não encontrado", 404)
    anterior = parcela_ops.marcar_situacao(parcela, status)
    _auditar_parcela(parcela, anterior, "Desembolso")
    db.session.commit()
    return jsonify({"status": status})


def _marcar_diferenca(dif_id: int | None, status: str) -> Any:
    """Situação de pagamento de uma diferença de cachê (feature 383). Audita e comita."""
    from app.financeiro import diferenca_cache_ops as dif_ops
    from app.models import DiferencaDeCache
    from app.utils import audit

    dif = db.session.get(DiferencaDeCache, dif_id) if dif_id is not None else None
    if dif is None:
        return json_error("Item não encontrado", 400)
    try:
        anterior = dif_ops.marcar_situacao(dif, status)
    except dif_ops.AguardandoAprovacao:
        return json_error(
            "Esta diferença aguarda a aprovação de um Superadmin.", 409, code="aguardando_aprovacao"
        )
    except dif_ops.OutraEmAberto:
        return json_error(
            "Esta vaga já tem outra diferença em aberto. Marque aquela antes.", 409, code="outra_em_aberto"
        )
    audit(
        "payment",
        "diferenca_de_cache",
        dif.id,
        dif.talento_nome or "—",
        f"Diferença de cachê: {anterior} → {status} | {dif.personagem} (API)",
    )
    db.session.commit()
    return jsonify({"status": status})


@api_bp.route("/financeiro/diferencas-de-cache/<int:dif_id>/aprovar", methods=["POST"])
@api_login_required
def api_aprovar_diferenca_de_cache(dif_id: int) -> Any:
    """Aprova a diferença de cachê e confere as alterações pendentes da vaga (feature 383).

    RBAC: só Superadmin (pedido do dono, 09/12/2026). O corpo traz o valor que a tela mostrou: se o
    cachê mudou entretanto, a aprovação é recusada para ninguém aprovar um número que não viu.
    """
    if not _has_role(RoleName.SUPERADMIN):
        return json_error("Só o Superadmin aprova diferenças de cachê", 403)

    from app.financeiro import diferenca_cache_ops as dif_ops
    from app.money import parse_brl
    from app.utils import audit

    body = request.get_json(silent=True) or {}
    try:
        valor = parse_brl(body.get("valor"))
    except (ValueError, TypeError, ArithmeticError):
        valor = None
    if valor is None:
        return json_error("Informe o valor da diferença", 400, fields={"valor": "Obrigatório"})
    try:
        resultado = dif_ops.aprovar(
            dif_id, valor, user_id=current_user.id, user_nome=current_user.name
        )
    except dif_ops.DiferencaJaAprovada:
        db.session.rollback()
        return json_error("Esta diferença já foi aprovada.", 409, code="ja_aprovada")
    except dif_ops.ValorMudou:
        db.session.rollback()
        return json_error(
            "O valor desta diferença mudou. Confira e aprove novamente.", 409, code="valor_mudou"
        )
    if resultado is None:
        return json_error("Diferença não encontrada", 404)
    dif, conferidas = resultado
    audit(
        "approve",
        "diferenca_de_cache",
        dif.id,
        dif.talento_nome or "—",
        f"Diferença de cachê aprovada: R$ {dif.valor} | {dif.personagem} (API)",
    )
    db.session.commit()
    return jsonify({
        "id": dif.id,
        "status": dif.payment_status,
        "aprovada_em": dif.aprovada_em.isoformat() if dif.aprovada_em else None,
        "aprovada_por_nome": dif.aprovada_por_nome,
        "conferidas": conferidas,
    })


@api_bp.route("/financeiro/pagamentos/set-status", methods=["POST"])
@api_login_required
def api_set_payment_status() -> Any:
    """Marca o status de um item de pagamento (feature 160).

    Reaproveita a mesma árvore de decisão de `set_payment_status`
    (`app/financeiro/routes.py:1177`) por tipo de item.
    """
    denied = _require_financeiro()
    if denied:
        return denied

    body = request.get_json(silent=True) or {}
    item_type = body.get("item_type", "cache")
    item_id = body.get("item_id")
    status = body.get("status")

    if item_id is None or status not in _VALID_PAYMENT_STATUS:
        return json_error("Situação inválida para este item", 400)

    from app.utils import audit

    if item_type == "commission":
        # Hotfix 267c: o lote não mexe em linha paga; o item "— pago" só sai de pago pelo
        # desfazer do Superadmin, com motivo.
        from app.financeiro.comissoes_ops import LiquidacaoRecusada, liquidar_item_de_comissao

        motivo = (body.get("motivo") or "").strip()
        try:
            rows, target = liquidar_item_de_comissao(
                str(item_id),
                status,
                eh_superadmin=_has_role(RoleName.SUPERADMIN),
                motivo=motivo,
                actor_name=current_user.name,
            )
        except LiquidacaoRecusada as exc:
            return json_error(exc.mensagem, exc.status)
        seller_id = str(item_id).split(":")[0]
        extra = f" — motivo: {motivo}" if motivo and rows else ""
        audit(
            "payment",
            "commission",
            seller_id,
            "",
            f"Comissões {item_id}: → {target} ({len(rows)} itens){extra} (API)",
        )
        db.session.commit()
        return jsonify({"status": target if target != "a_pagar" else "nao_pago"})

    if item_type == "recurring":
        entry = RecurringExpenseEntry.query.get(_to_int(item_id))
        if not entry or entry.status not in ("a_pagar", "no_banco", "pago"):
            return json_error("Situação inválida para este item", 400)
        _marcar_recorrente(entry, status, "Conta recorrente")
        db.session.commit()
        return jsonify({"status": status if status in ("pago", "no_banco") else "nao_pago"})

    if item_type == "salary":
        sp = SalaryPayment.query.get(_to_int(item_id))
        if not sp:
            return json_error("Item não encontrado", 400)
        old = sp.payment_status
        sp.payment_status = status
        if status == "pago":
            sp.paid_at = date.today()
        audit(
            "payment",
            "salary_payment",
            sp.id,
            sp.user.name if sp.user else "—",
            f"Salário: {old} → {status} (API)",
        )
        db.session.commit()
        return jsonify({"status": status})

    if item_type == "expense":
        # Feature 306: a devolução de um cancelado trava o evento, relê o gasto e confere o valor
        # que a Planilha mostrou (`valor_esperado`); os outros gastos seguem o caminho de hoje.
        from app.calendar.cancel_ops import CancelValidationError, marcar_status_da_devolucao

        try:
            devolucao = marcar_status_da_devolucao(
                _to_int(item_id), status, valor_esperado=body.get("valor_esperado"), actor_name=current_user.name
            )
        except CancelValidationError as exc:
            db.session.rollback()
            codigo = {"codigo": exc.codigo} if exc.codigo else {}
            return json_error(exc.message, exc.status, fields=exc.fields, **codigo, **exc.extras)
        if devolucao is not None:
            db.session.commit()
            return jsonify({"status": status})
        exp = SpecialExpense.query.get(_to_int(item_id))
        if not exp:
            return json_error("Item não encontrado", 400)
        old = exp.payment_status
        exp.payment_status = status
        audit(
            "payment",
            "special_expense",
            exp.id,
            exp.payee_name,
            f"Desembolso gasto: {old} → {status} | {exp.description} (API)",
        )
        db.session.commit()
        return jsonify({"status": status})

    if item_type == "bv":
        # Feature 306 (R9): a função única das duas Planilhas. Trava o evento e depois o acréscimo,
        # confere o valor que a Planilha mostrou com o que conta agora (`bv_da_planilha`: no
        # cancelado, o BV do retido) e guarda o valor pago na linha congelada.
        from app.calendar.cancel_ops import CancelValidationError, marcar_status_do_bv

        try:
            gravado = marcar_status_do_bv(
                _to_int(item_id), status, body.get("valor_esperado"), current_user.name
            )
        except CancelValidationError as exc:
            db.session.rollback()
            codigo = {"codigo": exc.codigo} if exc.codigo else {}
            return json_error(exc.message, exc.status, fields=exc.fields, **codigo, **exc.extras)
        db.session.commit()
        return jsonify({"status": gravado})

    if item_type == parcela_ops.TIPO_ITEM_PLANILHA:
        # Feature 353: a parcela de um gasto parcelado. Ramo próprio ANTES do cachê: tipo que não
        # casa com nada cai no `EventRole` de mesmo id logo abaixo.
        return _marcar_parcela(_to_int(item_id), status)

    from app.financeiro import diferenca_cache_ops as dif_ops

    if item_type == dif_ops.TIPO_ITEM_PLANILHA:
        # Feature 383: ramo próprio ANTES do cachê, pelo mesmo motivo da parcela.
        return _marcar_diferenca(_to_int(item_id), status)

    from app.financeiro import valor_fechado_ops as fechado_ops

    if item_type == fechado_ops.TIPO_ITEM_PLANILHA:
        # Feature 401: ramo próprio ANTES do cachê, pelo mesmo motivo da parcela.
        try:
            desconto = _marcar_valor_fechado(body, _to_int(item_id), status, "Pagamento")
        except fechado_ops.ValorFechadoErro as erro:
            db.session.rollback()
            extra = {"code": erro.codigo} if erro.codigo else {}
            return json_error(erro.mensagem, erro.status, **extra)
        db.session.commit()
        return jsonify({"status": status, "desconto_material": float(desconto)})

    # Feature 399: a situação do cachê é gravada junto com o desconto de material — saindo de Não
    # pago o desconto previsto vira lançamento; voltando, é desfeito. `desconto_esperado` é o que a
    # Planilha mostrou: se mudou no meio do caminho, nada é gravado e a tela recarrega.
    from app.financeiro import cobranca_material_ops as cobranca_ops

    rid = _to_int(item_id)
    marcacao = cobranca_ops.marcar_caches(
        [rid] if rid is not None else [],
        status,
        esperados={rid: body.get("desconto_esperado")},
        autor_id=current_user.id,
        autor_nome=current_user.name,
    ).get(rid)
    if marcacao is None:
        return json_error("Item não encontrado", 400)
    if marcacao.recusa:
        db.session.rollback()
        return json_error(
            cobranca_ops.mensagem_da_recusa(marcacao.recusa), 409, code=marcacao.recusa
        )
    role = marcacao.role
    talent_name = role.talent.full_name if role.talent else "—"
    audit(
        "payment",
        "event_role",
        role.id,
        talent_name,
        f"Pagamento: {marcacao.anterior} → {status} | {role.character_name}"
        f"{_detalhe_do_desconto(marcacao, status)} (API)",
    )
    db.session.commit()
    return jsonify({"status": status, "desconto_material": float(marcacao.desconto)})


def _esperados(corpo: dict) -> dict[int | None, Any]:
    """O desconto de material que a tela mostrou em cada vaga (`role_descontos`, feature 399)."""
    return {
        _to_int(d.get("id")): d.get("desconto_esperado")
        for d in (corpo.get("role_descontos") or [])
        if isinstance(d, dict)
    }


def _marcar_valor_fechado(corpo: dict, pessoa_id: int | None, status: str, origem: str) -> Decimal:
    """Marca o valor fechado de uma pessoa (401), na linha ou no lote. Não comita."""
    from app.financeiro import valor_fechado_ops as fechado_ops
    from app.utils import audit

    pessoa, anterior, desconto = fechado_ops.marcar(
        pessoa_id,
        status,
        valor_esperado=corpo.get("valor_esperado"),
        esperados=_esperados(corpo),
        autor_id=current_user.id,
        autor_nome=current_user.name,
    )
    detalhe = f" | desconto de material: R$ {desconto}" if desconto else ""
    audit(
        "payment",
        fechado_ops.ENTIDADE,
        pessoa.id,
        pessoa.talent.full_name,
        f"{origem}: {anterior} → {status} | {pessoa.pacote.nome}, R$ {pessoa.valor}{detalhe} (API)",
    )
    return desconto


def _detalhe_do_desconto(marcacao: Any, status: str) -> str:
    """Trecho da auditoria quando a marcação gravou ou desfez desconto de material (399)."""
    if not marcacao.desconto:
        return ""
    verbo = "desfeito" if status == "nao_pago" else "gravado"
    return f" | desconto de material {verbo}: R$ {marcacao.desconto}"


def _marcar_recorrente(entry: RecurringExpenseEntry, status: str, rotulo: str) -> None:
    """Muda a situação de uma conta recorrente do mês. Não faz commit.

    A conta recorrente grava `a_pagar` onde os outros itens gravam `nao_pago`; o "pago" carimba
    a data. Uma função só para a linha e para o lote (387), senão os dois divergem.
    """
    from app.utils import audit

    old = entry.status
    if status == "pago":
        entry.status = "pago"
        entry.paid_at = date.today()
    elif status == "no_banco":
        entry.status = "no_banco"
        entry.paid_at = None
    else:
        entry.status = "a_pagar"
        entry.paid_at = None
    audit(
        "payment",
        "recurring_expense",
        entry.id,
        entry.recurring.name if entry.recurring else "—",
        f"{rotulo}: {old} → {entry.status} | {entry.month_ref} (API)",
    )


def _to_int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _bulk_set_commission_period(commission_id: str, action: str) -> bool:
    """Aplica pago/nao_pago a um item agregado de comissão ("sellerId:YYYY-MM")."""
    # Hotfix 267c: em massa não há motivo, então o item "— pago" nunca sai de pago por aqui
    # (recusado → conta como não alterado); no item aberto, o lote só mexe no que não foi pago.
    from app.financeiro.comissoes_ops import LiquidacaoRecusada, liquidar_item_de_comissao

    try:
        rows, target = liquidar_item_de_comissao(
            str(commission_id), action, eh_superadmin=False, actor_name=current_user.name
        )
    except LiquidacaoRecusada:
        return False
    from app.utils import audit

    audit(
        "payment",
        "commission",
        str(commission_id).split(":")[0],
        "",
        f"Bulk comissões {commission_id}: → {target} ({len(rows)} itens) (API)",
    )
    return True


@api_bp.route("/financeiro/pagamentos/bulk-action", methods=["POST"])
@api_login_required
def api_bulk_payment_action() -> Any:
    """Ação em massa sobre itens selecionados (feature 160).

    Reaproveita a mesma lógica de `bulk_payment_action` (`app/financeiro/routes.py:1412`).
    """
    denied = _require_financeiro()
    if denied:
        return denied

    body = request.get_json(silent=True) or {}
    action = body.get("action")
    role_ids = body.get("role_ids") or []
    salary_ids = body.get("salary_ids") or []
    expense_ids = body.get("expense_ids") or []
    commission_ids = body.get("commission_ids") or []
    parcela_ids = body.get("parcela_ids") or []  # feature 353: parcelas de gasto, pelo id da parcela
    diferenca_ids = body.get("diferenca_ids") or []  # feature 383: diferenças de cachê
    recurring_ids = body.get("recurring_ids") or []  # 387: contas recorrentes do mês
    # 387: o BV vai com o valor que a Planilha mostrou, como na linha (305): mudou, fica de fora.
    bv_itens = [i for i in (body.get("bv_itens") or []) if isinstance(i, dict)]
    # Feature 401: os valores fechados, cada um com o valor e os descontos que a Planilha mostrou.
    fechados = [i for i in (body.get("fechados") or []) if isinstance(i, dict)]

    if not (
        role_ids
        or salary_ids
        or expense_ids
        or commission_ids
        or parcela_ids
        or diferenca_ids
        or recurring_ids
        or bv_itens
        or fechados
    ):
        return jsonify({"changed": 0, "skipped": []})

    from app.financeiro import diferenca_cache_ops as dif_ops
    from app.models import DiferencaDeCache

    d_ids = [i for i in (_to_int(x) for x in diferenca_ids) if i is not None]

    from app.utils import audit

    r_ids = [i for i in (_to_int(x) for x in role_ids) if i is not None]
    s_ids = [i for i in (_to_int(x) for x in salary_ids) if i is not None]
    g_ids = [i for i in (_to_int(x) for x in expense_ids) if i is not None]
    p_ids = [i for i in (_to_int(x) for x in parcela_ids) if i is not None]
    rec_ids = [i for i in (_to_int(x) for x in recurring_ids) if i is not None]

    changed = 0
    skipped: list[str] = []

    if action == "delete":
        # 383: a diferença ainda não paga da vaga excluída sai junto; a diferença não se exclui
        # pela Planilha.
        # Feature 401: a vaga de um valor fechado não se exclui por aqui; sai pelo evento ou pelo pacote.
        cobertas = {
            rid
            for (rid,) in db.session.query(EventRole.id)
            .filter(EventRole.id.in_(r_ids or [0]), EventRole.valor_fechado_pessoa_id.isnot(None))
            .all()
        }
        r_ids = [i for i in r_ids if i not in cobertas]
        if cobertas or fechados:
            skipped.append(
                f"{len(fechados) or len(cobertas)} valor(es) fechado(s) — altere em Valores fechados"
            )
        dif_ops.apagar_abertas(r_ids)
        if d_ids:
            skipped.append(f"{len(d_ids)} diferença(s) de cachê — mude o cachê da vaga")
        for rid in r_ids:
            role = EventRole.query.get(rid)
            if role:
                db.session.delete(role)
                changed += 1
        for sid in s_ids:
            sp = SalaryPayment.query.get(sid)
            if sp:
                db.session.delete(sp)
                changed += 1
        if g_ids or p_ids:
            skipped.append(f"{len(g_ids) + len(p_ids)} gasto(s) — exclua pelo módulo de Gastos")
        if commission_ids:
            skipped.append(f"{len(commission_ids)} comissão(ões) — gerencie na tela de Comissões")
        if bv_itens:
            skipped.append(f"{len(bv_itens)} BV(s) — remova o BV no evento")
        if rec_ids:
            skipped.append(f"{len(rec_ids)} conta(s) recorrente(s) — gerencie em Gastos recorrentes")
        audit(
            "delete",
            "payment",
            None,
            "bulk",
            f"Excluídos {len(r_ids)} cachês e {len(s_ids)} salários via pagamentos (API)",
        )
        db.session.commit()
    elif action in _VALID_PAYMENT_STATUS:
        # Feature 399: o lote grava o desconto de material de cada cachê, como a linha. A vaga
        # cujo desconto mudou desde que a Planilha abriu fica de fora (como o BV, 387).
        from app.financeiro import cobranca_material_ops as cobranca_ops

        esperados = _esperados(body)
        marcacoes = cobranca_ops.marcar_caches(
            r_ids,
            action,
            esperados=esperados,
            autor_id=current_user.id,
            autor_nome=current_user.name,
        )
        divergentes = cobertas = 0
        for rid in dict.fromkeys(r_ids):
            marcacao = marcacoes.get(rid)
            if marcacao is None:
                continue
            if marcacao.recusa == cobranca_ops.RECUSA_VALOR_FECHADO:
                cobertas += 1
                continue
            if marcacao.recusa:
                divergentes += 1
                continue
            role = marcacao.role
            changed += 1
            audit(
                "payment",
                "event_role",
                role.id,
                role.talent.full_name if role.talent else "—",
                f"Bulk: {marcacao.anterior} → {action} | {role.character_name}"
                f"{_detalhe_do_desconto(marcacao, action)} (API)",
            )
        if divergentes:
            skipped.append(
                f"{divergentes} cachê(s) com desconto de material alterado — recarregue a Planilha"
            )
        if cobertas:
            skipped.append(
                f"{cobertas} cachê(s) de valor fechado — recarregue a Planilha e marque a pessoa"
            )

        from app.financeiro import valor_fechado_ops as fechado_ops

        for item in fechados:
            # A recusa desfaz o próprio item (savepoint do núcleo) e o lote segue com os outros.
            try:
                _marcar_valor_fechado(item, _to_int(item.get("id")), action, "Bulk")
            except fechado_ops.ValorFechadoErro as erro:
                skipped.append(f"Valor fechado: {erro.mensagem}")
                continue
            changed += 1

        for sid in s_ids:
            sp = SalaryPayment.query.get(sid)
            if sp:
                old = sp.payment_status
                sp.payment_status = action
                if action == "pago":
                    sp.paid_at = date.today()
                changed += 1
                audit(
                    "payment",
                    "salary_payment",
                    sp.id,
                    sp.user.name if sp.user else "—",
                    f"Bulk salário: {old} → {action} (API)",
                )
        for gid in g_ids:
            exp = SpecialExpense.query.get(gid)
            if exp:
                old = exp.payment_status
                exp.payment_status = action
                changed += 1
                audit(
                    "payment",
                    "special_expense",
                    exp.id,
                    exp.payee_name,
                    f"Bulk desembolso gasto: {old} → {action} | {exp.description} (API)",
                )
        for pid in p_ids:
            parcela = db.session.get(GastoParcela, pid)
            if parcela:
                anterior = parcela_ops.marcar_situacao(parcela, action)
                _auditar_parcela(parcela, anterior, "Bulk desembolso")
                changed += 1
        for cid in commission_ids:
            if _bulk_set_commission_period(cid, action):
                changed += 1
        aguardando = 0
        for did in d_ids:
            dif = db.session.get(DiferencaDeCache, did)
            if dif is None:
                continue
            try:
                anterior = dif_ops.marcar_situacao(dif, action)
            except (dif_ops.AguardandoAprovacao, dif_ops.OutraEmAberto):
                aguardando += 1
                continue
            audit(
                "payment",
                "diferenca_de_cache",
                dif.id,
                dif.talento_nome or "—",
                f"Bulk diferença de cachê: {anterior} → {action} | {dif.personagem} (API)",
            )
            changed += 1
        if aguardando:
            skipped.append(f"{aguardando} diferença(s) de cachê aguardando aprovação")
        for rec_id in rec_ids:
            entry = db.session.get(RecurringExpenseEntry, rec_id)
            if entry is not None and entry.status in ("a_pagar", "no_banco", "pago"):
                _marcar_recorrente(entry, action, "Bulk conta recorrente")
                changed += 1
        from app.calendar.cancel_ops import CancelValidationError, marcar_status_do_bv

        bv_recusados = 0
        for bv in bv_itens:
            # Mesma função da linha (R9 da 306): trava o evento e confere o valor. A recusa vem
            # antes de qualquer escrita, então pular o item não deixa nada pela metade.
            try:
                marcar_status_do_bv(_to_int(bv.get("id")), action, bv.get("valor_esperado"), current_user.name)
            except CancelValidationError:
                bv_recusados += 1
                continue
            changed += 1
        if bv_recusados:
            skipped.append(f"{bv_recusados} BV(s) mudaram desde que a Planilha abriu — recarregue e confira")
        db.session.commit()
    else:
        return json_error("Ação inválida", 400)

    return jsonify({"changed": changed, "skipped": skipped})


@api_bp.route("/financeiro/comissoes/pagar-mes", methods=["POST"])
@api_login_required
def api_comissoes_pagar_mes() -> Any:
    """Liquidação em lote atômica de um vendedor/mês (feature 187).

    Gate de RBAC no servidor: exige Financeiro/Superadmin — um vendedor comum recebe 403 mesmo
    tentando liquidar o próprio `seller_id`, nunca só ocultado no cliente. Regra de negócio
    (transação atômica, idempotência) mora inteira em `comissoes_ops.pay_seller_month`.
    """
    denied = _require_financeiro()
    if denied:
        return denied

    from app.financeiro import comissoes_ops

    body = request.get_json(silent=True) or {}
    seller_id = body.get("seller_id")
    month = body.get("month")

    try:
        seller_id = int(seller_id)
    except (TypeError, ValueError):
        return json_error("Vendedor inválido", 400, {"seller_id": "Obrigatório"})

    try:
        result = comissoes_ops.pay_seller_month(seller_id, month, current_user)
    except comissoes_ops.InvalidMonthError:
        return json_error("Mês inválido", 400, {"month": "Use o formato AAAA-MM"})
    except comissoes_ops.SellerNotFoundError:
        return json_error("Vendedor não encontrado", 404)

    return jsonify(result.to_dict())


@api_bp.route("/financeiro/pagamentos/salary/<int:sp_id>/advance", methods=["POST"])
@api_login_required
def api_salary_advance(sp_id: int) -> Any:
    """Registra um adiantamento de salário (feature 160).

    Reaproveita a mesma validação de `salary_advance` (`app/financeiro/routes.py:1288`).
    """
    denied = _require_financeiro()
    if denied:
        return denied

    from app.money import parse_brl
    from app.utils import audit

    sp = SalaryPayment.query.get(sp_id)
    if not sp:
        return json_error("Lançamento de salário não encontrado", 404)

    adv = parse_brl(request.form.get("amount", ""))
    adv = adv if adv is not None else Decimal("0")
    if adv <= 0:
        return json_error(
            "Informe um valor de adiantamento maior que zero.", 400, {"amount": "Obrigatório"}
        )
    if (sp.advance_total + adv) > (sp.amount or Decimal("0")):
        return json_error(
            "A soma dos adiantamentos não pode ser maior que o salário.",
            400,
            {"amount": "Excede o salário"},
        )

    try:
        adv_date = date.fromisoformat(request.form.get("advance_date", "").strip())
    except ValueError:
        from zoneinfo import ZoneInfo

        adv_date = datetime.now(ZoneInfo("America/Sao_Paulo")).date()

    proof = request.files.get("advance_proof")
    if not (proof and proof.filename):
        return json_error(
            "Insira o comprovante do adiantamento.", 400, {"advance_proof": "Obrigatório"}
        )

    # Allowlist antes de gravar: o comprovante sai por `/uploads`, no mesmo origin das SPAs.
    if not is_allowed_extension(proof.filename, ALLOWED_DOCUMENT_EXTENSIONS):
        return json_error(
            "Envie o comprovante em PDF ou imagem (JPG, PNG, WEBP).",
            400,
            {"advance_proof": "Formato não permitido"},
        )

    proof.stream.seek(0, 2)
    size = proof.stream.tell()
    proof.stream.seek(0)
    if size > 10 * 1024 * 1024:
        return json_error(
            "Comprovante acima de 10 MB.", 400, {"advance_proof": "Arquivo grande demais"}
        )

    advance = SalaryAdvance(salary_payment_id=sp.id, amount=adv, advance_date=adv_date)
    db.session.add(advance)
    db.session.flush()
    # `advance.proof` recebe o RETORNO de `save_file`, nunca uma string montada: quando a
    # imagem é convertida (HEIC → JPG) a extensão muda, e o caminho remontado à mão
    # apontaria para um arquivo que não existe.
    fname = f"adv_{sp.id}_{advance.id}_{secure_filename(proof.filename)}"
    try:
        advance.proof = save_file(proof, "payments", fname)
    except ImagemNaoConvertida:
        db.session.rollback()
        return json_error(
            "Não foi possível ler este comprovante. Envie em PDF, JPG ou PNG.",
            400,
            {"advance_proof": "Arquivo ilegível"},
        )

    audit(
        "payment",
        "salary_payment",
        sp.id,
        sp.user.name if sp.user else "—",
        f"Adiantamento de salário adicionado: R$ {adv} (API)",
    )
    db.session.commit()
    return jsonify(
        {
            "id": advance.id,
            "amount": float(advance.amount or 0),
            "date": advance.advance_date.isoformat() if advance.advance_date else None,
            "proof": advance.proof or "",
        }
    )


@api_bp.route("/financeiro/pagamentos/salary/advance/<int:adv_id>/delete", methods=["POST"])
@api_login_required
def api_salary_advance_delete(adv_id: int) -> Any:
    """Remove um adiantamento de salário (feature 160).

    Reaproveita a mesma lógica de `salary_advance_delete` (`app/financeiro/routes.py:1351`).
    """
    denied = _require_financeiro()
    if denied:
        return denied

    advance = SalaryAdvance.query.get(adv_id)
    if not advance:
        return json_error("Adiantamento não encontrado", 404)

    from app.utils import audit

    sp = advance.payment
    if advance.proof and advance.proof.startswith("/uploads/payments/"):
        try:
            os.remove(
                os.path.join(current_app.config["UPLOAD_PAYMENTS"], os.path.basename(advance.proof))
            )
        except OSError:
            pass

    valor = advance.amount
    db.session.delete(advance)
    audit(
        "payment",
        "salary_payment",
        sp.id if sp else 0,
        sp.user.name if sp and sp.user else "—",
        f"Adiantamento removido: R$ {valor} (API)",
    )
    db.session.commit()
    return "", 204


@api_bp.route("/financeiro/alteracoes-de-cache/<int:alteracao_id>/conferido", methods=["POST"])
@api_login_required
def api_conferir_alteracao_de_cache(alteracao_id: int) -> Any:
    """Marca como conferida uma alteração de cachê depois do banco (feature 368).

    RBAC: só Superadmin (decisão do dono, 01/12/2026) — o Financeiro vê a marca, quem confere o
    acerto é o Superadmin. Conferir não muda valor nem situação da vaga.
    """
    if not _has_role(RoleName.SUPERADMIN):
        return json_error("Só o Superadmin confere alterações de pagamento", 403)

    from app.financeiro import alteracao_cache_ops

    try:
        alteracao = alteracao_cache_ops.conferir(alteracao_id, user_id=current_user.id)
    except alteracao_cache_ops.AlteracaoJaConferida:
        db.session.rollback()
        return json_error("Esta alteração já foi conferida", 409, code="ja_conferida")
    if alteracao is None:
        return json_error("Alteração não encontrada", 404)
    db.session.commit()
    return jsonify({
        "id": alteracao.id,
        "conferido_em": alteracao.conferido_em.isoformat() if alteracao.conferido_em else None,
        "conferido_por_nome": current_user.name,
    })


@api_bp.route("/financeiro/pagamentos/export")
@api_login_required
def api_export_pagamentos() -> Any:
    """Exporta CSV dos cachês do mês (feature 160).

    Reaproveita a mesma consulta/colunas de `export_pagamentos`
    (`app/financeiro/routes.py:1501`). Única rota desta fatia fora do envelope JSON padrão. No
    mês atual, os cachês em aberto de meses anteriores vêm antes, com a data deles (correção 331).
    """
    denied = _require_financeiro()
    if denied:
        return denied

    from app.constants import now_sp
    from app.financeiro import valor_fechado_ops
    from app.financeiro.atrasados_ops import caches_em_aberto_anteriores
    from app.financeiro.routes import _STATUS_LABELS, _pagamentos_query

    valor_fechado_ops.ressincronizar()
    today = now_sp().date()
    month = request.args.get("month", today.strftime("%Y-%m"))
    roles = _pagamentos_query(month)
    if month == today.strftime("%Y-%m"):
        roles = caches_em_aberto_anteriores(today.replace(day=1)) + roles

    # Feature 399: "Valor" é o que se paga (líquido do desconto de material); o desconto vai numa
    # coluna nova, no fim, para a planilha de quem já importa este arquivo não mudar de ordem.
    from app.financeiro import cobranca_material_ops as cobranca_ops

    descontos = cobranca_ops.descontos_das_vagas([r.id for r in roles])

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(
        ["Data", "Evento", "Função", "Nome", "Valor", "Pix", "Situação", "Desconto de material"]
    )

    def _a_pagar(r: EventRole) -> tuple[Decimal | None, Decimal | None]:
        # 383: com o cachê alterado depois do banco, o item da vaga é o que foi lançado.
        valor = r.cache_lancado if r.cache_lancado is not None else r.cache_value
        desconto = descontos[r.id].valor if r.id in descontos else None
        if desconto and valor is not None:
            valor = max(Decimal("0.00"), Decimal(valor).quantize(Decimal("0.01")) - desconto)
        return valor, desconto

    # Feature 401: um valor fechado é uma linha só, na primeira vaga da pessoa.
    fechados = valor_fechado_ops.linhas_do_csv(roles, now_sp())
    por_id = {r.id: r for r in roles}
    escritos: set[int] = set()
    for r in roles:
        valor, desconto = _a_pagar(r)
        quando, evento, funcao = r.event.start_at, r.event.title, r.character_name
        fechado = fechados.get(r.valor_fechado_pessoa_id)
        if fechado is not None:
            if r.valor_fechado_pessoa_id in escritos:
                continue
            escritos.add(r.valor_fechado_pessoa_id)
            pares = [_a_pagar(por_id[i]) for i in fechado.role_ids]
            valor = sum((v for v, _d in pares if v), Decimal("0.00"))
            desconto = sum((d for _v, d in pares if d), Decimal("0.00")) or None
            quando, evento, funcao = fechado.data, fechado.pacote, fechado.descricao
        writer.writerow(
            [
                quando.strftime("%d/%m/%Y") if quando else "",
                evento,
                funcao,
                r.talent.full_name if r.talent else "",
                valor if (valor or desconto) else "",
                r.talent.pix_key if r.talent else "",
                _STATUS_LABELS.get(r.payment_status, r.payment_status),
                desconto or "",
            ]
        )
    # 383: as diferenças de cachê do mês (e as em aberto dos anteriores, no mês atual).
    from app.financeiro import diferenca_cache_ops as dif_ops

    inicio = date.fromisoformat(f"{month}-01")
    fim = date(inicio.year + (inicio.month == 12), inicio.month % 12 + 1, 1)
    difs = dif_ops.diferencas_entre(inicio, fim)
    if month == today.strftime("%Y-%m"):
        from app.constants import PLANILHA_ATRASADOS_DESDE

        difs = dif_ops.diferencas_entre(PLANILHA_ATRASADOS_DESDE, inicio, ("nao_pago", "no_banco")) + difs
    for item in dif_ops.itens_da_planilha(difs, today, now_sp()):
        writer.writerow(
            [
                item["date"].strftime("%d/%m/%Y") if item["date"] != date.min else "",
                item["event_title"],
                item["sublabel"],
                item["person_name"],
                item["amount"],
                item["pix_key"],
                "Aguardando aprovação"
                if item["status"] == dif_ops.STATUS_AGUARDANDO
                else _STATUS_LABELS.get(item["status"], item["status"]),
                "",
            ]
        )

    resp = make_response(output.getvalue())
    resp.headers["Content-Type"] = "text/csv; charset=utf-8"
    resp.headers["Content-Disposition"] = f"attachment; filename=pagamentos_{month}.csv"
    return resp
