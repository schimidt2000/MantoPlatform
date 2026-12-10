"""Verificação da feature 374 — hora extra no dia do evento.

Cenários = tabela "Verificação" da spec (numeração dela). DEVEM falhar como recusa: 9a (Casting
aplica → 403), 10 (a chave do cliente não pode existir para o Casting), 11 (Figurino → 403), 12 (antes
do dia, cancelado, grupo → 409), 14b/14c (desfazer recusado), 15b (não-Superadmin nas Configurações →
403) e 16 (evento mudou → 409 `conta_mudou`).

Dublês: Google Agenda (`update_event` conta as chamadas e pode falhar de propósito), Maps, e-mail
(`MAIL_SUPPRESS_SEND` conferido no início). Eventos descartáveis de HOJE, marcados pelo
`google_event_id` e pelo local com o prefixo, `source="platform"`. Requisições HTTP FORA do
`app_context`; escrita conferida por conexão separada. A tabela de preços é fotografada no início e
devolvida no fim.

Os valores esperados são os da tabela de preços de dezembro de 2026 (ator de show R$ 400 em 4h,
cantor R$ 550, coordenador R$ 400, técnico R$ 850). Em 24 e 25/12 a faixa de Natal muda a tabela e
os números deste verify não valem.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv/Scripts/python.exe specs/374-calculadora-hora-extra/verify_374.py
"""

from __future__ import annotations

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

PREFIX = "__v374_"
SENHA = "verify-374-senha"
PERSONAGENS_SHOW = ("Luke", "Leia", "Han", "Chewie", "Lando", "Rey")
KIND_ELENCO = "evento.hora_extra_elenco"
KIND_DECIDIDA = "evento.hora_extra_decidida"
#: O que nunca pode chegar ao Casting (FR-030): nome de chave ou de campo do lado do cliente.
CHAVES_DO_CLIENTE = (
    "cliente",
    "valor_cliente",
    "markup",
    "total_funcoes",
    "valor_funcao",
    "valor_hora_funcao",
    "venda_atual",
    "venda_nova",
    "imposto",
)

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
google: dict = {"chamadas": [], "falhar": False}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── dublês ──────────────────────────────────────────────────────────────────────────────────────


def _fake_insert(*_a, **_k):
    return {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}", "htmlLink": "https://fake.local"}


def _fake_update(*args, **_k):
    if google["falhar"]:
        raise RuntimeError("Google fora do ar (dublê)")
    google["chamadas"].append(args)
    return {}


maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_routes._lookup_sp_status = lambda _loc: False
cal_routes._mark_talents_worked = lambda: None
cal_service.insert_event = _fake_insert
cal_service.update_event = _fake_update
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


def _igual(obtido, esperado, o_que: str) -> None:
    _garante(
        Decimal(str(obtido)) == Decimal(str(esperado)), f"{o_que}: {obtido} (esperado {esperado})"
    )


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


def _post(chave: str, caminho: str, corpo: dict | None = None):
    return _cliente(chave).post(caminho, json=corpo or {})


def _erro(r) -> dict:
    return (r.get_json() or {}).get("error") or {}


def _calc(chave: str, eid: int, minutos: int, role_ids: list[int] | None = None, espera: int = 200):
    corpo: dict = {"minutos": minutos}
    if role_ids is not None:
        corpo["role_ids"] = role_ids
    r = _post(chave, f"/api/events/{eid}/hora-extra/calcular", corpo)
    _garante(
        r.status_code == espera,
        f"calcular ({chave}, evento {eid}) → {r.status_code} {r.get_data(as_text=True)[:300]}",
    )
    return r.get_json()


def _linha(conta: dict, personagem: str) -> dict:
    achada = next((x for x in conta["linhas"] if x["personagem"] == personagem), None)
    _garante(
        achada is not None,
        f"sem linha de {personagem!r}: {[x['personagem'] for x in conta['linhas']]}",
    )
    return achada


def _marcadas(conta: dict, menos: tuple[str, ...] = ()) -> list[int]:
    return [x["role_id"] for x in conta["linhas"] if x["personagem"] not in menos]


def _aplicar(chave: str, eid: int, conta: dict, role_ids: list[int] | None = None, **extra):
    corpo = {
        "minutos": conta["minutos"],
        "role_ids": role_ids if role_ids is not None else _marcadas(conta),
        "assinatura": conta["assinatura"],
    }
    corpo.update(extra)
    return _post(chave, f"/api/events/{eid}/hora-extra/aplicar", corpo)


def _detalhe(chave: str, eid: int) -> dict:
    r = _cliente(chave).get(f"/api/events/{eid}")
    _garante(r.status_code == 200, f"GET evento ({chave}) → {r.status_code}")
    return r.get_json()


def _evento(eid: int):
    return _no_banco(
        "SELECT sale_value, sale_value_gross, start_at, end_at, with_invoice FROM calendar_events WHERE id = :i",
        i=eid,
    )[0]


def _vagas(eid: int) -> dict:
    linhas = _no_banco(
        "SELECT id, character_name, talent_id, cache_value, cache_cap, cache_cap_note, teto_autorizado, "
        "payment_status, event_changed_at FROM event_roles WHERE event_id = :i ORDER BY id",
        i=eid,
    )
    return {v.character_name: v for v in linhas}


def _registros(eid: int) -> list:
    return _no_banco(
        "SELECT id, situacao, minutos, total_caches, total_funcoes, markup, ajuste, valor_cliente, "
        "venda_antes, venda_depois, termino_antes, termino_depois, mexeu_no_termino, "
        "confirmado_por_nome, aplicado_por_nome, encerrado_por_nome "
        "FROM horas_extras_do_evento WHERE event_id = :i ORDER BY id",
        i=eid,
    )


def _linhas_do_registro(rid: int) -> dict:
    linhas = _no_banco(
        "SELECT personagem, funcao, referencia, hora_funcao, hora_pessoa, valor_funcao, valor_pessoa, "
        "cache_antes, cache_depois, cap_antes, cap_depois FROM horas_extras_linhas WHERE hora_extra_id = :i",
        i=rid,
    )
    return {x.personagem: x for x in linhas}


def _acrescimos(eid: int) -> list:
    return _no_banco(
        "SELECT tipo, amount_brl, value, is_percent, is_bv FROM event_acrescimos WHERE event_id = :i ORDER BY id",
        i=eid,
    )


def _avisos(chave: str, eid: int, kind: str) -> list:
    return _no_banco(
        "SELECT title, body, read_at FROM notifications WHERE user_id = :u AND kind = :k "
        "AND entity_type = 'calendar_event' AND entity_id = :e ORDER BY id",
        u=estado[chave],
        k=kind,
        e=eid,
    )


def _foto(eid: int) -> str:
    """O que a hora extra não pode tocar antes de "Aplicar": venda, término, cachês e acréscimos."""
    ev = _evento(eid)
    vagas = {
        n: (str(v.cache_value), str(v.cache_cap), v.payment_status) for n, v in _vagas(eid).items()
    }
    return json.dumps(
        [
            str(ev.sale_value),
            str(ev.sale_value_gross),
            str(ev.end_at),
            vagas,
            len(_acrescimos(eid)),
        ],
        sort_keys=True,
    )


