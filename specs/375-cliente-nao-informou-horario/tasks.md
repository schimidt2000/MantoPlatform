---
description: "Tasks da feature 375 — Cliente não informou o horário"
---
# Tasks: 375 — "Cliente não informou o horário"

**Input**: artefatos em `/specs/375-cliente-nao-informou-horario/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md, data-model.md, contracts/

**Verificação**: `specs/375-cliente-nao-informou-horario/verify_375.py` contra o espelho `manto_375`, escrito na
fase Foundational, antes do núcleo. Sem pytest.

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp375` da `origin/main`, espelho `manto_375` (dump de 06/12, head `f363a1b2c3d4`),
      `.local-db-url`, junções de `.venv` e `frontend/node_modules`

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T002 **`specs/375-cliente-nao-informou-horario/verify_375.py`** — os 14 cenários da seção "Verificação" da
      spec (login só pela API; escrita por conexão separada; cenário 13 deve falhar; limpeza no `finally`;
      eventos com `source="platform"`; Google e e-mail travados). Rodar AGORA: os cenários 1–3, 5–7, 9, 10 e 12
      falham; 4, 8, 11 e 13 passam (é o comportamento de hoje). Feito: na primeira rodada só o 13 passou (o 4, o
      8 e o 11 dependiam de estado dos cenários anteriores); depois do núcleo, 18/18 com os cenários 11b
      ("Editar tudo"), 11c (Google Agenda), 11d (limite fora da conta) e 11e (troca de tipo) acrescentados

**Checkpoint**: verify falhando pelos motivos certos.

---

## Phase 3: História 1 — A Comercial orça sem horário e cobra o noturno (P1) 🎯 MVP

**Objetivo**: a caixa cobra o noturno, a memória explica, a mensagem e o PDF saem sem horário, o orçamento
reabre com a caixa.

**Verificação independente**: cenários 1 a 5 do verify + calculadora aberta.

- [x] T003 [US1] `app/orcamento/quote_ops.py` (`calculate_quote`): ler `horario_nao_informado` (`is True`),
      descartar `event_time`, ligar `noturno`, detalhe da linha "Adicional noturno" com "· horário não informado
      pela cliente", mensagem sem a linha "• Horário", `quote` e `snapshot` com a marca só quando marcada
- [x] T004 [P] [US1] `frontend/apps/internal/src/lib/orcamento.ts`: `horario_nao_informado?: boolean` em
      `CalcularOrcamentoInput`, `Quote` e `OrcamentoFormSnapshot`
- [x] T005 [US1] `frontend/apps/internal/src/pages/OrcamentoCalculadoraPage.tsx`: estado e caixa "Cliente não
      informou o horário" junto do "Horário"; campo vazio e desabilitado; payload; "Recalcular" e "Limpar";
      alerta quando a resposta não confirma a marca, com "Salvar" desabilitado (FR-009)

**Checkpoint**: cenários 1–5 verdes.

---

## Phase 4: História 2 — O limite de cachê segue o horário real (P1)

**Objetivo**: limite com noturno só se o evento começa às 19h ou depois; evento nasce sem horário do orçamento.

**Verificação independente**: cenários 6, 7, 8 e 12 do verify + "Novo evento" aberto.

- [x] T006 [US2] `app/calendar/teto_ops.py`: `HORA_DO_NOTURNO`, `ADICIONAL_NOTURNO_DO_TETO` e
      `noturno_do_teto(snapshot, inicio_evento)` (com a marca: pelo início real; sem a marca: pelo `event_time`
      do snapshot, a regra de hoje)
