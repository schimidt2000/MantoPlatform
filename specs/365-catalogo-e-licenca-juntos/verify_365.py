"""Verificação da feature 365 — catálogo e licença juntos, lista paginada, lotes, fotos perdidas.

Cenários (spec §Verificação):
 1. A lista traz a licença de cada produto.
 2. Filtros `licenca`, `anuncio` e `sugestao` batem com SQL independente.
 3. Lote de licença: "autoral" em três temas grava origem, liberado, autor e data.
 4. Marketing libera licenciado em lote: 403 `so_superadmin`, nada muda.        (DEVE falhar)
 5. Paginação: 60 por página, total e páginas; sem `pagina` vem tudo.
 6. Totais do recorte (fichas e licença) batem com SQL.
 7. Lote de produtos: inativar não inverte; ativar; excluir.
 8. Lote de personagens: inativar e excluir.
 9. Foto perdida com leitura: arquivo novo, na proporção do recorte.
10. Foto que existe no disco fica intacta; perdida sem leitura fica sem foto.
11. Recuperar de novo: nada a fazer.
12. Comercial e sem login nos lotes e na recuperação: 403 e 401, nada muda.    (DEVE falhar)
13. Limpeza.

Roda contra o espelho `manto_364` (dump de produção de 26/11). Só toca produtos e personagens que ele
mesmo cria (prefixo `__v365_`). HTTP fora do `app_context`; escrita conferida por conexão separada.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\365-catalogo-e-licenca-juntos\\verify_365.py
"""

from __future__ import annotations

import os
import shutil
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

from PIL import Image  # noqa: E402
from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.admin import catalog_foto_ops  # noqa: E402
from app.models import CatalogCharacter, CatalogItem, CatalogItemImage, Role, User  # noqa: E402

PREFIX = "__v365_"
SENHA = "verify-365-senha"
FOTO_LOCAL = next(Path(r"C:\tmp\catalogo_personagens\fotos_191").glob("*.jpg"))

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False
PASTA = Path(app.config["UPLOAD_FOLDER"]) / "catalog_photos"

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _um(sql: str, **params):
    linhas = _no_banco(sql, **params)
    return linhas[0] if linhas else None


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


def _licenca(item_id: int) -> tuple:
    return tuple(
        _um(
            "SELECT licenca_origem, liberado_anuncio, licenca_por_id, licenca_em IS NOT NULL "
            "FROM catalog_items WHERE id = :i",
            i=item_id,
        )
    )


# ── preparação ──────────────────────────────────────────────────────────────────────────────────


def _apagar_tudo() -> None:
    db.session.rollback()
    for item in CatalogItem.query.filter(CatalogItem.slug.like(f"{PREFIX}%")).all():
        db.session.delete(item)
    for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(
            text("UPDATE catalog_items SET licenca_por_id = NULL WHERE licenca_por_id = :u"),
            {"u": user.id},
        )
        user.roles.clear()
        db.session.delete(user)
    db.session.commit()


