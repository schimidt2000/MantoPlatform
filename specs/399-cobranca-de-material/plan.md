# Plano de implementação: Feature 399 — Cobrar da pessoa o material que ela perdeu ou danificou

**Branch**: `399-cobranca-de-material` | **Data**: 2026-12-21 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/399-cobranca-de-material/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3.3.0) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

A equipe registra uma cobrança contra a ficha de artista de quem perdeu ou danificou um material; o
Superadmin aprova; o saldo é quitado por desconto automático nos cachês da Planilha de Pagamentos
e/ou por pagamento direto com comprovante; a pessoa acompanha no Portal.

Abordagem (pesquisa em [research.md](./research.md)): duas tabelas novas (a cobrança e os
lançamentos que abatem o saldo), saldo e situação derivados, e o desconto em **dois estados** — o
*previsto*, calculado a cada leitura sobre os cachês Não pagos, e o *gravado*, que nasce quando o
cachê sai de Não pago e morre quando ele volta. O item de cachê da Planilha passa a valer o líquido
(o mesmo desenho do salário com adiantamento), e uma função só, `marcar_caches`, atende as três
portas que gravam a situação de uma vaga. O cachê cheio continua sendo o custo.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: as de sempre; nenhuma biblioteca nova

**Armazenamento**: PostgreSQL. Duas tabelas novas. Arquivos (fotos e comprovantes) no disco do
`manto-backend`, por `app/storage.save_file`, em duas pastas novas de `/uploads`

**Verificação**: `specs/399-cobranca-de-material/verify_399.py` contra o espelho `manto_399`;
`cd frontend && npm run typecheck`; telas abertas no Browser pane (interno em 390 px e desktop,
Portal em viewport mobile); regressão com `verify_383.py` e `verify_368.py`

**Plataforma-alvo**: web — Render; equipe em desktop e celular, artista em smartphone

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: a Planilha ganha três consultas por leitura (cobranças em aberto, vagas Não
pagas dessas pessoas, descontos gravados das vagas do mês), todas por índice e sem laço por item

**Restrições**: nenhuma rota pública nova (tudo em `/api/*`); `/uploads` já tem proxy nas SPAs
interna e do Portal — o Portal não exibe arquivo desta feature; campo novo de payload é opcional no
React (armadilha 21); diálogos rolam pelo painel (armadilha 16); página nova nasce em 390 px

