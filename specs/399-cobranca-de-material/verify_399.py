"""Verificação da feature 399 — cobrar da pessoa o material que ela perdeu ou danificou.

Cenários (spec §Verificação; a ordem de execução segue o saldo, não o número):
 1. Figurino registra: nasce aguardando, saldo = valor, Planilha intocada; foto entra e sai.
 2. Figurino, Casting e Financeiro tentam aprovar: 403.                 (cenário que DEVE recusar)
 3. Superadmin altera o valor e aprova; a que ele registra nasce aprovada.
 4. Planilha com a cobrança em aberto: desconto previsto, valor a pagar e totais líquidos; quem não
    tem cobrança sai com o item idêntico ao de antes.
 5. Marcar No banco: lançamento gravado, saldo cai, cachê e DRE iguais ao centavo.
 6. Marcar com o desconto visto diferente do atual: 409, nada gravado.   (cenário que DEVE recusar)
 7. Voltar a Não pago: lançamento desfeito, saldo volta.
 8. Saldo menor que dois descontos: 150, 50 e zero; quitada ao gravar o segundo.
 9. "O cachê inteiro" e cachê menor que o valor por cachê: a pagar R$ 0,00, marcável.
10. Pagamento direto com comprovante; excluir reabre.
11. Pagamento maior que o saldo; pagamento sem comprovante: 400.         (cenário que DEVE recusar)
14. Portal: a dona lê e dá ciência; outro talento recebe 404.           (o segundo DEVE recusar)
12. Superadmin cancela com motivo; Financeiro não cancela; sem motivo não cancela.
13. Lote: duas vagas da mesma pessoa; a que divergiu fica de fora.
15. Marcações simultâneas: a soma nunca passa do saldo.
16. Vaga Paga com desconto tem a pessoa trocada e é excluída: o lançamento fica.
17. Comercial (e Marketing) leem e criam: 403.                          (cenário que DEVE recusar)
18. Limpeza.

Dublês: Google Agenda e Maps no-op; e-mail suprimido (conferido no início). Eventos descartáveis da
plataforma (`google_event_id` com o prefixo, como nos verifies da 368 e da 383): o sync do Google não
os toca. Talentos descartáveis — o desconto previsto alcança todo cachê Não pago da pessoa, então
talento real do espelho não serve. Requisições FORA do `app_context`; toda escrita conferida por
conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\399-cobranca-de-material\\verify_399.py

`--manter` deixa os dados no banco (para a conferência de tela); rodar de novo sem a opção limpa.
"""

from __future__ import annotations

import io
import os
import sys
import threading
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
from app.storage import caminho_local, delete_file  # noqa: E402

PREFIX = "__v399_"
SENHA = "verify-399-senha"
MANTER = "--manter" in sys.argv
BASE = "/api/cobrancas-de-material"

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


def _talento(chave: str, nome: str) -> int:
    t = Talent(
        full_name=f"{PREFIX} {nome}",
        email_contact=_email(f"t{chave}"),
        status="active",
        source="verify",
        pix_key=_email(f"t{chave}"),
        pix_key_type="E-mail",
        must_change_password=False,
        terms_accepted_at=now_sp(),
    )
    t.set_password(SENHA)
    db.session.add(t)
    db.session.commit()
    return t.id


_clientes: dict = {}


def _cliente(chave: str):
    if chave not in _clientes:
        c = app.test_client()
        r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
        _clientes[chave] = c
    return _clientes[chave]


def _portal(chave: str):
    nome = f"portal:{chave}"
    if nome not in _clientes:
        c = app.test_client()
        r = c.post("/api/portal/auth/login", json={"login": _email(f"t{chave}"), "password": SENHA})
        _garante(r.status_code == 200, f"login do portal {chave} → {r.status_code}")
        _clientes[nome] = c
    return _clientes[nome]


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
                invite_status="accepted",
            )
        )
    db.session.commit()
    return ev.id


def _vaga(nome: str):
    linhas = _no_banco(
        "SELECT r.id, r.talent_id, r.cache_value, r.payment_status, r.event_id FROM event_roles r "
        "JOIN calendar_events e ON e.id = r.event_id "
        "WHERE e.google_event_id LIKE :p AND r.character_name = :n",
        p=f"{PREFIX}%",
        n=nome,
    )
    _garante(len(linhas) == 1, f"{len(linhas)} vagas {nome}")
    return linhas[0]


def _mes(eid: int) -> str:
    with app.app_context():
        return db.session.get(CalendarEvent, eid).start_at.strftime("%Y-%m")


def _planilha(mes: str, chave: str = "fin") -> dict:
    r = _cliente(chave).get(f"/api/financeiro/pagamentos?month={mes}")
    _garante(r.status_code == 200, f"planilha ({chave}) → {r.status_code}")
    return r.get_json()


def _item(nome: str, chave: str = "fin") -> dict:
    v = _vaga(nome)
    dados = _planilha(_mes(v.event_id), chave)
    item = next((i for i in dados["items"] if i["type"] == "cache" and i["id"] == v.id), None)
    _garante(item is not None, f"{nome} fora da Planilha")
    return item


def _desconto(item: dict) -> float:
    return float((item.get("desconto_material") or {}).get("valor") or 0)


def _set_status(nome: str, status: str, esperado: float | None = None, chave: str = "fin"):
    corpo = {"item_type": "cache", "item_id": _vaga(nome).id, "status": status}
    if esperado is not None:
        corpo["desconto_esperado"] = esperado
    return _cliente(chave).post("/api/financeiro/pagamentos/set-status", json=corpo)


