"""Verificação da feature 375 — "Cliente não informou o horário".

Cenários = tabela "Verificação" da spec (numeração dela). Um DEVE falhar como recusa: 13 (Casting não
calcula orçamento → 403).

Dublês: Google Agenda (`insert_event`/`update_event`/`delete_event` não saem da máquina), Maps (no-op),
e-mail (`MAIL_SUPPRESS_SEND` conferido no início). Eventos descartáveis marcados pelo `google_event_id`
e pelo local com o prefixo; o título fica limpo, porque é dele que o sistema conta personagens.
Requisições HTTP FORA do `app_context`; escrita conferida por conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv/Scripts/python.exe specs/375-cliente-nao-informou-horario/verify_375.py
"""

from __future__ import annotations

import io
import json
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

from app import create_app, db, limiter, maps  # noqa: E402
from app.calendar import routes as cal_routes  # noqa: E402
from app.calendar import service as cal_service  # noqa: E402
from app.constants import RoleName, now_sp  # noqa: E402
from app.models import CalendarEvent, EventRole, Role, Talent, User  # noqa: E402

PREFIX = "__v375_"
SENHA = "verify-375-senha"
MARCA = "horario_nao_informado"
MOTIVO = "horário não informado pela cliente"
NOTURNO = Decimal("50")
VAGAS = ("Luke", "Leia", "Coordenador")

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── dublês ──────────────────────────────────────────────────────────────────────────────────────


def _fake_insert(*_a, **_k):
    return {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}", "htmlLink": "https://fake.local"}


maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_routes._lookup_sp_status = lambda _loc: False
cal_routes._mark_talents_worked = lambda: None
cal_service.insert_event = _fake_insert
cal_service.update_event = lambda *a, **k: {}
cal_service.delete_event = lambda *a, **k: None
cal_routes.insert_event = _fake_insert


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


