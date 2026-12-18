"""Avisos ao grupo do WhatsApp (feature 392).

Aditiva: uma tabela nova, vazia. ``event_group_notices`` guarda cada aviso que a equipe copiou
como imagem (payload JSON, autor e data). ``ON DELETE CASCADE`` no evento é rede de segurança: o
``_clear_event_side_tables`` também apaga os avisos antes de excluir o evento.

O ``downgrade`` derruba a tabela; nada existente perde dado.

Revision ID: f392a1b2c3d4
Revises: f383a1b2c3d4
Create Date: 2026-12-18
"""

import sqlalchemy as sa
from alembic import op

revision = "f392a1b2c3d4"
down_revision = "f383a1b2c3d4"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "event_group_notices",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "event_id",
            sa.Integer(),
            sa.ForeignKey("calendar_events.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("payload", sa.JSON(), nullable=False),
        sa.Column(
            "created_by_user_id",
            sa.Integer(),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("created_by_name", sa.String(120), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_event_group_notices_event_id", "event_group_notices", ["event_id"])


def downgrade() -> None:
    op.drop_index("ix_event_group_notices_event_id", table_name="event_group_notices")
    op.drop_table("event_group_notices")
