"""Verificação da feature 401 — valor fechado de cachê por pessoa. Cenários em `spec.md` e `contracts/api.md`.

Escrito antes do núcleo (Princípio VIII). O harness é o da 306, importado, como na 400: dublê do Google,
disjuntor de rede, e-mail falso, usuários e eventos descartáveis nos meses isolados (2047 em diante). As
vagas nascem do caminho real (`sync_events` no dublê), nunca com `character_name` inventado em evento vivo.

Rodar contra o espelho (`.local-db-url`), com FLASK_ENV=development e MANTO_SEM_THREADS=1::

    python specs/401-valor-fechado-de-cache/verify_401.py [--so 1,5]

Saída: 0 = tudo OK; 1 = algum cenário falhou; 2 = ambiente impróprio.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "306-dinheiro-do-cancelamento"))

import verify_306 as v6  # noqa: E402 — sobe o app, o dublê, o disjuntor e o e-mail falso
from sqlalchemy import text  # noqa: E402

from app import db  # noqa: E402

app = v6.app
_garante = v6._garante
_no_banco = v6._no_banco
_sql = v6._no_banco_escrever
_cliente = v6._cliente
_erro = v6._erro
_codigo = v6._codigo
D = Decimal
BASE = "/api/financeiro/valores-fechados"
NOME = "V401 Natal"


def _igual(obtido, esperado, msg: str) -> None:
    _garante(obtido == esperado, f"{msg}: esperado {esperado}, veio {obtido}")


def _ok(r, status: int = 200) -> dict:
    _garante(
        r.status_code == status,
        f"esperava {status}, veio {r.status_code} {r.get_data(as_text=True)[:400]}",
    )
    return r.get_json()


def _recusa(r, status: int, codigo: str | None = None, *campos: str) -> None:
    corpo = r.get_data(as_text=True)[:300]
    _garante(r.status_code == status, f"esperava {status}, veio {r.status_code} {corpo}")
    if codigo:
        _garante(
            codigo in (_codigo(r), _erro(r).get("code")), f"esperava o código {codigo}: {corpo}"
        )
    tem = set(_erro(r).get("fields") or {})
    _garante(set(campos) <= tem, f"esperava os campos {campos}, vieram {tem}")


# ── ajudantes ─────────────────────────────────────────────────────────────────────────────────
_n = [0]


def _pessoa(pix: str | None = v6.PIX) -> int:
    _n[0] += 1
    return v6._talento(f"p401_{_n[0]}", pix=pix)


def _dias(n: int) -> list[datetime]:
    """`n` dias seguidos do mesmo mês isolado, às 19h."""
    base = v6._data_isolada_no_mes(dias=n + 3, folga=n + 2)
    return [base + timedelta(days=i) for i in range(n)]


def _evento(personagens: list[str], inicio: datetime, *caps: float | None) -> tuple[int, list[int]]:
    """Evento pelo sync, com as vagas vazias. Devolve (evento, ids das vagas na ordem do título)."""
    ev = v6._evento_com_elenco("401", personagens, inicio=inicio, tipo="R&I")
    ids = [
        r[0]
        for r in _no_banco(
            "SELECT id FROM event_roles WHERE event_id = :e AND role_type <> 'extra' ORDER BY id",
            e=ev,
        )
    ]
    _igual(len(ids), len(personagens), "vagas do evento")
    for rid, cap in zip(ids, caps, strict=False):
        _sql("UPDATE event_roles SET cache_cap = :c WHERE id = :i", c=cap, i=rid)
    return ev, ids


def _vaga(rid: int):
    linhas = _no_banco(
        "SELECT id, talent_id, cache_value, payment_status, valor_fechado_pessoa_id AS pessoa, "
        "valor_fechado_origem AS origem, invite_status, cache_lancado, teto_autorizado, event_id, "
        "role_type, character_name FROM event_roles WHERE id = :i",
        i=rid,
    )
    return linhas[0] if linhas else None


def _caches(*ids: int) -> list[Decimal | None]:
    return [_vaga(i).cache_value for i in ids]


def _pacote(inicio: date, fim: date, **extra) -> dict:
    corpo = {"nome": NOME, "inicio": inicio.isoformat(), "fim": fim.isoformat(), **extra}
    return _ok(_cliente("sa").post(BASE, json=corpo), 201)


def _incluir(pac: int, talento: int, valor: float, vagas: list, *, apelido: str = "sa", **extra):
    corpo = {
        "talent_id": talento,
        "valor": valor,
        "vagas": [{"role_id": v} if isinstance(v, int) else v for v in vagas],
        **extra,
    }
    return _cliente(apelido).post(f"{BASE}/{pac}/pessoas", json=corpo)


def _incluir_ok(pac: int, talento: int, valor: float, vagas: list, **extra) -> dict:
    det = _ok(_incluir(pac, talento, valor, vagas, **extra), 201)
    return next(p for p in det["pessoas"] if p["talent_id"] == talento)


def _alterar(pac: int, pid: int, *, apelido: str = "sa", **corpo):
    if "vagas" in corpo:
        corpo["vagas"] = [{"role_id": v} if isinstance(v, int) else v for v in corpo["vagas"]]
    return _cliente(apelido).patch(f"{BASE}/{pac}/pessoas/{pid}", json=corpo)


def _detalhe(pac: int, apelido: str = "sa") -> dict:
    return _ok(_cliente(apelido).get(f"{BASE}/{pac}"))


def _na_tela(pac: int, pid: int) -> dict:
    return next(p for p in _detalhe(pac)["pessoas"] if p["id"] == pid)


def _planilha(mes: str) -> dict:
    return _ok(_cliente("fin").get(f"/api/financeiro/pagamentos?month={mes}"))


def _item(mes: str, pid: int) -> dict | None:
    achados = [
        i for i in _planilha(mes)["items"] if i["type"] == "valor_fechado" and i["id"] == pid
    ]
    _garante(len(achados) <= 1, f"{len(achados)} itens da mesma pessoa")
    return achados[0] if achados else None


def _marcar(pid: int, status: str, *, apelido: str = "fin", **extra):
    corpo = {"item_type": "valor_fechado", "item_id": pid, "status": status, **extra}
    return _cliente(apelido).post("/api/financeiro/pagamentos/set-status", json=corpo)


def _escalar_pelo_card(rid: int, talento: int | None, cache=None, *, apelido: str = "cast"):
    corpo: dict = {"talent_id": talento}
    if cache is not None:
        corpo["cache_value"] = cache
    return _cliente(apelido).post(f"/api/roles/{rid}/assign", json=corpo)


def _acha_vaga(dados, rid: int) -> dict:
    """A vaga dentro do detalhe do evento, esteja em que bloco estiver."""
    if isinstance(dados, dict):
        if rid in (dados.get("id"), dados.get("role_id")) and "valor_fechado" in dados:
            return dados
        dados = list(dados.values())
    for x in dados if isinstance(dados, list) else []:
        achada = _acha_vaga(x, rid) if isinstance(x, dict | list) else {}
        if achada:
            return achada
    return {}


def _dupla(valor: float = 1000, caps: tuple = (300, 500), **extra):
    """Pacote de dois dias com uma pessoa em duas casas. Devolve (pacote, pessoa, vagas, eventos, dias)."""
    dias = _dias(2)
    e1, (r1,) = _evento(["NOEL"], dias[0], caps[0])
    e2, (r2,) = _evento(["NOEL"], dias[1], caps[1])
    pac = _pacote(dias[0].date(), dias[1].date(), **extra)["id"]
    talento = _pessoa()
    pes = _incluir_ok(pac, talento, valor, [r1, r2])
    return pac, pes, [r1, r2], [e1, e2], dias, talento


# ── cenários ──────────────────────────────────────────────────────────────────────────────────
def c1_criar() -> None:
    d = _dias(1)[0].date()
    det = _pacote(d, d + timedelta(days=1))
    _igual((det["nome"], det["inicio"], det["pessoas"]), (NOME, d.isoformat(), []), "pacote novo")
    _igual(len(_no_banco("SELECT 1 FROM valores_fechados WHERE id = :i", i=det["id"])), 1, "gravou")
    sa = _cliente("sa")
    _recusa(
        sa.post(BASE, json={"nome": " ", "inicio": d.isoformat(), "fim": d.isoformat()}),
        400,
        None,
        "nome",
    )
    _recusa(
        sa.post(BASE, json={"nome": "x", "inicio": d.isoformat(), "fim": "2020-01-01"}),
        400,
        None,
        "fim",
    )
    _recusa(
        sa.post(BASE, json={"nome": "x", "inicio": "abc", "fim": d.isoformat()}),
        400,
        None,
        "inicio",
    )
    r = sa.patch(
        f"{BASE}/{det['id']}",
        json={"nome": "V401 outro", "inicio": d.isoformat(), "fim": d.isoformat()},
    )
    _igual(_ok(r)["nome"], "V401 outro", "renomeou")
    lista = _ok(sa.get(BASE))
    _garante(lista["pode_editar"] is True, "Superadmin edita")
    _garante(any(p["id"] == det["id"] for p in lista["pacotes"]), "está na lista")


def c2_papeis() -> None:
    pac, pes, vagas, *_ = _dupla()
    corpo = {"nome": "x", "inicio": "2047-01-01", "fim": "2047-01-02"}
    for ap in ("cast", "fin", "com", "fig"):
        c = _cliente(ap)
        _recusa(c.post(BASE, json=corpo), 403)
        _recusa(c.patch(f"{BASE}/{pac}", json=corpo), 403)
        _recusa(c.delete(f"{BASE}/{pac}"), 403)
        _recusa(_incluir(pac, v6.estado["t"], 10, [], apelido=ap), 403)
        _recusa(_alterar(pac, pes["id"], valor=1, apelido=ap), 403)
        _recusa(c.delete(f"{BASE}/{pac}/pessoas/{pes['id']}"), 403)
    for ap in ("com", "fig"):
        _recusa(_cliente(ap).get(BASE), 403)
        _recusa(_cliente(ap).get(f"{BASE}/{pac}"), 403)
    _recusa(_marcar(pes["id"], "pago", apelido="cast"), 403)
    for ap in ("cast", "fin"):
        det = _detalhe(pac, ap)
        _garante(det["pode_editar"] is False, f"{ap} não edita")
        _garante(
            "venda" not in det["resumo"] and "tabela" not in det["resumo"],
            f"{ap} viu venda ou tabela",
        )
        _garante(
            all(v.get("limite") is None for p in det["pessoas"] for v in p["vagas"]),
            f"{ap} viu o limite",
        )
    _garante("venda" in _detalhe(pac)["resumo"], "o Superadmin vê a venda")
    _igual(_caches(*vagas), [D("375"), D("625")], "nada mudou")


def c3_divisao() -> None:
    dias = _dias(3)
    e1, (a, a2) = _evento(["NOEL", "DUENDE"], dias[0], 300, 900)
    _e2, (b,) = _evento(["NOEL"], dias[1], 500)
    _e3, (c,) = _evento(["NOEL"], dias[2], 200)
    talento = _pessoa()
    # A vaga `b` já era da pessoa, com cachê digitado: o pacote substitui.
    _ok(_escalar_pelo_card(b, talento, 111))
    v6._esperar_threads()
    v6._emails.clear()
    pac = _pacote(dias[0].date(), dias[2].date())["id"]
    pes = _incluir_ok(pac, talento, 1000.01, [a, b, c], observacao="com transporte")
    _igual(
        _caches(a, b, c), [D("300.00"), D("500.00"), D("200.01")], "proporcional, sobra na última"
    )
    _igual([_vaga(x).talent_id for x in (a, b, c)], [talento] * 3, "escalou nas vazias")
    _igual([_vaga(x).origem for x in (a, b, c)], ["escalada", None, "escalada"], "origem")
    _igual(
        [_vaga(x).teto_autorizado for x in (a, b, c)], [None] * 3, "a parte não vira limite da vaga"
    )
    _igual(
        (pes["soma"], pes["valor"], pes["observacao"]),
        (1000.01, 1000.01, "com transporte"),
        "na tela",
    )
    _igual(_vaga(a2).talent_id, None, "a vaga não marcada segue vazia")
    v6._esperar_threads()
    _igual(len(v6._emails), 2, "convites só das duas vagas novas, evento futuro")
    logs = [r[0] for r in _no_banco("SELECT message FROM event_logs WHERE event_id = :e", e=e1)]
    _garante(any(NOME in m for m in logs), f"sem histórico no evento: {logs}")


def c4_sem_limite_e_centavos() -> None:
    dias = _dias(3)
    vagas = [_evento(["NOEL"], d)[1][0] for d in dias]
    pac = _pacote(dias[0].date(), dias[2].date())["id"]
    _incluir_ok(pac, _pessoa(), 100, vagas)
    _igual(_caches(*vagas), [D("33.33"), D("33.33"), D("33.34")], "partes iguais")
    dias = _dias(3)
    vagas = [_evento(["NOEL"], d, cap)[1][0] for d, cap in zip(dias, (100, 300, None), strict=True)]
    pac = _pacote(dias[0].date(), dias[2].date())["id"]
    _incluir_ok(pac, _pessoa(), 600, vagas)
    _igual(_caches(*vagas), [D("100"), D("300"), D("200")], "sem limite pesa a média das outras")


def c5_apoio_e_desmarcar() -> None:
    dias = _dias(2)
    e1, (a,) = _evento(["NOEL"], dias[0], 500)
    e2, (b,) = _evento(["NOEL"], dias[1], 500)
    talento = _pessoa()
    _ok(_escalar_pelo_card(b, talento, 90))
    pac = _pacote(dias[0].date(), dias[1].date())["id"]
    pes = _incluir_ok(pac, talento, 900, [a, b, {"event_id": e1, "funcao": "Motorista"}])
    _igual(len(pes["vagas"]), 3, "três vagas")
    nova = next(v for v in pes["vagas"] if v["criada"])
    linha = _vaga(nova["role_id"])
    _igual(
        (linha.event_id, linha.role_type, linha.character_name, linha.origem),
        (e1, "extra", "Motorista", "criada"),
        "vaga de apoio",
    )
    _igual(sum(_caches(a, b, nova["role_id"])), D("900"), "soma")
    # Fica só a vaga que já era dela.
    _ok(_alterar(pac, pes["id"], vagas=[b]))
    _igual(_vaga(nova["role_id"]), None, "a vaga criada pelo pacote sai")
    _igual(
        (_vaga(a).talent_id, _vaga(a).cache_value, _vaga(a).pessoa),
        (None, None, None),
        "a preenchida volta a vazia",
    )
    _igual(_vaga(b).cache_value, D("900"), "tudo na que ficou")
    _ok(_alterar(pac, pes["id"], vagas=[a]))
    _igual(
        (_vaga(b).talent_id, _vaga(b).cache_value, _vaga(b).pessoa),
        (talento, None, None),
        "a que era dela fica, sem cachê",
    )
    _recusa(_alterar(pac, pes["id"], vagas=[]), 400, None, "vagas")
    _recusa(_alterar(pac, pes["id"], vagas=[{"event_id": e2, "funcao": " "}]), 400, None, "vagas")


def c6_recusas() -> None:
    pac, pes, (a, b), (e1, _e2), dias, talento = _dupla()
    outro = _pessoa()
    _e, (livre, ocupada, paga) = _evento(["NOEL", "DUENDE", "RENA"], dias[0], 300, 300, 300)
    _ok(_escalar_pelo_card(ocupada, _pessoa(), 100))
    _ok(_escalar_pelo_card(paga, outro, 100))
    _sql("UPDATE event_roles SET payment_status = 'pago' WHERE id = :i", i=paga)
    _recusa(_incluir(pac, outro, 500, [ocupada]), 409, "vaga_ocupada")
    _recusa(_incluir(pac, outro, 500, [a]), 409, "vaga_ocupada")
    _recusa(_incluir(pac, outro, 500, [livre, paga]), 409, "no_banco")
    _igual(_vaga(livre).talent_id, None, "recusa não deixa nada pela metade")
    _recusa(_incluir(pac, talento, 500, [livre]), 409, "ja_no_pacote")
    _recusa(_incluir(pac, outro, 0, [livre]), 400, None, "valor")
    _recusa(_incluir(pac, outro, 500, []), 400, None, "vagas")
    _recusa(_incluir(pac, 999999999, 500, [livre]), 400, None, "talent_id")
    pendente = _pessoa()
    _sql("UPDATE talents SET status = 'pending' WHERE id = :i", i=pendente)
    _recusa(_incluir(pac, pendente, 500, [livre]), 400, None, "talent_id")
    _recusa(_incluir(pac, outro, 500, [999999999]), 400, None, "vagas")
    _recusa(_incluir(pac, outro, 500, [livre, livre]), 400, None, "vagas")
    pac2 = _pacote(dias[0].date(), dias[1].date())["id"]
    _recusa(_incluir(pac2, talento, 500, [a]), 409, "vaga_ocupada")
    _sql(
        "UPDATE event_roles SET character_name = 'Técnico de Som (Presença)', role_type = 'extra' WHERE id = :i",
        i=livre,
    )
    _recusa(_incluir(pac, outro, 500, [livre]), 400, None, "vagas")
    _igual(_caches(a, b), [D("375"), D("625")], "a pessoa do pacote não mudou")
    _ = e1


def c7_travas() -> None:
    pac, pes, (a, b), (e1, _e2), _dias_, talento = _dupla()
    for ap in ("cast", "sa"):
        _recusa(_escalar_pelo_card(a, talento, 999, apelido=ap), 409, "valor_fechado")
    _ok(_escalar_pelo_card(a, talento))
    _ok(_escalar_pelo_card(a, talento, 375))
    _igual(_caches(a, b), [D("375"), D("625")], "salvar o card sem mexer no cachê mantém a parte")
    _recusa(
        _cliente("fin").post(
            "/api/financeiro/pagamentos/set-status",
            json={"item_type": "cache", "item_id": a, "status": "pago", "desconto_esperado": 0},
        ),
        409,
        "valor_fechado",
    )
    r = _cliente("sa").post(
        f"/api/events/{e1}/roles/{a}/payment-status", json={"payment_status": "pago"}
    )
    if r.status_code == 404:
        rota = next(
            str(x)
            for x in app.url_map.iter_rules()
            if "payment" in str(x) and "role" in str(x) and str(x).startswith("/api")
        )
        r = _cliente("sa").post(
            rota.replace("<int:event_id>", str(e1)).replace("<int:role_id>", str(a)),
            json={"payment_status": "pago"},
        )
    _recusa(r, 409, "valor_fechado")
    lote = _ok(
        _cliente("fin").post(
            "/api/financeiro/pagamentos/bulk-action", json={"action": "pago", "role_ids": [a]}
        )
    )
    _garante(lote["changed"] == 0 and lote["skipped"], f"lote por vaga: {lote}")
    for corpo in ({"role_ids": [a]}, {"fechados": [{"id": pes["id"]}]}):
        lote = _ok(
            _cliente("fin").post(
                "/api/financeiro/pagamentos/bulk-action", json={"action": "delete", **corpo}
            )
        )
        _garante(lote["changed"] == 0 and lote["skipped"], f"excluir pela Planilha: {lote}")
    _igual([_vaga(x).payment_status for x in (a, b)], ["nao_pago"] * 2, "nada foi marcado")
    vaga = _acha_vaga(v6._detalhe("cast", e1), a)
    _igual(
        vaga.get("valor_fechado"),
        {"pacote_id": pac, "nome": NOME},
        "a vaga diz de onde vem o valor",
    )


def c8_planilha() -> None:
    dias = _dias(2)
    mes = v6._mes(dias[0].date())
    e1, (a, fora) = _evento(["NOEL", "DUENDE"], dias[0], 300, 400)
    _e2, (b,) = _evento(["NOEL"], dias[1], 500)
    talento = _pessoa()
    _ok(_escalar_pelo_card(fora, _pessoa(), 222))
    _ok(_escalar_pelo_card(a, talento, 300))
    _ok(_escalar_pelo_card(b, talento, 500))
    antes = _planilha(mes)
    item_fora = next(i for i in antes["items"] if i["type"] == "cache" and i["id"] == fora)
    pac = _pacote(dias[0].date(), dias[1].date())["id"]
    pes = _incluir_ok(pac, talento, 800, [a, b], observacao="dirige")
    depois = _planilha(mes)
    _igual(depois["totals"], antes["totals"], "os totais não mudam")
    ids = {i["id"] for i in depois["items"] if i["type"] == "cache"}
    _garante(not ids & {a, b}, "a vaga coberta não é item")
    _igual(
        next(i for i in depois["items"] if i["type"] == "cache" and i["id"] == fora),
        item_fora,
        "vaga fora do pacote idêntica",
    )
    item = _item(mes, pes["id"])
    _igual(
        (item["amount"], item["event_title"], item["date"], item["status"]),
        (800.0, NOME, dias[1].date().isoformat(), "nao_pago"),
        "o item",
    )
    _garante("dirige" in (item["sublabel"] or ""), f"observação: {item['sublabel']}")
    _igual(
        [e["event_id"] for e in item["valor_fechado"]["eventos"]], [e1, _e2], "os eventos do item"
    )
    _garante(item["pix_key"] == v6.PIX and item["is_future"] is True, "Pix e futuro")


def c9_marcar() -> None:
    pac, pes, vagas, _ev, dias, _t = _dupla()
    mes = v6._mes(dias[0].date())
    situacoes = lambda: [_vaga(x).payment_status for x in vagas]  # noqa: E731
    _recusa(_marcar(pes["id"], "pago", valor_esperado=900), 409, "valor_mudou")
    _igual(situacoes(), ["nao_pago"] * 2, "recusa não grava")
    _recusa(_marcar(999999999, "pago"), 400)
    for st in ("no_banco", "pago", "nao_pago"):
        _ok(_marcar(pes["id"], st, valor_esperado=1000))
        _igual(situacoes(), [st] * 2, f"todas em {st}")
        _igual(_item(mes, pes["id"])["status"], st, "a Planilha acompanha")
    corpo = {"action": "pago", "fechados": [{"id": pes["id"], "valor_esperado": 1000}]}
    _igual(
        _ok(_cliente("fin").post("/api/financeiro/pagamentos/bulk-action", json=corpo))["changed"],
        1,
        "lote",
    )
    _igual(situacoes(), ["pago"] * 2, "lote marcou as duas")
    corpo = {"action": "nao_pago", "fechados": [{"id": pes["id"], "valor_esperado": 1}]}
    lote = _ok(_cliente("fin").post("/api/financeiro/pagamentos/bulk-action", json=corpo))
    _garante(lote["changed"] == 0 and lote["skipped"], f"valor mudou no lote: {lote}")
    _igual(_detalhe(pac)["pessoas"][0]["situacao"], "pago", "situação no pacote")


def c10_trocar_e_excluir() -> None:
    pac, pes, (a, b), (e1, _e2), dias, talento = _dupla()
    novo = _pessoa()
    _ok(_escalar_pelo_card(a, novo))
    _igual(
        (_vaga(a).talent_id, _vaga(a).pessoa, _vaga(a).cache_value),
        (novo, None, None),
        "quem entra começa fora e sem cachê",
    )
    _igual(_vaga(b).cache_value, D("1000"), "refez na que ficou")
    _igual(_na_tela(pac, pes["id"])["valor"], 1000.0, "o valor fechado não muda sozinho")
    # Tirar a pessoa e excluir a vaga.
    _ok(_escalar_pelo_card(a, None))
    _ok(_alterar(pac, pes["id"], vagas=[a, b]))
    _igual(_caches(a, b), [D("375"), D("625")], "voltou a dividir")
    _ok(_escalar_pelo_card(a, None))
    _igual((_vaga(a).pessoa, _vaga(b).cache_value), (None, D("1000")), "tirar a pessoa")
    _ok(_alterar(pac, pes["id"], vagas=[a, b]))
    _ok(_cliente("sa").delete(f"/api/roles/{a}"))
    _igual((_vaga(a), _vaga(b).cache_value), (None, D("1000")), "excluir a vaga")
    # Rede: porta que não conhece o pacote (SQL direto). A leitura acerta.
    extra = _evento(["NOEL"], dias[0], 300)[1][0]
    _ok(_alterar(pac, pes["id"], vagas=[extra, b]))
    _sql("DELETE FROM event_roles WHERE id = :i", i=extra)
    _igual(_item(v6._mes(dias[0].date()), pes["id"])["amount"], 1000.0, "a Planilha refaz a soma")
    _igual(_vaga(b).cache_value, D("1000"), "e grava")
    _sql("UPDATE event_roles SET talent_id = :t WHERE id = :i", t=novo, i=b)
    _igual(_na_tela(pac, pes["id"])["soma"], 0, "sem casa nenhuma")
    _igual(_vaga(b).pessoa, None, "a vaga de outra pessoa sai do pacote")
    _ = e1, talento


def c11_cancelar() -> None:
    pac, pes, (a, b), (e1, e2), dias, _t = _dupla()
    mes = v6._mes(dias[0].date())
    v6._cancelar_ok(e2, v6._corpo_cancelar("nada", None, nome=None, pix=None))
    _igual(_vaga(a).cache_value, D("1000"), "refez ao cancelar")
    det = _detalhe(pac)
    p = det["pessoas"][0]
    _igual((p["valor"], p["soma"]), (1000.0, 1000.0), "valor fechado fica")
    _garante(
        any(v["cancelado"] for v in p["vagas"]) and det["avisos"],
        f"o pacote avisa: {det['avisos']}",
    )
    item = _item(mes, pes["id"])
    _igual(
        (item["amount"], item["date"]),
        (1000.0, dias[0].date().isoformat()),
        "Planilha na casa que ficou",
    )
    v6._cancelar_ok(e1, v6._corpo_cancelar("nada", None, nome=None, pix=None))
    _igual(_item(mes, pes["id"]), None, "sem casa viva, não vai para a Planilha")
    det = _detalhe(pac)
    _garante(det["pessoas"][0]["soma"] == 0 and det["avisos"], "o pacote mostra que ficou sem casa")
    _ = b


def c12_depois_do_banco() -> None:
    pac, pes, (a, b), _ev, dias, talento = _dupla()
    mes = v6._mes(dias[0].date())
    _ok(_marcar(pes["id"], "pago", valor_esperado=1000))
    _recusa(_cliente("sa").delete(f"{BASE}/{pac}"), 409, "no_banco")
    _recusa(_cliente("sa").delete(f"{BASE}/{pac}/pessoas/{pes['id']}"), 409, "no_banco")
    _recusa(_alterar(pac, pes["id"], vagas=[a]), 409, "no_banco")
    _recusa(_alterar(pac, pes["id"], divisao={str(a): 500, str(b): 500}), 409, "no_banco")
    _ok(_alterar(pac, pes["id"], valor=1300))
    _igual(_caches(a, b), [D("375"), D("925")], "a mudança cai na última casa")
    _igual(_item(mes, pes["id"])["amount"], 1000.0, "o item segue no que saiu")
    difs = [
        i
        for i in _planilha(mes)["items"]
        if i["type"] == "diferenca_cache" and i["diferenca"]["event_role_id"] in (a, b)
    ]
    _igual(
        [(i["amount"], i["status"]) for i in difs],
        [(300.0, "nao_pago")],
        "uma diferença só, já aprovada",
    )
    _ok(_alterar(pac, pes["id"], valor=300))
    _igual(_caches(a, b), [D("300"), D("0")], "a redução desce da última para a anterior")
    item = _item(mes, pes["id"])
    _igual((item["amount"], item["pago_a_mais"]), (1000.0, 700.0), "pago a mais")
    difs = [
        i
        for i in _planilha(mes)["items"]
        if i["type"] == "diferenca_cache" and i["diferenca"]["event_role_id"] in (a, b)
    ]
    _igual(difs, [], "a diferença em aberto some")
    _ = talento


def c13_mes_e_data() -> None:
    base = v6._data_isolada_no_mes(dias=70, folga=1)
    fim = v6._mes_seguinte(base.date())
    d1, d2 = (
        datetime.combine(fim - timedelta(days=1), base.time()),
        datetime.combine(fim, base.time()),
    )
    _e1, (a,) = _evento(["NOEL"], d1, 500)
    _e2, (b,) = _evento(["NOEL"], d2, 500)
    pac = _pacote(d1.date(), d2.date())["id"]
    pes = _incluir_ok(pac, _pessoa(), 1000, [a, b])
    m1, m2 = v6._mes(d1.date()), v6._mes(d2.date())
    _igual(
        (_item(m1, pes["id"]), _item(m2, pes["id"])["amount"]),
        (None, 1000.0),
        "paga no mês do último evento",
    )
    _garante(
        a not in {i["id"] for i in _planilha(m1)["items"] if i["type"] == "cache"},
        "a vaga do 1º mês não aparece solta",
    )
    corpo = {"nome": NOME, "inicio": d1.date().isoformat(), "fim": d2.date().isoformat()}
    _ok(
        _cliente("sa").patch(
            f"{BASE}/{pac}", json={**corpo, "data_pagamento": d1.date().isoformat()}
        )
    )
    _igual(_item(m2, pes["id"]), None, "a data escolhida manda")
    _igual(_item(m1, pes["id"])["date"], d1.date().isoformat(), "no mês da data escolhida")
    _ok(_cliente("sa").patch(f"{BASE}/{pac}", json={**corpo, "data_pagamento": None}))
    _igual(_item(m2, pes["id"])["amount"], 1000.0, "volta ao último evento")


def c13b_atrasado_e_passado() -> None:
    hoje = v6._hoje_sp()
    ontem = datetime.combine(hoje - timedelta(days=2), datetime.min.time()).replace(hour=15)
    v6._esperar_threads()
    v6._emails.clear()
    _e, (a,) = _evento(["NOEL"], ontem, 500)
    velho = datetime.combine(hoje.replace(day=1) - timedelta(days=5), datetime.min.time()).replace(
        hour=15
    )
    _e2, (b,) = _evento(["NOEL"], velho, 500)
    pac = _pacote(velho.date(), ontem.date())["id"]
    t1, t2 = _pessoa(), _pessoa()
    p1 = _incluir_ok(pac, t1, 700, [a])
    p2 = _incluir_ok(pac, t2, 600, [b])
    v6._esperar_threads()
    _igual(v6._emails, [], "evento passado não convida")
    atual = _planilha(v6._mes(hoje))
    itens = {i["id"]: i for i in atual["items"] if i["type"] == "valor_fechado"}
    _igual(itens[p2["id"]]["mes_origem"], v6._mes(velho.date()), "o atrasado vem para o mês atual")
    if ontem.date().month == hoje.month:
        _garante(
            not itens[p1["id"]]["de_mes_anterior"] and not itens[p1["id"]]["is_future"],
            "o do mês é pendente",
        )


def c14_material() -> None:
    pac, pes, (a, b), _ev, dias, talento = _dupla()
    mes = v6._mes(dias[0].date())
    r = _cliente("sa").post(
        "/api/cobrancas-de-material",
        json={
            "talento_id": talento,
            "material": "V401 gorro",
            "tipo": "perdido",
            "valor": 500,
            "forma": "desconto_cache",
            "valor_por_cache": None,
        },
    )
    _garante(r.status_code == 201, f"cobrança → {r.status_code} {r.get_data(as_text=True)[:300]}")
    cid = r.get_json()["id"]
    if not _no_banco("SELECT aprovada_em FROM cobrancas_de_material WHERE id = :i", i=cid)[0][0]:
        _ok(_cliente("sa").post(f"/api/cobrancas-de-material/{cid}/aprovar", json={}))
    item = _item(mes, pes["id"])
    _igual(
        (item["amount"], item["cache_cheio"], item["desconto_material"]["valor"]),
        (500.0, 1000.0, 500.0),
        "líquido",
    )
    _igual(
        {d["id"]: d["desconto_esperado"] for d in item["role_descontos"]},
        {a: 375.0, b: 125.0},
        "desconto por vaga",
    )
    _recusa(_marcar(pes["id"], "pago", valor_esperado=1000), 409, "desconto_mudou")
    _igual(_vaga(a).payment_status, "nao_pago", "nada gravado")
    _ok(_marcar(pes["id"], "pago", valor_esperado=1000, role_descontos=item["role_descontos"]))
    _igual(
        _no_banco(
            "SELECT coalesce(sum(valor), 0) FROM cobranca_material_lancamentos WHERE cobranca_id = :c",
            c=cid,
        )[0][0],
        D("500"),
        "gravou o desconto",
    )
    _ok(_marcar(pes["id"], "nao_pago"))
    _igual(
        _no_banco(
            "SELECT count(*) FROM cobranca_material_lancamentos WHERE cobranca_id = :c", c=cid
        )[0][0],
        0,
        "desfez",
    )
    _ = pac


def _portal(talento: int):
    c = app.test_client()
    email = _no_banco("SELECT email_contact FROM talents WHERE id = :i", i=talento)[0][0]
    _ok(c.post("/api/portal/auth/login", json={"login": email, "password": v6.SENHA}))
    return c


def c15_portal_e_convite() -> None:
    from app import email_service

    corpos: list[str] = []
    falso = email_service._send
    email_service._send = lambda to, subject="", body="", html="": (
        corpos.append(f"{subject} {body} {html}") or True
    )
    try:
        pac, pes, (a, b), _ev, _d, talento = _dupla(1234, (300, 500))
        v6._esperar_threads()
    finally:
        email_service._send = falso
    partes = ["462", "771"]  # 1234 × 3/8 e 5/8
    _igual(_caches(a, b), [D("462.75"), D("771.25")], "partes")
    _garante(
        len(corpos) == 2 and all(NOME in c for c in corpos),
        f"convite diz o valor fechado ({len(corpos)})",
    )
    _garante(not any(p in c for p in partes for c in corpos), "o convite mostrou a divisão")
    agenda = _ok(_portal(talento).get("/api/portal/agenda"))
    cru = json.dumps(agenda)
    _garante(not any(p in cru for p in partes), "a agenda mostrou a divisão")
    convite = agenda["pending_invites"][0]
    _igual(
        (
            convite["valor_fechado"]["nome"],
            convite["valor_fechado"]["valor"],
            convite["valor_fechado"]["eventos"],
        ),
        (NOME, 1234.0, 2),
        "convite no Portal",
    )
    _igual((convite["cache_total"], convite["cache_defined"]), (0, False), "sem cachê por evento")
    _ = pac, pes


def c15b_historico() -> None:
    hoje = v6._hoje_sp()
    d = [
        datetime.combine(hoje - timedelta(days=n), datetime.min.time()).replace(hour=15)
        for n in (3, 2)
    ]
    vagas = [_evento(["NOEL"], x, 300)[1][0] for x in d]
    fora = _evento(["NOEL"], d[1], 300)[1][0]
    talento = _pessoa()
    _ok(_escalar_pelo_card(fora, talento, 250))
    _sql("UPDATE event_roles SET invite_status = 'accepted' WHERE id = :i", i=fora)
    pac = _pacote(d[0].date(), d[1].date())["id"]
    pes = _incluir_ok(pac, talento, 1001, vagas)
    hist = _ok(_portal(talento).get("/api/portal/historico"))
    _igual(
        (hist["totals"]["pending"], hist["totals"]["paid"], hist["totals"]["count"]),
        (1251.0, 0, 3),
        "uma vez nos totais",
    )
    _garante("500.5" not in json.dumps(hist), "o histórico mostrou a divisão")
    _ok(_marcar(pes["id"], "pago", valor_esperado=1001))
    hist = _ok(_portal(talento).get("/api/portal/historico"))
    _igual((hist["totals"]["paid"], hist["totals"]["pending"]), (1001.0, 250.0), "pago")
    _garante(
        all(
            i["valor_fechado"]["situacao"] == "pago"
            for i in hist["items"]
            if i.get("valor_fechado")
        ),
        "situação no Portal",
    )


def c16_divisao_manual() -> None:
    pac, pes, (a, b), _ev, dias, _t = _dupla()
    _recusa(_alterar(pac, pes["id"], divisao={str(a): 100, str(b): 100}), 400, None, "divisao")
    _recusa(_alterar(pac, pes["id"], divisao={str(a): 1000}), 400, None, "divisao")
    _recusa(_alterar(pac, pes["id"], divisao={str(a): -1, str(b): 1001}), 400, None, "divisao")
    _ok(_alterar(pac, pes["id"], divisao={str(a): 800, str(b): 200}))
    _igual(_caches(a, b), [D("800"), D("200")], "à mão")
    _garante(_na_tela(pac, pes["id"])["divisao_manual"], "marcada como manual")
    _ok(_alterar(pac, pes["id"], valor=2000))
    _igual(_caches(a, b), [D("1600"), D("400")], "mudou o valor, guardou a proporção")
    _ok(_alterar(pac, pes["id"], divisao=None))
    _igual(_caches(a, b), [D("750"), D("1250")], "de volta à automática")
    _ = dias


def c17_hora_extra() -> None:
    """A hora extra (374) soma no valor fechado, e desfazer tira."""
    from app.financeiro import valor_fechado_ops as vf
    from app.models import EventRole

    pac, pes, (a, b), _ev, _d, _t = _dupla()
    with app.app_context():
        role = db.session.get(EventRole, a)
        role.cache_value = D(role.cache_value) + D("80")
        antes, depois = vf.somar_ao_valor(role, D("80"))
        db.session.commit()
    _igual((antes, depois), (D("1000"), D("1080")), "antes e depois")
    _igual(_na_tela(pac, pes["id"])["valor"], 1080.0, "o valor fechado sobe junto")
    _igual(_caches(a, b), [D("455"), D("625")], "só a casa da hora extra muda")
    fonte = (AQUI.parents[1] / "app/calendar/hora_extra_ops.py").read_text(encoding="utf-8")
    _igual(fonte.count("somar_ao_valor("), 2, "aplicar e desfazer chamam o núcleo")


def c18_custo_dos_eventos() -> None:
    pac, pes, (a, b), (e1, e2), _d, _t = _dupla()
    _igual(
        [
            _no_banco("SELECT sum(cache_value) FROM event_roles WHERE event_id = :e", e=e)[0][0]
            for e in (e1, e2)
        ],
        [D("375"), D("625")],
        "custo na vaga",
    )
    res = _detalhe(pac)["resumo"]
    _igual((res["total"], res["eventos"], res["tabela"]), (1000.0, 2, 800.0), "resumo do pacote")
    _ = pes, a, b


def c19_csv() -> None:
    _pac, pes, vagas, _ev, dias, talento = _dupla()
    r = _cliente("fin").get(f"/api/financeiro/pagamentos/export?month={v6._mes(dias[0].date())}")
    nome = _no_banco("SELECT full_name FROM talents WHERE id = :i", i=talento)[0][0]
    linhas = [x for x in csv.DictReader(io.StringIO(r.get_data(as_text=True))) if x["Nome"] == nome]
    _igual([(x["Evento"], x["Valor"]) for x in linhas], [(NOME, "1000.00")], "uma linha por pessoa")
    _ = pes, vagas


def c20_excluir_pacote() -> None:
    pac, pes, (a, b), _ev, dias, talento = _dupla()
    mes = v6._mes(dias[0].date())
    antes = _planilha(mes)["totals"]
    _ok(_cliente("sa").delete(f"{BASE}/{pac}"))
    _igual(
        _no_banco("SELECT count(*) FROM valores_fechados_pessoas WHERE id = :i", i=pes["id"])[0][0],
        0,
        "excluiu",
    )
    _igual(
        [(x.talent_id, x.cache_value, x.pessoa, x.origem) for x in map(_vaga, (a, b))],
        [(talento, D("375"), None, None), (talento, D("625"), None, None)],
        "escala e cachê ficam",
    )
    plan = _planilha(mes)
    _igual(plan["totals"], antes, "mesmo total")
    _garante(
        {a, b} <= {i["id"] for i in plan["items"] if i["type"] == "cache"},
        "voltam a ser itens de cachê",
    )
    pac, pes, (a, b), *_ = _dupla()
    _igual(
        _ok(_cliente("sa").delete(f"{BASE}/{pac}/pessoas/{pes['id']}"))["pessoas"],
        [],
        "tirar a pessoa",
    )
    _igual(_caches(a, b), [D("375"), D("625")], "o cachê fica")


def c21_editar_tudo() -> None:
    from app.calendar import event_ops

    _pac, pes, (a, b), (e1, _e2), _d, talento = _dupla()

    def salvar(**troca) -> None:
        from app.models import CalendarEvent

        with app.app_context(), app.test_request_context():
            ev = db.session.get(CalendarEvent, e1)
            nome = _vaga(a).character_name
            corpo = {"role_id": a, "name": nome, "talent_id": talento, "cache_value": None, **troca}
            event_ops._reconcile_characters(
                ev,
                [corpo],
                coordinator_talent_id=None,
                start=ev.start_at,
                end=ev.end_at,
                is_superadmin=True,
                actor_name="V401",
                autor_id=None,
                pode_ver_cache=True,
            )
            db.session.commit()

    salvar(cache_value=375)
    _igual(_caches(a, b), [D("375"), D("625")], "reenviar o mesmo não muda")
    try:
        salvar(cache_value=999)
    except event_ops.EventCoreUpdateBlocked:
        pass
    else:
        raise AssertionError("o formulário mudou o cachê de vaga coberta")
    novo = _pessoa()
    salvar(talent_id=novo, cache_value=140)
    _igual(
        (_vaga(a).talent_id, _vaga(a).pessoa, _vaga(a).cache_value, _vaga(b).cache_value),
        (novo, None, D("140"), D("1000")),
        "trocar pelo formulário",
    )
    _ = pes


CENARIOS = [
    ("N", "1", "criar e alterar o pacote", c1_criar),
    ("N", "2", "DEVE FALHAR: papéis; o que cada um vê", c2_papeis),
    ("N", "3", "divisão proporcional, escala e convite", c3_divisao),
    ("N", "4", "sem limite e centavos", c4_sem_limite_e_centavos),
    ("N", "5", "vaga de apoio e desmarcar", c5_apoio_e_desmarcar),
    ("N", "6", "DEVE FALHAR: vagas que não entram", c6_recusas),
    ("N", "7", "DEVE FALHAR: mexer por outra porta", c7_travas),
    ("P", "8", "um item na Planilha, mesmos totais", c8_planilha),
    ("P", "9", "marcar todas, na linha e no lote", c9_marcar),
    ("N", "10", "trocar, tirar e excluir vaga", c10_trocar_e_excluir),
    ("N", "11", "cancelar evento", c11_cancelar),
    ("P", "12", "mudar depois do banco", c12_depois_do_banco),
    ("P", "13", "mês do item e data escolhida", c13_mes_e_data),
    ("P", "13b", "atrasado, e evento passado sem convite", c13b_atrasado_e_passado),
    ("P", "14", "desconto de material", c14_material),
    ("T", "15", "Portal e convite sem a divisão", c15_portal_e_convite),
    ("T", "15b", "histórico do Portal", c15b_historico),
    ("N", "16", "divisão à mão", c16_divisao_manual),
    ("N", "17", "hora extra", c17_hora_extra),
    ("N", "18", "custo na vaga e resumo", c18_custo_dos_eventos),
    ("P", "19", "CSV", c19_csv),
    ("N", "20", "excluir pacote e tirar pessoa", c20_excluir_pacote),
    ("N", "21", "Editar tudo", c21_editar_tudo),
]


def limpar() -> None:
    """Os pacotes e as cobranças do verify antes das fichas; o resto é o `limpar()` da 306."""
    fichas = "(SELECT id FROM talents WHERE full_name LIKE :p)"
    with app.app_context():
        for sql in (
            f"UPDATE event_roles SET valor_fechado_pessoa_id = NULL WHERE valor_fechado_pessoa_id IN (SELECT id FROM valores_fechados_pessoas WHERE talent_id IN {fichas})",
            f"DELETE FROM valores_fechados_pessoas WHERE talent_id IN {fichas}",
            "DELETE FROM valores_fechados WHERE nome LIKE 'V401 %' OR criado_por_nome LIKE :p",
            f"DELETE FROM notifications WHERE entity_type = 'cobranca_de_material' AND entity_id IN (SELECT id FROM cobrancas_de_material WHERE talento_id IN {fichas})",
            f"DELETE FROM cobranca_material_lancamentos WHERE cobranca_id IN (SELECT id FROM cobrancas_de_material WHERE talento_id IN {fichas})",
            f"DELETE FROM cobrancas_de_material WHERE talento_id IN {fichas}",
            f"DELETE FROM diferencas_de_cache WHERE talento_id IN {fichas}",
            f"DELETE FROM alteracoes_de_cache WHERE talento_antes_id IN {fichas}",
        ):
            try:
                db.session.execute(text(sql), {"p": f"{v6.PREFIX}%"} if ":p" in sql else {})
                db.session.commit()
            except Exception as exc:  # noqa: BLE001 — antes da migration as tabelas não existem
                db.session.rollback()
                print(f"  (limpeza: {str(exc).splitlines()[0][:140]})")
    v6.limpar()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--so", default=None)
    args = parser.parse_args()
    if args.so:
        v6.OPCOES["so"] = {s.strip() for s in args.so.split(",") if s.strip()}
    v6.guarda_de_ambiente()
    print("\n── verify 401 ──")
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
            v6.resultados.append(("L", "22 · limpeza", "OK", ""))
            print("  OK         22 · limpeza e nenhuma rede")
        except Exception as exc:  # noqa: BLE001
            v6.resultados.append(("L", "22 · limpeza", "FALHA", str(exc)))
            print(f"  FALHA      22 · limpeza: {exc}")
    oks = sum(1 for r in v6.resultados if r[2] == "OK")
    print(f"\n{oks}/{len(v6.resultados)} cenários OK")
    return 0 if oks == len(v6.resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
