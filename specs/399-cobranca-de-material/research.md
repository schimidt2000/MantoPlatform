# Pesquisa — Feature 399

Decisões tomadas no `/speckit-plan` (21/12/2026), cada uma com a alternativa descartada. O estado do
código foi lido na ponta da `main` (`1938d997`).

## R1. A cobrança é uma tabela própria; o que abate o saldo é um lançamento

**Decisão**: `cobrancas_de_material` (a dívida) e `cobranca_material_lancamentos` (cada valor que
abate o saldo: desconto em cachê ou pagamento direto). O saldo e a situação são **derivados**:
`saldo = valor − Σ lançamentos`; aguardando (`aprovada_em IS NULL`), cancelada (`cancelada_em`),
quitada (saldo zero), em aberto (o resto). Nada de coluna de saldo ou de situação gravada: são dois
números que poderiam divergir.

**Alternativas descartadas**:
- *Gasto extra negativo (`SpecialExpense`)*: entraria na DRE como gasto do mês e na Planilha como
  desembolso; `GastoParcela.valor > 0` e o lote do Cora recusam valor negativo.
- *Coluna de desconto na vaga (`event_roles.desconto`)*: uma vaga pode receber desconto de duas
  cobranças, e o desconto precisa sobreviver à exclusão da vaga (o Pix líquido já saiu).
- *Adiantamento (`SalaryAdvance`)*: é de salário (`User`); o cachê mora no `Talent`.

## R2. O desconto tem dois estados: previsto (calculado) e gravado (lançamento)

**Decisão**: enquanto o cachê está Não pago, o desconto é **previsto**: calculado a cada leitura,
nunca gravado. Vira **lançamento** no instante em que a vaga sai de Não pago (No banco, Pago ou
"fora do banco"), e é apagado quando ela volta a Não pago. Invariante: *lançamento de desconto
ligado a uma vaga só existe enquanto a vaga não está Não pago*.

**Por quê**: o cachê futuro muda o tempo todo (pessoa trocada, evento cancelado, valor alterado). Um
desconto reservado na aprovação teria de acompanhar cada uma dessas portas. O previsto não tem
estado para estragar; o gravado nasce no único momento em que o valor do Pix fica decidido.

**Alternativa descartada**: reservar os descontos na aprovação e refazer a reserva a cada mudança de
elenco. Mais portas a tocar (casting, sync do Google, cancelamento, "Editar tudo") para o mesmo
resultado na tela.

## R3. A distribuição do previsto

**Decisão**: `cobranca_material_ops.prever(talento_ids)`. Para cada pessoa, as cobranças em aberto
na forma "desconto" (mais antiga primeiro, por `aprovada_em`, depois `id`) e as vagas Não pagas que
a Planilha mostra (a mesma consulta `_pagamentos_roles_entre`, de `PLANILHA_ATRASADOS_DESDE` em
diante, por data do evento e `id`). Cada vaga recebe de cada cobrança
`min(valor_por_cache ou o que resta do cachê, saldo da cobrança, o que resta do cachê)`.
A base do cachê é a do item da Planilha: `coalesce(cache_lancado, cache_value)`.

O corte em `PLANILHA_ATRASADOS_DESDE` é obrigatório: antes dele há vaga "Não paga" de dado velho
que a Planilha não mostra, e ela engoliria o previsto.

## R4. O valor do item da Planilha é o líquido; o cheio vai ao lado

**Decisão**: `cobranca_material_ops.anotar_itens(items)` roda depois de todos os itens montados
(inclusive os trazidos de meses anteriores) e antes dos totais. No item `cache` com desconto:
`cache_cheio` = o valor de antes, `amount` = cheio − desconto, `desconto_material` =
`{valor, previsto, cobrancas: [{id, material, valor}]}`. Totais, exportação e lote do Cora já somam
`amount`, então saem líquidos sem mudar de fórmula. É o mesmo desenho do salário com adiantamento
(`gross_amount`, `advance_amount`, `amount` líquido).

**Alternativa descartada**: item próprio negativo ("Desconto") ao lado do cachê. O lote do Cora
descarta item com valor ≤ 0 (`coraCsv.ts`), a soma por chave Pix deixaria de bater com a tela, e
marcar o cachê sem marcar o desconto pagaria o valor cheio.

## R5. Uma função só marca a situação do cachê: `marcar_caches`

**Decisão**: `cobranca_material_ops.marcar_caches(role_ids, status, esperados, autor)` é chamada
pelas três portas vivas que gravam `EventRole.payment_status`:

| Porta | Arquivo | Como chama |
|---|---|---|
| linha da Planilha | `app/api/financeiro_write.py` (`api_set_payment_status`, ramo do cachê) | com o `desconto_esperado` do corpo |
| lote da Planilha | `app/api/financeiro_write.py` (`api_bulk_payment_action`) | com `role_descontos`; a vaga que divergiu fica de fora e entra em `skipped` |
| página do evento | `app/calendar/event_ops.py` (`set_payment_status`) | sem esperado: se a vaga tem desconto previsto, recusa e manda para a Planilha |

