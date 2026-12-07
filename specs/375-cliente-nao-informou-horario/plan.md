# Plano de implementação: 375 — "Cliente não informou o horário"

**Branch**: `375-cliente-nao-informou-horario` | **Data**: 2026-12-06 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/375-cliente-nao-informou-horario/spec.md`

## Resumo

A calculadora ganha a caixa "Cliente não informou o horário". Marcada, o servidor cobra o adicional noturno
sem horário, explica na memória, tira a linha de horário da mensagem e do PDF e grava a marca
`horario_nao_informado` no orçamento. No evento, a parcela de noturno do limite de cachê deixa de vir do
horário do orçamento **quando ele tem a marca**: passa a vir do início real do evento, na criação, no vínculo,
na troca de tipo e quando o horário muda depois. Sem a marca, tudo sai como hoje.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) no frontend

**Dependências principais**: as de sempre; nenhuma nova

**Armazenamento**: PostgreSQL. Sem migration: a marca mora em `OrcamentoHistory.form_snapshot` e
`result_snapshot` (JSON em `db.Text`)

**Verificação**: `specs/375-cliente-nao-informou-horario/verify_375.py` contra o espelho `manto_375`
(dump noturno de 06/12/2026, head `f363a1b2c3d4`, igual ao da branch); `cd frontend && npm run typecheck`;
calculadora e "Novo evento" abertos no Browser pane. Regressão: `verify_339.py` (teto por tipo) no mesmo espelho

**Plataforma-alvo**: web, app interno (staff em desktop)

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: N/A. A calculadora dispara uma requisição a cada alteração; a caixa entra no mesmo
payload, sem requisição nova

**Restrições**: orçamento sem a caixa sai byte a byte igual (nenhuma chave nova em `quote` nem em `snapshot`);
bundle e backend ficam em versões diferentes por minutos no deploy (`docs/00` §6 item 21)

**Escala/escopo**: 0 tabelas, 0 endpoints novos; 1 campo no corpo de `POST /api/orcamento/calcular`; 1 chave no
prefill do "Novo evento"; 2 telas alteradas (calculadora, "Novo evento")

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1 — sem violação.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | A conta do noturno é a que já existe (`calculate_quote`, `_compute_performer_caches`, `produtos.itens_do_teto`). O casamento vaga × item do recálculo por tipo (339) vira uma função só, usada pelos dois recálculos. `MudancaDeTeto` e `frase_das_mudancas` reusados |
| II. Padrões de código | type hints e docstrings; constantes `HORA_DO_NOTURNO` e `ADICIONAL_NOTURNO_DO_TETO` em `teto_ops`; `ruff check` nos tocados |
| III. Camadas / API First | Núcleo em `app/orcamento/quote_ops.py` e `app/calendar/teto_ops.py` (puros). Nenhum endpoint novo; `_compute_performer_caches` segue em `calendar/routes.py` (`docs/00` §7) |
| IV. Não quebrar o que funciona | Tudo condicionado à marca. Sem a marca: `quote`, `snapshot`, mensagem e limite iguais (cenários 4, 8 e 11 do verify). `verify_339.py` roda como regressão |
| V. UI/UX com feedback | Caixa nativa como as vizinhas da tela ("Carretinha", "Nota fiscal"); campo desabilitado; aviso quando o servidor não confirma a marca |
| VI. Esteira (Nível 1) | specify → clarify → plan → checklist → tasks → analyze → implement → converge |
| VII. Living Spec | Spec escrita antes; regra nova entra em `docs/regras-de-negocio/` e nota em `docs/decisoes/` |
| VIII. Verify antes do núcleo | `verify_375.py` na fase Foundational, falhando primeiro (marca ignorada, limite pelo horário do orçamento) |
| IX. Dinheiro BRL | Valores no histórico por `format_brl`; nada novo na tela além do que o servidor já formata |
| X. Mobile-first público | Não toca superfície pública |
| XI. Framer Motion | Sem animação nova |
| XII. Combobox / Maps | Não se aplica |
| XIII. RBAC declarado | Nenhum endpoint novo nem gate alterado; cenário 13 do verify confirma o 403 de quem não é Comercial |
| XIV. Config / efeito externo | Sem env nova. Nenhuma escrita externa nova: o recálculo roda antes do commit e não fala com Google nem e-mail |
| XV. Texto por superfície | App interno, operacional. Textos novos em [research.md](./research.md) §Textos; a mensagem da cliente só perde uma linha (nenhuma palavra nova) |
| Stack | Sem migration, sem Jinja novo, sem segredo |
| Operação e Deploy | Toca backend e frontend: publicar em lote, fora do horário. `startCommand` intacto |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/375-cliente-nao-informou-horario/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api.md
├── checklists/
├── tasks.md
└── verify_375.py
```

### Código

```text
app/orcamento/quote_ops.py            # calculate_quote: lê a marca, cobra o noturno, memória, mensagem, quote, snapshot
app/calendar/teto_ops.py              # noturno_do_teto (fonte única do corte), recalcular_tetos_pelo_horario,
                                      #   casamento vaga × item extraído do recálculo por tipo
app/calendar/routes.py                # _compute_performer_caches(inicio_evento=…); criação passa o início;
                                      #   prefill devolve a marca; sync do Google chama o ajuste por horário
app/calendar/orcamento_evento_ops.py  # aplicar_equipe_do_orcamento passa o início do evento
app/calendar/event_ops.py             # update_event_core / update_event_basics chamam o ajuste por horário
frontend/apps/internal/src/lib/orcamento.ts              # tipos: payload, Quote, snapshot
frontend/apps/internal/src/pages/OrcamentoCalculadoraPage.tsx  # a caixa
frontend/apps/internal/src/lib/eventCreate.ts            # tipo do prefill
frontend/apps/internal/src/pages/EventCreatePage.tsx     # orientação no horário
```

**Decisão de estrutura**: a regra "noturno do limite" fica em `teto_ops` (o módulo que já responde "qual é o
limite desta vaga") e `_compute_performer_caches` passa a perguntar a ele. O ajuste por horário é uma função de
`teto_ops` chamada pelos três pontos que gravam `start_at` de evento existente; nenhum deles decide a regra.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Espelho próprio `manto_375` em vez do `manto_local` (Princípio VIII) | O `manto_local` é compartilhado pelas worktrees e está atrás da `main` | Refazer o `manto_local` apagaria o esquema de outras sessões |
| Import tardio de `calendar/routes.py` em `teto_ops` (já existente) | `_compute_performer_caches` mora lá (`docs/00` §7) | Mover a função é a extração do calendar, fora de escopo |
