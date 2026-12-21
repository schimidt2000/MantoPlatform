---
description: "Tasks da 397 — ISS retido no comprovante"
---
# Tasks: 397 — ISS retido no comprovante

**Input**: artefatos em `/specs/397-iss-retido-no-comprovante/`

**Verificação**: `specs/397-iss-retido-no-comprovante/verify_397.py` contra o espelho `manto_397`
(plan.md, Rastreamento de complexidade), escrito na fase Foundational, antes do núcleo.

## Phase 1: Setup

- [x] T001 Espelho `manto_397` (dump de produção de 21/12/2026) e `.local-db-url` da worktree
- [x] T002 Constante `ISS_ALIQUOTA_MAXIMA` e as mensagens `MSG_ISS_RETIDO_*` em `app/constants.py`

## Phase 2: Foundational

- [x] T003 Nota de decisão `docs/decisoes/2026-12-21-iss-retido-mora-no-comprovante.md` + linha no
      `docs/decisoes/README.md`
- [x] T004 **`specs/397-iss-retido-no-comprovante/verify_397.py`** com os cenários da spec —
      escrito antes do núcleo: rodou 2/10 (só preparo e limpeza), falhando por faltar a coluna e o
      termo na conta
- [x] T005 Coluna `EventPayment.iss_retido` em `app/models.py` (data-model.md)
- [x] T006 Migration à mão `migrations/versions/f397a1b2c3d4_iss_retido_no_comprovante.py`
      (`down_revision = "f392a1b2c3d4"`); aplicada no `manto_397`
- [x] T007 Módulo puro `app/financeiro/iss_retido_ops.py`: `MANTER`, `normalizar`, `por_evento`,
      `por_venda`, `cobertos`, `teto_da_venda`, `motivo_da_recusa`, `trecho_do_historico`
      (data-model.md, regras 1 a 5)

## Phase 3: US1 — informar ao inserir; a venda fecha (P1)

- [x] T008 [US1] `cobranca_ops.VendaResumo`: campo `iss_retido`, propriedade `coberto`; `saldo`,
      `quitada`, `sinal_pendente` e a parcela descoberta pelo coberto; `resumir_venda`,
      `vendas_desde` e `resumo_da_venda_do_evento` levam o mapa (uma consulta fixa);
      `linha_da_cobranca` ganha `iss_retido`
- [x] T009 [US1] `pix_ops._alvos` lê `coberto` no lugar de `recebido_liquido`
- [x] T010 [US1] `cancel_ops.gravar_comprovante_no_grupo` aceita `iss_retido` (padrão `MANTER`):
      valida sob a trava, antes de salvar arquivo; `_add_payment_record` (`app/calendar/routes.py`)
      grava a coluna
- [x] T011 [US1] `POST /api/events/<id>/payments` (`app/api/agenda_write.py`) lê o campo
      `iss_retido` e cita o ISS retido no histórico quando há
- [x] T012 [US1] Leitura (`app/api/agenda_read.py`): `cobranca.iss_retido`,
      `pagamentos.items[].iss_retido`, `pagamentos.iss_retido_total`

## Phase 4: US2 — o Superadmin corrige o comprovante (P1)

- [x] T013 [US2] `PATCH /api/payments/<id>`: chave `iss_retido` (ausente = não mexe; nulo/zero =
      retira); `amount` opcional quando ela vem; histórico com de → para

## Phase 5: US3 — Painel Financeiro, Dashboard Comercial e DRE (P2)

- [x] T014 [US3] `vendas_ops`: situação de recebimento pelo recebido + ISS retido do evento
      (`coberto_map`, usado por `serialize_sales`)
- [x] T015 [US3] `app/api/financeiro_read.py`: "a receber de clientes" e situação dos eventos
      descontam o ISS retido (só quando há)
- [x] T016 [US3] `app/financeiro/routes.py`: `_compute_drg` (imposto ≥ ISS retido por venda; chave
      `iss_retido`) e o "a receber" do painel Jinja
- [x] T017 `verify_397.py` verde; `ruff check` nos tocados sem aviso novo (os 7 que restam em
      `calendar/routes.py`, `financeiro/routes.py` e `models.py` já estavam na `main`); `ruff format`
      só nos arquivos novos

## Phase 6: Frontend (US1–US3)

- [x] T018 [P] Tipos (`lib/agenda.ts`, `lib/financeiro.ts`, `lib/types.ts`) e hooks
      (`lib/eventAttachments.ts`: o envio manda `iss_retido`; `useEditPayment` aceita a chave)
- [x] T019 [US1][US2] `FinanceiroSection.tsx`: campo "ISS retido (opcional)" no formulário de
      inserir (rótulos visíveis nos dois campos de dinheiro, ajuda que soma o que será abatido, recusa
      do servidor sem perder o digitado); linha do comprovante mostra o ISS retido; correção do
      Superadmin com os dois valores; resumo "Recebido … + ISS retido … de … — falta …"
- [x] T020 [US1] `PainelCobrancas.tsx`: a linha cita o ISS retido quando há
- [x] T021 [US3] `FinanceiroDashboardPage.tsx`: linha "ISS retido pelas clientes" sob os impostos
      (só quando > 0); legenda do "A receber"
- [x] T022 `npm run typecheck` limpo nas três SPAs; tela conferida no navegador contra o `manto_397`
      (desktop e 390 px): inserir com retenção quita, recusa acima do teto, correção do Superadmin,
      linha da Home, DRE e "A receber" de um mês isolado

## Phase 7: Entrega dos dados e docs

- [x] T023 `specs/397-iss-retido-no-comprovante/dados-2026.md`: evento, comprovante e ISS retido a
      preencher depois do deploy (números lidos em produção, modo leitura)
- [x] T024 `docs/01` (coluna, chaves novas), `docs/02` (aba Comercial, Home, Painel Financeiro),
      `docs/03` (entrada no topo + índice), `docs/regras-de-negocio/financeiro.md` e
      `agenda-e-eventos.md`, `docs/05` (dívidas novas), skill `financeiro` (receita do "a receber"),
      índice de specs

## Convergência (o que a conferência do código contra a spec acrescentou)

- [x] T025 [US1] **Anexar o comprovante a um PIX que já entrou leva o ISS retido junto**
      (`cancel_ops.gravar_comprovante_no_grupo`, ramo `anexar`; `api_add_payment` com `anexar_a`).
      Sem isso o Comercial não tinha como informar a retenção de um pagamento que o sistema lançou
      sozinho: o "Sim, anexar" descartava o campo. Cenário 9 do verify (11/11).

A conferência (spec × plano × tasks × código) foi feita à mão nesta sessão, requisito a requisito
(FR-001 a FR-012), sem rodar as skills `/speckit-analyze` e `/speckit-converge`.

## Dependências

T002→T004→T005→T006→T007→T008→(T009, T010)→T011→T012→T013→(T014, T015, T016)→T017→T018→
(T019, T020, T021)→T022→T023→T024. T003 em paralelo com T004. T025 depois de T010 e T019.