def _sem_chaves_do_cliente(obj, onde: str) -> None:
    if isinstance(obj, dict):
        for chave, valor in obj.items():
            _garante(chave not in CHAVES_DO_CLIENTE, f"{onde}: a chave {chave!r} chegou ao Casting")
            _sem_chaves_do_cliente(valor, onde)
    elif isinstance(obj, list):
        for item in obj:
            _sem_chaves_do_cliente(item, onde)


# ── semente ─────────────────────────────────────────────────────────────────────────────────────


def _orcamento(performers: list[dict]) -> int:
    corpo = {
        "performers": performers,
        "coordenador_qty": 1,
        "event_date": estado["hoje"].isoformat(),
        "event_time": "12:00",
        "client_name": f"{PREFIX}Cliente",
        "event_location": f"{PREFIX}Salão",
    }
    c = _cliente("com")
    r = c.post("/api/orcamento/calcular", json=corpo)
    _garante(
        r.status_code == 200,
        f"calcular orçamento → {r.status_code} {r.get_data(as_text=True)[:300]}",
    )
    j = r.get_json()
    r = c.post("/api/orcamento/salvar", json={"quote": j["quote"], "snapshot": j["snapshot"]})
    _garante(
        r.status_code == 201, f"salvar orçamento → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    return r.get_json()["id"]


def _evento_direto(
    titulo: str,
    tipo: str,
    inicio_hora: int,
    horas: int,
    vagas: list[tuple],
    *,
    venda: float | None = 3000.0,
    orc: int | None = None,
    dia_mais: int = 0,
    **campos,
) -> int:
    """Evento descartável criado direto no banco. `vagas`: (nome, tipo, talento, cachê, limite)."""
    dia = datetime.combine(estado["hoje"] + timedelta(days=dia_mais), datetime.min.time())
    inicio = dia.replace(hour=inicio_hora)
    ev = CalendarEvent(
        title=titulo,
        event_type=tipo,
        start_at=inicio,
        end_at=inicio + timedelta(hours=horas),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source="platform",
        location=f"{PREFIX}Salão",
        is_outside_sp=False,
        seller_id=estado["com"],
        sale_value=venda,
        sale_value_gross=venda,
        sale_date=estado["hoje"],
        with_invoice=False,
        orcamento_history_id=orc,
        **campos,
    )
    db.session.add(ev)
    db.session.flush()
    for nome, role_type, talento, cache, limite in vagas:
        db.session.add(
            EventRole(
                event_id=ev.id,
                character_name=nome,
                role_type=role_type,
                talent_id=talento,
                cache_value=cache,
                cache_cap=limite,
                assigned_at=now_sp() if talento else None,
            )
        )
    db.session.commit()
    return ev.id


def limpar() -> None:
    ids = [
        r[0]
        for r in _no_banco(
            "SELECT id FROM calendar_events WHERE google_event_id LIKE :p OR location LIKE :p",
            p=f"{PREFIX}%",
        )
    ]
    # O satélite primeiro: ele aponta para o principal.
    db.session.execute(
        text("UPDATE calendar_events SET group_leader_id = NULL WHERE location LIKE :p"),
        {"p": f"{PREFIX}%"},
    )
    for eid in ids:
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'calendar_event' AND entity_id = :i"
            ),
            {"i": eid},
        )
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'alteracao_de_cache' AND entity_id IN "
                "(SELECT id FROM alteracoes_de_cache WHERE event_id = :i)"
            ),
            {"i": eid},
        )
        for tabela in (
            "horas_extras_do_evento",
            "alteracoes_de_cache",
            "diferencas_de_cache",  # feature 383: hora extra em vaga no banco gera diferença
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


def _tabela_de_precos() -> str | None:
    return _no_banco("SELECT pricing_config FROM site_settings WHERE id = 1")[0][0]


def preparar() -> None:
    estado["hoje"] = now_sp().date()
    estado["precos"] = _tabela_de_precos()
    with app.app_context():
        _garante(
            app.config.get("MAIL_SUPPRESS_SEND") is True,
            "MAIL_SUPPRESS_SEND desligado — e-mail iria a gente real",
        )
        _garante(
            app.config.get("CALENDAR_SUPPRESS_EVENT_WRITES") is True,
            "CALENDAR_SUPPRESS_EVENT_WRITES desligado — o verify espera a trava ligada",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        estado["fig"] = _usuario("fig", RoleName.FIGURINO)
        estado["fin"] = _usuario("fin", RoleName.FINANCEIRO)
        talentos = Talent.query.filter_by(status="active").order_by(Talent.id).limit(12).all()
        _garante(len(talentos) == 12, "o espelho precisa de 12 talentos ativos")
        t = [x.id for x in talentos]
        estado["nomes"] = {x.id: x.full_name for x in talentos}
        estado["t"] = t

    show = [
        {"type": "ator", "subtipo": "cara_limpa", "nome": n, "show": True} for n in PERSONAGENS_SHOW
    ]
    show.append({"type": "ator", "subtipo": "cantor", "nome": "Apresentador", "show": True})
    estado["orc_show"] = _orcamento(show)
    estado["orc_rec"] = _orcamento(
        [
            {"type": "especial", "personagem": "Perna de Pau", "nome": "Pernalta A"},
            {"type": "especial", "personagem": "Perna de Pau", "nome": "Pernalta B"},
            {"type": "ator", "subtipo": "cara_limpa", "nome": "Finn"},
        ]
    )

    with app.app_context():
        # Show de 2h vendido pela tabela: é o evento de 06/12 da spec.
        vagas_show = [(n, "character", t[i], 350, 350) for i, n in enumerate(PERSONAGENS_SHOW)]
        vagas_show += [
            ("Apresentador", "character", t[6], 500, 500),
            ("Coordenador", "extra", t[7], 350, 350),
            ("Técnico de Som", "extra", t[8], 800, 800),
            ("Técnico de Som (Presença)", "extra", t[9], None, None),
        ]
        estado["ev_show"] = _evento_direto(
            "(SHOW) STAR WARS", "SHOW", 12, 2, vagas_show, venda=8349.0, orc=estado["orc_show"]
        )
        # Receptivo de 2h: a Pernalta A foi combinada a cachê de ator, a B no valor da função.
        estado["ev_rec"] = _evento_direto(
            "(R&I) CIRCO",
            "R&I",
            15,
            2,
            [
                ("Pernalta A", "character", t[0], 250, 450),
                ("Pernalta B", "character", t[1], 450, 450),
                ("Finn", "character", t[2], 250, 250),
                ("Coordenador", "extra", t[3], 300, 300),
            ],
            venda=3000.0,
            orc=estado["orc_rec"],
        )
        # Sem orçamento ligado: a função sai do nome da vaga.
        estado["ev_sem"] = _evento_direto(
            "(R&I) MÍSTICA",
            "R&I",
            10,
            2,
            [
                ("Mística", "character", t[0], 250, None),
                ("Coordenador", "extra", t[1], 300, None),
                ("Maquiador", "extra", t[2], 150, None),
                ("Vazia", "character", None, None, None),
                ("Sem Cachê", "character", t[3], None, None),
            ],
            venda=2000.0,
        )
        um = [("Mística", "character", t[4], 200, None)]
        estado["ev_1h"] = _evento_direto("(R&I) UMA HORA", "R&I", 9, 1, um, venda=900.0)
        estado["ev_4h"] = _evento_direto("(R&I) QUATRO HORAS", "R&I", 9, 4, um, venda=1500.0)
        estado["ev_fut"] = _evento_direto("(R&I) AMANHÃ", "R&I", 10, 2, um, dia_mais=1)
        estado["ev_canc"] = _evento_direto(
            "(R&I) CANCELADO", "R&I", 10, 2, um, cancelled_at=now_sp()
        )
        estado["ev_lider"] = _evento_direto("(R&I) GRUPO DIA 1", "R&I", 10, 2, um)
        estado["ev_sat"] = _evento_direto(
            "(R&I) GRUPO DIA 2", "R&I", 10, 2, um, venda=None, group_leader_id=estado["ev_lider"]
        )


# ── História 1 — a conta do elenco ──────────────────────────────────────────────────────────────


def cen_01_show_duas_horas() -> None:
    conta = _calc("cast", estado["ev_show"], 120)
    for nome in PERSONAGENS_SHOW:
        linha = _linha(conta, nome)
        _igual(linha["valor_hora"], 100, f"hora extra de {nome}")
        _igual(linha["valor_a_mais"], 200, f"2h a mais de {nome}")
        _igual(linha["cache_novo"], 550, f"cachê novo de {nome}")
    _igual(_linha(conta, "Apresentador")["valor_a_mais"], 280, "cantor")
    _igual(_linha(conta, "Coordenador")["valor_a_mais"], 200, "coordenador")
    _igual(_linha(conta, "Técnico de Som")["valor_a_mais"], 440, "técnico")
    _igual(conta["total_caches"], 2120, "total de cachês")
    _garante(len(conta["linhas"]) == 9, f"{len(conta['linhas'])} linhas (esperadas 9)")
    fora = [f["personagem"] for f in conta["fora"]]
    _garante(fora == ["Técnico de Som (Presença)"], f"fora da conta: {fora}")
    _garante(conta["termino_novo"].endswith("16:00:00"), f"término novo: {conta['termino_novo']}")
    texto = conta["texto_elenco"]
    _garante(
        estado["nomes"][estado["t"][0]] in texto and "200" in texto,
        "texto do elenco sem nome ou valor",
    )
    _garante("3.180" not in texto and "8.349" not in texto, "texto do elenco com valor de venda")
    estado["conta_show_cast"] = conta


def cen_02_trinta_minutos() -> None:
    conta = _calc("cast", estado["ev_show"], 30)
    _igual(_linha(conta, "Luke")["valor_a_mais"], 50, "30 min de personagem")
    _igual(_linha(conta, "Apresentador")["valor_a_mais"], 70, "30 min de cantor")
    _igual(_linha(conta, "Coordenador")["valor_a_mais"], 50, "30 min de coordenador")
    _igual(_linha(conta, "Técnico de Som")["valor_a_mais"], 110, "30 min de técnico")
    _igual(conta["total_caches"], 530, "total de 30 min")
    for ruim in (0, 45, 270, "x", None):
        r = _post("cast", f"/api/events/{estado['ev_show']}/hora-extra/calcular", {"minutos": ruim})
        _garante(r.status_code == 400, f"minutos={ruim!r} → {r.status_code}")
        _garante(
            "minutos" in (_erro(r).get("fields") or {}), f"minutos={ruim!r}: sem o campo no erro"
        )


def cen_03_receptivo_uma_hora() -> None:
    conta = _calc("cast", estado["ev_rec"], 60)
    _igual(_linha(conta, "Finn")["valor_a_mais"], 80, "ator de receptivo")
    _igual(_linha(conta, "Coordenador")["valor_a_mais"], 90, "coordenador de receptivo")


# ── História 2 — a conta do cliente ─────────────────────────────────────────────────────────────


def cen_04_comercial_ve_a_conta() -> None:
    conta = _calc("com", estado["ev_show"], 120)
    cli = conta.get("cliente")
    _garante(isinstance(cli, dict), "Comercial sem o bloco do cliente")
    _igual(cli["total_funcoes"], 2120, "total pela função vendida")
    _igual(cli["markup"], 1.5, "markup da hora extra")
    _igual(cli["valor"], 3180, "valor do cliente")
    _garante(
        cli["com_nota"] is False and Decimal(str(cli["imposto"])) == 0, "sem nota: imposto zero"
    )
    _igual(cli["venda_atual"], 8349, "venda atual")
    _igual(cli["venda_nova"], 11529, "venda nova")
    _garante(
        "3.180" in cli["mensagem"] and "2h" in cli["mensagem"], f"mensagem: {cli['mensagem']!r}"
    )
    _igual(conta["total_caches"], 2120, "a Comercial vê o total de cachês")
    _garante(
        "cache_atual" not in _linha(conta, "Luke"), "a Comercial recebeu o cachê inteiro da pessoa"
    )
    estado["conta_show_com"] = conta


def cen_05_venda_de_1h_e_de_4h() -> None:
    for chave in ("ev_1h", "ev_4h"):
        conta = _calc("com", estado[chave], 60)
        _igual(_linha(conta, "Mística")["valor_a_mais"], 80, f"{chave}: hora do ator")
        _igual(conta["cliente"]["valor"], 120, f"{chave}: cliente = 80 × 1,5")
    # Com nota fiscal: a mesma conta do orçamento (÷ 0,84), para o real de cima.
    with app.app_context():
        CalendarEvent.query.get(estado["ev_1h"]).with_invoice = True
        db.session.commit()
    cli = _calc("com", estado["ev_1h"], 60)["cliente"]
    _garante(cli["com_nota"] is True, "com nota não marcada")
    _igual(cli["base"], 120, "base antes da nota")
    _igual(cli["valor"], 143, "cliente com nota (120 ÷ 0,84 → 143)")
    _igual(cli["imposto"], 23, "linha do imposto")
    with app.app_context():
        CalendarEvent.query.get(estado["ev_1h"]).with_invoice = False
        db.session.commit()


def cen_06_desmarcar_alguem() -> None:
    cheia = estado["conta_show_com"]
    conta = _calc("com", estado["ev_show"], 120, _marcadas(cheia, menos=("Luke",)))
    _garante(_linha(conta, "Luke")["marcada"] is False, "Luke continua marcado")
    _igual(conta["total_caches"], 1920, "total sem o Luke")
    _igual(conta["cliente"]["valor"], 2880, "cliente sem o Luke (1.920 × 1,5)")
    r = _post(
        "com",
        f"/api/events/{estado['ev_show']}/hora-extra/calcular",
        {"minutos": 60, "role_ids": []},
    )
    _garante(r.status_code == 200, f"ninguém marcado → {r.status_code}")
    _igual(r.get_json()["total_caches"], 0, "ninguém marcado: total zero")


def cen_06a_especial_combinada_abaixo() -> None:
    conta = _calc("com", estado["ev_rec"], 60)
    a, b = _linha(conta, "Pernalta A"), _linha(conta, "Pernalta B")
    _igual(a["valor_hora"], 80, "Pernalta A recebe pela linha de ator")
    _igual(a["valor_hora_funcao"], 130, "Pernalta A: função vendida")
    _igual(a["valor_funcao"], 130, "Pernalta A: entra no cliente pela função")
    _igual(b["valor_hora"], 130, "Pernalta B recebe pela função")
    _igual(conta["total_caches"], 380, "cachês (80 + 130 + 80 + 90)")
    _igual(conta["cliente"]["total_funcoes"], 430, "funções (130 + 130 + 80 + 90)")
    _igual(conta["cliente"]["valor"], 645, "cliente (430 × 1,5)")
    cast = _calc("cast", estado["ev_rec"], 60)
    _igual(_linha(cast, "Pernalta A")["valor_hora"], 80, "o Casting vê os R$ 80")
    # A marca explica na tela por que A e B, na mesma função, recebem horas diferentes; vai também
    # para o Casting porque é fato de cachê, não de venda.
    _garante(_linha(cast, "Pernalta A")["abaixo_da_tabela"] is True, "A: marca de abaixo da tabela")
    _garante(_linha(cast, "Pernalta B")["abaixo_da_tabela"] is False, "B: sem a marca")


# ── Quem vê o quê e quem pode ───────────────────────────────────────────────────────────────────


def cen_10_casting_sem_valor_do_cliente() -> None:
    _sem_chaves_do_cliente(estado["conta_show_cast"], "cálculo")
    _garante(
        "cache_atual" in _linha(estado["conta_show_cast"], "Luke"), "o Casting perdeu o cachê atual"
    )
    det = _detalhe("cast", estado["ev_show"])
    bloco = det.get("hora_extra")
    _garante(isinstance(bloco, dict), "Casting sem a chave hora_extra no evento")
    _garante(
        bloco["disponivel"] is True and bloco["pode_confirmar_elenco"] is True, f"bloco: {bloco}"
    )
    _garante(
        bloco["pode_aplicar"] is False and bloco["ve_cliente"] is False,
        "Casting com poder de aplicar",
    )
    _sem_chaves_do_cliente(bloco, "detalhe do evento")
    com = _detalhe("com", estado["ev_show"])["hora_extra"]
    _garante(
        com["pode_aplicar"] is True and com["pode_confirmar_elenco"] is False, f"Comercial: {com}"
    )
    _garante(
        "hora_extra" not in _detalhe("fig", estado["ev_show"]),
        "Figurino recebeu a chave hora_extra",
    )
    # "Ver como" Casting: o Superadmin deixa de receber a conta do cliente.
    c = _cliente("sa")
    r = c.post("/api/auth/impersonate", json={"role": "CASTING"})
    _garante(r.status_code == 200, f"impersonate → {r.status_code}")
    r = c.post(f"/api/events/{estado['ev_show']}/hora-extra/calcular", json={"minutos": 60})
    _garante(r.status_code == 200, f"calcular como Casting → {r.status_code}")
    _sem_chaves_do_cliente(r.get_json(), "Ver como Casting")


def cen_11_papel_sem_permissao() -> None:
    eid = estado["ev_show"]
    conta = estado["conta_show_com"]
    antes = _foto(eid)
    r = _post("fig", f"/api/events/{eid}/hora-extra/calcular", {"minutos": 60})
    _garante(r.status_code == 403, f"Figurino calcula → {r.status_code}")
    _garante(_aplicar("fig", eid, conta).status_code == 403, "Figurino aplicou")
    corpo = {"minutos": 120, "role_ids": _marcadas(conta), "assinatura": conta["assinatura"]}
    r = _post("fig", f"/api/events/{eid}/hora-extra/elenco-confirmado", corpo)
    _garante(r.status_code == 403, f"Figurino confirma elenco → {r.status_code}")
    # Financeiro consulta com a conta do cliente e não aplica nem confirma elenco.
    fin = _calc("fin", eid, 120)
    _igual(fin["cliente"]["valor"], 3180, "Financeiro vê o valor do cliente")
    _garante(_aplicar("fin", eid, fin).status_code == 403, "Financeiro aplicou")
    r = _post("com", f"/api/events/{eid}/hora-extra/elenco-confirmado", corpo)
    _garante(r.status_code == 403, f"Comercial marcou elenco confirmado → {r.status_code}")
    r = _post("sa", "/api/events/999999999/hora-extra/calcular", {"minutos": 60})
    _garante(r.status_code == 404, f"evento inexistente → {r.status_code}")
    _garante(_foto(eid) == antes and not _registros(eid), "alguma recusa gravou algo")


def cen_12_fora_do_dia_e_do_escopo() -> None:
    r = _post("com", f"/api/events/{estado['ev_fut']}/hora-extra/calcular", {"minutos": 60})
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "antes_do_dia",
        f"amanhã → {r.status_code} {_erro(r)}",
    )
    _garante("segue a tabela" in _erro(r).get("message", ""), f"frase: {_erro(r).get('message')!r}")
    det = _detalhe("com", estado["ev_fut"])["hora_extra"]
    _garante(
        det["disponivel"] is False and det["codigo"] == "antes_do_dia", f"detalhe de amanhã: {det}"
    )
    for chave in ("ev_canc", "ev_lider", "ev_sat"):
        r = _post("sa", f"/api/events/{estado[chave]}/hora-extra/calcular", {"minutos": 60})
        _garante(
            r.status_code == 409 and _erro(r).get("codigo") == "fora_do_escopo",
            f"{chave} → {r.status_code} {_erro(r)}",
        )
        _garante(bool(_erro(r).get("message")), f"{chave}: recusa sem frase")
        corpo = {"minutos": 60, "role_ids": [], "assinatura": "x"}
        r = _post("sa", f"/api/events/{estado[chave]}/hora-extra/aplicar", corpo)
        _garante(r.status_code == 409, f"{chave}: aplicar → {r.status_code}")
        _garante(not _registros(estado[chave]), f"{chave}: gravou registro")
    r = _post(
        "sa",
        f"/api/events/{estado['ev_fut']}/hora-extra/aplicar",
        {"minutos": 60, "role_ids": [], "assinatura": "x"},
    )
    _garante(r.status_code == 409 and not _registros(estado["ev_fut"]), "aplicou antes do dia")


def cen_17_fora_da_conta() -> None:
    conta = _calc("cast", estado["ev_sem"], 60)
    fora = {f["personagem"]: f["motivo"] for f in conta["fora"]}
    _garante(set(fora) == {"Maquiador", "Vazia", "Sem Cachê"}, f"fora da conta: {sorted(fora)}")
    _garante(all(fora.values()), f"motivo vazio: {fora}")
    mistica = _linha(conta, "Mística")
    _garante(mistica["referencia"] == "padrao_ator", f"referência: {mistica['referencia']}")
    _igual(mistica["valor_hora"], 80, "personagem sem referência = ator de receptivo")
    _igual(_linha(conta, "Coordenador")["valor_hora"], 90, "coordenador pela linha dele")
    _igual(conta["total_caches"], 170, "total (80 + 90)")


# ── História 3 — Casting confirma, Comercial aplica ─────────────────────────────────────────────


def _confirmar_elenco_no_receptivo() -> dict:
    eid = estado["ev_rec"]
    conta = _calc("cast", eid, 60)
    ficam = _marcadas(conta, menos=("Pernalta B",))
    conta = _calc("cast", eid, 60, ficam)
    corpo = {"minutos": 60, "role_ids": ficam, "assinatura": conta["assinatura"]}
    r = _post("cast", f"/api/events/{eid}/hora-extra/elenco-confirmado", corpo)
    _garante(
        r.status_code == 200,
        f"elenco confirmado → {r.status_code} {r.get_data(as_text=True)[:300]}",
    )
    estado["ficam_rec"] = ficam
    return r.get_json()


def cen_09_elenco_confirmado() -> None:
    eid = estado["ev_rec"]
    antes = _foto(eid)
    resposta = _confirmar_elenco_no_receptivo()
    _sem_chaves_do_cliente(resposta.get("hora_extra"), "resposta do elenco confirmado")
    _garante(_foto(eid) == antes, "elenco confirmado mexeu em venda, cachê ou horário")
    regs = _registros(eid)
    _garante(len(regs) == 1 and regs[0].situacao == "aguardando", f"registros: {regs}")
    _igual(regs[0].total_caches, 250, "cachês da conta guardada (80 + 80 + 90)")
    _igual(regs[0].valor_cliente, 450, "valor do cliente da conta guardada (300 × 1,5)")
    _garante(
        regs[0].confirmado_por_nome == f"{PREFIX}cast",
        f"quem confirmou: {regs[0].confirmado_por_nome}",
    )
    _garante(len(_linhas_do_registro(regs[0].id)) == 3, "linhas da conta guardada")
    avisos = _avisos("com", eid, KIND_ELENCO)
    _garante(len(avisos) == 1, f"aviso à Comercial: {len(avisos)}")
    _garante("450" in (avisos[0].body or ""), f"aviso sem o valor a cobrar: {avisos[0].body!r}")
    _garante(not _avisos("cast", eid, KIND_ELENCO), "o autor recebeu o próprio aviso")
    # A Comercial abre a conta pronta; o Casting vê a dele sem o valor do cliente.
    reg = _detalhe("com", eid)["hora_extra"]["registros"][0]
    _garante(reg["situacao"] == "aguardando" and len(reg["linhas"]) == 3, f"registro: {reg}")
    _igual(reg["valor_cliente"], 450, "registro para a Comercial")
    _sem_chaves_do_cliente(_detalhe("cast", eid)["hora_extra"], "registro para o Casting")
    # Confirmar de novo regrava a mesma conta (no máximo uma aguardando por evento).
    _confirmar_elenco_no_receptivo()
    _garante(len(_registros(eid)) == 1, "segunda confirmação criou outra conta")
    estado["reg_rec"] = regs[0].id


def cen_09a_casting_nao_aplica() -> None:
    eid = estado["ev_rec"]
    antes = _foto(eid)
    conta = _calc("cast", eid, 60, estado["ficam_rec"])
    r = _aplicar("cast", eid, conta, estado["ficam_rec"])
    _garante(r.status_code == 403, f"Casting aplicou → {r.status_code}")
    r = _post("cast", f"/api/horas-extras/{estado['reg_rec']}/descartar")
    _garante(r.status_code == 403, f"Casting descartou → {r.status_code}")
    _garante(_foto(eid) == antes, "a recusa gravou algo")
    _garante(_registros(eid)[0].situacao == "aguardando", "a conta saiu de aguardando")


def cen_09b_comercial_descarta() -> None:
    eid = estado["ev_rec"]
    antes = _foto(eid)
    r = _post("com", f"/api/horas-extras/{estado['reg_rec']}/descartar")
    _garante(r.status_code == 200, f"descartar → {r.status_code} {r.get_data(as_text=True)[:300]}")
    reg = _registros(eid)[0]
    _garante(
        reg.situacao == "descartada" and reg.encerrado_por_nome == f"{PREFIX}com",
        f"registro: {reg}",
    )
    _garante(_foto(eid) == antes, "descartar mexeu no evento")
    avisos = _avisos("cast", eid, KIND_DECIDIDA)
    _garante(len(avisos) == 1, f"aviso ao Casting: {len(avisos)}")
    _garante(
        "450" not in f"{avisos[0].title} {avisos[0].body}",
        "aviso ao Casting com o valor do cliente",
    )
    _garante(
        all(a.read_at is not None for a in _avisos("com", eid, KIND_ELENCO)),
        "o aviso à Comercial ficou aberto",
    )
    r = _post("com", f"/api/horas-extras/{estado['reg_rec']}/descartar")
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "situacao",
        f"descartar de novo → {r.status_code}",
    )


