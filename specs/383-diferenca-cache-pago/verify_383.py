"""Verificação da feature 383 — cachê que sobe depois de pago manda só a diferença para a Planilha.

Cenários (spec §Verificação):
 1. Casting sobe o cachê de vaga Paga (250 → 300) pelo card: vaga segue Paga, item da vaga com 250,
    diferença de 50 aguardando aprovação, frase na resposta.          (DEVE falhar antes da 383)
 2. Financeiro (não Superadmin) tenta aprovar: 403.                    (cenário que DEVE recusar)
 2b. Marcar No banco uma diferença não aprovada: 409.                  (cenário que DEVE recusar)
 3. Superadmin aprova: Não pago, quem/quando, alterações da vaga conferidas; 409 no valor errado e na
    segunda aprovação.
 4. Financeiro marca a diferença No banco e Paga: a vaga não muda.
 5. Vaga No banco sobe (900 → 1.650): item segue No banco com 900; diferença de 750.
 6. Duas subidas antes de pagar, subida depois de aprovar, subida depois de pagar.
 7. Cachê volta ao valor que saiu (card e "Editar tudo"): a diferença em aberto some.
 8. Cachê desce abaixo do que saiu: nenhuma linha; "pago a mais" no item e no bloco de alterações.
 9. Trocar, tirar a pessoa e excluir a vaga: a em aberto some, a paga fica, a 368 traz o que saiu.
10. Superadmin altera o cachê: a diferença nasce aprovada por ele.
12. Atrasados (evento do mês anterior) e portal do artista (recebido × a receber).
11. DRE do mês e Planilha: aprovar e pagar a diferença não muda nenhum número de custo.
13. Limpeza.

Dublês: Google Agenda e Maps no-op; e-mail suprimido (conferido no início). Eventos descartáveis da
plataforma (`google_event_id` com o prefixo, como no verify da 368): o sync do Google não os toca.
Talentos: os ativos do espelho, só nestes eventos. Requisições FORA do `app_context`; toda escrita
conferida por conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\383-diferenca-cache-pago\\verify_383.py
"""

from __future__ import annotations

import os
import sys
import traceback
import uuid
from collections.abc import Callable
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, email_service, limiter, maps  # noqa: E402
from app.calendar import casting_ops  # noqa: E402
from app.calendar import routes as cal_routes  # noqa: E402
from app.calendar import service as cal_service  # noqa: E402
from app.constants import RoleName, now_sp  # noqa: E402
from app.models import CalendarEvent, EventRole, Role, Talent, User  # noqa: E402

PREFIX = "__v383_"
SENHA = "verify-383-senha"
TITULO_A = "(R&I) LINGUINE + REMY + COLETTE + SKINNER"
TITULO_B = "(R&I) EMILE"


def frase_aguarda(onde: str, valor: str) -> str:
    return (
        f"Este pagamento já estava {onde}. A diferença de R$ {valor} vai para a Planilha de "
        "Pagamentos depois da aprovação de um Superadmin."
    )


def frase_aprovada(onde: str, valor: str) -> str:
    return f"Este pagamento já estava {onde}. A diferença de R$ {valor} já está na Planilha de Pagamentos."


def frase_pago_a_mais(onde: str, valor: str) -> str:
    return (
        f"Este pagamento já estava {onde}. Foram pagos R$ {valor} a mais. "
        "Os Superadmins foram avisados da alteração."
    )


app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)

# ── dublês ──────────────────────────────────────────────────────────────────────────────────────
maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_routes._lookup_sp_status = lambda _loc: False
cal_routes._mark_talents_worked = lambda: None
cal_service.insert_event = lambda *a, **k: {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}"}
cal_service.update_event = lambda *a, **k: None
cal_service.delete_event = lambda *a, **k: None
cal_routes.insert_event = cal_service.insert_event
email_service.send_removal_email = lambda *a, **k: True
casting_ops.send_removal_email = email_service.send_removal_email


# ── utilitários ─────────────────────────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _escreve(sql: str, **params) -> None:
    with _externo.begin() as conn:
        conn.execute(text(sql), params)


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o relatório precisa de todos os cenários
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _email(chave: str) -> str:
    return f"{PREFIX}{chave}@manto.local"