def _marca(nome: str, status: str, esperado: float | None = None) -> None:
    r = _set_status(nome, status, esperado)
    _garante(
        r.status_code == 200, f"{nome} → {status}: {r.status_code} {r.get_data(as_text=True)[:200]}"
    )
    _garante(_vaga(nome).payment_status == status, f"{nome} não ficou {status}")


def _lote(status: str, vagas: list[tuple[str, float | None]], chave: str = "fin") -> dict:
    ids = [_vaga(n).id for n, _ in vagas]
    descontos = [
        {"id": _vaga(n).id, "desconto_esperado": esp} for n, esp in vagas if esp is not None
    ]
    r = _cliente(chave).post(
        "/api/financeiro/pagamentos/bulk-action",
        json={"action": status, "role_ids": ids, "role_descontos": descontos},
    )
    _garante(r.status_code == 200, f"lote → {r.status_code} {r.get_data(as_text=True)[:200]}")
    return r.get_json()


def _criar(chave: str, **campos):
    corpo = {
        "talento_id": estado["ana"],
        "material": "Capa da Rainha",
        "tipo": "perdido",
        "valor": 600,
        "forma": "desconto_cache",
        "valor_por_cache": 150,
    }
    corpo.update(campos)
    return _cliente(chave).post(BASE, json=corpo)


def _detalhe(cid: int, chave: str = "fin") -> dict:
    r = _cliente(chave).get(f"{BASE}/{cid}")
    _garante(r.status_code == 200, f"detalhe ({chave}) → {r.status_code}")
    return r.get_json()


def _cobranca(cid: int):
    linhas = _no_banco("SELECT * FROM cobrancas_de_material WHERE id = :i", i=cid)
    return linhas[0] if linhas else None


def _lancamentos(cid: int) -> list:
    return _no_banco(
        "SELECT id, tipo, valor, event_role_id, evento_titulo, personagem, comprovante "
        "FROM cobranca_material_lancamentos WHERE cobranca_id = :i ORDER BY id",
        i=cid,
    )


def _quitado(cid: int) -> Decimal:
    return sum((linha.valor for linha in _lancamentos(cid)), Decimal("0"))


def _codigo(resp) -> str | None:
    return ((resp.get_json() or {}).get("error") or {}).get("code")


def _campos(resp) -> dict:
    return ((resp.get_json() or {}).get("error") or {}).get("fields") or {}


def _png() -> io.BytesIO:
    from PIL import Image

    buf = io.BytesIO()
    Image.new("RGB", (8, 8), "red").save(buf, "PNG")
    buf.seek(0)
    return buf


def _pdf() -> io.BytesIO:
    return io.BytesIO(b"%PDF-1.4\n% verify 399\n%%EOF\n")


def _pagar(cid: int, valor: str, com_comprovante: bool = True, chave: str = "fin"):
    dados: dict = {"valor": valor, "data": now_sp().date().isoformat()}
    if com_comprovante:
        dados["comprovante"] = (_pdf(), "comprovante.pdf")
    return _cliente(chave).post(
        f"{BASE}/{cid}/pagamentos", data=dados, content_type="multipart/form-data"
    )


def _dre() -> dict:
    r = _cliente("sa").get("/api/financeiro/dashboard?period=mes_anterior")
    _garante(r.status_code == 200, f"dashboard → {r.status_code}")
    return r.get_json()


def _acha_vaga(dados, role_id: int) -> dict | None:
    """Procura, em qualquer nível do payload do Portal, o dicionário da vaga."""
    if isinstance(dados, dict):
        if dados.get("role_id") == role_id:
            return dados
        dados = list(dados.values())
    if isinstance(dados, list):
        for parte in dados:
            achado = _acha_vaga(parte, role_id)
            if achado is not None:
                return achado
    return None


