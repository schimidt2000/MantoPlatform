"""Verificação da feature 391 — Horários separados na calculadora de orçamento.

Cenários = seção "Verificação" da spec. Dois DEVEM falhar como recusa: 6 (turnos que não fecham → 400) e 11
(Casting não calcula orçamento → 403).

Paridade: o `quote_ops.py` e o `calendar/routes.py` da `origin/main` são carregados lado a lado (`git show`) e
recebem os mesmos orçamentos reais do espelho; sem turnos, a saída tem de ser idêntica.

Dublês: Google Agenda (`insert_event`/`update_event`/`delete_event` não saem da máquina), Maps (no-op), e-mail
(`MAIL_SUPPRESS_SEND` conferido no início). Eventos descartáveis marcados pelo `google_event_id` e pelo local com o
prefixo. Requisições HTTP FORA do `app_context`; escrita conferida por conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv/Scripts/python.exe specs/391-horarios-separados/verify_391.py
"""

from __future__ import annotations

import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import traceback
import uuid
from collections.abc import Callable
from datetime import timedelta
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
from app.models import OrcamentoHistory, Role, User  # noqa: E402
from app.orcamento import quote_ops  # noqa: E402

PREFIX = "__v391_"
SENHA = "verify-391-senha"
# O caso do evento #1596 (17/12/2026): Rainha de Bolas num turno, o trio no seguinte.
TURNOS_1596 = [{"inicio": "16:15", "fim": "17:15"}, {"inicio": "17:45", "fim": "18:45"}]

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


def _perto(a: float, b: float, msg: str) -> None:
    _garante(abs(Decimal(str(a)) - Decimal(str(b))) < Decimal("0.005"), f"{msg}: {a} ≠ {b}")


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


def _ator(nome: str, turno: int | None, **extra) -> dict:
    p = {
        "type": "ator",
        "subtipo": "cara_limpa",
        "nome": nome,
        "show": False,
        "makeup": True,
        "makeup_tipo": "especial",
    }
    if turno is not None:
        p["turno"] = turno
    p.update(extra)
    return p


def _payload_1596(**extra) -> dict:
    corpo = {
        "performers": [
            _ator("Rainha de Bolas", 0),
            _ator("Carinho", 1),
            _ator("Fofura", 1),
            _ator("Malabares Gold", 1),
        ],
        "coordenador_qty": 1,
        "event_date": estado["dia"],
        "client_name": f"{PREFIX}Cliente",
        "event_location": f"{PREFIX}Torre C",
        "turnos": TURNOS_1596,
    }
    corpo.update(extra)
    return corpo


def _calcular(payload: dict, chave: str = "com"):
    return _cliente(chave).post("/api/orcamento/calcular", json=payload)


def _ok(payload: dict) -> dict:
    r = _calcular(payload)
    _garante(r.status_code == 200, f"calcular → {r.status_code} {r.get_data(as_text=True)[:300]}")
    return r.get_json()


def _linha(quote: dict, comeco: str) -> dict:
    return next(linha for linha in quote["memoria"] if linha["label"].startswith(comeco))


def _cfg() -> dict:
    from app.orcamento import settings

    with app.app_context():
        return settings.load()


