---
description: "Tasks da feature 374 — Hora extra no dia do evento"
---
# Tasks: 374 — Hora extra no dia do evento

**Input**: artefatos em `/specs/374-calculadora-hora-extra/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md, data-model.md,
contracts/api.md

**Verificação**: `specs/374-calculadora-hora-extra/verify_374.py` contra o espelho `manto_374`, escrito
na fase Foundational, antes do núcleo. Sem pytest.

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [x] T001 Branch sobre a `origin/main` de 07/12 (`67122d01`); espelho `manto_374` (dump de 07/12, levado
      a `f376a1b2c3d4`), `.local-db-url`, junções de `.venv` e `frontend/node_modules`

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T002 **`specs/374-calculadora-hora-extra/verify_374.py`** — os cenários da tabela "Verificação" da
      spec (login só pela API; escrita por conexão separada; cenários 9a, 10, 11, 12, 15b e 16 devem
      falhar como recusa; limpeza no `finally`; eventos descartáveis com `source="platform"`; Google e
      e-mail travados). Rodar AGORA: tudo falha por 404 (rota inexistente), menos a limpeza
- [x] T003 `app/models.py`: `HoraExtraDoEvento` e `HoraExtraLinha` (data-model.md)
- [x] T004 `migrations/versions/f374a1b2c3d4_hora_extra_do_evento.py` à mão, `down_revision =
      "f376a1b2c3d4"`; `flask db upgrade` no espelho; `downgrade` e `upgrade` de novo
- [x] T005 [P] `app/orcamento/settings.py`: `DEFAULTS["hora_extra"]`, `_migrate`, `hora_extra_cfg()` e
      `validar_hora_extra()`; `app/api/orcamento_write.py`: bloco `hora_extra` no POST

**Checkpoint**: verify falhando pelos motivos certos; tabelas no espelho.

---

## Phase 3: História 1 — O Casting descobre quanto passar a cada pessoa (P1) 🎯 MVP

**Verificação independente**: cenários 1, 2, 3, 6, 6a, 10, 11, 12 e 17.

- [x] T006 [US1] `app/calendar/hora_extra_ops.py`: `elegibilidade(event, hoje)`, a referência de função
      por vaga (R1, R2), `calcular(event, minutos, marcadas)` com valor da pessoa × valor da função (R3),
      "Fora da conta", totais, `assinatura` (R7) e `texto_elenco`
- [x] T007 [US1] `app/api/hora_extra_read.py`: `POST /api/events/<id>/hora-extra/calcular` (gate dos
      quatro papéis; corte por `_role_flags`); import em `app/api/__init__.py`

---

## Phase 4: História 2 — A Comercial vê quanto cobrar (P1)

**Verificação independente**: cenários 4, 5, 6 e 6a.

- [x] T008 [US2] `hora_extra_ops`: bloco `cliente` (total pela função × markup; nota ÷ 0,84; venda atual
      e nova; mensagem para a cliente) — só serializado com `show_comercial`

---

## Phase 5: História 3 — "Aplicar" atualiza venda, cachês e horário (P1)

**Verificação independente**: cenários 7, 7a, 7b, 8, 9, 9a, 9b, 13 e 16.

- [x] T009 [US3] `hora_extra_ops.confirmar_elenco(...)`: grava ou regrava a conta `aguardando`
- [x] T010 [US3] `hora_extra_ops.aplicar(...)`: trava do evento, assinatura, venda + acréscimo, cachês,
      limites, 368, término, registro, BV (305), comissão injetada, histórico; e-mail de cachê alterado
      e push ao Google depois do commit (com a trava `CALENDAR_SUPPRESS_EVENT_WRITES`)
- [x] T011 [US3] `hora_extra_ops.descartar(...)`
- [x] T012 [US3] `app/notificacoes/notificacoes_ops.py`: `KIND_HORA_EXTRA_ELENCO`,
      `KIND_HORA_EXTRA_DECIDIDA`, destinatários e produtores
- [x] T013 [US3] `app/api/hora_extra_write.py`: `elenco-confirmado`, `aplicar`, `descartar` (gates do
      contrato; 409 `conta_mudou` com a conta nova)

---

## Phase 6: História 4 — A conta fica guardada e pode ser desfeita (P2)

**Verificação independente**: cenários 13 e 14.

- [x] T014 [US4] `hora_extra_ops.desfazer(...)` com as cinco recusas do contrato
- [x] T015 [US4] `hora_extra_ops.resumo_do_evento(event, flags)` + chave `hora_extra` em
      `serialize_event_detail` (`app/api/agenda_read.py`)
- [x] T016 [US4] `app/api/hora_extra_write.py`: `POST /api/horas-extras/<id>/desfazer`

---

## Phase 7: História 5 — Ajuste nas Configurações de Preços (P2)

**Verificação independente**: cenários 15, 15a e 15b.

- [x] T017 [US5] `hora_extra_ops.previa(ajuste, markup)` + `POST /api/orcamento/hora-extra/previa`

---

## Phase 8: Frontend

- [x] T018 [P] `frontend/apps/internal/src/lib/horaExtra.ts`: tipos e hooks (`useCalcularHoraExtra`,
      `useElencoConfirmado`, `useAplicarHoraExtra`, `useDescartarHoraExtra`, `useDesfazerHoraExtra`,
      `usePreviaHoraExtra`); `lib/agenda.ts` (`hora_extra?`) e `lib/orcamento.ts` (`hora_extra?`)
- [x] T019 [US1][US2][US3] `components/EventDetail/HoraExtraDialog.tsx`: tempo em blocos de 30 minutos,
      lista com caixas, "Fora da conta", total, bloco do cliente, "Copiar para o WhatsApp", "Copiar
      mensagem para a cliente", "Elenco confirmado", resumo e "Aplicar hora extra" com "O horário já
      está certo"; 390 px
- [x] T020 [US1] `components/EventDetail/EventHeader.tsx`: item "Calcular hora extra" no menu
- [x] T021 [US4] `components/EventDetail/HorasExtrasPanel.tsx` + encaixe em
      `ColecoesComerciaisPanel.tsx`: registros, "Abrir conta", "Descartar", "Desfazer"
- [x] T022 [US5] `pages/OrcamentoConfigPrecosPage.tsx`: seção "Hora extra no dia do evento"

---

## Phase 9: Portões e docs

- [x] T023 `verify_374.py` verde; `ruff check` nos tocados; `cd frontend && npm run typecheck`
- [x] T024 Telas conferidas em 390 px (quickstart.md), como Casting e como Comercial
- [x] T025 Docs: `docs/01` (§4.3, contrato, tabelas), `docs/02`, `docs/03` (entrada no topo + índice),
      `docs/05` (dívida da duração), `docs/regras-de-negocio/agenda-e-eventos.md`, nota em
      `docs/decisoes/2026-12-07-hora-extra-no-dia-do-evento.md` + linha no índice; `docs/specs/README.md`

## Phase 10: Convergence

- [x] T026 Listar cada pessoa com o valor a mais na etapa de conferência do `HoraExtraDialog.tsx`, antes de "Aplicar hora extra" per FR-016 (partial)
