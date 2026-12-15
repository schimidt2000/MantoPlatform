"""Verificação da 388 — "Parcelado (datas)" não deixava pôr as datas das parcelas.

A correção é de tela: o `VendaForm` (`ComercialSection.tsx`) ganha as linhas data + valor e grava pelo
`PUT /api/events/<id>/parcelas`, que já existia (feature 253) e nenhuma tela chamava; a opção passa de
`parcelado` para `parcelado_datas`, o valor do Jinja e do banco. Este verify prova o contrato de que a tela
depende e o fonte:

 1. Superadmin grava 4 parcelas (sextas de janeiro, R$ 2.500); o GET do evento as devolve em ordem e o banco
    (conexão separada) tem as 4.
 2. Um segundo PUT substitui a lista inteira (fica 1 parcela), não soma.
 3. O evento com `payment_method = parcelado_datas` volta assim no GET (o form abre com a forma certa).
 4. O fonte: o seletor oferece `parcelado_datas`, não `parcelado`, e o form chama `useSetParcelas`.
 5. Figurino não grava parcelas (403).                                              (DEVE falhar)
 6. Limpeza: o evento volta ao cronograma e à forma de pagamento de antes; usuários descartáveis saem.

Escreve só no evento escolhido (restaurado ao fim) e nos usuários descartáveis. Requisições FORA do
`app_context`.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\388-datas-das-parcelas\\verify_388.py
"""

from __future__ import annotations

import os
import sys
import traceback
from collections.abc import Callable
from pathlib import Path

import psycopg

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402

PREFIX = "__v388_"
SENHA = "verify-388-senha"
DSN = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")
SEXTAS = ["2027-01-08", "2027-01-15", "2027-01-22", "2027-01-29"]

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}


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


def _sql(consulta: str, *args):
    # Conexão separada: o autoflush da sessão do app esconderia falta de commit.
    with psycopg.connect(DSN, autocommit=True) as conn:
        cur = conn.execute(consulta, args)
        return cur.fetchall() if cur.description else None


def _limpar_usuarios() -> None:
    with app.app_context():
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _preparar() -> None:
    _limpar_usuarios()
    with app.app_context():
        for papel in (RoleName.SUPERADMIN, RoleName.FIGURINO):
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
    # Evento vivo, principal, com valor e SEM cronograma — o snapshot guarda o que volta no fim.
    linha = _sql(
        """
        SELECT e.id, e.payment_method FROM calendar_events e
        WHERE e.cancelled_at IS NULL AND e.group_leader_id IS NULL AND e.sale_value > 0
          AND NOT EXISTS (SELECT 1 FROM event_installments i WHERE i.event_id = e.id)
        ORDER BY e.id DESC LIMIT 1
        """
    )
    _garante(bool(linha), "nenhum evento elegível no banco local")
    estado["id"], estado["metodo"] = linha[0]


def _cliente(papel: str):
    client = app.test_client()
    resp = client.post(
        "/api/auth/login",
        json={"email": f"{PREFIX}{papel.lower()}@manto.local", "password": SENHA},
    )
    _garante(resp.status_code == 200, f"login {papel}: {resp.status_code}")
    return client


def c1_grava_quatro_sextas() -> None:
    itens = [{"due_date": d, "amount": 2500} for d in SEXTAS]
    resp = _cliente(RoleName.SUPERADMIN).put(
        f"/api/events/{estado['id']}/parcelas", json={"items": itens}
    )
    _garante(resp.status_code == 200, f"PUT {resp.status_code} {resp.get_data(as_text=True)[:200]}")
    parcelas = resp.get_json()["parcelas"]
    _garante([p["due_date"][:10] for p in parcelas] == SEXTAS, f"datas: {parcelas}")
    _garante(all(float(p["amount"]) == 2500 for p in parcelas), f"valores: {parcelas}")
    banco = _sql(
        "SELECT due_date::text, amount FROM event_installments WHERE event_id = %s ORDER BY due_date",
        estado["id"],
    )
    _garante([r[0] for r in banco] == SEXTAS, f"banco: {banco}")


def c2_put_substitui() -> None:
    resp = _cliente(RoleName.SUPERADMIN).put(
        f"/api/events/{estado['id']}/parcelas",
        json={"items": [{"due_date": "2027-01-08", "amount": 10000}]},
    )
    _garante(resp.status_code == 200, f"PUT {resp.status_code}")
    banco = _sql("SELECT amount FROM event_installments WHERE event_id = %s", estado["id"])
    _garante(len(banco) == 1 and float(banco[0][0]) == 10000, f"banco: {banco}")


def c3_forma_volta_no_get() -> None:
    _sql(
        "UPDATE calendar_events SET payment_method = 'parcelado_datas' WHERE id = %s", estado["id"]
    )
    resp = _cliente(RoleName.SUPERADMIN).get(f"/api/events/{estado['id']}")
    _garante(resp.status_code == 200, f"GET {resp.status_code}")
    _garante(
        resp.get_json()["venda"]["payment_method"] == "parcelado_datas",
        f"forma: {resp.get_json()['venda']['payment_method']}",
    )


def c4_fonte_do_form() -> None:
    fonte = (
        REPO_ROOT / "frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx"
    ).read_text(encoding="utf-8")
    opcoes = fonte.split("const PAYMENT_METHOD_OPTIONS", 1)[1].split("};", 1)[0]
    _garante(
        'parcelado_datas: "Parcelado (datas)"' in opcoes, "o seletor não oferece parcelado_datas"
    )
    _garante("\n  parcelado:" not in opcoes, "o seletor ainda oferece `parcelado`")
    _garante("useSetParcelas(data.event.id)" in fonte, "o form não grava o cronograma")


def c5_figurino_barrado() -> None:
    resp = _cliente(RoleName.FIGURINO).put(
        f"/api/events/{estado['id']}/parcelas",
        json={"items": [{"due_date": "2027-02-05", "amount": 1}]},
    )
    _garante(resp.status_code == 403, f"figurino gravou parcelas: {resp.status_code}")
    banco = _sql("SELECT due_date::text FROM event_installments WHERE event_id = %s", estado["id"])
    _garante(banco == [("2027-01-08",)], f"o cronograma mudou: {banco}")


def c6_limpeza() -> None:
    if "id" in estado:
        _sql("DELETE FROM event_installments WHERE event_id = %s", estado["id"])
        _sql(
            "UPDATE calendar_events SET payment_method = %s WHERE id = %s",
            estado["metodo"],
            estado["id"],
        )
    _limpar_usuarios()


print("verify_388 — datas das parcelas no Parcelado (datas)")
cenario("0. Preparo (usuários e evento sem cronograma)", _preparar)
if "id" in estado:
    cenario("1. Superadmin grava 4 sextas de R$ 2.500", c1_grava_quatro_sextas)
    cenario("2. O PUT substitui a lista inteira", c2_put_substitui)
    cenario("3. parcelado_datas volta no GET", c3_forma_volta_no_get)
    cenario("4. O form oferece parcelado_datas e grava o cronograma", c4_fonte_do_form)
    cenario("5. Figurino barrado (DEVE falhar → 403)", c5_figurino_barrado)
cenario("6. Limpeza", c6_limpeza)

falhas = [r for r in resultados if not r[1]]
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
sys.exit(1 if falhas else 0)
