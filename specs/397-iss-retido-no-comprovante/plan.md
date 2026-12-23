# Plano de implementação: ISS retido no comprovante

**Branch**: `397-iss-retido-no-comprovante` | **Data**: 2026-12-21 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/397-iss-retido-no-comprovante/spec.md`

## Resumo

Cada comprovante passa a guardar, além do valor recebido, o ISS que o tomador reteve naquele
pagamento (`event_payments.iss_retido`, opcional). A venda ganha, na leitura, o **coberto** =
recebido líquido das devoluções + ISS retido do grupo, e tudo o que hoje sai do recebido líquido
(saldo, quitação, sinal, parcela a vencer, link de cartão, mensagem de cobrança) passa a sair do
coberto, num lugar só: `cobranca_ops.VendaResumo`. O Painel Financeiro e o Dashboard Comercial leem
o mesmo valor; a DRE mantém a receita cheia e garante que o imposto de cada venda nunca seja menor
que o ISS já retido. A escrita entra pela porta única dos comprovantes
(`cancel_ops.gravar_comprovante_no_grupo`), sob a trava do grupo.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: as da casa; nenhuma nova

**Armazenamento**: PostgreSQL. Uma coluna nova, `event_payments.iss_retido NUMERIC(12,2) NULL`,
migration à mão `f397a1b2c3d4` sobre `f392a1b2c3d4` (head da `main` e da produção em 21/12/2026)

**Verificação**: `specs/397-iss-retido-no-comprovante/verify_397.py` contra o espelho `manto_397`
(restaurado do dump de 21/12/2026; ver Rastreamento de complexidade); `cd frontend && npm run
typecheck`; `ruff check` nos tocados; tela aberta no Browser pane, desktop e 390 px

**Plataforma-alvo**: web — app interno (staff em desktop e celular)

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: a Home ganha **uma** consulta agregada fixa (ISS retido por evento, só
linhas com valor); a DRE, uma por visão. Nada por linha.

**Restrições**: campo novo do payload é opcional no React (janela de deploy, `docs/00` §6 item 21);
o `PATCH` de comprovante sem a chave `iss_retido` não mexe no valor gravado (bundle em cache); mês
sem ISS retido sai idêntico ao de hoje, inclusive no expoente dos `Decimal` da DRE (só se soma
quando há o que somar, como na 306)

**Escala/escopo**: 1 coluna; 0 endpoint novo (2 ganham um campo); 1 módulo puro novo
(`app/financeiro/iss_retido_ops.py`); 6 arquivos de backend tocados; 5 de frontend

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | A conta do saldo já tem fonte única (`cobranca_ops.VendaResumo`, 299) e a escrita já tem porta única (`gravar_comprovante_no_grupo`, 306): a feature acrescenta um termo às duas, não cria caminho. O campo de dinheiro é o `MoneyInput`; a linha de detalhe da DRE é o `kind: "detalhe"` da 306 |
| II. Padrões de código | Type hints e docstring nas funções novas; constante `ISS_ALIQUOTA_MAXIMA` em `app/constants.py`; `ruff check` nos tocados, `ruff format` só no módulo novo |
| III. Camadas / API First | `iss_retido_ops.py` puro (sem `flask.request`); as views só leem o campo, chamam o núcleo e serializam |
| IV. Não quebrar o que funciona | Coluna aditiva e nula; sem ISS retido toda conta devolve o mesmo número (cenário 1 do verify compara antes × depois); `recebido` não muda de significado em lugar nenhum |
| V. UI/UX com feedback | Mutations do TanStack Query que já existem (`useAddPayment`, `useEditPayment`); botão com `loading`; erro da API mostrado junto do formulário, sem apagar o digitado |
| VI. Esteira (Nível 1) | Esteira completa; artefatos em `specs/397-iss-retido-no-comprovante/` |
| VII. Living Spec | Spec escrita e esclarecida antes do plano; decisão em `docs/decisoes/2026-12-21-iss-retido-mora-no-comprovante.md` |
| VIII. Verify antes do núcleo | `verify_397.py` na fase Foundational, falhando por faltar a coluna e o termo na conta; depois verde. Roda contra `manto_397` (exceção justificada abaixo) |
| IX. Dinheiro BRL | `Numeric(12,2)`/`Decimal` no servidor; `MoneyInput` e `formatBRL` na tela; o trecho novo do histórico usa `format_brl` |
| X. Mobile-first público | Não toca superfície pública; a aba Comercial é conferida em 390 px (regra do dono para tela interna) |
| XI. Framer Motion | Sem animação nova |
| XII. Combobox / Maps | Não se aplica |
| XIII. RBAC declarado | Sem endpoint novo. `POST /api/events/<id>/payments` segue `_CAN_EDIT_EVENT`; `PATCH /api/payments/<id>` segue só Superadmin. Linhas de `docs/01` §4.3 atualizadas |
| XIV. Config / efeito externo | Sem variável de ambiente; nada escreve fora |
| XV. Texto por superfície | App interno, tom operacional. Termo: "ISS retido" (o da aba Comercial, "ISS retido pelo tomador"); "Retido" sozinho continua sendo o do cancelamento. Verbo "Informar". Nenhuma mensagem nova é comparada pelo frontend (o erro vai em `fields.iss_retido`) |
| Stack | Migration à mão, `down_revision = "f392a1b2c3d4"`; sem Jinja novo; sem segredo |
| Operação e Deploy | Não toca `startCommand`. Migration aditiva (`ADD COLUMN` nulo, sem reescrita de tabela): não pede ensaio de destrutiva. Toca o backend: publica em lote, fora do horário |

**Reavaliação pós-Phase 1**: sem violação nova. A única exceção é a do espelho (abaixo).

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/397-iss-retido-no-comprovante/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api.md
├── checklists/
├── tasks.md
├── dados-2026.md        # o que preencher em produção depois do deploy (só leitura conferida)
└── verify_397.py
```

