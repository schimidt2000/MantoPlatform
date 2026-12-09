"""Cotação do cartão de crédito (feature 382) — quanto a cliente paga de 1x a 12x, sem criar link.

A taxa da operadora é sempre da cliente e não há parcela sem juros (dono, 08/12/2026). A conta parte do valor
que a Manto quer receber e acha o que a cliente paga::

    total = valor ÷ (1 − taxa)        parcela = total ÷ n, ao centavo PARA CIMA        total mostrado = parcela × n

A InfinitePay não publica a fórmula do repasse. A divisão era a premissa da spec (a Manto recebe o valor inteiro)
e o dono conferiu no app em 09/12/2026: R$ 2.000,00 dão 1x de R$ 2.087,69 e 12x de R$ 199,99 — a divisão, com a
parcela arredondada para cima (o arredondamento comum daria 2.087,68 e 199,98). Para cima, a Manto nunca recebe
menos que o valor. A conta mora só em `total_com_taxa` e `cotar`: se a operadora mudar, troca-se aqui.

A tabela de taxas é um bloco do ``pricing_config`` (``cartao.taxas``, doze percentuais, índice 0 = 1x), no molde
do coral (feature 362): `normalizar` na leitura (bloco ausente ou estragado volta ao padrão inteiro) e `validar`
na gravação (erro por campo). O módulo não importa Flask nem fala com a operadora (Princípio III).
"""

from __future__ import annotations

from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal, InvalidOperation
from typing import Any

from app.money import format_brl, parse_brl

PARCELAS_MAX = 12
#: Plano "Em 1 dia útil", link de pagamento e venda online, lido em 08/12/2026 de
#: `infinitepay.io/.well-known/taxas.md`. Índice 0 = à vista (1x).
TAXAS_PADRAO: list[float] = [
    4.2,
    6.09,
    7.01,
    7.91,
    8.8,
    9.67,
    12.59,
    13.42,
    14.25,
    15.06,
    15.87,
    16.66,
]
TAXA_MIN = Decimal("0.01")
TAXA_MAX = Decimal("49.99")
#: Teto de sanidade do valor cotado: acima disso é erro de digitação, não venda.
VALOR_MAX = Decimal("1000000")
_CENTAVO = Decimal("0.01")
_CEM = Decimal("100")

MSG_VALOR = "Informe um valor maior que zero."
MSG_VALOR_ALTO = "Informe um valor de até R$ 1.000.000,00."
MSG_TAXA = "Informe a taxa em %, de 0,01 a 49,99."
MSG_TABELA = "A tabela tem doze taxas, de 1x a 12x."
MSG_REVISE = "Revise as taxas do cartão."


class ValorInvalido(Exception):
    """O valor a cotar veio ausente, ilegível, zero, negativo ou acima do teto."""

    def __init__(self, message: str = MSG_VALOR) -> None:
        super().__init__(message)
        self.message = message
        self.fields = {"valor": message}


class CartaoConfigInvalida(Exception):
    """A tabela de taxas enviada pela tela foi recusada; ``fields`` aponta cada campo (``cartao.taxas.<n>``)."""

    def __init__(self, fields: dict[str, str]) -> None:
        super().__init__(MSG_REVISE)
        self.message = MSG_REVISE
        self.fields = fields


# ── tabela de taxas ─────────────────────────────────────────────────────────────────────────────


def padrao() -> dict:
    """O bloco ``cartao`` de quem nunca gravou a tabela."""
    return {"taxas": list(TAXAS_PADRAO)}


def _taxa(raw: Any) -> Decimal | None:
    """Um percentual aceito (0,01 a 49,99, duas casas) ou ``None``. ``bool`` é recusado: ``True`` viraria 1%."""
    if raw is None or isinstance(raw, bool):
        return None
    try:
        taxa = Decimal(str(raw).strip().replace(",", "."))
    except (InvalidOperation, ValueError):
        return None
    if not taxa.is_finite():
        return None
    taxa = taxa.quantize(_CENTAVO, rounding=ROUND_HALF_UP)
    return taxa if TAXA_MIN <= taxa <= TAXA_MAX else None


def _taxas_limpas(raw: Any) -> tuple[list[float] | None, dict[str, str]]:
    """Lê o bloco e devolve ``(taxas, erros)``; ``taxas`` é ``None`` quando há erro."""
    lista = raw.get("taxas") if isinstance(raw, dict) else None
    if not isinstance(lista, list) or len(lista) != PARCELAS_MAX:
        return None, {"cartao.taxas": MSG_TABELA}
    erros: dict[str, str] = {}
    taxas: list[float] = []
    for posicao, item in enumerate(lista, start=1):
        taxa = _taxa(item)
        if taxa is None:
            erros[f"cartao.taxas.{posicao}"] = MSG_TAXA
        else:
            taxas.append(float(taxa))
    return (None, erros) if erros else (taxas, {})


