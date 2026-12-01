"""Ponto da equipe, ausência e férias (feature 363).

Aditiva: nove tabelas novas, vazias, quatro colunas em ``users`` e quatro em ``site_settings``.
Nenhuma coluna existente muda de tipo ou de sentido, e nenhum dado é carregado aqui: a feature nasce
inerte, e ninguém bate ponto antes de o RH definir a sede e cadastrar a jornada da pessoa.

``calendar_events`` e ``event_roles`` não são tocadas. As FKs para evento são ``SET NULL`` (marcação,
tentativa e pedido guardam o título copiado) ou ``CASCADE`` (a posição do evento), para a exclusão de
evento seguir funcionando sem depender de ``_clear_event_side_tables``. O dono do registro
(``user_id``) não tem ``ON DELETE``: ``user_ops.delete_user`` barra a exclusão de quem tem histórico.

Os três índices parciais únicos são a regra, não otimização: uma jornada vigente por pessoa, uma
batida viva de cada tipo por dia (a idempotência do toque duplo) e uma falta descontada das férias
uma vez só.

O ``downgrade`` derruba tabelas e colunas novas; nada existente perde dado.

Revision ID: f363a1b2c3d4
Revises: f364a1b2c3d4
Create Date: 2026-11-25
"""

import sqlalchemy as sa
from alembic import op

revision = "f363a1b2c3d4"
# Nasceu sobre f360a1b2c3d4 e foi reencadeada em 30/11/2026: a 364 publicou antes (27/11).
down_revision = "f364a1b2c3d4"
branch_labels = None
depends_on = None

TIPOS_DE_BATIDA = "('entrada','almoco_saida','almoco_volta','saida')"


def _fk(
    coluna: str, alvo: str, tabela: str, ondelete: str | None, nullable: bool = True
) -> sa.Column:
    return sa.Column(
        coluna,
        sa.Integer(),
        sa.ForeignKey(alvo, name=f"fk_{tabela}_{coluna}", ondelete=ondelete),
        nullable=nullable,
    )


def _posicao() -> list[sa.Column]:
    return [
        sa.Column("lat", sa.Numeric(9, 6), nullable=True),
        sa.Column("lng", sa.Numeric(9, 6), nullable=True),
    ]


