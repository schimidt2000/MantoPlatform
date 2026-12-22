# Feature 400 — Crédito da cliente: o que ela já pagou fica guardado para outra festa

**Branch**: `400-credito-da-cliente` (da `main`, `1938d997`) · **Created**: 2026-12-22 ·
**Status**: Aprovada pelo dono em 22/12/2026 · **Migration**: `f400a1b2c3d4`, aditiva (três tabelas e
o CHECK de `event_payments` ampliado), sobre `f392a1b2c3d4` — há migrations em branch na 397 e na 399 ·
**Nível**: 1 (feature)

**Input**: pedidos do dono em 22/12/2026.

## O pedido, nas palavras do dono *(obrigatório)*

> "uma cliente agora quer cancelar e quer deixar o que ela já pagou de crédito para depois. Isso é ok
> para gente, não é um problema. Só falta ter isso no sistema próximo de como já funciona o
> cancelamento hoje, podemos apenas melhorar para abranger isso."

> "Importantissimo também gerar uma imagem que alegue o que ficou de crédito. Assim podemos enviar
> para a cliente o certificado e ela fique ciente"

> "ela quer diminuir a quantidade de personagens e o resto ficar de crédito. acho que podemos também
> cobrir casos como esse na feature"

### Respostas do dono

- **Quem usa o crédito**: Comercial e Superadmin.
- **Quem reduz a festa e gera o crédito**: o Comercial pede, o Superadmin aprova. O Superadmin também
  faz direto. O pedido de cancelamento que já existe aceita crédito combinado.
- **Divisão**: livre entre crédito, devolução por PIX e o que fica com a Manto.
- **Validade**: 12 meses, editável. Vencido, nada acontece sozinho: o dono prorroga, devolve ou encerra.
- **Comissão**: só na festa nova. Se a antiga já foi paga, desconta no próximo pagamento.
- **Crédito encerrado sem uso**: gera comissão, porque o dinheiro ficou com a Manto.

### O caso real

Evento 1555, SHOW de 23/12/2026 às 21h. Na cópia da produção de 20/12: venda de R$ 10.878,00,
R$ 10.878,00 recebidos, cliente ligada, seis personagens, 9 pessoas escaladas (8 confirmadas) e
comissão de R$ 271,95 já paga. A festa continua; sai parte dos personagens e a sobra vira crédito.
No Kommo, lido em 22/12: a cliente aceitou "Papai Noel e Noelete, mesmo dia, mesmo horário, restante
deixar de crédito"; a proposta nova é R$ 4.174,67 (à vista R$ 3.965,94) e a equipe escreveu crédito de
R$ 6.703,33. Não vi a cliente confirmar o preço.

## Cenários e Verificação *(obrigatório)*

### História 1 — Cancelar e deixar crédito (Prioridade: P1)

No diálogo de cancelar, o Superadmin informa quanto vira crédito e quanto volta por PIX. A tela mostra
o que fica com a Manto. O crédito nasce na ficha da cliente.

**Por que esta prioridade**: é o pedido original; hoje nenhuma das três opções serve.

**Verificação**: cenários 1 a 4.

**Cenários de aceite**:

1. **Dado** um evento com R$ 1.000 pagos, **Quando** cancelo com R$ 700 de crédito e R$ 0 de PIX,
   **Então** nasce um crédito de R$ 700 e o retido é R$ 300.
2. **Dado** o mesmo evento, **Quando** cancelo com R$ 500 de crédito e R$ 200 de PIX, **Então** a
   devolução de R$ 200 vai à Planilha de Pagamentos e o retido é R$ 300.
3. **Dado** crédito e PIX que somam mais que o pago, **Quando** confirmo, **Então** o cancelamento é
   recusado e nada é gravado.
4. **Dado** um evento sem cliente ligada, **Quando** escolho crédito, **Então** a tela pede que eu
   ligue a cliente antes.

