"""Recuperação da foto de personagens cujo arquivo se perdeu (feature 365).

As fotos individuais cadastradas de 5 a 21/08/2026 estavam no volume do Railway, perdido em
28/08/2026. O banco continuou apontando para elas: 191 personagens com foto quebrada na vitrine. Não
existe cópia; o que existe é a galeria do próprio tema, onde o personagem aparece.

``dados/fotos_recuperadas.json`` guarda, por personagem, a foto da galeria e o recorte achados por
leitura. Este módulo aplica:

* personagem com foto perdida **e** leitura: ganha arquivo novo, recortado da galeria;
* personagem com foto perdida e sem leitura confiável: fica **sem foto** (o endereço quebrado é
  limpo), para aparecer no filtro "Sem foto" em vez de mostrar imagem quebrada.

Uma garantia acima de todas: **só se mexe em personagem cuja foto atual não existe no disco**. Foto
reenviada à mão nunca é trocada, tenha leitura ou não. Por isso repetir não faz nada.

Lê e grava arquivo, então só funciona dentro do processo do backend.

**Fotos conferidas (365b).** ``dados/fotos_conferidas.json`` guarda as fotos que a conferência de
08/12/2026 aprovou para personagens que nasceram sem foto (os acrescentados à mão na 360 entram só
com o nome). O mesmo botão as grava, depois das perdidas. Três tipos de linha:

* sem marca: o personagem **sem foto** ganha a foto recortada;
* ``troca``: a foto atual é substituída, só enquanto ainda for o arquivo citado;
* ``criar``: o personagem nasce no tema, se ainda não houver um com esse nome.

Personagem renomeado, excluído ou que já ganhou foto à mão fica de fora, e por isso repetir não faz
nada.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

from flask import current_app

from app import db
from app.admin.catalog_character_ops import unique_character_slug
from app.admin.catalog_gravacao_ops import PASTA_DAS_FOTOS, _recortar
from app.catalogo.importer import _rewrite_public_url
from app.models import CatalogCharacter, CatalogItem, CatalogItemImage
from app.storage import caminho_local, save_bytes
from app.utils import audit

logger = logging.getLogger(__name__)

LEITURA_PATH = Path(__file__).resolve().parent / "dados" / "fotos_recuperadas.json"
CONFERIDAS_PATH = Path(__file__).resolve().parent / "dados" / "fotos_conferidas.json"
LOTE_PADRAO = 40
# Dois cliques em "Recuperar fotos" entram em fila (`pg_advisory_xact_lock`).
TRAVA_DA_RECUPERACAO = 365


def ler_leitura() -> dict[int, dict]:
    """Leitura versionada, por id do personagem. Arquivo ausente = nenhuma leitura."""
    if not LEITURA_PATH.is_file():
        return {}
    dados = json.loads(LEITURA_PATH.read_text(encoding="utf-8"))
    return {int(d["character_id"]): d for d in dados}


def _perdida(personagem: CatalogCharacter) -> bool:
    """A foto está no banco mas o arquivo não está no disco."""
    caminho = caminho_local(personagem.photo_url)
    return bool(caminho) and not Path(caminho).is_file()


def _com_foto_perdida() -> list[CatalogCharacter]:
    # Com S3 não há disco para conferir: `caminho_local` devolve None e nada é considerado perdido.
    if current_app.config.get("USE_S3"):
        return []
    candidatos = (
        CatalogCharacter.query.filter(CatalogCharacter.photo_url.isnot(None))
        .order_by(CatalogCharacter.id.asc())
        .all()
    )
    return [p for p in candidatos if _perdida(p)]


def resumo_das_fotos_perdidas() -> dict:
    """Quantos personagens estão com a foto perdida e quantos têm leitura para refazer."""
    leitura = ler_leitura()
    perdidas = _com_foto_perdida()
    com_leitura = sum(1 for p in perdidas if p.id in leitura)
    return {
        "perdidas": len(perdidas),
        "com_leitura": com_leitura,
        "sem_leitura": len(perdidas) - com_leitura,
        "conferidas": len(_conferidas_pendentes()),
    }


# ── fotos conferidas (365b) ─────────────────────────────────────────────────────────────────────


def ler_conferidas() -> list[dict]:
    """Fotos aprovadas na conferência, versionadas. Arquivo ausente = nenhuma."""
    if not CONFERIDAS_PATH.is_file():
        return []
    return list(json.loads(CONFERIDAS_PATH.read_text(encoding="utf-8")))


def _conferidas_pendentes(conferidas: list[dict] | None = None) -> list[dict]:
    """As linhas que ainda têm o que gravar, na ordem do arquivo."""
    linhas = ler_conferidas() if conferidas is None else conferidas
    ids = [int(d["character_id"]) for d in linhas if d.get("character_id")]
    personagens = (
        {p.id: p for p in CatalogCharacter.query.filter(CatalogCharacter.id.in_(ids)).all()}
        if ids
        else {}
    )
    itens_a_criar = {int(d["item_id"]) for d in linhas if d.get("criar")}
    ja_no_tema: set[tuple[int, str]] = (
        {
            (p.catalog_item_id, p.name)
            for p in CatalogCharacter.query.filter(
                CatalogCharacter.catalog_item_id.in_(itens_a_criar)
            ).all()
        }
        if itens_a_criar
        else set()
    )
    pendentes = []
    for linha in linhas:
        if linha.get("criar"):
            if (int(linha["item_id"]), linha["nome"]) not in ja_no_tema:
                pendentes.append(linha)
            continue
        personagem = personagens.get(int(linha["character_id"]))
        if (
            personagem is None
            or personagem.name != linha["nome"]
            or personagem.catalog_item_id != int(linha["item_id"])
        ):
            continue
        if linha.get("troca"):
            if (personagem.photo_url or "").endswith("/" + linha["troca"]):
                pendentes.append(linha)
        elif not personagem.photo_url:
            pendentes.append(linha)
    return pendentes


def _foto_conferida(linha: dict) -> str | None:
    """Recorta a foto aprovada e devolve o endereço público. ``None`` se não der."""
    recorte = linha.get("c") or []
    # A foto pode estar na galeria de outro produto (o casal Nevado está no "Natal Azul").
    imagem = CatalogItemImage.query.filter(CatalogItemImage.url.like(f"%/{linha.get('f')}")).first()
    if imagem is None or len(recorte) != 4:
        return None
    dados = _recortar(imagem, [int(v) for v in recorte])
    if dados is None:
        return None
    return _rewrite_public_url(save_bytes(dados, PASTA_DAS_FOTOS, ".jpg"))


def _gravar_conferida(linha: dict) -> bool:
    """Grava uma linha pendente. ``False`` = a foto não pôde ser recortada; nada muda."""
    foto = _foto_conferida(linha)
    if foto is None:
        logger.warning("Fotos conferidas 365b: sem recorte para %s", linha.get("nome"))
        return False
    if linha.get("criar"):
        item = CatalogItem.query.get(int(linha["item_id"]))
        if item is None:
            return False
        ultima = max((p.position or 0 for p in item.characters), default=-1)
        personagem = CatalogCharacter(
            catalog_item_id=item.id,
            name=linha["nome"],
            slug=unique_character_slug(item.slug, linha["nome"]),
            photo_url=foto,
            position=ultima + 1,
        )
        db.session.add(personagem)
        db.session.flush()  # o próximo `unique_character_slug` precisa enxergar este endereço
        feito = "Personagem criado com a foto conferida"
    else:
        personagem = CatalogCharacter.query.get(int(linha["character_id"]))
        personagem.photo_url = foto
        feito = "Foto conferida trocada" if linha.get("troca") else "Foto conferida gravada"
    audit("edit", "CatalogCharacter", personagem.id, personagem.name, feito)
    return True


def _refazer(personagem: CatalogCharacter, proposta: dict | None) -> bool:
    """Grava a foto recortada, ou limpa o endereço quebrado. ``True`` se ganhou foto."""
    nova: str | None = None
    if proposta:
        imagem = CatalogItemImage.query.get(proposta.get("image_id") or 0)
        recorte = proposta.get("c") or []
        if imagem is not None and len(recorte) == 4:
            dados = _recortar(imagem, [int(v) for v in recorte])
            if dados is not None:
                nova = _rewrite_public_url(save_bytes(dados, PASTA_DAS_FOTOS, ".jpg"))
    personagem.photo_url = nova
    audit(
        "edit",
        "CatalogCharacter",
        personagem.id,
        personagem.name,
        "Foto perdida refeita a partir da galeria" if nova else "Foto perdida: ficou sem foto",
    )
    return nova is not None


def recuperar_lote(
    limite: int = LOTE_PADRAO,
    *,
    somente_ids: list[int] | None = None,
    leitura: dict[int, dict] | None = None,
) -> dict:
    """Trata até ``limite`` personagens com foto perdida e diz quantos faltam.

    Args:
        limite: quantos personagens por chamada (a tela chama em laço até ``restantes`` zerar).
        somente_ids: restringe a estes personagens (uso do verify; a rota não expõe).
        leitura: leitura a usar no lugar do arquivo versionado (uso do verify).

    Returns:
        ``{"recuperadas", "sem_foto", "conferidas", "restantes"}``. ``conferidas`` conta as
        fotos da conferência gravadas nesta chamada (365b); só entram quando o lote das perdidas
        deixa folga, e nunca com ``somente_ids``.
    """
    db.session.execute(db.text("SELECT pg_advisory_xact_lock(:k)"), {"k": TRAVA_DA_RECUPERACAO})
    leitura = ler_leitura() if leitura is None else leitura
    perdidas = _com_foto_perdida()
    if somente_ids is not None:
        perdidas = [p for p in perdidas if p.id in set(somente_ids)]
    recuperadas = sem_foto = 0
    for personagem in perdidas[:limite]:
        if _refazer(personagem, leitura.get(personagem.id)):
            recuperadas += 1
        else:
            sem_foto += 1
    conferidas = 0
    a_gravar: list[dict] = []
    if somente_ids is None:
        a_gravar = _conferidas_pendentes()
        for linha in a_gravar[: max(0, limite - len(perdidas[:limite]))]:
            if _gravar_conferida(linha):
                conferidas += 1
    db.session.commit()
    return {
        "recuperadas": recuperadas,
        "sem_foto": sem_foto,
        "conferidas": conferidas,
        "restantes": max(0, len(perdidas) - limite) + max(0, len(a_gravar) - conferidas),
    }
