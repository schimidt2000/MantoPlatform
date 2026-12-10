# Plano de implementação: Cachê que sobe depois de pago manda só a diferença para a Planilha

**Branch**: `383-diferenca-cache-pago` | **Data**: 2026-12-10 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/383-diferenca-cache-pago/spec.md`

## Resumo

Quando o cachê de uma vaga No banco ou Paga sobe, a vaga guarda o que foi lançado
(`event_roles.cache_lancado`) e a falta vira uma linha própria, `diferencas_de_cache`, que aguarda a
aprovação de um Superadmin antes de entrar no fluxo de pagamento da Planilha (Não pago → No banco →
Pago, lote do Cora, atrasados). A regra mora num módulo novo, `app/financeiro/diferenca_cache_ops.py`,
chamado por dentro do `alteracao_cache_ops.registrar` da 368. Assim as cinco portas que já registram
alteração (card do Casting, "Remover vaga", "Editar tudo" com personagens e coordenador, hora extra da
374) ganham a regra sem mudar. Aprovar confere as alterações pendentes da vaga. O custo do evento e a
DRE continuam lendo o `cache_value`. Pesquisa: [research.md](./research.md).

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: Flask, SQLAlchemy, Alembic (migration à mão); React, TanStack Query,
Tailwind, `@manto/ui`, `@manto/api-client`, `@manto/money`

**Armazenamento**: PostgreSQL. A verificação roda no espelho `manto_383`, restaurado do dump noturno
de 10/12 (`f374a1b2c3d4`).

**Verificação**: `specs/383-diferenca-cache-pago/verify_383.py` contra `manto_383`;
`cd frontend && npm run typecheck`; `ruff check` nos tocados; Planilha e portal abertos no Browser pane
(desktop e 390 px)

**Plataforma-alvo**: web — Render

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: a Planilha faz no máximo duas consultas a mais: as diferenças do mês e as
vagas com `cache_lancado`. O portal consulta as diferenças só da vaga com `cache_lancado`.

**Restrições**: nenhuma porta de escrita do cachê muda de assinatura; o Jinja da Planilha fica de fora
(spec, Fora de escopo)

**Escala/escopo**: 1 coluna, 1 tabela, 1 endpoint novo, 3 endpoints alterados, Planilha (internal) e
histórico/agenda do portal

## Constitution Check

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar antes de criar | Usa o `registrar`/`conferir` da 368, o caminho do `expense_parcela` (353) na Planilha, o `_has_role` do "Conferido" e o `montarLoteCora` sem mudança |
| II. Padrões de código | type hints e docstrings; constantes no módulo; `ruff check` nos tocados, `ruff format` só no módulo novo |
| III. Camadas / API First | `diferenca_cache_ops.py` puro (autor por argumento); `financeiro_write.py` só RBAC + serialização; nenhum módulo novo em `app/api/` |
| IV. Não quebrar o que funciona | aditiva: `cache_lancado` NULL = comportamento de hoje; tipo de item novo com ramo antes do `else` do cachê no `set-status`; `AlteracaoHint` passa a ler `cache_atual` |
| V. UI/UX com feedback | `useMutation` com loading no "Aprovar"; toast pt-BR; 409 `valor_mudou` recarrega a Planilha |
| VI. Esteira (Nível 1) | spec → plano → tasks → verify → núcleo → docs |
| VII. Living Spec | spec confirmada e atualizada (Clarifications 10/12) antes do código |
| VIII. Verify antes do núcleo | `verify_383.py` na fase 2, rodado vermelho antes do núcleo. **Exceção**: roda no espelho `manto_383`, não no `manto_local` (que está em migration de outra branch) |
| IX. Dinheiro BRL | `Numeric(10,2)`/`Decimal` no backend; `formatBRL` do `@manto/money` no front |
| X. Mobile-first público | portal conferido em 390 px |
| XI. Framer Motion | a linha nova usa a mesma linha animada da Planilha; nada novo |
| XII. Combobox / Maps | não se aplica |
| XIII. RBAC declarado | aprovar = só Superadmin (403 para o resto); `set-status`/`bulk-action` sem mudança de papéis; linha em `docs/01` §4.3 |
| XIV. Config / efeito externo | nenhuma env; nenhum efeito externo novo (o sino já existe) |
| XV. Texto por superfície | interno operacional: "Diferença de cachê", "Aguardando aprovação", "Aprovar", "Pago a mais"; portal cordial: "Pago em parte", "A receber" |
| Stack | migration à mão `f383a1b2c3d4`, `down_revision = "f374a1b2c3d4"`; sem Jinja novo |
| Operação e Deploy | migration aditiva (coluna nula e tabela nova), sem `startCommand`; deploy de backend fora do horário |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/383-diferenca-cache-pago/
├── spec.md · plan.md · research.md · data-model.md · quickstart.md
├── contracts/api.md
├── checklists/requirements.md
├── tasks.md
└── verify_383.py
```

### Código

```text
migrations/versions/f383a1b2c3d4_diferencas_de_cache.py   # coluna + tabela
app/models.py                                  # EventRole.cache_lancado; DiferencaDeCache
app/financeiro/diferenca_cache_ops.py          # NOVO: regra, leitura da Planilha, aprovar, portal
app/financeiro/alteracao_cache_ops.py          # registrar chama a regra; frase e aviso com o valor
app/financeiro/routes.py                       # item da vaga = coalesce(cache_lancado, cache_value)
app/financeiro/atrasados_ops.py                # diferenças em aberto de meses anteriores
app/api/financeiro_read.py                     # itens, totais (aguardando), pago a mais, pode_aprovar
app/api/financeiro_write.py                    # aprovar; set-status e bulk-action com o tipo novo; CSV
app/calendar/routes.py                         # _clear_event_side_tables apaga as diferenças em aberto
app/talent_portal/portal_ops.py                # recebido × a receber
frontend/apps/internal/src/lib/{financeiro,pagamentos,coraCsv}.ts
frontend/apps/internal/src/components/Pagamentos/PagamentoItemViews.tsx
frontend/apps/internal/src/pages/PagamentosPage.tsx
frontend/apps/portal/src/components/CacheLine.tsx, pages/PortalHistoricoPage.tsx, lib/*.ts
```

**Decisão de estrutura**: o núcleo fica no domínio financeiro, ao lado da 368, porque a diferença é
caixa. As portas do calendário não importam o módulo novo: só a 368 o chama. A decisão vira nota em
`docs/decisoes/2026-12-10-diferenca-de-cache-linha-propria.md`.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Verify no espelho `manto_383` (Princípio VIII pede `manto_local`) | o `manto_local` está em migration de outra branch; a 383 encadeia sobre `f374…` | rodar no `manto_local` exigiria descer/subir migrations de outras features em curso |
