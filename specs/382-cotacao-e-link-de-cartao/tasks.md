# Tasks: 382 — Cartão pelo sistema (Entrega 1: cotação)

**Input**: artefatos em `/specs/382-cotacao-e-link-de-cartao/`

**Pré-requisitos**: plan.md, spec.md (histórias 1 a 3 e seção "Verificação"), research.md, data-model.md,
contracts/api-382.md

**Escopo**: só a Entrega 1. As histórias 4 a 6 (link) estão em `plan-entrega2.md` e `tasks-entrega2.md`.

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp382` e branch `382-cotacao-e-link-de-cartao` da `origin/main` (`67122d01`);
      `.specify/feature.json` apontando para a pasta

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T002 **`specs/382-cotacao-e-link-de-cartao/verify_382.py`** — os onze cenários da spec (login só pela
      API; escrita conferida por conexão separada; cenários 6, 8, 9 e 10 DEVEM falhar; `pricing_config`
      restaurado e usuários descartáveis apagados no `finally`) — escrito agora e falhando por falta do
      módulo e do endpoint
- [x] T003 Núcleo puro `app/orcamento/cartao.py`: `TAXAS_PADRAO`, limites, `CartaoConfigInvalida`,
      `ValorInvalido`, `normalizar`, `validar`, `total_com_taxa`, `cotar`, `mensagem` (só `Decimal`)
- [x] T004 `app/orcamento/settings.py`: `DEFAULTS["cartao"]` e normalização no `_migrate`

**Checkpoint**: cenários 1 a 3 do verify verdes (núcleo); os de API ainda falhando.

---

## Phase 3: História 1 — Cotação na tela do orçamento (P1) 🎯 MVP

**Verificação da história**: cenários 1 a 5, 6 e 9 do verify; tela do resultado aberta.

- [x] T005 [US1] `app/api/cartao_read.py`: `GET /api/cartao/cotacao` (gate COMERCIAL/FINANCEIRO/SUPERADMIN no
      início da view; comentário `RBAC:` no topo); import em `app/api/__init__.py`
- [x] T006 [P] [US1] `frontend/apps/internal/src/lib/cartao.ts`: tipos + `useCotacaoCartao(valor)`
- [x] T007 [US1] `frontend/apps/internal/src/components/CotacaoCartaoDialog.tsx`: tabela de doze linhas,
      carregando/erro, "Copiar valores do cartão", valor fixo ou editável (espera de 400 ms)
- [x] T008 [US1] `frontend/apps/internal/src/pages/OrcamentoResultadoPage.tsx`: "Ver no cartão" em cada
      duração exibida, abrindo o diálogo com o valor final da duração

**Checkpoint**: a Comercial cota e copia sem sair do resultado.

---

## Phase 4: História 2 — Cotação na página do evento (P1)

**Verificação da história**: cenários 5 e 6 do verify; página do evento aberta (venda com saldo, quitada, grupo).

- [x] T009 [US2] `frontend/apps/internal/src/components/EventDetail/FinanceiroSection.tsx`: "Quanto fica no
      cartão" no bloco dos comprovantes, abrindo o diálogo com o que falta (`cobranca.outstanding`) e valor
      editável; sem saldo, campo vazio

**Checkpoint**: a cotação responde no lugar da cobrança.

---

## Phase 5: História 3 — Taxas editáveis em Config. Preços (P2)

**Verificação da história**: cenários 7, 8 e 10 do verify; Config. Preços aberta.

- [x] T010 [US3] `app/api/orcamento_write.py`: bloco `cartao` no `POST /api/orcamento/settings`
      (`cartao.validar`; chave ausente mantém o salvo; inválido não grava nada)
- [x] T011 [P] [US3] `frontend/apps/internal/src/lib/orcamento.ts`: `cartao?: { taxas: number[] }` em
      `PricingSettings`
- [x] T012 [US3] `frontend/apps/internal/src/components/orcamento/CartaoConfigCard.tsx` e seção "Cartão de
      crédito" em `OrcamentoConfigPrecosPage.tsx` (índice, card, erros `cartao.` fora dos gerais)

**Checkpoint**: o Superadmin troca uma taxa e a cotação seguinte muda.

---

## Phase 6: Portões e documentação

- [x] T013 `verify_382.py` inteiro verde (11/11) contra o espelho `manto_382` (o `manto_local` estava numa
      migration antiga — ver a tabela de complexidade do plano); saída guardada em `verify_382_final.txt`
- [x] T014 `cd frontend && npm run typecheck`; `ruff check` nos arquivos Python tocados; `ruff format` só nos
      arquivos novos
- [x] T015 Telas abertas no Browser pane a 390 px e em tela larga (resultado do orçamento, página do evento,
      Config. Preços) — skill `manto-conferir-tela`
- [x] T016 Texto revisado pelo Princípio XV (diálogo, botões, erros da API, mensagem copiada)
- [x] T017 Docs: `docs/01` §3 e §4.3; `docs/02` (três telas); `docs/03` (entrada no topo + índice);
      `docs/regras-de-negocio/agenda-e-eventos.md` e `demais-dominios.md`; `docs/05` (valor mínimo por
      parcela desconhecido; 157 segue aberta até a Entrega 2); nota
      `docs/decisoes/2026-12-08-cotacao-do-cartao-so-no-servidor.md` + linha no índice;
      `PYTHONUTF8=1 python scripts/indice_specs.py`
- [ ] T018 Conferência contra a operadora (SC-002): com o dono, antes de avisar a equipe — depende dele

## Dependências

T002 → T003 → T004 → T005 → (T006 ∥) → T007 → T008 → T009; T010 depende de T003/T004; T012 depende de T011;
T013–T017 depois de todas; T018 fora da branch (depende do dono).