def cen_09c_comercial_aplica_a_conta_pronta() -> None:
    eid = estado["ev_rec"]
    _confirmar_elenco_no_receptivo()
    aguardando = [r for r in _registros(eid) if r.situacao == "aguardando"]
    _garante(len(aguardando) == 1, f"contas aguardando: {len(aguardando)}")
    conta = _calc("com", eid, 60, estado["ficam_rec"])
    r = _aplicar("com", eid, conta, estado["ficam_rec"])
    _garante(r.status_code == 200, f"aplicar → {r.status_code} {r.get_data(as_text=True)[:400]}")
    reg = next(x for x in _registros(eid) if x.id == aguardando[0].id)
    _garante(
        reg.situacao == "aplicada" and reg.aplicado_por_nome == f"{PREFIX}com", f"registro: {reg}"
    )
    _garante(reg.confirmado_por_nome == f"{PREFIX}cast", "perdeu quem confirmou o elenco")
    ev, vagas = _evento(eid), _vagas(eid)
    _igual(ev.sale_value, 3450, "venda")
    _igual(vagas["Pernalta A"].cache_value, 330, "Pernalta A")
    _igual(vagas["Pernalta A"].cache_cap, 530, "limite da Pernalta A")
    _igual(vagas["Pernalta B"].cache_value, 450, "Pernalta B não ficou")
    _igual(vagas["Finn"].cache_value, 330, "Finn")
    _igual(vagas["Coordenador"].cache_value, 390, "Coordenador")
    _garante(ev.end_at.hour == 18, f"término: {ev.end_at}")
    avisos = _avisos("cast", eid, KIND_DECIDIDA)
    _garante(len(avisos) == 2, f"avisos ao Casting: {len(avisos)}")
    _garante(
        "450" not in f"{avisos[-1].title} {avisos[-1].body}",
        "aviso de aplicada com o valor do cliente",
    )
    estado["reg_rec_aplicada"] = reg.id


