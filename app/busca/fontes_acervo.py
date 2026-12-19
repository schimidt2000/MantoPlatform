"""Fontes de acervo da busca geral (feature 395): figurinos, temas, fornecedores e pedidos."""

from __future__ import annotations

from typing import Any
from urllib.parse import quote

from sqlalchemy import case, func, select
from sqlalchemy.orm import selectinload

from app import db
from app.busca import texto
from app.busca.acesso import Leitor
from app.busca.base import Achados, Fonte, colher, juntar, linha, lista_com_termo
from app.busca.texto import Termo
from app.constants import FIGURINO_KIND_LABELS, FIGURINO_PROD_LABELS
from app.models import CatalogCharacter, CatalogItem, FigurinoProducao, FigurinoSheet, Fornecedor
from app.utils import strip_accents_lower

# ── Figurinos ─────────────────────────────────────────────────────────────────


def _figurinos(termo: Termo, leitor: Leitor, limite: int) -> Achados:
    # `tags` é o JSON da lista, gravado como texto: a palavra é achada dentro dele.
    condicao = texto.casa(termo, (FigurinoSheet.character_name, FigurinoSheet.tags))
    qualidade = texto.ordem(termo, FigurinoSheet.character_name)
    achadas, total = colher(
        db.session.query(FigurinoSheet).filter(condicao),
        qualidade,
        qualidade,
        FigurinoSheet.character_name.asc(),
        FigurinoSheet.id.asc(),
        limite=limite,
    )
    return [_linha_figurino(a[0], a.qualidade, leitor) for a in achadas], total


def _linha_figurino(ficha: FigurinoSheet, qualidade: int, leitor: Leitor) -> dict[str, Any]:
    # Só quem edita tem página da ficha (`/figurinos/:id/edit`); os outros caem na lista, filtrada.
    if leitor.edita_figurino:
        href = f"/figurinos/{ficha.id}/edit"
    else:
        href = f"/figurinos?q={quote(ficha.character_name)}"
    return linha(
        "figurinos",
        ficha.id,
        ficha.character_name,
        href=href,
        qualidade=qualidade,
        contexto=", ".join(ficha.tags_list[:4]),
        forma="quadrada",
        foto=ficha.photo_url,
    )


FIGURINOS = Fonte(
    tipo="figurinos",
    rotulo="Figurinos",
    pode=lambda leitor: leitor.interno,
    buscar=_figurinos,
    ver_todos=lista_com_termo("/figurinos"),
)

# ── Temas do catálogo ─────────────────────────────────────────────────────────


def _temas(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    personagens = (
        select(func.string_agg(CatalogCharacter.name, " "))
        .where(CatalogCharacter.catalog_item_id == CatalogItem.id)
        .correlate(CatalogItem)
        .scalar_subquery()
    )
    condicao = texto.casa(termo, (CatalogItem.name, personagens))
    qualidade = texto.ordem(termo, CatalogItem.name)
    achadas, total = colher(
        db.session.query(CatalogItem)
        .options(selectinload(CatalogItem.characters), selectinload(CatalogItem.images))
        .filter(condicao),
        qualidade,
        case((CatalogItem.is_active.is_(True), 0), else_=1),
        qualidade,
        CatalogItem.name.asc(),
        CatalogItem.id.asc(),
        limite=limite,
    )
    return [_linha_tema(a[0], a.qualidade, termo) for a in achadas], total


def _linha_tema(tema: CatalogItem, qualidade: int, termo: Termo) -> dict[str, Any]:
    nomes = [p.name for p in tema.characters if p.name]
    # Quando o tema veio pelo personagem, a segunda linha mostra qual.
    que_casam = [
        nome for nome in nomes if any(p in strip_accents_lower(nome) for p in termo.palavras)
    ]
    capa = tema.cover_image
    return linha(
        "temas",
        tema.id,
        tema.name,
        href=f"/admin/catalogo/{tema.id}/editar",
        qualidade=qualidade,
        contexto=", ".join((que_casam or nomes)[:4]),
        selos=[] if tema.is_active else ["Inativo"],
        forma="quadrada",
        foto=capa.url if capa is not None else None,
    )


TEMAS = Fonte(
    tipo="temas",
    rotulo="Temas",
    pode=lambda leitor: leitor.ve_catalogo_admin,
    buscar=_temas,
    ver_todos=lista_com_termo("/admin/catalogo"),
)

# ── Fornecedores ──────────────────────────────────────────────────────────────


def _fornecedores(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    condicao = texto.casa(termo, (Fornecedor.nome,))
    qualidade = texto.ordem(termo, Fornecedor.nome)
    achadas, total = colher(
        db.session.query(Fornecedor).filter(condicao),
        qualidade,
        case((Fornecedor.ativo.is_(True), 0), else_=1),
        qualidade,
        Fornecedor.nome.asc(),
        Fornecedor.id.asc(),
        limite=limite,
    )
    return [
        linha(
            "fornecedores",
            a[0].id,
            a[0].nome,
            # Fornecedor não tem página própria: abre a lista já com o nome dele.
            href=f"/gastos/fornecedores?busca={quote(a[0].nome)}",
            qualidade=a.qualidade,
            selos=[] if a[0].ativo else ["Arquivado"],
        )
        for a in achadas
    ], total


FORNECEDORES = Fonte(
    tipo="fornecedores",
    rotulo="Fornecedores",
    pode=lambda leitor: leitor.ve_fornecedores,
    buscar=_fornecedores,
    ver_todos=lista_com_termo("/gastos/fornecedores", "busca"),
)

# ── Pedidos de figurino ───────────────────────────────────────────────────────


def _pedidos(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    condicao = texto.casa(termo, (FigurinoProducao.title, FigurinoProducao.description))
    qualidade = texto.ordem(termo, FigurinoProducao.title)
    achadas, total = colher(
        db.session.query(FigurinoProducao).filter(condicao),
        qualidade,
        case((FigurinoProducao.cancelled_at.is_(None), 0), else_=1),
        qualidade,
        FigurinoProducao.created_at.desc(),
        FigurinoProducao.id.desc(),
        limite=limite,
    )
    return [
        linha(
            "pedidos",
            a[0].id,
            a[0].title,
            href=f"/figurinos/producao/{a[0].id}",
            qualidade=a.qualidade,
            contexto=juntar(
                FIGURINO_KIND_LABELS.get(a[0].kind, a[0].kind),
                # O cancelado já leva o selo; repetir na segunda linha seria dizer duas vezes.
                None if a[0].cancelled_at else FIGURINO_PROD_LABELS.get(a[0].status, a[0].status),
            ),
            selos=["Cancelado"] if a[0].cancelled_at else [],
        )
        for a in achadas
    ], total


PEDIDOS = Fonte(
    tipo="pedidos",
    rotulo="Pedidos de figurino",
    pode=lambda leitor: leitor.interno,
    buscar=_pedidos,
)
