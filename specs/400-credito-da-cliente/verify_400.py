"""Verificação da feature 400 — crédito da cliente. Cenários na `spec.md`, seção "Verificação".

Escrito antes do núcleo (Princípio VIII). O harness é o da 306, importado, como na 315: dublê do
Google, disjuntor de rede, e-mail falso, usuários e eventos descartáveis nos meses isolados.

Rodar contra o espelho (`.local-db-url`), com FLASK_ENV=development e MANTO_SEM_THREADS=1::

    python specs/400-credito-da-cliente/verify_400.py [--so 1,5]

Saída: 0 = tudo OK; 1 = algum cenário falhou; 2 = ambiente impróprio.
"""

from __future__ import annotations

import argparse
import json
import sys
import threading
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "306-dinheiro-do-cancelamento"))

import verify_306 as v6  # noqa: E402 — sobe o app, o dublê, o disjuntor e o e-mail falso
from sqlalchemy import text  # noqa: E402

from app import db  # noqa: E402

app = v6.app
estado = v6.estado
_garante = v6._garante
_no_banco = v6._no_banco
_sql = v6._no_banco_escrever
_cliente = v6._cliente
_erro = v6._erro
_codigo = v6._codigo
D = Decimal
NOME = f"{v6.PREFIX}Cliente"
PIX = v6.PIX


def _igual(obtido, esperado, msg: str) -> None:
    """Igualdade comum (dinheiro já vem em `Decimal`, que compara pelo valor)."""
    _garante(obtido == esperado, f"{msg}: esperado {esperado}, veio {obtido}")


# ── ajudantes ─────────────────────────────────────────────────────────────────────────────────
def _festa(rotulo: str, *, venda: float = 1000, pago: float = 1000, dona: int | None = None, **kw) -> tuple[int, int]:
    """Um evento com venda, recebido e cliente ligada. Devolve (evento, cliente)."""
    ev = v6._evento(f"400 {rotulo}", venda=venda, **kw)
    if pago:
        v6._comprovante(ev, pago)
    dona = dona or v6._cliente_descartavel(f"400 {rotulo}")
    _sql("UPDATE calendar_events SET client_id = :c WHERE id = :i", c=dona, i=ev)
    return ev, dona


def _cancelar(ev: int, credito: float | None, pix: float = 0, *, apelido: str = "sa", **extra):
    corpo = v6._corpo_cancelar("parte", pix) if pix else v6._corpo_cancelar("nada", None, nome=None, pix=None)
    if credito is not None:
        corpo["credito"] = {"valor": credito}
    corpo.update(extra)
    return v6._cancelar(ev, corpo, apelido=apelido)


def _cancelar_ok(ev: int, credito: float | None, pix: float = 0, **extra) -> dict:
    r = _cancelar(ev, credito, pix, **extra)
    _garante(r.status_code == 200, f"cancelar {ev} → {r.status_code} {r.get_data(as_text=True)[:400]}")
    v6._esperar_threads()
    return r.get_json()


def _corpo_reducao(nova: float, credito: float = 0, pix: float = 0, **extra) -> dict:
    corpo = {"venda_nova": nova, "motivo": "Menos personagens (verify 400)"}
    if credito:
        corpo["credito"] = {"valor": credito}
    if pix:
        corpo["devolucao"] = {"valor": pix, "nome": NOME, "pix": PIX}
    corpo.update(extra)
    return corpo


def _reduzir(ev: int, *a, apelido: str = "sa", **kw):
    return _cliente(apelido).post(f"/api/events/{ev}/reducao", json=_corpo_reducao(*a, **kw))


def _reduzir_ok(ev: int, *a, **kw) -> dict:
    r = _reduzir(ev, *a, **kw)
    _garante(r.status_code == 200, f"reduzir {ev} → {r.status_code} {r.get_data(as_text=True)[:400]}")
    return r.get_json()


def _usar(cred: int, ev: int, valor: float, *, apelido: str = "com"):
    return _cliente(apelido).post(f"/api/creditos/{cred}/usar", json={"event_id": ev, "valor": valor})


def _saldo(cred: int) -> Decimal:
    return D(str(_no_banco("SELECT coalesce(sum(amount),0) FROM client_credit_moves WHERE credit_id = :i", i=cred)[0][0]))


