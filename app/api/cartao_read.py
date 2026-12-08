"""Endpoint de LEITURA da cotação do cartão (feature 382).

RBAC: COMERCIAL, FINANCEIRO ou SUPERADMIN, pelo papel real, conferido no início da view. São os papéis que já
veem o dinheiro da venda: a Comercial e o Superadmin cotam na calculadora, e o Financeiro chega pela página do
evento. Módulo próprio, e não `orcamento_read`, porque o `_require_vendas` de lá recusa o Financeiro.

A conta e a tabela de taxas moram em `app/orcamento/cartao.py`; aqui só se valida o papel, lê-se o valor e
serializa-se. A cotação não grava nada e não fala com a operadora.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.constants import RoleName
from app.orcamento import cartao
from app.orcamento import settings as _cfg

_PAPEIS = (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN)


def _pode_cotar() -> bool:
    permitidos = {str(p).upper() for p in _PAPEIS}
    return any(r.name.upper() in permitidos for r in current_user.roles)


@api_bp.route("/cartao/cotacao")
@api_login_required
def api_cartao_cotacao() -> Any:
    """Quanto a cliente paga no cartão, de 1x a 12x, para a Manto receber `?valor=` (em reais).

    Returns:
        `{"valor", "linhas": [{"parcelas", "taxa_pct", "parcela", "total"}], "mensagem"}`; 400 com
        `fields.valor` quando o valor é ausente, ilegível, zero, negativo ou acima do teto.
    """
    if not _pode_cotar():
        return json_error("Sem permissão", 403)
    try:
        valor = cartao.ler_valor(request.args.get("valor"))
    except cartao.ValorInvalido as exc:
        return json_error(exc.message, 400, fields=exc.fields)
    linhas = cartao.cotar(valor, _cfg.load()["cartao"]["taxas"])
    return jsonify(
        {
            "valor": float(valor),
            "linhas": [
                {
                    "parcelas": linha["parcelas"],
                    "taxa_pct": linha["taxa_pct"],
                    "parcela": float(linha["parcela"]),
                    "total": float(linha["total"]),
                }
                for linha in linhas
            ],
            "mensagem": cartao.mensagem(valor, linhas),
        }
    )
