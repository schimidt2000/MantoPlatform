"""Hora extra no dia do evento (feature 374).

Aditiva: duas tabelas novas, vazias. Nenhuma coluna existente muda.

``horas_extras_do_evento`` guarda cada conta (a que o Casting deixou pronta e a que foi aplicada) e
some com o evento (``ON DELETE CASCADE``); ``horas_extras_linhas`` guarda uma pessoa por linha e
sobrevive à exclusão da vaga e do talento (``SET NULL`` + nome em texto). O índice único parcial
garante no máximo uma conta ``aguardando`` por evento.

O ``downgrade`` derruba as duas; nada existente perde dado.

Revision ID: f374a1b2c3d4
Revises: f382a1b2c3d4
Create Date: 2026-12-07
"""

import sqlalchemy as sa
from alembic import op

revision = "f374a1b2c3d4"
down_revision = "f382a1b2c3d4"
branch_labels = None
depends_on = None


def _quem(prefixo: str) -> list[sa.Column]:
    return [
        sa.Column(
            f"{prefixo}_por_id",
            sa.Integer(),
            sa.ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column(f"{prefixo}_por_nome", sa.String(120), nullable=True),
        sa.Column(f"{prefixo}_em", sa.DateTime(), nullable=True),
    ]


def upgrade() -> None:
    op.create_table(
        "horas_extras_do_evento",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "event_id",
            sa.Integer(),
            sa.ForeignKey("calendar_events.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("situacao", sa.String(20), nullable=False),
        sa.Column("minutos", sa.Integer(), nullable=False),
        sa.Column("termino_antes", sa.DateTime(), nullable=True),
        sa.Column("termino_depois", sa.DateTime(), nullable=True),
        sa.Column("mexeu_no_termino", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("total_caches", sa.Numeric(12, 2), nullable=False),
        sa.Column("total_funcoes", sa.Numeric(12, 2), nullable=False),
        sa.Column("ajuste", sa.Numeric(6, 3), nullable=False),
        sa.Column("markup", sa.Numeric(6, 3), nullable=False),
        sa.Column("imposto_nota", sa.Numeric(12, 2), nullable=True),
        sa.Column("valor_cliente", sa.Numeric(12, 2), nullable=False),
        sa.Column("venda_antes", sa.Numeric(12, 2), nullable=True),
        sa.Column("venda_depois", sa.Numeric(12, 2), nullable=True),
        *_quem("confirmado"),
        *_quem("aplicado"),
        *_quem("encerrado"),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_horas_extras_do_evento_event_id", "horas_extras_do_evento", ["event_id"])
    op.create_index(
        "uq_horas_extras_aguardando_por_evento",
        "horas_extras_do_evento",
        ["event_id"],
        unique=True,
        postgresql_where=sa.text("situacao = 'aguardando'"),
        sqlite_where=sa.text("situacao = 'aguardando'"),
    )
    op.create_table(
        "horas_extras_linhas",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "hora_extra_id",
            sa.Integer(),
            sa.ForeignKey("horas_extras_do_evento.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "event_role_id",
            sa.Integer(),
            sa.ForeignKey("event_roles.id", ondelete="SET NULL"),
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
        sa.Column("funcao", sa.String(200), nullable=False),
        sa.Column("referencia", sa.String(20), nullable=False),
        sa.Column("hora_funcao", sa.Numeric(10, 2), nullable=False),
        sa.Column("hora_pessoa", sa.Numeric(10, 2), nullable=False),
        sa.Column("valor_funcao", sa.Numeric(10, 2), nullable=False),
        sa.Column("valor_pessoa", sa.Numeric(10, 2), nullable=False),
        sa.Column("cache_antes", sa.Numeric(10, 2), nullable=True),
        sa.Column("cache_depois", sa.Numeric(10, 2), nullable=True),
        sa.Column("cap_antes", sa.Numeric(10, 2), nullable=True),
        sa.Column("cap_depois", sa.Numeric(10, 2), nullable=True),
    )
    op.create_index(
        "ix_horas_extras_linhas_hora_extra_id", "horas_extras_linhas", ["hora_extra_id"]
    )


def downgrade() -> None:
    op.drop_index("ix_horas_extras_linhas_hora_extra_id", table_name="horas_extras_linhas")
    op.drop_table("horas_extras_linhas")
    op.drop_index("uq_horas_extras_aguardando_por_evento", table_name="horas_extras_do_evento")
    op.drop_index("ix_horas_extras_do_evento_event_id", table_name="horas_extras_do_evento")
    op.drop_table("horas_extras_do_evento")