def _creditos(dona: int) -> list[tuple]:
    return _no_banco("SELECT id, amount, valid_until, kind, numero FROM client_credits WHERE client_id = :c ORDER BY id", c=dona)


def _recebido(ev: int) -> Decimal:
    return D(str(_no_banco("SELECT coalesce(sum(amount),0) FROM event_payments WHERE event_id = :i", i=ev)[0][0]))


def _venda(ev: int) -> Decimal:
    return D(str(_no_banco("SELECT sale_value FROM calendar_events WHERE id = :i", i=ev)[0][0]))


def _cobranca(ev: int) -> dict:
    return v6._detalhe("com", ev)["cobranca"]


def _credito_de(rotulo: str, valor: float = 700) -> tuple[int, int, int]:
    ev, dona = _festa(rotulo)
    cred = _cancelar_ok(ev, valor)["credito"]["id"]
    return cred, dona, ev


def _campos(r, status: int, *campos: str) -> None:
    _garante(r.status_code == status, f"esperava {status}, veio {r.status_code} {r.get_data(as_text=True)[:300]}")
    tem = set(_erro(r).get("fields") or {})
    _garante(set(campos) <= tem, f"esperava os campos {campos}, vieram {tem}")


# ── H1 — cancelar ─────────────────────────────────────────────────────────────────────────────
def c1_so_credito() -> None:
    ev, dona = _festa("c1")
    v6._sincronizar_comissao(ev)
    previa = _cliente("sa").get(f"/api/events/{ev}/impacto-exclusao?devolucao=0&credito=700").get_json()["efeito"]
    _igual(D(str(previa["retido"])), D("300"), "1: retido da prévia")
    r = _cancelar_ok(ev, 700)
    _igual(D(str(r["credito"]["saldo"])), D("700"), "1: saldo na resposta")
    resumo = v6._resumo_api(ev)
    _igual(D(str(resumo["retido"])), D("300"), "1: retido")
    _igual(D(str(resumo["credito"])), D("700"), "1: crédito no resumo")
    _igual(_recebido(ev), D("300"), "1: recebido líquido da origem")
    _igual(v6._soma_vivas(ev), D("15"), "1: comissão só do retido (5% de 300)")
    (cid, valor, validade, tipo, _n), = _creditos(dona)
    _igual((D(str(valor)), tipo), (D("700"), "cancelamento"), "1: crédito")
    hoje = v6._hoje_sp()
    _igual((validade.year, validade.month), (hoje.year + 1, hoje.month), "1: validade de 12 meses")
    _igual(_saldo(cid), D("700"), "1: extrato")
    _garante(any("crédito" in m for m, _ in v6._historico(ev)), "1: o histórico não fala do crédito")


def c2_credito_e_pix() -> None:
    ev, dona = _festa("c2")
    _cancelar_ok(ev, 500, 200)
    _igual(_saldo(_creditos(dona)[0][0]), D("500"), "2: crédito")
    _igual([D(str(d["valor"])) for d in v6._devolucoes(ev)], [D("200")], "2: devolução")
    _igual(D(str(v6._resumo_api(ev)["retido"])), D("300"), "2: retido")
    r = v6._alterar_devolucao(ev, 600)
    _garante(r.status_code == 400, f"2: devolver acima do pago − crédito → {r.status_code}")


def c3_acima() -> None:
    ev, dona = _festa("c3")
    _campos(_cancelar(ev, 900, 200), 400, "credito_valor")
    _campos(_cancelar(ev, -5), 400, "credito_valor")
    corpo = v6._corpo_cancelar("tudo", 1000)
    corpo["credito"] = {"valor": 100}
    _campos(v6._cancelar(ev, corpo), 400, "credito_valor")
    _garante(v6._cancelado_em(ev) is None and not _creditos(dona), "3: a recusa gravou")
    _igual(_recebido(ev), D("1000"), "3: o recebido mudou na recusa")


def c4_sem_cliente() -> None:
    ev = v6._evento("400 c4", venda=1000)
    v6._comprovante(ev, 1000)
    _campos(_cancelar(ev, 500), 400, "credito_cliente")
    _garante(v6._cancelado_em(ev) is None, "4: cancelou sem cliente")