# ── História 5 — Configurações de Preços ────────────────────────────────────────────────────────


def _salvar_hora_extra(chave: str, ajuste, markup):
    return _post(
        chave, "/api/orcamento/settings", {"hora_extra": {"ajuste": ajuste, "markup": markup}}
    )


def _hora_extra_salva() -> dict | None:
    bruto = _tabela_de_precos()
    return (json.loads(bruto) if bruto else {}).get("hora_extra")


def cen_15_ajuste() -> None:
    r = _salvar_hora_extra("sa", 1.25, 1.5)
    _garante(
        r.status_code == 200, f"salvar ajuste → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    _garante(
        _hora_extra_salva() == {"ajuste": 1.25, "markup": 1.5}, f"salvo: {_hora_extra_salva()}"
    )
    conta = _calc("cast", estado["ev_show"], 60)
    _igual(_linha(conta, "Luke")["valor_hora"], 130, "ator de show com ajuste 1,25")
    r = _post("sa", "/api/orcamento/hora-extra/previa", {"ajuste": 1.25, "markup": 1.5})
    _garante(r.status_code == 200, f"prévia → {r.status_code}")
    previa = {x["funcao"]: x for x in r.get_json()["linhas"]}
    _igual(previa["Ator de show"]["valor_hora"], 130, "prévia: ator de show")
    _igual(previa["Ator de show"]["cliente_hora"], 195, "prévia: cliente do ator de show")
    _igual(
        previa["Ator de receptivo"]["valor_hora"],
        100,
        "prévia: ator de receptivo (75 × 1,25 → 100)",
    )
    # A hora extra já aplicada no receptivo guarda os números de quando foi feita.
    linhas = _linhas_do_registro(estado["reg_rec_aplicada"])
    _igual(linhas["Finn"].hora_pessoa, 80, "registro aplicado mudou com o ajuste")
    _igual(_registros(estado["ev_rec"])[-1].ajuste, 1, "ajuste guardado no registro")