def _usuario(chave: str, *papeis: str) -> int:
    user = User(name=f"{PREFIX}{chave}", email=_email(chave), is_active=True, has_access=True)
    user.set_password(SENHA)
    for p in papeis:
        user.roles.append(Role.query.filter_by(name=p).one())
    db.session.add(user)
    db.session.commit()
    return user.id


_clientes: dict = {}


def _cliente(chave: str):
    if chave not in _clientes:
        c = app.test_client()
        r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
        _clientes[chave] = c
    return _clientes[chave]


def _evento(titulo: str, inicio: datetime, vagas: list[tuple[str, int, str]]) -> int:
    ev = CalendarEvent(
        title=titulo,
        event_type="R&I",
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source="platform",
        location="Rua Teste 1, São Paulo",
        is_outside_sp=False,
        sale_value=Decimal("3000"),
        sale_value_gross=Decimal("3000"),
        seller_id=estado["com"],
    )
    db.session.add(ev)
    db.session.flush()
    for nome, tid, cache in vagas:
        db.session.add(
            EventRole(
                event_id=ev.id,
                character_name=nome,
                role_type="character",
                talent_id=tid,
                cache_value=Decimal(cache),
                assigned_at=datetime(2026, 11, 1, 10, 0),
                invite_status="pending",
            )
        )
    db.session.commit()
    return ev.id


def _vagas(eid: int) -> dict:
    linhas = _no_banco(
        "SELECT id, character_name, talent_id, cache_value, cache_lancado, payment_status "
        "FROM event_roles WHERE event_id = :i AND role_type = 'character' ORDER BY id",
        i=eid,
    )
    return {v.character_name: v for v in linhas}


def _situacao(eid: int, nome: str, situacao: str) -> None:
    _escreve(
        "UPDATE event_roles SET payment_status = :s WHERE event_id = :i AND character_name = :n",
        s=situacao,
        i=eid,
        n=nome,
    )


def _difs(role_id: int | None = None, event_id: int | None = None) -> list:
    if role_id is not None:
        filtro, p = "event_role_id = :x", role_id
    else:
        filtro, p = "event_id = :x", event_id
    return _no_banco(
        "SELECT id, event_role_id, talento_id, talento_nome, valor, payment_status, aprovada_em, "
        f"aprovada_por, autor_id FROM diferencas_de_cache WHERE {filtro} ORDER BY id",
        x=p,
    )


def _aberta(role_id: int):
    abertas = [d for d in _difs(role_id) if d.payment_status == "nao_pago"]
    _garante(len(abertas) <= 1, f"{len(abertas)} diferenças em aberto na vaga {role_id}")
    return abertas[0] if abertas else None


def _alteracoes(eid: int) -> list:
    return _no_banco(
        "SELECT id, tipo, situacao, valor_antes, valor_depois, event_role_id, conferido_em "
        "FROM alteracoes_de_cache WHERE event_id = :i ORDER BY id",
        i=eid,
    )


def _assign(chave: str, role_id: int, talent_id: int | None, cache) -> dict:
    r = _cliente(chave).post(
        f"/api/roles/{role_id}/assign", json={"talent_id": talent_id, "cache_value": cache}
    )
    _garante(
        r.status_code == 200, f"assign ({chave}) → {r.status_code} {r.get_data(as_text=True)[:200]}"
    )
    return r.get_json()


def _warnings(resp: dict) -> list:
    return resp.get("warnings") or []


def _corpo(eid: int, characters: list[dict]) -> dict:
    with app.app_context():
        ev = CalendarEvent.query.get(eid)
        return {
            "title": ev.title,
            "event_type": ev.event_type,
            "date": ev.start_at.date().isoformat(),
            "start": ev.start_at.strftime("%H:%M"),
            "end": ev.end_at.strftime("%H:%M"),
            "location": ev.location or "",
            "description": ev.description or "",
            "needs_rehearsal": bool(ev.needs_rehearsal),
            "sale_value": float(ev.sale_value),
            "sale_value_gross": float(ev.sale_value_gross),
            "transport_value": 0,
            "acrescimo_value": 0,
            "with_invoice": False,
            "is_cortesia_permuta": False,
            "seller_id": ev.seller_id,
            "sale_date": None,
            "payment_method": None,
            "payment_installments": None,
            "payment_due_date": None,
            "characters": characters,
            "clients": [],
        }


