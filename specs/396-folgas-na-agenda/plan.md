<!-- ADAPTADO PARA A MANTO (2026-09-08) — reaplicar após qualquer atualização do Spec Kit; para este
     arquivo o hash em .specify/integrations/speckit.manifest.json deixa de conferir de propósito. -->
# Plano de implementação: 396 — Quem está de folga aparece na agenda

**Branch**: `396-folgas-na-agenda` | **Data**: 2026-12-21 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/396-folgas-na-agenda/spec.md`

## Resumo

O RH já guarda férias, ausências e dias sem expediente. A feature junta os três numa leitura por janela de
datas (`app/rh/folgas_ops.py`, `GET /api/rh/folgas`, só Superadmin). A agenda desenha esses dados como faixas
de vários dias na visão Mês e como uma lista "Fora hoje" na visão Dia. O RH ganha `POST /api/rh/pessoas/<id>/folgas`,
que cria uma ausência `combinada` já aceita. Sem migration.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) no frontend

**Dependências principais**: as de sempre; nada novo.

**Armazenamento**: PostgreSQL. Lê `rh_ferias_lancamentos`, `rh_ausencias`, `rh_dias_sem_expediente`; escreve
só em `rh_ausencias`.

**Verificação**: `specs/396-folgas-na-agenda/verify_396.py` contra o espelho `manto_396` (ver Rastreamento de
complexidade); `cd frontend && npm run typecheck`; Agenda e RH abertos no Browser pane a 390 px e em tela larga.

**Plataforma-alvo**: SPA interna (`frontend/apps/internal`).

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: três consultas por pedido (uma por tabela), janela de até 100 dias; a agenda faz um
pedido por mês exibido (a grade de 6 semanas pede do primeiro ao último dia visível).

**Restrições**: sem rota pública; o pedido das folgas só sai para Superadmin (`useCurrentUser().is_superadmin`),
o servidor recusa os outros com 403; motivo de ausência nunca sai na leitura da agenda.

**Escala/escopo**: 0 tabelas, 2 endpoints, 1 módulo `_ops`, 2 componentes novos (`FaixasDeFolga` dentro da
grade, `ForaHoje`), 1 bloco novo na ficha do RH (`LancarFolga`).

## Constitution Check

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | reusa `_require_rh`, `json_recusa_rh`, `RhRecusa`/`campo`, `ausencia_ops._periodo` e `_conferir_ferias`, `jornada_ops.travar_pessoa`, `relogio`; o front reusa `apiFetch`, `useCurrentUser`, `INPUT/LABEL/ERRO`, `mensagemDoErro` |
| II. Padrões de código | type hints/docstrings; TS estrito; `ruff check` nos tocados, `ruff format` só no arquivo novo |
| III. Camadas / API First | `folgas_ops.py` puro; rotas em `rh_read.py`/`rh_write.py` só gate + chamada + serialização (módulos já importados em `app/api/__init__.py`) |
| IV. Não quebrar o que funciona | aditiva; `CalendarGrid` ganha prop opcional (sem ela desenha igual); `_conferir_ferias` ganha texto opcional, o padrão segue o mesmo |
| V. UI/UX com feedback | TanStack Query; botão com `loading`; erro no campo; mensagem de sucesso |
| VI. Esteira (Nível 1) | esteira completa nesta pasta |
| VII. Living Spec | spec antes do código |
| VIII. Verify antes do núcleo | `verify_396.py` escrito antes de `folgas_ops.py`, falhando por 404 das rotas |
| IX. Dinheiro BRL | não se aplica |
| X. Mobile-first público | não é superfície pública; mesmo assim conferida a 390 px (preferência do dono) |
| XI. Framer Motion | sem animação nova; a grade já entra com a da página |
| XII. Combobox / Maps | não se aplica |
| XIII. RBAC declarado | as duas rotas: só Superadmin real; linhas em `docs/01` §4.3 |
| XIV. Config / efeito externo | nada externo; a folga lançada pelo RH não manda aviso (o RH é quem decide) |
| XV. Texto por superfície | interno operacional: "Férias", "Folga", "Ausência", "Fora hoje", "Lançar folga"; erro "A pessoa está de férias nesse período." |
| Stack | sem migration; sem Jinja |
| Operação e Deploy | não toca `startCommand`; deploy de backend + frontend junto |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/396-folgas-na-agenda/
├── spec.md · plan.md · research.md · data-model.md · quickstart.md
├── contracts/api.md
├── checklists/requirements.md
├── tasks.md
└── verify_396.py
```

### Código

```text
app/rh/folgas_ops.py                                   # NOVO: leitura por janela + lançar folga
app/rh/ausencia_ops.py                                 # _conferir_ferias aceita o texto da recusa
app/api/rh_read.py                                     # GET /api/rh/folgas
app/api/rh_write.py                                    # POST /api/rh/pessoas/<id>/folgas
frontend/apps/internal/src/lib/folgas.ts               # NOVO: tipos, useFolgas, useLancarFolga, faixas por semana
frontend/apps/internal/src/components/CalendarGrid.tsx # prop `folgas` + faixas no alto da semana
frontend/apps/internal/src/components/ForaHoje.tsx     # NOVO: lista do dia
frontend/apps/internal/src/components/DayTimelineView.tsx  # mostra ForaHoje
frontend/apps/internal/src/pages/AgendaPage.tsx        # pede folgas só para Superadmin; grade sem evento
frontend/apps/internal/src/components/Rh/LancarFolga.tsx   # NOVO: bloco na ficha
frontend/apps/internal/src/pages/RhPessoaPage.tsx      # mostra LancarFolga
```

**Decisão de estrutura**: o dado é do RH (gate, privacidade, modelo), então a leitura mora em `app/rh/` e na
rota `rh_*`; a agenda só consome. A divisão do período em faixas por semana é conta de tela, feita no front
(`lib/folgas.ts`, função pura) para a grade decidir o que mostra.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Verify contra `manto_396`, não `manto_local` (Princípio VIII) | o `manto_local` está parado antes da 363 (sem `rh_*` nem `users.admitido_em`) | refazer o `manto_local` apagaria o esquema de branches sem push de outras sessões; `manto_396` é o dump de produção de 21/12 02h |