def _carregar_da_main(caminho: str, nome: str):
    """O arquivo como está na `origin/main`, importado como irmão do de hoje (os imports relativos valem)."""
    fonte = subprocess.run(
        ["git", "show", f"origin/main:{caminho}"], cwd=REPO_ROOT, capture_output=True, check=True
    ).stdout
    pasta = Path(tempfile.mkdtemp(prefix="v391_"))
    arquivo = pasta / Path(caminho).name
    arquivo.write_bytes(fonte)
    spec = importlib.util.spec_from_file_location(nome, arquivo)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nome] = modulo
    spec.loader.exec_module(modulo)
    return modulo


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def cen_01_paridade() -> None:
    """Sem turnos, a venda e o limite das vagas saem iguais aos da `main` em orçamentos reais."""
    main_quote = _carregar_da_main(
        "app/orcamento/quote_ops.py", "app.orcamento._quote_ops_main_v391"
    )
    main_routes = _carregar_da_main("app/calendar/routes.py", "app.calendar._routes_main_v391")
    with app.app_context():
        entradas = (
            OrcamentoHistory.query.filter(OrcamentoHistory.form_snapshot.isnot(None))
            .order_by(OrcamentoHistory.id.desc())
            .limit(400)
            .all()
        )
        n = iguais = recusados = 0
        for e in entradas:
            snap = json.loads(e.form_snapshot or "{}")
            if not snap.get("performers") and not snap.get("produtos") and not snap.get("coral"):
                continue
            n += 1
            try:
                antes = main_quote.calculate_quote(json.loads(e.form_snapshot))
            except quote_ops.QuoteValidationError:
                antes = "recusa"
            except Exception as exc:  # noqa: BLE001 — a recusa da main tem de ser a mesma aqui
                antes = f"erro {type(exc).__name__}"
            try:
                depois = quote_ops.calculate_quote(json.loads(e.form_snapshot))
            except quote_ops.QuoteValidationError:
                depois = "recusa"
            except Exception as exc:  # noqa: BLE001
                depois = f"erro {type(exc).__name__}"
            if isinstance(antes, str):
                recusados += 1
                _garante(antes == depois, f"orçamento {e.id}: main {antes}, aqui {depois}")
                continue
            _garante(antes == depois, f"orçamento {e.id}: quote/snapshot diferente sem turnos")
            tetos_antes = main_routes._compute_performer_caches(snap)
            tetos_depois = cal_routes._compute_performer_caches(snap)
            _garante(tetos_antes == tetos_depois, f"orçamento {e.id}: limite das vagas diferente")
            iguais += 1
    _garante(iguais >= 300, f"poucos orçamentos comparados: {iguais}")
    print(f"         {iguais} orçamentos iguais à main ({recusados} recusas iguais) de {n}")


def cen_02_caso_1596() -> None:
    """Personagens a 1h × 2,6; coordenador das 16h15 às 18h45 = 3h × 2,45; um valor só."""
    res = _ok(_payload_1596())
    q, cfg = res["quote"], _cfg()
    ator = cfg["ator"]["cara_limpa|false|true"]
    coord = cfg["coordenador"]["false"]
    mk = cfg["markup"]["receptivo"]
    esperado = round(4 * ator[0] * mk[0] + coord[2] * mk[2], 2)
    _perto(_linha(q, "= Após markup")["valores"][0], esperado, "após markup")
    totais = [q[f"total_{d}h"] for d in (1, 2, 3, 4)]
    _garante(len(set(totais)) == 1, f"as quatro colunas deviam ser iguais: {totais}")
    _garante(q["valor_unico"] is True and q["show_1h"] and not q["show_2h"], "valor único")
    _garante(
        q["rotulo_valor_unico"] == "Horários separados · 16h15 às 18h45",
        q.get("rotulo_valor_unico"),
    )
    _garante(
        q["turnos"]["horas"] == 3 and [t["horas"] for t in q["turnos"]["turnos"]] == [1, 1],
        q["turnos"],
    )
    _perto(_linha(q, "Coordenador")["valores"][0], coord[2], "coordenador a 3h")
    _perto(_linha(q, "Rainha de Bolas")["valores"][3], ator[0], "Rainha a 1h na coluna de 4h")
    # Maquiagem por quantidade (4 especiais), nada de hora.
    maq = cfg["maquiador"]["make_especial"] * 4 * quote_ops._MARKUP_SERVICE
    _perto(_linha(q, "Maquiador")["valores"][0], maq, "maquiador")
    msg = q["message"]
    for trecho in (
        "• Rainha de Bolas — 16h15 às 17h15",
        "• Fofura — 17h45 às 18h45",
        "• Horário: 16h15 às 18h45 (horários separados)",
        "⏱️ *Horários separados (16h15 às 18h45)*",
    ):
        _garante(trecho in msg, f"mensagem sem {trecho!r}")
    _garante("2 horas" not in msg and "4 horas" not in msg, "a mensagem listou durações")
    _garante(res["snapshot"]["turnos"] == TURNOS_1596, res["snapshot"].get("turnos"))
    _garante(res["snapshot"]["event_time"] == "16:15", res["snapshot"]["event_time"])
    estado["res_1596"] = res