### Código

```text
migrations/versions/f397a1b2c3d4_iss_retido_no_comprovante.py   # ADD COLUMN, à mão
app/models.py                         # EventPayment.iss_retido
app/constants.py                      # ISS_ALIQUOTA_MAXIMA
app/financeiro/iss_retido_ops.py      # NOVO, puro: normalizar, validar, somas por evento e por venda
app/financeiro/cobranca_ops.py        # VendaResumo.iss_retido / .coberto; saldo, sinal, parcela; linha da Home
app/financeiro/pix_ops.py             # _alvos: sinal e parcela pelo coberto
app/financeiro/vendas_ops.py          # coberto_map → situação de recebimento (Dashboard Comercial)
app/financeiro/routes.py              # _compute_drg (imposto ≥ ISS retido; chave iss_retido); "a receber" do Jinja
app/calendar/cancel_ops.py            # gravar_comprovante_no_grupo aceita iss_retido
app/calendar/routes.py                # _add_payment_record / _edit_payment_amount levam o campo
app/api/agenda_write.py               # POST e PATCH de comprovante leem o campo; histórico
app/api/agenda_read.py                # cobranca.iss_retido; pagamentos.items[].iss_retido
app/api/financeiro_read.py            # "a receber" e situação pelo coberto
frontend/apps/internal/src/lib/{agenda,eventAttachments,financeiro,dashboard}.ts
frontend/apps/internal/src/components/EventDetail/FinanceiroSection.tsx
frontend/apps/internal/src/components/home/PainelCobrancas.tsx
frontend/apps/internal/src/pages/FinanceiroDashboardPage.tsx
```

**Decisão de estrutura**: a regra nova (o que é ISS retido válido, quanto há por evento e por
venda) mora num módulo puro do financeiro, `iss_retido_ops.py`, para que `cobranca_ops`,
`vendas_ops`, a DRE e a porta do comprovante leiam a mesma soma. A **conta do saldo** fica onde já
está (`VendaResumo`); a **escrita** fica onde já está (`gravar_comprovante_no_grupo`). Nenhum dos
dois lugares é duplicado.

## Desenho

### A conta (leitura)