def _em_paralelo(*fns: Callable[[], object]) -> list:
    barreira = threading.Barrier(len(fns))
    saidas: list = [None] * len(fns)

    def roda(i: int, fn: Callable[[], object]) -> None:
        barreira.wait()
        try:
            saidas[i] = fn()
        except Exception as exc:  # noqa: BLE001 — a falha de uma linha é resultado do cenário
            saidas[i] = exc

    linhas = [threading.Thread(target=roda, args=(i, fn)) for i, fn in enumerate(fns)]
    for linha in linhas:
        linha.start()
    for linha in linhas:
        linha.join(timeout=60)
    return saidas


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1_figurino_registra() -> None:
    r = _criar("fig", event_id=estado["e0"])
    _garante(r.status_code == 201, f"criar → {r.status_code} {r.get_data(as_text=True)[:300]}")
    c = r.get_json()
    estado["c1"] = cid = c["id"]
    _garante(c["situacao"] == "aguardando_aprovacao", f"situação {c['situacao']}")
    _garante(c["saldo"] == 600.0 and c["quitado"] == 0.0, f"saldo {c['saldo']}")
    linha = _cobranca(cid)
    _garante(linha is not None and linha.aprovada_em is None, "não gravou aguardando")
    _garante(linha.autor_id == estado["fig"] and linha.talento_id == estado["ana"], "autor/pessoa")
    _garante(linha.evento_titulo and linha.evento_data is not None, "evento não foi guardado")
    lista = _cliente("fig").get(f"{BASE}?situacao=aguardando_aprovacao").get_json()
    _garante(any(i["id"] == cid for i in lista["items"]), "fora da lista")
    _garante(lista["totais"]["aguardando"] >= 600.0, f"totais {lista['totais']}")
    _garante(lista["pode"]["aprovar"] is False, "Figurino aparece podendo aprovar")
    item = _item("Moana")
    _garante(
        item["amount"] == 400.0 and not item.get("desconto_material"), f"Planilha tocada {item}"
    )
    avisos = _no_banco(
        "SELECT user_id FROM notifications WHERE entity_type = 'cobranca_de_material' "
        "AND entity_id = :i",
        i=cid,
    )
    _garante(estado["sa"] in {a.user_id for a in avisos}, "Superadmin não foi avisado")
    _garante(estado["fig"] not in {a.user_id for a in avisos}, "o autor foi avisado")

    r = _criar("fig", material="")
    _garante(r.status_code == 400 and "material" in _campos(r), f"sem material → {r.status_code}")
    r = _criar("fig", valor=0)
    _garante(r.status_code == 400 and "valor" in _campos(r), f"valor zero → {r.status_code}")
    r = _criar("fig", talento_id=estado["bia"], event_id=estado["e0"])
    _garante(r.status_code == 400 and "event_id" in _campos(r), f"evento alheio → {r.status_code}")

    r = _cliente("fig").patch(f"{BASE}/{cid}", json={"observacao": "Sumiu no camarim."})
    _garante(r.status_code == 200, f"autor altera → {r.status_code}")
    r = _cliente("cast").patch(f"{BASE}/{cid}", json={"observacao": "x"})
    _garante(r.status_code == 403, f"quem não é autor alterou → {r.status_code}")

    r = _cliente("fig").post(
        f"{BASE}/{cid}/fotos",
        data={"foto": (_png(), "capa.png")},
        content_type="multipart/form-data",
    )
    _garante(r.status_code == 200, f"foto → {r.status_code} {r.get_data(as_text=True)[:200]}")
    fotos = r.get_json()["fotos"]
    _garante(len(fotos) == 1 and fotos[0].startswith("/uploads/cobrancas_material/"), f"{fotos}")
    _garante(_cliente("fig").get(fotos[0]).status_code == 200, "Figurino não abre a foto")
    _garante(_cliente("com").get(fotos[0]).status_code != 200, "Comercial abriu a foto")
    r = _cliente("fig").delete(f"{BASE}/{cid}/fotos", json={"url": fotos[0]})
    _garante(
        r.status_code == 200 and r.get_json()["fotos"] == [], f"remover foto → {r.status_code}"
    )


def c2_so_superadmin_aprova() -> None:
    for chave in ("fig", "cast", "fin"):
        r = _cliente(chave).post(f"{BASE}/{estado['c1']}/aprovar", json={"valor": 600})
        _garante(r.status_code == 403, f"{chave} aprovou → {r.status_code}")
    _garante(_cobranca(estado["c1"]).aprovada_em is None, "ficou aprovada")