def c4b_corte_de_um_dia() -> None:
    ev, dona = _festa("c4b", venda=2000, pago=2000)
    dia = v6._evento("400 c4b dia", venda=None)
    v6._agrupar(ev, dia)
    _campos(_cancelar(dia, None, venda_nova=1500), 400, "devolucao_modo")
    _cancelar_ok(dia, 500, venda_nova=1500)
    _igual(_saldo(_creditos(dona)[0][0]), D("500"), "4b: crédito do dia")
    _igual((_venda(ev), _recebido(ev)), (D("1500"), D("1500")), "4b: venda e recebido do grupo")


def c4c_pedido_com_credito() -> None:
    ev, _ = _festa("c4c")
    corpo = v6._corpo_cancelar("nada", None, nome=None, pix=None)
    corpo["credito"] = {"valor": 400}
    r = _cliente("com").post(f"/api/events/{ev}/pedido-cancelamento", json=corpo)
    _garante(r.status_code == 200, f"4c: pedir → {r.status_code} {r.get_data(as_text=True)[:300]}")
    pedido = v6._detalhe("sa", ev)["event"]["deletion_request"]
    _igual(D(str(pedido["credito"]["valor"])), D("400"), "4c: crédito combinado no pedido")


# ── H2 — reduzir ──────────────────────────────────────────────────────────────────────────────
def c5_reduzir_paga() -> None:
    ev, dona = _festa("c5", venda=10878, pago=10878, bruto=12000)
    v6._bv(ev, 1000)
    r = _reduzir_ok(ev, 8000, 2878)
    _igual(_venda(ev), D("8000"), "5: venda")
    _igual(D(str(r["credito"]["saldo"])), D("2878"), "5: crédito")
    c = _cobranca(ev)
    _garante(c["quitado"], f"5: não quitado {c}")
    _igual(_recebido(ev), D("8000"), "5: recebido líquido")
    bv = D(str(_no_banco("SELECT amount_brl FROM event_acrescimos WHERE event_id = :i", i=ev)[0][0]))
    _igual(bv, D("735.43"), "5: BV na proporção")
    cheio = D(str(_no_banco("SELECT sale_value_gross FROM calendar_events WHERE id = :i", i=ev)[0][0]))
    _igual(cheio, D("8825.15"), "5: preço cheio na proporção")
    _igual(_creditos(dona)[0][3], "reducao", "5: tipo")
    _campos(_reduzir(ev, 9000), 400, "venda_nova")
    _campos(_reduzir(ev, 7000), 400, "credito_valor")  # sobraria recebido sem destino


def c6_reduzir_parcial() -> None:
    ev, dona = _festa("c6", venda=10000, pago=5000)
    _reduzir_ok(ev, 8000)
    _garante(not _creditos(dona), "6: nasceu crédito sem sobra")
    _igual(D(str(_cobranca(ev)["outstanding"])), D("3000"), "6: falta receber")
    _campos(_reduzir(ev, 7000, 100), 400, "credito_valor")


def c7_comissao_paga() -> None:
    ev, _ = _festa("c7", venda=10000, pago=10000)
    v6._linha_comissao(ev, 500, status="pago")
    _reduzir_ok(ev, 6000, 4000)
    linhas = v6._linhas_comissao(ev)
    _igual(v6._soma_vivas(ev), D("300"), "7: soma das linhas")
    ajuste = [x for x in linhas if x["original_id"]]
    _igual([D(str(x["valor"])) for x in ajuste], [D("-200")], "7: desconto")
    _garante("Redução" in ajuste[0]["nota"], f"7: motivo {ajuste[0]['nota']}")


def c8_ja_reduzida_a_mao() -> None:
    ev, dona = _festa("c8", venda=4000, pago=10000)
    _reduzir_ok(ev, 4000, 6000)
    _igual((_venda(ev), _recebido(ev)), (D("4000"), D("4000")), "8: venda e recebido")
    _igual(_saldo(_creditos(dona)[0][0]), D("6000"), "8: crédito da sobra")
    _campos(_reduzir(ev, 4000), 400, "credito_valor")  # nada a fazer


def c8b_nao_mexe_no_elenco() -> None:
    ev = v6._evento_com_elenco("400 c8b", ["ALFA", "BETA"], tipo="CORP")
    v6._escalar(ev, estado["t"])
    dona = v6._cliente_descartavel("400 c8b")
    _sql("UPDATE calendar_events SET client_id=:c, sale_value=1000, seller_id=:s WHERE id=:i", c=dona, i=ev,
         s=estado["usuarios"]["vend"]["id"])  # fmt: skip
    v6._comprovante(ev, 1000)
    sql = "SELECT id, character_name, talent_id, cache_value FROM event_roles WHERE event_id = :i ORDER BY id"
    antes = _no_banco(sql, i=ev)
    _reduzir_ok(ev, 600, 400)
    _igual(_no_banco(sql, i=ev), antes, "8b: o elenco mudou")


