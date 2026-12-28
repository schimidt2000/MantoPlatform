"""Núcleo da busca geral (feature 395): junta as fontes que o leitor recebe numa resposta só.

Puro: não lê ``flask.request`` nem a sessão. Quem chama (``app/api/busca_read.py``) entrega o termo
e o ``Leitor``. Só lê o banco; não grava nada, nem o termo em log.
"""

from __future__ import annotations

import logging
from typing import Any

from app import db
from app.busca import fontes, texto
from app.busca.acesso import Leitor
from app.busca.base import POR_GRUPO

logger = logging.getLogger(__name__)


def buscar(bruto: str | None, leitor: Leitor) -> dict[str, Any]:
    """A resposta de ``GET /api/busca``: os tipos do leitor e os grupos que têm resultado.

    Tipo que o leitor não recebe não aparece em ``tipos`` nem em ``grupos``: para ele, "não existe"
    e "existe, mas não é seu" são a mesma resposta.
    """
    termo = texto.ler_termo(bruto)
    permitidas = [fonte for fonte in fontes.FONTES if fonte.pode(leitor)]
    resposta: dict[str, Any] = {
        "q": termo.bruto,
        "minimo": texto.MINIMO,
        "tipos": [fonte.tipo for fonte in permitidas],
        "grupos": [],
    }
    if not termo.consultavel:
        return resposta

    achados: list[tuple[int, int, dict[str, Any]]] = []
    for posicao, fonte in enumerate(permitidas):
        # Termo em forma de data só consulta quem tem um dia: "22/08" não é nome nem telefone.
        if termo.data and not fonte.aceita_data:
            continue
        if termo.so_evento and not fonte.tem_numero:
            continue
        try:
            # Savepoint: a consulta de uma fonte que estoura não derruba a transação das outras.
            with db.session.begin_nested():
                itens, total = fonte.buscar(termo, leitor, POR_GRUPO)
        except Exception:  # noqa: BLE001 — uma fonte fora do ar não pode apagar as outras
            # O termo fica fora do log de propósito (não se guarda o que a pessoa digitou).
            logger.warning("[busca] fonte %s falhou", fonte.tipo, exc_info=True)
            continue
        if not itens:
            continue
        melhor = min(item["qualidade"] for item in itens)
        grupo = {
            "tipo": fonte.tipo,
            "rotulo": fonte.rotulo,
            "melhor": melhor,
            "total": total,
            "ver_todos": fonte.ver_todos(termo, leitor),
            "itens": itens,
        }
        achados.append((melhor, posicao, grupo))
    # O grupo do melhor acerto vem primeiro; no empate, a ordem do registro.
    achados.sort(key=lambda achado: achado[:2])
    resposta["grupos"] = [grupo for _melhor, _posicao, grupo in achados]
    return resposta
