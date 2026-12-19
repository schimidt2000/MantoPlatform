"""O que é uma fonte da busca geral e o formato único da linha (feature 395)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any
from urllib.parse import quote

from sqlalchemy import func

from app.busca.acesso import Leitor
from app.busca.texto import Termo

POR_GRUPO = 5

# (linhas já serializadas, total de registros que casaram)
Achados = tuple[list[dict[str, Any]], int]
VAZIO: Achados = ([], 0)


def _sem_lista(_termo: Termo, _leitor: Leitor) -> str | None:
    return None


@dataclass(frozen=True)
class Fonte:
    """Um tipo de resultado: quem recebe, como busca e para onde o "ver todos" leva.

    ``pode`` é o portão do tipo, sobre o leitor (papel efetivo). ``buscar`` recebe o termo, o leitor
    e o teto de linhas, e monta a consulta só com as colunas que aquele leitor pode ver.
    ``aceita_data`` marca os tipos que têm um dia: termo em forma de data não consulta os outros.
    ``tem_numero`` marca o tipo que se encontra por "#N" (o evento): com o "#", só ele é consultado.
    """

    tipo: str
    rotulo: str
    pode: Callable[[Leitor], bool]
    buscar: Callable[[Termo, Leitor, int], Achados]
    ver_todos: Callable[[Termo, Leitor], str | None] = _sem_lista
    aceita_data: bool = False
    tem_numero: bool = False


def linha(
    tipo: str,
    ident: int,
    titulo: str,
    *,
    href: str,
    qualidade: int,
    contexto: str = "",
    quando: str | None = None,
    numero: str | None = None,
    selos: list[str] | None = None,
    forma: str = "icone",
    foto: str | None = None,
    motivo: str | None = None,
) -> dict[str, Any]:
    """A linha de um resultado, igual para todos os tipos.

    Nunca recebe dinheiro, PIX nem documento: o que não entra aqui não tem como sair na resposta.
    """
    return {
        "tipo": tipo,
        "id": ident,
        "titulo": titulo,
        "contexto": contexto,
        "quando": quando,
        "numero": numero,
        "selos": selos or [],
        "miniatura": {"forma": forma, "url": foto},
        "motivo": motivo,
        "href": href,
        "qualidade": int(qualidade),
    }


def juntar(*partes: str | None) -> str:
    """A segunda linha: as partes que existem, separadas por " · "."""
    return " · ".join(parte.strip() for parte in partes if parte and parte.strip())


def colher(consulta: Any, qualidade: Any, *ordem: Any, limite: int) -> tuple[list[Any], int]:
    """Roda a consulta já com a qualidade e o total, numa ida só ao banco.

    Devolve as linhas (cada uma com ``[0]`` = o registro e ``.qualidade``) e o total que casou.
    """
    achadas = (
        consulta.add_columns(qualidade.label("qualidade"), func.count().over().label("total"))
        .order_by(*ordem)
        .limit(limite)
        .all()
    )
    return achadas, (achadas[0].total if achadas else 0)


def lista_com_termo(caminho: str, parametro: str = "q") -> Callable[[Termo, Leitor], str | None]:
    """O "ver todos" de um tipo cuja lista aceita o termo no endereço."""

    def endereco(termo: Termo, _leitor: Leitor) -> str | None:
        return f"{caminho}?{parametro}={quote(termo.bruto)}"

    return endereco
