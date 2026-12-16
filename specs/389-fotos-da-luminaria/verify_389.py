"""Verificação da feature 389 — fotos da festa na luminária (pasta do Drive) e Marketing nas tags NFC.

Cenários (tabela da spec):
  1. Tag ativa + pasta com fotos → `tem_fotos` true, galeria na ordem da pasta, sem a entrega
     `fotos` em `deliveries`.
  2. Tag ativa sem pasta → `tem_fotos` false e `fotos: []`.
  3. Tag desativada com pasta e código inexistente → respostas IDÊNTICAS, sem galeria.
  4. Pasta com imagens, vídeo, PDF e subpasta → galeria só com as imagens.
  5. Três formatos de link da mesma pasta guardam o MESMO link canônico (conexão separada).
  6. Link de arquivo, de documento e de outro site → 400 em `fields.link`.
  7. Pasta restrita, pasta vazia e pasta inexistente → 400 com a explicação.
  8. Remover → a linha some (conexão separada) e o código novo não tem chamada de escrita ao Drive.
  9. Comercial tenta salvar → 403 e nada gravado.                                  (DEVE FALHAR)
 10. Pasta passou a falhar → resposta pública vazia, 200, sem erro.
 11. Mesma situação no ERP → `fotos.situacao == "inacessivel"`.
 12. Usuário só Marketing: lista de tags, salva a pasta, lê recados, lê o acervo → 200; o sino do
     recado da luminária avisa o Marketing.
 13. Usuário só Marketing na fila 3D e na escrita do acervo → 403.               (DEVE FALHAR)
 14. Nenhuma resposta pública traz o link nem o id da pasta.
 15. Download de foto da pasta → 200, bytes certos, `attachment` com o nome.
 16. Download de id fora da pasta da tag e de tag desativada → 404 genérico.     (DEVE FALHAR)
 17. Limpeza.

O Drive é SIMULADO em todos os cenários (monkeypatch das funções de rede de `fotos_drive_ops`): o
verify não depende de rede, de pasta real nem da conta de serviço. A prova com pasta real é a
conferência de tela (quickstart §3).

As requisições HTTP acontecem FORA de `app.app_context()` (armadilha da casa: o `g` reaproveitado
mantém o login de um cenário no seguinte); escrita é conferida por conexão separada.

Rodar contra o manto_local (PowerShell)::

    $env:DATABASE_URL = (gc .local-db-url -Raw).Trim(); $env:FLASK_ENV = "development"; $env:MANTO_SEM_THREADS = "1"
    .venv/Scripts/python.exe specs/389-fotos-da-luminaria/verify_389.py
"""

from __future__ import annotations

import inspect
import os
import sys
import traceback
from collections.abc import Callable, Iterator
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):  # console do Windows em cp1252
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Acervo3DItem, NfcTag, Role, User  # noqa: E402

PREFIX = "__v389_"
SENHA = "verify-389-senha"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False  # o limiter lê a config só no init_app; desliga-se pelo objeto

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_engine_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── Drive simulado ───────────────────────────────────────────────────────────
# Cada pasta: existe? é pasta? pública? e os arquivos crus, como o `files.list` devolveria.


def _arquivo(fid: str, nome: str, mime: str = "image/jpeg") -> dict:
    return {
        "id": fid,
        "name": nome,
        "mimeType": mime,
        "size": "2048",
        "imageMediaMetadata": {"width": 4000, "height": 3000}
        if mime.startswith("image/")
        else None,
    }


PASTA_OK = "PastaV389ok00000001"
PASTA_MISTA = "PastaV389mista00001"
PASTA_RESTRITA = "PastaV389restrita01"
PASTA_VAZIA = "PastaV389vazia00001"
PASTA_SUMIU = "PastaV389sumiu00001"

