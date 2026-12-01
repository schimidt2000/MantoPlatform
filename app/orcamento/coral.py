"""Coral terceirizado (feature 362) — pacote fechado do fornecedor vendido pela calculadora.

O fornecedor cobra por cantor + um valor fixo de produtor e diretor, com mínimo e máximo de cantores; a parte
técnica (microfone e pedestal por cantor, mais os retornos — orçamento do técnico de som da casa) é ou da
contratante ou nossa. Preço = custo × markup próprio do coral, UM valor por apresentação: não escala com a
duração, não passa pelo markup da fórmula e não conta no noturno, no coordenador nem na van (é terceirizado —
decisões do dono em 24/11/2026, `specs/362-coral-terceirizado/spec.md`).

Na conta do orçamento o coral é PARTE FIXA, como o produto de tabela da 309 (`quote_ops` soma os dois em
`produtos_total`, que a régua de duração do evento já trata como "não escala").

Puro: sem `flask.request`, sem banco.
"""

from __future__ import annotations

import copy
import math
from decimal import ROUND_HALF_UP, Decimal
from typing import Any

MARKUP_MIN = 1.0
MARKUP_MAX = 6.0
CANTORES_LIMITE = 100  # sanidade do mínimo/máximo editáveis
_DINHEIRO_MAX = 100_000.0
_CENTAVO = Decimal("0.01")

TECNICA_NOSSA = "manto"
TECNICA_CONTRATANTE = "cliente"

# Valores do pedido (24/11/2026): fornecedor 600/cantor + 3.500 de produtor e diretor, 8 a 14 cantores; técnica
# do Panda 100 (microfone) + 40 (pedestal) por cantor e 3 retornos de 180; markup 2,5 sobre tudo.
CORAL_PADRAO: dict = {
    "ativo": True,
    "cache_por_cantor": 600.0,
    "fixo_producao": 3500.0,
    "min_cantores": 8,
    "max_cantores": 14,
    "markup": 2.5,
    "microfone": 100.0,
    "pedestal": 40.0,
    "retorno": 180.0,
    "retornos_qtd": 3,
}
_DINHEIRO = ("cache_por_cantor", "fixo_producao", "microfone", "pedestal", "retorno")
_INTEIROS = ("min_cantores", "max_cantores", "retornos_qtd")

ROTULO = "Coral"


class CoralInvalido(Exception):
    """A seleção do coral não pode ser vendida (fora dos limites, coral desligado)."""

    def __init__(self, mensagem: str) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem


class CoralConfigInvalida(Exception):
    """Corpo da tela de Configurações de Preços com o bloco do coral inválido (``fields`` por campo)."""

    def __init__(self, fields: dict[str, str]) -> None:
        super().__init__("Tabela do coral inválida.")
        self.message = "Tabela do coral inválida."
        self.fields = fields


def _q(valor: Decimal) -> float:
    """Dinheiro com 2 casas, HALF_UP (Princípio IX) — `round()` do Python arredonda ao par."""
    return float(valor.quantize(_CENTAVO, rounding=ROUND_HALF_UP))


def _fmt_brl(valor: float) -> str:
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _num(valor: float) -> str:
    return f"{float(valor):g}".replace(".", ",")


def _dinheiro(raw: Any) -> float | None:
    """Número finito, >= 0 e dentro do teto de sanidade; string BR aceita ("1.200,50"). ``None`` = inválido."""
    if isinstance(raw, bool):
        return None
    if isinstance(raw, str):
        texto = raw.strip().replace("R$", "").strip()
        if "," in texto:
            texto = texto.replace(".", "").replace(",", ".")
        try:
            raw = float(texto)
        except ValueError:
            return None
    if (
        not isinstance(raw, (int, float))
        or not math.isfinite(raw)
        or raw < 0
        or raw > _DINHEIRO_MAX
    ):
        return None
    return float(raw)


def _inteiro(raw: Any) -> int | None:
    if isinstance(raw, bool):
        return None
    try:
        valor = float(raw)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(valor) or valor != int(valor) or valor < 0 or valor > CANTORES_LIMITE:
        return None
    return int(valor)