def cen_03_grinch_e_noel() -> None:
    """Grinch 17h–18h e Papai Noel 18h–19h: cada um 1h, coordenador 2h."""
    cfg = _cfg()
    noel = cfg["especiais"]["Papai Noel"]
    noel_1h = (noel.get("none") or noel.get("false"))[0] if isinstance(noel, dict) else noel[0]
    res = _ok(
        {
            "performers": [
                _ator("Grinch", 0),
                {
                    "type": "especial",
                    "personagem": "Papai Noel",
                    "nome": "",
                    "show": False,
                    "makeup": False,
                    "turno": 1,
                },
            ],
            "coordenador_qty": 1,
            "event_date": estado["dia"],
            "client_name": f"{PREFIX}Cliente",
            "turnos": [{"inicio": "17:00", "fim": "18:00"}, {"inicio": "18:00", "fim": "19:00"}],
        }
    )
    q = res["quote"]
    _perto(
        _linha(q, "Coordenador")["valores"][0], cfg["coordenador"]["false"][1], "coordenador a 2h"
    )
    _perto(_linha(q, "Papai Noel")["valores"][0], noel_1h, "Noel a 1h")
    mk = cfg["markup"]["receptivo"]
    esperado = round(
        cfg["ator"]["cara_limpa|false|true"][0] * mk[0]
        + noel_1h * mk[0]
        + cfg["coordenador"]["false"][1] * mk[1],
        2,
    )
    _perto(_linha(q, "= Após markup")["valores"][0], esperado, "após markup")


def cen_04_hora_quebrada_e_sobreposicao() -> None:
    """15h–17h30 (2h30 → 3h) e 16h30–17h (30 min → 1h), sobrepostos; período 15h–17h30 = 3h."""
    cfg = _cfg()
    res = _ok(
        {
            "performers": [_ator("Baloeiro", 0), _ator("Príncipe", 1)],
            "coordenador_qty": 1,
            "event_date": estado["dia"],
            "client_name": f"{PREFIX}Cliente",
            "turnos": [{"inicio": "15:00", "fim": "17:30"}, {"inicio": "16:30", "fim": "17:00"}],
        }
    )
    q = res["quote"]
    _garante([t["horas"] for t in q["turnos"]["turnos"]] == [3, 1], q["turnos"])
    _garante(q["turnos"]["horas"] == 3, q["turnos"])
    ator = cfg["ator"]["cara_limpa|false|true"]
    _perto(_linha(q, "Baloeiro")["valores"][0], ator[2], "baloeiro a 3h")
    _perto(_linha(q, "Príncipe")["valores"][0], ator[0], "príncipe a 1h")


def cen_05_noturno_se_algum_turno_for_noturno() -> None:
    """Decisão do dono (18/12): um turno às 19h ou depois dá o noturno a TODOS, na venda e no limite."""
    from app.calendar.teto_ops import ADICIONAL_NOTURNO_DO_TETO, noturno_do_teto

    # Só o segundo turno é noturno: os 4 personagens e o coordenador levam o adicional.
    res = _ok(
        _payload_1596(
            turnos=[{"inicio": "17:00", "fim": "18:00"}, {"inicio": "19:00", "fim": "20:00"}]
        )
    )
    linha = _linha(res["quote"], "Adicional noturno")
    _perto(linha["valores"][0], 5 * 50, "noturno de 4 personagens + coordenador")
    _garante("um turno começa às 19h" in (linha.get("detalhe") or ""), linha)
    _garante(noturno_do_teto(res["snapshot"]) == ADICIONAL_NOTURNO_DO_TETO, "limite sem o noturno")
    # Os dois turnos noturnos: o mesmo, sem a nota (o início do evento já é noturno).
    q = _ok(
        _payload_1596(
            turnos=[{"inicio": "19:30", "fim": "20:30"}, {"inicio": "20:30", "fim": "21:30"}]
        )
    )["quote"]
    _perto(_linha(q, "Adicional noturno")["valores"][0], 5 * 50, "noturno às 19h30")
    # Nenhum turno noturno (#1596, 16h15 e 17h45): sem adicional e limite sem ele.
    res2 = estado["res_1596"]
    _garante(
        not any(linha["label"] == "Adicional noturno" for linha in res2["quote"]["memoria"]),
        "noturno às 16h15",
    )
    _garante(noturno_do_teto(res2["snapshot"]) == 0, "noturno no limite do #1596")