DRIVE: dict[str, dict] = {
    PASTA_OK: {
        "existe": True,
        "pasta": True,
        "publica": True,
        "arquivos": [
            _arquivo("FotoV389a000001", "IMG_0002.jpg"),
            _arquivo("FotoV389b000002", "IMG_0010.jpg"),
            _arquivo("FotoV389c000003", "IMG_0100.png", "image/png"),
        ],
    },
    PASTA_MISTA: {
        "existe": True,
        "pasta": True,
        "publica": True,
        "arquivos": [
            _arquivo("FotoV389m000001", "foto.jpg"),
            _arquivo("VideoV389m00002", "video.mp4", "video/mp4"),
            _arquivo("PdfV389m0000003", "contrato.pdf", "application/pdf"),
            _arquivo("SubV389m0000004", "subpasta", "application/vnd.google-apps.folder"),
        ],
    },
    PASTA_RESTRITA: {
        "existe": True,
        "pasta": True,
        "publica": False,
        "arquivos": [_arquivo("FotoV389r000001", "a.jpg")],
    },
    PASTA_VAZIA: {"existe": True, "pasta": True, "publica": True, "arquivos": []},
    PASTA_SUMIU: {
        "existe": True,
        "pasta": True,
        "publica": True,
        "arquivos": [_arquivo("FotoV389s000001", "a.jpg")],
    },
}
BYTES_DA_FOTO = b"\xff\xd8\xff\xe0FOTO-V389" * 100


def _instalar_drive_simulado() -> None:
    """Troca as funções de REDE de `fotos_drive_ops` pelo dicionário acima."""
    from app.impressoes3d import fotos_drive_ops as fd

    def pasta_no_drive(folder_id: str):
        p = DRIVE.get(folder_id)
        if p is None or not p["existe"]:
            return None
        return {"id": folder_id, "mimeType": fd.MIME_PASTA if p["pasta"] else "image/jpeg"}

    def listar_no_drive(folder_id: str) -> list[dict]:
        p = DRIVE.get(folder_id)
        if p is None or not p["existe"]:
            raise fd.PastaInacessivel(folder_id)
        return list(p["arquivos"])

    def sonda_publica(file_id: str) -> bool:
        return any(
            p["publica"] for p in DRIVE.values() if any(a["id"] == file_id for a in p["arquivos"])
        )

    def abrir_download(file_id: str) -> tuple[Iterator[bytes], int | None]:
        return iter([BYTES_DA_FOTO[:500], BYTES_DA_FOTO[500:]]), len(BYTES_DA_FOTO)

    fd._pasta_no_drive = pasta_no_drive
    fd._listar_no_drive = listar_no_drive
    fd._sonda_publica = sonda_publica
    fd._abrir_download = abrir_download


def _limpar_cache() -> None:
    from app.impressoes3d import fotos_drive_ops as fd

    fd.limpar_cache()


# ── Harness ──────────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _engine_externo.connect() as conn:
        return conn.execute(text(sql), params).fetchone()


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — harness: registra e segue
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _usuario(sufixo: str, papel: str) -> str:
    email = f"{PREFIX}{sufixo}@manto.local"
    user = User.query.filter_by(email=email).first()
    if user is None:
        user = User(name=f"{PREFIX}{sufixo}", email=email, is_active=True, has_access=True)
        db.session.add(user)
    user.set_password(SENHA)
    user.roles.clear()
    user.roles.append(Role.query.filter_by(name=papel).one())
    db.session.commit()
    return email


def _cliente(email: str | None):
    """Test client já logado (ou anônimo com `None`). Usar com `with`."""
    c = app.test_client()
    if email:
        r = c.post("/api/auth/login", json={"email": email, "password": SENHA})
        _garante(r.status_code == 200, f"login {email} → {r.status_code}")
    return c


def _salvar(email: str, tag_id: int, link: str):
    with _cliente(email) as c:
        return c.put(f"/api/3d/nfc/{tag_id}/fotos", json={"link": link})


def _publico(path: str):
    with _cliente(None) as c:
        return c.get(path)


