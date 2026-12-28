# Pesquisa — 397 ISS retido no comprovante

Lido em 21/12/2026: o código na `main` (`1938d997`) e a produção em modo somente leitura
(`alembic_version = f392a1b2c3d4`).

## 1. Onde mora o ISS retido

**Decisão**: uma coluna opcional no comprovante, `event_payments.iss_retido`.

**Por quê**: a retenção chega junto com o pagamento. Cada depósito de shopping já vem menor, e é na
hora de inserir o comprovante que a pessoa tem a nota na mão e vê a diferença. O comprovante é a
única coisa que as dez vendas de 2026 têm em comum:

| Dado em produção (dez vendas com retenção) | Quantas |
|---|---|
| Têm comprovante lançado | 10 |
| Têm nota lançada no sistema | 7 |
| Estão marcadas "Precisa de nota fiscal" | 5 |
| Têm "ISS retido pelo tomador" preenchido nos dados da nota | 5, e três deles dizem "não" |

**Alternativas descartadas**:

- **Um campo na venda** (percentual ou valor em `calendar_events`). Uma linha só por venda, mais
  simples de somar. Descartada porque: (a) não acompanha a parcela — no #1504 metade da venda ainda
  vai vencer, e a venda precisaria saber quanto da retenção já "aconteceu" para não dar a parcela
  futura como coberta; (b) pede um segundo lugar de digitação, longe do comprovante, na seção que
  hoje só o Comercial preenche; (c) mudar o valor da venda (373, quando subir) obrigaria a recalcular
  o campo; (d) percentual esconde a base (venda? nota? o #1534 tem venda de R$ 24.750 e nota de
  R$ 22.000).
- **Na nota fiscal** (`event_invoices` ou o booleano `nota_iss_retido` que já existe). É onde a
  retenção nasce fiscalmente, e é para onde a 329 aponta. Descartada **por enquanto** porque três das
  dez vendas não têm nota no sistema, lançar nota é fluxo do Superadmin, e o booleano que já existe
  estava errado em três de cinco. Quando a 329 emitir a nota pelo sistema, ela pode **sugerir** o
  valor no lançamento do comprovante; a coluna continua sendo a fonte.
- **Lançar um "comprovante" fictício do valor retido.** É o remendo que fecharia a venda hoje.
  Descartada: infla o recebido, o caixa por conta e a conciliação com o extrato (o dinheiro não
  entrou).
- **Baixar o valor da venda.** Descartada: derruba a receita, a comissão e a base da nota; o ISS é
  imposto da Manto, não desconto.

## 2. Onde a conta do saldo é feita hoje

| Lugar | O que calcula | Base | Entra na feature? |
|---|---|---|---|
| `cobranca_ops.VendaResumo` (`app/financeiro/cobranca_ops.py`) | saldo, quitada, sinal, vencimento; alimenta Home, aba Comercial (`_compute_cobranca`), mensagem de cobrança, link de cartão | grupo inteiro | sim — a fonte |
| `pix_ops._alvos` | valores esperados de um PIX (sinal, parcela, saldo) | `VendaResumo` | sim (troca `recebido_liquido` por `coberto`) |
| `app/api/financeiro_read.py` e `app/financeiro/routes.py` | "a receber de clientes" e situação de cada evento | comprovantes do próprio evento principal | sim (subtrai o ISS retido do evento) |
| `vendas_ops.serialize_sales` | situação no Dashboard Comercial | comprovantes do próprio evento | sim |
| `_compute_drg` | receita, impostos, lucro | por evento principal, pela data | sim (imposto ≥ ISS retido) |
| `cancel_ops` (`total_recebido`, `_pago_por_evento`, resumo do cancelamento) | pago − devolvido = retido do cancelamento | grupo | não |
| Tela Jinja do evento (`app/calendar/routes.py` ~1995) | cópia antiga da conta | evento | não (não servida) |
| `audit_agent._candidatos` | heurística "tem saldo" para arquivo órfão | SQL própria | não |