def cen_15a_markup() -> None:
    r = _salvar_hora_extra("sa", 1.0, 2.0)
    _garante(r.status_code == 200, f"salvar markup → {r.status_code}")
    conta = _calc("com", estado["ev_show"], 120)
    _igual(conta["total_caches"], 2120, "cachês iguais com markup 2,0")
    _igual(conta["cliente"]["valor"], 4240, "cliente com markup 2,0")
    reg = next(x for x in _registros(estado["ev_rec"]) if x.id == estado["reg_rec_aplicada"])
    _igual(reg.valor_cliente, 450, "registro aplicado mudou com o markup")
    _igual(reg.markup, 1.5, "markup guardado no registro")
    r = _salvar_hora_extra("sa", 1.0, 1.5)
    _garante(
        r.status_code == 200 and _hora_extra_salva() == {"ajuste": 1.0, "markup": 1.5},
        "não voltou ao padrão",
    )
    estado["conta_show_com"] = _calc("com", estado["ev_show"], 120)


def cen_15b_so_superadmin_configura() -> None:
    antes = _hora_extra_salva()
    for chave in ("com", "cast", "fin"):
        r = _salvar_hora_extra(chave, 2.0, 2.0)
        _garante(r.status_code == 403, f"{chave} salvou a configuração → {r.status_code}")
        r = _post(chave, "/api/orcamento/hora-extra/previa", {"ajuste": 1.0, "markup": 1.5})
        _garante(r.status_code == 403, f"{chave} abriu a prévia → {r.status_code}")
    for ajuste, markup, campo in (
        (0.4, 1.5, "hora_extra.ajuste"),
        (3.1, 1.5, "hora_extra.ajuste"),
        (1.0, 0.9, "hora_extra.markup"),
        (1.0, 3.5, "hora_extra.markup"),
        ("x", 1.5, "hora_extra.ajuste"),
    ):
        r = _salvar_hora_extra("sa", ajuste, markup)
        _garante(r.status_code == 400, f"ajuste={ajuste} markup={markup} → {r.status_code}")
        _garante(campo in (_erro(r).get("fields") or {}), f"sem o campo {campo}: {_erro(r)}")
    _garante(_hora_extra_salva() == antes, "recusa gravou a configuração")


