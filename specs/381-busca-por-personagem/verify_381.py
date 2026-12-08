"""Verificação da 381 — a busca do catálogo acha o tema pelo personagem que está dentro dele.

Cenários (spec §Verificação):
 1. Grade geral: o tema traz `personagens` na ordem do elenco; item sem elenco traz lista vazia.
 2. Personagem inativo não entra na lista.                                       (DEVE falhar)
 3. Tema inativo não aparece na grade, nem pelo personagem.                      (DEVE falhar)
 4. O resto do item não muda: mesmas chaves de antes, mais `personagens`.
 5. A grade continua carregando tudo de uma vez: consultas ≤ teto (invariante da feature 300).
 6. Categoria e relacionados seguem sem `personagens` e sem consulta por item.
 7. Dado real do espelho: "Gambá" está em `personagens` do Bosque Encantado.
 8. Limpeza.

Só toca o que cria (prefixo `__v381_`). A busca em si roda no navegador: a conferência da tela
está na spec. HTTP fora do `app_context`.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\381-busca-por-personagem\\verify_381.py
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

from sqlalchemy import create_engine, event, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.models import CatalogCategory, CatalogCharacter, CatalogItem  # noqa: E402

PREFIX = "__v381_"
#: Mesmo teto da 300: folga sobre o medido (6 na grade), para não quebrar a cada campo legítimo.
TETO = 10
CHAVES_DE_ANTES = {"id", "name", "slug", "cover_image_url", "categories", "tags"}

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
contador = {"n": 0}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)

# `db.engine` exige contexto de aplicação, e endpoint público não faz login que o deixe aberto.
with app.app_context():
    _ENGINE = db.engine


def _contar(conn, cursor, statement, parameters, context, executemany) -> None:
    contador["n"] += 1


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


def _get(caminho: str) -> tuple[dict, int]:
    """GET público contando as consultas — só as desta requisição."""
    contador["n"] = 0
    event.listen(_ENGINE, "before_cursor_execute", _contar)
    try:
        resposta = app.test_client().get(caminho)
    finally:
        event.remove(_ENGINE, "before_cursor_execute", _contar)
    _garante(resposta.status_code == 200, f"GET {caminho} → {resposta.status_code}")
    return resposta.get_json(), contador["n"]


def _limpar() -> None:
    with app.app_context():
        for item in CatalogItem.query.filter(CatalogItem.name.like(f"{PREFIX}%")).all():
            db.session.delete(item)  # o elenco sai junto (cascade delete-orphan)
        db.session.flush()
        CatalogCategory.query.filter(CatalogCategory.name.like(f"{PREFIX}%")).delete(
            synchronize_session=False
        )
        db.session.commit()


def _semear() -> None:
    _limpar()
    with app.app_context():
        categoria = CatalogCategory(name=f"{PREFIX}Categoria", slug=f"{PREFIX}categoria")
        tema = CatalogItem(name=f"{PREFIX}Bosque", slug=f"{PREFIX}bosque", is_active=True)
        vizinho = CatalogItem(name=f"{PREFIX}Vizinho", slug=f"{PREFIX}vizinho", is_active=True)
        avulso = CatalogItem(name=f"{PREFIX}Avulso", slug=f"{PREFIX}avulso", is_active=True)
        apagado = CatalogItem(name=f"{PREFIX}Apagado", slug=f"{PREFIX}apagado", is_active=False)
        tema.categories.append(categoria)
        vizinho.categories.append(categoria)
        db.session.add_all([categoria, tema, vizinho, avulso, apagado])
        db.session.flush()
        # Gravados fora da ordem do elenco de propósito: quem ordena é `position`, não o `id`.
        elenco = [
            (tema, "Gambá", 1, True),
            (tema, "Raposa", 0, True),
            (tema, "Sumido", 2, False),
            (vizinho, "Coruja", 0, True),
            (apagado, "Fantasma", 0, True),
        ]
        for dono, nome, posicao, ativo in elenco:
            db.session.add(
                CatalogCharacter(
                    catalog_item_id=dono.id,
                    name=f"{PREFIX}{nome}",
                    slug=f"{PREFIX}{nome.lower()}",
                    position=posicao,
                    is_active=ativo,
                )
            )
        db.session.commit()
        estado.update(tema=tema.id, avulso=avulso.id, apagado=apagado.id)
    # Conexão separada: o que a API vai ler tem de estar gravado, não só na sessão do semeador.
    with _externo.connect() as conn:
        n = conn.execute(
            text("SELECT count(*) FROM catalog_characters WHERE name LIKE :p"), {"p": f"{PREFIX}%"}
        ).scalar()
    _garante(n == 5, f"semeadura: esperava 5 personagens gravados, há {n}")


def _grade() -> dict:
    if "grade" not in estado:
        estado["grade"], estado["consultas_grade"] = _get("/api/catalogo")
    return estado["grade"]


def _item(item_id: int) -> dict | None:
    return next((i for i in _grade()["items"] if i["id"] == item_id), None)


def c1_elenco_na_grade() -> None:
    tema = _item(estado["tema"])
    _garante(tema is not None, "o tema semeado não veio na grade")
    _garante(
        tema["personagens"][:2] == [f"{PREFIX}Raposa", f"{PREFIX}Gambá"],
        f"ordem do elenco: {tema['personagens']}",
    )
    avulso = _item(estado["avulso"])
    _garante(avulso is not None and avulso["personagens"] == [], f"avulso: {avulso}")


def c2_inativo_fora() -> None:
    tema = _item(estado["tema"])
    _garante(f"{PREFIX}Sumido" not in tema["personagens"], "personagem inativo entrou na busca")
    _garante(len(tema["personagens"]) == 2, f"esperava 2 nomes, vieram {tema['personagens']}")


def c3_tema_inativo_fora() -> None:
    _garante(_item(estado["apagado"]) is None, "tema inativo apareceu na grade")
    todos = [nome for i in _grade()["items"] for nome in i["personagens"]]
    _garante(f"{PREFIX}Fantasma" not in todos, "personagem de tema inativo vazou para a grade")


def c4_resto_igual() -> None:
    for item in _grade()["items"]:
        _garante(
            set(item) == CHAVES_DE_ANTES | {"personagens"},
            f"chaves do item {item.get('id')}: {sorted(item)}",
        )
        _garante(
            isinstance(item["personagens"], list)
            and all(isinstance(n, str) for n in item["personagens"]),
            f"`personagens` do item {item['id']} não é lista de texto",
        )
    _garante(_grade()["total"] == len(_grade()["items"]), "`total` diverge de `items`")


def c5_consultas_da_grade() -> None:
    _grade()
    n = estado["consultas_grade"]
    print(f"         grade geral: {n} consultas para {_grade()['total']} itens")
    _garante(n <= TETO, f"a grade fez {n} consultas (teto {TETO}): voltou o item a item")


def c6_outras_listas() -> None:
    categoria, n = _get(f"/api/catalogo/categoria/{PREFIX}categoria")
    _garante(len(categoria["items"]) == 2, f"categoria semeada: {len(categoria['items'])} itens")
    for item in categoria["items"]:
        _garante(set(item) == CHAVES_DE_ANTES, f"categoria: chaves {sorted(item)}")
    _garante(n <= TETO, f"a categoria fez {n} consultas (teto {TETO})")
    detalhe, _ = _get(f"/api/catalogo/{PREFIX}bosque")
    _garante(len(detalhe["related"]) >= 1, "o detalhe não trouxe o relacionado semeado")
    for item in detalhe["related"]:
        _garante(set(item) == CHAVES_DE_ANTES, f"relacionado: chaves {sorted(item)}")


def c7_dado_real() -> None:
    bosque = next((i for i in _grade()["items"] if i["name"] == "Bosque Encantado"), None)
    if bosque is None:
        print("         (espelho sem o tema Bosque Encantado: conferido só com o semeado)")
        return
    _garante("Gambá" in bosque["personagens"], f"Bosque Encantado: {bosque['personagens']}")
    # Era este o defeito: sem tag nenhuma, o tema só podia ser achado pelo próprio nome.
    _garante("gamb" not in " ".join(bosque["tags"]).lower(), "o tema já tinha a tag: caso errado")


def c8_limpeza() -> None:
    _limpar()
    with _externo.connect() as conn:
        sobra = conn.execute(
            text(
                "SELECT (SELECT count(*) FROM catalog_items WHERE name LIKE :p)"
                " + (SELECT count(*) FROM catalog_characters WHERE name LIKE :p)"
                " + (SELECT count(*) FROM catalog_categories WHERE name LIKE :p)"
            ),
            {"p": f"{PREFIX}%"},
        ).scalar()
    _garante(sobra == 0, f"sobraram {sobra} linhas do verify")


def main() -> int:
    print("verify_381 — busca do catálogo por personagem")
    try:
        _semear()
        cenario("1. tema traz o elenco na ordem; avulso traz lista vazia", c1_elenco_na_grade)
        cenario("2. personagem inativo não entra (DEVE falhar)", c2_inativo_fora)
        cenario(
            "3. tema inativo não aparece, nem pelo personagem (DEVE falhar)", c3_tema_inativo_fora
        )
        cenario("4. o resto do item não muda", c4_resto_igual)
        cenario("5. grade segue carregando de uma vez", c5_consultas_da_grade)
        cenario("6. categoria e relacionados sem `personagens`", c6_outras_listas)
        cenario("7. dado real: Gambá no Bosque Encantado", c7_dado_real)
    finally:
        cenario("8. limpeza", c8_limpeza)
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, erro in falhas:
        print(f"  FALHA {nome}: {erro}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
