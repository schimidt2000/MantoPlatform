"""ISS retido pelo tomador no comprovante de pagamento (feature 397).

Aditiva: uma coluna opcional em ``event_payments``. ``iss_retido`` guarda o ISS que a cliente reteve
naquele pagamento (shopping e associação de lojistas pagam a nota já sem o imposto e o recolhem).
``NULL`` = sem retenção, que é o estado de toda linha existente: não há backfill. ``ADD COLUMN``
nulo e sem default não reescreve a tabela.

O ``downgrade`` remove a coluna (perde o que tiver sido informado).

Revision ID: f397a1b2c3d4
Revises: f392a1b2c3d4
Create Date: 2026-12-21
"""

import sqlalchemy as sa
from alembic import op

revision = "f397a1b2c3d4"
down_revision = "f392a1b2c3d4"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("event_payments", sa.Column("iss_retido", sa.Numeric(12, 2), nullable=True))


def downgrade() -> None:
    op.drop_column("event_payments", "iss_retido")