def cen_06_recusas() -> None:
    """DEVE falhar: cada pedido que não fecha volta 400 no campo `turnos`, com a mensagem certa."""
    casos = [
        (
            {"turnos": [{"inicio": "17:00", "fim": "16:00"}, TURNOS_1596[1]]},
            "termina antes de começar",
        ),
        (
            {"turnos": [{"inicio": "14:00", "fim": "15:00"}, {"inicio": "18:00", "fim": "19:00"}]},
            "passa de 4 horas",
        ),
        ({"turnos": [{"inicio": "13:00", "fim": "18:00"}, TURNOS_1596[1]]}, "passa de 4 horas"),
        ({"turnos": [{"inicio": "4pm", "fim": "17:15"}, TURNOS_1596[1]]}, "hora:minuto"),
        ({"performers": [_ator("Sem Turno", None), _ator("Carinho", 1)]}, '"Sem Turno"'),
        ({"performers": [_ator("Fora", 5), _ator("Carinho", 1)]}, '"Fora"'),
        ({"personalizado": True, "cust_valor_1h": "1000"}, "personalizado"),
    ]
    for extra, trecho in casos:
        r = _calcular(_payload_1596(**extra))
        _garante(r.status_code == 400, f"{extra} → {r.status_code}")
        mensagem = ((r.get_json() or {}).get("error") or {}).get("fields", {}).get("turnos", "")
        _garante(trecho in mensagem, f"{extra}: mensagem {mensagem!r}")


def cen_07_um_turno_so_e_a_conta_de_sempre() -> None:
    """Com um turno só (ou sem a chave) o orçamento sai como sempre — a tela manda o modo só com dois ou mais."""
    base = _payload_1596()
    sem = dict(base)
    sem.pop("turnos")
    sem["performers"] = [{k: v for k, v in p.items() if k != "turno"} for p in base["performers"]]
    a = _ok(sem)["quote"]
    b = _ok(dict(base, turnos=TURNOS_1596[:1]))["quote"]
    _garante("turnos" not in a and "rotulo_valor_unico" not in a, "chave nova sem turnos")
    _garante(
        a["total_1h"] == b["total_1h"] and a["total_4h"] == b["total_4h"], "um turno mudou a conta"
    )
    _garante(a["valor_unico"] is False, "sem turnos não é valor único")