def preparar() -> None:
    estado["catalogo"] = tuple(_um("SELECT count(*), coalesce(max(id),0) FROM catalog_items"))
    estado["personagens"] = tuple(
        _um("SELECT count(*), count(photo_url), coalesce(max(id),0) FROM catalog_characters")
    )
    estado["arquivos_antes"] = {p.name for p in PASTA.glob("*")} if PASTA.is_dir() else set()
    PASTA.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FOTO_LOCAL, PASTA / f"{PREFIX}galeria.jpg")
    shutil.copyfile(FOTO_LOCAL, PASTA / f"{PREFIX}intacta.jpg")
    with app.app_context():
        _apagar_tudo()
        for sufixo, papel in (("sa", "SUPERADMIN"), ("mkt", "MARKETING"), ("com", "COMERCIAL")):
            user = User(
                name=f"{PREFIX}{sufixo}",
                email=f"{PREFIX}{sufixo}@manto.local",
                is_active=True,
                has_access=True,
            )
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        ids = {}
        for chave, origem, liberado, ativo in (
            ("a", "nao_classificado", "nao_decidido", True),
            ("b", "nao_classificado", "nao_decidido", True),
            ("c", "nao_classificado", "nao_decidido", False),
            ("lic", "licenciado", "nao", True),
            ("aut", "autoral", "sim", True),
        ):
            item = CatalogItem(
                name=f"{PREFIX}{chave}",
                slug=f"{PREFIX}{chave}",
                is_active=ativo,
                licenca_origem=origem,
                liberado_anuncio=liberado,
            )
            db.session.add(item)
            db.session.flush()
            ids[chave] = item.id
        db.session.get(CatalogItem, ids["b"]).licenca_sugestao = "autoral"
        imagem = CatalogItemImage(
            item_id=ids["a"], url=f"/catalogo/midia/{PREFIX}galeria.jpg", position=0
        )
        db.session.add(imagem)
        personagens = {}
        for pos, (chave, foto) in enumerate(
            (
                ("perdida", f"/catalogo/midia/{PREFIX}sumiu1.jpg"),
                ("intacta", f"/catalogo/midia/{PREFIX}intacta.jpg"),
                ("sem_leitura", f"/catalogo/midia/{PREFIX}sumiu2.jpg"),
                ("extra", None),
            )
        ):
            p = CatalogCharacter(
                catalog_item_id=ids["a"],
                name=f"{PREFIX}{chave}",
                slug=f"{PREFIX}{chave}",
                photo_url=foto,
                position=pos,
                is_active=True,
            )
            db.session.add(p)
            db.session.flush()
            personagens[chave] = p.id
        db.session.commit()
        estado.update(ids=ids, p=personagens, imagem=imagem.id)
        estado["sa_id"] = User.query.filter_by(email=f"{PREFIX}sa@manto.local").one().id


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def cen_01_lista_traz_licenca() -> None:
    r = _cliente("sa").get(f"/api/admin/catalogo?q={PREFIX}")
    _garante(r.status_code == 200, f"status {r.status_code}")
    corpo = r.get_json()
    por_nome = {i["name"]: i for i in corpo["items"]}
    _garante(len(por_nome) == 5, f"{len(por_nome)} itens de teste")
    lic = por_nome[f"{PREFIX}lic"]
    _garante(
        (lic["licenca_origem"], lic["liberado_anuncio"]) == ("licenciado", "nao"), f"lic = {lic}"
    )
    _garante(por_nome[f"{PREFIX}b"]["licenca_sugestao"] == "autoral", "sugestão não veio")
    _garante(corpo["pode_liberar_licenciado"] is True, "pode_liberar_licenciado")


def cen_02_filtros() -> None:
    c = _cliente("sa")
    for params, sql in (
        ("licenca=licenciado", "licenca_origem = 'licenciado'"),
        ("anuncio=sim", "liberado_anuncio = 'sim'"),
        ("sugestao=1", "licenca_sugestao IS NOT NULL"),
        ("licenca=autoral&status=ativo", "licenca_origem = 'autoral' AND is_active"),
    ):
        ids = {i["id"] for i in c.get(f"/api/admin/catalogo?{params}").get_json()["items"]}
        esperado = {r[0] for r in _no_banco(f"SELECT id FROM catalog_items WHERE {sql}")}
        _garante(ids == esperado, f"{params}: {len(ids)} × {len(esperado)} do SQL")
    ids = {
        i["id"] for i in c.get("/api/admin/catalogo?licenca=licenciado").get_json()["items"]
    }
    _garante(
        estado["ids"]["lic"] in ids and estado["ids"]["aut"] not in ids, "filtro não separa"
    )


