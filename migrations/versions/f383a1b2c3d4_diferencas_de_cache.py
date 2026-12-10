"""Diferença de cachê já pago (feature 383).

Aditiva: uma coluna nula em ``event_roles`` e uma tabela nova, vazia.

``event_roles.cache_lancado`` guarda o que o item da própria vaga vale na Planilha depois que o cachê
mudou com a vaga No banco ou Paga (NULL = vale o ``cache_value``, como sempre). ``diferencas_de_cache``
guarda a falta, uma linha por diferença, e sobrevive à exclusão da vaga e do evento (``SET NULL`` +
nomes em texto). O índice único parcial garante no máximo uma diferença em aberto por vaga.

O ``downgrade`` derruba a tabela e a coluna; nada existente perde dado.

Revision ID: f383a1b2c3d4
Revises: f374a1b2c3d4
Create Date: 2026-12-10
"""

import sqlalchemy as sa
from alembic import op

revision = "f383a1b2c3d4"
down_revision = "f374a1b2c3d4"
branch_labels = None
depends_on = None


def _fk_usuario(nome: str) -> sa.Column:
    return sa.Column(
        nome, sa.Integer(), sa.ForeignKey("users.id", ondelete="SET NULL"), nullable=True
    )


def upgrade() -> None:
    op.add_column("event_roles", sa.Column("cache_lancado", sa.Numeric(10, 2), nullable=True))
    op.create_table(
        "diferencas_de_cache",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "event_role_id",
            sa.Integer(),
            sa.ForeignKey("event_roles.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(
            "event_id",
            sa.Integer(),
            sa.ForeignKey("calendar_events.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(
            "talento_id",
            sa.Integer(),
            sa.ForeignKey("talents.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("talento_nome", sa.String(200), nullable=True),
        sa.Column("personagem", sa.String(120), nullable=False),
        sa.Column("evento_titulo", sa.String(255), nullable=True),
        sa.Column("evento_data", sa.Date(), nullable=True),
        sa.Column("valor", sa.Numeric(10, 2), nullable=False),
        sa.Column("payment_status", sa.String(20), nullable=False, server_default="nao_pago"),
        sa.Column("aprovada_em", sa.DateTime(), nullable=True),
        _fk_usuario("aprovada_por"),
        sa.Column("aprovada_por_nome", sa.String(120), nullable=True),
        _fk_usuario("autor_id"),
        sa.Column("autor_nome", sa.String(120), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("atualizado_em", sa.DateTime(), nullable=False),
    )
    op.create_index(
        "ix_diferencas_de_cache_event_role_id", "diferencas_de_cache", ["event_role_id"]
    )
    op.create_index("ix_diferencas_de_cache_evento_data", "diferencas_de_cache", ["evento_data"])
    op.create_index(
        "uq_diferencas_de_cache_aberta_por_vaga",
        "diferencas_de_cache",
        ["event_role_id"],
        unique=True,
        postgresql_where=sa.text("payment_status = 'nao_pago'"),
    )


def downgrade() -> None:
    op.drop_index("uq_diferencas_de_cache_aberta_por_vaga", table_name="diferencas_de_cache")
    op.drop_index("ix_diferencas_de_cache_evento_data", table_name="diferencas_de_cache")
    op.drop_index("ix_diferencas_de_cache_event_role_id", table_name="diferencas_de_cache")
    op.drop_table("diferencas_de_cache")
    op.drop_column("event_roles", "cache_lancado")