def _personagens(eid: int, **troca: dict) -> list[dict]:
    linhas = []
    for nome, v in _vagas(eid).items():
        linha = {
            "role_id": v.id,
            "name": nome,
            "figurino_sheet_id": None,
            "needs_makeup": False,
            "is_singer": False,
            "talent_id": v.talent_id,
        }
        linha.update(troca.get(nome, {}))
        linhas.append(linha)
    return linhas


def _mes(eid: int) -> str:
    with app.app_context():
        return CalendarEvent.query.get(eid).start_at.strftime("%Y-%m")


def _planilha(chave: str, mes: str) -> dict:
    r = _cliente(chave).get(f"/api/financeiro/pagamentos?month={mes}")
    _garante(r.status_code == 200, f"planilha ({chave}) → {r.status_code}")
    return r.get_json()


def _item(dados: dict, tipo: str, item_id: int) -> dict | None:
    return next((i for i in dados["items"] if i["type"] == tipo and i["id"] == item_id), None)


def _set_status(chave: str, tipo: str, item_id: int, status: str):
    return _cliente(chave).post(
        "/api/financeiro/pagamentos/set-status",
        json={"item_type": tipo, "item_id": item_id, "status": status},
    )


def _aprovar(chave: str, dif_id: int, valor: float):
    return _cliente(chave).post(
        f"/api/financeiro/diferencas-de-cache/{dif_id}/aprovar", json={"valor": valor}
    )


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1_sobe_vaga_paga() -> None:
    eid = estado["a"]
    _situacao(eid, "Linguine", "pago")
    v = _vagas(eid)["Linguine"]
    resp = _assign("cast", v.id, v.talent_id, 300)
    depois = _vagas(eid)["Linguine"]
    _garante(depois.cache_value == Decimal("300.00"), f"cachê {depois.cache_value}")
    _garante(depois.payment_status == "pago", f"situação virou {depois.payment_status}")
    _garante(depois.cache_lancado == Decimal("250.00"), f"lançado {depois.cache_lancado}")
    d = _aberta(v.id)
    _garante(d is not None, "não nasceu diferença")
    _garante(d.valor == Decimal("50.00") and d.aprovada_em is None, f"diferença {d}")
    _garante(d.talento_id == v.talent_id and d.autor_id == estado["cast"], "pessoa/autor")
    _garante(frase_aguarda("pago", "50,00") in _warnings(resp), f"warnings = {_warnings(resp)}")
    dados = _planilha("fin", _mes(eid))
    item = _item(dados, "cache", v.id)
    _garante(item and item["amount"] == 250.0 and item["status"] == "pago", f"item da vaga {item}")
    _garante(item.get("cache_atual") == 300.0, f"cache_atual {item.get('cache_atual')}")
    linha = _item(dados, "diferenca_cache", d.id)
    _garante(linha is not None, "diferença fora da Planilha")
    _garante(
        linha["amount"] == 50.0 and linha["status"] == "aguardando_aprovacao", f"linha {linha}"
    )
    _garante((linha.get("diferenca") or {}).get("cache_atual") == 300.0, "era → agora")
    soma = sum(i["amount"] for i in dados["items"] if i["status"] != "aguardando_aprovacao")
    _garante(abs(dados["totals"]["total"] - soma) < 0.005, "total soma a diferença aguardando")
    _garante(dados["totals"].get("aguardando", 0) >= 50.0, f"totals {dados['totals']}")
    _garante(dados.get("pode_aprovar_diferencas") is False, "Financeiro aparece podendo aprovar")
    estado["d1"] = d.id


def c2_financeiro_nao_aprova() -> None:
    r = _aprovar("fin", estado["d1"], 50)
    _garante(r.status_code == 403, f"Financeiro aprovou → {r.status_code}")
    d = _difs(_vagas(estado["a"])["Linguine"].id)[-1]
    _garante(d.aprovada_em is None, "ficou aprovada")


