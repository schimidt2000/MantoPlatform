"""frentes por ocasião: entram 15 anos, casamento e festa adulta; sai social (feature 369)

Só dados, nenhuma coluna muda:
- `marketing_frentes`: entram `quinze_anos`, `casamento` e `adulta`; `social` sai. O slug `festas` fica (é a
  festa infantil), então as festas gravadas e as campanhas `FESTA` não mudam de lugar;
- `marketing_calendario`: 12 meses para cada frente nova; o foco, a meta e a verba de `social` são copiados para
  15 anos e casamento; as 12 linhas de `social` saem pelo cascade;
- quem apontava para `social` perde a frente: `calendar_events.frente` e `marketing_posts.frente` /
  `marketing_propostas.frente` viram nulos (a sugestão refaz o evento pelo título e pelo formulário), e a
  correção manual de campanha (`marketing_campanha_frentes`) é apagada (a campanha volta a valer pelo nome).
  Em 01/12/2026 nenhuma linha da produção apontava para `social`.

O downgrade devolve `social` (15 anos e casamento voltam para ela) e põe a festa adulta em `festas`.

Revision ID: f369a1b2c3d4
Revises: f368a1b2c3d4
Create Date: 2026-12-01

Reencadeada no lote de 07/12/2026: nasceu sobre `f363a1b2c3d4`, como a 368 e a 376; a ordem do lote é
f363 → f368 → f369 → f376.
"""

import sqlalchemy as sa
from alembic import op

revision = "f369a1b2c3d4"
down_revision = "f368a1b2c3d4"
branch_labels = None
depends_on = None

NOVAS = ("quinze_anos", "casamento", "adulta")
# As frentes novas que herdam o calendário de `social`; a adulta nasce sem foco (o dono escreve).
HERDAM_DE_SOCIAL = ("quinze_anos", "casamento")
# Tabelas sem FK que guardam o slug da frente em texto.
_SEM_FK = ("marketing_posts", "marketing_propostas")


def upgrade():
    conn = op.get_bind()
    for slug in NOVAS:
        conn.execute(
            sa.text(
                "INSERT INTO marketing_frentes (slug) VALUES (:s) ON CONFLICT (slug) DO NOTHING"
            ),
            {"s": slug},
        )
    for slug in NOVAS:
        conn.execute(
            sa.text(
                """
                INSERT INTO marketing_calendario (frente, mes, meta_vendas, verba, foco)
                SELECT :novo, m.mes, s.meta_vendas, s.verba, s.foco
                FROM generate_series(1, 12) AS m(mes)
                LEFT JOIN marketing_calendario s
                       ON s.frente = 'social' AND s.mes = m.mes AND :herda
                ON CONFLICT ON CONSTRAINT uq_marketing_calendario_frente_mes DO NOTHING
                """
            ),
            {"novo": slug, "herda": slug in HERDAM_DE_SOCIAL},
        )
    conn.execute(sa.text("UPDATE calendar_events SET frente = NULL WHERE frente = 'social'"))
    for tabela in _SEM_FK:
        conn.execute(sa.text(f"UPDATE {tabela} SET frente = NULL WHERE frente = 'social'"))
    conn.execute(sa.text("DELETE FROM marketing_campanha_frentes WHERE frente = 'social'"))
    # O cascade leva as 12 linhas do calendário de `social`.
    conn.execute(sa.text("DELETE FROM marketing_frentes WHERE slug = 'social'"))


def downgrade():
    conn = op.get_bind()
    conn.execute(
        sa.text(
            "INSERT INTO marketing_frentes (slug) VALUES ('social') ON CONFLICT (slug) DO NOTHING"
        )
    )
    conn.execute(
        sa.text(
            """
            INSERT INTO marketing_calendario (frente, mes, meta_vendas, verba, foco)
            SELECT 'social', mes, meta_vendas, verba, foco FROM marketing_calendario WHERE frente = 'quinze_anos'
            ON CONFLICT ON CONSTRAINT uq_marketing_calendario_frente_mes DO NOTHING
            """
        )
    )
    mapa = {"quinze_anos": "social", "casamento": "social", "adulta": "festas"}
    for velho, novo in mapa.items():
        conn.execute(
            sa.text("UPDATE calendar_events SET frente = :novo WHERE frente = :velho"),
            {"novo": novo, "velho": velho},
        )
        for tabela in (*_SEM_FK, "marketing_campanha_frentes"):
            conn.execute(
                sa.text(f"UPDATE {tabela} SET frente = :novo WHERE frente = :velho"),
                {"novo": novo, "velho": velho},
            )
    for slug in NOVAS:
        conn.execute(sa.text("DELETE FROM marketing_frentes WHERE slug = :s"), {"s": slug})
