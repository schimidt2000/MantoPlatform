# Plano de implementação: Cachê alterado depois de ir ao banco avisa os Superadmins

**Branch**: `368-cache-alterado-no-banco` | **Data**: 2026-12-01 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/368-cache-alterado-no-banco/spec.md`

## Resumo

Toda porta da equipe que escreve cachê ou pessoa numa vaga (`EventRole`) tira uma **foto** da vaga
antes de mexer e, depois da mudança e antes do commit, entrega a foto a um núcleo único,
`app/financeiro/alteracao_cache_ops.py`. Se a vaga estava **No banco** ou **Paga** e mudou valor ou
pessoa (ou foi excluída), o núcleo grava uma linha em `alteracoes_de_cache` (tabela nova, aditiva),
emite um aviso `cache.alterado_depois_do_banco` no sino dos Superadmins (menos o autor), e devolve a
frase para quem salvou, que sai pelo canal `warnings` que as rotas já usam. Junto, o `assign_role`
deixa de voltar a vaga para Não pago quando a pessoa continua a mesma, e o "Editar tudo" passa a pôr
Não pago quando troca a pessoa. A Planilha de Pagamentos recebe as alterações pendentes (lista do alto,
de qualquer mês, e a marca "era → agora" no item de cachê), e um endpoint novo só do Superadmin as marca
como conferidas.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: Flask, SQLAlchemy, Alembic (migration à mão); React, TanStack Query,
Tailwind, `@manto/ui`, `@manto/api-client`, `@manto/money`

**Armazenamento**: PostgreSQL — uma tabela nova `alteracoes_de_cache`; nenhuma coluna nova em tabela
existente

**Verificação**: `specs/368-cache-alterado-no-banco/verify_368.py` contra `manto_local`; `npm run
typecheck`; tela aberta no Browser pane (card do Casting e Planilha de Pagamentos, desktop e 390 px)

**Plataforma-alvo**: app interno (desktop e celular da equipe)

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: a Planilha faz uma consulta a mais (alterações pendentes, índice parcial em
`conferido_em IS NULL`); o card do Casting, nenhuma consulta extra quando a vaga está Não pago

**Restrições**: o aviso nunca derruba a gravação (dedupe da 272 em savepoint); a calculadora de
orçamento não é tocada; nenhuma escrita no Google

**Escala/escopo**: 1 tabela, 1 `kind` de notificação, 1 endpoint novo, 4 portas de escrita alteradas
(`assign_role`, `delete_role`, `_reconcile_characters` com o cachê da 356, coordenador do "Editar tudo"),
2 telas (card do Casting, Planilha de Pagamentos)

## Constitution Check

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | `notificacoes_ops.emitir` (272) para o sino; canal `warnings` de `_event_detail_json` (339) e `onAvisos` de `lib/casting.ts`; `_build_payment_items` intocado — a marca é anexada depois, no endpoint; `format_brl` para o texto |
| II. Padrões de código | type hints e docstrings pt-BR; constantes no topo do `_ops`; `ruff check` nos tocados, `ruff format` só no arquivo novo |
| III. Camadas / API First | núcleo puro em `app/financeiro/alteracao_cache_ops.py` (sem `flask.request`/`current_user`: autor entra por argumento); endpoint em `financeiro_write.py` (já importado em `app/api/__init__.py`) só valida RBAC e serializa |
| IV. Não quebrar o que funciona | aditivo; o único comportamento que muda de propósito é o reset de situação do `assign_role` (FR-002/003), coberto pelo cenário 4 do verify; `_build_payment_items` e o Jinja ficam iguais |
| V. UI/UX com feedback | o aviso aparece no banner de avisos da seção (já usado pela 339); "Conferido" com `loading` e toast; a lista some com `invalidateQueries` |
| VI. Esteira (Nível 1) | migration + endpoint + 2 telas = Nível 1; esteira completa |
| VII. Living Spec | spec com Clarifications de 01/12 antes do código |
| VIII. Verify antes do núcleo | `verify_368.py` escrito na Foundational, falhando antes do núcleo |
| IX. Dinheiro BRL | `Numeric(10,2)`/`Decimal` no banco; `format_brl` no texto do servidor; `brl()` de `@manto/money` na tela |
| X. Mobile-first público | não toca superfície pública; a Planilha e o card abrem em 390 px (regra da casa) |
| XI. Framer Motion | a lista do alto entra com o mesmo `AnimatePresence` dos blocos da Planilha, se já houver; nada novo |
| XII. Combobox / Maps | não se aplica |
| XIII. RBAC declarado | `POST /api/financeiro/alteracoes-de-cache/<id>/conferido` só Superadmin (função no início da view); `GET /api/financeiro/pagamentos` sem mudança de papéis; linha em `docs/01` §4.3 |
| XIV. Config / efeito externo | nenhuma env; nenhum e-mail novo (só sino) |
| XV. Texto por superfície | app interno, tom operacional: "Este pagamento já estava no banco. Os Superadmins foram avisados da alteração.", "Valor alterado depois do banco", "Conferido", estado vazio não aparece (o bloco some); "Situação", "Planilha de Pagamentos", "Superadmin", "Cachê" do glossário; nenhum texto comparado no frontend |
| Stack | migration à mão `f368a1b2c3d4` com `down_revision = "f363a1b2c3d4"` (head da `main`); sem Jinja novo |
| Operação e Deploy | sem mudança de `startCommand`; migration aditiva (só `CREATE TABLE`/índices) — sem ensaio destrutivo; deploy de backend no horário de lote |

Reavaliado depois da Phase 1: sem violação.

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/368-cache-alterado-no-banco/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api.md
├── checklists/
├── tasks.md
└── verify_368.py
```

### Código

```text
app/models.py                                  # AlteracaoDeCache
migrations/versions/f368a1b2c3d4_alteracoes_de_cache.py
app/financeiro/alteracao_cache_ops.py          # NOVO — foto, registrar, pendentes, anotar itens, conferir
app/notificacoes/notificacoes_ops.py           # KIND_CACHE_ALTERADO_DEPOIS_DO_BANCO + destinatários
app/calendar/casting_ops.py                    # assign_role (foto, reset só na troca, avisos), delete_role (foto)
app/calendar/event_ops.py                      # _reconcile_characters (foto, Não pago na troca, remoção, coordenador)
app/api/agenda_write.py                        # api_assign_role devolve warnings
app/api/financeiro_read.py                     # pagamentos: alteracoes_pendentes + item.alteracao
app/api/financeiro_write.py                    # POST …/alteracoes-de-cache/<id>/conferido
frontend/apps/internal/src/lib/casting.ts      # useAssignRole com onAvisos
frontend/apps/internal/src/components/EventDetail/CastingSection.tsx   # liga onAvisos do card
frontend/apps/internal/src/lib/pagamentos.ts   # tipos + useConferirAlteracao
frontend/apps/internal/src/pages/PagamentosPage.tsx                     # bloco do alto
frontend/apps/internal/src/components/Pagamentos/PagamentoItemViews.tsx # marca "era → agora" no item
```

**Decisão de estrutura**: o núcleo mora em `app/financeiro/` porque o fato é financeiro (o que foi ao
banco) e é lido pela Planilha; as portas de escrita da agenda só tiram a foto e chamam o núcleo — elas
continuam sem saber de notificação nem de Planilha. A tabela é própria (não colunas na vaga) porque a
vaga pode ser excluída e porque uma vaga pode acumular mais de uma alteração pendente
(decisão em `docs/decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md`).

## Rastreamento de complexidade

Sem violação a justificar.