def _campos_do_erro(r) -> dict:
    """`fields` do envelope de `json_error` (`{"error": {"message", "fields"}}`)."""
    return (((r.get_json() or {}).get("error") or {}).get("fields")) or {}


def _link(folder_id: str) -> str:
    return f"https://drive.google.com/drive/folders/{folder_id}?usp=sharing"


# ── Preparação ───────────────────────────────────────────────────────────────


def preparar() -> None:
    estado["artista"] = _usuario("artista", RoleName.ARTISTA_3D)
    estado["marketing"] = _usuario("marketing", RoleName.MARKETING)
    estado["comercial"] = _usuario("comercial", RoleName.COMERCIAL)

    item = Acervo3DItem.query.filter_by(name=f"{PREFIX}luminaria").first()
    if item is None:
        item = Acervo3DItem(
            name=f"{PREFIX}luminaria", photo_url="/uploads/x.png", nfc_prefix="V389"
        )
        db.session.add(item)
        db.session.commit()
    estado["item_id"] = item.id

    tags = []
    for seq in (1, 2, 3, 4):
        tag = NfcTag(
            code=f"V389-TAG{seq:03d}", sequence=9000 + seq, item_id=item.id, is_active=True
        )
        db.session.add(tag)
        tags.append(tag)
    db.session.commit()
    estado["tag"] = {t.sequence - 9000: (t.id, t.code) for t in tags}


# ── Cenários ─────────────────────────────────────────────────────────────────


def cen_01_galeria_com_fotos() -> None:
    tag_id, code = estado["tag"][1]
    r = _salvar(estado["artista"], tag_id, _link(PASTA_OK))
    _garante(r.status_code == 200, f"PUT → {r.status_code}: {r.get_data(as_text=True)[:300]}")
    fotos_tag = r.get_json()["tag"]["fotos"]
    _garante(
        fotos_tag and fotos_tag["situacao"] == "ok" and fotos_tag["total"] == 3,
        f"tag.fotos {fotos_tag}",
    )

    res = _publico(f"/api/nfc/{code}").get_json()
    _garante(res["tem_fotos"] is True, f"tem_fotos {res.get('tem_fotos')}")
    _garante(
        all(d["kind"] != "fotos" for d in res["deliveries"]), "entrega fotos vazou em deliveries"
    )

    fotos = _publico(f"/api/nfc/{code}/fotos").get_json()["fotos"]
    _garante(
        [f["name"] for f in fotos] == ["IMG_0002.jpg", "IMG_0010.jpg", "IMG_0100.png"],
        f"ordem {fotos}",
    )
    f0 = fotos[0]
    _garante(f0["download_url"] == f"/api/nfc/{code}/fotos/FotoV389a000001", f"download_url {f0}")
    _garante(
        "FotoV389a000001" in f0["thumb_url"] and "FotoV389a000001" in f0["preview_url"],
        f"urls {f0}",
    )


def cen_02_sem_pasta() -> None:
    _, code = estado["tag"][2]
    res = _publico(f"/api/nfc/{code}").get_json()
    _garante(res["tem_fotos"] is False, f"tem_fotos {res.get('tem_fotos')}")
    _garante(_publico(f"/api/nfc/{code}/fotos").get_json() == {"fotos": []}, "fotos não vazio")


def cen_03_respostas_identicas() -> None:
    tag_id, code = estado["tag"][3]
    r = _salvar(estado["artista"], tag_id, _link(PASTA_OK))
    _garante(r.status_code == 200, f"PUT → {r.status_code}")
    with app.app_context():
        db.session.get(NfcTag, tag_id).is_active = False
        db.session.commit()
    desativada = _publico(f"/api/nfc/{code}")
    inexistente = _publico("/api/nfc/V389-NAOEXISTE")
    _garante(desativada.get_json() == inexistente.get_json(), "resolução difere")
    _garante(desativada.get_json()["tem_fotos"] is False, "tem_fotos na desativada")
    fd_ = _publico(f"/api/nfc/{code}/fotos")
    fi_ = _publico("/api/nfc/V389-NAOEXISTE/fotos")
    _garante(fd_.status_code == fi_.status_code == 200, f"{fd_.status_code}/{fi_.status_code}")
    _garante(fd_.get_json() == fi_.get_json() == {"fotos": []}, "galeria difere")


