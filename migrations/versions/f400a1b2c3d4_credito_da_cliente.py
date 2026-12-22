"""Crédito da cliente (feature 400).

Aditiva: três tabelas novas, vazias, e o CHECK de ``event_payments`` ampliado. Nenhuma linha existente
muda.

O crédito é lançado em partida dobrada nos comprovantes: um pagamento negativo na festa de origem e um
positivo na festa nova, os dois com ``origem = 'credito'`` e sem arquivo (a prova é o extrato). Por isso
o CHECK de ``event_payments`` passa a aceitar essa origem.

O ``downgrade`` derruba as tabelas e volta o CHECK antigo. Para ele valer, os lançamentos de crédito são
apagados antes: o recebido das festas de origem volta a ser o bruto.

Revision ID: f400a1b2c3d4
Revises: f392a1b2c3d4
Create Date: 2026-12-22
"""

import sqlalchemy as sa
from alembic import op

revision = "f400a1b2c3d4"
down_revision = "f392a1b2c3d4"
branch_labels = None
depends_on = None

CHECK = "ck_event_payments_arquivo_ou_aviso"
ANTES = "file_path IS NOT NULL OR origem IN ('pix_email','link_cartao')"
DEPOIS = "file_path IS NOT NULL OR origem IN ('pix_email','link_cartao','credito')"


def _fk(coluna, alvo, nome, ondelete, nullable=True):
    return sa.Column(
        coluna, sa.Integer(), sa.ForeignKey(alvo, name=nome, ondelete=ondelete), nullable=nullable
    )


def upgrade() -> None:
    with op.batch_alter_table("event_payments") as batch:
        batch.drop_constraint(CHECK, type_="check")
        batch.create_check_constraint(CHECK, DEPOIS)

    op.create_table(
        "client_credits",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("numero", sa.Integer(), nullable=False),
        # Sem ON DELETE: a ficha com crédito não pode ser excluída.
        sa.Column(
            "client_id",
            sa.Integer(),
            sa.ForeignKey("clients.id", name="fk_client_credits_client_id"),
            nullable=False,
        ),
        _fk("origin_event_id", "calendar_events.id", "fk_client_credits_origin_event_id", "SET NULL"),
        sa.Column("origin_title", sa.String(500), nullable=False),
        sa.Column("origin_date", sa.Date(), nullable=True),
        sa.Column("kind", sa.String(14), nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),
        sa.Column("valid_until", sa.Date(), nullable=False),
        _fk("payment_id", "event_payments.id", "fk_client_credits_payment_id", "SET NULL"),
        sa.Column("sale_base", sa.Numeric(12, 2), nullable=True),
        sa.Column("commissions", sa.JSON(), nullable=True),
        _fk("created_by_id", "users.id", "fk_client_credits_created_by_id", "SET NULL"),
        sa.Column("created_by_name", sa.String(120), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("numero", name="uq_client_credits_numero"),
        sa.CheckConstraint("amount > 0", name="ck_client_credits_amount"),
    )
    op.create_index("ix_client_credits_client_id", "client_credits", ["client_id"])
    op.create_index("ix_client_credits_origin_event_id", "client_credits", ["origin_event_id"])

    op.create_table(
        "client_credit_moves",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("credit_id", "client_credits.id", "fk_client_credit_moves_credit_id", "CASCADE", False),
        sa.Column("kind", sa.String(14), nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False, server_default="0"),
        _fk("event_id", "calendar_events.id", "fk_client_credit_moves_event_id", "SET NULL"),
        _fk("payment_id", "event_payments.id", "fk_client_credit_moves_payment_id", "SET NULL"),
        _fk(
            "special_expense_id", "special_expenses.id", "fk_client_credit_moves_expense_id", "SET NULL"
        ),
        _fk("reverses_id", "client_credit_moves.id", "fk_client_credit_moves_reverses_id", "CASCADE"),
        sa.Column("valid_from", sa.Date(), nullable=True),
        sa.Column("valid_to", sa.Date(), nullable=True),
        sa.Column("reason", sa.Text(), nullable=True),
        sa.Column("commission_total", sa.Numeric(12, 2), nullable=True),
        _fk("created_by_id", "users.id", "fk_client_credit_moves_created_by_id", "SET NULL"),
        sa.Column("created_by_name", sa.String(120), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        # Um uso só se desfaz uma vez.
        sa.UniqueConstraint("reverses_id", name="uq_client_credit_moves_reverses_id"),
    )
    op.create_index("ix_client_credit_moves_credit_id", "client_credit_moves", ["credit_id"])
    op.create_index("ix_client_credit_moves_event_id", "client_credit_moves", ["event_id"])
    op.create_index("ix_client_credit_moves_expense_id", "client_credit_moves", ["special_expense_id"])

    op.create_table(
        "event_sale_reductions",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("event_id", "calendar_events.id", "fk_event_sale_reductions_event_id", "CASCADE", False),
        sa.Column("status", sa.String(10), nullable=False),
        sa.Column("sale_before", sa.Numeric(12, 2), nullable=False),
        sa.Column("sale_after", sa.Numeric(12, 2), nullable=False),
        sa.Column("credit_amount", sa.Numeric(12, 2), nullable=False, server_default="0"),
        sa.Column("credit_valid_until", sa.Date(), nullable=True),
        sa.Column("refund_amount", sa.Numeric(12, 2), nullable=False, server_default="0"),
        sa.Column("refund_name", sa.String(200), nullable=True),
        sa.Column("refund_pix", sa.String(120), nullable=True),
        sa.Column("reason", sa.Text(), nullable=False),
        _fk("requested_by_id", "users.id", "fk_event_sale_reductions_requested_by_id", "SET NULL"),
        sa.Column("requested_at", sa.DateTime(), nullable=True),
        _fk("decided_by_id", "users.id", "fk_event_sale_reductions_decided_by_id", "SET NULL"),
        sa.Column("decided_at", sa.DateTime(), nullable=True),
        sa.Column("refusal_reason", sa.Text(), nullable=True),
        _fk("credit_id", "client_credits.id", "fk_event_sale_reductions_credit_id", "SET NULL"),
        _fk(
            "special_expense_id", "special_expenses.id", "fk_event_sale_reductions_expense_id", "SET NULL"
        ),
    )
    op.create_index("ix_event_sale_reductions_event_id", "event_sale_reductions", ["event_id"])
    op.create_index("ix_event_sale_reductions_expense_id", "event_sale_reductions", ["special_expense_id"])
    op.create_index(
        "uq_event_sale_reductions_pendente",
        "event_sale_reductions",
        ["event_id"],
        unique=True,
        postgresql_where=sa.text("status = 'pendente'"),
        sqlite_where=sa.text("status = 'pendente'"),
    )


def downgrade() -> None:
    op.drop_table("event_sale_reductions")
    op.drop_table("client_credit_moves")
    op.drop_table("client_credits")
    op.execute("DELETE FROM event_payments WHERE origem = 'credito'")
    with op.batch_alter_table("event_payments") as batch:
        batch.drop_constraint(CHECK, type_="check")
        batch.create_check_constraint(CHECK, ANTES)
