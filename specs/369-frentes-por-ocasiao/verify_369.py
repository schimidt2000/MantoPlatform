"""Verificação da feature 369 — Frentes por ocasião e sugestão pelo formulário.

Os cenários da tabela da spec, contra o espelho `manto_369` (dump noturno de 01/12; exceção ao `manto_local`
compartilhado registrada no `plan.md`). Nada sai da máquina: o Google Agenda vira dublê e um disjuntor de rede
derruba qualquer conexão que não seja o Postgres local.

Tudo de teste leva `v369-`. Rodar (PowerShell, na raiz do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs/369-frentes-por-ocasiao/verify_369.py
"""

from __future__ import annotations

import json
import os
import socket
import sys
import traceback
import uuid
from collections.abc import Callable
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

_ESCAPES: list[str] = []
_LOCAIS = ("localhost", "127.0.0.1", "::1")
_connect_original = socket.socket.connect
_create_connection_original = socket.create_connection


def _host_de(endereco) -> str:
    return str(endereco[0]) if isinstance(endereco, tuple) and endereco else str(endereco)


def _connect_local(self, endereco):
    if _host_de(endereco) not in _LOCAIS:
        _ESCAPES.append(_host_de(endereco))
        raise OSError(f"verify 369: conexão de saída bloqueada para {_host_de(endereco)}")
    return _connect_original(self, endereco)


def _create_connection_local(endereco, *args, **kwargs):
    if _host_de(endereco) not in _LOCAIS:
        _ESCAPES.append(_host_de(endereco))
        raise OSError(f"verify 369: conexão de saída bloqueada para {_host_de(endereco)}")
    return _create_connection_original(endereco, *args, **kwargs)


socket.socket.connect = _connect_local
socket.create_connection = _create_connection_local

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, select, text  # noqa: E402
from sqlalchemy.orm import selectinload  # noqa: E402

from app import create_app, db, email_service, limiter, maps  # noqa: E402
from app.calendar import frente_ops  # noqa: E402
from app.calendar import routes as cal_routes  # noqa: E402
from app.calendar import service as cal_service  # noqa: E402
from app.constants import MARKETING_FRENTES, RoleName, now_sp  # noqa: E402
from app.marketing import comando_ops  # noqa: E402
from app.models import CalendarEvent, FormResponse, Role, User  # noqa: E402

PREFIX = "v369-"
SENHA = "verify-369-senha"
ORDEM = ["festas", "quinze_anos", "casamento", "corporativo", "adulta", "educamanto", "loja"]

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_service.insert_event = lambda *a, **k: {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}"}
cal_service.update_event = lambda *a, **k: None
cal_service.delete_event = lambda *a, **k: None
email_service._send = lambda *a, **k: True
email_service.send_async = lambda fn, *args: None

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_engine_externo = create_engine(os.environ["DATABASE_URL"], future=True)


def _no_banco(sql: str, **params):
    with _engine_externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _usuario(sufixo: str, papel: str) -> tuple[str, int]:
    email = f"{PREFIX}{sufixo.lower()}@manto.local"
    user = User.query.filter_by(email=email).first()
    if user is None:
        user = User(name=f"{PREFIX}{sufixo}", email=email, is_active=True, has_access=True)
        db.session.add(user)
    user.set_password(SENHA)
    user.roles.clear()
    user.roles.append(Role.query.filter_by(name=papel).one())
    db.session.commit()
    return email, user.id


