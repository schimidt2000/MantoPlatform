"""Alterações de cachê depois do banco (feature 368).

Aditiva: uma tabela nova, vazia. Nenhuma coluna existente muda. As FKs são todas ``SET NULL``: o
rastro sobrevive à exclusão da vaga, do evento, do talento e do usuário (guarda nomes e título em
texto), e por isso a exclusão de evento não precisa de ``_clear_event_side_tables``.

O índice parcial de pendentes serve à Planilha de Pagamentos, que lê só as não conferidas em toda
abertura.

O ``downgrade`` derruba a tabela; nada existente perde dado.

Revision ID: f368a1b2c3d4
Revises: f363a1b2c3d4
Create Date: 2026-12-01
"""

import sqlalchemy as sa
from alembic import op

revision = "f368a1b2c3d4"
down_revision = "f363a1b2c3d4"
branch_labels = None
depends_on = None


def _fk(coluna: str, alvo: str) -> sa.Column:
    return sa.Column(coluna, sa.Integer(), sa.ForeignKey(alvo, ondelete="SET NULL"), nullable=True)


def upgrade() -> None:
    op.create_table(
        "alteracoes_de_cache",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("event_role_id", "event_roles.id"),
        _fk("event_id", "calendar_events.id"),
        sa.Column("tipo", sa.String(20), nullable=False),
        sa.Column("situacao", sa.String(20), nullable=False),
        sa.Column("personagem", sa.String(120), nullable=False),
        sa.Column("evento_titulo", sa.String(255), nullable=True),
        sa.Column("evento_data", sa.Date(), nullable=True),
        sa.Column("valor_antes", sa.Numeric(10, 2), nullable=True),
        sa.Column("valor_depois", sa.Numeric(10, 2), nullable=True),
        _fk("talento_antes_id", "talents.id"),
        sa.Column("talento_antes_nome", sa.String(200), nullable=True),
        _fk("talento_depois_id", "talents.id"),
        sa.Column("talento_depois_nome", sa.String(200), nullable=True),
        _fk("autor_id", "users.id"),
        sa.Column("autor_nome", sa.String(120), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("conferido_em", sa.DateTime(), nullable=True),
        _fk("conferido_por", "users.id"),
    )
    op.create_index(
        "ix_alteracoes_de_cache_event_role_id", "alteracoes_de_cache", ["event_role_id"]
    )
    op.create_index(
        "ix_alteracoes_de_cache_pendentes",
        "alteracoes_de_cache",
        ["criado_em"],
        postgresql_where=sa.text("conferido_em IS NULL"),
        sqlite_where=sa.text("conferido_em IS NULL"),
    )


def downgrade() -> None:
    op.drop_index("ix_alteracoes_de_cache_pendentes", table_name="alteracoes_de_cache")
    op.drop_index("ix_alteracoes_de_cache_event_role_id", table_name="alteracoes_de_cache")
    op.drop_table("alteracoes_de_cache")
