---
data: 2026-07-03
situacao: vigente
feature: "107"
dominio: arquitetura
---

# Migration se escreve à mão; o autogenerate é proibido

## Contexto

- Na 004 (Gastos Especiais, 30/05/2026), o plano previa `flask db migrate`. O autogenerate
  trouxe divergências antigas entre models e banco: FKs sem nome em `crm_deals`/`talent_media` e
  um UNIQUE em `password_reset_token`. Isso quebrou o batch no SQLite.
- Não houve incidente em produção; o alarme foi essa falha. Até a 296, o `DEVELOPMENT.md` ainda
  ensinava `flask db migrate`.

## Decisão

- A migration é escrita à mão, com `down_revision` igual ao head atual e só a mudança da feature.
  Virou regra na 107 (constituição 1.3.0).
- `flask db migrate` está no `deny` do `.claude/settings.json` desde a 296.

## Alternativas descartadas

- Não registrado.

## Consequências

- O `startCommand` roda `flask db upgrade` no start. Uma migration carregando o drift derrubaria
  a produção, e start que falha num serviço com disco deixa tudo fora (lição do incidente 263).
- O drift continua lá (`docs/05`, dívida 23). A 271 achou uma "restrição fantasma": o model ainda
  declara um UNIQUE que o banco não tem mais, e o autogenerate o recriaria.
- Migração destrutiva exige ensaio em banco descartável com dump fresco (`DEVELOPMENT.md`
  §Migrations). Migrations de branches paralelas são reencadeadas em fila no lote (ver `docs/03`,
  lotes de 17/11).

## Fontes

- `migrations/versions/f1a2b3c4d5e6_special_expenses_table.py` (docstring) · `specs/004-gastos-especiais/plan.md`.
- `specs/107-constituicao-auditoria-sistema/research.md` · constituição §Operação e Deploy.
- `docs/03`, entradas 263, 271 e 296 · `CLAUDE.md` §4.
