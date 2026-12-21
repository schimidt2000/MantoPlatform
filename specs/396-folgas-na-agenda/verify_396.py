"""Verificação da feature 396 — quem está de folga aparece na agenda.

Cenários (spec §Verificação; "DEVE falhar" = a recusa é o que se prova):
 1. Férias de A cruzando a janela: vêm com tipo, início, fim e pessoa.
 2. Ausência aceita de dia inteiro vem ("folga" / "ausencia", sem motivo); a decidir, recusada,
    cancelada e meio período não vêm.
 3. Dia sem expediente na janela: vem sem pessoa, com o nome.
 4. Período de férias removido: não vem.
 5. Janela sem data, inválida, invertida ou maior que 100 dias: 400.
 6. Usuário comum pede as folgas.                                             (DEVE falhar)
 7. O RH lança a folga de B: ausência combinada aceita, decidida pelo RH, e aparece na leitura.
 8. O RH lança folga sobre férias: 409 em_ferias.
 9. Fim antes do início: 400 no campo fim.
10. Usuário comum lança folga.                                                (DEVE falhar)
11. Limpeza.

Datas em março de 2027, longe dos dados reais do espelho; o relógio do RH fica em 21/12/2026 10h.
Requisições HTTP FORA do ``app_context``; toda asserção de escrita lê por conexão separada.

Rodar contra o espelho da feature (PowerShell, na raiz da worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\396-folgas-na-agenda\\verify_396.py
"""

from __future__ import annotations

import os
import sys
import traceback
from collections.abc import Callable
from datetime import date, datetime, time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.models import Ausencia, DiaSemExpediente, Role, User  # noqa: E402
from app.rh import relogio  # noqa: E402

PREFIX = "__v396_"
SENHA = "verify-396-senha"
JANELA = "/api/rh/folgas?inicio=2027-03-01&fim=2027-03-31"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
clientes: dict = {}
_url = os.environ["DATABASE_URL"]
_externo = create_engine(_url, future=True)

relogio.agora = lambda: datetime(2026, 12, 21, 10, 0)


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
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


def _cliente(chave: str):
    if chave not in clientes:
        c = app.test_client()
        r = c.post(
            "/api/auth/login", json={"email": f"{PREFIX}{chave}@manto.local", "password": SENHA}
        )
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
        clientes[chave] = c
    return clientes[chave]


def api(chave: str, metodo: str, caminho: str, *, esperado: int | None = None, **kw):
    r = _cliente(chave).open(caminho, method=metodo, **kw)
    if esperado is not None:
        _garante(
            r.status_code == esperado,
            f"{metodo} {caminho} como {chave} → {r.status_code} {r.get_data(as_text=True)[:300]}",
        )
    return r


def erro(r) -> dict:
    return (r.get_json() or {}).get("error") or {}


def folgas(chave: str = "rh", caminho: str = JANELA) -> list[dict]:
    return api(chave, "GET", caminho, esperado=200).get_json()["folgas"]


def _de(pessoa: str, lista: list[dict]) -> list[dict]:
    return [f for f in lista if (f.get("pessoa") or {}).get("id") == estado[pessoa]]


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def _usuario(sufixo: str, nome: str, papel: str) -> int:
    user = User(name=nome, email=f"{PREFIX}{sufixo}@manto.local", is_active=True, has_access=True)
    user.set_password(SENHA)
    user.must_change_password = False
    user.roles.append(Role.query.filter_by(name=papel).one())
    user.admitido_em = date(2024, 1, 1)
    user.ferias_dias_por_ano = 30
    db.session.add(user)
    db.session.commit()
    return user.id


def _ausencia(pessoa: str, dia: date, tipo: str, situacao: str, *, trecho: bool = False) -> None:
    db.session.add(
        Ausencia(
            user_id=estado[pessoa],
            tipo=tipo,
            inicio=dia,
            fim=dia,
            hora_inicio=time(9, 0) if trecho else None,
            hora_fim=time(12, 0) if trecho else None,
            motivo=f"{PREFIX}motivo secreto",
            situacao=situacao,
            created_at=datetime(2026, 12, 21, 9, 0),
        )
    )


