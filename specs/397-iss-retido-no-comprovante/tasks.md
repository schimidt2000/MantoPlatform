---
description: "Tasks da 397 — ISS retido no comprovante"
---
# Tasks: 397 — ISS retido no comprovante

**Input**: artefatos em `/specs/397-iss-retido-no-comprovante/`

**Verificação**: `specs/397-iss-retido-no-comprovante/verify_397.py` contra o espelho `manto_397`
(plan.md, Rastreamento de complexidade), escrito na fase Foundational, antes do núcleo.

## Phase 1: Setup

- [x] T001 Espelho `manto_397` (dump de produção de 21/12/2026) e `.local-db-url` da worktree
- [ ] T002 Constante `ISS_ALIQUOTA_MAXIMA` em `app/constants.py`

## Phase 2: Foundational

- [ ] T003 Nota de decisão `docs/decisoes/2026-12-21-iss-retido-mora-no-comprovante.md` + linha no
      `docs/decisoes/README.md`
- [ ] T004 **`specs/397-iss-retido-no-comprovante/verify_397.py`** com os 9 cenários da spec —
      escrito agora, falhando por faltar a coluna e o termo na conta
- [ ] T005 Coluna `EventPayment.iss_retido` em `app/models.py` (data-model.md)
- [ ] T006 Migration à mão `migrations/versions/f397a1b2c3d4_iss_retido_no_comprovante.py`
      (`down_revision = "f392a1b2c3d4"`); aplicar no `manto_397`
- [ ] T007 Módulo puro `app/financeiro/iss_retido_ops.py`: `MANTER`, `normalizar`, `por_evento`,
      `por_venda`, `limite_da_venda`, `motivo_da_recusa` (data-model.md, regras 1 a 5)

## Phase 3: US1 — informar ao inserir; a venda fecha (P1)

- [ ] T008 [US1] `cobranca_ops.VendaResumo`: campo `iss_retido`, propriedade `coberto`; `saldo`,
      `quitada`, `sinal_pendente` e a parcela descoberta pelo coberto; `resumir_venda`,
      `vendas_desde` e `resumo_da_venda_do_evento` levam o mapa (uma consulta fixa);
      `linha_da_cobranca` ganha `iss_retido`
- [ ] T009 [US1] `pix_ops._alvos` lê `coberto` no lugar de `recebido_liquido`
- [ ] T010 [US1] `cancel_ops.gravar_comprovante_no_grupo` aceita `iss_retido`: valida sob a trava,
      antes de salvar arquivo; `_add_payment_record` e `_edit_payment_amount`
      (`app/calendar/routes.py`) gravam a coluna
- [ ] T011 [US1] `POST /api/events/<id>/payments` (`app/api/agenda_write.py`) lê o campo
      `iss_retido` e cita o ISS retido no histórico quando há
- [ ] T012 [US1] Leitura (`app/api/agenda_read.py`): `cobranca.iss_retido`,
      `pagamentos.items[].iss_retido`, `pagamentos.iss_retido_total`

## Phase 4: US2 — o Superadmin corrige o comprovante (P1)

- [ ] T013 [US2] `PATCH /api/payments/<id>`: chave `iss_retido` (ausente = não mexe; nulo/zero =
      retira); `amount` opcional quando ela vem; histórico com de → para

## Phase 5: US3 — Painel Financeiro, Dashboard Comercial e DRE (P2)

- [ ] T014 [US3] `vendas_ops`: situação de recebimento pelo recebido + ISS retido do evento
      (`serialize_sales`)
- [ ] T015 [US3] `app/api/financeiro_read.py`: "a receber de clientes" e situação dos eventos
      descontam o ISS retido (só quando há)
- [ ] T016 [US3] `app/financeiro/routes.py`: `_compute_drg` (imposto ≥ ISS retido por venda; chave
      `iss_retido`) e o "a receber" do painel Jinja
- [ ] T017 Rodar `verify_397.py` — todos verdes; `ruff check` nos tocados, `ruff format` só nos
      arquivos novos

## Phase 6: Frontend (US1–US3)

- [ ] T018 [P] Tipos (`lib/agenda.ts`, `lib/financeiro.ts`, tipo da linha de cobrança) e hooks
      (`lib/eventAttachments.ts`: `useAddPayment` manda `iss_retido`; `useEditPayment` aceita a
      chave)
- [ ] T019 [US1][US2] `FinanceiroSection.tsx`: campo "ISS retido pelo tomador" no formulário de
      inserir (rótulos visíveis nos dois campos de dinheiro, erro junto do campo); linha do
      comprovante mostra o ISS retido; correção do Superadmin com os dois valores; resumo
      "Recebido … (ISS retido …) de … — falta …"
- [ ] T020 [US1] `PainelCobrancas.tsx`: a linha cita o ISS retido quando há
- [ ] T021 [US3] `FinanceiroDashboardPage.tsx`: sublinha "ISS retido pelo tomador" sob os impostos
      (só quando > 0); legenda do "A receber"
- [ ] T022 `npm run typecheck`; conferir a tela (desktop e 390 px) — skill `manto-conferir-tela`

## Phase 7: Entrega dos dados e docs

- [ ] T023 `specs/397-iss-retido-no-comprovante/dados-2026.md`: evento, comprovante e ISS retido a
      preencher depois do deploy (números lidos em produção, modo leitura)
- [ ] T024 `docs/01` (coluna, §4.3, chaves novas), `docs/02` (aba Comercial, Painel Financeiro),
      `docs/03` (entrada no topo + índice), `docs/regras-de-negocio/financeiro.md`, `docs/05`
      (dívidas novas), skill `financeiro` (receita do "a receber"), índice de specs

## Dependências

T002→T004→T005→T006→T007→T008→(T009, T010)→T011→T012→T013→(T014, T015, T016)→T017→T018→
(T019, T020, T021)→T022→T023→T024. T003 em paralelo com T004.
