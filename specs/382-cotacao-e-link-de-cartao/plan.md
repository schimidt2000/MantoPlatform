# Plano de implementação: 382 — Cartão pelo sistema (Entrega 1: cotação)

**Branch**: `382-cotacao-e-link-de-cartao` | **Data**: 2026-12-08 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/382-cotacao-e-link-de-cartao/spec.md`

**Escopo deste plano**: só a **Entrega 1** (histórias 1 a 3, FR-001 a FR-011). A Entrega 2 (link gerado na venda,
histórias 4 a 6) tem plano próprio em [plan-entrega2.md](./plan-entrega2.md) e tarefas em
[tasks-entrega2.md](./tasks-entrega2.md), escritos em 09/12/2026.

## Resumo

A equipe passa a responder "quanto fica no cartão?" sem criar link. Um núcleo puro (`app/orcamento/cartao.py`)
guarda a tabela padrão de taxas, valida a tabela editada e faz a conta (taxa inteira por conta da cliente). A
tabela mora no bloco `cartao` do `pricing_config`, no molde do coral (362). Um endpoint de leitura devolve as doze
linhas e o texto pronto para o WhatsApp. No React, um diálogo único (`CotacaoCartaoDialog`) é aberto pelo
resultado do orçamento (uma duração por vez) e pelo bloco de comprovantes do evento (sobre o que falta, com o
valor editável). Em "Config. Preços" o Superadmin edita as doze taxas.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) no frontend

**Dependências principais**: as de sempre; nenhuma nova. Não fala com a InfinitePay.

**Armazenamento**: `SiteSetting.pricing_config` (JSON em `Text`), chave nova `cartao`. Sem migration.

**Verificação**: `specs/382-cotacao-e-link-de-cartao/verify_382.py` contra `manto_local`;
`cd frontend && npm run typecheck`; telas abertas no Browser pane a 390 px e em tela larga.

**Plataforma-alvo**: app interno (desktop e celular como app instalado).

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: uma leitura de `SiteSetting` por cotação; o campo de valor do evento espera 400 ms sem
digitação antes de pedir (a calculadora já sofre com request por tecla — `CLAUDE.md` §2).

**Restrições**: 390 px sem rolagem lateral; campo novo de payload opcional no React (`settings.cartao?`), porque
backend e bundle convivem em versões diferentes no deploy (`docs/00` §6, item 21); a conta existe só no servidor.

**Escala/escopo**: 0 tabelas, 0 colunas, 1 endpoint novo, 1 bloco novo no `POST /api/orcamento/settings`, 1
componente novo, 3 telas tocadas.

## Constitution Check

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar antes de criar | molde do coral (`coral.normalizar/validar`, `SettingsValidationError`→`fields`); `Dialog`, `Button`, `Card` de `@manto/ui`; `MoneyInput`/`formatBRL` de `@manto/money`; a cobrança do evento (`cobranca.outstanding`) dá o valor sugerido; nenhum cálculo novo de saldo |
| II. Padrões de código | type hints e docstrings; `Decimal` em toda a conta; constantes no topo; `ruff check` nos tocados |
| III. Camadas / API First | `cartao.py` puro (não importa Flask); `cartao_read.py` só RBAC + parse + serialização; import em `app/api/__init__.py`; rota sob `/api`, não toca `BACKEND_PREFIXES` |
| IV. Não quebrar o que funciona | aditivo: chave `cartao` ausente no corpo do "Salvar" mantém o salvo; config antiga recebe o padrão no `_migrate`; mensagem e PDF do orçamento intocados (FR-010) |
| V. UI/UX com feedback | TanStack Query; esqueleto enquanto carrega; erro no campo do valor; "Valores copiados" no botão |
| VI. Esteira (Nível 1) | specify → plan → tasks → implement; clarify dispensado (o dono respondeu as três perguntas antes da spec) |
| VII. Living Spec | spec escrita antes do código; premissas listadas |
| VIII. Verify antes do núcleo | `verify_382.py` escrito na fase Foundational, falhando por falta do módulo e do endpoint |
| IX. Dinheiro BRL | `Decimal` no núcleo (`ROUND_HALF_UP` ao ler valor e taxa; `ROUND_CEILING` na parcela, como a operadora — pesquisa R1); JSON em reais decimais; `formatBRL` na tela |
| X. Mobile-first público | não toca superfície pública; mesmo assim nasce a 390 px (preferência do dono) |
| XI. Framer Motion | só o `Dialog` de `@manto/ui`, que já anima |
| XII. Combobox / Maps | não se aplica |
| XIII. RBAC declarado | `GET /api/cartao/cotacao`: COMERCIAL, FINANCEIRO, SUPERADMIN; gravar a tabela: SUPERADMIN (gate que já existe); linhas em `docs/01` §4.3 |
| XIV. Config / efeito externo | nenhuma variável nova, nenhuma escrita fora do banco |
| XV. Texto por superfície | app interno, operacional; a mensagem copiada segue o tom de WhatsApp da casa; "a cliente"; "Tentar novamente" |
| Stack | sem migration, sem Jinja, sem segredo |
| Operação e Deploy | backend + frontend num deploy só; não toca `startCommand` |

Reavaliado depois do desenho (Phase 1): sem violação.

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/382-cotacao-e-link-de-cartao/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api-382.md
├── checklists/requirements.md
├── tasks.md
└── verify_382.py
```