### História 2 — Diminuir a festa e deixar a sobra de crédito (Prioridade: P1)

A festa continua. No evento, o Superadmin clica em **Reduzir e deixar crédito**, informa o valor novo
da venda e o motivo, e vê: valor antigo, valor novo, recebido, crédito, PIX e o efeito na comissão. O
Comercial usa o mesmo diálogo para **pedir**; nada muda até o Superadmin aprovar.

**Por que esta prioridade**: é o caso da cliente de agora.

**Verificação**: cenários 5 a 8.

**Cenários de aceite**:

1. **Dado** uma venda de R$ 10.878 toda paga, **Quando** reduzo para R$ 8.000, **Então** a venda passa
   a R$ 8.000, nasce crédito de R$ 2.878 e o evento aparece quitado, sem recebido a mais.
2. **Dado** uma venda de R$ 10.000 com R$ 5.000 pagos, **Quando** reduzo para R$ 8.000, **Então** não
   nasce crédito e o que falta receber cai para R$ 3.000.
3. **Dado** a comissão da venda já paga, **Quando** reduzo, **Então** a diferença vira desconto no
   próximo pagamento de quem a recebeu.
4. **Dado** a redução feita, **Quando** abro o elenco, **Então** nenhuma vaga foi removida e nenhum
   cachê mudou: a tela lembra de ajustar o elenco pelo caminho de sempre.

5. **Dado** o pedido do Comercial, **Quando** o Superadmin aprova, **Então** o ato usa os valores do
   pedido (que ele pode corrigir) e quem pediu é avisado. **Quando** recusa, nada muda.

### História 3 — Certificado de crédito em imagem (Prioridade: P1)

Logo depois do ato, a tela mostra o certificado pronto, com **Copiar imagem**, **Compartilhar** (no
celular) e **Baixar**, e uma mensagem para enviar junto. Dá para gerar de novo pela ficha da cliente e
pelo evento de origem.

**Por que esta prioridade**: o dono marcou como importantíssimo; é o que deixa a cliente ciente.

**Verificação**: cenário 9 e conferência de tela no computador e em 390 px.

**Cenários de aceite**:

1. **Dado** um crédito recém-criado, **Quando** copio a imagem, **Então** ela traz logo da Manto,
   número, nome da cliente, valor, festa de origem com a data, emissão, validade e como usar.
2. **Dado** o mesmo certificado, **Então** ele não traz CPF, telefone, motivo nem valor retido.
3. **Dado** um crédito usado em parte, **Quando** gero de novo, **Então** sai o mesmo número com o
   saldo atual e a data em que o saldo foi conferido.

### História 4 — Usar o crédito numa festa nova (Prioridade: P1)

Ao abrir a venda de uma cliente com saldo, a Comercial vê "Esta cliente tem R$ X de crédito" e aplica
o valor que quiser, até o saldo e até o que falta pagar.

**Por que esta prioridade**: sem isto o crédito não serve para nada.

**Verificação**: cenários 10 a 13.

**Cenários de aceite**:

1. **Dado** saldo de R$ 2.878 e festa nova de R$ 5.000, **Quando** aplico tudo, **Então** faltam
   R$ 2.122 e o saldo zera.
2. **Dado** saldo de R$ 2.878 e festa de R$ 2.000, **Quando** aplico, **Então** a festa fica quitada
   e sobram R$ 878 com a mesma validade.
3. **Dado** um crédito de outra cliente, **Quando** tento aplicar, **Então** é recusado.
4. **Dado** uma festa com crédito aplicado, **Quando** ela é cancelada, **Então** a tela propõe
   devolver esse valor ao saldo e o Superadmin confirma a divisão.
5. **Dado** crédito aplicado por engano, **Quando** desfaço, **Então** o valor volta ao saldo.

### História 5 — Acompanhar e encerrar (Prioridade: P2)

