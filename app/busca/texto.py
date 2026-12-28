"""A regra de texto da busca geral (feature 395): uma só, para todos os tipos.

``ler_termo`` transforma o que a pessoa digitou num ``Termo``; ``casa`` devolve a condição SQL de um
registro e ``ordem`` a qualidade do acerto. As fontes (``fontes_*``) só escolhem as colunas.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any

from sqlalchemy import and_, case, false, func, or_

from app.calendar.event_ops import _search_date
from app.utils import strip_accents_lower, unaccent_lower_sql

MINIMO = 2
MAXIMO = 200
_MAX_PALAVRAS = 6
_MAX_PALAVRA = 60
# A partir de quantos dígitos um termo é comparado como telefone ou documento. Com menos que isso
# "12" casaria com um quarto dos telefones da base.
DIGITOS_MINIMOS = 4

_NUMERO = re.compile(r"^#?(\d{1,9})$")
_NAO_DIGITO = r"\D"

# Qualidade do acerto: quanto menor, melhor. O número exato do evento vem antes de tudo.
NUMERO_EXATO = -1
IGUAL = 0
COMECA = 1
PALAVRA_COMECA = 2
CONTEM = 3


@dataclass(frozen=True)
class Termo:
    """O que a pessoa digitou, já lido."""

    bruto: str
    palavras: tuple[str, ...]
    frase: str
    digitos: str
    so_numeros: bool
    numero: int | None
    # "#1574", com o jogo da velha: a pessoa quer O evento, não quem tem 1574 no telefone ou no CPF.
    so_evento: bool
    data: tuple[int, int, int | None] | None
    consultavel: bool


def _so_digitos(texto: str) -> str:
    return "".join(ch for ch in texto if ch.isdigit())


def ler_termo(bruto: str | None) -> Termo:
    """Lê o termo: corta em 200 caracteres, tira acento e caixa, separa palavras, número e data."""
    limpo = " ".join((bruto or "")[:MAXIMO].split())
    normal = strip_accents_lower(limpo)
    # Palavra sem letra nem dígito ("-", "%", "'") não é critério: "ana - maria" busca ana e maria.
    palavras = tuple(
        palavra[:_MAX_PALAVRA] for palavra in normal.split() if any(ch.isalnum() for ch in palavra)
    )[:_MAX_PALAVRAS]
    com_numero = _NUMERO.match(limpo)
    numero = int(com_numero.group(1)) if com_numero else None
    # "22/08" é dia, não os dígitos "2208": termo em forma de data busca só por data.
    data = None if numero is not None else _search_date(limpo)
    uteis = sum(1 for ch in normal if ch.isalnum())
    return Termo(
        bruto=limpo,
        palavras=palavras,
        frase=" ".join(palavras),
        digitos=_so_digitos(limpo),
        so_numeros=bool(palavras) and not any(ch.isalpha() for ch in normal),
        numero=numero,
        so_evento=numero is not None and limpo.startswith("#"),
        data=data,
        consultavel=numero is not None or data is not None or uteis >= MINIMO,
    )


def _literal(palavra: str) -> str:
    """`%`, `_` e a barra valem pelo que são, nunca como curinga."""
    return palavra.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def _normal(coluna: Any) -> Any:
    return unaccent_lower_sql(func.coalesce(coluna, ""))


def _contem(coluna: Any, palavra: str) -> Any:
    return _normal(coluna).like(f"%{_literal(palavra)}%", escape="\\")


def _contem_digitos(coluna: Any, digitos: str) -> Any:
    return func.regexp_replace(func.coalesce(coluna, ""), _NAO_DIGITO, "", "g").like(f"%{digitos}%")


def casa(
    termo: Termo, textos: tuple[Any, ...] | list[Any], digitaveis: tuple[Any, ...] | list[Any] = ()
) -> Any:
    """Condição SQL para um registro casar com o termo.

    Cada palavra tem de aparecer em alguma coluna de ``textos`` (ou, se for um número de 4+ dígitos,
    em alguma de ``digitaveis``, comparada só pelos dígitos). Termo sem letra vale também inteiro,
    só em dígitos: "(11) 98888-7777" e "11988887777" encontram o mesmo telefone.

    Quem chama passa SÓ as colunas que o leitor pode ver.
    """
    if not termo.palavras or (not textos and not digitaveis):
        return false()

    por_palavra = []
    for palavra in termo.palavras:
        opcoes = [_contem(coluna, palavra) for coluna in textos]
        digitos = _so_digitos(palavra)
        sem_letra = not any(ch.isalpha() for ch in palavra)
        if sem_letra and len(digitos) >= DIGITOS_MINIMOS:
            opcoes.extend(_contem_digitos(coluna, digitos) for coluna in digitaveis)
        por_palavra.append(or_(*opcoes) if opcoes else false())
    todas = and_(*por_palavra)

    if not (termo.so_numeros and digitaveis and len(termo.digitos) >= DIGITOS_MINIMOS):
        return todas
    inteiros = [termo.digitos]
    # O telefone é gravado com o 55 na frente em quase toda a base, mas não em toda.
    if termo.digitos.startswith("55") and len(termo.digitos) >= 12:
        inteiros.append(termo.digitos[2:])
    return or_(
        todas,
        *(_contem_digitos(coluna, digitos) for coluna in digitaveis for digitos in inteiros),
    )


def ordem(termo: Termo, *colunas: Any) -> Any:
    """Qualidade do acerto nas colunas de título: igual, começa com, palavra começa com, contém.

    Com mais de uma coluna (nome e nome artístico), vale a melhor.
    """
    if not termo.palavras or not colunas:
        return case((false(), IGUAL), else_=CONTEM)
    frase = _literal(termo.frase)
    primeira = _literal(termo.palavras[0])

    def de(coluna: Any) -> Any:
        valor = _normal(coluna)
        return case(
            (valor == termo.frase, IGUAL),
            (valor.like(f"{frase}%", escape="\\"), COMECA),
            (valor.like(f"{primeira}%", escape="\\"), PALAVRA_COMECA),
            (valor.like(f"% {primeira}%", escape="\\"), PALAVRA_COMECA),
            else_=CONTEM,
        )

    casos = [de(coluna) for coluna in colunas]
    return casos[0] if len(casos) == 1 else func.least(*casos)


def contem(termo: Termo, valor: str | None) -> bool:
    """Em Python: todas as palavras do termo aparecem em ``valor``? (para dizer por onde casou)"""
    normal = strip_accents_lower(valor or "")
    return bool(termo.palavras) and all(palavra in normal for palavra in termo.palavras)


def contem_digitos(termo: Termo, valor: str | None) -> bool:
    """Em Python: os dígitos do termo aparecem nos dígitos de ``valor``?"""
    return len(termo.digitos) >= DIGITOS_MINIMOS and termo.digitos in _so_digitos(valor or "")