def _cliente(chave: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
    _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
    return c


def _dia() -> str:
    """Um dia futuro fora da faixa de Natal (a tabela especial mudaria a conta)."""
    dia = now_sp().date() + timedelta(days=45)
    while (dia.month, dia.day) in ((12, 24), (12, 25)):
        dia += timedelta(days=3)
    return dia.isoformat()


def _payload(**extra) -> dict:
    corpo = {
        "performers": [
            {"type": "ator", "subtipo": "cara_limpa", "nome": "Luke"},
            {"type": "ator", "subtipo": "cara_limpa", "nome": "Leia"},
        ],
        "coordenador_qty": 1,
        "event_date": estado["dia"],
        "client_name": f"{PREFIX}Cliente",
        "event_location": f"{PREFIX}Salão",
    }
    corpo.update(extra)
    return corpo


def _calcular(chave: str = "com", **extra) -> dict:
    r = _cliente(chave).post("/api/orcamento/calcular", json=_payload(**extra))
    _garante(r.status_code == 200, f"calcular → {r.status_code} {r.get_data(as_text=True)[:200]}")
    return r.get_json()


def _totais(resultado: dict) -> list[Decimal]:
    return [Decimal(str(resultado["quote"][f"total_{d}h"])) for d in (1, 2, 3, 4)]


def _salvar(resultado: dict) -> int:
    r = _cliente("com").post(
        "/api/orcamento/salvar",
        json={"quote": resultado["quote"], "snapshot": resultado["snapshot"]},
    )
    _garante(r.status_code == 201, f"salvar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    return r.get_json()["id"]


def _texto_do_pdf(quote: dict) -> str:
    from pypdf import PdfReader

    from app.orcamento.pdf import gerar_orcamento_pdf

    with app.app_context():
        pdf = gerar_orcamento_pdf(quote)
    _garante(pdf[:4] == b"%PDF", "PDF não gerado")
    return "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(pdf)).pages)


def _prefill(orc_id: int) -> dict:
    r = _cliente("com").get(f"/api/events/new/prefill?orcamento_id={orc_id}")
    _garante(r.status_code == 200, f"prefill → {r.status_code}")
    return r.get_json()


def _cache_2h(prefill: dict, rotulo: str) -> Decimal:
    return Decimal(str(next(c for c in prefill["caches"] if c["label"] == rotulo)["cache_2h"]))


def _corpo_evento(orc: int | None, inicio: str, fim: str, venda: float) -> dict:
    return {
        "title": "(R&I) LUKE + LEIA",
        "event_type": "R&I",
        "date": estado["dia"],
        "start": inicio,
        "end": fim,
        "location": f"{PREFIX}Salão",
        "description": "",
        "needs_rehearsal": False,
        "sale_value": venda,
        "sale_value_gross": venda,
        "transport_value": 0,
        "acrescimo_value": 0,
        "with_invoice": False,
        "is_cortesia_permuta": False,
        "seller_id": estado["com"],
        "sale_date": None,
        "payment_method": None,
        "payment_installments": None,
        "payment_due_date": None,
        "orcamento_history_id": orc,
        "duracao": "2",
        "characters": [{"name": "Luke"}, {"name": "Leia"}],
        "orc_caches": [],
        "acrescimos": [],
        "client_pairs": [],
        "observations": [],
    }


def _criar_evento(orc: int | None, inicio: str, fim: str) -> int:
    venda = float(estado["venda_2h"])
    r = _cliente("com").post("/api/events", json=_corpo_evento(orc, inicio, fim, venda))
    _garante(
        r.status_code == 201, f"POST /api/events → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    j = r.get_json()
    return (j.get("event") or j)["id"]


def _evento_direto(inicio_hora: int) -> int:
    """Evento criado direto no banco, sem orçamento e sem limite — para o vínculo posterior."""
    dia = datetime.fromisoformat(estado["dia"])
    inicio = dia.replace(hour=inicio_hora)
    ev = CalendarEvent(
        title="(R&I) LUKE + LEIA",
        event_type="R&I",
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source="platform",
        location=f"{PREFIX}Salão",
        is_outside_sp=False,
        seller_id=estado["com"],
    )
    db.session.add(ev)
    db.session.flush()
    for nome in ("Luke", "Leia"):
        db.session.add(EventRole(event_id=ev.id, character_name=nome))
    db.session.add(EventRole(event_id=ev.id, character_name="Coordenador", role_type="extra"))
    db.session.commit()
    return ev.id


def _vagas(eid: int) -> dict:
    linhas = _no_banco(
        "SELECT id, character_name, talent_id, cache_value, cache_cap, cache_cap_note, teto_autorizado "
        "FROM event_roles WHERE event_id = :i ORDER BY id",
        i=eid,
    )
    return {v.character_name: v for v in linhas}


def _caps(eid: int) -> dict[str, Decimal]:
    vagas = _vagas(eid)
    faltam = [n for n in VAGAS if n not in vagas or vagas[n].cache_cap is None]
    _garante(
        not faltam, f"vagas sem limite: {faltam} — {[(n, v.cache_cap) for n, v in vagas.items()]}"
    )
    return {n: Decimal(vagas[n].cache_cap) for n in VAGAS}


def _logs(eid: int) -> list[str]:
    return [
        r[0]
        for r in _no_banco("SELECT message FROM event_logs WHERE event_id = :i ORDER BY id", i=eid)
    ]


def _evento_no_banco(eid: int):
    return _no_banco(
        "SELECT title, event_type, start_at, end_at, location, description, sale_value, google_event_id "
        "FROM calendar_events WHERE id = :i",
        i=eid,
    )[0]


def _basico(eid: int, inicio: str, fim: str, tipo: str | None = None) -> dict:
    ev = _evento_no_banco(eid)
    corpo = {
        "title": ev.title,
        "event_type": tipo or ev.event_type,
        "date": ev.start_at.date().isoformat(),
        "start": inicio,
        "end": fim,
        "location": ev.location or "",
        "description": ev.description or "",
    }
    r = _cliente("com").patch(f"/api/events/{eid}/basico", json=corpo)
    _garante(
        r.status_code == 200, f"PATCH basico → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    return r.get_json()


def _assign(chave: str, role_id: int, talent_id: int | None, cache) -> None:
    r = _cliente(chave).post(
        f"/api/roles/{role_id}/assign", json={"talent_id": talent_id, "cache_value": cache}
    )
    _garante(
        r.status_code == 200, f"assign ({chave}) → {r.status_code} {r.get_data(as_text=True)[:200]}"
    )


def limpar() -> None:
    ids = [
        r[0]
        for r in _no_banco(
            "SELECT id FROM calendar_events WHERE google_event_id LIKE :p OR location LIKE :p",
            p=f"{PREFIX}%",
        )
    ]
    for eid in ids:
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'calendar_event' AND entity_id = :i"
            ),
            {"i": eid},
        )
        for tabela in (
            "commission_payments",
            "event_logs",
            "event_roles",
            "event_clients",
            "event_acrescimos",
        ):
            db.session.execute(text(f"DELETE FROM {tabela} WHERE event_id = :i"), {"i": eid})
    db.session.commit()
    for eid in ids:
        db.session.execute(text("DELETE FROM calendar_events WHERE id = :i"), {"i": eid})
    db.session.commit()
    db.session.execute(
        text("DELETE FROM orcamento_history WHERE client_name LIKE :p"), {"p": f"{PREFIX}%"}
    )
    db.session.execute(
        text("DELETE FROM audit_logs WHERE entity_name LIKE :p OR actor_name LIKE :p"),
        {"p": f"%{PREFIX}%"},
    )
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    with app.app_context():
        _garante(
            app.config.get("MAIL_SUPPRESS_SEND") is True,
            "MAIL_SUPPRESS_SEND desligado — e-mail iria a gente real",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        talentos = [
            t.id for t in Talent.query.filter_by(status="active").order_by(Talent.id).limit(2).all()
        ]
        _garante(len(talentos) == 2, "o espelho precisa de 2 talentos ativos")
        estado["t"] = talentos
    estado["dia"] = _dia()


# ── História 1 — a calculadora ──────────────────────────────────────────────────────────────────


def cen_01_cobra_o_noturno() -> None:
    estado["q_caixa"] = _calcular(**{MARCA: True})
    estado["q_sem"] = _calcular()
    estado["q_19"] = _calcular(event_time="19:00")
    estado["q_dia"] = _calcular(event_time="10:00")
    caixa, sem = _totais(estado["q_caixa"]), _totais(estado["q_sem"])
    _garante(
        caixa == _totais(estado["q_19"]), f"com a caixa {caixa} ≠ às 19h {_totais(estado['q_19'])}"
    )
    _garante(sem == _totais(estado["q_dia"]), "sem a caixa e sem horário ≠ orçamento das 10h")
    # 2 personagens + 1 coordenador × R$ 50, depois do markup: R$ 150 em toda duração.
    diferencas = [c - s for c, s in zip(caixa, sem, strict=True)]
    _garante(diferencas == [Decimal("150")] * 4, f"diferença com a caixa: {diferencas}")
    estado["venda_2h"] = caixa[1]


def cen_02_memoria_mensagem_pdf() -> None:
    quote = estado["q_caixa"]["quote"]
    linha = next((m for m in quote["memoria"] if m["label"] == "Adicional noturno"), None)
    _garante(linha is not None, "memória sem a linha 'Adicional noturno'")
    _garante(
        (linha.get("detalhe") or "").endswith(MOTIVO),
        f"detalhe sem o motivo: {linha.get('detalhe')!r}",
    )
    msg = quote["message"]
    _garante("Horário" not in msg, "a mensagem ainda fala em horário")
    for esperado in ("• Data:", "• Local:", "• Modalidade:"):
        _garante(esperado in msg, f"a mensagem perdeu {esperado!r}")
    _garante(
        quote.get(MARCA) is True and quote["fmt_time"] == "", "quote sem a marca ou com horário"
    )
    _garante("Horário" not in _texto_do_pdf(quote), "o PDF ainda traz 'Horário'")
    # Às 19h a memória não ganha o motivo: a linha continua a de sempre.
    linha_19 = next(
        m for m in estado["q_19"]["quote"]["memoria"] if m["label"] == "Adicional noturno"
    )
    _garante(
        MOTIVO not in (linha_19.get("detalhe") or ""), "o motivo vazou para orçamento com horário"
    )


def cen_03_a_caixa_vence_o_horario() -> None:
    r = _calcular(**{MARCA: True, "event_time": "10:00"})
    _garante(_totais(r) == _totais(estado["q_19"]), "caixa + 10:00 não cobrou o noturno")
    _garante(r["snapshot"]["event_time"] == "", f"horário gravado: {r['snapshot']['event_time']!r}")
    _garante(r["snapshot"].get(MARCA) is True, "snapshot sem a marca")
    _garante("Horário" not in r["quote"]["message"], "a mensagem saiu com o horário descartado")


def cen_04_sem_a_caixa_nada_muda() -> None:
    for nome in ("q_sem", "q_19", "q_dia"):
        r = estado[nome]
        _garante(MARCA not in r["quote"], f"{nome}: chave nova no quote")
        _garante(MARCA not in r["snapshot"], f"{nome}: chave nova no snapshot")
    _garante(
        "• Horário: 19h00" in estado["q_19"]["quote"]["message"],
        "orçamento das 19h sem a linha de horário",
    )
    _garante(
        estado["q_19"]["snapshot"]["event_time"] == "19:00", "snapshot das 19h perdeu o horário"
    )
    noturno_dia = [
        m for m in estado["q_dia"]["quote"]["memoria"] if m["label"] == "Adicional noturno"
    ]
    _garante(not noturno_dia, "orçamento das 10h cobrou noturno")
    # `false` e valor que não é booleano não ligam nada: só `true` marca.
    for valor in (False, "true", 1):
        r = _calcular(**{MARCA: valor})
        _garante(_totais(r) == _totais(estado["q_sem"]), f"{MARCA}={valor!r} cobrou noturno")
        _garante(
            MARCA not in r["quote"] and MARCA not in r["snapshot"],
            f"{MARCA}={valor!r} gravou a marca",
        )


def cen_05_salvar_e_reabrir() -> None:
    estado["orc_caixa"] = _salvar(estado["q_caixa"])
    estado["orc_19"] = _salvar(estado["q_19"])
    bruto = _no_banco(
        "SELECT form_snapshot FROM orcamento_history WHERE id = :i", i=estado["orc_caixa"]
    )[0][0]
    snap = json.loads(bruto)
    _garante(
        snap.get(MARCA) is True and snap.get("event_time") == "",
        f"snapshot gravado: {snap.get(MARCA)!r}",
    )
    r = _cliente("com").get(f"/api/orcamento/historico/{estado['orc_caixa']}")
    _garante(r.status_code == 200, f"detalhe → {r.status_code}")
    detalhe = r.get_json()
    _garante(
        detalhe["form_snapshot"].get(MARCA) is True, "o detalhe não devolve a marca (Recalcular)"
    )
    _garante(detalhe["quote"].get(MARCA) is True, "o quote congelado perdeu a marca")
    antigo = json.loads(
        _no_banco("SELECT form_snapshot FROM orcamento_history WHERE id = :i", i=estado["orc_19"])[
            0
        ][0]
    )
    _garante(MARCA not in antigo, "orçamento sem a caixa gravou a marca")


# ── História 2 — o limite segue o horário real ──────────────────────────────────────────────────


def cen_06_prefill() -> None:
    com_caixa, antigo = _prefill(estado["orc_caixa"]), _prefill(estado["orc_19"])
    _garante(com_caixa["start_time"] == "", f"prefill trouxe horário: {com_caixa['start_time']!r}")
    _garante(com_caixa.get(MARCA) is True, "prefill sem a marca")
    _garante(
        antigo["start_time"] == "19:00" and MARCA not in antigo, "prefill do orçamento antigo mudou"
    )
    for rotulo in VAGAS:
        dif = _cache_2h(antigo, rotulo) - _cache_2h(com_caixa, rotulo)
        _garante(
            dif == NOTURNO, f"{rotulo}: prefill com a caixa deveria sair sem o noturno (dif {dif})"
        )
    estado["base_2h"] = {rotulo: _cache_2h(com_caixa, rotulo) for rotulo in VAGAS}


def cen_07_evento_de_dia_e_de_noite() -> None:
    # Um orçamento por evento: o vínculo (273) não deixa dois eventos no mesmo orçamento.
    estado["ev_dia"] = _criar_evento(_salvar(estado["q_caixa"]), "14:00", "16:00")
    estado["ev_noite"] = _criar_evento(_salvar(estado["q_caixa"]), "19:00", "21:00")
    dia, noite = _caps(estado["ev_dia"]), _caps(estado["ev_noite"])
    for nome in VAGAS:
        _garante(
            dia[nome] == estado["base_2h"][nome],
            f"{nome} de dia: {dia[nome]} ≠ {estado['base_2h'][nome]}",
        )
        _garante(
            noite[nome] - dia[nome] == NOTURNO,
            f"{nome}: noite {noite[nome]} − dia {dia[nome]} ≠ 50",
        )
        nota_dia = _vagas(estado["ev_dia"])[nome].cache_cap_note or ""
        nota_noite = _vagas(estado["ev_noite"])[nome].cache_cap_note or ""
        _garante("noturno" not in nota_dia, f"{nome} de dia com noturno na nota: {nota_dia}")
        _garante("noturno R$ 50" in nota_noite, f"{nome} à noite sem noturno na nota: {nota_noite}")
    vendas = {Decimal(_evento_no_banco(estado[e]).sale_value) for e in ("ev_dia", "ev_noite")}
    _garante(vendas == {estado["venda_2h"]}, f"venda mudou com o horário: {vendas}")


def cen_08_orcamento_antigo() -> None:
    estado["ev_antigo"] = _criar_evento(_salvar(estado["q_19"]), "14:00", "16:00")
    caps = _caps(estado["ev_antigo"])
    for nome in VAGAS:
        _garante(
            caps[nome] == estado["base_2h"][nome] + NOTURNO,
            f"{nome}: orçamento sem a caixa deixou de levar o noturno do orçamento ({caps[nome]})",
        )


def cen_12_vinculo_posterior() -> None:
    with app.app_context():
        estado["ev_vinc_dia"] = _evento_direto(14)
        estado["ev_vinc_noite"] = _evento_direto(20)
    for chave in ("ev_vinc_dia", "ev_vinc_noite"):
        r = _cliente("com").patch(
            f"/api/events/{estado[chave]}/orcamento",
            json={"orcamento_history_id": _salvar(estado["q_caixa"])},
        )
        _garante(
            r.status_code == 200, f"vincular → {r.status_code} {r.get_data(as_text=True)[:300]}"
        )
    dia, noite = _caps(estado["ev_vinc_dia"]), _caps(estado["ev_vinc_noite"])
    for nome in VAGAS:
        _garante(dia[nome] == estado["base_2h"][nome], f"vínculo de dia, {nome}: {dia[nome]}")
        _garante(
            noite[nome] == estado["base_2h"][nome] + NOTURNO,
            f"vínculo à noite, {nome}: {noite[nome]}",
        )


# ── História 3 — o horário muda ─────────────────────────────────────────────────────────────────


def cen_09_dia_para_noite() -> None:
    eid = estado["ev_dia"]
    antes = _caps(eid)
    resposta = _basico(eid, "19:30", "21:30")
    depois = _caps(eid)
    for nome in VAGAS:
        _garante(depois[nome] - antes[nome] == NOTURNO, f"{nome}: {antes[nome]} → {depois[nome]}")
        nota = _vagas(eid)[nome].cache_cap_note or ""
        _garante("noturno R$ 50" in nota, f"{nome}: nota sem noturno depois da mudança: {nota}")
    linhas = [m for m in _logs(eid) if "adicional noturno" in m]
    _garante(len(linhas) == 1, f"histórico: {linhas}")
    _garante(
        "→" in linhas[0] and "Luke" in linhas[0] and "19h30" in linhas[0],
        f"linha do histórico: {linhas[0]}",
    )
    avisos = [a for a in resposta.get("warnings") or [] if "19h ou depois" in a]
    _garante(len(avisos) == 1, f"aviso a quem editou: {resposta.get('warnings')}")


def cen_10_volta_para_o_dia() -> None:
    eid = estado["ev_dia"]
    vagas = _vagas(eid)
    limite_luke = Decimal(vagas["Luke"].cache_cap)
    _assign("cast", vagas["Luke"].id, estado["t"][0], float(limite_luke))
    autorizado = Decimal(vagas["Leia"].cache_cap) + 70
    _assign("sa", vagas["Leia"].id, estado["t"][1], float(autorizado))
    antes = _caps(eid)
    resposta = _basico(eid, "15:00", "17:00")
    depois, vagas = _caps(eid), _vagas(eid)
    for nome in VAGAS:
        _garante(antes[nome] - depois[nome] == NOTURNO, f"{nome}: {antes[nome]} → {depois[nome]}")
        _garante(
            depois[nome] == estado["base_2h"][nome], f"{nome} não voltou à base: {depois[nome]}"
        )
        _garante(
            "noturno" not in (vagas[nome].cache_cap_note or ""), f"{nome}: nota ainda cita noturno"
        )
    _garante(
        Decimal(vagas["Luke"].cache_value) == limite_luke,
        f"cachê do Luke mudou: {vagas['Luke'].cache_value}",
    )
    _garante(Decimal(vagas["Leia"].cache_value) == autorizado, "cachê da Leia mudou")
    _garante(Decimal(vagas["Leia"].teto_autorizado) == autorizado, "limite autorizado foi tocado")
    _garante(
        any("antes das 19h" in a for a in resposta.get("warnings") or []),
        f"aviso da descida: {resposta.get('warnings')}",
    )


def cen_11_sem_cruzar_e_sem_a_marca() -> None:
    # Não cruza: 19h → 21h (noite → noite) e, no evento de volta ao dia, 15h → 16h.
    for chave, inicio, fim in (("ev_noite", "21:00", "23:00"), ("ev_dia", "16:00", "18:00")):
        antes, logs_antes = _caps(estado[chave]), len(_logs(estado[chave]))
        resposta = _basico(estado[chave], inicio, fim)
        _garante(_caps(estado[chave]) == antes, f"{chave}: limite mudou sem cruzar as 19h")
        novos = _logs(estado[chave])[logs_antes:]
        _garante(
            not any("noturno" in m for m in novos),
            f"{chave}: histórico ganhou linha de limite: {novos}",
        )
        _garante(
            not any("19h" in a for a in resposta.get("warnings") or []), f"{chave}: aviso indevido"
        )
    # Orçamento sem a caixa: cruzar as 19h não mexe em nada (como hoje).
    antes = _caps(estado["ev_antigo"])
    _basico(estado["ev_antigo"], "20:00", "22:00")
    _garante(
        _caps(estado["ev_antigo"]) == antes,
        "evento de orçamento sem a caixa teve o limite alterado",
    )


def cen_11b_editar_tudo() -> None:
    """A mesma regra pela edição completa (`PATCH /api/events/<id>`)."""
    eid = estado["ev_vinc_dia"]
    antes, vagas = _caps(eid), _vagas(eid)
    corpo = _corpo_evento(None, "20:00", "22:00", 0)
    corpo["characters"] = [{"role_id": vagas[n].id, "name": n} for n in ("Luke", "Leia")]
    corpo["valor_a_definir"] = True
    corpo["clients"] = []
    r = _cliente("com").patch(f"/api/events/{eid}", json=corpo)
    _garante(
        r.status_code == 200, f"PATCH evento → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    depois = _caps(eid)
    for nome in VAGAS:
        _garante(
            depois[nome] - antes[nome] == NOTURNO,
            f"Editar tudo, {nome}: {antes[nome]} → {depois[nome]}",
        )
    _garante(
        any("19h ou depois" in a for a in r.get_json().get("warnings") or []),
        "Editar tudo sem aviso",
    )


def cen_11c_google() -> None:
    """A mudança de horário vinda do Google Agenda também ajusta (autor "Sistema", sem aviso de tela)."""
    eid = estado["ev_vinc_noite"]
    antes = _caps(eid)
    ev = _evento_no_banco(eid)
    with app.app_context():
        item = {
            "id": ev.google_event_id,
            "summary": ev.title,
            "status": "confirmed",
            "start": {"dateTime": f"{estado['dia']}T10:00:00-03:00"},
            "end": {"dateTime": f"{estado['dia']}T12:00:00-03:00"},
            "location": ev.location,
            "htmlLink": "https://exemplo",
        }
        cal_routes.sync_events([item])
    depois = _caps(eid)
    for nome in VAGAS:
        _garante(
            antes[nome] - depois[nome] == NOTURNO, f"Google, {nome}: {antes[nome]} → {depois[nome]}"
        )
    _garante(_evento_no_banco(eid).start_at.hour == 10, "o sync não gravou o horário novo")
    _garante(
        any("sem o adicional noturno" in m for m in _logs(eid)), f"histórico do sync: {_logs(eid)}"
    )


def cen_11d_limite_fora_da_conta() -> None:
    """Limite que não é o da conta (veio de outro caminho): só a parcela do noturno muda, e a nota diz."""
    eid = estado["ev_noite"]
    luke = _vagas(eid)["Luke"].id
    with app.app_context():
        role = db.session.get(EventRole, luke)
        role.cache_cap = Decimal("999")
        role.cache_cap_note = "Limite de teste"
        db.session.commit()
    _basico(eid, "10:00", "12:00")
    vaga = _vagas(eid)["Luke"]
    _garante(Decimal(vaga.cache_cap) == Decimal("949"), f"desceu para {vaga.cache_cap}")
    _garante(
        vaga.cache_cap_note == "Limite de teste · sem noturno R$ 50 (início antes das 19h)",
        f"nota: {vaga.cache_cap_note!r}",
    )
    _basico(eid, "20:00", "22:00")
    vaga = _vagas(eid)["Luke"]
    _garante(Decimal(vaga.cache_cap) == Decimal("999"), f"voltou para {vaga.cache_cap}")
    _garante(vaga.cache_cap_note == "Limite de teste", f"nota na volta: {vaga.cache_cap_note!r}")


def cen_11e_troca_de_tipo() -> None:
    """O recálculo por tipo (339) também lê o início real: SHOW de dia sem noturno, à noite com."""
    # `ev_dia` está às 16h (cenário 11) e `ev_vinc_dia` às 20h (cenário 11b); os dois com a marca.
    _basico(estado["ev_dia"], "16:00", "18:00", tipo="SHOW")
    _basico(estado["ev_vinc_dia"], "20:00", "22:00", tipo="SHOW")
    dia, noite = _caps(estado["ev_dia"]), _caps(estado["ev_vinc_dia"])
    for nome in VAGAS:
        nota_dia = _vagas(estado["ev_dia"])[nome].cache_cap_note or ""
        nota_noite = _vagas(estado["ev_vinc_dia"])[nome].cache_cap_note or ""
        _garante("noturno" not in nota_dia, f"SHOW de dia, {nome}: nota com noturno: {nota_dia}")
        _garante(
            "noturno R$ 50" in nota_noite, f"SHOW à noite, {nome}: nota sem noturno: {nota_noite}"
        )
        _garante(
            noite[nome] - dia[nome] == NOTURNO,
            f"SHOW, {nome}: noite {noite[nome]} − dia {dia[nome]}",
        )
        _garante(
            dia[nome] != estado["base_2h"][nome],
            f"{nome}: o limite não virou o de show ({dia[nome]})",
        )


# ── RBAC e limpeza ──────────────────────────────────────────────────────────────────────────────


def cen_13_casting_nao_calcula() -> None:
    r = _cliente("cast").post("/api/orcamento/calcular", json=_payload(**{MARCA: True}))
    _garante(r.status_code == 403, f"Casting calculou orçamento: {r.status_code}")


def cen_14_limpeza() -> None:
    with app.app_context():
        limpar()
    _garante(
        not _no_banco(
            "SELECT 1 FROM calendar_events WHERE google_event_id LIKE :p OR location LIKE :p",
            p=f"{PREFIX}%",
        ),
        "evento sobrou",
    )
    _garante(
        not _no_banco("SELECT 1 FROM users WHERE email LIKE :p", p=f"{PREFIX}%"), "usuário sobrou"
    )
    _garante(
        not _no_banco("SELECT 1 FROM orcamento_history WHERE client_name LIKE :p", p=f"{PREFIX}%"),
        "orçamento sobrou",
    )


def main() -> int:
    print('Feature 375 — "Cliente não informou o horário"')
    preparar()
    passos = [
        ("1. com a caixa = 19h; sem a caixa, R$ 150 a menos", cen_01_cobra_o_noturno),
        ("2. memória com o motivo; mensagem e PDF sem horário", cen_02_memoria_mensagem_pdf),
        ("3. a caixa vence o horário enviado junto", cen_03_a_caixa_vence_o_horario),
        ("4. sem a caixa: nenhuma chave nova, mesma mensagem", cen_04_sem_a_caixa_nada_muda),
        ("5. salvar grava a marca; o detalhe devolve", cen_05_salvar_e_reabrir),
        ("6. prefill: início vazio, marca, cachês sem noturno", cen_06_prefill),
        (
            "7. evento de dia sem os R$ 50; à noite com; venda igual",
            cen_07_evento_de_dia_e_de_noite,
        ),
        ("8. orçamento sem a caixa (19:00) em evento de dia: como hoje", cen_08_orcamento_antigo),
        ("12. vínculo posterior segue o horário do evento", cen_12_vinculo_posterior),
        ("9. dia → noite: limite +R$ 50, nota, histórico, aviso", cen_09_dia_para_noite),
        ("10. noite → dia: limite −R$ 50; cachê e autorizado intactos", cen_10_volta_para_o_dia),
        ("11. sem cruzar as 19h, e sem a marca: nada muda", cen_11_sem_cruzar_e_sem_a_marca),
        ("11b. Editar tudo cruza as 19h: mesma regra", cen_11b_editar_tudo),
        ("11c. horário mudado no Google Agenda: mesma regra", cen_11c_google),
        ("11d. limite fora da conta: só a parcela do noturno muda", cen_11d_limite_fora_da_conta),
        ("11e. troca de tipo (339): SHOW de dia sem noturno, à noite com", cen_11e_troca_de_tipo),
        ("13. Casting não calcula orçamento (DEVE falhar como recusa)", cen_13_casting_nao_calcula),
    ]
    manter = os.environ.get("VERIFY_375_MANTER") == "1"
    try:
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        if manter:
            print(
                "  (VERIFY_375_MANTER=1: limpeza pulada)",
                {k: v for k, v in estado.items() if k.startswith(("ev_", "orc_"))},
            )
        else:
            cenario("14. limpeza", cen_14_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
