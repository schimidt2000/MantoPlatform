"""Ponto: justificativa da batida fora do horário e lembretes no celular (feature 376).

Aditiva: uma coluna em ``ponto_marcacoes``, duas em ``site_settings``, uma em ``users`` e a tabela
``ponto_lembretes``, vazia. Nenhuma coluna existente muda de tipo ou de sentido.

``ponto_marcacoes.justificativa`` é o que a pessoa escreve ao bater a entrada ou a saída da sede
fora do previsto; o ``motivo`` da mesma tabela continua sendo o do ajuste lançado pelo RH.

``ponto_lembretes`` é a trava contra o lembrete em dobro: o servidor roda mais de um processo e só
quem consegue inserir ``(user_id, dia, tipo)`` manda. A restrição única é a regra, não otimização.

As colunas novas nascem com valor (15 minutos, 12:00, lembretes ligados), mas nada é enviado por
isso: lembrete só sai para quem registrar um aparelho, e o envio depende das chaves de aviso já
configuradas (feature 332).

O ``downgrade`` derruba a tabela e as colunas novas; nada existente perde dado.

Reencadeada no lote de 07/12/2026: nasceu sobre ``f363a1b2c3d4``, como a 368 e a 369; a ordem do
lote é f363 → f368 → f369 → f376.

Revision ID: f376a1b2c3d4
Revises: f369a1b2c3d4
Create Date: 2026-12-07
"""

import sqlalchemy as sa
from alembic import op

revision = "f376a1b2c3d4"
down_revision = "f369a1b2c3d4"
branch_labels = None
depends_on = None

TIPOS_DE_LEMBRETE = "('entrada','almoco','almoco_volta','saida')"


def upgrade():
    op.add_column("ponto_marcacoes", sa.Column("justificativa", sa.Text(), nullable=True))
    op.add_column(
        "site_settings",
        sa.Column("ponto_justificar_apos_min", sa.Integer(), nullable=False, server_default="15"),
    )
    op.add_column(
        "site_settings",
        sa.Column("ponto_lembrete_almoco", sa.Time(), nullable=False, server_default="12:00"),
    )
    op.add_column(
        "users",
        sa.Column("ponto_lembretes", sa.Boolean(), nullable=False, server_default="true"),
    )

    op.create_table(
        "ponto_lembretes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id", name="fk_ponto_lembretes_user_id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("dia", sa.Date(), nullable=False),
        sa.Column("tipo", sa.String(length=20), nullable=False),
        sa.Column("enviado_em", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("user_id", "dia", "tipo", name="uq_ponto_lembretes_pessoa_dia_tipo"),
        sa.CheckConstraint(f"tipo IN {TIPOS_DE_LEMBRETE}", name="ck_ponto_lembretes_tipo"),
    )


def downgrade():
    op.drop_table("ponto_lembretes")
    op.drop_column("users", "ponto_lembretes")
    op.drop_column("site_settings", "ponto_lembrete_almoco")
    op.drop_column("site_settings", "ponto_justificar_apos_min")
    op.drop_column("ponto_marcacoes", "justificativa")