As três portas Jinja (`financeiro/routes.py` linha e lote, `calendar/routes.py`) não são servidas em
produção: ganham só a recusa quando a vaga tem desconto previsto ou gravado
(`vaga_tem_desconto`), sem regra nova.

A função trava, **nesta ordem e sempre por `id`**: as cobranças em aberto de todas as pessoas
envolvidas (um `SELECT … FOR UPDATE`), depois as vagas (outro). Só então relê e decide (armadilha 26
do `docs/00`: travar não relê). Travar tudo de uma vez evita o ciclo entre dois lotes que tocam as
mesmas pessoas em ordem diferente.

## R6. O Pix não sai com um valor e o sistema grava outro: `desconto_esperado`

**Decisão**: a tela manda, por vaga, o desconto que mostrou (`desconto_esperado`; ausente = 0). Na
passagem de Não pago para lançado, se o previsto de agora é diferente, a porta responde 409
`desconto_mudou` e nada muda; no lote, a vaga fica de fora com o aviso para recarregar. É o padrão
do `valor_esperado` do BV (305) e da devolução (306).

Bundle velho durante o deploy não manda o campo: vaga sem desconto segue como hoje; vaga com
desconto leva o 409, que pede a Planilha nova. O `amount` líquido chega ao bundle velho de qualquer
jeito, porque quem desconta é o servidor.

## R7. Troca, tirada e exclusão soltam o lançamento da vaga

**Decisão**: `alteracao_cache_ops.registrar` (368), quando o tipo é pessoa trocada, tirada ou vaga
excluída, chama `cobranca_material_ops.soltar_da_vaga(role_id)`: o lançamento de desconto perde o
`event_role_id` e guarda evento, personagem e data em texto. O Pix líquido já saiu, então o desconto
fica. Sem isso, quem entra na vaga herdaria o desconto de quem saiu no cálculo do líquido. Exclusão
por outro caminho (lote "Excluir", sync) cai no `ON DELETE SET NULL` do banco, com o mesmo efeito.

Mudança só de valor (368 `valor_alterado`) não toca o lançamento: a 383 continua contando o
`cache_lancado` como quitado, e o líquido do item é `cache_lancado − descontos da vaga`.

## R8. O Portal recebe os descontos por pessoa, numa consulta

**Decisão**: `_role_summary` ganha um argumento `descontos` (como já recebe `has_figurino` de fora).
`get_agenda` e `get_historico` chamam `cobranca_material_ops.descontos_do_talento(talento_id)` uma
vez (gravados + previstos). A vaga passa a devolver `cache_descontado` e `cache_desconto_previsto`;
`cache_recebido` e `cache_a_receber` descontam o gravado.

## R9. Arquivos: duas pastas, pelo despacho de papel que já existe

**Decisão**: fotos em `cobrancas_material` (Figurino, Casting, Financeiro, Superadmin) e
comprovantes em `cobrancas_material_comprovantes` (Financeiro, Superadmin), as duas em
`UPLOADS_ROLE_BY_SUBFOLDER` (`app/__init__.py`). As fotos ficam numa coluna de texto com JSON e
property tolerante (armadilha 11), até seis por cobrança.

**Alternativa descartada**: tabela de fotos. Para seis nomes de arquivo sem ciclo de vida próprio,
é uma junção a mais.

## R10. Página própria no menu, não aba de "Pagamentos"

**Decisão**: item novo "Cobranças de material" no grupo Financeiro, rota
`/financeiro/cobrancas-de-material`. A regra da 367 manda página irmã virar aba, mas esta não é
irmã de "Pagamentos": o público é outro (Figurino e Casting não abrem a Planilha) e o dinheiro anda
no sentido contrário. Como aba, o Figurino veria um item "Pagamentos" que só tem cobrança.

## R11. E-mail e aviso interno

**Decisão**: aviso no sino aos Superadmins (menos o autor) quando a cobrança nasce aguardando:
`KIND_COBRANCA_MATERIAL_AGUARDANDO` em `notificacoes_ops`, regime A (mesma transação). E-mail à
pessoa na aprovação, por `email_service.send_cobranca_material_email`, **depois do commit** e
best-effort: falha de e-mail não desfaz a aprovação. A trava `MAIL_SUPPRESS_SEND` já cobre o
ambiente local.

## R12. Espelho próprio para o verify

**Decisão**: banco `manto_399`, restaurado do dump noturno. O `manto_local` está antes da 363 (não
tem `users.talent_id`) e a migration da 399 desce de `f392a1b2c3d4`. Exceção ao Princípio VIII
registrada no plano.