def cen_03_lote_de_licenca() -> None:
    alvo = [estado["ids"][k] for k in ("a", "b", "c")]
    r = _cliente("sa").post(
        "/api/marketing/temas-licenca/lote", json={"ids": alvo, "licenca_origem": "autoral"}
    )
    _garante(r.status_code == 200 and r.get_json()["marcados"] == 3, f"{r.status_code} {r.data!r}")
    for i in alvo:
        _garante(_licenca(i) == ("autoral", "sim", estado["sa_id"], True), f"{i}: {_licenca(i)}")
    _garante(
        _um("SELECT licenca_sugestao FROM catalog_items WHERE id = :i", i=estado["ids"]["b"])[0]
        is None,
        "sugestão não foi limpa",
    )


def cen_04_marketing_nao_libera_licenciado() -> None:
    alvo = [estado["ids"]["lic"], estado["ids"]["a"]]
    antes = [_licenca(i) for i in alvo]
    r = _cliente("mkt").post(
        "/api/marketing/temas-licenca/lote", json={"ids": alvo, "liberado_anuncio": "sim"}
    )
    _garante(r.status_code == 403, f"esperava 403, veio {r.status_code}")
    _garante(r.get_json()["error"].get("codigo") == "so_superadmin", f"código {r.get_json()}")
    _garante([_licenca(i) for i in alvo] == antes, "o lote recusado mudou alguma coisa")
    # O que o Marketing pode: marcar a origem.
    r = _cliente("mkt").post(
        "/api/marketing/temas-licenca/lote",
        json={"ids": [estado["ids"]["a"]], "licenca_origem": "licenciado"},
    )
    _garante(r.status_code == 200, f"marketing marcar origem → {r.status_code}")
    _garante(_licenca(estado["ids"]["a"])[:2] == ("licenciado", "nao"), "origem não gravou")


