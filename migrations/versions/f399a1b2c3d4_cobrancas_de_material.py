"""Cobrança de material perdido ou danificado (feature 399).

Aditiva: duas tabelas novas, vazias. Nenhuma coluna em tabela existente.

``cobrancas_de_material`` é a dívida de uma pessoa (ficha de artista) com a Manto.
``cobranca_material_lancamentos`` é cada valor que abate o saldo: um desconto em cachê (ligado à
vaga, gravado quando ela sai de Não pago) ou um pagamento direto (com comprovante). O saldo e a
situação são derivados, nunca gravados.

O lançamento sobrevive à vaga e ao evento (``SET NULL`` + nomes em texto), porque o Pix líquido já
saiu. O único parcial garante no máximo um desconto por cobrança em cada vaga.

O ``downgrade`` apaga as duas tabelas; nada existente perde dado.

Revision ID: f399a1b2c3d4
Revises: f397a1b2c3d4
Create Date: 2026-12-21
"""

import sqlalchemy as sa
from alembic import op

revision = "f399a1b2c3d4"
down_revision = "f397a1b2c3d4"
branch_labels = None
depends_on = None


def _fk(nome: str, alvo: str, ondelete: str = "SET NULL", nullable: bool = True) -> sa.Column:
    return sa.Column(nome, sa.Integer(), sa.ForeignKey(alvo, ondelete=ondelete), nullable=nullable)


def upgrade() -> None:
    op.create_table(
        "cobrancas_de_material",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("talento_id", "talents.id"),
        sa.Column("talento_nome", sa.String(160), nullable=False),
        sa.Column("material", sa.String(160), nullable=False),
        sa.Column("tipo", sa.String(12), nullable=False),
        _fk("event_id", "calendar_events.id"),
        sa.Column("evento_titulo", sa.String(255), nullable=True),
        sa.Column("evento_data", sa.Date(), nullable=True),
        sa.Column("valor", sa.Numeric(12, 2), nullable=False),
        sa.Column("forma", sa.String(20), nullable=False),
        sa.Column("valor_por_cache", sa.Numeric(12, 2), nullable=True),
        sa.Column("observacao", sa.Text(), nullable=True),
        sa.Column("fotos", sa.Text(), nullable=True),
        _fk("autor_id", "users.id"),
        sa.Column("autor_nome", sa.String(120), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("atualizado_em", sa.DateTime(), nullable=False),
        sa.Column("aprovada_em", sa.DateTime(), nullable=True),
        _fk("aprovada_por", "users.id"),
        sa.Column("aprovada_por_nome", sa.String(120), nullable=True),
        sa.Column("cancelada_em", sa.DateTime(), nullable=True),
        _fk("cancelada_por", "users.id"),
        sa.Column("cancelada_por_nome", sa.String(120), nullable=True),
        sa.Column("cancelamento_motivo", sa.Text(), nullable=True),
        sa.Column("ciente_em", sa.DateTime(), nullable=True),
        sa.CheckConstraint(
            "tipo IN ('perdido', 'danificado')", name="ck_cobrancas_de_material_tipo"
        ),
        sa.CheckConstraint(
            "forma IN ('desconto_cache', 'pagamento_direto')",
            name="ck_cobrancas_de_material_forma",
        ),
        sa.CheckConstraint("valor > 0", name="ck_cobrancas_de_material_valor"),
        sa.CheckConstraint(
            "valor_por_cache IS NULL OR valor_por_cache > 0",
            name="ck_cobrancas_de_material_valor_por_cache",
        ),
    )
    op.create_index("ix_cobrancas_de_material_talento_id", "cobrancas_de_material", ["talento_id"])
    op.create_index(
        "ix_cobrancas_de_material_situacao",
        "cobrancas_de_material",
        ["aprovada_em", "cancelada_em"],
    )

    op.create_table(
        "cobranca_material_lancamentos",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("cobranca_id", "cobrancas_de_material.id", ondelete="CASCADE", nullable=False),
        sa.Column("tipo", sa.String(12), nullable=False),
        sa.Column("valor", sa.Numeric(12, 2), nullable=False),
        sa.Column("data", sa.Date(), nullable=False),
        _fk("event_role_id", "event_roles.id"),
        _fk("event_id", "calendar_events.id"),
        sa.Column("evento_titulo", sa.String(255), nullable=True),
        sa.Column("evento_data", sa.Date(), nullable=True),
        sa.Column("personagem", sa.String(120), nullable=True),
        sa.Column("comprovante", sa.String(255), nullable=True),
        _fk("autor_id", "users.id"),
        sa.Column("autor_nome", sa.String(120), nullable=False),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.CheckConstraint(
            "tipo IN ('desconto', 'pagamento')", name="ck_cobranca_material_lancamentos_tipo"
        ),
        sa.CheckConstraint("valor > 0", name="ck_cobranca_material_lancamentos_valor"),
        sa.CheckConstraint(
            "tipo = 'desconto' OR event_role_id IS NULL",
            name="ck_cobranca_material_lancamentos_vaga_so_no_desconto",
        ),
    )
    op.create_index(
        "ix_cobranca_material_lancamentos_cobranca_id",
        "cobranca_material_lancamentos",
        ["cobranca_id"],
    )
    op.create_index(
        "ix_cobranca_material_lancamentos_event_role_id",
        "cobranca_material_lancamentos",
        ["event_role_id"],
    )
    op.create_index(
        "uq_cobranca_material_lancamentos_cobranca_vaga",
        "cobranca_material_lancamentos",
        ["cobranca_id", "event_role_id"],
        unique=True,
        postgresql_where=sa.text("event_role_id IS NOT NULL"),
    )


def downgrade() -> None:
    op.drop_index(
        "uq_cobranca_material_lancamentos_cobranca_vaga",
        table_name="cobranca_material_lancamentos",
    )
    op.drop_index(
        "ix_cobranca_material_lancamentos_event_role_id",
        table_name="cobranca_material_lancamentos",
    )
    op.drop_index(
        "ix_cobranca_material_lancamentos_cobranca_id",
        table_name="cobranca_material_lancamentos",
    )
    op.drop_table("cobranca_material_lancamentos")
    op.drop_index("ix_cobrancas_de_material_situacao", table_name="cobrancas_de_material")
    op.drop_index("ix_cobrancas_de_material_talento_id", table_name="cobrancas_de_material")
    op.drop_table("cobrancas_de_material")