def limpar() -> None:
    db.session.rollback()
    meus = "(SELECT id FROM users WHERE email LIKE :p)"
    p = {"p": f"{PREFIX}%"}
    db.session.execute(
        text(
            "DELETE FROM notifications WHERE kind IN ('rh.ausencia_nova', 'rh.ausencia_decidida') "
            f"AND entity_id IN (SELECT id FROM rh_ausencias WHERE user_id IN {meus})"
        ),
        p,
    )
    db.session.execute(text(f"DELETE FROM notifications WHERE user_id IN {meus}"), p)
    for tabela in ("rh_ausencias", "rh_ferias_lancamentos"):
        db.session.execute(text(f"DELETE FROM {tabela} WHERE user_id IN {meus}"), p)
    db.session.execute(text("DELETE FROM rh_dias_sem_expediente WHERE nome LIKE :p"), p)
    db.session.flush()
    for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        user.roles.clear()
        db.session.delete(user)
    db.session.commit()
    clientes.clear()


def preparar() -> None:
    with app.app_context():
        limpar()
        estado["rh"] = _usuario("rh", f"{PREFIX}RH", "SUPERADMIN")
        estado["a"] = _usuario("a", f"{PREFIX}Pessoa A", "FIGURINO")
        estado["b"] = _usuario("b", f"{PREFIX}Pessoa B", "CASTING")
        _ausencia("a", date(2027, 3, 10), "combinada", "aceita")
        _ausencia("a", date(2027, 3, 11), "combinada", "a_decidir")
        _ausencia("a", date(2027, 3, 12), "outro", "recusada")
        _ausencia("a", date(2027, 3, 13), "combinada", "cancelada")
        _ausencia("a", date(2027, 3, 14), "combinada", "aceita", trecho=True)
        _ausencia("a", date(2027, 3, 16), "atestado", "aceita")
        db.session.add(DiaSemExpediente(dia=date(2027, 3, 15), nome=f"{PREFIX}Feriado"))
        db.session.commit()


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1() -> None:
    api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['a']}/ferias",
        json={"tipo": "periodo", "inicio": "2027-02-25", "fim": "2027-03-09", "confirmar": True},
        esperado=201,
    )
    ferias = [f for f in _de("a", folgas()) if f["tipo"] == "ferias"]
    _garante(len(ferias) == 1, f"esperava 1 férias de A, veio {ferias}")
    f = ferias[0]
    _garante(f["inicio"] == "2027-02-25" and f["fim"] == "2027-03-09", f"datas {f}")
    _garante(f["pessoa"]["nome"] == f"{PREFIX}Pessoa A", f"pessoa {f}")


def c2() -> None:
    lista = _de("a", folgas())
    dias = sorted((f["inicio"], f["tipo"]) for f in lista if f["tipo"] != "ferias")
    _garante(
        dias == [("2027-03-10", "folga"), ("2027-03-16", "ausencia")],
        f"ausências que vieram: {dias}",
    )
    _garante(
        all("motivo secreto" not in str(f) for f in lista), "o motivo da ausência vazou na leitura"
    )


def c3() -> None:
    sem = [f for f in folgas() if f["tipo"] == "sem_expediente" and f["inicio"] == "2027-03-15"]
    _garante(len(sem) == 1, f"dia sem expediente: {sem}")
    _garante(sem[0]["pessoa"] is None and sem[0]["nome"] == f"{PREFIX}Feriado", f"{sem[0]}")


def c4() -> None:
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['a']}/ferias",
        json={"tipo": "periodo", "inicio": "2027-03-20", "fim": "2027-03-22", "confirmar": True},
        esperado=201,
    )
    novo = next(
        lanc["id"]
        for lanc in r.get_json()["ferias"]["lancamentos"]
        if lanc["inicio"] == "2027-03-20"
    )
    api("rh", "DELETE", f"/api/rh/ferias/{novo}", esperado=200)
    _garante(
        not [f for f in _de("a", folgas()) if f["inicio"] == "2027-03-20"],
        "o período removido continua aparecendo",
    )