def cen_05_paginacao() -> None:
    c = _cliente("sa")
    total = _um("SELECT count(*) FROM catalog_items")[0]
    p1 = c.get("/api/admin/catalogo?pagina=1").get_json()
    _garante(len(p1["items"]) == min(60, total), f"página 1 com {len(p1['items'])}")
    _garante(p1["total"] == total and p1["por_pagina"] == 60, f"total {p1['total']} × {total}")
    _garante(p1["paginas"] == -(-total // 60), f"páginas {p1['paginas']}")
    ultima = c.get(f"/api/admin/catalogo?pagina={p1['paginas']}").get_json()
    _garante(len(ultima["items"]) == total - 60 * (p1["paginas"] - 1), "última página")
    _garante(not {i["id"] for i in p1["items"]} & {i["id"] for i in ultima["items"]}, "repetiu")
    tudo = c.get("/api/admin/catalogo").get_json()
    _garante(len(tudo["items"]) == total and "pagina" not in tudo, "sem `pagina` não veio tudo")


def cen_06_totais() -> None:
    resumo = _cliente("sa").get("/api/admin/catalogo?pagina=1&status=ativo").get_json()["resumo"]
    fichas = _um(
        "SELECT count(*), count(ch.figurino_sheet_id) FROM catalog_characters ch "
        "JOIN catalog_items i ON i.id = ch.catalog_item_id WHERE i.is_active"
    )
    _garante(
        (resumo["fichas"]["personagens"], resumo["fichas"]["com_ficha"]) == tuple(fichas),
        f"fichas {resumo['fichas']} × {tuple(fichas)}",
    )
    por_origem = dict(
        _no_banco(
            "SELECT licenca_origem, count(*) FROM catalog_items WHERE is_active GROUP BY 1"
        )
    )
    for origem, n in resumo["licenca"].items():
        _garante(n == por_origem.get(origem, 0), f"{origem}: {n} × {por_origem.get(origem, 0)}")


def cen_07_lote_de_produtos() -> None:
    c = _cliente("sa")
    b, inativo = estado["ids"]["b"], estado["ids"]["c"]
    r = c.post("/api/admin/catalogo/lote", json={"ids": [b, inativo, 99999999], "acao": "inativar"})
    _garante(r.status_code == 200, f"{r.status_code} {r.data!r}")
    _garante(r.get_json() == {"feitos": 2, "ignorados": 1}, f"{r.get_json()}")
    situacao = dict(_no_banco("SELECT id, is_active FROM catalog_items WHERE id IN (:b, :c)", b=b, c=inativo))
    _garante(situacao == {b: False, inativo: False}, f"inativar inverteu: {situacao}")
    c.post("/api/admin/catalogo/lote", json={"ids": [b], "acao": "ativar"})
    _garante(_um("SELECT is_active FROM catalog_items WHERE id = :b", b=b)[0] is True, "ativar")
    _garante(c.post("/api/admin/catalogo/lote", json={"ids": [], "acao": "inativar"}).status_code == 400, "lista vazia")
    _garante(c.post("/api/admin/catalogo/lote", json={"ids": [b], "acao": "explodir"}).status_code == 400, "ação")
    r = c.post("/api/admin/catalogo/lote", json={"ids": [inativo], "acao": "excluir"})
    _garante(r.status_code == 200, f"excluir → {r.status_code}")
    _garante(_um("SELECT 1 FROM catalog_items WHERE id = :c", c=inativo) is None, "não excluiu")


def cen_08_lote_de_personagens() -> None:
    c = _cliente("sa")
    extra = estado["p"]["extra"]
    r = c.post("/api/admin/catalogo/personagens/lote", json={"ids": [extra], "acao": "inativar"})
    _garante(r.status_code == 200 and r.get_json()["feitos"] == 1, f"{r.status_code} {r.data!r}")
    _garante(_um("SELECT is_active FROM catalog_characters WHERE id = :p", p=extra)[0] is False, "inativar")
    r = c.post("/api/admin/catalogo/personagens/lote", json={"ids": [extra], "acao": "excluir"})
    _garante(r.status_code == 200, f"excluir → {r.status_code}")
    _garante(_um("SELECT 1 FROM catalog_characters WHERE id = :p", p=extra) is None, "não excluiu")


def _recuperar() -> dict:
    p = estado["p"]
    recorte = {"image_id": estado["imagem"], "c": [10, 10, 40, 80]}
    leitura = {p["perdida"]: recorte, p["intacta"]: recorte}
    with app.app_context():
        return catalog_foto_ops.recuperar_lote(somente_ids=list(p.values()), leitura=leitura)


def cen_09_foto_perdida_com_leitura() -> None:
    resumo = _cliente("sa").get("/api/admin/catalogo/personagens/fotos-perdidas")
    _garante(resumo.status_code == 200 and resumo.get_json()["perdidas"] >= 2, f"{resumo.data!r}")
    feito = _recuperar()
    _garante(feito["recuperadas"] == 1 and feito["sem_foto"] == 1, f"{feito}")
    url = _um("SELECT photo_url FROM catalog_characters WHERE id = :p", p=estado["p"]["perdida"])[0]
    _garante(bool(url) and "sumiu1" not in url, f"foto não trocou: {url}")
    arquivo = PASTA / url.rsplit("/", 1)[-1]
    _garante(arquivo.is_file(), f"arquivo {arquivo} não existe")
    with Image.open(FOTO_LOCAL) as original, Image.open(arquivo) as nova:
        esperado = (round(original.width * 0.4), round(original.height * 0.8))
        _garante(
            abs(nova.width - esperado[0]) <= 2 and abs(nova.height - esperado[1]) <= 2,
            f"recorte {nova.size} × esperado {esperado}",
        )


def cen_10_intacta_e_sem_leitura() -> None:
    p = estado["p"]
    intacta = _um("SELECT photo_url FROM catalog_characters WHERE id = :p", p=p["intacta"])[0]
    _garante(intacta == f"/catalogo/midia/{PREFIX}intacta.jpg", f"foto que existia foi trocada: {intacta}")
    sem = _um("SELECT photo_url FROM catalog_characters WHERE id = :p", p=p["sem_leitura"])[0]
    _garante(sem is None, f"perdida sem leitura deveria ficar sem foto: {sem}")


def cen_11_de_novo() -> None:
    feito = _recuperar()
    _garante(feito == {"recuperadas": 0, "sem_foto": 0, "conferidas": 0, "restantes": 0}, f"{feito}")


def cen_12_rbac() -> None:
    a = estado["ids"]["a"]
    antes = (_licenca(a), _um("SELECT is_active FROM catalog_items WHERE id = :a", a=a)[0])
    fotos_antes = _um("SELECT count(photo_url) FROM catalog_characters")[0]
    pedidos = (
        ("/api/admin/catalogo/lote", {"ids": [a], "acao": "excluir"}),
        ("/api/admin/catalogo/personagens/lote", {"ids": [estado["p"]["perdida"]], "acao": "excluir"}),
        ("/api/admin/catalogo/personagens/recuperar-fotos", {}),
        ("/api/marketing/temas-licenca/lote", {"ids": [a], "licenca_origem": "autoral"}),
    )
    for chave, esperado in (("com", 403), (None, 401)):
        c = _cliente(chave)
        for rota, corpo in pedidos:
            r = c.post(rota, json=corpo)
            _garante(r.status_code == esperado, f"{chave} {rota} → {r.status_code}")
        r = c.get("/api/admin/catalogo/personagens/fotos-perdidas")
        _garante(r.status_code == esperado, f"{chave} fotos-perdidas → {r.status_code}")
    # Marketing não é Superadmin: lotes de produto e recuperação recusam.
    c = _cliente("mkt")
    for rota, corpo in pedidos[:3]:
        _garante(c.post(rota, json=corpo).status_code == 403, f"mkt {rota}")
    depois = (_licenca(a), _um("SELECT is_active FROM catalog_items WHERE id = :a", a=a)[0])
    _garante(depois == antes, "pedido recusado mudou o produto")
    _garante(_um("SELECT count(photo_url) FROM catalog_characters")[0] == fotos_antes, "fotos mudaram")
    _garante(
        _um("SELECT 1 FROM catalog_characters WHERE id = :p", p=estado["p"]["perdida"]) is not None,
        "personagem excluído por quem não podia",
    )


def cen_13_limpeza() -> None:
    with app.app_context():
        _apagar_tudo()
    if PASTA.is_dir():
        for arquivo in PASTA.glob("*"):
            if arquivo.name not in estado.get("arquivos_antes", set()):
                arquivo.unlink()
    _garante(
        tuple(_um("SELECT count(*), coalesce(max(id),0) FROM catalog_items"))[0]
        == estado["catalogo"][0],
        "sobrou produto de teste",
    )
    agora = tuple(_um("SELECT count(*), count(photo_url) FROM catalog_characters"))
    _garante(agora == estado["personagens"][:2], f"personagens {agora} × {estado['personagens'][:2]}")
    _garante(
        _um("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0] == 0,
        "usuário sobrou",
    )


def main() -> int:
    print("Feature 365 — catálogo e licença juntos")
    url = os.environ["DATABASE_URL"]
    if "@localhost" not in url and "@127.0.0.1" not in url:
        print("RECUSADO: este verify só roda contra banco local.")
        return 2
    passos = [
        ("1. lista traz a licença", cen_01_lista_traz_licenca),
        ("2. filtros de licença", cen_02_filtros),
        ("3. lote de licença", cen_03_lote_de_licenca),
        ("4. Marketing não libera licenciado em lote (DEVE falhar)", cen_04_marketing_nao_libera_licenciado),
        ("5. paginação", cen_05_paginacao),
        ("6. totais do recorte", cen_06_totais),
        ("7. lote de produtos", cen_07_lote_de_produtos),
        ("8. lote de personagens", cen_08_lote_de_personagens),
        ("9. foto perdida com leitura", cen_09_foto_perdida_com_leitura),
        ("10. intacta fica; sem leitura fica sem foto", cen_10_intacta_e_sem_leitura),
        ("11. recuperar de novo", cen_11_de_novo),
        ("12. Comercial, Marketing e sem login (DEVE falhar)", cen_12_rbac),
    ]
    try:
        preparar()
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        cenario("13. limpeza", cen_13_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