def c8c_reduzir_com_pix() -> None:
    ev, dona = _festa("c8c")
    hoje = v6._hoje_sp()
    antes = v6._dre(hoje.replace(day=1), hoje)
    _reduzir_ok(ev, 600, 300, 100)
    gasto = v6._devolucoes(ev)
    _igual([D(str(g["valor"])) for g in gasto], [D("100")], "8c: devolução na Planilha")
    d = v6._detalhe("sa", ev)
    _igual(D(str(d["kpi"]["lucro"])), D("600"), "8c: lucro não desconta a devolução de novo")
    _garante(d["cobranca"]["quitado"], "8c: quitado")
    depois = v6._dre(hoje.replace(day=1), hoje)
    _igual(depois["dre"]["total"]["gastos_extras"], antes["dre"]["total"]["gastos_extras"], "8c: DRE")
    r = v6._patch_gasto(gasto[0]["id"], amount="50.00")
    _garante(r.status_code == 409, f"8c: a devolução da redução se editou em Gastos → {r.status_code}")
    _igual(_saldo(_creditos(dona)[0][0]), D("300"), "8c: crédito")


def c8d_estados() -> None:
    ev, _ = _festa("c8d")
    _cancelar_ok(ev, None)
    _garante(_reduzir(ev, 500, 500).status_code == 409, "8d: reduziu um cancelado")
    principal, _ = _festa("c8d p")
    dia = v6._evento("400 c8d dia", venda=None)
    v6._agrupar(principal, dia)
    _garante(_reduzir(dia, 500, 500).status_code == 409, "8d: reduziu um outro dia do grupo")
    outra, _ = _festa("c8d v")
    _garante(_reduzir(outra, 500, 500, venda_esperada=900).status_code == 409, "8d: venda mudou no meio")


# ── H3 — certificado ──────────────────────────────────────────────────────────────────────────
def c9_certificado() -> None:
    cred, dona, _ = _credito_de("c9")
    _sql("UPDATE clients SET cpf = '99988877766' WHERE id = :i", i=dona)
    c = _cliente("com").get(f"/api/creditos/{cred}").get_json()["certificado"]
    _igual(set(c), {"numero", "cliente", "saldo", "valor_original", "festa_em", "emitido_em", "validade", "saldo_em"},
           "9: campos do certificado")  # fmt: skip
    _garante(c["numero"].startswith("CR-") and len(c["numero"]) >= 7, f"9: número {c['numero']}")
    fone = _no_banco("SELECT phone FROM clients WHERE id = :i", i=dona)[0][0]
    cru = json.dumps(c, ensure_ascii=False)
    _garante("99988877766" not in cru and fone not in cru and "desistiu" not in cru, f"9: dado a mais {cru}")
    nova, _ = _festa("c9 nova", venda=500, pago=0, dona=dona)
    _garante(_usar(cred, nova, 200).status_code == 200, "9: usar")
    c2 = _cliente("com").get(f"/api/creditos/{cred}").get_json()["certificado"]
    _igual((c2["numero"], D(str(c2["saldo"]))), (c["numero"], D("500")), "9: mesmo número, saldo atual")


# ── H4 — usar ─────────────────────────────────────────────────────────────────────────────────
def c10_usar() -> None:
    cred, dona, _ = _credito_de("c10")
    nova, _ = _festa("c10 nova", venda=1000, pago=0, dona=dona)
    bloco = _cliente("com").get(f"/api/events/{nova}/credito").get_json()
    _igual([(x["id"], D(str(x["saldo"]))) for x in bloco["disponiveis"]], [(cred, D("700"))], "10: a tela oferece")
    _garante(_usar(cred, nova, 700).status_code == 200, "10: usar tudo")
    _igual(_saldo(cred), D("0"), "10: saldo")
    _igual(D(str(_cobranca(nova)["outstanding"])), D("300"), "10: falta pagar")
    item = v6._detalhe("com", nova)["pagamentos"]["items"][0]
    _igual(item["origem"], "credito", "10: aparece como crédito")