def cen_04_so_imagens() -> None:
    tag_id, code = estado["tag"][2]
    r = _salvar(estado["artista"], tag_id, _link(PASTA_MISTA))
    _garante(r.status_code == 200, f"PUT → {r.status_code}: {r.get_data(as_text=True)[:200]}")
    nomes = [f["name"] for f in _publico(f"/api/nfc/{code}/fotos").get_json()["fotos"]]
    _garante(nomes == ["foto.jpg"], f"galeria {nomes}")


def cen_05_formatos_de_link() -> None:
    tag_id, _ = estado["tag"][2]
    formatos = [
        f"  https://drive.google.com/drive/folders/{PASTA_OK}?usp=sharing  ",
        f"https://drive.google.com/drive/u/1/folders/{PASTA_OK}",
        f"https://drive.google.com/open?id={PASTA_OK}",
    ]
    guardados = set()
    for link in formatos:
        r = _salvar(estado["artista"], tag_id, link)
        _garante(r.status_code == 200, f"{link!r} → {r.status_code}")
        row = _no_banco(
            "SELECT link_url, count(*) OVER () FROM nfc_tag_deliveries WHERE tag_id = :t AND kind = 'fotos'",
            t=tag_id,
        )
        _garante(row is not None and row[1] == 1, f"linhas fotos: {row}")
        guardados.add(row[0])
    _garante(
        guardados == {f"https://drive.google.com/drive/folders/{PASTA_OK}"},
        f"guardados {guardados}",
    )


def cen_06_links_recusados() -> None:
    tag_id, _ = estado["tag"][4]
    for link in (
        "https://drive.google.com/file/d/FotoV389a000001/view",
        "https://docs.google.com/document/d/1AbCdEfGhIjKlMn/edit",
        "https://www.dropbox.com/sh/abcdefghijk",
        "",
    ):
        r = _salvar(estado["artista"], tag_id, link)
        campos = _campos_do_erro(r)
        _garante(r.status_code == 400 and "link" in campos, f"{link!r} → {r.status_code} {campos}")
    _garante(
        _no_banco("SELECT 1 FROM nfc_tag_deliveries WHERE tag_id = :t", t=tag_id) is None, "gravou"
    )


def cen_07_pastas_recusadas() -> None:
    tag_id, _ = estado["tag"][4]
    for pasta, trecho in (
        (PASTA_RESTRITA, "Qualquer pessoa com o link"),
        (PASTA_VAZIA, "Nenhuma foto"),
        ("PastaV389naoexiste1", "não encontrada"),
    ):
        _limpar_cache()
        r = _salvar(estado["artista"], tag_id, _link(pasta))
        msg = _campos_do_erro(r).get("link", "")
        _garante(r.status_code == 400 and trecho in msg, f"{pasta} → {r.status_code} {msg!r}")
    _garante(
        _no_banco("SELECT 1 FROM nfc_tag_deliveries WHERE tag_id = :t", t=tag_id) is None, "gravou"
    )


def cen_08_remover() -> None:
    tag_id, code = estado["tag"][2]
    with _cliente(estado["artista"]) as c:
        r = c.delete(f"/api/3d/nfc/{tag_id}/fotos")
    _garante(
        r.status_code == 200 and r.get_json()["tag"]["fotos"] is None, f"DELETE → {r.status_code}"
    )
    _garante(
        _no_banco("SELECT 1 FROM nfc_tag_deliveries WHERE tag_id = :t AND kind = 'fotos'", t=tag_id)
        is None,
        "linha ficou",
    )
    _garante(
        _publico(f"/api/nfc/{code}").get_json()["tem_fotos"] is False, "tem_fotos depois de remover"
    )

    from app.impressoes3d import fotos_drive_ops as fd

    fonte = inspect.getsource(fd)
    for proibido in (".create(", ".update(", ".delete(", ".permissions(", ".copy(", ".emptyTrash("):
        _garante(proibido not in fonte, f"chamada de escrita no Drive: {proibido}")