O Superadmin vê todos os créditos em aberto, com o total, e trata os que vencem.

**Por que esta prioridade**: crédito é dívida da Manto com a cliente; ela precisa aparecer em um lugar.

**Verificação**: cenários 14 a 17.

**Cenários de aceite**:

1. **Dado** um crédito que vence em 30 dias, **Então** o Superadmin recebe um aviso.
2. **Dado** um crédito vencido, **Então** ele não pode ser usado até eu prorrogar, e nada vira receita
   sozinho.
3. **Dado** um saldo, **Quando** escolho devolver, **Então** o PIX vai à Planilha de Pagamentos e o
   saldo cai.
4. **Dado** um saldo, **Quando** encerro com motivo, **Então** o valor conta como receita no mês do
   encerramento, e a comissão proporcional vai para quem vendeu a festa de origem.

### Casos de borda

- Duas pessoas aplicam o mesmo crédito ao mesmo tempo: a segunda é recusada; o saldo nunca fica negativo.
- Comprovante do evento de origem corrigido para menos: recusado se o recebido ficar abaixo de
  devolvido + crédito.
- Devolução alterada depois do cancelamento: o teto desconta o crédito.
- Cancelar um dia de um grupo: a mesma divisão, com o crédito no lugar de parte da devolução.
- Evento com nota emitida: o ato segue e a tela avisa para conferir a nota com o contador.
- Fichas de cliente duplicadas ou excluídas: ficha com crédito não pode ser excluída.
- Evento de origem ou de destino com crédito não pode ser excluído, só cancelado.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: O cancelamento DEVE aceitar, juntos, valor de crédito e valor de devolução. O retido é
  pago − devolvido − crédito. As três opções de hoje continuam com o mesmo resultado.
- **FR-002**: O crédito DEVE pertencer a uma cliente e guardar origem, valor, validade, número, autor e data.
- **FR-003**: Todo movimento (criação, uso, estorno do uso, devolução, prorrogação, encerramento) DEVE
  ficar num extrato, com autor e data. O saldo é a soma do extrato, nunca um campo editável.
- **FR-004**: O crédito NÃO DEVE contar como receita, retido ou comissão ao nascer.
- **FR-005**: Na festa nova, o crédito aplicado DEVE contar como valor já pago para saldo, parcelas,
  sinal e quitação, e aparecer identificado como crédito, não como dinheiro que entrou.
- **FR-006**: O dinheiro de origem NÃO DEVE contar duas vezes em nenhuma tela: o que saiu como crédito
  deixa o recebido líquido da origem.
- **FR-007**: A redução DEVE exigir motivo e valor novo maior que zero e até o atual (igual só no FR-012).
- **FR-008**: O crédito da redução DEVE ser no máximo recebido − devolvido − valor novo da venda.
- **FR-009**: Na redução, o BV DEVE acompanhar a venda pela regra que já existe, e a diferença de
  comissão já paga DEVE virar desconto no próximo pagamento.
- **FR-010**: A redução NÃO DEVE mexer em vaga, cachê, título ou horário do evento.
- **FR-011**: Um crédito NUNCA DEVE nascer sozinho de um recebido maior que a venda. Em 20/12 havia
  24 vendas ativas assim, somando R$ 173.665,53, por motivos que não são crédito.
- **FR-012**: Um evento que já teve a venda reduzida antes desta feature DEVE poder gerar o crédito da
  sobra depois, pelo mesmo botão, sem reduzir de novo.
- **FR-013**: A validade DEVE nascer em 12 meses e ser editável no ato e depois, só pelo Superadmin.
- **FR-014**: O certificado DEVE ser desenhado no navegador, pelo caminho do "Avisar grupo".
- **FR-015**: O histórico do evento DEVE registrar criação e uso do crédito.
- **FR-016**: O Comercial DEVE poder pedir a redução; um pedido pendente por evento. Só o Superadmin
  aprova ou recusa. O cancelamento do evento fecha o pedido.
