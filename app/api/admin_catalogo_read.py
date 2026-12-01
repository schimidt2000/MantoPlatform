"""Endpoints de LEITURA da gestão de catálogo (feature 169, US6 — Cauda Administrativa).

Reusa, sem duplicar, `app.admin.catalog_ops`. Gate `require_superadmin` reimplementado.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user
from sqlalchemy.orm import selectinload

from app.admin import catalog_lote_ops, catalog_ops
from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.constants import RoleName
from app.models import CatalogCategory, CatalogCharacter, CatalogItem


def _has_role(*names: str) -> bool:
    upper = [n.upper() for n in names]
    return any(r.name.upper() in upper for r in current_user.roles)


def _require_superadmin() -> Any:
    if not _has_role(RoleName.SUPERADMIN):
        return json_error("Sem permissão", 403)
    return None


def _item_summary(item: CatalogItem) -> dict:
    # Desempate explícito pelo `id`: quando dois personagens têm o mesmo `position`, o `sorted`
    # é estável e preservava a ordem em que o banco devolveu — que muda conforme o plano de
    # consulta. A ordem da tela não pode depender disso (feature 300).
    characters = sorted(item.characters, key=lambda c: (c.position, c.id))
    # Reverso da página própria (feature 209): este item é a página de algum personagem?
    as_char = item.as_character
    return {
        "id": item.id,
        "name": item.name,
        "slug": item.slug,
        "is_active": item.is_active,
        "cover_url": item.cover_image.url if item.cover_image else None,
        # Licença do tema (feature 365): a mesma marcação da tela de marketing, agora no produto.
        # A regra de quem muda o quê continua em `comando_ops.marcar_licenca`.
        "licenca_origem": item.licenca_origem,
        "liberado_anuncio": item.liberado_anuncio,
        "licenca_sugestao": item.licenca_sugestao,
        "licenca_sugestao_motivo": item.licenca_sugestao_motivo,
        # Por `id`, explícito: `categories` não declara `order_by`, e com o carregamento antecipado
        # a ordem deixaria de ser a que o banco entregava item a item. Medido no espelho: por `id`
        # reproduz EXATAMENTE a ordem que a produção servia (0 de 458 produtos mudam) — a
        # alfabética mudaria 123 (feature 300, revisão pré-deploy).
        "category_names": [c.name for c in sorted(item.categories, key=lambda c: c.id)],
        # Cobertura de fichas do elenco — o "termômetro" do gerenciador.
        "characters_total": len(characters),
        "characters_com_ficha": sum(1 for c in characters if c.figurino_sheet_id),
        # "tema" (tem elenco) x "avulso" (se contrata sozinho). Não é uma coluna: o tipo de um
        # item É a presença de elenco. Vem explícito no payload porque essa distinção era
        # invisível na tela e é justamente a que confundia quem organiza o catálogo (fase 1).
        "kind": "tema" if characters else "avulso",
        # Ficha do item avulso (fase 1). Num tema é sempre null — lá a ficha é de cada personagem.
        "figurino_sheet_id": item.figurino_sheet_id,
        "figurino_sheet_name": (
            item.figurino_sheet.character_name if item.figurino_sheet else None
        ),
        "parte_de_tema": (
            {"tema_id": as_char.catalog_item_id, "tema_name": as_char.tema.name}
            if as_char
            else None
        ),
        "characters": [
            {
                "id": c.id,
                "name": c.name,
                "photo_url": c.photo_url,
                "figurino_sheet_id": c.figurino_sheet_id,
                "is_active": c.is_active,
            }
            for c in characters
        ],
    }


@api_bp.route("/admin/catalogo")
@api_login_required
def api_admin_catalogo_list() -> Any:
    """Lista/filtra produtos do catálogo (feature 169)."""
    denied = _require_superadmin()
    if denied:
        return denied
    categoria_id = request.args.get("categoria", "").strip()
    filtrada = catalog_lote_ops.filtrar_itens(
        q=request.args.get("q", "").strip(),
        categoria_id=int(categoria_id) if categoria_id.isdigit() else None,
        status=request.args.get("status", "todos").strip(),
        licenca=request.args.get("licenca") or None,
        anuncio=request.args.get("anuncio") or None,
        so_sugestao=request.args.get("sugestao") == "1",
    )

    # Carrega de uma vez o que `_item_summary` pede item a item. Sem isto são 4 a 6 consultas por
    # produto — 1.846 numa abertura, medido no espelho. A mais cara é a capa: `cover_image` é
    # property sobre `images[0]`, então pedir a capa carrega a coleção INTEIRA de fotos do produto.
    query = filtrada.options(
        selectinload(CatalogItem.images),
        selectinload(CatalogItem.characters),
        selectinload(CatalogItem.categories),
        selectinload(CatalogItem.figurino_sheet),
        selectinload(CatalogItem.as_character).selectinload(CatalogCharacter.tema),
    ).order_by(CatalogItem.name.asc(), CatalogItem.id.asc())

    # Feature 365: com `pagina`, vem uma página de 60 e os totais do recorte inteiro. Sem `pagina`
    # vem tudo, como sempre: Árvore e Personagens usam a lista como fonte do "mover para" e do
    # "usar em outro tema", e uma página esconderia o tema de destino.
    paginacao: dict = {}
    if request.args.get("pagina"):
        query, paginacao = catalog_lote_ops.paginar(
            query, request.args.get("pagina", 1, type=int) or 1
        )
    items = query.all()
    categories = CatalogCategory.query.order_by(CatalogCategory.name.asc()).all()
    return jsonify(
        {
            "items": [_item_summary(i) for i in items],
            "categories": [{"id": c.id, "name": c.name} for c in categories],
            "resumo": catalog_lote_ops.totais_do_recorte(filtrada),
            # Só o Superadmin chega aqui, e é ele quem libera tema licenciado para anúncio.
            "pode_liberar_licenciado": True,
            **paginacao,
        }
    )


@api_bp.route("/admin/catalogo/categorias")
@api_login_required
def api_admin_catalogo_categorias() -> Any:
    """Só as categorias, para o seletor do formulário de edição (feature 300).

    O formulário chamava a listagem inteira — 458 produtos com todo o elenco, 199 KB — para
    desenhar 39 opções. O caminho já existia para `POST` (criar categoria) e o gate é o mesmo.

    Devolve TODAS as categorias, inclusive as sem produto ativo: o formulário precisa poder
    escolher qualquer uma. É o que distingue este endpoint do público `/api/catalogo/categorias`,
    que filtra por categoria com item ativo.

    Returns:
        ``{"categories": [{"id": int, "name": str}]}``, em ordem alfabética.
    """
    denied = _require_superadmin()
    if denied:
        return denied
    categories = CatalogCategory.query.order_by(CatalogCategory.name.asc()).all()
    return jsonify({"categories": [{"id": c.id, "name": c.name} for c in categories]})


@api_bp.route("/admin/catalogo/<int:item_id>")
@api_login_required
def api_admin_catalogo_detail(item_id: int) -> Any:
    """Detalhe de um produto do catálogo, para o formulário de edição (feature 169)."""
    denied = _require_superadmin()
    if denied:
        return denied
    item = CatalogItem.query.get(item_id)
    if item is None:
        return json_error("Produto não encontrado", 404)
    # Sanitiza TAMBÉM na leitura: o RichTextEditor injeta este valor via innerHTML no app
    # interno, e descrições legadas (import WooCommerce / textarea antiga) nunca passaram
    # pelo nh3 — sem isto, HTML sujo no banco executaria na sessão do superadmin ao abrir
    # a edição. A gravação continua sanitizando (fonte de verdade limpa na primeira edição).
    from app.admin.catalog_ops import _sanitize_description

    return jsonify(
        {
            "id": item.id,
            "name": item.name,
            "description": _sanitize_description(item.short_description_html) or "",
            "tags": item.tags_list,
            "is_active": item.is_active,
            "category_ids": [c.id for c in item.categories],
            "video_url": item.video_url,
            # Ficha própria do item avulso (fase 1) — o formulário mostra o campo só quando o
            # item não tem elenco, porque num tema a ficha pertence a cada personagem.
            "figurino_sheet_id": item.figurino_sheet_id,
            "figurino_sheet_name": (
                item.figurino_sheet.character_name if item.figurino_sheet else None
            ),
            "images": [
                {"id": img.id, "url": img.url, "position": img.position} for img in item.images
            ],
            "characters": [
                {
                    "id": c.id,
                    "name": c.name,
                    "slug": c.slug,
                    "photo_url": c.photo_url,
                    "video_url": c.video_url,
                    "figurino_sheet_id": c.figurino_sheet_id,
                    "position": c.position,
                    "is_active": c.is_active,
                    "own_item": (
                        {
                            "id": c.own_item.id,
                            "name": c.own_item.name,
                            "slug": c.own_item.slug,
                            "is_active": c.own_item.is_active,
                        }
                        if c.own_item
                        else None
                    ),
                }
                for c in sorted(item.characters, key=lambda c: c.position)
            ],
        }
    )


@api_bp.route("/admin/catalogo/personagens")
@api_login_required
def api_admin_catalogo_personagens() -> Any:
    """Personagens do catálogo por identidade (a ficha), com os temas em que cada um aparece."""
    denied = _require_superadmin()
    if denied:
        return denied
    from app.admin import catalog_character_ops

    return jsonify(catalog_character_ops.list_catalog_characters())


@api_bp.route("/admin/catalogo/personagens/fotos-perdidas")
@api_login_required
def api_admin_catalogo_fotos_perdidas() -> Any:
    """Quantos personagens apontam para foto que não existe no disco, e quantos têm como refazer."""
    denied = _require_superadmin()
    if denied:
        return denied
    from app.admin import catalog_foto_ops

    return jsonify(catalog_foto_ops.resumo_das_fotos_perdidas())


@api_bp.route("/admin/catalogo/tags")
@api_login_required
def api_admin_catalogo_tags() -> Any:
    """Todas as tags já usadas em algum produto do catálogo — para autocomplete do chip input."""
    denied = _require_superadmin()
    if denied:
        return denied
    return jsonify({"tags": catalog_ops.all_tags()})
