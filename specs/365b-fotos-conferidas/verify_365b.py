"""Verificação do hotfix 365b — fotos aprovadas na conferência gravadas pelo botão "Recuperar fotos".

É um ensaio da gravação real: roda o arquivo versionado inteiro contra um espelho descartável.

Cenários:
 1. O resumo conta as fotos conferidas pendentes (todas as linhas, menos as duas travadas abaixo).
 2. Comercial e sem login não gravam: 403 e 401, nada muda.                     (DEVE falhar)
 3. Superadmin grava em laço até `restantes` zerar.
 4. Quem estava sem foto ganhou arquivo novo, que existe no disco.
 5. As duas trocas mudaram de arquivo; a foto de um personagem está na proporção do recorte.
 6. Os personagens `criar` nasceram no tema, com foto, uma vez só.
 7. Personagem que ganhou foto à mão e personagem renomeado ficaram como estavam.
 8. Gravar de novo: nada a fazer.

Espelho: `manto_365b`, criado de `manto_380` (dump de 07/12) só para isto; pode ser apagado depois.
As fotos da galeria vêm de `C:\\tmp\\catalogo_personagens\\fotos` para uma pasta temporária, que
vira o `UPLOAD_FOLDER` do ensaio. Foto de personagem que responde em produção ganha um arquivo de
enfeite nessa pasta; as 191 que dão 404 (`fotos_quebradas.json`, sonda de 08/12) ficam sem arquivo,
como no disco de verdade — sem isso o ensaio trataria todas como perdidas e as apagaria. HTTP fora do `app_context`; escrita conferida por conexão separada.

    $env:DATABASE_URL = '<url do manto_365b>'; $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\365b-fotos-conferidas\\verify_365b.py
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import traceback
from collections.abc import Callable
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if "manto_365b" not in os.environ.get("DATABASE_URL", ""):
    sys.exit("Este ensaio só roda no espelho descartável manto_365b.")

from PIL import Image  # noqa: E402
from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.admin import catalog_foto_ops  # noqa: E402
from app.models import Role, User  # noqa: E402

PREFIX = "__v365b_"
SENHA = "verify-365b-senha"
GALERIA = Path(r"C:\tmp\catalogo_personagens\fotos")
GALERIA_191 = Path(r"C:\tmp\catalogo_personagens\fotos_191")
QUEBRADAS = Path(r"C:\tmp\catalogo_personagens\fotos_quebradas.json")

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False
RAIZ = Path(tempfile.mkdtemp(prefix="v365b_"))
PASTA = RAIZ / "catalog_photos"
shutil.copytree(GALERIA, PASTA)
shutil.copytree(GALERIA_191, PASTA, dirs_exist_ok=True)
app.config["UPLOAD_FOLDER"] = str(RAIZ)

LINHAS = catalog_foto_ops.ler_conferidas()
FOTOS = [d for d in LINHAS if not d.get("criar") and not d.get("troca")]
TROCAS = [d for d in LINHAS if d.get("troca")]
NOVOS = [d for d in LINHAS if d.get("criar")]
A_MAO, RENOMEADO = FOTOS[0], FOTOS[1]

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
    except Exception as exc:  # noqa: BLE001 — relata e segue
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


def _com_foto() -> int:
    return _um("SELECT count(photo_url) FROM catalog_characters")[0]


def preparar() -> None:
    quebradas = {d["url"] for d in json.loads(QUEBRADAS.read_text(encoding="utf-8"))}
    enfeite = next(PASTA.glob("*.jpg"))
    for (url,) in _no_banco("SELECT photo_url FROM catalog_characters WHERE photo_url IS NOT NULL"):
        destino = PASTA / url.rsplit("/", 1)[-1]
        if url not in quebradas and url.startswith("/catalogo/midia/") and not destino.exists():
            shutil.copyfile(enfeite, destino)
    shutil.copyfile(enfeite, PASTA / f"{PREFIX}a_mao.jpg")
    estado["perdidas"] = len(quebradas)
    with app.app_context():
        for sufixo, papel in (("sa", "SUPERADMIN"), ("com", "COMERCIAL")):
            email = f"{PREFIX}{sufixo}@manto.local"
            if User.query.filter_by(email=email).first():
                continue
            user = User(name=f"{PREFIX}{sufixo}", email=email, is_active=True, has_access=True)
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        db.session.execute(
            text("UPDATE catalog_characters SET photo_url = :u WHERE id = :i"),
            {"u": f"/catalogo/midia/{PREFIX}a_mao.jpg", "i": A_MAO["character_id"]},
        )
        db.session.execute(
            text("UPDATE catalog_characters SET name = :n WHERE id = :i"),
            {"n": f"{PREFIX}renomeado", "i": RENOMEADO["character_id"]},
        )
        db.session.commit()
    estado["trocas_antes"] = {
        d["character_id"]: _um(
            "SELECT photo_url FROM catalog_characters WHERE id = :i", i=d["character_id"]
        )[0]
        for d in TROCAS
    }
    estado["esperadas"] = len(LINHAS) - 2


def cen_01_resumo() -> None:
    r = _cliente("sa").get("/api/admin/catalogo/personagens/fotos-perdidas")
    _garante(r.status_code == 200, f"{r.status_code}")
    _garante(r.get_json()["conferidas"] == estado["esperadas"], f"{r.get_json()}")


def cen_02_rbac() -> None:
    antes = _com_foto()
    r = _cliente("com").post("/api/admin/catalogo/personagens/recuperar-fotos", json={})
    _garante(r.status_code == 403, f"comercial → {r.status_code}")
    r = _cliente(None).post("/api/admin/catalogo/personagens/recuperar-fotos", json={})
    _garante(r.status_code == 401, f"sem login → {r.status_code}")
    _garante(_com_foto() == antes, "alguém sem permissão gravou foto")


def cen_03_gravar() -> None:
    c = _cliente("sa")
    total = {"recuperadas": 0, "sem_foto": 0, "conferidas": 0}
    for _ in range(50):
        r = c.post("/api/admin/catalogo/personagens/recuperar-fotos", json={})
        _garante(r.status_code == 200, f"{r.status_code} {r.data!r}")
        lote = r.get_json()
        for chave in total:
            total[chave] += lote[chave]
        if lote["restantes"] == 0 or sum(lote[k] for k in total) == 0:
            break
    estado["total"] = total
    print(f"         {total}")
    _garante(total["conferidas"] == estado["esperadas"], f"{total}")
    _garante(
        total["recuperadas"] + total["sem_foto"] == estado["perdidas"],
        f"perdidas tratadas: {total} × {estado['perdidas']} da sonda",
    )
    _garante(lote["restantes"] == 0, f"sobrou: {lote}")


def cen_04_ganharam_foto() -> None:
    faltando = []
    for linha in FOTOS[2:]:
        url = _um(
            "SELECT photo_url FROM catalog_characters WHERE id = :i", i=linha["character_id"]
        )[0]
        if not url or not (PASTA / url.rsplit("/", 1)[-1]).is_file():
            faltando.append(linha["nome"])
    _garante(not faltando, f"{len(faltando)} sem arquivo: {faltando[:5]}")


def cen_05_trocas_e_proporcao() -> None:
    for linha in TROCAS:
        url = _um(
            "SELECT photo_url FROM catalog_characters WHERE id = :i", i=linha["character_id"]
        )[0]
        _garante(
            url != estado["trocas_antes"][linha["character_id"]], f"{linha['nome']} não trocou"
        )
        _garante((PASTA / url.rsplit("/", 1)[-1]).is_file(), f"{linha['nome']} sem arquivo")
    linha = FOTOS[2]
    url = _um("SELECT photo_url FROM catalog_characters WHERE id = :i", i=linha["character_id"])[0]
    with (
        Image.open(PASTA / linha["f"]) as original,
        Image.open(PASTA / url.rsplit("/", 1)[-1]) as nova,
    ):
        esperado = (
            round(original.width * linha["c"][2] / 100),
            round(original.height * linha["c"][3] / 100),
        )
        _garante(
            abs(nova.width - esperado[0]) <= 2 and abs(nova.height - esperado[1]) <= 2,
            f"recorte {nova.size} × esperado {esperado}",
        )


def cen_06_novos() -> None:
    for linha in NOVOS:
        achados = _no_banco(
            "SELECT photo_url FROM catalog_characters WHERE catalog_item_id = :t AND name = :n",
            t=linha["item_id"],
            n=linha["nome"],
        )
        _garante(len(achados) == 1 and bool(achados[0][0]), f"{linha['nome']}: {achados}")


def cen_07_travados() -> None:
    a_mao = _um("SELECT photo_url FROM catalog_characters WHERE id = :i", i=A_MAO["character_id"])[
        0
    ]
    _garante(a_mao == f"/catalogo/midia/{PREFIX}a_mao.jpg", f"foto à mão foi trocada: {a_mao}")
    renomeado = _um(
        "SELECT photo_url FROM catalog_characters WHERE id = :i", i=RENOMEADO["character_id"]
    )[0]
    _garante(renomeado is None, f"renomeado ganhou foto: {renomeado}")


def cen_08_de_novo() -> None:
    antes = _com_foto()
    r = _cliente("sa").post("/api/admin/catalogo/personagens/recuperar-fotos", json={})
    lote = r.get_json()
    _garante(lote["conferidas"] == 0 and lote["restantes"] == 0, f"{lote}")
    _garante(_com_foto() == antes, "a segunda volta mexeu em foto")
    _garante(
        _um(
            "SELECT count(*) FROM catalog_characters WHERE catalog_item_id = :t",
            t=NOVOS[0]["item_id"],
        )[0]
        == len([d for d in NOVOS if d["item_id"] == NOVOS[0]["item_id"]]),
        "personagem criado duas vezes",
    )


def main() -> int:
    print(
        f"verify_365b — {len(LINHAS)} linhas ({len(FOTOS)} fotos, {len(TROCAS)} trocas, {len(NOVOS)} novos)"
    )
    preparar()
    for nome, fn in (
        ("1. resumo conta as conferidas", cen_01_resumo),
        ("2. comercial e sem login não gravam (deve falhar)", cen_02_rbac),
        ("3. superadmin grava até zerar", cen_03_gravar),
        ("4. sem foto ganhou arquivo", cen_04_ganharam_foto),
        ("5. trocas e proporção do recorte", cen_05_trocas_e_proporcao),
        ("6. personagens novos, uma vez só", cen_06_novos),
        ("7. foto à mão e renomeado intactos", cen_07_travados),
        ("8. gravar de novo não faz nada", cen_08_de_novo),
    ):
        cenario(nome, fn)
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK — fotos em {PASTA}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