def c11_usar_parte_e_desfazer() -> None:
    cred, dona, _ = _credito_de("c11")
    nova, _ = _festa("c11 nova", venda=400, pago=0, dona=dona)
    _campos(_usar(cred, nova, 500), 400, "valor")
    r = _usar(cred, nova, 400)
    _garante(r.status_code == 200, f"11: usar parte → {r.status_code}")
    _garante(_cobranca(nova)["quitado"], "11: quitada")
    _igual(_saldo(cred), D("300"), "11: sobra")
    pag = _no_banco("SELECT id FROM event_payments WHERE event_id = :i", i=nova)[0][0]
    sa = _cliente("sa")
    _garante(sa.delete(f"/api/payments/{pag}").status_code == 409, "11: a rota comum excluiu o crédito")
    _garante(sa.patch(f"/api/payments/{pag}", json={"amount": 1}).status_code == 409, "11: a rota comum editou")
    uso = _cliente("com").get(f"/api/events/{nova}/credito").get_json()["usos"][0]["id"]
    _garante(_cliente("com").post(f"/api/creditos/usos/{uso}/desfazer").status_code == 200, "11: desfazer")
    _igual((_saldo(cred), _recebido(nova)), (D("700"), D("0")), "11: voltou")
    _garante(_cliente("com").post(f"/api/creditos/usos/{uso}/desfazer").status_code == 409, "11: desfez duas vezes")


def c11b_cancelar_a_festa_nova() -> None:
    cred, dona, _ = _credito_de("c11b")
    nova, _ = _festa("c11b nova", venda=1000, pago=300, dona=dona)
    _usar(cred, nova, 700)
    imp = _cliente("sa").get(f"/api/events/{nova}/impacto-exclusao").get_json()["credito"]
    _igual(D(str(imp["usado"])), D("700"), "11b: a tela sugere o crédito usado")
    _cancelar_ok(nova, 700)
    _igual(sum(_saldo(c[0]) for c in _creditos(dona)), D("700"), "11b: saldo da cliente")
    uso = _no_banco("SELECT id FROM client_credit_moves WHERE credit_id=:c AND kind='uso'", c=cred)[0][0]
    _garante(_cliente("com").post(f"/api/creditos/usos/{uso}/desfazer").status_code == 409, "11b: desfez no cancelado")


def c12_outra_cliente() -> None:
    cred, _, _ = _credito_de("c12")
    alheia, _ = _festa("c12 alheia", pago=0)
    _garante(_usar(cred, alheia, 100).status_code == 409, "12: usou na festa de outra cliente")
    _igual(_saldo(cred), D("700"), "12: saldo mudou")


def c13_dois_ao_mesmo_tempo() -> None:
    cred, dona, _ = _credito_de("c13")
    festas = [_festa(f"c13 {i}", pago=0, dona=dona)[0] for i in range(2)]
    sessoes = [_cliente("com") for _ in festas]
    porta, saidas = threading.Barrier(2), []

    def _um(i: int) -> None:
        porta.wait()
        saidas.append(sessoes[i].post(f"/api/creditos/{cred}/usar", json={"event_id": festas[i], "valor": 600}).status_code)

    fios = [threading.Thread(target=_um, args=(i,)) for i in range(2)]
    [f.start() for f in fios]
    [f.join() for f in fios]
    _igual(sorted(saidas), [200, 400], "13: os dois usos")
    _igual(_saldo(cred), D("100"), "13: saldo")


# ── H5 — acompanhar ───────────────────────────────────────────────────────────────────────────
def c14_vencido() -> None:
    cred, dona, _ = _credito_de("c14")
    _sql("UPDATE client_credits SET valid_until = :d WHERE id = :i", d=v6._hoje_sp() - timedelta(days=1), i=cred)
    nova, _ = _festa("c14 nova", pago=0, dona=dona)
    _garante(_usar(cred, nova, 100).status_code == 409, "14: usou vencido")
    novo = (v6._hoje_sp() + timedelta(days=60)).isoformat()
    r = _cliente("sa").post(f"/api/creditos/{cred}/prorrogar", json={"validade": novo})
    _garante(r.status_code == 200, f"14: prorrogar → {r.status_code}")
    _garante(_usar(cred, nova, 100).status_code == 200, "14: não usou depois de prorrogar")


