---
description: "Tasks da feature 368 — cachê alterado depois de ir ao banco"
---
# Tasks: Cachê alterado depois de ir ao banco avisa os Superadmins

**Input**: artefatos em `/specs/368-cache-alterado-no-banco/`

**Verificação**: `specs/368-cache-alterado-no-banco/verify_368.py` contra `manto_local`, escrito na
Foundational, antes do núcleo.

## Phase 1: Setup

- [x] T001 Ler as notas de domínio e decisões que tocam a mudança (`docs/regras-de-negocio/financeiro.md`,
      `agenda-e-eventos.md`; `docs/decisoes/README.md`)

## Phase 2: Foundational

- [x] T002 `AlteracaoDeCache` em `app/models.py` conforme `data-model.md`
- [x] T003 Migration manual `migrations/versions/f368a1b2c3d4_alteracoes_de_cache.py`
      (`down_revision = "f363a1b2c3d4"`; índice parcial de pendentes); aplicar no `manto_local`
- [x] T004 `KIND_CACHE_ALTERADO_DEPOIS_DO_BANCO` no catálogo de `app/notificacoes/notificacoes_ops.py`
      (destinatários: Superadmin)
- [x] T005 **`specs/368-cache-alterado-no-banco/verify_368.py`** com os cenários 1–10 da spec, escrito
      AGORA e falhando nos cenários ainda não construídos

**Checkpoint**: tabela no `manto_local`, verify falhando pelos motivos certos.

## Phase 3: História 1 — valor mudou depois do banco (P1) 🎯 MVP

- [x] T006 [US1] `app/financeiro/alteracao_cache_ops.py`: `Foto`, `tirar_foto`, `registrar` (grava,
      flush, emite o aviso sem o autor), `frase_para_quem_salvou`
- [x] T007 [US1] `app/calendar/casting_ops.py` `assign_role`: foto antes; `payment_status = "nao_pago"`
      só quando a pessoa muda; `registrar` antes do primeiro commit; parâmetro `avisos`
- [x] T008 [US1] `app/api/agenda_write.py` `api_assign_role`: passa `avisos` e devolve em `warnings`
- [x] T009 [P] [US1] `frontend/apps/internal/src/lib/casting.ts`: `useAssignRole(eventId, onAvisos)`
- [x] T010 [US1] `frontend/apps/internal/src/components/EventDetail/CastingSection.tsx`: o card entrega
      os avisos ao banner da seção

**Checkpoint**: cenários 1–4 verdes.

## Phase 4: História 2 — Planilha mostra até conferir (P1)

- [x] T011 [US2] `alteracao_cache_ops`: `pendentes`, `serializar`, `anotar_itens`, `conferir`
- [x] T012 [US2] `app/api/financeiro_read.py` `api_financeiro_pagamentos`: `alteracoes_pendentes`,
      `pode_conferir_alteracoes`, `item.alteracao` (também nos atrasados)
- [x] T013 [US2] `app/api/financeiro_write.py`: `POST /api/financeiro/alteracoes-de-cache/<id>/conferido`
      (só Superadmin; 404; 409 `ja_conferida`; lê os avisos do sino da alteração)
- [x] T014 [P] [US2] `frontend/apps/internal/src/lib/pagamentos.ts`: tipos + `useConferirAlteracao`
- [x] T015 [US2] `frontend/apps/internal/src/pages/PagamentosPage.tsx`: bloco "Alterações depois do banco"
- [x] T016 [US2] `frontend/apps/internal/src/components/Pagamentos/PagamentoItemViews.tsx`: marca
      "era → agora" no item

**Checkpoint**: cenários 5–6b verdes.

## Phase 5: História 3 — troca, retirada e exclusão (P2)

- [x] T017 [US3] `assign_role`: troca e retirada passam pelo `registrar` (já coberto pelo T007; conferir)
- [x] T018 [US3] `casting_ops.delete_role`: foto antes da exclusão, `registrar(role=None)`, frase em `avisos`

**Checkpoint**: cenários 7–8 verdes.

## Phase 6: História 4 — "Editar tudo" (P2)

- [x] T019 [US4] `app/calendar/event_ops.py` `_reconcile_characters`: foto de cada vaga existente;
      Não pago quando a pessoa muda; `registrar` depois do cachê da 356; remoção e coordenador; frase no
      `warnings`

**Checkpoint**: cenário 9 verde.

## Phase 7: Portões e docs

- [x] T020 `verify_368.py` inteiro verde; `ruff check` nos tocados; `ruff format` no `_ops` novo e na migration
- [x] T021 `cd frontend && npm run typecheck`
- [x] T022 Tela aberta (card e Planilha, desktop e 390 px) — skill `manto-conferir-tela`
- [x] T023 Docs: `docs/01` (tabela, endpoint §4.3, campos da Planilha), `docs/02`, `docs/03` (entrada +
      índice), `docs/regras-de-negocio/financeiro.md` e `agenda-e-eventos.md`, nota em `docs/decisoes/`
      + linha no README, `docs/05` (pendência do "Salvar volta para Não pago")
