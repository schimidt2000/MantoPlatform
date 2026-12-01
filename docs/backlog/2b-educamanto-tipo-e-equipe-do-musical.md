# EducaManto: tipo + equipe do musical — plano e dúvidas

> **Onda** 2 · **Nível** 1 (constituição VI: migration com tabela nova, endpoints novos — o
> prefill e a ligação de um ensaio a mais de um evento —, cartão novo no Novo evento, quatro
> domínios — agenda, EducaManto, comissão e ensaio/portal) · **Tamanho** G, no teto _(14/10,
> nona rodada)_: **~129 tarefas** (122 a 137) com as respostas da oitava rodada e a **Q21 = C**
> (a recomendada, que o plano já contava — o número não muda) — era ~125 na sétima (com as
> recomendadas de Q18–Q20) e ~118 na sexta; ~14
> arquivos de backend com um módulo novo, ~13 do app interno com um componente novo, 5 docs; duas
> regras de dinheiro novas — a Q10 = C (quinta rodada) e a comissão do vendedor no EducaManto (Q4
> = B com a 1e-Q7 = B) — e uma regra de ensaio nova (um ensaio para mais de um evento, Q7 — e,
> com a Q15 = B, entre **quaisquer** eventos, SHOW incluído). A
> conta, fase a fase, está na seção 10 (era ~62 na estimativa original, ~84 depois das revisões de
> 02/10, ~98 até a quinta rodada, ~118 na sexta, ~125 na sétima) · **Migration** sim, uma: cinco
> colunas e uma tabela, com um passo de dados da oitava rodada (premissa 43)
> (`educamanto_musical_items.gera_vaga`; `calendar_events.educamanto_quote_id`,
> `educamanto_pagina` e `educamanto_comissao_vendedor`; `commission_payments.parte`; a tabela de
> ligação `ensaio_eventos`) — seção 10 · **Sexta rodada (13/10)** respondidas as nove dúvidas
> que estavam abertas: **Q1 = B** (os dias nascem juntos, agrupados — pelo endpoint dos dias da
> 3b, que sobe antes na ordem A; seção 9), **Q2 = B** (sem "Vincular orçamento EducaManto"),
> **Q3 = A com o transporte** (teto = custo por pessoa do cenário do dia + adicional fora de SP
> por pessoa, a conta do show comum), **Q4 = B, e o acréscimo é comissão** (com a **1e-Q7 = B**:
> o acréscimo do vendedor entra no evento como comissão do vendedor, linha própria, paga pela
> realização), **Q5 = B** (só o Superadmin troca de/para EducaManto), **Q6 = A como presenças**
> (as vagas técnicas nascem sem valor ~~; o fornecedor dos técnicos recebe à parte, fora das vagas —
> Q13, recomendada por Gasto Extra na conferência da sexta rodada~~ — _sétima rodada: o fornecedor
> recebe pela vaga paga, Q13 = C_),
> **Q7 = B com regra nova** (todo EducaManto pede ensaio; vários ensaios; um ensaio pode servir a
> dois eventos), **Q8 = C** (troca pelo Google: histórico e sino só ao Superadmin), **Q9 = A**
> (os ensaios ficam na troca SHOW → EducaManto) · **Sétima rodada (13/10)** respondidas as sete
> que a sexta abriu: **Q11 = A** (a comissão do vendedor sai da base dos 5% do responsável),
> **Q12 = B** (ela acompanha a venda na mesma proporção enquanto não foi paga; com a **1e-Q9 = A**,
> contra a recomendada, depois de paga não muda mais — saiu daqui o ramo dela no acerto da 1e),
> **Q13 = C** (o fornecedor dos técnicos entra como **vaga paga**, "como se fosse uma pessoa
> escalada. Como já funciona nos shows"; o cachê baixa os 5%; Gasto Extra continua fora da conta
> dos 5% — desfaz a leitura "fora das vagas"), **Q14 = A** (o ensaio compartilhado continua para os
> eventos que ficam e cai com o último), **Q15 = B** (o ensaio compartilhado vale entre quaisquer
> eventos, SHOW incluído — muda a saída de SHOW da 239 e o cancelamento da 1b), **Q16 = A** (no
> musical, o ensaio de um dia vale para todos os dias do grupo — _oitava rodada, Q19_: quando é o
> único do grupo; com vários, cada um os seus), **Q17 = A** (o Casting é cobrado
> das presenças) · ~~**Abertas** três, nascidas da sétima rodada: **Q18** … **Q19** … **Q20**~~
> **Oitava rodada (13/10)** respondidas as três que a sétima abriu: **Q18 = A** ("isso mesmo": o
> teto da vaga paga do fornecedor é o som e iluminação do caso da página por dia + o transporte de
> cada técnico fora de SP), **Q19 com regra nova** ("Se tem apenas um ensaio para os 5 dias,
> significa que é apenas 1. Agora se vários forem marcados e associados, significa que são
> diferentes ensaios" — lida para todo grupo de vários dias, SHOW da 3b e musical) e **Q20 = A**
> ("Fica, mas se precisa excluo manualmente": na correção SHOW → EducaManto as duas vagas de som
> ficam) · ~~**Aberta** uma, nascida da oitava rodada: **Q21**~~ **Nona rodada (14/10)**
> respondida a que a oitava abriu: **Q21 = C** (no grupo de vários dias, o primeiro ensaio vale
> para todos sem pergunta; ao marcar outro num grupo que já tem ensaio, a tela pergunta "Vale para:
> todos os dias do grupo / só estes dias" e mostra o que muda; sem escolher não salva; muda-se
> depois na tela do ensaio) · **Nenhuma dúvida aberta.**
> · **Decisões que governam** D19 (substitui a D7), fato 7, e as respostas de
> 06/10 de outros planos (1b-Q1 = C: o musical agrupado se cancela inteiro ou só alguns dias,
> sem desagrupar, na 1b; 3a-Q1 = B — o BV definido na calculadora, proporcional — e o PIX
> obrigatório do BV: base da Q4; 1b-Q3: base da Q10, nova) e as da segunda rodada (1b-Q5 = B: só
> o 1º dia cancelado passa a venda ao dia seguinte; 1b-Q7: o pago a menos do passado fica quieto
> — base da Q10, reescrita; 1b-Q10 = A e 1b-Q11 = B: a multa não mexe na comissão, e-mail aos
> escalados e sino ao Ensaio — base da Q9, reescrita; 1c-Q2, Q4 e Q5: o cancelado some das listas
> e recusa ações) e as da terceira rodada de 13/10 (1b-Q12 = B: a comissão que sobe depois do
> repasse é paga no próximo, item próprio 1e — base da Q10, reescrita de novo; 1c-Q7 = A com os
> dados de venda editáveis: a troca de tipo no cancelado é recusada; 3b-Q7: o acréscimo manual
> entra uma vez e o BV sobre o total — da calculadora, que a contratação Manto embutida herda)
> · **Estado** planejado · **Base** `main` em `f6ad283` (01/10/2026); as citações novas da sexta
> rodada foram abertas em `0f30158` (`git show HEAD:`) · **Escrito
> em** 01/10/2026 · **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026, duas rodadas,
> e 13/10/2026 (terceira a oitava rodadas; as citações novas da sétima e da oitava também em
> `0f30158`) ·
> **13/10, quarta rodada** nenhuma daqui
> respondida; a **1e-Q1** ("precisamos repensar sobre essa comissão no lucro") põe os 5% do lucro
> do responsável EducaManto em revisão, em conversa própria do dono — o texto daqui passa a
> tratá-los como a regra **de hoje** (Q1, Q3, Q4, Q5, Q10 e premissa 29); a **1e-Q2** (a taxa é a
> da data de venda) ~~alcança, pelas palavras, também a taxa EducaManto, que mora nas mesmas
> Configurações~~ _(conferência da quarta rodada)_ vale para a taxa do **vendedor** (a padrão e a
> do evento, as da pergunta); a taxa EducaManto (5%) ~~a 1e deixa como hoje até o repensar da
> 1e-Q1 (premissa 20 de lá)~~ _(costura de 13/10, quarta rodada)_ segue a **1e-Q6**, ~~aberta lá
> (também pela data de venda até o repensar? recomendado: sim)~~ _(quinta rodada: respondida com
> regra nova sobre a data de realização, que não fala da taxa — a taxa EducaManto fica como hoje,
> a do dia, até o repensar, pela leitura da 1e)_ — o 2b só lê o que a 1e fixar (seção 9, 1e); 1b-Q15 = A citada
> · **13/10, quinta rodada** a **Q10 = C**, lida ("No caso, sim então" — a C é a leitura da
> recomendada, coerente com a 1b-Q16) (quem passa a ter direito recebe; o pago ao outro vira
> desconto numa comissão futura dele); a **1e-Q6** respondeu com regra nova — a comissão do evento
> EducaManto, "tanto do vendedor quanto do [responsável]", pela data de **realização**, no dia 5 do mês
> seguinte: a do responsável já é assim hoje; a do **vendedor** não existe no sistema — ~~é a
> **1e-Q7**, aberta lá, que encosta na Q4 daqui~~ _(sexta rodada: a 1e-Q7 saiu B — é o acréscimo
> da calculadora, que este item leva ao evento; seção 4, "Comissão do vendedor")_ (seção 9, 1e,
> item g)

O dono ganha o evento EducaManto lançado **pela plataforma**: o tipo entra no Novo evento e na
edição, e o evento criado de uma página do orçamento EducaManto nasce — **com todos os dias de uma
vez, já agrupados, a venda no 1º** (Q1 = B) — com as vagas por função, o teto do orçamento mais o
adicional de transporte por pessoa (Q3), as vagas técnicas como presenças sem valor (Q6) e, ao lado
delas, a **vaga paga do fornecedor dos técnicos**, como o técnico do SHOW (Q13 = C), "precisa
ensaio" ligado em todo dia (Q7) e o valor de venda da página; o acréscimo do vendedor da
calculadora vira a **comissão do vendedor** do evento, numa linha ao lado da do responsável, paga
no dia 5 do mês seguinte ao evento (Q4 = B e 1e-Q7 = B), acompanhando a venda até ser paga (Q12 =
B; depois, fica — 1e-Q9 = A) e fora da base dos 5% do responsável (Q11 = A). A comercial ganha "Criar evento" no
histórico EducaManto; o evento que veio do Google continua à mão (Q2 = B). Só o Superadmin troca o
tipo de/para EducaManto, com aviso e confirmação (Q5 = B); a troca feita no Google fica no
histórico e chega ao Superadmin pelo sino (Q8 = C); na correção SHOW → EducaManto os ensaios ficam
(Q9 = A). Regra nova da sexta rodada: **um ensaio pode servir a mais de um evento** (Q7) — peça
própria, a Peça 3, que pode subir separada; _(sétima rodada)_ entre **quaisquer** eventos, SHOW
incluído (Q15 = B): trocar o tipo de um SHOW ou cancelar um evento deixa de derrubar o ensaio que
serve a outro — ele cai com o último (Q14 = A) —, e no musical o ensaio de um dia vale para todos
os dias (Q16 = A — _oitava rodada_: quando é o único do grupo, Q19). ~~Sete dúvidas novas (Q11–Q17)~~ _As sete da sexta rodada foram respondidas
na sétima._ ~~**Três dúvidas novas** (Q18–Q20)~~ _(oitava rodada)_ As três da sétima foram
respondidas: o teto da vaga paga do fornecedor é o som e iluminação do caso por dia mais o
transporte de cada técnico fora de SP (Q18 = A); na correção SHOW → EducaManto as duas vagas de som
**ficam**, e a que não servir se exclui à mão (Q20 = A); e, em **todo grupo de vários dias** —
musical e SHOW da 3b —, um ensaio só vale para todos os dias, e vários "marcados e associados"
valem cada um para os seus (Q19): a fila do Ensaio e o portal seguem essa regra, e cancelar um dia
derruba só o ensaio que era só dele. ~~**Uma dúvida nova** (Q21)~~ _(nona rodada)_ A Q21 foi
respondida **C**: o primeiro ensaio do grupo vale para todos os dias sem pergunta; ao marcar outro
num grupo que já tem ensaio, a tela pergunta "Vale para: todos os dias do grupo / só estes dias",
mostra o que muda para o que já existe e não salva sem a escolha, que se muda depois na tela do
ensaio — então os dois ensaios mínimos do musical valem para todos se a equipe escolher "todos".
Cancelar o musical agrupado, inteiro ou só alguns dias — inclusive só o 1º dia, que passa a venda
ao dia seguinte (1b-Q5 = B) —, é da 1b. A Q10 foi respondida C em 13/10, quinta rodada. O dia
cancelado não aparece nas listas novas do 2b (1c-Q4).
**Atenção já, para o Jundiaí à mão**: vaga de personagem criada em
evento vindo do Google é apagada pelo sync, com e-mail de remoção — início da seção 9.

## 1. O pedido

Nas palavras do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, "Decisões do dono"):

> | D7 | EducaManto | Só o tipo EDU no Novo evento e na edição; Comercial e Superadmin lançam.
> Sem permissão nova. |

> | D19 | EducaManto (29/09) | **Tipo + equipe do musical**: o evento nasce com as vagas por
> função (cara limpa, bonecos, produção, técnico) do orçamento EducaManto. **Substitui a D7**;
> vira Nível 1 e sai da onda 1. |

Fato 7 da triagem ("Fatos conferidos que mudam a prioridade"):

> **O evento só é EducaManto pelo prefixo `(EDU` no título**, e `build_gc_title`
> (`app/calendar/event_ops.py:385`) troca o prefixo sem aviso quando se escolhe outro tipo — a
> comissão EDU depende disso.

Recontagem em produção (29/09):

> **EducaManto**: o tipo gravado é `EDUCAMANTO` (não `EDU`). Os 4 eventos EDU vieram todos do
> Google, e mal: no Jundiaí (1321–1323) o nome do musical virou uma vaga de elenco, não há técnico
> de som e os ensaios 1247/1248 não estão ligados ao evento.

Linha da tabela de ondas:

> | 2 | EducaManto: tipo + equipe do musical | 1 | G | a decidir no plan | D19 (substitui a D7),
> fato 7. Sobe com a onda 2 ou sozinha, o que ficar pronto antes. |

"O que é do dono, sem código":

> **Agora**: criar à mão as vagas do Jundiaí (1321) para lançar os cachês — o elenco veio do
> Google como uma vaga só com o nome do musical.

"Riscos transversais" que tocam este item:

> **Comissão por quatro portas** (tipo EDU, estorno no ciclo, BV fora da base, desconto e
> retido): cada verify confere a comissão a pagar resultante; as ondas 1–3 pedem um verify cruzado
> da Planilha e da DRE.

> **E-mail real**: aviso ao elenco no cancelamento, `notify_ensaio_team` no EDU com "precisa
> ensaio", convite do coordenador. Verify com `FLASK_ENV=development` e `MANTO_SEM_THREADS=1`.

_O que a triagem acrescentou: a D19 junta duas coisas que hoje não existem — (a) o tipo
EducaManto escolhível no Novo evento e na edição, por Comercial e Superadmin, sem permissão nova
(é o que sobrou da D7); (b) o evento nascer com as vagas por função do orçamento EducaManto. O
caso do Jundiaí (1321–1323) é do dono, à mão, sem código — este item não o conserta
retroativamente, a não ser que o dono peça (seção 7)._

Respostas de 06/10/2026 que tocam este item (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Respostas de
06/10/2026"; as palavras do dono estão na seção 7 dos planos 1b, 1c e 3a — nenhuma dúvida daqui foi
respondida):

> - **D2** — o BV nasce na calculadora e **acompanha o valor final na mesma proporção** […] —
>   3a-Q1 = B. […] Regra nova: evento com BV **exige o PIX de quem recebe o BV**, para ir à
>   Planilha de Pagamentos.
> - **Cancelamento** — venda de vários dias cancela inteira ou só alguns dias, sem desagrupar, com
>   devolução parcial por dia (1b-Q1 = C […]); […] o ensaio do show cancelado **é cancelado
>   junto**, com aviso a quem o marcou e aos artistas escalados (1c-Q3 = C, trabalho da 1b).

_Onde isso pesa aqui: a Q4 (acréscimo do vendedor como BV) foi reescrita; a Q1 e a Q9 ganharam uma
frase; o desenho do grupo, as dependências (seção 9), o verify e o tamanho foram ajustados — seção
11, "Respostas do dono aplicadas — 06/10/2026". Na conferência do mesmo dia: a Q4 passou a
recomendar a E (o BV definido na calculadora, palavras da 3a-Q1), a Q9 ganhou a opção D (o aviso
da 1c-Q3) e nasceu a Q10 (comissão já paga na troca de tipo, pela 1b-Q3) — seção 11, "Conferência
das respostas de 06/10/2026"._

Segunda rodada de 06/10/2026 (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Segunda rodada de
06/10/2026"; de novo nenhuma dúvida daqui foi respondida):

> - **D16 e a exceção da 1b-Q3** — o pago a menos de comissão no passado também fica quieto
>   ("como é pouco valor, podemos deixar esse passado quieto e pensar em como será daqui pra
>   frente" — 1b-Q7). O que acontece daqui para frente quando a venda muda depois de a comissão
>   paga é pergunta nova da 1b.
> - **D31 — o cancelado deixa de aparecer, em vez de aparecer sinalizado.** "Ver esses eventos
>   cancelados deve ser uma função apenas de uma parte específica do sistema, para filtrar
>   cancelados e ver o que houve. Não deve ser algo que fica poluindo o calendário e outras
>   coisas" (1c-Q4); e "um evento cancelado não deve ficar aparecendo no sistema poluindo as
>   escolhas" (1c-Q2). […]
> - **Cancelamento (1b)** — cancelar só o 1º dia passa a venda para o próximo dia que fica (1b-Q5 =
>   B); a multa ao elenco é informada artista por artista pelo Superadmin, sem prazo fixo, e não
>   diminui comissão nem BV (1b-Q8, Q9 e Q10 = A); em todo cancelamento os artistas escalados
>   recebem o e-mail, e a equipe de Ensaio o sino quando havia ensaio (1b-Q11 = B).

E, da seção 7 da 1c: o evento cancelado recusa escalar ou convidar artista, gerar link de avaliação
e pedido de figurino novo (1c-Q5 = B). Da 3b: a proposta de vários dias da calculadora comum lista
os dias e mostra um total por opção de duração, sem preço por dia (3b-Q4 = A).

_Onde isso pesa aqui: a Q9 (o aviso do ensaio cancelado pela troca de tipo) ganhou a opção E e a
D foi reescrita; a Q10 (comissão já paga na troca de tipo) perdeu a base da 1b-Q3 e foi reescrita;
a Q1 e a Q7 ganharam uma frase; o histórico EducaManto e o prefill deixam de listar o dia
cancelado; o cenário 34 do verify ganhou o corte do 1º dia; a proposta EducaManto não muda
(premissa 30) — seção 11, "Respostas do dono aplicadas — 06/10/2026 (segunda rodada)"._

Sexta rodada de 13/10/2026 (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Sexta rodada de 13/10/2026"):
as nove dúvidas daqui que estavam abertas foram respondidas (seção 7, Q1 a Q9), e uma do plano 1e
decide a comissão do vendedor no EducaManto:

> - **1e-Q7 = B** — "O EducaManto funciona um pouco diferente. O vendedor, por padrão, não tem
>   comissão. A comissão dele é só o que ele coloca a mais na hora da venda, na calculadora —
>   aquele valor a mais. Se é vendido com zero de comissão ali, ele vai receber zero, e aí só quem
>   vai receber é o [responsável EducaManto], que sempre recebe esses 5% do lucro. Mas isso a gente
>   falou que vai decidir em breve ainda."

_Onde isso pesa aqui: o desenho inteiro da seção 4 foi refeito pelas respostas — a criação de
todos os dias juntos (Q1), a saída do vínculo posterior (Q2), o teto com transporte (Q3), a linha
da comissão do vendedor (Q4 com a 1e-Q7), a trava do Superadmin (Q5), as presenças (Q6), o ensaio
em todo evento e o ensaio de mais de um evento (Q7), o sino da troca pelo Google (Q8) e os ensaios
que ficam (Q9); seis perguntas novas (Q11–Q16) — seção 11, "Respostas do dono aplicadas — 13/10/2026
(sexta rodada)"._

Sétima rodada de 13/10/2026 (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Sétima rodada de
13/10/2026"): as sete dúvidas abertas daqui foram respondidas (seção 7, Q11 a Q17), e a 1e-Q9 decide
a comissão do vendedor depois de paga:

> - **Comissão do vendedor no EducaManto** — acompanha a venda na mesma proporção enquanto não foi
>   paga (2b-Q12); depois de paga não muda mais, até o repensar (1e-Q9 = A, contra a recomendada);
>   sai da base dos 5% do responsável (2b-Q11).
> - **Fornecedor dos técnicos** — entra no evento como **vaga paga**, "como se fosse uma pessoa
>   escalada", igual ao SHOW; o cachê baixa o lucro dos 5%. As presenças continuam sem valor. Gasto
>   Extra **não** entra na conta dos 5% (2b-Q13, corrige a leitura da 2b-Q6).
> - **Ensaio compartilhado** — vale entre quaisquer eventos que pedem ensaio, SHOW e EducaManto
>   misturados (2b-Q15); cancelar um evento só desliga o ensaio dele, que cai com o último (2b-Q14);
>   o ensaio de um dia do musical vale para todos os dias do grupo (2b-Q16). Trocar o tipo de um SHOW
>   deixa de apagar ensaio que serve a outro evento.
> - **Presenças do musical** — cobradas do Casting (2b-Q17).

_Onde isso pesa aqui: a vaga paga do fornecedor voltou à tabela de vagas e a leitura "Gasto Extra /
fora das vagas" saiu do plano inteiro (seção 2.7 confere o técnico do SHOW no código); a Peça 3
passou a valer para todo evento, com a saída de SHOW da 239 e o cancelamento da 1b ajustados (e
quem constrói o quê); a linha do vendedor acompanha a venda e fica no pago; três perguntas novas
(Q18–Q20) — seção 11, "Respostas do dono aplicadas — 13/10/2026 (sétima rodada)"._

Oitava rodada de 13/10/2026 (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Oitava rodada de
13/10/2026"): as três dúvidas abertas daqui foram respondidas (seção 7, Q18 a Q20):

> - **Teto da vaga paga do fornecedor dos técnicos** — "isso mesmo": o som e iluminação do caso da
>   página, por dia, mais o transporte de cada técnico quando fora de SP (2b-Q18 = A).
> - **Ensaio no grupo de vários dias** — "Depende. Se tem apenas um ensaio para os 5 dias,
>   significa que é apenas 1. Agora se vários forem marcados e associados, significa que são
>   diferentes ensaios." (2b-Q19, regra nova; lida para o SHOW de vários dias e para o musical.)
> - **Vagas de som na correção SHOW → EducaManto** — "Fica, mas se precisa excluo manualmente."
>   (2b-Q20 = A.)

_Onde isso pesa aqui: a Q18 e a Q20 eram o desenho (saíram as variantes); a Q19 tirou a leitura do
grupo do "só musical" e do "todo ensaio vale para todos os dias": vale para todo grupo de vários
dias, com o "Vale para" (todos os dias / só estes dias) e a regra de cancelar um dia (seção 4, Peça
3; seção 2.8 e 3, K conferem o código e o espelho); uma pergunta nova (Q21) — seção 11, "Respostas
do dono aplicadas — 13/10/2026 (oitava rodada)"._

Nona rodada de 14/10/2026 (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Nona rodada de 14/10/2026"): a
dúvida aberta daqui foi respondida (seção 7, Q21):

> - **Marcar um ensaio no grupo de vários dias** — C: o primeiro ensaio do grupo vale para todos os
>   dias sem pergunta; ao marcar outro num grupo que já tem ensaio, a tela pergunta "Vale para:
>   todos os dias do grupo / só estes dias" e mostra o que muda; sem escolher, não salva; a escolha
>   se muda depois, na tela do ensaio (2b-Q21 = C, a recomendada).

_Onde isso pesa aqui: era o desenho da Peça 3 desde a oitava rodada; saíram as variantes "com a
Q21 = A / B" e as marcas de "aberta"; o tamanho não muda; o plano fica sem dúvida aberta — seção
11, "Respostas do dono aplicadas — 14/10/2026 (nona rodada)"._

## 2. O que existe hoje

Tudo aberto nesta base (`f6ad283`). As linhas do `PLANO_BACKLOG_SETEMBRO.md` para este item
(`event_ops.py:385`) continuam valendo — a 303 não deslocou `build_gc_title`.

### 2.1 Como o sistema sabe que um evento é EducaManto

- `event_type` é texto livre de 30 caracteres, sem lista de valores (`app/models.py:266`). No
  backend só existem as constantes `EVENT_TYPE_SHOW` (`app/constants.py:60`) e
  `EVENT_TYPE_VIRTUAL` (`:307`); **não há constante para EducaManto**.
- "Ser EducaManto" não lê o tipo: é `CalendarEvent.is_educamanto`, verdadeiro quando o **título**
  começa com `(EDU`, sem diferenciar caixa (`app/models.py:389-397`, prefixo em
  `app/constants.py:30-32`). A spec da 109 escreveu isso de propósito (FR-001: "nenhuma coluna
  nova — a classificação deriva do título", `specs/109-comissao-educamanto/spec.md:136-137`, e a
  frase citada em Key Entities, `:164-165`).
- Quem consome `is_educamanto` ou o prefixo: o beneficiário da comissão
  (`app/financeiro/comissoes_ops.py:643-653`), a conta da comissão — 5% sobre venda − BV − cachês,
  com `_group_cost` quando o evento é principal de grupo (`:669-678`), o ciclo — `payable_from` =
  dia do evento (`:845-846`), o recorte "só eventos EducaManto" do responsável sem papel
  comercial (`app/financeiro/vendas_ops.py:190-191`, `app/api/financeiro_read.py:91-97`) e o
  gêmeo Jinja (`app/financeiro/routes.py:1448`).
- `build_gc_title` (`app/calendar/event_ops.py:385-402`) troca o par de parênteses inicial do
  título pelo tipo escolhido e não avisa nada. É chamada na criação
  (`app/api/agenda_write.py:859`), na edição em bloco (`event_ops.py:930-933`), na edição do
  cabeçalho (`:1047-1050`) e ao desfazer uma troca (`:579`). Escolher `SHOW` num evento
  `(EDUCAMANTO) …` regrava o título como `(SHOW) …` e o evento **deixa de ser EducaManto** —
  fato 7 confirmado.
- A reação automática à troca de tipo só conhece o SHOW (`aplicar_troca_de_tipo`,
  `event_ops.py:505-538`: entra em SHOW cria as vagas de som e liga "precisa ensaio"; sai de
  SHOW apaga ensaio e vagas). Trocar de/para EducaManto não tem regra nenhuma.
- A edição em bloco sincroniza a comissão sempre (`event_ops.py:952-962`). A edição do
  **cabeçalho** não: `update_event_basics` nem recebe `sincronizar_comissao`
  (`event_ops.py:1008-1014`) e `api_update_event_basics` não o injeta
  (`app/api/agenda_write.py:1054-1099`). Depois de uma troca de tipo pelo cabeçalho a linha de
  comissão fica com o dono e a conta antigos até alguém abrir a Planilha ou Comissões
  (`_resync_pending_commissions`, `comissoes_ops.py:879-901`) — e esse reprocesso só percorre
  linhas `a_pagar` que **já existem**: evento comum sem linha que vira EducaManto não ganha a
  linha do responsável.
- O sync do Google lê o tipo do prefixo do título (`parse_event_type`,
  `app/calendar/routes.py:1897-1902`, usado em `:2220`) e o reimpõe quando o título mudou no
  Google (`:2283-2285`). É assim que nasceu o tipo `EDUCAMANTO`: alguém escreveu
  `(EDUCAMANTO) …` na Agenda. O sync não sincroniza comissão em nenhum ponto.
- Na tela (caminhos a partir de `frontend/apps/internal/src/`): o seletor de tipo do Novo evento
  e da edição em bloco tem quatro opções fixas — SHOW, CORP, R&I, VM
  (`components/EventFormBlocks/DadosEventoBlock.tsx:99-105`); o do cabeçalho tem as mesmas
  quatro e acrescenta o tipo atual quando ele é desconhecido
  (`components/EventDetail/ResumoSection.tsx:13-18, 83-86`). O selo do cabeçalho
  (`EventHeader.tsx:50-57, 370-373`) e o chip da agenda (`lib/eventCategory.ts:21-48, 60-62`)
  não conhecem `EDUCAMANTO`: caem no estilo neutro, com o texto cru.
- O `event_type` que a tela recebe **não é a coluna**: resumo da agenda e detalhe do evento
  devolvem o tipo lido do prefixo do título (`_event_type_serializado`,
  `app/api/agenda_read.py:52-67`, usado em `:85` e `:710`; só `VIRTUAL` vem da coluna). Evento
  `(EDUCAMANTO) …` com a coluna vazia aparece como EDUCAMANTO no selo e no seletor; evento com a
  coluna preenchida e título sem prefixo aparece sem tipo. (O `characters` do mesmo resumo também
  sai do título, `:89`, mas nenhum componente da agenda o exibe hoje.)
- A edição em bloco carrega `event_type: "EDUCAMANTO"` num `<select>` que não tem essa opção
  (`pages/EventEditPage.tsx:117` + `DadosEventoBlock.tsx:99-105`). O que vai no PATCH quando a
  pessoa salva sem tocar no campo depende do react-hook-form e **não foi conferido em tela**
  (só leitura nesta rodada); se for vazio, `build_gc_title` devolve o título como veio
  (`event_ops.py:399-400`) e o evento continua EducaManto pelo título, com tipo `NULL`.
- `[texto que mente]` O cartão "Comissão" da aba Comercial mostra embaixo do valor o nome de
  `kpi.seller` (`components/EventDetail/ComercialSection.tsx:121-128`), que é o **vendedor do
  evento** (`app/api/agenda_read.py:420`). Em evento EducaManto quem recebe é o responsável
  configurado: pelo código, no 1321 o cartão mostra R$ 2.165,00 sob o nome de quem vendeu, e a
  linha de comissão é do responsável (seção 3, B).

### 2.2 Como a escala (EventRole) nasce hoje

- **Criado na plataforma** (`_create_event_core`, `app/calendar/routes.py:3688-3793`): a linha
  nasce com `source="platform"` (`:3333`); "precisa ensaio" só é forçado para SHOW (`:3322`);
  cada personagem digitado vira `EventRole` de `role_type="character"`, com teto de cachê do
  orçamento da calculadora comum quando há (`_create_roles_from_input`, `:3398-3481`); as vagas
  de apoio do orçamento comum (Coordenador, Técnico de Som, Maquiador) nascem em
  `_create_extra_roles_from_orcamento` (`:3484-3534`); todo evento ganha um "Coordenador" e o
  SHOW ganha as duas vagas de som (`_apply_default_roles`, `:3537-3579`); se "precisa ensaio"
  ficou ligado, sai e-mail à equipe de Ensaio (`:3779-3780`); quem nasceu escalado é convidado
  (`:3786-3788`).
- As duas vagas de som do SHOW: "Técnico de Som" já com o talento 42 e "Técnico de Som
  (Presença)" vazia (`_ensure_sound_technician`, `routes.py:2042-2072`). A 303 só desconta essa
  vaga automática em evento SHOW (`app/calendar/sumico_ops.py:182-196`).
- **Importado do Google** (`sync_events`, `routes.py:2166-2389`): evento novo ganha Coordenador,
  e as vagas de som só se o tipo lido for SHOW (`:2254-2257`). Depois, para todo evento que
  **não** é `source="platform"` (`:2333-2335`), o elenco é reconciliado com o título: cada
  pedaço separado por `+` vira uma vaga de personagem (`:2343`, `:2377-2386`) e toda vaga de
  personagem cujo nome não está no título é **apagada, com e-mail de remoção** ao talento se
  houver (`:2355-2374`). Vaga `extra` nunca é tocada (`:2345`).
- Consequência para o EducaManto: título `(EDUCAMANTO) UMA AVENTURA ANIMAL - INTERMEDIARIO` →
  uma vaga de personagem com esse nome (é o Jundiaí). E qualquer vaga de **personagem** criada
  à mão num evento vindo do Google some no sync seguinte; só sobrevive a criada como **apoio**.
  A tela tem os dois botões separados: "+ Adicionar personagem", no painel Casting, manda
  `role_type: "character"`; "+ Adicionar pessoa", no painel Equipe de apoio, manda `"extra"`
  (`components/EventDetail/CastingSection.tsx:685-689, 696`); o endpoint assume `"character"`
  quando o campo não vem (`app/api/agenda_write.py:186`).
- A 303 já tem o precedente para esse caso: ao devolver ao Google um evento com vaga fora do
  título, troca a origem para `platform` "senão o sync seguinte apagaria a vaga com e-mail de
  remoção" (`sumico_ops.py:761-766`, conta em `_tem_vaga_fora_do_titulo`, `:743-754`).

### 2.3 Como o orçamento EducaManto descreve a equipe (235)

- Três tabelas próprias: `educamanto_musicals` (`app/models.py:1379-1466`),
  `educamanto_musical_items` (`:1469-1495`) e `educamanto_quotes` (`:1498-1516`). O orçamento
  EducaManto **não** mora em `orcamento_history`, e `calendar_events.orcamento_history_id` só
  aponta para a calculadora comum (`models.py:341`). Não existe ligação nenhuma entre
  `educamanto_quotes` e evento.
- A equipe está em dois lugares do musical: os **itens** — linhas de custo de nome livre, com
  quantidade e quatro custos unitários por cenário (1 sessão, 2 sessões, diária de 1, diária de
  2), sem nenhum campo que diga "isto é uma pessoa" (`models.py:1473-1483`;
  `pricing_ops.py:246-252`) — e os dois números digitados no cadastro, `num_personagens` e
  `num_producao` (`models.py:1396-1397`, `musical_ops.py:75-76`). O comentário do modelo
  registra a regra do dono: personagens = Cara Limpa + Bonecos (+ Papai Noel), produção = item
  "Produção", Cenógrafo e Maquiador fora das contagens (`models.py:1393-1395`). O código não
  confere um contra o outro.
- Os técnicos não são item: saem da matriz som × iluminação — sonoplasta sempre, técnico de som
  quando o som é da Manto, técnico de iluminação quando a iluminação é da Manto
  (`tecnicos_do_caso`, `app/educamanto/pricing_ops.py:177-184`). Não têm custo próprio: estão
  dentro do valor único do caso (R$ 750 a R$ 4.200 por dia de evento, `:263-271, 279-280`;
  `docs/regras-de-negocio/EspecificacoesEducamanto.md:3, 23-26, 36, 47-49, 68, 79-81, 98`).
- O ensemble é um número por orçamento, com cachê próprio por cenário no musical
  (`pricing_ops.py:253-262`). Nenhum dos 43 itens do espelho usa `ensemble_add`.
- O snapshot v2 congela, por página: `musical_id`, `musical_name`, `num_personagens`,
  `num_producao`, `num_ensaios`, `d1`, `d2`, `ensemble`, `responsabilidades`, `fora_sp`,
  `km_ida`, `acrescimo`, `contratacao_manto` e o `resultado` — cenário, `headcount`, `tecnicos`,
  transporte, valores sem/com nota e à vista (`app/educamanto/quote_ops.py:201-216, 248-263`).
  **Não congela a lista de itens**: "3 Cara Limpa + 6 Bonecos" só existe no cadastro vivo do
  musical; o snapshot guarda o total (9).
- Um orçamento tem várias **páginas** (`configs`), e elas são alternativas oferecidas à escola,
  não parcelas de uma venda (`quote_ops.py:233-263`; o orçamento 37 do espelho tem duas páginas
  do mesmo musical com responsabilidades diferentes). Cada página tem `d1` dias de 1 sessão e
  `d2` dias de 2 sessões — vários dias é caso previsto, não exceção (2 dos 5 orçamentos v2; o
  Jundiaí são três eventos).
- Quem usa: Comercial, Superadmin, Ensaio e Revendedor EducaManto calculam e veem o histórico
  inteiro (`app/api/educamanto_read.py:19-24, 52-83`); custos e margens dos itens só o
  Superadmin recebe (`:139-148`; `to_dict_basico`, `models.py:1458-1466`).
- O histórico EducaManto oferece Ver, Recalcular e Baixar PDF
  (`frontend/apps/internal/src/pages/EducaMantoHistoricoPage.tsx:263-276`). **Não há "Criar
  evento"**, que o histórico da calculadora comum tem (`pages/OrcamentoHistoricoPage.tsx:292`).

### 2.4 O que a 273 (orçamento → evento) faz, e se serve ao EducaManto

- `app/calendar/orcamento_evento_ops.py` é a fonte única de "o que o orçamento diz e como entra
  no evento" para a calculadora comum: `aplicar_equipe_do_orcamento` (`:159-249`) casa
  personagens por nome normalizado, marca maquiagem/cantor/teto, cria coordenadores até a
  quantidade vendida, Técnico de Som e Maquiador; **nunca apaga nem rebaixa**; devolve um
  relatório que vira frase no histórico do evento (`:252-270`, `:421-428`). O vínculo é 1:1
  entre eventos vivos (`:318-325`) e entra por `PATCH /api/events/<id>/orcamento`
  (`app/api/agenda_write.py:1229-1338`, RBAC `_can_manage_sale` + módulo de Orçamento).
- O Novo evento recebe `?orcamento_id=` (`pages/EventCreatePage.tsx:137-138`), preenche data,
  local, valores e elenco (`:201-226`) e manda `orcamento_history_id` (`:428`) — e
  `acrescimos: []` fixo (`:432`, fato 2, item 3a).
- **Não serve ao EducaManto como está**: toda função é tipada em `OrcamentoHistory` e lê
  `form_snapshot` por `_compute_performer_caches` (cachê por duração de 1 a 4 h); o snapshot
  EducaManto não tem `performers` nem duração, tem cenário por sessão e por dia; e a regra 1:1
  não combina com um orçamento de vários dias. **Serve como molde**: função pura que só cria o
  que falta, relatório, linha no histórico, idempotência, comissão injetada.

### 2.5 Ensaio, grupo e os quatro eventos que existem

- Só o SHOW liga "precisa ensaio" sozinho (`routes.py:3322`; no sync, `:2224-2227`). A fila da
  equipe de Ensaio lista evento futuro com "precisa ensaio" **ou** tipo SHOW
  (`app/api/dashboard_service.py:149-158`). Evento EducaManto não entra em nenhuma das duas, e
  todo musical tem no mínimo 2 ensaios (`musical_ops.py:13, 67-71`).
- Um ensaio só é ensaio para o sistema quando o título começa com `🟧 ENSAIO`
  (`routes.py:2221`, prefixo de criação em `event_ops.py:1570`). Os 1247/1248 chamam-se
  `🟧 - ENSAIO EDUCAMANTO`: ficaram com tipo vazio, ganharam Coordenador e uma vaga de personagem
  com o próprio título, e não podem ser vinculados — o endpoint exige `event_type == "ENSAIO"`
  (`app/api/agenda_write.py:2080-2082`).
- Vários dias = grupo comercial (053–055): os dias são eventos separados, a venda mora no principal
  e a comissão EducaManto soma os cachês dos satélites (`_group_cost`,
  `comissoes_ops.py:615-620`). O Jundiaí está assim: 1321 principal, 1322 e 1323 satélites.
- O "Transporte" do 1321 foi lançado como vaga de apoio com cachê de R$ 1.500 — e por ser cachê
  de vaga com talento entra no custo (`_event_cost`, `comissoes_ops.py:599-612`) e baixa a
  comissão do responsável. Gasto Extra do evento **não** entra nessa base (`:677-678`).

### 2.6 O que as respostas de 13/10 (sexta rodada) pediram conferir no código

Aberto em `0f30158` por `git show HEAD:`.

- **O teto do show comum já soma o transporte por pessoa (Q3).** `_compute_performer_caches`
  calcula o "adicional fora SP" por pessoa — `km_ida × 2 ÷ afsp_divisor`, divisor lido da
  configuração do orçamento na hora (`app/calendar/routes.py:2823-2829`) — e o soma ao cachê de
  cada papel antes de virar teto, com a parcela escrita na nota do teto como "fora-SP"
  (`:2906-2909`, `:2916`; coordenador em `:2948`). É a conta que a 236/239 grava em `cache_cap`
  e `cache_cap_note`. O orçamento EducaManto usa **a mesma parcela**: o adicional da viagem é
  `pessoas × km_total ÷ afsp_divisor`, com `km_total = km_ida × 2`
  (`app/educamanto/pricing_ops.py:200-219`, `:209`), sobre o headcount do evento, técnicos
  inclusos (`:192-198`, chamado em `:420`). Por pessoa e por dia de evento dá o mesmo número do
  show comum. O snapshot da página guarda `fora_sp`, `km_ida` e o `transporte` calculado, não a
  parcela por pessoa — ela se refaz com o divisor do dia, como o show comum faz.
  _(A 273 aplica o fora de SP e o km do orçamento no evento; a "parcela de um veículo" do carrinho
  da 239, `casting_ops.py:118-127`, é outra coisa: é de quem leva o carro, por cima do teto.)_
- **A vaga "presença" existe, mas só com um nome (Q6).** Não há tipo nem coluna de vaga de
  presença: é a vaga de apoio chamada exatamente "Técnico de Som (Presença)"
  (`PRESENCE_CHARACTER`, `routes.py:80`), reconhecida por `e_vaga_de_presenca`
  (`app/calendar/casting_ops.py:39-57`, feature 239, decisões 9 e 10). Essa vaga nunca guarda
  cachê nem transporte (`:129-139`), não entra na Planilha (`:145-149`), não convida e não manda
  e-mail de remoção (`:150-161`, `:166-170`), e fica fora de todo custo — `_event_cost`
  (`comissoes_ops.py:599-612`), a aba Comercial (`agenda_read.py:376`), o financeiro
  (`financeiro_read.py:325`). No SHOW ela anda em par com a vaga paga: "Técnico de Som" já com o
  técnico padrão (`SOUND_TECH_TALENT_ID`, `routes.py:72`), que é quem recebe — o fornecedor — e
  a de Presença, que é quem vai e cujos documentos o elenco exportado mostra
  (`_ensure_sound_technician`, `routes.py:2042-2072`). Outros lugares comparam o **nome** em vez
  de chamar o teste: as tarefas do Casting (`not_presence`, `app/api/dashboard_service.py:31`), a
  tarefa "preencher a Presença" da equipe de Ensaio, só em SHOW (`:184-196`), o painel de
  presença do evento (`agenda_read.py:799-804`) e `assign_tech_presence` (`event_ops.py:1739-1742`).
- **O ensaio é filho de um pai só (Q7).** `calendar_events.parent_event_id` (`models.py:315`),
  com a relação `ensaios` em **cascata de exclusão** (`:368-374`, `cascade="all, delete-orphan"`):
  apagar o evento pai apaga do banco os ensaios dele (não do Google — `_delete_event`,
  `routes.py:309-345`, limpa as tabelas de cada ensaio antes, `:332-333`). Leem o ensaio pelo pai:
  a tela do evento (`agenda_read.py:789-798`) e a do ensaio (`ensaio_pai`, `:782-785`); a fila da
  equipe de Ensaio, que separa "sem ensaio" e "com ensaio" por `e.ensaios`
  (`dashboard_service.py:149-164`) e acha órfão quem não tem pai (`:166-178`); o portal do artista,
  "Antes do evento", que busca os ensaios de todos os eventos da escala por `parent_event_id`
  (`app/talent_portal/portal_ops.py:183-242`, feature 302); a saída de SHOW, que apaga os ensaios
  do evento (`event_ops.py:458-464`); e o vínculo de ensaio órfão, que só troca o pai
  (`POST /api/ensaios/<id>/vincular`, `app/api/agenda_write.py:2074-2097`, gate `_can_ensaio` =
  Ensaio, Casting, Superadmin, `:1971-1975`). O sync não toca o pai (`routes.py:2288`). Um evento
  já pode ter **vários** ensaios (a relação é lista); um ensaio para **dois** eventos não tem onde
  morar.
- **Uma linha de comissão por evento (Q4 com a 1e-Q7).** `_comissao_existente` devolve **a**
  linha viva do evento — a mais recente fora as canceladas (`comissoes_ops.py:776-801`) — e
  `_sync_commission_payment` cria ou regrava essa linha com um beneficiário só
  (`:804-876`, `_commission_beneficiary`, `:643-653`). `commission_payments` não tem campo que
  diga "esta é outra parte da comissão do mesmo evento" (`models.py:946-986`): uma segunda linha
  por evento seria pega por `_comissao_existente` no lugar da primeira. O acréscimo do vendedor
  da calculadora EducaManto é somado ao líquido **antes** da nota, capado pelo valor da página sem
  transporte (`pricing_ops.py:428-433`); está dentro do valor de venda da página, e hoje dentro da
  base dos 5% do responsável (venda − BV − cachês, `comissoes_ops.py:669-678`).

### 2.7 O que as respostas de 13/10 (sétima rodada) pediram conferir no código

Aberto em `0f30158` por `git show HEAD:`.

- **Como o técnico do SHOW é pago hoje (Q13 = C, "como já funciona nos shows").** É uma vaga de
  **apoio** chamada "Técnico de Som" (`SOUND_TECH_CHARACTER`, `app/calendar/routes.py:76`, "a vaga
  do PIX do som"), **uma por evento**, ao lado da presença. Nasce de dois jeitos: (a) SHOW sem
  orçamento — `_ensure_sound_technician` (`:2042-2072`) a cria já com o talento padrão
  (`SOUND_TECH_TALENT_ID`, `:72`), **sem teto**, e a docstring diz "Casting define o cache/valor"
  (`:2045`); (b) SHOW criado de orçamento — `_create_extra_roles_from_orcamento` (`:3484-3534`) a
  cria antes, **com o teto e a nota da tabela do técnico** (`_compute_performer_caches`,
  `:2981-3009`: "apenas regra do >500km afeta o técnico, não os adicionais por pessoa"), e o
  `_ensure_sound_technician` acha a vaga pelo nome e **não** a pré-escala (`:2049-2060`). Em
  nenhum dos dois ela é convidada: o convite da criação só alcança `assigned_now`
  (`convidar_recem_escalados`, `:3786-3788`), e a vaga do técnico não passa por ele. O cachê é
  lançado pelo Casting em `assign_role`, com o teto para quem não é Superadmin
  (`app/calendar/casting_ops.py:114-127`), e vai à Planilha como `nao_pago` (`:148-149`). Entra no
  custo do evento (`_event_cost`, `app/financeiro/comissoes_ops.py:599-612`: toda vaga com talento,
  menos a presença) e, no ramo EducaManto, baixa a base dos 5% (`:669-678`); Gasto Extra **não**
  entra nessa base (a conta só lê venda, BV e `_event_cost`, `:676-678`) — é a regra geral que o dono
  confirmou. A 303 só desconta a vaga automática do técnico em evento **SHOW** (`preso_ao_evento`,
  `app/calendar/sumico_ops.py:188-195`; o comentário diz que fora do SHOW "o técnico 42 é escalação
  feita pela equipe"). Números do espelho na seção 3, J.
- **O custo dos técnicos no orçamento EducaManto.** Não há custo por técnico: uma linha "Som/
  Iluminação" por dia, pelo caso da página (`app/educamanto/pricing_ops.py:263-271`; "Técnicos NÃO
  têm custo próprio — já estão dentro do valor do caso", `:279-280`), com os valores das
  Configurações de Preços (`app/orcamento/settings.py:77-82`: R$ 4.200 som e luz, três técnicos;
  R$ 2.900 só som ou só luz, dois; R$ 750 nenhum, só o sonoplasta — o espelho não tem a chave
  gravada e usa esses). Os técnicos contam como pessoa no adicional de transporte da viagem
  (`headcount_evento`, `:192-198`; `:209`). O snapshot da página não congela esse valor — como os
  custos dos itens, ele é lido das Configurações do dia.
- **Que evento pode ter ensaio hoje (Q15 = B).** Qualquer um que não seja ENSAIO: marcar ensaio
  recusa só ENSAIO (`app/api/agenda_write.py:1995-1996`), e o vínculo de ensaio órfão recusa só
  ENSAIO e o próprio ensaio (`:2090-2093`). É por isso que o grupo corporativo de 26/06 (seção 3,
  I) tem ensaios. O título do ensaio é o prefixo mais o título do evento no momento da criação
  (`create_ensaio`, `app/calendar/event_ops.py:1625-1661`, título em `:1645`), uma entrada só na
  Agenda. A saída de SHOW da 239 percorre `event.ensaios` — só os ensaios de que o evento é o pai —
  e apaga cada um, no Google também (`_sair_de_show`, `event_ops.py:458-464`, por `delete_ensaio`,
  `:1698-1718`).

### 2.8 O que a resposta de 13/10 (oitava rodada) pediu conferir no código

Aberto em `0f30158` por `git show HEAD:`.

- **Todo musical tem no mínimo dois ensaios (Q19, Q21).** O cadastro do musical recusa menos de
  dois (`MIN_ENSAIOS = 2`, `app/educamanto/musical_ops.py:13`; validação em `:67-71`). Então, no
  musical, "vários ensaios no grupo" é o caso **normal**, não a exceção — e a regra "vários marcados
  e associados, cada um os seus" decide se os dois ensaios de um musical valem para todos os dias.
  É o que fez da Q21 uma pergunta _(nona rodada: C — ao marcar o segundo, a equipe escolhe
  "todos os dias" e os dois valem para todos)_.
- **O sistema só sabe em que evento o ensaio foi marcado.** Marcar ensaio grava o ensaio como filho
  do evento da tela (`POST /api/events/<id>/ensaios`, `app/api/agenda_write.py:1978-2016`, e
  `create_ensaio`, `app/calendar/event_ops.py:1625-1661`); o formulário pede data, horário,
  descrição e local, nada mais (`CreateEnsaioInput`, `frontend/apps/internal/src/lib/eventDetail.ts:105-112`).
  Não há "para quais dias" em lugar nenhum: associar a dias é gesto novo.
- **A fila e o portal leem o ensaio pelo pai.** A fila separa "sem ensaio" de "com ensaio" por
  `e.ensaios` de cada evento (`app/api/dashboard_service.py:162-164`), ensaio passado inclusive; o
  portal busca os filhos dos eventos da escala só com ensaio **futuro**
  (`app/talent_portal/portal_ops.py:197`, filtro em `:221-224`). Hoje, num grupo de vários dias,
  o ensaio marcado no 1º dia não tira os outros dias da fila nem aparece no portal de quem está só
  neles.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho vai até 30/09 21:55 (último evento criado). Repetir em produção, só leitura, antes do
specify — sobretudo o bloco A, porque o dono vai mexer no Jundiaí à mão.

**A. Eventos EducaManto** — 4, todos importados do Google, nenhum com orçamento ligado.

```sql
SELECT id, event_type, source, title, start_at::date, sale_value, seller_id,
       group_leader_id, orcamento_history_id
FROM calendar_events
WHERE title ILIKE '(EDU%' OR upper(coalesce(event_type,'')) LIKE 'EDU%'
ORDER BY start_at;
```

| id | data | origem | venda | grupo | vagas hoje |
|---|---|---|---|---|---|
| 1321 | 03/10 | Google | R$ 44.800,00 | principal | Coordenador (vazia) · 1 personagem com o nome do musical (vazia) · "Transporte" de apoio, com talento e cachê de R$ 1.500 |
| 354 | 07/10 | Google | R$ 12.000,00 (sem vendedor) | — | Coordenador + 9 personagens **pelo nome** (o título lista os nove), todos vazios |
| 1322 | 10/10 | Google | — | satélite do 1321 | Coordenador + 1 personagem com o nome do musical |
| 1323 | 12/10 | Google | — | satélite do 1321 | idem |

Nenhum tem "precisa ensaio", técnico, nem ensaio vinculado. Título × tipo: 4 pelo título, 4 pelo
tipo, **0 divergentes** (`count(*) FILTER (WHERE (title ILIKE '(EDU%') <>
(upper(coalesce(event_type,'')) LIKE 'EDU%'))`).

```sql
SELECT event_id, role_type, character_name, talent_id IS NOT NULL, cache_value, invite_status
FROM event_roles WHERE event_id IN (354,1321,1322,1323) ORDER BY event_id, id;
```

**B. Comissão EducaManto** — 2 linhas `a_pagar`, as duas do responsável configurado
(`site_settings.educamanto_seller_id`; taxa `NULL` = 5%): R$ 2.165,00 no 1321 — 5% × (44.800 −
1.500 do "Transporte"), `payable_from` 03/10 — e R$ 600,00 no 354 — 5% × 12.000, `payable_from`
07/10. Quando os cachês do 1321–1323 forem lançados, a linha do 1321 cai sozinha no próximo
reprocesso (enquanto estiver `a_pagar`).

```sql
SELECT id, event_id, seller_id, sale_date, payable_from, amount, status
FROM commission_payments WHERE event_id IN (354,1321,1322,1323);
```

**C. Tipos gravados** — R&I 267 · SHOW 119 · ENSAIO 109 · CORP 30 · VM 10 · vazio 9 ·
EDUCAMANTO 4 · GRAVAÇÃO 3 · RI 1 · VT 1 (`SELECT event_type, count(*) FROM calendar_events
GROUP BY 1`). Dos eventos futuros que não são ensaio nem virtual, 82 nasceram na plataforma e 14
no Google (`… WHERE start_at >= '2026-10-01' AND cancelled_at IS NULL GROUP BY source`): a equipe
já cria pela plataforma; o EducaManto vem do Google porque a plataforma não oferece o tipo.

**D. Trocas de tipo registradas** — zero (`SELECT count(*) FROM event_logs WHERE message LIKE
'Tipo do evento:%'`). O log só existe para trocas que envolvem SHOW; troca de/para EducaManto
não deixa rastro hoje, então o zero não prova que o fato 7 nunca aconteceu.

**E. Musicais e itens** — 7 musicais, 43 itens.

```sql
SELECT name, count(*) AS musicais, sum(qty) AS vagas
FROM educamanto_musical_items GROUP BY name ORDER BY 2 DESC, 1;
```

| item | em quantos musicais | soma das quantidades | é gente? |
|---|---|---|---|
| Bonecos | 7 | 35 | sim (D19) |
| Cara Limpa | 7 | 14 | sim (D19) |
| Produção | 7 | 13 | sim (D19) |
| Foto e vídeo | 7 | 7 | custo zero em todos |
| Gráfica | 7 | 7 | não |
| Cenógrafo | 5 | 5 | custo zero em todos |
| Maquiador | 2 | 3 | sim, com custo (R$ 300–350) |
| Papai Noel | 1 | 1 | sim, com custo (R$ 600–900) |

Custos unitários do "Uma Aventura Animal" (1 sessão · 2 sessões · diária de 1 · diária de 2):
Cara Limpa 400 · 650 · 350 · 600; Bonecos e Produção 350 · 600 · 300 · 550; ensemble 350 · 600 ·
300 · 550 (`SELECT name, qty, cost_1s, cost_2s, cost_1s_days, cost_2s_days FROM
educamanto_musical_items WHERE musical_id = 1`). `num_personagens` × itens bate nos 7 (ex.: 9 =
3 + 6; "Natal com Papai Noel" 7 = 2 + 4 + 1).

**F. Orçamentos EducaManto** — 39 no total (24/06 a 16/09); só **5** no formato atual (v2, desde
o deploy da 235 em 17/08), com 6 páginas; 1 deles com duas páginas alternativas; 2 com dois dias;
nenhum com ensemble nem com contratação Manto embutida. Quem gerou os 39: o responsável
EducaManto (papel **Ensaio**, sem Comercial) 15, um Comercial 13, um Superadmin 9, outro
Comercial 1, um Revendedor 1.

```sql
SELECT q.id, c->>'musical_name', (c->>'d1')::int, (c->>'d2')::int, (c->>'ensemble')::int,
       c->'resultado'->>'tecnicos'
FROM educamanto_quotes q, jsonb_array_elements(q.snapshot::jsonb->'configs') c
WHERE q.snapshot LIKE '%"version": 2%' ORDER BY q.id;
```

O orçamento 39 (16/09, "Uma Aventura Animal", 2 dias × 1 sessão, tudo por conta da Manto, com
nota R$ 44.700, data 03/10) é o candidato a ser o do Jundiaí (venda de R$ 44.800 no 1321) —
**conferir com o dono**, o sistema não liga um ao outro.

**G. Fichas de figurino** — 634, nenhuma com os nomes dos nove personagens do 354 (`SELECT
count(*) FROM figurino_sheets WHERE upper(character_name) IN ('BETO','GIFA',…)` = 0): hoje o
figurino do musical não tem ficha.

**H. Ensaios soltos** — 2 (1247 e 1248, 28 e 29/09), título `🟧 - ENSAIO EDUCAMANTO`, tipo vazio,
sem vínculo (`SELECT id, event_type, parent_event_id FROM calendar_events WHERE title ILIKE
'%ENSAIO%' AND title NOT LIKE '🟧 ENSAIO%'`).

**I. Ensaios e pais** _(13/10, sexta rodada — Q7)_ — 109 eventos ENSAIO, 42 sem pai (órfãos,
inclusive os dois do H); dos 66 eventos com ensaio vivo ligado, 65 têm um e 1 tem dois (`SELECT n,
count(*) FROM (SELECT parent_event_id, count(*) n FROM calendar_events WHERE event_type =
'ENSAIO' AND parent_event_id IS NOT NULL AND cancelled_at IS NULL GROUP BY 1) s GROUP BY n`). **O
"um ensaio para vários eventos" já acontece, por cópia**: em 26/06, 17h, há **seis** eventos
ENSAIO no mesmo horário, um para cada satélite de um mesmo grupo corporativo do dia seguinte
(ids 370–375, pais 324–328 e 330, todos satélites do 319, tipo CORP, sem "precisa ensaio") —
seis entradas na Agenda para uma sessão só (`… GROUP BY start_at HAVING count(DISTINCT
parent_event_id) > 1`). Nenhum EducaManto tem ensaio ligado (bloco A).

**J. A vaga paga do técnico do SHOW** _(13/10, sétima rodada — Q13 = C)_ — 77 vagas de apoio
"Técnico de Som" em eventos vivos (76 SHOW, 1 CORP): 69 com o talento padrão (59 sem teto, 10 com
o teto do orçamento), 8 vazias com teto (as de SHOW criado de orçamento, seção 2.7); 51 com cachê
lançado — de R$ 750 a R$ 1.800, média de ~R$ 900 com o talento padrão. Nenhum EducaManto tem a vaga
(bloco A). Nenhum grupo de vários dias de SHOW existe hoje (os grupos vivos são 1 CORP, 1
EducaManto e 5 R&I) — o SHOW de vários dias nasce com a 3b (Q19).

```sql
SELECT (r.talent_id = 42) AS padrao, r.cache_cap IS NOT NULL AS com_teto,
       r.cache_value IS NOT NULL AS com_cache, count(*), min(r.cache_value), max(r.cache_value)
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
WHERE r.character_name = 'Técnico de Som' AND r.role_type = 'extra' AND e.cancelled_at IS NULL
GROUP BY 1, 2, 3;
SELECT p.event_type, count(DISTINCT p.id), count(s.id)
FROM calendar_events p JOIN calendar_events s ON s.group_leader_id = p.id
WHERE p.cancelled_at IS NULL AND s.cancelled_at IS NULL GROUP BY 1;
```

**K. Grupos e ensaios** _(13/10, oitava rodada — Q19)_ — 7 grupos vivos. **Vários dias** (eventos
em mais de uma data, premissa 42): 4 — três de R&I (um de 4 dias, 18 a 21/06; dois de 2 dias, 20 e
21/06) e o EducaManto 1321–1323 —, **nenhum com ensaio**. **Mesmo dia**: 3 — dois de R&I sem
ensaio e o corporativo de 27/06 (principal 319 e 13 satélites, 14 eventos numa data), com **8**
ensaios vivos, cada um marcado num satélite (um deles com dois) — o caso de palcos no mesmo dia,
que segue a regra de hoje. Nenhum grupo de vários dias com mais de um ensaio: o passo de subida
da premissa 43 não teria o que gravar no espelho.

```sql
SELECT g.lider, g.tipo, count(*) AS eventos, count(DISTINCT g.dia) AS datas,
       (SELECT count(*) FROM calendar_events en
         WHERE en.event_type = 'ENSAIO' AND en.cancelled_at IS NULL
           AND en.parent_event_id IN (SELECT id FROM calendar_events x
                                      WHERE x.id = g.lider OR x.group_leader_id = g.lider)) AS ensaios
FROM (SELECT coalesce(e.group_leader_id, e.id) AS lider,
             (SELECT event_type FROM calendar_events p
               WHERE p.id = coalesce(e.group_leader_id, e.id)) AS tipo,
             e.start_at::date AS dia
      FROM calendar_events e
      WHERE e.cancelled_at IS NULL
        AND (e.group_leader_id IS NOT NULL OR EXISTS (SELECT 1 FROM calendar_events s
             WHERE s.group_leader_id = e.id AND s.cancelled_at IS NULL))) g
GROUP BY g.lider, g.tipo ORDER BY g.lider;
```

**Recontar em produção**: A e B (o dono cria as vagas do Jundiaí à mão — conferir se foram
criadas como apoio ou como personagem, ver 2.2), F (orçamentos gerados depois de 16/09), I, J e,
_oitava rodada_, K — de novo **no dia do specify** e na véspera do deploy (os grupos de SHOW da
noite 6 com mais de um ensaio são os que o passo da premissa 43 grava).

## 4. Desenho proposto

Três peças: **o tipo** (o que sobrou da D7), **a equipe do musical** (D19) — as duas sobem
juntas — e, _(13/10, sexta rodada)_ **o ensaio de mais de um evento** (a regra nova da Q7), que
pode subir junto ou logo depois (seção 10). O desenho abaixo segue as respostas do dono (Q1 a Q17,
todas respondidas — _13/10, sétima rodada_: Q11 a Q17 e a 1e-Q9) e ~~, nas três perguntas que a
sétima rodada abriu (Q18 a Q20), a recomendada~~ _(13/10, oitava rodada)_ as três que a sétima
abriu — Q18 = A, Q19 com regra nova, Q20 = A — ~~; na única aberta, a **Q21** (se marcar um
ensaio num dia do grupo já o associa àquele dia), a recomendada C; onde ela muda o desenho, está
dito~~ _(14/10, nona rodada)_ e a **Q21 = C**, respondida (o primeiro ensaio do grupo vale para
todos sem pergunta; a partir do segundo, a tela de marcar pergunta "Vale para" e não salva sem a
escolha). Todas as dúvidas do plano estão respondidas.
_(Sétima rodada: com a Q15 = B a Peça 3 deixou de ser só do EducaManto — o ensaio compartilhado
vale entre quaisquer eventos, e muda a saída de SHOW da 239; com a Q13 = C o fornecedor dos
técnicos voltou a ter a vaga paga do SHOW.)_

### Backend

**Peça 1 — o tipo EducaManto**

- `EVENT_TYPE_EDUCAMANTO = "EDUCAMANTO"` em `app/constants.py`, ao lado de `EVENT_TYPE_SHOW`
  (`:60`). É o valor que os 4 eventos já têm, e `build_gc_title` (`event_ops.py:385-402`) produz
  com ele o prefixo `(EDUCAMANTO)`, que o `(EDU` da 109 cobre. Nenhuma mudança em
  `is_educamanto` (`models.py:389-397`): a comissão continua lendo o título.
- Um helper puro `tipo_e_educamanto(event_type)` (maiúsculas, começa com `EDU`) para as regras
  de tipo abaixo — o tipo `EDU` escrito à mão no Google vale igual.
- **Fato 7**: `update_event_basics` passa a receber `sincronizar_comissao` (mesmo contrato de
  `update_event_core`, `event_ops.py:952-962`) e `api_update_event_basics` o injeta
  (`agenda_write.py:1096-1099`). Nos dois caminhos de edição, quando "ser EducaManto" muda entre
  o título antigo e o novo: (a) a comissão é sincronizada na hora, (b) entra uma linha no
  histórico do evento ("Tipo do evento: EDUCAMANTO → SHOW. A comissão passa de <responsável>,
  R$ …, para <vendedor>, R$ …" — e o inverso), (c) a mesma frase volta em `warnings`.
  _(13/10, sexta rodada — Q5 = B.)_ **Só o Superadmin troca de/para EducaManto**, em qualquer
  evento (a Leitura não restringe a "evento com venda"; o dono: "a troca, para EducaManto ou de
  EducaManto, só deve ser feita por um admin"). A trava é do **servidor**, nos dois caminhos de
  edição: quando "ser EducaManto" muda entre o título antigo e o novo e quem salva não é
  Superadmin (papel real, não o "ver como"), 403 com o motivo — "Só o Superadmin troca o tipo de
  ou para EducaManto: a troca muda quem recebe a comissão" —, antes de gravar e antes do Google;
  o resto do PATCH também não é gravado (a resposta diz o que fazer). Um bundle antigo em cache,
  que ainda oferece o tipo à Comercial, recebe o 403 em vez de trocar. Na tela o campo aparece
  travado à Comercial, com o mesmo motivo, quando o evento é EducaManto; e a opção EDUCAMANTO não
  aparece para ela na edição de um evento de outro tipo. O Superadmin vê, **antes** de salvar,
  quem deixa de receber e quem passa a receber, e confirma (a parte do aviso e da confirmação da
  Leitura); os valores chegam no aviso depois de salvar e ficam no histórico. **Criar** um evento
  já EducaManto no Novo evento continua com Comercial e Superadmin (D7): a trava é da troca, em
  evento que existe.
- **Três bordas do fato 7 que o código impõe** (acrescentado na conferência de código, 02/10):
  - _Google recusou o título novo._ As duas edições comitam e só depois empurram o cabeçalho ao
    Google (`_sincronizar_e_trocar_tipo`, `event_ops.py:599-672`). Só a troca que envolve SHOW é
    desfeita quando o push falha (`:653-665`); EDUCAMANTO → CORP com o Google fora do ar fica
    gravada no sistema com o título antigo na Agenda, e o sync seguinte (que relê a janela
    inteira) repõe título e tipo antigos (`routes.py:2273, 2283-2285`) **sem** sincronizar
    comissão: a linha ficaria com o vendedor num evento que voltou a ser EducaManto. Saída
    técnica proposta (premissa, a confirmar no plan): a troca de/para EducaManto entra em
    `troca_com_automacao` (`:653`) e é desfeita com `EventTypeChangeBlocked` quando o Google
    recusa, como a do SHOW.
  - _Ordem na edição em bloco._ `update_event_core` sincroniza a comissão (`:952-962`) e comita
    (`:971`) **antes** do push ao Google (`:990`). Numa troca desfeita (hoje: EDUCAMANTO ⇄ SHOW
    com o Google fora), título e tipo voltam (`_desfazer_troca_de_tipo`, `:561-596`) e a linha
    `a_pagar` fica com o beneficiário da troca que não aconteceu. A comissão tem de ser
    sincronizada **depois** de `_sincronizar_e_trocar_tipo` — ou de novo dentro do desfazer —,
    nos dois caminhos.
  - _Terceira porta: o título editado no Google._ Tirar ou trocar o prefixo `(EDUCAMANTO)` na
    Agenda muda título e tipo no sync (`routes.py:2273-2285`, inclusive em evento
    `source="platform"`), sem histórico, sem aviso e sem comissão. O conserto do fato 7 cobre as
    duas edições da plataforma; por essa porta a linha só se acerta no reprocesso de
    `_resync_pending_commissions` — e, sem linha `a_pagar` anterior, não se acerta. _(Revisão
    de negócio, 02/10: deixar essa porta como está era regra de dinheiro decidida em silêncio —
    virou a **Q8**. Com Q8 = B, recomendada, o sync compara "ser EducaManto" entre o título
    guardado e o que veio do Google no ponto em que já calcula `titulo_mudou`, `:2283`; quando
    muda, grava a linha no histórico do evento e chama a mesma sincronização de comissão das
    duas edições — é a única escrita nova no sync, e só nesse caso.)_ _(13/10, sexta rodada — **Q8
    = C**.)_ Além do histórico e da comissão acertada na hora, o sync avisa o **Superadmin** no
    sino, sem e-mail ("Que seja um aviso para superadmin, apenas em notificação. Não precisa
    virar e-mail"): `kind` novo no catálogo da 272, nome provisório
    `evento.tipo_mudou_google`, com destinatário só `SUPERADMIN` em `DESTINATARIOS_POR_KIND`
    (`app/notificacoes/notificacoes_ops.py:62-71`), na mesma transação do sync (regime A), um
    aviso por evento e por troca, com o link para o evento e o texto "O tipo de <evento> mudou
    pelo Google Agenda: <de> → <para>. A comissão passa de … para …". O histórico do evento leva
    a mesma frase, marcada "pelo Google Agenda". Título que mudou sem mexer no prefixo não grava
    nem avisa nada. A troca pelo Google contorna a trava da Q5 (o Google não sabe quem é
    Superadmin): é por isso que ela vira aviso.
- Evento **sem vendedor** que sai de EducaManto (o 354 está assim): o beneficiário passa a ser
  `event.seller`, que é nulo, e a linha `a_pagar` do responsável é **cancelada**
  (`_commission_beneficiary`, `comissoes_ops.py:643-653`; `_sync_commission_payment`,
  `:816-839`). A frase do aviso e do histórico precisa do ramo "ninguém passa a receber".
- Sair de EducaManto **não apaga nada**: as vagas por função e os ensaios ficam (não há a
  irreversibilidade do SHOW; `aplicar_troca_de_tipo`, `event_ops.py:505-538`, ganha só o ramo
  de entrada: ligar "precisa ensaio", sem e-mail, como a entrada em SHOW — Q7 = B, sexta rodada).
- `GET /api/events/<id>`: `kpi` ganha `beneficiario` (nome de quem recebe a comissão — o
  responsável EducaManto ou o vendedor), opcional; a tela mostra esse nome no cartão em vez de
  `seller` (corrige o `[texto que mente]` de 2.1). Mesma visibilidade do `kpi` de hoje. Quando o
  número vem da linha real (`commission_source = "linha"`, `comissoes_ops.py:288-291`), o nome
  tem de ser o **dono da linha** (`CommissionPayment.seller_id`), não o da regra: linha já paga
  ao vendedor antes de o evento virar EducaManto continua sendo dele. _(13/10, sexta rodada — Q4
  = B com a 1e-Q7 = B.)_ No evento EducaManto com comissão do vendedor, o `kpi` traz as **duas**
  partes — `comissao_partes?: [{parte: "responsavel" | "vendedor", nome, valor}]` — e o cartão
  "Comissão" mostra as duas linhas, cada uma com o nome de quem recebe; sem acréscimo, só a do
  responsável, como hoje.

**Peça 2 — a equipe do musical**

- Módulo novo, puro, `app/calendar/educamanto_evento_ops.py` — o gêmeo de
  `orcamento_evento_ops.py` para o orçamento EducaManto ("o que a página do orçamento diz e
  como isso entra no evento"). Quatro funções:
  - `vagas_da_pagina(quote, pagina, sessoes)` → lista de vagas previstas
    (`rotulo`, `role_type`, `quantidade`, `teto`, `nota_do_teto`). Lê a página congelada
    (`ensemble`, `resultado.tecnicos`, `d1`/`d2`, `quote_ops.py:248-263`) e os **itens vivos**
    do musical (`models.py:1469-1495`), porque o snapshot não congela os itens. Orçamento no
    formato antigo (sem `version`) ou musical apagado → erro de negócio com mensagem ("orçamento
    anterior a 17/08: gere de novo pelo Recalcular").
  - `aplicar_equipe_educamanto(event, vagas)` → cria **só o que falta**, contando por função
    (rótulo normalizado sem acento/caixa, reusa `_chave`, `orcamento_evento_ops.py:133-137`):
    se o evento já tem 2 "Cara Limpa" e a página pede 3, nasce 1. Nunca apaga, nunca rebaixa
    teto, não toca vaga com talento. Devolve relatório (criadas por função, já existentes,
    vagas do evento que não correspondem a função nenhuma) e a frase para o histórico. Não
    comita.
  - `prefill_da_pagina(quote, pagina)` → o que o Novo evento precisa: título sugerido
    (`NOME DO MUSICAL`, em maiúsculas), data, fora de SP + km, valores, a comissão do vendedor da
    página (o acréscimo efetivo, `resultado.acrescimo_efetivo`, em R$ — Q4 = B com a 1e-Q7 = B),
    os dias (`d1`, `d2`: quantos de 1 e de 2 sessões, para a lista de dias da Q1 = B), nº de
    ensaios e a prévia das vagas.
  - `gravar_pagina_na_criacao(event, quote, pagina, sessoes, …)` _(era `set_event_educamanto`,
    que também desligava e trocava a origem — saiu com a Q2 = B)_ → grava a ligação do evento com
    a página e a comissão do vendedor da página, chama a equipe e grava a linha do histórico. Só
    na criação de cada dia (o 1º pelo `POST /api/events`, os outros pelo endpoint dos dias da 3b).
    Não comita.
- Vagas por função, com as respostas do dono (Q3 = A com o transporte, Q6 = A como presenças,
  _sétima rodada_ **Q13 = C** — o fornecedor dos técnicos "é como se fosse uma pessoa escalada.
  Como já funciona nos shows": a vaga paga do SHOW, seção 2.7), ~~a recomendada da **Q18**~~ a
  **Q18 = A** _(oitava rodada: "isso mesmo")_ (o teto dessa vaga) e a premissa 21 (quais linhas do musical viram vaga). ~~o fornecedor por Gasto Extra,
  sem vaga; o relatório da criação lembrava "o pagamento do fornecedor dos técnicos é lançado como
  Gasto Extra do evento"~~ _(sétima rodada: saiu — não é Gasto Extra)_:

  | Origem | Vaga | `role_type` | Quantidade | Teto |
  |---|---|---|---|---|
  | item marcado "elenco" (Cara Limpa, Bonecos, Papai Noel) | `Cara Limpa 1…N`, `Bonecos 1…N` | `character` | `qty` do item | custo unitário do item no cenário do dia **+ adicional de transporte por pessoa** quando a página é fora de SP (Q3) |
  | ensemble da página | `Ensemble 1…N` | `character` | `ensemble` | cachê de ensemble do musical no cenário + o mesmo adicional |
  | item marcado "apoio" (Produção, Maquiador) | `Produção 1…N`, `Maquiador` | `extra` | `qty` | custo unitário do item + o mesmo adicional |
  | matriz som × iluminação (Q6) | `Sonoplasta (Presença)`, `Técnico de Som (Presença)`, `Técnico de Iluminação (Presença)` | `extra` | 1 cada, conforme `resultado.tecnicos` (sonoplasta sempre; os outros dois quando são da Manto) | **presença: sem valor** — não aceita cachê nem transporte, não convida, fica fora de todo custo |
  | quem recebe pelos técnicos — _sétima rodada, **Q13 = C**_ | `Técnico de Som` (o nome da vaga do PIX do SHOW, `SOUND_TECH_CHARACTER`), **já com o fornecedor dos técnicos** (o talento padrão do SHOW, `SOUND_TECH_TALENT_ID`), sem convite (premissas 36 e 37) | `extra` | **1 por dia** de evento, sempre que a página tem técnico — e tem sempre, o sonoplasta (premissa 36) | **paga**: com a Q18 = A _(oitava rodada)_, o valor de som e iluminação do caso da página no dia (Configurações de Preços: R$ 750 a R$ 4.200) **+ o adicional de transporte de cada técnico** quando fora de SP; o Casting lança o cachê até ele, como no SHOW; o cachê entra no custo e baixa os 5% |
  | regra de todo evento | `Coordenador` | `extra` | 1 (como hoje) | — |

  Cenário do dia: 1 dia e 1 sessão → `cost_1s`; 1 dia e 2 sessões → `cost_2s`; pacote de vários
  dias → `cost_1s_days` / `cost_2s_days` conforme as sessões **daquele** dia (mesma regra de
  `_valores_configuracao`, `pricing_ops.py:327-353`). _(13/10, sexta rodada — Q3 = A com o
  transporte.)_ **O adicional de transporte por pessoa** é a parcela do show comum: `km_ida × 2 ÷
  afsp_divisor`, com o `km_ida` e o `fora_sp` da página e o divisor da configuração do dia
  (`routes.py:2823-2829`; o EducaManto cobra a mesma parcela por pessoa, `pricing_ops.py:209` —
  seção 2.6); página dentro de SP, adicional zero. É um adicional por pessoa **por dia de evento**,
  como no orçamento (`× dias do pacote`), e não escala com sessões. A conta sai **do servidor**
  (`vagas_da_pagina`), nunca do navegador, e a nota do teto segue o padrão da 239 pela mesma
  `_montar_cap_note` (`routes.py:2748`): "Orçamento EducaManto #39, pág. 1 — Cara Limpa, diária de
  1 sessão: R$ 350,00 + fora-SP R$ 73,33 = R$ 423,33" (o 39 é fora de SP, 110 km de ida: 220 ÷ 3
  = R$ 73,33 por pessoa, a mesma parcela que o orçamento cobrou de cada uma das 14 pessoas — R$
  1.026,67 dos R$ 3.622,67 da viagem por dia, o resto são as duas vans). Quem escala continua sem ver o número; o
  Superadmin vê teto e nota. A "parcela de um veículo" do carrinho da 239 (`casting_ops.py:118-127`)
  continua valendo por cima do teto para quem leva o carro, como em todo evento.
  _(13/10, sétima rodada — Q13 = C; oitava rodada — **Q18 = A**, "isso mesmo".)_ **O teto da vaga
  paga do fornecedor** sai do
  servidor pela mesma `vagas_da_pagina`: o valor de som e iluminação do caso da página
  (`caso_som_luz` sobre as responsabilidades congeladas, `pricing_ops.py:165-174`; o valor das
  Configurações de Preços do dia, `settings.py:77-82`, como os custos dos itens — o snapshot não o
  congela, seção 2.7), por dia, mais — Q18 = A — o adicional de transporte por pessoa vezes
  o número de técnicos do caso quando a página é fora de SP. Nota do teto: "Orçamento EducaManto
  #39, pág. 1 — Som/Iluminação (som e luz pela Manto): R$ 4.200,00 + fora-SP 3 × R$ 73,33 = R$
  4.419,99". ~~Com a Q18 = B, sem a parcela; com a C, `cache_cap` nulo, como o técnico do SHOW sem
  orçamento.~~ _(Oitava rodada: a Q18 saiu A; as variantes caíram.)_
- _(13/10, sexta rodada — Q6 = A como presenças.)_ **A presença deixa de ser um nome só.** Hoje a
  vaga sem valor é só a "Técnico de Som (Presença)" (seção 2.6). O teste único,
  `e_vaga_de_presenca` (`casting_ops.py:39-57`), passa a reconhecer **toda vaga de apoio cujo nome
  termina em "(Presença)"** — e com ele vêm, sem código novo, o cachê e o transporte forçados a
  nada, a falta de convite e de e-mail de remoção, e a saída de todo custo, da Planilha, da aba
  Comercial e da base dos 5%. Os lugares que comparam o **nome** em vez de chamar o teste (seção
  2.6) se dividem: os de dinheiro já não somam nada, porque a presença nunca tem valor; a tarefa
  "preencher a Presença" da equipe de Ensaio (`dashboard_service.py:184-196`), o painel de
  presença (`agenda_read.py:799-804`) e `assign_tech_presence` (`event_ops.py:1739-1742`) seguem
  **do SHOW**; as tarefas do Casting (`not_presence`, `dashboard_service.py:31`) passam a esconder
  só a presença do SHOW, para as três presenças do musical aparecerem como vaga a preencher do
  Casting (premissa 32 — ~~quem preenche é a **Q17**~~ _sétima rodada: **Q17 = A**, o Casting_). O nome "Técnico de Som (Presença)" do musical é o mesmo do SHOW: numa troca
  EDUCAMANTO → SHOW `_ensure_sound_technician` (`routes.py:2042-2072`) acha a presença e não a
  duplica; _(sétima rodada, **Q13 = C**)_ e acha também a paga "Técnico de Som" com o fornecedor,
  que o musical já tem, e não a duplica nem troca quem está nela (`:2049-2060`). ~~com a Q13 = A
  recomendada o musical não tem a vaga paga, e a entrada em SHOW a cria~~ _(conferência da sexta
  rodada, superada)_.
- Nome que colide (acrescentado na conferência de código, 02/10; _sexta rodada_: agora são as
  duas vagas, a paga e a presença): a ida e volta por SHOW as apaga — `_sair_de_show`
  (`event_ops.py:466-485`) apaga toda vaga de apoio "Técnico de Som" e "Técnico de Som
  (Presença)", **mesmo preenchida** —, inclusive as que vieram da página. "Sair de EducaManto não
  apaga nada" vale; ~~EDUCAMANTO → SHOW → EDUCAMANTO perde as duas~~. Com a Q5 = B só o Superadmin faz
  essas trocas, e o aviso de antes de salvar diz quais vagas saem. _(13/10, sétima rodada — Q13 = C;
  oitava rodada — **Q20 = A**: "Fica, mas se precisa excluo manualmente.")_ Agora a paga "Técnico
  de Som" é também a vaga do fornecedor do musical, com o cachê dele: a saída de SHOW **para
  EducaManto** deixa as duas vagas onde estão, com quem está nelas e o cachê lançado (o mesmo
  caminho da Q9 = A, que já não apaga ensaio), e só a saída para outros tipos as apaga, como hoje —
  então EDUCAMANTO → SHOW → EDUCAMANTO não perde nada. Nada é apagado sozinho: se uma delas não
  serve ao musical (a presença do técnico de som quando o som é da contratante), quem cuida da
  escala a exclui à mão, pelo apagar vaga de hoje — o aviso de antes de salvar diz que as duas
  ficam e que a exclusão, se precisar, é à mão. ~~com a B fica só a paga; com a C, a regra de
  hoje~~ _(oitava rodada: variantes caídas)_.
- **Qual item vira vaga**: coluna nova `educamanto_musical_items.gera_vaga` (`'elenco'`,
  `'apoio'` ou `NULL`), preenchida na migration pelos nomes de hoje e editável no cadastro do
  musical (Superadmin). Sem isso a regra seria uma lista de nomes no código, e um musical novo
  com "Bailarinos" nasceria sem vaga, em silêncio.
  - Cuidado lido no código (acrescentado na conferência, 02/10): `update_musical` **apaga e
    recria** todos os itens a cada gravação (`musical_ops.py:131-135`), só com as chaves que
    `parse_items` conhece (`:42-51`). Um bundle antigo em cache, que não manda `gera_vaga`,
    zeraria a coluna dos itens ao salvar qualquer coisa no musical — e o musical passaria a
    nascer sem vaga, em silêncio. Chave ausente tem de **preservar** o valor anterior do item de
    mesmo nome (ou cair no preenchimento por nome da migration), não virar `NULL`; "neutro
    quando ausente" aqui não é neutro.
  - `POST …/musicals/<id>/duplicate` (`educamanto_write.py:83`) copia os itens pelo `to_dict`
    (`duplicate_musical`, `musical_ops.py:140-153`): com `gera_vaga` no `to_dict` do item a cópia
    herda a marcação sem código novo. `DELETE …/musicals/<id>` (`:96`) apaga musical e itens de
    verdade (`delete_musical`, `:156-159`); o orçamento fica com `musical_id` órfão no snapshot —
    é o caso "musical apagado" de `vagas_da_pagina`.
- **Ligação evento ↔ orçamento**: duas colunas nullable em `calendar_events` —
  `educamanto_quote_id` (FK `educamanto_quotes.id`, `ondelete="SET NULL"`) e
  `educamanto_pagina` (inteiro). **Sem** 1:1: um orçamento de três dias liga três eventos. Não
  entram em `SATELLITE_FIELDS_CLEARED` (`group_ops.py:47-52`, que hoje zera
  `orcamento_history_id` do satélite): agrupar não pode apagar a ligação do dia com a página.
  Não existe exclusão de orçamento EducaManto (`app/api/educamanto_write.py` só cria e gera
  PDF), então o `SET NULL` é só defesa.
- **Criação** (`_create_event_core`, `routes.py:3688-3793`): `data` ganha
  `educamanto_quote_id`, `educamanto_pagina`, `educamanto_sessoes`. Com eles, depois de
  `_create_roles_from_input` e antes de `_apply_default_roles`, roda
  `aplicar_equipe_educamanto`. O evento nasce `source="platform"` (`:3333`) — o sync não
  reconcilia o elenco pelo título (`:2333-2335`), então o título pode ser só o nome do musical.
  `orcamento_history_id` e orçamento EducaManto são excludentes na criação (400 se vierem os
  dois).
- ~~**Depois de criado** (Q2 = A): `PATCH /api/events/<id>/educamanto` liga a página e aplica a
  equipe em evento que já existe — os do Google~~ _(13/10, sexta rodada — **Q2 = B**: "Foi uma
  anomalia ter criado esses eventos apenas pela agenda… a gente não precisa dessa função.")_
  **Não há vínculo posterior.** Sai o `PATCH /api/events/<id>/educamanto` com tudo o que ele
  carregava: a troca de origem para `platform` em evento vindo do Google, o satélite aceito, a
  falta de trava de autoria, o `simular` e o "Reaplicar equipe" (premissa 28), o "Desligar" e o
  alerta do BV no vínculo (3a-Q2). Só o Novo evento cria a equipe, e todo evento criado pela
  página nasce `source="platform"` — o sync não reconcilia o elenco dele pelo título. Os quatro
  eventos EducaManto do Google continuam à mão (início da seção 9).
- **Vários dias — todos de uma vez, já agrupados** _(13/10, sexta rodada — **Q1 = B**: "Nascem
  juntos, agrupados automaticamente.")_. A comercial informa, no Novo evento aberto pela página,
  a data e o horário de **cada** dia que a página vendeu (`d1` dias de 1 sessão e `d2` de 2
  sessões; quando a página tem os dois tipos, a linha de cada dia diz as sessões dele) e salva
  uma vez. O 1º dia nasce pelo `POST /api/events` de sempre, com a venda; os outros nascem em
  seguida, **sem valor e já satélites do 1º**, pelo endpoint dos dias da 3b —
  `POST /api/events/<id>/dias-adicionais` (plano 3b, seção 4.2: valida com `satelite=True`, um
  `insert_event` por dia, `_create_event_core` sem venda, `group_ops.agrupar` com os dois
  históricos, 409 para satélite com `leader_id`, para cancelado, marcado pela 303 e ENSAIO, e para
  outro evento vivo do grupo na mesma data e hora) —, chamado pela tela uma vez por dia, em
  sequência, na fase 2 que o Novo evento já tem (a mesma da 3b: dia que falha fica na lista com
  "tentar de novo"). **Ordem técnica decidida aqui**: na ordem A do `ENCAVALAMENTO.md` a noite
  dos dias da 3b (6) vem **antes** do 2b (7), então o 2b **não antecipa** o mecanismo — reusa. A
  frase da opção B ("antecipa para o 2b o mecanismo da D5 — o 2b fica maior e o 3b passa a
  depender dele") foi escrita para a ordem em que o 2b subia antes; na ordem A ela se inverte: o
  2b depende da 3b dos dias e cresce só a **ponta do EducaManto** no endpoint — o que o próprio 3b
  registrou que "nenhum dos dois planos conta" (3b, seção 9, 2b). A ponta: o corpo do endpoint
  ganha `educamanto?: {pagina, sessoes}` (a página é a do principal, `educamanto_quote_id`); com
  ela o endpoint não lê `dias_adicionais` do orçamento comum (o principal do musical não tem
  `orcamento_history_id`) e, no lugar de `orc_caches`, chama `vagas_da_pagina` com as sessões do
  dia e `gravar_pagina_na_criacao` — a mesma equipe, com o teto daquele dia; a guarda "outro dia
  vivo do grupo na mesma data e hora" é a da 3b. A função da 3b que cria o dia do grupo nasce
  "sem saber de qual orçamento veio" (3b, seção 9) justamente para isso. Se a ordem mudar e o 2b
  subir antes da noite dos dias (variantes B e C do `ENCAVALAMENTO.md`), vale a letra da opção: o
  2b escreve o endpoint e a função do dia do grupo, e a 3b reusa e acrescenta a ponta da
  calculadora comum — uma peça só, escrita por quem subir primeiro.
  - _A guarda contra o dia duplicado_ (premissa 25) fica só para o 1º dia (mesma página, mesma
    data, no `POST /api/events`); os outros dias são cobertos pela guarda do endpoint dos dias.
  - _Dia que falha_: o 1º existe com a venda e o grupo vai até onde deu; o dia que falta nasce
    pelo "tentar de novo" da tela ou pelo "Criar este dia" que a 3b põe na aba Comercial do
    principal — que, no principal do musical, lista os dias da **página** (ponta do EducaManto na
    lista "Dias deste orçamento" da 3b).
- **Validação antes do Google na criação**: `api_create_event` insere o evento na Agenda
  (`agenda_write.py:879-889`) **antes** de `_create_event_core`. Tudo que pode recusar a página
  — orçamento inexistente ou no formato antigo, musical apagado, `pagina` fora da lista, os dois
  orçamentos juntos — tem de ser conferido antes de `:880`, como o 1:1 da 273 (`:863-877`);
  recusa dentro do núcleo deixaria um evento órfão na Agenda da empresa.
- **"Precisa ensaio"** _(13/10, sexta rodada — **Q7 = B**: "ela nasce como um que precisa de
  ensaio normal, porque ele realmente precisa de ensaio")_: `_create_event_row` (`routes.py:3322`,
  hoje `… or data.get("event_type") == EVENT_TYPE_SHOW`) passa a ligar o flag também quando o tipo
  é EducaManto — em **todo** evento EducaManto criado pela plataforma, com página ou sem, e em
  **cada dia** do musical (o endpoint dos dias passa pelo mesmo núcleo, como o dia de SHOW da 3b,
  premissa 24 de lá). O e-mail à equipe de Ensaio sai pelo caminho de sempre (`:3779-3780`), **um
  por dia criado**, como diz a opção ("como o SHOW (um e-mail por dia)"), e só para evento futuro
  (premissa 26). O ramo de entrada de `aplicar_troca_de_tipo` também liga o flag, sem e-mail, como
  a entrada em SHOW. O sync **não** ganha a regra — a opção é "todo evento EducaManto criado pela
  plataforma", e o EducaManto do Google foi anomalia (Q2) —: evento que nasce no Google com
  `(EDUCAMANTO)` continua sem o flag até alguém marcar. **Vários ensaios** por evento já existem
  (a relação é lista, seção 2.6) e a fila do Ensaio já trata o evento como "com ensaio" a partir
  do primeiro; nada a construir para isso. O ensaio que serve a mais de um evento é a **Peça 3**,
  abaixo. _(Oitava rodada, Q19.)_ No grupo de vários dias a fila não olha mais só o dia: o dia
  sai de "sem ensaio" quando algum ensaio vale para ele — o único do grupo, um de "todos os dias"
  ou um de "só estes dias" que o escolheu (Peça 3, "Vale para"). _(Segunda rodada de 06/10, relido na sexta)_ Cada dia cancelado leva junto os ensaios
  que são **só dele** (1b-Q5 e 1c-Q3; seção 9, "1b-Q1 e 2a"), com o sino à equipe de Ensaio; o
  ensaio que serve também a outro dia ou evento segue a **Q14** (_sétima rodada: = A_ — continua
  para os que ficam; Peça 3). O e-mail ao Ensaio não se repete: ele só sai na criação.
- **Comissão**: nenhuma regra muda — salvo a ~~Q10 = B ou C~~ **Q10 = C** _(13/10, quinta
  rodada)_, que muda o que a troca de tipo faz quando a comissão já foi paga: quem passa a ter
  direito ganha a linha dele, e a paga ao outro vira desconto numa comissão futura dele (o desconto
  no próximo repasse que a 1b constrói, D14). O **quando** segue a regra de cada comissão: a do
  responsável EducaManto entra no repasse do dia 5 do mês seguinte à **realização** (1e-Q6; já é
  assim hoje — `payable_from` = dia do evento, `comissoes_ops.py:842-846`), então a troca para
  EducaManto antes do show espera o show; a do vendedor, na troca para fora, segue a data de venda
  (1b-Q13) — o repasse do mês dela ou, se esse já saiu, o próximo. _(Costura de 13/10, quinta
  rodada.)_ As duas linhas da troca (a de quem passa a ter direito e o desconto do outro) gravam o
  **motivo** pela **mesma constante** da 1b em `app/constants.py` — o texto "Troca de tipo", que
  a 1b declara e a coluna `motivo` da 1e lê como `troca_de_tipo` —, com o evento e a linha paga que
  o desconto acerta (`original_id`), para a tela de Comissões da 1e mostrar o desconto com evento
  e motivo (1b-Q16: "tudo bem auditado pela tela das comissões"); o 2b não cria constante própria.
  Na troca **para** EducaManto, a linha do responsável nasce com `payable_from` = dia do evento e
  espera o show (1e-Q6), não o "próximo repasse" — se o show já passou, vai ao primeiro repasse
  aberto. Vaga vazia não é custo (`_event_cost`,
  `comissoes_ops.py:599-612`); `_create_event_core` já sincroniza a comissão (`:3775-3776`).
  Consequência da regra de hoje para os vários dias (acrescentado na conferência, 02/10): os
  cachês dos outros dias só entram na base do responsável quando o dia é **satélite** do evento
  que tem a venda (`_group_cost` só é usado se `is_group_leader`, `comissoes_ops.py:676`). Dia
  criado pela página e não agrupado teria os cachês fora da conta — a comissão do responsável
  sairia maior. _(13/10, sexta rodada — Q1 = B: os dias nascem todos já satélites do 1º, então essa
  janela não existe; era o motivo de a A ter sido recomendada, e a B o cumpre igual.)_
- **Valor de venda** _(13/10, sexta rodada — Q4 = B)_: o Novo evento nasce com o valor de venda e
  a caixinha "Emitir nota" preenchidos pela página, editáveis (com nota ou sem; o à vista aparece
  como dica), e com o fora de SP e o km da página (premissa 17). Em vários dias o valor é o total
  da página, no 1º dia. **A calculadora EducaManto não muda** (sai a marca de BV no acréscimo que a
  antiga opção E pedia) e **o acréscimo do vendedor não é BV**: não vira `event_acrescimos`, não
  pede PIX de quem indicou, não vai ao custo do canal parceiro da 6b. O `acrescimos: []` do Novo
  evento continua valendo para esta porta — salvo o BV marcado na **contratação Manto embutida**,
  que é BV de verdade (premissa 16).
- **Comissão do vendedor** _(13/10, sexta rodada — Q4 = B, "esse acréscimo do vendedor é a
  comissão do vendedor", com a **1e-Q7 = B**: "a comissão dele é só o que ele coloca a mais na
  hora da venda, na calculadora… Se é vendido com zero de comissão ali, ele vai receber zero")_.
  - **Onde o valor mora.** Coluna nova `calendar_events.educamanto_comissao_vendedor`
    (`Numeric(12, 2)`, nula), gravada na criação do 1º dia com o acréscimo efetivo da página
    (`resultado.acrescimo_efetivo`, já capado pela calculadora, `pricing_ops.py:428-433`). Zero ou
    ausente = sem comissão de vendedor. Os dias satélites não a têm (a venda mora no 1º). Quem a
    corrige depois: quem corrige a venda (o mesmo `PATCH …/comercial` e a edição completa) — com a
    trava do hotfix da taxa e do vendedor (seção 9), Financeiro e Superadmin.
  - **A linha.** Uma segunda linha em `commission_payments` para o evento, **ao lado** da do
    responsável: beneficiário = `event.seller` (o vendedor do evento), `payable_from` = dia do
    evento — paga no dia 5 do mês seguinte à **realização**, como a do responsável (1e-Q6 e a
    1e-Q7: "paga pela data de realização") —, `sale_date` do evento, valor = o da coluna ~~(com a
    **Q12** = B, recomendada, na proporção da venda final sobre o valor da página, enquanto a
    pagar)~~ _(13/10, sétima rodada — **Q12 = B**: "acompanha a venda na mesma proporção, nos dois
    sentidos, enquanto não foi paga")_ na proporção da venda de hoje sobre o valor da página:
    `bv_que_acompanha(coluna, event.sale_value, valor da página)`, a função pura que a 3a cria em
    `app/orcamento/quote_ops.py` para o BV em reais (3a-Q8 = A, a mesma régua; a 3a sobe na noite 1)
    — o valor da página é o com nota ou sem nota da página congelada, conforme o "Emitir nota" do
    evento (premissa 39). No 39: R$ 1.500 × 42.465 ÷ 44.700 = R$ 1.425,00. A conta refaz a cada
    sincronização enquanto a linha está `a_pagar`; paga, **não muda mais** (1e-Q9 = A, abaixo).
    Para as duas linhas não se confundirem (seção 2.6: hoje uma linha por evento), coluna
    nova `commission_payments.parte` (nula = a comissão do evento, como hoje; `"vendedor_edu"` = esta):
    `_comissao_existente` passa a procurar só `parte IS NULL`, e uma função irmã,
    `_sincronizar_comissao_vendedor_edu(event)`, cria, regrava enquanto `a_pagar` ou cancela esta
    linha — chamada em todo lugar que hoje chama `_sync_commission_payment` (inclusive o reprocesso
    de `_resync_pending_commissions`, `comissoes_ops.py:879-901`, que percorre por evento). Ela
    existe só com evento EducaManto com responsável configurado, com venda, vendedor que recebe
    comissão, não cancelado e não cortesia — as mesmas condições da linha de hoje
    (`comissoes_ops.py:816-826`). Sem vendedor no evento (o 354 está assim) não há linha, e o
    valor fica à vista no evento para o Superadmin decidir. A linha nasce sem `motivo` (é comissão
    da venda, não ajuste — a coluna `motivo` da 1e é nula nesse caso). Sem percentual: é um valor
    em reais. ~~Fica **fora do acerto da 1e** (a diferença paga depois do repasse), como toda
    comissão EducaManto até o repensar (1e-Q1) — recado da 1e, sexta rodada.~~ _(Conferência da
    sexta rodada: era a premissa 27 da 1e, que virou a **1e-Q9**, aberta.)_ ~~Se a subida dela
    depois de paga — pela venda (Q12 = B) ou pelo acréscimo corrigido — vai ao próximo repasse é a
    1e-Q9; com a B, recomendada lá, este item acrescenta o ramo da linha `vendedor_edu` ao acerto
    da 1e (+1 a 2; a do responsável continua fora, 1e-Q1).~~ _(13/10, sétima rodada — **1e-Q9 =
    A**, contra a recomendada: "até o repensar, depois de paga a comissão do vendedor no EducaManto
    não muda mais — nem com a venda que sobe, nem com o acréscimo corrigido para mais".)_ **Depois de
    paga, a linha fica como foi paga**: `_sincronizar_comissao_vendedor_edu` só regrava `a_pagar`
    (já era assim), e o acerto da 1e não age em nenhuma das duas linhas do EducaManto — a 1e exclui
    pelo evento, sem ramo próprio (1e, seção 4). **Saiu deste item o ramo da linha `vendedor_edu` no
    acerto da 1e** (−1 a 2, seção 10). A descida antes de paga continua pela Q12; a conta de hoje
    da 1e mostra a diferença com o motivo "comissão EducaManto já paga — não muda até a regra ser
    repensada" (é da 1e). A linha, a separação
    das duas linhas por beneficiário (cada uma com a conta de hoje dela) e o cenário no verify são
    tarefas **deste** item (+3 a 5, seção 10).
  - **O lucro dos 5% do responsável.** Hoje o acréscimo está dentro do valor de venda e, portanto,
    da base dos 5% (venda − BV − cachês, `comissoes_ops.py:669-678`). ~~Se ele sai da base agora que
    é pago ao vendedor **não está decidido** — é a **Q11**~~ _(13/10, sétima rodada — **Q11 = A**)_:
    sai, como o BV — os 5% do responsável são sobre **venda − BV − cachês − comissão do vendedor**
    (no 39, R$ 75,00 a menos para o responsável). `_event_commission` subtrai, no ramo EducaManto, a
    comissão do vendedor **como ela está no evento**: a linha `vendedor_edu` a pagar (que acompanha a
    venda, Q12 = B) ou, se já paga, o valor pago (que não muda mais, 1e-Q9 = A); sem linha viva (sem
    vendedor, cancelada pela troca de tipo), nada. É a leitura que a 1e registrou na premissa 29 de
    lá; a conta é deste item, e a 1e só a lê. Os cachês da conta incluem o da vaga paga do
    fornecedor dos técnicos (Q13 = C, seção 2.7); Gasto Extra não entra (regra confirmada na Q13).
  - **Onde aparece.** Tela de Comissões e Planilha: a linha é do vendedor, com o evento, e entra no
    repasse do mês seguinte ao evento (a regra do ciclo da 109 já lê `payable_from`,
    `comissoes_ops.py:186-216`); o cartão "Comissão" da aba Comercial mostra as duas partes
    (`kpi.comissao_partes`, peça 1) para Financeiro e Superadmin; a Comercial vê o valor dela no
    bloco `venda` (`venda.comissao_vendedor_edu?: number` — _sétima rodada_: o valor que vale hoje,
    o da linha, proporcional à venda ou o pago; o da coluna aparece ao lado como "do orçamento") — é a comissão do
    vendedor do evento, e o número já estava na calculadora que a comercial usou. O recorte "só eventos EducaManto" do
    responsável (`vendas_ops.py:190-191`) não muda: a linha nova é do vendedor.
  - **Troca de tipo e Q10 = C.** A comissão do vendedor é **parte** da comissão do EducaManto: na
    troca **para fora** de EducaManto ela perde a razão de ser (o evento comum paga o % da venda ao
    vendedor): a linha `a_pagar` é cancelada; a paga vira desconto numa comissão futura dele, pela
    régua da Q10 = C (motivo "Troca de tipo"); a coluna fica gravada no evento, como rastro. Na troca
    **para** EducaManto a linha do vendedor só nasce se a coluna tiver valor (o evento nasceu da
    página e voltou); evento que nunca veio da página não tem acréscimo, e só nasce a linha do
    responsável.

**Peça 3 — o ensaio que serve a mais de um evento** _(13/10, sexta rodada — regra nova da Q7: "às
vezes um ensaio pode servir para dois eventos"; ~~perguntas abertas Q14, Q15 e Q16~~ _sétima
rodada: **Q14 = A** — o ensaio continua para os que ficam e cai com o último; **Q15 = B** — vale
entre quaisquer eventos que pedem ensaio, SHOW e EducaManto misturados; **Q16 = A** — no musical,
o ensaio de um dia vale para todos os dias do grupo; ~~aberta a **Q19**, o SHOW de vários dias~~
_oitava rodada: **Q19**, regra nova — "se tem apenas um ensaio para os 5 dias, significa que é
apenas 1. Agora se vários forem marcados e associados, significa que são diferentes ensaios";
~~aberta a **Q21**, se marcar já associa~~ _nona rodada: **Q21 = C** — o primeiro do grupo vale
para todos sem pergunta; ao marcar outro, a tela pergunta "Vale para" e não salva sem a escolha_)_.
_(Sétima rodada.)_ Com a Q15 = B a peça deixou de ser do EducaManto: ela muda a regra do SHOW (a
saída de SHOW da 239, o cancelamento da 1b) e vale para o grupo corporativo de 26/06. Continua no 2b
(noite 7) — por que, e o que ela ajusta no que a 1b e a 1c construíram, está em "Quem constrói o
quê", no fim desta peça. _(Oitava rodada.)_ Com a Q19 a leitura do grupo deixou de ser só do
musical e de ser "todo ensaio vale para todos os dias": vale para todo grupo de **vários dias**
(premissa 42), com a regra "um só → todos; associados → cada um os seus dias" — "Vale para",
abaixo. O desenho segue a **Q21 = C** _(14/10, nona rodada; era a recomendada)_: a tela pergunta
ao marcar o segundo. ~~onde a A ou a B mudam, está dito~~ _(as variantes A e B saíram do plano.)_

- **O mínimo**: tabela de ligação nova `ensaio_eventos` — `id`, `ensaio_id` e `event_id` (FK
  `calendar_events.id`, `ondelete="CASCADE"` nas duas), `criado_por_id` (FK `users.id`),
  `created_at`; `UNIQUE (ensaio_id, event_id)`. `parent_event_id` **continua** sendo o evento de
  origem, onde o ensaio foi marcado — nada muda nos 67 ensaios que têm pai hoje, sem backfill — e a
  tabela guarda **os outros** eventos a que o ensaio serve (_oitava rodada_: e, no grupo de vários
  dias, os dias de "só estes dias", inclusive o de origem — premissa 43). Descartados: (a) "ensaio sem pai único"
  (pai nulo + lista): pai nulo é a definição de órfão na fila do Ensaio (`dashboard_service.py:166-178`)
  e todos os leitores de hoje cairiam juntos; (b) copiar o ensaio, uma entrada por evento, que é o
  que se faz hoje (seção 3, I: seis cópias de uma sessão) — seis entradas na Agenda, seis para
  cancelar e remarcar.
- **Uma fonte para "os ensaios deste evento"**: `ensaios_do_evento(ids)` em `event_ops.py` — os
  ensaios vivos cujo pai está na lista **ou** que têm ligação com ela (e, com a **Q16** = A, os de
  qualquer evento vivo do mesmo grupo — ~~_sétima rodada_: só no grupo do musical, o de principal
  EducaManto; o grupo de SHOW da 3b segue a **Q19**, aberta, recomendada B: não lê o grupo, a equipe
  liga~~ _oitava rodada, **Q19**: no grupo de vários dias, de qualquer tipo, pela regra "um só →
  todos; associados → cada um os seus", abaixo_), numa consulta para N eventos (a lição da 302:
  `portal_ops.py:183-189`). Passam a usá-la: a tela do evento (`agenda_read.py:789-798`), a fila
  do Ensaio "sem ensaio / com ensaio" (`dashboard_service.py:163-164`, e a lista de `:224`) e o
  portal do artista, "Antes do evento" (`portal_ops.py:218-242`, feature 302) — o artista escalado
  no segundo evento passa a ver o ensaio, e no grupo de vários dias quem está no 2º ou no 3º dia
  também vê o ensaio que vale para o dia dele (Q16 = A e Q19) — o limite que a seção "Portal"
  registrava como dívida deixa de existir. A tela do ensaio (`ensaio_pai`, `agenda_read.py:782-785`)
  ganha `serve_tambem_a?: [{id, title, start_at}]` ao lado do pai e, _oitava rodada_, `vale_para?:
  "todos" | [{id, title, start_at}]` quando o pai está num grupo de vários dias.
- **"Vale para" — o ensaio no grupo de vários dias** _(13/10, oitava rodada — Q19, regra nova; ~~a
  Q21, aberta, decide se marcar já associa~~ 14/10, nona rodada — Q21 = C: marcar o primeiro não
  pergunta; marcar outro pergunta)_. Grupo de vários dias = o grupo comercial (053–055)
  cujos eventos vivos caem em mais de uma data (premissa 42): o do musical (Q1 = B), o de SHOW dos
  dias da 3b e o feito à mão com dias diferentes; o grupo de palcos no mesmo dia (o corporativo de
  26/06, seção 3, I e K) segue a regra de hoje — cada ensaio vale para o evento em que foi marcado
  e para os que a equipe ligar. **Ensaio do grupo** = ensaio vivo cujo pai é um dia do grupo. Cada
  ensaio do grupo vale para **todos os dias** ou para **só estes dias**:
  - _Um só ensaio no grupo_ → vale para todos os dias vivos, sozinho, sem gravar ligação ("se tem
    apenas um ensaio para os 5 dias, significa que é apenas 1"). Também quando a equipe o marcou
    num satélite. Por isso o "Vale para" só aparece quando o grupo tem mais de um ensaio, e as
    linhas de "só estes dias" que sobrarem de quando havia vários não contam enquanto ele for o
    único.
  - _Vários_ → o de "só estes dias" vale só para os dias escolhidos ("cada um os seus"); o de
    "todos os dias" vale para os dias que nenhum "só estes dias" pegou. Um dia que nenhum ensaio
    alcança fica **sem ensaio**: volta à fila "precisa ensaio" (o flag do dia continua ligado, Q7 =
    B e 3b premissa 24) e não mostra ensaio no portal — consequência direta de "cada um vale para os
    seus dias".
  - _Ensaio de outro evento ligado a um dia pelo "Serve também a"_ (Peça 3, o caso "um ensaio
    para dois EducaMantos" da Q7) **soma** ao que vale para aquele dia; não tira o "todos os dias"
    do grupo.
  - _Como a equipe escolhe_ — **Q21 = C** _(14/10, nona rodada)_: ao marcar um ensaio num grupo que
    já tem outro ensaio, o formulário de "Agendar ensaio" pergunta "Vale para: todos os dias do
    grupo / só estes dias" (os dias vivos do grupo para marcar, o dia em que se marca já marcado),
    sem opção pré-escolhida, e mostra o que muda para o que já existe ("o ensaio de DD/MM deixa de
    valer para o 4º dia"); sem escolher, não salva. O primeiro ensaio do grupo nasce "todos os
    dias", sem pergunta. A escolha se troca depois na tela do ensaio ("Vale para"), com a mesma
    prévia. ~~Com a **A** … com a **B** …~~ _(as variantes saíram com a resposta.)_
  - _Onde mora_ (premissa 43, técnica): "só estes dias" grava uma linha em `ensaio_eventos` **por
    dia escolhido do próprio grupo, inclusive o dia em que foi marcado** — é o que separa "só o dia
    em que foi marcado" de "todos"; ensaio do grupo sem nenhuma linha para um dia do grupo = "todos
    os dias". Sem coluna nova: a migration continua "cinco colunas e uma tabela". O "Serve também
    a" não lista os dias do próprio grupo (eles se escolhem em "Vale para").
  - _Quando um ensaio deixa de ter dia por cancelamento_ — o de "só estes dias" cujo último dia
    escolhido é cancelado, ou o de "todos os dias" quando os dias vivos que restam têm todos ensaio
    próprio — não serve a mais ninguém e **cai**, pela regra da Q14 = A ("cai quando cai o último
    evento a que serve"), com o sino de sempre. Na troca do "Vale para" nada cai sozinho: a prévia
    avisa "o ensaio de DD/MM fica sem nenhum dia" e a equipe decide (cancelar ou mudar). Quando o
    grupo volta a ter um ensaio só, ele vale para todos os dias de novo (a primeira frase do dono).
- **Quem liga e como**: `POST /api/ensaios/<id>/eventos` (`{event_id}`) e
  `DELETE /api/ensaios/<id>/eventos/<event_id>`, no gate do vínculo de hoje, `_can_ensaio`
  (Ensaio, Casting, Superadmin, `agenda_write.py:1971-1975`, feature 063). Recusam (409, com o
  motivo): o evento é ENSAIO ou é a própria origem; está cancelado (1c-Q2: cancelado não aparece em
  lista de escolha); já está ligado. ~~e, com a **Q15** = A, origem ou evento que não é EducaManto~~
  _(13/10, sétima rodada — **Q15 = B**: sem recusa por tipo; SHOW, EducaManto, corporativo, o que
  hoje pode ter ensaio — premissa 40)_. _(Oitava rodada)_ Recusa também um dia do **mesmo** grupo
  de vários dias do ensaio (409 "escolha os dias em 'Vale para'"), para a ligação de fora e o "só
  estes dias" não se confundirem (premissa 43).
  Histórico no ensaio e no evento ligado ("Ensaio de DD/MM, HH:MM, também serve a <evento>"). Nada
  vai ao Google: a sessão é uma entrada só na Agenda, com o título do evento de origem. Nada vai por
  e-mail (ligar não convida ninguém). A tela do ensaio (`EnsaioSection`, `EnsaioPanel`) ganha "Serve
  também a" com a busca de eventos ~~que pedem ensaio (os mesmos da fila, sem cancelado)~~ _(sétima
  rodada: a busca da agenda que o vínculo de ensaio já usa, com o filtro da 1c que tira o cancelado
  — `EnsaioSection.tsx:188-192`, plano 1c —, menos os ENSAIO)_ e o remover. O `POST
  /api/ensaios/<id>/vincular` de hoje (trocar o pai) apaga a linha da ligação quando o pai novo já
  estava ligado, para o evento não aparecer duas vezes.
- **Consequências no que já existe**:
  - _Excluir o evento de origem_ (Excluir da 224, e o sync apagando evento vazio que sumiu do
    Google, 303 — os dois passam por `_delete_event`, `routes.py:309-345`): a cascata `ensaios`
    (`models.py:368-374`) apagaria do banco o ensaio que ainda serve a outro evento. Antes do
    `delete`, `_delete_event` **passa a origem** ao primeiro evento ligado vivo (troca
    `parent_event_id`, apaga a linha da ligação, grava o histórico nos dois) e só então apaga; o
    ensaio que só servia ao excluído sai como hoje. As ligações do evento excluído que não é origem
    saem pela FK em cascata.
  - _Cancelar um dos eventos_ (1b, "Ensaio do show cancelado e aviso"; 1c-Q3): hoje "todo ensaio
    vivo do evento cancelado é cancelado". Com o ensaio compartilhado, é a **Q14** (~~recomendada
    A~~ _sétima rodada: **= A**_: o ensaio continua para os eventos que ficam; sai só a ligação com
    o cancelado — se o cancelado era a origem, a origem passa ao próximo vivo, como acima —; o ensaio
    cai quando cai o último evento a que serve; o sino da 1b-Q11 à equipe de Ensaio diz que o ensaio
    continua para os outros). Com a Q15 = B vale para **todo** tipo — o SHOW cancelado também deixa
    de derrubar o ensaio que serve a outro show. ~~Com a Q16 = A, no musical o ensaio de um dia serve
    aos outros dias vivos do grupo sem ligação gravada: cancelar um dia que não é a origem não toca
    o ensaio; cancelar a origem passa a origem ao dia vivo mais cedo (no corte só do 1º dia, ao novo
    principal); cancelar todos os dias derruba o ensaio.~~ _(13/10, oitava rodada — Q16 = A e a regra
    da Q19, em todo grupo de vários dias.)_ **Cancelar um dia do grupo**: (a) o ensaio de "todos os
    dias" (e o ensaio único do grupo) continua para os dias vivos — se o dia cancelado era a origem,
    a origem e o título passam ao dia vivo mais cedo (no corte só do 1º dia, ao novo principal); (b)
    o de "só estes dias" perde o dia cancelado (sai a linha) e continua para os outros dias
    escolhidos — se era o último dia escolhido, **cai** (Q14 = A), e o dia em que ele valia some
    junto; (c) o de "todos os dias" cai quando os dias vivos que restam têm todos ensaio próprio
    ("Vale para", acima); (d) cancelar todos os dias derruba todos os ensaios do grupo. Quando o
    cancelamento deixa o grupo com um ensaio só, ele passa a valer para todos os dias que ficam.
    ~~Com a Q21 = B não há "todos os dias" a partir do segundo ensaio …~~ _(nona rodada: Q21 = C,
    a variante saiu.)_ O sino da 1b-Q11 à equipe de Ensaio diz o que caiu e
    o que continua, e para quais dias. A regra mora na 1b (recado na seção 9); o 2b dá a função
    `ensaios_so_deste(event)` — os ensaios que **caem** com o cancelamento, pelas regras acima — e
    troca a chamada — "Quem constrói o quê", abaixo.
  - _Saída de SHOW_ (`_sair_de_show`, `event_ops.py:458-464`, apaga os ensaios do evento): ~~com a
    Q15 = A um SHOW nunca tem ensaio ligado a outro evento, e nada muda; com B ou C a saída passa a
    só desligar o evento do ensaio que serve a outro~~ _(13/10, sétima rodada — **Q15 = B**: "trocar
    o tipo de um SHOW deixa de apagar um ensaio que serve a outro evento; só desliga o evento
    dele")_. A saída de SHOW para qualquer tipo que não seja EducaManto (SHOW → CORP, R&I…) passa a
    percorrer os ensaios por `ensaios_do_evento`, não só `event.ensaios`: (a) o ensaio que serve
    **só** a ele é apagado como hoje, do banco e do Google (`delete_ensaio`, regra da 239); (b) o
    ensaio de que ele é a origem e que serve também a outro evento vivo **fica**, com a origem
    passada ao próximo evento vivo (a mesma passagem da exclusão); (c) o ensaio de outro evento a
    que ele estava ligado **fica**, e só a linha da ligação sai. O "precisa ensaio" desliga e as
    vagas de som saem, como hoje. O histórico do evento e o aviso da tela dizem o que foi apagado e
    o que só foi desligado ("Ensaio de DD/MM continua para <evento>; este evento saiu dele"). Nenhum
    aviso novo à equipe de Ensaio (a 239 não avisa; o ensaio que continua não muda para ninguém). Na
    correção SHOW → EducaManto os ensaios ficam (Q9 = A) — origem e ligações — e as vagas de som
    seguem a Q20.
  - _A passagem da origem reescreve o título do ensaio_ _(sétima rodada, premissa 41)_: o título
    do ensaio é o do evento de origem na criação (`event_ops.py:1645`). Quando a origem passa a
    outro evento (exclusão, cancelamento, saída de SHOW), o título vira "🟧 ENSAIO — <novo
    evento>" no sistema e na Agenda, pela mesma `update_event` que a edição do ensaio usa
    (`update_ensaio`, `event_ops.py:1664-1695`); falha do Google vira aviso, não bloqueia. Senão a
    Agenda da equipe mostraria o ensaio com o nome de um evento cancelado ou apagado.
  - _Sync e sumiço (303)_: o sync não toca `parent_event_id` (`routes.py:2288`) nem a tabela nova.
    Ensaio que some do Google é evento vazio e sai do sistema, levando as ligações pela cascata; o
    evento ligado que some fica marcado ou sai pela regra de sempre. A ligação **não prende** evento
    ao sistema (`PresoAoEvento`, `sumico_ops.py:79-104`, não olha ensaio — e não passa a olhar).
  - _4c (ficha de acessórios)_: o link "Ficha de acessórios do show" que a 4c põe na tela do ensaio
    passa a ser um por evento servido (recado na seção 9). A frase da troca e o aviso ao
    Superadmin (Q5) passam a listar as partes: "a comissão passa de <vendedor>, R$ … (% da venda),
    para <responsável>, R$ … (5% do lucro)" — e, quando houver, "e <vendedor>, R$ … (acréscimo da
    página)". A 1e-Q1 (o repensar dos 5%) pode mudar tudo isso; o 2b constrói sobre o que o dono
    acabou de dizer.
- **Quem constrói o quê, e o que o 2b ajusta no que veio antes** _(13/10, sétima rodada — Q14 = A
  e Q15 = B)_:
  - _1b (noite 2)_ constrói o cancelamento do ensaio com o show (1c-Q3): "todo ensaio vivo do
    evento cancelado é cancelado", com o sino `evento.cancelado` à equipe de Ensaio quando havia
    ensaio (1b, seção 4, "Ensaio do show cancelado e aviso"). Até a noite 7 essa regra é **exata**:
    sem a tabela de ligação nenhum ensaio serve a dois eventos, então "todo ensaio do cancelado" e
    "todo ensaio que serve só a ele" são o mesmo conjunto — a 1b não precisa saber da Peça 3.
  - _1c (noite 3)_ constrói as recusas do cancelado — marcar ensaio e vincular ensaio a cancelado
    (`create_ensaio`, `link_ensaio_to_show`) — e o filtro que tira o cancelado da busca da agenda e
    o ensaio cancelado de "agendado" na Home do Ensaio. O 2b **reusa** tudo isso sem mudar: a
    ligação nova recusa o cancelado do mesmo jeito, a busca de "Serve também a" é a mesma busca
    filtrada, e `ensaios_do_evento` só lê ensaio vivo (`cancelled_at IS NULL`), como a 1c deixou a
    fila. Nada da 1c é reescrito.
  - _3b (noite 6)_ cria os dias de SHOW, cada um pedindo o seu ensaio (premissa 24 de lá); ~~com a
    Q19 = B, recomendada, nada muda lá~~ _(oitava rodada — Q19, regra nova)_ o código da 3b não muda
    (cada dia continua nascendo com "precisa ensaio" e o e-mail ao Ensaio), mas da noite 6 à 7 a fila
    cobra cada dia de SHOW à parte e o portal mostra o ensaio só no dia em que foi marcado — a regra
    de hoje. A partir da noite 7 o grupo de SHOW passa a ser lido pela regra "um só → todos;
    associados → cada um os seus" ("Vale para", acima): o ensaio único do grupo tira os outros dias
    da fila e aparece no portal de quem está em qualquer dia. Os ensaios marcados nesse intervalo
    seguem a premissa 43 (nada muda no que já se via).
  - _2b (noite 7)_ constrói a tabela, `ensaios_do_evento` (com a regra do grupo de vários dias),
    `ensaios_so_deste`, o "Vale para", a passagem da origem e os endpoints, e **ajusta**: (i) na 1b,
    a chamada "todo ensaio vivo do cancelado" vira `ensaios_so_deste(event)` — os que caem pelas
    regras de "Cancelar um dia do grupo" e de "Cancelar um dos eventos" —, a origem do que continua
    passa ao próximo vivo, e o sino `evento.cancelado` passa a sair também quando o ensaio só perdeu
    o evento ou o dia ("o ensaio de DD/MM continua para <evento ou dias>") — a condição de hoje é
    "algum ensaio foi cancelado"; (ii) na 239, a saída de SHOW (acima); (iii) na 302, o portal;
    (iv) na 303, `_delete_event`; _(oitava rodada)_ (v) na 3b, nada de código: a fila e o portal do
    grupo de SHOW passam a ler pela regra. Os cenários 11, 16c e 44 da 1b, o cenário do dia SHOW
    cancelado da 3b e o da troca de tipo do `verify_303` rodam de novo com esta entrega.
  - _Por que não mover a Peça 3 para antes_ (recomendação; a ordem é do dono): ela só começa a
    valer quando alguém liga um ensaio a um segundo evento, e até lá as regras da 1b e da 239 são
    exatas — subir antes não conserta nada que esteja errado, só antecipa a regra nova. Subir com a
    1b (noite 2, a mais pesada, ~258) ou antes dela obrigaria a 1b a nascer já sabendo da ligação.
    O preço de esperar é o caso de 26/06 (seis cópias de um ensaio) continuar por cópia até a noite
    7. Se você quiser antes, a Peça 3 vira item próprio logo depois da 1c (uma "noite 3½", ~23
    tarefas, com a tabela numa migration própria) e leva junto o ajuste (i) da 1b; a leitura do
    grupo do musical (Q16) fica no 2b, porque o grupo do musical só nasce na noite 7. A ordem A não
    muda com a recomendada. _(Oitava rodada: com a Q19 a leitura do grupo vale também para o grupo
    de SHOW da noite 6; se a Peça 3 subisse antes, a leitura do grupo e o "Vale para" iriam com ela
    — a regra do dono não depende do musical —, ~27 tarefas. A recomendação não muda.)_

**Bordas por classe de cenário** (crítica de completude, 02/10 — o desenho acima não as dizia)

- **Duas pessoas ao mesmo tempo.** Sem 1:1 (premissa 8), nada impede dois cliques — ou duas
  comerciais — de criarem o mesmo dia duas vezes: dois eventos na Agenda da empresa, duas equipes
  e dois e-mails ao Ensaio. A 273 fecha isso com o 1:1 antes do Google (`agenda_write.py:863-877`)
  e a 298 com a linha do formulário bloqueada até o commit (`:835-842`,
  `_guarda_formulario_da_criacao`, `:728-746`). Aqui (premissa 25): a criação do 1º dia bloqueia a
  linha de `educamanto_quotes` (`FOR UPDATE`, antes do `insert_event`) e recusa com 409 +
  `event_id` quando a mesma página já tem evento **vivo na mesma data**; os outros dias (Q1 = B)
  têm a guarda do endpoint dos dias da 3b (outro dia vivo do grupo na mesma data e hora). _(Sexta
  rodada: saiu o bloqueio do `PATCH …/educamanto`, que não existe mais com a Q2 = B.)_ O que **não**
  se fecha: quem está com a edição em bloco aberta de um evento enquanto outra pessoa lhe acrescenta
  vagas apaga, ao salvar, as vagas de elenco recém-criadas — `_reconcile_characters` remove toda
  vaga `character` cujo `role_id` não veio no formulário (`event_ops.py:279-284`; só a com convite
  aceito é protegida, `:286-290`). Já é assim com "+ Adicionar personagem"; vai para o `docs/05`.
- **A frase da troca de tipo tem mais ramos do que "de <responsável> para <vendedor>".** A linha
  de comissão só existe com venda, beneficiário que recebe comissão, evento não cancelado e não
  cortesia (`comissoes_ops.py:816-826`); e sem responsável configurado
  (`site_settings.educamanto_seller_id` nulo) "ser EducaManto" não muda nem quem recebe nem a
  conta (`:643-653, 669`). Em todos esses casos — **satélite** (a venda mora no principal),
  evento sem venda, cortesia, **cancelado**, responsável não configurado — o histórico registra
  só "Tipo do evento: X → Y", sem frase de dinheiro, e o aviso de antes de salvar (Q5 = B, só
  ao Superadmin) diz só a troca e as vagas e ensaios que ela mexe.
- **SHOW ⇄ EducaManto passa pelas regras do SHOW.** `aplicar_troca_de_tipo` devolve no primeiro
  ramo que casa (`event_ops.py:534-537`): o ramo novo de entrada em EducaManto tem de ser
  **composto** com `_sair_de_show`, não posto depois do `return`. Hoje SHOW → EDUCAMANTO rodaria
  `_sair_de_show` inteiro (`:445-501`): os ensaios já marcados **apagados, no Google também**
  (`:458-464`, `delete_ensaio`, `:1698-1718`), as duas vagas de som fora mesmo preenchidas e
  "precisa ensaio" desligado. Musical lançado como SHOW não é hipótese: o evento 181 (12/05, vindo
  do Google) é `(SHOW) UMA AVENTURA ANIMAL`. _(13/10, sexta rodada — **Q9 = A**: "os ensaios devem
  permanecer vinculados, porque tem tudo a ver".)_ Na saída de SHOW **para EducaManto**,
  `_sair_de_show` ganha o caminho que **não** apaga ensaio e **não** desliga "precisa ensaio" (o
  ramo de entrada em EducaManto o deixaria ligado de qualquer jeito, Q7 = B); ~~as duas vagas
  automáticas de som saem como hoje, mesmo preenchidas, e o aviso de antes de salvar (Q5 = B, só
  ao Superadmin) diz quais~~ _(13/10, sétima rodada — Q13 = C: a vaga paga do SHOW é também a do
  musical; ~~**Q20**, aberta, recomendada A~~ _oitava rodada, **Q20 = A**: "Fica, mas se precisa
  excluo manualmente"_: as duas vagas de som **ficam**, com quem está nelas e o cachê, e o aviso de
  antes de salvar diz que ficam; a que não servir é excluída à mão ~~; com a B só a paga fica; com
  a C saem como hoje, mesmo preenchidas~~)_. Nenhum ensaio sai do Google, nenhum aviso a ninguém. Para qualquer
  outro destino (SHOW → CORP, R&I…), a regra da 239 fica como está para as vagas de som e para o
  ensaio que serve só a ele; _(sétima rodada, Q15 = B)_ o ensaio que serve também a outro evento
  só perde o evento (Peça 3, "Saída de SHOW"). No sentido inverso,
  `_entrar_em_show` (`:423-442`) cria "Técnico de Som" já com o técnico padrão e a vaga de
  Presença — ~~que, com a Q6 = A e a Q13 = A, o musical já tem~~ _(sétima rodada, **Q13 = C**: o
  musical já tem a paga, com o fornecedor, e — quando o som é da Manto — a presença do técnico de
  som; `_ensure_sound_technician` acha as duas pelo nome e não duplica nem troca quem está nelas,
  `routes.py:2049-2072`; sem som da Manto, só a presença nasce)_ (acima, "Nome que colide") — e
  liga "precisa ensaio" **sem** e-mail.
- **Evento cancelado.** Nenhuma das duas edições recusa evento cancelado
  (`agenda_write.py:1054-1099` e o `PATCH` em bloco só olham o papel): a troca de tipo passa, a
  sincronização não cria nem recria linha (`comissoes_ops.py:820-822`) e o histórico leva só a
  troca. O sync **pula** cancelado (`routes.py:2204-2208`): a Q8 não o alcança. Criar dia do
  grupo a partir de um principal cancelado → 409 do endpoint dos dias da 3b (não se cria satélite
  de principal cancelado). Em toda conta de "evento vivo da página" (a guarda acima e a lista
  `eventos` do prefill) vivo = `cancelled_at IS NULL`, como na 273
  (`orcamento_evento_ops.py:318-325`). _(Segunda rodada de 06/10 — 1c-Q2 e 1c-Q4: o cancelado não
  aparece nas telas nem em lista de escolha; ver o que houve é função da página de
  Cancelamentos.)_ No histórico EducaManto o cancelado **não aparece** em "Ver evento" (era "com a
  marca 'cancelado', não some"): `eventos` só traz evento vivo, como o prefill. ~~No cartão do
  orçamento de um evento cancelado … os botões Vincular, Reaplicar, Desligar e "Criar o próximo
  dia" não aparecem, e o servidor continua recusando (409)~~ _(13/10, sexta rodada: com a Q2 = B e
  a Q1 = B esses botões não existem; a linha do orçamento EducaManto na aba Comercial é só
  leitura, e o "Criar este dia" da 3b não aparece no cancelado, com a recusa 409 do endpoint dos
  dias)_. A comissão do vendedor (Q4) do cancelado usa **a mesma função do retido da 1b**, com a
  coluna `educamanto_comissao_vendedor` como valor cheio: cai, ou fica proporcional ao retido
  (1b-Q2), na data original; trocado o vendedor do cancelado (1c-Q11 = C), passa ao novo, e o
  antigo devolve o que recebeu pela régua da 1b-Q16 (recado da 1b, sexta rodada; seção 9). ~~Se a tela do cancelado ainda aceita trocar o tipo é a
  **1c-Q7**, aberta, para todo cancelado (com a A, recomendada lá, a tela fica só para consulta e
  a troca é recusada com o motivo; com a B, só as ações listadas pelo dono são recusadas e a troca
  passa); o 2b segue a resposta.~~ _(13/10, 1c-Q7 = A com os dados de venda editáveis)_ **A troca
  de tipo no cancelado é recusada, com o motivo.** O dono: "dados de venda ainda devam poder ser
  editados, porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor
  não dar para mexer." O tipo não é dado de venda (valores e pagamentos): é o "resto". A recusa
  é a trava geral que a 1c põe na tela do cancelado — o 2b não escreve uma segunda; na tela, o
  campo do tipo aparece só para leitura, e o servidor responde 409 com o motivo. O que continua
  editável no cancelado EducaManto é o mesmo de todo cancelado: os valores da venda e os
  pagamentos (inclusive de multa), pela 1c e pela 1b. Se o 2b subir antes da trava da 1c, a troca
  passa como hoje até ela chegar, sem efeito em dinheiro (abaixo). Dinheiro, em todo caso, não muda: a 1b congela o beneficiário
  da comissão no ato do cancelamento (1b, seção 8), então a troca de tipo de um cancelado não
  troca quem recebe o retido.
- **Evento marcado "Sumiu do Google Agenda" (303).** _(Sexta rodada: saiu o `PATCH
  …/educamanto`, Q2 = B.)_ A troca de tipo em evento marcado não empurra nada à Agenda
  (`event_ops.py:644`), então a premissa 23 (desfazer quando o Google recusa) não se aplica a
  ele: a troca fica só no sistema e vai ao Google quando o Superadmin devolver o evento. O sync
  não enxerga o marcado, então a Q8 só volta a valer depois que ele reaparece. Excluir e cancelar
  continuam recusados com 409 `sumiu_do_google` (`agenda_write.py:508-548, 553-583`) — o 2b não
  mexe nisso. Criar dia do grupo com o principal marcado: o endpoint dos dias da 3b recusa com 409
  (3b, 4.2) — o mesmo para o musical.
- **Grupo (Q1 = B, sexta rodada).** Os dias nascem do 1º, que é sempre o **principal do grupo**:
  satélite não pode ser principal, nem ENSAIO, nem há grupo aninhado (`validar_agrupamento`,
  `group_ops.py:116-139`). O endpoint dos dias recusa satélite com 409 + `leader_id` (3b, 4.2) —
  uma regra só para os dois orçamentos. Cada dia que nasce satélite grava as duas linhas de
  histórico que `agrupar` grava (`group_ops.py:185-198`), no principal e nele. Hoje cancelar ou excluir o principal exige **desagrupar antes** (`cancel_ops.py:289-292`;
  `agenda_write.py:544-547`), e o dia desagrupado fica sem venda e sem vendedor (`desagrupar`,
  `group_ops.py:204-232`). _(Respostas de 06/10: a 1b-Q1 = C troca essa regra para o
  cancelamento — cancelar o principal cancela todos os dias juntos, e um ou alguns dias que não o
  principal se cancelam sem desagrupar, com devolução parcial que diminui a venda do principal;
  cancelar só o 1º dia, mantendo os outros, passa a venda ao dia vivo seguinte, que vira o
  principal, com os mesmos valores e datas, e cancela o antigo 1º dia como um dia qualquer, com a
  venda diminuindo (1b-Q5 = B, segunda rodada). É
  construído na 1b, e o 2b não toca `cancel_ops.py` _(sétima rodada: salvo a chamada dos ensaios
  do cancelado, que vira `ensaios_so_deste`, Q14 = A — seção 5)_. Com a Q1 = B todo musical de vários dias
  nasce agrupado e usa esse caminho. Excluir o principal continua pedindo desagrupar, mas o 1º dia do musical tem a
  venda e já não é excluível — `pode_excluir`, `cancel_ops.py:75-92`. Antes de a 1b subir vale a
  regra de hoje — seção 9.)_ Trocar o tipo de um **satélite** não muda comissão nenhuma: a linha
  é do principal e segue o título **dele**.
  - _O que a 1b-Q5 = B pede do 2b (segunda rodada de 06/10)._ (i) A ligação com a página fica
    em cada dia, como estava: o "passar a venda" da 1b leva os 14 campos comerciais
    (`SATELLITE_FIELDS_CLEARED`, `group_ops.py:47-52`, com o vínculo do orçamento **comum**,
    `orcamento_history_id`) e não pode levar nem apagar `educamanto_quote_id` e
    `educamanto_pagina`, que são de cada dia e ficam fora dessa lista (acima, "Ligação evento ↔
    orçamento") — o antigo 1º dia, cancelado, guarda a dele e sai das contas de "evento vivo da
    página". O "precisa ensaio" também não está na lista — com a Q7 = B todo dia já o tem.
    (ii) O novo principal passa a ser "o 1º dia": recriar a data cancelada é pelo "Criar este dia"
    da 3b, que parte dele (a guarda do dia duplicado só olha evento vivo). (iii) As linhas de
    comissão do responsável **e do vendedor** (Q4, sexta rodada) vão junto com a venda, com o
    mesmo valor e a mesma data (1b-Q5 = B, "mesmos valores e datas"); a coluna
    `educamanto_comissao_vendedor` é comercial e tem de entrar na lista do que a 1b passa (recado na
    seção 9). A regra da 109 regravaria o ciclo com o dia do novo principal a cada reprocesso
    (`comissoes_ops.py:845-846, 858`); por isso a passagem da 1b marcaria a linha para a data
    ficar (1b, Q5, "Consequência no plano") — _quinta rodada: só com a 1b-Q18 = B; com a A,
    recomendada lá, as duas vão à data do novo 1º dia_ _(revisão da oitava rodada: a 1b-Q18 saiu
    **A** na sexta rodada, "passa para o próximo mês mesmo" — as duas vão à data do novo 1º dia, sem
    marca)_. O mês da DRE e da Planilha do BV quando o
    dia seguinte cai noutro mês é a 1b-Q13, ~~aberta~~ _(13/10: parcial — "a data importante para a
    comissão segue sendo a data de venda"; passar a venda não muda data nem comissão, o que
    confirma o (iii); o mês da receita na DRE virou a confirmação **1b-Q15**, ~~aberta~~ _= A,
    quarta rodada: a DRE do mês do novo 1º dia_)_ — o 2b não mexe nisso. _(Conferência da segunda
    rodada: o texto dava "passa a valer da data do novo 1º dia", contra a resposta.)_ (iv) O
    "precisa ensaio" do antigo 1º dia cai com ele, como em todo dia cancelado ("como um dia
    qualquer", 1b-Q5); os outros dias já o têm (Q7 = B, sexta rodada). O ensaio que era **só**
    dele cai junto (1c-Q3); o que serve também aos outros dias — ~~com a **Q16** = A, todo ensaio de
    um dia do grupo~~ _oitava rodada, Q19: o ensaio único do grupo, os de "todos os dias" e os de "só
    estes dias" que pegam também outro dia_ — segue a **Q14** (_sétima rodada: **= A**_: continua
    para os dias que ficam, e a origem passa ao novo principal), com o sino à equipe de Ensaio
    dizendo que continua (seção 9, "1b-Q1 e 2a"). ~~Com a Q16 = A o ensaio do musical só cai quando
    cai o último dia vivo do grupo.~~ _(Oitava rodada.)_ O ensaio de "só estes dias" escolhido só
    para o antigo 1º dia cai com ele; o de "todos os dias" e o ensaio único só caem com o último dia
    vivo do grupo (Peça 3, "Cancelar um dia do grupo"). Vale para o grupo do musical e para o de
    SHOW da 3b.
- **Evento no passado.** A criação não recusa data passada (`routes.py:3236-3262`) e o aviso de
  "precisa ensaio" sai mesmo assim (`:3779-3780`) — só o convite de elenco tem a guarda "evento
  que já aconteceu não gera convite" (`casting_ops.py:556-558`). Lançar depois do fato um musical
  já realizado (o Jundiaí começa em 03/10; o orçamento 39 tem essa data) mandaria e-mail ao
  Ensaio sobre evento passado. Premissa 26: o e-mail automático da Q7 só sai para evento
  **futuro** (o flag liga sempre, como no SHOW — a fila do Ensaio só lista evento futuro,
  `dashboard_service.py:149-158`, então o flag num evento passado não cobra ninguém). As comissões
  EducaManto de evento passado — a do responsável e a do vendedor (Q4) — nascem com `payable_from`
  no passado (`comissoes_ops.py:845-846`): entram direto no ciclo aberto — é o comportamento certo,
  só precisa estar no verify. O prefill devolve a data do orçamento como está; quando ela já
  passou, o cartão avisa em vez de esconder.
- **Vazio e erro.** (a) Musical sem nenhum item marcado em "No evento vira" → a página dá só os
  técnicos e o ensemble: o relatório diz "este musical não tem item marcado como vaga", não cria
  em silêncio. (b) A soma dos itens de elenco **vivos** diferente do `num_personagens`
  **congelado** na página (o Superadmin mudou o musical depois do orçamento — premissa 4) → aviso
  no prefill e no relatório: "o musical mudou desde o orçamento: N no orçamento, M hoje". (c)
  `sessoes` incompatível com a página (`sessoes = 2` com `d2 = 0`, ou o inverso) → 400; ausente,
  é deduzido quando a página só tem um tipo de dia. Com a Q1 = B a lista de dias do Novo evento
  tem exatamente `d1` dias de 1 sessão e `d2` de 2: a tela não deixa sobrar nem faltar. `sessoes`
  **não é gravado** no evento: depois de criado, a equipe é do Casting (sem "Reaplicar", Q2 = B).
  (d) Mais eventos vivos do que os dias da página (`d1 + d2`) — uma segunda criação pela mesma
  página em outra data → aviso no prefill, sem bloquear (premissa 27). (e) Orçamento sem
  `event_date` → prefill com `date: null` e o Novo evento pede a data de cada dia.
- ~~**Reaplicar depois de renomear duplica.**~~ _(Sexta rodada: sem "Reaplicar equipe", Q2 = B — a
  borda e a premissa 28 saíram; renomear "Bonecos 3" para o nome do personagem, premissa 5,
  continua livre.)_
- **O que liga "precisa ensaio" fora da criação não manda e-mail.** Na entrada por troca de tipo
  (só o Superadmin, Q5 = B) o flag liga como na entrada em SHOW — sem e-mail (`_entrar_em_show`
  não chama `notify_ensaio_team`); a fila do Ensaio já lista o evento pelo flag
  (`dashboard_service.py:149-158`). E-mail só na criação, um por dia criado, em evento futuro.
- ~~**Com Q6 = B**, a tarefa "preencher a Presença"…~~ _(Sexta rodada — Q6 = A como presenças:
  as três presenças do musical são preenchidas pelo Casting, na lista de apoio, e cobradas nas
  tarefas dele — premissa 32 —; a tarefa "preencher a Presença" da equipe de Ensaio,
  `dashboard_service.py:184-196`, segue do SHOW — ~~_quem preenche é a **Q17**, aberta_~~ _sétima
  rodada: **Q17 = A**, o Casting_. ~~A vaga paga do fornecedor (Q13 = A) já nasce…~~ _Conferência
  da sexta rodada: com a Q13 = A recomendada (Gasto Extra) não há vaga paga pré-escalada e a 303
  não muda; só com a Q13 = C a vaga do fornecedor nasce preenchida e o 2b estende a ela o desconto
  da 303 (`sumico_ops.py:182-196`)._)_ _(13/10, sétima rodada — **Q13 = C**.)_ **A vaga paga do
  fornecedor nasce preenchida** com o talento padrão do SHOW, sem convite: no código de hoje ela
  contaria como "alguém escalado" para a 303 fora do SHOW (`preso_ao_evento` só a desconta em SHOW,
  `sumico_ops.py:188-195`), contra a resposta de 29–30/09 ("a vaga automática do técnico nunca
  conta"). O 2b estende o desconto ao evento EducaManto (tipo EducaManto pelo helper da peça 1).
  Na prática pesa pouco — todo dia do musical nasce com venda (o 1º) ou no grupo (os outros), e
  os dois prendem o evento —, mas é a regra que o dono deu. A vaga paga não entra nas tarefas de
  vaga aberta do Casting (já tem gente); sem cachê lançado, aparece onde a do SHOW aparece hoje.

**Escritas externas que o 2b alcança** (crítica de completude, 02/10 — constituição XIV). O 2b
**não cria** integração nova nem variável de ambiente; mas passa por cinco escritas que já
existem, e só duas têm trava de ambiente:

| Escrita | Onde | Quando o 2b a dispara | Trava no `manto_local` |
|---|---|---|---|
| criar evento na Agenda | `insert_event`, `agenda_write.py:880` | "Criar evento" (1º dia); os outros dias, pelo endpoint dos dias da 3b, que nasce **travado** pela `CALENDAR_SUPPRESS_EVENT_WRITES` (3b, 4.2) | 1º dia: **nenhuma** — dublê; outros dias: a trava da 3b |
| regravar título na Agenda | `_push_cabecalho_ao_google`, `event_ops.py:541-558` | toda troca de tipo; o desfazer da premissa 23 | **nenhuma** — dublê |
| e-mail à equipe de Ensaio | `notify_ensaio_team`, `event_ops.py:78-81` | criação de cada dia com "precisa ensaio" (Q7 = B, um por dia) | `_suppress_mail` (`config.py:100, 253`) |

_(13/10, sexta rodada.)_ Saíram três linhas: apagar ensaio na Agenda na troca SHOW → EDUCAMANTO
(Q9 = A: os ensaios ficam), o e-mail de remoção do sync no vínculo posterior (Q2 = B: não há
vínculo, e todo evento da página nasce `platform`) e o e-mail novo "o ensaio foi desmarcado" (era
da Q9 = E). A Peça 3 (ligar um ensaio a mais eventos) não escreve no Google nem manda e-mail. O
sino da Q8 = C ao Superadmin só escreve no banco. _(13/10, sétima rodada — Q14 = A e Q15 = B.)_
Entram duas escritas que já existem, por caminhos novos: **apagar ensaio na Agenda**
(`delete_ensaio`, `event_ops.py:1698-1718`) continua na saída de SHOW para outros tipos e no
cancelamento da 1b, agora só para o ensaio que serve **só** ao evento (o compartilhado não sai da
Agenda); e **regravar o título do ensaio na Agenda** (`update_event`, o de `update_ensaio`,
`event_ops.py:1664-1695`) quando a origem passa a outro evento (premissa 41). Nenhuma das duas tem
trava de ambiente: o dublê do verify cobre `delete_event` e passa a cobrir `update_event`. O sino da
1b à equipe de Ensaio ganha o caso "o ensaio continua para <evento>" — banco só. O verify chama `sync_events(items)` com a lista dublada —
a função recebe os itens, não busca a Agenda (`routes.py:2166`) — e dubla também o ViaCEP e o
Maps, que o sync consulta em evento novo e quando o endereço muda (`:2261-2265, 2310-2317`), como
o `verify_303.py` (`:500, 692-702`). Leitura do Google segue sem trava nenhuma (CLAUDE.md §4).

**Gêmeo Jinja e outros chamadores do núcleo** (crítica de completude, 02/10).
`_create_event_core` também é chamado pela criação Jinja (`routes.py:4035`, que calcula o seu
"precisa ensaio" em `:3910`) e direto pelo `verify_236.py` (`:122`): as três chaves novas se
leem com `data.get(...)` e a assinatura não muda. `update_event_core` e `update_event_basics` só
têm um chamador cada (`agenda_write.py:1022, 1099`) — o parâmetro novo `sincronizar_comissao` do
cabeçalho nasce opcional, como o do bloco. O recorte "só eventos EducaManto" do responsável
continua pelo título nos dois lados — API (`financeiro_read.py:91-97`) e Jinja
(`financeiro/routes.py:1448`): depois de uma troca de tipo o evento entra ou sai da lista dele
nos dois, sem código novo. Nenhuma rota Jinja viva mostra o seletor de tipo nem o cartão da
comissão (`BACKEND_PREFIXES`, `frontend/server.js:253-264`, não tem `/events` nem `/financeiro`).

**Contratos**

| Endpoint | Mudança | RBAC |
|---|---|---|
| `POST /api/events` | corpo aceita `educamanto_quote_id?: int`, `educamanto_pagina?: int` (0-based), `educamanto_sessoes?: 1 \| 2`; resposta ganha `relatorio_educamanto?`. _(Sexta rodada)_ A comissão do vendedor (Q4) e o teto com transporte (Q3) são lidos da página **no servidor**, nunca do corpo; _(sétima rodada, Q13 = C)_ o mesmo para a vaga paga do fornecedor e o teto dela (Q18) | inalterado: `_CAN_CREATE` (Comercial, Superadmin); 403 para os outros |
| `GET /api/educamanto/historico/<id>/evento-prefill?pagina=N` (novo) | `{quote_id, pagina, musical_name, titulo, date, fora_sp, km_ida, d1, d2, num_ensaios, valores: {sem_nota, com_nota, a_vista_sem_nota, a_vista_com_nota}, vagas: [{rotulo, role_type, quantidade}], eventos: [{id, title, start_at}]}` — **sem teto e sem custo** no payload | Comercial e Superadmin; Ensaio e Revendedor (que usam a calculadora) recebem 403 |
| ~~`PATCH /api/events/<id>/educamanto` (novo, Q2)~~ | _(sexta rodada: saiu com a Q2 = B)_ | — |
| `POST /api/events/<id>/dias-adicionais` (da 3b) _(sexta rodada, Q1 = B)_ | corpo ganha `educamanto?: {pagina: int, sessoes: 1 \| 2}` — a ponta do EducaManto: equipe e teto do dia pela página do principal, sem `dias_adicionais` do orçamento comum; resposta ganha `relatorio_educamanto?` | o da 3b: `_can_create_event` (Comercial, Superadmin), 403; 404; 409 satélite (`leader_id`), cancelado, marcado pela 303, ENSAIO, dia vivo na mesma data e hora; 400 sessões incompatíveis com a página |
| `PATCH /api/events/<id>` e `/basico` | sem campo novo; `warnings` pode trazer a frase da troca de/para EducaManto; _(sexta rodada, Q5 = B)_ **403** com o motivo quando quem não é Superadmin troca de/para EducaManto | inalterado para o resto; a troca de/para EducaManto, só Superadmin |
| `GET /api/events/<id>` | `kpi.beneficiario?: string` e _(sexta rodada)_ `kpi.comissao_partes?: [{parte, nome, valor}]`; `venda.educamanto?: {quote_id, pagina, musical_name} \| null` (só Comercial e Superadmin; os outros recebem `tem_educamanto: bool`, como `tem_orcamento`, `agenda_read.py:981-986`); `venda.comissao_vendedor_edu?: number`; na tela do ensaio, `serve_tambem_a?: [{id, title, start_at}]` (Peça 3) e, _oitava rodada_, `vale_para?: "todos" \| [{id, title, start_at}]` e `dias_do_grupo?: [{id, title, start_at}]` quando o pai está num grupo de vários dias | inalterado |
| `POST /api/ensaios/<id>/eventos` e `DELETE /api/ensaios/<id>/eventos/<event_id>` (novos, Peça 3) | liga ou desliga um evento a mais ao ensaio; resposta = detalhe do ensaio | `_can_ensaio` (Ensaio, Casting, Superadmin), 403 para os outros; 404 ensaio ou evento inexistente; 409 com o motivo (ENSAIO, a origem, cancelado, já ligado; _oitava rodada_: dia do mesmo grupo de vários dias — vai pelo "Vale para") — ~~e, com a Q15 = A, fora do EducaManto~~ _(sétima rodada, Q15 = B: sem recusa por tipo)_ |
| `POST /api/events/<id>/ensaios` (marcar ensaio, `agenda_write.py:1978-2016`) — _oitava rodada, Q19 e Q21_ | corpo aceita `vale_para?: "todos" \| [event_id…]` (dias vivos do mesmo grupo de vários dias); com a Q21 = C _(nona rodada)_, num grupo que já tem ensaio, ausente → 400 "diga para quais dias vale" (o primeiro do grupo nasce "todos"); fora de grupo de vários dias o campo é ignorado. Resposta ganha `efeito_vale_para?: [str]` (o que muda para os outros ensaios do grupo) | inalterado: `_can_ensaio`; 400 dia fora do grupo ou cancelado |
| `PUT /api/ensaios/<id>/dias` (novo, oitava rodada) | `{vale_para: "todos" \| [event_id…]}`: troca a escolha; `simular?: true` devolve só a prévia ("o ensaio de DD/MM deixa de valer para o 4º dia", "fica sem nenhum dia") sem gravar; resposta = detalhe do ensaio | `_can_ensaio` (Ensaio, Casting, Superadmin), 403; 404; 409 o pai não está em grupo de vários dias, o grupo tem um ensaio só (ele vale para todos — Q19), dia de outro grupo, dia cancelado |
| `GET /api/educamanto/historico` | cada entrada ganha `eventos?: [{id, title}]` — só evento vivo; o cancelado não vem (1c-Q4, segunda rodada de 06/10) | inalterado (`_require_use`) |
| `POST /api/educamanto/musicals` e `PATCH …/musicals/<id>` (`educamanto_write.py:52, 66`) | item aceita `gera_vaga?: "elenco" \| "apoio" \| null`; `GET …/musicals/<id>` devolve o campo | inalterado (`_CAN_MANAGE` = Superadmin, `:26`) |

Todos os campos novos nascem opcionais no TypeScript e neutros quando ausentes (o frontend sobe
separado no Render).

**Papéis — quem vê, quem edita e o que deve falhar** (crítica de completude, 02/10; Princípio
XIII). A tabela de contratos só dizia o gate de cada endpoint; faltava a leitura por papel.

| Papel | Vê de novo | Faz de novo | Deve falhar |
|---|---|---|---|
| Superadmin | tudo: a linha do orçamento EducaManto, teto e conta das vagas, `kpi.beneficiario` e as duas partes da comissão, histórico do evento com a frase da troca, o sino da troca pelo Google (Q8 = C) | tudo; é o único que grava `gera_vaga` e o **único que troca o tipo de/para EducaManto** (Q5 = B) | — |
| Comercial | a linha do orçamento (`venda.educamanto`), prefill sem custo, a comissão do vendedor do evento (`venda.comissao_vendedor_edu`); o campo do tipo travado, com o motivo, no evento EducaManto | cria o evento da página com todos os dias (Q1 = B) | gravar `gera_vaga` → 403; trocar o tipo de/para EducaManto → **403** (Q5 = B); nenhum payload novo traz custo nem teto |
| Financeiro | `kpi.beneficiario` e as duas partes; `tem_educamanto` (sem os dados do orçamento) | nada: não cria evento nem troca tipo (`_can_create_event`) | `POST /api/events`, `PATCH …/basico`, os dias, prefill → 403 |
| Casting | as vagas por função na aba Casting, sem teto; as três presenças do musical como vagas a preencher (premissa 32; Q17 = A); _(sétima rodada)_ a vaga paga "Técnico de Som" já com o fornecedor | o de hoje: escala, lança cachê até o teto, renomeia e apaga vaga; preenche as presenças (sem valor); lança o cachê do fornecedor na vaga paga até o teto (Q18 = A), como no SHOW; liga um ensaio a mais eventos de qualquer tipo (Peça 3, gate do ensaio, Q15 = B) e escolhe o "Vale para" do ensaio no grupo de vários dias (Q19) | prefill e os dias → 403 |
| Figurino | as vagas de elenco na aba Figurino, sem ficha (premissa 18) | o de hoje | prefill, os dias, a ligação de ensaio e o "Vale para" → 403 |
| Ensaio (é o papel do responsável EducaManto) | `eventos` no histórico EducaManto; todo dia do musical na fila do Ensaio (Q7 = B); "Serve também a" na tela do ensaio | calcula orçamento, como hoje; liga e desliga um ensaio a mais eventos (Peça 3); _oitava rodada_: escolhe para quais dias do grupo o ensaio vale, ao marcar e na tela do ensaio (Q19; Q21 = C) | prefill, `POST /api/events`, os dias → 403 |
| Revendedor EducaManto | `eventos` no histórico (ele já abre agenda e evento) | calcula, como hoje | os mesmos 403 e a ligação de ensaio → 403 — e aqui o gate da view é a **única** barreira: o prefill e os dias ficam dentro dos prefixos liberados ao perfil restrito (`/api/events`, `/api/educamanto`; `_REVENDEDOR_ALLOWED_API`, `app/__init__.py:55`); `/api/ensaios` não está na lista, e o perfil puro cai no redirecionamento antes da view — o verify confere que a resposta é recusa, não 200 com HTML |
| Marketing, Artista 3D | nada (presente 3D é só de SHOW: `agenda_read.py:870`, `impressoes3d_write.py:136`) | — | 403 nos endpoints novos |
| Talento, no portal | o nome da vaga ("Bonecos 3") onde hoje lê o personagem; _(Peça 3)_ o ensaio compartilhado em "Antes do evento" de cada evento a que serve; _(oitava rodada, Q19)_ no grupo de vários dias, o ensaio que vale para o dia em que está escalado — o único do grupo em todos os dias; com vários, só os do dia dele | — | não há rota nova no portal |
| Público, sem sessão | nada | — | 401 nos endpoints novos |

O botão "Criar evento" do histórico **não** pode ser decidido pelo React lendo o papel
(Princípio XIII, "o frontend nunca decide RBAC"): `GET /api/educamanto/historico` ganha
`pode_criar_evento?: bool`; o campo do tipo travado à Comercial vem de uma flag do servidor
(`pode_trocar_educamanto?: bool` no detalhe), não do papel lido no React. A leitura
respeita o "ver como" (`_role_flags(user, impersonate)`); os gates de escrita usam o papel real.
Linha nova para os dois endpoints na tabela de gates do `docs/01` §4.3 (portão de qualidade).

**O que a tabela de contratos ainda não tinha** (crítica de completude, 02/10 — tudo opcional):

| Onde | Campo ou resposta | De onde vem |
|---|---|---|
| Os outros dias (Q1 = B, sexta rodada) | **um mecanismo só para os dois itens**: o `POST /api/events/<id>/dias-adicionais` da 3b, com a ponta `educamanto` no corpo (tabela acima). _(Era "Criar o próximo dia", Q1 = A, que não tinha contrato; a alternativa de uma chave `satelite_de` no `POST /api/events` saiu: a 3b sobe antes, na ordem A, e o endpoint já existe.)_ | Q1 = B; `ENCAVALAMENTO.md` 5.3, ponto 9 |
| `POST /api/events` | 409 + `event_id` (mesma página, mesma data); 400 (`educamanto_sessoes` incompatível com a página) | premissa 25 e "Bordas" |
| `GET …/evento-prefill` | `avisos?: [str]` (musical sem item marcado, musical alterado desde o orçamento, mais eventos do que dias) | "Bordas", vazio e erro |
| `GET …/evento-prefill` _(06/10; sexta rodada)_ | `comissao_vendedor?: number` (o acréscimo efetivo da página, em R$ — a comissão do vendedor, Q4 = B com a 1e-Q7 = B; não é custo — a calculadora o mostra a todos os papéis que a usam) | Q4 |
| ~~`PATCH …/educamanto` com `simular`; `venda.comissao_beneficiario`; `venda.educamanto.bv_da_pagina`~~ | _(sexta rodada: saíram — o `PATCH` com a Q2 = B; o nome de quem recebe para o diálogo da Comercial com a Q5 = B, que tira a troca dela; o BV do vínculo com a Q2 = B e a Q4 = B)_ | — |
| `GET /api/educamanto/historico` | `pode_criar_evento?: bool`. _(Segunda rodada de 06/10: saiu `cancelado?: bool` de `eventos` — o cancelado não vem na lista, 1c-Q4.)_ | Princípio XIII; evento cancelado |

### Frontend interno

- **Tipo**: opção "EDUCAMANTO — EducaManto (musical)" em `DadosEventoBlock.tsx:99-105` (Novo
  evento e edição em bloco) e em `ResumoSection.tsx:13-18` (cabeçalho); rótulo "EducaManto" e
  cor própria em `EventHeader.tsx:50-57` e `lib/eventCategory.ts:21-48` (com o apelido `EDU`).
- **Histórico EducaManto** (`EducaMantoHistoricoPage.tsx`): em cada página do orçamento v2, no
  diálogo "Ver", botão "Criar evento" → `/events/new?educamanto_quote_id=39&pagina=0`, visível só
  a Comercial e Superadmin; se a página já tem evento, a lista "Ver evento" — só os vivos: o dia
  cancelado não aparece (1c-Q4, segunda rodada de 06/10; o que houve se vê na página de
  Cancelamentos).
- **Novo evento** (`EventCreatePage.tsx`): com os parâmetros acima, busca o prefill e preenche
  tipo (EDUCAMANTO, travado enquanto a página estiver no formulário), título, data, valor de
  venda e "Emitir nota" (Q4 = B), e mostra um cartão "Equipe do musical" com a prévia das vagas
  (as de elenco e apoio e as três presenças sem valor — Q6; ~~_sexta rodada, conferência: com a
  Q13 = A a linha "o fornecedor dos técnicos é pago por Gasto Extra do evento"_~~ _sétima rodada,
  **Q13 = C**: e a vaga paga "Técnico de Som — fornecedor dos técnicos, já escalado", uma por
  dia, sem o teto — quem não é Superadmin não vê teto_) e a
  comissão do vendedor da página ("Comissão do vendedor: R$ 1.500,00 — o acréscimo do orçamento,
  paga no dia 5 do mês seguinte ao evento"; zero = "sem comissão de vendedor"). O bloco
  "Personagens e equipe" continua aberto para acréscimos à mão; "Gerar título automaticamente"
  (`ElencoBlock.tsx:181-190`) não roda sozinho — o título do EducaManto é o nome do musical. _(Sexta
  rodada: saíram o cartão do BV com PIX da antiga E/C e o alerta da antiga D — o acréscimo é
  comissão do vendedor, não BV.)_
- **Vários dias** _(13/10, sexta rodada — Q1 = B)_: o cartão "Equipe do musical" ganha a lista
  "Dias do musical", com uma linha por dia que a página vendeu (`d1 + d2`), cada uma com data,
  início e fim e, quando a página tem os dois tipos de dia, as sessões daquele dia (a soma bate
  com `d1` e `d2`, a tela não deixa sobrar nem faltar); o 1º dia é o do formulário. Ao salvar, o
  1º dia nasce com a venda e os outros nascem em seguida, **na fase 2 que a tela já tem**, uma
  chamada ao endpoint dos dias da 3b por dia, em sequência, cada um já satélite do 1º e sem valor;
  dia que falha fica na lista com "tentar de novo" (o `PendingAttachmentsPanel`, como na 3b). É o
  mesmo card "Dias adicionais" da 3b, alimentado pela página do musical (a ponta do EducaManto).
  _(O "sem valor de venda" que o `POST /api/events` não aceitava — `_validate_event_core`,
  `routes.py:3258-3262` — não pesa: os dias seguintes não passam por ele, passam pelo endpoint da
  3b, que valida com `satelite=True`.)_
- **Tela do evento** _(sexta rodada — Q2 = B)_: ~~cartão "Orçamento EducaManto" com Vincular,
  Reaplicar e Desligar~~ — a aba Comercial mostra só a linha de leitura "Do orçamento EducaManto
  #39, página 1 — <musical>" com o link para o histórico, e a lista de dias da 3b ("Dias deste
  orçamento", com "Criar este dia" para o dia que falhou) no principal; no cancelado, sem ação. O
  cartão "Comissão" mostra as duas partes no EducaManto (Q4). Na tela do **ensaio**: "Serve
  também a", com a lista, o adicionar e o remover (Peça 3); _(oitava rodada, Q19)_ quando o pai
  está num grupo de vários dias, "Vale para: todos os dias do grupo / só estes dias", com os dias
  vivos do grupo para marcar e a prévia do que muda para os outros ensaios do grupo (`PUT
  …/dias` com `simular`) antes de salvar. No formulário de **marcar ensaio** num grupo que já tem
  outro, a mesma escolha, obrigatória (Q21 = C, _nona rodada_: sem opção pré-escolhida, não salva
  sem ela; o primeiro ensaio do grupo não mostra a escolha e nasce "todos os dias").
- **Confirmação da troca de tipo** _(sexta rodada — Q5 = B)_: só o Superadmin troca de/para
  EducaManto; na tela da Comercial o campo do tipo do evento EducaManto aparece travado, com o
  motivo ("Só o Superadmin troca o tipo de ou para EducaManto"), e a opção EDUCAMANTO não aparece
  na edição de evento de outro tipo (a flag `pode_trocar_educamanto` vem do servidor). Ao
  Superadmin, diálogo antes de enviar — "Este evento deixa de ser EducaManto: a comissão deixa de
  ser de <responsável> (e de <vendedor>, o acréscimo) e passa a <vendedor>"; vagas e ensaios que a
  troca mexe (Q9 = A: nenhum ensaio sai; ~~_sétima rodada_: as vagas de som pela Q20 — com a A,
  recomendada, nenhuma sai~~ _oitava rodada, **Q20 = A**: nenhuma vaga de som sai — o diálogo diz
  "a vaga paga 'Técnico de Som' e a 'Técnico de Som (Presença)' ficam; exclua à mão a que não
  servir"_) — com os nomes de `kpi`. Os valores chegam no aviso
  depois de salvar e ficam no histórico. _(Saiu `venda.comissao_beneficiario`, que existia para o
  diálogo da Comercial.)_ _(Sétima rodada, Q15 = B.)_ Na saída de SHOW para outro tipo, o aviso da
  tela (o da 239) separa o ensaio apagado do que só perdeu o evento e continua para outro.
- **Cadastro do musical** (`EducaMantoMusicalFormPage.tsx`): coluna "No evento vira" em cada
  item (— / vaga de elenco / vaga de apoio).
- **Janela do deploy** (crítica de completude, 02/10): backend e frontend sobem separados e não
  há como ordenar (~1 min cada). "Campos opcionais" cobre o bundle **antigo** com o backend novo;
  faltava o inverso. Bundle novo com backend antigo: `POST /api/events` ignora as chaves que não
  conhece (`_build_create_event_data`, `agenda_write.py:748-817`) e devolve 201 — o evento
  nasceria **sem equipe e sem ligação, em silêncio**. A tela de sucesso confere
  `relatorio_educamanto` na resposta e, ausente, avisa "a equipe do musical não foi criada —
  avise o Casting para montar as vagas à mão" (sem vínculo posterior, Q2 = B, não há botão que
  conserte depois — o deploy à noite, sem ninguém criando, é a defesa principal). Prefill, os dias
  e a ligação de ensaio em 404 viram "sistema atualizando, tente em um minuto", não tela branca. O
  cartão novo e as chaves novas do detalhe tratam ausência (`undefined`) como "não mostrar" — foi
  um painel sem essa defesa que derrubou a tela do evento inteira numa janela de deploy
  (`docs/decisoes/PARADA_REMOCAO_JINJA.md:49`, commit `16f6f1a`).
- **Estados que as telas novas precisam ter** (Princípio V): carregando, vazio e erro no cartão
  "Equipe do musical" (prefill; orçamento no formato antigo aparece desabilitado, com o motivo) e
  em "Serve também a" (busca sem resultado); botões desabilitados enquanto a requisição corre (é a
  primeira defesa contra o clique duplo — a segunda é a premissa 25); o 409 da premissa 25 vira
  "esse dia já existe — abrir o evento".

### Portal ou público

Nenhuma tela do portal muda. O artista escalado numa vaga "Bonecos 3" vê esse nome onde hoje vê
o personagem; o convite e o portal já tratam `character_name` como texto. Quem está numa
presença (Q6) não é convidado e não vê o evento no portal, como a presença do SHOW hoje.
_(13/10, sexta rodada — Peça 3.)_ **O backend do portal muda**: "Antes do evento"
(`_antes_do_evento`, `portal_ops.py:183-242`, feature 302) passa a buscar os ensaios por
`ensaios_do_evento` — pai **ou** ligação (e, com a Q16 = A, o grupo) —, ainda numa consulta só; o
payload `before_event` não muda de forma, só passa a trazer o ensaio compartilhado no cartão de
cada evento a que ele serve. _(Sétima rodada.)_ Com a Q15 = B isso vale para o SHOW também (o
artista escalado num SHOW ligado a um ensaio de outro evento passa a vê-lo); ~~com a Q16 = A, o grupo
lido como um só é o do musical (o SHOW de vários dias segue a Q19)~~ _(oitava rodada, Q19)_ no grupo
de vários dias — do musical, de SHOW da 3b ou feito à mão — o cartão de cada dia mostra o ensaio que
vale para aquele dia: o único do grupo em todos os dias; com vários, os de "todos os dias" nos dias
que nenhum "só estes dias" pegou e cada "só estes dias" nos seus. Dia sem nenhum ensaio que valha
para ele não mostra ensaio. A regra de hoje do portal fica: só ensaio futuro (`portal_ops.py:197,
224`) — o ensaio único já realizado continua valendo para o grupo na fila (o dia não volta a "sem
ensaio" porque o ensaio passou), só sai do "Antes do evento". O fornecedor dos técnicos, na
vaga paga sem convite (Q13 = C), fica no portal como fica no SHOW hoje.

_(Crítica de completude, 02/10; sexta rodada.)_ **Mobile (Princípio X)**: nenhum arquivo de tela
do portal nem da vitrine é tocado (`grep` de `event_type` em `frontend/apps/portal` e
`frontend/apps/public`: zero), mas o **conteúdo** do bloco "Antes do evento" muda — o portão
"viewport mobile" se aplica ao cartão do evento no portal com um ensaio compartilhado (conferir em
375 px). O limite que o musical de vários dias tornava visível — o ensaio só no cartão do evento
pai, então quem só está no 2º ou no 3º dia não o via — **deixa de existir** com a Peça 3 e a Q16 =
A ~~; com a Q16 = B, só para os dias que a equipe de Ensaio ligar~~ _(sétima rodada: Q16 = A)_
_(oitava rodada: e a Q19 — com vários ensaios, cada dia vê os seus; o portão mobile confere também
o cartão de um 2º dia com o ensaio de "só estes dias")_.

### Docs

`docs/01` (colunas novas, a tabela `ensaio_eventos`, contratos, `EVENT_TYPE_EDUCAMANTO`),
`docs/02` (Novo evento com os dias do musical, histórico EducaManto, cadastro do musical, a linha
do orçamento e o cartão "Comissão" na aba Comercial, "Serve também a" e, _oitava rodada_, "Vale
para" na tela do ensaio e no marcar ensaio),
`docs/03` (entrada da feature), `docs/04` (fluxo "orçamento EducaManto → evento", a regra "sair de
EducaManto muda a comissão", a comissão do vendedor no EducaManto, a presença generalizada, o
ensaio de mais de um evento e, _oitava rodada_, a regra do ensaio no grupo de vários dias), `docs/05` (dívidas: ensaio com título fora do padrão; itens
congelados no snapshot).

_(Crítica de completude, 02/10 — o que a lista acima não dizia.)_

- **`docs/01`, ponto a ponto**: a linha de `calendar_events` (`:221`, que lista os tipos
  `SHOW`/`CORP`/`R&I`/`ENSAIO…` sem `EDUCAMANTO`); _(sexta rodada)_ as cinco colunas novas
  (`gera_vaga`, as três de `calendar_events`, `commission_payments.parte`) e a tabela
  `ensaio_eventos`; os endpoints novos (prefill, ligação de ensaio) e a ponta `educamanto` do
  endpoint dos dias na tabela de gates do §4.3 (portão de qualidade), com a trava "só Superadmin"
  da troca de/para EducaManto no `PATCH`; os campos `kpi.comissao_partes`,
  `venda.comissao_vendedor_edu` e `serve_tambem_a`.
- **Textos que mentem hoje, no caminho desta entrega** (corrigir ao tocar):
  - `docs/04:286` — "5% (`EDUCAMANTO_COMMISSION_RATE`, `:30`)": desde a 223 a taxa vem de
    `site_settings.educamanto_commission_rate` e a constante é só o piso (`docs/01:592-595` diz
    certo; `_educamanto_commission_rate`, `comissoes_ops.py:584-587`; o `docs/04` não cita a
    configuração em lugar nenhum). A frase nova do aviso da troca usa a taxa de verdade
    _(13/10, quarta rodada: a que valia na data de venda do evento, 1e-Q2 — a peça é da 1e)_
    _(conferência da quarta rodada: a do vendedor; a EducaManto, a que a 1e fixar — ~~hoje a da
    configuração do dia, premissa 20 da 1e~~ _costura de 13/10, quarta rodada_: a da data de
    venda com a 1e-Q6 = A, a do dia com a B; a 1e-Q6 está aberta)_ _(quinta rodada: a 1e-Q6 saiu
    com regra nova, sobre a data de realização, sem falar da taxa — a EducaManto fica a do dia
    até o repensar, como a 1e a lê)_.
  - `docs/01:1595` — "gestão: `COMERCIAL`, `SUPERADMIN`" para `_require_manage()`: gravar
    musical é só Superadmin (`educamanto_write.py:26`); a Comercial apenas **vê** a gestão
    (`_CAN_VER_GESTAO`, `educamanto_read.py:25`). É o gate que protege `gera_vaga`.
  - o cartão "Comissão" com o nome do vendedor em evento EducaManto (2.1) — já no desenho.
- **`docs/04`**: além do fluxo novo, a invariante "sair de SHOW apaga ensaio e vagas de som"
  ganha a exceção da Q9 = A (para EducaManto os ensaios e o "precisa ensaio" ficam — _sétima
  rodada_: e as vagas de som — _oitava rodada_: Q20 = A, ficam com quem está nelas, e a que não
  servir se exclui à mão) e, _sétima rodada, Q15 = B_, a de todo destino: o
  ensaio que serve também a outro evento não é apagado, só perde o evento; "o ensaio do show
  cancelado cai junto" vira "cai quando cai o último evento a que serve" (Q14 = A); "o técnico do
  SHOW é a vaga paga 'Técnico de Som'" vale também para o EducaManto (Q13 = C); a invariante
  "a presença é a vaga 'Técnico de Som (Presença)'" vira "toda vaga de apoio terminada em
  '(Presença)'" (Q6); a invariante "um ensaio, um pai" ganha a ligação (Peça 3) e, _oitava
  rodada_, a regra do grupo de vários dias ("um ensaio só vale para todos os dias; vários, cada um
  os seus" — Q19; e, _nona rodada_, Q21 = C: o primeiro vale para todos sem pergunta, a partir do
  segundo a equipe escolhe ao marcar); e "o histórico
  do evento só o Superadmin lê" entra ao lado da regra do aviso (premissa 29).
- **`docs/05`, dívidas que esta entrega cria ou torna visíveis**: `sessoes` do dia não é gravado
  no evento; a edição em bloco aberta apaga vagas criadas depois de carregada; ~~o ensaio só
  aparece no portal para quem está no 1º dia~~ _(sexta rodada: a Peça 3 resolve)_; a falha da
  criação da equipe na janela do deploy não tem conserto pela tela (sem vínculo posterior, Q2 =
  B). _(06/10: saiu desta lista "cancelar musical de N
  dias exige desagrupar N−1 vezes" — a 1b-Q1 = C tira essa regra na 1b; só volta a ser dívida,
  até a 1b subir, se o 2b subir antes dela.)_
  As escritas na Agenda sem trava de ambiente **já são** a dívida 69 (`docs/05:491`, registrada
  na 303) — o 2b não a quita nem a agrava, só depende do dublê.
- **`docs/00`**: não muda (sem papel novo, sem convenção nova, sem topologia).
- **Fora de `docs/00–05`** (quem consolida): `DUVIDAS.md` e `ENCAVALAMENTO.md` contam 8 dúvidas
  e "G (~62)" para o 2b — agora são 9 (Q9) e ~84 tarefas (seção 10); ~86 com as respostas de
  06/10, que também reescreveram a Q4 (opções D e E novas); depois da conferência de 06/10 são
  **10** dúvidas (Q10 nova), a Q4 recomenda a **E** e a Q9 tem a opção D — ~97 tarefas com as
  recomendadas (seção 10); na segunda rodada a Q9 ganhou a opção E, e a conferência dela somou o
  alerta do BV no vínculo: **~98**. _(Sexta rodada)_ Q1–Q9 respondidas; **seis** abertas novas
  (Q11–Q16) — _sete com a Q17 da conferência_; **~118** tarefas com as recomendadas; migration de cinco colunas e uma tabela.
  _(13/10, sétima rodada)_ Q11–Q17 respondidas (e a 1e-Q9 = A); **três** abertas novas (Q18–Q20);
  **~125** tarefas com as recomendadas (seção 10); migration igual. _(13/10, oitava rodada)_
  Q18–Q20 respondidas (Q18 = A, Q19 regra nova, Q20 = A); **uma** aberta nova (Q21); **~129**
  tarefas com a recomendada (seção 10); migration igual (o "Vale para" mora na tabela
  `ensaio_eventos`, premissa 43). _(14/10, nona rodada)_ Q21 = C, a recomendada; **nenhuma**
  aberta; **~129** tarefas (seção 10, sem mudança); migration igual.

### O que NÃO fazer, e por quê

- **Não** trocar `is_educamanto` para ler `event_type`: é regra da 109 (FR-001) e fonte única da
  comissão em seis pontos; título e tipo andam juntos pelo `build_gc_title` e não há divergência
  no espelho (seção 3, A).
- **Não** generalizar `orcamento_evento_ops.py` para os dois orçamentos: os snapshots não têm
  nada em comum (duração × sessão/dia, performers × itens) e a regra 1:1 é oposta. Módulo irmão,
  mesmas garantias.
- **Não** consertar o Jundiaí (1321–1323) nem o 354 por script: é do dono, à mão (PLANO, "O que
  é do dono"), e com a Q2 = B não há botão que os ligue ao orçamento depois — continuam à mão.
- **Não** criar eventos de ensaio automaticamente (o orçamento sabe quantos, não quando) nem
  mexer nos 1247/1248 — nem ligar ensaio a evento sozinho: a Peça 3 é ação da equipe de Ensaio
  (com a Q16 = A, o grupo é **lido** como um só, sem gravar ligação — _oitava rodada, Q19_: quando
  o ensaio é o único do grupo ou vale para "todos os dias"; o "só estes dias" é escolha da equipe).
  E **não** adivinhar a que dias um ensaio vale pela data ou pelo elenco (o ensaio de véspera do 4º
  dia "é do 4º dia"): quem diz é a equipe (Q19: "marcados **e associados**"; Q21 = C: a tela pergunta ao marcar).
- **Não** copiar o ensaio para servir a outro evento (o que se faz hoje, seção 3, I), nem tirar
  o pai único (`parent_event_id`) dos ensaios: a Peça 3 só acrescenta.
- **Não** lançar o pagamento do fornecedor dos técnicos como Gasto Extra (Q13 = C, sétima rodada:
  "não… é como se fosse uma pessoa escalada"), nem dar valor às presenças (Q6): o que ele recebe
  vai na vaga paga, e é isso que baixa os 5%. E **não** pôr Gasto Extra na conta dos 5% — o dono
  confirmou a regra de hoje.
- **Não** tratar o acréscimo do vendedor como BV (Q4 = B, sexta rodada): não vira
  `event_acrescimos`, não pede PIX, não entra no custo de canal da 6b.
- **Não** ensinar o sync a criar equipe em evento EducaManto vindo do Google: o Google não sabe
  qual orçamento foi vendido, e mais um ponto de escrita automática em `sync_events` é o risco
  transversal que a 303 acabou de fechar.
- **Não** tocar o gêmeo Jinja do formulário (`app/templates/event_create.html:238`): `/events`
  não passa pelo `server.js`.
- **Não** mandar custo de item nem teto no prefill: custos do musical são só do Superadmin
  (235, FR-028).

## 5. Arquivos a tocar

**Backend**

- `app/constants.py` — `EVENT_TYPE_EDUCAMANTO` e o helper do tipo.
- `app/models.py` — `EducaMantoMusicalItem.gera_vaga` (+ `to_dict`, `:1485-1495`);
  `CalendarEvent.educamanto_quote_id`, `educamanto_pagina` e _(sexta rodada)_
  `educamanto_comissao_vendedor`; `CommissionPayment.parte`; o modelo `EnsaioEvento` (tabela
  `ensaio_eventos`, Peça 3).
- `migrations/versions/<nova>.py` — escrita à mão: uma coluna em `educamanto_musical_items` com
  preenchimento pelos nomes de hoje; três colunas nullable (uma com FK) em `calendar_events`; uma
  em `commission_payments`; a tabela `ensaio_eventos` (seção 10).
- `app/calendar/educamanto_evento_ops.py` — **novo**: `vagas_da_pagina` (com o adicional de
  transporte por pessoa, Q3), `aplicar_equipe_educamanto`, `prefill_da_pagina`,
  `gravar_pagina_na_criacao` (_era `set_event_educamanto`_).
- `app/calendar/routes.py` — `_create_event_row` (`:3308-3379`: colunas novas; "precisa ensaio"
  em todo EducaManto, Q7 = B) e `_create_event_core` (`:3688-3793`: chama a equipe do musical);
  `sync_events` (`:2273-2285`) registra a troca de prefixo vinda do Google, sincroniza a comissão
  e avisa o Superadmin no sino (Q8 = C); `_delete_event` (`:309-345`) passa a origem do ensaio
  compartilhado antes de apagar (Peça 3).
- `app/calendar/event_ops.py` — `update_event_basics` (`:1008-1084`) ganha
  `sincronizar_comissao`; os dois caminhos de edição detectam a troca de/para EducaManto, recusam
  quem não é Superadmin (Q5 = B), gravam o histórico e devolvem o aviso; `aplicar_troca_de_tipo`
  (`:505-538`) ganha o ramo de entrada (Q7) e `_sair_de_show` o caminho para EducaManto que não
  apaga ensaio (Q9 = A); `ensaios_do_evento` e `ensaios_so_deste` (Peça 3). _(Sétima rodada)_
  `_sair_de_show` (`:445-501`) também: para EducaManto, as vagas de som ficam (Q20 = A, _oitava
  rodada_: respondida); para outros tipos, percorre os ensaios por `ensaios_do_evento` e só apaga o que
  serve só ao evento, passando a origem ou tirando a ligação do compartilhado (Q15 = B); a
  passagem da origem reescreve o título do ensaio, pela `update_event` de `update_ensaio`
  (`:1664-1695`, premissa 41); `link_ensaio_to_show` (`:1721-1731`) apaga a ligação quando o pai
  novo já estava ligado. _(Oitava rodada, Q19 e Q21 = C)_ `ensaios_do_evento` lê o grupo de vários dias
  pela regra "um só → todos; associados → cada um os seus" (premissa 42); `ensaios_so_deste` devolve
  os que caem com o dia cancelado por essa regra; `create_ensaio` (`:1625-1661`) recebe o "Vale
  para" e grava as linhas de "só estes dias"; uma função `definir_vale_para(ensaio, dias, simular)`
  para a troca na tela do ensaio, com a prévia do que muda para os outros ensaios do grupo.
- `app/api/agenda_write.py` — `_build_create_event_data` (`:748-817`) lê os três campos novos;
  `api_update_event_basics` (`:1054-1099`) injeta a comissão; a ponta `educamanto` no endpoint dos
  dias da 3b (Q1 = B); os endpoints da ligação de ensaio (Peça 3), ao lado de `api_link_ensaio`
  (`:2074-2097`). _(Saiu o `PATCH /events/<id>/educamanto`, Q2 = B.)_ _(Oitava rodada)_
  `api_create_ensaio` (`:1978-2016`) aceita `vale_para` (obrigatório num grupo que já tem ensaio,
  com a Q21 = C) e o `PUT /api/ensaios/<id>/dias` novo, no gate `_can_ensaio`.
- `app/api/agenda_read.py` — `kpi.beneficiario` e `kpi.comissao_partes` (`:396-421`),
  `venda.educamanto` / `tem_educamanto` e `venda.comissao_vendedor_edu` (junto de `:938-986`),
  `pode_trocar_educamanto`; a lista de ensaios do evento por `ensaios_do_evento` (`:789-798`) e
  `serve_tambem_a` na tela do ensaio (`:782-785`); _(oitava rodada)_ `vale_para` e `dias_do_grupo`
  na tela do ensaio.
- _(Sexta rodada)_ `app/calendar/casting_ops.py` — `e_vaga_de_presenca` (`:39-57`) reconhece toda
  vaga de apoio terminada em "(Presença)" (Q6). `app/api/dashboard_service.py` — `not_presence`
  (`:31`) só esconde a presença do SHOW; a fila do Ensaio (`:149-164`, `:224`) por
  `ensaios_do_evento`. `app/talent_portal/portal_ops.py` — `_antes_do_evento` (`:183-242`) por
  `ensaios_do_evento` (Peça 3). `app/notificacoes/notificacoes_ops.py` — o `kind`
  `evento.tipo_mudou_google`, só Superadmin (Q8 = C); _(sétima rodada, Q14 = A)_ a função do sino
  `evento.cancelado` que a 1b cria (`notificar_evento_cancelado`) passa a sair também quando o
  ensaio só perdeu o evento cancelado e continua para outros, com essa frase. ~~Com a Q13 = A~~
  _(Conferência da sexta rodada: só com a Q13 = C)_ _(sétima rodada: **Q13 = C**)_
  `app/calendar/sumico_ops.py` (`preso_ao_evento`, `:188-195`): a vaga do fornecedor pré-escalada
  não conta como escalado também no EducaManto. ~~Com a Q13 = B, `_event_commission` tira da base
  dos 5% o Gasto Extra aprovado do evento EducaManto.~~ _(Sétima rodada: o Gasto Extra continua fora
  da base, como hoje.)_ `app/calendar/routes.py` — `SOUND_TECH_CHARACTER`/`SOUND_TECH_TALENT_ID`
  (`:72-76`) reusados pela vaga paga do musical, sem mudança.
- _(13/10, sétima rodada — Q14 = A e Q15 = B)_ `app/calendar/cancel_ops.py` — **uma** chamada, no
  código que a 1b escreve: "todo ensaio vivo do evento cancelado" vira `ensaios_so_deste(event)`,
  e o compartilhado só perde o evento (ou passa a origem) — _oitava rodada_: e, no grupo de vários
  dias, a regra de "Cancelar um dia do grupo" (Peça 3) mora dentro de `ensaios_so_deste`, não em
  `cancel_ops.py`; o sino diz para quais dias o ensaio continua. É o ajuste que a 1b já registrou (1b,
  seção 4, "Ensaio do show cancelado e aviso"); o resto do cancelamento é da 1b.
- `app/api/educamanto_read.py` — endpoint novo de prefill; `eventos` no histórico (`:52-83`),
  só com evento vivo (1c-Q4, segunda rodada de 06/10).
- `app/educamanto/musical_ops.py` — `parse_items` (`:35-52`) aceita e valida `gera_vaga`.
- `app/financeiro/comissoes_ops.py` — um helper "quem é o beneficiário e por qual regra" para a
  frase do aviso, reusando `_commission_beneficiary`, `:643-653`; _(sexta rodada, Q4 com a 1e-Q7)_
  a linha da comissão do vendedor: `_comissao_existente` (`:776-801`) só com `parte IS NULL`,
  `_sincronizar_comissao_vendedor_edu` (nova) chamada ao lado de `_sync_commission_payment` e no
  reprocesso (`:879-901`), e — com a Q11 = A (_sétima rodada: respondida A_) — `_event_commission`
  (`:656-686`) tirando a comissão do vendedor da base dos 5%, como ela está no evento (a pagar
  proporcional, Q12 = B; ou o pago, 1e-Q9 = A); a linha do vendedor regravada pela proporção da
  venda com a função da 3a (`bv_que_acompanha`); e a Q10 = C _(13/10, quinta rodada)_: `_sync_commission_payment` (`:804-876`, que hoje deixa a linha
  paga como está e não cria nada para o outro, `:852-865`) passa a criar a linha de quem passou a
  ter direito e o desconto do outro no próximo repasse pelo mecanismo da 1b. _(Costura de 13/10,
  quinta rodada)_ As duas com o motivo "Troca de tipo" pela constante da 1b em `app/constants.py`
  (o 2b só a usa; não cria outra) e, na troca para EducaManto antes do show, a do responsável com
  `payable_from` = dia do evento (1e-Q6).
- _(Crítica de completude, 02/10; refeito na sexta rodada.)_ `app/calendar/group_ops.py` não é
  tocado: com a Q1 = B o 2b usa o endpoint dos dias da 3b, que já chama `agrupar`. A composição
  dos ramos de `aplicar_troca_de_tipo` e `_sair_de_show` (Q9 = A) está na linha do `event_ops.py`.
  Saíram, com as respostas: o sino e o e-mail da antiga Q9 = D/E; os arquivos da calculadora
  EducaManto da antiga Q4 = E (`pricing_ops.py`, `quote_ops.py`, `EducaMantoCalculadoraPage.tsx` —
  a calculadora não muda) e o mecanismo do BV do 3a na criação (o acréscimo não é BV). O backend
  fica em ~13 arquivos _(sétima rodada: ~14, com a chamada em `cancel_ops.py`)_. O cancelamento do
  musical agrupado (1b-Q1 = C) **não** acrescenta arquivo: é da 1b, que recebe as duas funções da
  Peça 3 e a coluna da comissão do vendedor (seção 9) — salvo a troca daquela chamada, acima.

**Frontend interno** (`frontend/apps/internal/src`)

- `components/EventFormBlocks/DadosEventoBlock.tsx` — opção do tipo; trava do tipo enquanto a
  página está no formulário e, na edição, para a Comercial (Q5 = B, pela flag do servidor).
- `components/EventDetail/ResumoSection.tsx`, `EventHeader.tsx`, `lib/eventCategory.ts` — opção,
  rótulo e cor; trava do tipo à Comercial (Q5 = B).
- `components/EventDetail/ComercialSection.tsx` — as partes da comissão no cartão "Comissão"; a
  linha de leitura do orçamento EducaManto e a lista de dias da 3b no principal do musical.
  _(Saiu `EducaMantoOrcamentoCard.tsx`, Q2 = B.)_
- `components/EventFormBlocks/EquipeDoMusicalCard.tsx` — **novo** (prévia das vagas com as
  presenças, ~~a linha do fornecedor por Gasto Extra (Q13 = A)~~ _sétima rodada: a vaga paga do
  fornecedor, já escalado (Q13 = C)_, a comissão do vendedor da página, a lista "Dias do musical" com
  data, horário e sessões de cada dia).
- `pages/EventCreatePage.tsx` — parâmetros `educamanto_quote_id` e `pagina`, prefill, payload, os
  outros dias na fase 2 pelo endpoint da 3b (Q1 = B).
- `pages/EventEditPage.tsx` e `ResumoSection.tsx` — diálogo de confirmação da troca de tipo, só
  ao Superadmin (Q5 = B).
- `components/EventDetail/EnsaioSection.tsx` (`EnsaioPanel`/`EnsaioOwnPanel`) — "Serve também a"
  na tela do ensaio, com adicionar e remover (Peça 3); _(sétima rodada, Q15 = B)_ a busca é a da
  agenda (qualquer tipo, sem cancelado nem ensaio); _(oitava rodada, Q19 e Q21 = C)_ "Vale para"
  na tela do ensaio, com a prévia, e a mesma escolha, obrigatória, no formulário de marcar ensaio
  do evento (`useCreateEnsaio`, `lib/eventDetail.ts:105-122`, ganha `vale_para?`) num grupo que já
  tem ensaio.
- `pages/EducaMantoHistoricoPage.tsx` — "Criar evento" por página e "Ver evento".
- `pages/EducaMantoMusicalFormPage.tsx` — coluna "No evento vira" nos itens.
- `lib/educamanto.ts`, `lib/eventCreate.ts`, `lib/eventInline.ts`, `lib/agenda.ts` — tipos e
  hooks (campos novos opcionais).

**Portal / público** — nenhum arquivo de tela; o backend do portal (`portal_ops.py`) está na lista
do backend (Peça 3).

**Docs** — `docs/01_SISTEMA_E_BANCO.md`, `docs/02_MAPA_DE_PAGINAS_E_UX.md`,
`docs/03_HISTORICO_MUTACOES.md`, `docs/04_GUIA_DE_DOMINIOS.md`, `docs/05_DIVIDA_TECNICA.md`.

**Scripts / specs** — `specs/NNN-educamanto-tipo-e-equipe/` (spec, plan, research, data-model,
contracts, tasks, `verify_NNN.py`). Nenhum script de produção: não há retroativo (os 4 eventos
são do dono, à mão, e continuam assim com a Q2 = B; os ensaios de hoje não ganham ligação — a
Peça 3 vale daqui para frente, pela equipe de Ensaio).

## 6. Verificação

`verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), login só por `POST /api/auth/login`, Google
dublado (o `insert_event` da criação e o push do cabeçalho não podem tocar a Agenda real),
escrita conferida por conexão separada. Evento de teste criado e apagado pelo próprio verify; em
evento existente só vaga assumida com `talent_id IS NULL`.

**Leitura**

1. `vagas_da_pagina` do orçamento 39, página 0, 1 sessão → 3 Cara Limpa, 6 Bonecos, 2 Produção,
   as presenças Sonoplasta, Técnico de Som e Técnico de Iluminação (sem teto) e, ~~com a Q13 = A, a
   vaga paga "Técnico de Som" com o fornecedor~~ ~~_(conferência da sexta rodada)_ nenhuma vaga paga
   de técnico (Q13 = A: o fornecedor recebe por Gasto Extra)~~ _(13/10, sétima rodada — **Q13 =
   C**)_ **uma** vaga paga "Técnico de Som", de apoio, já com o fornecedor (o talento padrão do
   SHOW), com o teto da Q18 = A: R$ 4.200 (som e luz da Manto) + 3 × R$ 73,33 = R$ 4.419,99 e a
   nota "Som/Iluminação … + fora-SP"; mutação: tirar a parcela dos técnicos e ver o cenário acusar;
   nenhuma vaga para Gráfica, Cenógrafo, Foto e
   vídeo. _(Sexta rodada, Q3 com o transporte)_ Tetos da diária de 1 sessão **mais** o adicional
   fora de SP por pessoa (110 km de ida, divisor 3: R$ 73,33) — 423,33 / 373,33 / 373,33 —, e a
   nota do teto com a parcela "fora-SP"; mutação: tirar o adicional e ver o cenário acusar. Página
   dentro de SP → teto sem adicional.
2. Página só com sonoplasta (orçamento 37, página 1) → só a presença "Sonoplasta (Presença)";
   nenhuma de técnico de som nem de iluminação; _(sétima rodada)_ e a vaga paga do fornecedor
   mesmo assim (o sonoplasta é dele), teto R$ 750 + 1 × R$ 70,67 (106 km de ida) = R$ 820,67.
3. Orçamento no formato antigo (id ≤ 34) → erro de negócio com mensagem, nunca 500.
4. Prefill: não traz `teto`, custo nem `breakdown`, para nenhum papel.
5. Os sete musicais: a soma das vagas de elenco bate com `num_personagens`, e a de "Produção"
   com `num_producao` (seção 3, E) — guarda contra um preenchimento errado da migration.

**Escrita** (conferida por conexão separada)

6. `POST /api/events` com tipo EDUCAMANTO e a página → evento `source="platform"`, título
   `(EDUCAMANTO) UMA AVENTURA ANIMAL`, colunas de ligação gravadas, vagas do cenário 1 mais um
   Coordenador, todas sem talento e sem convite, _(13/10, sétima rodada — Q13 = C)_ salvo a vaga
   paga do fornecedor, já com ele e **sem convite** (zero convites no dublê do e-mail para ela,
   como no SHOW); "precisa ensaio" ligado (Q7 = B); valor de venda e nota da página;
   `educamanto_comissao_vendedor` = 1.500 (Q4). ~~(conferência da sexta rodada: com a A,
   recomendada, o relatório traz a linha do Gasto Extra)~~ Lançar R$ 3.000 de cachê nela como
   Casting → gravado, `payment_status = "nao_pago"`, entra em `_event_cost` e baixa a comissão
   `a_pagar` do responsável em R$ 150,00 no mesmo reprocesso; R$ 5.000 como Casting → rebaixado ao
   teto; como Superadmin → aceito, com a nota no histórico.
7. Presença sem valor (Q6): escalar alguém em "Sonoplasta (Presença)" mandando cachê e
   transporte pelo `POST /api/roles/<id>/assign` → gravados nulos, sem convite, sem
   `payment_status`; a vaga não entra em `_event_cost` nem na aba Comercial. Regressão: a
   "Técnico de Som (Presença)" do SHOW continua igual.
8. _(Sexta rodada: era o `PATCH …/educamanto` no evento do Google — saiu com a Q2 = B.)_ Rodar
   `sync_events` com o item dublado do evento do cenário 6 com o título mudado no Google para
   `(EDUCAMANTO) UMA AVENTURA ANIMAL + PERSONAGEM TESTE` → nenhuma vaga apagada nem criada (origem
   `platform`), nenhum e-mail de remoção.
9. Criação com "Cara Limpa 1" digitada à mão no bloco "Personagens e equipe" → a página não
   duplica: nascem só as outras (a conta por função de `aplicar_equipe_educamanto`).
10. Troca de tipo EDUCAMANTO → SHOW pelo cabeçalho num evento com venda: a linha `a_pagar` troca
    de beneficiário e de valor **na mesma requisição**; histórico e `warnings` trazem a frase. O
    inverso (SHOW → EDUCAMANTO em evento sem linha) cria a linha do responsável.
11. Comissão já **paga** não é reescrita pela troca de tipo; ~~o que nasce para quem passa a ter
    direito segue a Q10 (A: nada; B: linha no próximo repasse; C: essa linha e o desconto do
    outro no próximo repasse dele; D: só o aviso no sino)~~ _(13/10, quinta rodada: Q10 = C)_
    nasce a linha de quem passou a ter direito e o desconto do outro no próximo repasse dele;
    na troca para EducaManto antes do show, a linha do responsável fica com `payable_from` = dia
    do evento (1e-Q6), não no próximo repasse. _(Costura da quinta rodada)_ As duas linhas, por
    conexão separada, com o `event_id`, o `original_id` (no desconto) e a nota com o prefixo
    "Troca de tipo" da constante da 1b — mutação: sem o prefixo, a varredura "nenhuma linha de
    ajuste sem motivo" (1b, cenário 16c) acusa. _(Q8 = C, sexta rodada)_ O mesmo par de
    trocas feito pelo título vindo do Google (sync com o item dublado) grava a linha no histórico,
    troca beneficiário e valor da linha `a_pagar` e cria **uma** notificação
    `evento.tipo_mudou_google` por Superadmin ativo e **nenhuma** para Comercial (por conexão
    separada), com zero e-mail; título que mudou sem mexer no prefixo não grava nem avisa nada.
    _(Q4, sexta rodada)_ Saindo de EducaManto com a comissão do vendedor `a_pagar` → ela é
    cancelada; paga → desconto "Troca de tipo" numa comissão futura dele.
12. _(Sexta rodada — Q1 = B.)_ Página de dois dias (o 39): o Novo evento cria o 1º pelo `POST
    /api/events` e o 2º pelo endpoint dos dias da 3b com `educamanto: {pagina, sessoes}` → o 2º
    nasce satélite do 1º, sem venda e sem pedir vendedor, com a equipe e o teto do dia dele, a
    ligação com a página, "precisa ensaio" e um e-mail ao Ensaio (calado e contado: dois no
    total); um cachê lançado nele baixa a comissão `a_pagar` do responsável no 1º dia; e ele não é
    "vazio" para a 303 (o grupo o prende). Segundo pedido do mesmo dia → 409 da 3b. Dublê da
    Agenda: dois `insert_event`; com a trava da 3b ligada, o endpoint recusa sem chamar o dublê.
13. Cadastro do musical: salvar um item com `gera_vaga = "apoio"` e reler.

**Deve falhar (RBAC)**

14. Ensaio (o papel do responsável EducaManto) e Revendedor EducaManto: 403 no prefill, 403 no
    `POST /api/events`, 403 nos dias com a página. Casting e Financeiro: 403 nos dias.
15. Comercial: 403 ao gravar `gera_vaga` no musical; não recebe custo de item nem teto em nenhum
    payload novo. _(Q5 = B, sexta rodada)_ Comercial troca EDUCAMANTO → SHOW pelo cabeçalho e
    pela edição em bloco → **403** com o motivo, e **nada** gravado (tipo, título, comissão,
    histórico; dublê da Agenda sem chamada); SHOW → EDUCAMANTO idem; o mesmo pelo Superadmin
    passa. Comercial cria evento já EDUCAMANTO no Novo evento → 201 (D7).
16. `POST /api/events` com `orcamento_history_id` **e** `educamanto_quote_id` → 400.
17. Página inexistente (`pagina` fora da lista) → 400; dia do musical pedido sobre principal
    cancelado → 409, com o motivo na mensagem (1c-Q5).

**Regressão**

18. Criar evento SHOW a partir de orçamento da calculadora comum: mesmas vagas de antes (os
    verifies da 273, da 236 e da 238 continuam verdes — a 239 não deixou verify versionado, só
    o `verify_239b.py`). Rodar de novo, por tocarem os mesmos caminhos: `verify_273` e
    `verify_303` (chamam `PATCH …/basico`), `verify_267` e `verify_299` (ciclo da comissão
    EducaManto pelo título `(EDU)`), `verify_235` (payload do musical) e, em `scripts/db/`
    (fora do git), `verify_152`, `verify_184`, `verify_215` e `verify_246` (criação, edição em
    bloco, cabeçalho e grupos).
19. Sync de evento comum vindo do Google: reconciliação pelo título intacta.
20. Comissão cruzada (risco transversal): para o evento do cenário 6, a comissão `a_pagar` do
    responsável = 5% × (venda − BV − cachês lançados − a comissão do vendedor, ~~com a Q11 = A~~
    _Q11 = A, sétima rodada_), e
    a do vendedor = R$ 1.500 (na proporção da venda, ~~com a Q12 = B~~ _Q12 = B_), cada uma na sua linha, as
    duas com `payable_from` = dia do evento, na tela do evento, em Comissões e na Planilha; lançar
    um cachê numa vaga e ver a do responsável cair no reprocesso, e a do vendedor ficar.
    _(Sétima rodada.)_ O cachê da vaga paga do fornecedor (Q13 = C) entra nos "cachês lançados";
    um Gasto Extra ligado ao evento **não** muda a do responsável (regra confirmada na Q13). Venda
    baixada ao à vista (R$ 42.465) → a do vendedor vira R$ 1.425,00 e a base do responsável
    desconta os R$ 1.425,00; marcada a do vendedor como paga e a venda subindo depois → a do
    vendedor fica no pago e a base do responsável desconta o pago (1e-Q9 = A; premissa 29 da 1e).
21. Evento comum com tipo vazio continua salvando pela edição em bloco sem ganhar prefixo.

**Bordas** (crítica de completude, 02/10 — um cenário por classe que a lista acima não cobria;
todos em evento de teste criado pelo verify)

22. Dia duplicado (premissa 25): segundo `POST /api/events` com a mesma página e a mesma data →
    409 com `event_id`, e o dublê **não** registra segundo `insert_event`; com outra data → 201.
    A corrida de verdade não se prova no verify: a guarda se prova em sequência, o bloqueio da
    linha por leitura de código.
23. _(Sexta rodada: era o `simular` do `PATCH …/educamanto`, que saiu com a Q2 = B.)_ Rota velha
    morta: `PATCH /api/events/<id>/educamanto` → 404 em JSON (nunca existiu em produção; o cenário
    prova que nada a recriou).
24. Troca de tipo EDUCAMANTO → CORP em satélite, em evento sem venda e em evento cancelado →
    nenhuma linha de comissão criada nem alterada; histórico só com a troca; `warnings` sem frase
    de dinheiro. _(Segunda rodada de 06/10.)_ Com a 1c-Q7 = A (a tela do cancelado só para
    consulta), o caso do cancelado vira "recusado, com o motivo"; ~~com a B, fica como está escrito;~~
    _(13/10: a 1c-Q7 saiu A, com os dados de venda editáveis — o cancelado é recusado com 409 e o
    motivo, com a trava da 1c na base; antes dela, como está escrito)_
    com a 1b na base, o retido continua com o beneficiário congelado no cancelamento.
25. _(Sexta rodada — Q5 = B.)_ A frase da troca, feita pelo Superadmin (cenário 10) → `warnings`
    com os nomes e os valores das partes; `GET /api/events/<id>` como Comercial traz
    `pode_trocar_educamanto: false` e não traz `kpi`; como Superadmin, `true`.
26. _(Sexta rodada — Q9 = A.)_ SHOW → EDUCAMANTO num evento com dois ensaios (dublado), pelo
    Superadmin: os dois ensaios continuam ligados, "precisa ensaio" segue ligado, o dublê registra
    **zero** `delete_event`, zero sino e zero e-mail; ~~as duas vagas automáticas de som saem e o
    aviso as lista~~ _(sétima rodada; oitava rodada, **Q20 = A**)_ as duas vagas de som **ficam**,
    a paga com o talento e o cachê lançados, e o aviso diz que ficam e que a exclusão, se precisar,
    é à mão; zero vaga apagada pela troca (mutação: com o apagar da 239 no caminho para EducaManto,
    o cenário acusa); depois, o apagar vaga de hoje tira a presença à mão ~~(com a C, saem e o aviso
    as lista)~~.
    Regressão: SHOW → CORP continua apagando os ensaios **que servem só a ele** e as duas vagas de
    som (regra da 239; o compartilhado é o cenário 43). EDUCAMANTO
    → SHOW num evento com a equipe da página: as duas vagas de som já existem e não duplicam,
    nenhuma vaga da página some; _(sétima rodada)_ a paga continua com o fornecedor e o cachê.
27. Evento marcado "Sumiu do Google Agenda": troca de tipo → nenhum push.
28. Dia do musical pedido a partir de um **satélite** → 409 + `leader_id` (a regra da 3b), nunca
    satélite de satélite; a partir de principal cancelado → 409.
29. Evento criado da página com data **passada**: "precisa ensaio" ligado, zero e-mail ao Ensaio;
    as duas linhas de comissão com `payable_from` = data do evento (premissa 26).
30. Musical sem item marcado → relatório com o aviso e só os técnicos; `sessoes = 2` em página
    com `d2 = 0` → 400; página com a soma do elenco diferente do `num_personagens` congelado →
    aviso no prefill.
31. Deve falhar, o que faltava: sem sessão → 401 nos endpoints novos; Financeiro → 403 no
    `POST /api/events`, no prefill e nos dias; Figurino, Marketing e Artista 3D → 403 no prefill,
    nos dias e na ligação de ensaio; Revendedor EducaManto **puro** → 403 em JSON no prefill e nos
    dias, vindo do gate da view (os prefixos são liberados ao perfil restrito), e recusa (não 200
    com HTML) na ligação de ensaio, fora dos prefixos dele.
32. Fecho do verify: e-mails enviados de verdade = 0 e chamadas reais ao Google = 0 — o dublê
    cobre `insert_event`, `_push_cabecalho_ao_google` e `delete_event` _(e, sétima rodada, o
    `update_event` do título do ensaio na passagem da origem)_; ViaCEP e Maps dublados.
    A garantia não é a contagem, é o **disjuntor de rede** do `verify_303.py` (`:190-210`: toda
    conexão que não seja local é recusada e anotada em `rede_bloqueada`) — copiar para cá e
    exigir a lista vazia no fim.

**Respostas de 06/10** (dois cenários, e o 35 na segunda rodada; em evento de teste criado pelo
verify)

33. _(Reescrito na sexta rodada — Q4 = B com a 1e-Q7 = B.)_ Comissão do vendedor: o prefill do
    orçamento 39, página 0, traz `comissao_vendedor` = 1.500 para Comercial e Superadmin; o `POST
    /api/events` dessa página grava **zero** linhas em `event_acrescimos` (não é BV) e **duas**
    linhas em `commission_payments` (conferido por conexão separada): a do responsável (`parte`
    nula) e a do vendedor do evento (`parte = "vendedor_edu"`, R$ 1.500 — ou, com a Q12 = B, na
    proporção da venda digitada: venda do à vista → R$ 1.425,00 —, `payable_from` = dia do
    evento, sem `motivo`). Página sem acréscimo → só a do responsável. Evento sem vendedor → só a
    do responsável, e a coluna gravada. Mutação: duas sincronizações seguidas não criam terceira
    linha (a `_comissao_existente` com a `parte`). ~~A comissão do vendedor fica fora do acerto da
    1e~~ ~~_(conferência da sexta rodada)_ Com a 1e-Q9 = B (recomendada): … linha "Diferença de
    venda" de 10% dela no próximo repasse~~ _(13/10, sétima rodada — **1e-Q9 = A**)_: comissão do
    vendedor paga, venda que sobe 10% → **nenhuma** linha nova nem regravada, para ela e para a do
    responsável (cenário 39 da 1e, de novo com esta entrega); a mesma venda subindo **antes** do
    pagamento → a linha a pagar sobe 10% (Q12 = B).
34. Cancelamento do musical agrupado, **só se a 1b já estiver na base**: grupo de três dias criado
    pela página (Q1 = B), cancelado pelo caminho da 1b (1b-Q1 = C). _(Reescrito na segunda rodada
    de 06/10, com a 1b-Q5 = B; e na sexta.)_ (a) "Cancelar todos os dias", no principal, cancela os
    três sem desagrupar; a comissão do vendedor segue a função do retido da 1b, com o acréscimo como
    valor cheio. (b) Cancelar **só o 1º dia**: a venda passa ao 2º dia, que vira o principal; a
    ligação com a página continua em **cada** dia, como estava (o "passar a venda" da 1b não a leva
    nem a apaga); o "Criar este dia" da 3b parte do novo principal e pode recriar a data cancelada;
    as linhas de comissão do responsável **e do vendedor** vão junto, com o mesmo valor, e a data
    segue a 1b-Q18 (seção 4, "Grupo", iii), com a coluna `educamanto_comissao_vendedor` passada ao
    novo principal; o ensaio que era só do antigo 1º dia é cancelado com ele, com o sino à equipe
    de Ensaio, e o que servia aos outros dias (Q16 = A; _oitava rodada_: o único do grupo ou o de
    "todos os dias") segue a Q14 (_= A, sétima rodada_: continua, com a origem e o título no novo
    principal, e o sino diz que continua); _(oitava rodada, Q19)_ um ensaio de "só estes dias"
    escolhido só para o antigo 1º dia cai com ele, e um escolhido para o 1º e o 2º perde só o 1º. (c) Cancelar só um
    satélite mantém nele a ligação com a página, tira-o da conta de "evento vivo da página" (guarda
    do dia duplicado, aviso de mais eventos do que dias, `eventos` do prefill) e deixa o "Criar
    este dia" recriar aquela data. Nos três: com a 1b-Q11 = B, quem estava escalado no que foi
    cancelado recebe o e-mail uma vez por pessoa, mesmo escalado nos três dias, e quem recusou o
    convite não recebe — no verify, calado por `_suppress_mail` e contado; as vagas do musical
    nascem vazias, então só conta quem o verify escalar. O código do
    2b ~~não está~~ no caminho do cancelamento é só a chamada `ensaios_so_deste` (sétima rodada,
    Q14 = A; cenário 39): o resto é a regressão das premissas dele sobre o cancelado, e
    roda junto dos cenários 11, 16c, 42 e 44 da 1b — o 11 (EducaManto cancelado) e o 16c (nenhuma
    linha de ajuste sem motivo) agora também com a linha do vendedor (recado da 1b, sexta rodada).
35. _(Segunda rodada de 06/10 — 1c-Q2 e 1c-Q4.)_ O cancelado some das listas do 2b: com um dia do
    grupo cancelado, `GET /api/educamanto/historico` não o traz em `eventos` e o prefill da mesma
    página também não; a tela do cancelado não oferece "Criar este dia" (o 409 do servidor é o
    cenário 17). Regressão: a fila do Ensaio, que o 2b passa a alimentar (Q7), continua sem o
    cancelado (`dashboard_service.py:157`).

**Respostas de 13/10, sexta rodada — Peça 3 e trava da troca** (em ensaio e eventos de teste
criados pelo verify, Google dublado)

36. Ligação: `POST /api/ensaios/<id>/eventos` como Ensaio, ensaio de um EducaManto ligado a outro
    EducaManto → 200; por conexão separada, uma linha em `ensaio_eventos`, o pai intacto, histórico
    nos dois; o dublê da Agenda sem chamada; zero e-mail. A tela do segundo evento lista o ensaio;
    a fila do Ensaio deixa de dar o segundo como "sem ensaio"; o `before_event` do portal de um
    talento escalado **só** no segundo evento traz o ensaio (o 302, de novo com esta entrega).
37. Recusas: ligar a evento cancelado, a ENSAIO, à própria origem, duas vezes → 409 com o motivo;
    ~~com a Q15 = A, a um SHOW → 409~~ _(sétima rodada, Q15 = B: ligar o ensaio de um EducaManto a
    um SHOW, e o de um SHOW a um corporativo → 200)_; Comercial, Financeiro, Figurino → 403; sem
    sessão → 401.
38. Excluir o evento de origem (Excluir da 224) com o ensaio ligado a outro evento vivo → o ensaio
    **continua** no banco, com o pai trocado para o outro evento e a linha da ligação apagada;
    sem ligação → sai como hoje. O mesmo pelo sync apagando a origem vazia que sumiu do Google
    (303, item dublado). Mutação: sem a passagem da origem, a cascata apaga o ensaio e o cenário
    acusa.
39. Com a 1b na base: cancelar um dos dois eventos de um ensaio compartilhado → ~~o que a Q14
    decidir~~ _(Q14 = A, sétima rodada)_ o ensaio continua para o outro, a ligação com o cancelado
    sai, sino à equipe de Ensaio dizendo que continua (por conexão separada: uma notificação
    `evento.cancelado` por pessoa da equipe, com a frase); zero `delete_event` no dublê. Cancelado
    depois o outro → o ensaio cai (um `delete_event`), com o sino de sempre. Cancelar a **origem**
    → a origem passa ao outro, o título vira o do outro, um `update_event` no dublê. Com a Q15 =
    B, o mesmo par feito com dois SHOW. Roda junto do cenário 44 da 1b.
40. Q16 = A: grupo de dois dias do musical, ensaio marcado no 1º → o 2º sai de "sem ensaio" na
    fila e o portal do talento escalado só no 2º mostra o ensaio, **sem** linha gravada em
    `ensaio_eventos`. ~~_(Sétima rodada, Q19 = B recomendada)_ O mesmo com um grupo de dois dias de
    SHOW da 3b → o 2º continua "sem ensaio" até a equipe ligar (com a A, igual ao musical).~~
    _(Oitava rodada, Q19: "se tem apenas um ensaio… é apenas 1")_ O mesmo com um grupo de dois dias
    de SHOW da 3b e com o ensaio marcado no **satélite** → vale para os dois dias. Regressão: o grupo
    de palcos no mesmo dia (seis eventos numa data, um ensaio marcado num deles) segue a regra de
    hoje — os outros cinco continuam "sem ensaio" (premissa 42).
41. Presenças nas tarefas (premissa 32; Q17 = A, sétima rodada): as três presenças vazias do
    musical aparecem nas tarefas do Casting; a "Técnico de Som (Presença)" vazia de um SHOW
    continua só na tarefa do Ensaio.

**Respostas de 13/10, sétima rodada** (em eventos de teste criados pelo verify, Google dublado)

42. Vaga paga do fornecedor (Q13 = C): (a) o dia criado pela página não é "vazio" para a 303 por
    causa dela — `preso_ao_evento` de um dia EducaManto sem venda, fora do grupo e só com a vaga
    paga preenchida dá `n_escalados = 0` e `tecnico_automatico = true`, como o SHOW; mutação: sem
    o desconto, `n_escalados = 1` e o cenário acusa. (b) EDUCAMANTO → SHOW pelo Superadmin: zero
    vaga "Técnico de Som" nova, a do fornecedor com o mesmo talento e cachê. (c) EDUCAMANTO → CORP:
    a vaga paga fica, com o cachê, e continua no custo (premissa 12).
43. Saída de SHOW com ensaio compartilhado (Q15 = B): SHOW A (origem) e SHOW B ligados ao mesmo
    ensaio; A → CORP pelo Superadmin → o ensaio **continua** no banco e na Agenda (zero
    `delete_event`), a origem passa a B, o título vira o de B (um `update_event`), a ligação sai, o
    histórico e o aviso dizem "continua para B"; "precisa ensaio" de A desligado e as vagas de som
    de A fora, como hoje. B → CORP depois → o ensaio, que agora só serve a B, é apagado (um
    `delete_event`). SHOW ligado (não origem) → CORP → só a linha da ligação sai. Regressão: SHOW
    sem ensaio compartilhado → CORP igual à 239 (`verify_239b.py`).

**Respostas de 13/10, oitava rodada — o ensaio no grupo de vários dias** (Q19, com a Q21 = C —
_respondida em 14/10, nona rodada_; grupos de teste criados pelo verify, Google dublado, por conexão separada)

44. Vários ensaios num grupo de cinco dias de SHOW: ensaio E1 marcado no 1º dia (nasce "todos", sem
    pergunta) → os cinco dias saem de "sem ensaio". Marcar E2 no 4º dia **sem** `vale_para` → 400
    "diga para quais dias vale"; com `vale_para = [4º, 5º]` → duas linhas em `ensaio_eventos` (o
    4º, que é a origem, e o 5º), `efeito_vale_para` diz "o ensaio de DD/MM deixa de valer para o 4º
    e o 5º dia"; o portal de um talento só no 2º dia mostra E1; o de um talento só no 5º mostra E2 e
    não E1; a fila não dá nenhum dia como "sem ensaio". `PUT …/dias` de E2 para "todos" → os cinco
    dias veem os dois. `PUT …/dias` de E1 para `[1º]` com E2 em `[4º]` → o 2º, o 3º e o 5º voltam a
    "sem ensaio" na fila e somem do portal; `simular` antes disso devolve a mesma prévia sem gravar
    (mutação: gravar no `simular` → o cenário acusa). Ensaio ligado de **outro** evento ao 2º dia
    (Peça 3) → o 2º vê os dois; o E1 continua valendo para ele. ~~Com a Q21 = A … com a B …~~
    _(nona rodada: Q21 = C, as variantes saíram.)_ Mutação: aceitar o E2 sem `vale_para` (nascer
    "todos") → o 400 não vem e o cenário acusa.
45. Cancelar um dia do grupo do cenário 44, no estado E1 "todos" e E2 [4º, 5º] (com a 1b na base):
    (a) o 5º → E2 perde a linha do 5º e
    continua para o 4º, zero `delete_event`, o sino diz "continua para o 4º dia"; (b) depois o 4º →
    E2 cai (um `delete_event`, o sino de sempre), e o grupo volta a ter só o E1, que passa a valer
    para os dias que ficam; (c) o 1º (a origem do E1, só o 1º dia, 1b-Q5 = B) → a venda passa ao 2º,
    a origem e o título de E1 também (um `update_event`), E1 continua para todos; (d) todos os dias
    → todos os ensaios caem. Por conexão separada, uma notificação `evento.cancelado` por pessoa da
    equipe de Ensaio em cada passo, com a frase certa. Mutação: `ensaios_so_deste` devolvendo todo
    ensaio do dia (a regra de antes da noite 7) → o (a) apaga E2 e o cenário acusa.
46. O musical de dois ensaios (o mínimo do cadastro): grupo de três dias da página, dois ensaios
    marcados no 1º dia antes da estreia, o segundo com `vale_para = "todos"` → os três dias veem os
    dois no portal, nenhum "sem ensaio". Regressão: o grupo de vários dias criado à mão antes desta
    entrega, com dois ensaios marcados um em cada dia, continua mostrando cada um só no seu dia
    depois da migration (premissa 43).

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos
tocados; migration ensaiada em banco descartável com dump fresco (`flask db upgrade && python
seed.py`); telas abertas — Novo evento a partir do histórico EducaManto, cabeçalho e edição em
bloco de um evento EDUCAMANTO (inclusive o que o seletor mostra e manda hoje, pendente de 2.1),
cadastro do musical, cartão da aba Comercial; **e-mail real travado** — o aviso à equipe de
Ensaio (`notify_ensaio_team`) e o convite de elenco não podem sair do verify (`_suppress_mail`
ligado e conferido antes do primeiro `POST`).

_(Crítica de completude, 02/10; sexta rodada.)_ **Telas abertas, o que faltava na lista**: a aba
Comercial vista como **Financeiro** (as duas partes da comissão) e como **Comercial** (o tipo
travado com o motivo, sem `kpi`); o diálogo da troca como Superadmin; o Novo evento com a lista
"Dias do musical" de uma página de dois dias e um dia que falha ("tentar de novo"); a tela do
ensaio com "Serve também a"; o histórico EducaManto visto como Ensaio (sem "Criar evento"); os
estados carregando, vazio e erro do cartão novo; e a janela do deploy simulada — resposta do
`POST` sem `relatorio_educamanto` → o aviso aparece. Superfície do portal: o cartão do evento com
um ensaio compartilhado em "Antes do evento", em viewport mobile (375 px). O dublê do Google e do ViaCEP reaproveita o do
`verify_303.py`; a tarefa "dublê" da fase de preparação é adaptar, não escrever. _(Sétima
rodada)_ E: o cartão "Equipe do musical" com a vaga paga do fornecedor (sem teto para a Comercial);
a aba Casting do evento criado, com a vaga paga já preenchida e o teto visível só ao Superadmin; a
tela do ensaio de um SHOW ligado a um EducaManto; o aviso da saída de SHOW com um ensaio que
continua para outro evento. _(Oitava rodada)_ E: o "Vale para" na tela do ensaio de um grupo de
vários dias, com a prévia; o formulário de marcar ensaio num grupo que já tem um, com a escolha
obrigatória (Q21 = C) — e, ao lado, o de marcar o **primeiro** ensaio do grupo, sem a escolha; o
cartão de um 2º dia no portal (375 px) com o ensaio de "só estes dias"; o
diálogo da troca SHOW → EducaManto dizendo que as vagas de som ficam (Q20 = A).

## 7. Dúvidas de implementação (para o dono responder)

A D19 está tomada: o evento nasce com as vagas **por função**, o tipo entra no Novo evento e na
edição, Comercial e Superadmin lançam, sem permissão nova (o que sobrou da D7). Também não se
pergunta: em pacote de vários dias a venda fica no 1º dia e os outros dias entram no grupo
comercial sem valor — é a regra que a D5 deu para os dias adicionais e é como o Jundiaí já está.
Desde 06/10 também não se pergunta como esse grupo se cancela: inteiro ou só alguns dias, sem
desagrupar, com devolução parcial por dia (1b-Q1 = C, construído na 1b; e só o 1º dia passa a
venda ao dia seguinte — 1b-Q5 = B, segunda rodada); nem o que é BV — o extra que quem indicou
cobra, definido na calculadora de orçamento, que acompanha o valor final e exige o PIX de quem
recebe (3a-Q1 e a regra nova da 3a), base da Q4; nem se o cancelado aparece nas listas daqui (não
aparece — 1c-Q4). Nenhuma dúvida deste plano foi respondida nas duas rodadas de 06/10; _(13/10,
quinta rodada)_ a Q10 foi respondida (C); _(13/10, sexta rodada)_ as nove outras também (Q1 a Q9),
e a 1e-Q7 = B decidiu a comissão do vendedor no EducaManto. As dúvidas Q1 a Q10 estão na ordem
original (da que mais mudava a entrega para a que menos mudava); a Q10 nasceu da resposta de 06/10
à 1b-Q3. ~~**Abertas: Q11 a Q17**, nascidas da sexta rodada~~ _(13/10, sétima rodada: as sete
respondidas — Q11 = A, Q12 = B, Q13 = C, Q14 = A, Q15 = B, Q16 = A, Q17 = A; e a 1e-Q9 = A, a
subida da comissão do vendedor depois de paga, contra a recomendada.)_ ~~**Abertas: Q18 a Q20**,
nascidas da sétima rodada, no fim — o teto da vaga paga do fornecedor dos técnicos (Q18, da Q13 =
C), o ensaio no SHOW de vários dias (Q19, da Q15 = B e da Q16 = A, que é sobre o musical) e as
vagas de som na correção SHOW → EducaManto (Q20, da Q13 = C com a Q9 = A).~~ _(13/10, oitava
rodada: as três respondidas — Q18 = A, Q19 com regra nova ("um ensaio só no grupo vale para todos
os dias; vários marcados e associados, cada um os seus"), Q20 = A.)_ ~~**Aberta: Q21**, nascida da
oitava rodada, no fim — se marcar um ensaio num dia do grupo já o associa àquele dia (o que a
regra da Q19 não fecha).~~ _(14/10, nona rodada: a Q21 respondida — C, a recomendada.)_ **Nenhuma
dúvida aberta neste plano.**

### Q1 — Orçamento EducaManto de vários dias: os dias nascem um por vez — já dentro do grupo do primeiro, ou agrupados à mão depois — ou todos de uma vez?

**Por que importa:** vários dias não é exceção (2 dos 5 orçamentos no formato atual; o Jundiaí
são três eventos agrupados). O que muda entre as opções é quanto trabalho fica com a comercial e
se o 2b sobe sozinho ou amarrado ao item 3b, que constrói "todos os dias de uma vez" para a
calculadora comum (D5). E dia do musical que fica **fora** do grupo é dinheiro: os cachês dele
não entram na conta do lucro, e a comissão de 5% do responsável EducaManto sai maior do que
deveria _(13/10, quarta rodada: é a regra de hoje — "precisamos repensar sobre essa comissão no
lucro", 1e-Q1; se a regra nova não olhar os cachês, este motivo cai e ficam os outros)_.
_(06/10.)_ Cancelar não muda entre as opções: pela sua resposta à 1b-Q1, a venda de
vários dias agrupada se cancela inteira ou só em alguns dias, sem desagrupar, e pela 1b-Q5
cancelar só o 1º dia passa a venda ao dia seguinte — é construído na 1b (até ela subir, cancelar
o 1º dia de um grupo pede desagrupar antes, como hoje, nas três opções).

**Recomendado:** Opção A — cada dia nasce pelo botão, com a equipe e o teto daquele dia, e o
"Criar o próximo dia" já o põe no grupo do primeiro, sem valor: ninguém precisa lembrar de
agrupar. O "todos de uma vez" chega com o 3b, que constrói isso uma vez para os dois orçamentos.

| Opção | Descrição |
|---|---|
| A | Um dia por vez, já agrupado: "Criar evento" na página do orçamento cria o 1º dia, com a venda; "Criar o próximo dia" cria cada dia seguinte já dentro do grupo do primeiro, sem valor. O 2b sobe sozinho. |
| B | Todos os dias de uma vez: a comercial informa as datas, os eventos nascem agrupados, venda no 1º dia, equipe em todos. Antecipa para o 2b o mecanismo da D5 — o 2b fica maior e o 3b passa a depender dele. |
| C | Um dia por vez, e a comercial agrupa à mão pela tela do evento, como hoje. É a menor entrega; mas, até alguém agrupar, o dia solto nasce como "Valor a definir" (entra na lista de eventos sem valor da Home), os cachês dele ficam fora da comissão do responsável e, se for apagado no Google antes de ter gente escalada, some do sistema com as vagas. |

**Resposta do dono:** B — "Nascem juntos, agrupados automaticamente." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** os dias do orçamento EducaManto nascem todos de uma vez, já agrupados, venda no 1º dia.

**Consequência no plano:** seção 4, "Vários dias — todos de uma vez" (ordem técnica: o 2b **reusa** o endpoint dos dias da 3b, que sobe antes na ordem A, e acrescenta a ponta do EducaManto; a letra da opção — o 2b antecipa o mecanismo e a 3b passa a depender dele — só vale se a ordem mudar), "Grupo", contratos, frontend ("Dias do musical"), cenários 12, 28, 34; seção 9 (3b e o mapa); seção 10.

### Q2 — O evento EducaManto que já está na agenda — os quatro que vieram do Google e os que ainda vierem de lá — recebe a equipe do musical por um botão "Vincular orçamento EducaManto" na tela do evento?

**Por que importa:** a D19 fala do evento que **nasce**; os quatro eventos EducaManto de hoje
nasceram no Google. Sem o botão, a entrega só vale para o que for criado pelo histórico dali em
diante; com ele, a entrega cresce uma tela (um cartão na aba Comercial do evento). O botão só
acrescenta — não apaga nem altera vaga que já existe —, com duas consequências: (1) ele reconhece
as vagas pelo **nome da função**; vaga criada à mão com outro nome (os nove personagens do evento
354, ou as que você criar no Jundiaí com o nome do personagem) não é reconhecida, as vagas por
função nascem ao lado, e o sistema lista o que não casou para alguém apagar ou renomear o que
sobra; (2) a partir do vínculo, o elenco daquele evento deixa de acompanhar o título do Google
Agenda (senão o sync apagaria as vagas novas, com e-mail de remoção a quem já estivesse
escalado) — título, data e local continuam sincronizando.

**Recomendado:** Opção A — é a mesma lição da 273 (44 de 104 eventos futuros nasciam fora do
fluxo). Cria só o que falta e nunca apaga: o que você criar à mão no Jundiaí fica como está.

| Opção | Descrição |
|---|---|
| A | Sim: cartão "Orçamento EducaManto" na aba Comercial, com Vincular (escolhe orçamento e página), Reaplicar equipe e Desligar. Só Comercial e Superadmin. |
| B | Não: só o Novo evento cria a equipe; evento vindo do Google continua à mão. |
| C | A, e ainda: o Novo evento de tipo EducaManto **sem** orçamento deixa escolher o musical e quem cuida de som e iluminação na hora, para nascer com a equipe padrão do cadastro (venda fechada sem orçamento no sistema). |

**Resposta do dono:** B — "Foi uma anomalia ter criado esses eventos apenas pela agenda, porque não existiam as coisas sendo feitas pelo portal de forma certinha. Então, a princípio, não, a gente não precisa dessa função." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** sem botão "Vincular orçamento EducaManto"; só o Novo evento cria a equipe.

**Consequência no plano:** saíram o `PATCH …/educamanto`, o cartão "Orçamento EducaManto" (Vincular, Reaplicar, Desligar, `simular`), a troca de origem em evento do Google, o alerta do BV no vínculo e as premissas 10, 24 e 28; a aba Comercial ganha só a linha de leitura do orçamento; cenários 8, 23, 27 reescritos; seção 10 (−10).

### Q3 — As vagas do EducaManto nascem com teto de cachê igual ao custo por pessoa do musical (Cara Limpa R$ 400 em 1 sessão, R$ 650 em 2), como o show comum nasce com o teto do orçamento?

**Por que importa:** no show comum, desde a 236, a vaga nasce sem cachê e com um teto; quem
escala e não é Superadmin não consegue lançar acima dele. No EducaManto o custo por pessoa do
musical hoje só o Superadmin vê. Virando teto, o número continua **fora da tela** de quem escala
(teto e conta só aparecem para o Superadmin); quem digita acima recebe o aviso "Acima do limite
deste evento" e o valor volta para o máximo ao salvar — ou seja, o máximo de cada vaga fica
descobrível por tentativa. E todo cachê lançado baixa o lucro sobre o qual o responsável
EducaManto recebe 5% _(13/10, quarta rodada: regra de hoje, que você vai repensar — 1e-Q1; o
teto protege a margem do musical de qualquer jeito)_.

**Recomendado:** Opção A — mesma regra do show comum: cachê vazio, teto pelo cenário do dia,
técnicos sem teto. Protege a margem que o orçamento calculou sem ancorar o casting no valor cheio.

| Opção | Descrição |
|---|---|
| A | Cachê vazio + teto = custo por pessoa do musical no cenário do dia (1 sessão, 2 sessões, diária de 1, diária de 2). O Superadmin vê o teto e a conta; quem escala não vê o número, só o aviso quando passa dele (e o valor volta para o máximo). |
| B | Cachê vazio e **sem** teto, como os quatro eventos de hoje; o casting lança livre. |
| C | A vaga já nasce com o cachê preenchido pelo custo por pessoa do musical, sem teto: lucro e comissão do responsável já nascem na conta final. Muda a regra da 236 (cachê nasce vazio) só para o EducaManto. |

**Resposta do dono:** A — "Sim, elas devem seguir o teto normal, lembrando que o teto vai ser 400, por exemplo, mais o transporte, que é aquele cálculo que a gente usa: o adicional de transporte por pessoa. Então, sim, deve seguir a mesma lógica de teto." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** as vagas nascem com cachê vazio e teto = custo por pessoa do musical no cenário do dia MAIS o adicional de transporte por pessoa (a mesma lógica de teto do show comum).

**Consequência no plano:** seção 2.6 (a conta do show comum, `routes.py:2823-2829`, e a mesma parcela no orçamento EducaManto, `pricing_ops.py:209`); seção 4, tabela de vagas (teto + `km_ida × 2 ÷ afsp_divisor` quando a página é fora de SP, com a nota "fora-SP"); cenário 1 (423,33 / 373,33 / 373,33 no 39).

### Q4 — O evento criado a partir do orçamento EducaManto já nasce com o valor de venda da página, e o "acréscimo do vendedor" do orçamento entra no evento como BV?

**Por que importa:** o Novo evento da calculadora comum já nasce com o valor do orçamento. No
EducaManto cada página tem quatro valores (sem/com nota, e os dois à vista com 5%) e o "acréscimo
do vendedor" — na calculadora EducaManto, a "comissão do vendedor" em reais, somada ao preço antes
da nota (R$ 1.500 no orçamento 39). Hoje esse acréscimo não vira nada no evento: o sistema não
registra a quem nem quando ele é pago, e ele fica dentro do lucro sobre o qual o responsável
EducaManto recebe 5% (R$ 75 a mais nesse exemplo; regra de hoje, em revisão — 1e-Q1). Em pacote de vários dias o valor é o total da
página, no 1º dia. _(Reescrito com as respostas de 06/10; fatos corrigidos na conferência de
06/10.)_ Você definiu o BV como o extra que **quem indicou a Manto** cobra e que a Manto repassa a
essa pessoa quando a cliente paga; disse que ele "deve ser calculado e definido na calculadora de
orçamento" e acompanha o valor final na mesma proporção (3a-Q1); e o evento com BV exige o PIX de
quem recebe, para ir à Planilha de Pagamentos. A calculadora EducaManto **não tem BV**: tem só esse
acréscimo, que nasceu em junho (078) para o Revendedor EducaManto — o revendedor de fora — com as
suas palavras "essa diferença é a comissão do vendedor", e que a tela descreve, embaixo do campo,
como "esta é a sua comissão". Quando quem calcula é um revendedor, o acréscimo é o que ele cobra
acima do preço e a Manto paga a ele — parecido com a sua definição de BV; quando é a comercial da
casa, a tela o chama de comissão dela. O sistema não sabe qual dos dois cada orçamento usou: no
formato atual (o único de que o evento nasce) só dois têm acréscimo — os de 16/09, R$ 1.500 cada,
um deles o 39 —, os dois de um usuário Comercial; contando o formato antigo são nove (mais quatro
do mesmo Comercial, de R$ 1.000 a R$ 1.500, e três do Superadmin, de R$ 1.000, em 24/06); o único
orçamento de revendedor não tem acréscimo. Se ele entrar como BV, o valor acompanha a venda final
(no valor à vista, R$ 1.425,00 em vez de R$ 1.500,00), sai da base dos 5% do responsável, pede o
PIX de quem recebe e, no relatório de marketing (6b), conta como custo de canal parceiro — também
quando era a comissão de quem vendeu. _(Acrescentado em 13/10.)_ Na calculadora comum você disse
como o BV se calcula: "o acréscimo adicionado manualmente é colocado por cima de tudo no valor. E
o BV é calculado em cima de tudo isso" (3b-Q7) — sobre o total já com os acréscimos, antes da
nota. Na E, o BV que a calculadora EducaManto passar a separar segue essa mesma regra, sobre o
total da página antes da nota; o acréscimo do vendedor de hoje, ao contrário, é um valor em reais
digitado e capado (`app/educamanto/pricing_ops.py:431-433`). _(13/10, quinta rodada.)_ Na
1e-Q6 você disse que a comissão do evento EducaManto, "tanto do vendedor quanto do [responsável]",
é paga no dia 5 do mês seguinte à realização. Hoje o sistema só registra a do responsável (o
evento EducaManto não paga comissão ao vendedor do evento — `_commission_beneficiary`,
`comissoes_ops.py:643-653`); a do vendedor, se existe, é este acréscimo, pago por fora. Se ela
passa a ser uma comissão do sistema, que vai à tela de Comissões e ao repasse, é a **1e-Q7**,
aberta no plano 1e a partir dessa resposta — não esta pergunta. A recomendada de lá (B) é que a
"comissão do vendedor" em reais desta calculadora chegue ao evento **por este item** e seja paga
pela data de realização; nenhuma opção daqui leva hoje essa parte ao evento (na E só a parte BV
entra; na B e na D, nada). Se a 1e-Q7 sair B, a criação pela página passa a levar também a parte
que é comissão de quem vendeu (na E, a não marcada como BV; na B, o acréscimo inteiro) como
comissão do vendedor do evento — o que a resposta desta Q4 decide é **quanto** do acréscimo é BV.

**Recomendado:** Opção E — é a sua resposta da 3a-Q1 levada à calculadora EducaManto: o BV passa
a ser definido **na calculadora**, separado da comissão de quem vendeu, e o evento criado da página
nasce com ele sozinho, acompanhando a venda final e exigindo o PIX de quem recebe (a obrigação que
você chamou de "de extrema importância") — como o "Criar evento" da calculadora comum faz no 3a. O
valor de venda vem preenchido e editável (com nota ou sem, conforme a caixinha "Emitir nota"; o à
vista aparece como dica). Só quem calcula sabe o que o acréscimo é; na D o BV não é definido na
calculadora, depende de alguém lembrar de lançá-lo no evento, e o PIX só é cobrado se ele for
lançado (o alerta da sua 3a-Q2 foi para a venda digitada à mão; aqui a venda vem da página). A E
depende do item 3a, que sobe antes do 2b nas variantes A (recomendada) e C do `ENCAVALAMENTO.md`;
só se o 2b subir antes do 3a (variante B) a D serve de ponte até a E.

| Opção | Descrição |
|---|---|
| A | Só tipo, título, data e equipe; o valor é digitado à mão, como hoje. |
| B | A + valor de venda e "Emitir nota" preenchidos pela página, editáveis; fora de SP e km da página aplicados. O acréscimo do vendedor não entra no evento e a tela não fala dele (segue pago por fora, sem registro). |
| C | B + o acréscimo do vendedor entra no evento como BV, sempre, pelas regras de 06/10: acompanha o valor de venda final na mesma proporção, exige o PIX de quem recebe para salvar e vai à Planilha de Pagamentos; sai da base da comissão do responsável. Só depois do item 3a. Quando o acréscimo era a comissão de quem vendeu, ela passa a ser paga como BV. |
| D | B + alerta: o Novo evento mostra "esta página tem acréscimo do vendedor de R$ X" e pede para lançar com atenção, se for de quem indicou, o BV (com o PIX) e o valor total com BV — o mesmo alerta da sua resposta à 3a-Q2. Nada entra sozinho. |
| E | B + a calculadora EducaManto passa a separar, no acréscimo, o BV de quem indicou da comissão de quem vendeu; só a parte marcada como BV entra no evento, pelas regras da C. É a forma completa de "o BV nasce na calculadora", e a maior: mexe na calculadora e no orçamento EducaManto, e só vem depois do item 3a. |

**Resposta do dono:** B, e o acréscimo é comissão — "Esse acréscimo do vendedor é a comissão do vendedor." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** o valor de venda e a nota vêm da página; o acréscimo do vendedor NÃO é BV — é a comissão do vendedor e entra no evento como tal (1e-Q7 = B), paga pela data de realização.

**Consequência no plano:** seção 4, "Valor de venda" e "Comissão do vendedor" (coluna `educamanto_comissao_vendedor`, linha própria em `commission_payments` com `parte`, `payable_from` = dia do evento, ~~fora do acerto da 1e~~ no acerto da 1e ou fora conforme a **1e-Q9** _(conferência da sexta rodada)_, cancelado pela função do retido da 1b); saíram a marca de BV na calculadora (antiga E), o cartão do BV com PIX e o alerta da antiga D; abriu a **Q11** (o acréscimo sai da base dos 5%?) e a **Q12** (acompanha a venda?); cenários 11, 20, 33, 34; seção 10.

### Q5 — Quando alguém troca, pela plataforma, o tipo de um evento com venda de EducaManto para outro (ou o contrário), o sistema avisa e pede confirmação, ou só o Superadmin pode fazer a troca?

**Por que importa:** a troca muda quem recebe a comissão e a conta — responsável EducaManto, 5%
do lucro (hoje; em revisão, 1e-Q1) ↔ vendedor, % da venda; se o evento não tem vendedor (o 354 está assim), ao sair de
EducaManto ninguém passa a receber. Hoje acontece sem aviso (fato 7) e, pelo cabeçalho do evento,
a comissão só se acerta quando alguém abre a Planilha. Comissão **já paga** não é reescrita em
nenhuma opção: fica registrada com quem recebeu. _(06/10, conferência: se quem passa a ter direito
recebe alguma coisa — e se a paga ao outro é descontada — é a **Q10**, que nasceu da sua resposta à
1b-Q3; o plano dizia "o sistema não gera nada para o outro lado". _13/10, quinta rodada:_ a Q10
saiu **C** — quem passa a ter direito recebe, e o pago ao outro vira desconto numa comissão
futura dele.)_ A mesma troca feita direto no
Google Agenda é a Q8. _(Acrescentado na crítica de completude, 02/10 —
quem vê o quê: hoje a comercial não vê, na tela do evento, o valor da comissão nem o lucro (só Financeiro e
Superadmin), e o histórico do evento só o Superadmin lê. Por isso, em todas as opções, o aviso à
comercial diz **quem** deixa de receber e quem passa a receber; os **valores** aparecem para
quem já os vê hoje. Se a comercial também deve ver os valores, diga na resposta.)_

**Recomendado:** Opção A — antes de salvar o sistema diz quem deixa de receber e quem passa a
receber e pede confirmação; depois de salvar mostra os dois valores e registra no histórico.
Comercial e Superadmin trocam, sem permissão nova (o que sobrou da D7).

| Opção | Descrição |
|---|---|
| A | Aviso (quem perde e quem ganha a comissão) + confirmação + valores e linha no histórico depois de salvar; Comercial e Superadmin trocam. |
| B | Em evento que já tem venda, só o Superadmin troca de/para EducaManto; o Comercial vê o campo travado, com o motivo. (Pelo Google a troca continua possível — Q8.) |
| C | Como A, e além disso a troca é recusada para todos quando a comissão do evento já foi paga ~~(teria de ser acertada à mão)~~ _(13/10, quinta rodada: com a Q10 = C o sistema já acerta — paga quem passou a ter direito e desconta o outro; a C só tranca a troca)_. |
| D | Nada na tela; só o histórico registra a troca e a comissão se acerta na hora. |

**Resposta do dono:** B — "Sendo bem honesto, é difícil essa troca no mundo prático. Porém eu acho que a troca, para EducaManto ou de EducaManto, só deve ser feita por um admin. Aí, de fato, ter essas perguntas, porque essas têm muitas implicações de lógica." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** só o Superadmin troca o tipo de/para EducaManto pela plataforma (o Comercial vê o campo travado, com o motivo), com o aviso de quem perde e quem ganha a comissão e a confirmação.

**Consequência no plano:** seção 4, peça 1 (403 do servidor nos dois caminhos de edição para quem não é Superadmin, em qualquer evento; criar evento já EducaManto continua com a Comercial, D7), papéis, contratos (`pode_trocar_educamanto`; saiu `venda.comissao_beneficiario`), frontend (campo travado; diálogo só ao Superadmin), premissas 22 e 29, cenários 15 e 25.

### Q6 — Quais vagas de técnico nascem no evento EducaManto: as do orçamento (sonoplasta sempre; técnico de som e técnico de iluminação quando são por conta da Manto) ou as do show comum (Técnico de Som já com o técnico padrão + a vaga de Presença)?

**Por que importa:** a D19 diz "técnico"; o orçamento conhece até três (sonoplasta sempre; os
outros dois quando som ou iluminação são por conta da Manto) e o custo deles está dentro do pacote
de som/luz (R$ 750 a R$ 4.200 por dia), não por pessoa. O que for lançado como cachê numa vaga
baixa a comissão do responsável; o que for lançado como Gasto Extra do fornecedor não baixa.

**Recomendado:** Opção A — o evento mostra o que aquela página vendeu, sem escalar ninguém
sozinho e sem inventar a vaga de Presença, que é regra do SHOW.

| Opção | Descrição |
|---|---|
| A | As vagas do orçamento: Sonoplasta sempre; Técnico de Som e Técnico de Iluminação quando são da Manto. Vazias, sem teto. |
| B | Como A, mas o Técnico de Som nasce já com o técnico padrão do SHOW e com a vaga "Técnico de Som (Presença)", igual ao show comum. Essa vaga preenchida sozinha não conta como "alguém escalado" quando o evento some do Google, como no SHOW (resposta de 29–30/09). |
| C | Uma vaga só, "Técnico", vazia; o resto do som/luz entra como Gasto Extra do fornecedor. |

**Resposta do dono:** A — "Isso, as vagas que nascem dependem do orçamento fechado. Se o orçamento foi iluminação por conta da Manto e som por conta da Manto, aí nós teremos duas ou três pessoas, dependendo do orçamento. Então, sim, já nascem com a vaga padrão do EducaManto. E lembrando que não necessariamente a pessoa que vai receber é o único lugar que tem o cachê, que segue sendo o [fornecedor dos técnicos], que é a pessoa que recebe. Ele é como se fosse uma empresa terceirizada que nós pagamos. Só que é importante colocar as presenças para que a gente tenha os documentos dela. Enfim, essas presenças não aceitam valor." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** nascem as vagas do orçamento (sonoplasta; técnico de som e de iluminação quando são da Manto) como PRESENÇAS sem valor, para ter os documentos de quem trabalha; o cachê dos técnicos é pago a um fornecedor terceirizado, fora das vagas.

**Consequência no plano:** seção 2.6 (a presença hoje é só o nome "Técnico de Som (Presença)", `casting_ops.py:39-57`); seção 4 (as três vagas "… (Presença)" e o teste da presença generalizado ao sufixo; o Casting as cobra, premissa 32); como o fornecedor recebe pelo evento virou a **Q13** (~~recomendada A: a vaga paga "Técnico de Som" com o fornecedor, como no SHOW~~ ~~_conferência da sexta rodada: recomendada A, Gasto Extra do fornecedor ligado ao evento, fora das vagas, com os 5% como hoje — a vaga paga era a parte não escolhida da opção B e contrariava "fora das vagas"_~~ _(13/10, sétima rodada: **Q13 = C** — "o pagamento vai para o [fornecedor dos técnicos], que é como se fosse uma pessoa escalada. Como já funciona nos shows"; a leitura "fora das vagas" desta resposta estava errada e saiu do plano inteiro: as presenças continuam sem valor, e o fornecedor tem a vaga paga "Técnico de Som", como no SHOW)_; cenários 1, 2, 7, 41.

### Q7 — O evento EducaManto nasce com "precisa ensaio" ligado, avisando a equipe de Ensaio por e-mail, como o SHOW?

**Por que importa:** todo musical tem no mínimo 2 ensaios, mas o evento EducaManto não entra na
fila da equipe de Ensaio (os ensaios do Jundiaí foram criados soltos no Google e não se ligam ao
evento). Ligar o aviso é e-mail de verdade à equipe de Ensaio a cada evento criado; em pacote de
vários dias seria um por dia. _(Segunda rodada de 06/10.)_ Na A o ensaio do musical fica ligado
ao 1º dia; pela sua resposta à 1b-Q5, o 1º dia pode ser cancelado sozinho, com a venda passando
ao dia seguinte; pelas suas respostas o ensaio e o "precisa ensaio" dele caem com o dia, como em
todo dia cancelado (1b-Q5, "como um dia qualquer", e 1c-Q3), e a equipe de Ensaio recebe o sino
e marca outro ensaio nos dias que ficam, se o musical ainda precisar. Na B os outros dias já
nascem com o aviso ligado e continuam na fila do Ensaio; na A, não; na C, só se a comercial os
marcou.

**Recomendado:** Opção A — o ensaio é do musical vendido, não de cada dia: um aviso por venda,
e o evento do primeiro dia entra na fila do Ensaio.

| Opção | Descrição |
|---|---|
| A | Liga sozinho no **primeiro** evento criado de cada orçamento (e no evento EducaManto criado sem orçamento); os dias seguintes nascem sem o aviso. |
| B | Liga em **todo** evento EducaManto criado pela plataforma, como o SHOW (um e-mail por dia). |
| C | Não liga sozinho: a comercial marca a caixinha "precisa ensaio" quando quiser, como hoje. |

**Resposta do dono:** B, com regra nova — "Isso, ela nasce como um que precisa de ensaio normal, porque ele realmente precisa de ensaio, e aí os ensaios são marcados. Muitas vezes vão ter mais de um ensaio. Ou, por exemplo, muitas vezes a gente vai ter a mesma equipe fazendo EducaMantos diferentes; então, às vezes, um ensaio pode servir para dois eventos." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** todo evento EducaManto nasce com "precisa ensaio", como o SHOW; um evento pode ter vários ensaios, e — regra nova — um mesmo ensaio pode servir a dois eventos.

**Consequência no plano:** seção 4, "Precisa ensaio" (todo EducaManto criado pela plataforma, cada dia, um e-mail por dia em evento futuro; vários ensaios já existem) e a **Peça 3** (tabela `ensaio_eventos`, `parent_event_id` fica como origem, leitura por `ensaios_do_evento`, portal 302, passagem da origem na exclusão); abriram a **Q14** (cancelamento), a **Q15** (alcance) e a **Q16** (dias do mesmo musical); seção 3, I; cenários 36 a 40; seção 9 (1b, 1c, 303, 4c, 302); seção 10.

### Q8 — Quando alguém põe ou tira o "(EDUCAMANTO)" do título direto no Google Agenda, o sistema registra a troca no histórico do evento e avisa, ou segue como hoje, sem rastro?

**Por que importa:** é o prefixo do título que faz o evento ser EducaManto — e que decide quem
recebe a comissão. A Q5 cuida da troca feita pela plataforma; editar o título no Google faz a
mesma troca por fora, em qualquer evento (inclusive os criados pela plataforma), e contorna a Q5
se a resposta lá for "só o Superadmin". Hoje não fica rastro nenhum: a comissão a pagar se acerta
sozinha quando alguém abre a Planilha ou a tela de Comissões, e ninguém fica sabendo que ela
mudou de dono. Como a troca não deixa registro, não dá para contar quantas vezes já aconteceu
(hoje os quatro eventos EducaManto estão com título e tipo iguais): é raro, mas é dinheiro.

**Recomendado:** Opção B — rastro sem barulho: o histórico do evento passa a dizer quando o
prefixo mudou e de quem para quem a comissão passou; o sino fica para o que pede decisão (o
sumiço da 303, o pedido de cancelamento).

| Opção | Descrição |
|---|---|
| A | Como hoje: sem rastro e sem aviso; a comissão a pagar se acerta sozinha quando alguém abre a Planilha ou Comissões. |
| B | O sync registra a troca no histórico do evento ("O tipo mudou pelo Google Agenda: a comissão passa de … para …") e acerta a comissão a pagar na hora. Sem aviso. |
| C | B + aviso no sino para o Superadmin. |

**Resposta do dono:** C — "Como eu já disse, é muito raro isso acontecer e deve ser feito apenas por um superadmin dentro do sistema. Agora, se vier pelo Google, aí deve gerar algum aviso, ter algum rastro de por que isso aconteceu. Que seja um aviso para superadmin, apenas em notificação. Não precisa virar e-mail." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** a troca pelo Google fica registrada no histórico do evento e gera aviso no sino só para o Superadmin, sem e-mail.

**Consequência no plano:** seção 4, peça 1 (o `kind` `evento.tipo_mudou_google`, só Superadmin, regime A, no ponto do sync que já calcula `titulo_mudou`), seção 5 (`notificacoes_ops.py`), cenário 11, premissa 13.

### Q9 — Quando um evento lançado como SHOW é corrigido para EducaManto, os ensaios já marcados continuam no evento, ou são cancelados como em toda saída de SHOW?

_(Acrescentada na crítica de completude, 02/10.)_

**Por que importa:** hoje, tirar um evento de SHOW para qualquer outro tipo cancela sozinho os
ensaios já marcados (apaga do Google Agenda também), remove as duas vagas de técnico de som mesmo
com gente escalada e desliga o "precisa ensaio" — regra pensada para SHOW que vira corporativo ou
receptivo. Com o EducaManto na lista de tipos, a correção natural "isto era um musical, foi
lançado como SHOW" cai nessa regra: o musical perde os ensaios, e não dá para desfazer (o ensaio
some da Agenda). Já houve musical lançado como SHOW: o "Uma Aventura Animal" de 12/05 está na
agenda assim. O caminho inverso (EducaManto → SHOW) não apaga nada. _(06/10.)_ Hoje esse
cancelamento automático só aparece na tela de quem fez a troca e no histórico do evento: o ensaio
sai do sistema e do Google Agenda sem aviso à equipe de Ensaio nem aos artistas escalados no
evento (o ensaio não tem escalação própria). Na 1c-Q3 você pediu esse aviso quando o ensaio cai
junto com o show cancelado; aqui o show não é cancelado, só muda de tipo — por isso a opção D.
_(Segunda rodada de 06/10.)_ Na 1b-Q11 você definiu o canal desse aviso: a equipe de Ensaio recebe
o sino quando havia ensaio, e os artistas escalados recebem o e-mail que já existe, "Sua
participação neste evento foi cancelada". Aqui o evento continua, e esse e-mail diria ao elenco uma
coisa falsa. Por isso a D ficou só com o sino à equipe de Ensaio, e a E acrescenta um e-mail novo
ao elenco, dizendo que o ensaio foi desmarcado e o evento continua.

**Recomendado:** Opção A — musical ensaia tanto quanto show: a correção do tipo não deveria
custar os ensaios. As vagas automáticas de som saem porque os técnicos do musical vêm do
orçamento (Q6).

| Opção | Descrição |
|---|---|
| A | Só nessa troca (SHOW → EducaManto), os ensaios marcados e o "precisa ensaio" **ficam**; as duas vagas automáticas de som saem como hoje, com aviso. (Se a resposta da Q6 for B, elas também ficam.) |
| B | Como toda saída de SHOW: ensaios cancelados, vagas de som removidas — mas a tela avisa **antes** de salvar quantos ensaios serão cancelados e pede confirmação. |
| C | Nada é removido nessa troca: ficam os ensaios e as vagas de som, com quem estiver escalado. |
| D | Como B, e o cancelamento dos ensaios avisa a equipe de Ensaio pelo sino, como na sua resposta à 1b-Q11. O elenco não recebe nada do sistema: o e-mail de cancelamento que existe diz que a participação foi cancelada, e aqui o evento continua. |
| E | Como D, e os artistas escalados no evento recebem um e-mail novo: "o ensaio de DD/MM foi desmarcado; o evento continua". Quem recusou o convite não recebe. É o aviso que você pediu na 1c-Q3, adaptado a um evento que não foi cancelado. |

**Resposta do dono:** A — "Não, os ensaios devem permanecer vinculados, porque tem tudo a ver." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** na troca SHOW → EducaManto os ensaios marcados e o "precisa ensaio" ficam.

**Consequência no plano:** seção 4, "SHOW ⇄ EducaManto" (`_sair_de_show` ganha o caminho para EducaManto que não apaga ensaio nem desliga o flag; as duas vagas automáticas de som saem, como diz a opção); saíram o sino e o e-mail novo das antigas D e E (tabela de escritas externas, seção 5); cenário 26; seção 9 (239). _(13/10, sétima rodada)_ Com a Q13 = C o musical tem a mesma vaga paga do SHOW, e a nota da opção ("se a resposta da Q6 for B, elas também ficam") passou a alcançá-la: se as duas vagas de som saem nessa correção virou a **Q20** (recomendada A, ficam — _oitava rodada: **= A**_); com a Q15 = B a saída de SHOW para **outros** tipos também muda — só desliga o evento do ensaio que serve a outro (seção 4, Peça 3).

### Q10 — (nasceu da resposta de 06/10) Quando o tipo de um evento muda depois que a comissão dele já foi paga, quem passa a ter direito recebe a comissão dele?

**Por que importa:** trocar o tipo de/para EducaManto muda quem recebe a comissão — do responsável
EducaManto (5% do lucro, a regra de hoje) para o vendedor (% da venda), ou o contrário (Q5 pela plataforma, Q8 pelo
Google Agenda). Se a comissão já foi paga a um deles, o sistema de hoje não mexe na paga e não cria
nada para o outro: quem passa a ter direito fica sem receber, e ninguém é avisado. _(Reescrito na
segunda rodada de 06/10.)_ Para o passado você deixou quieto o que foi pago errado, inclusive o
pago a menos ("como é pouco valor, podemos deixar esse passado quieto e pensar em como será daqui
pra frente" — 1b-Q7, que tirou a exceção da 1b-Q3); e a D14 manda descontar no próximo repasse a
comissão paga a mais num cancelamento daqui para a frente. Este caso é daqui para a frente.
_(Reescrito em 13/10: a irmã foi respondida.)_ A regra geral para o evento que continua de pé,
você deu na 1b-Q12 (13/10, "sim" à B): se a venda **sobe** depois da comissão paga, a diferença
entra no próximo repasse de quem recebeu; se **desce**, ninguém devolve. Vai ser um item próprio
(1e), logo depois da 1b. Ela não responde esta: lá a diferença vai sempre para quem já recebeu, e
trocar o vendedor depois do repasse não move comissão de um para outro; aqui a troca de tipo muda
justamente **quem** recebe, e o que foi pago ao outro é a comissão inteira do evento, não uma
diferença. Por isso esta se decide aqui. Seguir à letra a regra de lá (paga o que falta, não
desconta quando desce) é pagar quem passou a ter direito sem descontar o outro — a Manto paga
duas comissões pelo mesmo evento. Nas opções que pagam quem passou a ter direito (B e C), o
lançamento no próximo repasse aproveita a peça que o 1e constrói; o desconto da C, a que a 1b
constrói para o cancelamento. _(13/10, quarta rodada.)_ Na comissão EducaManto você disse
"precisamos repensar sobre essa comissão no lucro" (1e-Q1): os 5% do lucro vão ser revistos numa
conversa sua, à parte, e o 1e não cria acerto para ela. Esta pergunta não depende da regra nova —
ela decide **quem** recebe quando o tipo muda depois do repasse —, mas o **quanto** depende: na
troca para EducaManto, o que o responsável recebe (B e C) e, na troca para fora, o que se
desconta dele (C) seguem a regra que valer depois da conversa. A taxa do vendedor, na troca
para fora, é a que valia na data de venda do evento (1e-Q2), em qualquer opção. Hoje não há caso: nenhuma comissão EducaManto foi
paga (as duas linhas estão "a pagar", seção 3, B), o musical lançado como SHOW em 12/05 não tem
venda, e nenhuma troca de tipo foi registrada (seção 3, D). Se a Q5 (aberta) for C, a troca pela plataforma
é recusada quando a comissão já foi paga, e esta pergunta só vale para a troca feita no Google
(Q8).

**Recomendado:** Opção C — quem passou a ter direito recebe, e a paga a mais ao outro é descontada
no próximo repasse dele, como a D14 faz no cancelamento: o evento termina com uma comissão só,
de quem tem direito. Usa o desconto no próximo repasse que a 1b constrói; o histórico do evento
registra os dois lançamentos. Na 1b-Q12 você respondeu "sim" à recomendada (acertar só para mais,
sem descontar quando desce), cujo motivo era que lá o pago a mais costuma ser pouco valor e
viraria desconto a cada correção de digitação; aqui o valor pago ao outro é uma comissão inteira. Se você preferir que a troca de tipo siga a régua da
troca de vendedor (comissão já paga não passa de uma pessoa para outra), é a A; se preferir a
régua da 1b-Q12 ao pé da letra (paga quem falta, ninguém devolve), é a B.

| Opção | Descrição |
|---|---|
| A | Como o plano dizia: a comissão paga fica com quem recebeu, quem passa a ter direito não recebe nada, e o histórico do evento registra a troca. |
| B | Quem passa a ter direito recebe a comissão dele no próximo repasse; a paga fica com quem recebeu, sem desconto. A Manto paga as duas. |
| C | Quem passa a ter direito recebe no próximo repasse, e a paga ao outro é descontada do próximo repasse dele (a régua da D14). Depende da 1b. |
| D | O sistema não paga nem desconta sozinho: registra a troca no histórico e avisa o Superadmin no sino, que acerta à mão. |

**Resposta do dono:** C (lido) — "Você diz isso por conta do EducaManto? No caso, sim então." *(13/10/2026, quinta rodada)*

**Leitura:** sim, é por causa do EducaManto (a troca de tipo de/para EducaManto muda quem recebe a comissão). Li o "sim" como a recomendada C, coerente com a 1b-Q16 ("saldo negativo numa comissão futura"): quem passa a ter direito recebe no próximo repasse, e o que foi pago ao outro vira desconto numa comissão futura dele.

**Consequência no plano:** cabeçalho; seção 4, "Comissão" (com o **quando** de cada lado — a do responsável pela realização, 1e-Q6); seção 5 (`comissoes_ops.py`); verify, cenário 11; seção 9 (abertura e 1e, item e); seção 10. A Q5 cita a resposta e a opção C dela perdeu o "teria de ser acertada à mão".

### Q11 — (nasceu da resposta de 13/10, sexta rodada) Agora que o acréscimo do vendedor é pago a ele como comissão, ele sai da conta do lucro sobre a qual o responsável EducaManto recebe os 5%?

**Por que importa:** você disse que o acréscimo da calculadora é a comissão do vendedor e que o
responsável "sempre recebe esses 5% do lucro" (2b-Q4 e 1e-Q7). Hoje o acréscimo está dentro do
valor de venda do evento e, por isso, dentro do lucro que o sistema usa para os 5% (venda − BV −
cachês). Se ele continua lá, o responsável recebe 5% de um dinheiro que a Manto repassa ao
vendedor; se sai, a comissão do responsável cai 5% do acréscimo. No orçamento de 16/09 (R$ 1.500
de acréscimo) a diferença é R$ 75,00 por evento. É a mesma pergunta que o BV já respondeu (o BV sai
da base, porque é repasse). Vale até o repensar da comissão EducaManto que você anunciou (1e-Q1).

**Recomendado:** Opção A — a comissão do vendedor é dinheiro que sai da Manto, como o BV; o lucro
que o responsável divide é o que sobra depois dela.

| Opção | Descrição |
|---|---|
| A | Sai da base: os 5% do responsável são sobre venda − BV − cachês − comissão do vendedor. |
| B | Fica na base, como hoje: os 5% continuam sobre venda − BV − cachês, até o repensar. |

**Resposta do dono:** A — "A" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** a comissão do vendedor sai da base: os 5% do responsável EducaManto são sobre venda − BV − cachês − comissão do vendedor.

**Consequência no plano:** _(13/10, sétima rodada)_ era o desenho; seção 4, "Comissão do vendedor" (o lucro dos 5%: `_event_commission` desconta a comissão do vendedor **como ela está no evento** — a a pagar, que acompanha a venda pela Q12, ou o valor pago, que não muda mais pela 1e-Q9 = A; a leitura é a premissa 29 da 1e), seção 5 (`comissoes_ops.py`), cenário 20; seção 10 (0).

### Q12 — (nasceu da resposta de 13/10, sexta rodada) Se o valor de venda do evento EducaManto muda depois de criado (desconto à vista, negociação), a comissão do vendedor em reais muda junto?

**Por que importa:** o evento nasce com o valor da página, mas a comercial pode mudá-lo (o à vista
tem 5% a menos; a escola pode pedir desconto). A comissão do vendedor é um valor em reais, tirado
da calculadora. Para o BV digitado em reais você decidiu que ele acompanha a venda na mesma
proporção (3a-Q8 = A, "se o valor diminuir, acredito que deva diminuir proporcionalmente"); a
comissão do vendedor é o caso mais parecido do sistema. Exemplo do 39: acréscimo de R$ 1.500 numa
página de R$ 44.700 fechada à vista por R$ 42.465 → a comissão vira R$ 1.425,00 na B, fica R$
1.500,00 na A.

**Recomendado:** Opção B — é a regra que você já deu para um valor em reais posto por cima do
preço, e o à vista da própria calculadora já desconta o acréscimo junto com o resto.

| Opção | Descrição |
|---|---|
| A | Fica fixa no valor da página, mude a venda o quanto mudar. |
| B | Acompanha a venda na mesma proporção, nos dois sentidos, enquanto não foi paga (como o BV em reais, 3a-Q8). ~~Depois de paga, fica como foi paga.~~ _(Costura da sexta rodada: o que acontece quando ela sobe depois de paga é a **1e-Q9**, ~~aberta — recomendada lá: a diferença vai ao próximo repasse, como em toda venda; a descida não desconta~~ _sétima rodada: **= A**, depois de paga não muda mais_.)_ |
| C | Fica fixa, e o Superadmin pode corrigi-la à mão no evento quando a venda mudar. |

**Resposta do dono:** B — "b" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** a comissão do vendedor em reais acompanha o valor de venda do evento na mesma proporção, nos dois sentidos, enquanto não foi paga (como o BV em reais, 3a-Q8). Depois de paga, vale a 1e-Q9 = A: não muda mais.

**Consequência no plano:** _(13/10, sétima rodada)_ era o desenho; seção 4, "Comissão do vendedor" (a linha a pagar = a coluna × venda de hoje ÷ valor da página, pela função do BV que acompanha da 3a, `bv_que_acompanha`; paga, fica como foi paga — **1e-Q9 = A**, contra a recomendada: sai o ramo da linha do vendedor no acerto da 1e, −1 a 2 tarefas aqui), premissa 39, cenários 20 e 33; seção 9 (1e e 3a); seção 10.

### Q13 — (nasceu da resposta de 13/10, sexta rodada) No evento EducaManto, o pagamento do fornecedor dos técnicos entra no evento como Gasto Extra do fornecedor — e, se entra, baixa os 5% do responsável —, ou fica fora do evento?

_(Reescrita na conferência da sexta rodada: a recomendada era "uma vaga paga 'Técnico de Som' já
com ele, como no SHOW" — é a parte da opção B da Q6 que você não escolheu, e a sua resposta pôs o
pagamento dele **fora das vagas**, "como se fosse uma empresa terceirizada que nós pagamos". A
vaga paga ficou como opção, com essa nota.)_

**Por que importa:** você disse que as vagas técnicas do musical são presenças sem valor e que
quem recebe é o fornecedor dos técnicos, "como se fosse uma empresa terceirizada que nós pagamos".
Empresa que a Manto paga entra no sistema como **Gasto Extra** de fornecedor (nome, PIX,
comprovante, aprovação do Superadmin), que pode ser ligado ao evento — vai à Planilha de
Pagamentos e ao lucro do evento na tela. O que a resposta não diz é o efeito nos **5% do
responsável EducaManto**: hoje o Gasto Extra do evento **não** entra na conta do lucro dos 5%
(venda − BV − cachês, `comissoes_ops.py:669-678`) — o responsável recebe 5% também sobre o que vai
ao fornecedor. Os técnicos custam por dia o que o pacote de som/luz da página cobra (de R$ 750 a
R$ 4.200 por dia, Q6): com R$ 2.000 no dia, são R$ 100 a mais para o responsável. Os 5% estão
em revisão (1e-Q1); **fora do evento** (como nos quatro EducaManto de hoje) não aparece em lugar
nenhum do evento.

**Recomendado:** Opção A — o pagamento vira registro no evento e cai na Planilha sem trabalho
novo, e a conta dos 5% — que você vai repensar — não muda por um caminho lateral; quando o
repensar definir a base, o gasto já está ligado ao evento. Se o lucro dos 5% deve ser o lucro de
verdade desde já, é a B.

| Opção | Descrição |
|---|---|
| A | Gasto Extra do evento, para o fornecedor (desembolso "fornecedor", com o PIX dele), lançado como qualquer Gasto Extra e aprovado pelo Superadmin; vai à Planilha. Os 5% do responsável ficam como hoje: o Gasto Extra não entra na conta deles. |
| B | Como A, e no EducaManto o Gasto Extra aprovado ligado ao evento passa a sair da conta dos 5% (venda − BV − cachês − gastos extras do evento): o responsável recebe sobre o lucro que a tela do evento mostra. Muda a regra dos 5% antes do repensar. |
| C | Uma vaga paga "Técnico de Som" já com o fornecedor, como no SHOW, sem teto; o cachê do dia entra no custo e baixa os 5%. É a parte da antiga opção B da Q6 (o técnico padrão do SHOW) que você não escolheu, e põe o pagamento dentro das vagas. |
| D | Fora do evento, como hoje (pago por fora). |

**Resposta do dono:** C (lido) — "Nesse caso não, o pagamento vai para o [fornecedor dos técnicos], que é como se fosse uma pessoa escalada. Como já funciona nos shows normalmente. Então sim, isso diminui o lucro. Gastos extras não devem diminuir o lucro para a conta dos 5% do [responsável EducaManto]." *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** não é Gasto Extra. O fornecedor dos técnicos entra no evento como uma vaga paga, como pessoa escalada, igual ao técnico do SHOW (opção C); o cachê dele entra no custo do evento e baixa o lucro dos 5%. As presenças dos técnicos continuam sem valor (2b-Q6), para os documentos de quem trabalha. E a regra geral fica confirmada: Gasto Extra não entra na conta dos 5% do responsável. Isso corrige a leitura que eu tinha feito da 2b-Q6 ("fora das vagas").

**Consequência no plano:** _(13/10, sétima rodada)_ conferido o técnico do SHOW no código (seção 2.7): vaga de apoio "Técnico de Som" (`routes.py:76`), uma por evento, nascida já com o talento padrão do SHOW e sem convite quando o evento não vem de orçamento (`_ensure_sound_technician`, `routes.py:2042-2072`) ou com o teto da tabela do técnico quando vem (`:2981-3009`, `_create_extra_roles_from_orcamento`, `:3484-3534`); o Casting lança o cachê (até o teto; o Superadmin acima, `casting_ops.py:114-127`), o cachê entra no custo e baixa os 5% (`_event_cost`, `comissoes_ops.py:599-612`). Desenho igual: seção 4, tabela de vagas (a vaga paga "Técnico de Som" volta, uma por dia, já com o fornecedor; premissas 36 a 38), "Nome que colide", "SHOW ⇄ EducaManto", a 303 (`sumico_ops.py:188-195` desconta a vaga também no EducaManto), frontend, seção 5, cenários 1, 6, 7 e 42; seção 9 (303); seção 10 (+4). Saiu em todo o plano a leitura "Gasto Extra / fora das vagas". O que as palavras não fecham virou a **Q18** (o teto da vaga) e a **Q20** (a vaga paga na correção SHOW → EducaManto).

### Q14 — (nasceu da resposta de 13/10, sexta rodada) Quando um ensaio serve a dois eventos e um deles é cancelado, o ensaio continua para o outro ou é cancelado junto?

**Por que importa:** hoje, pela sua resposta à 1c-Q3, o ensaio do show cancelado é cancelado
junto, com aviso. Com o ensaio de dois eventos (sua resposta à 2b-Q7), cancelar um deles não diz
o que fazer com o ensaio do outro, que continua de pé. Se o ensaio cai, a equipe de Ensaio tem de
marcar outro para o evento que ficou; se continua, nada muda para quem ensaia.

**Recomendado:** Opção A — o ensaio é da equipe e do musical, não de um evento só; o evento que
ficou não perde o ensaio.

| Opção | Descrição |
|---|---|
| A | Continua para o evento que ficou; sai só a ligação com o cancelado. O ensaio cai quando o último evento a que ele serve é cancelado. A equipe de Ensaio recebe o aviso de sempre (sino), dizendo que o ensaio continua para o outro evento. |
| B | É cancelado junto, sai do Google Agenda, e a equipe de Ensaio recebe o aviso para marcar outro para o evento que ficou. |

**Resposta do dono:** A — "A" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** o ensaio continua para o evento que ficou; sai só a ligação com o cancelado. O ensaio cai quando o último evento a que ele serve é cancelado, e a equipe de Ensaio recebe o aviso.

**Consequência no plano:** _(13/10, sétima rodada)_ era o desenho; seção 4, Peça 3, "Cancelar um dos eventos" (quem constrói o quê: a 1b, noite 2, cancela todo ensaio do cancelado — exato até a tabela de ligação existir; a 2b, noite 7, troca essa chamada por `ensaios_so_deste`, passa a origem do compartilhado e faz o sino da 1b também sair quando o ensaio só perde a ligação), cenário 39; seção 9 (1b, 1c); seção 10 (+1, o sino).

### Q15 — (nasceu da resposta de 13/10, sexta rodada) O ensaio que serve a mais de um evento vale só entre EducaMantos, ou também para SHOW (inclusive um ensaio servindo a um SHOW e a um EducaManto)?

**Por que importa:** você descreveu o caso do EducaManto ("a mesma equipe fazendo EducaMantos
diferentes"). No sistema já acontece algo parecido fora do EducaManto: em 26/06 a equipe criou
**seis** ensaios no mesmo horário, um para cada evento de um mesmo grupo corporativo, porque um
ensaio não podia servir a mais de um. Abrir para o SHOW mexe na regra do SHOW: trocar o tipo de um
SHOW apaga os ensaios dele (decisão da 239), e com o ensaio compartilhado essa troca teria de só
desligar o evento do ensaio.

**Recomendado:** Opção A — é o caso que você descreveu, e não mexe nas regras do SHOW; se o
corporativo de vários palcos pedir, abre depois, com a mesma peça.

| Opção | Descrição |
|---|---|
| A | Só entre EducaMantos. |
| B | Entre quaisquer eventos que pedem ensaio — SHOW, EducaManto, misturados. |
| C | SHOW com SHOW e EducaManto com EducaManto, sem misturar. |

**Resposta do dono:** B — "B" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** o ensaio compartilhado vale entre quaisquer eventos que pedem ensaio — SHOW, EducaManto, misturados. Isso mexe na regra do SHOW: trocar o tipo de um SHOW deixa de apagar um ensaio que serve a outro evento; só desliga o evento dele.

**Consequência no plano:** _(13/10, sétima rodada)_ seção 4, Peça 3 (a ligação aceita todo evento que hoje pode ter ensaio — não ENSAIO, não cancelado, premissa 40 —, sem a recusa "fora do EducaManto"; `_sair_de_show` da 239 passa a só desligar o evento do ensaio que serve a outro, e apaga só o que era só dele; o portal da 302 e a fila do Ensaio valem para o SHOW também; o caso de 26/06 passa a caber, sem retroativo), contratos, cenários 26, 37 e 43; seção 9 (239, 1b, 3b, 4c, 302); seção 10 (+2). O SHOW de vários dias (3b) não está na resposta: virou a **Q19**.

### Q16 — (nasceu da resposta de 13/10, sexta rodada) No musical de vários dias, o ensaio marcado num dos dias serve sozinho a todos os dias do mesmo grupo?

**Por que importa:** pela sua resposta à 2b-Q7, cada dia do musical nasce com "precisa ensaio" e
entra na fila da equipe de Ensaio. O musical é o mesmo e a equipe também; sem regra, a equipe
marca o ensaio num dia e tem de ligá-lo à mão aos outros dois — senão a fila continua cobrando os
outros dias e o artista escalado só no 2º ou no 3º dia não vê o ensaio no Portal do Artista
("Antes do evento").

**Recomendado:** Opção A — um musical vendido, um ensaio; ninguém precisa lembrar de ligar.

| Opção | Descrição |
|---|---|
| A | Sim: o ensaio de qualquer dia do grupo vale para todos os dias do grupo, sozinho (a fila e o portal mostram em todos). |
| B | Não: a equipe de Ensaio liga o ensaio a cada dia, como faria com dois EducaMantos diferentes. |

**Resposta do dono:** A — "A" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** no musical de vários dias, o ensaio de qualquer dia do grupo vale sozinho para todos os dias do grupo; a fila da equipe de Ensaio e o portal mostram em todos.

**Consequência no plano:** _(13/10, sétima rodada)_ era o desenho; seção 4, Peça 3 (`ensaios_do_evento` lê o grupo como um só **quando o principal é EducaManto**, sem gravar ligação), cenário 40. A resposta é sobre o musical; o SHOW de vários dias (dias adicionais da 3b) é a **Q19**, nova. _(Oitava rodada: a Q19 respondeu com regra que alcança também o musical — o caso desta resposta, um ensaio só, continua igual; com vários ensaios, cada um vale para os seus dias, e se marcar já associa é a **Q21**. A leitura do grupo passou a valer para todo grupo de vários dias, não só o de principal EducaManto.)_

### Q17 — (nasceu da resposta de 13/10, sexta rodada — conferência) Quem é cobrado de preencher as presenças do musical (Sonoplasta, Técnico de Som e Técnico de Iluminação): o Casting, ou a equipe de Ensaio, como a presença do SHOW?

**Por que importa:** você disse que as presenças existem "para que a gente tenha os documentos"
de quem trabalha. Alguém tem de pôr ali a pessoa que o fornecedor manda, a cada dia. No SHOW, a
presença do técnico de som é cobrada da **equipe de Ensaio** (a tarefa "preencher a Presença" do
painel dela). O plano pôs as três presenças do musical na lista de vagas a preencher do
**Casting**, sem você ter dito — era a premissa 32. Quem não é cobrado não vê a pendência; presença
vazia no dia do evento é evento sem os documentos de quem foi.

**Recomendado:** Opção A — o Casting já cobra toda vaga de apoio vazia do evento e é quem escala o
musical inteiro (elenco, produção, maquiador); o musical não tem a regra do SHOW de "uma presença
por show, do mesmo fornecedor". Se quem fala com o fornecedor dos técnicos é a equipe de Ensaio,
é a B.

| Opção | Descrição |
|---|---|
| A | O Casting: as três presenças aparecem nas tarefas de vaga aberta dele, como as outras vagas de apoio do musical. |
| B | A equipe de Ensaio, como no SHOW: a tarefa "preencher a Presença" e o painel de presença dela passam a incluir o EducaManto (+1 a 2 tarefas). |

**Resposta do dono:** A — "A" *(13/10/2026, sétima rodada; nomes de pessoas trocados pela função)*

**Leitura:** o Casting é cobrado das três presenças do musical (Sonoplasta, Técnico de Som e Técnico de Iluminação), nas tarefas de vaga aberta dele.

**Consequência no plano:** _(13/10, sétima rodada)_ era o desenho; premissa 32 vira regra (seção 8), seção 4 ("A presença deixa de ser um nome só"), cenário 41; seção 10 (0).

### Q18 — (nasceu da resposta de 13/10, sétima rodada) Qual é o teto de cachê da vaga paga do fornecedor dos técnicos no evento EducaManto: o custo de som e iluminação que o orçamento contou para o dia, mais o transporte de cada técnico quando é fora de SP?

**Por que importa:** pela sua resposta à Q13, o fornecedor entra como vaga paga, "como já funciona
nos shows". No SHOW criado de orçamento a vaga do técnico nasce com o teto da tabela do técnico, e
no SHOW sem orçamento nasce sem teto (o Casting lança o que o fornecedor cobrar). No orçamento
EducaManto os técnicos não têm custo próprio: estão dentro do valor de som e iluminação do dia —
R$ 4.200 com som e luz da Manto (três técnicos), R$ 2.900 só som ou só luz (dois), R$ 750 com tudo
da contratante (só o sonoplasta) —, e fora de SP o orçamento cobra da escola o adicional de
transporte de **cada técnico**, como de cada pessoa do elenco (R$ 73,33 por pessoa no orçamento de
16/09). O teto é até onde o Casting lança sem o Superadmin; esse cachê baixa os 5% do responsável.
Pela Q3 o teto do elenco é "custo do dia + transporte por pessoa"; as presenças dos técnicos não
aceitam valor, então o transporte deles só chega a alguém pela vaga do fornecedor.

**Recomendado:** Opção A — é o que o orçamento cobrou da escola pelos técnicos, na mesma conta da
Q3; o Casting não passa disso sem o Superadmin, e nada do que foi cobrado fica sem lugar.

| Opção | Descrição |
|---|---|
| A | Teto = o valor de som e iluminação do caso da página, por dia, **mais** o adicional de transporte de cada técnico quando a página é fora de SP. Ex.: 39, fora de SP, som e luz da Manto: R$ 4.200 + 3 × R$ 73,33 = R$ 4.419,99 por dia. |
| B | Teto = só o valor de som e iluminação do dia, sem o transporte (como o técnico do SHOW, que não ganha o adicional por pessoa). |
| C | Sem teto, como o SHOW sem orçamento: o Casting lança o que o fornecedor cobrar; o Superadmin confere pelo custo do evento. |

**Resposta do dono:** A — "isso mesmo" *(13/10/2026, oitava rodada)*

**Leitura:** o teto da vaga paga do fornecedor dos técnicos é o valor de som e iluminação do caso da página, por dia, mais o adicional de transporte de cada técnico quando a página é fora de SP.

**Consequência no plano:** _(13/10, oitava rodada)_ era o desenho; seção 4, tabela de vagas e "O teto da vaga paga do fornecedor" (saíram as variantes B e C), papéis (Casting), cenários 1, 2 e 6, premissa 37; seção 10 (0).

### Q19 — (nasceu da resposta de 13/10, sétima rodada) No SHOW de vários dias (os dias adicionais da calculadora), o ensaio marcado num dos dias serve sozinho a todos os dias do grupo, como você decidiu para o musical?

**Por que importa:** na Q16 você disse que, no musical, o ensaio de um dia vale para todos os dias
do grupo. Na Q15 abriu o ensaio compartilhado também ao SHOW. O SHOW de vários dias (que a 3b passa
a criar, cada dia pedindo ensaio) ficou de fora das duas respostas. Diferença do musical: no SHOW
os personagens podem mudar de um dia para outro (em dois dos três pedidos de vários dias de junho
mudaram), e o ensaio de um dia não ensaiou quem só está no outro. Se vale sozinho, a fila da
equipe de Ensaio deixa de cobrar os outros dias e o portal mostra o ensaio a quem está em qualquer
dia; se não vale, a equipe liga o ensaio aos dias em que ele serve, como faria entre dois shows.
Hoje não existe nenhum SHOW de vários dias agrupado (eles nascem com a 3b); a resposta vale daqui
para frente e mexe também no que acontece quando um dia do SHOW é cancelado (na A o ensaio de um
dia continua para os outros; na B cai com o dia, se ninguém o ligou).

**Recomendado:** Opção B — o SHOW de vários dias muda de elenco de um dia para outro; ligar à mão é
um clique na tela do ensaio e não mostra a ninguém um ensaio que ele não fez.

| Opção | Descrição |
|---|---|
| A | Sim, como no musical: o ensaio de qualquer dia do grupo vale para todos os dias do grupo, sozinho. |
| B | Não: a equipe de Ensaio liga o ensaio aos dias em que ele serve ("Serve também a"); os outros dias continuam pedindo ensaio. |
| C | Só quando os personagens do dia são os mesmos do dia do ensaio; senão, como B. |

**Resposta do dono:** regra nova — "Depende. Se tem apenas um ensaio para os 5 dias, significa que é apenas 1. Agora se vários forem marcados e associados, significa que são diferentes ensaios." *(13/10/2026, oitava rodada)*

**Leitura:** no grupo de vários dias, se existe um ensaio só, ele vale sozinho para todos os dias do grupo (como a A). Se a equipe marca mais de um e os associa a dias, cada ensaio vale só para os dias a que foi associado (como a B). Li a regra para o SHOW de vários dias e também para o musical (na 2b-Q16 você deu o caso do ensaio único, que continua igual) — se no musical vários ensaios devem valer todos para todos os dias, diga.

**Consequência no plano:** _(13/10, oitava rodada)_ a leitura do grupo deixou de ser só do musical: vale para todo grupo de **vários dias** (o do musical, o de SHOW da 3b e o feito à mão com dias em datas diferentes — premissa 42), com a regra "um só → todos; associados → cada um os seus" — seção 4, Peça 3 ("Uma fonte para 'os ensaios deste evento'", "Vale para", cancelamento, "Quem constrói o quê"), contratos, papéis, frontend (tela do ensaio), portal, docs; cenários 34, 40 e 44 a 46; premissa 42; seção 9 (3b, 1b, 302); seção 10 (+4). O que as palavras não fecham — marcar um ensaio num dia já o associa àquele dia? o que acontece com o primeiro quando se marca um segundo? os dois ensaios mínimos do musical valem para todos os dias? — virou a **Q21**. O dia sem nenhum ensaio que valha para ele continua cobrado na fila e não mostra ensaio no portal: é consequência direta de "cada um vale para os seus dias", não pergunta.

### Q20 — (nasceu da resposta de 13/10, sétima rodada) Na correção de um evento lançado como SHOW para EducaManto, a vaga paga "Técnico de Som" (o fornecedor dos técnicos, com o cachê já lançado) e a vaga "Técnico de Som (Presença)" ficam no evento?

**Por que importa:** na Q9 você escolheu a A — na troca SHOW → EducaManto os ensaios ficam, e "as
duas vagas automáticas de som saem como hoje", com a nota "se a resposta da Q6 for B, elas também
ficam". A nota existia porque o musical não teria essas vagas. Pela sua resposta à Q13, o musical
passou a ter a mesma vaga paga do SHOW. Hoje a saída de SHOW apaga as duas vagas **mesmo
preenchidas** e com o cachê lançado; o evento corrigido ficaria sem a vaga de quem recebe pelos
técnicos, e o Casting teria de recriá-la e lançar o cachê de novo à mão.

**Recomendado:** Opção A — a correção do tipo não deveria custar o que já estava certo (o mesmo
motivo da Q9); as duas são vagas que o musical também tem.

| Opção | Descrição |
|---|---|
| A | As duas ficam, com quem estiver nelas e o cachê lançado; o aviso de antes de salvar diz que ficam. O Casting tira a presença se o som não for da Manto. |
| B | A vaga paga fica; a "Técnico de Som (Presença)" sai, como hoje. |
| C | As duas saem, como a letra da Q9-A; o Casting recria a vaga paga à mão. |

**Resposta do dono:** A — "Fica, mas se precisa excluo manualmente." *(13/10/2026, oitava rodada)*

**Leitura:** na correção SHOW → EducaManto, a vaga paga "Técnico de Som" e a "Técnico de Som (Presença)" ficam, com quem estiver nelas e o cachê lançado; se alguma não servir, alguém a exclui à mão. Nada é apagado sozinho.

**Consequência no plano:** _(13/10, oitava rodada)_ era o desenho; seção 4, "Nome que colide" e "SHOW ⇄ EducaManto" (saíram as variantes B e C; a exclusão é à mão, pelo caminho de hoje de apagar vaga), frontend (o diálogo diz que as duas ficam e que se exclui à mão), docs (`docs/04`), cenário 26; seção 9 (239); seção 10 (0).

### Q21 — (nasceu da resposta de 13/10, oitava rodada) No grupo de vários dias, marcar um ensaio num dia já o associa àquele dia — ou o ensaio vale para todos os dias até a equipe escolher "só estes dias"?

**Por que importa:** pela sua resposta à Q19, um ensaio só no grupo vale para todos os dias, e
vários "marcados e associados" valem cada um para os seus dias. Entre as duas frases ficam três
situações que mudam o que o artista vê no Portal ("Antes do evento") e o que a fila da equipe de
Ensaio cobra: (1) o grupo de 5 dias já tem um ensaio valendo para todos e a equipe marca um segundo
no 4º dia — o primeiro continua para o 1º, 2º, 3º e 5º, ou passa a valer só para o dia em que foi
marcado (e os outros três voltam a "sem ensaio")? (2) todo musical tem no mínimo **dois** ensaios
(o cadastro do musical exige); se a equipe marca os dois antes da estreia, os dois pelo 1º dia,
eles são "vários" e valem só para o 1º dia, ou os dois valem para todos? (3) o segundo ensaio é
para todo mundo de novo (um reforço) ou só para quem está no 4º dia — hoje o sistema só guarda em
que evento o ensaio foi marcado, e não tem como saber. Em qualquer opção, o dia que fica sem
nenhum ensaio que valha para ele continua na fila "precisa ensaio" e não mostra ensaio no portal.

**Recomendado:** Opção C — quem sabe para quem é o ensaio é a equipe de Ensaio; a tela pergunta
uma vez, na hora de marcar, e nada muda para ninguém sem alguém ter escolhido. O primeiro ensaio
do grupo não pede escolha (vale para todos, como você disse), então o caso comum de um ensaio só
continua sem clique — como você quis na Q16.

| Opção | Descrição |
|---|---|
| A | Marcar não associa: todo ensaio vale para todos os dias do grupo até alguém escolher, na tela do ensaio, "Vale para: só estes dias". Os ensaios sem escolha valem para os dias que nenhum ensaio com escolha pegou. No caso (1), se ninguém escolher, o 4º dia passa a ver os dois ensaios; no (2), os dois valem para todos. |
| B | Marcar já associa: com um ensaio só no grupo, ele vale para todos; a partir do segundo, cada um vale só para o dia em que foi marcado e para os dias a que a equipe o ligar. No caso (1), o primeiro passa a valer só para o 1º dia, e o 2º, o 3º e o 5º voltam à fila e somem do portal de quem só está neles até a equipe ligar; no (2), os dois valem só para o 1º dia. |
| C | Ao marcar um ensaio num grupo que já tem outro, a tela pergunta "Vale para: todos os dias do grupo / só estes dias" (com os dias para escolher) e mostra o que muda para o que já existe; sem escolher, não salva. O primeiro ensaio do grupo vale para todos sem pergunta. Os de "todos os dias" valem para os dias que nenhum "só estes dias" pegou. A escolha se muda depois, na tela do ensaio. No caso (1), o primeiro continua para o 1º, 2º, 3º e 5º se o segundo for "só o 4º dia"; no (2), a equipe escolhe "todos" e os dois valem para todos. |

**Resposta do dono:** C — "C" *(14/10/2026, nona rodada)*

**Leitura:** o primeiro ensaio do grupo vale para todos os dias sem pergunta; ao marcar outro num grupo que já tem ensaio, a tela pergunta "Vale para: todos os dias do grupo / só estes dias" e mostra o que muda; sem escolher, não salva. A escolha se muda depois, na tela do ensaio.

**Consequência no plano:** _(14/10, nona rodada)_ era o desenho desde a oitava rodada; seção 4, Peça 3 ("Vale para", "Como a equipe escolhe", cancelamento de um dia), contratos (`POST /api/events/<id>/ensaios` com o 400 sem a escolha; `PUT /api/ensaios/<id>/dias`), papéis, frontend (formulário de marcar e tela do ensaio), docs; cenário 44 (com a mutação do 400) e telas abertas; seções 8, 9 e 10 — saíram as variantes "com a Q21 = A / B" e as marcas de "aberta"; seção 10 sem mudança (~129).

## 8. Premissas que tomei sozinho

1. **O tipo gravado é `EDUCAMANTO`** (o que os quatro eventos já têm), com prefixo
   `(EDUCAMANTO)` no título. `EDU` escrito à mão no Google continua valendo como EducaManto.
2. **`is_educamanto` continua lendo o título** (109, FR-001). Não crio uma segunda fonte de
   verdade para a comissão; conserto o que faz título e tipo mudarem sem ninguém ver.
3. **Migration: sim, uma** — _(sexta rodada: cinco colunas e uma tabela; era "três colunas,
   nenhuma tabela")_ — `gera_vaga` em
   `educamanto_musical_items` (preenchida pelos nomes de hoje: Cara Limpa, Bonecos, Papai Noel →
   elenco; Produção, Maquiador → apoio; o resto vazio — premissa 21),
   `educamanto_quote_id` + `educamanto_pagina` + `educamanto_comissao_vendedor` em
   `calendar_events`, `parte` em `commission_payments` (Q4) e a tabela `ensaio_eventos` (Q7, Peça
   3). A alternativa sem migration
   (lista de nomes no código, ligação só no histórico do evento) deixa musical novo sem vaga em
   silêncio e não permite "Ver evento" no histórico.
4. **A equipe é lida dos itens vivos do musical**, não do snapshot (que não os congela). Se o
   Superadmin mudar o musical entre o orçamento e o evento, vale o cadastro do dia. Congelar a
   equipe em orçamentos novos fica como dívida no `docs/05` — o snapshot vai inteiro para
   Ensaio e Revendedor no histórico, e a lista com tetos vazaria custo.
5. **Nome das vagas**: `<nome do item> <n>` quando a quantidade é maior que 1 ("Cara Limpa 1",
   "Bonecos 6"), o nome puro quando é 1 ("Papai Noel"). O casting pode renomear depois (o nome
   do personagem do musical, como o 354 tem).
6. **Elenco é vaga de personagem; produção, maquiador e técnicos são vagas de apoio.** Assim o
   elenco entra em Figurino, maquiagem e cantor; a produção fica na lista de apoio, ao lado do
   Coordenador.
7. **A vaga "Coordenador" continua nascendo em todo evento**, inclusive no EducaManto — não mexo
   na regra geral. Se no EducaManto a coordenação é da "Produção", o dono diz, e o item 4b
   (checklist do coordenador) herda a resposta.
8. **Sem 1:1 entre orçamento e evento**: uma página de três dias liga três eventos _(sexta
   rodada: a "mesma página pode ser reaplicada" saiu com a Q2 = B)_.
9. **Módulo irmão em `app/calendar/`**, não uma generalização do `orcamento_evento_ops.py`.
10. ~~**Aplicar a equipe num evento vindo do Google troca a origem para `platform`**~~ _(sexta
    rodada: sem vínculo posterior, Q2 = B; todo evento da página nasce `platform`)_.
11. **RBAC**: tudo que é novo do lado da venda usa o gate de criar evento (Comercial,
    Superadmin) — é a D7, que a D19 manteve nesta parte: "Comercial e Superadmin lançam. Sem
    permissão nova". Ensaio e Revendedor EducaManto continuam calculando e vendo o histórico, sem
    "Criar evento" — inclusive o responsável EducaManto, que tem papel Ensaio e gerou 15 dos 39
    orçamentos: quem lança o evento do orçamento dele é a comercial. O prefill nunca leva custo
    nem teto. Sem trava de autoria: qualquer Comercial cria o evento de uma página gerada por outra
    pessoa. _(Sexta rodada)_ Duas exceções vindas das respostas: **trocar o tipo de/para
    EducaManto é só do Superadmin** (Q5 = B), e **ligar um ensaio a mais eventos** usa o gate do
    ensaio (Ensaio, Casting, Superadmin — o do vínculo de ensaio da 063), não o da venda.
12. **Sair de EducaManto não apaga vaga nem ensaio; entrar em EducaManto não cria equipe
    sozinho** (falta a página do orçamento) — só liga "precisa ensaio" (Q7) e muda a comissão.
    _(Sétima rodada)_ Vale também para a vaga paga do fornecedor (Q13 = C): sai de EducaManto
    com ela, e o cachê continua no custo; e o EducaManto criado no Novo evento **sem** página nasce
    sem as vagas técnicas (as presenças e a paga dependem do caso da página, Q6) — o Casting as
    cria à mão, se precisar.
13. **O sync do Google não cria equipe nem liga "precisa ensaio"** em evento `(EDUCAMANTO)` que
    nasce lá _(sexta rodada: a Q7 = B diz "todo evento EducaManto criado pela plataforma"; o do
    Google foi anomalia, Q2)_. A única regra nova que o sync ganha é a da **Q8 = C** (registrar a
    troca de prefixo feita no Google, acertar a comissão e avisar o Superadmin no sino).
14. **Título do evento = nome do musical**, sem lista de vagas e sem o nível antigo
    ("INTERMEDIARIO" é resto dos pacotes extintos na 235).
15. **Nº de ensaios é informação**, mostrada no cartão; nenhum ensaio é criado. Os 1247/1248 e o
    reconhecimento de título de ensaio fora do padrão ficam como dívida no `docs/05`. _(Sexta
    rodada)_ A equipe de Ensaio marca os ensaios pelo caminho de hoje, quantos forem (Q7).
16. **Contratação Manto embutida** (show comum dentro da página EducaManto): a equipe dessa parte
    não nasce nesta entrega; o relatório avisa "esta página tem contratação Manto: escale à
    mão". Zero orçamentos com isso no espelho. _(06/10; corrigido na conferência de 06/10.)_ Se
    essa contratação tiver acréscimo marcado como BV (a calculadora EducaManto deixa marcar,
    `EducaMantoCalculadoraPage.tsx:885-891`), ele **é** BV definido na calculadora — o caso da D2
    e da 3a-Q1 (o acréscimo do vendedor é comissão, Q4 = B; este não). Com o 3a em produção ele
    entra no evento como BV pelo mecanismo do 3a (proporcional à venda final e com o PIX de quem
    recebe) — a Q4 = B cria o evento com valores, então ele entra. Antes do 3a, o relatório avisa "esta página tem BV de R$ X na
    contratação Manto: lance em Acréscimos, com o PIX de quem recebe". Deixá-lo fora, ou só no
    alerta, poria na agenda um evento com BV sem o BV e sem o PIX — o que a regra nova da 3a proíbe.
    _(13/10, 3b-Q7)_ A contratação embutida reusa `calculate_quote`
    (`app/educamanto/quote_ops.py:109-156`, nota e fora de SP desligados), então herda a regra
    nova da 3b: o acréscimo manual entra uma vez, por cima do valor (não se multiplica na duração
    acima de 4h), e o BV é calculado sobre o total dela já com os acréscimos. O BV que chega ao
    evento é o que a calculadora somou (`valores_brl`, 3a), qualquer que seja a regra — o 2b não
    refaz conta nem toca `calculate_quote`. Zero contratações embutidas no espelho; o preço dela
    muda pela 3b, não por aqui. A **3b-Q9** ~~(aberta: o BV em R$ deixa de existir? recomendada lá,
    só %)~~ _(13/10, quarta rodada: B — o BV em reais continua, reformulado: entra uma vez, por
    cima do valor, e encolhe com o desconto como o %)_ vale também aqui — mesma função e mesmo editor de acréscimos; nenhum dos 39 orçamentos
    EducaManto tem acréscimo na contratação nem mais de 4h, então nenhum preço salvo muda.
17. **Fora de SP**: página marcada "fora de SP" liga `is_outside_sp` e grava o km quando o evento
    não tem nenhum — a mesma regra de `aplicar_fora_sp_do_orcamento`
    (`orcamento_evento_ops.py:105-128`), sem rebaixar.
18. **Efeitos colaterais aceitos**: as vagas de elenco do EducaManto aparecem em "personagens já
    escalados no dia" das duas calculadoras (`app/orcamento/quote_ops.py:643-672`) e na aba
    Figurino sem ficha (não há ficha de figurino do musical — seção 3, G).
19. **O cartão da comissão passa a mostrar quem recebe** (`kpi.beneficiario`): correção de texto
    de tela, sem mudar número. _(Sexta rodada)_ No EducaManto com comissão do vendedor, as duas
    partes, cada uma com o nome.
20. **Sem script retroativo**: os quatro eventos existentes não são tocados pelo deploy.
21. **Quais linhas do musical viram vaga** (era a Q2; virou premissa na revisão de negócio,
    02/10): além das quatro funções da D19, nascem como vaga o **Papai Noel** (elenco — a regra
    do dono registrada no cadastro já o conta como personagem, `models.py:1393-1395`), o
    **Ensemble** da página (elenco, com o cachê de ensemble do musical como teto) e o
    **Maquiador** (apoio; tem custo por pessoa em 2 musicais). **Cenógrafo** e **Foto e vídeo**
    têm custo zero nos sete musicais e não viram vaga; **Gráfica** nunca. Não é pergunta porque
    o Superadmin troca isso item a item na coluna "No evento vira" do cadastro do musical, sem
    código — a migration só dá o ponto de partida. O ensemble é a exceção: não é item, então não
    tem a coluna; se o dono não quiser vaga de ensemble, diz aqui (zero orçamentos com ensemble
    no espelho).
22. **O tipo fica travado no Novo evento enquanto a página está no formulário** (trocar o tipo
    ali desfaria a equipe da página). _(Sexta rodada: saiu o "primeiro Desligar", Q2 = B.)_ Depois
    de criado, o evento da página troca de tipo como qualquer EducaManto — só pelo Superadmin, com
    aviso e confirmação (Q5 = B) —, e a ligação com a página fica gravada como rastro.
23. **Troca de tipo que o Google recusa é desfeita** (técnica; acrescentada na conferência de
    código e listada aqui na revisão de negócio): a troca de/para EducaManto passa a ser desfeita
    quando a Agenda não aceita o título novo, com aviso na tela, como já acontece na troca que
    envolve SHOW; e a comissão é sincronizada **depois** dessa etapa, não antes.
24. ~~**No vínculo posterior (Q2 = A), vaga com outro nome não é reconhecida**~~ _(sexta rodada:
    sem vínculo posterior, Q2 = B)_. Na criação a conta continua por nome de função (cenário 9).

_Premissas 25 a 29: acrescentadas na crítica de completude (02/10); o porquê das quatro primeiras
está em "Bordas por classe de cenário", na seção 4, e o da 29 em "Papéis" e na Q5._

25. **Guarda contra o dia duplicado** (técnica — é o papel que o 1:1 faz na 273): criar evento
    de uma página que já tem evento vivo **na mesma data** é recusado com 409 e o atalho para o
    evento que existe; a linha do orçamento fica bloqueada durante a criação do 1º dia. Os outros
    dias têm a guarda do endpoint dos dias da 3b. Se existir caso legítimo de dois eventos da
    mesma página no mesmo dia, o dono diz e a guarda vira só aviso.
26. **O e-mail automático de ensaio (Q7) só sai para evento futuro**, e só na criação (um por dia
    criado, Q7 = B): musical lançado depois de realizado não gera e-mail (o flag liga igual); a
    troca de tipo liga o "precisa ensaio" sem e-mail, como a entrada em SHOW já faz.
27. **Mais eventos do que os dias que a página vendeu: o sistema avisa, não bloqueia** — a
    comercial continua livre para lançar um dia extra combinado por fora, como hoje.
28. ~~**"Reaplicar equipe" mostra o que vai nascer antes de gravar**~~ _(sexta rodada: sem
    "Reaplicar", Q2 = B)_.
29. **O aviso da troca de tipo não mostra a ninguém um número que a pessoa não vê hoje**
    (crítica de completude, 02/10): a frase com os valores vai para o histórico do evento (só
    Superadmin) e para o `warnings` de quem tem papel Financeiro ou Superadmin. _(Sexta rodada:
    com a Q5 = B só o Superadmin troca, então o ramo "a Comercial recebe a frase só com os nomes"
    saiu.)_ A comissão do responsável é 5% do lucro (hoje; em revisão pelo dono, 1e-Q1) — o valor
    dela entrega o lucro e o total de cachês, que a tela do evento não mostra à Comercial
    (`agenda_read.py:1079-1084`); a da comissão do vendedor a Comercial já vê (premissa 33).

_Premissas 30 e 31: acrescentadas com a segunda rodada de respostas de 06/10._

30. **A proposta (PDF) do EducaManto não muda com a 3b-Q4 = A.** A resposta é sobre a proposta
    de vários dias da calculadora comum (dias adicionais, D5), e o 3b não mexe no cálculo do
    EducaManto (plano 3b, "O que NÃO fazer"). A do EducaManto já cumpre o que a resposta pede onde
    se aplica: cada página é uma opção, com um total só para todos os dias (caixas sem/com nota e o
    à vista, `app/educamanto/pdf.py:133-158`), a contagem "Quantidade de dias com 1 sessão: N"
    (`:186-192`) e nenhum preço por dia; a contratação Manto embutida já mostra um total por
    duração (`:208-228`). Não lista data, horário e personagens de cada dia porque o orçamento
    EducaManto não os tem: guarda uma data só (`event_date`, `app/educamanto/quote_ops.py:268`) e o
    elenco é o do musical; os dias ganham data quando os eventos nascem (Q1). O 2b não toca o PDF.
    Se o dono quiser as datas de cada dia na proposta do EducaManto, é pedido novo.
31. **O cancelado não aparece nas listas novas do 2b** (1c-Q2 e 1c-Q4, segunda rodada de 06/10):
    `eventos` do histórico EducaManto e do prefill só com evento vivo, a tela de um cancelado sem
    "Criar este dia" (o servidor recusa com 409) e a busca de "Serve também a" sem cancelado (Peça
    3). Ver o que houve com um dia cancelado é na página de
    Cancelamentos, no card do período e na tela dele (1c, premissa 28). A regra é da 1c para todo
    o sistema; aqui só se aplica às telas que o 2b cria; o resto da tela do cancelado (a troca de
    tipo) segue a 1c-Q7 — _(13/10)_ A, com os dados de venda editáveis: a troca de tipo é
    recusada, os valores e pagamentos da venda seguem editáveis (seção 4, "Evento cancelado").

_Premissas 32 a 35: acrescentadas com a sexta rodada de 13/10._

32. ~~**As presenças do musical são preenchidas pelo Casting** (Q6 = A): ficam na lista de apoio e
    nas tarefas de vaga aberta do Casting, sem valor e sem convite; a tarefa "preencher a
    Presença" da equipe de Ensaio continua só do SHOW, onde o fornecedor manda uma pessoa por
    show. O dono não disse quem as preenche; se for a equipe de Ensaio, como no SHOW, a tarefa e o
    painel de presença dela ganham o EducaManto (+1 a 2 tarefas).~~ _(Conferência da sexta rodada:
    "o dono não disse quem" é quem é cobrado — virou a **Q17**; o desenho segue a recomendada A, o
    Casting.)_ _(13/10, sétima rodada: **Q17 = A** — deixou de ser premissa; é a regra.)_
33. **A comissão do vendedor aparece à Comercial** no bloco `venda` do evento: é o número que ela
    mesma pôs na calculadora; a do responsável continua só para Financeiro e Superadmin.
34. **O ensaio compartilhado é uma entrada só no Google Agenda**, com o título do evento de origem
    (`🟧 ENSAIO …`); a ligação não reescreve o título nem cria entradas novas. Quem precisa saber
    a quem ele serve olha a tela do ensaio. Os ensaios que já existem não ganham ligação (sem
    retroativo; as seis cópias de 26/06 ficam como estão) — _oitava rodada_: salvo o passo da
    premissa 43, que só preserva o que cada dia já mostra.
35. **A ordem técnica da Q1 = B é "a 3b primeiro, o 2b reusa"** (seção 4, "Vários dias"): é a
    ordem A do `ENCAVALAMENTO.md` (noite 6 = dias da 3b, noite 7 = 2b) e não muda nada para o
    dono. A leitura literal da opção — o 2b antecipar o mecanismo e a 3b depender dele — inverteria
    as noites 6 e 7 e poria o maior item de dinheiro do lote (os dias, com a 1b atrás) depois de
    um item com uma regra de ensaio nova; só vale se o dono mudar a ordem.

_Premissas 36 a 41: acrescentadas com a sétima rodada de 13/10 (Q12, Q13 e Q15). Nenhuma é de
dinheiro: o teto da vaga paga é a Q18, e o que a correção SHOW → EducaManto faz com as vagas de som
é a Q20 — _oitava rodada: as duas respondidas A_._

36. **Uma vaga paga do fornecedor por dia de evento** (Q13 = C), não uma por técnico: o orçamento
    não tem custo por técnico — uma linha "Som/Iluminação" por dia, com a equipe técnica dentro
    (`pricing_ops.py:263-283`) —, e o SHOW tem uma vaga paga por show. Quem vai de fato aparece nas
    presenças (Q6). Nasce sempre que a página tem técnico, e tem sempre (o sonoplasta vai em todos os
    casos, `pricing_ops.py:176-183`), no 1º dia e em cada dia que o endpoint dos dias cria.
37. **A vaga paga tem o nome e o talento do SHOW**: "Técnico de Som" (`SOUND_TECH_CHARACTER`) já
    com o talento padrão (`SOUND_TECH_TALENT_ID`), sem convite, como `_ensure_sound_technician`
    faz no SHOW sem orçamento — o dono: "como já funciona nos shows". O mesmo nome deixa a troca
    EDUCAMANTO → SHOW sem vaga duplicada e a 303 com a mesma regra (cenário 42). Se o fornecedor do
    musical for outra pessoa, o Casting troca na vaga, como faria no SHOW. Quem lança o cachê é o
    Casting, até o teto (Q18); acima, só o Superadmin — o de hoje (`casting_ops.py:114-127`).
38. **A vaga paga não entra nas tarefas de vaga aberta** (já nasce preenchida) e vai à Planilha
    pelo caminho de toda vaga com cachê (`nao_pago`); a presença continua fora de tudo.
39. **O denominador da comissão do vendedor que acompanha a venda** (Q12 = B) é o valor da
    página congelado — com nota ou sem nota, conforme o "Emitir nota" do evento —, lido pela
    ligação do evento com a página (`educamanto_quote_id`, `educamanto_pagina`), sem coluna nova; a
    conta é a `bv_que_acompanha` da 3a. Evento sem a ligação (EducaManto do Google, à mão) não tem
    a coluna nem a linha. Corrigir o acréscimo (a coluna) à mão, antes de pago, vale como novo valor
    cheio.
40. **"Eventos que pedem ensaio" (Q15 = B) = todo evento que hoje pode ter ensaio**: não ENSAIO, não
    cancelado, de qualquer tipo — é a regra de marcar e de vincular ensaio
    (`agenda_write.py:1995-1996`, `:2090-2093`), e é o que faz caber o grupo corporativo de 26/06,
    que não tinha "precisa ensaio" ligado. Os ensaios que já existem não ganham ligação (premissa
    34): as seis cópias de 26/06 ficam como estão.
41. **Passar a origem reescreve o título do ensaio** no sistema e na Agenda (`🟧 ENSAIO — <novo
    evento>`), pela `update_event` da edição do ensaio, com aviso se o Google falhar — senão a
    Agenda mostraria o ensaio com o nome de um evento cancelado ou apagado. Ligar ou desligar um
    evento que **não** é a origem não mexe no título (premissa 34).

_Premissas 42 e 43: acrescentadas com a oitava rodada de 13/10 (Q19). Nenhuma é de dinheiro; o que
a regra do dono não fecha e muda o que o artista vê é a Q21 — _nona rodada: respondida C; as duas
premissas continuam como estão (a C só diz quando se pergunta, não onde se grava)_._

42. **"Grupo de vários dias" (Q19) = grupo comercial cujos eventos vivos caem em mais de uma
    data.** O dono falou de dias ("um ensaio para os 5 dias"): vale para o grupo do musical (Q1 =
    B), o de SHOW da 3b e o feito à mão com dias diferentes (hoje três de R&I, nenhum com ensaio
    — seção 3, K). O grupo de palcos no mesmo dia (o corporativo de 27/06: catorze eventos
    numa data, oito ensaios, cada um marcado no seu palco) segue a regra de hoje — cada ensaio vale
    para o evento em que foi marcado e para os que a equipe ligar —, para nada mudar no que se faz
    nele. A data é a de início no fuso de São Paulo (`start_at` é horário de parede). Se o dono
    quiser a regra também nos palcos do mesmo dia, troca-se a condição, sem tabela nova.
43. **"Só estes dias" mora em `ensaio_eventos`, uma linha por dia escolhido do próprio grupo,
    inclusive o dia em que foi marcado**; ensaio do grupo sem linha para um dia do grupo = "todos os
    dias". Assim "só o dia em que foi marcado" (uma linha, a da origem) se distingue de "todos"
    (nenhuma) sem coluna nova, e a ligação a evento de fora (Peça 3) continua na mesma tabela — ela
    soma ao dia, não tira o "todos". O `POST …/ensaios/<id>/eventos` continua recusando a própria
    origem e os dias do próprio grupo (esses se escolhem em "Vale para"). **Na subida**, a migration
    grava "só o dia em que foi marcado" (a linha da origem) para cada ensaio vivo de grupo de vários
    dias que **já** tem mais de um ensaio — os grupos de SHOW da noite 6 à 7, quando cada dia pedia
    o seu, e os feitos à mão —, para nenhum artista ver um ensaio a mais nem a menos no dia seguinte
    ao deploy; grupo com um ensaio só não ganha linha (passa a valer para todos, a regra do dono).
    No espelho não há nenhum caso (seção 3, K); recontar em produção antes do specify.

## 9. Dependências e encavalamento

**Aviso para a tarefa manual do Jundiaí (do dono, agora, sem código).** Os eventos 1321–1323
vieram do Google. Vaga criada pelo botão de **personagem** que não esteja no título é apagada no
sync seguinte — com e-mail de remoção se já tiver talento (seção 2.2). Dois jeitos seguros hoje:
(a) criar as vagas como **apoio**; ou (b) escrever as vagas no título, no Google, separadas por
`+` (é como o 354 ganhou os nove personagens) — menos "Coordenador", "Técnico de Som", "Técnico
de Som (Presença)" e "Maquiador", que o sync **tira** do título e nunca vira vaga de personagem
(`RESERVED_TITLE_NAMES`, `routes.py:86-91, 1905-1914`): esses só pelo botão de apoio. O botão
"Sincronizar" da tela do evento passa pela mesma reconciliação (`agenda_write.py:677-705`;
`routes.py:4209`), não só o sync automático. E o "Transporte" lançado como cachê no 1321 baixa a
comissão do responsável em R$ 75,00 (5% de 1.500) — se a intenção era repasse de transporte, é
Gasto Extra.

~~**Não depende de nenhum item para subir.**~~ _(13/10, sexta rodada.)_ **Depende da noite dos
dias da 3b** (Q1 = B: os outros dias nascem pelo endpoint dela; seção 4, "Vários dias" e
premissa 35), **da 1b** (cancelar o musical agrupado; a Q10 = C usa o desconto dela; o 1b-Q11 é o
sino da Q14) e **da 1e** (o lançamento no próximo repasse da Q10 = C; a coluna `motivo`). Na ordem
A do `ENCAVALAMENTO.md` as três vêm antes (1b na noite 2, 1e na 4½, dias da 3b na 6, 2b na 7): a
ordem não muda. _(Sexta rodada: deixou de depender do 3a — a Q4 = B não leva BV, o acréscimo é
comissão do vendedor; só o BV da contratação Manto embutida, premissa 16, usa o mecanismo do 3a, e
o 3a sobe na noite 1.)_ A Q10 = C _(respondida em 13/10, quinta rodada)_ usa o desconto no próximo
repasse da 1b; pagar quem passou a ter direito no próximo repasse aproveita a peça do item
próprio **1e** (1b-Q12 = B). _(Saiu: a Q9 = D ou E usaria o sino da 1b e um e-mail novo — a Q9
saiu A.)_ _(13/10, sétima rodada.)_ As dependências não mudam: a Q15 = B põe a Peça 3 por cima do
que a **1b** (noite 2) e a **239** (em produção) fazem com o ensaio do SHOW, e o 2b continua depois
delas; a 1c-Q3 (o ensaio do cancelado) é construída na 1b e só **ajustada** aqui (seção 4, Peça 3,
"Quem constrói o quê"). A Peça 3 **fica no 2b, na noite 7** — recomendação, não decisão: mover para
antes não conserta nada (sem ligação gravada as regras de hoje são exatas) e pesaria a 1b; se o dono
quiser o caso corporativo antes, ela vira item próprio logo depois da 1c (noite 3½), levando o
ajuste da 1b. A ordem A não muda com a recomendada.

**Recados da nona rodada (14/10) — para os outros planos e para o mapa** (desta vez a 3b e a 1b
foram editadas direto, só onde citavam a 2b-Q21 como aberta — seção 11 de cada uma):

- **3b** — a **2b-Q21** saiu **C**, a recomendada: no grupo de SHOW dos dias, a partir da noite
  7, o primeiro ensaio vale para todos os dias sem pergunta; ao marcar outro num grupo que já tem
  ensaio, a tela pergunta "Vale para: todos os dias do grupo / só estes dias" e não salva sem a
  escolha. Nada muda no código nem no tamanho da 3b; a premissa 24 e o cenário 44 de lá ficam.
- **1b** — o mesmo: o cancelamento de um dia segue "Cancelar um dia do grupo" (Peça 3), com os
  ensaios de "todos os dias" e de "só estes dias" que a C produz. Nada muda no código nem no
  tamanho da 1b.
- **Mapa (`ENCAVALAMENTO.md` e `DUVIDAS.md`)** — 2b: **~129 tarefas** (sem mudança; a C era a
  recomendada e já estava contada), migration igual, **nenhuma dúvida aberta**. Ordem A: não muda.

**Recados da oitava rodada (13/10) — para os outros planos e para o mapa** (o 2b não edita os
outros arquivos; quem consolida leva) _(nona rodada: a 2b-Q21 foi respondida C; onde abaixo ela
aparece como "aberta" ou "R: C", vale como histórico — ver os recados da nona rodada, acima)_:

- **3b** — a **2b-Q19** foi respondida com regra nova: "Se tem apenas um ensaio para os 5 dias,
  significa que é apenas 1. Agora se vários forem marcados e associados, significa que são
  diferentes ensaios." Vale para o grupo de SHOW dos dias da 3b (premissa 42 daqui). (a) A
  premissa 24 de lá continua: cada dia nasce com "precisa ensaio" e o e-mail ao Ensaio; o código da
  3b não muda. (b) Da noite 6 à 7 a fila cobra cada dia à parte e o portal mostra o ensaio só no dia
  em que foi marcado (a regra de hoje); a partir da noite 7, o ensaio único do grupo vale para todos
  os dias, e com vários cada um vale para os dias escolhidos (~~Q21, aberta aqui: se marcar já
  associa~~ _nona rodada: Q21 = C — o primeiro vale para todos sem pergunta; ao marcar outro, a
  tela pergunta "Vale para"_). (c) O cenário 44 de lá ("cancelar só o dia SHOW cancela o ensaio dele e deixa o do
  principal") continua certo **até a noite 7**; a partir dela, com um ensaio só no grupo, cancelar
  o dia não o derruba (vale para os que ficam), e com o ensaio "só deste dia" o cenário vale como
  está — a 3b cita a regra e manda o caso para os cenários 44 e 45 daqui. (d) Os ensaios de grupos
  de SHOW marcados na janela entre as noites 6 e 7, quando o grupo tem mais de um, ganham "só o dia
  em que foi marcado" na subida do 2b (premissa 43) — nada muda para o artista no dia seguinte.
- **1b** — o recado (a) da sétima rodada ganha o grupo: **cancelar um dia de um grupo de vários
  dias** (o musical **e** o SHOW da 3b) segue "Cancelar um dia do grupo" (seção 4, Peça 3): o ensaio
  único e os de "todos os dias" continuam para os dias que ficam (a origem e o título passam ao dia
  vivo mais cedo, ou ao novo principal no corte só do 1º dia); o de "só estes dias" perde o dia e
  cai quando era o último; cancelar todos os dias derruba todos. O que a 1b constrói continua
  **exato até a noite 7** (sem leitura do grupo, cada ensaio é do dia em que foi marcado); a 2b
  troca a chamada por `ensaios_so_deste`, que já traz a regra do grupo, e o sino diz para quais dias
  o ensaio continua. Nada muda no código da 1b.
- **302 (portal, em produção)** — "Antes do evento" passa a mostrar, em cada dia de um grupo de
  vários dias, o ensaio que vale para aquele dia (o único do grupo em todos; com vários, os seus).
  Mesmo payload; o verify da 302 roda de novo.
- **4c** — o link da ficha de acessórios na tela do ensaio, um por evento servido: no grupo de
  vários dias, um por dia a que o ensaio vale (ou um só, do principal — decisão de tela da 4c).
- **Mapa (`ENCAVALAMENTO.md` e `DUVIDAS.md`)** — 2b: **~129 tarefas** (era ~125; 122 a 137),
  migration igual (cinco colunas e uma tabela; o "Vale para" mora em `ensaio_eventos`, premissa
  43); **Q18 = A, Q19 regra nova, Q20 = A**; **uma aberta nova, a Q21** (se marcar um ensaio num dia
  do grupo já o associa àquele dia — R: C, a tela pergunta ao marcar o segundo); a Peça 3 passa de
  ~23 a **~27** tarefas e a leitura do grupo vale para **todo grupo de vários dias** (musical e
  SHOW). Encostam: 2b-Q21 × 3b (premissa 24 e cenário 44 de lá); 2b-Q19/Q21 × 1b (cancelar um dia
  do grupo). Ordem A: não muda.

**Recados da sétima rodada (13/10) — para os outros planos e para o mapa** (o 2b não edita os
outros arquivos; quem consolida leva) _(oitava rodada: a 2b-Q18, a Q19 e a Q20 foram
respondidas; o que dizem delas abaixo como "R:" ou "recomendada" vale como histórico — ver os
recados da oitava rodada, acima)_:

- **1b** — (a) a 2b-Q14 saiu **A** (era recomendada): o recado (c) da sexta rodada vale como
  está, e agora para **todo** tipo de evento (2b-Q15 = B), não só o musical — o SHOW cancelado
  também deixa de derrubar o ensaio que serve a outro show. (b) O sino `evento.cancelado`
  (`notificar_evento_cancelado`) passa a sair também quando o ensaio só perdeu o evento e continua
  para outros, com a frase "o ensaio de DD/MM continua para <evento>"; a condição que a 1b escreve
  ("algum dia cancelado tinha ensaio") continua certa até a noite 7 — o 2b troca. (c) A passagem
  da origem reescreve o título do ensaio na Agenda (premissa 41): no corte só do 1º dia do musical,
  o título vai ao novo principal. (d) Cenários 11, 16c e 44 de lá rodam de novo com o 2b.
- **3b** — a 2b-Q15 = B abre o ensaio compartilhado ao SHOW, e a **2b-Q19** (nova, recomendada B)
  pergunta se, no SHOW de vários dias, o ensaio de um dia vale para todos os dias do grupo. Com a
  B nada muda na 3b (premissa 24 de lá: cada dia pede o seu ensaio; o cenário "cancelar só o dia
  SHOW cancela o ensaio dele e deixa o do principal" continua certo, salvo ensaio que a equipe
  ligou a outro dia). Com a A, a leitura do grupo do 2b passa a valer para o grupo de SHOW e esse
  cenário da 3b muda (o ensaio de um dia continua para os outros); a pergunta fica aqui porque a
  leitura do grupo é do 2b; a 3b deve citá-la.
- **1c** — nada a mudar: o 2b reusa as recusas do cancelado (marcar e vincular ensaio), a busca
  filtrada e o "agendado" sem ensaio cancelado que a 1c constrói (seção 4, Peça 3).
- **1e** — a 1e-Q9 saiu **A**: o ramo da linha `vendedor_edu` no acerto da 1e **saiu deste item**
  (−1 a 2); a 1e já registrou (premissa 29 de lá: a base dos 5% desconta a comissão do vendedor
  como ela está no evento — a conta é do 2b, `_event_commission`). Nada mais.
- **4c** — com a Q15 = B o link da ficha de acessórios na tela do ensaio vira um por evento
  servido também entre shows, não só no musical.
- **302 / 303 / 239** (em produção) — o portal lê o ensaio compartilhado também do SHOW (Q15 = B);
  com a **Q13 = C** a 303 ganha o desconto da vaga do fornecedor pré-escalada no EducaManto
  (`sumico_ops.py:188-195`); a saída de SHOW da 239 deixa de apagar o ensaio que serve a outro
  evento (só desliga) — `verify_239b.py` e os cenários de troca de tipo do `verify_303` rodam de
  novo.
- **6b** — nada a mudar: o cachê da vaga paga do fornecedor dos técnicos é cachê de vaga (custo do
  evento, Planilha), como o do técnico do SHOW — não é Gasto Extra nem custo de canal.
- **Mapa (`ENCAVALAMENTO.md` e `DUVIDAS.md`)** — 2b: **~125 tarefas** (era ~118), migration igual
  (cinco colunas e uma tabela); **Q11–Q17 respondidas** e **três abertas novas** (Q18 — teto da
  vaga paga do fornecedor, R: A; Q19 — ensaio no SHOW de vários dias, R: B; Q20 — vagas de som na
  correção SHOW → EducaManto, R: A); na linha do 2b, "o fornecedor dos técnicos recebe fora das
  vagas (Q6 = A)" vira "**vaga paga como no SHOW** (Q13 = C); presenças sem valor (Q6)"; a Peça 3
  passa de ~19 a ~23 tarefas e vale para **todo** evento que tem ensaio (Q15 = B), mudando a saída de
  SHOW da 239; a noite 7 ganha "e troca na saída de SHOW o apagar do ensaio compartilhado por
  desligar". Encostam: 2b-Q19 × 3b (premissa 24 de lá); 2b-Q18 × 2b-Q3 (a mesma conta do teto).
  Ordem A: não muda.

**Recados da sexta rodada (13/10) — para os outros planos e para o mapa** (o 2b não edita os
outros arquivos; quem consolida leva):

- **3b** — (a) a ordem técnica da 2b-Q1 = B: **a peça "criar os dias do grupo" fica na 3b**
  (noite 6), e o 2b reusa (noite 7) — não se inverte nada; o 3b registrou as duas saídas sem
  decidir, e esta é a escolhida aqui (premissa 35), com o porquê: é a ordem A, a 3b dos dias já
  depende da 1b e não ganha dependência nova, e o 2b fica com a ponta do EducaManto (ligar cada dia
  à página e à equipe), que é dele. (b) A ponta: o corpo do `POST /api/events/<id>/dias-adicionais`
  ganha `educamanto?: {pagina, sessoes}`; com ela o endpoint não lê `dias_adicionais` do orçamento
  comum e chama `vagas_da_pagina`/`gravar_pagina_na_criacao` do 2b no lugar de `orc_caches` — a
  função do dia do grupo tem de aceitar a equipe pronta (a 3b já a desenhou "sem saber de qual
  orçamento veio"). (c) "Criar este dia" e a lista "Dias deste orçamento" da aba Comercial também
  servem ao principal do musical, com os dias da página. (d) O dia de um EducaManto pede ensaio e
  manda o e-mail ao Ensaio como o dia de SHOW (premissa 24 da 3b), um por dia. (e) As +~3 tarefas da
  ponta ficam no 2b, não na 3b.
- **1b** — (a) a comissão do vendedor do EducaManto (linha com `parte = "vendedor_edu"`) no
  cancelado usa a **mesma função do retido**, com a coluna `educamanto_comissao_vendedor` como
  valor cheio: proporcional ao retido, na data original; trocado o vendedor do cancelado (1c-Q11 =
  C), passa ao novo, e o antigo devolve pela 1b-Q16. (b) A coluna `educamanto_comissao_vendedor`
  entra na lista do que a passagem da venda leva quando só o 1º dia é cancelado (1b-Q5 = B), ao
  lado dos 14 campos comerciais; `educamanto_quote_id`/`educamanto_pagina` continuam fora (são de
  cada dia). (c) "Todo ensaio vivo do evento cancelado é cancelado" passa a ser "todo ensaio que
  serve **só** a ele" — o compartilhado segue a **2b-Q14** (~~recomendada~~ _= A, sétima rodada_:
  continua para os outros; se o cancelado era a origem, a origem passa ao próximo vivo); a função `ensaios_so_deste(event)`
  é do 2b; o sino `evento.cancelado` à equipe de Ensaio diz que o ensaio continua. (d) Os
  cenários 11 e 16c da 1b rodam de novo com a linha do vendedor.
- **1c** — a busca de "Serve também a" (ligar ensaio a mais eventos) não oferece cancelado
  (1c-Q2), e a ligação a um cancelado é recusada com o motivo; a linha de leitura do orçamento
  EducaManto na tela do cancelado não tem ação. Nada muda na trava da tela do cancelado.
- **1e** — a 1e-Q7 = B virou desenho aqui: a linha da comissão do vendedor no EducaManto é
  construída pelo **2b** (+3 a 5 tarefas, contadas na seção 10), com `payable_from` = dia do
  evento (1e-Q6), sem `motivo` (é comissão da venda), e ~~fica **fora do acerto da 1e**, como toda
  comissão EducaManto até o repensar (1e-Q1)~~ _(conferência da sexta rodada)_ se a subida dela
  depois de paga entra no acerto da 1e é a **1e-Q9**, ~~aberta lá (recomendada B: sim, como em toda
  venda; o ramo, +1 a 2, é **deste** item, que cria a linha e sobe depois na ordem A)~~ _(sétima
  rodada: **= A** — não entra; depois de paga não muda mais; o ramo saiu)_; a do
  responsável fica fora (1e-Q1). A coluna `commission_payments.parte` é do 2b; a 1e
  sobe antes e não precisa dela. A **2b-Q11** (o acréscimo sai da base dos 5%?) é pergunta daqui,
  mas encosta no repensar da 1e-Q1; vale a 1e citá-la. A 1e-Q7 deixa de dizer "na E da 2b-Q4" —
  a 2b-Q4 saiu B, e o acréscimo inteiro é a comissão do vendedor.
- **4c** — (a) com a 2b-Q7 = B todo EducaManto pede ensaio: na 4c-Q6 = A ("só nos shows — os que
  pedem ensaio") o EducaManto entra; os números da 4c (seção 3.4, "nenhum evento de outro tipo tem
  `needs_rehearsal`") mudam depois do 2b. (b) O link "Ficha de acessórios do show" que a 4c põe na
  tela do ensaio (`EnsaioOwnPanel`) passa a ser um por evento a que o ensaio serve (Peça 3).
- **302 / portal** (em produção) — `_antes_do_evento` passa a ler o ensaio por pai **ou** ligação
  (e grupo, com a Q16 = A); mesma forma de payload, uma consulta só. O verify da 302 roda de novo.
- **303** (em produção) — `_delete_event` passa a origem do ensaio compartilhado antes de apagar
  (inclusive no apagamento do vazio pelo sync); a ligação não prende evento (`PresoAoEvento` não
  muda); ~~com a Q13 = A~~ _(conferência da sexta rodada: só com a Q13 = C — a recomendada agora é
  a A, Gasto Extra, sem vaga)_ _(sétima rodada: **Q13 = C** — vale)_ a vaga do fornecedor pré-escalada não conta como escalado também no
  EducaManto (`sumico_ops.py:188-195`). O verify da 303 roda de novo.
- **Mapa (`ENCAVALAMENTO.md` e `DUVIDAS.md`)** — 2b: **~118 tarefas** (era ~98), migration de
  **cinco colunas e uma tabela** (era três colunas), **seis abertas** (Q11–Q16; Q1–Q10
  respondidas) — _conferência da sexta rodada: **sete** (mais a Q17), e a 1e-Q9 nova encosta na
  Q12_; dependências: dias da 3b (noite 6), 1b, 1e — a ordem A fica como está (noite 7),
  e o texto da noite 7 ("reusa o 'criar o dia do grupo' da noite 6") continua certo; sai "com a
  2b-Q4 = E usa o BV proporcional com PIX da 3a". Encostam: 1e-Q1 × 2b-Q11; 3a-Q8 × 2b-Q12 (a
  mesma régua do valor em reais); 4c-Q6 × 2b-Q7. A Peça 3 (ensaio compartilhado, ~19 tarefas) é o
  corte natural se a noite 7 apertar. _(Superado pelos recados da sétima rodada, acima: ~125,
  Q18–Q20 abertas, Peça 3 ~23.)_

- **1b** (dinheiro do cancelamento): mesmo arquivo de regra (`comissoes_ops.py`), funções
  diferentes — 1b reescreve a comissão do cancelado; 2b só lê o beneficiário e acrescenta uma
  chamada de `sincronizar_comissao` em `update_event_basics`. A 1b-Q2 (BV e comissão EducaManto
  de evento cancelado — era a 1b-Q4 antes da revisão de negócio de lá) foi respondida em 06/10:
  cancelado o evento, BV e comissão caem; se sobrar multa contratual (o retido), os dois saem
  proporcionais a ela, na data original do evento. Vale para a comissão do responsável
  EducaManto e não muda com o 2b. **Migration**: 1b cria ~~duas~~ três tabelas _(costura de
  13/10, quarta rodada: a terceira é o elenco escalado no ato, `event_cancellation_elenco`)_; a do 2b encadeia
  depois da que subir primeiro (uma `head` só — conferir `down_revision` no dia). Verify cruzado
  de comissão: o cenário 20 daqui e o cenário 11 de lá usam o mesmo evento EducaManto de teste.
  _(Segunda rodada de 06/10.)_ A multa ao elenco não diminui a comissão do responsável nem o BV
  (1b-Q10 = A: os dois seguem a proporção do retido; a multa é custo na DRE e pagamento na
  Planilha). Cancelar só o 1º dia passa a venda ao dia seguinte (1b-Q5 = B): o que isso pede do
  2b está na seção 4 ("Grupo", i a iv) e no cenário 34; o "passar a venda" mora em `group_ops`,
  que o 2b ~~também toca (Q1 = A)~~ _(sexta rodada: não toca mais — Q1 = B usa o endpoint da 3b)_.
  Pela resposta, as comissões do responsável e do vendedor (Q4, sexta rodada) passam com a venda
  (a data segue a 1b-Q18) e o ensaio que era só do antigo 1º dia cai com ele (o compartilhado,
  2b-Q14); o mês da DRE e da Planilha do BV quando o dia seguinte cai noutro mês é a 1b-Q13,
  ~~aberta~~ _(13/10)_ respondida em parte (a comissão segue a data de venda; o mês da receita é
  confirmação **1b-Q15**, ~~aberta~~ _(13/10, quarta rodada)_ **= A**: a DRE do mês do novo 1º
  dia), que não toca o 2b. Em todo
  cancelamento o elenco escalado recebe o e-mail, uma vez por pessoa no grupo, quem recusou o
  convite não recebe, e a equipe de Ensaio recebe o sino quando havia ensaio (1b-Q11 = B).
  _(Costura de 13/10, quarta rodada)_ A **1b-Q16** (~~aberta lá~~ _13/10, quinta rodada: **= A**, o antigo devolve como desconto numa comissão futura_: trocado o vendedor de um
  cancelado, o antigo devolve a comissão do retido que já recebeu?) é a irmã da **Q10** daqui do
  lado do cancelado — as duas perguntam o que acontece com a comissão paga a quem deixou de ter
  direito, e as duas recomendam a régua da D14 (o antigo devolve no próximo repasse, o novo
  recebe inteira: Q16 = A lá, Q10 = C aqui) — _(quinta rodada)_ e as duas saíram assim. ~~Na EducaManto a troca de vendedor do cancelado não move comissão (é do
  responsável), então a 1b-Q16 não alcança o musical.~~ _(Conferência da sexta rodada: com a Q4 =
  B e a 1e-Q7 = B o EducaManto tem a linha do vendedor; trocado o vendedor de um cancelado, ela
  passa ao novo e o antigo devolve pela 1b-Q16 — recado (a) à 1b, no topo desta seção. A do
  responsável não muda com a troca de vendedor.)_
- _(Costura de 13/10)_ **1e** (comissão que acompanha a venda depois do repasse — plano
  `1e-comissao-acompanha-a-venda.md`, noite própria entre a 4 e a 5 da ordem A, **antes** do 2b):
  (a) a regra da 1e **não age** na troca de tipo (cenário 17 de lá, premissa 9): a troca de tipo
  com comissão paga é a **Q10** daqui; a 1e lê o tipo da linha paga pelo `payable_from` sem a
  marca da 299 — o plan dela confere se basta. (b) A régua da troca de **vendedor** é a mesma nos
  dois planos: a diferença vai a quem recebeu e a troca não move comissão (premissa 8 de lá — a
  1e-Q3 saiu por isso; a Q10 daqui diz o mesmo no "Por que importa"). (c) A **1e-Q1** ~~(aberta:
  na EducaManto, a diferença também nasce quando o cachê cai?) encosta aqui: com a A de lá, o
  resync das telas passa a percorrer os EducaManto com comissão paga~~ _(13/10, quarta rodada:
  respondida sem nenhuma das três — "precisamos repensar sobre essa comissão no lucro". A 1e não
  cria acerto para a comissão EducaManto, e a regra dos 5% do lucro vai ser repensada numa
  conversa do dono, que vira item próprio — não é deste plano nem da 1e. Até lá o 2b constrói
  sobre a regra de hoje (o beneficiário e a base de `_event_commission`), sem mudá-la; quando a
  regra nova vier, o que o 2b mostra — a frase da troca com os valores (Q5, premissa 29) e a
  Q10 — segue o que ela disser.)_ Continua o contato de arquivo: este item mexe no custo
  do elenco que entra na base (`_event_cost`, `_group_cost`) — mesmo `comissoes_ops.py`, uma
  branch de cada vez; e as vagas do musical que nascem aqui (com o teto da Q3) são as que fazem
  esse custo mudar depois do show. (f) _(13/10, quarta rodada)_ **1e-Q2 = C com regra nova** (a
  taxa de cada evento é a que valia na data de venda; mudar a padrão só vale dali em diante).
  **Conferido no código** (`git show HEAD:`): a comissão EducaManto tem taxa própria nas mesmas
  Configurações (`site_settings.educamanto_commission_rate`, gravada em `config_ops.py:43-48`,
  lida em `_educamanto_commission_rate`, `comissoes_ops.py:584-587`) e é lida na hora do cálculo,
  como a padrão de 2,5% (`_get_commission_rate`, `:590-596`): hoje, mudar os 5% muda toda
  comissão EducaManto ainda não paga. A taxa do evento (`commission_rate`), quando preenchida,
  vale para as duas (`:669-674`). ~~As palavras do dono ("a comissão configurada no dia 12/10")
  alcançam as duas taxas configuradas; se a dos 5% entra na regra é da 1e e da conversa da
  1e-Q1 (a taxa é parte da regra que vai ser repensada), não daqui. Para o 2b, a troca de tipo
  calcula a comissão de quem passa a receber com a taxa **daquele tipo** vigente na data de
  venda do evento — a peça que guarda a taxa é da 1e, e a frase do aviso (Q5) a lê.~~
  _(conferência da quarta rodada)_ A 1e-Q2 perguntou pela taxa do evento e pela padrão de 2,5%;
  a EducaManto não estava na pergunta, e a 1e a deixa **como hoje** (configuração do dia, sem
  histórico) até o repensar da 1e-Q1 (premissa 20 de lá). Se o dono quiser a data de venda também
  nos 5%, é da 1e e da conversa da 1e-Q1, não daqui. _(Costura de 13/10, quarta rodada: a
  premissa 20 da 1e foi riscada na conferência de lá e virou a **1e-Q6**, aberta — "até o
  repensar, a taxa EducaManto também segue a data de venda?", recomendada A, sim, +1 tarefa na
  1e. A pergunta é da 1e; o 2b não decide.)_ _(Quinta rodada: a 1e-Q6 saiu com regra nova — a
  data de realização manda no **quando**, item g — e não fala da taxa; a 1e a deixa como hoje,
  a do dia, até o repensar.)_ Para o 2b, a troca de tipo usa a taxa que a
  1e deixar para cada tipo: na troca para fora, a do vendedor vigente na data de venda; na troca
  para EducaManto, a EducaManto como a 1e a fixar. A peça que guarda a taxa é da 1e, e a frase do
  aviso (Q5) a lê — o 2b não decide nenhuma das duas. (d) A 1e lembra duas trocas de tipo **sem ninguém tocar no
  evento**: o sync do Google reescrevendo o título (a **Q8** daqui) e apagar o responsável
  EducaManto nas Configurações (`config_ops.py:40-41`, citado lá), que devolve toda EducaManto ao
  ramo comum — a Q10 vale para as duas. (e) Com a ~~Q10 = B ou C~~ Q10 = C _(13/10, quinta
  rodada)_, o lançamento no próximo repasse é a peça da 1e (que vem antes na ordem A); o desconto
  do outro, a da 1b. (g) _(13/10, quinta rodada)_ **1e-Q6 — nenhuma das duas, regra nova**: "se um
  evento EducaManto foi realizado dia 1/10, a comissão desse evento (tanto do vendedor quanto do
  [responsável]) deverá ser paga no dia 5 do mês seguinte". **Conferido no código** (`git show HEAD:`):
  a do **responsável** já é assim — a linha EducaManto grava `payable_from` = dia do evento
  (`_sync_commission_payment`, `comissoes_ops.py:842-846`) e o repasse a lê por
  `coalesce(payable_from, sale_date, …)` (`ciclo_de_pagamento_expr`, `:186-216`), desde a 109;
  nada muda no 2b por isso, e a Q10 = C usa essa data (seção 4, "Comissão"). A do **vendedor** não
  existe: o evento EducaManto tem um beneficiário só, o responsável (`_commission_beneficiary`,
  `:643-653`); o vendedor do evento não recebe nada pelo sistema, e o que a calculadora EducaManto
  chama de "comissão do vendedor" é o acréscimo da Q4, pago por fora. As palavras do dono
  pressupõem uma comissão do vendedor no EducaManto — é a **1e-Q7**, ~~aberta lá~~ _(sexta rodada:
  **= B**, "a comissão dele é só o que ele coloca a mais na hora da venda, na calculadora", com a
  2b-Q4 = B, "esse acréscimo do vendedor é a comissão do vendedor")_. Os quatro pontos que mudam
  no 2b estão desenhados na seção 4, "Comissão do vendedor": a criação pela página leva ao evento o
  acréscimo **inteiro** como comissão do vendedor (linha própria, `parte = "vendedor_edu"`,
  `payable_from` = dia do evento); a frase da troca de tipo lista as partes; a Q10 = C vale por
  parte; e o cartão "Comissão" mostra dois nomes. ~~Fica fora do acerto da 1e.~~ _(Conferência da
  sexta rodada: se entra no acerto da 1e é a **1e-Q9**.)_ _(Revisão da sétima rodada: a 1e-Q9 saiu
  **A** — fica fora do acerto; depois de paga, não muda mais até o repensar.)_ Abriu a **2b-Q11**
  (sai da base dos 5%?) e a **2b-Q12** (acompanha a venda?). Também pela 1e-Q6: no musical de vários
  dias cujo 1º dia é cortado (1b-Q5 = B), a 1b mantém a linha do responsável na data do dia
  cortado (cenário 42c de lá, "mesmos valores e datas"); com a data de **realização** mandando,
  qual dia vale — o cortado, que não aconteceu, ou o novo 1º dia, como a 1b-Q15 = A fez com a DRE
  — é da 1b/1e, não daqui. _(Costura de 13/10, quinta rodada: virou a **1b-Q18**, aberta lá —
  recomendada A, a data do novo 1º dia, a da realização, sem a marca que a 1b criaria; com a B, a
  data do dia cortado. Nada muda no 2b em nenhuma das duas.)_ _(Revisão da oitava rodada: a 1b-Q18
  saiu **A** na sexta rodada — "passa para o próximo mês mesmo".)_
- _(Costura de 13/10)_ **Hotfix da taxa e do vendedor** (registrado pela 1e, seção 9; Nível 2,
  antes da 1e): a tela nova deixa a Comercial trocar o vendedor de qualquer evento e mudar a taxa
  de comissão (no Jinja, a Comercial só preenche o vendedor vazio, e a taxa é só do Superadmin).
  Encosta aqui porque, quando um evento sai de EducaManto, quem passa a receber é o **vendedor**
  do evento (Q5 e Q10): com o campo aberto, a Comercial poderia pôr-se como vendedora antes ou
  depois da troca. Nenhuma opção da Q5 nem da Q10 muda; o hotfix sobe antes deste item na ordem A.
  E a taxa do evento, quando preenchida, substitui também os 5% do responsável EducaManto
  (`_event_commission`, `comissoes_ops.py:669-674`, aberto por `git show HEAD:`): o mesmo campo
  aberto alcança a comissão do musical.
- **1c** (sinalizar cancelados): _(segunda rodada de 06/10)_ deixou de ser "sem regra em comum".
  A regra geral das respostas à 1c — o cancelado não aparece no calendário nem nas outras telas,
  nem em lista de escolha, e ver o que houve é função da página de Cancelamentos (1c-Q2 e 1c-Q4);
  o cancelado recusa escalar ou convidar artista, link de avaliação e figurino (1c-Q5) — vale para
  as listas que o 2b cria: `eventos` do histórico EducaManto e do prefill só com vivos (premissa
  31). O endpoint dos dias (com a ponta do musical) e a ligação de ensaio (Peça 3) recusam o
  cancelado (409, com o motivo); _(sexta rodada: o `PATCH …/educamanto` saiu com a Q2 = B)_.
  ~~Se a tela do cancelado ainda aceita trocar o tipo é a **1c-Q7**, aberta, para todo cancelado; o
  2b segue (cenário 24).~~ _(13/10)_ **1c-Q7 = A, com os dados de venda editáveis**: a tela do
  cancelado só consulta, menos valores e pagamentos da venda; a troca de tipo é recusada pela
  trava da 1c (cenário 24). Convém a 1c subir antes do 2b; se não, a troca passa como hoje, sem
  efeito em dinheiro, até a trava chegar. ~~A 1c-Q7 conta o cartão do orçamento EducaManto entre os que "continuam
  editáveis" no cancelado — não é assim~~ _(costura de 06/10: a 1c-Q7 e a seção 9 da 1c foram
  corrigidas — o que lá segue a Q7 é a troca de tipo)_: desde 02/10 o cartão fica sem ações no
  cancelado (409), em qualquer resposta de lá. A fila do Ensaio, que o 2b passa a alimentar
  (Q7), já tira o cancelado (`app/api/dashboard_service.py:157`). ~~O plano 1c diz "2b: sem
  encavalamento (não toca cancelado nem agenda)" — o 2b toca~~ _(o plano 1c já registra)_: lista
  os eventos de uma página no histórico. Possível encontro de
  edição em `EventHeader.tsx` e `agenda_read.py` (selo de cancelado × rótulo do tipo) — rebase
  simples.
- **1d** (298b): nada em comum.
- **2a** (solicitar cancelamento): mesma onda; toca `agenda_write.py` em endpoints diferentes e,
  com a 2a-Q2 = B, uma coluna em `calendar_events` — segunda migration na mesma tabela, encadear.
  Podem subir no mesmo deploy.
- **3a** (BV do orçamento chega ao evento): mesmo ponto do `EventCreatePage.tsx` (`:428-432`) e o
  mesmo `_create_event_row`. As respostas de 06/10 do 3a são a base da Q4 reescrita: o BV é
  definido na calculadora e acompanha a venda final na mesma proporção (3a-Q1 = B), evento com
  BV exige o PIX de quem recebe (regra nova) e, quando a venda é digitada à mão, o BV não entra
  sozinho: a tela alerta e pede atenção (3a-Q2 = A com alerta). _(13/10, sexta rodada — Q4 = B e
  Q2 = B.)_ O acréscimo do vendedor não é BV, então nada do 2b passa pelo mecanismo do BV do 3a,
  e sem vínculo posterior não há o alerta no vínculo. Só o BV marcado na contratação Manto
  embutida usa o mecanismo do 3a (premissa 16; o 3a sobe antes, noite 1). A 3a-Q8 = A (o BV em
  reais acompanha a venda) é a régua que a **2b-Q12** ~~recomenda~~ _(sétima rodada: **= B**)_
  aplica à comissão do vendedor em reais — e o 2b **reusa a função** da 3a, `bv_que_acompanha`
  (premissa 39), em vez de escrever outra conta. Mesmos arquivos: quem subir segundo rebaseia o prefill.
- **3b** (calculadora: desconto e dias): os "dias adicionais" da D5 são o mecanismo que a Q1 = B
  pede — _(13/10, sexta rodada: Q1 = B)_ o 2b **reusa** o endpoint e a função "criar o dia do
  grupo" da noite dos dias da 3b, que sobe antes na ordem A, e acrescenta a ponta do EducaManto
  (recado no topo desta seção; premissa 35); se a ordem mudar e o 2b subir antes, ele escreve a
  peça e a 3b reusa (`ENCAVALAMENTO.md`, 5.3, ponto 9). `calculate_quote` é compartilhado com a
  contratação Manto embutida — o 2b **não** o toca. Mesmos arquivos: `EventCreatePage.tsx` (a
  fase 2 dos dias), `_create_event_core`, `agenda_write.py` (o endpoint dos dias). _(Segunda rodada de 06/10.)_ A 3b-Q4 = A (a proposta de
  vários dias lista os dias e mostra um total por opção de duração, sem preço por dia) é da
  proposta da calculadora comum; a do EducaManto não muda (premissa 30). A 3b-Q1 = A (desconto em %
  sobre o total) também é da calculadora comum: o EducaManto tem desconto e PIX próprios.
  _(13/10.)_ A **3b-Q7** (o acréscimo manual entra uma vez, por cima do valor; o BV é calculado
  sobre o total já com os acréscimos, antes da nota) muda `calculate_quote`, que a contratação
  Manto embutida reusa: o preço dela acompanha a 3b sozinho (premissa 16), sem arquivo do 2b; o
  preço do musical e o acréscimo do vendedor são de `pricing_ops.py`, que a 3b não toca. Nenhum
  dos 39 orçamentos EducaManto tem contratação embutida, nem usa mais de 4h. ~~Na Q4 = E, o BV
  da calculadora EducaManto segue a mesma regra~~ _(sexta rodada: Q4 = B, a calculadora EducaManto
  não ganha BV)_. A 3b-Q2 = C, a 3b-Q3 e a
  3b-Q8 são da proposta e do desconto da calculadora comum: nada aqui.
- **4a** (aniversariantes): nada em comum (mexe em observações e portal do evento, não em tipo
  nem em vagas).
- **4b** (checklist do coordenador): a vaga "Coordenador" continua existindo no EducaManto
  (premissa 7); se o dono disser que no musical quem coordena é a Produção, a regra de "quem é
  coordenador" do 4b precisa saber.
- **4c** (ficha de acessórios): as vagas de elenco do EducaManto aparecem na aba Figurino e na
  impressão. _(Sexta rodada)_ Dois encontros novos — todo EducaManto pede ensaio (Q7 = B), o que
  muda a 4c-Q6 = A ("só nos shows — os que pedem ensaio") a ponto de incluir o musical; e o link
  "Ficha de acessórios do show" que a 4c põe na tela do ensaio passa a ser um por evento servido
  (Peça 3) — mesmo `EnsaioSection.tsx`, rebase (recado no topo desta seção).
- **5a** (luminária): nada em comum.
- **6a** (marketing: canal do cliente): o canal entra no orçamento da calculadora comum e é
  levado ao evento pelo prefill; se o dono quiser o canal também no orçamento EducaManto, o 6a
  pluga em `prefill_da_pagina`. Mesmo `EventCreatePage.tsx`.
- **6b** (gasto por canal e Desempenho): nada em comum — salvo o BV da contratação embutida
  (premissa 16), que entra no custo do canal parceiro da 6b (D8; 3a-Q1, 06/10). _(Sexta rodada,
  Q4 = B)_ O acréscimo do vendedor é comissão, não BV: não chega à 6b como custo de canal.
- **303 (em produção)**: ~~reaproveita o precedente de trocar a origem para `platform`
  (`sumico_ops.py:761-766`)~~ _(sexta rodada: sem vínculo posterior, Q2 = B)_; altera
  `sumico_ops.py` só com a Q13 = ~~A~~ C _(conferência da sexta rodada)_ (abaixo) e passa a origem do ensaio compartilhado em
  `_delete_event` (Peça 3; recado no topo desta seção). A trava
  `_suppress_calendar_event_writes` **não protege** o verify do 2b: ela cobre só a devolução ao
  Google (`app/config.py:145-169`, lida em `sumico_ops.py:713`); criar evento (`insert_event`,
  `agenda_write.py:880`) e editar o cabeçalho (`_push_cabecalho_ao_google`, `event_ops.py:541-558`)
  escrevem na Agenda real sem trava nenhuma — o verify depende do dublê da seção 6. E a ligação
  com a página **não prende** o evento ao sistema: `PresoAoEvento.vazio`
  (`sumico_ops.py:95-104`) olha venda, comprovante, contrato, escalado e grupo — como já não
  olha `orcamento_history_id`. Um dia do musical criado pela página, sem venda (a venda mora no
  1º dia), com as vagas ainda vazias e **ainda não agrupado** é "vazio": se alguém o apagar no
  Google, o sync o apaga do sistema, com as vagas e a ligação — _(sexta rodada)_ essa janela não
  existe com a Q1 = B: todo dia nasce no grupo, e grupo prende o evento (`:95-104`). Vaga vazia
  não conta como escalado em `preso_ao_evento` (`:184-186`); presença preenchida conta (é gente
  de verdade). Com a **Q13 = C** _(conferência da sexta rodada: era "= A"; a Q13 foi reescrita e a
  vaga paga virou a C)_ (a vaga paga do fornecedor já preenchida, como no SHOW), o técnico
  padrão pré-escalado num evento EducaManto contaria como escalado no código de hoje (a 303 só
  desconta a vaga automática em SHOW, `:188-196`) — contra a resposta do dono de 29–30/09 ("a
  vaga automática do técnico nunca conta"); por isso, com a Q13 = C o 2b **altera**
  `sumico_ops.py` para descontar essa vaga também em evento EducaManto. ~~Com A, B ou D (Gasto Extra
  ou fora do evento), não.~~ _(13/10, sétima rodada: a Q13 saiu **C** — o 2b altera
  `preso_ao_evento`, `sumico_ops.py:188-195`; cenário 42.)_
- **224 / cancelamento**: evento cancelado mantém a ligação com a página; como não há 1:1, nada
  precisa ser liberado. _(Segunda rodada de 06/10.)_ Mantém a ligação, mas não aparece nas
  listas do 2b (premissa 31).

_(Crítica de completude, 02/10 — o que faltava nesta seção.)_

- **1b-Q1 e 2a** (cancelar venda de vários dias): hoje cancelar o principal exige desagrupar
  antes (`cancel_ops.py:289-292`). A 1b-Q1 foi respondida em 06/10 — **C** ("pode-se cancelar
  todos os dias ou apenas alguns", sem desagrupar): cancelar o principal cancela todos os dias
  juntos, e um ou alguns dias que não o principal se cancelam sem desagrupar, com devolução
  parcial que diminui a venda do principal (retido e comissão acompanham); é construído na 1b.
  Cancelar **só o 1º dia**, mantendo os outros, foi respondido na segunda rodada (1b-Q5 = B): a
  venda passa ao dia vivo seguinte, que vira o principal, com os mesmos valores e datas, e o
  antigo 1º dia é cancelado como um dia qualquer, com a venda diminuindo. Com a
  Q1 = B daqui _(sexta rodada)_, **todo** musical de vários dias nasce agrupado e usa esse caminho (hoje: 1
  principal e 2 satélites no futuro, os do Jundiaí). O 2b não toca `cancel_ops.py` (_sétima rodada:
  salvo a chamada dos ensaios, Q14 = A_); os dias
  cancelados mantêm a ligação com a página e saem de toda conta de "evento vivo da página"
  (`cancelled_at IS NULL`, "Bordas"; cenário 34). _(Sexta rodada: o texto abaixo fala de "o ensaio
  ligado ao 1º dia", da antiga Q7 = A; com a Q7 = B todo dia pede ensaio, e o ensaio de um dia pode
  servir aos outros — Q16 —; cancelar um dia cancela os ensaios que são só dele, e o compartilhado
  segue a Q14. O resto vale.)_ _(Revisão da sétima rodada — Q14 = A e Q16 = A: o "resto" deixou
  de valer em dois pontos. A partir desta entrega, no musical o ensaio de qualquer dia serve a
  todos os dias vivos do grupo, então (1) cancelar só um satélite ou só o 1º dia **não** derruba o
  ensaio — se o dia cortado era a origem, a origem e o título passam ao novo principal (seção 4,
  Peça 3) —, e o musical **não** fica "sem o ensaio e fora da fila" nos outros dias; (2) o ensaio
  só cai com o último dia vivo. O texto abaixo descreve a regra da 1b **até a noite 7**, quando
  ainda não há leitura do grupo nem ligação — e ela é exata até lá. O SHOW de vários dias da 3b
  segue a Q19, aberta.)_ _(Oitava rodada — Q19, regra nova: o "todo ensaio de um dia serve a todos
  os dias" da nota acima vale para o ensaio **único** do grupo e para os de "todos os dias"; com
  vários ensaios, o de "só estes dias" cai quando cai o último dia escolhido (Peça 3, "Cancelar um
  dia do grupo"). Vale também para o SHOW de vários dias da 3b.)_ Dois efeitos que são da 1b, não daqui, e que o
  musical torna comuns: (a) o ensaio ligado ao 1º dia (Q7 = A) cai junto quando o musical inteiro
  é cancelado, com o sino à equipe de Ensaio e o e-mail aos artistas escalados, uma vez por pessoa
  mesmo escalada nos três dias (1c-Q3 = C e 1b-Q11 = B, trabalho da 1b) — o desenho de 06/10 da 1b
  cancela todo ensaio vivo ligado a cada dia cancelado, pelo vínculo e não pelo tipo (1b, seção
  4, "Ensaio do show cancelado e aviso"), então alcança o musical; cancelar só um satélite não
  toca o ensaio, que mora no 1º dia. _(Segunda rodada de 06/10.)_ Com a 1b-Q5 = B, cancelar só o
  1º dia deixou de ser hipótese: no desenho da 1b o antigo 1º dia é cancelado "como um dia
  qualquer", com "o ensaio e o aviso do dia", e o que passa ao dia seguinte é a lista comercial
  (venda, comprovantes, comissão, BV, parcelas, nota, contrato, clientes, vínculo do orçamento) —
  o ensaio e o "precisa ensaio" não estão nela (1b, seção 4, "Venda de vários dias"). O musical
  segue nos outros dias sem o ensaio e fora da fila do Ensaio, até a equipe de Ensaio — avisada
  pelo sino — marcar outro, ligado ao novo principal. _(Conferência da segunda rodada: o texto
  tratava "o ensaio vai com a venda ou cai com o dia" como decisão ainda aberta; as respostas já
  a dão — o antigo 1º dia cai "como um dia qualquer" (1b-Q5) e o ensaio do show cancelado é
  cancelado junto (1c-Q3) —, e a 1b tirou a pergunta que tinha aberto.)_ (b) hoje `_group_cost`
  (`comissoes_ops.py:615-620`) soma os cachês do satélite cancelado na base dos 5% do responsável
  sem olhar cancelamento; o desenho de 06/10 da 1b passa a ignorar o dia cancelado ali (1b, seção
  4, "Venda de vários dias"). A multa ao elenco da 1b-Q4 não é cachê de vaga: no desenho da 1b é
  Gasto Extra "Multa de cancelamento", que fica fora da base (`comissoes_ops.py:677-678`), e não
  mexe na comissão do responsável (1b-Q10 = A, segunda rodada). O pedido de cancelamento da 2a já
  aceita principal e satélite (2a, P17).
- **239 (decisão 7: sair de SHOW desmonta ensaio e vagas de som)**: _(13/10, sexta rodada — Q9 =
  A)_ a exceção é só na troca SHOW → EducaManto: os ensaios e o "precisa ensaio" ficam; ~~as duas
  vagas automáticas de som saem como hoje~~ _(sétima rodada: as vagas de som seguem a **Q20** —
  oitava rodada: **= A**, ficam também, com quem está nelas e o cachê; a que não servir é excluída
  à mão)_. Sem aviso de ensaio cancelado (nenhum é cancelado), sem
  sino, sem e-mail novo — saíram as antigas B, D e E. ~~Para qualquer outro destino a decisão 7
  fica como está.~~ _(13/10, sétima rodada — **Q15 = B**: "trocar o tipo de um SHOW deixa de apagar
  um ensaio que serve a outro evento; só desliga o evento dele".)_ Para qualquer outro destino a
  decisão 7 fica como está **para o ensaio que serve só àquele SHOW** e para as vagas de som; o
  ensaio compartilhado só perde o evento (e, se ele era a origem, a origem passa ao próximo vivo —
  seção 4, Peça 3, "Saída de SHOW"). Até alguém ligar um ensaio a um segundo evento a regra da 239
  funciona exatamente como hoje. `verify_239b.py` e os cenários de troca de tipo do `verify_303`
  continuam valendo e rodam de novo (cenários 26 e 43).
- **Caminho de exclusão, num lugar só**: (a) evento excluído (`_delete_event_flow`) ou apagado
  pelo sync por estar vazio (`_apagar_vazio`, `sumico_ops.py:341`) — as colunas morrem com a
  linha e as vagas são `event_roles` comuns, já limpas hoje; nada novo em
  `_clear_event_side_tables` nem na limpeza do sync — _(sexta rodada)_ salvo a passagem da origem
  do ensaio compartilhado em `_delete_event` (Peça 3), e as linhas de `ensaio_eventos`, que saem
  pela FK em cascata. A linha da comissão do vendedor segue o estorno de sempre
  (`aplicar_estorno_comissao`), como a do responsável. (b) Orçamento EducaManto não tem exclusão;
  o `SET NULL` é defesa. (c) Musical apagado: itens e marcações somem; o evento fica com as
  vagas e a ligação. (d) ~~"Desligar" zera as duas colunas~~ _(sexta rodada: sem "Desligar", Q2 =
  B)_ — a ligação e a nota do teto ficam, de propósito (é o rastro de onde o teto veio).
- **Pagamento programado ou recorrente**: não se aplica. O 2b não cria lançamento, parcela nem
  gasto; a única linha de dinheiro que ele toca é a `commission_payments` de sempre — _(sexta
  rodada)_ agora duas por evento EducaManto com acréscimo —, e as parcelas da venda continuam no
  principal do grupo.

## 10. Esteira e tamanho

**Nível 1** (constituição VI): _(13/10, sexta rodada)_ migration (cinco colunas e uma tabela),
endpoints novos (o prefill e os dois da ligação de ensaio) e a ponta do EducaManto no endpoint dos
dias da 3b, um cartão novo no Novo evento, e quatro domínios (agenda, EducaManto, comissão,
ensaio/portal). _(Era: três colunas, dois endpoints, dois cartões, três domínios.)_ _(Sétima
rodada: a Peça 3 passa a mexer também na regra do SHOW — a saída de SHOW da 239 e o cancelamento da
1b —, ainda dentro dos mesmos domínios.)_

**Tamanho G, no teto** _(sexta rodada; sétima)_: ~14 arquivos de backend (um módulo novo, uma
migration; a sétima rodada soma a chamada em `cancel_ops.py`), ~13 do app interno (um componente
novo), 5 docs, nenhum de tela do portal. Duas regras de dinheiro novas (a Q10 = C e a comissão do
vendedor, com a Q11 e a Q12) e uma de ensaio (a Peça 3, agora para todo evento — _oitava rodada_:
e o ensaio no grupo de vários dias, Q19). A conta que vale é a da ~~**sétima rodada**~~ **oitava
rodada**, no fim desta seção (~~**~125**~~ **~129**); as tabelas e parágrafos antes dela são o
histórico das estimativas.
_(Saiu: "Com Q2 = B cai para M–G" — a Q2 saiu B e o corte está contado; "com Q1 = B … sobe" — saiu
B, mas reusa o endpoint da 3b.)_

**Comandos**: `/speckit-specify` → `/speckit-clarify` (deve nascer quase vazio com a seção 7
respondida) → `/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo)
→ `/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões → docs.

**Tarefas por fase** (estimativa, ~62):

| Fase | Tarefas |
|---|---|
| Preparação (recontagem em produção, dublê do Google, evento de teste) | 4 |
| Verify primeiro (cenários 1–21, vermelhos) | 9 |
| Migration + modelos + ensaio em banco descartável | 4 |
| Peça 1 — tipo, troca de tipo, comissão no cabeçalho, beneficiário | 9 |
| Peça 2 — módulo da equipe, criação, vínculo posterior, prefill, histórico | 14 |
| Frontend — tipo, Novo evento, cartões, histórico, cadastro do musical, confirmação | 14 |
| Portões (typecheck, ruff, telas abertas, e-mail travado) | 4 |
| Docs (`docs/01`–`05`) | 4 |

_(Crítica de completude, 02/10 — a estimativa bate com o desenho?)_ **Não mais.** Os ~62 foram
contados antes das três revisões de hoje; recontando o desenho como está escrito:

| Fase | Era | Agora | O que entrou |
|---|---|---|---|
| Preparação | 4 | 4 | o dublê é adaptar o do `verify_303.py`; a recontagem ganha os nomes dos itens |
| Verify primeiro | 9 | 13 | cenários 22–32 |
| Migration + modelos | 4 | 4 | — |
| Peça 1 | 9 | 14 | desfazer com o Google fora e comissão depois do push (premissa 23); ramos da frase; frase por papel e `venda.comissao_beneficiario` (premissa 29); composição com a saída de SHOW (Q9); Q8 = B no sync |
| Peça 2 | 14 | 20 | guarda e bloqueios (premissa 25); `simular` (28); avisos de vazio e de musical alterado; `sessoes` validado; "próximo dia" como satélite, com o principal certo e o 409 (Q1 = A); aviso de ensaio só no futuro (26); `pode_criar_evento` |
| Frontend | 14 | 19 | diálogo da Q5 para a Comercial; prévia do reaplicar; janela do deploy; estados de tela; cartão sem ação para o Financeiro; "Criar o próximo dia" |
| Portões | 4 | 5 | telas por papel |
| Docs | 4 | 5 | os dois textos que mentem; dívidas novas |
| **Total** | **~62** | **~84** | |

_(Respostas de 06/10.)_ **~86**: +1 no verify (cenários 33 e 34) e +1 no frontend (o alerta do
acréscimo do vendedor no cartão "Equipe do musical", Q4 = D, a recomendada até a conferência de
06/10); o campo no prefill cabe
na tarefa do prefill. O cancelamento do musical agrupado (1b-Q1 = C) não soma nada aqui — é da
1b — e tira uma dívida da lista do `docs/05`. Com Q4 = C soma ~3 (BV com PIX na criação, pelo
mecanismo do 3a, e o cenário do 3a no verify); com Q4 = E, ~8 (mais a marca de BV na calculadora
EducaManto, no snapshot e na tela dela).

_(Conferência de 06/10.)_ Com a **Q4 = E, agora a recomendada**, o total fica em **~94** (os ~86
acima + ~8; o alerta da D vira o cartão do BV com o PIX, mesma tarefa). O BV da contratação
embutida (premissa 16) usa o mesmo mecanismo da E e não soma tarefa; com a Q4 = B ou D ele sozinho
traz o mecanismo do 3a para o 2b (~2, zero casos no espelho). A **Q10** = B ou C soma ~3 (a linha
de quem passou a ter direito, o desconto do outro na C e o cenário no verify); A não soma; D soma
~1 (o aviso no sino). A opção D da Q9 não soma: o aviso é o que a 1b constrói, chamado de
`_sair_de_show`. Com a E e a Q10 = C, recomendadas: **~97**. Sobe a regra de dinheiro: com a Q10 =
B ou C a troca de tipo passa a criar comissão nova — a frase "sem regra de dinheiro nova" acima
vale para a Q10 = A ou D.

_(Segunda rodada de 06/10.)_ Com as recomendadas o total **não muda (~97)**: tirar o cancelado de
`eventos` (histórico e prefill) é a mesma tarefa que os monta; o cenário 35 cabe na tarefa das
bordas do verify; o cenário 34 ganhou casos, não tarefa. Na Q9, a D reescrita usa o sino que a 1b
cria (~0, como antes); a E nova soma ~2 (o e-mail novo ao elenco e o seu cenário). A Q10 reescrita
tem as mesmas opções em tamanho. A 1b-Q5 = B não soma aqui: o "passar a venda" é da 1b, e o 2b só
confere que as colunas dele ficam em cada dia (cenário 34).

_(Conferência da segunda rodada de 06/10.)_ O alerta da 3a-Q2 no vínculo posterior (Q2 = A; a 3a-Q4
o estende a todo evento ligado a orçamento depois do deploy) soma ~1 — o `bv_da_pagina` no
`venda.educamanto` e o alerta no cartão do orçamento; o caso no verify cabe no cenário 33: **~98**
com as recomendadas. Com Q2 = B ele não existe.

_(13/10, quinta rodada.)_ A **Q10 = C** era a recomendada: os ~3 dela já estão nos **~98**, e a
troca de tipo passa a criar comissão nova (a regra de dinheiro do cabeçalho). A 1e-Q6 não soma
aqui enquanto a **1e-Q7** (a comissão do vendedor no EducaManto) estiver aberta; se sair "sim"
(a B recomendada lá), levar a parte do vendedor ao evento, a frase da troca, o cartão e a Q10 por
parte (seção 9, 1e, item g) somam algumas tarefas — a contar quando ela vier.

_(13/10, sexta rodada — a conta que vale.)_ Dos **~98**, com as nove respostas e as recomendadas
das seis abertas:

| O que mudou | Tarefas | Onde |
|---|---|---|
| Q2 = B: sai o vínculo posterior (o `PATCH`, `simular`, Reaplicar/Desligar, troca de origem, o cartão, o alerta do BV, cenários) | −10 | backend −4, frontend −4, verify −2 |
| Q1 = B: sai o "Criar o próximo dia"; entram a ponta do EducaManto no endpoint dos dias da 3b, a lista "Dias do musical" e a fase 2 | +3 | Peça 2, frontend |
| Q3 com o transporte: a parcela fora-SP no teto e na nota | +1 | Peça 2 |
| Q4 = B com a 1e-Q7 = B: sai a marca de BV da calculadora (antiga E, −8); entram a coluna, a linha do vendedor com `parte`, a separação das linhas, o reprocesso, o cartão com duas partes, a frase por parte, o cancelado pela função da 1b e os cenários (+8); Q11 = A e Q12 = B (+2) | +2 | Peça 1, comissão, verify |
| Q5 = B: sai o diálogo da Comercial e `venda.comissao_beneficiario`; entram o 403 nos dois caminhos e o campo travado | 0 | Peça 1, frontend |
| Q6 como presenças + Q13 = A: o teste da presença pelo sufixo, as tarefas do Casting, a vaga do fornecedor, o desconto na 303, cenários | +4 | Peça 2, verify |
| _(Conferência da sexta rodada)_ Q13 reescrita, recomendada A (Gasto Extra, fora das vagas): saem a vaga do fornecedor e o desconto na 303 (−2), entra a linha do Gasto Extra no relatório (0); Q17 = A (o Casting, já contado): 0; 1e-Q9 = B: o ramo da linha `vendedor_edu` no acerto da 1e e o cenário (+1 a 2) | −1 a 0 | Peça 2, comissão, verify |
| Q7 = B: sai o "é o primeiro evento da página?" (−1); entra a **Peça 3** — tabela, `ensaios_do_evento`, os leitores (tela, fila, portal), dois endpoints, "Serve também a", a passagem da origem na exclusão, `ensaios_so_deste` para a 1b, cenários 36–40, docs (+18); Q16 = A (+1) | +18 | Peça 3 |
| Q8 = C: o `kind` só Superadmin e o cenário | +2 | Peça 1 |
| Q9 = A: o caminho de `_sair_de_show` para EducaManto já estava contado | 0 | — |
| **Total** | **~118** (110 a 126) _(conferência: ~117–118, arredonda em ~118)_ | |

A conta casa com o recado da 1e: a linha do vendedor e a separação por beneficiário são +3 a 5
tarefas **deste** item (estão nos +8 da Q4). Com a Q11 = B −1; com a Q12 = A ou C −1; com a Q13 =
~~B ou C −2~~ _(conferência: Q13 reescrita)_ B +1 (a base dos 5% sem o Gasto Extra do evento), C
+2 (a vaga paga e o desconto na 303), D 0; com a Q17 = B +1 a 2; com a 1e-Q9 = A −1 a 2; com a Q14 = B −1; com a Q15 = B ou C +2 (a saída de SHOW passa a só desligar); com a
Q16 = B −1.

_(13/10, sétima rodada — a conta que vale.)_ Dos **~118**, com as sete respostas (Q11 a Q17), a
1e-Q9 = A e as recomendadas das três abertas novas (Q18 a Q20):

| O que mudou | Tarefas | Onde |
|---|---|---|
| Q11 = A, Q12 = B, Q16 = A, Q17 = A: eram as recomendadas, já contadas (a conta da Q12 reusa `bv_que_acompanha` da 3a, premissa 39) | 0 | — |
| 1e-Q9 = A (contra a recomendada B): sai o ramo da linha `vendedor_edu` no acerto da 1e e o caso dele no cenário 33 | −1 a 2 | comissão, verify |
| Q13 = C (contra a recomendada A): volta a vaga paga do fornecedor em `vagas_da_pagina` e no cartão (+1), o desconto na 303 (+1), o teto da **Q18** = A com a nota (+1), cenários 1, 2, 6 e 42 (+1); sai a linha do Gasto Extra no relatório (0) | +4 | Peça 2, 303, verify |
| Q20 = A (recomendada): a saída de SHOW **para EducaManto** deixa as duas vagas de som, com o aviso | +1 | Peça 1 |
| Q15 = B (contra a recomendada A): a saída de SHOW para outros tipos percorre `ensaios_do_evento`, passa a origem ou tira a ligação do compartilhado, o aviso separa apagado de desligado; sai a recusa por tipo da ligação; cenário 43 | +2 | Peça 3 |
| Q14 = A: o sino da 1b sai também quando o ensaio só perde o evento | +1 | Peça 3 |
| Premissa 41: a passagem da origem reescreve o título do ensaio na Agenda (`update_event`, dublê) | +1 | Peça 3 |
| Q19 = B (recomendada): o grupo de SHOW não é lido como um só | 0 | — |
| **Total** | **~125** (118 a 133) | |

Variantes: ~~com a Q18 = B 0, C −1 (sem conta de teto); com a Q19 = A +1 (a leitura do grupo
também no grupo de SHOW, e o cenário 40 de SHOW muda); com a Q20 = B 0, C −1 (a regra de hoje).~~
_(oitava rodada: as três respondidas — conta abaixo)_ A **Peça 3** passa de ~19 para **~23**
tarefas.

_(13/10, oitava rodada — a conta que vale; nona rodada: a Q21 respondida C, a recomendada, e o
total não muda.)_ Dos **~125**, com as três respostas e a ~~recomendada da aberta nova~~ resposta da
nona rodada (Q21 = C):

| O que mudou | Tarefas | Onde |
|---|---|---|
| Q18 = A e Q20 = A: eram as recomendadas, já contadas | 0 | — |
| Q19, regra nova (a contada era a B recomendada, 0): a leitura do grupo passa a valer para **todo** grupo de vários dias, com a partição "único / todos os dias / só estes dias" em `ensaios_do_evento`, usada pela tela, pela fila e pelo portal (+1); `ensaios_so_deste` com a regra de "Cancelar um dia do grupo" e o sino dizendo para quais dias continua (+1); o "Vale para" — `PUT …/dias` com `simular` e a tela do ensaio com a prévia (+1); o passo de subida da premissa 43 na migration (0, na tarefa da migration); cenários 40 reescrito e 44 a 46 (+1) | +4 | Peça 3, verify |
| Q21 = C (_nona rodada_, era a recomendada): a escolha obrigatória no formulário de marcar ensaio num grupo que já tem um (`vale_para` no `POST …/ensaios`, o 400, a escolha na tela de marcar) | +1 | Peça 3, frontend |
| Q16 = A ficava só no grupo do musical: a tarefa dela (+1, sexta rodada) é absorvida pela leitura do grupo acima | −1 | Peça 3 |
| **Total** | **~129** (122 a 137) | |

~~Variantes da Q21: com a A −1 …; com a B −2 …~~ _(nona rodada: a Q21 saiu C; sem variantes —
nenhuma dúvida aberta.)_ A **Peça 3** passa de ~23 para **~27** tarefas.

Continua **G**, no teto (para comparar: só a 1ª entrega da 303 teve 148 tarefas no `tasks.md`).
Se apertar, há dois cortes que o desenho já separa e não custam retrabalho: a **Peça 1** (tipo no
seletor, conserto do fato 7, trava do Superadmin, sino da troca pelo Google) não depende da
migration nem de endpoint novo e pode subir antes, sozinha, como a parte que
protege dinheiro; e a **Peça 3** (ensaio de mais de um evento, ~19 tarefas — _sétima rodada: ~23;
oitava: ~27_ —, a tabela
`ensaio_eventos` numa migration própria) pode subir depois, porque nada da Peça 2 depende dela —
sem ela, cada dia do musical pede o seu ensaio, como o SHOW de hoje. A ordem é do dono
(`ENCAVALAMENTO.md`); o plano só registra que os cortes existem. _(Sétima rodada.)_ Com a Q15 = B
a Peça 3 deixou de ser do EducaManto e poderia até virar item próprio **antes** (logo depois da
1c, levando o ajuste da 1b) — não é a recomendação (seção 4, Peça 3, "Por que não mover"); se for
cortada para depois do 2b, a leitura do grupo do musical (Q16) vai com ela, e até lá cada dia do
musical pede o seu ensaio. _(Oitava rodada: e a regra da Q19 em todo grupo de vários dias, com o
"Vale para" e o passo de subida da premissa 43 — tudo junto, na migration da Peça 3.)_

**Migration**: _(sexta rodada)_ uma, escrita à mão: `gera_vaga` com preenchimento por nome (43
linhas hoje); `educamanto_quote_id` (FK), `educamanto_pagina` e `educamanto_comissao_vendedor` em
`calendar_events`; `parte` em `commission_payments`; `create_table ensaio_eventos` (duas FK para
`calendar_events` com `ondelete="CASCADE"`, uma para `users`, `UNIQUE (ensaio_id, event_id)`).
`downgrade` remove a tabela e as cinco colunas. Ensaio em banco descartável antes do merge. Se a
Peça 3 for cortada para depois, a tabela vai numa migration própria, com ela. _(Oitava rodada.)_ Um
passo de dados depois do `create_table`: para cada ensaio vivo de grupo de vários dias que já tem
mais de um ensaio, uma linha com o dia em que foi marcado ("só o dia em que foi marcado",
premissa 43) — idempotente (o `UNIQUE` segura a repetição), zero linhas no espelho; o
`downgrade` as leva com a tabela. ~~Com a Q21 = B o passo não existe (a regra já é essa).~~ _(Nona
rodada: a Q21 saiu C — o passo fica.)_

_(Crítica de completude, 02/10 — o que a linha acima não dizia.)_

- **Nome provisório**: `migrations/versions/<hash>_educamanto_tipo_e_equipe.py`, com
  `down_revision = "a7c3e91f4d28"` (a `head` de hoje, da 303 — reconferido em `0f30158`, sexta
  rodada) — reconferir no dia: 1b, 1e, 2a e a 3b dos dias (premissa 28 de lá) também encadeiam
  migration, todas antes do 2b na ordem A, e duas `head` derrubam o `flask db upgrade` do
  `startCommand`.
- **Reversível?** Sim na estrutura, não no dado: o `downgrade` apaga as ligações evento ↔ página,
  a comissão do vendedor gravada no evento, a `parte` das linhas de comissão (a linha do vendedor
  passaria a parecer uma segunda comissão do evento — por isso o `downgrade` com linhas
  `parte = "vendedor_edu"` vivas é recusado, com mensagem), as ligações de ensaio e as marcações
  que o Superadmin tiver ajustado em "No evento vira"; um novo `upgrade` só refaz o preenchimento
  por nome. As vagas criadas ficam (são `event_roles` comuns).
- **Dados existentes**: o preenchimento casa pelo nome **exato** em minúsculas — no espelho os
  oito nomes estão limpos (`Bonecos`, `Cara Limpa`, `Cenógrafo`, `Foto e vídeo`, `Gráfica`,
  `Maquiador`, `Papai Noel`, `Produção`). Recontar em produção antes do specify (`SELECT name,
  count(*) FROM educamanto_musical_items GROUP BY 1`): um item novo ou escrito de outro jeito
  nasce sem marca, e o cenário 5 do verify só o pega no espelho. Os quatro eventos EducaManto e
  os 39 orçamentos ficam com as colunas novas vazias — **sem backfill de ligação** (premissa 20;
  o sistema não sabe que o orçamento 39 é o do 1321).
- **Custo no banco**: cinco `ADD COLUMN` nullable sem default (instantâneo), uma FK nova em
  `calendar_events` (553 linhas) e uma tabela vazia. Sem índice nas colunas: a busca "eventos desta
  página" é pequena, e a 273 também não indexa `orcamento_history_id`; `ensaio_eventos` tem o
  índice do `UNIQUE` e um em `event_id` (o portal e a fila buscam por evento). Sem `CHECK` em
  `gera_vaga` nem em `parte`: a validação é do código, e valor desconhecido lido por
  `vagas_da_pagina` conta como "não vira vaga". Linhas de comissão de hoje ficam com `parte`
  nula — são todas "a comissão do evento" (sem backfill).
- **`seed.py`** (roda depois do `upgrade` no `startCommand`) não semeia musical nem item —
  conferido por `grep` —, então não desfaz o preenchimento. Nenhum script no Shell do Render.
- **Histórico EducaManto sem N+1**: o `eventos` de cada orçamento sai de **uma** consulta para a
  lista inteira (`educamanto_quote_id IN (…)`), não de uma por linha — lição da 300.

**Scripts no Shell do Render**: nenhum. Depois do deploy o Superadmin confere no cadastro dos
sete musicais a coluna "No evento vira" (a migration preenche; ele só olha).

**Deploy**: à noite, num push só (backend e frontend; os campos novos são opcionais dos dois
lados) — _(sexta rodada)_ **depois** da noite dos dias da 3b (Q1 = B), da 1b e da 1e: é a noite 7
da ordem A. Depois do deploy a
conferência é só de leitura (prefill de uma página, cadastro dos musicais, tipo no seletor):
evento de teste em produção escreveria na Agenda da empresa e mandaria e-mail à equipe de
Ensaio. O primeiro evento EducaManto real é conferido junto com a comercial.

## 11. Conferência

### Conferência de código — 02/10/2026

Refutador de código, contra a `main` em `f6ad283` e o espelho `manto_local` (só leitura). Bloco
gravado por partes; o fecho (contagens) está no fim. _(concluído em 02/10, em duas passadas)_

**Seção 3 (números) — todos os blocos A–H reproduzidos pelo atalho de leitura, sem divergência:**
A (4 eventos, origem `google_calendar`, 0 divergentes título × tipo, as 17 vagas como descritas);
B (linhas 227 e 229, R$ 2.165,00 e R$ 600,00, as duas do responsável, taxa `NULL`); C (contagem
por tipo e 82 × 14); D (zero — o texto `Tipo do evento:` só é gravado em `event_ops.py:434` e
`:496`, as duas trocas com SHOW); E (7 musicais, 43 itens, nenhum com `ensemble_add`, custos do
musical 1, `num_personagens`/`num_producao` batendo nos sete); F (39 orçamentos, 5 no formato v2
— ids 35 a 39 —, 6 páginas, quem gerou 15/13/9/1/1); G (634 fichas, 0 dos nove); H (1247 e 1248).

**Seção 2.1 a 2.2 (backend) — conferido linha a linha, sem erro de comportamento:**
`models.py:266, 341, 389-397`; `constants.py:30-32, 60, 307`; `specs/109…/spec.md:136-137`;
`comissoes_ops.py:599-612, 615-620, 643-653, 669-678, 845-846, 879-901`;
`vendas_ops.py:190-191`; `financeiro_read.py:91-97`; `financeiro/routes.py:1448`;
`event_ops.py:385-402, 505-538, 579, 930-933, 952-962, 1008-1014, 1047-1050, 1570`;
`agenda_write.py:186, 859, 1229-1338, 2080-2082`; `calendar/routes.py:1897-1902, 2042-2072,
2166-2389` (com `:2220, 2224-2227, 2254-2257, 2283-2285, 2333-2335, 2343, 2345, 2355-2374,
2377-2386`), `3308-3379, 3322, 3333, 3398-3481, 3484-3534, 3537-3579, 3688-3793, 3775-3776,
3779-3780, 3786-3788`; `sumico_ops.py:182-196, 743-754, 761-766`.

**Seção 2.1 (tela), 2.3, 2.4 e 2.5 — conferido, sem erro de comportamento:**
`DadosEventoBlock.tsx:99-105`; `ResumoSection.tsx:13-18, 83-86`; `EventHeader.tsx:50-57,
370-373`; `eventCategory.ts:60-62`; `EventEditPage.tsx:117`; `ComercialSection.tsx:121-128`;
`CastingSection.tsx:685-689, 696`; `EducaMantoHistoricoPage.tsx:263-276`;
`OrcamentoHistoricoPage.tsx:292`; `EventCreatePage.tsx:137-138, 201-226, 428, 432`;
`ElencoBlock.tsx:181-190` (é botão, não efeito: não roda sozinho); `agenda_read.py:420, 938-986`;
`models.py:1379-1516` (com `:1393-1397, 1458-1466, 1473-1483, 1485-1495`);
`musical_ops.py:13, 35-52, 67-71, 75-76`; `pricing_ops.py:177-184, 246-252, 253-262, 263-271,
279-280, 327-353`; `educamanto/quote_ops.py:201-216, 233-263`; `educamanto_read.py:19-24, 52-83,
139-148`; `educamanto_write.py:26, 52, 66`; `orcamento_evento_ops.py:105-128, 133-137, 159-249,
252-270, 318-325, 350-429`; `group_ops.py:47-52`; `orcamento/quote_ops.py:643-672` (servida às
duas calculadoras: `orcamento_read.py:76-86` e `educamanto_read.py:184-198`);
`dashboard_service.py:149-158`; `event_create.html:238`; `server.js` (`/events` fora de
`BACKEND_PREFIXES`). Citações do `PLANO_BACKLOG_SETEMBRO.md` (D7, D19, fato 7, recontagem de
29/09, linha da onda 2, "O que é do dono", dois riscos transversais): texto confere com o arquivo.

**(retomado em 02/10)** — o revisor anterior foi cortado depois dos três parágrafos acima. O que
eles listam não foi refeito; daqui para baixo está o que faltava: as citações que não constavam
das listas, as afirmações de comportamento das seções 4 a 10, o que o batedor não citou e o fecho.

**Citações que faltavam nas listas — conferidas:** `agenda_write.py:748-817`
(`_build_create_event_data`), `:820-916` (criação: o Google é inserido em `:880`, antes do
núcleo), `:1054-1099` (cabeçalho: `update_event_basics` chamado sem `sincronizar_comissao`),
`:99-103` (`_can_create_event` lê `_CAN_CREATE`); `event_ops.py:1008-1084` (cabeçalho comita em
`:1066` e só então chama `_sincronizar_e_trocar_tipo`), `:599-672`, `:561-596`, `:260-374`;
`agenda_read.py:396-421` (o retorno do `kpi` é `:407-421`; `seller` em `:420`);
`comissoes_ops.py:804-876` (cria a linha quando não há; `a_pagar` troca de beneficiário e valor;
paga não é tocada — cenários 10 e 11 da seção 6 são factíveis como escritos).

**Corrigido no lugar:** `lib/eventCategory.ts:21-45` → `:21-48` (o mapa vai até a linha 48; duas
ocorrências, 2.1 e seção 4).

**Acrescentado (o batedor não citou):**
- 2.1 — o `event_type` do payload vem do **título**, não da coluna (`_event_type_serializado`,
  `agenda_read.py:52-67`).
- Seção 4, peça 1 — três bordas do fato 7 lidas no código: troca sem SHOW não é desfeita quando o
  Google recusa o título, e o sync a reverte sem comissão; a edição em bloco sincroniza a
  comissão antes do push e não a refaz quando a troca é desfeita; o título editado no Google é
  uma terceira porta que o desenho não cobre. E o evento sem vendedor (354): sair de EducaManto
  cancela a linha. **Toca a base da Q6** — o "por que importa" diz que a troca muda quem recebe;
  no 354 ninguém passa a receber, e a opção A/D ("a comissão se acerta na hora") depende das
  duas primeiras bordas.
- Seção 4, tabela de vagas — a vaga `Técnico de Som` da página colide de nome com a automática
  do SHOW: a ida e volta por SHOW a apaga, mesmo preenchida (`event_ops.py:466-485`). **Toca a
  Q3** (opções A e B usam esse nome).
- Seção 4, `gera_vaga` — `update_musical` apaga e recria os itens (`musical_ops.py:131-135`):
  bundle antigo zeraria a coluna; mais os endpoints de duplicar e de apagar musical
  (`educamanto_write.py:83, 96`), que o plano não citava.
- Seção 4, vínculo posterior — o molde da 273 recusa satélite e trava por autoria
  (`agenda_write.py:1258-1263, 1307-1317`); os consumidores de `source`; e a validação da página
  **antes** do `insert_event` (`agenda_write.py:879-889`).

**Refutado e corrigido — Q4 (base da dúvida):** o texto dizia "virando teto, quem escala passa a
ver o máximo de cada vaga" e, na opção A, "quem escala vê só o máximo". O código diz o contrário:
teto e conta só vão ao Superadmin (`agenda_read.py:332-334`; `CastingSection.tsx:307-314`;
comentário da 236 em `routes.py:3439-3443`: "invisível para quem escala"); quem escala recebe só
o aviso "Acima do limite" e o valor volta para o máximo ao salvar (`CastingSection.tsx:352-357,
368-378`). Corrigidos o "por que importa" e a descrição da opção A; pergunta, recomendação e
resposta intactas. **O revisor de negócio deve reler a Q4**: o custo de "expor o custo por
pessoa" é menor do que o texto original sugeria.

**Refutado e corrigido — outras:**
- Seção 9, 303: dizia que o 2b "reaproveita a trava `_suppress_calendar_event_writes` no verify"
  → a trava cobre **só** a devolução ao Google (`config.py:145-169`, `sumico_ops.py:713`); criar
  e editar evento escrevem na Agenda real sem trava. Texto trocado; o verify depende do dublê.
- Seção 9, 1b: "1b-Q4" → **1b-Q2** (a revisão de negócio do 1b renumerou; o próprio 1b pede a
  troca em `:1449` e `:1578`).
- 2.5 e Q1 (opção A): "grupo comercial (055)" → **(053–055)** — a 055 é só o nome do grupo;
  agrupar é 053/054 (`group_ops.py:1`). O PLANO (D5) escreve "feature 055"; a decisão não muda.
- 2.1: a frase "nenhuma coluna nova — a classificação deriva do título" está em Key Entities
  (`specs/109…/spec.md:164-165`), não no FR-001 (`:136-137`); citação ajustada.

**Conferido sem erro (seções 4 a 10):** `docs/regras-de-negocio/EspecificacoesEducamanto.md:3, 23-26, 36, 47-49,
68, 79-81, 98` (R$ 4.200 / 2.900 / 2.900 / 750 e a operação de cada caso); 235 FR-028
(`specs/235…/spec.md:220`); a regra da 236 "cachê nasce vazio, só o teto" (`routes.py:3439-3445,
3462-3468`); `cache_cap`/`cache_cap_note` e o corte do teto (`casting_ops.py:117-127`); "44 de
104" da 273 (`docs/03`, entrada 273: 60 com orçamento + 44 sem); D2, D5 e fato 2 no PLANO;
`_suppress_mail` (`config.py:100`); 1b cria duas tabelas e tem o cenário 11 (EducaManto
cancelado); 2a-Q2 = B dá uma coluna em `calendar_events`; os 13 arquivos de frontend já
existentes e os 5 docs da seção 5 existem com esses nomes; orçamento 39 pelo SQL (página 0,
`d1 = 2`, `d2 = 0`, fora de SP, três técnicos, acréscimo 1.500, com nota 44.700; musical 1 com 3 Cara Limpa, 6 Bonecos, 2
Produção — cenário 1 da seção 6 fecha em 350 / 300 / 300); orçamento 37, página 1, só
sonoplasta (cenário 2); `event_date` existe no topo do snapshot (o `date` do prefill tem de onde
vir); `sumico_ops.py:175-204` (`preso_ao_evento`).

**Acrescentado (continuação):**
- Seção 4, comissão — dia não agrupado fica fora da base do responsável
  (`comissoes_ops.py:676`). **Toca a Q1** (opção A deixa o agrupamento à mão).
- Seção 9, 303 — a ligação com a página não prende o evento: dia sem venda, sem escalado e sem
  grupo é "vazio" e some junto com o evento do Google (`sumico_ops.py:95-104`). **Toca a Q1.**
- Seção 4, vários dias — `POST /api/events` **recusa** evento sem valor de venda (sem "Valor a
  definir" ou cortesia) e sem vendedor (`routes.py:3258-3262`): o "Criar o próximo dia, sem
  valor de venda" da opção A não passa na validação de hoje; ou nasce "a definir" (e entra na
  lista "sem valor" da Home até agrupar), ou nasce já satélite (caminho novo). **Toca a Q1** — a
  opção A custa mais do que "o 2b sobe sozinho" sugere, e o revisor de negócio deve pesar.
- Seção 4, `kpi.beneficiario` — com linha real, o nome é o dono da linha, não o da regra.
- Seção 6, cenário 18 — os verifies que exercitam os mesmos caminhos e têm de rodar de novo.
- Seção 8, premissa 11 — sem trava de autoria no vínculo (a 301 trava no orçamento comum).
- Seção 9, aviso do Jundiaí — nomes reservados (`RESERVED_TITLE_NAMES`) saem do título e não
  viram vaga; o botão "Sincronizar" reconcilia igual ao sync automático.

**Gêmeo Jinja, rota antiga e caminho de exclusão — procurado, nada a acrescentar:** o formulário
Jinja de criação (`routes.py:3796` em diante, monta o prefixo à mão em `:4011-4015`) e o
`/educamanto` Jinja (`app/educamanto/routes.py`, só redirecionamentos 301 para a SPA e para o
PDF da API) não estão em `BACKEND_PREFIXES` (`frontend/server.js:253-264`); o gêmeo Jinja que conta é o do
financeiro (`financeiro/routes.py:1448`), já citado, e o 2b não muda a regra dele. As colunas
novas ficam na própria linha do evento: nada entra em `_clear_event_side_tables` nem na conta de
`PresoAoEvento`. Migration: a `head` de hoje é `a7c3e91f4d28` (a da 303), uma só, igual no
espelho (`alembic_version`). O convite por e-mail imprime "Personagem: <nome>" ou "Função:
<nome>" conforme o `role_type` (`email_service.py:232`) e o portal trata o nome como texto
(`portal_ops.py:302`): "Bonecos 3" passa sem código novo.

#### Fecho

- **Afirmações conferidas**: ~160 — cerca de 120 na primeira passada (8 blocos de números da
  seção 3, ~104 citações `arquivo:linha` das seções 2 e 4, 8 citações do PLANO) e 40 nesta
  retomada (citações que faltavam, comportamento das seções 4 a 10, SQL dos orçamentos 37 e 39 e
  do musical 1, specs 109/235/236/273, planos 1b e 2a).
- **Refutadas e corrigidas (7)**:
  1. Q4, "por que importa" e opção A — "quem escala passa a ver o máximo de cada vaga" → o teto
     não aparece para quem escala; só o aviso de limite, e o valor volta ao máximo ao salvar.
  2. Seção 9 (303) — "reaproveita a trava `_suppress_calendar_event_writes` no verify" → a trava
     cobre só a devolução ao Google; criar e editar evento escrevem na Agenda real.
  3. Seção 6, cenário 18 — "o verify da 239" → não existe; os que existem são 236, 238 e 239b.
  4. Seção 9 (1b) — "1b-Q4" → 1b-Q2.
  5. 2.5 e Q1 — "grupo comercial (055)" → (053–055).
  6. 2.1 e seção 4 — `eventCategory.ts:21-45` → `:21-48`.
  7. 2.1 — a frase atribuída ao FR-001 da 109 está em Key Entities (`:164-165`).
- **Não conferidas (4)**:
  1. O que a edição em bloco manda em `event_type` quando o evento é EDUCAMANTO e ninguém toca
     no campo (2.1) — depende de abrir a tela; pelo código o título vai inteiro
     (`EventEditPage.tsx:116`) e o evento continua EducaManto nos dois casos.
  2. Os números da seção 3 **em produção** — só o espelho de 30/09 foi lido; o dono mexe no
     Jundiaí à mão e os blocos A, B e F mudam.
  3. Se o orçamento 39 é mesmo o do Jundiaí — só o dono sabe; o sistema não liga um ao outro.
  4. O comportamento do `<select>` do react-hook-form com valor fora das opções e o que o
     Google devolve numa recusa de título — dependem de rodar o app e do Google.
- **O que faltava e foi acrescentado (15)**: o tipo do payload vem do título (2.1); as três
  bordas do fato 7 e o evento sem vendedor (seção 4, peça 1); o dono da linha em
  `kpi.beneficiario`; a colisão de nome do `Técnico de Som`; `update_musical` apaga e recria os
  itens, mais duplicar e apagar musical; satélite e autoria no molde da 273; consumidores de
  `source`; validação antes do `insert_event`; dia não agrupado fora da base da comissão; dia
  "vazio" para a 303; a validação que recusa o dia sem valor; os verifies a rodar de novo; a
  premissa de autoria; os nomes reservados e o botão "Sincronizar" no aviso do Jundiaí.
- **Dúvidas cuja base mudou** (para o revisor de negócio): **Q4** (o teto não fica visível a
  quem escala — texto corrigido); **Q1** (a opção A esbarra na validação de venda e de vendedor,
  deixa os cachês dos outros dias fora da comissão até agrupar e deixa o dia apagável pela 303
  enquanto estiver solto); **Q6** (evento sem vendedor: ao sair de EducaManto a linha é
  cancelada, ninguém "passa a receber"; e "a comissão se acerta na hora" depende da ordem
  comissão × Google); **Q3** (o nome `Técnico de Som` é o da vaga automática do SHOW). Nenhuma
  pergunta, recomendação ou resposta do dono foi alterada além do texto factual da Q4.
- **Para quem consolida**: `docs/backlog/DUVIDAS.md` (2b-Q4, `:270` em diante) e
  `ENCAVALAMENTO.md` (`:379`, "1b-Q4") ainda trazem os textos antigos; este papel só edita o
  plano 2b.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, base `main` em `f6ad283`. Conferido contra as D1–D36 e as "Premissas minhas"
do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`), a lista do que o dono já contrariou, as respostas
de 29–30/09 (`specs/303-sync-nao-apaga-venda/spec.md:69-107`), o bloco de conferência de código
acima (as quatro dúvidas cuja base mudou) e o código onde uma dúvida dependia de um fato. Nenhuma
"Resposta do dono" estava preenchida. Bloco gravado por partes — o que está aqui já foi aplicado
no texto.

**Atenção à numeração:** esta revisão reordenou e renumerou as dúvidas (tabela abaixo). Os
números de Q citados no bloco "Conferência de código" acima são os **antigos**.

| Antes | Agora | Assunto | O que mudou |
|---|---|---|---|
| Q1 | **Q1** | vários dias | reescrita; opções trocadas (a B continua sendo "todos de uma vez") |
| Q8 | **Q2** | vincular orçamento em evento que já existe | subiu; ganhou as duas consequências |
| Q4 | **Q3** | teto de cachê | subiu; sem `arquivo:linha` no texto |
| Q7 | **Q4** | valor de venda e acréscimo do vendedor | subiu; título e base reescritos |
| Q6 | **Q5** | troca de tipo pela plataforma | base corrigida |
| Q3 | **Q6** | vagas de técnico | perdeu a opção D |
| Q5 | **Q7** | "precisa ensaio" | sem mudança de texto |
| — | **Q8** | troca do prefixo pelo Google Agenda | nova |
| Q2 | — | que outras linhas viram vaga | virou a premissa 21 |

Ordem: primeiro o que muda o tamanho e a ordem das entregas (Q1, Q2), depois dinheiro (Q3, Q4,
Q5), depois a operação (Q6, Q7) e por último o caso raro (Q8).

**Removida (virou premissa).**

- **Q2 antiga ("que outras linhas do musical viram vaga: Papai Noel, Maquiador, Ensemble,
  Cenógrafo, Foto e vídeo?")** → **premissa 21**. Não é pergunta porque a resposta não custa
  código nem retrabalho: o próprio desenho dá ao Superadmin a coluna "No evento vira" no cadastro
  de cada musical, e ele ajusta item a item depois do deploy (a seção 10 já mandava conferir os
  sete musicais). O preenchimento inicial segue o que já está escrito como regra do dono no
  cadastro (`app/models.py:1393-1395`: personagens = Cara Limpa + Bonecos (+ Papai Noel)) e o que
  o orçamento cobra como pessoa (Maquiador, R$ 300–350; ensemble). Zero orçamento com ensemble
  no espelho.

**Acrescentada.**

- **Q8 (troca do prefixo pelo Google Agenda)**. A conferência de código achou a "terceira porta"
  do fato 7 e a deixou como nota na seção 4 ("a premissa 13 mantém o sync como está"): o desenho
  consertava as duas edições da plataforma e decidia, em silêncio, que a troca feita no Google
  continua sem rastro. É "o que acontece com o dinheiro" (quem recebe a comissão) e contorna a
  Q5 = B; foi como pergunta, com recomendação (B: histórico + comissão na hora, sem sino). A
  seção 4 (terceira porta) e a premissa 13 passaram a depender da resposta.

**Conflitos com decisão, corrigidos.**

- **Q1, opção C antiga ("um evento só, do primeiro ao último dia")** ia contra a regra que a
  **D5** deu para vários dias — "a venda fica no 1º dia; os outros dias entram no grupo comercial
  sem valor" — e contra o que o Jundiaí já é (três eventos agrupados); o próprio plano a
  desrecomendava. **Removida.** A regra da D5 passou a estar escrita na abertura da seção 7 como
  coisa que não se pergunta.
- **Q1, opção A antiga ("a comercial agrupa como hoje") e a seção 4 ("decisão técnica do plan")**:
  a conferência de código mostrou que o dia seguinte "sem valor de venda" não passa na validação
  e que, solto, deixa os cachês fora da comissão do responsável e fica apagável pelo sync. Tratar
  "nasce solto com Valor a definir" × "nasce já no grupo" como escolha técnica era decidir
  dinheiro em silêncio — e a D5 já diz que os outros dias **entram no grupo**. A opção A agora é
  "um dia por vez, já agrupado" (recomendada); o "agrupar à mão" virou a opção C, com o custo
  escrito. A opção B ("todos de uma vez") **manteve a letra**, porque `ENCAVALAMENTO.md` e o
  plano 3b citam "2b-Q1 = B". Seção 4 (comissão e "Vários dias"), seção 6 (cenário 12), seção 9
  (3b e 303) e seção 10 ajustadas.
- **Q3 antiga (hoje Q6), opção D ("nenhuma vaga de técnico")** reabria a **D19**, que lista
  "técnico" entre as vagas com que o evento nasce. **Removida.**
- **Q3 antiga (hoje Q6), opção B, e a seção 9 (303)**: o texto dizia que, com o técnico padrão
  pré-escalado, ele "contaria como escalado" e usava isso como argumento para a opção A. Isso
  contraria a resposta do dono de 29–30/09 (`specs/303…/spec.md:73-76, 100-104`: a vaga
  automática do técnico **nunca** conta). Corrigido para a decisão: se o dono escolher a B, a
  trava da 303 passa a descontar a vaga automática também em evento EducaManto (a seção 9 agora
  diz que, nesse caso, o 2b altera `sumico_ops.py`), e a opção B diz isso na língua do dono. O
  argumento saiu da recomendação.
- **Q6 antiga (hoje Q5), recomendação**: citava "como a D19 manda ('sem permissão nova')" — a
  frase é da **D7**; a D19 a substituiu e manteve essa parte. Texto acertado; a premissa 11
  passou a citar a D7 e a dizer o que ela implica (o responsável EducaManto, papel Ensaio, não
  cria o evento do orçamento que ele mesmo gerou).

Nenhuma pergunta reabre D1–D36, o que o dono já contrariou ou as respostas de 30/09: "comissão
já paga não segura evento no sync" não é tocada pela Q5-C (lá é troca de tipo, não sumiço); o
retido, o BV e o imposto do cancelado não aparecem neste item; a Q4-C usa a base da D2 e fica
atrás do 3a.

**Dúvidas com a base errada, corrigidas pelo código.**

- **Q4 antiga (hoje Q3, teto)** — a conferência de código já tinha corrigido o fato (o teto não
  aparece para quem escala). Relida como pedido: a pergunta continua de pé — o máximo fica
  descobrível por tentativa e o teto limita o cachê, que é a base da comissão de 5% —, mas o
  "Por que importa" trazia quatro `arquivo:linha`; reescrito na língua do dono. A opção C dizia
  "contraria a decisão da 236": a 236 é feature entregue, não decisão D; agora diz "muda a regra
  da 236 só para o EducaManto".
- **Q6 antiga (hoje Q5, troca de tipo)** — o "Por que importa" dizia que a troca muda quem
  recebe; faltavam dois fatos do código: em evento **sem vendedor** (o 354) ninguém passa a
  receber — a linha é cancelada (`comissoes_ops.py:816-839`) —, e comissão **já paga** fica com
  quem recebeu sem que o sistema gere nada para o outro lado (`:852-865`: linha paga não é
  alterada e não nasce segunda linha). Os dois entraram no texto. O título ganhou "pela
  plataforma", porque a troca pelo Google virou a Q8, e a opção B avisa que o Google a contorna.
- **Q7 antiga (hoje Q4, valores)** — "acréscimo do vendedor — a comissão de quem revende": no
  código é a "comissão do vendedor em R$" somada ao preço (`pricing_ops.py:396, 431-433`), não
  só do revendedor. O texto passou a dizer o que acontece com esse dinheiro hoje (não vira nada
  no evento, o sistema não registra a quem é pago, e fica dentro do lucro que dá os 5% do
  responsável — R$ 75 no orçamento 39) e que, em vários dias, o valor é o total da página no 1º
  dia. O título virou pergunta de sim/não com as duas metades à vista.
- **Q8 antiga (hoje Q2, vincular depois)** — "custa um endpoint" saiu (jargão). Entraram as duas
  consequências que o dono precisa saber antes de dizer sim: vaga criada com outro nome não é
  reconhecida (o 354 tem nove personagens pelo nome; vincular criaria as vagas por função ao
  lado), e o evento vinculado deixa de ter o elenco reconciliado pelo título do Google.

**Premissas acrescentadas ou reescritas (seção 8), e por que não são pergunta.**

- **21 — quais linhas viram vaga** (a Q2 antiga; motivo acima).
- **22 — tipo travado enquanto o orçamento EducaManto estiver ligado**: estava só no desenho da
  tela (seções 4 e 5). É restrição nova para a comercial, mas reversível num clique ("Desligar")
  e sem efeito em dinheiro; fica à vista para o dono discordar.
- **23 — troca de tipo que o Google recusa é desfeita, e a comissão sincroniza depois**: técnica
  (a conferência de código a deixou na seção 4 como "premissa, a confirmar no plan"); listada.
- **24 — no vínculo posterior, vaga com outro nome não é reconhecida**: consequência do desenho
  "só cria o que falta, nunca apaga"; está dita na Q2, que é onde o dono decide se quer o botão.
- **11 (RBAC)**: ganhou a citação da D7 e a consequência para o responsável EducaManto. A falta
  de trava de autoria no vínculo continua premissa: o vínculo não escreve venda nem data da
  venda, e 15 dos 39 orçamentos são de quem não pode criar evento — com a trava da 301 o botão
  não serviria para eles.
- **13 (sync)**: deixou de dizer "o sync não ganha regra nova" sem ressalva; a parte de comissão
  é a Q8.

**Premissas conferidas e mantidas** (decidem regra, mas mantêm o que já existe ou só
acrescentam): 4 (equipe lida do cadastro vivo — só o Superadmin muda o cadastro, e é ele quem vê
o teto), 7 (a vaga "Coordenador" continua nascendo — quem marca a lista no musical é a 4b-Q8),
10 (origem vira `platform` — dita na Q2), 12 (sair de EducaManto não apaga nada), 14 (título =
nome do musical, editável), 15 (nenhum ensaio é criado; os 1247/1248 são passado e a fila do
Ensaio é a Q7), 16 (contratação Manto embutida: zero casos), 18 e 20.

**Cada dúvida, pelo crivo (negócio? o código responde? já decidida? formato? linguagem?).**

- **Q1 (vários dias)** — fica; é escopo e ordem de entrega, e a diferença A × C é dinheiro.
- **Q2 (vincular em evento que já existe)** — fica; é escopo (uma tela a mais) e é o que serve
  aos quatro eventos de hoje. Só Comercial e Superadmin (D7).
- **Q3 (teto)** — fica; limite de dinheiro para quem escala.
- **Q4 (valor de venda e acréscimo do vendedor)** — fica; a metade do acréscimo é dinheiro que
  hoje não tem registro.
- **Q5 (troca de tipo)** — fica; "quem pode" e "quem recebe".
- **Q6 (técnicos)** — fica com três opções; a D19 diz "técnico" sem dizer quais, e a B escala
  alguém sozinha.
- **Q7 ("precisa ensaio")** — fica; é e-mail de verdade à equipe de Ensaio. Irmã da 3b-Q8 e da
  4c-Q3 (`ENCAVALAMENTO.md`, 5.4): convém responder as três com a mesma regra.
- **Q8 (prefixo trocado no Google)** — nova.

Todas com "Por que importa", "Recomendado" com motivo, opções excludentes e "Resposta do dono"
em branco; títulos terminam em "?" e não trazem nome de função, de arquivo nem FR.

**Para quem consolida** (este papel só edita o plano 2b): `DUVIDAS.md` (`:223-340`) traz as oito
dúvidas antigas, na ordem antiga; `ENCAVALAMENTO.md` cita números que mudaram — `:25` e `:194`
("2b-Q7 = C" → **2b-Q4 = C**), `:494` ("2b-Q5" → **2b-Q7**), `:496` ("2b-Q3" → **2b-Q6**; o
conflito com a resposta de 30/09 que essa linha aponta está resolvido aqui), `:497` ("2b-Q7" →
**2b-Q4**), `:532` ("2b-Q6" → **2b-Q5**, e a porta 1 ganha a 2b-Q8); "2b-Q1 = B" continua
valendo (`:195`, `:495`). O plano 3b cita "2b-Q1 = A" na seção 9 e na seção 11 dele ("a ponta
do EducaManto no lote de dias"; sem número de linha — o arquivo está em revisão hoje): a A agora
é "um dia por vez, já agrupado", e a peça "criar o dia do grupo" passa a ser necessária também
ao 2b, mesmo sem o lote.

**Contagem**: 8 dúvidas antes, 8 depois — 1 removida (virou premissa), 1 acrescentada, 3 opções
removidas ou trocadas por conflito com decisão (Q1-C, Q1-A, Q6-D), 4 textos de base corrigidos.

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283`, código e espelho só em leitura. Pergunta única:
o que falta para este plano virar spec sem surpresa. Nada do que existia foi reescrito; cada
acréscimo está marcado "(crítica de completude, 02/10)" no lugar. Bloco gravado por partes, na
ordem em que as lacunas foram fechadas — tudo o que está listado já está aplicado no texto.
_(concluído em 02/10)_

**Lacunas preenchidas:**

Seção 4, bloco novo "Bordas por classe de cenário" (antes de "Contratos"), tudo lido no código:

1. **Concorrência** — sem 1:1, dois cliques criam o mesmo dia duas vezes (e dois e-mails ao
   Ensaio); guarda proposta: linha do orçamento bloqueada + 409 para mesma página na mesma data,
   e linha do evento bloqueada no `PATCH` (premissa 25). Registrado o que não se fecha: a edição
   em bloco aberta apaga as vagas recém-criadas (`event_ops.py:279-284`).
2. **Ramos da frase da troca de tipo** — satélite, sem venda, cortesia, cancelado e responsável
   não configurado não têm linha de comissão: histórico só com a troca, sem confirmação da Q5.
3. **SHOW ⇄ EducaManto** — `aplicar_troca_de_tipo` devolve no primeiro ramo (o ramo novo tem de
   ser composto); SHOW → EDUCAMANTO apaga os ensaios marcados, no Google também, e desliga
   "precisa ensaio". Virou a **Q9** (há precedente real: evento 181).
4. **Evento cancelado** — as edições não o recusam; a comissão não renasce; o sync o pula (a Q8
   não o alcança); "vivo" = `cancelled_at IS NULL` em todas as contas; "próximo dia" de principal
   cancelado → 409.
5. **Evento marcado "Sumiu do Google" (303)** — `PATCH` aceito; troca de tipo não vai à Agenda e
   a premissa 23 não se aplica; Q8 só depois de reaparecer.
6. **Grupo** — quem é "o 1º dia" quando o botão parte de um satélite; histórico nos dois eventos;
   cancelar musical de N dias exige desagrupar antes (regra de hoje que passa a ser rotina);
   troca de tipo em satélite não mexe em comissão.
7. **Evento no passado** — a criação não recusa data passada e o aviso ao Ensaio sairia para
   musical já realizado (premissa 26); comissão com `payable_from` no passado entra no verify.
8. **Vazio e erro** — musical sem item marcado; musical que mudou depois do orçamento; `sessoes`
   incompatível e o fato de não ser gravado; mais eventos do que dias (premissa 27); orçamento
   sem data.
9. **Reaplicar depois de renomear duplica vagas** — `simular: true` e prévia no cartão
   (premissa 28).
10. **"Precisa ensaio" fora da criação** — liga sem e-mail, como a entrada em SHOW.
11. **Q6 = B** — a tarefa da Presença só existe para SHOW (`dashboard_service.py:184-196`).

Seção 7 — **Q9 nova** (SHOW → EducaManto: os ensaios marcados ficam ou são cancelados?), no fim,
formato completo, "Resposta do dono" em branco. É a única lacuna que era decisão de negócio: a
regra da 239 (saída de SHOW apaga ensaio, `event_ops.py:445-501`) passaria a valer para uma troca
que ela não previu. Das Q1–Q8, só a Q5 ganhou um parágrafo de fato (item 14); pergunta, opções,
recomendação e resposta de todas ficaram como estavam.

Seção 8 — **premissas 25 a 28** (guarda do dia duplicado; aviso de ensaio só em evento futuro e
só na criação; mais eventos do que dias avisa e não bloqueia; prévia antes de reaplicar). São
técnicas ou mantêm a liberdade de hoje; a 25 diz ao dono o que fazer se discordar.

Seção 4, tabela nova "Papéis — quem vê, quem edita e o que deve falhar" (depois de "Contratos"):

12. **Leitura por papel**, em dez linhas (Superadmin, Comercial, Financeiro, Casting, Figurino,
    Ensaio, Revendedor, Marketing/Artista 3D, Talento no portal, público), com o 403/401 de cada
    um. Achado: os dois endpoints novos caem **dentro** dos prefixos liberados ao Revendedor
    (`app/__init__.py:55`) — o gate da view é a única barreira.
13. **O React não decide RBAC** — `pode_criar_evento` no payload do histórico; cartão sem ação
    para quem só recebe `tem_educamanto`; linha nova no `docs/01` §4.3.
14. **A Comercial não recebe `kpi`** (`agenda_read.py:1079-1084`): o diálogo de confirmação da
    Q5 não tinha de onde tirar "quem recebe" para o papel que mais troca o tipo → campo
    `venda.comissao_beneficiario` (seção 4, Frontend). E o `warnings` com os dois valores
    mostraria à Comercial a comissão do responsável (e, por ela, o lucro) → **premissa 29** e um
    parágrafo de fato no "Por que importa" da **Q5** (sem resposta do dono; pergunta, opções e
    recomendação intactas).

Seção 4, blocos novos "Escritas externas que o 2b alcança" e "Gêmeo Jinja e outros chamadores":

15. **E-mail e Google (constituição XIV)** — inventário das cinco escritas externas pelas quais
    o 2b passa (nenhuma nova): três na Agenda **sem trava** (criar, regravar título, apagar
    ensaio na troca SHOW → EDUCAMANTO) e dois e-mails sob `_suppress_mail`. O verify chama
    `sync_events(items)` com lista dublada e dubla ViaCEP e Maps, como o `verify_303.py`.
16. **Gêmeo Jinja** — a criação Jinja e o `verify_236.py` chamam o mesmo `_create_event_core`
    (chaves novas por `data.get`, assinatura intacta); o recorte do responsável EducaManto segue
    o título na API e no Jinja; nenhuma rota Jinja viva mostra tipo ou cartão de comissão.

Seção 4, "Frontend interno":

17. **Deploy cruzado, o lado que faltava** — bundle novo com backend antigo cria o evento sem
    equipe e sem ligação, com 201; a tela confere `relatorio_educamanto` e avisa. 404 do prefill
    e do `PATCH` com mensagem; cartões tolerantes a chave ausente (lição do `16f6f1a`).
18. **Estados de tela** — carregando, vazio, erro, botão desabilitado durante a requisição e o
    409 do dia duplicado.

Seção 4, "Portal ou público" e "Docs":

19. **Mobile (Princípio X)** — não se aplica (nenhum arquivo nem payload do portal ou da vitrine
    muda; conferido por `grep`). Registrado um limite que os vários dias expõem: o portal mostra
    o ensaio só no cartão do evento pai (`portal_ops.py:218-242`).
20. **Docs, ponto a ponto** — o que entra no `docs/01` (inclusive a linha do §4.3 e a lista de
    tipos em `:221`), as dívidas novas do `docs/05`, `docs/00` não muda. **Dois textos que
    mentem hoje**: `docs/04:286` (taxa EducaManto como constante; desde a 223 é configuração) e
    `docs/01:1595` (gestão do musical "Comercial e Superadmin"; gravar é só Superadmin).

Seção 6:

21. **Onze cenários novos (22–32)**, um por classe que a lista não cobria: dia duplicado,
    simulação, troca de tipo sem linha de comissão (satélite, sem venda, cancelado), frase por
    papel, SHOW ⇄ EducaManto, evento marcado pela 303, próximo dia a partir de satélite e de
    principal cancelado, evento no passado, vazio/erro, os 401/403 que faltavam (Financeiro,
    Figurino, Marketing, Artista 3D, sem sessão, Revendedor puro) e o fecho "zero e-mail, zero
    Google". E, nos portões, as telas por papel e a janela de deploy simulada.

Seção 10:

22. **Migration** — nome provisório e `down_revision` de hoje (`a7c3e91f4d28`); reversível na
    estrutura, não no dado; preenchimento por nome exato (os oito nomes do espelho estão limpos —
    recontar em produção); sem backfill de ligação; sem índice e sem `CHECK`, com o porquê;
    `seed.py` não toca musical; `eventos` do histórico em uma consulta só.
23. **Tamanho** — a estimativa de ~62 não batia mais com o desenho depois das três revisões de
    hoje: recontado por fase, **~84** (Peça 1 de 9 para 14, Peça 2 de 14 para 20, frontend de 14
    para 19, verify de 9 para 13). Cabeçalho ajustado. Registrado o corte possível: a Peça 1
    sobe sozinha, sem migration, se o dono quiser o conserto do dinheiro antes.

Seção 9:

24. **1b-Q1 e 2a** — com a Q1 = A todo musical de vários dias nasce agrupado, e cancelar o
    principal exige desagrupar antes: o caso da 1b-Q1 deixa de ser raro (hoje o único grupo
    futuro é o do Jundiaí — conferido no espelho).
25. **239** — a Q9 é exceção à decisão 7 daquela rodada; dito o que muda e o que não muda.
26. **Caminho de exclusão, consolidado** — evento excluído ou apagado pelo sync, orçamento sem
    exclusão, musical apagado, "Desligar". Nada novo em `_clear_event_side_tables` nem em
    `sumico_ops.py` (confirma a conferência de código).
27. **Pagamento programado ou recorrente** — não se aplica, com o porquê.

Seção 4, tabela nova "O que a tabela de contratos ainda não tinha" (depois de "Papéis"):

28. **"Criar o próximo dia" não tinha contrato** — a regra entrou no desenho (Q1 = A) sem chave
    nem endpoint. É a mesma peça que o 3b desenhou como `POST /api/events/<id>/dias-adicionais`;
    registrado que tem de ser **um** mecanismo, com as mesmas recusas (satélite, cancelado,
    marcado pela 303, ENSAIO, mesmo dia e hora). Na mesma tabela, os campos que as outras
    lacunas somam: `simular`, `avisos`, `venda.comissao_beneficiario`, `pode_criar_evento`,
    `cancelado` em `eventos`, o 409 do dia duplicado e o 400 de `sessoes`.

Seção 5:

29. **Arquivos que a lista não tinha** — `group_ops.py` (Q1 = A), `_sair_de_show` (Q9) e, só com
    Q6 = B, `dashboard_service.py` e `sumico_ops.py`.

**Passado pela lista e sem lacuna** (não virou texto novo): evento que veio do Google (a troca
de origem, o aviso do Jundiaí e a Q2 já cobriam); o `[texto que mente]` do cartão da comissão;
os gêmeos de `app/financeiro/routes.py` (só o recorte da linha 1448, que não muda).

**Não conferido por este papel**: nada foi aberto em tela nem rodado (só leitura). Os
`arquivo:linha` dos acréscimos foram abertos um a um; a árvore de trabalho só difere de
`f6ad283` em `docs/specs/PLANO_BACKLOG_SETEMBRO.md` e em `docs/backlog/` (`git status`), então valem
contra `HEAD`. As contagens são do espelho de 30/09, não de produção.

**Para quem consolida** (este papel só edita o plano 2b): `DUVIDAS.md` ganha a **2b-Q9**;
`ENCAVALAMENTO.md` (`:24`, `:574`) conta 8 dúvidas e "G (~62)" para o 2b — agora 9 e ~84; a
seção 4.11 de lá ("EducaManto atravessando os outros") ganha a 1b-Q1 × 2b-Q1 e a Q9 × 239; e a
premissa 29 (quem vê os valores no aviso) pesa na 2b-Q5 já listada lá.

**Contagem**: 29 lacunas preenchidas — 11 bordas de cenário, 3 de papéis e RBAC, 2 de e-mail /
Google / Jinja, 2 de deploy e tela, 2 de portal e docs, 1 de verify (onze cenários), 2 de
migration e tamanho, 4 de dependências, 1 de contrato, 1 de arquivos; **1 pergunta nova (Q9)**,
**5 premissas novas (25–29)**, 1 parágrafo de fato acrescentado à Q5 (sem resposta do dono),
nenhuma pergunta, opção, recomendação ou resposta existente alterada.

### Respostas do dono aplicadas — 06/10/2026

Aplicador das respostas, base `main` em `f6ad283`, código e espelho só em leitura. **Nenhuma das
nove dúvidas deste plano foi respondida**: o que mudou aqui veio de respostas a outros planos
(bloco "Respostas de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`, `:113-131`, e a seção 7 dos
planos 1b, 1c e 3a). Nenhuma linha "Resposta do dono" ou "Leitura" foi tocada — aqui estão todas
em branco. Bloco gravado por partes.

**Respostas que pesam neste plano, e onde:**

- **1b-Q1 = C** (cancelar todos os dias ou só alguns, sem desagrupar; devolução parcial por dia) —
  a base do musical de vários dias. Com a Q1 = A daqui todo musical de vários dias nasce
  agrupado, e cancelar o grupo deixou de ser "dois desagrupar e três cancelamentos". Aplicado na
  seção 4 (bordas, "Grupo": a regra de hoje fica como o que vale **até a 1b subir**; excluir o
  principal continua pedindo desagrupar, mas o 1º dia tem a venda e não é excluível,
  `cancel_ops.py:75-92`), na seção 4 "Docs" (a dívida "desagrupar N−1 vezes" saiu do `docs/05`),
  na seção 9 (o 2b, com Q1 = A, convém subir depois da 1b; os dois efeitos que o musical torna
  comuns e são da 1b), na seção 10 (deploy) e no cenário 34 do verify. **A Q1 não muda de base**:
  cancelar pesa igual nas três opções (todas terminam agrupadas); ganhou uma frase dizendo isso.
- **3a-Q1 = B, 3a-Q2 = A com alerta e a regra nova do PIX** — a base da **Q4**. O texto antigo
  recomendava a B ("o acréscimo fica fora por enquanto: virar BV é a mecânica do 3a e merece a
  mesma conferência"); a mecânica agora está decidida, e o dono disse que BV sem PIX não pode
  entrar na agenda. Conferido no código e no espelho o que o acréscimo é: a calculadora EducaManto
  o chama de "Comissão do vendedor em R$" (`app/educamanto/pricing_ops.py:396`), somado antes da
  nota (`:433-435`), e a 235 o registra como "comissão dele"
  (`specs/235-educamanto-responsabilidades/spec.md:26` — _corrigido na conferência; a citação
  original apontava `docs/regras-de-negocio/EspecificacoesEducamanto.md:26`, que é o rider de som_); só os
  orçamentos 38 e 39 (16/09) têm acréscimo, R$
  1.500 cada, os dois gerados por usuário Comercial; os três v2 do responsável EducaManto (35–37)
  têm zero. O sistema não distingue esse uso do BV de quem indicou — por isso a Q4 ganhou a
  opção **D** (o alerta da 3a-Q2, recomendada) e a **E** (separar BV de comissão na calculadora
  EducaManto, a forma completa de "o BV nasce na calculadora"); a **C** manteve a letra e o
  sentido (o acréscimo sempre vira BV), agora com as regras de 06/10, e diz o efeito de pagar a
  comissão de quem vendeu como BV (inclusive na 6b). Exemplo conferido: à vista com nota do 39 =
  R$ 42.465,00 (`AVISTA_FATOR = 0,95`) → BV proporcional de R$ 1.425,00. Aplicado na seção 4 (Peça
  2, prefill e contratos; frontend, Novo evento), na premissa 16 (BV da contratação embutida, que
  a calculadora deixa marcar, `EducaMantoCalculadoraPage.tsx:891`), na seção 5, no cenário 33, na
  seção 9 (3a e 6b) e na seção 10.
- **1c-Q3 = C** (o ensaio do show cancelado cai junto, com aviso a quem marcou e aos artistas) —
  trabalho da 1b. Aqui: (a) seção 9 — o ensaio ligado ao 1º dia do musical (Q7 = A) cai quando
  o musical inteiro é cancelado, **se** a 1b cancelar os ensaios pelo vínculo com o evento e não
  só os do tipo SHOW; (b) **Q9** — a saída de SHOW apaga o ensaio sem avisar ninguém
  (`_sair_de_show`, `event_ops.py:445-501`; `delete_ensaio`, `:1698-1718`, não manda aviso); o
  "Por que importa" passou a dizer isso e a pedir que o dono diga se o aviso da 1c-Q3 vale para
  a opção B. Opções e recomendação intactas.
- **1b-Q2 (A com regra) e 1b-Q4 (B com regra)** — BV e comissão do cancelado proporcionais ao
  retido, na data original; cachê pago ao elenco como multa no cancelamento em cima da hora.
  Valem para a comissão do responsável EducaManto e são da 1b; a seção 9 diz que não mudam com o
  2b e registra que o dia cancelado continua no grupo, com os cachês dele na base dos 5%
  (`_group_cost`, `comissoes_ops.py:615-620`, não olha cancelamento) — certo para a multa.
- **1b-Q3 (A com exceção)** e **3a-Q3 = A** — comissão paga errado no passado fica, salvo a paga
  a menos, que se completa. São do passado (D16 e D15) e não alcançam regra deste plano; mas a
  Q5 afirmava, como desenho, que na troca de tipo depois da comissão paga "o sistema não gera
  nada para o outro lado" — quem passa a ter direito fica sem nada. É o caso "pago a menos" que o
  dono acabou de mandar completar, só que daqui para a frente: a **Q5** ganhou uma frase no "Por
  que importa" pedindo que ele diga se a regra vale aqui. Não virou pergunta nova (é uma ressalva
  da Q5, que já trata a comissão paga na opção C); opções e recomendação intactas.
- **3a-Q5 = B** (% do BV à mão sobre o preço antes do BV e da nota): o acréscimo EducaManto é em
  reais e entra antes da nota, como a D2 manda; nada a mudar.
- **1d-Q1** e a regra do 1d: sem contato com este plano.

**Perguntas reescritas (numeração mantida):**

- **Q4** — "Por que importa" (definição do BV de 06/10, quem usou o acréscimo, efeitos de virar
  BV), recomendação (B → **D**) e opções (B ganhou "e a tela não fala dele"; C com as regras de
  06/10 e o efeito sobre a comissão de quem vendeu; **D** e **E** novas). Título intacto.
- **Q1** — uma frase no "Por que importa" (cancelar não muda entre as opções; até a 1b subir vale
  a regra de hoje). Opções e recomendação intactas.
- **Q5** — uma frase no "Por que importa" (a regra "pago a menos se completa" da 1b-Q3).
- **Q9** — uma frase no "Por que importa" (a saída de SHOW apaga o ensaio sem aviso; a 1c-Q3).

**Perguntas novas:** nenhuma. O que as respostas abriram aqui coube nas quatro reescritas; o
cachê do dia cancelado na conta do responsável e o alcance do ensaio cancelado são da 1b.

**Texto que descrevia o que o dono não escolheu, corrigido:** a regra "cancelar o principal exige
desagrupar" escrita como permanente (seção 4, bordas "Grupo"; seção 9, "1b-Q1 e 2a"; dívida do
`docs/05`) passou a ser a regra **até a 1b subir**; a 1b-Q2 descrita como "BV negociado" (seção
9, 1b) passou a "proporcional ao retido, na data original"; a recomendação da Q4 que deixava o
acréscimo sem registro passou ao alerta. Os blocos anteriores desta seção 11 (conferência de
código, revisão de negócio e crítica de completude de 02/10) são registro e não foram reescritos:
onde eles dizem "cancelar musical de N dias exige desagrupar" (crítica de completude, itens 6 e
24) ou "Q4 = C usa a base da D2" (revisão de negócio), vale o texto do plano acima.

**Cabeçalho e resumo**: governam também as respostas de 06/10 de outros planos; tamanho **~86**
(seção 10: +1 verify, +1 frontend com a Q4 = D; C soma ~3, E ~8); "Respostas aplicadas 06/10".
A seção 1 ganhou o trecho do PLANO com as duas respostas que pesam aqui.

**Não conferido**: nada rodado nem aberto em tela. Os números do acréscimo são do espelho de
30/09 — recontar em produção junto do bloco F da seção 3 (orçamentos depois de 16/09). Os planos
1b, 1c e 3a estão sendo revistos hoje por outros papéis; o que este bloco diz deles é o texto das
respostas e da seção 7 de cada um, lidos em 06/10.

**Para quem consolida** (este papel só edita o plano 2b):

- `DUVIDAS.md` — regerar (`docs/backlog/ferramentas/gerar_duvidas.py`): a 2b-Q4 mudou de
  recomendação (B → D) e ganhou as opções D e E; Q1, Q5 e Q9 ganharam uma frase.
- `ENCAVALAMENTO.md` — `:26` ("~84" → ~86); `:27` e `:220` ("2b (só se 2b-Q4 = C)" → C **ou E**;
  a D, recomendada, não depende da 3a); `:463-464` e `:630` (a 1b-Q1 foi respondida C: o grupo do
  musical se cancela sem desagrupar, na 1b, e o 2b com Q1 = A convém subir depois dela — nas
  variantes B e C de `:86-128` o 2b sobe antes da 1b); `:632` (2b-Q4: com C ou E depende da 3a;
  recomendada D); `:634` (a 1c-Q3 foi respondida C: a pergunta irmã da 2b-Q9 decidiu cancelar
  **com aviso**).
- **Plano 1b** — (a) com a 1b-Q1 = C e a 2b-Q1 = A, o dia cancelado de um musical continua no
  grupo e `_group_cost` soma os cachês dele na base dos 5% do responsável: a dívida "cachê de
  satélite cancelado em `_group_cost`" (seção 9 de lá, "Fora de escopo mantido") deixa de ser
  caso raro — reavaliar com a multa da 1b-Q4; (b) a 1c-Q3 = C, construída na 1b, precisa cancelar
  o ensaio pelo **vínculo** (`parent_event_id`) para alcançar o ensaio do EducaManto, e dizer se o
  aviso vale também para a saída de SHOW por troca de tipo (`_sair_de_show`), que hoje apaga o
  ensaio calada.
- **Plano 3a** — a seção 9 de lá ("2b: … o BV de lá é assunto de lá") cobre só a contratação
  embutida; o acréscimo do vendedor do EducaManto é a 2b-Q4 (C ou E usam o mecanismo do 3a).

**Contagem**: 0 respostas deste plano; de outros planos, 9 respostas e a regra nova do PIX lidas,
8 com efeito aqui (1b-Q1, 1b-Q2, 1b-Q3, 1b-Q4, 1c-Q3, 3a-Q1, 3a-Q2 e a regra do PIX) e 2 sem
efeito (3a-Q3, 3a-Q5); 4 perguntas reescritas (Q4 de verdade; Q1, Q5 e Q9
com uma frase); 0 perguntas novas; 2 opções novas (Q4-D e Q4-E); 1 premissa ampliada (16); 2
cenários novos no verify (33 e 34); seções tocadas: cabeçalho, resumo, 1, 4, 5, 6, 7, 8, 9, 10.

### Conferência das respostas de 06/10/2026

Revisor adversarial do bloco acima, base `main` em `f6ad283`, código por `git show HEAD:` e
espelho só por `sql_ro.py`. Para cada resposta que toca o plano, as palavras do dono (seção 7 dos
planos 1b, 1c e 3a e o bloco "Respostas de 06/10/2026" do PLANO) foram cruzadas com o plano
inteiro, lido por trechos (frase quebrada não casa com `grep`). As dez linhas "Resposta do dono"
estão em branco e nenhuma linha "Leitura" existe aqui — nada foi mexido nelas; nenhuma pergunta
aberta ganhou resposta.

**Infidelidades corrigidas** (o texto não seguia a letra da resposta):

1. **Q4 — a primeira frase da 3a-Q1 ficou de fora, e a recomendação ia contra ela.** O dono disse
   "O BV deve ser calculado e definido na calculadora de orçamento"; o "Por que importa" só trazia
   a proporção e o PIX, e a recomendação D deixava o BV **fora** da calculadora (lançado à mão no
   evento, se alguém lembrar), justificada pela 3a-Q2 — que é a resposta para a venda **digitada à
   mão** (3a, Q2: "Quando o valor de venda do evento foi digitado à mão…"); aqui a venda vem da
   página, o caso em que o 3a leva o BV sozinho (3a, seção 4, abertura). Com a D um evento com BV
   entra na agenda sem o BV e sem o PIX, o que a regra nova ("de extrema importância… obrigatório
   colocar o PIX") proíbe. Corrigido: o "Por que importa" traz a frase dele; recomendada a **E** (o
   BV definido na calculadora EducaManto, separado da comissão), com a D só como ponte se o 2b
   subir antes do 3a (variante B do `ENCAVALAMENTO.md`; nas A e C o 3a já vem antes). Propagado:
   seção 4 (Peça 2, "Acréscimo do vendedor"; frontend, Novo evento), seção 5, cenário 33 (com a E,
   o 39 sem marca não grava BV; o caso dos R$ 1.425,00 vai para um orçamento de teste marcado),
   seção 9 (abertura, 3a e 6b), seção 10 e cabeçalho.
2. **Q4 — fato que não se sustentava.** "Só dois orçamentos têm acréscimo" vale só no formato
   atual: nos 39 são nove (`SELECT … substring(snapshot from '"acrescimo": ([0-9.]+)')`: os 38 e
   39 e mais quatro do mesmo usuário Comercial, de R$ 1.000 a R$ 1.500; três do Superadmin, de
   R$ 1.000, em 24/06; o único de revendedor tem zero). E "a comissão de quem vendeu, que é o único
   uso que o campo teve até hoje" era conclusão sem prova — o próprio texto dizia que o sistema não
   sabe. O que se sabe, e entrou: o campo nasceu na 078 para o Revendedor EducaManto, nas palavras
   do dono "essa diferença é a comissão do vendedor" (`specs/078-revendedor-educamanto/spec.md:10-11,
   21, 59-62, 105-107`), e a tela diz embaixo dele "esta é a sua comissão"
   (`EducaMantoCalculadoraPage.tsx:1016`).
3. **Seção 9, efeito (b) — "certo para o cachê pago como multa (1b-Q4)".** O dono não disse que a
   multa entra na base da comissão do responsável. No desenho de 06/10 da 1b a multa ao elenco é
   **Gasto Extra** "Multa de cancelamento" (fora da base, `comissoes_ops.py:677-678`), se ela mexe
   na comissão é a 1b-Q10, aberta, e `_group_cost` passa a ignorar o dia cancelado (1b, seção 4,
   "Venda de vários dias"). Reescrito com esses três fatos.
4. **1b-Q1 = C — "todos os dias ou apenas alguns".** O plano dizia "um dia só se cancela" e
   "inteiro ou por dia"; e cancelar só o 1º dia, mantendo os outros, ficou aberto na 1b (1b-Q5).
   Corrigido no cabeçalho, no resumo, na seção 4 (bordas, "Grupo"), na abertura da seção 7, na
   seção 9 (abertura e "1b-Q1 e 2a") e no cenário 34.
5. **Premissa 16 — BV marcado na contratação Manto embutida.** Ela o amarrava à Q4: com D só o
   alerta, com A ou B "fica fora". Esse BV **é** BV definido na calculadora (D2, 3a-Q1) e não tem a
   dúvida do acréscimo do vendedor; deixá-lo fora ou só no alerta poria na agenda um evento com BV
   sem BV e sem PIX. Reescrita: entra pelo mecanismo do 3a em toda resposta da Q4 que cria o evento
   com valores (B a E); antes do 3a, o relatório avisa. Zero casos no espelho.

**Restos contraditórios corrigidos:**

- "Q4 = D (recomendada)" em seis lugares (seção 4 duas vezes, 5, 8, 9 duas vezes) e "~86" como
  total — agora ~97 com as recomendadas (Q4 = E e Q10 = C; seção 10 diz a conta).
- Seção 9, efeito (a): "vale para o EducaManto **se** a 1b cancelar os ensaios pelo vínculo" — o
  desenho de 06/10 da 1b já cancela todo ensaio vivo ligado a cada dia (1b, seção 4, "Ensaio do show
  cancelado e aviso"); a condição saiu. Entrou a consequência que o 2b cria: com a Q7 = A o ensaio
  do musical mora no 1º dia, e se a 1b-Q5 deixar cancelar só o 1º dia ele cai com os outros dias
  ainda vivos.
- Q9: "esse cancelamento automático não avisa ninguém" — quem faz a troca vê o aviso na tela e o
  histórico registra (`_sair_de_show`, `event_ops.py:458-464, 491-500`); quem não é avisado é a
  equipe de Ensaio e o elenco. E "artistas escalados nele": o ensaio não tem escalação própria; são
  os escalados no evento.
- Seção 9, abertura: "não depende de nenhum item para subir" — com a Q4 = E ou C depende do 3a;
  com a Q10 = C e a Q9 = D usa peças da 1b. Seção 10, deploy: idem.
- Seção 4, "Comissão: nenhuma regra muda", e seção 5, `comissoes_ops.py` "nenhuma regra muda" —
  valem salvo a Q10 = B ou C (`_sync_commission_payment`, `comissoes_ops.py:804-876`, hoje deixa a
  linha paga como está e não cria nada para o outro, `:852-865`).
- Bloco acima, citação errada: `docs/regras-de-negocio/EspecificacoesEducamanto.md:26` (é o rider de som) →
  `specs/235-educamanto-responsabilidades/spec.md:26`; corrigido no lugar, com a marca.

**Perguntas ajustadas:**

- **Q4** — "Por que importa" com a frase "definido na calculadora", a origem do campo (078) e a
  contagem certa; recomendação D → **E**. Título e opções intactos.
- **Q5** — a frase de 06/10 afirmava, para todas as opções, que "o sistema não gera nada para o
  outro lado" e pedia "diga na resposta" sem opção: regra de dinheiro decidida em silêncio. Agora
  a Q5 só diz que a comissão paga não é reescrita e aponta a Q10.
- **Q9** — o "diga na resposta" virou a opção **D** (como B, com o aviso da 1c-Q3 à equipe de
  Ensaio e ao elenco). Recomendação intacta (A).
- **Q10, nova** (nasceu da resposta de 06/10 à 1b-Q3): comissão já paga quando o tipo muda — quem
  passa a ter direito recebe? A 1b-Q3 ("a não ser que deveria ter pago mais e paguei de menos")
  manda completar a paga a menos no passado; a D14 manda descontar a paga a mais daqui para a
  frente; o caso é daqui para a frente e as duas apontam para lados diferentes, então é pergunta,
  não texto. Recomendada C (paga quem tem direito e desconta o outro no próximo repasse, a régua
  da D14). Hoje sem caso (seção 3, B e D; o evento 181 não tem venda).

**Conferido e sem correção:** 1b-Q2 na seção 9 ("proporcionais ao que sobrou, na data original");
3a-Q3 e 3a-Q5 sem efeito aqui; o 1c-Q3 citado no trecho da seção 1; `pode_excluir`
(`cancel_ops.py:75-92`) e a recusa do líder (`:289-292`); o exemplo de R$ 1.425,00 (à vista com
nota do 39 = R$ 42.465,00, `AVISTA_FATOR` 0,95); a Q1 (cancelar não muda entre as opções); 1d-Q1
sem contato com o plano. As perguntas reescritas pelo bloco acima passam no parser do
`gerar_duvidas.py` (10 dúvidas, opções contadas: Q4 5, Q9 4, Q10 4), lido sem gravar.

**Não conferido:** nada rodado nem aberto em tela; os planos 1b e 3a estavam sendo editados por
outros papéis durante esta conferência — as citações a eles são por seção, não por linha.

**Para quem consolida** (substitui os recados do bloco acima onde divergem):

- `DUVIDAS.md` — regerar: 2b-Q4 recomenda **E** (era B, depois D); 2b-Q9 tem a opção D; 2b-Q10
  nova; 2b-Q5 sem o "diga na resposta".
- `ENCAVALAMENTO.md` — `:26` (~84 → ~97 com as recomendadas; 10 dúvidas); `:27` e `:220` (2b
  depende da 3a com a 2b-Q4 = C **ou E**, e a E é a recomendada — na variante B a D é a ponte);
  `:632` (idem); `:634` (a 1c-Q3 foi respondida C, com aviso: a 2b-Q9 ganhou a opção D com esse
  aviso); a 2b-Q10 usa o desconto no próximo repasse da 1b.
- **Plano 1b** — (a) o recado (b) do bloco acima ("cancelar pelo vínculo") já está no desenho de
  lá; o que falta dizer lá: com a 2b-Q7 = A o ensaio do musical é ligado ao 1º dia, então a 1b-Q5
  (cancelar só o 1º dia) cancela o ensaio da venda inteira enquanto os outros dias seguem; (b) a
  seção 8 de lá ainda lista "cachê de satélite cancelado em `_group_cost`" como fora de escopo,
  contra o desenho de 06/10 da seção 4 de lá, que o filtra; (c) a 2b-Q9 = D e a 2b-Q10 = C
  chamariam peças da 1b (o aviso do ensaio cancelado; o desconto no próximo repasse).
- **Plano 3a** — a premissa 18 de lá ("contratação Manto embutida fica fora… item 2b"): o 2b passa
  a levar esse BV pelo mecanismo do 3a (premissa 16 daqui), e com a 2b-Q4 = E a calculadora
  EducaManto ganha o BV separado da comissão — mesmo mecanismo de proporção e PIX.

**Contagem**: 5 infidelidades corrigidas; 6 restos contraditórios corrigidos; 4 perguntas
ajustadas (Q4, Q5, Q9 e a Q10 nova); 0 respostas inventadas; 0 linhas "Resposta do dono" ou
"Leitura" tocadas.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`, código por `git show HEAD:` e nada rodado. Lidos: este plano inteiro; o
bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`); a seção 7
da 1b (Q5, Q7 a Q11), da 1c (Q1, Q2, Q4, Q5) e da 3b (Q1, Q4); da 1b, a seção 4 ("Venda de vários
dias", "Ensaio do show cancelado e aviso") e a seção 8 (o que se congela no cancelamento).
**Nenhuma dúvida deste plano foi respondida** — as dez "Resposta do dono" seguem em branco e não
foram tocadas.

**Respostas que pesam neste plano, e onde:**

- **1b-Q5 = B** (só o 1º dia cancelado: a venda passa ao dia seguinte, que vira o principal). Com
  a Q1 = A todo musical de vários dias nasce agrupado, então o caso é do 2b também. Aplicado na
  seção 4 ("Grupo": o que isso pede do 2b, de i a iv — a ligação com a página fica em cada dia,
  fora dos 14 campos que o "passar a venda" leva, `group_ops.py:47-52`; "o 1º dia" vira o novo
  principal; a comissão do responsável vai junto; ensaio e "precisa ensaio" são da 1b) e em
  "precisa ensaio"; Q1 e Q7 (uma frase); seção 9 ("1b" e "1b-Q1 e 2a"); cenário 34 reescrito
  (três casos); seção 10 (deploy).
- **1c-Q2, Q4 e Q5** (o cancelado não aparece nas telas nem em lista de escolha; recusa ações).
  O histórico EducaManto mostrava o dia cancelado "com a marca" — agora `eventos` (histórico e
  prefill) só traz evento vivo; saiu `cancelado?: bool` do contrato; o cartão do orçamento num
  cancelado fica sem ações (o 409 já existia). Se a tela do cancelado ainda aceita trocar o tipo é
  regra da 1c para todo cancelado; o dinheiro não muda em nenhum caso, porque a 1b congela o
  beneficiário no ato. Aplicado na seção 4 (borda "Evento cancelado", contratos, frontend), seção
  5, premissa 31, seção 9 ("1c", "224"), cenários 24 e 35 (novo). Conferido: a fila do Ensaio, que
  o 2b passa a alimentar, já tira o cancelado (`app/api/dashboard_service.py:157`).
- **1b-Q11 = B** (em todo cancelamento: e-mail aos escalados, uma vez por pessoa; sino à equipe de
  Ensaio quando havia ensaio). A **Q9-D** dizia "o mesmo aviso que a 1b constrói" à equipe e ao
  elenco; o e-mail que a 1b usa é "Sua participação neste evento foi cancelada"
  (`send_removal_email`, `app/email_service.py:341`), falso numa troca de tipo em que o evento
  continua. A D ficou só com o sino; nasceu a **E** (D + e-mail novo "o ensaio foi desmarcado").
  Aplicado na Q9, na tabela de escritas externas (linha nova, só com E), seções 5, 9 e 10 e nos
  cenários 26 e 34.
- **1b-Q7** (o pago a menos do passado fica quieto; o daqui para frente é pergunta nova da 1b). A
  **Q10** citava a exceção da 1b-Q3 ("o pago a menos se completa") como regra do dono, e a opção B
  a usava de motivo. Reescrita: o passado quieto, a D14, e a Q10 como irmã da pergunta nova da 1b
  (venda que muda depois da comissão paga), para responder as duas do mesmo jeito.
- **1b-Q10 = A** (a multa não mexe em comissão nem BV): seção 9 ("1b" e "1b-Q1 e 2a"), onde estava
  "é a 1b-Q10, aberta".
- **3b-Q4 = A** (proposta de vários dias com um total por opção, sem preço por dia) — vale para a
  proposta do EducaManto? **Não muda nada aqui** (premissa 30): a resposta é da calculadora comum,
  e a proposta do EducaManto já mostra um total por página para todos os dias, a contagem de dias
  e nenhum preço por dia (`app/educamanto/pdf.py:133-158, 186-192`; a contratação embutida já tem
  um total por duração, `:208-228`); não lista datas porque o orçamento guarda uma data só
  (`quote_ops.py:268`). O 2b não toca o PDF.
- Sem efeito aqui, conferidas: **1b-Q8 e Q9** (a multa, informada artista por artista, sem prazo —
  é da janela de cancelar da 1b); **3a-Q4 = A** (o 2b não tem script do passado, premissa 20; o
  alerta da 3a-Q2 vale para evento criado depois do deploy, e todo evento do 2b é novo); **1c-Q1**,
  **3b-Q1** e **1d-Q2**.

**Perguntas reescritas (numeração mantida):** **Q9** (fim do "Por que importa"; D reescrita; E
nova; recomendação A intacta); **Q10** ("Por que importa" sem a exceção da 1b-Q3; B sem o motivo
dela; recomendação C, com a frase "se a resposta à irmã da 1b for outra, vale a mesma aqui"); **Q1**
e **Q7** (uma frase cada, a 1b-Q5).

**Perguntas novas:** nenhuma. O que as respostas abriram e não é deste plano: o ensaio e o
"precisa ensaio" do 1º dia cancelado sozinho (regra do cancelamento de vários dias, da 1b — vale
igual para o show de vários dias); editar o tipo de um cancelado (regra da 1c para todo cancelado).
A proposta do EducaManto virou premissa (30), não pergunta: nada muda nela.

**Texto velho corrigido:** "cancelar só o 1º dia é a 1b-Q5, aberta" (borda "Grupo", abertura da
seção 7, seção 9 "1b-Q1 e 2a", cenário 34, Q1); "se a multa mexe na comissão é a 1b-Q10, aberta";
"no histórico EducaManto o cancelado aparece com a marca, não some" (borda, dois contratos,
frontend); "a Q9 = D usa o aviso da 1b" (abertura da seção 9, bullet da 239); a regra "o pago a
menos se completa" na Q10. Os blocos anteriores desta seção 11 são registro e ficam como estão.

**Tamanho:** ~97 com as recomendadas, sem mudança (seção 10); a Q9 = E soma ~2.

**Para quem consolida** (este papel só edita o plano 2b):

- `DUVIDAS.md` — regerar: 2b-Q9 (D reescrita, E nova), 2b-Q10 reescrita, 2b-Q1 e 2b-Q7 com uma
  frase.
- **Plano 1b** — (a) no corte do 1º dia (1b-Q5 = B) o "passar a venda" não leva o ensaio nem o
  "precisa ensaio": o musical (e o show de vários dias da 3b) seguiria nos outros dias sem o
  ensaio e fora da fila do Ensaio, com o desenho de lá cancelando "o ensaio e o aviso do dia". Ir
  com a venda ou cair com o dia é regra de negócio — a 1c-Q3 falou do show cancelado, e aqui o
  show continua —; candidata a pergunta da 1b. (b) A linha de comissão EducaManto tem o ciclo no
  dia do evento e o reprocesso o regrava (`comissoes_ops.py:845-846, 858`): passada ao novo
  principal, ela passa a valer da data dele, contra o "mesmos valores e datas" do cenário 42 de
  lá — falta a variante EducaManto e a decisão (aceitar a regra da 109 ou congelar). (c) O
  "passar a venda" não pode levar nem apagar `educamanto_quote_id`/`educamanto_pagina` (fora de
  `SATELLITE_FIELDS_CLEARED`). (d) A pergunta nova da 1b-Q7 (venda que muda depois da comissão
  paga) é irmã da 2b-Q10: convém citar uma na outra.
- **Plano 1c** — a seção 9 de lá diz "2b: sem encavalamento (não toca cancelado nem agenda)"; o 2b
  lista os eventos de uma página no histórico EducaManto (agora só os vivos, premissa 31). Se a
  tela de um cancelado ainda aceita editar o tipo é regra que o 2b espera de lá (cenário 24).

**Contagem**: 8 respostas da segunda rodada com efeito aqui (1b-Q5, Q7, Q10 e Q11; 1c-Q2, Q4 e
Q5; 3b-Q4, esta para registrar que nada muda) e 6 sem efeito (1b-Q8 e Q9, 3a-Q4, 1c-Q1, 3b-Q1,
1d-Q2); 4 perguntas reescritas (Q9, Q10; Q1 e Q7 com uma frase); 1 opção nova (Q9-E); 0 perguntas
novas; 2 premissas novas (30 e 31); 1 cenário novo (35) e 3 reescritos (24, 26, 34); 0 linhas
"Resposta do dono" ou "Leitura" tocadas.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial do bloco acima, base `main` em `f6ad283`, código por `git show HEAD:`, nada
rodado (o parser do `gerar_duvidas.py` foi lido sem gravar). As palavras do dono das duas rodadas
(seção 7 da 1b, 1c, 3a e 3b; bloco "Segunda rodada" do PLANO, `:133-153`) foram cruzadas com o
plano inteiro, lido por trechos. O plano 1b estava sendo conferido ao mesmo tempo: durante esta
conferência ele tirou a sua Q14 (o ensaio do 1º dia cortado) e fixou que a data da comissão
EducaManto fica na passagem da venda; o que segue está alinhado com esse estado de lá.

**Infidelidades corrigidas:**

1. **3a-Q4 = A — "ou ligado a orçamento depois do deploy" ficou de fora.** O bloco acima disse "o
   alerta da 3a-Q2 vale para evento criado depois do deploy, e todo evento do 2b é novo"; mas o
   vínculo posterior (Q2 = A) liga a página a evento que já existe (os quatro do Google), com a
   venda digitada à mão — o caso exato da 3a-Q2 ("alerta sobre isso e pede para que seja
   preenchido com atenção o BV e o valor total com BV"). Sem nada, um evento ligado a uma página
   com BV ficaria sem o BV e sem o alerta. Aplicado: seção 4 (Peça 2, "O vínculo posterior";
   contratos, `venda.educamanto.bv_da_pagina`; frontend, cartão), seção 5, cenário 33, seção 9
   (3a), seção 10 e cabeçalho (~98).
2. **1b-Q5 = B — "mesmos valores e datas" contradito.** O item (iii) de "Grupo" dava como certo que
   a comissão do responsável "passa a valer da data do novo 1º dia", e o recado (b) do bloco acima
   pedia à 1b "a decisão (aceitar a regra da 109 ou congelar)" — o dono já disse: mesmas datas.
   Agora a linha passa com o mesmo valor e a mesma data, e a 1b marca a linha para o reprocesso
   não a mudar; o mês da DRE e da Planilha do BV é a 1b-Q13, que não toca o 2b. Seção 4 ("Grupo",
   iii), seção 9 ("1b"), cenário 34.
3. **1b-Q5 = B e 1c-Q3 — o ensaio do antigo 1º dia tratado como decisão aberta** ("regra da 1b",
   "decisão da 1b, não daqui", "a regra que a 1b fechar"). As respostas já a dão: o dia é cancelado
   "como um dia qualquer" e o ensaio do show cancelado é cancelado junto — e a 1b tirou a pergunta
   que tinha aberto. Agora o ensaio e o "precisa ensaio" caem com o dia, com o sino à equipe de
   Ensaio, que marca outro se o musical precisar. Seção 4 ("Precisa ensaio"; "Grupo", iv), Q7,
   seção 9 ("1b-Q1 e 2a", efeito a), cenário 34.
4. **1b-Q5 = B — partes da frase faltando**: "com os mesmos valores e datas" e "com a venda
   diminuindo" onde a resposta é descrita (seção 4, "Grupo"; seção 9, "1b-Q1 e 2a").
5. **1c-Q5 = B — "cada recusa diz o motivo"**: as recusas do cancelado eram só "409". Agora "409,
   com o motivo" (contratos, borda "Evento cancelado", seção 9 "1c", cenário 17); e "Desligar"
   entrou nos botões que somem no cancelado (borda, frontend, cenário 35) — o `PATCH` já o recusava.
6. **1b-Q11 = B — "quem recusou o convite não recebe"** faltava na seção 9 ("1b") e no cenário 34
   (que também passa a dizer que só o elenco do dia cancelado recebe).

**Restos corrigidos:**

- "Se a tela do cancelado ainda aceita trocar o tipo é regra da 1c… o 2b segue a que ela fechar"
  → aponta a **1c-Q7**, aberta (borda "Evento cancelado", cenário 24, seção 9 "1c").
- "Grupo" (ii): "'Criar o próximo dia' resolve o principal no servidor (acima)" — acima a regra é
  "resolve ou recusa com 409, uma só com o 3b"; reescrito sem fechar a escolha técnica.

**Perguntas ajustadas:**

- **Q10** — chamava a 1b-Q12 de irmã, dizia que "o natural é responder as duas do mesmo jeito" e
  que "se a resposta à irmã for outra, vale a mesma aqui". A 1b-Q12 recomenda a B (acertar só para
  mais) e diz que, nas opções que acertam, trocar o vendedor depois do repasse não move comissão
  de uma pessoa para outra — e a troca de tipo é justamente isso. Reescrita: cita a 1b-Q12, diz a
  diferença e por que esta se decide aqui; recomendação C mantida, com "se preferir a régua da
  troca de vendedor, é a A". Título, opções e resposta intactos.
- **Q7** — a frase da segunda rodada passou a dizer o que as respostas já decidem (o ensaio cai
  com o 1º dia cortado) e o que isso pesa entre as opções (na B os outros dias seguem na fila do
  Ensaio). Recomendação intacta.
- **Q9** — conferida: D e E são de negócio, a E segue "quem recusou o convite não recebe" (1b-Q11),
  recomendação A intacta e com motivo. Nada a mudar.
- Nenhuma pergunta nova; numeração Q1–Q10 intacta; as dez "Resposta do dono" em branco e nenhuma
  "Leitura" aqui; o parser do `gerar_duvidas.py` (lido sem gravar) acha 10 dúvidas, com opções Q4
  5, Q5 4, Q9 5, Q10 4.

**Conferido e sem correção:** 1d-Q2 (sem contato); 3a-Q4 quanto ao passado (sem script, premissa
20); 1b-Q7 na Q10 (passado quieto); 1b-Q8, Q9 e Q10 = A na seção 9; 1c-Q2 e 1c-Q4 nas listas do
2b (premissa 31, cenário 35); 3b-Q4 (a pergunta de lá é da proposta da calculadora comum —
premissa 30); 3b-Q1 ("o EducaManto tem desconto e PIX próprios": `pricing_ops.py:28-29,
358-360`); o e-mail que já existe (`send_removal_email`, `app/email_service.py:341`);
`comissoes_ops.py:845-846, 858`; cabeçalho, resumo e seções 9 e 10 batem com o desenho.

**Para quem consolida** (substitui os recados dos blocos acima onde divergem):

- `DUVIDAS.md` — regerar: 2b-Q7 e 2b-Q10 com o texto novo.
- `ENCAVALAMENTO.md` — 2b em **~98** com as recomendadas.
- **Plano 1b** — os recados (a) e (b) do bloco acima já estão resolvidos lá (o ensaio cai; a data
  da comissão fica); no momento desta conferência ainda havia lá o corpo da Q13 citando a data da
  comissão EducaManto e restos da Q14 no desenho (o revisor de lá estava nisso). O (c) segue; o (d)
  está feito aqui.
- **Plano 1c** — a 1c-Q7 conta o cartão do orçamento EducaManto entre os que "continuam editáveis"
  no cancelado; no 2b ele fica sem ações (409) desde 02/10, em qualquer resposta.
- **Plano 3a** — o alerta da 3a-Q2 de lá lê só o orçamento comum; o do orçamento EducaManto é o
  cartão do 2b, pela mesma regra.

**Contagem**: 6 infidelidades corrigidas; 2 restos corrigidos; 2 perguntas ajustadas (Q10 e Q7) e
1 conferida sem mudança (Q9); 0 perguntas novas; 0 respostas inventadas; 0 linhas "Resposta do
dono" ou "Leitura" tocadas; tamanho ~97 → ~98.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. As dez "Resposta do dono" seguem em
branco; nenhuma pergunta nova nem reescrita; cada mudança no corpo está marcada "costura de
06/10".

- **O cartão do orçamento no cancelado não é escolha da 1c-Q7.** O texto dava como motivo só "a
  linha da 1c-Q5"; ficou dito que é, sobretudo, o par da trava que a 1b já põe no orçamento comum
  do cancelado (`set_event_orcamento` → 409: ligar, reaplicar ou desligar orçamento mexe em venda
  e vagas, e o dinheiro do cancelado está congelado) — por isso vale em qualquer resposta da
  1c-Q7. O que daqui segue a 1c-Q7 é a troca de tipo (cenário 24). A 1c corrigiu a pergunta dela
  e a seção 9 (contava este cartão entre os "editáveis"); o recado do bloco acima está atendido.
- **Quem abre a tela do cancelado**: "se abre pela página de Cancelamentos" (borda "Evento
  cancelado"; premissa 31) → também pelo card do período, por link e pelo sino (1c, premissas 28
  e 32).
- **Recados à 1b atendidos lá**: (c) `educamanto_quote_id`/`educamanto_pagina` ficam fora da
  passagem da venda (1b, seção 4, "Fica com o antigo 1º dia"); (d) a 1b-Q12 cita a 2b-Q10 como
  irmã e diz por que esta se decide aqui.
- **Plano 3a**: o alerta do vínculo EducaManto com BV (cartão daqui) ficou citado na seção 9 de
  lá como o par do alerta da 3a-Q2, com o mesmo corte de data.

**Conferido e alinhado, sem mudança**: o ensaio do antigo 1º dia cai com ele (2b, 1b, 2a, 3b e 6b
dizem o mesmo agora — a 1b-Q14 saiu); a comissão do responsável passa com a mesma data e o mês da
DRE/BV é a 1b-Q13 (2b, 1b, 3b, 6b).

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código só leitura (`app/educamanto/quote_ops.py:109-156`,
`app/educamanto/pricing_ops.py:428-435`, `app/financeiro/comissoes_ops.py:841-865`, abertos nesta
base). Nenhuma dúvida daqui foi respondida; as dez "Resposta do dono" seguem em branco e não foram
tocadas. Marcas no corpo: "(13/10)"; texto superado riscado._

**1b-Q12 = B** (a irmã da Q10): a comissão que **sobe** depois do repasse é paga no próximo, a que
desce não desconta; item próprio **1e**, logo depois da 1b. A Q10 teve o "Por que importa"
reescrito (a base mudou: a irmã deixou de estar aberta) — opções e numeração iguais. Ela continua
a se decidir aqui: a 1b-Q12 paga a diferença a quem já recebeu e não move comissão de pessoa; a
troca de tipo muda **quem** recebe. O texto agora diz o que cada régua daria: a da 1b-Q12 ao pé da
letra é a B (paga quem falta, ninguém devolve — a Manto paga duas); a recomendação segue a C, com
o motivo de sempre (aqui é uma comissão inteira, não uma diferença). Seção 9: B ou C aproveitam a
peça do 1e (o lançamento no próximo repasse), C também o desconto da 1b. Cabeçalho e resumo
apontam a reescrita.

**1c-Q7 = A, com os dados de venda editáveis** ("de resto melhor não dar para mexer"): a troca de
tipo no cancelado **trava** — o tipo não é dado de venda (valores e pagamentos). Fixado na seção
4 (borda "Evento cancelado": a recusa é a trava geral da 1c, 409 com o motivo, campo só leitura na
tela; os valores e pagamentos da venda seguem editáveis como em todo cancelado), no cenário 24
(o "com a B" riscado), na premissa 31 e na seção 9 (1c). O cartão do orçamento EducaManto já era
sem ações no cancelado em qualquer resposta (409; par da trava da 1b) — não muda. Se o 2b subir
antes da trava da 1c, a troca passa como hoje, sem efeito em dinheiro (beneficiário congelado
pela 1b; o sync não recria linha de cancelado, `comissoes_ops.py:820-822`).

**3b-Q7** ("o acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é
calculado em cima de tudo isso"): **afeta o EducaManto só pela contratação Manto embutida**, que
reusa `calculate_quote` com nota e fora de SP desligados (`app/educamanto/quote_ops.py:109-156`) —
herda a regra nova da 3b sem arquivo do 2b (premissa 16 e seção 9). O preço do musical e o
"acréscimo do vendedor" (valor em reais, capado, somado antes da nota — `pricing_ops.py:428-435`)
não passam por `calculate_quote` e não mudam. Zero contratações embutidas no espelho. Na Q4,
acrescentado ao "Por que importa" que, na opção E, o BV separado na calculadora EducaManto segue a
mesma regra (sobre o total da página antes da nota) — fato novo para a decisão, sem mudar opções.
Recado do agente da 3b, registrado: a regra da 3b-Q7 e a **3b-Q9** (BV só em %?) valem para a
contratação Manto do EducaManto (mesma função, mesmo editor); nenhum dos 39 orçamentos EducaManto
tem acréscimo nem mais de 4h, então nenhum preço salvo muda (premissa 16).

**1b-Q13 parcial** ("a data importante para a comissão segue sendo a data de venda"): confirma o
(iii) da borda "Grupo" — a linha do responsável passa com a mesma data. Riscado o "aberta" na
seção 4 e na seção 9; o mês da receita na DRE é a confirmação **1b-Q15** (aberta, recomendada A) e não toca o 2b. Fato registrado
para quem consolida: a comissão EducaManto entra no ciclo pela **data do evento**
(`comissoes_ops.py:841-846`, regra da 109), não pela data de venda; a passagem da 1b a mantém, e
nada aqui a muda.

**Conferidas e sem efeito aqui**: 3b-Q2, Q3 e Q8 (PIX à vista e desconto da calculadora comum; o
EducaManto tem os seus); 1c-Q6 (sem "Mostrar cancelados": o 2b não tem esse botão — as listas
dele já só mostram evento vivo); 2a-Q1 a Q6 (o pedido de cancelamento não toca tipo, vagas nem
página; a migration da 2a segue só "encadear").

**Perguntas**: nenhuma nova; **reescrita a Q10** ("Por que importa" e o texto do "Recomendado").
A Q4 ganhou um parágrafo de fato (13/10), sem mudar opções. **Tamanho**: igual (~98 tarefas); a
trava do tipo no cancelado é da 1c.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q10, todas abertas)._

- **Q10 reescrita (recomendação C) — fiel no fundo, com três correções de redação.** A própria
  1b-Q12 diz que "esta não responde aquela" e que a 2b-Q10 se decide aqui; manter a C como
  recomendada, com A e B ditas como as réguas alternativas, não reabre nada. Corrigido: (1) o
  texto punha entre aspas, como se fossem do dono, palavras que ele não disse ("paga o que falta,
  não toma de volta") — ele respondeu "sim", lido como a B recomendada; agora sem aspas;
  (2) o "Recomendado" atribuía ao dono o motivo da escolha na 1b-Q12 ("lá a diferença costuma ser
  pouco valor…") — era o motivo da recomendação de lá; agora diz isso; (3) "Com a Q5 = C a troca
  pela plataforma é recusada" lia como decidida uma pergunta em branco — agora "Se a Q5 (aberta)
  for C".
- **Troca de tipo recusada no cancelado (1c-Q7) — fiel.** O dono separou só "dados de venda…
  alterar valores e inserir pagamentos de multas"; "de resto melhor não dar para mexer". O tipo
  não é valor nem pagamento, e a pergunta que ele respondeu (1c-Q7) citava a troca de tipo da 2b
  entre o que a opção A trava. Sem efeito em dinheiro: a 1b congela o beneficiário no ato.
- **1b-Q13/Q15**: as citações estão certas (a Q13 é a da comissão pela data de venda; o mês da
  receita na DRE é a confirmação Q15). **3b-Q7/Q9** na contratação Manto embutida: a 3b-Q9 diz,
  ela mesma, que o editor serve ao EducaManto — citação fiel.

**Resumo**: 0 decisão tomada sem o dono; 3 redações infiéis na Q10 corrigidas; nenhuma pergunta
nova. Fiel: sim, depois das correções.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; as dez dúvidas seguem abertas, sem mudança de texto, opção ou
recomendação. Mudanças marcadas "costura de 13/10".

- **A 1e não estava na seção 9** (só no parágrafo de abertura, como "a peça"). Entrou o bullet:
  a regra da 1e não age na troca de tipo (é a Q10 daqui); a régua da troca de **vendedor** é a
  mesma nos dois planos — conferido: a Q10 ("trocar o vendedor depois do repasse não move
  comissão de um para outro") e a premissa 8 da 1e (a 1e-Q3 saiu porque a 1b-Q12 já o dizia)
  dizem o mesmo; a **1e-Q1** (EducaManto e o cachê) encosta no custo do elenco que este item
  mexe; e as duas trocas de tipo sem tocar no evento (Google — Q8; responsável apagado nas
  Configurações) caem na Q10.
- **O hotfix da taxa e do vendedor** (1e, seção 9) entrou na seção 9: o vendedor é quem recebe
  quando o evento sai de EducaManto, e a taxa do evento substitui também os 5% do responsável
  (`comissoes_ops.py:669-674`); nenhuma opção da Q5 nem da Q10 muda.
- Conferidos sem mudança: a **1b-Q15** (`:725`, `:1737`, bloco de 13/10) — citada como a 1b a dá;
  a 1b passou a descrever a 2b-Q10 só como troca de **tipo** (dizia "tipo ou vendedor"); a 1c
  (trava da troca de tipo no cancelado) e a 3b (3b-Q7 e Q9 na contratação Manto) batem com este
  plano.

**Fora deste arquivo**: `ENCAVALAMENTO.md` — 1e e hotfix antes do 2b na ordem A.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo (Edit; este bloco acrescentado ao fim). Código aberto só por `git show HEAD:`
(`app/financeiro/comissoes_ops.py:576-596` e `:660-677`, `app/admin/config_ops.py:33-48`); banco
não aberto. Nenhuma dúvida daqui respondida; as dez "Resposta do dono" seguem em branco;
numeração e opções iguais (Q1–Q10). Marcas no corpo: "(13/10, quarta rodada)"._

- **1e-Q1** (nenhuma das três — "Precisamos repensar sobre essa comissão no lucro") — **muda a
  base de cinco textos, não as opções**. A regra dos 5% do lucro do responsável EducaManto vai ser
  repensada numa **conversa própria do dono**, que vira item próprio (não escrito aqui nem na 1e);
  a 1e não cria acerto para ela. O plano citava os 5% do lucro como fato estável; agora os trata
  como a regra **de hoje**, em revisão: "Por que importa" da Q1, Q3, Q4 e Q5 (um parêntese cada),
  premissa 29 (a frase da troca esconde da Comercial o valor porque ele entrega o lucro — se a
  regra nova não olhar o lucro, a premissa se refaz) e seção 9, 1e (c). Até a regra nova, o 2b
  constrói sobre a de hoje, sem mudá-la.
- **Q10 (irmã)** — o "Por que importa" ganhou um parágrafo: a pergunta decide **quem** recebe
  quando o tipo muda depois do repasse e não depende da regra nova; o **quanto** (o que o
  responsável recebe na B e na C, o que se desconta dele na C) segue a regra que valer depois da
  conversa. Opções A–D, recomendação (C) e numeração iguais.
- **1e-Q2 = C com regra nova** (a taxa é a vigente na data de venda) — **conferido no código**:
  a taxa EducaManto (5%) é configuração própria (`site_settings.educamanto_commission_rate`),
  lida na hora do cálculo como a padrão de 2,5%; hoje mudá-la mexe em toda comissão EducaManto não
  paga; a taxa do evento vale para as duas. As palavras do dono ("a comissão configurada")
  alcançam as duas taxas; se a dos 5% entra na regra é da 1e e da conversa da 1e-Q1 —
  registrado na seção 9 (1e, item f), sem pergunta aqui. Para o 2b: a frase da troca de tipo
  (seção 4, "Docs", "Textos que mentem hoje") e a Q10 usam a taxa vigente na data de venda.
- **1b-Q15 = A** (DRE do mês do novo 1º dia) — citada na seção 9 (1b); não toca o 2b.
- **3b-Q9 = B** (o BV em reais continua, reformulado) — a premissa 16 dizia "aberta"; vale também
  na contratação Manto embutida, que reusa `calculate_quote`. Nenhum preço salvo muda.
- **Conferidas, sem efeito aqui**: 1c-Q8 e Q11 (só o Superadmin mexe na venda do cancelado,
  inclusive o vendedor — a **troca de tipo** no cancelado segue recusada pela 1c-Q7, porque tipo
  não está entre os dados de venda que a resposta listou; e o beneficiário EducaManto é o
  responsável, não o vendedor); 1c-Q9 (motivo restrito); 1c-Q10 (Casting exclui os escalados do
  cancelado e avisa pelo WhatsApp — as vagas do musical nascem aqui, mas o que acontece com elas
  no cancelamento é da 1b/1c); 3a-Q7 = B (BV em reais e % no evento — o BV que chega da página
  é o que a calculadora somou); 3b-Q5; 6a-Q9.

**Perguntas**: nenhuma nova (o repensar é conversa do dono, não pergunta do 2b); a Q10 reescrita
só no "Por que importa". **Tamanho**: igual, G. **Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
as dez dúvidas daqui seguem abertas, com a numeração e as opções iguais. Lidos a 1e-Q1, a 1e-Q2,
a premissa 20 e a seção 4 ("O que não muda") do plano 1e. Marcas "(conferência da quarta
rodada)"._

- **1e-Q1 — "em revisão": fiel, sem decisão escondida.** O plano trata os 5% do lucro como a
  regra de hoje (Q1, Q3, Q4, Q5, Q10, premissa 29, seção 9 c) e diz que o 2b constrói sobre ela
  sem mudá-la — o que "repensar" e "a 1e não cria acerto" deixam. Nenhuma opção das dez dúvidas
  foi mexida, nenhum valor decidido pela regra nova; a Q10 separa o **quem** (dela) do **quanto**
  (da conversa). Nada corrigido.
- **1e-Q2 — infidelidade corrigida (decisão escondida e contradição com a 1e).** O plano dizia que
  as palavras do dono ("a comissão configurada no dia 12/10") **alcançam a taxa EducaManto** e,
  duas frases depois de dizer "é da 1e e da conversa", decidia que a troca de tipo calcula a
  comissão "com a taxa daquele tipo vigente na data de venda" — os 5% inclusive. A 1e-Q2 perguntou
  pela taxa do evento e pela padrão de 2,5%, e o plano 1e deixa a taxa EducaManto **como hoje**
  (configuração do dia) até o repensar (premissa 20 de lá): o 2b afirmava o contrário. Corrigidos
  o cabeçalho, "Textos que mentem hoje" (a frase do aviso) e a seção 9 (1e, item f): na troca para
  fora, a taxa do vendedor na data de venda (1e-Q2, fiel); na troca para EducaManto, a taxa que a
  1e fixar. O bloco anterior, item "1e-Q2", fica superado nesse ponto. Não abri pergunta aqui: se
  a data de venda vale também para os 5% é da 1e/da conversa da 1e-Q1, como o próprio plano já dizia.
- **Fiel**: 1b-Q15 = A, 3b-Q9 = B (premissa 16), 1c-Q8/Q11 (a troca de tipo no cancelado segue
  recusada pela 1c-Q7 — tipo não está entre os dados de venda que o dono listou), 1c-Q9, 1c-Q10,
  3a-Q7, 3b-Q5, 6a-Q9.

**Resumo**: 1 infidelidade corrigida (a taxa EducaManto pela data de venda, 3 lugares), 0
decisões viradas pergunta aqui, 0 restos além dela, nenhuma pergunta nova. Fiel depois da
correção: sim.

**Fora deste arquivo** (para quem consolida e para o revisor da 1e): a premissa 20 da 1e — a taxa
EducaManto fica na configuração do dia, sem histórico, até o repensar — mexe em dinheiro (mudar
os 5% continua mudando toda comissão EducaManto a pagar, ao contrário da regra nova da padrão) e
não está nas palavras da 1e-Q1 nem da 1e-Q2; vale conferir lá se vira confirmação curta.

### Costura entre planos — 13/10/2026 (quarta rodada)

Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono" e "Leitura" intactas; as dez dúvidas seguem
abertas, sem mudança de texto, opção ou recomendação. Mudanças marcadas "costura de 13/10,
quarta rodada".

**Corrigido aqui**:
- **A taxa EducaManto — a premissa 20 da 1e virou a 1e-Q6.** O recado do bloco acima foi
  atendido lá: a conferência da 1e riscou a premissa e abriu a **1e-Q6** ("até o repensar, a taxa
  EducaManto também segue a data de venda?", recomendada A). O cabeçalho, "Textos que mentem
  hoje" e a seção 9 (1e, item f) citavam a premissa 20 como fato; passaram a citar a Q6, aberta —
  a frase do aviso da troca para EducaManto usa a taxa da data de venda com a A, a do dia com a B.
- **Seção 9, 1b — a migration da 1b tem três tabelas**, não duas (a do elenco no ato, quarta
  rodada); e a **1b-Q16**, irmã da Q10 daqui do lado do cancelado, citada — as duas recomendam a
  régua da D14; a 1b passou a citar a Q10 do mesmo jeito.

**Conferido sem mudança**: a 1e-Q1 ("em revisão") igual na 1e e no `ENCAVALAMENTO.md` (pendência
do dono, sem item); a 1b-Q15 = A; o hotfix da taxa e do vendedor (a taxa do evento substitui os
5%); a 1c-Q7/Q8/Q11 (a troca de tipo no cancelado segue recusada).

**Fora deste arquivo**: nada além do `ENCAVALAMENTO.md` (a 1e-Q6 entre as dúvidas que mudam
outro item).

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

_Só este arquivo (Edit). Código aberto só por `git show HEAD:` (`app/financeiro/comissoes_ops.py`
`:186-216`, `:570-677`, `:804-876`); banco não aberto. Linhas "Resposta do dono"/"Leitura"
intactas; numeração e opções iguais (Q1–Q10). Marcas no corpo: "(13/10, quinta rodada)"._

- **Q10 = C (lido)** — "Você diz isso por conta do EducaManto? No caso, sim então." Quem passa a
  ter direito recebe; o pago ao outro vira desconto numa comissão futura dele (régua da D14 e da
  1b-Q16). Era a recomendada: o desenho já a descrevia como opção. Mudou: cabeçalho (a regra de
  dinheiro nova), resumo, abertura da seção 7, `**Consequência no plano:**` na Q10, seção 4
  "Comissão" (fixada a C e o **quando**: a linha do responsável entra pelo dia do evento, 1e-Q6;
  a do vendedor pela data de venda), seção 5 (`comissoes_ops.py`), verify cenário 11 (só a C),
  seção 9 (abertura e 1e, item e) e seção 10 (~98 sem mudança). Na Q5 (aberta): o "Por que
  importa" cita a resposta, e a opção C perdeu "teria de ser acertada à mão" (com a Q10 = C o
  sistema acerta; a C só tranca a troca) — recomendação A intacta.
- **1e-Q6 — regra nova** (a comissão do evento EducaManto, do vendedor e do responsável, no dia 5
  do mês seguinte à realização) — **conferido no código**: a do responsável **já é assim** desde a
  109 (`payable_from` = dia do evento, `:842-846`; o repasse lê `coalesce(payable_from, …)`,
  `:186-216`) — nada muda no 2b. A do **vendedor** não existe: o evento EducaManto tem um
  beneficiário só (`_commission_beneficiary`, `:643-653`), e o que a calculadora chama de
  "comissão do vendedor" é o acréscimo da Q4, pago por fora. Não supus: registrado na seção 9 (1e,
  item g) e no "Por que importa" da Q4 como a **1e-Q7** (aberta lá a partir da mesma resposta;
  recomendada B: essa "comissão do vendedor" em reais chega ao evento **por este item** e é paga
  pela data de realização), com o que muda aqui se ela vier "sim" (levar a parte do vendedor ao
  evento na criação pela página — nenhuma opção da Q4 o faz hoje —, a frase da troca, a Q10 por
  parte, o cartão com dois nomes). Nenhuma opção da Q4 mudou. A taxa EducaManto: a resposta não
  fala dela, e a 1e a deixa a do dia até o repensar — os três lugares que diziam "a 1e-Q6 está
  aberta" (cabeçalho, "Textos que mentem hoje", seção 9 item f) passaram a dizê-lo.
- **1b-Q16 = A e 1b-Q17 = A** — a Q10 = C segue a mesma régua da 1b-Q16 (seção 9, 1b); a 1b-Q17
  (taxa ou data de venda corrigida no cancelado) não toca o 2b. **1e-Q4, 1e-Q5, 1c-Q12**: sem
  efeito aqui. **3a-Q8**: reescrita e aberta lá; o BV da Q4 (E/C) segue o mecanismo do 3a, seja
  qual for a resposta — nada a mudar aqui.

**Perguntas**: nenhuma nova aqui (a da comissão do vendedor no EducaManto é a 1e-Q7). **Tamanho**:
igual, G (~98). **Não conferido**: nada rodado.

**Fora deste arquivo** (para quem consolida): (1) a **1e-Q7** recomendada B pressupõe que o 2b
leve ao evento a "comissão do vendedor" da calculadora EducaManto; nenhuma opção da 2b-Q4 o faz
hoje (na E só a parte BV entra) — vale a 1e-Q7 citar a 2b-Q4 como a peça que decide quanto do
acréscimo é BV e quanto é do vendedor, e o `DUVIDAS.md` pô-las lado a lado; (2) na 1b, cenário 42c (corte do 1º dia
de um musical com o dia seguinte noutro mês), a linha do responsável fica na data do dia cortado;
com a 1e-Q6 mandando pela realização, vale conferir lá se fica o dia cortado ou o novo 1º dia
(a 1b-Q15 = A levou a DRE ao mês novo).

### Conferência das respostas de 13/10/2026 (quinta rodada)

Revisor de fidelidade, só este arquivo (Edit). Linhas "Resposta do dono" e "Leitura" intactas;
numeração e opções iguais (Q1–Q10; nove abertas).

- **Q10 = C (lido) — fiel no corpo; a leitura passou a estar marcada.** O dono disse "No caso, sim
  então", e a Leitura diz que a C é a recomendada lida assim; o cabeçalho dava "Q10 = C" seco —
  agora diz "lida". Corpo, seção 5, cenário 11 e seção 9 dizem a C sem resto da A, B ou D.
- **1e-Q6 — nenhuma decisão tomada aqui.** A comissão do vendedor no EducaManto não é criada nem
  suposta: o 2b a registra como a **1e-Q7** (aberta lá), e a Q4 daqui (o acréscimo do vendedor) é
  citada lá como a peça que se combina com ela. O **quando** da troca para EducaManto (a linha do
  responsável espera o show) junta duas respostas do dono sem acrescentar regra: a 2b-Q10 diz que
  quem passa a ter direito recebe, a 1e-Q6 diz quando a comissão EducaManto se paga.
- **Q4 (aberta)** — intacta; o "Por que importa" cita a 1e-Q7 sem decidir nada.

Fiel: **sim**.

### Costura entre planos — 13/10/2026 (quinta rodada)

- **O motivo da troca de tipo pela constante da 1b** (recado da 1b e da 1e): as linhas da troca
  (a de quem passa a ter direito e o desconto do outro) gravam o motivo "Troca de tipo" pela
  constante que a 1b cria em `app/constants.py` e que a coluna `motivo` da 1e lê como
  `troca_de_tipo`; o 2b não cria constante. Seção 4 ("Comissão"), seção 5 (`comissoes_ops.py`),
  cenário 11 (com mutação). Tamanho ±0 (cabe na tarefa da Q10 = C).
- **A troca para EducaManto espera o show (1e-Q6)** — já dito no "Comissão" e no cenário 11;
  repetido no parágrafo novo, com o caso do show que já passou (primeiro repasse aberto). A 1e diz
  o mesmo (parte 5).
- **O corte do 1º dia do musical (item g da seção 9)** — o "é da 1b/1e" virou a **1b-Q18**,
  aberta lá; nada muda aqui.
- **Fora deste arquivo**: nada além do `ENCAVALAMENTO.md` (2b ~98, nove abertas).

### Respostas do dono aplicadas — 13/10/2026 (sexta rodada)

_Só este arquivo (Edit). Código aberto só por `git show HEAD:` em `0f30158` (a `main` andou desde
`f6ad283`; a `head` de migration continua `a7c3e91f4d28`): `app/calendar/routes.py`
(`:72-91`, `:300-345`, `:2042-2072`, `:2268-2300`, `:2748`, `:2782-2948`, `:3322`),
`app/educamanto/pricing_ops.py` (`:170-300`, `:420-433`), `app/educamanto/quote_ops.py`
(`:195-270`), `app/calendar/casting_ops.py` (`:36-202`, `:430-450`), `app/financeiro/comissoes_ops.py`
(`:584-690`, `:776-901`), `app/models.py` (`:310-325`, `:368-380`, `:946-986`, `:1841-1880`),
`app/calendar/event_ops.py` (`:1630-1745`), `app/calendar/sumico_ops.py` (`:79-105`, `:175-205`,
`:434-522`), `app/api/dashboard_service.py` (`:20-40`, `:140-200`, `:305-325`),
`app/api/agenda_read.py` (`:778-812`), `app/api/agenda_write.py` (`:1971-1976`, `:2070-2112`),
`app/talent_portal/portal_ops.py` (`:180-245`), `app/notificacoes/notificacoes_ops.py`
(`:55-80`), `app/__init__.py` (`:40-70`), `app/orcamento/settings.py` (`:62-65`). Banco: espelho
pelo `sql_ro.py` (ensaios por pai, o grupo de 26/06, o transporte do orçamento 39). Linhas
"Resposta do dono"/"Leitura" intactas; Q1–Q10 com a mesma numeração e opções; cada uma ganhou a
linha `**Consequência no plano:**`. Marcas no corpo: "(13/10, sexta rodada)"._

- **Q1 = B** ("Nascem juntos, agrupados automaticamente") — todos os dias de uma vez, satélites do
  1º, venda no 1º. **Ordem técnica decidida**: o 2b **reusa** o endpoint e a função "criar o dia
  do grupo" da noite dos dias da 3b (noite 6 da ordem A, antes do 2b, noite 7) e acrescenta a
  ponta do EducaManto (`educamanto: {pagina, sessoes}` no corpo, equipe e teto do dia pela
  página). A letra da opção ("antecipa para o 2b o mecanismo da D5 — o 2b fica maior e o 3b passa
  a depender dele") foi escrita para a ordem em que o 2b subia antes; ela só vale se o dono mudar
  a ordem (premissa 35). Por quê: não inverte as noites 6 e 7, a 3b dos dias já depende da 1b e
  não ganha dependência nova, e a ponta do EducaManto é do 2b. Mudou: cabeçalho, resumo, seção 4
  ("Vários dias", "Grupo", "Comissão", "Evento cancelado", "Sumiu"), contratos, frontend, cenários
  12, 28, 34, seção 9 (topo e 3b), seção 10, premissa 35. Recado ao 3b e ao mapa no topo da seção 9.
- **Q2 = B** — sem vínculo posterior: saíram o `PATCH …/educamanto`, `simular`, Reaplicar,
  Desligar, a troca de origem, o cartão `EducaMantoOrcamentoCard`, o alerta do BV no vínculo e as
  premissas 10, 24 e 28; a aba Comercial mostra só a linha de leitura do orçamento.
- **Q3 = A com o transporte** — conferido: o teto do show comum soma o "adicional fora SP" por
  pessoa, `km_ida × 2 ÷ afsp_divisor` (`routes.py:2823-2829`, nota "fora-SP" em `:2916`), e o
  orçamento EducaManto cobra a mesma parcela por pessoa (`pricing_ops.py:209`). O teto da vaga é o
  custo do item no cenário do dia + essa parcela (no 39: 350 + 73,33). Seção 2.6, tabela de vagas,
  cenário 1.
- **Q4 = B, e o acréscimo é comissão** (com a **1e-Q7 = B**) — o valor de venda e a nota vêm da
  página; o acréscimo **não** é BV (sai a antiga E inteira: a calculadora não muda). Desenhada a
  linha da comissão do vendedor: coluna `calendar_events.educamanto_comissao_vendedor`, linha
  própria em `commission_payments` com coluna nova `parte` (conferido: hoje é uma linha por
  evento, `_comissao_existente`, `:776-801`), beneficiário = vendedor do evento, `payable_from` =
  dia do evento (1e-Q6), sem `motivo`, fora do acerto da 1e; no cancelado, a função do retido da
  1b; na troca de tipo, a Q10 = C por parte. **Não decidido pelas palavras** → perguntas novas:
  **Q11** (sai da base dos 5% do responsável? R: A, sai) e **Q12** (acompanha a venda? R: B, na
  proporção, como o BV em reais da 3a-Q8).
- **Q5 = B** — só o Superadmin troca de/para EducaManto, em **qualquer** evento (a Leitura não
  restringe a "evento com venda"), com 403 do servidor nos dois caminhos e o campo travado à
  Comercial com o motivo; aviso e confirmação ao Superadmin. Criar evento já EducaManto continua
  da Comercial (D7). Saiu `venda.comissao_beneficiario` e o ramo "Comercial vê só os nomes" da
  premissa 29.
- **Q6 = A como presenças** — conferido: não há tipo de vaga "presença"; é o nome "Técnico de Som
  (Presença)" + apoio, pelo teste único `e_vaga_de_presenca` (`casting_ops.py:39-57`). Desenho: o
  teste passa a reconhecer toda vaga de apoio terminada em "(Presença)"; nascem "Sonoplasta
  (Presença)", "Técnico de Som (Presença)" e "Técnico de Iluminação (Presença)" conforme a página;
  o Casting as preenche (premissa 32). Como o fornecedor dos técnicos recebe pelo evento **não**
  está nas palavras — no SHOW é a vaga paga "Técnico de Som" com o técnico padrão — → **Q13** (R:
  A, a vaga paga como no SHOW, que entra no lucro e baixa os 5%; Gasto Extra não baixaria).
- **Q7 = B + regra nova** — todo EducaManto criado pela plataforma liga "precisa ensaio", cada dia,
  um e-mail por dia em evento futuro; vários ensaios já existem. O ensaio de dois eventos virou a
  **Peça 3**: tabela de ligação `ensaio_eventos`, `parent_event_id` fica como origem (sem backfill),
  leitura única `ensaios_do_evento` (tela do evento, fila do Ensaio, portal 302), dois endpoints no
  gate do ensaio, "Serve também a" na tela do ensaio, e a passagem da origem em `_delete_event`
  (a cascata `ensaios` apagaria o ensaio que serve a outro evento — conferido, `models.py:372`).
  Achado no espelho: o "ensaio para vários eventos" já acontece por cópia (seis ensaios iguais em
  26/06, um por satélite de um grupo corporativo — seção 3, I). Perguntas novas: **Q14**
  (cancelar um dos eventos: R: A, o ensaio continua para o outro), **Q15** (só EducaManto ou
  também SHOW: R: A, só EducaManto) e **Q16** (os dias do mesmo musical compartilham o ensaio
  sozinhos: R: A, sim, pela leitura do grupo).
- **Q8 = C** — histórico, comissão acertada e sino só ao Superadmin (`kind`
  `evento.tipo_mudou_google`), sem e-mail.
- **Q9 = A** — na troca SHOW → EducaManto os ensaios e o "precisa ensaio" ficam; as duas vagas
  automáticas de som saem como hoje; saíram o sino e o e-mail novo das antigas D e E.

**Recados recebidos durante o trabalho** (do coordenador, vindos dos agentes da 1e, 1b e 3b) e
onde entraram: (1) a linha do vendedor e a separação por beneficiário são do 2b (+3 a 5, nos +8 da
Q4) e ficam fora do acerto da 1e — seção 4, "Comissão do vendedor"; (2) no cancelado, a mesma
função do retido da 1b, com o acréscimo como valor cheio, passando ao novo vendedor na troca —
seção 4, "Evento cancelado", e cenário 34 (rodar de novo os cenários 11 e 16c da 1b); (3) a base
dos 5% não está fechada pelas palavras → **Q11**; (4) a peça dos dias fica na 3b e o 2b reusa,
com o porquê — premissa 35 e seção 9.

**Recados para fora** (topo da seção 9): **3b** (a peça fica lá; a ponta `educamanto` no corpo do
endpoint; "Criar este dia" no principal do musical; +~3 tarefas ficam no 2b); **1b** (linha do
vendedor no cancelado pela função do retido; a coluna nova entra na passagem da venda; "todo
ensaio do cancelado" vira "todo ensaio só dele", o compartilhado segue a 2b-Q14; cenários 11 e
16c); **1c** (ligação de ensaio recusa cancelado; nada muda na trava); **1e** (a 1e-Q7 virou
desenho aqui; fora do acerto; 2b-Q11 encosta na 1e-Q1; a 1e-Q7 deixa de citar "a E da 2b-Q4");
**4c** (todo EducaManto pede ensaio — mexe na 4c-Q6 = A e nos números de lá; o link da ficha na
tela do ensaio vira um por evento); **302 e 303** (portal e `_delete_event`; a vaga do fornecedor
com a Q13 = A); **mapa** (2b ~118, migration de cinco colunas e uma tabela, seis abertas Q11–Q16,
depende dos dias da 3b, da 1b e da 1e, a noite 7 fica onde está; a Peça 3 é o corte natural).

**Perguntas novas**: Q11 a Q16 (seis). **Tamanho**: G no teto, **~118** (110 a 126; era ~98).
**Migration**: uma — cinco colunas e uma tabela (era três colunas). **Não conferido**: nada rodado
(verify, tela, ensaio de migration); a lista de prefixos do Revendedor contra `/api/ensaios` foi
lida, não exercida; os números do espelho (seção 3, I) não foram recontados em produção.

### Conferência das respostas de 13/10/2026 (sexta rodada)

_Revisor de fidelidade; só Edit; o plano lido inteiro nas passagens das nove respostas (cabeçalho,
resumo, 2.6, seção 4 — peças 1, 2 e 3, bordas, contratos, papéis, frontend, portal, docs, "O que
NÃO fazer" —, seções 5, 6, 8, 9 e 10). `comissoes_ops.py:599-686` e `models.py` (`SpecialExpense`)
reabertos por `git show HEAD:` em `0f30158`. Linhas "Resposta do dono"/"Leitura" intactas;
numeração das abertas intacta (a nova é a Q17)._

- **(a) Q1 = B, "nascem juntos"** — **fiel**. Para a comercial a experiência é a da opção: ela
  informa a data de cada dia no Novo evento aberto pela página e **salva uma vez**; todos nascem
  agrupados, venda no 1º, equipe em todos. Que por baixo o 1º vá pelo `POST /api/events` e os
  outros pelo endpoint dos dias, um por chamada na fase 2, é técnica — o "dia que falha fica na
  lista com tentar de novo" é a borda de erro do Google, não um passo a mais no caso normal. A
  peça comum ficar na 3b (noite 6) e a 2b reusar (noite 7) é a ordem A do mapa, que não muda nada
  para o dono; a letra "o 3b passa a depender dele" só valeria invertendo as noites — registrado
  como premissa 35, e o mapa a mantém.
- **(b) Q6 × Q13 — contradição, corrigida.** A Q13 recomendava "uma vaga paga 'Técnico de Som' já
  com ele, como no SHOW". É a parte da opção **B** da Q6 (o técnico padrão do SHOW) que o dono **não**
  escolheu, e a Leitura dele diz que o cachê dos técnicos é pago ao fornecedor "fora das vagas"
  ("como se fosse uma empresa terceirizada que nós pagamos"). **Q13 reescrita**: recomendada **A —
  Gasto Extra do evento para o fornecedor** (desembolso "fornecedor", com PIX, aprovação do
  Superadmin, Planilha), com os 5% do responsável **como hoje** (o Gasto Extra não entra na base,
  `comissoes_ops.py:677-678`); **B** — o mesmo, e o Gasto Extra do evento sai da base dos 5% (muda a
  regra antes do repensar); **C** — a vaga paga como no SHOW, com a nota de que é a parte não
  escolhida da Q6; **D** — fora do evento. Desenho ajustado à A: sem vaga paga na tabela de vagas
  (seção 4), a 303 não muda (só com a C), a troca EDUCAMANTO → SHOW cria a vaga paga pela regra do
  SHOW, frontend com a linha do Gasto Extra no relatório, seção 5 (`sumico_ops.py` só com a C;
  `_event_commission` só com a B), cenários 1 e 6, seção 9 (303 e recado), seção 10 (−2, e as
  variantes refeitas). A Consequência da Q6 ganhou a nota.
- **(c) Peça 3 e Q14–Q16** — de negócio, bem formadas, com Recomendado e opções, sem resposta
  inventada; o desenho segue as recomendadas, sempre marcado. Fiel. A passagem da origem do ensaio
  na **exclusão** (não no cancelamento) é técnica: sem ela a cascata apagaria do banco o ensaio de
  outro evento — não muda quem recebe, quem vê nem dinheiro.
- **(d) Q5 = B à letra** — só o Superadmin troca de/para EducaManto, em **qualquer** evento: a
  resposta ("a troca, para EducaManto ou de EducaManto, só deve ser feita por um admin") não tem o
  "em evento que já tem venda" da letra da opção; "admin" = Superadmin (não há papel ADMIN no
  sistema, `docs/00` §4); "ter essas perguntas" = o aviso e a confirmação. Criar já EducaManto
  continua da Comercial (D7) — não é troca. Fiel.
- **Decisões tomadas sem pergunta → viraram pergunta**: (1) a premissa 32 ("o dono não disse quem
  preenche as presenças") é **quem é cobrado** — virou a **Q17** (recomendada A, o Casting, o
  desenho; B, a equipe de Ensaio, como no SHOW, +1 a 2). (2) A comissão do vendedor "fora do acerto
  da 1e" (premissa 27 de lá, que este plano repetia em quatro lugares) é dinheiro do vendedor e não
  se sustentava com a Q12 = B recomendada — virou a **1e-Q9** (recomendada B: a subida depois de
  paga vai ao próximo repasse; +1 a 2 **aqui**); a opção B da Q12 perdeu "depois de paga, fica como
  foi paga", que era essa mesma decisão.
- **Restos corrigidos**: a frase da seção 9 "na EducaManto a troca de vendedor do cancelado não move
  comissão (é do responsável)" — com a linha do vendedor, move (1b-Q16); riscada com a nota.
- **Q2, Q3, Q4, Q7, Q8, Q9** — conferidas à letra, sem resto da opção não escolhida. Fiel.
- **Tamanho**: ~118 (Q13 −2, Q17 0, 1e-Q9 +1 a 2 → ~117–118). **Abertas**: Q11 a Q17 (sete).
  **Fiel**: sim, depois das correções.

### Costura entre planos — 13/10/2026 (sexta rodada)

_Os recados do topo da seção 9 conferidos nos planos de destino; corrigido lá por Edit, e aqui o
que voltou._

- **3b**: a ordem (a 3b constrói na noite 6, a 2b reusa na 7) está no cabeçalho, na seção 9 e na
  seção 10 de lá (~106); a ponta `educamanto` no corpo do endpoint dos dias foi registrada na 4.2
  de lá, com o ensaio do dia do musical e as tarefas na 2b; "Criar este dia"/"Dias deste orçamento"
  no principal do musical, na seção 9 de lá.
- **1b**: `educamanto_comissao_vendedor` entra na constante da passagem da venda (é da venda; as
  outras duas colunas são do dia); "todo ensaio vivo do cancelado" vira "todo ensaio que serve só
  a ele" a partir da 2b, o compartilhado pela 2b-Q14 — seção 4 e seção 9 de lá; a troca da chamada
  é tarefa daqui (cenários 11, 16c e 44 de lá de novo).
- **1c**: a ligação de ensaio recusa cancelado (409 com o motivo) e a busca não o oferece; o
  endpoint dos dias recusa principal cancelado — bullet 2b da seção 9 de lá.
- **1e**: a 1e-Q7 deixa de valer "a E da 2b-Q4" por nota (o texto do dono não se reescreve); a
  2b-Q11 passou a ser citada no bullet do repensar; o "fora do acerto" virou a **1e-Q9**, e este
  plano cita a 1e-Q9 em vez de "fora do acerto" (seção 4, "Comissão do vendedor"; seção 9, 1e;
  cenário 33; Consequência da Q4).
- **4c**: a 4c-Q6 (aberta) ganhou o fato novo — todo EducaManto pede ensaio — e a recomendação B
  com o motivo reescrito; o link da ficha na tela do ensaio vira um por evento servido (4.5 de lá).
- **302 / 303** (em produção, sem plano): os recados ficam para a spec desta feature — o portal
  lê o ensaio por pai ou ligação (302); `_delete_event` passa a origem do ensaio compartilhado
  (303); o desconto da vaga do fornecedor na 303 **só com a Q13 = C** (corrigido no recado).
- **Contradição de negócio entre planos**: a 2b-Q12 (B) × a premissa 27 da 1e — resolvida pela
  pergunta 1e-Q9 (no plano dono do acerto).

### Respostas do dono aplicadas — 13/10/2026 (sétima rodada)

_Só este arquivo (Edit, seção por seção). Código aberto só por `git show HEAD:` em `0f30158`:
`app/calendar/routes.py` (`:65-95`, `:2036-2075`, `:2970-3010`, `:3484-3580`, `:3700-3795`),
`app/calendar/casting_ops.py` (`:30-205`), `app/financeiro/comissoes_ops.py` (`:595-690`),
`app/calendar/sumico_ops.py` (`:175-205`), `app/api/dashboard_service.py` (`:20-40`, `:140-235`),
`app/calendar/event_ops.py` (`:418-540`, `:1555-1735`), `app/api/agenda_write.py` (`:1965-2115`),
`app/educamanto/pricing_ops.py` (`:165-300`), `app/orcamento/settings.py` (`:74-82`, `:215-245`),
`frontend/…/EnsaioSection.tsx` (`:185-195`). Banco: espelho pelo `sql_ro.py` (a vaga "Técnico de
Som" em eventos vivos, os grupos de vários dias por tipo, o caso de som e luz e o fora de SP dos
orçamentos 37 e 39, a configuração `educamanto_som_luz`). Linhas "Resposta do dono"/"Leitura"
intactas; Q11–Q17 ganharam a linha `**Consequência no plano:**`; as Consequências da Q6, da Q9 e a
nota da opção B da Q12 ganharam a nota da sétima rodada. Marcas no corpo: "(13/10, sétima
rodada)"._

- **Q13 = C (lida)** — "o pagamento vai para o [fornecedor dos técnicos], que é como se fosse uma
  pessoa escalada. Como já funciona nos shows… Gastos extras não devem diminuir o lucro para a
  conta dos 5%". **Conferido o SHOW** (seção 2.7, nova): vaga de apoio "Técnico de Som"
  (`routes.py:76`), uma por evento; sem orçamento nasce já com o talento padrão, sem teto e sem
  convite (`_ensure_sound_technician`, `:2042-2072`); com orçamento nasce com o teto da tabela do
  técnico e vazia (`:2981-3009`, `:3484-3534`); o Casting lança o cachê até o teto
  (`casting_ops.py:114-127`); entra em `_event_cost` (`comissoes_ops.py:599-612`) e baixa os 5%
  (`:669-678`); Gasto Extra não entra; a 303 só desconta a vaga em SHOW (`sumico_ops.py:188-195`).
  Espelho (seção 3, J): 77 vagas, 69 com o talento padrão, 51 com cachê (R$ 750 a R$ 1.800).
  **Desenho igual**: uma vaga paga "Técnico de Som" por dia, já com o fornecedor, sem convite, ao
  lado das presenças sem valor (premissas 36 a 38); teto pela **Q18** (nova); a 303 desconta a vaga
  no EducaManto; EDUCAMANTO → SHOW não duplica. **Desfeita em todo o plano** a leitura "Gasto Extra
  / fora das vagas": cabeçalho, resumo, seção 4 (tabela de vagas, presença, "Nome que colide",
  "SHOW ⇄ EducaManto", bordas da 303, "O que NÃO fazer"), frontend (cartão), seção 5 (`sumico_ops`;
  sai o ramo do Gasto Extra em `_event_commission`), cenários 1, 2, 6, 20 e 42, seção 9 (303), seção
  10, Consequência da Q6. Abertas pelas palavras: **Q18** (o teto) e **Q20** (as vagas de som na
  correção SHOW → EducaManto, agora que o musical tem a vaga paga — a nota da opção A da Q9 passou a
  alcançá-la).
- **Q15 = B** — o ensaio compartilhado vale entre quaisquer eventos. Conferido: marcar e vincular
  ensaio só recusam ENSAIO (`agenda_write.py:1995-1996`, `:2090-2093`) — "pedem ensaio" lido como
  todo evento que hoje pode ter ensaio (premissa 40), o que faz caber o caso de 26/06. Consequências
  tratadas: a ligação perde a recusa por tipo; **a saída de SHOW da 239** passa a apagar só o ensaio
  que serve só ao evento e a desligar o compartilhado (passando a origem); **o cancelamento** (1b)
  idem; o portal (302) e a fila do Ensaio valem para o SHOW; o sync não muda (não toca pai nem
  ligação); passar a origem reescreve o título do ensaio na Agenda (premissa 41, escrita nova
  coberta pelo dublê). **Quem constrói o quê** (seção 4, Peça 3): a 1b (noite 2) cancela todo ensaio
  do cancelado — exato até a tabela existir; a 1c (noite 3) dá as recusas e a busca filtrada, que o
  2b reusa sem mudar; o 2b (noite 7) cria a ligação e **ajusta** na 1b a chamada
  (`ensaios_so_deste`) e o sino, na 239 a saída de SHOW, na 302 o portal, na 303 `_delete_event`.
  **Recomendação de ordem** (não decidida): a Peça 3 fica no 2b; mover para antes não conserta nada
  e pesaria a 1b; se o dono quiser o caso corporativo antes, ela vira item próprio logo depois da
  1c (noite 3½), levando o ajuste da 1b. A ordem A não muda. O SHOW de vários dias não está na
  resposta → **Q19** (nova).
- **Q14 = A** — era o desenho; o sino da 1b passa a sair também quando o ensaio só perde o evento
  (+1). Cenário 39 reescrito (inclui cancelar a origem e o último).
- **Q16 = A** — era o desenho; a leitura do grupo fica no grupo do musical (principal EducaManto).
  O SHOW de vários dias (3b, noite 6) virou a **Q19**, pergunta e não premissa.
- **Q11 = A**, **Q12 = B** — eram o desenho; a base dos 5% desconta a comissão do vendedor **como
  ela está no evento** (alinhado à premissa 29 da 1e); a linha a pagar acompanha a venda pela
  função `bv_que_acompanha` da 3a, com o valor da página congelado como denominador (premissa 39).
- **1e-Q9 = A** (contra a recomendada B) — depois de paga, a comissão do vendedor não muda mais:
  **saiu deste item o ramo da linha `vendedor_edu` no acerto da 1e** (−1 a 2); cenário 33 reescrito
  (nenhuma linha depois de paga); seção 4 e seção 9 (1e).
- **Q17 = A** — era o desenho; a premissa 32 virou regra.

**Perguntas novas** (seção 7, marcadas "nasceu da resposta de 13/10, sétima rodada"): **Q18** — o
teto da vaga paga do fornecedor (R: A, o valor de som e iluminação do caso por dia + o transporte
de cada técnico fora de SP); **Q19** — no SHOW de vários dias o ensaio de um dia vale para todos os
dias do grupo? (R: B, não; a equipe liga); **Q20** — na correção SHOW → EducaManto, as duas vagas de
som ficam? (R: A, ficam). Nenhuma decisão de dinheiro ficou como premissa: as premissas 36 a 41
são de forma (uma vaga por dia, nome e talento do SHOW, denominador da proporção, que eventos
podem ter ensaio, título do ensaio).

**Recados para fora** (topo da seção 9, "Recados da sétima rodada"): **1b** (Q14 = A para todo
tipo; o sino também quando o ensaio continua; o título na passagem da origem; cenários 11, 16c e 44
de novo); **3b** (a 2b-Q19 — com a B nada muda lá; com a A muda o cenário do dia SHOW cancelado);
**1c** (nada); **1e** (o ramo saiu daqui); **4c** (o link por evento servido também entre shows);
**302/303/239** (portal, desconto da vaga no EducaManto, saída de SHOW só desliga o compartilhado);
**6b** (nada); **mapa** (2b ~125, Q11–Q17 respondidas, Q18–Q20 abertas, a linha "fornecedor fora
das vagas" vira "vaga paga como no SHOW", Peça 3 ~23 e para todo evento).

**Tamanho**: G no teto, **~125** (118 a 133; era ~118). **Migration**: igual — cinco colunas e uma
tabela (a vaga paga é um `event_roles` comum). **Não conferido**: nada rodado (verify, tela,
ensaio de migration); a forma exata da busca de "Serve também a" depende do filtro que a 1c ainda
vai escrever; os números da seção 3, J, não foram recontados em produção; quem é a pessoa do
fornecedor dos técnicos no musical não foi conferido (o plano supõe o talento padrão do SHOW,
premissa 37, e o Casting troca se for outro).

### Conferência das respostas de 13/10/2026 (sétima rodada)

_Revisor de fidelidade; diff contra a cópia de antes da rodada e leitura das passagens que citam
as Q11 a Q20, a 1e-Q9, o fornecedor dos técnicos e o ensaio compartilhado (cabeçalho, resumo,
seções 1, 2.7, 3 J, 4 — vagas, "Nome que colide", "SHOW ⇄ EducaManto", comissão, Peça 3, 303,
frontend, portal, docs, "O que NÃO fazer" —, 5, 6, 7, 8 premissas 12 e 32 a 41, 9 e 10). Linhas
"Resposta do dono"/"Leitura" intactas; nenhuma pergunta aberta com resposta inventada._

- **Q13 = C (lida) à letra**: vaga paga "Técnico de Som" já com o fornecedor (o talento padrão do
  SHOW, que a seção 2.6 já identificava como "quem recebe — o fornecedor"), uma por dia, ao lado
  das presenças sem valor; o cachê entra em `_event_cost` e baixa os 5%; Gasto Extra fora da base.
  A leitura "fora das vagas / Gasto Extra" não ficou de pé em lugar nenhum fora dos riscados e das
  linhas de histórico da seção 11 (varridos "Gasto Extra", "fora das vagas", "Q13 = A"). Fiel.
- **Q11, Q12, Q14, Q16, Q17**: eram o desenho; aplicadas sem amaciar. **Q15 = B**: a ligação perde
  a recusa por tipo, a saída de SHOW da 239 só desliga o compartilhado, e o caso de 26/06 cabe.
  **1e-Q9 = A**: o ramo `vendedor_edu` no acerto saiu (seção 4, 9, 10, cenário 33). Fiel.
- **Dois restos corrigidos nesta revisão.** (1) Seção 9, bullet "1b-Q1 e 2a": o texto da sexta
  rodada dizia "O resto vale" sobre um trecho que descreve o musical "sem o ensaio e fora da fila"
  depois do corte do 1º dia — contra a Q14 = A e a Q16 = A. Ganhou a nota: a partir desta entrega
  o ensaio do musical continua para os dias vivos (origem e título no novo principal) e só cai com
  o último; o trecho descreve a 1b até a noite 7. (2) Seção 9, bullet 1e: "se entra no acerto da
  1e é a 1e-Q9" sem a resposta — ganhou "saiu A".
- **Premissas 36 a 41 — conferidas se escondem decisão de dinheiro ou de regra.** 36 (uma vaga paga
  por dia, não por técnico): é "como já funciona nos shows" (uma por show) e o orçamento não tem
  custo por técnico; quanto se paga é o teto (Q18, pergunta). 37 (nome e talento do SHOW, sem
  convite): o que o dono disse; o Casting troca o talento se for outro. 38 (a vaga paga fora das
  tarefas de vaga aberta, à Planilha como toda vaga): consequência de "pessoa escalada". 39 (o
  denominador da proporção = o valor da página congelado, com ou sem nota conforme o evento): é o
  "mesma proporção" da Q12, com o exemplo da própria pergunta (R$ 1.500 × 42.465 ÷ 44.700);
  "corrigir a coluna à mão vale como novo valor cheio" é a mesma régua do BV em reais da 3a. 40
  ("eventos que pedem ensaio" = todo evento que hoje pode ter ensaio): não amplia quem pode — marcar
  ensaio já aceita qualquer evento não ENSAIO — e é o que faz caber o caso de 26/06 que a pergunta
  citava. 41 (o título do ensaio acompanha a origem): forma. Nenhuma vira pergunta.
- **Perguntas novas** — **Q18** (teto da vaga paga: dinheiro, as palavras não fecham), **Q19** (o SHOW
  de vários dias: a Q16 é sobre o musical — pergunta, não premissa, como pedido), **Q20** (as vagas
  de som na correção SHOW → EducaManto: a letra da Q9-A diz "saem", a nota dela dizia "ficam" se o
  musical tivesse essas vagas — não se aplica sem perguntar): de negócio, com Recomendado e opções,
  números novos, marcadas "sétima rodada". Nenhuma sai.
- **Cabeçalho, seções 9 e 10 e resumo**: batem (~125, 118 a 133; três abertas; migration igual;
  Peça 3 ~23; ordem A mantida, com a recomendação de não mover a Peça 3 dita como recomendação).
- **Quem constrói o quê** (1b cancela todo ensaio do cancelado, exato até a noite 7; 1c recusa e
  filtra; 2b troca a chamada, a origem e o sino) — conferido contra a 1b (seção 4, "Ensaio do show
  cancelado e aviso") e a 1c (Q3 = C, "trabalho da 1b"): igual nos três; a costura levou o mesmo
  texto à 1b e à 1c.
- **Fiel**: sim, com os dois restos corrigidos.

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada. Os recados do topo da seção 9 foram levados aos outros planos._

- **1b** — seção 4 ("Ensaio do show cancelado e aviso": Q14 = A e Q15 = B para todo tipo, o sino
  quando o ensaio continua, a origem e o título; o corte só do 1º dia "até a noite 7", com o
  musical pela Q16 = A e o SHOW pela Q19), seção 9 (bullet 2b, item b, com o "quem constrói o quê")
  e seção 11. **1c** — seção 4 (Q3), seção 9 (bullet 2b) e seção 11: o 1c fica como está, a 2b
  ajusta a 1b. **3b** — premissa 24, abertura da seção 7, seção 9 e cenário 44 citam a **2b-Q19**,
  que mora aqui. **4c** — 4.5 (o link por evento servido também entre shows; encosta na 4c-Q6) e
  seção 11. **3a** — seção 9 (bullet 2b: a 2b reusa `bv_que_acompanha`) e seção 11. **2a** — seção
  11 (a régua de `preso_ao_evento` passa a descontar a vaga do fornecedor no EducaManto; o diálogo e
  o sino acompanham). **6b**, **4a**, **4b**, **5a**, **6a**, **1d**: nada.
- **302 / 303 / 239** (em produção) — registradas no `ENCAVALAMENTO.md` (atualização "depois da
  sétima rodada"): o que a noite 7 muda em cada uma e os verifies que rodam de novo.
- **Tamanho**: ~125, igual ao da aplicação. **Ordem A**: não muda.

### Respostas do dono aplicadas — 13/10/2026 (oitava rodada)

_Só este arquivo, por trecho (Edit e substituições exatas, conferidas uma a uma). Código aberto só
por `git show HEAD:` em `0f30158`: `app/educamanto/musical_ops.py` (`:1-80`),
`app/api/dashboard_service.py` (`:140-235`), `app/talent_portal/portal_ops.py` (`:180-245`),
`app/api/agenda_write.py` (as rotas de ensaio, `:1971-2115`), `frontend/…/lib/eventDetail.ts`
(`:105-125`). Banco: espelho pelo `sql_ro.py` (os grupos vivos, as datas de cada grupo e os
ensaios ligados a cada um). Linhas "Resposta do dono"/"Leitura" intactas; Q18, Q19 e Q20 ganharam
a linha `**Consequência no plano:**`; a Consequência da Q9 e a da Q16 ganharam a nota da oitava
rodada. Marcas no corpo: "(oitava rodada)" / "(13/10, oitava rodada)"._

- **Q18 = A** ("isso mesmo") — era o desenho: o teto da vaga paga do fornecedor é o som e
  iluminação do caso da página, por dia, mais o transporte de cada técnico fora de SP. Saíram as
  variantes B e C (seção 4, tabela de vagas e "O teto da vaga paga"; seção 10). Cenários 1, 2 e 6
  sem mudança de número.
- **Q20 = A** ("Fica, mas se precisa excluo manualmente") — era o desenho: na correção SHOW →
  EducaManto a vaga paga "Técnico de Som" e a "Técnico de Som (Presença)" ficam, com quem está nelas
  e o cachê; nada é apagado sozinho, e a que não servir se exclui à mão, pelo apagar vaga de hoje.
  Saíram as variantes (seção 4, "Nome que colide" e "SHOW ⇄ EducaManto"; frontend, o diálogo diz
  que ficam e que a exclusão é à mão; `docs/04`; cenário 26 com mutação; seção 9, 239).
- **Q19, regra nova** ("Depende. Se tem apenas um ensaio para os 5 dias, significa que é apenas 1.
  Agora se vários forem marcados e associados, significa que são diferentes ensaios.") — lida,
  como diz a Leitura, para o SHOW de vários dias **e** para o musical. **Conferido** (seção 2.8,
  nova): todo musical tem no mínimo dois ensaios (`musical_ops.py:13, 67-71`) — "vários" é o caso
  normal do musical; o sistema só guarda o evento em que o ensaio foi marcado (o formulário não tem
  "para quais dias"); a fila e o portal leem pelo pai, o portal só ensaio futuro. **Espelho**
  (seção 3, K, nova): 7 grupos vivos; os de vários dias (4) não têm ensaio; o único com ensaio é o
  corporativo de 27/06, palcos no **mesmo dia**, oito ensaios cada um no seu palco. **Desenho**
  (seção 4, Peça 3, "Vale para", novo): a leitura do grupo deixou de ser "só o grupo do musical" e
  "todo ensaio vale para todos os dias" — vale para todo grupo de **vários dias** (premissa 42: o
  de palcos no mesmo dia segue a regra de hoje), com a partição "um só → todos; 'todos os dias' →
  os dias que nenhum 'só estes dias' pegou; 'só estes dias' → os escolhidos"; dia sem nenhum ensaio
  que valha para ele volta à fila e não mostra ensaio no portal (consequência direta, não
  pergunta); o ensaio de fora ligado a um dia soma, não tira. **Cancelar um dia do grupo** (Peça 3 e
  seção 4, "Grupo", iv): o único e os de "todos os dias" continuam para os que ficam (origem e
  título ao dia vivo mais cedo); o de "só estes dias" perde o dia e cai quando era o último (Q14 =
  A); todos os dias cancelados derrubam todos; a regra mora em `ensaios_so_deste`. **Onde mora**
  (premissa 43): linhas em `ensaio_eventos`, uma por dia escolhido, inclusive o de origem — sem
  coluna nova; na subida, um passo de dados grava "só o dia em que foi marcado" para os ensaios de
  grupo de vários dias que já têm mais de um, para nada mudar no que o artista vê. **Contratos**: o
  `POST /api/events/<id>/ensaios` aceita `vale_para`; `PUT /api/ensaios/<id>/dias` novo, com
  `simular`; `vale_para` e `dias_do_grupo` na tela do ensaio. Papéis, frontend (tela do ensaio e
  marcar ensaio), portal (o cartão de cada dia, mobile), docs, "O que NÃO fazer" (não adivinhar a
  que dias um ensaio vale), seção 5, cenários 34 (b) e 40 reescritos, 44 a 46 novos, seção 9
  (recados da oitava rodada: 3b, 1b, 302, 4c, mapa; "1b-Q1 e 2a"; 239), seção 10 (+4, e a
  migration com o passo de dados).

**Pergunta nova** (seção 7, marcada "nasceu da resposta de 13/10, oitava rodada"): **Q21** — no
grupo de vários dias, marcar um ensaio num dia já o associa àquele dia, ou ele vale para todos os
dias até a equipe escolher "só estes dias"? (R: **C** — a tela pergunta "Vale para" ao marcar o
segundo ensaio do grupo; o primeiro vale para todos sem pergunta). Ela junta as três situações que
as palavras não fecham e que mudam o que o artista vê e o que a fila cobra: o primeiro ensaio quando
se marca um segundo (A: continua para os dias que o segundo não pegou, se alguém escolher; B: passa
a valer só para o dia em que foi marcado; C: a equipe diz na hora), os dois ensaios mínimos do
musical (A e C: valem para todos; B: só o 1º dia) e o reforço para todos × o ensaio de um dia só.
O "dia sem nenhum ensaio associado quando há vários" não virou pergunta: em toda opção ele fica na
fila "precisa ensaio" e sem ensaio no portal — é o "cada um os seus" do dono.

**Premissas novas**: **42** (alcance: grupo cujos eventos vivos caem em mais de uma data; palcos no
mesmo dia como hoje) e **43** (onde mora o "só estes dias" e o passo de subida). Nenhuma é de
dinheiro; a 42 mantém o que existe para o grupo de palcos — se o dono quiser a regra lá também,
troca-se a condição.

**Restos de rodadas anteriores corrigidos nesta passada**: a 1b-Q18 citada como "aberta,
recomendada A" em dois lugares (seção 4, "Grupo", iii, e seção 9, 1e) — saiu A na sexta rodada; os
recados da sétima rodada (seção 9) marcados como histórico das Q18–Q20; e, no cabeçalho e no
resumo, o "no musical o ensaio de um dia vale para todos os dias" da sétima rodada ganhou "quando é
o único do grupo" (Q19).

**Tamanho**: G no teto, **~129** (122 a 137; era ~125): Q19 +4, Q21 = C +1, a tarefa da Q16 no
grupo do musical absorvida −1; Q18 e Q20 0. Variantes da Q21: A −1, B −2. Peça 3 ~27.
**Migration**: igual (cinco colunas e uma tabela) com um passo de dados. **Não conferido**: nada
rodado (verify, tela, ensaio de migration); os números da seção 3, K, não foram recontados em
produção (os grupos de SHOW da noite 6 com mais de um ensaio só existem depois dela); a data do
grupo em fuso de São Paulo (premissa 42) segue a regra de `start_at` como horário de parede, sem
abrir o código da 3b dos dias, que ainda não existe.

### Conferência de fidelidade — 13/10/2026 (oitava rodada)

_Auto-revisão do mesmo agente, depois de aplicar: varridos no plano inteiro "Q18", "Q19", "Q20",
"Q16", "recomendad", "aberta", "saem como hoje", "a equipe liga", "lê o grupo", "só no grupo do
musical", "principal EducaManto", "1b-Q18"; relidos cabeçalho, resumo, seção 1, 2.8, 3 K, 4
(vagas, teto, "Nome que colide", "Precisa ensaio", Peça 3 inteira, "SHOW ⇄ EducaManto", "Grupo",
contratos, papéis, frontend, portal, docs, "O que NÃO fazer"), 5, 6 (26, 34, 40, 44 a 46), 7, 8 (34,
36 a 43), 9 e 10._

- **Restos de opção não escolhida** — "Q19 = B recomendada / a equipe liga" (Peça 3, "Uma fonte",
  "Quem constrói o quê", cenário 40, seção 10 da sétima) riscado ou marcado como histórico; "a
  equipe liga à mão" não ficou como regra única em lugar nenhum fora do "Serve também a" (que é
  para evento de fora do grupo) e da variante B da Q21. "As duas vagas automáticas de som saem como
  hoje" na troca SHOW → EducaManto: riscado em todos os lugares (seção 4 duas vezes, seção 9, 239,
  Consequência da Q9), com a Q20 = A. "Com a Q18 = B / C" e "Q20 = A, recomendada": riscados ou
  trocados por "respondida".
- **Decisão de negócio tomada como premissa** — conferidas a 42 e a 43. A 42 não decide regra nova
  para ninguém: mantém o grupo de palcos no mesmo dia como hoje e aplica a regra do dono onde ele
  falou ("os 5 dias"). A 43 é forma (onde gravar) e um passo de subida que só preserva o que cada
  dia mostra. O que mudava o que o artista vê e a fila cobra — marcar já associa? — virou a Q21. O
  "dia sem ensaio volta à fila" e "o ensaio de 'só estes dias' cai com o último dia escolhido" são
  consequências diretas das palavras do dono e da Q14 = A. "Na troca do 'Vale para' nada cai
  sozinho" foi escrito como desenho de tela (a prévia avisa e a equipe decide), não como regra
  nova: nenhum ensaio é cancelado sem alguém mandar.
- **Fiel**: sim. A Q16 = A continua valendo no caso dela (um ensaio só); a Q19 entrou com as
  palavras do dono no cabeçalho, na seção 1 e na Peça 3; a Q21 pergunta só o que as palavras não
  fecham, com Recomendado e três opções.

### Costura da oitava rodada — 13/10/2026

_Os recados do topo da seção 9 ("Recados da oitava rodada") foram levados aos outros planos._

- **3b** — premissa 24, abertura da seção 7, seção 9 (bullet do ensaio de cada dia SHOW) e cenário
  44 deixam de citar a 2b-Q19 como aberta (recomendada B): a regra do dono vale para o grupo de
  SHOW a partir da noite 7, o código da 3b não muda, e a 2b-Q21 é citada como aberta na 2b. Bloco
  "Costura da oitava rodada" na seção 11.
- **1b** — seção 4 ("Ensaio do show cancelado e aviso", a nota "até a noite 7") e seção 9 (bullet
  2b, item b): cancelar só alguns dias de um grupo de vários dias — musical e SHOW — segue, a
  partir da 2b, "Cancelar um dia do grupo"; até a noite 7 o que a 1b constrói é exato. Bloco
  "Costura da oitava rodada" na seção 11.
- **`ENCAVALAMENTO.md`** — bloco "13/10/2026 — depois da oitava rodada" em "Atualizações"; linha do
  2b na seção 1 (o que você ganha, tamanho, migration, dúvidas, dependências), Variante A (noite 7)
  e seção 7 (1 aberta, a Q21). **122 dúvidas, 81 respondidas, 41 abertas**; ~1.094 tarefas.
- **1c, 1e, 2a, 3a, 4c** — sem costura: nada do que dizem muda (o link da ficha da 4c, um por evento
  servido, já estava registrado). `DUVIDAS.md` e `README.md` não foram regerados (fora deste papel).

### Respostas do dono aplicadas — 14/10/2026 (nona rodada)

**Respondida**: **Q21 = C** — "C" (a recomendada). O primeiro ensaio do grupo de vários dias vale
para todos os dias sem pergunta; ao marcar outro num grupo que já tem ensaio, a tela pergunta "Vale
para: todos os dias do grupo / só estes dias" e mostra o que muda; sem escolher, não salva; a
escolha se muda depois, na tela do ensaio.

**Conferência do desenho contra a C, ao pé da letra** — o agente da oitava rodada já tinha
desenhado a Peça 3 pela C; conferido em todo o plano:

- _Primeiro ensaio sem pergunta_: "Como a equipe escolhe" (nasce "todos os dias"); o
  `POST /api/events/<id>/ensaios` só exige `vale_para` num grupo que já tem ensaio; o
  `PUT /api/ensaios/<id>/dias` recusa (409) o grupo com um ensaio só, que vale para todos (Q19).
- _Pergunta ao marcar outro, com a prévia_: formulário de "Agendar ensaio" com "Vale para: todos
  os dias do grupo / só estes dias" e "o ensaio de DD/MM deixa de valer para o 4º dia"
  (`efeito_vale_para` na resposta). Acrescentado: a escolha não vem pré-marcada (é o que "sem
  escolher, não salva" exige).
- _Sem escolher, não salva_: o 400 "diga para quais dias vale" no contrato, em `api_create_ensaio`
  (seção 5) e no cenário 44 — que ganhou a **mutação** (aceitar o E2 sem `vale_para` → o cenário
  acusa).
- _Muda-se depois na tela do ensaio_: "Vale para" na tela do ensaio, com a mesma prévia (`PUT
  …/dias` com `simular`), nos papéis, no frontend e em `EnsaioSection.tsx` (seção 5).
- Telas abertas (seção 6): acrescentado o formulário de marcar o **primeiro** ensaio do grupo,
  **sem** a escolha, ao lado do que a mostra obrigatória.

**Saiu** (variantes "com a Q21 = A / B" e marcas de "aberta"): cabeçalho (tamanho, resumo das
rodadas, parágrafo do pedido), seção 1 (bloco da nona rodada novo), seção 2.8, abertura da seção 4,
Peça 3 (cabeçalho, "Vale para", "Como a equipe escolhe", "Cancelar um dia do grupo"), contratos,
papéis, frontend (a variante B "Serve também aos dias"), `docs/04`, resumo de tamanho no fim de
"Docs", "O que NÃO fazer", seção 5, cenário 44 e o título do bloco de cenários da oitava rodada,
abertura da seção 7 (**nenhuma dúvida aberta**), "Consequência no plano" da Q21, nota das
premissas 42 e 43 (continuam como estão), seção 9 (bullet 3b dos recados da oitava; recados da
nona rodada novos; os da oitava ficam como histórico), seção 10 (variantes da Q21 riscadas; o passo
de dados da premissa 43 fica).

**Tamanho**: G no teto, **~129** (122 a 137) — sem mudança: a C era a recomendada e já estava
contada (+1). Peça 3 ~27. Migration igual.

**Dúvidas abertas no 2b**: **nenhuma**.

**Costura** (editados direto, só onde citavam a 2b-Q21 como aberta; bloco "Respostas do dono
aplicadas — 14/10/2026 (nona rodada)" na seção 11 de cada um):

- **3b** — cenário 44, abertura da seção 7, premissa 24 e seção 9 (bullet do ensaio de cada dia
  SHOW): a 2b-Q21 deixa de ser "aberta lá" e passa a ser citada como C. Código, tamanho (~106) e
  ordem (noite 6) iguais.
- **1b** — seção 4 ("Ensaio do show cancelado e aviso") e seção 9 (bullet 2b): idem. Código,
  tamanho (~258) e ordem (noite 2) iguais.
- **`ENCAVALAMENTO.md` e `DUVIDAS.md`** — não editados (fora deste papel): quem consolida leva a
  2b com **0 abertas** e ~129 tarefas (recados da nona rodada, seção 9).

### Conferência das respostas de 14/10/2026 (nona rodada)

_Revisor; só a Q21. Linhas "Resposta do dono"/"Leitura" intactas (diff contra o backup)._ **Fiel**:
a Q21 = C está no desenho à letra — o primeiro ensaio do grupo nasce "todos" sem pergunta; num
grupo que já tem ensaio, o `POST …/ensaios` sem `vale_para` volta 400 ("diga para quais dias
vale"), a tela mostra o que muda (`efeito_vale_para`) e não tem opção pré-escolhida; a escolha se
muda depois pelo `PUT /api/ensaios/<id>/dias`. As variantes A/B ficaram riscadas ou marcadas como
histórico. 1b e 3b citam a Q21 como respondida (C). **Abertas**: 0. **Tamanho**: ~129, igual.
