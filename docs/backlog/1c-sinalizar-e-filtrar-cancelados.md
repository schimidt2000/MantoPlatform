# Sinalizar e filtrar cancelados (3ª entrega da 303) — plano e dúvidas

> **Onda** 1c · **Nível** 1 (constituição VI: toca agenda, busca, comercial, financeiro, fichas,
> formulários, figurino, 3D, o casting e a ficha de figurino do portal — mais de um domínio — e um gate de papel novo; sem
> migration) · **Tamanho** M (~77 tarefas — *[13/10, quarta rodada]* ~70 com a Q9 = A, +1 da
> Q11 = C, +~6 do pedido ao Casting da Q10; a Q8 = A não muda nada aqui e a Q12 = A (*quinta
> rodada*) também não — a condição do e-mail de remoção mora na 1b — seção 10:
> filtros de leitura em uns dez módulos do backend, recusas no núcleo de nove ações, a trava da
> tela do cancelado com a exceção dos dados de venda, o card em duas telas, a página de
> Cancelamentos com filtros e a pendência "excluir e avisar" na Home do Casting; nenhuma tabela
> nova e nenhum endpoint novo) · **Migration** não ·
> **Decisões que governam** D31 como o dono a reescreveu na segunda rodada de 06/10 (1c-Q4 e 1c-Q2), no contexto das D30–D33, D34 e D35 · **Estado**
> rascunho pronto (História 8 e FR-033 a FR-038 do
> `specs/303-sync-nao-apaga-venda/entregas-2-e-3-rascunho.md`, pesquisa em
> `pesquisa/frente-agenda-telas.md` e `frente-comercial.md` — o desenho delas de "selo em toda tela
> e botão" foi trocado em 06/10, seção 4) · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito
> em** 01/10/2026 · **Conferido** ver seção 11 · **Respostas do dono** 06/10/2026: Q3 = C; segunda
> rodada: Q1 = B, Q2 = B, Q4 = A e o histórico também, Q5 = B (5 de 5); 13/10/2026: Q6 = A (o
> botão "Mostrar cancelados" não existe em tela nenhuma), Q7 = A com os dados de venda editáveis
> — aplicadas, seção 11; 13/10, quarta rodada: Q8 = A (só o Superadmin mexe nos dados de venda
> do cancelado), Q9 = A (motivo e autor só para Comercial, Financeiro e Superadmin), Q11 = C
> (vendedor, acréscimos e reembolsos também são dados de venda) e Q10 com fluxo novo (o
> cancelamento pede ao Casting que exclua os escalados e os avise pelo WhatsApp) — aplicadas,
> seção 11; 13/10, quinta rodada: **Q12 = A** (o e-mail automático do cancelamento continua ao
> lado do WhatsApp do Casting; tirar o artista da escala do cancelado não manda o segundo e-mail)
> — aplicada, seção 11; **nenhuma dúvida aberta**

*[06/10, segunda rodada — o espírito da entrega mudou.]* Até 06/10 esta entrega era "sinalizar e
filtrar": o selo "Cancelado" em toda tela onde o evento aparece e o botão "Mostrar cancelados" na
agenda, na lista de vendas e na tabela da DRE. O dono disse que o cancelado "não deve ficar
mostrando para o talento", que vê-lo "deve ser uma função apenas de uma parte específica do
sistema, para filtrar cancelados e ver o que houve", sem "poluir o calendário e outras coisas" nem
"as escolhas". Agora: **o cancelado não aparece** — nem na agenda (nenhuma visão, nem a busca), nem
na Home, nem nas fichas de talento (números e histórico) e de cliente, nem nas listas de escolha,
nas filas do 3D, na lista de vendas e na tabela da DRE; **vê-se numa parte específica** — a página
de Cancelamentos (Superadmin e Financeiro, com filtros por mês, situação da devolução e nome), o
card "Cancelamentos do período" da DRE e do Dashboard Comercial (seis números para a vendedora,
oito para Superadmin e Financeiro, com a lista dos cancelados do mês) e a tela do próprio evento,
aberta por eles ou por link, com a caixa vermelha "Evento cancelado". O dinheiro continua certo
sem listar o evento: o retido entra no Total vendido e na Receita da DRE do mês do cancelamento
numa linha própria, pela 1b (seção 4). Nenhuma coisa nova se liga ao cancelado — ensaio, tag NFC,
grupo, presente 3D, formulário, escala, convite, link de avaliação, pedido de figurino: o servidor
recusa com o motivo. O que já estava ligado a ele (um gasto, uma tag, um pedido de figurino, um
formulário) continua aparecendo onde a coisa aparece, com o selo ao lado do nome do evento; o dia
cancelado de uma venda de vários dias continua no grupo, no banco (1b), mas **sai** do painel
"Grupo comercial" do dia vivo — ali ele seria o próprio cancelado como item de lista
*[conferência da segunda rodada, 06/10]*. Sobe **depois** da 1b (o card, as colunas da página e o total leem a função única do
resumo do cancelado que a 1b cria). O ensaio do show cancelado sai junto, pela 1b (Q3 = C).
*[13/10, terceira rodada]* O botão "Mostrar cancelados" da D31 **não existe em tela nenhuma**
(Q6 = A). A **tela do cancelado fica só para consulta** (Q7 = A) — o servidor recusa toda
escrita com o código `cancelado` e os botões somem com o motivo, regra única para a 4a, a 4b, a
4c e a 2b —, **menos os dados de venda**: valores, parcelas, notas, comprovantes (inclusive o da
multa contratual que a cliente paga), devolução, imposto e a multa ao elenco continuam
editáveis, pelas portas da 1b (o orçamento segue travado por ela); desligar formulário e soltar
tag ou presente continuam livres (opção A); remover vaga trava. *[13/10, quarta rodada]* **Só o
Superadmin** mexe nesses dados de venda (Q8 = A), e eles incluem também o **vendedor**, os
**acréscimos** (valor, recebedor e PIX do BV) e os **reembolsos** a cobrar da cliente (Q11 = C):
trocar o vendedor passa o retido e a comissão do retido ao novo, mudar acréscimo refaz as contas
do cancelamento — tudo pela função única da 1b. O **motivo e o autor** do cancelamento ficam só
para Comercial, Financeiro e Superadmin (Q9 = A); os outros veem "Evento cancelado em DD/MM".
E a escala ganha um fluxo novo (Q10): o cancelamento **pede ao Casting** que exclua os artistas
escalados e avise cada um pelo WhatsApp — um sino ao Casting e uma pendência na Home dele, com o
botão do WhatsApp, que some quando a escala do cancelado esvazia; tirar da escala no cancelado
fica possível, para o Casting (e o Superadmin), e a multa tardia ao elenco passa a ser lançada
pela lista de quem estava escalado no ato, não pela vaga de hoje (seção 4, Backend item 11).
*[13/10, quinta rodada]* O artista fica avisado assim (Q12 = A): o **e-mail automático do
cancelamento** (1b-Q11 = B) continua, mandado pela 1b no ato, e o Casting o avisa pelo
**WhatsApp**; quando o Casting o tira da escala do cancelado, o e-mail "sua participação foi
cancelada" **não sai de novo** — a condição mora em `casting_ops.assign_role` e sobe com a 1b,
junto do e-mail do ato. O evento com **pedido** de cancelamento
pendente não é cancelado: continua em tudo, com o selo "Cancelamento pedido" da 2a (2a-Q4 = C), e
nada daqui o esconde nem o trava.

## 1. O pedido

Nas palavras do dono (29/09, depois do clarify da 303, transcrito em
`specs/303-sync-nao-apaga-venda/entregas-2-e-3-rascunho.md` §Clarifications):

> "Precisamos incluir no plano essa questão do evento cancelado e com 600 devolvido aparecendo como
> −600, sendo que ele é +400. E acredito que possa ter algo especial para sinalizar e/ou filtrar
> eventos cancelados."

Resposta do dono à pergunta "Como sinalizar e filtrar os eventos cancelados nas telas?" (mesma
seção):

> **Card + botão "Mostrar cancelados"** — DRE e Dashboard Comercial ganham o card "Cancelamentos do
> período"; agenda, lista de vendas e tabela da DRE ganham o botão, desligado por padrão, com o
> cancelado riscado e o selo "Cancelado"; busca e fichas de cliente e talento mostram o selo sempre.

*[06/10, segunda rodada]* Esta resposta de 29/09 foi reescrita pelo dono em 06/10 (bloco "Segunda
rodada", abaixo): o card fica; busca e fichas deixam de mostrar o cancelado (com ou sem selo); o
botão saiu de todas as telas (Q6 = A, 13/10). Fica aqui como registro do pedido, não como
requisito.

Linha do item na tabela de ondas do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`:

> | 1c | **Sinalizar e filtrar cancelados** (número nasce no specify) — selo, "Mostrar cancelados",
> card, página de Cancelamentos para o Financeiro | 1 | M | não | D31. Mesmo rascunho. |

*A triagem acrescentou: a 303 foi dividida em três entregas em 30/09 (D34); esta é a terceira, sem
migration. O rascunho congelado em `entregas-2-e-3-rascunho.md` diz que a entrega 3 é "História 8;
o resto da FR-033, FR-034, FR-035, FR-036 e FR-038; cenários 37 a 39 e a parte de telas do 40", e
que o backend da página de Cancelamentos "lendo o resumo do cancelado" e a FR-037 ("Resultado do
cancelamento" na tela do evento) ficam na entrega 2. A pesquisa de desenho (29–30/09) está em
`pesquisa/frente-agenda-telas.md` (SF-01 a SF-11) e `pesquisa/frente-comercial.md` (RC-04, RC-05,
RC-09 a RC-12), cada frente com a sua revisão adversarial — onde a revisão emendou, vale a emenda.*

**Decisões do dono que governam** (`docs/specs/PLANO_BACKLOG_SETEMBRO.md` §Decisões do dono):

- **D30–D33 — Cancelado nos relatórios (29/09)**: "Evento cancelado com 600 devolvido aparecendo
  como −600, sendo que ele é +400": o retido entra na DRE no **mês do cancelamento**; **card + botão
  "Mostrar cancelados"** para sinalizar e filtrar; imposto sobre o retido **depende da negociação**
  (informado no cancelamento); o **retido conta como venda** do vendedor no mês do cancelamento.
  Fonte: spec 303 §Clarifications. — Deste bloco, a **D31** (card + botão) é a que governa este
  item; D30, D32 e D33 são da entrega 2 (1b) e aqui só se **leem**. *[06/10, segunda rodada: a
  D31 passou a ser "o cancelado deixa de aparecer, em vez de aparecer sinalizado"
  (`PLANO_BACKLOG_SETEMBRO.md:142-147`); o card continua; *13/10*: o botão não existe em tela
  nenhuma (Q6 = A) e a tela do cancelado fica só para consulta, menos os dados de venda (Q7) —
  "amplia a D36" (`PLANO_BACKLOG_SETEMBRO.md:161-163`).]*
- **D34 — Divisão da 303 (30/09)**: três entregas, cada uma com número, esteira e deploy próprios:
  (1) a trava do sync, sem dinheiro; (2) o dinheiro do cancelamento; (3) sinalizar e filtrar
  cancelados. Motivo: tudo junto eram umas quinze telas num deploy sem ambiente de teste, e reverter
  um defeito de comissão desfaria a trava.
- **D35 — Intervalo entre a 1ª e a 2ª entrega (30/09)**: o evento marcado só oferece "Devolver ao
  Google"; não pode ser cancelado nem excluído até a 2ª entrega. Nenhum cancelamento sai com a
  regra velha. — Vale para esta entrega: ela não cria nem altera caminho de cancelar.
- **D1 (contexto)**: cancelamento passa pelo sistema de verdade. **D18 (contexto)**: evento com
  venda que some do Google fica e avisa; já em produção na 303.

Respostas do dono que também não se reabrem (30/09): BV e imposto do cancelado "depende da
negociação" *[06/10: vale só para o imposto — o BV deixou de ser negociado e passou a ser
proporcional ao retido, 1b-Q2, abaixo]*; o retido CONTA como venda do vendedor; correção depois
de cancelado SIM (só Superadmin, entrega 2) *[13/10: ampliada pela Q7 — todos os dados de venda
do cancelado continuam editáveis; quarta rodada: só pelo Superadmin, Q8 = A, e com o vendedor,
os acréscimos e os reembolsos, Q11 = C]*; comissão já paga não
segura evento no sync; a vaga
automática do técnico de som nunca conta como escalado.

**Respostas de 06/10/2026 que alcançam este item** (`docs/specs/PLANO_BACKLOG_SETEMBRO.md` §Respostas de
06/10/2026; detalhe e efeito na seção 11):

- **1c-Q3 = C** (desta entrega, seção 7): "O ensaio também é cancelado. E avisa não só a pessoa
  responsável por marcar o ensaio no sistema como também os artistas já escalados." — o
  cancelamento e o aviso são da 1b; o ensaio sai da agenda e do Google Agenda no mesmo ato (texto
  da opção C), e aqui não sobra ensaio cancelado para mostrar (seção 4, Backend item 8).
- **1b-Q2** (troca o "BV negociado" de 30/09, acima): cancelado o evento, BV e comissão caem; se
  sobrar multa (o retido), os dois saem **proporcionais ao retido**, pagos na data original do
  evento. O imposto continua informado no cancelamento (D32). Esta entrega só **lê** esses números
  da 1b.
- **1b-Q1 = C**: venda de vários dias cancela inteira (pelo principal, sem desagrupar) ou só alguns
  dias, com devolução parcial — muda o "desagrupe antes" (seção 4, item 6) e a premissa 22.

**Segunda rodada de 06/10/2026 — as quatro respostas desta entrega** (palavras do dono na seção 7;
efeito na seção 11):

- **Q4 = A, e o histórico também** — "Evento cancelado não deve ficar mostrando para o talento. Ver
  esses eventos cancelados deve ser uma função apenas de uma parte específica do sistema, para
  filtrar cancelados e ver o que houve. Não deve ser algo que fica poluindo o calendário e outras
  coisas." Os quatro números e o histórico da ficha do talento ignoram o cancelado. É a resposta que
  **muda o espírito da entrega**: o cancelado não aparece no calendário (nenhuma visão, nem a
  busca) nem nas outras telas; vê-se na página de Cancelamentos. Abriu a **Q6** (o botão).
- **Q2 = B** — "B, porém um evento cancelado não deve ficar aparecendo no sistema poluindo as
  escolhas; isso é mais quando já tiver coisas associadas a um evento que é cancelado." O cancelado
  sai da Fila 3D e das pendências de presente; "Agendar ensaio", "Vincular presente 3D" e o
  formulário recusam o cancelado; e a regra geral: **nenhuma lista de escolha** o oferece.
- **Q1 = B** — a vendedora vê seis números no card; imposto e efeito no resultado só Superadmin e
  Financeiro.
- **Q5 = B** — o cancelado recusa escalar ou convidar artista, gerar link de avaliação (o link
  antigo passa a dizer à cliente que o evento foi cancelado) e pedido de figurino novo, com o
  motivo.

*[Conferência da segunda rodada, 06/10]* **Respostas da segunda rodada de outros planos que
alcançam este** (palavras do dono nos planos delas):

- **1b-Q5 = B** — cancelado só o 1º dia, a venda (valor, vendedor, comprovantes, comissão, BV,
  parcelas, nota, contrato) passa ao próximo dia que fica, e o antigo 1º dia é cancelado como um
  dia qualquer. Aqui: o antigo 1º dia vira satélite cancelado do novo principal e, como todo dia
  cancelado, **não** aparece no painel "Grupo comercial" do principal vivo (premissa 22); vê-se na
  página de Cancelamentos e na tela dele; não conta na `quantidade` do card (é dia cortado da
  venda, regra da 1b); a tag NFC e o presente 3D dele ficam com ele (premissa 21).
- **1b-Q8, Q9, Q10 e Q11** — a multa por artista, o "faltavam N dias", a multa fora da comissão e
  do BV, e o aviso (e-mail aos escalados, sino à equipe de Ensaio só com ensaio marcado) são do ato
  de cancelar, na 1b; aqui só se leem os números do resumo (a multa não muda a comissão do retido
  nem o BV do card).
- **1b-Q7, 3a-Q4, 3b-Q1, 3b-Q4 e 1d-Q2** — nada aqui (passado quieto, BV do passado, desconto,
  proposta de vários dias e origem do formulário não passam por esta entrega).

**Terceira rodada de 13/10/2026 — as duas respostas desta entrega** (palavras do dono na seção 7;
efeito na seção 11):

- **Q6 = A** — "Não deve ser mostrado na agenda." Lida junto com a Q4 ("uma parte específica do
  sistema"): o botão "Mostrar cancelados" não existe em tela nenhuma — agenda, lista de vendas e
  tabela da DRE ficam sem ele; os cancelados ficam na página de Cancelamentos e no card do
  período. Sai do plano todo condicional "só se a Q6 for B ou C".
- **Q7 = A, com os dados de venda editáveis** — "Acredito que dados de venda ainda devam poder ser
  editados, porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor não
  dar para mexer." A tela do cancelado fica só para consulta (o servidor recusa com o código
  `cancelado`; os botões somem com o motivo), **menos** os dados de venda — valores e pagamentos,
  inclusive os de multa: o comprovante da multa contratual que a cliente paga e a multa paga ao
  elenco (seção 4, Backend item 10, com a lista do que fica livre e do que trava). Quem mexe neles
  no cancelado a resposta não diz — **Q8**, nova. *[Revisão de fidelidade, 13/10]* Também não
  fecha: se "tirar alguém da escala", livre na opção A, continua livre agora que a multa tardia
  se lança pela vaga — **Q10** —, e se o vendedor, os acréscimos (com o PIX do BV) e os
  reembolsos, que a 1b travou, contam como dados de venda — **Q11**. *[Quarta rodada, 13/10: as
  três respondidas — bloco abaixo.]*

*[13/10]* **Respostas da terceira rodada de outros planos que alcançam este**:

- **2a-Q4 = C e 2a-Q6 = C** — a equipe vê o selo "Cancelamento pedido" na agenda e o elenco
  escalado vê "Evento em confirmação" no portal enquanto o pedido espera; motivo e autor do pedido
  só para Comercial, Financeiro e Superadmin. Aqui: conferido que a 1c não esconde nem trava o
  evento com pedido pendente — toda recusa, todo filtro e a trava da Q7 olham **só**
  `cancelled_at` (premissa 31); o selo do pedido é da 2a (premissa 4); a página de Cancelamentos,
  que mostra a fila com o motivo, é de Superadmin e Financeiro, que estão entre os que a 2a-Q6
  deixa ver (premissa 19). A 2a-Q6 trata do motivo do **pedido**; o do **cancelamento**, na tela
  do cancelado, hoje à vista de todos, virou a **Q9** (recado da 2a, 13/10).
- **2a-Q1 = B** — o pedido entra também na faixa vermelha (Comercial e Superadmin): a faixa ganha a
  contagem de pedidos da 2a, ao lado da de marcados; o cenário 37 daqui confere só a dos marcados.
- **1b-Q12, 1b-Q13, 3b-Q2, Q3, Q7, Q8, 2a-Q2, Q3 e Q5** — nada aqui (comissão de venda que sobe,
  data da venda, calculadora, conteúdo e decisão do pedido não passam por esta entrega).

**Quarta rodada de 13/10/2026 — as quatro respostas desta entrega** (palavras do dono na seção 7;
efeito na seção 11):

- **Q8 = A** — "Superadmin apenas." Só o Superadmin mexe nos dados de venda do cancelado;
  Comercial, Financeiro e os outros consultam. É o que a função única da 1b
  (`pode_editar_venda_do_cancelado`) já fazia até a resposta — firma-se, sem custo aqui.
- **Q9 = A** — "Apenas para os comercial, financeiro e admin mesmo." Motivo e autor do
  cancelamento só com a `show_comercial` (a mesma flag da 2a-Q6 para o pedido); os outros papéis
  veem "Evento cancelado em DD/MM" (Backend item 10, contratos; Frontend item 8).
- **Q11 = C** — "Pode mexer sim." Vendedor, acréscimos (valor, recebedor e PIX do BV) e
  reembolsos a cobrar da cliente entram nos dados de venda do cancelado, pelo Superadmin (Q8):
  trocar o vendedor passa o retido e a comissão do retido ao novo; mudar acréscimo refaz as
  contas do cancelamento — as duas regras são da 1b, pela mesma função. Sai da trava daqui a linha
  dos reembolsos; a dos acréscimos e a do vendedor saem da "travados pela 1b" (Backend item 10).
- **Q10 = fluxo novo** — "Quando cancelado, pede para o casting excluir e avisar por WhatsApp
  para a pessoa que o evento foi cancelado." Tirar artista da escala do cancelado fica possível
  — é o Casting quem faz —, e o cancelamento passa a **pedir** isso ao Casting: sino ao Casting e
  uma pendência na Home dele, artista por artista, com o botão do WhatsApp já com a mensagem
  (molde da lista "quem ainda não confirmou" da 231), que some quando a escala esvazia (Backend
  item 11, Frontend item 13). O que as palavras não fecham — o e-mail automático da 1b-Q11 = B e o
  e-mail de remoção de hoje ao lado do WhatsApp — virou a **Q12**, respondida na quinta rodada
  (13/10): **A**, "Se ele já recebeu o e-mail automático de cancelamento, não precisa do e-mail
  'sua participação foi cancelada'." — o e-mail do ato continua, e a remoção pelo Casting no
  cancelado não manda o segundo. A multa tardia ao elenco passa
  a sair da lista de quem estava escalado no ato (recado à 1b, seção 9).

*[13/10, quarta rodada]* **Respostas da quarta rodada de outros planos que alcançam este**:

- **6a-Q9 = A** ("Não.") — o canal do cancelado só se lê: o `PATCH …/comercial` do cancelado
  aceita o vendedor novo (Q11 = C) e mantém o canal (regra da 6a, no mesmo corpo; nada daqui).
- **1b-Q15, 1e-Q1, 1e-Q2, 3a-Q7, 3b-Q5 e 3b-Q9** — nada aqui (mês da receita no corte do 1º dia,
  comissão por data de venda e EducaManto, BV em reais e %, adicionais fora de SP não passam por
  esta entrega; o BV do cancelado continua sendo lido do resumo da 1b).

## 2. O que existe hoje

Tudo conferido na `main` em `f6ad283` (01/10/2026). A pesquisa de 29–30/09 cita `14cec75`: as
linhas abaixo são as de hoje. Nota de vocabulário: o código gravou `sumiu_do_google`
(`app/constants.py:574`), não `sumiu_google` como a pesquisa escreveu.

**O que a 303 já pôs em produção e este item reaproveita**

- `app/models.py:426-447` — `CalendarEvent.situacao` resolve a precedência cancelado > sumiu do
  Google > exclusão solicitada > `None`, e `situacao_desde` devolve o carimbo do campo que decidiu;
  constantes `SITUACAO_CANCELADO` / `SITUACAO_SUMIU_DO_GOOGLE` / `SITUACAO_EXCLUSAO_SOLICITADA` em
  `app/constants.py:573-575`. A FR-033 (situação única no servidor) **já está feita**.
- `app/api/agenda_read.py:70-95` — `serialize_event_summary`, serializador único do mês, do dia e
  da busca, já manda `situacao` e `situacao_desde` (sem dinheiro, motivo nem autor; vai também ao
  revendedor EducaManto, docstring :72-76).
- `app/api/agenda_read.py:706-750` — o detalhe já manda `situacao` (:742), `cancelled_at`,
  `cancelled_by`, `cancellation_reason` (:728-730) e `google_html_link` **nulo** em evento
  cancelado ou marcado (:715-719).
- `app/calendar/sumico_ops.py:157-163` — `filtro_marcados()` = marca preenchida **e**
  `cancelled_at` nulo; `faixa_sumidos` (:533) usa esse predicado, então a faixa já não conta
  cancelado (a segunda frase da FR-033 também já vale).
- `frontend/apps/internal/src/components/SeloSituacao.tsx:31-51` — o componente único do selo,
  sobre o `Badge` do `@manto/ui`; hoje desenha **só** `sumiu_do_google` (`:32` devolve `null` para
  qualquer outra situação) e a docstring `:24-26` diz que "o selo do cancelado chega com a
  terceira entrega". Já montado nas três visões e na busca: `CalendarGrid.tsx:128` (compacto, no
  chip), `AgendaListView.tsx:59` (fora do `span` do título — a emenda do SF-04 já foi aplicada:
  `:57-63`), `DayTimelineView.tsx:83, :146, :150`; a busca reusa `AgendaListItem`
  (`AgendaSearchResults.tsx:6, :26`).
- `frontend/apps/internal/src/lib/agenda.ts:11` — `export type SituacaoEvento = "cancelado" |
  "sumiu_do_google" | "exclusao_solicitada"`; `EventoResumo.situacao?` e `situacao_desde?` são
  opcionais (`:25-29`, deploy cruzado).
- `app/talent_portal/portal_rating_ops.py:117-125` e `:232-247` — o cancelado já saiu da
  avaliação pós-evento do portal (`_event_ids_in_window` filtra `cancelled_at IS NULL`;
  `_require_open_event` recusa com 400 "Este evento foi cancelado e não recebe avaliação", depois
  do 404). O SF-10 da pesquisa **está feito**; a agenda e o histórico do portal já filtravam
  (`portal_ops.py:223, :355, :913`).
- `app/calendar/cancel_ops.py:282-283` — `cancelar_evento` recusa evento marcado
  (`EventoMarcadoError`, D35); fora isso o cancelamento é o da 224: estorno inteiro
  (`aplicar_estorno_comissao`, :146), devolução como `SpecialExpense` (`_registrar_devolucao`,
  :176; o gasto nasce em :192), remoção do Google, `cancelled_at` + limpeza do pedido de exclusão
  (:310-316). **Nada disso é tocado aqui.**

**Agenda — onde o cancelado se esconde e onde ele aparece sem marca**

- `app/calendar/routes.py:186-213` — `_query_month_events(year, month)` filtra
  `cancelled_at IS NULL` (:204); não tem argumento para incluir cancelados. Dois chamadores: o
  Jinja (`_build_events_from_db`, :216-220) e `build_agenda_month`
  (`app/api/agenda_read.py:128-137`), que também não aceita o parâmetro. A docstring `:192-194`
  diz que o cancelado "segue acessível pela tela de cancelamentos e pelo link direto"
  [texto incompleto: também pela busca e pela visão Dia].
- `app/api/agenda.py:80-99` — o Dia (`GET /api/agenda/day/<data>`) monta a própria consulta
  por `start_at` **sem** filtro de cancelado: o cancelado vem com `situacao: "cancelado"` e a
  tela não desenha nada (o `SeloSituacao` devolve `null`) — é o "aparece como evento normal" da
  História 8.
- *[acrescentado em 02/10]* `app/calendar/routes.py:523-552` — o **gêmeo Jinja do Dia**
  (`agenda_day`, `/agenda/day/<data>`, template `calendar_day.html`) faz a mesma consulta por
  `start_at` sem filtro de cancelado (:534-539). Viva como o `/vendas/` Jinja: só pelo domínio
  direto do backend.
- `app/api/agenda.py:51-77` e `app/calendar/event_ops.py:1500-1558` — a busca (`search_events`)
  não filtra cancelado e já o devolve com `situacao`. É hoje o único caminho do Comercial até um
  cancelado além do link direto.
- `frontend/apps/internal/src/pages/AgendaPage.tsx:36-39, :80-85` — a tela guarda `view`, `date`
  e `q` no endereço e `updateParams` copia os parâmetros existentes; `lib/agenda.ts:44-57` —
  `useAgenda(ym)` e `useAgendaDia(date)` com chaves `["agenda", ym]` e `["agenda-dia", date]`,
  sem parâmetro; `components/AgendaToolbar.tsx:4-16` — props sem nenhum botão de filtro.
- `frontend/apps/internal/src/components/CalendarGrid.tsx:16` — `MAX_VISIBLE_PER_DAY = 3`;
  `:39-46` agrupa por dia na ordem em que o servidor manda (por `start_at`), sem pôr situação por
  último; `:121-131` o chip é um `Link` com `hover:opacity-80` (:126) — a opacidade do riscado não
  pode ir no link (emenda do SF-04).
- `frontend/apps/internal/src/components/DayTimelineView.tsx:41` — `useAgendaDia(date)` direto no
  componente (a prop é só `date`, `:9-12`).

**Página de Cancelamentos (224)**

- `app/api/agenda_write.py:665-674` — `GET /api/events/cancelamentos` com gate `_can_delete()`
  (`:85-89` → `_CAN_DELETE`, só Superadmin). O Financeiro recebe 403.
- `app/calendar/cancel_ops.py:344-407` — `listar_cancelamentos()`: pendentes + os 200 cancelados
  mais recentes (`:355-358`), sem filtro de mês nem de estado; `_devolucao` (:361-371) pega só o
  **primeiro** `SpecialExpense` com `disbursement_type="cliente"` do evento.
- `frontend/apps/internal/src/pages/EventosCancelamentosPage.tsx:29-32` — `STATUS_DEVOLUCAO` só
  conhece `pago` e `nao_pago`; `no_banco` cai no fallback "a devolver" (:146-148). `:60` — o erro
  diz "Esta tela é restrita ao Superadmin". `:128-186` — colunas Evento · Data · Venda ·
  Cancelado · Motivo · Devolução · Ações.
- `frontend/apps/internal/src/lib/navigation.tsx:493-502` — item "Exclusões e cancelamentos" na
  seção **Sistema** (`:445`), `isVisible: SUPERADMIN`; o comentário `:494-495` diz que é "a
  única porta de entrada para um evento cancelado" [texto que mente: a busca e o Dia também
  chegam]. A seção Financeiro (`:361-387`) tem Painel, Pagamentos e Gastos Recorrentes. A seção
  Sistema não é só de Superadmin: "Usuários" (`:447-454`) aparece também para o FINANCEIRO.
- `frontend/apps/internal/src/lib/eventOps.ts:243-268` — `EventoCancelado` com `devolucao` único
  (objeto ou `null`); `useCancelamentos()` sem parâmetros, chave `["cancelamentos"]`.

**Comercial e Financeiro — onde o cancelado já está fora e onde ainda conta**

- `app/financeiro/vendas_ops.py:134-175` — `list_closed_sales` filtra `cancelled_at IS NULL`
  (:169); docstring `:154-158` explica. `app/api/financeiro_read.py:122-176` — o pipeline tem o
  opt-in `incluir_loja_virtual` (`:153-156`, só para `scope.can_filter_seller`), o padrão que a
  pesquisa mandava copiar para `incluir_cancelados` (sem uso: o botão saiu, Q6 = A, 13/10);
  `payload["eventos"]` sai de
  `serialize_sales` (:168; `vendas_ops.py:344-357`, um chamador só).
- `app/financeiro/vendas_ops.py:32-66` — `PAYMENT_STATUS_LABELS` e `event_payment_status` não
  têm o estado `cancelado`; dois chamadores (`vendas_ops.py:317` e `financeiro_read.py:406`).
- `app/api/financeiro_read.py:225-237` — a DRE da API filtra cancelado na consulta do período
  (:233) e tem o mesmo opt-in da loja (:279); a tabela "Eventos no período" sai de `:397-420`.
  O Jinja do painel (`app/financeiro/routes.py:278-282`) e a Planilha (`:697-701`) também
  filtram.
- `app/financeiro/routes.py:1441-1466` — a view Jinja `/vendas/` (`pipeline`) lista **todo** evento
  não-ENSAIO, sem filtro de cancelado, com a comissão cheia de `_event_commission` (:1454). Viva,
  mas só pelo domínio direto do backend (`docs/decisoes/PARADA_REMOCAO_JINJA.md`).
- `frontend/apps/internal/src/pages/VendasPipelinePage.tsx:224-230` — período, vendedor e
  `incluirLojaVirtual` em `useState`; `:311-333` o card da Loja Virtual (só gestor, só com
  vendas > 0) com o botão `aria-pressed` (:324-330); `:123-160` `SaleRow` com os selos `GRUPO` e
  `PERMUTA` em maiúsculas ao lado do título (:136-145); `:181-186` texto de lista vazia; `:339`
  contador `data.eventos.length`. `lib/vendas.ts:9-14` — `SalePaymentStatus` sem `cancelado`.
- `frontend/apps/internal/src/pages/FinanceiroDashboardPage.tsx:60-74` — `STATUS_LABEL` e
  `STATUS_CLASS` são `Record<EventoStatus, …>` (`lib/financeiro.ts:94`, sem `cancelado`): o
  `tsc` obriga a chave nova; `:207, :503-513` o botão da loja em `useState`; `:692-760` a tabela
  "Eventos no Período" (linha com `Projetado`, link, tipo, status, receita, custo, lucro,
  comissão).
- `app/api/dashboard_service.py:26-37` — `_base_filters` tem `not_cancelled` e as tarefas da Home
  o usam; mas `compute_performance` (:267-330) monta `perf_filter` **sem** cancelado (:290-292):
  casting, figurino e "entrada total" da Performance contam vaga e cachê de evento cancelado.
- `app/api/admin_config_read.py:150-157` — `/admin/desempenho` soma `sale_value` de todo evento
  com vendedor no mês, cancelado inclusive. (O retido no lugar da venda é da 1b; aqui só se
  registra que o cancelado conta hoje.)

**Fichas, Gastos Extras e seletores — onde o cancelado aparece sem selo e ainda soma**

- `app/clientes/client_ops.py:132-159` — `get_client_detail` soma `sale_value` de todo evento da
  cliente (:158), cancelado inclusive; `list_clients` (:117-121) e `client_metrics` (:216-224)
  contam eventos sem filtro. `app/api/clientes_read.py:81-91` — cada item de `events` leva `id`,
  `title`, `start_at`, `relation` — sem situação. `ClientDetailPage.tsx:179-205` — "N evento(s) ·
  total vendido" e a lista, sem marca. Gate `_require_vendas` = COMERCIAL/FINANCEIRO/SUPERADMIN
  (`clientes_read.py:24-27`).
- `app/talents/talent_ops.py:225-235` — o histórico do talento não filtra cancelado; `:302-316`
  `total_events`, `total_earned`, `characters_done` e `last_event` saem da lista inteira — um
  cancelado futuro vira o "Último Evento" e o cachê dele entra no "Total Faturado".
  `TalentDetailPage.tsx:850-863` (cartão) e `:879-895` (linhas) sem marca; `lib/talents.ts:141`
  `TalentHistoryItem` sem situação. Chamadores de `get_talent_profile`: só a API
  (`talents_read.py:114` e quatro de escrita).
- `app/api/gastos_read.py:31-57` — `_expense_dict` leva `event_title` (:52) sem situação;
  `GastosExtrasPage.tsx:535` só o título. O seletor por data (`gastos_read.py:79-93` →
  `gastos_ops.search_events_by_date`, :136-149) não filtra cancelado — e não deve (multa do
  elenco se liga ao cancelado, caso de borda do rascunho).
- `app/calendar/event_ops.py:1721-1731` — `link_ensaio_to_show` grava `parent_event_id` sem olhar
  cancelamento; o endpoint `app/api/agenda_write.py:2074-2095` só recusa ENSAIO/ele mesmo (:2089-
  2092); a rota Jinja `app/calendar/routes.py:2690-2720` repete a regra sem chamar o núcleo.
  `EnsaioSection.tsx:188-192, :251-267` — lista de vínculo sobre `useAgendaSearch`, botão
  "Vincular" sem estado desabilitado por situação e **sem mostrar `vincular.error`**.
- `app/impressoes3d/nfc_ops.py:289-315` — `update_tag` só confere que o evento existe (:312-314).
  `AssociarDialog.tsx:34, :88` — opções do combobox vindas de `useAgendaSearch`, sem `disabled`.
- `app/calendar/group_ops.py:116-139` — `validar_agrupamento` sem regra de cancelado;
  `app/api/agenda_write.py:2181-2223` — `grupo/candidatos` manda `blocked_reason` só para
  satélite/líder (:2210-2214) e não manda `situacao`; `AgruparEventosDialog.tsx:196-218` já
  desenha `blocked_reason`.
- `app/impressoes3d/impressoes3d_ops.py:413-441` (Fila de Impressão) e `:448-476` (pendências de
  presente 3D) não filtram cancelado — dívida 74 do `docs/05_DIVIDA_TECNICA.md:496`, aberta na
  303. Fora da FR-036; ver seção 7.
- *[acrescentado em 02/10]* `app/impressoes3d/nfc_ops.py:341-368` — `serialize_tag` manda o evento
  da tag como `{id, title, start_at}`, sem situação: na lista de `/3d/tags`, a tag já ligada a um
  evento que foi cancelado depois aparece como tag de evento normal. Fora da lista da FR-036 (que
  fala do seletor, não da lista); ganha o selo como premissa (premissa 20, revisão de 02/10).
- *[acrescentado na revisão de negócio de 02/10]* **Ensaio já marcado de um show que é cancelado**:
  `cancelar_evento` (`cancel_ops.py:254-340`) não toca nos ensaios-filhos — eles continuam na
  agenda e no Google como ensaio normal; o detalhe do ensaio manda `ensaio_pai` só como `{id,
  title}` (`agenda_read.py:782-785`), sem situação. No portal o ensaio é um bloco dentro do cartão
  do show (`portal_ops.py:184-263`), e o cartão do show cancelado some (`:355`) — o elenco deixa de
  vê-lo. Nem a 1b nem este plano tratavam do caso: era a Q3, **respondida em 06/10 (C)** — o ensaio
  é cancelado junto, pela 1b, e sai da agenda e do Google; o que sobra aqui está na seção 4
  (Backend, item 8).
- *[06/10, resposta da Q3 — reaberto em `f6ad283`]* **Onde um ensaio cancelado apareceria hoje**:
  (1) a tela do show lista os ensaios em `ensaios[]` (`agenda_read.py:789-798`, `{id, start_at,
  end_at, description, location}`, sem situação e sem filtro de cancelado), desenhados em
  `EnsaioSection.tsx:362-403` com "Abrir" e o ✕ → "Cancelar ensaio" (`:389`, `:393-400`), que
  **apaga** o ensaio do banco e do Google (`DELETE /api/ensaios/<id>`, `agenda_write.py:2052-2071`
  → `delete_ensaio`, `event_ops.py:1698-1718`) — na tela, "cancelar ensaio" hoje é apagar; (2) a
  Home da equipe de Ensaio separa "falta agendar" e "agendado" por `e.ensaios` sem filtro
  (`dashboard_service.py:163-164`), enquanto os órfãos já ignoram ensaio cancelado (`:172`); (3) a
  página de Cancelamentos lista todo evento com `cancelled_at`, de qualquer tipo
  (`cancel_ops.py:355-358`); (4) o portal **já** ignora ensaio cancelado (`portal_ops.py:223`). E
  `cancelar_evento` aceita um ENSAIO sozinho hoje: o endpoint (`agenda_write.py:551`) não olha o
  tipo. Para a 1b: o ensaio não tem escalação própria (zero `event_roles` em ENSAIO no espelho — o
  elenco a avisar é o do show) e o sistema não guarda quem marcou o ensaio (`create_ensaio`,
  `event_ops.py:1625-1661`, não grava autor nem log; 66 dos 67 ensaios ligados a show não têm
  registro de criação, e o único que tem é o "Evento criado" do sync, autor "Sistema",
  `routes.py:2244-2251`). *[conferência de 06/10]* No vocabulário do sistema "cancelar ensaio" é
  apagar: os dois botões "Cancelar ensaio" (painel do ensaio, `EnsaioSection.tsx:228`, e lista do
  show, `:389`) chamam o `DELETE`, e a docstring de `delete_ensaio` diz "Cancela um ensaio
  (Google + banco)" (`event_ops.py:1699`); a troca de tipo da 239 também apaga (`_sair_de_show`,
  `:445`).
  É assim que o plano da 1b leu a C (seção 4 dele, "Ensaio do show cancelado e aviso": o ensaio
  sai do banco e do Google no mesmo ato) — e ele passa a recusar cancelar um ENSAIO sozinho (409
  `codigo: "ensaio"`, "o ensaio segue o show"). Os itens (1) a (3) acima só alcançam, então, o
  ensaio cancelado **sozinho antes da 1b** (zero no espelho).
- *[acrescentado na revisão de negócio de 02/10]* **Formulário de pré-contrato ainda se liga a
  evento cancelado** — um quarto "seletor" que nem a FR-036 nem a dívida 74 citam: o vínculo
  automático (`_attempt_auto_link`, `app/formularios/formularios_ops.py:870-905`) escolhe entre os
  candidatos de `_real_event_candidates` (`:849-859`), que não filtra `cancelled_at`; o vínculo
  manual (`link_event`, `:518-539`) só confere que o evento existe. O caminho da 298 já recusa:
  `destino_ops.py:273` (aceitar sugestão em evento cancelado → `SugestaoIndisponivel`) e `:454`
  (sugestões sem cancelado). Entra na Q2.
- *[acrescentado na revisão de negócio de 02/10]* **O pedido de exclusão já é visível a qualquer
  papel que abre o evento**: o detalhe manda `deletion_request` (quando, quem, motivo) sem gate de
  papel (`agenda_read.py:731-739`) e o banner o mostra (`EventHeader.tsx:425-433`). Base da
  premissa 19 (o Financeiro lê também a fila de pedidos).
- *[acrescentado em 02/10]* `app/api/gastos_write.py:77, :94, :112, :148, :185` — as cinco
  respostas de escrita de Gastos reusam o `_expense_dict` de `gastos_read.py`: `event_situacao`
  sai nelas de graça (nenhum serializador gêmeo a manter).
- *[acrescentado em 02/10]* `app/calendar/routes.py:1480, :1494` — o agrupamento Jinja
  (`_handle_group_events`) valida por `_validate_group_satellites = group_ops.validar_agrupamento`:
  a recusa de cancelado no núcleo cobre o Jinja sem tocar na rota.

**Tela do evento cancelado**

- `frontend/apps/internal/src/components/EventDetail/EventHeader.tsx:408-419` — o banner diz
  "Não conta em nenhuma métrica e sumiu da agenda" [texto que mente: o Dia e a busca mostram; a
  ficha do talento soma o cachê; a ficha da cliente soma a venda; a Performance da Home e o
  `/admin/desempenho` contam] — FR-025 do rascunho. `:276-290` — "Sincronizar" só aparece com
  `google_html_link || sumiu_do_google` e "Editar no Google Agenda" só com `google_html_link`:
  como o servidor zera o link no cancelado, os dois **já somem** no cancelado (metade da FR-037
  já vale; a outra metade, a grade "Resultado do cancelamento", é da 1b).

**O que o plano não citava** *[crítica de completude, 02/10 — cada linha reaberta em `f6ad283`]*

- **Grupo comercial (246/299)**: o principal lista os outros dias em `_group_block`
  (`app/api/agenda_read.py:592-632`; `satellites[]` = `{id, title, start_at}`, `:617-623`), sem
  situação — o dia cancelado aparece como dia normal em `ComercialSection.tsx:1052`
  (`lib/agenda.ts:353`). O rótulo "(N eventos)" da lista de vendas (`vendas_ops.py:322-326`) e da
  DRE (`financeiro_read.py:410-413`) conta `len(satellites) + 1`, cancelado inclusive; a Home já
  conta só os vivos (`cobranca_ops.py:175-177`, `eventos_vivos`). E o satélite nunca vira linha:
  a lista de vendas exige `group_leader_id IS NULL` (`vendas_ops.py:170`) e a DRE pula satélite
  (`financeiro_read.py:399-400`) — o dia cancelado de um grupo não aparece nem com o botão ligado.
- **Aviso de conflito de agenda do talento**: `_talent_time_conflict`
  (`app/calendar/routes.py:1986`, consulta `:2006-2013`) não filtra cancelado — criar ou editar
  evento (`event_ops.py:366`; Jinja `routes.py:3592`) avisa "já em <evento cancelado>". O gêmeo
  da tela de casting já filtra, com o motivo escrito (`event_ops.py:1292-1294`).
- **A tela do evento cancelado continua aceitando tudo**: nenhum endpoint de escrita de
  `app/api/agenda_write.py` olha `cancelled_at` (grep: zero ocorrência no arquivo). Escalar
  (`:133-162`) e reenviar convite (`:215-229`) mandam o e-mail "confirme sua presença"
  (`casting_ops.py:494-515`; o convite automático `:518-593` só pula evento que já passou,
  `:556-560`) para um evento que o artista não vê no portal (`portal_ops.py:223, :355`). O link de
  avaliação da cliente continua sendo gerado (`agenda_write.py:2124`) e a página pública aceita a
  nota (`app/api/feedback_write.py:45` e `:64`, por `_event_by_token`, `:26-27`; o token não
  expira). O pedido de produção de
  figurino aceita qualquer evento que exista (`producao_ops._resolver_evento`,
  `app/figurino/producao_ops.py:595-601`) e, sem prazo informado, herda a data do evento. Fora da
  Q2 (que só cita agendar ensaio e vincular presente): é a Q5.
- **Outras listas que mostram o evento pelo título, sem situação**: formulário já ligado
  (`formularios_admin_read.py:89` → `FormulariosAdminPage.tsx:490`); pedido de produção de
  figurino (`producao_ops.py:553` → `FigurinoProducaoListPage.tsx:497-499`,
  `FigurinoProducaoDetailPage.tsx:617-619`); comprovantes dos outros eventos do grupo
  (`cobranca_ops.outros_do_grupo`, `:576-595`); avaliações internas (`rating_ops.py:302-304` →
  `AvaliacaoCastingPage.tsx:76`). Planilha e Comissões são da 1b (seção 9, divergência 6).
  Destino de cada uma: premissa 24.
- **Cache da tela depois de cancelar**: `useCancelarEvento` (`lib/eventOps.ts:147-154`) invalida
  `event`, `agenda`, `agenda-dia`, `cancelamentos` e `dashboard` — não `agenda-search`,
  `vendas-dashboard`, `financeiro-dashboard`, `clientes-detail`, `talent`, `gastos-extras` nem as
  tags; quem cancela e vai direto à busca ou à lista de vendas vê o evento sem selo até o cache
  vencer.
- **Jinja "Agendar ensaio"** (`app/calendar/routes.py:2518-2585`) escreve no Google direto
  (`insert_event`, `:2566`), sem passar por `event_ops.create_ensaio` — a recusa no núcleo (Q2 = B
  ou C) não o cobre.
- **Revendedor EducaManto e `/api/events/*`**: o guard do papel libera o prefixo `/api/events`
  inteiro (`app/__init__.py:55`, `_REVENDEDOR_ALLOWED_API`) — em `GET /api/events/cancelamentos` a
  única barreira é o gate da view.

*[06/10, segunda rodada — reaberto em `f6ad283`]* **Por onde o cancelado passa, com a regra "não
aparece; vê-se numa parte específica"**

- **Duas consultas servem todas as listas de escolha.** `search_events` (`event_ops.py:1500-1558`,
  sem filtro de cancelado) tem dois chamadores: a busca da agenda (`app/api/agenda.py:64`) e os
  candidatos do grupo (`agenda_write.py:2207`); o hook `useAgendaSearch` (`lib/agenda.ts:86`) tem
  três: a busca (`AgendaSearchResults.tsx:42`), o vínculo de ensaio (`EnsaioSection.tsx:192`) e a
  tag NFC (`AssociarDialog.tsx:34`). A outra é a busca por data, `gastos_ops.search_events_by_date`
  (`app/gastos/gastos_ops.py:136-150`, sem filtro) atrás de `GET /api/gastos/eventos`, cujo hook
  `useGastosEventos` (`lib/gastos.ts:77`) serve **três** telas: Gastos Extras (`GastosExtrasPage.tsx:90`,
  `:251`), o pedido novo de figurino (`FigurinoProducaoListPage.tsx:134`) e a associação manual de
  formulário (`FormulariosAdminPage.tsx:481`). Um filtro em cada consulta tira o cancelado de todas.
- **O select de Gastos Extras guarda o vínculo atual pelo id**: o formulário de edição abre com a
  data do **gasto**, não a do evento (`GastosExtrasPage.tsx:159-160`), e a linha "Vincular evento"
  idem (`:88-113`); quando o evento ligado não está na lista daquele dia o select mostra "Sem evento
  vinculado" (`:107`, `:267`) sem desvincular — o id continua no estado. Já acontece hoje quando as
  duas datas diferem (a devolução e a multa da 1b nascem com a data do cancelamento); tirar o
  cancelado da lista faz acontecer sempre que o evento ligado for cancelado.
- **Todo vínculo formulário → evento passa por `apply_event_link`** (`formularios_ops.py:465-503`,
  "núcleo ÚNICO" desde a 298, sem nenhuma regra de cancelado — achado do plano da 4a, `4a:202-216`).
  Além dos dois caminhos que a Q2 citava (o automático por `_real_event_candidates`, `:849-859`, e a
  associação manual `link_event`, `:518-539`), há o painel "Pré-contrato" da aba Comercial, na tela
  do próprio evento (`PATCH /api/events/<id>/form-response`, `agenda_write.py:1194-1226` →
  `set_event_form_response`, `event_ops.py:1173-1206`, que só recusa formulário de **outro**
  evento), e a edição em bloco (`vincular_formulario_ao_evento`, `:542-558`). A sugestão da Home já
  recusa o cancelado (`destino_ops.py:273`).
- **Uma terceira cópia do aviso de conflito**: a disponibilidade do casting na tela Jinja do evento
  (`event_detail`, `app/calendar/routes.py:1585`; consulta em `:1675-1683`) também não filtra
  cancelado — além de `_talent_time_conflict` (`:1986`) e do gêmeo já filtrado da API
  (`event_ops.py:1292-1294`).
- **Outras listas que mostram o evento de uma coisa ligada a ele**: o histórico de formulários da
  ficha da cliente (`clientes_read.py:94-101`, `event_title` de cada formulário já ligado) e as
  avaliações recebidas e dadas na ficha do talento (`TalentDetailPage.tsx:906-955`) — avaliação de
  evento cancelado só existe se ele foi cancelado depois de acontecer (o portal recusa avaliar
  cancelado desde a 303).
- **Onde o cancelado já não aparece hoje** (nada a fazer): as tarefas da Home, os convites sem
  confirmação, as cobranças e "sem valor" e as tarefas de ensaio (`dashboard_service.py:37`, `:157`,
  `:172`, `:192`; `invite_reminders.py:91`; `cobranca_ops.py:420`); o aviso "Já na agenda neste
  dia" da calculadora (`quote_ops.py:656`); o histórico de orçamentos ligado a evento
  (`orcamento_read.py:229`); o portal inteiro (`portal_ops.py:223`, `:355`, `:913`); a lista de
  vendas (`vendas_ops.py:169`); a tabela e a cascata da DRE (`financeiro_read.py:233`).
- **A tela do cancelado já tem o seu sinal**: a caixa vermelha "Evento cancelado", com motivo,
  autor e data (`EventHeader.tsx:408-419`; a frase final, que mente, a 1b reescreve). O
  `SeloSituacao` só está montado nas três visões da agenda e na busca (`AgendaListView.tsx:59`,
  `CalendarGrid.tsx:128`, `DayTimelineView.tsx:83, :146, :150`) — com o cancelado fora delas, o
  ramo `cancelado` do selo só seria desenhado nas listas de coisas ligadas a ele.
- **A Planilha e a DRE contam o gasto pela data, ligado a evento ou não**: Gastos Extras aprovados
  por `expense_date` na cascata (`financeiro_read.py:244-247`) e na Planilha (`:692-698`). Um custo
  que não se liga ao cancelado continua no mês certo.
- **O link antigo de avaliação** entra por `/avaliar/<token>` (Jinja que só redireciona para a
  página React, `app/feedback/routes.py:20-31`) e cai em `/catalogo/avaliar/:token`
  (`frontend/apps/public/src/App.tsx:56`, `pages/AvaliarPage.tsx`), que lê e grava por
  `GET`/`POST /api/avaliar/<token>` (`feedback_write.py:45`, `:64`, sem regra de cancelado).
- **Um código de recusa já existe para "evento cancelado"**: `codigo: "cancelado"`
  (`CODIGO_CANCELADO`, `sumico_ops.py:641`, da 303), que a tela do evento já lê para recarregar
  (`EventHeader.tsx:258`); os planos da 2a e da 4b usam o mesmo nas recusas deles.

**Textos que mentem e não podem ir para a spec**: `EventHeader.tsx:417`; `navigation.tsx:494-495`;
`app/models.py:400-407` (docstring de `is_cancelled`: "não aparece na agenda nem em nenhuma
métrica"); `docs/01_SISTEMA_E_BANCO.md:221` ("sai da agenda e de **toda** métrica");
`docs/02_MAPA_DE_PAGINAS_E_UX.md:1749` ("única porta de entrada");
`EventosCancelamentosPage.tsx:34-38` (docstring: "É por aqui que se chega a um evento cancelado —
ele sumiu da agenda de propósito" e "Fila do Superadmin") e a docstring de
`api_listar_cancelamentos` (`agenda_write.py:668`, "Fila do Superadmin") [as duas acrescentadas em
02/10]. E um que é verdade hoje e deixa
de ser com este item: `docs/02:339` ("Evento cancelado nunca mostra o selo"). *[06/10, segunda
rodada: com o desenho novo, três dessas frases passam a ser verdade e uma continua — a docstring de
`_query_month_events` (`routes.py:192-194`, "segue acessível pela tela de cancelamentos e pelo link
direto": o Dia e a busca deixam de mostrar o cancelado), o "sumiu da agenda" de `EventHeader.tsx:417`
(o "não conta em nenhuma métrica" segue falso por causa do retido da 1b) e o "única porta" de
`navigation.tsx:494-495` e `docs/02:1749` (vira "a página e o card do período"); e o
`docs/02:339` continua verdade (o cancelado nunca aparece na agenda) — e continua, com a Q6 = A
(13/10).]*

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Todas pelo atalho de leitura (`sql_ro.py`, transação `READ ONLY`). O espelho tem o último
`audit_logs` em 01/10 04:54 UTC (`specs/303-…/contagem_2026-10-01.txt`).

**O fato que muda o tamanho e o verify: não existe nenhum evento cancelado no espelho.**

```sql
SELECT count(*) AS cancelados, count(*) FILTER (WHERE sale_value > 0) AS com_venda,
       count(*) FILTER (WHERE start_at >= now()) AS futuros,
       count(*) FILTER (WHERE deletion_requested_at IS NOT NULL) AS com_pedido,
       count(*) FILTER (WHERE google_missing_since IS NOT NULL) AS com_marca
  FROM calendar_events WHERE cancelled_at IS NOT NULL;
-- 0 | 0 | 0 | 0 | 0
SELECT count(*) FROM calendar_events WHERE deletion_requested_at IS NOT NULL;   -- 0 (pedidos)
SELECT count(*) FROM calendar_events WHERE google_missing_since IS NOT NULL;     -- 0 (marcados)
SELECT count(*) FROM event_logs WHERE message ILIKE '%cancel%';                  -- 0
SELECT count(*) FILTER (WHERE amount < 0) AS estornos,
       count(*) FILTER (WHERE amount < 0 AND event_id IS NOT NULL) AS com_evento
  FROM commission_payments;                                                      -- 2 | 0
SELECT count(*) FROM special_expenses
 WHERE category ILIKE '%devolu%' OR disbursement_type = 'cliente';               -- 0
```

Os dois estornos existentes não apontam para evento nenhum: nasceram de eventos **apagados** pelo
sync (o caso 1244 do plano), não de cancelamento. Bate com a recontagem de 29/09 do plano:
"Solicitar exclusão" e "Cancelar" têm **zero** uso em produção. Consequências:

- Este item desenha telas para um estado que **nunca aconteceu**. Não há card, botão nem página a
  validar com dado real: o `verify` tem de **criar** o cancelado (seção 6), e a conferência de
  tela também.
- Não há dado legado a migrar nem a reclassificar — coerente com "Migration não".
- **Recontar em produção antes do specify** (`SELECT count(*) FROM calendar_events WHERE
  cancelled_at IS NOT NULL` e o mesmo para `google_missing_since`): se a 1b subir antes desta e o
  dono cancelar os marcados da 303 pelo caminho novo, os primeiros cancelados reais existem e o
  número muda o que a página de Cancelamentos mostra no dia do deploy.

**O que as telas tocadas carregam hoje (tamanho da regressão a conferir)**

```sql
SELECT to_char(start_at,'YYYY-MM') AS mes, count(*) AS eventos, max(por_dia) AS max_por_dia
  FROM (SELECT start_at, count(*) OVER (PARTITION BY date(start_at)) AS por_dia
          FROM calendar_events
         WHERE cancelled_at IS NULL AND start_at >= '2026-08-01' AND start_at < '2027-01-01') s
 GROUP BY 1 ORDER BY 1;
-- 2026-08: 60 eventos, até 7 no mesmo dia · 2026-09: 60 / 4 · 2026-10: 60 / 7
-- 2026-11: 33 / 6 · 2026-12: 16 / 3
```

Dias com 4 a 7 eventos já estouram os 3 chips do Mês (`MAX_VISIBLE_PER_DAY`): com "Mostrar
cancelados" ligado, um cancelado no mesmo dia empurra evento vivo para o "+N" se não for ordenado
por último na célula (risco do SF-03, confirmado pelo número). *[06/10, segunda rodada; 13/10: o
risco não existe — Q6 = A, sem botão na agenda, o cancelado nunca ocupa chip.]* Os mesmos ~60
eventos por mês são o tamanho da tabela "Eventos no período" da DRE, que fica sem o cancelado
(Q6 = A).

```sql
SELECT count(*) FROM (SELECT DISTINCT talent_id FROM event_roles
                       WHERE assigned_at IS NOT NULL AND talent_id IS NOT NULL) t;   -- 184
SELECT count(DISTINCT client_id) AS clientes_com_evento, count(*) FILTER (WHERE n >= 2) AS recorrentes
  FROM (SELECT client_id, count(DISTINCT event_id) AS n FROM event_clients GROUP BY 1) c;
-- 227 | 13
SELECT (SELECT count(*) FROM calendar_events WHERE sale_value > 0 AND start_at >= now()),
       (SELECT count(*) FROM special_expenses WHERE event_id IS NOT NULL),
       (SELECT count(*) FROM nfc_tags WHERE event_id IS NOT NULL),
       (SELECT count(*) FROM event_3d_gifts),
       (SELECT count(*) FROM calendar_events WHERE parent_event_id IS NOT NULL);
-- 82 futuros com venda | 91 gastos ligados a evento | 19 tags com evento
-- 15 presentes 3D | 67 ensaios-filhos
```

*[acrescentado na revisão de negócio de 02/10]* **Quem usa as telas desta entrega, e o que a Q2 e
a Q3 alcançam hoje**

```sql
SELECT r.name, count(*) AS usuarios, count(*) FILTER (WHERE u.is_active) AS ativos
  FROM roles r JOIN user_roles ur ON ur.role_id = r.id JOIN users u ON u.id = ur.user_id
 GROUP BY r.name ORDER BY 1;
-- ARTISTA_3D 1 · CASTING 2 · COMERCIAL 3 · ENSAIO 2 · FIGURINO 5 · REVENDEDOR_EDUCAMANTO 2
-- SUPERADMIN 3 (todos ativos). FINANCEIRO e MARKETING existem em `roles` e têm ZERO usuários.
SELECT status, count(*) FROM event_3d_gifts GROUP BY 1;            -- entregue 14 · finalizado 1
SELECT count(*) FROM calendar_events e
  LEFT JOIN event_3d_gifts g ON g.event_id = e.id
  LEFT JOIN event_3d_dismissals d ON d.event_id = e.id
 WHERE e.event_type = 'SHOW' AND e.start_at >= '2026-10-01'
   AND g.id IS NULL AND d.id IS NULL;                              -- 20 (pendências de presente)
SELECT count(*), count(DISTINCT parent_event_id) FROM calendar_events
 WHERE parent_event_id IS NOT NULL AND start_at >= '2026-10-01';   -- 16 ensaios | 16 shows
```

- **Nenhum usuário tem o papel FINANCEIRO.** A página de Cancelamentos "para o Financeiro" (linha
  do item no PLANO, FR-038) abre uma porta que hoje ninguém usa: o verify e a conferência de tela
  criam o usuário descartável. "Gestor" (quem vê a DRE e os oito números do card) é, na prática,
  os 3 Superadmins; quem a Q1 alcança são os 3 usuários do Comercial. Recontar em produção.
- A Fila de Impressão 3D tem **1** presente não entregue e as pendências, **20** shows futuros
  sem presente (Q2); **16** shows futuros têm ensaio marcado (Q3) — com a resposta de 06/10 (C),
  são os ensaios que a 1b cancela junto se o show for cancelado (um ensaio por show; nenhum tem
  escalação própria).

*[crítica de completude, 02/10]* **O que a Q5 e as premissas 22 a 24 alcançam hoje**

```sql
SELECT count(DISTINCT e.id), count(*), count(*) FILTER (WHERE r.invite_status = 'pending')
  FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
 WHERE r.talent_id IS NOT NULL AND e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL;
-- 34 eventos futuros com elenco | 108 escalações | 24 convites pendentes
SELECT count(*), count(*) FILTER (WHERE p.event_id IS NOT NULL),
       count(*) FILTER (WHERE p.event_id IS NOT NULL
                          AND p.status IN ('solicitado','aprovado','em_producao','comprado')),
       count(*) FILTER (WHERE p.event_id IS NOT NULL AND e.start_at >= '2026-10-01'
                          AND p.status IN ('solicitado','aprovado','em_producao','comprado'))
  FROM figurino_producoes p LEFT JOIN calendar_events e ON e.id = p.event_id;
-- 23 pedidos de figurino | 8 ligados a evento | 4 abertos | 3 de evento futuro
SELECT count(*) FILTER (WHERE feedback_token IS NOT NULL),
       (SELECT count(*) FROM client_feedbacks) FROM calendar_events;   -- 73 links | 26 avaliações
SELECT count(*), count(*) FILTER (WHERE event_id IS NOT NULL) FROM form_responses;  -- 1576 | 220
SELECT count(DISTINCT group_leader_id), count(*),
       count(*) FILTER (WHERE start_at >= '2026-10-01')
  FROM calendar_events WHERE group_leader_id IS NOT NULL;   -- 7 grupos | 22 satélites | 2 futuros
```

Os "abertos" do figurino são os de `FIGURINO_PROD_ABERTOS` (`app/constants.py:189-194`). Nenhum
desses eventos está cancelado (o espelho não tem cancelado): são o tamanho do que **passaria** a
ganhar selo ou recusa, não um legado a tratar.

184 fichas de talento e 227 fichas de cliente mudam de payload (campo `situacao` por item) sem
mudar de número enquanto não houver cancelado — é o cenário de regressão "idêntico à `main`" da
seção 6. Os 13 "recorrentes" e os 227 "com evento" são os números que a 1b altera (contagem sem
cancelado); aqui não mudam. *[06/10, segunda rodada: a ficha do talento não ganha campo nenhum —
o cancelado sai da consulta do histórico, e com zero cancelado o payload é idêntico ao da `main`;
a da cliente ganha só `cancelamentos: {quantidade, retido}` (zero sem cancelado) para a sublinha do
total.]*

## 4. Desenho proposto

Condensa o que a pesquisa decidiu (SF-01, SF-03, SF-04, SF-07, SF-08, SF-11 em
`pesquisa/frente-agenda-telas.md`; RC-04, RC-05, RC-06, RC-10, RC-11, RC-12 em
`pesquisa/frente-comercial.md`) com as emendas da revisão adversarial já aplicadas. Onde a
pesquisa dependia de a 303 ainda não existir (nome da coluna, da constante, do componente), vale
o que a 303 gravou. **Ordem**: esta entrega sobe depois da 1b — o relatório de integração
(`pesquisa/00-integracao.md` §5) fixa 303 → dinheiro → sinalizar, e todo número de dinheiro
daqui (pago, devolvido, retido, comissão do retido, BV, imposto) é **lido** da função única do
resumo do cancelado (FR-026) que a 1b cria em `cancel_ops`; esta entrega não refaz nenhuma conta.

*[06/10, segunda rodada]* **O desenho mudou de "sinalizar em toda tela" para "o cancelado não
aparece; vê-se numa parte específica".** A pesquisa e o rascunho desenharam selo, riscado e botão
"Mostrar cancelados"; o dono trocou isso nas respostas da Q4 e da Q2, e em 13/10 tirou o botão de
todas as telas (Q6 = A) — o desenho abaixo não tem botão nem parâmetro em lugar nenhum. A regra,
em seis frases: (1) o cancelado não é item de nenhuma lista do sistema; (2) vê-se na página de
Cancelamentos, no card "Cancelamentos do período" e na tela dele, aberta por eles, por link direto
ou pelo aviso do sino; (3) nenhuma coisa nova se liga a ele — o servidor recusa as ações que o dono
listou (Q2, Q5) e as listas de escolha não o oferecem; (4) o que já estava ligado a ele continua
onde a coisa aparece, com o selo ao lado do nome do evento (premissa 28); (5) *[13/10, Q7]* a tela
dele é só para consulta — toda escrita é recusada com o código `cancelado` —, menos os dados de
venda (valores e pagamentos, inclusive de multa — *quarta rodada*: com o vendedor, os
acréscimos e os reembolsos, Q11 = C; só pelo Superadmin, Q8 = A) e os desfazer (desligar
formulário, soltar tag ou presente; *quarta rodada*: tirar o artista da escala, pelo Casting)
(Backend, item 10); (6) *[13/10, quarta rodada, Q10]* o cancelamento pede ao Casting que exclua
os escalados e os avise pelo WhatsApp — sino e pendência na Home do Casting, que somem quando a
escala esvazia (Backend, item 11).

**O cancelado tela por tela** (o que acontece com ele depois desta entrega; "hoje" = `f6ad283`):

| Onde | Hoje | Depois da 1c | Quem faz |
|---|---|---|---|
| Agenda — Mês e Lista | já some (`routes.py:204`) | continua fora; sem botão (Q6 = A) | nada |
| Agenda — Dia (React e Jinja) | aparece como evento normal | some sempre | 1c |
| Busca da agenda | aparece, com `situacao` e sem selo | some (o mesmo filtro tira o cancelado do vínculo de ensaio, da tag NFC e dos candidatos do grupo) | 1c |
| Home — tarefas, convites, cobranças, "sem valor", ensaio | já some (seção 2) | igual; a Performance deixa de contar o cancelado; o ensaio cancelado legado sai de "agendado"; *quarta rodada*: a única tarefa que o cancelado gera é a do Casting, "excluir e avisar" (linha da escala, abaixo), que some com a escala vazia | 1b; 1c (ensaio, pendência do Casting) |
| Ficha do talento — números | contam o cancelado | Eventos, Personagens, Total faturado e Último evento ignoram o cancelado (Q4) | 1c |
| Ficha do talento — histórico | lista o cancelado | não lista (Q4) | 1c |
| Ficha da cliente — lista e total | lista e soma a venda cheia | não lista; o total soma o retido (1b) com a sublinha "inclui R$ X retidos de N cancelamento(s)" | 1b (total); 1c (lista, sublinha) |
| Portal do artista | já some (agenda, convites, histórico, avaliação, lembrete); a ficha de figurino por endereço direto ainda abre | igual; a ficha de figurino por endereço direto passa a dizer "Este evento foi cancelado" *[conferência da segunda rodada]*; o artista recebe o e-mail de que a participação foi cancelada (*quarta rodada*: e a mensagem do Casting pelo WhatsApp, Q10; *quinta rodada*, Q12 = A: o e-mail do ato convive com ela, e a remoção pelo Casting não manda outro) | 1c (figurino); 1b (e-mail) |
| Listas de escolha: ensaio, tag NFC, grupo, Gastos Extras, pedido de figurino, formulário | oferecem o cancelado | não oferecem (Q2, regra geral); o vínculo que já existia aparece como valor atual | 1c |
| Fila de Impressão 3D e pendências de presente | mostram | não mostram (Q2 = B); o presente já vinculado fica no evento | 1c |
| "Dias deste orçamento" (aba Comercial do principal e Novo evento — lista nova da 3b) | não existe | o dia cancelado sai inteiro, sem linha nem link; sem "Mostrar cancelados" (nenhuma tela o tem, Q6 = A) | 3b |
| Ações na tela do cancelado: agendar ensaio, vincular presente 3D, pré-contrato, escalar, convidar, link de avaliação, pedido de figurino | aceitam | recusam com o motivo (Q2 = B, Q5 = B); desligar o formulário e soltar tag ou presente continuam livres (opção A da Q7); tirar alguém da escala fica possível para o Casting e o Superadmin (*quarta rodada, Q10*) | 1c |
| *[quarta rodada, Q10]* Escala do cancelado: o pedido "excluir e avisar" | não existe (o cancelamento não avisa o Casting; tirar da escala manda o e-mail de remoção) | sino ao Casting no ato de cancelar e a pendência "Cancelados: excluir e avisar" na Home do Casting (artista por artista, com o WhatsApp e "Tirar da escala"), que some quando a escala esvazia; o e-mail de remoção nesse caso **não sai** (*quinta rodada*, Q12 = A: o artista já recebeu o e-mail do cancelamento no ato e recebe o WhatsApp) | 1b (sino e e-mail, no ato; a condição do e-mail de remoção); 1c (pendência, tela, gate) |
| O resto da tela do cancelado (logística, observações e anexos, básico, clientes, contrato, confirmar, transporte e figurino das vagas, acessórios, checklist, aniversariante, troca de tipo *(costura de 06/10)*, "Imprimir fichas"…) | aceita | **só consulta (Q7 = A, 13/10)**: o servidor recusa com 409 `codigo: "cancelado"` e os botões somem, com o motivo | 1c (regra); 4a, 4b, 4c, 2b seguem |
| Dados de venda na tela do cancelado (valor da venda e taxa, data, forma de pagamento, parcelas, notas fiscais, comprovantes — inclusive o da multa que a cliente paga —, "Alterar devolução" e imposto) e a multa ao elenco lançada depois | aceita (comprovante e devolução, pela 1b, só o Superadmin) | **continuam editáveis (Q7, exceção do dono)**, pelas portas e pela função `pode_editar_venda_do_cancelado` da 1b; **só o Superadmin** (Q8 = A, quarta rodada); o orçamento segue travado pela 1b; *quarta rodada, Q11 = C*: entram também o vendedor (o retido e a comissão do retido passam ao novo), os acréscimos — valor, recebedor e PIX do BV (refazem as contas do cancelamento) — e os reembolsos a cobrar da cliente | 1b (portas e regra); 1c (a trava não as alcança; a tela as mostra) |
| Link de avaliação já enviado à cliente | aceita nota | diz que o evento foi cancelado e não aceita nota (Q5 = B) | 1c |
| Aviso de conflito de agenda do talento | conta o cancelado | ignora (API e as duas cópias Jinja) | 1c |
| Lista de vendas (Dashboard Comercial) | já some | continua fora, sem botão (Q6 = A); acima dela, o card | 1c (card) |
| Total vendido e Comissão prevista | contam a venda cheia no mês do evento | somam o retido e a comissão do retido no mês do cancelamento, com a sublinha | 1b |
| DRE — tabela "Eventos no período" | já some | continua fora, sem botão (Q6 = A); acima dela, o card | 1c (card) |
| DRE — cascata | a devolução vira −600 | o retido entra no mês do cancelamento, numa linha própria; a devolução sai dos gastos | 1b |
| Planilha de Pagamentos e Comissões | — | o evento não é linha; aparecem os pagamentos que ele gerou (devolução e multa ao elenco no mês do cancelamento; comissão do retido e BV proporcional na data original), cada um pelo rótulo dele | 1b |
| Card "Cancelamentos do período" (DRE e Dashboard Comercial) | não existe | os cancelados do mês, com os números (seis para a vendedora, Q1 = B; oito para Superadmin e Financeiro) e link para cada evento; para quem abre a página, link para ela já filtrada no mês | 1c (dados: 1b) |
| Página de Cancelamentos | só Superadmin; 200 mais recentes | **a parte específica**: Superadmin e Financeiro, filtros por mês, situação da devolução e nome, colunas de dinheiro | 1c (resumo: 1b) |
| Tela do próprio cancelado | caixa vermelha "Evento cancelado", com motivo e autor para todos | igual (frase final reescrita pela 1b); abre pela página, pelo card, por link e pelo sino; motivo e autor só para Comercial, Financeiro e Superadmin — os outros veem "Evento cancelado em DD/MM" (**Q9 = A**, quarta rodada) | 1b (texto); 1c (Q9) |
| Coisas já ligadas ao cancelado: gasto, tag NFC, pedido de figurino, formulário | o nome do evento aparece sem marca | o nome do evento leva o selo "Cancelado" onde a coisa aparece | 1c |
| Painel "Grupo comercial" (aba Comercial do principal **vivo**) *[conferência da segunda rodada]* | lista o dia cancelado como dia normal | não lista o dia cancelado (nem o antigo 1º dia que passou a venda, 1b-Q5 = B); o dia continua no grupo, no banco, pela 1b; o rótulo "(N eventos)" conta só os vivos. Na tela do principal **cancelado** (a venda inteira caiu, todos os dias com ele) o painel é parte da tela do próprio cancelado e lista os dias que caíram junto | 1c |

**O dinheiro fica certo sem listar o evento (D30).** Os totais não são somas das linhas das
tabelas: a 1b soma o retido direto do conjunto dos cancelados do período, por `cancelled_at`
(`cancelados_do_periodo`, a "fonte única" do plano da 1b, `1b:555-559`). Na DRE,
`_compute_drg(…, cancelamentos=)` acrescenta à Receita Bruta o retido, aos impostos o imposto
informado, ao custo o BV e às comissões a comissão do retido, em Realizado e Total, e a tela mostra
"↳ Retido de cancelamentos" abaixo da Receita Bruta, a barra na Receita por Tipo e o retido na
Tendência (`1b:703-721`, `:974-977`); a devolução do cancelado deixa de ser gasto
(`gastos_extras_do_periodo`, `1b:709-711`). No Dashboard Comercial, `build_kpis(…, cancelados=)`
soma o retido ao Total vendido e a comissão do retido à Comissão prevista, com a sublinha "inclui
R$ X retidos de N cancelamento(s)" (`1b:722-724`, `:978-979`). A tabela "Eventos no período" e a
lista de vendas já não têm o cancelado hoje e continuam sem ele; nenhuma das duas tem linha de
total (`FinanceiroDashboardPage.tsx:691-700`, `VendasPipelinePage.tsx:339` é só o contador), então
nada na tela soma as linhas contra a cascata. Quem confere à mão soma a tabela **mais** o retido do
card — que mostra o mesmo número da linha "Retido de cancelamentos", porque lê a mesma função (o
verify prova: seção 6, cenário 40). É o custo da Q6 = A, que o dono escolheu em 13/10.

### Backend

**Reusar** (Princípio I): `CalendarEvent.situacao` (`app/models.py:426-439`) nos serializadores
das coisas ligadas ao cancelado (premissa 28); o filtro `cancelled_at IS NULL` que a Home, o
portal e a lista de vendas já usam (seção 2); a função do resumo do cancelado da 1b, em lote, para
a página de Cancelamentos e o card; `codigo: "cancelado"` (`sumico_ops.py:641`) em toda recusa.
*[06/10, segunda rodada: saíram do reuso o `serialize_event_summary` levando o cancelado às
visões, a leitura `in ("1", "true", "sim")` do `incluir_loja_virtual` para um parâmetro novo — não
volta: Q6 = A, 13/10 — e o "`search_events` sem mudança": ela ganha o filtro.]*

1. **Agenda e busca** *[reescrito em 06/10, segunda rodada]* — `_query_month_events`
   (`app/calendar/routes.py:186-213`) e `build_agenda_month` (`app/api/agenda_read.py:128-137`) não
   mudam: o Mês e a Lista já escondem o cancelado (`:204`), e a docstring `:192-194` passa a ser
   verdade. O Dia (`app/api/agenda.py:80-99`) ganha `cancelled_at IS NULL`, **sempre**, sem
   parâmetro — **muda de comportamento**: hoje mostra o cancelado. A busca
   (`event_ops.search_events`, `:1500-1558`) ganha o mesmo filtro, **sempre** — e com ele o
   cancelado some, de uma vez, dos três seletores que leem a busca (vínculo de ensaio, tag NFC,
   candidatos do grupo; seção 2) e deixa de ocupar vaga no limite de 30 resultados. Nenhum
   parâmetro devolve o cancelado à agenda nem à busca: quem precisa dele vai à página de
   Cancelamentos (Q6 = A, 13/10: "não deve ser mostrado na agenda").
2. **Página de Cancelamentos** — gate novo `_can_read_cancelamentos()` = SUPERADMIN ou FINANCEIRO
   pelo papel real, ao lado de `_can_delete` (`app/api/agenda_write.py:85-89`, que fica intocado:
   ampliar `_CAN_DELETE` daria ao Financeiro o poder de excluir). `listar_cancelamentos(*,
   mes=None, estado_devolucao=None)` (`app/calendar/cancel_ops.py:344`): com `mes`, filtra
   `cancelled_at` no mês (horário de São Paulo, como é gravado) e **não** limita; sem `mes`, mantém
   os 200 mais recentes e diz que o total é "dos listados". O filtro de estado entra na consulta
   (EXISTS sobre `SpecialExpense` da categoria devolução + `event_id`), antes do limite. O
   `_devolucao` de `:361-371` sai: cada cancelado traz **todas** as devoluções e os números do
   resumo da 1b, em lote (lição da 300: nada de uma consulta por linha). *[06/10, segunda rodada]*
   É a "parte específica" da resposta da Q4 — o único lugar com a lista inteira dos cancelados,
   agora que a busca da agenda não os acha; a busca por nome é da tela, sobre a lista carregada
   (Frontend, item 5; premissa 30), sem parâmetro novo.
3. **Card do Dashboard Comercial** *[reescrito em 06/10, segunda rodada]* — `GET
   /api/vendas/pipeline` ganha a chave `cancelamentos`, sempre presente (`quantidade: 0` sem
   cancelado), com os cancelados **do mês do cancelamento** (D33) no escopo que o servidor já decide
   (`_resolve_vendas_scope`, `financeiro_read.py:82-107`: a vendedora só os dela). O bloco sai de
   `cancelados_do_periodo` da 1b, com os mesmos números que ela já soma no Total vendido (uma
   função só — divergência 3 da seção 9); a 1c só monta a lista e retira `imposto` e
   `efeito_resultado` para quem não é Superadmin nem Financeiro (**Q1 = B**: a vendedora recebe seis
   números — quantidade, pago, devolvido e o que falta devolver, retido, comissão do retido e BV). A
   comissão do card segue a regra do KPI (`vendas_ops.py:284-290`: beneficiário = alvo, ou todos
   para quem filtra vendedor), para card e KPI não divergirem num EDU vendido por Comercial. A lista
   de vendas **não muda**: o cancelado já está fora (`list_closed_sales`, `vendas_ops.py:169`) e
   continua, sem botão nem parâmetro (Q6 = A, 13/10) — `serialize_sale` e `event_payment_status`
   não são tocados por esta entrega.
4. **Card da DRE** *[reescrito em 06/10, segunda rodada]* — o card lê `paineis.cancelamentos`, que a
   1b já manda sempre ("é o dado do card da 1c", `1b:905`), com os oito números para Superadmin e
   Financeiro (os únicos que abrem a DRE). A tabela "Eventos no período"
   (`financeiro_read.py:397-420`) **não muda** — o cancelado já está fora (`:233`) — e a cascata
   também não: o retido já entrou nela pela 1b (FR-027; ver "O dinheiro fica certo", acima). A DRE
   antiga (Jinja) **não** ganha card. Sem botão nem parâmetro na tabela (Q6 = A, 13/10).
5. **Fichas e Gastos Extras** *[reescrito em 06/10, segunda rodada]* — **Talento (Q4 = A e o
   histórico)**: a consulta do histórico (`talent_ops.py:225-235`, `hist_q`) ganha
   `CalendarEvent.cancelled_at.is_(None)`; como os quatro números saem da mesma lista
   (`:286-316`), `total_events`, `total_earned`, `characters_done` e `last_event` passam a ignorar
   o cancelado junto com os itens — uma linha, nenhum campo novo (sai o `history.items[].situacao`
   do desenho anterior). **Cliente**: `get_client_detail` (`client_ops.py:132-159`) devolve na lista
   só os eventos vivos (`events` e `event_count`, `clientes_read.py:81-91`) e, à parte, a quantidade
   e o retido dos cancelados da cliente, lidos do resumo da 1b em lote — chave `cancelamentos:
   {quantidade, retido}`, para a tela explicar o total que a 1b passa a somar com o retido (sai o
   `events[].situacao`). **Gastos Extras**: o gasto já ligado ao cancelado (a devolução e a multa ao
   elenco que a 1b cria, ou um custo de antes do cancelamento) continua na lista com o nome do
   evento e o selo — lido do campo que a 1b já põe em `_expense_dict` (`event_cancelled?`,
   `1b:902`), sem um segundo campo daqui (divergência 6). O seletor por data
   (`gastos_ops.search_events_by_date`, `:136-150`) ganha `cancelled_at IS NULL` e deixa de
   oferecer o cancelado a Gastos Extras, ao pedido novo de figurino e à associação manual de
   formulário (seção 2) — **não é recusa**: ligar gasto a evento cancelado continua válido no
   servidor (a 1b liga ali a devolução e a multa); só não é oferecido como escolha (premissa 29).
6. **Seletores** *[reescrito em 06/10, segunda rodada — a Q2 mandou o cancelado sair das listas
   de escolha, não aparecer nelas bloqueado]* — duas camadas. **Lista**: o cancelado não é
   oferecido — o filtro de `search_events` (item 1) o tira do vínculo de ensaio, da tag NFC e dos
   candidatos do grupo, e o de `search_events_by_date` (item 5) o tira de Gastos Extras, do pedido
   novo de figurino e da associação manual de formulário; sai do desenho o `blocked_reason: "evento
   cancelado"` e o `situacao` por candidato em `grupo/candidatos` (`agenda_write.py:2181-2223`
   fica como está). **Servidor** (Princípio XIII: bundle velho, aba aberta antes do cancelamento ou
   chamada direta passam pela lista), regra no núcleo, endpoint só traduz (Princípio III, emenda do
   SF-08), com `codigo: "cancelado"` (premissa 31):
   `link_ensaio_to_show` (`app/calendar/event_ops.py:1721`) levanta `EnsaioValidationError
   ("parent_event_id", "Este evento foi cancelado — não dá para vincular um ensaio a ele.")` antes
   de gravar, e o endpoint `:2074-2095` traduz em 400 com `fields`, como os vizinhos; a rota Jinja
   `routes.py:2692` ganha a mesma checagem de uma linha com `flash` (ela não chama o núcleo).
   `nfc_ops.update_tag` (`:289-315`) recusa `event_id` de evento cancelado **só quando é vínculo
   novo** (`tag.event_id != event.id` — reenviar o mesmo id não pode falhar: a tag de um evento
   que foi cancelado depois continua editável e não é desvinculada sozinha; `event_id: null`
   continua desassociando, `:309-310`).
   `group_ops.validar_agrupamento` (`:116-139`) recusa principal ou satélite cancelado — **pela
   1b**, que a pôs no núcleo dela para proteger o dinheiro congelado (`1b:1914-1917`); a 1c conta
   com ela e só confere no verify. A 1c não mexe em desagrupar — hoje o
   cancelamento do líder exige desagrupar antes (`cancel_ops.py:289-292`); *[06/10, 1b-Q1 = C]*
   com a 1b, cancelar o principal cancela todos os dias juntos e um dia sai sozinho, sem
   desagrupar, e por isso a 1b passa a **recusar** desagrupar dia cancelado (409; o dia cancelado
   fica no grupo de propósito, com a devolução dele — plano da 1b, seção 4, e cenário 40 dela);
   desagrupar dia vivo continua livre. *[corrigido na conferência de 06/10: antes dizia
   "Desagrupar continua livre" também para o cancelado.]* Evento **marcado** não é bloqueado em
   nenhum dos três e continua aparecendo nas listas — só leva o selo dele ("Sumiu do Google").
7. **Gêmeos Jinja** — `/vendas/`: uma linha em `app/financeiro/routes.py:1445` (`events_q` ganha
   `CalendarEvent.cancelled_at.is_(None)`); o plano da 1b também a lista (`1b:727`) — fica com quem
   subir primeiro (a 1b), e a 1c só confere. Template intocado; nada movido
   (`docs/decisoes/PARADA_REMOCAO_JINJA.md`). *[acrescentado em 02/10; firmado em 06/10, segunda rodada]* O
   **Dia Jinja** (`agenda_day`, `app/calendar/routes.py:534-539`) é o gêmeo da consulta que o item 1
   corrige na API: ganha o mesmo filtro de uma linha — com a regra "o cancelado não aparece em
   nenhuma visão do calendário", deixar a cópia mostrando não é mais opção de plano. E a
   disponibilidade do casting na tela Jinja do evento (`event_detail`, `routes.py:1675-1683`)
   ganha o filtro de uma linha da premissa 23. Nenhum dos três ganha tela, botão ou template novo.
8. *[acrescentado na revisão de negócio de 02/10]* **O que depende das respostas da seção 7 e do
   que virou premissa**:
   - **Q2 = B (respondida em 06/10, segunda rodada)** — `list_pending_events`
     (`impressoes3d_ops.py:448`) e `list_print_queue` (`:413`) filtram `cancelled_at IS NULL` (o
     presente já vinculado fica no evento, só sai da fila); "Agendar ensaio" (`create_ensaio`,
     `event_ops.py:1625`, que escreve no Google em `:1648`) e "Vincular presente 3D"
     (`add_event_gift`, `impressoes3d_ops.py:319`) recusam evento cancelado no núcleo, com o
     motivo, antes de qualquer escrita, e a tela do cancelado mostra a recusa; e o formulário de
     pré-contrato deixa de se ligar a cancelado — `_real_event_candidates`
     (`formularios_ops.py:849`) filtra `cancelled_at IS NULL` (o automático nunca chega a ele) e a
     recusa mora em `apply_event_link` (`:465-503`), o núcleo único de todo vínculo: cobre a
     associação manual de `/formularios` (`link_event`, `:518`), o painel "Pré-contrato" da tela do
     evento (`PATCH /api/events/<id>/form-response`, `agenda_write.py:1194-1226`, que hoje só
     traduz `FormularioJaTemDestino` e passa a traduzir a recusa nova) e a edição em bloco
     (`vincular_formulario_ao_evento`, `:542`) — três caminhos com uma regra, como o caminho da 298
     já faz (`destino_ops.py:273`). Desligar o formulário de um cancelado continua livre (ele volta
     à fila). A dívida 74 do `docs/05` é quitada. *[A versão anterior citava só `link_event`; o
     painel "Pré-contrato" e a edição em bloco ficariam aceitando — achado no plano da 4a, seção
     2.]*
   - **Q3 = C (respondida em 06/10)** — cancelar o ensaio junto com o show, tirá-lo da agenda e do
     Google e avisar quem o marcou e os artistas escalados é trabalho da **1b**, no ato de cancelar
     (seção 9). *[costura da sétima rodada, 13/10]* Com o ensaio que serve a mais de um evento (2b-Q7
     = B, Q14 = A, Q15 = B), a regra passa a ser "o ensaio cai quando cai o **último** evento a que
     ele serve; o cancelado só sai da ligação". Quem constrói o quê, dito igual na 1b e na 2b: a
     **1b** (noite 2) constrói "todo ensaio vivo do cancelado é cancelado" — exato até a noite 7,
     porque sem a tabela de ligação nenhum ensaio serve a dois eventos —; a **1c** (noite 3, aqui)
     fica como está: recusa marcar e vincular ensaio a cancelado e tira o cancelado das listas; a
     **2b** (noite 7) cria a ligação, reusa as recusas e o filtro daqui sem mudar, e troca na 1b a
     chamada (`ensaios_so_deste`), a passagem da origem e a condição do sino. Nada daqui é
     reescrito, e continua não havendo ensaio cancelado guardado para riscar: o compartilhado que
     continua sai da lista do cancelado (perde a ligação) e segue vivo para os outros. *[corrigido na conferência de 06/10]* A opção que o dono escolheu diz "sai da
     agenda e do Google Agenda no mesmo ato", e a pergunta dizia que a C repetiria a 239, que
     **apaga** os ensaios; no sistema, "Cancelar ensaio" é apagar (seção 2). É como a 1b
     desenhou: o ensaio sai do banco e do Google, e cancelar um ENSAIO sozinho passa a ser recusado
     (409 `ensaio`). Sai daqui o que a opção B pedia (a situação do show no resumo do ensaio e em
     `ensaio_pai`, o aviso "Show cancelado" na agenda e no painel do ensaio) **e** não há ensaio
     cancelado guardado para riscar: a lista de ensaios do show, a página de Cancelamentos, o card
     e as listas não ganham desenho de ensaio cancelado (premissa 27). Sobra só o ensaio
     cancelado **sozinho antes da 1b**, pelo `POST …/cancelar` de hoje, que aceita ENSAIO
     (`agenda_write.py:551`) — zero no espelho, recontar em produção (seção 10):
     - agenda (Mês, Lista, Dia), busca e página de Cancelamentos: nada a mais — ele é um
       cancelado como outro qualquer (fora da agenda e da busca, na página de Cancelamentos)
       *[06/10, segunda rodada: dizia "selo, fora por padrão, de volta com 'Mostrar
       cancelados'"]*;
     - tela do show e Home da equipe de Ensaio: `ensaios[]` (`agenda_read.py:789-798`) e o
       "agendado"/"falta agendar" (`dashboard_service.py:163-164`) passam a ignorar ensaio
       cancelado — uma linha cada, como o portal (`portal_ops.py:223`) e os órfãos da Home (`:172`)
       já fazem —, para ele não aparecer como ensaio normal nem contar como "agendado". Se a
       recontagem der zero, os dois filtros são só proteção (o plan pode mandá-los ao `docs/05`);
     - card e linhas canceladas da lista de vendas e da DRE: ensaio não tem venda nem comprovante,
       e `cancelados_do_periodo` da 1b só conta cancelado com venda ou pago (premissa da 1b, seção
       8 dela); ENSAIO também já está fora de `list_closed_sales` (`vendas_ops.py:168`) e da DRE
       (`financeiro_read.py:230`) — conferir no plan, depois do merge da 1b;
     - fichas e portal: nada — o ensaio não tem escalação própria (zero `event_roles`) e o portal
       já ignora ensaio cancelado (`portal_ops.py:223`).
   - **Premissa 20** — `serialize_tag` (`nfc_ops.py:341-368`) manda `situacao` no evento resumido
     da tag (`lib/nfc.ts:66`) e a tela `/3d/tags` desenha o selo onde mostra o evento da tag.
     *[06/10, segunda rodada: continua — a tag é uma coisa viva ligada ao cancelado, premissa 28;
     o seletor da tag, este não oferece mais o cancelado.]*
   - **Premissa 24** — `formularios_admin_read.py:89` e o histórico de formulários da ficha da
     cliente (`clientes_read.py:94-101`) mandam `event_situacao` ao lado de `event_title`;
     `producao_ops.py:553` idem no pedido de figurino. São as listas de coisas ligadas ao
     cancelado que ganham o selo.
9. *[crítica de completude, 02/10]* **Cenários que o desenho não fechava** (cada um vira requisito
   ou caso de borda na spec):
   - **Erro** — `devolucao` fora do vocabulário → **400** com `fields.devolucao`, como o `mes`
     inválido; `incluir_cancelados` não existe (Q6 = A) e é ignorado em qualquer endpoint, com
     qualquer valor. Cancelado cujo resumo a 1b não consegue montar (cancelado pela regra velha,
     sem a linha de congelamento) não derruba a lista: vem com o que a 224 gravou e os números
     novos nulos — conferir no plan o que a 1b devolve nesse caso (hoje zero no espelho; a
     recontagem pré-deploy diz se existe algum).
   - **Vazio** — ver Frontend, item 9.
   - **Devoluções em estados diferentes no mesmo evento** (a 1b permite alterar a devolução): o
     filtro é `EXISTS`, então o evento aparece em **cada** estado que tem; `sem` é `NOT EXISTS`. O
     `total_retido` soma por evento, nunca por devolução.
   - **Universo do card** — é o de `cancelados_do_periodo`
     da 1b, sem recorte próprio: o cancelado com tudo devolvido (retido 0) **é** item do card
     ("retido R$ 0,00 de R$ X") e conta na `quantidade`; o satélite e o evento sem venda
     cancelados seguem o que a 1b devolver (1b-Q1, respondida C em 06/10) — premissa 22. O ensaio nunca entra: o do show cancelado sai
     do banco com ele (item 8, Q3 = C), e o cancelado sozinho antes da 1b não tem venda nem pago.
   - **Grupo** *[corrigido na conferência da segunda rodada, 06/10 — dizia "`_group_block` manda
     `situacao` em cada item de `satellites[]`", o dia cancelado aparecendo marcado no painel]* —
     no principal **vivo**, `_group_block` deixa de pôr o dia cancelado em `satellites[]` (uma
     condição na compreensão, `agenda_read.py:617-623`; shape inalterado, nenhum campo novo) — o
     dia continua no grupo, no banco, como a 1b precisa; no principal cancelado (tela do próprio
     cancelado, a venda inteira caiu) a lista fica como está. O rótulo "(N eventos)" da lista de
     vendas e da DRE passa a contar só os vivos, como a Home (`cobranca_ops.py:175-177`) — premissa
     22.
   - **Conflito de agenda** — `_talent_time_conflict` (`app/calendar/routes.py:1986`) ganha
     `cancelled_at IS NULL`, como o gêmeo `event_ops.py:1292-1294`; uma linha, vale para a API e
     para o Jinja — premissa 23. *[06/10, segunda rodada]* E a terceira cópia, a disponibilidade
     do casting no `event_detail` Jinja (`routes.py:1675-1683`), também (item 7).
   - **Concorrência** — as recusas leem o evento na mesma requisição que grava, sem
     `with_for_update`: se o cancelamento commita entre a leitura e a escrita, o vínculo passa. É
     aceito — o resultado é o estado que a premissa 21 já trata ("já estava ligado"), e a coisa
     ligada mostra o selo na leitura seguinte. Duas pessoas com a mesma lista aberta: quem clica
     depois do cancelamento recebe a recusa do servidor, com o motivo, e a lista se refaz sem o
     cancelado. *[06/10, Q3 = C]* No vínculo de
     ensaio a corrida tem um efeito a mais: o ensaio ligado depois que a 1b já tirou os do show
     fica **vivo**, preso a um show cancelado, fora da regra da Q3 — janela de uma requisição;
     aparece na lista de ensaios da tela do show (cancelado) e a equipe de Ensaio o apaga à mão.
   - **Evento no passado** — cancelar depois da data não muda regra: some da agenda do dia
     original e entra no card e na página pelo mês do cancelamento (sem botão que o traga de volta
     à agenda, à lista de vendas ou à DRE — Q6 = A).
   - **Evento que veio do Google** — nada aqui lê ou escreve no Google; o cancelado cuja remoção
     falhou no Google (aviso da 224) continua lá e continua escondido aqui, com o link nulo.
   - **Q2 = B, gêmeo Jinja** — `routes.create_ensaio` (`:2518-2585`) ganha a mesma recusa
     com `flash`, antes do `insert_event` (`:2566`): ele não chama o núcleo.
   - **Q5 = B (respondida em 06/10, segunda rodada)** — recusa no núcleo, com o motivo:
     `casting_ops.assign_role` e `add_role` (`casting_ops.py:61, :414` — só quando entra
     talento novo; tirar alguém fica fora desta recusa — *quarta rodada, Q10*: no cancelado,
     tirar da escala é livre para o Casting e o Superadmin, item 11), `send_invite` e `convidar_recem_escalados`
     (`:494, :518`); `event_ops.ensure_feedback_token` (o endpoint `:2124` traduz) e
     `feedback_write.py:45, :64` (a página pública diz "este evento foi cancelado" em vez de
     aceitar a nota); `producao_ops._resolver_evento` (`:595`) só em vínculo novo. O que a 1b
     reserva ao Superadmin (comprovante, devolução — D36) não entra na recusa.
   - **O evento com pedido de cancelamento pendente não é cancelado** *[06/10, segunda rodada —
     ponto do plano da 2a]*: toda recusa e todo filtro desta entrega olham **só** `cancelled_at`,
     nunca `deletion_requested_at`. O evento com pedido continua em tudo — agenda, busca, listas
     de escolha, filas, fichas — e aceita escalar, convidar, link de avaliação, pedido de figurino,
     ensaio, presente e formulário até o Superadmin decidir; a tela dele não cai na trava do item
     10 (Q7), que também olha só `cancelled_at`. *[13/10 — 2a-Q4 = C e 2a-Q6 = C]* A 2a acrescenta
     o selo "Cancelamento pedido" na agenda (o ramo `exclusao_solicitada` do `SeloSituacao`, dela —
     premissa 4) e "Evento em confirmação" no portal, e mostra motivo e autor só a Comercial,
     Financeiro e Superadmin; nada disso passa por aqui, e nada daqui esconde o selo. Cenário de
     controle no verify (seção 6, Q2, Q5 e Q7).
10. *[06/10, segunda rodada; reescrito em 13/10 — Q7 = A, com os dados de venda editáveis]* **A
    tela do cancelado só para consulta, menos os dados de venda.** Três peças:
    - **A trava** — uma função no núcleo (`exigir_evento_vivo(event)`, nome a fixar no plan, em
      `event_ops`) que levanta a recusa com `codigo: "cancelado"` e a frase "Este evento foi
      cancelado — a tela fica só para consulta." quando `cancelled_at` está preenchido (só ele:
      o pedido pendente da 2a não trava nada, premissa 31). O endpoint traduz em **409**, como
      as recusas da Q2 e da Q5. Chamada por toda escrita da tela que não seja dado de venda nem
      desfazer (lista abaixo), pelas escritas novas da 4a, da 4b e da 4c, pela troca de tipo da
      2b e por "Imprimir fichas" (`print_event_figurinos`, `app/figurino/routes.py:36-63`, view
      Jinja que hoje imprime o cancelado — recusa com `flash` e volta). No **Jinja**, o
      dispatcher da tela do evento (`event_detail`, `app/calendar/routes.py:1604-1617`, que
      despacha o `_EVENT_ACTIONS` de `:1555-1580`) ganha uma checagem só, antes do `handler`: no
      cancelado, ação que a 1b não gateia como venda → `flash` com o motivo e volta; as de venda
      (`update_comercial`/`update_sale` e as de comprovante) seguem para a função da 1b; o
      desfazer pelo Jinja fica de fora (a tela React o faz).
    - **A exceção dos dados de venda é da 1b, não uma lista daqui** *[13/10 — recado da 1b pelo
      coordenador]*. A 1b passa a ter **uma** função, `pode_editar_venda_do_cancelado` (núcleo), e
      a flag `can_edit_venda_cancelado` no detalhe; ela segue a D36 — só o Superadmin —, e a
      **Q8 = A** (quarta rodada, "Superadmin apenas") a firmou. Toda porta de venda da 1b chama essa função no
      cancelado e recusa quem não pode com **409** `codigo: "cancelado"` (o molde da 409 que ela
      já dá ao comprovante de quem não é Superadmin). A trava da 1c **não** mantém lista própria de
      endpoints liberados: ela não é chamada nas portas que a 1b gateia por essa função, e a tela
      libera os painéis de venda pela flag da 1b. Os números continuam saindo da 1b: comprovante e
      devolução recalculam retido, comissão e BV (`reaplicar_cancelado`, `alterar_devolucao`,
      D36), e valor da venda e taxa, mudados depois, **recongelam** o cancelamento (desenho da 1b).
      *[Quarta rodada, Q11 = C]* Pela mesma função passam também o vendedor (o retido e a comissão
      do retido vão ao novo vendedor), os acréscimos — valor, recebedor e PIX do BV, no `PUT
      …/acrescimos` (mudar acréscimo refaz as contas do cancelamento) — e os reembolsos a cobrar da
      cliente (lançar, com o comprovante do gasto, e marcar como cobrado); as regras de recálculo
      são da 1b.
    - **As permissões da tela** — `serialize_event_detail` (`agenda_read.py:694`, que monta as
      flags por `_role_flags`, `:155-204`, sem olhar o evento) passa a desligar no cancelado
      `can_edit_event`, `can_edit_core`, `can_confirm`, `can_group` e `can_manage_3d`, e manda
      `somente_consulta: true`; os painéis de venda leem a `can_edit_venda_cancelado` da 1b. Com
      isso a tela esconde o que grava em vez de mostrar e recusar; cada painel com desfazer mostra
      só o desfazer (o "Tirar da escala" do cancelado sai pela `show_casting`, que já é Casting ou
      Superadmin — nenhuma flag nova, item 11). *[Quarta rodada, Q9 = A]* No mesmo
      serializador, `cancellation_reason` e `cancelled_by` (`agenda_read.py:728-730`) só saem
      preenchidos com a `show_comercial` (`:172`: Comercial, Financeiro e Superadmin — a flag que
      a 2a usa para o motivo do pedido); os outros papéis recebem os dois nulos e a caixa diz só
      "Evento cancelado em DD/MM" (`cancelled_at` continua para todos). Com o "Ver como" do
      Superadmin, a flag segue a impersonação, como as outras (`_role_flags`, `:155-161`).

    **O que fica livre e o que trava no cancelado** (rotas de `app/api/agenda_write.py` em
    `f6ad283`; o que é "dado de venda" é o que a 1b gateia — a coluna do meio só registra o que
    ela informou em 13/10):

    | Fica livre | De quem é a regra | Gate no cancelado |
    |---|---|---|
    | comprovantes `POST …/payments`, `PATCH`/`DELETE /payments/<id>` (`:1608`, `:1639`, `:1664`) — **inclusive o da multa contratual que a cliente paga** | 1b; sobe o retido e a comissão (D14 + D36) | `pode_editar_venda_do_cancelado` — só o Superadmin (Q8 = A) |
    | `PATCH …/devolucao` (novo, da 1b — devolução e imposto) | 1b (D36) | idem |
    | `PATCH …/comercial` (`:1109`) — valor da venda e taxa (recongelam), data, forma de pagamento, parcelas, nota e, *quarta rodada, Q11 = C*, **o vendedor** (o retido e a comissão do retido passam ao novo; o canal continua só leitura, 6a-Q9 = A) | 1b | idem (no vivo, o gate de hoje, `_can_create_event`) |
    | `PUT …/parcelas` (`:1505`) e notas fiscais `POST/PATCH/DELETE …/invoices` (`:1366`, `:1401`, `:1439`) — a nota do retido que a 1b põe "a emitir" | 1b | idem |
    | *[quarta rodada, Q11 = C]* `PUT …/acrescimos` (`:1465`; recebedor e PIX do BV em `:1473`) — valor, recebedor e PIX; mudar valor refaz as contas do cancelamento | 1b | idem |
    | *[quarta rodada, Q11 = C]* reembolsos a cobrar da cliente — `POST …/reimbursements`, `…/collect`, `DELETE` (`:1684`, `:1720`, `:1760`) | 1b | idem |
    | multa ao elenco paga depois do cancelamento — `POST …/multas`, **endpoint novo da 1b** (o mesmo núcleo da multa do ato); *quarta rodada*: a lista é a de quem estava escalado no ato, não a vaga de hoje (item 11) | 1b | idem; corrigir e pagar: Gastos Extras e Planilha, como hoje |
    | desfazer: desligar o formulário (`PATCH …/form-response` com nulo, `:1194`), soltar presente 3D e tag NFC — os três que a opção A da Q7 deixa livres e servem para reaproveitar em outro evento | 1c (texto da opção A escolhida) | gates de hoje |
    | *[quarta rodada, Q10]* tirar o talento da vaga (`POST /roles/<id>/assign` sem talento, `:133`) — o "excluir" do pedido ao Casting (item 11); a vaga fica, vazia; o e-mail de remoção que sai hoje (`casting_ops.py:150-161`) **não sai** no cancelado (*quinta rodada*, Q12 = A; a condição é da 1b) | 1c (Q10: "pede para o casting excluir") | `_can_casting` (Casting e Superadmin, `agenda_write.py:56-60` — o gate de remover vaga, `:200`), não o `_can_edit_event` de hoje (`:49-53`, que deixa também Figurino, Comercial e Financeiro); com talento, cachê ou transporte no corpo → 409 da trava |

    | Trava (409 `cancelado`) | Observação |
    |---|---|
    | `PATCH /events/<id>` e `…/basico` (`:973`, `:1054`), `…/confirm` (`:356`), `…/logistics` (`:372`), observações e anexos (`POST …/observations`, `DELETE /observations/<id>`, `:403`, `:467`) | "de resto melhor não dar para mexer" — a C da Q7 (anotações livres) não foi escolhida |
    | `PUT …/clients` (`:1171`) e contratos (`:1540`, `:1570`, `:1589`) | não são valor nem pagamento (premissa 33) |
    | vagas: escalar e convidar (Q5), trocar o cachê ou o transporte de quem fica (`…/assign` com talento), `…/transporte` (`:253`, `:292`), figurino feito e ficha (`:232`, `:1828`, `:1855`), dispensar/restaurar (`:317`, `:336`), status do cachê (`:1804`); *[revisão de fidelidade, 13/10]* remover vaga (`DELETE /roles/<id>`, `:193`) — não estava entre os livres da opção A; "de resto melhor não dar para mexer"; *quarta rodada*: o "excluir" do dono é tirar o artista, não apagar a vaga (premissa 37) | o cachê de cancelado sai da Planilha (1b); o que se paga ao elenco é a multa, lançada pela lista do ato (item 11) |
    | `…/travel-estimate` (`:1875`), materiais (`:1907`, `:1949`), `…/presenca` (`:2098`), ensaio (Q2), presente novo (Q2), formulário novo (Q2), `…/feedback-link` (Q5), renomear grupo (`PATCH …/grupo`, `:2342`) | — |
    | `PATCH …/orcamento` (`:1229`) | travado **pela 1b** (orçamento congelado no ato) — premissa 34; *[quarta rodada, Q11 = C]* o vendedor e os acréscimos saíram desta linha: são dados de venda (tabela "Fica livre") |
    | agrupar e desagrupar (`:2226`, `:2292`, `:2316`) | já recusados **pela 1b** |
    | 4a (conferência do aniversariante), 4b (checklist), 4c (ficha de acessórios e `print-event`), 2b (troca de tipo), "Imprimir fichas" | regra única; os planos deles seguem (seção 9) |

    A lista é desta base; rota nova que escreve num evento existente entra na trava por padrão, e
    só fica livre se a 1b a gatear por `pode_editar_venda_do_cancelado` — o plan confere as
    linhas depois do merge da 1b.
11. *[13/10, quarta rodada — Q10, fluxo novo]* **O pedido ao Casting: "exclua os escalados e
    avise pelo WhatsApp".** "Quando cancelado, pede para o casting excluir e avisar por WhatsApp
    para a pessoa que o evento foi cancelado." Reaproveita o sino da 272 e a lista "quem ainda não
    confirmou" da 231; nenhuma tabela, nenhum endpoint novo. Quatro peças:
    - **O sino, no ato de cancelar (da 1b — recado, seção 9).** `kind` novo no catálogo
      (`notificacoes_ops.py:54-71`; ~~nome a fixar no specify, ex. `escala.cancelado`~~ *[costura
      de 13/10, quarta rodada]* `evento.cancelado_escala`, o nome provisório que a 1b, dona do
      kind, usa — o specify da 1b o fixa), destinatário
      o papel CASTING em `DESTINATARIOS_POR_KIND` (`:62`) — o Superadmin cancelou e vê a pendência
      na Home. Um aviso por dia cancelado que tinha alguém a avisar — escalado com talento, fora a
      vaga de presença do técnico de som e quem recusou o convite, o mesmo conjunto que a 1b avisa
      por e-mail (molde `casting_ops.py:150-161`): título "Evento cancelado — exclua N escalado(s)
      e avise pelo WhatsApp", corpo com a data e os nomes artísticos, link
      `/events/<id>?aba=producao` (o da recusa de convite, `:272`), `urgent` com o evento a até 7
      dias (`ANTECEDENCIA_URGENTE_DIAS`, `:85`), chave `<kind>:<event_id>` (cancelamento não se
      desfaz), `entidade=("calendar_event", id)`. Regime A, na transação do cancelamento, ao lado
      do sino `evento.cancelado` que a 1b já emite à equipe de Ensaio (1b-Q11 = B). É da 1b porque
      o fato é dela (custo lá ~1 tarefa); se ela não o levar, a 1c o põe no mesmo ponto — a
      pendência abaixo cobre o intervalo.
    - **A pendência na Home do Casting (da 1c).** O painel de casting do dashboard
      (`dashboard_service.compute_casting_tasks`, `:41`; visto por Casting e Superadmin, `:429`)
      ganha a lista `cancelados_a_avisar`, **derivada do banco**: vagas com talento de evento
      cancelado, fora a presença e quem recusou, no mesmo corte de data das outras tarefas
      (`dashboard_cutoff` — evento que já passou não tem a quem avisar), pela data do evento. Cada
      item no molde de `serialize_unconfirmed_ref` (231, `:246`): artista, personagem, evento,
      data, WhatsApp com DDI. É a única tarefa que o cancelado gera — o `not_cancelled` das outras
      (`:37`) fica — e some sozinha quando a escala do cancelado esvazia. Por ser derivada, pega
      também os cancelamentos feitos entre a 1b e a 1c: nenhum fica sem pedido.
    - **Tirar da escala no cancelado (da 1c).** No cancelado, `POST /roles/<id>/assign` aceita só
      a remoção (talento vazio, sem cachê nem transporte) e só por `_can_casting` (Casting e
      Superadmin, `agenda_write.py:56-60`); o resto do `assign` cai na trava (409 `cancelado`). A
      vaga fica, vazia (premissa 37); o `EventLog` de hoje registra quem tirou. Quando sai o último
      artista a avisar daquele evento, o sino dele é marcado lido para todos
      (`marcar_lidas_por_entidade`, `notificacoes_ops.py:412`, o "aviso some sozinho" da 298), na
      mesma transação. O e-mail de remoção (`casting_ops.py:150-161`, "Sua participação neste
      evento foi cancelada") **não sai** quando o evento está cancelado (*quinta rodada*, Q12 =
      A: o artista já recebeu o e-mail automático do cancelamento no ato e recebe o WhatsApp do
      Casting) — uma condição em `assign_role` (o `if` de `:153-161`), que tem de estar no ar
      junto com o e-mail do cancelamento, por isso **sobe com a 1b** (seção 9); esta entrega não
      toca a condição, só a confere no verify. O Jinja não ganha a remoção no cancelado (como
      o desfazer: a tela React faz).
    - **A multa tardia ao elenco (da 1b — recado).** Com o Casting tirando os escalados por pedido
      do próprio sistema, a multa lançada depois do cancelamento (`POST …/multas`, que recebe
      `role_id`) vai quase sempre a quem **já saiu da vaga** — deixa de ser borda. A lista do
      "Lançar multa ao elenco" passa a ser a de quem estava escalado **no ato** (com "tirado da
      escala em DD/MM" quando for o caso), guardada pelo cancelamento, e o Gasto Extra lê o nome e o
      PIX do talento dessa lista, não da vaga de hoje. Onde guardar é da 1b; ~~sugestão: uma coluna
      JSON em `event_cancellations`, que ela ainda vai criar (cabe na migration única dela, só
      `create_table`)~~ *[costura de 13/10, quarta rodada]* a 1b a guarda numa tabela própria,
      `event_cancellation_elenco` (uma linha por escalado no ato, com o cachê da vaga só como
      referência; a multa aponta para a linha), na migration única dela — uma forma só nas duas
      entregas: a multa aponta para a linha e o cachê de referência é dinheiro, que a 1b não
      guarda em JSON. É a condicional "+2 a 3 tarefas" que a 1b já previa para este caso
      (`1b:1215-1221`), agora firme.

**Contratos** (RBAC: Princípio XIII; quem não pode recebe o que está dito):

| Endpoint | Mudança | RBAC |
|---|---|---|
| `GET /api/agenda?ym=YYYY-MM` | inalterado — o cancelado já não vem; sem parâmetro (Q6 = A) | inalterado (`api_login_required`) |
| `GET /api/agenda/day/YYYY-MM-DD` | **passa a esconder** o cancelado, sempre, sem parâmetro | inalterado |
| `GET /api/agenda/search?q=` | **passa a esconder** o cancelado, sempre, sem parâmetro | inalterado |
| `GET /api/events/cancelamentos[?mes=YYYY-MM][&devolucao=nao_pago\|no_banco\|pago\|sem]` | `cancelados[]` += `pago, devolvido, a_devolver, retido, comissao_retido, bv, imposto, devolucoes: [{id, valor, destinatario, payment_status}]`; `devolucao` (objeto único) fica por um ciclo de deploy; `total_retido`, `total_retido_escopo: "periodo"\|"listados"`, `filtros: {mes, devolucao}`; `mes` inválido → 400 | SUPERADMIN ou FINANCEIRO; demais **403** (`pendentes` vai também ao FINANCEIRO — premissa 19) |
| `GET /api/vendas/pipeline` | chave nova `cancelamentos: {quantidade, pago, devolvido, falta_devolver, retido, comissao_retido, bv, imposto?, efeito_resultado?, eventos: [{event_id, title, event_date, cancelled_at, seller_name, pago, devolvido, falta_devolver, retido, comissao_retido}]}`, do mês do cancelamento, no escopo do vendedor (sempre presente; a tela só desenha com `quantidade > 0`); `eventos[]` (a lista de vendas) inalterado, sem cancelado e sem parâmetro (Q6 = A) | inalterado (`_can_view_vendas`); `imposto`/`efeito_resultado` só para SUPERADMIN e FINANCEIRO (Q1 = B: a vendedora recebe os seis) |
| `GET /api/financeiro/dashboard` | o card lê `paineis.cancelamentos` da 1b (oito campos + a lista do mês); `eventos[]` inalterado, sem cancelado e sem parâmetro (Q6 = A) | inalterado (FINANCEIRO/SUPERADMIN) |
| `GET /api/clientes/<id>` | `events` e `event_count` sem o cancelado; chave nova `cancelamentos: {quantidade, retido}` (zero sem cancelado); `total_sales` é o da 1b (com o retido); `form_history[].event_situacao` (premissa 24) | inalterado (`_require_vendas`) |
| `GET /api/talents/<id>` | `history.items` e os quatro números (`total_events`, `total_earned`, `characters_done`, `last_event`) sem o cancelado; nenhum campo novo | inalterado |
| `GET /api/gastos` e `GET /api/gastos/eventos` | `GET /api/gastos`: o selo lê o campo que a 1b põe em `_expense_dict` (`event_cancelled?`), sem campo novo daqui; `GET /api/gastos/eventos?date=` **deixa de trazer** o cancelado (serve Gastos Extras, pedido novo de figurino e formulário) | inalterado — **não é** `_require_financeiro`: os dois só têm `api_login_required` (`gastos_read.py:60-74`: quem não é Financeiro/Superadmin recebe os **próprios** gastos; `:77-92`: o seletor por data não tem gate de papel) |
| `POST /api/ensaios/<id>/vincular` | pai cancelado → **400** `{error, fields: {parent_event_id}, codigo: "cancelado"}` | inalterado (`_can_ensaio`) |
| `PATCH /api/3d/nfc/<id>` | `event_id` cancelado em vínculo novo → **400** `{fields: {event_id}, codigo: "cancelado"}` | inalterado (`require_3d_access`) |
| `POST /api/events/<id>/grupo` · `GET …/grupo/candidatos` | participante cancelado → **409** com a frase de `validar_agrupamento` (contrato **da 1b**); `grupo/candidatos` inalterado no código — o cancelado some porque `search_events` não o traz mais | inalterado (`_can_group`) |
| *(Q2 = B)* `POST /api/events/<id>/ensaios` (`agenda_write.py:1978`) · `POST /api/events/<id>/3d-gifts` (`impressoes3d_write.py:126`) · `PATCH /api/events/<id>/form-response` (`agenda_write.py:1194`) · `POST /api/formularios/respostas/<id>/vincular-evento` (`formularios_admin_write.py:218`) | evento cancelado → **409** `codigo: "cancelado"` com o motivo; nada gravado, nada escrito no Google; desligar o formulário continua 200 | inalterados |
| *(Q7 = A, 13/10)* toda escrita da tela de um evento cancelado que não é dado de venda nem desfazer (Backend, item 10, tabela "Trava") | **409** `codigo: "cancelado"`, "Este evento foi cancelado — a tela fica só para consulta."; nada gravado. Evento com pedido de cancelamento pendente: inalterado | inalterados (a trava vem depois do 404 e do 403 de cada rota) |
| *(Q7 = A, 13/10)* dados de venda do cancelado (tabela "Fica livre") | contrato **da 1b**: 200 para quem `pode_editar_venda_do_cancelado` deixar (só SUPERADMIN real — Q8 = A, quarta rodada), 409 `codigo: "cancelado"` para os demais; *quarta rodada, Q11 = C*: inclui o vendedor no `PATCH …/comercial`, o `PUT …/acrescimos` e os reembolsos; a trava daqui não passa por essas portas | da 1b |
| *(Q9 = A, quarta rodada)* `GET /api/events/<id>` do cancelado | `cancellation_reason` e `cancelled_by` (`agenda_read.py:728-730`) só com `show_comercial` (COMERCIAL, FINANCEIRO, SUPERADMIN — a mesma flag da 2a para o motivo do pedido); os outros recebem nulos e a tela diz só "Evento cancelado em DD/MM" | inalterado |
| *(Q10, quarta rodada)* `POST /api/roles/<id>/assign` em vaga de evento cancelado | só a remoção (talento vazio, sem cachê nem transporte) passa — 200 com o detalhe; com talento, cachê ou transporte → 409 `codigo: "cancelado"` (trava e Q5); o e-mail de remoção não sai (Q12 = A, quinta rodada; condição da 1b); quando a escala a avisar esvazia, o sino do pedido fica lido para todos | no cancelado, `_can_casting` (CASTING, SUPERADMIN) em vez do `_can_edit_event`: FIGURINO, COMERCIAL e FINANCEIRO → 403 com a frase "Evento cancelado: quem tira da escala é o Casting." (no vivo, inalterado) |
| *(Q10, quarta rodada)* `GET /api/dashboard` (o resumo da Home) | `casting.cancelados_a_avisar?: [{role_id, event_id, event_title, character_name, start_at, talent_id, talent_name, whatsapp}]` — opcional, `[]` sem cancelado com escalado | inalterado (o painel de casting já é de CASTING e SUPERADMIN, `dashboard_service.py:429`) |
| *(Q7 = A, 13/10)* `GET /api/events/<id>` | `flags.somente_consulta?` (só no cancelado); `can_edit_event`, `can_edit_core`, `can_confirm`, `can_group`, `can_manage_3d` falsas no cancelado; a `can_edit_venda_cancelado` é da 1b | inalterado |

*[crítica de completude, 02/10]* Faltavam no quadro: `GET /api/events/<id>` →
`group.satellites[].situacao` (opcional; RBAC inalterado); `GET /api/events/cancelamentos` com
`devolucao` fora do vocabulário → **400** `fields.devolucao`; e o "deve falhar" do
REVENDEDOR_EDUCAMANTO no mesmo endpoint → **403** (o guard do papel libera `/api/events/*`,
`app/__init__.py:55`: quem barra é a view). Com Q5 = B (respondida em 06/10, segunda rodada):
`POST /api/events/<id>/roles` com talento (`agenda_write.py:165`), `POST /api/roles/<id>/assign`
com talento (*quarta rodada*: a remoção tem linha própria, Q10) e `…/invite` em evento cancelado
→ **409** com o motivo; `POST /api/events/<id>/feedback-link` →
**409**; `GET`/`POST /api/avaliar/<token>` (público) → **410** com a frase para a cliente;
`POST`/`PATCH` do pedido de figurino com `event_id` de cancelado em vínculo novo → **400**
`fields.event_id`. Os códigos são proposta — o plan confere contra os vizinhos de cada arquivo;
*[06/10, segunda rodada]* toda recusa por cancelado leva `codigo: "cancelado"` (premissa 31). O
"`group.satellites[].situacao`" acima **sai** *[conferência da segunda rodada, 06/10 — dizia que
continuava, "coisa ligada a uma venda viva"]*: no principal vivo, `group.satellites[]` deixa de
trazer o dia cancelado (shape inalterado; RBAC inalterado) — no painel ele seria o próprio
cancelado como item de lista, não o nome do evento de uma coisa viva (premissas 22 e 28).

*[06/10, Q3 = C; corrigido na conferência de 06/10]* Do ensaio: `GET /api/events/<id>` do show →
`ensaios[]` sem ensaio cancelado (shape inalterado; só alcança o cancelado sozinho antes da 1b);
as tarefas da equipe de Ensaio na Home mudam só de conteúdo. Nenhum contrato de cancelar ou apagar
o ensaio nasce aqui — o ensaio do show cancelado sai do banco e do Google pela 1b, e o 409
`ensaio` de cancelar ENSAIO sozinho também é contrato da 1b.

Todo campo novo nasce **opcional** no TypeScript e neutro quando ausente (bundle novo com servidor
velho recebe `cancelamentos` ou `situacao` ausente → card escondido, "sem situação"). A situação
vai em **um vocabulário só**: `situacao` (nunca um booleano `cancelado` ao lado — emenda do
RC-11), com a exceção do `event_cancelled?` que a 1b cria em `_expense_dict` e que esta entrega
**lê** em vez de duplicar (divergência 6, seção 9). Sem `payment_status: "cancelado"` (era só
para a linha cancelada do botão, que saiu com a Q6 = A).

### Frontend interno

1. **`SeloSituacao.tsx`** (`:31-51`): deixa de devolver `null` para `cancelado` — `Badge`
   vermelho "Cancelado" com o ícone `Ban` (compacto: só o ícone, com `aria-label` e `title`).
   `exclusao_solicitada` continua sem desenho — o selo do pedido é a 2a-Q4, não desta entrega
   (premissa 4, corrigida em 02/10). *[06/10, segunda rodada]* O ramo `cancelado` só é desenhado
   onde uma coisa viva ligada ao cancelado aparece (Gastos Extras, `/3d/tags`, pedido de figurino,
   formulário — premissa 28) e nas listas de dinheiro da 1b (nota a emitir, linha de comissão);
   **nunca** na agenda, na busca nem no painel "Grupo comercial", onde o cancelado não chega
   *[conferência da segunda rodada: saiu "dia do grupo" da lista — premissa 22]*. Se o specify da 1b
   levar o ramo (é ela quem precisa dele primeiro — divergência 6), aqui só se usa. Nenhuma tela
   risca título (o `classeTituloSituacao` do desenho antigo era do botão, que saiu com a Q6 = A):
   a coisa ligada não está cancelada, o evento dela é que está — basta o selo.
2. *[06/10, segunda rodada; firmado em 13/10, Q6 = A]* **Agenda**: **nada muda na tela** — o Dia e
   a busca deixam de receber o cancelado do servidor e as três visões continuam como estão (o
   `SeloSituacao` delas segue desenhando o "Sumiu do Google" e, pela 2a, o "Cancelamento pedido"
   — 2a-Q4 = C). Sem botão, sem parâmetro `cancelados=1`, sem hook novo.
3. **Dashboard Comercial** (`VendasPipelinePage.tsx`) *[reescrito em 06/10, segunda rodada]*:
   card "Cancelamentos do período" logo abaixo dos KPIs, no molde do card da loja (`:311-333`) e da
   lista com link por evento do card Auditoria (`FinanceiroDashboardPage.tsx:545-572`), para
   **todo** papel no seu escopo, só com `quantidade > 0`: os números (seis para a vendedora — Q1 =
   B; oito para Superadmin e Financeiro) e a lista dos cancelados do mês, cada um com o retido, o
   devolvido e a comissão do retido e um link para a tela do evento — é por aqui que a vendedora
   acha o próprio cancelado, já que a busca não o traz e a página de Cancelamentos é de Superadmin
   e Financeiro. Para quem abre a página, o card tem "Ver na página de Cancelamentos" já filtrada
   no mês (`/events/cancelamentos?mes=AAAA-MM`). A lista de vendas, o `SaleRow`, o contador
   (`:339`) e o texto de lista vazia (`:181-186`) **não mudam**; ao lado do Total vendido fica a
   sublinha "inclui R$ X retidos de N cancelamento(s)" da 1b. Sem botão (Q6 = A, 13/10).
4. **DRE** (`FinanceiroDashboardPage.tsx`) *[reescrito em 06/10, segunda rodada]*: o mesmo card,
   acima de "Eventos no Período" (`:691-700`), lendo `paineis.cancelamentos` da 1b, com os oito
   números, a lista dos cancelados do mês (link para cada evento) e "Ver na página de
   Cancelamentos" filtrada no mês. A tabela "Eventos no Período" não muda; a linha "↳ Retido de
   cancelamentos" da cascata, a barra e a tendência são da 1b. Sem botão (Q6 = A, 13/10).
5. **Página de Cancelamentos** (`EventosCancelamentosPage.tsx`): filtros `?mes=&devolucao=` na
   URL; total retido no cabeçalho do cartão (rotulado "nos N listados" sem `mes`); tabela Evento
   (+motivo) · Data do evento · Cancelado em (+por quem) · Venda · Pago · Devoluções (uma linha
   por devolução: valor + selo de estado + destinatário) · Retido · Comissão · BV · Imposto ·
   Abrir;
   `STATUS_DEVOLUCAO` (`:29-32`) ganha `no_banco`; o texto de erro (`:60`) deixa de dizer
   "restrita ao Superadmin". Sem ação nova (alterar devolução é na tela do evento, pela 1b).
   `useCancelamentos({ mes, devolucao })` (`eventOps.ts:260`) com os dois na chave. Menu
   (`navigation.tsx:493-502`): visível a SUPERADMIN e FINANCEIRO, com o item **duplicado na seção
   Financeiro** para o papel FINANCEIRO; o comentário "única porta" sai. [corrigido em 02/10: a
   seção Sistema **não** é toda de Superadmin — "Usuários" (`:447-454`) já aparece para o
   FINANCEIRO, que portanto já vê a seção; bastaria ampliar o `isVisible` de `:501`. Duplicar na
   seção Financeiro é escolha de lugar, não necessidade, e o item duplicado precisa de `key`
   própria — `buildNavSections`, `:508-516`, usa a `key` do item.] *[06/10, segunda rodada]* Por
   ser agora o único lugar com a lista inteira dos cancelados, a página ganha uma caixa **Buscar**
   (título do evento ou motivo) que filtra a lista carregada no navegador — é o que a busca da
   agenda fazia pelo cancelado (premissa 30) —, e o filtro `mes` chega pela URL vindo do link do
   card. *[Conferência da segunda rodada, 06/10 — 1b-Q1 = C e 1b-Q5 = B]* O dia cortado de uma
   venda que continua viva entra na página como linha própria, com "dia cortado da venda de
   DD/MM" — e, quando era o 1º dia, "a venda passou para DD/MM" —, lido do regime que a 1b grava
   (1b, seção 9, ponto 7 do bloco da 1c): é ali, e não no painel "Grupo comercial", que se vê o dia cancelado.
6. **Fichas e Gastos** *[reescrito em 06/10, segunda rodada]*: **talento** — nada na tela
   (`TalentDetailPage.tsx:817-895` continua igual; o servidor já manda o histórico e os quatro
   números sem o cancelado). **Cliente** — `ClientDetailPage.tsx:179-205`: a lista não traz o
   cancelado; quando `cancelamentos.quantidade > 0`, o total vendido ganha a sublinha "inclui R$ X
   retidos de N cancelamento(s)" (a mesma frase da 1b no Dashboard Comercial), para o total não
   parecer maior que a soma da lista; o histórico de formulários (`:217-233`) mostra o selo ao
   lado do evento de um formulário ligado a cancelado (premissa 24). **Gastos Extras** —
   `GastosExtrasPage.tsx:535`: selo ao lado do título do evento do gasto, lido do
   `event_cancelled?` da 1b; e os dois selects de evento (`EventoVincular`, `:88-113`, e
   `EventoFields`, `:244-275`) mostram o evento atual como opção fixa quando ele não está na lista
   do dia (com o selo, se cancelado), em vez de "Sem evento vinculado" — a lista do dia não
   oferece o cancelado, e o vínculo que já existe não pode parecer desfeito (premissa 29). Tipos:
   `ClientDetail.cancelamentos?` (`lib/clientes.ts`), `event_situacao?` nos formulários da ficha,
   importando `SituacaoEvento` de `lib/agenda.ts`. Saem do desenho: `ClientEvent.situacao?`,
   `TalentHistoryItem.situacao?`, a linha riscada nas duas fichas e o "M cancelado(s)" contado na
   tela.
7. **Seletores** *[reescrito em 06/10, segunda rodada]*: nenhuma lista desenha o cancelado — ele
   não chega do servidor. `EnsaioSection.tsx:251-273` passa a mostrar `vincular.error?.message`
   (hoje a recusa do servidor viraria botão morto — Princípio V; a aba aberta antes do
   cancelamento ainda pode tentar). `AssociarDialog.tsx` não muda (o erro de campo já é exibido,
   `:95-99`), nem `AgruparEventosDialog.tsx` (o `blocked_reason` que já desenha continua para
   satélite e líder; "evento cancelado" não chega). Na tela do cancelado, "Agendar ensaio",
   "Vincular presente 3D", ligar o "Pré-contrato", escalar e convidar e "Gerar link de avaliação"
   **não aparecem** (Q7 = A, 13/10: as flags vêm falsas, item 12); a aba aberta antes do
   cancelamento ainda pode pedir, e então a recusa do servidor aparece onde a ação foi pedida,
   com a frase dele; cada tela recarrega o evento ao receber `codigo: "cancelado"`, como
   `EventHeader.tsx:258` já faz.
8. **Caixa do cancelado** (`EventHeader.tsx:408-419`): a 1b reescreve o texto (FR-025); a frase
   final tem de dizer onde o cancelado está agora — "Saiu da agenda e das listas do sistema; fica
   na página de Cancelamentos e no card 'Cancelamentos do período'" — e, *[13/10, Q7]*, o que se
   faz nela: "A tela fica só para consulta; só os dados de venda (valores, comprovantes,
   devolução, multas) continuam editáveis, pelo Superadmin" (Q8 = A, quarta rodada); se o texto
   da 1b disser outra coisa, esta entrega troca. *[Quarta rodada, Q9 = A]* O motivo e "por <nome>"
   só aparecem quando o servidor os manda (`show_comercial`); para os outros papéis a caixa diz
   "Evento cancelado em DD/MM" e a frase final, sem motivo nem autor — a tela não decide nada,
   desenha o que vem (campo nulo = linha ausente, não "—"). *[06/10, segunda rodada: dizia "Fora da agenda por
   padrão — aparece com 'Mostrar cancelados'".]* "Voltar para Agenda" (`:398-403`) continua apontando para
   `/agenda` cru; quem chegou pela página de Cancelamentos ou pelo card volta pelo navegador.
   Registrar no `docs/02`, sem trocar por `navigate(-1)` nesta entrega.
9. *[crítica de completude, 02/10]* **Estados e bordas que faltavam**:
   - **Chave de cache dos dois hooks de dinheiro**: nada muda (`useDashboardComercial` e
     `useFinanceiroDashboard` não ganham parâmetro — Q6 = A, 13/10).
   - **Vazio**: o card não aparece com `quantidade == 0`. Página de Cancelamentos com filtro (ou busca) e sem resultado →
     "Nenhum cancelamento com estes filtros" + "Limpar filtros" (hoje `:126` só diz "Nenhum evento
     cancelado."); o total retido mostra R$ 0,00, não some.
   - **Erro**: a página tem um texto só para qualquer falha (`:58-62`); passa a mostrar a
     mensagem do servidor (`query.error.message`) — o 403 e o 400 de `mes`/`devolucao` dizem
     coisas diferentes (Princípio V). `mes` ou `devolucao` inválido digitado na URL: a tela volta
     ao padrão e limpa o parâmetro, em vez de mostrar erro.
   - **Depois de cancelar**: `useCancelarEvento.onSuccess` (`lib/eventOps.ts:147-154`) passa a
     invalidar também `agenda-search`, `vendas-dashboard`, `financeiro-dashboard`,
     `clientes-detail`, `talent`, `gastos-extras` e a chave das tags — se a 1b, que reescreve essa
     mutação, não o tiver feito (conferir no plan). O molde é `invalidarGrupo` (`:418-431`).
   - **Grupo** *[corrigido na conferência da segunda rodada, 06/10 — dizia "`ComercialSection.tsx:1052`
     desenha o selo no dia cancelado" e "o painel é a composição da venda: o dia cancelado aparece
     marcado — coisa ligada a uma venda viva"]*: nada na tela. O painel "Grupo comercial" do
     principal vivo (`ComercialSection.tsx:1052`, `lib/agenda.ts:353`) deixa de receber o dia
     cancelado do servidor (Backend, item 9) — ali ele seria o próprio cancelado como item de
     lista, o que a regra da Q4 tira ("uma parte específica do sistema"); o dia continua no grupo,
     no banco, com a devolução dele (1b, que "não precisa que ele apareça", seção 9, ponto 3), e
     vê-se na página de Cancelamentos e na tela dele. Vale também para o antigo 1º dia que passou a
     venda ao dia seguinte (1b-Q5 = B), que vira satélite cancelado do novo principal. Na mesma
     aba, a lista **"Dias deste orçamento"** da 3b (painel do orçamento, `ComercialSection.tsx:517-625`) é lista de
     trabalho ("Criar este dia"): o dia cancelado **sai dela inteiro**, sem linha nem link, e ela
     não tem "Mostrar cancelados" (nenhuma tela tem, Q6 = A) — regra aplicada pela própria 3b (`3b:720-726`,
     `:1862-1871`, premissa 35 dela), sem código daqui.
   - **Largura**: a tabela da página passa de 7 para 11 colunas num cartão `max-w-6xl`; o `Table`
     do `@manto/ui` já rola na horizontal (`packages/ui/src/components/table.tsx:12-16`) —
     conferir a 1280 px e a 1024 px que "Abrir" não fica fora da tela sem pista de rolagem.
10. *[06/10, Q3 = C; corrigido na conferência de 06/10]* **Ensaio do show cancelado**: nenhuma
    tela nova. A 1b tira o ensaio do banco e do Google junto com o show, então a lista de ensaios
    da tela do show (`EnsaioSection.tsx:362-403`) não tem ensaio cancelado para riscar — o ✕
    "Cancelar ensaio" continua como está — e o painel do próprio ensaio (`EnsaioOwnPanel`,
    `:184`) **não** ganha "Show cancelado" (era a opção B). O ensaio cancelado sozinho antes da 1b
    sai da lista pelo filtro do servidor (Backend, item 8), sem tipo novo no TypeScript. Cache: o
    cancelar da 1b muda o show e apaga os ensaios dele de uma vez — a invalidação de "Depois de
    cancelar" (item 9) cobre também o detalhe do show (prefixo `["event"]`), conferido no plan
    junto com a mutação nova da 1b.
11. *[06/10, segunda rodada]* **Filas e listas de trabalho do 3D**: a Fila de Impressão e as
    pendências de presente não mudam de tela — o cancelado deixa de chegar do servidor (Q2 = B).
    Listas de coisas ligadas (premissas 20 e 24): `/3d/tags` com o selo ao lado do evento da tag;
    `FormulariosAdminPage.tsx:490` (o evento de um formulário já ligado);
    `FigurinoProducaoListPage.tsx:497-499` e `FigurinoProducaoDetailPage.tsx:617-619` (o evento do
    pedido — colado ao nome do evento, nunca na coluna de estado do pedido, que já tem um
    "Cancelado" dele).
12. *[13/10, Q7 = A com os dados de venda]* **A tela do cancelado só para consulta.** Com
    `flags.somente_consulta`, cada seção da tela do evento (`components/EventDetail/` —
    `LogisticaSection`, `ObservacoesSection`, `CastingSection`, `FigurinoSection`,
    `EnsaioSection`, `Presente3DSection`, `FeedbackSection`, os painéis "Clientes", "Pré-contrato"
    e "Grupo comercial" da `ComercialSection`, e os painéis novos da 4a, 4b e 4c) esconde o que
    grava; ficam só os controles de desfazer (desligar o formulário, soltar o presente; *quarta
    rodada, Q10*: na `CastingSection`, "Tirar da escala" e o WhatsApp que já existe,
    `CastingSection.tsx:417-420`, para quem tem a `show_casting` — Casting e Superadmin —, com a
    frase "Evento cancelado: exclua os escalados e avise cada um pelo WhatsApp." acima da lista
    enquanto houver escalado a avisar; os outros papéis só leem a escala). "Imprimir fichas" some.
    Os **painéis de venda** — "Comercial — dados da venda" (`ComercialSection.tsx:847-960`, com o
    nº de parcelas, `:331`, e, *quarta rodada, Q11 = C*, o vendedor, `:914`; o canal fica de
    leitura, 6a-Q9 = A), "Comprovantes de pagamento", "Notas fiscais" (`FinanceiroSection.tsx:324`,
    `:399`; o `PUT …/parcelas` não tem tela React hoje — `useSetParcelas`, `lib/eventOps.ts:322`,
    sem consumidor) e, *quarta rodada, Q11 = C*, os acréscimos (`ColecoesComerciaisPanel.tsx:40`,
    valor, recebedor e PIX do BV) e os "Reembolsos" (`FinanceiroSection.tsx:548`) — ficam
    editáveis para quem a `can_edit_venda_cancelado` da 1b deixar (só o Superadmin, Q8 = A), e
    para os outros viram leitura, com a frase "Evento cancelado: só o Superadmin altera os dados
    de venda." no lugar dos botões. O painel do orçamento fica sem ações pela trava da 1b. **Multa ao elenco paga depois do cancelamento**:
    é da 1b — endpoint novo `POST …/multas` dela, com o mesmo núcleo da multa do ato (um Gasto
    Extra "Multa de cancelamento" por artista, ligado ao cancelado), e o controle na tela dela;
    aqui só se garante que `somente_consulta` não o esconde (ele lê a flag da 1b). O seletor de
    Gastos Extras continua **sem** o cancelado (Q2): não precisa de exceção. O comprovante da
    multa contratual que a cliente paga é um comprovante comum no painel "Comprovantes de
    pagamento" (pela 1b; sobe o retido e a comissão). A caixa vermelha diz o que se faz na tela
    (item 8).
13. *[13/10, quarta rodada — Q10]* **A pendência do Casting na Home** (`pages/DashboardPage.tsx`,
    painel de casting): bloco "Eventos cancelados — excluir e avisar", só com itens, agrupado por
    evento (título, data, "cancelado em DD/MM"), uma linha por artista no molde de
    `UnconfirmedRow` (231, `DashboardPage.tsx:118`): nome, personagem, **"Avisar no WhatsApp"**
    (`wa.me` com a mensagem pronta "Oi, <nome>! O evento "<título>" de DD/MM, em que você faria
    <personagem>, foi cancelado. Qualquer dúvida, fale com a gente." — sem link do portal, que
    não mostra o cancelado, e nunca o nome do aniversariante, premissa 12 da 4a; sem WhatsApp no
    cadastro, a linha diz "sem WhatsApp no cadastro") e **"Tirar da escala"** (a mutação do
    `assign` sem talento, com confirmação; recusa do servidor aparece na linha). A linha some ao
    tirar; o bloco some com a lista vazia. Tipo novo irmão de `UnconfirmedInviteRef`
    (`lib/types.ts:37`), opcional no painel de casting (servidor velho na janela do deploy →
    bloco ausente). O sino leva à tela do
    evento (`?aba=producao`), onde a `CastingSection` faz o mesmo (item 12).

### Portal ou público

*[06/10, segunda rodada]* **Portal: ~~nada~~ só a ficha de figurino por endereço direto**
*[conferência da segunda rodada — abaixo, porta (1)]*. O portal já tira o cancelado da agenda, dos convites,
do histórico, da avaliação e do lembrete (303, SF-10 feito) — é o "não deve ficar mostrando para o
talento" da Q4, que no portal já vale; a situação do portal (`em_confirmacao`) não muda, e o aviso
ao artista é o e-mail da 1b e, *[quarta rodada, Q10]*, a mensagem do Casting pelo WhatsApp (o
artista não tem sino; *quinta rodada, Q12 = A*: os dois convivem — um e-mail, o do ato, e o
WhatsApp; a remoção pelo Casting não manda outro). **Público: a página de avaliação** (Q5 = B, respondida): o link antigo
(`/avaliar/<token>`, que só redireciona, `app/feedback/routes.py:20-31`) cai em
`/catalogo/avaliar/:token` (`pages/AvaliarPage.tsx`, `App.tsx:56`), que passa a mostrar à cliente
"Este evento foi cancelado — não há avaliação a fazer" quando `GET /api/avaliar/<token>` responde
410, sem formulário; o `POST` também recusa. Princípio X: conferir a mensagem de 320 a 430 px.

*[crítica de completude, 02/10]* Duas portas ficam como estão e uma depende do dono. (1) A ficha
de figurino do portal por endereço direto (`app/api/portal_figurino.py:39`) não olha cancelamento
— só o próprio escalado chega lá e o cartão do evento já sumiu; ~~não é tocada~~. *[Corrigido na
conferência da segunda rodada, 06/10: com "evento cancelado não deve ficar mostrando para o
talento" (Q4), deixar a porta aberta é a única tela do portal que ainda mostra o cancelado — a
ficha e o título do evento, sem marca, para quem guardou o endereço ou tinha a aba aberta, e
pode estar preparando figurino para um show que não vai acontecer. Passa a recusar: depois do
"não está escalado" (a ordem da 302 fica), evento cancelado → "Este evento foi cancelado." (status
no molde do vizinho `_require_open_event`, `portal_rating_ops.py:232-247`: 400 depois do não
escalado — o plan confere), e `PortalFigurinoPage.tsx:39-43`, que hoje escreve "Você não está
escalado neste evento." para **qualquer** erro, passa a mostrar a frase do servidor. Uma regra no
endpoint (ou em `portal_ops.get_figurino`, `:505`) e uma na tela.]* (2) O convite
pendente de evento cancelado já some do portal e do lembrete diário (`portal_ops.py:223`;
`app/calendar/invite_reminders.py:91`, pelo `not_cancelled` de `_base_filters`). (3) A página
pública de avaliação da cliente (`/catalogo/avaliar/<token>`) continua aceitando nota de evento
cancelado — era a Q5; *[06/10, segunda rodada: respondida B — passa a dizer que o evento foi
cancelado, acima]*.

*[06/10, Q3 = C]* O ensaio do show cancelado sai do banco pela 1b, e o cartão do show cancelado
some inteiro do portal (`portal_ops.py:355`); o ensaio cancelado sozinho já sai do bloco "Antes do
evento" (`:223`). O aviso aos artistas escalados é da 1b; nada do portal muda aqui.

### Docs

*[reescrito em 06/10, segunda rodada]* `docs/01` §4.3 (tabela de gates: `_can_read_cancelamentos`
com FINANCEIRO, ao lado de `_can_delete`, :1577), §3.3, §3.4, §3.6, §3.7, §3.8 e §3.13.2b (os
contratos: o Dia e a busca sem cancelado; `cancelamentos` no pipeline e na ficha da cliente; a
ficha do talento sem cancelado; o seletor por data sem cancelado; as recusas da Q2 e da Q5 com
`codigo: "cancelado"`; a página pública de avaliação com 410; *[conferência da segunda rodada]* a
ficha de figurino do portal recusando o cancelado — o `GET /api/events/cancelamentos`
**não está escrito** no `docs/01` hoje, entra na §3.3) e §2.2 (tabela `calendar_events`, linha
221: o `cancelled_at` deixa de "sair da agenda e de toda métrica" e passa a "sai da agenda, da
busca e de toda lista; o retido conta no mês do cancelamento, pela 1b"). `docs/02`: agenda (**o
Dia e a busca passam a esconder**; a linha 339 continua verdade), Dashboard Comercial e DRE (o
card), página de Cancelamentos (colunas, filtros, busca, FINANCEIRO; corrigir "única porta" na
linha 1749 para "a página e o card do período"), fichas (talento sem cancelado; cliente com a
sublinha), Gastos Extras (selo e o select com o vínculo atual), as listas de escolha sem
cancelado, Fila 3D, menu. `docs/03`: entrada no topo + índice. `docs/04`: invariante "**o
cancelado não aparece em lista nenhuma do sistema** — agenda (todas as visões), busca, Home,
fichas, listas de escolha, filas, painel 'Grupo comercial' do dia vivo, lista de vendas e tabela
da DRE; vê-se na página de Cancelamentos, no card do período e na tela dele; onde uma coisa viva
ligada a ele aparece (gasto, tag NFC, pedido de figurino, formulário), o nome do evento leva o selo;
nada novo se liga a ele — ensaio, tag NFC, grupo, presente 3D, formulário, escala, convite, link
de avaliação e pedido de figurino são recusados no servidor, com o código `cancelado`".
*[Conferência da segunda rodada, 06/10: saiu "dia do grupo" da lista das coisas vivas da
invariante — o dia cancelado continua no grupo, no banco, mas não aparece no painel do principal
vivo.]*
`docs/05`: riscar a 74 (Q2 = B respondida) e acrescentar o que sobrar (lembrete de convite, item
75, não é daqui). Nenhum botão nem parâmetro `incluir_cancelados` a documentar (Q6 = A, 13/10);
a linha 339 do `docs/02` continua verdade. *[13/10, Q7 = A com os dados de venda]* `docs/01`: a
409 `codigo: "cancelado"` de toda escrita da tela do cancelado e `flags.somente_consulta` no
detalhe (a exceção dos dados de venda, a `can_edit_venda_cancelado` e o `POST …/multas` são
contratos da 1b, que os escreve); `docs/02` (tela do evento, `:445-460`): "a tela do cancelado
fica só para consulta; os painéis de venda continuam editáveis para o Superadmin"; `docs/04`: a
invariante ganha "a tela do cancelado só se consulta, menos os dados de venda — valores e
pagamentos, inclusive de multa, o vendedor, os acréscimos e os reembolsos, só pelo Superadmin —,
e o desfazer (desligar formulário, soltar tag ou presente, tirar o artista da escala, este pelo
Casting)"; a mudança de RBAC da Q8 no `docs/00` §4 é da 1b, dona da regra; a da Q9 (motivo e
autor do cancelamento por `show_comercial`) é daqui. *[13/10, quarta rodada — Q10]* `docs/01`:
o `assign` no cancelado (só remoção, `_can_casting`) e `casting.cancelados_a_avisar` no
`/api/dashboard` (o `kind` novo do sino entra no catálogo da 272 pela 1b); `docs/02`: a Home do
Casting com "Eventos cancelados — excluir e avisar" e a escala do cancelado com "Tirar da
escala"; `docs/04`: o fluxo "cancelado → o Casting tira os escalados e avisa pelo WhatsApp; a
pendência some com a escala vazia; a multa tardia sai da lista do ato" — e a exceção escrita à
regra "o cancelado não gera tarefa" (`dashboard_service.py:35-37`).

*[crítica de completude, 02/10]* Faltavam: **`docs/00` §4** — a linha do papel `FINANCEIRO`
(`docs/00_MAPA_DO_SISTEMA.md:102`: "comissões, planilha de pagamentos, gastos, folha, usuários")
ganha a leitura de Cancelamentos; é mudança de RBAC, e o `CLAUDE.md` §6 manda o `docs/00` nesse
caso. **`docs/02`** — a lista de dias do grupo na aba Comercial (*[conferência da segunda rodada,
06/10]* sem o dia cancelado no principal vivo; antes: "selo"), o rótulo "(N eventos)" só
com os vivos, os estados vazios novos e o que a Q5 mudar na tela do evento cancelado
(`docs/02:449-457`). **`docs/04`** — a invariante ganha "o cancelado não ocupa a agenda do talento
em nenhum aviso de conflito". **`docs/05`** — entram como dívida as listas que a premissa 24 deixa
sem selo (avaliações internas e as da ficha do talento, comprovantes dos outros eventos do grupo).
*[06/10, segunda rodada: saiu "se Q5 = A …" — a Q5 foi respondida B.]*

*[06/10, Q3 = C; corrigido na conferência de 06/10]* **`docs/02`** — a lista de ensaios do show e
a Home da equipe de Ensaio não contam ensaio cancelado (o legado, cancelado sozinho antes da 1b).
A regra "o ensaio do show cancelado sai junto, da agenda e do Google, com aviso" vai para o
`docs/04` **pela 1b**, que a implementa.

### O que NÃO fazer, e por quê

- **Endpoint novo só de leitura para o Financeiro**: duplicaria a lista; a spec diz que o GET
  existente ganha FINANCEIRO. **Ampliar `_CAN_DELETE`**: daria ao Financeiro excluir/cancelar.
- **Trazer os cancelados sempre e filtrar no navegador**: o payload padrão carregaria evento que a
  equipe não deve ver e o bundle velho os mostraria sem selo. **Parâmetro na busca** (para "achar
  o cancelado pela busca"): *[06/10, segunda rodada]* a busca da agenda é lista como as outras e
  o dono tirou o cancelado dela; quem precisa achá-lo usa a busca da página de Cancelamentos.
- *[06/10, segunda rodada; 13/10]* **Manter o botão "por segurança"** em alguma tela (agenda,
  lista de vendas, DRE), ou deixar o selo e o riscado "prontos" nas visões: o dono tirou o botão
  de todas (Q6 = A, "não deve ser mostrado na agenda").
- *[13/10, Q7]* **Travar os dados de venda do cancelado junto com o resto**, ou deixar livre o
  resto da tela "porque o dinheiro já está travado": o dono pediu as duas coisas ao contrário —
  só consulta, menos valores e pagamentos. **Uma lista própria de endpoints liberados** na trava
  daqui: a regra de venda do cancelado é uma função só, da 1b (`pode_editar_venda_do_cancelado`);
  duas listas divergiriam no primeiro endpoint novo. **Oferecer o cancelado no seletor de Gastos
  Extras** para lançar a multa ao elenco tardia: ela entra pelo `POST …/multas` da 1b, e o
  seletor segue a Q2 ("não deve ficar aparecendo … poluindo as escolhas").
- *[13/10, quarta rodada — Q10]* **Tirar os escalados sozinho no ato de cancelar**: o dono pediu
  que o sistema **peça** ao Casting, que exclui e avisa pessoa por pessoa — tirar em lote
  mandaria N e-mails e não deixaria o WhatsApp para ninguém. **Tabela de "pedidos ao Casting"**:
  a pendência é derivada da escala (some quando ela esvazia), e um registro próprio teria de ser
  fechado à mão e poderia divergir dela. **Apagar a vaga** para "excluir": a vaga vazia é o
  registro do elenco do cancelado; remover vaga continua na trava. **Abrir a remoção a quem
  abre o evento** (`_can_edit_event`): o dono disse "o casting"; os outros papéis só leem a
  escala do cancelado. **Lançar a multa tardia pela vaga de hoje**: depois do pedido ao Casting
  ela estará quase sempre vazia — a lista é a do ato (item 11).
- *[06/10, segunda rodada]* **Recusar no servidor o vínculo de gasto a evento cancelado**: a 1b
  liga ali a devolução e a multa, e custo de verdade de um evento cancelado existe; a regra do dono
  é não oferecer na lista de escolha (premissa 29). **Desligar sozinho** o que já estava ligado ao
  cancelado (tag, presente, formulário, gasto): o dono falou do que aparece e do que se liga de
  novo, não de desfazer.
- *[06/10, segunda rodada]* **Tirar o cancelado da página de Cancelamentos, do card ou da tela
  dele**: são a "parte específica" da resposta da Q4. **Tirar do Total vendido e da DRE o retido**
  porque o evento não aparece na lista: o retido é dinheiro de verdade do mês (D30, D33) e entra
  pela 1b, numa linha própria.
- **Consulta própria para o mês em `agenda_read`**: a janela "atravessa o mês" de `routes.py:
  201-209` é sutil; com a Q6 = A o mês não muda — não mover nem mexer em `_query_month_events`.
- **Componente novo em `@manto/ui`** ou classes soltas em cada tela: o selo já existe
  (`SeloSituacao.tsx`); vocabulário "Cancelado / Sumiu do Google" é de domínio.
- **Booleano `cancelado` ao lado de `situacao`**: duas representações do mesmo fato.
- **Refazer a conta do resumo** (pago, retido, comissão) fora da função da 1b, ou um consolidador
  próprio em `vendas_ops`: a soma do card da DRE e do Dashboard tem de ser uma só.
- **Recusar o PATCH da tag que reenvia o mesmo `event_id`**: quebra o fluxo que o NFC exige.
  *[corrigido na conferência de 06/10 — dizia também "bloquear desagrupar satélite cancelado",
  pelo fluxo da 224 de desagrupar antes de cancelar; com a 1b-Q1 = C esse fluxo acaba e a 1b passa
  a recusar desagrupar dia cancelado (item 6). A 1c não toca em desagrupar.]*
- ~~**Esconder o cancelado dos seletores** em vez de mostrá-lo bloqueado: a pessoa procuraria sem
  achar (FR-036).~~ *[06/10, segunda rodada: invertido — o dono mandou o cancelado sair de toda
  lista de escolha (Q2); ele é escondido, não mostrado bloqueado.]* **Só esconder na lista** sem
  recusa no servidor, para as ações que o dono listou (ensaio, tag NFC, grupo, presente 3D,
  formulário, escala, convite, link de avaliação, pedido de figurino): bundle velho, aba aberta
  antes do cancelamento ou chamada direta passam (Princípio XIII).
- **Botão ou card na DRE antiga (Jinja)**: fazer crescer uma tela cuja remoção está pausada; ela
  recebe só o filtro de uma linha em `/vendas/`.
- **Padrão "mês corrente" na página de Cancelamentos**: abriria vazia quase sempre e esconderia
  devolução antiga ainda a pagar.
- *[06/10, Q3 = C; corrigido na conferência de 06/10]* **"Show cancelado" no ensaio**, ou a
  situação do show copiada no resumo do ensaio (a opção B da Q3): o dono escolheu C — o ensaio sai
  junto. **Cancelar ou apagar o ensaio nesta entrega**: é escrita no Google e e-mail no ato de
  cancelar, da 1b (premissa 25). **Desenhar o ensaio do show cancelado "guardado e riscado"**
  (selo na lista do show, linha na página de Cancelamentos, de volta com "Mostrar cancelados"): a
  C diz que ele sai da agenda e do Google, e a 1b o apaga — seria contar com um `cancelled_at`
  que a 1b não grava.

## 5. Arquivos a tocar

**Backend**

*[reescrita em 06/10, segunda rodada, pelo desenho da Q6 = A; em 13/10 a Q6 = A foi escolhida e
saíram os blocos "só se B ou C"; entrou a trava da Q7]*

- `app/calendar/routes.py` — `agenda_day` (Jinja, `:534-539`), `event_detail` (disponibilidade,
  `:1675-1683`) e `_talent_time_conflict` (`:2006-2013`) ganham o filtro de uma linha;
  `link_ensaio_parent` (`:2690-2720`) e `create_ensaio` (`:2518-2585`) ganham a recusa com
  `flash`. `_query_month_events` **não** muda (docstring `:192-194` passa a ser verdade).
- `app/api/agenda.py` — o Dia ganha `cancelled_at IS NULL`, sem parâmetro.
- `app/calendar/event_ops.py` — `search_events` ganha o filtro; `link_ensaio_to_show` e
  `create_ensaio` recusam evento cancelado; `ensure_feedback_token` recusa (Q5).
- `app/api/agenda_write.py` — `_can_read_cancelamentos()`, leitura de `mes`/`devolucao` em
  `api_listar_cancelamentos`; tradução das recusas novas em `api_link_ensaio`, `api_create_ensaio`
  (`:1978`), `api_set_event_form_response` (`:1194`), roles/assign/invite e `feedback-link` (Q5).
  `api_grupo_candidatos` **não** muda (o cancelado não vem de `search_events`).
- `app/calendar/cancel_ops.py` — `listar_cancelamentos(mes, estado_devolucao)` em lote sobre a
  função do resumo da 1b; sai o `_devolucao` de um gasto só.
- `app/impressoes3d/nfc_ops.py` — `update_tag` recusa vínculo novo com cancelado; `serialize_tag`
  com `situacao` no evento da tag (premissa 20).
- `app/impressoes3d/impressoes3d_ops.py` — `list_print_queue` e `list_pending_events` sem
  cancelado; `add_event_gift` recusa (Q2 = B). `app/api/impressoes3d_write.py` (`:126`) traduz.
- `app/formularios/formularios_ops.py` — `_real_event_candidates` sem cancelado;
  `apply_event_link` recusa (Q2 = B). `app/api/formularios_admin_write.py` (`:218`) traduz;
  `app/api/formularios_admin_read.py` (`:89`) com `event_situacao` (premissa 24).
- `app/gastos/gastos_ops.py` — `search_events_by_date` sem cancelado (premissa 29).
- `app/financeiro/vendas_ops.py` e `app/api/financeiro_read.py` — bloco `cancelamentos` do
  pipeline sobre `cancelados_do_periodo` da 1b, com o corte de `imposto`/`efeito_resultado` para
  quem não é Superadmin nem Financeiro (Q1 = B); rótulo "(N eventos)" só com os vivos. A DRE não
  muda (o card lê `paineis.cancelamentos` da 1b).
- `app/talents/talent_ops.py` — uma linha no `hist_q` (`:225-235`).
- `app/api/agenda_read.py` *[conferência da segunda rodada, 06/10]* — `_group_block`
  (`:617-623`): no principal vivo, `satellites[]` sem o dia cancelado (premissa 22); `ensaios[]`
  do show sem ensaio cancelado (o legado, premissa 27).
- `app/clientes/client_ops.py` e `app/api/clientes_read.py` — lista sem cancelado, chave
  `cancelamentos`, `form_history[].event_situacao`.
- `app/api/gastos_read.py` — nada novo além do que a 1b põe em `_expense_dict` (o seletor por data
  muda pelo `gastos_ops`).
- `app/calendar/casting_ops.py`, `app/api/feedback_write.py`, `app/figurino/producao_ops.py`
  (`_resolver_evento`; `:553` com `event_situacao`) — recusas da Q5 = B.
- *[13/10, Q7 = A com os dados de venda]* `app/calendar/event_ops.py` — `exigir_evento_vivo`;
  `app/api/agenda_write.py` — a trava nas rotas da tabela "Trava" (Backend, item 10; as de venda
  ficam com a função da 1b); `app/api/agenda_read.py` — `serialize_event_detail` (`:694`) com
  `somente_consulta` e as flags desligadas no cancelado; `app/calendar/routes.py` — uma checagem
  no dispatcher de `event_detail` (`:1604-1617`), que deixa passar à 1b as ações de venda;
  `app/figurino/routes.py` — `print_event_figurinos` (`:36-63`) recusa o cancelado. A regra de
  quem edita a venda do cancelado (Q8 = A), o que entra nela (Q11 = C), a flag dela e o `POST
  …/multas` são da 1b.
- *[13/10, quarta rodada — Q10]* `app/api/dashboard_service.py` — `cancelados_a_avisar` em
  `compute_casting_tasks` e o serializador no molde de `serialize_unconfirmed_ref`;
  `app/api/agenda_write.py` — `api_assign_role` (`:133`): no cancelado, só a remoção e por
  `_can_casting`; `app/calendar/casting_ops.py` — `assign_role`: no cancelado, a remoção marca
  lido o sino do pedido quando a escala a avisar esvazia (e — *quinta rodada*, Q12 = A — não
  manda o e-mail de remoção: condição que a **1b** põe no mesmo arquivo e sobe com ela, antes
  desta; aqui só se confere). O `kind` do sino e a emissão no ato, a
  lista do elenco no ato e o `POST …/multas` por ela: 1b.

*[o texto abaixo é o de antes de 06/10, segunda rodada — vale só o que não contradiz a lista
acima]*

- *[revisão de negócio, 02/10]* `app/impressoes3d/nfc_ops.py` — `serialize_tag` com `situacao` no
  evento da tag (premissa 20). `app/impressoes3d/impressoes3d_ops.py`, `app/calendar/event_ops.py`
  (`create_ensaio`) e `app/formularios/formularios_ops.py` (`_real_event_candidates`,
  `apply_event_link`) — Q2 = B, respondida. *[06/10, Q3 = C — saiu a situação do show no
  ensaio-filho, que era da opção B; corrigido na conferência de 06/10]* `app/api/agenda_read.py` — `ensaios[]`
  do detalhe do show sem ensaio cancelado; `app/api/dashboard_service.py` — "agendado"/"falta
  agendar" da equipe de Ensaio só com ensaio não cancelado (os dois só alcançam o cancelado
  sozinho antes da 1b). Cancelar o ensaio junto, tirá-lo do Google e avisar: 1b.
- `app/financeiro/routes.py` — uma linha no `pipeline()` Jinja.
- `app/models.py` — só a docstring de `is_cancelled` (:400-407), que mente.
- *[crítica de completude, 02/10]* `app/api/agenda_read.py` — `_group_block` ~~com `situacao` nos
  satélites~~ *[conferência da segunda rodada: sem o dia cancelado no principal vivo — lista
  acima]* (premissa 22). `app/financeiro/vendas_ops.py` e `app/api/financeiro_read.py` — rótulo
  "(N eventos)" só com os vivos. `app/calendar/routes.py` — `_talent_time_conflict` com o filtro
  (premissa 23); `create_ensaio` Jinja (`:2518`) com a recusa (Q2 = B).
  `app/api/formularios_admin_read.py` e `app/figurino/producao_ops.py` — `event_situacao` ao lado
  de `event_title` (premissa 24). Q5 = B (respondida): `app/calendar/casting_ops.py`,
  `app/calendar/event_ops.py` (`ensure_feedback_token`), `app/api/feedback_write.py`,
  `app/figurino/producao_ops.py` (`_resolver_evento`) e as traduções em `app/api/agenda_write.py`.

**Frontend interno** (`frontend/apps/internal/src/`)

*[reescrita em 06/10, segunda rodada]*

- `components/SeloSituacao.tsx` — o ramo do cancelado, se a 1b não o levar (o do pedido de
  exclusão fica com a 2a).
- Agenda (`AgendaToolbar.tsx`, `AgendaPage.tsx`, `CalendarGrid.tsx`, `AgendaListView.tsx`,
  `DayTimelineView.tsx`, `lib/agenda.ts`) — **nenhum**: o Dia e a busca mudam no servidor (Q6 =
  A, sem botão).
- `pages/VendasPipelinePage.tsx`, `lib/vendas.ts` — o card (números, lista com links, link para a
  página).
- `pages/FinanceiroDashboardPage.tsx`, `lib/financeiro.ts` — o card.
- `pages/EventosCancelamentosPage.tsx`, `lib/eventOps.ts`, `lib/navigation.tsx` — filtros, busca,
  colunas, `no_banco`, texto de erro, `useCancelamentos({mes, devolucao})`, menu.
- `pages/ClientDetailPage.tsx`, `lib/clientes.ts` — sublinha do total e selo no histórico de
  formulários. `pages/TalentDetailPage.tsx`, `lib/talents.ts` — **nenhum**.
  `pages/GastosExtrasPage.tsx`, `lib/gastos.ts` — selo pelo campo da 1b; o select com o vínculo
  atual.
- `components/EventDetail/EnsaioSection.tsx` — `vincular.error` e a recusa de "Agendar ensaio".
  `components/nfc/AssociarDialog.tsx` e `components/EventDetail/AgruparEventosDialog.tsx` —
  **nenhum**. *[06/10, Q3 = C; corrigido na conferência de 06/10]* A lista de ensaios do show no
  `EnsaioSection.tsx` não muda (o ensaio do show cancelado sai do banco pela 1b).
- A seção do presente 3D, o painel "Pré-contrato" e a seção de casting da tela do evento, e o
  botão do link de avaliação — a recusa com o motivo (Q2 e Q5 = B; arquivos a localizar no plan).
- *[13/10, Q7]* As seções de `components/EventDetail/` (`LogisticaSection`, `ObservacoesSection`,
  `CastingSection`, `FigurinoSection`, `EnsaioSection`, `Presente3DSection`, `FeedbackSection`,
  `ComercialSection`, `FinanceiroSection`) com `somente_consulta` e a `can_edit_venda_cancelado`
  da 1b. Nenhum tipo novo: `flags` já é `Record<string, boolean>` (`lib/agenda.ts:368`). Os
  painéis de venda só leem `can_edit_venda_cancelado`
  quando `somente_consulta` vem verdadeira; sem ela (servidor velho na janela do deploy) a tela
  fica como hoje. *[Quarta rodada]* Com a Q11 = C, `ColecoesComerciaisPanel.tsx` (acréscimos) e o
  painel "Reembolsos" de `FinanceiroSection.tsx` também abrem pela flag da 1b; com a Q10, a
  `CastingSection` mostra "Tirar da escala" e o WhatsApp pela `show_casting`.
- `components/EventDetail/EventHeader.tsx` — só a frase final da caixa, se a 1b não a escrever
  (onde está o cancelado e o que se faz na tela — Frontend, item 8); *quarta rodada, Q9 = A*: a
  linha do motivo e do autor só quando vierem preenchidos.
- *[13/10, quarta rodada — Q10]* `pages/DashboardPage.tsx` e `lib/types.ts` — o bloco "Eventos
  cancelados — excluir e avisar" (Frontend, item 13).
- *[crítica de completude, 02/10]* ~~`components/EventDetail/ComercialSection.tsx` (`:1052`, selo no
  dia cancelado do grupo)~~ *[conferência da segunda rodada, 06/10: **nenhum** — o dia cancelado
  deixa de chegar do servidor ao painel do principal vivo]*; `pages/FormulariosAdminPage.tsx` (`:490`),
  `pages/FigurinoProducaoListPage.tsx` (`:497-499`) e `pages/FigurinoProducaoDetailPage.tsx`
  (`:617-619`) com o selo, e os tipos em `lib/figurinoProducao.ts` e na lib dos formulários
  (premissa 24); `lib/eventOps.ts` — invalidações de `useCancelarEvento`. Q5 = B (respondida): a
  seção de casting da tela do evento (motivo da recusa visível) e, no app **público**
  (`frontend/apps/public`), `pages/AvaliarPage.tsx` e `lib/feedback.ts` com a mensagem de
  cancelado. `/3d/tags` (premissa 20) com o selo.

**Portal**: ~~nenhum arquivo~~ *[conferência da segunda rodada, 06/10]* `app/api/portal_figurino.py`
(ou `app/talent_portal/portal_ops.py`, `get_figurino`) — a recusa do cancelado; e, no app
`frontend/apps/portal`, `pages/PortalFigurinoPage.tsx` — a frase do servidor no lugar do texto
fixo.

**Docs**: `docs/01_SISTEMA_E_BANCO.md` (§2.2 linha 221; §3.3, §3.4, §3.6, §3.7, §3.8, §3.13.2b;
§4.3), `docs/02_MAPA_DE_PAGINAS_E_UX.md`
(agenda :330-341, evento :445-460, Dashboard, DRE, Cancelamentos :1749, fichas, Gastos, seletores,
menu), `docs/03_HISTORICO_MUTACOES.md` (entrada + índice), `docs/04_GUIA_DE_DOMINIOS.md`
(invariante), `docs/05_DIVIDA_TECNICA.md` (74; o que sobrar). *[crítica de completude, 02/10]*
`docs/00_MAPA_DO_SISTEMA.md` §4 (`:102`, linha do papel FINANCEIRO).

**Scripts**: `specs/<NNN>-…/verify_<NNN>.py` (novo). Nenhum script de produção, nenhuma migration.

## 6. Verificação

`verify_<NNN>.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), login só pela API, no molde do `verify_303.py`
(guarda de ambiente, `cenario(bloco, nome, fn)`, `_no_banco` por conexão separada, usuários
descartáveis por `_usuario(sufixo, *papeis)`, `limpar()` no `finally`). Como o espelho **não tem
nenhum cancelado** (seção 3), o verify cria o seu: evento descartável sem `google_event_id` (ou com
o `GoogleFalso` da 303, porque `cancelar_evento` chama `delete_event` quando há id), cancelado pelo
endpoint da 1b com devolução "Parte" (o exemplo da spec: venda 2.000, pago 1.000, devolvidos 600,
retido 400, comissão 18, BV 40 — *[06/10]* coerente com a 1b-Q2, que faz BV e comissão do
cancelado proporcionais ao retido: 90 e 200 × 400/2.000; usar o exemplo que a 1b fixar). *[06/10,
1b-Q4]* O talento descartável escalado no evento tem cachê **não pago**: com cachê pago a 1b
recusa o cancelamento (409 `cache_pago`, "evento com cachê já pago não se cancela"). Quatro
usuários descartáveis com papel **único** (COMERCIAL,
FINANCEIRO, CASTING, FIGURINO): as flags respeitam o "Ver como", os gates não. *[06/10, segunda
rodada]* Como o desenho agora é "não aparece", quase todo cenário de leitura é um "deve falhar" de
visibilidade: cada um procura o cancelado pelo `id` e pelo título único e prova que ele **não**
está, com um controle vivo que **está** na mesma consulta (sem controle, "não veio" passa verde
com a consulta quebrada); e cada um tem a prova por mutação contra a `main`, onde o Dia, a busca,
as duas fichas, as filas do 3D e os três seletores ainda o trazem.

**Leitura**

- Cenário 37 *[reescrito em 06/10, segunda rodada]* — agenda e busca: o cancelado ausente de
  `events` e de `by_day` em `/api/agenda?ym=`, do Dia (`/api/agenda/day/`) e da busca
  (`/api/agenda/search?q=<título único do cancelado>` → lista vazia; controle: um evento vivo com o
  mesmo prefixo vem). **Deve falhar** quem tenta trazê-lo de volta: `&incluir_cancelados=1` no
  mês, no Dia e na busca devolve o mesmo payload que sem o parâmetro (Q6 = A: o parâmetro não
  existe). Quatro eventos no mesmo mês (um com pedido de exclusão, um marcado, um cancelado, um
  marcado **e** cancelado): a agenda traz só os dois primeiros (`exclusao_solicitada`,
  `sumiu_do_google`); os dois cancelados têm `situacao: "cancelado"` no detalhe
  (`GET /api/events/<id>`) e aparecem uma vez cada em `/api/events/cancelamentos` — nunca
  `sumiu_do_google` no quarto; a faixa (`/api/events/sumidos-google`) conta 1 marcado (a contagem
  de pedidos que a 2a-Q1 = B põe na mesma faixa é cenário da 2a). O evento com pedido pendente
  continua em tudo (agenda, busca, seletores), com `situacao: "exclusao_solicitada"` — o pedido
  não esconde nada (2a-Q4 = C: é por essa situação que a 2a desenha "Cancelamento pedido").
- Cenário 39 — `GET /api/events/cancelamentos` como FINANCEIRO real: 200; linha do exemplo com
  `pago` 1000, `devolucoes` com um item `nao_pago` de 600, `retido` 400, `comissao_retido` 18, `bv`
  40, `total_retido` 400. Duas devoluções no mesmo evento (alteração da 1b): as duas aparecem e
  `devolvido` é a soma. `mes` do cancelamento traz, o mês seguinte não; `devolucao=nao_pago` traz,
  `pago` não, e inverte depois de pagar na Planilha; cancelado sem devolução só em `devolucao=sem`;
  `mes=2026-13` → 400.
- Cenário 40 (telas) *[reescrito em 06/10, segunda rodada]* — **dinheiro sem a linha**: no mês do
  cancelamento, `GET /api/vendas/pipeline` não traz o cancelado em `eventos[]` (nem com
  `incluir_cancelados=1`, que é ignorado); `cancelamentos.quantidade` 1, `retido` 400,
  `comissao_retido` 18 (nunca 90), `bv` 40, a lista com o evento e o `event_id` dele; e **uma
  fonte só**: `cancelamentos.retido == kpis.retido_cancelamentos` (1b) e o `total_vendido` é o da
  `main` + 400. Como Superadmin e como FINANCEIRO, os oito campos; como COMERCIAL real, os **seis**
  (Q1 = B: sem `imposto` nem `efeito_resultado`). No mês original do evento, nada (nem card nem
  linha). DRE: `eventos[]` com o mesmo número de linhas da `main` (sem o cancelado);
  `paineis.cancelamentos.retido == dre.realizado.retido_cancelamentos` == 400 — a diferença entre
  a soma da tabela e a Receita Bruta é exatamente o card; com `incluir_cancelados=1`, os dois
  payloads iguais aos sem ele (Q6 = A). **Fichas**: `GET /api/clientes/<id>` sem o cancelado em
  `events`, `event_count` sem ele, `cancelamentos: {quantidade: 1, retido: 400}`; `GET
  /api/talents/<id>` do talento escalado sem o cancelado em `history.items` e com os quatro
  números sem ele — `total_events` e `total_earned` de antes do cancelamento menos o evento e o
  cachê, `characters_done` sem o personagem que só ele fazia ali, `last_event` apontando para o
  anterior quando o cancelado era o mais recente. **Gastos**: `GET /api/gastos` traz a devolução
  com o nome do evento e o campo de cancelado da 1b; `GET /api/gastos/eventos?date=<data do
  cancelado>` não o traz (controle vivo na mesma data vem). **Seletores**: `GET
  …/grupo/candidatos?q=<título do cancelado>` não o traz; a busca usada pelo vínculo de ensaio e
  pela tag NFC também não (é a mesma do cenário 37).
- Jinja: `GET /vendas/` e `GET /agenda/day/<data do cancelado>` direto no Flask com a sessão do
  Superadmin — o HTML contém o título único de um evento vivo de controle e **não** contém o do
  cancelado (âncora pelo título; prova por mutação contra a `main`, onde aparece). E o aviso de
  conflito: talento escalado no cancelado não ganha "já em …" ao ser escalado noutro evento no
  mesmo horário, pela API e pela tela Jinja do evento (`event_detail`); controle com evento vivo.

**Escrita (conferida por conexão separada — hotfix 257)**

- Cenário 38, todos **devem falhar**: (1) ensaio órfão descartável + `POST /api/ensaios/<id>/
  vincular` com pai cancelado → 400 com `fields.parent_event_id`, e `parent_event_id` continua
  nulo no banco; (2) `PATCH /api/3d/nfc/<tag>` com o cancelado → 400 com `fields.event_id` e
  `tag.event_id` inalterado — usar tag **de estoque** existente e restaurar o `event_id` original
  no `finally` (tag não se apaga); reenviar o `event_id` que a tag já tem → 200; (3) `POST
  /api/events/<vivo>/grupo` com o cancelado em `target_event_ids` → 409 e `group_leader_id` nulo.
  Controle positivo: as três operações com evento vivo **e** com evento marcado passam.

**Conforme as respostas da seção 7** *[acrescentado na revisão de negócio de 02/10]*

- Q2 = B (respondida em 06/10, segunda rodada) — todos **devem falhar**: o show cancelado ausente
  das pendências de presente e da Fila 3D (o presente já vinculado continua em
  `event_3d_gifts`); agendar ensaio (`POST /api/events/<id>/ensaios` e a rota Jinja) e vincular
  presente (`POST /api/events/<id>/3d-gifts`) no cancelado → 409 `codigo: "cancelado"` com o
  motivo, e nada gravado (nem no Google: `GoogleFalso` sem chamada); formulário de teste na data do
  cancelado, com o telefone da cliente dele → **não** se liga sozinho; o vínculo manual por
  `/formularios` e pelo painel "Pré-contrato" (`PATCH /api/events/<id>/form-response`) → 409, e
  `form_responses.event_id` continua nulo (conexão separada); desligar um formulário já ligado ao
  cancelado → 200. Controle positivo com evento vivo na mesma data **e** com evento com pedido de
  cancelamento pendente (o pedido não bloqueia nada — só o cancelamento).
- *[06/10; corrigido na conferência de 06/10]* Q3 = C (respondida): cancelar o ensaio junto
  (tirá-lo do banco e do Google) e avisar quem o marcou e os artistas escalados é cenário do
  verify da **1b**. Aqui, regressão sobre a semente: o show do exemplo com um `_ensaio_filho`
  (`verify_303.py:773`, por INSERT, sem Google), cancelado pela 1b — o ensaio não volta em lugar
  nenhum: nem em `/api/agenda` e no Dia (com ou sem parâmetro), nem na busca, nem em
  `ensaios[]` do show, nem em `/api/events/cancelamentos` (só a linha do show, `total_retido`
  400); o card do pipeline e da DRE fica com `quantidade` 1. Legado: ensaio de um show **vivo**
  cancelado por `UPDATE` direto, em conexão separada (com a 1b o `POST …/cancelar` recusa
  ENSAIO; é o estado que só o cancelamento antigo deixa, como o "marcado e cancelado" abaixo):
  some de `ensaios[]` do show e o show cai em "falta agendar", não em "agendado"; some da agenda e
  da busca e aparece na página de Cancelamentos *[06/10, segunda rodada: dizia "com
  `incluir_cancelados=1` volta na agenda com o selo"]*; controle com ensaio vivo. `_send_falso`
  sem chamada a mais do que a 1b manda; `limpar()` apaga o ensaio legado.
- Premissa 19: `GET /api/events/cancelamentos` como FINANCEIRO traz `pendentes` preenchido.
  Premissa 20: a tag ligada ao cancelado sai da listagem de tags com a situação do evento.
  Premissa 24: o formulário já ligado ao cancelado traz `event_situacao` na lista de formulários
  e no histórico da ficha da cliente; o pedido de figurino idem.
- Premissa 32 *[06/10, segunda rodada]*: `GET /api/events/<id>` do cancelado como COMERCIAL,
  CASTING e FIGURINO reais → 200, com a caixa do cancelado e os blocos de dinheiro só pelas flags
  da 1b — o link do card e do aviso da 2a abrem a tela.

**RBAC ("deve falhar")**

- `GET /api/events/cancelamentos` como FIGURINO e como COMERCIAL reais → 403; como FINANCEIRO →
  200; FINANCEIRO no endpoint de alterar devolução da 1b → 403 (só prova que a leitura não abriu a
  escrita).
- `GET /api/vendas/pipeline` como COMERCIAL (vendedor comum): o card só com os próprios
  cancelados (escopo do servidor), sem `imposto`/`efeito_resultado` (Q1 = B); a mesma vendedora
  pedindo `seller_id` de outra → só os próprios.
- *[06/10, segunda rodada]* Ninguém traz o cancelado de volta à agenda ou à busca por parâmetro:
  `incluir_cancelados=1` como Superadmin, Comercial e revendedor EducaManto → mesmo payload que
  sem ele, na agenda, na busca, na lista de vendas e na DRE (Q6 = A).

**Regressão (o que não pode quebrar)**

- Mês **sem** cancelado: `/api/agenda`, `/api/agenda/day` e `/api/agenda/search` devolvem payload
  idêntico ao da `main`; prova por mutação do Dia e da busca: contra a `main`, o GET devolve o
  cancelado (é o defeito de hoje).
- Talento sem evento cancelado: `GET /api/talents/<id>` idêntico ao da `main`; cliente sem
  cancelado: idêntico fora de `cancelamentos` (quantidade 0); `GET /api/gastos` idêntico ao da 1b.
- `scripts/db/verify_145_agenda_read.py` escolhe o evento de referência sem olhar cancelamento
  (`:67-71`) e exige que o Dia o traga (`:107-108`): com um cancelado como o mais recente do
  espelho, falha por causa desta entrega, não por defeito — ajustar a escolha (ou anotar) ao rodar
  de novo.
- Pipeline e DRE do mês sem cancelado: iguais à `main` (os cenários de pipeline do `verify_205.py`
  :1181 e :1298 consomem o mesmo endpoint — rodar de novo); `cancelamentos.quantidade` 0 e lista
  vazia.
- Verifies antigos que passam pelos mesmos caminhos (em `scripts/db/`, gitignored — rodar de novo):
  `verify_cancelamento_evento.py` (224: `:142` exige **403 do Comercial** em
  `/events/cancelamentos`, `:143-145` lê `pendentes` como Superadmin, `:221-228` chama
  `build_agenda_month` e `list_closed_sales` sem argumento novo e exige o cancelado **fora** — só
  passa se os padrões continuarem escondendo), `verify_145_agenda_read.py` (`:77, :106` paridade
  de ids com `_query_month_events`; `:107-108` o Dia), `verify_196_dashboard_comercial.py`,
  `verify_156_…`, `verify_157_…` e `verify_189_…` (pipeline e DRE). Nenhum deles compara o conjunto
  de chaves do payload — chave nova não os quebra.
- Evento marcado (não cancelado) continua visível nas três visões, na busca e nos seletores, com
  o selo dourado. *[06/10, segunda rodada: saiu "o Comercial continua achando o cancelado pela
  busca" — não acha mais; acha pelo card, cenário 40.]*

**Acréscimos da crítica de completude (02/10)**

- **Molde e semente** — além dos helpers já citados, reusar do `verify_303.py`: o disjuntor de
  rede (`:191-217` — qualquer conexão fora de `localhost` falha e fica registrada), `_send_falso`
  (`:511`), `_talento` (`:631`), `_escalar` (`:740`, que preenche vaga criada pelo sistema — nunca
  `EventRole` com nome inventado), `_grupo` (`:767`) e `_ensaio_filho` (`:773`, por INSERT, sem
  Google). O talento e a cliente das fichas são **descartáveis** — nunca um talento real do
  espelho, mesmo com o e-mail travado. `limpar()` apaga também o que o cancelamento da 1b cria
  para o evento descartável: a devolução, as linhas de comissão e de estorno, as tabelas de
  congelamento da 1b (nomes a conferir depois do merge), `event_logs`, `audit_logs` e os avisos
  do sino.
- **"Marcado e cancelado" não nasce mais pelo endpoint**: a 1b tira a marca ao cancelar (plano da
  1b `:790`, `:1378`). O quarto evento do cenário 37 é montado por `UPDATE` direto, em conexão
  separada — é o estado legado que a precedência de `situacao` protege; a spec diz que ele só
  existe assim.
- **Classes de cenário que faltavam** (um cenário cada):
  - *Vazio* — mês sem cancelado no pipeline e na DRE: `cancelamentos.quantidade` 0 (a tela não
    desenha o card); `GET /api/events/cancelamentos?mes=<mês sem nada>`: lista vazia e
    `total_retido` 0.
  - *Erro* — `devolucao=xyz` → 400 com `fields.devolucao`; `incluir_cancelados=talvez` → 200,
    ignorado (o parâmetro não existe, Q6 = A).
  - *Retido zero* — cancelado com "Tudo" devolvido: item do card com `retido` 0 e a venda original
    preenchida; conta na `quantidade`.
  - *Grupo* *[corrigido na conferência da segunda rodada, 06/10 — dizia "traz o dia com `situacao:
    "cancelado"` em `group.satellites[]`"]* — principal vivo + um satélite cancelado + um vivo:
    `GET /api/events/<principal>` **não** traz o cancelado em `group.satellites[]` e traz o vivo
    (controle na mesma resposta; prova por mutação contra a `main`, onde vem); o dia cancelado
    continua com `group_leader_id` no banco (conexão separada); `GET /api/events/<satélite
    cancelado>` abre, com o caminho de volta ao principal; o `group_label` do pipeline e da DRE conta só
    os vivos; o satélite cancelado não vem em `grupo/candidatos` de outro grupo, e `POST …/grupo`
    com ele → 409 (regra da 1b).
  - *Conflito de agenda* — talento descartável escalado no cancelado; criar outro evento no mesmo
    horário com ele não devolve o aviso "já em …"; controle: com evento vivo, o aviso vem.
  - *Evento no passado* — `start_at` no mês anterior e cancelado hoje: a agenda do mês anterior não
    o traz; o card e a página o trazem no mês corrente, não no
    anterior.
  - *Concorrência* — busca do seletor feita com o evento vivo, cancelamento, e só então o `POST
    …/vincular` → 400: a recusa não depende do que a tela tinha na mão.
  - *[06/10, segunda rodada]* *Seletor com vínculo atual* — gasto ligado ao cancelado (a devolução
    da semente): `PATCH` do gasto reenviando o mesmo `event_id` → 200 e o vínculo fica; ligar um
    gasto **novo** ao cancelado por chamada direta → 200 (não é recusa, premissa 29); a lista do
    dia não o oferece.
  - *Devoluções em dois estados* — uma paga e uma não paga no mesmo evento: aparece em
    `devolucao=pago` **e** em `devolucao=nao_pago`, uma vez em cada; `total_retido` não dobra.
- **RBAC — os "deve falhar" que faltavam**: anônimo → 401 em `/api/agenda`, no Dia, na busca, no
  pipeline, na DRE e em `/api/events/cancelamentos`; REVENDEDOR_EDUCAMANTO em
  `/api/events/cancelamentos` → 403 (o guard do papel libera o prefixo; quem barra é a view);
  COMERCIAL em `/api/financeiro/dashboard` → 403 (o card não abre a DRE); CASTING em
  `/api/clientes/<id>` → 403. Revendedor em `/api/agenda` e na busca → 200 **sem** o cancelado
  *[06/10, segunda rodada: antes o revendedor podia pedi-lo com o parâmetro; com a Q6 = A, de 13/10,
  não volta]*.
- **Q5 = B (respondida em 06/10, segunda rodada)** — todos **devem falhar**: escalar (`POST
  /api/events/<id>/roles` com talento, `…/assign`) e reenviar convite no cancelado → 409
  `codigo: "cancelado"`, `_send_falso` sem chamada e `invite_status`/`talent_id` inalterados no
  banco; desescalar passa (*quarta rodada*: só como Casting ou Superadmin — cenário do pedido ao
  Casting, abaixo). `feedback-link` → 409; `GET /api/avaliar/<token>` de cancelado com
  token gerado antes → 410 com a frase de cancelado, e o `POST` → 410 sem gravar em
  `client_feedbacks`. Pedido de figurino novo com o cancelado → 400; editar um pedido já ligado
  sem trocar o evento → 200. Controle: as mesmas ações num evento com **pedido de cancelamento
  pendente** passam (o pedido não é cancelamento).
- *[Conferência da segunda rodada, 06/10 — Q4, "não deve ficar mostrando para o talento"]* **Deve
  falhar**: o talento descartável escalado no cancelado, logado no portal, em `GET
  /api/portal/events/<cancelado>/figurino` → recusa com "Este evento foi cancelado." e nenhuma
  ficha nem título no corpo; o talento **não** escalado continua recebendo o 403 de hoje (a ordem
  da 302); controle: o mesmo talento num evento vivo → 200 com a ficha.
- *[13/10]* **Q7 = A, com os dados de venda** — no cancelado da semente, conferido por conexão
  separada:
  - **Deve falhar** (409 `codigo: "cancelado"`, nada gravado): uma rota de cada linha da tabela
    "Trava" (Backend, item 10) — `PATCH /api/events/<id>/logistics`, `POST …/observations`,
    `PATCH …/basico`, `PUT …/clients`, `POST …/contracts`, `POST …/confirm`, `POST
    /roles/<id>/transporte`, `POST /roles/<id>/payment-status`, `PATCH …/grupo` (renomear) — como
    Superadmin real (a trava vale para todo papel); `GET /figurinos/print-event/<id>` no Flask →
    não imprime (redireciona com o motivo); a ação Jinja `save_logistics` pelo `POST
    /events/<id>` do Flask (`calendar_bp`, sem prefixo) → nada gravado (o `flash` com o motivo).
    Prova por mutação contra a
    `main`, onde todas gravam.
  - **A trava não alcança as portas da 1b** (regressão; quem pode e os números são do verify da
    1b): como Superadmin real, `PATCH …/comercial` (valor da venda), `POST …/invoices`,
    comprovante novo da multa contratual (`POST …/payments`) e `POST …/multas` passam com a 1c no
    ar — nenhum deles devolve a frase "a tela fica só para consulta". A ação Jinja
    `update_comercial` também chega à 1b. *[Quarta rodada, Q11 = C]* Também `PUT …/acrescimos`
    (recebedor e PIX do BV) e `POST …/reimbursements` passam como Superadmin real, sem a frase da
    trava; como COMERCIAL real, os mesmos → 409 da 1b (Q8 = A: só o Superadmin; quem pode e os
    números — vendedor novo recebendo o retido, acréscimo refazendo as contas — são do verify da
    1b).
  - **Desfazer passa** para os papéis de hoje: desligar o formulário, soltar o presente 3D.
    `DELETE /roles/<id>` **deve falhar** (não estava entre os livres da opção A).
  - *[Quarta rodada, Q10 — o pedido ao Casting]* Semente: o cancelado com dois talentos
    descartáveis escalados (um com convite aceito, um pendente) e um terceiro que recusou, mais a
    vaga de presença. (1) **Sino**: depois do cancelamento da 1b, os usuários CASTING
    descartáveis têm uma notificação do `kind` novo, com o link `?aba=producao` e o corpo com os
    dois nomes (não o que recusou); o COMERCIAL e o FIGURINO descartáveis, nenhuma — se a 1b não
    o levar, o cenário é daqui. (2) **Pendência**: `GET /api/dashboard` como CASTING traz em
    `casting.cancelados_a_avisar` os dois escalados e só eles (controle: um escalado de evento
    vivo na mesma data **não** vem nela e continua nas listas de sempre); como FIGURINO, sem o
    painel de casting (como hoje). (3) **Tirar da escala**: `POST /roles/<id>/assign` sem
    talento como FIGURINO e como COMERCIAL reais → 403, `talent_id` inalterado (**deve
    falhar**); como CASTING real → 200, `talent_id` nulo, a vaga continua (conexão separada), a
    linha sai da pendência; com talento ou cachê no corpo → 409 `cancelado`; tirado o segundo, a
    pendência fica vazia e a notificação do pedido está lida para os dois CASTING (`read_at`
    preenchido). (4) **E-mail de remoção** (*quinta rodada*, Q12 = A): `_send_falso`
    (dublê de `send_removal_email`) sem chamada nas duas remoções; prova por mutação contra a
    `main`, onde a remoção chama; controle: a remoção de um escalado de evento **vivo** chama o
    dublê uma vez (a regra de hoje não muda fora do cancelado). (5) **Multa tardia**: com os dois já tirados, `POST …/multas`
    para um deles → 200 e o Gasto Extra com o nome e o PIX dele (lista do ato — cenário da 1b,
    aqui como regressão).
  - **Flags**: `GET /api/events/<id>` do cancelado → `somente_consulta: true`, `can_edit_event`,
    `can_edit_core`, `can_confirm`, `can_group`, `can_manage_3d` falsas (a
    `can_edit_venda_cancelado` é da 1b); do evento vivo → sem `somente_consulta` e as flags de
    hoje.
  - **Controle — o pedido não trava**: as mesmas escritas num evento com pedido de cancelamento
    pendente (2a) → 200, como num vivo.
- *[13/10; quarta rodada: Q9 = A]* **Q9** — `GET /api/events/<cancelado>` como CASTING e
  FIGURINO reais → `cancellation_reason` e `cancelled_by` nulos e `cancelled_at` preenchido
  (**deve falhar** quem tenta ler o motivo); como COMERCIAL, FINANCEIRO e Superadmin →
  preenchidos; Superadmin com "Ver como" Casting → nulos (a flag segue a impersonação); prova por
  mutação contra a `main`, onde vêm para todos.
- **Regressão** — rodar de novo o `verify_303.py` (o Dia que ele consulta é de evento marcado, e
  o Mês padrão não muda) e o verify da 1b (pipeline e DRE sem o parâmetro têm de continuar
  iguais; o cancelamento dela é a semente daqui).
- **Tela aberta, a mais** — *[06/10, segunda rodada]* o card nas duas telas (como Superadmin e
  como Comercial, com a lista e os links; o link para a página filtrada só para quem a abre);
  página de Cancelamentos filtrada, com a busca, vazia, e a 1024 px; o painel "Grupo comercial" de
  um principal vivo com um dia cancelado (o dia não aparece; o rótulo conta só os vivos —
  *[conferência da segunda rodada: dizia "a lista de dias do grupo com um dia cancelado"]*); o select de Gastos Extras de um gasto ligado ao cancelado (mostra o evento,
  não "Sem evento vinculado"); a tela do evento cancelado tentando escalar, agendar ensaio,
  vincular presente, ligar pré-contrato e gerar link de avaliação (Q2 e Q5) com a aba aberta
  antes do cancelamento; *[13/10, Q7]* a tela do cancelado aberta depois, como Superadmin e como
  Comercial — sem os botões que gravam, com o desfazer, os painéis de venda (com o vendedor, os
  acréscimos e os reembolsos — Q11 = C) editáveis só para o Superadmin (Q8 = A; a frase para os
  outros), a multa ao elenco da 1b à vista, e a caixa vermelha dizendo o que se faz ali — como
  Comercial com o motivo e o autor, como Casting sem (Q9 = A); *[quarta rodada, Q10]* a Home como
  Casting com "Eventos cancelados — excluir e avisar" (o link do WhatsApp abre com a mensagem;
  "Tirar da escala" tira a linha) e a escala do cancelado na tela dele, com "Tirar da escala"
  para o Casting e só leitura para o Figurino; a página pública de avaliação de cancelado no celular. *[06/10, Q3 = C; corrigido na conferência de
  06/10]* A tela do show cancelado sem o ensaio na lista (a 1b o tirou); a tela de um show vivo
  com o ensaio legado cancelado fora da lista.

**Portões além do verify**: `npm run typecheck` (três SPAs — a pública muda pela Q5, o portal pela
ficha de figurino; `EventoStatus` e `SalePaymentStatus` não mudam, Q6 = A), `ruff
check`, e-mail real travado (quem trava é o `_suppress_mail` de
`app/config.py:100-118`, pelo banco em `localhost` → `MAIL_SUPPRESS_SEND`, `:253`; o
`MANTO_SEM_THREADS=1` só desliga as threads de fundo, `app/__init__.py:933`; o cancelamento da 1b
avisa o elenco e, com a Q3 = C, quem marcou o ensaio; *quarta rodada*: e a remoção pelo Casting
no cancelado, Q12 = A (*quinta rodada*) — conferir zero envio), e **tela aberta**
(`manto-conferir-tela`) *[reescrita em 06/10, segunda rodada]*: agenda nas três visões e a busca
num mês com um cancelado (ele não aparece; o marcado aparece com o selo dourado), nos dois temas;
Dashboard Comercial como Superadmin e como Comercial (o card, sem linha cancelada na lista); DRE
(o card e a linha "Retido de cancelamentos" da 1b); página de Cancelamentos como Financeiro (menu,
filtros na URL, busca, "no banco"); fichas de cliente (sem o cancelado, com a sublinha) e de
talento (sem o cancelado); Gastos Extras (selo e select); os seletores sem o cancelado; `/3d/tags`,
formulários e figurino com o selo na coisa ligada; a tela do cancelado só para consulta, com os
painéis de venda (Q7) e as recusas; *[quarta rodada]* a Home do Casting com a pendência "excluir
e avisar" e o link do WhatsApp; a página
pública de avaliação de 320 a 430 px; *[conferência da segunda rodada]* o painel "Grupo
comercial" de um principal vivo sem o dia cancelado, e a ficha de figurino do portal de um
cancelado no celular (a frase "Este evento foi cancelado.", não "Você não está escalado"; o
`typecheck` passa a cobrir o portal também por esta mudança). Sem tela de botão (Q6 = A).

## 7. Dúvidas de implementação (para o dono responder)

Só o que muda regra ou escopo e que nem o código nem o espelho respondem. D30–D36 e as respostas
de 30/09 não se reabrem; a ordem 303 → 1b → 1c é do relatório de integração e vai como premissa.
Revisadas em 02/10 (seção 11): da mais importante para a menos; a pergunta sobre o Financeiro e a
fila de pedidos saiu (o código e o espelho respondem — premissa 19) e entrou a do ensaio já marcado.
*[06/10]* A Q3 foi respondida (C); Q1, Q2, Q4 e Q5 seguem abertas. *[06/10, segunda rodada]* Q1,
Q2, Q4 e Q5 respondidas (B, B, A e o histórico, B); a resposta da Q4 abriu a **Q6** (o botão
"Mostrar cancelados") e as da Q2, Q4 e Q5 juntas abriram a **Q7** (a tela do cancelado fica só
para consulta?), no fim desta seção. *[13/10, terceira rodada]* Q6 = A e Q7 = A com os dados de
venda editáveis; a resposta da Q7 abriu a **Q8** (quem mexe nos dados de venda do cancelado) e a
2a-Q6 abriu a **Q9** (quem vê o motivo do cancelamento), no fim desta seção. *[Revisão de
fidelidade, 13/10]* A resposta da Q7 abriu também a **Q10** (tirar da escala no cancelado, que a
opção A deixava livre e a multa tardia precisa) e a **Q11** (vendedor, acréscimos com o PIX do BV
e reembolsos: dados de venda ou não), que o plano tinha decidido sem pergunta. *[13/10, quarta
rodada]* Q8 = A, Q9 = A, Q11 = C e Q10 com fluxo novo (o cancelamento pede ao Casting que exclua
os escalados e os avise pelo WhatsApp); a resposta da Q10 abriu a **Q12** (o e-mail automático do
cancelamento e o e-mail de remoção ao lado do WhatsApp), no fim desta seção. *[13/10, quinta
rodada]* Q12 = A — o e-mail do cancelamento continua e a remoção no cancelado não manda o
segundo. **Nenhuma dúvida aberta**; nenhuma pergunta nova.

### Q1 — No Dashboard Comercial, a vendedora vê no card "Cancelamentos do período" também o imposto e o efeito no resultado da empresa, ou só os números da venda dela (quantidade, pago, devolvido, retido, comissão e BV)?

**Por que importa:** você decidiu em 29/09 que a DRE e o Dashboard Comercial ganham o mesmo card.
Na DRE só entra quem já vê custo e lucro (hoje, os 3 Superadmins; o papel Financeiro não tem
nenhum usuário). No Dashboard Comercial entram também as 3 vendedoras, cada uma vendo só os
próprios cancelados — e essa tela, de propósito, não mostra custo nem lucro (feature 196). Dos
números do card, "imposto" é custo e "efeito no resultado" é lucro; o BV é custo também, mas é a
própria vendedora quem o lança no evento. O rascunho listou os oito números para as duas telas sem
fazer essa distinção. A resposta decide o que o servidor manda para a vendedora.

**Recomendado:** Opção B — mantém a regra da 196 (a vendedora nunca viu resultado da empresa
nesta tela) e entrega a ela tudo o que é da venda dela: quantos cancelados, quanto foi pago,
devolvido e o que falta devolver, quanto ficou retido, a comissão dela sobre o retido e o BV.

| Opção | Descrição |
|---|---|
| A | A vendedora vê os oito números, igual à DRE — inclusive imposto e efeito no resultado. |
| B | A vendedora vê seis: quantidade, pago, devolvido (e o que falta devolver), retido, comissão do retido e BV. Imposto e efeito no resultado só para Superadmin e Financeiro. |
| C | A vendedora vê quatro: quantidade, pago, devolvido (e o que falta devolver) e retido. Comissão do retido, BV, imposto e efeito no resultado só para Superadmin e Financeiro. |

**Resposta do dono:** B — "b" *(06/10/2026, segunda rodada)*

**Leitura:** a vendedora vê seis números no card (quantidade, pago, devolvido e o que falta devolver, retido, comissão do retido e BV); imposto e efeito no resultado só para Superadmin e Financeiro.

**Consequência no plano:** o servidor tira `imposto` e `efeito_resultado` do bloco do pipeline
para quem não é Superadmin nem Financeiro — seção 4 (Backend 3, contratos, Frontend 3), seção 6
(cenário 40 e RBAC); a vendedora acha os próprios cancelados pela lista do card (Q4).

### Q2 — Além de recusar ensaio, tag NFC e grupo, o evento cancelado também sai da Fila de Impressão 3D e das pendências de presente 3D, deixa de aceitar "Agendar ensaio" e "Vincular presente 3D" na tela dele, e deixa de receber formulário de pré-contrato?

**Por que importa:** a regra desta entrega é "em nenhuma tela o cancelado aparece como evento
normal", mas o rascunho só listou três lugares que passam a recusá-lo (vincular ensaio, tag NFC e
grupo). Ficaram cinco de fora. Quatro foram anotados como dívida na 303: hoje um show cancelado
continua como peça a imprimir na Fila 3D e como "falta vincular presente" para o Artista 3D (20
shows futuros estão nessa lista hoje), e a tela do cancelado ainda deixa agendar ensaio — que cria
um evento no Google Agenda — e vincular presente, que liga tags NFC por outro caminho, sem passar
pelo seletor que esta entrega bloqueia. O quinto apareceu nesta revisão: o formulário de
pré-contrato ainda se liga a evento cancelado — sozinho (mesma data + telefone da cliente) ou pela
mão da comercial. Se a cliente cancela e recontrata na mesma data, o formulário novo pode ir parar
no evento cancelado e sair da fila de formulários sem destino. (A sugestão de evento da feature
298 já ignora o cancelado; os dois caminhos mais antigos, não.) Fechar aqui custa pouco (três
tarefas a mais); deixar é manter trabalho de verdade sendo feito para um evento que não vai
acontecer. *[06/10]* Com a sua resposta à Q3 (o ensaio de show cancelado é cancelado junto), a
opção A deixaria agendar um ensaio **novo** no show já cancelado — e esse o cancelamento não
alcança mais: ele ficaria vivo, na agenda e no Google.

**Recomendado:** Opção B — fecha tudo na mesma entrega que traz o selo: o cancelado some da Fila
3D e das pendências (o presente já vinculado continua no evento, só sai da fila); agendar ensaio
ou vincular presente num evento cancelado passa a ser recusado, com o motivo na tela; e formulário
novo não se liga mais a evento cancelado (o que já estava ligado fica).

| Opção | Descrição |
|---|---|
| A | Só os três do rascunho (vincular ensaio, tag NFC, grupo). Fila 3D, pendências, as duas ações na tela do cancelado e o vínculo do formulário ficam como estão, anotados como dívida. |
| B | Também: o cancelado some da Fila 3D e das pendências de presente; "Agendar ensaio" e "Vincular presente 3D" num evento cancelado são recusados, com o motivo na tela; formulário de pré-contrato não se liga a evento cancelado (nem sozinho, nem à mão). |
| C | Como B, mas na Fila 3D o presente de evento cancelado continua aparecendo, riscado e com o selo "Cancelado" — o Artista 3D vê que foi cancelado e decide o que fazer com a peça já começada. Das pendências ele some. |

**Resposta do dono:** B — "B, porém um evento cancelado não deve ficar aparecendo no sistema poluindo as escolhas; isso é mais quando já tiver coisas associadas a um evento que é cancelado." *(06/10/2026, segunda rodada)*

**Leitura:** B — o cancelado some da Fila 3D e das pendências de presente; "Agendar ensaio" e "Vincular presente 3D" no cancelado são recusados, com o motivo; formulário não se liga a evento cancelado. E a regra geral: evento cancelado não aparece em nenhuma lista de escolha do sistema; o que esta pergunta trata é o que já estava ligado ao evento quando ele foi cancelado.

**Consequência no plano:** filas do 3D sem cancelado e recusas de agendar ensaio, vincular
presente e ligar formulário (esta em `apply_event_link`, cobrindo também o painel "Pré-contrato"
e a edição em bloco); a regra geral virou um filtro em `search_events` e outro em
`search_events_by_date`, que tiram o cancelado das seis listas de escolha, e saiu o desenho de
"mostrar bloqueado" — seção 2 (bloco de 06/10), seção 4 (tabela, Backend 5, 6 e 8, contratos,
Frontend 6, 7 e 11, "O que NÃO fazer"), seções 5 e 6, premissas 28 e 29, dívida 74 quitada.

### Q3 — Quando um show que já tem ensaio marcado é cancelado, o que acontece com o ensaio: continua na agenda como um ensaio qualquer, ganha o aviso "show cancelado", ou é cancelado junto?

**Por que importa:** esta entrega impede ligar ensaio **novo** a um show cancelado, mas não diz
nada do ensaio que **já estava** marcado. Hoje, cancelar o show não toca no ensaio: ele continua na
agenda interna e no Google Agenda como um ensaio normal, e a tela do ensaio mostra o nome do show
sem nenhuma marca — a equipe de Ensaio pode preparar um ensaio para um show que não vai acontecer.
(No portal o elenco já deixa de vê-lo: o ensaio aparece dentro do cartão do show, que some.) No
espelho há 16 shows futuros com ensaio marcado; nenhum cancelado ainda. Há um precedente: quando
um evento deixa de ser SHOW, o sistema já apaga os ensaios marcados dele, inclusive do Google
(feature 239) — é o que a opção C repetiria. Mas a opção C muda a entrega do dinheiro do
cancelamento (é ela que cancela), que sobe antes desta — por isso a resposta precisa vir antes
dela.

**Recomendado:** Opção B — é só sinal, que é o assunto desta entrega: o ensaio fica onde está e
quem abre a agenda ou a tela dele vê que o show foi cancelado. Tirar o ensaio da agenda e do Google
continua sendo decisão da produção, que sabe se o elenco vai aproveitar o ensaio para outro show;
e a entrega do dinheiro, que já é a maior e a mais arriscada, não ganha mais uma escrita no Google.

| Opção | Descrição |
|---|---|
| A | Nada muda: o ensaio continua como um ensaio normal; a produção o apaga ou remarca à mão. |
| B | O ensaio continua na agenda, mas com o aviso "Show cancelado" na agenda e na tela dele. Nada é apagado nem sai do Google. |
| C | O ensaio é cancelado junto com o show: sai da agenda e do Google Agenda no mesmo ato. Entra na entrega do dinheiro do cancelamento (a anterior a esta), não aqui. |

**Resposta do dono:** C, com aviso — "O ensaio também é cancelado. E avisa não só a pessoa responsável por marcar o ensaio no sistema como também os artistas já escalados." *(06/10/2026)*

**Leitura:** o ensaio é cancelado junto com o show (trabalho da 1b, não desta entrega), e o cancelamento avisa quem marcou o ensaio no sistema e os artistas já escalados.

**Consequência no plano:** saiu o desenho da opção B (aviso "Show cancelado"); o ensaio sai da
agenda e do Google com o show, pela 1b, e aqui não sobra ensaio cancelado para sinalizar — só
o legado, cancelado sozinho antes da 1b — seção 4 (Backend item 8, Frontend item 10), seções 5 e
6, premissa 27, dependência da 1b na seção 9, tamanho na seção 10; registro na seção 11 (06/10,
com a conferência).

### Q4 — Na ficha do talento, o evento cancelado deixa de contar nos quatro números do cabeçalho (Eventos, Personagens, Total faturado e Último evento), ou só no "Total faturado"?

**Por que importa:** o rascunho só manda tirar o cachê do cancelado do "Total faturado". Tirando
só ele, a ficha mostra "Eventos: 5" ao lado de um total de 4 eventos, e um show cancelado no
futuro vira o "Último evento" do talento — o cancelado aparecendo como evento normal na mesma tela
que esta entrega corrige. Os quatro números saem hoje da mesma lista de escalações, sem olhar se o
evento foi cancelado. Em qualquer opção a multa ou o cachê pagos ao elenco de um evento cancelado
em cima da hora continuam sendo gasto extra à parte, fora desses números (como hoje). *[06/10,
conferência]* Com a sua resposta na entrega do dinheiro (evento com cachê já pago não se cancela;
o cancelado em cima da hora pode ter cachê a pagar ao elenco como multa), essa multa nasce lá
como Gasto Extra por artista, ligado ao evento cancelado — é o desenho que aquela entrega
recomenda; quem recebe e quanto ainda são perguntas dela. Assim a multa não entra no "Total
faturado" em nenhuma das opções abaixo; se aquela entrega mudar a forma (cachê na escalação em
vez de gasto extra), esta pergunta volta a ser lida.

**Recomendado:** Opção A — os quatro saem do mesmo conjunto (escalações cujo evento não foi
cancelado); a lista do histórico continua mostrando o cancelado, riscado e com o selo. É a mesma
regra da Planilha, que não paga cachê de evento cancelado (a multa ao elenco, quando houver, vai à
Planilha como gasto extra, não como cachê da escalação).

| Opção | Descrição |
|---|---|
| A | Os quatro números ignoram o cancelado; o histórico continua mostrando o cancelado, com o selo. |
| B | Só o "Total faturado" ignora o cancelado (letra do rascunho); Eventos, Personagens e Último evento continuam contando — e o "Último evento" ganha o selo quando for um cancelado. |

**Resposta do dono:** A, e o cancelado sai também do histórico — "Evento cancelado não deve ficar mostrando para o talento. Ver esses eventos cancelados deve ser uma função apenas de uma parte específica do sistema, para filtrar cancelados e ver o que houve. Não deve ser algo que fica poluindo o calendário e outras coisas." *(06/10/2026, segunda rodada)*

**Leitura:** os quatro números da ficha do talento ignoram o cancelado, e — além da A — o histórico da ficha também deixa de mostrá-lo. A regra geral muda o espírito desta entrega: o cancelado não aparece no calendário nem nas outras telas; ver cancelados é função de uma parte específica do sistema (a página de Cancelamentos, com filtros). Isso mexe no botão "Mostrar cancelados" da D31 — ver a confirmação que esta resposta abriu.

**Consequência no plano:** a ficha do talento perde o cancelado numa linha de consulta (números
e histórico); o desenho inteiro passou de "selo em toda tela e botão" para "não aparece; vê-se na
página de Cancelamentos, no card e na tela dele" — cabeçalho, seção 4 (princípio, tabela tela por
tela, todos os itens), seções 5, 6, 8, 9 e 10; o botão virou a **Q6**.

### Q5 — Depois de cancelado, o evento continua aceitando escalar e convidar artista, gerar o link de avaliação da cliente e receber pedido de figurino, ou essas ações passam a ser recusadas?

*[acrescentada pela crítica de completude, 02/10]*

**Por que importa:** hoje a tela do evento cancelado funciona como a de um evento normal. Se alguém
escala um artista num evento cancelado que ainda não passou da data, o sistema manda a ele o e-mail
"confirme sua presença" — e ele não acha o evento no portal, porque o cancelado some de lá. O link
de avaliação da cliente continua podendo ser gerado, e o link enviado antes do cancelamento
continua aceitando nota. E dá para abrir pedido de produção de figurino para o evento cancelado,
com o prazo caindo na data dele. Nada disso estava no rascunho, que só tratou de ensaio, tag e
grupo (a Q2 acrescenta presente 3D e formulário). No espelho, hoje: 34 eventos futuros com elenco
(108 escalações, 24 convites ainda sem resposta), 4 pedidos de figurino abertos ligados a evento e
73 eventos com link de avaliação gerado — nenhum cancelado ainda. Em qualquer opção: tirar alguém
da escala continua livre; o que você reservou ao Superadmin depois do cancelamento (corrigir
comprovante e devolução) não muda; e o que já existia antes do cancelamento fica como está (a
escala, o pedido de figurino, a avaliação já dada).

**Recomendado:** Opção B — é a mesma regra desta entrega ("o cancelado nunca é tratado como evento
normal") aplicada às ações que geram trabalho ou contato com gente de fora: ninguém recebe convite
para um evento que não vai acontecer, a cliente não é chamada a avaliar um show que não houve, e a
oficina não começa figurino para ele. Cada recusa diz o motivo na tela.

| Opção | Descrição |
|---|---|
| A | Nada muda: a tela do evento cancelado continua aceitando as três ações; fica anotado como dívida. |
| B | O evento cancelado recusa as três: escalar ou convidar artista; gerar link de avaliação (e o link antigo passa a dizer à cliente que o evento foi cancelado, sem aceitar nota); e pedido de figurino novo. |
| C | Só escalar e convidar artista são recusados (é o que dispara e-mail). Link de avaliação e pedido de figurino continuam como hoje. |

**Resposta do dono:** B — "b, mesmo" *(06/10/2026, segunda rodada)*

**Leitura:** o evento cancelado recusa escalar ou convidar artista, gerar link de avaliação (o link antigo passa a dizer à cliente que o evento foi cancelado, sem aceitar nota) e pedido de figurino novo; cada recusa diz o motivo.

**Consequência no plano:** as recusas da Q5 deixaram de ser condicionais — seção 4 (Backend 9,
contratos, Frontend 7, Público: a página de avaliação com 410), seções 5 e 6 (cenários "deve
falhar"), premissa 31 (`codigo: "cancelado"`), tamanho na seção 10.

### Q6 — (nasceu da resposta de 06/10, segunda rodada) Com o cancelado fora da agenda e das listas, o botão "Mostrar cancelados" sai de todas as telas, fica só na lista de vendas e na tabela de eventos da DRE, ou fica também na agenda, como decidido em 29/09?

**Por que importa:** em 29/09 você pediu o card "Cancelamentos do período" e um botão "Mostrar
cancelados", desligado, na agenda, na lista de vendas e na tabela de eventos da DRE. Em 06/10
disse que ver cancelados "deve ser uma função apenas de uma parte específica do sistema" e que o
cancelado não deve ficar "poluindo o calendário e outras coisas". O card continua (você disse o
que a vendedora vê nele); o botão é o que as duas falas deixam em dúvida. **O dinheiro fica certo
em qualquer opção**: o retido entra no Total vendido e na Receita da DRE do mês do cancelamento
numa linha própria ("inclui R$ X retidos de N cancelamento(s)" e "Retido de cancelamentos" —
entrega do dinheiro), e o card mostra o mesmo número. O que muda é onde quem confere vê o
**evento**:
- **Sem o botão**, a lista de vendas e a tabela de eventos da DRE (uns 60 eventos por mês) mostram
  só os vivos. Quem soma a tabela à mão para bater com a Receita soma também o retido do card, que
  fica logo acima e lista cada cancelado do mês com o retido, o devolvido e a comissão, com link
  para o evento; Superadmin e Financeiro têm ainda a página de Cancelamentos, com tudo. A vendedora
  vê os cancelados dela **só no card** (a página é de Superadmin e Financeiro, e a busca da agenda
  não os acha mais).
- **Com o botão**, a linha cancelada (riscada, com o retido no lugar da venda) volta à lista
  quando alguém o liga, e a soma das linhas bate com o total sem olhar o card. É mais um lugar
  além da página onde se veem cancelados.
- **Na agenda**, o botão traz o cancelado de volta ao calendário, riscado, quando alguém liga.

Hoje não há nenhum cancelado no sistema (nem no espelho, nem uso de "Cancelar" em produção até
29/09): a escolha não muda nada que já existe, só o que se constrói.

**Recomendado:** Opção A — é a leitura literal das suas duas frases (uma parte específica; nada
poluindo o calendário nem as outras telas); o dinheiro já fecha sem a linha, porque o retido tem
linha própria no total e o card lista cada cancelado do mês logo acima da tabela; e é a menor —
a B custa umas 8 tarefas a mais (o botão e a linha cancelada nas duas telas de dinheiro) e a C
umas 15 (mais o botão nas três visões da agenda). Se depois fizer falta a linha na tabela, o
botão das telas de dinheiro entra como item pequeno, sem mexer no resto.

| Opção | Descrição |
|---|---|
| A | O botão sai de todas as telas. Os cancelados ficam na página de Cancelamentos (Superadmin e Financeiro, com filtros por mês, situação da devolução e busca pelo nome) e no card "Cancelamentos do período" da DRE e do Dashboard Comercial, que lista os cancelados do mês com link para cada evento e, para quem abre a página, um link para ela já filtrada no mês. |
| B | O botão fica só na lista de vendas e na tabela de eventos da DRE, desligado; ligado, mostra a linha cancelada (riscada, com o selo e o retido no lugar da venda) no mês do cancelamento. Sai da agenda. |
| C | Como decidido em 29/09: o botão também na agenda (Mês, Lista e Dia); ligado, o cancelado volta ao calendário riscado e com o selo. A busca continua sem o cancelado. |

**Resposta do dono:** A — "Não deve ser mostrado na agenda." *(13/10/2026)*

**Leitura:** o botão "Mostrar cancelados" não existe na agenda. Junto com a 1c-Q4 ("ver cancelados deve ser uma função apenas de uma parte específica do sistema"), li como a A: o botão sai de todas as telas, e os cancelados ficam na página de Cancelamentos e no card do período. Se você quer o botão desligado nas telas de dinheiro (vendas e DRE — opção B), diga.

**Consequência no plano:** saíram todos os trechos "só se a Q6 for B ou C" e "só se for C" —
cabeçalho, seções 2 e 3 (o risco do "+N"), seção 4 (tabela tela por tela, Backend 1, 3, 4 e 9,
contratos, Frontend 1 a 4 e 9, Docs, "O que NÃO fazer"), seção 5, seção 6 (cenários 37 e 40,
RBAC, classes de cenário, tela aberta, portões), premissas 1 a 3, 6 a 9, 15, 18 e 22, seções 9 e
10. Nenhum parâmetro `incluir_cancelados`, nenhuma linha cancelada, nenhum `Record` novo.

### Q7 — (nasceu da resposta de 06/10, segunda rodada) Depois de cancelado, a tela do evento fica só para consulta (ninguém mexe mais nela, fora as correções de dinheiro que você reservou ao Superadmin), ou só recusa as ações que você listou e o resto continua editável?

**Por que importa:** suas respostas listaram o que o evento cancelado recusa — escalar e convidar
artista, link de avaliação, pedido de figurino novo, agendar ensaio, vincular presente 3D, ligar
formulário — e disseram que o cancelado serve para "ver o que houve". Não disseram o que acontece
com o resto da tela. Hoje ela aceita tudo, e os planos que estão chegando decidiram cada um de um
jeito: a **lista do coordenador** (4b) congela e só deixa ler; a **conferência do aniversariante**
(4a), a **ficha de acessórios do show** (4c) e a **troca de tipo** do evento (2b) continuam
editáveis (o cartão do orçamento EducaManto, não: fica sem ações no cancelado em qualquer
resposta, como o orçamento comum, que a entrega do dinheiro já trava); e
"Imprimir fichas" do figurino imprime as fichas de um show cancelado
(`app/figurino/routes.py:63`, que não olha cancelamento). Cada plano novo teria de decidir de novo.
O dinheiro não muda em nenhuma opção: a entrega do dinheiro já trava o que é de dinheiro no
cancelado (comprovantes, acréscimos, orçamento; a devolução só pelo Superadmin) e deixa o
Superadmin corrigir comprovante e devolução depois (D36). Tirar alguém da escala, desligar um
formulário e soltar uma tag NFC ou um presente para reaproveitar continuam livres em qualquer
opção (era o combinado da pergunta da escala e do convite).

**Recomendado:** Opção A — combina com "ver o que houve": uma regra só para a tela inteira e para
todo item novo que entrar nela, em vez de uma lista que cresce a cada plano; evita trabalho para
um show que não vai acontecer (fichas impressas, acessórios, checklist, aniversariante
conferido); e o que precisa mudar depois do cancelamento — o dinheiro — já tem caminho (D36).
Custa umas 6 tarefas a mais (uma trava no servidor para toda escrita da tela e as permissões da
tela desligadas no cancelado, com o motivo), e quem quiser deixar um recado depois do
cancelamento usa o motivo do cancelamento ou o histórico do evento.

| Opção | Descrição |
|---|---|
| A | A tela do cancelado fica só para consulta: toda alteração é recusada com o motivo ("Este evento foi cancelado"), e os botões de editar, imprimir fichas e afins somem. Ficam livres só: as correções de dinheiro do Superadmin (comprovante, devolução, imposto — D36), tirar alguém da escala, desligar formulário e soltar tag NFC ou presente. Os Gastos Extras ligados a ele se corrigem na tela de Gastos Extras, como hoje. |
| B | Só as ações que você listou são recusadas (escalar, convidar, link de avaliação, pedido de figurino, agendar ensaio, vincular presente, ligar formulário); o resto da tela continua editável, e cada item novo decide por conta própria se trava. |
| C | Como A, mas as anotações (descrição, observações, anexos) continuam editáveis para registrar o que houve. |

**Resposta do dono:** A, com os dados de venda editáveis — "Acredito que dados de venda ainda devam poder ser editados, porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor não dar para mexer." *(13/10/2026)*

**Leitura:** a tela do cancelado fica só para consulta, exceto os dados de venda: valores e pagamentos (inclusive os de multa — o comprovante da multa contratual paga pela cliente e o pagamento da multa ao elenco) continuam editáveis. O resto (anotações, fichas, acessórios, checklist, aniversariante, escala nova) trava com o motivo.

**Consequência no plano:** seção 4, Backend item 10 (a trava, a exceção dos dados de venda e as
duas tabelas "Fica livre" e "Trava", rota por rota) e Frontend item 12 (a tela só para consulta,
os painéis de venda pela flag da 1b); contratos; seções 5, 6 (cenários "deve falhar",
"passa" e o controle do pedido pendente), 9 (o que a 4a, a 4b, a 4c e a 2b fazem agora) e 10;
premissas 33 e 34. Quem mexe nos dados de venda no cancelado virou a **Q8**. *[Revisão de
fidelidade, 13/10]* Remover vaga (não estava na opção A) foi para a trava; tirar da escala, que
a opção A deixava livre mas a multa tardia precisa, virou a **Q10**; vendedor, acréscimos (com o
PIX do BV) e reembolsos, que o plano travava sem pergunta, viraram a **Q11**.

### Q8 — (nasceu da resposta de 13/10) Depois de cancelado, quem pode mexer nos dados de venda do evento (valor e taxa, datas e parcelas, notas, comprovantes, devolução e imposto, e a multa ao elenco): só o Superadmin, ou também o Comercial?

**Por que importa:** você decidiu que a tela do cancelado fica só para consulta, menos os dados de
venda — "podemos alterar valores e inserir pagamentos de multas". Não disse quem. Em 30/09 a
correção depois de cancelado ficou "só o Superadmin" (D36), e a entrega do dinheiro segue isso
até a sua resposta, numa regra só para todos os dados de venda do cancelado: comprovantes
(inclusive o da multa que a cliente paga, que sobe o retido e a comissão), devolução e imposto,
valor da venda e taxa (mudá-los refaz as contas do cancelamento), data e forma de pagamento,
parcelas e nota, e a multa ao elenco lançada depois do cancelamento. O orçamento do cancelado não
muda em nenhuma opção; se o vendedor, os acréscimos (com o PIX do BV) e os reembolsos também
entram nos dados de venda é a Q11, e quem mexe neles segue esta resposta. No evento vivo, valor e forma de
pagamento são do Comercial e do Superadmin, e notas e parcelas também do Financeiro. *[Costura de
13/10]* A **taxa** de comissão, na tela antiga, só o Superadmin muda; a tela nova a deixa aberta à
Comercial por uma falha que já está no ar e vai ser corrigida à parte, antes do item da comissão
que acompanha a venda (plano 1e, seção 9) — depois disso, no vivo a taxa volta a ser só do
Superadmin, e é essa a regra "do vivo" que a B copia. Para pesar:
hoje nenhum usuário ativo tem o papel Financeiro, e quem paga a devolução e a multa na Planilha
é um Superadmin.

**Recomendado:** Opção A — é a regra que você já deu para corrigir cancelado (D36), e cancelar,
devolver e lançar a multa no cancelamento já são só do Superadmin; fica uma regra só para a tela
(o resto da equipe consulta), e a vendedora não muda sozinha o valor de uma venda que caiu — que
refaz o retido e a comissão dela. Não custa tarefa a mais: é o que a entrega do dinheiro já faz
até a resposta.

| Opção | Descrição |
|---|---|
| A | Só o Superadmin mexe nos dados de venda do cancelado; Comercial, Financeiro e os outros só consultam. |
| B | O Comercial também mexe no valor, nas datas, na forma de pagamento, nas parcelas e na nota do cancelado (como no evento vivo; a taxa segue a regra do vivo — pela tela antiga, só o Superadmin, que a correção à parte devolve à tela nova — *costura de 13/10*); comprovante, devolução, imposto e multa ao elenco continuam só do Superadmin. |
| C | Como B, e o Financeiro também (nas notas e nas parcelas, como no evento vivo). |

**Resposta do dono:** A — "Superadmin apenas." *(13/10/2026, quarta rodada)*

**Leitura:** só o Superadmin mexe nos dados de venda do evento cancelado; Comercial, Financeiro e os outros só consultam.

**Consequência no plano:** firma a função da 1b (`pode_editar_venda_do_cancelado`, que já seguia
a D36) — sem tarefa a mais aqui; resumo, seção 1, tela por tela, Backend item 10 (tabela "Fica
livre"), contratos, Frontend 8 e 12, Docs, seção 6 (COMERCIAL → 409 nas portas da 1b), premissa
33, seção 9 (1b, 2a, 6a).

### Q9 — (nasceu da resposta de 13/10, 2a-Q6) Na tela do evento já cancelado, o motivo do cancelamento e quem cancelou ficam só para quem trata do cancelamento (Comercial, Financeiro e Superadmin), como você decidiu para o pedido, ou continuam à vista de todo mundo que abre o evento?

**Por que importa:** você decidiu que o motivo e o autor do **pedido** de cancelamento são "só
[de] quem trata o cancelamento" — Comercial, Financeiro e Superadmin; os outros veem só
"Cancelamento pedido — aguardando o Superadmin" (2a-Q6 = C). Depois de cancelado, o motivo do
**cancelamento** (escrito pelo Superadmin no ato) e o nome de quem cancelou aparecem hoje, sem
restrição, na caixa vermelha da tela do evento para todo papel que a abre — Casting, Figurino,
Ensaio, Marketing, Artista 3D (`app/api/agenda_read.py:728-730`). A tela do cancelado continua
abrindo por link para todos eles (é assim desde a 224), e o motivo costuma repetir o que estava no
pedido. A página de Cancelamentos já é só de Superadmin e Financeiro; o card do período não
mostra motivo.

**Recomendado:** Opção A — é a mesma regra que você deu para o pedido, e sem ela o motivo que a
equipe não via enquanto o pedido esperava passaria a aparecer a todos no minuto seguinte ao
cancelamento; quem precisa saber que o evento caiu continua sabendo (a caixa diz "Evento
cancelado em DD/MM"). Custa uma tarefa pequena (a mesma flag que a 2a usa, `show_comercial`).

| Opção | Descrição |
|---|---|
| A | Motivo e autor do cancelamento só para Comercial, Financeiro e Superadmin; os outros veem "Evento cancelado em DD/MM", sem motivo nem nome. |
| B | Só o motivo fica restrito; o nome de quem cancelou continua à vista de todos. |
| C | Como hoje: motivo e autor à vista de todo mundo que abre o evento cancelado. |

**Resposta do dono:** A — "Apenas para os comercial, financeiro e admin mesmo." *(13/10/2026, quarta rodada)*

**Leitura:** motivo e autor do cancelamento só para Comercial, Financeiro e Superadmin; os outros veem "Evento cancelado em DD/MM".

**Consequência no plano:** Backend item 10 (`cancellation_reason` e `cancelled_by` só com
`show_comercial` em `serialize_event_detail`), contratos, Frontend 8, seção 5, cenário na seção 6
(com o "Ver como"), premissas 19 e 32, seção 9 (2a, `EventHeader.tsx`); ~1 tarefa, já contada.

### Q10 — (nasceu da resposta de 13/10, revisão de fidelidade) No evento cancelado, ainda dá para tirar um artista da escala, como estava na opção A, ou a escala também fica só para consulta?

**Por que importa:** a opção A que você escolheu deixava livre "tirar alguém da escala", e você
acrescentou "inserir pagamentos de multas … mas de resto melhor não dar para mexer". As duas
coisas se chocam no cancelado: a multa ao elenco lançada depois do cancelamento é dada artista por
artista, pela vaga em que ele estava; tirado da escala, ele some da vaga e a multa dele não tem
mais por onde entrar. E tirar alguém da escala manda hoje o e-mail "você foi removido do evento"
— no cancelado, um segundo e-mail ao artista, depois do que avisou o cancelamento. Tirar da escala
não libera agenda de ninguém: o cancelado já não conta no aviso de conflito nem aparece no portal.
Remover a vaga inteira não estava na opção A e fica travado em qualquer resposta. Desligar o
formulário e soltar a tag NFC ou o presente 3D continuam livres (estavam na opção A e servem para
reaproveitar a coisa em outro evento). Hoje não há nenhum cancelado.

**Recomendado:** Opção B — a escala do cancelado é o registro de quem tinha direito à multa, e
"de resto melhor não dar para mexer" a protege; nada se perde, porque tirar da escala no
cancelado não libera nada para ninguém. Não custa tarefa a mais (uma rota a menos fora da trava).

| Opção | Descrição |
|---|---|
| A | Como na opção A da Q7: tirar alguém da escala continua livre no cancelado (o artista recebe o e-mail de remoção e a multa dele não entra mais depois). |
| B | A escala do cancelado também fica só para consulta: tirar da escala é recusado com o motivo, como o resto. Desligar formulário e soltar tag ou presente continuam livres. |
| C | Como B, e também desligar formulário e soltar tag ou presente ficam travados: tudo o que estava ligado ao cancelado fica preso a ele. |

**Resposta do dono:** nenhuma das três, com fluxo novo — "Quando cancelado, pede para o casting excluir e avisar por WhatsApp para a pessoa que o evento foi cancelado." *(13/10/2026, quarta rodada)*

**Leitura:** no cancelado, tirar artista da escala continua possível (é o Casting quem faz), e o cancelamento passa a pedir ao Casting que exclua os artistas escalados e avise cada um pelo WhatsApp que o evento foi cancelado. Como isso convive com o e-mail automático da 1b-Q11, com o e-mail de remoção que o sistema manda ao tirar alguém da escala e com a multa ao elenco (que é lançada pela vaga) é o que as confirmações que esta resposta abriu decidem.

**Consequência no plano:** Backend item 11 (novo: o sino ao Casting no ato, pela 1b; a pendência
"Eventos cancelados — excluir e avisar" na Home do Casting, derivada da escala; tirar da escala
no cancelado só por Casting e Superadmin; a multa tardia pela lista do ato, pela 1b), Backend
item 10 (a linha "tirar o talento da vaga" passou a "Fica livre"), contratos, Frontend 12 e 13,
Docs, "O que NÃO fazer", seções 5 e 6, premissas 35 a 37, seções 9 e 10 (~+6 tarefas). O e-mail
automático do cancelamento e o de remoção ao lado do WhatsApp viraram a **Q12**; a multa não
precisou de pergunta — "inserir pagamentos de multas" (Q7) e "pede para o casting excluir" juntos
só fecham se a multa tardia aceitar quem já saiu da vaga.

### Q11 — (nasceu da resposta de 13/10, revisão de fidelidade) Depois de cancelado, o vendedor, os acréscimos (com o recebedor e o PIX do BV) e os reembolsos a cobrar da cliente também contam como "dados de venda" que se pode mexer, ou ficam como estavam no cancelamento?

**Por que importa:** você disse que os dados de venda do cancelado continuam editáveis, "porque
podemos alterar valores e inserir pagamentos de multas". A entrega do dinheiro deixou editáveis
valor e taxa, data, forma de pagamento, parcelas, nota, comprovantes, devolução, imposto e a multa
ao elenco — e travou três coisas que você não tirou da frase:
- **O vendedor**, que aparece no quadro "Comercial — dados da venda". Trocá-lo no cancelado passa
  para outra pessoa o retido e a comissão do retido no mês do cancelamento. *[Costura de 13/10]*
  No evento vivo, a tela antiga só deixa a Comercial preencher o vendedor vazio — trocar é do
  Financeiro e do Superadmin; a tela nova deixa a Comercial trocar por uma falha que vai ser
  corrigida à parte (plano 1e, seção 9).
- **Os acréscimos**, onde moram também o recebedor e o PIX do BV. O valor do BV do cancelado já
  acompanha sozinho o retido (sua resposta de 06/10), mas o PIX não: o BV proporcional só vai à
  Planilha com o PIX de quem recebe, e com tudo travado um PIX errado depois do cancelamento não
  teria onde ser corrigido.
- **Os reembolsos a cobrar da cliente** (lançar, com o comprovante do gasto, e marcar como
  cobrado) — um pagamento da cliente, como o da multa contratual.
Quem mexe no que ficar editável é a Q8. Hoje não há nenhum cancelado. *[Costura de 13/10]* A
mesma pergunta, para o **canal** ("Como conheceu a Manto?", que mora no mesmo quadro), está no
item do marketing (6a-Q9, recomendada lá: só leitura no cancelado) — convém responder as duas
juntas.

**Recomendado:** Opção B — o PIX do BV e o reembolso são pagamento, que você mandou deixar
editável; o vendedor não é valor nem pagamento, e o valor da venda já se corrige pelo próprio
campo (que refaz as contas do cancelamento), então trocar acréscimo ou vendedor de uma venda que
caiu fica no "de resto melhor não dar para mexer". Custa uma porta pequena na entrega do dinheiro
e o campo na tela.

| Opção | Descrição |
|---|---|
| A | Os três ficam como estavam no cancelamento (como a entrega do dinheiro desenhou). |
| B | O recebedor e o PIX do BV e os reembolsos a cobrar da cliente ficam editáveis, com o resto dos dados de venda; o vendedor e o valor dos acréscimos ficam como estavam. |
| C | Como B, e também o vendedor (o retido e a comissão do retido passam ao novo vendedor) e o valor dos acréscimos (refazendo as contas do cancelamento). |

**Resposta do dono:** C — "Pode mexer sim." *(13/10/2026, quarta rodada)*

**Leitura:** no cancelado, o vendedor, os acréscimos (valor, recebedor e PIX do BV) e os reembolsos a cobrar da cliente também são dados de venda editáveis — pelo Superadmin (1c-Q8); trocar o vendedor passa o retido e a comissão do retido ao novo vendedor, e mudar acréscimo refaz as contas do cancelamento.

**Consequência no plano:** Backend item 10 (acréscimos, reembolsos e o vendedor do `PATCH
…/comercial` passaram da trava para "Fica livre", pela função da 1b; o orçamento continua
travado), contratos, Frontend 12 (o painel de acréscimos e o de reembolsos pela flag da 1b; o
vendedor no quadro "dados da venda"), seções 5 e 6, premissas 33 e 34, seção 9 (1b: o "vendedor
diferente do gravado → 409" do contrato dela cai; 3a; 6a — o canal continua só leitura, 6a-Q9 =
A); ~1 tarefa aqui.

### Q12 — (nasceu da resposta de 13/10, quarta rodada) No evento cancelado, o artista escalado recebe, além do WhatsApp do Casting, o e-mail automático do cancelamento — e, quando o Casting o tira da escala, o e-mail "sua participação foi cancelada" sai de novo?

**Por que importa:** em 06/10 você decidiu que, em todo cancelamento, os artistas escalados
recebem o e-mail que já existe (1b-Q11 = B). Esse e-mail é o mesmo que o sistema manda hoje
quando o Casting tira alguém da escala: "Sua participação neste evento foi cancelada. Se isso for
inesperado, entre em contato com a equipe da Manto." Agora você pediu que, cancelado o evento, o
Casting exclua os escalados e avise cada um pelo WhatsApp. Do jeito que o sistema está, o artista
receberia esse e-mail duas vezes — no cancelamento e de novo quando o Casting o tirasse —, além do
WhatsApp. Sua resposta não diz se o e-mail automático continua agora que há o WhatsApp, nem se a
remoção pelo Casting deve mandar o e-mail de novo. Hoje há 34 eventos futuros com elenco e 108
escalações (espelho de 30/09); nenhum cancelado. O sino e a pendência do Casting não mudam em
nenhuma opção.

**Recomendado:** Opção A — o e-mail do cancelamento é o aviso por escrito, que chega mesmo se o
Casting demorar ou não achar a pessoa no WhatsApp, e foi o que você escolheu em 06/10; o
WhatsApp é o toque pessoal que você pediu agora. O segundo e-mail, igual ao primeiro, só
confundiria ("cancelaram de novo?"). Custa uma condição na remoção, sem tela.

| Opção | Descrição |
|---|---|
| A | O e-mail automático do cancelamento continua (como em 06/10); quando o Casting tira o artista da escala do cancelado, **não** sai o segundo e-mail. O artista recebe um e-mail e o WhatsApp. |
| B | O e-mail automático do cancelamento deixa de ser mandado: o aviso ao artista é só o WhatsApp do Casting; tirar da escala do cancelado também não manda e-mail. |
| C | O e-mail automático do cancelamento deixa de ser mandado no ato; o aviso por escrito vai quando o Casting tira o artista da escala (o e-mail de remoção de hoje), junto com o WhatsApp. |
| D | Os dois e-mails continuam: o do cancelamento e, de novo, o da remoção pelo Casting, além do WhatsApp. |

**Resposta do dono:** A — "Não. Se ele já recebeu o e-mail automático de cancelamento, não precisa do e-mail 'sua participação foi cancelada'." *(13/10/2026, quinta rodada)*

**Leitura:** o e-mail automático do cancelamento continua; quando o Casting tira o artista da escala do cancelado, o segundo e-mail não sai. O artista recebe um e-mail e o WhatsApp.

**Consequência no plano:** fixado o fluxo — e-mail do ato (1b) + WhatsApp do Casting, sem segundo e-mail na remoção; a condição em `casting_ops.assign_role` sobe com a 1b, junto do e-mail do ato, e esta entrega só a confere (cenário do pedido ao Casting, passo 4, com o controle do evento vivo). Saíram os condicionais do topo, das seções 1, 4, 5, 6, 8, 9 e 10. Tamanho igual.

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho; o dono só precisa dizer se discorda.

1. **Ordem**: 1c sobe depois da 1b, como numerado na D34 e fixado em `pesquisa/00-integracao.md`
   §5. O card e as colunas da página de Cancelamentos **leem** a função única do resumo do
   cancelado da 1b; esta entrega não calcula dinheiro. Se o dono quiser inverter a ordem, o card e as colunas de
   dinheiro saem do escopo e ficam só os filtros, as recusas, as fichas e a página com os dados que
   a 224 já grava (venda, devolução) — é uma entrega menor, e eu reescreveria as seções 4 e 6.
   *[06/10, segunda rodada: com o retido fora da tela até a 1b subir, inverter deixaria o Total
   vendido e a DRE contando a venda cheia de um evento que sumiu das listas — mais um motivo para
   a ordem.]*
2. **Um vocabulário só**: toda superfície que esta entrega cria recebe `situacao` (o
   `SituacaoEvento` da 303), nunca um booleano `cancelado` ao lado; *[06/10, segunda rodada]* onde
   a 1b já criou um booleano (o `event_cancelled?` de `_expense_dict`), a 1c o lê em vez de
   acrescentar um segundo campo (divergência 6). Sem `payment_status: "cancelado"` (Q6 = A). Um componente só
   (`SeloSituacao.tsx`); o `SeloCancelado.tsx` da frente comercial não nasce.
3. **Grafia e tom do selo**: "Cancelado" em caixa normal, `Badge` vermelho com o ícone `Ban`,
   como "Sumiu do Google" da 303 (não `CANCELADO` como `GRUPO`/`PERMUTA`, que são selos de linha,
   não de situação). Nenhuma tela risca título (Q6 = A; premissa 28: o selo marca o evento de uma
   coisa viva, que não está cancelada).
4. **O selo do pedido de exclusão NÃO entra nesta entrega** *(corrigido na revisão de negócio de
   02/10 — antes a premissa era desenhá-lo aqui)*: se a equipe interna fica sabendo de um pedido
   pendente pela agenda é pergunta ao dono no plano da 2a (2a-Q4), e esta entrega não pode
   respondê-la por conta própria (lição da 303). O `SeloSituacao` continua sem desenhar
   `exclusao_solicitada`, como hoje; se a resposta da 2a-Q4 pedir o selo, ele entra pela 2a, com o
   rótulo dela ("Cancelamento pedido"). *[13/10: a 2a-Q4 = C pediu — o selo é da 2a; nada daqui o
   esconde.]*
5. **Visão Dia e busca mudam de comportamento** *[reescrita em 06/10, segunda rodada]*: as duas
   passam a esconder o cancelado **sempre** (a Q4 tirou o cancelado de toda visão do calendário e
   da busca). Entra no `docs/02` e no `docs/03`. (Antes: "o Dia esconde por padrão", com o botão.)
6. ~~**O revendedor EducaManto** pode pedir `incluir_cancelados` na agenda~~ *[06/10, segunda
   rodada: sem parâmetro na agenda, o revendedor deixa de receber o cancelado no Dia e na busca,
   como todo mundo; com a Q6 = A, de 13/10, não volta.]*
7. ~~**Botão escondido durante a busca**~~ *[13/10: sem botão, Q6 = A.]*
8. ~~**No Mês, cancelado por último na célula**~~ *[13/10: o cancelado nunca ocupa chip, Q6 = A.]*
9. **O cancelado entra pelo mês do cancelamento** (D33) — no card e na página (filtro `mes`).
10. **Card para todo papel no seu escopo** (o vendedor vê os próprios cancelados — aceite 8.3), só
    com `quantidade > 0`; a comissão do card segue a regra do KPI (beneficiário), não a soma cega.
    *[06/10, segunda rodada]* Q1 = B: seis números para a vendedora, oito para Superadmin e
    Financeiro; o card traz a lista dos cancelados do mês com link para cada evento — é a "parte
    específica" da vendedora, que não abre a página de Cancelamentos.
11. **Página de Cancelamentos sem `mes`**: os 200 mais recentes, total rotulado "nos N listados";
    com `mes`, sem limite e total do período. Filtro de estado com o vocabulário do modelo
    (`nao_pago | no_banco | pago | sem`), aplicado na consulta antes do limite. A chave legada
    `devolucao` fica por um ciclo de deploy. Sem ação nova na página.
12. **Menu**: "Exclusões e cancelamentos" duplicado na seção Financeiro para o papel FINANCEIRO;
    o item da seção Sistema continua só para Superadmin. (O Financeiro já vê a seção Sistema por
    causa de "Usuários", `navigation.tsx:453` — a alternativa de uma linha é ampliar o `isVisible`
    do item que existe.)
13. **Seletores** *[reescrita em 06/10, segunda rodada]*: a lista não oferece o cancelado (filtro
    em `search_events` e em `search_events_by_date`) e o núcleo recusa (`link_ensaio_to_show`,
    `nfc_ops.update_tag`; `group_ops.validar_agrupamento` pela 1b); evento **marcado** continua
    nas listas e não é bloqueado; o seletor de Gastos Extras não oferece o cancelado e não recusa
    (premissa 29); desagrupar não é tocado aqui (*[06/10, 1b-Q1 = C]* a 1b passa a recusar
    desagrupar dia cancelado — seção 4, item 6); PATCH da tag com o mesmo `event_id` continua
    passando. A rota Jinja de vínculo de ensaio ganha a mesma checagem (uma linha com `flash`) em
    vez de virar dívida. (Antes: "mostra o cancelado bloqueado, com o selo".)
14. **Ficha da cliente** *[reescrita em 06/10, segunda rodada]*: a lista não traz o cancelado; o
    total vendido é o da 1b (com o retido) e ganha a sublinha "inclui R$ X retidos de N
    cancelamento(s)", com `cancelamentos: {quantidade, retido}` lido da 1b; "com evento" e
    "recorrentes" são da 1b (FR-032). Performance da Home e `/admin/desempenho` idem (RC-07,
    RC-08 — 1b). (Antes: selo por item e "N evento(s) · M cancelado(s)".) A ficha da cliente não é
    citada pelo dono; aplico a regra geral da Q4 ("nas outras telas").
15. **"Voltar para Agenda"** continua apontando para `/agenda` cru; quem chegou ao cancelado pela
    página de Cancelamentos ou pelo card volta pelo navegador; registrado no `docs/02`, não trocado
    por `navigate(-1)`. *[06/10, segunda rodada: saiu o "perde `cancelados`" — o parâmetro não
    existe, Q6 = A.]*
16. **Jinja**: a linha de filtro em `/vendas/` (que a 1b também lista — fica com quem subir
    primeiro), no Dia Jinja e nas duas cópias Jinja do aviso de conflito; as recusas com `flash`
    no vínculo e no "Agendar ensaio" Jinja; DRE antiga e templates intocados.
17. **Verify**: cria o cancelado pelo endpoint da 1b; quatro usuários descartáveis de papel único;
    tag de estoque restaurada no `finally`; prova por mutação do Dia, da busca, das fichas, das
    filas do 3D e do `/vendas/`; todo "não aparece" com um controle vivo na mesma consulta; os
    cenários de pipeline do `verify_205.py` rodam de novo.
18. **Textos**: a docstring de `is_cancelled`, o comentário "única porta" e `docs/01:221` e
    `docs/02:1749` são corrigidos nesta entrega; `docs/02:339` continua verdade (Q6 = A); a caixa
    do evento é da 1b (FR-025), com a frase final da seção 4 (Frontend, item 8).
19. **O Financeiro lê a página de Cancelamentos inteira** — os cancelados e a fila "Aguardando
    decisão" *(era a Q3; virou premissa na revisão de negócio de 02/10)*. Não abre nada novo: o
    pedido pendente, com o motivo e quem pediu, já aparece hoje no banner da tela do evento para
    qualquer papel que a abre (`agenda_read.py:731-739`, `EventHeader.tsx:425-433`); a página só
    lista. Ela não tem botão de decidir — recusar e cancelar ficam na tela do evento, só para o
    Superadmin. E hoje nenhum usuário tem o papel Financeiro (seção 3). Se o dono preferir que o
    Financeiro veja só os cancelados, o servidor passa a mandar a fila vazia para ele — uma linha.
    *[13/10, 2a-Q6 = C e 2a-Q1 = B]* O "qualquer papel" acima deixa de valer com a 2a: o motivo e
    o autor do pedido passam a ser só de Comercial, Financeiro e Superadmin. O Financeiro está
    entre eles: lê na fila o motivo, o autor e a devolução combinada inteira (2a-Q2 = B) — e
    **não** vê a faixa vermelha, que a 2a-Q1 dá só a Comercial e Superadmin. A página daqui não
    alarga ninguém. O motivo do **cancelamento** na tela do cancelado segue a mesma regra (Q9 =
    A, quarta rodada): só Comercial, Financeiro e Superadmin.
20. **Lista de tags NFC (`/3d/tags`)**: a tag que já estava ligada a um evento cancelado depois
    mostra o selo "Cancelado" ao lado do evento (só sinal; o vínculo fica e a tag segue editável).
    ~~É a D31 ("selo em todo lugar em que o evento aparece") numa lista que o rascunho não
    citou.~~ *[06/10, segunda rodada: o motivo agora é a premissa 28 — a tag é coisa viva ligada
    ao cancelado, e o Artista 3D precisa saber que pode reaproveitá-la.]*
21. **O que já estava ligado ao evento antes do cancelamento fica como está**: tag NFC, presente
    3D, formulário, gasto e participação em grupo não são desfeitos por esta entrega (tag,
    presente, formulário e gasto só ganham o selo onde aparecem — premissa 28; a participação em
    grupo fica no banco, mas o dia cancelado não aparece no painel do principal vivo — premissa 22
    *[conferência da segunda rodada, 06/10]*). Com a 1b-Q5 = B (só o 1º dia cancelado, a venda passa
    ao próximo dia que fica — *costura de 06/10: dizia "ao dia seguinte"*), a tag NFC e o presente
    3D do antigo 1º dia ficam com ele — a lista do que passa, nas palavras do dono, é "valor,
    vendedor, comprovantes, comissão, BV, parcelas, nota, contrato" —, e soltá-los e ligá-los ao
    novo 1º dia é à mão (soltar continua livre; o novo 1º dia está vivo). O formulário de
    pré-contrato, ao contrário, **passa** com a venda (desenho da 1b, seção 4, "Muda de dono"; a 4a
    lê dele a sugestão do aniversariante) — não é vínculo novo com cancelado, e a recusa de
    `apply_event_link` não o alcança. A página pública da luminária de um show cancelado é a
    **5a-Q8**, aberta (plano da 5a). O ensaio já marcado é a exceção decidida pelo dono (Q3 = C,
    06/10): é cancelado junto com o show — pela 1b, não por esta entrega (premissa 27).

*[crítica de completude, 02/10 — premissas 22 a 26]*

22. **Grupo comercial**: ~~o dia cancelado de um grupo leva o selo na lista de dias da tela do
    principal (`satellites[].situacao`)~~ *[conferência da segunda rodada: o dia cancelado sai da
    lista do principal vivo — fim desta premissa]*; o rótulo "(N eventos)" conta só os vivos, como a Home já
    faz. O satélite cancelado **não** vira linha própria na lista de vendas nem na DRE, e só entra
    na `quantidade` do card se o `cancelados_do_periodo` da 1b o trouxer — o dinheiro do grupo é
    do principal (caso de borda do rascunho, `entregas-2-e-3-rascunho.md:431-433`). Se a resposta
    da 1b-Q1 (venda de vários dias) mudar o tratamento do grupo, esta premissa segue a 1b.
    *[06/10]* A 1b-Q1 foi respondida (C): cancelar o principal cancela todos os dias juntos, e um
    dia sai sozinho com devolução parcial — a venda do principal diminui e o retido e a comissão
    acompanham. Continua valendo: o dinheiro mora no principal (vivo, com a venda menor, ou
    cancelado, como linha cancelada), e o dia cancelado sozinho só ganha o selo na lista de dias
    *[segunda rodada: nem isso — sai da lista, abaixo]*.
    *[06/10, segunda rodada; firmado em 13/10]* Com a Q6 = A não há linha cancelada em lista nenhuma: o principal
    cancelado entra no card e na página. *[Corrigido na conferência da segunda rodada, 06/10 —
    dizia "o painel 'Grupo comercial' continua mostrando o dia cancelado, marcado (ele carrega a
    devolução do dia — coisa ligada a uma venda viva, premissa 28)": no painel o dia cancelado é o
    próprio cancelado como item de lista, e o dono disse que ver cancelados "deve ser uma função
    apenas de uma parte específica do sistema"; a 1b só precisa que ele fique no grupo, no banco,
    não que apareça (1b, seção 9, ponto 3).]* O painel "Grupo comercial" do principal **vivo** não
    mostra o dia cancelado — inclusive o antigo 1º dia que passou a venda (1b-Q5 = B) —, como a
    lista "Dias deste orçamento" da 3b, na mesma aba (premissa 35 dela); o dia continua no grupo,
    no banco, com a devolução dele, e vê-se na página de Cancelamentos e na tela dele (que mostra o
    caminho de volta ao principal). Na tela do principal **cancelado** (a venda inteira caiu,
    todos os dias com ele) o painel lista os dias que caíram junto — é a tela do próprio
    cancelado, premissa 28 (c).
23. **Aviso de conflito de agenda ignora o cancelado**: `_talent_time_conflict` ganha o filtro.
    Não é regra nova — a 224 já a escreveu no gêmeo ("evento cancelado não ocupa a agenda de
    ninguém", `event_ops.py:1292-1293`); é o mesmo defeito do "aparece como evento normal".
    *[06/10, segunda rodada]* A terceira cópia (disponibilidade do casting no `event_detail`
    Jinja, `routes.py:1675-1683`) ganha a mesma linha.
24. **Outras listas com o título do evento**: ganham `event_situacao` e o selo as listas em que
    o serializador já tem o evento na mão e a tela é de uso diário — formulário já ligado (na
    página de Formulários e, *[06/10, segunda rodada]*, no histórico de formulários da ficha da
    cliente) e pedido de produção de figurino. Cuidado no figurino: "Cancelado" ali já é estado do
    **pedido** (`lib/figurinoProducao.ts:22, :31, :45`); o selo do evento vai colado ao nome do
    evento, nunca na coluna de estado do pedido. Vão para o `docs/05`, como exceção escrita ao "em
    nenhuma tela" (SC-008): avaliações internas, as avaliações da ficha do talento e a lista de
    comprovantes dos outros eventos do grupo (raras — avaliação de cancelado só existe se ele foi
    cancelado depois de acontecer —, e a última só existe dentro da tela do próprio grupo).
    Planilha e Comissões são da 1b. Se o plan quiser a entrega menor, essas listas viram dívida.
25. **Nenhuma escrita externa nova, nenhuma tabela nova, nenhuma variável de ambiente**: esta
    entrega não escreve no Google nem manda e-mail (Princípio XIV não é acionado); com Q2 e Q5 =
    B, respondidas, ela **tira** escritas (ensaio no Google, convite). Sem tabela, nada entra em
    CASCADE, em `_clear_event_side_tables` nem na limpeza do sync. O verify continua com
    `FLASK_ENV=development`, `MANTO_SEM_THREADS=1` e a rede vigiada porque a **semente** dele (o
    cancelamento da 1b) passa por Google e e-mail. *[06/10]* Com a Q3 = C, o cancelar da 1b
    também tira o ensaio do Google e avisa quem o marcou e o elenco — escritas **da 1b**; aqui
    nenhuma nasce. *[Quarta rodada, Q10]* Continua: o pedido ao Casting é sino interno (emitido
    pela 1b), e o WhatsApp é um link que o Casting abre e manda do próprio telefone — o sistema
    não envia nada; a remoção no cancelado deixa de mandar um e-mail (*quinta rodada*, Q12 =
    A; condição da 1b).
26. **Concorrência sem trava de linha**: as recusas dos seletores não usam `with_for_update`; a
    corrida "cancelou enquanto eu vinculava" deixa um vínculo com evento cancelado, que é o estado
    da premissa 21 — visível pelo selo, sem dano a dinheiro. *[06/10]* No vínculo de ensaio, a
    corrida deixa um ensaio **vivo** num show cancelado (a 1b já tirou os do show): aceito, pela
    janela de uma requisição; a equipe de Ensaio o vê na lista da tela do show e o apaga à mão.

*[06/10/2026 — premissa 27, da resposta da Q3; reescrita na conferência de 06/10]*

27. **O ensaio do show cancelado sai junto e não deixa rastro a sinalizar aqui**: a opção C que o
    dono escolheu diz "sai da agenda e do Google Agenda no mesmo ato", a pergunta dizia que a C
    repetiria a 239 (que apaga os ensaios), e no sistema "Cancelar ensaio" é apagar (os dois
    botões, `EnsaioSection.tsx:228` e `:389`; `delete_ensaio`, `event_ops.py:1698-1718`, "Cancela
    um ensaio (Google + banco)"). É como a 1b desenhou: tira o ensaio do banco e do Google no ato,
    avisa, e recusa cancelar ENSAIO sozinho (409 `ensaio`). Com isso a 1c **não** desenha ensaio
    cancelado guardado (sem selo na lista do show, sem linha na página de Cancelamentos, sem volta
    com "Mostrar cancelados") e sem "Show cancelado" (era a opção B). Sobra o ensaio cancelado
    sozinho **antes** da 1b (o `POST …/cancelar` de hoje aceita ENSAIO, `agenda_write.py:551`;
    zero no espelho): como qualquer cancelado, some da agenda e da busca e aparece na página
    *[06/10, segunda rodada: dizia "aparece na agenda, na busca e na página"]*, e a lista de
    ensaios do show e a Home da equipe de Ensaio passam a ignorá-lo, como o portal
    (`portal_ops.py:223`) e os órfãos da Home (`dashboard_service.py:172`) já fazem. *[Antes desta
    conferência a premissa dizia o contrário — que a 1b gravaria `cancelled_at` no ensaio e não o
    apagaria — e desenhava o ensaio riscado; ver seção 11.]* Se o specify da 1b mudar para guardar
    o ensaio com `cancelled_at`, volta aqui o desenho do ensaio cancelado comum (~~selo na lista do
    show,~~ linha com "—" na página de Cancelamentos), registrado na seção 11. *[Conferência da
    segunda rodada, 06/10: com a regra da Q4 o ensaio cancelado guardado também não seria item da
    lista de ensaios do show — sai dela, como o legado acima; só a página o mostra.]*

*[06/10/2026, segunda rodada — premissas 28 a 32]*

28. **Onde o cancelado ainda aparece, e por quê.** Leio "não deve ficar aparecendo no sistema" e
    "uma parte específica" assim: o cancelado não é **item** de lista nenhuma (agenda, busca, Home,
    fichas, listas de escolha, filas, painel "Grupo comercial" do principal vivo, lista de vendas,
    tabela da DRE); aparece (a) na página de Cancelamentos, (b) no card do período, (c) na tela
    dele, aberta por eles, por link ou pelo sino, e (d) como o "evento de" uma coisa viva ligada a
    ele — gasto, tag NFC, pedido de figurino, formulário, e as listas de dinheiro da 1b (nota a
    emitir, linhas de comissão, pagamentos da Planilha) —, com o selo ao lado do nome. Em (d) tirar
    o nome mentiria sobre a coisa ("gasto sem evento", "tag livre"), e a resposta da Q2 diz que o
    caso dela é justamente o de "coisas associadas a um evento que é cancelado". Se o dono quiser
    (d) também sem o nome do evento, é uma linha por lista. *[Conferência da segunda rodada, 06/10:
    saiu de (d) o "dia do grupo" — na lista de dias do painel o item **é** o dia cancelado, não uma
    coisa viva que o cita; ele sai do painel do principal vivo (premissa 22).]* *[Quarta rodada,
    Q10]* E (e) na pendência "Eventos cancelados — excluir e avisar" da Home do Casting, que o dono
    pediu e que some quando a escala esvazia — a única lista de trabalho com o cancelado.
29. **Lista de escolha não oferece; o servidor recusa só o que o dono listou.** O seletor por data
    tira o cancelado de Gastos Extras, do pedido novo de figurino e da associação de formulário;
    figurino e formulário também recusam no servidor (Q5, Q2), **gasto não**: a 1b liga ali a
    devolução e a multa ao elenco, e um custo de verdade de um evento cancelado existe. Custo que
    aparecer depois do cancelamento entra sem vínculo (conta na DRE e na Planilha pela data, como
    todo gasto — seção 2) ou, se for multa ao elenco, no próprio cancelamento (1b-Q8) ou *[13/10,
    Q7: "inserir pagamentos de multas"]* depois dele, pelo `POST …/multas` da 1b, na tela do
    cancelado. O select de Gastos Extras mostra o vínculo atual mesmo quando o evento não está na
    lista do dia, com o selo se cancelado — nunca "Sem evento vinculado" num gasto ligado — e
    **não** ganha exceção para o cancelado: a multa tardia tem a porta da 1b (recado da 1b,
    13/10).
30. **Busca na página de Cancelamentos.** A página ganha uma caixa "Buscar" (título ou motivo) que
    filtra a lista carregada, no navegador — substitui a busca da agenda, que achava o cancelado e
    deixa de achar. Sem parâmetro novo: com `mes`, a lista vem inteira do mês; sem `mes`, são os
    200 mais recentes (premissa 11), o que hoje cobre tudo (zero cancelado). Se um dia passar
    disso, vira o parâmetro `q` no servidor (`search_events` + `cancelled_at IS NOT NULL`).
31. **Um código para toda recusa por cancelado**: `codigo: "cancelado"` (o `CODIGO_CANCELADO` da
    303, `sumico_ops.py:641`), com a frase de cada ação, para a tela recarregar o evento como
    `EventHeader.tsx:258` já faz; é o mesmo que a 2a e a 4b usam. Toda recusa e todo filtro olham
    **só** `cancelled_at` — o evento com pedido de cancelamento pendente segue normal em tudo até o
    Superadmin decidir (ponto do plano da 2a).
32. **Quem abre a tela do evento cancelado: quem abre a tela de evento hoje** (ponto do plano da
    2a). O detalhe (`GET /api/events/<id>`, `app/api/agenda.py:137-145`, só `api_login_required`;
    "o evento cancelado continua abrível pelo link direto", `agenda_read.py:726-727`) não tem gate
    de cancelamento e continua sem: abre por
    link para todo papel interno que já abre evento, com a caixa "Evento cancelado"; o que ela
    mostra de dinheiro segue as flags da 1b (`show_comercial`/`show_financeiro`). Não muda quem vê
    nada (é assim desde a 224), por isso não é pergunta: o aviso da 2a ("seu pedido foi aprovado,
    o evento foi cancelado") e o card levam link para ela. O que **não** abre é a página de
    Cancelamentos, que fica com Superadmin e Financeiro. *[13/10]* Com a Q7 = A, a tela abre só
    para consulta, menos os dados de venda (Backend, item 10); o motivo e o autor do cancelamento
    só aparecem a Comercial, Financeiro e Superadmin (Q9 = A, quarta rodada) — os outros abrem a
    tela e leem "Evento cancelado em DD/MM". *[Quarta rodada, Q10]* O Casting abre a tela também
    pelo sino do pedido e pela pendência da Home.

*[13/10/2026, terceira rodada — premissas 33 e 34]*

33. **O que é "dado de venda" no cancelado é o que a 1b gateia.** Leio "dados de venda … valores
    e pagamentos de multas" como o conjunto que a 1b passou à 1c em 13/10: comprovantes
    (inclusive o da multa contratual que a cliente paga), devolução e imposto, valor da venda e
    taxa (que recongelam o cancelamento), data e forma de pagamento, parcelas e nota, e a multa ao
    elenco lançada depois (`POST …/multas`). Uma regra só, `pode_editar_venda_do_cancelado`, na
    1b; a trava daqui não guarda lista própria. Ficam **na trava**: clientes e contrato (não são
    valor nem pagamento — um distrato, se o dono quiser anexá-lo, é uma linha na função da 1b) e
    os reembolsos a cobrar da cliente, que a 1b não pôs no conjunto (se o dono os vir como
    "pagamento", entram pela mesma função — recado à 1b, seção 9). ~~Desfazer (tirar da escala,
    desligar formulário, soltar tag ou presente) continua livre, como já estava na opção A.~~
    *[Revisão de fidelidade, 13/10]* Data, forma de pagamento, parcelas e nota estão no próprio
    quadro "Comercial — dados da venda" da tela (`ComercialSection.tsx:847-928`, com valor, taxa
    de comissão e nota) — a leitura literal de "dados de venda" os inclui; fica. O mesmo quadro
    mostra o **vendedor responsável** (`:914`), e os acréscimos guardam o recebedor e o PIX do
    BV (`PUT …/acrescimos`, `agenda_write.py:1473`) — tirá-los do conjunto, junto com os
    reembolsos, é decisão que a resposta não fecha: **Q11**, aberta. E o desfazer: só desligar
    formulário e soltar tag ou presente ficam livres sem pergunta; **remover vaga** não estava na
    opção A e trava; **tirar da escala** estava, mas no cancelado choca com "inserir pagamentos
    de multas" — **Q10**, aberta. *[Quarta rodada, 13/10 — Q8 = A, Q10, Q11 = C]* O conjunto
    ganha o **vendedor**, os **acréscimos** (valor, recebedor e PIX do BV) e os **reembolsos** a
    cobrar da cliente (Q11 = C), tudo só pelo Superadmin (Q8 = A); na trava ficam clientes e
    contrato. O desfazer ganha **tirar o artista da escala**, pelo Casting (Q10; premissas 35 a
    37); remover vaga continua na trava.
34. **Orçamento do cancelado continua travado pela 1b**, em qualquer resposta. *[Quarta rodada,
    Q11 = C — dizia "o vendedor e os acréscimos (BV) também, no desenho da 1b, até a Q11".]* O
    vendedor e os acréscimos deixaram de estar congelados: trocar o vendedor passa o retido e a
    comissão do retido ao novo vendedor, e mudar o valor de um acréscimo refaz as contas do
    cancelamento — o BV, que é a proporção do retido (1b-Q2), continua mudando sozinho com o
    comprovante e a devolução, e agora também com o acréscimo; o recebedor e o PIX do BV se
    corrigem no mesmo painel. As contas são da 1b, pela mesma função.

*[13/10/2026, quarta rodada — premissas 35 a 37, da resposta da Q10]*

35. **O pedido ao Casting é um sino mais uma pendência derivada, não um registro.** Leio "pede
    para o casting" como o sistema avisando o Casting no ato (o sino da 272, que é o "pedir" que
    o sistema tem) e mantendo o pedido à vista até ele ser feito (a pendência na Home, que sai da
    própria escala: some quando o último escalado a avisar é tirado). O sino vai ao papel CASTING
    — o Superadmin é quem cancela e vê a pendência no mesmo painel —; um por dia cancelado com
    alguém a avisar; marcado lido para todos quando a escala daquele dia esvazia. Quem entra na
    pendência é quem a 1b avisa por e-mail: escalado com talento, fora a vaga de presença do
    técnico de som e quem recusou o convite. Evento que já passou não entra (não há a quem
    avisar). Se o dono preferir o pedido também ao Superadmin, é uma linha no catálogo.
36. **Quem tira da escala no cancelado é o Casting (e o Superadmin).** "Pede para o casting
    excluir" diz quem: no cancelado, a remoção usa o gate `_can_casting`, o de remover vaga, e
    não o de editar o evento (que deixa também Figurino, Comercial e Financeiro). No vivo, nada
    muda. *[Conferência da quarta rodada, 13/10]* Não é regra nova de quem pode: a Q7 = A já
    tirou a escala do cancelado de **todos** ("de resto melhor não dar para mexer"), e a Q10 a
    reabre só para quem o dono nomeou, o Casting; o Superadmin entra porque `_can_casting` é
    Casting ou Superadmin e porque a Q8 = A já o deixa como o único que mexe no cancelado.
    Figurino, Comercial e Financeiro continuam como a Q7 os deixou — só leem a escala. A mensagem pronta do WhatsApp leva o título, a data e o personagem — o que o e-mail já
    leva —, sem link do portal (o cancelado não aparece lá) e sem o nome do aniversariante
    (premissa 12 da 4a); o Casting a edita antes de mandar, como na lista da 231.
37. **"Excluir" é tirar o artista da vaga, não apagar a vaga.** A vaga fica vazia, como registro
    do elenco do cancelado (personagem, cachê de referência); remover vaga continua na trava. A
    lista de quem estava escalado no ato, que a multa tardia precisa, é guardada pelo
    cancelamento da 1b (seção 9; *[costura de 13/10, quarta rodada]* na tabela
    `event_cancellation_elenco`) — com o pedido ao Casting, ela é a única lista de elenco que
    sobrevive à exclusão.

## 9. Dependências e encavalamento

**Da 303 (em produção), reaproveita sem alterar**: `CalendarEvent.situacao`/`situacao_desde` e as
constantes `SITUACAO_*`; `situacao` no resumo (mês, dia, busca) e no detalhe; `SeloSituacao.tsx`
e o tipo `SituacaoEvento`; `filtro_marcados()` (a faixa sem cancelado); o `google_html_link` nulo
(Sincronizar e Editar no Google já somem no cancelado); a saída do cancelado da avaliação do
portal; a recusa de cancelar evento marcado (D35). **Altera**: só o que `SeloSituacao` desenha e a
assinatura de `build_agenda_month`/`_query_month_events`. *[06/10, segunda rodada; 13/10, Q6 = A:
a assinatura não muda; o Dia e a busca ganham o filtro sem parâmetro.]*

*[13/10, terceira rodada]* **O que cada plano faz agora com a tela do cancelado (1c-Q7 = A, com
os dados de venda editáveis)** — não editei os planos deles; cada um diz "segue a 1c-Q7":

- **4a (aniversariantes)**: o `PUT` da conferência do aniversariante num cancelado passa pela
  trava (`exigir_evento_vivo`) e é recusado com 409 `codigo: "cancelado"`, nada gravado; o painel
  e o chip do cancelado ficam só de leitura (a premissa 23 dela, "continua editável", cai; o
  cenário 30 dela se inverte, como ela já previu). Não é dado de venda.
- **4b (checklist do coordenador)**: o desenho dela (cancelado = só leitura no ERP com 409
  `cancelado`; 404 no portal) é o desta resposta — passa a ser um caso da trava geral, sem trava
  própria; a lista congela como ela desenhou.
- **4c (acessórios do show)**: o `PUT` e o `DELETE` da ficha de acessórios e a `print-event`
  recusam o cancelado pela trava (409 `cancelado`; a impressão volta com o motivo); o painel
  esconde a edição e "Imprimir fichas" some (cenário dela "se inverte", como ela previu). Não é
  dado de venda.
- **2b (EducaManto)**: a **troca de tipo** de um cancelado é recusada com o motivo (409
  `cancelado`; cenário 24 dela no ramo "A"); o cartão do orçamento EducaManto já ficava sem ações
  em qualquer resposta. Não é dado de venda — e o dinheiro não muda, porque a 1b congela o
  beneficiário no ato. *(Costura de 13/10, sexta rodada — 2b-Q7 = B e 2b-Q1/Q2 = B.)* A 2b cria
  duas escritas novas que seguem a regra daqui (1c-Q2: "evento cancelado não aparece em nenhuma
  lista de escolha"; 1c-Q5: as recusas dizem o motivo): a **ligação de um ensaio a mais eventos**
  (`POST /api/ensaios/<id>/eventos`, Peça 3 da 2b) recusa evento cancelado com 409 e o motivo, e a
  busca "Serve também a" não oferece cancelado — como o `…/vincular` daqui; e o **endpoint dos
  dias** com a ponta do musical recusa principal cancelado (409, a regra da 3b). A linha de
  leitura do orçamento EducaManto na tela do cancelado não tem ação (o cartão com Vincular,
  Reaplicar e Desligar saiu com a 2b-Q2 = B). As recusas moram na 2b; nada muda na trava daqui.
- **1b**: dona da exceção — `pode_editar_venda_do_cancelado` e a flag
  `can_edit_venda_cancelado` (seguem a D36; a Q8 = A, quarta rodada, firmou), as portas de venda e o `POST …/multas`
  novo; a trava daqui não passa por elas. *[Quarta rodada: Q11 = C e Q10 respondidas — o que
  muda nela está no bloco abaixo.]* *[Revisão de fidelidade, 13/10]* Duas perguntas
  abertas aqui mexem nela: a **Q11** (com B ou C, o recebedor e o PIX do BV no `PUT
  …/acrescimos` e os reembolsos entram pela função dela; com C, também o vendedor — e então o
  "vendedor diferente do gravado → 409" do contrato dela cai) e a **Q10** (com A, a multa tardia
  dela precisa aceitar artista já tirado da vaga). E uma contradição no plano dela, para ela
  resolver: a linha "a troca de vendedor na aba Comercial do cancelado não é travada" (premissa do
  beneficiário, `1b:2215-2218`) contra o contrato do `PATCH …/comercial` e o "o vendedor não"
  (`1b:1202`, `:2334`). *[Costura de 13/10: resolvida na conferência de 13/10 da 1b — a premissa
  foi refeita, e a 1b cita a Q8, a Q10 e a Q11 daqui em toda trava, com o que muda em B e em C.]*
- *[Costura de 13/10]* **1e e o hotfix da taxa e do vendedor**: a 1e (comissão que acompanha a
  venda viva depois do repasse) não toca o cancelado — a guarda dele no sincronismo é da 1b. O
  hotfix que a 1e registrou (a tela nova deixa a Comercial mudar a taxa e trocar o vendedor de
  qualquer evento; o Jinja não) devolve ao **vivo** a regra da tela antiga: taxa só do
  Superadmin; vendedor, a Comercial só preenche o vazio. A Q8 (opção B, "como no evento vivo") e
  a Q11 (o vendedor) passaram a dizer isso no "Por que importa" — nenhuma opção mudou de sentido.
  *[Quarta rodada: a Q8 = A e a Q11 = C deixam o vendedor do cancelado só com o Superadmin — o
  hotfix do vivo não o alcança.]*

*[13/10, quarta rodada]* **Recados das respostas Q8 = A, Q9 = A, Q10 (fluxo novo) e Q11 = C**
(não editei os planos deles):

- **1b (dinheiro do cancelamento)**: (1) **Q8 = A** — a `pode_editar_venda_do_cancelado` fica
  como está (só o Superadmin real); os cenários 16, 16b e 45b dela com CASTING e COMERCIAL → 403/409
  ficam firmes. (2) **Q11 = C** — entram na função: o vendedor no `PATCH …/comercial` (o
  "vendedor diferente do gravado → 409" do contrato dela **cai**; trocar passa o retido e a
  comissão do retido ao novo vendedor, no mês do cancelamento), o `PUT …/acrescimos` (valor,
  recebedor e PIX do BV; mudar valor **recongela**, como valor e taxa) e os reembolsos
  (`…/reimbursements`, `…/collect`, `DELETE`). É a "C +6 a 8" que ela já estimou. *[Costura de
  13/10, quarta rodada]* Duas coisas que a Q11 = C e a Q8 = A não fecham ficaram abertas **na 1b**
  (a dona das contas), não aqui: o que acontece com a comissão do retido que o vendedor antigo já
  recebeu (**1b-Q16**) e se a taxa corrigida no cancelado mexe na comissão já paga (**1b-Q17**).
  Nenhuma das duas muda a trava daqui. *[Quinta rodada, 13/10]* As duas foram A: o antigo
  devolve como saldo negativo numa comissão futura, o novo recebe a comissão do retido inteira,
  tudo auditável na tela de Comissões (1e); a taxa corrigida refaz para mais e para menos. Nada
  muda aqui. (3) **Q10** —
  três coisas no ato de cancelar e na multa: (a) emitir o **sino ao Casting** ("exclua os
  escalados e avise pelo WhatsApp") — `kind` novo no catálogo da 272 (*[costura de 13/10,
  quarta rodada]* `evento.cancelado_escala`, o nome da 1b), destinatário CASTING, um
  por dia cancelado com escalado a avisar, regime A, ao lado do `evento.cancelado` da equipe de
  Ensaio (Backend item 11; ~1 tarefa); (b) **guardar a lista de quem estava escalado no ato**
  (~~sugestão: JSON em `event_cancellations`~~ *[costura de 13/10, quarta rodada]* a tabela
  `event_cancellation_elenco` da 1b, dentro da migration única) e fazer o "Lançar multa ao
  elenco" e o `POST …/multas` lerem dela, com nome e PIX do talento — a condicional "+2 a 3" que
  ela previa para a 1c-Q10 = A vale agora, e é o caso comum (o Casting tira todo mundo por
  pedido do sistema); (c) ~~conforme a **Q12** (aberta aqui) […]~~ *[13/10, quinta rodada — Q12
  = A]*: o e-mail do ato **continua** na 1b (1b-Q11 = B), e a condição "evento cancelado não
  manda o e-mail de remoção" em `casting_ops.assign_role` (`:150-161`) **sobe com a 1b**, junto
  do e-mail do cancelamento, que é dela (sem isso, entre a 1b e a 1c, o Casting que tirar alguém
  mandaria o mesmo e-mail duas vezes). A 1c não toca a condição; o verify daqui a confere.
- **2a (solicitar cancelamento)**: **Q9 = A** fecha o par da 2a-Q6 = C — motivo e autor do
  cancelamento seguem a mesma `show_comercial` do motivo do pedido; quem não é Comercial,
  Financeiro nem Superadmin lê "Cancelamento pedido — aguardando o Superadmin" enquanto espera e
  "Evento cancelado em DD/MM" depois. O aviso "seu pedido foi aprovado, o evento foi cancelado"
  leva ao Comercial a tela com o motivo (ele está entre os que veem). A aprovação passa pelo
  cancelar da 1b, que agora também pede ao Casting a exclusão — nada a mais na 2a. **Q8 = A**: a
  devolução combinada no pedido, depois de cancelado, só o Superadmin corrige.
- **4a (aniversariantes)**: (1) o elenco do cancelado deixa de "continuar nele" — o Casting tira
  os escalados; a escalação aceita que o cenário 30 dela lê existe até a remoção (ela semeia
  antes) e, tirada, `para_o_portal` não tem o que devolver — nada a mudar no desenho; (2) a
  mensagem pronta do WhatsApp do Casting (Frontend item 13) leva título, data e personagem e
  **nunca** o nome do aniversariante — a premissa 12 dela vale também para o WhatsApp; (3) o
  "e-mail de cancelamento aos escalados" que ela cita (1b-Q11 = B) continua (*quinta rodada*,
  Q12 = A).
- **4b (checklist do coordenador)**: (1) a frase "o elenco continua nele (`cancelar_evento`)"
  deixa de valer — o Casting tira os escalados, inclusive o coordenador; a lista congelada não
  perde nada, porque grava `done_by_name` na hora de marcar (4b, modelo) e não lê a vaga de hoje
  — conferir que o painel do cancelado não junta a lista com a escala atual para mostrar "quem
  marcou"; (2) o coordenador escalado fica sabendo pelo e-mail da 1b **e** pelo WhatsApp do
  Casting — a frase "fica sabendo pelo e-mail … e não por um aviso deste item" (4b, borda 12)
  vale (*quinta rodada*, Q12 = A: o e-mail do ato continua; a remoção não manda outro).
- **3a, 6a e 1e**: a 3a (evento com BV exige o PIX de quem recebe) convive com o 409 do
  cancelado ~~no mesmo `substituir_acrescimos`~~ *[costura de 13/10, quarta rodada: no cancelado
  a 1b não usa `substituir_acrescimos`, que apaga e recria as linhas e perderia o vínculo do BV
  do cancelado; usa `alterar_acrescimos_do_cancelado`, por id — e a regra do PIX da 3a vale
  também ali]* — agora, no cancelado, quem passa é o Superadmin
  pela função da 1b (Q11 = C). A 6a-Q9 = A deixa o canal só leitura no mesmo `PATCH …/comercial`
  em que o vendedor fica editável — a 6a já aplicou. A 1e não toca o cancelado. *[Costura de
  13/10, quarta rodada]* A taxa que o cancelamento congela é a da data de venda (1e-Q2), pela
  função única da taxa; corrigi-la depois no cancelado, com comissão paga, é a **1b-Q17**
  (*quinta rodada*: A, para mais e para menos) — nada aqui.

*[06/10, segunda rodada]* **O que os outros itens precisam saber da regra nova** (não editei os
planos deles — fora do papel):

- **1b (dinheiro do cancelamento, sobe antes)**: (1) o total fica com ela — `cancelados_do_periodo`
  e o retido na cascata e no Total vendido, numa linha própria, são o que mantém a DRE e o
  Dashboard Comercial certos **sem** listar o evento; a tabela "Eventos no período" e a lista de
  vendas continuam sem o cancelado (Q6 = A), então a sublinha "inclui R$ X retidos de N
  cancelamento(s)" e a linha "↳ Retido de cancelamentos" deixam de ser enfeite: são a única ponte
  entre a lista e o total na tela. (2) A seção 9 dela diz que a 1c faz "botão 'Mostrar
  cancelados' (lê `cancelados_do_periodo`)" e "selo nas fichas" — com a Q6 = A não há botão, e as
  fichas não mostram o cancelado: o `event_payment_status(…, cancelado=)` que ela prevê (`1b:728`)
  só serve onde ela mesma o usar. (3) A ficha da cliente: a 1b soma o retido em `total_sales`; a 1c
  tira o cancelado da lista e precisa, da mesma conta, a quantidade e o retido dos cancelados da
  cliente (chave `cancelamentos`) — mesma função `get_client_detail`, uma de cada vez. (4) O ramo
  `cancelado` do `SeloSituacao` só é desenhado em listas de coisas ligadas e nas listas de dinheiro
  dela (nota a emitir, linha de comissão) — ela é quem precisa dele primeiro; recomendo que o leve
  (divergência 6). *[Conferência da segunda rodada: saiu daqui o painel "Grupo comercial" — o dia
  cancelado deixa de aparecer nele; responde o ponto 3 da seção 9 da 1b ("se ele
  aparece com selo ou some do painel é da 1c"): **some**, e o "não oferece soltar o dia
  cancelado" da linha de `ComercialSection.tsx` na seção 5 da 1b fica sem tela — a recusa do servidor continua.]* (5) A frase final da caixa "Evento cancelado"
  (FR-025) diz onde o cancelado está agora: "saiu da agenda e das listas; fica na página de
  Cancelamentos e no card do período". (6) A "nota a emitir" com o selo é das poucas listas fora
  da página em que o cancelado continua — e com razão (dinheiro por fazer); idem os pagamentos da
  Planilha. (7) *[13/10 — Q7 = A com os dados de venda; recado da 1b pelo coordenador]* A 1b
  deixou uma função só, `pode_editar_venda_do_cancelado`, e a flag `can_edit_venda_cancelado`,
  que seguem a D36 até a resposta da **Q8** (aberta aqui, não lá); os dados de venda do cancelado
  na 1b são comprovantes (inclusive o da multa contratual), devolução e imposto, valor da venda e
  taxa (recongelam), data, forma de pagamento, parcelas e nota, e a multa ao elenco lançada
  depois por `POST …/multas` (novo, dela); vendedor, acréscimos e orçamento ficam travados
  (*revisão de fidelidade*: vendedor e acréscimos só até a Q11, aberta aqui). A
  trava da 1c libera essas portas pela função e pela flag da 1b, sem lista própria. **Recado à
  1b**: os reembolsos a cobrar da cliente (`…/reimbursements`) ficaram fora do conjunto e caem na
  trava daqui; se ela os vir como "pagamento" (palavra do dono), entram pela mesma função.
  *[Quarta rodada: Q8 = A firmou a D36; Q11 = C pôs no conjunto o vendedor, os acréscimos e os
  reembolsos — bloco "Recados das respostas Q8 = A…", acima.]* (8) O filtro de `/vendas/` Jinja e a
  recusa de agrupar cancelado estão nos dois planos: ficam com ela, que sobe antes.
- **2a (solicitar cancelamento)**: (1) toda recusa e todo filtro da 1c olham **só** `cancelled_at`
  — o evento com pedido pendente continua normal em tudo (agenda, busca, listas, escalar,
  convidar, formulário…) até o Superadmin decidir (premissa 31); (2) depois de cancelado, o evento
  some da agenda, da busca e das listas: o aviso "seu pedido foi aprovado, o evento foi cancelado"
  leva link para a tela do evento, que abre para o Comercial como abre hoje (premissa 32) — a
  página de Cancelamentos continua de Superadmin e Financeiro; (3) a passagem "pedido → cancelado"
  não tem estado intermediário na agenda: *[13/10, 2a-Q4 = C]* o evento com pedido aparece com o
  selo "Cancelamento pedido" (e "Evento em confirmação" no portal) e, cancelado, sai da agenda no
  ato, com o selo junto; a 1c não o esconde nem o trava enquanto espera (premissas 4 e 31); *[13/10,
  2a-Q6 = C]* o motivo e o autor do pedido ficam com Comercial, Financeiro e Superadmin — a página
  de Cancelamentos não alarga ninguém (premissa 19); o Financeiro lê na fila o motivo, o autor e a
  devolução inteira, mas não vê a faixa vermelha (2a-Q1 = B: só Comercial e Superadmin); o motivo
  do **cancelamento** na tela do cancelado, hoje à vista de todos (`agenda_read.py:728-730`), é a
  **Q9** daqui (recado da 2a) — *quarta rodada*: respondida A, a mesma regra do pedido; (4) a página de Cancelamentos ganha aqui filtros e a
  busca, e a 2a troca rótulo e título nas mesmas linhas — uma de cada vez; (5) o código das
  recusas é o mesmo `cancelado` que a 2a usa; (6) *[conferência da segunda rodada]* o diálogo da
  2a lê o N da venda de `group.satellites` do principal (`_group_block`, 2a `:510-513`): com o dia
  cancelado fora de `satellites[]` no principal vivo, o N da tela passa a contar só os dias vivos
  — o que o pedido alcança; o aviso conta N no servidor e precisa da mesma regra *(costura de
  06/10: a 2a já diz isso, e que, se subir antes da 1c, o servidor manda N pronto)*; (7)
  *(costura de 06/10)* o pedido **grava** o alcance ("todos os N dias" ou "só este dia", coluna
  nova da 2a — migration em qualquer resposta dela) e a fila "Aguardando decisão" da página de
  Cancelamentos o mostra: mais uma coluna nas mesmas linhas que a 1c mexe — uma de cada vez; o
  pedido pendente continua sem esconder nem recusar nada (premissa 31).
- **4a (aniversariantes)**: (1) o painel e o chip na tela do cancelado seguem a **Q7** —
  respondida A em 13/10: só consulta (bloco acima); (2)
  as listas dela (o comando `aniversariantes-pendentes` e qualquer lista na Home) já excluem o
  cancelado — é a regra geral; (3) ela lê os caminhos de vínculo formulário → evento; a 1c põe a
  recusa de cancelado em `apply_event_link` (`formularios_ops.py:465-503`), então a cópia do
  aniversariante nunca alcança um cancelado por esses caminhos — mesma função, uma de cada vez.
- **4b (checklist do coordenador)**: o desenho dela (cancelado = só leitura no ERP com 409
  `cancelado`; 404 no portal) é o da **Q7 = A**, respondida em 13/10 (bloco acima); o código `cancelado` é o mesmo das recusas da 1c; qualquer lista de
  eventos com checklist (página ou Home) segue a regra geral e não mostra o cancelado.
- **4c (acessórios do show)**: a premissa 10 dela ("o que o cancelado passa a recusar é assunto da
  1c") agora tem resposta parcial: as ações que o dono listou (Q2, Q5) não incluem a ficha de
  acessórios; o resto da tela é a **Q7**, respondida A em 13/10 — a ficha e "Imprimir fichas"
  (`app/figurino/routes.py:36-63`, que hoje imprime o cancelado) ficam só para consulta (bloco
  acima). Os avisos e as listas dela já pulam o cancelado. No
  `EnsaioSection.tsx`, a 1c só mostra `vincular.error` e a recusa de "Agendar ensaio" — o trecho
  vizinho do link dela em `EnsaioOwnPanel` (`:184`) fica menor.
- **2b (EducaManto)**: ~~o cartão do orçamento EducaManto na tela do cancelado segue a **Q7**
  (pedido do coordenador; não reli o plano da 2b)~~ *(costura de 06/10, relido o plano da 2b)*: o
  que segue a **Q7** é a **troca de tipo** de um cancelado (respondida A em 13/10: recusada com o
  motivo — 2b, borda "Evento cancelado" e cenário 24); o dinheiro não muda em nenhuma, porque a 1b
  congela o beneficiário no ato. O cartão do orçamento EducaManto já fica sem ações no cancelado
  (Vincular, Reaplicar, Desligar e "Criar o próximo dia" somem; o servidor recusa com 409 e o
  motivo) em qualquer resposta — é o par da trava do orçamento comum da 1b (`set_event_orcamento`
  → 409), não escolha da Q7. O histórico EducaManto da 2b lista só eventos vivos (premissa 31 de
  lá), pela regra geral da Q4. *(Costura da sétima rodada, 13/10.)* A 2b-Q14 saiu A e a 2b-Q15 B:
  o ensaio compartilhado (entre quaisquer eventos) não cai com um cancelado, só com o último; a
  1c-Q3 continua construída pela 1b e só ajustada pela 2b, que reusa daqui, sem mudar, as recusas
  (marcar e vincular ensaio a cancelado) e a busca filtrada — seção 4, Q3. Nada muda neste plano.
- **5a (luminária)**: o `AssociarDialog.tsx` sai da lista da 1c (o cancelado some da busca no
  servidor); ficam em `nfc_ops.py` só a recusa de vínculo novo em `update_tag` e a `situacao` em
  `serialize_tag`, com o selo em `/3d/tags` (premissa 20) — mesmo arquivo, funções diferentes. A
  1c (Q2 = B) toca `impressoes3d_ops.py` (`list_print_queue`, `list_pending_events`,
  `add_event_gift`); a 5a só lê `sync_event_gift_tags` (`:354`) ali. *(Costura de 06/10)* A 5a
  abriu a **5a-Q8** (a página pública da luminária de um show cancelado continua mostrando os
  vídeos e aceitando recado, como hoje, ou deixa de funcionar?), recomendada A, como hoje: é a
  luminária que já estava ligada antes do cancelamento (premissa 21 daqui), a 1c não a toca em
  nenhuma resposta, e o paralelo mais perto — o link de avaliação, que no cancelado diz à cliente
  que o evento foi cancelado (Q5 = B) — é a opção C de lá.
- **3b (calculadora e dias)**: a lista "Dias deste orçamento" dela segue a Q4 (o dia cancelado
  sai, sem linha nem link, sem botão — Q6 = A), feita por ela; o painel "Grupo
  comercial" da mesma aba também deixa de mostrar o dia cancelado no principal vivo (premissa 22;
  *[conferência da segunda rodada — dizia "continua mostrando o dia cancelado marcado"]*), feito
  aqui, no servidor. A recusa de
  agrupar cancelado (`validar_agrupamento`) que ela reusa é da 1b; o seletor de grupo já não
  oferece o cancelado (filtro de `search_events`).

**1b — Dinheiro do cancelamento (sobe ANTES, bloqueante)**: a função única do resumo do cancelado
(FR-026) em `cancel_ops`, de onde saem pago, devolvido, a devolver, retido, comissão do retido, BV
e imposto; o endpoint de cancelar com devolução (o verify daqui cancela por ele); a reconciliação
da comissão (a `comissao` da linha cancelada); o retido na cascata da DRE (FR-027) e nos números
do comercial (FR-032 — total vendido, ranking, meta, Performance da Home, `/admin/desempenho`,
ficha da cliente); o bloco `cancelamento` da tela do evento e a FR-037; o texto do banner
(FR-025). **Arquivos que as duas tocam** *[conferência da segunda rodada, 06/10: a lista dizia o
desenho de "selo e botão" — `situacao` por item na ficha da cliente, parâmetro e linhas na DRE,
`EventoStatus` e botão; corrigida pela Q6 = A; em 13/10 a Q6 = A foi escolhida e saíram as
marcas "só com B ou C"]*:
`app/calendar/cancel_ops.py` (1b: resumo, cancelar, alterar devolução; 1c:
`listar_cancelamentos`), `app/financeiro/vendas_ops.py` (1b: `build_kpis` com o retido; 1c: bloco
`cancelamentos` e o rótulo do grupo), `app/api/financeiro_read.py` (1b: cascata, Top Vendedores e
`paineis.cancelamentos`; 1c: o bloco do pipeline com a Q1 e o rótulo do grupo),
*[13/10, Q7]* `app/api/agenda_write.py` e `app/calendar/event_ops.py` (1b: as portas de venda
com `pode_editar_venda_do_cancelado` e o `POST …/multas`; 1c: a trava nas outras rotas — as
mesmas rotas não recebem as duas), `app/api/clientes_read.py` e `app/clientes/client_ops.py` (1b:
`total_sales`, contagens; 1c: lista sem o cancelado e a chave `cancelamentos`),
`app/talents/talent_ops.py` (1b: nada previsto; 1c: o histórico e os agregados sem o cancelado),
`app/api/agenda_read.py` (1b: bloco `cancelamento`, KPI do grupo sem o dia cancelado; 1c:
`satellites[]` sem o dia cancelado no principal vivo, `ensaios[]` sem o legado; *13/10*: 1b a
flag `can_edit_venda_cancelado`, 1c `somente_consulta` e as flags desligadas, no mesmo
`serialize_event_detail`), `lib/financeiro.ts` e `FinanceiroDashboardPage.tsx` (1b:
cascata/retido; 1c: card), `EventHeader.tsx` (1b: banner; 1c: nada, se a 1b já trocar o texto;
com a Q9 = A, o motivo e o autor só com `show_comercial`). *[Quarta rodada, Q10]*
`app/calendar/casting_ops.py` (1b: a condição do e-mail de remoção no cancelado — *quinta
rodada*, Q12 = A, certa; 1c: a remoção no cancelado marcando lido o sino do pedido) e `app/notificacoes/
notificacoes_ops.py` (1b: o `kind` do pedido ao Casting e a emissão; 1c: só lê) — funções
vizinhas, uma de cada vez.
Sem conflito de migration (1c não tem). A 1c nasce da `main` **depois** do merge da 1b.

*[06/10, resposta da Q3 = C; corrigido na conferência de 06/10]* **Da 1b, a mais — a 1c depende
disto**: (1) o cancelar da 1b tira no mesmo ato os ensaios do show (e os de cada dia cancelado,
pela 1b-Q1 = C) do banco e do Google — como o botão "Cancelar ensaio" e a troca de tipo da 239;
é o desenho do plano da 1b (seção 4, "Ensaio do show cancelado e aviso") e o texto da opção C
("sai da agenda e do Google Agenda no mesmo ato"); premissa 27 — e avisa quem marcou o ensaio e
os artistas escalados; (2) a 1b recusa cancelar um ENSAIO sozinho (409 `ensaio`), e por isso o
único ensaio cancelado que a 1c alcança é o legado; (3) `cancelados_do_periodo` não traz ensaio
(sem venda nem pago, premissa da 1b); (4) a mutação nova de cancelar invalida também o detalhe do
show. Dois fatos para o specify da 1b (seção 2): o ensaio não tem escalação própria — os artistas
a avisar são os do show; e o sistema **não guarda quem marcou o ensaio** (`create_ensaio` sem
autor nem log; 66 dos 67 ensaios ligados a show sem registro de criação). A 1b já leu "quem
marcou" como a equipe de Ensaio (premissa dela) e abriu a Q11 (público e canal do aviso)
*[conferência da segunda rodada: a 1b-Q11 foi respondida B — os artistas escalados recebem o
e-mail que já existe, a equipe de Ensaio recebe o sino só quando havia ensaio marcado, quem recusou
o convite não recebe; nada disso muda aqui, e o `limpar()` do verify já apaga os avisos do
sino]*. A abertura da seção 7 da 1b já foi corrigida; nas premissas dela ainda está "o elenco não recebe
aviso do sistema quando o evento é cancelado … O ensaio já marcado do show cancelado é pergunta da
1c" — resto que muda com esta resposta; quem consolidar a 1b troca. *[A versão anterior deste
parágrafo contava com a 1b gravando `cancelled_at` no ensaio, "sem apagá-lo" — o contrário do que
a 1b desenhou.]* Número para quem consolidar: a 1b escreve "43 têm só o 'Evento criado' do sync"
junto dos 67 ensaios ligados a show; no espelho, os 43 são de **todos** os ENSAIO (42 órfãos + 1
ligado) — dos 67 ligados, só 1 tem log de criação (`sql_ro.py`, `event_logs` por `event_id` e
mensagem com "criad", agrupado por `parent_event_id IS NOT NULL`: 42/42 órfãos, 1/67 ligados).

*[acrescentado em 02/10 pela conferência de código]* **O plano da 1b
(`docs/backlog/1b-dinheiro-do-cancelamento.md`) e este não descrevem o mesmo contrato em seis
pontos — acertar antes do specify de qualquer um dos dois** (a seção 4 daqui não foi reescrita):

1. **Gate do Financeiro**: a 1b diz que o `GET /api/events/cancelamentos` "ganha FINANCEIRO" **nela**
   (1b `:503`, `:556-557`, `:659`); este plano cria o mesmo gate (`_can_read_cancelamentos`). O
   relatório de integração dá razão a **este** plano: na entrega do dinheiro o endpoint fica com
   "Gate inalterado" (`pesquisa/00-integracao.md:137`) e é a de sinalizar que traz "gate SUPERADMIN
   ou FINANCEIRO e filtros" (`:151`). Só uma faz; se o dono preferir abrir a página ao Financeiro
   já na 1b, daqui saem o gate, o `no_banco` de `STATUS_DEVOLUCAO` e o texto de erro `:60`. *[02/10,
   revisão de negócio: a pergunta sobre o Financeiro e a fila de pedidos deixou de existir — o
   Financeiro lê a página inteira em qualquer das duas entregas (premissa 19).]*
2. **Formato do cancelado na página**: a 1b manda `resumo` (objeto por cancelado, 1b `:503`;
   `00-integracao.md:137`); aqui os campos estão soltos em `cancelados[]` (`pago`, `devolvido`, …,
   `devolucoes[]`). Vale o da 1b, que sobe antes; a 1c só acrescenta `filtros`, `total_retido` e
   `total_retido_escopo`. E o `devolucao` legado "fica um ciclo" **na 1b** — quando a 1c subir, o
   ciclo já passou: a 1c o remove, não o mantém por mais um.
3. **Dado do card**: a 1b já manda `paineis.cancelamentos` na DRE, "sempre enviado … é o dado do
   card da 1c" (1b `:508`; `00-integracao.md:142`), e tem `totais_cancelamentos`/`cancelados_do_periodo` em `cancel_ops`
   como "fonte única" (1b `:375-377`). Aqui o card lê uma chave `cancelamentos` na raiz, montada
   por "função pura em `vendas_ops`" (item 3 do Backend, que segue a emenda do RC-04) — a mesma
   soma com dois nomes e dois endereços, que é o que o "O que NÃO fazer" daqui proíbe ("a soma do
   card da DRE e do Dashboard tem de ser uma só"). O card da DRE lê `paineis.cancelamentos`; o do
   Dashboard Comercial chama a função que a 1b tiver criado, com o escopo do vendedor. *[06/10,
   segunda rodada: a seção 4 já segue isto — Backend, itens 3 e 4.]*
4. **Linhas canceladas por mês do cancelamento**: a função é a `cancelados_do_periodo(inicio, fim,
   *, seller_id, educamanto_only)` da 1b, não uma consulta nova daqui. *[06/10, segunda rodada:
   com a Q6 = A não há linha; a mesma função alimenta a lista do card.]*
5. **Devolução**: o predicado é o `filtro_devolucao` da 1b (categoria devolução + `event_id` +
   `status == "aprovado"`, "nunca por `disbursement_type`", 1b `:350-353`) — o `EXISTS` do filtro
   de estado daqui tem de usá-lo.
6. **Vocabulário**: a premissa 2 daqui ("nunca um booleano `cancelado` ao lado de `situacao`")
   bate de frente com três booleanos que a 1b cria: `_expense_dict.event_cancelled?` (1b `:483`,
   `:505`, `:641` — aqui o mesmo serializador ganharia `event_situacao`), `cancelado?` na nota a
   emitir (1b `:456`, `:508`) e `evento_cancelado?` na linha de comissão (1b `:506`). E a 1b
   desenha "nota a emitir com o selo" (1b `:552`, `:657`) **antes** de o `SeloSituacao` saber
   desenhar o cancelado, que é daqui. Decidir uma vez: ou a 1b já manda `situacao` nesses três
   lugares e leva o ramo `cancelado` do `SeloSituacao`, ou a premissa 2 perde o "nunca". *[06/10,
   segunda rodada]* O peso mudou: a 1c deixou de pôr selo na agenda, na busca e nas fichas, e a 1b
   passou a ser quem mais precisa do ramo `cancelado` (nota a emitir, comissão; *[conferência da
   segunda rodada: saiu "painel do grupo" — o dia cancelado não aparece mais nele]*).
   A seção 4 daqui já **lê** o `event_cancelled?` da 1b em Gastos Extras em vez de criar
   `event_situacao` ali; recomendação para o specify da 1b: ela leva o ramo do selo, e os três
   campos dela viram `situacao` (ou ficam como estão, com a premissa 2 dizendo "nunca dois campos
   no mesmo serializador").

**2a — Cancelamento pelo sistema, o resto da D1 ("Solicitar cancelamento" do Comercial com
aviso)**: toca `cancel_ops.solicitar_exclusao`/`recusar_solicitacao`, a fila `pendentes` da
página de Cancelamentos e o selo do pedido (que deixou de ser daqui — premissa 4). Sobe depois;
herda o selo do cancelado e a página já aberta ao Financeiro, que lê também a fila de pedidos
(premissa 19).
*[acrescentado em 02/10]* O plano da 2a (`docs/backlog/2a-solicitar-cancelamento-pelo-sistema.md`)
**também** desenha o ramo `exclusao_solicitada` do `SeloSituacao` (2a `:470`, `:558`, `:817`), com
outro rótulo ("Cancelamento pedido") e **condicionado à Q4 dela** ("a equipe interna fica sabendo
pela agenda?", 2a `:733`) — a premissa 4 daqui responde, como decisão técnica, uma pergunta que a
2a faz ao dono. Um dos dois sai: ou a premissa 4 cai e o ramo fica com a 2a, ou a Q4 da 2a perde a
parte "selo na agenda". *[resolvido na revisão de negócio de 02/10: a premissa 4 caiu — o ramo
`exclusao_solicitada` do selo é da 2a, conforme a resposta da 2a-Q4.]* A 2a ainda troca o rótulo
do menu e o título da página (`navigation.tsx:493-502`, `EventosCancelamentosPage.tsx`; 2a
`:460-463`, `:555-558`) — mesmas linhas que a 1c mexe para abrir ao Financeiro.

**2b — EducaManto tipo + equipe**: sem encavalamento (não toca cancelado nem agenda). *[06/10,
segunda rodada: ~~o cartão do orçamento EducaManto na tela do cancelado segue a Q7~~ a troca de
tipo de um cancelado segue a Q7 (respondida A em 13/10: recusada); o cartão do orçamento já fica sem ações — bloco acima, costura de
06/10. A 2b toca, sim, listas com cancelado: o histórico EducaManto de uma página, que passa a
trazer só os vivos.]*

**3a — BV chega ao evento, 3b — Calculadora**: sem encavalamento direto; a 3b toca
`EventCreatePage`, não as listas. *[Costura de 13/10]* A **Q11** daqui encosta na regra da 3a
"evento com BV exige o PIX de quem recebe" (B8 de lá): com a A, o recebedor e o PIX do BV ficam
como estavam no cancelamento — um PIX errado não se corrige depois; com a B ou a C, passam pela
função dos dados de venda da 1b no `PUT …/acrescimos`, e a 3a não muda (a recusa do PIX ausente
convive com o 409 do cancelado no mesmo `substituir_acrescimos`, como a seção 9 da 3a já diz).
*[Conferência da quarta rodada, 13/10: a Q11 foi respondida C — vale o ramo "com a B ou a C"; o
recebedor, o PIX e o valor dos acréscimos do cancelado passam pela função da 1b, só para o
Superadmin (Q8 = A).]* *[Costura de 13/10, quarta rodada: no cancelado a função da 1b é
`alterar_acrescimos_do_cancelado`, por id, não `substituir_acrescimos` — a recusa do PIX ausente
vale ali; a 3a passou a dizer o mesmo.]* *[acrescentado em 02/10]* A 3b agrupa os dias adicionais por
`group_ops.agrupar`/`validar_agrupamento` (3b `:476`, `:520`): a recusa de cancelado que a 1c põe
em `validar_agrupamento` passa a valer também para esse caminho — mesma função, sem conflito de
texto se a 3b não mexer nela (3b `:565`: "só se … precisar"). *[06/10, segunda rodada: a recusa
ficou com a 1b — bloco acima; a lista "Dias deste orçamento" da 3b segue a Q4 por conta dela.]*

**4a — Aniversariantes, 4b — Checklist do coordenador, 4c — Acessórios**: 4a e 4b sem
encavalamento de arquivo (tocam o portal, que aqui não muda) — *[06/10, segunda rodada]* mas as
três seguem a **Q7** (respondida A em 13/10: a tela do cancelado só para consulta — o que cada
uma faz está no bloco do topo desta seção), e a 4a lê `apply_event_link`, onde
a 1c põe a recusa (bloco acima). *[corrigido em 02/10]* A **4c toca o mesmo
componente**: põe um link em `EnsaioOwnPanel` de `EnsaioSection.tsx` (`:184`; 4c `:518`, `:585`),
onde a 1c mexe na lista de vínculo (`:188-192`, `:251-273` — *[06/10, segunda rodada]* agora só o
`vincular.error` e a recusa de "Agendar ensaio"). Trechos vizinhos — rebase da segunda. *[06/10,
Q3 = C; corrigido na conferência de 06/10]* A lista de ensaios do show no mesmo arquivo (`:362-403`) não muda com a Q3 (o filtro do ensaio cancelado é do servidor).

**5a — Luminária: recados e vários vídeos**: toca `app/impressoes3d/nfc_ops.py` (`add_delivery`)
e `/3d/tags`; a 1c toca `nfc_ops.update_tag` e `serialize_tag` *[06/10, segunda rodada: o
`AssociarDialog.tsx` saiu — o cancelado some da busca no servidor]*. Mesmo arquivo, funções
diferentes — merge limpo se uma subir antes da outra; se forem na mesma noite, rebase de uma
delas.

**6a — Marketing: canal do cliente**: *[corrigido em 02/10 — dizia "sem encavalamento"]* toca o
**mesmo bloco** do serializador da ficha da cliente (`clientes_read.py:81-89`: ela acrescenta
`events[].canal_aquisicao`, a 1c `events[].situacao`; 6a `:533`, `:659`) e a mesma lista de
`ClientDetailPage.tsx`/`lib/clientes.ts` (6a `:556`, `:679`). Conflito de texto certo — rebase da
segunda. *[06/10, segunda rodada: a 1c não põe mais `events[].situacao` — tira o cancelado da
lista e acrescenta `cancelamentos` ao lado; o conflito de texto continua, menor. E o canal de
aquisição de um cliente cujo único evento foi cancelado: a lista da ficha não o mostra, mas a 6a
conta o canal pelas respostas do formulário, 1d-Q2 — sem efeito no número dela.]* *[Costura de
13/10]* Pela Q7 = A, o canal do cancelado só se lê no desenho da 6a até a **6a-Q9** (o canal conta
como dado de venda?), aberta lá — irmã da **Q11** daqui (vendedor, acréscimos e reembolsos): as
duas perguntam **o que** entra nos dados de venda; **quem** mexe é a Q8, que a 6a-Q9 B cita.
*[Conferência da quarta rodada, 13/10: respondidas — 6a-Q9 = A (o canal do cancelado só se lê),
Q11 = C (vendedor, acréscimos e reembolsos são dados de venda) e Q8 = A (só o Superadmin).]*
**6b — Gasto por canal e Desempenho**:
toca `FinanceiroDashboardPage.tsx` e `financeiro_read.py` (relatório com a DRE); sobe depois da
onda 3 e, portanto, depois desta — rebase sobre o card (sem botão, Q6 = A).
*[acrescentado em 02/10]* A 6b também mexe em `GastosExtrasPage.tsx`, `lib/gastos.ts` e no
`_expense_dict` de `gastos_read.py` (6b `:130-131`, `:477`) — onde a 1c põe o selo (lido do campo
da 1b) e o select com o vínculo atual.

**298b — Sinônimos do formulário**: sem encavalamento.

*[crítica de completude, 02/10]* **O que os acréscimos desta crítica encavalam**:

- **1b** — `useCancelarEvento` (`lib/eventOps.ts:135`) é reescrito por ela (corpo novo do
  cancelar): as invalidações a mais entram onde a mutação estiver depois do merge.
  `ComercialSection.tsx` é o arquivo da grade "Resultado do cancelamento" da 1b (`:102`); ~~o selo
  na lista de dias do grupo é outro trecho (`:1052`)~~ *[conferência da segunda rodada: a 1c não
  toca mais esse arquivo — o dia cancelado sai do painel pelo servidor]*. A premissa 22 dependia da **1b-Q1** (grupo;
  respondida C em 06/10 — a premissa 22 foi conferida contra a resposta),
  e a Q5 = B recusa escalar no cancelado — a 1b não pode contar com escala editável depois do
  cancelamento (o rascunho `:663` registra que hoje ela é).
- **1d (298b) e 6a** — tocam `formularios_admin_read.py` (`:88`, o detalhe da resposta) e
  `FormulariosAdminPage.tsx`; o `event_situacao` da premissa 24 é vizinho de linha
  (`:89`) — rebase da segunda.
- **2b, 3b, 4b** — citam `casting_ops.py` (teto de cachê, transporte, convite do coordenador)
  sem alterar as funções que a Q5 tocaria (`assign_role`, `add_role`, `send_invite`,
  `convidar_recem_escalados`); a 4b não cria e-mail novo (4b, premissa 22). Sem conflito de texto
  previsto; quem subir depois reconfere as linhas.
- **3b** — toda venda de vários dias vira grupo: o rótulo "(N eventos)" só com os vivos e o
  painel sem o dia cancelado (premissa 22; *[conferência da segunda rodada — dizia "o selo no dia
  cancelado"]*) passam a valer em toda venda assim, não só nos 7 grupos de hoje.
- **`DUVIDAS.md` e `ENCAVALAMENTO.md`** (não editados — fora do papel): a 1c passa a ter **Q1–Q5**;
  a Q5 é nova e não tem par em outro plano. *[06/10]* A Q3 foi respondida (C): a linha "1c-Q3
  muda a 1b se a resposta for C" vira dependência firme — a 1b cancela o ensaio e avisa; a 1c só
  o mostra como cancelado *[conferência da segunda rodada: resto anterior à conferência de 06/10 —
  a 1b tira o ensaio do banco e do Google, e a 1c não o mostra em lugar nenhum, premissa 27]*.
  *[06/10, segunda rodada]* Q1, Q2, Q4 e Q5 respondidas; **Q6 e Q7
  novas** — a Q7 é par das telas da 4a, 4b, 4c e 2b (todas seguem a resposta dela), e a Q6 é par
  da lista "Dias deste orçamento" da 3b (que nunca ganha o botão). *[13/10, terceira rodada]* Q6
  e Q7 respondidas (A; A com os dados de venda); **Q8 e Q9 novas** — a Q8 é par da função
  `pode_editar_venda_do_cancelado` da 1b (que segue a D36 até a resposta), e a Q9 é par da 2a-Q6
  (o motivo do pedido). *[Revisão de fidelidade, 13/10]* **Q10 e Q11 novas** — as duas são par
  da 1b (a multa tardia pela vaga; o conjunto dos dados de venda da função dela). Regerar o
  `DUVIDAS.md`. *[13/10, quarta rodada]* Q8 = A, Q9 = A, Q10 (fluxo novo) e Q11 = C
  respondidas; **Q12 nova** — par da 1b-Q11 = B (o e-mail aos escalados que ela manda no ato) e
  da 1b (a condição do e-mail de remoção). Regerar o `DUVIDAS.md`; no `ENCAVALAMENTO.md`, a 1b
  ganha o sino ao Casting e a lista do elenco no ato. *[13/10, quinta rodada]* **Q12 = A**: a
  1b fica com o e-mail do ato e a condição em `assign_role`; nenhuma aberta aqui. Regerar o
  `DUVIDAS.md`.

**Riscos transversais que valem aqui**: deploy cruzado (campos opcionais no TS; o Dia e a busca
mudam de comportamento só quando o backend novo sobe); gêmeos Jinja (o filtro em `/vendas/`, no
Dia e no aviso de conflito; a DRE antiga não ganha nada); comissão por quatro portas — a
`comissao` do card é lida da 1b, o verify só confere que é a do retido, nunca a cheia.

## 10. Esteira e tamanho

**Nível 1** (constituição VI): sem migration e sem endpoint novo, mas toca agenda, busca,
comercial, financeiro, fichas, formulários, figurino, 3D, casting, o app público e o portal (só a
ficha de figurino — conferência da segunda rodada), umas dez telas
do app interno e um gate de papel novo — e muda o comportamento do Dia e da busca. Não cabe em
Nível 2. *[06/10, segunda rodada: eram "cinco domínios e oito telas"; o desenho trocou telas por
filtros de servidor, mas a Q2 e a Q5 respondidas somaram domínios.]*

**Esteira completa**: `/speckit-specify` (parte da História 8 e das FR-033 a FR-036 e FR-038 do
rascunho, com as respostas da seção 7 já no texto — Q1 a Q5 dadas em 06/10, Q6 e Q7 em 13/10,
Q8 a Q11 em 13/10 (quarta rodada); ~~a Q12 aberta, e o specify não começa sem ela~~ a Q12 em
13/10 (quinta rodada, A) — nada em branco; *[06/10, segunda rodada]* a FR-035 e a FR-036 do rascunho descrevem o
desenho que o dono trocou — o specify as reescreve pela seção 4, não as copia) →
`/speckit-clarify` (deve nascer com
quase nada: as emendas da pesquisa estão nas seções 4 e 8) → `/speckit-plan` (reconferir as linhas
desta base depois do merge da 1b) → `/speckit-tasks` → `/speckit-analyze` (lembrar: ele cruza
artefatos, não o código — conferir as afirmações contra `f6ad283`+1b) → `/speckit-implement` →
`/speckit-converge` → `manto-verify` → `manto-conferir-tela` → `manto-deploy`.

*[13/10, quarta rodada]* **Tamanho M — ~77 tarefas.** Sobre os ~70 da terceira rodada (com a
Q9 = A, agora escolhida): **Q8 = A**, 0 (a função da 1b já seguia a D36); **Q11 = C**, ~1 (o
painel de acréscimos, o de reembolsos e o vendedor abrindo pela flag da 1b, com cenário — a
porta e as contas são da 1b); **Q10, o pedido ao Casting**, ~6 — a pendência
`cancelados_a_avisar` no dashboard (~1), o bloco na Home com o WhatsApp e "Tirar da escala"
(~1), o `assign` do cancelado só com remoção e por `_can_casting`, com o sino marcado lido (~1),
a `CastingSection` no cancelado (~1), os cenários (sino, pendência, gate, e-mail, multa — ~1),
docs e tela aberta (~1). A **Q12** (*quinta rodada*: A) não muda o tamanho daqui: a condição
do e-mail de remoção é uma linha, e vai com a 1b (lá, +1, já contado); aqui só o passo 4 do
cenário do pedido ao Casting, com o controle do evento vivo, dentro do ~1 dos cenários. Do lado da 1b: o sino (~1), a lista do elenco no ato com a
multa tardia por ela (+2 a 3, a condicional que ela já previa) e a Q11 = C (+6 a 8, já
estimado lá). Teto ~79 — continua M; se faltar folga, saem primeiro as listas da premissa 24 e
o rótulo do grupo (viram dívida), não as recusas, a trava, o pedido ao Casting nem o verify.

*[13/10, terceira rodada — registro]* **Tamanho M — ~70 tarefas com a Q9 recomendada (A); ~69 com B ou C.**
A Q6 = A (escolhida) fica na tabela abaixo (~60, sem botão em lugar nenhum); a Q7 = A soma **~9**:
a trava no núcleo e nas rotas da tabela "Trava" (~2), o dispatcher Jinja e "Imprimir fichas"
(~1), `somente_consulta` e as flags desligadas no detalhe (~1), as seções da tela escondendo o
que grava e os painéis de venda pela flag da 1b (~2), os cenários "deve falhar", "a trava não
alcança as portas da 1b" e o controle do pedido pendente (~2), docs e tela aberta (~1). A
exceção dos dados de venda não custa nada aqui: a função, a flag e o `POST …/multas` são da 1b
(recado de 13/10), e por isso a **Q8 não muda o tamanho** desta entrega. A **Q9 = A** soma ~1
(motivo e autor do cancelamento pela `show_comercial`, com cenário). *[Revisão de fidelidade,
13/10]* A **Q10** não muda o tamanho (com B, uma rota a menos fora da trava; com A, como estava);
a **Q11** soma ~1 aqui com B ou C (o painel de acréscimos e o de reembolsos abrindo pela flag da
1b, com cenário) — a porta é da 1b. Teto ~71 — continua M; se
faltar folga, saem primeiro as listas da premissa 24 e o rótulo do grupo (viram dívida), não as
recusas, a trava nem o verify. Os números "Q6 = B/C" e "teto ~81" de 06/10, abaixo, ficam como
registro.

*[06/10, segunda rodada — registro]* **Tamanho M — ~66 tarefas com as duas recomendadas (Q6 = A, Q7 = A)**,
recontado sobre o desenho novo da seção 4:

| Fase | Antes (02/10, com Q2 e Q5 = B) | Agora (Q6 = A, Q7 = B) | O que mudou |
|---|---|---|---|
| Setup / foundational | ~8 | ~5 | saem `classeTituloSituacao` e `event_payment_status`/labels; ficam verify vermelho, sementes e `limpar()`, ramo do selo (se a 1b não o levar), frases e `codigo: "cancelado"` |
| Agenda e busca | ~11 | ~4 | sem botão, hooks, URL, ordenação, riscado e vazio; ficam o filtro do Dia (API e Jinja), o de `search_events`, o cenário 37 e as provas por mutação |
| Página de Cancelamentos | ~9 | ~10 | + a caixa de busca (premissa 30) e o filtro `mes` vindo do card |
| Card (Dashboard Comercial e DRE) | ~13 | ~6 | sem botão, linha cancelada, chaves de cache e vazio nas duas telas; ficam o bloco do pipeline com a Q1, os dois cards com lista e links, o rótulo do grupo, o cenário 40 e a regressão do `verify_205` |
| Fichas, Gastos, seletores, Q2, Q3, Q5 | ~27 | ~26 | talento vira uma linha; cliente ganha sublinha; seletores escondem em vez de bloquear (sai o desenho de três telas); entram o filtro por data, o select com o vínculo atual, `apply_event_link` com o painel "Pré-contrato" e a terceira cópia do conflito |
| Polimento | ~9 | ~9 | docs 00 a 05, textos, verifies antigos, tela aberta (sem a agenda com botão; com a página pública no celular) |
| **Total** | **~77** | **~60** | |

Somam: **Q7 = A ~6** (a trava única no núcleo, as permissões da tela pelo evento, "Imprimir
fichas", cenários) → **~66**; Q7 = C, ~7. **Q6 = B ~8** (parâmetro nos dois endpoints, linha
cancelada, botão, URL e chave de cache nas duas telas, vazio, `Record` fechados, cenários); **Q6 =
C ~15** (B + agenda: parâmetro no mês e no Dia, hooks, toolbar, URL, ordenação, riscado nas três
visões, vazio, revendedor). Teto: Q6 = C com Q7 = A, **~81** — ainda M (a 1ª entrega da 303 teve
148), mas aí o que sai primeiro, se faltar folga, são as listas da premissa 24 e o rótulo do
grupo (viram dívida), não as recusas nem o verify. *[Conferência da segunda rodada, 06/10: a
ficha de figurino do portal que passa a recusar o cancelado soma ~1 (endpoint, frase na tela,
cenário) e o painel "Grupo comercial" sem o dia cancelado tira ~1 (o filtro é do servidor; sai o
selo na tela) — os totais acima ficam.]*

*[o que segue é a estimativa de 01–02/10, sobre o desenho de "selo e botão" — fica como registro]*

**Tamanho M**, umas 40 tarefas:

- *Setup / foundational* (~6): `verify_<NNN>.py` vermelho com o cancelado de exemplo criado pela 1b
  e os quatro usuários de papel único; `SeloSituacao` com o selo do cancelado e
  `classeTituloSituacao`; `event_payment_status`/labels; constantes de texto das três recusas.
- *Agenda* (~8): `_query_month_events`/`build_agenda_month`/Dia com o parâmetro; hooks e chave de
  cache; toolbar, URL, ordenação no Mês, riscado nas três visões, estado vazio; cenário 37.
- *Página de Cancelamentos* (~6): gate, filtros, `listar_cancelamentos` em lote, tipos, tela,
  menu; cenário 39 e os 403.
- *Dashboard Comercial e DRE* (~8): parâmetro nos dois endpoints, `serialize_sale` com o resumo,
  bloco `cancelamentos`, corte por papel (Q1), linhas e cards nas duas páginas, `EventoStatus`;
  cenário 40 (parte de listas) e regressão do `verify_205`.
- *Fichas, Gastos e seletores* (~8): `situacao` nos três serializadores; agregados do talento
  (Q4); três recusas no núcleo + Jinja do ensaio; `EnsaioSection` com erro; `AssociarDialog`;
  candidatos do grupo; cenário 38 e o resto do 40; Q2 (+3 tarefas se B ou C); *[06/10,
  corrigido na conferência]* Q3 = C (+1 — ver a recontagem abaixo; o "+2 se B" saiu); selo na
  lista de tags (+1, premissa 20).
- *Polimento* (~4): `/vendas/` Jinja, docs 01–05, typecheck, ruff, conferência de tela nos dois
  temas.

**Migrations**: nenhuma. **Scripts no Shell do Render**: nenhum (não há dado legado: zero
cancelados no espelho e zero uso de "Cancelar" em produção até 29/09). Recontagem pré-deploy, só
leitura: `cancelled_at IS NOT NULL` e `google_missing_since IS NOT NULL` em produção, para saber o
que a página de Cancelamentos e a agenda mostram no dia.

**Deploy**: à noite, sozinho, numa noite **depois** da 1b (D34: cada entrega com o seu deploy;
reverter esta não desfaz nem a trava nem o dinheiro). Backend e bundle sobem no mesmo push em
ordem não garantida (~60 s de janela): o Dia e a busca só passam a esconder quando o backend novo
estiver no ar; o bundle novo com backend velho não acha `cancelamentos` e não desenha o card —
nada quebra na janela. Pós-deploy *[06/10, segunda rodada]*: conferir em produção que um
cancelado (se houver) não aparece na agenda nem na busca, que o card do mês o lista e que
`/events/cancelamentos` abre como Financeiro, com filtros e busca; *[13/10, Q7]* e que a tela de
um cancelado abre só para consulta, com os painéis de venda editáveis só para o Superadmin (Q8 =
A); *[quarta rodada]* e que a Home do Casting mostra os escalados dos cancelados que ainda não
saíram (os cancelados entre a 1b e a 1c aparecem de uma vez — conferir com o Casting antes,
para a lista não assustar). Na
janela do deploy, bundle novo com backend velho não recebe `somente_consulta` e mostra a tela
como hoje; backend novo com bundle velho mostra os botões, e o servidor recusa com o motivo —
nada se grava. (Antes: abrir `/agenda?cancelados=1` — saiu, Q6 = A.)

*[crítica de completude, 02/10]* **A estimativa de ~40 tarefas não bate com o desenho.** Contando
o que as seções 4 a 6 pedem, fase por fase:

| Fase | Estimado | O que o desenho pede | Recontagem |
|---|---|---|---|
| Setup / foundational | ~6 | + molde do verify (disjuntor, sementes descartáveis, `limpar()` das tabelas da 1b) | ~8 |
| Agenda | ~8 | 3 pontos de backend, 2 hooks, toolbar, URL, ordenação, riscado em 3 visões, vazio, cenário 37, Dia Jinja | ~11 |
| Página de Cancelamentos | ~6 | + erro com a mensagem do servidor, vazio filtrado, `devolucao` inválido, revendedor 403 | ~9 |
| Dashboard Comercial e DRE | ~8 | 2 endpoints, `serialize_sale`, bloco, corte por papel, e botão + linha + card + vazio em **duas** páginas, chaves de cache, rótulo do grupo | ~13 |
| Fichas, Gastos e seletores | ~8 | 3 serializadores, agregados, 3 recusas + Jinja, 3 telas de ficha, 3 seletores, selo dos satélites, conflito de agenda, 2 listas da premissa 24 | ~15 |
| Polimento | ~4 | 2 Jinjas, **seis** docs (00 a 05), os textos que mentem da seção 2, 9 verifies a rodar de novo (seis de `scripts/db/`, o 205, o 303 e o da 1b), tela aberta em ~12 telas e 2 temas | ~9 |

São **~65 tarefas** antes das respostas; Q2 = B ou C soma 4 (com o Jinja de "Agendar ensaio"),
Q5 = B soma 6 (C: 2), a premissa 20 soma 1. *[06/10, corrigido na conferência de 06/10]* A Q3
respondida (C) tira o "+2 se B" (a situação do show no ensaio) e põe **~1** (premissa 27): o
filtro do ensaio cancelado legado em `ensaios[]` do show e na Home da equipe de Ensaio, com o
cenário do verify (o ensaio do show cancelado sai do banco pela 1b, sem nada a desenhar aqui).
Fica **~66** com a Q3 e **até ~77** com Q2 e Q5 = B. *[A versão anterior dizia ~4, ~69 e ~80,
porque desenhava o ensaio cancelado guardado e riscado — ver seção 11.]*
Continua **M** (a 1ª entrega da 303 teve 148), mas no teto: se o specify quiser folga, o que sai
primeiro são as listas da premissa 24 e o rótulo do grupo (viram dívida), não os seletores nem o
verify. E o specify parte de **cinco** respostas da seção 7, não quatro (uma já dada).

*[crítica de completude, 02/10]* **Deploy cruzado — o que faltava dizer**: (1) na janela com
bundle novo e backend velho, o Financeiro vê o item de menu e recebe 403 — some sozinho em ~1
min, não é regressão; (2) a chave legada `devolucao` só é
removida se o bundle da 1b já não a lê — navegador com a tela aberta desde antes mostra versão velha (lição "deploy × cache do
bundle"): conferir no plan, e na dúvida manter mais um ciclo; (3) com Q5 = B, a página pública de
avaliação com bundle velho recebe a recusa nova como erro genérico — aceitável, e é o único ponto
desta entrega que toca o app público; *[conferência da segunda rodada]* idem a ficha de figurino
do portal, que com bundle velho mostra o texto fixo "Você não está escalado neste evento" para a
recusa nova até o bundle trocar. **Recontagem pré-deploy, a mais**: usuários com papel
FINANCEIRO em produção (no espelho, zero) e satélites cancelados
(`cancelled_at IS NOT NULL AND group_leader_id IS NOT NULL`). *[06/10, Q3 = C; corrigido na
conferência de 06/10]* E ensaios cancelados (`event_type = 'ENSAIO' AND cancelled_at IS NOT
NULL`): só o cancelamento antigo (224) os deixa — a 1b apaga o ensaio do show cancelado e recusa
cancelar ensaio sozinho —; se der zero, os dois filtros da premissa 27 são só proteção.

## 11. Conferência

### Conferência de código — 01/10/2026

Refutador de código, `main` em `f6ad283`. Método: cada `arquivo:linha` reaberto nesta base; cada
"o código faz X" lido na função (não na docstring); cada SQL da seção 3 rodado de novo pelo
`sql_ro.py`; cada spec/doc/decisão citada aberta. Correções feitas **no lugar**; aqui fica o
registro. Bloco gravado por partes — se cortado, vale o que está abaixo.

**Seção 2 — 303 e agenda (bloco 1, conferido)**

- `app/models.py:426-447` (`situacao`/`situacao_desde`), `app/constants.py:573-575`,
  `agenda_read.py:70-95` (`serialize_event_summary` manda `situacao`/`situacao_desde`),
  `:128-137` (`build_agenda_month` sem parâmetro), `:706-750` (detalhe: `situacao` :742,
  `cancelled_*` :728-730, `google_html_link` nulo :715-719), `sumico_ops.py:157-163`
  (`filtro_marcados` = marca E `cancelled_at IS NULL`) e `:533` (`faixa_sumidos` usa o predicado
  em :545): **confere**.
- `SeloSituacao.tsx:31-51` devolve `null` fora de `sumiu_do_google` (:32); docstring :24-26;
  montado em `CalendarGrid.tsx:128`, `AgendaListView.tsx:59` (fora do `span` do título),
  `DayTimelineView.tsx:83, :146, :150`, busca por `AgendaListItem` (`AgendaSearchResults.tsx:6,
  :26`): **confere**. Detalhe: o ícone do selo de hoje é `CalendarX`, não `Ban` — o `Ban` do
  desenho é escolha nova, não reuso.
- `CalendarGrid.tsx`: `MAX_VISIBLE_PER_DAY = 3` em :16 **confere**; o `Link` do chip vai de
  **:121** a :131 e o `hover:opacity-80` está em **:126** (o texto dizia :120 e :125 — corrigido);
  agrupamento por dia em :39-46; comentário de contraste em :104-105 **confere**.
- `lib/agenda.ts:11` (`SituacaoEvento`), `:27-29` (`situacao?`/`situacao_desde?` opcionais),
  `:44-57` (hooks sem parâmetro), `AgendaPage.tsx:36-39` (`view`/`date`/`q`), `:81-86`
  (`updateParams` copia os parâmetros), `AgendaToolbar.tsx:4-16`: **confere**.
- `app/calendar/routes.py:186-213` (`_query_month_events`, filtro em :204, docstring :192-194,
  janela :201-209), `_build_events_from_db` :216-220, `app/api/agenda.py:81-99` (Dia sem filtro de
  cancelado — lido na consulta, não na docstring) e `:51-78` (busca), `event_ops.py:1500-1543`
  (`search_events` sem `cancelled_at`), `:1721-1730` (`link_ensaio_to_show` grava sem olhar
  cancelamento): **confere**.
- `portal_rating_ops.py:97-125` (`_event_ids_in_window`, filtro em :124) e `:232-247`
  (`_require_open_event`, 404 antes do 400): **confere**; `portal_ops.py:223, :355, :913`:
  **confere**.
- `cancel_ops.py`: a recusa do marcado (`EventoMarcadoError`) está em **:282-283**, não em
  :284-285 — corrigido; `aplicar_estorno_comissao` :146, `_registrar_devolucao` :176 (o
  `SpecialExpense` nasce em :192), `cancelled_at` + limpeza do pedido :310-316,
  `listar_cancelamentos` :344-407 (200 mais recentes :355-358; `_devolucao` :361-371 com
  `.first()`): **confere**.

**Seção 2 — página de Cancelamentos, Comercial/Financeiro, fichas, seletores (bloco 2, conferido)**

- `agenda_write.py:85-89` (`_can_delete` → `_CAN_DELETE = {SUPERADMIN}`, `routes.py:68`),
  `:665-674` (GET com o gate), `:2076-2097` (vincular ensaio; recusa só ENSAIO/ele mesmo em
  :2089-2092), `:2183-2224` (`grupo/candidatos`: `blocked_reason` só para satélite/líder,
  :2209-2212, e vem de `search_events`, que não filtra cancelado): **confere**.
- `EventosCancelamentosPage.tsx:29-32, :60, :147-148`, `navigation.tsx:361-387` (Financeiro),
  `:445` (Sistema), `:493-502` (item, comentário :494-495), `eventOps.ts:243-268`
  (`useCancelamentos` :260): **confere**.
- `vendas_ops.py:32-38` (labels), `:44-66` (`event_payment_status`), `:134-175`
  (`list_closed_sales`, filtro :169, docstring :154-157), `:284-290` (comissão por beneficiário),
  `:301` (`serialize_sale`), `:317`, `:344-357`; `financeiro_read.py:82-107`, `:120-176`
  (opt-in :153-156, `serialize_sales` :168), `:225-237` (filtro :233), `:279`, `:397-420`
  (`event_payment_status` :406); `financeiro/routes.py:278-282`, `:697-701`, `:1441-1466`
  (`events_q` :1445, `_event_commission` :1454): **confere**.
- `VendasPipelinePage.tsx:39-45, :123-160 (selos :136-145), :181-186, :224-228, :311-333
  (aria-pressed :327), :336-341 (contador :339)`, `lib/vendas.ts:9-14`,
  `FinanceiroDashboardPage.tsx:60-74, :207, :502-512, :545-572, :692-696`, `lib/financeiro.ts:94`:
  **confere**.
- `dashboard_service.py:26-37` (`not_cancelled`) e `:267-330` (`perf_filter` :290-292 sem
  cancelado), `admin_config_read.py:150-157`: **confere**.
- `client_ops.py:117-121, :132-159 (soma :158), :216-224`; `clientes_read.py:24-27, :81-90`;
  `ClientDetailPage.tsx:179-205`; `lib/clientes.ts:23`: **confere**. `talent_ops.py:225-235,
  :286-316 (agregados :302-316)`; chamadores de `get_talent_profile` = `talents_read.py:114` +
  quatro em `talents_write.py` (:52, :182, :209, :236); `TalentDetailPage.tsx:853-860, :879-895`;
  `lib/talents.ts:141`: **confere**.
- `gastos_read.py:31-57 (:52)`, `:79-92`; `gastos_ops.py:136-150` (sem filtro);
  `GastosExtrasPage.tsx:535`; `lib/gastos.ts:35`: **confere**.
- `EnsaioSection.tsx:188, :192, :251-270` (botão sem `disabled`, `vincular.error` nunca lido —
  grep só acha `.isPending`/`.mutate`); `nfc_ops.py:289-315` (só "existe", :309-314);
  `AssociarDialog.tsx:34, :38-46, :87-94, :95-99`; `combobox.tsx:32-33` (`badge`, `disabled`);
  `group_ops.py:116-139`; `AgruparEventosDialog.tsx:195-218`; `impressoes3d_ops.py:413`
  (`list_print_queue`) e `:448` (`list_pending_events`) sem `cancelled_at`; `docs/05:496` = dívida
  74: **confere**. Nuance: a linha 74 fala em "agendar ensaio, vincular presente 3D e Fila 3D";
  as **pendências** de presente (`list_pending_events`) não estão escritas nela — a Q4 as
  acrescenta, e está certo acrescentar.
- `EventHeader.tsx:278` (Sincronizar com `google_html_link || sumiu_do_google`), `:286` (Editar
  no Google só com link), `:398-403` (Voltar para `/agenda`), `:408-419` (banner; frase em :417):
  **confere**. `ComissoesPage.tsx:303-315`: **confere**.
- Textos que mentem: `models.py:400-407` ("não aparece na agenda nem em nenhuma métrica"),
  `navigation.tsx:494-495`, `docs/02:339`, `docs/02:1749` ("única porta de entrada"),
  `docs/01:221` ("sai da agenda e de **toda** métrica"): **todos conferem**. Mas a linha 221 do
  `docs/01` está na **§2 (Schema e Models, tabela `calendar_events`)**, não na §3.1 (§3.1 é
  "Autenticação e sessão") — corrigido nas seções 4 (Docs) e 5.

**Seção 3 — números (conferido, todos reproduzem)**

Rodados de novo em 01/10: `0|0|0|0|0`; pedidos 0; marcados 0; `event_logs` com "cancel" 0;
estornos `2|0`; devoluções 0; meses `60/7 · 60/4 · 60/7 · 33/6 · 16/3`; talentos 184; clientes
`227|13`; `82|91|19|15|67`. A tabela do carimbo chama-se `audit_logs` (último `created_at`
2026-10-01 04:54:24) — nome corrigido no texto. `special_expenses.payment_status` só tem
`nao_pago` e `pago` no dado de hoje (o `no_banco` existe no vocabulário, não no dado).

**(retomado em 02/10)** — o revisor de 01/10 foi cortado aqui; os blocos acima não foram refeitos.
Abaixo: seção 1 (citações do rascunho, do PLANO e das decisões), seções 4 a 10 (o que afirmam do
código) e os consumidores que o batedor não citou.

**Correções de 01/10 que estavam registradas mas não tinham chegado ao texto (aplicadas em 02/10)**

O bloco acima diz "corrigido" em quatro pontos; o texto das seções 2 a 5 ainda trazia o valor
velho. Reabri cada um e apliquei no lugar:

- `CalendarGrid.tsx`: o `Link` do chip é `:121-131` e o `hover:opacity-80` está em `:126`; o
  agrupamento por dia é `:39-46` (dizia :120-131, :125 e :40-46).
- `cancel_ops.py`: a recusa do marcado é `:282-283`; a limpeza do pedido termina em `:316`
  (dizia :284-285 e :310-317).
- `audit_log` → `audit_logs` (seção 3).
- `docs/01:221` fica na **§2.2** (Agenda e Eventos, tabela `calendar_events`), não na §3.1 — e a
  §4.3 do `docs/01` é só a tabela de gates: os contratos vão nas §3.3, §3.4, §3.6, §3.7, §3.8 e
  §3.13.2b. Achado junto: o `GET /api/events/cancelamentos` **não está escrito** no `docs/01`
  (grep por "cancelament" só acha :681 e :996, que são outra coisa) — dívida de documentação da
  224 que esta entrega quita ao escrever o contrato. Seções 4 (Docs) e 5 corrigidas.
- Faixas de linha afinadas na seção 2: `agenda_read.py` `google_html_link` nulo `:715-719`;
  `lib/agenda.ts` opcionais `:25-29`; `agenda.py` busca `:51-77` e Dia `:80-99`; `search_events`
  `event_ops.py:1500-1558` (a consulta fecha em :1558); `AgendaPage.tsx` `:36-39`.

**Seção 1 — citações do rascunho, do PLANO e das decisões (conferido)**

- As duas falas do dono (`entregas-2-e-3-rascunho.md:118-120` e `:125-128`), a divisão das entregas
  (`:9-18`: entrega 3 = História 8, o resto da FR-033, FR-034 a FR-036 e FR-038, cenários 37 a 39 e
  as telas do 40; FR-037 e "o backend da página de Cancelamentos lendo o resumo" na entrega 2), a
  linha 1c da tabela de ondas (`docs/specs/PLANO_BACKLOG_SETEMBRO.md:135`), D1 (:83), D18 (:100),
  D30–D33 (:107), D34 (:108), D35 (:109) e a recontagem "zero uso" (:65): **conferem**, palavra por
  palavra.
- FR-033 a FR-038 (`:600-621`), História 8 e os cinco aceites (`:364-405`), SC-008 (`:774`), RBAC
  (`:685-689`), cenários 37 a 40 (`:740-743`), FR-025 (`:639-645`, que cita o banner "sumiu da
  agenda") e FR-032 (`:593-596`): o plano os cita certo. O exemplo do verify (2.000 / 1.000 / 600 /
  400 / 18 / 40) é o do cenário 26 e do aceite 8.4.
- **Refutado e corrigido (Q1)**: o "Recomendado" dizia que a opção B entrega "exatamente o que o
  aceite 8.3 descreve" e listava seis campos; o aceite 8.3 (`:399-401`) cita **quatro** (1
  cancelado, pago, devolvido, retido). Os seis são a FR-034 menos imposto e efeito no resultado.
  Texto do Recomendado corrigido; a opção C já dizia "os quatro do aceite 8.3" e estava certa. **O
  revisor de negócio deve reler a Q1**: a base da recomendação B deixou de ser "a letra do aceite"
  e passou a ser "o aceite + o que o vendedor já conhece".
- Seção 3, os dois estornos: `audit_logs` confirma que os dois nasceram de `auto_deleted` do sync —
  evento 412 em 07/08 e o 1244 em 17/09 (não só o 1244). A frase do plano continua verdadeira.

**Seções 4 a 6 — backend (conferido até aqui)**

- `financeiro_read.py`: `_resolve_vendas_scope` :82-106; pipeline :120-175 com `_can_view_vendas`
  (:52-55, :132) e o opt-in `in ("1", "true", "sim")` (:153-156); DRE :183 com
  `_has_role(FINANCEIRO, SUPERADMIN)` (:214), filtro :233, opt-in :279: **confere**. O "196 tirou
  custo e lucro de propósito" da Q1 está na docstring :123-126.
- `agenda_write.py`: `api_link_ensaio` é **:2074-2095** (recusa :2089-2092), `api_grupo_candidatos`
  é **:2181-2223** (`blocked_reason` :2210-2214) — o texto dizia :2076-2097, :2183-2224 e
  :2209-2213; corrigido nas seções 2 e 4. A tradução `EnsaioValidationError` → 400 com `fields` dos
  vizinhos está em :2012-2013 e :2041; a classe é `(field, message)` (`event_ops.py:1573-1579`):
  **confere**. `api_agrupar_eventos` devolve **409** com a frase de `validar_agrupamento`
  (:2264-2266): **confere**.
- Jinja do vínculo de ensaio: `routes.py:2690-2720`, `link_ensaio_parent`, grava direto sem chamar
  o núcleo (:2711): **confere**.
- `verify_303.py`: `GoogleFalso` :274, `_no_banco` :527, `cenario` :543, `_usuario` :618,
  `guarda_de_ambiente` :914, `limpar` :956: **confere**. `cancelar_evento` só chama o Google com
  `remover_do_google and event.google_event_id` (`cancel_ops.py:300-308`): **confere**.
- **Refutado e corrigido**: os cenários de pipeline do `verify_205.py` estão em **:1181 e :1298**
  (dizia :1142 e :1259).
- **Refutado e corrigido (contratos, linha de Gastos)**: o RBAC de `GET /api/gastos` e
  `GET /api/gastos/eventos` **não é** `_require_financeiro`. Os dois só têm `api_login_required`:
  a lista devolve os gastos **próprios** a quem não é Financeiro/Superadmin (`gastos_read.py:
  60-74`) e o seletor por data não tem gate de papel (`:77-92`; devolve `{id, label}`). O
  `event_situacao` e o `situacao` do seletor chegam a qualquer papel que lança gasto.
- **Refutado e corrigido (NFC)**: "tag nunca se solta" é falso — `update_tag` desassocia com
  `event_id: null` (`nfc_ops.py:309-310`; a docstring `:297-303` diz "desassociar"). O que não
  existe é **apagar** tag. A regra "só recusa vínculo novo" continua certa; o motivo foi reescrito.
  O `AssociarDialog` manda só `{event_id}` ou `{client_id}` por seleção (`:64-66, :90`).
- **Refutado e corrigido (menu)**: "a seção Sistema é toda de Superadmin" é falso —
  `navigation.tsx:447-454`: "Usuários" aparece para SUPERADMIN **e** FINANCEIRO. (A revisão do
  SF-07 dizia o mesmo e chamava a seção de "Administração"; o rótulo é "Sistema", `:445`.) Seções
  2, 4 (item 5 do Frontend) e premissa 12 anotadas: duplicar o item é escolha, não necessidade.
- **Refutado e corrigido (verify)**: quem trava o e-mail não é `MANTO_SEM_THREADS=1`; é o
  `_suppress_mail` (`app/config.py:100-118`, banco em `localhost`), lido em `:253`. Seção 6
  corrigida.
- `nfc_write.py:52-76` (`PATCH /api/3d/nfc/<id>`, `require_3d_access`, 400 com `fields`),
  `impressoes3d_ops.py:354, :397` (`sync_event_gift_tags`, o segundo caminho que liga tag a
  evento — base da Q4), `event_ops.py:1648` (`create_ensaio` escreve no Google com
  `insert_event`), `list_print_queue` :413-442 e `list_pending_events` :448-476 sem filtro de
  cancelado, `talent_ops.py:286-316` (`history.items`, `total_earned` :303, `last_event` =
  primeiro da lista :286), `clientes_read.py:81-91`, `portal_ops.py:321` (`em_confirmacao`),
  `CalendarGrid.tsx:160` (`min-w-[560px]`), invalidações por prefixo `["agenda"]`/`["agenda-dia"]`
  (`eventOps.ts:81-82, :149-151, :215-216, :421-422`), Planilha listando o gasto com
  `disbursement_type` (`financeiro_read.py:695`): **confere**.
- Q3: a página **não tem** botão de decidir — a única ação da fila é o link "Abrir evento"
  (`EventosCancelamentosPage.tsx:107-111`); recusar/cancelar moram na tela do evento, atrás de
  `_can_delete`. "As ações seguem só do Superadmin" é verdade sem nenhuma mudança na página.
- Pesquisa: SF-03, SF-04, SF-07, SF-08, SF-11 (`frente-agenda-telas.md:94-96, :123-125, :217-219,
  :249-251, :335-337`) e RC-04, RC-05, RC-06, RC-10, RC-11, RC-12 (`frente-comercial.md:142-146,
  :178-182, :211-215, :345-349, :353-377, :399-403`) dizem o que o plano lhes atribui; a ordem
  303 → dinheiro → sinalizar está em `00-integracao.md:296-306`. Nuance da Q2: o RC-10 não pediu
  "que o dono fixe" — a emenda (`:347`) manda **acrescentar uma linha à FR-036**; quem deixa a
  escolha ao dono é o SF-11 (`:337`: "ou, se o dono preferir manter a contagem…"). A pergunta
  continua legítima.

**O que o batedor não citou (acrescentado no lugar, marcado "[acrescentado em 02/10]")**

- **Gêmeo Jinja do Dia** — `agenda_day`, `app/calendar/routes.py:523-552`, mesma consulta sem
  filtro de cancelado. Seções 2, 4 (item 7) e 5.
- **Plano da 1b × este plano** — seis divergências de contrato (gate do Financeiro, `resumo`
  aninhado × campos soltos, `paineis.cancelamentos` × `cancelamentos`, `cancelados_do_periodo`,
  `filtro_devolucao`, três booleanos de cancelado × "um vocabulário só"). Seção 9.
- **Verifies antigos** que passam pelos mesmos caminhos (`scripts/db/verify_cancelamento_evento.py`
  — exige 403 do Comercial e o cancelado fora de `build_agenda_month`/`list_closed_sales` —,
  `verify_145`, `verify_196`, `verify_156`, `verify_157`, `verify_189`). Seção 6. O `verify_303.py`
  não quebra: o Dia que ele consulta (`:1136`) é de evento marcado, não cancelado.
- **Lista de `/3d/tags`** (`serialize_tag`, `nfc_ops.py:341-368`) mostra o evento da tag sem
  situação; **`gastos_write.py`** reusa `_expense_dict` em cinco respostas; **agrupamento Jinja**
  herda a recusa pelo alias `routes.py:1480`. Seção 2.
- **Mais dois textos que mentem**: docstring de `EventosCancelamentosPage.tsx:34-38` e de
  `api_listar_cancelamentos` (`agenda_write.py:668`). Seção 2.
- **`docs/01` não documenta `GET /api/events/cancelamentos`**. Seção 4 (Docs).
- **Seção 9, outros planos da rodada**: a 2a desenha o mesmo ramo `exclusao_solicitada` do selo e
  pergunta ao dono se ele deve existir (bate com a premissa 4); a 3b reusa `validar_agrupamento`;
  a 6b mexe em `GastosExtrasPage`/`_expense_dict`.

**Fechamento (02/10/2026)**

- **Afirmações conferidas**: cerca de 250 no bloco inteiro — umas 165 em 01/10 (seções 2 e 3) e
  86 nesta retomada (seção 1: 22 citações de rascunho, PLANO e decisões; seções 4 a 10: 50
  afirmações de código, pesquisa e planos vizinhos; seção 3: as 14 consultas rodadas de novo em
  02/10, todas com o mesmo resultado — `0|0|0|0|0`, 0, 0, 0, `2|0`, 0, `60/7 · 60/4 · 60/7 · 33/6 ·
  16/3`, 184, `227|13`, `82|91|19|15|67`).
- **Refutadas e corrigidas (14)**:
  1. `CalendarGrid.tsx` `:120-131`/`:125`/`:40-46` → `:121-131`/`:126`/`:39-46`.
  2. `cancel_ops.py:284-285` (recusa do marcado) → `:282-283`; limpeza do pedido `:310-317` →
     `:310-316`.
  3. `audit_log` → `audit_logs`.
  4. `docs/01` "§3.1 linha 221" → **§2.2**; "contratos na §4.3" → §3.3, §3.4, §3.6, §3.7, §3.8,
     §3.13.2b (a §4.3 é só a tabela de gates).
  5. `agenda_write.py` `:2076-2097` e `:2183-2224` → `:2074-2095` e `:2181-2223`
     (`blocked_reason` `:2210-2214`); Jinja do ensaio `:2692-2720` → `:2690-2720`.
  6. Faixas afinadas: `agenda_read.py:713-718` → `:715-719`; `lib/agenda.ts:23-28` → `:25-29`;
     `agenda.py:53-79`/`:82-100` → `:51-77`/`:80-99`; `event_ops.py:1500-1552` → `:1500-1558`;
     `AgendaPage.tsx:33-39` → `:36-39`; `DayTimelineView.tsx:40` → `:41`; seção Financeiro do menu
     `:361-385` → `:361-387`.
  7. Q1, Recomendado: "exatamente o que o aceite 8.3 descreve" (seis campos) → o aceite 8.3 cita
     **quatro**; os seis são a FR-034 sem imposto e sem efeito no resultado.
  8. `verify_205.py :1142 e :1259` → `:1181 e :1298`.
  9. RBAC de `GET /api/gastos` e `/api/gastos/eventos`: "`_require_financeiro`" → só
     `api_login_required` (lista dos próprios gastos para quem não é Financeiro; seletor sem gate).
  10. "tag nunca se solta" → `event_id: null` desassocia; o que não existe é apagar tag.
  11. "a seção Sistema é toda de Superadmin" → "Usuários" já aparece para o FINANCEIRO.
  12. E-mail travado por "`MANTO_SEM_THREADS=1`" → por `_suppress_mail` (banco em `localhost`).
  13. 6a "sem encavalamento" → mesmo bloco de `clientes_read.py:81-89` e mesma lista da ficha.
  14. 4c "sem encavalamento" → mesmo componente (`EnsaioOwnPanel` de `EnsaioSection.tsx`).
- **Não conferidas** (marcadas aqui; o texto do plano já as trata como "a conferir"):
  - Zero uso de "Cancelar"/"Solicitar exclusão" e zero cancelados **em produção** hoje — só o
    espelho (dump com `audit_logs` até 01/10 04:54 UTC) e a recontagem de 29/09 do PLANO; produção
    não se consulta nesta rodada.
  - Tudo o que o plano atribui à 1b (função do resumo, `ResumoCancelado`, endpoint de cancelar com
    devolução, `PATCH …/devolucao`, retido na cascata): **não existe no código** em `f6ad283`; só
    foi cruzado com o plano da 1b e com `00-integracao.md`.
  - Contraste do `opacity-60` sobre `text-muted` nos dois temas e a grade a 560 px: depende de
    abrir a tela.
  - Jinja `/vendas/` e `/agenda/day/` "só pelo domínio direto do backend": lido em
    `docs/decisoes/PARADA_REMOCAO_JINJA.md:30-33`, não sondado.
  - A janela de ~60 s do deploy cruzado: depende de produção.
- **Faltava e foi acrescentado**: o gêmeo Jinja do Dia; as seis divergências com o plano da 1b; o
  choque da premissa 4 com a Q4 da 2a; os verifies antigos de `scripts/db/`; `serialize_tag` sem
  situação; `gastos_write.py` reusando `_expense_dict`; o agrupamento Jinja herdando a recusa; dois
  textos que mentem; o `GET /api/events/cancelamentos` ausente do `docs/01`; o toque da 3b e da
  6b nos mesmos arquivos.
- **Dúvidas da seção 7 cuja base mudou — para o revisor de negócio**:
  - **Q1**: o Recomendado deixou de se apoiar na "letra do aceite 8.3" (quatro campos, não seis).
    A opção C é a que coincide com o aceite; a B é o aceite mais comissão do retido, BV e "falta
    pagar". A revisão do RC-04 mandou "manter o padrão fechado" até o dono responder.
  - **Q3**: (a) a página não tem botão de decidir — "as ações seguem só do Superadmin" já é verdade
    sem mudança; (b) o plano da 1b abre a página ao Financeiro **antes** desta entrega: se valer a
    1b, a Q3 tem de ser respondida para a 1b.
  - **Q4**: a lista de `/3d/tags` (tag de evento cancelado sem selo) e o Dia Jinja são mais duas
    superfícies do mesmo tipo; não mexi nas opções.
  - **Q2**: base intacta (os quatro agregados saem da mesma lista, `talent_ops.py:286-316`); só a
    atribuição — quem deixou a escolha ao dono foi o SF-11, o RC-10 mandou emendar a FR-036.
  - **Premissa 4** (selo "Exclusão solicitada") é, no plano da 2a, pergunta ao dono: avaliar se
    sobe para a seção 7 daqui ou se sai deste item.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, base `main` em `f6ad283`. Conferido contra as D1–D36 e as "Premissas minhas"
do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`), a lista do que o dono já contrariou, as respostas
de 30/09, o rascunho congelado (`entregas-2-e-3-rascunho.md`: Clarifications `:96-134`, História 8
`:364-405`, FR-033 a FR-038 `:600-621`, RBAC `:672-689`), os planos 1b e 2a nos pontos em que este
se apoia, e o código e o espelho onde uma dúvida dependia de um fato. Bloco gravado por partes — o
que está aqui já foi aplicado no texto. Nenhuma "Resposta do dono" estava preenchida.

**Numeração nova da seção 7** (o `DUVIDAS.md` e o `ENCAVALAMENTO.md` citam a antiga — quem os
consolidar troca): Q1 = Q1 antiga (card do Dashboard Comercial); **Q2 = Q4 antiga** (Fila 3D,
pendências, agendar ensaio e vincular presente); **Q3 = nova** (ensaio já marcado de show
cancelado); **Q4 = Q2 antiga** (ficha do talento); a **Q3 antiga** (o Financeiro e a fila de
pedidos) saiu — virou a premissa 19. Ordem: da que mais muda a entrega (quem vê dinheiro; trabalho
real para evento que não acontece; a que mexe na 1b) para a que só muda três números de uma ficha.

**Conflitos com decisão, corrigidos.**

- **Q4 (ficha do talento), opção C antiga** — "o cancelado some do histórico do talento" — reabria
  a resposta do dono de 29/09 (D31: "busca e fichas de cliente e talento mostram o selo sempre",
  `entregas-2-e-3-rascunho.md:125-128`). O próprio texto da opção dizia "contraria a FR-036".
  Opção **removida**; ficam A e B.
- **Premissa 4 e item 1 do Frontend (selo "Exclusão solicitada" desenhado aqui)** — não contraria
  uma D, mas decidia em silêncio uma regra de negócio ("a equipe interna fica sabendo do pedido
  pela agenda?") que o plano da 2a **pergunta ao dono** (2a-Q4), com outro rótulo. Lição da 303.
  Desenho corrigido: o `SeloSituacao` desta entrega só ganha o ramo do cancelado; o do pedido é
  da 2a, conforme a resposta da 2a-Q4. Não abri pergunta nova aqui — seria a mesma pergunta duas
  vezes. Corrigidos: seção 4 (Frontend, item 1), seção 5, premissa 4 e seção 9 (parágrafo da 2a).

**Removida.**

- **Q3 antiga — "O Financeiro vê também a fila 'Aguardando decisão'?"** O código e o espelho
  respondem: (a) o pedido pendente, com motivo e autor, já vai no detalhe do evento para qualquer
  papel que o abre (`agenda_read.py:731-739`, sem gate) e o banner o mostra
  (`EventHeader.tsx:425-433`) — a fila não mostra ao Financeiro nada que ele não possa ler hoje;
  (b) a página não tem botão de decidir (conferência de código, acima); (c) **nenhum usuário tem
  o papel FINANCEIRO** (consulta acrescentada à seção 3). Virou a **premissa 19** (lê a página
  inteira; se o dono discordar, é uma linha). Fatos nas seções 2 e 3. Efeito fora daqui: o par
  "1c-Q3 × 2a-Q3" do `ENCAVALAMENTO.md` §5.4 deixa de existir; e a divergência 1 com a 1b (seção
  9) não depende mais de resposta do dono.

**Acrescentada.**

- **Q3 nova — o ensaio já marcado de um show que é cancelado.** O desenho proíbe ligar ensaio
  novo a show cancelado e calava sobre o que já estava ligado ("o que acontece com o que já existe
  no banco"). Conferido: `cancelar_evento` não toca nos filhos (`cancel_ops.py:254-340`); o ensaio
  segue na agenda e no Google; `ensaio_pai` é só `{id, title}` (`agenda_read.py:782-785`); no
  portal o bloco some junto com o cartão do show (`portal_ops.py:184-263`, `:355`). O plano da 1b
  não menciona ensaio-filho (grep). 16 shows futuros têm ensaio. Recomendado B (só sinal); a
  opção C é trabalho da 1b — por isso a pergunta tem de ser respondida antes do specify da 1b.
  Precedente citado na pergunta: a troca de tipo "sair de SHOW" já apaga os ensaios marcados,
  inclusive no Google (feature 239, `docs/03_HISTORICO_MUTACOES.md:3047-3049`) — o dono escolhe
  sabendo que a opção C repete uma regra que já existe. O caso de borda do rascunho ("o pai
  marcado não arrasta o ensaio", `:438-439`) fala do evento **marcado**, não do cancelado: não
  responde.

**Reescritas (mesma decisão, texto corrigido).**

- **Q1** — título e "Por que importa" em linguagem do dono (saíram "papel de gestão", "FR-034",
  "aceite 8.3", "endpoint", "gestor"); a base da recomendação B deixou de ser "a letra do aceite"
  (que cita quatro números) e passou a ser a regra da 196 (`vendas_ops.py:310`,
  `financeiro_read.py:125-126`: "custo e lucro saíram de propósito") + "o que é da venda dela";
  entrou o tamanho real (3 usuários do Comercial; DRE = 3 Superadmins; Financeiro sem usuário) e
  o fato de o BV ser custo mas lançado pela própria vendedora (`agenda_write.py:68-75`, `:1467`).
  Opções A/B/C mantidas, agora mutuamente exclusivas e sem jargão.
- **Q2 (Q4 antiga)** — pergunta fechada em sim/não com o que entra (saiu "FR-036", "SC-008",
  `sync_event_gift_tags`, "dívida 74 do docs/05"); números do espelho (20 pendências, 1 presente
  não entregue); a opção C diz o que acontece nas pendências (some) e na Fila (selo). **Ganhou um
  quinto item, achado nesta revisão**: o formulário de pré-contrato ainda se liga a evento
  cancelado — sozinho (`_attempt_auto_link`, `formularios_ops.py:870-905`, sobre
  `_real_event_candidates`, `:849-859`, sem filtro de cancelado) ou à mão (`link_event`,
  `:518-539`) —, enquanto o caminho da 298 já recusa (`destino_ops.py:273`, `:454`). Risco
  concreto: a cliente cancela e recontrata na mesma data, e o formulário novo vai para o evento
  cancelado e some da fila "sem destino". Fato na seção 2; trabalho condicional na seção 4 (item
  8), 5 e 10. Não virou premissa porque a opção A ("só os três do rascunho") tem de valer para
  tudo o que ficou fora da lista — o dono escolhe o escopo uma vez.
- **Q4 (Q2 antiga)** — saiu "FR-036", "SC-008", "RC-10/SF-11", "agregados"; entrou a frase sobre
  multa/cachê de cancelado em cima da hora (gasto extra à parte, caso de borda do rascunho
  `:459-460`) para o dono não ler "Total faturado" como "tudo o que o talento recebeu".

**Viradas premissa.**

- Q3 antiga → **premissa 19** (acima).
- A lista de `/3d/tags` com o selo (a conferência de código tinha deixado "na conversa da Q4") →
  **premissa 20**: é a D31 ("selo onde o evento aparece") numa lista que o rascunho não citou; não
  há regra a decidir. Seções 2, 4 (item 8), 5 e 10 ajustadas.
- "O que já estava ligado fica como está" (tag, presente, grupo) → **premissa 21**, explícita.

**Viradas pergunta (regra de negócio que estava escrita como decidida).**

- **Premissa 4** (selo do pedido de exclusão para toda a equipe) → é a **2a-Q4**; saiu do desenho
  daqui (ver "Conflitos", acima). Não ganhou número na seção 7 deste plano.
- **"O que acontece com o ensaio já ligado"** — a seção 4 (item 6) e a premissa 13 tratavam só do
  vínculo novo e deixavam o ensaio existente como "fica" implícito → **Q3**.
- **O vínculo do formulário de pré-contrato com evento cancelado** — o plano dava a lista da
  FR-036 como fechada; o código tem um quarto caminho → entrou na **Q2**.

**Conferido e mantido (não é pergunta, não contraria decisão).**

- D31: card nas duas telas; botão desligado por padrão em agenda (Mês, Lista, Dia), lista de
  vendas e tabela da DRE; selo sempre em busca e fichas. O Dia passar a esconder (premissa 5) está
  na resposta do dono ("agenda … ganha o botão, desligado por padrão") e no aceite 8.1.
- D30 e D33: a linha cancelada entra pelo **mês do cancelamento**, com o retido no lugar da venda
  (premissa 9) — é a decisão, não escolha do plano. D32: imposto e BV do card são os informados no
  cancelamento (lidos da 1b), nunca calculados aqui.
- D34: entrega própria, depois da 1b. D35: nenhum caminho de cancelar é criado ou alterado. D36:
  a página não ganha ação — a correção pelo Superadmin é na tela do evento, pela 1b.
- Respostas de 30/09 e a lista do que o dono contrariou: nada aqui toca sync, técnico de som,
  dias adicionais, vídeos, acessórios, checklist ou a D20.
- Página de Cancelamentos aberta ao Financeiro, só leitura: é a linha do item no PLANO e o RBAC do
  rascunho (`:685-686`) — decidido, mesmo sem usuário Financeiro hoje (fato novo na seção 3).
- "Mostrar cancelados" para quem já vê a agenda, inclusive o revendedor EducaManto (premissa 6):
  RBAC do rascunho (`:687-688`); ele já recebe o cancelado hoje no Dia e na busca
  (`agenda_read.py:70-76`) — não abre nada.
- Evento **marcado** não é bloqueado nos seletores (premissa 13): coerente com a D18 (o marcado
  "continua na agenda … e segue contando na venda"). Gasto extra em evento cancelado continua
  permitido: caso de borda do rascunho (`:459-460`).
- Vendedora não lê a página de Cancelamentos (403): RBAC do rascunho; ela chega ao próprio
  cancelado pelo card, pela busca e pela agenda com o botão.
- DRE antiga (Jinja) sem card nem botão (premissa 16): decisão técnica — a tela só abre pelo
  domínio direto do backend e a remoção do Jinja está pausada; os **números** dela são da 1b.
- Seis divergências de contrato com o plano da 1b (seção 9): são técnicas (quem cria o gate, nome
  e lugar das chaves, booleano × `situacao`). Nenhuma é pergunta ao dono; ficam para o specify da
  1b, como o `ENCAVALAMENTO.md` §5.3 já manda.

**Para quem consolidar o `DUVIDAS.md` e o `ENCAVALAMENTO.md`** (não editei: fora do meu papel).

- 1c passa a ter Q1–Q4 com a numeração nova (mapa no topo deste bloco); a "1c-Q3" antiga não
  existe mais e a "1c-Q4" antiga é a Q2.
- `ENCAVALAMENTO.md` §5.3 item 2 (1c × 2a, selo do pedido): **resolvido** — saiu da 1c.
  §5.4, linha "1c-Q3 × 2a-Q3": cai. Linha nova: **1c-Q3 (ensaio de show cancelado) muda a 1b** se
  a resposta for C. §4.7: a 1c deixa de desenhar o selo do pedido.
- A Q2 = B ou C toca `app/formularios/formularios_ops.py`, que os planos 1d, 4a e 6a citam (8, 5
  e 15 menções); não conferi se algum deles o **altera** — o §4.9 só lista `pre_evento_ops.py`.
  Conferir no specify.

**Fechamento.** Seção 7: **4 perguntas** (eram 4: uma removida, uma acrescentada, três
reescritas, uma delas com item novo). Seção 8: 21 premissas (eram 18: a 4 invertida; 19, 20 e 21
novas). Sem conferir: tudo o que depende de produção (usuários por papel, cancelados reais) — o
espelho é de 30/09.

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283`. Pergunta única: o que falta para este plano virar
spec sem surpresa na esteira. Nada do que existia foi reescrito; cada acréscimo está no lugar,
marcado *[crítica de completude, 02/10]*, e listado aqui assim que gravado. Bloco gravado por
partes — se cortado, vale o que está abaixo. Nenhuma "Resposta do dono" estava preenchida.

**Lacunas preenchidas (na ordem em que foram gravadas)**

1. **Seção 2 — "O que o plano não citava"** (bloco novo, sete fatos reabertos no código): o dia
   cancelado de um grupo sem situação na tela do principal e contado no rótulo "(N eventos)"; o
   aviso de conflito de agenda que acusa evento cancelado (`_talent_time_conflict`); a tela do
   cancelado que segue aceitando escalar, convidar, link de avaliação e pedido de figurino; quatro
   listas que mostram o evento pelo título sem situação; o cache que não é invalidado depois de
   cancelar; o Jinja "Agendar ensaio" que não passa pelo núcleo; o guard do revendedor que libera
   `/api/events/*`.
2. **Seção 3 — cinco consultas novas** (rodadas em 02/10 pelo `sql_ro.py`): 34 eventos futuros com
   elenco, 108 escalações e 24 convites pendentes; 23 pedidos de figurino, 8 ligados a evento, 4
   abertos, 3 de evento futuro; 73 links de avaliação e 26 avaliações de cliente; 1.576
   formulários, 220 ligados a evento; 7 grupos, 22 satélites, 2 futuros.
3. **Seção 4, Backend, item 9** — as classes de cenário que o desenho não fechava: erro
   (`devolucao` inválido → 400; cancelado sem congelamento não derruba a lista), devoluções em
   estados diferentes no mesmo evento, universo do card e das linhas (retido 0 é linha), grupo,
   conflito de agenda, concorrência (sem trava, aceito), evento no passado, evento que veio do
   Google, o gêmeo Jinja de "Agendar ensaio" (Q2) e o trabalho condicional da Q5.
4. **Seção 4, Frontend, item 9** — `incluirCancelados` na chave de `useDashboardComercial` e
   `useFinanceiroDashboard` (sem isso o botão não refaz a consulta); estados vazios da lista de
   vendas, da DRE e da página filtrada; erro com a mensagem do servidor; invalidação de cache
   depois de cancelar; selo na lista de dias do grupo; largura da tabela de 11 colunas.
5. **Seção 4, Portal ou público, Contratos e Docs** — o que fica como está no portal e a página
   pública de avaliação (Q5, Princípio X); três linhas que faltavam no quadro de contratos (o
   `situacao` dos satélites, o 400 do `devolucao`, o 403 do revendedor) e os códigos da Q5;
   `docs/00` §4 (RBAC do Financeiro), e o que entra em `docs/02`, `docs/04` e `docs/05`.
6. **Seção 5** — os arquivos dos acréscimos (backend, frontend interno, o app público só se a Q5
   pedir, e `docs/00`).
7. **Seção 6** — molde e semente do verify (disjuntor de rede, talento e cliente descartáveis,
   `limpar()` cobrindo as tabelas da 1b); o "marcado e cancelado" só por `UPDATE` (a 1b tira a
   marca ao cancelar); oito cenários por classe (vazio, erro, retido zero, grupo, conflito de
   agenda, passado, concorrência, devoluções em dois estados); seis "deve falhar" de RBAC que
   faltavam (anônimo, revendedor, Comercial na DRE, Casting na ficha, vendedora alheia, resumo sem
   dinheiro); cenários da Q5; regressão do `verify_303.py` e do verify da 1b; telas a mais.
8. **Seção 7 — Q5 (nova, decisão de negócio)**: o evento cancelado continua aceitando escalar e
   convidar artista (e-mail real para um evento que ele não vê no portal), link de avaliação da
   cliente (a página pública aceita a nota) e pedido de figurino? Conferido no código
   (`agenda_write.py` sem nenhuma checagem de cancelado; `casting_ops.py:494-593`;
   `feedback_write.py:45, :64`; `producao_ops.py:595-601`) e contado no espelho. Recomendado B.
   Não reabre decisão: o que o dono reservou ao Superadmin depois do cancelamento fica de fora, e
   a Q2 (ensaio, presente, formulário) não foi tocada.
9. **Seção 8 — premissas 22 a 26**: grupo (selo no dia cancelado, rótulo só com os vivos, satélite
   segue a 1b); aviso de conflito de agenda sem cancelado; quais outras listas ganham o selo e
   quais viram dívida (com o cuidado do "Cancelado" que já é estado do pedido de figurino);
   nenhuma escrita externa, tabela ou variável nova; concorrência sem trava.
10. **Seção 9** — o que os acréscimos encavalam: a 1b (reescreve `useCancelarEvento`; mesma
    `ComercialSection.tsx`; a premissa 22 depende da 1b-Q1; Q5 = B tira a escala editável do
    cancelado), 1d e 6a (vizinhas de linha em `formularios_admin_read.py`), 2b/3b/4b
    (`casting_ops.py`, sem conflito previsto), 3b (todo multi-dia vira grupo), e o aviso de que a
    1c passa a ter Q1–Q5 para quem consolidar `DUVIDAS.md` e `ENCAVALAMENTO.md`.
11. **Seção 10 — tamanho e deploy**: a estimativa de ~40 tarefas não bate com o desenho;
    recontagem por fase dá ~65 antes das respostas e até ~78 com Q2, Q3 e Q5 = B (continua M, no
    teto; o que sai primeiro se faltar folga). Deploy cruzado: a janela bundle novo × backend
    velho, a remoção da chave legada `devolucao` contra bundle em cache, e a página pública (Q5).
    Recontagem pré-deploy a mais: usuários FINANCEIRO e satélites cancelados em produção.

**Lista de verificação — o que foi olhado e não pediu acréscimo**

- **Migration**: nenhuma, e continua nenhuma com todos os acréscimos (só campos de payload e
  filtros). **Caminho de exclusão**: nenhuma tabela nova (premissa 25).
- **Pagamento programado/recorrente**: `special_expenses` não tem data programada nem
  recorrência; a devolução é um gasto comum com `payment_status` — os filtros da página já cobrem
  os três estados. Gastos Recorrentes não se ligam a evento.
- **Evento marcado (303)**: precedência, faixa e "marcado não é bloqueado" já estavam; faltava só
  dizer que "marcado e cancelado" deixa de nascer pelo endpoint depois da 1b (seção 6).
- **Talento no portal**: nada muda; o cancelado já sai da agenda, dos convites, do histórico, da
  avaliação e do lembrete diário. **Mobile**: nenhuma superfície pública, salvo a página de
  avaliação se Q5 = B.
- **Gêmeos Jinja**: `/vendas/`, o Dia, o vínculo de ensaio e o agrupamento já estavam; faltava o
  "Agendar ensaio" Jinja (Q2) e o `_talent_time_conflict`, que serve às duas portas. As views
  Jinja de dinheiro de `app/financeiro/routes.py` (painel, Planilha, Comissões) são da 1b.

**Não conferido**: o que a 1b ainda não escreveu (`cancelados_do_periodo`, `resumo`, tabelas de
congelamento, o novo `useCancelarEvento`) — os acréscimos que dependem dela dizem "conferir no
plan"; produção (papéis, cancelados reais); e nenhuma tela foi aberta.

**Fechamento.** Onze acréscimos, todos no lugar e marcados; uma pergunta nova (Q5 — a seção 7 tem
agora 5); cinco premissas novas (22 a 26 — a seção 8 tem agora 26); nenhuma decisão do dono
reaberta e nenhuma pergunta existente alterada.

### Respostas do dono aplicadas — 06/10/2026

Base `main` em `f6ad283`. Respostas lidas na linha "Resposta do dono" da seção 7 de cada plano e no
bloco "Respostas de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:113-131`). As linhas
"Resposta do dono" e "Leitura" não foram tocadas; cada mudança foi gravada no lugar, marcada
*[06/10]*. Bloco gravado por partes — se cortado, vale o que está abaixo.

**1c-Q3 = C — o ensaio do show cancelado é cancelado junto, com aviso (trabalho da 1b)**

- **Saiu o desenho da opção B** (o que o dono não escolheu): a situação do show copiada no resumo
  do ensaio e em `ensaio_pai`, e o aviso "Show cancelado" na agenda e no painel do ensaio — seção
  4 (Backend, item 8: o bullet "Q3 = B" foi trocado), seção 5 (o `agenda_read.py` "só se Q3 = B"),
  seção 6 (o cenário "Q3 = B") e seção 10 (o "+2 se B"). Varridos também os restos de redação: o
  cabeçalho, a seção 2 ("é a Q3"), a seção 3 (os 16 shows), a concorrência (item 9 da seção 4) e
  as premissas 21 e 26 ("a Q3 já trata", "é a Q3") — todos reescritos. A opção B só sobrevive na
  própria pergunta (opções intocadas) e na revisão de negócio de 02/10 (registro, não requisito).
- **O que sobra para a 1c** (premissa 27, nova): o ensaio cancelado é um cancelado comum — fora da
  agenda por padrão e de volta com "Mostrar cancelados", com o selo na busca, na lista de ensaios
  da tela do show (sem o ✕) e como linha na página de Cancelamentos (dinheiro "—"); fora de
  "agendado" na Home da equipe de Ensaio; nunca no card, na lista de vendas nem na DRE. Seção 4
  (Backend item 8, contratos, Frontend item 10, portal, docs, "O que NÃO fazer"), seções 5 e 6.
- **Dependência registrada na seção 9**: a 1c conta que a 1b cancele os ensaios-filhos no mesmo
  ato gravando `cancelled_at` (sem apagar), tire-os do Google, avise quem marcou e o elenco,
  exclua ENSAIO de `cancelados_do_periodo` e invalide o detalhe dos ensaios no cache.
- **Fatos reabertos no código para esta resposta** (seção 2, bullet de 06/10): `ensaios[]` do
  detalhe do show sem situação (`agenda_read.py:789-798`); a lista do show com "Abrir" e o ✕ que
  **apaga** o ensaio (`EnsaioSection.tsx:362-403`, `:389`, `:393-400` → `agenda_write.py:2052-2071`
  → `delete_ensaio`, `event_ops.py:1698-1718`); a Home do Ensaio por `e.ensaios` sem filtro
  (`dashboard_service.py:163-164`; órfãos já filtram, `:172`; o show cancelado já sai, `:157`);
  `listar_cancelamentos` sem filtro de tipo (`cancel_ops.py:355-358`); o portal já ignora ensaio
  cancelado (`portal_ops.py:223`); o `POST …/cancelar` aceita ENSAIO (`agenda_write.py:551`, sem
  checagem de tipo); `create_ensaio` não grava autor nem log (`event_ops.py:1625-1661`); o único
  "Evento criado" é o do sync, autor "Sistema" (`routes.py:2244-2251`); ENSAIO fora de
  `list_closed_sales` (`vendas_ops.py:168`) e da DRE (`financeiro_read.py:230`).
- **Números novos** (`sql_ro.py`, espelho de 30/09): zero `event_roles` em evento ENSAIO; 67
  ensaios ligados a show, todos com `google_event_id`, 16 futuros (um por show); 66 dos 67 sem log
  de criação — quem os marcou não está no sistema.
- **Premissa e não pergunta — apagar × cancelar o ensaio**: hoje "Cancelar ensaio" na tela é
  apagar, e a troca de tipo da 239 também apaga. Li "o ensaio também é cancelado" como cancelado
  igual ao show (guardado, com `cancelled_at`), porque é o que a palavra significa para o show
  desde a 224 e o código já espera ensaio cancelado (portal, órfãos). Quem implementa é a 1b; se o
  specify dela ler "apagar", a premissa 27 diz o que sai daqui. Não abri pergunta: não muda regra,
  dinheiro nem quem vê — muda só se o ensaio sai riscado ou some.

**Outras respostas de 06/10 que alcançam este plano**

- **1b-Q2** (BV e comissão do cancelado proporcionais ao retido, na data original; troca o "BV
  negociado" de 30/09): seção 1 ganhou o bloco "Respostas de 06/10/2026"; o exemplo do verify
  (seção 6: comissão 18, BV 40) foi conferido — é a mesma proporção (90 e 200 × 400/2.000). A 1c
  só lê esses números; nada no desenho muda. A "data original" é de Planilha e Comissões, da 1b:
  card e linhas canceladas seguem o **mês do cancelamento** (D30/D33).
- **1b-Q1 = C** (cancela a venda inteira pelo principal ou só alguns dias, sem desagrupar): a seção
  4, item 6 dizia "o cancelamento do líder exige desagrupar antes" como regra — virou fato de hoje
  (`cancel_ops.py:289-292`) com a nota do que muda; a premissa 22 foi conferida contra a resposta
  e continua valendo (o dinheiro mora no principal); item 9 e seção 9 anotados.
- **3a-Q1, Q2, Q3, Q5 e o PIX obrigatório do BV**: nada a mudar aqui — o BV da 1c é só lido da 1b e
  a Planilha não é desta entrega.
- **1b-Q3 e 1b-Q4**: nenhum texto daqui as contradiz. **Para quem consolidar**: a 1b-Q4 ("cancelado
  em cima da hora pode ter cachês a pagar como multa") toca a frase da **Q4 daqui** ("a multa ou o
  cachê … continuam sendo gasto extra à parte, fora desses números") se a 1b pagar essa multa como
  cachê na escalação e não como gasto extra. Não mexi: a Q4 segue aberta e a forma da multa é da
  1b; reler a frase quando o plano da 1b fixar o caminho.

**Perguntas da seção 7**

- **Q2 — reescrita só no "Por que importa"** (uma frase, marcada *[06/10]*): com a Q3 = C, a opção A
  deixaria agendar um ensaio novo num show já cancelado, que o cancelamento não alcança mais. A
  base da pergunta mudou (antes era dívida; agora contradiz uma resposta dada); opções e
  recomendação intactas.
- **Q1, Q4 e Q5**: sem mudança — a Q3 respondida não mexe na base delas.
- **Nenhuma pergunta nova.**

**Para quem consolidar fora deste arquivo** (não editados — fora do papel): o plano da 1b ainda diz
que o ensaio do show cancelado "é da 1c" e que o elenco não recebe aviso do sistema ao cancelar;
com a 1c-Q3 = C os dois mudam, e a 1b precisa decidir de onde vem "quem marcou o ensaio".
`DUVIDAS.md`/`ENCAVALAMENTO.md`: 1c-Q3 respondida; a linha "1c-Q3 muda a 1b" vira dependência
firme.

**Fechamento.** Seção 7: 5 perguntas — 1 respondida (Q3), 4 abertas, 1 reescrita (Q2, uma frase),
nenhuma nova. Seção 8: 27 premissas (27 nova; 21, 22, 25 e 26 anotadas). Tamanho: continua **M**,
~69 tarefas com a Q3 e até ~80 com Q2 e Q5 = B (era ~65 / ~78).

### Conferência das respostas de 06/10/2026

Revisor adversarial, base `main` em `f6ad283`, depois do bloco acima. Método: para cada resposta
que alcança este plano, as palavras do dono (linha "Resposta do dono" da seção 7 de cada plano e
o bloco de 06/10 do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`) contra cada trecho do plano que trata do
assunto, lido por inteiro (não por grep de linha); o plano da 1b lido no estado de hoje (ele
também foi revisto em 06/10); código reaberto em `f6ad283` onde o texto novo cita linha. Onde
este bloco e o "Respostas do dono aplicadas" acima divergem, vale este. Gravado por partes.

**Infidelidade corrigida — 1c-Q3: o ensaio "cancelado" foi lido como guardado e riscado**

- O bloco acima leu "o ensaio também é cancelado" como `cancelled_at` gravado no ensaio, sem
  apagá-lo (premissa 27 antiga), e desenhou o ensaio cancelado como um cancelado comum: riscado e
  com o selo na lista do show, linha com "—" na página de Cancelamentos, de volta na agenda com
  "Mostrar cancelados". Isso vai além do que o dono escolheu: (1) a opção C diz "sai da agenda e
  do Google Agenda no mesmo ato"; (2) o "Por que importa" da própria Q3 dizia que a C repetiria a
  239, que **apaga** os ensaios; (3) no sistema "Cancelar ensaio" é apagar — os dois botões
  (`EnsaioSection.tsx:228`, `:389`) chamam o `DELETE`, e `delete_ensaio` se descreve como "Cancela
  um ensaio (Google + banco)" (`event_ops.py:1699`); (4) o plano da 1b, que implementa, desenhou
  exatamente isso (o ensaio sai do banco e do Google no ato) e passou a recusar cancelar ENSAIO
  sozinho (409 `ensaio`). Os dois planos se contradiziam; a 1c contava com um `cancelled_at` que a
  1b não grava. O bloco acima também dizia que guardar × apagar "não muda quem vê" — muda: o
  ensaio guardado reapareceria em três telas.
- Corrigido no lugar (marcado "corrigido na conferência de 06/10"): cabeçalho; seção 1 (bloco de
  06/10); seção 2 (fim da Q3 e um parágrafo novo no bullet "Onde um ensaio cancelado apareceria
  hoje", com o vocabulário do sistema e o desenho da 1b); seção 4 — Backend item 8 (bullet da Q3
  reescrito: sobra só o ensaio cancelado **sozinho antes da 1b**, legado, zero no espelho, com
  dois filtros de uma linha em `ensaios[]` do show e na Home da equipe de Ensaio), item 9
  (universo do card; concorrência), contratos, Frontend item 10 (nenhuma tela nova; sai
  `EnsaioDoEvento.situacao?`), Portal, Docs, "O que NÃO fazer" (entra "desenhar o ensaio do show
  cancelado guardado e riscado"); seção 5 (backend e frontend); seção 6 (cenário da Q3 vira
  regressão — o ensaio do show cancelado não volta em lugar nenhum — mais o legado por `UPDATE`
  direto, porque com a 1b o `POST …/cancelar` recusa ENSAIO; tela aberta); "Consequência no
  plano" da Q3; premissas 26 e 27 (a 27 reescrita, com o que volta se o specify da 1b decidir
  guardar o ensaio); seção 9 (dependência da 1b reescrita; nota da 4c); seção 10 (Q3 = C soma
  ~1, não ~4: **~66 tarefas, até ~77**; recontagem de ensaios cancelados = legado da 224).
- Continua premissa, não pergunta: a opção escolhida já diz o que acontece com o ensaio ("sai da
  agenda e do Google"); quem é "a pessoa que marcou" e por onde vai o aviso são da 1b (premissa
  dela + Q11).

**Restos contraditórios corrigidos**

- Seção 1, "Respostas do dono que também não se reabrem (30/09)": dizia "BV e imposto do
  cancelado 'depende da negociação'" sem ressalva — a 1b-Q2 trocou o BV negociado pelo BV
  proporcional ao retido. Anotado: vale só para o imposto.
- Desagrupar (1b-Q1 = C): seção 4 item 6, premissa 13 e "O que NÃO fazer" diziam "desagrupar
  satélite cancelado continua livre", com o motivo do fluxo da 224 (desagrupar antes de cancelar o
  líder). Com a C esse fluxo acaba, e a 1b passa a **recusar** desagrupar dia cancelado (409; o
  dia cancelado fica no grupo com a devolução dele — 1b, seção 4 e cenário 40). Alinhado: a 1c não
  toca em desagrupar.
- Seção 6, semente do verify (1b-Q4): o talento escalado no evento descartável tem de ter cachê
  **não pago** — com cachê pago a 1b recusa cancelar (409 `cache_pago`).
- Seção 9: a abertura da seção 7 da 1b já não diz "é da 1c" (corrigida lá); o resto está nas
  premissas dela ("o elenco não recebe aviso … o ensaio … é pergunta da 1c"). E um número para
  quem consolidar: os "43 com 'Evento criado' do sync" da 1b são de todos os ENSAIO (42 órfãos +
  1 ligado); dos 67 ligados a show, só 1 tem log de criação (recontado pelo `sql_ro.py`).

**Perguntas**

- **Q4 ajustada** (só "Por que importa" e o motivo do "Recomendado"; opções intactas): a frase
  "a multa … continuam sendo gasto extra à parte (como hoje)" ignorava a regra nova da 1b-Q4
  ("um evento cancelado em cima da hora pode ter cachês a serem pagos em formato de multa"). Agora
  diz que essa multa nasce na 1b como Gasto Extra por artista (desenho recomendado lá; quem recebe
  e quanto são perguntas dela), que por isso não entra no "Total faturado" em nenhuma opção, e que
  a pergunta volta a ser lida se a 1b mudar a forma; o motivo do "Recomendado" ganhou que a multa
  vai à Planilha como gasto extra, não como cachê da escalação.
- **Q2**: a frase de 06/10 fica — o dono falou do ensaio **já marcado**; agendar ensaio **novo**
  num show cancelado não está nas palavras dele e continua sendo a Q2.
- Nenhuma pergunta nova; nenhuma removida. Linhas "Resposta do dono" e "Leitura" conferidas: a da
  Q3 igual à resposta de 06/10; Q1, Q2, Q4 e Q5 com "_(em branco)_" — nenhuma resposta inventada.

**Conferido sem nada a corrigir**: 1b-Q2 (BV e comissão proporcionais ao retido; "data original"
é a da Planilha e do repasse EducaManto, como diz a Leitura — o card e as linhas seguem o mês do
cancelamento, D30/D33; o exemplo do verify, comissão 18 e BV 40 sobre 90 e 200, é a mesma
proporção, e o BV de 200 sobre 2.000 vale como BV em R$ — se a 1b fixar BV em %, sobre o preço
antes do BV, 3a-Q5, vale o exemplo dela); 1b-Q3 (nada aqui toca comissão paga); 3a-Q1, Q2, Q3, Q5
e o PIX obrigatório do BV (o BV da 1c só é lido da 1b; Planilha não é desta entrega); 1d-Q1
(formulário — nada aqui).

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`. Respostas lidas na linha "Resposta do dono" da seção 7 (Q1 = B, Q2 = B,
Q4 = A e o histórico também, Q5 = B) e no bloco "Segunda rodada de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`). As linhas "Resposta do dono" e "Leitura" não foram
tocadas; cada mudança no texto está marcada *[06/10, segunda rodada]*. Bloco gravado por partes —
se cortado, vale o que está abaixo e o que estiver marcado no texto.

**Feito (parte 1): cabeçalho, seções 1 a 4.**

- **Cabeçalho**: resumo reescrito para "o cancelado não aparece; vê-se numa parte específica";
  Nível 1 mantido (mais domínios: formulários, figurino, 3D, casting); tamanho novo; respostas da
  segunda rodada e a Q6 aberta.
- **Seção 1**: nota na resposta de 29/09 (vira registro, não requisito) e na D31; bloco "Segunda
  rodada de 06/10/2026" com as quatro respostas.
- **Seção 2**: bloco novo reaberto em `f6ad283` — as duas consultas que servem todas as listas de
  escolha (`search_events` e `search_events_by_date`, esta atrás de três telas); o select de Gastos
  Extras que guarda o vínculo pelo id; `apply_event_link` como núcleo único do vínculo de
  formulário, com dois caminhos que a Q2 não citava (painel "Pré-contrato" e edição em bloco —
  achado do plano da 4a); a terceira cópia do aviso de conflito (`event_detail` Jinja); onde o
  cancelado já não aparece; a caixa vermelha como sinal da tela; DRE e Planilha contando gasto
  pela data; o caminho do link antigo de avaliação; o `codigo: "cancelado"` da 303. Nota nos
  "textos que mentem": três passam a ser verdade, `docs/02:339` continua.
- **Seção 3**: o risco do "+N" só vale com a Q6 = C; as fichas não ganham `situacao`.
- **Seção 4**: princípio novo em quatro frases; **tabela "O cancelado tela por tela"** (22 linhas,
  da agenda à tela do próprio cancelado, com quem faz); **"O dinheiro fica certo sem listar o
  evento"** (o retido entra pela função da 1b, não pela soma das linhas; nenhuma das duas tabelas
  tem linha de total); Backend 1 a 9 reescritos (Dia e busca sempre sem cancelado; card do
  Dashboard Comercial com Q1 = B; card da DRE lendo `paineis.cancelamentos`; ficha do talento com
  uma linha; ficha da cliente sem o cancelado e com `cancelamentos`; seletor por data sem
  cancelado e sem recusa; seletores escondem em vez de bloquear; recusa de grupo é da 1b; Dia
  Jinja e disponibilidade Jinja firmados; Q2 = B com a recusa em `apply_event_link`; Q5 = B
  firme); contratos refeitos (sem `incluir_cancelados` na Q6 = A; linhas da Q2); Frontend 1 a 11
  (selo só nas listas de coisas ligadas; agenda sem mudança de tela; card com lista e link;
  busca na página; sublinha da cliente; select de Gastos com o vínculo atual; recusas na tela do
  cancelado; caixa vermelha; "Dias deste orçamento" da 3b; filas do 3D); Portal (nada) e público
  (avaliação com 410); Docs e "O que NÃO fazer" (o "esconder dos seletores" foi invertido).
**Feito (parte 2): seções 5 a 8.**

- **Seção 5** reescrita pelo desenho da Q6 = A (o que só B ou C trazem no fim de cada bloco): sai a
  agenda inteira do frontend; entram `search_events`, `search_events_by_date`, `apply_event_link`,
  as filas do 3D, as cópias Jinja e o app público.
- **Seção 6**: cenário 37 (agenda e busca sem o cancelado, `incluir_cancelados` ignorado, os
  quatro eventos pelo detalhe e pela página), cenário 40 (dinheiro sem a linha e "uma fonte só":
  `cancelamentos.retido == kpis.retido_cancelamentos` e `paineis.cancelamentos.retido ==
  dre.realizado.retido_cancelamentos`; fichas; seletores), Jinja do Dia e conflito; Q2 e Q5 como
  "deve falhar" firmes, com controle no evento com pedido pendente; premissa 32 (a tela abre por
  link); RBAC sem o parâmetro; regressão (busca e Dia por mutação; o `verify_145` escolhe o evento
  de referência sem olhar cancelamento); classes de cenário revistas; tela aberta reescrita; toda
  prova de "não aparece" com controle vivo na mesma consulta.
- **Seção 7**: "Consequência no plano" sob Q1, Q2, Q4 e Q5; **Q6 nova** (o botão — recomendada A,
  com o custo de cada opção para quem confere dinheiro); **Q7 nova** (a tela do cancelado só para
  consulta? — recomendada A; pedido do coordenador pelos planos 4a, 4b, 4c e 2b, que tratam a tela
  do cancelado cada um de um jeito e seguem o que a 1c decidir; as palavras do dono listam ações,
  não decidem o resto da tela). Backend, item 10, e a tabela tela por tela ganharam a Q7.
- **Seção 8**: premissas 5 a 10, 13 a 18, 20 a 25 e 27 revistas (botão, revendedor, riscado e
  ordenação ficam condicionais à Q6; seletores escondem; ficha da cliente com sublinha; Jinja;
  verify); **28 a 32 novas** — onde o cancelado ainda aparece e por quê (página, card, tela dele,
  coisa viva ligada a ele); lista de escolha não oferece, servidor recusa só o listado (gasto não);
  busca na página; um código `cancelado` e **só `cancelled_at`** (o pedido pendente não esconde nem
  recusa nada — ponto do plano da 2a); **quem abre a tela do cancelado: quem abre evento hoje**,
  por link, sem gate novo (ponto do plano da 2a — premissa, não pergunta, porque não muda quem vê).

- **Pedido do plano 3b, registrado**: a lista "Dias deste orçamento" (aba Comercial do principal e
  Novo evento, da 3b) segue a Q4 — o dia cancelado sai dela inteiro, sem linha nem link, e ela
  nunca ganha "Mostrar cancelados", em nenhuma resposta da Q6; quem a filtra é a 3b. Entrou na
  tabela tela por tela e no Frontend, item 9 (Grupo), ao lado do painel "Grupo comercial", que
  continua mostrando o dia cancelado marcado por carregar a devolução do dia.
- **Pedidos do plano 2a, registrados**: (1) quem abre a tela do evento cancelado — premissa 32:
  quem abre evento hoje, por link (o detalhe, `app/api/agenda.py:137-145`, não tem gate de
  cancelamento, e o comentário `agenda_read.py:726-727` diz que o cancelado "continua abrível pelo
  link direto"); o aviso "seu pedido foi aprovado, o evento foi cancelado" da 2a leva link para
  ela; o Comercial não abre a página de Cancelamentos. Não virou pergunta: não muda quem vê nada
  (é assim desde a 224). (2) Toda recusa e todo filtro da 1c olham **só** `cancelled_at`; o evento
  com pedido pendente continua normal em tudo — premissa 31, Backend item 9 e cenários de controle
  na seção 6 (Q2 e Q5).
- **Pedido dos planos 4a, 4b, 4c e 2b, registrado**: a tela do cancelado tinha quatro tratamentos
  (a 4b congela; a 4a, a 4c e a 2b aceitam escrever; "Imprimir fichas", `app/figurino/routes.py:36-63`,
  imprime o cancelado). As palavras do dono listam ações (Q2, Q5) e dizem "ver o que houve" (Q4),
  mas não decidem o resto da tela — abri a **Q7** (separada da Q6, para não misturar "onde se vê
  o cancelado" com "o que se faz nele"), recomendada **A**: só consulta, fora as correções de
  dinheiro do Superadmin (D36) e o desfazer (tirar da escala, desligar formulário, soltar tag ou
  presente). Backend, item 10 (trava única no núcleo e permissões da tela pelo evento, condicional
  à Q7), linha nova na tabela tela por tela, seção 9 (o que cada plano faz em cada resposta),
  seção 10 (+~6 tarefas com A).

**Feito (parte 3): seções 9 e 10.**

- **Seção 9**: bloco novo "O que os outros itens precisam saber da regra nova" — **1b** (o total
  certo sem a linha depende dela; sem botão nem selo nas fichas; `get_client_detail` dividida; o
  ramo do selo e a frase final da caixa; nota a emitir e Planilha como listas legítimas; travas
  dela viram casos da Q7 = A; `/vendas/` Jinja e recusa de agrupar ficam com ela), **2a** (só
  `cancelled_at`; aviso com link; sem estado intermediário na agenda; mesmas linhas da página;
  mesmo código), **4a** (Q7; listas já sem cancelado; `apply_event_link`), **4b** (o desenho dela é
  a Q7 = A; mesmo código), **4c** (resposta parcial à premissa 10 dela; Q7 decide ficha e "Imprimir
  fichas"; `EnsaioSection` menor), **2b** (Q7), **5a** (`AssociarDialog` sai; ficam `update_tag` e
  `serialize_tag`; `impressoes3d_ops` só lido por ela), **3b** ("Dias deste orçamento"). Anotadas
  as divergências 3, 4 e 6 com a 1b (a 6 mudou de peso: recomendo que a 1b leve o ramo `cancelado`
  do selo), os parágrafos da 2b, 3b, 4a/4b/4c, 5a, 6a (a lista da ficha da cliente perde o
  cancelado em vez de ganhar `situacao`) e 6b, o `DUVIDAS.md`/`ENCAVALAMENTO.md` (Q6 e Q7 novas)
  e os riscos transversais.
- **Seção 10**: Nível 1 mantido, com mais domínios; esteira (Q6 e Q7 antes do specify; FR-035 e
  FR-036 do rascunho reescritas, não copiadas); **tamanho recontado sobre o desenho novo**: ~60
  com Q6 = A e Q7 = B, **~66 com as duas recomendadas**, Q6 = B soma ~8, C ~15, teto ~81 — continua
  M (era ~77 com Q2 e Q5 = B no desenho antigo); a estimativa antiga fica como registro; deploy e
  deploy cruzado sem o botão.

**Conferido no código nesta rodada** (`f6ad283`, só leitura): `search_events`
(`event_ops.py:1500-1558`, dois chamadores) e `useAgendaSearch` (três); `search_events_by_date`
(`gastos_ops.py:136-150`) e `useGastosEventos` (três telas); os dois selects de Gastos Extras
(`GastosExtrasPage.tsx:88-113`, `:159-160`, `:244-275`); `apply_event_link` e os caminhos dela
(`formularios_ops.py:465-558`, `event_ops.py:1173-1206`, `agenda_write.py:1194-1226`,
`formularios_admin_write.py:218-235`); as rotas de agendar ensaio e de presente
(`agenda_write.py:1978`, `impressoes3d_write.py:126`); `hist_q` e os quatro números do talento
(`talent_ops.py:225-235`, `:286-316`); `get_client_detail` e o `form_history`
(`client_ops.py:132-159`, `clientes_read.py:81-101`); a terceira cópia do conflito
(`routes.py:1675-1683`); a Home já filtrada (`dashboard_service.py:37`, `:157`, `:172`, `:192`;
`cobranca_ops.py:420`; `invite_reminders.py:91`), `quote_ops.py:656`, `orcamento_read.py:229`; a
caixa do cancelado e onde o `SeloSituacao` está montado; DRE e Planilha contando gasto pela data
(`financeiro_read.py:244-247`, `:692-698`); nenhuma linha de total na tabela da DRE nem na lista
de vendas; o caminho do link antigo de avaliação (`app/feedback/routes.py:20-31`,
`feedback_write.py:45`, `:64`, `AvaliarPage.tsx`); `CODIGO_CANCELADO` (`sumico_ops.py:641`); o
detalhe sem gate de cancelamento (`agenda.py:137-145`); as permissões da tela
(`agenda_read.py:169-205`); `verify_145_agenda_read.py:67-71`, `:107-108` (em disco,
`scripts/db/` não versionado). No plano da 1b: `:555-559`, `:703-728`, `:900-909`, `:974-981`,
`:1914-1917`; da 3b: `:720-726`, `:786-816`, `:1862-1871`; da 4a: `:200-216`.

**Não conferido**: produção (cancelados, papéis); o que a 1b ainda não escreveu
(`cancelados_do_periodo`, `paineis.cancelamentos`, `event_cancelled?`); os planos da 2b e da 4b
por dentro (os pontos deles vieram do coordenador); nenhuma tela aberta.

**Fechamento.** Seção 7: 7 perguntas — Q1 a Q5 respondidas, **Q6 e Q7 novas e abertas**. Seção
8: 32 premissas (28 a 32 novas; 1 a 3, 5 a 10, 13 a 18, 20 a 25 e 27 revistas). Tamanho: **M,
~66 tarefas com as recomendadas** (era ~77). Nenhuma linha "Resposta do dono" ou "Leitura"
tocada; nenhuma pergunta respondida editada (só as linhas "Consequência no plano" acrescentadas).

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial, base `main` em `f6ad283`, depois do bloco acima. Método: para cada resposta
das duas rodadas que alcança este plano, as palavras do dono (linha "Resposta do dono" da seção 7,
o bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md:133-153` e o
`DUVIDAS.md`) contra cada trecho do plano que trata do assunto, lido por inteiro, não por grep de
linha; o plano da 1b lido onde ele devolve decisões à 1c (`1b:2226-2268`, `:1397`, `:3327-3328`);
código reaberto em `f6ad283` onde o texto novo cita linha. Onde este bloco e o "Respostas do dono
aplicadas — segunda rodada" divergem, vale este. Cada correção está marcada no texto
"conferência da segunda rodada".

**Infidelidade corrigida — o dia cancelado continuava aparecendo no painel "Grupo comercial"**

- O bloco acima manteve o dia cancelado de uma venda de vários dias **listado e marcado** no
  painel "Grupo comercial" da aba Comercial do principal vivo, com o motivo "ele carrega a
  devolução do dia — coisa ligada a uma venda viva" (premissas 22 e 28 (d), tabela tela por tela,
  Backend 9, contratos, Frontend 1 e 9, Docs, seções 5, 6 e 9). Não bate com as palavras do dono:
  "ver esses eventos cancelados deve ser uma função apenas de uma parte específica do sistema" e
  "não deve ser algo que fica poluindo o calendário e outras coisas" (Q4), "um evento cancelado
  não deve ficar aparecendo no sistema" (Q2). No painel o item da lista **é** o dia cancelado — o
  próprio cancelado como item de lista, que a regra (1) da seção 4 do próprio plano proíbe —, não
  o nome do evento de uma coisa viva, que é o caso (d). Não era condicional da Q6 (o botão) nem
  da Q7 (o que se edita na tela do cancelado). A 1b tinha devolvido a escolha à 1c ("se ele
  aparece com selo ou some do painel é da 1c, pela 1c-Q4", `1b:2246-2250`) dizendo que só precisa
  do dia no grupo, **no banco**, não na tela; e a lista "Dias deste orçamento" da 3b, na mesma
  aba, já o tira. Não abri pergunta: a regra geral do dono responde.
- Corrigido: no principal **vivo**, `_group_block` (`agenda_read.py:617-623`) deixa de pôr o dia
  cancelado em `satellites[]` (shape inalterado, nenhum campo novo; nada na tela —
  `ComercialSection.tsx:1052` e `lib/agenda.ts:353` saem da lista de arquivos); o dia continua no
  grupo, no banco, como a 1b precisa, e vê-se na página de Cancelamentos (com o "dia cortado da
  venda de DD/MM" da 1b) e na tela dele; no principal **cancelado** (a venda inteira caiu) o
  painel é parte da tela do próprio cancelado e fica como está. Vale para o antigo 1º dia da
  1b-Q5 = B. Lugares: resumo do topo, tabela tela por tela (linha própria do painel; "dia do
  grupo" saiu das "coisas já ligadas"), Backend 9, contratos, Frontend 1, 5 e 9, Docs (invariante
  do `docs/04` e `docs/02`), seção 5 (`agenda_read.py` entra na lista atual; `ComercialSection`
  sai), seção 6 (cenário *Grupo* com controle vivo e prova por mutação; tela aberta), premissas
  21, 22 e 28, seção 9 (1b, 2a — o N do diálogo dela passa a contar só os vivos —, 3b,
  divergência 6, "Arquivos que as duas tocam"), seção 10.

**Infidelidade corrigida — a ficha de figurino do portal ainda mostrava o cancelado ao talento**

- A seção 4 (Portal ou público) dizia "Portal: nada" e deixava "não tocada" a ficha de figurino
  do portal por endereço direto (`app/api/portal_figurino.py:39`, sem regra de cancelado), que
  mostra ao artista o título e a ficha do evento cancelado, sem marca, para quem guardou o
  endereço ou tinha a aba aberta. O dono disse "evento cancelado não deve ficar mostrando para o
  talento" (Q4) — era a única tela do portal que ainda mostrava. Corrigido: recusa com "Este
  evento foi cancelado." depois do "não está escalado" (a ordem da 302 fica), no molde de
  `portal_rating_ops.py:232-247`, e `PortalFigurinoPage.tsx:39-43` passa a mostrar a frase do
  servidor (hoje escreve "Você não está escalado" para qualquer erro). Tabela tela por tela,
  Portal, Docs, seções 5, 6 (cenário "deve falhar" com controle), deploy cruzado e 10.

**Restos de texto velho corrigidos**

- Seção 9, "Arquivos que as duas tocam": ainda descrevia o desenho de "selo e botão" (`situacao`
  por item na ficha da cliente, parâmetro e linhas na DRE, `EventoStatus` e botão) como certo;
  reescrito pela Q6 = A, com o que só B ou C trazem marcado.
- Seção 9, `DUVIDAS.md`: "a 1c só o mostra como cancelado" (o ensaio do show cancelado) — resto
  de antes da conferência de 06/10; a 1b o tira do banco e do Google e a 1c não o mostra.
- Premissa 27: o desenho de volta "se a 1b guardar o ensaio" punha "selo na lista do show" — com
  a regra da Q4 ele sairia também da lista; só a página o mostraria.
- Seção 9: "abriu a Q11" da 1b — anotado que a 1b-Q11 foi respondida B (nada muda aqui).

**Respostas de outros planos que faltavam aqui** — a seção 1 ganhou o bloco: 1b-Q5 = B (o antigo
1º dia vira satélite cancelado do novo principal: fora do painel, na página, fora da contagem do
card; tag e presente ficam com ele — premissa 21, porque a lista do que passa, nas palavras do
dono, não os inclui); 1b-Q8 a Q11 (do ato de cancelar, na 1b; a multa não muda os números do
card); 1b-Q7, 3a-Q4, 3b-Q1, 3b-Q4 e 1d-Q2 (nada aqui).

**Conferido sem nada a corrigir**: Q1 = B (seis números para a vendedora: corte de `imposto` e
`efeito_resultado` no servidor, cenário 40 e RBAC); Q2 = B (filas do 3D, recusas de agendar ensaio
e vincular presente, `apply_event_link` cobrindo os três caminhos, os dois filtros que tiram o
cancelado das seis listas de escolha; o pedido pendente não esconde nem recusa nada); Q4 = A e o
histórico (uma linha em `hist_q`, nenhum campo novo; agenda, Dia, busca e Jinja sem o cancelado,
sem parâmetro com a Q6 = A); Q5 = B (escalar, convidar, link de avaliação com 410 na página
pública e pedido de figurino novo, cada recusa com o motivo; desfazer continua livre); Q3 = C (o
ensaio sai pela 1b). As "coisas vivas" de (d) — gasto, tag, pedido de figurino, formulário, nota a
emitir, linhas de comissão e da Planilha — ficam com o selo: o item da lista é a coisa, não o
evento, e a resposta da Q2 fala justamente das "coisas associadas a um evento que é cancelado";
a premissa 28 diz que tirá-las é uma linha por lista. Tudo o que o botão traria (agenda, linha
cancelada na lista de vendas e na DRE) está marcado "só se a Q6 for B ou C" / "só se for C"; a
trava da tela inteira, "só se a Q7 for A ou C".

**Perguntas**: Q6 e Q7 conferidas — de negócio, com "Por que importa", recomendação com motivo,
opções e "_(em branco)_"; nenhuma reabre o que o dono decidiu (a Q6 é a confirmação que o próprio
bloco de 06/10 do `PLANO_BACKLOG_SETEMBRO.md:146-147` manda abrir; a Q7 trata do resto da tela,
que as palavras do dono não decidem). Nenhuma pergunta nova, nenhuma removida, numeração Q1–Q7
inalterada; linhas "Resposta do dono" e "Leitura" iguais às do `DUVIDAS.md` e não tocadas.

**Cabeçalho, seções 9 e 10**: Nível 1, sem migration e tamanho M continuam; o portal entrou na
lista de domínios da seção 10; o painel do grupo (−~1) e a ficha de figurino do portal (+~1) se
compensam — **~66 tarefas com as recomendadas**, teto ~81, como no cabeçalho.

**Fechamento.** Fiel depois destas correções: duas infidelidades (painel "Grupo comercial" e
ficha de figurino do portal), quatro restos de texto velho, nenhuma pergunta ajustada.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. As linhas "Resposta do dono" e
"Leitura" não foram tocadas; cada mudança no corpo está marcada "costura de 06/10". Nenhuma
pergunta nova; a Q6 e a Q7 seguem abertas, com a mesma numeração, opções e recomendação.

**Painel "Grupo comercial" — os quatro planos agora dizem a mesma coisa.** O dia cancelado sai do
painel do principal vivo (premissa 22 daqui, pela regra geral do dono na Q2 e na Q4); a 1b só
precisa dele no grupo, no banco, e passou a dizer isso como decisão desta entrega (antes, "é da
1c"); a 3b tira o mesmo dia da lista "Dias deste orçamento" e passou a citar o painel ao lado; a
2a lê N e o próximo dia de `satellites[]` (já sem o cancelado) e, se subir antes da 1c, recebe N
pronto do servidor — o texto de lá dizia que a 1c acrescentaria `situacao` a cada satélite.
Citações de linha do plano da 1b no corpo (`1b:2246-2250`, `1b:2259-2263`, `1b:1397`) trocadas
por seção e ponto, porque a 1b mudou de tamanho.

**Q7 (a tela do cancelado).** A pergunta contava "o cartão do orçamento EducaManto (2b)" entre o
que "continua editável" — o plano da 2b recusa esse cartão no cancelado em qualquer resposta,
como par da trava do orçamento comum que a 1b já põe (`set_event_orcamento` → 409); o que da 2b
segue a Q7 é a **troca de tipo**. Corrigido no "Por que importa" (fato, não opção nem
recomendação), na tabela tela por tela, no Backend 10 e na seção 9 (bullet e parágrafo da 2b,
que dizia "não reli o plano da 2b"). A 4a, a 4b e a 4c já diziam "segue a 1c-Q7" (conferência
de cada uma): conferido, sem mudança.

**Outros recados aplicados**: premissa 21 — "a venda passa ao dia seguinte" → "ao próximo dia que
fica" (palavras da 1b-Q5) e o formulário de pré-contrato, que **passa** com a venda (1b, seção 4;
a 4a lê dele); seção 9, 5a — a **5a-Q8**, aberta (a luminária de um show cancelado), citada aqui e
na premissa 21; seção 9, 2a — o alcance gravado pela 2a (migration sempre) aparece na fila
"Aguardando decisão", mesmas linhas da página.

**Conferido e alinhado, sem mudança**: a multa ao elenco como Gasto Extra ligado ao cancelado (1b)
× o select de Gastos Extras daqui (premissa 29: o vínculo atual aparece, nunca "Sem evento
vinculado") — a 1b passou a citar isto; premissa 32 (a tela do cancelado por link) × 2a (P30, aviso
com link) × 1b (tela do cancelado, agora com as mesmas portas).

**Fora deste arquivo**: `DUVIDAS.md` — regerar (a Q7 mudou uma frase do "Por que importa").

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

Base `main` em `f6ad283`. Respostas lidas na linha "Resposta do dono" da seção 7 (Q6 = A; Q7 = A
com os dados de venda editáveis) e no bloco "Terceira rodada de 13/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:156-174`). As linhas "Resposta do dono" e "Leitura" não
foram tocadas; acrescentei "Consequência no plano" sob Q6 e Q7. Cada mudança no texto está
marcada *[13/10]*.

**Q6 = A — o botão não existe em tela nenhuma.** Saíram todos os condicionais "só se a Q6 for B
ou C" / "só se for C" do texto vivo: cabeçalho e resumo; seções 1, 2 e 3 (o padrão
`incluir_cancelados`, `docs/02:339`, o risco do "+N"); seção 4 (princípio, tabela tela por tela,
Backend 1, 3, 4 e 9, contratos, o parágrafo do vocabulário, Frontend 1 a 4 e 9, Docs, "O que NÃO
fazer"); seção 5; seção 6 (cenários 37 e 40, RBAC, *Erro*, *Evento no passado*, revendedor, tela
aberta, portões); premissas 1 a 3, 6 a 9, 15, 18 e 22; seções 9 e 10 (deploy e deploy cruzado).
Os registros históricos (estimativas de 01–02/10 e 06/10, blocos anteriores desta seção) ficam.

**Q7 = A, com os dados de venda — a tela do cancelado só para consulta.** Desenho em Backend item
10 (reescrito): `exigir_evento_vivo` no núcleo, 409 `codigo: "cancelado"`, chamada por toda
escrita da tela que não é dado de venda nem desfazer, pelas escritas da 4a, 4b, 4c, pela troca de
tipo da 2b e por "Imprimir fichas"; uma checagem no dispatcher Jinja `event_detail`
(`routes.py:1604-1617`); `somente_consulta` e as flags desligadas em `serialize_event_detail`
(`agenda_read.py:694`). Duas tabelas, rota por rota, conferidas em `agenda_write.py` desta base:
**fica livre** (comprovantes, inclusive o da multa contratual que a cliente paga; devolução e
imposto; valor da venda e taxa, data, forma de pagamento, parcelas e nota; a multa ao elenco
depois do ato; o desfazer — tirar da escala, remover vaga, desligar formulário, soltar tag ou
presente) e **trava** (básico, bloco, confirmar, logística, observações e anexos, clientes,
contrato, reembolsos, vagas — transporte, figurino, dispensar, status do cachê —, estimativa de
viagem, materiais, presença, renomear grupo, ensaio/presente/formulário novos, link de avaliação;
acréscimos, orçamento, vendedor e agrupar já travados pela 1b). Comparado com o que a opção A já
deixava livre (correções D36 do Superadmin, tirar da escala, desligar formulário, soltar tag ou
presente): entram valor da venda e taxa, datas, forma de pagamento, parcelas, nota e a multa ao
elenco lançada depois. Frontend item 12 novo (as seções escondem o que grava; os painéis de venda
pela flag da 1b), contratos, seção 5, cenários na seção 6 (deve falhar por linha da tabela
"Trava", com prova por mutação; a trava não alcança as portas da 1b; desfazer; flags; controle do
pedido pendente), premissas 29, 32, **33 e 34 novas**.

**Recados do coordenador aplicados (13/10)**:

- **Da 1b**: (1) a confirmação de quem edita os dados de venda do cancelado é aberta aqui — **Q8**
  (recomendada A, só o Superadmin, como a D36); a 1b deixou uma função só,
  `pode_editar_venda_do_cancelado`, que segue a D36 até a resposta; (2) a trava da 1c **não**
  mantém lista própria de endpoints liberados — libera as portas da 1b pela função e pela flag
  `can_edit_venda_cancelado` (reescrevi o Backend item 10, que tinha uma lista e um
  `can_edit_venda` próprios, e o Frontend item 12, seção 5, contratos e verify); o conjunto dos
  dados de venda é o da 1b (comprovantes inclusive o da multa contratual, devolução e imposto,
  valor e taxa que recongelam, data, forma de pagamento, parcelas, nota, e a multa tardia por
  `POST …/multas`, novo, dela); vendedor, acréscimos e orçamento travados — premissas 33 e 34;
  (3) o seletor de Gastos Extras **não** ganha exceção para o cancelado (premissa 29 e "O que NÃO
  fazer"; eu tinha desenhado antes um "Lançar multa" próprio sobre o `POST /api/gastos` — saiu).
  **Recado de volta à 1b**: os reembolsos a cobrar da cliente ficaram fora do conjunto dela e
  caem na trava; se ela os vir como "pagamento" (palavra do dono), entram pela mesma função
  (seção 9, ponto 7 do bloco da 1b).
- **Da 2a**: o `cancellation_reason` e o `cancelled_by` aparecem hoje sem restrição a todo papel
  que abre o cancelado (`agenda_read.py:728-730`, conferido); a 2a-Q6 = C fala do motivo do
  **pedido**, não do cancelamento — as palavras do dono não fecham. Abri a **Q9**, curta e
  separada da Q8 (assuntos diferentes: quem vê × quem edita), recomendada A (motivo e autor só com
  `show_comercial`, `agenda_read.py:172`, a mesma flag da 2a). E: o Financeiro lê na fila de
  pedidos o motivo, o autor e a devolução inteira, mas não vê a faixa vermelha (2a-Q1 = B) —
  premissa 19 e seção 9 (2a).

**2a-Q4 = C e 2a-Q6 = C — conferido que a 1c não esconde nem trava o pedido pendente.** Toda
recusa, todo filtro e a trava da Q7 olham só `cancelled_at` (premissa 31; Backend 9 e 10); o selo
"Cancelamento pedido" é da 2a (premissa 4, anotada) e nada daqui o esconde; o portal ("Evento em
confirmação") é da 2a; cenários de controle com o pedido pendente na seção 6 (Q2, Q5, Q7) e o
`situacao: "exclusao_solicitada"` no cenário 37. 2a-Q1 = B: a contagem de pedidos na faixa é
cenário da 2a, anotado no 37. Seção 1 ganhou o bloco da terceira rodada (as duas respostas e as
dos outros planos que alcançam este; 1b-Q12/Q13, 3b e o resto da 2a — nada aqui).

**Seção 9 — o que cada plano faz agora (sem editar os planos deles)**: **4a** — o `PUT` da
conferência do aniversariante num cancelado é recusado pela trava; painel e chip só de leitura
(a premissa 23 dela cai; cenário 30 dela se inverte). **4b** — o desenho dela (409 `cancelado`,
404 no portal) vira caso da trava geral. **4c** — `PUT`/`DELETE` da ficha de acessórios e a
`print-event` recusados; "Imprimir fichas" some. **2b** — a troca de tipo de um cancelado é
recusada (cenário 24 dela no ramo A); o cartão do orçamento EducaManto já ficava sem ações.
Nenhum dos quatro é dado de venda. Também: "Arquivos que as duas tocam" (1b × 1c em
`agenda_write.py`/`event_ops.py` e em `serialize_event_detail`), 2a, 6b e o `DUVIDAS.md`.

**Tamanho**: M, **~70 com a Q9 = A** (~69 com B ou C): ~60 da Q6 = A + ~9 da trava da Q7 + ~1
da Q9. A exceção dos dados de venda e a Q8 não custam nada aqui (são da 1b). Era ~66 com as
recomendadas de 06/10, teto ~81.

**Conferido no código nesta rodada** (`f6ad283`, só leitura): as 59 rotas de `agenda_write.py`
(linhas das duas tabelas) e os gates `_can_edit_event`, `_can_manage_sale`, `_can_create_event`,
`_is_superadmin` (`:49-102`) e `_CAN_EDIT_EVENT`/`_CAN_CREATE` (`routes.py:64-65`); o
dispatcher Jinja e o `_EVENT_ACTIONS` (`routes.py:1555-1617`); `print_event_figurinos`
(`figurino/routes.py:36-63`); `_role_flags` e `serialize_event_detail` (`agenda_read.py:155-204`,
`:694`) e o `cancellation_reason` sem gate (`:728-730`); os painéis da tela
(`ComercialSection.tsx`, `FinanceiroSection.tsx`, `ColecoesComerciaisPanel.tsx:40`); `flags` como
`Record<string, boolean>` (`lib/agenda.ts:368`); `useSetParcelas` sem consumidor
(`lib/eventOps.ts:322`); Gastos Extras (`gastos_write.py:47-75`, `:171-187`). No plano da 1b:
"Travas no evento cancelado", `reaplicar_cancelado`, `alterar_devolucao`, multa ao elenco,
premissas de comprovante e de "quem lê e quem age"; no da 2a, as respostas Q1–Q6; nos da 4a, 4b,
4c e 2b, os trechos que dizem "segue a 1c-Q7".

**Não conferido**: o que a 1b ainda não escreveu (`pode_editar_venda_do_cancelado`,
`can_edit_venda_cancelado`, `POST …/multas` — os nomes vieram do recado do coordenador); produção;
nenhuma tela aberta.

**Fechamento.** Seção 7: 9 perguntas — Q1 a Q7 respondidas, **Q8 e Q9 novas e abertas**. Seção 8:
34 premissas (33 e 34 novas; 1 a 4, 6 a 9, 15, 18, 19, 22, 29 e 32 revistas). Nenhuma linha
"Resposta do dono" ou "Leitura" tocada. **Fora deste arquivo**: `DUVIDAS.md` — regerar (Q8 e Q9
novas; Q6 e Q7 respondidas).

### Conferência das respostas de 13/10/2026 (terceira rodada)

Revisor de fidelidade, base `main` em `f6ad283`, só leitura no código. Li as respostas das três
rodadas que tocam a 1c (Q1–Q7 e as dos outros planos listadas na seção 1) e o plano inteiro, por
trecho. Cada correção no texto está marcada *[revisão de fidelidade, 13/10]*.

**Q6 = A — fiel.** Nenhum botão "Mostrar cancelados", nenhum `incluir_cancelados` e nenhum
condicional "se a Q6 for B/C" sobra no texto vivo (seções 2 a 10); as menções que ficam são
registro (riscado ou "dizia…") ou cenário que prova que o parâmetro não existe (37, 40).

**Q7 = A com os dados de venda — três infidelidades corrigidas:**

1. **Remover vaga** (`DELETE /roles/<id>`, `agenda_write.py:193`) estava em "Fica livre" como
   desfazer, mas não está entre os livres da opção A ("tirar alguém da escala, desligar
   formulário e soltar tag NFC ou presente") e o dono disse "de resto melhor não dar para mexer".
   Foi para a tabela "Trava"; cenário "deve falhar" na seção 6.
2. **Tirar da escala**: estava na opção A, mas o dono acrescentou "inserir pagamentos de multas",
   e a multa tardia da 1b (`POST …/multas`, `{role_id, valor}`) se lança pela vaga — tirado o
   artista, a multa dele não entra; e tirar da escala manda o e-mail "você foi removido"
   (`casting_ops.py:150-161`, conferido) depois do e-mail do cancelamento. As palavras do dono não
   fecham o choque → **Q10 nova** (recomendada B: trava; desligar formulário e soltar tag ou
   presente seguem livres). Até a resposta, desenhado como trava. Ajustados: resumo, seção 1,
   tela por tela, Backend 9 e 10, Frontend 12, Docs, seção 6, premissa 33, seção 7 (abertura,
   consequência da Q7).
3. **Vendedor, acréscimos e reembolsos travados "em qualquer resposta"** — decisão de negócio
   tomada sem pergunta. O quadro da tela se chama "Comercial — dados da venda" e mostra o
   vendedor responsável (`ComercialSection.tsx:847-928`, `:914`); os acréscimos não são só o BV
   (lista tipada, `models.py:1841-1866`) e guardam o recebedor e o PIX do BV
   (`agenda_write.py:1473`), sem os quais o BV proporcional não vai à Planilha; o reembolso a
   cobrar da cliente é pagamento. → **Q11 nova** (recomendada B: PIX do BV e reembolsos
   editáveis; vendedor e valor dos acréscimos como no cancelamento). A premissa 34 dizia
   "acréscimos (BV)" como se fossem a mesma coisa — corrigida. A Q8 dizia "o vendedor, os
   acréscimos e o orçamento não mudam em nenhuma opção" — reescrita (só o orçamento).

**Fiel e mantido**: data, forma de pagamento, parcelas e nota em "Fica livre" — estão no próprio
quadro "dados da venda" (`ComercialSection.tsx:907-927`), leitura literal de "dados de venda";
anotações, clientes, contrato, logística e o resto das vagas na trava ("de resto melhor não dar
para mexer"; a C da Q7 não foi escolhida); a trava sem lista própria (portas da 1b).

**Perguntas**: Q8 — de negócio, com recomendação, não reabre nada (a D36 é citada como base,
não como resposta); só o "Por que importa" mudou (a frase do vendedor). Q9 — de negócio,
recomendação A, não reabre a 2a-Q6 (que trata do motivo do **pedido**), conferido
`agenda_read.py:172` (`show_comercial` = Comercial, Financeiro, Superadmin) e `:728-730`
(motivo e autor sem gate). Q10 e Q11 novas, no fim da seção 7, com Por que importa, Recomendado,
opções e resposta em branco. Numeração Q1–Q9 intacta; nenhuma linha "Resposta do dono" ou
"Leitura" tocada (acrescentei uma frase na "Consequência no plano" da Q7).

**Cabeçalho, seções 9 e 10**: cabeçalho e resumo com Q8–Q11 abertas; seção 9 (bloco da 1b:
Q10 e Q11 mexem nela; `DUVIDAS.md`) e seção 10 (specify espera Q8–Q11; a Q11 soma ~1 aqui com B
ou C, teto ~71, continua M).

**Recado à 1b** (não editei): o plano dela se contradiz sobre o vendedor do cancelado —
`1b:2215-2218` diz que a troca "não é travada", `1b:1202` (contrato do `PATCH …/comercial`) e
`:2334` dizem que é; e, com a Q11 = B ou C, o `PUT …/acrescimos` (recebedor e PIX do BV) e os
reembolsos passam pela `pode_editar_venda_do_cancelado`.

**Fiel**: agora sim, com Q10 e Q11 abertas. **Fora deste arquivo**: `DUVIDAS.md` — regerar
(Q10 e Q11 novas; Q8 com o "Por que importa" mudado).

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; nenhuma pergunta nova nem removida; Q8 a Q11 seguem abertas, com a
mesma numeração e as mesmas recomendações. Mudanças marcadas *[costura de 13/10]*.

- **Q8 × o hotfix da 1e — fato corrigido, opção B sem mudar de sentido.** O "Por que importa"
  dizia que no vivo a taxa é do Comercial e do Superadmin. É assim só na tela nova, por uma falha
  que a 1e achou e que vai em hotfix à parte (Nível 2, antes da 1e): no Jinja a taxa é só do
  Superadmin. A B ("como no evento vivo") passou a dizer que a taxa segue a regra do vivo. Sem
  isso, a B daria à Comercial no cancelado o que o hotfix lhe tira no vivo.
- **Q11 — o vendedor no vivo** (mesma falha: a Comercial só preenche o vazio no Jinja) e a irmã
  **6a-Q9** (o canal no cancelado: o mesmo "o que conta como dado de venda", para o canal) — ditos
  no "Por que importa"; a seção 9 (6a) cita a 6a-Q9.
- **Seção 9**: bullet novo (1e e o hotfix); 3a — a Q11 encosta na regra do PIX do BV (B8 de lá);
  1b — a contradição sobre o vendedor do cancelado ficou resolvida na conferência de 13/10 de lá.

**Conferido nos dois lados, sem mudança**: a 1b cita a Q8, a Q10 e a Q11 com as mesmas
condicionais (seção 7, abertura; seção 4; seção 9, ponto 10); a 6a cita a Q8 na 6a-Q9 B e na
seção 9 dela (e passou a citar a Q11 — costura de lá); a 2a passou a citar a Q8 (a devolução
editável no cancelado) e a Q9 (par da 2a-Q6); a 3a passou a citar a Q11 (o PIX do BV). A 2a não
tem pergunta aberta (a Q7 e a Q8 de lá saíram); nada aqui as citava. 4a, 4b, 4c, 2b e 5a — o que
cada um faz na tela do cancelado bate com o bloco do topo da seção 9.

**Fora deste arquivo**: `DUVIDAS.md` — regerar (a Q8 e a Q11 ganharam uma frase no "Por que
importa"); `ENCAVALAMENTO.md` — o hotfix e a 1e na ordem.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

Base `main` em `f6ad283`, só leitura no código. Respostas lidas na linha "Resposta do dono" da
seção 7 (Q8 = A, Q9 = A, Q11 = C; Q10 nenhuma das três, com fluxo novo) e no bloco "Quarta rodada
de 13/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:174-185`). As linhas "Resposta do dono" e
"Leitura" não foram tocadas; acrescentei "Consequência no plano" sob Q8, Q9, Q10 e Q11. Cada
mudança no texto está marcada *[quarta rodada]* ou *[13/10, quarta rodada]*.

**Q8 = A — só o Superadmin.** Firma a `pode_editar_venda_do_cancelado` da 1b, que já seguia a
D36: nada a construir aqui. Saíram do texto vivo os "até a Q8" e "quem a Q8 deixar": resumo,
seção 1 (respostas de 30/09), tela por tela, Backend item 10 (tabela "Fica livre"), contratos,
Frontend 8 e 12, Docs (`docs/02` "editáveis para o Superadmin"), seção 6 (COMERCIAL → 409 nas
portas da 1b; tela aberta), seção 10 (deploy). Os registros antigos ganharam a anotação.

**Q9 = A — motivo e autor só com a `show_comercial`.** Backend item 10 (no
`serialize_event_detail`, `cancellation_reason` e `cancelled_by` nulos para quem não tem a flag;
`cancelled_at` para todos; a flag segue o "Ver como"), contratos (a linha deixou de ser
condicional), Frontend 8 (a caixa desenha o que vem), seção 5 (`EventHeader.tsx`), cenário da
seção 6 (com o "Ver como" Casting), premissas 19 e 32, seção 9 (2a). Conferido:
`agenda_read.py:172` (`show_comercial` = Comercial, Financeiro, Superadmin) e `:728-730` (sem
gate hoje). ~1 tarefa, já contada.

**Q11 = C — vendedor, acréscimos e reembolsos são dados de venda.** Backend item 10: na tabela
"Fica livre" o vendedor entrou no `PATCH …/comercial` (com o canal só leitura, 6a-Q9 = A) e
ganharam linha o `PUT …/acrescimos` (`:1465`, recebedor e PIX em `:1473`) e os reembolsos
(`:1684`, `:1720`, `:1760`); na tabela "Trava" saíram a linha dos reembolsos e a dos acréscimos e
vendedor (ficou só o orçamento). Frontend 12 (o painel de acréscimos, o de reembolsos e o vendedor
pela flag da 1b), contratos, seção 5, seção 6 (Superadmin passa, Comercial → 409 da 1b), premissas
33 e 34 (34 reescrita: o vendedor e os acréscimos deixaram de estar congelados), seção 9 (1b, 3a,
6a). ~1 tarefa aqui; o recálculo é da 1b.

**Q10 — fluxo novo: "pede para o casting excluir e avisar por WhatsApp".** Desenho novo em
Backend item 11 e Frontend item 13, reaproveitando o que existe: o **sino** da 272
(`notificacoes_ops.py` — catálogo `:54-71`, `DESTINATARIOS_POR_KIND` `:62`, `emitir`, o link
`?aba=producao` da recusa de convite `:272`, `ANTECEDENCIA_URGENTE_DIAS` `:85`,
`marcar_lidas_por_entidade` `:412`, da 298), emitido pela 1b no ato de cancelar ao papel
CASTING, ao lado do `evento.cancelado` que ela já manda à equipe de Ensaio; e a **pendência** na
Home do Casting, derivada da escala (sem tabela), no molde da lista "quem ainda não confirmou" da
231 (`dashboard_service.py:41`, `:246`, `:429`; `DashboardPage.tsx:118`, `lib/types.ts:37`), com
"Avisar no WhatsApp" (mensagem pronta, sem link e sem o nome do aniversariante) e "Tirar da
escala"; some quando a escala esvazia, e o sino fica lido para todos. Tirar da escala no
cancelado: só a remoção, por `_can_casting` (`agenda_write.py:56-60`, o gate de remover vaga,
`:200`) em vez de `_can_edit_event` (`:49-53`); a vaga fica vazia; remover vaga continua na trava.
A multa tardia (`POST …/multas` da 1b) passa a ler a lista de quem estava escalado no ato — a
condicional da 1b (`1b:1215-1221`) vira firme. Tela por tela (linha nova da escala; Home), Backend
9 e 10, contratos (`assign` no cancelado; `casting.cancelados_a_avisar` no `GET /api/dashboard`),
Frontend 12, Portal, Docs, "O que NÃO fazer", seções 5 e 6 (cenário com sino, pendência, gate,
e-mail e multa; desescalar só pelo Casting no bloco da Q5), premissas 25, 28, 33 e **35 a 37
novas**, seções 9 e 10. Conferido: `casting_ops.py:150-161` (o e-mail de remoção é
`send_removal_email`, `email_service.py:341-370`, "Sua participação neste evento foi cancelada" —
o **mesmo** e-mail que a 1b-Q11 = B manda no ato, `1b:1176-1180`); `_role_flags`
(`agenda_read.py:155-204`: a `show_casting` já é Casting ou Superadmin, nenhuma flag nova);
`CastingSection.tsx:417-420` (o link do WhatsApp já existe na escala).

**Pergunta nova — Q12** (nasceu da resposta de 13/10, quarta rodada): uma pergunta só, porque
os dois e-mails são o mesmo texto — o artista recebe, além do WhatsApp do Casting, o e-mail
automático do cancelamento (1b-Q11 = B), e o e-mail "sua participação foi cancelada" sai de novo
quando o Casting o tira da escala? Recomendada A (o do cancelamento continua; o da remoção, no
cancelado, não sai). As palavras do dono não fecham: "avisar por WhatsApp" não diz se o e-mail
de 06/10 continua, e "excluir" dispara hoje o mesmo e-mail uma segunda vez.

**Outras respostas da quarta rodada que alcançam este** (seção 1): 6a-Q9 = A (o canal do
cancelado só se lê — no mesmo `PATCH …/comercial` do vendedor, regra da 6a); 1b-Q15, 1e-Q1,
1e-Q2, 3a-Q7, 3b-Q5 e 3b-Q9 — nada aqui.

**Recados** (seção 9, bloco "Recados das respostas Q8 = A…"; não editei os planos deles):
**1b** — Q8 firme; Q11 = C (vendedor, acréscimos e reembolsos pela função; o "vendedor diferente
→ 409" cai; "+6 a 8" lá); Q10: o sino ao Casting no ato, a lista do elenco no ato (sugestão: JSON
em `event_cancellations`) com a multa tardia por ela (+2 a 3), e, se a Q12 for A ou B, a condição
do e-mail de remoção em `assign_role`, que tem de subir com o e-mail do ato. **2a** — Q9 = A fecha
o par da 2a-Q6; a devolução do pedido, depois de cancelado, só o Superadmin corrige. **4a** — a
mensagem do WhatsApp nunca leva o aniversariante (premissa 12 dela); o elenco não "continua" no
cancelado; o e-mail que ela cita segue a Q12. **4b** — o coordenador também sai da escala; a
lista congelada não perde nada (`done_by_name`), conferir que o painel não lê a escala de hoje;
o aviso ao coordenador segue a Q12.

**Tamanho**: M, **~77** (era ~70 com a Q9 = A): Q8 0, Q11 ~1, pedido ao Casting ~6; a Q12 não
muda o tamanho daqui. Teto ~79.

**Não conferido**: o que a 1b ainda não escreveu (`pode_editar_venda_do_cancelado`, o `POST
…/multas`, `event_cancellations`, o `evento.cancelado`); produção; nenhuma tela aberta.

**Fechamento.** Seção 7: 12 perguntas — Q1 a Q11 respondidas, **Q12 nova e aberta**. Seção 8: 37
premissas (35 a 37 novas; 19, 25, 28, 32, 33 e 34 revistas). Nenhuma linha "Resposta do dono" ou
"Leitura" tocada. **Fora deste arquivo**: `DUVIDAS.md` — regerar (Q8, Q9, Q10 e Q11 respondidas;
Q12 nova); `ENCAVALAMENTO.md` — a 1b ganha o sino ao Casting e a lista do elenco no ato.

### Conferência das respostas de 13/10/2026 (quarta rodada)

Revisor de fidelidade, só leitura no código (`f6ad283`: `casting_ops.py:150-161`,
`email_service.py:341-370`, `agenda_write.py:48-60` e `:133-140`). Lidas as quatro rodadas
contra o plano inteiro (resumo, seção 1, tela por tela, Backend 9 a 11, contratos, Frontend 8, 12
e 13, Portal, Docs, "O que NÃO fazer", premissas 19 e 25 a 37, seções 9, 10 e 11).

**À letra**: **Q8 = A** (só o Superadmin, em todo lugar onde o plano fala dos dados de venda do
cancelado — tabela "Fica livre", contratos, Frontend 12, premissa 33, seção 9; os "até a Q8" que
sobram estão em registros marcados, com a anotação da quarta rodada ao lado). **Q9 = A**
(`show_comercial` = Comercial, Financeiro e Superadmin; os outros veem "Evento cancelado em
DD/MM"). **Q11 = C** (vendedor, acréscimos com valor, recebedor e PIX do BV, e reembolsos, pelo
Superadmin; trocar o vendedor passa o retido e a comissão do retido; mudar acréscimo refaz as
contas — as contas na 1b). Nenhum resto da B da Q11 (o "recebedor e PIX sim, valor e vendedor
não") no texto vivo.

**Q10 — o fluxo novo é leitura fiel.** O sino ao Casting e a pendência na Home são o "pede para
o casting" com o que o sistema já tem (sino da 272, lista da 231), sem tabela; a mensagem pronta
é o "avisar por WhatsApp … que o evento foi cancelado", que o Casting edita e manda do próprio
telefone; "excluir" = tirar o artista da vaga (a vaga vazia fica — remover vaga já estava na
trava pela Q7). **Quem tira** — conferido se era regra nova de quem pode (Figurino, Comercial e
Financeiro tiram da escala hoje, pelo `_can_edit_event`): não é. A Q7 = A ("de resto melhor não
dar para mexer") já tirou a escala do cancelado de todos; a Q10 a reabre só para quem o dono
nomeou. Deixei isso escrito na premissa 36, que dizia só "'pede para o casting excluir' diz
quem" (a frase sozinha não proíbe ninguém — o que proíbe é a Q7). A multa tardia pela lista do
ato não é decisão nova: é o que faz "inserir pagamentos de multas" (Q7) e "excluir" (Q10)
caberem juntos.

**Q12 — de negócio e bem formada** (quem recebe o quê do sistema; reabre a 1b-Q11 = B só porque
o dono trouxe o WhatsApp, como o coordenador pediu; Recomendado A mantém a decisão de 06/10;
fato conferido: o e-mail do ato e o da remoção são o mesmo `send_removal_email`). **Corrigido**:
as opções B e C diziam "o e-mail automático do cancelamento **sai**", e a mesma pergunta usa
"sai" no sentido oposto (título: "sai de novo?" = é mandado de novo; A: "não sai o segundo
e-mail"). Trocado por "deixa de ser mandado" nas duas opções e no recado à 1b da seção 9 ("com a
B ou a C, o e-mail do ato **sai**").

**Restos corrigidos** (seção 9, costuras de 13/10 que ainda falavam das perguntas como abertas,
sem anotação): o parágrafo da **3a** ("com a A … com a B ou a C" da Q11) e o da **6a** (6a-Q9 e
Q11 "aberta lá") ganharam a anotação da resposta.

**Cabeçalho, seções 9 e 10 e resumo**: batem (~77 tarefas, teto ~79; Q12 aberta e o specify não
começa sem ela; recados à 1b, 2a, 4a e 4b). Numeração das abertas intacta (Q12 é a única).
**Fiel: sim**, com as duas correções acima.

### Costura entre planos — 13/10/2026 (quarta rodada)

Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono" e "Leitura" intactas; nenhuma pergunta nova nem
removida (aberta aqui só a Q12). Mudanças marcadas *[costura de 13/10, quarta rodada]*.

**Corrigido aqui**:
- **A lista do elenco no ato — uma forma só.** Backend item 11, premissa 37 e o recado à 1b
  sugeriam uma coluna JSON em `event_cancellations`; a 1b desenhou a tabela
  `event_cancellation_elenco` (a multa aponta para a linha; o cachê de referência é dinheiro, que
  a 1b não guarda em JSON). Ficou a tabela nas duas; a 1b tirou o "o plan escolhe".
- **O nome do sino ao Casting.** Aqui o exemplo era `escala.cancelado`; a 1b, dona do kind, usa
  `evento.cancelado_escala`. Ficou o da 1b (Backend item 11 e recado à 1b); 2a, 4a e 4b passaram
  a citar o mesmo nome. O resto do sino (CASTING, um por dia cancelado com escalado a avisar,
  `?aba=producao`, urgente a ≤7 dias, regime A) já batia.
- **Os acréscimos do cancelado não passam por `substituir_acrescimos`.** Duas frases da seção 9
  (bullet "3a, 6a e 1e" e o parágrafo da 3a) diziam que a regra do PIX e o 409 convivem "no
  mesmo `substituir_acrescimos`"; a 1b (quarta rodada) usa no cancelado
  `alterar_acrescimos_do_cancelado`, por id — a regra do PIX vale ali. A 3a foi corrigida igual.
- **1b-Q16 e 1b-Q17 citadas** no recado da Q11 à 1b e no bullet da 1e: são o que a Q11 = C e a
  Q8 = A não fecham (comissão do retido já paga ao vendedor antigo; taxa corrigida com comissão
  paga), abertas na 1b, sem efeito na trava daqui.

**Conferido nos dois lados, sem mudança**: a **Q12** citada igual na 1b (com o efeito de cada
opção, agora com "deixa de ser mandado"), 2a, 4a e 4b — nenhuma decide; a Q8 = A, Q9 = A, Q10 e
Q11 = C iguais na 1b, 2a, 3a e 6a; a multa por `elenco_id` aceitando quem já saiu da vaga, igual
na 1b.

**Fora deste arquivo**: 1b (a tabela firme; "deixa de ser mandado"; o kind por nome); 3a
(`alterar_acrescimos_do_cancelado`); 2a, 4a e 4b (o kind).

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

Base `main` em `f6ad283`; código conferido com `git show HEAD:app/calendar/casting_ops.py`
(`:140-162` — a remoção limpa convite e manda `send_removal_email` no `if` de `:153-161`, salvo a
presença e quem recusou). Linhas "Resposta do dono" e "Leitura" da Q12 intactas; abaixo da
Leitura entrou a "Consequência no plano". Palavras do dono no bloco "Quinta rodada" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md`.

- **Q12 = A** ("Não. Se ele já recebeu o e-mail automático de cancelamento, não precisa do e-mail
  'sua participação foi cancelada'."): fixado o fluxo — o artista escalado recebe **um** e-mail, o
  automático do cancelamento (1b-Q11 = B, mandado pela 1b no ato), e o **WhatsApp** do Casting; a
  remoção pelo Casting no cancelado **não** manda o segundo. A condição em
  `casting_ops.assign_role` sobe **com a 1b**, junto do e-mail do ato (a 1b a fixou na mesma
  rodada); esta entrega não a toca, só a confere. Saíram os condicionais e as alternativas B/C/D:
  topo (tamanho e estado), resumo, seção 1 (Q10), seção 4 (tabela antes × depois; Backend item
  10 — a remoção — e item 11; contrato do `POST /roles/<id>/assign`; portal), seção 5, seção 6
  (o passo 4 do cenário do pedido ao Casting ganhou o controle "remoção de evento vivo continua
  mandando um", e o portão de e-mail travado), seção 8 (premissa 25), seção 9 (recado à 1b, 4a,
  4b, conflito de arquivo, `DUVIDAS.md`), seção 10 (esteira e tamanho).
- **1b-Q16 = A e 1b-Q17 = A** (respondidas no plano da 1b): citadas onde a 1c as mencionava
  (recado da Q11 à 1b, bullet da 1e) — nada muda na trava daqui.

**Perguntas**: nenhuma nova; **nenhuma aberta aqui**.

**Tamanho**: **igual** — ~77 tarefas (M); a condição do e-mail de remoção é da 1b (+1 lá).

**Recados (fora deste arquivo)**: `DUVIDAS.md` — a 1c fica sem dúvida aberta; regerar com
`gerar_duvidas.py`. 2a, 4a e 4b já citam a 1c-Q12 = A (conferido por busca; não editados aqui).

### Conferência das respostas de 13/10/2026 (quinta rodada)

Revisor de fidelidade, só este arquivo (Edit); nada a corrigir. Linhas "Resposta do dono" e
"Leitura" intactas.

- **Q12 = A — fiel, à letra.** "Não. Se ele já recebeu o e-mail automático de cancelamento, não
  precisa do e-mail 'sua participação foi cancelada'." O plano diz exatamente isso em todos os
  lugares (topo, resumo, seções 1, 4, 5, 6, 8, 9 e 10): um e-mail, o do ato (1b), mais o WhatsApp
  do Casting; a remoção no cancelado não manda o segundo; a remoção em evento **vivo** continua
  mandando (o controle do cenário). Nenhum condicional "Q12, aberta" de pé fora dos riscados (busca
  por "Q12" lida linha a linha). A condição mora na 1b e sobe com ela; a 1c só a confere — a 1b diz
  o mesmo.
- **1b-Q16 e Q17** — citadas onde a 1c as mencionava, sem efeito na trava daqui. **1e-Q4 a Q6,
  2b-Q10, 3a-Q8** — sem efeito aqui.
- Nenhuma decisão de negócio nova; nenhuma pergunta aberta.

Fiel: **sim**. A costura desta rodada não mexeu neste arquivo.

### Costura entre planos — 13/10/2026 (sexta rodada)

_Só a seção 9 (bullet 2b) deste arquivo, por Edit; nada na seção 7 (nenhuma pergunta daqui muda)._

- **Recado da 2b (topo da seção 9 de lá)**: a ligação de ensaio a mais eventos (Peça 3 da 2b) recusa
  evento cancelado com 409 e o motivo, e a busca "Serve também a" não o oferece; o endpoint dos dias
  com a ponta do musical recusa principal cancelado; a linha de leitura do orçamento EducaManto no
  cancelado não tem ação. Tudo segue a regra daqui (1c-Q2, Q4, Q5) e mora na 2b; a trava da tela do
  cancelado não muda. Registrado no bullet 2b da seção 9.
- **Contradição de negócio**: nenhuma.

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só Edit (seção 4, Q3; seção 9, bullet 2b; este bloco)._

- **1c-Q3 × 2b-Q14 = A e Q15 = B** — "o ensaio do cancelado é cancelado junto" passa a ser "cai
  quando cai o último evento a que serve". O 1c fica como está e o 2b ajusta a 1b: a **1b** (noite
  2) constrói o cancelamento do ensaio (exato até a noite 7); a **1c** (noite 3) dá as recusas e o
  filtro; a **2b** (noite 7) cria a ligação, reusa o que é daqui sem mudar e troca na 1b a chamada,
  a passagem da origem e o sino. Dito igual na 1b (seção 4 e seção 9) e na 2b (Peça 3, "Quem
  constrói o quê").
- **Tamanho**: igual. **Abertas**: nenhuma nova. **Contradição de negócio**: nenhuma.