def c2b_nao_marca_sem_aprovar() -> None:
    r = _set_status("fin", "diferenca_cache", estado["d1"], "no_banco")
    _garante(r.status_code == 409, f"marcou No banco sem aprovação → {r.status_code}")
    corpo = r.get_json() or {}
    _garante("aguarda a aprovação" in str(corpo), f"mensagem {corpo}")
    r2 = _cliente("fin").post(
        "/api/financeiro/pagamentos/bulk-action",
        json={"action": "no_banco", "diferenca_ids": [estado["d1"]]},
    )
    _garante(r2.status_code == 200, f"bulk → {r2.status_code}")
    d = _aberta(_vagas(estado["a"])["Linguine"].id)
    _garante(d is not None and d.payment_status == "nao_pago", "a em massa marcou a aguardando")


def c3_superadmin_aprova() -> None:
    eid = estado["a"]
    v = _vagas(eid)["Linguine"]
    r = _aprovar("sa", estado["d1"], 49)
    _garante(r.status_code == 409, f"valor errado → {r.status_code}")
    _garante((r.get_json() or {}).get("error", {}).get("code") == "valor_mudou", "código")
    r = _aprovar("sa", estado["d1"], 50)
    _garante(r.status_code == 200, f"aprovar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    d = _aberta(v.id)
    _garante(d.aprovada_em is not None and d.aprovada_por == estado["sa"], "quem/quando")
    alts = [a for a in _alteracoes(eid) if a.event_role_id == v.id]
    _garante(alts and all(a.conferido_em is not None for a in alts), "alterações não conferidas")
    r2 = _aprovar("sa", estado["d1"], 50)
    _garante(r2.status_code == 409, f"segunda aprovação → {r2.status_code}")
    item = _item(_planilha("fin", _mes(eid)), "diferenca_cache", d.id)
    _garante(item and item["status"] == "nao_pago", f"item depois de aprovar {item}")


def c4_paga_a_diferenca() -> None:
    eid = estado["a"]
    v = _vagas(eid)["Linguine"]
    for s in ("no_banco", "pago"):
        r = _set_status("fin", "diferenca_cache", estado["d1"], s)
        _garante(r.status_code == 200, f"{s} → {r.status_code} {r.get_data(as_text=True)[:200]}")
    d = _difs(v.id)[-1]
    _garante(d.payment_status == "pago", f"diferença {d.payment_status}")
    depois = _vagas(eid)["Linguine"]
    _garante(
        depois.payment_status == "pago" and depois.cache_lancado == Decimal("250.00"),
        f"vaga mudou: {depois}",
    )


def c5_sobe_vaga_no_banco() -> None:
    eid = estado["a"]
    _situacao(eid, "Remy", "no_banco")
    v = _vagas(eid)["Remy"]
    resp = _assign("cast", v.id, v.talent_id, 1650)
    depois = _vagas(eid)["Remy"]
    _garante(depois.payment_status == "no_banco", f"situação {depois.payment_status}")
    _garante(depois.cache_lancado == Decimal("900.00"), f"lançado {depois.cache_lancado}")
    d = _aberta(v.id)
    _garante(d and d.valor == Decimal("750.00") and d.aprovada_em is None, f"diferença {d}")
    _garante(frase_aguarda("no banco", "750,00") in _warnings(resp), f"{_warnings(resp)}")
    item = _item(_planilha("fin", _mes(eid)), "cache", v.id)
    _garante(item["amount"] == 900.0 and item["status"] == "no_banco", f"item {item}")


def c6_subidas_seguidas() -> None:
    eid = estado["a"]
    remy = _vagas(eid)["Remy"]
    _assign("cast", remy.id, remy.talent_id, 1700)
    d = _aberta(remy.id)
    _garante(len(_difs(remy.id)) == 1 and d.valor == Decimal("800.00"), f"recalculo {d}")
    r = _aprovar("sa", d.id, 800)
    _garante(r.status_code == 200, f"aprovar → {r.status_code}")
    _assign("cast", remy.id, remy.talent_id, 1750)
    d = _aberta(remy.id)
    _garante(len(_difs(remy.id)) == 1, "nasceu segunda linha em aberto")
    _garante(d.valor == Decimal("850.00") and d.aprovada_em is None, f"não voltou a aguardar {d}")
    lin = _vagas(eid)["Linguine"]  # 250 lançado + 50 pago
    _assign("cast", lin.id, lin.talent_id, 350)
    difs = _difs(lin.id)
    _garante(len(difs) == 2, f"{len(difs)} diferenças do Linguine")
    _garante(difs[0].payment_status == "pago" and difs[0].valor == Decimal("50.00"), "a paga mudou")
    _garante(difs[1].payment_status == "nao_pago" and difs[1].valor == Decimal("50.00"), "delta")


def c7_volta_ao_que_saiu() -> None:
    eid = estado["a"]
    lin = _vagas(eid)["Linguine"]
    _assign("cast", lin.id, lin.talent_id, 300)
    _garante(_aberta(lin.id) is None, "a diferença em aberto ficou")
    _garante(len(_difs(lin.id)) == 1, "a paga sumiu")
    r = _cliente("sa").patch(
        f"/api/events/{eid}", json=_corpo(eid, _personagens(eid, Remy={"cache_value": 900}))
    )
    _garante(r.status_code == 200, f"PATCH → {r.status_code} {r.get_data(as_text=True)[:300]}")
    remy = _vagas(eid)["Remy"]
    _garante(remy.cache_value == Decimal("900.00"), f"cachê {remy.cache_value}")
    _garante(not _difs(remy.id), "Editar tudo deixou diferença")
    _garante(remy.cache_lancado is None, f"lançado {remy.cache_lancado}")


def c8_desce() -> None:
    eid = estado["a"]
    _situacao(eid, "Colette", "pago")
    col = _vagas(eid)["Colette"]
    resp = _assign("cast", col.id, col.talent_id, 200)
    _garante(not _difs(col.id), "nasceu diferença na descida")
    _garante(frase_pago_a_mais("pago", "50,00") in _warnings(resp), f"{_warnings(resp)}")
    dados = _planilha("sa", _mes(eid))
    item = _item(dados, "cache", col.id)
    _garante(item["amount"] == 250.0 and item.get("pago_a_mais") == 50.0, f"item {item}")
    bloco = [a for a in dados["alteracoes_pendentes"] if a["event_role_id"] == col.id]
    _garante(bloco and bloco[0].get("pago_a_mais") == 50.0, f"bloco {bloco}")
    lin = _vagas(eid)["Linguine"]  # 250 + 50 pagos
    _assign("cast", lin.id, lin.talent_id, 280)
    item = _item(_planilha("sa", _mes(eid)), "cache", lin.id)
    _garante(item.get("pago_a_mais") == 20.0 and _aberta(lin.id) is None, f"item {item}")
    r = _cliente("sa").post(f"/api/financeiro/alteracoes-de-cache/{bloco[0]['id']}/conferido")
    _garante(r.status_code == 200, f"conferido → {r.status_code}")


def c9_troca_tira_exclui() -> None:
    eid = estado["a"]
    t = estado["t"]
    lin = _vagas(eid)["Linguine"]  # 280, 250 + 50 pagos
    _assign("cast", lin.id, lin.talent_id, 330)
    _garante(_aberta(lin.id).valor == Decimal("30.00"), "diferença de 30")
    _assign("cast", lin.id, t[4], 330)
    _garante(_aberta(lin.id) is None, "a em aberto ficou depois da troca")
    pagas = [d for d in _difs(lin.id) if d.payment_status == "pago"]
    _garante(len(pagas) == 1 and pagas[0].talento_id == lin.talent_id, "a paga sumiu")
    alt = [a for a in _alteracoes(eid) if a.event_role_id == lin.id][-1]
    _garante(alt.tipo == "pessoa_trocada" and alt.valor_antes == Decimal("300.00"), f"368 {alt}")
    depois = _vagas(eid)["Linguine"]
    _garante(depois.cache_lancado is None and depois.payment_status == "nao_pago", f"{depois}")
    item = _item(_planilha("fin", _mes(eid)), "diferenca_cache", pagas[0].id)
    _garante(item and item["status"] == "pago", "a paga saiu da Planilha")

    _situacao(eid, "Skinner", "pago")
    sk = _vagas(eid)["Skinner"]
    _assign("cast", sk.id, sk.talent_id, 400)
    _garante(_aberta(sk.id) is not None, "Skinner sem diferença")
    _assign("cast", sk.id, None, 400)
    _garante(_aberta(sk.id) is None, "a em aberto ficou depois de tirar")
    alt = [a for a in _alteracoes(eid) if a.event_role_id == sk.id][-1]
    _garante(alt.tipo == "pessoa_tirada" and alt.valor_antes == Decimal("300.00"), f"368 {alt}")

    remy = _vagas(eid)["Remy"]  # No banco, 900, sem lançado
    _assign("cast", remy.id, remy.talent_id, 1000)
    dif_id = _aberta(remy.id).id
    r = _cliente("cast").delete(f"/api/roles/{remy.id}")
    _garante(r.status_code == 200, f"DELETE → {r.status_code} {r.get_data(as_text=True)[:200]}")
    _garante(not _no_banco("SELECT 1 FROM diferencas_de_cache WHERE id = :i", i=dif_id), "ficou")
    excl = [a for a in _alteracoes(eid) if a.tipo == "vaga_excluida"]
    _garante(excl and excl[-1].valor_antes == Decimal("900.00"), f"368 {excl}")


def c10_superadmin_altera() -> None:
    eid = estado["b"]
    _situacao(eid, "Emile", "pago")
    em = _vagas(eid)["Emile"]
    resp = _assign("sa", em.id, em.talent_id, 350)
    d = _aberta(em.id)
    _garante(d and d.valor == Decimal("50.00"), f"diferença {d}")
    _garante(d.aprovada_em is not None and d.aprovada_por == estado["sa"], "não nasceu aprovada")
    _garante(frase_aprovada("pago", "50,00") in _warnings(resp), f"{_warnings(resp)}")
    estado["d_emile"] = d.id


def c12_atrasados_e_portal() -> None:
    eid = estado["b"]
    em = _vagas(eid)["Emile"]
    dados = _planilha("fin", now_sp().strftime("%Y-%m"))
    item = _item(dados, "diferenca_cache", estado["d_emile"])
    _garante(item is not None and item.get("de_mes_anterior"), f"atrasados {item}")
    from app.talent_portal import portal_ops

    with app.app_context():
        hist = portal_ops.get_historico(db.session.get(Talent, em.talent_id))
    vaga = next((i for i in hist["items"] if i["role_id"] == em.id), None)
    _garante(vaga is not None, "vaga fora do histórico do portal")
    _garante(
        vaga.get("cache_recebido") == 300.0 and vaga.get("cache_a_receber") == 50.0,
        f"portal {vaga.get('cache_recebido')} / {vaga.get('cache_a_receber')}",
    )
    estado["hist_pend"] = hist["totals"]["pending"]


def c11_nao_e_custo() -> None:
    eid = estado["b"]
    cliente = _cliente("sa")

    def dre() -> dict:
        r = cliente.get("/api/financeiro/dashboard?period=mes_anterior")
        _garante(r.status_code == 200, f"dashboard → {r.status_code}")
        return r.get_json()

    antes = dre()
    for s in ("no_banco", "pago"):
        r = _set_status("fin", "diferenca_cache", estado["d_emile"], s)
        _garante(r.status_code == 200, f"{s} → {r.status_code}")
    depois = dre()
    _garante(antes == depois, "a DRE mudou ao pagar a diferença")
    em = _vagas(eid)["Emile"]
    from app.talent_portal import portal_ops

    with app.app_context():
        hist = portal_ops.get_historico(db.session.get(Talent, em.talent_id))
    vaga = next(i for i in hist["items"] if i["role_id"] == em.id)
    _garante(vaga["cache_recebido"] == 350.0 and vaga["cache_a_receber"] == 0.0, f"portal {vaga}")
    _garante(abs(hist["totals"]["pending"] - (estado["hist_pend"] - 50)) < 0.005, "total a receber")


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def limpar() -> None:
    ids = [
        r[0]
        for r in _no_banco(
            "SELECT id FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
        )
    ]
    for eid in ids:
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'alteracao_de_cache' AND entity_id IN "
                "(SELECT id FROM alteracoes_de_cache WHERE event_id = :i)"
            ),
            {"i": eid},
        )
        db.session.execute(text("DELETE FROM alteracoes_de_cache WHERE event_id = :i"), {"i": eid})
        db.session.execute(text("DELETE FROM diferencas_de_cache WHERE event_id = :i"), {"i": eid})
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'calendar_event' AND entity_id = :i"
            ),
            {"i": eid},
        )
        for tabela in ("commission_payments", "event_logs", "event_roles", "event_clients"):
            db.session.execute(text(f"DELETE FROM {tabela} WHERE event_id = :i"), {"i": eid})
    db.session.commit()
    for eid in ids:
        db.session.execute(text("DELETE FROM calendar_events WHERE id = :i"), {"i": eid})
    db.session.commit()
    db.session.execute(text("DELETE FROM audit_logs WHERE actor_name LIKE :p"), {"p": f"{PREFIX}%"})
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    with app.app_context():
        _garante(
            app.config.get("MAIL_SUPPRESS_SEND") is True,
            "MAIL_SUPPRESS_SEND desligado — convite iria a talento real",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        estado["fin"] = _usuario("fin", RoleName.FINANCEIRO)
        talentos = [
            t.id for t in Talent.query.filter_by(status="active").order_by(Talent.id).limit(5).all()
        ]
        _garante(len(talentos) == 5, "o espelho precisa de 5 talentos ativos")
        estado["t"] = t = talentos
        hoje = now_sp().date()
        futuro = datetime.combine(hoje + timedelta(days=60), datetime.min.time()).replace(hour=15)
        mes_passado = (hoje.replace(day=1) - timedelta(days=1)).replace(day=10)
        passado = datetime.combine(mes_passado, datetime.min.time()).replace(hour=15)
        estado["a"] = _evento(
            TITULO_A,
            futuro,
            [
                ("Linguine", t[0], "250"),
                ("Remy", t[1], "900"),
                ("Colette", t[2], "250"),
                ("Skinner", t[3], "300"),
            ],
        )
        estado["b"] = _evento(TITULO_B, passado, [("Emile", t[0], "300")])


def main() -> int:
    print("verify_383 — diferença de cachê já pago")
    try:
        preparar()
        cenario("1  sobe vaga Paga: diferença aguardando", c1_sobe_vaga_paga)
        cenario("2  Financeiro não aprova (403)", c2_financeiro_nao_aprova)
        cenario("2b não marca No banco sem aprovação (409)", c2b_nao_marca_sem_aprovar)
        cenario("3  Superadmin aprova", c3_superadmin_aprova)
        cenario("4  Financeiro paga a diferença", c4_paga_a_diferenca)
        cenario("5  sobe vaga No banco (900 → 1.650)", c5_sobe_vaga_no_banco)
        cenario("6  subidas seguidas", c6_subidas_seguidas)
        cenario("7  volta ao que saiu (card e Editar tudo)", c7_volta_ao_que_saiu)
        cenario("8  desce: pago a mais", c8_desce)
        cenario("9  troca, tira e exclui", c9_troca_tira_exclui)
        cenario("10 Superadmin altera: nasce aprovada", c10_superadmin_altera)
        cenario("12 atrasados e portal", c12_atrasados_e_portal)
        cenario("11 a diferença não é custo", c11_nao_e_custo)
    finally:
        with app.app_context():
            limpar()
        resto = (
            _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0]
            + _no_banco(
                "SELECT count(*) FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
            )[0][0]
        )
        resultados.append(("13 limpeza", resto == 0, f"{resto} restos"))
        print(f"  {'OK   ' if resto == 0 else 'FALHA'}  13 limpeza")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, msg in falhas:
        print(f"  ✗ {nome}: {msg}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
