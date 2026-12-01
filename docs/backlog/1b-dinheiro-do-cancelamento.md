# Dinheiro do cancelamento (2ª entrega da 303) — plano e dúvidas

> **Onda** 1b · **Nível** 1 (constituição VI: migration, endpoint alterado com corpo novo,
> endpoints novos de correção — a devolução e, 13/10, a multa ao elenco depois do ato —, e três domínios — agenda, comissões, financeiro) · **Tamanho** G
> (ver seção 10: `cancel_ops.py` reescrito, `comissoes_ops.py` ganha a regra do retido, os gêmeos
> Jinja do financeiro em quatro pontos, diálogo de cancelar e cartão de devolução no app interno,
> duas tabelas; *06/10*: mais o cancelamento de vários dias — todos juntos, só alguns ou só o
> 1º dia, que passa a venda ao próximo dia que fica —, o ensaio cancelado junto com aviso, a
> recusa do evento com cachê pago e a multa ao elenco; *13/10*: os dados de venda do cancelado
> editáveis — valor e taxa que recongelam, multa ao elenco lançada depois; *13/10, quarta
> rodada*: só o Superadmin, e também vendedor, acréscimos e reembolsos, o pedido ao Casting e a
> multa a quem já saiu da vaga, a taxa da data de venda congelada — ~~**~260 tarefas** (254–266,
> com a Q15 = A, a 1c-Q12 = A e as Q16 = A e Q17 = A — *quinta rodada*: as três como o desenho já
> estava, tamanho igual; ~258 com a recomendada da Q18, nova; a Q12 = B saiu para o item
> próprio 1e)~~ *sexta rodada*: **~258 tarefas** (253–263), com a **Q18 = A** — sem a marca da
> data antiga na comissão EducaManto que passa com a venda, −2 —; nenhuma aberta) ·
> **Migration** sim (três tabelas novas: o cancelamento
> congelado — com a taxa da comissão —, o BV do cancelado e, *quarta rodada*, o elenco escalado no
> ato; nenhuma coluna em tabela existente) ·
> **Decisões que governam** D14, D16 (operação do financeiro, não código), D22, D23, D25–D28, D30,
> D32, D33, D35, D36 e as respostas de 06/10 (1b-Q1 a Q4, 1c-Q3, 3b-Q6; 3a-Q1 e a regra do PIX do
> BV; *segunda rodada*: 1b-Q5, Q7 a Q11, 1c-Q2, Q4 e Q5, 3b-Q4; *terceira rodada, 13/10*: 1b-Q12
> e Q13 (parcial), 1c-Q6 e Q7, 2a-Q2 e Q5, 3b-Q7; *quarta rodada, 13/10*: 1b-Q15, 1c-Q8,
> Q10 e Q11, 1e-Q2; *quinta rodada, 13/10*: 1b-Q16 e Q17, 1c-Q12; a 1e-Q6 conferida contra a
> data da comissão EducaManto do cancelado; *sexta rodada, 13/10*: 1b-Q18, e a 1e-Q7 / 2b-Q4 — a
> comissão do vendedor no EducaManto é o acréscimo da calculadora — conferida contra a comissão
> do retido); absorve a 224g (fatos 3 e 4 do
> plano) · **Estado** rascunho pronto (spec
> escrita e revisada em `specs/303-sync-nao-apaga-venda/entregas-2-e-3-rascunho.md`, pesquisa em
> `pesquisa/`; falta o specify com número próprio); respostas de 06/10 e de 13/10 aplicadas (quatro
> rodadas): Q1–Q5, Q7–Q12 e Q15 respondidas (a Q12 = B vira o item próprio **1e**, fora desta
> entrega), a Q13 em parte (a comissão segue a data de venda); ~~**nenhuma dúvida aberta aqui**~~
> ~~*revisão de 13/10, quarta rodada*: **duas abertas**, a Q16 e a Q17~~ *quinta rodada, 13/10*:
> **Q16 = A** (o vendedor antigo do cancelado devolve o que recebeu da comissão do retido como
> saldo negativo numa comissão futura dele, o novo recebe a comissão do retido inteira, e tudo
> auditável na tela de Comissões) e **Q17 = A** (corrigir a taxa ou a data de venda do cancelado
> refaz a comissão do retido para mais e para menos); ~~**uma aberta, nova**: a **Q18** [...]
> com o desenho na recomendada (A, a data do novo 1º dia)~~ *sexta rodada, 13/10*: **Q18 = A**
> ("Passa para o próximo mês mesmo" — no corte do 1º dia de um musical EducaManto, a comissão
> EducaManto a pagar vai à data do novo 1º dia, a da realização); **nenhuma aberta**; a
> Q6 e a Q14 saíram nas conferências. Do plano da 1c, a 1c-Q8 (só o Superadmin), a 1c-Q11
> (vendedor, acréscimos e reembolsos também se mexem), a 1c-Q10 (o cancelamento pede ao Casting
> que tire os escalados e os avise pelo WhatsApp) e, *quinta rodada*, a **1c-Q12 = A** (o e-mail
> automático do ato continua; tirar da escala do cancelado não manda o segundo e-mail) foram
> respondidas — nenhuma dependência aberta · **Base** `main` em
> `f6ad283` (01/10/2026) ·
> **Escrito em** 01/10/2026 · **Conferido** ver seção 11

O dono ganha o cancelamento **com dinheiro**: ao cancelar, diz quanto foi devolvido (Tudo, Parte
ou Nada), o evento passa a mostrar devolvido, retido e o estado do pagamento, a comissão do
vendedor e o BV do parceiro viram a mesma proporção do retido (e, se a comissão cheia já foi paga,
o próximo repasse desconta a diferença), o BV e a comissão EducaManto que ainda faltam pagar ficam
na data original do evento, o imposto do cancelado é informado no ato, a DRE e a Planilha passam
a ver o retido no mês do cancelamento (+400, não −600), e o Superadmin pode corrigir depois
(comprovante esquecido). Uma
venda de vários dias cancela inteira pelo dia principal, sem soltar os dias, ou só alguns dias,
com a venda diminuindo e a comissão acompanhando — inclusive só o 1º dia: a venda inteira
(valor, vendedor, comprovantes, comissão, BV, parcelas, nota e contrato) passa para o próximo dia
que fica, sem mudar valor nem data de venda (a da comissão EducaManto a pagar vai à data do novo
1º dia, a da realização — **Q18 = A**, sexta rodada), e o antigo 1º dia
cancela como um dia qualquer; o ensaio do show cancelado é cancelado junto (inclusive o do antigo
1º dia); em todo cancelamento o elenco escalado recebe o e-mail que já existe (quem recusou o
convite, não — *quinta rodada, 1c-Q12 = A*: o e-mail do ato continua ao lado do WhatsApp do
Casting, e tirar o artista da escala do cancelado não manda o segundo e-mail), a equipe de
Ensaio, o sino, quando havia ensaio, e o Casting, o sino com o
pedido de tirar os escalados da escala e avisá-los pelo WhatsApp (1c-Q10); evento com cachê já pago ao
elenco não se cancela, e o Superadmin pode lançar, artista por artista, uma multa ao elenco (sem
valor sugerido — o cachê da vaga só como referência —, sem prazo; não mexe em comissão nem BV;
a lista é a do elenco escalado no ato, que o cancelamento guarda — vale também para quem o
Casting já tirou da vaga).
Junto vai a
224g: o estorno de comissão já paga deixa de cair num mês já pago — no cancelamento e na exclusão
— e o BV de evento cancelado sai da Planilha (ou entra só pela proporção do retido). O passado de
comissão fica quieto: nem o pago a mais (os dois estornos antigos, R$ 262,39) se desconta, nem o
pago a menos se paga — sem lista, sem acerto, sem lançamento (1b-Q3 e 1b-Q7). Daqui para frente,
se a venda muda depois de a comissão paga — fora do cancelamento —, é a **Q12**: respondida em
13/10 (a venda que sobe paga a diferença no próximo repasse; a que desce não desconta), como item
próprio, o **1e**, que sobe depois desta e reaproveita o acerto no próximo repasse aberto que esta
entrega constrói. Depois de cancelado, a tela do evento fica só para consulta (1c), **menos os
dados de venda**, que **só o Superadmin** mexe (1c-Q8 = A): comprovantes (inclusive o da multa
contratual que a cliente paga), devolução e imposto, valor e taxa (e a cortesia/permuta) — que
recongelam o retido, a comissão e o BV —, o resto da venda (data, forma de pagamento, parcelas,
notas), a multa ao elenco, que também se lança depois do ato, e — *quarta rodada, 1c-Q11 = C* —
o **vendedor** (trocá-lo passa o retido e a comissão do retido ao novo vendedor, que a recebe
inteira; o que o antigo já tinha recebido vira saldo negativo numa comissão futura dele, à vista
na tela de Comissões com o evento, o motivo e o valor — **Q16 = A**), os
**acréscimos** (valor, recebedor e PIX do BV; mudar o valor refaz as contas) e os **reembolsos**
a cobrar da cliente. Ao passar a venda a outro dia, a data de venda e a comissão não mudam
(1b-Q13), e a receita vai à DRE do mês do novo 1º dia (1b-Q15 = A). A taxa da comissão é a que
valia **na data de venda** (1e-Q2) e fica congelada no cancelamento: mudar a taxa padrão depois
não mexe em cancelado nenhum; a **correção** da taxa (ou da data de venda) no próprio cancelado
refaz a comissão do retido para mais e para menos, também a já paga (**Q17 = A**).
*(Respostas de 06/10/2026: as quatro dúvidas originais foram respondidas e abriram seis novas,
Q5 e Q7 a Q11 — a Q6, ajuste manual do BV, saiu na conferência: "devemos dividir de forma
proporcional" já a responde. Na segunda rodada do mesmo dia as seis foram respondidas — Q5 = B,
passar a venda ao próximo dia; Q7, o passado fica quieto; Q8 a Q10 = A, multa informada artista
por artista, sem prazo, sem mexer na comissão; Q11 = B, e-mail ao elenco em todo cancelamento e
sino à equipe de Ensaio quando havia ensaio — e abriram três novas: a Q12, da Q7; a Q13 e a Q14,
da Q5 — o mês da venda que passa a um dia de outro mês e o ensaio do 1º dia cortado. Na
conferência da segunda rodada a Q14 saiu: o 1º dia cai "como um dia qualquer" e "O ensaio também
é cancelado" já a decidem. Na terceira rodada, 13/10, a Q12 = B virou o item 1e e a Q13 decidiu
a comissão — pela data de venda — e abriu a Q15, o mês da receita na DRE. Na quarta rodada,
13/10 à tarde, a Q15 foi A — "DRE do mês novo"; na revisão de fidelidade dessa rodada, duas
decisões de dinheiro que tinham ficado como premissa viraram a Q16 e a Q17. Na quinta rodada,
13/10, as duas foram A — o desenho que já estava —, e a 1c-Q12 = A fixou o e-mail do ato e a
condição na remoção pelo Casting; a regra nova da 1e-Q6 (a comissão EducaManto pela data de
realização) abriu a Q18 — a data da comissão EducaManto a pagar no corte do 1º dia. Na sexta
rodada, 13/10 à noite, a Q18 foi A — "passa para o próximo mês mesmo" —, e a resposta à 1e-Q7
(a comissão do vendedor no EducaManto é o acréscimo da calculadora) entrou como "comissão" na
regra do retido, sem pergunta nova.)*

## 1. O pedido

Linha da tabela de ondas (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, §Features e ordem):

> | 1b | **Dinheiro do cancelamento** (número nasce no specify) — cancelar com devolução, comissão
> do retido, BV negociado, imposto, correção pelo Superadmin, DRE com o retido, retido como venda
> | 1 | G | sim (2 tabelas) | D14 + D22–D23 + D25–D28 + D30 + D32–D33 + D36; absorve a 224g.
> Texto e pesquisa prontos em `specs/303-…/entregas-2-e-3-rascunho.md` e `pesquisa/`. D16 é
> operação do financeiro, não código. |

Fatos conferidos da triagem que este item absorve (a "224g"):

> 3. **O estorno de comissão já paga não é descontado de ninguém.** `aplicar_estorno_comissao`
> copia `sale_date` e `payable_from` da venda antiga (`app/calendar/cancel_ops.py:148-149`); a
> Planilha monta a comissão pelo ciclo do mês (`app/financeiro/routes.py:904`,
> `_build_commission_items`), então o estorno cai num mês já pago. A docstring
> (`cancel_ops.py:135-137`) promete o contrário e cita `_seller_payable_rows`, que é da tela de
> Comissões, não da Planilha.
> 4. **O BV de evento cancelado continua na Planilha**: a consulta de `financeiro_read.py:706`
> não filtra `cancelled_at`.

Recontagem em produção (29/09):

> **224g**: o estorno 211 (−R$ 92,39) nasceu em 17/09 com a data de venda de 21/08 — o fato 3
> confirmado em produção. **D16**: o estorno de −R$ 114,14 não existe mais em produção; resta
> conferir o de −R$ 170,00.

Decisões do dono que governam (copiadas do plano, não reabrir):

> | D14 | Comissão sobre o retido | **Sim.** Mesmo % do vendedor sobre (pago − devolvido). Ex.:
> venda R$ 2.000 a 5%, sinal R$ 1.000, devolvidos R$ 600 → retido R$ 400, comissão R$ 20; se os
> R$ 100 cheios já foram pagos, o próximo repasse desconta R$ 80. Muda a regra de
> `comissoes_ops.py` (~`:826`: cancelado nunca comissiona). |
> | D16 | Estornos existentes | O financeiro confere. O de −R$ 114,14 (parado em junho) vai ao
> próximo dia 5; o de −R$ 170,00 (pago em 10/08) só entra se o financeiro confirmar que não foi
> descontado. *(29/09: o de −R$ 114,14 não existe mais em produção.)* |
> | D22 | Devolução (29/09) | "Muitas vezes precisamos devolver o dinheiro" — entra na 303:
> cancelar com devolução total, parcial ou nenhuma, e o evento mostra devolvido, retido e o estado
> do pagamento. |
> | D23 | Comissão sobre o retido (29/09) | A D14 entra na 303, junto da devolução; a correção
> 224g (estorno no ciclo certo, BV de cancelado fora da Planilha) vai junto, porque é a mesma
> função. |
> | D25–D29 | Clarify da 303 (29/09) | Comissão do cancelado proporcional ao retido; BV negociado
> caso a caso; devolução vem vazia (Tudo/Parte/Nada); devolução alterável na tela do evento com a
> comissão acompanhando; técnico de som automático não conta como escalado no sync. Fonte:
> `specs/303-sync-nao-apaga-venda/spec.md` §Clarifications. *(Resolvido nas D30–D33.)* |
> | D30–D33 | Cancelado nos relatórios (29/09) | "Evento cancelado com 600 devolvido aparecendo
> como −600, sendo que ele é +400": o retido entra na DRE no **mês do cancelamento**; **card +
> botão "Mostrar cancelados"** para sinalizar e filtrar; imposto sobre o retido **depende da
> negociação** (informado no cancelamento); o **retido conta como venda** do vendedor no mês do
> cancelamento. Fonte: spec 303 §Clarifications. |
> | D34 | Divisão da 303 (30/09) | **Três entregas**, cada uma com número, esteira e deploy
> próprios: (1) a trava do sync, sem dinheiro; (2) o dinheiro do cancelamento; (3) sinalizar e
> filtrar cancelados. Motivo: tudo junto eram umas quinze telas num deploy sem ambiente de teste, e
> reverter um defeito de comissão desfaria a trava. |
> | D35 | Intervalo entre a 1ª e a 2ª entrega (30/09) | O evento marcado **só oferece "Devolver
> ao Google"**; não pode ser cancelado nem excluído até a 2ª entrega. Nenhum cancelamento sai com
> a regra velha. |
> | D36 | Correção depois de cancelado (30/09) | **Sim, só o Superadmin**: acrescentar comprovante
> esquecido e corrigir BV negociado, com retido e comissão recalculados. Entra na 2ª entrega. |

*A triagem acrescentou:* D31 (card + "Mostrar cancelados") é da entrega 1c, não desta; a D29
(técnico de som automático) já foi entregue na 303. A D16 é operação do financeiro: entra aqui só
como a dúvida Q3 (de que jeito entra o desconto que a conferência mostrar que faltou, e o estorno
de −R$ 92,39, que nasceu depois da D16). *(06/10: a Q3 respondeu — os dois ficam como estão e a
conferência deixa de ser necessária. Na segunda rodada, nem a exceção do pago a menos sobra para
o passado: ele também fica quieto, 1b-Q7. Da D16 não sobra nada nesta entrega.)* Das
respostas do dono em 30/09 valem para este item: *comissão já paga NÃO segura evento no sync*;
*correção depois de cancelado SIM, só Superadmin*; *BV e imposto do cancelado "depende da
negociação"*; *o retido CONTA como venda do vendedor*; *até esta entrega o dono retém à mão*.

**Respostas de 06/10/2026 que valem para este item** (as palavras do dono estão na seção 7; o
bloco "Respostas de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`, `:113-131`, registra o que
elas mudam nas decisões):

- **1b-Q1 = C** (e **3b-Q6 = C**, a mesma decisão): venda de vários dias cancela inteira ou só
  alguns dias, **sem desagrupar**; cancelar um dia sozinho aceita devolver parte do que a cliente
  pagou — a venda diminui, e o retido e a comissão acompanham. O cancelamento de vários dias é
  construído **aqui**; a 3b só o respeita na parte dos dias.
- **1b-Q2 = A com regra**: cancelado o evento, BV e comissão caem; se sobrar multa contratual (o
  retido), os dois saem **proporcionais ao que sobrou**, e o que restar a pagar fica **na data
  original** do evento. Isto troca o "BV negociado caso a caso" (D26, D28 e o "depende da
  negociação" de 30/09, só na parte do BV) por "BV proporcional ao retido". O imposto continua
  informado no cancelamento (D32 não foi tocada).
- **1b-Q3 = A com exceção**: comissão paga errado no passado fica para trás — nada pago a mais se
  desconta (os estornos de −R$ 170,00 e −R$ 92,39 inclusive: a conferência da D16 deixa de ser
  necessária) —, **salvo o que foi pago a menos, que se paga a diferença** (Q7, nova). *(Segunda
  rodada: a exceção não vale para o passado — 1b-Q7, abaixo.)*
- **1b-Q4 = B com regra nova**: evento com cachê já pago ao elenco **não se cancela**; e o
  cancelamento em cima da hora pode gerar **cachê a pagar ao elenco, como multa** (Q8 a Q10,
  novas).
- **1c-Q3 = C com aviso**: o ensaio do show cancelado **é cancelado junto**, e o cancelamento
  avisa quem marcou o ensaio e os artistas já escalados — trabalho desta entrega (Q11, nova, sobre
  o canal).

**Segunda rodada de 06/10/2026** (bloco "Segunda rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`,
`:133-153`):

- **1b-Q5 = B**: cancelar só o 1º dia passa a venda — valor, vendedor, comprovantes, comissão
  (inclusive a já paga), BV, parcelas, nota e contrato — para o próximo dia que fica, com os
  mesmos valores e datas; o antigo 1º dia cancela como um dia qualquer, com a venda diminuindo.
  Desenho na seção 4 ("Venda de vários dias"), com a prova "soma antes = soma depois".
- **1b-Q7 — nenhuma das três para o passado**: o pago a menos de comissão do passado (R$ 385,88
  no espelho) fica quieto, sem lista, acerto nem lançamento — e isso vale também para a exceção
  da Q3, no passado. O que acontece daqui para frente quando a venda muda depois de a comissão
  paga é a **Q12**, nova *(13/10: B, item próprio — o 1e)*.
- **1b-Q8, Q9 e Q10 = A**: o Superadmin informa a multa artista por artista (o cachê da vaga ao
  lado, só como referência; vazio = sem multa); sem prazo — o espaço aparece em todo cancelamento
  com elenco escalado, com "faltavam N dias para o evento" ao lado; a multa não diminui comissão
  nem BV, é só custo na DRE e pagamento na Planilha.
- **1b-Q11 = B**: em todo cancelamento os artistas escalados recebem o e-mail que já existe (quem
  recusou o convite, não); a equipe de Ensaio recebe o sino só quando havia ensaio marcado. O
  sistema não passa a gravar quem marcou o ensaio.
- **De fora — 1c-Q2 = B, 1c-Q4 e 1c-Q5** (as palavras na seção 7 do plano 1c): o cancelado não
  aparece em nenhuma lista de escolha nem no calendário; ver cancelados é função de uma parte
  específica do sistema (a página de Cancelamentos); o cancelado recusa escalar, gerar avaliação e
  pedir figurino. O que isso pede às telas desta entrega está na seção 9 (1c).
- **De fora — 3b-Q4 = A**: a proposta de vários dias não tem preço por dia. Quem diz quanto a
  venda passa a valer ao cancelar um dia (ou o 1º dia) continua sendo quem cancela, na tela de
  cancelar.
- **3a-Q1 = B e a regra nova da 3a**: o BV acompanha o valor final na mesma proporção, e evento
  com BV exige o PIX de quem recebe — é o que permite ao BV proporcional do cancelado ir à
  Planilha com o PIX certo. *(Conferência de 06/10)* A regra da 3a não alcança o BV já lançado
  (o único do espelho não tem PIX), e o cancelado não se edita mais: o cancelamento pede recebedor
  e PIX do BV a pagar quando faltam (seção 4, "BV a pagar sem PIX").

**Terceira rodada de 13/10/2026** (bloco "Terceira rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`):

- **1b-Q12 = B, item próprio**: a venda viva que sobe depois da comissão paga gera a diferença no
  próximo repasse do vendedor, à vista na Planilha; a que desce não desconta. Não entra aqui: é o
  item **1e**, logo depois desta (seção 9).
- **1b-Q13, em parte**: "A data importante para a comissão segue sendo a data de venda, não a data
  de realização do evento." Passar a venda a outro dia não muda a data de venda nem a comissão. O
  mês da receita na DRE nesse caso virou a **Q15**.
- **De fora — 1c-Q6 = A e 1c-Q7 = A com os dados de venda editáveis**: o botão "Mostrar
  cancelados" sai de todas as telas; a tela do cancelado fica só para consulta, menos os dados de
  venda (valores e pagamentos, inclusive os de multa), que esta entrega mantém abertos (seção 4,
  Travas; seção 9, 1c, ponto 10).
- **De fora — 2a-Q2 = B e 2a-Q5 = D**: o pedido traz a devolução combinada completa, mostrada ao
  lado da tela de cancelar daqui, que segue vazia (D27); só o Superadmin fecha o pedido (seção 9,
  2a). **3b-Q7** (BV sobre o total com acréscimos): nada muda aqui — o cancelado escala o BV
  gravado.

**Quarta rodada de 13/10/2026** (bloco "Quarta rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`):

- **1b-Q15 = A** ("DRE do mês novo."): cortado só o 1º dia e o próximo caindo noutro mês, a
  receita, o imposto, o BV, os cachês e a comissão como custo vão à DRE do mês do novo 1º dia, e
  o BV à Planilha desse mês — a regra de hoje, sem custo (seção 4, "Venda de vários dias").
- **De fora — 1c-Q8 = A** ("Superadmin apenas."): só o Superadmin mexe nos dados de venda do
  cancelado; a função de permissão única passa a ser só isso (seção 4, Travas).
- **De fora — 1c-Q11 = C** ("Pode mexer sim."): vendedor, acréscimos (valor, recebedor e PIX do
  BV) e reembolsos a cobrar também são dados de venda do cancelado; trocar o vendedor passa o
  retido e a comissão do retido ao novo vendedor; mudar acréscimo refaz as contas do
  cancelamento (seção 4, Travas e "O que recongela"). *(Revisão de 13/10)* As palavras não dizem
  se o vendedor antigo devolve a comissão do retido que **já recebeu**: virou a **Q16**, e a
  resposta da quinta rodada (**A**: "Deve gerar um saldo negativo em uma comissão futura desse
  vendedor. Por isso é importante ser tudo bem auditado pela tela das comissões.") fecha: o
  antigo devolve como desconto no próximo repasse dele, o novo recebe a comissão do retido
  inteira, e cada linha que esta entrega grava leva o evento, o motivo e o valor, para a tela de
  Comissões do 1e mostrar (seção 4, `comissoes_ops.py`).
- **De fora — 1c-Q10, fluxo novo** ("Quando cancelado, pede para o casting excluir e avisar por
  WhatsApp para a pessoa que o evento foi cancelado."): tirar da escala no cancelado continua
  possível — é o Casting quem faz —, e o cancelamento passa a **pedir** ao Casting, pelo sino, que
  tire os escalados e avise cada um pelo WhatsApp. A multa ao elenco passa a valer para quem já
  saiu da vaga (o cancelamento guarda o elenco do ato). Como o e-mail automático do ato (1b-Q11 =
  B) convive com o WhatsApp e com o e-mail de remoção é a **1c-Q12**, respondida na quinta
  rodada (**A**: "Se ele já recebeu o e-mail automático de cancelamento, não precisa do e-mail
  'sua participação foi cancelada'."): o e-mail do ato continua, e a remoção pelo Casting no
  cancelado não manda o segundo e-mail — a condição em `casting_ops.assign_role` sobe com esta
  entrega, junto do e-mail do ato (seção 4, "Ensaio do show cancelado e aviso").
- **De fora — 1e-Q2 = C com regra nova** ("um evento com data de venda 12/10 deve usar a comissão
  configurada no dia 12/10"): a comissão cheia que o cancelamento congela — e a do retido, que sai
  dela — usa a taxa que valia na data de venda, e a taxa fica congelada junto (seção 4, Modelo e
  `comissoes_ops.py`). *(Revisão de 13/10)* Se a correção da taxa **no próprio cancelado** mexe na
  comissão já paga, para mais e para menos, as palavras ("a taxa nunca gera diferença") não
  fechavam: virou a **Q17**, respondida na quinta rodada (**A**, "Sim."): refaz para mais e para
  menos, como toda correção do cancelado.
- **De fora — 1e-Q6, regra nova** (quinta rodada: a comissão do evento EducaManto realizado em
  1/10, "tanto do vendedor quanto do [responsável]", é paga no dia 5 do mês seguinte): conferida
  contra a **Q2** daqui — bate para o responsável; a comissão do vendedor no EducaManto não existe
  hoje (seção 9, "1e"). *(Sexta rodada)* **1e-Q7 = B** e **2b-Q4 = B**: a comissão do vendedor no
  EducaManto é o acréscimo da calculadora ("esse acréscimo do vendedor é a comissão do vendedor"),
  que a 2b leva ao evento; no cancelado ela é "comissão" para a Q2 daqui — proporcional ao retido,
  na data original (seção 9, "1e"). E a **Q18 = A** daqui: no corte do 1º dia, a comissão
  EducaManto a pagar vai à data do novo 1º dia.
- **De fora — 1c-Q9 = A**: motivo e autor do cancelamento só para Comercial, Financeiro e
  Superadmin — é da tela da 1c; nada muda aqui (o bloco `cancelamento` do payload já sai só com
  `show_comercial`).

Riscos transversais do plano que caem neste item: **comissão por quatro portas** (o retido é uma
delas; verify cruzado da Planilha e da DRE); **gêmeos Jinja** do financeiro (filtro de BV
cancelado, ciclo do estorno e a tela de Comissões iguais nos dois lados, sem "limpar" o Jinja —
`docs/decisoes/PARADA_REMOCAO_JINJA.md`); **tabela nova ligada ao evento** entra no caminho de exclusão
(CASCADE ou `_clear_event_side_tables`); **textos que mentem** (`cancel_ops.py:153-155` hoje — o
plano cita `:135-137`, da base anterior à 303 —, `ExcluirEventoDialog.tsx:69-70`) não se copiam
para a spec.

## 2. O que existe hoje

Tudo conferido na `main` em `f6ad283` (a 303 acrescentou 22 linhas em `cancel_ops.py` — a classe
`EventoMarcadoError` e a recusa no topo de `cancelar_evento` — e nada no financeiro). O plano de
setembro e a pesquisa citam a `main` em `14cec75`: as linhas abaixo são as de hoje.

**Cancelar (`app/calendar/cancel_ops.py`)**

- `cancelar_evento` (`:254-341`), nesta ordem: recusa evento marcado (`:282-283`,
  `is_google_missing` → `EventoMarcadoError`, D35); motivo vazio, já cancelado e líder de grupo
  (`:284-292`); `aplicar_estorno_comissao(event)` (`:295`); `_registrar_devolucao` (`:296`);
  **tenta remover do Google** sempre que `remover_do_google and event.google_event_id`
  (`:300-308`) — e a API nunca passa `remover_do_google` (`app/api/agenda_write.py:575-580`), então
  todo cancelamento chama `gcal_delete`, sem trava fora da produção (`CALENDAR_SUPPRESS_EVENT_WRITES`,
  `app/config.py:145-165`, cobre só o devolver ao Google); grava `cancelled_at`, `cancelled_by_id`,
  `cancellation_reason` e zera o pedido de exclusão (`:310-316`); `EventLog` (`:321-327`) e
  `_log_sync("event_cancelled")` (`:329-334`); commit (`:335`).
- Devolução: o corpo é `{valor, nome, pix, observacao}`; `_registrar_devolucao` (`:176-209`) cria
  um `SpecialExpense` categoria "Devolução a cliente", `status="aprovado"`,
  `disbursement_type="cliente"`, `payment_status="nao_pago"`, ligado ao evento; valor ≤ 0 →
  nada (`:187-188`). **Sem teto** (não compara com `total_recebido`), **sem exigir nome e PIX**, sem
  escolha Tudo/Parte/Nada. A docstring (`:182-185`) diz que o gasto "entra sozinho na Planilha de
  Pagamentos e na DRE do mês" — é verdade, e é exatamente a origem do −600 (ver DRE abaixo).
- `resumo_impacto` (`:95-143`): devolve `devolucao_sugerida = recebido` (`:117`), que o diálogo
  pré-preenche (`ExcluirEventoDialog.tsx:106-110`) — contra a D27 (vem vazio). Lista comissões com
  `status != "cancelado"` (`:107-110`). Não traz BV, `with_invoice`, regime nem comissão cheia.
- `aplicar_estorno_comissao` (`:146-173`): linha `a_pagar` → `cancelado` e `event_id = None`
  (`:158-160`); linha `pago` → linha negativa `a_pagar` com `sale_date` e `payable_from`
  **copiados da venda** (`:161-173`, as duas datas em `:166-167`) e `event_id = None` (`:173`);
  linha **`no_banco` não tem
  ramo**: fica viva e é paga cheia. O evento cancelado deixa de achar as próprias comissões.
  `[texto que mente]` A docstring (`:147-156`) diz que a Planilha desconta o estorno "do próximo
  repasse via `_seller_payable_rows`": a Planilha monta o item por `_build_commission_items`
  (`app/financeiro/routes.py:904-961`), pelo ciclo `coalesce(payable_from, sale_date, created_at)`
  (`comissoes_ops.ciclo_de_pagamento_expr`, `:188`) — o estorno cai no ciclo da venda, que costuma
  já estar pago (fato 3; em produção, o estorno 211 nasceu em 17/09 com data de venda 21/08).
- `listar_cancelamentos` (`:344-405`): `_devolucao` pega **uma** devolução por
  `disbursement_type="cliente"` com `.first()` (`:361-364`): várias devoluções ficam invisíveis, e
  nenhuma aparece depois que o "Salvar" de Gastos Extras apaga o tipo (abaixo).
- `total_recebido` (`:65-72`) soma `EventPayment` do próprio evento; `pode_excluir` (`:75-92`) é
  venda, comprovante, contrato ou escalado — não olha grupo nem cancelado. O reembolso cobrado
  da cliente (`EventReimbursement`, `models.py:730`, feature 136 — o que a Manto adiantou e
  cobra de volta) **não** entra em `total_recebido`: fica fora de "pago" e de "retido", e os
  endpoints dele (`agenda_write.py:1686`, `:1722`, `:1762`) não olham cancelado.
- `EventoMarcadoError` (`:47-62`) e o banner (`SumiuDoGoogleBanner.tsx:68-69`) prometem que "o
  cancelamento com devolução do dinheiro chega na próxima entrega" — este item.

**API (`app/api/agenda_write.py`)**

- `api_cancelar_evento` (`:553-585`): corpo `{motivo, devolucao}`; gate `_can_delete()` (`:85`,
  SUPERADMIN real); `EventoMarcadoError` → 409 `codigo: "sumiu_do_google"` (`:581-582`); **toda**
  `CancelValidationError` → 400 com `fields.motivo` (`:583-584`), seja qual for o campo errado.
- `api_delete_event` (`:508-548`): não checa `is_cancelled`. Cancelado com venda 0 e sem
  comprovante (ex-satélite) passa em `pode_excluir`, e `_delete_event`
  (`app/calendar/routes.py:309-341`) roda `aplicar_estorno_comissao` de novo (`:339-341`) — o
  caminho recria estorno órfão no ciclo antigo.
- `api_impacto_exclusao` (`:488-503`) só serializa `resumo_impacto`; `api_listar_cancelamentos`
  (`:665-674`) tem gate `_can_delete()`: o FINANCEIRO não lê a página de Cancelamentos.

**Comissão (`app/financeiro/comissoes_ops.py`)**

- `_sync_commission_payment` (`:804-878`): `should_have` (`:816-826`) exige venda, beneficiário
  com `receives_commission`, **`not event.is_cancelled`** (`:822`, a regra "cancelado nunca
  comissiona" da D14) e não cortesia; sem `should_have`, a linha `a_pagar` vira `cancelado`
  (`:835-838`). Roda em `_resync_pending_commissions` (`:879`), chamada por **toda abertura**
  da tela de Comissões e da Planilha (`app/api/financeiro_read.py:566, 670`). Consequência para
  este item: qualquer linha de comissão do retido que fique ligada ao evento cancelado é zerada
  na próxima abertura das telas (achado da frente de comissão, C4).
- `comissao_exibida_do_evento` (`:259-293`): cancelado → `(0, "linha")` (`:285-286`).
- `_month_scoped_query` (`:296-317`) recorta a tela de Comissões por `sale_date`/`created_at` e
  só `a_pagar`/`pago` (`:300`): linha **`no_banco` não aparece** nessa tela; a Planilha usa
  `ciclo_de_pagamento_expr` e inclui `no_banco` (`routes.py:918-925`). Os dois eixos divergem.
- `_pending_reversals_query` (`:324-341`): `a_pagar` com `amount < 0`, sem filtro de mês;
  `_estornos_do_mes` (`:358-372`) o injeta no mês corrente (224c). Um ajuste **positivo** não
  entraria por aí.
- `_event_commission` (`:656-686`) não olha cortesia nem beneficiário nulo — quem decide se há
  linha é o `should_have`. EducaManto: `payable_from = event.start_at.date()` (`:845-846`).
- **A tela Jinja de Comissões não passa por `comissoes_ops`**: `comissoes()`
  (`app/financeiro/routes.py:1481-1546`) tem cópia inline das duas consultas — o mês por
  `sale_date`/`created_at` só com `a_pagar`/`pago` (`:1496-1513`) e o painel "Estornos pendentes"
  com todo `a_pagar` negativo, sem mês e sem olhar `event_id` (`:1516-1523`), somado ao total
  (`:1532`). `pay_seller_month` (`comissoes_ops.py:517-518`) também junta `_pending_reversals_query`
  sem filtro de mês: o "Pagar Mês" de **qualquer** mês liquida todo estorno pendente do vendedor.

**Planilha, DRE e vendas**

- BV: as duas Planilhas montam os itens por `_build_bv_items` (`app/financeiro/routes.py:870-901`),
  e as duas consultas filtram só `is_bv` e a data do evento — Jinja em `routes.py:1043-1052`, API
  em `app/api/financeiro_read.py:706-714` — **sem `cancelled_at`** (fato 4). Espelho: 1 BV em
  evento futuro, 0 pagos (seção 3).
- `_build_commission_items` (`:904-961`): `if total == 0: continue` (`:936-937`) — o item do
  vendedor some quando um desconto zera o repasse; status do item por `all(pago)` /
  `all(no_banco)` (`:939-944`).
- DRE: `_compute_drg` (`routes.py:205`); as duas views tiram o cancelado inteiro
  (`routes.py:282`; `financeiro_read.py:233`) e somam em `gastos_extras` **todo** `SpecialExpense`
  aprovado do período, sem olhar categoria (`routes.py:294-301`; `financeiro_read.py:243-250`) — a
  devolução entra como −600 no mês do cancelamento e o retido não aparece em mês nenhum.
  `[texto que mente]` `financeiro_read.py:188-189` diz que a API "reaproveita, sem duplicar, os
  mesmos cálculos de `dashboard()`": ela copia o corpo. `event_type != "ENSAIO"` (`routes.py:279`;
  `financeiro_read.py:230`) descarta tipo `NULL` (o mesmo padrão da dívida 47, `docs/05:469`, que
  está registrada só para o funil de `vendas_ops.list_closed_sales`). Ticket médio Jinja
  (`routes.py:327-330`) divide a receita bruta da cascata pelo nº de eventos com venda.
- Vendas: `list_closed_sales` filtra `cancelled_at IS NULL` (`app/financeiro/vendas_ops.py:169`)
  — o cancelado sai do funil do mês dele; a docstring (`:154-157`) explica que a devolução "aparece
  do outro lado como saída". Dashboard da Home: `dashboard_service.py:37, 157, 172, 192` também.

**Gastos Extras (a devolução depois de criada)**

- `_validate_expense_data` (`app/gastos/gastos_ops.py:222-238`) só conhece `reembolso` e
  `fornecedor`; qualquer outro tipo vira `None` (`:238`). `edit_expense` (`:405-440`) regrava
  `disbursement_type`, `supplier_name` e `supplier_pix` com o que veio (`:424-427`) e marca
  `approved_with_edits` (`:435-436`). O formulário (`GastosExtrasPage.tsx:155-158`) carrega nome e
  PIX só para `fornecedor` e envia `supplier_*` só para `fornecedor` (`:315-316`): **qualquer
  "Salvar" numa devolução apaga destinatário, nome e PIX** e a tira da Planilha e do evento
  (achado P3 da verificação da spec). A tabela rotula a devolução como "fornecedor" (`:528`).
  `[texto que mente]` `app/models.py:1091` comenta `"reembolso" | "fornecedor"`, mas
  `DISBURSEMENT_TYPES` (`:1075`) tem `cliente`.
- `approve_expense` (`:321`), `reject_expense` (`:333`), `delete_expense` (`:356`),
  `link_expense_to_event` (`:363`) e `edit_expense` não olham se o evento está cancelado.

**Telas do evento**

- `ExcluirEventoDialog.tsx`: `:31` conta como paga só `status === "pago"` (comissão `no_banco`
  invisível na prévia); `[texto que mente]` `:68-70` "A comissão já paga vira estorno no próximo
  repasse do vendedor"; `:106-110` pré-preenche o valor com `devolucao_sugerida`; `:218-221`
  "Deixe zerado se não há nada a devolver".
- `EventHeader.tsx:348-356`: "Excluir ou cancelar" fica **desabilitado quando marcado**
  (`disabled: marcado`, D35) e some quando cancelado; `[texto que mente]` `:408-420` "Não conta em
  nenhuma métrica e sumiu da agenda" ("sumiu" colide com a marca da 303). `eventOps.ts:132` ("paga
  vira estorno negativo") descreve o de hoje. `ComercialSection.tsx:94` linka a Comissões pelo mês
  da venda e pelo vendedor do evento. `EventosCancelamentosPage.tsx:29-32` só conhece `pago` e
  `nao_pago` na devolução. `ComissoesPage.tsx:40-43` lê data sem hora como UTC (mostra um dia
  antes em toda data; nas de borda de ciclo o erro troca o mês).

**Histórico, modelo e migration**

- O `EventLog` do cancelamento grava `agora` em São Paulo sem fuso (`cancel_ops.py:294, 326`) e
  `_serialize_logs` (`app/api/agenda_read.py:207-220`) lê `naive` como UTC: o histórico mostra o
  cancelamento **3 h antes do horário real** (cancelado às 14h aparece como 11h).
- `CalendarEvent.cancelled_at` (`app/models.py:297`); `is_cancelled` (`:400-407`, docstring
  "não conta em nenhuma métrica"); `situacao` (`:426-439`). `CommissionPayment` (`:946-956`,
  docstring do estorno). `SpecialExpense.CATEGORY_DEVOLUCAO` (`:1073`); comentário `:1066-1069`
  "já é somado pela Planilha de Pagamentos e pela DRE do período". `EventAcrescimo.is_bv` (`:1860`)
  e `bv_payment_status` (`:1865`); `substituir_acrescimos` apaga e recria os acréscimos a cada
  gravação da aba Comercial (`app/calendar/comercial_ops.py`, pesquisa D1).
- Head das migrations: `a7c3e91f4d28` (303,
  `migrations/versions/a7c3e91f4d28_evento_sumiu_do_google.py:23-24`).
  Não existe tabela nem coluna de cancelamento com dinheiro: **nenhum lugar do sistema calcula
  "retido"**, congela venda ou comissão cheia, nem guarda o BV ou o imposto do cancelado.
- Da 303, para reusar: `sumico_ops.desmarcar(event, *, motivo, actor_name, actor_role)`
  (`app/calendar/sumico_ops.py:262-290`, a única função que tira a marca, não comita) e as
  constantes `SITUACAO_*` (`app/constants.py:573-575`).

**O que as respostas de 06/10 tocam** (conferido na `main` em `f6ad283`, 06/10/2026)

- *Grupo comercial (Q1 = C).* O que hoje recusa: `cancelar_evento` barra o principal com
  "Desagrupe os eventos satélites antes de cancelar este evento." (`cancel_ops.py:289-292`); o
  impacto manda `is_group_leader` (`:142`) e o diálogo mostra o aviso vermelho e desabilita o
  botão (`ExcluirEventoDialog.tsx:174-190`, `:283`). O satélite cancela sozinho, com devolução
  (só o líder é barrado). "Ser principal" é ter satélites (`models.py:455-457`), inclusive os já
  cancelados. Agrupar zera os 14 campos comerciais do satélite e desagrupar não os devolve
  (`group_ops.py:45-52`, `:96-99`, `:204-231`): o dinheiro do grupo mora inteiro no principal.
  Quem soma o grupo: o KPI do evento (`agenda_read.py:355-363`, pela `group_events`,
  `group_ops.py:64-75` — cachês, gastos e BV de todos os dias), o custo da comissão EducaManto do
  principal (`_group_cost`, `comissoes_ops.py:615-620`, soma os cachês dos satélites sem olhar
  cancelado) e a cobrança da Home (`cobranca_ops.py:425-426`, soma os comprovantes de todos os
  dias). A comissão do grupo é uma linha só, no principal (`_sync_commission_payment`,
  `comissoes_ops.py:804-878`).
- *Comissão já paga e venda que muda depois (Q3).* `_sync_commission_payment` não mexe em linha
  paga: "Se já está pago, não alteramos o registro histórico" (`comissoes_ops.py:865`). Se a
  venda **cresce** depois de a comissão ter sido paga, a diferença nunca nasce — é a origem do
  "pago a menos" (seção 3); se **diminui**, nada é descontado. Não existe endpoint que lance
  comissão à mão (seção 11, Bloco E). *(Segunda rodada: o passado fica quieto, 1b-Q7; daqui para
  frente é a Q12 — terceira rodada: B, o item 1e, depois desta.)* A linha **a pagar**, ao contrário, é reescrita a cada sincronização com o
  evento que a guarda: valor, data da venda, título, beneficiário e — na EducaManto — a data do
  evento (`comissoes_ops.py:845-846`, `:855-858`).
- *Ensaio (1c-Q3 = C).* O ensaio é um evento `ENSAIO` com `parent_event_id` no show
  (`models.py:315`, relação `ensaios` em `:369-374`, com `cascade="all, delete-orphan"`: apagar o
  show apaga os ensaios; cancelar hoje não toca neles). **O sistema não guarda quem marcou o
  ensaio**: `create_ensaio` (`event_ops.py:1625-1661`) e a rota Jinja (`calendar/routes.py:2520`)
  não gravam autor nem histórico, `CalendarEvent` não tem `created_by_id`, e o ensaio criado
  direto no Google chega pelo sync com o histórico "Evento criado" de ator "Sistema"
  (`calendar/routes.py:2244-2252`). Quem pode marcar é Ensaio, Casting e Superadmin
  (`_CAN_ENSAIO`, `calendar/routes.py:63`). "Cancelar ensaio" no sistema **é apagar**:
  `delete_ensaio` remove do Google e do banco e comita (`event_ops.py:1698-1718`; botão
  `DELETE /api/ensaios/<id>`, `agenda_write.py:2054`), e a troca de tipo SHOW → outro já cancela
  os ensaios por ela (`_sair_de_show`, `event_ops.py:445-461`, feature 239). A chamada ao Google de
  `delete_ensaio` não tem trava de ambiente (`config.py:145-168` cobre só a devolução da 303).
- *Aviso ao elenco e à equipe (1c-Q3).* O cancelamento não avisa ninguém (`cancel_ops.py:254-341`).
  O que existe para reusar: o e-mail ao artista "Sua participação neste evento foi cancelada"
  (`send_removal_email`, `email_service.py:341-370`), que o casting já manda ao tirar alguém da
  vaga (`casting_ops.py:150-161`, por `send_async`); o alerta por e-mail à equipe de Ensaio
  (`notify_ensaio_team`, `event_ops.py:78-81`); e o sino interno da 272
  (`notificacoes_ops.emitir`, `notificacoes_ops.py:111`, catálogo em `:54-76`), que aceita
  destinatários explícitos. O artista não tem sino: no portal o evento cancelado só some
  (`portal_ops.py:223`, `:355`). E-mail fora da produção é calado por `_suppress_mail`
  (`config.py:100-118`).
- *Cachê pago e multa (Q4).* Nenhuma checagem de cachê pago no cancelamento; o impacto lista os
  escalados com `payment_status` (`cancel_ops.py:119-126`). O cachê do cancelado sai da Planilha
  (`_pagamentos_query`, `financeiro/routes.py:669-705`, filtro em `:701`) e da DRE. Multa paga ao
  elenco hoje é Gasto Extra à mão (caso 1246: categoria "Outros", tipo fornecedor). O talento tem
  PIX no cadastro (`Talent.pix_key`, `models.py:169`); as categorias de Gasto Extra são uma lista
  de texto (`models.py:1070-1072`, coluna `String(30)`): categoria nova não pede migration.
- *O principal de um grupo e o que pendura nele (1b-Q5 = B, segunda rodada).* "Principal" não é
  coluna: é ter satélites (`models.py:455-457`); o satélite aponta por `group_leader_id`
  (`:320-322`) e o nome do grupo só existe no principal (`group_name`, `:323-324`). "O evento que
  guarda a venda" tem uma função só, `principal_da_venda` (`cobranca_ops.py:224-228`). Pendura no
  principal, pelo código: (1) os **14 campos comerciais** que agrupar zera no satélite — venda,
  valor cheio, data da venda, nota, cortesia, vendedor, taxa, forma de pagamento, parcelas,
  vencimento, transporte, acréscimo, arquivo da nota e vínculo do orçamento
  (`SATELLITE_FIELDS_CLEARED`, `group_ops.py:47-52`; retrato antes de zerar, `snapshot_comercial`,
  `:87-93`) —, e três que agrupar não zera mas são da venda: a previsão da nota
  (`invoice_due_date`, `models.py:343`), o nome do grupo e a cliente (`client_id`, `:282`, e as
  associações `EventClient`, `:1878-1899`); (2) as escritas de venda **recusam satélite** com 409 e
  `leader_id` — venda, orçamento, acréscimos e parcelas (`agenda_write.py:1125-1130`,
  `:1258-1263`, `:1486-1491`, `:1521-1526`) —, e a edição completa não grava venda em satélite
  (`event_ops.py:846-853`); (3) só evento que não é satélite recebe formulário de pré-contrato
  (`formularios_ops.py:849-860`, `destino_ops.py:455`), entra no funil de vendas
  (`vendas_ops.py:170`), na DRE como venda (`financeiro/routes.py:215`) e na cobrança da Home
  (`cobranca_ops.py:419`); (4) a comissão é uma linha do principal (`_sync_commission_payment`) e
  `_group_cost` soma os dias a partir dele (`comissoes_ops.py:615-620`). Comprovante, contrato,
  nota (`EventInvoice`) e reembolso **não** recusam satélite (`agenda_write.py:1366-1400`,
  `:1540-1568`, `:1608-1637`, `:1684-1718`): 3 satélites têm comprovante no próprio dia (seção 3).
  Linhas filhas por `event_id`, que a passagem da venda precisa conhecer: comprovantes
  (`EventPayment`, `models.py:715-727`), parcelas (`EventInstallment`, `:762-778`), notas
  (`EventInvoice`, `:781-800`), contratos (`EventContract`, `:698-712`), reembolso a cobrar
  (`EventReimbursement`, `:730-759`), acréscimos e BV (`EventAcrescimo`, `:1841-1868`), comissão
  (`CommissionPayment.event_id`, `:966`), Gastos Extras (`SpecialExpense.event_id`, `:1103`) e o
  formulário (`FormResponse.event_id`, `:2004`). Do dia, não da venda: elenco (`EventRole`),
  ensaios (`parent_event_id`), histórico, observações, logística e confirmação, avaliação
  (`feedback_token`, `EventRating`, `ClientFeedback`), presente 3D e tag NFC (a Fila 3D lista
  **cada** show, sem olhar grupo — `impressoes3d_ops.py:413-476`), pedido de figurino.
  `substituir_acrescimos` e `substituir_parcelas` **apagam e recriam** as linhas
  (`comercial_ops.py:85`, `:237`): mover por eles perderia o id e o estado do BV pago. Satélite pode ter comissão própria, de
  quando era venda avulsa — agrupar só cancela a que estava a pagar (`group_ops.py:24-27`): no
  espelho, 1 paga (R$ 137,50, o satélite 287) e 1 cancelada.
- *DRE, BV e ciclo da comissão (Q5 = B).* A DRE é por competência — a data do evento que guarda a
  venda (`financeiro/routes.py:269-285`) —, e o satélite não é linha própria: receita, imposto da
  nota, BV, cachê de **todos** os dias (`_group_cost`) e comissão entram no mês do principal
  (`_compute_drg`, `:213-227`); o BV entra na Planilha pela data do evento (`routes.py:1042-1052`;
  `financeiro_read.py:706-714`); o funil e a comissão comum seguem a data da venda
  (`vendas_ops.py:149-150`; `sale_date` na linha); a comissão EducaManto a pagar, a data do evento
  (`comissoes_ops.py:845-846`). O "desconto concedido" do Dashboard Comercial é valor cheio −
  venda (`vendas_ops.py:270-277`).

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Tudo pelo atalho `sql_ro.py` (transação READ ONLY). O espelho é o dump da madrugada de 01/10
(último `audit_logs` em 01/10 01:54 de Brasília, antes do deploy da 303; a migration
`a7c3e91f4d28` foi aplicada localmente). Os números que decidem escopo são os
cancelamentos (zero), os estornos (dois, já "pagos") e a proporção de comissão já paga em evento
futuro (metade) — esse último é o que diz que o ramo "desconta no próximo repasse" é o caso
comum, não a exceção.

| O quê | Resultado | Consulta |
|---|---|---|
| Eventos cancelados pela 224 | **0** (nunca houve) | `SELECT count(*), min(cancelled_at), max(cancelled_at) FROM calendar_events WHERE cancelled_at IS NOT NULL` |
| Devoluções à cliente (categoria ou tipo `cliente`) | **0** | `SELECT id, event_id, amount, status, disbursement_type, payment_status FROM special_expenses WHERE category='Devolução a cliente' OR disbursement_type='cliente'` |
| Estornos de comissão (`amount < 0`) | **2**: id 151 (−170,00, venda 07/07, original 105, criado 07/08) e id 211 (−92,39, venda 21/08, original 172, criado 17/09) — **os dois com `status='pago'`** | `SELECT id, event_id, seller_id, amount, status, sale_date, payable_from, original_id, created_at::date FROM commission_payments WHERE amount < 0` |
| Linhas de comissão por status | `a_pagar` 72 (R$ 12.617,68) · `pago` 142 (R$ 15.236,50) · `cancelado` 20 (R$ 1.974,72) · `no_banco` **0** | `SELECT status, count(*), sum(amount) FROM commission_payments GROUP BY status` |
| `a_pagar` com valor zero / ciclos de soma zero com linhas | 0 / 0 | `SELECT count(*) FROM commission_payments WHERE status='a_pagar' AND amount = 0`; `… GROUP BY seller_id, to_char(coalesce(payable_from, sale_date, created_at::date),'YYYY-MM') HAVING sum(amount)=0` |
| Eventos futuros (≥ 30/09) com comprovante | **59**, R$ 185.825,49 pagos; 0 com nota; 1 com BV | `SELECT count(*), sum(p.pago), count(*) FILTER (WHERE e.with_invoice), count(*) FILTER (WHERE EXISTS (SELECT 1 FROM event_acrescimos a WHERE a.event_id=e.id AND a.is_bv)) FROM calendar_events e JOIN (SELECT event_id, sum(amount) pago FROM event_payments GROUP BY 1) p ON p.event_id=e.id WHERE e.cancelled_at IS NULL AND e.start_at >= '2026-09-30'` |
| Comissão **já paga** de evento futuro | **32 linhas, R$ 4.577,11**; **28 dos 59** eventos futuros com comprovante já têm comissão paga | `SELECT count(*), sum(c.amount) FROM commission_payments c JOIN calendar_events e ON e.id=c.event_id WHERE c.status='pago' AND e.start_at >= '2026-09-30' AND e.cancelled_at IS NULL`; `SELECT count(DISTINCT e.id) … AND EXISTS (SELECT 1 FROM event_payments p WHERE p.event_id=e.id)` |
| Eventos com nota em 2026 | 10 de 553 | `SELECT count(*) FILTER (WHERE with_invoice), count(*) FROM calendar_events WHERE cancelled_at IS NULL AND start_at >= '2026-01-01'` |
| Acréscimos BV | 1 no total, 0 pagos, 0 em satélite; *(conferência de 06/10)* esse 1, de evento futuro, **sem PIX** no acréscimo (com recebedor) | `SELECT count(*), count(*) FILTER (WHERE coalesce(a.bv_pix,'')=''), count(*) FILTER (WHERE coalesce(a.bv_recipient,'')=''), count(*) FILTER (WHERE e.start_at >= '2026-10-01') FROM event_acrescimos a JOIN calendar_events e ON e.id=a.event_id WHERE a.is_bv`; `SELECT count(*) FILTER (WHERE e.group_leader_id IS NOT NULL), count(*), count(*) FILTER (WHERE a.bv_payment_status IN ('pago','no_banco')) FROM event_acrescimos a JOIN calendar_events e ON e.id=a.event_id WHERE a.is_bv` |
| Comissão EducaManto `a_pagar` | 2 | `SELECT count(*) FROM commission_payments c JOIN calendar_events e ON e.id=c.event_id WHERE e.event_type='EDUCAMANTO' AND c.status='a_pagar'` |
| Evento com venda, vendedor e **nenhuma** linha de comissão | 35 — mas **32 são de dois vendedores com `receives_commission = false`** (22 + 10; 11 futuros): não ter linha é o certo. Só **3** têm vendedor comissionado: 62, 69 e 203 da `PARADA` (maio, já realizados) | `SELECT count(*) FROM calendar_events e WHERE e.sale_value > 0 AND e.cancelled_at IS NULL AND e.group_leader_id IS NULL AND e.seller_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM commission_payments c WHERE c.event_id=e.id)`; a quebra: `SELECT e.seller_id, u.receives_commission, count(*), count(*) FILTER (WHERE e.start_at >= '2026-09-30') FROM calendar_events e JOIN users u ON u.id=e.seller_id WHERE … GROUP BY 1,2` |
| Gastos extras ligados a evento, por categoria | Figurino 57 · Outros 23 · Manutenção 7 · Marketing 4 — nenhuma devolução | `SELECT category, count(*) FROM special_expenses WHERE event_id IS NOT NULL GROUP BY 1` |
| Devolução pendente ligada a evento | 0 | `SELECT count(*) FROM special_expenses WHERE category='Devolução a cliente' AND status='pendente' AND event_id IS NOT NULL` |
| Eventos marcados pela 303 | 0 (produção em 01/10: "Sumiços: 0") | `SELECT count(*) FROM calendar_events WHERE google_missing_since IS NOT NULL` |
| Grupos comerciais *(revisão de negócio, 02/10)* | **7** principais, **22** satélites; só 1 grupo com dias no futuro (o EducaManto 1321, 2 satélites); nenhum satélite com venda; **3** satélites com comprovante anexado no próprio dia (183, 287, 352, todos passados) | `SELECT count(*), count(*) FILTER (WHERE e.start_at >= '2026-10-01'), count(*) FILTER (WHERE EXISTS (SELECT 1 FROM event_payments p WHERE p.event_id=e.id)), count(*) FILTER (WHERE coalesce(e.sale_value,0) > 0), count(DISTINCT e.group_leader_id) FROM calendar_events e WHERE e.group_leader_id IS NOT NULL AND e.cancelled_at IS NULL` |
| Evento com comissão **paga** que o botão Excluir aceitaria (sem venda, comprovante nem escalado) *(02/10)* | **0** — a única comissão paga em evento de venda zerada é a do satélite 287 (R$ 137,50), que tem 2 comprovantes e 2 escalados | `SELECT count(DISTINCT e.id) FROM calendar_events e JOIN commission_payments c ON c.event_id=e.id AND c.status IN ('pago','no_banco') AND c.amount > 0 WHERE e.cancelled_at IS NULL AND coalesce(e.sale_value,0)=0 AND NOT EXISTS (SELECT 1 FROM event_payments p WHERE p.event_id=e.id) AND NOT EXISTS (SELECT 1 FROM event_roles r WHERE r.event_id=e.id AND r.talent_id IS NOT NULL)` (não olha contrato: com ele o número só cai) |
| Comissões EducaManto `a_pagar`, com a data *(02/10)* | 2: evento 1321 (R$ 2.165,00, evento em 03/10) e evento 354 (R$ 600,00, evento em 07/10) — `payable_from` = data do evento nas duas | `SELECT c.id, c.event_id, c.amount, c.sale_date, c.payable_from, e.start_at::date FROM commission_payments c JOIN calendar_events e ON e.id=c.event_id WHERE e.event_type='EDUCAMANTO' AND c.status='a_pagar'` |
| Reembolsos cobrados da cliente (`event_reimbursements`) *(02/10)* | **0** em toda a base | `SELECT count(*) FROM event_reimbursements` |
| Usuários por papel *(02/10)* | FINANCEIRO: **0 ativos** (1 inativo); SUPERADMIN 3; COMERCIAL 3; REVENDEDOR_EDUCAMANTO 2 | `SELECT r.name, count(*) FILTER (WHERE u.is_active), count(*) FROM roles r LEFT JOIN user_roles ur ON ur.role_id=r.id LEFT JOIN users u ON u.id=ur.user_id GROUP BY r.name` |
| Comissão **paga a menos** do que a conta de hoje *(06/10, Q7; segunda rodada: fica quieto — só contexto da Q12, nada se lista nem se paga; terceira rodada: a Q12 = B é o item 1e, só daqui para frente)* — evento vivo, vendedor comissionado, não EducaManto, não principal de grupo | De 137 eventos com comissão paga, **3** pagaram menos: 270 (−R$ 22,00), 294 (−R$ 18,75) e 311 (−R$ 36,25) = **R$ 77,00**; o histórico dos três mostra a venda **subindo depois** do pagamento (ex.: 311, de R$ 7.600 para R$ 9.050 em 30/07, comissão paga em 07/07 sobre 7.600). E **1** pagou mais (405, +R$ 6,61, venda que caiu). Os dois principais de grupo com comissão paga batem; nenhuma EducaManto paga. Todos do mesmo vendedor | `WITH bv AS (SELECT event_id, sum(amount_brl) bv FROM event_acrescimos WHERE is_bv GROUP BY 1), pg AS (SELECT event_id, sum(amount) pago FROM commission_payments WHERE status IN ('pago','no_banco') AND event_id IS NOT NULL GROUP BY 1) SELECT e.id, round(((greatest(e.sale_value-coalesce(bv.bv,0),0))*coalesce(e.commission_rate,2.5)/100)::numeric,2) esperado, pg.pago FROM calendar_events e JOIN pg ON pg.event_id=e.id LEFT JOIN bv ON bv.event_id=e.id JOIN users u ON u.id=e.seller_id WHERE e.cancelled_at IS NULL AND e.sale_value>0 AND u.receives_commission AND NOT coalesce(e.is_cortesia_permuta,false) AND coalesce(e.event_type,'')<>'VIRTUAL' AND upper(e.title) NOT LIKE '(EDU%' AND e.group_leader_id IS NULL` (taxa padrão 2,5 de `site_settings`; o histórico: `event_logs` com "venda" nos três) |
| Comissão **nunca lançada** *(06/10, Q7; segunda rodada: fica quieto)* | Os 3 eventos de maio com venda e vendedor comissionado sem linha (62, 69 e 203, seção acima): **R$ 308,88** pela conta de hoje (170,00 + 104,50 + 34,38), mesmo vendedor. A `PARADA` (`:112-114`) já diz que salvar a aba Comercial faz a linha nascer — e, pela regra da 299 (valor que chegou depois), ela nasceria no ciclo corrente | a consulta "Evento com venda… e nenhuma linha", com a conta do `esperado` acima |
| Ensaios futuros *(06/10, 1c-Q3)* | **16** ensaios em 16 shows futuros, nenhum cancelado; 12 desses shows têm elenco escalado (**42** escalações, 19 aceitas); nenhum dos 67 ensaios ligados a show tem autor registrado (43 têm só o "Evento criado" do sync, ator "Sistema") | `SELECT count(*), count(DISTINCT e.parent_event_id) FROM calendar_events e JOIN calendar_events p ON p.id=e.parent_event_id WHERE e.event_type='ENSAIO' AND e.start_at >= '2026-10-01' AND p.cancelled_at IS NULL`; escalados: `event_roles` com `talent_id` nesses shows; autor: `event_logs` dos ensaios por mensagem e `actor_role` |
| Equipe de Ensaio e elenco que receberia o aviso *(06/10, Q11)* | **2** usuários ativos com papel ENSAIO (e 2 com CASTING); eventos futuros com elenco: **34** eventos, 108 escalações (57 aceitas), 54 pessoas — **todas** com e-mail de contato | `SELECT r.name, count(*) FILTER (WHERE u.is_active AND u.has_access) FROM roles r JOIN user_roles ur ON ur.role_id=r.id JOIN users u ON u.id=ur.user_id WHERE r.name IN ('ENSAIO','CASTING') GROUP BY 1`; `SELECT count(DISTINCT e.id), count(*), count(*) FILTER (WHERE r.invite_status='accepted'), count(DISTINCT r.talent_id), count(*) FILTER (WHERE coalesce(t.email_contact,'')='') FROM event_roles r JOIN calendar_events e ON e.id=r.event_id JOIN talents t ON t.id=r.talent_id WHERE r.talent_id IS NOT NULL AND e.cancelled_at IS NULL AND e.start_at >= '2026-10-01' AND coalesce(e.event_type,'')<>'ENSAIO'` |

O que isso decide:

- **Não há cancelado "legado" no espelho** e, pela recontagem de 29/09, "Cancelar" tem zero uso
  em produção: a regra de "cancelado sem linha = legado" existe por segurança, não por volume.
  **Recontar em produção** antes do deploy (`cancelled_at IS NOT NULL`): cada um que existir vira
  legado para sempre (comissão 0, imposto 0, BV só o pago), e a trava da D35 garante que nenhum
  nasce entre a 303 e esta entrega.
- **Metade dos eventos futuros com dinheiro já tem a comissão paga**: a FR-017/FR-018 (comissão paga
  não é reescrita; o próximo repasse desconta) é o caminho principal, e a matriz do verify precisa
  do `hoje` injetado nos dias 1 a 5 (repasse do dia 5 ainda não saiu).
- **Os dois estornos históricos estão `pago`** no espelho, e a auditoria (`audit_logs`,
  `entity_type='commission'`) mostra como: não foi o "Pagar Mês" da tela de Comissões, foi o
  **"pago" do item da Planilha** (`liquidar_periodo`), clicado de novo num ciclo que já tinha
  sido pago. Ciclo de julho: pago em 05/08 com 37 linhas; o estorno 151 nasce em 07/08; em 10/08
  o item é marcado "pago" outra vez, agora com 38. Ciclo de agosto: pago em 09/09 com 43; o
  estorno 211 nasce em 17/09; em 23/09 "pago" de novo, com 44. Ou seja: nos dois casos o repasse
  do ciclo saiu **antes** de o estorno existir (o defeito da História 4); se o desconto foi feito
  por fora depois, só o financeiro sabe (D16 e Q3). *(06/10, 1b-Q3: ficam como estão — pago a
  mais no passado não se desconta; a conferência deixa de ser necessária.)* Não há estorno `a_pagar` com `event_id` (o filtro `event_id IS NULL` de C3 não
  esconde nada) e não há linha `no_banco` (a mudança da tela de Comissões não altera mês nenhum
  hoje).
- **BV e nota são raros** (1 BV, 0 com nota entre os futuros com dinheiro): os blocos de BV
  e imposto do diálogo quase nunca aparecem; o verify os cobre com eventos semeados.
  Recontar em produção, porque a 099b (onda 3) vai fazer o BV chegar ao evento. *(06/10: o
  bloco do BV deixa de ter campo — mostra o BV proporcional ao retido, 1b-Q2.)*
- **Eventos com venda e sem linha**: dos 35, só os **3** de vendedor comissionado (62, 69, 203)
  ganhariam linha — cancelar um deles com retido > 0 passa a **criar** a linha de comissão (é a
  letra da FR-016). Nos outros 32 a comissão cheia é zero (`receives_commission = false`) e o
  cancelamento não cria nada; o verify precisa dos dois casos. *(Segunda rodada: os três são de
  maio e têm todo o cachê pago — 7, 4 e 2 escalações —, então a recusa da Q4 = B os alcança; e o
  passado fica quieto, 1b-Q7. O caso continua no desenho, e o verify o semeia — cenário 10.)*
- **Grupo comercial é raro hoje e vai deixar de ser** *(revisão de negócio, 02/10)*: 7 grupos na
  história, um com dias no futuro. A regra "solte os dias antes de cancelar o principal" quase
  não é exercitada; com os dias adicionais da 3b (D5) toda venda de vários dias vira grupo — é a
  **Q1**. E 3 dos 22 satélites têm comprovante anexado no próprio dia: esse dinheiro não entra no
  "pago" do principal (`total_recebido` soma só o próprio evento). *(06/10, Q1 = C: a regra
  "solte os dias" sai; o cancelamento do grupo soma os comprovantes de todos os dias, como a
  cobrança da 299 já faz — seção 4. O verify semeia os grupos, porque o espelho tem um só com
  dias no futuro e a 3b só sobe depois.)*
- **Não existe "o Financeiro" como usuário** *(02/10)*: nenhum usuário ativo tem o papel. Quem
  fecha a Planilha e paga a devolução e a multa ao elenco é um dos três Superadmins. Abrir a
  página de Cancelamentos ao Financeiro não muda quem a lê hoje; e os cenários "FINANCEIRO" do
  verify precisam de usuário descartável com o papel.
- **A exclusão com comissão paga não tem caso hoje** *(02/10)*: zero eventos. Corrigir o ciclo do
  estorno da exclusão (D23) não muda nenhum número existente; é só o caminho que deixa de repetir
  o que aconteceu com o 151 e o 211.
- **O "pago a menos" é pequeno, de um vendedor só, e tem causa viva** *(06/10)*: R$ 77,00 em 3
  eventos cuja venda subiu depois da comissão paga, mais R$ 308,88 em 3 eventos que nunca
  ganharam linha — R$ 385,88 no espelho. O "pago a mais" que fica para trás (1b-Q3): os dois
  estornos (R$ 262,39) e o evento 405 (R$ 6,61). *(Segunda rodada, 1b-Q7: o passado fica quieto —
  nada disso se lista, confere, reconta ou lança, nesta entrega ou no deploy.)* O número fica só
  como contexto da **Q12** (13/10: B, o item **1e**, que a ataca daqui para frente): a causa do
  primeiro grupo continua no código
  (`comissoes_ops.py:865`) — toda venda que cresce depois do repasse repete o caso, e metade dos
  eventos futuros com comprovante já tem a comissão paga (28 de 59, acima).
- **Satélite com comissão própria** *(segunda rodada, Q5 = B)*: 1 linha paga (R$ 137,50, o
  satélite 287, de junho) e 1 cancelada em satélites (`SELECT c.status, count(*), sum(c.amount)
  FROM commission_payments c JOIN calendar_events e ON e.id=c.event_id WHERE e.group_leader_id IS
  NOT NULL GROUP BY 1`). Raro, mas é o caso em que passar a venda a um satélite poderia descontar
  do vendedor uma comissão que não é da venda — seção 4.
- **Grupos e a virada do mês** *(segunda rodada, Q5 = B e Q13; terceira rodada: Q15)*: dos 7 grupos vivos, **nenhum**
  tem dia noutro mês que não o do principal, e em **3** o principal não é o dia mais cedo
  (agrupados à mão) — `SELECT count(DISTINCT l.id), count(DISTINCT l.id) FILTER (WHERE
  to_char(s.start_at,'YYYY-MM') <> to_char(l.start_at,'YYYY-MM')), count(DISTINCT l.id) FILTER
  (WHERE s.start_at < l.start_at) FROM calendar_events s JOIN calendar_events l ON
  l.id=s.group_leader_id WHERE s.cancelled_at IS NULL AND l.cancelled_at IS NULL`. Passar a venda
  para outro mês é raro hoje; com os dias da 3b, toda venda de fim de mês pode cruzar.
- **Ensaio e aviso viram caso comum** *(06/10)*: 16 shows futuros com ensaio; um cancelamento
  de show com ensaio vai apagar o ensaio no Google e avisar a equipe e o elenco. O e-mail ao
  artista e o alerta à equipe já existem; o autor do ensaio não existe em lugar nenhum — "quem
  marcou o ensaio" só pode ser lido como a equipe de Ensaio (premissa, seção 8). *(Segunda rodada,
  1b-Q11 = B: o elenco recebe o e-mail em todo cancelamento — 34 eventos futuros com elenco, 54
  pessoas, todas com e-mail —, e a equipe de Ensaio, o sino, só quando havia ensaio. *Quarta
  rodada, 1c-Q10*: o Casting recebe o sino com o pedido de tirar os escalados e avisá-los pelo
  WhatsApp — 2 usuários ativos com o papel CASTING, `SELECT r.name, count(DISTINCT u.id) FROM
  users u JOIN user_roles ur ON ur.user_id=u.id JOIN roles r ON r.id=ur.role_id WHERE u.is_active
  AND u.has_access AND r.name='CASTING' GROUP BY 1`.)*
- **Taxa de comissão** *(quarta rodada, 1e-Q2)*: a padrão é 2,5% (`site_settings`), a EducaManto
  está vazia (vale a de fábrica, 5%) e **nenhum** evento tem taxa própria (0 de 247 com venda) —
  hoje a taxa congelada no cancelamento é a padrão, e a da data de venda coincide com ela enquanto
  a padrão não mudar.

## 4. Desenho proposto

Condensa `pesquisa/00-integracao.md` (§1–§4) e as frentes `cancelar-dados`, `comissao`, `dre` e
`comercial`, **já com as emendas da revisão adversarial** (onde a revisão emendou, vale a emenda).
A regra do dinheiro é uma só e vale para todo cancelamento — do evento marcado pela 303 e do
botão da 224 (FR-021) —, exceto venda virtual (estorno próprio). Venda de vários dias (grupo
comercial) segue a **Q1 = C** (06/10): cancelar o principal cancela todos os dias juntos, com o
dinheiro da venda inteira; cancelar um dia que não é o principal cancela só aquele dia, e a venda
do principal diminui (subseção "Venda de vários dias" abaixo). *(A versão de 02/10 descrevia a
opção A — "o principal só cancela depois de soltar os dias; o satélite cancela só com o motivo" —;
todo texto dessa opção saiu desta seção.)*

### Backend

**Modelo (migration única, `down_revision = "a7c3e91f4d28"`, só `create_table`, sem backfill).**

- `event_cancellations` (1:1, `event_id` UNIQUE, FK CASCADE): `regime` (`venda` | `satelite` |
  `virtual` | `dia` — *06/10*: `dia` é o dia de um grupo cancelado sozinho, Q1 = C), `refund_mode`
  (`tudo` | `parte` | `nada` — a escolha no ato, **imutável**; o modo
  corrente é derivado de pago × devolvido), `sale_value` e `commission_full` **congelados**,
  `commission_seller_id` (beneficiário congelado), `seller_id` (vendedor do evento no ato, para o
  recorte comercial), `with_invoice`, `retained_tax` (`NULL` = não se aplica), `created_at` /
  `updated_at` (São Paulo sem fuso, como `cancelled_at`), `updated_by_id`. *(06/10)* Nos dois
  regimes de dia de grupo — `satelite` (cancelado junto com o principal) e `dia` (cancelado
  sozinho) —, `group_leader_id` guarda o principal no ato; só no `dia`, `sale_value_before` e
  `sale_value_after` guardam a venda do principal antes e depois do corte. *(Quarta rodada,
  1e-Q2)* `commission_rate` — a taxa com que a comissão cheia foi congelada (a comum ou a
  EducaManto, a que o cálculo usou), lida no ato pela função única da taxa e **reusada** em todo
  recongelamento (abaixo). Nomes provisórios — o `/speckit-plan` fecha.
- `event_cancellation_bvs` (uma por acréscimo BV no ato): `acrescimo_id` (SET NULL), `recipient`,
  `pix`, `original_amount` (o BV cheio congelado), `paid_at_cancellation` (`pago` ou `no_banco` no
  ato conta como pago — extensão do princípio da FR-017). *(06/10, 1b-Q2: sai a coluna
  `negotiated_amount` — o BV do cancelado é a proporção do retido, calculada ao vivo como a
  comissão; não há coluna de ajuste manual: "devemos dividir de forma proporcional" é a regra, e a
  Q6 que perguntava pelo ajuste saiu na conferência.)* `recipient` e `pix` são a cópia do
  acréscimo no ato — completados pelo diálogo quando faltam (regra nova da 3a, "BV a pagar sem
  PIX", abaixo). *(Quarta rodada, 1c-Q11 = C)* Corrigidos depois pelo Superadmin, o recebedor, o
  PIX e o cheio do BV não pago são regravados aqui e no acréscimo, juntos ("O que recongela",
  abaixo).
- *(Quarta rodada, 1c-Q10 — tirar da escala continua possível no cancelado)*
  `event_cancellation_elenco` (uma linha por artista escalado nos dias que o cancelamento
  alcança, no ato — os mesmos que recebem o aviso e a lista da multa): `cancellation_id`
  (CASCADE), `talent_id` (FK, sem cascade de apagar — artista com multa não some),
  `role_id` (SET NULL), `character_name` e o cachê da vaga **só como referência** (cópias do ato),
  `day_event_id` (o dia, no grupo). É o que deixa o Casting tirar o artista da vaga sem apagar o
  direito dele à multa: a vaga perde o talento (`assign_role` grava `talent_id` nulo), a linha
  daqui fica. Quem recusou o convite e a vaga de presença do técnico de som não entram (molde do
  casting, `casting_ops.py:150-161`). Nome provisório ~~; o `/speckit-plan` pode escolher outra
  forma de guardar a lista — o plano da 1c sugere uma coluna JSON em `event_cancellations`, na
  mesma migration~~ *(costura de 13/10, quarta rodada: a forma é **esta tabela**, nas duas
  entregas — a 1c tirou a sugestão da coluna JSON)*; a tabela fica porque a multa aponta para a
  linha (`elenco_id`) e o cachê de referência é dinheiro (seção 4, "O que NÃO fazer": nada de
  dinheiro em JSON). O `EventLog`, que não se consulta, não serve.
- A relação é declarada **no filho**, no molde de `Event3DDismissal` (`app/models.py:2376`), com
  `backref("cancelamento", uselist=False, cascade="all, delete-orphan")`: a classe `CalendarEvent`
  não é tocada, e `db.session.delete(event)` leva a linha junto sem mexer em
  `_clear_event_side_tables` (risco transversal do plano). Regimes, modos e estados viram
  constantes em `app/constants.py`.
- **Pago e devolvido não são congelados**: são lidos ao vivo de `EventPayment` e da devolução.
  Cancelado sem linha é `legado` (comissão 0, imposto 0, BV só o que está pago) — ou `virtual` /
  `satelite` quando o evento for um deles. Nenhuma coluna nova em `calendar_events`,
  `event_acrescimos` ou `commission_payments`.

**`app/calendar/cancel_ops.py` (reescrito em funções de ~30 linhas).**

- `cancelar_evento` fatiada em `_validar_devolucao`, `_validar_pix_do_bv` (*06/10*: o antigo
  `_validar_bv`, que conferia o BV negociado, saiu com a 1b-Q2; o que fica é exigir recebedor e
  PIX do BV que ainda vai ser pago — regra nova da 3a), `_validar_imposto`, `_congelar`, com `CancelValidationError(message, field=None, status=400)` e **ordem fixa**:
  `with_for_update` na linha do evento → validações → congelar (depois de `db.session.flush()`,
  pela armadilha do cache da base EducaManto) → `_registrar_devolucao` → flush → calcular o alvo
  → reconciliar a comissão → `cancelled_at` → `EventLog` + `_log_sync` com modo, valor devolvido,
  retido, BV proporcional por recebedor (06/10, 1b-Q2), imposto e — *06/10* — os dias, os ensaios
  cancelados, a multa por artista e quem foi avisado (FR-023). `IntegrityError` no UNIQUE vira
  409.
- Recusas novas (todas 409, sem campo): "Devolução a cliente" **pendente** ligada ao evento
  ("aprove ou rejeite antes de cancelar"); "Tudo" divergente do servidor (extra `max_devolucao` =
  recebido − já devolvido); já cancelado; *(06/10, 1b-Q4 = B)* **evento com cachê já pago ao
  elenco** (`codigo: "cache_pago"`, "Este evento tem cachê pago ao elenco e não pode ser
  cancelado. Para devolver dinheiro à cliente, lance uma Devolução em Gastos Extras." — no grupo,
  vale para cada dia que o cancelamento alcança, e a frase diz qual); *(06/10, 1c-Q3)* evento do
  tipo ENSAIO (`codigo: "ensaio"`: o ensaio segue o show). **A recusa do líder de grupo sai**
  (`cancel_ops.py:289-292`, 1b-Q1 = C). A checagem de cachê pago é **uma função só**,
  `cache_pago_do_evento(event)` (escalação com talento e `payment_status` `pago` ou `no_banco`,
  fora a vaga de presença do técnico de som), que o 2a importa para recusar o pedido pela mesma
  régua. Em regime `venda`, **sem `modo` o
  cancelamento é recusado** (400 `devolucao_modo`) — sem ramo de compatibilidade para o bundle
  antigo, que mostra `e.message` legível.
- **Evento marcado pela 303**: o núcleo não chama o Google, não devolve aviso e tira a marca por
  `sumico_ops.desmarcar(event, motivo="cancelado", …)` — hoje esse motivo **estoura
  `ValueError`** (`_MOTIVOS_DE_DESMARCAR` só tem `reapareceu` e `devolvido`,
  `sumico_ops.py:60-62`, `:279-280`): entra `MOTIVO_CANCELADO` no conjunto. E a chamada vem
  **antes** de gravar `cancelled_at`: `desmarcar` devolve `False` sem escrever quando
  `is_google_missing` é falso, e a propriedade já é falsa em evento cancelado. A recusa
  `EventoMarcadoError` sai de `cancelar_evento` e fica só no caminho de exclusão. Id `virtual-local-…` também não chama o
  Google. O `EventLog` do cancelamento deixa de passar `created_at` em São Paulo (o default do
  modelo é UTC, `app/models.py:631`) — some o "3 h antes".
- `_registrar_devolucao(event, devolucao, actor, *, complemento=False)` continua criando o Gasto
  Extra aprovado (muda só a descrição); ganha teto (≤ recebido − já devolvido) e nome/PIX
  obrigatórios em Tudo/Parte. Ao tocar uma devolução aberta, regrava `disbursement_type='cliente'`
  e completa nome/PIX vazios (vítimas do "Salvar" antigo).
- **Resumo único (FR-026)**: `ResumoCancelado` (Decimal), `resumo_cancelado(event)`,
  `resumos_cancelados(events)` em lote, `serializar_resumo_cancelado` (fronteira float). Devolução
  = `SpecialExpense` com `category == CATEGORY_DEVOLUCAO`, `event_id` do evento e
  `status == "aprovado"` (predicado `filtro_devolucao`, **nunca por `disbursement_type`**).
  Retido = pago − devolvido, nunca negativo. Comissão do retido = `comissao_do_retido(cheia,
  retido, venda) = min(cheia, arredonda(cheia × retido ÷ venda))`, 0 se venda, retido ou cheia ≤
  0 — função pura usada pelo resumo e pela prévia. O resumo expõe o ciclo e o beneficiário de
  cada linha viva (para o link da tela). *(06/10, 1b-Q2)* O BV do cancelado é a **mesma conta**:
  `bv_do_retido(bv_cheio, retido, venda) = min(bv_cheio, arredonda(bv_cheio × retido ÷ venda))`
  por acréscimo BV, com o BV cheio congelado em `event_cancellation_bvs.original_amount` — o
  exemplo da seção 6 (BV 200, venda 2.000, retido 400) dá 40, o mesmo número que a versão
  "negociada" usava. No grupo, `pago` e `devolvido` somam todos os dias do grupo (subseção
  "Venda de vários dias").
- `previa_cancelamento(event, devolucao) -> {efeito}` (FR-015): pago, já devolvido, cheia, paga,
  retido, comissão do retido, ajuste e em que repasse cai — **mesma conta da execução**, só sem
  `with_for_update`. Parse por Decimal; valor inválido, negativo ou acima do recebido → 400
  `fields.devolucao`.
- `alterar_devolucao(event, *, devolucao_total, nome, pix, observacao, imposto_retido,
  actor)` (FR-015a + D36; *06/10*: sem `bv_negociado` — o BV acompanha o retido sozinho, e não
  há parâmetro de BV: a proporção é a regra da 1b-Q2): o corpo informa o **novo total**; piso =
  devoluções pagas ou no banco; teto = pago; a devolução aberta absorve a diferença (consolidada numa só;
  excluída com auditoria quando zera); sem aberta e acima do piso nasce um **complemento**. Começa
  pelo `with_for_update` do evento (cancelado com "Nada" não tem devolução para travar). É o
  **único escritor autorizado** da devolução travada: escreve direto no ORM dentro de
  `cancel_ops` (não passa por `edit_expense`/`delete_expense`, que recusariam) e registra
  `AuditLog` pelo `_log` de `gastos_ops`. Não regrava `refund_mode`. Regrava o imposto
  quando vem no corpo; o BV não pago e a comissão acompanham o retido novo pela proporção (1b-Q2; BV já
  pago nunca é reescrito), chama a reconciliação da comissão, grava
  `EventLog` e devolve o resumo.
- `reaplicar_cancelado(event)` (D36): o que o endpoint de comprovante chama, na mesma transação,
  quando o Superadmin acrescenta, corrige ou exclui comprovante de evento cancelado — recusa com
  409 se o novo pago ficar abaixo do já devolvido. *(Terceira rodada, 1c-Q7 = A com os dados de
  venda editáveis)* Chamada também pela gravação da aba Comercial do cancelado quando muda o valor
  da venda ou a taxa: recongela `venda` e a comissão cheia com o valor novo (o BV cheio e o
  beneficiário congelados não mudam) e reconcilia comissão e BV pela proporção — só no regime
  `venda`; o dia cortado e o antigo 1º dia que passou a venda não têm dados de venda (o
  `PATCH …/comercial` já recusa satélite, `agenda_write.py:1124-1129`). Venda nova abaixo do
  retido não é recusada: a conta já tem teto (comissão e BV do retido nunca passam do cheio).
  *(Quarta rodada — 1c-Q11 = C e 1e-Q2)* Chamada também quando o Superadmin troca o **vendedor**
  e quando muda um **acréscimo** do cancelado; e o recongelamento **reusa a taxa congelada**
  (`event_cancellations.commission_rate`), salvo quando é a própria taxa que muda (ou a data de
  venda, que relê a taxa daquela data pela tabela de histórico da 1e) — nunca relê a padrão de
  hoje. O que cada dado recongela está em "O que recongela", na subseção Travas.
- `cancelados_do_periodo(inicio, fim, *, seller_id=None, educamanto_only=False)` por
  `cancelled_at`, `totais_cancelamentos`, `retido_por_vendedor` — **fonte única** para as duas
  DREs, o Dashboard Comercial, `/admin/desempenho` e a página de Cancelamentos; o filtro de tipo
  é `or_(event_type.is_(None), event_type.notin_([ENSAIO, VIRTUAL]))` (seguro contra `NULL`,
  dívida 47); o regime e o vendedor vêm da linha congelada, não do evento ao vivo. *(Segunda
  rodada — o dia cortado não tem retido próprio.)* Só o regime `venda` (e o `legado`) traz retido,
  comissão do retido e BV do retido para as somas — `totais_cancelamentos`, `retido_por_vendedor`,
  a linha "Retido de cancelamentos" das DREs, o card da 1c e o Dashboard Comercial. O dia cortado
  sozinho (`dia`, inclusive o antigo 1º dia que passou a venda) entra com retido **zero**: o que a
  Manto retém dele já está **dentro da venda nova** do principal vivo, que conta no mês do evento
  (seção 4, "Venda de vários dias") — somá-lo de novo contaria o mesmo dinheiro duas vezes. O
  `satelite` do cancelamento inteiro também entra com zero (o retido é o do principal). Os dois
  aparecem na página de Cancelamentos (com a devolução do dia, no caso do `dia`) e não contam em
  `n_cancelados` — a quantidade do card e da DRE é de vendas canceladas, não de dias.
- `bv_da_planilha(acrescimo)`: evento vivo → `amount_brl`; `venda` com filha → `amount_brl` se
  `paid_at_cancellation`, senão o **proporcional ao retido** (`bv_do_retido`; `None` quando zero →
  some da Planilha); `venda` sem
  filha, `legado`, `satelite`, `dia` e `virtual` → `amount_brl` se pago/no_banco, senão `None`. BV
  já pago **nunca** é reescrito nem escondido (FR-019). *(Revisão de negócio, 02/10: a versão
  anterior deixava o BV **não pago** de satélite e de venda virtual cancelados na Planilha pelo
  valor cheio ("não mexe") — contra a D23, "BV de cancelado fora da Planilha". O que a emenda 28
  da pesquisa protegia era o BV **já pago**, e a regra "se pago, fica" já o protege. Sem caso no
  espelho: 0 BV em satélite, seção 3.)* *(06/10, 1b-Q2: o BV proporcional fica na Planilha do
  **mês do evento**, como todo BV — "ficam na data original"; as consultas de BV das duas
  Planilhas, `routes.py:1043-1052` e `financeiro_read.py:706-714`, continuam pela data do evento
  e ganham só o filtro/valor por `bv_da_planilha`. Vai com o recebedor e o PIX do acréscimo, que
  a regra nova da 3a torna obrigatórios.)*
- *(Conferência de 06/10 — regra nova da 3a: "é de extrema importância que, ao colocar na agenda
  um evento com BV, seja obrigatório colocar o PIX de quem receberá o BV, para que isso vá para a
  planilha de pagamentos".)* **BV a pagar sem PIX.** A obrigação nasce na 3a, que sobe em
  paralelo, e não alcança o BV que já está no evento: o único BV do espelho, de evento futuro, não
  tem PIX (seção 3). E o cancelamento é a última chance de completá-lo — depois dele
  `PUT …/acrescimos` dá 409 e `substituir_acrescimos` não faz nada (Travas, abaixo). Por isso
  `_validar_pix_do_bv`: em regime `venda`, todo BV **não pago** cuja proporção do retido sai maior
  que zero precisa de recebedor e PIX (no corte de um dia o principal segue vivo e editável, e não
  precisa) — os do
  acréscimo (`EventAcrescimo.bv_recipient`/`bv_pix`, `models.py:1863-1864`) ou os que o diálogo
  manda em `bvs[]`; faltando, 400 `bv_pix_<acrescimo_id>` e nada gravado. O que vier no corpo é
  gravado no acréscimo, antes do congelamento e na mesma transação (a Planilha continua lendo
  recebedor e PIX do acréscimo e marcando o que falta, `financeiro/routes.py:893-899`), e copiado
  para `event_cancellation_bvs`. BV com proporção zero ("Tudo"
  devolvido) ou já pago não pede nada.
- *(Completude, 02/10)* **Onde fica a chamada ao Google na ordem fixa, e a trava de ambiente.** A
  "ordem fixa" acima não diz onde entra o `gcal_delete` do evento **não** marcado. Hoje ele roda
  antes do commit (`:300-308`); com o `with_for_update` novo, isso seguraria a linha do evento
  durante uma chamada de rede. Premissa: a remoção do Google vai **depois do commit**, fora do
  bloqueio; falha continua virando `aviso` sem desfazer o cancelamento (como hoje), e o evento que
  sobrar no Google não ressuscita — o sync pula cancelado (`calendar/routes.py:2208`). E a chamada
  passa a respeitar `CALENDAR_SUPPRESS_EVENT_WRITES` (Princípio XIV; `app/config.py:145-168` diz
  que cancelar "continua escrevendo sem trava", dívida 69 do `docs/05`): travado, o cancelamento
  conclui no banco, não chama o Google e devolve o aviso. O dublê de `delete_event` do verify fica
  como segunda barreira. O `/speckit-plan` confirma os dois pontos.
- *(Completude, 02/10)* **O bloqueio precisa reler.** `with_for_update` sozinho devolve o objeto que
  a sessão já tem: o endpoint carrega o evento para o 404/403 antes do núcleo, e as linhas de
  comissão podem já estar no mapa de identidade (prévia, `event.commission_payments`). O molde é
  `sumico_ops._bloquear_e_revalidar` (`:716-733`): `.with_for_update().populate_existing()`, sem
  `joinedload` — no evento **e** nas linhas de comissão do evento, antes de qualquer conta. Sem
  isso, cancelar ao mesmo tempo em que alguém marca o item "pago" na Planilha
  (`liquidar_periodo` não trava nada; só `pay_seller_month` trava, `comissoes_ops.py:526`)
  reescreve para 20 uma linha de 100 que acabou de ser paga — a regra "paga nunca é reescrita"
  quebrada por corrida.

**`app/financeiro/comissoes_ops.py`.**

- `_beneficiario_comissionado(event, settings)` extraído do `should_have` (`:816-826`) e
  `comissao_cheia_do_evento(event, settings) -> (Decimal, beneficiario_id | None)`: aplica o mesmo
  `should_have` (venda, beneficiário com `receives_commission`, não cortesia, não virtual) e só
  então `_event_commission`. É a única definição de "comissão cheia", usada no congelamento, na
  prévia e na linha — senão resumo/DRE e Planilha divergem (FR-020). A extração exige regressão
  main × branch das comissões (`docs/decisoes/PARADA_REMOCAO_JINJA.md`).
- *(Quarta rodada, 1e-Q2 — "um evento com data de venda 12/10 deve usar a comissão configurada no
  dia 12/10")* **A taxa é a da data de venda, e fica congelada.** `comissao_cheia_do_evento`
  devolve também a taxa que usou (a do evento, se ele tem uma; senão a configurada — a comum,
  `_get_commission_rate`, ou a EducaManto, `_educamanto_commission_rate`,
  `comissoes_ops.py:584-596`), e o cancelamento a grava em `event_cancellations.commission_rate`.
  Fazer essas duas funções devolverem a taxa **vigente na data de venda** é a regra da 1e-Q2, e
  não se constrói aqui: mora na função única da taxa, que o item que a construir altera (seção 9,
  "1e") — o congelamento, a prévia, o alvo do principal vivo no corte de um dia e o recongelamento
  passam por ela e a herdam sem tarefa a mais. Esta entrega garante as duas metades que são dela:
  (1) **nenhum** lugar do cancelamento lê `settings.default_commission_rate` por fora da função;
  (2) depois do ato, a comissão do cancelado **nunca** acompanha a taxa padrão — o recongelamento
  (valor, cortesia, vendedor, acréscimo, comprovante, devolução) usa a taxa congelada; só a
  correção da própria taxa pelo Superadmin a troca — e a da data de venda, que relê a taxa
  daquela data (o plano da 1e constrói a regra como tabela de histórico da taxa padrão, lida por
  `_get_commission_rate` pela data de venda). *(Quinta rodada, Q17 = A — "Sim.")* Essa correção
  refaz a comissão do retido para mais **e para menos**, também a parte já paga, como toda
  correção do cancelado: subiu, a diferença entra no primeiro repasse aberto do vendedor; desceu,
  desconta. Não se guarda com que taxa cada parte foi paga — a reconciliação compara o alvo novo
  com o liquidado, como nas outras correções. Assim "mudar a padrão só vale para vendas
  dali em diante" já vale para todo cancelado desde esta entrega. Até a regra da 1e-Q2 subir, a
  taxa lida no ato é a do evento ou a padrão do dia do cancelamento — a mesma da data de venda
  enquanto a padrão não mudar (2,5% hoje, e nenhum evento com taxa própria — seção 3); recado na
  seção 9.
- `reconciliar_comissao_do_cancelado(event, alvo, *, hoje=None, simular=False)`, idempotente,
  invariante **Σ linhas vivas (a_pagar + no_banco + pago) do evento = alvo**. `event_id` é
  **mantido** em todas as linhas. Linha `pago`/`no_banco` nunca é reescrita. `falta = alvo −
  Σ liquidadas (pago + no_banco)` — não "Σ vivas": com a `a_pagar` dentro da soma, a regra
  seguinte cancelaria a linha de 20 de um alvo de 20 (frente de comissão, C1): `falta == 0` → toda `a_pagar` do evento vira `cancelado` (nunca fica `a_pagar` de
  R$ 0,00); `falta ≠ 0` → a `a_pagar` mais antiga recebe a falta e as demais são canceladas; sem
  `a_pagar`, nasce uma linha (positiva ou negativa) com `original_id` apontando para a paga.
  Beneficiário: o ajuste de linha já liquidada usa o `seller_id` de quem recebeu; a linha nova
  sem liquidada usa o `commission_seller_id` **congelado** (emenda 18 do `00-integracao.md` §4 —
  a frente de comissão propunha "linha mais recente em qualquer status, senão o beneficiário do
  evento lido na hora"; no caso sem linha nenhuma isso entregaria a comissão do retido a um
  vendedor trocado depois do cancelamento, e a coluna congelada ficaria sem uso). *(Quarta
  rodada, 1c-Q11 = C — trocar o vendedor do cancelado "passa o retido e a comissão do retido ao
  novo vendedor")* A invariante passa a ser **por beneficiário**: o congelado tem alvo = a
  comissão do retido, e todo outro beneficiário com linha do evento tem alvo **zero**. Trocado o
  vendedor, o congelado passa a ser o novo (abaixo, "O que recongela"); a `a_pagar` do antigo é
  cancelada, o que ele já recebeu (paga ou no banco) fica como foi paga e ganha o ajuste negativo
  no primeiro repasse aberto **dele**, e o novo ganha a linha do alvo no primeiro repasse aberto
  dele — a mesma régua da D14 ("se os R$ 100 cheios já foram pagos, o próximo repasse desconta").
  Sem troca, a conta é a de antes (um beneficiário só). *(Quinta rodada, Q16 = A — "Deve gerar
  um saldo negativo em uma comissão futura desse vendedor.")* É esse o desenho: o antigo devolve
  o que recebeu como linha negativa no primeiro repasse aberto dele (o "saldo negativo numa
  comissão futura"), e o novo recebe a comissão do retido inteira. Vale também para a troca para
  quem não recebe comissão (o antigo devolve, ninguém recebe).
  `audit("payment","commission",…)`
  por linha; nota substituída por prefixo (molde `_com_marca_do_ciclo`, `:732`);
  `with_for_update` só com `simular=False`.
  *(Quinta rodada, Q16 — "é importante ser tudo bem auditado pela tela das comissões")* **O que
  cada linha grava para a tela de Comissões mostrar.** Toda linha que a reconciliação cria ou
  ajusta leva, no próprio `CommissionPayment` (`models.py:965-977`, nenhuma coluna nova): o
  **evento** (`event_id` mantido e `event_title`), o **valor** (`amount`, negativo no saldo a
  devolver), a ligação com a linha paga que ela acerta (`original_id`) e o **motivo** no prefixo
  da nota, em palavras do dono e um por causa — "Cancelamento: comissão do retido",
  "Cancelamento: vendedor trocado — devolve o já recebido", "Cancelamento: vendedor trocado —
  comissão do retido", "Cancelamento: taxa corrigida", "Cancelamento: correção da venda" e "Corte
  de dia: venda diminuiu" — gravado por uma constante só (como `NOTA_CICLO_VALOR_TARDIO`, em
  `app/constants.py`), para a tela do 1e ler sem adivinhar. `tipo_da_linha(cp)` (abaixo) devolve
  o motivo para as duas telas. Mostrar é do 1e (a tela por evento com pago, no banco, a pagar e a
  conta de hoje com o motivo, 1e-Q4 = A); esta entrega garante que nenhuma linha de ajuste nasça
  sem evento, sem motivo ou com o valor somado a outra. *(Recado da 1e, quinta rodada)* A 1e cria
  uma coluna `motivo` (lista fechada) em `CommissionPayment`; como esta entrega sobe antes, o
  motivo vai na nota, por constante, um valor por causa da lista da 1e — e a 1e, ao criar a
  coluna, preenche-a a partir do prefixo (o `/speckit-plan` das duas acerta os nomes). Se a 1e
  subir antes, esta grava direto na coluna. *(Costura de 13/10, quinta rodada — o mesmo mapa nos
  três planos.)* A constante é **a** tabela dos motivos de ajuste de comissão, e cada texto tem o
  código da coluna da 1e (plano 1e, parte 4, "O motivo gravado"): "Cancelamento: comissão do
  retido" → `cancelamento`; os dois de "vendedor trocado" → `troca_de_vendedor`; "Cancelamento:
  taxa corrigida" e "Cancelamento: correção da venda" → `correcao`; "Corte de dia: venda
  diminuiu" → `corte_de_dia`. Entram mais dois: **"Exclusão do evento"** → `exclusao`, que esta
  entrega já põe no estorno da exclusão quando o leva ao primeiro repasse aberto
  (`aplicar_estorno_comissao`, seção 4), e **"Troca de tipo"** → `troca_de_tipo`, que esta entrega
  só declara e a **2b** usa nas linhas da troca de tipo (2b-Q10 = C) — a 2b não cria constante
  própria. Motivo vale para a linha de ajuste positiva ou negativa (a do vendedor novo também).
- **Ciclo da linha nova** = `primeiro_repasse_aberto(seller_id, hoje)`: o ciclo M−1 só se
  `hoje.day ≤ 5` **e** houver linha que abre ciclo do beneficiário nele (o repasse do dia 5
  ainda não saiu); senão M; senão M+1… A data devolvida é `hoje` presa ao intervalo do ciclo. Toda
  linha criada (salvo a EducaManto positiva, logo abaixo) recebe `sale_date = payable_from =` essa
  data — o único arranjo em que a Planilha (ciclo `coalesce`) e a tela de Comissões (`sale_date`) mostram a mesma coisa sem tocar
  `_month_scoped_query`. **Predicado único de "linha que abre ciclo"**: `a_pagar` com
  `amount ≠ 0` e `event_id` preenchido (ou `original_id` nulo) — linha de R$ 0,00 e estorno órfão
  não abrem ciclo; vale em `primeiro_repasse_aberto`, `month_status` e no `continue` do builder
  (C10: item de soma zero com linhas de valor não some mais). `DIA_DO_REPASSE` como constante,
  com comentário nos dois literais 5 existentes (sem refatorar).
- Linha atualizada no lugar **nunca muda de data**: a comissão EducaManto `a_pagar` de evento
  cancelado fica no ciclo em que estava, a data do evento (C6 caiu — zero código; **Q2 = A**,
  06/10: "ficam na data original"). Sem exceção na invariante. *(Conferência de 06/10)* Pela
  mesma resposta, a linha **nova positiva** de comissão EducaManto (o cancelado sem `a_pagar` para
  reduzir — raro) não vai ao primeiro repasse aberto: nasce com `payable_from` = data do evento,
  como a de hoje (`comissoes_ops.py:845-846`), quando essa data ainda não passou — senão o
  responsável receberia antes da data original. O ajuste negativo de uma EducaManto já paga segue
  o primeiro repasse aberto (D14), como o de qualquer vendedor.
- Guarda no topo de `_sync_commission_payment` (`:804`): `if event.is_cancelled: return` — as
  linhas do cancelado passam a ser propriedade exclusiva da reconciliação; o
  `and not event.is_cancelled` do `should_have` (`:822`) sai, com o comentário reescrito. O
  retorno da Loja Virtual continua antes.
- `_pending_reversals_query` (`:333-336`) e a cópia inline de `get_month_summary_by_seller`
  (`:438-443`) ganham `event_id IS NULL`: só o estorno **órfão** (evento apagado, ou legado da
  224) entra pelo resgate do mês corrente; o ajuste desta feature, positivo ou negativo, entra
  pela via normal. Isso também tira o ajuste do "Pagar Mês" de outro mês (`pay_seller_month`,
  `:517-518`, usa a mesma consulta). *(Recado da 1e, quinta rodada)* A 1e cria uma linha de
  **saldo** do vendedor, também sem `event_id` (o resto negativo de um ciclo que passa ao
  seguinte), que este filtro tomaria por estorno órfão. Por isso "estorno órfão" vira **um
  predicado só** (as três consultas o chamam, sem cópia do `event_id IS NULL`), e a 1e acrescenta
  nele a exclusão da linha de saldo quando a criar. `no_banco` entra em `_month_scoped_query` (`:300`), **na
  outra cópia inline de `get_month_summary_by_seller`** (`:423`, a lista de vendedores do mês —
  sem ela o vendedor só com `no_banco` some do resumo) e em `STATUS_LABELS` (`:31-35`);
  `kpis.total_no_banco`. A tela Jinja `comissoes()` (`routes.py:1496-1523`) tem cópia própria
  das duas consultas e **não** recebe nenhum dos dois filtros (fora de escopo, dívida no
  `docs/05`): lá o ajuste negativo aparece no painel de estornos em todo mês.
  `comissao_exibida_do_evento` (`:285-286`) passa a ler o resumo. `tipo_da_linha(cp)` e
  `ciclo_de_pagamento_da_linha(cp)` para as duas telas.
- `aplicar_estorno_comissao` continua sendo o caminho da **exclusão** (`_delete_event`: o botão
  Excluir e o sync que apaga evento vazio), mas deixa de copiar as datas da venda: o estorno de
  comissão paga nasce com `sale_date = payable_from = primeiro_repasse_aberto(seller_id, hoje)`
  (import tardio de `comissoes_ops`), e a linha `no_banco` ganha o mesmo ramo da paga; a docstring
  é reescrita. *(Revisão de negócio, 02/10: a versão anterior deixava a função "como está" e
  registrava "estorno de exclusão no ciclo da venda" como dívida. Isso contrariava em silêncio a
  **D23** — a 224g, "estorno no ciclo certo", é exatamente esta função (fato 3 do plano), e os
  dois estornos que existem, 151 e 211, nasceram de exclusão, não de cancelamento — e a resposta
  de 30/09: evento vazio com comissão paga "apaga como hoje, e o estorno contra o vendedor
  sai". Com as datas copiadas ele não sai de repasse nenhum. Depois da 303 o caso é raro — só
  evento sem venda, comprovante, contrato nem escalado e com comissão paga; **zero** no espelho,
  seção 3 —, e por isso a correção é pequena. O estorno de exclusão continua órfão, sem
  `event_id`: na Planilha cai uma vez, no ciclo certo; na tela de Comissões continua entrando
  pelo resgate do mês corrente da 224c e, nos dias 1 a 5, pode aparecer também no mês anterior —
  limitação que a frente de comissão apontou em C12 e que vai para o `docs/05`. O
  `/speckit-plan` reconfere esse ponto contra o código.)* A exclusão recusa cancelado **no
  núcleo** `_delete_event_flow` (`calendar/routes.py:4214`, ao lado da recusa do marcado):
  `DELETE /api/events/<id>` devolve 409 e a rota Jinja `POST /events/<id>/delete` (`:4337-4365`,
  que não passa por `pode_excluir`) devolve o `flash` — só assim fecha o caminho do estorno órfão
  de evento cancelado. Os estornos órfãos já existentes (151, 211) **não são tocados** (1b-Q3 = A,
  06/10: pago a mais no passado fica para trás).
- *(06/10, Q1 = C — o ajuste em evento **vivo**.)* O corte de um dia (regime `dia`) muda a venda
  do principal, que continua vivo, e "a comissão acompanha": a reconciliação vale também para ele,
  com `alvo` = a comissão do principal com a venda nova (`comissao_cheia_do_evento` depois do
  corte). Dois cuidados que o evento cancelado não tinha: (1) `_comissao_existente`
  (`comissoes_ops.py:776-801`) pega a linha viva **mais recente** do evento, e o ajuste negativo
  do corte é `a_pagar` com `event_id` do principal — a próxima gravação da aba Comercial o
  sobrescreveria com a comissão cheia. O predicado passa a ignorar linha com `original_id`
  preenchido (ajuste e estorno nunca são "a comissão do evento"). (2) Depois do corte, nova
  mudança na venda segue a regra de hoje (`:865`: comissão paga não é alterada) — o ajuste
  do corte não é recalculado. *(Terceira rodada, 13/10 — 1b-Q12 = B, item próprio)* Acertar a
  venda viva que **sobe** depois do repasse (a diferença no próximo repasse; a que desce não
  desconta) é o item **1e**, que sobe logo depois desta entrega — **nada disso entra aqui**: nem o
  marco do deploy, nem a reconciliação ligada às portas da venda viva (aba Comercial, orçamento
  aplicado, BV da 3a, desconto da 3b). Esta entrega só deixa a peça pronta e reaproveitável — a
  reconciliação com o ciclo do primeiro repasse aberto e o ajuste à vista na Planilha e em
  Comissões (seção 9, "1e"); até a 1e subir vale o `:865` de hoje.
- *(Segunda rodada, Q5 = B — a comissão que não é da venda.)* Na passagem da venda (subseção
  "Venda de vários dias"), todas as linhas do antigo 1º dia mudam de `event_id` — é a única vez
  que uma linha paga ou no banco é tocada, e só nesse campo (valor, datas, estado, beneficiário,
  `paid_at` e nota ficam). Mas o dia que vira principal pode ter comissão **própria**, de quando
  era venda avulsa (agrupar só cancela a que estava a pagar, `group_ops.py:24-27`; 1 paga de
  R$ 137,50 no espelho, seção 3). Ela não é da venda que chega: a invariante "Σ linhas vivas do
  evento = alvo" a contaria como liquidada e descontaria R$ 137,50 do vendedor — contra a 1b-Q3
  (pago a mais do passado fica para trás) —, e `_comissao_existente` poderia tomá-la pela comissão
  do evento (vence a de id maior). A passagem marca essas linhas (molde de `_com_marca_do_ciclo`,
  `:732`), e a reconciliação e `_comissao_existente` (que já ignora `original_id`) passam a
  ignorá-las; o `/speckit-plan` escolhe a marca. Nenhuma linha muda de valor.

**Gêmeos Jinja do financeiro (`docs/decisoes/PARADA_REMOCAO_JINJA.md`: nada movido, nada apagado).**

- `_build_commission_items` (`routes.py:904-961`): chave `linhas` (por linha: tipo, evento,
  valor, ciclo) e o `continue` pelo predicado único. `_build_bv_items` (`:870-901`): `amount`
  por `bv_da_planilha`, importada tarde (sem ciclo `calendar ↔ financeiro`). As duas Planilhas
  passam por aqui — é o único ponto comum.
- `_compute_drg(…, cancelamentos: Mapping | None = None)` (`:205`): dentro de um único
  `if cancelamentos and cancelamentos["quantidade"]:` soma `receita_bruta += retido`,
  `impostos += imposto` (o valor gravado; a DRE nunca multiplica alíquota), `cpv += bv`,
  `comissoes += comissao_retido`; chaves novas sempre presentes `retido_cancelamentos` e
  `n_cancelados`; `n_eventos`/`n_normais`/`n_permutas` não mudam. As views passam
  `cancelamentos=` **só** em Realizado e Total; Projetado fica como está (FR-027).
- Módulo novo `app/financeiro/dre_ops.py`: `ROTULO_RETIDO`, `gastos_extras_do_periodo(start, end)`
  (todo aprovado do período **menos** a devolução de evento cancelado — pela categoria + vínculo,
  FR-028) e `tendencia_mensal(today)` (cancelado deixa de contar venda, cachê e evento; o retido
  soma em receita e lucro no mês do `cancelled_at`, só quando ≠ 0, para os meses sem cancelamento
  saírem idênticos). Importa `cancel_ops` no topo; o que precisa de `financeiro/routes.py` entra
  por import tardio.
- Nas duas views: `gastos_extras` e tendência pelas funções comuns; `cancelled_at IS NULL` em
  Recebimentos Previstos; nota a emitir de cancelado com selo (API: `cancelado`, `retido`; Jinja:
  embutido em `event_title`); Top Vendedores com `retido_por_vendedor` nas duas; ticket médio
  Jinja (`:327-330`) passa a dividir a soma de `sale_value` de `eventos_com_venda` (como a API).
  Template `dashboard.html`: **uma linha** "Retido de cancelamentos" abaixo de Receita Bruta,
  condicionada a `drg_total.n_cancelados` (não ao retido: cancelado sem retido mostra R$ 0,00).
  Docstring de `financeiro_read.py:188-189` e comentários reescritos (FR-025).
- Comercial: `vendas_ops.build_kpis(..., cancelados=())` — o retido soma em `total_vendido` e a
  comissão do retido em `comissao_prevista`, no período do cancelamento e no escopo do vendedor
  congelado; `ticket_medio`, `eventos_fechados` e `desconto_concedido` só com venda viva.
  `/admin/desempenho`: cancelado sai da soma do mês do evento; `retido` e `cancelados` por
  vendedor. Ficha da cliente: total vendido com o retido; "Com evento" e "Recorrentes" sem
  cancelado. Performance da Home: ignora cancelado (não tem venda). Jinja `/vendas/`: uma linha de
  filtro. `event_payment_status(..., cancelado=False)` ganha `"cancelado"`.
- *(Completude, 02/10)* **Gêmeo que a lista não citava: a tela Jinja do evento.**
  `comissao_exibida_do_evento` tem dois chamadores — `_compute_kpi` da API
  (`agenda_read.py:401-403`) e a view Jinja `event_detail` (`calendar/routes.py:1585`, a comissão
  em `:1761-1763`). Com `kpi` ausente no cancelado, a API **deixa de chamar** a função para
  cancelado: quem sobra lendo o ramo novo ("passa a ler o resumo") é só a tela Jinja, que
  mostraria a comissão do retido ao lado da grade antiga (venda cheia, devolução como custo). O
  `/speckit-plan` escolhe entre deixar o ramo como está (`0`, e a tela Jinja do cancelado fica
  como dívida no `docs/05`, igual à de Comissões) ou mudar a função — não os dois pela metade. As
  outras views Jinja vivas do financeiro que escrevem (`set_payment_status` `:1095`,
  `bulk_payment_action` `:1326`, `set_commission_status` `:1552`) não ganham regra nova: as duas
  primeiras liquidam pelas funções comuns; a terceira já está na lista de dívidas.

**Gastos Extras (`app/gastos/gastos_ops.py`).**

- `GastoLockedError` → 409 com `fields` e `event_id` nos **seis** endpoints (`create`, `aprovar`,
  `rejeitar`, `PATCH`, `DELETE`, `vincular-evento`), via `devolucao_de_cancelado(expense)`
  (categoria + `event_id` de evento cancelado). Travados: valor, data, categoria, vínculo e
  exclusão — a trava recusa quando o campo chega **diferente** do gravado, não quando chega
  presente; livres: nome, PIX e descrição. Aprovar/rejeitar devolução de cancelado também é
  recusado (somado à recusa do cancelamento com pendente, fecha o caminho).
- `_validate_expense_data(data, *, require_receipt, tipo_atual)`: `cliente` só é aceito quando
  `tipo_atual == "cliente"` (edição de gasto que já é devolução); criar gasto `cliente` ou
  converter um comum → 400 ("Devolução à cliente nasce pelo cancelamento do evento").
  `edit_expense`: gasto `cliente` mantém o tipo mesmo com corpo vazio ou `fornecedor` (o radio do
  bundle antigo), nome/PIX só trocam com valor não vazio, e devolução de cancelado nunca recebe
  `approved_with_edits` (FR-015b). `_expense_dict` ganha `locked?` e `event_cancelled?`.

**Travas no evento cancelado.** ~~`PUT /api/events/<id>/acrescimos` → 409 e~~ *(quarta rodada,
1c-Q11 = C: o `PUT …/acrescimos` abre ao Superadmin no cancelado, por outra função — (f), abaixo)*
`substituir_acrescimos` no-op para cancelado; `PATCH /api/events/<id>/orcamento` (`set_event_orcamento`) → 409;
comprovantes (`api_add_payment`, `api_edit_payment`, `api_delete_payment`,
`agenda_write.py:1610`, `:1641`, `:1666`) → 409 para quem **não** é SUPERADMIN real — na
prática a 409 nova só alcança o `POST` (gate `_can_edit_event()`: Casting, Figurino, Comercial,
Financeiro); corrigir e excluir comprovante **já são só do Superadmin** (`_is_superadmin()`,
403 para os demais, `:1647-1648` e `:1672-1673`). O
SUPERADMIN pode e o endpoint chama `reaplicar_cancelado` na mesma transação (D36); flag nova
`flags.can_edit_pagamentos` calculada no servidor. `DELETE` → 409 em cancelado. ~~O resto da aba
Comercial (venda, taxa, vendedor, nota, parcelas) continua editável — os números do cancelado já
estão congelados e o recorte comercial usa o vendedor congelado.~~ *(Terceira rodada, 13/10 —
1c-Q7 = A, "dados de venda ainda devam poder ser editados, porque podemos alterar valores e
inserir pagamentos de multas, mas de resto melhor não dar para mexer")* O texto riscado deixava o
valor da venda editável **sem efeito** (a tela mudaria e o retido, a comissão e o BV, congelados,
não) — o dono quer que "alterar valores" valha. **Dados de venda do cancelado** passam a ser, e
só eles: (a) comprovantes da cliente, inclusive o da **multa contratual** paga depois
(acrescentar, corrigir, excluir → `reaplicar_cancelado`, D36); (b) a devolução e o imposto
("Alterar devolução", D28/D36); (c) o **valor da venda** e a **taxa de comissão** da aba Comercial
(`PATCH /api/events/<id>/comercial`, `agenda_write.py:1109-1130`) — no cancelado a gravação
chama `reaplicar_cancelado` na mesma transação, que recongela a venda e a comissão cheia com o
valor novo e reconcilia comissão e BV pela proporção do retido (linha paga nunca reescrita; a
diferença cai no primeiro repasse aberto, como em toda correção do cancelado); *(conferência de
13/10)* vale o mesmo para a marca **cortesia/permuta**, que vem no mesmo corpo e entra na
comissão cheia (`should_have`): trocada no cancelado, recongela — sem isso a tela mudaria e o
resultado não, o defeito do texto riscado; (d) o resto da venda, como hoje e sem mexer no
congelado (o imposto do cancelado é o informado, D32) — no mesmo `PATCH …/comercial`, a data da
venda, a forma de pagamento com o número de parcelas e o vencimento, a nota fiscal solicitada, o
valor antes do desconto e o transporte; e, em rotas próprias, o **cronograma de parcelas**
(`PUT …/parcelas`, `agenda_write.py:1505`) e as **notas fiscais** (`POST`/`PATCH`/`DELETE
…/invoices`, `:1366`, `:1401`, `:1439` — é por elas que a "nota a emitir" do retido, que a DRE
mostra com o selo, se resolve), hoje `_can_manage_sale`, no cancelado pela função abaixo. É a
leitura ao pé da letra de "dados de venda": é o nome do quadro "Comercial — dados da venda" da
tela (`ComercialSection.tsx:814`, `:847`), que mostra valor, transporte, forma de pagamento e
parcelas, data da venda, vendedor, taxa, cortesia e nota; (e) a **multa ao elenco** lançada ou
corrigida **depois** do ato (subseção "Cachê pago e multa ao elenco"). ~~Fica travado no
cancelado (409 com o motivo): o **vendedor** — […] —, acréscimos e orçamento […]. Os
**acréscimos** […] e o **reembolso a cobrar da cliente** (feature 136) também são a
**1c-Q11**: até ela responder ficam travados como acima […]~~ *(Quarta rodada, 13/10 — 1c-Q11 =
C, "Pode mexer sim.": o texto da terceira rodada travava o vendedor, os acréscimos e os
reembolsos até a resposta; a resposta os abriu.)* Entram também: (f) o **vendedor** (no mesmo
`PATCH …/comercial`) — trocá-lo passa o retido e a comissão do retido ao novo vendedor; (g) os
**acréscimos** — valor, recebedor e PIX do BV — pelo `PUT …/acrescimos` (`agenda_write.py:1465`),
que no cancelado **não** chama `substituir_acrescimos` (apaga e recria: perderia o id que
`event_cancellation_bvs.acrescimo_id` guarda e o estado do BV pago, `comercial_ops.py:66-117`) e
sim uma função nova, `alterar_acrescimos_do_cancelado` (nome provisório), que casa os itens **por
id** (o `id` entra opcional no corpo) e regrava no lugar; item sem id nasce, acréscimo que some do
corpo e não está pago sai, e **BV já pago não muda** (409 se vier diferente — FR-019, "BV pago
nunca reescrito"); mudar o valor refaz as contas do cancelamento (abaixo); (h) os **reembolsos a
cobrar da cliente** (`POST …/reimbursements`, `…/collect`, `DELETE`, `:1684`, `:1720`, `:1760`)
— lançar, marcar cobrado, excluir; não mexem no congelado (o reembolso fica fora do retido, seção
8). Fica travado no cancelado (409 com o motivo) só o **orçamento** (`PATCH …/orcamento`:
aplicá-lo recriaria acréscimos e a venda de uma vez; o valor e os acréscimos se corrigem direto,
em (c) e (g)) e tudo o que não é venda, pela trava geral da tela que é da **1c** (1c-Q7).

**O que recongela** *(quarta rodada — junta a terceira rodada e a 1c-Q11 = C; tudo por
`reaplicar_cancelado`, na mesma transação, só no regime `venda`; linha paga ou no banco nunca
reescrita, a diferença sempre no primeiro repasse aberto de quem recebe)*:

| Dado corrigido | O que muda no congelado | O que se refaz |
|---|---|---|
| Comprovante (a) | nada (o pago é lido ao vivo) | retido, comissão do retido, BV do retido |
| Devolução (b) | nada (lida ao vivo); imposto, se vier | retido, comissão do retido, BV do retido |
| Valor da venda (c) | `sale_value`; `commission_full` = (venda − BV) × taxa congelada (EducaManto: com os cachês, como no ato) | comissão e BV do retido pela proporção nova |
| Taxa (c) | `commission_rate` = a nova; `commission_full` | comissão do retido (a paga, para mais e para menos — **Q17 = A**) |
| Cortesia/permuta (c) | `commission_full` = 0 marcada, a de volta desmarcada | comissão do retido (paga → desconto) |
| Data da venda, forma de pagamento, parcelas, notas (d) | nada — salvo a data da venda, que relê a taxa pela data nova quando o evento não tem taxa própria (regra da 1e-Q2, abaixo) | a comissão do retido, se a taxa mudou (como a taxa: para mais e para menos, **Q17 = A**) |
| Vendedor (f) | `seller_id` (o recorte comercial e o "retido conta como venda", D33) e, quando ele é quem comissiona, `commission_seller_id`; `commission_full` com o `should_have` do novo (vendedor sem `receives_commission` → 0) e a taxa congelada | a comissão do retido vai ao novo (invariante por beneficiário, `comissoes_ops.py` acima), inteira; o que o antigo já recebeu vira saldo negativo — desconto no primeiro repasse aberto dele, com o evento e o motivo na linha (**Q16 = A**); o retido muda de vendedor no Dashboard Comercial do mês do cancelamento |
| Acréscimo (g) | BV não pago: `original_amount`, `recipient`, `pix` em `event_cancellation_bvs` (e no acréscimo); `commission_full` (a base é venda − BV) com a taxa congelada; acréscimo que não é BV não entra em conta nenhuma | BV do retido pela proporção nova; comissão do retido |
| Reembolso (h) | nada | nada |
| Multa ao elenco (e) | nada | nada (Q10 = A) |

Na comissão **EducaManto** o beneficiário é o responsável, não o vendedor: trocar o vendedor muda
só `seller_id` (o recorte comercial), e a comissão fica com o responsável. *(1e-Q2)* A taxa usada
em todas as linhas é a **congelada** — a padrão das Configurações nunca entra depois do ato. A
data da venda corrigida no cancelado (d) relê a taxa: o plano da 1e (quarta rodada) constrói a
regra da 1e-Q2 como uma **tabela de histórico da taxa padrão**, e `_get_commission_rate` passa a
ler pela data de venda — então, sem taxa própria no evento, `reaplicar_cancelado` relê a taxa
pela data nova (a da tabela, nunca a de hoje) e a congela; com taxa própria, a data não mexe
nela. Antes da regra da 1e subir, a data não mexe na taxa (seção 9, "1e").

**Quem edita** os dados de venda do cancelado: **só o Superadmin** (1c-Q8 = A, "Superadmin
apenas." — a D36). Fica **uma função só** (`pode_editar_venda_do_cancelado`, nome provisório:
SUPERADMIN real) chamada por todas as portas de (a) a (h) ~~, e ela segue a D36 (Superadmin) até a
**1c-Q8** […]. A função recebe **qual** dado se edita — venda (c, d) ou correção de dinheiro (a,
b, e) — […]~~ *(quarta rodada: com a A, a função não precisa mais saber qual dado se edita — sai
o parâmetro que a B e a C da 1c-Q8 pediam)*. Comercial, Financeiro e os outros papéis que passam
no gate de hoje da porta recebem **409 `codigo: "cancelado"`** com o motivo (o molde do
comprovante); os que já não passam seguem com 403. O gêmeo Jinja da
aba Comercial (`_handle_update_comercial`, `calendar/routes.py:811`) recusa o cancelado, como os
três handlers Jinja de comprovante (seção 5): a correção de valor do cancelado vai só pela API,
que recongela.

*(Completude, 02/10 — três portas que a lista acima não fecha.)*

- **Agrupar evento cancelado.** `group_ops.validar_agrupamento` (`app/calendar/group_ops.py:116-139`)
  não olha cancelado, e a busca dos candidatos (`event_ops.search_events`, `:1500`) também não. Com
  dinheiro congelado no cancelado isso passa a doer: como **satélite**, `apply_satellite` (`:96`)
  zera os campos comerciais dele e os comprovantes do cancelado entram no "recebido" do grupo
  (`cobranca_ops.py:420-425` soma os comprovantes de todos os eventos do grupo); como **principal**,
  os satélites vivos perdem a venda para dentro de um evento cancelado. A recusa já está desenhada
  na 1c (seletores, FR-036), que sobe **depois** — a regra de núcleo (uma condição em
  `validar_agrupamento`, que também serve o Jinja `_handle_group_events`, `routes.py:1483`) vem
  para cá; o `blocked_reason` do candidato e o selo ficam na 1c. *(06/10, Q1 = C)* Desagrupar
  dia cancelado passa a ser **recusado** (409): o dia cancelado sozinho continua no grupo de
  propósito — é por ele que a cobrança do grupo segue contando um comprovante anexado ao dia e um
  cancelamento posterior do resto acha a devolução do dia (subseção abaixo) — e já não há o que
  destravar, porque o principal cancela sem desagrupar. Desagrupar dia
  vivo continua livre.
- **Comprovante pelo Jinja.** Os handlers `_handle_add_payment`, `_handle_edit_payment` e
  `_handle_delete_payment` (`calendar/routes.py:997`, `:1032`, `:1058`) estão na lista de dívidas
  ("sem guarda de cancelado"). Como o pago é lido ao vivo, um comprovante lançado por ali num
  cancelado muda o retido **sem** passar por `reaplicar_cancelado`: a comissão fica diferente do
  alvo, calada, e a guarda nova de `_sync_commission_payment` impede que algo a conserte. Premissa:
  recusa de uma linha com `flash` nos três (como a rota Jinja de exclusão), em vez de dívida. O
  `/speckit-plan` confirma.
- **Excluir usuário.** `delete_user` (`app/admin/user_ops.py:417-442`) barra quem tem comissão,
  orçamento, gasto ou venda de evento. As colunas novas `seller_id` e `commission_seller_id` de
  `event_cancellations` apontam para `users`, e o vendedor do evento cancelado **pode ser trocado
  depois** (seção 4): o vendedor congelado deixa de aparecer em qualquer das quatro checagens e a
  exclusão estoura `IntegrityError` (500). Entra o quinto bloqueio ("cancelamentos") para as duas
  colunas; `updated_by_id` nasce `ondelete="SET NULL"`.

**Venda de vários dias (1b-Q1 = C, 06/10).**

- **No principal: "Cancelar todos os dias".** O diálogo lista os dias vivos que o cancelamento
  alcança (data e título) — dia já cancelado não vira linha, só entra no "já devolvido" (regra
  geral da 1c-Q4, seção 9) — e cancela todos os vivos numa confirmação só — sem desagrupar. O núcleo é
  um laço sob um bloqueio só: `with_for_update().populate_existing()` no principal e em cada dia
  vivo, em ordem de id (duas sessões nunca travam cruzado); as validações rodam em **todos** os
  dias antes de gravar qualquer um (cachê pago em qualquer dia → 409 dizendo qual; dia marcado
  pela 303 não é recusado — a recusa de marcado fica só na exclusão); o congelamento é no
  principal, regime `venda`, com o dinheiro da venda
  inteira — **pago = soma dos comprovantes de todos os dias do grupo** (molde
  `cobranca_ops.py:425-426`) e devolvido = devoluções ligadas a qualquer dia do grupo; cada dia
  vivo ganha `cancelled_at`, o motivo, a linha `satelite` com `group_leader_id`, `EventLog` e,
  se estiver marcado pela 303, `desmarcar(…, motivo="cancelado")` antes de `cancelled_at`; os
  ensaios de cada dia saem (abaixo); o aviso vai uma vez por pessoa, não uma por dia; o Google de
  cada dia, depois do commit. Dia já cancelado antes, sozinho, fica como está. A 2a pendura no
  laço o fecho do pedido de cada dia (seção 9). Com outro dia vivo no grupo, o principal tem uma
  segunda saída, "Cancelar só este dia" (1b-Q5 = B, logo abaixo); sem dia vivo além dele, só esta.
- **Num dia que não é o principal: "Cancelar só este dia"** (regime `dia`). O diálogo pede o
  motivo, **o novo valor da venda** — obrigatório, maior que zero e não acima do atual: o sistema
  não sabe quanto vale um dia, porque a venda é uma só, no 1º dia (D5), e a proposta de vários
  dias também não dá preço por dia (3b-Q4 = A, segunda rodada) — quem cancela informa, nesta
  tela. *(Conferência de 06/10)*
  O valor novo é o que a cliente paga no total depois do corte: os dias que ficam **mais** o que
  a Manto retém do dia cancelado — é por ele que "o retido e a comissão acompanham" (opção C da
  Q1); o rótulo do campo diz isso, senão quem digita só o valor dos dias que ficam faz o retido do
  dia sumir de todo relatório (vira crédito da cliente na cobrança da Home). E a devolução (Parte ou
  Nada; "Tudo" não existe no corte de um dia — devolver tudo é cancelar a venda; teto = pago do
  grupo − já devolvido). Na mesma transação: o dia é cancelado (linha `dia` com
  `group_leader_id`, `sale_value_before` e `sale_value_after`); o principal ganha a venda nova,
  com `EventLog`; *(segunda rodada — premissa 36 da 3b)* o valor cheio do principal
  (`sale_value_gross`) acompanha **na mesma proporção** (cheio × venda nova ÷ venda de antes): o
  "desconto concedido" do Dashboard Comercial é cheio − venda (`vendas_ops.py:270-277`), e sem
  isso a devolução de um dia apareceria como desconto dado pela vendedora e o selo "N% de
  desconto" cresceria — com a proporção o percentual fica o mesmo e o desconto em reais não
  cresce; o congelamento do dia guarda também o cheio de antes e de depois; o BV não pago do principal acompanha na mesma proporção (3a-Q1; BV pago fica); a
  comissão do principal vai ao novo alvo pela reconciliação (a pagar, no lugar; paga, ajuste no
  primeiro repasse aberto — seção `comissoes_ops` acima); a devolução nasce ligada ao **dia**
  cancelado — por isso não vira gasto na DRE (FR-028) — e conta no "já devolvido" do grupo. O
  principal continua **vivo**: a DRE o mostra pela venda nova, no mês do evento, como toda venda
  viva (o corte de um dia não é "retido no mês do cancelamento" — a venda não foi cancelada; o
  que a Manto retém do dia vai junto, dentro da venda nova, no mês do evento e não no do
  cancelamento como na D30 — premissa da seção 8). O ensaio e o aviso do dia, como no
  cancelamento inteiro.
- **No principal: "Cancelar só este dia" — passar a venda (1b-Q5 = B, segunda rodada).** Com pelo
  menos um outro dia vivo, cancelar só o 1º dia são duas peças numa transação só, sob o mesmo
  bloqueio do laço (o principal e todos os dias, em ordem de id): **(1) passar a venda** ao
  próximo dia que fica — `group_ops.passar_venda(antigo, novo, *, actor_name, agora)`, sem commit
  — e **(2) cancelar o antigo 1º dia como um dia qualquer** (regime `dia`, bullet acima), contra o
  novo principal. Tudo é validado **antes** da peça 1, como num dia comum — cachê pago no antigo
  1º dia (409 `cache_pago`), devolução pendente ligada a ele, venda nova, Parte/Nada, multa, e o
  dia que recebe a venda ser o mesmo que o diálogo mostrou (`novo_principal_id`; se o grupo mudou
  entre abrir e confirmar, 409 `grupo_mudou`) —: recusa não move nada, e erro no meio desfaz tudo.
  - *Qual dia recebe.* O dia vivo mais cedo do grupo, sem contar o antigo 1º dia (data e hora;
    empate pelo id) — é o "próximo dia que fica" sempre que o principal é o 1º dia, como em todo
    grupo da calculadora (D5); o grupo montado à mão pode ter o principal fora da ordem (3 dos 7
    grupos do espelho, seção 3; a cobrança da 299 já toma o dia vivo mais cedo como a data da
    venda, `cobranca_ops.py:403-410`), e a regra continua a mesma. O diálogo diz qual é antes de
    confirmar.
  - *Muda de dono* (o que é da venda — seção 2 tem o mapa; **mesma linha, mesmo valor, mesma
    data**: só o `event_id` ou o campo muda, nunca apagar e recriar — `substituir_acrescimos` e
    `substituir_parcelas` não servem): os 14 campos comerciais (copiados para o novo principal e
    zerados no antigo por `apply_satellite`, com o `snapshot_comercial` dos dois no histórico —
    o do novo, para o raro satélite com campo preenchido); a previsão da nota e o nome do grupo; as
    clientes que faltam no novo principal (o contratante e as associações; o antigo fica com as
    dele); e, por `event_id`, os comprovantes, as parcelas, as notas, os contratos, o reembolso a
    cobrar, os acréscimos com o BV (o estado do pagamento do BV vai junto), a devolução aprovada
    que já estava ligada ao antigo 1º dia (é dinheiro da venda; a devolução do corte nasce depois,
    no dia cancelado), o formulário de pré-contrato e **todas** as linhas de comissão do antigo 1º
    dia — a pagar, no banco, paga, cancelada e os ajustes. A comissão própria que o novo principal
    já tinha fica marcada fora da conta da venda (seção `comissoes_ops` acima). Cada dia do grupo,
    vivo ou já cancelado, passa a apontar para o novo principal — o antigo 1º dia também: ele fica
    no grupo, como todo dia cancelado. Os campos que passam são **uma constante só** (os 14 de
    `SATELLITE_FIELDS_CLEARED` mais os da venda que agrupar não zera), e as tabelas filhas, uma
    lista só: quem acrescentar campo de venda depois estende a lista, sem reescrever a função — a
    6a vai pôr ali as três colunas de canal do cliente (seção 9).
  - *Fica com o antigo 1º dia* (é do dia, e segue a regra do dia cancelado): elenco (recebe o
    e-mail, e é a lista da multa), ensaios (cancelados junto, como em todo dia cancelado: o antigo
    1º dia cai "como um dia qualquer", Q5, e do show cancelado "O ensaio também é cancelado",
    1c-Q3 — sai do banco e do Google e a equipe de Ensaio recebe o sino; se os dias que ficam
    precisarem de ensaio, ela marca outro, ligado ao novo principal), o "precisa ensaio" (é do
    dia; o do novo principal fica como estava), histórico, observações, logística e
    confirmação, avaliação e o link dela, presente 3D e tag NFC, pedido de figurino e os Gastos
    Extras que não são devolução (custo do dia, que sai do KPI do grupo como em todo dia cortado).
    E — se a 3b escolher a coluna da premissa 28 dela ("qual dia do orçamento é este evento",
    nome provisório `orcamento_dia`) — essa coluna é do dia, **não** da venda: a passagem não a
    copia nem a zera, e ela fica fora da lista acima (o novo principal leva a dele). *(Costura de
    06/10, pedido do plano 2b)* O mesmo vale para as duas colunas que a 2b cria,
    `educamanto_quote_id` e `educamanto_pagina` (a ligação do dia com a página do orçamento
    EducaManto, que não é 1:1): são de cada dia, ficam fora da constante dos campos que passam, e
    a passagem não as copia nem as zera — o antigo 1º dia guarda a dele (2b, seção 4, "Grupo", i).
    *(Costura de 13/10, sexta rodada)* A terceira coluna da 2b, `educamanto_comissao_vendedor`
    (a comissão do vendedor da página), é o contrário: é da **venda** e passa ao novo principal
    com os 14 campos (a 2b estende a constante; seção 9, bullet 2b).
  - *O que muda de lugar sem mudar de valor — e o mês, que a resposta não decide.* "Com os mesmos
    valores e datas" vale para tudo o que tem data própria: data da venda, vencimento das
    parcelas, emissão das notas, datas e ciclo das linhas de comissão (o ciclo da comissão comum
    segue a data da venda, que passa igual), data dos comprovantes. *(Conferência da segunda
    rodada)* ~~Inclusive a data da comissão EducaManto **a pagar**: [...] A passagem marca essa
    linha (molde da marca de ciclo da 299) e o ramo EducaManto do sincronismo passa a manter a data
    marcada [...]~~ *(Sexta rodada — **Q18 = A**, "Passa para o próximo mês mesmo".)* **Menos** a
    data da comissão EducaManto **a pagar**, que segue a **realização** (1e-Q6): a passagem não a
    marca, e o sincronismo de hoje — que reescreve o `payable_from` dela com a data do evento a cada
    abertura de Comissões e da Planilha (`comissoes_ops.py:845-846`, `:858`) — a leva à data do novo
    1º dia (no mesmo mês, outro dia; noutro mês, o repasse seguinte). Sem marca, sem código novo no
    ramo EducaManto; se o novo principal for remarcado depois, a data o acompanha, como hoje. A
    comissão comum segue a data de venda, como abaixo. A linha do **vendedor** no EducaManto (o
    acréscimo, 1e-Q7 = B), que a 2b vai criar com a data do evento, segue a mesma regra. Duas coisas não têm data própria —
    seguem a data do **evento que guarda a venda**: a DRE, por competência, põe no mês do
    principal a receita, o imposto da nota, o BV, o cachê de **todos** os dias do grupo
    (`_group_cost`) e a comissão (`_compute_drg`, `financeiro/routes.py:213-227`; o filtro de
    período é a data do evento, `:269-285`); e a Planilha lista o BV pela data do evento
    (`:1042-1052`). Se o novo 1º dia cai noutro mês, as duas vão junto para o mês dele. *(Terceira
    rodada, 1b-Q13 parcial)* O dono decidiu a comissão — "A data importante para a comissão segue
    sendo a data de venda, não a data de realização do evento": a data de venda passa igual, o
    vendedor recebe no mesmo repasse; a EducaManto a pagar ~~guarda a data dela (a marca acima)~~
    ~~segue a **Q18** (acima: com a A, vai à data do novo 1º dia)~~ vai à data do novo 1º dia
    (**Q18 = A**, sexta rodada).
    O mês da **receita** na DRE (e o do BV na Planilha) é a **Q15**, respondida na quarta rodada:
    **A** — "DRE do mês novo." —, o mês do novo 1º dia, que é a regra de competência de hoje e o
    desenho acima (nenhuma data nova guardada na venda; as duas DREs e a Planilha do BV não
    mudam). As duas réguas convivem: comissão pela data de venda (quando se paga), DRE pela data
    do evento (em que mês o resultado aparece). No espelho, nenhum dos 7 grupos cruza a virada do mês
    (seção 3). O título da linha a pagar segue o novo principal no próximo sync (`:856`); linha
    paga não muda nada além do `event_id`.
  - *Histórico.* Um `EventLog` em cada um dos dois dias diz o que passou (contagem e soma por tipo,
    e o retrato dos campos) e `audit("payment","commission",…)` por linha de comissão movida.
  - *Ponto de extensão (a 2a).* O mesmo ponto por dia do laço, onde a 2a pendura o fecho do
    pedido, roda também aqui, para o antigo 1º dia, **depois** da passagem e na mesma transação,
    e recebe o alcance (`"so_este_dia"`) e o dia que passou a guardar a venda (o novo principal) —
    é o que a 2a grava no pedido e diz a quem pediu ("caiu o dia DD/MM; a venda passou para
    DD/MM"). No "Cancelar todos os dias" ele recebe `"todos"` e nenhum dia novo.
  - *Prova.* "Soma antes = soma depois", por conexão separada e linha a linha (cenários 42 a 42e,
    seção 6). Sem chamada ao Google na passagem: só a remoção do antigo 1º dia e dos ensaios dele,
    depois do commit, como em todo dia cortado.
- **Quem soma o grupo deixa de contar o custo do dia cancelado**: o KPI do evento
  (`agenda_read.py:355-363`, por `group_events`) e `_group_cost` (`comissoes_ops.py:615-620`,
  base da comissão EducaManto) ignoram dia cancelado — fecha a dívida que a seção 8 deixava
  ("cachê de satélite cancelado em `_group_cost`"), sem caso hoje (zero cancelados, seção 3). A
  cobrança da Home continua somando o comprovante do dia cancelado (é dinheiro recebido) e tira o
  dia cancelado só da data do grupo (`cobranca_ops.py:428`). Mas ela parte de "a devolução, se
  houve, é gasto" (docstring, `cobranca_ops.py:3-6`), e o corte de um dia tira a devolução dos
  gastos: o recebido da venda passa a descontar as devoluções ligadas aos dias do grupo — senão,
  depois de um corte com devolução, a Home cobraria a menos (venda 2.000, pago 1.500, devolvido
  300 → a receber 800, não 500).
- **Fica para a 3b** só respeitar isto na parte dos dias: os dias que ela cria são satélites
  comuns e nada aqui depende da calculadora; o cenário 27 da 3b ("recusado com 'Desagrupe…'")
  deixa de valer e passa a ler o cancelamento daqui. *(Segunda rodada)* Com a Q5 = B, o vínculo
  do orçamento também passa ao novo principal — a lista "Dias deste orçamento" da 3b vai junto —,
  e quem guardar o id do principal fora do grupo precisa relê-lo do grupo (seção 9).

**Ensaio do show cancelado e aviso (1c-Q3 = C, 06/10).**

- Todo ensaio vivo do evento cancelado (de cada dia, no grupo) é cancelado no mesmo ato, como
  fazem o botão "Cancelar ensaio" e a troca de tipo da 239: sai do banco e do Google. *(Costura
  de 13/10, sexta rodada)* Quando a 2b subir (noite 7) com o ensaio que serve a mais de um evento
  (2b-Q7 = B), "todo ensaio vivo do evento" passa a ser "todo ensaio que serve **só** a ele"
  (`ensaios_so_deste`, da 2b); o compartilhado segue a **2b-Q14** (seção 9, bullet 2b).
  *(Costura da sétima rodada, 13/10)* A 2b-Q14 saiu **A** e a 2b-Q15 **B**: para **todo** tipo
  de evento (SHOW incluído), o ensaio que serve também a outro evento vivo só perde a ligação com
  o cancelado e cai quando cai o último; se o cancelado era a origem, a origem e o título do
  ensaio passam ao próximo evento vivo; e o sino `evento.cancelado` à equipe de Ensaio sai também
  quando o ensaio só perdeu o evento ("o ensaio de DD/MM continua para <evento>"). Esta entrega
  constrói a regra de hoje — "todo ensaio vivo do cancelado" —, que é **exata** até a noite 7
  (sem a tabela de ligação nenhum ensaio serve a dois eventos); a 2b troca a chamada, a passagem
  da origem e a condição do sino, e roda de novo os cenários 11, 16c e 44 daqui.
  `delete_ensaio` comita e chama o Google antes de apagar (`event_ops.py:1698-1718`), então não
  serve dentro da transação do cancelamento: a parte de banco (`_clear_event_side_tables` +
  `delete`) vira uma função sem commit, que `delete_ensaio` passa a chamar (o botão e
  `_sair_de_show` não mudam de comportamento); o Google de cada ensaio vai **depois do commit**,
  junto com o do show, com a mesma trava `CALENDAR_SUPPRESS_EVENT_WRITES` (Princípio XIV) e o
  mesmo `aviso` quando falha. O histórico do show registra data, hora e local de cada ensaio
  cancelado. *(Segunda rodada)* No corte só do 1º dia também: o ensaio do antigo 1º dia cai com
  ele, como em todo dia cancelado (Q5: "como um dia qualquer"; 1c-Q3), e não passa ao novo
  principal — sem exceção, sem escolha no diálogo (a Q14 que perguntava isso saiu na conferência).
  *(Costura da sétima rodada)* Até a noite 7. Com a 2b: no **musical** de vários dias o ensaio
  de qualquer dia vale para todos os dias do grupo (2b-Q16 = A), então cancelar só alguns dias —
  inclusive só o 1º — não derruba o ensaio: se o dia cortado era a origem, ela passa ao novo
  principal, e o ensaio só cai com o último dia vivo; no **SHOW** de vários dias (dias da 3b) a
  leitura do grupo é a **2b-Q19**, aberta na 2b (recomendada B: cada dia tem o seu ensaio, e só o
  ensaio que a equipe ligou a outro dia continua para ele). *(Costura da oitava rodada, 13/10.)* A
  2b-Q19 saiu com regra nova — "Se tem apenas um ensaio para os 5 dias, significa que é apenas 1.
  Agora se vários forem marcados e associados, significa que são diferentes ensaios" —, lida pela
  2b para **todo grupo de vários dias** (o musical **e** o SHOW da 3b). Continua valendo **até a
  noite 7** o que esta entrega constrói (cada ensaio é do dia em que foi marcado; "todo ensaio vivo
  do dia cancelado" cai). A partir da 2b, cancelar só alguns dias de um grupo de vários dias,
  inclusive só o 1º: (a) o ensaio **único** do grupo e os de "todos os dias" continuam para os dias
  que ficam — se o dia cortado era a origem, a origem e o título passam ao dia vivo mais cedo (no
  corte só do 1º dia, ao novo principal); (b) o de "só estes dias" perde o dia cortado e **cai**
  quando era o último dia escolhido (2b-Q14 = A); (c) cancelar todos os dias derruba todos; (d)
  quando o corte deixa o grupo com um ensaio só, ele passa a valer para todos os dias que ficam. O
  sino diz o que caiu e para quais dias o que continua vale. ~~Se marcar um ensaio num dia já o
  associa àquele dia é a **2b-Q21**, aberta na 2b (recomendada C: a tela pergunta ao marcar o
  segundo).~~ _(Nona rodada, 14/10: a **2b-Q21** saiu **C** — o primeiro ensaio do grupo vale para
  todos os dias sem pergunta; ao marcar outro, a tela pergunta "Vale para: todos os dias do grupo /
  só estes dias" e não salva sem a escolha; é isso que separa o (a) do (b).)_ Nada muda no código desta entrega: a regra vem dentro de `ensaios_so_deste`, da 2b.
- Aviso: quem marcou o ensaio não está gravado em lugar nenhum (seção 2) — "a pessoa responsável
  por marcar o ensaio" é lida como a **equipe de Ensaio** (papel ENSAIO: os mesmos que recebem o
  alerta "precisa de ensaio", `event_ops.py:78-81`; premissa, seção 8); os artistas são os
  escalados no show (o ensaio não tem escalação própria). **Decidido na 1b-Q11 = B** (segunda
  rodada): (a) em **todo** cancelamento — venda inteira, um dia, o 1º dia que passa a venda, com
  ou sem ensaio — cada artista escalado nos dias cancelados recebe o `send_removal_email` que já
  existe ("Sua participação neste evento foi cancelada", `email_service.py:341-370`; sem modelo
  novo, sem link), por `send_async`, depois do commit, uma vez por pessoa mesmo escalada em vários
  dias; não recebe quem recusou o convite nem a vaga de presença do técnico de som (molde do
  casting, `casting_ops.py:150-161`); (b) a equipe de Ensaio recebe o sino — `kind` novo
  `evento.cancelado` no catálogo da 272, na mesma transação (regime A de `notificacoes_ops`) —
  **só quando** algum dia cancelado tinha ensaio marcado, uma notificação por pessoa com os
  ensaios cancelados; sem ensaio, ninguém da equipe é avisado. O sistema **não** passa a gravar
  quem marcou o ensaio (a opção D não foi escolhida). E-mail fora da produção é calado pela trava
  que já existe, `_suppress_mail` (`config.py:100-118`, Princípio XIV — nada novo a travar); o
  verify espera as threads e conta zero envios.
- *(Quarta rodada, 1c-Q10 — "Quando cancelado, pede para o casting excluir e avisar por WhatsApp
  para a pessoa que o evento foi cancelado.")* **O pedido ao Casting.** Em todo cancelamento com
  elenco escalado (venda inteira, um dia, o 1º dia que passa a venda), a equipe de Casting
  (usuários ativos com o papel CASTING, hoje 2) recebe o sino — `kind` novo, nome provisório
  `evento.cancelado_escala`, no catálogo da 272 (`DESTINATARIOS_POR_KIND`,
  `notificacoes_ops.py:62-71`, para CASTING, no molde do `convite.recusado`, que já vai ao
  Casting), na mesma transação (regime A), **uma notificação por dia cancelado com escalados**
  (acertado com o plano da 1c), `urgent` quando o evento é em 7 dias ou menos (a janela que o
  catálogo já usa, `ANTECEDENCIA_URGENTE_DIAS`), com o link para o evento cancelado na aba de
  produção (`?aba=producao`, onde está a escala) e o texto "Evento cancelado: tire os N artistas
  da escala e avise cada um pelo WhatsApp" (os nomes vêm da lista do ato). O sistema
  não manda WhatsApp: quem avisa é o Casting, à mão (D24). Tirar da escala no cancelado **continua
  possível** e é do Casting — a trava geral da 1c deixa essa porta livre (1c-Q10). Sem elenco
  escalado, nenhum sino ao Casting. É desta entrega porque o aviso nasce no ato do cancelamento,
  como o da equipe de Ensaio (a 1c não cria aviso; ~1 tarefa).
- *(Quinta rodada, **1c-Q12 = A** — "Se ele já recebeu o e-mail automático de cancelamento, não
  precisa do e-mail 'sua participação foi cancelada'.")* **O e-mail do ato e o da remoção.** O
  e-mail automático da 1b-Q11 = B (acima, item a) é o `send_removal_email` — o **mesmo** que o
  casting dispara ao tirar alguém da vaga (`casting_ops.py:150-161`) —, e o artista receberia o
  mesmo e-mail duas vezes, além do WhatsApp. Fica assim: o e-mail do ato **continua** (item a), e
  sobe com esta entrega, junto dele, a condição "evento cancelado não manda o e-mail de remoção"
  em `casting_ops.assign_role` — o `if` de `:153-161` ganha `and not event.is_cancelled` (o resto
  da remoção, vaga vazia e convite limpo, segue como hoje; ~1 tarefa). O artista recebe um
  e-mail (o do ato) e o WhatsApp do Casting. O cenário 44 conta um e-mail por pessoa no ato; o
  45c, zero na remoção.

**Cachê pago e multa ao elenco (1b-Q4 = B, 06/10).**

- **Recusa**: evento com cachê já pago ao elenco não cancela (`cache_pago_do_evento`, acima) —
  409 `cache_pago` para todo papel, inclusive no marcado pela 303, que fica só com "Devolver ao
  Google". O impacto manda `cache_pago?` e o diálogo mostra o motivo e aponta a Devolução em
  Gastos Extras, sem botão de cancelar.
- **Multa ao elenco** (1b-Q8, Q9 e Q10 = A, segunda rodada): no diálogo, um bloco "Multa ao
  elenco" com uma linha por artista escalado nos dias que o cancelamento alcança — os mesmos que
  recebem o e-mail (*quarta rodada*: os da lista do ato, que o Casting é chamado a avisar) (vaga,
  nome, o cachê da vaga ao lado **só como referência**, campo vazio = sem
  multa); quem cancela (o Superadmin) informa artista por artista. **Sem prazo** no sistema: o
  bloco aparece em todo cancelamento com elenco escalado, com "faltavam N dias para o evento" ao
  lado (o servidor conta no fuso de São Paulo e manda no impacto — `faltam_dias`, por dia no
  grupo; evento passado mostra "o evento foi há N dias"). Cada
  valor informado vira um **Gasto Extra** por artista, aprovado e a pagar, ligado ao evento
  cancelado, categoria nova "Multa de cancelamento" (texto; sem migration), tipo fornecedor com
  nome e PIX do cadastro do talento (`Talent.pix_key`), data = a do cancelamento. Entra sozinho na
  Planilha do mês do cancelamento (como todo Gasto Extra aprovado, pelo PIX do artista) e na DRE
  como gasto extra do mesmo mês — o mês do retido (D30) — e não é travado como a devolução:
  corrige-se em Gastos Extras como qualquer gasto. ~~Esquecida no ato: Gasto Extra à mão, como hoje
  (caso 1246).~~ *(Terceira rodada, 1c-Q7 = A — "inserir pagamentos de multas" depois de
  cancelado)* Esquecida no ato, ou de um artista a mais: a **tela do cancelado** tem "Lançar multa
  ao elenco", que abre o mesmo bloco (os mesmos artistas, o cachê ao lado como referência, campo
  vazio) e grava pela **mesma função** do cancelamento (`lancar_multas_do_cancelado`, nome
  provisório, extraída do `POST …/cancelar`), com a data do lançamento — o Gasto Extra cai na
  Planilha e na DRE do mês em que foi lançado, como todo gasto. O caminho "Gasto Extra à mão" de
  antes deixa de servir: com a 1c o seletor de evento de Gastos Extras não oferece mais o
  cancelado (1c-Q2), e um gasto novo não teria como se ligar a ele. Gate = o dos dados de venda do
  cancelado (seção acima, Travas). ~~*(Conferência de 13/10 — condicional à **1c-Q10** […])*
  A lista de artistas do "Lançar multa ao elenco" é a da escala do evento. […]~~ *(Quarta rodada,
  1c-Q10 — o Casting tira os escalados da escala depois do cancelamento, a pedido do próprio
  ato)* A lista do "Lançar multa ao elenco" é a de **quem estava escalado no ato**, guardada em
  `event_cancellation_elenco` (Modelo, acima), **não** a escala de hoje — que o Casting vai
  esvaziar. O `POST …/multas` identifica o artista pela linha dessa lista (`elenco_id`, nome
  provisório), aceita quem já saiu da vaga e recusa quem não estava nela (400
  `fields.multa_<elenco_id>`); o nome e o PIX vêm do cadastro do talento, como no ato. No ato a
  multa continua pela vaga (`role_id`, que ainda tem o artista), e a linha da lista nasce na
  mesma transação. **A multa não mexe em comissão nem BV** (Q10 = A): os dois seguem a proporção do
  retido; ela é só custo na DRE e pagamento na Planilha — na comissão EducaManto o cachê de todo o
  elenco escalado já está fora da comissão cheia congelada, e descontar a multa de novo cobraria
  duas vezes. Sem sugestão automática de valor (nem cachê inteiro, nem percentual).

### Contratos (tudo novo em payload existente nasce opcional no TypeScript)

| Endpoint | Mudança | RBAC |
|---|---|---|
| `POST /api/events/<id>/cancelar` (alterado) | Corpo `{motivo, devolucao: {modo: "tudo"\|"parte"\|"nada", valor?, nome?, pix?, observacao?}, imposto_retido?, venda_nova?, multas?: [{role_id, valor}], bvs?: [{acrescimo_id, recebedor, pix}]}` — *06/10*: sai `bv_negociado` (1b-Q2: o BV é a proporção do retido); `bvs` só completa recebedor e PIX do BV a pagar que não os tem (regra nova da 3a; conferência de 06/10); `venda_nova` só no corte de um dia (regime `dia`, onde "tudo" não é aceito); `multas` é a multa ao elenco, artista por artista, sem sugestão nem prazo (Q8–Q10 = A); *segunda rodada, Q5 = B*: `alcance?: "todos"\|"so_este_dia"` — obrigatório no principal com outro dia vivo (`"todos"` cancela todos os dias vivos; `"so_este_dia"` passa a venda e corta o antigo 1º dia, com `venda_nova` e `novo_principal_id`, o dia que o diálogo mostrou; os ensaios do antigo 1º dia caem com ele, sem campo no corpo); fora do principal, ausente. Resposta `{ok, resumo, dias_cancelados?, ensaios_cancelados?, avisados?, venda_passou_para?}` (*quarta rodada, 1c-Q10*: `avisados?` conta também o sino ao Casting; o ato grava a lista do elenco, `event_cancellation_elenco`). 400 com `fields.<campo>` (`motivo`, `devolucao_modo`, `devolucao_valor`, `devolucao_nome`, `devolucao_pix`, `imposto_retido`, `venda_nova`, `alcance`, `multa_<role_id>`, `bv_pix_<acrescimo_id>`); 409 para já cancelado, devolução pendente, "Tudo" divergente (extra `max_devolucao`), concorrência, **cachê pago** (`codigo: "cache_pago"`, extra `dias` no grupo), **ensaio** (`codigo: "ensaio"`) e **grupo mudou** (`codigo: "grupo_mudou"`: o `novo_principal_id` não é mais o dia vivo mais cedo). A 409 de "líder de grupo" **sai** (Q1 = C). Marcado: sem Google, sem `aviso` do Google, marca some (o aviso ao elenco e à equipe vale como em todo cancelamento). | `_can_delete()` (SUPERADMIN real) depois do 404; outros 403 |
| `GET /api/events/<id>/impacto-exclusao` (alterado) | Chaves novas `regime`, `sumiu_do_google`, `ja_devolvido`, `max_devolucao`, `com_nota`, `imposto_aliquota`, `bvs[]` (com o BV cheio, o recebedor, se já foi pago, se falta recebedor ou PIX e — na prévia — o proporcional), `comissao {beneficiario, cheia, paga, a_pagar}`; *06/10*: `grupo? {principal_id, dias: [{id, data, titulo, cancelado, cache_pago, faltam_dias}], proximo_principal?: {id, data, titulo}}` (*segunda rodada*: `proximo_principal` só no principal com outro dia vivo — é o dia que recebe a venda no "só este dia"), `ensaios? [{id, data, local}]`, `elenco[]` ganha `role_id` e `talent_pix_informado` (para o bloco da multa; o PIX em si só com `show_financeiro`; sem quem recusou o convite), `faltam_dias?` (dias até o evento, contados pelo servidor no fuso de São Paulo — Q9 = A); `devolucao_sugerida` fica **um ciclo**. Com `?devolucao=<decimal>` (e `&venda_nova=` no corte de um dia) responde só `{efeito: {devolucao, retido, comissao_cheia, comissao_retido, bv_retido, ja_liquidada, ajuste, ciclo, repasse_em, imposto_referencia}}`; inválido → 400 `fields.devolucao` / `fields.venda_nova`. | `_can_delete()` |
| `PATCH /api/events/<id>/devolucao` (novo) | `{devolucao_total, nome?, pix?, observacao?, imposto_retido?}` → `{ok, resumo}` — *06/10*: sai `bv_negociado` (o BV é sempre a proporção do retido, 1b-Q2). 404; 403; 409 não cancelado, regime sem retido, total abaixo do já pago/no banco; 400 `devolucao_total`, `devolucao_nome`, `devolucao_pix`, `imposto_retido`. Linha nova no `docs/01` §4.3 e comentário `RBAC:` no endpoint. | `_can_delete()` (SUPERADMIN real) — *13/10*: por `pode_editar_venda_do_cancelado`, que dá o mesmo (D36; *quarta rodada*: 1c-Q8 = A, só o Superadmin) |
| *(13/10, 1c-Q7)* `POST /api/events/<id>/multas` (novo) | ~~`{multas: [{role_id, valor}]}`~~ *(quarta rodada, 1c-Q10)* `{multas: [{elenco_id, valor}]}` — o artista pela linha da lista do ato, aceito mesmo já fora da vaga → `{ok, resumo, gastos: [id]}`; só em evento cancelado (409 no vivo); mesma validação e mesma função do `multas` do `POST …/cancelar` (400 `fields.multa_<elenco_id>`; artista que não estava na lista → 400). Linha nova no `docs/01` §4.3 e comentário `RBAC:` no endpoint. | `pode_editar_venda_do_cancelado` (só o Superadmin, 1c-Q8 = A) |
| *(13/10, 1c-Q7)* `PATCH /api/events/<id>/comercial` (alterado) | No cancelado: valor da venda, taxa e — *conferência de 13/10* — a marca cortesia/permuta aceitos e recongelados por `reaplicar_cancelado` na mesma transação (resposta com o `resumo` novo); ~~vendedor diferente do gravado → 409 com o motivo (até a **1c-Q11** […])~~ *quarta rodada, 1c-Q11 = C*: vendedor trocado aceito e recongelado (o retido e a comissão do retido passam ao novo, inteira — seção 4, "O que recongela"; o que o antigo já recebeu vira desconto no repasse dele, Q16 = A); taxa e data da venda refazem a comissão do retido para mais e para menos, também a já paga (Q17 = A); os outros campos do corpo como hoje (não mexem no congelado). Vivo: inalterado. Quem não é Superadmin e passa no gate de hoje → 409 `codigo: "cancelado"`. | no cancelado, `pode_editar_venda_do_cancelado` (só o Superadmin); no vivo, `_can_create_event()` como hoje |
| *(quarta rodada, 1c-Q11 = C)* `PUT /api/events/<id>/acrescimos` (alterado) | No cancelado: `alterar_acrescimos_do_cancelado` no lugar de `substituir_acrescimos` — itens com `id?` (novo, opcional) casados por id e regravados no lugar; sem id, nasce; ausente e não pago, sai; BV pago diferente do gravado → 409; valor do BV recongela por `reaplicar_cancelado` (resposta com o `resumo`); recebedor e PIX gravados no acréscimo e em `event_cancellation_bvs`. `_serialize_acrescimos` (`agenda_read.py:531-546`) já manda o `id`; o PIX do BV, que hoje não vai, entra só para quem passa na função. Vivo: inalterado. | no cancelado, `pode_editar_venda_do_cancelado`; no vivo, `_can_manage_sale()` como hoje |
| *(quarta rodada, 1c-Q11 = C)* Reembolsos `POST /api/events/<id>/reimbursements`, `POST /api/reimbursements/<id>/collect`, `DELETE /api/reimbursements/<id>` (alterados) | No cancelado: aceitos para quem passa na função, sem mexer no congelado; os demais → 409 `codigo: "cancelado"`. Vivo: inalterado. | no cancelado, `pode_editar_venda_do_cancelado`; no vivo, o gate de hoje |
| *(conferência de 13/10, 1c-Q7)* `PUT /api/events/<id>/parcelas`; notas `POST\|PATCH\|DELETE /api/events/<id>/invoices[/<id>]` (alterados) | No cancelado: aceitos para quem passa na função (cronograma e notas são dados de venda; a nota do retido "a emitir" se resolve por aqui), sem mexer no congelado; quem não passa → 409 `codigo: "cancelado"` com o motivo (o molde da 409 do comprovante). Vivo: inalterado. | no cancelado, `pode_editar_venda_do_cancelado`; no vivo, `_can_manage_sale()` como hoje |
| `DELETE /api/events/<id>` | 409 também para cancelado. | inalterado |
| `GET /api/events/<id>` | `event.cancelamento?` = resumo serializado (só com `show_comercial`; comissão, BV, imposto e PIX só com `show_financeiro`); `kpi` ausente em cancelado (hoje `_compute_kpi`, `agenda_read.py:352-421`, conta a devolução como custo e o BV cheio); `flags.can_edit_pagamentos?` (*revisão de 13/10*: e `flags.can_edit_venda_cancelado?`, de `pode_editar_venda_do_cancelado` — só o Superadmin, 1c-Q8 = A — que a tela e a trava da 1c leem). *Quarta rodada*: `cancelamento.taxa?` (a congelada, só com `show_financeiro`) e `cancelamento.elenco?` — a lista do ato (`elenco_id`, artista, vaga, cachê de referência, se ainda está na vaga, multa já lançada), só quando `flags.can_edit_venda_cancelado` (é o que o "Lançar multa ao elenco" lista). | inalterado |
| `GET /api/events/cancelamentos` | Cada cancelado ganha `resumo` (estado da devolução inclusive `no_banco`); `devolucao` legado fica um ciclo; PIX só com `show_financeiro`. **Gate ganha FINANCEIRO** (leitura; ações seguem só SUPERADMIN) — o backend da página é desta entrega, os filtros e a tela são da 1c. | SUPERADMIN ou FINANCEIRO; outros 403 |
| ~~`PUT /api/events/<id>/acrescimos`;~~ comprovantes `POST\|PATCH\|DELETE`; `PATCH /api/events/<id>/orcamento` | 409 em cancelado (comprovante: 409 só para não-SUPERADMIN — *13/10*: para quem não passa em `pode_editar_venda_do_cancelado`; ~~acréscimos e~~ orçamento segue 409 para todos — *quarta rodada*: os acréscimos abriram ao Superadmin, linha própria acima). | ver acima |
| Gastos `POST`, `PATCH`, `DELETE`, aprovar, rejeitar, vincular-evento | `GastoLockedError` → 409 com `fields` e `event_id`; tipo `cliente` preservado; criar `cliente` → 400. `_expense_dict.locked?`, `event_cancelled?`. | inalterado |
| `GET /api/financeiro/comissoes` | `status` pode ser `no_banco`; por linha `tipo?` (`comissao` \| `ajuste` \| `estorno`), `original_id?`, `evento_cancelado?`, `ciclo?`; `kpis.total_no_banco?` (`total_month == total_paid + total_no_banco + total_pending`). | inalterado |
| `GET /api/financeiro/pagamentos` | Item de comissão ganha `commission_lines?`; item de BV pelo valor de `bv_da_planilha`. | inalterado |
| `GET /api/financeiro/dashboard` | `dre.{realizado,projetado,total}.retido_cancelamentos?`, `n_cancelados?`; `paineis.cancelamentos?` (sempre enviado, `quantidade: 0` sem cancelado — é o dado do card da 1c); barra "Retido de cancelamentos" em `receita_por_tipo`; `monthly_trend[].retido?`; nota a emitir com `cancelado?`, `retido?`; Top Vendedores com o retido. | inalterado (FINANCEIRO, SUPERADMIN) |
| `GET /api/vendas/pipeline` | `kpis.retido_cancelamentos?`; `total_vendido` e `comissao_prevista` incluem o retido. | inalterado |
| `GET /api/admin/desempenho` | Filtra cancelado; `vendas[].retido?`, `cancelados?`; `totals.retido?`. | inalterado |
| `GET /api/clientes/<id>`, `/api/clientes/`, `/metricas` | Total com o retido; contagens sem cancelado. | inalterado |
| `GET /api/dashboard` | Performance ignora cancelado. | inalterado |
| *(completude, 02/10)* `POST /api/events/<id>/grupo` | Participante cancelado (principal ou satélite) → 409 com a frase de `validar_agrupamento`. O `blocked_reason` em `…/grupo/candidatos` é da 1c. *(06/10)* Desagrupar dia cancelado (`DELETE /api/events/<id>/grupo`, `agenda_write.py:2292`, e o Jinja pelo mesmo `group_ops.desagrupar`) → 409 também (seção 4, Travas). | inalterado (`_can_group`) |
| *(completude, 02/10)* `GET /api/events/<id>/impacto-exclusao` | Mais uma chave opcional: `comprovantes_sem_valor?` (quantos comprovantes do evento não têm valor). E `cache_pago?` (total de cachê já pago ao elenco) — *06/10, Q4 = B*: é o que o diálogo usa para recusar e explicar antes do envio. | `_can_delete()` |
| *(06/10)* `GET /api/notificacoes` (inalterado) | Kind novo `evento.cancelado` no catálogo (texto pronto, link para o evento), para a equipe de Ensaio, só quando havia ensaio (Q11 = B). *Quarta rodada, 1c-Q10*: e o kind `evento.cancelado_escala` (nome provisório), para o Casting, quando havia elenco escalado — o pedido de tirar da escala e avisar pelo WhatsApp. Nenhum endpoint novo. | inalterado |
| *(completude, 02/10)* `DELETE /api/admin/users/<id>` (o endpoint de `delete_user`) | Bloqueio novo "cancelamentos" na lista de `UserDeletionBlockedError`; status e formato inalterados. | inalterado |

### Frontend interno

- **`ExcluirEventoDialog.tsx`** (D10 da frente `cancelar-dados` da pesquisa, emendada — não é a
  D10 do dono): três opções sem nenhuma marcada (Tudo / Parte /
  Nada) com "A cliente pagou R$ X" ao lado; campo de valor só em Parte, "Tudo" mostra o valor em
  leitura, nome e PIX só em Tudo/Parte; blocos "BV do parceiro" (*06/10, 1b-Q2*: sem campo de
  valor — mostra, por BV, o cheio, o proporcional ao retido lido da prévia e "já pago" quando for
  o caso; *conferência de 06/10, regra nova da 3a*: quando o BV a pagar não tem recebedor ou PIX
  no evento, os dois campos aparecem, obrigatórios, com o aviso de que é o PIX que vai à Planilha),
  "Imposto sobre o retido" (só com nota, vazio, 16% do retido ao
  lado como referência) e "Efeito na comissão" (lido do servidor); botão Cancelar desabilitado
  até tudo estar informado; erros do servidor no campo certo; venda virtual
  mostra só o motivo; com pago zero, só "Nada" fica habilitado (a escolha continua obrigatória,
  D27). *(06/10)* No **principal de grupo**, a lista dos dias vivos e "Cancelar todos os dias" (o
  aviso vermelho de "desagrupe antes", `:174-190`, e o `disabled` do `:283` saem; dia já cancelado
  não vira linha — 1c-Q4); *(segunda rodada, Q5 = B)* com outro dia vivo, o principal oferece
  também **"Cancelar só este dia"**, que diz antes de confirmar para onde vai a venda ("A venda,
  os comprovantes, a comissão, o BV, as parcelas, a nota e o contrato passam para DD/MM —
  título", de `grupo.proximo_principal`) e pede o "Novo valor da venda" e Parte/Nada, como num
  dia comum, e diz que o ensaio do 1º dia, se houver, é cancelado junto (como em todo dia
  cancelado); no 409 `grupo_mudou` refaz o impacto e mostra o dia novo. Num **dia que não é o
  principal**, "Cancelar só este dia" com o campo "Novo valor da venda" (vazio, obrigatório; o
  rótulo diz que é o total da cliente depois do corte, com o que a Manto retém do dia) e só
  Parte/Nada; com **cachê pago** (`cache_pago > 0`), o diálogo não oferece cancelar: explica e
  aponta a Devolução em Gastos Extras; bloco **"Multa ao elenco"** em todo cancelamento com
  elenco escalado (Q8–Q10 = A: uma linha por escalado que não recusou, campo vazio, o cachê da
  vaga ao lado só como referência, "faltavam N dias para o evento" ao lado, de `faltam_dias`;
  aviso quando o talento não tem PIX no cadastro); e a frase do que mais acontece — "O ensaio de
  DD/MM também será cancelado", "N artistas recebem o e-mail de cancelamento" (*quinta rodada*:
  fica, 1c-Q12 = A) e, quando havia
  ensaio, "a equipe de Ensaio é avisada no sistema" (Q11 = B); *quarta rodada, 1c-Q10*: "O
  Casting é avisado no sistema para tirar os N artistas da escala e avisá-los pelo WhatsApp". **Duas consultas**: `useImpactoExclusao(eventId, open)` com a chave de hoje e
  `usePreviaCancelamento(eventId, devolucao)` com chave própria e `placeholderData:
  keepPreviousData`, pedida ao escolher Tudo/Nada ou no blur/debounce (≥ 400 ms) de Parte — pôr o
  valor na chave do impacto desmontaria o formulário a cada tecla e repetiria o padrão "requisição
  por tecla" que sangra em deploy. **Trava de capacidade**: `dados.regime === undefined` (backend
  antigo) desabilita o envio com "O sistema está atualizando — tente em um minuto". Em "tudo",
  envia `valor = max_devolucao` da última resposta; no 409 de divergência refaz o impacto. Nome
  sugerido **uma vez por abertura**; o reset ao fechar limpa modo, valor, nome, PIX, BV, imposto e
  erros. Textos que mentem (`:68-70`, `:218-221`) reescritos.
- **Tela do evento cancelado**: o bloco `event.cancelamento` vira "Resultado do cancelamento"
  (pago, devolvido com estado, retido, comissão do retido, BV, imposto) no lugar da grade
  "Resultado" (`ComercialSection.tsx:102`, não `ResumoSection`); a pendência "em aberto"
  (`ResumoSection.tsx:399`) dá lugar à devolução e ao retido;
  botão "Alterar devolução" (flag `can_delete`) com diálogo próprio (novo total, nome, PIX,
  imposto; *06/10*: o BV não tem campo — acompanha o retido, 1b-Q2); o link para
  Comissões aponta para o ciclo e o beneficiário do ajuste, não
  para o mês da venda (`ComercialSection.tsx:94`); `EventHeader.tsx:408-420` reescrito (*costura
  de 06/10, pedido da 1c, seção 9, ponto 5*: a frase final da caixa diz onde o cancelado está
  agora — "saiu da agenda e das listas; fica na página de Cancelamentos e no card do período");
  "Sincronizar" e "Editar no Google Agenda" não aparecem no cancelado (FR-037). *(Segunda rodada,
  Q5 = B)* No antigo 1º dia que passou a venda, a tela diz para qual dia ela foi (link); a tela do
  cancelado abre pela página de Cancelamentos, pelo card do período, por link direto e pelo sino,
  para quem já abre evento hoje (1c, premissas 28 e 32 — *costura de 06/10: dizia "é aberta pela
  página de Cancelamentos (1c-Q4)"*); ~~se ela fica só para consulta é a **1c-Q7**, aberta — as
  travas de dinheiro desta entrega no cancelado valem em qualquer resposta dela (seção 9, 1c).~~
  *(Terceira rodada, 1c-Q7 = A com os dados de venda editáveis)* A tela fica só para consulta
  (a trava geral é da 1c), **menos os dados de venda**, que esta entrega mantém abertos para quem
  passa em `pode_editar_venda_do_cancelado` (flag do servidor, `flags.can_edit_venda_cancelado?`,
  ao lado de `can_edit_pagamentos`): comprovantes (inclusive o da multa contratual), "Alterar
  devolução" (devolução e imposto), valor da venda, taxa e cortesia/permuta na aba Comercial (o
  "Resultado do cancelamento" relê o resumo depois de gravar), o resto da venda (data, forma de
  pagamento, parcelas, nota; e os painéis de parcelas e de notas fiscais) e o botão **"Lançar
  multa ao elenco"**. ~~O vendedor aparece só para leitura, com o motivo (a 1c-Q11, aberta […]).~~
  *(Quarta rodada, 1c-Q8 = A e 1c-Q11 = C)* A flag só acende para o Superadmin; com ela abrem
  também o **vendedor** (a troca diz antes de gravar: "o retido e a comissão do retido passam a
  <novo vendedor>"), os **acréscimos** (valor, recebedor e PIX do BV; BV já pago só leitura) e os
  **reembolsos a cobrar**. O "Lançar multa ao elenco" lista quem estava escalado no ato, inclusive
  quem o Casting já tirou da vaga (com a marca "saiu da escala").
- **Evento marcado (303)**: `EventHeader.tsx:353-354` deixa de desabilitar "Excluir ou cancelar"
  quando marcado — o diálogo abre em `acao="cancelar"` com o aviso de que o evento já não está no
  Google; `SumiuDoGoogleBanner.tsx:68-69` perde a linha "chega na próxima entrega" e ganha a
  segunda saída. A mesma promessa mora em mais três lugares que o batedor não citou: o segundo
  botão desabilitado, "Analisar e decidir" do pedido de exclusão (`EventHeader.tsx:440-441`); a
  constante `MOTIVO_SO_DEVOLVER` (`EventHeader.tsx:39-41`); e `EventoMarcadoError.MENSAGEM`
  (`cancel_ops.py:56-59`), que continua sendo a resposta da **exclusão** do marcado e passa a
  mentir ("chega na próxima entrega") — reescrever para "devolva ao Google ou cancele". O
  servidor também precisa mandar `acao: "cancelar"` para todo marcado: hoje `resumo_impacto`
  decide só por `pode_excluir` (`cancel_ops.py:114`), e o marcado preso só por grupo sairia
  como "excluir", que o núcleo recusa.
- **Gastos Extras**: rótulo "Devolução à cliente" no formulário e na tabela (`:528`), nome e PIX
  carregados e reenviados para o tipo `cliente`; campos travados por `expense.locked` (não por
  papel), apontando para o evento; "aprovado com edição" não acende.
- **Comissões**: "No banco" nos status; quarto card `total_no_banco` (ou "Pago + no banco" com
  sublinha); coluna `tipo` (comissão / ajuste / estorno) e `ciclo`; `formatDate` (`:40-43`)
  corrigido para não ler data sem hora como UTC (uma função, três tabelas).
- **Planilha**: BV do cancelado pelo valor proporcional ao retido, no mês do evento, como todo
  BV (1b-Q2 = A, 06/10: "ficam na data original"); item de comissão com as linhas
  (`commission_lines`) no detalhe; a multa ao elenco e a devolução aparecem como Gastos Extras do
  mês do cancelamento (sem tela nova).
- **DRE (tela nova)**: linha "↳ Retido de cancelamentos" abaixo de Receita Bruta, rodapé e barra
  na Receita por Tipo (P1); hint nos impostos quando `n_cancelados > 0`; Tendência com o retido;
  nota a emitir com o selo. Card "Cancelamentos do período" fica na **1c** (D31), lendo o payload
  que já sai daqui. *(Terceira rodada, 1c-Q6 = A: o botão "Mostrar cancelados" sai de todas as
  telas — "Não deve ser mostrado na agenda" —; cancelados só na página de Cancelamentos e no
  card.)*
- **Dashboard Comercial** e **`/admin/desempenho`**: sublinha "inclui R$ X retidos de N
  cancelamento(s)" no Total vendido e na Comissão prevista; tipo `VendasKpis`. Card → 1c.
- **Página de Cancelamentos**: estado `no_banco` e o resumo por cancelado; abre para o
  FINANCEIRO em leitura. Filtros por mês e por estado → 1c.
- *(Completude, 02/10)* **Princípios de tela que o desenho não citava.** Todo campo de valor novo
  (imposto, "novo total" do `AlterarDevolucaoDialog`; *06/10*: "novo valor da venda" do corte de um
  dia e a multa por artista — o BV deixou de ser campo) usa `MoneyInput` e
  `formatBRL` de `@manto/money`, como o campo de devolução já usa (`ExcluirEventoDialog.tsx:13`,
  `:227`) — IX; o valor vai para a prévia (`?devolucao=`) como decimal com ponto, nunca o texto
  formatado. O diálogo novo abre e fecha com a transição dos outros diálogos e respeita
  `useReducedMotion()` (XI). Toda recusa do servidor vira mensagem em português na tela — os 409
  novos (pendente, divergente, concorrência, agrupar ou desagrupar cancelado, cachê pago — Q4 = B
  —, ensaio e grupo mudou — Q5 = B) e o 409
  "já cancelado", que recarrega o evento em vez de mostrar erro (V). O `SumiuDoGoogleBanner` ganhou
  botão de largura total no celular na 303 (`docs/02:464`): a segunda saída segue o mesmo molde.
  Princípio X (mobile-first) não se aplica — nenhuma superfície pública ou do portal muda.

### Portal ou público

Nada no portal. O cancelado já sai da agenda, dos convites e do histórico, e a avaliação já o
recusa desde a 303; o ensaio cancelado junto some com ele (ele aparece dentro do cartão do show).
*(06/10)* O que chega ao artista é o e-mail "Sua participação neste evento foi cancelada", que já
existe — em todo cancelamento, a quem estava escalado e não recusou (Q11 = B) —; nenhuma tela
nova, e o e-mail não muda de modelo. *(Quarta rodada, 1c-Q10)* E o WhatsApp do Casting, à mão —
fora do sistema. *(Quinta rodada, 1c-Q12 = A)* O e-mail do ato continua, e tirar o artista da
escala do cancelado não manda o segundo e-mail (seção 4).

### Docs

`docs/01` §4.3 (`PATCH …/devolucao`; gate de `/events/cancelamentos` com FINANCEIRO; contratos
dos payloads de evento, impacto, comissões, pagamentos, dashboard, pipeline, desempenho, clientes,
gastos); `docs/02` (diálogo de cancelamento; tela do evento cancelado e "Alterar devolução";
Gastos Extras travado; Comissões com "No banco"; Planilha; DRE com a linha do retido; evento
marcado com as duas saídas; *06/10*: "Cancelar todos os dias" e "Cancelar só este dia" — no
principal, com a passagem da venda (Q5 = B) —, a recusa de cachê pago, a multa ao elenco com
"faltavam N dias", a frase do ensaio e do aviso; *costura de 06/10: saiu daqui "o dia cancelado
no painel 'Grupo comercial' — o que a 1c decidir mostrar": a 1c decidiu que ele sai do painel do
principal vivo e escreve isso no `docs/02` dela, seção 9*); `docs/01` também ganha o kind `evento.cancelado` no catálogo de notificações e a
categoria "Multa de cancelamento" (*revisão de 13/10, quarta rodada*: e o kind
`evento.cancelado_escala`, a tabela `event_cancellation_elenco` ao lado das outras duas, o
`POST …/multas` por `elenco_id` e o `PUT …/acrescimos` com `id?` no cancelado); `docs/03` (entrada no topo + índice; 224g fechada); `docs/04`
(invariantes: comissão de cancelado = comissão cheia × retido ÷ venda, nunca acima da cheia;
comissão paga ou no banco nunca é reescrita — o desconto cai no primeiro repasse aberto do
beneficiário; o cancelado entra na DRE pelo retido no **mês do cancelamento** e a devolução de
cancelado nunca é gasto na DRE; o retido é venda do mês do cancelamento; BV já pago nunca é
reescrito nem escondido; nenhum lugar recalcula comissão, BV ou imposto do cancelado a partir da
venda **viva** — só da venda congelada; *06/10*: BV do cancelado = BV cheio × retido ÷ venda,
nunca acima do cheio, na Planilha do mês do evento; cancelar o principal cancela todos os dias do
grupo, e o dia cancelado sozinho continua no grupo, sem custo e com a venda do principal
reduzida; evento com cachê pago ao elenco não se cancela; o ensaio segue o show; multa ao elenco
é Gasto Extra do mês do cancelamento, informada artista por artista, e não mexe em comissão nem
BV; *segunda rodada*: cancelar só o 1º dia passa a venda ao dia vivo mais cedo — tudo o que é da
venda muda de dono sem mudar de valor nem de data (a data da comissão EducaManto a pagar é a da
realização, o novo 1º dia — Q18 = A), e linha de comissão paga só muda de `event_id`; o
ensaio do antigo 1º dia cai com ele; a comissão segue a data de venda, que a passagem não muda
(1b-Q13, 13/10); na DRE a venda segue a data do evento que a guarda (1b-Q15 = A, quarta
rodada); *terceira rodada*: no cancelado só os dados de venda se editam — comprovantes,
devolução, imposto, valor, taxa e cortesia/permuta (que recongelam), o resto da venda (data,
forma de pagamento, parcelas, notas — sem mexer no congelado) e a multa ao elenco lançada depois
(no mês do lançamento) —, por uma função de permissão só; *quarta rodada*: só o Superadmin
edita, e os dados de venda incluem o vendedor (o retido e a comissão do retido passam ao novo;
o já recebido pelo antigo vira desconto no repasse dele, Q16 = A, numa linha com evento,
motivo e valor),
os acréscimos (o valor do BV recongela; BV pago nunca muda) e os reembolsos; a comissão do
cancelado usa a taxa congelada no ato (a da data de venda) e nunca acompanha a taxa padrão (a
correção da taxa ou da data de venda no cancelado refaz para mais e para menos, Q17 = A); a
multa ao elenco vale para quem estava escalado no ato, mesmo já fora da vaga; o elenco dos dias
cancelados recebe o e-mail em todo cancelamento, e tirar da escala do cancelado não manda o
e-mail de remoção (1c-Q12 = A), a equipe de
Ensaio, o sino, só quando havia ensaio, e o Casting, o sino com o pedido de tirar da escala e
avisar pelo WhatsApp);
`docs/05` (as dívidas listadas em `00-integracao.md` §8
"do dinheiro": painel Jinja de
estornos e `set_commission_status`, e a tela Jinja de Comissões sem os filtros novos; estorno de
exclusão, órfão, que nos dias 1 a 5 aparece em dois meses na tela de Comissões (a Planilha o
mostra uma vez — o "ciclo da venda" e a falta do ramo `no_banco` deixam de ser dívida: são
corrigidos aqui, D23); handlers Jinja de comprovante sem guarda de cancelado; `event_type` nulo
fora da DRE; parcelas nunca marcadas como recebidas; réguas de
`/admin/desempenho`; rótulo de impostos da DRE antiga; desconto sem repasse futuro; skill
`financeiro` sem a regra do retido; D20; *06/10*: comissão paga que não acompanha venda alterada
depois do repasse, `comissoes_ops.py:865` — ~~conforme a resposta da **Q12** e enquanto ela não for
entregue; com A, fica como limitação conhecida~~ *13/10*: dívida com dono, o item **1e** (1b-Q12 =
B: a venda que sobe paga a diferença no próximo repasse; a que desce não desconta), que a
quita).
*(06/10: o "cachê de satélite cancelado em `_group_cost`" sai da lista de dívidas — é corrigido
aqui, subseção "Venda de vários dias". Segunda rodada: "o autor do ensaio não é gravado" também
sai — com a 1b-Q11 = B o aviso vai à equipe de Ensaio e o autor não é preciso; não é dívida, é
decisão.)*

*(Completude, 02/10)* **Textos dos `docs/` que passam a mentir com esta entrega** (a lista acima
só dizia o que acrescentar; estes são para corrigir no lugar — linhas da `main` em `f6ad283`):

- `docs/04_GUIA_DE_DOMINIOS.md:301-303` — "Estorno = `CommissionPayment` com `amount` negativo e
  `event_id` nulo. Herda o `sale_date` da venda original": o ajuste do cancelamento tem `event_id`,
  e nenhum dos dois herda mais a data da venda. `:336` — "0 se cancelado" em
  `comissao_exibida_do_evento`. `:142` — o fluxo de exclusão ("paga gera estorno negativo") ganha o
  primeiro repasse aberto e o ramo `no_banco`.
- `docs/02_MAPA_DE_PAGINAS_E_UX.md:464-465` — "o cancelamento com devolução chega na próxima
  entrega" (banner do marcado). `:1458-1459` — "Estornos … aparecem em qualquer mês": passa a valer
  só para o órfão. `:1749` — `/events/cancelamentos` como só `SUPERADMIN`.
- `docs/01_SISTEMA_E_BANCO.md:770-771` — "`POST …/cancelar` … de evento marcado → 409
  `sumiu_do_google`": deixa de valer para o cancelar. `:1577` — a linha de `_can_delete()` na
  tabela de gates ganha o `PATCH …/devolucao`. A tabela de modelos (perto de `:470`) ganha
  `event_cancellations` e `event_cancellation_bvs` (*quarta rodada*: e `event_cancellation_elenco`).
- Se a premissa da trava do Google entrar (seção 4): `docs/05_DIVIDA_TECNICA.md:491` (dívida 69 —
  riscar "cancelar"), `DEVELOPMENT.md:111-115` e `:151`, `CLAUDE.md` §4 e a docstring de
  `app/config.py:145-162`, que dizem que a trava cobre **só** a devolução.
- *(06/10)* `docs/04_GUIA_DE_DOMINIOS.md:299` — "Se o evento é líder de grupo, o custo somado
  inclui os satélites (`_group_cost`)": passa a ser "os satélites **vivos**". `:246` ("para
  excluir, desagrupar antes") continua verdadeiro — é a exclusão, não o cancelamento —, mas ganha
  a frase de que cancelar o principal não exige desagrupar. *(Segunda rodada)* O mesmo trecho do
  `docs/04` (agrupamento) diz que o principal é fixo — "ser principal é ter satélites" continua
  verdade, mas o principal passa a poder mudar, pela passagem da venda (Q5 = B); a docstring de
  `group_ops.py:1-32` ganha a mesma frase.
- `docs/00` **não muda**: não cita cancelamento, e não há papel, topologia nem convenção nova.

### O que reusar (Princípio I)

`_registrar_devolucao` (`cancel_ops.py:176-209`, só ganha `complemento` e as validações);
`pode_excluir` e `total_recebido` (`:75-92`, `:65-72`); `sumico_ops.desmarcar` (`:262-290`);
`Event3DDismissal` como molde da relação 1:1 (`models.py:2376`); `ciclo_de_pagamento_expr`
(`comissoes_ops.py:188`), `_com_marca_do_ciclo` (`:732`) e `liquidar_periodo` (`:219`);
`json_error` com extras (`codigo`, `fields`, `max_devolucao`); `_can_delete` (`agenda_write.py:85`)
e `_role_flags` (`agenda_read.py:155-204`); `gastos_ops._log` (`:85`); `vendas_ops.is_loja_virtual`;
o card da Loja Virtual do Dashboard Comercial como molde de "resumo no núcleo + chave própria";
o padrão `keepPreviousData` que já existe no app (`lib/agenda.ts`); do `verify_303.py`, o dublê
`GoogleFalso` (`:274`), a guarda de ambiente (`:927`), a trava de e-mail (`:1013`) e
`_esperar_threads` (`:519`). O arnês main × branch por `git archive` **não existe** no
`verify_303` nem em nenhum verify versionado: é desenho da `pesquisa/frente-verify.md`
(`_arvore_main`, `dre_dump.py`) que nunca foi construído — nasce aqui, do zero. *(06/10)*
`group_ops.group_events` (`:64-75`) para o laço dos dias; `cobranca_ops.comprovantes_por_evento`
(o pago do grupo, `:425-426`); a parte de banco de `delete_ensaio` (`event_ops.py:1698-1718`) e o
precedente de `_sair_de_show` (`:445-461`); `send_removal_email` (`email_service.py:341`) e
`send_async`; `notificacoes_ops.emitir` (`:111`) com destinatários resolvidos por papel
(`resolver_destinatarios`, `:92`); `Talent.pix_key` (`models.py:169`) para a multa.
*(Segunda rodada, Q5 = B)* Para a passagem da venda: `SATELLITE_FIELDS_CLEARED`,
`snapshot_comercial` e `apply_satellite` (`group_ops.py:47-52`, `:87-99`) e
`cobranca_ops.principal_da_venda` (`:224-228`).

### O que NÃO fazer e por quê

- BV congelado do cancelado **no próprio acréscimo** (`substituir_acrescimos` apaga e recria a
  cada gravação) nem colunas de dinheiro em `calendar_events` (60+ colunas carregadas em toda
  consulta) nem JSON (dinheiro sem tipo, invisível ao SQL). *(06/10)* Nem gravar o BV proporcional
  como número: ele é conta ao vivo, como a comissão do retido — gravado, ficaria velho no
  primeiro comprovante esquecido (D36).
- *(06/10)* Desagrupar o dia cancelado sozinho, nem mover comprovante, comissão ou BV entre os
  dias do grupo: o dinheiro fica no principal e o dia cancelado fica no grupo. A única exceção é a
  passagem da venda inteira do 1º dia ao próximo dia que fica (1b-Q5 = B, subseção "Venda de
  vários dias") — e ela move **tudo** o que é da venda junto, nunca uma parte; nunca apaga e
  recria linha (`substituir_acrescimos`/`substituir_parcelas` perderiam o id e o estado do BV
  pago); e nunca muda valor, data, estado ou beneficiário de linha de comissão.
- *(06/10)* E-mail ao artista fora de `send_async` (a requisição do cancelamento não espera SMTP)
  ou antes do commit (aviso sem fato); sino fora da transação do cancelamento (fato sem aviso).
- *(06/10)* Multa ao elenco como cachê do evento cancelado (`EventRole`): a Planilha, a DRE e a
  ficha do talento tiram o cachê de cancelado de propósito (`financeiro/routes.py:701`), e
  reabrir essa porta exigiria um filtro novo em quatro consumidores.
- Estender `_pending_reversals_query` para positivo: o ajuste da feature tem `event_id` e ciclo
  próprio; o resgate do mês corrente é só do órfão.
- Herdar `sale_date` da venda no ajuste (reabriria o mês da venda na tela de Comissões e o "Pagar
  Mês" antigo o liquidaria sem repasse) ou reescrever linha `pago`/`no_banco`.
- Esconder BV já pago, em qualquer regime (satélite e virtual inclusive): a regra é "pago fica,
  não pago de cancelado some ou vale a proporção do retido" (06/10, 1b-Q2).
- Mover `_compute_drg`, extrair as views Jinja ou "limpar" o template: só números vindos de funções
  comuns, uma linha no template e o ticket médio (`PARADA`).
- Script em `scripts/oneoff/` (gitignorado, não chega ao Render) ou reposicionar/liquidar os
  estornos legados: 1b-Q3 (06/10) manda deixá-los como estão. E o pago a menos do passado também
  fica quieto (1b-Q7, segunda rodada): nenhum script, lista, conferência ou lançamento dele — nem
  em `specs/`, nem na contagem do deploy.
- Pôr a prévia na chave da consulta do impacto; calcular efeito no frontend; cancelar sem `modo`.
- Travar comprovante de cancelado para o Superadmin (D36 diz que ele corrige) ou mudar
  `pode_excluir` / quem exclui (fora de escopo da 224). *(06/10)* A recusa de cachê pago é do
  **cancelamento**; a exclusão já não alcança evento com escalado (`pode_excluir`,
  `cancel_ops.py:88-91`).
- Trava de capacidade por papel no React: a tela decide por `expense.locked` e por flags do
  servidor (XIII).
- *(13/10, 1c-Q7)* Deixar o valor da venda ou a taxa do cancelado editáveis **sem** recongelar
  (a tela mudaria e o resultado não), espalhar a regra de quem edita o cancelado por cada
  endpoint (uma função só, que a resposta da 1c-Q8 troca num lugar), ou reabrir Gastos Extras
  para ligar gasto novo a cancelado (a multa esquecida vai pela tela do cancelado).
- *(Quarta rodada)* Editar acréscimo do cancelado por `substituir_acrescimos` (apaga e recria:
  perde o id que o BV congelado guarda e o estado do BV pago); recongelar lendo a taxa padrão de
  hoje (a comissão do cancelado ficaria acompanhando a padrão — contra a 1e-Q2); tirar a multa
  ao elenco da escala de hoje (o Casting a esvazia a pedido do próprio cancelamento); mandar
  WhatsApp pelo sistema (o pedido é ao Casting, que avisa à mão); ~~ou decidir aqui como o e-mail
  do ato convive com o WhatsApp (é a 1c-Q12)~~ *(quinta rodada: a 1c-Q12 = A decidiu)*; mandar o
  e-mail de remoção quando o Casting tira alguém da escala do cancelado (seria o segundo e-mail
  igual — 1c-Q12 = A); ou guardar com que taxa cada parte da comissão foi paga (a Q17 = A refaz
  tudo pela taxa corrigida).

## 5. Arquivos a tocar

**Backend**

| Arquivo | Motivo |
|---|---|
| `migrations/versions/<id>_dinheiro_do_cancelamento.py` (novo) | `event_cancellations` (*quarta rodada*: com `commission_rate`) e `event_cancellation_bvs`; *quarta rodada, 1c-Q10*: `event_cancellation_elenco`; `down_revision = "a7c3e91f4d28"`; só `create_table`. Reconferir o head na hora (a 298b é da mesma onda). |
| `app/models.py` | As duas classes (*quarta rodada*: três, com a do elenco do ato), relação declarada no filho (molde `Event3DDismissal`, `:2376`), `EventCancellationBv.counted_amount` (*06/10*: o proporcional ao retido, calculado — não coluna); docstrings de `is_cancelled` (`:400-407`), `CommissionPayment` (`:946-956`), `SpecialExpense` (`:1066-1069`, `:1091`) reescritas (FR-025). *(06/10)* `SpecialExpense.CATEGORIES` (`:1070-1072`) ganha "Multa de cancelamento" (texto, sem migration). |
| `app/constants.py` | Regimes (*06/10*: mais `dia`), modos, estados da devolução, `NOTA_CICLO_CANCELAMENTO`, `DIA_DO_REPASSE`. *(Quinta rodada, Q16)* Os motivos das linhas de ajuste de comissão (um por causa — comissão do retido, vendedor trocado, taxa corrigida, correção da venda, corte de dia), lidos pela tela de Comissões do 1e. *(Costura da quinta rodada)* Mais "Exclusão do evento" (o estorno da exclusão) e "Troca de tipo" (declarado aqui, usado pela 2b); cada texto com o código da coluna `motivo` da 1e. |
| `app/calendar/cancel_ops.py` | Reescrita: validações fatiadas, congelamento, resumo (FR-026), prévia, `alterar_devolucao`, `reaplicar_cancelado`, `cancelados_do_periodo`, `totais_cancelamentos`, `retido_por_vendedor`, `filtro_devolucao`, `bv_da_planilha`; marcado cancela sem Google e desmarca; `EventLog` sem `created_at` em SP; `aplicar_estorno_comissao` (`:146-173`, hoje só da exclusão) com o estorno no primeiro repasse aberto e o ramo `no_banco` (D23 — revisão de negócio, 02/10); docstrings que mentem (`:147-156`, `:182-185`, `:264-265`). *(06/10)* Sai a recusa do líder (`:289-292`) e `_validar_bv`; entram `_validar_pix_do_bv` (grava recebedor e PIX no acréscimo — conferência de 06/10), `bv_do_retido`, `cache_pago_do_evento` (importada pela 2a), o laço dos dias do grupo e o corte de um dia (`venda_nova`), o cancelamento dos ensaios (parte de banco) e o Google deles depois do commit, a multa ao elenco (Gastos Extras, artista por artista, `faltam_dias` no impacto — Q8–Q10 = A) e os avisos (Q11 = B: e-mail a todo escalado que não recusou; sino à equipe de Ensaio só com ensaio). *(Segunda rodada, Q5 = B)* `alcance` no principal, a escolha do dia que recebe a venda (`proximo_principal`, com a recusa `grupo_mudou`) e a ordem "validar tudo → passar a venda → cortar o antigo 1º dia", numa transação. *(Quarta rodada)* A lista do elenco do ato gravada no cancelamento; o sino ao Casting (1c-Q10); a taxa congelada (1e-Q2); `reaplicar_cancelado` também na troca de vendedor e de acréscimo, reusando a taxa congelada; `alterar_acrescimos_do_cancelado` (pode morar em `comercial_ops.py`); `lancar_multas_do_cancelado` pela lista do ato; `pode_editar_venda_do_cancelado` = só SUPERADMIN real (1c-Q8 = A). |
| `app/calendar/event_ops.py` *(06/10)* | `delete_ensaio` (`:1698-1718`) separa a parte de banco numa função sem commit, que o cancelamento chama; o botão e `_sair_de_show` (`:445-461`) seguem iguais. |
| `app/notificacoes/notificacoes_ops.py` *(06/10)* | Kind `evento.cancelado` no catálogo (`:54-76`), para a equipe de Ensaio (`DESTINATARIOS_POR_KIND`), e `notificar_evento_cancelado(event, ensaios)` — chamada só quando algum dia cancelado tinha ensaio (Q11 = B). *(Quarta rodada, 1c-Q10)* Kind `evento.cancelado_escala` (nome provisório) para CASTING e a função que o emite com a lista do ato — só quando havia elenco escalado. |
| `app/financeiro/cobranca_ops.py` *(06/10)* | A data do grupo (`:428`, `_por_data(principal.satellites)`) ignora dia cancelado; a soma dos comprovantes (`:425-426`) não muda, mas o recebido passa a descontar as devoluções ligadas aos dias do grupo (docstring `:3-6` reescrita). Regressão main × branch das cobranças da Home sem devolução (número igual). |
| `app/calendar/sumico_ops.py` | Só o motivo novo de `desmarcar`: `MOTIVO_CANCELADO` em `_MOTIVOS_DE_DESMARCAR` (`:60-62`) — sem ele a chamada estoura `ValueError` (`:279-280`). |
| `app/calendar/casting_ops.py` *(quinta rodada, 1c-Q12 = A)* | Em `assign_role` (`:150-161`), evento cancelado não manda o e-mail de remoção (o artista já recebeu o e-mail do ato e recebe o WhatsApp do Casting); o resto da remoção segue como hoje. Sobe com esta entrega, junto do e-mail do ato. |
| `app/calendar/comercial_ops.py` | `substituir_acrescimos` (`:66`) no-op em cancelado. *(Quarta rodada, 1c-Q11 = C)* `alterar_acrescimos_do_cancelado` (nome provisório): casa por id, regrava no lugar, recusa mudar BV pago; o recongelar é de `cancel_ops`. |
| `app/calendar/orcamento_evento_ops.py` | `set_event_orcamento` (`:350`) recusa evento cancelado. |
| `app/calendar/routes.py` | `_delete_event_flow` (`:4214`) recusa evento cancelado (exceção própria, molde `EventoMarcadoError`), e o wrapper Jinja `delete_calendar_event` (`:4337-4365`) a captura com `flash`; a docstring de `_delete_event` (`:309-331`) sobre o estorno de exclusão. Nada mais no fluxo. |
| `app/api/agenda_write.py` | `api_cancelar_evento` (`:553-585`, corpo e campos de erro), `api_impacto_exclusao` (`:488-505`, chaves novas e `?devolucao=`), `PATCH …/devolucao` (novo), `api_delete_event` (`:508-550`, 409 em cancelado), `api_listar_cancelamentos` (`:665-674`, gate FINANCEIRO, `resumo`), comprovantes (`:1610`, `:1641`, `:1666`, guarda + reaplicar), `api_set_acrescimos` (`:1467`) e `api_set_event_orcamento` (`:1231`) com 409. *(13/10, 1c-Q7 = A com os dados de venda editáveis)* `api_update_event_comercial` (`:1109-1130`): no cancelado, gate `pode_editar_venda_do_cancelado`, ~~vendedor travado~~ (*quarta rodada*: vendedor aceito, abaixo) e `reaplicar_cancelado` quando muda valor ou taxa; `POST …/multas` (novo); o gate dos comprovantes e do `PATCH …/devolucao` passa pela mesma função. *(Conferência de 13/10)* `reaplicar_cancelado` também quando muda a cortesia/permuta; `api_set_parcelas` (`:1505`) e as três rotas de nota fiscal (`:1366`, `:1401`, `:1439`) passam pela função no cancelado (vivo: `_can_manage_sale`, como hoje). *(Quarta rodada, 1c-Q8 = A e 1c-Q11 = C)* O vendedor do `api_update_event_comercial` aceito no cancelado e recongelado; `api_set_acrescimos` (`:1467`) no cancelado por `alterar_acrescimos_do_cancelado` + `reaplicar_cancelado` (sai a 409 de todos); as três rotas de reembolso (`:1684`, `:1720`, `:1760`) pela função no cancelado; `POST …/multas` pela lista do ato (`elenco_id`). |
| `app/api/agenda_read.py` | `serialize_event_detail` (`:694`): bloco `cancelamento`, `kpi` ausente em cancelado, `flags.can_edit_pagamentos`. *(06/10)* `_compute_kpi` (`:355-363`) soma o grupo sem o dia cancelado. *(Quarta rodada)* `cancelamento.taxa?` e `cancelamento.elenco?` (*revisão de 13/10*: e `flags.can_edit_venda_cancelado`, que a tela usava sem estar listada aqui); `_serialize_acrescimos` (`:531-546`) com o PIX do BV só para quem passa na função, no cancelado. |
| `app/financeiro/comissoes_ops.py` | `_beneficiario_comissionado`, `comissao_cheia_do_evento`, `comissao_do_retido`, `reconciliar_comissao_do_cancelado`, `primeiro_repasse_aberto`, predicado de ciclo aberto, `tipo_da_linha`, guarda em `_sync_commission_payment` (`:804`), `should_have` (`:822`), `_pending_reversals_query` (`:334-337`) e cópia inline, `_month_scoped_query` (`:300`), `comissao_exibida_do_evento` (`:285-286`), `STATUS_LABELS`, KPIs com `total_no_banco`. *(06/10)* A reconciliação serve também ao principal vivo do corte de um dia; `_comissao_existente` (`:776-801`) ignora linha com `original_id`; `_group_cost` (`:615-620`) ignora satélite cancelado. *(Segunda rodada, Q5 = B)* A marca da comissão própria do dia que vira principal (de antes do agrupamento) e o filtro dela na reconciliação e em `_comissao_existente`; a passagem a chama por injeção, como `agrupar` injeta `sincronizar_comissao` (`group_ops.py:24-31`). *(Conferência da segunda rodada)* ~~A marca da comissão EducaManto a pagar que passou com a venda, e o ramo EducaManto de `_sync_commission_payment` (`:845-846`, `:858`) mantendo o `payable_from` marcado~~ — *sexta rodada*: a **Q18** = A tirou a marca; o ramo EducaManto fica como hoje e leva a data ao novo 1º dia. *(Quarta rodada)* `comissao_cheia_do_evento` devolve também a taxa usada, e aceita uma taxa dada (o recongelamento passa a congelada); a reconciliação do cancelado vira **por beneficiário** (o congelado com o alvo, o vendedor trocado com alvo zero — 1c-Q11 = C). A regra "taxa da data de venda" (1e-Q2) **não** é escrita aqui: entra nas funções da taxa (`:584-596`) pelo item que a construir. |
| `app/financeiro/dre_ops.py` (novo) | `ROTULO_RETIDO`, `gastos_extras_do_periodo`, `tendencia_mensal`. |
| `app/financeiro/routes.py` (Jinja vivo, `PARADA`) | `_compute_drg` (`:205`, parâmetro `cancelamentos`), view `dashboard()` (`:263`: gastos extras, tendência, ticket médio `:327-330`, Recebimentos Previstos, selo da nota, Top Vendedores), `_build_bv_items` (`:870-901`), `_build_commission_items` (`:904-961`), `month_status`; a view `/vendas/` Jinja ganha o filtro de cancelado. Nada movido nem apagado. |
| `app/templates/financeiro/dashboard.html` | Uma linha abaixo de Receita Bruta, condicionada a `n_cancelados`. |
| `app/api/financeiro_read.py` | `api_financeiro_dashboard` (`:185`: mesmos toques da view, payload novo, docstring `:188-189`), `api_financeiro_comissoes` (`:550`, `no_banco`, `tipo`, `ciclo`, `total_no_banco`), `api_financeiro_pagamentos` (`:648`, `commission_lines`). |
| `app/financeiro/vendas_ops.py` | `build_kpis` (`:249`, `cancelados=`), `serialize_sales` (`:344`), `event_payment_status` com `cancelado`, função pura de retido por vendedor; docstring `:154-157`. |
| `app/api/admin_config_read.py` | `api_admin_desempenho` (`:119`): filtra cancelado, `retido`/`cancelados`. |
| `app/clientes/client_ops.py`, `app/api/clientes_read.py`, `app/api/dashboard_service.py` | Total vendido com retido; contagens e Performance sem cancelado. A conta da cliente mora no núcleo (`client_ops.get_client_detail`, `:132-159`, `total_sales` em `:158`; `list_clients` `:111`; `client_metrics` `:183`) — `clientes_read.py` só serializa; `compute_performance` em `dashboard_service.py:267`. |
| `app/gastos/gastos_ops.py` | `GastoLockedError`, `devolucao_de_cancelado`, `_validate_expense_data(tipo_atual)` (`:194-238`), `edit_expense` (`:381-440`), `approve_expense` (`:321`), `reject_expense` (`:333`), `delete_expense` (`:356`), `link_expense_to_event` (`:363`). |
| `app/api/gastos_write.py` | Captura de `GastoLockedError` nos seis endpoints (`:49`, `:82`, `:99`, `:117`, `:153`, `:172`). |
| `app/api/gastos_read.py` | `_expense_dict` (`:31`) com `locked`, `event_cancelled`. |
| `app/calendar/group_ops.py` *(completude, 02/10)* | `validar_agrupamento` (`:116-139`) recusa cancelado como principal ou satélite. Mesmo arquivo e mesma regra do plano 1c (`:442`, `:628`): fica numa entrega só — ver seção 9. *(06/10)* `desagrupar` (`:204-231`) recusa dia cancelado; `group_events` (`:64-75`) ganha a variante "só os dias vivos" para quem soma custo. `app/api/agenda_write.py` (`api_desagrupar_evento`, `:2292-2340`) traduz a recusa em 409. *(Segunda rodada, Q5 = B)* `passar_venda(antigo, novo, *, actor_name, agora)`, sem commit: os 14 campos, a previsão da nota, o nome do grupo e as clientes que faltam; o `event_id` de comprovantes, parcelas, notas, contratos, reembolsos, acréscimos/BV, devolução aprovada, formulário e linhas de comissão (UPDATE no lugar, nunca apagar e recriar), com a marca que guarda a data da comissão EducaManto a pagar; o `group_leader_id` dos dias; `EventLog` nos dois dias com o retrato e as somas por tipo. Docstring do módulo (`:1-32`): o principal pode mudar. |
| `app/admin/user_ops.py` *(completude, 02/10)* | `delete_user` (`:417-442`): bloqueio "cancelamentos" para o vendedor e o beneficiário congelados. |
| `app/calendar/routes.py` *(completude, 02/10 — soma à linha acima)* | Recusa de cancelado nos três handlers Jinja de comprovante (`:997`, `:1032`, `:1058`), uma linha com `flash` cada. *(13/10)* O gêmeo Jinja da aba Comercial (`_handle_update_comercial`) recebe a mesma recusa no cancelado — a correção de valor do cancelado vai só pela API, que recongela. |
| `app/config.py`, `DEVELOPMENT.md`, `CLAUDE.md` *(completude, 02/10)* | Só se a trava do Google no cancelamento entrar (seção 4): os três textos dizem que a trava cobre só a devolução. Nenhuma env nova — a chave `CALENDAR_SUPPRESS_EVENT_WRITES` é a da 303. |

**Frontend interno (`frontend/apps/internal/src/`)**

| Arquivo | Motivo |
|---|---|
| `components/EventDetail/ExcluirEventoDialog.tsx` | Tudo/Parte/Nada, BV (valor só leitura, proporcional — 06/10; recebedor e PIX obrigatórios quando faltam), imposto, efeito, trava de capacidade, erros por campo, textos. *(06/10)* Lista dos dias vivos e "Cancelar todos os dias" no principal (sai o aviso `:174-190` e o `disabled` do `:283`); "Cancelar só este dia" com "Novo valor da venda" no satélite — e, na segunda rodada (Q5 = B), também no principal com outro dia vivo, dizendo para qual dia a venda passa; recusa de cachê pago; bloco "Multa ao elenco" com "faltavam N dias"; frase do ensaio e de quem será avisado. O arquivo cresce: o bloco da multa e a lista dos dias podem virar componentes próprios (o `/speckit-plan` decide). |
| `components/EventDetail/ComercialSection.tsx` *(06/10)* | O painel "Grupo comercial" não oferece soltar o dia cancelado (a recusa é do servidor). *(Costura de 06/10 — dizia "se o dia cancelado ainda aparece no painel … é da 1c")* A 1c decidiu: o dia cancelado **sai** do painel do principal vivo, pelo servidor (`_group_block` deixa de pô-lo em `satellites[]`; 1c, premissa 22) — inclusive o antigo 1º dia que passou a venda; ele continua no grupo, no banco, como esta entrega precisa. Entre o deploy daqui e o da 1c o painel ainda o lista como hoje, sem marca; quem tentar soltá-lo recebe a recusa do servidor, com o motivo. *(Segunda rodada)* Depois da passagem da venda o painel é lido do novo principal — nada a mais aqui. |
| `components/EventDetail/EventHeader.tsx` | `:353-354` e `:440-441` (os dois botões que o marcado desabilita), `MOTIVO_SO_DEVOLVER` (`:39-41`, texto "chega na próxima entrega"), `:408-420` (texto), "Alterar devolução", esconder Sincronizar/Editar no Google no cancelado. |
| `components/EventDetail/SumiuDoGoogleBanner.tsx` | `:68-69`: segunda saída no lugar de "chega na próxima entrega". |
| `components/EventDetail/ResumoSection.tsx` | A pendência "em aberto" (`:399`) dá lugar à devolução e ao retido. A grade "Resultado" **não** mora aqui. |
| `components/EventDetail/ComercialSection.tsx` | A grade "Resultado" é daqui (`:102`, alimentada por `data.kpi`, `:81`): vira "Resultado do cancelamento" quando vier `event.cancelamento` e `kpi` ausente. Link para Comissões pelo ciclo e beneficiário do ajuste (`:94`). *(13/10, 1c-Q7)* No cancelado, os campos de venda abertos por `flags.can_edit_venda_cancelado?` (~~vendedor só leitura, com o motivo~~ *quarta rodada*: vendedor, acréscimos e reembolsos abertos também, só para o Superadmin; BV pago só leitura), o resumo relido depois de gravar e o botão "Lançar multa ao elenco" (o bloco da multa do diálogo de cancelar, reaproveitado — o `/speckit-plan` decide se vira componente próprio; *quarta rodada*: lista `cancelamento.elenco`, a do ato). |
| `lib/agenda.ts` | Tipo do detalhe do evento: `kpi?` já é opcional (`:519`); entram `cancelamento?` e `flags.can_edit_pagamentos?` (*revisão de 13/10*: e `flags.can_edit_venda_cancelado?`, com `cancelamento.taxa?` e `cancelamento.elenco?`). `pages/EventDetailPage.tsx:127-134` decide se há aba Comercial por `data.kpi` e vizinhos — conferir com `kpi` ausente. |
| `components/EventDetail/AlterarDevolucaoDialog.tsx` (novo) | Diálogo do `PATCH …/devolucao`. |
| `lib/eventOps.ts` | Tipos do impacto (opcionais), `usePreviaCancelamento`, mutação de alterar devolução, texto `:132`. *(06/10)* Tipos `grupo?` (com `proximo_principal?` e `faltam_dias` por dia), `ensaios?`, `cache_pago?`, `faltam_dias?`, `elenco[].role_id`; corpo com `venda_nova?`, `multas?` e — segunda rodada — `alcance?` e `novo_principal_id?`; resposta com `dias_cancelados?`, `ensaios_cancelados?`, `avisados?`, `venda_passou_para?`; o cancelamento invalida o cache do principal, de cada dia e — na passagem — do novo principal. *(Conferência de 13/10 — recado da 2a)* O `onSuccess` de `useCancelarEvento` (`:135-153`) e de `useDeleteEvent` (`:72-83`) chama também `invalidarSumidosGoogle` (`lib/sumidosGoogle.ts:66-68`), como já fazem o sincronizar e o devolver ao Google (`:60`, `:219`): com esta entrega o marcado pela 303 passa a poder ser cancelado e sai da faixa, e com a 2a o cancelar e o excluir fecham pedido, que a faixa também mostra — sem isso a faixa só se corrige no poll de 60 s. *(13/10, 1c-Q7)* A mutação de `POST …/multas` e a do `PATCH …/comercial` no cancelado releem o evento (o resumo muda). *(Quarta rodada)* Também a do `PUT …/acrescimos` (com `id?` por item) e as de reembolso no cancelado; o corpo do `POST …/multas` passa a `elenco_id`. |
| `lib/financeiro.ts`, `lib/vendas.ts`, `lib/adminConfig.ts`, `lib/gastos.ts`, `lib/clientes.ts` | **Os tipos dos contratos moram aqui, não nas páginas**: `DreView` (`financeiro.ts:7`), `TopSeller` (`:46`), `MonthlyTrendItem` (`:53`), `FinanceiroPaineis` (`:80`), `NotaFiscalPendente` (`:119`), `CommissionStatus` (`:194`, hoje sem `no_banco`), `CommissionEntry` (`:198`), `CommissionKpis` (`:217`), `PagamentoItem` (`:344`); `VendasKpis` (`vendas.ts:43`); `DesempenhoItem`/`AdminDesempenho` (`adminConfig.ts:87`, `:93`); `GastoExtra` (`gastos.ts:17`, `locked?`, `event_cancelled?`); `total_sales` (`clientes.ts:47`). `exportComissoesCsv` (`financeiro.ts:309`) exporta o resumo por vendedor e precisa do mesmo rótulo de status da tela. |
| `pages/GastosExtrasPage.tsx` | `:124-158`, `:183`, `:219-228`, `:313-316`, `:528`: tipo `cliente`, campos travados por `locked`, rótulos. |
| `pages/ComissoesPage.tsx` | "No banco", `total_no_banco`, coluna tipo/ciclo, `formatDate` (`:40-43`). |
| `pages/PagamentosPage.tsx` (Planilha nova) | `commission_lines` no item de comissão. |
| `pages/FinanceiroDashboardPage.tsx` (inclui a `DreTable`) | Linha do retido, rodapé, barra, hint de impostos, tendência, selo da nota; tipos opcionais. |
| `pages/VendasPipelinePage.tsx` (Dashboard Comercial) | Sublinha do retido nos KPIs; `VendasKpis`. |
| `pages/EventosCancelamentosPage.tsx` | `no_banco` (`:29-32`), resumo por cancelado, leitura para FINANCEIRO. |
| `lib/navigation.tsx` | O item "Exclusões e cancelamentos" só aparece para SUPERADMIN (`:494-501`, `isVisible`) e é a única porta para o evento cancelado: sem acrescentar FINANCEIRO aqui, o gate novo do backend não tem tela que o alcance. |
| `pages/AdminDesempenhoPage.tsx` | `retido`/`cancelados`. |

**Portal** — nenhum.

**Docs** — `docs/01` §4.3 e contratos; `docs/02`; `docs/03` (entrada + índice); `docs/04`
(invariantes); `docs/05` (dívidas de `00-integracao.md` §8).

**Scripts / verify** — `specs/NNN-…/verify_NNN.py`; `specs/NNN-…/dre_retrato.py` (arnês main ×
branch das duas DREs, relógio fixo, `git archive`); ~~`listar_estornos_orfaos.py`~~ *(06/10:
sai — 1b-Q3 deixa os estornos antigos como estão e a conferência da D16 deixa de existir)*;
~~`listar_comissao_paga_a_menos.py`~~ *(segunda rodada: sai — 1b-Q7 deixa o pago a menos do
passado quieto, sem lista, acerto nem lançamento)*; `specs/NNN-…/contagem_pre_deploy.py`
(só leitura, no molde da 303). `verify_303.py` (cenário 12, `c12_nao_cancela`, `:2339`: o
cancelar do marcado deixa de dar 409; a parte de excluir — API e rota Jinja — continua, mas
compara a mensagem com `MSG_MARCADO`, `:167`, que muda junto com `EventoMarcadoError.MENSAGEM`)
e `specs/205-loja-interacoes-virtuais/verify_205.py` (pipeline) rodados de novo. Também quebram
ou precisam rodar de novo, e o batedor não citou: `specs/267-integridade-comissao/verify_267.py`
(`:278-289` grava `cancelled_at` à mão e lê `kpi["commission"] == 0` — com `kpi` ausente em
cancelado estoura `TypeError`; passa a ler o bloco `cancelamento` de um cancelado `legado`);
`specs/267b-hotfix-data-da-venda/verify_267b.py` (`:200` chama `_build_commission_items`
direto) e `specs/299-sem-valor-cobrancas/verify_299.py` (ciclo da comissão) — regressão da
extração de `_beneficiario_comissionado` e do `continue` do builder. Os não versionados de
`scripts/db/` (`verify_cancelamento_evento.py`, da 224, que cancela sem `modo` e espera o
estorno cheio; `verify_estorno_comissao_mes.py`, `verify_187_comissoes.py`,
`verify_158_financeiro_comissoes.py`, `verify_199_no_banco_comissao_recorrente.py`) envelhecem:
dívida no `docs/05`, como o `00-integracao.md` §8 já pedia.

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), login só por `POST /api/auth/login`, escrita
conferida por **conexão separada** (hotfix 257), limpeza no `finally` (`roles.clear()` antes do
usuário). Herda do `verify_303.py` o chão: trava de e-mail, guarda de ambiente (exit 2 se
`calendar_auto_sync_at` for recente), dublê do Google e espera das threads de e-mail antes de
afirmar "zero e-mail". **Todo cancelamento de evento não marcado substitui
`app.calendar.service.delete_event`**: o `gcal_delete` do cancelamento não tem trava fora da
produção e o espelho tem o token real. A matriz do ciclo injeta `hoje` (dias 1 a 5 × depois do 5).
Aquecer a Planilha de M−1 a M+2 antes de qualquer retrato (abrir um mês cria salários e
recorrentes, que a DRE lê). Os números do exemplo: venda 2.000, `commission_rate` 5 gravado no
evento, BV 200 (cheia 90), pago 1.000, devolvidos 600, sem nota → retido 400, comissão 18 e BV
**40 pela proporção do retido** (200 × 400 ÷ 2.000 — 1b-Q2, 06/10; era o "parceiro recebe 40"
negociado); variante com nota e imposto 64. *(06/10)* O verify também **espia o e-mail**
(`send_removal_email` substituído por um dublê que conta destinatários, além da trava
`_suppress_mail`) e conta as notificações por conexão separada; o dublê do Google conta as
remoções do show **e** dos ensaios. *(Segunda rodada, Q5 = B)* Para a passagem da venda, um
**retrato** por conexão separada de toda tabela que pendura no evento (seção 2: id, valor, datas,
estado e `event_id` de cada linha, e os campos comerciais dos dias do grupo), tirado antes e
depois — "soma antes = soma depois" é comparar os dois linha a linha, não só os totais.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Chão: travas, dublê de `delete_event`, guarda de ambiente; regressão main × branch da extração de `_beneficiario_comissionado` (comissões de todos os eventos do espelho) | nada escapa; a extração não muda número nenhum | não |
| 2 | Superadmin cancela evento vivo com "Parte" R$ 600 de R$ 1.000 | cancelado; devolução aprovada a pagar de R$ 600 (categoria + `cliente` + nome + PIX); `event_cancellations` com venda, cheia 90, modo `parte`; retido 400 no evento; `EventLog` com modo/devolvido/retido/BV/imposto e hora certa (±5 min) | não |
| 2b | Mesmo evento **marcado pela 303** (`google_missing_since` preenchido) | cancela sem chamar o Google (o dublê conta zero), marca some com motivo `cancelado`, sem `aviso` do Google (o aviso ao elenco e à equipe de Ensaio vale como em todo cancelamento — Q11 = B) | não |
| 3 | "Tudo" (envia `max_devolucao`), "Nada", e "Tudo" divergente (outra devolução aprovada antes) | Tudo preenche o total; Nada sem gasto e retido = pago; divergente → 409 com `max_devolucao` | **sim** (o divergente) |
| 4 | Sem `modo`; valor acima do pago; Parte sem nome/PIX; com nota sem imposto; `?devolucao=` inválido na prévia; *(06/10)* corte de um dia sem `venda_nova`, com `venda_nova` zero ou acima da venda, ou com modo "tudo"; multa negativa ou para `role_id` de outro evento; *(conferência de 06/10)* BV a pagar com proporção > 0 sem PIX no acréscimo e sem `bvs` no corpo (o caso do único BV do espelho) — e, na variante, com `bvs` preenchido | 400 com o campo certo em `fields` (`bv_pix_<id>` no BV), nada gravado; na variante, cancela, o PIX fica no acréscimo e a Planilha do mês do evento mostra o BV proporcional com ele | **sim** (menos a variante do BV) |
| 5 | Devolução pendente ligada ao evento; já cancelado; clique duplo (duas requisições) | 409 em todos; uma linha só em `event_cancellations` *(06/10: "líder de grupo" saiu daqui — virou o cenário 37)* | **sim** |
| 6 | COMERCIAL (usuário real, não "Ver como") tenta cancelar, alterar devolução, ler a prévia; FINANCEIRO tenta alterar | 403 nos quatro; FINANCEIRO lê `/events/cancelamentos` e vê `resumo` com PIX; FIGURINO 403 | **sim** |
| 7 | Comissão **a pagar** de 100; cancela com 400 retidos (variante com BV: cheia 90) | linha vira 20 (18) no lugar, `event_id` mantido, mesma data; nunca acima da cheia | não |
| 8 | Comissão **paga** de 100; mesmo cancelamento; matriz `hoje` = dia 2 (com e sem `a_pagar` em M−1) e dia 10 | paga intacta; linha −80 com `sale_date = payable_from =` primeiro repasse aberto; repasse já liquidado não é reaberto; dia 2 com `a_pagar` em M−1 → cai em M−1 | não |
| 9 | Comissão **no banco** | tratada como paga: −80 no primeiro repasse aberto | não |
| 10 | "Tudo" devolvido com comissão a pagar / paga; evento com venda e **sem linha** de vendedor comissionado cancelado com retido — *semeado* (futuro, sem cachê pago): os 62, 69 e 203 do espelho são de maio, têm todo o cachê pago (a Q4 = B os recusa) e são passado quieto (1b-Q7, segunda rodada); o mesmo com vendedor sem `receives_commission` (um dos outros 32) | cancelada / −100; a linha de comissão nasce no cancelamento; no vendedor não comissionado, cheia 0 e nenhuma linha | não |
| 11 | EducaManto com linha `a_pagar` (`payable_from` = data do evento) cancelado | a linha é reduzida **no lugar**, data intocada (C6 caiu — Q2 = A, 06/10: "ficam na data original"); o ajuste de uma paga vai ao primeiro repasse aberto do responsável; *(conferência de 06/10)* variante sem `a_pagar` (linha cancelada antes, semeada): a linha nova do retido nasce com `payable_from` = data do evento, não no primeiro repasse aberto | não |
| 12 | Reabrir Comissões e Planilha (que rodam `_resync_pending_commissions`) e depois a DRE e o evento | comissão do retido continua 18 nas quatro; Σ linhas vivas = alvo para **todo** cancelado com congelamento do espelho | não |
| 13 | Planilha × Comissões por identidade de linhas (vendedor descartável), mês da venda e mês do ajuste | mesmas linhas, mesmo desconto; `total_month == total_paid + total_no_banco + total_pending` | não |
| 14 | Desconto que zera o repasse; ajuste em ciclo com estorno órfão `a_pagar` | o item de soma zero continua na Planilha; o órfão não "abre" ciclo | não |
| 14b | *(revisão de negócio, 02/10 — D23)* Exclusão de evento vazio com comissão **paga** e com comissão **no banco** (semeado: venda zerada depois de paga), `hoje` nos dias 2 e 10 | o estorno nasce órfão com `sale_date = payable_from =` primeiro repasse aberto do vendedor — **não** com a data da venda; a `no_banco` gera o mesmo estorno; a Planilha do ciclo da venda, já paga, não é reaberta; mutação contra a `main` (lá o estorno herda a data da venda) | não |
| 15 | `alterar_devolucao`: 600 → 800 (aberta, comissão 20 a pagar) → comissão 10; depois, com a comissão paga, 800 → 500 → ajuste +15; devolução paga diminuída; cancelado com "Nada" → 300 em duas chamadas simultâneas | recalcula na hora; diminuir paga → 409; um complemento só | **sim** (os dois últimos) |
| 16 | D36: Superadmin acrescenta comprovante esquecido de 200 ao cancelado; CASTING tenta acrescentar comprovante e tenta `PATCH …/devolucao`; novo pago abaixo do devolvido | retido 600, comissão 27 e o BV **recalculado sozinho** de 40 para 60 na Planilha (1b-Q2, 06/10; era "corrige BV negociado 40 → 60"); CASTING: 409 ao acrescentar comprovante (passa no gate de hoje) e 403 no `PATCH …/devolucao` (`_can_delete()`); abaixo do devolvido 409. Não há ajuste manual do BV (a proporção é a regra, 1b-Q2) | **sim** (os dois últimos) |
| 16b | *(13/10, 1c-Q7 = A com os dados de venda editáveis)* Venda do cancelado corrigida: venda 2.000 → 2.400 pelo `PATCH …/comercial` (comissão já paga cheia); taxa 2,5 → 3,0; *(conferência de 13/10)* cortesia/permuta marcada; nota fiscal emitida lançada e parcela do cronograma corrigida pelo Superadmin; ~~vendedor trocado;~~ satélite cancelado; COMERCIAL tentando o `PATCH …/comercial` e FINANCEIRO tentando lançar a nota | venda e cheia recongeladas, comissão e BV do retido refeitos pela proporção (por conexão separada), linha paga intacta e a diferença no primeiro repasse aberto; com a taxa, a mesma conta com a cheia nova e `commission_rate` = 3,0 (*quinta rodada, Q17 = A*: com a comissão paga, a diferença para mais no primeiro repasse aberto, com o motivo "taxa corrigida" na linha; variante com a taxa descendo — 3,0 → 2,0 —, o desconto no primeiro repasse aberto, linha paga intacta; variante com a data de venda corrigida que cai em outra taxa, quando a regra da 1e-Q2 existir, a mesma conta); com a cortesia, cheia zero e o desconto do que foi pago no primeiro repasse aberto; nota e parcela gravadas, congelado intacto; ~~vendedor → 409~~ (*quarta rodada*: o vendedor é o 16c); satélite → 409 (regra de hoje); COMERCIAL e FINANCEIRO → 409 `cancelado` (passam no gate de hoje; o molde do comprovante) — *quarta rodada*: em definitivo, 1c-Q8 = A | **sim** (as três últimas) |
| 16c | *(quarta rodada, 1c-Q11 = C)* **Vendedor trocado no cancelado** pelo Superadmin (venda 2.000, retido 400, comissão do retido 18 com taxa congelada 5%): (i) comissão cheia de 90 **já paga** ao vendedor A, com o ajuste −72 do cancelamento a pagar; troca para B; (ii) a mesma troca com a comissão só a pagar; (iii) troca para um vendedor sem `receives_commission`; (iv) EducaManto com responsável; (v) COMERCIAL tentando trocar | por conexão separada: (i) a de 90 paga intacta, o −72 a pagar de A vira −90 (alvo de A = 0), B ganha +18 no primeiro repasse aberto dele, `event_cancellations.seller_id` e `commission_seller_id` = B; o retido de 400 sai de A e vai para B no Dashboard Comercial e em `/admin/desempenho` do mês do cancelamento; (ii) a `a_pagar` de A cancelada e a de B nasce com 18; (iii) cheia 0, A com alvo 0, ninguém recebe; (iv) só `seller_id` muda, a comissão segue com o responsável — *(sexta rodada, 1e-Q7 = B)* com a linha do **acréscimo do vendedor** que a 2b cria, ela segue a régua do (i)/(ii): o acréscimo do retido passa a B e o que A recebeu vira saldo negativo dele; essa variante roda no verify da 2b, que sobe depois (ordem A); (v) 409 `cancelado`. Mutação: com a reconciliação de um beneficiário só (a de antes), A ficaria com 18 e B sem nada. *(Quinta rodada, Q16 = A)* O (i) e o (iii) são a resposta: o antigo devolve (saldo negativo), o novo recebe inteira. **Auditoria** (Q16: "tudo bem auditado pela tela das comissões"): no (i), a linha de A tem `event_id` do cancelado, `amount` −90, `original_id` = a paga de 90 e o motivo "vendedor trocado — devolve o já recebido" na nota; a de B, `event_id`, +18 e "vendedor trocado — comissão do retido"; nenhuma linha de ajuste sem `event_id` nem sem motivo (varredura por conexão separada). Mutação: com a nota sem o prefixo do motivo, a varredura acusa | **sim** (o v) |
| 16d | *(quarta rodada, 1c-Q11 = C)* **Acréscimos e reembolsos no cancelado**: BV não pago 200 → 300 (retido 400 de 2.000); PIX e recebedor do BV corrigidos; acréscimo de transporte mudado; BV já pago mandado com outro valor; um acréscimo novo sem id; reembolso lançado e marcado cobrado; COMERCIAL tentando o `PUT …/acrescimos` | BV cheio congelado 300, BV do retido 60, comissão cheia recongelada sobre 2.000 − 300 com a taxa congelada e a do retido refeita; **mesmo id** do acréscimo antes e depois (mutação: por `substituir_acrescimos` o id muda e o vínculo de `event_cancellation_bvs` cai); Planilha do mês do evento com o PIX novo; transporte gravado, congelado intacto; BV pago → 409; o novo nasce; reembolso gravado, retido intacto; COMERCIAL → 409 `cancelado` | **sim** (o pago e o COMERCIAL) |
| 16e | *(quarta rodada, 1e-Q2)* **Taxa congelada**: cancela com a padrão 2,5% (evento sem taxa própria); muda a padrão para 3% nas Configurações; depois corrige a venda do cancelado, troca o vendedor, acrescenta comprovante e abre Comissões e Planilha (o resync); por fim corrige a taxa do cancelado para 3% à mão | `commission_rate` = 2,5 no ato; depois da mudança da padrão, toda recongelação usa 2,5 e a comissão do retido não muda por causa da padrão (por conexão separada); só a correção à mão leva a 3 (e refaz a comissão já paga para mais, Q17 = A, conferido no 16b). Mutação: com o recongelar lendo a função da taxa de hoje, a comissão salta para 3% na primeira correção. A configuração volta a 2,5% no `finally` | não |
| 17 | BV 200 cancelado com "Nada" (retido 1.000) / com "Tudo" (retido 0) / já pago antes; satélite cancelado com BV pago; satélite cancelado com BV **não** pago *(02/10, D23)* | Planilha (API e Jinja), **no mês do evento**, mostra 100 / nada / o pago intacto (200, nunca reescrito) / o do satélite intacto / o não pago do satélite fora; regressão main × branch dos itens de BV de todos os meses sem cancelado | não |
| 18 | Gastos Extras: "Salvar" na devolução sem mexer em nada; corrigir PIX; mudar valor/data/categoria/vínculo/excluir; aprovar/rejeitar devolução de cancelado; `POST` gasto tipo `cliente`; `PATCH` fornecedor → cliente; devolução de evento vivo editada | destinatário/nome/PIX mantidos e sem "aprovado com edição"; PIX trocado; os travados → 409 com `event_id`; criar/converter → 400; evento vivo segue editável | **sim** (os recusados) |
| 19 | `PUT acrescimos`, `PATCH orcamento`, `DELETE` em cancelado | 409 nos três; nada muda | **sim** |
| 20 | DRE do mês do cancelamento, API **e** tela antiga (`template_rendered`); mutação contra a `main` (`git archive`, mesmo banco, relógio fixo) | retido 400; custo +40; comissões +18; gastos extras sem os 600; resultado **+342** em Realizado e Total, 0 no Projetado; API e Jinja iguais ao centavo na cascata; `main` dá −600 | não |
| 21 | Mês do evento (novembro); Tendência; variante com nota (imposto 64); devolução alterada para 800; multa do elenco ligada ao cancelado; "Devolução a cliente" ligada a evento vivo; satélite e virtual cancelados; "Tudo" devolvido com BV 200 pago | novembro sem nada do evento; Tendência sem os 2.000 e com +400; +64 / +278; retido 200; multa e devolução viva seguem em gastos extras; satélite/virtual sem retido; retido 0, comissão 0, custo +200 | não |
| 22 | Ticket médio, "a receber", Receita por Tipo, Fator R, break-even, Recebimentos Previstos, nota a emitir, Top Vendedores — nas duas telas | ticket e "a receber" sem mudança (Jinja não sobe); barra 400; Fator R e break-even com o retido; parcela fora; nota com selo; vendedor com +400 nas duas | não |
| 23 | **Regressão**: DRE e Tendência de todos os meses do espelho sem cancelamento, `main` × branch (`dre_retrato.py`) | idênticas, centavo a centavo, antes de qualquer cancelamento do verify | não |
| 24 | Dashboard Comercial, `/admin/desempenho`, ficha da cliente, Performance da Home, mês do cancelamento e do evento | +400 e comissão 18 no mês do cancelamento, nada no mês do evento (o exemplo da pesquisa usa setembro e novembro; o verify roda de outubro em diante); cliente com total 400; Performance sem cargo/cachê do cancelado | não |
| 25 | Tela do evento cancelado (payload): `cancelamento` só com `show_comercial`, PIX só com `show_financeiro`, `kpi` ausente; `can_edit_pagamentos` | 1.000 / 600 / 400 / 18 / 40; CASTING sem o bloco | não |
| 26 | *(reescrito na segunda rodada — 1b-Q7: o passado fica quieto; sai o `listar_comissao_paga_a_menos.py`)* `contagem_pre_deploy.py` roda em modo leitura; retrato de **todas** as linhas de comissão do espelho antes e depois de o verify inteiro rodar (descontados os registros semeados) e de abrir Comissões e Planilha (o resync) | a contagem não escreve nada e não lista pago a menos nem pago a mais do passado; nenhuma linha de comissão nasce, muda ou é cancelada fora dos eventos do verify — os 270, 294, 311 (venda que subiu depois do repasse), o 405 (pago a mais), os 62, 69 e 203 (sem linha) e os estornos 151 e 211 seguem como estão | não |
| 27 | Limpeza | registros descartáveis apagados; nenhuma chamada de rede escapou do dublê | — |
| 28 | *(completude, 02/10)* Papéis que a matriz não cobria (XIII): **sem sessão** em `POST …/cancelar`, `PATCH …/devolucao`, `GET …/impacto-exclusao?devolucao=` e `GET /events/cancelamentos`; evento inexistente no `PATCH`; FINANCEIRO tenta **cancelar** e tenta acrescentar comprovante em cancelado; MARKETING, ENSAIO e ARTISTA_3D leem `/events/cancelamentos`; Superadmin "vendo como Comercial" | 401 nos quatro; 404 antes do 403; FINANCEIRO 403 no cancelar e 409 no comprovante (ele passa no `_can_edit_event`); 403 nos três papéis; no "Ver como", `flags.can_delete` e `can_edit_pagamentos` saem falsas (a flag respeita o "Ver como", `agenda_read.py:155-204`) e a API segue aceitando pelo papel real — comportamento de hoje, escrito para não virar surpresa | **sim** |
| 29 | *(completude)* Agrupar cancelado como satélite e como principal (API e Jinja pelo mesmo núcleo); desagrupar satélite cancelado; desagrupar dia vivo | 409 com a frase de `validar_agrupamento`; nenhuma venda zerada; *(06/10, Q1 = C: o dia cancelado fica no grupo)* desagrupar o cancelado → 409; desagrupar o vivo passa | **sim** (os três primeiros) |
| 30 | *(completude)* Corrida: o item de comissão é marcado "pago" na Planilha por outra sessão **entre** a leitura do endpoint e o bloqueio do núcleo (ponto de injeção determinístico); `_sync_commission_payment` chamado com o evento lido antes do cancelamento | a linha paga fica 100 e nasce o ajuste −80 (nunca "paga de 20"); a linha do retido não é regravada | não |
| 31 | *(completude)* Google: dublê que **falha**; trava `CALENDAR_SUPPRESS_EVENT_WRITES` ligada; cancelado cujo evento ainda existe no Google + `POST /api/events/<id>/sync` | cancelamento conclui com `aviso` e resumo certo; com a trava o dublê conta zero; o "Sincronizar" não toca o cancelado (`calendar/routes.py:2208`) | não |
| 32 | *(completude)* Pago **maior** que a venda (22 eventos no espelho, 3 futuros) e comprovante **sem valor** (22 comprovantes com `amount` nulo em 19 eventos, 1 futuro) | retido > venda: comissão = cheia (teto), DRE com o retido inteiro, "Tudo" devolve o pago; comprovante sem valor conta zero no pago e o impacto diz quantos são (chave opcional `comprovantes_sem_valor?`, para o diálogo avisar antes de só oferecer "Nada" — premissa, o `/speckit-plan` confirma) | não |
| 33 | *(completude)* Evento **passado** com cachê do elenco já pago (e variante `no_banco`), cancelado — pela API e pelo marcado pela 303 | *(06/10, Q4 = B)* 409 `cache_pago` com a frase que aponta a Devolução em Gastos Extras; nada gravado (nem devolução, nem ensaio apagado, nem aviso); o marcado continua só com "Devolver ao Google"; o impacto traz `cache_pago` > 0; a vaga de presença do técnico de som não conta | **sim** |
| 34 | *(completude)* Excluir o usuário que é vendedor **congelado** de um cancelamento (e já não é vendedor de evento nenhum) | `delete_user` recusa com o bloqueio "cancelamentos" — não 500 | **sim** |
| 35 | *(completude)* Marcado pela 303 que é **principal** de grupo; **satélite** marcado | *(06/10, Q1 = C)* principal: impacto com `acao: "cancelar"` e o cancelamento leva todos os dias (a marca sai de cada dia marcado, nenhum `sumiu_do_google`); satélite: cancela só aquele dia, com `venda_nova`, e a marca sai | não |
| 36 | *(completude)* A devolução na Planilha: mês em que aparece; complemento de "Alterar devolução"; marcar "pago", "no banco" e desfazer pela Planilha | devolução no mês do cancelamento (`expense_date`), complemento no mês em que nasce; a trava de Gastos Extras **não** alcança o status de pagamento (a Planilha grava direto, `financeiro_write.py:54`) | não |
| 37 | *(06/10, Q1 = C)* Grupo semeado (principal com venda 3.000 e 2 dias, comprovante de 1.000 no principal e de 500 num dia, comissão 75 a pagar): "Cancelar todos os dias" pelo principal, com Parte 900 | os 3 dias cancelados numa transação, sem desagrupar; pago = 1.500 (soma dos dias), retido 600, comissão 15 no lugar; um `EventLog` por dia; linhas `venda` (principal) e `satelite` (dias, com `group_leader_id`); Google: 3 remoções no dublê, depois do commit; dia já cancelado antes fica intocado | não |
| 38 | *(06/10, Q1 = C)* Mesmo grupo vivo: "Cancelar só este dia" num satélite com `venda_nova` 2.000 e Parte 300; comissão do principal **a pagar** e, na variante, **paga** | dia cancelado (linha `dia` com 3.000 → 2.000), principal vivo com venda 2.000 e `EventLog`; comissão a pagar vira 50 no lugar; paga: a de 75 intacta e ajuste −25 no primeiro repasse aberto, `original_id` na paga; devolução de 300 ligada ao **dia** — fora dos gastos extras da DRE e dentro do "já devolvido" do grupo; DRE do mês do evento com 2.000; BV não pago do principal na mesma proporção; *(segunda rodada — premissa 36 da 3b)* com valor cheio 3.300 semeado, o cheio vai a 2.200 (mesma proporção): o selo "N% de desconto" fica igual (10%) e o "desconto concedido" do Dashboard Comercial não cresce (de 300 para 200); o dia continua no grupo; cobrança da Home com a receber 800 (2.000 − 1.500 + 300) | não |
| 39 | *(06/10)* Depois do 38: gravar a aba Comercial do principal; abrir Comissões e Planilha (resync); cancelar depois o resto do grupo | o ajuste −25 **não** é sobrescrito (`_comissao_existente` ignora `original_id`); o cancelamento do resto soma a devolução de 300 do dia no "já devolvido" e o teto do "Tudo" a desconta | não |
| 40 | *(06/10)* Soltar o dia cancelado (API e Jinja); agrupar com ele; dia com cachê pago no "Cancelar todos os dias"; ENSAIO pela API de cancelar | 409 nos quatro (desagrupar dia cancelado; `validar_agrupamento`; `cache_pago` dizendo qual dia, nada gravado em dia nenhum; `ensaio`) | **sim** |
| 41 | *(06/10)* Custo do grupo com dia cancelado: KPI do principal, `_group_cost` de um EducaManto principal com satélite cancelado, data do grupo na cobrança da Home | o cachê do dia cancelado sai do custo e da base da comissão EducaManto; o comprovante do dia segue na cobrança; regressão main × branch das comissões de todos os grupos do espelho (nenhum tem dia cancelado: número igual) | não |
| 42 | *(reescrito na segunda rodada — Q5 = B)* **Passar a venda: soma antes = soma depois.** Grupo semeado, os três dias no mesmo mês: principal com venda 3.000 (cheio 3.300), 2 comprovantes (1.000 e 500), 1 parcela, 1 nota a emitir, 1 contrato, acréscimos (BV 200 a pagar, com recebedor e PIX; transporte 100), comissão paga de 75 **e** um ajuste −25 a pagar de um corte anterior (`original_id` na paga), 1 devolução aprovada de 100 de antes, formulário de pré-contrato, cliente, orçamento vinculado e nome do grupo; outro dia vivo com comprovante próprio de 200; um dia já cancelado. "Cancelar só este dia" no principal com venda nova 3.000 e "Nada" | retrato (seção 6, abertura) antes e depois, por conexão separada: **toda linha igual — id, valor, datas, estado, beneficiário —, salvo o `event_id`**, que passa ao dia vivo mais cedo; Σ por tipo igual (comprovantes do grupo 1.700; parcelas; notas; acréscimos 300, o BV com o mesmo estado; comissão 75 paga e −25 a pagar com as mesmas datas; devolução 100); os 14 campos, a previsão da nota e o nome do grupo no novo principal e zerados no antigo, com o retrato no histórico dos dois; os dois outros dias (o vivo e o já cancelado) apontando para o novo principal; o antigo 1º dia cancelado com a linha `dia` (3.000 → 3.000), elenco dele avisado, ensaio dele apagado; DRE, Planilha (itens de comissão e de BV), Comissões, Dashboard Comercial e cobrança da Home **iguais** antes e depois. Mutação: com a passagem feita por `substituir_acrescimos`, o retrato acusa ids novos e o BV pago perdido | não |
| 42b | *(segunda rodada, Q5 = B)* O mesmo grupo, venda nova 2.400 e Parte 300; variante com a comissão só a pagar | a passagem como no 42 e depois o corte como no 38, contra o novo principal: comissão reconciliada (a pagar no lugar; paga intacta e ajuste no primeiro repasse aberto); BV a pagar na proporção (200 → 160); cheio na proporção (3.300 → 2.640) e o desconto não cresce (premissa 36 da 3b); devolução de 300 ligada ao antigo 1º dia — fora dos gastos extras da DRE, dentro do "já devolvido" do grupo; multa por artista do antigo 1º dia | não |
| 42c | *(segunda rodada, Q5 = B e Q13; terceira rodada: Q13 parcial e Q15; quarta rodada: Q15 = A)* Grupo com o novo 1º dia **noutro mês** (31/10 → 01/11), EducaManto com a comissão a pagar; satélite que vira principal com comissão própria **paga** de antes do agrupamento (molde do 287); a 3b, se tiver a coluna da premissa 28, com o dia de orçamento gravado nos dois dias | pela **Q15 = A** ("DRE do mês novo."): receita, imposto, BV, cachês do grupo e comissão (como custo) vão à DRE de novembro e o BV à Planilha de novembro — outubro fica sem nada da venda, nas duas DREs. ~~com B, DRE e Planilha do BV ficam em outubro.~~ E (Q5 = B, "mesmos valores e datas", e Q13: "a data importante para a comissão segue sendo a data de venda"): a data de venda não muda e o ciclo da comissão comum também não — o vendedor recebe no mesmo repasse; a EducaManto a pagar ~~**mantém** `payable_from` = 31/10 […] — mutação: sem a marca, o resync a troca por 01/11~~ *(sexta rodada, **Q18 = A**)*: `payable_from` = 01/11 depois de abrir Comissões e Planilha — entra no repasse de dezembro, junto da receita na DRE de novembro (mutação: guardando a data antiga, ela fica em 31/10 e sai no repasse de novembro); ~~com a B, mantém 31/10~~; a comissão própria do novo principal não entra na conta — nenhum ajuste nasce contra ela e `_comissao_existente` acha a linha da venda; a coluna de dia de orçamento de cada dia fica como estava | não |
| 42e | *(segunda rodada; reescrito na conferência — a Q14 saiu: Q5 "como um dia qualquer" + 1c-Q3)* Grupo SHOW com um ensaio ligado ao 1º dia e outro ensaio ligado a um dia que fica; "Cancelar só este dia" no principal | o ensaio do antigo 1º dia sai do banco na transação e do Google depois do commit (o dublê conta), com sino à equipe de Ensaio (Q11 = B); nenhum ensaio muda de `parent_event_id`; o ensaio do outro dia não é tocado; o "precisa ensaio" do novo principal fica como estava | não |
| 42d | *(segunda rodada, Q5 = B)* **Deve falhar**: cachê pago no antigo 1º dia; devolução pendente ligada a ele; `alcance` ausente no principal com dia vivo; "só este dia" num principal sem outro dia vivo; `novo_principal_id` que não é o dia vivo mais cedo (o grupo mudou); exceção injetada depois de mover metade das tabelas; duas confirmações ao mesmo tempo; COMERCIAL | 409 `cache_pago`; 409 pendente; 400 `alcance`; 409; 409 `grupo_mudou`; rollback — retrato idêntico ao de antes; uma vence e a outra recebe 409; 403 — em todos, nenhuma linha muda de `event_id` nem de valor | **sim** |
| 43 | *(06/10, 1c-Q3)* Show com 2 ensaios futuros cancelado; variante com a trava `CALENDAR_SUPPRESS_EVENT_WRITES`; variante com o dublê do Google falhando no 2º ensaio; grupo com ensaio em 2 dias | ensaios apagados do banco na mesma transação; dublê conta show + ensaios **depois** do commit; com a trava, zero chamadas e o aviso; falha vira `aviso` sem desfazer nada; histórico do show com data e local de cada ensaio; o botão "Cancelar ensaio" e a troca SHOW → outro seguem iguais (regressão) | não |
| 44 | *(06/10, Q11)* Aviso do cancelamento: show com ensaio e 3 escalados (um deles em 2 dias do grupo, um com convite recusado) e show sem ensaio; *(segunda rodada)* corte de um dia e passagem da venda (o elenco só do dia cortado) | Q11 = B (decidida na segunda rodada): uma notificação `evento.cancelado` por usuário ENSAIO ativo, na mesma transação (contada por conexão separada); e-mail espiado uma vez por pessoa (a escalada em 2 dias recebe um), nenhum para quem recusou o convite, só depois do commit, zero envio real (`_suppress_mail`); o show sem ensaio também avisa os escalados e não a equipe de Ensaio; no corte de um dia, só o elenco daquele dia (o dos dias que ficam, não); cancelamento que falha (409) não avisa ninguém. *Quarta rodada, 1c-Q10*: notificação `evento.cancelado_escala` a cada usuário CASTING ativo, **uma por dia cancelado com escalados** (o grupo com 2 dias escalados gera duas), na mesma transação, com os 2 artistas avisáveis (sem quem recusou), link `?aba=producao`, `urgent` no evento a 2 dias e `info` no de 60 — também no show sem ensaio; evento sem elenco escalado → nenhuma ao Casting; a lista do ato (`event_cancellation_elenco`) com as mesmas pessoas, por conexão separada. *(Quinta rodada, 1c-Q12 = A)* O espião do e-mail continua contando um envio por pessoa no ato, ao lado do sino ao Casting | não |
| 45 | *(06/10, Q4; segunda rodada: Q8–Q10 = A)* Multa ao elenco: 2 escalados, multa de 150 para um, vazio para o outro; talento sem PIX no cadastro; evento a 60 dias e evento a 2 dias; escalado que recusou o convite | o impacto traz `faltam_dias` (60 / 2) e o bloco aparece nos dois (sem prazo); nenhum valor vem sugerido; quem recusou não está no bloco; 1 Gasto Extra "Multa de cancelamento", aprovado, a pagar, ligado ao cancelado, nome e PIX do talento, data do cancelamento; Planilha e DRE do mês do cancelamento com +150 em gastos extras (resultado do exemplo: +342 − 150); retido (400), comissão (18) e BV (40) **inalterados** pela multa (Q10 = A); sem PIX: o gasto nasce e a Planilha mostra "sem PIX" (aviso no diálogo); multa editável depois em Gastos Extras, sem trava (e lançada depois pela tela do cancelado: 45b) | não |
| 45b | *(13/10, 1c-Q7 = A com os dados de venda editáveis)* Multa ao elenco **depois** do cancelamento: cancelado sem multa no ato; `POST …/multas` com 150 para um escalado; o mesmo em evento vivo; CASTING e COMERCIAL tentando (~~enquanto a 1c-Q8 não mudar a função~~ *quarta rodada*: 1c-Q8 = A, em definitivo) | 1 Gasto Extra igual ao do 45, com a data do lançamento; Planilha e DRE do mês do lançamento com +150; retido, comissão e BV inalterados; evento vivo → 409; CASTING e COMERCIAL → 403 | **sim** (as três últimas) |
| 45c | *(quarta rodada, 1c-Q10)* **Multa a quem o Casting já tirou da vaga**: cancelado com 2 escalados, sem multa no ato; o CASTING tira um deles da vaga pelo casting (`assign_role`, a porta que a 1c deixa livre); `POST …/multas` com 150 pela linha da lista do ato desse artista; e, à parte, um `elenco_id` de outro evento e um artista que nunca esteve na lista | a vaga fica com `talent_id` nulo e a linha de `event_cancellation_elenco` intacta; a multa nasce com o nome e o PIX do cadastro dele, como no 45b; `cancelamento.elenco` mostra os dois, o tirado com "saiu da escala"; os dois de fora → 400 `fields.multa_<id>`, nada gravado. Mutação: com a lista lida da escala de hoje, o artista tirado some e a multa dele não entra. *(Quinta rodada, 1c-Q12 = A)* O e-mail da remoção, espiado: **zero** (a condição em `assign_role`); e, à parte, tirar um escalado de evento **vivo** continua mandando um (regressão). Mutação: sem a condição, o espião conta um no cancelado | **sim** (os dois de fora) |
| ~~46~~ | ~~*(06/10; segunda rodada: depende da Q12, não da Q7)* Venda viva que muda depois da comissão paga~~ *(13/10: sai — 1b-Q12 = B é o item 1e, com verify próprio; aqui fica só o que o 38 e o 42b já provam: depois do corte, nova mudança da venda viva segue o `:865` de hoje — nada nasce)* | — | — |

*(Completude, 02/10)* **Limpeza do verify — o que muda com esta entrega.** O cancelado deixa de
poder ser excluído pela API (409): a limpeza é por ORM, no molde de `verify_303.limpar` (`:956`),
e precisa de três cuidados novos. (1) A devolução é **apagada antes** de
`_clear_event_side_tables`, que só desvincula `SpecialExpense` (`calendar/routes.py:293`) — uma
devolução órfã ficaria como gasto na DRE do espelho. (2) As linhas de comissão do cancelado agora
mantêm `event_id`: apagar primeiro os ajustes (`original_id` preenchido), depois as originais;
`event_cancellations` sai por CASCADE. (3) O vendedor descartável só sai depois das linhas e do
cancelamento (FK para `users`). O aquecimento da Planilha de M−1 a M+2 **deixa** salários e
recorrentes de meses futuros no espelho: não se limpam (a produção cria os mesmos ao abrir o mês),
mas o verify declara isso na saída. *(06/10)* Mais quatro cuidados: (4) os grupos são semeados
(o espelho tem um só com dias no futuro) e saem do satélite para o principal; (5) a multa ao
elenco é Gasto Extra ligado ao cancelado — apagada junto da devolução, antes de
`_clear_event_side_tables`; (6) as notificações `evento.cancelado` saem por
`apagar_por_entidade` (`notificacoes_ops.py:450`); (7) os ensaios semeados já saem apagados pelo
próprio cancelamento — a limpeza só confere que não sobrou nenhum. Os escalados semeados usam
vaga existente com `talent_id IS NULL` (CLAUDE.md §4), nunca `EventRole` inventada. *(Segunda
rodada, Q5 = B)* (8) a passagem da venda muda o `event_id` das linhas semeadas: a limpeza as acha
pelos ids que semeou, nunca pelo evento; e (9) o formulário de pré-contrato semeado sai pelo id,
antes dos eventos (ele passa a apontar para o novo principal). *(Quarta rodada)* (10) a lista do
elenco do ato sai por CASCADE com o cancelamento, depois das multas que apontam para ela; as
notificações `evento.cancelado_escala` saem como as de Ensaio; a configuração de taxa mudada no
16e volta no `finally`; e a vaga que o 45c esvaziou volta ao talento de antes (o casting, com o
e-mail espiado).

Portões além do verify: `npm run typecheck`, `ruff check`; **tela aberta** — o diálogo com Parte,
BV, imposto e efeito (inputs React pelo setter nativo; *06/10*: e o diálogo do principal com a
lista dos dias, o do dia com "Novo valor da venda", a recusa de cachê pago e o bloco da multa com
"faltavam N dias"; *segunda rodada*: o "Cancelar só este dia" do principal dizendo para qual dia
a venda passa, e a tela do novo principal depois da passagem, com a venda, os comprovantes e a
comissão nele), o
evento cancelado com "Resultado do
cancelamento" e "Alterar devolução" (*13/10*: e os dados de venda abertos — valor corrigido
relendo o resultado, ~~vendedor só leitura~~ *quarta rodada*: vendedor trocado com o aviso
de para quem vão o retido e a comissão, acréscimo do BV corrigido com o BV pago só leitura,
reembolso lançado, "Lançar multa ao elenco" listando quem já saiu da escala, e o sino do Casting
abrindo o evento cancelado; "Lançar multa ao elenco"; *conferência de 13/10*:
nota e parcela gravadas no cancelado, e a faixa sem o marcado logo depois de cancelá-lo, sem esperar o poll), o evento marcado com as duas saídas, Gastos Extras com a
devolução travada, Comissões com "No banco" e a data de borda no dia 1º, a Planilha com o BV
proporcional no mês do evento e a multa ao elenco no mês do cancelamento, o painel "Grupo
comercial" com um dia cancelado, a DRE nova e a antiga com a linha do retido; e-mail real
travado; `verify_303.py`
(cenário 12 reescrito) e `verify_205.py` verdes de novo.

## 7. Dúvidas de implementação (para o dono responder)

Só o que nem o código, nem o espelho, nem as D1–D36 respondem. O que a pesquisa deixou como
"pergunta em aberto" e já tem resposta do dono (correção depois de cancelado = D36; retido como
venda = D33; imposto informado no cancelamento = D32; BV proporcional ao retido = 1b-Q2, que
substituiu o "negociado" da D26; devolução vem vazia = D27) não volta aqui. O
card "Cancelamentos do período" para quem é só Comercial (campos por papel) é pergunta da **1c**,
que desenha o card; o que acontece com o ensaio já marcado de um show cancelado foi respondido na
1c (1c-Q3 = C, 06/10) e o trabalho veio para cá — o canal do aviso foi a Q11 (B).

Duas dúvidas da primeira versão saíram daqui porque as suas decisões já as respondem — viraram
premissas na seção 8, para você discordar se quiser: dinheiro que a cliente paga **depois** do
cancelamento (multa, por exemplo) entra como comprovante e sobe o retido e a comissão (D14 + D36);
e devolução feita **antes** do cancelamento conta como devolvido (D14 + D22).

**Estado em 06/10/2026**: Q1 a Q4 respondidas (as respostas e o que cada uma mudou ficam logo
abaixo de cada uma). Das respostas nasceram **seis perguntas novas** no fim desta seção, na
ordem das respostas que as abriram: Q5 (da Q1), Q7 (da Q3), Q8 a Q10 (da Q4) e Q11 (da 1c-Q3).
As que mais mudam a entrega são a Q5 e a Q11; a Q7 mexe em dinheiro já pago. *(Conferência de
06/10: a Q6 — "o Superadmin ainda pode mudar à mão o BV do cancelado?" — saiu, porque a sua
resposta à Q2 já a decide: "se sobrar, devemos dividir de forma proporcional"; o BV é sempre a
proporção do retido, sem campo de ajuste. O número não foi reaproveitado porque os planos 2a, 2b
e 3a citam a Q7 a Q11 por número.)* **Segunda rodada de 06/10**: as seis foram respondidas — Q5 =
B, Q7 (o passado fica quieto), Q8, Q9 e Q10 = A, Q11 = B — e o que cada uma mudou está na linha
"Consequência no plano" de cada uma. Nasceram três perguntas novas e ficam **duas**, no fim
desta seção: a
**Q12** (da Q7: daqui para frente, a venda viva que muda depois da comissão paga) e a **Q13** (da
Q5: em que mês da DRE e da Planilha do BV fica a venda que passa a um dia de outro mês). O
desenho segue a recomendada da Q13; a da Q12 é item próprio, depois desta entrega. *(Conferência
da segunda rodada: a Q14 — o ensaio do 1º dia cortado passa ao próximo dia ou cai? — saiu, porque
as suas respostas já a decidem: o antigo 1º dia é cancelado "como um dia qualquer" (Q5) e, do show
cancelado, "O ensaio também é cancelado" (1c-Q3). O ensaio dele cai junto, com o sino à equipe de
Ensaio. O número não foi reaproveitado: os planos 2a, 3b e 6b citam a 1b-Q14.)* **Terceira
rodada (13/10)**: a Q12 foi respondida (B, só para mais, como **item próprio** — o 1e, fora desta
entrega) e a Q13 em parte ("a data importante para a comissão segue sendo a data de venda"). Fica
**uma** aberta, nova: a **Q15** (o mês da DRE e o do BV na Planilha quando o 1º dia é cortado e o
próximo cai noutro mês — a parte que a resposta da Q13 não diz). O desenho segue a recomendada.
*(Conferência de 13/10)* O que a 1c-Q7 deixou sem dizer sobre o cancelado não se pergunta aqui
de novo: quem edita os dados de venda é a **1c-Q8**; a escala é a **1c-Q10**; vendedor,
acréscimos (com o recebedor e o PIX do BV) e reembolsos são a **1c-Q11** — as três abertas no
plano da 1c, e este plano segue a D36 e a trava até elas responderem (seção 4, Travas). **Quarta
rodada (13/10, tarde)**: a Q15 foi A ("DRE do mês novo.") e **não sobra dúvida aberta aqui**; do
plano da 1c, a 1c-Q8 (A, só o Superadmin), a 1c-Q11 (C, vendedor, acréscimos e reembolsos
também) e a 1c-Q10 (o cancelamento pede ao Casting que tire os escalados e os avise pelo
WhatsApp) foram respondidas — o que cada uma mudou aqui está no bloco da quarta rodada da seção
11. ~~Fica uma dependência externa: a **1c-Q12**, aberta no plano da 1c, sobre como o
e-mail do ato convive com o WhatsApp do Casting e com o e-mail de remoção (seção 4, "Ensaio do
show cancelado e aviso"); esta entrega não abre a mesma pergunta.~~ *(Quinta rodada: a 1c-Q12
foi respondida, A — ver abaixo.)* *(Revisão de fidelidade da
quarta rodada, 13/10)* Duas decisões de dinheiro que a aplicação da quarta rodada tinha deixado
como premissa "para você discordar" viraram pergunta, no fim desta seção: a **Q16** (trocado o
vendedor do cancelado, o antigo devolve a comissão do retido que já recebeu?) e a **Q17** (a
correção da taxa no cancelado mexe na comissão já paga, para mais e para menos?). ~~O desenho segue
a recomendada das duas (A, que é o que já estava desenhado) até a resposta.~~ **Quinta rodada
(13/10)**: Q16 = A (o antigo devolve como saldo negativo numa comissão futura; o novo recebe
inteira; tudo auditável na tela de Comissões) e Q17 = A ("Sim." — para mais e para menos); do
plano da 1c, a 1c-Q12 = A (o e-mail do ato fica; a remoção pelo Casting no cancelado não manda o
segundo). Nenhuma dependência aberta. *(Recado da 2b, mesma rodada)* A 1e-Q6 (a comissão
EducaManto vale pela data de **realização**) bate de frente com a data que a entrega guardava
para a comissão EducaManto no corte do 1º dia ("mesmos valores e datas", Q5): virou a **Q18**,
no fim desta seção ~~— **uma aberta**; o desenho segue a recomendada (A)~~. **Sexta rodada
(13/10)**: Q18 = A ("Passa para o próximo mês mesmo") — **nenhuma aberta**.

### Q1 — Quando a cliente cancela uma venda de vários dias (os dias ficam agrupados e a venda mora no 1º dia), o sistema cancela todos os dias de uma vez, ou continua pedindo para soltar os dias e cancelar um por um, como hoje?

**Por que importa:** hoje o sistema recusa cancelar o dia principal de um grupo ("Desagrupe os
eventos satélites antes de cancelar") e trata cada um dos outros dias como evento à parte. Para
cancelar uma venda de três dias o Superadmin precisa soltar os dois dias, cancelar o principal (é
nele que moram a venda, a devolução, o retido e a comissão) e depois cancelar ou excluir cada dia
solto. O plano mantinha isso sem perguntar, e ainda mudava uma regra: o dia que **não** é o
principal passa a ser cancelado só com o motivo, sem devolução (hoje a tela dele aceita uma
devolução), porque o dinheiro do grupo é um só e mora no principal. Hoje o caso é raro — 7 grupos
em toda a história e um só com dias no futuro (o EducaManto de 03/10, com 2 dias agrupados) —, mas
a calculadora com dias adicionais (D5, item 3b) vai transformar toda venda de vários dias num
grupo. Vale saber também: quando a cliente cancela **só um** dos dias e recebe parte do dinheiro de
volta, as opções A e B não têm lugar certo para essa devolução — lançada à mão em Gastos Extras
ela aparece como gasto na DRE (o mesmo defeito do "−600") e a comissão não acompanha.

**Recomendado:** Opção A nesta entrega — há um grupo só com dias no futuro, e esta já é a maior
entrega da onda 1. O cancelamento "de todos os dias juntos" e o de "um dia só com devolução"
(opções B e C) entram junto da calculadora de vários dias (3b), que é quem torna o caso comum. A
tela de cancelar já explica o caminho de hoje (soltar os dias no painel "Grupo comercial" e
cancelar o principal).

| Opção | Descrição |
|---|---|
| A | Como hoje: o principal só cancela depois de soltar os outros dias (a tela já explica como); cada dia solto é cancelado (ou excluído) à parte. O dia que não é o principal cancela só com o motivo, sem dinheiro. A pergunta volta quando a 3b entrar. |
| B | Cancelar o principal cancela todos os dias juntos, numa confirmação só: a devolução, o retido e a comissão são os da venda, e os outros dias ficam cancelados sem dinheiro. Um dia que não é o principal continua podendo ser cancelado sozinho, só com o motivo. |
| C | B, e cancelar um dia sozinho também aceita devolver parte do que a cliente pagou: o valor da venda diminui, e o retido e a comissão acompanham. É regra nova e a maior das três. |

**Resposta do dono:** C — "Pode-se cancelar todos os dias ou apenas alguns. De qualquer forma, não necessariamente deve-se ter que desagrupar para cancelar. Ou seja, resposta C." *(06/10/2026)*

**Leitura:** cancelar o principal cancela todos os dias juntos, sem desagrupar; cancelar um dia sozinho também aceita devolver parte do que a cliente pagou (a venda diminui, retido e comissão acompanham). Responde também a 3b-Q6 (a mesma decisão).

**Consequência no plano:** seção 4, subseção "Venda de vários dias" (laço dos dias, regime `dia`, `venda_nova`, custo do grupo sem o dia cancelado; sai a recusa do líder, `cancel_ops.py:289-292`); contratos; cenários 37–42; premissas da seção 8; 3b e 2a na seção 9; abriu a **Q5** (cancelar só o 1º dia).

### Q2 — O que ainda falta pagar de um evento cancelado e está preso à data em que ele aconteceria — o BV combinado com o parceiro e a comissão EducaManto do responsável — é pago na data original do evento, ou logo depois do cancelamento?

**Por que importa:** a devolução à cliente entra na Planilha de Pagamentos do mês do
cancelamento, e o desconto (ou acerto) de comissão já paga cai no próximo repasse do vendedor.
Duas coisas, porém, continuam presas à data de um evento que não vai acontecer: (1) o BV que você
negociar com o parceiro no cancelamento aparece na Planilha do **mês do evento** — é por essa data
que a Planilha lista todo BV; (2) a comissão EducaManto ainda não paga só entra no repasse
**depois da data do evento**, porque a regra dela é "só se paga depois de realizado". Se o evento
era para daqui a três meses, o parceiro e o responsável esperam três meses por um dinheiro que a
Manto já reteve — e na DRE os dois já contam no mês do cancelamento (D30). O volume hoje é pequeno
(1 BV em evento futuro; 2 comissões EducaManto a pagar, de eventos de 03/10 e 07/10), mas o BV
cresce quando o BV do orçamento passar a chegar ao evento (item 3a). A pesquisa tinha decidido
"fica onde está" só para a comissão EducaManto, e pediu para avisar você; o BV tem o mesmo
problema e não tinha sido levantado.

**Recomendado:** Opção A — ficam na data original. Não muda nada do que existe, e quem paga pode
adiantar à mão (abrir a Planilha do mês correspondente e pagar o item). A opção B é pequena — uma
regra a mais na Planilha e outra na comissão EducaManto — se você preferir que o sistema traga os
dois para perto do cancelamento.

| Opção | Descrição |
|---|---|
| A | Ficam onde estão: o BV negociado na Planilha do mês em que o evento aconteceria; a comissão EducaManto no repasse seguinte à data do evento. Quem paga pode adiantar à mão. |
| B | Os dois vêm para o cancelamento: o BV negociado aparece na Planilha do mês do cancelamento, e a comissão EducaManto entra no próximo repasse do responsável. |
| C | Só o BV vem para o mês do cancelamento; a comissão EducaManto continua esperando a data do evento. |
| D | Só a comissão EducaManto vem para o próximo repasse; o BV continua no mês do evento. |

**Resposta do dono:** A, com regra — "Se um evento é cancelado, o BV também é cancelado. A comissão também deve ser cancelada. A não ser que sobre alguma multa contratual. Se sobrar, devemos dividir de forma proporcional. Mas ficam na data original." *(06/10/2026)*

**Leitura:** cancelado o evento, BV e comissão caem; se sobrar multa contratual (o retido), BV e comissão saem proporcionais ao que sobrou, e o que restar a pagar fica na data original do evento (Planilha do mês do evento; comissão EducaManto no repasse seguinte à data).

**Consequência no plano:** o BV deixa de ser campo e vira `bv_do_retido` (seção 4: modelo sem `negotiated_amount`, resumo, `bv_da_planilha`, diálogo, contratos sem `bv_negociado`); BV e comissão EducaManto ficam na data do evento (cenários 11, 16, 17; a linha nova de EducaManto também nasce na data do evento); sem ajuste manual do BV (a Q6 que perguntava isso saiu na conferência de 06/10 — "devemos dividir de forma proporcional" já a responde).

### Q3 — Os dois descontos antigos de comissão que o sistema deu como "pagos" sem descontar de ninguém (R$ 262,39): do que a conferência mostrar que faltou descontar, o valor é abatido à mão no PIX do vendedor, ou o sistema lança o desconto no próximo repasse?

**Por que importa:** são dois eventos apagados do sistema quando a comissão já tinha sido paga —
`(SHOW) PETER PAN + SININHO + CAPITAO GANCHO + CROCODILO` (−R$ 170,00) e `(R&I) GABBY + PANDY +
GATUNO`, o 1244 (−R$ 92,39) —, os dois do mesmo vendedor. A D16 já decidiu o de −R$ 170,00: o
financeiro confere, e ele só entra no repasse se não foi descontado; isso não se reabre. Três
fatos novos desde então: (1) o de −R$ 92,39 nasceu em 17/09 e está na mesma situação — o plano o
trata pela mesma regra da D16; (2) o histórico do sistema mostra que **nenhum dos dois saiu de
repasse nenhum**: o repasse de julho foi pago em 05/08 e o desconto só nasceu em 07/08; o de agosto
foi pago em 09/09 e o desconto nasceu em 17/09; nos dois casos o item da Planilha foi marcado
"pago" de novo (10/08 e 23/09) e o desconto ficou dado como liquidado — se foi abatido, foi por
fora, e só quem pagou sabe; (3) o sistema não tem tela para lançar um desconto de comissão à mão:
"entrar no próximo repasse" hoje é pagar um PIX menor do que a Planilha mostra. Daqui para a
frente isso não se repete — nesta entrega o desconto passa a nascer no próximo repasse aberto, no
cancelamento e na exclusão.

**Recomendado:** Opção A — sem código. São dois lançamentos de um vendedor só: quem fecha a
Planilha confere os dois (a entrega traz a lista pronta) e, do que faltou, abate no PIX do próximo
repasse. O custo é a Planilha desse mês mostrar uma comissão maior do que o PIX que saiu. Um
comando que mexe em comissão já paga é risco maior que o valor.

| Opção | Descrição |
|---|---|
| A | À mão: quem fecha a Planilha confere os dois e, do que não foi descontado, abate no PIX do próximo repasse. O sistema não registra o desconto; a entrega só traz a lista para a conferência. |
| B | Pelo sistema: depois da conferência, um comando com modo de teste (você roda no Shell do Render, como na D15) lança no próximo repasse do vendedor o desconto dos que você confirmar; a Planilha mostra o desconto e bate com o PIX. É uma correção pequena, feita depois da sua resposta. |

**Resposta do dono:** A, com exceção — "Vamos deixar tudo de comissão que foi pago errado no passado para trás e trabalhar daqui para frente. A não ser que deveria ter pago mais e paguei de menos." *(06/10/2026)*

**Leitura:** o que foi pago a mais no passado não se desconta de ninguém, nem à mão; o que foi pago a MENOS se paga a diferença — regra nova, ver a pergunta que ela abriu.

**Consequência no plano:** os estornos 151 e 211 ficam como estão e `listar_estornos_orfaos.py` sai (seções 4, 5 e 8); números do "pago a menos" na seção 3 (R$ 77,00 + R$ 308,88, um vendedor); `listar_comissao_paga_a_menos.py` entra (seção 5, cenário 26); abriu a **Q7** (como achar e pagar a diferença).

*(Crítica de completude, 02/10: a pergunta abaixo é nova — com ela são quatro. O `DUVIDAS.md` e o
resumo do topo ainda dizem três.)*

### Q4 — Um evento que já tem cachê pago ao elenco pode ser cancelado?

**Por que importa:** hoje o sistema deixa cancelar qualquer evento, inclusive um que já aconteceu.
Quando isso acontece, o cachê do elenco daquele evento **sai da Planilha de Pagamentos e da DRE**,
mesmo o que já foi pago — o dinheiro saiu da conta, mas o custo some do relatório do mês do evento.
Com esta entrega o retido passa a entrar como receita no mês do cancelamento, então um evento
realizado e cancelado por engano mostraria a receita retida e nenhum custo de elenco. E cancelar
não tem volta. Você disse em 30/09 que "se foi pago é porque foi realizado" e que a única coisa
paga que pode ter sido cancelada é a comissão do vendedor — mas o sistema não impede o contrário,
e a tela de cancelar hoje só diz "N pessoas escaladas", sem dizer que há cachê pago. Os números:
215 eventos têm cachê já pago (958 cachês, R$ 379.822,50), todos no passado; nenhum evento futuro
tem cachê pago. Quando a cliente de um evento **realizado** recebe dinheiro de volta, isso já tem
lugar sem cancelar: uma "Devolução a cliente" em Gastos Extras, com o evento vivo — a venda, o
cachê e a devolução aparecem os três. Elenco que foi ao local de um evento cancelado em cima da
hora continua como Gasto Extra à parte (o caso 1246), e não entra nesta pergunta.

**Recomendado:** Opção B — é a sua própria regra ("se foi pago é porque foi realizado") escrita no
sistema, custa uma checagem, e evita o único erro desta tela que não dá para desfazer. A mensagem
diz o caminho: "Este evento tem cachê pago ao elenco; para devolver dinheiro à cliente, lance uma
Devolução em Gastos Extras".

| Opção | Descrição |
|---|---|
| A | Como hoje: pode cancelar. A tela de cancelar passa a mostrar em destaque quanto de cachê já foi pago, e avisa que esse custo sai da Planilha e da DRE. |
| B | Não pode: evento com cachê já pago ao elenco não é cancelado (a tela explica e aponta a Devolução em Gastos Extras). Evento marcado "Sumiu do Google" nessa situação só tem a saída "Devolver ao Google". |
| C | Pode cancelar, e o cachê que já foi pago continua contando: fica na Planilha como pago e entra como custo na DRE do mês do evento. É regra nova nas duas telas do financeiro (a nova e a antiga). |

**Resposta do dono:** B, com regra nova — "Não. Mas um evento cancelado em cima da hora pode ter cachês a serem pagos em formato de multa." *(06/10/2026)*

**Leitura:** evento com cachê já pago ao elenco não se cancela; e o cancelamento em cima da hora pode gerar cachê a pagar ao elenco, como multa — regra nova, ver a pergunta que ela abriu.

**Consequência no plano:** recusa `cache_pago` com uma função só, que a 2a importa (seção 4, contratos, cenários 33 e 40); multa ao elenco como Gasto Extra "Multa de cancelamento" no mês do cancelamento (seção 4, subseção "Cachê pago e multa ao elenco"; cenário 45); abriu a **Q8** (quem recebe e quanto), a **Q9** (prazo de "em cima da hora") e a **Q10** (a multa mexe na comissão?).

### Q5 — (nasceu da resposta de 06/10) Quando a cliente desiste só do 1º dia de uma venda de vários dias (o dia que guarda a venda) e mantém os outros, o que o sistema faz?

**Por que importa:** você respondeu que se pode cancelar todos os dias ou só alguns, sem
desagrupar, e escolheu a C. Mas a C, como estava escrita, dizia que cancelar o 1º dia cancela
**todos** — e "só alguns" pode incluir o 1º dia; as duas leituras não cabem juntas, por isso a
pergunta. Cancelar um dia que não é o 1º é simples: o dia sai da agenda, a venda diminui e a
comissão acompanha. Mas o 1º dia é onde mora tudo da venda — o valor, o vendedor, os comprovantes
da cliente, a comissão (inclusive a já paga), o BV, as parcelas, a nota e o contrato. Se ele for
cancelado como os outros, a venda inteira sai dos relatórios (evento cancelado não conta), mesmo
com os outros dias acontecendo. Hoje o caso é raro — 4 vendas de vários dias em quatro meses,
nenhuma cancelada —, mas com os dias adicionais da calculadora (3b) toda venda de vários dias vira
um grupo assim.

**Recomendado:** Opção B — é o que "cancelar só alguns dias" pede ao pé da letra, e nada se perde:
o sistema passa a venda para o próximo dia que continua de pé, como se ele tivesse sido o 1º desde
o começo, e cancela o antigo 1º dia como um dia qualquer. Custa de 15 a 20 tarefas e mexe em
dinheiro já lançado (comprovantes e comissão mudam de dia, sem mudar de valor nem de data), por
isso entra com uma prova de "soma antes = soma depois". Se preferir uma entrega menor, a A resolve
o caso raro com o que já existe, ao custo de um remarcar à mão.

| Opção | Descrição |
|---|---|
| A | Nesta entrega o 1º dia não se cancela sozinho: a tela explica que ele guarda a venda e indica o caminho — remarcar o 1º dia (data, horário e personagens) para o lugar de um dos dias que ficam e cancelar esse outro dia. O dinheiro não muda de lugar; o elenco do 1º dia recebe aviso de alteração, não de cancelamento. |
| B | O sistema passa a venda para o próximo dia que fica — ele vira o 1º dia do grupo, e valor, vendedor, comprovantes, comissão, BV, parcelas, nota e contrato vão junto, com os mesmos valores e datas — e cancela o antigo 1º dia como um dia qualquer, com a venda diminuindo. |
| C | Não se cancela só o 1º dia: ou se cancelam todos os dias, ou o Superadmin cancela tudo e cria de novo os dias que ficam como uma venda nova (o dinheiro já recebido fica no cancelado). |

**Resposta do dono:** B — "b" *(06/10/2026, segunda rodada)*

**Leitura:** ao cancelar só o 1º dia, a venda (valor, vendedor, comprovantes, comissão, BV, parcelas, nota e contrato) passa para o próximo dia que fica, com os mesmos valores e datas, e o antigo 1º dia é cancelado como um dia qualquer, com a venda diminuindo.

**Consequência no plano:** seção 2 (o mapa do que pendura no principal) e seção 4, "Venda de vários dias" (`group_ops.passar_venda`: o que muda de dono e o que fica com o dia, linha a linha, sem apagar e recriar; dia que recebe = o vivo mais cedo; comissão própria do novo principal fora da conta; validar tudo antes de mover); contratos (`alcance`, `novo_principal_id`, `proximo_principal`, 409 `grupo_mudou`); diálogo; cenários 42 a 42e; premissas; seções 9 e 10. "Com os mesmos valores e datas" vale também para a data da comissão EducaManto a pagar, que o sincronismo trocaria pela do novo 1º dia: a passagem a marca para ela ficar (conferência da segunda rodada). O mês da DRE e o da Planilha do BV quando o dia seguinte cai noutro mês — eles seguem a data do evento que guarda a venda, não uma data da venda — não estão nas palavras da resposta: abriu a **Q13**. O ensaio do antigo 1º dia cai com ele, como em todo dia cancelado (1c-Q3); a Q14 que perguntava isso saiu na conferência.

### Q7 — (nasceu da resposta de 06/10) Como achar e pagar a comissão que foi paga a menos no passado, e o sistema passa a acertar sozinho quando a venda muda depois de a comissão ter sido paga?

**Por que importa:** você decidiu que o pago errado de comissão fica para trás, "a não ser que
deveria ter pago mais e paguei de menos". O espelho mostra dois tipos de pago a menos, todos do
mesmo vendedor, R$ 385,88 no total: (1) três eventos em que a venda **subiu depois** de a comissão
ter sido paga — o sistema nunca paga a diferença, porque não mexe em comissão já paga (R$ 22,00,
R$ 18,75 e R$ 36,25 = R$ 77,00); (2) três eventos de maio com venda e sem comissão lançada
(R$ 308,88). A causa do primeiro tipo continua ativa: toda venda que aumenta depois do repasse
repete o caso — e, pela sua exceção, esse pago a menos novo também se paga; com A ou B ele só
aparece quando alguém roda a lista de novo. E não existe tela nem botão para lançar comissão à mão — pagar "à parte" é um PIX
que a Planilha não mostra. A conta é a de hoje (taxa do evento ou a padrão, 2,5%) e precisa da
sua conferência antes de virar pagamento; os números são do espelho de 01/10 e serão recontados
em produção.

**Recomendado:** Opção B — a lista sai pronta, você confere, e o que aprovar entra no próximo
repasse de cada vendedor como um acerto que a Planilha mostra, batendo com o PIX (a A não garante
isso). Para os três de maio sem comissão basta abrir e salvar a aba Comercial: a comissão nasce no
mês corrente. Acertar sozinho daqui para frente (C) é regra nova para toda venda, não só para o
cancelamento, e tem um par que você ainda não decidiu — a venda que **diminui** depois do repasse
desconta do vendedor? —, por isso fica melhor como pedido próprio; até lá, a lista roda de novo
a cada fechamento da Planilha (só leitura; o `--execute` lança só diferença ainda não lançada).

| Opção | Descrição |
|---|---|
| A | À mão: a entrega traz a lista (evento, vendedor, pago, devido hoje, diferença); quem fecha a Planilha paga a diferença por PIX à parte. O sistema não registra o pagamento. |
| B | Pelo sistema, uma vez: depois da sua conferência, um comando com modo de teste (você roda no Shell do Render, como na D15) lança a diferença aprovada no próximo repasse de cada vendedor; a Planilha mostra e bate com o PIX. Os três de maio, salvando a aba Comercial. |
| C | B, e daqui para frente o sistema acerta sozinho: venda que sobe depois da comissão paga gera a diferença no próximo repasse, e a que desce gera desconto, como no cancelamento. |

**Resposta do dono:** nenhuma das três para o passado — "Como é pouco valor, podemos deixar esse passado quieto e pensar em como será daqui pra frente." *(06/10/2026, segunda rodada)*

**Leitura:** o pago a menos do passado (R$ 385,88 no espelho, e o que a produção mostrar) fica quieto: sem lista, sem acerto, sem lançamento — e isso vale também para a exceção "pago a menos" da Q3, no passado. Daqui para frente, o que acontece quando a venda muda depois de a comissão ter sido paga ainda é decisão — ver a pergunta que esta resposta abriu.

**Consequência no plano:** sai tudo do passado — o `listar_comissao_paga_a_menos.py` que a Q3 tinha posto (seção 5), a lista na contagem do dia do deploy e o `--execute` (seção 10), a fase 8 "Pago a menos" (seção 10), o cenário 26 (vira a prova de que nenhuma linha do passado muda) e o cenário 10 com os eventos 62, 69 e 203 (vira evento semeado); os números da seção 3 ficam só como contexto. Abriu a **Q12** (daqui para frente).

### Q8 — (nasceu da resposta de 06/10) No cancelamento em cima da hora, quem decide quais artistas recebem cachê de multa e quanto cada um recebe?

**Por que importa:** você disse que um evento cancelado em cima da hora pode ter cachês a pagar
como multa. Hoje o cachê de evento cancelado sai da Planilha (ninguém trabalhou), e a multa é
lançada à mão em Gastos Extras — foi assim no caso de setembro (três gastos "Outros", com o nome e
o PIX de cada artista). O plano põe na janela de cancelar uma linha por artista escalado, com o
cachê da vaga ao lado; o valor vai à Planilha do mês do cancelamento, pelo PIX do cadastro do
artista, e entra como custo na DRE do mesmo mês. Falta saber quem diz quanto.

**Recomendado:** Opção A — a multa depende do contrato com a cliente e do quanto cada artista já
se mobilizou; um padrão automático erraria nos dois sentidos, e o campo vazio obriga a decidir
artista por artista, no mesmo ato do cancelamento.

| Opção | Descrição |
|---|---|
| A | Quem cancela (o Superadmin) informa, artista por artista, quanto cada um recebe; o cachê da vaga aparece ao lado só como referência; vazio = sem multa. |
| B | O sistema já sugere o cachê inteiro de cada artista que aceitou o convite; o Superadmin pode diminuir ou zerar. |
| C | O sistema sugere um percentual fixo do cachê (definido em Configurações, por exemplo 50%) para quem aceitou; o Superadmin pode mudar. |
| D | A multa não entra no cancelamento: continua lançada à mão em Gastos Extras, como no caso de setembro. |

**Resposta do dono:** A — "A" *(06/10/2026, segunda rodada)*

**Leitura:** quem cancela (o Superadmin) informa, artista por artista, quanto cada um recebe de multa; o cachê da vaga aparece ao lado só como referência; vazio = sem multa.

**Consequência no plano:** seção 4, "Cachê pago e multa ao elenco" (sem sugestão de valor; a lista é a dos escalados que recebem o e-mail), diálogo, cenário 45.

### Q9 — (nasceu da resposta de 06/10) Existe um prazo que define "cancelamento em cima da hora", a partir do qual o elenco pode receber a multa?

**Por que importa:** o sistema pode mostrar o espaço da multa em todo cancelamento de evento com
elenco escalado, ou só quando faltam poucos dias para o evento. Um prazo fixo deixa a regra igual
para todos; sem prazo, quem cancela decide caso a caso. Hoje há 34 eventos futuros com elenco
escalado (108 escalações).

**Recomendado:** Opção A — o "em cima da hora" muda com o tipo de evento (festa, show, viagem) e
quem cancela sabe; o sistema mostra quantos dias faltavam, ao lado, sem esconder nada. Um prazo
fixo esconderia a multa justamente no caso que foge da regra.

| Opção | Descrição |
|---|---|
| A | Sem prazo no sistema: o espaço da multa aparece em todo cancelamento com elenco escalado, com "faltavam N dias para o evento" ao lado; quem cancela decide. |
| B | Prazo fixo em Configurações (por exemplo, 7 dias antes): o espaço da multa só aparece dentro do prazo. |
| C | Prazo fixo que só muda o destaque: dentro do prazo o espaço da multa vem aberto e em evidência; fora dele, recolhido, mas disponível. |

**Resposta do dono:** A — "A" *(06/10/2026, segunda rodada)*

**Leitura:** sem prazo no sistema: o espaço da multa aparece em todo cancelamento com elenco escalado, com "faltavam N dias para o evento" ao lado; quem cancela decide.

**Consequência no plano:** `faltam_dias` no impacto (e por dia no grupo), contado pelo servidor no fuso de São Paulo (seção 4, contratos e diálogo); nenhuma configuração nova; cenário 45 com evento a 60 e a 2 dias.

### Q10 — (nasceu da resposta de 06/10) A multa paga ao elenco diminui a comissão do vendedor e o BV do parceiro do evento cancelado?

**Por que importa:** pelas suas regras, comissão e BV do cancelado são a mesma proporção do que a
Manto reteve (o que a cliente pagou menos o que foi devolvido). A multa ao elenco é dinheiro que
sai depois: entra como custo na DRE do mês do cancelamento, ao lado do retido. A pergunta é se ela
também diminui a base da comissão e do BV. Na comissão comum o cachê nunca entra na conta (é % da
venda); na comissão EducaManto entra (é % do lucro: venda − BV − cachês), e o cachê de todo o
elenco escalado já está descontado da comissão cheia que o cancelamento congela. Exemplo: venda
R$ 2.000, BV R$ 200, retido R$ 400, multa R$ 150 — pela A, comissão R$ 18 e BV R$ 40; pela B,
comissão R$ 11,25 e BV R$ 25.

**Recomendado:** Opção A — a comissão comum nunca olhou o custo do elenco, e a EducaManto já
desconta o cachê inteiro dos escalados; descontar a multa de novo cobraria duas vezes do
responsável. A multa aparece como custo na DRE do mesmo mês, e o resultado do evento fica certo.

| Opção | Descrição |
|---|---|
| A | Não: comissão e BV seguem a proporção do retido; a multa é só custo na DRE e pagamento na Planilha. |
| B | Sim, nos dois: a base passa a ser o retido menos a multa ao elenco (comissão e BV menores). |
| C | Só na comissão do vendedor: o BV do parceiro continua na proporção do retido. |

**Resposta do dono:** A — "A" *(06/10/2026, segunda rodada)*

**Leitura:** a multa ao elenco não diminui a comissão nem o BV: os dois seguem a proporção do retido; a multa é só custo na DRE e pagamento na Planilha.

**Consequência no plano:** nada muda no cálculo (a conta da comissão e do BV do retido não vê a multa); seção 4 diz isso, e o cenário 45 confere comissão 18 e BV 40 com a multa lançada.

### Q11 — (nasceu da resposta de 06/10) Quando um evento é cancelado, quem o sistema avisa e por onde?

**Por que importa:** você pediu que o cancelamento do show avise "a pessoa responsável por marcar
o ensaio" e "os artistas já escalados". Três fatos: (1) o sistema **não guarda quem marcou cada
ensaio** — nem o marcado pela plataforma nem o que veio do Google têm autor; quem pode marcar é a
equipe de Ensaio, o Casting e o Superadmin, e há 2 pessoas ativas com o papel Ensaio — o plano lê
"quem marcou" como essa equipe; (2) o artista não tem sino no portal: o que existe para ele é o
e-mail "Sua participação neste evento foi cancelada", que o casting já manda quando tira alguém da
vaga (no portal o evento cancelado só some); a equipe interna tem o sino do sistema e já recebe
por e-mail o alerta de "precisa de ensaio"; (3) a resposta veio na pergunta do ensaio e não diz se
o artista de um evento cancelado **sem** ensaio também é avisado — hoje quem avisa o elenco é a
produção, pelo WhatsApp (D24). Números: 16 shows futuros com ensaio (12 com elenco, 42
escalações); 34 eventos futuros com elenco (54 pessoas, todas com e-mail).

**Recomendado:** Opção B — o artista escalado é o mesmo com ou sem ensaio, e o e-mail já existe;
a equipe de Ensaio só precisa saber quando havia ensaio, e o sino é o canal interno do sistema (não
enche a caixa de e-mail de quem usa o sistema o dia todo). Quem recusou o convite não recebe.

| Opção | Descrição |
|---|---|
| A | Só quando o show tinha ensaio: a equipe de Ensaio pelo sino e os artistas escalados por e-mail. Evento cancelado sem ensaio: o sistema não avisa ninguém (a produção avisa no WhatsApp, como hoje). |
| B | Em todo cancelamento, os artistas escalados recebem o e-mail; a equipe de Ensaio recebe o sino só quando havia ensaio marcado. |
| C | B, e a equipe de Ensaio também recebe e-mail (como no alerta de "precisa de ensaio"). |
| D | B, e o sistema passa a guardar quem marcou cada ensaio, para avisar só essa pessoa (a equipe inteira quando o autor não for conhecido — todos os ensaios de hoje). |

**Resposta do dono:** B — "B" *(06/10/2026, segunda rodada)*

**Leitura:** em todo cancelamento, os artistas escalados recebem o e-mail (o que já existe); a equipe de Ensaio recebe o sino só quando havia ensaio marcado. Quem recusou o convite não recebe.

**Consequência no plano:** seção 4, "Ensaio do show cancelado e aviso" (decidido; o autor do ensaio não passa a ser gravado — sai da premissa e da lista de dívidas), contratos, diálogo, `notificacoes_ops` na seção 5, cenário 44; o e-mail segue calado fora da produção pela trava que já existe (Princípio XIV).

### Q12 — (nasceu da resposta de 06/10, segunda rodada) Daqui para frente, quando a venda de um evento que continua de pé muda depois de a comissão ter sido paga, o sistema acerta a diferença no próximo repasse?

**Por que importa:** você deixou o passado quieto ("como é pouco valor") e pediu para pensar em
como será daqui para frente. Hoje comissão paga nunca muda: se a venda **sobe** depois do repasse
(valor corrigido, orçamento aplicado de novo, BV que diminui), a diferença nunca é paga — foi
assim que três eventos pagaram R$ 77,00 a menos no espelho; se a venda **desce**, o vendedor fica
com o que recebeu a mais (R$ 6,61 num evento). No cancelamento e no corte de um dia isso já está
decidido — a comissão acompanha, para mais ou para menos, no próximo repasse (D14 e Q1) —; esta
pergunta é sobre o evento que **continua de pé** e muda: valor da venda, taxa, BV (a 3a faz o BV
acompanhar o valor final) e, na EducaManto, o cachê, que entra na conta dela. O caso vai ser
comum: 28 dos 59 eventos futuros com comprovante já têm a comissão paga. Para o passado você
abriu exceção ao pago a menos ("a não ser que deveria ter pago mais e paguei de menos", Q3) e
depois deixou também ele quieto, pelo pouco valor (Q7); na 3a, sobre a comissão paga a mais por
causa do BV, disse "Deixa como está os do passado. Fazemos diferente daqui pra frente." (3a-Q3).
Em qualquer opção que acerta, só conta mudança feita **depois** da entrega: a diferença que já
existe hoje fica quieta, como você decidiu (é parte do custo: o sistema precisa marcar, no dia da
entrega, o que já é passado). Nas que acertam, a diferença vai para quem recebeu a comissão;
trocar o vendedor depois do repasse não move comissão de um para outro. Há
uma pergunta irmã no item do EducaManto, a **2b-Q10** (o tipo do evento muda depois da comissão
paga: quem passa a ter direito recebe?). Lá a comissão muda de **pessoa**, não de valor, e por
isso ela se decide lá; esta não responde aquela, e a 3a (o BV que diminui depois do repasse)
segue esta.

**Recomendado:** Opção B, como **item próprio**, logo depois desta entrega. É a regra da sua
exceção da Q3 — pagar o que ficou devendo — sem tomar de volta, fora de um cancelamento, um pago a
mais que é pouco valor e viraria desconto a cada correção de digitação. Item próprio porque é regra de toda
venda, não do cancelamento: passa por todas as portas por onde a comissão muda (aba Comercial,
orçamento aplicado, BV da 3a, desconto da 3b) e precisa ser conferida em todas; e aproveita a peça
que esta entrega constrói (o acerto que cai no próximo repasse aberto), por isso vem depois dela.
Custo como item próprio: ~20 a 25 tarefas com B ou C, ~10 a 15 com D. Dentro desta entrega, que
já é a maior da onda: +12 a 15 (B), +15 a 20 (C), +8 a 12 (D). Com A, nada.

| Opção | Descrição |
|---|---|
| A | Não acerta, como hoje: comissão paga fica como foi paga, para mais e para menos. Só o cancelamento e o corte de um dia acertam (já decidido). Fica registrado como limitação conhecida. |
| B | Acerta só para mais: se a venda sobe depois da comissão paga, a diferença entra no próximo repasse do vendedor, à vista na Planilha; se desce, ninguém devolve nada (o pago a mais fica, como o do passado). |
| C | Acerta para mais e para menos, como no cancelamento: a venda que sobe paga a diferença; a que desce desconta no próximo repasse. |
| D | Não acerta sozinho: ao fechar a Planilha do mês aparece a lista das diferenças nascidas no mês (evento, vendedor, pago, devido hoje), e quem paga decide caso a caso, por PIX à parte — o sistema não registra esse pagamento, e a Planilha não o mostra. |

**Resposta do dono:** B (o recomendado) — "sim" *(13/10/2026)*

**Leitura:** daqui para frente o sistema acerta: se a venda sobe depois da comissão paga, a diferença entra no próximo repasse do vendedor, à vista na Planilha. Li o "sim" como a opção recomendada (B: só para mais, como item próprio logo depois desta entrega); se a intenção era também descontar quando a venda desce (C), é só dizer.

**Consequência no plano:** nada desta pergunta entra nesta entrega — vira o item **1e** (plano `docs/backlog/1e-comissao-acompanha-a-venda.md`), que sobe logo depois desta. Saíram daqui a fase 8 condicional e o cenário 46 (seção 10 e seção 6), o "até ~252" do tamanho e os "conforme a Q12" das seções 2, 4 e 8; a regra de hoje (`comissoes_ops.py:865`: comissão paga não muda quando a venda viva muda) continua valendo **até a 1e subir**, e entra no `docs/05` como dívida com dono (a 1e). O que esta entrega constrói e a 1e reaproveita está na seção 9 ("1e").

### Q13 — (nasceu da resposta de 06/10, segunda rodada) Quando só o 1º dia é cancelado e a venda passa para um dia que cai em outro mês, a venda conta no mês do novo 1º dia ou continua no mês do dia cancelado?

**Por que importa:** o sistema põe a venda inteira de vários dias no mês do dia que a guarda: na
DRE, a receita, o imposto da nota, o BV, o cachê de **todos** os dias e a comissão; na Planilha, o
BV daquele mês. Você escolheu passar a venda "com os mesmos valores e datas": as datas que a venda
tem — da venda, das parcelas, das notas, dos comprovantes e das linhas de comissão (o ciclo da
comissão do vendedor e a data da comissão EducaManto a pagar, que a passagem marca para a
atualização automática não trocar) — não mudam. Mas o **mês** em que ela conta na DRE e o do BV na
Planilha não são datas da venda: seguem a data do dia que a guarda. Se o 1º dia era 31/10 e o
próximo que fica é 01/11, a venda inteira sai da DRE de outubro e vai para a de novembro, e o BV
vai para a Planilha de novembro. Hoje nenhum dos 7 grupos tem dias em meses diferentes; com os
dias adicionais da calculadora (3b), toda venda de fim de mês pode ter. É o mesmo que já acontece
quando alguém remarca o 1º dia para outro mês. Nas duas opções a comissão EducaManto a pagar fica
com a data que tinha (a do dia cancelado) e sai no repasse dela, mesmo que os dias que ficam caiam
no mês seguinte — é o "mesmas datas" da sua resposta.

**Recomendado:** Opção A — é a regra de hoje (a venda conta no mês em que o evento acontece), o
dia cancelado não vai mais acontecer, e não custa nada. A B pede uma data guardada na venda e
lida pelas duas telas da DRE (a nova e a antiga) e pela Planilha do BV — regra nova em três
lugares, +8 a 12 tarefas, mexendo na DRE antiga que a pausa da remoção do Jinja manda não tocar.

| Opção | Descrição |
|---|---|
| A | Vai para o mês do novo 1º dia: receita, imposto, BV, cachês e comissão na DRE desse mês; o BV na Planilha desse mês. Como hoje, quando se remarca o 1º dia. |
| B | Fica no mês do dia cancelado: a venda guarda o mês em que contava, e a DRE e a Planilha do BV passam a lê-lo, mesmo com os dias acontecendo no mês seguinte. |

**Resposta do dono:** parcial — "A data importante para a comissão segue sendo a data de venda, não a data de realização do evento." *(13/10/2026)*

**Leitura:** passar a venda para outro dia não muda a data de venda, e a comissão (e o mês em que ela conta para o vendedor) segue a data de venda — nada muda para a comissão. A resposta não diz em que mês a **receita** do evento entra na DRE quando o 1º dia é cortado e o próximo cai em outro mês — isso virou a confirmação que esta resposta abriu.

**Consequência no plano:** a parte da comissão já era o desenho (a passagem não muda a data de venda, e o ciclo da comissão comum segue a data de venda; a EducaManto a pagar guarda a data dela — seção 4, "Venda de vários dias") e agora está nas palavras do dono, nas seções 4 e 8 e no cenário 42c. O mês da receita na DRE e o do BV na Planilha viraram a **Q15** (abaixo; a Q14 não foi reaproveitada), respondida A na quarta rodada (o mês do novo 1º dia).

### Q15 — (nasceu da resposta de 13/10) Quando só o 1º dia é cancelado e o próximo dia que fica cai em outro mês, a receita do evento vai para a DRE do mês do novo 1º dia ou fica no mês do dia cortado?

**Por que importa:** você respondeu que, para a comissão, a data que importa é a data de venda —
e é assim que fica: passar a venda a outro dia não muda a data de venda, então o vendedor recebe
no mesmo repasse em que receberia, e a comissão EducaManto a pagar mantém a data que tinha. Falta
a DRE, que segue outra régua: ela mostra cada venda no mês em que o **evento acontece**, não no
mês em que foi vendida (uma venda fechada em julho para uma festa de outubro aparece na DRE de
outubro, e a comissão dela é paga no repasse de agosto). As duas réguas já convivem hoje e
continuam convivendo — a data de venda diz **quando o vendedor recebe**; a data do evento diz **em
que mês o resultado aparece**. A dúvida é só o caso do corte: se o 1º dia era 31/10 e o próximo
que fica é 01/11, a venda inteira — receita, imposto da nota, BV, cachês de todos os dias e a
comissão como custo — sai da DRE de outubro e vai para a de novembro, e o BV vai para a Planilha
de novembro. Hoje nenhum dos 7 grupos tem dias em meses diferentes; com os dias adicionais da
calculadora (3b), toda venda de fim de mês pode ter. É o mesmo que já acontece quando alguém
remarca o 1º dia para outro mês.

**Recomendado:** Opção A — é a regra de hoje da DRE, o dia cortado não vai mais acontecer, e não
custa nada; a comissão do vendedor não muda em nenhuma opção. A B pede uma data guardada na venda
e lida pelas duas DREs (a nova e a antiga, que a pausa da remoção do Jinja manda não tocar) e pela
Planilha do BV: +8 a 12 tarefas. A C muda a DRE de todos os eventos, não só deste caso — é pedido
próprio, não cabe nesta entrega.

| Opção | Descrição |
|---|---|
| A | Vai para o mês do novo 1º dia: receita, imposto, BV, cachês e a comissão como custo na DRE desse mês; o BV na Planilha desse mês. Como hoje, quando se remarca o 1º dia. O vendedor recebe no mesmo repasse (data de venda). |
| B | Fica no mês do dia cortado: a venda guarda o mês em que contava, e as duas DREs e a Planilha do BV passam a lê-lo, mesmo com os dias acontecendo no mês seguinte. O vendedor recebe no mesmo repasse (data de venda). |
| C | A DRE passa a mostrar toda venda no mês da data de venda, e não no do evento — regra nova para a DRE inteira, todos os eventos. Pedido próprio, depois desta entrega; até lá, vale a A. |

**Resposta do dono:** A — "DRE do mês novo." *(13/10/2026, quarta rodada)*

**Leitura:** quando só o 1º dia é cortado e o próximo cai em outro mês, receita, imposto, BV, cachês e a comissão como custo vão para a DRE do mês do novo 1º dia, e o BV para a Planilha desse mês; o vendedor recebe no repasse da data de venda (1b-Q13).

**Consequência no plano:** era o desenho (a regra de competência de hoje) — sem custo e sem data nova guardada na venda; saíram as condicionais de B e C nas seções 4 ("Venda de vários dias" e docs/04), 6 (cenário 42c, agora com a resposta fixa), 8 (premissa da passagem), 9 (bullets da 3b e da 2b) e 10 (fase 8, clarify e tamanho).

### Q16 — (nasceu da revisão de 13/10, quarta rodada) Quando o Superadmin troca o vendedor de um evento cancelado e o vendedor antigo já recebeu a comissão, o que acontece com o que ele recebeu?

**Por que importa:** você respondeu "Pode mexer sim" à 1c-Q11, e a opção diz que, trocado o
vendedor do cancelado, "o retido e a comissão do retido passam ao novo vendedor". Quando a
comissão ainda não foi paga, isso fecha: a comissão a pagar sai do antigo e vai para o novo.
Falta o caso em que o antigo **já recebeu**. Exemplo: venda R$ 2.000, comissão cheia R$ 90 paga
ao vendedor A no repasse; a cliente cancela e a Manto retém R$ 400 — a comissão do retido é
R$ 18, e o cancelamento já desconta R$ 72 no próximo repasse de A (a regra do cancelamento, D14).
Depois o Superadmin troca o vendedor para B. Os R$ 18 que ficaram com A saem dele? Dois
sinais seus puxam para lados diferentes: no **cancelamento**, comissão paga a mais é descontada
no próximo repasse (D14, mantida na 1b-Q12: "para mais ou para menos"); na **venda viva**, a que
desce não desconta (1b-Q12 = B) e "trocar o vendedor depois do repasse não move comissão de um
para outro" (o "Por que importa" da 1b-Q12, que acompanha a opção que você aceitou). Vale
também para a troca para alguém que **não recebe comissão**: com A, o antigo devolve e ninguém
recebe. Hoje não há nenhum cancelado; a troca de vendedor em cancelado deve ser rara (só o
Superadmin a faz, 1c-Q8 = A). O retido muda de vendedor no Dashboard Comercial em qualquer opção.

**Recomendado:** Opção A — é a leitura ao pé da letra de "passam ao novo vendedor" (o novo
recebe a comissão do retido inteira) e é a régua que você já deu ao cancelado (D14: o pago a
mais desconta no próximo repasse); a Manto paga a comissão uma vez só. É o que a entrega desenha
até a sua resposta. A B segue a régua da venda viva (ninguém devolve, o novo só recebe o que
faltava — no exemplo, nada) e é um pouco menor (−2 a 3 tarefas: sai a conta por vendedor). A C
paga a mesma comissão duas vezes.

| Opção | Descrição |
|---|---|
| A | O antigo devolve o que recebeu da comissão do retido — desconto no próximo repasse dele — e o novo recebe a comissão do retido inteira no próximo repasse dele. No exemplo: A fica com 0, B recebe R$ 18. |
| B | O antigo fica com o que já recebeu; o novo recebe só o que ainda faltava pagar da comissão do retido. No exemplo: A fica com R$ 18, B não recebe nada; se nada tinha sido pago a A, B recebe os R$ 18. |
| C | O antigo fica com o que recebeu e o novo também recebe a comissão do retido inteira (a Manto paga duas vezes). No exemplo: A fica com R$ 18 e B recebe R$ 18. |

**Resposta do dono:** A — "Deve gerar um saldo negativo em uma comissão futura desse vendedor. Por isso é importante ser tudo bem auditado pela tela das comissões." *(13/10/2026, quinta rodada)*

**Leitura:** o vendedor antigo devolve o que recebeu, como saldo negativo (desconto) numa comissão futura dele; o novo recebe a comissão do retido inteira. E tudo tem de aparecer, auditável, na tela de Comissões (o item 1e).

**Consequência no plano:** o desenho já era a A — saem os condicionais (cabeçalho, seções 1, 4, 6, 8, 9 e 10); o desconto do antigo é a linha negativa no primeiro repasse aberto dele (seção 4, `comissoes_ops.py`), e toda linha de ajuste passa a gravar evento, valor, a paga que acerta e o **motivo** em palavras do dono, para a tela de Comissões do 1e mostrar (seção 4, "O que cada linha grava"; cenário 16c ganha a varredura). Tamanho igual.

### Q17 — (nasceu da revisão de 13/10, quarta rodada) Quando o Superadmin corrige a taxa de comissão de um evento cancelado (ou a data de venda, que muda a taxa), a comissão do retido já paga também muda — para mais e para menos?

**Por que importa:** você decidiu que só o Superadmin mexe nos dados de venda do cancelado, e a
taxa estava na lista ("valor e taxa", 1c-Q8). E decidiu, sobre a comissão, que "a taxa nunca
gera diferença" e que a taxa de cada evento é a que valia na data de venda (1e-Q2). A entrega
congela no cancelamento essa taxa — a da data de venda — e mudar a taxa padrão depois não mexe em
cancelado nenhum; isso está fechado. O que suas palavras não fecham é a **correção** da taxa no
próprio cancelado: um evento com taxa própria digitada errada, ou uma data de venda corrigida
que cai em outra taxa. A entrega desenha que a correção refaz a comissão do retido para mais
**e para menos**, como toda correção do cancelado (comprovante, devolução, valor — D14 e D36):
taxa que sobe paga a diferença no próximo repasse; taxa que desce desconta. Mas "a taxa nunca
gera diferença" (1e-Q2) e "a que desce não desconta" (1b-Q12) podem ser lidas como valendo
também aqui. Exemplo: retido R$ 400 de venda R$ 2.000, comissão do retido R$ 10 a 2,5%, já
paga; corrigida para 3%, passa a R$ 12. Hoje nenhum evento tem taxa própria (0 de 247 com
venda) e não há nenhum cancelado.

**Recomendado:** Opção A — corrigir a taxa do cancelado é consertar um erro de digitação, e o
cancelado já acerta para mais e para menos em toda correção (D14, D36); o "taxa nunca gera
diferença" da 1e-Q2 foi escolhido para a venda viva depois do repasse e para a mudança da taxa
padrão, e essa no cancelado já não entra (fica congelada). É o que a entrega desenha até a sua
resposta, sem custo. A B e a C pedem guardar com que taxa cada parte foi paga — sem isso, a
próxima correção de comprovante refaria a conta com a taxa nova e geraria a diferença do mesmo
jeito: +3 a 5 tarefas.

| Opção | Descrição |
|---|---|
| A | Refaz para mais e para menos, como toda correção do cancelado: subiu, o vendedor recebe a diferença no próximo repasse; desceu, desconta. No exemplo: +R$ 2. |
| B | Só para mais, como a venda viva (1b-Q12): subiu, recebe a diferença; desceu, o que já foi pago fica. |
| C | A taxa nunca gera diferença, também no cancelado: a taxa corrigida vale só para a parte da comissão do retido ainda não paga; a paga fica como foi paga, nos dois sentidos. |

**Resposta do dono:** A — "Sim." *(13/10/2026, quinta rodada)*

**Leitura:** corrigir a taxa (ou a data de venda) do cancelado refaz a comissão do retido para mais e para menos: subiu, o vendedor recebe a diferença no próximo repasse; desceu, desconta.

**Consequência no plano:** o desenho já era a A — saem os condicionais (cabeçalho, seções 1, 4 — "A taxa é a da data de venda" e "O que recongela" —, 6, 8, 9 e 10); o cenário 16b ganha a variante da taxa descendo e a da data de venda corrigida; nada guarda com que taxa cada parte foi paga. Tamanho igual.

### Q18 — Num show EducaManto de vários dias, quando a cliente desiste só do 1º dia e o próximo dia que fica cai em outro mês, a comissão EducaManto ainda não paga fica no repasse da data do dia cortado ou passa ao repasse da data do novo 1º dia? (nasceu da resposta de 13/10, quinta rodada — 1e-Q6)

**Por que importa:** em 06/10 você escolheu passar a venda ao próximo dia "com os mesmos valores
e datas" (Q5 = B), e em 13/10 disse que "a data importante para a comissão segue sendo a data de
venda, não a data de realização do evento" (Q13). Com isso a entrega guarda a data da comissão
EducaManto a pagar: ela fica na data do dia cortado. Agora você disse, para o EducaManto, o
contrário: "se um evento EducaManto foi realizado dia 1/10, a comissão desse evento […] deverá
ser paga no dia 5 do mês seguinte" (1e-Q6) — no EducaManto manda a data de **realização**. No
corte do 1º dia, o dia cortado não vai mais acontecer; o show se realiza no novo 1º dia.
Exemplo: musical de 31/10 e 01/11, a cliente desiste do dia 31/10. Guardando a data, a comissão
do responsável entra no repasse de 05/11 — o de outubro, mês em que o show não aconteceu (ele
acontece em 01/11, e pela sua regra seria pago em 05/12); passando à data nova, entra no de
05/12. *(Conferência da quinta rodada: o texto dizia que o repasse de 05/11 vinha "antes de o
show acontecer" — não vem, o show é em 01/11; corrigido aqui e na opção B.)* A
receita já vai à DRE de novembro (Q15 = A). A comissão de vendedor comum não muda em nenhuma
opção (segue a data de venda). Hoje nenhum grupo de vários dias EducaManto cruza o mês no
espelho, e há duas comissões EducaManto a pagar.

**Recomendado:** Opção A — é a sua regra mais nova, dita para o EducaManto, e a própria regra de
hoje (o sistema já põe a comissão EducaManto na data do evento a cada abertura de Comissões e da
Planilha); fica no mesmo mês da receita na DRE (Q15 = A); e é menor: some a "marca" que a entrega
criaria só para segurar a data antiga (−1 a 2 tarefas). A B mantém o que a entrega desenhou com as
respostas de 06/10 e da Q13.

| Opção | Descrição |
|---|---|
| A | Passa à data do novo 1º dia (a da realização): no exemplo, repasse de 05/12. A comissão comum não muda. |
| B | Fica na data do dia cortado, "com os mesmos valores e datas": no exemplo, repasse de 05/11 — o do mês do dia que não aconteceu, um mês antes do que a regra da realização daria. |

**Resposta do dono:** A — "Passa para o próximo mês mesmo." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** a comissão EducaManto ainda não paga vai para o repasse da data do novo 1º dia (a da realização).

**Consequência no plano:** seção 4, "Venda de vários dias" (a passagem não marca a comissão EducaManto a pagar; o sincronismo de hoje leva a data ao novo 1º dia; saiu a marca e o ramo EducaManto que a manteria), seção 5 (`comissoes_ops.py`), "O que NÃO fazer"/invariantes, cenário 42c (sem a variante da B), premissas, seções 9 e 10 (−2). Vale igual para a linha do vendedor no EducaManto (o acréscimo, 1e-Q7 = B), quando a 2b a criar.

## 8. Premissas que tomei sozinho

Decisões técnicas da pesquisa (com as emendas) que adoto sem perguntar; o dono só precisa dizer se
discorda.

- **Duas tabelas, não colunas**: o congelamento mora em `event_cancellations` /
  `event_cancellation_bvs`, relação declarada no filho; nenhuma coluna nova em `calendar_events`,
  `event_acrescimos` ou `commission_payments`; sem backfill. `refund_mode` é a escolha no ato e
  **não** é regravado por "Alterar devolução".
- **Pago e devolvido lidos ao vivo**; venda, comissão cheia, beneficiário, vendedor, nota, imposto e
  BV cheio congelados no ato (o BV a pagar é a proporção do retido, conta ao vivo — 1b-Q2, 06/10).
  *(Quarta rodada, 1e-Q2)* A **taxa** da comissão também é congelada no ato — a que a função
  única devolver, que pela regra da 1e-Q2 é a vigente na data de venda — e todo recongelamento a
  reusa; a taxa padrão das Configurações nunca alcança um cancelado depois do ato. ~~A correção da
  taxa à mão pelo Superadmin no cancelado (1c-Q7/Q8) recongela a comissão do retido, para mais ou
  para menos, como toda correção do cancelado (D14/D36) — o "taxa nunca gera diferença" da 1e-Q2
  é sobre a venda viva depois do repasse e sobre a padrão, não sobre corrigir o próprio cancelado.
  Se você não quiser que a correção da taxa no cancelado mexa em comissão já paga, diga antes do
  specify.~~ *(Revisão de 13/10, quarta rodada: era decisão de dinheiro tomada como premissa —
  "a taxa nunca gera diferença" e "a que desce não desconta" podem valer também aqui. Virou a
  **Q17**, e a quinta rodada a respondeu: A, "Sim." — para mais e para menos. Deixou de ser
  premissa.)*
  "Comissão cheia" tem uma definição só
  (`comissao_cheia_do_evento`, com o `should_have`): cortesia, evento sem vendedor e virtual dão
  cheia zero, como hoje não têm linha.
- **Cancelado sem linha = `legado`** (comissão 0, imposto 0, BV só o pago), e `virtual`/`satelite`
  derivados do evento quando for o caso. Hoje não existe nenhum (seção 3).
- **Venda de vários dias** *(reescrita em 06/10 pela Q1 = C — a versão anterior era a opção A,
  "satélite sem devolução, líder exige desagrupar", e saiu)*: o dinheiro do grupo mora no
  principal e lá fica. Cancelar o principal cancela todos os dias vivos numa transação (os dias,
  regime `satelite`, sem dinheiro próprio); cancelar um dia sozinho (regime `dia`) diminui a venda
  do principal pelo **valor que o Superadmin informa** — o sistema não guarda quanto vale cada dia
  (D5: venda única no 1º dia) —, com devolução Parte ou Nada ligada ao dia. No cancelamento do
  grupo, **pago = comprovantes de todos os dias** (3 dos 22 satélites têm comprovante no próprio
  dia; antes a premissa mandava o Superadmin relançá-lo no principal). O dia cancelado **continua
  no grupo** e não se solta (409); quem soma **custo** do grupo o ignora, quem soma **dinheiro
  recebido** o mantém. Ex-satélite com venda zerada → cheia 0, sem divisão por zero. Nem o dia
  cortado (`dia`) nem o dia do cancelamento inteiro (`satelite`) trazem retido próprio nem contam
  em `n_cancelados`: só a venda cancelada conta (segunda rodada, seção 4).
- *(Segunda rodada, 1b-Q5 = B)* **Passar a venda**: cancelar só o 1º dia passa a venda ao **dia
  vivo mais cedo** do grupo (data e hora; empate pelo id) — é o "próximo dia que fica" sempre que
  o principal é o 1º dia, como em todo grupo da calculadora; o diálogo mostra qual é antes de
  confirmar e o servidor recusa (409 `grupo_mudou`) se mudou. O que é da venda muda de dono, linha
  a linha, sem mudar valor, data, estado nem beneficiário; o que é do dia fica com ele (seção 4).
  Comissão paga só muda de `event_id` — a única exceção ao "linha paga nunca é tocada", e vem da
  resposta. A comissão própria do novo principal, de antes do agrupamento, fica fora da conta da
  venda (nem soma, nem desconta — 1b-Q3). ~~A comissão EducaManto a pagar fica com a data que
  tinha: a passagem a marca para o sincronismo não a trocar pela do novo 1º dia ("mesmos valores
  e datas" — conferência da segunda rodada).~~ *(Quinta rodada)* A data da comissão EducaManto a
  pagar virou a **Q18** (a 1e-Q6 põe a EducaManto na data de realização) ~~; o desenho segue a
  recomendada, A~~ — *sexta rodada*: respondida **A**: vai à data do novo 1º dia, sem marca (a do
  responsável e, quando a 2b a criar, a do vendedor). A data de venda não muda, e a comissão comum a segue
  (1b-Q13, 13/10: "A data importante para a comissão segue sendo a data de venda"). O mês em que
  a venda conta na DRE (e o do BV na Planilha) quando o novo 1º dia cai noutro mês é o **do novo
  1º dia** (1b-Q15 = A, quarta rodada: "DRE do mês novo."). A coluna "qual dia do orçamento é este evento", se a 3b a criar, é do dia e não
  passa. O formulário de pré-contrato passa (a 4a lê dele a sugestão do aniversariante, e o funil
  da 298 conta a conversão pelo evento vivo). O ensaio do antigo 1º dia e o "precisa ensaio" dele
  ficam com o dia: o ensaio cai junto, como em todo dia cancelado (Q5 "como um dia qualquer" e
  1c-Q3), com o sino à equipe de Ensaio, que marca outro se os dias que ficam precisarem.
- *(Segunda rodada, premissa 36 da 3b)* **O corte de um dia não vira desconto**: ao diminuir a
  venda do principal, o valor cheio diminui na mesma proporção — o percentual de desconto do
  evento fica o mesmo e o "desconto concedido" do Dashboard Comercial não cresce. Vale também no
  corte do 1º dia (cheio e venda passam juntos e depois diminuem juntos).
- *(Segunda rodada, 3b-Q4 = A)* **O sistema não sabe o preço de um dia** — nem pela venda (única
  no 1º dia, D5), nem pela proposta (sem preço por dia): quem cancela informa a venda nova na
  tela de cancelar, no corte de qualquer dia, inclusive o 1º.
- *(Segunda rodada, 1b-Q7)* **O passado de comissão fica quieto**: nenhum script, lista,
  conferência, recontagem ou lançamento do pago a menos (nem do pago a mais) do passado — nem
  nesta entrega, nem na contagem do deploy. O que muda daqui para frente é a Q12 — respondida em
  13/10 (B), como o item **1e**, fora desta entrega.
- *(06/10)* **O corte de um dia não é cancelamento da venda**: o principal continua vivo e a DRE
  o mostra pela venda nova no mês do evento (como toda venda viva); a devolução do dia, ligada a
  um evento cancelado, não é gasto (FR-028); a comissão do principal vai ao novo valor (a pagar,
  no lugar; paga, ajuste no primeiro repasse aberto) e o BV não pago acompanha a venda na mesma
  proporção (3a-Q1). Mudança posterior da venda segue a regra de hoje (comissão paga não muda),
  até a 1e subir (1b-Q12 = B, 13/10: daí em diante a venda que sobe paga a diferença no próximo
  repasse; a que desce não desconta). A cobrança da Home (299) passa a descontar do recebido as devoluções ligadas aos
  dias do grupo — a 299 escreveu "a devolução, se houve, é gasto", o que deixa de ser verdade para
  a devolução do corte; zero devoluções no espelho, nenhum número muda hoje. *(Conferência de
  06/10)* O "novo valor da venda" é o total que a cliente paga depois do corte — os dias que
  ficam **mais** o que a Manto retém do dia cancelado: é assim que "o retido e a comissão
  acompanham" (opção C da Q1). Consequência: o retido do dia aparece dentro da venda, no **mês do
  evento**, e não no mês do cancelamento como o retido de uma venda cancelada inteira (D30). Se
  você preferir o retido do dia no mês do cancelamento, diga antes do specify — o corte passa a
  pedir dois valores (a venda dos dias que ficam e o retido do dia) e a DRE ganha o retido do
  dia no `cancelled_at` dele.
- **Devolução** = `SpecialExpense` categoria "Devolução a cliente" + `event_id` + `aprovado`,
  nunca por `disbursement_type`. "No banco" conta como paga (piso do "Alterar devolução" e
  FR-017). O "desfazer pago" da Planilha continua existindo.
- **Ciclo do ajuste**: `sale_date = payable_from = primeiro repasse aberto` (dia 5 como limite:
  cancelamento em 02/10 sai no repasse de 05/10 se o ciclo de setembro ainda tem linha a pagar);
  linha atualizada no lugar nunca muda de data (a comissão EducaManto a pagar fica na data do
  evento — Q2 = A, 06/10);
  predicado único de "linha que abre ciclo". `DIA_DO_REPASSE` é constante nova e os dois
  literais 5 existentes ganham comentário, sem refatorar. **Para a operação**: entre os dias 1 e
  5, se o PIX do repasse já saiu e a Planilha ainda não foi marcada "pago", um desconto novo
  entra nesse repasse e é dado como liquidado sem ter sido descontado — o mesmo que aconteceu com
  os dois estornos antigos. A regra de uso é marcar a Planilha no dia do PIX. Desconto de
  vendedor que não tem mais repasse futuro fica a pagar, à vista na Planilha (dívida no
  `docs/05`).
- **Estorno órfão** (`event_id IS NULL`) continua pelo resgate do mês corrente (224c) na tela de
  Comissões; o ajuste da feature entra pela via normal. `aplicar_estorno_comissao` fica para a
  exclusão, **com o ciclo corrigido** — o estorno nasce no primeiro repasse aberto e `no_banco`
  vale como paga (D23; revisão de negócio de 02/10, ver seção 4) — e `DELETE` recusa cancelado. Os
  órfãos antigos (151, 211) ficam como estão e não são listados (1b-Q3 = A, 06/10).
- **Beneficiário**: ajuste de linha liquidada = `seller_id` de quem recebeu; linha nova =
  `commission_seller_id` **congelado** (emenda 18 do `00-integracao.md`); o recorte comercial usa
  o vendedor **congelado**~~, por isso a troca de vendedor na aba Comercial do cancelado não é
  travada~~. *(Conferência de 13/10 — a frase riscada contradizia a seção 4, Travas, e o contrato
  do `PATCH …/comercial`)* ~~Desde a 1c-Q7 o vendedor do cancelado é **travado** (409 com o
  motivo) enquanto a **1c-Q11** […] não responder~~ *(Quarta rodada, 1c-Q11 = C)* O Superadmin
  troca o vendedor do cancelado, e o retido e a comissão do retido vão ao novo vendedor: o
  vendedor e o beneficiário congelados passam a ser o novo, e a reconciliação vira por
  beneficiário (seção 4). ~~**Premissa**: o que o vendedor antigo **já recebeu** (paga ou no banco)
  não é reescrito, e sai dele como ajuste negativo no próximo repasse dele — a régua da D14 ("se os
  R$ 100 cheios já foram pagos, o próximo repasse desconta") —, enquanto o novo recebe a comissão
  do retido no próximo repasse dele; sem isso a Manto pagaria a mesma comissão duas vezes. […] Se
  preferir que o antigo fique com o que recebeu e o novo receba só o que faltar, diga antes do
  specify.~~ *(Revisão de 13/10, quarta rodada: tirar dinheiro já pago de um vendedor é decisão
  do dono, e "passam ao novo vendedor" não diz se o antigo devolve. Virou a **Q16**.)* Linha paga
  ou no banco nunca é reescrita. *(Quinta rodada, Q16 = A — decidido)* O que o antigo recebeu
  sai dele como saldo negativo no próximo repasse dele, e o novo recebe a comissão do retido
  inteira no próximo repasse dele; as duas linhas levam o evento e o motivo (seção 4).
  **Premissa** (que continua sendo premissa): vendedor antigo sem repasse futuro — o desconto fica
  a pagar, à vista na Planilha e na tela de Comissões, como todo desconto desta entrega (dívida no
  `docs/05`); ~~a Manto cobra à mão~~ *(conferência da quinta rodada: cobrar por fora ou dar
  baixa é decisão do dono — é a **1e-Q8**, aberta; até a resposta, o desconto só fica à vista e
  ninguém o fecha)*. *(Recado da 1e, quinta rodada)* Quando a 1e subir, essa
  dívida vira a linha de **saldo** dela (o negativo que passa de ciclo em ciclo) e a **1e-Q8** (o
  que fazer com o saldo negativo de quem saiu) — nada a mais aqui.
- **`no_banco` passa a aparecer na tela de Comissões** (necessário para a prova de "no banco conta
  como pago"); no espelho não há linha `no_banco`, então nenhum mês muda hoje. Comunicar ao dono.
- **BV da Planilha** por regime (`bv_da_planilha`): BV já pago nunca some, em regime nenhum, e
  nunca é reescrito — pago cheio antes do cancelamento (caso que você disse não acontecer: "o
  único que podemos ter pago e ter sido cancelado é a comissão", 30/09) fica como foi pago
  (FR-019); cobrar a diferença do parceiro seria regra nova; proporcional zero some; BV **não pago** de satélite, de dia, de venda virtual e de
  cancelado antes desta entrega não aparece (D23 e FR-019 — corrigido na revisão de negócio de
  02/10: o texto anterior deixava o de satélite e o de virtual na Planilha). O BV proporcional
  aparece no **mês do evento**, como todo BV (1b-Q2 = A, 06/10), com o recebedor e o PIX do
  acréscimo.
- **DRE**: o retido entra só em Realizado e Total, pelo `cancelled_at`; o imposto é o valor
  gravado (nunca alíquota × retido); cancelado anterior entra com imposto 0; a linha do retido e o
  hint aparecem por `n_cancelados > 0`; filtro de tipo seguro contra `NULL` só nos cancelados (a
  assimetria com o evento vivo de tipo `NULL` vira dívida, não correção). Top Vendedores com o
  retido nas duas telas. Não há fechamento de mês: alterar devolução ou comprovante reescreve o
  mês do cancelamento (como cancelar evento passado já reescreve o mês dele desde a 224).
- **Comprovante de cancelado**: 409 para quem não é SUPERADMIN real; o SUPERADMIN acrescenta,
  corrige ou exclui e o endpoint reaplica retido, comissão e BV na mesma transação (D36). Com a
  1b-Q2 o "corrigir BV negociado" da D36 vira "o BV acompanha o comprovante"; não há ajuste
  manual do BV — "devemos dividir de forma proporcional" (a Q6 que perguntava isso saiu na
  conferência de 06/10).
- **Devolução pendente** bloqueia o cancelamento; aprovar/rejeitar devolução de cancelado é
  recusado; `alterar_devolucao` é o único escritor da devolução travada e escreve direto no ORM.
- **Concorrência**: `with_for_update` no evento em cancelar e alterar (*06/10*: no grupo, em todos
  os dias e no principal, em ordem de id); `IntegrityError` → 409.
- **Prévia** por consulta separada com `keepPreviousData` e debounce; `devolucao_sugerida` sai do
  payload um ciclo depois (o bundle antigo a lê); a trava de capacidade no diálogo cobre a janela
  bundle novo × backend antigo.
- **`EventLog` do cancelamento** passa a usar o default UTC do modelo (`models.py:631`) em vez de
  São Paulo sem fuso — corrige o "3 h antes" sem tocar o leitor. `formatDate` de
  `ComissoesPage.tsx` é corrigido aqui (uma função), porque o ciclo novo produz exatamente as
  datas de borda que ele erra.
- **Verify**: `git archive` da `main` em pasta temporária (não `worktree`), dois lados em
  subprocesso, comparação exata (Decimal com quantize 0,01; percentual 0,1), base em
  `git merge-base`; `dre_retrato.py` não importa nada que só exista na branch; dublê de
  `delete_event` em todo cancelamento (*06/10*: show e ensaios) e espião de `send_removal_email`.
- **Esteira**: entrega sozinha (sem a 1c junto) — o payload do card e o gate da página de
  Cancelamentos saem daqui, as telas depois; backend e frontend sobem no mesmo push.
- **Fora de escopo mantido** do rascunho: nota fiscal do cancelado; marketing contar cancelado;
  card de "devoluções a pagar" na Home; painel antigo de "Estornos pendentes" e
  `set_commission_status`; parcelas nunca marcadas como recebidas; réguas de `/admin/desempenho`
  além do cancelado; skill `financeiro` (registrar a regra no `docs/04` e apontar). *(06/10: o
  "cachê de satélite cancelado em `_group_cost`" saiu desta lista — com a Q1 = C o dia cancelado
  sozinho fica no grupo e deixar o cachê dele na base da comissão EducaManto pagaria menos ao
  responsável; o filtro entra, sem caso no espelho.)*
- *(Completude, 02/10)* **Cancelado sem dinheiro nenhum** (sem venda e sem comprovante — só
  escalado ou contrato seguram a exclusão): hoje são 6 eventos futuros nessa situação (3 `R&I`,
  2 `VM`, 1 `SHOW`), mais o descartável do teste pós-deploy. O desenho o trata como regime `venda`
  com tudo zero: o diálogo só deixa "Nada", e ele **conta** em `n_cancelados` — abre a linha
  "Retido de cancelamentos R$ 0,00" na DRE e soma no card da 1c. Premissa: `cancelados_do_periodo`
  só conta cancelado com venda > 0 **ou** pago > 0 (o "Tudo devolvido", que tem pago, continua
  aparecendo com R$ 0,00, como a pesquisa quis); o cancelado sem dinheiro fica só na página de
  Cancelamentos. Com isso o teste pós-deploy pode usar um evento com contrato anexado e sem
  venda, e não deixa rastro na DRE. O `/speckit-plan` confirma.
- *(Completude, 02/10)* **Comprovante sem valor** (22 no espelho, em 19 eventos; 1 futuro): conta
  zero no "pago". O impacto passa a dizer quantos são, e o diálogo avisa antes de oferecer só
  "Nada" — o Superadmin corrige o valor do comprovante antes de cancelar (ou depois, D36).
- *(06/10)* **Cancelar ensaio = apagar**, como o botão "Cancelar ensaio" e a troca de tipo da 239
  já fazem: o ensaio sai do banco e do Google, e o histórico do **show** guarda data, hora e local.
  Marcar o ensaio como "cancelado" (`cancelled_at`) o poria na página de Cancelamentos e em todo
  filtro de cancelado sem nenhum dinheiro a mostrar. Evento do tipo ENSAIO não passa pelo
  cancelar (409 `ensaio`): tem botão próprio.
- *(06/10)* **"Quem marcou o ensaio" = a equipe de Ensaio** (usuários ativos com o papel ENSAIO,
  hoje 2): o sistema não grava o autor do ensaio (seção 2), e continua sem gravar — a 1b-Q11 = B
  avisa a equipe pelo sino, só quando havia ensaio.
- *(06/10)* **Artista avisado** = escalado com talento no evento (e em cada dia cancelado), sem a
  vaga de presença do técnico de som, sem quem recusou o convite (molde do casting,
  `casting_ops.py:150-161`), uma vez por pessoa. O e-mail é o `send_removal_email` de hoje, sem
  modelo novo, em **todo** cancelamento (1b-Q11 = B). No corte de um dia, só o elenco daquele dia.
  *(Quarta rodada, 1c-Q10)* As mesmas pessoas vão na lista do ato e no sino ao Casting.
  *(Quinta rodada, 1c-Q12 = A)* O e-mail do ato continua, ao lado do WhatsApp do Casting, e a
  remoção pelo Casting no cancelado não manda o segundo (seção 4).
- *(Quarta rodada, 1c-Q10)* **O pedido ao Casting é um sino**: "pede para o casting excluir e
  avisar por WhatsApp" vira uma notificação no sistema à equipe de Casting (os 2 usuários ativos
  com o papel; o Superadmin, que cancelou, não), no ato, uma por dia cancelado com escalados,
  urgente quando o evento é em até 7 dias, com o link para a aba de produção do evento cancelado e
  os nomes da lista do ato. Não há tarefa com prazo nem confirmação de que o Casting avisou: o sino
  e a escala esvaziando dizem isso. O sistema não manda WhatsApp.
- *(06/10)* **Multa ao elenco = Gasto Extra** "Multa de cancelamento" por artista, aprovado, a
  pagar, ligado ao cancelado, com nome e PIX do cadastro do talento; data = a do cancelamento.
  *(Segunda rodada, Q8–Q10 = A)* Valor informado pelo Superadmin artista por artista, sem
  sugestão (o cachê da vaga ao lado é só referência); sem prazo, com "faltavam N dias" contado
  pelo servidor no fuso de São Paulo; a lista é a dos artistas avisados (*quarta rodada, 1c-Q10*:
  a do elenco do ato, guardada no cancelamento — vale para quem o Casting já tirou da vaga); não
  mexe em comissão nem BV.
  Não é cachê do evento (a Planilha, a DRE e a ficha do talento tiram o cachê de cancelado de
  propósito) e não é travada: corrige-se em Gastos Extras. *(Terceira rodada, 1c-Q7)* A esquecida
  no ato se lança depois pela tela do cancelado ("Lançar multa ao elenco", mesma função), com a
  **data do lançamento** — vai à Planilha e à DRE do mês em que foi lançada, para não cair numa
  Planilha já paga. É diferente do comprovante pago depois pela cliente, que conta no mês do
  cancelamento (premissa abaixo): o comprovante só muda um número, a multa é um pagamento a
  fazer. Talento sem PIX no cadastro: o gasto
  nasce e a Planilha mostra o PIX vazio, como qualquer gasto sem PIX; o diálogo avisa antes.
- *(06/10)* **Cachê pago** = escalação com talento e `payment_status` `pago` ou `no_banco` (o
  `no_banco` conta como pago, como na comissão); uma função só, que a 2a importa.
- *(Conferência de 06/10 — regra nova da 3a)* **BV a pagar exige recebedor e PIX no
  cancelamento**: a regra "evento com BV exige o PIX de quem recebe, para ir à Planilha" é da 3a,
  que não alcança o BV já lançado (o único do espelho não tem PIX), e depois de cancelado o
  acréscimo não se edita mais. Por isso o cancelamento recusa BV não pago com proporção > 0 sem
  recebedor ou PIX, o diálogo os pede e o núcleo os grava no próprio acréscimo, antes de congelar
  (seção 4). Não muda regra: aplica a da 3a no último ponto em que o PIX ainda pode entrar.
  *(Conferência de 13/10)* "Último ponto" enquanto a **1c-Q11** não responder: com a B ou a C de
  lá, o recebedor e o PIX do BV também se corrigem depois, pela função dos dados de venda; a
  exigência no ato continua. *(Quarta rodada: a 1c-Q11 foi C — o Superadmin corrige recebedor,
  PIX e valor do BV não pago depois do ato; deixou de ser o último ponto, e a exigência no ato
  continua.)*

**Regras de negócio que saem das suas decisões** *(revisão de negócio, 02/10 — não são perguntas
porque uma decisão sua, ou o que o sistema já faz hoje, responde; se discordar de alguma, diga
antes do specify)*:

- **Dinheiro que a cliente paga depois do cancelamento** (multa de cancelamento, por exemplo)
  entra como comprovante do evento — só o Superadmin lança (D36; *13/10*: é o "inserir pagamentos
  de multas" da 1c-Q7, pela função de permissão dos dados de venda — só o Superadmin, 1c-Q8 = A)
  — e sobe o retido e a comissão do
  vendedor pelo mesmo % (D14: "mesmo % sobre pago − devolvido"; a comissão nunca passa da cheia).
  É a mesma natureza do sinal retido, que a D14 já comissiona. Conta no **mês do cancelamento**,
  não no mês em que foi pago. *(Era a Q2 da primeira versão.)* Se você **não** quiser comissão
  sobre multa paga depois, é um tipo novo de comprovante, e precisa ser dito antes do specify.
- **Reembolso cobrado da cliente** (o que a Manto adiantou e cobra de volta, feature 136) não é
  "pago": fica fora do retido e da devolução, como hoje fica fora da venda. Não há nenhum lançado
  (seção 3). *(Conferência de 13/10)* Se ele se lança e se marca como cobrado **depois** de
  cancelado é a **1c-Q11** ~~, aberta~~ — *quarta rodada*: C, sim, pelo Superadmin, pela função dos
  dados de venda; continua fora do retido.
- **Devolução feita antes do cancelamento conta como devolvido**: toda "Devolução a cliente"
  aprovada e ligada ao evento entra na conta, tenha nascido do cancelamento, de "Alterar
  devolução" ou à mão em Gastos Extras quando o evento ainda estava vivo (D14 e D22: retido = pago
  − devolvido; FR-026 do rascunho). Efeito: a devolução antiga deixa de ser gasto na DRE do mês
  dela e passa a reduzir o retido do mês do cancelamento; o teto do "Tudo" já a desconta. Zero
  casos hoje. *(Era a Q3 da primeira versão.)*
- **Cancelar continua sem volta**, como na 224: não existe "desfazer cancelamento". Depois de
  cancelado corrige-se o que a D28 e a D36 listam (devolução, imposto, comprovante esquecido; o
  BV acompanha sozinho desde a 1b-Q2) — *terceira rodada, 1c-Q7*: mais o valor da venda e a taxa
  (que recongelam), o resto da venda e a multa ao elenco lançada depois; o vendedor, os acréscimos
  e os reembolsos, ~~conforme a 1c-Q11 (até lá, não)~~ também (*quarta rodada*, 1c-Q11 = C; só o
  Superadmin, 1c-Q8 = A). Evento cancelado por engano é recriado
  à mão — e, no grupo, o dia cancelado por engano também (06/10); a venda passada ao dia seguinte
  (Q5 = B) não volta sozinha ao dia recriado. E o cancelado deixa de poder ser
  excluído — fica na página de Cancelamentos para sempre, inclusive o evento descartável do teste
  de depois do deploy (seção 10). "Desfazer cancelamento" seria item novo.
- **O mês do cancelamento é o do registro no sistema**, não uma data informada: evento que a
  cliente cancelou em setembro e o Superadmin cancela no sistema em outubro conta em outubro (na
  DRE, D30, e na venda do vendedor, D33). Vale para os eventos marcados que estiverem esperando
  esta entrega (D35): entram no mês em que forem cancelados no sistema.
- ~~**O elenco não recebe aviso do sistema quando o evento é cancelado**~~ *(06/10: caiu pela
  1c-Q3 = C — o cancelamento avisa a equipe de Ensaio e os artistas escalados; canal e alcance,
  1b-Q11 = B: e-mail ao elenco em todo cancelamento, sino à equipe de Ensaio só com ensaio. O
  evento continua saindo do portal, como hoje, 303 FR-022, e a produção
  segue livre para avisar pelo WhatsApp, D24.)*
- **Cachê do elenco de evento cancelado** sai da Planilha de Pagamentos e da DRE — já é assim
  desde a 224 (`app/financeiro/routes.py:701`). *(06/10, 1b-Q4 = B)* Evento com cachê **já pago**
  não se cancela; a multa ao elenco do cancelamento em cima da hora é Gasto Extra lançado pelo
  próprio diálogo (premissa acima; Q8–Q10 = A), e continua em gastos extras na DRE, agora no mês do
  cancelamento (caso 1246 era o mesmo, lançado à mão).
- **Ficha da cliente**: o cancelado deixa de contar em "Com evento" e em "Recorrentes" (hoje
  conta, `client_ops.py` não olha cancelado) e o total vendido passa a contar o retido — é a D33
  aplicada à cliente (Premissas do rascunho, `:834-835`).
- **Quem lê e quem age**: cancelar (um dia, o 1º dia passando a venda, ou o grupo inteiro), alterar devolução, corrigir
  comprovante e lançar a multa ao elenco no ato são só do Superadmin (D1, D21, D28, D36). *(Terceira
  rodada, 1c-Q7)* Depois de cancelado, os dados de venda (comprovantes, devolução e imposto, valor
  e taxa, o resto da venda, multa ao elenco lançada depois; *quarta rodada*: vendedor, acréscimos
  e reembolsos) passam por uma função de permissão só, que é **só o Superadmin** (1c-Q8 = A,
  "Superadmin apenas."); Comercial e Financeiro, que no evento vivo gravam a aba Comercial, as
  parcelas e as notas, só consultam o cancelado. O Casting continua tirando artista da escala do
  cancelado (1c-Q10) — isso não é dado de venda. O Financeiro só lê a página de Cancelamentos (linha 1c do
  plano) — e hoje nenhum usuário ativo tem esse papel (seção 3): na prática quem paga a devolução
  e fecha a Planilha é um Superadmin.
- **A tela antiga (Jinja) de Comissões fica de fora** dos filtros novos, de propósito. Isso
  contraria a letra do risco transversal copiado na seção 1 ("a tela de Comissões igual nos dois
  lados") — que é um risco do plano, não uma decisão sua. Motivo: essa tela só responde no
  endereço direto do backend (`/financeiro` não está em `BACKEND_PREFIXES`,
  `frontend/server.js:253-264`), tem cópia própria das consultas, e mexer nela é o que a `PARADA`
  manda não fazer. A Planilha e a DRE antigas, que compartilham função com as novas, continuam
  iguais. Fica como dívida no `docs/05`.

## 9. Dependências e encavalamento

**Da 303 (1a, em produção) este item reaproveita e altera:**

- Reaproveita `is_google_missing`/`situacao` (`models.py:415-439`), `sumico_ops.desmarcar`
  (`:262-290`), as constantes `SITUACAO_*`, o `SumiuDoGoogleBanner`, o dublê do Google, a guarda de
  ambiente e o `contagem_pre_deploy.py` do `verify_303`.
- Altera o que a 303 deixou de propósito para esta entrega (D35): a recusa `EventoMarcadoError` sai
  de `cancelar_evento` (`cancel_ops.py:282-283`) e fica só na exclusão (`_delete_event_flow`,
  `calendar/routes.py:4232-4237`); `EventHeader.tsx:353-354` libera "Excluir ou cancelar" no
  marcado; o banner perde "chega na próxima entrega". O **cenário 12 do `verify_303.py`** (cancelar
  marcado → 409) inverte e precisa ser reescrito nesta feature.
- A faixa continua não contando cancelado (já é assim: `situacao` cancelado > sumiu).

**Precisa subir antes deste item:** nada. A migration encadeia em `a7c3e91f4d28` (303).

**Precisa subir depois (lê o que nasce aqui):**

- **1c** (sinalizar e filtrar): card "Cancelamentos do período" (lê `paineis.cancelamentos`),
  ~~botão "Mostrar cancelados" (lê `cancelados_do_periodo` e o resumo — *costura de 06/10: só se a
  **1c-Q6**, aberta, for B ou C; com a A, recomendada lá, não há botão*)~~ *(13/10: 1c-Q6 = A, não
  há botão em tela nenhuma)*, página de Cancelamentos
  com filtros (lê `resumo` e o gate FINANCEIRO desta entrega), ~~selo nas fichas (lê `situacao`,
  da 303)~~ *(costura de 06/10: depois da 1c-Q4 as fichas do talento e da cliente tiram o
  cancelado em vez de pôr selo; a da cliente lê daqui a quantidade e o retido dos cancelados)*.
  Sem migration; não pode subir antes. *(06/10)* A 1c-Q3 = C saiu do plano da 1c e veio
  para cá (ensaio cancelado junto, com aviso): a 1c não toca ensaio de show cancelado — só impede
  ligar ensaio novo a show cancelado (o seletor dela) ~~e põe o selo no dia cancelado do grupo, que
  esta entrega mostra só em texto~~ *(costura de 06/10: depois da segunda rodada a 1c não põe selo
  no dia cancelado do grupo — tira-o do painel do principal vivo; ponto 3 abaixo)*.
  *(Segunda rodada — 1c-Q2 = B, 1c-Q4 e 1c-Q5: "o cancelado não aparece em lista de escolha nem
  no calendário; ver cancelados é de uma parte específica do sistema". O que esta entrega desenha
  e mostra o cancelado como linha ou evento, a conversar com a 1c antes do specify das duas — o
  plano da 1c não foi editado daqui):*
  1. **DRE — "notas a emitir" com o selo do cancelado** (chaves `cancelado?`/`retido?` na API,
     título no Jinja, seção 4): é o cancelado como linha num painel da DRE. Ou continua (é tarefa
     de emitir nota), ou sai do painel e fica só na página de Cancelamentos — uma decisão para as
     duas entregas. *(Costura de 06/10)* A 1c respondeu: **continua**, com o selo — é dinheiro
     por fazer, uma "coisa viva" ligada ao cancelado (1c, premissa 28 (d) e seção 9, ponto 6).
  2. **Planilha, Comissões e Gastos Extras**: o BV proporcional do cancelado, a devolução, a multa
     ao elenco e as linhas de comissão do cancelado (ajuste, retido) **têm** de aparecer — é
     dinheiro a pagar, não o evento na agenda. A 1c decide só o rótulo (o vocabulário
     `situacao` × `evento_cancelado?`/`event_cancelled?`/`cancelado?` já era o ponto 6 da seção 9
     dela) e se o link leva ao evento. *(Costura de 06/10)* O que a 1c já fixou: as três listas
     mostram essas linhas com o nome do evento e o selo (premissa 28 (d) de lá); em Gastos Extras
     o selo lê o `event_cancelled?` daqui, sem segundo campo (o vocabulário segue aberto na
     divergência 6 da 1c). E o **select de evento** de Gastos Extras, que deixa de oferecer o
     cancelado (1c, Backend 5), mostra o vínculo atual como opção fixa, com o selo, quando o
     evento não está na lista do dia — nunca "Sem evento vinculado" num gasto ligado (1c,
     premissa 29). É o que mantém a **multa ao elenco** (e a devolução) ligada ao evento cancelado
     quando alguém a corrige em Gastos Extras: ela nasce com a data do cancelamento, e o select
     abre na data do gasto (`GastosExtrasPage.tsx:159-160`), onde o evento nunca está. Antes da 1c
     subir, o select mostra "Sem evento vinculado" sem desfazer o vínculo (o id continua no
     estado, `:107`, `:267`); o cenário 45 daqui confere a multa editável em Gastos Extras, e a
     1c confere na tela que o select de um gasto ligado ao cancelado mostra o evento (1c, seção 6).
     *(Terceira rodada, 1c-Q7)* O select resolve **corrigir** um gasto já ligado; **lançar** uma
     multa esquecida não passa mais por Gastos Extras (o cancelado não está na lista), e sim pela
     tela do cancelado ("Lançar multa ao elenco", seção 4) — a 1c não precisa abrir exceção no
     seletor.
  3. **Painel "Grupo comercial" do principal vivo** (`ComercialSection.tsx`): esta entrega precisa
     que o dia cancelado continue **no grupo, no banco** (o "já devolvido" e o pago do grupo
     dependem disso) e que "soltar" seja recusado; **não** precisa que ele apareça. ~~Se ele
     aparece com selo ou some do painel é da 1c, pela 1c-Q4~~ *(costura de 06/10)* A 1c decidiu
     que ele **some** do painel do principal vivo (`satellites[]` sem o dia cancelado, no
     servidor; 1c, premissa 22) — e vale também para o antigo 1º dia que passou a venda (Q5 = B),
     que vira satélite cancelado do novo principal. Vê-se na página de Cancelamentos ("dia
     cortado da venda de DD/MM", ponto 7) e na tela dele; no principal **cancelado** (a venda
     inteira caiu) o painel é parte da tela do próprio cancelado e continua listando os dias.
  4. **Diálogo de cancelar**: esta entrega já mudou para listar só os dias vivos que o
     cancelamento alcança (dia já cancelado entra só no "já devolvido").
  5. **Busca de candidatos a agrupar**: pela 1c-Q2 o cancelado sai da lista (não fica com
     `blocked_reason`); a recusa de núcleo em `validar_agrupamento` continua aqui (protege o
     dinheiro congelado), como premissa abaixo.
  6. **"Mostrar cancelados" (D31)** — *13/10, 1c-Q6 = A ("Não deve ser mostrado na agenda")*: o
     botão sai de todas as telas; o payload desta entrega (`cancelados_do_periodo`,
     `paineis.cancelamentos`, `resumo`) serve ao card e à página de Cancelamentos, e a nenhuma
     lista de vendas, tabela da DRE ou agenda.
  7. **Contagem do card**: o dia cortado (`dia`, inclusive o antigo 1º dia) e o dia do
     cancelamento inteiro (`satelite`) não contam em `n_cancelados` nem trazem retido (seção 4) —
     o card conta vendas canceladas; a página de Cancelamentos lista os dias. A página precisa
     mostrar o regime `dia` ("dia cortado da venda de DD/MM", e, quando passou a venda, "a venda
     passou para DD/MM").
  8. **Presente 3D e tag NFC do antigo 1º dia** (Q5 = B): ficam com o dia, que sai da Fila 3D pela
     1c-Q2; ~~se o presente era da venda (um por cliente), a 1c decide se ele vai ao novo 1º dia~~
     *(costura de 06/10)* a 1c fixou (premissa 21 de lá): ficam com o antigo 1º dia — a lista do
     que passa, nas palavras do dono, não os inclui —, e soltá-los e ligá-los ao novo 1º dia é à
     mão. Esta entrega não os move. A luminária de um show cancelado continuar viva na página
     pública é a **5a-Q8**, aberta (plano da 5a).
  9. **1c-Q5** (o cancelado recusa escalar, avaliação e figurino): sem conflito — esta entrega não
     escala nem convida no cancelado; a multa é Gasto Extra, não escalação.
  10. ~~*(Costura de 06/10)* **A tela do cancelado — 1c-Q7, aberta** (só consulta, ou só recusa as
     ações que o dono listou): com A ou C, as travas de dinheiro desta entrega no cancelado
     (acréscimos, orçamento, comprovantes, Gastos) viram casos da trava geral da 1c, e as
     correções da D36 (o "Alterar devolução" daqui) são as exceções — o specify daqui fixa os
     nomes para a 1c reusar (1c, seção 9, ponto 7); com B, ficam como estão. Em nenhuma resposta
     esta entrega decide o resto da tela.~~ *(13/10)* **A tela do cancelado — 1c-Q7 = A, com os
     dados de venda editáveis.** A trava geral da tela (só consulta) é da 1c; as exceções são
     **desta** entrega, porque são todas dinheiro: comprovantes (inclusive o da multa contratual
     paga pela cliente), devolução e imposto, valor da venda e taxa (que recongelam, por
     `reaplicar_cancelado`; *conferência de 13/10*: e a cortesia/permuta), o resto da venda (data,
     forma de pagamento, parcelas, nota — no `PATCH …/comercial` e nas rotas de parcelas e de
     notas fiscais) e a multa ao elenco lançada depois do ato (`POST …/multas`); o vendedor,
     acréscimos e orçamento ficam travados — *conferência de 13/10*: o vendedor, os acréscimos
     (com o recebedor e o PIX do BV) e os reembolsos a cobrar da cliente são a **1c-Q11** […].
     *(Quarta rodada, 13/10 — 1c-Q11 = C)* O **vendedor** (que passa o retido e a comissão do
     retido ao novo; *costura de 13/10, quarta rodada*: o que o antigo já recebeu é a **Q16**
     e a correção da taxa com comissão paga, a **Q17** — as duas daqui, nenhuma da 1c;
     *quinta rodada*: as duas = A — o antigo devolve como saldo negativo, o novo recebe inteira;
     a taxa corrigida refaz para mais e para menos),
     os **acréscimos** (valor, recebedor e PIX do BV; o valor recongela; BV pago
     não muda; no cancelado por `alterar_acrescimos_do_cancelado`, não por
     `substituir_acrescimos`) e os **reembolsos a cobrar** entram nesta lista; só o **orçamento**
     fica travado (seção 4, Travas e "O que recongela"). Todas passam
     por `pode_editar_venda_do_cancelado` (nome provisório; o specify daqui fixa o nome e a flag
     `can_edit_venda_cancelado` para a 1c reusar na trava dela). **Quem edita**: *quarta rodada,
     1c-Q8 = A* — **só o Superadmin**; a função não precisa mais saber qual dado se edita, e os
     cenários 16, 16b e 45b ficam com a recusa ao Comercial, ao Financeiro e ao Casting em
     definitivo. *(Quarta rodada, 1c-Q10 — fluxo novo)* A escala do cancelado **não** trava: o
     cancelamento desta entrega pede ao Casting, pelo sino, que tire os escalados e os avise pelo
     WhatsApp; a 1c deixa a porta do casting (`assign_role`) livre no cancelado; o `POST …/multas`
     daqui lê a lista do elenco do ato, não a escala de hoje (seção 4). ~~Pendente na 1c: a
     **1c-Q12** […]~~ *Quinta rodada, **1c-Q12 = A***: o e-mail automático do ato (1b-Q11 = B)
     continua, e o e-mail de remoção que o casting manda (`casting_ops.py:150-161`, o mesmo
     modelo) não sai no cancelado — a condição "evento cancelado não manda o e-mail de remoção"
     em `assign_role` sobe **com esta entrega**, junto do e-mail do ato (+1, já contado); a 1c
     não toca `casting_ops.py`. O sino ao Casting é o kind
     `evento.cancelado_escala` (nome provisório; um por dia cancelado com escalado a avisar, link
     `?aba=producao`, urgente a 7 dias ou menos), o nome que a 1c, a 2a, a 4a e a 4b passam a
     citar. Ordem: esta entrega sobe antes da 1c; até a 1c subir, o resto da tela do
     cancelado continua editável como hoje (inclusive a escala).
- **1e** *(nasceu em 13/10 da 1b-Q12 = B — plano `docs/backlog/1e-comissao-acompanha-a-venda.md`)*: o acerto
  da comissão quando a venda de um evento **vivo** sobe depois do repasse — a diferença entra no
  próximo repasse do vendedor, à vista na Planilha; a venda que desce não desconta. **Nada dele
  entra aqui**: nem o marco do deploy (só conta mudança feita depois da entrega da 1e — a
  diferença que já existe fica quieta, 1b-Q7), nem a ligação com as portas por onde a venda viva
  muda (aba Comercial, orçamento aplicado, BV da 3a, desconto da 3b), nem o cenário 46 (saiu).
  Sobe **depois** desta, porque reaproveita o que esta entrega constrói e prova: (1) o ajuste que
  cai no **primeiro repasse aberto** — `primeiro_repasse_aberto(seller_id, hoje)`, o ciclo M−1
  só nos dias 1 a 5 com repasse ainda por sair, e o arranjo `sale_date = payable_from =` essa data
  que faz a Planilha e a tela de Comissões mostrarem o mesmo (seção 4); (2) a linha de ajuste com
  `original_id` apontando para a paga, que `_comissao_existente` passa a ignorar — sem isso a
  próxima gravação da aba Comercial sobrescreveria o ajuste com a comissão cheia; (3) a
  reconciliação idempotente ("Σ linhas vivas = alvo", linha paga nunca reescrita), hoje
  `reconciliar_comissao_do_cancelado` e já usada aqui para o principal **vivo** do corte de um dia
  — a 1e a chama com o alvo da venda viva e só deixa passar a diferença positiva (o nome pode
  perder o "do cancelado" no plan da 1e); (4) o predicado único de "linha que abre ciclo", o
  `tipo` (comissão / ajuste / estorno) e o `ciclo` por linha em Comissões e a chave `linhas` do
  item de comissão da Planilha (`_build_commission_items`; `commission_lines` na API) — é por eles que a diferença fica "à vista na Planilha"; (5) a guarda que
  tira o cancelado do `_sync_commission_payment` (a 1e mexe no mesmo ramo, `:865`, e não pode
  devolver o cancelado a ele). Até a 1e subir vale o `:865` de hoje (comissão paga não muda), como
  dívida com dono no `docs/05`. Arquivos em comum: `comissoes_ops.py` (uma branch de cada vez) e
  o `verify` desta, que a 1e roda de novo (cenários 9, 38 e 42b — o corte de um dia não pode
  gerar acerto em dobro com a regra da 1e). A irmã **2b-Q10** (trocar ~~tipo ou vendedor~~ o
  **tipo** — comum ↔ EducaManto — depois do repasse muda a **pessoa** da comissão) segue na 2b.
  *(Costura de 13/10 — dizia "tipo ou vendedor": a troca de **vendedor** não é a 2b-Q10; o "Por
  que importa" da Q12 já dizia "trocar o vendedor depois do repasse não move comissão de um para
  outro", e a 1e fixou isso na premissa 8 dela — a diferença vai a quem recebeu; a 2b-Q10 diz o
  mesmo.)* *(Costura de 13/10)* **Hotfix da taxa e do vendedor, antes da 1e e à parte** (plano
  1e, seção 9): a tela nova deixa a Comercial mudar a taxa de comissão e trocar o vendedor de
  qualquer evento pelo `PATCH …/comercial` (no Jinja, a taxa é só do Superadmin, e a Comercial só
  preenche vendedor vazio) — e a linha a pagar já acompanha hoje. É Nível 2, sem migration, e
  mexe no **mesmo endpoint** em que esta entrega põe o gate do cancelado
  (`pode_editar_venda_do_cancelado`~~, "vendedor diferente do gravado → 409"~~ — *revisão de
  13/10*: essa 409 saiu na quarta rodada, abaixo): quem subir depois
  rebaseia `api_update_event_comercial` (`agenda_write.py:1109-1111`) e `update_event_comercial`. Os dois gates não se contradizem — o
  do hotfix vale no evento vivo, o daqui no cancelado —, mas a 1c-Q8 (quem mexe na venda do
  cancelado) cita "como no evento vivo" para a taxa: depois do hotfix, a taxa do vivo volta a ser
  só do Superadmin (a 1c-Q8 foi acertada na costura). *(Quarta rodada: a 1c-Q8 foi A — no
  cancelado tudo é só do Superadmin, inclusive o vendedor, que a 1c-Q11 = C abriu; o "vendedor
  diferente do gravado → 409" daqui saiu.)*
  *(Quarta rodada, 1e-Q2 — "um evento com data de venda 12/10 deve usar a comissão configurada no
  dia 12/10")* **A taxa da data de venda** é regra de toda comissão, respondida no plano da 1e, e
  não se constrói aqui. O que esta entrega faz por ela (seção 4): congela no cancelamento a taxa
  que a função única devolve (`event_cancellations.commission_rate`) e a reusa em todo
  recongelamento, sem nunca ler a padrão por fora da função — então, quando a regra entrar na
  função única da taxa (`comissoes_ops.py:584-596`), o congelamento, a prévia e o alvo do
  principal vivo no corte de um dia a herdam sem tarefa a mais. Dois recados ao item que
  construir a regra: (1) **ordem** — esta entrega sobe antes; até a regra subir, o cancelamento
  congela a taxa do evento ou a padrão do dia do cancelamento, que é a da data de venda enquanto
  a padrão não mudar (2,5% hoje, nenhum evento com taxa própria) — **não mudar a taxa padrão nas
  Configurações entre esta entrega e a regra**, ou trazer a regra antes desta ~~(o hotfix da taxa e
  do vendedor, Nível 2, é candidato natural)~~ *(costura de 13/10, quarta rodada: a regra não cabe
  no hotfix — ela é a tabela de histórico da taxa padrão, com migration, parte 2 do plano 1e; vir
  antes desta só como entrega Nível 1 própria, tirada da 1e. O recomendado é a restrição,
  `ENCAVALAMENTO.md`, seção 3. E a taxa EducaManto, que o ato congela pela mesma função
  (`_educamanto_commission_rate`), ~~segue a **1e-Q6**, aberta: com a A, entra no histórico e a
  restrição vale também para ela; com a B, o ato congela a do dia, como hoje~~ *quinta rodada:
  a 1e-Q6 não escolheu nenhuma das duas — deu a regra da data de realização (abaixo) e deixou a
  taxa que vale quando ela muda para o repensar da comissão EducaManto (1e-Q1); até lá o ato
  congela a taxa EducaManto do dia, como hoje, e mudá-la nas Configurações não alcança cancelado
  nenhum depois do ato*)*; (2) **data de
  venda corrigida no cancelado** — o
  plano da 1e (quarta rodada) respondeu: a regra é uma **tabela de histórico da taxa padrão**, e
  `_get_commission_rate` lê pela data de venda; então `reaplicar_cancelado` relê a taxa pela data
  nova quando o evento não tem taxa própria (uma linha a mais, e o cenário 16e ganha a variante
  quando a regra existir). A comissão do retido usa essa taxa. *(Revisão de 13/10)* Se a
  correção da taxa (ou da data de venda) no cancelado mexe na comissão **já paga** — o "taxa nunca
  gera diferença" da 1e-Q2 levado ao cancelado — era a **Q17** daqui; *quinta rodada*: A, refaz
  para mais e para menos. A 1e não trata o cancelado.
  *(Quinta rodada, Q16 — "é importante ser tudo bem auditado pela tela das comissões")* **O que
  esta entrega entrega à tela de Comissões da 1e.** Toda linha de ajuste do cancelado (e do corte
  de um dia) grava o evento (`event_id` + `event_title`), o valor (`amount`, negativo no saldo a
  devolver), a paga que acerta (`original_id`) e o motivo em palavras do dono, por constante
  (seção 4). Mostrar é da 1e. Recado à 1e: o vendedor antigo do cancelado com vendedor trocado
  tem de ver o próprio saldo negativo, embora o evento já seja de outro — o recorte "o vendedor
  só vê os eventos dele" da tela por evento (1e-Q4) precisa ler o beneficiário da **linha**
  (`seller_id`), não o vendedor de hoje do evento, senão o desconto some da tela de quem o paga.
  *(Quinta rodada, conferência da **1e-Q6** — "se um evento EducaManto foi realizado dia 1/10, a
  comissão desse evento (tanto do vendedor quanto do [responsável]) deverá ser paga no dia 5 do
  mês seguinte")* **Bate com a Q2 daqui para o responsável.** A Q2 (06/10) deixou a comissão
  EducaManto do cancelado "na data original": a linha a pagar fica no ciclo da data do evento, e
  a linha nova positiva nasce com `payable_from` = data do evento (seção 4, "Linha atualizada no
  lugar nunca muda de data"), que é o que o código faz hoje (`comissoes_ops.py:841-846`: só entra
  no ciclo depois da realização; `ciclo_de_pagamento_expr`, `:188-192`, põe a EducaManto no mês
  da realização, e o repasse desse mês sai no dia 5 do seguinte). A regra da 1e-Q6 é a mesma
  conta. Dois pontos que **não** são desta entrega decidir, e ficam como recado: (a) **a comissão
  do vendedor no EducaManto não existe hoje** — com responsável configurado, o beneficiário único
  é o responsável (`_commission_beneficiary`, `:643-653`), e o que o vendedor ganha é o
  "acréscimo do vendedor" da calculadora, pago por fora (2b-Q4, em branco). Se o 1e ou a 2b
  criarem uma comissão do vendedor no EducaManto, o cancelado a leva como a do responsável — na
  proporção do retido, na data original (Q2) —, e a reconciliação por beneficiário (seção 4) já
  comporta dois beneficiários; o cenário 16c (iv) muda e o cenário 11 ganha o vendedor. Até lá,
  nada aqui. *(Sexta rodada — respondido: 1e-Q7 = B e 2b-Q4 = B, "esse acréscimo do vendedor é a
  comissão do vendedor".)* A comissão do vendedor no EducaManto **é** o acréscimo da calculadora
  (zero sem ele), e a **2b** a cria no evento como uma linha de comissão do vendedor, pela data de
  realização. **No cancelado ela segue a regra da comissão do retido, sem pergunta nova**: a Q2
  daqui fala de "comissão", sem distinguir de quem ("cancelado o evento, BV e comissão caem; se
  sobrar multa contratual — o retido —, os dois saem proporcionais ao que sobrou, na data
  original"), e o dono chamou o acréscimo de comissão. Então: alvo do vendedor no cancelado =
  `comissao_do_retido(acréscimo, retido, venda)` (a mesma função, com o acréscimo como "cheia" do
  beneficiário vendedor), a linha a pagar reduzida no lugar e a linha nova positiva com
  `payable_from` = data do evento (as duas exceções da EducaManto, seção 4), o ajuste de uma paga
  no primeiro repasse aberto do vendedor (D14), a multa ao elenco sem mexer nela (Q10), e a troca
  de vendedor do cancelado passando o acréscimo do retido ao novo (Q16 = A, cenário 16c iv). **Quem
  constrói**: a 2b, que sobe depois desta entrega na ordem A — ela acrescenta o alvo do vendedor
  EducaManto à reconciliação por beneficiário e decide de onde o alvo lê o acréscimo cheio
  (`event_cancellations` congela uma comissão cheia só; ou o valor que a 2b grava no evento, que no
  cancelado só o Superadmin mexe, refazendo as contas — 1c-Q8 e Q11 = C), e roda de novo os
  cenários 11 e 16c daqui. Esta entrega não muda:
  nenhuma tarefa nova. (b) **Ajuste negativo de EducaManto já paga** segue o primeiro repasse aberto (D14),
  não a data do evento — é um desconto, não uma comissão a pagar, e a 1e-Q6 fala de quando se
  paga a comissão; nada muda.
  *(Quarta rodada — recados do plano da 1e)* **A trava da linha paga e o item partido.** A 1e põe
  no modelo uma **trava** para nada mais mudar uma linha de comissão paga (colunas `valor_pago`,
  `liquidada_por_id`, `lote`), parte o item misto da Planilha em dois (o pago, travado, e o que
  falta) em `_build_commission_items` (e no gêmeo da API) e dá `with_for_update` a
  `liquidar_periodo`, que passa a mexer só no que não foi pago. Encostam aqui: (a) **dois pontos
  desta entrega mexem em linha paga**, e a trava tem de deixá-los passar — o `event_id` solto da
  linha paga pela **exclusão** (`aplicar_estorno_comissao`, `cancel_ops.py:173`) e o `event_id`
  trocado na **passagem da venda** do 1º dia (`group_ops.passar_venda`, a única exceção ao "linha
  paga nunca é tocada", 1b-Q5 = B) — nada mais: a reconciliação, o vendedor trocado e o
  recongelamento nunca reescrevem linha paga (sempre ajuste novo), então convivem com a trava
  sem exceção; (b) o **builder** e `liquidar_periodo` são tocados aqui também (a chave `linhas`,
  o `continue` pelo predicado de ciclo; a corrida da seção 4 contra o "pago" da Planilha) — **uma
  branch de cada vez**: a trava pode subir antes desta, como hotfix, e então esta entrega rebaseia
  em cima dela (o `with_for_update` de `liquidar_periodo` fecha de vez a corrida do cenário 30);
  *(costura de 13/10, quarta rodada — as duas "travas" não são a mesma peça, como a 1e as
  separa na seção 9 de lá)*: o **hotfix da trava do lote** (Nível 2, sem coluna, recomendado na
  noite 1, antes desta) leva só `liquidar_periodo` sobre o não pago com `with_for_update`, o item
  misto partido e o "Não pago"/"Alterar status" de linha paga só para quem a **1e-Q5**
  autorizar (*quinta rodada*: A — só o Superadmin, e só para corrigir pagamento marcado por
  engano, com motivo); a **guarda no modelo** (com `valor_pago`, `liquidada_por_id`, `lote`) é da 1e,
  **depois** desta — é ela que tem de nascer deixando passar os dois toques de (a), e o verify
  daqui, que a 1e roda de novo (cenários 9, 38 e 42b), é o que prova;
  (c) o caso 288 × 287 (a comissão própria paga do satélite 287, R$ 137,50, seção 3) passa a
  aparecer na Planilha da 1e como "a pagar R$ 137,50" no item partido: a marca que a passagem da
  venda põe nessa linha (fora da conta da venda) e o item partido da 1e têm de ser lidos juntos no
  `/speckit-plan` das duas — a passagem não pode fazer o 137,50 virar desconto nem pagamento em
  dobro (cenário 42c).
- **2a** (cancelamento pelo sistema — "Solicitar cancelamento" do Comercial): reusa o corpo novo
  de `POST …/cancelar`, o diálogo e o resumo; depois desta. *(06/10 — o que a 2a precisa saber
  daqui, sem editar o plano dela)*: com a Q1 = C, **o pedido pode ser de alguns dias** — pedir no
  principal é pedir a venda inteira (o cancelar do principal leva todos os dias), pedir num dia é
  pedir só aquele dia (o Superadmin informa a venda nova ao decidir). *(Segunda rodada, Q5 = B)*
  Pedir "só o 1º dia" passa a existir: no principal o alcance ("todos os dias" ou "só este dia")
  é escolhido no pedido, não lido do grupo, e **gravado** nele (coluna nova da 2a — por isso a 2a
  passa a ter migration em qualquer resposta). *(Costura de 06/10 — dizia "e vai no corpo do
  cancelar": a 2a desenha, na P17 dela, que a tela de cancelar daqui abre **sem** o alcance
  marcado, com o que o Comercial pediu ao lado; quem decide o `alcance` do corpo é o Superadmin, e
  decidir menos do que o pedido fecha o pedido dizendo o que caiu.)* Os dois vocabulários são a
  mesma escolha: a coluna da 2a grava `venda`/`dia` em todo pedido, e o corpo daqui leva
  `"todos"`/`"so_este_dia"` só no principal com outro dia vivo — `venda` no principal agrupado =
  `"todos"`, `dia` no principal = `"so_este_dia"`; no satélite e no evento sem grupo o corpo não
  leva `alcance` (o plan das duas escolhe um nome só, se quiser). O ponto de
  extensão do laço roda também para o antigo 1º dia e entrega ao fecho do pedido o alcance e o dia
  que passou a guardar a venda (seção 4), para a 2a dizer a quem pediu o que caiu e para onde foi a
  venda. A multa ao elenco é informada pelo Superadmin ao decidir, artista por artista (Q8–Q10 =
  A) — o pedido não a traz; o e-mail ao elenco sai daqui em todo cancelamento (Q11 = B), então a
  2a não manda outro (*quarta rodada*: e o sino ao Casting também sai daqui, 1c-Q10 — o kind
  `evento.cancelado_escala`, *costura de 13/10*; o e-mail
  do ato continua, 1c-Q12 = A, quinta rodada — a 2a não avisa o elenco). Esta
  entrega exporta para ela: `cache_pago_do_evento(event)` (a mesma régua da recusa `cache_pago`),
  a recusa `ensaio`, e o laço dos dias de `cancelar_evento` com um ponto de extensão por dia (é
  onde a 2a pendura o fecho do pedido e a resposta ao autor). O aviso ao elenco e à equipe de
  Ensaio sai daqui (Q11 = B); o aviso a quem pediu é da 2a. O plano da 2a, revisado na mesma rodada
  de 06/10, já usa essa leitura (recusas `ensaio` e `cache_pago`, "principal = venda inteira,
  dia = só aquele dia", fecho do pedido chamado pelo laço da 1b) — sem linha citada aqui, porque
  aquele arquivo está mudando. *(Terceira rodada, 13/10 — conferido com as respostas da 2a)*
  **2a-Q2 = B** ("Informação completa"): o pedido grava o motivo e a devolução combinada inteira
  (Tudo/Parte/Nada, valor, nome e PIX; num dia só, também a venda nova), e o Superadmin a vê **ao
  lado** da tela de cancelar daqui, que **continua vindo vazia** (D27: nenhuma opção marcada,
  nenhum campo preenchido a partir do pedido). Esta entrega não lê o pedido: o diálogo daqui
  aceita um bloco opcional "o que foi pedido", que a 2a monta e passa (o `/speckit-plan` das duas
  escolhe a forma — prop do diálogo ou painel vizinho); sem pedido, o diálogo é o mesmo. Nada no
  corpo do `POST …/cancelar` muda: quem decide `modo`, valor, nome, PIX, `venda_nova` e `alcance`
  é o Superadmin, campo a campo. **2a-Q5 = D** ("Somente superadmin."): só o Superadmin fecha o
  pedido — cancelando (pelo ponto de extensão do laço daqui, que já recebe o alcance e o dia que
  passou a guardar a venda) ou recusando (na 2a). Quem pediu não desiste sozinho; esta entrega
  não ganha caminho de fechar pedido fora do cancelamento. Cancelar direto, sem passar pelo
  pedido, também fecha o pedido aberto do evento — pelo mesmo ponto de extensão, que roda em todo
  cancelamento. *(Conferência de 13/10 — os quatro recados da 2a para cá, plano 2a, seção 11,
  "Fora deste arquivo")* (1) O bloco "o que foi pedido" mostra a devolução combinada (modo, valor,
  nome, PIX e, num dia só, a venda nova) **só para leitura, sem botão de copiar** (D27; P32 da
  2a). (2) O **motivo** do cancelamento também nasce vazio: o motivo do pedido não é copiado para
  ele (o Superadmin escreve o seu; quem vê o motivo do cancelado é a 1c-Q9). (3) O `onSuccess` do
  cancelar e do excluir invalida a faixa do topo (`invalidarSumidosGoogle` — seção 5,
  `lib/eventOps.ts`), porque os dois fecham pedido; esta entrega já precisa disso por conta
  própria, para o marcado que passa a poder ser cancelado. (4) O fecho do pedido é a função da 2a,
  pendurada no ponto de extensão do laço, e ela zera **também a coluna da devolução combinada**
  que a 2a cria; o zerar do pedido que `cancelar_evento` faz hoje (`cancel_ops.py:310-316`) só
  conhece as colunas de hoje, e a 2a o troca pela função dela — esta entrega não toca a coluna
  nova (o verify da 2a confere as colunas a nulo).
- **6b** (marketing: gasto por canal e Desempenho): **lê** a DRE e os Gastos Extras por categoria
  (reusa `dre_ops.py` e `gastos_extras_do_periodo`) e mexe em Gastos Extras (o canal, nas mesmas
  funções em que esta entrega põe a trava); só passaria a editar `_compute_drg` e as duas views se
  a 6b-Q1 for B ou C (mês da festa). Vem depois desta. *(corrigido em 06/10: o texto anterior dizia
  que o 6b toca a DRE; o plano do 6b lista `app/financeiro/routes.py` e `financeiro_read.py` como
  "não se toca".)*
- **6a** (marketing: canal do cliente) *(segunda rodada)*: sobe depois desta e acrescenta três
  colunas de canal à venda; elas têm de passar com a venda quando só o 1º dia é cancelado. A
  `passar_venda` desta entrega move os campos da venda por **uma constante** e as tabelas filhas
  por **uma lista** (seção 4): a 6a só acrescenta os três nomes, sem reescrever a função, e o
  verify dela repete o retrato do cenário 42 daqui (antes = depois) com as três colunas.

**Pode subir em paralelo (arquivos diferentes), com verify cruzado no fim:**

- **3a** (BV do orçamento chega ao evento, 099b): muda a **base** do BV na criação do evento
  (`EventCreatePage.tsx`, `calendar/routes.py:3301`) — não toca `_build_bv_items` nem
  `bv_da_planilha`; mas o verify cruzado de BV das ondas 1–3 (risco "comissão por quatro portas")
  precisa rodar nas duas. Como o BV é raro hoje (1 no espelho), a 3a é quem vai fazer o BV
  do cancelado aparecer de verdade no diálogo de cancelar. *(06/10)* Pela 3a-Q1 = B o BV
  acompanha o valor final na mesma proporção — a mesma ideia que o BV do cancelado segue aqui
  (1b-Q2) e que o corte de um dia aplica ao BV do principal; e a regra nova da 3a (evento com BV
  exige o PIX de quem recebe) é o que garante que o BV proporcional chegue à Planilha com PIX.
  Uma conta de proporção só: se a 3a criar a função de "BV proporcional ao valor", esta entrega a
  reusa (ou o contrário, quem subir primeiro). *(Segunda rodada)* O plano da 3a diz que o pago a
  menos do BV que diminui sem a venda mudar "se paga pela 1b-Q7": a 1b-Q7 deixou o passado
  quieto, e o que acontece daqui para frente — inclusive o BV que diminui depois da comissão
  paga — é a **1b-Q12**, ~~aberta~~ respondida em 13/10 (B, item próprio: o **1e**). A 3a não
  lança acerto de comissão por conta própria; o BV que diminui depois do repasse sobe a base da
  comissão e cai na regra da 1e (a diferença paga no próximo repasse), quando a 1e subir.
  *(13/10, 3b-Q7 — o BV é calculado sobre o total, já com os acréscimos)* Nada muda aqui: o BV do
  cancelado é a proporção do BV **gravado** no acréscimo (`bv_do_retido`, com o cheio congelado),
  e o corte de um dia escala o BV gravado na proporção da venda — os dois leem o número que a
  calculadora gravou, seja qual for a conta que o produziu. *(Costura de 13/10, quarta rodada)*
  A **3a-Q8**, aberta no plano da 3a (o BV em reais lançado à mão na aba Comercial acompanha a
  venda que muda depois, ou fica no valor combinado?), alcança o **corte de um dia** daqui: com a
  A (recomendada lá), o corte o escala como escala todo BV gravado; com a B, esse BV fica no valor
  digitado também no corte (+1 aqui: ler se a linha veio do orçamento ou foi lançada à mão, a
  marca que a B cria na 3a). O cancelamento do evento inteiro não muda em nenhuma resposta — o BV
  sai proporcional ao retido (1b-Q2), o que vale para todo BV. A 3a-Q8 ganhou a frase no "Por
  que importa". *(Sexta rodada, 13/10)* A **3a-Q8 saiu A** (o BV em reais acompanha a venda, para
  baixo e para cima): o corte de um dia escala esse BV como todo BV gravado — o desenho que já
  estava; o "+1 com a B" não nasce.
- **3b** (calculadora: desconto e dias): "valor antes do desconto" e "valor de venda" — a comissão
  cheia congelada lê `sale_value`; sem conflito de arquivo. O desconto é a quarta "porta" da
  comissão: verify cruzado. *(06/10, 3b-Q6 = C pela 1b-Q1: o cancelamento de vários dias — todos
  juntos pelo principal, ou só alguns, com a venda diminuindo — é construído **aqui**, e esta
  entrega sobe antes da 3b. A 3b só o respeita na parte dos dias: os dias que ela cria são
  satélites comuns, e o cenário 27 dela, que dizia "recusado com 'Desagrupe…', como hoje", deixa
  de valer (o plano da 3b já o reescreveu na rodada de 06/10, para só conferir o cancelamento
  daqui no verify dela).
  *(Costura de 13/10)* O desconto como porta da comissão **paga** é da **1e**, que sobe depois
  da noite do desconto da 3b (restrição 23 do `ENCAVALAMENTO.md`) e leva o caso no verify dela
  (cenário 12 de lá, com o desconto); nada da 3b nem daqui muda por isso.
  Pelo D5, a venda continua única no 1º dia: é por isso que o corte de um dia pede o valor novo
  em vez de calculá-lo.)* *(Segunda rodada — o que a 3b precisa saber:)* (1) **3b-Q4 = A**: a
  proposta não tem preço por dia, então quem diz quanto a venda passa a valer ao cancelar um dia
  — ou o 1º dia — é **quem cancela** (o Superadmin), na tela de cancelar; a frase da 3b-Q4 "é a
  comercial" vale para quem **pede** (2a), não para quem decide. (2) **1b-Q5 = B**: cancelar só o
  1º dia passa a venda — com o vínculo do orçamento — ao dia vivo mais cedo, que vira o principal;
  a lista "Dias deste orçamento" vai com o vínculo, e nada na 3b pode guardar o id do principal
  fora do grupo. A frase da 3b "o desenho da 1b segue a recomendação de lá: o 1º dia não se
  cancela sozinho" deixou de valer. (3) A coluna da **premissa 28** da 3b ("qual dia do orçamento
  é este evento"), se existir, é do dia: a passagem não a move nem a zera. (4) **Premissa 36** da
  3b: o corte de um dia — inclusive o do 1º — diminui o valor cheio na mesma proporção da venda,
  para a devolução não virar "desconto concedido" (seção 4; cenários 38 e 42b). (5) O mês da
  venda que passa a um dia de outro mês ~~é a **1b-Q13**, aberta~~ *(13/10)*: a 1b-Q13 decidiu só
  a comissão ("segue sendo a data de venda" — a passagem não a muda); o mês da receita na DRE e o
  do BV na Planilha viraram a **1b-Q15**, ~~aberta~~ respondida A na quarta rodada — o mês do novo 1º
  dia, a regra de hoje (a 3b registrou o mesmo ponto). (6) *(13/10,
  3b-Q7)* O BV calculado sobre o total com acréscimos não muda nada aqui: o cancelamento e o corte
  de um dia escalam o BV **gravado**.
- **2b** (EducaManto: tipo + equipe): toca `_educamanto_responsavel`/`is_educamanto`, que
  `comissao_cheia_do_evento` lê; sem conflito de arquivo, mas o cenário 11 (EducaManto cancelado)
  precisa rodar de novo depois da 2b. *(Segunda rodada, Q5 = B)* No musical EducaManto de vários
  dias, cortar só o 1º dia passa a comissão do responsável junto com a venda, ~~com a data que ela
  tinha (a passagem a marca […])~~ com a data conforme a **Q18** (~~*quinta rodada*, aberta;
  recomendada A~~ *sexta rodada*: **A**: a do novo 1º dia, a realização — a regra da 1e-Q6); o mês da DRE e o do BV na Planilha são a ~~**Q13**~~ **Q15** *(13/10: a Q13
  decidiu só que a comissão segue a data de venda; quarta rodada: Q15 = A, o mês do novo 1º
  dia)*; e o ensaio do 1º dia cai
  com ele, como em todo dia cancelado (1c-Q3 — a Q14 saiu na conferência).
  *(Costura de 13/10, quarta rodada)* Duas irmãs, uma de cada lado: a **Q16** daqui (vendedor
  trocado no cancelado com comissão paga) e a **2b-Q10** (tipo trocado depois do repasse — muda
  a pessoa da comissão) perguntam o que acontece com a comissão paga a quem deixou de ter
  direito; as duas recomendam a régua da D14 (o antigo devolve no próximo repasse, o novo recebe
  inteira — Q16 = A, 2b-Q10 = C). *Quinta rodada*: o dono escolheu exatamente isso nas duas
  (Q16 = A, "saldo negativo em uma comissão futura"; 2b-Q10 = C) — a mesma régua no cancelado e
  no vivo, e a mesma exigência de auditoria na tela de Comissões; as linhas de ajuste das duas
  devem usar o mesmo jeito de gravar o motivo (a constante desta entrega, seção 4), para a tela
  do 1e ler uma coisa só. Na EducaManto a troca de vendedor do cancelado não move comissão (é do
  responsável), então a Q16 não a alcança — salvo se nascer a comissão do vendedor no EducaManto
  que a 1e-Q6 menciona (bullet 1e, acima) — *sexta rodada*: nasce (1e-Q7 = B, 2b-Q4 = B: o
  acréscimo), e a Q16 a alcança pela linha do acréscimo, que a 2b leva à reconciliação (bullet 1e).
  *(Sexta rodada, 2b-Q1 = B)* Os dias do musical nascem todos juntos e agrupados, venda no 1º dia:
  o corte do 1º dia e o cancelamento de alguns dias daqui valem para eles como para todo grupo.
  *(Costura de 13/10, sexta rodada — recados da 2b.)* (a) A coluna nova da 2b
  `educamanto_comissao_vendedor` (a comissão do vendedor da página, em reais) é **dado da venda**:
  entra na constante dos campos que a passagem leva ao novo principal (seção 4, "Muda de dono"),
  ao lado dos 14 — ao contrário de `educamanto_quote_id`/`educamanto_pagina`, que são de cada dia.
  Como a 2b sobe depois (noite 7), quem estende a constante é a 2b; aqui a lista nasce pronta para
  isso (uma constante só). (b) **Ensaio que serve a mais de um evento** (2b-Q7 = B, Peça 3 da 2b):
  a partir da 2b, o cancelamento daqui cancela "todo ensaio que serve **só** ao dia cancelado"
  (`ensaios_so_deste(event)`, função da 2b), não "todo ensaio vivo do evento"; o compartilhado
  segue a **2b-Q14**, ~~aberta (recomendada A~~ *(sétima rodada: respondida **A**)*: continua para os eventos que ficam e sai só a ligação
  com o cancelado; se o cancelado era a origem, a origem passa ao próximo evento vivo; o sino
  `evento.cancelado` à equipe de Ensaio diz que o ensaio continua). Na noite desta entrega a
  ligação ainda não existe, e "todo ensaio vivo" é o mesmo conjunto; a troca da chamada é tarefa
  da 2b, que roda de novo os cenários 11, 16c e 44 daqui. *(Costura da sétima rodada.)* Com a
  **2b-Q15 = B** vale para todo tipo — o SHOW cancelado também deixa de derrubar o ensaio que serve
  a outro show —; com a **2b-Q16 = A**, no musical o ensaio de um dia serve a todos os dias do
  grupo, e cancelar alguns dias não o derruba (cai com o último dia vivo); no SHOW de vários dias é
  a **2b-Q19**, aberta lá (recomendada B). *(Costura da oitava rodada: a 2b-Q19 saiu com regra nova
  — um ensaio só no grupo vale para todos os dias; vários "marcados e associados", cada um os
  seus —, para todo grupo de vários dias, musical e SHOW: o único e os de "todos os dias" continuam
  para os dias que ficam, o de "só estes dias" cai com o último dia escolhido; seção 4, "Ensaio do
  show cancelado e aviso". ~~Se marcar já associa é a 2b-Q21, aberta lá.~~ Nona rodada: a 2b-Q21
  saiu C — a tela pergunta "Vale para" ao marcar o segundo ensaio do grupo.)* A passagem da origem
  reescreve o título do ensaio na Agenda (premissa 41 da 2b). Quem constrói o quê fica dito igual nos três planos: a **1b** (noite
  2) constrói "todo ensaio vivo do cancelado é cancelado", com o sino (1c-Q3, 1b-Q11); a **1c**
  (noite 3) só recusa marcar ou vincular ensaio a cancelado e o filtra das listas; a **2b** (noite
  7) cria a ligação e troca, aqui, a chamada, a passagem da origem e a condição do sino.
  A taxa EducaManto congelada no ato é a do dia, até o
  repensar (1e-Q1; a 1e-Q6 não a decidiu). A migration desta entrega tem **três** tabelas (a 2b
  dizia duas — corrigido lá).
- **4a** (aniversariantes no evento e no portal) *(segunda rodada)*: lê a sugestão do
  aniversariante a partir do formulário de pré-contrato ligado ao evento. A passagem da venda
  leva o formulário ao novo 1º dia (seção 4), então a sugestão segue a venda; se a 4a gravar algo
  por dia (o aniversariante de cada dia), isso é do dia e não passa.
- **1** (298b sinônimos), **4b**, **4c**, **5a**: sem contato (a 6a, acima, e a 4a tocam a
  passagem da venda). A **4b** (checklist
  do coordenador, migration sim) e as de **6a/6b** (prováveis) encadeiam a migration depois desta:
  nunca dois arquivos com o mesmo `down_revision`.

**Conflito de arquivo a vigiar:** `app/financeiro/routes.py` e `app/api/financeiro_read.py` (os
gêmeos) são tocados aqui e na 1c (card e botão) — e na 6b só se a 6b-Q1 for B ou C; uma de cada
vez, nunca duas branches abertas nesses arquivos. `app/calendar/cancel_ops.py` é reescrito aqui e lido pela
2a. `app/gastos/gastos_ops.py` ganha a trava aqui e o canal na 6b. *(06/10)*
`app/calendar/group_ops.py` (desagrupar dia cancelado, `group_events` dos dias vivos e — Q5 = B,
decidida — `passar_venda`) é tocado aqui, na 1c (seletores), na 3b (dias adicionais nascem como
satélites) e na 6a (três colunas na constante da passagem): uma branch de cada vez. `app/notificacoes/notificacoes_ops.py` ganha um
kind aqui (*quarta rodada*: dois — o do Casting, 1c-Q10) e outro na 2a (pedido de cancelamento):
catálogo editado em sequência. *(Quarta rodada)* `app/calendar/casting_ops.py` (`assign_role`, `:150-161`)
entra aqui (*quinta rodada*: 1c-Q12 = A — a condição "cancelado não manda o e-mail de remoção",
que sobe junto do e-mail do ato); a 1c não o toca.
`SpecialExpense.CATEGORIES` ganha "Multa de cancelamento" aqui; a 6b mexe nas categorias de
marketing — a mesma lista.

*(Completude, 02/10)* **Trabalho que aparece duas vezes, aqui e no plano 1c** — precisa de um dono
só antes do specify, senão as duas specs prometem a mesma coisa:

- **Página de Cancelamentos para o Financeiro.** Este plano põe o gate (`api_listar_cancelamentos`
  com FINANCEIRO, seção 4) e o item de menu (`lib/navigation.tsx`, seção 5); o plano 1c põe os
  mesmos dois (`_can_read_cancelamentos()`, `1c:446`; menu, `1c:586`; `docs/01` §4.3, `1c:619`). O
  rascunho divide assim: "o backend da página … lendo o resumo" na entrega 2 e a FR-038 (o
  Financeiro lê) na entrega 3 (`entregas-2-e-3-rascunho.md:9-17`), e a tabela de ondas põe a
  "página de Cancelamentos para o Financeiro" na linha da 1c (`PLANO_BACKLOG_SETEMBRO.md:135`).
  Premissa: **gate e menu ficam na 1c**, junto dos filtros; aqui ficam só o `resumo` no payload e
  o estado `no_banco` na página (obrigatórios, porque o payload muda). Não há usuário ativo com o
  papel (seção 3), então nada se perde no intervalo; o cenário 6 do verify perde a leitura do
  FINANCEIRO, que vai para a 1c. As seções 4, 5 e 6 ainda descrevem o gate e o menu aqui: quem
  fizer o specify aplica esta premissa (ou a contrária, mas numa entrega só).
- **Recusa de agrupar cancelado** (`group_ops.validar_agrupamento`). Na 1c (`1c:442`, `:628`) e,
  pela lacuna da seção 4, aqui. Premissa: **a regra de núcleo sobe aqui** (é o que protege o
  dinheiro congelado entre as duas entregas); a 1c fica com `blocked_reason`, selo e os outros
  dois seletores (ensaio e tag NFC), e tira `validar_agrupamento` da lista dela.
- Arquivos tocados pelas duas, um de cada vez: `app/api/agenda_write.py`
  (`api_listar_cancelamentos`), `pages/EventosCancelamentosPage.tsx`, `lib/eventOps.ts`,
  `components/EventDetail/EventHeader.tsx` (textos do cancelado) e `app/calendar/group_ops.py`.

## 10. Esteira e tamanho

**Nível 1** (constituição VI): migration (duas tabelas; *quarta rodada*: três), endpoints novos (`PATCH …/devolucao`;
*13/10* `POST …/multas`), contrato alterado de outros nove (*13/10*: dez, com o
`PATCH …/comercial` no cancelado; *quarta rodada*: e o `PUT …/acrescimos` e as três rotas de
reembolso no cancelado), e três domínios — agenda, comissões e financeiro (mais Gastos
Extras e o comercial). Esteira completa, um comando por vez, com hífen: `/speckit-specify`
(partindo do rascunho, só as Histórias 3-dinheiro, 4 e 7, FR-013 a FR-021, FR-025 a FR-032 e
FR-037, com as correções de texto que a pesquisa pediu: FR-018 "primeiro repasse aberto", FR-019
"BV pago nunca reescrito", FR-021 sem venda virtual, FR-032 sem a Performance da Home e sem
"meta do Dashboard", FR-034/FR-038 só a parte de backend; *06/10*: mais o cancelamento de vários
dias, o ensaio e o aviso, a recusa de cachê pago e a multa ao elenco, que o rascunho não tem —
Histórias novas, escritas a partir da seção 4 deste plano; e a FR do BV trocada de "negociado"
para "proporcional ao retido"; *segunda rodada*: e a passagem da venda do 1º dia, com a prova de
soma; *terceira rodada*: e os dados de venda editáveis no cancelado, com a multa ao elenco
lançada depois; *quarta rodada*: vendedor, acréscimos e reembolsos no cancelado, o pedido ao
Casting e a lista do elenco do ato) → `/speckit-clarify` (Q1–Q5, Q7–Q12 e Q15 respondidas — a
Q12 fora desta entrega, no 1e —, a Q13 em parte; a Q6 e a Q14 saíram nas conferências; do plano
da 1c, a 1c-Q8, Q10 e Q11 respondidas na quarta rodada; *quinta rodada*: a **1c-Q12** (A), a **Q16** (A) e a **Q17** (A) respondidas; ~~a **Q18**, nova, se ainda estiver em branco~~ *sexta rodada*: a **Q18** (A) respondida — nenhuma aberta) →
`/speckit-plan` (o
`00-integracao.md` já é quase o plan) → `/speckit-checklist` →
`/speckit-tasks` → `/speckit-analyze` (ele cruza artefatos, não o código: conferir contra o
código o que entrar na spec) → `/speckit-implement` → `/speckit-converge`.

**Tamanho G** — pela contagem de arquivos (≈ 20 de backend, 13 do app interno, 4 docs, 4 scripts)
e porque três partes exigem regressão main × branch de dinheiro (extração da comissão cheia, itens
de BV e comissão da Planilha, DRE de todos os meses). Estimativa por fase, na ordem do
`00-integracao.md` §5 (a 303 teve 148 tarefas; esta fica na mesma faixa, 110–140):

1. **Foundational** (~25): migration e modelos; constantes; `verify_NNN.py`, `dre_retrato.py` e
   `contagem_pre_deploy.py` vermelhos (os dois scripts de lista saíram: 1b-Q3 e 1b-Q7); extração de
   `_beneficiario_comissionado` com regressão main × branch; resumo do cancelado (leitura) e
   `cancelados_do_periodo`.
2. **História 4 — comissão** (~30): reconciliação, `primeiro_repasse_aberto`, predicado de ciclo,
   guarda do resync, `event_id IS NULL` nos órfãos, `no_banco` em Comissões, payloads de Comissões
   e Planilha (`commission_lines`, `tipo`, `ciclo`), `formatDate`; o estorno da exclusão no
   primeiro repasse aberto, com o ramo `no_banco` (D23 — revisão de negócio, 02/10; +3 a 5
   tarefas, com o cenário 14b).
3. **História 3 — cancelar e devolver** (~35): `cancelar_evento` novo (marcado inclusive),
   `alterar_devolucao`, `reaplicar_cancelado` (D36), prévia, travas em acréscimos/orçamento/
   comprovantes/`DELETE`, Gastos Extras (trava + correção do "Salvar"), diálogo, bloco
   `cancelamento`, "Resultado do cancelamento", "Alterar devolução", gate FINANCEIRO da página.
4. **História 7 — DRE e comercial** (~25): `dre_ops.py`, `_compute_drg`, as duas views e o
   template, `bv_da_planilha`, Dashboard Comercial, `/admin/desempenho`, ficha da cliente,
   Performance, Jinja `/vendas/`.
5. **Polimento** (~15): docs, typecheck, ruff, telas, contagem do dia do deploy, `verify_303`
   (cenário 12) e `verify_205` de novo.

*(06/10 — as fases que as respostas acrescentam, depois da História 3 e antes do Polimento, cada
uma fechada pelo próprio verify:)*

6. **Venda de vários dias** (~45 com a Q5 = B; eram ~25 sem a passagem): laço do principal sob
   um bloqueio só, regime `dia` com `venda_nova` e o cheio na mesma proporção, reconciliação do
   principal vivo, `_comissao_existente` sem ajustes, custo do grupo sem o dia cancelado
   (`_compute_kpi`, `_group_cost`, data da cobrança), dia cortado sem retido na contagem,
   desagrupar recusado, diálogo com a lista dos dias vivos e o corte de um dia; *segunda rodada*:
   `passar_venda` (campos e tabelas filhas por constante e lista, marca da comissão própria do
   novo principal, ~~a marca que guarda a data da comissão EducaManto a pagar~~ — *sexta rodada*:
   não nasce, Q18 = A (−2) —,
   `alcance`/`novo_principal_id`/`grupo_mudou`, o ponto de extensão da 2a também no antigo 1º
   dia) e o retrato linha a linha; cenários 37–42e.
7. **Ensaio, aviso e cachê** (~21): `cache_pago_do_evento` e a recusa; ensaios no mesmo ato
   (parte de banco de `delete_ensaio`, Google depois do commit com a trava); sino à equipe de
   Ensaio só com ensaio e e-mail ao elenco em todo cancelamento (Q11 = B); multa ao elenco como
   Gasto Extra, artista por artista, com `faltam_dias` (Q8–Q10 = A); cenários 33, 40, 43–45.
8. ~~**Pago a menos**~~ *(segunda rodada: sai — 1b-Q7 deixou o passado quieto; o cenário 26 vira
   a prova de que nada do passado muda, dentro da fase 1.)* ~~No lugar, **só se a Q12 vier para
   esta entrega**: o acerto da venda viva que muda depois da comissão paga — +12 a 15 com B, +15 a
   20 com C, +8 a 12 com D, zero com A —, com o marco do deploy e o cenário 46.~~ *(13/10: a Q12
   foi B como item próprio — o **1e**, depois desta; não há fase 8.)* ~~A **Q13** com A
   (recomendada) não custa nada; com B, +8 a 12~~ A **Q15** (a parte da Q13 que a resposta não
   decidiu) ~~com A (recomendada) não custa nada; com B, +8 a 12 […]; com C, nada aqui~~ *(quarta
   rodada: A — não custa nada, é a regra de hoje)*.
9. *(13/10, 1c-Q7 = A com os dados de venda editáveis — dentro da História 3, antes da fase 6)*
   **Dados de venda do cancelado** (~10; *conferência de 13/10*: ~12):
   `pode_editar_venda_do_cancelado` (~~com o tipo de dado — venda ou correção de dinheiro — para a
   1c-Q8~~ *quarta rodada*: só SUPERADMIN) e a flag; a aba Comercial do cancelado recongelando valor, taxa e cortesia/permuta por
   `reaplicar_cancelado` (~~e o vendedor travado até a 1c-Q11;~~ o gêmeo Jinja recusando); parcelas e
   notas fiscais pela função; `lancar_multas_do_cancelado` extraída do cancelamento e o
   `POST …/multas`; o botão "Lançar multa ao elenco" e os campos da tela abertos pela flag; a
   faixa invalidada no `onSuccess` do cancelar e do excluir; cenários 16b e 45b. *(Quarta rodada,
   ~+15 — ~27 no total, ~28 com a 1c-Q12 = A, quinta rodada)*: a função vira só SUPERADMIN (−1); a troca de vendedor com a
   reconciliação por beneficiário e o `seller_id`/`commission_seller_id` recongelados (+4); os
   acréscimos no lugar por `alterar_acrescimos_do_cancelado`, com o BV cheio recongelado e o PIX
   no payload (+4); os reembolsos pela função (+1); a lista do elenco do ato (tabela, gravação no
   ato, `cancelamento.elenco`, a multa por `elenco_id`) (+3); o sino ao Casting (kind, função,
   frase do diálogo) (+2); a taxa congelada e o recongelar sem a padrão (+2); cenários 16c, 16d,
   16e e 45c (dentro dos itens). 1c-Q12 = A (quinta rodada): +1 (a condição em `assign_role`).
   *(Quinta rodada)* Q16 = A e Q17 = A: ±0 (eram o desenho); os motivos das linhas de ajuste por
   constante e a varredura do 16c cabem na tarefa da reconciliação (±0).

*(Completude, 02/10 — a estimativa não bate mais com o desenho.)* A contagem "≈ 20 de backend, 13
do app interno" é a da primeira versão; depois das duas conferências e desta crítica a seção 5
lista **25 arquivos de backend** (com `group_ops.py` e `user_ops.py`; 26 se a trava do Google
entrar) e **21 do app interno** (8 de `components/` e `lib/` do evento, 5 módulos de tipos, 7
páginas e o menu), e o verify passou de 27 para **38 cenários** (2b, 14b e 28–36), fora cinco
verifies antigos a reescrever ou rodar de novo (`verify_303` cenário 12, `verify_267`, `267b`,
`299`, `205`). A 303 fechou em 148 tarefas com 41 cenários e um domínio só. Leitura honesta:
**150 a 180 tarefas**; o peso a mais está na fase 1 (o arnês main × branch nasce do zero), na
fase 3 (dois diálogos, seis endpoints de Gastos Extras, travas em sete pontos) e no Polimento
(nove telas a abrir e cinco verifies). A D34 fixa que é uma entrega só — não se divide —, mas o
`tasks.md` deve fechar cada
História com o verify dela verde antes de abrir a seguinte, para um corte por limite de uso não
deixar comissão pela metade. Efeito das dúvidas no tamanho: Q4 = B é uma recusa e uma frase (+3
tarefas); Q4 = C mexe na Planilha e nas duas DREs (+10 a 15); Q4 = A é só o aviso no diálogo.
*(06/10: a Q4 foi B — valem os +3, mais a multa ao elenco, abaixo.)*

*(06/10 — o tamanho depois das respostas.)* Q4 = B (recusa, +3) **e** a multa ao elenco (+8);
Q1 = C (cancelamento de vários dias, +25 — era a opção "maior das três"); 1c-Q3 = C (ensaio e
aviso, +10); 1b-Q2 simplifica um pouco (sai o campo e a validação do BV negociado, entra uma
função pura: −3; a conferência de 06/10 devolve +2 — recebedor e PIX do BV a pagar, regra nova da
3a); 1b-Q3 tira a lista dos estornos e põe a do pago a menos (±0, mais a Q7; *a lista do pago a
menos saiu na segunda rodada, 1b-Q7*). A seção
5 passa a **29 arquivos de backend** (mais `event_ops.py`, `notificacoes_ops.py`,
`cobranca_ops.py` e o `agenda_read.py` com o KPI do grupo) e **22 do app interno** (mais o painel
"Grupo comercial" de `ComercialSection.tsx`), e o verify passa de 38 para **48 cenários** (37–46).
Leitura honesta (primeira rodada — superada pelo parágrafo da segunda rodada, abaixo): **210 a
250 tarefas** — ~210 com as menores (Q5 = A e Q7 = A); ~230 com as recomendadas (Q5 = B e Q7 =
B); ~250 com Q5 = B e Q7 = C. Segue uma entrega só (D34), mas com as três fases novas no fim e verdes uma a uma: se
o limite de uso cortar, o que já subiu de dinheiro não fica pela metade. É a maior entrega da
onda; se você preferir dividir, a costura natural é a fase 6 (vários dias) numa entrega própria,
logo depois desta e antes da 3b — decisão sua, não premissa deste plano.

*(Segunda rodada de 06/10 — o tamanho depois das respostas.)* Q5 = B (+20: a passagem da venda
com o mapa do que muda de dono, a comissão própria do novo principal, `alcance` e `grupo_mudou`,
a prova linha a linha com mutação, rollback e a virada do mês — o dobro do que a estimativa de
antes, +15, previa); Q7 sem acerto do passado (−3: sai a lista); Q8–Q10 = A (+1: `faltam_dias`);
Q11 = B (±0, já era o desenho); os pontos que os planos 3b, 2a e 6a/6b trouxeram — cheio na
mesma proporção no corte, ponto de extensão no antigo 1º dia, dia cortado fora da contagem de
cancelados, passagem extensível (+3). Arquivos: os mesmos **29 de backend e 22 do app interno**
(a passagem cabe em `group_ops.py`, `cancel_ops.py` e `comissoes_ops.py`, que já estavam na
lista); o verify passa de 48 para **52 cenários** (o 42 virou 42 a 42e). Leitura honesta:
~~**~235 tarefas** (230–240) sem a Q12, com a Q13 = A e a Q14 = C (+5; A, +3; B, 0); se a Q12
vier para esta entrega, até ~255 (C); com a Q13 = B, +10 a 15.~~ *(Conferência da segunda
rodada)* A Q14 saiu (o ensaio do antigo 1º dia cai, como em todo dia cancelado: −5, a escolha no
diálogo) e a data da comissão EducaManto que passa com a venda fica (a marca: +2). ~~**~232
tarefas** (227–237) sem a Q12 e com a Q13 = A; se a Q12 vier para esta entrega, até ~252 (C); com
a Q13 = B, +8 a 12.~~ A costura possível continua a fase 6.

*(Terceira rodada, 13/10 — o tamanho depois das respostas.)* 1b-Q12 = B **fora** desta entrega
(é o 1e: o "até ~252" deixa de existir; −1 cenário, o 46); 1b-Q13 parcial (±0: a comissão pela
data de venda já era o desenho) e a Q15 com A (±0); 1c-Q7 = A com os dados de venda editáveis
(+10, fase 9: valor e taxa que recongelam, multa ao elenco lançada depois, a função de permissão
única, vendedor travado, dois cenários); 1c-Q6 = A, 2a-Q2 = B, 2a-Q5 = D e 3b-Q7 (±0 aqui: o
bloco "o que foi pedido" do diálogo é montado pela 2a). Arquivos: os mesmos **29 de backend e 22
do app interno** (`agenda_write.py`, `calendar/routes.py`, `cancel_ops.py` e `ComercialSection.tsx`
já estavam na lista); o verify passa de 52 para **53 cenários** (+16b e 45b, −46). Leitura honesta:
~~**~242 tarefas** (237–247) com a Q15 = A; com a Q15 = B, +8 a 12. Se a confirmação da 1c estender
ao Comercial a edição dos dados de venda do cancelado, nada muda no tamanho (uma função e três
cenários).~~ *(Conferência de 13/10)* +2 na fase 9: o gate da função nas quatro rotas de parcelas
e notas fiscais, a cortesia/permuta no recongelar e a faixa invalidada ao cancelar e excluir.
**~244 tarefas** (239–249) com a Q15 = A; com a Q15 = B, +8 a 12. As abertas do plano da 1c que
mexem aqui: a **1c-Q8** (quem edita) não muda o tamanho — a função já recebe o tipo de dado; a
**1c-Q11** com B, +2 a 3 (recebedor e PIX do BV e reembolsos pela função), com C, +6 a 8 (mais o
vendedor e o valor dos acréscimos recongelando); a **1c-Q10** com A, +2 a 3 (a multa tardia de
quem saiu da vaga). A costura possível continua a fase 6.

*(Quarta rodada, 13/10 — o tamanho depois das respostas.)* 1b-Q15 = A (±0, era o desenho);
1c-Q8 = A (−1: a função sem o tipo de dado); 1c-Q11 = C (+9: vendedor com a reconciliação por
beneficiário, acréscimos no lugar com o BV recongelado, reembolsos pela função — o "+6 a 8" de
antes não contava que `substituir_acrescimos` não serve no cancelado); 1c-Q10, fluxo novo (+5: a
lista do elenco do ato, a multa por ela, o sino ao Casting); 1e-Q2 (+2: a taxa congelada e o
recongelar sem a padrão — a regra da data de venda em si não é daqui); 1c-Q12 (*quinta rodada*:
A, +1). Arquivos: **30 de backend** (mais `casting_ops.py`, *quinta rodada*: certo, com a 1c-Q12
= A) e os mesmos **22 do app interno**; o verify passa de 53 para **57 cenários**
(16c, 16d, 16e e 45c). Leitura honesta: **~260 tarefas** (254–266) com a Q15 = A e a 1c-Q12 = A.
A costura possível continua a fase 6. *(Revisão de 13/10, quarta rodada)* Com as duas perguntas
que a revisão abriu: ~~**Q16** = A (recomendada) ±0, é o desenho; B −2 a 3 […]; C ±0. **Q17** = A
(recomendada) ±0; B ou C +3 a 5 […]. Os **~260** valem com as duas recomendadas.~~ *(Quinta
rodada, 13/10)* Q16 = A e Q17 = A, 1c-Q12 = A: o tamanho **não muda** — **~260 tarefas**
(254–266), **31 arquivos de backend** (com `casting_ops.py`) e 22 do app interno, **57
cenários** (o 16b, o 16c, o 44 e o 45c ganham variantes e a varredura do motivo, sem cenário
novo). A **Q18**, nova (a data da comissão EducaManto no corte do 1º dia, nascida da 1e-Q6): com
a A, recomendada, −1 a 2 (a marca da EducaManto que passa com a venda não nasce) — **~258**;
com a B, ±0 — ~260. *(Sexta rodada, 13/10)* **Q18 = A**: a marca não nasce — **~258 tarefas**
(253–263; a faixa encolheu, nenhuma dúvida aberta), 57 cenários (o 42c perde a variante da B).
A resposta à 1e-Q7 (a comissão do vendedor no EducaManto, o acréscimo) não soma aqui: segue a
regra do retido pela reconciliação por beneficiário que já existe, e quem a liga é a 2b, que sobe
depois (seção 9, "1e").

**Migrations**: uma, `down_revision = "a7c3e91f4d28"`, só `create_table`; o ensaio de migração
destrutiva não se aplica (nada é alterado nem apagado), mas o `startCommand` roda `flask db
upgrade` no deploy — reproduzir o build num venv 3.11 antes do push, como na 303.

*(Completude, 02/10 — o que faltava dizer da migration.)* **Nome provisório**:
`<id>_dinheiro_do_cancelamento.py`, escrita à mão (`flask db migrate` é proibido). **Reversível**:
o `downgrade` derruba as duas tabelas (*quarta rodada*: três), as filhas (`event_cancellation_bvs`
e `event_cancellation_elenco`) primeiro; nenhuma coluna
de tabela existente muda. **Tipos e índices**: dinheiro em `Numeric(12, 2)` (como
`commission_payments.amount`), `event_id` UNIQUE em `event_cancellations`, índice na FK da filha
para o cancelamento (CASCADE); FKs para `users` conforme a seção 4 (Travas).
**Dados existentes**: nenhum backfill e nenhum script no Shell do Render — cancelado anterior é
`legado` por ausência de linha. **Reverter o deploy não é simétrico**: antes do primeiro
cancelamento real, voltar o código é limpo; depois dele, o código antigo encontra linha de
comissão `a_pagar` ainda ligada a evento cancelado e a zera na primeira abertura de Comissões ou
da Planilha (`should_have`, `comissoes_ops.py:822`, `:835-838`), e o `downgrade` apagaria o
congelamento (venda, cheia, BV cheio, imposto, e — 06/10 — o antes/depois da venda de cada dia
cortado) sem volta. *(06/10)* Mais dois efeitos sem volta que o rollback não desfaz: os ensaios
apagados junto com o show (banco e Google) e os e-mails já enviados ao elenco. *(Segunda
rodada)* E a venda passada de um dia a outro (Q5 = B) fica onde foi: o código antigo a lê como
um grupo comum, com o novo principal guardando a venda — consistente, mas não volta sozinha. A migration
continua uma só e só `create_table`: a categoria "Multa de cancelamento" é texto
(`SpecialExpense.category`, `String(30)`), o kind do sino é texto, e o regime `dia` é valor de
coluna nova. Depois do primeiro cancelamento real,
defeito se corrige **para a frente** (hotfix `NNNb`), não com rollback nem `downgrade`.

**Scripts que o dono roda no Shell do Render** (o classificador bloqueia `--execute` por SSH):
nenhum previsto. Só leituras, que podem ir por SSH: `contagem_pre_deploy.py` (`cancelled_at IS NOT
NULL`; `a_pagar` negativas com `event_id`; `no_banco` por mês; devolução com `disbursement_type`
nulo; devolução pendente ligada a evento; ciclos de soma zero; BV em satélite). Nenhum script de
lista ou de escrita do passado: o `listar_estornos_orfaos.py` saiu com a 1b-Q3 e o
`listar_comissao_paga_a_menos.py`, com o seu `--execute`, com a 1b-Q7 (segunda rodada — o
passado fica quieto). *(06/10: os "se" da Q1 e da Q2 que estavam aqui foram resolvidos — Q1 = C
entrou na fase 6 acima; Q2 = A não muda a consulta de BV nem a data da comissão EducaManto.)*

*(Completude, 02/10)* **O que a contagem do dia do deploy ainda não contava** (o espelho é de
01/10; produção muda até lá): eventos **marcados** pela 303 esperando esta entrega (D35 — são
eles que serão cancelados primeiro); comprovantes **sem valor** e eventos com **pago maior que a
venda** (22 e 22 no espelho); grupos com dias no futuro (Q1); eventos futuros com **cachê pago**
(Q4 — zero no espelho); cancelados sem venda nem comprovante; usuários ativos com papel
FINANCEIRO. *(06/10)* Mais: shows futuros com ensaio (16) e os escalados deles; usuários ativos
com papel ENSAIO (2); escalados futuros sem e-mail (0); talentos escalados sem PIX no cadastro
(para a multa); BVs não pagos de evento futuro sem recebedor ou PIX (1 no espelho — o cancelamento
vai pedi-los). *(Segunda rodada)* Sai a lista do pago a menos (1b-Q7: o passado fica quieto);
entram, para a passagem da venda, os grupos com dia futuro em que o principal não é o dia mais
cedo (3 dos 7 no espelho) ou que cruzam a virada do mês (0), e os satélites com comissão própria
(1 paga e 1 cancelada). Todas leituras, no mesmo `contagem_pre_deploy.py`.

**Deploy**: sozinha, à noite, em lote com nada (é a entrega que mais mexe em dinheiro da onda 1);
*(costura de 13/10, quarta rodada)* depois dos dois hotfixes da noite 1 — o da taxa e do vendedor
(mesmo `PATCH …/comercial` do gate do cancelado) e o da trava do lote (mesmo `liquidar_periodo` e
mesmo `_build_commission_items`) —, rebaseada sobre eles; e, até a regra da taxa pela data de
venda subir (1e), sem mudança da taxa padrão nas Configurações (seção 9, bullet 1e);
backend e frontend no mesmo push, com a trava de capacidade do diálogo cobrindo a janela em que o
bundle novo encontra o backend antigo. Antes: contagem do dia em produção. Depois: um cancelamento
de evento **descartável** criado no sistema (o `gcal_delete` remove do Google; é o único caminho
que escreve lá), a DRE do mês aberta nas duas telas, a Planilha do mês seguinte e a tela de
Comissões — e o `docs/03` com "EM PRODUÇÃO desde …" conferido pelo endpoint (`/health` mente).
*(06/10)* O descartável **não pode ter artista de verdade escalado**: em produção o cancelamento
manda e-mail ao elenco em todo cancelamento (Q11 = B; *quinta rodada*: continua, 1c-Q12 = A) e o
sino ao Casting pede que tirem e avisem pelo WhatsApp gente de verdade (1c-Q10) — escalar só usuário de teste com e-mail da casa, ou ninguém (o
contrato anexado basta para o diálogo oferecer "cancelar"). Nem ensaio ligado: o ensaio sairia do
Google de verdade (aqui é o esperado, mas o teste não precisa dele).

*(Completude, 02/10 — o que o deploy cruzado e o teste de depois deixam.)*

- **O evento descartável do teste fica para sempre e conta.** Para o diálogo oferecer "cancelar"
  ele precisa de venda, comprovante, contrato ou escalado (sem nada disso `pode_excluir` manda
  excluir, `cancel_ops.py:114`). Cancelado, entra em `n_cancelados` do mês: a DRE de outubro passa
  a mostrar "Retido de cancelamentos R$ 0,00" (a linha aparece por quantidade, não por valor), o
  card da 1c conta 1, e ele mora na página de Cancelamentos. Título que diga que é teste. Se a
  premissa "cancelado sem dinheiro nenhum não conta" (seção 8) entrar, o teste usa um evento com
  contrato anexado e sem venda, e não deixa rastro na DRE.
- **Janela do deploy (~1 min de 502, backend e frontend trocam separados).** Bundle antigo ×
  backend novo: cancelar sem `modo` → 400 legível (seção 4); `kpi` ausente no cancelado já é
  opcional no tipo; a página de Cancelamentos antiga lê `devolucao`, que fica um ciclo. Sobra um
  caso sem tratamento e sem volume: linha `no_banco` na tela de Comissões antiga (o tipo não a
  conhece) — zero linhas hoje. Bundle novo × backend antigo: a trava de capacidade do diálogo
  cobre o cancelar; "Alterar devolução" só aparece com `event.cancelamento`, que o backend antigo
  não manda. Um `POST …/cancelar` que pegue o 502 pode ter gravado: a segunda tentativa recebe 409
  "já cancelado" — a tela trata esse 409 recarregando o evento, não como erro.
- **Nenhuma variável de ambiente nova** (XIV): a trava do Google reusa a chave da 303, que nasce
  destravada em produção e travada com banco em localhost.

## 11. Conferência

### Conferência de código — 01/10/2026

Refutador de código, `main` em `f6ad283`. Método: cada `arquivo:linha` reaberto nesta base; cada
"o código faz X" lido na função (não na docstring); cada número da seção 3 rodado de novo pelo
`sql_ro.py`; cada spec/doc/decisão citada aberta. Bloco gravado por partes, na ordem em que foi
conferido.

**Bloco A — cancelar, API da agenda, modelo, 303** (conferido)

- `cancel_ops.py` aberto inteiro (405 linhas): `cancelar_evento` `:254-341` e a ordem interna,
  `_registrar_devolucao` `:176-209`, `resumo_impacto` `:95-143`, `aplicar_estorno_comissao`
  `:146-173` (sem ramo `no_banco`, datas copiadas em `:166-167`), `listar_cancelamentos`
  `:344-405`, `total_recebido`, `pode_excluir`, `EventoMarcadoError` — batem. As 22 linhas da 303
  conferem (`git diff --stat 14cec75 HEAD`), e nada mudou em `app/financeiro`, `app/gastos` nem
  em `financeiro_read.py` desde `14cec75`.
- `agenda_write.py`: `_can_delete` `:85`, `api_cancelar_evento` `:553-585`, os dois `except`
  (`:581-584`), `api_listar_cancelamentos` `:665-674` — batem. `_CAN_DELETE = {SUPERADMIN}`
  (`calendar/routes.py:68`).
- `models.py`: `:297`, `:400-407`, `:415-439`, `:631`, `:946-956`, `:1066-1075`, `:1091`, `:1860`,
  `:1865`, `:2376` (relação no filho, `:2399-2402`) — batem. `constants.py:573-575` e o head
  `a7c3e91f4d28` (nenhuma migration aponta para ele) — batem. `config.py:145-165` e o único uso
  da trava (`sumico_ops.py:713`, só na devolução ao Google) — batem.

_(retomado em 02/10 — o revisor de 01/10 foi cortado depois do Bloco A; os blocos seguintes são
da retomada, gravados conforme conferidos)_

**Bloco B — resto da agenda: exclusão, 303, leitura do evento** (conferido, retomado em 02/10)

- Batem: `agenda_write.py:575-580` (a API não passa `remover_do_google`), `:1231`, `:1467`,
  `:1610`, `:1641`, `:1666`; `_delete_event` e o estorno em `routes.py:339-341`;
  `_delete_event_flow` (`:4232-4237`); `sumico_ops.desmarcar` (`:262-290`); `_serialize_logs` lê
  `naive` como UTC; `_compute_kpi` soma todo gasto aprovado do grupo e o BV cheio; `kpi` só sai
  com `show_financeiro` (`agenda_read.py:1080-1083`).
- **Refutado e corrigido** — `resumo_impacto`: a consulta de comissões é `:107-110`, não
  `:102-105` (ali estão os escalados).
- **Refutado e corrigido** — `sumico_ops.desmarcar(event, motivo="cancelado")` **estoura
  `ValueError`** hoje: `_MOTIVOS_DE_DESMARCAR` é `{reapareceu, devolvido}` (`sumico_ops.py:60-62`,
  `:279-280`). O "se a constante não cobrir" da seção 5 virou certeza: o motivo novo entra no
  conjunto. E `desmarcar` devolve `False` sem escrever quando `not event.is_google_missing`, que
  já é falso com `cancelled_at` preenchido (`models.py`, propriedade `is_google_missing`): na
  ordem fixa do cancelamento a marca tem de sair **antes** de gravar `cancelled_at`, senão
  `google_missing_since` fica preenchido para sempre e o aviso do sino não é dado como lido.
- **Faltava e acrescentei** — o gêmeo Jinja da exclusão: `POST /events/<id>/delete`
  (`calendar/routes.py:4337-4365`, `delete_calendar_event`) chama `_delete_event_flow` direto,
  **sem** `pode_excluir`. A recusa de cancelado só em `api_delete_event` não fecha o caminho do
  estorno órfão; ela vai no núcleo `_delete_event_flow`, como a 303 fez com o marcado (seções 4 e
  5 corrigidas). A rota só responde pelo domínio direto do backend (`PARADA`), mas existe.
- Ajustes de faixa (função inteira): `api_impacto_exclusao` `:488-503`, `api_delete_event`
  `:508-548`, `_role_flags` `:155-204`, `_compute_kpi` `:352-421`, `EventLog` em `:321-327`,
  docstring "de toda métrica" em `cancel_ops.py:264-265`.
- O sync não toca cancelado: `_candidatos` filtra `cancelled_at IS NULL` (`sumico_ops.py:447`) e
  `marcar` também (`:228`) — a tabela nova não entra no caminho de exclusão do sync por evento
  cancelado; entra só por `_delete_event` (CASCADE do backref cobre).

**Bloco C — comissão, Planilha, DRE, vendas** (conferido, retomado em 02/10)

- `comissoes_ops.py` lido de `:168` ao fim. Batem: `ciclo_de_pagamento_expr` `:188`,
  `liquidar_periodo` `:219`, `comissao_exibida_do_evento` `:259-293` (`:285-286`),
  `_month_scoped_query` (`:300`), `_pending_reversals_query`, `_estornos_do_mes` `:358-372`,
  `_event_commission` `:656-686`, `_com_marca_do_ciclo` `:732`, `_sync_commission_payment` `:804`
  (`should_have` `:816-826`, `:822`, `:835-838`), `_resync_pending_commissions` `:879` e as duas
  chamadas da API (`financeiro_read.py:566`, `:670`); `STATUS_LABELS` sem `no_banco`; os dois
  literais 5 (`financeiro_read.py:720`, `routes.py:1058`).
- `financeiro/routes.py`: `_compute_drg` `:205` e as chaves do dicionário, filtro de cancelado
  `:282`, gastos extras `:294-301`, `:279`, ticket médio `:327-330`, `_build_bv_items` `:870`,
  consulta Jinja do BV `:1043-1052`, `_build_commission_items` `:904` (`:918-925`) — batem.
  `financeiro_read.py`: `:185`, `:188-189`, `:230`, `:233`, `:243-250`, `:550`, `:648`,
  `:706-714` — batem. A Tendência das duas telas (`routes.py:399-403`,
  `financeiro_read.py:369-373`) **não** filtra cancelado hoje, e Recebimentos Previstos também
  não: o desenho já trata os dois.
- `vendas_ops.py` `:169`, `:154-157`, `:249`, `:344`; `dashboard_service.py:37, 157, 172, 192`;
  `admin_config_read.py:119` (sem filtro de cancelado); `compute_performance`
  (`dashboard_service.py:267-330`, sem filtro de cancelado); `clientes_read.py` e
  `client_ops.py` sem `cancelled_at` — batem com o que o desenho muda.
- **Refutado e corrigido** — EducaManto `payable_from`: `:845-846`, não `:851-852`;
  `if total == 0: continue` em `:936-937`, não `:933-934`; status do item em `:939-944`, não
  `:938-943`; filtro de `_pending_reversals_query` em `:333-336`.
- **Faltava e acrescentei** — (1) `no_banco` tem de entrar também na **outra** cópia inline de
  `get_month_summary_by_seller` (`:423`, lista de vendedores do mês), senão vendedor só com
  `no_banco` some do resumo; (2) `pay_seller_month` (`:517-518`) varre `_pending_reversals_query`
  sem mês — o `event_id IS NULL` é o que impede o "Pagar Mês" de outro mês de liquidar o ajuste;
  (3) a tela Jinja `comissoes()` (`routes.py:1496-1523`, `:1532`) tem cópia própria das duas
  consultas e fica de fora (seção 2 e 4). **Atenção ao revisor de negócio**: o risco transversal
  copiado na seção 1 diz "a tela de Comissões iguais nos dois lados"; o desenho deixa a Jinja
  divergente de propósito (dívida no `docs/05`, a tela só responde pelo domínio direto do
  backend). Não é base de nenhuma Q da seção 7, mas é uma escolha que o risco do plano proíbe à
  letra.

**Bloco D — Gastos Extras e telas do app interno** (conferido, retomado em 02/10)

- `gastos_ops.py`: `_log` `:85`, `_validate_expense_data` `:194` (ramo `:222-238`),
  `approve_expense` `:321`, `reject_expense` `:333`, `delete_expense` `:356`,
  `link_expense_to_event` `:363`, `edit_expense` `:381` (`:424-427`, `:435-436`) — batem.
  `gastos_write.py` `:49`, `:82`, `:99`, `:117`, `:153`, `:172` e `gastos_read.py:31` — batem.
  "Devolução a cliente" está em `SpecialExpense.CATEGORIES` (`models.py:1070-1072`): o "Salvar"
  antigo apaga tipo, nome e PIX mas **mantém a categoria** — o `filtro_devolucao` por categoria
  acha as vítimas.
- Frontend, todas as linhas reabertas: `ExcluirEventoDialog.tsx` `:31`, `:68-70`, `:106-110`,
  `:218-221`; `EventHeader.tsx` `:348-356`, `:408-420`; `SumiuDoGoogleBanner.tsx:68-69`;
  `eventOps.ts:132`; `ComercialSection.tsx:94`; `EventosCancelamentosPage.tsx:29-32`;
  `ComissoesPage.tsx:40-43`; `ResumoSection.tsx:399`; `GastosExtrasPage.tsx` `:155-158`,
  `:315-316`, `:528` — batem.
- **Refutado e corrigido** — `formatDate` de `ComissoesPage.tsx` mostra um dia antes em **toda**
  data sem hora (não só nas de borda); nas de borda o erro troca o mês.
- **Faltava e acrescentei** — a conta da cliente mora em `app/clientes/client_ops.py`
  (`get_client_detail`, `total_sales` em `:158`), não em `clientes_read.py`: entrou na seção 5.

**Bloco E — números da seção 3** (conferido, retomado em 02/10)

- As 15 consultas da tabela rodadas de novo pelo `sql_ro.py`: **todas reproduzem** (0 cancelados;
  0 devoluções; estornos 151 e 211 `pago`; 72/142/20/0 por status com as mesmas somas; 0 e 0;
  59 / R$ 185.825,49 / 0 / 1; 32 linhas e R$ 4.577,11; 28 de 59; 10 de 553; 0/1/0 de BV; 2
  EducaManto `a_pagar` — por `event_type` e por título dão o mesmo; 35; Figurino 57, Outros 23,
  Manutenção 7, Marketing 4; 0 pendente; 0 marcados).
- **Refutado e corrigido** — "35 eventos com venda e sem linha: cancelar um deles passa a criar a
  linha": 32 dos 35 são de dois vendedores com `receives_commission = false` (cheia zero, nada
  nasce). Só 62, 69 e 203 criariam linha. Corrigidos a linha da tabela, o bullet de "O que isso
  decide" e o cenário 10 do verify.
- **Refutado e corrigido** — "o sistema os deu por liquidados pelo 'Pagar Mês'": a auditoria
  (`audit_logs`) mostra que foi o "pago" do item da **Planilha** (`liquidar_periodo`), clicado de
  novo em ciclo já pago — julho pago em 05/08 (37 linhas), re-marcado em 10/08 (38); agosto pago
  em 09/09 (43), re-marcado em 23/09 (44). `pay_seller_month` não aparece na auditoria desses
  dias. Corrigidos a seção 3 e a base da **Q1** (datas: 23/09, não "depois de 17/09"; "repasses
  de 05/08 e 05/10" não tem lastro — o de agosto saiu em 09/09).
- **Muda a base da Q1** — (a) pela auditoria, os dois repasses saíram antes de os estornos
  existirem: o sistema não registrou desconto nenhum; (b) "lança o ajuste à mão na Planilha" não
  existe: só dois pontos do código criam `CommissionPayment` (`cancel_ops.py:162`,
  `comissoes_ops.py:867`) e nenhum endpoint lança comissão manual — "à mão" é abater no PIX, por
  fora. O texto da pergunta e do Recomendado foi ajustado só nesses fatos; a recomendação (A)
  ficou. O revisor de negócio decide se (b) muda a recomendação.

**Bloco F — specs, pesquisa, decisões e docs citados** (conferido, retomado em 02/10)

- `docs/specs/PLANO_BACKLOG_SETEMBRO.md`: a linha 1b da tabela de ondas (`:134`), os fatos 3 e 4
  (`:38-45`), a recontagem (`:75-77`), D14, D16, D22, D23, D25–D29, D30–D33, D34, D35, D36
  (`:96-110`) e os riscos transversais (`:179-194`) — as citações da seção 1 são literais.
- Rascunho (`entregas-2-e-3-rascunho.md`): FR-013 a FR-021, FR-023, FR-025, FR-031, FR-032,
  FR-037, FR-038 e as Histórias 3, 4 e 7 dizem o que o plano atribui a elas (FR-018 "primeiro
  repasse ainda não liquidado"; FR-019 "BV já pago nunca reescrito"; FR-032 cita Performance e
  meta, que a seção 10 manda tirar).
- Pesquisa: `00-integracao.md` §1 (modelo), §2 (endpoints), §3 (funções), §4 (emendas 17–32),
  §8 (`docs/05`); `frente-comissao.md` C1–C12; `frente-cancelar-dados.md` D1–D11;
  `92-verificacao-da-spec-sintese.md` P3 — existem e batem com o que o desenho condensa.
- `docs/05_DIVIDA_TECNICA.md:469` (dívida 47), `docs/decisoes/PARADA_REMOCAO_JINJA.md` (Jinja do
  financeiro só pelo domínio direto do backend; eventos 62, 69, 203), `docs/01` §4.3,
  `specs/303-…/verify_303.py` (guarda de `calendar_auto_sync_at` `:927`, cenário 12 `:2339`),
  `specs/205-loja-interacoes-virtuais/verify_205.py` — existem.
- **Refutado e corrigido** — `falta = alvo − Σ vivas` não é a regra da pesquisa: é
  `falta = alvo − Σ(pago + no_banco)` (frente de comissão, C1, linha 17). Com "Σ vivas" o ramo
  `falta == 0 → cancela toda a_pagar` apagaria a própria comissão do retido.
- **Refutado e corrigido** — beneficiário da linha nova: o plano trazia a versão da frente de
  comissão ("linha mais recente em qualquer status, senão o beneficiário lido na hora"); a
  emenda 18 do `00-integracao.md` §4, que é a que vale, diz `commission_seller_id` congelado
  para linha nova e o `seller_id` de quem recebeu para ajuste de liquidada. Seções 4 e 8.
- **Refutado e corrigido** — a dívida 47 está registrada para o funil
  (`vendas_ops.list_closed_sales`), não para a DRE: a DRE tem o mesmo padrão, sem registro.
- **Corrigido (ambiguidade)** — "D10 emendada" do diálogo é a D10 da frente `cancelar-dados`
  da pesquisa, não a D10 do dono; `cancel_ops.py:135-137` na lista de riscos da seção 1 é a
  linha da base antiga (hoje `:153-155`).
- **Faltava e acrescentei** — a promessa "chega na próxima entrega" mora em mais três lugares
  além do banner: `EventHeader.tsx:39-41` e `:440-441` e `EventoMarcadoError.MENSAGEM`
  (`cancel_ops.py:56-59`), que segue respondendo a exclusão do marcado; `verify_303.py:167`
  (`MSG_MARCADO`) compara essa mensagem. E `resumo_impacto` precisa devolver `acao: "cancelar"`
  para todo marcado (hoje decide só por `pode_excluir`, `:114`). Seções 4, 5.
- **Refutado e corrigido** — "`git archive` + comparador do `verify_303`" em "O que reusar": o
  `verify_303.py` não tem arnês main × branch (o `subprocess` de `:1047` é só a prova da trava
  de ambiente) e nenhum verify versionado usa `git archive`; é desenho da `frente-verify.md`
  nunca construído. O que existe para reusar é `GoogleFalso`, a guarda de ambiente, a trava de
  e-mail e `_esperar_threads`.
- Espelho: o dump é da madrugada de 01/10 (não "30/09"); anotado na seção 3 sem mudar o título.

**Bloco G — o que o batedor não citou: outros consumidores, gêmeos, verifies** (retomado em
02/10)

- **Comprovantes** — `api_edit_payment` e `api_delete_payment` já são só do Superadmin (403,
  `agenda_write.py:1647-1648`, `:1672-1673`); a 409 nova só alcança `api_add_payment`. Cenário
  16 do verify corrigido (CASTING: 409 no comprovante, 403 no `PATCH …/devolucao`).
- **Tela do evento** — a grade "Resultado" é de `ComercialSection.tsx:102` (lê `data.kpi`,
  `:81`), não de `ResumoSection.tsx` (**refutado e corrigido** nas seções 4 e 5);
  `lib/agenda.ts:519` (`kpi?`) e `EventDetailPage.tsx:127-134` entram na lista.
- **Tipos dos contratos** — moram em `lib/financeiro.ts`, `lib/vendas.ts`, `lib/adminConfig.ts`,
  `lib/gastos.ts`, `lib/clientes.ts`, não nas páginas; `exportComissoesCsv`
  (`financeiro.ts:309`) é mais um consumidor do resumo de Comissões. Linha nova na seção 5.
- **Página de Cancelamentos para o FINANCEIRO** — o item de menu é só do SUPERADMIN
  (`lib/navigation.tsx:494-501`); sem ele o gate novo não tem porta. Linha nova na seção 5.
- **Verifies que quebram** — `verify_267.py:278-289` (lê `kpi["commission"]` de evento com
  `cancelled_at` gravado à mão); `verify_303.py` também pela mensagem `MSG_MARCADO` (`:167`,
  `:2350`); `verify_267b.py` e `verify_299.py` para rodar de novo; os de `scripts/db/` da 224,
  224c, 187, 158 e 199 envelhecem. Seção 5 (Scripts / verify).
- **Outros escritores conferidos e sem surpresa**: `cancelled_at` do evento só é gravado em
  `cancel_ops.py:310`; `CommissionPayment` só nasce em `cancel_ops.py:162` e
  `comissoes_ops.py:867`; `EventPayment` nasce em `routes.py:1012`, `:1101` e `:4050` (os
  handlers Jinja já estão na lista de dívidas); `substituir_acrescimos` tem dois chamadores
  (`agenda_write.py:1500` e o Jinja `routes.py:883`) e o no-op no núcleo cobre os dois;
  `bv_payment_status` é escrito pela Planilha (`financeiro_write.py:163`, Jinja
  `routes.py:1182`) e preservado por recebedor + PIX em `comercial_ops.py:114-116`;
  `figurino/producao_ops.vincular_gasto` só mexe em `figurino_producao_id`; `portal_ops` e
  `portal_rating_ops` já filtram cancelado.

**Fechamento da conferência de código** (02/10/2026)

- **Afirmações conferidas**: cerca de 190, contando o Bloco A de 01/10 — todo `arquivo:linha`
  das seções 1, 2, 4, 5 e 9 reaberto na `main` em `f6ad283`; as 15 consultas da seção 3 rodadas
  de novo; as citações do plano de setembro, do rascunho, da pesquisa e dos `docs/` abertas.
- **Refutadas e corrigidas (21)** — o que dizia → o que é:
  1. comissões de `resumo_impacto` em `:102-105` → `:107-110`;
  2. `desmarcar(motivo="cancelado")` "se a constante não cobrir" → hoje estoura `ValueError`; e
     a marca sai **antes** de `cancelled_at`;
  3. `DELETE /api/events/<id>` recusar cancelado "fecha o caminho" e `calendar/routes.py` "nada
     no fluxo" → a rota Jinja `POST /events/<id>/delete` não passa por `pode_excluir`; a recusa
     vai no núcleo `_delete_event_flow`;
  4. EducaManto `payable_from` em `:851-852` → `:845-846`;
  5. `if total == 0` em `:933-934`, status do item em `:938-943`, filtro dos estornos em
     `:334-337` → `:936-937`, `:939-944`, `:333-336`;
  6. `formatDate` erra "nas datas de borda" → em toda data sem hora;
  7. "35 eventos sem linha: cancelar cria a linha" → só 3 (62, 69, 203); 32 são de vendedor
     sem `receives_commission`;
  8. estornos históricos "liquidados pelo 'Pagar Mês'" → pelo "pago" do item da Planilha,
     re-clicado em ciclo já pago (auditoria de 10/08 e 23/09);
  9. Q1: "liquidado depois de 17/09", "repasses de 05/08 e 05/10", "lança o ajuste à mão na
     Planilha" → 23/09; repasses de 05/08 e 09/09, ambos antes de o estorno nascer; não existe
     lançamento manual de comissão;
  10. `falta = alvo − Σ vivas` → `alvo − Σ(pago + no_banco)`;
  11. beneficiário da linha nova "linha mais recente em qualquer status" → `commission_seller_id`
      congelado (emenda 18 do `00-integracao.md`);
  12. dívida 47 como registro da DRE → é do funil de vendas; a DRE tem o mesmo padrão;
  13. "`git archive` + comparador do `verify_303`" para reusar → não existe; nasce aqui;
  14. grade "Resultado" em `ResumoSection.tsx` → `ComercialSection.tsx:102`;
  15. comprovantes "409 para quem não é SUPERADMIN" nos três endpoints → corrigir e excluir já
      são 403 para os demais; a 409 só alcança o `POST`; cenário 16 do verify;
  16. "textos que mentem" `cancel_ops.py:135-137` (seção 1) → `:153-155` na base de hoje;
  17. faixas de função: `api_impacto_exclusao`, `api_delete_event`, `_role_flags`,
      `_compute_kpi`, `EventLog` do cancelamento, docstring de `cancelar_evento`;
  18. histórico "3 h adiantado" → 3 h **antes** do horário real (redação ambígua);
  19. "dump de 30/09" → dump da madrugada de 01/10;
  20. cenário 24 "em setembro / novembro" → mês do cancelamento / mês do evento;
  21. "D10 emendada" → é a D10 da pesquisa, não a do dono.
- **Não conferidas** (motivo):
  - "Cancelar" com zero uso, estorno de −114,14 inexistente e "Sumiços: 0" **em produção** — só
    pelos documentos (`PLANO:65`, `:76`, `docs/03:306`); o espelho concorda (0 cancelados, 0
    marcados), mas produção não foi consultada;
  - se os estornos 151 e 211 foram abatidos por fora de algum repasse — só o financeiro sabe
    (é a Q1);
  - comportamento em execução (o "Salvar" que apaga a devolução, o histórico 3 h antes, o
    `gcal_delete` sem trava) — provado lendo o código dos dois lados, não rodando o app;
  - as contagens "recontar em produção" da seção 3 e da seção 10.
- **Faltava e acrescentei**: a rota Jinja de exclusão e a recusa no núcleo; a tela Jinja
  `comissoes()` com cópia própria das consultas e o `pay_seller_month` que varre estornos sem
  mês; `no_banco` na segunda cópia inline (`comissoes_ops.py:423`); a promessa "próxima
  entrega" em `EventHeader.tsx:39-41`, `:440-441` e em `EventoMarcadoError.MENSAGEM`, mais
  `acao: "cancelar"` para o marcado; `client_ops.py`, os módulos `lib/*.ts` de tipos,
  `lib/agenda.ts`, `lib/navigation.tsx` e `exportComissoesCsv` na lista de arquivos;
  `EventReimbursement` fora de "pago"; os verifies que quebram (`verify_267.py:278-289`,
  `MSG_MARCADO` do `verify_303`) e os que rodam de novo (`267b`, `299`); a quebra dos 35 por
  vendedor; a auditoria dos dois estornos.
- **Para o revisor de negócio**: (1) a base da **Q1** mudou — os dois repasses saíram antes de
  os estornos nascerem, e "ajustar à mão" não tem tela; (2) o risco transversal "tela de
  Comissões igual nos dois lados" é contrariado de propósito pelo desenho (a Jinja fica de
  fora, dívida) — se isso precisa de pergunta ao dono, é decisão sua; (3) a **Q3** tem resposta
  escrita no rascunho (FR-026: "somando **todas** as devoluções do evento"), que não é decisão
  do dono; (4) o reembolso cobrado da cliente (`EventReimbursement`) não é "pago": vizinho da
  **Q2** que o plano não citava. Q2 e Q4 seguem com a base conferida (2 linhas EducaManto
  `a_pagar`; `payable_from` = data do evento em `comissoes_ops.py:845-846`).

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, base `main` em `f6ad283`. Conferido contra as D1–D36 e as "Premissas minhas"
do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`), a lista do que o dono já contrariou, as respostas
de 30/09 (`specs/303-sync-nao-apaga-venda/spec.md:82-107`), o rascunho congelado
(`entregas-2-e-3-rascunho.md`: Clarifications `:96-134`, Histórias 3, 4 e 7, Casos de borda
`:409-460`, FR-013 a FR-032, Fora de escopo e Premissas `:777-841`), a pesquisa
(`00-integracao.md` §4 e §7, `frente-comissao.md` C12), os planos 1c, 2a e 3b nos pontos em que
se cruzam com este, e o código e o espelho onde uma dúvida dependia de um fato. Nenhuma "Resposta
do dono" estava preenchida. Bloco gravado por partes — o que está escrito aqui já foi aplicado no
texto. *(Os números "Q1…Q4" dos blocos de conferência de código acima são os da numeração
**antiga**; a tabela de troca está logo abaixo.)*

**Numeração nova da seção 7** (o `DUVIDAS.md`, o `ENCAVALAMENTO.md` — `:379`, `:498`, `:553`,
`:570` — e o plano 2b — `:860` — citam a antiga; quem os consolidar troca):

| Antiga | Virou |
|---|---|
| Q1 (os dois estornos antigos) | **Q3**, sem a opção C e com o estorno de −R$ 92,39 dentro |
| Q2 (dinheiro pago depois do cancelamento) | premissa da seção 8 (D14 + D36) |
| Q3 (devolução lançada à mão antes do cancelamento) | premissa da seção 8 (D14 + D22) |
| Q4 (comissão EducaManto a pagar) | **Q2**, agora junto do BV negociado, que tem o mesmo problema |
| — | **Q1**, nova: venda de vários dias (grupo) |

**Conflitos com decisão, corrigidos.**

- **Q1 antiga, opção C** ("a feature trata os dois estornos automaticamente no deploy") reabria a
  **D16** — o de −R$ 170,00 "só entra se o financeiro confirmar que não foi descontado". Opção
  **removida**. A pergunta (hoje Q3) deixou de perguntar *se* o financeiro confere (decidido) e
  ficou só com o que a D16 não diz: *como* o desconto entra (à mão no PIX ou lançado pelo
  sistema) e que o estorno de −R$ 92,39, nascido depois da D16, segue a mesma regra.
- **Estorno da exclusão "como está"** (seções 4, 5, 8 e a lista do `docs/05`) contrariava em
  silêncio a **D23** — "a correção 224g (estorno no ciclo certo…) vai junto, porque é a mesma
  função" — e a resposta de 30/09 ("apaga como hoje, e o estorno contra o vendedor sai",
  `spec.md:97-99`). A 224g é o fato 3 do plano, que é `aplicar_estorno_comissao`; depois desta
  entrega ela só serve à exclusão, e foi de exclusão que nasceram os dois estornos que existem
  (151 e 211: zero cancelamentos em produção). Deixá-la copiando as datas da venda manteria o
  defeito exatamente onde ele aconteceu, com o resumo do plano dizendo o contrário. **Desenho
  corrigido** para a decisão: o estorno da exclusão nasce no primeiro repasse aberto e `no_banco`
  é tratada como paga. A objeção da pesquisa (C12: o órfão pode aparecer em dois meses na tela de
  Comissões) ficou registrada como dívida, e o `/speckit-plan` reconfere. Espelho: **zero**
  eventos hoje com comissão paga que o botão Excluir aceitaria (consulta na seção 3).
- **BV não pago de satélite e de venda virtual cancelados** ficava na Planilha pelo valor cheio
  (`bv_da_planilha`: "não mexe") — contra a **D23**, "BV de cancelado fora da Planilha" (fato 4).
  **Desenho corrigido**: nesses regimes o BV só aparece se já pago, como no `legado`. Zero casos
  (0 BV em satélite).
- **Resumo do topo** dizia que a maior dúvida era "os cancelamentos feitos antes desta entrega" e
  "como a devolução se liga aos comprovantes" — o primeiro não é dúvida (zero cancelados; D35
  garante que nenhum nasce) e o segundo é a D14. Reescrito.

**Removidas da seção 7 (viraram premissa — a decisão já responde).**

- **Q2 antiga — "dinheiro pago depois do cancelamento (multa) entra como comprovante e sobe o
  retido e a comissão?"** A D14 dá a conta ("mesmo % sobre pago − devolvido") e a D36 dá a porta
  (só o Superadmin lança comprovante em evento cancelado, com retido e comissão recalculados). A
  multa paga depois tem a mesma natureza do sinal retido, que a D14 já comissiona; a opção C
  antiga (comprovante "multa", fora da base da comissão) criava uma exceção que nenhuma decisão
  pede. Premissa nova na seção 8, com a porta aberta para o dono discordar. O vizinho que a
  conferência de código apontou — o reembolso cobrado da cliente (`EventReimbursement`) — entrou
  como premissa ao lado: não é "pago"; **zero** registros na base (seção 3).
- **Q3 antiga — "devolução lançada à mão antes do cancelamento conta?"** A D14 e a D22 definem
  retido = pago − devolvido, e devolvido é o que voltou para a cliente; a opção B antiga pedia
  uma "marca de origem" (técnica) para sustentar uma distinção que a decisão não faz. Zero
  devoluções no espelho. Premissa nova na seção 8, com o efeito na DRE escrito.

**Acrescentada.**

- **Q1 nova — venda de vários dias (grupo comercial).** Era regra escrita como decidida em três
  lugares (abertura da seção 4, o diálogo, a premissa "Satélite" da seção 8) e apontada como
  pendência por dois outros planos sem que ninguém perguntasse (plano 3b, `:954-958`, "a 1b decide se o
  diálogo explica"; `ENCAVALAMENTO.md:336-338`). Duas coisas dentro dela: (a) o desenho **muda**
  o que a tela aceita hoje — o satélite hoje é cancelado com devolução (`cancelar_evento` só
  barra o líder, `cancel_ops.py:289-292`; o diálogo mostra o bloco de devolução a todo evento
  que não é líder, `ExcluirEventoDialog.tsx:174-283`) e passa a sair só com o motivo; (b) com a
  D5 ("dias adicionais, agora") toda venda de vários dias vira grupo, e cancelar a venda inteira
  vira "soltar os dias, cancelar o principal, cancelar cada dia". Números na seção 3 (7 grupos,
  1 com dias no futuro). Recomendado: A (como hoje nesta entrega; B e C sobem com a 3b).

**Virou pergunta (estava escrito como decidido).**

- **Premissa "Satélite cancelado sai sem devolução; líder exige desagrupar"** → Q1 (acima).
- **"A Planilha mostra o BV negociado no mês do evento"** (História 4 do rascunho, aceite 4;
  seção 4, Planilha) → entrou na **Q2**, junto da comissão EducaManto. É a mesma decisão — o que
  ainda falta pagar de um cancelado espera a data de um evento que não vai acontecer? — e a
  pesquisa só tinha levantado a metade EducaManto ("comunicar ao dono", `00-integracao.md:389`).
  As opções passaram de duas para quatro (os dois ficam / os dois vêm / só o BV / só a EducaManto).

**Cada dúvida, pelo crivo (negócio? o código responde? já decidida? formato? linguagem?).**

- **Q1 (grupo)** — negócio (escopo e o que acontece com o dinheiro de um dia cancelado). O código
  diz o que é hoje, não o que deve ser. Não toca decisão: a D5 cria o caso, não o resolve.
- **Q2 (BV negociado e comissão EducaManto: quando se paga)** — negócio (quando o parceiro e o
  responsável recebem). A D26 diz **quanto** o parceiro recebe, não **quando**; a D14/FR-018
  falam do desconto de comissão já paga, não da linha a pagar. O texto antigo trazia
  `payable_from`, `a_pagar` e "nota de ciclo como guarda": reescrito na língua do dono; o
  detalhe técnico ficou nas seções 4 e 10. Recomendação (A) mantida.
- **Q3 (os dois estornos antigos)** — negócio (o que acontece com o que já existe no banco).
  Parte dela estava decidida (D16) e foi tirada da pergunta (acima). O texto perdeu `pago`,
  `event_id`, "estorno órfão" e o nome do script; ganhou os títulos dos dois eventos e as datas
  da auditoria. A base que a conferência de código corrigiu (os repasses saíram antes de os
  estornos nascerem; não existe lançamento manual de comissão) está no "Por que importa" e
  **não** mudou a recomendação (A): mudou o custo dela, que agora está escrito — a Planilha do
  mês vai mostrar uma comissão maior do que o PIX. Caiu para o fim porque é um acerto único de
  R$ 262,39; as outras duas mudam a regra de todo cancelamento.
- Nenhuma dúvida era puramente técnica. Todas terminam em "?", têm "Por que importa",
  "Recomendado" com motivo, opções excludentes e "Resposta do dono" em branco.

**O que ficou como premissa nova na seção 8, e por que não é pergunta.**

- **Cancelar continua sem volta** — é a 224, e o dono respondeu a D36 já sabendo ("Cancelar não
  tem volta", `00-integracao.md:385`). A consequência nova (cancelado não pode mais ser
  excluído, nem o do teste pós-deploy) ficou escrita.
- **Mês do cancelamento = mês do registro no sistema** — a D30 e a D33 dizem "mês do
  cancelamento" e o sistema só conhece uma data; campo de data retroativa seria regra nova.
  Escrito por causa dos eventos marcados que esperam esta entrega (D35).
- **Elenco sem aviso do sistema** — é a FR-022 da 303, em produção, mais a D24 (a produção avisa
  no WhatsApp). `cancelar_evento` não manda e-mail (`cancel_ops.py:254-341`).
- **Cachê do cancelado fora da Planilha e da DRE** — o código já responde
  (`financeiro/routes.py:701`, `:282`); e o dono, em 30/09: "se foi pago é porque foi realizado".
- **Ficha da cliente** — D33 aplicada à cliente; estava só na seção 4.
- **Quem lê e quem age; papel Financeiro sem usuário ativo** — o espelho responde (seção 3).
- **Tela Jinja de Comissões de fora** — era o ponto (2) que a conferência de código deixou para
  este revisor. Não é pergunta: o risco transversal é do plano, não do dono; a tela só responde
  no endereço direto do backend (`frontend/server.js:253-264`). Ficou explícita como premissa e
  dívida, em vez de contrariar o risco em silêncio.
- **Operação nos dias 1 a 5** e **desconto de vendedor sem repasse futuro** — riscos da
  pesquisa (`00-integracao.md:404`, `:432`) que só existiam lá; escritos onde o dono lê.

**Procurado e não virou pergunta (seções 4 e 8).** Reli cada frase que decide regra: nome e PIX
obrigatórios em Tudo/Parte e imposto só "com nota" (D27, D32 e FR-013); devolução já paga só
aumenta (D28, FR-015a); BV negociado só corrigível enquanto não pago e BV pago nunca reescrito
(D36, FR-019, e "o único que podemos ter pago e ter sido cancelado é a comissão"); comissão no
banco tratada como paga (FR-017 — zero linhas `no_banco` hoje, "comunicar"); devolução pendente
barra o cancelamento, acréscimos e orçamento travados, comprovante só do Superadmin (guardas que
sustentam a D28 e a D36, não regra nova para o dono); retido em margens e fora de ticket médio
(FR-030, derivado da D30); nota a emitir com selo e nota fiscal do cancelado fora de escopo;
cancelado anterior como `legado` (zero casos; D35 garante que nenhum nasce); página de
Cancelamentos lida pelo Financeiro (linha 1c do plano; a fila de pedidos é a premissa 19 da 1c).
Nenhuma muda regra em relação a uma decisão ou ao que o sistema faz hoje.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 1b: 4 → 3 dúvidas,
textos novos), `README.md`, `ENCAVALAMENTO.md` (`:379`, `:498`, `:553`: "1b-Q4" → **1b-Q2**;
`:570`: a linha da 1b; `:336-338`: a pendência do grupo agora é a 1b-Q1, e com resposta A ela
passa para a 3b) e o plano 2b (`:860`, "1b-Q4" → 1b-Q2). O plano 3b ganha, se a 1b-Q1 for A, o
"cancelar todos os dias juntos" (hoje o cenário 27 dele só diz "recusado, como hoje").

**Resumo.** Removidas: 2 perguntas (Q2 e Q3 antigas → premissas) e 1 opção (C da Q1 antiga,
contra a D16). Acrescentada: 1 (Q1, grupo). Viraram pergunta: 2 regras escritas como decididas
(satélite/líder → Q1; mês do BV negociado → Q2). Viraram premissa: as 2 perguntas removidas, mais
10 regras que estavam só no desenho ou na pesquisa (reembolso cobrado da cliente; cancelar sem
volta; mês do registro; elenco sem aviso; cachê do cancelado; ficha da cliente; quem lê e quem
age; tela Jinja de Comissões; operação nos dias 1 a 5; desconto sem repasse futuro). Números
novos na seção 3: grupos, exclusão com comissão paga, datas das comissões EducaManto, reembolsos
e usuários por papel. Conflitos com decisão corrigidos: 4 (D16 na
opção C; D23 no estorno da exclusão; D23 no BV não pago de satélite e virtual; resumo do topo).
**Perguntas na seção 7: 3 (Q1–Q3)**, todas com "Resposta do dono" em branco.

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283`. Pergunta única: o que falta para este plano virar
spec sem surpresa na esteira. Nada do que existia foi reescrito; cada acréscimo está marcado
*(completude, 02/10)* na seção em que entrou e listado aqui, na ordem em que foi gravado. Código e
espelho reabertos só onde a lacuna dependia de um fato.

**Lacunas preenchidas** (uma linha cada; o texto está na seção indicada):

1. **Agrupar evento cancelado** (seção 4, Travas): `validar_agrupamento` não recusa cancelado e a
   recusa só estava na 1c, que sobe depois; a regra de núcleo vem para cá.
2. **Comprovante de cancelado pelo Jinja** (seção 4, Travas): como dívida, quebrava em silêncio a
   invariante "comissão = alvo"; vira recusa de uma linha nos três handlers.
3. **`delete_user` × vendedor congelado** (seção 4, Travas): FK nova para `users` sem bloqueio
   correspondente → 500 ao excluir usuário; quinto bloqueio e `SET NULL` em `updated_by_id`.
4. **Google na ordem fixa + trava de ambiente (XIV)** (seção 4, `cancel_ops`): a ordem não dizia
   onde entra o `gcal_delete`; vai depois do commit, fora do bloqueio, e passa a respeitar
   `CALENDAR_SUPPRESS_EVENT_WRITES` (hoje o cancelamento escreve no Google real pelo espelho).
5. **Concorrência cancelar × "pago" da Planilha** (seção 4, `cancel_ops`): `with_for_update` sem
   `populate_existing` lê objeto velho; molde `sumico_ops._bloquear_e_revalidar`.
6. **Migration** (seção 10): faltavam reversibilidade, tipos/índices e o aviso de que rollback e
   `downgrade` deixam de ser limpos depois do primeiro cancelamento real (corrigir para a frente).
7. **"Deve falhar" por papel** (seção 6, cenário 28): faltavam sem sessão (401), 404 antes do 403,
   FINANCEIRO tentando cancelar, MARKETING/ENSAIO/ARTISTA_3D, e o "Ver como" (flag × gate).
8. **Classes de cenário sem verify** (seção 6, cenários 29–36): agrupar cancelado; corrida com o
   "pago" da Planilha; Google que falha, trava ligada e "Sincronizar" em cancelado; pago maior que a
   venda (22 eventos) e comprovante sem valor (22 comprovantes); evento passado com cachê pago;
   excluir usuário congelado; marcado que é principal ou satélite; a devolução na Planilha.
9. **Limpeza do verify** (seção 6): cancelado não se exclui mais pela API; devolução apagada antes
   de `_clear_event_side_tables` (que só desvincula); ajustes antes das originais; o aquecimento da
   Planilha deixa salários e recorrentes no espelho.
10. **Q4 nova (seção 7) — evento com cachê já pago pode ser cancelado?** Decisão de negócio que o
    plano tratava como premissa ("o cachê do cancelado sai da Planilha e da DRE"): vale também
    para cachê **já pago** (`_pagamentos_query`, `financeiro/routes.py:669-705`; DRE `:282`), o
    diálogo só mostra "N pessoa(s) escalada(s)" (`ExcluirEventoDialog.tsx:37`) e o dono disse que
    o caso "não acontece" — mas nada impede. Espelho: 215 eventos com cachê pago (958 cachês,
    R$ 379.822,50), todos passados; 0 futuros. Consulta: `SELECT count(DISTINCT e.id), count(*),
    sum(r.cache_value) FROM event_roles r JOIN calendar_events e ON e.id=r.event_id WHERE
    r.payment_status IN ('pago','no_banco') AND e.cancelled_at IS NULL`. Recomendado B (recusar),
    como pergunta — não como texto decidido.
11. **Textos dos `docs/` que passam a mentir** (seção 4, Docs): `docs/04:301-303`, `:336`, `:142`;
    `docs/02:464-465`, `:1458-1459`, `:1749`; `docs/01:770-771`, `:1577` e a tabela de modelos;
    `docs/05:491`, `DEVELOPMENT.md` e `CLAUDE.md` §4 se a trava entrar; `docs/00` não muda.
12. **Arquivos que faltavam na seção 5**: `app/calendar/group_ops.py`, `app/admin/user_ops.py`,
    os três handlers Jinja de comprovante em `calendar/routes.py`, e os textos da trava.
13. **Trabalho duplicado com a 1c** (seção 9): gate + menu do Financeiro na página de
    Cancelamentos estão nos dois planos (a tabela de ondas os põe na 1c, `PLANO:135`) e a recusa
    de agrupar cancelado também; cada um ganhou um dono só, e a lista de arquivos em comum.
14. **Tamanho** (seção 10): a contagem "≈ 20 + 13 arquivos" e "110–140 tarefas" era da primeira
    versão; hoje são 25 de backend, 21 do app interno e 38 cenários — leitura de 150 a 180
    tarefas, com cada História fechada pelo próprio verify antes da seguinte.
15. **Deploy cruzado e teste pós-deploy** (seção 10): o evento descartável conta para sempre em
    `n_cancelados` de outubro; o 409 "já cancelado" depois de um 502 não é erro; `no_banco` no
    bundle antigo é o único caso sem tratamento (zero linhas); nenhuma env nova.
16. **Gêmeo Jinja não citado** (seção 4, Gêmeos): a view Jinja `event_detail` é o segundo chamador
    de `comissao_exibida_do_evento` e, com `kpi` ausente na API, passa a ser o **único** leitor do
    ramo de cancelado — decidir entre deixar em 0 (dívida) ou mudar a função.
17. **Cancelado sem dinheiro nenhum** (seção 8): 6 eventos futuros (e o do teste) cancelariam como
    regime `venda` zerado e abririam a linha "Retido R$ 0,00" na DRE; premissa de só contar quem
    tem venda ou pago. Consulta: eventos futuros com `sale_value` zero, sem `event_payments`, com
    escalado ou contrato, por `event_type`.
18. **Comprovante sem valor** (seções 6 e 8): 22 comprovantes com `amount` nulo fazem o "pago"
    contar menos; o impacto avisa (chave opcional nova). Consulta: `SELECT count(*), count(DISTINCT
    event_id) FROM event_payments WHERE amount IS NULL`.
19. **Contratos que faltavam na tabela** (seção 4, Contratos): `POST …/grupo` com 409 para
    cancelado; `comprovantes_sem_valor?` e `cache_pago?` no impacto; o bloqueio novo em
    `DELETE /api/admin/users/<id>` (`admin_users_write.py:255-271`).
20. **Princípios de tela** (seção 4, Frontend interno): `MoneyInput`/`formatBRL` nos campos novos
    (IX), transição e `useReducedMotion` no diálogo novo (XI), todo 409 novo com frase em
    português e o "já cancelado" recarregando a tela (V); X não se aplica.
21. **Contagem do dia do deploy** (seção 10): faltavam os marcados pela 303, comprovante sem
    valor, pago maior que a venda, grupos futuros, cachê pago em evento futuro, cancelado sem
    dinheiro e usuários FINANCEIRO ativos.

**Passado pela lista e sem lacuna** (conferido, nada acrescentado):

- **Pagamento programado e recorrente**: parcelas do evento — 5 em toda a base, nenhuma com
  vencimento futuro (`SELECT count(*), count(*) FILTER (WHERE i.due_date >= '2026-10-02') FROM
  event_installments i JOIN calendar_events e ON e.id=i.event_id WHERE e.cancelled_at IS NULL`);
  Recebimentos Previstos já ganha o filtro no desenho. A lista de cobranças da Home (299) já tira o
  cancelado pelo principal (`cobranca_ops.py:252`, `:420`). Contas recorrentes e salários não
  tocam evento.
- **E-mail**: `cancelar_evento` não envia nada e o desenho não acrescenta envio; o lembrete de
  convite já pula cancelado (`invite_reminders.py:59`, `:91`). A única escrita externa é o
  `gcal_delete` (lacuna 4).
- **Sync × cancelado**: o ciclo e o "Sincronizar" não tocam cancelado (`calendar/routes.py:2208`;
  `sumico_ops.py:228`, `:447`); o link do Google já sai nulo no cancelado
  (`agenda_read.py:717`), então "Sincronizar" e "Editar no Google Agenda" **já** somem — a linha
  do `EventHeader.tsx` na seção 5 ("esconder Sincronizar/Editar no Google") é conferência, não
  código novo.
- **Caminho de exclusão**: tabela nova por CASCADE do `backref` (molde `Event3DDismissal`,
  `models.py:2393-2401`), sem tocar `_clear_event_side_tables`; o sync não apaga cancelado; a
  exclusão de cancelado é recusada no núcleo. A FK de `commission_payments.event_id` não tem
  `ondelete`, mas o `backref` sem cascade (`models.py:981-986`) anula o vínculo no delete — só
  importa para a limpeza do verify (lacuna 9).
- **Portal, público e Artista 3D**: nenhum endpoint deles muda; `portal_ops` e
  `portal_rating_ops` já filtram cancelado. O revendedor EducaManto só alcança `/api/educamanto/*`
  (`app/__init__.py:44`).
- **Papel novo, env nova, módulo novo em `app/api/`, componente novo em `@manto/ui`**: nenhum —
  nada a registrar em `seed.py`, `app/api/__init__.py` ou `packages/ui/src/index.ts`.

**Não conferido**: produção (contagens só pelo espelho de 01/10); os números de linha do plano 1c
citados na seção 9 foram lidos hoje, mas aquele arquivo está em revisão na mesma rodada e pode
mudar.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 1b: 3 → 4 dúvidas,
Q4 nova) e `README.md`; `ENCAVALAMENTO.md` e o plano 1c (o dono único do gate/menu do Financeiro
e de `validar_agrupamento`, seção 9); a seção 10 deste plano ainda diz "as três Q" no
`/speckit-clarify` — são quatro.

**Resumo.** 21 lacunas preenchidas: 5 de desenho que mexem em dinheiro ou integridade (1–5:
agrupar cancelado, comprovante pelo Jinja, `delete_user`, ordem e trava do Google, bloqueio que
relê); 3 premissas novas (16–18: tela Jinja do evento, cancelado sem dinheiro, comprovante sem
valor); 1 pergunta nova de negócio (10: Q4); 3 de verify (7–9: nove cenários novos, 28–36, e a
limpeza); 4 de esteira (6, 14, 15, 21: migration, tamanho, deploy, contagem); 5 de contratos,
docs, arquivos, telas e encavalamento com a 1c (11, 12, 13, 19, 20). **Perguntas na seção 7: 4
(Q1–Q4)**, todas com "Resposta do dono" em branco; nenhuma resposta existente foi tocada.

### Respostas do dono aplicadas — 06/10/2026

Base `main` em `f6ad283`. Aplicadas as quatro respostas deste plano (1b-Q1 a Q4) e as duas que
outros itens mandaram para cá (1c-Q3 = C e 3b-Q6 = C), mais o que a 3a-Q1 e a regra nova do PIX
do BV tocam aqui. As linhas "Resposta do dono" e "Leitura" e o texto das Q1–Q4 não foram tocados:
abaixo de cada Leitura entrou só a linha "Consequência no plano". Código reaberto onde a resposta
pedia um fato; números novos pelo `sql_ro.py` (espelho de 01/10). Bloco gravado por partes,
conforme aplicado.

**O que cada resposta mudou**

- **1b-Q1 = C (e 3b-Q6 = C)** — sai a recusa do principal (`cancel_ops.py:289-292`) e o aviso do
  diálogo (`ExcluirEventoDialog.tsx:174-190`, `:283`). Entra a subseção "Venda de vários dias"
  (seção 4): cancelar o principal leva todos os dias vivos sob um bloqueio só, com pago = soma
  dos comprovantes de todos os dias; cancelar um dia (regime `dia`) pede a venda nova, devolve
  Parte ou Nada ligada ao dia, e a comissão do principal vivo vai ao novo alvo pela mesma
  reconciliação. Achados no código que a regra nova toca: `_comissao_existente`
  (`comissoes_ops.py:776-801`) sobrescreveria o ajuste do principal vivo — passa a ignorar
  `original_id`; `_group_cost` (`:615-620`) e o KPI do grupo (`agenda_read.py:355-363`) somariam
  o cachê do dia cancelado — passam a ignorá-lo, e a dívida "cachê de satélite cancelado em
  `_group_cost`" sai da lista; desagrupar o dia cancelado passa a 409. Abriu a Q5.
- **1b-Q2 = A com regra** — BV do cancelado = proporção do retido, conta ao vivo como a comissão
  (`bv_do_retido`), na Planilha do mês do evento; sai a coluna `negotiated_amount`, o campo do
  diálogo, a validação `_validar_bv` e o `bv_negociado` dos dois contratos. A D36 ("corrigir BV
  negociado") vira "o BV acompanha o comprovante"; se ainda deve existir ajuste manual é a Q6.
  O exemplo do verify não muda de número (BV 40 = 200 × 400 ÷ 2.000).
- **1b-Q3 = A com exceção** — estornos 151 e 211 ficam como estão; `listar_estornos_orfaos.py`
  sai e entra `listar_comissao_paga_a_menos.py`. O espelho mostra a exceção: R$ 77,00 em 3
  eventos cuja venda subiu depois da comissão paga (causa viva, `comissoes_ops.py:865`) e
  R$ 308,88 em 3 eventos sem linha — um vendedor só. Abriu a Q7.
- **1b-Q4 = B com regra nova** — recusa `cache_pago` (uma função só, que a 2a importa); multa
  ao elenco como Gasto Extra "Multa de cancelamento" lançado pelo diálogo, no mês do
  cancelamento. Abriu a Q8, a Q9 e a Q10.
- **1c-Q3 = C com aviso** — ensaios do show cancelado saem no mesmo ato (parte de banco de
  `delete_ensaio` sem commit; Google depois do commit, com a trava da 303); aviso à equipe de
  Ensaio e ao elenco. Achado: o sistema não grava quem marcou o ensaio (`event_ops.py:1625-1661`,
  `calendar/routes.py:2520`, `:2244-2252`) — premissa "quem marcou = equipe de Ensaio"; canal e
  alcance são a Q11.

**Varredura do texto da opção não escolhida** (o que ainda descrevia A na Q1, "negociado" na Q2,
conferência da D16 na Q3, "elenco sem aviso" e "ensaio é da 1c"): reescritos o cabeçalho e o
resumo; a abertura da seção 4; as recusas de `cancel_ops`; o modelo (`negotiated_amount`); o
resumo, `alterar_devolucao` e `bv_da_planilha`; a linha EducaManto "com B ou D…"; o "desagrupar
destrava o principal"; os contratos de `POST …/cancelar` e `PATCH …/devolucao`; o diálogo, a
tela do cancelado, a Planilha e os princípios de tela; o "Portal ou público"; os `docs/04` e
`docs/05` a escrever; "O que NÃO fazer"; a seção 5 (scripts); os cenários 4, 5, 11, 16, 17, 26,
29, 33 e 35 e a limpeza; os portões; a introdução da seção 7; as premissas "satélite sem
devolução", "BV negociado congelado", "listagem dos órfãos", "BV negociado no mês do evento é a
Q2", "BV negociado corrigível", "cancelar sem volta", "elenco sem aviso", "cachê do cancelado",
"fora de escopo: `_group_cost`" e "quem lê e quem age"; na seção 9, a 1c, a 2a, a 3a ("BV
negociado aparecer") e a 3b ("com Q1 = A … ficam para a 3b"); na seção 10, o clarify "as três Q",
a lista de scripts, os "se a Q1/Q2/Q3 for…", a migration ("BV negociado") e a contagem do dia.
**Mantidos de propósito**: as citações literais das decisões na seção 1 (D25–D29, D36 falam em
"negociado" — são o registro de 29–30/09, e a seção 1 diz o que a 1b-Q2 trocou) e os blocos
anteriores desta seção 11 (história das conferências).

**Perguntas novas (7)**, todas "(nasceu da resposta de 06/10)", com recomendação e "Resposta do
dono" em branco: Q5 (só o 1º dia — recomendado B, passar a venda ao dia seguinte); Q6 (ajuste
manual do BV — recomendado A, sempre a proporção); Q7 (pago a menos — recomendado B, lista
conferida e lançamento uma vez pelo sistema); Q8 (quem recebe a multa e quanto — recomendado A,
o Superadmin artista por artista); Q9 (prazo de "em cima da hora" — recomendado A, sem prazo,
com "faltavam N dias"); Q10 (a multa mexe na comissão e no BV? — recomendado A, não); Q11 (quem
é avisado e por onde — recomendado B, e-mail ao elenco em todo cancelamento e sino à equipe de
Ensaio quando havia ensaio).

**Conferido no código nesta rodada** (`main` em `f6ad283`): `cancel_ops.py:88-91`, `:119-126`,
`:142`, `:254-341`, `:289-292`; `group_ops.py:45-52`, `:64-75`, `:96-99`, `:116-139`,
`:204-231`; `models.py:169`, `:315`, `:369-374`, `:455-457`, `:1070-1072`;
`comissoes_ops.py:615-620`, `:776-801`, `:804-878`, `:865`; `agenda_read.py:355-363`;
`cobranca_ops.py:425-428`; `event_ops.py:78-81`, `:445-461`, `:1625-1661`, `:1698-1718`;
`calendar/routes.py:63`, `:2244-2252`, `:2520`; `agenda_write.py:1978-2016`, `:2054`, `:2292`;
`email_service.py:341-370`; `casting_ops.py:150-161`; `notificacoes_ops.py:54-76`, `:92`, `:111`,
`:450`; `config.py:100-118`, `:145-168`; `portal_ops.py:223`, `:355`;
`financeiro/routes.py:669-705`; `ExcluirEventoDialog.tsx:168-190`, `:283`.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 1b: Q1–Q4
respondidas, sete novas Q5–Q11); `README.md` (linha 1b: "BV e imposto negociados" → BV
proporcional; tamanho G com 210–250 tarefas; 7 dúvidas abertas); `ENCAVALAMENTO.md` (a 1b cresce;
a 3b depende da 1b também no cancelamento de vários dias; a 1c-Q3 veio para cá; a costura
possível da fase 6, seção 10); a linha 1b da tabela de ondas do `PLANO_BACKLOG_SETEMBRO.md` (`:154`,
"BV negociado"); o plano 3a (uma conta de proporção do BV só, seção 9); o plano 2a (o que esta
entrega exporta, seção 9 — ele já foi revisado na mesma rodada).

**Não conferido**: produção (todas as contagens novas são do espelho de 01/10 e entram na
contagem do dia do deploy); as linhas dos planos 2a e 3b, que mudam na mesma rodada (citados aqui
sem linha).

**Resumo.** 4 respostas deste plano e 2 de outros aplicadas; 7 perguntas novas (Q5–Q11); nenhuma
pergunta antiga reescrita (só a linha "Consequência no plano" sob cada Leitura); 10 cenários de
verify novos (37–46) e 9 reescritos; 3 subseções novas no desenho (vários dias; ensaio e aviso;
cachê pago e multa); 4 números novos na seção 3; premissas novas na seção 8 (cancelar ensaio =
apagar; "quem marcou" = equipe de Ensaio; artista avisado; multa = Gasto Extra; cachê pago inclui
`no_banco`; corte de um dia não é cancelamento da venda, com a cobrança da 299 descontando a
devolução do corte); tamanho G, de 150–180 para **210–250 tarefas**;
migration continua uma, só `create_table`, sem coluna em tabela existente.

### Conferência das respostas de 06/10/2026

Revisão adversarial do bloco acima, na `main` em `f6ad283`: para cada resposta que toca este
plano (1b-Q1 a Q4, 1c-Q3, 3b-Q6, 3a-Q1, 3a-Q3, 3a-Q5 e a regra nova do PIX do BV), as palavras do
dono relidas e o plano lido inteiro (por trecho, não por grep — frase quebrada não casa). As
linhas "Resposta do dono" e "Leitura" das Q1–Q4 batem, palavra por palavra, com as respostas de
06/10 e não foram tocadas; as perguntas abertas seguem com "_(em branco)_".

**Infidelidades corrigidas**

- **A Q6 era pergunta já respondida.** O dono escreveu na Q2: "se sobrar, devemos dividir de
  forma proporcional" — e isso troca o "BV negociado caso a caso" (D26/D28). A Q6 perguntava se o
  Superadmin ainda pode pôr outro valor de BV à mão, isto é, reabria o caso a caso. Saiu da seção
  7 e foi aplicada (sempre a proporção, sem campo): cabeçalho, resumo do topo, modelo,
  `alterar_devolucao`, contrato do `PATCH …/devolucao`, tela do cancelado, cenário 16, premissas
  "comprovante de cancelado" e "cancelar sem volta", introdução da seção 7 e a Consequência da
  Q2. O número Q6 **não** foi reaproveitado: os planos 2a, 2b e 3a citam a 1b-Q7 a Q11 por
  número, e renumerar quebraria as citações deles (que este papel não edita).
- **"Ficam na data original" (Q2) tinha um furo na comissão EducaManto.** A regra "toda linha
  criada vai ao primeiro repasse aberto" pagaria a linha **nova** de EducaManto (cancelado sem
  `a_pagar` para reduzir) antes da data do evento. Entrou a exceção: nasce com `payable_from` = data
  do evento, como hoje (`comissoes_ops.py:845-846`, conferido); cenário 11 ganhou a variante.
- **"A não ser que paguei de menos" (Q3) faltava no resumo do topo**, que só dizia "pago a mais
  não se desconta". Acrescentado; e a Q7 passou a dizer que, com A ou B, o pago a menos que nascer
  depois desta entrega também se paga pela exceção — só aparece quando a lista roda de novo.
- **Regra nova da 3a (PIX do BV obrigatório) sem efeito no único caso real.** O único BV do
  espelho, de evento futuro, **não tem PIX** (`sql_ro.py`, seção 3); a regra da 3a vale "ao colocar
  na agenda" e não alcança o BV já lançado; e depois do cancelamento `PUT …/acrescimos` dá 409 — o
  BV proporcional iria à Planilha sem PIX, sem conserto possível. Entrou `_validar_pix_do_bv`
  (400 `bv_pix_<id>` e campos no diálogo quando faltam recebedor ou PIX do BV a pagar; gravados no
  acréscimo antes de congelar), contrato `bvs?`, cenário 4, premissa na seção 8, contagem do dia
  e +2 tarefas. O `_validar_bv` que ainda estava na lista de funções da seção 4 (resto do BV
  negociado) saiu.
- **"O retido e a comissão acompanham" (Q1 = C) no corte de um dia.** O plano pedia "o novo valor
  da venda" sem dizer se ele inclui o que a Manto retém do dia cancelado; digitado só com os dias
  que ficam, o retido do dia some de todo relatório. O campo passa a ser "o total da cliente
  depois do corte, com o que a Manto retém do dia" (seção 4 e diálogo), e a premissa da seção 8
  diz o efeito — esse retido aparece no mês do evento, não no do cancelamento como na D30 —, com
  a saída se o dono preferir o contrário.

**Restos contraditórios corrigidos**

- "O que NÃO fazer" proibia mover comprovante, comissão ou BV entre os dias do grupo — o que a
  opção recomendada da Q5 (B) faz: ganhou a exceção "só se a Q5 for B".
- Cenário 45 dava o resultado da multa como decidido ("Q10 = A"): passa a dizer que segue as
  recomendadas da Q8 a Q10, ainda em branco, e o que muda com B ou C.
- Cenário 2b e o contrato do `POST …/cancelar` diziam "sem aviso" no marcado — era o `aviso` do
  Google; agora dizem que o aviso ao elenco e à equipe (1c-Q3) vale como em todo cancelamento.
- Resumo do topo: "o que ainda falta pagar fica na data original" valia para tudo; a resposta era
  sobre o BV e a comissão EducaManto (a comissão comum segue o ciclo dela) — reescrito.
- Seção 10: clarify com "Q5 e Q7–Q11"; tamanho com o +2 do PIX do BV (a faixa 210–250 não muda).

**Perguntas conferidas**

- **Q5** (só o 1º dia) fica: a opção C escolhida diz que cancelar o 1º dia cancela todos, e o
  "apenas alguns" do dono pode incluí-lo — as duas leituras não cabem juntas. O "Por que importa"
  passou a dizer isso, para a pergunta não parecer reabrir a Q1.
- **Q7** fica (como pagar o pago a menos e se o sistema acerta sozinho não estão nas palavras do
  dono). **Q8, Q9, Q10** ficam (quem recebe a multa e quanto, prazo, efeito na comissão — a
  resposta da Q4 abre e não decide). **Q11** fica: "a pessoa responsável por marcar o ensaio no
  sistema" foi lida como a equipe de Ensaio (premissa explícita na seção 8, porque o sistema não
  grava o autor), e a opção D deixa o dono escolher gravar o autor; o canal e o evento sem ensaio
  não estão na resposta.
- Nenhuma pergunta aberta ganhou resposta; nenhuma linha "Resposta do dono" ou "Leitura" mudou.

**Fora deste arquivo** (corrige o bloco acima): `DUVIDAS.md` regerado terá **seis** abertas na
1b (Q5 e Q7–Q11), não sete (o analisador do `gerar_duvidas.py`, rodado só nas funções de
leitura, lê Q1–Q4 respondidas e Q5, Q7–Q11 abertas); `ferramentas/proximas.txt` ainda lista
`1b-Q6` — o gerador a mostra como "código que não existe mais" até alguém tirá-la; `README.md`,
"6 dúvidas abertas". O resto da lista acima vale.

**Conferido no código nesta conferência**: `comissoes_ops.py:838-878` (EducaManto com
`payable_from` = data do evento, `:845-846`; linha paga não alterada, `:865`); `models.py:1840-1868`
(`EventAcrescimo.bv_recipient`/`bv_pix`, `:1863-1864`); `cancel_ops.py:284-292` (recusa do
líder); `event_ops.py:445-461` e `:1698-1718` (`_sair_de_show` e `delete_ensaio`, que comita);
`agenda_write.py:1467` (`api_set_acrescimos`); `financeiro/routes.py:870-901` (`_build_bv_items` lê
recebedor e PIX do acréscimo e marca `missing_data`). Espelho: BV sem PIX (1 de 1).

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`. Aplicadas 1b-Q5 = B, 1b-Q7 (nenhuma das três para o passado), 1b-Q8,
Q9 e Q10 = A, 1b-Q11 = B e os efeitos de fora (1c-Q2 = B, 1c-Q4, 1c-Q5; 3b-Q4 = A), mais os
pontos que os agentes dos planos 3b, 2a, 6a/6b e 2b/4a mandaram para cá na mesma rodada. As
linhas "Resposta do dono" e "Leitura" e o texto das perguntas respondidas não foram tocados: sob
cada Leitura da Q5 e da Q7 a Q11 entrou só a linha "Consequência no plano" (a da Q3, da primeira
rodada, ficou como estava — a Consequência da Q7 diz o que dela saiu). Código reaberto na `main`;
números novos pelo `sql_ro.py` (espelho de 01/10). Gravado por partes.

**O que cada resposta mudou**

- **1b-Q5 = B** — o "principal" foi mapeado no código (seção 2): não é coluna, é ter satélites;
  pendura nele os 14 campos de `SATELLITE_FIELDS_CLEARED`, mais previsão da nota, nome do grupo e
  cliente; as escritas de venda recusam satélite; só o não-satélite recebe formulário, entra no
  funil, na DRE e na cobrança; e as linhas filhas por `event_id` (comprovantes, parcelas, notas,
  contratos, reembolso, acréscimos/BV, comissão, Gastos Extras, formulário). Desenho na seção 4:
  `group_ops.passar_venda` (sem commit) move o que é da venda **linha a linha, só o `event_id`**
  — nunca por `substituir_acrescimos`/`substituir_parcelas`, que apagam e recriam —, e o antigo
  1º dia cai como `dia` contra o novo principal; o dia que recebe é o vivo mais cedo; tudo
  validado antes de mover; `alcance`, `novo_principal_id`, `proximo_principal` e 409
  `grupo_mudou` no contrato. Achado que não estava em lugar nenhum: satélite pode ter comissão
  **própria** de antes do agrupamento (1 paga de R$ 137,50 no espelho) — a reconciliação a
  descontaria do vendedor; ela fica marcada fora da conta. Prova "soma antes = soma depois" por
  retrato linha a linha e mutação (cenários 42 a 42e). Saíram os restos de A e C (cenário 42 "conforme
  a Q5", "Com A ou C, o diálogo oferece só…", fase 6 "~25 com A ou C", "se a Q5 for B" nas seções
  4, 9 e "O que NÃO fazer").
- **1b-Q7** — saem o `listar_comissao_paga_a_menos.py` e o `--execute`, a fase 8 "Pago a menos",
  a lista na contagem do dia do deploy, o "recontar em produção" e a menção à lista em "quem fecha
  a Planilha"; o cenário 26 vira a prova de que nenhuma linha do passado muda; o cenário 10 deixa
  os eventos 62, 69 e 203 (são de maio e têm **todo o cachê pago** — 7, 4 e 2 escalações —, então
  a recusa da Q4 = B já os alcançava: o cenário estava errado desde a primeira rodada) e passa a
  semear o evento. Os números da seção 3 ficam só como contexto. Abriu a **Q12**.
- **1b-Q8, Q9 e Q10 = A** — multa artista por artista, sem sugestão; bloco em todo cancelamento
  com elenco, com `faltam_dias` contado pelo servidor; a lista é a dos artistas avisados (sem quem
  recusou); comissão e BV inalterados pela multa (cenário 45 com 18 e 40). Saíram "o texto acima
  é o das opções recomendadas" e as variantes B/C do cenário 45.
- **1b-Q11 = B** — decidido na seção 4, contratos, diálogo, `notificacoes_ops` e cenário 44; sai
  a opção D: a premissa "quem marcou o ensaio" não fala mais em gravar o autor, e "o autor do
  ensaio não é gravado" sai da lista do `docs/05` (é decisão, não dívida). A trava de e-mail é a
  que já existe (`config.py:100-118`, Princípio XIV).
- **De fora** — 1c-Q2/Q4/Q5: o diálogo lista só os dias vivos; o painel "Grupo comercial" não
  promete mais o texto do dia cancelado (fica com a 1c); nove pontos para conversar com a 1c na
  seção 9. 3b-Q4 = A: quem cancela informa a venda nova também porque a proposta não tem preço por
  dia (seção 4 e premissa).

**Pontos trazidos pelos outros planos nesta rodada (todos aplicados)**

- *3b* — (1) a coluna da premissa 28 da 3b ("qual dia do orçamento é este evento"), se existir, é
  do dia: a passagem não a move nem a zera (seção 4, premissas, cenário 42c); (2) **o mês da DRE**
  — conferido no código: `_compute_drg` (`financeiro/routes.py:213-227`) põe receita, imposto, BV,
  cachê de todos os dias e comissão no mês do principal, e o filtro de período é a data do evento
  (`:269-285`); "mesmos valores e datas" cobre as datas da venda, não o mês de competência, e a
  resposta não decide — virou a **Q13** (recomendada A, o mês do novo 1º dia), com o desenho
  seguindo a recomendada e nenhum grupo cruzando o mês no espelho; (3) a premissa 36 da 3b (a
  devolução de um dia não vira desconto) vale no corte de qualquer dia, inclusive do 1º: o valor
  cheio diminui na mesma proporção da venda (seção 4, premissa, cenários 38 e 42b;
  `vendas_ops.py:270-277`).
- *2a* — o ponto de extensão do laço roda também para o antigo 1º dia, depois da passagem, e
  entrega ao fecho do pedido o alcance (`"so_este_dia"`/`"todos"`) e o dia que passou a guardar a
  venda (seção 4 e seção 9).
- *6a/6b* — (1) o dia cortado (`dia`, inclusive o antigo 1º dia) e o dia do cancelamento inteiro
  (`satelite`) entram com retido **zero** nas somas e fora de `n_cancelados`: o retido do dia já
  está dentro da venda nova (seção 4, `cancelados_do_periodo`; premissa; ponto 7 da 1c na seção
  9); (2) a passagem move os campos por uma constante e as tabelas por uma lista, para a 6a
  acrescentar as três colunas de canal sem reescrever a função (seções 4 e 9).
- *2b/4a* — (1) o ensaio e o "precisa ensaio" do antigo 1º dia: a 1c-Q3 cancela o ensaio do show
  cancelado, mas aqui o show continua nos outros dias e o ensaio pode servir a eles; a resposta não
  decide — virou a **Q14** (recomendada C, escolha no diálogo com "passar" marcado; o desenho
  segue a recomendada; cenário 42e; nenhum ensaio ligado a principal de grupo no espelho); (2) a
  comissão EducaManto que passa com a venda tem a data reescrita pelo sincronismo
  (`comissoes_ops.py:845-846`, `:858`) com a do novo 1º dia: a passagem não toca nela, e o que
  fazer com a data entrou na Q13 (A segue o novo dia; B guarda a data antiga com uma marca, como a
  da 299); (3) o formulário de pré-contrato **passa** com a venda (a 4a lê dele a sugestão do
  aniversariante; o funil conta a conversão pelo evento vivo) — seção 4, premissa, seção 9.

**Perguntas novas (3)**, "(nasceu da resposta de 06/10, segunda rodada)", com recomendação e
"Resposta do dono" em branco: **Q12** — daqui para frente, a venda que continua de pé e muda
depois da comissão paga: o sistema acerta no próximo repasse? (recomendado B, só para mais, como
item próprio depois desta entrega; ~20–25 tarefas como item próprio, +12–15 aqui); **Q13** — a
venda que passa a um dia de outro mês conta no mês do novo 1º dia ou no do dia cancelado?
(recomendado A); **Q14** — o ensaio do 1º dia cortado passa ao próximo dia ou cai? (recomendado
C).

**Varredura do texto das opções não escolhidas**: cabeçalho e resumo do topo; seção 1 (bloco novo
da segunda rodada; nota da triagem sobre a D16); seção 2 (comissão que muda depois → Q12; mapa do
principal; DRE e ciclo); seção 3 (linhas do pago a menos marcadas como contexto; "recontar"
removido; os três de maio com cachê pago; números novos); seção 4 (reconciliação → Q12; comissão
própria do novo principal; "Venda de vários dias" com a passagem, o cheio proporcional e o dia
cortado sem retido; aviso decidido; multa decidida; contratos; diálogo; tela do cancelado; portal;
docs; "O que NÃO fazer"); seções 5, 6 (abertura, cenários 2b, 10, 26, 38, 42–42e, 44, 45, 46,
limpeza e portões), 7 (introdução), 8, 9 e 10. **Mantidos de propósito**: os blocos anteriores
desta seção 11 (história), o parágrafo de tamanho da primeira rodada (marcado como superado) e a
Consequência da Q3.

**Conferido no código nesta rodada** (`main` em `f6ad283`): `group_ops.py:1-32`, `:47-52`,
`:64-75`, `:87-99`, `:116-139`, `:147-231`; `models.py:239-462` (colunas e relações de
`CalendarEvent`), `:698-800`, `:946-987`, `:1841-1899`, `:1975-2012`, e o mapa de toda FK para
`calendar_events`; `agenda_write.py:1109-1130`, `:1171-1227`, `:1229-1263`, `:1366-1400`,
`:1465-1526`, `:1540-1568`, `:1608-1637`, `:1684-1718`; `event_ops.py:78-81`, `:846-853`;
`comercial_ops.py:66`, `:85`, `:225`, `:237`; `comissoes_ops.py:615-620`, `:656-686`, `:732`,
`:776-878`; `cobranca_ops.py:1-12`, `:220-228`, `:403-428`, `:540-556`;
`financeiro/routes.py:205-285`, `:1040-1053`; `vendas_ops.py:140-185`, `:262-280`;
`formularios_ops.py:849-860`; `destino_ops.py:430-475`; `impressoes3d_ops.py:413-476`;
`agenda_read.py:352-366`, `:592-632`; `notificacoes_ops.py:40-80`; `email_service.py:341-370`;
`casting_ops.py:140-165`; `config.py:100-118`; constituição §XIV. Espelho (`sql_ro.py`):
comissão em satélite (1 paga de R$ 137,50, 1 cancelada); 62, 69 e 203 com 7, 4 e 2 escalações
pagas; 7 grupos vivos, 0 cruzando o mês, 3 com o principal fora do dia mais cedo; 0 ensaios
ligados a principal de grupo.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 1b: Q5 e Q7–Q11
respondidas; três novas, Q12–Q14); `README.md` (linha 1b: ~235 tarefas; 3 dúvidas abertas);
`ENCAVALAMENTO.md` (a 1b passa a fixar o que a 2a, a 3b, a 4a e a 6a precisam da passagem da
venda; a Q12, se virar item próprio, entra depois da 1b); os planos 1c (os nove pontos da seção
9), 2a (alcance e ponto de extensão), 3a (o pago a menos do BV agora é a 1b-Q12, não a 1b-Q7),
3b (premissas 28 e 36, 3b-Q4, Q13), 4a e 6a (seção 9) — não editados daqui.

**Não conferido**: produção (contagens do espelho de 01/10); os planos 1c, 2a, 3a, 3b, 4a e 6a,
que mudam na mesma rodada (citados sem linha, salvo a 3b, lida em 06/10 nas premissas 28 e 36).

**Resumo.** 6 respostas deste plano e 5 de fora aplicadas, mais 11 pontos de outros planos; 3
perguntas novas (Q12–Q14); nenhuma pergunta antiga reescrita; cenários novos 42b–42e (o 42
reescrito) e 9 reescritos (2b, 10, 26, 38, 42, 44, 45, 46 e a abertura do verify); tamanho
**~235 tarefas** (230–240; até ~255 com a Q12 aqui); migration continua uma, só `create_table`,
sem coluna em tabela existente.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisão adversarial do bloco acima, na `main` em `f6ad283`. Para cada resposta da segunda rodada
que toca este plano (1b-Q5, Q7, Q8 a Q11; de fora 1c-Q2, Q4, Q5 e 3b-Q4) e para as da primeira
que elas encostam (1b-Q3, 1c-Q3, 3a-Q3), as palavras do dono relidas e o plano lido inteiro, por
trecho (frase quebrada não casa com grep). As linhas "Resposta do dono" e "Leitura" não foram
tocadas; a Q12 e a Q13 seguem "_(em branco)_" e com os mesmos números. Gravado por partes.

**Infidelidades corrigidas**

- **"Com os mesmos valores e datas" (Q5) não valia para a data da comissão EducaManto.** O desenho
  dizia que a passagem não toca nessa data "mas o próximo sincronismo a troca pela do novo 1º dia"
  (`comissoes_ops.py:845-846`, `:858`, conferido: o ramo EducaManto regrava `payable_from` com a
  data do evento em toda sincronização) — no mesmo mês, outro dia; noutro mês, outro repasse — e
  mandava a escolha para a Q13, cuja recomendada (A) trocava a data. A linha de comissão tem data
  própria, e a resposta diz que a comissão passa "com os mesmos valores e datas". Corrigido: a
  passagem marca a linha EducaManto a pagar e o ramo EducaManto do sincronismo mantém a data
  marcada (molde da marca de ciclo da 299, `_com_marca_do_ciclo`, `comissoes_ops.py:732`, que o
  ramo comum já respeita em `_ciclo_da_comissao_comum`). Seção 4 ("O que muda de lugar…" e o
  `docs/04` a escrever), seção 5 (`comissoes_ops.py` e `group_ops.py`), cenário 42c (com
  mutação), premissa da seção 8, a 2b na seção 9, fase 6, Consequência da Q5 e resumo do topo;
  +2 tarefas.
- **A Q14 era pergunta já respondida.** Na Q5 o dono escolheu que o antigo 1º dia "é cancelado
  como um dia qualquer"; na 1c-Q3, do show cancelado, "O ensaio também é cancelado" — e o plano já
  cancelava, sem perguntar, o ensaio de qualquer outro dia cortado com os outros dias continuando.
  A Q14 perguntava se o ensaio do 1º dia podia passar ao novo principal (A) ou ser escolhido no
  diálogo (C, a recomendada): uma exceção à regra decidida. Pior, o desenho já seguia a C
  (`ensaios_que_passam` no contrato, "passar para DD/MM" marcado no diálogo, cenário 42e passando
  o ensaio), enquanto o cenário 42 apagava o ensaio. Saiu da seção 7 e foi aplicada (B): o ensaio e
  o `needs_rehearsal` (`models.py:316`) do antigo 1º dia ficam com o dia; o ensaio cai junto, com o
  sino à equipe de Ensaio (Q11 = B), que marca outro se os dias que ficam precisarem. Seção 4 (o
  que fica com o antigo 1º dia; ensaio e aviso; contrato do `POST …/cancelar`; diálogo; `docs/04`),
  cenário 42e reescrito, seção 7 (introdução e Consequência da Q5), premissa da seção 8, 2b na
  seção 9, seção 10 (clarify, fase 6, tamanho) e topo; −5 tarefas. O número não foi reaproveitado
  (os planos 2a, 3b e 6b citam a 1b-Q14).

**Restos de texto velho corrigidos**

- **Q12, "Por que importa"**: "Sua regra para o passado foi 'a não ser que … paguei de menos'" —
  a Q7 deixou também esse pago a menos quieto. Reescrito com as falas do dono sobre passado e
  futuro (1b-Q3, 1b-Q7 e a 3a-Q3, "Deixa como está os do passado. Fazemos diferente daqui pra
  frente."); a recomendação passa a dizer "a regra da sua exceção da Q3". Opções e recomendada
  não mudaram.
- **Q13** (aberta, base mudou com a correção acima): fica só com o que segue a data do evento e
  não é data da venda — o mês da DRE e o do BV na Planilha. Saem a comissão EducaManto das opções
  A e B e da conta da B (+10 a 15 → +8 a 12); o "Por que importa" diz que, nas duas, a EducaManto
  fica com a data que tinha.
- **`docs/04` a escrever** dava como invariante "a venda segue a data do evento que a guarda na
  DRE" — é a recomendada da Q13, ainda aberta: passa a "se a Q13 confirmar a recomendada".
- **Seção 10**: o parágrafo de tamanho da primeira rodada ainda dizia que a 1b-Q3 "põe a [lista]
  do pago a menos" — marcado que a lista saiu na segunda rodada; o tamanho da segunda rodada
  riscado e refeito: **~232 tarefas** (227–237) com a Q13 = A, até ~252 com a Q12 aqui (C).
- **Resumo do topo**: a multa "sem valor sugerido — o cachê da vaga só como referência" (Q8) e o
  e-mail "quem recusou o convite, não" (Q11), que ele omitia; a data da comissão EducaManto e o
  ensaio do antigo 1º dia na passagem.

**Conferido e fiel, sem mudança**

- **Q7**: nenhum script, lista, conferência, recontagem nem lançamento do passado sobra — seção 3
  (os números marcados "só contexto da Q12"), seção 4 ("O que NÃO fazer"), seção 5 (os dois
  scripts riscados), cenários 10 e 26, premissa, seção 10 (fase 8, scripts, contagem do dia do
  deploy). A Q12 não reabre a Q7: em qualquer opção, só conta mudança feita depois da entrega.
- **Q8 a Q10**: multa informada pelo Superadmin (`_can_delete()`), artista por artista, vazio =
  sem multa, cachê da vaga só como referência, sem sugestão de valor; sem prazo, com
  `faltam_dias` contado pelo servidor; não mexe em comissão nem BV (cenário 45: 18 e 40). A lista
  sem quem recusou o convite é premissa da seção 8 (a mesma lista do e-mail), não da resposta.
- **Q11 = B**: o e-mail que já existe a todo escalado, em todo cancelamento, sem quem recusou; o
  sino à equipe de Ensaio só quando havia ensaio; o autor do ensaio não passa a ser gravado.
- **Q5, o resto**: a passagem muda só `event_id` (e os campos do principal), nunca valor, data,
  estado ou beneficiário; recebe o dia vivo mais cedo; o antigo 1º dia cai como `dia`, com a
  venda diminuindo; "O que NÃO fazer" proíbe apagar e recriar.
- **Q12 e Q13**: de negócio, com recomendação, motivo e opções; a Q12 não reabre a D14 nem a Q1
  (cancelamento e corte de um dia já acertam).
- **Cabeçalho**: Nível 1, migration uma só com `create_table` (a marca da EducaManto é texto nas
  notas da linha, como a da 299 — sem coluna), tamanho G.

**Conferido no código nesta conferência** (`main` em `f6ad283`): `comissoes_ops.py:713`,
`:732-737`, `:755-773` (`_ciclo_da_comissao_comum` respeita a marca da 299), `:804-878` (ramo
EducaManto `:846`, regravação `:858`); `models.py:308-320` (`parent_event_id`, `needs_rehearsal`).
Planos 1c (1c-Q3, palavras do dono), 3a (3a-Q3), 2a, 2b, 3b e 6b (onde citam a 1b-Q13 e a Q14).

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 1b: 2 abertas, Q12 e
Q13; a Q14 sai); `README.md` (linha 1b: ~232 tarefas; 2 dúvidas abertas); plano **2a**
(`:644`, `:1130`, `:1561`, `:2443` tratam a 1b-Q14 como aberta — vale a frase do caso B: o
ensaio do antigo 1º dia é cancelado junto); plano **3b** (`:1309`, `:1620`, `:1877` citam a
1b-Q14 aberta; `:1698` e `:1871` citam a 1b-Q13, que segue aberta, agora sem a comissão
EducaManto); plano **6b** (`:1517`, "a 1b-Q14 … não encosta" — a pergunta saiu). O plano **2b**
já diz o que este passou a dizer (`:700-706`, `:1686-1688`: a comissão do responsável passa com a
mesma data, marcada, e o ensaio do antigo 1º dia cai com ele).

**Resumo.** 2 infidelidades corrigidas (data da comissão EducaManto na passagem; Q14 respondida
pelas palavras do dono e aplicada); 5 restos de texto velho; Q12 e Q13 ajustadas (a Q13 reduzida
ao mês da DRE e do BV na Planilha); 2 dúvidas abertas; ~232 tarefas. Fiel depois das correções.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada: cada recado de outro plano para cá, e
daqui para os outros, lido nos dois lados. As linhas "Resposta do dono" e "Leitura" não foram
tocadas; cada mudança no corpo está marcada "costura de 06/10". Nenhuma pergunta nova; nenhuma
removida; a Q12 ganhou só a citação da irmã.

**O que a 1c já decidiu e este plano ainda deixava "para a 1c"** (seção 9, bloco da 1c, e seção 5):
- **Painel "Grupo comercial"** (ponto 3; linha de `ComercialSection.tsx` na seção 5; lista do
  `docs/02` na seção 4): a 1c tira o dia cancelado do painel do principal vivo, no servidor
  (premissa 22 de lá); aqui fica só a recusa de soltar e o dia no grupo, no banco. Dito também o
  que acontece entre os dois deploys.
- **Nota a emitir com o selo** (ponto 1): continua, como "coisa viva" (1c, premissa 28 (d)).
- **Gastos Extras** (ponto 2): selo pelo `event_cancelled?` daqui; o select de evento mostra o
  vínculo atual, nunca "Sem evento vinculado" (1c, premissa 29) — é o que mantém a **multa ao
  elenco** ligada ao cancelado quando alguém a corrige (ela nasce com a data do cancelamento, e o
  select abre na data do gasto: `GastosExtrasPage.tsx:107`, `:159-160`, `:267`, conferidos em
  `HEAD`).
- **Presente 3D e tag NFC do antigo 1º dia** (ponto 8): ficam com o dia (1c, premissa 21); a
  página pública da luminária do cancelado é a **5a-Q8**, aberta.
- **Botão "Mostrar cancelados"**: é a **1c-Q6**, aberta (pontos 6 e o "precisa subir depois";
  seção 4, DRE); as fichas tiram o cancelado em vez de pôr selo.
- **Tela do cancelado**: abre pela página, pelo card, por link e pelo sino (1c, premissa 32 —
  dizia "pela página de Cancelamentos"); o que se edita nela é a **1c-Q7**, aberta (ponto 10
  novo); a frase final da caixa "Evento cancelado" pedida pela 1c (seção 4, tela do cancelado).

**Recados de outros planos aplicados aqui**:
- **2a** — o alcance do pedido é **gravado** no pedido (coluna da 2a, migration sempre) e a tela
  de cancelar daqui abre **sem** ele marcado, com o pedido ao lado — o texto dizia que o alcance
  "vai no corpo do cancelar"; e os dois vocabulários (`venda`/`dia` na coluna da 2a,
  `"todos"`/`"so_este_dia"` no corpo daqui) ficaram mapeados (seção 9, 2a).
- **2b** — (c) `educamanto_quote_id` e `educamanto_pagina` são de cada dia: a passagem da venda
  não os copia nem os zera (seção 4, "Fica com o antigo 1º dia"); (d) a **2b-Q10** citada na Q12
  como irmã (a troca de tipo muda a pessoa, por isso se decide lá).
- **3b, 6b, 2a** — a Q14 que saiu na conferência estava citada como aberta nos três; corrigido
  lá (ver a costura de cada um).

**Conferido e alinhado, sem mudança aqui**: 1b-Q13 × 3b (premissa 31 e seção 9 de lá) × 6b
(premissa 9) × 2b (comissão EducaManto com a data dela; o mês da DRE e do BV é a Q13); o ponto
de extensão do laço também no antigo 1º dia (2a, P17 e seção 9; aqui, seção 4); o formulário de
pré-contrato que passa com a venda (4a, premissa 11; 1c, premissa 21, agora dito lá); as três
colunas de canal da 6a na constante da passagem; a 3a cita a Q12 para o BV que diminui depois do
repasse.

**Fora deste arquivo**: `DUVIDAS.md` — regerar (a Q12 ganhou uma frase no "Por que importa").
`DUVIDAS.md`, `ENCAVALAMENTO.md` e `README.md` já não citam a 1b-Q14 (conferido por busca).

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

Base `main` em `f6ad283`; linhas de código conferidas com `git show HEAD:` (`agenda_write.py:49-103`,
`:1109-1130`, `:1640-1650`; `calendar/routes.py:811`; `financeiro/routes.py:205-285`). As linhas
"Resposta do dono" e "Leitura" não foram tocadas; abaixo da Leitura da Q12 e da Q13 entrou a
"Consequência no plano". Palavras do dono no `docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Terceira
rodada", e na seção 7 de cada plano.

- **1b-Q12 = B, item próprio** ("sim", lido como o recomendado): **nada entra nesta entrega** —
  é o item **1e** (`1e-comissao-acompanha-a-venda.md`, escrito por outro agente nesta rodada; não
  editado daqui). Saíram: a fase 8 condicional e o "até ~252" (seção 10), o cenário 46 (riscado,
  seção 6), os "conforme a Q12" da seção 2, da seção 3, da seção 4 (o ajuste em evento vivo e a
  dívida do `docs/05`, que passa a ter dono) e das premissas. A seção 9 ganhou o bullet **1e**:
  o que esta entrega constrói e a 1e reaproveita — o ajuste no **primeiro repasse aberto**
  (`primeiro_repasse_aberto`, `sale_date = payable_from`), a linha com `original_id` que
  `_comissao_existente` ignora, a reconciliação idempotente já usada no principal vivo do corte,
  o predicado de ciclo e o `tipo`/`ciclo`/`linhas` que deixam o acerto à vista em Comissões e na
  Planilha, e a guarda do cancelado no `_sync_commission_payment`. A 3a (seção 9) passou a dizer
  que o BV que diminui depois do repasse cai na régua da 1e.
- **1b-Q13, parcial** ("A data importante para a comissão segue sendo a data de venda, não a data
  de realização do evento"): a parte da comissão já era o desenho e agora está nas palavras do dono
  (seção 4, "Venda de vários dias"; premissa da passagem; docs/04; cenário 42c). Nasceu a **Q15**
  (o mês da receita na DRE e o do BV na Planilha quando o 1º dia é cortado e o próximo cai noutro
  mês), recomendada A — a regra de hoje, custo zero; a resposta à pergunta "as duas réguas
  convivem?" está no "Por que importa": sim — comissão pela data de venda (quando se paga), DRE
  pela data do evento (em que mês o resultado aparece), como já é hoje para toda venda; a C
  (DRE inteira pela data de venda) ficou como opção de pedido próprio, para o dono dizer se a
  frase dele queria isso. Número 15 porque a Q14 saiu e não se reaproveita (2a, 3b e 6b a citam).
  As citações à Q13 como pergunta do mês viraram Q15 (seções 3, 4, 6, 8, 9 e 10).
- **1c-Q7 = A, com os dados de venda editáveis**: o plano dizia que a aba Comercial do cancelado
  "continua editável" porque os números estavam congelados — isto é, o valor mudaria na tela e
  o resultado não; o dono quer que "alterar valores" valha. Riscado e refeito (seção 4, Travas):
  dados de venda do cancelado = comprovantes (inclusive o da multa contratual), devolução e
  imposto, **valor da venda e taxa, que recongelam** por `reaplicar_cancelado`, o resto da venda
  (data, forma de pagamento, parcelas, nota), e a **multa ao elenco lançada depois do ato** —
  `POST /api/events/<id>/multas` novo, pela mesma função do cancelamento, porque com a 1c-Q2 o
  seletor de Gastos Extras não oferece mais o cancelado e o "Gasto Extra à mão" de antes deixou de
  servir. O **vendedor** fica travado (não é valor nem pagamento; trocar a pessoa da comissão é da
  2b-Q10/1e), e acréscimos e orçamento seguem travados. **Quem edita**: não decidido — a D36 diz
  Superadmin, a aba Comercial do vivo aceita Comercial (`_can_create_event`); fica uma função só,
  `pode_editar_venda_do_cancelado`, que segue a D36 até a **confirmação que a 1c abre** (não
  aberta aqui). Tocados: seção 1, resumo do topo, seção 4 (Travas, `reaplicar_cancelado`, multa,
  contratos — duas linhas novas e dois RBAC —, tela do cancelado, "O que NÃO fazer", docs/04),
  seção 5 (`agenda_write.py`, `calendar/routes.py`, `ComercialSection.tsx`), seção 6 (16b, 45b,
  45 e a tela aberta), premissas (multa com a data do lançamento; cancelar sem volta; quem age),
  seção 9 (1c, pontos 2 e 10), seção 10 (fase 9, +10).
- **1c-Q6 = A**: as condicionais "só se a 1c-Q6 mantiver o botão" e "com ou sem o botão" saíram
  (seção 4, DRE; seção 9, bullet da 1c e ponto 6). O payload serve só ao card e à página.
- **2a-Q2 = B e 2a-Q5 = D**: seção 9, bullet da 2a — o pedido traz a devolução completa, que a 2a
  mostra ao lado do diálogo daqui por um bloco opcional "o que foi pedido"; o diálogo segue vazio
  (D27) e o corpo do `POST …/cancelar` não muda; só o Superadmin fecha o pedido, cancelando (o
  ponto de extensão do laço, que roda em todo cancelamento) ou recusando (na 2a). Nada muda no
  desenho daqui.
- **3b-Q7** (o BV calculado sobre o total, já com os acréscimos): conferido — o cancelado usa a
  proporção do BV **gravado** (`bv_do_retido`, cheio congelado) e o corte de um dia escala o BV
  gravado; nada muda. Dito na seção 9 (3a e 3b).

**Perguntas**: uma nova, a **Q15** (nasceu da resposta de 13/10). Abertas na seção 7: só a Q15.
Dependência externa: a confirmação da 1c sobre quem edita os dados de venda do cancelado.

**Tamanho**: **~242 tarefas** (237–247) com a Q15 = A (+8 a 12 com B); 53 cenários; os mesmos 29
arquivos de backend e 22 do app interno; dois endpoints novos (`PATCH …/devolucao`,
`POST …/multas`); migration inalterada (uma, só `create_table`).

**Recados a outros planos (não editados daqui)**:

- **1c** — (a) abrir a confirmação de **quem edita os dados de venda do cancelado** (Superadmin,
  como a D36, ou também o Comercial, como a aba Comercial do vivo); a 1b segue a D36 até lá e
  troca uma função só; (b) a trava geral "só consulta" da 1c precisa deixar de fora as portas da
  1b: comprovantes, `PATCH …/devolucao`, `PATCH …/comercial` (valor, taxa e o resto da venda, sem
  o vendedor), `POST …/multas` — por `flags.can_edit_venda_cancelado` / a função da 1b, não por
  lista própria; (c) o seletor de Gastos Extras não precisa de exceção para o cancelado: a multa
  esquecida vai pela tela do cancelado.
- **1e** — o vocabulário que a 1b entrega: `primeiro_repasse_aberto`,
  `reconciliar_comissao_do_cancelado` (o nome pode perder o "do cancelado"), a linha com
  `original_id`, `tipo_da_linha`/`ciclo_de_pagamento_da_linha`, a chave `linhas` do builder da
  Planilha (`commission_lines` na API); e o reteste dos cenários 9, 38 e 42b daqui (o corte de um
  dia não pode gerar acerto em dobro com a regra da 1e).
- **2a** — o bloco "o que foi pedido" ao lado do diálogo é da 2a (prop do diálogo ou painel
  vizinho, o plan das duas escolhe); a 2a-Q2 = B não muda o corpo do cancelar.
- **3b, 6b, 2b** — onde citam a 1b-Q13 como "o mês da venda que passa a outro mês", passa a ser a
  **1b-Q15** (a Q13 decidiu só a comissão). A 3b (`:1539`) já cita a 1b-Q15; a 2b (`:723`,
  `:1733`) diz que a Q13 saiu parcial e chama o resto de "confirmação da 1b", sem número — é a
  Q15; a 6b (`:1257`, `:1516`, `:2325`) ainda dá a Q13 como aberta.
- **`DUVIDAS.md`, `README.md`, `ENCAVALAMENTO.md`** — regerar: a 1b-Q12 e a Q13 respondidas, a
  Q15 nova; o tamanho da 1b passa a ~242 (o "até ~252" e a linha "1b-Q12 = B, C ou D dentro da 1b"
  do `ENCAVALAMENTO.md` deixam de valer).

### Conferência das respostas de 13/10/2026 (terceira rodada)

Revisor de fidelidade, contra as palavras do dono nas três rodadas (seção 7 deste plano e do 1c;
bloco "Terceira rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`) e o código em `f6ad283`
(`git show HEAD:` — `agenda_write.py:68-75`, `:99-103`, `:1109-1170`, `:1366`, `:1401`, `:1439`,
`:1465`, `:1505`, `:1684`, `:1720`, `:1760`; `ComercialSection.tsx:814-930`;
`lib/eventOps.ts:72-83`, `:135-153`; `lib/sumidosGoogle.ts:66-68`; `comissoes_ops.py:830-875`;
`models.py:730-760`). Espelho: nenhum evento cancelado (`SELECT count(*) FROM calendar_events
WHERE cancelled_at IS NOT NULL` = 0). Linhas "Resposta do dono" e "Leitura" não tocadas; numeração
das perguntas intacta; nenhuma pergunta nova aqui.

**Fiel, conferido sem mudança**: 1b-Q12 = B inteira no 1e — nada dela no desenho, no verify
(cenário 46 riscado), no tamanho nem nas premissas; o que sobra é só a peça reaproveitável
(seção 9, "1e") e a dívida `:865` com dono. 1b-Q13 parcial aplicada à letra (a data de venda não
muda e a comissão a segue; seções 4, 8, cenário 42c) e a Q15 pergunta só o que a frase não diz —
o mês da receita na DRE e o do BV na Planilha; a comissão "não muda em nenhuma opção" e a C dá ao
dono a leitura larga da frase dele, sem decidi-la. `POST …/multas`: lê "inserir pagamentos de
multas" do lado do elenco (a Leitura da 1c-Q7 diz o mesmo), mesma função do ato; a data do
lançamento é premissa declarada (seção 8). 1c-Q6 = A sem resto.

**Infidelidades e decisões sem pergunta, corrigidas**:
- **Vendedor do cancelado** — o desenho o travou "porque não é valor nem pagamento", mas a frase
  do dono é "dados de venda", e o quadro da tela que tem esse nome ("Comercial — dados da
  venda") mostra o vendedor; e o critério não era o mesmo para data e nota, que também não são
  valor nem pagamento e ficaram abertas. Trocar o vendedor muda quem recebe o retido — decisão do
  dono. Não abri pergunta aqui: o revisor da 1c abriu a **1c-Q11** (vendedor, acréscimos com o
  recebedor e o PIX do BV, reembolsos), e este plano passou a citá-la em toda trava (seção 4,
  Travas e contratos; tela do cancelado; cenário 16b; premissas; seção 9, ponto 10; topo),
  com o que muda em B e em C. Não abri uma pergunta própria sobre o vendedor, para não duplicar a
  da 1c.
- **Contradição interna** (recado do revisor da 1c): a premissa "Beneficiário" ainda dizia que a
  troca de vendedor do cancelado "não é travada" (texto de antes de 13/10), contra a seção 4 e o
  contrato. Riscada e refeita.
- **Reembolso a cobrar da cliente** — ficava fora calado ("tudo o que não é venda"); é a 1c-Q11.
  Dito na seção 4, na premissa do reembolso e na seção 9; com a B/C de lá as três rotas
  (`:1684`, `:1720`, `:1760`) e o `PUT …/acrescimos` (`:1465`, só recebedor e PIX — com a C,
  também o valor) passam pela função dos dados de venda. A premissa da 3a "BV a pagar exige PIX
  no cancelamento" deixou de ser "o último ponto" em qualquer resposta.

**"Data, forma de pagamento, parcelas e nota" — fiel**: são campos do mesmo quadro "dados da
venda" (a leitura ao pé da letra) e não mexem no congelado; a 1c-Q8 os lista para o dono ao
perguntar quem edita. Mas o plano não dizia **por onde**: parcelas e notas têm rotas próprias
(`PUT …/parcelas`, `…/invoices`, hoje `_can_manage_sale`, com o Financeiro), que a 1c deixou por
conta da 1b. Entraram nos contratos, na seção 5 e no 16b, pela função — e a "nota a emitir" do
retido, que a DRE mostra, só se resolve por elas.

**Restos e buracos corrigidos**:
- **Cortesia/permuta** vem no mesmo corpo do `PATCH …/comercial` e entra na comissão cheia: ia
  gravar sem recongelar — o mesmo defeito que o texto riscado de 13/10 apontou para o valor.
  Passa a recongelar (seção 4, contrato, seção 5, 16b, docs/04, topo).
- **Quem edita**: "a confirmação que a 1c abre" virou **1c-Q8** em todo o corpo; como a B e a C
  de lá separam venda (Comercial; na C, Financeiro) de correção de dinheiro (só Superadmin), a
  função passa a receber o tipo de dado — antes "muda essa função, nada mais" não comportava a B.
  O 16b dizia 403 ao Comercial no `PATCH …/comercial`: é 409 `cancelado` (ele passa no gate de
  hoje; o molde do comprovante, como a 1c registra).
- **1c-Q10** (recado do revisor da 1c): com a A de lá (tirar da escala livre), o
  `POST …/multas` tem de aceitar quem saiu da vaga depois do cancelamento — condicional na
  subseção da multa, na seção 9 e no tamanho (+2 a 3).
- **Recados da 2a** (plano 2a, "Fora deste arquivo"), que não estavam aqui: o bloco "o que foi
  pedido" só leitura e **sem botão de copiar**; o **motivo** do pedido não é copiado; o
  `onSuccess` do cancelar e do excluir **invalida a faixa** (`invalidarSumidosGoogle`) — esta
  entrega já precisava disso sozinha, porque o marcado passa a poder ser cancelado e o
  `useCancelarEvento` de hoje não invalida a faixa; e o fecho do pedido da 2a **zera também a
  coluna da devolução** (a 2a troca o zerar de `cancel_ops.py:310-316` pela função dela). Seção 9
  (bullet da 2a), seção 5 (`lib/eventOps.ts`), tela aberta.
- docs/04 e o resumo do topo ganharam "o resto da venda"; a multa tardia "no mês do lançamento".

**Perguntas**: nenhuma nova; aberta aqui só a **Q15**. Dependências externas: **1c-Q8**,
**1c-Q10** e **1c-Q11** (seção 7, abertura). **Tamanho**: **~244 tarefas** (239–249) com a
Q15 = A (+2 na fase 9); 53 cenários (o 16b cresceu); 1c-Q11 B +2 a 3, C +6 a 8; 1c-Q10 A +2 a 3.

**Fiel**: sim, depois das correções acima.

**Fora deste arquivo**: `DUVIDAS.md`/`README.md`/`ENCAVALAMENTO.md` — tamanho da 1b ~244 e as
dependências da 1c-Q8, Q10 e Q11; plano 1c — a 1b já cita a 1c-Q11 e a 1c-Q10 como condicionais,
e as portas de parcelas e notas estão agora nos contratos da 1b (a tabela "Fica livre" da 1c já
as dava à 1b); plano 2a — os quatro recados aplicados.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada: os blocos de 13/10
da seção 11 e a seção 9 de cada um, lidos nos dois lados. Linhas "Resposta do dono" e "Leitura"
intactas; nenhuma pergunta nova nem removida (aberta aqui só a Q15). Mudanças no corpo marcadas
"costura de 13/10".

**Corrigido aqui**:
- **Seção 9, bullet 1e — a 2b-Q10 não é sobre vendedor.** Dizia "trocar tipo ou vendedor depois
  do repasse muda a pessoa da comissão": a 2b-Q10 é só a troca de **tipo**; a troca de vendedor
  não move comissão (o "Por que importa" da Q12, a premissa 8 da 1e — a Q3 de lá saiu por isso — e
  o "Por que importa" da 2b-Q10 dizem o mesmo). O bloco de 13/10 acima ("trocar a pessoa da
  comissão é da 2b-Q10/1e", sobre o vendedor do cancelado) fica como registro; vale o desta seção
  9 e a 1c-Q11.
- **Seção 9, bullet 1e — o hotfix da taxa e do vendedor** (registrado pela 1e, seção 9): Nível 2,
  antes da 1e e sem depender dela; mexe no mesmo `api_update_event_comercial`
  (`agenda_write.py:1109-1111`, aberto por `git show HEAD:`) em que esta entrega põe o gate do
  cancelado — rebase de quem subir depois. Os gates não se chocam (vivo × cancelado).
- **Seção 9, bullet 3b**: o desconto como porta da comissão **paga** é da 1e, depois da noite do
  desconto (restrição 23), com o caso no verify de lá.

**Conferido e alinhado, sem mudança aqui**: a 1e cita pelos mesmos nomes o que esta entrega lhe
deixa (`primeiro_repasse_aberto`, a linha com `original_id`, a reconciliação idempotente,
`tipo`/`ciclo`/`linhas`, a guarda do cancelado) e o reteste dos cenários 9, 38 e 42b (cenário 23
de lá); a **1b-Q15** é citada igual na 1e (seção 9), na 2b (`:725`, `:1737`), na 3b (abertura da
seção 7 e seção 9) e na 6b (premissa 9 e seção 9 — "recomendada lá: A"); a 1c-Q8, Q10 e Q11 estão
aqui com as mesmas condicionais que a 1c dá (seção 7, abertura; seção 4; seção 9, ponto 10); a
2a-Q2 = B e a 2a-Q5 = D, com os quatro recados da 2a, batem com a 2a — e a 2a não tem pergunta
aberta (a Q7 e a Q8 de lá saíram na conferência: nome e PIX obrigatórios; "em confirmação" também
no Histórico), o que nada muda aqui (o bloco "o que foi pedido" mostra o que vier).

**Fora deste arquivo**: 1c (a 1c-Q8 ganhou o fato do hotfix: no vivo a taxa volta a ser só do
Superadmin); 2b e 3b (o hotfix e a 1e na seção 9 de lá); `ENCAVALAMENTO.md` (1e e hotfix na
ordem).

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

Base `main` em `f6ad283`; código conferido com `git show HEAD:` (`comissoes_ops.py:584-596`,
`:656-686`, `:804-873`; `casting_ops.py:120-162`; `comercial_ops.py:66-117`;
`notificacoes_ops.py:54-91`; `agenda_read.py:531-546`; `agenda_write.py:1465-1500`, `:1684`,
`:1720`, `:1760`). Espelho: taxa padrão 2,5, EducaManto vazia (5% de fábrica), 0 de 247 eventos
com venda com taxa própria; 2 usuários ativos CASTING. Linhas "Resposta do dono" e "Leitura"
intactas; abaixo da Leitura da Q15 entrou a "Consequência no plano" (e a da Q13 ganhou o fecho).
Palavras do dono no bloco "Quarta rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` e na seção 7 dos
planos 1b, 1c e 1e.

- **1b-Q15 = A** ("DRE do mês novo."): era o desenho; saíram as condicionais de B e C — seção 4
  ("Venda de vários dias" e docs/04), cenário 42c (resposta fixa; a coluna "deve falhar" virou
  "não"), premissa da passagem, seção 9 (3b e 2b), seção 10 (fase 8, clarify, tamanho ±0), topo.
- **1c-Q8 = A** ("Superadmin apenas."): `pode_editar_venda_do_cancelado` = SUPERADMIN real, sem o
  parâmetro "qual dado" que a B e a C pediam (−1 tarefa). Comercial, Financeiro e Casting que
  passam no gate de hoje recebem 409 `cancelado`; os cenários 16, 16b e 45b ficam com a recusa em
  definitivo. Tocados: seção 4 (Travas, contratos), seção 8 (quem age, dinheiro pago depois),
  seção 9 (1c, ponto 10; hotfix da taxa), seção 10 (fase 9).
- **1c-Q11 = C** ("Pode mexer sim."): vendedor, acréscimos e reembolsos entram nos dados de venda.
  Desenhado o que recongela — tabela nova "O que recongela" na seção 4: **vendedor** → `seller_id`
  e, quando ele comissiona, `commission_seller_id` e a cheia (pelo `should_have` do novo); a
  reconciliação vira **por beneficiário** (o congelado com o alvo, o antigo com zero — o que ele
  já recebeu sai como ajuste negativo no repasse dele, régua da D14; premissa explícita na seção
  8, para o dono discordar); na EducaManto só o `seller_id` muda. **Acréscimos** → no cancelado o
  `PUT …/acrescimos` **não** usa `substituir_acrescimos` (apaga e recria, perderia o vínculo de
  `event_cancellation_bvs` e o estado do BV pago — achado conferindo `comercial_ops.py:66-117`),
  e sim `alterar_acrescimos_do_cancelado`, por id; BV pago não muda (409); o valor do BV
  recongela o cheio do BV e a cheia da comissão (a base é venda − BV); acréscimo que não é BV não
  entra em conta. **Reembolsos** → as três rotas pela função, sem mexer no congelado. Só o
  orçamento segue travado. O contrato "vendedor diferente do gravado → 409" caiu. O verify ganhou
  o **16c** (troca de vendedor com comissão paga e a pagar, vendedor sem comissão, EducaManto,
  COMERCIAL recusado; mutação de um beneficiário só) e o **16d** (acréscimos e reembolsos; mutação
  por `substituir_acrescimos`). Tocados: seções 1, 4 (Modelo, `reaplicar_cancelado`,
  `comissoes_ops`, Travas, contratos, tela do cancelado, docs/04, "O que NÃO fazer"), 5, 6, 8, 9,
  10 e o topo.
- **1c-Q10, fluxo novo** ("Quando cancelado, pede para o casting excluir e avisar por WhatsApp
  para a pessoa que o evento foi cancelado."): o ato emite um sino novo ao **Casting**
  (`evento.cancelado_escala`, nome provisório, um por dia cancelado com escalados, link
  `?aba=producao`, urgente a 7 dias ou menos — acertado com o plano da 1c); o cancelamento
  **guarda o elenco do ato** (`event_cancellation_elenco`, terceira tabela, na mesma migration —
  a 1c sugere coluna JSON; o `/speckit-plan` escolhe, e a tabela é a recomendada daqui porque a
  multa aponta para a linha e o cachê de referência é dinheiro); o `POST …/multas` passa a
  `{elenco_id, valor}` e aceita quem o Casting já tirou da vaga — o que era condicional à 1c-Q10 =
  A virou o caso normal. Cenário **45c** novo (multa a quem saiu da vaga; mutação pela escala de
  hoje); o 44 conta o sino ao Casting. A convivência do e-mail do ato (1b-Q11 = B) com o
  WhatsApp e com o e-mail de remoção (o **mesmo** `send_removal_email`) **não foi decidida
  aqui**: é a **1c-Q12**, aberta no plano da 1c (recomendada lá: A). Ficou condicional na seção 4
  com o efeito de cada opção — A ou B: a condição "cancelado não manda o e-mail de remoção" em
  `casting_ops.assign_role` (`:150-161`) **sobe com esta entrega**, junto do e-mail do ato (+1;
  `casting_ops.py` entra na seção 5 como condicional); B ou C: o e-mail do ato sai (−2); D: nada.
- **1e-Q2 = C com regra nova** (a taxa da data de venda): conferido o desenho — a cheia congelada
  vinha de `comissao_cheia_do_evento` → `_get_commission_rate`/`_educamanto_commission_rate`
  (`comissoes_ops.py:584-596`), que devolvem a taxa do evento ou a **configurada hoje**; e o
  `reaplicar_cancelado` da terceira rodada recalculava a cheia "com o valor novo" pela mesma
  função — ou seja, depois de uma mudança da padrão, toda correção do cancelado puxaria a taxa
  nova (o oposto da regra). Ajustado: a taxa usada no ato é **congelada**
  (`event_cancellations.commission_rate`) e todo recongelamento a reusa; só a correção da própria
  taxa pelo Superadmin a troca. A regra "vigente na data de venda" mora na função única da taxa e
  é do item que a construir (plano 1e) — o congelamento a herda sem tarefa. Premissa nova: corrigir
  a taxa do cancelado à mão recongela para mais ou para menos (D14/D36), o "taxa nunca gera
  diferença" é da venda viva. Cenário **16e** novo (a padrão muda depois do ato e nada no
  cancelado acompanha; mutação lendo a função de hoje). +2.
- **1c-Q9 = A**: nada aqui (o bloco `cancelamento` já sai só com `show_comercial`).

**Recados do plano da 1c (quarta rodada), aplicados**: (1) a confirmação é a **1c-Q12** —
citada em todo o corpo no lugar de "a confirmação que a 1c abriu"; (2) o sino ao Casting é daqui,
um por dia cancelado com escalados, `?aba=producao`, urgente a ≤7 dias; (3) a lista do ato é
guardada aqui e a multa tardia lê dela (forma: tabela recomendada, JSON sugerido pela 1c — o
plan escolhe); (4) com a 1c-Q12 = A ou B a condição em `assign_role` sobe com esta entrega; com
B ou C o e-mail do ato sai — condicional; (5) vendedor, acréscimos e reembolsos pela função, e a
409 do vendedor caiu.

**Recados do plano da 1e (quarta rodada), aplicados** (seção 9, bullet "1e", e seção 4): (1) a
**trava no modelo** da linha de comissão paga (`valor_pago`, `liquidada_por_id`, `lote`) tem de
deixar passar os dois únicos toques desta entrega em linha paga — o `event_id` solto pela
exclusão (`aplicar_estorno_comissao`, `cancel_ops.py:173`) e o `event_id` trocado pela passagem
da venda do 1º dia (1b-Q5 = B; acrescentado daqui, a 1e citou só a exclusão); reconciliação,
vendedor trocado e recongelamento só criam ajuste, nunca reescrevem paga; (2) o **builder** da
Planilha (item partido em pago e o que falta) e `liquidar_periodo` (`with_for_update`, só o não
pago) são tocados aqui também — uma branch de cada vez; a trava pode subir antes, como hotfix, e
esta entrega rebaseia (o `with_for_update` fecha a corrida do cenário 30); (3) a taxa da data de
venda é uma **tabela de histórico da taxa padrão** lida por `_get_commission_rate` pela data de
venda — a comissão do retido usa essa taxa (congelada no ato), e a data de venda corrigida no
cancelado relê a taxa (a condicional "tabela × gravada no evento" saiu da seção 4 e da 9); (4) o
288 × 287 aparece na Planilha da 1e como "a pagar R$ 137,50" no item partido — a marca da
comissão própria do satélite na passagem da venda e o item partido se leem juntos no
`/speckit-plan` das duas (cenário 42c: nem desconto nem pagamento em dobro). Tamanho: ±0 aqui
(a trava e o item partido são da 1e; o rebase é custo de ordem).

**Perguntas**: nenhuma nova; **nenhuma aberta aqui**. Dependência externa: a **1c-Q12**.

**Tamanho**: **~260 tarefas** (254–266) com a Q15 = A e a 1c-Q12 = A (fase 9: ~12 → ~28); 57
cenários (+16c, 16d, 16e, 45c); 30 arquivos de backend (com `casting_ops.py`, condicional) e 22
do app interno; migration uma só, só `create_table`, agora com três tabelas (duas, se o plan
escolher a coluna JSON da 1c).

**Recados a outros planos (não editados daqui)**:

- **1e** — (a) a regra da 1e-Q2 tem de morar **na função única da taxa**
  (`_get_commission_rate`/`_educamanto_commission_rate`), que o congelamento do cancelado usa; (b)
  **ordem**: a 1b sobe antes — até a regra subir, não mudar a taxa padrão nas Configurações, ou
  trazer a regra antes da 1b (o hotfix da taxa e do vendedor, Nível 2, é candidato); (c)
  ~~dizer se a regra lê a taxa por data ou a grava no evento~~ respondido pela 1e (tabela de
  histórico): a data de venda corrigida no cancelado relê a taxa (uma linha no
  `reaplicar_cancelado` daqui); (d) a comissão do cancelado nunca acompanha a padrão depois do
  ato (a taxa fica congelada aqui) — a 1e não precisa tratar o cancelado; (e) a trava da linha
  paga deixa passar também o `event_id` trocado pela passagem da venda do 1º dia
  (`group_ops.passar_venda`), não só o da exclusão; (f) o 287 (R$ 137,50) — marca da passagem ×
  item partido — no plan das duas.
- **1c** — a 1b já cita a 1c-Q12 com o efeito de cada opção; o `assign_role` sobe com a 1b em A
  ou B (a 1c não o toca); a trava geral da 1c deixa livres no cancelado, além das portas da
  terceira rodada, o `PUT …/acrescimos`, as três rotas de reembolso e a escala (`assign_role`);
  a lista do ato fica como tabela aqui (o JSON sugerido lá é a alternativa).
- **`DUVIDAS.md`, `README.md`, `ENCAVALAMENTO.md`** — regerar: a 1b sem dúvida aberta (Q15 = A),
  dependente só da 1c-Q12; tamanho ~260; a restrição "não mudar a taxa padrão entre a 1b e a regra
  da 1e-Q2" (ou a regra antes) entra no encavalamento. *(Revisão de 13/10, abaixo: a 1b passa a
  ter duas abertas, Q16 e Q17.)*

### Conferência das respostas de 13/10/2026 (quarta rodada)

Revisor de fidelidade, contra as palavras do dono nas quatro rodadas (seção 7 deste plano, do 1c
— Q8 a Q12 — e do 1e — Q1 e Q2; blocos de 13/10 do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`) e o código
em `f6ad283` (`git show HEAD:app/calendar/comercial_ops.py:1-120` — os acréscimos são registro em
reais, `amount_brl`, fora de `sale_value`; o BV é o único que entra numa conta). Linhas "Resposta
do dono" e "Leitura" não tocadas; numeração intacta (Q6 e Q14 não reaproveitadas); as perguntas
novas usam o próximo número livre.

**Decisões de dinheiro tomadas como premissa, viradas pergunta** (lição da 303 — a aplicação da
quarta rodada as deixou "para o dono discordar se quiser"):
- **Q16 — o vendedor antigo do cancelado devolve o que já recebeu?** A Leitura da 1c-Q11 ("trocar
  o vendedor passa o retido e a comissão do retido ao novo vendedor") fecha a comissão **a
  pagar**, não a já paga: diz para onde a comissão vai, não se o antigo devolve. E dois sinais do
  dono puxam para lados opostos — a D14 (no cancelado, o pago a mais desconta no próximo repasse)
  × a 1b-Q12 ("a que desce não desconta") e o "trocar o vendedor depois do repasse não move
  comissão" do "Por que importa" que ele aceitou. Recomendada A (o desenho: desconta do antigo, o
  novo recebe inteira); B (o antigo fica, o novo recebe só a falta, −2 a 3); C (paga duas vezes).
  Riscada a premissa da seção 8; citada na seção 4 (`comissoes_ops`, "O que recongela"),
  contratos (`PATCH …/comercial`), docs/04, cenário 16c (o que muda em B e C, inclusive a
  mutação), topo, seções 1, 7 (abertura) e 10.
- **Q17 — corrigir a taxa do cancelado mexe na comissão paga, para mais e para menos?** A 1c-Q8
  listou "valor e taxa" entre os dados de venda que o Superadmin edita, mas a 1e-Q2 ("a taxa nunca
  gera diferença") e a 1b-Q12 ("a que desce não desconta") podem ser lidas como valendo também
  aqui; o agente tinha fechado como "D14/D36". Inclui a data de venda corrigida, que relê a taxa
  pela regra da 1e-Q2. Recomendada A (o desenho); B só para mais e C só a parte a pagar, +3 a 5
  cada (guardar com que taxa cada parte foi paga). Riscada a premissa; citada na seção 4 (a taxa
  em `comissoes_ops`, "O que recongela"), contratos, docs/04, cenários 16b e 16e, seções 1, 9
  (1e), 10 e topo.

**Conferido fiel, sem mudança**: **1b-Q15 = A** fixa em todo o corpo (seção 4, docs/04, 42c,
premissas, seção 10; o "com a Q15 = B" que sobra é do parágrafo datado da terceira rodada, como
registro). **Só o Superadmin** (1c-Q8 = A) em todas as portas (a)–(h), na flag, nos contratos e
nos cenários 16, 16b, 16c, 16d, 45b (409 para quem passa no gate de hoje, 403 para quem não
passa ou no endpoint novo). **Multa por `elenco_id`** aceitando quem já saiu da vaga — fechado
pelas palavras juntas ("inserir pagamentos de multas", 1c-Q7, e "pede para o casting excluir",
1c-Q10), como a 1c registrou; no ato continua por `role_id`. **Sino ao Casting** — é o "pede para
o casting" do dono; um por dia, urgente a ≤7 dias, sem o Superadmin, são desenho. **Condicional
da 1c-Q12** igual nas seções 4, 5, 6 (cenário 44), 9, 10 e topo. **Taxa congelada no ato** — a
regra da 1e-Q2 ("um evento com data de venda 12/10 deve usar a comissão configurada no dia
12/10") aplicada à letra: mudar a padrão depois não mexe em cancelado. **Acréscimo que não é BV
não entra em conta** — fiel a "mudar acréscimo refaz as contas" (pelo código, só o BV entra; o
valor da venda é campo próprio, também editável). Na **EducaManto** a troca de vendedor só muda o
`seller_id` — a comissão é do responsável, não do vendedor; fiel.

**Restos e buracos corrigidos**: seção 9 (hotfix da taxa) ainda citava o "vendedor diferente do
gravado → 409" que a quarta rodada derrubou — riscado; a flag `flags.can_edit_venda_cancelado`,
usada pela tela e pela trava da 1c, não estava no contrato do `GET /api/events/<id>` nem em
`agenda_read.py`/`lib/agenda.ts` — entrou; o cenário 45c não dizia o que o espião do e-mail conta
na remoção — conforme a 1c-Q12 (A ou B: zero); os `docs/01` a tocar não tinham o kind
`evento.cancelado_escala`, a tabela `event_cancellation_elenco`, o `POST …/multas` por
`elenco_id` nem o `PUT …/acrescimos` no cancelado — entraram.

**Perguntas**: duas novas, **Q16** e **Q17** ("nasceu da revisão de 13/10, quarta rodada"), com
Por que importa, Recomendado e opções; nenhuma pergunta aberta com resposta inventada; o desenho
segue a recomendada (A) das duas. Dependência externa: a **1c-Q12**.

**Tamanho**: **~260 tarefas** com as recomendadas (Q16 = A e Q17 = A não custam; Q16 = B −2 a 3;
Q17 = B ou C +3 a 5). 57 cenários.

**Fiel**: sim, depois das correções acima.

**Fora deste arquivo**: `DUVIDAS.md`/`README.md` — a 1b volta a ter duas abertas (Q16, Q17);
regerar com `gerar_duvidas.py`. Plano **1c** — a Leitura da 1c-Q11 fica como está; a Q16 daqui é
a parte que ela não diz (o recado da 1c "o retido e a comissão do retido passam ao novo" segue
valendo). Plano **1e** — a Q17 daqui não pede nada da 1e.

### Costura entre planos — 13/10/2026 (quarta rodada)

Conferência cruzada dos 14 planos depois da quarta rodada: os blocos de 13/10 (quarta rodada) da
seção 11 e a seção 9 de cada um, lidos nos dois lados. Linhas "Resposta do dono" e "Leitura"
intactas; nenhuma pergunta nova nem removida (abertas aqui: Q16 e Q17). Mudanças no corpo
marcadas "costura de 13/10, quarta rodada".

**Corrigido aqui**:
- **A lista do elenco no ato — uma forma só.** A seção 4 deixava o `/speckit-plan` escolher entre
  a tabela `event_cancellation_elenco` daqui e a coluna JSON que a 1c sugeria. Fica a **tabela**
  nas duas entregas (a multa aponta para a linha; o cachê de referência é dinheiro — "nada de
  dinheiro em JSON"); a 1c tirou a sugestão. Migration: **três** tabelas, sem o "duas, se…".
- **Seção 9, 1e — a regra da taxa não cabe no hotfix.** Dizia que trazer a regra da data de venda
  antes desta tinha o hotfix da taxa e do vendedor (Nível 2) como "candidato natural"; a regra é
  a tabela de histórico da taxa padrão (migration, parte 2 da 1e) — antes desta, só como entrega
  Nível 1 tirada da 1e. O recomendado é a restrição (não mudar a taxa padrão até a 1e), que o
  `ENCAVALAMENTO.md` registra. Entrou a **1e-Q6** (a taxa EducaManto que o ato congela).
- **Seção 9, 1e — as duas "travas".** O texto dizia "a trava pode subir antes como hotfix" ao lado
  da trava no modelo; a 1e as separa: o **hotfix da trava do lote** (Nível 2, sem coluna, noite 1:
  lote só sobre o não pago com `with_for_update`, item partido, "Não pago" de linha paga conforme
  a **1e-Q5**) sobe antes desta, que rebaseia; a **guarda no modelo** é da 1e, depois desta, e é
  ela que nasce deixando passar o `event_id` da exclusão e o da passagem da venda (a 1e passou a
  citar os dois). Seção 10 (Deploy) ganhou a ordem: depois dos dois hotfixes.
- **Seção 9, 1c ponto 10 — a 1c-Q12 com a palavra de lá** ("deixa de ser mandado", não "sai") e
  o kind do sino ao Casting por nome, `evento.cancelado_escala` (também no bullet da 2a); a Q16 e
  a Q17 citadas ao lado do vendedor e da taxa.
- **Seção 9, 3a — a 3a-Q8 alcança o corte de um dia.** O corte escala o BV gravado; com a 3a-Q8 =
  B, o BV em reais lançado à mão fica no valor digitado também no corte (+1 aqui). Não decidido
  aqui: a 3a-Q8 segue aberta lá e ganhou a frase no "Por que importa". O cancelamento inteiro não
  muda (1b-Q2).
- **Seção 9, 2b — irmãs Q16 × 2b-Q10**, as duas com a régua da D14 recomendada; e a migration de
  três tabelas.

**Conferido nos dois lados, sem mudança**: a **1c-Q12** citada igual na 1c, 2a, 4a e 4b (aberta,
recomendada A, o e-mail do ato e o de remoção; nenhuma das quatro decide); a **1b-Q15 = A** na 1e
(corrigido lá: ainda dizia "aberta"), 2b, 3b e 6b; a **1c-Q8 = A** e a **1c-Q11 = C** iguais na
1c, 2a, 3a e 6a; o **sino ao Casting** (um por dia cancelado com escalado, `?aba=producao`,
urgente a ≤7 dias) igual na 1c — que passou a dar o nome do kind —, 2a, 4a e 4b; a **Q16** e a
**Q17** não pedem nada a outro plano além de serem citadas (1c, 1e e 2b passaram a citá-las).

**Fora deste arquivo**: 1c (tabela no lugar do JSON, kind, Q16/Q17, `alterar_acrescimos_do_cancelado`
no lugar de `substituir_acrescimos`), 1e (exceção da passagem, 1b-Q15 respondida, Q17, ordem dos
hotfixes), 2a/4a/4b (kind), 2b (três tabelas, 1e-Q6, Q16), 3a (3a-Q8 × corte; o PUT do cancelado);
`ENCAVALAMENTO.md` (restrição da taxa, os dois hotfixes e a ordem entre eles).

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

Base `main` em `f6ad283`; código conferido com `git show HEAD:` (`casting_ops.py:140-162` — o `if`
do e-mail de remoção em `:153-161`; `comissoes_ops.py:188-192`, `:643-653`, `:841-846`;
`models.py:965-977`, as colunas de `CommissionPayment`). Linhas "Resposta do dono" e "Leitura"
intactas; abaixo da Leitura da Q16 e da Q17 entrou a "Consequência no plano". Palavras do dono no
bloco "Quinta rodada" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` e na seção 7 dos planos 1b, 1c e 1e.

- **Q16 = A** ("Deve gerar um saldo negativo em uma comissão futura desse vendedor. Por isso é
  importante ser tudo bem auditado pela tela das comissões."): era o desenho — o vendedor antigo
  devolve o que recebeu como linha negativa no primeiro repasse aberto dele; o novo recebe a
  comissão do retido inteira. Saíram os condicionais e as alternativas B/C: topo, resumo, seção 1,
  seção 4 (`comissoes_ops.py`, "O que recongela", contrato do `PATCH …/comercial`, docs/04),
  seção 6 (16c), seção 8 (a premissa virou decisão; continua premissa só o vendedor antigo sem
  repasse futuro), seção 9 (1c ponto 10; 2b, as irmãs Q16 × 2b-Q10, agora as duas respondidas na
  mesma régua), seção 10. **O "bem auditado"** virou requisito desta entrega: toda linha de ajuste
  de comissão que a 1b grava leva o **evento** (`event_id` + `event_title`), o **valor**
  (`amount`), a paga que acerta (`original_id`) e o **motivo** em palavras do dono, por constante
  em `app/constants.py` (comissão do retido, vendedor trocado — devolve / recebe, taxa corrigida,
  correção da venda, corte de dia) — nenhuma coluna nova; mostrar é da tela de Comissões do 1e. O
  16c ganhou a varredura "nenhuma linha de ajuste sem evento nem motivo", com mutação.
- **Q17 = A** ("Sim."): era o desenho — corrigir a taxa ou a data de venda do cancelado refaz a
  comissão do retido para mais e para menos, também a já paga. Saíram os condicionais (seção 4,
  "A taxa é a da data de venda" e "O que recongela"; seções 6, 8, 9 e 10). O 16b ganhou a variante
  da taxa descendo (desconto) e a da data de venda que cai em outra taxa (quando a regra da 1e-Q2
  existir). "Guardar com que taxa cada parte foi paga" entrou no "O que NÃO fazer".
- **1c-Q12 = A** (do plano da 1c: "Se ele já recebeu o e-mail automático de cancelamento, não
  precisa do e-mail 'sua participação foi cancelada'."): fixado — o e-mail do ato continua (item
  a da 1b-Q11 = B), e a condição "evento cancelado não manda o e-mail de remoção" em
  `casting_ops.assign_role` (o `if` de `:153-161` ganha `and not event.is_cancelled`) **sobe com
  esta entrega**, junto do e-mail do ato. `casting_ops.py` deixou de ser condicional na seção 5; a
  frase do diálogo "N artistas recebem o e-mail" fica; cenário 44 conta um e-mail por pessoa no
  ato, 45c conta zero na remoção do cancelado e um na remoção de evento vivo (regressão). Tocados:
  topo, resumo, seções 1, 4 (aviso, frontend, portal, docs, "O que NÃO fazer"), 5, 6, 8, 9 (1c,
  2a, conflito de arquivo) e 10 (clarify, fase 9, tamanho, smoke em produção).
- **1e-Q6 — conferida** (regra nova: a comissão do evento EducaManto, do vendedor e do
  responsável, vale pela data de **realização** e é paga no dia 5 do mês seguinte): **bate** com
  a Q2 daqui para o responsável — a comissão EducaManto do cancelado fica na data original (a do
  evento), que é o ciclo da realização no código de hoje (`comissoes_ops.py:841-846` e
  `ciclo_de_pagamento_expr`, `:188-192`; o repasse do mês sai no dia 5 do seguinte). O texto que
  dava a taxa EducaManto do ato como "conforme a 1e-Q6, A ou B" foi corrigido: a 1e-Q6 não
  escolheu nenhuma das duas, e a taxa que vale quando muda ficou com o repensar (1e-Q1) — até lá
  o ato congela a do dia, como hoje. **Não bate por falta de objeto** a parte "do vendedor": com
  responsável configurado, o beneficiário único da comissão EducaManto é o responsável
  (`_commission_beneficiary`, `:643-653`); o vendedor ganha o "acréscimo do vendedor", pago por
  fora (2b-Q4, em branco). Esta entrega não cria comissão de vendedor no EducaManto; se o 1e ou a
  2b criarem, o cancelado a leva como a do responsável (proporção do retido, data original) e a
  reconciliação por beneficiário já comporta — recado na seção 9, "1e".
- **1e-Q5 = A** citada na seção 9 (o hotfix da trava do lote: "Não pago" de linha paga só o
  Superadmin, e só para corrigir pagamento marcado por engano); nada muda aqui.
- **Recado da 2b — o cenário 42c × 1e-Q6 × 1b-Q15.** No corte do 1º dia de um musical EducaManto
  de vários dias, o desenho guardava a data da comissão EducaManto a pagar no dia cortado (uma
  marca que impedia o sincronismo de trocá-la — leitura do "mesmos valores e datas" da Q5 na
  conferência da segunda rodada, reforçada pela Q13). A 1e-Q6 diz que no EducaManto manda a data
  de **realização**, e o dia cortado não se realiza; a 1b-Q15 = A já leva a receita ao mês do
  novo 1º dia. As palavras não fecham (a Q5 e a Q13 puxam para a data antiga; a 1e-Q6, para a
  nova) → **Q18 nova**, com recomendação A (a data do novo 1º dia: é o que o sincronismo de hoje
  já faz, `comissoes_ops.py:841-846`; a marca não nasce, −1 a 2). Espelho: 0 grupos de vários
  dias cruzando o mês (EducaManto ou não). O desenho segue a A até a resposta: seção 4
  ("O que muda de lugar…"), seção 5 (`comissoes_ops.py`), cenário 42c (as duas mutações), docs/04,
  premissa da passagem (seção 8), 2b na seção 9, fase 6, resumo e topo. As linhas "Resposta" e
  "Por que importa" da Q5 e da Q13 ficaram intactas.
- **Recados da 1e (mesma rodada), aplicados**: (1) a causa de cada ajuste — a 1e cria a coluna
  `motivo` (lista fechada); como a 1b sobe antes, o motivo vai no prefixo da nota por constante,
  um por causa da lista da 1e, e a 1e preenche a coluna a partir dele (seção 4, "O que cada linha
  grava"); (2) a linha de **saldo** da 1e, sem `event_id`, cairia no filtro de estorno órfão
  (`_pending_reversals_query`, `:333-336`, e a cópia em `:438-443`): o "estorno órfão" vira um
  predicado só, que a 1e completa com a exclusão do saldo (seção 4); (3) a premissa "vendedor
  antigo sem repasse futuro" aponta para a linha de saldo da 1e e a **1e-Q8** (seção 8); (4) a
  taxa EducaManto congelada no ato já não dependia da "1e-Q6 = A" — corrigido acima (fica a do
  dia até o repensar). Tamanho ±0 (o predicado único estava na tarefa dos filtros).

**Perguntas**: **uma nova, aberta** — a **Q18** (nasceu da resposta de 13/10, quinta rodada —
1e-Q6: a data da comissão EducaManto a pagar no corte do 1º dia). Q16 e Q17 respondidas; nenhuma
dependência aberta (1c-Q12 respondida).

**Tamanho**: ~260 tarefas (254–266) com a Q18 = B; **~258** com a recomendada (A, sem a marca);
31 arquivos de backend (com `casting_ops.py`, agora certo) e 22 do app interno, 57 cenários.

**Recados (fora deste arquivo)**: **1e** — (1) a tela de Comissões tem de mostrar as linhas de
ajuste do cancelado com o evento, o motivo (o prefixo por constante desta entrega) e o valor; (2)
o vendedor antigo de cancelado com vendedor trocado tem de ver o próprio saldo negativo — o recorte
"o vendedor só vê os eventos dele" (1e-Q4) precisa ler o beneficiário da **linha**, não o vendedor
de hoje do evento; (3) a frase da 1e-Q6 "tanto do vendedor quanto do [responsável]" pede uma
comissão de vendedor no EducaManto que **não existe hoje** (beneficiário único = responsável;
`comissoes_ops.py:643-653`) — é decisão a confirmar com o dono lá (ou na 2b-Q4), não a supor.
**2b** — a 2b-Q10 = C e a Q16 = A dão a mesma régua; as linhas de ajuste da troca de tipo devem
gravar o motivo pela mesma constante; e o cenário 11 (EducaManto cancelado) e o 42c rodam de novo
depois da 2b, com a data da Q18. **1e** — a Q18 é a 1e-Q6 aplicada ao corte de um dia: se a 1e
escrever a regra da data de realização na função do ciclo, ela vale também aqui (com a A, nada a
mais). `DUVIDAS.md`/`README.md` — a 1b fica com **uma** aberta (Q18, nova); regerar com
`gerar_duvidas.py`. `ENCAVALAMENTO.md` — a dependência 1b × 1c-Q12 fecha; a Q18 entra entre as
que mudam dinheiro (EducaManto).

### Conferência das respostas de 13/10/2026 (quinta rodada)

Revisor de fidelidade, só este arquivo (Edit). Código conferido por `git show HEAD:`
(`comissoes_ops.py:836-862` — o comentário da 109 e o `payable_from` do responsável). Linhas
"Resposta do dono" e "Leitura" intactas; numeração das abertas intacta (Q18).

- **Q16 = A e Q17 = A — fiéis.** O antigo devolve como linha negativa no primeiro repasse aberto
  dele, o novo recebe a comissão do retido inteira; a taxa (ou a data de venda) corrigida no
  cancelado refaz para mais e para menos. **Uma decisão do agente desfeita**: a premissa do
  vendedor antigo sem repasse futuro terminava em "a Manto cobra à mão" — cobrar por fora ou dar
  baixa não está nas palavras do dono e é a **1e-Q8**, aberta; riscado, com a remissão (seção 8).
- **1c-Q12 = A — fiel**; sobrou um "Fica uma dependência externa: a 1c-Q12, aberta" na abertura da
  seção 7, no mesmo parágrafo que já dizia "nenhuma dependência aberta" — riscado.
- **1e-Q6 — nenhuma decisão tomada aqui.** A seção 9 (1e) registra a comissão do vendedor no
  EducaManto como "decisão a confirmar", e ela é a **1e-Q7** lá; esta entrega não a cria.
- **Q18 — de negócio e bem formada, com dois consertos.** É dinheiro (quando o responsável recebe),
  as palavras do dono puxam para lados opostos (a Q5 "mesmos valores e datas" e a Q13 × a 1e-Q6),
  tem Por que importa, Recomendado com motivo, opções A–B e a resposta em branco. (1) O exemplo
  dizia que o repasse de 05/11 vinha "antes de o show acontecer" — falso: o novo 1º dia é 01/11 e
  o repasse de 05/11 vem depois dele; o que a B faz é pagar no repasse do mês do dia que não
  aconteceu, um mês antes da regra da realização (05/12). Corrigido no Por que importa e na opção
  B; saiu também a citação entre aspas "só se paga depois de realizado", que parecia palavra do dono
  e é paráfrase do comentário do código. A recomendação (A) não muda. (2) O marcador "(nasceu…)"
  estava no começo do título; foi para o fim, depois do "?", como nas outras.
- **Restos**: nenhum condicional da Q16, Q17 ou 1c-Q12 ficou de pé fora dos riscados.

Fiel: **sim**, depois das correções acima.

### Costura entre planos — 13/10/2026 (quinta rodada)

- **O motivo do ajuste — 1b × 1e × 2b.** A constante de `app/constants.py` (seção 4, "O que cada
  linha grava") passou a ser **a** tabela dos motivos de ajuste de comissão, com o código da coluna
  `motivo` da 1e ao lado de cada texto (o mesmo mapa está na parte 4 do plano 1e). Entraram dois
  textos que faltavam para os planos dizerem o mesmo: **"Exclusão do evento"** (`exclusao`), no
  estorno da exclusão que esta entrega já leva ao primeiro repasse aberto, e **"Troca de tipo"**
  (`troca_de_tipo`), declarado aqui e usado pela 2b. Seção 5 (`app/constants.py`) idem. Tamanho ±0.
- **O recorte do vendedor (1e-Q4)** — o recado desta entrega ("ler o beneficiário da linha, não o
  vendedor de hoje do evento") foi aplicado na 1e (parte 1, parte 4, premissa 22, cenário 45). O
  filtro de hoje já é pela linha (`seller_filter = current_user.id` sobre
  `CommissionPayment.seller_id`); a 1e não pode trocá-lo pelo vendedor do evento.
- **O estorno órfão × a linha de saldo da 1e** — os dois planos dizem o mesmo: um predicado só
  aqui; a 1e acrescenta nele a exclusão da linha de saldo.
- **Q18 × 1e e 2b** — a 1e cita a Q18 (seção 9, 1b) e a 2b passou a citá-la no lugar do "é da
  1b/1e" (seção 9 de lá, item g).
- **Fora deste arquivo**: `ENCAVALAMENTO.md` (1b ~258–260, uma aberta, a Q18; a dependência da
  1c-Q12 fechada); `DUVIDAS.md` (regerar: a Q18 com o exemplo corrigido).


### Respostas do dono aplicadas — 13/10/2026 (sexta rodada)

Contra a `main` em `f6ad283` (só leitura). Respostas: **1b-Q18** = A, e o efeito aqui da **1e-Q7**
= B / **2b-Q4** = B (a comissão do vendedor no EducaManto é o acréscimo da calculadora), da
**2b-Q1** = B (os dias do musical nascem juntos, agrupados) e da **3a-Q8** = A. Linhas "Resposta do
dono" e "Leitura" intocadas; "Consequência no plano" acrescentada na Q18.

- **Q18 = A** ("Passa para o próximo mês mesmo") — fixado, sem condicionais: no corte do 1º dia a
  comissão EducaManto a pagar vai à data do novo 1º dia (a da realização), pelo sincronismo de
  hoje (`comissoes_ops.py:845-846`, `:858`); **saiu a marca** da data antiga e o ramo EducaManto
  que a manteria. Cabeçalho, resumo, seção 1 ("De fora"), seção 4 ("Venda de vários dias"),
  invariantes, seção 5 (`comissoes_ops.py`), cenário 42c (sem a variante da B; mutação reescrita),
  premissa da passagem, seção 9 (2b), seção 10 (clarify e fase 6).
- **A comissão do vendedor no EducaManto no cancelado — conferida, fecha sem pergunta nova.** A
  1b-Q2 fala de "comissão" sem dizer de quem ("BV e comissão caem; se sobrar multa contratual — o
  retido —, os dois saem proporcionais ao que sobrou, na data original"), e o dono chamou o
  acréscimo de "a comissão do vendedor" (2b-Q4). Então ela segue a regra do retido: alvo =
  `comissao_do_retido(acréscimo, retido, venda)`, a linha a pagar reduzida no lugar, a nova
  positiva com `payable_from` = data do evento, o ajuste de uma paga no primeiro repasse aberto do
  vendedor (D14), a multa ao elenco sem mexer nela (Q10), a troca de vendedor do cancelado
  passando-a ao novo (Q16 = A, cenário 16c iv) e o corte do 1º dia levando-a ao novo 1º dia (Q18 =
  A). A reconciliação por beneficiário desta entrega já comporta dois beneficiários; **quem liga a
  linha do vendedor nela é a 2b**, que a cria e sobe depois (ordem A) — esta entrega não ganha
  tarefa. Seção 9 ("1e" e "2b"), cenário 16c (iv).
- **2b-Q1 = B** (seção 9, 2b): os dias do musical nascem agrupados, venda no 1º dia — o corte do
  1º dia e o cancelamento de alguns dias valem para eles como para todo grupo; nada muda aqui.
- **3a-Q8 = A** (seção 9, 3a): o corte de um dia escala o BV em reais como todo BV gravado — o
  desenho que já estava; o "+1 com a B" não nasce.
- **Perguntas novas**: nenhuma. **Abertas**: nenhuma.
- **Tamanho**: ~258 (com a recomendada da Q18) → **~258 tarefas (253–263)**, confirmado; 57
  cenários. Migration igual (três tabelas).
- **Recados (não editados aqui)**: **2b** — no cancelado, a linha do acréscimo do vendedor entra na
  reconciliação por beneficiário com `comissao_do_retido(acréscimo, retido, venda)` e a data do
  evento; a 2b decide de onde o alvo lê o acréscimo cheio (o congelado guarda uma comissão só) e
  roda de novo os cenários 11 e 16c daqui. **1e** — nada novo (a 1e já registra a Q18 = A).
  **`ENCAVALAMENTO.md`** — 1b ~258, nenhuma aberta; o "+1 com a 3a-Q8 = B" sai.
  **`DUVIDAS.md`** — Q18 respondida (regerar com `gerar_duvidas.py`).

### Conferência das respostas de 13/10/2026 (sexta rodada)

_Revisor de fidelidade; leitura das passagens que citam a Q18, a comissão EducaManto no corte e
a linha do vendedor (cabeçalho, seções 1, 4 "Venda de vários dias" e "Muda de dono", 5, 6
cenário 42c, 7, 9 e 10). Linhas "Resposta do dono"/"Leitura" intactas._

- **Q18 = A à letra** ("Passa para o próximo mês mesmo"): a comissão EducaManto a pagar vai à data
  do novo 1º dia; saiu a marca e o ramo que a manteriam; nenhum condicional "com a B" de pé fora
  dos riscados. Fiel.
- **A linha do vendedor no EducaManto no cancelado** seguir a regra do retido sem pergunta nova:
  conferido — a Q2 daqui diz "BV e comissão caem; … os dois saem proporcionais ao que sobrou", sem
  distinguir de quem, e o dono chamou o acréscimo de "a comissão do vendedor" (2b-Q4). Leitura das
  palavras, não decisão nova. Fiel.
- **Decisão de negócio virada pergunta**: nenhuma. **Restos**: nenhum. **Fiel**: sim.

### Costura entre planos — 13/10/2026 (sexta rodada)

_Recados do topo da seção 9 da 2b; só este arquivo (Edit)._

- **`educamanto_comissao_vendedor` na passagem da venda**: entra na constante dos campos que passam
  ao novo principal (é dado da venda), ao contrário de `educamanto_quote_id`/`educamanto_pagina`,
  que são de cada dia — seção 4 ("Fica com o antigo 1º dia", nota da 2b) e seção 9 (bullet 2b,
  item a). Quem estende a constante é a 2b, que sobe depois (noite 7).
- **"Todo ensaio vivo do cancelado" → "todo ensaio que serve só a ele"**: a partir da 2b (Peça 3,
  `ensaios_so_deste`); o compartilhado segue a **2b-Q14**, aberta (recomendada A: continua para os
  outros; a origem passa ao próximo vivo; o sino diz que continua) — seção 4 ("Ensaio do show
  cancelado e aviso") e seção 9 (bullet 2b, item b). Na noite desta entrega os dois conjuntos são
  iguais; a troca é tarefa da 2b, que roda de novo os cenários 11, 16c e 44 daqui.
- **Linha do vendedor no cancelado e a 1b-Q16**: já estava (bullet 2b e bullet 1e). A 2b corrigiu
  lá a frase "na EducaManto a troca de vendedor do cancelado não move comissão".
- **Contradição de negócio**: nenhuma. **Tamanho**: igual (~258).

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só Edit. Recados do topo da seção 9 da 2b ("1b")._

- **2b-Q14 = A e 2b-Q15 = B** — o ensaio que serve também a outro evento só perde o cancelado e cai
  com o último, para **todo** tipo (SHOW incluído); se o cancelado era a origem, a origem e o
  título passam ao próximo vivo; o sino `evento.cancelado` sai também quando o ensaio continua.
  Seção 4 ("Ensaio do show cancelado e aviso") e seção 9 (bullet 2b, item b), com o "quem constrói
  o quê" dito igual na 1c e na 2b: a 1b (noite 2) constrói "todo ensaio vivo do cancelado é
  cancelado" (1c-Q3) — exato até a noite 7 —; a 2b troca a chamada, a passagem da origem e a
  condição do sino.
- **Cancelar só alguns dias de um grupo com o ensaio do grupo** — no musical (2b-Q16 = A), a partir
  da 2b o ensaio de um dia serve a todos os dias: cortar alguns dias, inclusive só o 1º, não o
  derruba (a origem passa ao novo principal; cai com o último dia vivo). No SHOW de vários dias é a
  **2b-Q19**, aberta na 2b (recomendada B: cada dia com o seu ensaio). O "não passa ao novo
  principal — sem exceção" da seção 4 ficou marcado como "até a noite 7".
- **2b-Q11/Q12/Q13 e 1e-Q9** — nada aqui: a linha do vendedor EducaManto no cancelado segue a Q2
  (premissa 30 da 1e); a vaga paga do fornecedor dos técnicos é cachê de vaga como qualquer outro
  (cachê pago recusa o cancelamento, Q4; entra na escala do ato e na multa como a vaga paga do
  técnico do SHOW já entra — só a vaga de presença fica de fora, seção 4).
- **Tamanho**: igual (~258) — as trocas são tarefas da 2b. **Abertas**: nenhuma.

### Costura da oitava rodada — 13/10/2026

_Recado da 2b (topo da seção 9 de lá, "Recados da oitava rodada", 1b); só este arquivo, por
trecho. Nenhuma pergunta daqui foi respondida nesta rodada._

- **2b-Q19 respondida com regra nova** ("Se tem apenas um ensaio para os 5 dias, significa que é
  apenas 1. Agora se vários forem marcados e associados, significa que são diferentes ensaios"),
  lida pela 2b para todo grupo de vários dias — o musical **e** o SHOW da 3b. **Cancelar só alguns
  dias de um grupo com o ensaio do grupo**: o que esta entrega constrói ("todo ensaio vivo do dia
  cancelado cai") continua **exato até a noite 7**, porque até lá cada ensaio é do dia em que foi
  marcado. A partir da 2b: o ensaio único e os de "todos os dias" continuam para os dias que ficam
  (a origem e o título passam ao dia vivo mais cedo, ou ao novo principal no corte só do 1º dia);
  o de "só estes dias" perde o dia e cai quando era o último escolhido; cancelar todos os dias
  derruba todos; com um ensaio só restando, ele vale para todos os dias. O sino diz o que caiu e
  para quais dias o que continua vale. Seção 4 ("Ensaio do show cancelado e aviso", a nota "até a
  noite 7") e seção 9 (bullet 2b, item b). O que a 2b muda aqui continua sendo só a chamada
  (`ensaios_so_deste` já traz a regra do grupo) e a frase do sino — nenhuma linha de código desta
  entrega.
- **2b-Q21** (nova, aberta na 2b, recomendada C): se marcar um ensaio num dia do grupo já o
  associa àquele dia. Mora lá; muda quais ensaios caem no corte de um dia (com a B, cada ensaio
  é do dia em que foi marcado quando há mais de um), não o que esta entrega constrói.
- **2b-Q18 = A e 2b-Q20 = A**: nada aqui (teto da vaga paga e vagas de som na troca de tipo).
- **Tamanho**: igual (~258). **Ordem**: igual (noite 2). **Abertas**: nenhuma.

### Respostas do dono aplicadas — 14/10/2026 (nona rodada)

Nenhuma dúvida da 1b nesta rodada. A **2b-Q21** (que encosta aqui pelo cancelamento de um dia do
grupo) foi respondida **C**, a recomendada: o primeiro ensaio do grupo vale para todos os dias sem
pergunta; ao marcar outro num grupo que já tem ensaio, a tela pergunta "Vale para: todos os dias do
grupo / só estes dias", mostra o que muda e não salva sem a escolha; muda-se depois na tela do
ensaio. Tirada a marca de "aberta na 2b" nos dois lugares que a citavam: seção 4 ("Ensaio do show
cancelado e aviso", a regra a partir da 2b) e seção 9 (bullet 2b). A variante B citada na costura
da oitava rodada ("cada ensaio é do dia em que foi marcado quando há mais de um") não vale mais; o
bloco fica como histórico. **Código, tamanho e ordem**: nada muda (~258; noite 2). **Abertas
aqui**: nenhuma.