### Código

```text
app/orcamento/cartao.py                    # NOVO — tabela padrão, normalizar, validar, cotar, mensagem (puro)
app/orcamento/settings.py                  # DEFAULTS["cartao"] + normalização no _migrate
app/api/cartao_read.py                     # NOVO — GET /api/cartao/cotacao
app/api/__init__.py                        # import do módulo novo
app/api/orcamento_write.py                 # bloco "cartao" no POST /api/orcamento/settings

frontend/apps/internal/src/lib/cartao.ts                         # NOVO — tipos + useCotacaoCartao
frontend/apps/internal/src/components/CotacaoCartaoDialog.tsx    # NOVO — o diálogo único
frontend/apps/internal/src/components/orcamento/CartaoConfigCard.tsx  # NOVO — as doze taxas
frontend/apps/internal/src/lib/orcamento.ts                      # tipo `cartao?` em PricingSettings
frontend/apps/internal/src/pages/OrcamentoResultadoPage.tsx      # "Ver no cartão" por duração
frontend/apps/internal/src/pages/OrcamentoConfigPrecosPage.tsx   # seção "Cartão de crédito"
frontend/apps/internal/src/components/EventDetail/FinanceiroSection.tsx  # "Quanto fica no cartão"
```

**Decisão de estrutura**: o núcleo fica em `app/orcamento/` ao lado de `coral.py` porque a tabela é um bloco do
`pricing_config`, que `settings.py` normaliza importando o vizinho. O endpoint tem módulo próprio
(`cartao_read.py`) porque atende dois domínios (orçamento e evento) e tem gate diferente do
`_require_vendas` do orçamento (o Financeiro entra). O diálogo mora em `components/` (raiz), não em
`EventDetail/` nem em `orcamento/`, pelo mesmo motivo. A conta não é copiada para o TypeScript: a tela pede ao
servidor (decisão registrada em `research.md` R3 e em nota de `docs/decisoes/`).

## Rastreamento de complexidade

| Desvio | Por que foi preciso | Alternativa mais simples, e por que não |
|---|---|---|
| Verify contra o espelho `manto_382`, não contra o `manto_local` (Princípio VIII) | em 08/12 o `manto_local` estava em recuperação e depois numa migration antiga (`d334b2c4e6f8`, sem `users.talent_id`): o app nem subia | atualizar o `manto_local` — é o banco das outras worktrees em andamento; o espelho próprio veio do dump de produção de 08/12 02h (head `f376a1b2c3d4`), que é o que o `manto_local` deveria ser |

Nenhum outro desvio.