# ── História 3 — Aplicar ────────────────────────────────────────────────────────────────────────


def cen_07_aplicar() -> None:
    eid = estado["ev_show"]
    with app.app_context():
        rey = EventRole.query.filter_by(event_id=eid, character_name="Rey").one()
        rey.invite_status = "accepted"
        db.session.commit()
    conta = _calc("com", eid, 120)
    google["chamadas"].clear()
    app.config["CALENDAR_SUPPRESS_EVENT_WRITES"] = False  # o dublê recebe; nada sai da máquina
    try:
        r = _aplicar("com", eid, conta)
    finally:
        app.config["CALENDAR_SUPPRESS_EVENT_WRITES"] = True
    _garante(r.status_code == 200, f"aplicar → {r.status_code} {r.get_data(as_text=True)[:400]}")
    corpo = r.get_json()
    _garante(isinstance(corpo.get("warnings"), list), "resposta sem warnings")
    ev, vagas = _evento(eid), _vagas(eid)
    _igual(ev.sale_value, 11529, "venda")
    _igual(ev.sale_value_gross, 11529, "valor cheio")
    _garante(
        ev.end_at.hour == 16 and ev.start_at.hour == 12, f"horário: {ev.start_at} → {ev.end_at}"
    )
    acr = [a for a in _acrescimos(eid) if a.tipo == "Hora extra"]
    _garante(len(acr) == 1 and not acr[0].is_bv and not acr[0].is_percent, f"acréscimos: {acr}")
    _igual(acr[0].amount_brl, 3180, "linha de acréscimo")
    for nome in PERSONAGENS_SHOW:
        _igual(vagas[nome].cache_value, 550, f"cachê de {nome}")
        _igual(vagas[nome].cache_cap, 550, f"limite de {nome}")
        _garante("hora extra" in (vagas[nome].cache_cap_note or ""), f"nota do limite de {nome}")
    _igual(vagas["Apresentador"].cache_value, 780, "cantor")
    _igual(vagas["Coordenador"].cache_value, 550, "coordenador")
    _igual(vagas["Técnico de Som"].cache_value, 1240, "técnico")
    _garante(
        vagas["Técnico de Som (Presença)"].cache_value is None, "a vaga de presença ganhou cachê"
    )
    _garante(
        vagas["Rey"].event_changed_at is not None, "convite aceito sem a marca de cachê alterado"
    )
    _garante(vagas["Luke"].event_changed_at is None, "vaga sem convite aceito ganhou a marca")
    regs = _registros(eid)
    _garante(len(regs) == 1 and regs[0].situacao == "aplicada", f"registros: {regs}")
    reg = regs[0]
    _igual(reg.valor_cliente, 3180, "registro: valor do cliente")
    _igual(reg.total_caches, 2120, "registro: cachês")
    _igual(reg.venda_antes, 8349, "registro: venda antes")
    _igual(reg.venda_depois, 11529, "registro: venda depois")
    _garante(
        reg.mexeu_no_termino is True and reg.termino_depois.hour == 16,
        f"registro: término {reg.termino_depois}",
    )
    linhas = _linhas_do_registro(reg.id)
    _garante(len(linhas) == 9, f"linhas do registro: {len(linhas)}")
    _igual(linhas["Luke"].cache_antes, 350, "linha: cachê antes")
    _igual(linhas["Luke"].cache_depois, 550, "linha: cachê depois")
    comissao = _no_banco(
        "SELECT amount, status FROM commission_payments WHERE event_id = :i AND status = 'a_pagar'",
        i=eid,
    )
    _garante(len(comissao) == 1 and comissao[0].amount > 0, f"comissão: {comissao}")
    estado["comissao_1"] = comissao[0].amount
    logs = [x[0] for x in _no_banco("SELECT message FROM event_logs WHERE event_id = :i", i=eid)]
    _garante(
        any("Hora extra" in m and "3.180" in m for m in logs), f"histórico sem a frase: {logs}"
    )
    _garante(len(google["chamadas"]) == 1, f"Google chamado {len(google['chamadas'])} vez(es)")
    _garante(
        google["chamadas"][0][4].hour == 16,
        f"término enviado ao Google: {google['chamadas'][0][4]}",
    )
    _garante(_avisos("cast", eid, KIND_DECIDIDA), "Casting não foi avisado da hora extra aplicada")
    # A conta velha não serve duas vezes: o evento mudou.
    r = _aplicar("com", eid, conta)
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "conta_mudou",
        f"reaplicar a conta velha → {r.status_code}",
    )
    estado["reg_show_1"] = reg.id