def c14b_aviso() -> None:
    from app.financeiro import credito_ops

    cred, _, _ = _credito_de("c14b")
    _sql("UPDATE client_credits SET valid_until = :d WHERE id = :i", d=v6._hoje_sp() + timedelta(days=20), i=cred)
    for _ in range(2):
        with app.app_context():
            credito_ops.avisar_vencimentos()
    n = _no_banco("SELECT count(*) FROM notifications WHERE kind='credito.vencendo' AND entity_id=:i AND user_id=:u",
                  i=cred, u=estado["usuarios"]["sa"]["id"])[0][0]  # fmt: skip
    _igual(n, 1, "14b: um aviso só")


def c15_devolver_e_encerrar() -> None:
    cred, _, ev = _credito_de("c15")
    hoje = v6._hoje_sp()
    inicio = hoje.replace(day=1)
    antes = v6._dre(inicio, hoje)["dre"]["total"]
    sa = _cliente("sa")
    r = sa.post(f"/api/creditos/{cred}/devolver", json={"valor": 200, "nome": NOME, "pix": PIX, "motivo": "pediu"})
    _garante(r.status_code == 200, f"15: devolver → {r.status_code} {r.get_data(as_text=True)[:300]}")
    gasto = _no_banco("SELECT id, amount, status, event_id FROM special_expenses WHERE supplier_name = :n AND "
                      "event_id IS NULL ORDER BY id DESC", n=NOME)[0]  # fmt: skip
    _igual((D(str(gasto[1])), gasto[2]), (D("200"), "aprovado"), "15: devolução do saldo")
    meio = v6._dre(inicio, hoje)["dre"]["total"]
    _igual(meio, antes, "15: devolver o saldo mexeu na DRE")
    r = v6._patch_gasto(gasto[0], amount="50.00")
    _garante(r.status_code == 409, f"15: a devolução do saldo se editou em Gastos → {r.status_code}")
    _garante(sa.post(f"/api/creditos/{cred}/encerrar", json={}).status_code == 400, "15: encerrou sem motivo")
    r = sa.post(f"/api/creditos/{cred}/encerrar", json={"motivo": "venceu"})
    _garante(r.status_code == 200, f"15: encerrar → {r.status_code} {r.get_data(as_text=True)[:300]}")
    _igual(_saldo(cred), D("0"), "15: saldo")
    depois = v6._dre(inicio, hoje)["dre"]["total"]
    _igual(D(str(depois["receita_bruta"])) - D(str(antes["receita_bruta"])), D("500"), "15: receita do encerramento")
    _igual(D(str(depois["comissoes"])) - D(str(antes["comissoes"])), D("25"), "15: comissão na DRE")
    linha = _no_banco("SELECT amount, status, seller_id FROM commission_payments WHERE event_id=:i AND "
                      "source='credito_encerrado'", i=ev)  # fmt: skip
    _igual([(D(str(a)), s, v) for a, s, v in linha], [(D("25"), "a_pagar", estado["usuarios"]["vend"]["id"])],
           "15: linha de comissão")  # fmt: skip


def c16_papeis() -> None:
    ev, _ = _festa("c16")
    cred, _, _ = _credito_de("c16 cred")
    com, fig = _cliente("com"), _cliente("fig")
    _garante(_cancelar(ev, 500, apelido="com").status_code == 403, "16: Comercial cancelou")
    _garante(_reduzir(ev, 500, 500, apelido="com").status_code == 403, "16: Comercial reduziu")
    for rota in ("prorrogar", "devolver", "encerrar"):
        _garante(com.post(f"/api/creditos/{cred}/{rota}", json={"motivo": "x"}).status_code == 403, f"16: {rota}")
    for rota in ("/api/creditos", f"/api/creditos/{cred}", f"/api/events/{ev}/credito"):
        _garante(com.get(rota).status_code == 200, f"16: Comercial não lê {rota}")
        _garante(fig.get(rota).status_code == 403, f"16: Figurino lê {rota}")
    _garante(_usar(cred, ev, 10, apelido="fig").status_code == 403, "16: Figurino usou")


