"""Link de cartão da venda (feature 382, Entrega 2).

Aditiva: a tabela ``links_cartao``, vazia, e o CHECK de ``event_payments`` ampliado. Nenhuma linha
existente muda.

``links_cartao`` guarda o link de pagamento gerado na InfinitePay para uma venda. Três restrições
únicas são a regra de negócio: ``order_nsu`` (é por ele que o aviso da operadora acha o link),
``transaction_nsu`` e ``pagamento_id`` (o mesmo pagamento nunca vira dois lançamentos) e ``chave``
(dois toques em "Gerar link" não criam dois links).

O CHECK de ``event_payments`` dizia que só o pagamento de PIX (``origem = 'pix_email'``) pode existir
sem arquivo. O pagamento que vem de um link de cartão também nasce sem arquivo: a prova é a
reconsulta à operadora. O CHECK é trocado por um que aceita as duas origens; o nome muda junto,
porque o antigo dizia "ou PIX".

O ``downgrade`` derruba a tabela e volta o CHECK antigo. Para o CHECK antigo valer, os lançamentos de
link sem arquivo são apagados antes (o recebido dessas vendas cai; é o preço de voltar atrás).

Revision ID: f382a1b2c3d4
Revises: f376a1b2c3d4
Create Date: 2026-12-09
"""

import sqlalchemy as sa
from alembic import op

revision = "f382a1b2c3d4"
down_revision = "f376a1b2c3d4"
branch_labels = None
depends_on = None

CHECK_ANTIGO = "ck_event_payments_arquivo_ou_pix"
CHECK_NOVO = "ck_event_payments_arquivo_ou_aviso"


def upgrade():
    with op.batch_alter_table("event_payments") as batch:
        batch.drop_constraint(CHECK_ANTIGO, type_="check")
        batch.create_check_constraint(
            CHECK_NOVO, "file_path IS NOT NULL OR origem IN ('pix_email','link_cartao')"
        )

    op.create_table(
        "links_cartao",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "event_id",
            sa.Integer(),
            sa.ForeignKey(
                "calendar_events.id", name="fk_links_cartao_event_id", ondelete="CASCADE"
            ),
            nullable=False,
        ),
        sa.Column("order_nsu", sa.String(length=64), nullable=False),
        sa.Column("chave", sa.String(length=40), nullable=True),
        sa.Column("valor", sa.Numeric(12, 2), nullable=False),
        sa.Column("situacao", sa.String(length=12), nullable=False, server_default="aguardando"),
        sa.Column("payment_url", sa.Text(), nullable=False),
        sa.Column("valido_ate", sa.DateTime(), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column(
            "criado_por_id",
            sa.Integer(),
            sa.ForeignKey("users.id", name="fk_links_cartao_criado_por_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("cancelado_em", sa.DateTime(), nullable=True),
        sa.Column(
            "cancelado_por_id",
            sa.Integer(),
            sa.ForeignKey("users.id", name="fk_links_cartao_cancelado_por_id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("pago_em", sa.DateTime(), nullable=True),
        sa.Column("valor_pago", sa.Numeric(12, 2), nullable=True),
        sa.Column("parcelas", sa.Integer(), nullable=True),
        sa.Column("forma", sa.String(length=20), nullable=True),
        sa.Column("transaction_nsu", sa.String(length=120), nullable=True),
        sa.Column("invoice_slug", sa.String(length=120), nullable=True),
        sa.Column("receipt_url", sa.Text(), nullable=True),
        sa.Column(
            "pagamento_id",
            sa.Integer(),
            sa.ForeignKey(
                "event_payments.id", name="fk_links_cartao_pagamento_id", ondelete="SET NULL"
            ),
            nullable=True,
        ),
        sa.Column("pendencia", sa.String(length=30), nullable=True),
        sa.Column(
            "repasse_pix_id",
            sa.Integer(),
            sa.ForeignKey(
                "pix_recebidos.id", name="fk_links_cartao_repasse_pix_id", ondelete="SET NULL"
            ),
            nullable=True,
        ),
        sa.UniqueConstraint("order_nsu", name="uq_links_cartao_order_nsu"),
        sa.UniqueConstraint("chave", name="uq_links_cartao_chave"),
        sa.UniqueConstraint("transaction_nsu", name="uq_links_cartao_transaction_nsu"),
        sa.UniqueConstraint("pagamento_id", name="uq_links_cartao_pagamento_id"),
        sa.CheckConstraint("valor > 0", name="ck_links_cartao_valor"),
        sa.CheckConstraint(
            "situacao IN ('aguardando','pago','cancelado')", name="ck_links_cartao_situacao"
        ),
    )
    op.create_index("ix_links_cartao_event_id", "links_cartao", ["event_id"])


def downgrade():
    op.drop_index("ix_links_cartao_event_id", table_name="links_cartao")
    op.drop_table("links_cartao")

    # O CHECK antigo só aceita PIX sem arquivo.
    op.execute("DELETE FROM event_payments WHERE file_path IS NULL AND origem = 'link_cartao'")
    with op.batch_alter_table("event_payments") as batch:
        batch.drop_constraint(CHECK_NOVO, type_="check")
        batch.create_check_constraint(CHECK_ANTIGO, "file_path IS NOT NULL OR origem = 'pix_email'")
