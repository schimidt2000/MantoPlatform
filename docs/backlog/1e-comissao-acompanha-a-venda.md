# Comissão acompanha a venda depois do repasse — plano e dúvidas

> **Onda** 1e (item próprio, logo depois da 1b — nasceu da resposta à 1b-Q12) · **Nível** 1
> (constituição VI: regra nova de comissão em toda venda, migration, endpoint novo, e três
> domínios — comissões, as portas da agenda por onde a venda muda e as Configurações — mais os
> gêmeos Jinja do financeiro) · **Tamanho** M–G (~63 tarefas, 57–68 — *13/10, sétima rodada*: igual;
a Q9 = A não cria ramo aqui e tira o +1 a 2 da 2b; *13/10, sexta rodada*: a
> Q8 = B soma +1, o bloco "Saldos em aberto" que deixa o saldo de quem saiu fácil de achar; a Q7 =
> B não soma aqui na ordem A — a linha do vendedor no EducaManto é da 2b, que sobe depois e faz a
> separação por beneficiário, +3 a 5 lá; *quinta rodada*: eram ~54; entram os descontos e o saldo
> negativo à vista na tela de Comissões, com o motivo e o saldo que passa ao repasse seguinte
> (1b-Q16, 2b-Q10), +8; ~55 se a trava do lote subir antes como hotfix à parte, o recomendado —
> liberado pela Q5; ver seção 10) · **Migration** sim, aditiva
> (duas tabelas novas — o marco de cada evento com comissão paga e o histórico da taxa padrão — e
> colunas novas em `commission_payments` para o registro do pagamento e o motivo do desconto, com
> preenchimento das linhas que já existem — seção 4) · **Decisões que governam** 1b-Q12 = B e
> 1b-Q13 (13/10), 1e-Q1 (a EducaManto fica fora, para ser repensada) e 1e-Q2 (taxa da data de
> venda) (13/10, quarta rodada), o pedido de 13/10 (seção 1), 1e-Q4 = A (o vendedor vê a conta de
> hoje), 1e-Q5 = A, lida (desfazer só para o pago por engano, com motivo; "só o Superadmin" é a
> leitura da recomendada — o dono não disse quem), 1e-Q6 (a
> comissão EducaManto vale pela data de realização), 1b-Q16 = A e 2b-Q10 = C (o desconto vira
> saldo negativo numa comissão futura, auditável na tela de Comissões) (13/10, quinta rodada),
> 1e-Q7 = B (no EducaManto a comissão do vendedor é o acréscimo da calculadora, zero sem ele —
> regra que o dono "vai decidir em breve") e 1e-Q8 = B (o saldo de quem não tem mais comissão fica
> em aberto, sem baixa, anotado para a negociação de saída) (13/10, sexta rodada),
> 1b-Q7 e 3a-Q3 (o passado fica quieto), 1b-Q3, D14 (a régua do próximo repasse), *(13/10,
> sétima rodada)* 1e-Q9 = A (a comissão do vendedor no EducaManto, depois de paga, não muda mais
> até o repensar — contra a recomendada B) e, da 2b, a 2b-Q11 = A (a comissão do vendedor sai da
> base dos 5% do responsável) e a 2b-Q13 (o fornecedor dos técnicos é vaga paga, o Gasto Extra
> fica fora dos 5%) · **Abertas** ~~nenhuma (Q7 e Q8 respondidas na sexta rodada)~~ ~~**Q9**
> _(conferência da sexta rodada: [...] recomendada B, paga a diferença; +1 a 2 na 2b, não
> aqui)_~~ **nenhuma** _(sétima rodada: Q9 = A; o +1 a 2 da B não nasce na 2b; aqui, 0)_ ·
> **Estado** planejado · **Base** `main` em `f6ad283`
> (01/10/2026) · **Escrito em** 13/10/2026 · **Conferido** ver seção 11