def upgrade():
    # ── colunas novas ──────────────────────────────────────────────────────────────────────────
    op.add_column("users", sa.Column("talent_id", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("admitido_em", sa.Date(), nullable=True))
    op.add_column("users", sa.Column("ferias_dias_por_ano", sa.Integer(), nullable=True))
    op.add_column("users", sa.Column("ponto_ciencia_em", sa.DateTime(), nullable=True))
    op.create_foreign_key(
        "fk_users_talent_id", "users", "talents", ["talent_id"], ["id"], ondelete="SET NULL"
    )
    op.create_unique_constraint("uq_users_talent_id", "users", ["talent_id"])

    op.add_column("site_settings", sa.Column("ponto_sede_lat", sa.Numeric(9, 6), nullable=True))
    op.add_column("site_settings", sa.Column("ponto_sede_lng", sa.Numeric(9, 6), nullable=True))
    op.add_column(
        "site_settings",
        sa.Column("ponto_raio_sede_m", sa.Integer(), nullable=False, server_default="300"),
    )
    op.add_column(
        "site_settings",
        sa.Column("ponto_raio_evento_m", sa.Integer(), nullable=False, server_default="500"),
    )

    # ── jornada ────────────────────────────────────────────────────────────────────────────────
    t = "rh_jornadas"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("inicio_em", sa.Date(), nullable=False),
        sa.Column("fim_em", sa.Date(), nullable=True),
        sa.Column("dias_json", sa.Text(), nullable=False, server_default="[]"),
        _fk("criado_por", "users.id", t, "SET NULL"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_rh_jornadas_user_id", t, ["user_id"])
    op.create_index(
        "uq_rh_jornadas_vigente",
        t,
        ["user_id"],
        unique=True,
        postgresql_where=sa.text("fim_em IS NULL"),
        sqlite_where=sa.text("fim_em IS NULL"),
    )

    # ── pedido de ajuste (antes da marcação, que aponta para ele) ──────────────────────────────
    t = "ponto_pedidos_ajuste"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("dia", sa.Date(), nullable=False),
        sa.Column("tipo", sa.String(20), nullable=False),
        sa.Column("hora", sa.Time(), nullable=False),
        sa.Column("motivo", sa.Text(), nullable=False),
        _fk("event_id", "calendar_events.id", t, "SET NULL"),
        sa.Column("evento_titulo", sa.String(500), nullable=True),
        sa.Column("situacao", sa.String(20), nullable=False, server_default="a_decidir"),
        _fk("decidido_por", "users.id", t, "SET NULL"),
        sa.Column("decidido_em", sa.DateTime(), nullable=True),
        sa.Column("motivo_recusa", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.CheckConstraint(f"tipo IN {TIPOS_DE_BATIDA}", name="ck_ponto_pedidos_tipo"),
        sa.CheckConstraint(
            "situacao IN ('a_decidir','aceito','recusado','cancelado')",
            name="ck_ponto_pedidos_situacao",
        ),
    )
    op.create_index("ix_ponto_pedidos_ajuste_user_dia", t, ["user_id", "dia"])

    # ── marcação ───────────────────────────────────────────────────────────────────────────────
    t = "ponto_marcacoes"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("dia", sa.Date(), nullable=False),
        sa.Column("tipo", sa.String(20), nullable=False),
        sa.Column("marcado_em", sa.DateTime(), nullable=False),
        sa.Column("origem", sa.String(10), nullable=False, server_default="batida"),
        *_posicao(),
        sa.Column("precisao_m", sa.Integer(), nullable=True),
        sa.Column("distancia_m", sa.Integer(), nullable=True),
        _fk("event_id", "calendar_events.id", t, "SET NULL"),
        sa.Column("evento_titulo", sa.String(500), nullable=True),
        _fk("pedido_id", "ponto_pedidos_ajuste.id", t, "SET NULL"),
        _fk("substitui_id", "ponto_marcacoes.id", t, "SET NULL"),
        sa.Column("motivo", sa.Text(), nullable=True),
        _fk("criado_por", "users.id", t, "SET NULL"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("anulada_em", sa.DateTime(), nullable=True),
        _fk("anulada_por", "users.id", t, "SET NULL"),
        sa.Column("anulada_motivo", sa.Text(), nullable=True),
        sa.Column("revista_em", sa.DateTime(), nullable=True),
        _fk("revista_por", "users.id", t, "SET NULL"),
        sa.CheckConstraint(f"tipo IN {TIPOS_DE_BATIDA}", name="ck_ponto_marcacoes_tipo"),
        sa.CheckConstraint("origem IN ('batida','ajuste')", name="ck_ponto_marcacoes_origem"),
    )
    op.create_index("ix_ponto_marcacoes_user_dia", t, ["user_id", "dia"])
    op.create_index("ix_ponto_marcacoes_event_id", t, ["event_id"])
    op.create_index(
        "uq_ponto_marcacao_viva",
        t,
        ["user_id", "dia", "tipo"],
        unique=True,
        postgresql_where=sa.text("anulada_em IS NULL"),
        sqlite_where=sa.text("anulada_em IS NULL"),
    )

    # ── tentativa recusada ─────────────────────────────────────────────────────────────────────
    t = "ponto_tentativas"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("dia", sa.Date(), nullable=False),
        sa.Column("tentado_em", sa.DateTime(), nullable=False),
        sa.Column("tipo", sa.String(20), nullable=False),
        *_posicao(),
        sa.Column("precisao_m", sa.Integer(), nullable=True),
        sa.Column("distancia_m", sa.Integer(), nullable=True),
        _fk("event_id", "calendar_events.id", t, "SET NULL"),
        sa.Column("motivo_recusa", sa.String(30), nullable=False),
    )
    op.create_index("ix_ponto_tentativas_user_dia", t, ["user_id", "dia"])

    # ── ausência e anexos ──────────────────────────────────────────────────────────────────────
    t = "rh_ausencias"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("tipo", sa.String(20), nullable=False),
        sa.Column("inicio", sa.Date(), nullable=False),
        sa.Column("fim", sa.Date(), nullable=False),
        sa.Column("hora_inicio", sa.Time(), nullable=True),
        sa.Column("hora_fim", sa.Time(), nullable=True),
        sa.Column("motivo", sa.Text(), nullable=True),
        sa.Column("situacao", sa.String(20), nullable=False, server_default="a_decidir"),
        _fk("decidido_por", "users.id", t, "SET NULL"),
        sa.Column("decidido_em", sa.DateTime(), nullable=True),
        sa.Column("motivo_recusa", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.CheckConstraint(
            "tipo IN ('atestado','combinada','outro','falta')", name="ck_rh_ausencias_tipo"
        ),
        sa.CheckConstraint(
            "situacao IN ('a_decidir','aceita','recusada','cancelada')",
            name="ck_rh_ausencias_situacao",
        ),
        sa.CheckConstraint("fim >= inicio", name="ck_rh_ausencias_periodo"),
    )
    op.create_index("ix_rh_ausencias_user_inicio", t, ["user_id", "inicio"])

    t = "rh_ausencia_anexos"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("ausencia_id", "rh_ausencias.id", t, "CASCADE", nullable=False),
        sa.Column("path", sa.String(300), nullable=False),
        sa.Column("nome_original", sa.String(200), nullable=True),
        sa.Column("enviado_em", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_rh_ausencia_anexos_ausencia_id", t, ["ausencia_id"])
    op.create_index("ix_rh_ausencia_anexos_path", t, ["path"])

    # ── dia sem expediente ─────────────────────────────────────────────────────────────────────
    t = "rh_dias_sem_expediente"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("dia", sa.Date(), nullable=False),
        sa.Column("nome", sa.String(120), nullable=False),
        _fk("criado_por", "users.id", t, "SET NULL"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.UniqueConstraint("dia", name="uq_rh_dias_sem_expediente_dia"),
    )

    # ── férias ─────────────────────────────────────────────────────────────────────────────────
    t = "rh_ferias_lancamentos"
    op.create_table(
        t,
        sa.Column("id", sa.Integer(), primary_key=True),
        _fk("user_id", "users.id", t, None, nullable=False),
        sa.Column("tipo", sa.String(20), nullable=False),
        sa.Column("inicio", sa.Date(), nullable=True),
        sa.Column("fim", sa.Date(), nullable=True),
        sa.Column("dias", sa.Integer(), nullable=False),
        sa.Column("motivo", sa.Text(), nullable=True),
        _fk("criado_por", "users.id", t, "SET NULL"),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("removido_em", sa.DateTime(), nullable=True),
        _fk("removido_por", "users.id", t, "SET NULL"),
        sa.CheckConstraint("tipo IN ('periodo','falta','ajuste')", name="ck_rh_ferias_tipo"),
    )
    op.create_index("ix_rh_ferias_lancamentos_user_id", t, ["user_id"])
    op.create_index(
        "uq_ferias_falta_viva",
        t,
        ["user_id", "inicio"],
        unique=True,
        postgresql_where=sa.text("tipo = 'falta' AND removido_em IS NULL"),
        sqlite_where=sa.text("tipo = 'falta' AND removido_em IS NULL"),
    )

    # ── posição do evento ──────────────────────────────────────────────────────────────────────
    t = "evento_posicoes"
    op.create_table(
        t,
        sa.Column(
            "event_id",
            sa.Integer(),
            sa.ForeignKey(
                "calendar_events.id", name="fk_evento_posicoes_event_id", ondelete="CASCADE"
            ),
            primary_key=True,
        ),
        sa.Column("endereco", sa.String(500), nullable=True),
        *_posicao(),
        sa.Column("consultado_em", sa.DateTime(), nullable=False),
    )


def downgrade():
    op.drop_table("evento_posicoes")
    op.drop_index("uq_ferias_falta_viva", table_name="rh_ferias_lancamentos")
    op.drop_index("ix_rh_ferias_lancamentos_user_id", table_name="rh_ferias_lancamentos")
    op.drop_table("rh_ferias_lancamentos")
    op.drop_table("rh_dias_sem_expediente")
    op.drop_index("ix_rh_ausencia_anexos_path", table_name="rh_ausencia_anexos")
    op.drop_index("ix_rh_ausencia_anexos_ausencia_id", table_name="rh_ausencia_anexos")
    op.drop_table("rh_ausencia_anexos")
    op.drop_index("ix_rh_ausencias_user_inicio", table_name="rh_ausencias")
    op.drop_table("rh_ausencias")
    op.drop_index("ix_ponto_tentativas_user_dia", table_name="ponto_tentativas")
    op.drop_table("ponto_tentativas")
    op.drop_index("uq_ponto_marcacao_viva", table_name="ponto_marcacoes")
    op.drop_index("ix_ponto_marcacoes_event_id", table_name="ponto_marcacoes")
    op.drop_index("ix_ponto_marcacoes_user_dia", table_name="ponto_marcacoes")
    op.drop_table("ponto_marcacoes")
    op.drop_index("ix_ponto_pedidos_ajuste_user_dia", table_name="ponto_pedidos_ajuste")
    op.drop_table("ponto_pedidos_ajuste")
    op.drop_index("uq_rh_jornadas_vigente", table_name="rh_jornadas")
    op.drop_index("ix_rh_jornadas_user_id", table_name="rh_jornadas")
    op.drop_table("rh_jornadas")

    for coluna in ("ponto_raio_evento_m", "ponto_raio_sede_m", "ponto_sede_lng", "ponto_sede_lat"):
        op.drop_column("site_settings", coluna)
    op.drop_constraint("uq_users_talent_id", "users", type_="unique")
    op.drop_constraint("fk_users_talent_id", "users", type_="foreignkey")
    for coluna in ("ponto_ciencia_em", "ferias_dias_por_ano", "admitido_em", "talent_id"):
        op.drop_column("users", coluna)
