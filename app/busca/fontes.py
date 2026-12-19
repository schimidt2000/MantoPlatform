"""O registro das fontes da busca geral (feature 395), na ordem em que os grupos desempatam.

Tipo novo = uma ``Fonte`` nova num ``fontes_*`` e uma linha aqui. O ``busca_ops`` lê ``FONTES`` na
hora da busca, então a ordem daqui é a ordem dos ``tipos`` da resposta.
"""

from __future__ import annotations

from app.busca.base import Fonte
from app.busca.fontes_acervo import FIGURINOS, FORNECEDORES, PEDIDOS, TEMAS
from app.busca.fontes_eventos import EVENTOS
from app.busca.fontes_pessoas import CLIENTES, TALENTOS, USUARIOS
from app.busca.fontes_venda import CONVERSAS, ORCAMENTOS, PRE_CONTRATOS

FONTES: tuple[Fonte, ...] = (
    EVENTOS,
    CLIENTES,
    TALENTOS,
    FIGURINOS,
    ORCAMENTOS,
    PRE_CONTRATOS,
    CONVERSAS,
    TEMAS,
    FORNECEDORES,
    USUARIOS,
    PEDIDOS,
)
