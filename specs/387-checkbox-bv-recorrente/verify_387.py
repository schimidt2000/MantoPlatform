"""Verificação da correção 387 — toda linha da Planilha de Pagamentos tem caixa de seleção.

Cenários (spec §Verificação):
 1. A Planilha traz um BV e uma conta recorrente em aberto (o que a tela marca).
 2. Lote "No banco" com o BV (valor certo) e a conta recorrente: os dois mudam.   (DEVE falhar antes)
 3. Lote "Pago": a conta recorrente ganha data de pagamento; o BV vira Pago.
 4. Lote com o BV e valor errado: fica de fora e o aviso diz por quê.           (cenário que DEVE recusar)
 5. Lote "Excluir" com BV e conta recorrente: nada é apagado, os dois avisos aparecem.
 6. Casting (sem Financeiro) no lote: 403.                                         (cenário que DEVE recusar)
 7. Limpeza: BV e conta recorrente voltam ao que eram; usuários de teste somem.

Usa um BV e uma conta recorrente que já existem no espelho (fora de evento cancelado), com foto do
estado no começo e restauração no fim. Requisições FORA do `app_context`; escrita conferida por
conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content C:\\Users\\schim\\Desktop\\Manto_Platform\\.local-db-url -Raw).Trim()
    $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\387-checkbox-bv-recorrente\\verify_387.py
"""

from __future__ import annotations

import os
import sys
import traceback
from collections.abc import Callable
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

PREFIX = "__v387_"
SENHA = "verify-387-senha"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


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


def _usuario(chave: str, *papeis: str) -> None:
    user = User(name=f"{PREFIX}{chave}", email=_email(chave), is_active=True, has_access=True)
    user.set_password(SENHA)
    for p in papeis:
        user.roles.append(Role.query.filter_by(name=p).one())
    db.session.add(user)
    db.session.commit()


_clientes: dict = {}


def _cliente(chave: str):
    if chave not in _clientes:
        c = app.test_client()
        r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
        _clientes[chave] = c
    return _clientes[chave]


def _lote(chave: str, corpo: dict):
    base = {
        "role_ids": [],
        "salary_ids": [],
        "expense_ids": [],
        "parcela_ids": [],
        "commission_ids": [],
    }
    return _cliente(chave).post("/api/financeiro/pagamentos/bulk-action", json={**base, **corpo})


def _bv_status() -> str:
    return _no_banco(
        "SELECT bv_payment_status FROM event_acrescimos WHERE id = :i", i=estado["bv_id"]
    )[0][0]


def _rec() -> tuple:
    return tuple(
        _no_banco(
            "SELECT status, paid_at FROM recurring_expense_entries WHERE id = :i",
            i=estado["rec_id"],
        )[0]
    )


def _item(itens: list, tipo: str, item_id: int) -> dict | None:
    return next((i for i in itens if i["type"] == tipo and i["id"] == item_id), None)


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1_planilha_traz() -> None:
    for tipo, chave_id, chave_mes in (
        ("bv", "bv_id", "bv_mes"),
        ("recurring", "rec_id", "rec_mes"),
    ):
        item = None
        for mes in (estado[chave_mes], estado["mes_atual"]):
            r = _cliente("fin").get(f"/api/financeiro/pagamentos?month={mes}")
            _garante(r.status_code == 200, f"planilha {mes} → {r.status_code}")
            item = _item(r.get_json()["items"], tipo, estado[chave_id])
            if item:
                break
        _garante(item is not None, f"{tipo} {estado[chave_id]} não está na Planilha")
        estado[f"{tipo}_amount"] = item["amount"]


def c2_lote_no_banco() -> None:
    r = _lote(
        "fin",
        {
            "action": "no_banco",
            "recurring_ids": [estado["rec_id"]],
            "bv_itens": [{"id": estado["bv_id"], "valor_esperado": estado["bv_amount"]}],
        },
    )
    _garante(r.status_code == 200, f"lote → {r.status_code} {r.get_data(as_text=True)[:200]}")
    corpo = r.get_json()
    _garante(corpo["changed"] == 2, f"changed={corpo['changed']} skipped={corpo['skipped']}")
    _garante(_bv_status() == "no_banco", f"BV ficou {_bv_status()}")
    _garante(_rec()[0] == "no_banco", f"recorrente ficou {_rec()}")


def c3_lote_pago() -> None:
    r = _lote(
        "fin",
        {
            "action": "pago",
            "recurring_ids": [estado["rec_id"]],
            "bv_itens": [{"id": estado["bv_id"], "valor_esperado": estado["bv_amount"]}],
        },
    )
    _garante(r.status_code == 200 and r.get_json()["changed"] == 2, f"lote → {r.get_json()}")
    status, paid_at = _rec()
    _garante(status == "pago" and paid_at is not None, f"recorrente {status} {paid_at}")
    _garante(_bv_status() == "pago", f"BV ficou {_bv_status()}")
    # Volta ao "Não pago" pelo lote: a recorrente grava `a_pagar` e perde a data.
    r = _lote(
        "fin",
        {
            "action": "nao_pago",
            "recurring_ids": [estado["rec_id"]],
            "bv_itens": [{"id": estado["bv_id"]}],
        },
    )
    _garante(r.get_json()["changed"] == 2, f"desfazer → {r.get_json()}")
    _garante(_rec() == ("a_pagar", None), f"recorrente {_rec()}")
    _garante(_bv_status() == "nao_pago", f"BV ficou {_bv_status()}")


