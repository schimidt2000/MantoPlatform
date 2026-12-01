"""A recusa do núcleo do RH, traduzida em ``json_error`` na porta da API (feature 363)."""

from typing import Any


class RhRecusa(Exception):
    """O núcleo recusou o pedido.

    Args:
        message: texto para a pessoa, em pt-BR (Princípio XV).
        status: código HTTP que a API devolve.
        fields: campo → mensagem, para erro de formulário.
        codigo: identificador para a tela agir (``app/rh/constantes.py``); a tela nunca compara o
            texto.
        **extras: dados que a tela mostra junto (distância, raio, período em conflito).
    """

    def __init__(
        self,
        message: str,
        *,
        status: int = 400,
        fields: dict[str, str] | None = None,
        codigo: str | None = None,
        **extras: Any,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.fields = fields
        self.codigo = codigo
        self.extras = extras


def campo(nome: str, mensagem: str) -> RhRecusa:
    """Recusa de validação de um campo (400), com a mensagem também no topo."""
    return RhRecusa(mensagem, fields={nome: mensagem})


def nao_encontrado(mensagem: str = "Não encontrado.") -> RhRecusa:
    """404: o recurso não existe, ou é de outra pessoa (nunca se confirma qual dos dois)."""
    return RhRecusa(mensagem, status=404)