O dono ganha a comissão que **acompanha a venda para cima** depois do repasse: daqui para frente,
quando a venda de um evento que continua de pé sobe depois de a comissão ter sido paga (valor
corrigido, orçamento aplicado de novo, BV que diminui, desconto que cai), a diferença entra
sozinha no próximo repasse do vendedor, numa linha "Diferença de venda" à vista na Planilha; se a
venda desce, ninguém devolve nada (o cancelamento continua com a regra da 1b). O passado fica
quieto: a diferença que já existe no dia da entrega (R$ 77,00 em 3 eventos no espelho) não é
paga. A data de venda continua sendo a data da comissão (1b-Q13). *(13/10, quarta rodada)* A
**taxa** nunca gera diferença, e cada evento usa a taxa que valia **na data de venda** dele: mudar
a padrão nas Configurações só vale para as vendas dali em diante — inclusive as comissões ainda não
pagas de vendas antigas, que hoje pulam para a taxa nova e deixam de pular (1e-Q2). A comissão
EducaManto fica **fora** do acerto deste item até ser repensada (1e-Q1). E o dono pediu que o **valor pago
fique gravado e travado**, com a tela de Comissões e a Planilha mostrando claramente o que já foi
pago e o que falta: o caso que ele descreve — "a gente paga, marca como pago [...] e depois ele
volta para o banco o valor total, sendo que parte já foi paga" — **acontece hoje**, pelo botão de
estado do item de comissão da Planilha, que regrava as linhas já pagas do ciclo inteiro (seção 2,
primeiro achado; hoje há um item assim no espelho, o de maio). Na tela de Comissões, por evento,
o vendedor (nos dele) e o Superadmin veem **Pago**, **No banco** (quando houver) e **A pagar** e,
*(13/10, quinta rodada)* também a **conta de hoje**, com o motivo quando ela difere — o vendedor
acompanha o acumulado em tempo real (1e-Q4 = A). Desfazer um pagamento existe só para corrigir o
pago marcado por engano: só o Superadmin, com motivo obrigatório, registrado (1e-Q5 = A, lida —
"só o Superadmin" é leitura da recomendada; a resposta não diz quem desfaz). A tela de
Comissões passa a mostrar, por vendedor, os **descontos** — a comissão paga que deixou de ser
devida no cancelamento, na troca de vendedor do cancelado, na troca de tipo e na correção da taxa
—, com o evento e o motivo, e o **saldo negativo** que passa ao repasse seguinte quando o desconto
é maior que o repasse do mês (1b-Q16, 2b-Q10 = C: "saldo negativo em uma comissão futura"). E na
**EducaManto** a data que manda é a da **realização**: a comissão do evento entra no repasse do dia
5 do mês seguinte ao evento (1e-Q6) — o que o sistema já faz com a do responsável. *(13/10,
sexta rodada)* A do **vendedor** no evento EducaManto é o **acréscimo** que ele põe na calculadora
(zero se não puser; 1e-Q7 = B, com a 2b-Q4: "esse acréscimo do vendedor é a comissão do
vendedor"): a **2b** a leva ao evento como uma segunda linha de comissão; este item a mostra na tela
de Comissões como toda linha, pela data de realização; ~~e a deixa **fora** do acerto, como toda a
comissão EducaManto até o repensar (premissa 27)~~ ~~*(conferência da sexta rodada)* se a subida
dela depois de paga é paga no próximo repasse é a **Q9**, aberta (recomendada: sim, como em toda
venda; a do responsável fica fora, 1e-Q1)~~ *(13/10, sétima rodada — Q9 = A)* e, como a do
responsável, a deixa **fora** do acerto até o repensar: antes de paga ela acompanha a venda na
proporção (2b-Q12 = B); depois de paga, não muda mais. *(Sétima rodada, da 2b)* Os 5% do
responsável passam a ser sobre venda − BV − cachês − **comissão do vendedor** (2b-Q11 = A) — a 2b
muda a conta; aqui a conta de hoje a lê pela função única (premissa 29) —, e o fornecedor dos
técnicos entra como vaga paga, com o cachê dentro dos cachês (2b-Q13; o Gasto Extra segue fora
dos 5%). O **saldo negativo** de quem não tem mais comissão
a receber fica em aberto, sem baixa pelo sistema, num bloco "Saldos em aberto" fácil de achar para a
negociação de saída (1e-Q8 = B). ~~Nenhuma aberta.~~ ~~Uma aberta, a Q9 (conferência da sexta
rodada).~~ Nenhuma aberta (sétima rodada). *(Conferência 13/10)* A revisão achou uma falha
que já está em produção e não depende deste item: a tela nova deixa a Comercial mudar a taxa de
comissão e o vendedor de qualquer evento (no Jinja, só o Superadmin muda a taxa), e a comissão
ainda não paga acompanha — vai como hotfix à parte (seção 9). *(Conferência da quarta rodada,
13/10)* **Recomendado também como hotfix à parte, antes deste item: a "trava do lote"** — a
metade sem migration do pedido do dono (os botões da Planilha deixam de tocar no que já foi pago e
o item misto sai partido em pago × a pagar), porque o defeito que ele descreveu já acontece em
produção e não depende da 1b; o registro do valor pago, a tela de Comissões por evento e o
desfazer com motivo ficam aqui (seção 9). *(13/10, quinta rodada)* Com a Q5 respondida, o hotfix
**está liberado**: tirar uma linha de "pago" passa a ser só do Superadmin, pedindo o motivo e
gravando-o na auditoria (sem coluna nova).

## 1. O pedido

**Pedido novo do dono, 13/10/2026 (quarta rodada), dito junto das respostas — vale como pedido, não
como pergunta:**

> "Uma coisa que eu gostaria de adicionar é o seguinte: quando uma comissão é paga, eu gostaria que
> tirasse um snapshot desse valor pago para entender o que já foi pago e o que não foi pago. Isso
> porque o que pode acontecer é o seguinte: a gente paga, marca como pago, ele muda e depois ele volta
> para o banco o valor total, sendo que parte já foi paga. Isso precisa estar bem explícito na tela de
> comissões, onde o vendedor pode checar e o superadmin, obviamente, mas também seria interessante esse
> mecanismo de travar quando pago."

E, na 1e-Q2, a regra da taxa pela data de venda: "um evento com data de venda 12/10 deve usar a
comissão configurada no dia 12/10. Se a comissão muda dia 13/10, os eventos a partir desse dia usam
essa taxa." E, na 1e-Q1 (a EducaManto): "Precisamos repensar sobre essa comissão no lucro."

*(13/10, quinta rodada)* As respostas que completam o pedido (seção 7 deste plano; 1b-Q16 no
plano 1b; 2b-Q10 no plano 2b):

> **1e-Q4** — "Sim, ele vê a conta de hoje. Vai acompanhando todo o acumulado em real time, aí ele
> pode checar se está tudo certo."
>
> **1e-Q5** — "Pode virar não paga novamente, mas historicamente ela só pode ser marcada como paga
> e voltar para não pago caso tenha sido marcada como paga sem querer."
>
> **1e-Q6** — "A comissão do EducaManto precisa ser diferente. Exemplo: se um evento EducaManto
> foi realizado dia 1/10, a comissão desse evento (tanto do vendedor quanto do [responsável
> EducaManto]) deverá ser paga no dia 5 do mês seguinte."
>
> **1b-Q16** — "Deve gerar um saldo negativo em uma comissão futura desse vendedor. Por isso é
> importante ser tudo bem auditado pela tela das comissões."
>
> **2b-Q10** — "Você diz isso por conta do EducaManto? No caso, sim então." (lido como a C: quem
> passa a ter direito recebe no próximo repasse; o que foi pago ao outro é descontado numa
> comissão futura dele)

*(13/10, sexta rodada)* As duas que faltavam (seção 7) e a irmã da 2b:

> **1e-Q7** — "O EducaManto funciona um pouco diferente. O vendedor, por padrão, não tem
> comissão. A comissão dele é só o que ele coloca a mais na hora da venda, na calculadora — aquele
> valor a mais. Se é vendido com zero de comissão ali, ele vai receber zero, e aí só quem vai
> receber é o [responsável EducaManto], que sempre recebe esses 5% do lucro. Mas isso a gente falou
> que vai decidir em breve ainda."
>
> **1e-Q8** — "Por enquanto nada. Mas precisa ficar anotado para negociação de quando a pessoa
> estiver saindo da empresa, por exemplo."
>
> **2b-Q4** — "Esse acréscimo do vendedor é a comissão do vendedor." (lido: o acréscimo não é BV;
> entra no evento como comissão do vendedor, paga pela data de realização)

*(13/10, sétima rodada)* A que faltava daqui (seção 7) e as três da 2b que encostam na comissão:

> **1e-Q9** — "A" (até o repensar, depois de paga, a comissão do vendedor no EducaManto não muda
> mais — nem com a venda que sobe, nem com o acréscimo corrigido para mais; sem "Diferença de
> venda" para ela; contra a recomendada B)
>
> **2b-Q11** — "A" (a comissão do vendedor sai da base: os 5% do responsável EducaManto são sobre
> venda − BV − cachês − comissão do vendedor)
>
> **2b-Q12** — "b" (a comissão do vendedor em reais acompanha a venda na mesma proporção, nos
> dois sentidos, enquanto não foi paga)
>
> **2b-Q13** — "Nesse caso não, o pagamento vai para o [fornecedor dos técnicos], que é como se
> fosse uma pessoa escalada. Como já funciona nos shows normalmente. Então sim, isso diminui o
> lucro. Gastos extras não devem diminuir o lucro para a conta dos 5% do [responsável
> EducaManto]." (lido como a C: vaga paga, o cachê entra no custo e baixa os 5%; o Gasto Extra
> não entra na conta)

A resposta do dono que cria este item (plano 1b, seção 7, Q12, `1b-dinheiro-do-cancelamento.md`):

> **Q12** — Daqui para frente, quando a venda de um evento que continua de pé muda depois de a
> comissão ter sido paga, o sistema acerta a diferença no próximo repasse?
>
> | B | Acerta só para mais: se a venda sobe depois da comissão paga, a diferença entra no próximo
> repasse do vendedor, à vista na Planilha; se desce, ninguém devolve nada (o pago a mais fica,
> como o do passado). |
>
> **Resposta do dono:** B (o recomendado) — "sim" *(13/10/2026)*
>
> **Leitura:** daqui para frente o sistema acerta: se a venda sobe depois da comissão paga, a
> diferença entra no próximo repasse do vendedor, à vista na Planilha. Li o "sim" como a opção
> recomendada (B: só para mais, como item próprio logo depois desta entrega); se a intenção era
> também descontar quando a venda desce (C), é só dizer.

O que a recomendação aceita dizia sobre o item (mesma pergunta, "Recomendado"): "como **item
próprio**, logo depois desta entrega. [...] Item próprio porque é regra de toda venda, não do
cancelamento: passa por todas as portas por onde a comissão muda (aba Comercial, orçamento
aplicado, BV da 3a, desconto da 3b) e precisa ser conferida em todas; e aproveita a peça que esta
entrega constrói (o acerto que cai no próximo repasse aberto), por isso vem depois dela." E, no
"Por que importa": "esta pergunta é sobre o evento que **continua de pé** e muda: valor da venda,
taxa, BV (a 3a faz o BV acompanhar o valor final) e, na EducaManto, o cachê, que entra na conta
dela"; "Em qualquer opção que acerta, só conta mudança feita **depois** da entrega: a diferença
que já existe hoje fica quieta"; "Nas que acertam, a diferença vai para quem recebeu a comissão;
trocar o vendedor depois do repasse não move comissão de um para outro."

A segunda resposta de 13/10 que governa a data (plano 1b, Q13):

> **Resposta do dono:** parcial — "A data importante para a comissão segue sendo a data de venda,
> não a data de realização do evento." *(13/10/2026)*

Bloco "Terceira rodada de 13/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:156-160`):

> - **Comissão** — daqui para frente, venda que sobe depois da comissão paga gera a diferença no
>   próximo repasse (1b-Q12 = B, item próprio depois da 1b); "a data importante para a comissão
>   segue sendo a data de venda, não a data de realização do evento" (1b-Q13).

As respostas anteriores que cercam o item (não reabrir):

> **1b-Q3** — "Vamos deixar tudo de comissão que foi pago errado no passado para trás e trabalhar
> daqui para frente. A não ser que deveria ter pago mais e paguei de menos." *(06/10/2026)*
>
> **1b-Q7** — "Como é pouco valor, podemos deixar esse passado quieto e pensar em como será daqui
> pra frente." *(06/10/2026, segunda rodada)*
>
> **3a-Q3** — "Deixa como está os do passado. Fazemos diferente daqui pra frente." *(06/10/2026)*
>
> | D14 | Comissão sobre o retido | **Sim.** Mesmo % do vendedor sobre (pago − devolvido). Ex.:
> venda R$ 2.000 a 5%, sinal R$ 1.000, devolvidos R$ 600 → retido R$ 400, comissão R$ 20; se os
> R$ 100 cheios já foram pagos, o próximo repasse desconta R$ 80. [...] |

*A triagem acrescenta:* o item não tem nota do Keep — nasceu de uma pergunta do plano 1b. O nome
"1e" segue a ordem do `ENCAVALAMENTO.md` (a 1b-Q12 como item próprio ocupa "uma noite possível,
entre a 4 e a 5", restrição 23: 1b antes deste item). O cancelamento e o corte de um dia
continuam na 1b, que já acerta para mais **e para menos** (D14, 1b-Q1 = C); este item é o evento
**vivo**, e só para mais. A irmã é a **2b-Q10** (o tipo do evento muda depois da comissão paga e a
comissão muda de **pessoa**), aberta no plano 2b.

## 2. O que existe hoje

Conferido na `main` em `f6ad283` (13/10/2026). A comissão mora em
`app/financeiro/comissoes_ops.py` (não existe `app/comissoes/`).

**Primeiro achado (13/10, quarta rodada): o caso que o dono descreve acontece hoje.** "A gente
paga, marca como pago, ele muda e depois ele volta para o banco o valor total, sendo que parte já
foi paga" — são três peças do código, todas vivas na tela nova e no Jinja:

1. **O item de comissão da Planilha mistura o pago com o não pago e mostra o total.** A Planilha
   monta **um** item por vendedor e ciclo, somando **todas** as linhas vivas, pagas inclusive
   (`_build_commission_items`, `app/financeiro/routes.py:919-935`); basta **uma** linha não paga
   no ciclo para o item inteiro virar "Não pago" (`:939-944`), com o valor do ciclo todo
   (`"amount": total`, `:955`). Uma linha entra num ciclo já pago quando nasce depois do repasse com
   a data de venda dele: o estorno da exclusão, que copia a data da venda (`cancel_ops.py:161-172`);
   a comissão criada ao agrupar (o 288); a venda lançada agora com data do mês anterior; a data de
   venda corrigida para trás. **No espelho, hoje:** o item "Comissões 05/2026" do vendedor
   principal aparece como **Não pago, R$ 2.133,88** — R$ 1.996,38 são 20 linhas pagas em 08/06 e só
   R$ 137,50 (a linha do 288, criada em 01/07) estão a pagar (seção 3).
2. **O botão de estado do item regrava o ciclo inteiro, pagas inclusive.** Marcar o item como
   "Pago", "No banco" ou "Não pago" chama `liquidar_periodo` (`comissoes_ops.py:219-251`), que pega
   **toda** linha do vendedor no ciclo nos três estados — `a_pagar`, `no_banco` **e `pago`**
   (`:244`) — e lhes dá o estado novo (`:246-247`), recarimbando a data de pagamento (`:250`). Então
   "No banco" num item misto devolve ao banco, com a data apagada, o valor total, inclusive o que já
   tinha sido pago; "Pago" recarimba a data das que já estavam pagas; "Não pago" devolve as pagas a
   `a_pagar`. Portas: API `financeiro_write.py:76-97` (estado do item) e `:198-221` (ação em
   massa, `:319-320`); Jinja `routes.py:1120-1138` e `:1300-1320`. O "Pagar Mês" da tela de
   Comissões não tem o defeito: só toca linha `a_pagar` (`pay_seller_month`, `:520-528`). **No
   espelho, já aconteceu duas vezes** (a auditoria, seção 3): julho pago em 05/08 com 37 linhas e
   marcado "pago" de novo em 10/08 com 38; agosto pago em 09/09 com 43 e de novo em 23/09 com 44 —
   a linha a mais era um estorno, e as outras 80 ficaram com a data do segundo clique (o "Pago em"
   da tela de Comissões mostra 10/08 e 23/09, não 05/08 e 09/09). Se no segundo clique alguém pagou
   o total do item, só o financeiro sabe.
3. **A linha paga que volta a `a_pagar` perde o valor pago.** Depois do "Não pago" do item (acima)
   ou do "Alterar status" do Jinja (`set_commission_status`, `routes.py:1549-1568`, que leva `pago`
   a `a_pagar` ou a `cancelado`, e `cancelado` de volta a `a_pagar`, sem conferir nada), a próxima
   abertura da Planilha ou de Comissões ressincroniza a linha (`_resync_pending_commissions`,
   `comissoes_ops.py:879-901`) e o ramo da linha a pagar a reescreve com a conta de hoje — valor,
   data de venda e **beneficiário** (`:853-864`). Nada guarda o que foi pago: `CommissionPayment`
   tem só `amount`, `status` e `paid_at` (`app/models.py:946-986`), e a auditoria do lote grava a
   quantidade de linhas, não os valores (`financeiro_write.py:89-95`). Na auditoria do espelho o
   "Não pago" foi usado oito vezes, sempre pelo Superadmin — duas delas como desfazer de um clique
   (07/07, nove segundos depois de "pago"; 29/07, oito segundos depois de "No banco"), as outras
   sobre ciclo ainda não pago (seção 3). *(Conferência da quarta rodada, 13/10: dizia "usado duas
   vezes", contra as oito da seção 3 e da Q5.)*

Fora isso, a linha paga não muda: o sincronismo só reescreve `a_pagar` (`:853`, "Se já está pago,
não alteramos o registro histórico", `:865`), e a `no_banco` também fica parada. Ou seja, o valor
pago **já** é fixo enquanto a linha está paga; o que falta é (a) que os botões do lote não toquem
nela, (b) que o item da Planilha separe o pago do que falta, (c) que voltar uma paga a "a pagar"
seja um ato explícito, de quem pode, sem apagar o que foi pago, e (d) que o valor pago fique
gravado à parte (o pedido, seção 4). A tela de Comissões ainda **esconde** a linha `no_banco`
(`_month_scoped_query` filtra `a_pagar` e `pago`, `comissoes_ops.py:300`) — a 1b já a põe na tela
(plano 1b, seção 4).

**A taxa padrão é lida na hora, não na data de venda** (1e-Q2). `_get_commission_rate`
(`comissoes_ops.py:590-596`) devolve a taxa do evento ou a padrão de **hoje** das Configurações;
o resync das telas existe justamente para a comissão a pagar acompanhar a taxa nova ("Evita
divergência quando a taxa muda depois de a comissão ter sido registrada", `:880-884`). Há duas
cópias que leem a padrão por conta própria, sem passar por ela: o card financeiro do evento na
tela nova (`_compute_kpi`, `app/api/agenda_read.py:356-367`, com reserva de **2**, não 2,5) e o
gêmeo Jinja (`calendar/routes.py:1721-1723`). A padrão se grava sem histórico
(`config_ops.py:33-36`, só o valor; `models.py:865`), como a da EducaManto (`config_ops.py:43-48`).

**Como a comissão nasce e se mantém**

- `_sync_commission_payment` (`comissoes_ops.py:804-878`) cria ou atualiza a linha do evento. O
  valor vem de `_event_commission` (`:656-686`): comissão comum = taxa × (venda − BV) (`:679-681`);
  EducaManto = taxa EducaManto × (venda − BV − cachês) (`:669-677`, cachês do grupo quando
  principal). A taxa é a do evento ou, vazia, a padrão das Configurações (`_get_commission_rate`,
  `:590-596`; `models.py:279`, "null = usa SiteSetting.default_commission_rate"); o beneficiário,
  o vendedor do evento ou o responsável EducaManto (`_commission_beneficiary`, `:643-653`).
  *(13/10, sétima rodada — conferido para a 2b-Q11 e a 2b-Q13.)* Os "cachês" da EducaManto são
  `_event_cost` (`:599-612`): o `cache_value` de toda vaga com artista, menos a vaga "Técnico de
  Som (Presença)" (`e_vaga_de_presenca`, `app/calendar/casting_ops.py:39-58`), que nunca tem
  cachê; no SHOW a vaga paga do som é a "Técnico de Som" (`SOUND_TECH_CHARACTER`,
  `calendar/routes.py:76`), já com o técnico padrão, e o cachê dela entra no custo. O **Gasto
  Extra** não entra em lugar nenhum da conta (`comissoes_ops.py` não o lê) — o que o dono
  confirmou (2b-Q13). A **comissão do vendedor** também não entra hoje: ela não existe no
  EducaManto (abaixo); a 2b a cria e a tira da base (2b-Q11 = A).
- Linha **a pagar** é reescrita a cada sincronização — valor, data da venda, título, beneficiário e
  ciclo (`:852-864`). Linha **paga**: "Se já está pago, não alteramos o registro histórico"
  (`:865`). O `if` de dentro não tem `else` (o `else` de `:866` é o da linha nova): venda que
  sobe depois do repasse nunca gera nada; a que desce também não.
  É a origem dos R$ 77,00 (seção 3).
- `_comissao_existente` (`:776-801`) pega a linha viva **mais recente** do evento (fora as
  canceladas). Uma segunda linha `a_pagar` ligada ao evento (um acerto) seria tomada por "a
  comissão do evento" na gravação seguinte e reescrita com a comissão cheia — a 1b já registra o
  cuidado e passa a ignorar linha com `original_id` (plano 1b, seção 4, "o ajuste em evento
  vivo").
- `_resync_pending_commissions` (`:879-901`) roda a cada abertura da tela de Comissões e da
  Planilha (`app/api/financeiro_read.py:566`, `:670`; Jinja `app/financeiro/routes.py:1010`,
  `:1483`), mas percorre só eventos com linha `a_pagar` não negativa (`:885-893`): **evento com a
  comissão já paga nunca é ressincronizado** pelas telas — só por uma gravação no próprio evento.
- Precedente que a resposta à 1b-Q13 confirma: a regra da 299 "valor que chegou depois"
  (`_valor_chegou_depois`, `:689-710`; `_ciclo_da_comissao_comum`, `:755-773`) faz a comissão que
  nasce tarde entrar "no ciclo do mês em que o valor foi posto, nunca num mês já fechado. A data
  da venda não muda" — `payable_from` = hoje, com marca nas notas (`_com_marca_do_ciclo`,
  `:732-738`).
- `CommissionPayment` (`app/models.py:946-986`) não guarda a taxa nem a base usadas: só valor,
  datas, estado, nota e `original_id` (o estorno, "linha nova com amount negativo e
  status='a_pagar', referenciando o registro original", `:955-956`). Depois de paga, não há como
  saber de que venda e de que taxa ela saiu.

**Repasse e Planilha**

- O ciclo é `coalesce(payable_from, sale_date, date(created_at))` (`ciclo_de_pagamento_expr`,
  `:188-216`) e liquida pelo mesmo eixo (`liquidar_periodo`, `:219-251`).
- A Planilha monta **um item por vendedor e ciclo**, somando as linhas (`_build_commission_items`,
  `app/financeiro/routes.py:904-961`; a API chama a mesma função, `financeiro_read.py:720`): uma
  diferença lançada hoje entraria **somada** ao "Comissões MM/AAAA" do vendedor, sem aparecer
  como linha. A chave `linhas` (tipo, evento, valor, ciclo; `commission_lines` na API) que torna o
  ajuste visível é da 1b (plano 1b, seção 4, "Gêmeos Jinja do financeiro").
- A tela de Comissões recorta por `sale_date` (`_month_scoped_query`, `:296-316`) e o "resgate"
  do mês corrente só pega linha **negativa** (`_pending_reversals_query`, `:324-340`): um ajuste
  positivo com a data de venda antiga cairia num mês já pago da tela de Comissões (o mesmo
  problema que a 1b resolve para os seus ajustes com `sale_date = payable_from =` primeiro repasse
  aberto — plano 1b, seção 4, "Ciclo da linha nova").
- *(13/10, quinta rodada — o desconto maior que o repasse.)* O item de comissão da Planilha é a
  soma das linhas do vendedor no ciclo, negativas inclusive (`routes.py:933-935`); soma zero some
  (`:936-937`; a 1b muda para "item com linhas de valor não some"), e soma **negativa** vira um item
  de valor negativo, "Não pago", com o seletor de estado como qualquer outro (`:939-944`, `:955`):
  nada leva o que sobrou do desconto ao ciclo seguinte, e marcar esse item "Pago" fecha o ciclo com
  o desconto "pago". Hoje não há caso (as duas linhas negativas vivas, os estornos 151 e 211, foram
  pagas dentro de ciclos positivos — seção 3). Com a 1b, o desconto (ajuste negativo do
  cancelamento, do corte de um dia, da troca de vendedor do cancelado) nasce no primeiro repasse
  aberto do vendedor — e "vendedor antigo sem repasse futuro: o desconto fica a pagar, à vista na
  Planilha" é dívida registrada lá (plano 1b, seção 4). O **motivo** do desconto não fica em campo
  nenhum: `CommissionPayment` não tem tipo nem causa (`models.py:946-986`), e a 1b o escreve como
  prefixo na nota (`tipo_da_linha` lê ajuste × estorno, não a causa).

**EducaManto — quem recebe e quando (1e-Q6, conferido em 13/10, quinta rodada)**

- **Uma linha por evento, de uma pessoa só.** Com responsável EducaManto configurado, o beneficiário
  da comissão do evento EducaManto é o **responsável**, no lugar do vendedor
  (`_commission_beneficiary`, `comissoes_ops.py:643-653`), e a conta é a taxa EducaManto sobre o
  lucro (`_event_commission`, `:669-677`). **O vendedor do evento EducaManto não recebe comissão
  nenhuma pelo sistema hoje**: não há segunda linha, e `_comissao_existente` (`:776-801`) pressupõe
  uma comissão por evento. No espelho, o show de 03/10 (venda de 28/09, com vendedor posto no
  evento) tem R$ 2.165,00 a pagar ao responsável e nada ao vendedor; o de 07/10 não tem vendedor.
- **O ciclo já é o da realização.** A linha EducaManto grava `payable_from` = dia do evento
  (`:841-846`, feature 109), e o ciclo é `coalesce(payable_from, …)` (`:188-216`); a Planilha do
  mês X mostra no dia 5 o ciclo de X−1 (`routes.py:1054-1058`; API `financeiro_read.py:716-720`).
  Então o evento EducaManto de 01/10 já entra no repasse de 05/11 — o exemplo do dono, para o
  responsável, é a regra de hoje. A linha a pagar acompanha a data do evento (remarcado o show, o
  ciclo vai junto, `:858`). A comissão **comum** é pela data de venda (1b-Q13).
- **A "comissão do vendedor" que existe no EducaManto é outra coisa**: o "acréscimo" da calculadora
  EducaManto ("Comissão do vendedor em R$", `app/educamanto/pricing_ops.py:396`), somado ao preço
  antes da nota e capado (`:431-433`). Ele não chega ao evento nem a linha de comissão nenhuma
  ~~(plano 2b, seção 7, Q4, aberta: entra no evento como BV, se divide entre BV e comissão de quem
  vendeu, ou fica de fora)~~. *(13/10, sexta rodada)* Respondido: é **a** comissão do vendedor no
  EducaManto (1e-Q7 = B; 2b-Q4: "esse acréscimo do vendedor é a comissão do vendedor"), e a 2b
  passa a levá-lo ao evento como uma linha de comissão do vendedor (seção 4, parte 5).

**As portas por onde a venda (ou a base da comissão) muda**

| Porta | Onde | Sincroniza a comissão? |
|---|---|---|
| Edição completa do evento (`PATCH /api/events/<id>`) | `agenda_write.py:973`, sincronização injetada `:1019-1028`; `event_ops.py:951-962` ("INCONDICIONAL") | sim |
| Aba Comercial (`PATCH /api/events/<id>/comercial`) — venda, nota, cortesia, vendedor, **taxa**, data da venda | `agenda_write.py:1109-1168`; `update_event_comercial`, `event_ops.py:1087-1152` (sincroniza em `:1141-1143`) | sim |
| Orçamento aplicado ao evento (273, `PATCH /api/events/<id>/orcamento`) | `agenda_write.py:1229-1335`; `orcamento_evento_ops.py:403-408` (só quando aplica valores) | sim, quando aplica valores |
| Acréscimos e BV (`PUT /api/events/<id>/acrescimos`) | `agenda_write.py:1465-1502`: `substituir_acrescimos` e commit, **sem** sincronizar; a tela salva por conta própria (`ColecoesComerciaisPanel.tsx:157`) | **não** — o BV que diminui não mexe na comissão até outra gravação; a `a_pagar` só se corrige no resync das telas (`useSetAcrescimos`, `lib/eventOps.ts:313`) |
| Agrupar dias (`POST /api/events/<id>/grupo`) | `agenda_write.py:2226-2289`; `group_ops.py:180-183` sincroniza só os satélites (venda zerada) | só satélites (venda desce) |
| Gêmeo Jinja da aba Comercial | `_handle_update_comercial`, `calendar/routes.py:811-957` (sincroniza `:955-956`) | sim |
| Gêmeo Jinja do agrupar e criação de evento | `calendar/routes.py:1483-1518`; `_create_event_core`, `:3688-3776` | sim (criação não tem linha paga) |
| Elenco e cachês (casting) — base da EducaManto (*sétima rodada*: inclusive o cachê da vaga paga do fornecedor dos técnicos, 2b-Q13; a comissão do vendedor entra nela pela 2b, 2b-Q11 = A) | nenhuma chamada a `_sync_commission_payment` fora das acima (`grep` no `app/`) | **não** |
| Taxa padrão nas Configurações | `app/admin/config_ops.py:33-36` | **não** (vale na próxima sincronização de cada evento) |

- **Falha em produção, hoje (conferida em 13/10): a taxa do evento na tela nova é aberta à
  Comercial.** O `PATCH …/comercial` aceita `commission_rate` de qualquer usuário que passe em
  `_can_create_event()` (Comercial ou Superadmin, `agenda_write.py:99-103`, `:1123`, `:1144`),
  **sem conferir de quem é o evento**, e `update_event_comercial` grava o que vier
  (`event_ops.py:1136`); o campo "Taxa de comissão (%)" da aba Comercial é livre
  (`ComercialSection.tsx:293-307`) para quem tem `can_edit_core` (Comercial ou Superadmin,
  `agenda_read.py:199`). O gêmeo Jinja só deixa o Superadmin alterar ("Taxa de comissão por
  evento: só o super admin altera (travada para os demais)", `calendar/routes.py:940-946`) — o
  comentário é verdade no Jinja; é o React que quebrou a paridade (o campo existe na tela nova pelo
  menos desde a 216, 05/08). **Não é só risco deste item:** a linha **a pagar** acompanha a taxa a
  cada sincronização (`comissoes_ops.py:853-864`, e o resync das telas, `:879-884`), então hoje uma
  vendedora pode subir a comissão ainda não paga de qualquer evento, dela ou de outra. Nenhum
  rastro: o histórico grava só "Editou os valores comerciais" (`event_ops.py:1145-1151`), sem a
  taxa. No espelho, **0** eventos com taxa própria em 30/09 (seção 3) — sem sinal de uso, mas sem
  rastro não dá para afirmar que nunca foi usado; recontar em produção. O **vendedor** tem a mesma quebra: no Jinja a Comercial só preenche o
  vendedor vazio e só Financeiro e Superadmin o trocam (`calendar/routes.py:934-939`); no React a
  Comercial troca à vontade (`agenda_write.py:1142`, `event_ops.py:1127`; na edição completa,
  `event_ops.py:863`), e a linha a pagar vai junto para o novo beneficiário
  (`comissoes_ops.py:857`). A correção
  é um hotfix à parte (paridade com o Jinja, seção 9), não este item. *(13/10, quarta rodada: a
  frase seguia "com a Q2 = A ou B, a taxa passaria a mexer também na comissão paga" — a Q2 saiu C:
  a taxa nunca gera diferença; o campo aberto continua mexendo só na a pagar.)*
- **Só a aba Comercial e o gêmeo Jinja gravam a taxa do evento** (`event_ops.py:1136`,
  `calendar/routes.py:944`); a edição completa não (`_gravar_venda_da_edicao`,
  `event_ops.py:846-874`). A padrão só se muda em Configurações, e só o Superadmin
  (`admin_config_write.py:74-88`, `config_ops.py:33-36`).
- **O que já acompanha sozinho.** A DRE não lê as linhas de comissão: o custo de comissão é a
  conta do evento (`_event_commission`, `financeiro/routes.py:230`), então já mostra o devido de
  hoje — a diferença não muda a DRE. O card "Comissão" do evento soma as linhas vivas
  (`comissao_exibida_do_evento`, `comissoes_ops.py:288-291`): mostrará paga + diferença.
- **A tela de Comissões mostra a coluna "Data da venda" com o `sale_date` da linha**
  (`ComissoesPage.tsx:254`, `:265`, `:438`, `:457`), e a entrada da API não leva a nota
  (`CommissionEntry`, `comissoes_ops.py:46-60`; `_to_entry`, `:343-355`). Uma linha com
  `sale_date` = data do repasse apareceria ali como se fosse a data da venda.
- As portas futuras que a recomendação da 1b-Q12 cita — o BV da 3a que acompanha o valor final
  (plano 3a, B10) e o desconto da 3b — passam pela aba Comercial e pelo orçamento aplicado (planos
  3a e 3b, seção 4); este item as alcança pela sincronização, não por código nelas.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Tudo por `docs/backlog/ferramentas/sql_ro.py` (transação READ ONLY; último `event_logs` em 30/09).
Os números decidem três coisas: o caso é raro mas vivo (4 mudanças de valor depois do repasse em
quatro meses), o marco do deploy é necessário (há diferença no passado que tem de ficar quieta), e
a taxa padrão é a de **todos** os eventos com comissão paga (Q2).

| O quê | Resultado | Consulta |
|---|---|---|
| Eventos vivos com comissão paga (ou no banco), valor > 0 | **138** (pagamentos de 08/06 a 23/09) | `SELECT count(DISTINCT c.event_id) FROM commission_payments c JOIN calendar_events e ON e.id=c.event_id WHERE c.status IN ('pago','no_banco') AND c.amount>0 AND e.cancelled_at IS NULL` |
| Eventos futuros (≥ 01/10) com venda que já têm a comissão paga | **32 de 82** (R$ 4.577,11 pagos) | `SELECT count(*) FILTER (WHERE EXISTS (SELECT 1 FROM commission_payments c WHERE c.event_id=e.id AND c.status IN ('pago','no_banco') AND c.amount>0)), count(*) FROM calendar_events e WHERE e.cancelled_at IS NULL AND e.start_at >= '2026-10-01' AND coalesce(e.sale_value,0) > 0 AND e.group_leader_id IS NULL` |
| Comissão paga ≠ conta de hoje (a recontagem da 1b, seção 3) | **4**: três pagaram **menos** — 270 (devido 96,10, pago 74,10), 294 (72,90 × 54,15) e 311 (226,25 × 190,00) = **R$ 77,00** — e um pagou **mais**, 405 (125,52 × 132,13, +R$ 6,61). Os quatro com taxa padrão, mesmo vendedor | a consulta "paga a menos" do plano 1b (seção 3), com a taxa de `site_settings` e `abs(esperado − pago) >= 0.01` |
| Gravações comerciais **depois** do pagamento da comissão | **14** eventos, **17** gravações ("Atualizou dados comerciais", "Editou os valores comerciais", "Reaplicou o orçamento"); **onze** delas em 01–02/07 (190, 197, 200, 260, 263, 270, 274, 278, 279, 287 e 292), regravações sem mudar o valor — a do 270 mudou só em 06/08 *(conferência 13/10: eram "dez")* | `WITH pg AS (SELECT event_id, min(paid_at) pag FROM commission_payments WHERE status IN ('pago','no_banco') AND event_id IS NOT NULL AND amount>0 GROUP BY 1) SELECT l.event_id, pg.pag, l.created_at::date, left(l.message,60) FROM pg JOIN event_logs l ON l.event_id=pg.event_id AND l.created_at::date > pg.pag AND (l.message LIKE 'Atualizou dados comerciais%' OR l.message LIKE 'Editou os valores comerciais%' OR l.message LIKE 'Reaplicou o or%')` |
| Das gravações acima, as que **mudaram o valor** | **4 eventos**: 270 (sobe; a última em 06/08), 294 (sobe em 22/07, três gravações no dia), 311 (sobe de R$ 7.600 para R$ 9.050 em 30/07) e 405 (desce, 19/08). Ou seja: em quatro meses de repasses, **3 subidas e 1 descida** | a lista acima cruzada com a linha "paga ≠ conta de hoje" |
| Eventos com taxa própria (`commission_rate` preenchida) | **0** em toda a base; a taxa padrão é **2,5%** e nunca mudou no `audit_logs` | `SELECT count(*) FROM calendar_events WHERE commission_rate IS NOT NULL`; `SELECT default_commission_rate FROM site_settings`; `audit_logs` por `detail ILIKE '%commission%rate%'` (0) |
| Eventos com comissão paga que usam a taxa **padrão** | **138 de 138** — mudar o padrão em Configurações muda o devido de todos | a primeira consulta com `count(DISTINCT …) FILTER (WHERE e.commission_rate IS NULL)` |
| Comissão EducaManto paga | **0** (as duas EducaManto estão a pagar: eventos de 03/10 — um principal de grupo — e 07/10, R$ 2.165,00 e R$ 600,00, plano 1b, seção 3). *(Conferência 13/10)* As duas entram no ciclo de outubro (`payable_from` = dia do evento) e devem estar **pagas** no repasse de 05/11, antes desta entrega: no deploy, a Q1 provavelmente já tem caso — recontar em produção. *(13/10, quarta rodada: a 1e-Q1 tirou a EducaManto deste item; o número fica como contexto do repensar)* | a primeira consulta com `upper(e.title) LIKE '(EDU%' OR e.event_type='EDUCAMANTO'` (o código só olha o título, `models.py:390-397`; o `event_type` não muda o número) |
| Vendedor do evento ≠ quem recebeu a comissão paga | **1**, e não é troca: o satélite 287, cuja venda e vendedor foram zerados ao agrupar (plano 1b, seção 3) | `… WHERE e.seller_id IS DISTINCT FROM c.seller_id` |
| Linha `a_pagar` com `original_id` (ajuste pendente) | **0** — a 1b é quem vai criá-las | `SELECT count(*) FROM commission_payments WHERE status='a_pagar' AND original_id IS NOT NULL` |
| *(Conferência 13/10)* Principal de grupo com comissão **a pagar** cujo satélite tem comissão **paga** | **1**: o principal 288 tem R$ 137,50 a pagar (venda de 29/05, linha criada em 01/07, no agrupamento) e o satélite 287 já recebeu R$ 137,50 em 08/06 pela mesma venda de R$ 5.500 — a mesma comissão duas vezes, parada no ciclo de maio. **Fora deste item** (é a linha a pagar, regra de hoje, não comissão paga que muda), mas é o desenho do risco do grupo (seção 4, "Grupo") e vai ao dono | `SELECT l.id, cl.amount, s.id, cs.amount FROM calendar_events s JOIN calendar_events l ON l.id=s.group_leader_id JOIN commission_payments cs ON cs.event_id=s.id AND cs.status IN ('pago','no_banco') AND cs.amount>0 JOIN commission_payments cl ON cl.event_id=l.id AND cl.status='a_pagar' WHERE l.cancelled_at IS NULL` |
| *(13/10, quarta rodada)* Itens de comissão da Planilha **mistos** hoje (pago e a pagar no mesmo vendedor e ciclo) | **1**: vendedor principal, ciclo 05/2026 — 20 linhas pagas em 08/06 (R$ 1.996,38) + 1 a pagar (R$ 137,50, o 288, criada em 01/07). O item aparece como **Não pago, R$ 2.133,88**; clicar "No banco" ou "Pago" nele regrava as 20 pagas | `SELECT seller_id, to_char(coalesce(payable_from, sale_date, date(created_at)),'YYYY-MM'), string_agg(DISTINCT status, ','), count(*), sum(amount), sum(amount) FILTER (WHERE status='a_pagar') FROM commission_payments WHERE status IN ('a_pagar','pago','no_banco') GROUP BY 1,2 HAVING count(DISTINCT status)>1` |
| *(13/10, quarta rodada)* Linhas que entraram num ciclo **depois** de ele ter sido pago | **3 vivas** (e uma cancelada): a 288 (maio, a pagar) e os estornos 151 (julho, −170,00) e 211 (agosto, −92,39), pagos no segundo clique | as datas do primeiro pagamento de cada ciclo pela auditoria (08/06, 07/07, 05/08, 09/09) contra `created_at` das linhas do ciclo |
| *(13/10, quarta rodada)* Cliques no estado do item de comissão da Planilha (`audit_logs`, `entity_type='commission'`) | **17**, todos do **Superadmin**: "pago" de novo em ciclo já pago **2** vezes (10/08, 38 linhas; 23/09, 44) — **80** linhas pagas ficaram com a data do segundo clique; "Não pago" **8** vezes, duas delas desfazendo, em segundos, um "pago" ou um "No banco" (07/07 e 29/07) e as outras sobre ciclo ainda não pago; "Pagar Mês" da tela de Comissões **0** | `SELECT id, created_at, actor_role, detail FROM audit_logs WHERE entity_type IN ('commission','commission_month') ORDER BY id` |
| *(13/10, quarta rodada)* Linhas `no_banco` hoje | **0** (todas viraram `pago`); 142 pagas (R$ 15.236,50), 72 a pagar, 20 canceladas | `SELECT status, count(*), sum(amount) FROM commission_payments GROUP BY 1` |
| *(13/10, quinta rodada)* Linhas negativas (descontos) e ciclos de soma negativa | **2** linhas negativas, as duas pagas e órfãs (os estornos de exclusão 151, julho, −R$ 170,00, e 211, agosto, −R$ 92,39), dentro de ciclos positivos; **0** ciclos de vendedor com soma negativa — o saldo que passa ao mês seguinte não tem caso hoje; nasce com a 1b | `SELECT id, status, amount, event_id, original_id FROM commission_payments WHERE amount < 0`; o agrupamento por vendedor e ciclo com `HAVING sum(amount) < 0` |
| *(13/10, quinta rodada)* EducaManto: quem recebe | as **2** linhas são do responsável (R$ 2.165,00 e R$ 600,00, `payable_from` = dia do show, 03/10 e 07/10 → repasse de 05/11); um dos shows tem vendedor posto no evento, que não tem linha; taxa EducaManto da configuração vazia (vale o padrão de 5%) | `SELECT e.id, e.start_at::date, e.sale_date, e.seller_id, c.seller_id, c.amount, c.payable_from FROM calendar_events e LEFT JOIN commission_payments c ON c.event_id=e.id WHERE (upper(e.title) LIKE '(EDU%' OR e.event_type='EDUCAMANTO') AND e.cancelled_at IS NULL` e `site_settings` |

O que isso decide:

- **O marco é obrigatório.** Sem ele, a primeira gravação depois do deploy em 270, 294 ou 311
  pagaria os R$ 77,00 do passado — contra a 1b-Q7 ("podemos deixar esse passado quieto") e a
  1b-Q12 ("só conta mudança feita depois da entrega"). O 270 é de 09/11 e ainda vai ser mexido.
  **Recontar em produção** no dia do deploy (só leitura): o marco grava o que existir lá.
- **O caso vai ser comum, não por volume de erro, mas de exposição**: 32 dos 82 eventos futuros
  com venda já têm a comissão paga (o repasse é pelo mês da venda, e se vende com meses de
  antecedência). Toda correção de valor, orçamento reaplicado, BV que cai (3a) ou desconto que
  muda (3b) nesses eventos passa pela regra.
- **A taxa padrão era a alavanca maior** (Q2): nenhum evento tem taxa própria; hoje, se o padrão
  subir de 2,5% para 3%, cada um dos 138 eventos com comissão paga passaria a "dever" mais na
  primeira gravação, e as 72 linhas a pagar sobem na abertura seguinte da Planilha. *(13/10,
  quarta rodada)* Com a 1e-Q2 (taxa da data de venda), mudar o padrão não mexe em evento nenhum
  vendido antes da mudança — nem nos pagos, nem nos a pagar.
- **EducaManto e troca de vendedor não têm caso hoje** (a troca de vendedor é premissa 8). *(13/10,
  quarta rodada)* A EducaManto saiu deste item (1e-Q1); as duas de outubro, pagas no deploy, ficam
  como forem pagas.
- *(13/10, quarta rodada)* **O pedido do dono tem caso hoje, não só risco**: um item misto à espera
  (maio, R$ 2.133,88 mostrados como não pagos para R$ 137,50 de fato a pagar — e esses R$ 137,50 são
  a comissão em dobro do 288 × 287), dois "pago" recarimbados e nenhum registro do que cada clique
  pagou. A trava do lote e o item partido consertam o que já acontece; o registro do valor pago e a
  tela por evento são o pedido. Com a 1b, as linhas novas (ajuste, estorno da exclusão) passam a
  nascer no primeiro repasse aberto e deixam de entrar em ciclo pago, mas a venda lançada com data
  do mês anterior e a data de venda corrigida para trás continuam entrando.
- *(13/10, quarta rodada)* **A taxa pela data de venda não muda nenhum número hoje**: a padrão é
  2,5% e nunca mudou (`audit_logs`), nenhum evento tem taxa própria; o histórico nasce com uma linha
  só. Recontar em produção no dia do deploy — se a padrão tiver mudado entre 30/09 e lá, a linha
  inicial precisa da data da mudança (seção 10).

## 4. Desenho proposto

*(13/10, quarta rodada)* Três partes: **(1)** o valor pago gravado, travado e à vista (o pedido de
13/10, que vale para toda comissão e conserta o defeito de hoje — seção 2, primeiro achado);
**(2)** a taxa da data de venda (1e-Q2); **(3)** a diferença da venda que sobe (1b-Q12), que era o
item inteiro. A comissão EducaManto fica fora das três no que é acerto (1e-Q1); a parte 1 vale para
ela como para toda linha paga (o registro e a trava não mudam regra de comissão). *(13/10, quinta
rodada)* Mais duas: **(4)** os descontos e o saldo negativo à vista na tela de Comissões (1b-Q16,
2b-Q10 = C); **(5)** a comissão EducaManto pela data de realização (1e-Q6), que fixa como regra o
que o sistema já faz com a do responsável ~~e deixa a do vendedor para a Q7~~ *(sexta rodada)* e
vale também para a do vendedor (o acréscimo, 1e-Q7 = B), que a 2b leva ao evento.

### Parte 1 — o valor pago gravado, travado e à vista (pedido de 13/10)

- **O registro.** `commission_payments` ganha `valor_pago` (`Numeric(12, 2)`, nulo até a linha ser
  liquidada), `liquidada_por_id` (FK `users`) e `lote` (um identificador por clique de
  liquidação). Quem liquida — o "Pagar Mês" da tela de Comissões (`pay_seller_month`,
  `comissoes_ops.py:487-559`) e o estado do item da Planilha (`liquidar_periodo`, `:219-251`) —
  grava os três na linha que sai de `a_pagar` (para `no_banco` ou `pago`), e a data de pagamento
  (`paid_at`) na que chega a `pago`, **uma vez**. Depois disso nada os reescreve. A migration
  preenche as 142 linhas pagas de hoje com `valor_pago = amount`, sem autor nem lote (o passado não
  os tem), e a data como está — inclusive as 80 com a data do segundo clique (premissa 18).
- **A trava.** Linha liquidada (`no_banco` ou `pago`) não tem valor, beneficiário, data de venda,
  ciclo nem `valor_pago` alterados por ninguém; a `pago` também não muda de estado, salvo pelo
  desfazer (abaixo). Uma guarda única no modelo — um `before_flush` que confere as linhas
  liquidadas alteradas na sessão e recusa a gravação (o `/speckit-plan` pesa um gatilho no
  Postgres) — pega todo caminho, inclusive código futuro e o Jinja. Continua permitido na linha
  liquidada: soltar o `event_id` na exclusão do evento (`cancel_ops.py:173`) e a nota.
- **O lote só mexe no que ainda não foi liquidado.** `liquidar_periodo` passa a escolher as linhas
  pelo estado de origem: "Pago" leva `a_pagar` e `no_banco` a `pago`; "No banco" leva `a_pagar` a
  `no_banco`; "Não pago" leva `no_banco` de volta a `a_pagar` (a transferência que não saiu,
  premissa 19). **Nenhum dos três toca linha `pago`.** Trava as linhas antes de mudá-las
  (`with_for_update`, como `pay_seller_month`, `:520-528` — a 1b já registrou que
  `liquidar_periodo` não trava). As quatro portas (API `financeiro_write.py:76-97` e `:198-221`;
  Jinja `routes.py:1120-1138` e `:1300-1320`) passam pela função e não mudam.
- **O item da Planilha separa o pago do que falta.** `_build_commission_items` (`routes.py:904-961`)
  parte o ciclo em dois itens quando ele mistura: "Comissões MM/AAAA — pago" (as linhas `pago`,
  com o valor pago e a data, sem botão de estado) e "Comissões MM/AAAA" (as `a_pagar` e `no_banco`,
  com o estado delas e o valor **só delas** — o que de fato vai ao PIX). Ciclo inteiro pago ou
  inteiro aberto continua um item só, como hoje. No maio do espelho: "pago R$ 1.996,38 em 08/06" e
  "a pagar R$ 137,50". O id do item aberto continua `vendedor:AAAA-MM` (as portas não mudam); o do
  pago ganha um sufixo, e as portas o recusam. As duas Planilhas passam pelo builder (a API chama a
  mesma função, `financeiro_read.py:720`): o Jinja recebe o item partido sem tocar no template. As
  `commission_lines` da 1b continuam por item.
- **Desfazer um pagamento** vira ato próprio, **só para corrigir o pago marcado por engano** (Q5 =
  A, 13/10, quinta rodada: "ela só pode ser marcada como paga e voltar para não pago caso tenha
  sido marcada como paga sem querer"): **só o Superadmin** (leitura da recomendada, gravada na
  Leitura da Q5 — a resposta não diz quem; se o dono disser que o Financeiro também pode, mudam
  só o gate, o contrato e o cenário 33), pela tela de Comissões, por lote (o
  clique inteiro) ou por linha, com **motivo obrigatório**. A confirmação diz isso com as palavras
  da regra ("use só se o pagamento foi marcado por engano — o dinheiro não saiu"), mostra o valor e
  o lote, e pede o motivo em texto. A linha desfeita volta a `a_pagar` e passa a acompanhar a venda
  de novo — não foi paga —; o que tinha sido pago fica registrado na auditoria (valor, lote, quem,
  motivo) e no histórico do evento (`EventLog`). Endpoint novo: `POST
  /api/financeiro/comissoes/desfazer-pagamento` (`lote` ou `ids`, `motivo`). O "Alterar status" do
  Jinja (`set_commission_status`, `routes.py:1549-1568`) ganha o mesmo gate dentro da view: tirar
  linha de `pago`, e levar `cancelado` a `a_pagar`, só o Superadmin, e o Jinja, que não tem campo de
  motivo, passa a recusar a saída de `pago` (o desfazer com motivo é o da tela nova); nada se apaga
  do Jinja. O "Não pago" de linha `no_banco` (a transferência que não saiu) continua com o
  Financeiro e o Superadmin (premissa 19): não é desfazer pagamento.
- **A tela de Comissões mostra, por evento, o pago e o que falta.** Cada linha da tabela leva, do
  evento dela: **Pago** (Σ `valor_pago` das linhas `pago`, com as datas), **No banco** (Σ
  `valor_pago` das linhas `no_banco` — a transferência marcada que ainda não saiu; só aparece
  quando houver), **A pagar** (Σ das `a_pagar`) e a **conta de hoje** (`comissao_cheia_do_evento`,
  da 1b) — *(Q4 = A, 13/10, quinta rodada)* para todos que veem a linha, o vendedor inclusive, nos
  eventos dele —, com o motivo quando ela difere de pago + no banco + a pagar ("a venda baixou
  depois do pagamento — não se desconta", "anterior à regra de 13/10 — não se paga", "a taxa
  mudou depois do pagamento", e, com a parte 4, "descontado no repasse de MM/AAAA"; *sétima
rodada* — nas duas linhas do EducaManto já pagas, "comissão EducaManto já paga — não muda até a
regra ser repensada", 1e-Q1 e Q9 = A). **Acumulado em
  tempo real** ("vai acompanhando todo o acumulado em real time"): o topo da tela soma, no mês e
  para o vendedor filtrado, o pago, o no banco, o a pagar (comissões, diferenças e descontos) e a
  conta de hoje, recalculados a cada abertura — a tela já ressincroniza as linhas a pagar ao abrir
  (`_resync_pending_commissions`), e a conta de hoje é lida na hora, sem cópia guardada; os cartões
  de hoje (`ComissoesPage.tsx:382-394`, `kpis`) ganham "Conta de hoje" e "Descontos". *(Conferência da quarta rodada, 13/10: o "Pago" somava as linhas
  liquidadas, `no_banco` inclusive — o vendedor leria como pago um PIX que pode voltar a "não
  pago" (premissa 19); o pedido é deixar "bem explícito … o que já foi pago e o que não foi
  pago".)* A linha paga leva o selo "Pago — R$ X em DD/MM" e um cadeado. O vendedor (Comercial) vê só as dele, como hoje
  (`financeiro_read.py:567-571`); Financeiro e Superadmin, todos. *(Costura de 13/10, quinta
  rodada — recado da 1b.)* "As dele" e "os eventos dele" (Q4) são as **linhas de que ele é o
  beneficiário** (`CommissionPayment.seller_id`, o filtro de hoje — `seller_filter` =
  `current_user.id`, `financeiro_read.py:568-570`, aplicado em `_month_scoped_query`,
  `comissoes_ops.py:313-314`), **nunca** o vendedor de hoje do evento (`calendar_events.seller_id`):
  o vendedor antigo de um cancelado cujo vendedor foi trocado (1c-Q11 = C, 1b-Q16 = A) continua
  vendo a linha negativa dele e o saldo que ela gera, embora o evento já seja de outro; o novo vê
  só a linha dele. O resumo por evento (`evento: {…}`) e a conta de hoje, para o Comercial, somam
  só as linhas **dele** naquele evento, e a conta de hoje é o alvo **dele** (a reconciliação da 1b
  é por beneficiário: o antigo tem alvo zero); Financeiro e Superadmin veem o evento por
  beneficiário quando ele tiver linhas de dois. O mesmo vale na troca de tipo (2b-Q10 = C) e para
  o responsável EducaManto. *(13/10, sexta rodada)* E no evento EducaManto com acréscimo (1e-Q7 =
  B), que passa a ter **dois** beneficiários de comissão de venda: o vendedor vê a linha dele (o
  acréscimo) e a conta de hoje **dele** (alvo = o acréscimo que a 2b gravou no evento
  — *sétima rodada*: na proporção da venda de hoje, 2b-Q12 = B); o
  responsável, a dele (os 5% do lucro — *sétima rodada*: sobre venda − BV − cachês − comissão do
  vendedor, 2b-Q11 = A, com a comissão do vendedor como está no evento, premissa 29); Financeiro e
  Superadmin, as duas, por beneficiário. A conta
  de hoje por beneficiário no EducaManto é da 2b (seção 9); este item a lê pela função única
  (`comissao_cheia_do_evento`, da 1b, que embrulha `_event_commission`), sem conta própria — a
  mudança da base chega aqui sem tarefa. Depois de paga, a linha do vendedor fica como foi paga
  (Q9 = A) e a conta de hoje dele pode diferir, com o motivo acima. Na API, a entrada
  (`CommissionEntry`, `comissoes_ops.py:46-60`; `_to_entry`, `:343-355`) ganha `valor_pago`,
  `lote?` e `evento: {pago, no_banco, a_pagar, conta_de_hoje, motivo_da_diferenca?}` — uma
  consulta por página, não por linha; os `kpis` ganham `conta_de_hoje` e `descontos` (Q4 = A: a
  chave vem para todo papel que vê a linha).

### Parte 2 — a taxa da data de venda (1e-Q2)

- **Histórico da taxa padrão.** Tabela nova (nome provisório `taxas_de_comissao`): `vigente_desde`
  (`Date`, único), `taxa` (`Numeric(5, 2)`), `definida_por_id`, `definida_em`. Mudar a padrão nas
  Configurações (`config_ops.py:33-36`; só o Superadmin, `admin_config_write.py:74-88`) grava
  `site_settings.default_commission_rate` como hoje **e** a linha do histórico com `vigente_desde`
  = hoje, em São Paulo; duas mudanças no mesmo dia, vale a última. Sem data retroativa ("se a
  comissão muda dia 13/10, os eventos a partir desse dia usam essa taxa"). A tela de Configurações
  mostra "vale para vendas a partir de DD/MM" e as taxas anteriores.
- **A leitura.** `taxa_padrao_em(data)` = a linha de maior `vigente_desde` ≤ data.
  `_get_commission_rate(event, settings)` (`:590-596`) passa a devolver a taxa própria do evento,
  quando existe, senão `taxa_padrao_em(data de venda do evento)`; sem data de venda, a data de
  cadastro do evento em São Paulo (o mesmo degrau do ciclo, 267b); histórico vazio, a padrão de
  hoje. As duas cópias que leem a padrão por conta própria (`agenda_read.py:356-367`,
  `calendar/routes.py:1721-1723`) passam a chamar a função — senão o card do evento mostra uma
  taxa e a comissão usa outra.
- **Efeito nas comissões ainda não pagas de vendas antigas.** Hoje, a padrão mudada em 13/10 leva
  toda linha a pagar à taxa nova na abertura seguinte da Planilha ou de Comissões (resync,
  `:879-901`). Com o histórico, a conta de uma venda de 12/10 dá a taxa de 12/10 para sempre: o
  resync recalcula e chega ao mesmo valor, e nenhuma linha muda; a primeira venda com data ≥ 13/10
  nasce com a taxa nova. O resync continua servindo à venda, ao BV e ao cachê da linha a pagar, não
  mais à taxa (a docstring, `:880-884`, muda). A DRE (`financeiro/routes.py:230`), o pipeline de
  vendas (`financeiro_read.py:420`, `routes.py:452`) e o card "Comissão" passam pela mesma função.
- **O que não muda.** A taxa própria do evento (aba Comercial; depois do hotfix, só o Superadmin)
  vale por cima, e a linha a pagar a acompanha, como hoje. A **taxa EducaManto** fica **como está**
  até o repensar da 1e-Q1 (premissa 20): *(13/10, quinta rodada)* a Q6 perguntava se ela também
  seguia a data de venda, e a resposta trocou a pergunta — no EducaManto a data que manda é a da
  **realização** (parte 5) — sem dizer qual taxa vale quando ela muda; isso fica com o repensar, e
  até lá não se muda a taxa EducaManto nas Configurações (restrição do `ENCAVALAMENTO.md`, seção
  9). A data de venda corrigida depois (de 12/10 para 14/10,
  cruzando uma mudança) muda a taxa da linha a pagar; na paga, não gera diferença — a taxa nunca
  gera (Q2 = C) —, porque o piso da parte 3 é guardado em base, não em reais.
- **Migration**: a tabela e **uma** linha inicial com a padrão de hoje (2,5%) valendo desde sempre
  (`vigente_desde` anterior à primeira venda da base). Se a recontagem em produção achar mudança da
  padrão depois de 30/09, a linha inicial ganha a data dela (seção 10).

### Parte 3 — a diferença da venda que sobe (1b-Q12)

A regra, em uma frase: **cada evento vivo com comissão comum paga tem um "piso" — a base da
comissão (venda − BV) já acertada com o vendedor (a que foi paga, mais a das diferenças já pagas;
na entrega, o marco; depois de um corte de dia da 1b, a do alvo do corte); quando a base de hoje
passa do piso, a subida vezes a taxa do evento vira uma linha a pagar no próximo repasse de quem
recebeu; quando fica abaixo, nada acontece.** *(Conferência 13/10: a frase dizia "o maior valor
que ela já alcançou depois de paga" — não é "maior": o corte da 1b baixa o piso, e uma diferença
que sobe e desce antes de ser paga não o mexe.)* *(13/10, quarta rodada: o piso era em reais de
comissão; passou a ser em **base** porque a taxa nunca gera diferença — 1e-Q2 — e a reescala do
piso a cada mudança de taxa deixou de existir; a EducaManto saiu — 1e-Q1.)* Tudo o que existe
hoje para a comissão ainda não paga continua igual (a linha a pagar acompanha a venda, para cima e
para baixo). O que muda é só o evento que já tem comissão paga (ou no banco).

Exemplos (taxa 2,5%, comissão comum; o piso em base entre parênteses):

| Caso | Pago | Venda depois | Devido hoje | O que acontece |
|---|---|---|---|---|
| Sobe depois do repasse | 100,00 (venda 4.000) | 4.400 | 110,00 | linha "Diferença de venda" de **10,00** no próximo repasse |
| Desce depois do repasse | 100,00 | 3.600 | 90,00 | nada (B: ninguém devolve) |
| Desce e depois sobe | 100,00 | 3.600 → 4.400 | 110,00 | **10,00** (nunca paga duas vezes o que já pagou) |
| Sobe, e desce antes do repasse | 100,00 | 4.400 → 4.200 | 105,00 | a diferença a pagar vai de 10,00 para **5,00** (ainda não foi paga: acompanha, como toda linha a pagar) |
| Sobe e a diferença é paga; sobe de novo | 100 + 10 | 4.400 → 4.800 | 120,00 | mais **10,00** no repasse seguinte |
| Passado (311 do espelho) | 190,00 (venda 7.600) | hoje 9.050 → depois do deploy 9.500 | 226,25 → 237,50 | **11,25** (só a subida depois da entrega; os 36,25 de antes ficam quietos) |
| *(13/10, quarta rodada)* Taxa própria do evento sobe de 2,5% para 3% depois do repasse; depois a venda sobe | 100,00 (piso 4.000) | 4.000 → 4.400 | 120,00 → 132,00 | nada na mudança de taxa (1e-Q2); na subida, (4.400 − 4.000) × 3% = **12,00** |
| *(13/10, quarta rodada)* Padrão muda de 2,5% para 3% em 13/10; evento vendido em 12/10 | 100,00 (piso 4.000) | igual | 100,00 (taxa de 12/10) | nada — e nada também na linha a pagar de uma venda de 12/10 |

**Backend — `app/financeiro/comissoes_ops.py`** (todas as peças marcadas "da 1b" existem só
depois dela — seção 9):

- **Onde entra.** No `_sync_commission_payment` (`:804-876`), o comentário "Se já está pago, não
  alteramos o registro histórico" (`:865`) ganha o ramo: quando a linha mais recente do evento é
  liquidada (paga ou no banco), chama `acertar_comissao_paga(event, settings, hoje)`. A linha paga
  continua intocada; o acerto é **outra** linha. Nada muda no ramo da linha a pagar (`:853-864`).
- **Concorrência** *(conferência 13/10)*. Duas gravações ao mesmo tempo no mesmo evento (a aba
  Comercial e os Acréscimos salvam por requisições separadas; a abertura da Planilha ressincroniza
  o evento com acerto pendente) leriam "nenhum acerto a pagar" e criariam **dois**. O `with_for_update`
  das linhas, que a 1b põe na reconciliação, trava as linhas que existem, não a que ainda vai
  nascer. Antes de calcular, o acerto trava a **linha do evento** (molde
  `sumico_ops.py:724-730`: `with_for_update().populate_existing()`); o pagamento do lote
  (`pay_seller_month`, `comissoes_ops.py:520-528`) já trava as linhas a pagar, e a reconciliação da
  1b, ao esperar por ele, enxerga o acerto já pago — nunca reescreve linha paga.
- **Quando age.** Evento vivo (o cancelado é da reconciliação da 1b, que põe a guarda no topo do
  sincronismo), que não é Loja Virtual nem cortesia **nem EducaManto com responsável** (1e-Q1, 13/10:
  a comissão EducaManto paga fica como está até a regra dela ser repensada — *sexta rodada*: ~~as
  **duas** linhas do EducaManto, a do responsável e a do vendedor, o acréscimo da 1e-Q7 = B;
  premissa 27~~ ~~*conferência da sexta rodada*: a linha do **responsável**; a do **vendedor** (o
  acréscimo da 1e-Q7 = B) é a **Q9**, aberta — com a B, recomendada, ela entra no acerto como toda
  comissão de venda, e esse ramo nasce na 2b, que cria a linha~~ *sétima rodada, Q9 = A*: as
  **duas** linhas do evento — a do responsável (Q1) e a do vendedor, o acréscimo da 1e-Q7 = B
  (Q9); a exclusão é pelo evento, como era antes da Q9, e não há ramo da linha do vendedor no
  acerto, nem aqui nem na 2b), com ao menos uma linha positiva liquidada
  **da venda** (a comissão própria de um satélite, que a 1b marca na passagem da venda, não conta;
  a linha de R$ 0,00 paga da venda simbólica também não — regra da 299, `:776-801`, que continua
  criando a comissão "de verdade" como hoje), e com o **marco** gravado (abaixo). Não age quando o
  tipo da comissão mudou depois do repasse (comum ↔ EducaManto): isso muda a **pessoa**, e é a
  2b-Q10. *(Conferência 13/10)* A linha paga não guarda o tipo; ele se lê dela: `payable_from`
  preenchido **sem** a marca da 299 é EducaManto (`_ciclo_marcado_pela_299`, `:713-729`) — o
  `/speckit-plan` confere se basta ou se o marco guarda o tipo. A troca de tipo também acontece
  sem ninguém tocar no evento: o sync do Google reescreve o título (`calendar/routes.py:2271-2273`;
  e `is_educamanto` é só o título, `models.py:390-397`), e apagar o responsável EducaManto nas
  Configurações (`config_ops.py:40-41`) devolve toda EducaManto ao ramo comum.
- **Sem linha liquidada, sem acerto** *(conferência 13/10)*. Desfazer o pagamento — hoje a Planilha
  liquida o lote de volta para `a_pagar` (`liquidar_periodo(..., "a_pagar")`, `:219-251`) e o
  "Alterar status" do Jinja leva uma linha paga a `a_pagar` (`set_commission_status`,
  `financeiro/routes.py:1549-1568`); com a parte 1, só o desfazer da Q5 — devolve a linha original
  ao ramo de hoje, que a reescreve com a comissão cheia (`:853-864`). Se o acerto pendente ficasse, o vendedor receberia a
  diferença duas vezes: quando o evento não tem mais linha liquidada da venda, o acerto a pagar é
  cancelado na mesma sincronização. O caso mais raro — o acerto **já pago** e a original devolvida
  a `a_pagar` — faria o ramo de hoje pôr a comissão cheia por cima do acerto pago; o
  `/speckit-plan` decide se esse ramo desconta os acertos liquidados do evento (cenário 26).
- **Devido de hoje** = `comissao_cheia_do_evento(event, settings)` (da 1b, extraída do
  `should_have` + `_event_commission`: a única definição de "comissão cheia"), com a taxa da data
  de venda (parte 2). **Base de hoje** = venda − BV, a mesma de `_event_commission` no ramo comum
  (`:679-681`). *(13/10, quarta rodada: dizia "para a EducaManto, conforme a Q1; a taxa nova,
  conforme a Q2" — a EducaManto saiu e a taxa é a da data de venda.)*
- **Piso** = a **base** já acertada, a mais recente destas: o marco do deploy; a base de hoje no
  momento do primeiro pagamento, para o evento pago pela primeira vez depois do marco (gravada
  então no marco, com origem `pagamento`); a base equivalente ao alvo da última reconciliação da
  1b (alvo ÷ taxa; o corte de um dia acerta para mais e para menos e **redefine** o piso,
  inclusive para baixo — depois dele, só a subida conta); e a base coberta pelo último acerto
  desta regra já liquidado. Não é "o maior valor já alcançado": uma diferença que subiu e desceu
  antes de ser paga não mexe nele; no agrupamento, soma-se a ele a base equivalente da comissão
  paga do satélite (abaixo). A linha de acerto **guarda a base que ela cobre** (nota com marca,
  molde `_com_marca_do_ciclo`, `:732-738`, ou coluna — o `/speckit-plan` escolhe), para o piso
  subir quando ela é paga, sem mexer na liquidação além da trava da parte 1. *(13/10, quarta
  rodada: era em reais de comissão — "o valor já acertado" —, com reescala a cada mudança de taxa;
  em base, a taxa sai da conta do piso, e é isso que faz "taxa nunca gera diferença" valer sem
  peça própria.)*
- **A linha.** Diferença = (base de hoje − piso) × a taxa do evento (a própria, ou a padrão da data
  de venda — parte 2), se positiva. Quem escreve é a **reconciliação
  idempotente da 1b** ("Σ linhas vivas = alvo", linha paga nunca reescrita; hoje
  `reconciliar_comissao_do_cancelado`, que a 1b já usa no principal vivo do corte de um dia — o
  nome pode perder o "do cancelado" no plan), chamada com alvo = Σ linhas vivas sem o acerto
  pendente + a diferença positiva: só deixa passar a subida, nunca um desconto. Uma só linha de
  acerto **a pagar** por evento de cada vez: nasce, é atualizada no lugar (sem mudar de data,
  regra da 1b) ou é cancelada quando a diferença volta a zero antes do repasse. Campos: `status="a_pagar"`, `amount` > 0,
  `event_id` do evento, `original_id` = a linha liquidada mais recente, `seller_id` = **quem a
  recebeu** (premissa 8), `sale_date = payable_from = primeiro_repasse_aberto(seller_id, hoje)` (da 1b: o
  ciclo M−1 só nos dias 1 a 5 com repasse ainda aberto; senão o mês corrente), `event_title`, e a
  nota "Diferença de venda — venda de DD/MM/AAAA" (a data de venda do evento, que não muda — ver
  "Data", abaixo). `audit("payment","commission",…)` por linha, como a 1b; `EventLog` no evento
  com ator "Sistema": "Comissão: diferença de R$ X no repasse de MM/AAAA (a comissão paga era R$ P;
  a conta de hoje dá R$ D)". *(Conferência 13/10)* A reconciliação da 1b dá a falta à linha a pagar
  **mais antiga** do evento e cancela as outras: um ajuste negativo do corte ainda não pago e a
  diferença que nasce depois viram **uma** linha, com o líquido (ex.: −25 do corte e +10 da subida
  → −15). O total está certo; o `/speckit-plan` escolhe o `tipo` dessa linha (ou mantém as duas,
  separando o alvo de cada uma) — o verify confere o líquido (cenário 23).
- **Não reescrita pela gravação seguinte.** `_comissao_existente` (`:776-801`) passa a ignorar
  linha com `original_id` (a 1b já faz isso para os ajustes dela) — sem isso, a próxima gravação
  da aba Comercial tomaria o acerto por "a comissão do evento" e o reescreveria com a comissão
  cheia.
- **Data.** A 1b-Q13 ("a data importante para a comissão segue sendo a data de venda") vale como
  está: a data de venda do evento não muda, e a linha original da comissão continua no mês da
  venda. A **diferença** que nasce depois é paga no repasse em que nasceu — como a regra da 299
  já faz com a comissão cujo valor chega tarde ("nunca num mês já fechado", `:755-773`). A linha
  leva a data do repasse nos dois campos (o arranjo da 1b, o único em que a Planilha e a tela de
  Comissões mostram a mesma coisa sem tocar `_month_scoped_query`), e a nota diz a data da venda.
  Premissa 4, seção 8. *(Conferência 13/10)* A nota não chega à tela de Comissões (a entrada da API
  não a leva, seção 2), e a coluna "Data da venda" mostraria a data do repasse — o contrário da
  1b-Q13 na frente do vendedor. Por isso a entrada ganha `venda_de` (a data de venda do evento), e
  a coluna mostra `venda_de` quando existe; o mês em que a linha aparece continua o do repasse.
  *(13/10, quarta rodada: saiu a frase sobre a diferença da EducaManto — a 1e-Q1 a tirou do item.)*

**O marco (a entrega deixa o passado quieto).** Tabela nova, nome provisório
`comissao_marcos`: `event_id` (único, FK com `ON DELETE CASCADE`), `piso_base` `Numeric(12, 2)`
(a base, venda − BV, já acertada), `origem` (`entrega`, `pagamento`, `corte`, `agrupamento`),
`definido_em`. Quem escreve:

- **No deploy**, um comando com modo de teste (`marcar_comissoes_pagas.py`; a pasta — `scripts/oneoff/`
  ou a da spec — é escolha do `/speckit-plan`, seção 10; o dono
  roda o `--execute` no Shell do Render — o classificador não deixa por SSH): para cada evento vivo
  com comissão comum liquidada, `piso_base = max(Σ liquidado ÷ taxa do evento, base de hoje)`
  (taxa 0% não se divide: o piso é a base de hoje). No espelho são 138 linhas; nos três de R$ 77,00
  o piso é a base de hoje, e a diferença do passado nunca é paga. **Enquanto a tabela está vazia a
  regra fica desligada** (o deploy à noite e o comando na mesma noite; se o comando atrasar, nada se
  paga errado — só deixa de nascer diferença até ele rodar).
- **No primeiro pagamento depois do marco**: a liquidação (parte 1) grava o marco do evento com a
  base do dia (origem `pagamento`) — é o que torna o piso em base possível sem ler venda antiga.
- **Na mudança de taxa: nada.** *(13/10, quarta rodada)* A reescala do piso
  (`piso × taxa nova ÷ taxa antiga`, na padrão das Configurações e na taxa do evento) saiu: com o
  piso em base, a taxa não entra na conta do piso, e com a taxa da data de venda (parte 2) mudar a
  padrão nem alcança evento já vendido. A taxa própria mudada depois do repasse muda só o
  multiplicador da próxima subida (exemplo na tabela acima). Até o hotfix da taxa (seção 9), quem
  muda a taxa do evento na tela nova inclui a Comercial — sem efeito no que já foi pago.
- **Na reconciliação da 1b** (corte de um dia, passagem da venda): o piso passa a ser a base
  equivalente ao alvo dela (alvo ÷ taxa).
- **No agrupamento** *(conferência 13/10)*: quando um dia com comissão **própria** já paga (de
  quando era venda avulsa) vira satélite de um principal com comissão paga, o piso do principal
  soma a base equivalente da comissão liquidada do satélite (só a de antes do agrupamento, que a
  1b já sabe marcar).
  Sem isso, a venda do principal que sobe para o total do contrato — o que agrupar pede, "dados do
  evento principal" — pagaria de novo, como diferença, a comissão que o satélite já recebeu. O
  espelho tem o desenho do risco do lado da linha a pagar (288 × 287, seção 3), fora deste item.

*Alternativa sem migration*, para o `/speckit-plan` pesar: o marco como linha `cancelado` com
marca na nota (linha cancelada não entra em tela nem soma nenhuma — `_month_scoped_query`, `:300`;
`_build_commission_items`, `routes.py:919-926`). Tem dois custos: o "Alterar status" do Jinja
aceita `cancelado` → `a_pagar` (`set_commission_status`, `routes.py:1549-1556`) e pagaria o passado com um clique, e a linha
"cancelada" de um evento vivo confunde quem lê a tabela. Por isso a tabela.

**As portas** (seção 2, tabela). A regra mora no sincronismo, então alcança toda porta que
sincroniza — edição completa, aba Comercial (e o gêmeo Jinja), orçamento aplicado (273),
agrupar — e, por elas, o BV da 3a (B10) e o desconto da 3b. Falta uma:

- **Acréscimos e BV** (`PUT …/acrescimos`, `agenda_write.py:1465-1502`): passa a sincronizar a
  comissão antes do commit. A 3a já põe isso no plano dela (B6, `api_set_acrescimos` "sincroniza
  a comissão antes do commit"); se a 3a subir antes, é só conferir; senão, este item faz.
- *(13/10, quarta rodada)* O **cachê da EducaManto** deixou de ser porta: a 1e-Q1 tirou a
  EducaManto do item, e o resync não passa a percorrer os EducaManto pagos (era a peça da Q1 = A).

O resync **não** passa a percorrer os 138 eventos comuns com comissão paga: a venda e o BV deles só
mudam pelas portas, que sincronizam. *(Conferência 13/10)* Mas o evento com **acerto a pagar**
entra no resync sem código novo — ele percorre todo evento com linha `a_pagar` não negativa
(`:885-893`) —, e é o que faz o acerto pendente acompanhar a venda até ser pago (a taxa padrão não
o mexe mais — parte 2).

**Financeiro — Planilha e Comissões (as duas Planilhas e o gêmeo Jinja).** Nenhuma consulta nova
para a diferença (o item partido e o resumo por evento são da parte 1):
a linha de acerto é `a_pagar`, positiva, com o ciclo do repasse — entra no item "Comissões MM/AAAA"
do vendedor pelo `_build_commission_items`, e na tela de Comissões pelo mês do repasse
(o predicado único de "linha que abre ciclo" da 1b já a conta: `a_pagar`, valor ≠ 0, com
`event_id`). O que a torna **à vista** é o que a 1b acrescenta: a chave `linhas` do item de
comissão (`commission_lines` na API — tipo, evento, valor, ciclo por linha), e o `tipo` e o
`ciclo` por linha na tela de Comissões (`tipo_da_linha`, `ciclo_de_pagamento_da_linha`). Este item
acrescenta o tipo **`diferenca`** ("Diferença de venda") ao lado dos da 1b (comissão, ajuste,
estorno). A tela Jinja de Comissões (`routes.py:1481-1546`)
não recebe nada (fora de escopo pela pausa do Jinja; ela já não recebe os filtros da 1b): lá a
linha aparece como uma comissão a mais do evento, no mês do repasse, com a data do repasse na
coluna da venda (limitação conhecida, `docs/05`).

### Parte 4 — os descontos e o saldo negativo à vista (1b-Q16, 2b-Q10 = C — 13/10, quinta rodada)

O dono: "Deve gerar um saldo negativo em uma comissão futura desse vendedor. Por isso é importante
ser tudo bem auditado pela tela das comissões." Este item **não cria desconto** em evento vivo
(1b-Q12 = B: a venda que desce não desconta); ele torna visível, com o motivo, todo desconto que os
outros itens criam, e leva ao repasse seguinte o que não couber no do mês.

- **Quem cria os descontos (não este item).** A reconciliação da 1b: o cancelamento com comissão do
  retido menor que a paga (D14); o corte de um dia (1b-Q1 = C); a troca de vendedor do cancelado (o
  antigo devolve o que recebeu, 1b-Q16 = A); a correção da taxa ou da data de venda do cancelado
  para menos (1b-Q17 = A). A troca de tipo da 2b, pela mesma peça (2b-Q10 = C: o que foi pago a
  quem perdeu o direito). E o estorno da exclusão (`aplicar_estorno_comissao`, que a 1b leva ao
  primeiro repasse aberto). Todos nascem `a_pagar`, negativos, no primeiro repasse aberto de quem
  recebeu.
- **O motivo gravado.** `commission_payments` ganha `motivo` (texto curto de um conjunto fechado:
  `cancelamento`, `corte_de_dia`, `troca_de_vendedor`, `troca_de_tipo`, `correcao`, `exclusao`,
  `diferenca_de_venda`, `saldo`; nulo na comissão da venda). Quem cria a linha passa o motivo: a
  reconciliação da 1b recebe a causa de quem a chama; a 2b passa `troca_de_tipo`; a parte 3 daqui,
  `diferenca_de_venda`. A migration preenche as linhas que já existirem: os ajustes da 1b pela marca
  que ela escreve na nota, e `exclusao` nos estornos órfãos (151 e 211 no espelho). *Alternativa
  sem coluna*, para o `/speckit-plan` pesar: a causa como marca na nota (molde
  `_com_marca_do_ciclo`, `:732-738`) — mais frágil, porque a nota continua editável na linha
  travada (parte 1). *(Costura de 13/10, quinta rodada — o mesmo motivo nos três planos.)* A 1b
  sobe antes e grava a causa como **prefixo da nota**, por **uma constante só** em
  `app/constants.py` (plano 1b, seção 4, "O que cada linha grava"); a 2b usa a mesma constante na
  troca de tipo. A coluna daqui nasce **dessa constante**: cada prefixo tem o seu código, e a
  migration lê o prefixo — "Cancelamento: comissão do retido" → `cancelamento`; "Cancelamento:
  vendedor trocado — devolve o já recebido" e "— comissão do retido" → `troca_de_vendedor`;
  "Cancelamento: taxa corrigida" e "Cancelamento: correção da venda" → `correcao`; "Corte de dia:
  venda diminuiu" → `corte_de_dia`; "Exclusão do evento" → `exclusao`; "Troca de tipo" (2b) →
  `troca_de_tipo`. O motivo vale para toda linha de ajuste, **positiva ou negativa** (a do vendedor
  novo, +, é `troca_de_vendedor`); nulo só na comissão da venda. Linha negativa antiga sem prefixo
  e sem `event_id` (os órfãos de antes da 1b) → `exclusao`. Depois da 1e, quem cria a linha grava a
  coluna **e** o prefixo (a nota segue legível no Jinja); a constante passa a ser a tabela
  código → texto das duas telas.
- **A tela de Comissões — "Descontos e saldo", por vendedor.** No mês, abaixo das comissões: cada
  desconto com o **evento** (título e data), o **motivo** em palavras ("Cancelamento — a comissão do
  retido é menor que a paga", "Vendedor trocado no cancelado — a comissão passou a outro vendedor",
  "Tipo do evento trocado — a comissão passou ao responsável EducaManto" ou "… ao vendedor", "Taxa
  ou data de venda corrigida no cancelado", "Dia cortado do grupo", "Evento excluído"), o **valor**,
  a **comissão paga de onde ele sai** (a linha original: valor e data do pagamento) e o **repasse**
  em que foi ou vai ser descontado; e o **saldo** que veio do mês anterior, com o lote que o gerou.
  O mesmo desconto aparece no bloco do evento (parte 1: "Descontado R$ X no repasse de MM/AAAA").
  Quem vê: o vendedor, os dele; Financeiro e Superadmin, todos (como hoje; premissa 22). "Os
  dele" = as linhas de que ele é o **beneficiário** (`seller_id` da linha), não os eventos de que
  ele é hoje o vendedor (parte 1): o desconto do vendedor antigo de um cancelado com vendedor
  trocado aparece para **ele**, com o evento, embora o evento já seja do novo (cenário 45). O
  histórico do evento (`EventLog`) já registra cada desconto pela 1b; este item só o mostra.
- **O saldo que passa ao repasse seguinte** (premissa 23). Quando a soma do ciclo do vendedor
  (comissões + diferenças − descontos − saldo anterior) fica **negativa**, não há nada a pagar: a
  Planilha mostra o item "Comissões MM/AAAA — saldo negativo de R$ X, passa ao repasse de MM/AAAA",
  sem PIX, e no lugar do seletor de estado um "Fechar com saldo" (Financeiro e Superadmin, as
  mesmas portas do estado do item). Fechar liquida as linhas do ciclo, positivas e negativas, num
  lote só (cada uma com o seu `valor_pago`; o vendedor recebeu R$ 0,00 e os descontos foram
  compensados até onde deu) e cria **uma** linha de saldo: `a_pagar`, valor = o que sobrou
  (negativo), `motivo = "saldo"`, **sem `event_id`** (o saldo é do vendedor, não de um evento: não
  entra na conta "Σ linhas do evento = alvo" de evento nenhum), com o lote de origem, `sale_date =
  payable_from =` o primeiro dia do ciclo seguinte. No repasse seguinte ela abate o que houver; se
  ainda sobrar, fecha-se do mesmo jeito. O desconto abate **tudo o que couber** — o vendedor pode
  ficar um mês sem receber —, sem limite por mês. Ciclo de soma positiva com descontos: o item
  mostra o líquido, e as `commission_lines` da 1b (com o tipo `saldo` ao lado de `diferenca`)
  mostram a conta. Ciclo de soma zero fecha igual, sem linha de saldo.
  - **Cuidado com o resgate do estorno órfão.** A 1b passa a pôr no mês corrente da tela de
    Comissões todo `a_pagar` negativo **sem `event_id`** (`_pending_reversals_query`, `:324-340`,
    com o filtro `event_id IS NULL` da 1b), e o "Pagar Mês" de qualquer mês o liquida
    (`pay_seller_month`, `:517-518`): a linha de saldo cairia nesse caminho e seria liquidada no mês
    errado. Ela sai desse resgate (`motivo = "saldo"`) e segue o ciclo dela — o `/speckit-plan`
    confere contra a 1b como ela subir.
  - *(Conferência de 13/10, quinta rodada.)* **O saldo não pode ser pulado.** Sem fechamento
    automático, um ciclo negativo que ninguém fechou ficaria aberto ao lado do ciclo seguinte do
    mesmo vendedor, e o item positivo do mês seguinte seria pago **inteiro** — o desconto não
    entraria em "uma comissão futura", como o dono pediu. Por isso: enquanto o vendedor tiver um
    ciclo anterior de soma negativa aberto, o item dos ciclos seguintes dele recusa "Pago" e "No
    banco" (nas quatro portas, API e Jinja; 409 com o motivo "feche antes o saldo de MM/AAAA"), e a
    Planilha mostra os dois lado a lado. Alternativa para o `/speckit-plan`: levar o resto ao ciclo
    seguinte sozinho, na virada do mês, sem clique. Mecanismo, não regra nova: as duas cumprem a
    frase do dono.
  - **Com a parte 1**: o fechamento é uma liquidação como as outras (registro, lote, trava; nunca
    toca linha `pago`); desfazê-lo (Q5) devolve as linhas do lote a `a_pagar` e **cancela** a linha
    de saldo que ele criou, se ela ainda não foi compensada (se já foi, o desfazer é recusado com o
    motivo — o `/speckit-plan` confirma).
  - **Com a parte 3**: o desconto compensado conta como liquidado na conta do evento dele — o
    evento fica fechado; o que falta é do vendedor (a linha de saldo). O piso da diferença não muda
    (desconto só nasce no cancelado e no corte, e o corte redefine o piso).
- **Vendedor que não tem mais comissão a receber** (saiu da empresa, deixou de receber comissão):
  o saldo fica em aberto, à vista na tela de Comissões e na Planilha. ~~O que se faz com
  ele é a **Q8** (recomendado: o Superadmin pode dar baixa, com motivo, quando o vendedor devolver
  por fora ou a Manto decidir não cobrar).~~ *(13/10, sexta rodada — Q8 = B: "Por enquanto nada.
  Mas precisa ficar anotado para negociação de quando a pessoa estiver saindo da empresa".)*
  **Ninguém dá baixa no sistema**: não há botão, endpoint nem prazo que feche o saldo; o acerto, se
  houver, é feito fora dele (premissa 28). O que o sistema faz é deixá-lo **anotado e fácil de
  achar**: a tela de Comissões ganha o bloco **"Saldos em aberto"**, que não depende do mês
  escolhido — por beneficiário, o saldo negativo aberto, desde que repasse ele existe e os
  descontos que o formaram (evento, motivo, valor, de que comissão paga sai), lido das próprias
  linhas (o ciclo negativo ainda não fechado e a linha de saldo a pagar). Financeiro e Superadmin
  veem o de todos; o vendedor, o dele (premissa 22). A lista sai das linhas, **não** do seletor de
  vendedores da tela, que só mostra quem tem o papel Comercial (`financeiro_read.py:586-593`):
  quem sai da empresa e perde o papel some do seletor, mas o saldo dele continua no bloco. O ciclo
  negativo de quem não tem mais repasse fica aberto onde está (ninguém precisa "Fechar com saldo"
  todo mês); a guarda de "o saldo não pode ser pulado" (acima) continua valendo se ele voltar a
  ter comissão.

### Parte 5 — a comissão EducaManto pela data de realização (1e-Q6 — 13/10, quinta rodada)

- **A regra.** A comissão do evento EducaManto vale pela **data de realização**: entra no ciclo do
  mês em que o evento acontece e é paga no repasse do dia 5 do mês seguinte (evento em 01/10 →
  05/11), seja qual for a data de venda. Na comum continua a data de venda (1b-Q13).
- **O que já é assim.** A comissão do **responsável** EducaManto já nasce com `payable_from` = dia do
  evento (`comissoes_ops.py:841-846`, feature 109) e acompanha o show remarcado (`:858`); a Planilha
  do mês X paga no dia 5 o ciclo de X−1 (seção 2). Este item fixa isso como regra escrita
  (`docs/04`) e prova no verify (cenário 39), sem código novo para ela — e confere que as peças
  novas não a quebram: a parte 1 não muda o ciclo de ninguém; a parte 3 não age em EducaManto
  (1e-Q1); o saldo da parte 4 nasce no ciclo seguinte ao fechado, não no do evento.
- **As exceções que continuam.** O **desconto** de uma comissão EducaManto já paga (cancelamento,
  troca de tipo para fora) entra no primeiro repasse aberto, como todo desconto (D14) — é desconto,
  não a comissão do evento. A comissão do responsável que nasce de uma **troca de tipo para
  EducaManto** (2b-Q10 = C, "recebe no próximo repasse") espera a realização quando o show ainda
  não aconteceu — o que a 1b já faz com a linha nova positiva EducaManto do cancelado ("senão o
  responsável receberia antes da data original"); se o show já passou, vai ao primeiro repasse
  aberto. Evento de vários dias: a data do 1º dia (a do principal, `event.start_at`), como hoje
  (premissa 24).
- **A taxa EducaManto** fica como está até o repensar (parte 2, premissa 20).
- **O vendedor do evento EducaManto.** A resposta fala da comissão "tanto do vendedor quanto do
  [responsável]", e hoje o vendedor do evento EducaManto **não recebe comissão pelo sistema** (seção
  2). ~~Criar uma é dinheiro novo, não leitura: é a **Q7** [...] Até a resposta, o desenho não cria
  comissão de vendedor no EducaManto.~~ *(13/10, sexta rodada — Q7 = B, com a 2b-Q4: "esse
  acréscimo do vendedor é a comissão do vendedor".)* A comissão do vendedor no EducaManto é o
  **acréscimo** que ele põe na calculadora EducaManto ("se é vendido com zero de comissão ali, ele
  vai receber zero"); o responsável segue com os 5% do lucro; a regra inteira "a gente vai decidir em
  breve" (o repensar, 1e-Q1). Quem faz o quê:
  - **A 2b constrói a linha**: o evento criado da página leva o acréscimo como comissão do
    vendedor do evento (plano 2b, Q4), e a linha nasce com `payable_from` = dia do evento (o 1º dia
    do grupo, premissa 24), como a do responsável; sem acréscimo, sem linha. É uma **segunda**
    linha positiva da venda no mesmo evento: `_comissao_existente` (`:776-801`) e a reconciliação
    da 1b passam a separar a linha por beneficiário (como a 1b já faz no cancelado com troca de
    vendedor) — +3 a 5 tarefas em quem subir **depois**: na ordem A (`ENCAVALAMENTO.md`, 1e na
    noite 4½, 2b depois), é a 2b (seção 9).
  - **Este item a mostra e lhe aplica a data de realização**: na tela de Comissões a linha aparece
    para o vendedor (beneficiário), com o rótulo "Comissão EducaManto — acréscimo do vendedor" e
    "paga no repasse do dia 5 do mês seguinte ao evento"; a regra escrita no `docs/04` (acima) cobre
    as duas linhas; a parte 1 (registro, trava, desfazer) vale para ela como para toda linha paga.
    Se a 2b subir **antes** deste item, o cenário 39 confere as duas linhas; se depois, o verify da
    2b confere a do vendedor contra a regra daqui.
  - ~~**Fora do acerto** (parte 3, premissa 27): a linha do vendedor não segue a venda — é o valor
    posto "na hora da venda, na calculadora" —, então "a venda que sobe" não a mexe; e o acréscimo
    corrigido depois de pago também não gera diferença até o repensar, como toda a comissão
    EducaManto (1e-Q1).~~ ~~*(Conferência da sexta rodada.)* **No acerto ou fora é a Q9**, aberta:
    [...] com a B (recomendada) a diferença vai ao próximo repasse, como em toda venda; com a A,
    nada até o repensar. [...] O ramo da linha do vendedor no acerto é da 2b (+1 a 2), que a
    cria.~~ *(13/10, sétima rodada — Q9 = A.)* **Fora do acerto**, como a do responsável, até o
    repensar: antes de paga, a linha a pagar acompanha a venda na mesma proporção (2b-Q12 = B; a
    2b grava, o resync das telas a mantém, como toda linha a pagar); depois de paga, fica como foi
    paga — nem a venda que sobe nem o acréscimo corrigido para mais geram "Diferença de venda".
    Não há ramo novo: a parte 3 não age no evento EducaManto com responsável. A trava (parte 1)
    protege a linha paga; o desfazer da Q5 a devolve a "a pagar", e aí ela volta a acompanhar a
    venda; o cancelado segue a 1b (premissa 30).
  - *(13/10, sétima rodada — 2b-Q11 = A.)* **A comissão do vendedor sai da base dos 5% do
    responsável**: venda − BV − cachês − comissão do vendedor. A conta é da 2b
    (`_event_commission`, `comissoes_ops.py:669-678`); aqui ela chega pela função única, na conta
    de hoje do responsável (parte 1), na DRE (que já usa a conta do evento,
    `financeiro/routes.py:230`) e no `docs/04` (a regra escrita da parte 5 passa a citar a base
    nova). Com a comissão do vendedor já paga e a do responsável ainda a pagar, a base desconta o
    valor pago (premissa 29). E o fornecedor dos técnicos (2b-Q13) é uma vaga paga: o cachê dele
    está nos "cachês" e baixa os 5%; o Gasto Extra do evento continua fora da conta — como hoje.

**Contratos.** *(13/10, quarta rodada)* Um endpoint novo (o desfazer, parte 1); os outros mudam
por campo novo, opcional:

- `GET /api/financeiro/pagamentos` — item de comissão, `commission_lines[].tipo` ganha
  `"diferenca"` (e `commission_lines[].venda_de`, a data de venda do evento, opcional). *(Quarta
  rodada)* O ciclo misto sai em dois itens: o aberto com o id de hoje (`vendedor:AAAA-MM`) e o
  valor só das linhas não pagas; o pago com id de sufixo próprio, `status: "pago"`, `travado:
  true` e `pago_em`; o `POST …/pagamentos/set-status` e o `…/bulk-action` recusam o id do item
  travado (400 com o motivo). RBAC de hoje (Financeiro e Superadmin; os outros, 403). *(Quinta
  rodada)* `commission_lines[].tipo` ganha também `"saldo"` e `commission_lines[].motivo?`; o item
  de soma negativa vem com `saldo_negativo: true` e `amount` negativo; `set-status` com `"pago"`
  nesse item é o "Fechar com saldo" (liquida o ciclo e cria a linha de saldo, parte 4) — sem
  endpoint novo; `"no_banco"` nele → 400 (não há PIX a fazer).
- `GET /api/financeiro/comissoes` — entrada ganha `tipo: "diferenca"` e `venda_de?` (a data de
  venda do evento; só na linha de diferença, opcional — *conferência 13/10*); *(quarta rodada)*
  `valor_pago?`, `lote?` e `evento?: {pago, no_banco, a_pagar, conta_de_hoje,
  motivo_da_diferenca?}` (*quinta rodada*, Q4 = A: a `conta_de_hoje` vem para todo papel que vê a
  linha, o vendedor inclusive); *(quinta rodada)* `motivo?` e `desconta_de?` (a linha paga de onde
  o desconto sai: valor e data) nas linhas negativas; `descontos: [{…a entrada, evento,
  motivo}]` e `saldo_anterior?: {valor, lote_de_origem}` por vendedor no mês; `kpis` com
  `conta_de_hoje` e `descontos`; *(sexta rodada, Q8 = B)* `saldos_em_aberto?: [{beneficiario,
  valor, desde, descontos: […]}]`, independente do `month` (o vendedor recebe só o dele; nenhum
  endpoint de baixa). RBAC de hoje (`_can_view_vendas`, `financeiro_read.py:563-571`:
  Comercial vê só as próprias, sem ação; Financeiro e Superadmin gerenciam).
- *(Quarta rodada)* `POST /api/financeiro/comissoes/desfazer-pagamento` — novo: `{lote}` ou
  `{ids}`, `motivo` obrigatório; *(quinta rodada, Q5 = A)* **só o Superadmin** (Financeiro,
  Comercial e os outros, 403); desfaz só linhas `pago`; devolve as linhas e os valores desfeitos.
  Erro no envelope de `json_error`.
- *(Quarta rodada)* `GET/POST` das Configurações (`admin_config_read.py:35`,
  `admin_config_write.py:74-88`) — `default_commission_rate` continua; ganha
  `taxas_anteriores?: [{taxa, vigente_desde}]` na leitura. A escrita não muda de forma (a vigência
  é o dia da gravação).
- Tipos no TypeScript: o valor novo entra no `union` que a 1b cria; tela que não o conhece mostra
  o rótulo genérico "Comissão" (neutro, deploy cruzado).

**Frontend interno.** Rótulo e cor do tipo `diferenca` na Planilha (`PagamentosPage`) e em
Comissões (`ComissoesPage`), onde a 1b já desenha os tipos; na tela de Comissões, a coluna "Data
da venda" (`ComissoesPage.tsx:254`, `:438`) mostra `venda_de` quando existe. *(Quarta rodada)*
Comissões: o selo "Pago — R$ X em DD/MM" com cadeado na linha paga; o bloco do evento (Pago, No
banco quando houver, A pagar e a conta de hoje com o motivo da diferença — *quinta rodada*, para o
vendedor também); os cartões do topo com "Conta de hoje" e "Descontos" (o acumulado do mês); o
botão "Desfazer pagamento" (linha e lote) **só para o Superadmin**, com confirmação que diz "só
para pagamento marcado por engano", mostra o valor e pede o motivo. *(Quinta rodada)* O bloco
"Descontos e saldo" do vendedor no mês (evento, motivo em palavras, valor, de que comissão paga
sai, em que repasse é descontado; saldo trazido do mês anterior). Planilha: o item pago do ciclo
misto sem seletor de estado, com "pago em DD/MM"; *(quinta rodada)* o item de saldo negativo sem
PIX, com "Fechar com saldo"; rótulos dos tipos `saldo` e dos motivos nas `commission_lines`.
*(Sexta rodada)* Comissões: o bloco "Saldos em aberto" (Q8 = B), sem botão de baixa; o rótulo
"Comissão EducaManto — acréscimo do vendedor" na linha que a 2b cria (1e-Q7 = B).
Configurações (`AdminSettingsPage.tsx`): "vale para vendas a partir de hoje" no campo da taxa
padrão e a lista das taxas anteriores. Nenhuma tela nova.

**O que NÃO fazer.**

- Não descontar quando a venda desce (B; o pago a mais do 405 e os futuros ficam com o vendedor).
  O cancelamento continua descontando, pela 1b (D14).
- Não pagar diferença do passado: nada de lista, conferência ou lançamento do que existe no dia da
  entrega (1b-Q7, 3a-Q3); o marco existe para isso.
- Não reescrever linha paga nem no banco, nem mudar a data de venda do evento.
- Não mudar **qual** ciclo cada liquidação pega nem a expressão do ciclo (feature 267): a parte 1
  só restringe as linhas pelo estado de origem e grava o registro; o piso da diferença sobe sozinho
  quando a linha do acerto aparece liquidada. *(13/10, quarta rodada: dizia "não mexer em
  `liquidar_periodo` nem em `pay_seller_month`" — o pedido de 13/10 exige mexer nos dois.)*
- Não reescrever a data de pagamento das 80 linhas recarimbadas nem nada do que já foi pago antes
  da entrega (o passado fica quieto; premissa 18).
- Não incluir a comissão EducaManto no acerto (1e-Q1); não mexer na taxa EducaManto (premissa 20 —
  *quinta rodada*: a Q6 respondeu pela data de realização, não pela taxa); não mudar o ciclo da
  comissão EducaManto, que já é o da realização (parte 5); ~~não criar comissão de vendedor no
  EducaManto antes da Q7~~ *(sexta rodada)* não construir aqui a linha do vendedor no EducaManto
  (é a 2b, 1e-Q7 = B) ~~nem pô-la no acerto (premissa 27)~~ ~~*(conferência da sexta rodada: se ela
  entra no acerto é a Q9; o ramo, se entrar, é da 2b)*~~ nem pô-la no acerto (*sétima rodada*, Q9 =
  A: depois de paga, não muda até o repensar — sem "Diferença de venda" para ela, aqui ou na 2b);
  não inventar comissão em percentual para o vendedor do EducaManto (sem acréscimo, zero); não
  calcular aqui a base dos 5% (é a 2b, 2b-Q11 = A: este item só a lê pela função única) nem pôr
  o Gasto Extra nela (2b-Q13).
- *(Quinta rodada)* Não criar desconto em evento vivo (parte 4 só mostra e leva o saldo adiante);
  não limitar o desconto por mês; não pôr a linha de saldo num evento; não deixar o desfazer com
  outro papel que não o Superadmin. *(Sexta rodada, Q8 = B)* Não criar baixa, perdão ou prazo que
  feche o saldo negativo — nem botão, nem endpoint, nem rotina.
- Não dar data retroativa à taxa padrão nova (1e-Q2: vale "a partir desse dia").
- Não mover comissão de uma pessoa para outra (troca de tipo é a 2b-Q10; troca de vendedor,
  premissa 8).
- Não corrigir aqui a taxa e o vendedor abertos à Comercial na tela nova (seção 2): é hotfix à
  parte, com regra que o dono confirma (seção 9).
- Não avisar no sino: a Planilha mostra a linha, o histórico do evento registra (premissa 7).
- Não "limpar" o Jinja de Comissões nem o `set_commission_status` (`docs/decisoes/PARADA_REMOCAO_JINJA.md`).

## 5. Arquivos a tocar

**Backend**

| Arquivo | Motivo |
|---|---|
| `app/financeiro/comissoes_ops.py` | O ramo da linha liquidada em `_sync_commission_payment` (`:865`); `acertar_comissao_paga` (trava da linha do evento, base de hoje × piso, chama a reconciliação da 1b; cancela o acerto pendente quando não sobra linha liquidada; não age em EducaManto); o piso em base (marco, alvo da 1b ÷ taxa, base coberta pelo acerto liquidado, base do satélite no agrupamento); o tipo `diferenca` no `tipo_da_linha` da 1b; `venda_de` na entrada de Comissões (`CommissionEntry`, `:46-60`; `_to_entry`, `:343-355`). *(Quarta rodada)* `liquidar_periodo` (`:219-251`): linhas pelo estado de origem, nunca `pago`; `with_for_update`; grava `valor_pago`, `liquidada_por_id`, `lote` e o marco do primeiro pagamento; `pay_seller_month` (`:487-559`) grava o mesmo; `desfazer_pagamento` (novo); a guarda da linha liquidada (`before_flush`); `valor_pago`, `lote` e o resumo por evento na entrada; `taxa_padrao_em(data)` e `_get_commission_rate` (`:590-596`) pela data de venda; a docstring do resync (`:880-884`). *(Quinta rodada)* `desfazer_pagamento` só do Superadmin, que também cancela a linha de saldo do lote desfeito; o fechamento com saldo na liquidação (`liquidar_periodo` com soma negativa: liquida o ciclo e cria a linha `motivo = "saldo"` no ciclo seguinte); `_pending_reversals_query` (`:324-340`) deixa a linha de saldo de fora; `motivo` gravado nas linhas que este item cria (`diferenca_de_venda`, `saldo`); a conta de hoje com o motivo da diferença, os descontos e o saldo anterior por vendedor e os `kpis` novos na entrada da tela; `tipo_da_linha` com `saldo`. *(Sexta rodada)* A consulta dos saldos em aberto por beneficiário, fora do recorte do mês (Q8 = B); o acerto não age na linha do responsável EducaManto (1e-Q1); ~~na do vendedor, a Q9 (com a B, o ramo é da 2b)~~ *(sétima rodada)* nem na do vendedor (Q9 = A): a exclusão é pelo evento EducaManto com responsável, sem ramo por linha; o motivo "comissão EducaManto já paga — não muda até a regra ser repensada" no resumo por evento. A base dos 5% sem a comissão do vendedor (2b-Q11 = A) é da 2b, em `_event_commission` (`:669-678`); aqui nada muda além de lê-la pela função única. |
| `app/models.py` | Modelos do marco (`comissao_marcos`) e do histórico da taxa (`taxas_de_comissao`), ao lado de `CommissionPayment` (`:946-986`); `CommissionPayment` ganha `valor_pago`, `liquidada_por_id`, `lote` e *(quinta rodada)* `motivo` (conjunto fechado, parte 4); o docstring (`:947-957`) ganha a linha de diferença, o registro e a trava. |
| `migrations/versions/<id>_comissao_pagamento_travado.py` | Escrita à mão, aditiva: duas `create_table`, quatro `add_column` (nulos — *quinta rodada*: mais `motivo`), o preenchimento `valor_pago = amount` nas linhas `pago`/`no_banco`, o de `motivo` nas linhas negativas que já existirem (pela marca da 1b na nota; `exclusao` nos estornos órfãos) e a linha inicial do histórico da taxa; `downgrade` derruba tudo; `down_revision` = o head do dia (depois da 1b). |
| `app/constants.py` | A marca da nota do acerto (molde `NOTA_CICLO_VALOR_TARDIO`) e o rótulo "Diferença de venda". |
| `app/calendar/group_ops.py` | `agrupar` (`:147-201`; o laço dos satélites em `:173-183`): o piso do principal soma a base da comissão liquidada própria dos satélites (seção 4, "No agrupamento"), pela mesma injeção de `sincronizar_comissao`. |
| `app/calendar/routes.py` | *(Quarta rodada)* O card financeiro do evento (`:1721-1723`) lê a taxa pela função (data de venda). A reescala no `_handle_update_comercial` saiu (piso em base). Nada se "limpa". |
| `app/admin/config_ops.py` | *(Quarta rodada)* Ao mudar a taxa padrão (`:33-36`), grava a linha do histórico com vigência no dia; a da EducaManto (`:43-48`) fica como está (premissa 20 — *quinta rodada*: a Q6 não decidiu a taxa). A reescala do piso saiu. |
| `app/api/admin_config_read.py` | `taxas_anteriores` na leitura (`:35`). |
| `app/api/agenda_read.py` | `_compute_kpi` (`:356-367`) lê a taxa pela função (data de venda), não a padrão de hoje com reserva de 2. |
| `app/api/agenda_write.py` | `api_set_acrescimos` (`:1465-1502`) sincroniza a comissão antes do commit — se a 3a (B6) ainda não o fez. |
| `app/financeiro/routes.py` | *(Quarta rodada)* `_build_commission_items` (`:904-961`): o ciclo misto em dois itens (além do que a 1b faz: `commission_lines`, predicado); `set_payment_status` (ramo de comissão, `:1120-1138`) e `_bulk_set_commission_period` (`:1300-1320`) recusam o id do item pago; `set_commission_status` (`:1549-1568`) ganha o gate da Q5 (*quinta rodada*: só o Superadmin, e a saída de `pago` recusada no Jinja, que não pede motivo). *(Quinta rodada)* O builder marca o item de soma negativa (`saldo_negativo`) e o "Pago" dele vira o "Fechar com saldo"; as `commission_lines` levam `motivo`. *(Conferência da quinta rodada)* `set_payment_status` e `_bulk_set_commission_period` recusam "Pago"/"No banco" no item de um vendedor com ciclo anterior negativo aberto. Nada se apaga. |
| `app/api/financeiro_read.py` | `api_financeiro_comissoes` (`:548-595`): `valor_pago`, `lote`, resumo por evento com a `conta_de_hoje` para todo papel que vê a linha (Q4 = A); *(quinta rodada)* `descontos`, `saldo_anterior` e os `kpis` novos; *(sexta rodada)* `saldos_em_aberto`, independente do mês e do seletor de vendedores (`:586-593`, só quem tem o papel Comercial). |
| `app/api/financeiro_write.py` | O estado do item (`:76-97`) e a ação em massa (`:198-221`) recusam o id do item pago; `POST /api/financeiro/comissoes/desfazer-pagamento` (novo, só o Superadmin — Q5 = A —, motivo obrigatório); *(quinta rodada)* o `set-status` com `"pago"` no item de saldo negativo fecha com saldo, `"no_banco"` nele → 400; *(conferência)* "Pago"/"No banco" no item de um vendedor com saldo anterior aberto → 409. |

**Frontend interno** — `pages/PagamentosPage.tsx` (rótulo do tipo `diferenca` nas
`commission_lines`; *quarta rodada* — o item pago do ciclo misto sem seletor de estado),
`pages/ComissoesPage.tsx` (rótulo; a coluna "Data da venda" com `venda_de`; *quarta rodada* — o selo
do pago com cadeado, o bloco Pago / A pagar / conta de hoje do evento, o "Desfazer pagamento"),
`pages/AdminSettingsPage.tsx` (*quarta rodada* — "vale para vendas a partir de hoje" e as taxas
anteriores), os tipos do financeiro e de configuração em `lib/` (`pagamentos.ts`, `adminConfig.ts`
e o da tela de Comissões: o valor novo no `union` da 1b, `venda_de`, `valor_pago`, `lote`,
`evento`, `travado`, `taxas_anteriores`, opcionais) e o hook do desfazer. *(Quinta rodada)*
`ComissoesPage.tsx` também: a conta de hoje para o vendedor, os cartões "Conta de hoje" e
"Descontos", o bloco "Descontos e saldo" e o "Desfazer pagamento" só para o Superadmin;
*(Sexta rodada)* `ComissoesPage.tsx`: o bloco "Saldos em aberto" e o rótulo da linha do acréscimo
do vendedor no EducaManto; nos tipos, `saldos_em_aberto`.
`PagamentosPage.tsx`: o item de saldo negativo com "Fechar com saldo"; nos tipos, `motivo`,
`desconta_de`, `descontos`, `saldo_anterior`, `saldo_negativo` e o tipo `saldo`.

**Scripts** — `marcar_comissoes_pagas.py` (pasta escolhida no `/speckit-plan`; modo de teste por
padrão; `--execute` grava o marco; o dono roda no Shell do Render na noite do deploy) e
`specs/NNN-…/verify_NNN.py`.

**Docs** — `docs/04` (invariante: comissão paga nunca é reescrita; a de evento vivo nunca fica
abaixo do piso; a diferença positiva nasce no primeiro repasse aberto de quem recebeu; a negativa
não nasce fora do cancelamento e do corte da 1b; o marco da entrega; *quarta rodada* — o valor pago
gravado e travado, o lote que nunca toca linha paga, o desfazer só pelo Superadmin e só para o
pago por engano, a taxa da data de venda; *quinta rodada* — o desconto que não cabe no repasse
vira saldo do vendedor no ciclo seguinte, todo desconto tem motivo, e a comissão EducaManto vale
pela data de realização, paga no dia 5 do mês seguinte ao evento; *sexta rodada* — a do
responsável e a do vendedor, que é o acréscimo da calculadora; o saldo negativo não tem baixa no
sistema e fica em "Saldos em aberto"; *sétima rodada* — as duas comissões EducaManto, depois de
pagas, não mudam até o repensar (1e-Q1 e Q9 = A); a base dos 5% sem a comissão do vendedor
(2b-Q11 = A) e sem o Gasto Extra (2b-Q13) é escrita pela 2b, e este item só a cita); `docs/01` (tabelas e colunas
novas; tipo
`diferenca` nos payloads; `PUT …/acrescimos` sincroniza; o endpoint do desfazer; o item partido);
`docs/02` (Planilha e Comissões: a linha "Diferença de venda", o item pago travado, o bloco por
evento; Configurações: a vigência da taxa); `docs/05` também risca "o lote da Planilha regrava
comissão já paga" se a 1b o tiver registrado; `docs/03` (entrada no topo + índice); `docs/05` (risca a dívida
"comissão paga que não acompanha a venda", que a 1b registra com dono 1e; registra, se o hotfix
da seção 9 ainda não tiver subido, a taxa e o vendedor do evento abertos à Comercial na tela nova;
a coluna "Data da venda" do Jinja de Comissões com a data do repasse). `docs/02` também: a coluna
"Data da venda" de Comissões mostra a data de venda do evento na linha de diferença.

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), com `hoje` injetado (dias 2 e 10 do mês, como na
1b). Eventos semeados (nunca `EventRole` com personagem inventado); escrita conferida por conexão
separada (hotfix 257); login só por `POST /api/auth/login`; requisições fora do `app_context()`.

| # | Cenário | Esperado | Deve falhar? |
|---|---|---|---|
| 1 | Comissão paga de 100 (venda 4.000); a aba Comercial sobe a venda para 4.400 | linha `a_pagar` +10, `original_id` na paga, `seller_id` de quem recebeu, `sale_date = payable_from =` primeiro repasse aberto; a paga intacta; `EventLog` "Sistema" | não |
| 2 | O 1 com `hoje` no dia 2 (repasse do mês anterior ainda por sair) e no dia 10 | dia 2 → ciclo M−1; dia 10 → M (a régua da 1b) | não |
| 3 | Venda desce de 4.000 para 3.600 depois do repasse | nada nasce; a paga intacta | não |
| 4 | Desce para 3.600 e depois sobe para 4.400 | +10, não +20 | não |
| 5 | Sobe para 4.400, desce para 4.200 antes do repasse, depois para 3.900 | a linha vai a 5 no lugar (mesma data); depois é cancelada (nunca `a_pagar` de R$ 0,00) | não |
| 6 | O acerto de 10 é liquidado na Planilha (`liquidar_periodo`); a venda sobe para 4.800 | +10 numa linha nova, no repasse seguinte; o piso subiu (base 4.400) sem código de piso na liquidação | não |
| 7 | Gravar de novo a aba Comercial sem mudar nada, depois do 1 | nada muda (idempotente); `_comissao_existente` não toma o acerto pela comissão do evento | não |
| 8 | Marco: o caso do 311 semeado (pago 190, devido 226,25), marco gravado; gravação sem mudar o valor; depois venda 9.500 | nada; depois +11,25 (só a subida depois do marco) | não |
| 9 | Regra desligada: tabela do marco vazia, venda sobe | nada nasce (o `:865` de hoje) | não |
| 10 | O comando do marco em modo de teste e com `--execute` | o teste não escreve (retrato antes e depois); o `--execute` grava uma linha por evento vivo com comissão comum liquidada, `piso_base = max(Σ liquidado ÷ taxa, base de hoje)` (taxa 0% → base de hoje); nenhuma EducaManto; rodar duas vezes não duplica | não |
| 11 | BV que diminui pelos Acréscimos (`PUT …/acrescimos`), comissão paga | a diferença nasce na mesma requisição | não |
| 12 | Orçamento reaplicado (273) que sobe a venda | a diferença nasce | não |
| 13 | Taxa do evento sobe de 2,5 para 3 (aba Comercial, como Superadmin), venda igual; depois a venda sobe de 4.000 para 4.400 | nada na taxa (1e-Q2); na subida, **+12,00** ((4.400 − 4.000) × 3%) | não |
| 14 | *(Quarta rodada)* Taxa padrão muda de 2,5 para 3 em Configurações (`hoje` = 13/10); eventos com data de venda 12/10 (um pago, um a pagar) e 13/10 (a pagar); abre-se a Planilha; grava-se o pago sem mudar a venda | a paga e a a pagar de 12/10 ficam a 2,5% (o resync não as mexe); a de 13/10 vai a 3%; nenhuma diferença; o histórico ganha a linha de 13/10 com o autor; duas mudanças no mesmo dia → vale a última; mutação contra a `main` (lá a a pagar de 12/10 sobe) | não |
| 15 | *(Quarta rodada)* EducaManto com comissão paga; um cachê cai depois (o lucro sobe — *sétima rodada*: também o da vaga paga do fornecedor dos técnicos, 2b-Q13) e se abre a Planilha; a venda dela sobe pela aba Comercial | nada nasce nos dois (1e-Q1: fora até ser repensada); a paga intacta | não |
| 16 | Vendedor trocado depois do repasse (pela aba Comercial do React, como **Comercial** — hoje aceito, seção 2); depois a venda sobe | diferença para quem recebeu; nada para a vendedora que se pôs no evento (premissa 8; a Q3 saiu na conferência de 13/10) | **sim** (a troca não leva dinheiro) |
| 17 | Tipo trocado (comum ↔ EducaManto) depois do repasse | nada desta regra (é a 2b-Q10) | não |
| 18 | Evento cancelado depois de um acerto pago | a reconciliação da 1b conta o acerto como liquidado: o desconto do retido inclui a diferença paga (D14); a guarda do cancelado no sincronismo continua valendo | não |
| 19 | Venda simbólica com comissão de R$ 0,00 paga que ganha o valor real | a comissão nasce como hoje (299, R42), não como diferença | não |
| 20 | Planilha (API e Jinja) e Comissões (API) do mês do acerto | o item do vendedor soma o acerto; `commission_lines` com `tipo: "diferenca"`; Comissões com `tipo` e `ciclo`; o mês da venda, já pago, não muda nem reabre | não |
| 21 | RBAC: Comissões como Comercial que não é o vendedor; Planilha como Comercial | só as próprias; 403 | **sim** |
| 22 | Regressão main × branch: retrato de todas as linhas de comissão do espelho e dos itens de comissão das Planilhas de junho a dezembro, antes e depois de abrir as telas | nenhuma linha nasce, muda ou é cancelada fora dos eventos do verify — 270, 294, 311 e 405 ficam como estão | não |
| 23 | Os cenários **9, 38 e 42b** do verify da 1b, de novo, com esta regra ligada | o corte de um dia (paga intacta, ajuste no primeiro repasse aberto) não gera acerto em dobro: depois do corte o piso é o alvo dela; nova subida paga só a diferença sobre ele; com o ajuste −25 do corte ainda a pagar, a subida de +10 deixa **uma** linha de −15 (o líquido) | não |
| 24 | *(Conferência 13/10)* Concorrência: duas sessões gravam o mesmo evento pago ao mesmo tempo (aba Comercial com venda maior e `PUT …/acrescimos`), em threads com conexões separadas | **uma** linha de acerto, com o valor da última gravação; mutação: sem a trava da linha do evento nascem duas | não |
| 25 | *(Conferência 13/10)* Agrupamento: principal com comissão paga de 100 (venda 4.000) e um dia avulso com comissão própria paga de 50 (venda 2.000) é agrupado nele; a venda do principal sobe para 6.000 | nada nasce (o piso do principal passou à base 6.000); subindo depois para 6.400, +10 | não |
| 26 | *(Conferência 13/10; quarta rodada)* Desfazer pagamento pelo caminho da Q5: com +10 a pagar, a original é desfeita (`POST …/desfazer-pagamento`); variante com o "Alterar status" do Jinja como Superadmin (*quinta rodada*: recusado — o Jinja não pede motivo; o acerto fica como estava); variante com o acerto já pago | o acerto a pagar é cancelado e a original volta a acompanhar a venda (110); na variante do acerto pago, conforme o `/speckit-plan` (seção 4) — nunca 120 para um devido de 110 | não |
| 27 | *(Conferência 13/10)* Tela de Comissões (API) do vendedor no mês do repasse | a linha de diferença aparece nesse mês, com `venda_de` = data de venda do evento e a coluna "Data da venda" mostrando essa data, não a do repasse | não |
| 28 | *(Conferência 13/10)* RBAC de escrita: Comercial tenta liquidar o acerto (`POST /api/financeiro/comissoes/pagar-mes`, `financeiro_write.py:329-339`; `POST /api/financeiro/pagamentos/set-status`) | 403; o acerto continua `a_pagar` (conferido por conexão separada) | **sim** |
| 29 | *(13/10, quarta rodada — o defeito de hoje)* Ciclo do vendedor descartável com 3 linhas pagas (data D1) e 1 a pagar que entra depois (o caso de maio do espelho); marcar o item da Planilha "No banco", depois "Pago" (API e Jinja, estado do item e ação em massa) | as 3 pagas intactas — estado, `paid_at` = D1, `amount` e `valor_pago` (conexão separada); só a nova vai a `no_banco` e depois a `pago`, com `valor_pago`, autor e lote; mutação contra a `main`: lá as 3 vão a `no_banco` com a data apagada e voltam com a data do segundo clique | não |
| 30 | *(Quarta rodada)* O mesmo ciclo misto na Planilha (API e Jinja) | dois itens: o pago (valor das 3, `pago_em` D1, `travado`, sem seletor) e o aberto (valor **só** da nova, id `vendedor:AAAA-MM`); ciclo inteiro pago ou inteiro aberto = um item, igual à `main`; os totais por estado da Planilha somam igual à `main` | não |
| 31 | *(Quarta rodada)* "Não pago" no item aberto com uma linha `no_banco` e o item pago ao lado | a `no_banco` volta a `a_pagar` com `valor_pago` limpo; nenhuma paga muda; `set-status` e `bulk-action` com o id do item pago → 400 com o motivo | não |
| 32 | *(Quarta rodada)* A trava: com uma linha paga na sessão, tentar mudar `amount`, `seller_id`, `sale_date`, `payable_from`, `valor_pago` ou o estado por código (o ramo `a_pagar` de `_sync_commission_payment` forçado, o "Alterar status" do Jinja tirando a linha de `pago`, de qualquer papel — Q5 = A, quinta rodada) | a gravação é recusada e nada muda (conexão separada); soltar o `event_id` na exclusão do evento passa | **sim** |
| 33 | *(Quarta rodada; quinta: Q5 = A)* Desfazer pagamento como Superadmin, por lote e por linha, com motivo; sem motivo; como Financeiro e como Comercial; "Alterar status" do Jinja tirando linha de `pago` | linhas do lote (e só elas) voltam a `a_pagar`; auditoria com valor, lote, autor e motivo; `EventLog` no evento; sem motivo → 400; Financeiro e Comercial → 403 e nada muda; o Jinja recusa a saída de `pago` (conexão separada) | **sim** (as quatro últimas) |
| 34 | *(Quarta rodada)* "Pagar Mês" da tela de Comissões | grava `valor_pago`, autor e lote nas linhas que liquida; a data só nelas | não |
| 35 | *(Quarta rodada)* Tela de Comissões (API) como Superadmin e como o vendedor, num evento com uma linha paga de 100, uma diferença a pagar de 10 e venda que depois desceu | `evento: {pago: 100, no_banco: 0, a_pagar: 10}` nos dois (marcada a diferença "No banco": `{pago: 100, no_banco: 10, a_pagar: 0}` — nunca somada ao pago); *(quinta rodada, Q4 = A)* a `conta_de_hoje` (com o motivo "a venda baixou depois do pagamento — não se desconta") nos dois; os `kpis` do mês com `conta_de_hoje` e `descontos`, e reabrir a tela depois de mudar a venda mostra a conta nova (tempo real); o vendedor pedindo outro vendedor (ou evento de outro) não recebe nada dele | **sim** (o vendedor de fora) |
| 36 | *(Quarta rodada)* Migration contra um dump fresco: `upgrade` e `downgrade`, e a regressão do 22 depois | `valor_pago = amount` nas 142 pagas, nada mais muda; o histórico com uma linha (2,5%) anterior à primeira venda; `downgrade` volta ao esquema da `main` | não |
| 37 | *(Quarta rodada)* Taxa pela data de venda nas leituras: o card financeiro do evento (API e Jinja), a DRE e o pipeline de vendas, num evento vendido antes de uma mudança da padrão | os quatro mostram a taxa da data de venda, igual à da linha de comissão | não |
| 38 | *(Quarta rodada)* Evento sem data de venda, cadastrado antes da mudança da padrão | a taxa da data de cadastro (São Paulo) | não |
| 39 | *(Quinta rodada, 1e-Q6 — era o da taxa EducaManto pela data de venda, que saiu com a resposta)* EducaManto com responsável: venda em 20/09, show em 01/10; depois o show remarcado para 02/11; Planilha de outubro, novembro e dezembro (API e Jinja) | a comissão do responsável não aparece no repasse de 05/10 (data de venda), aparece no de 05/11 (ciclo de outubro) e, remarcado o show, passa ao de 05/12; ~~nenhuma linha de vendedor no evento (até a Q7)~~ *(sexta rodada, Q7 = B)* com a 2b no ar e acréscimo de R$ 1.500 na página: a linha do vendedor (R$ 1.500) segue o mesmo ciclo, aparece na tela de Comissões do vendedor e a do responsável na dele; sem acréscimo, nenhuma linha de vendedor; subindo a venda depois das duas pagas, ~~nada nasce na do responsável (1e-Q1) e, na do vendedor, o que a Q9 decidir (com a B, a diferença no próximo repasse; *conferência da sexta rodada*, era "nada em nenhuma", premissa 27)~~ *(sétima rodada, Q9 = A)* **nada nasce em nenhuma das duas** (1e-Q1 e Q9), e corrigir o acréscimo para mais depois de paga também não gera linha; as duas pagas intactas (conexão separada); a conta de hoje de cada uma mostra a diferença com o motivo "comissão EducaManto já paga — não muda até a regra ser repensada"; mutação: com a exclusão só da linha do responsável, nasce uma "Diferença de venda" para o vendedor. Variante (premissa 29): a do vendedor paga e a do responsável ainda a pagar, a venda sobe 10% → a do vendedor fica como foi paga e a base do responsável sobe pela subida inteira (a base desconta o valor pago do vendedor, 2b-Q11 = A) — se a 2b subir depois, estas variantes vão ao verify dela; a taxa EducaManto é a da configuração do dia (premissa 20) | não |
| 40 | *(Quinta rodada, parte 4)* Vendedor com comissão de 100 no ciclo e um desconto de −300 (cancelamento, da 1b) no mesmo ciclo; Planilha (API e Jinja) e Comissões | item "saldo negativo de R$ 200", `saldo_negativo: true`, sem PIX; "No banco" nele → 400; "Fechar com saldo" liquida as duas linhas num lote e cria **uma** linha −200, `motivo = "saldo"`, sem `event_id`, no 1º dia do ciclo seguinte; Comissões mostra o desconto com evento, motivo e a comissão paga de onde sai, e o saldo no mês seguinte com o lote de origem | não |
| 41 | *(Quinta rodada)* O 40 no mês seguinte com comissão de 150; depois de 250; *(conferência da quinta rodada)* variante: o ciclo negativo do 40 **não** é fechado e o Financeiro tenta "Pago" e "No banco" no item do mês seguinte (API e Jinja) | 150 − 200 → novo saldo −50 no ciclo seguinte; 250 − 50 → item de 200 a pagar; as `commission_lines` mostram comissão, desconto e saldo; na variante, 409 "feche antes o saldo de MM/AAAA" e nada muda (conexão separada) — mutação: sem a guarda, o mês seguinte é pago inteiro e o desconto fica para trás | não |
| 42 | *(Quinta rodada)* A linha de saldo e o resgate do estorno órfão da 1b: "Pagar Mês" de **outro** mês e a tela de Comissões no mês corrente | a linha de saldo não é liquidada por outro mês nem aparece duas vezes (só no ciclo dela); mutação: sem a exclusão em `_pending_reversals_query`, o "Pagar Mês" de outro mês a liquida | não |
| 43 | *(Quinta rodada)* Desfazer (Superadmin) o lote do "Fechar com saldo" antes e depois de a linha de saldo ser compensada | antes: as linhas voltam a `a_pagar` e a linha de saldo é cancelada; depois: recusado com o motivo (ou o que o `/speckit-plan` fixar) | não |
| 44 | *(Quinta rodada)* Motivo de cada desconto: os cenários da 1b de cancelamento, corte de dia, troca de vendedor do cancelado e correção de taxa, e a troca de tipo da 2b (quando subir), de novo com esta entrega | cada linha negativa sai com o `motivo` certo e aparece em "Descontos e saldo" com o evento; a migration preenche o motivo das linhas negativas que já existiam (os órfãos com `exclusao`) | não |
| 45 | *(Quinta rodada)* RBAC da parte 4: Comercial (vendedor A) pede os descontos do vendedor B; Comercial tenta "Fechar com saldo"; *(costura da quinta rodada)* cancelado com o vendedor trocado de A para B (1b, cenário 16c-i), aberto como A e como B | nada do B; 403 e o ciclo continua aberto (conexão separada); A vê a linha −90 dele, com o evento e o motivo, e o saldo que ela gera (o evento já é de B); B vê só a +18 dele; a conta de hoje do evento é 0 para A e 18 para B. Mutação: com o recorte pelo vendedor do evento, o desconto some da tela de A | **sim** |
| 46 | *(Sexta rodada, Q8 = B)* Vendedor com saldo negativo de −200 num ciclo de três meses atrás, sem comissão depois, e o papel Comercial tirado dele; tela de Comissões (API) aberta num mês qualquer como Superadmin, como Financeiro e como outro vendedor; procurar qualquer ação que feche o saldo | `saldos_em_aberto` traz o −200, desde o repasse dele, com os descontos que o formaram, em qualquer `month` (embora ele não esteja mais no seletor de vendedores); o outro vendedor não o recebe; nenhum endpoint nem estado do item zera o saldo sem compensação — a linha continua a pagar (conexão separada) | **sim** (o outro vendedor) |

Portões além do verify: `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados;
tela aberta (Planilha e Comissões com a linha "Diferença de venda", *quarta rodada* — o item pago
travado, o bloco por evento como Superadmin e como vendedor, o "Desfazer pagamento", e a taxa
padrão com a vigência nas Configurações; *quinta rodada* — a conta de hoje vista como vendedor, o
bloco "Descontos e saldo" e o item de saldo negativo da Planilha; *sexta rodada* — o bloco
"Saldos em aberto"; skill `manto-conferir-tela`); a migration ensaiada num
banco descartável com dump fresco, na ordem do `startCommand` (preenche linha existente);
nenhum e-mail novo; o `verify` da 1b inteiro e os de comissão anteriores (`verify_267`, `267b`,
`299`) de novo, porque o ramo mexido é o mesmo `_sync_commission_payment`.

## 7. Dúvidas de implementação (para o dono responder)

A sua resposta à 1b-Q12 fecha o principal: a venda que sobe depois da comissão paga gera a
diferença no próximo repasse, à vista na Planilha; a que desce não desconta; o passado fica
quieto; e a data de venda segue sendo a data da comissão (1b-Q13). Sobram dois pontos que a
resposta não diz, os dois sobre **o que conta como "a venda subiu"**. *(Conferência 13/10: havia
uma terceira, sobre para quem vai a diferença quando o vendedor é trocado; saiu porque a pergunta
que você respondeu já dizia — premissa 8.)* *(13/10, quarta rodada: a Q1 e a Q2 foram respondidas;
o seu pedido de gravar e travar o valor pago abriu duas, a Q4 e a Q5, sobre quem vê e quem
desfaz; e a Q2 junto com a Q1 abriu a Q6, sobre a taxa EducaManto até o repensar.)* *(13/10,
quinta rodada: Q4, Q5 e Q6 respondidas. A Q6 trouxe uma regra nova — no EducaManto vale a data de
realização — e falou de uma comissão do vendedor no evento EducaManto que hoje não existe: abriu a
Q7. As suas respostas sobre o saldo negativo numa comissão futura (1b-Q16 e 2b-Q10) abriram a Q8,
sobre o saldo de quem não tem mais comissão a receber.)* *(13/10, sexta rodada: Q7 e Q8
respondidas — nenhuma aberta.)* *(13/10, sétima rodada: a Q9, aberta na conferência da sexta
rodada, respondida A — nenhuma aberta.)*

### Q1 — Na comissão EducaManto, que é 5% do lucro do evento (venda − BV − cachês), a diferença também é paga quando o lucro sobe depois do repasse — inclusive quando é o cachê que diminui, e não a venda que sobe?

**Por que importa:** a comissão comum só muda com a venda e o BV; a da EducaManto muda também com
os cachês do elenco. Ela só é paga depois de o evento acontecer, então o caso típico é um cachê
corrigido depois do show (um artista que faltou, um cachê lançado a mais): o lucro sobe e o
responsável recebeu menos. A pergunta da 1b citava "na EducaManto, o cachê, que entra na conta
dela" entre as mudanças; a opção escolhida fala em "venda que sobe". Até 30/09 nenhuma comissão
EducaManto tinha sido paga, mas as duas a pagar (shows de 03/10 e 07/10) entram no repasse de
novembro, antes desta entrega — no dia em que ela subir já haverá caso —, e a 2b vai fazer o
EducaManto crescer. Incluir o cachê custa pouco: as telas da Planilha e de Comissões passam a conferir também
os EducaManto já pagos, sem mexer no casting.

**Recomendado:** Opção A — é a mesma régua ("pagar o que ficou devendo") aplicada à conta que a
comissão EducaManto já usa; separar a venda do cachê numa comissão sobre o lucro criaria uma
segunda conta só para o acerto.

| Opção | Descrição |
|---|---|
| A | Entra pela comissão inteira: lucro que sobe depois do repasse (venda que sobe, BV que cai ou cachê que cai) gera a diferença no próximo repasse do responsável; lucro que desce não desconta. |
| B | Entra só pela venda e pelo BV: cachê que muda depois do repasse não gera diferença. |
| C | A EducaManto fica fora: comissão EducaManto paga não muda. |

**Resposta do dono:** nenhuma das três — "Precisamos repensar sobre essa comissão no lucro." *(13/10/2026, quarta rodada)*

**Leitura:** a regra da comissão EducaManto (5% do lucro) vai ser repensada com você; até lá este item não cria acerto para ela (a comissão EducaManto paga fica como está), e o repensar vira conversa e item próprios.

**Consequência no plano:** a regra da diferença não age em EducaManto (seção 4, parte 3, "Quando age"); saíram o resync dos EducaManto pagos e a porta do cachê (seção 4, "As portas"), a frase da EducaManto em "Data" e o cenário 15 virou "nada nasce"; o marco não grava EducaManto; a taxa EducaManto ~~fica como hoje (premissa 20)~~ ~~segue a Q6, aberta (conferência da quarta rodada)~~ fica como hoje até o repensar (premissa 20 de volta — quinta rodada: a Q6 respondeu pela data de realização, não pela taxa); o repensar está na seção 9 como conversa e item próprios. O registro e a trava do valor pago (parte 1) valem para ela como para toda linha paga. _(13/10, sétima rodada)_ A conta sobre o lucro do título desta pergunta muda pela 2b, antes do repensar: com a **2b-Q11 = A** os 5% são sobre venda − BV − cachês − **comissão do vendedor**; com a **2b-Q13** o fornecedor dos técnicos entra como vaga paga (o cachê dele é "cachê" e baixa o lucro), e o Gasto Extra continua fora da conta. Nada disso mexe nesta resposta: a comissão do responsável, depois de paga, segue fora do acerto.

### Q2 — Quando a taxa de comissão muda depois do repasse — a do evento, na aba Comercial, ou a padrão de 2,5% nas Configurações —, isso também gera diferença, ou o acerto segue só a venda?

**Por que importa:** a comissão é taxa × venda; a sua resposta fala da venda que sobe. Dois fatos
pesam: (1) **nenhum** evento tem taxa própria — os 138 eventos com comissão paga usam a padrão; se
ela passar de 2,5% para 3%, cada um deles passaria a "dever" mais na primeira gravação seguinte,
mesmo os de meses atrás; (2) na tela nova do evento, por uma falha que já está em produção, o
campo "Taxa de comissão" fica aberto à Comercial, em qualquer evento, enquanto a tela antiga só
deixava o Superadmin mudar. Essa falha vai ser corrigida à parte (seção 9), porque já hoje mexe na
comissão ainda não paga; com as opções A e B, enquanto ela não for corrigida, uma vendedora
poderia subir a taxa depois do repasse e receber a diferença. A pergunta da 1b citava "taxa"
entre as mudanças; a opção escolhida fala da venda.

**Recomendado:** Opção C — é a leitura ao pé da letra de "venda que sobe" e evita o pagamento em
massa ao mudar o padrão. A taxa nova continua valendo para toda comissão ainda não paga, como
hoje. *(Conferência 13/10: a recomendação dizia que a C "tira o risco do campo aberto sem mexer em
quem pode editá-lo" — não tira: o campo aberto já mexe hoje na comissão a pagar. Saiu a opção D,
"B, e a taxa volta a ser só do Superadmin": quem mexe na taxa é o hotfix, não esta pergunta.)*

| Opção | Descrição |
|---|---|
| A | Toda subida da comissão conta, inclusive a da taxa — a do evento e a padrão (mudar o padrão gera diferença em todo evento com comissão paga que for gravado depois). |
| B | A taxa do evento, mudada à mão no evento, conta; a padrão das Configurações não (vale só para o que ainda não foi pago). |
| C | Taxa nunca gera diferença: o acerto segue só a venda (valor, BV, desconto; na EducaManto, conforme a Q1); taxa nova vale para o que ainda não foi pago. |

**Resposta do dono:** C, com regra nova — "Vou gerar um exemplo para entender como agir: um evento com data de venda 12/10 deve usar a comissão configurada no dia 12/10. Se a comissão muda dia 13/10, os eventos a partir desse dia usam essa taxa." *(13/10/2026, quarta rodada)*

**Leitura:** a taxa nunca gera diferença; e mais: a taxa de cada evento é a que estava valendo na data de venda dele. Mudar a taxa padrão só vale para vendas dali em diante — as vendas de antes, pagas ou não, ficam com a taxa antiga (hoje a comissão ainda não paga acompanha a taxa nova).

**Consequência no plano:** seção 4, parte 2 (histórico da taxa padrão com vigência no dia da mudança, a taxa lida pela data de venda em todos os leitores, a linha a pagar de venda antiga deixa de seguir a taxa nova); o piso da parte 3 passou a ser em base e a reescala do piso saiu; cenários 13, 14, 37 e 38; migration com a tabela do histórico (seção 10).

### ~~Q3 — Quando o vendedor do evento é trocado depois do repasse e, depois, a venda sobe, a diferença vai para quem recebeu a comissão ou para o vendedor que está no evento hoje?~~

*(Removida na conferência de 13/10, antes de chegar ao dono.)* Reabria o que a pergunta respondida
já dizia: o "Por que importa" da 1b-Q12, que acompanha a opção que o dono aceitou, diz "Nas que
acertam, a diferença vai para quem recebeu a comissão; trocar o vendedor depois do repasse não
move comissão de um para outro" (seção 1), e o plano 2b lê assim a 2b-Q10 ("lá a diferença vai
sempre para quem já recebeu"). A troca de **tipo** segue na 2b-Q10. Virou a premissa 8 — e ela
importa mais do que parecia: a tela nova deixa a Comercial trocar o vendedor de qualquer evento
(seção 2); com a diferença indo ao vendedor de hoje, isso viraria dinheiro.

### Q4 — Na tela de Comissões, o vendedor vê também a "conta de hoje" de cada evento (quanto a comissão daria hoje), ou só o que já foi pago e o que falta pagar? (nasceu da resposta de 13/10, quarta rodada)

**Por que importa:** você pediu que o pago e o não pago fiquem explícitos na tela de Comissões,
para o vendedor e para o Superadmin. Por evento, a tela vai mostrar **Pago** (o valor gravado no
pagamento), **No banco** (a transferência marcada que ainda não saiu, quando houver) e **A
pagar** — para o vendedor e para você, em qualquer opção abaixo. Um número a mais ajuda a
conferir: a **conta de hoje** (a taxa sobre a venda de hoje sem o BV). Ela difere de pago + no banco + a
pagar em três casos que a regra deixa assim de propósito: a venda
**baixou** depois do pagamento (não se desconta — 1b-Q12); a diferença de **antes da entrega**
(R$ 77,00 em três eventos, que você decidiu deixar quieta — 1b-Q7; num deles o vendedor veria
R$ 36,25 "faltando" que nunca vão ser pagos); e a **taxa própria** mudada depois do pagamento
(não gera diferença — Q2). Para você e o Financeiro é a conferência; para o vendedor pode virar
cobrança do que foi decidido não pagar. O vendedor continua vendo só os eventos dele, como hoje.

**Recomendado:** Opção B — o vendedor vê o que o seu pedido diz ("o que já foi pago e o que não
foi pago"), sem números que a regra decidiu não acertar; você e o Financeiro veem a conta de hoje,
com o motivo de cada diferença ao lado.

| Opção | Descrição |
|---|---|
| A | Todos veem também a conta de hoje (o vendedor só nos eventos dele), com o motivo quando ela é diferente de pago + no banco + a pagar. |
| B | O vendedor vê Pago, No banco e A pagar; a conta de hoje, com o motivo, só o Financeiro e o Superadmin. |
| C | Ninguém vê a conta de hoje na tela de Comissões — só Pago, No banco e A pagar; a conferência fica na DRE. |

**Resposta do dono:** A — "Sim, ele vê a conta de hoje. Vai acompanhando todo o acumulado em real time, aí ele pode checar se está tudo certo." *(13/10/2026, quinta rodada)*

**Leitura:** o vendedor vê também a conta de hoje dos eventos dele, com o motivo quando ela difere de pago + no banco + a pagar, e acompanha o acumulado em tempo real.

**Consequência no plano:** seção 4, parte 1 (a conta de hoje com o motivo para todo papel que vê a linha; "acumulado em tempo real" = os cartões do topo com a conta de hoje e os descontos, recalculados a cada abertura, sem cópia guardada), contratos (`conta_de_hoje` sem condição; `kpis`), Frontend e cenário 35 (o vendedor vê; o que deve falhar é o vendedor de fora); premissa 22. Tamanho igual.

### Q5 — Depois de marcada como paga, uma comissão pode voltar a "não paga"? Quem pode fazer isso? (nasceu da resposta de 13/10, quarta rodada)

**Por que importa:** hoje quem mexe na Planilha (Financeiro e Superadmin) volta a "não pago", num
clique, o mês inteiro do vendedor — inclusive o que já tinha sido pago —, e a abertura seguinte da
tela recalcula o valor pela venda de hoje: é por aí que "ele muda" (seção 2). A trava que você
pediu fecha esse caminho: os botões da Planilha não tocam mais no que já foi pago. Falta dizer se
**desfazer** um pagamento continua existindo e de quem é. Pela auditoria, o "Não pago" foi usado
oito vezes, sempre pelo Superadmin; duas para desfazer, segundos depois, um "pago" ou um "No
banco" clicado por engano. O "No banco" que volta a "não pago" (o PIX que não saiu) continua com
o Financeiro: o dinheiro não saiu.

**Recomendado:** Opção A — mantém o conserto do clique errado, nas mãos de quem decide dinheiro
(como você respondeu na 1c-Q8, "Superadmin apenas", e na 2a-Q5, "Somente superadmin"); e, desfazendo pelo clique
(o lote), volta exatamente o que aquele clique pagou, nunca o que foi pago antes.

| Opção | Descrição |
|---|---|
| A | Só o Superadmin desfaz, na tela de Comissões, um clique de pagamento inteiro ou uma linha, com motivo; o que tinha sido pago fica registrado no histórico; a linha volta a "a pagar" e a acompanhar a venda. |
| B | Financeiro e Superadmin desfazem, do mesmo jeito (clique inteiro ou linha, com motivo, registrado). |
| C | Ninguém desfaz: pago é definitivo; um pagamento marcado por engano se corrige com um desconto no próximo repasse do vendedor. |

**Resposta do dono:** A (lido) — "Pode virar não paga novamente, mas historicamente ela só pode ser marcada como paga e voltar para não pago caso tenha sido marcada como paga sem querer." *(13/10/2026, quinta rodada)*

**Leitura:** desfazer um pagamento continua existindo, mas só para corrigir um pagamento marcado por engano — o motivo é obrigatório e fica no histórico. Quem desfaz a resposta não diz; li como a recomendada (só o Superadmin, como em "Superadmin apenas" e "Somente superadmin"). Se o Financeiro também puder, diga.

**Consequência no plano:** seção 4, parte 1 (o desfazer só do Superadmin, com a confirmação dizendo "só para pagamento marcado por engano" e o motivo obrigatório; o "Alterar status" do Jinja passa a recusar a saída de `pago`, porque não pede motivo; o "No banco" que volta a "não pago" continua com o Financeiro — premissa 19), contrato do desfazer (403 para o Financeiro), cenário 33 determinado; seção 9: **o hotfix da trava do lote está liberado**, com o "Não pago" de linha paga só do Superadmin e o motivo gravado na auditoria. Tamanho igual.

### Q6 — Até o repensar da comissão EducaManto, a taxa dela (hoje 5% do lucro) também segue a data de venda, como você decidiu para a taxa padrão, ou continua como hoje, valendo a taxa do dia para o que ainda não foi pago? (nasceu da resposta de 13/10, quarta rodada — conferência)

**Por que importa:** você decidiu que "um evento com data de venda 12/10 deve usar a comissão
configurada no dia 12/10" (Q2) e que a comissão EducaManto vai ser repensada (Q1). As duas
respostas não dizem se a regra da data de venda vale também para a taxa EducaManto enquanto o
repensar não sai. Hoje, se a taxa EducaManto mudar nas Configurações, toda comissão EducaManto
ainda não paga — inclusive de shows vendidos antes — passa à taxa nova na abertura seguinte da
Planilha ou de Comissões (a mesma coisa que a Q2 mudou para a taxa padrão). Até 30/09 nenhuma
comissão EducaManto tinha sido paga e havia duas a pagar (shows de 03/10 e 07/10); a 2b vai fazer
o EducaManto crescer. A comissão já paga não muda em nenhuma opção, e nada aqui mexe na conta
sobre o lucro, que é do repensar.

**Recomendado:** Opção A — é a regra que você deu, sem exceção, e o repensar trata da conta sobre
o lucro, não de quando uma taxa nova passa a valer; custa uma coluna a mais no histórico das taxas
(~1 tarefa). Se o repensar trocar a regra, o histórico vai junto.

| Opção | Descrição |
|---|---|
| A | A taxa EducaManto também vale pela data de venda: mudá-la só alcança os shows vendidos dali em diante, pagos ou não. |
| B | A taxa EducaManto fica como hoje até o repensar: mudá-la alcança toda comissão EducaManto ainda não paga. |

**Resposta do dono:** nenhuma das duas, com regra nova — "A comissão do EducaManto precisa ser diferente. Exemplo: se um evento EducaManto foi realizado dia 1/10, a comissão desse evento (tanto do vendedor quanto do [responsável EducaManto]) deverá ser paga no dia 5 do mês seguinte." *(13/10/2026, quinta rodada)*

**Leitura:** no EducaManto a data que manda é a da **realização** do evento, não a de venda: a comissão do evento EducaManto — do vendedor e do responsável — entra no repasse do dia 5 do mês seguinte ao evento. A resposta não fala da taxa que vale quando ela muda; isso fica com o repensar da comissão EducaManto (1e-Q1).

**Consequência no plano:** conferido no código (seção 2, "EducaManto — quem recebe e quando"): a comissão do **responsável** já entra pelo mês da realização e é paga no dia 5 do mês seguinte (`comissoes_ops.py:841-846`) — para ela, a resposta é a regra de hoje, fixada como regra escrita e provada no cenário 39 (seção 4, parte 5); a do **vendedor** no evento EducaManto não existe hoje — virou a **Q7**. A taxa EducaManto fica como está até o repensar (premissa 20 de volta; saíram o "+1", a coluna da taxa EducaManto no histórico e o antigo cenário 39). Na troca de tipo para EducaManto (2b-Q10 = C), a comissão do responsável espera a realização quando o show ainda não aconteceu (parte 5).

### Q7 — No evento EducaManto, o vendedor também recebe comissão pelo sistema (hoje, quando há responsável EducaManto, só ele recebe)? (nasceu da resposta de 13/10, quinta rodada)

**Por que importa:** na Q6 você disse que a comissão do evento EducaManto, "tanto do vendedor
quanto do [responsável]", é paga no dia 5 do mês seguinte ao evento. Para o responsável isso já é
assim hoje. Mas o sistema não tem comissão de **vendedor** em evento EducaManto: cada evento tem
uma comissão só, e no EducaManto ela vai inteira ao responsável (5% do lucro). O show de 03/10, por
exemplo, tem vendedor posto no evento e R$ 2.165,00 a pagar só ao responsável. O que existe com o
nome de "comissão do vendedor" no EducaManto é o **acréscimo** da calculadora EducaManto — o valor
em reais que a tela chama de "esta é a sua comissão", somado ao preço —, que hoje não chega ao
evento e é pago por fora (no plano 2b, a Q4, aberta, decide se ele entra no evento como BV, se a
calculadora o separa entre BV e comissão de quem vendeu, ou se fica de fora). Criar uma comissão
nova em percentual para o vendedor é a Manto pagar mais por evento EducaManto; por isso a
pergunta, em vez de supor.

**Recomendado:** Opção B — a "comissão do vendedor" que já existe no EducaManto é o acréscimo da
calculadora, que você mesmo chamou assim quando ele nasceu ("essa diferença é a comissão do
vendedor"); levá-lo ao evento como comissão do vendedor, paga pela data de realização, cumpre a
sua frase sem criar percentual novo nem mexer nos 5% do responsável (que estão em revisão).

**Como esta se combina com a 2b-Q4 (aberta, plano 2b):** _(costura de 13/10, sexta rodada: texto
do tempo em que a 2b-Q4 estava aberta — ela saiu **B, "e o acréscimo é comissão"**; não há "E da
2b-Q4": o acréscimo **inteiro** é a comissão do vendedor, sem BV na calculadora EducaManto. A
menção à E na opção B abaixo fica como o dono a leu; vale a Consequência no plano.)_ nenhuma opção de lá leva hoje a "comissão
do vendedor" ao evento — na A, B e D de lá o acréscimo fica fora do evento (pago por fora); na C,
ele entra inteiro como **BV** (de quem indicou, não comissão de quem vendeu); na E, a calculadora o
separa e **só a parte BV** entra no evento, e a parte "comissão de quem vendeu" continua por fora.
Então a B daqui **pede um acréscimo à 2b**: com a E de lá, a parte "comissão de quem vendeu" passa
a entrar no evento também, como comissão do vendedor (a linha desta Q7); com a C de lá, não sobra
comissão de vendedor (o acréscimo inteiro virou BV) e a B daqui vira, na prática, a C; com a A, B
ou D de lá, a B daqui não tem de onde vir até a 2b mudar. A resposta de uma muda a outra: se você
escolher a B aqui, a 2b-Q4 recomendada (E) ganha "e a parte do vendedor entra como comissão dele,
paga no dia 5 do mês seguinte ao evento"; se escolher a A aqui, o acréscimo da 2b-Q4 deixa de ser
"a comissão do vendedor" e passa a ser só BV ou nada (senão o vendedor recebe duas vezes).

| Opção | Descrição |
|---|---|
| A | Comissão nova: no evento EducaManto o vendedor recebe também a taxa de comissão comum (hoje 2,5%) sobre a venda sem o BV, além da comissão do responsável; as duas no dia 5 do mês seguinte ao evento. A Manto passa a pagar duas comissões por evento EducaManto. |
| B | A comissão do vendedor no EducaManto é o acréscimo da calculadora EducaManto ("comissão do vendedor" em reais): a 2b passa a levá-lo ao evento (a parte "comissão de quem vendeu", na E da 2b-Q4) como uma linha de comissão do vendedor, paga no dia 5 do mês seguinte ao evento; sem acréscimo, sem comissão de vendedor. |
| C | Nada muda em quem recebe: no EducaManto só o responsável recebe comissão pelo sistema; a sua frase vale para a data (dia 5 do mês seguinte ao evento), que já é assim. |
| D | Fica para o repensar da comissão EducaManto (1e-Q1): até lá, como hoje (a C); o repensar decide se o vendedor ganha comissão e quanto. |

**Resposta do dono:** B — "O EducaManto funciona um pouco diferente. O vendedor, por padrão, não tem comissão. A comissão dele é só o que ele coloca a mais na hora da venda, na calculadora — aquele valor a mais. Se é vendido com zero de comissão ali, ele vai receber zero, e aí só quem vai receber é o [responsável EducaManto], que sempre recebe esses 5% do lucro. Mas isso a gente falou que vai decidir em breve ainda." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** no EducaManto, a comissão do vendedor é o acréscimo que ele põe na calculadora (zero se não puser); o responsável recebe os 5% do lucro. Essa regra ainda vai ser revista com o dono (o repensar da 1e-Q1).

**Consequência no plano:** seção 4, parte 5 (a 2b constrói a linha do vendedor — o acréscimo, com `payable_from` = dia do evento — e a separação por beneficiário; este item a mostra na tela de Comissões e lhe aplica a regra da realização), parte 1 (conta de hoje por beneficiário no EducaManto), parte 3 e premissa 27 (fora do acerto, como toda a comissão EducaManto até o repensar — _conferência da sexta rodada: virou a **Q9**, aberta_); cenário 39; seções 9 e 10 (na ordem A o +3 a 5 é da 2b). _(Costura da sexta rodada)_ Com a 2b-Q4 = B, o acréscimo **inteiro** vai ao evento como comissão do vendedor — a "parte 'comissão de quem vendeu', na E da 2b-Q4" da opção B é do tempo em que a 2b-Q4 estava aberta. _(Sétima rodada)_ A Q9 saiu **A**: a linha do vendedor fica fora do acerto, como a do responsável; e a 2b-Q11 = A tira a comissão do vendedor da base dos 5% do responsável.

### Q8 — Quando um vendedor fica com saldo negativo (desconto maior que o que ele tem a receber) e não tem mais comissão a receber — saiu da empresa ou deixou de receber comissão —, o que acontece com esse saldo? (nasceu da resposta de 13/10, quinta rodada)

**Por que importa:** você decidiu que a comissão paga a quem deixou de ter direito "deve gerar um
saldo negativo em uma comissão futura desse vendedor" (1b-Q16), e o mesmo vale na troca de tipo
de/para EducaManto (2b-Q10). O plano faz assim: o desconto abate tudo o que couber no repasse do
mês e o que sobrar passa ao repasse seguinte, quantos meses for preciso, tudo à vista na tela de
Comissões (evento, motivo e de que comissão paga ele sai). Hoje não há nenhum caso (nenhum
vendedor com saldo negativo no espelho), mas o vendedor que sai da empresa logo depois de um
cancelamento grande nunca mais terá comissão para abater, e o saldo ficaria aberto para sempre
na tela e na Planilha. Dar baixa nele é a Manto deixar de cobrar (ou registrar que recebeu por
fora): é decisão sua.

**Recomendado:** Opção A — o saldo continua à vista enquanto existir, e só você o fecha, com o
motivo registrado ("devolvido por PIX em DD/MM" ou "não será cobrado"), como você quis para tudo o
que mexe em comissão paga (só o Superadmin, com motivo).

| Opção | Descrição |
|---|---|
| A | O saldo fica em aberto, à vista na tela de Comissões e na Planilha; só o Superadmin pode dar baixa, com motivo obrigatório (devolvido por fora ou não será cobrado), registrado no histórico. |
| B | O saldo fica em aberto para sempre, só à vista; ninguém dá baixa no sistema (o acerto, se houver, fica fora dele). |
| C | O saldo some depois de um prazo sem comissão a abater (por exemplo, 6 meses), com registro; ninguém clica. |

**Resposta do dono:** B — "Por enquanto nada. Mas precisa ficar anotado para negociação de quando a pessoa estiver saindo da empresa, por exemplo." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** o saldo negativo fica em aberto e à vista, sem baixa pelo sistema; tem de estar registrado e fácil de achar para a negociação na saída da pessoa.

**Consequência no plano:** seção 4, parte 4 (saiu o desenho de "dar baixa"; entra o bloco "Saldos em aberto" da tela de Comissões, fora do recorte do mês e do seletor de vendedores), contratos (`saldos_em_aberto`, sem endpoint de baixa), "O que NÃO fazer", cenário 46, premissa 28; tamanho +1.

### Q9 — No EducaManto, quando a comissão do vendedor (o acréscimo da calculadora) sobe depois de já paga, a diferença é paga no próximo repasse, como em toda venda? (nasceu da resposta de 13/10, sexta rodada — conferência)

**Por que importa:** você deu a regra geral na 1b-Q12: se a venda **sobe** depois de a comissão
ter sido paga, a diferença entra no próximo repasse; se **desce**, ninguém devolve. Na Q1 tirou
desta regra "a comissão no lucro" (os 5% do responsável EducaManto), que vai ser repensada. A
comissão do **vendedor** no EducaManto (Q7 = B) não é sobre o lucro: é o acréscimo em reais que
ele põe na calculadora. Ela pode subir depois de paga por dois caminhos — o acréscimo corrigido
para mais no evento, ou a venda que sobe, se ela acompanhar a venda (a **2b-Q12**, aberta, recomenda
que acompanhe na mesma proporção). As suas palavras não dizem se essa subida é paga: o plano
dizia que não, até o repensar (premissa 27) — é dinheiro do vendedor, por isso a pergunta.
Exemplo: comissão de R$ 1.500 paga; a venda da página sobe 10% depois do repasse → com a B ele
recebe R$ 150 no próximo repasse; com a A, nada.

**Recomendado:** Opção B — é a regra que você deu para toda comissão de venda; a Q1 tirou só a
comissão sobre o lucro, que é outra conta. Custa +1 a 2 tarefas, na 2b (que constrói a linha do
vendedor e sobe depois deste item na ordem A); se o repensar mudar a regra EducaManto, esta vai
junto.

| Opção | Descrição |
|---|---|
| A | Fica fora do acerto até o repensar: depois de paga, a comissão do vendedor no EducaManto não muda mais — nem com a venda que sobe, nem com o acréscimo corrigido para mais. |
| B | Segue a regra de toda comissão de venda (1b-Q12): se a comissão do vendedor sobe depois de paga (a venda que sobe, quando ela acompanha a venda — 2b-Q12 —, ou o acréscimo corrigido para mais), a diferença entra no próximo repasse dele, numa linha "Diferença de venda"; se desce, ninguém devolve. |

**Resposta do dono:** A — "A" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** até o repensar da comissão EducaManto (1e-Q1), a comissão do vendedor no EducaManto, depois de paga, não muda mais: nem com a venda que sobe, nem com o acréscimo corrigido para mais. Não há linha "Diferença de venda" para ela. Antes de paga, acompanha a venda (2b-Q12 = B). Você não seguiu a recomendada (B).

**Consequência no plano:** *(13/10, sétima rodada)* o acerto da parte 3 não age em **nenhuma** das duas linhas do evento EducaManto — a do responsável (Q1) e a do vendedor (esta) —, então a exclusão volta a ser pelo evento, sem ramo próprio para a linha do vendedor (seção 4, partes 3 e 5); a conta de hoje mostra a diferença com o motivo "comissão EducaManto já paga — não muda até a regra ser repensada" (parte 1); premissa 27 reescrita (a A, não mais a B), premissa 29 nova (o que a base dos 5% desconta quando a comissão do vendedor já está paga); cenário 39; seções 9 e 10 (0 aqui; o "+1 a 2" sai da 2b). A descida antes de paga e o cancelamento não mudam: a linha a pagar acompanha a venda (2b-Q12 = B) e o cancelado segue a 1b (1b-Q2).

## 8. Premissas que tomei sozinho

1. **Item próprio, Nível 1, depois da 1b** — como a recomendação aceita dizia. Nada desta regra
   entra na 1b (o plano 1b, seção 9, "1e", diz o mesmo).
2. **"No banco" conta como paga** (regra da 1b): a diferença se mede sobre o pago e o no banco.
3. **O piso é a base já acertada com o vendedor**, não o último valor da venda: a venda que desce
   e volta a subir só paga o que passar do que ele já recebeu (cenário 4) — ler "a venda subiu"
   contra a venda mais baixa pagaria duas vezes a mesma comissão. Na entrega, o piso é o maior
   entre a base paga e a do dia (o passado quieto, 1b-Q7: nem se paga o que faltou, nem se
   desconta o que sobrou, como o 405); depois de um corte de dia da 1b, a do alvo do corte (que pode
   ser menor). *(Conferência 13/10: dizia "o maior valor já alcançado" — o corte baixa o piso.)*
   *(13/10, quarta rodada: era em reais de comissão; em base — venda − BV —, a taxa sai da conta,
   e a 1e-Q2 — taxa nunca gera diferença — vale sem reescala.)*
4. **A data da linha da diferença é a do repasse**, nos dois campos (o arranjo da 1b), com a data
   de venda do evento na nota. Lida contra a 1b-Q13: a data de venda do evento não muda, e a
   comissão da venda continua no mês da venda; só a diferença nascida depois é paga no repasse em
   que nasceu (como a regra da 299 faz com o valor que chega tarde) — o "próximo repasse" é a
   própria resposta à 1b-Q12. Na tela de Comissões a linha aparece no mês do repasse, mas a coluna
   "Data da venda" mostra a data de venda do evento, não a do repasse (seção 4, "Data"). Se você
   quiser vê-la na tela de Comissões no mês da venda, é só dizer — o pagamento não muda (continua
   no próximo repasse).
5. **Enquanto a diferença não é paga, ela acompanha a venda**, para cima e para baixo, até zero:
   reduzir o que ainda não saiu não é "devolver" (cenário 5).
6. **Marco no deploy, numa tabela**, com a regra desligada até ele existir; o comando roda na
   noite do deploy. Pela 1b-Q7 nada do passado se lista nem se paga: o comando só grava o piso,
   não mostra lista de diferenças.
7. **Sem sino e sem e-mail**: a linha "Diferença de venda" na Planilha e o histórico do evento
   bastam ("à vista na Planilha" é o pedido); o vendedor a vê na tela de Comissões.
8. **A diferença vai à pessoa da linha paga mais recente** do evento, nunca ao vendedor de hoje
   — o que a pergunta respondida já dizia ("trocar o vendedor depois do repasse não move comissão
   de um para outro", seção 1; a Q3 saiu na conferência de 13/10). Vendedor que saiu da empresa:
   a linha fica a pagar, à vista na Planilha, como o desconto sem repasse futuro da 1b. O devido é
   a conta do evento (`comissao_cheia_do_evento`): se o vendedor posto no evento não recebe
   comissão, a conta dá zero e não nasce diferença — raro, e não move dinheiro.
9. **Troca de tipo (comum ↔ EducaManto) não passa por aqui** — é a 2b-Q10, com a peça que a 2b
   escolher.
10. **A porta dos Acréscimos passa a sincronizar** (a 3a o faz, na noite 1). O resync não percorre
    os 138 eventos comuns pagos: a venda e o BV deles só mudam pelas portas, que sincronizam.
    *(13/10, quarta rodada: saiu "o cachê da EducaManto, só pelo resync das telas (Q1 = A)" — a
    1e-Q1 tirou a EducaManto.)*
11. **Venda simbólica**: a linha de R$ 0,00 paga não é "comissão paga" (regra da 299, R42); quando
    o valor real chega, a comissão nasce como hoje.
12. **Uma gravação do Google não é porta**: o sync do Google não escreve venda, taxa nem vendedor
    (nenhuma chamada de sincronização da comissão nele, seção 2); se ele trocar o tipo pelo título
    (`calendar/routes.py:2273`), é a 2b-Q10 (premissa 9). Ele reconcilia o elenco pelo título, o que
    mexe no cachê — que só pesa na EducaManto, fora deste item (1e-Q1).
13. *(Conferência 13/10)* **Agrupar não paga de novo**: o piso do principal soma a comissão própria
    já paga do dia que vira satélite (seção 4, "No agrupamento"). Leitura de "nunca paga duas vezes",
    não regra nova.
14. *(Conferência 13/10)* **Uma diferença por vez**: o acerto trava a linha do evento antes de
    calcular (concorrência, seção 4).
15. *(Conferência 13/10)* **Pagamento desfeito, acerto pendente cancelado**: sem linha liquidada da
    venda, não há diferença a pagar; a original volta a acompanhar a venda, como hoje.
16. *(13/10, quarta rodada)* **"Snapshot" é o valor da linha no momento em que ela é liquidada**,
    gravado à parte (`valor_pago`) e nunca mais mexido, com quem e em que clique (lote). O valor
    da linha paga já não muda hoje pelo sincronismo; o que o pedido pede é que nada mais o mude e
    que ele fique explícito — por isso a trava fica no modelo, não em cada tela.
17. *(13/10, quarta rodada)* **"Travar quando pago" é travar a linha de comissão paga**, não a
    venda do evento: a venda continua editável (1b-Q12 = B paga a subida; 1c-Q7 deixa os dados de
    venda editáveis até no cancelado). O que muda depois de pago vira linha nova (diferença, ajuste,
    estorno), nunca reescrita da paga.
18. *(13/10, quarta rodada)* **O passado do pagamento fica como está**: as 142 linhas pagas ganham
    `valor_pago = amount` na migration, sem autor nem lote; as 80 com a data do segundo clique
    (10/08 e 23/09, seção 3) não são corrigidas — mesma régua da 1b-Q7. O item misto de maio passa
    a aparecer partido (pago R$ 1.996,38 × a pagar R$ 137,50); os R$ 137,50 são o 288 × 287, que
    segue com você pela 1b (seção 3).
19. *(13/10, quarta rodada)* **"No banco" que volta a "não pago" continua com o Financeiro**: é a
    transferência que não saiu, dinheiro que não foi pago; a linha volta a acompanhar a venda e o
    `valor_pago` dela é limpo. O que só o Superadmin desfaz (Q5 = A, quinta rodada) é a linha
    **paga**. A resposta da Q5 fala de "marcada como paga"; o "No banco" não é pagamento.
20. ~~*(13/10, quarta rodada)* **A taxa EducaManto fica como hoje** (segue a configuração do dia, sem
    histórico) até o repensar da 1e-Q1 — a regra da data de venda vale para a taxa padrão e, por
    ela, para toda comissão comum. Se o repensar mantiver uma taxa EducaManto, o histórico ganha a
    coluna dela.~~ *(Conferência da quarta rodada, 13/10: virou a **Q6** — a Q2 deu a regra da data
    de venda sem exceção, e a Q1 manda repensar a conta sobre o lucro, não diz que a taxa
    EducaManto fica de fora da regra; o que acontece com a comissão EducaManto a pagar quando a
    taxa dela muda é dinheiro, e as palavras não fecham. Com a Q6 = A, o histórico ganha a coluna
    da taxa EducaManto e `_event_commission` lê a dela pela data de venda; com a B, fica como
    estava escrito acima.)* *(13/10, quinta rodada — volta a valer, reescrita.)* **A taxa
    EducaManto fica como hoje até o repensar da 1e-Q1**: a Q6 respondeu outra coisa (no EducaManto
    vale a data de **realização**, parte 5) e não disse qual taxa vale quando ela muda — a Leitura
    da Q6 deixa isso com o repensar. Sem histórico para ela; até o repensar, a restrição de não
    mudá-la nas Configurações (seção 9). Se o repensar mantiver uma taxa EducaManto, decide-se lá
    se ela vale pela data de venda, pela de realização ou pela do dia.
21. *(13/10, quarta rodada)* **A taxa nova vale do dia da mudança**, sem data retroativa ("se a
    comissão muda dia 13/10, os eventos a partir desse dia usam essa taxa"); a venda com data de
    venda nesse mesmo dia já usa a nova; sem data de venda, vale a data de cadastro do evento.
22. *(13/10, quarta rodada)* **O vendedor continua vendo só as próprias comissões** na tela de
    Comissões, e Financeiro e Superadmin todas (como hoje) — o pedido ("o vendedor pode checar e o
    superadmin") cabe na regra de hoje; o que muda de quem vê é só a conta de hoje (Q4 — *quinta
    rodada*: A, o vendedor também a vê, nos eventos dele). Os descontos e o saldo (parte 4) seguem
    a mesma regra: o vendedor vê os dele. *(Costura da quinta rodada)* "Dele" é pela linha de
    comissão (o beneficiário, como o filtro de hoje), não pelo vendedor atual do evento (parte 1).
23. *(13/10, quinta rodada)* **"Saldo negativo em uma comissão futura" = abate tudo o que couber e
    passa o resto adiante.** O desconto abate o repasse do mês inteiro, se preciso (o vendedor
    pode ficar um mês sem receber), e o que sobrar vira saldo no ciclo seguinte, quantos meses
    forem precisos, sem limite por mês — é a leitura ao pé da letra. O fechamento do ciclo
    negativo é o mesmo clique de hoje no item da Planilha (Financeiro e Superadmin), que passa a
    se chamar "Fechar com saldo"; não há fechamento automático no dia 5. Se você quiser um teto
    por mês (por exemplo, no máximo metade do repasse), é só dizer. O saldo de quem não tem mais
    comissão é a Q8 (*sexta rodada*: B — em aberto, sem baixa; premissa 28). *(Conferência de
    13/10, quinta rodada — por que não é pergunta.)* As
    palavras fecham o "sem teto": "gerar um **saldo negativo** em uma comissão futura" só acontece
    se o desconto consome a comissão futura inteira e sobra — com um teto por mês, a comissão
    futura nunca ficaria negativa, ela só diminuiria; o teto seria regra nova, não leitura. O que
    as palavras **não** dizem — se o saldo pode ser pulado — o plano não deixa acontecer: o item
    do mês seguinte não se paga enquanto o saldo anterior estiver aberto (parte 4, "O saldo não
    pode ser pulado"; cenário 41), senão o desconto não cairia em comissão futura nenhuma.
24. *(13/10, quinta rodada)* **EducaManto de vários dias: vale o 1º dia** (a data do principal do
    grupo), como o código já faz (`payable_from = event.start_at.date()`); um musical de 30/10 a
    01/11 entra no repasse de 05/11.
25. *(13/10, quinta rodada)* **Todo desconto tem um motivo de um conjunto fechado** (cancelamento,
    corte de dia, troca de vendedor, troca de tipo, correção, exclusão; e, das linhas positivas
    desta entrega, diferença de venda e saldo), gravado por quem cria a linha — é o que torna
    "tudo bem auditado pela tela das comissões" possível sem ler a nota.
26. *(13/10, quinta rodada)* **"Real time" é a conta lida na hora**: a tela recalcula a cada
    abertura (as linhas a pagar já se ressincronizam ao abrir, e a conta de hoje não fica
    guardada); não há atualização sozinha com a tela parada (sem polling nem aviso).
27. ~~*(13/10, sexta rodada)* **A linha do vendedor no EducaManto fica fora do acerto**, como a do
    responsável (1e-Q1). Duas razões nas palavras do dono: a comissão dele é "o que ele coloca a
    mais **na hora da venda**, na calculadora" — um valor em reais fixado na venda, não uma taxa
    sobre ela —, então a venda que sobe depois não a mexe e a regra da parte 3 ("a subida vezes a
    taxa") não tem o que pagar; e a regra da comissão EducaManto inteira "a gente vai decidir em
    breve ainda" (o repensar). O caso que sobra — o próprio acréscimo corrigido para mais depois de
    a linha paga — não gera diferença até o repensar (a linha paga fica travada pela parte 1; a
    linha a pagar acompanha o acréscimo, como toda linha a pagar). Se você quiser que essa correção
    pague a diferença já, é só dizer: é o ramo da parte 3 aplicado à linha do vendedor, +1 a 2
    tarefas. O repensar herda a pergunta.~~ *(Conferência da sexta rodada, 13/10: virou a **Q9**.
    Era dinheiro do vendedor deixado como "se quiser, é só dizer", e a primeira razão não se
    sustenta — a 2b-Q12, aberta, recomenda que a comissão do vendedor acompanhe a venda na mesma
    proporção, e então "a venda que sobe" a mexe; a 1e-Q1 tirou do acerto "a comissão no lucro",
    não a do vendedor.)* ~~**Até a Q9: a linha do vendedor no EducaManto segue a recomendada (B)** —
    entra no acerto como toda comissão de venda (a subida depois de paga é paga no próximo repasse;
    a descida não desconta); a do responsável fica fora (1e-Q1). Com a A, as duas ficam fora.~~
    *(13/10, sétima rodada — Q9 = A.)* **Deixou de ser premissa: é a resposta.** Até o repensar,
    as **duas** linhas do evento EducaManto ficam fora do acerto — a do responsável (Q1) e a do
    vendedor (Q9): depois de paga, a do vendedor não muda mais, nem com a venda que sobe nem com o
    acréscimo corrigido para mais. Antes de paga, acompanha a venda na proporção (2b-Q12 = B), como
    toda linha a pagar. O repensar herda a pergunta.
28. *(13/10, sexta rodada)* **"Anotado para a negociação de saída" = o bloco "Saldos em aberto"**,
    lido das próprias linhas, sem campo novo nem anotação à mão: o saldo, desde quando e os
    descontos que o formaram (evento e motivo) já são o registro; o bloco só os junta fora do
    recorte do mês e do seletor de vendedores (que perde quem deixa de ser Comercial). Sem baixa,
    o saldo de quem saiu continua lá até ser compensado por uma comissão futura; se ele for
    acertado na saída, o acerto é fora do sistema (Q8 = B) e o saldo continua à vista — dar baixa
    passa a ser decisão nova, sua.
29. *(13/10, sétima rodada — 2b-Q11 = A com a Q9 = A.)* **A base dos 5% do responsável desconta
    a comissão do vendedor como ela está no evento**: as linhas vivas dele — a a pagar, que
    acompanha a venda (2b-Q12 = B), ou, depois de paga, o valor pago, que não muda mais (Q9 = A).
    Leitura de "venda − BV − cachês − comissão do vendedor": a comissão do vendedor é o que a Manto
    paga a ele, e a Q9 diz que, paga, ela fica como foi paga. O caso só existe numa janela curta —
    as duas linhas são do mesmo ciclo (a realização, parte 5) e, pagas as duas, nada mais muda
    (Q1 e Q9) —: a linha do vendedor já paga e a do responsável ainda a pagar quando a venda sobe.
    Exemplo: venda de R$ 44.700 com comissão do vendedor de R$ 1.500 paga; a venda sobe 10%; a do
    vendedor fica R$ 1.500 e a base do responsável sobe pelos R$ 4.470 inteiros (com a conta
    "proporcional", subiria R$ 4.320 — R$ 7,50 a menos para o responsável). Quem constrói a base é
    a 2b (`_event_commission`, `comissoes_ops.py:669-678`); este item só lê a conta pela função
    única (parte 1). Se você quiser a outra leitura, é só dizer.
30. *(13/10, sétima rodada)* **A Q9 é sobre o evento vivo, como a 1b-Q12**: o "não muda mais"
    fecha a subida (a venda que sobe e o acréscimo corrigido para mais, as duas causas da
    pergunta); o **cancelamento** do evento EducaManto continua com a regra da 1b (1b-Q2: a comissão
    cai e, se sobrar retido, sai proporcional a ele), que já trata a linha do vendedor como
    "comissão" (seção 9, bullet 1b); e o **desfazer** do pagamento marcado por engano (Q5) devolve a
    linha a "a pagar", e ela volta a acompanhar a venda.

## 9. Dependências e encavalamento

- **1b — dura, antes** (restrição 23 do `ENCAVALAMENTO.md`). Este item reaproveita, pelos nomes
  da 1b (plano 1b, seção 9, "1e"): `primeiro_repasse_aberto(seller_id, hoje)` e o arranjo
  `sale_date = payable_from =` essa data; a linha de ajuste com `original_id` que
  `_comissao_existente` ignora; a reconciliação idempotente (`reconciliar_comissao_do_cancelado`,
  "Σ linhas vivas = alvo"); `comissao_cheia_do_evento`; o predicado único de "linha que abre
  ciclo"; `tipo`, `ciclo` e `linhas` do item de comissão (`commission_lines` na API); e a guarda
  do cancelado no topo de `_sync_commission_payment` — este item mexe no mesmo ramo (`:865`) e não
  pode devolver o cancelado a ele. Arquivo em comum: `comissoes_ops.py` (uma branch de cada vez).
  O verify da 1b roda de novo aqui (cenários 9, 38 e 42b — cenário 23). O mês da receita na DRE
  quando o 1º dia é cortado é a **1b-Q15**, ~~aberta na 1b~~ *(costura de 13/10, quarta rodada:
  respondida A — a DRE do mês do novo 1º dia)*; este item não toca a DRE (a taxa pela
  data de venda chega a ela só pela função da taxa). *(13/10, quarta rodada)* A parte 1 também se
  apoia na 1b: o `no_banco` na tela de Comissões, as `commission_lines` no item da Planilha e o
  mesmo `_build_commission_items` que a parte 1 parte em dois — 1b antes, a 1e rebaseia. Pontos de
  contato a conferir no plan: a guarda da linha liquidada deixa passar o `event_id` solto pela
  exclusão (`aplicar_estorno_comissao`, `cancel_ops.py:173`) *(costura de 13/10, quarta rodada:
  e o `event_id` trocado na **passagem da venda** do 1º dia, `group_ops.passar_venda`, 1b-Q5 = B
  — os dois únicos toques da 1b em linha paga, como a seção 9 de lá diz)* e as escritas da
  reconciliação da 1b, que já não reescreve linha paga; o "congelado" do cancelado (a comissão
  cheia na hora do cancelamento) passa a sair com a taxa da data de venda — a 1b congela no ato
  a taxa que a função única devolve (`event_cancellations.commission_rate`) e a reusa em todo
  recongelamento, então a regra da parte 2 chega ao cancelado sem tarefa daqui; ~~com a **Q6** =
  A, também a taxa EducaManto~~ *(quinta rodada: a Q6 não decidiu a taxa EducaManto — premissa
  20; ela fica como a 1b a congelar)*. *(13/10, quinta rodada — a parte 4 depende da 1b.)* Os
  descontos que a tela de Comissões mostra são criados pela reconciliação da 1b; este item precisa
  dela três coisas: (1) a causa de cada ajuste negativo, passada por quem chama a reconciliação
  (cancelamento, corte de dia, troca de vendedor, correção) — se a 1b subir antes sem a coluna
  `motivo`, uma marca por causa na nota, que a migration daqui lê; (2) o resgate do estorno órfão
  (`_pending_reversals_query` com `event_id IS NULL`) sem a linha de saldo; (3) o "vendedor antigo
  sem repasse futuro: o desconto fica a pagar", que a 1b registra como dívida, passa a ser a
  linha de saldo daqui (e a Q8 — *sexta rodada*: B, em aberto e sem baixa, no bloco "Saldos em
  aberto") — a 1b pode riscar a dívida do `docs/05` apontando para cá. A
  1b-Q16 = A e a 1b-Q17 = A (quinta rodada) estão respondidas: as duas criam descontos que caem
  na parte 4. *(Costura de 13/10, quarta rodada)* Duas perguntas abertas na 1b
  encostam nas regras daqui sem pedir nada a este item: a **1b-Q17** (corrigir a taxa — ou a
  data de venda — de um **cancelado** mexe na comissão já paga, para mais e para menos?) — o
  "taxa nunca gera diferença" da Q2 daqui foi dado para a venda viva, e é lá que se decide se
  vale no cancelado; e a **1b-Q16** (vendedor trocado no cancelado: o antigo devolve o que
  recebeu?) — a premissa 8 daqui ("a troca de vendedor não move comissão") é do evento **vivo**;
  no cancelado a régua recomendada lá é a da D14 (o antigo devolve). Em nenhuma resposta este
  item trata o cancelado. *(Costura de 13/10, quinta rodada.)* Do lado de lá, nesta rodada: o
  motivo vai no **prefixo da nota por uma constante** em `app/constants.py`, que a coluna daqui
  lê (parte 4, "O motivo gravado" — o mapa prefixo → código); o "estorno órfão" virou **um
  predicado só**, que esta entrega completa com a exclusão da linha de saldo; e a 1b abriu a
  **1b-Q18** (aberta: no corte do 1º dia de um musical EducaManto que cruza o mês, a comissão
  EducaManto a pagar vai à data do novo 1º dia — a realização, recomendada A — ou fica na do dia
  cortado?) — é a 1e-Q6 aplicada ao corte de um dia; com a A, o sincronismo de hoje já leva a
  data, e a parte 5 daqui não muda (premissa 24 — vale o 1º dia que **fica**); ~~com a B, a 1b
  guarda a data por marca, e o cenário 39 daqui não a toca~~. *(13/10, sexta rodada)* A 1b-Q18
  saiu **A** ("passa para o próximo mês mesmo"): a parte 5 daqui não muda. A linha do vendedor no
  EducaManto (1e-Q7 = B), quando a 2b a criar, segue a mesma data (o novo 1º dia); e no cancelado
  ela é "comissão" para a 1b-Q2 (cai e, se sobrar retido, sai proporcional a ele, na data
  original) — o registro é da 1b; este item só a mostra (a linha negativa com o motivo, parte 4).
- **3a — antes (noite 1 da ordem A).** A B6 da 3a já põe a sincronização no `PUT …/acrescimos`, e
  a B10 faz o BV acompanhar o valor final; com a 3a antes, a porta do BV chega pronta e este item só
  confere. Se a ordem mudar e a 3a vier depois, este item põe a sincronização e a 3a herda.
  *(Costura de 13/10, quarta rodada)* A **3a-Q8**, aberta lá (o BV em reais lançado à mão na aba
  Comercial acompanha a venda que muda depois?), muda o número da base, não a regra daqui: com a
  A, o BV encolhe ou cresce com a venda e a base (venda − BV) segue a mesma proporção; com a B, o
  BV fica e a base muda pela venda inteira. Nas duas, a diferença sai da base que a porta B10
  deixar gravada — o cenário 11 confere com o BV em %, e o caso em reais segue a resposta.
- **3b (desconto e PIX) — antes, noite 4** *(conferência 13/10: dizia "depois ou junto, sem
  conflito", contra a restrição 23 do `ENCAVALAMENTO.md`, que pede este item depois da noite do
  desconto "para nascer conferido em todas as portas")*. O desconto muda a venda pela aba
  Comercial e pelo orçamento aplicado, que já sincronizam: a regra alcança a 3b sem código lá, e o
  verify **deste** item ganha o caso (desconto que cai depois do repasse → diferença, cenário 12
  com o desconto da 3b). A segunda metade da 3b (dias adicionais, noite 6) vem depois e só cria
  dias de grupo — o agrupamento (cenário 25) a cobre.
- **Hotfix da taxa e do vendedor na tela nova — antes, à parte** *(conferência 13/10)*. A falha da
  seção 2 já mexe hoje na comissão a pagar; não depende deste item e não deve esperar por ele. É
  Nível 2 (sem migration, um domínio): o `PATCH …/comercial` e a aba Comercial voltam à regra do
  Jinja (taxa só o Superadmin; vendedor: a Comercial só preenche o vazio, Financeiro e Superadmin
  trocam), com cenário "deve falhar" da Comercial. Se o dono quiser outra regra para quem muda a
  taxa ou o vendedor, decide-se lá. Com o hotfix antes, a Q2 perde o risco do campo aberto.
  *(13/10, quarta rodada: com a Q2 respondida — a taxa nunca gera diferença —, o campo aberto não
  mexe mais em comissão paga; continua mexendo na **a pagar** do evento, que segue a taxa própria.
  O hotfix segue necessário e antes.)*
  *(Costura de 13/10)* Onde ele encosta nos outros planos, que agora o citam: **1b** — mesmo
  `api_update_event_comercial`/`update_event_comercial`, em que a 1b põe o gate do cancelado
  (rebase de quem subir depois; os gates não se chocam: vivo × cancelado); **1c** — a 1c-Q8 B
  ("o Comercial mexe na venda do cancelado, como no vivo") e a 1c-Q11 (o vendedor do cancelado)
  passaram a dizer a regra do vivo da tela antiga; **2b** — quando o evento sai de EducaManto,
  quem passa a receber é o vendedor, e a taxa do evento substitui também os 5% do responsável
  (`comissoes_ops.py:669-674`). Lugar na ordem: `ENCAVALAMENTO.md`, seção 2 (recomendado: na
  noite 1, com 1d e 3a, ou sozinho antes dela — é dinheiro que já mexe hoje).
- *(13/10, quarta rodada)* **A trava do lote pode ir antes, à parte — recomendado.** O defeito da
  seção 2 (primeiro achado) existe hoje e não depende da 1b: a metade **sem migration** da parte
  1 — `liquidar_periodo` só mexe no que não foi pago e trava as linhas; o item misto da Planilha
  partido em dois; o "Não pago" de linha paga e o "Alterar status" do Jinja só para quem a Q5
  autorizar (por linha ou pelo ciclo; o desfazer por clique precisa do lote, que é coluna) — é
  Nível 2 (um domínio, sem migration, sem endpoint novo), ~8 a 10 tarefas, e pode subir com o
  hotfix da taxa e do vendedor. Precisa da Q5 respondida (ou da recomendada). Custo: a 1b mexe no
  mesmo `_build_commission_items` (rebase de quem vier depois). Se for antes, sai deste item (~−8;
  ver seção 10); se não, fica aqui. A decisão de ordem é do `ENCAVALAMENTO.md`.
  *(13/10, quinta rodada — **liberado**: a Q5 foi respondida, A; "só o Superadmin" é a leitura da
  recomendada, que a Leitura da Q5 deixa o dono corrigir — se ele disser que o Financeiro também
  pode, muda só o gate.)* No hotfix, tirar uma linha de
  `pago` (o "Não pago" de ciclo com linha paga) é **só do Superadmin**, com **motivo obrigatório**
  ("só para pagamento marcado por engano"), gravado no `detail` da auditoria e no histórico do
  evento — sem coluna nova; o "Alterar status" do Jinja recusa a saída de `pago` (não pede motivo);
  o "Não pago" de linha `no_banco` continua com Financeiro e Superadmin. O valor desfeito e o lote
  continuam chegando com a 1e. O "Com a Q5 = C" abaixo deixou de valer.
  *(Conferência da quarta rodada, 13/10 — para não ler errado o que o hotfix entrega.)* **Entra
  no hotfix**: o lote ("Pago", "No banco", "Não pago" da Planilha, nas quatro portas) nunca mais
  toca linha `pago` e trava as linhas; o item misto sai em dois ("— pago", sem botão, e o aberto
  com o valor só do que falta); tirar uma linha de `pago` (o "Não pago" do ciclo e o "Alterar
  status" do Jinja) só para quem a Q5 autorizar. **Não entra** (precisa de coluna, fica na 1e):
  o `valor_pago` gravado, o lote e quem pagou, a guarda no modelo, a tela de Comissões com Pago ×
  No banco × A pagar por evento e o "Desfazer pagamento" com motivo. No intervalo, a linha paga já
  não muda de valor (o sincronismo não a reescreve, seção 2) e nenhum botão comum a tira de
  `pago`; o Superadmin (Q5 = A) ainda a desfaz pelo "Não pago" da Planilha, com o motivo na
  auditoria e sem registro do valor em coluna — o registro chega com a 1e. ~~Com a Q5 = C, o
  hotfix só recusa.~~ É Nível 2, com pasta própria em
  `specs/`, e pode subir na mesma noite do hotfix da taxa e do vendedor.
  *(Costura de 13/10, quarta rodada — a ordem dos dois hotfixes e o que a 1b diz deles.)* Os dois
  vão na **noite 1**, antes da 1b, cada um na sua branch e na sua pasta (arquivos diferentes: o da
  taxa e do vendedor mexe no `PATCH …/comercial` e na aba Comercial; o da trava do lote em
  `comissoes_ops.liquidar_periodo` e no construtor da Planilha e no gêmeo da API). Recomendado:
  **primeiro o da taxa e do vendedor** (não espera pergunta nenhuma e fecha a porta por onde a
  comissão a pagar já muda), **depois o da trava do lote** (precisa da Q5 respondida ou da
  recomendada; com a Q5 = C, só recusa). A 1b diz o mesmo (seção 9 e Deploy de lá): sobe depois
  dos dois e rebaseia; a **guarda no modelo** é daqui, depois da 1b, e é ela que deixa passar os
  dois toques da 1b em linha paga (bullet 1b, acima). **A regra da taxa pela data de venda não
  cabe em nenhum dos dois** (parte 2: tabela de histórico, migration): até este item subir, a
  restrição do `ENCAVALAMENTO.md` — não mudar a taxa padrão nas Configurações (nem a EducaManto,
  ~~com a Q6 = A~~ até o repensar — *quinta rodada*, premissa 20); trazê-la antes da 1b só como
  entrega Nível 1 própria, tirada daqui.
- *(13/10, quarta rodada)* **O repensar da comissão EducaManto (1e-Q1)** — "Precisamos repensar
  sobre essa comissão no lucro" — é conversa com o dono e item próprio, fora deste plano (não
  escrito aqui). Até lá: a comissão EducaManto paga fica como está, a a pagar segue a regra de hoje
  (5% do lucro), e este item não cria acerto para ela; ~~se a taxa EducaManto segue a data de venda
  até lá é a **Q6**, aberta (recomendado: sim)~~ *(quinta rodada)* a taxa EducaManto fica como hoje
  (premissa 20), e o **ciclo** dela é o da realização (1e-Q6, parte 5 — já é assim). O repensar
  herda ~~duas perguntas: a taxa que vale quando ela muda e, se a Q7 daqui não fechar antes, se o
  vendedor do evento EducaManto ganha comissão~~ *(sexta rodada)* a taxa que vale quando ela muda e
  a regra inteira da Q7 = B (o acréscimo como comissão do vendedor e os 5% do lucro do responsável
  — "isso a gente falou que vai decidir em breve ainda"), ~~com o acréscimo corrigido depois de pago
  (premissa 27)~~ *(conferência da sexta rodada: a subida da comissão do vendedor depois de paga
  virou a Q9, aberta)* *(sétima rodada: Q9 = A — fica fora do acerto até o repensar, que herda a
  pergunta de novo)*. Até lá, a Q7 = B vale como está. *(Costura de 13/10, sexta rodada)* A
  **2b-Q11** ~~, aberta lá — o acréscimo do vendedor sai da base do lucro dos 5% do responsável?
  (recomendada A: sai, como o BV) —~~ *(sétima rodada: respondida **A** — os 5% são sobre venda −
  BV − cachês − comissão do vendedor)* encosta no repensar: é a primeira mudança na conta "venda −
  BV − cachês" desde a 109, e o repensar a herda junto com a regra ~~; este item não lê essa base
  (a comissão EducaManto fica fora do acerto, Q1)~~. *(Sétima rodada)* A conta é da 2b; este item
  não a calcula, mas a **lê** pela função única na conta de hoje do responsável (parte 1) e a cita
  na regra escrita (`docs/04`); o acerto continua sem ela (Q1). Com a comissão do vendedor já paga
  e a do responsável a pagar, a base desconta o valor pago (premissa 29 — recado à 2b). A
  **2b-Q13** (o fornecedor dos técnicos como vaga paga, o Gasto Extra fora dos 5%) confirma a base
  de hoje (`_event_cost` com as vagas pagas; o Gasto Extra nunca entrou) e não pede nada aqui.
- **2b — irmã.** A 2b-Q10 (troca de tipo depois do repasse) se decide lá; a premissa 9 daqui a cita. Com a
  2b-Q5 = C a troca de tipo pela plataforma é recusada com comissão paga; a do Google cai na
  2b-Q10. *(Costura de 13/10: a 2b-Q5 está **aberta** — lê-se "se a 2b-Q5 for C", como a
  conferência da 2b corrigiu lá.)* A 2b passou a citar este item na seção 9 dela (a régua da
  troca de vendedor igual nos dois planos; a Q1 daqui encostando no custo do elenco). O cenário 17 prova que esta regra não age na troca de tipo. *(13/10, quarta rodada)* A 1e-Q1 tirou a
  EducaManto daqui: os EducaManto pagos **não** entram no resync, e o custo do elenco que a 2b
  mexe (`_event_cost`, `_group_cost`) deixa de encostar neste item — a frase da 2b, seção 9, que
  cita a Q1 daqui, precisa dizer isso. O repensar da comissão no lucro encosta na 2b (que faz o
  EducaManto crescer). *(Costura de 13/10, quarta rodada)* A 2b citava a "premissa 20" daqui (a
  taxa EducaManto como hoje até o repensar), que virou a **Q6**; passou a citar a Q6, aberta, com
  a taxa do vendedor na troca para fora pela data de venda (Q2) e a EducaManto, na troca para
  dentro, conforme a Q6. *(13/10, quinta rodada)* **2b-Q10 = C** respondida: quem passa a ter
  direito recebe e o que foi pago ao outro vira desconto numa comissão futura dele — o desconto
  aparece na parte 4 daqui com o motivo `troca_de_tipo` (a 2b passa o motivo ao criar a linha), e
  o saldo segue a premissa 23 e a Q8 (*sexta rodada*: B, premissa 28). A **Q6** daqui foi respondida pela data de realização, não
  pela taxa: na troca **para** EducaManto, a comissão do responsável espera a realização quando o
  show ainda não aconteceu (parte 5), não o "próximo repasse" da 2b-Q10; na troca para fora, a do
  vendedor vai ao próximo repasse, com a taxa da data de venda (Q2). A **Q7** daqui (o vendedor no
  EducaManto) se combina com a **2b-Q4** (o acréscimo do vendedor da calculadora EducaManto): com
  a B daqui, a E de lá precisa levar ao evento também a parte "comissão de quem vendeu" (hoje só a
  parte BV entra); com a A daqui, o acréscimo de lá deixa de ser comissão do vendedor; com a C ou
  D daqui, nada muda lá (seção 7, Q7). *(13/10, sexta rodada)* As duas respondidas juntas: **Q7 =
  B** e **2b-Q4 = B, "e o acréscimo é comissão"** — o acréscimo inteiro é a comissão do vendedor,
  sem BV na calculadora EducaManto. **Quem constrói o quê**: a 2b leva o acréscimo ao evento e cria
  a linha do vendedor (`payable_from` = dia do evento; sem acréscimo, sem linha), separa as linhas
  por beneficiário em `_comissao_existente` e na reconciliação da 1b (+3 a 5) e dá a conta de hoje
  por beneficiário no EducaManto (alvo do vendedor = o acréscimo; do responsável = os 5% do lucro),
  que a parte 1 daqui mostra; este item só a exibe e aplica a data de realização (regra escrita);
  ~~e a deixa fora do acerto (premissa 27)~~ ~~*(conferência da sexta rodada)* se a subida dela
  depois de paga entra no acerto é a **Q9** (com a B, recomendada, o ramo nasce na 2b, +1 a 2, ao
  lado da linha — recado à 2b: a 2b-Q12 deixa de dizer "depois de paga, fica como foi paga")~~
  *(sétima rodada — Q9 = A)* e a deixa **fora do acerto** depois de paga, como a do responsável:
  o ramo da linha do vendedor no acerto **não nasce** (sai o +1 a 2 da 2b); antes de paga, a 2b a
  faz acompanhar a venda na proporção (2b-Q12 = B) e a tira da base dos 5% (2b-Q11 = A, com a
  premissa 29 daqui). Recado à 2b: a Leitura da 2b-Q12 já diz "depois de paga, vale a 1e-Q9 = A:
  não muda mais"; a seção 4 dela ("Comissão do vendedor") e o verify deixam de prever o ramo. Na ordem A (`ENCAVALAMENTO.md`) a 2b sobe depois deste
  item e rebaseia sobre a tela de Comissões; se subir antes, o +3 a 5 continua dela e o cenário 39
  daqui confere as duas linhas. Na troca de tipo (2b-Q10 = C), o que acontece com a linha do
  acréscimo é da 2b; o desconto que nascer leva o motivo `troca_de_tipo`.
- **1c, 2a, 4a–6b** — não tocam a comissão. **303** — nada além do que a 1b já usa.
- **Migration**: uma, aditiva — *(13/10, quarta rodada)* duas `create_table` (marco e histórico
  da taxa), três colunas novas em `commission_payments` (*quinta rodada*: quatro, com `motivo`) e
  o preenchimento das linhas já pagas e do motivo das negativas —,
  depois da migration da 1b (e das que entrarem entre as duas noites — `down_revision` no dia).
- *(13/10, quarta rodada)* **3b** — a calculadora não lê a taxa de comissão (nada muda lá); o
  evento que nasce do orçamento ganha a taxa pela data de venda dele, como todo evento.

## 10. Esteira e tamanho

**Nível 1**: regra nova de dinheiro em toda venda, migration (marco, histórico da taxa, colunas do
registro do pagamento), endpoint novo (o desfazer), payloads alterados e três domínios (comissões,
as portas da agenda e as Configurações). Esteira completa, com hífen: `/speckit-specify` (a partir
das seções 1 e 4 deste plano) → `/speckit-clarify` (~~Q7 e Q8, se ainda em branco~~ *sexta rodada*:
nenhuma aberta; confirmar só as leituras — Q5 "só o Superadmin", premissas 27 e 28 — *conferência
da sexta rodada*: ~~a Q9, se ainda em branco;~~ e a premissa 28; *sétima rodada*: a Q9 saiu A,
nenhuma aberta; confirmar as premissas 29 e 30) → `/speckit-plan`
(escolhe: marca na nota × coluna para a base coberta; o nome da reconciliação sem "do cancelado";
onde mora o comando do marco; o tipo da linha que funde ajuste e diferença; o acerto pago com a
original devolvida a `a_pagar`; *quarta rodada* — guarda da linha liquidada no `before_flush` ×
gatilho no Postgres; o id e a forma do item pago da Planilha; o formato do `lote`; *quinta
rodada* — coluna × marca na nota para o motivo; a linha de saldo fora do resgate do estorno
órfão; o desfazer de um fechamento cujo saldo já foi compensado) →
`/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo) → `/speckit-analyze` (conferir
contra o código, não só entre artefatos) → `/speckit-implement` → `/speckit-converge`.

**Tamanho M–G — ~63 tarefas (57–68)** *(sétima rodada: igual — Q9 = A, 2b-Q11 = A e 2b-Q13 não
somam aqui; ver o fim desta seção)*. *(13/10, sexta rodada)* Eram ~62 (54–70); a **Q8 = B**
não pede baixa (0) e soma o bloco "Saldos em aberto" com o cenário 46 (+1, no grupo 7); a **Q7 =
B** não soma aqui na ordem A: a linha do vendedor e a separação por beneficiário (+3 a 5) são da
2b, que sobe depois (seção 9); aqui só o rótulo da linha e a variante do cenário 39 (dentro do grupo
7). A faixa encolheu porque não há mais dúvida aberta; o teto de 68 cobre a 2b subindo antes (o
cenário 39 com as duas linhas). ~55 com a trava do lote como hotfix. *(13/10, quinta rodada)* Eram ~54 (47–61); a Q4 = A e a
Q5 = A não mudam a conta (a chave da conta de hoje já existia; o desfazer já estava contado); a Q6
tirou o "+1" que dependia da A e não pede código para a regra da realização (já é a de hoje: só
documentação e o cenário 39); os descontos e o saldo à vista (parte 4) somam ~+8 — o grupo 7
abaixo. *(13/10, quarta rodada)* Eram ~34 (29–39, o "~20 a
25" da 1b-Q12 mais o marco, a porta dos Acréscimos e as quatro peças da conferência de 13/10),
contados com a Q1 = A e a Q2 = C recomendadas; as respostas tiram o resync dos EducaManto (−2) e a
reescala do piso (−3), o piso em base custa +1; a taxa pela data de venda soma ~+6 e o pedido do
registro e da trava ~+18:

1. **Fundação** (~10): migration (duas tabelas, três colunas, preenchimento, linha inicial do
   histórico) e modelos; constantes; `verify_NNN.py` vermelho; comando do marco (teste e
   `--execute`); regressão main × branch montada; ensaio da migration em banco descartável.
2. **Pago gravado e travado** (~16): registro na liquidação (`liquidar_periodo`, `pay_seller_month`),
   lote só sobre o não pago com `with_for_update`, a guarda da linha liquidada, o item misto
   partido no builder, as portas recusando o item pago (API e Jinja), o gate do "Alterar status"
   do Jinja, o desfazer (endpoint, RBAC da Q5, auditoria, `EventLog`), resumo por evento e
   `valor_pago` na API de Comissões; cenários 29–36.
3. **Taxa da data de venda** (~6): `taxa_padrao_em`, `_get_commission_rate`, as duas cópias
   (`agenda_read.py`, Jinja), a gravação do histórico nas Configurações, `taxas_anteriores` na
   leitura; cenários 14, 37 e 38.
4. **Regra da diferença** (~11): o ramo do `:865`, a trava da linha do evento, base × piso,
   chamada à reconciliação da 1b, linha com `original_id` no primeiro repasse aberto, o piso que
   sobe com o acerto liquidado (e o marco do primeiro pagamento), o acerto cancelado sem linha
   liquidada, fora da EducaManto, `EventLog`, regra desligada sem marco; cenários 1–10, 24 e 26.
5. **Portas** (~3): Acréscimos (se a 3a não fez), orçamento, agrupamento (piso em base);
   cenários 11–13, 15–19 e 25.
6. **Telas e docs** (~8): o tipo `diferenca` e o `venda_de`; Comissões (selo, cadeado, bloco do
   evento, desfazer), Planilha (item pago), Configurações (vigência); typecheck, ruff, telas
   abertas; docs 01/02/03/04/05; cenários 20–23, 27 e 28.
7. *(Quinta rodada)* **Descontos e saldo** (~8): a coluna `motivo` e o preenchimento (na migration
   do grupo 1); o motivo passado por quem cria a linha; o fechamento com saldo na liquidação e a
   linha de saldo no ciclo seguinte; a linha de saldo fora do resgate do estorno órfão; o desfazer
   que cancela o saldo do lote; `descontos`, `saldo_anterior` e `kpis` na API; o bloco "Descontos e
   saldo" e o item de saldo negativo da Planilha; a regra da realização no `docs/04`; cenários 39–45.
   *(Sexta rodada: ~9)* Mais o bloco "Saldos em aberto" (`saldos_em_aberto` na API e na tela; Q8 =
   B) e o rótulo da linha do acréscimo do vendedor; cenário 46.

~~Efeito das dúvidas abertas: **Q7** = A (+5 [...]), B (+3 a 5, aqui ou na 2b, o que subir depois
[...]), C ou D (0). **Q8** = A (+1 [...]), B (0), C (+1 [...]).~~ *(Sexta rodada: Q7 = B — o +3 a
5 é da 2b na ordem A; Q8 = B — 0, mais o +1 do bloco.)* *(Conferência da sexta rodada)* **Q9**
= A ou B: 0 aqui na ordem A (o ramo da linha do vendedor no acerto, +1 a 2 com a B, é da 2b, que a
cria); se a 2b subir antes, +1 a 2 aqui. *(Sétima rodada)* **Q9 = A: 0 aqui em qualquer ordem**
— não há ramo da linha do vendedor; a exclusão pelo evento EducaManto já estava contada no grupo 4
—, e o +1 a 2 sai da 2b. A **2b-Q11 = A** e a **2b-Q13** também dão 0 aqui: a base dos 5% é da 2b
e chega à conta de hoje pela função única; o motivo novo do resumo por evento e as variantes do
cenário 39 cabem nos grupos 2 e 7. **Continua ~63 (57–68)**. Se a **trava do lote** subir antes como hotfix
à parte (seção 9 — liberado pela Q5), saem daqui ~8 (o lote só sobre o não pago, o item partido, as
portas recusando o item pago, o gate do Jinja e os cenários 29–32): fica **~55**. O hotfix da taxa e
do vendedor (seção 9) não entra nesta conta.

**Migrations**: uma, aditiva e reversível — duas `create_table` (marco e histórico da taxa), quatro
`add_column` nulas em `commission_payments` (*quinta rodada*: mais `motivo`), o `UPDATE` que
preenche `valor_pago = amount` nas linhas `pago`/`no_banco`, o que preenche o `motivo` das linhas
negativas que já existirem e o `INSERT` da linha inicial do histórico (2,5%, ou a padrão do dia
com a data da última mudança, se a recontagem achar uma). O `downgrade` derruba tabelas e colunas;
sem o marco a regra da diferença fica desligada; sem o histórico a taxa volta a ser a de hoje. Por
preencher linha existente, ensaio num banco descartável com dump fresco, rodando o `startCommand`
inteiro (`DEVELOPMENT.md` §Migrations). Reproduzir o build num venv 3.11 antes do push, como na
303.

**Comando no Shell do Render**: `marcar_comissoes_pagas.py --execute`, com `MANTO_SEM_THREADS=1`,
**na noite do deploy**, logo depois de o backend novo responder em `/api/` — o `--execute` não
passa por SSH. Antes, a recontagem só leitura da seção 3 em produção (inclusive as EducaManto de
outubro já pagas, a taxa própria de algum evento posta pela tela nova e o 288 × 287; *quarta
rodada* — se a taxa padrão mudou depois de 30/09, com a data, pelo `audit_logs`; os itens mistos
da Planilha; linhas `no_banco` à espera) e o modo de teste do comando, com o número de linhas que
ele gravaria. *(Conferência 13/10)* Entre o deploy e
o comando a regra está desligada; um pagamento de lote feito nesse intervalo não é problema (o
comando lê o que estiver liquidado na hora).

**Deploy**: noite própria, entre a 4 e a 5 do `ENCAVALAMENTO.md` (mexe no mesmo ramo da comissão
que a 1b e a 3a; não sobe junto de outra mudança de comissão), fora do horário da equipe.

## 11. Conferência

### Conferência de código — 13/10/2026 (revisor único, papel 1 de 3)

Contra a `main` em `f6ad283` (só leitura; banco por `sql_ro.py`). Abri de novo toda linha citada.

- **Confirmada, com precisão: a falha da taxa.** `PATCH /api/events/<id>/comercial` aceita
  `commission_rate` de Comercial ou Superadmin (`agenda_write.py:1123`, `:1144`), sem conferir
  dono do evento; `update_event_comercial` grava sem filtro (`event_ops.py:1136`); o campo é livre
  para `can_edit_core` (`agenda_read.py:199`; `ComercialSection.tsx:293-307`); o Jinja só deixa o
  Superadmin (`calendar/routes.py:940-946`). Achado a mais: **já hoje** a linha a pagar acompanha
  a taxa (`comissoes_ops.py:853-864` e o resync), então a falha mexe em dinheiro sem este item —
  o plano dizia "hoje isso não mexe em comissão paga" e tratava o risco como só da Q2. E o
  **vendedor** tem a mesma quebra (Jinja `calendar/routes.py:934-939` × React
  `agenda_write.py:1142`, `event_ops.py:1127` e `:863`). Sem rastro da taxa no histórico
  (`event_ops.py:1145-1151`); 0 eventos com taxa própria no espelho. O `[texto que mente]` saiu: o
  comentário Jinja é verdade no Jinja. Seção 2 reescrita; hotfix à parte na seção 9.
- **Caiu:** `update_event_core` (`:876`) como porta da taxa (seção 5) — a edição completa não grava
  `commission_rate` (só `event_ops.py:1136` e `calendar/routes.py:944` gravam).
- **Caiu:** "dez" regravações em 01–02/07 → **onze** (lista na seção 3). Os outros números
  bateram: 138 (08/06–23/09), 32 de 82 e R$ 4.577,11, os quatro de "paga ≠ conta" (270, 294, 311 =
  R$ 77,00; 405 +6,61; mesmo vendedor), 14 eventos/17 gravações, taxa 2,5 e 0 próprias, 0
  EducaManto paga, 1 vendedor ≠ beneficiário (287), 0 `a_pagar` com `original_id`, 0 linhas de
  R$ 0,00 pagas.
- **Linhas corrigidas:** `_sync_commission_payment` termina em `:876`; o ramo a pagar é
  `:853-864` (`:852` é o `if existing`); o `else` de `:866` existe (é o da linha nova — a frase
  "não há `else`" foi precisada).
- **Acrescentado à seção 2/3:** a DRE usa a conta do evento (`financeiro/routes.py:231`), não as
  linhas; o card "Comissão" soma as linhas vivas (`comissoes_ops.py:288-291`); a coluna "Data da
  venda" de Comissões mostra o `sale_date` da linha e a entrada não leva a nota
  (`ComissoesPage.tsx:254`, `:265`, `:438`, `:457`; `comissoes_ops.py:46-60`, `:343-355`) — o
  desenho dizia "a nota com a data da venda" na tela, o que não chegaria lá; as duas EducaManto a
  pagar (R$ 2.165,00 e R$ 600,00) devem estar pagas em 05/11; e o **288 × 287**: comissão a pagar
  de R$ 137,50 no principal pela mesma venda que já pagou R$ 137,50 no satélite (fora deste item,
  vai ao dono).
- Conferidas sem achado: `_comissao_existente` (`:776-801`), regra da 299 (`:689-773`),
  `ciclo_de_pagamento_expr` (`:188-216`), `liquidar_periodo` (`:219-251`),
  `_month_scoped_query` (`:296-316`), `_pending_reversals_query` (`:324-340`),
  `_build_commission_items` (`financeiro/routes.py:904-961`), as portas da tabela da seção 2
  (`agenda_write.py:973`, `:1019-1028`, `:1229`, `:1465-1502`, `:2226`; `group_ops.py:180-183`;
  `orcamento_evento_ops.py:403-408`; `calendar/routes.py:811`, `:955-956`, `:1483-1518`,
  `:3688`, `:3776`), `config_ops.py:33-36` (taxa padrão só pelo Superadmin,
  `admin_config_write.py:74-88`), RBAC de Planilha (`financeiro_read.py:667`) e Comissões
  (`:563-571`), `PLANO_BACKLOG_SETEMBRO.md:156-160`, restrição 23 do `ENCAVALAMENTO.md`, e os
  nomes da 1b citados (plano 1b, seção 4 e seção 9 "1e").
- Sem conferir: produção (a recontagem fica para o dia do deploy, seção 10).

### Revisão de negócio — 13/10/2026 (papel 2 de 3)

- **Q1 (EducaManto e o cachê)** — de negócio, não reabre nada: a pergunta respondida citava o
  cachê e a opção fala em "venda". Mantida; o "hoje não há caso" foi corrigido (as duas de outubro
  devem estar pagas no deploy).
- **Q2 (taxa)** — de negócio, mantida, recomendada C. Corrigido: a recomendação dizia que a C
  "tira o risco do campo aberto" — não tira, porque o campo aberto já mexe na comissão a pagar; a
  opção D ("B, e a taxa volta a ser só do Superadmin") saiu, porque quem pode mudar a taxa é
  hotfix de paridade à parte, não regra deste item.
- **Q3 (troca de vendedor) — removida.** Reabria o que a pergunta aceita já dizia ("trocar o
  vendedor depois do repasse não move comissão de um para outro", no "Por que importa" da 1b-Q12,
  citado na seção 1), e o plano 2b já lê assim. Virou a premissa 8; o cenário 16 deixou de ser
  "conforme a Q3".
- **Piso** — leitura fiel de "venda que sobe" sem pagar duas vezes; não é pergunta. Mas a
  definição estava errada ("o maior valor já alcançado"): o corte da 1b baixa o piso. Reescrita na
  regra, no bullet do piso e na premissa 3.
- **Diferença não paga que acompanha para baixo** (premissa 5) — fiel: reduzir o que não saiu não
  é "devolver", e é o que a linha a pagar já faz hoje.
- **Data da linha (repasse)** — fiel: o "próximo repasse" é a resposta à 1b-Q12, e a 1b-Q13 fala
  da data de venda, que não muda. Ajuste: na tela de Comissões a coluna "Data da venda" mostraria
  a data do repasse — o contrário da 1b-Q13 na frente do vendedor; passa a mostrar `venda_de`.
- **Marco do passado quieto** — fiel à 1b-Q7, à 3a-Q3 e ao "só conta mudança feita depois da
  entrega" da pergunta aceita; `max(pago, conta do dia)` não paga o que faltou nem desconta o que
  sobrou (405).
- **Perguntas finais:** Q1 e Q2, ambas em branco.

### Crítica de completude — 13/10/2026 (papel 3 de 3)

- **Concorrência** — faltava: duas gravações simultâneas criariam dois acertos (o `with_for_update`
  da 1b trava linhas existentes, não a que nasce). Trava da linha do evento (molde
  `sumico_ops.py:724-730`), premissa 14, cenário 24.
- **Pagamento desfeito** — faltava: `liquidar_periodo(..., "a_pagar")` e o "Alterar status" do
  Jinja devolvem a original ao ramo de hoje, e o acerto pendente pagaria a diferença duas vezes.
  Acerto cancelado sem linha liquidada; o caso do acerto já pago fica para o `/speckit-plan`.
  Premissa 15, cenário 26.
- **Grupo de vários dias** — faltava: o dia com comissão própria paga que vira satélite; sem somar
  ao piso do principal, a venda do principal que sobe para o total pagaria de novo. Seção 4 "No
  agrupamento", `group_ops.py` na seção 5, premissa 13, cenário 25. O 288 × 287 (seção 3) é o
  mesmo risco do lado da linha a pagar, fora deste item.
- **Corte da 1b + diferença** — a reconciliação funde o ajuste negativo pendente e a diferença numa
  linha (líquido certo, tipo a escolher); cenário 23 ampliado.
- **Cancelado** (cenário 18), **EducaManto** (Q1; a exceção da 1b para a EducaManto positiva não se
  aplica, porque a diferença só nasce depois do evento) e **evento do Google** (premissa 12: troca o
  título — tipo — e o elenco, não a venda) — cobertos; o tipo da linha paga se lê do
  `payable_from` sem a marca da 299 (seção 4).
- **Papéis e "deve falhar"** — só havia o de leitura (21). Entraram o 16 (a Comercial que se põe
  como vendedora não leva a diferença) e o 28 (Comercial não liquida o acerto: 403).
- **Gêmeos Jinja** — a Planilha Jinja usa o mesmo construtor (coberta); o Jinja de Comissões fica
  como está, com a data do repasse na coluna da venda (vai ao `docs/05`).
- **Migration e Shell do Render** — coerentes (só `create_table`; `--execute` no Shell). Corrigido
  o lugar do comando, que a seção 4 dava como `scripts/oneoff/` e a seção 5 como `specs/`: fica
  para o `/speckit-plan`. A recontagem antes do comando ganhou as EducaManto pagas, alguma taxa
  própria posta pela tela nova e o 288 × 287.
- **Dependências** — a 3b estava "depois ou junto", contra a restrição 23 (este item vem depois da
  noite do desconto): corrigido para "antes, noite 4", com o caso do desconto no verify daqui.
  Entrou o hotfix da taxa e do vendedor, antes e à parte.
- **Docs** — `docs/02` e `docs/05` ganharam a coluna "Data da venda"; o `docs/05` registra a
  falha da taxa e do vendedor só se o hotfix não tiver subido.
- **Tamanho** — de ~30 (25–35) para **~34 (29–39)**, ainda M.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos — este é o novo — depois da terceira rodada. Q1 e Q2 seguem
abertas, iguais; nenhuma pergunta nova. Mudanças marcadas "costura de 13/10".

**Quem cita este item agora** (antes, só a 1b, a 2b e a 3a; a 3a dizia "ainda sem plano"):
- **1b** (seção 9, bullet 1e) — o vocabulário que ela entrega bate com a seção 9 daqui; corrigido
  lá: a 2b-Q10 era descrita como "trocar tipo **ou vendedor**" — é só o tipo; a troca de vendedor
  é a premissa 8 daqui. E o hotfix entrou lá (mesmo endpoint do gate do cancelado).
- **2b** (seção 9, bullet novo) — a régua da troca de vendedor (a Q10 de lá e a premissa 8 daqui
  dizem o mesmo: a diferença vai a quem recebeu, a troca não move comissão); a Q1 daqui encosta no
  custo do elenco que a 2b mexe; as trocas de tipo sem tocar no evento caem na 2b-Q10.
- **3a** (seção 9) — "ainda sem plano" corrigido; as duas portas (B6, B10) como aqui.
- **3b** (seção 9, bloco novo) — o desconto como porta, este item depois da noite do desconto, o
  caso no verify daqui (cenário 12).
- **1c** — o hotfix muda a regra "do vivo" que a 1c-Q8 B e a 1c-Q11 citavam; as duas ganharam a
  frase no "Por que importa".

**Corrigido aqui**: seção 9, 2b — "Com a 2b-Q5 = C" lia como decidida uma pergunta aberta; e o
hotfix ganhou onde encosta e o lugar recomendado na ordem (noite 1, com 1d e 3a, primeiro da
fila, ou sozinho antes — `ENCAVALAMENTO.md`, seção 2).

**Conferido sem mudança**: 1b-Q15 (seção 9) citada como a 1b a dá; a premissa 8 × a Q3 que saiu ×
a 2b-Q10 — dizem o mesmo; restrição 23 (1b antes; depois da noite do desconto) — igual aqui e no
mapa.

**Fora deste arquivo**: `ENCAVALAMENTO.md` (linha nova na seção 1, porta 5 da seção 6, mínimo
para começar); `DUVIDAS.md` (Q1 e Q2 daqui, novas).

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

Contra a `main` em `f6ad283` (só leitura; banco por `sql_ro.py`, espelho de 30/09). Respostas:
**1e-Q1** = nenhuma ("Precisamos repensar sobre essa comissão no lucro"), **1e-Q2** = C com regra
nova (taxa da data de venda) e o **pedido novo** da seção 1 (o valor pago gravado e travado, à
vista na tela de Comissões). Linhas de resposta e leitura intocadas; "Consequência no plano"
acrescentada na Q1 e na Q2.

- **O defeito que o dono descreve existe hoje** (seção 2, primeiro achado, com arquivo:linha):
  (1) o item de comissão da Planilha soma pagas e não pagas do ciclo e vira "Não pago" com o total
  (`financeiro/routes.py:919-944`, `:955`); (2) o estado do item ("Pago", "No banco", "Não pago")
  passa por `liquidar_periodo`, que pega também as linhas `pago` (`comissoes_ops.py:244`) e as
  regrava, recarimbando a data (`:246-250`) — quatro portas, API e Jinja; (3) a paga devolvida a
  `a_pagar` (por esse "Não pago" ou pelo `set_commission_status` do Jinja, `routes.py:1549-1568`) é
  reescrita pelo resync com a conta de hoje (`comissoes_ops.py:853-864`, `:879-901`), e nada guarda o
  que foi pago (`models.py:946-986`). No espelho: o item de maio mostra R$ 2.133,88 "Não pago" com
  R$ 1.996,38 já pagos; julho e agosto foram marcados "pago" duas vezes (80 linhas com a data do
  segundo clique); "Não pago" usado 8 vezes, sempre pelo Superadmin (seção 3, linhas novas).
- **Pedido (seção 4, parte 1, nova)**: `valor_pago`, `liquidada_por_id` e `lote` gravados na
  liquidação; trava no modelo para linha liquidada; o lote só mexe no que não foi pago e trava as
  linhas; o item misto da Planilha em dois; desfazer como ato próprio (endpoint novo, **Q5**); a
  tela de Comissões com Pago × A pagar por evento e a conta de hoje conforme a **Q4**. Premissas
  16–19 e 22.
- **1e-Q2 (seção 4, parte 2, nova)**: histórico da taxa padrão com vigência no dia da mudança;
  `_get_commission_rate` pela data de venda, com as duas cópias que liam a padrão por conta própria
  (`agenda_read.py:356-367` e o Jinja `calendar/routes.py:1721-1723`); a linha a pagar de venda
  antiga deixa de pular para a taxa nova. Na parte 3, o **piso passou a ser em base** (venda − BV)
  e a reescala do piso saiu (seção 4, seção 5 — sai `event_ops.py` e a reescala em
  `calendar/routes.py` e `config_ops.py`); cenários 13 e 14 deixaram de ser "conforme a Q2", 37 e
  38 novos; premissas 3, 20 e 21.
- **1e-Q1**: a regra da diferença não age em EducaManto; saíram o resync dos EducaManto pagos, a
  porta do cachê, a frase da EducaManto em "Data" e as menções na premissa 10 e 12; cenário 15 =
  "nada nasce"; o repensar registrado na seção 9 como conversa e item próprios (não escrito).
- **Perguntas novas**: **Q4** (o vendedor vê a conta de hoje? recomendado B — só Financeiro e
  Superadmin) e **Q5** (quem desfaz um pagamento? recomendado A — só o Superadmin, por clique ou
  por linha, com motivo). Numeradas depois da Q3 removida.
- **Tamanho**: ~34 → **~54 (47–61)**, ainda M, no alto; ~46 se a trava do lote subir antes como
  hotfix (recomendado, seção 9). **Migration**: de "provável, uma tabela" para **sim, aditiva** —
  duas tabelas, três colunas, preenchimento das pagas (ensaio em banco descartável). **Nível**: 1,
  agora com endpoint novo e três domínios. **Dependências**: hotfix da taxa e do vendedor antes
  (continua; a Q2 respondida tira só o risco sobre a paga); 1b antes (agora também pela parte 1:
  `no_banco` em Comissões, `commission_lines`, o mesmo builder); a trava do lote, hotfix novo
  recomendado antes.
- **Recados a outros planos (não editados aqui)**: **2b**, seção 9 — a Q1 daqui não encosta mais
  no custo do elenco (EducaManto fora); **1b** — a trava da linha liquidada precisa deixar passar o
  `event_id` solto pela exclusão (`cancel_ops.py:173`); o builder partido e o `with_for_update` em
  `liquidar_periodo` mexem no que a 1b toca; o 288 × 287 aparece agora como "a pagar R$ 137,50" no
  item partido; **`ENCAVALAMENTO.md`** — tamanho, migration, a trava do lote como hotfix novo (ao
  lado do da taxa) e as perguntas 1e-Q4 e Q5; **`DUVIDAS.md`** — Q1 e Q2 respondidas, Q4 e Q5
  novas (regerar com `gerar_duvidas.py`).
- **Não conferido**: produção (a recontagem fica para o dia do deploy, seção 10); a tela de
  Comissões e a Planilha abertas (só o código, `ComissoesPage.tsx`, `lib/pagamentos.ts:49-54`).

### Conferência das respostas de 13/10/2026 (quarta rodada)

Revisor de fidelidade, só leitura. Lidas as respostas das quatro rodadas que tocam o item
(1b-Q3, Q7, Q12, Q13; 3a-Q3; 1e-Q1, 1e-Q2 e o pedido novo) contra o plano inteiro.

**À letra**: **1e-Q2** — a taxa da data de venda vale do dia da mudança ("a partir desse dia",
inclusive o próprio dia), sem data retroativa, para pagas e a pagar; nenhuma diferença nasce da
taxa; a taxa própria do evento vale por cima (o exemplo do dono é a "comissão configurada").
**1e-Q1** — a EducaManto fica fora do acerto; o repensar é conversa e item próprios, não escrito.
**Pedido novo** — o valor pago gravado na liquidação e nunca mais mexido ("snapshot"), a trava
no modelo ("travar quando pago"), o item da Planilha partido e a tela de Comissões por evento,
para o vendedor (nos dele) e o Superadmin ("onde o vendedor pode checar e o superadmin").

**Decisão virada pergunta — Q6 nova.** A premissa 20 deixava a **taxa EducaManto** fora da regra
da data de venda até o repensar. A Q2 deu a regra sem exceção e a Q1 manda repensar a conta sobre
o lucro, não quando uma taxa nova passa a valer; o que acontece com a comissão EducaManto a pagar
quando a taxa dela muda é dinheiro que as palavras não fecham. Virou a **Q6** (recomendado A:
também pela data de venda, +1 tarefa); premissa 20 riscada; parte 2, seção 5 (`config_ops.py`),
"O que NÃO fazer", seção 9, consequência da Q1, seção 10 e cenário 39 (condicional) seguem a Q6.

**Infidelidade corrigida — "Pago" com o "No banco" dentro.** A tela de Comissões somava em **Pago**
o `valor_pago` de toda linha liquidada, `no_banco` inclusive, enquanto a premissa 19 trata o "No
banco" como "dinheiro que não foi pago" (volta a "não pago" pelo Financeiro) e o dono pediu "bem
explícito … o que já foi pago e o que não foi pago". Agora o bloco do evento tem **Pago**, **No
banco** (quando houver) e **A pagar** — parte 1, contrato (`evento.no_banco`), Frontend, cenário
35 e a Q4.

**Q4 — não contradiz o pedido.** Em todas as opções o vendedor vê Pago, No banco e A pagar dos
eventos dele, que é o que ele pode "checar"; a pergunta é só sobre um número a mais (a conta de
hoje), que o pedido não menciona e que mostraria ao vendedor dinheiro que a regra decidiu não
pagar. Deixei isso dito no "Por que importa" ("em qualquer opção abaixo") e nas opções; corrigido
também "taxa × venda" (é sobre a venda sem o BV). **Q5** — de negócio e bem formada; a citação
da 2a-Q5 passou às palavras dela ("Somente superadmin").

**Hotfix da trava do lote — estava claro só na seção 9.** O resumo e o cabeçalho não diziam que
ele é recomendado antes; agora dizem (resumo: o que vai no hotfix e o que fica; cabeçalho: ~46
com ele). Na seção 9, o item ganhou o que **entra** no hotfix e o que **não entra** (o
`valor_pago`, o lote e o autor, a guarda no modelo, a tela por evento e o desfazer com motivo
precisam de coluna e ficam na 1e), e o que vale no intervalo.

**Resto corrigido**: seção 2 dizia que o "Não pago" foi usado "duas vezes, as duas como
desfazer" — a seção 3 e a Q5 dizem oito, duas delas desfazendo; ficou oito.

Linhas "Resposta do dono" e "Leitura" intocadas; a "Consequência" da Q1 ganhou a remissão à Q6.
Abertas: Q4, Q5 e **Q6** (próximo número livre depois da Q5). **Fiel: sim**, com as correções
acima. **Fora deste arquivo**: `DUVIDAS.md` — regerar (Q6 nova; Q4 com "No banco");
`ENCAVALAMENTO.md` — a 1e-Q6 e o "+1".

### Costura entre planos — 13/10/2026 (quarta rodada)

Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono" e "Leitura" intactas; nenhuma pergunta nova nem
removida (abertas: Q4, Q5 e Q6). Mudanças marcadas "costura de 13/10, quarta rodada".

**Corrigido aqui** (seção 9):
- **Bullet 1b — as exceções da guarda.** Citava só o `event_id` solto pela exclusão; a 1b lista
  dois toques em linha paga — também o `event_id` trocado na passagem da venda do 1º dia
  (`group_ops.passar_venda`, 1b-Q5 = B). Os dois entram; a reconciliação, o vendedor trocado e o
  recongelamento da 1b só criam ajuste.
- **Bullet 1b — a 1b-Q15 estava "aberta"**: respondida A (DRE do mês do novo 1º dia).
- **Bullet 1b — 1b-Q16 e 1b-Q17 citadas.** A Q17 (taxa corrigida no cancelado com comissão paga)
  é onde se decide se o "taxa nunca gera diferença" da Q2 daqui vale no cancelado; a Q16 (o
  vendedor antigo do cancelado devolve?) é o lado cancelado da premissa 8 daqui. Nenhuma pede
  nada a este item. E o congelamento da taxa no ato (`event_cancellations.commission_rate`) dito
  com o nome da 1b, com a Q6 alcançando a EducaManto.
- **Hotfixes — a ordem entre eles** (não estava escrita): os dois na noite 1, antes da 1b;
  primeiro o da taxa e do vendedor (sem pergunta pendente), depois o da trava do lote (precisa da
  Q5 ou da recomendada). A regra da taxa pela data de venda **não** cabe em hotfix (a 1b dizia
  que o da taxa era "candidato natural" — corrigido lá): até este item, a restrição de não mudar a
  taxa padrão (e a EducaManto, com a Q6 = A).
- **Bullet 3a — a 3a-Q8** (BV em reais à mão acompanha a venda?) muda a base, não a regra daqui.
- **Bullet 2b** — a 2b citava a premissa 20, que virou a Q6; corrigido lá.

**Conferido nos dois lados, sem mudança**: a trava do lote (o que entra no hotfix e o que fica
aqui) agora igual na 1b; a 1e-Q2 citada igual na 1b (taxa congelada no ato, data de venda
corrigida relê a taxa), na 1c e na 2b; a 1e-Q1 como "em revisão" na 2b; a Q4 e a Q5 não são
citadas por outro plano além da 1b (Q5, no hotfix) — nenhum outro plano mexe na tela de
Comissões nem no desfazer.

**Fora deste arquivo**: 1b (as duas travas separadas; a regra fora do hotfix; Deploy depois dos
dois hotfixes); 2b (Q6 no lugar da premissa 20); `ENCAVALAMENTO.md` (os dois hotfixes e a ordem;
a restrição da taxa; 1e ~54 ou ~46).

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

Contra a `main` em `f6ad283` (só leitura; banco por `sql_ro.py`, espelho de 30/09). Respostas:
**1e-Q4** = A, **1e-Q5** = A (lido), **1e-Q6** = nenhuma, regra nova (data de realização), e o
efeito aqui da **1b-Q16** = A e da **2b-Q10** = C (lido). Linhas "Resposta do dono" e "Leitura"
intocadas; "Consequência no plano" acrescentada na Q4, Q5 e Q6; a da Q1 corrigida (taxa
EducaManto).

- **Q4 = A** — a conta de hoje vai a todo papel que vê a linha, o vendedor inclusive (nos dele),
  com o motivo da diferença; "acumulado em tempo real" = cartões do topo com conta de hoje e
  descontos, recalculados a cada abertura (premissa 26). Parte 1, contratos, Frontend, cenário 35
  (o que deve falhar passa a ser o vendedor de fora), premissa 22.
- **Q5 = A** — desfazer só o Superadmin, só para o pago por engano, motivo obrigatório; o Jinja
  recusa a saída de `pago` (não pede motivo); o "No banco" → "não pago" continua com o Financeiro
  (premissa 19). Parte 1, contrato (403 ao Financeiro), cenários 26, 32 e 33. **O hotfix da trava do
  lote está liberado** (resumo e seção 9): "Não pago" de linha paga só do Superadmin, com o motivo
  no `detail` da auditoria, sem coluna.
- **Q6** — conferido no código: hoje o evento EducaManto com responsável tem **um** beneficiário, o
  responsável (`_commission_beneficiary`, `comissoes_ops.py:643-653`), e a linha dele já entra pelo
  mês da realização (`payable_from` = dia do evento, `:841-846`; a Planilha de X paga no dia 5 o
  ciclo de X−1, `financeiro/routes.py:1054-1058`, `financeiro_read.py:716-720`) — para o
  responsável, a resposta é a regra de hoje. O **vendedor** do evento EducaManto não recebe
  comissão pelo sistema (espelho: o show de 03/10 tem vendedor e só o responsável tem linha; seção
  3). A frase do dono pede uma comissão que não existe — virou a **Q7**, não suposição. Novo: seção
  2 ("EducaManto — quem recebe e quando"), parte 5, cenário 39 (substitui o antigo, condicional à Q6
  = A), premissa 24 (vários dias: o 1º). A taxa EducaManto volta a ficar como hoje até o repensar
  (premissa 20 reescrita; saíram o "+1", a coluna no histórico e as menções "com a Q6 = A" na parte
  2, seção 5, "O que NÃO fazer" e seção 9).
- **1b-Q16 = A e 2b-Q10 = C — a parte 4 nova.** A tela de Comissões ganha, por vendedor, "Descontos
  e saldo": cada desconto com evento, motivo (cancelamento, corte de dia, troca de vendedor, troca
  de tipo, correção de taxa ou data, exclusão), valor, de que comissão paga sai e em que repasse é
  descontado. Achado no código (seção 2): o item da Planilha de soma negativa vira um item de valor
  negativo com o seletor de estado comum, e nada leva o resto ao mês seguinte; o motivo não fica em
  campo nenhum. Desenho: coluna `motivo` (conjunto fechado; premissa 25); o ciclo negativo se fecha
  com "Fechar com saldo" e o que sobra vira **uma** linha de saldo do vendedor (sem `event_id`) no
  ciclo seguinte, abatendo tudo o que couber, sem limite por mês (premissa 23); cuidado com o resgate
  do estorno órfão da 1b. Contratos, seção 5, cenários 40–45, seção 3 (0 ciclos negativos hoje; os
  2 negativos são os órfãos pagos).
- **Perguntas novas**: **Q7** — no evento EducaManto, o vendedor também recebe comissão?
  (recomendado B: a "comissão do vendedor" é o acréscimo da calculadora EducaManto, levado ao evento
  e pago pela data de realização; sem percentual novo). **Q8** — o saldo negativo de quem não tem
  mais comissão a receber (recomendado A: fica à vista; só o Superadmin dá baixa, com motivo).
- **Recado do agente da 2b, aplicado**: a Q7 = B pressupunha que a 2b levasse a "comissão do
  vendedor" ao evento, e nenhuma opção da **2b-Q4** faz isso hoje (na E de lá só a parte BV entra; a
  comissão de quem vendeu segue por fora). A Q7 agora cita a 2b-Q4 e diz como as duas se combinam
  (B daqui pede à E de lá a parte do vendedor; C de lá esvazia a B daqui; A daqui faz o acréscimo de
  lá deixar de ser comissão); parte 5 e seção 9 (bullet 2b) idem. Confirmado pela 2b o mesmo que
  conferi: um beneficiário só, e a linha dele pela data do evento.
- **Tamanho**: ~54 → **~62 (54–70)**, M–G; ~54 com a trava do lote como hotfix (liberado). Q7 até
  +5; Q8 = A +1. **Migration**: quatro colunas (mais `motivo`) e o preenchimento do motivo das
  negativas que já existirem.
- **Recados a outros planos (não editados aqui)**: **1b** — passar a causa de cada ajuste negativo
  à linha (coluna `motivo` daqui, ou marca por causa na nota se a 1b subir antes); a linha de saldo
  fora do `_pending_reversals_query` com `event_id IS NULL`; a dívida "vendedor sem repasse futuro"
  passa a ser a linha de saldo daqui + a 1e-Q8; a taxa EducaManto congelada no cancelado não segue
  "Q6 = A" (a Q6 não decidiu taxa). **2b** — 2b-Q10 = C: a troca de tipo passa `motivo =
  troca_de_tipo` ao criar o desconto; na troca **para** EducaManto, a linha do responsável espera a
  realização quando o show não aconteceu (1e-Q6), não o "próximo repasse"; a 2b-Q4 × 1e-Q7 (acima);
  a 2b deixa de citar a 1e-Q6 como "aberta, sobre a taxa". **`ENCAVALAMENTO.md`** — 1e ~62 ou ~54;
  hotfix da trava do lote liberado (Q5 = A); restrição de não mudar a taxa EducaManto até o repensar
  (sem "com a Q6 = A"); perguntas 1e-Q7 e Q8. **`DUVIDAS.md`** — Q4, Q5, Q6 respondidas; Q7 e Q8
  novas (regerar com `gerar_duvidas.py`).
- **Não conferido**: produção (recontagem no dia do deploy); as telas abertas.

### Conferência das respostas de 13/10/2026 (quinta rodada)

Revisor de fidelidade, só este arquivo (Edit). Código conferido por `git show HEAD:`
(`financeiro_read.py:548-595` — o recorte do Comercial é `seller_filter = current_user.id`;
`comissoes_ops.py:313-314`, `:636-653`, `:836-862`). Linhas "Resposta do dono" e "Leitura"
intactas; numeração das abertas intacta (Q7, Q8).

- **1e-Q6 × a comissão do vendedor no EducaManto — fiel.** Nenhum trecho cria comissão de vendedor
  no EducaManto: parte 5, "O que NÃO fazer", seção 9 e cenário 39 dizem "até a Q7, não". A Q7 cita
  a **2b-Q4** e diz como as duas se combinam (B daqui pede à E de lá a parte do vendedor; C de lá
  esvazia a B daqui; A daqui faz o acréscimo de lá deixar de ser comissão). A 1b registra o mesmo
  como "decisão a confirmar" e a 2b, como "não supus" — os três dizem igual. Ajuste de forma: o
  título da Q7 terminava numa frase depois do "?" — reescrito para terminar na pergunta, com o
  marcador no fim, sem mudar o sentido nem as opções.
- **O saldo negativo (parte 4, premissa 23) — o "sem teto" fecha pelas palavras; uma lacuna
  corrigida.** "Gerar um saldo negativo em uma comissão futura" só acontece se o desconto consome
  a comissão futura inteira; um teto mensal faria a comissão diminuir, nunca ficar negativa — seria
  regra nova. Fica premissa, agora com o porquê escrito (premissa 23). **Infidelidade achada**: sem
  fechamento automático, o ciclo negativo que ninguém fechasse ficaria ao lado do ciclo seguinte, e
  o item do mês seguinte seria pago **inteiro** — o desconto não cairia em "comissão futura"
  nenhuma. Corrigido como mecanismo (não regra nova): o item dos ciclos seguintes recusa "Pago" e
  "No banco" enquanto houver saldo anterior aberto (parte 4, "O saldo não pode ser pulado";
  alternativa para o `/speckit-plan`: levar o resto sozinho na virada do mês); cenário 41 ganhou a
  variante com mutação. O "Fechar com saldo" é o clique de hoje (Financeiro e Superadmin) e não
  decide nada de dinheiro: liquida o que já existe.
- **1e-Q5 lida — agora marcada como leitura.** O cabeçalho, o resumo, a parte 1 e o hotfix da
  seção 9 davam "só o Superadmin" como decidido; a Leitura diz que é a recomendada, porque a
  resposta não diz quem. Os quatro lugares passaram a dizer "leitura" e o que muda se o dono
  corrigir (só o gate, o contrato e o cenário 33). O resto da Q5 é à letra: desfazer existe, só para
  o pago marcado sem querer, com motivo.
- **1e-Q4 — fiel**, com uma precisão (costura, abaixo): "os eventos dele" é pela linha.
- **Restos**: nenhum resto da Q6 = A/B como opção (a taxa EducaManto fica como hoje, premissa 20;
  os "com a Q6 = A" estão riscados). Nenhuma pergunta aberta com resposta inventada.
- **Tamanho**: a guarda do saldo é +1 dentro do grupo 7 — **~62** (54–70) continua; **~54** com a
  trava do lote como hotfix.

Fiel: **sim**, depois das correções acima.

### Costura entre planos — 13/10/2026 (quinta rodada)

- **O motivo do ajuste — 1b × 1e × 2b.** A 1b grava a causa como prefixo da nota por uma constante
  em `app/constants.py`; a 1e cria a coluna `motivo`. Diziam o mesmo em espírito, mas não batiam
  item a item: a 1b tem dois textos para "correção" (taxa e venda) e dois para a troca de vendedor
  (devolve × recebe), não tinha o da exclusão nem o da troca de tipo; a 1e tinha `exclusao` e
  `troca_de_tipo` sem prefixo correspondente. Agora a parte 4 traz o **mapa prefixo → código** (seis
  causas, positivas ou negativas), a 1b ganhou "Exclusão do evento" e o espaço da 2b na mesma
  constante, e a 2b grava "Troca de tipo" por ela. A coluna é preenchida a partir do prefixo; depois
  da 1e, grava-se os dois.
- **O recorte do vendedor (1e-Q4) — pela linha, não pelo evento.** Recado da 1b aplicado: "o
  vendedor vê os eventos dele" lê o **beneficiário da linha** (`CommissionPayment.seller_id`, o
  filtro de hoje), nunca o vendedor atual do evento — o vendedor antigo de um cancelado com vendedor
  trocado vê o próprio saldo negativo. Parte 1 (resumo por evento e conta de hoje do Comercial só
  com as linhas dele; alvo por beneficiário), parte 4 ("Quem vê"), premissa 22, cenário 45 (com
  mutação).
- **A linha de saldo × o resgate do estorno órfão** — os dois planos dizem o mesmo: a 1b faz do
  "estorno órfão" um predicado só, e a 1e acrescenta nele a exclusão de `motivo = "saldo"`
  (parte 4; plano 1b, seção 4).
- **A troca para EducaManto × a realização (2b-Q10 = C × 1e-Q6)** — os dois dizem o mesmo: a linha
  do responsável espera o show quando ele ainda não aconteceu; a do vendedor, na troca para fora,
  segue a data de venda. Nada a mudar.
- **1b-Q18 (nova lá)** citada na seção 9 (1b): com a A, nada muda aqui.
- **Recados (fora deste arquivo, aplicados nos planos)**: 1b — "Exclusão do evento" e o espaço da
  troca de tipo na constante; 2b — o motivo "Troca de tipo" pela constante da 1b e a 1b-Q18 no
  lugar do "é da 1b/1e". `ENCAVALAMENTO.md` — 1e ~62/~54, Q5 lida, Q7 e Q8.

### Respostas do dono aplicadas — 13/10/2026 (sexta rodada)

Contra a `main` em `f6ad283` (só leitura; `financeiro_read.py:548-595` aberto por `git show
HEAD:`). Respostas: **1e-Q7** = B e **1e-Q8** = B, e o efeito aqui da **2b-Q4** = B ("o acréscimo é
comissão") e da **1b-Q18** = A. Linhas "Resposta do dono" e "Leitura" intocadas; "Consequência no
plano" acrescentada na Q7 e na Q8. O plano 2b, que constrói a linha do vendedor, está sendo
atualizado em paralelo e **não** foi editado.

- **Q7 = B** — no EducaManto a comissão do vendedor é o acréscimo da calculadora (zero sem ele); o
  responsável segue com os 5% do lucro; a regra inteira "a gente vai decidir em breve". **Quem
  constrói**: a 2b (leva o acréscimo ao evento, cria a segunda linha da venda com `payable_from` =
  dia do evento, separa por beneficiário em `_comissao_existente` e na reconciliação, e dá a conta
  de hoje por beneficiário). **Este item**: mostra a linha na tela de Comissões (rótulo "Comissão
  EducaManto — acréscimo do vendedor"; o vendedor vê a dele, com a conta de hoje dele), aplica a
  regra da realização (1e-Q6: "tanto do vendedor quanto do [responsável]") por escrito no `docs/04`
  e no cenário 39, e lhe dá registro e trava (parte 1) como a toda linha paga. Seções 1, 2, 4
  (partes 1, 3 e 5, contratos, Frontend, "O que NÃO fazer"), 5, 6 (cenário 39), 9 e 10.
- **A linha do vendedor fica fora do acerto? — sim, sem pergunta nova (premissa 27).** A 1e-Q1 tirou
  do acerto "a comissão no lucro"; a linha do vendedor não é sobre o lucro, então conferi se a
  resposta fecha por outro caminho: fecha. A comissão dele é "o que ele coloca a mais **na hora da
  venda**" — valor em reais fixado na venda, não taxa sobre ela —, então a venda que sobe não a
  mexe e a parte 3 (subida × taxa) não tem o que pagar; e a regra EducaManto inteira está "para
  decidir em breve". O único resto — o acréscimo corrigido para mais depois de pago — fica sem
  diferença até o repensar, escrito como premissa com "se quiser, é só dizer" (+1 a 2), e herdado
  pelo repensar (seção 9).
- **Q8 = B** — saiu o desenho de "dar baixa" (o recomendado A da Q8, que a parte 4 citava): nada no
  sistema fecha o saldo (nem botão, nem endpoint, nem prazo). "Anotado e fácil de achar" virou o
  bloco **"Saldos em aberto"** da tela de Comissões, fora do recorte do mês e lido das próprias
  linhas — achado no código: o seletor de vendedores da tela só lista quem tem o papel Comercial
  (`financeiro_read.py:586-593`), e quem sai da empresa e perde o papel sumiria dele (premissa 28).
  Parte 4, contratos (`saldos_em_aberto`), "O que NÃO fazer", seção 5, cenário 46, docs.
- **1b-Q18 = A** (seção 9, bullet 1b): a parte 5 daqui não muda; a linha do vendedor no EducaManto
  segue a mesma data no corte do 1º dia; no cancelado ela é "comissão" para a 1b-Q2 (registrado lá).
- **Perguntas novas**: nenhuma. **Abertas**: nenhuma.
- **Tamanho**: ~62 (54–70) → **~63 (57–68)**, M–G; **~55** com a trava do lote como hotfix. Q8 = B
  +1 (o bloco); Q7 = B 0 aqui na ordem A (o +3 a 5 é da 2b). Migration igual.
- **Recados (não editados aqui)**: **2b** — a linha do vendedor é dela, com `payable_from` = dia do
  evento (o 1º do grupo; com a 2b-Q1 = B os dias nascem juntos), o motivo nulo (comissão da venda),
  a separação por beneficiário (+3 a 5) e a conta de hoje por beneficiário que a parte 1 daqui
  mostra; o que acontece com a linha do acréscimo na troca de tipo (2b-Q10 = C) e se o acréscimo
  entra na base do lucro dos 5% do responsável são da 2b ou do repensar. **`ENCAVALAMENTO.md`** —
  1e ~63/~55, nenhuma aberta. **`DUVIDAS.md`** — Q7 e Q8 respondidas (regerar com
  `gerar_duvidas.py`).
- **Não conferido**: produção; as telas abertas.

### Conferência das respostas de 13/10/2026 (sexta rodada)

_Revisor de fidelidade; só este arquivo e os vizinhos pela costura (Edit). Linhas "Resposta do
dono"/"Leitura" intactas; numeração das respostas igual; nenhuma resposta inventada._

- **Q7 = B e Q8 = B à letra**: conferidas no plano inteiro (cabeçalho, seção 1, partes 1, 3, 4 e 5,
  contratos, "O que NÃO fazer", premissas 27 e 28, seções 9 e 10). A Q8 = B não ganhou baixa,
  prazo nem perdão em lugar nenhum; o bloco "Saldos em aberto" é leitura de "anotado para a
  negociação". Fiel.
- **Decisão de dinheiro deixada como premissa → virou pergunta (Q9, nova).** A premissa 27 dizia
  que a comissão do vendedor no EducaManto fica **fora do acerto** e que o acréscimo corrigido para
  mais depois de pago não gera diferença, "se você quiser … é só dizer". É dinheiro do vendedor que
  as palavras não fecham: a 1e-Q1 tirou do acerto "a comissão no lucro" (a do responsável), não a
  do vendedor; e a primeira razão da premissa ("a venda que sobe não a mexe — é valor fixado na
  venda") cai se a **2b-Q12**, aberta, sair na recomendada B (a comissão do vendedor acompanha a
  venda na mesma proporção). **Q9**: recomendada B (a regra da 1b-Q12 vale para ela: a subida
  depois de paga vai ao próximo repasse; a descida não desconta), +1 a 2 tarefas **na 2b** (que
  cria a linha e sobe depois na ordem A). Premissa 27 riscada com a nota; parte 3 ("Quando age"),
  parte 5 ("Fora do acerto" → "No acerto ou fora é a Q9"), seção 5 (`comissoes_ops.py`), "O que
  NÃO fazer", cenário 39, seção 1, cabeçalho (Abertas: Q9), seções 9 e 10 (0 aqui na ordem A).
- **Restos**: nenhum resto de opção não escolhida nas Q7/Q8.
- **Fiel**: sim, com a Q9 aberta no lugar da premissa 27.

### Costura entre planos — 13/10/2026 (sexta rodada)

- **2b → 1e (recados do topo da seção 9 da 2b)**: (a) a 1e-Q7 deixa de citar "a E da 2b-Q4" —
  feito por nota no corpo e na Consequência (o corpo e a opção B são o que o dono leu e não se
  reescrevem; a nota diz que a 2b-Q4 saiu B e o acréscimo inteiro é a comissão do vendedor); (b)
  a linha do vendedor construída pela 2b, com `payable_from` = dia do evento e sem `motivo` — já
  estava; (c) "fora do acerto da 1e" — virou a **1e-Q9** (acima), e a 2b passa a citá-la; (d) a
  **2b-Q11** (o acréscimo sai da base dos 5%?) passou a ser citada na seção 9, no bullet do
  repensar.
- **1e → 2b**: a 2b-Q12, opção B, dizia "depois de paga, fica como foi paga" — decisão que é da
  1e-Q9; a 2b passa a dizer "depois de paga, a subida segue a 1e-Q9" (feito lá).

### Respostas do dono aplicadas — 13/10/2026 (sétima rodada)

Código conferido por `git show HEAD:` (HEAD = `0f30158`, branch da 304; `app/financeiro`,
`app/calendar/casting_ops.py` e `app/models.py` sem diferença contra `f6ad283`). Respostas: **1e-Q9**
= A (contra a recomendada B) e o efeito aqui da **2b-Q11** = A, **2b-Q12** = B e **2b-Q13** = C
(lida). Linhas "Resposta do dono" e "Leitura" intocadas; "Consequência no plano" acrescentada na
Q9; a da Q1 e a da Q7 ganharam a nota da sétima rodada.

- **Q9 = A** — a comissão do vendedor no EducaManto, depois de paga, não muda até o repensar; sem
  "Diferença de venda" para ela. O acerto (parte 3) volta a excluir o **evento** EducaManto com
  responsável inteiro — as duas linhas —, sem ramo por linha; antes de paga, a linha acompanha a
  venda na proporção (2b-Q12 = B). Novo motivo na conta de hoje do resumo por evento ("comissão
  EducaManto já paga — não muda até a regra ser repensada"). Cabeçalho (Abertas: nenhuma), resumo,
  seção 1 (as quatro respostas), partes 1, 3 e 5, "O que NÃO fazer", seção 5, cenário 39 (nada
  nasce em nenhuma das duas; mutação com a exclusão só do responsável), premissa 27 (vira a
  resposta), premissa 30 nova (a Q9 é do evento vivo: o cancelado segue a 1b-Q2; o desfazer da Q5
  devolve a linha a "a pagar"), seções 9 e 10.
- **2b-Q11 = A — onde toca este item.** A base dos 5% (`_event_commission`,
  `comissoes_ops.py:669-678`) é da 2b; aqui nada se calcula, mas a conta de hoje do responsável
  (parte 1) a lê pela função única (`comissao_cheia_do_evento`, da 1b), a DRE já usa a conta do
  evento (`financeiro/routes.py:230` — o plano citava `:231`, corrigido nas seções 2 e 4) e o
  `docs/04` cita a base nova. **Leitura nova (premissa 29)**: com a comissão do vendedor paga e a do
  responsável ainda a pagar, a base desconta o **valor pago** do vendedor (a Q9 diz que, paga, ela
  fica como foi paga) — R$ 7,50 a mais para o responsável no exemplo de R$ 44.700 subindo 10%;
  janela curta, porque as duas são do mesmo ciclo. Ficou premissa, não pergunta: as palavras
  ("comissão do vendedor" + "não muda mais") fecham; se o dono quiser a conta proporcional, muda só
  a função da 2b.
- **2b-Q13 — nenhuma leitura antiga aqui para corrigir** (o plano 1e nunca disse "fornecedor fora
  das vagas" nem "Gasto Extra"). Conferido no código: os "cachês" da conta são `_event_cost`
  (`comissoes_ops.py:599-612`) — vagas com artista, menos a "Técnico de Som (Presença)"
  (`casting_ops.py:39-58`); a vaga paga do SHOW é a "Técnico de Som" (`calendar/routes.py:76`); o
  Gasto Extra não é lido em `comissoes_ops.py`. Então a vaga paga do fornecedor dos técnicos baixa
  os 5% sem código daqui, e o Gasto Extra continua fora — como o dono confirmou. Acrescentado à
  seção 2 (bullet da conta), à tabela das portas, à parte 5 e ao cenário 15.
- **Perguntas novas**: nenhuma. **Abertas**: nenhuma.
- **Tamanho**: **~63 (57–68)**, igual; **~55** com a trava do lote como hotfix. Q9 = A: 0 aqui em
  qualquer ordem. **Migration** igual.
- **Recados (não editados aqui)**: **2b** — sai o ramo da linha `vendedor_edu` no acerto da 1e e o
  cenário dele (−1 a 2; seção 4 "Comissão do vendedor", seção 9 bullet 1e, seção 10, a linha da
  tabela de tamanho que somava "1e-Q9 = B +1 a 2"); a base dos 5% desconta a comissão do vendedor
  como está no evento — paga, o valor pago (premissa 29 daqui; verify da 2b com a variante "vendedor
  pago, responsável a pagar, venda sobe"); a conta de hoje por beneficiário (alvo do vendedor =
  acréscimo na proporção da venda; do responsável = 5% da base nova) é a que a parte 1 daqui lê.
  **1b** — nada muda: a linha do vendedor no cancelado continua "comissão" para a 1b-Q2 (premissa
  30). **`ENCAVALAMENTO.md`** — 1e sem aberta (Q9 = A, contra a recomendada); a linha "1e-Q9 = A
  → −1 a 2 na 2b" vira o efeito real; restrição 28 (2b depois da 1e) segue dura pela 2b-Q10 = C,
  sem o motivo da 1e-Q9 = B. **`DUVIDAS.md`** — Q9 respondida (regerar com `gerar_duvidas.py`).
- **Não conferido**: produção; as telas abertas.

### Conferência das respostas de 13/10/2026 (sétima rodada)

_Revisor de fidelidade; diff contra a cópia de antes da rodada, leitura das passagens que citam a
Q9, a 2b-Q11, a 2b-Q12 e a 2b-Q13 (cabeçalho, resumo, seções 1, 2, 4 partes 1, 3 e 5, "O que NÃO
fazer", 5, 6 cenários 15 e 39, 7, 8 premissas 27 a 30, 9 e 10). Linhas "Resposta do dono"/"Leitura"
intactas; a Q9 só ganhou a "Consequência no plano"._

- **Q9 = A à letra** ("depois de paga não muda mais — nem com a venda que sobe, nem com o acréscimo
  corrigido para mais"): o acerto exclui o evento EducaManto com responsável inteiro; nenhum resto
  da B de pé fora dos riscados (o "+1 a 2 na 2b", a "Diferença de venda" do vendedor, o ramo por
  linha — todos riscados ou reescritos; cenário 39 com "nada nasce em nenhuma das duas" e a mutação
  certa). Fiel.
- **Premissa 29** (com a do vendedor paga e a do responsável a pagar, a base dos 5% desconta o
  **valor pago**) — conferida se é decisão de dinheiro sem pergunta: **não é**. As palavras fecham
  a conta: a 2b-Q11 = A tira "a comissão do vendedor" da base, e a Q9 = A diz que, paga, ela "não
  muda mais" — a comissão do vendedor, naquele momento, **é** o valor pago; a leitura
  "proporcional" descontaria uma comissão que ninguém recebe. Janela curta (as duas linhas são do
  mesmo ciclo), R$ 7,50 no exemplo, e o texto diz qual é a outra leitura. Fica premissa.
- **Premissa 30** (a Q9 vale para o evento vivo; o cancelado segue a 1b-Q2; o desfazer da Q5 devolve
  a linha a "a pagar") — conferida contra a 1b: a pergunta da Q9 é só sobre a **subida** (as duas
  causas que ela lista), a 1b já trata a linha do vendedor no cancelado como "comissão" (1b-Q2,
  conferência da sexta rodada de lá) e o ajuste da EducaManto paga no cancelado já está desenhado
  lá; o desfazer apaga um pagamento que não houve. Não é decisão nova. Fica premissa.
- **2b-Q13 aqui**: nenhum resto de "fornecedor fora das vagas / Gasto Extra" (o plano nunca disse);
  as citações de `_event_cost` e da vaga paga do SHOW batem com a seção 2.7 da 2b.
- **Decisão de negócio virada pergunta**: nenhuma. **Perguntas novas**: nenhuma. **Abertas**:
  nenhuma. **Tamanho**: ~63 (57–68), igual. **Fiel**: sim.