def c4_valor_errado() -> None:
    r = _lote(
        "fin",
        {
            "action": "pago",
            "bv_itens": [{"id": estado["bv_id"], "valor_esperado": estado["bv_amount"] + 1}],
        },
    )
    corpo = r.get_json()
    _garante(r.status_code == 200 and corpo["changed"] == 0, f"lote → {corpo}")
    _garante(any("mudaram" in s for s in corpo["skipped"]), f"aviso ausente: {corpo['skipped']}")
    _garante(_bv_status() == "nao_pago", f"BV ficou {_bv_status()}")


def c5_excluir_pula() -> None:
    r = _lote(
        "fin",
        {
            "action": "delete",
            "recurring_ids": [estado["rec_id"]],
            "bv_itens": [{"id": estado["bv_id"], "valor_esperado": estado["bv_amount"]}],
        },
    )
    corpo = r.get_json()
    _garante(corpo["changed"] == 0, f"lote → {corpo}")
    _garante(any("BV" in s for s in corpo["skipped"]), f"sem aviso do BV: {corpo['skipped']}")
    _garante(
        any("recorrente" in s for s in corpo["skipped"]),
        f"sem aviso da recorrente: {corpo['skipped']}",
    )
    _garante(
        _no_banco("SELECT 1 FROM event_acrescimos WHERE id = :i", i=estado["bv_id"]), "BV apagado"
    )
    _garante(
        _no_banco("SELECT 1 FROM recurring_expense_entries WHERE id = :i", i=estado["rec_id"]),
        "recorrente apagada",
    )


def c6_casting_recusado() -> None:
    r = _lote("cast", {"action": "pago", "recurring_ids": [estado["rec_id"]]})
    _garante(r.status_code == 403, f"casting → {r.status_code}")
    _garante(_rec() == ("a_pagar", None), f"recorrente mudou: {_rec()}")


# ── preparo e limpeza ───────────────────────────────────────────────────────────────────────────


def limpar() -> None:
    db.session.execute(text("DELETE FROM audit_logs WHERE actor_name LIKE :p"), {"p": f"{PREFIX}%"})
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    bv = _no_banco(
        """
        SELECT a.id, to_char(e.start_at, 'YYYY-MM'), a.bv_payment_status
          FROM event_acrescimos a JOIN calendar_events e ON e.id = a.event_id
         WHERE a.is_bv AND a.bv_payment_status = 'nao_pago' AND a.amount_brl > 0
           AND NOT EXISTS (SELECT 1 FROM event_cancellation_bvs c WHERE c.acrescimo_id = a.id)
         ORDER BY e.start_at DESC LIMIT 1
        """
    )
    _garante(bool(bv), "o espelho precisa de um BV em aberto")
    rec = _no_banco(
        "SELECT id, month_ref, status, paid_at FROM recurring_expense_entries "
        "WHERE status IN ('a_pagar', 'no_banco', 'pago') AND amount > 0 "
        "ORDER BY (status = 'a_pagar') DESC, month_ref DESC LIMIT 1"
    )
    _garante(bool(rec), "o espelho precisa de uma conta recorrente na Planilha")
    estado.update(
        bv_id=bv[0][0],
        bv_mes=bv[0][1],
        bv_antes=bv[0][2],
        rec_id=rec[0][0],
        rec_mes=rec[0][1],
        rec_antes=(rec[0][2], rec[0][3]),
        mes_atual=_no_banco("SELECT to_char(now() AT TIME ZONE 'America/Sao_Paulo', 'YYYY-MM')")[0][
            0
        ],
    )
    with app.app_context():
        limpar()
        _usuario("fin", RoleName.FINANCEIRO)
        _usuario("cast", RoleName.CASTING)


def restaurar() -> None:
    _escreve(
        "UPDATE event_acrescimos SET bv_payment_status = :s WHERE id = :i",
        s=estado["bv_antes"],
        i=estado["bv_id"],
    )
    _escreve(
        "UPDATE recurring_expense_entries SET status = :s, paid_at = :p WHERE id = :i",
        s=estado["rec_antes"][0],
        p=estado["rec_antes"][1],
        i=estado["rec_id"],
    )
    # O registro de auditoria dos lotes sai no `limpar()`, pelo nome do usuário de teste.


def main() -> int:
    print("verify_387 — caixa de seleção no BV e na conta recorrente")
    preparar()
    try:
        cenario("1  a Planilha traz o BV e a recorrente", c1_planilha_traz)
        cenario("2  lote No banco muda os dois", c2_lote_no_banco)
        cenario("3  lote Pago e desfazer", c3_lote_pago)
        cenario("4  BV com valor errado fica de fora", c4_valor_errado)
        cenario("5  Excluir pula BV e recorrente", c5_excluir_pula)
        cenario("6  Casting no lote: 403", c6_casting_recusado)
    finally:
        restaurar()
        with app.app_context():
            limpar()
        ok = (
            _bv_status() == estado["bv_antes"]
            and _rec() == estado["rec_antes"]
            and _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0]
            == 0
        )
        resultados.append(("7  limpeza", ok, "estado não voltou"))
        print(f"  {'OK   ' if ok else 'FALHA'}  7  limpeza")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, msg in falhas:
        print(f"  ✗ {nome}: {msg}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