def c16b_pedido_de_reducao() -> None:
    ev, dona = _festa("c16b")
    com, sa = _cliente("com"), _cliente("sa")
    rota = f"/api/events/{ev}/reducao/pedido"
    r = com.post(rota, json=_corpo_reducao(600, 400))
    _garante(r.status_code == 200, f"16b: pedir → {r.status_code} {r.get_data(as_text=True)[:300]}")
    _igual((_venda(ev), len(_creditos(dona))), (D("1000"), 0), "16b: o pedido mudou a venda")
    _garante(com.post(rota, json=_corpo_reducao(700, 300)).status_code == 409, "16b: segundo pedido")
    _garante(com.delete(rota, json={}).status_code == 403, "16b: Comercial recusou")
    sino = "SELECT count(*) FROM notifications WHERE kind=:k AND entity_id=:i AND user_id=:u"
    uid = {k: v["id"] for k, v in estado["usuarios"].items()}
    _igual(_no_banco(sino, k="evento.pedido_reducao", i=ev, u=uid["sa"])[0][0], 1, "16b: sino do Superadmin")
    _garante(sa.delete(rota, json={"motivo": "refaça"}).status_code == 200, "16b: recusar")
    _igual(_no_banco(sino, k="evento.reducao_decidida", i=ev, u=uid["com"])[0][0], 1, "16b: resposta")
    _garante(com.post(rota, json=_corpo_reducao(700, 300)).status_code == 200, "16b: pedir de novo")
    _reduzir_ok(ev, 700, 300)
    situacoes = [x[0] for x in _no_banco("SELECT status FROM event_sale_reductions WHERE event_id=:i ORDER BY id", i=ev)]
    _igual(situacoes, ["recusado", "aprovado"], "16b: a mesma linha virou o ato")
    ev2, _ = _festa("c16b cancela")
    com.post(f"/api/events/{ev2}/reducao/pedido", json=_corpo_reducao(600, 400))
    _cancelar_ok(ev2, None)
    _igual(_no_banco("SELECT status FROM event_sale_reductions WHERE event_id=:i", i=ev2)[0][0], "recusado",
           "16b: o cancelamento fecha o pedido")  # fmt: skip


def c17_nada_conta_duas_vezes() -> None:
    """SC-002: receita das duas festas = pago − devolvido − saldo. E o relatório por conta não infla."""
    com = _cliente("fin")
    antes = com.get("/api/pix/resumo-por-conta?meses=1").get_json()
    ev, dona = _festa("c17")
    meio = com.get("/api/pix/resumo-por-conta?meses=1").get_json()
    _cancelar_ok(ev, 600, 100)
    cred = _creditos(dona)[0][0]
    nova, _ = _festa("c17 nova", venda=450, pago=0, dona=dona)
    _usar(cred, nova, 450)
    retido = D(str(v6._resumo_api(ev)["retido"]))
    _igual(retido + _recebido(nova), D("1000") - D("100") - _saldo(cred), "17: soma das festas")
    _igual(com.get("/api/pix/resumo-por-conta?meses=1").get_json(), meio, "17: relatório por conta contou o crédito")
    _garante(antes != meio, "17: o relatório não viu nem o comprovante (cenário não prova nada)")


def c17b_exclusoes() -> None:
    cred, dona, ev = _credito_de("c17b")
    _garante(_cliente("sa").delete(f"/api/clientes/{dona}").status_code == 409, "17b: excluiu ficha com crédito")
    pag = _no_banco("SELECT id FROM event_payments WHERE event_id=:i AND amount > 0", i=ev)[0][0]
    ev2, _ = _festa("c17b viva")
    _reduzir_ok(ev2, 500, 500)
    pag2 = _no_banco("SELECT id FROM event_payments WHERE event_id=:i AND amount > 0", i=ev2)[0][0]
    for p in (pag, pag2):
        r = _cliente("sa").patch(f"/api/payments/{p}", json={"amount": 100})
        _garante(r.status_code == 409, f"17b: comprovante abaixo do crédito → {r.status_code}")
    _igual(_saldo(cred), D("700"), "17b: saldo")