def _http(email: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": email, "password": SENHA})
    _garante(r.status_code == 200, f"login {email} → {r.status_code}")
    return c


def _evento(titulo: str, *, tipo: str = "R&I", frente: str | None = None) -> int:
    with app.app_context():
        inicio = datetime.combine(
            now_sp().date() + timedelta(days=40), datetime.min.time()
        ).replace(hour=15)
        ev = CalendarEvent(
            google_event_id=f"{PREFIX}g{uuid.uuid4().hex[:10]}",
            title=f"({tipo}) {PREFIX}{titulo}" if tipo else f"{PREFIX}{titulo}",
            event_type=tipo,
            start_at=inicio,
            end_at=inicio + timedelta(hours=2),
            source="platform",
            sale_value=Decimal("1800"),
            sale_value_gross=Decimal("1800"),
            sale_date=now_sp().date(),
            seller_id=estado["ana_id"],
            frente=frente,
        )
        db.session.add(ev)
        db.session.commit()
        return ev.id


def _formulario(
    event_id: int,
    idade: str | None,
    *,
    tipo: str = "comum",
    antigo: bool = False,
    dias_atras: int = 0,
) -> None:
    """Uma resposta ligada ao evento, no formato gravado por `formularios_ops` (`ensure_ascii=False`)."""
    if antigo:
        campos = [
            ["Nome do Aniversariante", "Teste"],
            ["Idade a Completar do Aniversariante", idade or ""],
        ]
    else:
        campos = [["nome_aniversariante", "Nome do Aniversariante", "Teste"]]
        if idade is not None:
            campos.append(["idade_aniversariante", "Idade a Completar do Aniversariante", idade])
    with app.app_context():
        db.session.add(
            FormResponse(
                form_type=tipo,
                data=json.dumps(
                    [{"secao": "Aniversariante", "campos": campos}], ensure_ascii=False
                ),
                contact_name=f"{PREFIX}contato",
                event_id=event_id,
                event_link_source="manual",
                created_at=datetime.utcnow() - timedelta(days=dias_atras),
            )
        )
        db.session.commit()


def _sql_da_frente(event_id: int) -> str:
    with app.app_context():
        return db.session.execute(
            select(frente_ops.frente_sql()).where(CalendarEvent.id == event_id)
        ).scalar_one()


def _corpo_comercial(eid: int, **troca) -> dict:
    with app.app_context():
        ev = db.session.get(CalendarEvent, eid)
        corpo = {
            "sale_value": float(ev.sale_value),
            "sale_value_gross": float(ev.sale_value_gross),
            "transport_value": float(ev.transport_value or 0),
            "with_invoice": bool(ev.with_invoice),
            "is_cortesia_permuta": False,
            "seller_id": ev.seller_id,
            "sale_date": ev.sale_date.isoformat(),
            "commission_rate": None,
            "payment_method": ev.payment_method,
            "payment_installments": ev.payment_installments,
            "payment_due_date": None,
        }
    corpo.update(troca)
    return corpo


# ── Cenários ────────────────────────────────────────────────────────────────────────────────────


def cen_01() -> None:
    _garante(list(MARKETING_FRENTES) == ORDEM, f"ordem das frentes: {list(MARKETING_FRENTES)}")
    slugs = {r[0] for r in _no_banco("SELECT slug FROM marketing_frentes")}
    _garante(slugs == set(ORDEM), f"marketing_frentes: {sorted(slugs)}")
    por_frente = dict(_no_banco("SELECT frente, count(*) FROM marketing_calendario GROUP BY 1"))
    _garante(por_frente == {s: 12 for s in ORDEM}, f"calendário: {por_frente}")
    focos = {
        f: [
            r[0]
            for r in _no_banco(
                "SELECT foco FROM marketing_calendario WHERE frente = :f ORDER BY mes", f=f
            )
        ]
        for f in ("quinze_anos", "casamento", "adulta")
    }
    _garante(any(focos["quinze_anos"]), "15 anos sem o foco herdado de social")
    _garante(
        focos["quinze_anos"] == focos["casamento"], "15 anos e casamento herdaram focos diferentes"
    )
    _garante(not any(focos["adulta"]), "festa adulta nasceu com foco")
    for tabela in (
        "calendar_events",
        "marketing_posts",
        "marketing_propostas",
        "marketing_campanha_frentes",
    ):
        n = _no_banco(f"SELECT count(*) FROM {tabela} WHERE frente = 'social'")[0][0]
        _garante(n == 0, f"{tabela} ainda tem 'social'")


def cen_02() -> None:
    eid = _evento("Halloween da Bia")
    estado["ev_adulta"] = eid
    c = _http(estado["ana"])
    r = c.patch(f"/api/events/{eid}/comercial", json=_corpo_comercial(eid, frente="adulta"))
    _garante(
        r.status_code == 200, f"PATCH comercial → {r.status_code} {r.get_data(as_text=True)[:200]}"
    )
    gravada = _no_banco("SELECT frente FROM calendar_events WHERE id = :i", i=eid)[0][0]
    _garante(gravada == "adulta", f"conexão separada leu {gravada!r}")
    r = c.get(f"/api/events/{eid}")
    frente = r.get_json()["venda"]["frente"]
    _garante(frente["rotulo"] == "Festa adulta" and frente["definida"], f"bloco venda: {frente}")
    _garante([o["slug"] for o in frente["opcoes"]] == ORDEM, "seletor fora de ordem")


def cen_03() -> None:
    with app.app_context():
        hoje = now_sp().date()
        vendas = comando_ops.vendas_por_frente(hoje, hoje)
        _garante(
            vendas.get("adulta", {}).get("vendas", 0) >= 1, f"painel sem a venda adulta: {vendas}"
        )
        _garante(set(vendas) <= set(ORDEM), f"frente fora da lista no painel: {set(vendas)}")
        painel = comando_ops.painel_frentes(hoje, hoje)
        _garante([f["slug"] for f in painel["frente_opcoes"]] == ORDEM, "painel fora de ordem")


def cen_04() -> None:
    eid = estado["ev_adulta"]
    c = _http(estado["ana"])
    r = c.patch(f"/api/events/{eid}/comercial", json=_corpo_comercial(eid, frente="social"))
    corpo = r.get_data(as_text=True)
    _garante(r.status_code == 400, f"'social' deveria ser recusada, veio {r.status_code}")
    _garante("Selecione uma frente da lista." in corpo, f"mensagem: {corpo[:200]}")
    gravada = _no_banco("SELECT frente FROM calendar_events WHERE id = :i", i=eid)[0][0]
    _garante(gravada == "adulta", "a recusa mudou a frente")


def cen_05() -> None:
    casos = []

    def caso(nome, titulo, esperado, *, tipo="R&I", frente=None, forms=()):
        eid = _evento(titulo, tipo=tipo, frente=frente)
        for f in forms:
            _formulario(eid, **f)
        casos.append((nome, eid, esperado))

    caso("4 anos", "Mickey", ("festas", True, "formulario"), forms=[{"idade": "4 anos"}])
    caso("15 anos", "Valsa", ("quinze_anos", True, "formulario"), forms=[{"idade": "15 anos"}])
    caso("35", "Pista", ("adulta", True, "formulario"), forms=[{"idade": "35"}])
    caso("16 anos", "Teen", ("festas", False, None), forms=[{"idade": "16 anos"}])
    caso("sem número", "Bebê", ("festas", False, None), forms=[{"idade": "bebê"}])
    caso(
        "dois irmãos",
        "Irmãos",
        ("festas", True, "formulario"),
        forms=[{"idade": "Chloe (6 anos), Lucca (4)"}],
    )
    caso(
        "corporativo",
        "Shopping",
        ("corporativo", True, "formulario"),
        forms=[{"idade": None, "tipo": "corporativo"}],
    )
    caso(
        "título vence",
        "Debutante 15 ANOS",
        ("quinze_anos", True, "titulo"),
        forms=[{"idade": "4 anos"}],
    )
    caso("casamento no título", "Casamento Ana", ("casamento", True, "titulo"))
    caso("VM vence título", "Mickey casamento", ("loja", True, "titulo"), tipo="VM")
    caso(
        "mais recente vale",
        "Dois forms",
        ("festas", True, "formulario"),
        forms=[{"idade": "35", "dias_atras": 5}, {"idade": "5 anos"}],
    )
    caso(
        "formato antigo",
        "Sessenta",
        ("adulta", True, "formulario"),
        forms=[{"idade": "60 anos", "antigo": True}],
    )
    caso("sem formulário", "Nada", ("festas", False, None))
    eid_gravada = _evento("Gravada", frente="casamento")
    _formulario(eid_gravada, "4 anos")

    with app.app_context():
        for nome, eid, esperado in casos:
            ev = db.session.get(CalendarEvent, eid)
            obtido = frente_ops.sugestao_do_evento(ev)
            _garante(obtido == esperado, f"{nome}: Python {obtido} ≠ {esperado}")
            api = frente_ops.frente_do_evento(ev)
            _garante(
                api["sugestao_origem"] == esperado[2], f"{nome}: origem {api['sugestao_origem']}"
            )
        ev = db.session.get(CalendarEvent, eid_gravada)
        api = frente_ops.frente_do_evento(ev)
        _garante(api["frente"] == "casamento" and api["definida"], f"gravada não venceu: {api}")
    for nome, eid, esperado in casos:
        sql = _sql_da_frente(eid)
        _garante(sql == esperado[0], f"{nome}: SQL {sql} ≠ {esperado[0]}")
    _garante(_sql_da_frente(eid_gravada) == "casamento", "SQL: gravada não venceu")
    _garante(
        frente_ops.sugestao("Festa", "R&I") == ("festas", False), "criação: exclusão virou certa"
    )
    _garante(frente_ops.sugestao("Debut da Lia", "R&I") == ("quinze_anos", True), "criação: debut")


def cen_06() -> None:
    with app.app_context():
        eventos = (
            CalendarEvent.query.filter(CalendarEvent.group_leader_id.is_(None))
            .options(selectinload(CalendarEvent.form_responses))
            .all()
        )
        python = {ev.id: ev.frente or frente_ops.sugestao_do_evento(ev)[0] for ev in eventos}
        sql = dict(
            db.session.execute(
                select(CalendarEvent.id, frente_ops.frente_sql()).where(
                    CalendarEvent.group_leader_id.is_(None)
                )
            ).all()
        )
    diferentes = [(i, python[i], sql.get(i)) for i in python if python[i] != sql.get(i)]
    _garante(not diferentes, f"{len(diferentes)} eventos com Python ≠ SQL, ex.: {diferentes[:5]}")
    estado["total_eventos"] = len(python)
    contagem: dict[str, int] = {}
    for f in python.values():
        contagem[f] = contagem.get(f, 0) + 1
    print(f"         {len(python)} eventos principais; frente (gravada ou sugerida): {contagem}")


def cen_07() -> None:
    casos = {
        "15ANOS · Debutantes": "quinze_anos",
        "CASAMENTO Noivas SP": "casamento",
        "ADULTO Halloween": "adulta",
        "INFANTIL Aniversário": "festas",
        "FESTA · MSG": "festas",
        "CORP Natal": "corporativo",
        "EDU Escolas": "educamanto",
        "LOJA Papai Noel": "loja",
        "SOCIAL Debutantes": None,
    }
    for nome, esperado in casos.items():
        obtido = comando_ops.frente_por_prefixo(nome)
        _garante(obtido == esperado, f"{nome!r} → {obtido} (esperado {esperado})")


def limpar() -> None:
    db.session.rollback()
    eventos = "SELECT id FROM calendar_events WHERE google_event_id LIKE :p OR title LIKE :t"
    params = {"p": f"{PREFIX}%", "t": f"%{PREFIX}%"}
    db.session.execute(text("DELETE FROM form_responses WHERE contact_name LIKE :p"), params)
    for tabela in (
        "commission_payments",
        "event_logs",
        "event_roles",
        "event_clients",
        "event_invoices",
    ):
        db.session.execute(text(f"DELETE FROM {tabela} WHERE event_id IN ({eventos})"), params)
    db.session.execute(
        text("DELETE FROM calendar_events WHERE google_event_id LIKE :p OR title LIKE :t"), params
    )
    for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        user.roles.clear()
        db.session.delete(user)
    db.session.commit()
    sobra = _no_banco(
        "SELECT (SELECT count(*) FROM calendar_events WHERE title LIKE :t)"
        " + (SELECT count(*) FROM form_responses WHERE contact_name LIKE :p)"
        " + (SELECT count(*) FROM users WHERE email LIKE :p)",
        **params,
    )[0][0]
    _garante(sobra == 0, f"sobrou {sobra} registro de teste")


def preparar() -> None:
    estado["ana"], estado["ana_id"] = _usuario("Ana", RoleName.COMERCIAL)


CENARIOS = [
    ("1. migration: sete frentes, calendário 7×12, foco de social herdado, sem 'social'", cen_01),
    ("2. aba Comercial salva 'Festa adulta' (conexão separada confere)", cen_02),
    ("3. painel conta a venda na festa adulta; ordem das sete", cen_03),
    ("4. frente 'social' no corpo (DEVE falhar: 400)", cen_04),
    ("5. sugestão pelo título e pelo formulário, Python e SQL", cen_05),
    ("6. Python = SQL em todo evento principal do banco", cen_06),
    ("7. prefixos de campanha (SOCIAL não vale mais)", cen_07),
]


def main() -> int:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "MAIL_SUPPRESS_SEND desligado")
        banco = db.session.execute(text("SELECT current_database()")).scalar()
        _garante(
            banco == "manto_369" or banco.startswith("manto_lote"),
            f"o verify só roda num espelho descartável (veio {banco})",
        )
        limpar()
        preparar()
    print("Feature 369 — Frentes por ocasião, contra", banco)
    try:
        for nome, fn in CENARIOS:
            cenario(nome, fn)
    finally:
        with app.app_context():
            cenario("8. limpeza", limpar)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK · escapes de rede: {len(_ESCAPES)}")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  - {nome}: {erro}")
    return 0 if ok == len(resultados) and not _ESCAPES else 1


if __name__ == "__main__":
    sys.exit(main())
