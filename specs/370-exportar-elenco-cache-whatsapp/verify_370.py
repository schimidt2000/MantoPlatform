"""Verificação da 370 — WhatsApp e cachê no "Exportar elenco".

A mudança é só de tela (`EventHeader.tsx`): o modal monta o texto com o que já vem no detalhe do
evento. Este verify prova o contrato de que a tela depende, papel por papel:

 1. Casting: cada pessoa escalada traz `talent.whatsapp` e o cargo traz `cache_value`, e os dois
    batem com o banco (lido por conexão separada). `flags.show_casting` é verdadeiro.
 2. Superadmin: idem (o modal mostra a caixa "Cachê" pela mesma `show_casting`).
 3. Comercial abre o modal e recebe o WhatsApp, mas NÃO recebe `cache_value` e tem
    `show_casting` falso — por isso a caixa "Cachê" nem aparece para ela.          (DEVE falhar)
 4. Figurino: sem `cache_value` e sem `show_casting`; o menu nem oferece o "Exportar elenco".
                                                                                   (DEVE falhar)
 5. Limpeza.

Somente leitura: o verify cria só os usuários descartáveis e os apaga no fim. Requisições FORA do
`app_context`. Escolhe um evento futuro do espelho com pelo menos dois escalados com telefone e cachê.

Rodar contra o espelho no head da `main` (PowerShell, na raiz do repositório)::

    $env:DATABASE_URL = '<url do espelho>'; $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\370-exportar-elenco-cache-whatsapp\\verify_370.py
"""

from __future__ import annotations

import os
import sys
import traceback
from collections.abc import Callable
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

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402

PREFIX = "__v370_"
SENHA = "verify-370-senha"

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o verify relata a falha e segue para a limpeza
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _limpar_usuarios() -> None:
    with app.app_context():
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _preparar() -> None:
    _limpar_usuarios()
    with app.app_context():
        for papel in (RoleName.CASTING, RoleName.SUPERADMIN, RoleName.COMERCIAL, RoleName.FIGURINO):
            user = User(
                name=f"{PREFIX}{papel}",
                email=f"{PREFIX}{papel.lower()}@manto.local",
                is_active=True,
                has_access=True,
                must_change_password=False,
            )
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        db.session.commit()
    linha = _no_banco(
        "SELECT r.event_id FROM event_roles r JOIN talents t ON t.id = r.talent_id "
        "JOIN calendar_events e ON e.id = r.event_id "
        "WHERE r.cache_value > 0 AND t.phone IS NOT NULL AND e.cancelled_at IS NULL "
        "AND e.start_at > now() GROUP BY r.event_id HAVING count(*) >= 2 "
        "ORDER BY min(e.start_at) LIMIT 1"
    )
    _garante(bool(linha), "nenhum evento futuro com dois escalados com telefone e cachê no espelho")
    estado["evento"] = linha[0][0]
    # O que o banco diz de cada cargo escalado, para comparar com o payload.
    estado["banco"] = {
        r.id: (r.cache_value, r.phone)
        for r in _no_banco(
            "SELECT r.id, r.cache_value, t.phone FROM event_roles r "
            "JOIN talents t ON t.id = r.talent_id WHERE r.event_id = :e",
            e=estado["evento"],
        )
    }


def _detalhe(papel: str) -> dict:
    client = app.test_client()
    resp = client.post(
        "/api/auth/login",
        json={"email": f"{PREFIX}{papel.lower()}@manto.local", "password": SENHA},
    )
    _garante(resp.status_code == 200, f"login {papel}: {resp.status_code}")
    resp = client.get(f"/api/events/{estado['evento']}")
    _garante(resp.status_code == 200, f"detalhe {papel}: {resp.status_code}")
    return resp.get_json()


def _digitos(fone: str | None) -> str:
    return "".join(c for c in (fone or "") if c.isdigit())


def _escalados(data: dict) -> list[dict]:
    return [r for r in data["elenco"] if r.get("talent")]


def _confere_whatsapp(data: dict) -> None:
    for role in _escalados(data):
        _, fone = estado["banco"][role["role_id"]]
        if not _digitos(fone):
            continue
        wa = role["talent"].get("whatsapp")
        _garante(bool(wa), f"cargo {role['role_id']} sem whatsapp no payload")
        # `whatsapp_number` é dígitos com DDI: o número do banco tem de estar no fim dele.
        _garante(
            wa.endswith(_digitos(fone)[-8:]),
            f"cargo {role['role_id']}: whatsapp do payload não bate com o telefone do banco",
        )


def _ve_cache(papel: str) -> None:
    data = _detalhe(papel)
    _garante(data["flags"]["show_casting"] is True, f"{papel}: show_casting deveria ser verdadeiro")
    _confere_whatsapp(data)
    com_cache = 0
    for role in _escalados(data):
        if role.get("is_presence"):
            continue
        cache_banco, _ = estado["banco"][role["role_id"]]
        _garante("cache_value" in role, f"{papel}: cargo {role['role_id']} sem cache_value")
        _garante(
            Decimal(str(role["cache_value"] or 0)) == Decimal(cache_banco or 0),
            f"{papel}: cachê do cargo {role['role_id']} não bate com o banco",
        )
        com_cache += 1 if role["cache_value"] else 0
    _garante(com_cache >= 2, f"{papel}: esperava ao menos dois cachês, veio {com_cache}")


def _nao_ve_cache(papel: str, ve_whatsapp: bool) -> None:
    data = _detalhe(papel)
    _garante(data["flags"]["show_casting"] is False, f"{papel}: show_casting deveria ser falso")
    vazou = [r["role_id"] for r in data["elenco"] if "cache_value" in r]
    _garante(not vazou, f"{papel} recebeu cache_value nos cargos {vazou}")
    if ve_whatsapp:
        _confere_whatsapp(data)


def main() -> int:
    print("verify_370 — WhatsApp e cachê no Exportar elenco")
    cenario("0. preparação", _preparar)
    if not resultados[-1][1]:
        _limpar_usuarios()
        return 1
    print(f"  evento {estado['evento']}, {len(estado['banco'])} escalado(s)")
    cenario("1. Casting recebe WhatsApp e cachê", lambda: _ve_cache(RoleName.CASTING))
    cenario("2. Superadmin recebe WhatsApp e cachê", lambda: _ve_cache(RoleName.SUPERADMIN))
    cenario(
        "3. Comercial recebe WhatsApp e NÃO recebe cachê (DEVE falhar o acesso)",
        lambda: _nao_ve_cache(RoleName.COMERCIAL, ve_whatsapp=True),
    )
    cenario(
        "4. Figurino não recebe cachê (DEVE falhar o acesso)",
        lambda: _nao_ve_cache(RoleName.FIGURINO, ve_whatsapp=False),
    )
    cenario("5. limpeza", _limpar_usuarios)
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