def cen_09_comercial_recusado() -> None:
    tag_id, _ = estado["tag"][4]
    r = _salvar(estado["comercial"], tag_id, _link(PASTA_OK))
    _garante(r.status_code == 403, f"Comercial → {r.status_code} (esperado 403)")
    _garante(
        _no_banco("SELECT 1 FROM nfc_tag_deliveries WHERE tag_id = :t", t=tag_id) is None, "gravou"
    )


def cen_10_pasta_falhou_publico() -> None:
    tag_id, code = estado["tag"][4]
    r = _salvar(estado["artista"], tag_id, _link(PASTA_SUMIU))
    _garante(r.status_code == 200, f"PUT → {r.status_code}")
    DRIVE[PASTA_SUMIU]["existe"] = False
    _limpar_cache()
    r = _publico(f"/api/nfc/{code}/fotos")
    _garante(
        r.status_code == 200 and r.get_json() == {"fotos": []}, f"{r.status_code} {r.get_json()}"
    )


def cen_11_pasta_falhou_erp() -> None:
    tag_id, _ = estado["tag"][4]
    with _cliente(estado["artista"]) as c:
        tags = c.get("/api/3d/nfc").get_json()["tags"]
    tag = next(t for t in tags if t["id"] == tag_id)
    _garante(tag["fotos"] and tag["fotos"]["situacao"] == "inacessivel", f"fotos {tag['fotos']}")


def cen_12_marketing_pode() -> None:
    tag_id, _ = estado["tag"][2]
    with _cliente(estado["marketing"]) as c:
        lista = c.get("/api/3d/nfc")
        salvar = c.put(f"/api/3d/nfc/{tag_id}/fotos", json={"link": _link(PASTA_OK)})
        recados = c.get(f"/api/3d/nfc/{tag_id}/recados")
        acervo = c.get("/api/3d/acervo?ativos=1")
    for nome, r in (("lista", lista), ("salvar", salvar), ("recados", recados), ("acervo", acervo)):
        _garante(r.status_code == 200, f"Marketing {nome} → {r.status_code}")

    from app.notificacoes import notificacoes_ops as no

    papeis = no.DESTINATARIOS_POR_KIND[no.KIND_RECADO_NFC]
    _garante(RoleName.MARKETING in papeis, f"sino do recado: {papeis}")


def cen_13_marketing_nao_pode_3d() -> None:
    with _cliente(estado["marketing"]) as c:
        fila = c.get("/api/3d/fila")
        criar = c.post("/api/3d/acervo", json={"name": f"{PREFIX}nao"})
    _garante(fila.status_code == 403, f"fila → {fila.status_code} (esperado 403)")
    _garante(criar.status_code == 403, f"criar acervo → {criar.status_code} (esperado 403)")


def cen_14_sem_link_publico() -> None:
    _, code = estado["tag"][1]
    for path in (f"/api/nfc/{code}", f"/api/nfc/{code}/fotos"):
        corpo = _publico(path).get_data(as_text=True)
        _garante(PASTA_OK not in corpo and "folders" not in corpo, f"{path} vaza a pasta")


def cen_15_download() -> None:
    _, code = estado["tag"][1]
    r = _publico(f"/api/nfc/{code}/fotos/FotoV389a000001")
    _garante(r.status_code == 200, f"download → {r.status_code}")
    _garante(r.get_data() == BYTES_DA_FOTO, "bytes diferentes")
    disp = r.headers.get("Content-Disposition", "")
    _garante("attachment" in disp and "IMG_0002.jpg" in disp, f"Content-Disposition {disp!r}")
    _garante(
        r.headers.get("Content-Type", "").startswith("image/jpeg"),
        f"tipo {r.headers.get('Content-Type')}",
    )


