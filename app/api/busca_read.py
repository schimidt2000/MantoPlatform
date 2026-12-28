"""Busca geral (feature 395): `GET /api/busca?q=`.

Um endpoint para todos os papéis. Não há 403: quem está logado busca, e recebe só os tipos do papel
efetivo dele (com "Ver como" ligado, os do papel simulado). O que cada tipo deixa ver e por quais
colunas casa está em `app/busca/` — aqui só se monta o leitor e se serializa.
"""

from __future__ import annotations

from typing import Any

from flask import jsonify, request, session
from flask_login import current_user

from app.api import api_bp
from app.api_utils import api_login_required
from app.busca import acesso, busca_ops
from app.conversas import configuracao


@api_bp.route("/busca", methods=["GET"])
@api_login_required
def api_busca() -> Any:
    """Resultados da busca geral para o termo `q`, agrupados por tipo."""
    leitor = acesso.ler_leitor(
        current_user,
        session.get("impersonate_role"),
        configuracao.canais_ligados(),
    )
    return jsonify(busca_ops.buscar(request.args.get("q"), leitor))
