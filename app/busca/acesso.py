"""Quem está lendo a busca (feature 395): o papel EFETIVO e as perguntas que as fontes fazem.

O papel efetivo segue o "Ver como" do Superadmin, com a mesma regra de ``_role_flags``
(``app/api/agenda_read.py``): só o Superadmin real simula, e simulando ele tem só o papel simulado.
Como o efetivo nunca é maior que o real, seguir o "Ver como" nunca amplia acesso.

As fontes perguntam SEMPRE por estas propriedades (``leitor.ve_cliente``), nunca pelos papéis
direto: é o que deixa a regra num lugar só, e é o que o ``verify_395.py`` desliga para provar que os
cenários de autorização acusam.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from app.constants import RoleName


@dataclass(frozen=True)
class Leitor:
    """A pessoa que busca, reduzida ao que decide o que ela encontra."""

    user_id: int
    papeis: frozenset[str]
    conversas_ligadas: bool = False

    def tem(self, *papeis: str) -> bool:
        return any(papel.upper() in self.papeis for papel in papeis)

    @property
    def so_revendedor(self) -> bool:
        """Só Revendedor EducaManto: não é equipe interna (mesma regra de ``_is_revendedor_only``)."""
        return self.papeis == {RoleName.REVENDEDOR_EDUCAMANTO}

    @property
    def interno(self) -> bool:
        """Equipe interna: tem papel e não é só revendedor (``producao_ops.pode_abrir``)."""
        return bool(self.papeis) and not self.so_revendedor

    @property
    def ve_cliente(self) -> bool:
        """Vê nome, telefone, e-mail e documento de cliente (``show_comercial`` do evento)."""
        return self.tem(RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN)

    @property
    def ve_cpf_do_talento(self) -> bool:
        """Vê os campos sensíveis do talento (``TALENT_SENSITIVE_FIELDS``)."""
        return self.tem(RoleName.CASTING, RoleName.SUPERADMIN)

    @property
    def edita_figurino(self) -> bool:
        """Abre a ficha de figurino para editar (``_can_edit_figurino``)."""
        return self.tem(RoleName.FIGURINO, RoleName.SUPERADMIN)

    @property
    def usa_conversas(self) -> bool:
        """Usa Conversas: papel de ``pode_conversas`` e algum canal ligado (é o que mostra o menu)."""
        return self.conversas_ligadas and self.tem(RoleName.COMERCIAL, RoleName.SUPERADMIN)

    @property
    def ve_orcamentos(self) -> bool:
        """Tem o módulo de Orçamento (``_require_vendas`` de ``orcamento_read.py``)."""
        return self.tem(RoleName.COMERCIAL, RoleName.SUPERADMIN)

    @property
    def ve_fornecedores(self) -> bool:
        """Abre a tela de Fornecedores (``/gastos/fornecedores``)."""
        return self.tem(RoleName.FINANCEIRO, RoleName.SUPERADMIN)

    @property
    def ve_usuarios(self) -> bool:
        """Abre a lista de usuários (``_require_users_access``)."""
        return self.tem(RoleName.SUPERADMIN, RoleName.FINANCEIRO)

    @property
    def ve_catalogo_admin(self) -> bool:
        """Abre o catálogo do Admin (``/api/admin/catalogo``)."""
        return self.tem(RoleName.SUPERADMIN)


def ler_leitor(user: Any, impersonate: str | None, canais_ligados: list[str] | None) -> Leitor:
    """Monta o leitor a partir do usuário logado, do "Ver como" da sessão e dos canais ligados."""
    reais = frozenset((papel.name or "").upper() for papel in user.roles)
    simulado = (impersonate or "").strip().upper()
    if simulado and RoleName.SUPERADMIN in reais:
        efetivos = frozenset({simulado})
    else:
        efetivos = reais
    return Leitor(user_id=user.id, papeis=efetivos, conversas_ligadas=bool(canais_ligados))
