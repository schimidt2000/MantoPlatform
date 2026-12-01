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
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

from flask import current_app

from app import db
from app.admin.catalog_gravacao_ops import PASTA_DAS_FOTOS, _recortar
from app.catalogo.importer import _rewrite_public_url
from app.models import CatalogCharacter, CatalogItemImage
from app.storage import caminho_local, save_bytes
from app.utils import audit

logger = logging.getLogger(__name__)

LEITURA_PATH = Path(__file__).resolve().parent / "dados" / "fotos_recuperadas.json"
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
    }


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
        ``{"recuperadas": int, "sem_foto": int, "restantes": int}``.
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
    db.session.commit()
    return {
        "recuperadas": recuperadas,
        "sem_foto": sem_foto,
        "restantes": max(0, len(perdidas) - limite),
    }