- **FR-017**: Encerrar um saldo DEVE gerar comissão na proporção da venda de origem, no primeiro repasse
  aberto de quem a recebia.

### Entidades *(se houver dados)*

- **Crédito**: cliente, evento de origem, tipo de origem (cancelamento ou redução), valor, validade, número.
- **Movimento do crédito**: tipo, valor, evento de destino ou gasto da devolução, autor, data, motivo.
- **Redução**: pedido e ato na mesma linha: venda antes e nova, crédito, devolução, quem pediu e quem decidiu.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- Criar (cancelamento e redução), aprovar ou recusar pedido, prorrogar, devolver e encerrar: Superadmin real, como no cancelamento.
- Pedir a redução: Comercial e Superadmin.
- Ver saldo, aplicar, desfazer o uso e gerar o certificado: Comercial e Superadmin.

## Verificação (`verify_400.py`) *(obrigatório — Princípio VIII)*

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1-2 | Cancelar com crédito, com e sem PIX | crédito, devolução e retido ao centavo | não |
| 3 | Crédito + PIX acima do pago | recusa sem gravar nada | **sim** |
| 4 | Evento sem cliente | recusa | **sim** |
| 5 | Reduzir venda toda paga | venda, crédito, quitado | não |
| 6 | Reduzir venda paga em parte | sem crédito, saldo menor | não |
| 7 | Reduzir com comissão paga | desconto no próximo ciclo | não |
| 8 | Venda já reduzida à mão | crédito só da sobra | não |
| 9 | Dados do certificado | sem CPF, telefone, motivo ou retido | não |
| 10-11 | Usar tudo e usar parte | saldo e cobrança | não |
| 12 | Crédito de outra cliente | recusa | **sim** |
| 13 | Dois usos ao mesmo tempo | só um passa | **sim** |
| 14 | Usar crédito vencido | recusa | **sim** |
| 15 | Devolver e encerrar saldo | Planilha; receita no mês do encerramento | não |
| 16 | Comercial tenta criar ou encerrar | 403 | **sim** |
| 16b | Comercial pede, Superadmin aprova e recusa; segundo pedido | pedido → ato; 409 no segundo | **sim** |
| 17 | DRE e Comercial antes e depois | nada conta duas vezes; mês sem crédito idêntico ao de antes | não |
| 18 | Limpeza | registros descartáveis apagados | — |

Conferência de tela: cancelar, reduzir, ficha da cliente, venda nova e certificado, também em 390 px.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Do clique ao certificado copiado em menos de 2 minutos.
- **SC-002**: A soma de receita da festa de origem e da nova é igual ao dinheiro que a cliente pagou,
  menos o que foi devolvido e o que ainda está de saldo.
- **SC-003**: O Superadmin responde "quanto devemos em crédito?" abrindo uma tela.

## Fora de escopo

- Calcular o valor novo pela tabela de preços: é a feature 373 (planejada). Aqui o valor é informado.
- Tirar personagem ou mexer em cachê: continua no elenco e no "Editar".
- Transferir crédito para outra pessoa.
- Crédito da loja virtual.

## Docs a atualizar

`docs/01` §4.3 e schema, `docs/02`, `docs/03`, `docs/regras-de-negocio/financeiro.md` e
`agenda-e-eventos.md`; nota em `docs/decisoes/` sobre como o crédito entra na venda nova.

Lidos antes desta spec: `cancel_ops.py`, `cobranca_ops.py` e trechos de `comercial_ops.py`; menções a
cancelamento na nota do financeiro; decisão de 2026-12-18 (imagem no navegador); spec da 373. A leitura
completa das notas de domínio e das decisões fica para o plano.

## Premissas

- O preço da redução é combinado por quem vende; o sistema não sugere.
- Cachê de artista dispensado em cima da hora é decisão do dono, fora do cálculo do crédito.
