"""Verificação da 377 — alterar o nome de um personagem sem excluir e refazer.

Cenários (spec §Verificação):
 1. Superadmin troca o nome: grava (conexão separada), tira espaços das pontas, e foto, ficha,
    slug, posição e página própria continuam os mesmos.
 2. Nome vazio: 400, o nome antigo fica.                                         (DEVE falhar)
 3. Comercial e sem login: 403 e 401, o nome fica.                               (DEVE falhar)
 4. Limpeza.

Só toca o que cria (prefixo `__v377_`). HTTP fora do `app_context`. `--manter` deixa o tema e o
usuário `__v377_sa@manto.local` no banco para abrir a tela; rode de novo sem a opção para limpar.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\377-renomear-personagem\\verify_377.py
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
from app.models import CatalogCharacter, CatalogItem, FigurinoSheet, Role, User  # noqa: E402

PREFIX = "__v377_"
SENHA = "verify-377-senha"
MANTER = "--manter" in sys.argv

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


def _um(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchone()


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — relata e segue para a limpeza
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _cliente(chave: str | None):
    c = app.test_client()
    if chave:
        r = c.post(
            "/api/auth/login", json={"email": f"{PREFIX}{chave}@manto.local", "password": SENHA}
        )
        _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
    return c


def _personagem(cid: int) -> tuple:
    return tuple(
        _um(
            "SELECT name, slug, photo_url, figurino_sheet_id, position, own_item_id "
            "FROM catalog_characters WHERE id = :i",
            i=cid,
        )
    )


def _renomear(chave: str | None, cid: int, nome: str):
    return _cliente(chave).patch(
        f"/api/admin/catalogo/personagens/{cid}",
        data={"name": nome},
        content_type="multipart/form-data",
    )


# ── preparação ──────────────────────────────────────────────────────────────────────────────────


def _apagar_tudo() -> None:
    db.session.rollback()
    for item in CatalogItem.query.filter(CatalogItem.slug.like(f"{PREFIX}%")).all():
        db.session.delete(item)
    for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        user.roles.clear()
        db.session.delete(user)
    db.session.commit()


def preparar() -> None:
    with app.app_context():
        _apagar_tudo()
        for sufixo, papel in (("sa", "SUPERADMIN"), ("com", "COMERCIAL")):
            user = User(
                name=f"{PREFIX}{sufixo}",
                email=f"{PREFIX}{sufixo}@manto.local",
                is_active=True,
                has_access=True,
            )
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        # Ficha existente só para provar que o vínculo sobrevive à troca do nome (nada nela muda).
        ficha = FigurinoSheet.query.order_by(FigurinoSheet.id).first()
        tema = CatalogItem(name=f"{PREFIX}Tema Natal", slug=f"{PREFIX}tema", is_active=False)
        pagina = CatalogItem(name=f"{PREFIX}Página", slug=f"{PREFIX}pagina", is_active=False)
        db.session.add_all([tema, pagina])
        db.session.flush()
        nomes = ("Florelo", "Belora", "Pômpel", "Melina")
        for pos, nome in enumerate(nomes):
            db.session.add(
                CatalogCharacter(
                    catalog_item_id=tema.id,
                    name=nome,
                    slug=f"{PREFIX}tema-{pos}",
                    photo_url=f"/catalogo/midia/{PREFIX}{pos}.jpg",
                    figurino_sheet_id=ficha.id if (ficha and pos == 0) else None,
                    own_item_id=pagina.id if pos == 0 else None,
                    position=pos,
                )
            )
        db.session.commit()
        estado["tema_id"] = tema.id
        estado["ids"] = [
            c.id
            for c in CatalogCharacter.query.filter_by(catalog_item_id=tema.id).order_by(
                CatalogCharacter.position
            )
        ]


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1_superadmin_renomeia() -> None:
    cid = estado["ids"][0]
    antes = _personagem(cid)
    r = _renomear("sa", cid, "  Florelo Encantado  ")
    _garante(r.status_code == 200, f"PATCH → {r.status_code} {r.get_data(as_text=True)[:200]}")
    _garante(r.get_json().get("name") == "Florelo Encantado", f"resposta: {r.get_json()}")
    depois = _personagem(cid)
    _garante(depois[0] == "Florelo Encantado", f"banco: {depois[0]!r}")
    _garante(depois[1:] == antes[1:], f"outros campos mudaram: {antes} → {depois}")


def c2_nome_vazio() -> None:
    cid = estado["ids"][1]
    r = _renomear("sa", cid, "   ")
    _garante(r.status_code == 400, f"nome vazio → {r.status_code}")
    _garante(_personagem(cid)[0] == "Belora", "nome vazio apagou o nome")


def c3_sem_permissao() -> None:
    cid = estado["ids"][2]
    r = _renomear("com", cid, "Invasor")
    _garante(r.status_code == 403, f"comercial → {r.status_code}")
    r = _renomear(None, cid, "Invasor")
    _garante(r.status_code == 401, f"sem login → {r.status_code}")
    _garante(_personagem(cid)[0] == "Pômpel", "nome mudou sem permissão")


def c4_limpeza() -> None:
    with app.app_context():
        _apagar_tudo()
    _garante(
        _um("SELECT count(*) FROM catalog_items WHERE slug LIKE :p", p=f"{PREFIX}%")[0] == 0,
        "sobrou item",
    )


if __name__ == "__main__":
    print("verify_377 — alterar o nome do personagem")
    preparar()
    cenario("1. superadmin troca o nome e o resto fica", c1_superadmin_renomeia)
    cenario("2. nome vazio é recusado (DEVE falhar)", c2_nome_vazio)
    cenario("3. comercial e sem login são barrados (DEVE falhar)", c3_sem_permissao)
    if MANTER:
        print(f"  --manter: tema {estado['tema_id']} e {PREFIX}sa@manto.local ficam no banco")
    else:
        cenario("4. limpeza", c4_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} cenários OK")
    sys.exit(0 if ok == len(resultados) else 1)