**Decisão**: o termo novo entra em `VendaResumo` (propriedade `coberto`) e nos dois painéis que têm
conta própria. **Por quê**: a 299 já centralizou cobrança ali; os painéis financeiros nunca leram
`VendaResumo` (base por evento, não por grupo) e trocar a base deles mudaria número de venda sem
retenção — FR-010 proíbe. A diferença de base entre Home e Painel Financeiro é anterior e vai ao
`docs/05`.

## 3. A porta de escrita

**Decisão**: `cancel_ops.gravar_comprovante_no_grupo` ganha o parâmetro `iss_retido`; a validação é
feita depois de `travar_grupo` e antes de salvar o arquivo, com `CancelValidationError` (400,
`fields.iss_retido`).

**Por quê**: é a porta única desde a 306 (comprovante, PIX do e-mail, link de cartão); a trava do
grupo já serializa dois lançamentos simultâneos, e o limite de 5% é uma soma sobre o grupo — precisa
ser lida sob a mesma trava. A exceção existente já sabe apontar campo e é traduzida por
`_recusa_do_cancelado` nos dois endpoints.

**Alternativa descartada**: validar na view. Duas requisições simultâneas passariam, cada uma, do
limite somado.

## 4. A DRE

**Decisão**: receita inalterada; `impostos += Σ max(ISS retido da venda − provisão da venda, 0)`;
chave nova `iss_retido` com o total do período.

**Por quê**: a alíquota das Configurações (16% por padrão) é a carga total estimada sobre a venda com
nota, e o ISS é parte dela — somar por cima contaria o imposto duas vezes. Mas cinco das dez vendas
com retenção não estão marcadas "com nota": para elas a DRE provisiona zero, e o ISS retido é um
imposto que **comprovadamente** foi pago. O `max` cobre os dois casos sem pedir que alguém arrume a
marca antes.

**Armadilha conferida**: `Decimal("0") + Decimal("0.00")` muda o expoente do resultado; o verify de
DRE de features antigas compara payload inteiro. O excesso só é somado quando positivo, e a chave
nova é sempre `Decimal("0")` quando não há retenção.

**Alternativas descartadas**: (a) linha própria "ISS retido" somando aos impostos — conta dobrado na
venda com nota; (b) abater da receita — o enunciado do dono e a contabilidade dizem que a receita é
a cheia; (c) lançar como gasto extra do evento — distorce a margem do evento e a comissão por lucro.

## 5. Limite de digitação

**Decisão**: Σ ISS retido da venda ≤ 5% do valor da venda (`ISS_ALIQUOTA_MAXIMA`), somando o grupo.

**Por quê**: 5% é o teto legal da alíquota do ISS (LC 116/2003, art. 8º, II). Por venda e não por
comprovante: no #1326 a cliente pagou a primeira metade cheia (R$ 13.500,00) e descontou a retenção
inteira (R$ 675,00 = 5,26% **do comprovante**, 2,5% da venda) na segunda.

**Alternativa descartada**: sem limite. Um ponto fora do lugar (R$ 11.660,00 em vez de R$ 1.166,00)
quitaria uma venda que deve dinheiro.

## 6. Janela de deploy e bundle em cache

- `POST` sem o campo → sem retenção (comportamento de hoje).
- `PATCH` com `{amount}` e sem a chave `iss_retido` → não toca na coluna (sentinela `MANTER`). É o
  que a tela antiga manda; sem isso, corrigir o valor por uma aba aberta antes do deploy apagaria a
  retenção.
- O React novo trata toda chave nova como opcional (`docs/00` §6 item 21).

## 7. Espelho para o verify

O `manto_local` compartilhado está em `d334b2c4e6f8` (migration de outra branch) com dados de
setembro. Criado `manto_397` a partir de `backups/manto_2026-12-21_0200.dump` (head `f392a1b2c3d4`).
Registrado no Rastreamento de complexidade do plano.

## 8. Achado lateral (fora do escopo)

O script do hook `before_specify` (`.specify/extensions/git/scripts/bash/create-new-feature.sh:129`)
limpa o prefixo `* ` das branches mas não o `+ ` que o git põe nas que estão abertas em outra
worktree. Com `395-busca-geral` e `396-folgas-na-agenda` abertas em worktrees, ele devolveu **395**
de novo. A branch foi renomeada para 397 à mão. Fica como follow-up; não é corrigido aqui.