**Escala/escopo**: 2 tabelas; 1 módulo de núcleo; 3 módulos de API novos (15 endpoints: 13 internos e
2 do Portal) e 7 endpoints alterados (4 da Planilha, 1 da página do evento, 2 do Portal); 1 página interna com 4 diálogos; Planilha (linha, cartão, lote); 1 página e 2
componentes no Portal; 1 e-mail; 1 tipo de aviso interno

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1 — sem violação além da registrada em
"Rastreamento de complexidade".*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | `_pagamentos_roles_entre` (a mesma consulta da Planilha) para o previsto; `storage.save_file`; `notificacoes_ops.emitir`; moldes de `email_service`; `Combobox`, `FileUpload`, `Dialog`, `ConfirmDialog`, `Badge` de `@manto/ui`; `LinkDeArquivo`; `useRestaurarRolagem`; padrão `valor_esperado` do BV; `anotar_itens` como a 368 e a 383 |
| II. Padrões de código | type hints e docstring Google; constantes no topo do ops; `ruff check` nos tocados, `ruff format` só nos arquivos novos |
| III. Camadas / API First | `app/financeiro/cobranca_material_ops.py` puro (autor por argumento, nada de `flask.request`, não comita); `cobrancas_material_{read,write}.py` e `portal_cobrancas.py` só RBAC + ops + serialização; os três importados em `app/api/__init__.py` |
| IV. Não quebrar o que funciona | migration aditiva; item de cachê sem cobrança sai idêntico (cenário do verify compara o payload); `desconto_esperado` ausente = comportamento de hoje para vaga sem desconto; regressão 368 e 383 |
| V. UI/UX com feedback | TanStack Query; botão com loading; erro no campo por `ApiRequestError.fields`; toasts pt-BR; filtros no endereço |
| VI. Esteira (Nível 1) | specify → clarify (três perguntas respondidas) → plan → checklist → tasks → analyze → implement → converge |
| VII. Living Spec | spec confirmada em 21/12 antes do código; decisão em `docs/decisoes/` no mesmo ciclo |
| VIII. Verify antes do núcleo | `verify_399.py` na fase Foundational, vermelho por 404 nas rotas novas e pela falta de `desconto_material` no item |
| IX. Dinheiro BRL | `Numeric(12,2)`/`Decimal` com `quantize`; `formatBRL`/`parseBRL`; lote do Cora em centavos, sem mudança |
| X. Mobile-first público | não toca o site público; Portal e página interna nascem em 390 px |
| XI. Framer Motion | só o que `@manto/ui` já anima (diálogo, linha da Planilha) |
| XII. Combobox / Maps | pessoa e evento por `Combobox` com busca no servidor; sem endereço |
| XIII. RBAC declarado | tabela em [contracts/api.md](./contracts/api.md); gate por função no início de cada view; linhas em `docs/01` §4.3 |
| XIV. Config / efeito externo | nenhuma env; o e-mail novo passa pelo `_send`, já travado por `MAIL_SUPPRESS_SEND` fora de produção |
| XV. Texto por superfície | interno operacional ("Registrar cobrança", "Inserir comprovante", "Situação", "Nenhuma cobrança registrada."); Portal cordial ("Estou ciente", "Em caso de dúvida, fale com a nossa equipe."); glossário: Cachê, Planilha de Pagamentos, Superadmin, Excluir × Cancelar |
| Stack | migration à mão `f399a1b2c3d4`, `down_revision = "f392a1b2c3d4"`; sem Jinja novo (as portas Jinja só ganham recusa) |
| Operação e Deploy | migration aditiva, sem `startCommand`; deploy de backend, fora do horário da equipe |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/399-cobranca-de-material/
├── spec.md · plan.md · research.md · data-model.md · quickstart.md
├── contracts/api.md
├── checklists/requirements.md (+ o do /speckit-checklist)
├── tasks.md
└── verify_399.py
```

### Código

```text
migrations/versions/f399a1b2c3d4_cobrancas_de_material.py   # duas tabelas
app/models.py                                # CobrancaDeMaterial, CobrancaMaterialLancamento
app/financeiro/cobranca_material_ops.py      # NOVO: regra, previsto, marcar_caches, Planilha, Portal
app/financeiro/alteracao_cache_ops.py        # registrar solta o lançamento na troca/tirada/exclusão
app/api/cobrancas_material_read.py           # NOVO
app/api/cobrancas_material_write.py          # NOVO
app/api/portal_cobrancas.py                  # NOVO
app/api/__init__.py                          # importa os três
app/api/financeiro_read.py                   # anotar_itens antes dos totais; totals.desconto_material
app/api/financeiro_write.py                  # set-status e bulk-action por marcar_caches; CSV
app/calendar/event_ops.py                    # set_payment_status por marcar_caches
app/api/agenda_write.py                      # traduz a recusa da página do evento (409)
app/financeiro/routes.py, app/calendar/routes.py   # portas Jinja: só a recusa
app/talent_portal/portal_ops.py              # _role_summary recebe os descontos
app/notificacoes/notificacoes_ops.py         # KIND_COBRANCA_MATERIAL_AGUARDANDO
app/email_service.py                         # send_cobranca_material_email
app/__init__.py                              # duas pastas em UPLOADS_ROLE_BY_SUBFOLDER
frontend/apps/internal/src/lib/cobrancasMaterial.ts                       # NOVO
frontend/apps/internal/src/pages/CobrancasMaterialPage.tsx                # NOVO
frontend/apps/internal/src/components/CobrancasMaterial/*.tsx             # NOVO (formulário, detalhe, pagamento, cancelar)
frontend/apps/internal/src/App.tsx, lib/navigation.tsx                    # rota e item do menu
frontend/apps/internal/src/lib/{financeiro,pagamentos,coraCsv}.ts         # tipos, desconto_esperado, motivo "todo descontado"
frontend/apps/internal/src/components/Pagamentos/{PagamentoItemViews,ResumoLoteCora}.tsx
frontend/apps/internal/src/pages/PagamentosPage.tsx                       # role_descontos no lote
frontend/apps/portal/src/lib/portalCobrancas.ts, pages/PortalCobrancasPage.tsx   # NOVO
frontend/apps/portal/src/{App.tsx,components/PortalShell.tsx,components/CacheLine.tsx,lib/portalAgenda.ts,pages/PortalHistoricoPage.tsx}
```

**Decisão de estrutura**: o núcleo fica no domínio financeiro, ao lado da 368 e da 383, porque a
cobrança é caixa e a regra difícil é a da Planilha. O calendário não importa o módulo novo por conta
própria: `event_ops.set_payment_status` delega a situação da vaga a `marcar_caches`, e a 368
(`alteracao_cache_ops.registrar`) chama `soltar_da_vaga`. Decisão de arquitetura a registrar em
`docs/decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md`.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Verify no espelho `manto_399` (Princípio VIII pede `manto_local`) | o `manto_local` está numa migration anterior à 363; a 399 desce de `f392a1b2c3d4` | subir o `manto_local` desfaria o esquema que outras sessões usam |
| Import tardio de `app.financeiro.routes._pagamentos_roles_entre` no ops | o previsto tem de cair exatamente nas vagas que a Planilha mostra | copiar o filtro criaria uma segunda definição de "cachê da Planilha" (o `atrasados_ops` faz o mesmo import) |
| Item novo no menu (a 367 pede aba) | público e sentido do dinheiro diferentes dos de "Pagamentos" (R10) | como aba, Figurino e Casting veriam um item "Pagamentos" sem Planilha |