```text
recebido          = Σ event_payments.amount do grupo            (não muda)
devolvido         = Σ devoluções aprovadas do grupo             (306, não muda)
iss_retido        = Σ event_payments.iss_retido do grupo        (novo)
coberto           = recebido − devolvido + iss_retido           (novo)
saldo             = valor − coberto                             (era valor − recebido líquido)
quitada           = saldo < R$ 1,00                             (mesma folga)
sinal_pendente    = coberto < valor/2 − R$ 1,00                 (era recebido líquido)
parcela descoberta: acumulado das parcelas − coberto ≥ R$ 1,00  (era recebido líquido)
```

`recebido_liquido` continua existindo e continua sendo o dinheiro que ficou; quem o usava para
decidir **quanto falta** passa a usar `coberto` (`cobranca_ops` e `pix_ops._alvos`).

### A escrita

`gravar_comprovante_no_grupo(event, acao, …, iss_retido=MANTER)`:

1. `travar_grupo(event)` (T1, como hoje) e as recusas de hoje.
2. Se a ação informa ISS retido (`adicionar` com valor; `editar` com a chave): normaliza (vazio ou
   zero → `None`) e valida **antes de salvar arquivo**, com a venda lida sob a trava:
   negativo → recusa; venda cancelada, sem valor, cortesia ou permuta → recusa; soma dos outros
   comprovantes da venda + o novo acima de `ISS_ALIQUOTA_MAXIMA`% do valor da venda → recusa. Toda
   recusa é `CancelValidationError` 400 com `fields.iss_retido`.
3. Grava no `EventPayment` junto com o valor. `editar` sem a chave não toca na coluna.
4. `reaplicar_por_dinheiro` como hoje (o cancelado não lê a coluna).

Nenhuma trava nova: a ordem T1 → dependentes é a de hoje (`docs/00` §6 itens 25 e 26).

### Painel Financeiro, Dashboard Comercial e DRE

- **"A receber de clientes"** (API e Jinja): `max(venda − recebido − iss_retido, 0)` por evento
  principal, na mesma base de hoje (os comprovantes do próprio evento). Só subtrai quando há ISS
  retido.
- **Situação de recebimento** (`event_payment_status`): recebe o coberto do evento no lugar do
  recebido. Dois chamadores: o painel financeiro e `vendas_ops.serialize_sales`.
- **DRE** (`_compute_drg`): receita como hoje. Impostos como hoje, **mais** o excesso de cada venda:
  `max(iss_retido da venda − provisão da venda, 0)`, somado só quando positivo. Na venda "com nota"
  a provisão (alíquota × venda) já é maior que o ISS e o excesso é zero; na venda sem a marca o
  excesso é o próprio ISS retido. Chave nova `iss_retido` (Σ do conjunto, `Decimal("0")` sem
  retenção) para a tela mostrar a linha de detalhe. A soma por venda é do grupo, por consulta
  (`iss_retido_ops.por_venda`).

### O que não muda (e por quê)

- `cancel_ops` (retido do cancelamento, devolução máxima, resumo): continua pago − devolvido.
- Comissão, BV, `tendencia_mensal`, KPIs comerciais: a venda é a cheia.
- A tela Jinja do evento (`app/calendar/routes.py`, conta própria desde antes da 299): não é servida
  em produção; fica como está e a divergência vai ao `docs/05`.
- `audit_agent._candidatos` ("com saldo aberto" para achar dono de arquivo órfão): heurística; uma
  venda fechada por ISS retido pode aparecer como candidata. Sem efeito em dinheiro; não tocado.
- `linha_do_tempo_ops` (ficha da cliente): mostra o valor do comprovante; não tocado.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| VIII: o verify roda contra `manto_397`, não contra `manto_local` | O `manto_local` é compartilhado pelas worktrees e está parado em 30/09, na migration `d334b2c4e6f8` de uma branch do CRM; `flask db upgrade` desta branch não acha essa revisão | Refazer o `manto_local` apagaria o esquema das outras sessões. `manto_397` é o dump de produção de 21/12/2026 02h, na `f392a1b2c3d4`, com a migration desta feature por cima (URL em `.local-db-url` da worktree, ignorado pelo git) |
| III: import tardio de `app.calendar.routes` e de `cobranca_ops` dentro das funções | É o padrão vigente para quebrar ciclo entre `calendar` e `financeiro` (`docs/00` §7) | Mover `_add_payment_record` para um `_ops` é a refatoração que o `docs/00` §7 manda não fazer de passagem |