def normalizar(raw: Any) -> dict:
    """Bloco lido do banco → bloco utilizável. Ausente ou com qualquer defeito: a tabela padrão INTEIRA.

    Não se conserta item a item: uma tabela com onze taxas boas e uma inventada cotaria errado em silêncio.
    """
    taxas, _ = _taxas_limpas(raw)
    return {"taxas": taxas} if taxas is not None else padrao()


def validar(raw: Any) -> dict:
    """Corpo da tela → bloco limpo.

    Raises:
        CartaoConfigInvalida: com ``fields`` por taxa (``cartao.taxas.3``) ou ``cartao.taxas`` para a lista.
    """
    taxas, erros = _taxas_limpas(raw)
    if taxas is None:
        raise CartaoConfigInvalida(erros)
    return {"taxas": taxas}


# ── cotação ─────────────────────────────────────────────────────────────────────────────────────


def ler_valor(raw: Any) -> Decimal:
    """O valor a cotar, em reais: aceita ``2000``, ``2000.00`` e ``2.000,00``.

    Raises:
        ValorInvalido: ausente, ilegível, zero, negativo ou acima de `VALOR_MAX`.
    """
    texto = str(raw).strip() if raw is not None else ""
    if not texto:
        raise ValorInvalido()
    valor: Decimal | None
    if "," in texto:
        valor = parse_brl(texto)
    else:
        try:
            valor = Decimal(texto)
        except (InvalidOperation, ValueError):
            valor = None
    if valor is None or not valor.is_finite():
        raise ValorInvalido()
    valor = valor.quantize(_CENTAVO, rounding=ROUND_HALF_UP)
    if valor <= 0:
        raise ValorInvalido()
    if valor > VALOR_MAX:
        raise ValorInvalido(MSG_VALOR_ALTO)
    return valor


def total_com_taxa(valor: Decimal, taxa_pct: Decimal) -> Decimal:
    """O que a cliente paga para a Manto receber ``valor`` (sem arredondar). A ÚNICA fórmula do repasse."""
    return valor / (1 - taxa_pct / _CEM)


def cotar(valor: Decimal, taxas: list) -> list[dict]:
    """As linhas da cotação, de 1x até o tamanho da tabela.

    Args:
        valor: Quanto a Manto quer receber, em reais (``Decimal`` ou ``int``; ``float`` é recusado).
        taxas: Percentuais por número de parcelas, índice 0 = 1x.

    Returns:
        Uma linha por parcelamento: ``{"parcelas", "taxa_pct", "parcela", "total"}``, com ``total`` igual a
        ``parcela × parcelas`` para a soma fechar com o que a cliente lê.

    Raises:
        TypeError: ``valor`` em ``float`` — dinheiro em ponto flutuante é como o centavo some.
    """
    if isinstance(valor, float) or not isinstance(valor, (Decimal, int)):
        raise TypeError("Dinheiro nunca em float — use Decimal (Princípio IX).")
    base = Decimal(valor)
    linhas: list[dict] = []
    for parcelas, taxa in enumerate(taxas, start=1):
        bruto = total_com_taxa(base, Decimal(str(taxa)))
        # Para cima, como a operadora faz: com o arredondamento comum a Manto receberia centavos a menos.
        parcela = (bruto / parcelas).quantize(_CENTAVO, rounding=ROUND_CEILING)
        linhas.append(
            {
                "parcelas": parcelas,
                "taxa_pct": float(taxa),
                "parcela": parcela,
                "total": parcela * parcelas,
            }
        )
    return linhas


def mensagem(valor: Decimal, linhas: list[dict]) -> str:
    """O texto que a equipe copia para o WhatsApp (Princípio XV: tom de conversa, não de tela)."""
    corpo = []
    for linha in linhas:
        texto = f"{linha['parcelas']}x de {format_brl(linha['parcela'], prefix=True)}"
        if linha["parcelas"] > 1:
            texto += f" (total {format_brl(linha['total'], prefix=True)})"
        corpo.append(texto)
    return (
        f"No cartão de crédito, {format_brl(valor, prefix=True)} ficam assim:\n\n"
        + "\n".join(corpo)
        + "\n\nOs valores já incluem a taxa da operadora do cartão. O valor exato aparece na hora do pagamento."
    )