CENARIOS = [
    ("H1", "1", "cancelar só com crédito", c1_so_credito),
    ("H1", "2", "cancelar com crédito e PIX", c2_credito_e_pix),
    ("H1", "3", "DEVE FALHAR: crédito + PIX acima do pago; negativo; com 'tudo'", c3_acima),
    ("H1", "4", "DEVE FALHAR: evento sem cliente", c4_sem_cliente),
    ("H1", "4b", "corte de um dia com crédito", c4b_corte_de_um_dia),
    ("H1", "4c", "pedido de cancelamento com crédito combinado", c4c_pedido_com_credito),
    ("H2", "5", "reduzir venda toda paga: venda, BV, cheio, crédito", c5_reduzir_paga),
    ("H2", "6", "reduzir venda paga em parte", c6_reduzir_parcial),
    ("H2", "7", "comissão já paga vira desconto", c7_comissao_paga),
    ("H2", "8", "venda já reduzida à mão", c8_ja_reduzida_a_mao),
    ("H2", "8b", "o elenco não muda", c8b_nao_mexe_no_elenco),
    ("H2", "8c", "reduzir com PIX: lucro, DRE e trava", c8c_reduzir_com_pix),
    ("H2", "8d", "DEVE FALHAR: cancelado, outro dia, venda que mudou", c8d_estados),
    ("H3", "9", "dados do certificado", c9_certificado),
    ("H4", "10", "usar tudo", c10_usar),
    ("H4", "11", "usar parte, bloqueios e desfazer", c11_usar_parte_e_desfazer),
    ("H4", "11b", "cancelar a festa que usou crédito", c11b_cancelar_a_festa_nova),
    ("H4", "12", "DEVE FALHAR: crédito de outra cliente", c12_outra_cliente),
    ("H4", "13", "DEVE FALHAR: dois usos ao mesmo tempo", c13_dois_ao_mesmo_tempo),
    ("H5", "14", "DEVE FALHAR: vencido; prorrogar", c14_vencido),
    ("H5", "14b", "aviso de vencimento", c14b_aviso),
    ("H5", "15", "devolver e encerrar: DRE e comissão", c15_devolver_e_encerrar),
    ("H5", "16", "DEVE FALHAR: papéis", c16_papeis),
    ("H2", "16b", "pedido de redução", c16b_pedido_de_reducao),
    ("R", "17", "nada conta duas vezes", c17_nada_conta_duas_vezes),
    ("R", "17b", "DEVE FALHAR: excluir ficha; comprovante abaixo do crédito", c17b_exclusoes),
]


def limpar() -> None:
    """Os créditos do verify antes dos eventos e das clientes; o resto é o `limpar()` da 306."""
    alvo = "(SELECT id FROM client_credits WHERE client_id IN (SELECT id FROM clients WHERE name LIKE :p))"
    with app.app_context():
        for sql in (
            f"DELETE FROM notifications WHERE entity_type = 'client_credit' AND entity_id IN {alvo}",
            "DELETE FROM event_sale_reductions WHERE event_id IN (SELECT id FROM calendar_events WHERE google_event_id LIKE :g)",
            f"DELETE FROM client_credit_moves WHERE credit_id IN {alvo}",
            f"DELETE FROM client_credits WHERE id IN {alvo}",
        ):
            try:
                db.session.execute(text(sql), {k: v for k, v in {"p": f"{v6.PREFIX}%", "g": f"{v6.GID}%"}.items() if f":{k}" in sql})
                db.session.commit()
            except Exception:  # noqa: BLE001 — antes da migration as tabelas não existem
                db.session.rollback()
    v6.limpar()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--so", default=None)
    args = parser.parse_args()
    if args.so:
        v6.OPCOES["so"] = {s.strip() for s in args.so.split(",") if s.strip()}
    v6.guarda_de_ambiente()
    print("\n── verify 400 ──")
    try:
        limpar()
        v6.preparar()
        for bloco, num, nome, fn in CENARIOS:
            v6.cenario(bloco, num, nome, fn)
    finally:
        try:
            limpar()
            sobras = v6._sobras_do_verify()
            _garante(not sobras, f"a limpeza deixou: {sobras}")
            _garante(not v6.rede_bloqueada, f"conexões externas tentadas: {v6.rede_bloqueada}")
            v6.resultados.append(("L", "18 · limpeza", "OK", ""))
            print("  OK         18 · limpeza e nenhuma rede")
        except Exception as exc:  # noqa: BLE001
            v6.resultados.append(("L", "18 · limpeza", "FALHA", str(exc)))
            print(f"  FALHA      18 · limpeza: {exc}")
    oks = sum(1 for r in v6.resultados if r[2] == "OK")
    print(f"\n{oks}/{len(v6.resultados)} cenários OK")
    _ = date
    return 0 if oks == len(v6.resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