def _markup(raw: Any) -> float | None:
    valor = _dinheiro(raw)
    if valor is None or not (MARKUP_MIN <= valor <= MARKUP_MAX):
        return None
    return valor


# ── tabela de preços ────────────────────────────────────────────────────────────────────────────
def normalizar(raw: Any) -> dict:
    """Bloco salvo → bloco limpo, campo a campo: campo ausente ou inválido volta ao padrão (nunca preço 0
    em silêncio). Roda dentro do ``try`` de `settings.load()`: nada aqui indexa sem conferir o tipo."""
    limpo = copy.deepcopy(CORAL_PADRAO)
    if not isinstance(raw, dict):
        return limpo
    if isinstance(raw.get("ativo"), bool):
        limpo["ativo"] = raw["ativo"]
    for campo in _DINHEIRO:
        valor = _dinheiro(raw.get(campo))
        if valor is not None:
            limpo[campo] = valor
    for campo in _INTEIROS:
        valor = _inteiro(raw.get(campo))
        if valor is not None:
            limpo[campo] = valor
    markup = _markup(raw.get("markup"))
    if markup is not None:
        limpo["markup"] = markup
    if limpo["min_cantores"] < 1 or limpo["min_cantores"] > limpo["max_cantores"]:
        limpo["min_cantores"] = CORAL_PADRAO["min_cantores"]
        limpo["max_cantores"] = CORAL_PADRAO["max_cantores"]
    return limpo


def validar(raw: Any) -> dict:
    """Corpo da tela → bloco limpo. Preço errado é dinheiro ao vivo na calculadora: cada campo tem regra e o
    erro nomeia o campo (``coral.<campo>``).

    Raises:
        CoralConfigInvalida: com ``fields`` por campo.
    """
    if not isinstance(raw, dict):
        raise CoralConfigInvalida({"coral": "bloco inválido"})
    erros: dict[str, str] = {}
    limpo: dict = {"ativo": bool(raw.get("ativo", True))}
    for campo in _DINHEIRO:
        valor = _dinheiro(raw.get(campo))
        if valor is None:
            erros[f"coral.{campo}"] = "valor em reais, de 0 a 100.000"
        else:
            limpo[campo] = valor
    for campo in _INTEIROS:
        valor = _inteiro(raw.get(campo))
        if valor is None:
            erros[f"coral.{campo}"] = f"número inteiro de 0 a {CANTORES_LIMITE}"
        else:
            limpo[campo] = valor
    markup = _markup(raw.get("markup"))
    if markup is None:
        erros["coral.markup"] = (
            f"markup entre {_num(MARKUP_MIN)} e {_num(MARKUP_MAX)} (coeficiente)"
        )
    else:
        limpo["markup"] = markup
    if "min_cantores" in limpo and limpo["min_cantores"] < 1:
        erros["coral.min_cantores"] = "pelo menos 1 cantor"
    if (
        "min_cantores" in limpo
        and "max_cantores" in limpo
        and limpo["min_cantores"] > limpo["max_cantores"]
    ):
        erros["coral.min_cantores"] = "o mínimo não pode passar do máximo"
    if erros:
        raise CoralConfigInvalida(erros)
    return limpo