def cen_07b_horario_ja_esta_certo() -> None:
    eid = estado["ev_1h"]
    fim = _evento(eid).end_at
    conta = _calc("com", eid, 60)
    r = _aplicar("com", eid, conta, manter_termino=True)
    _garante(r.status_code == 200, f"aplicar → {r.status_code} {r.get_data(as_text=True)[:300]}")
    ev = _evento(eid)
    _garante(ev.end_at == fim, f"o término mudou: {fim} → {ev.end_at}")
    _igual(ev.sale_value, 1020, "venda (900 + 120)")
    _igual(_vagas(eid)["Mística"].cache_value, 280, "cachê")
    _garante(_vagas(eid)["Mística"].cache_cap is None, "vaga sem limite ganhou limite")
    reg = _registros(eid)[0]
    _garante(reg.mexeu_no_termino is False, "registro diz que mexeu no término")


def cen_08_falha_no_meio() -> None:
    from app.calendar import hora_extra_ops

    eid = estado["ev_4h"]
    antes = _foto(eid)
    conta = _calc("com", eid, 60)
    original = hora_extra_ops._avisar_decisao

    def _quebra(*_a, **_k):
        raise RuntimeError("falha de propósito (verify 374)")

    hora_extra_ops._avisar_decisao = _quebra
    try:
        try:
            r = _aplicar("com", eid, conta)
            _garante(r.status_code >= 500, f"a falha virou {r.status_code}")
        except RuntimeError:
            pass  # com TESTING a exceção atravessa o test client
    finally:
        hora_extra_ops._avisar_decisao = original
        with app.app_context():
            db.session.rollback()
    _garante(_foto(eid) == antes, "a falha deixou venda, cachê ou acréscimo gravado")
    _garante(not _registros(eid), "a falha deixou registro")


def cen_16_evento_mudou() -> None:
    eid = estado["ev_4h"]
    conta = _calc("com", eid, 60)
    with app.app_context():
        vaga = EventRole.query.filter_by(event_id=eid, character_name="Mística").one()
        vaga.cache_value = 320
        db.session.commit()
    antes = _foto(eid)
    r = _aplicar("com", eid, conta)
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "conta_mudou",
        f"→ {r.status_code} {_erro(r)}",
    )
    nova = _erro(r).get("conta")
    _garante(
        isinstance(nova, dict) and nova["assinatura"] != conta["assinatura"], "sem a conta refeita"
    )
    _igual(_linha(nova, "Mística")["valor_a_mais"], 80, "conta refeita")
    _garante(_foto(eid) == antes and not _registros(eid), "a recusa gravou algo")
    # Com a conta refeita, aplica.
    r = _aplicar("com", eid, nova)
    _garante(r.status_code == 200, f"aplicar a conta refeita → {r.status_code}")
    _igual(_vagas(eid)["Mística"].cache_value, 400, "cachê (320 + 80)")


def cen_13_segunda_hora_extra() -> None:
    eid = estado["ev_show"]
    with app.app_context():
        leia = EventRole.query.filter_by(event_id=eid, character_name="Leia").one()
        leia.payment_status = "no_banco"
        db.session.commit()
        nome_leia = leia.talent.full_name
    conta = _calc("com", eid, 60)
    _garante(conta["ja_no_banco"] == [nome_leia], f"já no banco: {conta['ja_no_banco']}")
    _igual(_linha(conta, "Luke")["valor_hora"], 100, "a segunda hora extra não rebaixa ninguém")
    _igual(conta["cliente"]["valor"], 1590, "cliente da segunda (1.060 × 1,5)")
    google["falhar"] = True
    app.config["CALENDAR_SUPPRESS_EVENT_WRITES"] = False
    try:
        r = _aplicar("com", eid, conta)
    finally:
        app.config["CALENDAR_SUPPRESS_EVENT_WRITES"] = True
        google["falhar"] = False
    _garante(
        r.status_code == 200,
        f"segunda hora extra → {r.status_code} {r.get_data(as_text=True)[:400]}",
    )
    avisos = " | ".join(r.get_json().get("warnings") or [])
    _garante("no banco" in avisos, f"sem o aviso do cachê no banco: {avisos!r}")
    _garante("Google" in avisos, f"sem o aviso do Google: {avisos!r}")
    ev, vagas = _evento(eid), _vagas(eid)
    _igual(ev.sale_value, 13119, "venda (8.349 + 3.180 + 1.590)")
    _garante(ev.end_at.hour == 17, f"término: {ev.end_at}")
    _igual(vagas["Luke"].cache_value, 650, "Luke (350 + 200 + 100)")
    _igual(vagas["Leia"].cache_value, 650, "Leia")
    _garante(
        vagas["Leia"].payment_status == "no_banco",
        f"situação da Leia: {vagas['Leia'].payment_status}",
    )
    pend = _no_banco(
        "SELECT tipo, valor_antes, valor_depois, conferido_em FROM alteracoes_de_cache WHERE event_id = :i",
        i=eid,
    )
    _garante(
        len(pend) == 1 and pend[0].tipo == "valor_alterado" and pend[0].conferido_em is None,
        f"368: {pend}",
    )
    _igual(pend[0].valor_antes, 550, "368: antes")
    _igual(pend[0].valor_depois, 650, "368: depois")
    regs = [x for x in _registros(eid) if x.situacao == "aplicada"]
    _garante(len(regs) == 2, f"registros aplicados: {len(regs)}")
    _garante(
        len([a for a in _acrescimos(eid) if a.tipo == "Hora extra"]) == 2, "linhas de acréscimo"
    )
    comissao = _no_banco(
        "SELECT amount FROM commission_payments WHERE event_id = :i AND status = 'a_pagar'", i=eid
    )
    _garante(
        len(comissao) == 1 and comissao[0].amount > estado["comissao_1"],
        f"comissão não subiu: {comissao}",
    )
    det = _detalhe("com", eid)["hora_extra"]["registros"]
    _garante(
        [x["id"] for x in det] == [regs[1].id, regs[0].id],
        "registros fora de ordem (mais novo primeiro)",
    )
    estado["reg_show_2"] = regs[1].id


# ── História 4 — desfazer ───────────────────────────────────────────────────────────────────────


def cen_14_desfazer() -> None:
    eid = estado["ev_rec"]
    r = _post("cast", f"/api/horas-extras/{estado['reg_rec_aplicada']}/desfazer")
    _garante(r.status_code == 403, f"Casting desfez → {r.status_code}")
    r = _post("com", f"/api/horas-extras/{estado['reg_rec_aplicada']}/desfazer")
    _garante(r.status_code == 200, f"desfazer → {r.status_code} {r.get_data(as_text=True)[:400]}")
    ev, vagas = _evento(eid), _vagas(eid)
    _igual(ev.sale_value, 3000, "venda de volta")
    _igual(ev.sale_value_gross, 3000, "valor cheio de volta")
    _garante(ev.end_at.hour == 17, f"término de volta: {ev.end_at}")
    _garante(
        not [a for a in _acrescimos(eid) if a.tipo == "Hora extra"], "a linha de acréscimo ficou"
    )
    _igual(vagas["Pernalta A"].cache_value, 250, "Pernalta A de volta")
    _igual(vagas["Pernalta A"].cache_cap, 450, "limite da Pernalta A de volta")
    _garante(
        "hora extra" not in (vagas["Pernalta A"].cache_cap_note or ""), "a nota do limite ficou"
    )
    _igual(vagas["Finn"].cache_value, 250, "Finn de volta")
    _igual(vagas["Coordenador"].cache_value, 300, "Coordenador de volta")
    reg = next(x for x in _registros(eid) if x.id == estado["reg_rec_aplicada"])
    _garante(
        reg.situacao == "desfeita" and reg.encerrado_por_nome == f"{PREFIX}com", f"registro: {reg}"
    )
    _garante(len(_avisos("cast", eid, KIND_DECIDIDA)) == 3, "Casting não foi avisado do desfazer")
    r = _post("com", f"/api/horas-extras/{estado['reg_rec_aplicada']}/desfazer")
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "situacao",
        f"desfazer de novo → {r.status_code}",
    )


