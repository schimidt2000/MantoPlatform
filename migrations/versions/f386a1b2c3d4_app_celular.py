"""Aplicativo de celular (feature 386).

Aditiva: duas tabelas novas, vazias, e uma coluna nula em ``talents``.

``app_aparelhos`` guarda um login com senha feito no aplicativo: prende a sessão ao celular, guarda o
SHA-256 do segredo da entrada direta (nunca o segredo) e o identificador de aviso. Exatamente um dono
(``CHECK``), uma linha ativa por instalação e um segredo por linha (índices únicos parciais).

``pedidos_de_exclusao`` guarda o pedido de exclusão de conta que as lojas exigem; os índices únicos
parciais impedem dois pedidos abertos da mesma pessoa ou, na página pública, da mesma identificação.

``talents.acesso_bloqueado_em`` é o bloqueio imediato do artista que pediu a exclusão.

O ``downgrade`` derruba as duas tabelas e a coluna; nada existente perde dado.

Revision ID: f386a1b2c3d4
Revises: f383a1b2c3d4
Create Date: 2026-12-12
"""

import sqlalchemy as sa
from alembic import op

revision = "f386a1b2c3d4"
down_revision = "f383a1b2c3d4"
branch_labels = None
depends_on = None


def _fk(nome: str, tabela: str, ao_apagar: str) -> sa.Column:
    return sa.Column(
        nome, sa.Integer(), sa.ForeignKey(f"{tabela}.id", ondelete=ao_apagar), nullable=True
    )


def upgrade() -> None:
    op.add_column("talents", sa.Column("acesso_bloqueado_em", sa.DateTime(), nullable=True))

    op.create_table(
        "app_aparelhos",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users", "CASCADE"),
        _fk("talent_id", "talents", "CASCADE"),
        sa.Column("instalacao_id", sa.String(64), nullable=False),
        sa.Column("plataforma", sa.String(10), nullable=False),
        sa.Column("nome", sa.String(120), nullable=True),
        sa.Column("versao_casca", sa.String(20), nullable=True),
        sa.Column("segredo_hash", sa.String(64), nullable=True),
        sa.Column("segredo_anterior_hash", sa.String(64), nullable=True),
        sa.Column("segredo_trocado_em", sa.DateTime(), nullable=True),
        sa.Column("aviso_token", sa.Text(), nullable=True),
        sa.Column("aviso_tipo", sa.String(10), nullable=True),
        sa.Column("aviso_token_em", sa.DateTime(), nullable=True),
        sa.Column("ultimo_aviso_em", sa.DateTime(), nullable=True),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("ultimo_uso_em", sa.DateTime(), nullable=False),
        sa.Column("revogado_em", sa.DateTime(), nullable=True),
        sa.Column("revogado_motivo", sa.String(20), nullable=True),
        sa.CheckConstraint(
            "(user_id IS NULL) <> (talent_id IS NULL)", name="ck_app_aparelhos_um_dono"
        ),
    )
    op.create_index("ix_app_aparelhos_user_id", "app_aparelhos", ["user_id"])
    op.create_index("ix_app_aparelhos_talent_id", "app_aparelhos", ["talent_id"])
    op.create_index("ix_app_aparelhos_segredo_anterior", "app_aparelhos", ["segredo_anterior_hash"])
    op.create_index(
        "uq_app_aparelhos_instalacao_ativa",
        "app_aparelhos",
        ["instalacao_id"],
        unique=True,
        postgresql_where=sa.text("revogado_em IS NULL"),
    )
    op.create_index(
        "uq_app_aparelhos_segredo",
        "app_aparelhos",
        ["segredo_hash"],
        unique=True,
        postgresql_where=sa.text("segredo_hash IS NOT NULL"),
    )
    op.create_index(
        "uq_app_aparelhos_aviso_token",
        "app_aparelhos",
        ["aviso_token"],
        unique=True,
        postgresql_where=sa.text("aviso_token IS NOT NULL"),
    )

    op.create_table(
        "pedidos_de_exclusao",
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("talent_id", "talents", "SET NULL"),
        _fk("user_id", "users", "SET NULL"),
        sa.Column("nome", sa.String(160), nullable=True),
        sa.Column("identificacao", sa.String(160), nullable=True),
        sa.Column("origem", sa.String(10), nullable=False),
        sa.Column("situacao", sa.String(12), nullable=False, server_default="aberto"),
        sa.Column("motivo_recusa", sa.String(300), nullable=True),
        sa.Column("criado_em", sa.DateTime(), nullable=False),
        sa.Column("prazo_em", sa.DateTime(), nullable=False),
        sa.Column("concluido_em", sa.DateTime(), nullable=True),
        _fk("concluido_por_id", "users", "SET NULL"),
    )
    op.create_index(
        "uq_pedidos_de_exclusao_aberto_por_talento",
        "pedidos_de_exclusao",
        ["talent_id"],
        unique=True,
        postgresql_where=sa.text("situacao = 'aberto' AND talent_id IS NOT NULL"),
    )
    op.create_index(
        "uq_pedidos_de_exclusao_aberto_por_usuario",
        "pedidos_de_exclusao",
        ["user_id"],
        unique=True,
        postgresql_where=sa.text("situacao = 'aberto' AND user_id IS NOT NULL"),
    )
    op.create_index(
        "uq_pedidos_de_exclusao_aberto_da_pagina",
        "pedidos_de_exclusao",
        ["identificacao"],
        unique=True,
        postgresql_where=sa.text("situacao = 'aberto' AND origem = 'pagina'"),
    )


def downgrade() -> None:
    op.drop_index("uq_pedidos_de_exclusao_aberto_da_pagina", table_name="pedidos_de_exclusao")
    op.drop_index("uq_pedidos_de_exclusao_aberto_por_usuario", table_name="pedidos_de_exclusao")
    op.drop_index("uq_pedidos_de_exclusao_aberto_por_talento", table_name="pedidos_de_exclusao")
    op.drop_table("pedidos_de_exclusao")

    op.drop_index("uq_app_aparelhos_aviso_token", table_name="app_aparelhos")
    op.drop_index("uq_app_aparelhos_segredo", table_name="app_aparelhos")
    op.drop_index("uq_app_aparelhos_instalacao_ativa", table_name="app_aparelhos")
    op.drop_index("ix_app_aparelhos_segredo_anterior", table_name="app_aparelhos")
    op.drop_index("ix_app_aparelhos_talent_id", table_name="app_aparelhos")
    op.drop_index("ix_app_aparelhos_user_id", table_name="app_aparelhos")
    op.drop_table("app_aparelhos")

    op.drop_column("talents", "acesso_bloqueado_em")