def c5() -> None:
    for consulta, campo in (
        ("", "inicio"),
        ("?inicio=abc&fim=2027-03-31", "inicio"),
        ("?inicio=2027-03-31&fim=2027-03-01", "fim"),
        ("?inicio=2027-01-01&fim=2027-05-01", "fim"),
    ):
        r = api("rh", "GET", f"/api/rh/folgas{consulta}", esperado=400)
        _garante(campo in (erro(r).get("fields") or {}), f"{consulta}: campos {erro(r)}")


def c6() -> None:
    api("b", "GET", JANELA, esperado=403)


def c7() -> None:
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['b']}/folgas",
        json={"inicio": "2027-03-25", "motivo": "Combinado no fim de ano"},
        esperado=201,
    )
    _garante(r.get_json()["ausencia"]["situacao"] == "aceita", f"{r.get_json()}")
    linhas = _no_banco(
        "SELECT tipo, situacao, inicio, fim, decidido_por, hora_inicio FROM rh_ausencias "
        "WHERE user_id = :u",
        u=estado["b"],
    )
    _garante(len(linhas) == 1, f"linhas no banco: {linhas}")
    tipo, situacao, inicio, fim, decidido_por, hora_inicio = linhas[0]
    _garante(
        (tipo, situacao, inicio, fim, decidido_por, hora_inicio)
        == ("combinada", "aceita", date(2027, 3, 25), date(2027, 3, 25), estado["rh"], None),
        f"gravado: {linhas[0]}",
    )
    _garante(
        [(f["tipo"], f["inicio"]) for f in _de("b", folgas())] == [("folga", "2027-03-25")],
        "a folga lançada não aparece na leitura",
    )


def c8() -> None:
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['a']}/folgas",
        json={"inicio": "2027-03-05", "fim": "2027-03-05"},
        esperado=409,
    )
    _garante(erro(r).get("codigo") == "em_ferias", f"{erro(r)}")


def c9() -> None:
    r = api(
        "rh",
        "POST",
        f"/api/rh/pessoas/{estado['b']}/folgas",
        json={"inicio": "2027-03-28", "fim": "2027-03-27"},
        esperado=400,
    )
    _garante("fim" in (erro(r).get("fields") or {}), f"{erro(r)}")


def c10() -> None:
    api(
        "b",
        "POST",
        f"/api/rh/pessoas/{estado['a']}/folgas",
        json={"inicio": "2027-03-29"},
        esperado=403,
    )
    _garante(
        not _no_banco(
            "SELECT id FROM rh_ausencias WHERE user_id = :u AND inicio = :d",
            u=estado["a"],
            d=date(2027, 3, 29),
        ),
        "a recusa gravou ausência",
    )


def main() -> int:
    print("verify_396 — folgas na agenda")
    try:
        preparar()
        cenario("1. férias de A cruzando a janela", c1)
        cenario("2. só ausência aceita de dia inteiro, sem motivo", c2)
        cenario("3. dia sem expediente sem pessoa", c3)
        cenario("4. período removido não aparece", c4)
        cenario("5. janela inválida → 400", c5)
        cenario("6. usuário comum lê folgas → 403 (DEVE falhar)", c6)
        cenario("7. RH lança folga aceita", c7)
        cenario("8. folga sobre férias → 409 em_ferias", c8)
        cenario("9. fim antes do início → 400", c9)
        cenario("10. usuário comum lança folga → 403 (DEVE falhar)", c10)
    finally:
        try:
            with app.app_context():
                limpar()
            sobra = _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][
                0
            ]
            resultados.append(("11. limpeza", sobra == 0, f"sobraram {sobra}"))
            print(f"  {'OK   ' if sobra == 0 else 'FALHA'}  11. limpeza")
        except Exception as exc:  # noqa: BLE001
            resultados.append(("11. limpeza", False, str(exc)))
            print(f"  FALHA  11. limpeza: {exc}")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, motivo in falhas:
        print(f"  - {nome}: {motivo}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
