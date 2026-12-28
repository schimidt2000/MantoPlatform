"""Valor fechado de cachê por pessoa (feature 401).

Aditiva: duas tabelas novas, vazias, e duas colunas nulas em ``event_roles``. Nenhuma linha existente
muda: vaga sem ``valor_fechado_pessoa_id`` segue com o cachê por vaga.

O combinado mora em ``valores_fechados_pessoas.valor``; a parte de cada vaga é gravada em
``event_roles.cache_value``, que é o que custo, DRE e Planilha já leem. Por isso o ``downgrade`` não
perde dinheiro: as vagas ficam com a parte da divisão como cachê comum.

Revision ID: f401a1b2c3d4
Revises: f400a1b2c3d4
Create Date: 2026-12-28
"""

import sqlalchemy as sa
from alembic import op

revision = "f401a1b2c3d4"
down_revision = "f400a1b2c3d4"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "valores_fechados",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("nome", sa.String(80), nullable=False),
        sa.Column("inicio", sa.Date(), nullable=False),
        sa.Column("fim", sa.Date(), nullable=False),
        sa.Column("data_pagamento", sa.Date(), nullable=True),
        sa.Column(
            "criado_por",
            sa.Integer(),
            sa.ForeignKey("users.id", name="fk_valores_fechados_criado_por", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("criado_por_nome", sa.String(120), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("atualizado_em", sa.DateTime(), nullable=False),
        sa.CheckConstraint("fim >= inicio", name="ck_valores_fechados_periodo"),
    )
    op.create_table(
        "valores_fechados_pessoas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "valor_fechado_id",
            sa.Integer(),
            sa.ForeignKey(
                "valores_fechados.id", name="fk_valores_fechados_pessoas_pacote", ondelete="CASCADE"
            ),
            nullable=False,
        ),
        # Sem ON DELETE: a ficha com valor fechado não some por baixo do pagamento.
        sa.Column(
            "talent_id",
            sa.Integer(),
            sa.ForeignKey("talents.id", name="fk_valores_fechados_pessoas_talent"),
            nullable=False,
        ),
        sa.Column("valor", sa.Numeric(10, 2), nullable=False),
        sa.Column("observacao", sa.String(300), nullable=True),
        sa.Column("divisao_manual", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("casas", sa.Integer(), nullable=False, server_default="0"),
        sa.Column(
            "autor_id",
            sa.Integer(),
            sa.ForeignKey(
                "users.id", name="fk_valores_fechados_pessoas_autor", ondelete="SET NULL"
            ),
            nullable=True,
        ),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("atualizado_em", sa.DateTime(), nullable=False),
        sa.UniqueConstraint(
            "valor_fechado_id", "talent_id", name="uq_valores_fechados_pessoas_pacote_talent"
        ),
        sa.CheckConstraint("valor > 0", name="ck_valores_fechados_pessoas_valor"),
    )
    op.create_index(
        "ix_valores_fechados_pessoas_talent_id", "valores_fechados_pessoas", ["talent_id"]
    )
    op.add_column("event_roles", sa.Column("valor_fechado_pessoa_id", sa.Integer(), nullable=True))
    op.add_column("event_roles", sa.Column("valor_fechado_origem", sa.String(10), nullable=True))
    op.create_foreign_key(
        "fk_event_roles_valor_fechado_pessoa",
        "event_roles",
        "valores_fechados_pessoas",
        ["valor_fechado_pessoa_id"],
        ["id"],
        ondelete="SET NULL",
    )
    op.create_index(
        "ix_event_roles_valor_fechado_pessoa_id", "event_roles", ["valor_fechado_pessoa_id"]
    )


def downgrade() -> None:
    op.drop_index("ix_event_roles_valor_fechado_pessoa_id", table_name="event_roles")
    op.drop_constraint("fk_event_roles_valor_fechado_pessoa", "event_roles", type_="foreignkey")
    op.drop_column("event_roles", "valor_fechado_origem")
    op.drop_column("event_roles", "valor_fechado_pessoa_id")
    op.drop_index("ix_valores_fechados_pessoas_talent_id", table_name="valores_fechados_pessoas")
    op.drop_table("valores_fechados_pessoas")
    op.drop_table("valores_fechados")