def cen_16_download_recusado() -> None:
    _, code1 = estado["tag"][1]
    _, code3 = estado["tag"][3]  # desativada no cenário 3
    fora = _publico(f"/api/nfc/{code1}/fotos/FotoV389r000001")  # existe no Drive, mas noutra pasta
    inativa = _publico(f"/api/nfc/{code3}/fotos/FotoV389a000001")
    inexistente = _publico("/api/nfc/V389-NAOEXISTE/fotos/FotoV389a000001")
    for nome, r in (
        ("fora da pasta", fora),
        ("tag desativada", inativa),
        ("código errado", inexistente),
    ):
        _garante(r.status_code == 404, f"{nome} → {r.status_code} (esperado 404)")
    _garante(fora.get_json() == inativa.get_json() == inexistente.get_json(), "404 diferentes")


# ── Limpeza ──────────────────────────────────────────────────────────────────


def limpar() -> None:
    db.session.rollback()
    tags = NfcTag.query.join(Acervo3DItem).filter(Acervo3DItem.name.like(f"{PREFIX}%")).all()
    for tag in tags:
        db.session.delete(tag)  # as entregas vão junto (cascade delete-orphan)
    db.session.commit()
    Acervo3DItem.query.filter(Acervo3DItem.name.like(f"{PREFIX}%")).delete(
        synchronize_session=False
    )
    for sufixo in ("artista", "marketing", "comercial"):
        user = User.query.filter_by(email=f"{PREFIX}{sufixo}@manto.local").first()
        if user:
            user.roles.clear()
            db.session.delete(user)
    db.session.commit()


def cen_17_limpeza() -> None:
    with app.app_context():
        limpar()
    _garante(
        _no_banco("SELECT 1 FROM users WHERE email LIKE :p", p=f"{PREFIX}%") is None,
        "usuários ficaram",
    )
    _garante(
        _no_banco("SELECT 1 FROM acervo_3d_items WHERE name LIKE :p", p=f"{PREFIX}%") is None,
        "item ficou",
    )


def main() -> int:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "MAIL_SUPPRESS_SEND desligado")
        limpar()  # resto de rodada interrompida
        preparar()
    print("Feature 389 — fotos da festa na luminária, contra manto_local (Drive simulado)")
    try:
        _instalar_drive_simulado()
        _limpar_cache()
        cenario("1. galeria com fotos, na ordem", cen_01_galeria_com_fotos)
        cenario("2. tag sem pasta", cen_02_sem_pasta)
        cenario("3. desativada = inexistente", cen_03_respostas_identicas)
        cenario("4. só imagens", cen_04_so_imagens)
        cenario("5. três formatos, um link", cen_05_formatos_de_link)
        cenario("6. link que não é pasta é RECUSADO", cen_06_links_recusados)
        cenario("7. pasta restrita/vazia/inexistente é RECUSADA", cen_07_pastas_recusadas)
        cenario("8. remover não toca o Drive", cen_08_remover)
        cenario("9. Comercial é RECUSADO", cen_09_comercial_recusado)
        cenario("10. pasta falhou: público vazio sem erro", cen_10_pasta_falhou_publico)
        cenario("11. pasta falhou: ERP avisa", cen_11_pasta_falhou_erp)
        cenario("12. Marketing nas tags", cen_12_marketing_pode)
        cenario("13. Marketing fora da fila/acervo é RECUSADO", cen_13_marketing_nao_pode_3d)
        cenario("14. nenhum link de pasta no público", cen_14_sem_link_publico)
        cenario("15. download em fluxo", cen_15_download)
        cenario("16. download fora da pasta é RECUSADO", cen_16_download_recusado)
    finally:
        cenario("17. limpeza", cen_17_limpeza)

    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, erro in falhas:
        print(f"  - {nome}: {erro}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
