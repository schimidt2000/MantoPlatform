"""Listagem paginada e ações em lote do gerenciador do catálogo (feature 365).

A tela fazia tudo produto a produto: baixava o catálogo inteiro a cada filtro e, no lote, disparava
uma requisição por item, cada uma recarregando a lista. Este módulo concentra:

* o filtro da listagem (inclusive por licença) e os totais do recorte inteiro, que a tela precisa
  mesmo quando só uma página vem;
* inativar, ativar e excluir vários produtos ou personagens numa transação só.

A licença em si não mora aqui: a regra é de ``app.marketing.comando_ops`` (quem pode liberar o quê).
"""

from __future__ import annotations

import math
from typing import Any

from sqlalchemy import func

from app import db
from app.constants import LIBERADO_VALORES, LICENCA_ORIGENS
from app.models import CatalogCategory, CatalogCharacter, CatalogItem
from app.storage import delete_file
from app.utils import audit

POR_PAGINA = 60
ACOES_DE_PRODUTO = ("inativar", "ativar", "excluir")
ACOES_DE_PERSONAGEM = ("inativar", "ativar", "excluir")


class LoteError(Exception):
    """Pedido de lote inválido (lista vazia, ação desconhecida)."""

    def __init__(self, field: str, message: str) -> None:
        super().__init__(message)
        self.field = field
        self.message = message


# ── listagem ────────────────────────────────────────────────────────────────────────────────────


def _escape_like(valor: str) -> str:
    return valor.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def filtrar_itens(
    *,
    q: str = "",
    categoria_id: int | None = None,
    status: str = "todos",
    licenca: str | None = None,
    anuncio: str | None = None,
    so_sugestao: bool = False,
) -> Any:
    """Consulta de ``CatalogItem`` com os filtros da tela. Valor desconhecido não filtra."""
    query = CatalogItem.query
    if q:
        query = query.filter(CatalogItem.name.ilike(f"%{_escape_like(q)}%", escape="\\"))
    if categoria_id:
        query = query.filter(CatalogItem.categories.any(CatalogCategory.id == categoria_id))
    if status == "ativo":
        query = query.filter(CatalogItem.is_active.is_(True))
    elif status == "inativo":
        query = query.filter(CatalogItem.is_active.is_(False))
    if licenca in LICENCA_ORIGENS:
        query = query.filter(CatalogItem.licenca_origem == licenca)
    if anuncio in LIBERADO_VALORES:
        query = query.filter(CatalogItem.liberado_anuncio == anuncio)
    if so_sugestao:
        query = query.filter(CatalogItem.licenca_sugestao.isnot(None))
    return query


def totais_do_recorte(query: Any) -> dict:
    """Totais sobre TODOS os itens do filtro, não só os da página.

    O termômetro de fichas e a contagem por licença eram somados no navegador sobre a lista inteira;
    com a página, quem soma é o banco.
    """
    ids = query.with_entities(CatalogItem.id).subquery()
    personagens, com_ficha = (
        db.session.query(
            func.count(CatalogCharacter.id), func.count(CatalogCharacter.figurino_sheet_id)
        )
        .filter(CatalogCharacter.catalog_item_id.in_(db.session.query(ids.c.id)))
        .one()
    )
    por_origem = dict(
        db.session.query(CatalogItem.licenca_origem, func.count(CatalogItem.id))
        .filter(CatalogItem.id.in_(db.session.query(ids.c.id)))
        .group_by(CatalogItem.licenca_origem)
        .all()
    )
    com_sugestao = (
        db.session.query(func.count(CatalogItem.id))
        .filter(
            CatalogItem.id.in_(db.session.query(ids.c.id)), CatalogItem.licenca_sugestao.isnot(None)
        )
        .scalar()
    )
    return {
        "fichas": {"personagens": int(personagens or 0), "com_ficha": int(com_ficha or 0)},
        "licenca": {o: int(por_origem.get(o, 0)) for o in LICENCA_ORIGENS},
        "com_sugestao": int(com_sugestao or 0),
    }


def paginar(query: Any, pagina: int, por_pagina: int = POR_PAGINA) -> tuple[Any, dict]:
    """Aplica a página à consulta e devolve ``(consulta, {total, pagina, paginas, por_pagina})``."""
    total = query.order_by(None).count()
    paginas = max(1, math.ceil(total / por_pagina))
    pagina = min(max(1, pagina), paginas)
    recorte = query.offset((pagina - 1) * por_pagina).limit(por_pagina)
    return recorte, {"total": total, "pagina": pagina, "paginas": paginas, "por_pagina": por_pagina}


# ── lote ────────────────────────────────────────────────────────────────────────────────────────


def _ids_validos(ids: Any) -> list[int]:
    if not isinstance(ids, list) or not ids:
        raise LoteError("ids", "Escolha ao menos um.")
    try:
        return list(dict.fromkeys(int(i) for i in ids))
    except (TypeError, ValueError) as exc:
        raise LoteError("ids", "Lista inválida.") from exc


def lote_de_produtos(ids: Any, acao: str) -> dict:
    """Inativa, ativa ou exclui vários produtos numa transação.

    ``inativar`` põe inativo (não inverte: o lote antigo chamava o "trocar situação" produto a
    produto, e um já inativo voltava a ficar ativo). Id que não existe é ignorado e contado.

    Returns:
        ``{"feitos": int, "ignorados": int}``.
    """
    if acao not in ACOES_DE_PRODUTO:
        raise LoteError("acao", "Ação desconhecida.")
    pedidos = _ids_validos(ids)
    itens = CatalogItem.query.filter(CatalogItem.id.in_(pedidos)).all()
    arquivos: list[str] = []
    for item in itens:
        if acao == "excluir":
            arquivos += [img.url for img in item.images]
            arquivos += [c.photo_url for c in item.characters if c.photo_url]
            audit("delete", "CatalogItem", item.id, item.name, "Produto excluído em lote")
            db.session.delete(item)
        else:
            ativo = acao == "ativar"
            if item.is_active != ativo:
                item.is_active = ativo
                audit(
                    "edit",
                    "CatalogItem",
                    item.id,
                    item.name,
                    f"Produto marcado como {'ativo' if ativo else 'inativo'} em lote",
                )
    db.session.commit()
    # Arquivo só sai do disco depois do commit: se a transação falhar, as fotos continuam lá.
    for url in arquivos:
        delete_file(url)
    return {"feitos": len(itens), "ignorados": len(pedidos) - len(itens)}


def lote_de_personagens(ids: Any, acao: str) -> dict:
    """Inativa, ativa ou exclui vários personagens numa transação. Mesmo contrato do lote de produtos."""
    if acao not in ACOES_DE_PERSONAGEM:
        raise LoteError("acao", "Ação desconhecida.")
    pedidos = _ids_validos(ids)
    personagens = CatalogCharacter.query.filter(CatalogCharacter.id.in_(pedidos)).all()
    arquivos: list[str] = []
    for personagem in personagens:
        if acao == "excluir":
            if personagem.photo_url:
                arquivos.append(personagem.photo_url)
            audit(
                "delete",
                "CatalogCharacter",
                personagem.id,
                personagem.name,
                "Personagem excluído em lote",
            )
            db.session.delete(personagem)
        else:
            personagem.is_active = acao == "ativar"
    db.session.commit()
    for url in arquivos:
        delete_file(url)
    return {"feitos": len(personagens), "ignorados": len(pedidos) - len(personagens)}
