---
description: "Tasks da feature 396 — quem está de folga aparece na agenda"
---
# Tasks: 396 — Quem está de folga aparece na agenda

**Input**: `specs/396-folgas-na-agenda/` (spec, plan, research, data-model, contracts/api.md)

**Verificação**: `verify_396.py` contra `manto_396` (exceção registrada no plano), escrito na fase 2, antes do
núcleo.

## Phase 1: Setup

- [x] T001 `.specify/feature.json` aponta para `specs/396-folgas-na-agenda`; `.local-db-url` da worktree aponta
      para `manto_396`

## Phase 2: Foundational

- [x] T002 **`specs/396-folgas-na-agenda/verify_396.py`** — os 11 cenários da spec (login pela API; escrita
      conferida por conexão separada; cenários 6 e 10 DEVEM falhar com 403; limpeza no `finally`). Roda AGORA e
      falha por 404 nas duas rotas
- [x] T003 `app/rh/ausencia_ops.py`: `_conferir_ferias` aceita o texto da recusa (padrão inalterado)

**Checkpoint**: verify falhando pelos motivos certos.

## Phase 3: História 1 — faixas no Mês (P1) 🎯 MVP

- [x] T004 [US1] `app/rh/folgas_ops.py` (novo): `no_periodo(inicio, fim)` — validação da janela (≤ 100 dias) e as
      três leituras do data-model, serializadas e ordenadas
- [x] T005 [US1] `app/api/rh_read.py`: `GET /api/rh/folgas` com `_require_rh()` no início
- [x] T006 [P] [US1] `frontend/apps/internal/src/lib/folgas.ts` (novo): tipos, `useFolgas(inicio, fim, ligado)`,
      `rotuloDaFolga`, `faixasDaSemana` (corte por semana + pistas), `foraNoDia`
- [x] T007 [US1] `frontend/apps/internal/src/components/CalendarGrid.tsx`: prop opcional `folgas`; camada de faixas
      no alto de cada semana; célula reserva a altura das pistas; faixa de pessoa leva a `/rh/pessoas/<id>`
- [x] T008 [US1] `frontend/apps/internal/src/pages/AgendaPage.tsx`: pede as folgas da grade visível só para
      Superadmin; mês sem evento mas com folga mostra a grade

**Checkpoint**: cenários 1 a 6 do verify OK; Mês aberto na tela.

## Phase 4: História 2 — "Fora hoje" no Dia (P2)

- [x] T009 [P] [US2] `frontend/apps/internal/src/components/ForaHoje.tsx` (novo) + uso em `DayTimelineView.tsx`
      (só Superadmin)

## Phase 5: História 3 — o RH lança folga (P2)

- [x] T010 [US3] `app/rh/folgas_ops.py`: `lancar_folga(pessoa, inicio, fim, motivo, autor)`
- [x] T011 [US3] `app/api/rh_write.py`: `POST /api/rh/pessoas/<id>/folgas`
- [x] T012 [US3] `frontend/apps/internal/src/lib/folgas.ts`: `useLancarFolga`;
      `frontend/apps/internal/src/components/Rh/LancarFolga.tsx` (novo) e uso em `RhPessoaPage.tsx`

**Checkpoint**: cenários 7 a 10 OK.

## Phase 6: Polish e portões

- [x] T013 `verify_396.py` inteiro verde; `ruff check` nos tocados, `ruff format` só nos novos; `npm run typecheck`
- [x] T014 Telas abertas (skill `manto-conferir-tela`): Mês dez/jan com faixas a 390 px e larga, Dia, ficha do RH;
      papel comum sem faixas
- [x] T015 Docs: `docs/01` §4.3 (duas linhas), `docs/02` (Agenda, RH), `docs/03` (entrada + índice),
      `docs/regras-de-negocio/rh.md` (folga lançada pelo RH; agenda lê as folgas)

## Dependências

T002 → T004/T005 → T007/T008; T006 em paralelo com T004; T010 → T011 → T012; T013–T015 por último.