- [x] T007 [US2] `app/calendar/routes.py` (`_compute_performer_caches`): parâmetro `inicio_evento`, bloco inline
      do noturno trocado por `teto_ops.noturno_do_teto`; a criação (`_create_event_row`… trecho "Fonte única dos
      cachês") passa `event.start_at`
- [x] T008 [US2] `app/calendar/orcamento_evento_ops.py` (`aplicar_equipe_do_orcamento`) e
      `app/calendar/teto_ops.py` (`recalcular_tetos_pelo_tipo`): passar `inicio_evento=event.start_at`
- [x] T009 [US2] `app/calendar/routes.py` (`_build_orcamento_prefill`): chave `horario_nao_informado: True` só
      com a marca (o `start_time` já sai vazio pelo snapshot)
- [x] T010 [P] [US2] `frontend/apps/internal/src/lib/eventCreate.ts` (tipo do prefill) e
      `frontend/apps/internal/src/pages/EventCreatePage.tsx`: orientação sob o horário quando o prefill traz a marca

**Checkpoint**: cenários 6, 7, 8 e 12 verdes.

---

## Phase 5: História 3 — O horário muda e o limite acompanha (P2)

**Objetivo**: cruzar as 19h ajusta o limite das vagas do orçamento com a marca, com histórico e aviso.

**Verificação independente**: cenários 9, 10 e 11 do verify.

- [x] T011 [US3] `app/calendar/teto_ops.py`: extrair `_casar_vagas(event, itens)` de
      `recalcular_tetos_pelo_tipo` (mesma regra, sem mudar o resultado) e criar
      `recalcular_tetos_pelo_horario(event, inicio_antigo)` + `frase_do_horario` (ajuste por diferença, nota
      canônica ou sufixo; não toca `cache_value` nem `teto_autorizado`)
- [x] T012 [US3] `app/calendar/event_ops.py`: `_ajustar_tetos_pelo_horario(event, inicio_antigo, autor…)` (log +
      aviso) chamada em `update_event_core` e `update_event_basics`, depois de `_reconciliar_pelo_titulo` e antes
      do commit; o aviso entra em `warnings`
- [x] T013 [US3] `app/calendar/routes.py` (`sync_events`, ramo do evento existente): chamar o mesmo ajuste com
      autor "Sistema" logo depois de gravar `start_at`

**Checkpoint**: verify inteiro verde.

---

## Phase 6: Polish e portões

- [x] T014 Regressão: `specs/339-evento-mudou-avisa-casting/verify_339.py` contra `manto_375` (o recálculo por tipo
      não mudou com a extração de `_casar_vagas`); comparar com o resultado do mesmo verify na `origin/main`.
      Feito: 37/37 na branch (sem falha, a comparação com a `main` ficou sem objeto). `verify_307` tinha um
      dublê com a assinatura antiga de `_compute_performer_caches`; ajustado, 17/17
- [x] T015 [P] `ruff check` nos Python tocados; `ruff format` só no `verify_375.py`
- [x] T016 [P] `cd frontend && npm run typecheck`
- [x] T017 Tela: calculadora e "Novo evento" no Browser pane (skill `manto-conferir-tela`), textos lidos pelo §XV
- [x] T018 Docs: `docs/01` (§3), `docs/02`, `docs/03` (entrada no topo + índice), `docs/regras-de-negocio/demais-dominios.md`
      (Orçamento), `docs/regras-de-negocio/agenda-e-eventos.md` (item 10), nota
      `docs/decisoes/2026-12-06-noturno-do-limite-pelo-horario-real.md` + índice, `docs/specs/README.md`
      (`PYTHONUTF8=1 python scripts/indice_specs.py`)
- [x] T019 `/speckit-converge` sem gaps; spec com Status "Pronto na branch"; commits por caminho (sem merge, sem push)

---

## Dependências

- T002 antes de tudo. US1 (T003–T005) não depende de US2/US3.
- US2: T006 → T007 → T008; T009 e T010 independentes de T008.
- US3 depende de T006/T007 (usa `_compute_performer_caches(inicio_evento=…)`): T011 → T012, T013.
- T014 depois de T011.

## Paralelo

- T004 com T003; T010 com T006–T009; T015 com T016.

## Estratégia

MVP = US1 + US2 (a caixa sem o defeito do limite). US3 fecha a mudança de horário depois da venda.
