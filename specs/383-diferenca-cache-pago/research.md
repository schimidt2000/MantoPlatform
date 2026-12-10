# Pesquisa — Feature 383

Decisões tomadas no `/speckit-plan` (10/12/2026), cada uma com a alternativa descartada.

## R1. O item da vaga mostra o que foi lançado: coluna `event_roles.cache_lancado`

**Decisão**: coluna nova `cache_lancado NUMERIC(10,2) NULL` na vaga. NULL (todo o histórico) = o
item da vaga vale o `cache_value`, como hoje. Preenchida pelo núcleo na **primeira** mudança de valor
de uma vaga No banco ou Paga: recebe o cachê de antes (`foto.cache`). Daí em diante, o item da vaga
na Planilha vale `cache_lancado`, e o que passa disso vive nas linhas de diferença.

Invariante: `cache_lancado + Σ diferenças da vaga (abertas e fechadas) = cache_value`, enquanto
`cache_value ≥ cache_lancado + Σ fechadas`. Abaixo disso, a diferença em aberto some e sobra o
"pago a mais" = `cache_lancado + Σ fechadas − cache_value`.

Volta a NULL quando a pessoa muda ou sai (quem entra começa do zero, 368) e quando o cachê volta ao
valor lançado sem nenhuma diferença fechada.

**Alternativa descartada**: congelar o valor em toda passagem a No banco/Pago (como o `paid_amount`
do BV da 306). Exigiria tocar as quatro portas de situação (API, Jinja, em massa, página do evento) e
voltar a zerar no "Não pago"; a coluna preguiçosa só nasce onde a diferença nasce, por uma porta só
(`alteracao_cache_ops.registrar`).

## R2. A diferença é uma tabela própria, `diferencas_de_cache`

**Decisão**: uma linha por diferença, com vaga e evento por `ON DELETE SET NULL` e os nomes em
texto (padrão da `AlteracaoDeCache`): a linha paga é histórico de caixa e sobrevive à vaga. No máximo
**uma em aberto por vaga** (`payment_status = 'nao_pago'`), garantida por índice único parcial.
Aprovação = `aprovada_em`/`aprovada_por`; NULL = aguardando.

**Alternativas descartadas**:
- *Gasto extra automático (`SpecialExpense`)*: entraria na DRE como gasto do mês, e o custo do evento
  contaria a diferença duas vezes (cachê + gasto) — contra o FR-014.
- *Linha na `alteracoes_de_cache`*: a alteração é rastro de conferência (pendente/conferida); a
  diferença tem ciclo de pagamento próprio (aguardando → Não pago → No banco → Pago). Misturar os dois
  faria o "Conferido" virar pagamento.

## R3. A regra mora num módulo novo, chamado por dentro do `registrar` da 368

**Decisão**: `app/financeiro/diferenca_cache_ops.py`, puro. `alteracao_cache_ops.registrar` chama
`diferenca_cache_ops.depois_da_mudanca(...)` antes de decidir se há rastro. Assim as cinco portas que
já passam pelo `registrar` (card do Casting, "Remover vaga", "Editar tudo" com personagens e
coordenador, hora extra da 374) ganham a regra sem nenhuma linha nova nelas.

`depois_da_mudanca` roda também quando a vaga voltou a Não pago mas já tem `cache_lancado` (o
Financeiro desfez um "Pago" por engano). Nesse estado o item da vaga ainda não saiu, então a mudança
é absorvida por ele: `cache_lancado = cache − Σ fechadas`, e a diferença em aberto, se houver, é
apagada. Sem isso, a mudança de cachê nesse estado quebraria o invariante do R1.

Quem é Superadmin sai do `autor_id` (o papel do `User`), dentro do módulo: as portas não ganham
argumento novo.

A ligação com as alterações da 368 é pela vaga (`event_role_id`), sem coluna nova: a aprovação confere
as pendentes da mesma vaga.

A frase de quem salvou continua saindo de `frase_para_quem_salvou`: o resultado da diferença viaja
num atributo transitório da `AlteracaoDeCache` devolvida (não mapeado).

## R4. Aprovar confere a alteração; o Superadmin que altera já aprova

**Decisão**: `POST /api/financeiro/diferencas-de-cache/<id>/aprovar` com `{"valor": 50.0}`. Trava a
linha (`FOR UPDATE`), recusa 409 `ja_aprovada` e 409 `valor_mudou` (o valor da tela não é mais o da
linha), grava quem e quando, e chama `alteracao_cache_ops.conferir` em cada pendente da vaga. O
Superadmin que muda o cachê gera a diferença já aprovada por ele (decisão do dono, 10/12).

Gate: `_has_role(SUPERADMIN)`, o mesmo do "Conferido" da 368.

## R5. Na Planilha a diferença é um tipo de item novo, `diferenca_cache`

**Decisão**: segue o caminho do `expense_parcela` da 353 — leitura do mês, entrada nos atrasados,
ramo próprio no `set-status` antes do `else` do cachê, lista própria no `bulk-action`
(`diferenca_ids`). Situação do item: `aguardando_aprovacao` enquanto não aprovada, senão a
`payment_status` da linha. O mês é o do evento (`evento_data`), como o cachê.

`aguardando_aprovacao` fica fora de `pago`/`no_banco`/`pendente`/`futuro` e também do `total` e de
`anteriores`, ganhando o total próprio `aguardando`. O lote do Cora já só pega Não pago e
selecionados, e o item aguardando não é selecionável.

Evento cancelado: a diferença em aberto sai da Planilha junto com a vaga (o mesmo filtro de
`_pagamentos_roles_entre`); a fechada fica.

## R6. O item da vaga ganha `cache_atual` e `pago_a_mais`

**Decisão**: `diferenca_cache_ops.anotar_itens(items)`, chamada depois da `anotar_itens` da 368. Só
olha vagas com `cache_lancado` preenchido. O "agora" da marca da 368 passa a ler `cache_atual` (antes
lia `item.amount`, que agora é o valor lançado).

## R7. Portal: recebido × a receber pela mesma conta

**Decisão**: `diferenca_cache_ops.recebido_da_vaga(role)` devolve o que já foi pago à pessoa naquela
vaga (item da vaga se Pago + diferenças Pagas). O portal passa a somar "Recebido" e "A receber" por
ela e manda `cache_recebido`/`cache_a_receber` por vaga; o selo vira "Pago em parte" quando as duas
partes existem.

## R8. Fora deste corte (viram dívida no `docs/05`)

- Dashboard financeiro (`pagamentos_realizados`/`pendentes`) e `cancel_ops.cache_pago_do_evento`
  continuam somando o `cache_value` de vaga paga. No cancelamento a conta só decide "tem cachê pago
  ou não" (> 0), e o número a mais não muda a decisão.
- Planilha Jinja (não servida em produção) e o `set-status` Jinja não conhecem o tipo novo, como já
  não conhecem o `expense_parcela`.