def cen_08_salvar_e_reabrir() -> None:
    res = estado["res_1596"]
    r = _cliente("com").post(
        "/api/orcamento/salvar", json={"quote": res["quote"], "snapshot": res["snapshot"]}
    )
    _garante(r.status_code == 201, f"salvar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    estado["orc"] = r.get_json()["id"]
    snap = json.loads(
        _no_banco("SELECT form_snapshot FROM orcamento_history WHERE id = :i", i=estado["orc"])[0][
            0
        ]
    )
    _garante(snap["turnos"] == TURNOS_1596, "turnos não gravados")
    _garante(
        [p["turno"] for p in snap["performers"]] == [0, 1, 1, 1],
        "turno dos personagens não gravado",
    )
    total = _no_banco(
        "SELECT total_1h, total_4h FROM orcamento_history WHERE id = :i", i=estado["orc"]
    )[0]
    _garante(total[0] == total[1], f"colunas salvas diferentes: {total}")
    d = _cliente("com").get(f"/api/orcamento/historico/{estado['orc']}")
    _garante(
        d.status_code == 200 and d.get_json()["form_snapshot"]["turnos"] == TURNOS_1596,
        "detalhe sem turnos",
    )


def cen_09_limite_e_prefill() -> None:
    """Cada vaga com as horas dela nas quatro chaves; o Novo evento nasce do período, com os turnos na descrição."""
    cfg = _cfg()
    ator = cfg["ator"]["cara_limpa|false|true"]
    coord = cfg["coordenador"]["false"]
    r = _cliente("com").get(f"/api/events/new/prefill?orcamento_id={estado['orc']}")
    _garante(r.status_code == 200, f"prefill → {r.status_code}")
    p = r.get_json()
    _garante(
        (p["start_time"], p["end_time"], p["duracao_turnos"]) == ("16:15", "18:45", 3),
        str(p.get("end_time")),
    )
    _garante(
        p["descricao_turnos"].splitlines()
        == [
            "HORÁRIOS SEPARADOS",
            "16h15 às 17h15: Rainha de Bolas",
            "17h45 às 18h45: Carinho + Fofura + Malabares Gold",
            "Coordenação: 16h15 às 18h45",
        ],
        p["descricao_turnos"],
    )
    caches = {c["label"]: c for c in p["caches"]}
    rainha = caches["Rainha de Bolas"]
    _garante({rainha[f"cache_{h}h"] for h in (1, 2, 3, 4)} == {round(ator[0])}, f"Rainha: {rainha}")
    _garante(
        "turno 16h15 às 17h15" in rainha["cap_notes"]["cache_3h"], rainha["cap_notes"]["cache_3h"]
    )
    _garante(rainha["perfil"].endswith("16h15 às 17h15"), rainha["perfil"])
    co = caches["Coordenador"]
    _garante({co[f"cache_{h}h"] for h in (1, 2, 3, 4)} == {round(coord[2])}, f"Coordenador: {co}")
    _garante("período 16h15 às 18h45" in co["cap_notes"]["cache_1h"], co["cap_notes"]["cache_1h"])
    _garante(
        not any(k.startswith("5") for k in p.get("extra_por_horas") or {}), "preço acima de 4h (R8)"
    )
    # Técnico de som com show: o período inteiro (premissa P4).
    with app.app_context():
        snap = dict(estado["res_1596"]["snapshot"])
        snap["performers"] = [dict(x, show=True) for x in snap["performers"]]
        itens = cal_routes._compute_performer_caches(snap)
    tecnico = next(i for i in itens if i["label"] == "Técnico de Som")
    _garante(
        {tecnico[f"cache_{h}h"] for h in (1, 2, 3, 4)} == {round(cfg["tecnico_som"][2])},
        f"técnico: {tecnico}",
    )


def cen_10_evento_nasce_do_periodo() -> None:
    """Criado do orçamento, o evento cobre o período e cada vaga leva o limite das horas dela."""
    venda = estado["res_1596"]["quote"]["total_1h"]
    corpo = {
        "title": "(R&I) RAINHA DE BOLAS + CARINHO + FOFURA + MALABARES GOLD",
        "event_type": "R&I",
        "date": estado["dia"],
        "start": "16:15",
        "end": "18:45",
        "location": f"{PREFIX}Torre C",
        "description": "turnos",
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
        "orcamento_history_id": estado["orc"],
        "duracao": "3",
        "characters": [
            {"name": n} for n in ("Rainha de Bolas", "Carinho", "Fofura", "Malabares Gold")
        ],
        "orc_caches": [],
        "acrescimos": [],
        "client_pairs": [],
        "observations": [],
    }
    r = _cliente("com").post("/api/events", json=corpo)
    _garante(
        r.status_code == 201, f"POST /api/events → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    eid = (r.get_json().get("event") or r.get_json())["id"]
    estado["ev"] = eid
    cfg = _cfg()
    vagas = {
        v.character_name: v
        for v in _no_banco(
            "SELECT character_name, cache_cap, perfil_vendido FROM event_roles WHERE event_id = :i",
            i=eid,
        )
    }
    _garante(
        vagas["Rainha de Bolas"].cache_cap
        == Decimal(str(round(cfg["ator"]["cara_limpa|false|true"][0]))),
        f"Rainha: {vagas['Rainha de Bolas'].cache_cap}",
    )
    _garante(
        vagas["Coordenador"].cache_cap == Decimal(str(round(cfg["coordenador"]["false"][2]))),
        f"Coordenador: {vagas['Coordenador'].cache_cap}",
    )
    _garante(
        "17h45 às 18h45" in (vagas["Fofura"].perfil_vendido or ""), vagas["Fofura"].perfil_vendido
    )
    ev = _no_banco("SELECT start_at, end_at, sale_value FROM calendar_events WHERE id = :i", i=eid)[
        0
    ]
    _garante(
        (ev.start_at.strftime("%H:%M"), ev.end_at.strftime("%H:%M")) == ("16:15", "18:45"), str(ev)
    )


def cen_11_casting_nao_calcula() -> None:
    """DEVE falhar: o Casting não calcula orçamento, com ou sem turnos."""
    r = _calcular(_payload_1596(), "cast")
    _garante(r.status_code == 403, f"Casting calculou: {r.status_code}")


def cen_12_pdf() -> None:
    from pypdf import PdfReader

    from app.orcamento.pdf import gerar_orcamento_pdf

    with app.app_context():
        pdf = gerar_orcamento_pdf(estado["res_1596"]["quote"])
    texto = "\n".join(p.extract_text() or "" for p in PdfReader(io.BytesIO(pdf)).pages)
    _garante("Horários separados" in texto, "PDF sem o rótulo do valor único")
    _garante("16h15 às 17h15" in texto, "PDF sem o turno do personagem")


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
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
    estado["dia"] = _dia()


def cen_13_limpeza() -> None:
    with app.app_context():
        limpar()
    _garante(
        not _no_banco("SELECT 1 FROM calendar_events WHERE location LIKE :p", p=f"{PREFIX}%"),
        "evento sobrou",
    )
    _garante(
        not _no_banco("SELECT 1 FROM orcamento_history WHERE client_name LIKE :p", p=f"{PREFIX}%"),
        "orçamento sobrou",
    )


def main() -> int:
    print("Feature 391 — Horários separados")
    preparar()
    passos = [
        ("1. sem turnos: venda e limite iguais à main (orçamentos reais)", cen_01_paridade),
        ("2. caso #1596: personagem a 1h, coordenador a 3h, um valor só", cen_02_caso_1596),
        ("3. Grinch + Papai Noel: coordenador a 2h", cen_03_grinch_e_noel),
        ("4. hora quebrada (2h30 → 3h) e turnos sobrepostos", cen_04_hora_quebrada_e_sobreposicao),
        (
            "5. um turno noturno dá o noturno a todos (venda e limite)",
            cen_05_noturno_se_algum_turno_for_noturno,
        ),
        ("6. turnos que não fecham → 400 (DEVE falhar)", cen_06_recusas),
        ("7. um turno só = a conta de sempre", cen_07_um_turno_so_e_a_conta_de_sempre),
        ("8. salvar grava os turnos; o detalhe devolve", cen_08_salvar_e_reabrir),
        ("9. limite por pessoa e pré-preenchimento do Novo evento", cen_09_limite_e_prefill),
        (
            "10. evento criado cobre o período, vagas com o limite certo",
            cen_10_evento_nasce_do_periodo,
        ),
        ("11. Casting não calcula (DEVE falhar → 403)", cen_11_casting_nao_calcula),
        ("12. PDF com o rótulo e os turnos", cen_12_pdf),
    ]
    manter = os.environ.get("VERIFY_391_MANTER") == "1"
    try:
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        if manter:
            print(
                "  (VERIFY_391_MANTER=1: limpeza pulada)", {k: estado.get(k) for k in ("orc", "ev")}
            )
        else:
            cenario("13. limpeza", cen_13_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