# ── venda ───────────────────────────────────────────────────────────────────────────────────────
def aplicar(selecao: Any, cfg: dict) -> dict | None:
    """O coral do payload, precificado pela tabela viva — ou ``None`` sem coral (chave ausente = conta de hoje).

    ``selecao`` = ``{"cantores": int, "tecnica": "manto" | "cliente"}`` (o snapshot congelado tem as mesmas
    chaves, então "Recalcular" reaplica a tabela vigente).

    Raises:
        CoralInvalido: coral desligado na tabela ou cantores fora do mínimo/máximo.
    """
    if not isinstance(selecao, dict):
        return None
    tabela = normalizar(cfg.get("coral"))
    if not tabela["ativo"]:
        raise CoralInvalido(
            "O coral está desligado na tabela de preços — remova-o do orçamento ou peça ao Superadmin para religá-lo."
        )
    minimo, maximo = tabela["min_cantores"], tabela["max_cantores"]
    cantores = _inteiro(selecao.get("cantores"))
    if cantores is None or not (minimo <= cantores <= maximo):
        raise CoralInvalido(f"O coral vai de {minimo} a {maximo} cantores.")
    tecnica = (
        TECNICA_CONTRATANTE if selecao.get("tecnica") == TECNICA_CONTRATANTE else TECNICA_NOSSA
    )

    d = {k: Decimal(str(tabela[k])) for k in (*_DINHEIRO, "markup")}
    n = Decimal(cantores)
    cantores_valor = n * d["cache_por_cantor"]
    tecnica_valor = Decimal("0")
    if tecnica == TECNICA_NOSSA:
        tecnica_valor = (
            n * (d["microfone"] + d["pedestal"]) + Decimal(tabela["retornos_qtd"]) * d["retorno"]
        )
    custo = cantores_valor + d["fixo_producao"] + tecnica_valor
    return {
        "cantores": cantores,
        "tecnica": tecnica,
        "cantores_valor": _q(cantores_valor),
        "fixo_producao": _q(d["fixo_producao"]),
        "tecnica_valor": _q(tecnica_valor),
        "retornos_qtd": tabela["retornos_qtd"],
        "custo": _q(custo),
        "markup": float(tabela["markup"]),
        "preco": _q(custo * d["markup"]),
    }


def preco(coral: dict | None) -> float:
    return float(coral["preco"]) if coral else 0.0


# ── exibição ────────────────────────────────────────────────────────────────────────────────────
def _titulo(coral: dict) -> str:
    return f"{ROTULO} — {coral['cantores']} cantores"


def linha_da_memoria(coral: dict) -> dict:
    """Linha tipo ``produto`` (parte fixa, igual nas 4 colunas) com a conta do custo no detalhe."""
    partes = [
        f"{coral['cantores']} × {_fmt_brl(coral['cantores_valor'] / coral['cantores'])}",
        f"produção {_fmt_brl(coral['fixo_producao'])}",
    ]
    if coral["tecnica"] == TECNICA_NOSSA:
        partes.append(f"técnica {_fmt_brl(coral['tecnica_valor'])}")
    else:
        partes.append("técnica da contratante")
    detalhe = (
        " + ".join(partes)
        + f" = custo {_fmt_brl(coral['custo'])} × markup {_num(coral['markup'])} · uma apresentação"
    )
    return {
        "label": _titulo(coral),
        "detalhe": detalhe,
        "valores": [coral["preco"]] * 4,
        "tipo": "produto",
    }


def linhas_do_elenco(coral: dict) -> list[str]:
    """O que a mensagem lista em "Personagens e experiência"."""
    linhas = [f"Coral com {coral['cantores']} cantores (direção e produção inclusas)"]
    if coral["tecnica"] == TECNICA_NOSSA:
        linhas.append(
            f"Sonorização do coral: {coral['cantores']} microfones com pedestal e {coral['retornos_qtd']} retornos"
        )
    return linhas


def bloco_da_mensagem(coral: dict | None) -> str:
    if not coral:
        return ""
    linhas = [f"🎶 *{_titulo(coral)}* (uma apresentação): *{_fmt_brl(coral['preco'])}*"]
    if coral["tecnica"] == TECNICA_CONTRATANTE:
        linhas.append(
            "_A sonorização do coral (microfones, pedestais e retornos) é por conta da contratante._"
        )
    return "\n".join(linhas)


def para_quote(coral: dict | None) -> dict | None:
    return dict(coral) if coral else None


def para_snapshot(coral: dict | None) -> dict | None:
    """Seleção + preço congelado; "Recalcular" relê só ``cantores`` e ``tecnica``."""
    if not coral:
        return None
    return {k: coral[k] for k in ("cantores", "tecnica", "custo", "markup", "preco")}