def cen_14b_desfazer_com_vaga_no_banco() -> None:
    eid = estado["ev_show"]
    antes = _foto(eid)
    r = _post("com", f"/api/horas-extras/{estado['reg_show_2']}/desfazer")
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "cache_no_banco",
        f"→ {r.status_code} {_erro(r)}",
    )
    _garante(_foto(eid) == antes, "a recusa gravou algo")


def cen_14c_desfazer_a_mais_antiga() -> None:
    eid = estado["ev_show"]
    antes = _foto(eid)
    r = _post("sa", f"/api/horas-extras/{estado['reg_show_1']}/desfazer")
    _garante(r.status_code == 409, f"desfez a mais antiga → {r.status_code}")
    _garante(_erro(r).get("codigo") in ("cache_mudou", "cache_no_banco"), f"código: {_erro(r)}")
    _garante(_foto(eid) == antes, "a recusa gravou algo")
    # Sem a vaga no banco, o motivo é a hora extra mais nova por cima.
    with app.app_context():
        EventRole.query.filter_by(
            event_id=eid, character_name="Leia"
        ).one().payment_status = "nao_pago"
        db.session.commit()
    r = _post("sa", f"/api/horas-extras/{estado['reg_show_1']}/desfazer")
    _garante(
        r.status_code == 409 and _erro(r).get("codigo") == "cache_mudou",
        f"→ {r.status_code} {_erro(r)}",
    )
    # Na ordem certa (a mais nova primeiro), as duas saem e o evento volta ao que foi vendido.
    for chave in ("reg_show_2", "reg_show_1"):
        r = _post("sa", f"/api/horas-extras/{estado[chave]}/desfazer")
        _garante(
            r.status_code == 200,
            f"desfazer {chave} → {r.status_code} {r.get_data(as_text=True)[:300]}",
        )
    ev, vagas = _evento(eid), _vagas(eid)
    _igual(ev.sale_value, 8349, "venda original")
    _garante(ev.end_at.hour == 14, f"término original: {ev.end_at}")
    _igual(vagas["Luke"].cache_value, 350, "Luke original")
    _igual(vagas["Luke"].cache_cap, 350, "limite original")
    _igual(vagas["Técnico de Som"].cache_value, 800, "técnico original")


def cen_18_limpeza() -> None:
    with app.app_context():
        db.session.execute(
            text("UPDATE site_settings SET pricing_config = :c WHERE id = 1"),
            {"c": estado["precos"]},
        )
        db.session.commit()
        limpar()
    _garante(_tabela_de_precos() == estado["precos"], "a tabela de preços não voltou")
    sobra = _no_banco(
        "SELECT COUNT(*) FROM calendar_events WHERE google_event_id LIKE :p OR location LIKE :p",
        p=f"{PREFIX}%",
    )[0][0]
    _garante(sobra == 0, f"{sobra} evento(s) descartável(is) ficaram")
    _garante(
        _no_banco("SELECT COUNT(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0] == 0,
        "usuário ficou",
    )
    orfas = _no_banco(
        "SELECT COUNT(*) FROM horas_extras_linhas l WHERE NOT EXISTS "
        "(SELECT 1 FROM horas_extras_do_evento h WHERE h.id = l.hora_extra_id)"
    )[0][0]
    _garante(orfas == 0, f"{orfas} linha(s) de hora extra órfã(s)")


def main() -> int:
    print("Feature 374 — hora extra no dia do evento")
    preparar()
    passos = [
        ("1. show, 2h a mais: R$ 200 por personagem, total R$ 2.120", cen_01_show_duas_horas),
        ("2. 30 minutos = metade da hora; tempo fora dos blocos é 400", cen_02_trinta_minutos),
        ("3. receptivo, 1 hora: ator R$ 80", cen_03_receptivo_uma_hora),
        ("4. Comercial: cliente R$ 3.180, conta aberta", cen_04_comercial_ve_a_conta),
        ("5. venda de 1h e de 4h: 1,5 nas duas; com nota, ÷ 0,84", cen_05_venda_de_1h_e_de_4h),
        ("6. pessoa desmarcada sai dos dois totais", cen_06_desmarcar_alguem),
        (
            "6a. especial combinada abaixo: pessoa R$ 80, cliente pela função",
            cen_06a_especial_combinada_abaixo,
        ),
        (
            "10. Casting sem valor do cliente (a chave NÃO pode existir)",
            cen_10_casting_sem_valor_do_cliente,
        ),
        (
            "11. Figurino 403; Financeiro consulta e não aplica (DEVE falhar)",
            cen_11_papel_sem_permissao,
        ),
        (
            "12. antes do dia, cancelado e grupo: recusa (DEVE falhar)",
            cen_12_fora_do_dia_e_do_escopo,
        ),
        ("17. vaga vazia, sem cachê e Maquiador fora; sem referência = ator", cen_17_fora_da_conta),
        (
            "9. Casting marca 'Elenco confirmado': conta guardada, Comercial avisada",
            cen_09_elenco_confirmado,
        ),
        ("9a. Casting tenta aplicar (DEVE falhar: 403)", cen_09a_casting_nao_aplica),
        ("9b. Comercial descarta: evento intocado, Casting avisado", cen_09b_comercial_descarta),
        ("9c. Comercial aplica a conta pronta do Casting", cen_09c_comercial_aplica_a_conta_pronta),
        ("15. ajuste 1,25: ator de show R$ 130; aplicada não muda", cen_15_ajuste),
        ("15a. markup 2,0: cliente R$ 4.240, cachês iguais", cen_15a_markup),
        (
            "15b. só o Superadmin configura (DEVE falhar: 403 e 400)",
            cen_15b_so_superadmin_configura,
        ),
        (
            "7. aplicar: venda, acréscimo, cachês, limites, término, registro, comissão",
            cen_07_aplicar,
        ),
        ("7b. 'O horário já está certo': término intocado", cen_07b_horario_ja_esta_certo),
        ("8. falha no meio: nada gravado", cen_08_falha_no_meio),
        ("16. evento mudou entre abrir e aplicar (DEVE falhar: 409)", cen_16_evento_mudou),
        ("13 e 7a. segunda hora extra soma; vaga no banco segue a 368", cen_13_segunda_hora_extra),
        ("14. desfazer com as vagas A pagar: volta tudo", cen_14_desfazer),
        ("14b. desfazer com vaga no banco (DEVE falhar: 409)", cen_14b_desfazer_com_vaga_no_banco),
        ("14c. desfazer a mais antiga de duas (DEVE falhar: 409)", cen_14c_desfazer_a_mais_antiga),
    ]
    manter = os.environ.get("VERIFY_374_MANTER") == "1"
    try:
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        if manter:
            print(
                "  (VERIFY_374_MANTER=1: limpeza pulada)",
                {k: v for k, v in estado.items() if k.startswith(("ev_", "orc_"))},
            )
        else:
            cenario("18. limpeza", cen_18_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