def c3_superadmin_aprova() -> None:
    cid = estado["c1"]
    r = _cliente("sa").post(f"{BASE}/{cid}/aprovar", json={"valor": 500})
    _garante(r.status_code == 200, f"aprovar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    c = r.get_json()
    _garante(c["situacao"] == "em_aberto" and c["saldo"] == 500.0, f"{c['situacao']} {c['saldo']}")
    _garante(c["aprovada_por_nome"] == f"{PREFIX}sa" and c["aprovada_em"], "quem/quando")
    linha = _cobranca(cid)
    _garante(linha.valor == Decimal("500.00") and linha.aprovada_por == estado["sa"], "banco")
    r = _cliente("sa").post(f"{BASE}/{cid}/aprovar", json={"valor": 500})
    _garante(
        r.status_code == 409 and _codigo(r) == "ja_aprovada", f"2ª aprovação → {r.status_code}"
    )
    r = _cliente("sa").delete(f"{BASE}/{cid}")
    _garante(r.status_code == 409, f"excluiu aprovada → {r.status_code}")

    r = _criar(
        "sa",
        talento_id=estado["bia"],
        material="Tiara",
        tipo="danificado",
        valor=80,
        forma="pagamento_direto",
        valor_por_cache=None,
    )
    _garante(r.status_code == 201, f"Superadmin cria → {r.status_code}")
    c2 = r.get_json()
    estado["c2"] = c2["id"]
    _garante(c2["situacao"] == "em_aberto" and c2["aprovada_em"], f"não nasceu aprovada: {c2}")

    r = _criar("fig", material="Coroa")
    _garante(r.status_code == 201, "segunda aguardando")
    aguardando = r.get_json()["id"]
    r = _cliente("fig").delete(f"{BASE}/{aguardando}")
    _garante(r.status_code == 204, f"autor exclui aguardando → {r.status_code}")
    _garante(_cobranca(aguardando) is None, "a aguardando ficou no banco")


def c4_planilha_previsto() -> None:
    cid = estado["c1"]
    esperado = {"Moana": (150.0, 250.0), "Tiana": (150.0, 250.0), "Rapunzel": (150.0, 250.0)}
    for nome, (desconto, a_pagar) in esperado.items():
        item = _item(nome)
        _garante(item["amount"] == a_pagar, f"{nome} a pagar {item['amount']}")
        _garante(item.get("cache_cheio") == 400.0, f"{nome} cheio {item.get('cache_cheio')}")
        d = item.get("desconto_material") or {}
        _garante(d.get("valor") == desconto and d.get("previsto") is True, f"{nome} desconto {d}")
        _garante(d["cobrancas"][0]["id"] == cid, f"{nome} cobrança {d}")
    bela = _item("Bela")  # saldo 500 − 3 × 150 = 50; o cachê dela é 100
    _garante(bela["amount"] == 50.0 and _desconto(bela) == 50.0, f"Bela {bela['amount']}")
    _garante(not _item("Ariel").get("desconto_material"), "Ariel com desconto além do saldo")
    # Forma "Pagamento direto" não desconta cachê (Bia), e o item dela sai como antes da 399.
    _garante(_item("Naveen") == estado["naveen_antes"], "item sem desconto mudou de formato")

    dados = _planilha(_mes(estado["e1"]))
    soma = sum(i["amount"] for i in dados["items"] if i["status"] != "aguardando_aprovacao")
    _garante(abs(dados["totals"]["total"] - soma) < 0.005, "total não soma o valor a pagar")
    _garante(
        abs(dados["totals"].get("desconto_material", 0) - 350.0) < 0.005,
        f"totals.desconto_material {dados['totals'].get('desconto_material')}",
    )
    r = _cliente("fin").get(f"/api/financeiro/pagamentos/export?month={_mes(estado['e1'])}")
    csv_txt = r.get_data(as_text=True)
    _garante(r.status_code == 200 and "Desconto de material" in csv_txt.splitlines()[0], "CSV")
    tiana = next(linha for linha in csv_txt.splitlines() if ",Tiana," in linha)
    _garante(",250.00," in tiana and tiana.rstrip().endswith("150.00"), f"CSV da Tiana: {tiana}")


def c5_marcar_no_banco() -> None:
    cid = estado["c1"]
    _marca("Moana", "no_banco", 150)
    lancs = _lancamentos(cid)
    _garante(len(lancs) == 1, f"{len(lancs)} lançamentos")
    lanc = lancs[0]
    _garante(lanc.tipo == "desconto" and lanc.valor == Decimal("150.00"), f"{lanc}")
    _garante(lanc.event_role_id == _vaga("Moana").id and lanc.personagem == "Moana", f"{lanc}")
    _garante(bool(lanc.evento_titulo), "evento não guardado no lançamento")
    det = _detalhe(cid)
    _garante(det["quitado"] == 150.0 and det["saldo"] == 350.0, f"saldo {det['saldo']}")
    _garante(len(det.get("lancamentos") or []) == 1, "Financeiro sem o histórico")
    _garante("lancamentos" not in _detalhe(cid, "fig"), "Figurino recebeu o histórico")
    _garante(_vaga("Moana").cache_value == Decimal("400.00"), "o cachê da vaga mudou")
    item = _item("Moana")
    _garante(item["status"] == "no_banco" and item["amount"] == 250.0, f"item {item}")
    _garante(
        (item["desconto_material"] or {}).get("previsto") is False, "gravado veio como previsto"
    )
    # Custo é o cachê cheio: a DRE é a mesma de quando a vaga foi ao banco sem cobrança nenhuma.
    _garante(_dre() == estado["dre_no_banco"], "a DRE mudou com o desconto")


def c6_desconto_mudou() -> None:
    antes = len(_lancamentos(estado["c1"]))
    r = _set_status("Tiana", "no_banco", 100)
    _garante(
        r.status_code == 409 and _codigo(r) == "desconto_mudou",
        f"esperado errado → {r.status_code}",
    )
    r = _set_status("Tiana", "no_banco")  # tela antiga: sem o campo
    _garante(
        r.status_code == 409 and _codigo(r) == "desconto_mudou", f"sem o campo → {r.status_code}"
    )
    r = _cliente("sa").post(
        f"/api/roles/{_vaga('Tiana').id}/payment-status", json={"payment_status": "pago"}
    )
    _garante(
        r.status_code == 409 and _codigo(r) == "desconto_material",
        f"página do evento → {r.status_code} {r.get_data(as_text=True)[:200]}",
    )
    _garante(_vaga("Tiana").payment_status == "nao_pago", "a vaga mudou")
    _garante(len(_lancamentos(estado["c1"])) == antes, "gravou lançamento na recusa")


def c7_volta_a_nao_pago() -> None:
    cid = estado["c1"]
    _marca("Moana", "nao_pago")
    _garante(not _lancamentos(cid), "o lançamento ficou")
    _garante(_detalhe(cid)["saldo"] == 500.0, "o saldo não voltou")
    item = _item("Moana")
    _garante(item["amount"] == 250.0 and item["desconto_material"]["previsto"] is True, f"{item}")
    # A página do evento desfaz o desconto gravado ao devolver a vaga a Não pago.
    _marca("Moana", "pago", 150)
    r = _cliente("sa").post(
        f"/api/roles/{_vaga('Moana').id}/payment-status", json={"payment_status": "nao_pago"}
    )
    _garante(r.status_code == 200, f"página do evento → {r.status_code}")
    _garante(not _lancamentos(cid), "a página do evento deixou o lançamento")
    _marca("Moana", "pago", 150)
    _garante(_detalhe(cid)["saldo"] == 350.0, "saldo depois de pagar de novo")


def c8_saldo_menor_que_dois_descontos() -> None:
    cid = estado["c1"]
    r = _cliente("fin").patch(f"{BASE}/{cid}", json={"valor": 350})
    _garante(r.status_code == 403, f"Financeiro alterou o valor total → {r.status_code}")
    r = _cliente("sa").patch(f"{BASE}/{cid}", json={"valor": 100})
    _garante(r.status_code == 400 and "valor" in _campos(r), f"abaixo do quitado → {r.status_code}")
    r = _cliente("sa").patch(f"{BASE}/{cid}", json={"valor": 350})
    _garante(
        r.status_code == 200 and r.get_json()["saldo"] == 200.0, f"novo valor → {r.status_code}"
    )
    _garante(_desconto(_item("Tiana")) == 150.0, "primeiro: 150")
    _garante(_desconto(_item("Rapunzel")) == 50.0, "segundo: 50")
    _garante(_desconto(_item("Bela")) == 0.0 and _item("Bela")["amount"] == 100.0, "terceiro: zero")

    r = _cliente("fin").patch(f"{BASE}/{cid}", json={"valor_por_cache": 100})
    _garante(r.status_code == 200, f"Financeiro altera o valor por cachê → {r.status_code}")
    _garante(_desconto(_item("Tiana")) == 100.0 and _desconto(_item("Rapunzel")) == 100.0, "refez")
    _garante(_quitado(cid) == Decimal("150.00"), "o gravado mudou ao alterar o combinado")
    r = _cliente("fin").patch(f"{BASE}/{cid}", json={"valor_por_cache": 150})
    _garante(r.status_code == 200, "volta a 150")

    _marca("Tiana", "pago", 150)
    _garante(_detalhe(cid)["situacao"] == "em_aberto", "quitou cedo")
    _marca("Rapunzel", "pago", 50)
    det = _detalhe(cid)
    _garante(
        det["situacao"] == "quitada" and det["saldo"] == 0.0, f"{det['situacao']} {det['saldo']}"
    )
    _garante(_quitado(cid) == Decimal("350.00"), f"quitado {_quitado(cid)}")
    _garante(not _item("Bela").get("desconto_material"), "quitada ainda desconta")


def c9_cache_inteiro() -> None:
    r = _criar("sa", material="Espada", valor=250, valor_por_cache=None)
    _garante(r.status_code == 201, f"criar → {r.status_code}")
    estado["c3"] = cid = r.get_json()["id"]
    bela = _item("Bela")
    _garante(bela["amount"] == 0.0 and bela["cache_cheio"] == 100.0, f"Bela {bela['amount']}")
    _garante(_desconto(bela) == 100.0, "cachê inteiro")
    _garante(_desconto(_item("Ariel")) == 150.0, "o resto do saldo vai para o cachê seguinte")
    r = _cliente("fin").patch(f"{BASE}/{cid}", json={"valor_por_cache": 150})
    _garante(r.status_code == 200, "valor por cachê maior que o cachê")
    _garante(_item("Bela")["amount"] == 0.0 and _desconto(_item("Bela")) == 100.0, "cachê menor")
    _marca("Bela", "pago", 100)  # linha a pagar R$ 0,00 marca e grava o desconto
    _garante(_quitado(cid) == Decimal("100.00"), "desconto da linha zerada não gravou")
    _garante(_detalhe(cid)["saldo"] == 150.0, "saldo")


def c10_pagamento_direto() -> None:
    cid = estado["c3"]
    r = _pagar(cid, "150,00")
    _garante(r.status_code == 201, f"pagamento → {r.status_code} {r.get_data(as_text=True)[:300]}")
    det = r.get_json()
    _garante(det["situacao"] == "quitada" and det["saldo"] == 0.0, f"{det['situacao']}")
    pagamento = next(linha for linha in _lancamentos(cid) if linha.tipo == "pagamento")
    _garante(
        pagamento.valor == Decimal("150.00") and pagamento.event_role_id is None, f"{pagamento}"
    )
    url = pagamento.comprovante
    _garante(url and url.startswith("/uploads/cobrancas_material_comprovantes/"), f"{url}")
    with app.app_context():
        _garante(os.path.exists(caminho_local(url) or ""), "comprovante fora do disco")
    _garante(_cliente("fin").get(url).status_code == 200, "Financeiro não abre o comprovante")
    _garante(_cliente("fig").get(url).status_code != 200, "Figurino abriu o comprovante")
    _garante(not _item("Ariel").get("desconto_material"), "quitada ainda prevê desconto")

    desconto = next(linha for linha in _lancamentos(cid) if linha.tipo == "desconto")
    r = _cliente("fin").delete(f"{BASE}/{cid}/pagamentos/{desconto.id}")
    _garante(
        r.status_code == 409 and _codigo(r) == "e_desconto", f"excluiu desconto → {r.status_code}"
    )
    r = _cliente("fig").delete(f"{BASE}/{cid}/pagamentos/{pagamento.id}")
    _garante(r.status_code == 403, f"Figurino excluiu pagamento → {r.status_code}")
    r = _cliente("fin").delete(f"{BASE}/{cid}/pagamentos/{pagamento.id}")
    _garante(r.status_code == 200, f"excluir pagamento → {r.status_code}")
    det = r.get_json()
    _garante(
        det["situacao"] == "em_aberto" and det["saldo"] == 150.0, f"não reabriu: {det['saldo']}"
    )
    _garante(_desconto(_item("Ariel")) == 150.0, "o previsto não voltou")


def c11_pagamento_recusado() -> None:
    cid = estado["c3"]
    antes = len(_lancamentos(cid))
    r = _pagar(cid, "200,00")
    _garante(r.status_code == 400 and "valor" in _campos(r), f"acima do saldo → {r.status_code}")
    r = _pagar(cid, "50,00", com_comprovante=False)
    _garante(
        r.status_code == 400 and "comprovante" in _campos(r), f"sem comprovante → {r.status_code}"
    )
    r = _pagar(cid, "50,00", chave="fig")
    _garante(r.status_code == 403, f"Figurino registrou pagamento → {r.status_code}")
    _garante(len(_lancamentos(cid)) == antes, "gravou lançamento na recusa")


def c14_portal() -> None:
    r = _criar("fig", material="Luva")  # aguardando: a pessoa não vê
    aguardando = r.get_json()["id"]
    estado["aguardando"] = aguardando
    r = _portal("ana").get("/api/portal/cobrancas-de-material")
    _garante(r.status_code == 200, f"portal → {r.status_code} {r.get_data(as_text=True)[:200]}")
    dados = r.get_json()
    ids = {i["id"] for i in dados["items"]}
    _garante({estado["c1"], estado["c3"]} <= ids, f"cobranças da dona: {ids}")
    _garante(aguardando not in ids and estado["c2"] not in ids, "viu o que não é dela")
    c3 = next(i for i in dados["items"] if i["id"] == estado["c3"])
    _garante(c3["saldo"] == 150.0 and c3["quitado"] == 100.0, f"saldo no portal {c3}")
    _garante("fotos" not in c3 and "autor_nome" not in c3, "o portal expôs dado interno")
    _garante(abs(dados["em_aberto"] - 150.0) < 0.005, f"em aberto {dados['em_aberto']}")

    r = _portal("ana").post(f"/api/portal/cobrancas-de-material/{estado['c3']}/ciente")
    _garante(r.status_code == 200 and r.get_json()["ciente_em"], f"ciente → {r.status_code}")
    primeira = r.get_json()["ciente_em"]
    r = _portal("ana").post(f"/api/portal/cobrancas-de-material/{estado['c3']}/ciente")
    _garante(r.get_json()["ciente_em"] == primeira, "a segunda ciência trocou a data")
    _garante(_cobranca(estado["c3"]).ciente_em is not None, "ciência fora do banco")
    _garante(_detalhe(estado["c3"])["ciente_em"] == primeira, "a tela interna não mostra a ciência")
    r = _portal("bia").post(f"/api/portal/cobrancas-de-material/{estado['c3']}/ciente")
    _garante(r.status_code == 404, f"outro talento deu ciência → {r.status_code}")
    r = _portal("ana").post(f"/api/portal/cobrancas-de-material/{aguardando}/ciente")
    _garante(r.status_code == 404, f"ciência em cobrança aguardando → {r.status_code}")
    _garante(
        app.test_client().get("/api/portal/cobrancas-de-material").status_code == 401, "sem login"
    )

    hist = _portal("ana").get("/api/portal/historico").get_json()
    moana = _acha_vaga(hist, _vaga("Moana").id)
    _garante(moana is not None, "Moana fora do histórico")
    _garante(
        moana.get("cache_recebido") == 250.0 and moana.get("cache_descontado") == 150.0,
        f"histórico {moana.get('cache_recebido')} / {moana.get('cache_descontado')}",
    )
    agenda = _portal("ana").get("/api/portal/agenda").get_json()
    ariel = _acha_vaga(agenda, _vaga("Ariel").id)
    _garante(ariel is not None, "Ariel fora da agenda")
    _garante(ariel.get("cache_desconto_previsto") == 150.0, f"previsto {ariel}")
    _garante(ariel.get("cache_a_receber") == 400.0, f"a receber {ariel.get('cache_a_receber')}")


def c12_cancelar() -> None:
    cid = estado["c3"]
    r = _cliente("fin").post(f"{BASE}/{cid}/cancelar", json={"motivo": "A espada apareceu."})
    _garante(r.status_code == 403, f"Financeiro cancelou → {r.status_code}")
    r = _cliente("sa").post(f"{BASE}/{cid}/cancelar", json={"motivo": "  "})
    _garante(r.status_code == 400 and "motivo" in _campos(r), f"sem motivo → {r.status_code}")
    _garante(_cobranca(cid).cancelada_em is None, "cancelou na recusa")
    r = _cliente("sa").post(f"{BASE}/{cid}/cancelar", json={"motivo": "A espada apareceu."})
    _garante(r.status_code == 200, f"cancelar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    c = r.get_json()
    _garante(c["situacao"] == "cancelada" and c["cancelada_por_nome"] == f"{PREFIX}sa", f"{c}")
    _garante(not _item("Ariel").get("desconto_material"), "o previsto ficou na Planilha")
    _garante(_quitado(cid) == Decimal("100.00"), "o desconto gravado sumiu")
    r = _pagar(cid, "10,00")
    _garante(r.status_code == 409, f"pagamento em cancelada → {r.status_code}")
    r = _cliente("sa").post(f"{BASE}/{cid}/cancelar", json={"motivo": "De novo."})
    _garante(r.status_code == 409 and _codigo(r) == "encerrada", f"cancelar 2× → {r.status_code}")
    portal = _portal("ana").get("/api/portal/cobrancas-de-material").get_json()
    _garante(
        any(i["id"] == cid and i["situacao"] == "cancelada" for i in portal["items"]), "portal"
    )
    r = _cliente("sa").post(f"{BASE}/{estado['aguardando']}/cancelar", json={"motivo": "Engano."})
    _garante(r.status_code == 200, f"cancelar aguardando → {r.status_code}")
    portal = _portal("ana").get("/api/portal/cobrancas-de-material").get_json()
    _garante(
        all(i["id"] != estado["aguardando"] for i in portal["items"]),
        "cancelada antes de aprovada apareceu no portal",
    )


def c13_lote() -> None:
    cid = estado["c1"]
    resp = _lote("nao_pago", [("Tiana", None), ("Rapunzel", None)])
    _garante(resp["changed"] == 2, f"lote de volta: {resp}")
    _garante(_quitado(cid) == Decimal("150.00"), "o lote não desfez os descontos")
    _garante(_detalhe(cid)["situacao"] == "em_aberto", "a quitada não reabriu")
    resp = _lote("pago", [("Tiana", 150), ("Rapunzel", 150)])  # a Rapunzel hoje desconta 50
    _garante(resp["changed"] == 1, f"lote com divergência: {resp}")
    _garante(
        any("desconto de material" in s for s in resp["skipped"]), f"skipped {resp['skipped']}"
    )
    _garante(_vaga("Tiana").payment_status == "pago", "a certa não foi marcada")
    _garante(_vaga("Rapunzel").payment_status == "nao_pago", "a divergente foi marcada")
    resp = _lote("pago", [("Rapunzel", 50)])
    _garante(resp["changed"] == 1 and not resp["skipped"], f"lote final: {resp}")
    _garante(_quitado(cid) == Decimal("350.00"), f"quitado {_quitado(cid)}")
    _garante(_detalhe(cid)["situacao"] == "quitada", "não quitou pelo lote")


def c15_simultaneo() -> None:
    r = _criar("sa", talento_id=estado["bia"], material="Varinha", valor=200, valor_por_cache=150)
    _garante(r.status_code == 201, f"criar → {r.status_code}")
    cid = r.get_json()["id"]
    _garante(_desconto(_item("Naveen")) == 150.0 and _desconto(_item("Flynn")) == 50.0, "previsto")
    _cliente("sa")  # login na linha principal

    def marca(nome: str, esperado: float, chave: str) -> Callable[[], int]:
        return lambda: _set_status(nome, "no_banco", esperado, chave).status_code

    for rodada in range(3):
        saidas = _em_paralelo(marca("Naveen", 150, "fin"), marca("Flynn", 50, "sa"))
        _garante(saidas == [200, 200], f"rodada {rodada}: vagas diferentes → {saidas}")
        _garante(_quitado(cid) == Decimal("200.00"), f"rodada {rodada}: quitado {_quitado(cid)}")
        _lote("nao_pago", [("Naveen", None), ("Flynn", None)])
        _garante(_quitado(cid) == Decimal("0"), "o lote não desfez")

        saidas = _em_paralelo(marca("Naveen", 150, "fin"), marca("Naveen", 150, "sa"))
        _garante(all(s in (200, 409) for s in saidas) and 200 in saidas, f"clique duplo → {saidas}")
        _garante(_quitado(cid) == Decimal("150.00"), f"clique duplo gravou {_quitado(cid)}")
        _lote("nao_pago", [("Naveen", None)])

        saidas = _em_paralelo(
            marca("Naveen", 150, "fin"), lambda: _pagar(cid, "200,00", chave="sa").status_code
        )
        _garante(
            sorted(saidas) in ([200, 400], [201, 409]),
            f"rodada {rodada}: desconto × pagamento → {saidas}",
        )
        _garante(_quitado(cid) <= Decimal("200.00"), f"passou do valor: {_quitado(cid)}")
        _lote("nao_pago", [("Naveen", None)])
        for linha in _lancamentos(cid):
            if linha.tipo == "pagamento":
                r = _cliente("fin").delete(f"{BASE}/{cid}/pagamentos/{linha.id}")
                _garante(r.status_code == 200, f"limpar pagamento → {r.status_code}")
        _garante(_quitado(cid) == Decimal("0"), "sobrou lançamento entre as rodadas")
    r = _cliente("sa").post(f"{BASE}/{cid}/cancelar", json={"motivo": "Fim do cenário."})
    _garante(r.status_code == 200, "cancelar a cobrança do cenário")


def c16_troca_e_exclusao() -> None:
    cid = estado["c1"]
    tiana = _vaga("Tiana")
    r = _cliente("cast").post(
        f"/api/roles/{tiana.id}/assign", json={"talent_id": estado["cla"], "cache_value": 400}
    )
    _garante(r.status_code == 200, f"trocar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    depois = _vaga("Tiana")
    _garante(depois.talent_id == estado["cla"] and depois.payment_status == "nao_pago", f"{depois}")
    solto = [linha for linha in _lancamentos(cid) if linha.personagem == "Tiana"]
    _garante(len(solto) == 1 and solto[0].event_role_id is None, f"lançamento da troca: {solto}")
    _garante(bool(solto[0].evento_titulo), "evento não ficou guardado")
    item = _item("Tiana")
    _garante(
        item["amount"] == 400.0 and not item.get("desconto_material"), f"quem entrou herdou: {item}"
    )

    rapunzel = _vaga("Rapunzel")
    r = _cliente("sa").delete(f"/api/roles/{rapunzel.id}")
    _garante(r.status_code == 200, f"excluir → {r.status_code} {r.get_data(as_text=True)[:200]}")
    solto = [linha for linha in _lancamentos(cid) if linha.personagem == "Rapunzel"]
    _garante(len(solto) == 1 and solto[0].event_role_id is None, f"lançamento da exclusão: {solto}")
    det = _detalhe(cid)
    _garante(det["quitado"] == 350.0 and det["situacao"] == "quitada", f"{det['quitado']}")
    _garante(len(det["lancamentos"]) == 3, f"histórico com {len(det['lancamentos'])} lançamentos")


def c17_sem_papel() -> None:
    chaves = ["com"] + (["mkt"] if "mkt" in estado else [])
    for chave in chaves:
        _garante(_cliente(chave).get(BASE).status_code == 403, f"{chave} leu a lista")
        _garante(_cliente(chave).get(f"{BASE}/{estado['c1']}").status_code == 403, f"{chave} leu")
        _garante(_criar(chave).status_code == 403, f"{chave} criou")
        r = _cliente(chave).get(f"{BASE}/pessoas?q=a")
        _garante(r.status_code == 403, f"{chave} buscou pessoas → {r.status_code}")
    _garante(app.test_client().get(BASE).status_code == 401, "sem login leu")


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def limpar() -> None:
    cobrancas = _no_banco(
        "SELECT id, fotos FROM cobrancas_de_material WHERE talento_nome LIKE :p OR autor_nome LIKE :p",
        p=f"{PREFIX}%",
    )
    for c in cobrancas:
        for linha in _lancamentos(c.id):
            if linha.comprovante:
                delete_file(linha.comprovante)
        try:
            import json

            for url in json.loads(c.fotos or "[]"):
                delete_file(url)
        except ValueError:
            pass
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'cobranca_de_material' "
                "AND entity_id = :i"
            ),
            {"i": c.id},
        )
        db.session.execute(text("DELETE FROM cobrancas_de_material WHERE id = :i"), {"i": c.id})
    db.session.commit()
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
    db.session.execute(text("DELETE FROM talents WHERE email_contact LIKE :p"), {"p": f"{PREFIX}%"})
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
            "MAIL_SUPPRESS_SEND desligado — o e-mail da cobrança iria de verdade",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        estado["fin"] = _usuario("fin", RoleName.FINANCEIRO)
        estado["fig"] = _usuario("fig", RoleName.FIGURINO)
        if Role.query.filter_by(name=RoleName.MARKETING).first() is not None:
            estado["mkt"] = _usuario("mkt", RoleName.MARKETING)
        estado["ana"] = ana = _talento("ana", "Ana Coordenadora")
        estado["bia"] = bia = _talento("bia", "Bia Artista")
        estado["cla"] = _talento("cla", "Cla Substituta")

        hoje = now_sp().date()
        mes_passado = (hoje.replace(day=1) - timedelta(days=1)).replace(day=10)
        passado = datetime.combine(mes_passado, datetime.min.time()).replace(hour=15)
        proximo = (hoje.replace(day=28) + timedelta(days=7)).replace(day=10)
        futuro = datetime.combine(proximo, datetime.min.time()).replace(hour=15)
        estado["e0"] = _evento("(R&I) MOANA", passado, [("Moana", ana, "400")])
        estado["e1"] = _evento(
            "(R&I) TIANA + NAVEEN", futuro, [("Tiana", ana, "400"), ("Naveen", bia, "300")]
        )
        estado["e2"] = _evento(
            "(R&I) RAPUNZEL + FLYNN",
            futuro + timedelta(days=1),
            [("Rapunzel", ana, "400"), ("Flynn", bia, "300")],
        )
        estado["e3"] = _evento("(R&I) BELA", futuro + timedelta(days=2), [("Bela", ana, "100")])
        estado["e4"] = _evento("(R&I) ARIEL", futuro + timedelta(days=3), [("Ariel", ana, "400")])
    # Retrato de antes da 399: o item de quem não tem cobrança e a DRE com a vaga No banco.
    estado["naveen_antes"] = _item("Naveen")
    r = _set_status("Moana", "no_banco")
    _garante(r.status_code == 200, f"preparar: Moana No banco → {r.status_code}")
    estado["dre_no_banco"] = _dre()
    r = _set_status("Moana", "nao_pago")
    _garante(r.status_code == 200, f"preparar: Moana Não pago → {r.status_code}")


def main() -> int:
    print("verify_399 — cobrança de material perdido ou danificado")
    try:
        preparar()
        cenario("1  Figurino registra: aguardando, Planilha intocada", c1_figurino_registra)
        cenario("2  Figurino, Casting e Financeiro não aprovam (403)", c2_so_superadmin_aprova)
        cenario("3  Superadmin altera o valor e aprova", c3_superadmin_aprova)
        cenario("4  Planilha: desconto previsto e valor a pagar", c4_planilha_previsto)
        cenario("5  No banco grava o desconto; custo igual", c5_marcar_no_banco)
        cenario("6  desconto mudou: 409, nada gravado", c6_desconto_mudou)
        cenario("7  volta a Não pago: desconto desfeito", c7_volta_a_nao_pago)
        cenario(
            "8  saldo menor que dois descontos: 150, 50 e zero", c8_saldo_menor_que_dois_descontos
        )
        cenario("9  o cachê inteiro: a pagar R$ 0,00", c9_cache_inteiro)
        cenario("10 pagamento direto com comprovante; excluir reabre", c10_pagamento_direto)
        cenario("11 pagamento acima do saldo e sem comprovante (400)", c11_pagamento_recusado)
        cenario("14 Portal: a dona lê e dá ciência; a outra recebe 404", c14_portal)
        cenario("12 cancelar: só Superadmin, com motivo", c12_cancelar)
        cenario("13 lote: a vaga que divergiu fica de fora", c13_lote)
        cenario("15 marcações simultâneas nunca passam do saldo", c15_simultaneo)
        cenario("16 troca e exclusão: o lançamento fica", c16_troca_e_exclusao)
        cenario("17 Comercial e Marketing: 403", c17_sem_papel)
    finally:
        if MANTER:
            print("  --manter: dados deixados no banco (rode de novo sem a opção para limpar)")
        else:
            with app.app_context():
                limpar()
            resto = (
                _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0]
                + _no_banco(
                    "SELECT count(*) FROM calendar_events WHERE google_event_id LIKE :p",
                    p=f"{PREFIX}%",
                )[0][0]
                + _no_banco(
                    "SELECT count(*) FROM talents WHERE email_contact LIKE :p", p=f"{PREFIX}%"
                )[0][0]
                + _no_banco(
                    "SELECT count(*) FROM cobrancas_de_material WHERE talento_nome LIKE :p",
                    p=f"{PREFIX}%",
                )[0][0]
            )
            resultados.append(("18 limpeza", resto == 0, f"{resto} restos"))
            print(f"  {'OK   ' if resto == 0 else 'FALHA'}  18 limpeza")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, msg in falhas:
        print(f"  ✗ {nome}: {msg}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
