# BV do orçamento chega ao evento (099b) — plano e dúvidas

> **Onda** 3 (3a) · **Nível** 1 (reavaliado em 06/10, seção 10: a regra do PIX obrigatório
> acrescenta campo exigido e recusa a dois contratos de escrita, e o desenho escreve em dois
> domínios — agenda e orçamento; era Nível 2; a segunda rodada não muda isso) · **Tamanho** M, e
> é dinheiro (~25 tarefas: 7 arquivos de backend, 9 de frontend, 1 verify com 45 cenários;
> **nenhum script** — a Q4 = A tirou o do passado; ver seção 10) ·
> **Migration** não (quem recebe e PIX já são colunas de `event_acrescimos`,
> `app/models.py:1863-1864`) · **Decisões que governam** a D2, com as respostas de 06/10
> (Q1 = B, Q2 = A com alerta, Q3 = A, Q5 = B, regra nova do PIX; na segunda rodada, Q4 = A,
> que deixa a **D15 sem efeito**; a 1b-Q2 e a 1b-Q10 para o BV do cancelado, a 1b-Q3 e a 1b-Q7
> para a comissão paga a menos no passado, que fica quieta; ~~e a **1b-Q12, aberta**~~ e a
> **1b-Q12 = B** (13/10), para a comissão paga quando o BV ou a venda mudam daqui para frente: a
> diferença para mais vai ao próximo repasse, no **item próprio 1e**, não aqui; na terceira
> rodada, também a **3b-Q7** — o BV é calculado sobre o total já com os acréscimos manuais, antes
> da nota — e a **3b-Q2 = C**, sem botão de PIX à vista no evento; na quarta rodada, a **Q7 = B**
> — o BV lançado à mão no evento aceita reais e % — e a **3b-Q9 = B** — o BV em reais continua na
> calculadora, entra uma vez e encolhe com o desconto como o %)
> · **Estado** planejado · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026
> · **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026 (duas rodadas; as cinco
> dúvidas respondidas) e 13/10/2026 (terceira rodada: respostas de outros planos que tocam o BV;
> quarta rodada: Q7 = B e 3b-Q9 = B — ~~nenhuma dúvida aberta~~ _(conferência da quarta
> rodada)_ ~~uma dúvida aberta, a **Q8**: o BV em reais lançado à mão no evento acompanha a venda
> que muda depois, ou fica no valor combinado?) · **13/10, quinta rodada** a Q8 foi **reescrita**
> (o dono não a entendeu) e continua aberta; nada mais muda aqui~~ · **13/10, sexta rodada** a
> **Q8 = A**: o BV digitado em reais acompanha a venda, para baixo e para cima, enquanto a pagar
> (no caso normal o valor não muda — premissa 38); **nenhuma dúvida aberta**; tamanho igual)

O dono ganha o BV do orçamento **no evento, no valor certo e com o PIX de quem recebe**: o BV é o
que a calculadora somou ao preço (R$ 100,00 no exemplo da D2, não R$ 130,95) e **acompanha o valor
de venda na mesma proporção** (Q1 = B: com 5% de desconto, R$ 95,00); sai da base da comissão,
entra no custo e cai na Planilha com quem recebe e o PIX, que passam a ser **obrigatórios** para
pôr na agenda evento com BV (regra nova de 06/10). Quando a venda é digitada à mão num evento
ligado a orçamento com BV, o BV não entra sozinho: a tela alerta e pede atenção ao BV e ao valor
total com BV (Q2 = A). O BV a pagar que já está no evento também acompanha a venda que muda depois
(a mesma Q1 = B, B10). **O passado fica como está** (Q4 = A, segunda rodada de 06/10): os eventos
que já estavam na agenda sem o BV do orçamento (3 no espelho, R$ 599,81) não ganham a linha nem o
alerta — o dono disse que esses BVs **já foram pagos por fora** do sistema —, e não há lista nem
script: o BV do orçamento só nasce em evento cuja venda é definida depois do deploy, e o alerta
só acende em evento criado ou ligado a orçamento depois do deploy. ~~Nenhuma dúvida aberta aqui.~~
~~_(conferência de 13/10)_ Uma dúvida aberta: a **Q7** (o BV lançado à mão no evento ainda pode ser
em reais? recomendado: o que o dono responder na 3b-Q9, que é só da calculadora).~~
_(13/10, quarta rodada)_ ~~**Nenhuma dúvida aberta.**~~ A Q7 saiu B ("tanto em real quanto
porcentagem"): o BV lançado à mão na aba Comercial do evento aceita **reais** (o valor combinado,
que entra como foi digitado) **ou %** (a régua da B6); ~~o BV em reais a pagar acompanha a venda
que muda depois, como o em % (B10). É a mesma regra que o dono deu para a calculadora na 3b-Q9 = B
(o BV em reais continua lá, entra uma vez e encolhe com o desconto) — as duas telas dizem o mesmo.~~
_(conferência da quarta rodada)_ ~~**Uma dúvida aberta, a Q8**: se o BV em reais **lançado à mão**
acompanha a venda que muda depois (B10) ou fica no valor combinado com quem indicou. [...] o
desenho segue a recomendada [...] até a resposta.~~ _(13/10, sexta rodada)_ **Q8 = A**: o BV em
reais lançado à mão **acompanha a venda** enquanto está a pagar, para baixo e para cima, na mesma
proporção — como o BV do orçamento (Q1 = B) e o em reais da calculadora (3b-Q9 = B): **uma regra
só para todo BV a pagar no evento**, e a tela diz o que mudou ("O BV acompanhou a venda: de R$ 200,00
para R$ 180,00 — confira"). O dono lembrou como funciona no dia a dia: o intermediador pede "X de
BV" e passa à cliente o valor cheio + X — **nesse caso o valor não muda**, e o BV fica como foi
digitado; a regra só age quando a venda muda depois. **Nenhuma dúvida aberta.**
_(13/10)_ A comissão já paga não é reescrita por esta entrega; quando a base dela sobe depois do
repasse (a venda sobe, ou o BV diminui), a diferença vai ao próximo repasse pelo item próprio
**1e**, logo depois da 1b (1b-Q12 = B); quando desce, ninguém devolve. E o BV em % digitado à mão
no evento passa a ser calculado sobre o total **já com os outros acréscimos**, antes da nota — a
regra que o dono deu na 3b-Q7 ("o BV é calculado em cima de tudo isso"; B6).

## 1. O pedido

Linha da tabela de ondas (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, §Features e ordem):

> | 3 | BV do orçamento chega ao evento (099b) | 2 | pequeno, mas dinheiro | não | D2 + D15. Mesmo
> prefill do `EventCreatePage` que o desconto: vai primeiro. |

Fato conferido da triagem (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, §Fatos conferidos, item 2 — as linhas
citadas são da `main` em `14cec75`; as de hoje estão na seção 2):

> 2. **O BV do orçamento não chega ao evento.** O Novo evento envia `acrescimos: []` fixo
> (`frontend/apps/internal/src/pages/EventCreatePage.tsx:432`). A Planilha já lista todo BV de
> evento (`app/api/financeiro_read.py:706`) — a metade "cai na planilha" da nota já existe. E a
> cópia calcula o % sobre `event.sale_value` (`app/calendar/routes.py:3301-3310`), que já inclui
> o próprio BV e a nota fiscal: contra a regra da 099.

Fato vizinho, que **não** é deste item (é da 1b, a "224g"):

> 4. **O BV de evento cancelado continua na Planilha**: a consulta de `financeiro_read.py:706` não
> filtra `cancelled_at`.

Decisões do dono que governam (copiadas da tabela "Decisões do dono"):

> | D2 | Base do BV | O BV é o valor em R$ que o orçamento **somou ao preço** — 10% do preço antes
> do BV e da nota. Ex.: show de R$ 1.000 com BV de 10% e nota → cliente paga R$ 1.309,52, quem
> indicou recebe **R$ 100,00** (hoje o evento gravaria R$ 130,95). |

> | D15 | BV do passado | Script mostra a lista, o dono aprova; modo de teste primeiro, depois o
> dono roda no Shell do Render. |

_(06/10)_ O bloco "Respostas de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` mexe nas duas: a
**D2** passa a dizer que o BV nasce na calculadora e **acompanha o valor final na mesma
proporção** (3a-Q1 = B), que o BV lançado à mão em % é sobre o preço antes do BV e da nota
(3a-Q5 = B) e que evento com BV exige o PIX de quem recebe; na **D15**, a comissão já paga não
se corrige (3a-Q3 = A). _(06/10, segunda rodada)_ E a **D15 fica sem efeito** (3a-Q4 = A): "não
mexer no passado; vamos tratar daqui para frente apenas; todos do passado já foram pagos" — não
há lista nem script do BV do passado, e os BVs dos eventos de antes do deploy foram pagos por fora
do sistema.

_(13/10, terceira rodada)_ O bloco "Terceira rodada de 13/10/2026" acrescenta à **D2**, pela
3b-Q7: "O acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é
calculado em cima de tudo isso." — a base do BV em % é o preço **com** os outros acréscimos,
antes da nota (a D2 e a 3a-Q5 diziam "antes do BV e da nota"; agora fica dito que os outros
acréscimos estão dentro). A calculadora é da 3b; aqui a regra vale para o BV em % digitado à mão
no evento (B6). Na comissão, a 1b-Q12 = B (a diferença para mais depois do repasse é paga no
próximo, item próprio 1e) e, no PIX à vista, a 3b-Q2 = C (a comercial digita, sem botão).

_(13/10, quarta rodada)_ O bloco "Quarta rodada de 13/10/2026" acrescenta à **D2**: "o BV aceita
reais e % no evento (3a-Q7) e continua em reais na calculadora, reformulado (3b-Q9)". Aqui, a
**Q7 = B** ("tanto em real quanto porcentagem") vale para o BV lançado à mão na aba Comercial
(B6, F2, F4); a **3b-Q9 = B** ("sim, mas reformulado para funcionar com todas essas mudanças
atuais") muda o que o orçamento novo escreve em `valores_brl` para o BV em reais — o valor
digitado, uma vez em toda duração, que a B3 leva ao evento na proporção da venda como o em % (B1).

Decisão vizinha que usa o resultado deste item (não é escopo daqui, mas depende do BV gravado
certo no evento):

> | D8 | Marketing | […] (3) a tela Desempenho mostra gasto, orçamentos, eventos, faturamento e
> custo por cliente por canal, com o **BV como custo do canal parceiro**. […] |

Do "O que é do dono, sem código":

> - Rodar no Shell do Render os scripts de produção que as features entregarem (retroativo do BV,
>   sugestão de aniversariantes nos eventos já agendados): o classificador bloqueia `--execute` por
>   SSH.

_(06/10, segunda rodada)_ O retroativo do BV **saiu** (Q4 = A): esta entrega não deixa script
para o dono rodar no Shell do Render.

Do "Por que essa ordem":

> As duas features da onda 3 tocam os mesmos arquivos e sobem juntas, à noite (a calculadora
> sangra primeiro), com verify cruzado de comissão, BV e DRE (o BV entra no CPV).

_O que a triagem acrescentou: mapear exatamente onde o BV é calculado no orçamento
(`quote_ops`), como é gravado no evento, e o que a 273 (aplicar orçamento a evento) faz com os
acréscimos. O BV de cancelado fora da Planilha é da 1b (224g), não daqui._

**Regra nova do dono, dita junto das respostas de 06/10/2026** (vale como pedido, não como
pergunta):

> "Lembrando que é de extrema importância que, ao colocar na agenda um evento com BV, seja
> obrigatório colocar o PIX de quem receberá o BV. Para que isso vá para a planilha de pagamentos."

E, na 3a-Q1, a definição que ele repetiu: "BV é um extra que a pessoa que indicou a Manto cobra de
um terceiro. Aí, quando a cliente nos paga, nós repassamos o BV para o intermediador."

**O que isso muda no pedido** (aplicado nas seções 4 a 10): a Planilha já lista o BV com quem
recebe e o PIX (`_build_bv_items`, `app/financeiro/routes.py:870-901`) e já marca "falta PIX"
(`:899`); o que não existe é a obrigação. Hoje nenhum caminho que grava BV no evento exige o PIX
(`comercial_ops.substituir_acrescimos`, `app/calendar/comercial_ops.py:66-117`, grava `None`
quando vem vazio), e o único BV gravado em evento no espelho está sem PIX (3.2). Daqui em diante,
todo caminho que **põe** um BV no evento exige quem recebe e o PIX antes de gravar (B8).

## 2. O que existe hoje

Tudo aberto nesta base (`main` em `f6ad283`). As linhas do plano de setembro (`14cec75`) mudaram
de lugar; valem as daqui.

### No orçamento (onde o BV nasce)

- **O acréscimo é uma linha `{tipo, descricao, is_percent, value, is_bv}`**, normalizada em
  `app/orcamento/quote_ops.py:95-107`; `is_bv` é só `tipo == "BV"` (`app/constants.py:37`). O
  orçamento **não guarda quem recebe o BV nem o PIX** — isso só existe no evento.
- **O % incide sobre o total antes dos acréscimos, e os acréscimos não se compõem entre si**
  (`quote_ops.py:345-360`): para cada duração (1h, 2h, 3h, 4h) soma-se `total × value / 100` (ou o
  valor fixo) de cada linha sobre o **mesmo** total — que a essa altura já inclui o transporte
  fora de SP (`quote_ops.py:311-343`). É a regra da 099 (`specs/099-orcamento-acrescimos-bv/
  spec.md:48-49` e FR-002, `:117-118`) e é a D2. _(13/10, 3b-Q7)_ Vale só para orçamento salvo
  antes do deploy da 3b: depois dela, por coluna, os acréscimos manuais que não são BV entram (em
  R$ uma vez, em % sobre a base de apresentação + transporte) e o BV em % incide sobre a base
  **mais** esses acréscimos; depois a nota e, por último, o desconto (plano 3b, Q7 aplicada).
  _(13/10, quarta rodada, 3b-Q9 = B)_ O BV digitado em reais continua: entra **uma vez**, inteiro,
  no mesmo passo do BV em % (depois dos acréscimos manuais, antes da nota), fora da base de outro
  BV, e encolhe com o desconto como o em % (plano 3b, passo 3b).
- **A nota fiscal vem depois**: `total ÷ 0,84` sobre o total já com acréscimos
  (`quote_ops.py:362-368`). No exemplo da D2: 1.000 → +10% = 1.100 → ÷ 0,84 = 1.309,52.
- **Duração extra é régua linear do total de 4h**: `total_custom = totals[3] / 4 × horas`
  (`quote_ops.py:370-372`) — escala tudo, inclusive um BV fixo em R$ (é a "ajuda que mente" da
  Duração extra, do item 3b).
- **Orçamento personalizado não soma acréscimo nenhum**: o total é o digitado (ou cachê-base ×
  multiplicador) e transporte, nota e acréscimos ficam de fora (`quote_ops.py:374-387`). O
  snapshot continua guardando a lista de acréscimos que a vendedora tinha na tela.
- **O valor em R$ de cada acréscimo por duração só existe na `memoria`** (linha `"Acréscimo: BV"`
  com `valores` de 1h a 4h, `quote_ops.py:346-353`), que é "só exibição" (`:134-137`) e não
  existe nos orçamentos mais antigos. O que fica gravado com certeza é: os quatro totais
  (`OrcamentoHistory.total_1h..4h`, `quote_ops.py:575-578`) e a lista crua no `form_snapshot`
  (`quote_ops.py:547`).
- A calculadora mostra o editor com a ajuda "O BV entra no total, mas é um repasse (não aparece
  para o cliente) e o PIX de quem recebe é informado no evento"
  (`frontend/apps/internal/src/components/orcamento/AcrescimosEditor.tsx:24-27`).

### Do orçamento para o evento (onde o BV se perde)

- **O Novo evento manda `acrescimos: []` fixo**
  (`frontend/apps/internal/src/pages/EventCreatePage.tsx:432`). O prefill (`:200-226`) aproveita
  `total_1h`, transporte, `acrescimo_value` e nota, e **ignora** `p.acrescimos`. O tipo já prevê
  o campo (`frontend/apps/internal/src/lib/eventCreate.ts:66`, `acrescimos?: unknown[]`), e o
  corpo do `POST` também (`eventCreate.ts:146`). Nasceu assim na migração para React (commit
  `976cb31`, feature 152, 21/07/2026): o gêmeo Jinja repassava a lista
  (`app/templates/event_create.html:124`, `acrescimos_json`; `app/calendar/routes.py:3833-3837`).
- **O servidor entrega a lista crua** no prefill: `"acrescimos": snap.get("acrescimos", [])`
  (`app/calendar/routes.py:3198`, dentro de `_build_orcamento_prefill`, `:3124-3201`; endpoint
  `GET /api/events/new/prefill`, `app/api/agenda.py:182-194`, RBAC `_CAN_CREATE`).
- **O servidor grava o que receber**: `_build_create_event_data` repassa
  `body.get("acrescimos") or []` (`app/api/agenda_write.py:806`) e `_create_event_row` chama
  `_criar_acrescimos_do_orcamento(event, data.get("acrescimos") or [])`
  (`app/calendar/routes.py:3361`). A comissão é sincronizada depois, no fim do
  `_create_event_core` (`routes.py:3775-3776`) — a ordem está certa: o BV já existe quando a base
  é calculada.
- **A cópia calcula o % sobre `event.sale_value`** (`app/calendar/routes.py:3273-3305`; a base em
  `:3283`, a conta em `:3291-3294`). `sale_value` é o valor final cobrado: já tem o próprio BV, a
  nota e o desconto que a comercial deu no formulário. No exemplo da D2: 10% × 1.309,52 =
  **R$ 130,95**, não R$ 100,00. `[texto que mente]` a docstring (`:3277-3278`) apresenta "Percentual
  é calculado sobre `event.sale_value`" como regra; é o defeito.
- **A 273 leva os acréscimos — pela mesma cópia errada.** `aplicar_valores_do_orcamento`
  (`app/calendar/orcamento_evento_ops.py:275-313`) grava venda, transporte e nota da duração
  escolhida (1h a 4h) e chama `_criar_acrescimos_do_orcamento(event, pre.get("acrescimos") or [])`
  (`:310-312`). Só roda em evento **sem venda** (`:290`) e só para 1h–4h (`:293`). Ou seja: hoje o
  BV **chega** pelo "Vincular e aplicar" com valores (painel Orçamento da aba Comercial,
  `frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx:678-707`), com
  R$ 130,95; e **não chega** pelo "Criar evento" do orçamento. O comentário de `:308-309` ("senão
  dois eventos vendidos pelo mesmo orçamento teriam BV diferente conforme o caminho") descreve
  exatamente o que acontece. O `verify_273.py` nunca exercita acréscimo (`"acrescimos": []` em
  `:126`, `:363`, `:492`).
- **A cópia só acrescenta, nunca confere se já existe**: `_criar_acrescimos_do_orcamento` faz
  `db.session.add` (`routes.py:3295`) sem olhar `event.acrescimos`. Evento que recebeu valores do
  orçamento, voltou a "Valor a definir" (299) e recebeu de novo ganharia o BV duas vezes.
- **Vincular orçamento a evento que já tem venda não leva nada de valor** — nem o BV
  (`orcamento_evento_ops.py:290-292`, e a frase `valores_ignorados = "evento já tem venda"`,
  `:412-413`). É a decisão 4 da 273 (`specs/273-orcamento-para-evento/spec.md`, §Decisões).
- **O campo "Acréscimo (R$)" do Novo evento é outro bicho**: é o escalar `event.acrescimo_value`
  (`app/models.py:340`), preenchido pelo prefill só a partir da chave legada `acrescimo_valor` dos
  snapshots anteriores à 099 (`routes.py:3167-3168`, `:3197`). Aparece em
  `frontend/apps/internal/src/components/EventFormBlocks/ValoresBlock.tsx:196-201`, é gravado
  (`routes.py:3349`, `app/calendar/event_ops.py:861`; também pelo "Vincular e aplicar" da 273,
  `orcamento_evento_ops.py:305`, e pelo gêmeo Jinja, `routes.py:844`) e **nenhuma conta do app o
  lê** — comissão,
  Planilha e DRE usam a tabela `event_acrescimos`. Fora do app, o auditor financeiro semanal soma
  o escalar no "esperado" do alerta "recebido maior que a venda"
  (`scripts/auditor/collect.py:310-322`). É a dívida de `docs/05_DIVIDA_TECNICA.md:259`.

### No evento (onde o BV vale dinheiro)

- **`EventAcrescimo`** (`app/models.py:1841-1875`): `tipo`, `descricao`, `is_percent`, `value` (o
  número digitado), `amount_brl` (o valor em R$ congelado no save), `is_bv`, `bv_recipient`,
  `bv_pix`, `bv_payment_status` (`nao_pago` por padrão). Sem `ondelete`; cai com o evento pelo
  `cascade="all, delete-orphan"` (`models.py:360-363`).
- **O editor manual da aba Comercial também usa "% da venda"**: `PUT /api/events/<id>/acrescimos`
  (`app/api/agenda_write.py:1465-1502`, RBAC `_can_manage_sale` = Comercial, Financeiro,
  Superadmin; satélite → 409) chama `comercial_ops.substituir_acrescimos`
  (`app/calendar/comercial_ops.py:66-117`), que **apaga e recria** todas as linhas e recongela
  cada percentual sobre a venda do momento (`:87`, `:95-99`). A tela diz isso: caixa "% da venda"
  (`frontend/apps/internal/src/components/EventDetail/ColecoesComerciaisPanel.tsx:97`) e a ajuda
  "Percentual é congelado em reais no momento de salvar, sobre a venda atual" (`:146-149`). O
  gêmeo Jinja (`_handle_update_comercial`, `routes.py:856-883`) usa a mesma função.
  **Consequência para este item**: um BV de 10% que chegasse certo do orçamento (R$ 100,00) e
  ficasse gravado como percentual viraria R$ 130,95 na primeira vez que alguém abrisse o editor
  para digitar o PIX de quem recebe.
- **Editar os acréscimos em React apaga o PIX e "despaga" o BV.** A leitura não devolve `bv_pix`
  (`app/api/agenda_read.py:531-546`; o bloco só sai para quem tem `show_comercial`, `:933` e
  `:1030`), o editor abre cada linha com `bv_pix: ""`
  (`ColecoesComerciaisPanel.tsx:45-57`), e o servidor grava `None` quando vem vazio
  (`comercial_ops.py:101-102`, `:112-113`). O status pago é resgatado pela chave
  `(recebedor, pix)` (`comercial_ops.py:80-84`, `:114-116`): com o PIX vazio a chave não casa e o
  BV pago volta a `nao_pago`. A ajuda da tela promete o contrário ("Um BV que já foi pago
  continua marcado como pago") `[texto que mente]`. O editor também perde a `descricao` (não
  devolvida nem reenviada).
- **O `PUT` dos acréscimos não sincroniza a comissão na hora** (`agenda_write.py:1498-1502`): a
  linha `a_pagar` só é recalculada quando alguém abre a Planilha ou as Comissões
  (`_resync_pending_commissions`, `app/financeiro/comissoes_ops.py:879-901`; chamadas em
  `app/api/financeiro_read.py:566` e `:670`).
- **O BV sai da base da comissão**: `_event_bv_total` soma `amount_brl` das linhas `is_bv`
  (`comissoes_ops.py:623-633`); a base é `venda − BV` (`:681`) e, no EducaManto, `venda − BV −
  cachês` (`:677`). **Comissão já paga não é reescrita** (`:852-865`, "Se já está pago, não
  alteramos o registro histórico"; invariante 5 de `docs/04_GUIA_DE_DOMINIOS.md:370`).
- **O BV entra no CPV da DRE** (`app/financeiro/routes.py:225-227`) e desconta do lucro do evento
  (`app/api/agenda_read.py:390-396`, `:406`; gêmeo Jinja em `app/calendar/routes.py:1750-1755`).
- **A Planilha já lista todo BV de evento** — a metade "cai na planilha" da nota já existe:
  `app/api/financeiro_read.py:706-715` (React) e `app/financeiro/routes.py:1042-1052` (gêmeo
  Jinja) buscam `EventAcrescimo.is_bv` pelos eventos **do mês da data do evento** (não da venda),
  e `_build_bv_items` (`financeiro/routes.py:870-901`) monta o item com recebedor, PIX, valor e
  status; sem PIX vira `missing_data` (o chip "⚠ falta PIX", em
  `frontend/apps/internal/src/components/Pagamentos/PagamentoItemViews.tsx:51-58`). Nenhuma das
  duas consultas filtra `cancelled_at` — é o fato 4, do item 1b.
- **Marcar o BV como pago** é pela Planilha: `app/api/financeiro_write.py:158-172` (React) e
  `financeiro/routes.py:1178-1185` (Jinja).
- **O auditor financeiro semanal já conta BV pago como saída**: `scripts/auditor/collect.py:471-482`
  lê `event_acrescimos` com `is_bv` e `bv_payment_status = 'pago'` pelos eventos da janela. Não
  muda com este item; só passa a ter o que ler.
- **BV em evento que vira satélite de um grupo fica pela metade** (acrescentado na conferência).
  Agrupar limpa a venda e o `orcamento_history_id` do satélite, mas **não** as linhas de
  `event_acrescimos` (`app/calendar/group_ops.py:47-52`). Daí em diante esse BV continua na
  Planilha e no lucro do cartão (que soma o grupo, `agenda_read.py:390-396`), mas **sai** da base
  da comissão (`_event_bv_total` só lê as linhas do próprio evento, e a venda mora no principal,
  `comissoes_ops.py:623-633`) e do CPV da DRE (`_compute_drg` descarta satélite,
  `financeiro/routes.py:215`), e não pode mais ser editado — o `PUT` recusa satélite com 409
  (`agenda_write.py:1486-1491`), então o PIX não entra. Hoje não acontece (1 BV no banco, 0
  satélites entre os 170 eventos com orçamento); passa a poder acontecer quando todo evento de
  orçamento com BV nascer com a linha.
- **O rótulo que a tela mostra é a `descricao`** quando o tipo é "Outro" (`display_label`,
  `app/models.py:1870-1875`; vai como `label` em `agenda_read.py:536`), e a coluna é
  `String(200)` (`models.py:1856`; `tipo` é `String(40)`). No espelho a maior descrição de
  acréscimo de orçamento tem 42 caracteres e o maior tipo, 22.
- **`calculate_quote` tem um segundo chamador**: a "contratação Manto" do EducaManto
  (`app/educamanto/quote_ops.py:137`), que usa só o `quote` (totais, memória, equipe) e não o
  `snapshot`. E o divisor da nota já é constante lá: `NF_DIVISOR = 0.84`
  (`app/educamanto/pricing_ops.py:27`).
- _(crítica de completude)_ **O status do BV tem três valores, não dois**: `nao_pago`, `pago` e
  `no_banco` (pagamento programado no banco; `app/api/financeiro_write.py:40`, `:158-172`). E a
  comissão `no_banco` também não é reescrita — só a `a_pagar` acompanha
  (`comissoes_ops.py:852-865`). Onde este plano diz "pago", leia "pago ou no banco".
- _(crítica de completude)_ **O painel Financeiro calcula lucro sem o BV em três lugares**: o
  lucro por vendedor (`app/api/financeiro_read.py:353`), a tendência mensal de custo, lucro e
  margem (`:375-382`) e a tabela por evento (`:401`, `:418`) usam só `_group_cost` (cachês). Os
  gêmeos Jinja fazem igual (`app/financeiro/routes.py:387`, `:407-411`, `:450`). A DRE da mesma
  tela (`_compute_drg`) e o cartão do evento descontam o BV. Com 1 BV no banco ninguém vê; com
  todo BV chegando, o mesmo evento passa a ter dois lucros na mesma tela (premissa 25).
- _(crítica de completude)_ **BV não prende o evento na exclusão.** Nem `pode_excluir`
  (`app/calendar/cancel_ops.py:75-92`) nem o "vazio" da 303 (`PresoAoEvento.vazio`,
  `app/calendar/sumico_ops.py:95-104`) olham `event_acrescimos`: evento com BV (até pago) cuja
  venda voltou a "Valor a definir", sem comprovante, contrato nem escalado, pode ser excluído —
  e o sync o apaga se sumir do Google —, levando a linha do BV pelo cascade (premissa 24).
- _(crítica de completude)_ **Há um terceiro lugar que grava a venda**: o gêmeo Jinja
  `_handle_update_comercial` escreve `sale_value` direto (`app/calendar/routes.py:841-849`),
  sem passar por `event_ops`. Só responde pelo domínio direto do backend
  (`docs/decisoes/PARADA_REMOCAO_JINJA.md`, §O que ainda é Jinja hoje), mas é gêmeo vivo (B4).
- _(crítica de completude)_ **A duração pela agenda não tem teto**: `_duracao_do_evento`
  devolve as horas entre início e fim (`orcamento_evento_ops.py:140-145`) — 24 num evento de dia
  inteiro. No espelho: dos 147 eventos em que o valor antes do desconto bate com um total do
  orçamento, 7 têm horas de agenda diferentes da duração vendida; dos 23 em que não bate, 5 têm
  mais de 4h; e dos 61 eventos do Google com venda, 5 têm mais de 4h (3 de dia inteiro). E a
  criação sem `duracao` no corpo vale 1h em silêncio (`_parse_duracao`, `routes.py:3389-3390`).
- _(crítica de completude)_ **Corridas que já existem e passam a carregar BV**: a guarda 1:1 do
  orçamento na criação é consulta-depois-grava, sem trava (`app/api/agenda_write.py:866-877`); e
  a Planilha marca o BV pago pelo **id da linha** (`financeiro_write.py:159-161`), que muda toda
  vez que alguém salva o editor de Acréscimos (apaga e recria) — com a Planilha aberta desde
  antes, o clique responde 400 "Item não encontrado" até recarregar.
- _(crítica de completude)_ **O bundle em cache não manda `descricao`**: o editor atual monta
  cada linha só com tipo, valor, %, recebedor e `bv_pix: ""`
  (`ColecoesComerciaisPanel.tsx:47-54`, `:158`). Hoje isso não dói (nenhuma linha nasce em evento
  desde 30/07); com este item, "Outro" em R$ é a linha mais comum dos orçamentos (164 de 250) e
  o rótulo dela **é** a `descricao`.

### Textos que mentem (não copiar para a spec)

- `docs/04_GUIA_DE_DOMINIOS.md:247-249`: "Acréscimos tipados […] só têm implementação de ESCRITA
  no handler Jinja […] A API lê esses dados mas não os grava" — o `PUT` existe desde a 251
  (`agenda_write.py:1465`, commit `46fd077`, 20/08/2026; o editor React é que é da 253, commit
  `53da3a4`). Idem `docs/05_DIVIDA_TECNICA.md:351` e `:358`.
- `docs/02_MAPA_DE_PAGINAS_E_UX.md:503-504`: "acréscimos com marcação de BV seguem em leitura" —
  o painel é editável (`ColecoesComerciaisPanel.tsx:174-184`).
- `specs/103-fix-acrescimo-orcamento-final/spec.md` (cenário 4): o BV "é transportado ao evento,
  como especificado" — não é, desde a 152.
- `app/calendar/routes.py:3277-3278` e `ColecoesComerciaisPanel.tsx:146-149`, citados acima.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho desta rodada vai até 30/09 (orçamentos e eventos criados até 30/09). ~~Mesmo assim a
lista da D15 se **reconta em produção** — é o próprio script, em modo de teste, que a produz.~~
_(06/10, segunda rodada: a Q4 = A tirou a lista e o script)_ Antes do deploy se reconta em
produção, só leitura, a 3.7 — o BV em % gravado pela 273, que a B6 recalcula no primeiro
salvamento; a 3.3 fica como registro do passado que não se mexe.

**3.1 Orçamentos com BV: 35** (33 em %, todos de 10%; 2 em R$ fixo), de 10/07 a 25/09 — 14 em
julho, 10 em agosto, 11 em setembro, de 2.484 orçamentos. Dos 35: 10 com nota fiscal, **0
personalizados**, 2 com duração extra (os dois em %), 19 **sem `memoria`** gravada.

```sql
WITH bv AS (
  SELECT DISTINCT o.id FROM orcamento_history o,
    jsonb_array_elements(COALESCE((o.form_snapshot::jsonb)->'acrescimos','[]'::jsonb)) x
  WHERE x->>'tipo' = 'BV')
SELECT count(*) AS orc_com_bv,
  count(*) FILTER (WHERE (o.form_snapshot::jsonb->>'nota_fiscal') = 'true') AS com_nota,
  count(*) FILTER (WHERE (o.form_snapshot::jsonb->>'personalizado_ativo') = 'true') AS personalizado,
  count(*) FILTER (WHERE (o.form_snapshot::jsonb->>'duracao_custom')
                         NOT IN ('0','','1','2','3','4')) AS dur_extra,
  count(*) FILTER (WHERE (o.result_snapshot::jsonb)->'memoria' IS NULL
     OR jsonb_array_length((o.result_snapshot::jsonb)->'memoria') = 0) AS sem_memoria,
  min(o.created_at)::date, max(o.created_at)::date
FROM orcamento_history o JOIN bv ON bv.id = o.id;
```

Todas as linhas de acréscimo dos orçamentos (177 orçamentos têm alguma): Outro em R$ 164 · BV em
% 33 · Deslocamento/Logística em R$ 25 · Outro em % 24 · BV em R$ 2 · Taxa de urgência em R$ 2.

```sql
SELECT x->>'tipo' AS tipo, x->>'is_percent' AS pct, count(*) AS linhas, count(DISTINCT o.id) AS orcamentos
FROM orcamento_history o,
  jsonb_array_elements(COALESCE((o.form_snapshot::jsonb)->'acrescimos','[]'::jsonb)) x
GROUP BY 1, 2 ORDER BY 3 DESC;
```

**3.2 BV gravado em evento: 1 linha** em todo o banco — evento 403 (07/11/2026), R$ 827,80 em
valor fixo, criada em 03/07 pelo formulário antigo, com recebedor e sem PIX, `nao_pago`. A
comissão desse evento (R$ 186,26, paga) já saiu sobre venda − BV. Nenhum BV em % gravado em
evento; nenhum BV pago. As outras 4 linhas de `event_acrescimos` são de outros tipos, todas de
julho. **A última linha da tabela é de 30/07**: em agosto e setembro nenhum acréscimo nasceu em
evento, por nenhum caminho.

```sql
SELECT count(*) AS linhas, count(*) FILTER (WHERE is_bv) AS bv,
  count(*) FILTER (WHERE is_bv AND is_percent) AS bv_pct,
  count(*) FILTER (WHERE is_bv AND bv_payment_status = 'pago') AS bv_pago,
  sum(amount_brl) FILTER (WHERE is_bv) AS bv_total, max(created_at)::date AS ultima
FROM event_acrescimos;
```

**3.3 O passado que fica como está (Q4 = A), no espelho: 3 eventos, R$ 599,81 de BV que não
chegou ao evento** (pela Q1 = B; eram R$ 607,71 pela leitura antiga, o valor cheio do orçamento).
São os eventos vivos ligados a um orçamento com BV e sem linha de BV. A duração vendida sai do
"valor antes do desconto" do evento, que bate com um dos quatro totais do orçamento nos três.
~~Se essa lista ainda existe é a Q4, aberta.~~ _(06/10, segunda rodada)_ **Não há lista**: o dono
respondeu a Q4 = A ("não mexer no passado… todos do passado já foram pagos, mas não quero ter que
inputar agora"). Esses BVs foram pagos por fora do sistema e não se lançam; nenhum caminho do
desenho lhes põe linha de BV (os três têm venda desde a criação) e o alerta da B9 não acende neles
(criados e ligados antes do deploy). A tabela fica só como registro de quantos e de quanto.

| Evento | Data | Orçamento | BV no orçamento | Total da duração | Venda | BV cheio (o que o orçamento somou) | **BV pela Q1 = B** (cheio × venda ÷ total) | Regra de hoje daria | Comissão |
|---|---|---|---|---|---|---|---|---|---|
| 1218 `(SHOW) BELA + CINDERELA…` | 26/08 | 1277 | R$ 10,00 fixo | 8.945,00 (4h) | 8.497,75 | 10,00 | **9,50** | 10,00 | 212,44 paga |
| 1268 `(R&I) THANOS` | 19/09 | 2031 | 10% | 1.622,50 (2h) | 1.541,38 | 147,50 | **140,13** | 154,14 | 38,53 a pagar |
| 1236 `(R&I) ZENTAIS INFLAVEIS…` | 27/09 | 1462 | 10% | 4.952,33 (3h) | 4.952,00 | 450,21 | **450,18** | 495,20 | 123,80 paga |

O 1218 tem cara de engano de digitação (10 sem marcar "%") — ~~é o tipo de linha que a aprovação
do dono existe para pegar~~; pela Q1 = B o BV fixo também acompanha a venda (premissa 7). Efeito
na comissão (2,5%), pela Q1 = B, **se o BV entrasse**: o 1268 cairia de 38,53 para **35,03**
sozinho (linha `a_pagar`); no 1236 foram pagos R$ **11,25** a mais e no 1218 R$ **0,23** a mais
(linhas pagas, que o sistema não reescreve — e que ficam como foram pagas, Q3 = A). _(06/10: a
coluna "BV pela Q1 = B" e as três comissões foram recalculadas pela consulta abaixo, acrescida da
conta proporcional.)_ _(06/10, segunda rodada)_ Com a Q4 = A o BV não entra, e o que fica é
consequência aceita da resposta (premissa 36): a comissão a pagar do 1268 segue sobre a venda
inteira (R$ 38,53, conferido de novo no espelho), as pagas ficam como foram, e esses BVs não
entram na Planilha nem no custo da DRE de agosto e setembro pelo evento — se o pagamento por fora
não foi lançado como Gasto Extra, a DRE desses meses fica sem esse custo (no espelho, nenhum Gasto
Extra traz "BV", "indicação" ou "repasse" na descrição ou na observação, fora uma compra de
pedraria).

```sql
WITH acr AS (
  SELECT o.id AS orc, o.total_1h, o.total_2h, o.total_3h, o.total_4h,
    COALESCE((o.form_snapshot::jsonb->>'nota_fiscal') = 'true', false) AS nf,
    sum(CASE WHEN (x->>'is_percent')='true' THEN (x->>'value')::numeric ELSE 0 END) AS pct,
    sum(CASE WHEN (x->>'is_percent')='true' THEN 0 ELSE (x->>'value')::numeric END) AS fixo,
    sum(CASE WHEN x->>'tipo'='BV' AND (x->>'is_percent')='true'
             THEN (x->>'value')::numeric ELSE 0 END) AS bv_pct,
    sum(CASE WHEN x->>'tipo'='BV' AND (x->>'is_percent')<>'true'
             THEN (x->>'value')::numeric ELSE 0 END) AS bv_fixo
  FROM orcamento_history o,
    jsonb_array_elements(COALESCE(o.form_snapshot::jsonb->'acrescimos','[]'::jsonb)) x
  GROUP BY o.id HAVING bool_or(x->>'tipo'='BV')),
ev AS (
  SELECT e.id, e.start_at::date AS dia, e.cancelled_at IS NOT NULL AS canc,
    e.sale_value, e.sale_value_gross, acr.*,
    CASE e.sale_value_gross WHEN acr.total_1h THEN acr.total_1h WHEN acr.total_2h THEN acr.total_2h
      WHEN acr.total_3h THEN acr.total_3h WHEN acr.total_4h THEN acr.total_4h END AS total_dur
  FROM calendar_events e JOIN acr ON acr.orc = e.orcamento_history_id
  WHERE NOT EXISTS (SELECT 1 FROM event_acrescimos a WHERE a.event_id = e.id AND a.is_bv))
SELECT id, dia, canc, orc, bv_pct, bv_fixo, nf, sale_value, sale_value_gross, total_dur,
  round(round((total_dur * (CASE WHEN nf THEN 0.84 ELSE 1 END) - fixo) / (1 + pct/100), 2)
        * bv_pct / 100, 2) + bv_fixo AS bv_d2,
  round(sale_value * bv_pct / 100, 2) + bv_fixo AS bv_regra_velha,
  (SELECT string_agg(cp.status || ' ' || cp.amount, '; ')
     FROM commission_payments cp WHERE cp.event_id = ev.id) AS comissao
FROM ev ORDER BY dia;
-- 06/10 (Q1 = B): BV pela Q1 = B = round(bv_d2 * sale_value / total_dur, 2);
-- comissão nova = round((sale_value - BV pela Q1 = B) * 0.025, 2).
```

**3.4 ~~Suspeitos fora da lista:~~ 32 orçamentos com BV sem evento ligado.** A maioria é proposta
que não fechou (há versões repetidas da mesma proposta). 15 têm algum evento com venda no mesmo
dia; **1 casa também no valor**: evento 1203 `(R&I) ALICE + COELHO` (15/11/2026, venda
R$ 2.200,00 = total de 2h do orçamento 1666, BV 10% → R$ 200,00), criado sem vínculo. É o caso
da Q2: vincular um orçamento a evento que já tem venda hoje não leva o BV — e, pela resposta de
06/10 (Q2 = A), continua não levando: a tela alerta e a comercial lança o BV com o PIX (F4).
_(06/10, segunda rodada)_ Com a Q4 = A, ninguém os procura em lote: ficam como estão até a
comercial vincular um deles; o vínculo feito depois do deploy acende o alerta (B9).

```sql
WITH bv AS (
  SELECT DISTINCT o.id, o.event_date, o.total_1h, o.total_2h, o.total_3h, o.total_4h
  FROM orcamento_history o,
    jsonb_array_elements(COALESCE((o.form_snapshot::jsonb)->'acrescimos','[]'::jsonb)) x
  WHERE x->>'tipo' = 'BV'
    AND NOT EXISTS (SELECT 1 FROM calendar_events e WHERE e.orcamento_history_id = o.id))
SELECT bv.id AS orc, bv.event_date, e.id AS ev, e.sale_value, e.sale_value_gross,
       e.orcamento_history_id AS ev_orc
FROM bv JOIN calendar_events e ON e.start_at::date::text = bv.event_date
  AND e.title NOT LIKE '%ENSAIO%' AND e.sale_value IS NOT NULL
  AND (e.sale_value_gross IN (bv.total_1h, bv.total_2h, bv.total_3h, bv.total_4h)
    OR e.sale_value       IN (bv.total_1h, bv.total_2h, bv.total_3h, bv.total_4h))
ORDER BY bv.id;
```

(A segunda linha que essa consulta devolve — orçamento 2020 × evento 1268 — é uma versão anterior
da proposta do 2031, já ligado: ~~o script descarta~~ não é caso, porque o evento já tem
orçamento.)

**3.5 O desconto digitado no Novo evento é rotina**: dos 170 eventos ligados a orçamento (todos
criados na plataforma), **74 têm venda menor que o "valor antes do desconto"**; em 147 o valor
antes do desconto é exatamente um dos quatro totais do orçamento, e em 71 a venda final também.
Decide o tamanho da Q1 (dois dos três eventos de 3.3 têm 5% de desconto) e dá ~~ao script~~ _(à
B4, na criação sem `duracao` no corpo — o script saiu com a Q4 = A)_ um jeito confiável de saber
a duração vendida.

_(06/10, para a Q1 = B)_ A venda também sobe: **14 dos 170 têm venda maior que o "valor antes do
desconto"** (13 deles com o valor antes do desconto igual a um total do orçamento), de 0,4% a 3×
acima — o maior é um evento vendido pelo triplo do total de uma duração. Pela Q1 = B o BV sobe na
mesma proporção (premissa 30). Nenhum dos 170 tem a nota fiscal do evento diferente da do
orçamento, o que deixa a proporção sobre a venda igual à proporção sobre o preço antes da nota.
E a proporção quase dispensa a duração: dos 35 orçamentos com BV, **24 só têm acréscimos em %**
— neles o BV dividido pelo total é o mesmo em toda duração, e o BV do evento sai da venda sem
saber quantas horas foram vendidas; só nos **11 com alguma linha em R$** (2 deles com o próprio
BV em R$) a duração muda o número.

```sql
SELECT count(*) FILTER (WHERE e.with_invoice <> COALESCE((o.form_snapshot::jsonb->>'nota_fiscal')='true', false)) AS nota_difere,
  count(*) FILTER (WHERE e.sale_value > e.sale_value_gross) AS venda_acima,
  count(*) FILTER (WHERE e.sale_value > e.sale_value_gross
                     AND e.sale_value_gross IN (o.total_1h,o.total_2h,o.total_3h,o.total_4h)) AS acima_bruto_bate
FROM calendar_events e JOIN orcamento_history o ON o.id = e.orcamento_history_id;
WITH a AS (SELECT o.id, bool_or(x->>'tipo'='BV') AS tem_bv, bool_or((x->>'is_percent')<>'true') AS tem_fixo,
    bool_or(x->>'tipo'='BV' AND (x->>'is_percent')<>'true') AS bv_fixo
  FROM orcamento_history o, jsonb_array_elements(COALESCE((o.form_snapshot::jsonb)->'acrescimos','[]'::jsonb)) x
  GROUP BY o.id)
SELECT count(*) FILTER (WHERE tem_bv) AS com_bv, count(*) FILTER (WHERE tem_bv AND tem_fixo) AS com_linha_fixa,
  count(*) FILTER (WHERE tem_bv AND bv_fixo) AS bv_fixo, count(*) FILTER (WHERE tem_bv AND NOT tem_fixo) AS so_pct
FROM a;
```

```sql
SELECT count(*) AS ev_com_orc,
  count(*) FILTER (WHERE e.sale_value < e.sale_value_gross) AS com_desconto,
  count(*) FILTER (WHERE e.sale_value_gross IN (o.total_1h,o.total_2h,o.total_3h,o.total_4h)) AS bruto_bate,
  count(*) FILTER (WHERE e.sale_value       IN (o.total_1h,o.total_2h,o.total_3h,o.total_4h)) AS venda_bate
FROM calendar_events e JOIN orcamento_history o ON o.id = e.orcamento_history_id;
```

**3.6 A conta inversa bate com o que o orçamento mostrou.** Nos 15 orçamentos com BV em % que
têm `memoria`, o BV recalculado a partir do total gravado
(`(total × 0,84 se nota − fixos) ÷ (1 + soma dos %) × % do BV`) é **igual ao centavo** à linha
"Acréscimo: BV" da memória, em 1h e em 4h — inclusive nos 3 com outro acréscimo fixo junto
(R$ 1.000, R$ 5.000, R$ 17.300) e nos 4 com nota. É o que permite tratar os 19 sem memória.
**Em 2h também bate nos 15; em 3h, 4 dos 15 diferem em R$ 0,01** (orçamentos 1697, 1702, 2215 e
2357 — ex.: memória 1.107,62 × conta inversa 1.107,63): o valor exato cai em meio centavo e a
memória arredonda em `float` (`round(t * value / 100.0, 2)`, `quote_ops.py:348`, que dá ,62),
enquanto a conta inversa em `Decimal` com `ROUND_HALF_UP` dá ,63. Vale para a B1, para o
`valores_brl` da B2 (que copia a lista da memória) e para o cenário 6 do verify.

```sql
WITH o AS (SELECT id, total_1h, total_4h, form_snapshot::jsonb AS s, result_snapshot::jsonb AS r
           FROM orcamento_history),
ac AS (SELECT o.id,
    sum(CASE WHEN (x->>'is_percent')='true' THEN (x->>'value')::numeric ELSE 0 END) AS pct,
    sum(CASE WHEN (x->>'is_percent')='true' THEN 0 ELSE (x->>'value')::numeric END) AS fixo,
    max(CASE WHEN x->>'tipo'='BV' AND (x->>'is_percent')='true' THEN (x->>'value')::numeric END) AS bv_pct
  FROM o, jsonb_array_elements(COALESCE(o.s->'acrescimos','[]'::jsonb)) x GROUP BY o.id),
mem AS (SELECT o.id, m->'valores' AS v FROM o,
    jsonb_array_elements(COALESCE(o.r->'memoria','[]'::jsonb)) m
  WHERE m->>'label' LIKE 'Acréscimo: BV%')
SELECT ac.id, (mem.v->>0)::numeric AS mem_1h,
  round(round((o.total_1h * (CASE WHEN (o.s->>'nota_fiscal')='true' THEN 0.84 ELSE 1 END) - ac.fixo)
              / (1 + ac.pct/100), 2) * ac.bv_pct / 100, 2) AS inv_1h,
  (mem.v->>3)::numeric AS mem_4h,
  round(round((o.total_4h * (CASE WHEN (o.s->>'nota_fiscal')='true' THEN 0.84 ELSE 1 END) - ac.fixo)
              / (1 + ac.pct/100), 2) * ac.bv_pct / 100, 2) AS inv_4h
FROM ac JOIN o ON o.id = ac.id JOIN mem ON mem.id = ac.id
WHERE ac.bv_pct IS NOT NULL ORDER BY ac.id;
```

**3.7 O caminho da 273 com valores: zero uso no espelho** (nenhum `EventLog` "Vinculou/Reaplicou
o orçamento … valores de Nh aplicados"; só dois registros "Reaplicou o orçamento", sem valores, no
evento 1306, em 30/09 — e nenhum "Vinculou").
Logo, nenhum BV gravado na base errada. **Recontar em produção** (a 273 está lá desde 03/09 e o
uso do botão não chega ao espelho no mesmo dia):

```sql
SELECT event_id, created_at::date FROM event_logs
WHERE (message LIKE 'Vinculou o orçamento%' OR message LIKE 'Reaplicou o orçamento%')
  AND message LIKE '%valores de%';
SELECT a.event_id, a.value, a.amount_brl, a.bv_payment_status
FROM event_acrescimos a WHERE a.is_bv AND a.is_percent;
```

**3.8 O campo escalar "Acréscimo (R$)"**: 1 evento com valor (1172, R$ 8.630,00, criado em
24/07, sem linha em `event_acrescimos`); 1.109 snapshots com a chave legada `acrescimo_valor`, o
último de 01/07 (véspera da 099). Campo morto para as contas; fica fora deste item (seção 8).

```sql
SELECT id, created_at::date, sale_value, acrescimo_value FROM calendar_events WHERE acrescimo_value > 0;
SELECT count(*), max(created_at)::date FROM orcamento_history
WHERE (form_snapshot::jsonb) ? 'acrescimo_valor';
```

## 4. Desenho proposto

A ideia em uma frase: **o servidor passa a saber, sozinho, quanto o orçamento somou em reais na
duração vendida, leva esse valor à venda de verdade na mesma proporção (Q1 = B), e é esse valor
em reais — com quem recebe e o PIX, obrigatórios — que vira linha do evento** — nos caminhos em
que a venda vem do orçamento (Novo evento e "Vincular e aplicar" da 273~~, e o script do passado
se a Q4 o mantiver~~). Quando a venda é digitada à mão, o BV não entra sozinho: a tela alerta
(Q2 = A). O navegador só mostra.

O desenho abaixo aplica as respostas de 06/10 (Q1 = B, Q2 = A com alerta, Q3 = A, Q5 = B e a
regra nova do PIX). ~~A Q4 (BV do passado) segue aberta; onde muda o desenho, está dito.~~
_(conferência de 06/10)_ A venda que muda depois do BV não é mais pergunta: a Q1 = B já a responde
(B10). _(06/10, segunda rodada)_ **Q4 = A: o passado fica como está.** Nada no desenho põe BV em
evento cuja venda já existia antes do deploy: a criação só vale para evento novo, e o "Vincular e
aplicar" só grava em evento **sem venda** (`orcamento_evento_ops.py:290`) — a venda e o BV sendo
definidos agora, por clique da comercial, com o PIX (zero eventos ligados a orçamento sem venda
no espelho). O alerta da Q2 só acende em evento criado ou ligado a orçamento depois do deploy
(B9); não há script (B7 saiu).

### Backend

**B1 — Uma função só para "o que o orçamento somou"** (núcleo puro, em
`app/calendar/orcamento_evento_ops.py`, que já é "a fonte única de o que o orçamento diz e como
isso entra no evento", `:10-12`):

```
acrescimos_do_orcamento(entry: OrcamentoHistory, duracao: int) -> dict
  # {"total": Decimal,   # o total da duração que o orçamento cobrou (denominador da B3)
  #  "linhas": [{tipo, descricao, is_bv, percentual: Decimal | None, amount_brl: Decimal}]}
  # amount_brl = o valor CHEIO, o que o orçamento somou; a proporção da Q1 = B é da B3.
```

- Orçamento **personalizado** (`personalizado_ativo`) → lista vazia: o orçamento não somou nada
  (`quote_ops.py:384-387`). A tela avisa (F1).
- Duração de 1 a 4h: a conta usa `entry.total_Nh`. Acima de 4h: calcula-se o valor de 4h e a
  linha é multiplicada por `horas ÷ 4` — a mesma régua linear do orçamento
  (`quote_ops.py:370-372`) e do prefill (`routes.py:3176-3181`), que escala o total inteiro,
  linha fixa inclusive (premissa 7, revista pela Q1 = B: o BV é o que a calculadora somou).
  _(13/10, 3b-Q7)_ Essa régua vale só para orçamento salvo **antes da 3b** — é como ele cobrou.
  Depois da 3b, a calculadora soma o acréscimo manual uma vez, por cima do valor, e calcula o BV
  sobre o total já com ele; "linha de 4h × horas ÷ 4" deixa de ser o que o orçamento somou (na
  duração extra a linha reta vale só para a base). Para esses, o BV de uma duração que não está
  nas quatro colunas vem da função do servidor que a 3b cria (premissa 42 de lá: devolve
  `extra_por_horas` de 5 a 12h, a partir da chave nova `base_4h` do snapshot), não de "÷ 4 ×
  horas"; sem `base_4h` no snapshot (orçamento antigo), a régua linear. _(13/10, quarta rodada,
  3b-Q9 = B)_ Para o BV em **reais** de orçamento salvo depois da 3b, o BV cheio é o valor digitado
  em qualquer duração, a extra e as de fora das colunas inclusive (entra uma vez, não escala com as
  horas) — é o que o `valores_brl` e a função da premissa 42 de lá devolvem.
- _(06/10)_ A função também devolve o **total da duração** que usou (o denominador da B3). Com
  a 3b em produção, o denominador passa a ser o preço cheio da duração (`bruto_Nh`, que a 3b
  cria; ausente = `total_Nh`) — é o que o passo 6a da 3b chama de "BV cheio × total ÷ bruto".
- Se a linha do snapshot traz `valores_brl` (B2, orçamentos novos), é ele que vale.
- Senão (todo orçamento salvo até o deploy), a conta inversa, em `Decimal` com `ROUND_HALF_UP`:
  `líquido = total × 0,84` se o orçamento tem nota, senão `total`;
  `base = (líquido − soma dos fixos) ÷ (1 + soma dos % ÷ 100)`; linha em % = `base × % ÷ 100`;
  linha fixa = o valor digitado. Conferida ao centavo contra a memória de 15 orçamentos (3.6).
  _(13/10, 3b-Q7)_ A conta inversa reproduz a regra de **hoje** da calculadora (cada % sobre o
  mesmo total, sem os outros acréscimos), que é a que esses orçamentos cobraram; ela não se
  troca pela regra da 3b-Q7 — o BV do orçamento é "o que a calculadora somou" (Q1 = B). Dos 35
  orçamentos com BV no espelho, 9 têm outro acréscimo junto: neles o BV da regra nova seria
  maior, mas o que foi cobrado e combinado é o de hoje.
- No exemplo da D2: `1.309,52 × 0,84 = 1.100,00`; `÷ 1,10 = 1.000,00`; BV = **R$ 100,00**.
- _(crítica de completude)_ **Entradas ruins não viram linha**: total da duração zerado ou
  nulo, base ≤ 0 (fixos maiores que o líquido), valor ou percentual negativo, soma dos % ≤ −100
  → a linha (ou a lista) sai vazia, sem erro. Zero casos no espelho (250 linhas de acréscimo em
  177 orçamentos: nenhuma negativa, nenhum % ≥ 100, nenhum total zerado, nenhum orçamento com
  dois BVs) — é guarda, não regra.

**B2 — O orçamento novo passa a dizer o valor em reais.** `calculate_quote` já calcula os quatro
valores de cada acréscimo para a memória (`quote_ops.py:347-350`); a mesma lista entra em cada
linha de `snapshot["acrescimos"]` como `valores_brl: [1h, 2h, 3h, 4h]` (zeros no personalizado).
Chave nova, opcional, neutra quando ausente; `calculate_quote` reconstrói as linhas só com as
chaves que conhece (`:101-107`), então reabrir um orçamento antigo ou novo não muda nada. É o que
mantém este item de pé quando o 3b mudar a fórmula (desconto, dias): a função B1 lê o que o
orçamento escreveu, em vez de adivinhar a conta.

_(06/10, Q1 = B)_ **A conta do BV que acompanha mora aqui também.** Uma função pura em
`quote_ops.py` — `bv_que_acompanha(bv_cheio, venda, total)`, o nome provisório que o passo 6a da
3b já usa — devolve `round(bv_cheio × venda ÷ total, 2)` em `Decimal` com `ROUND_HALF_UP`
(`venda == total` → o BV cheio ao centavo; `total` zerado ou nulo → zero, sem erro). A 3a cria a
função (sobe primeiro) e a B3 a chama; a 3b a reusa na calculadora para mostrar o BV com o
desconto e no PIX à vista. Uma conta só, para o número que a calculadora mostra ser o que o
evento grava.

**B3 — Gravar em reais, uma vez só.** `gravar_acrescimos_do_orcamento(event, entry, duracao, *,
recebedor, pix)` (em `orcamento_evento_ops.py`, sem commit) substitui
`_criar_acrescimos_do_orcamento` (`routes.py:3273-3305`), que deixa de existir:

- Evento que **já tem** alguma linha em `event_acrescimos` não é tocado (devolve 0) — é o "nunca
  apaga nem rebaixa" da 273 e fecha a duplicação descrita na seção 2.
- _(revisão de negócio; motivo revisto em 06/10)_ Evento **cancelado** também não é tocado
  (devolve 0), por nenhum caminho. Pela 1b-Q2 (06/10), cancelado o evento o BV cai junto e, se
  sobrar multa contratual, sai **proporcional ao retido**, na data original do evento — conta do
  1b sobre a linha de BV que o evento já tinha, não BV novo. Hoje nada impede vincular um
  orçamento a evento cancelado (`set_event_orcamento` não olha `cancelled_at`; o 409 só chega com
  o 1b); sem esta guarda, um BV cheio cairia na Planilha de um cancelado.
- _(06/10, Q1 = B)_ **O valor acompanha a venda.** Para cada linha, `amount_brl =
  bv_que_acompanha(valor da B1, event.sale_value, total da duração da B1)` (B2). Venda igual ao
  total → o valor do orçamento ao centavo (é sempre o caso no "Vincular e aplicar", que grava a
  venda = total); com desconto, encolhe; venda acima do total, sobe (premissa 30). No 1268:
  R$ 147,50 × 1.541,38 ÷ 1.622,50 = **R$ 140,13**; no exemplo da D2 com os 5% do PIX à vista
  (R$ 1.244,04): **R$ 95,00**. O mesmo fator vale para as linhas que não são BV (são registro;
  assim a soma das linhas conversa com a venda), e para o BV em R$ fixo (premissa 7).
- Cada linha nasce como **valor fixo em reais**: `is_percent=False`, `value = amount_brl =` o
  valor acima. A origem fica na `descricao` ("10% no orçamento #2031"; com desconto, "10% no
  orçamento #2031, na proporção da venda"; para o tipo "Outro", a descrição digitada continua na
  frente). **Por quê**: gravado como percentual, o editor da aba Comercial recalcularia o BV a
  cada salvamento pela régua do BV digitado à mão (Q5 = B), sobre as linhas que o evento tiver
  naquele momento — conta que não enxerga os acréscimos e a duração do orçamento e pode dar
  outro número. Em reais, o que a B3 gravou só muda quando a própria venda muda — e aí acompanha
  na mesma proporção, enquanto não foi pago (B10).
- `is_bv` como hoje (`tipo == "BV"`); `bv_recipient` e `bv_pix` = os que quem chama recebeu —
  **obrigatórios** para haver BV (B8); `bv_payment_status = "nao_pago"`. A Planilha recebe o BV
  já com quem recebe e o PIX, sem o "falta PIX".
- Vão **todas** as linhas do orçamento, não só o BV (é a FR-003 da 099); as que não são BV são
  só registro — não mexem em comissão, lucro nem Planilha.
- _(conferência)_ **Não pode levantar erro.** Na criação a função roda **depois** do
  `insert_event` do Google (`_create_event_core`, `routes.py:3702`): exceção aqui deixa evento
  órfão no Google (o caso da 254). Logo: `descricao` cortada em 200 caracteres (`String(200)`),
  `tipo` em 40, e snapshot corrompido ou linha sem valor numérico → pula a linha, não estoura
  (`snapshot_do_orcamento` já devolve `{}`; o `json.loads` de `routes.py:3137` não tem `try`).
  No tipo "Outro" a origem acrescentada à `descricao` aparece no rótulo da tela (`display_label`).
- _(crítica de completude)_ **Duas pessoas ao mesmo tempo.** "Já tem linha? então não grava" é
  consulta-depois-grava: dois "Vincular e aplicar" ~~(ou o "Vincular e aplicar" e o script do
  passado)~~ no mesmo segundo gravariam o BV duas vezes, e a Planilha pagaria dois. Fora da criação (evento
  novo, ninguém mais o tem), a função relê o evento com `SELECT … FOR UPDATE` antes de olhar as
  linhas — o molde é `sumico_ops._bloquear_e_revalidar` (`sumico_ops.py:717-727`; sem
  `joinedload`, o `FOR UPDATE` não aceita outer join). Sem migration (um índice único não cabe:
  o evento pode ter várias linhas).
- _(crítica de completude)_ **Deixa rastro e diz por que não gravou.** A função devolve o que
  criou (quantas linhas, total de BV, duração usada e como foi deduzida) **ou** o motivo de não
  ter criado (`evento já tem acréscimos`, `evento cancelado`, `orçamento personalizado`,
  `duração não identificada`, `orçamento sem acréscimos`). Quem chama escreve o `EventLog`:
  hoje a criação só registra "Evento criado pela plataforma" (`routes.py:3767-3773`), e uma
  linha de dinheiro que nasce sozinha precisa de "BV do orçamento #N: R$ X (10%, 2h; na
  proporção da venda de R$ Y), para <quem recebe>" no histórico do evento — na criação e na 273
  (já vai na frase)~~ e no script do passado~~. O PIX não vai ao histórico (é dado de pagamento; o
  `EventLog` é lido por quem não vê o bloco comercial).

**B4 — Os dois caminhos em que a venda vem do orçamento chamam a mesma função.**

- Criação (`_create_event_row`, `routes.py:3361`): com `orcamento_history_id` e venda de verdade
  (não cortesia/permuta, não "Valor a definir"), chama `gravar_acrescimos_do_orcamento` com a
  `duracao` do corpo (`_parse_duracao`, `routes.py:3382-3395`), a venda que a comercial salvou
  (com ou sem desconto — Q1 = B) e o `bv_recipient`/`bv_pix` do corpo (B8). **A lista
  `acrescimos` do corpo passa a ser ignorada** — o servidor não aceita valor de BV vindo do
  navegador.
- 273 (`aplicar_valores_do_orcamento`, `orcamento_evento_ops.py:310-312`): chama a mesma função
  com a duração escolhida e o `bv_recipient`/`bv_pix` do corpo do `PATCH` (B8). A venda gravada
  ali é o total da duração, então o BV sai cheio. `_frase_relatorio` (`:252-270`) ganha "BV de
  R$ X para <quem recebe>" quando criou.
- _(06/10, Q2 = A com alerta)_ **Venda digitada à mão não leva o BV sozinha.** Nos dois casos
  da Q2 — vincular orçamento com BV a evento que **já tem venda** (`set_event_orcamento`,
  `:350-429`), e evento **já ligado** que nasceu "Valor a definir" e recebe o valor digitado
  depois (`update_event_comercial`, `app/calendar/event_ops.py:1087`; `_gravar_venda_da_edicao`,
  `:846`; o gêmeo Jinja `_handle_update_comercial`, `routes.py:841-849`) — **nenhuma linha é
  criada** (o que esses lugares ganham é só a B10, para o BV que já existe). No vínculo, o
  relatório ganha `acrescimos_ignorados = "evento já tem venda"` e a frase diz "o BV do
  orçamento não entra sozinho: lance-o em Acréscimos, com quem recebe e o PIX, e confira se o valor de venda é o
  total com o BV". Nos dois casos, o evento passa a carregar o alerta da F4 até ganhar uma linha
  de BV (`venda.bv_do_orcamento_pendente`, B9). É o que fecha o buraco da premissa 8 do jeito que
  o dono escolheu: pela atenção de quem digita, não por gravação automática. _(06/10, segunda
  rodada)_ Pela Q4 = A, alerta e pedido valem só para evento criado ou ligado a orçamento depois
  do deploy (o corte da B9): reaplicar o mesmo orçamento num evento do passado ("Reaplicou o
  orçamento", `orcamento_evento_ops.py:422`) registra o fato em `acrescimos_ignorados`, mas a frase
  não pede o lançamento do BV.
- _(crítica de completude)_ **"Venda de verdade" tem fonte única**: `not
  sem_valor_de_venda(event.sale_value)` e não cortesia/permuta (`event_ops.py:704-715`) — cobre
  também o R$ 0,01 simbólico dos eventos anteriores à 299, que conta como "sem venda".
- _(crítica de completude)_ **Dedução da duração, com teto.** Vale para ~~o script e para~~ a
  criação sem `duracao` no corpo (que hoje cairia em 1h calada): primeiro o valor antes
  do desconto igual a um dos quatro totais; senão as horas da agenda **só de 1 a 4h**, ou acima
  de 4h quando forem iguais ao `duracao_custom` do orçamento. Fora disso (evento de dia
  inteiro, janela de 8h para um show de 2h) **não grava** e o relatório diz "duração não
  identificada". A frase do relatório e o `EventLog` dizem a duração usada e como foi deduzida
  ("2h, pelo valor" / "3h, pelo horário"). _(06/10, Q1 = B)_ Com a proporção, a duração só muda
  o número nos orçamentos com alguma linha em R$ (11 dos 35 com BV, 3.5): nos só com %, o BV
  dividido pelo total é o mesmo em toda duração, e a B3 grava pela proporção sobre a venda sem
  precisar deduzir (não recusa por "duração não identificada"). O teto fica para os 11.
- _(crítica de completude; revisto em 06/10)_ **Gêmeo Jinja.** Com a Q2 = A, o terceiro lugar
  que grava a venda (`_handle_update_comercial`, `routes.py:841-849`) não chama a B3; continua
  gravando as linhas que o formulário Jinja mandar, pelo `substituir_acrescimos` (`:883`), agora
  com a exigência do PIX da B8 (recusa com `rollback` + flash). O alerta da F4 é só da tela
  React.
- _(crítica de completude)_ **Trocar ou desvincular o orçamento não mexe no BV.** Desvincular
  só solta o FK (`orcamento_evento_ops.py:382-390`); vincular outro orçamento encontra o evento
  com acréscimo e não grava. O BV do orçamento antigo fica, com a origem na `descricao`, e o
  relatório do novo vínculo diz "BV do orçamento #N não aplicado: o evento já tem acréscimos —
  confira em Acréscimos". É o "nunca apaga" da 273 (premissa 9).

**B5 — O prefill mostra o que vai acontecer.** `_build_orcamento_prefill` (`routes.py:3183-3201`)
ganha a chave `acrescimos_do_orcamento` (contrato abaixo). A chave antiga `acrescimos` (lista
crua) fica, para o bundle antigo e o gêmeo Jinja.

**B6 — O editor manual para de estragar o BV** (`comercial_ops.substituir_acrescimos`,
`comercial_ops.py:66-117`, usado pelo `PUT` e pelo gêmeo Jinja):

- `_serialize_acrescimos` (`agenda_read.py:531-546`) passa a devolver `descricao` e `bv_pix` — o
  bloco já só sai para Comercial, Financeiro e Superadmin (`:933`), que são quem digita o PIX.
- PIX vazio num BV cujo recebedor já tinha PIX **mantém** o PIX anterior; o status pago é
  resgatado pela chave `(recebedor, pix)` e, na falta, pelo recebedor quando só há um BV dele.
  Cobre o bundle antigo em cache, que ainda manda `bv_pix: ""`.
- _(06/10, Q5 = B)_ **BV digitado à mão em % é sobre o preço antes do BV e da nota** — "pega o
  valor do evento, aumenta 10%; esses 10% acima do valor normal são o BV". A conta inversa da B1
  passa a valer aqui, sobre as linhas do evento: `líquido = event.sale_value × 0,84` se
  `event.with_invoice`, senão a venda; ~~`base = (líquido − soma dos acréscimos fixos que não são
  BV) ÷ (1 + soma dos % ÷ 100)`~~ _(13/10: a base certa está logo abaixo, com os outros
  acréscimos dentro)_; BV = `base × % ÷ 100`, em `Decimal` com `ROUND_HALF_UP`. No
  exemplo da D2 (venda R$ 1.309,52 com nota, BV 10%): **R$ 100,00**, não R$ 130,95. A linha
  continua gravada como percentual (`is_percent = true`, `value` = o %, `amount_brl` = a conta)
  e é recalculada a cada salvamento, como hoje. Acréscimo que **não** é BV continua "% da venda"
  (é só registro). BV em reais continua aceito como está — _(13/10, quarta rodada)_ e fica, por
  decisão do dono (Q7 = B, abaixo).
  _(13/10, 3b-Q7)_ **Os outros acréscimos ficam dentro da base.** O dono: "O acréscimo adicionado
  manualmente é colocado por cima de tudo no valor. E o BV é calculado em cima de tudo isso." A
  régua acima tirava da base os acréscimos que não são BV (a regra de hoje da calculadora,
  `quote_ops.py:345-360`, em que cada % incide sobre o mesmo total); passa a ser `base = líquido ÷
  (1 + soma dos % de BV ÷ 100)` e BV = `base × % ÷ 100` — o preço com todos os outros
  acréscimos, antes do BV e da nota. No exemplo da D2 nada muda (R$ 100,00); com um "Outro" de
  R$ 300,00 junto, venda R$ 1.430,00 sem nota e BV 10%: **R$ 130,00** (10% de R$ 1.300,00), onde
  a régua anterior daria R$ 102,73. Hoje nenhum evento tem BV e outro acréscimo juntos (5 linhas
  no espelho: 1 BV em reais e 4 "Outro" em reais, em eventos diferentes), e nenhum BV em % —
  não há número a recontar. É a mesma regra que a 3b põe na calculadora; enquanto a 3b não sobe,
  a calculadora ainda soma o BV sem os outros acréscimos, mas o BV que vem do orçamento chega em
  reais (B3), então as duas réguas nunca se encontram no mesmo evento. ~~Se o BV pode continuar
  sendo digitado em reais é a **3b-Q9** (aberta; recomendada lá: só em %); a resposta de lá vale
  também para este editor (uma decisão, as duas telas) — até ela, fica como está.~~
  ~~_(conferência de 13/10)_ Se o BV lançado à mão no evento pode continuar em reais é a **Q7**
  daqui, aberta — a 3b-Q9 é só da calculadora e diz, ela mesma, que o BV da aba Comercial do
  evento "é do item 3a, não desta pergunta"; a Q7 recomenda seguir lá o que o dono responder na
  3b-Q9. Até a resposta, o BV em reais continua aceito como está.~~
  _(13/10, quarta rodada)_ **Q7 = B: o BV à mão aceita reais e %.** "Tanto em real quanto
  porcentagem." A caixa "%" continua por linha, também no tipo BV. **BV em reais**: entra como foi
  digitado — `is_percent = false`, `value = amount_brl` = o valor combinado com quem indicou, sem
  conta inversa nem régua (o número digitado já é o repasse) — e não é recalculado ao salvar; muda
  só quando a venda muda, na mesma proporção, enquanto está a pagar (B10, como o BV em reais que
  veio do orçamento: é a regra que o dono deu para a calculadora na 3b-Q9 = B, "encolhe com o
  desconto como o BV em %") — _(conferência da quarta rodada)_ ~~**isso é a Q8, aberta**; o desenho
  segue a recomendada (A, acompanha) até a resposta; pela B, fica no valor digitado e a B10 só
  avisa~~ _(sexta rodada)_ **Q8 = A**: acompanha, para baixo e para cima (premissa 38). **BV em %**: a régua desta B6, recalculada a cada salvamento. Com um
  BV em reais e um em % no mesmo evento (zero casos; nenhum orçamento do espelho tem dois BVs), o
  em reais **sai da base** do em %: `base = (líquido − soma dos BVs em reais) ÷ (1 + soma dos % de
  BV ÷ 100)` — os BVs não se veem, como na calculadora (plano 3b, passo 3b e premissa 41b). Quem
  recebe e o PIX são exigidos nos dois (B8). A linha de BV **nova** no editor nasce com o "%"
  marcado, como na calculadora (premissa 37); desmarcar dá o BV em reais. _Consequência em dado que já existe_:
  um BV em % gravado pelo caminho da 273 em produção (3.7; zero no espelho) passa ao valor certo
  no primeiro salvamento do editor ~~— o bloco 2 do script (B7) lista esses casos antes~~.
  _(06/10, segunda rodada: sem script, Q4 = A)_ Nada se corrige em lote: a linha só muda quando
  alguém salva os Acréscimos daquele evento depois do deploy; a recontagem da 3.7 em produção,
  antes do deploy, diz se o caso existe. _(conferência da segunda rodada)_ E só muda o BV ainda
  **a pagar**: um BV em % da 273 já pago ou no banco fica, ao salvar, no valor que foi pago —
  "não mexer no passado" (Q4 = A) e a regra da B10 e da premissa 20 (o pago não muda, é dinheiro
  que já saiu).
  _(conferência de 06/10)_ O BV diminui e a comissão devida sobe: a `a_pagar` acompanha; a já
  paga ficou paga a menos, e ~~pela exceção da 1b-Q3 paga-se a diferença (como, é a 1b-Q7)~~
  _(06/10, segunda rodada)_ esta entrega não a acerta: o sistema não reescreve comissão paga
  (`comissoes_ops.py:852-865`). Essa diferença nasce depois do deploy, quando alguém salva os
  Acréscimos — não é o pago a menos que já existia, que a 1b-Q7 deixou quieto. ~~Se ela é acertada
  no próximo repasse é a **1b-Q12**, aberta (ela cita o "BV que diminui" entre as causas); até a
  resposta, fica como foi paga.~~ _(13/10)_ **1b-Q12 = B**: daqui para frente essa diferença
  (a base da comissão subiu depois do repasse — a Q12 cita o "BV que diminui" entre as causas)
  entra no próximo repasse do vendedor, à vista na Planilha; a que desce não desconta. Quem faz
  é o **item próprio 1e**, logo depois da 1b — não esta entrega, que continua sem reescrever
  comissão paga. O 1e tem de passar por esta porta (o salvamento dos Acréscimos, com a comissão
  sincronizada na mesma requisição) e pela da B10. _(13/10, quarta rodada)_ O BV em reais lançado
  à mão (Q7 = B) não abre porta nova: ao ser lançado, a comissão `a_pagar` cai na mesma
  requisição, como no em %; depois, o valor dele só muda pela B10.
- `api_set_acrescimos` (`agenda_write.py:1498-1502`) sincroniza a comissão antes do commit, como
  o gêmeo Jinja já faz (`routes.py:955-956`).
- _(crítica de completude)_ **`descricao` ausente não apaga a descrição.** Item sem a **chave**
  `descricao` (o bundle em cache, que não a conhece) mantém a descrição da linha anterior de
  mesmo tipo e valor; chave presente e vazia apaga. Sem isso, o primeiro salvamento por um
  navegador com a versão antiga leva embora a origem ("10% no orçamento #2031") e o rótulo de
  toda linha "Outro". O resgate do status vale para os três estados (`no_banco` incluído).
- _(crítica de completude; a recusa passou a ser a do PIX em 06/10)_ **A recusa vem antes de
  apagar.** `substituir_acrescimos` apaga as linhas na primeira instrução (`comercial_ops.py:85`);
  a recusa da B8 (BV sem quem recebe ou sem PIX, depois de aplicada a regra "PIX vazio mantém o
  anterior") é validada **antes** do `delete`, e os dois adaptadores não comitam: a API devolve
  400 sem gravar nada, e o gêmeo Jinja — que a essa altura já escreveu venda e clientes na
  sessão (`routes.py:835-849`) — faz `rollback` antes do flash, para a recusa não salvar meia
  aba.
- _(crítica de completude)_ **Limites que ficam** (premissa 26): PIX não se apaga, só se troca
  (vazio = "mantém" — e, com a B8, apagar nem faria sentido); BV já pago continua editável, como
  hoje; o id da linha muda a cada salvamento (a Planilha aberta responde "Item não encontrado"
  até recarregar).

**B7 — ~~Script do passado (D15)~~ — saiu** _(06/10, segunda rodada: Q4 = A)_. O dono respondeu
"Não mexer no passado. Vamos tratar daqui para frente apenas. Todos do passado já foram pagos, mas
não quero ter que inputar agora." Não há lista nem script do BV do passado, e a D15 fica sem
efeito. Os BVs dos eventos que já estavam na agenda sem a linha (3.3: 3 no espelho, R$ 599,81)
**foram pagos por fora do sistema** e não se lançam; nenhum caminho do desenho os grava (a criação
só vale para evento novo; o "Vincular e aplicar" só grava em evento sem venda, e os três têm
venda), e o alerta da B9 não acende neles.

Saíram com o bloco: o `retroativo_bv.py` e os seus três blocos (os certos, o BV na base antiga da
273, os suspeitos), o `--execute` com a pergunta de quem recebe e o PIX no Shell, o rito da seção
10, o caminho 4 da B8, as premissas 23 e 35 e os cenários 28–30 e 41 do verify. O que um deles
cobria e continua valendo ficou no seu lugar: o BV na base antiga da 273 é recalculado pela B6
quando alguém salva os Acréscimos daquele evento (a 3.7 se reconta em produção antes do deploy);
os orçamentos com BV sem evento ligado (3.4) esperam o vínculo pela comercial, que acende o alerta
(B9); evento cancelado continua sem BV automático (B3, premissa 22). O número B7 fica vago, para
não mudar as referências a B8, B9 e B10 (o plano da 3b cita a B10).

**B8 — Quem recebe e PIX obrigatórios para pôr BV no evento** _(06/10, regra nova do dono)_. Uma
regra só, no núcleo, com a mesma mensagem em todo caminho: BV sem **quem recebe** ou sem **PIX**
(texto não vazio depois de `strip`, até 200 e 140 caracteres — os limites das colunas
`bv_recipient` e `bv_pix`, `app/models.py:1863-1864`) **não é gravado** e a gravação inteira é
recusada: "Este evento tem BV: informe quem recebe e o PIX, para o repasse ir à Planilha de
Pagamentos." Sem migration: as duas colunas existem, e a Planilha já as lista
(`_build_bv_items`, `financeiro/routes.py:870-901`) — com a regra, o "⚠ falta PIX" deixa de
nascer em BV novo. Os caminhos que põem BV no evento, todos cobertos:

1. **Novo evento a partir do orçamento** (`POST /api/events` e o gêmeo Jinja). Uma checagem nova
   no núcleo (`erros_do_bv_da_criacao(data)`, nome provisório, em `orcamento_evento_ops.py`)
   responde se a B3 vai gravar BV (orçamento com BV, não personalizado, venda de verdade, valor
   da B3 maior que zero) e, se vai, exige `bv_recipient` e `bv_pix` do corpo. Os dois adaptadores
   a chamam logo depois do `_validate_event_core` (`app/api/agenda_write.py:848`;
   `app/calendar/routes.py:4007`) — **antes do Google**, como toda validação da criação: recusar
   depois do `insert_event` deixaria evento órfão na Agenda (o caso da 254). A API devolve 400
   com `fields: {bv_recipient, bv_pix}`; o formulário Jinja não tem os campos e recusa com flash
   (premissa 33).
2. **"Vincular e aplicar" com valores** (`PATCH /api/events/<id>/orcamento` com
   `aplicar_valores_duracao`). A mesma pergunta ("a B3 vai gravar BV?") é feita depois das
   guardas da 301 e antes de `set_event_orcamento`; sem os dois campos no corpo → 400 com
   `fields`, nada gravado (nem vínculo, nem venda, nem equipe — a gravação é uma só).
3. **Editor de Acréscimos** (`PUT /api/events/<id>/acrescimos` e o gêmeo Jinja
   `_handle_update_comercial`, os dois por `substituir_acrescimos`). Cada linha com tipo BV é
   conferida **depois** da regra "PIX vazio mantém o anterior" (B6) e **antes** do `delete`; uma
   linha sem quem recebe ou sem PIX recusa a lista inteira (400 na API; `rollback` + flash no
   Jinja). Vale para BV em % (Q5 = B) e em reais, novo ou antigo — inclusive o BV que já existe
   sem PIX: ele fica como está até alguém salvar os acréscimos daquele evento (premissa 32).
4. ~~**O script do passado**, se a Q4 o mantiver: também exige os dois, perguntados no Shell para
   cada evento aprovado (B7; premissa 35).~~ _(06/10, segunda rodada)_ **Saiu com a B7** (Q4 = A):
   não há caminho em lote que ponha BV no evento; os três caminhos acima são todos.

Os caminhos em que a venda é digitada à mão não criam BV (Q2 = A), logo não têm o que exigir (a
B10 só regrava o valor do BV que o evento já tem): o BV entra pelo editor (caminho 3), com o PIX.
O que **não** muda: a Planilha (consultas, mês, item),
a marcação de pago e o auditor — passam só a receber o PIX preenchido.

**B9 — O alerta da Q2 = A, do lado do servidor.** O bloco `venda` de `GET /api/events/<id>`
(`app/api/agenda_read.py:933-964`) ganha `bv_do_orcamento_pendente`: `{"percentual": 10.0}` ou
`{"valor": 200.0}` quando o evento está ligado a orçamento com BV (não personalizado), tem venda
de verdade, **não tem nenhuma linha de BV**, não está cancelado e não é satélite; senão `null`.
Calculado no servidor (a tela não deduz) e entregue a quem tem `show_comercial` — Comercial,
Financeiro e Superadmin, os que editam acréscimos —, sem o id do orçamento (o Financeiro continua
sem receber o resumo do orçamento, regra da 301). Some sozinho quando a linha de BV nasce. ~~Com a
Q4 = A, um corte por data o mantém fora dos eventos do passado (ver Q4).~~ _(conferência de 06/10)_
O `valor` (BV em R$ no orçamento) e o que o botão "Lançar o BV" da F4 põe no editor saem na
proporção da venda (B1 + `bv_que_acompanha`, Q1 = B), não o BV cheio; o `percentual` já
acompanha por definição (régua da Q5 = B).

_(06/10, segunda rodada: Q4 = A)_ **Só em evento criado ou ligado a orçamento depois do deploy.**
Mais uma condição para o alerta: o evento nasceu depois do corte (`calendar_events.created_at`)
**ou** o orçamento que ele tem hoje foi ligado depois do corte. Só dois caminhos ligam orçamento a
evento: a criação (`app/calendar/routes.py:3356`), coberta pelo `created_at`, e
`set_event_orcamento` (`orcamento_evento_ops.py:396-397`), que sempre grava o `EventLog` "Vinculou
o orçamento #N (…)" (`:422-428`) — o vínculo depois do corte é esse `EventLog`, com o número do
orçamento atual e data a partir do corte. "Reaplicou o orçamento" (o mesmo, de novo) não é vínculo
novo; desvincular e vincular outra vez é. O corte é uma constante no núcleo
(`orcamento_evento_ops.py`) com o momento do deploy, escrita no último commit antes do merge e
comparada em UTC, o relógio das duas colunas (`_serialize_logs` lê o `EventLog` como UTC,
`app/api/agenda_read.py:218-219`; no espelho, o `EventLog` da criação e o `created_at` do evento
diferem em milissegundos). Corte adiantado só estende o alerta a evento criado ou ligado entre ele
e o deploy; atrasado esconderia o alerta de evento novo — por isso nunca depois do deploy. A
consulta ao `EventLog` só roda quando as outras condições já valem e o evento é anterior ao
corte. Os três eventos de 3.3 (criados e ligados antes) não acendem; o 1203 (3.4), se for ligado
ao orçamento 1666 depois do deploy, acende.

**B10 — Venda que muda depois do BV: o BV a pagar acompanha** _(06/10; revisto na conferência de
06/10 — era a Q6, aberta, com o desenho na opção "fica e a tela avisa"; a Q1 = B já a responde:
"se o valor total do orçamento mudar, o BV deve acompanhar proporcionalmente", e a leitura cita
o desconto do PIX, ~~que a 3b aplica também na edição do evento~~ que a comercial digita no
Valor de venda — 3b-Q2 = C, 13/10: sem botão nem automático)_. A B10 não depende de botão
nenhum: o PIX à vista digitado na edição é uma mudança de venda como outra, e o BV acompanha
pelos mesmos caminhos. Nos três lugares em que a venda
é regravada (`update_event_comercial`, `app/calendar/event_ops.py:1087`, e
`_gravar_venda_da_edicao`, `:846`, que já guardam a `venda_anterior`; e o gêmeo Jinja,
`routes.py:841-849`), quando a venda muda de um valor de verdade para outro e o evento tem BV
`nao_pago`, cada linha de BV `nao_pago` é regravada na mesma gravação: em reais — venha do
orçamento (B3) ou lançado à mão (_(13/10, quarta rodada)_ Q7 = B; a 3b-Q9 = B diz o mesmo do BV
em reais da calculadora: "encolhe com o desconto como o BV em %"; _(conferência da quarta
rodada)_ o lançado à mão é a **Q8** ~~, aberta — pela B, ele fica no valor digitado e só o aviso
sai~~ — _sexta rodada_: **A**, acompanha como o do orçamento) —,
`amount_brl = bv_que_acompanha(valor, venda nova, venda antiga)` (B2); em % (BV lançado à mão,
Q5 = B), pela régua da B6 sobre a venda nova. Escreve `EventLog` ("BV acompanhou a venda: de
R$ Z para R$ W — venda de R$ X para R$ Y, para <quem recebe>", sem o PIX) e sincroniza a comissão
(a `a_pagar` já acompanha a venda; agora sobre a venda menos o BV novo; _(06/10, segunda rodada)_
a paga não é reescrita, e ~~se a diferença passa a ser acertada quando a venda muda depois da
comissão paga é a **1b-Q12**, aberta, que nasceu da 1b-Q7~~ _(13/10, 1b-Q12 = B)_ quando a venda
sobe depois da comissão paga, a diferença entra no próximo repasse do vendedor pelo item próprio
**1e**; quando desce, ninguém devolve — nada disso é código desta entrega). A tela diz o que mudou:
o `PATCH …/comercial` devolve o evento completo (`agenda_write.py:1170`) e ganha a chave opcional
`aviso_bv` ("O BV acompanhou a venda: de R$ Z para R$ W. Confira o BV e o valor total com BV."),
e o `PATCH /api/events/<id>` já devolve `warnings` (`:1044`) e o aviso entra lá. Não mudam
sozinhos: BV **pago ou no banco** (dinheiro que já saiu — premissa 20); e a ida da venda para
"Valor a definir" ou cortesia/permuta (a linha fica como está) e a volta dela a um valor (a
resposta traz o aviso "confira o BV", porque a venda sobre a qual o BV foi calculado não está
guardada). O cancelamento, do evento inteiro ou de um dia, não passa por aqui: pela 1b-Q1 e a
1b-Q2 o BV cai junto ou sai proporcional ao retido, e isso é da 1b. _(06/10, segunda rodada)_ A
multa ao elenco do cancelamento em cima da hora não mexe no BV (1b-Q10 = A: o BV segue só a
proporção do retido; a multa é custo na DRE e pagamento na Planilha), e cancelar só o 1º dia leva
a venda e o BV para o próximo dia que fica (1b-Q5 = B) — as duas são da 1b, nada muda aqui.

### Contratos (tudo novo é opcional no TypeScript e neutro quando ausente)

**`GET /api/events/new/prefill?orcamento_id=N`** — RBAC `_CAN_CREATE` (Comercial, Superadmin);
os outros recebem 403 `Sem permissão`, como hoje (`app/api/agenda.py:191-192`). Chave nova:

```json
"acrescimos_do_orcamento": {
  "personalizado": false,
  "linhas": [
    {"tipo": "BV", "descricao": "", "is_bv": true, "percentual": 10.0,
     "valores_brl": {"1": 127.0, "2": 147.5, "3": 157.0, "4": 166.0, "custom": null}}
  ]
}
```

`custom` só vem preenchido quando o orçamento tem duração extra; para outra duração acima de 4h a
tela diz "calculado ao salvar" (nenhuma conta de dinheiro no navegador). _(06/10)_ Os
`valores_brl` são o BV **cheio**; com a venda diferente do total, o número que o evento grava é o
da B3 (proporcional), que a tela anuncia como "acompanha a venda — calculado ao salvar" (F1). A
mesma chave diz à tela se o BV vai nascer, logo se pede quem recebe e o PIX (F1, F3).

**`POST /api/events`** — RBAC `_can_create_event` (403). `acrescimos` é aceito e **ignorado**.
_(06/10)_ Corpo ganha `bv_recipient` e `bv_pix` (texto, opcionais no TypeScript): **obrigatórios
quando a B3 vai gravar BV** (B8, caminho 1) — sem eles, 400 `Corrija os campos destacados` com
`fields.bv_recipient`/`fields.bv_pix`, antes do Google, e nada é criado. Com `orcamento_history_id`
e venda, o evento nasce com as linhas da B3 (BV na proporção da venda, com quem recebe e o PIX) e
a resposta (o evento completo) já as traz em `acrescimos`. Bundle antigo, que não manda os dois
campos, leva o 400 ao criar de orçamento com BV (premissa 34).

**`PATCH /api/events/<id>/orcamento`** — RBAC e recusas inalterados (`_can_manage_sale`, 403;
404; satélite 409; as regras de autoria da 301). _(06/10)_ Corpo ganha `bv_recipient` e `bv_pix`,
obrigatórios quando `aplicar_valores_duracao` vai gravar BV (B8, caminho 2): sem eles, 400 com
`fields`, nada gravado. `relatorio_orcamento` ganha `acrescimos_criados` (inteiro) e `bv_total`
(número), e a `frase` os menciona. `venda.orcamento` (o resumo dos chips, `resumo_do_orcamento`,
`orcamento_evento_ops.py:70-100`) ganha `bv: {"percentual": 10.0} | {"valor": 200.0} | null` para o
chip "BV 10%". _(crítica de completude)_ E `relatorio_orcamento.acrescimos_ignorados` (texto ou
ausente), no molde de `valores_ignorados` (`orcamento_evento_ops.py:412-419`): o motivo que a B3
devolve quando o orçamento tem acréscimo e nada foi gravado — com a Q2 = A, inclusive "evento já
tem venda" no vínculo sem valores (B4). `PATCH /api/events/<id>/comercial` e `PATCH
/api/events/<id>` **não criam BV** (Q2 = A); quando a venda muda, regravam o valor do BV
`nao_pago` que o evento já tem (B10, pela Q1 = B) e dizem o que mudou: `aviso_bv` (texto,
opcional) no primeiro, uma linha a mais em `warnings` no segundo; o evento devolvido já traz os
`acrescimos` com o valor novo.

**`GET /api/events/<id>`** — cada item de `acrescimos` ganha `descricao` e `bv_pix` (strings ou
`null`). _(06/10)_ O bloco `venda` ganha `bv_do_orcamento_pendente` (B9; _(segunda rodada)_
`null` em evento criado e ligado ao orçamento antes do deploy — Q4 = A). Quem não tem
`show_comercial` continua não recebendo nenhum dos dois blocos.

**`PUT /api/events/<id>/acrescimos`** — RBAC `_can_manage_sale` (403), 404, satélite 409, corpo
igual. Muda o comportamento descrito na B6 e, _(06/10)_, recusa com 400 a lista em que um BV fica
sem quem recebe ou sem PIX (B8, caminho 3), sem apagar nada. _(13/10, quarta rodada, Q7 = B)_ O
BV continua aceitando `is_percent` verdadeiro ou falso — nada de recusa nova.

### Frontend interno

**F1 — Novo evento** (`EventCreatePage.tsx`, `ValoresBlock.tsx`): continua mandando
`acrescimos: []` (ver "O que não fazer"). Abaixo dos valores, quando o orçamento tem acréscimos,
um quadro na duração selecionada: "**BV · 10% → R$ 147,50** no total de R$ 1.622,50 (2h) —
repasse a quem indicou; não entra na comissão." _(06/10)_ Mudanças das respostas:

- **Q1 = B** — com o valor de venda diferente do total da duração, a linha passa a dizer "O
  valor de venda é diferente do total do orçamento: o BV acompanha na mesma proporção (calculado
  ao salvar). Confira o BV e o valor total com BV." — é o pedido de atenção da Q2 também aqui,
  onde a comercial dá o desconto.
- **Regra do PIX** — quando o BV vai nascer (há linha de BV, a venda é de verdade, o orçamento
  não é personalizado), o quadro ganha dois campos **obrigatórios**, "Quem recebe o BV" e "PIX
  de quem recebe", que vão no corpo como `bv_recipient` e `bv_pix`. O botão de criar não sai sem
  eles (a tela diz por quê), e o 400 do servidor com `fields` cai nos mesmos campos. A frase
  "Informe quem recebe e o PIX na aba Comercial depois de salvar" sai — é o que a regra nova
  proíbe.
- Com cortesia/permuta ou "Valor a definir" o quadro diz "Sem valor de venda, o BV não entra
  agora: quando o valor for digitado, a aba Comercial vai pedir que o BV seja lançado em
  Acréscimos" (Q2 = A), e os dois campos somem. Orçamento personalizado com BV na lista:
  "Orçamento personalizado: o BV não foi somado ao preço. Se houver repasse, lance em Acréscimos
  na aba Comercial, com quem recebe e o PIX."

**F2 — Aba Comercial, painel Acréscimos** (`ColecoesComerciaisPanel.tsx`): o editor carrega e
devolve `descricao` e `bv_pix`; a origem ("10% no orçamento #2031") aparece sob a linha.
_(06/10)_ **Q5 = B**: a caixa continua para o BV, com o rótulo "% do preço antes do BV e da
nota" quando o tipo é BV ("% da venda" nos outros), e a ajuda (`:146-149`) passa a dizer a regra:
"BV em %: calculado sobre o preço antes do BV e da nota (ex.: venda de R$ 1.309,52 com nota, 10%
→ R$ 100,00). Outros acréscimos em %: sobre a venda atual." _(13/10, 3b-Q7)_ O rótulo e a ajuda
dizem que os outros acréscimos entram na base: "% do preço com os outros acréscimos, antes do BV
e da nota", e o exemplo da ajuda ganha a segunda linha "com um acréscimo de R$ 300,00 junto,
venda de R$ 1.430,00 sem nota, 10% → R$ 130,00". ~~_(conferência de 13/10)_ O tipo BV continua
aceitando valor em reais até a resposta da **Q7**.~~ _(13/10, quarta rodada, Q7 = B)_ O tipo BV
aceita % e reais: a linha de BV **nova** (e a que troca de tipo para BV) nasce com o "%" marcado,
como na calculadora (premissa 37), e desmarcar dá o BV em reais; a linha que já existe abre como
está. A ajuda ganha a frase "BV em reais: o valor combinado com quem indicou, gravado como
digitado; se a venda mudar depois, acompanha na mesma proporção enquanto não for pago" — _(conferência
da quarta rodada)_ a segunda metade é a Q8 = A ~~; pela B, "não muda sozinho se a venda mudar"~~ (_sexta rodada_: respondida A — a frase fica). **Regra do PIX**: "Quem recebe" e
"Chave PIX" ficam marcados como obrigatórios nas linhas de BV, e o 400 do servidor aparece na
linha.

**F3 — Aba Comercial, painel Orçamento** (`ComercialSection.tsx:517`, `:543-763`): chip "BV 10%"
quando o orçamento tem BV; a frase do relatório mostra "BV de R$ X para <quem recebe>".
_(06/10)_ No "Vincular e aplicar" (`:678-707`), quando uma duração é escolhida e o orçamento tem
BV (a tela lê o `acrescimos_do_orcamento` do prefill; se não conseguir, vale o 400 com `fields`
do servidor), aparecem "BV · 10% → R$ X" e os dois campos obrigatórios, enviados como
`bv_recipient`/`bv_pix` no corpo (`lib/eventInline.ts:143`). Vincular **sem** valores a evento
que já tem venda (Q2 = A): a frase diz que o BV não entrou e por quê (B4), e o alerta da F4
aparece.

**F4 — O alerta da Q2 = A** _(06/10)_. Quando o evento traz `venda.bv_do_orcamento_pendente`
(B9 — _(segunda rodada)_ só em evento criado ou ligado a orçamento depois do deploy, Q4 = A; a
tela não decide isso, só mostra o que o servidor manda), a aba Comercial mostra, no topo do
painel Acréscimos e sob o valor de venda do formulário
dos valores (`VendaForm`, `ComercialSection.tsx:185`, o mesmo que o "Pôr o valor" da Home abre),
um aviso em destaque, não um erro:

> **Este evento tem BV no orçamento (10%).** O BV não entra sozinho quando o valor de venda é
> digitado. Lance o BV em Acréscimos — tipo BV, em % (sobre o preço com os outros acréscimos,
> antes do BV e da nota) ou em reais — com quem recebe e o PIX, e confira com atenção se o valor
> de venda é o total **com** o BV.

_(13/10, 3b-Q7)_ O texto do aviso acompanha a régua da B6 ("com os outros acréscimos"). ~~O "ou em
reais" segue enquanto a calculadora aceitar BV em reais (3b-Q9, aberta; B6).~~ ~~_(conferência de
13/10)_ O "ou em reais" segue até a resposta da **Q7** daqui (o BV em reais no evento; B6).~~
_(13/10, quarta rodada)_ O "ou em reais" fica: a Q7 saiu B (o BV à mão aceita reais e %), e a
3b-Q9 = B mantém o BV em reais também na calculadora.

O botão "Lançar o BV" abre o editor de Acréscimos já com uma linha BV com o % do orçamento (ou o
valor, já na proporção da venda — Q1 = B, B9), e quem recebe e PIX em branco — a comercial confere e salva; nada é gravado sem o
clique. O aviso some quando o evento ganha linha de BV. Na edição completa do evento
(`EventEditPage.tsx`, que lê o mesmo payload, `:74`) o mesmo aviso fica sob o `ValoresBlock`.

_(crítica de completude)_ **Três detalhes de tela que faltavam.** F2: _(06/10, Q5 = B)_ um BV em
% que já exista (o caminho da 273 em produção, 3.7) abre no editor como está e, ao salvar, é
recalculado pela régua nova (B6) — _(conferência da segunda rodada)_ se ainda está a pagar; o
pago ou no banco fica no valor pago (Q4 = A). F3: quando a B3 grava ou
deixa de gravar, a frase diz o valor, a duração usada e, se o evento é de mês anterior ao
corrente, em que mês o BV cai ("BV de R$ 200,00 aplicado (2h, pelo valor) — entra na Planilha
de 08/2026"); e diz o efeito para quem vendeu: "a comissão passa a ser sobre a venda menos o
BV" — a tela de Comissões não mostra a base, e sem a frase a vendedora vê a comissão menor que
a taxa × venda sem saber por quê. Estados de erro e vazio: o quadro da F1 não aparece quando o
prefill vem sem a chave (backend antigo) ou com `linhas: []`; falha do prefill não bloqueia o
Novo evento (como hoje).

### Quem vê, quem edita e gêmeos Jinja _(crítica de completude)_

| Papel | Vê BV, origem e PIX | Edita acréscimos | Marca BV pago | Vê o quadro no Novo evento (e digita quem recebe e PIX) | Vê o alerta da F4 |
|---|---|---|---|---|---|
| Superadmin | sim | sim | sim | sim | sim |
| Comercial | sim (o PIX passa a ir no payload do evento — B6) | sim | não (403) | sim | sim |
| Financeiro | sim (sem o chip do orçamento: não tem o módulo) | sim | sim | não (403 no prefill) | sim (sem o id do orçamento — B9) |
| Casting, Figurino, Ensaio, Marketing, Artista 3D, Revendedor EducaManto | não (bloco ausente) | não (403) | não (403) | não (403) | não |
| Talento no portal, público | não (nenhum endpoint de portal ou público serializa acréscimo) | — | — | — | — |

O Superadmin vendo "como Casting" não recebe o bloco (as flags de leitura passam pela
impersonação, `agenda_read.py:155-172`); a escrita continua aceitando o comando dele, como hoje.
_(06/10, Q2 = A)_ Digitar a venda (`PATCH …/comercial`, `PATCH /api/events/<id>`) não cria BV;
o BV nasce só pela criação, pelo "Vincular e aplicar" (que tem a guarda de autoria da 301) e pelo
editor de Acréscimos (`_can_manage_sale`), sempre com quem recebe e o PIX (B8). _(conferência de
06/10)_ Os dois endpoints da venda passam a regravar o valor do BV a pagar que já existe (B10) —
sem poder novo: são de Comercial e Superadmin (`_can_create_event()`, `agenda_write.py:983` e
`:1123`), que já editam os acréscimos. O PIX de quem recebe só circula entre os três papéis que
já o digitavam.

**O que tem de ficar igual nos gêmeos Jinja** (vivos só pelo domínio direto do backend): a
criação (`routes.py:4035`) usa o mesmo `_create_event_core`, logo a mesma B3, e o
`acrescimos_json` do formulário passa a ser ignorado; _(06/10)_ a checagem do PIX da B8 roda nos
dois adaptadores da criação, e o formulário Jinja, sem os campos, recusa com flash a criação de
orçamento com BV (premissa 33); o `_handle_update_comercial` usa o mesmo `substituir_acrescimos`
(B6, com a recusa do PIX em `rollback` + flash), com a Q2 = A não chama a B3, e regrava o BV a
pagar quando a venda muda (B10, como a API); a Planilha Jinja
(`financeiro/routes.py:1042-1052`, `:1178-1185`) e o detalhe Jinja (`routes.py:1750-1755`) não
mudam — leem a mesma linha.

### Portal ou público

Nada. O BV nunca aparece para cliente nem elenco (FR-004 da 099). _(crítica de completude)_
Logo o Princípio X (mobile) não se aplica: as três telas tocadas são do app interno; a
conferência de tela é em desktop.

### Docs

`docs/03` (entrada 099b + índice) · `docs/04_GUIA_DE_DOMINIOS.md:247-249` (corrigir: a API
grava; e a regra "acréscimo do orçamento chega em reais") · `docs/02_MAPA_DE_PAGINAS_E_UX.md`
(`:371`, `:503-504`; _(06/10)_ e os campos obrigatórios de quem recebe e PIX no Novo evento e no
"Vincular e aplicar", e o alerta da F4) · `docs/01` (contrato do prefill, do `PUT` e do item de `acrescimos`) ·
`docs/05` (riscar `:351`/`:358` no que toca acréscimos; manter `:259` — o escalar
`acrescimo_value` continua dívida).

_(crítica de completude)_ Faltava dizer: **`docs/05` ganha cinco dívidas novas**, com o fato —
BV de evento que vira satélite (premissa 21), BV não prende o evento na exclusão (premissa 24),
lucro sem BV no painel Financeiro (premissa 25), o id do BV que muda a cada salvamento do
editor (premissa 26; o 1b conta com esse id) e a guarda 1:1 da criação sem trava (premissa 27).
**`docs/04`** ganha, além da correção de
`:247-249`, a invariante nova ("acréscimo que vem do orçamento chega ao evento em reais, na
proporção da venda, e não é recalculado"; "BV digitado à mão em % é sobre o preço antes do BV e
da nota" — Q5 = B, _(13/10)_ "com os outros acréscimos dentro da base" — 3b-Q7; _(13/10, quarta
rodada)_ "BV lançado à mão aceita reais (o valor combinado, gravado como digitado) ou %; o em reais
fica fora da base do em %" — Q7 = B; _(06/10)_ "BV só entra no evento com quem recebe e o PIX" — regra do PIX; e
"o BV a pagar acompanha a venda que muda depois, na mesma proporção; o pago não muda" — B10, pela
Q1 = B; _(conferência da quarta rodada)_ o em reais lançado à mão também — Q8 = A, sexta rodada) e o status
`no_banco` do BV.
**`docs/00`** e a tabela de gates do `docs/01` §4.3 não mudam (nenhuma rota nem papel novo); o
`docs/01` registra os campos novos de `POST /api/events` e `PATCH …/orcamento`, a recusa do `PUT`
e a chave `venda.bv_do_orcamento_pendente` (e o `aviso_bv` do `PATCH …/comercial`, B10). O
texto que mente em `specs/103` não se corrige (spec entregue é histórico): a entrada da 099b no `docs/03`
registra que o cenário 4 da 103 nunca valeu no React. O `.claude/skills/financeiro/SKILL.md:61`
descreve a tabela sem citar base de cálculo — fica como está.

_(06/10, segunda rodada)_ A entrada do `docs/03` registra também a Q4 = A — sem retroativo do BV
(os BVs de antes do deploy foram pagos por fora do sistema; a D15 ficou sem efeito) — e o corte
do alerta; o `docs/01` diz que `venda.bv_do_orcamento_pendente` só vem em evento criado ou ligado
a orçamento depois do deploy.

### O que reusar (Princípio I)

- `snapshot_do_orcamento`, `_duracao_do_evento`, `DURACOES_TABELA`, `set_event_orcamento` e o
  `sincronizar_comissao` injetado (`orcamento_evento_ops.py:54`, `:140`, `:41`, `:350`).
- `_event_bv_total`, `_sync_commission_payment`, `_build_bv_items` e as duas consultas da
  Planilha — **sem alteração**: basta a linha existir com o `amount_brl` certo e, _(06/10)_,
  com quem recebe e o PIX, que o item da Planilha já mostra.
- _(06/10)_ O envelope de erro por campo que a criação já usa (`json_error("Corrija os campos
  destacados", 400, fields=…)`, `agenda_write.py:850`) para a recusa do PIX, e as colunas
  `bv_recipient`/`bv_pix` que já existem — nada de campo novo no banco.
- O molde do verify (`verify_273.py`, que já monta orçamento e evento com Google dublado).
  _(06/10, segunda rodada: saiu o molde do script, `backfill_data_da_venda.py` — o script saiu
  com a Q4 = A.)_

### O que NÃO fazer e por quê

- **Não mandar a lista do navegador para o servidor gravar.** Backend e frontend sobem separados:
  bundle novo falando com backend antigo gravaria R$ 130,95; e valor de repasse não se aceita do
  cliente. Mantendo `acrescimos: []`, qualquer combinação de versões fica certa, neutra ou —
  _(06/10)_ só no bundle antigo criando de orçamento com BV — recusada com a mensagem do PIX
  (premissa 34).
- **Não recalcular o orçamento** com `calculate_quote`: a tabela de preços muda; o que vale é o
  total congelado (`docs/00_MAPA_DO_SISTEMA.md:203-205`).
- **Não filtrar BV de cancelado na Planilha** (fato 4) — é do 1b.
- **Não mexer no escalar `acrescimo_value`** nem no campo "Acréscimo (R$)" do Novo evento.
- **Não guardar recebedor/PIX no orçamento** — mudaria o snapshot; o item 6a traz "Quem indicou?".
  _(06/10)_ A regra do dono pede o PIX "ao colocar na agenda", e é no evento que ele é exigido.
- _(06/10)_ **Não aceitar "sem PIX ainda" nem pendência**: a regra é obrigatória (premissa 31).
- _(06/10)_ **Não criar BV sozinho quando a venda é digitada** (Q2 = A): só o alerta. (O BV que o
  evento já tem acompanha a venda nova — B10; isso não é criar.)
- **Não reescrever comissão paga** nem criar estorno aqui (Q3 = A: "deixa como está os do
  passado").
- _(06/10, segunda rodada)_ **Não lançar, listar nem lembrar o BV do passado** (Q4 = A): nem
  script, nem lista, nem alerta nos eventos criados e ligados ao orçamento antes do deploy — "não
  mexer no passado… todos do passado já foram pagos, mas não quero ter que inputar agora".
- **Não "limpar" o Jinja**: o `acrescimos_json` do `event_create.html` fica, ignorado.
- **Sem migration**: a origem cabe em `descricao`; nada de coluna "veio do orçamento".

## 5. Arquivos a tocar

**Backend**

- `app/calendar/orcamento_evento_ops.py` — B1 e B3 (funções novas; a B3 com a proporção da
  Q1 = B e quem recebe/PIX), B4 (criação e 273; com a Q2 = A, o vínculo em evento com venda só
  ganha o motivo em `acrescimos_ignorados`), a checagem da B8 (`erros_do_bv_da_criacao` e a do
  "Vincular e aplicar"), `_frase_relatorio`, `resumo_do_orcamento` (chave `bv`); _(06/10, segunda
  rodada)_ o corte da B9 — a constante com o momento do deploy e a pergunta "criado ou ligado
  depois do corte?", que a B9 e a frase do vínculo (B4) usam.
- `app/calendar/event_ops.py` — _(06/10)_ o que era da Q2 = B (gravar o BV na passagem "sem
  venda → com venda") **saiu**; fica só a B10 (pela Q1 = B; era a Q6): `update_event_comercial`
  (`:1087`) e `_gravar_venda_da_edicao` (`:846`) regravam o BV `nao_pago` quando a venda muda,
  escrevem o `EventLog` e devolvem o aviso.
- `app/calendar/routes.py` — `_create_event_row` chama a função nova (`:3361`) com quem recebe e
  PIX; `_criar_acrescimos_do_orcamento` sai (`:3273-3305`); `_build_orcamento_prefill` ganha a
  chave (`:3183-3201`); a criação Jinja chama a checagem da B8 depois do `_validate_event_core`
  (`:4007`). _(crítica de completude)_ No mesmo arquivo: o `EventLog` da criação (`:3767-3773`)
  ganha o rastro do BV; e o gêmeo Jinja `_handle_update_comercial` (`:811-957`) trata a recusa
  do PIX com `rollback` + flash (com a Q2 = A, não chama a B3) e regrava o BV a pagar quando a
  venda muda (B10).
- `app/orcamento/quote_ops.py` — B2 (`valores_brl` no snapshot), `bv_que_acompanha` (a conta da
  Q1 = B, que a 3b reusa) e a constante do divisor da nota (hoje literal em `:364`), para a B1
  não repetir o 0,84.
- `app/calendar/comercial_ops.py` — B6 (PIX e status preservados; BV em % sobre o preço antes do
  BV e da nota — Q5 = B —, com os outros acréscimos dentro da base — 3b-Q7, 13/10 — e, pela Q7 = B
  da quarta rodada, o BV em reais gravado como digitado e fora dessa base) e a recusa da B8 antes
  do `delete`.
- `app/api/agenda_read.py` — `_serialize_acrescimos` com `descricao` e `bv_pix`;
  `venda.bv_do_orcamento_pendente` (B9).
- `app/api/agenda_write.py` — `_build_create_event_data` (`:779-818`) lê `bv_recipient` e
  `bv_pix` e a docstring diz que `acrescimos` é ignorado; `api_create_event` chama a checagem da
  B8 depois do `_validate_event_core` (`:848`), antes do Google; `api_set_event_orcamento`
  (`:1231`) lê os dois campos e chama a checagem antes de `set_event_orcamento`;
  `api_set_acrescimos` sincroniza a comissão e devolve o 400 da B8; `api_update_event_comercial`
  junta o `aviso_bv` da B10 à resposta (`:1170`), e `api_update_event` o põe em `warnings`.

**Frontend interno**

- `frontend/apps/internal/src/lib/eventCreate.ts` — tipo `acrescimos_do_orcamento?` no prefill;
  `bv_recipient?`/`bv_pix?` no corpo do `POST`.
- `frontend/apps/internal/src/pages/EventCreatePage.tsx` e
  `components/EventFormBlocks/ValoresBlock.tsx` — o quadro (F1), agora com os dois campos
  obrigatórios e o aviso de venda diferente do total; o `ValoresBlock` também leva o alerta da F4
  para a edição.
- `frontend/apps/internal/src/pages/EventEditPage.tsx` — o alerta da F4 sob o `ValoresBlock`
  (`:487`).
- `frontend/apps/internal/src/lib/agenda.ts` — `EventAcrescimo` com `descricao?`, `bv_pix?`;
  `RelatorioOrcamento`, o resumo do orçamento e o bloco `venda` com as chaves novas.
- `frontend/apps/internal/src/lib/eventInline.ts` — `bv_recipient?`/`bv_pix?` no corpo do
  `PATCH …/orcamento` (`:143`).
- `frontend/apps/internal/src/components/EventDetail/ColecoesComerciaisPanel.tsx` — F2 e o
  alerta da F4 no topo do painel Acréscimos.
- `frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx` — F3 (campos no
  "Vincular e aplicar"), o alerta da F4 e o `aviso_bv` da B10 no `VendaForm`.
- `frontend/apps/internal/src/lib/orcamento.ts` — `Acrescimo.valores_brl?` (só tipo).

**Portal / público** — nada.

**Scripts e verificação** (na pasta da feature; com o Nível 1, o número nasce no
`/speckit-specify` — onde este plano diz `099b`, leia o número novo)

- `spec.md`, `plan.md`, `tasks.md`, `checklists/` (Nível 1), `verify_099b.py`. ~~`retroativo_bv.py`
  (só se a Q4 mantiver a lista).~~ _(06/10, segunda rodada)_ Nenhum script de produção: a Q4 = A
  tirou o do passado.

**Docs** — `docs/03_HISTORICO_MUTACOES.md`, `docs/01_SISTEMA_E_BANCO.md`,
`docs/02_MAPA_DE_PAGINAS_E_UX.md`, `docs/04_GUIA_DE_DOMINIOS.md`, `docs/05_DIVIDA_TECNICA.md`.

## 6. Verificação

`specs/099b-bv-do-orcamento-no-evento/verify_099b.py`, contra o `manto_local` (`DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), Google dublado como no
`verify_273.py`, login só por `POST /api/auth/login`, requisições fora do `app_context`, toda
escrita conferida por **conexão separada** (hotfix 257). Orçamentos e eventos do teste são criados
pelo próprio verify (cliente fictício; _(06/10)_ quem recebe e PIX fictícios, no molde do
`verify_249`) e apagados no fim.

**Conta (função pura, sem HTTP)**

1. O exemplo da D2: orçamento de R$ 1.000,00 + BV 10% + nota → total R$ 1.309,52 → BV R$ 100,00.
2. BV em % sem nota, com outro acréscimo fixo junto e com outro acréscimo em % junto (os dois %
   incidem sobre a mesma base, não um sobre o outro). _(13/10)_ É a regra de hoje da calculadora,
   a dos orçamentos salvos antes da 3b; a 3b-Q7 a muda só para os salvos depois (B1).
3. BV fixo em R$: sai o valor digitado, em 1h e em 4h (é o BV cheio; a proporção é da B3).
4. Duração extra: 6h com `duracao_custom = 6` e 6h num orçamento sem duração extra — toda linha,
   em % ou fixa, é a de 4h ÷ 4 × 6, como o total (premissa 7, revista em 06/10). _(13/10,
   3b-Q7)_ É o orçamento salvo antes da 3b; o salvo depois dela (valor da duração extra no
   snapshot, B1) entra no verify cruzado da onda 3.
5. Orçamento personalizado com BV na lista → lista vazia.
6. **Paridade com o passado (leitura do espelho)**: para todo orçamento com BV em % e `memoria`,
   a função devolve a linha "Acréscimo: BV" da memória nas quatro durações (15 no espelho de
   30/09) **com tolerância de R$ 0,01**: em 3h, 4 dos 15 caem em meio centavo e a memória
   (`float`) e a conta inversa (`Decimal`, `ROUND_HALF_UP`) arredondam para lados opostos (3.6) —
   com igualdade exata o cenário nasce vermelho para sempre; orçamento sem `valores_brl` e sem
   memória não levanta erro.
7. Orçamento novo, pelo `POST /api/orcamento/salvar` (`app/api/orcamento_write.py:57`): o
   snapshot traz `valores_brl`, igual à memória; recalcular a partir do snapshot salvo
   (`POST /api/orcamento/calcular`, `:42`) não muda o total.

**Leitura**

8. `GET /api/events/new/prefill` de orçamento com BV devolve `acrescimos_do_orcamento` com os
   quatro valores; de orçamento sem acréscimo devolve `linhas: []`; a chave antiga `acrescimos`
   continua lá.
9. `GET /api/events/<id>` de evento com BV: o item traz `descricao` e `bv_pix` para Comercial; o
   CASTING não recebe o bloco `acrescimos`.

**Escrita**

10. `POST /api/events` com `orcamento_history_id` de orçamento com BV 10%, `duracao: "2"`, venda
    igual ao total de 2h, `acrescimos: []`, `bv_recipient` e `bv_pix` → uma linha `is_bv`,
    `is_percent = false`, `amount_brl` = o BV cheio do orçamento, `descricao` com a origem, quem
    recebe e PIX gravados; a linha de comissão nasce sobre venda − BV.
11. O mesmo `POST` mandando `acrescimos` com um BV de R$ 9.999 no corpo → o valor gravado é o do
    orçamento (o corpo é ignorado).
12. _(06/10, Q1 = B)_ `POST` com venda 5% menor que o total → BV = cheio × venda ÷ total (no molde
    do 1268: R$ 147,50 → **R$ 140,13**), a origem diz "na proporção da venda", e a comissão sai
    sobre venda − BV.
13. `POST` com cortesia/permuta e com "Valor a definir" → nenhuma linha, e o 400 do PIX não
    dispara (não há BV a nascer).
14. `PATCH /api/events/<id>/orcamento` com `aplicar_valores_duracao: 2`, `bv_recipient` e `bv_pix`
    em evento sem venda → mesma linha do cenário 10 (os dois caminhos dão o mesmo evento);
    repetir o `PATCH` não duplica.
15. _(06/10, Q2 = A)_ `PATCH` do orçamento em evento **com** venda → **nenhuma linha**,
    `acrescimos_ignorados = "evento já tem venda"`, e o `GET` do evento passa a trazer
    `venda.bv_do_orcamento_pendente`. Idem o evento criado "Valor a definir" a partir de
    orçamento com BV que recebe o valor pela aba Comercial (`PATCH /api/events/<id>/comercial`)
    e pela edição completa (`PATCH /api/events/<id>`): nenhuma linha, alerta presente; lançar o BV
    pelo `PUT` (com quem recebe e PIX) → o alerta some. Evento cancelado ligado a orçamento com
    BV → nenhuma linha, por nenhum caminho (B3), e sem alerta (B9).
16. `PUT /api/events/<id>/acrescimos` reenviando as linhas como a tela as carregou (com o PIX) →
    PIX e `bv_payment_status = "pago"` preservados, `amount_brl` do BV vindo do orçamento
    inalterado; reenviando com `bv_pix: ""` (bundle antigo) → idem.
17. _(06/10, Q5 = B)_ `PUT` com um BV novo de 10% digitado à mão, com quem recebe e PIX, em evento
    de venda R$ 1.309,52 com nota → `amount_brl` = **R$ 100,00** (não R$ 130,95); sem nota e venda
    R$ 1.100,00 → R$ 100,00; a comissão `a_pagar` do evento muda na mesma requisição.
    _(13/10, 3b-Q7)_ Com um "Outro" de R$ 300,00 junto, venda R$ 1.430,00 sem nota e BV 10% →
    **R$ 130,00** (não R$ 102,73); idem com o "Outro" em % (a base é a venda líquida inteira).
    _(13/10, quarta rodada, Q7 = B)_ Com um BV de R$ 50,00 em reais junto do BV de 10% (e do
    "Outro" de R$ 300,00), venda R$ 1.480,00 sem nota → BV em % = **R$ 130,00** (o em reais fica
    fora da base) e o em reais = R$ 50,00. Mutação: deixar o BV em reais na base tem de quebrar
    (daria R$ 134,55).
    _(conferência da segunda rodada, Q4 = A)_ Um BV em % gravado como a 273 grava hoje (R$ 130,95
    sobre R$ 1.309,52 com nota), reenviado sem mudança: `nao_pago` → R$ 100,00; `pago` e
    `no_banco` → continua R$ 130,95.
18. Planilha (`GET` de pagamentos do mês do evento, como Financeiro): o BV aparece com o valor da
    B3, quem recebe e PIX, `missing_data` falso; uma linha antiga sem PIX (como a do evento 403)
    continua `missing_data`.

**Devem falhar (RBAC)**

19. `GET /api/events/new/prefill` como CASTING → 403.
20. `POST /api/events` como FINANCEIRO → 403.
21. `PUT /api/events/<id>/acrescimos` como CASTING → 403; em satélite → 409.
22. `PATCH /api/events/<id>/orcamento` como CASTING → 403.

**Regressão**

23. Evento criado sem orçamento → nenhuma linha, comissão sobre a venda inteira.
24. Evento de orçamento **sem** acréscimos → idêntico a hoje (venda, transporte, nota, comissão).
25. Comissão paga não muda quando o BV é acrescentado depois (linha `pago` intacta).
26. DRE do mês do evento: o CPV sobe exatamente o BV (`financeiro/routes.py:225-227`).
27. `verify_273.py` 15/15, `verify_267b` 8/8 e `verify_301` continuam verdes. _(conferência)_
    Esses três mandam `acrescimos: []` e não tocam o que muda; os que **exercitam** o que a B6 e
    a B2 mexem são locais, em `scripts/db/` (gitignored): `verify_249_comercial_ops.py`
    (`substituir_acrescimos`, `:70-99`), `verify_251_acrescimos_parcelas_api.py` (o `PUT`,
    `:86-114`, `:160`) e `verify_210_horario_anexo_orcamento.py` (calcula orçamento com BV de 10%
    e nota, `:230`). O 249 e o 251 usam BV em **reais** com quem recebe e PIX reenviados
    (`verify_249_comercial_ops.py:72`, `verify_251_acrescimos_parcelas_api.py:88`), então não
    quebram com a Q5 = B nem com a B8; o 210 é da calculadora e não grava evento. Entram na
    regressão. _(06/10)_ O `verify_273` cria orçamentos sem acréscimo (`verify_273.py:126`), então
    a B8 não lhe pede PIX.

**~~Script do passado~~** — _(06/10, segunda rodada)_ **saiu com a Q4 = A**: os cenários 28, 29 e
30 (modo de teste da lista, `--execute` com a pergunta de quem recebe e do PIX, comissão do evento
aprovado) não existem mais. A numeração dos outros fica como está, porque é citada no plano.

**Acrescentados pela crítica de completude** (as classes que os 30 acima não exercitam)

31. _(reescrito em 06/10: era o "deve falhar" da Q2 = B, que o dono não escolheu)_ **Devem
    falhar, PIX (B8)**: `POST /api/events` de orçamento com BV sem `bv_recipient`/`bv_pix` → 400
    com os dois em `fields`, o dublê do Google **não** é chamado e nenhum evento nasce; só com
    quem recebe → 400 em `bv_pix`; PIX com 141 caracteres → 400 (não erro de banco). `PATCH
    …/orcamento` com valores de orçamento com BV e sem os campos → 400, e o evento segue sem
    vínculo, sem venda e sem equipe nova. `PUT …/acrescimos` com BV sem PIX e sem PIX anterior →
    400, linhas de antes intactas. Em nenhum nasce linha (contagem de `event_acrescimos` por
    conexão separada).
32. **Devem falhar, autoria (301)**: Comercial que não é a autora re-aplica o orçamento em
    evento ligado ao orçamento de outra → 409 `orcamento_de_outro`, nenhuma linha; FINANCEIRO
    apontando orçamento alheio → 404, nenhuma linha.
33. **Devem falhar, resto**: `PUT …/acrescimos` sem sessão → 401; marcar o BV pago
    (`POST /api/financeiro/pagamentos/set-status`, `item_type: "bv"`) como COMERCIAL → 403.
    Leitura: ARTISTA_3D e o Superadmin vendo "como Casting" não recebem `acrescimos`.
34. **Concorrência**: duas sessões chamam a B3 no mesmo evento, a segunda antes do commit da
    primeira → a segunda espera a trava e devolve "evento já tem acréscimos"; fica uma linha.
35. **Bundle antigo**: `PUT` com itens **sem a chave** `descricao` → origem e rótulo "Outro"
    preservados; com `descricao: ""` → apagada. BV `no_banco` reenviado continua `no_banco`.
36. **Erro sem estrago** _(06/10: a recusa passou a ser a do PIX)_: `PUT` com um BV sem quem
    recebe ou sem PIX no meio de uma lista válida → 400 e as linhas de antes intactas (nada foi
    apagado); pelo gêmeo Jinja, a venda e os clientes digitados no mesmo formulário também não
    ficam (`rollback`).
37. **Duração**: `POST` com orçamento e sem `duracao` no corpo → BV da duração deduzida pelo
    valor, não o de 1h; evento de dia inteiro com venda que não bate com nenhum total, de
    orçamento com linha em R$ → nenhuma linha e `acrescimos_ignorados` = "duração não
    identificada"; _(06/10)_ o mesmo evento de orçamento só com % → a linha nasce pela proporção
    sobre a venda (3.5).
38. **Trocar e voltar**: vincular outro orçamento a evento que já tem o BV do primeiro → BV
    intacto e o relatório avisa; evento com BV que volta a "Valor a definir" e recebe o valor de
    novo → continua com uma linha, e a resposta traz o aviso "confira o BV" (B10).
39. **Rastro**: `EventLog` com o valor do BV e quem recebe na criação e no "Vincular e aplicar",
    **sem o PIX**; nenhum `EventLog` de BV quando a venda é só digitada em evento sem BV (Q2 = A);
    o da B10 (BV que acompanhou) também sem o PIX.
40. **Entradas ruins** (função pura): total zerado, fixos maiores que o total, valor negativo →
    lista vazia, sem exceção.
41. ~~**Sumido do Google (303)**: evento do teste com `google_missing_since` preenchido, ligado a
    orçamento com BV, aparece no bloco 1 do script e recebe a linha (D18: continua venda).~~
    _(06/10, segunda rodada)_ Saiu com o script (Q4 = A).
42. **Evento no passado**: "Vincular e aplicar" com valores em evento sem venda de mês anterior →
    a frase do relatório traz o mês da Planilha.
43. **Gêmeo Jinja** (função, sem HTTP): `substituir_acrescimos` chamado com a lista como o
    formulário Jinja a monta (`routes.py:872-882`) dá o mesmo resultado do `PUT`, inclusive a
    recusa do PIX.

**Acrescentados pelas respostas de 06/10**

44. **A conta da Q1 = B** (função pura, `bv_que_acompanha`): venda igual ao total → o BV cheio ao
    centavo; 147,50 × 1.541,38 ÷ 1.622,50 → 140,13; exemplo da D2 com os 5% do PIX à vista (venda
    1.244,04) → 95,00; BV fixo de 10,00 com 5% de desconto → 9,50; venda acima do total → o BV
    sobe na mesma proporção; total zero ou nulo → zero, sem exceção.
45. **Alerta (B9)**: `venda.bv_do_orcamento_pendente` presente em evento ligado a orçamento com
    BV, com venda e sem linha de BV; ausente com linha de BV, em cancelado, satélite,
    cortesia/permuta, "Valor a definir", orçamento personalizado e orçamento sem BV. COMERCIAL e
    FINANCEIRO recebem (o FINANCEIRO sem o id do orçamento); CASTING não recebe o bloco `venda`.
    _(06/10, segunda rodada: o corte da Q4 = A)_ Com o corte da B9 trocado pelo verify, antes e
    depois dos eventos do teste: evento criado e ligado antes do corte, com venda e sem linha de
    BV → ausente (é o passado de 3.3); o mesmo evento desvinculado e vinculado de novo depois do
    corte → presente; evento criado depois do corte → presente; reaplicar o mesmo orçamento depois
    do corte num evento ligado antes dele → ausente, e a frase do relatório não pede o BV.
46. **Bundle antigo na criação** (premissa 34): `POST` sem `bv_recipient`/`bv_pix` de orçamento
    **sem** BV cria normalmente; de orçamento com BV → o 400 com a mensagem do PIX.
47. **BV antigo sem PIX** (premissa 32): evento do teste com uma linha BV sem PIX (como a do 403);
    `PUT` reenviando-a sem PIX → 400; com o PIX → grava, e o status de pagamento é preservado.
48. **Venda que muda depois do BV** _(revisto na conferência de 06/10: era "conforme a Q6", que
    saiu — B10)_: evento com BV `nao_pago` de R$ 200,00 e venda R$ 2.000,00; `PATCH …/comercial`
    com venda R$ 1.800,00 → BV R$ 180,00 na mesma requisição (conexão separada), `aviso_bv`
    presente, `EventLog` sem o PIX, comissão `a_pagar` sobre 1.800 − 180; idem pelo `PATCH
    /api/events/<id>` (aviso em `warnings`) e pelo gêmeo Jinja (função); BV `pago` e `no_banco`
    intactos; venda para "Valor a definir" → linha intacta.

**Acrescentado pela quarta rodada de 13/10/2026**

49. **BV à mão em reais (Q7 = B)**: `PUT …/acrescimos` com um BV novo de R$ 200,00 em reais
    (`is_percent: false`), com quem recebe e PIX, em evento de venda R$ 2.000,00 com nota →
    `amount_brl` = **R$ 200,00** exatos (nem a régua da B6, nem "% da venda"), comissão `a_pagar`
    sobre 2.000 − 200 na mesma requisição; reenviado sem mudança → continua R$ 200,00; o mesmo BV
    em % (10) → a régua da B6. Depois, `PATCH …/comercial` com venda R$ 1.800,00 → R$ 180,00 (B10,
    pela mesma `bv_que_acompanha` do BV que vem do orçamento) — _(conferência da quarta rodada)_
    pela Q8 = A ~~; pela B, continua R$ 200,00 e a resposta traz o aviso "confira o BV"~~
    (_sexta rodada_: respondida A), com o aviso "O BV acompanhou a venda: de R$ 200,00 para
    R$ 180,00"; e de volta a R$ 2.000,00 → R$ 200,00 (acompanha também para cima, enquanto a
    pagar); com a venda sem mudar, o BV fica nos R$ 200,00 digitados (o caso normal, premissa 38).
    Mutação: tratar o valor em reais pela régua do % tem de quebrar.

_(crítica de completude)_ **Montagem do verify**: os eventos do teste são do tipo R&I, nunca
SHOW — SHOW nasce com ensaio (`routes.py:3322`) e com a vaga automática do técnico de som
ocupada por talento de verdade, que cai na regra do convite automático (`:3782-3786`); o
caminho da edição completa
(`PATCH /api/events/<id>`, cenário 15) empurra título e data ao Google quando mudam, então roda
com o Google dublado e sem mudar o cabeçalho. Nenhuma escrita externa nova neste item
(constituição XIV): nada de trava nova, só as que já existem. _(06/10, segunda rodada)_ O verify
fixa a constante do corte da B9 antes de criar os eventos do teste — rodando antes do deploy, com
o corte no momento do deploy, nenhum evento do teste acenderia o alerta (cenários 15 e 45) — e a
troca de novo no cenário 45, como dubla o Google.

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos
tocados (`ruff format` só nos novos); **tela aberta** no Browser pane — Novo evento a partir de
um orçamento com BV (o quadro muda com a duração; com desconto, o aviso de proporção; os dois
campos obrigatórios e o 400 caindo neles), aba Comercial (painel Acréscimos: abrir, salvar sem
mexer, conferir que PIX e "BV pago" ficam, o rótulo da Q5 e a recusa sem PIX; _(quarta rodada)_
a linha de BV nova com o "%" marcado e o BV em reais salvo como digitado, Q7 = B; painel Orçamento:
chip, frase e os campos do "Vincular e aplicar"; o alerta da F4 num evento com venda digitada,
no painel, no `VendaForm` e na edição completa — _(06/10, segunda rodada)_ evento criado depois do
corte da B9, e um evento de 3.3 aberto sem o alerta), Planilha do mês com quem recebe e PIX; e-mail real travado (a criação com `needs_rehearsal` dispara `_notify_ensaio_team`,
`routes.py:3779-3780` — o verify cria evento sem ensaio e sem elenco escalado). **Verify cruzado
da onda 3** com o 3b: comissão, BV, Planilha e DRE do mesmo evento, antes e depois.

## 7. Dúvidas de implementação (para o dono responder)

A D2 fixou a base (o valor em reais que o orçamento somou) e a D15 fixou o rito do passado
(lista, aprovação, modo de teste, Shell do Render). As cinco dúvidas abaixo são o que essas duas
decisões não cobrem e o código não responde, da que mais pesa para a que menos pesa: a Q1 vale
para quase metade dos eventos criados de orçamento; a Q2 decide o que entra de código; a Q3 e a
Q4 são do passado (três eventos no espelho); a Q5 é um caso que ainda não aconteceu.

_(06/10/2026)_ **Respondidas**: Q1 (B), Q2 (A com alerta), Q3 (A) e Q5 (B), mais a regra nova do
PIX (seção 1). ~~**Aberta**: a Q4, reescrita para incluir a leitura "não há lista do passado".~~
_(06/10, segunda rodada)_ **Respondida também a Q4 (A)**: não há lista do passado, e a D15 — o
rito do passado que o primeiro parágrafo cita — fica sem efeito. **Nenhuma dúvida aberta**, e a
resposta não abriu pergunta nova (seção 11). _(conferência da segunda rodada)_ Fora daqui, a
**1b-Q12** ~~(aberta, no plano da 1b)~~ decide se a comissão já paga é acertada quando a venda ou o
BV mudam depois — os casos da B6 e da B10. Esta entrega não reescreve comissão paga em nenhuma
resposta; o acerto, se o dono o quiser, é peça da 1b ou de item próprio (é o que a 1b-Q12
recomenda), conferida também nas portas do BV daqui. _(13/10)_ **Respondida B**: a diferença
para mais vai ao próximo repasse; a para menos não se desconta; é o **item próprio 1e**, logo
depois da 1b, que confere as portas da B6 e da B10. ~~A terceira rodada não abriu pergunta aqui
(seção 11); o que ela pede da calculadora (BV digitado em reais, depois da 3b-Q7) é a **3b-Q9**,
aberta, e a resposta de lá vale também para o editor de Acréscimos (B6).~~ _(conferência de
13/10)_ O que a 3b-Q7 deixa aberto na calculadora (o BV digitado em reais) é a **3b-Q9**; no
editor de Acréscimos do evento é a **Q7**, ~~aberta,~~ abaixo — a 3b-Q9 diz que o BV da aba Comercial
"é do item 3a, não desta pergunta". ~~**Uma dúvida aberta: a Q7** (a Q6 saiu em 06/10; o número
não foi reaproveitado).~~ _(13/10, quarta rodada)_ **Respondida a Q7 (B)**, e a 3b-Q9 (B) lá:
~~**nenhuma dúvida aberta**, e nenhuma pergunta nova (seção 11).~~ _(conferência da quarta
rodada)_ **Uma aberta, a Q8** (nasceu da Q7 = B): o BV em reais lançado à mão acompanha a venda
que muda depois? A Q6 saiu em 06/10; o número não foi reaproveitado. _(13/10, sexta rodada)_
**Respondida a Q8 (A)**: acompanha. **Nenhuma dúvida aberta.**

_(conferência de 06/10)_ A Q6 que a rodada de 06/10 abriu ("depois que o BV já está no evento, se
o valor de venda muda, o BV acompanha sozinho?") **saiu**: a resposta da Q1 já a responde — "se o
valor total do orçamento mudar, o BV deve acompanhar proporcionalmente", e a leitura dela cita o
desconto do PIX, que ~~a 3b também aplica na edição do evento~~ _(13/10, 3b-Q2 = C)_ a comercial
digita no Valor de venda, também na edição do evento. Das três opções, só a que fazia o BV
acompanhar cabia nessas palavras ("fica como está" deixava o BV na venda antiga, e "pergunta, com
sim e não" podia deixar). Aplicada na B10 (o BV a pagar acompanha a venda nova; o pago não muda) e na
premissa 20. Os planos 3b e `DUVIDAS.md` que citam a "3a-Q6" passam a ler "a B10 da 3a".

### Q1 — Quando a venda fecha por um valor diferente do total do orçamento (5% do PIX à vista, arredondamento, negociação), o BV continua sendo o valor em reais que o orçamento somou, ou encolhe junto com o desconto?

**Por que importa:** 74 dos 170 eventos criados a partir de orçamento têm desconto digitado no
Novo evento. No evento 1268 (2h: total do orçamento R$ 1.622,50, vendido por R$ 1.541,38) o BV é
R$ 147,50 pela conta do orçamento e R$ 140,13 se acompanhar o desconto. A mesma resposta vale
para o desconto que o item 3b vai pôr dentro da calculadora (D3; lá é a 3b-Q2 — uma resposta
serve às duas) e para a lista do passado (dois dos três eventos têm 5% de desconto).

**Recomendado:** Opção A — é o texto da D2 ("o valor em R$ que o orçamento somou ao preço"), é o
que foi combinado com quem indicou quando a proposta saiu, e o Novo evento passa a mostrar o
valor antes de salvar.

| Opção | Descrição |
|---|---|
| A | O BV é o valor em reais do orçamento, com ou sem desconto (R$ 147,50 no exemplo). O desconto sai da parte da Manto. |
| B | O BV encolhe na mesma proporção do desconto (R$ 140,13 no exemplo): 10% do preço de fato cobrado, antes do BV e da nota. |
| C | Como a A, mas, havendo desconto, o Novo evento destaca o BV e deixa a comercial digitar outro valor antes de salvar. |

**Resposta do dono:** B — "O BV deve ser calculado e definido na calculadora de orçamento. Se o valor total do orçamento mudar, o BV deve acompanhar proporcionalmente. Novamente: BV é um extra que a pessoa que indicou a Manto cobra de um terceiro. Aí, quando a cliente nos paga, nós repassamos o BV para o intermediador." *(06/10/2026)*

**Leitura:** o BV nasce na calculadora e acompanha o valor final na mesma proporção — desconto de PIX, arredondamento ou negociação encolhem o BV junto. Vale também para o desconto da 3b (que tirou a pergunta dela) e para o custo do canal parceiro no 6b.

**Consequência no plano:** B2 (`bv_que_acompanha`, a conta única que a 3b reusa), B3 (BV = cheio × venda ÷ total), F1 (aviso de proporção), 3.3 ~~e B7 (lista do passado: R$ 599,81)~~ (R$ 599,81 no espelho, só registro desde a Q4 = A), cenários 12 e 44, premissas 7, 20 e 30, e a B10 (o BV a pagar acompanha também a venda que muda depois; cenário 48).

### Q2 — Quando o valor de venda do evento foi digitado à mão (não veio do orçamento) e o evento está ligado a um orçamento com BV, o BV do orçamento entra no evento sozinho?

**Por que importa:** são os eventos que não nascem pelo "Criar evento" do orçamento já com o
valor: (1) o evento que veio do Google ou foi criado sem orçamento, e a comercial vincula o
orçamento depois, no painel Orçamento da aba Comercial — hoje, com venda já digitada, o vínculo
não leva valor nenhum (regra da 273: o vínculo não sobrescreve venda digitada); (2) o evento
criado a partir do orçamento como "Valor a definir", com o valor digitado depois na aba
Comercial. No espelho há um caso do tipo 1 à espera (evento 1203: venda de R$ 2.200,00, igual ao
total de 2h do orçamento 1666, que tem BV de R$ 200,00, e sem vínculo) e nenhum do tipo 2. Em
qualquer opção a venda digitada não muda; com o BV dentro, a comissão do evento passa a ser sobre
a venda menos o BV e o BV aparece na Planilha. Sem isso, o BV desses eventos depende de alguém
lembrar de lançar.

**Recomendado:** Opção B — o BV é do orçamento, não do jeito como o evento foi cadastrado; a
tela diz o que entrou, e a linha pode ser apagada em Acréscimos.

| Opção | Descrição |
|---|---|
| A | Não entra (como hoje); a aba Comercial só avisa "este orçamento tem BV de R$ X — lance em Acréscimos". |
| B | O BV entra sozinho, nos dois casos, quando o evento ainda não tem nenhum acréscimo; venda, transporte e nota ficam como a comercial digitou; a tela diz "BV de R$ X aplicado". |
| C | A tela pergunta na hora — ao vincular o orçamento e ao salvar o valor de venda: "Aplicar também o BV de R$ X?", com sim e não. |

**Resposta do dono:** A, com alerta — "Alerta sobre isso e pede para que seja preenchido com atenção o BV e o valor total com BV." *(06/10/2026)*

**Leitura:** o BV não entra sozinho; a tela alerta que o orçamento ligado tem BV e pede que a comercial preencha com atenção o BV e o valor total com BV.

**Consequência no plano:** B4 (nenhum dos dois casos grava; o vínculo diz por quê), B9 e F4 (o alerta e o botão "Lançar o BV"), F1 (aviso também com desconto e no "Valor a definir"); `event_ops.py` e os dois `PATCH` da venda não criam BV (ficam só pela B10, o BV que já existe); cenários 15 e 45.

### Q3 — Nos eventos do passado, a comissão já paga saiu sobre a venda com o BV dentro. A diferença é descontada da vendedora no próximo repasse, ou fica como foi paga?

**Por que importa:** ao gravar o BV do passado, a comissão ainda a pagar se corrige sozinha (no
1268, de R$ 38,53 para R$ 34,85); a já paga o sistema não reescreve. No espelho a diferença paga
a mais é de R$ 11,26 (evento 1236) e R$ 0,25 (evento 1218); a lista de produção pode trazer mais.
No cancelamento você já decidiu que comissão paga a mais é descontada no repasse seguinte (D14);
aqui a venda não foi desfeita — foi o sistema que deixou de levar o BV ao evento.

**Recomendado:** Opção A — valores pequenos, "comissão paga é histórico" é regra do sistema, e o
desconto no repasse seguinte só fica confiável depois do item 1b (estorno no ciclo certo).

| Opção | Descrição |
|---|---|
| A | Fica como foi paga; a lista do script mostra a diferença só para o dono saber. |
| B | A diferença vira desconto no próximo repasse da vendedora (só depois do 1b em produção). |
| C | O dono decide linha a linha, ao aprovar a lista. |

**Resposta do dono:** A — "Deixa como está os do passado. Fazemos diferente daqui pra frente." *(06/10/2026)*

**Leitura:** a comissão já paga fica como foi paga; nada se desconta. "Deixa como está os do passado" pode valer também para a lista do BV do passado (D15) — ver a 3a-Q4, que ficou sem resposta.

**Consequência no plano:** 3.3 (comissões pela Q1 = B: 35,03 a pagar; 11,25 e 0,23 pagos a mais, que ficam), ~~B7 (a paga não muda)~~ e "O que não fazer". A exceção da 1b-Q3 ("a não ser que paguei de menos") só tem caso onde o BV diminui sem a venda mudar (BV na base antiga da 273: B6~~ e bloco 2 da B7~~; zero no espelho) — ~~paga-se a diferença, pela 1b-Q7~~ _(segunda rodada)_ a comissão paga fica como foi paga: o pago a menos do passado fica quieto (1b-Q7), e o acerto daqui para frente — inclusive o desse BV, que diminui depois do deploy — é a 1b-Q12, ~~aberta~~ _(13/10)_ respondida B: a diferença para mais vai ao próximo repasse, pelo item próprio 1e. ~~Se "deixa como está" vale também para o BV é a Q4, reescrita.~~ Vale também para o BV: Q4 = A.

### Q4 — Os eventos do passado que estão na agenda sem o BV do orçamento ganham o BV agora? E, se ganham, ele entra como "a pagar" ou como "pago"?

_(reescrita em 06/10: a resposta da Q3, "deixa como está os do passado; fazemos diferente daqui
pra frente", pode querer dizer que não há lista do BV do passado — por isso a opção A, nova)_

**Por que importa:** no espelho são 3 eventos (agosto e setembro), R$ 599,81 de BV que nunca
chegou ao evento — pela Q1 = B; a lista de produção pode trazer mais. Pela D15 o script mostra a
lista e você aprova; a Q3 foi sobre a **comissão** (fica como foi paga), não sobre o **repasse**
a quem indicou. Se nenhum desses BVs foi pago por fora, quem indicou ainda espera o dinheiro, e
sem a lista ninguém lembra; se algum já foi pago por PIX direto, entrar "a pagar" convida a pagar
duas vezes. O sistema não sabe: não há nenhum Gasto Extra com "BV" na descrição. Em qualquer
opção que grave, a Planilha mostra o BV no mês da **data do evento** (agosto e setembro, meses
fechados), o lucro desses meses na DRE cai no valor do BV, pago ou não, e — pela sua regra do
PIX — o BV só entra com quem recebe e o PIX de cada evento, que o orçamento não guarda: quem
rodar o script precisa tê-los em mãos (premissa 35). E o alerta da Q2 aparece nesses eventos até
o BV entrar.

**Recomendado:** Opção D — é o que a D15 já decidiu (a lista, com a sua aprovação), só você (ou
o financeiro) sabe o que já saiu, e com três eventos a conferência é curta. A A também é coerente
com a Q3, mas deixa sem registro um repasse que pode estar devendo.

| Opção | Descrição |
|---|---|
| A | Não há lista do passado: "deixa como está" vale também para o BV. O script não existe; esses eventos ficam sem BV (o alerta da Q2 não aparece neles — só vale para evento criado ou ligado ao orçamento depois do deploy); o que ainda for devido se lança à mão em Acréscimos. |
| B | Há lista, e todo BV aprovado entra "a pagar"; o financeiro confere e marca os já pagos na Planilha do mês de cada evento. |
| C | Há lista, e todo BV aprovado entra "pago": só para o custo e a comissão a pagar ficarem certos, sem nenhum repasse novo. |
| D | Há lista, e ao aprová-la você diz, evento a evento, quais já foram pagos: esses entram "pago", os outros "a pagar". |

**Resposta do dono:** A — "Não mexer no passado. Vamos tratar daqui para frente apenas. Todos do passado já foram pagos, mas não quero ter que inputar agora." *(06/10/2026, segunda rodada)*

**Leitura:** não há lista nem script do BV do passado — deixa sem efeito a D15. Os BVs do passado já foram pagos por fora do sistema e não se lançam agora; o alerta da Q2 vale só para evento criado ou ligado a orçamento depois do deploy.

**Consequência no plano:** B7 saiu inteira (script, lista e rito), com o caminho 4 da B8, as premissas 23 e 35 e os cenários 28–30 e 41; B9 ganhou o corte (o alerta só acende em evento criado ou ligado a orçamento depois do deploy; cenário 45) e a B4 o segue na frase do vínculo; 3.3 virou registro do passado que não se mexe, com o fato do dono (pagos por fora); premissas 13, 14 e 28 revistas e a 36 nova (o que "não mexer no passado" quer dizer no resto do desenho); seções 1, 3, 4, 5, 9 e 10 (sem script nem rito pós-deploy: ~25 tarefas, 44 cenários). _(conferência da segunda rodada)_ B6, F2, premissa 36 e cenário 17: o BV em % da 273 já pago ou no banco fica no valor pago quando alguém salva os Acréscimos; só o a pagar vai à régua nova. Tarefas: saiu também a recontagem da 3.3 em produção (seria a lista do passado).

### Q5 — BV lançado à mão na aba Comercial do evento, em percentual (evento que não veio de orçamento): os 10% são sobre o quê?

**Por que importa:** hoje a tela diz "% da venda": num show vendido por R$ 1.309,52 com nota, 10%
dá R$ 130,95 — o número que a D2 recusou para o BV que vem do orçamento; pela régua da D2 seriam
R$ 100,00. Ninguém lançou BV em % à mão até hoje (zero no espelho) — o único BV lançado à mão
(evento 403) foi digitado em reais, R$ 827,80, que é 10% da venda cheia de R$ 8.278,00. Decidir
agora não muda nenhum evento existente.

**Recomendado:** Opção C — à mão não há orçamento dizendo qual era o preço antes do BV; digitar
o valor combinado em reais não deixa conta escondida, e é o que a equipe já fez.

| Opção | Descrição |
|---|---|
| A | Fica como está: "% da venda" (R$ 130,95 no exemplo). |
| B | Mesma régua da D2: % sobre o preço antes do BV e da nota (R$ 100,00 no exemplo); a tela passa a dizer isso. |
| C | Na aba Comercial o BV só aceita valor em reais; a caixa de % some para o tipo BV (os outros acréscimos continuam como estão). |

**Resposta do dono:** B — "Pega o valor do evento, aumenta 10%. Esses 10% acima do valor normal são o BV que deve ser repassado." *(06/10/2026; respondida no chat como "3a15")*

**Leitura:** o % do BV lançado à mão é sobre o preço antes do BV e da nota (R$ 100,00 no exemplo), a mesma régua da D2; a tela passa a dizer isso.

**Consequência no plano:** B6 (a conta inversa sobre as linhas do evento, recalculada a cada salvamento), F2 (rótulo e ajuda; a caixa de % fica para o BV), cenário 17; saíram a recusa de BV em % (era da C), o "abre em reais" da F2 e o cenário 36 antigo, que virou a recusa do PIX.

### Q7 — (nasceu da resposta de 13/10) O BV lançado à mão na aba Comercial do evento ainda pode ser digitado em reais, ou passa a ser só em %?

**Por que importa:** na calculadora você disse que "o BV é calculado em cima de tudo isso" — um
percentual sobre o valor com os acréscimos —, e se o BV em reais continua lá é a 3b-Q9. Mas a
3b-Q9 trata só da calculadora: o BV lançado à mão na aba Comercial do evento (evento que não veio
de orçamento, ou o "Lançar o BV" do alerta da Q2) ficou para este item, e hoje ele aceita % ou
reais. O único BV lançado à mão até hoje foi em reais: R$ 827,80, que é 10% da venda **cheia**
(R$ 8.278,00) — o número que a D2 recusou, porque inclui o próprio BV. Com o BV só em %, a conta
sai pela régua da Q5 (preço com os outros acréscimos, antes do BV e da nota). O BV em reais que
já está gravado não muda em nenhuma opção.

**Recomendado:** Opção A — uma regra só para as duas telas, a que você der na 3b-Q9; o BV
digitado em reais no evento já produziu o valor na base errada. Custa no máximo uma tarefa (o
tipo BV perde a opção em reais na aba Comercial, se a 3b-Q9 for "só em %").

| Opção | Descrição |
|---|---|
| A | Vale para o evento o que você responder na 3b-Q9: se lá o BV ficar só em %, aqui também; se lá continuar em reais, aqui também. |
| B | No evento o BV continua aceitando reais, qualquer que seja a resposta da 3b-Q9 (o combinado com quem indicou pode ser um valor fechado). |
| C | No evento o BV passa a ser só em %, qualquer que seja a resposta da 3b-Q9. |

**Resposta do dono:** B — "Tanto em real quanto porcentagem." *(13/10/2026, quarta rodada)*

**Leitura:** no evento, o BV lançado à mão na aba Comercial aceita reais e percentual, qualquer que seja a resposta da 3b-Q9.

**Consequência no plano:** B6 (o BV em reais gravado como digitado, sem recálculo; fora da base do BV em %; a linha nova nasce em %), B10 (o BV em reais lançado à mão acompanha a venda enquanto a pagar, como o do orçamento — a 3b-Q9 = B diz o mesmo na calculadora), contrato do `PUT` (sem recusa nova), F2 e F4 (o "ou em reais" fica), `docs/04`, premissas 7 e 37 (nova), seção 9 (c), seção 10 (sem tarefa a mais; a Q7 sai do clarify), cenário 17 (BV em reais junto do em %) e 49 (novo). Saíram o "até a resposta da Q7" de B6, F2, F4, seção 10 e cabeçalho, e o "+1 tarefa se for só em %" (era da C). _(conferência da quarta rodada)_ O ponto da B10 (o BV em reais à mão acompanha a venda) não está nas palavras da resposta: virou a **Q8**, e o desenho o mantém como a recomendada até lá.

### Q8 — (reescrita em 13/10, quinta rodada: "não entendi essa pergunta") A comercial digitou no evento um BV de R$ 200 combinado com quem indicou, numa venda de R$ 2.000; depois a venda cai para R$ 1.800 (o PIX à vista, por exemplo). O BV continua R$ 200 ou cai junto para R$ 180?

**Em poucas palavras:** é só sobre o BV que alguém **digita em reais** na aba Comercial do evento.
O BV que vem do orçamento você já decidiu que cai junto com a venda (3a-Q1); o BV digitado em %
cai junto por natureza (é um % da venda). Falta este: o valor fechado digitado em reais.

- **A — cai junto (R$ 180):** todo BV a pagar segue a mesma regra, e a tela avisa "O BV acompanhou a
  venda: de R$ 200,00 para R$ 180,00 — confira". Se o combinado era fechado em R$ 200, a comercial
  digita de novo.
- **B — continua R$ 200:** o valor digitado à mão é tratado como combinado fechado; a tela só avisa
  "a venda mudou — confira o BV".

**Por que importa (texto anterior):** na Q7 você manteve o BV em reais no evento ("tanto em real quanto
porcentagem"), e a opção que escolheu dizia que "o combinado com quem indicou pode ser um valor
fechado". Falta dizer o que acontece com esse valor quando a venda muda **depois** de lançado —
a comercial digita o PIX à vista, a cliente muda a duração, sai um desconto. Exemplo: venda de
R$ 2.000,00 com BV de R$ 200,00 digitado; a venda passa a R$ 1.800,00. Pela A, quem indicou passa
a receber R$ 180,00; pela B, continua com R$ 200,00. O BV em % lançado à mão acompanha por
definição (é % da venda, Q5 = B), e o BV que veio do orçamento acompanha pela sua Q1 = B ("se o
valor total mudar, o BV deve acompanhar proporcionalmente"); na calculadora, o BV em reais
"encolhe com o desconto como o BV em %" (3b-Q9 = B). Em nenhuma opção muda BV já pago ou no banco,
nem a comissão já paga. Hoje: um único BV lançado à mão no espelho (em reais, a pagar).
_(Costura de 13/10, quarta rodada)_ A resposta vale também quando a venda diminui porque um dia
de uma venda de vários dias é cancelado (o "corte de um dia" do item 1b, que diminui o BV gravado
na mesma proporção da venda): com a A, o corte o diminui; com a B, ele fica no valor digitado
também ali. O cancelamento do evento inteiro não muda em nenhuma opção — o BV sai proporcional ao
que a Manto reteve (1b-Q2).

**Recomendado:** Opção A — uma regra só para todo BV a pagar no evento, a mesma da calculadora e do
orçamento; a tela avisa a cada mudança ("O BV acompanhou a venda: de R$ 200,00 para R$ 180,00.
Confira o BV e o valor total com BV"), e quem combinou um valor fechado o redigita em Acréscimos.
Custo igual (é o desenho atual da B10).

| Opção | Descrição |
|---|---|
| A | Acompanha: enquanto está a pagar, o BV em reais lançado à mão muda na mesma proporção da venda, como o que veio do orçamento; a tela diz o que mudou. |
| B | Fica no valor digitado: a venda muda e o BV em reais lançado à mão não muda sozinho; a tela só avisa "confira o BV". O BV em reais que veio do orçamento continua acompanhando (Q1 = B). Custa ~1 tarefa (a linha precisa dizer se veio do orçamento ou foi lançada à mão). |

**Resposta do dono:** A (lido) — "Normalmente é assim que funciona, aí você toma a decisão: a Comercial da Manto Produções negocia com o intermediador. E o intermediador fala para colocar X de BV. Aí o intermediador passa o valor cheio + X para a cliente. Nesse caso o valor não muda. Mas se o valor diminuir, acredito que deva diminuir proporcionalmente o BV." *(13/10/2026, sexta rodada; nomes de pessoas trocados pela função)*

**Leitura:** o BV digitado em reais normalmente fica como foi combinado; se a venda diminuir, ele diminui na mesma proporção (opção A). A resposta não fala de a venda subir; li como a A inteira (acompanha também para cima, enquanto a pagar), coerente com a 3a-Q1 — se ao subir ele deve ficar no valor combinado, diga.

**Consequência no plano:** cabeçalho e resumo (nenhuma aberta), B6/B10 e o "O que NÃO fazer" (a regra única: todo BV a pagar, inclusive o em reais lançado à mão, acompanha a venda nos dois sentidos, com o aviso "O BV acompanhou a venda"; saiu o caminho da B — a linha que diria se veio do orçamento ou foi lançada à mão, e o aviso "confira o BV" sem mudar), contratos, Frontend, cenário 49, premissas 37 (c) e 38 (a observação do dono: no caso normal o valor não muda), seções 9 e 10 (o "+1 com a B" sai).

## 8. Premissas que tomei sozinho

1. **Número e pasta**: ~~`099b` (hotfix da 099, feature entregue), em
   `specs/099b-bv-do-orcamento-no-evento/`, Nível 2~~. _(06/10)_ **Nível 1** (seção 10): o
   número nasce no `/speckit-specify`; "099b" fica como o apelido do item no backlog.
2. **Quem calcula é o servidor.** O Novo evento continua mandando `acrescimos: []`; o servidor
   deriva do orçamento vinculado e ignora a lista do corpo. Motivo: deploy cruzado e bundle em
   cache (seção 4, "O que não fazer"). _(06/10)_ Do navegador vêm só quem recebe e o PIX (dado
   digitado, não conta), e a proporção da Q1 = B também é do servidor.
3. **A linha chega ao evento em reais** (`is_percent = false`), com a origem na `descricao` e, pela
   Q1 = B, já na proporção da venda. Sem migration.
4. **Duas fontes para o valor, nesta ordem**: `valores_brl` do snapshot (orçamentos novos) e,
   para todo orçamento já salvo, a conta inversa sobre o total congelado. Não uso a `memoria`
   como fonte (é "só exibição" e falta em 19 dos 35), só como conferência no verify. Divergindo,
   vale o snapshot. As duas fontes podem diferir em R$ 0,01 no mesmo orçamento (meio centavo:
   `float` na B2, `Decimal` na B1 — 3.6); para não haver dois valores possíveis, a B2 grava
   `valores_brl` já arredondado pela mesma régua da B1 (`Decimal`, `ROUND_HALF_UP`).
5. **Vão todas as linhas do orçamento**, não só o BV (FR-003 da 099); as outras são registro, com
   o mesmo fator da Q1 = B. ~~O script do passado cuida **só do BV** — é o único com efeito em
   dinheiro.~~ _(06/10, segunda rodada: o script saiu, Q4 = A.)_
6. **Orçamento personalizado não leva acréscimo** (o orçamento não somou nada); a tela avisa.
   Zero casos entre os 35.
7. ~~**BV fixo em reais não escala com a duração extra**: vale o valor digitado, que é o combinado
   com quem indicou.~~ _(revista em 06/10 pela Q1 = B)_ **O BV fixo em reais segue o que a
   calculadora somou e acompanha a venda, como o BV em %.** O dono respondeu que o BV é
   "calculado e definido na calculadora" e que, "se o valor total mudar, o BV deve acompanhar
   proporcionalmente", sem separar % de R$. Logo: com duração extra, vale o que a régua linear
   da calculadora pôs no preço (R$ 100 em 6h = R$ 150 — `quote_ops.py:370-372`); com desconto,
   encolhe na mesma proporção (o 1218: R$ 10,00 → R$ 9,50). ~~Se a 3b-Q7 mudar a calculadora para
   somar o BV fixo uma vez, a `valores_brl` passa a dizer isso e o BV acompanha.~~ Casos: 2 BVs
   fixos em 35 orçamentos, nenhum com duração extra. Se o dono quiser o BV em reais "travado"
   no valor combinado, diz aqui. _(13/10, 3b-Q7)_ A 3b-Q7 respondeu por outro caminho: o
   acréscimo manual entra uma vez, por cima do valor, e o BV "é calculado em cima de tudo isso" —
   o BV não é um acréscimo em R$ que se multiplica pelas horas. Para os orçamentos salvos antes
   da 3b, vale o que eles cobraram (a régua linear acima, B1); para os salvos depois, o "R$ 100
   em 6h = R$ 150" deixa de valer — vale o que a calculadora nova somou (`valores_brl`, e para
   duração fora das quatro colunas a função `extra_por_horas` da 3b, B1). ~~Se o BV em reais
   continua existindo na calculadora é a **3b-Q9** (aberta; recomendada lá: só em %) — vale
   também para o editor daqui (B6); _(conferência de 13/10)_ no editor do evento é a **Q7**
   daqui (a 3b-Q9 deixa o evento para a 3a); com os 2 casos do espelho, nada muda aqui até as
   respostas.~~ _(13/10, quarta rodada)_ **As duas respondidas B.** Na calculadora (3b-Q9 = B) o
   BV em reais continua, "reformulado": entra uma vez, por cima do valor, em qualquer duração (o
   "R$ 100 em 6h = R$ 150" não volta), e encolhe com o desconto como o em % — logo a B3 o leva ao
   evento como leva o em %, na proporção da venda. No evento (Q7 = B) o BV à mão aceita reais e %
   (B6). Fica respondido também o "travado" desta premissa: o BV em reais **não** fica travado no
   valor combinado — acompanha a venda (orçamento, desconto e B10), porque o dono disse que ele
   "encolhe com o desconto como o BV em %". Casos no espelho: os 2 orçamentos de BV em reais (R$ 10,
   sem duração extra) dão o mesmo preço pela regra nova.
8. **Cortesia/permuta e "Valor a definir" nascem sem acréscimo.** Quando o valor chega pelo
   "Vincular e aplicar" (273), o BV vem junto; quando chega digitado, vale a resposta da Q2 —
   _(06/10)_ A com alerta: não entra, a tela alerta (B4, B9, F4).
   _(conferência)_ **Buraco**: a pergunta (então Q4) só disparava no `PATCH …/orcamento`. Evento
   que nasceu "Valor a definir" **já ligado** a um orçamento com BV e recebe o valor digitado na
   aba Comercial (`PATCH /api/events/<id>/comercial`, `agenda_write.py:1109`;
   `event_ops.py:1123`) ou na edição (`event_ops.py:858`) não passava por nenhum dos caminhos da
   B4: ficava sem BV até alguém apertar "Aplicar ao evento" no painel Orçamento
   (`ComercialSection.tsx:640-644`, que manda só o id, sem duração). Zero casos no espelho (os
   três de 3.3 têm venda desde a criação; nenhum evento ligado a orçamento está sem venda).
   _(revisão de negócio)_ **Fechado**: virou parte da Q2, que agora pergunta pelos dois casos
   (vínculo em evento com venda e valor digitado depois em evento já ligado); a B4 diz o que cada
   resposta grava.
9. **Evento que já tem qualquer acréscimo não é tocado** por nenhum dos caminhos automáticos
   (criação e 273~~, script~~ — o script saiu com a Q4 = A).
10. ~~**Quem recebe e o PIX continuam na aba Comercial**, depois de salvar; não entram no Novo
    evento nem no orçamento.~~ _(revista em 06/10 pela regra do PIX)_ **Quem recebe e o PIX
    entram onde o BV nasce** — Novo evento, "Vincular e aplicar" e editor de Acréscimos ~~e, se a
    Q4 o mantiver, o script do passado~~ (o script saiu com a Q4 = A) — e são obrigatórios (B8). Não
    entram no orçamento (o orçamento não guarda quem indicou; o 6a traz "Quem indicou?", que
    pode virar o preenchimento sugerido do recebedor lá).
11. **Entra neste item o conserto do editor de Acréscimos** (PIX apagado e BV "despago" ao
    salvar — B6). Não é o pedido da nota, mas este item manda a comercial a esse editor em todo
    BV, e o defeito leva a pagar duas vezes. Se os revisores preferirem, sai como `253b`.
12. **O `PUT` dos acréscimos passa a sincronizar a comissão na hora** (hoje espera alguém abrir a
    Planilha).
13. ~~**Script**: a duração vendida é deduzida pelo "valor antes do desconto" igual a um dos quatro
    totais (147 de 170 no espelho); senão, pelas horas do evento, com a marca "deduzida pelo
    horário" na lista; sem dedução, a linha aparece e não pode ser aprovada. `--execute` exige
    os ids. Commit por evento. `EventLog` em cada gravação. Cancelado fica fora.~~ _(06/10,
    segunda rodada)_ **Saiu com o script** (Q4 = A). A dedução da duração pelo valor e pelo
    horário, com teto, continua na B4 — só para a criação sem `duracao` no corpo; nos orçamentos
    só com % ela nem é preciso (3.5).
14. ~~**Os "suspeitos" (orçamento com BV sem evento ligado) nunca são gravados pelo script**~~
    _(06/10, segunda rodada: sem script)_ **Os orçamentos com BV sem evento ligado (3.4) ficam como
    estão** até a comercial vincular um deles pelo painel Orçamento; _(06/10)_ como esses eventos
    já têm venda, pela Q2 = A o vínculo não leva o BV: a tela alerta — o vínculo é feito depois
    do deploy, logo passa pelo corte da B9 — e a comercial o lança com quem recebe e o PIX.
15. **O escalar `acrescimo_value` e o campo "Acréscimo (R$)" do Novo evento ficam como estão**
    (dívida de `docs/05`, `:259`): tirar o campo é mudança de tela que ninguém pediu.
16. **A Planilha não muda**: nem as consultas, nem o mês (data do evento), nem o filtro de
    cancelado (1b).
17. **Sem conta de dinheiro no navegador**: para duração acima de 4h que não é a do orçamento, o
    quadro do Novo evento diz "calculado ao salvar". _(06/10)_ Idem a proporção da Q1 = B quando
    a venda difere do total: o quadro mostra o BV cheio e diz que ele acompanha a venda,
    "calculado ao salvar"; o valor exato aparece em Acréscimos depois de criar.
18. **A "contratação Manto embutida" do EducaManto fica fora** (outro orçamento, outra tabela;
    item 2b).
19. **O divisor da nota (0,84) vira uma constante** em `quote_ops.py`, usada pelo cálculo e pela
    conta inversa — sem mudar valor nenhum. _(conferência)_ A constante já existe no EducaManto
    (`NF_DIVISOR`, `app/educamanto/pricing_ops.py:27`): pelo Princípio I, uma só para os dois
    orçamentos, não uma segunda.
20. _(revisão de negócio)_ **O BV é calculado uma vez, quando o evento recebe a venda, e não
    acompanha correção posterior.** Se a comercial muda depois o valor de venda ou a duração
    (cliente passou de 2h para 3h, desconto dado depois), a linha do BV fica como nasceu até
    alguém corrigi-la em Acréscimos; o chip "BV 10%" do painel Orçamento (F3) lembra que o
    orçamento tem BV. É o comportamento de hoje de todo acréscimo ("congelado em reais no
    momento de salvar"), não regra nova — e vale para qualquer resposta da Q1 (na B, o BV
    acompanha o desconto dado na hora em que a venda entra, não o que vier depois).
    _(06/10)_ **Virou a Q6.** Com a Q1 = B ("se o valor total mudar, o BV deve acompanhar
    proporcionalmente"), "congelado" deixou de ser comportamento neutro: é regra de dinheiro.
    _(conferência de 06/10)_ **E a Q6 saiu, respondida pela Q1 = B**: o BV `nao_pago` acompanha
    a venda que muda depois, na mesma proporção, sozinho, e a tela diz o que mudou (B10). O que
    fica como premissa: BV **pago ou no banco** não muda (dinheiro que já saiu, como a comissão
    paga); se a venda sobe depois do repasse, a diferença ao parceiro não é gerada sozinha — se
    o dono quiser que seja (~~como a 1b-Q3 faz com a comissão paga a menos~~ _(segunda rodada)_ é
    a mesma família da 1b-Q12, ~~aberta~~, sobre a comissão paga quando a venda muda depois;
    o pago a menos do passado ficou quieto, 1b-Q7), diz aqui. _(13/10)_ A 1b-Q12 saiu B — a
    comissão do **vendedor** que sobe depois do repasse é paga no próximo (item próprio 1e). Ela
    não fala do **BV pago a quem indicou**: esse continua como está nesta premissa (não muda e
    não gera diferença sozinho). Se o dono quiser a mesma regra para o parceiro, é estender o 1e
    ao BV; diz aqui.
21. _(revisão de negócio)_ **BV em evento que vira satélite de um grupo fica fora deste item**
    (o fato está na seção 2: continua na Planilha e no lucro do cartão, sai da base da comissão
    e do custo da DRE, e não pode mais ser editado). Nunca aconteceu (22 satélites entre 553
    eventos, nenhum ligado a orçamento) e este item não muda o agrupamento; vai como dívida no
    `docs/05`, com o fato. A regra em si já está decidida — BV é repasse, sai da base da comissão
    (099) —; o que falta é o código do grupo enxergar o BV do satélite. Os dias adicionais do 3b
    (D5) não criam o caso: o dia adicional nasce sem venda, logo sem BV (B4 só grava com venda de
    verdade), e o BV fica no 1º dia, que é onde a comissão e a DRE o leem. O caso só surge se
    alguém agrupar à mão um evento que já tinha o seu BV. _(06/10, segunda rodada)_ Cancelado só o
    1º dia, a venda e o BV passam ao próximo dia que fica, que vira o 1º, com os mesmos valores e
    datas (1b-Q5 = B) — código da 1b; o BV continua morando no dia que guarda a venda.
22. _(revisão de negócio)_ **Evento cancelado nunca recebe BV automático** (nem na criação, nem
    pelo vínculo~~, nem pelo script~~ — o script saiu com a Q4 = A): ~~o BV do cancelado "depende da
    negociação"~~ _(06/10, 1b-Q2)_ cancelado o evento, o BV cai junto e, se sobrar multa
    contratual (o retido), sai proporcional ao retido, na data original — conta do item 1b sobre
    a linha que o evento já tinha. A guarda está na B3. _(06/10, segunda rodada)_ A multa ao
    elenco não mexe nessa conta (1b-Q10 = A).
23. ~~_(revisão de negócio)_ **O passado muda relatório de mês fechado, e isso é a D15
    acontecendo, não efeito colateral**: cada BV aprovado entra na Planilha do mês do evento, no
    lucro do evento e no custo da DRE daquele mês (agosto e setembro, no espelho). O modo de teste
    do script imprime, por mês, quanto a DRE muda, para o dono aprovar sabendo.~~ _(06/10, segunda
    rodada)_ **Saiu: nenhum mês fechado muda por esta entrega.** Sem lista do passado (Q4 = A), os
    BVs de agosto e setembro (3.3) não entram na Planilha, no lucro do evento nem na DRE desses
    meses. O que fica é a premissa 36.
24. _(crítica de completude)_ **BV não passa a prender o evento na exclusão.** `pode_excluir` e
    o "vazio" da 303 ficam como estão (o dono fechou em 30/09 o que prende um evento; este item
    não reabre). O caso — evento com BV cuja venda voltou a "Valor a definir", sem comprovante,
    contrato nem escalado — tem zero ocorrências e vai como dívida no `docs/05`, com o fato.
    Se o dono quiser que BV pago prenda o evento, é pedido novo.
25. _(crítica de completude)_ **O lucro do painel Financeiro continua sem o BV neste item**
    (lucro por vendedor, tendência mensal e tabela por evento — seção 2), e a diferença para a
    DRE e para o cartão do evento vai como dívida no `docs/05`. A regra já existe (BV é custo:
    099 e D8); o que falta é o código desses três trechos e dos gêmeos Jinja. Corrigir aqui
    muda o número de três quadros de uma tela que este item não toca e pede verify cruzado de
    mais uma tela — cabe melhor no 6b, que já mexe no custo por canal. Se os revisores
    preferirem trazer, é uma tarefa a mais no Núcleo e um cenário a mais no verify.
26. _(crítica de completude)_ **Limites do editor de Acréscimos que este item não muda**: PIX
    vazio quer dizer "mantém" (não há como apagar um PIX, só trocar); BV já pago continua
    editável; a gravação segue apagando e recriando, então o id da linha muda e a Planilha
    aberta desde antes responde "Item não encontrado" até recarregar. Atualizar no lugar
    (mantendo o id) é o que o 1b precisa para a tabela `event_cancellation_bvs` — fica lá.
27. _(crítica de completude)_ **A corrida da criação fica como está.** Dois "Criar evento" do
    mesmo orçamento no mesmo segundo já criam hoje dois eventos (a guarda 1:1 da 273 não tem
    trava); com este item, cada um nasceria com o seu BV. Travar o orçamento na criação é
    correção da 273, não daqui — dívida no `docs/05`.
28. _(crítica de completude)_ **Evento do passado no dia a dia.** Criar evento retroativo de um
    orçamento com BV, ou "Vincular e aplicar" com valores um orçamento a evento sem venda de mês
    já fechado, põe o BV na Planilha e na DRE daquele mês ~~— a mesma consequência que a premissa
    23 descreve para o script, sem a aprovação da lista. Não se bloqueia (a D15 só pede
    aprovação para o retroativo em lote)~~; a frase do relatório diz o mês (F3). _(06/10, segunda
    rodada)_ Não se bloqueia: é venda definida depois do deploy — evento criado depois dele, ou
    evento sem venda que a recebe agora do orçamento, por clique; o "daqui para frente" da
    Q4 = A, não o BV do passado —, e quem o faz digita quem recebe e o PIX (B8). Se o BV de um
    evento que aconteceu antes de entrar no sistema já foi pago por fora, quem fecha a Planilha o
    marca pago, como qualquer BV.
29. _(crítica de completude)_ **Rollback.** Sem migration, reverter o commit basta. O que já
    foi gravado continua válido com o código antigo: as linhas nasceram em reais (o editor
    antigo não as recongela) e a chave `valores_brl` do snapshot é ignorada por quem não a
    conhece. O que volta com o código antigo é o defeito do editor (PIX apagado ao salvar) e a
    falta da obrigação do PIX; _(06/10)_ um BV em % salvo pela régua da Q5 = B seria
    recalculado como "% da venda" no primeiro salvamento com o código antigo.
30. _(06/10, Q1 = B)_ **A proporção vale para os dois lados.** "Se o valor total do orçamento
    mudar, o BV deve acompanhar proporcionalmente": venda abaixo do total encolhe o BV, venda
    acima o faz crescer. No espelho, 14 dos 170 eventos ligados a orçamento têm venda acima do
    "valor antes do desconto" (até 3× — um evento vendido pelo triplo do total de uma duração,
    3.5); nesses, o BV sobe junto. A tela pede atenção sempre que a venda difere do total (F1).
    Se o dono quiser um teto (o BV nunca acima do do orçamento), diz aqui.
31. _(06/10, regra do PIX)_ **"Obrigatório" quer dizer obrigatório**: não há "sem PIX ainda",
    nem pendência, nem PIX "a confirmar" — a gravação que poria o BV no evento é recusada. Quem
    recebe é exigido junto (a Planilha paga a uma pessoa; sem nome sai "(sem recebedor)",
    `financeiro/routes.py:893`). PIX é texto livre, como hoje (CPF, e-mail, telefone ou chave
    aleatória), sem conferir formato; de quem é o PIX é "de quem receberá o BV" — pessoa ou
    empresa, quem a comercial disser. _(revisto na conferência de 06/10: dizia que, sem o PIX em
    mãos, dava para criar o evento "Valor a definir" e lançar o BV depois — um atalho em volta
    de uma regra que o dono chamou de "extrema importância")_ Quem cria evento de orçamento com
    BV e com venda precisa do PIX na hora: a criação é recusada sem ele. O "Valor a definir" é
    para venda que ainda não está definida, não saída para pular o PIX; nele o BV não nasce
    (Q2 = A) e o PIX é pedido quando o BV for lançado (F4).
32. _(06/10, regra do PIX)_ **O BV que já existe sem PIX fica como está** até alguém salvar os
    acréscimos daquele evento; aí o PIX é exigido, como em todo BV (B8, caminho 3). No espelho é
    1 linha (evento 403, com recebedor, sem PIX, a pagar), que continua com o "⚠ falta PIX" na
    Planilha. Nenhuma correção em lote: a regra fala de pôr BV na agenda daqui para a frente.
33. _(06/10, regra do PIX)_ **O formulário Jinja de criação não ganha os campos**: criar pelo
    Jinja (só pelo domínio direto do backend) a partir de orçamento com BV é recusado com flash
    "crie pela tela nova, que pede quem recebe e o PIX". Mexer no template seria "limpar" o
    Jinja de passagem (a remoção está pausada, `docs/decisoes/PARADA_REMOCAO_JINJA.md`).
34. _(06/10, regra do PIX)_ **Deploy cruzado na criação**: backend novo com o bundle antigo em
    cache recusa criar evento de orçamento com BV (o bundle antigo não manda os dois campos) —
    a mensagem pede para recarregar a página. Orçamento sem BV cria normalmente. É uma janela
    de minutos, num deploy noturno; o contrário (bundle novo, backend antigo) é neutro: os
    campos são ignorados e o evento nasce sem BV, como hoje.
35. _(06/10, regra do PIX; revista na conferência de 06/10)_ ~~**O script do passado não pede o
    PIX** […] A regra vale para pôr BV na agenda; estes eventos já estavam nela.~~ ~~A exceção
    contrariava a regra do dono: o script **põe** BV em evento da agenda […] **O script do
    passado também exige quem recebe e o PIX** (se a Q4 mantiver a lista), perguntados no Shell
    para cada evento aprovado.~~ _(06/10, segunda rodada)_ **Saiu com o script** (Q4 = A): não há
    caminho em lote que ponha BV no evento, logo nada a pedir no Shell. Fica a premissa 32 (o BV
    que já está no evento sem PIX).
36. _(06/10, segunda rodada, Q4 = A)_ **O que "não mexer no passado" quer dizer no resto do
    desenho.** (a) Passado é o evento criado e ligado ao orçamento antes do deploy: sem linha de
    BV, fica sem — nenhum caminho a grava (a B7 saiu; a criação é só de evento novo; o "Vincular e
    aplicar" só grava em evento sem venda, e no espelho os 170 ligados a orçamento têm venda; um
    que ainda não tenha e a receba agora do orçamento ganha o BV com ela, como venda nova —
    premissa 28) — e sem alerta (o corte da B9). O dono disse que esses
    BVs já foram pagos por fora do sistema: nada fica devido. (b) Consequência aceita: a comissão
    a pagar desses eventos segue sobre a venda inteira (no espelho, só o 1268: R$ 38,53 em vez de
    R$ 35,03), as pagas ficam como foram (Q3 = A), e a Planilha e a DRE de agosto e setembro não
    ganham esses BVs (3.3). (c) O BV que **já é linha** no evento (o do 403; um BV em % da 273, se
    a 3.7 achar algum em produção) também não se corrige em lote: só segue as regras novas quando
    alguém age naquele evento depois do deploy — salvar os Acréscimos (B6, B8; premissa 32) ou
    mudar a venda (B10) —, e o valor só muda se o BV ainda está a pagar (o pago ou no banco fica
    no valor pago). (d) Ninguém é chamado a lançar o BV do passado; se alguém o lançar à mão
    em Acréscimos, ele entra "a pagar" na Planilha do mês do evento, como qualquer BV, e quem
    fecha a Planilha o marca pago — já saiu por fora. Registrar um dia esses pagamentos no
    sistema seria pedido novo.
37. _(13/10, quarta rodada, Q7 = B)_ **Como o BV em reais convive com o em % no editor do
    evento.** (a) A linha de BV **nova** — e a linha que troca de tipo para BV — nasce com o "%"
    marcado, como o dono pediu para a calculadora na 3b-Q9 = B ("para evitar o engano"); desmarcar
    dá o BV em reais, que a Q7 manteve. Linha que já existe abre como foi gravada. É só o padrão
    da tela: nenhum valor muda por ele. O único BV lançado à mão até hoje (evento 403) foi em
    reais e na base que a D2 recusou (10% da venda cheia) — o padrão em % empurra para a régua
    certa sem tirar os reais. (b) Com um BV em reais e um em % no mesmo evento, o em reais fica
    fora da base do em % (B6), como na calculadora, onde os BVs não se veem (plano 3b, premissa
    41b); zero casos — nenhum orçamento nem evento do espelho tem dois BVs. Não é escolha
    minha: a D2 diz "10% do preço antes do BV e da nota", e um BV não entra na base de outro.
    (c) ~~O BV em reais lançado à mão acompanha a venda que muda depois, enquanto a pagar (B10) —
    a mesma regra do BV em reais da calculadora (3b-Q9 = B); se o dono quiser o valor combinado
    travado no evento, diz aqui.~~ _(conferência da quarta rodada)_ Saiu daqui: é dinheiro de
    quem indicou e as palavras da Q7 não fecham — virou a **Q8** (recomendada A, acompanha).
    _(Sexta rodada)_ Respondida **A**: acompanha, para baixo e para cima, enquanto a pagar (B10).
38. _(13/10, sexta rodada, Q8 = A)_ **"Normalmente o valor não muda" — o que isso quer dizer no
    sistema.** O dono descreveu o caso de todo dia: o intermediador pede "X de BV" e passa à
    cliente o valor cheio + X; a venda já nasce com o BV dentro e não muda depois, e o BV em reais
    fica como foi digitado — a B10 só age quando a **venda** muda depois de o BV estar no evento
    (PIX à vista digitado depois, desconto, dia cortado). Não é exceção à regra nem caso a tratar:
    nenhum código distingue "o caso normal"; é a regra de proporção com a venda parada. O que a
    resposta diz é "se o valor diminuir, [...] deva diminuir proporcionalmente o BV"; subir não foi
    dito, e a Leitura o lê como a A inteira (acompanha também para cima, como a Q1 = B) — se o
    dono quiser o BV em reais travado quando a venda sobe, é ~1 tarefa (o mesmo marcador de origem
    que a B criaria, só para a subida) e a frase "se ao subir ele deve ficar no valor combinado,
    diga" da Leitura cobre.

## 9. Dependências e encavalamento

- **3b (calculadora: desconto e dias)** — o encavalamento de verdade. Mesmos trechos:
  `EventCreatePage.tsx:200-226` e `:428-432`, `ValoresBlock.tsx`, `lib/eventCreate.ts`,
  `_build_orcamento_prefill` (`routes.py:3124-3201`) e `calculate_quote`. **O 3a vai primeiro**
  (linha do plano). O que o 3b herda daqui: (a) a chave `valores_brl` do snapshot — com desconto
  e dias a conta inversa deixa de valer, e é o 3b que passa a escrever o valor certo
  (`valores_brl` continua sendo o BV **cheio**, antes do desconto); (b) _(06/10)_ a resposta da
  **Q1** daqui (B: o BV acompanha o valor final), que o 3b já aplicou no passo 6a e cuja
  pergunta irmã de lá (a antiga 3b-Q2) saiu; a conta é uma só, `bv_que_acompanha` em
  `quote_ops.py` (B2), criada aqui e reusada lá, com o `bruto_Nh` do 3b como denominador quando
  existir; (c) a premissa 7, revista pela Q1 = B (o BV fixo segue o que a calculadora somou —
  ~~se a 3b-Q7 fizer o BV fixo entrar uma vez, a `valores_brl` passa a dizer isso~~ _(13/10)_ a
  3b-Q7 respondeu "o acréscimo manual é colocado por cima de tudo, e o BV é calculado em cima de
  tudo isso": a 3b escreve em `valores_brl` o BV cheio da regra nova (o % sobre a base mais os
  acréscimos manuais) e, para a duração fora das quatro colunas, a B1 chama a função
  `extra_por_horas` da 3b sobre a chave nova `base_4h` (premissa 42 de lá) — sem a chave, a régua
  linear dos orçamentos antigos; a régua do BV em % à mão no evento passa a ter os outros
  acréscimos na base, B6; ~~e o BV em R$ é a 3b-Q9, aberta, na calculadora, e a Q7 daqui, aberta,
  no editor do evento — _conferência de 13/10_~~ _(13/10, quarta rodada)_ e o BV em R$ ficou nas
  duas telas: na calculadora (3b-Q9 = B) entra uma vez, no passo do BV, e o `valores_brl` da
  linha é o valor digitado em toda coluna — a B1 o lê como lê o em %, e a `bv_que_acompanha` o
  encolhe com o desconto, a mesma conta; no editor do evento (Q7 = B) aceita reais e %, e o em
  reais acompanha a venda pela B10 — _(conferência da quarta rodada)_ o lançado à mão, ~~se a Q8
  daqui sair A~~ _sexta rodada_: também (Q8 = A); a 3b não muda em nenhuma resposta);
  (d) _(06/10)_ o
  quadro do Novo evento com quem recebe e PIX obrigatórios (F1), que o 3b cita como dele não
  mexer; (e) _(conferência de 06/10)_ a **B10** daqui (venda que muda depois do BV: o BV a
  pagar acompanha sozinho, pela Q1 = B — era a 3a-Q6, que o 3b cita como aberta e que saiu,
  respondida pela Q1): ~~o "Aplicar PIX à vista" na edição do evento grava a venda nova pelos
  mesmos caminhos~~ _(13/10, 3b-Q2 = C: não há botão — "comercial digitando")_ o PIX à vista que
  a comercial digita no Valor de venda grava a venda nova pelos mesmos caminhos, e o BV acompanha pela `bv_que_acompanha`. O verify cruzado da onda 3
  (orçamento com BV de 10%, nota, desconto e 2 dias → BV do evento, comissão, Planilha, DRE) está descrito lá e aqui
  (seção 6); pela Q1 = B, o BV esperado nele é o proporcional. _(06/10, segunda rodada)_ A
  **3b-Q1 = A** (o desconto em % incide sobre o total — apresentação, transporte, acréscimos e
  nota —, a mesma base do PIX à vista) não muda nada aqui: a `bv_que_acompanha` continua sendo
  desta entrega (B2), com a mesma conta; com o desconto sobre o total, `total ÷ bruto` é
  exatamente `1 − desconto`, e o BV encolhe os mesmos N% (a menos de um centavo de
  arredondamento) — o número que a calculadora mostra é o que o evento grava quando a venda é o
  total.
- **1b (dinheiro do cancelamento)** — toca o BV pelo outro lado: tira o BV de cancelado da
  Planilha (fato 4, mesmas consultas `financeiro_read.py:706-715` e `financeiro/routes.py:
  1042-1052`, que **este item não altera**), planeja guardar o BV do cancelamento numa tabela
  própria (`event_cancellation_bvs`, ligada a `event_acrescimos` por `acrescimo_id`) e conta com
  "1 BV no total" — o plano de lá já avisa que é preciso recontar quando a 099b fizer o BV
  chegar. _(06/10, 1b-Q2)_ O BV do cancelado deixou de ser "negociado caso a caso": cai junto com
  o evento ou, se sobrar multa contratual (o retido), sai **proporcional ao retido**, na data
  original — a mesma ideia
  de proporção da Q1 daqui; a conta do 1b parte do `amount_brl` que a B3 gravou (já na proporção
  da venda) e, como aqui, com quem recebe e o PIX que a B8 exigiu. Com a 1b-Q1 = C (cancelar um
  dia de um evento de vários dias, com devolução parcial), o BV do 1º dia acompanha a venda que
  diminui (Q1 = B e 1b-Q2) pela conta do 1b, não pela B10 daqui — uma conta só, para o BV não
  encolher duas vezes. _(06/10, segunda rodada)_ Três respostas da 1b tocam o BV, e nenhuma muda
  código daqui: a **multa ao elenco** do cancelamento em cima da hora não diminui o BV nem a
  comissão — os dois seguem só a proporção do retido; a multa é custo na DRE e pagamento na
  Planilha (1b-Q10 = A, com a Q8 e a Q9); cancelado só o **1º dia**, a venda e o BV passam ao
  próximo dia que fica, com os mesmos valores e datas (1b-Q5 = B) — é a linha que a B3 gravou
  mudando de dia, no código da 1b; e o **pago a menos do passado** fica quieto (1b-Q7), com o
  acerto daqui para frente virando a **1b-Q12**, ~~aberta~~ _(13/10)_ respondida B (só para mais,
  no próximo repasse; item próprio **1e**, logo depois da 1b). Um ponto de atrito (eram dois; o outro,
  "o script do passado pula cancelado", saiu com o script — Q4 = A): `substituir_acrescimos`
  apaga e recria as linhas (os ids mudam; a B6 daqui não muda isso). _(conferência)_ Há outro, de
  código: o 1b edita as **mesmas funções** da B6 e da B4 — `substituir_acrescimos` vira no-op em
  cancelado (`comercial_ops.py:66`), e o `PUT …/acrescimos` e o `PATCH …/orcamento` passam a
  responder 409 em cancelado (plano do 1b, "Travas no evento cancelado"). Não são "arquivos
  diferentes", como diz o plano de lá: quem subir depois faz rebase, e a recusa do PIX da B8 e o
  409 do cancelado têm de conviver no mesmo `substituir_acrescimos` e no mesmo `PATCH
  …/orcamento` (até lá, a guarda da B3 já não grava em cancelado). _(Costura de 13/10, quarta
  rodada — a 1c-Q11 = C mudou o que a 1b faz no `PUT …/acrescimos` do cancelado:)_ ele deixa de
  ser só 409 — o Superadmin edita valor, recebedor e PIX do BV (1c-Q8 = A) —, e no cancelado a 1b
  **não** passa por `substituir_acrescimos` (apaga e recria as linhas e perderia o vínculo de
  `event_cancellation_bvs` e o estado do BV pago), e sim por `alterar_acrescimos_do_cancelado`,
  por id. A recusa do PIX ausente da B8 tem de valer **também ali** (a regra é do evento com BV,
  vivo ou cancelado); o `substituir_acrescimos` daqui segue sendo o caminho do evento vivo, com o
  no-op/409 do cancelado da 1b na frente. Quem subir depois faz rebase, como acima. _(06/10)_ A Q3 = A ("deixa
  como está os do passado") e a 1b-Q3 (o pago errado no passado fica, salvo o pago a menos —
  _(segunda rodada)_ e, pela 1b-Q7, também o pago a menos do passado fica quieto) dizem o mesmo
  para o BV que entra: ele só baixa a comissão, então a paga a mais fica.
  _(conferência de 06/10)_ Mas o BV que **diminui** sem a venda mudar — o BV em % na base antiga
  da 273, corrigido pela B6 ~~ou pelo bloco 2 da B7~~ (no primeiro salvamento depois do deploy;
  sem lista, Q4 = A) — sobe a comissão devida: se ela já foi paga, foi paga a menos, e ~~pela
  exceção da 1b-Q3 paga-se a diferença. Como achar e pagar é a 1b-Q7 (a lista do pago a menos de
  lá, que lê o BV de `event_acrescimos`, pega esses eventos sozinha).~~ _(06/10, segunda rodada)_
  esta entrega não a acerta (comissão paga não é reescrita). A diferença nasce depois do deploy,
  quando alguém salva os Acréscimos — não é o pago a menos que já existia, que a 1b-Q7 deixou
  quieto (sem lista, sem acerto) —, e se ela é acertada no próximo repasse é a **1b-Q12**, ~~aberta~~
  (ela cita o "BV que diminui" entre as causas; a peça do acerto, se vier, é da 1b ou de item
  próprio, não daqui). Zero no espelho; recontar em produção (3.7). _(13/10)_ **1b-Q12 = B**: é
  acertada — entra no próximo repasse, pelo item próprio **1e** (depois da 1b). Esta entrega não
  muda: deixa a comissão `a_pagar` sincronizada nas duas portas (B6 e B10), que são as que o 1e
  confere.
  Qualquer ordem entre os dois funciona; se o 1b subir antes, o verify daqui ganha um cenário
  "BV vindo do orçamento em evento depois cancelado".
- _(13/10)_ **1e (acerto da comissão que sobe depois do repasse — 1b-Q12 = B)** — item próprio,
  logo depois da 1b, ~~ainda sem plano~~ _(costura de 13/10: plano
  `1e-comissao-acompanha-a-venda.md`, escrito na mesma rodada; noite própria entre a 4 e a 5 da
  ordem A — esta entrega, na noite 1, vem antes. A seção 9 de lá diz o mesmo: a B6 daqui põe a
  sincronização no `PUT …/acrescimos`, e a 1e só a confere; se a ordem mudar, a 1e a põe e esta
  herda. O verify de lá tem o caso, cenário 11)_. Duas portas dele são desta entrega: o salvamento dos
  Acréscimos que diminui um BV em % (B6) e a venda que muda com BV a pagar (B10); nas duas a
  comissão `a_pagar` já sai sincronizada na mesma requisição, e o 1e lê dali a diferença da paga.
  Nenhum arquivo daqui muda por causa dele; se o 1e subir antes desta entrega, o verify daqui ganha
  um cenário "BV diminui depois da comissão paga → diferença no próximo repasse".
  _(Costura de 13/10, quarta rodada)_ A **Q8** daqui (o BV em reais lançado à mão acompanha a
  venda?) muda só o número que a B10 deixa gravado, não a regra da 1e, que lê a base (venda − BV)
  depois da porta — a 1e registrou o mesmo. E a taxa da comissão que as duas portas sincronizam
  passa a ser a da data de venda quando a 1e subir (1e-Q2) — nada aqui. _(Sexta rodada)_ **Q8 =
  A**: o BV em reais encolhe ou cresce com a venda e a base (venda − BV) segue a mesma proporção —
  a 1e confere com o BV em reais como com o em %.
- **6a (marketing: canal do cliente)** — ~~mexe no snapshot do orçamento e no mesmo prefill do Novo
  evento, depois da onda 3~~ _(costura da nona rodada, 14/10 — 6a-Q2: a calculadora não pergunta o
  canal)_ não toca o orçamento (nem snapshot, nem calculadora, nem prefill do orçamento); encosta
  aqui só pela tela do Novo evento e pelo editor de Acréscimos, e **depende** desta entrega (sobe
  depois). A resposta "Indicação do buffet, espaço ou cerimonialista" + "Quem indicou?" (D9) é a
  origem natural do recebedor do BV; fica para lá (premissa 10). _(06/10)_ Com a regra do PIX, ~~o
  "Quem indicou?" do orçamento~~ _(14/10, 6a-Q3 = B)_ o "Quem indicou?" que **a cliente** respondeu
  no formulário vem sugerido no "Quem recebe o BV" da F1 (e, no editor de Acréscimos, a linha de BV
  nova sugere o recebedor a partir do detalhe do canal do evento) — só sugestão, que dá para
  trocar; o PIX continua digitado no evento. A sugestão do 6a lê a chave do prefill que diz que o
  BV vai nascer (F1) — nada a construir aqui.
- **6b (gasto por canal e Desempenho)** — a D8 põe o **BV como custo do canal parceiro**: lê
  `event_acrescimos.is_bv`/`amount_brl`. Só fecha a conta com este item em produção ~~e o passado
  rodado (ou, com a Q4 = A, sem o passado)~~. _(06/10, segunda rodada)_ O passado não entra
  (Q4 = A): os BVs de antes do deploy, pagos por fora, não estão em `event_acrescimos`, e o custo
  do canal parceiro dos meses anteriores ao deploy fica sem eles (fato para o plano do 6b; como
  a tela trata esses meses é de lá). _(06/10)_ Pela Q1 = B o custo do canal é o BV na
  proporção da venda — é o que a linha já guarda; o 6b não refaz conta.
- **2b (EducaManto: tipo + equipe do musical)** — a comissão EducaManto é sobre venda − BV −
  cachês (`comissoes_ops.py:677`); se o 2b criar evento a partir do orçamento EducaManto com
  contratação Manto embutida, o BV de lá é assunto de lá (premissa 18). Sem arquivo em comum além
  de `EventCreatePage.tsx` (o seletor de tipo). _(Costura de 06/10, pedido do plano 2b)_ O alerta
  da 3a-Q2 daqui (B9) lê só o orçamento **comum**; o evento ligado a uma página do orçamento
  EducaManto com BV (o "Vincular orçamento EducaManto" num evento que já existe, venda digitada à
  mão) ganha o mesmo alerta, pela mesma regra, no cartão do 2b (`venda.educamanto.bv_da_pagina`,
  plano 2b, seção 4, "O vínculo posterior"), com o mesmo corte de data da B9 (3a-Q4: só evento
  criado ou ligado depois do deploy). _(13/10, sexta rodada — respostas da 2b, só registro: o
  plano 2b está sendo atualizado à parte.)_ A **2b-Q2 = B** tira o "Vincular orçamento
  EducaManto" (o alerta daqui não ganha esse cartão lá), e a **2b-Q4 = B, "o acréscimo é
  comissão"**: o acréscimo do vendedor da calculadora EducaManto **não é BV** — entra no evento
  como comissão do vendedor (1e-Q7 = B). Nenhuma regra de BV daqui vai ao EducaManto pela 2b;
  a dependência "2b depois da 3a pela 2b-Q4 = E" deixa de existir. Nada muda neste plano.
  _(Costura da sétima rodada, 13/10.)_ A **2b-Q12 saiu B**: a comissão do vendedor EducaManto em
  reais acompanha a venda na mesma proporção enquanto não foi paga — a régua da 3a-Q8 — e a 2b
  **reusa** `bv_que_acompanha` (seção 4, "A conta do BV que acompanha"; premissa 39 da 2b) com o
  valor da página como denominador. A função continua pura e genérica (valor cheio, venda, total);
  se o nome provisório mudar no `/speckit-plan` daqui, a 2b (noite 7) acompanha. A 2b-Q11 = A (a
  comissão do vendedor sai da base dos 5%) e a 2b-Q13 = C (o fornecedor dos técnicos como vaga
  paga; Gasto Extra fora dos 5%) não tocam o BV. Nada mais muda neste plano.
- **1c, 1d, 2a, 4a, 4b, 4c, 5a** — nada em comum (nem arquivo, nem tabela, nem tela).
  _(Costura de 13/10 — salvo uma pergunta aberta na 1c)_ A **1c-Q11** (depois de cancelado, o
  recebedor e o PIX do BV, os reembolsos e o vendedor contam como "dados de venda" que se pode
  mexer?) encosta na regra da B8 daqui (evento com BV exige o PIX de quem recebe): com a A de lá,
  o recebedor e o PIX ficam como estavam no cancelamento — o BV proporcional ao retido vai à
  Planilha com o PIX gravado, e um PIX errado não se corrige depois; com a B ou a C, passam pela
  função dos dados de venda da 1b no `PUT …/acrescimos`, e quem mexe é a **1c-Q8**. Nada muda
  aqui em nenhuma resposta: a recusa do PIX ausente da B8 e o 409 do cancelado já convivem no
  mesmo `substituir_acrescimos` (bloco da 1b, acima). _(13/10, quarta rodada)_ Respondidas: 1c-Q11
  = C (acréscimos, recebedor e PIX do BV são dados de venda editáveis no cancelado) e 1c-Q8 = A
  (só o Superadmin) — o caminho da B ou da C acima; a B8 vale também ali. _(Costura de 13/10,
  quarta rodada: "ali" é a `alterar_acrescimos_do_cancelado` da 1b, por id — não o mesmo
  `substituir_acrescimos`, como a frase acima dizia; a 1c corrigiu a mesma frase lá.)_
- **Migration**: nenhuma; sem conflito de cadeia com 1b, 4b ou 6a/6b.
- **303 (em produção)**: nada é alterado. `event_acrescimos` já cai com o evento pelo cascade do
  modelo; o evento marcado como "sumiu do Google" continua contando como venda (D18), então
  ~~entra normalmente na lista do passado (se a Q4 a mantiver)~~ _(06/10, segunda rodada: sem
  lista)_ vale para ele o mesmo que para os outros, inclusive o corte do alerta da B9; o cartão do sumiço mostra `kpi.bv_total`
  (`SumiuDoGoogleBanner.tsx:139`) e passa a mostrar o BV certo sem mudança.
  _(crítica de completude)_ O evento marcado não tem trava de edição comercial: vincular
  orçamento, digitar a venda e editar acréscimos funcionam nele como em qualquer evento, e a B3
  grava normalmente. Nenhuma tabela nova, logo nada a acrescentar em `_clear_event_side_tables`
  nem na limpeza do sync; o único ponto de contato é o "vazio" que não enxerga BV (premissa 24).
- _(crítica de completude)_ **Grupo (055/246/299)**: no principal tudo funciona (a venda e o
  orçamento moram nele); o satélite recusa os três caminhos com 409 e, na edição completa, não
  grava venda (`event_ops.py:853-854`) — logo nem o alerta da B9 nem o aviso da B10 aparecem em
  satélite. O caso que sobra é o da premissa 21 (agrupar à mão um evento que já tem BV).
- **273 e 301 (em produção)**: este item altera o que o "Vincular e aplicar" grava (B4: BV com
  quem recebe e PIX obrigatórios, B8) e, com a Q2 = A, só o relatório do vínculo em evento com
  venda (diz que o BV não entrou); as regras de autoria da 301 ficam intactas e vêm **antes** da
  checagem do PIX.

## 10. Esteira e tamanho

_(06/10)_ **Nível 1 — reavaliado com as respostas e a regra do PIX.** Três motivos, cada um
bastaria para a escalada da constituição VI ("mais de um domínio", e um pedido que deixou de ser
"ajuste pequeno"):

1. **Dois domínios, agora sem saída barata.** O desenho escreve em `app/calendar/` (com a sua API)
   e em `app/orcamento/` (B2: `valores_brl` e `bv_que_acompanha` em `quote_ops.py`, mais a
   constante do divisor). A saída (a) da crítica de completude (mandar a B2 para a 3b e ficar num
   domínio) perdeu força: o plano da 3b, já com as respostas de 06/10, **conta** com a
   `valores_brl` e com a função do BV que acompanha criadas aqui (passo 6a de lá).
2. **A regra do PIX não é correção da 099.** É regra nova do dono: campo **obrigatório** e
   recusa (400) em dois contratos de escrita (`POST /api/events` e `PATCH …/orcamento`), uma
   recusa nova no `PUT …/acrescimos`, dois campos novos no Novo evento e no "Vincular e aplicar",
   e uma checagem que pode impedir a criação de evento. Não há migration (as colunas existem).
3. **Tamanho**: ~~~27 tarefas, 48 cenários, script em produção (se a Q4 o mantiver) e uma
   dúvida aberta (Q4; a Q6 saiu na conferência de 06/10, respondida pela Q1)~~ _(06/10, segunda
   rodada)_ ~25 tarefas e 44 cenários, em dinheiro, sem script e sem dúvida aberta (Q4 = A)
   ~~_(conferência de 13/10: uma aberta, a Q7 — o BV em reais no evento; +1 tarefa se for só em %)_~~
   _(13/10, quarta rodada: Q7 = B, ~~nenhuma aberta~~; nenhuma tarefa a mais — o editor já aceita
   reais; +1 cenário, o 49: 45; _conferência da quarta rodada_: uma aberta, a Q8 — +1 tarefa se
   for B; _sexta rodada_: Q8 = A — nenhuma tarefa a mais, nenhuma aberta)_ — a
   esteira completa (`plan.md`, `tasks.md`, `/speckit-analyze`,
   `/speckit-converge`) se paga, como a crítica já dizia na opção (b).

_(06/10, segunda rodada)_ A Q4 = A **não muda o nível**: sem o script continuam os motivos 1 e 2,
cada um bastante sozinho.

O número nasce no `/speckit-specify`; "099b" fica como o apelido do item no backlog e nos
caminhos citados neste plano. ~~**Nível 2** (constituição VI): correção de feature entregue (099),
sem migration, sem endpoint novo, sem tela nova.~~ (texto de 01/10, superado.)

**Tamanho M, e é dinheiro** _(refeito em 06/10)_: 7 arquivos de backend (`event_ops.py` volta só
pela B10 — o BV a pagar que acompanha a venda nova), 9 de frontend (a lista da seção 5), 1 verify
com ~~48~~ ~~44~~ 45 cenários (_quarta rodada_: +1, o 49), ~~1 script (se a Q4 o mantiver)~~ nenhum script (_segunda rodada_: a Q4 = A
tirou o do passado e o rito pós-deploy), 5 docs. A Q2 = A **tirou** código (nada cria BV
na venda digitada: saem a passagem "sem venda → com venda" e os contratos novos do `PATCH …/comercial` e do `PATCH
/api/events/<id>`) e pôs o alerta (B9, F4); a regra do PIX pôs a B8 e campos em duas telas; a
Q1 = B pôs só a função da B2 e uma linha na B3; a Q5 = B troca a recusa de BV em % pela conta
inversa (mesmo tamanho). O "P" do plano de setembro contava só a cópia.

**Comandos da esteira (Nível 1)** _(06/10)_: `.specify/feature.json` apontando para a pasta que o
`/speckit-specify` criar → `/speckit-clarify` (~~Q4, se ainda aberta~~ _segunda rodada_: nenhuma
dúvida aberta — confere a spec contra as cinco respostas; ~~_conferência de 13/10_: e a Q7, se
ainda aberta~~ _quarta rodada_: e a Q7 = B, respondida; _conferência da quarta rodada_: e a Q8,
~~se ainda aberta~~ _sexta rodada_: respondida A — confirmar só a leitura "também para cima") → `/speckit-plan` →
`/speckit-checklist` → `/speckit-tasks` (verify **antes** do núcleo) → `/speckit-analyze` →
`/speckit-implement` → `/speckit-converge` → portões → docs → merge quando o dono pedir.
~~Nível 2: pasta `specs/099b-bv-do-orcamento-no-evento/` com `spec.md` curto, branch da `main`,
`/speckit-clarify` só se sobrar dúvida, `verify_099b.py` antes do núcleo, entrada no `docs/03`.~~

**Tarefas (estimativa de 01/10: 16 — superada; a de 06/10 vem logo abaixo da tabela)**

| Fase | Tarefas |
|---|---|
| Preparo | spec.md + ponteiro (1); recontagem em produção das consultas 3.1, 3.3 e 3.7 (1) |
| Verify primeiro | `verify_099b.py` com os cenários de conta e os "devem falhar", vermelho (2) |
| Núcleo | B1 + B2 (2); B3 + B4 nos dois caminhos (2); B5 prefill (1); B6 editor + sync da comissão (2) |
| Frontend | F1 quadro no Novo evento (1); F2 painel Acréscimos (1); F3 painel Orçamento (1) |
| Script | ~~`retroativo_bv.py` + cenários 28–30 (1)~~ _(saiu com a Q4 = A)_ |
| Fecho | portões (typecheck, ruff, tela aberta), docs 01/02/03/04/05 (1) |

_(crítica de completude)_ **A estimativa não bate com o desenho: são 21 tarefas (22 com a
Q2 = B), tamanho M.** O que a tabela não conta: o verify tem 43 cenários, não 30 — três
tarefas, não duas (conta pura; HTTP e "devem falhar"; concorrência, bundle antigo e gêmeo
Jinja) (+1); a B3 ganhou trava, rastro e motivos, e a B4 a dedução com teto (+1 no Núcleo); o
Fecho são três tarefas, não uma — portões e tela aberta; cinco docs com as dívidas novas; a
regressão dos seis verifies do cenário 27 (+2); e o **pós-deploy** não está na tabela: o rito
da D15 (modo de teste em produção por SSH, lista ao dono, reconferência depois do `--execute`)
e a recontagem das consultas 3.1, 3.3 e 3.7 já com o código novo (+1). _(06/10, segunda rodada: o
rito da D15 saiu com a Q4 = A; ver a estimativa abaixo.)_

_(06/10)_ **Estimativa com as respostas: ~26 tarefas, tamanho M.** _(conferência de 06/10: ~27 —
a B10 passou a regravar o BV, com log, comissão e gêmeo Jinja, porque a Q6 saiu respondida pela
Q1; a tabela abaixo já conta assim)_

| Fase | Tarefas |
|---|---|
| Preparo | specify + clarify ~~(Q4)~~ + plan + checklist + tasks + analyze (esteira do Nível 1, ~2); recontagem em produção ~~das consultas 3.1, 3.3, 3.5 e 3.7~~ da 3.7 — o BV em % da 273 que a B6 recalcula (1) _(segunda rodada; a 3.3 não se reconta: seria a lista do passado que a Q4 = A tirou)_ |
| Verify primeiro | conta pura (1); HTTP e "devem falhar", inclusive os do PIX (1); concorrência, bundle antigo, gêmeo Jinja, alerta (1) |
| Núcleo | B1 + B2 com `bv_que_acompanha` (2); B3 + B4 com a proporção, trava e rastro (2); B5 prefill (1); B6 editor com a Q5 = B + sync da comissão (2); B8, a regra do PIX nos três caminhos (2); B9 alerta, com o corte da Q4 = A (1); B10, o BV a pagar acompanha a venda nova — regravar, log, comissão, gêmeo Jinja (2) |
| Frontend | F1 com os campos obrigatórios e o aviso de proporção (1); F2 com a régua da Q5 e o PIX obrigatório (1); F3 com os campos no "Vincular e aplicar" (1); F4 alerta em três lugares + `aviso_bv` (1) |
| Script | ~~`retroativo_bv.py` + cenários 28–30 (1)~~ — saiu com a Q4 = A (0) |
| Fecho | portões e tela aberta (1); docs 01/02/03/04/05 com as dívidas (1); regressão dos verifies do cenário 27 (1); ~~pós-deploy da D15, se houver lista (1)~~ saiu com a Q4 = A |

~~Com a Q4 = A saem duas (script e pós-deploy): ~25.~~ ~~Com a Q6 = A, a B10 cresce (regravar,
log, comissão, gêmeo Jinja): +1.~~ (já contado: a Q6 saiu, e a B10 é esse desenho.)
_(06/10, segunda rodada)_ **A Q4 = A saiu: ~25 tarefas** — 3 de preparo, 3 de verify, 12 de
núcleo, 4 de frontend, 3 de fecho. Saíram o script e o pós-deploy da D15; o corte da B9 cabe na
tarefa da B9.

_(crítica de completude)_ **Nível: ponto a fechar antes de abrir a pasta.** A escalada da
constituição VI é "se a correção precisar de migration ou tocar um segundo domínio, vira
Nível 1 antes de codar", e a justificativa acima só responde por migration, endpoint e tela.
O desenho **escreve** em dois domínios: `app/calendar/` (com a sua API) e `app/orcamento/`
(B2: chave nova no snapshot que `calculate_quote` grava, e a constante do divisor — premissa
19 —, que ainda puxa `app/educamanto/pricing_ops.py`). Duas saídas, as duas sem mudar o que o
dono recebe:
(a) **ficar no Nível 2 com um domínio só** — a B2 sai daqui e nasce no 3b, que já reescreve
`calculate_quote` e é quem precisa dela (até lá a fórmula não muda, e a conta inversa da B1 é
exata, a menos de R$ 0,01 em meio centavo — 3.6); a B1 **importa** o divisor de onde ele já
está, sem movê-lo; saem o cenário 7 e a leitura de `valores_brl` na B1, e a premissa 4 fica com
uma fonte só;
(b) **assumir Nível 1** — com 22 tarefas, 43 cenários, script em produção e cinco dúvidas, a
esteira completa (`plan.md`, `tasks.md`, `/speckit-analyze`, `/speckit-converge`) se paga; aí o
número nasce pelo `/speckit-specify` (não é mais "099b") e o `spec.md` curto não serve.
A (a) é a menor; a (b) é a mais segura para dinheiro. É decisão de esteira, não de negócio —
fica para quem abrir a spec, com o dono podendo "chamar de feature" (constituição VI).
_(06/10)_ **Fechado pela (b)**: Nível 1 — os motivos estão no começo desta seção.

**Migrations**: nenhuma (as colunas de quem recebe e PIX já existem em `event_acrescimos`).

**Scripts que o dono roda no Shell do Render**: **nenhum** _(06/10, segunda rodada: a Q4 = A
tirou o `retroativo_bv.py` e o rito da D15 — modo de teste por SSH, lista ao dono com quem recebe
e o PIX de cada evento, `--execute` no Shell e reconferência)_. O que sobra de operação é só
leitura e do agente: antes do deploy, a recontagem da 3.7 em produção (diz se existe BV em % da
273 que a B6 vai recalcular no primeiro salvamento).

**Deploy sugerido**: à noite, no lote da onda 3. Pode subir **antes** do 3b, sozinho (não
depende dele e reduz o que o 3b precisa mexer no prefill); se os dois ficarem prontos juntos,
sobem no mesmo deploy, com o verify cruzado. A calculadora é a primeira a sangrar no minuto de
502 — por isso fora do horário. Backend e frontend podem subir em qualquer ordem (premissa 2);
_(06/10)_ com a regra do PIX, o bundle antigo em cache recusa criar evento de orçamento com BV
até recarregar a página (premissa 34) — mais um motivo para o deploy noturno.

_(06/10, segunda rodada)_ **O que sobe na noite 1** (variante A do `ENCAVALAMENTO.md`, com a
1d): **só código** — backend e frontend desta entrega, sem migration, sem script e sem rito
depois do deploy; nada fica para o dono rodar. Dois passos de operação, os dois do agente: o
último commit antes do merge leva o momento do deploy na constante do corte da B9 (nunca depois
do deploy: esconderia o alerta de evento novo), e, antes do push, a recontagem da 3.7 em
produção, só leitura. Depois do push, a sonda de sempre por um endpoint `/api/`.

## 11. Conferência

_(a preencher pelos revisores)_

### Conferência de código — 02/10/2026

_Concluído (fecho no fim do bloco). Base conferida: `main` em `f6ad283`, espelho `manto_local`
pelo atalho de leitura. (retomado em 02/10: a parte 1 foi gravada por um revisor cortado pelo
limite de uso; as partes 2 e 3 e o fecho são da retomada e não refazem a parte 1.)_

**Parte 1 — seção 2 e citações de arquivo:linha (gravada).** Abertos nesta base, linha a linha:
`quote_ops.py` (95-107, 134-137, 311-343, 345-360, 362-368, 370-372, 374-387, 547, 575-578),
`constants.py:37`, `calendar/routes.py` (856-883, 955-956, 1750-1755, 3124-3201, 3273-3305,
3308-3379, 3382-3395, 3775-3780, 3833-3837, 3939-3964), `orcamento_evento_ops.py` inteiro,
`comercial_ops.py:66-117`, `agenda.py:182-194`, `agenda_write.py` (68-74, 779-806, 1229-1330,
1465-1502), `agenda_read.py` (390-406, 531-546, 933, 1030), `comissoes_ops.py` (623-633,
670-684, 852-865, 879-901), `financeiro_read.py` (566, 670, 706-715), `financeiro/routes.py`
(225-227, 870-901, 1042-1052, 1178-1185), `financeiro_write.py:158-172`, `models.py` (340,
360-363, 1841-1875), `event_ops.py` (704-737, 861), `group_ops.py:45-52`, e no frontend
`EventCreatePage.tsx` (200-226, 420-436), `lib/eventCreate.ts` (66, 146), `lib/eventOps.ts:276`,
`lib/agenda.ts` (223, 280), `lib/orcamento.ts:76`, `ColecoesComerciaisPanel.tsx:1-200`,
`ComercialSection.tsx` (517, 543-763), `ValoresBlock.tsx:196-201`, `AcrescimosEditor.tsx:24-27`,
`PagamentoItemViews.tsx:51-58`, `SumiuDoGoogleBanner.tsx:139`. Docs e specs abertos: `docs/00`
(203-205), `docs/02` (371, 503-504), `docs/04` (247-249, 370), `docs/05` (259, 351, 358),
`specs/099` (48-49, FR-002 a FR-006), `specs/103` (cenário 4), `specs/273` (§Decisões, item 4),
`verify_273.py` (126, 363, 492), `PLANO_BACKLOG_SETEMBRO.md` (linhas 33-45, 84-100, 114-116, 139,
150-152, 172). Commit `976cb31` conferido por `git log`/`git show` (21/07/2026, já nascia com
`acrescimos: []`).

Refutado e corrigido no lugar (parte 1):

- "o `PUT` existe desde a 253" → o `PUT /api/events/<id>/acrescimos` é da **251** (commit
  `46fd077`, 20/08/2026; `verify_251` em `scripts/db/`); a 253 (commit `53da3a4`) trouxe o
  editor React. A premissa 11 ("sai como `253b`") continua coerente: o defeito do PIX é do editor.
- "o escalar `acrescimo_value` … nenhuma conta o lê" → nenhuma conta **do app**; o auditor
  financeiro (`scripts/auditor/collect.py:310-322`) soma o escalar no "esperado" do alerta
  "recebido maior que a venda".
- chip "Falta o PIX" → o texto do chip é "⚠ falta PIX" (o `title` é que diz "Falta o PIX de quem
  recebe o BV"); linhas `:51-54` → `:51-58`.
- `financeiro_write.py:158-169` → `:158-172`; `financeiro/routes.py:1178-1184` → `:1178-1185`
  (o commit fica na linha seguinte); `ComercialSection.tsx:543-729` → `:543-763` (a frase do
  relatório, que a F3 muda, está em `:751-760`).

**Parte 2 — números da seção 3 (gravada; retomada em 02/10).** As oito consultas da seção 3
foram rodadas de novo pelo atalho de leitura e **reproduzem**: 3.1 (35 orçamentos com BV; 33 em
%, todos de 10%; 2 fixos; 14/10/11 por mês; 2.484 orçamentos; 10 com nota; 0 personalizados — a
chave do snapshot é mesmo `personalizado_ativo`, `quote_ops.py:552`; 2 com duração extra, os dois
em %; 19 sem memória; 177 orçamentos com alguma linha; a tabela de tipos), 3.2 (5 linhas, 1 BV,
evento 403, R$ 827,80 fixo, com recebedor e sem PIX, `nao_pago`; comissão do 403 de R$ 186,26
paga; última linha de 30/07), 3.3 (os três eventos, valor a valor; as contas de comissão a 2,5%:
34,85 / 11,26 / 0,25; os dois com 5% de desconto), 3.4 (32 sem evento, 15 com evento com venda
no dia, as duas linhas 1666×1203 e 2020×1268), 3.5 (170 / 74 / 147 / 71; os 170 têm
`source = 'platform'`), 3.6 (15 orçamentos; 1h e 4h ao centavo), 3.7 (zero uso com valores), 3.8
(evento 1172, R$ 8.630,00; 1.109 snapshots, último de 01/07). Conferidos também os números
citados fora da seção 3: o exemplo do contrato do prefill (127,00 / 147,50 / 157,00 / 166,00 é o
orçamento 2031), os R$ 140,13 da Q1, os R$ 200,00 do 1203/1666 e o "nenhum Gasto Extra com BV
na descrição" da Q5 (a única descrição que contém as letras "BV" é uma compra de pedraria, não
repasse).

Refutado e corrigido no lugar (parte 2):

- 3.6 "igual ao centavo" valia só para as duas colunas que a consulta mostra (1h e 4h). Rodando
  as quatro durações: 2h bate nos 15; **3h difere em R$ 0,01 em 4 dos 15** (meio centavo: a
  memória arredonda em `float`, a conta inversa em `Decimal`). Corrigidos a 3.6, o cenário 6 do
  verify (dizia "exatamente … nas quatro durações": nasceria vermelho) e a premissa 4 (as duas
  fontes da B1 podiam dar valores diferentes para o mesmo orçamento).
- 3.7 "só dois vínculos" → são dois registros "Reaplicou o orçamento" (o prefixo de
  `orcamento_evento_ops.py:422`); nenhum "Vinculou" no espelho.

**Parte 3 — comportamento, desenho (seções 4 a 10) e o que faltava (gravada; retomada em
02/10).** Comportamento provado lendo a função, não a docstring: `calculate_quote` (acréscimos,
nota, duração extra, personalizado, snapshot e `save_quote_history`); `_build_orcamento_prefill`;
`_criar_acrescimos_do_orcamento` e seus dois únicos chamadores; `_create_event_row` /
`_create_event_core` (ordem: Google → linha → acréscimos → comissão → commit → e-mail de ensaio) e
os dois chamadores do núcleo (API `agenda_write.py:895`, Jinja `routes.py:4035`);
`orcamento_evento_ops.py` inteiro; `substituir_acrescimos` e os dois chamadores; o `PUT` dos
acréscimos e o `PATCH` do orçamento (ordem 404 → 403 → 409 satélite; a guarda de autoria da 301);
`_event_bv_total`, `_event_commission`, `_sync_commission_payment`, `_resync_pending_commissions`;
`_compute_drg` (um só, usado pelo React e pelo Jinja); as duas consultas da Planilha,
`_build_bv_items` e o "marcar pago"; `_serialize_acrescimos` e `show_comercial`;
`_clear_event_side_tables` / `_delete_event` (a tabela `event_acrescimos` **não** está na limpeza
manual: cai pelo cascade do ORM, como o plano diz) e `sumico_ops.py` (não lê acréscimo); o editor
React (`ColecoesComerciaisPanel.tsx:38-172`) e o painel Orçamento. Decisões e planos vizinhos
abertos: D2, D3, D5 (e a premissa do plano), D8, D9, D15, D18 no `PLANO_BACKLOG_SETEMBRO.md`
(`:84-100`, `:112-116`, `:139-146`); o 1b (`:191`, `:307-309`, `:347`, `:547`, `:569`, `:709`,
`:1085-1090`), o 3b (Q2 e Q7, verify cruzado em `:728-730`) e o `ENCAVALAMENTO.md`. `verify_273`
15/15 e `verify_267b` 8/8 conferidos pelo `docs/03` (`:1577-1578`, `:1668`). A linha BV do evento
403 nasceu mesmo pelo formulário Jinja (o `EventLog` de 03/07 é "Atualizou dados comerciais", a
frase de `routes.py:952`, que só o gêmeo Jinja escreve). `AcrescimoInput` (`lib/eventOps.ts:276-283`) já tem `descricao` e
`bv_pix`: a F2 não precisa mexer nesse arquivo.

Refutado e corrigido no lugar (parte 3):

- "6 de frontend" (cabeçalho e seção 10) → a lista da seção 5 tem **7** arquivos de frontend.
- B7, "no molde do `backfill_data_da_venda.py` (… `MANTO_SEM_THREADS=1`)" → o molde só faz
  `setdefault` de `FLASK_ENV` (`:36`); a chave das threads é posterior e o script novo a define.
- Seção 2, o escalar `acrescimo_value` "é gravado (`routes.py:3349`, `event_ops.py:861`)" → é
  gravado em quatro lugares: também pela 273 (`orcamento_evento_ops.py:305`) e pelo gêmeo Jinja
  (`routes.py:844`).

O que faltava e foi acrescentado (curto, no lugar):

- Seção 2: **BV em evento que vira satélite** (fica na Planilha e no cartão, sai da comissão e
  da DRE, e não é mais editável); o **rótulo = `descricao`** no tipo "Outro" e os limites de
  coluna (200 / 40); o **segundo chamador de `calculate_quote`** (EducaManto) e a constante
  `NF_DIVISOR` que já existe.
- B3: a função **não pode levantar erro** — roda depois do `insert_event` do Google (órfão, caso
  da 254); cortar `descricao`/`tipo`, pular linha inválida.
- Seção 6, cenário 27: os verifies locais que de fato exercitam o editor e o orçamento com BV
  (`verify_249`, `verify_251`, `verify_210`, em `scripts/db/`). Nenhum verify existente quebra.
- Premissa 8: o **buraco do "Valor a definir"** (evento já ligado a orçamento com BV que recebe o
  valor digitado depois: nenhum caminho da B4 grava o BV).
- Premissa 19: reusar a constante do divisor da nota que já existe no EducaManto.
- Seção 9, 1b: o 1b edita as **mesmas funções** da B6 e da B4 (`substituir_acrescimos`, `PUT
  …/acrescimos`, `PATCH …/orcamento` com 409 em cancelado) — não são "arquivos diferentes".

Observações sem edição (para quem implementa): a premissa 17 ("sem conta de dinheiro no
navegador") vale para o quadro novo — a tela já calcula no navegador o **preço** da duração extra
que não é a do orçamento (`EventCreatePage.tsx:751-756`); o comentário de `quote_ops.py:528-529`
diz que a memória vai no `form_snapshot`, mas ela vai no `quote`, isto é, no `result_snapshot`
(é onde as consultas da seção 3 a leem); a B2 ("a mesma lista da memória") e a premissa 4
corrigida (arredondar pela régua da B1) têm de ser lidas juntas.

**Fecho do bloco (02/10/2026).**

- **Afirmações conferidas**: cerca de 227 — parte 1, ~105 citações de arquivo:linha, doc, spec e
  commit (pela lista do revisor anterior, não recontadas); parte 2, 88 números da seção 3 e das
  dúvidas; parte 3, 34 afirmações de comportamento, contrato, decisão e plano vizinho.
- **Refutadas e corrigidas**: 11 (6 na parte 1, 2 na parte 2, 3 na parte 3) — listadas acima em
  "o que dizia → o que é".
- **Não conferidas** (ficam como estão no texto):
  - a recontagem em produção das consultas 3.1, 3.3 e 3.7 e o uso real do "Vincular e aplicar"
    com valores desde 03/09 — depende de produção (o espelho é o dump de 30/09);
  - `verify_273`, `verify_267b` e `verify_301` "continuam verdes" — não rodei script do projeto;
    15/15 e 8/8 vêm do `docs/03`, e o `verify_301` não tem contagem registrada aqui;
  - "o classificador bloqueia `--execute` por SSH" e o caminho `.venv/bin/python` no Render —
    conferidos só contra o texto do plano de setembro e o cabeçalho do `backfill_data_da_venda.py`;
  - o comportamento com bundle antigo em cache e deploy cruzado (premissa 2) — raciocínio sobre o
    código, sem rodar o app;
  - se os BVs do passado já foram pagos por fora (Q5) — só o dono sabe.
- **Correções que mexem na base de uma dúvida da seção 7** (para o revisor de negócio):
  - **Q4** — o buraco da premissa 8: a pergunta cobre "vincular a evento com venda", mas não o
    evento **já vinculado** que nasceu "Valor a definir" e recebe o valor digitado depois. Com a
    Q4 = A ou C esse evento nunca ganha o BV sozinho; com a B, só se alguém apertar "Aplicar ao
    evento". Vale decidir se a pergunta (ou uma opção dela) cobre esse caso.
  - **Q1 e Q2** — nenhuma base mudou; os números (74 de 170, R$ 147,50 × R$ 140,13, zero BV em %
    à mão, evento 403) reproduzem.
  - **Q3** — números reproduzem (R$ 11,26 e R$ 0,25 pagos a mais; 38,53 → 34,85).
  - **Q5** — "nenhum Gasto Extra com BV na descrição" reproduz.
  - Fora das cinco: o **BV de evento que vira satélite** (seção 2) é regra que o código hoje
    resolve pela metade; se passar a acontecer, é decisão de negócio (o BV do satélite sai ou não
    da base da comissão do grupo) — não escrevi pergunta, só o fato.

### Revisão de negócio e das dúvidas — 02/10/2026

_Concluído (fecho no fim do bloco). Só este arquivo foi editado; código, git e banco, só leitura._

**Lido antes de mexer**: o arquivo inteiro, inclusive o bloco da conferência de código; a tabela
"Decisões do dono" (D1–D36) e as "Premissas minhas" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`
(`:79-127`); a seção 7 do 3b (a 3b-Q2 é a mesma decisão da Q1 daqui; a 3b-Q7 é a Duração
extra); as decisões da 273 (`specs/273-orcamento-para-evento/spec.md:78-93`) e a D1 do programa
do funil (`specs/266-costuras-funil/ondas-2-4-plano.md:1541`); a FR-003 e a FR-007 da 099.
Nenhuma "Resposta do dono" estava preenchida.

**A numeração das dúvidas mudou** (ordem: da que mais pesa para a que menos pesa). O bloco da
conferência de código, acima, usa a numeração **antiga** e não foi reescrito (append-only):

| Antes | Agora | Dúvida |
|---|---|---|
| Q1 | **Q1** | BV com desconto na venda (igual) |
| Q4 | **Q2** | BV em evento com venda digitada à mão (ampliada) |
| Q3 | **Q3** | Comissão já paga no passado (igual) |
| Q5 | **Q4** | BV do passado: "a pagar" ou "pago" |
| Q2 | **Q5** | BV em % lançado à mão |

Fora deste arquivo ficaram citações da numeração antiga, que este papel não pode editar:
`DUVIDAS.md` (é gerado da seção 7: regerar) e `ENCAVALAMENTO.md` — `:254` e `:428-429` ("3a-Q4",
agora 3a-Q2), `:422` e `:491` ("3a-Q2", agora 3a-Q5). As citações de 3a-Q1 e 3a-Q3 de lá
(`:193`, `:490`, `:492`) e a do 3b (`:810`) continuam certas.

**1. Decisões (D1–D36, o que o dono já contrariou, respostas de 30/09).** O desenho respeita a
D2 (B1 devolve os R$ 100,00 do exemplo; nenhum caminho novo calcula sobre a venda) e a D15 (B7:
lista, aprovação por id, modo de teste, Shell do Render). D3/D4/D5 são do 3b; D8 é do 6b; a D18
está respeitada (evento marcado "sumiu do Google" entra na lista do passado). Nenhuma das
respostas de 30/09 toca este item.

- **Conflito corrigido — BV automático em evento cancelado.** O dono já disse que o BV do
  cancelado "depende da negociação" (D26; correção só pelo Superadmin, D36). O script já pulava
  cancelado, mas a B3/B4 não: hoje nada impede vincular um orçamento a evento cancelado
  (`set_event_orcamento` e o `PATCH …/orcamento` não olham `cancelled_at`; o 409 é do 1b), e com
  a Q2 = B o BV cairia sozinho na Planilha de um cancelado. Corrigido: guarda na B3 (evento
  cancelado não é tocado por nenhum caminho), premissa 22, cenário 15 do verify e a nota da
  seção 9.
- **Nenhuma pergunta reabre decisão.** A Q1 não reabre a D2: a D2 não fala de desconto, e a
  opção recomendada é a leitura literal dela. A Q2 não reabre a D1 da 273 ("não sobrescreve
  venda existente"): em nenhuma opção a venda digitada muda — o texto agora diz isso. A Q5
  mantém a opção "% da venda" porque a D2 fala do BV **que vem do orçamento**; o texto agora diz
  que é o número que a D2 recusou. A Q3 ganhou o contexto da D14 (no cancelamento, comissão paga
  a mais é descontada no repasse seguinte) para o dono não decidir sem lembrar dela.

**2. Cada dúvida da seção 7.** As cinco são decisão de negócio (regra do dinheiro ou destino do
que já está no banco); nenhuma é técnica; nenhuma é respondida pelo código ou pelo espelho;
nenhuma já estava decidida. Todas tinham "Por que importa", "Recomendado", opções excludentes e
"Resposta do dono". **Nenhuma removida.** O que mudou no texto:

- **Q1** — acrescentado que a mesma resposta vale para a 3b-Q2 e para a lista do passado.
- **Q2** (era Q4) — reescrita para cobrir os dois casos de venda digitada à mão (ver item 3);
  diz que a venda não muda e que a comissão passa a ser sobre a venda menos o BV.
- **Q3** — contexto da D14.
- **Q4** (era Q5) — acrescentado o que vale para qualquer opção: o BV aprovado nasce sem o nome
  de quem recebe e baixa o lucro da DRE de mês fechado (conferido: a DRE escolhe os eventos pela
  data do evento, `financeiro/routes.py:277-278`, e soma o BV pago ou não, `:225-227`).
- **Q5** (era Q2) — título em pergunta inteira; foi para o fim (zero casos no espelho).

**3. Regra de negócio escondida nas seções 4 e 8.**

- **Virou pergunta**: o "buraco" da premissa 8 (evento já ligado a orçamento com BV que nasce
  "Valor a definir" e recebe o valor digitado depois). Entrou na Q2, que passou a perguntar
  pelos dois casos; a B4, a F3, a seção 5 (`event_ops.py`, só com a Q2 = B), o cenário 15 e a
  seção 10 (17 tarefas, três contratos se Q1 = C e Q2 = C) dizem o que cada resposta grava. Com
  a B, o BV só é gravado na passagem de "sem venda" para "com venda", para não recriar a linha
  que a comercial apagou de propósito. Conferido no espelho: nenhum evento ligado a orçamento
  está sem venda (0 de 170) e nenhum evento vindo do Google tem orçamento ligado (0 de 61 com
  venda) — a Q2 é sobre o que vai passar a acontecer, não sobre estoque.
- **Ficou premissa, agora dita às claras** (regra de dinheiro com zero casos, ou comportamento
  que já existe — não vale uma pergunta ao dono, mas ele precisa poder discordar):
  premissa 7 (BV fixo × Duração extra: o preço antigo cobrou o BV multiplicado, o repasse é o
  valor combinado; o lado do preço é a 3b-Q7); premissa 20 (o BV é calculado uma vez e não
  acompanha correção posterior da venda — é o "congelado no save" de hoje); premissa 21 (BV em
  evento que vira satélite: fora do item, dívida no `docs/05`; os dias adicionais do 3b não
  criam o caso); premissa 22 (cancelado); premissa 23 (o passado muda a DRE de mês fechado; o
  modo de teste do script passa a imprimir o total por mês — B7).
- **Olhadas e mantidas como estão**: premissa 5 (vão todas as linhas — é a FR-003 da 099; as
  que não são BV já contam na venda, FR-007, e a linha é só registro); premissa 6 (orçamento
  personalizado não somou acréscimo: é a D2 ao pé da letra, zero casos, e a tela avisa);
  premissa 9 (evento com acréscimo não é tocado: o "nunca apaga" da 273); premissa 10 (quem
  recebe e PIX na aba Comercial: é o que a ajuda da calculadora já promete); premissa 11 (o
  conserto do editor é defeito, não regra); B7, bloco 2 (BV já pago na base antiga só é listado:
  zero casos no espelho; se a produção trouxer algum, o dono vê na lista antes de qualquer
  gravação).

**4. Perguntas que faltavam.** Percorridas as histórias do desenho (criar evento do orçamento;
"Vincular e aplicar"; vínculo em evento com venda; editar acréscimos; lista do passado;
Planilha, DRE e comissão): **nenhuma pergunta nova**. O que estava em aberto ou coube numa
dúvida existente (o buraco, na Q2; o efeito na DRE e a falta de recebedor, na Q4) ou é
consequência de decisão já tomada (a comissão de quem vendeu cai nos eventos com BV — é a 099;
o BV de cancelado — é o 1b) ou nunca aconteceu (premissas 7 e 21). Quem vê o quê não muda: o
quadro do Novo evento é de quem cria evento (Comercial e Superadmin), o PIX de quem recebe só
vai a quem já o digita (Comercial, Financeiro, Superadmin), e cliente e elenco continuam sem
ver BV.

**Fecho (02/10/2026).** Removidas: 0. Acrescentadas: 0. Viraram pergunta: 1 (o buraco da
premissa 8, dentro da Q2). Viraram premissa: 0 das dúvidas; 4 premissas novas (20 a 23) e a 7
reescrita. Conflitos com decisão corrigidos: 1 (BV automático em cancelado). **Dúvidas no
fim: 5** (Q1 a Q5, sem buracos, na ordem de peso). Não conferido por este papel: a recontagem em
produção (segue pendente, como no bloco anterior) e o texto do `ENCAVALAMENTO.md`/`DUVIDAS.md`,
que ficaram com a numeração antiga.

### Crítica de completude — 02/10/2026

_Concluído (fecho no fim do bloco). Só este arquivo foi editado; código, git e banco, só
leitura. Base: `main` em `f6ad283`, espelho `manto_local`. Os acréscimos no corpo do plano levam
a marca "(crítica de completude)"; nada do que existia foi reescrito._

**Lacunas preenchidas** (onde → o que faltava):

- **Seção 2, sete fatos novos** (todos abertos nesta base): o status `no_banco` do BV e da
  comissão (pagamento programado); o lucro sem BV em três lugares do painel Financeiro, React e
  Jinja; BV não prende o evento na exclusão (`pode_excluir` e o "vazio" da 303); o terceiro
  lugar que grava a venda (gêmeo Jinja `_handle_update_comercial`); a duração pela agenda sem
  teto (dia inteiro = 24h) e o `duracao` ausente valendo 1h, com a contagem do espelho (7 de 147
  com horas ≠ duração vendida; 5 de 61 eventos do Google com venda acima de 4h, 3 de dia
  inteiro); as duas corridas que já existem (guarda 1:1 sem trava; Planilha marca BV pago pelo
  id que o editor troca); e o bundle em cache que não manda `descricao`.
- **B1 (erro)**: entradas ruins (total zerado, base ≤ 0, negativo) saem vazias, sem erro; zero
  casos no espelho, conferido por consulta.
- **B3 (concorrência e rastro)**: trava `FOR UPDATE` no evento antes de "já tem linha?" (dois
  vínculos no mesmo segundo dobrariam o BV); a função devolve o que criou ou o motivo de não
  criar, e todo caminho automático escreve `EventLog` (a criação hoje não deixa rastro do BV).
- **B4**: "venda de verdade" pela fonte única `sem_valor_de_venda` (cobre o R$ 0,01 legado);
  dedução da duração **com teto** (dia inteiro multiplicaria o BV por 6) e `duracao` ausente;
  o gêmeo Jinja `_handle_update_comercial` na Q2 = B; trocar/desvincular orçamento não mexe no
  BV e o relatório avisa.
- **B6 (deploy cruzado e erro)**: item sem a chave `descricao` (bundle em cache) mantém a
  descrição — senão some a origem e o rótulo das linhas "Outro"; status `no_banco` preservado;
  a recusa da Q5 = C é validada antes do `delete`, e o gêmeo Jinja faz `rollback` antes do flash;
  os limites que ficam (PIX só se troca, BV pago editável, id muda).
- **B7 (script)**: `no_banco` conta como pago; `audit` no `--ja-pagos`; "não calculável"; id da
  linha impresso e como desfazer; nada externo a travar (XIV).
- **Contratos**: `relatorio_orcamento.acrescimos_ignorados` (motivo de não ter gravado) e o
  `relatorio_orcamento` opcional nas respostas do `PATCH …/comercial` e do `PATCH /events/<id>`
  na Q2 = B (sem ele a tela não consegue dizer "BV de R$ X aplicado").
- **Frontend**: BV em % já existente abre em reais na Q5 = C; a frase do relatório diz duração,
  mês da Planilha quando o evento é de mês anterior (evento no passado) e o efeito na comissão
  (a tela de Comissões não mostra a base, `ComissoesPage.tsx:254-259`); estados de erro e vazio
  do quadro da F1.
- **Papéis (XIII)**: tabela "quem vê, quem edita" com os nove papéis de `RoleName`, o portal e o
  público; a impersonação; e o fato de que, na Q2 = B, o BV nasce por dois endpoints sem a
  guarda de autoria da 301.
- **Gêmeos Jinja**: o que fica igual na criação, no `_handle_update_comercial`, na Planilha e
  no detalhe.
- **Mobile (X)**: não se aplica — dito no plano.
- **Docs**: cinco dívidas novas no `docs/05`, a invariante e o `no_banco` no `docs/04`, o que
  **não** muda (`docs/00`, gates do `docs/01` §4.3, `specs/103`, skill `financeiro`).
- **Seção 5**: `routes.py` também pelo `EventLog` da criação e pelo gêmeo Jinja;
  `agenda_write.py` também pelas duas respostas da Q2 = B.
- **Seção 6**: 13 cenários novos (31 a 43) — os "deve falhar" dos dois endpoints da Q2 = B, da
  autoria da 301, do 401 e do "marcar pago"; concorrência; bundle antigo sem `descricao`; erro
  sem estrago; duração ausente e dia inteiro; trocar orçamento e voltar a "Valor a definir";
  rastro; entradas ruins; sumido do Google (303); evento no passado; gêmeo Jinja. E a montagem
  do verify: evento R&I (SHOW cria ensaio e vaga do técnico), edição com o Google dublado.
- **Seção 8**: seis premissas novas (24 a 29) — BV não prende o evento na exclusão; o lucro do
  painel Financeiro segue sem BV (dívida; sugerido para o 6b); limites do editor que ficam; a
  corrida da criação fica como está; evento do passado no dia a dia; rollback.
- **Seção 9**: o evento marcado "sumiu do Google" não tem trava de edição comercial (a B3 grava
  nele) e nenhuma tabela nova entra na limpeza; o que acontece em grupo (principal funciona,
  satélite recusa ou não grava venda).
- **Seção 10 (tamanho)**: a estimativa de 16/17 tarefas não bate — são **21 (22 com a
  Q2 = B)**, tamanho M: verify com 43 cenários, B3/B4 maiores, Fecho em três e o pós-deploy da
  D15 que não estava na tabela.
- **Seção 10 (nível)**: o desenho escreve em dois domínios (`app/calendar/` e `app/orcamento/`,
  pela B2 e pela constante), e a escalada da constituição VI manda Nível 1 nesse caso; a
  justificativa do Nível 2 não tratava disso. Registradas as duas saídas: (a) B2 vai para o 3b
  e o item fica num domínio só; (b) Nível 1, com número novo. Não mexi no cabeçalho.

**Passado pela lista e sem lacuna** (para ninguém refazer):

- *Vazio*: orçamento sem acréscimo (`linhas: []`, cenários 8 e 24), evento sem orçamento
  (cenário 23), orçamento personalizado (cenário 5) — já cobertos.
- *Evento cancelado*: guarda na B3, premissa 22 e cenário 15 — já cobertos pela revisão de
  negócio. O `_sync_commission_payment` que o `PUT` passa a chamar é seguro em cancelado: o
  estorno da 224 fica com `event_id` nulo (`cancel_ops.py:157-173`) e a sincronização não o
  alcança.
- *Evento que veio do Google*: é o caso 1 da Q2; faltava só o teto da duração (acrescentado).
- *Pagamento programado/recorrente*: o que existe aqui é o status `no_banco` (acrescentado);
  parcelas da venda (`event_installments`) e contas recorrentes não tocam acréscimo.
- *E-mail e Google (XIV)*: nenhuma escrita externa nova — a B3 só grava no banco; o script
  idem. O verify já pedia `FLASK_ENV=development` e `MANTO_SEM_THREADS=1`.
- *Deploy cruzado*: chaves novas opcionais e `acrescimos: []` mantido — já estava; faltava só o
  bundle antigo sem `descricao` (acrescentado) e o `relatorio_orcamento` nas duas respostas da
  Q2 = B (acrescentado, opcional).
- *Caminho de exclusão*: sem tabela nova; `event_acrescimos` cai pelo cascade do ORM
  (`_delete_event` usa `db.session.delete`), inclusive na limpeza do sync (`_apagar_vazio`,
  `sumico_ops.py:341-356`).
- *Migration*: nenhuma; o retroativo é script, com modo de teste; rollback na premissa 29.
- *Mobile*: não se aplica.

**Dúvidas (seção 7)**: nenhuma pergunta nova e nenhuma alterada (as cinco "Resposta do dono"
seguem em branco). As lacunas de regra que apareceram ou já têm decisão por trás (BV é custo:
099 e D8; o que prende um evento: resposta de 30/09; "nunca apaga": 273) ou têm zero casos —
foram como premissa (24 a 28), com o fato e a porta aberta para o dono discordar. O nível da
esteira é decisão de processo, não de negócio (seção 10).

**Não conferido por este papel**: nada foi rodado (nem app, nem verify, nem tela); a
recontagem em produção segue pendente; o comportamento do editor React com `value` vindo como
número em reais e a existência do chip do orçamento para o Financeiro foram lidos no código,
não na tela; `ENCAVALAMENTO.md` e `DUVIDAS.md` não foram abertos (o tamanho M e o ponto do
nível podem pedir ajuste lá).

**Fecho (02/10/2026).** Acréscimos em sete seções: 7 fatos na seção 2; 16 no desenho (B1: 1,
B3: 2, B4: 4, B6: 3, B7: 1, contratos: 1, telas: 1, papéis e gêmeos: 1, mobile: 1, docs: 1);
2 na seção 5; 13 cenários e a montagem do verify na seção 6; 6 premissas; 2 notas na seção 9
e 2 na seção 10. Perguntas novas: 0. Decisões do dono reabertas: 0. Maior achado: o **teto da dedução da
duração** (sem ele, evento de dia inteiro ganharia o BV multiplicado por 6 pela Q2 = B) e o
**nível da esteira** (dois domínios).

### Respostas do dono aplicadas — 06/10/2026

_Só este arquivo foi editado; código, git e banco, só leitura (banco pelo atalho
`sql_ro.py`, espelho de 30/09). As linhas "Resposta do dono" e "Leitura" não foram tocadas; abaixo
de cada Leitura entrou uma "Consequência no plano". Os acréscimos no corpo levam a marca
"(06/10)"; texto superado ficou riscado ou com a nota de que foi revisto._

**Respostas aplicadas**

- **Q1 = B** (o BV acompanha o valor final): conta única `bv_que_acompanha` em `quote_ops.py`
  (B2), criada aqui e reusada pela 3b; a B3 grava `cheio × venda ÷ total`; a 3.3 ganhou a coluna
  "BV pela Q1 = B" (R$ 9,50 / 140,13 / 450,18 = **R$ 599,81**, eram R$ 607,71) e as comissões
  recalculadas (1268: 38,53 → 35,03; pagos a mais 11,25 e 0,23); a F1 avisa quando a venda difere
  do total; premissa 7 revista (o BV fixo segue o que a calculadora somou e acompanha a venda);
  premissa 30 nova (a proporção vale para cima: 14 dos 170 têm venda acima do valor antes do
  desconto); a 3.5 ganhou o fato de que nos 24 orçamentos só com % a duração nem muda o BV.
- **Q2 = A com alerta**: nenhum caminho de venda digitada grava BV (B4); o vínculo diz por quê;
  a chave `venda.bv_do_orcamento_pendente` (B9) e o alerta da F4, com o texto, os três lugares
  (painel Acréscimos, `VendaForm`, edição completa) e o botão "Lançar o BV" que só abre o editor.
  Saíram `event_ops.py` como gravador de BV, os contratos novos do `PATCH …/comercial` e do
  `PATCH /api/events/<id>`, o "deve falhar" da Q2 = B (cenário 31, reescrito) e a passagem "sem
  venda → com venda" no gêmeo Jinja.
- **Q3 = A**: nada a acertar na comissão paga (B7, "O que não fazer", 3.3); a exceção da 1b-Q3
  (pago a menos) não tem caso aqui.
- **Q5 = B**: a B6 troca a recusa de BV em % pela conta inversa sobre as linhas do evento; F2
  com rótulo e ajuda novos; cenário 17 com o exemplo da D2 (R$ 100,00); saíram a recusa, o
  "abre em reais" e o cenário 36 antigo.
- **Regra do PIX**: B8 nova — quem recebe e PIX obrigatórios nos três caminhos que põem BV no
  evento (criação, "Vincular e aplicar", editor), com a checagem da criação **antes do Google**
  (`agenda_write.py:848`, `routes.py:4007`) e a do editor antes do `delete`; campos novos no
  corpo do `POST /api/events` e do `PATCH …/orcamento`; F1 e F3 com os campos; premissas 31 a
  35 (sem "sem PIX ainda"; o BV antigo sem PIX; o Jinja recusa; o bundle antigo; o script não
  pede PIX); cenários 31, 46 e 47. **Sem migration**: `bv_recipient` e `bv_pix` já existem
  (`app/models.py:1863-1864`) e a Planilha já os lista (`financeiro/routes.py:870-901`).
- **1b-Q2** (BV do cancelado proporcional ao retido) e **1b-Q3**: motivo da guarda da B3,
  premissa 22, a nota do 1b na seção 9 e o fim do script trocaram "depende da negociação" pela
  regra nova.

**Perguntas**

- **Reescrita: Q4** — agora pergunta primeiro se a lista do passado existe (opção A nova, a
  leitura possível da Q3), depois como entra (B "a pagar", C "pago", D linha a linha).
  Recomendada D (é a D15 em vigor). Resposta em branco.
- **Nova: Q6** — "(nasceu da resposta de 06/10) Depois que o BV já está no evento, se o valor
  de venda muda, o BV acompanha sozinho?" Recomendada B (fica e a tela avisa), o mesmo jeito da
  Q2. O desenho segue a B (B10); a premissa 20 aponta para ela; a 3b espera esta resposta.
- **Não viraram pergunta** (ficaram premissa, com a porta aberta): PIX de quem (o de quem
  receberá — o dono disse), "sem PIX ainda" (o dono disse obrigatório), o BV antigo sem PIX (1
  caso), o BV fixo acompanhando (as palavras do dono não separam % de R$), a proporção para cima.

**Nível e tamanho**: **Nível 1** (era 2) — dois domínios sem saída barata (a 3b conta com a B2
aqui), a regra do PIX é regra nova com campo obrigatório e recusa em dois contratos de escrita, e
~26 tarefas com 48 cenários. Tamanho **M** (era P–M): 7 arquivos de backend, 9 de frontend. A Q4
= A tira duas tarefas; a Q6 = A acrescenta uma. Migration continua **não**.

**Varredura de redação velha** (o que descrevia opção não escolhida e foi corrigido): resumo do
cabeçalho (Q1 como dúvida, "aba Comercial só pede quem recebe e o PIX", R$ 607,71); a abertura da
seção 4 ("assume as respostas recomendadas"); B1 (linha fixa não escala); B3 (recebedor e PIX
vazios, "depende da negociação", Q2 = B na corrida e no rastro); B4 (Q2 = B inteira e o gêmeo
Jinja da Q2 = B); B6 (Q5 = C e a recusa do %); B7 ("BV pela D2", `--ja-pagos` como Q4 =
recomendada antiga, cancelado "depende da negociação"); contratos (Q2 = B nos dois `PATCH`); F1
("informe na aba Comercial depois de salvar"); F2 (a caixa some); F3 (Q2 ≠ recomendada); o
detalhe "abre em reais"; "quem vê" (BV pelo `PATCH …/comercial`); gêmeos Jinja (Q5 em flash, Q2 =
B); "O que não fazer" (combinação de versões); seção 5 (`event_ops.py` da Q2 = B, Q5, Nível 2 na
pasta); cenários 4, 10, 12, 15, 17, 18, 27, 28, 31, 36, 37, 39, 41, 42; premissas 1, 7, 8, 10, 13,
14, 17, 20, 22, 28, 29; seção 9 (3b-Q2, "BV negociado", Q2 = B no 1b e no grupo, a 273); seção 10
(Nível 2, P–M, comandos e tarefas). Ficaram como estão, por serem blocos datados de revisão ou
perguntas já respondidas: o texto das Q1, Q2, Q3 e Q5 (inclusive os números antigos de comissão
dentro da Q3) e os blocos de 02/10 desta seção 11.

**Não conferido**: nada foi rodado (nem app, nem verify, nem tela); os números novos (3.3 pela
Q1 = B, 3.5) são do espelho de 30/09 e se recontam em produção com as outras consultas; o texto
exato da recusa e do alerta é proposta de tela, a acertar no plan; `DUVIDAS.md` (gerado da seção
7: regerar para a Q4 reescrita e a Q6) e `ENCAVALAMENTO.md` (Nível 1 e tamanho M deste item) não
foram abertos nem editados.

### Conferência das respostas de 06/10/2026

_Revisão adversarial do bloco acima. Só este arquivo foi editado; código, git e banco, só leitura
(banco pelo `sql_ro.py`). Relidas as palavras do dono de cada resposta que toca o plano (3a-Q1,
Q2, Q3, Q5, a regra do PIX, 1b-Q1, 1b-Q2 e 1b-Q3) e o plano inteiro atrás de cada assunto, frase
quebrada inclusive; cruzado com o bloco "Respostas de 06/10/2026" do `PLANO_BACKLOG_SETEMBRO.md`
(`:113-131`), a Q7 do 1b e o recado do revisor do 3b sobre a 3a-Q6. As marcas no corpo são
"(conferência de 06/10)"._

**Infidelidades corrigidas**

1. **Q6 removida — o dono já a respondeu na Q1.** "Se o valor total do orçamento mudar, o BV deve
   acompanhar proporcionalmente" não tem prazo, e a leitura cita o desconto do PIX, que a 3b
   aplica também na edição do evento. Das três opções, só a A (o BV acompanha) cabia nessas
   palavras; a recomendada era a B ("fica como está… corrige, se for o caso"), com o motivo "um
   valor que pode ter sido combinado à parte" — o contrário de "calculado e definido na
   calculadora". Aplicado: B10 reescrita (o BV `nao_pago` acompanha a venda nova sozinho, nos
   três lugares que gravam a venda, com `EventLog`, comissão e `aviso_bv`/`warnings` dizendo o
   que mudou; o pago não muda), contratos, "quem vê" (sem poder novo: `_can_create_event()`,
   `agenda_write.py:983` e `:1123`), gêmeos Jinja, docs/04, "O que não fazer", seção 5,
   cenários 38, 39 e 48, premissa 20, seção 9 (3b e 1b), seção 10 (~27 tarefas; ~25 com a
   Q4 = A), cabeçalho e resumo.
2. **O script do passado era exceção à regra do PIX** (premissa 35, B7, B8 caminho 4, Q4 "Por que
   importa"): "o script não pede o PIX… estes eventos já estavam na agenda". O dono disse
   "obrigatório", "de extrema importância", "para que isso vá para a planilha de pagamentos" — e
   o script põe BV em evento, com "⚠ falta PIX" na Planilha, exatamente o que a regra impede.
   Agora o `--execute` pergunta quem recebe e o PIX de cada evento aprovado (entrada interativa,
   fora do histórico do Shell e do `EventLog`) e não grava sem eles; cenário 29 e o rito da
   seção 10 acompanham. O BV que **já** está no evento sem PIX (premissa 32, 1 caso) fica como
   estava: foi posto antes da regra.
3. **Atalho em volta da regra do PIX** (premissa 31): "quem não tem o PIX em mãos pode criar o
   evento 'Valor a definir' e lançar o BV depois" ensinava a pular uma regra de "extrema
   importância". Reescrito: sem o PIX, a criação com BV é recusada; o "Valor a definir" é para
   venda indefinida.
4. **1b-Q3, a exceção do pago a menos** (Consequência da Q3, B6, B7 bloco 2, seção 9): o plano
   dizia que a exceção "não tem caso aqui: o BV que entra só baixa a comissão". Tem: o BV em %
   gravado na base antiga da 273 (R$ 130,95 → R$ 100,00) **diminui** sem a venda mudar, e a
   comissão devida sobe — se já paga, foi paga a menos, e o dono mandou pagar a diferença. Zero
   no espelho (3.7); o meio é a 1b-Q7, aberta, cuja lista já lê o BV de `event_acrescimos`.

**Restos contraditórios corrigidos**

- Consequência da Q2: dizia que `event_ops.py` e os contratos dos dois `PATCH` da venda saíam,
  mas a seção 5 e os contratos os mantinham pela B10 — agora "não criam BV; ficam pela B10".
- B4: "nenhum desses lugares muda de código" contra a B10 que os muda → "nenhuma linha é criada".
- B3: "o que a B3 gravou não muda sozinho" → muda quando a venda muda (B10).
- B9 e F4: o `valor` do alerta e o botão "Lançar o BV" levavam o BV **cheio** do orçamento — pela
  Q1 = B, é o que acompanha a venda (o revisor do 3b já tinha apontado).
- B7, cancelado: pela 1b-Q2 sobra BV proporcional ao retido; um cancelado que nunca recebeu a
  linha sumiria das duas pontas — agora aparece na lista, sem gravar (zero no espelho, conferido
  por consulta: os 3 eventos ligados a orçamento com BV estão vivos).
- Premissa 10: o script entra na lista dos lugares onde quem recebe e o PIX são exigidos.

**Perguntas**: a **Q6 saiu** (respondida pela Q1; a nota está no começo da seção 7, fora de
cabeçalho `### Q`, para o `gerar_duvidas.py` não a ler). A Q4 continua aberta e com a
recomendação D — a A é a leitura possível do "deixa como está", mas o dono deixou a Q4 em branco
e a D15 segue em vigor; só o "Por que importa" mudou (o PIX). Nenhuma pergunta nova: o BV já pago
quando a venda muda depois ficou premissa (20), com zero casos e a porta aberta. Nenhuma linha
"Resposta do dono" ou "Leitura" foi tocada (conferidas as quatro respondidas e a Q4 em branco).

**Conferido e de pé**: Q1 = B nas contas (3.3 refeita: 9,50 + 140,13 + 450,18 = 599,81; 35,03;
11,25; 0,23; D2 com 5% → 95,00 — recalculados à mão), na B2/B3 e na premissa 7; Q2 = A na B4, B9,
F1, F3 e F4 (o texto do alerta pede atenção ao BV e ao valor total com BV, nas palavras dele);
Q3 = A na B7 e no "O que não fazer"; Q5 = B na B6 e na F2 ("pega o valor do evento, aumenta 10%"
= % sobre o preço antes do BV e da nota); a regra do PIX nos três caminhos da tela; a 1b-Q2 na
guarda da B3 e na premissa 22; a 1b-Q1 = C na seção 9.

**Para quem consolida** (fora do meu papel): o plano 3b cita a "3a-Q6, aberta" (`:756-760`,
`:1168`, `:1561` e o bloco de conferência de lá) — passa a ser "a B10 da 3a: o BV a pagar
acompanha a venda nova"; `DUVIDAS.md` precisa ser regerado (ainda lista a 3a-Q6, `:411`).
**Não conferido**: nada rodado; a recontagem em produção (3.7, que decide se o pago a menos da
1b-Q3 tem caso aqui) segue pendente.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

_Só este arquivo foi editado; código, git e banco, só leitura (banco pelo `sql_ro.py`, espelho de
30/09). As linhas "Resposta do dono" e "Leitura" não foram tocadas; a Q4 ganhou a sua
"Consequência no plano", e as da Q1 e da Q3 tiveram riscadas as menções à B7 e à 1b-Q7 aberta.
Os acréscimos no corpo levam a marca "(06/10, segunda rodada)"; texto superado ficou riscado. O
trabalho foi cortado uma vez pelo limite de uso, na seção 10, e retomado sem refazer nada._

**Resposta aplicada — Q4 = A** ("Não mexer no passado. Vamos tratar daqui para frente apenas.
Todos do passado já foram pagos, mas não quero ter que inputar agora."). Com ela as cinco dúvidas
estão respondidas, e a D15 fica sem efeito.

- **Saiu o script do passado e tudo o que dependia dele**: a B7 virou um registro de que saiu (o
  número fica, porque a B8, a B9 e a B10 são citadas, inclusive pela 3b); o caminho 4 da B8; as
  premissas 23 (mês fechado que mudaria) e 35 (o PIX perguntado no Shell); os cenários 28–30 e
  41; a linha Script e o pós-deploy da D15 nas tarefas; o rito do Shell do Render na seção 10; o
  molde do script em "O que reusar"; o script na seção 5; as menções em B3 (corrida, rastro), B4
  (dedução da duração), B6 (o bloco 2 que listaria antes), premissas 5, 9, 10, 13, 14 e 22, e
  seção 9 (1b, 6b, 303).
- **O fato do dono ficou registrado**: os BVs do passado foram pagos por fora do sistema — no
  resumo, na seção 1, na 3.3 (que virou registro do passado que não se mexe), na B7, em "O que
  não fazer", na premissa 36 e na Consequência da Q4.
- **O alerta só vale depois do deploy — o "corte por data" virou desenho** (B9): acende só em
  evento criado depois do corte ou cujo orçamento atual foi ligado depois dele. Conferido no
  código: só dois caminhos ligam orçamento a evento — a criação (`routes.py:3356`) e
  `set_event_orcamento` (`orcamento_evento_ops.py:396-397`), que sempre grava o `EventLog`
  "Vinculou o orçamento #N" (`:422-428`); "Reaplicou" não é vínculo novo. O corte é uma constante
  no núcleo com o momento do deploy, escrita no último commit, comparada em UTC (o `EventLog` é
  lido como UTC, `agenda_read.py:218-219`; no espelho ele e o `created_at` do evento diferem em
  milissegundos). A frase do vínculo (B4) segue a mesma regra; F4, contrato e seção 5 apontam
  para ela; o verify fixa a constante (montagem) e o cenário 45 prova os dois lados do corte.
- **Nada lança BV em evento antigo — conferido**: a criação só vale para evento novo; o
  "Vincular e aplicar" só grava em evento sem venda (`orcamento_evento_ops.py:290`), e os três
  de 3.3 têm venda; a B10 só regrava linha que já existe e o editor não cria BV sozinho. Dito na
  abertura da seção 4, na B7 e na premissa 36. O único caso de evento anterior ao deploy que
  ganha BV é o que recebe a venda agora, pelo "Vincular e aplicar", com o PIX digitado — zero
  eventos ligados a orçamento sem venda no espelho; premissa 28 reescrita sem a D15.
- **Premissa 36 nova** (o que "não mexer no passado" quer dizer no resto do desenho): sem linha
  e sem alerta no passado; consequência aceita — a comissão a pagar do 1268 segue sobre a venda
  inteira (R$ 38,53, reconferido no espelho; seria R$ 35,03) e a DRE de agosto e setembro fica
  sem esses BVs (no espelho, nenhum Gasto Extra traz "BV", "indicação" ou "repasse", fora uma
  compra de pedraria — conferido); a linha de BV que já existe (o 403; BV em % da 273, se houver)
  só segue as regras novas quando alguém age naquele evento depois do deploy.

**Outras respostas desta rodada que tocam o BV — conferidas**

- **3b-Q1 = A** (desconto sobre o total): nada muda no desenho. A `bv_que_acompanha` continua
  sendo desta entrega (B2) — o plano da 3b a chama no passo 6a (`3b-…md:516-524`); com o
  desconto sobre o total, `total ÷ bruto` é `1 − desconto` e o BV encolhe os mesmos N%. Nota na
  seção 9.
- **1b-Q10 = A** (a multa ao elenco não mexe no BV): nada muda — a conta do cancelado é da 1b, e
  a 3a só grava a linha. Notas na B10, premissa 22 e seção 9; "multa" passou a "multa contratual
  (o retido)" onde podia ser confundida com a multa ao elenco.
- **1b-Q5 = B** (cancelado só o 1º dia, a venda e o BV vão ao próximo dia): código da 1b; notas na
  B10, premissa 21 e seção 9.
- **1b-Q7** (o pago a menos do passado fica quieto; o acerto daqui para frente é pergunta nova
  da 1b): corrigidas as menções à "1b-Q7, aberta" na B6, na B10, na premissa 20, na seção 9 e na
  Consequência da Q3 — a comissão paga não é reescrita, e o que acontece quando a base muda
  depois dela é a pergunta nova da 1b (ainda sem número no plano de lá).

**Perguntas**: **nenhuma nova**. O corte do alerta é desenho que a Leitura da Q4 já fixa; as
consequências (comissão do 1268, DRE de agosto e setembro sem esses BVs) são o que o dono
aceitou ao dizer "não mexer no passado"; o lançamento à mão de um BV antigo e o registro futuro
desses pagamentos ficaram na premissa 36, com a porta aberta.

**Nível, tamanho e noite 1**: **Nível 1** mantido (dois domínios e a regra do PIX bastam
sozinhos). **~25 tarefas** (eram ~27: saíram o script e o pós-deploy da D15; o corte cabe na
tarefa da B9), **44 cenários** (eram 48), tamanho **M**, migration **não**, **nenhum script**.
Na noite 1 (variante A, com a 1d) sobe só código; os dois passos de operação são do agente — a
constante do corte no último commit e a recontagem da 3.7 em produção, só leitura.

**Para quem consolida** (fora do meu papel): `DUVIDAS.md` precisa ser regerado (Q4 respondida);
o `ENCAVALAMENTO.md` ainda diz, na noite 1, que "o BV do passado (D15) segue a 3a-Q4, em aberto"
e que o script pede o PIX (`:70`), conta a 3a com ~27 tarefas e 48 cenários (`:31`, `:70`), "1
(Q4)" dúvida aberta (`:31`) e "o passado rodado (D15)" na restrição 12 (`:285-288`); o plano do 6b
deve saber que o custo do canal parceiro dos meses anteriores ao deploy não terá esses BVs.
**Não conferido**: nada rodado; a recontagem da 3.7 em produção segue pendente.

### Conferência das respostas de 06/10/2026 (segunda rodada)

_Revisão adversarial do bloco acima. Só este arquivo foi editado, com Edit; código e git só
leitura (`git show HEAD` de `orcamento_evento_ops.py:286-294`, `:394-399`, `:418-430`,
`routes.py:3354-3358` e `agenda_read.py:214-221`, que o bloco acima cita); lidas a Q7 e a Q12
do plano da 1b. Relidas as palavras do dono de cada resposta das duas rodadas que toca o BV
(3a-Q1 a Q5, a regra do PIX, 1b-Q1, Q2, Q3, Q5, Q7 e Q10, 3b-Q1) e o plano inteiro atrás de
cada assunto, frase quebrada inclusive. As da segunda rodada que não tocam o BV (1d-Q2, 1b-Q8,
Q9 e Q11, 1c-Q1, Q2, Q4 e Q5, 3b-Q4) foram conferidas e não pedem nada aqui. As marcas no corpo
são "(conferência da segunda rodada)"._

**Infidelidades corrigidas**

1. **Q4 = A — um BV pago do passado ainda mudava de valor.** A B6 recalcula a cada salvamento o
   BV em % e dizia que o da 273 em produção (3.7) "passa ao valor certo no primeiro
   salvamento", sem olhar o status: um BV já pago (ou no banco) de R$ 130,95 viraria R$ 100,00
   na Planilha, com o dinheiro já saído. É mexer no passado ("todos do passado já foram pagos")
   e contraria a regra do próprio plano de que o pago não muda (B10, premissa 20). Agora só o
   BV a pagar vai à régua nova; o pago e o no banco ficam no valor pago — B6, F2, premissa 36
   (c), cenário 17 (acrescentado dentro dele: a contagem segue 44) e a Consequência da Q4.
2. **Q4 = A — sobrava uma tarefa que refazia a lista do passado.** A linha Preparo da tabela de
   06/10 mandava recontar em produção a 3.3 "para registro" — a 3.3 é a lista dos eventos do
   passado sem BV, o que o dono disse que não quer. Saiu (as seções 3 e 10 já falavam só da
   3.7).
3. **1b-Q7 × 1b-Q12.** O corpo já não dizia "paga-se pela 1b-Q7" fora de texto riscado (sobra só
   no bloco de 06/10 desta seção, histórico). Mas o caso da B6 — o BV em % da 273 que diminui
   no salvamento e deixa a comissão paga a menos — estava atribuído ao "pago a menos do
   passado (1b-Q7)". A diferença nasce **depois** do deploy, quando alguém salva; a 1b-Q7
   deixou quieto só o que já existia, e quem decide se essa diferença é acertada é a
   **1b-Q12**, aberta (ela cita o "BV que diminui" entre as causas). Reescrito na B6 e na
   seção 9; a "pergunta nova da 1b" sem número passou a **1b-Q12** na B10, na premissa 20, na
   seção 9 e na Consequência da Q3; o cabeçalho, o resumo e a abertura da seção 7 dizem que a
   1b-Q12 está aberta e que esta entrega não reescreve comissão paga em nenhuma resposta.

**Restos de texto velho corrigidos**

- Resumo: "tudo vale para evento criado ou ligado a orçamento depois do deploy" — inexato (a B6,
  a B8 e a B10 valem para linha antiga quando alguém age no evento, premissa 36 c). Agora: o BV
  do orçamento só nasce em evento cuja venda é definida depois do deploy; o alerta só acende em
  evento criado ou ligado depois.
- Premissa 28: "é evento criado ou ligado depois do deploy" não cobria o "Vincular e aplicar"
  num evento ligado antes e ainda sem venda; agora "venda definida depois do deploy", como a
  abertura da seção 4.
- Premissa 36 (a): "nenhum caminho a grava" ganhou a exceção que a seção 4 já dizia (evento sem
  venda que a recebe agora do orçamento, por clique e com o PIX; zero no espelho).
- Seção 9 (1b): "a 1b-Q3 (… salvo o pago a menos)" completado com a 1b-Q7 (o pago a menos do
  passado também fica quieto).
- Tabela de tarefas de 01/10 (já marcada "superada"): a linha Script riscada.

**Conferido e de pé — o script do passado saiu inteiro**: B7 é só o registro de que saiu; B8
caminho 4, premissas 13, 23 e 35 e cenários 28–30 e 41 riscados; nenhuma tarefa de script nem
de pós-deploy (tabela de 06/10: Script 0; Fecho sem a D15); seção 5 e seção 10 com "nenhum
script"; a única operação é do agente — a constante do corte no último commit e a recontagem
da 3.7 em produção, só leitura. **Nada lança BV em evento antigo**: a criação é só de evento
novo; o "Vincular e aplicar" só grava em evento sem venda (`orcamento_evento_ops.py:290`, aberto
nesta base), e os 170 ligados a orçamento no espelho têm venda; a B10 só regrava linha que já
existe, a pagar; o botão "Lançar o BV" só aparece com o alerta, que tem o corte da B9 — que
segue a Leitura da Q4 à letra (criado ou ligado depois do deploy; "Reaplicou" não é vínculo
novo). Respostas da primeira rodada e as outras da segunda (1b-Q5, Q10, 3b-Q1) batem no corpo.

**Perguntas**: nenhuma nova, nenhuma ajustada. Q1 a Q5 continuam respondidas, com as linhas
"Resposta do dono" e "Leitura" intactas (conferidas uma a uma); só as "Consequência no plano"
da Q3 e da Q4 ganharam texto. A 1b-Q12 é do plano da 1b e não se repete aqui.

**Cabeçalho, seções 9 e 10**: batem — Nível 1, tamanho M, ~25 tarefas (3 + 3 + 12 + 4 + 3), 44
cenários (1–27, 31–40, 42–48, recontados), 7 arquivos de backend e 9 de frontend (recontados na
seção 5), migration não, nenhum script. O cabeçalho ganhou a 1b-Q12 entre as decisões que tocam
a comissão.

**Para quem consolida**: o bloco acima diz "pergunta nova da 1b (ainda sem número)" — é a
**1b-Q12**. A regra nova da B6 (BV em % pago não muda ao salvar) é para o `plan.md` da entrega;
zero casos no espelho, e a recontagem da 3.7 em produção diz se há algum.
**Não conferido**: nada rodado; a recontagem da 3.7 em produção segue pendente.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. Nenhuma linha "Resposta do dono" ou
"Leitura" tocada; nenhuma pergunta nova.

- **Recado do plano 2b aplicado** (seção 9, 2b): o alerta da 3a-Q2 daqui lê só o orçamento comum;
  o evento ligado depois a uma página do orçamento EducaManto com BV ganha o mesmo alerta, pela
  mesma regra e com o mesmo corte de data da B9, no cartão do 2b (`bv_da_pagina`). Sem tarefa
  nova aqui.
- **Conferido e alinhado, sem mudança**: o pago a menos do BV que diminui depois do repasse é a
  **1b-Q12** aqui (B6, B10, premissa 20, seção 9) e lá (a Q12 cita o "BV que diminui"); a 1b-Q12
  ganhou a citação da irmã 2b-Q10, que não muda nada aqui.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código só leitura (`quote_ops.py:345-372`,
`comercial_ops.py:66-117`, abertos nesta base); banco pelo `sql_ro.py` (espelho de 30/09). Lidas
a 3b-Q2, Q3, Q7 e Q8 e a 1b-Q12 e Q13 nos planos de lá. Nenhuma dúvida desta seção 7 foi
respondida nesta rodada (as cinco já estavam); as linhas "Resposta do dono" e "Leitura" não foram
tocadas. Os acréscimos no corpo levam a marca "(13/10)"; texto superado ficou riscado._

**3b-Q2 = C** ("comercial digitando"): não há botão "Aplicar PIX à vista". O plano o citava em
três lugares como o caminho que muda a venda depois do BV — o cabeçalho da B10, a abertura da
seção 7 (a Q6 que saiu) e a seção 9 (e). Os três passam a dizer que o PIX à vista é digitado pela
comercial no Valor de venda; a B10 não muda — ela pega qualquer venda regravada, digitada ou não.
O F1 já tratava a venda diferente do total como desconto digitado. Nada de código sai ou entra.

**3b-Q7** ("o acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é
calculado em cima de tudo isso"). Conferido no código: hoje cada % incide sobre o **mesmo** total,
sem os outros acréscimos (`quote_ops.py:345-360`), e a duração extra multiplica tudo pela régua
linear (`:370-372`); o editor do evento calcula "% da venda" (`comercial_ops.py:95-99`).
- **B6** (BV em % digitado à mão no evento, Q5 = B): a régua tirava da base os outros acréscimos;
  passa a ser `base = líquido ÷ (1 + % do BV)` — os outros acréscimos dentro, antes do BV e da
  nota. Exemplo da D2 igual (R$ 100,00); com um "Outro" de R$ 300,00 e venda R$ 1.430,00, R$
  130,00 em vez de R$ 102,73. Zero casos a recontar: 5 linhas de acréscimo no espelho, nenhum
  evento com BV e outro acréscimo juntos, nenhum BV em %. F2 (rótulo e exemplo), F4 (texto do
  aviso), seção 5, `docs/04` e cenário 17 acompanham.
- **B1 e B2**: a conta inversa continua — reproduz o que os orçamentos já salvos **cobraram** (9
  dos 35 com BV têm outro acréscimo junto, todos com BV em %; a regra nova daria BV maior, mas o
  combinado é o de hoje — Q1 = B, "o BV é o que a calculadora somou"). A seção 2 ("o % incide
  sobre o total antes dos acréscimos") ganhou a nota de que vale só para orçamento salvo antes da
  3b. A régua linear da duração extra fica só para esses; para o salvo depois, o BV de uma duração
  fora das quatro colunas vem da função `extra_por_horas` da 3b sobre a chave `base_4h` (premissa
  42 de lá), recado do agente da 3b. O `valores_brl` passa a ser o BV cheio da regra nova; a
  `bv_que_acompanha` não muda. Premissa 7 reescrita ("R$ 100 em 6h = R$ 150" deixa de valer
  depois da 3b); notas nos cenários 2 e 4 e na seção 9 (c).
- **BV digitado em reais**: a resposta diz que o BV não é um acréscimo em R$ que se multiplica, e
  não decide se o BV em reais continua existindo. É a **3b-Q9**, aberta (recomendada lá: só em
  %); a resposta de lá vale também para o editor de Acréscimos daqui (B6, F4, premissa 7). Não abri
  pergunta aqui para não haver duas respostas para a mesma decisão.
- **O BV em % à mão no evento enxerga os outros acréscimos do evento?** Conferido como o agente
  da 3b pediu: não abri pergunta — as palavras do dono são gerais ("o acréscimo adicionado
  manualmente é colocado por cima de tudo no valor. E o BV é calculado em cima de tudo isso"), e
  a 3a-Q5 = B já mandava a régua do evento ser "a mesma régua da D2", a da calculadora. Duas
  réguas diferentes para o mesmo BV seriam o defeito que a Q5 corrigiu. Se o dono quiser o
  evento diferente da calculadora, diz na B6; zero casos no espelho.

**1b-Q12 = B** (só para mais, no próximo repasse, item próprio 1e). O plano dizia "1b-Q12,
aberta" no cabeçalho, no resumo, na B6, na B10, na abertura da seção 7, na Consequência da Q3,
na premissa 20 e duas vezes na seção 9. Todas passaram a "respondida B, item próprio 1e": o pago
a menos do BV que **diminui** depois do repasse (B6) e a venda que **sobe** com BV a pagar (B10)
geram a diferença no próximo repasse, pelo 1e; a venda que desce não desconta. Esta entrega
continua sem reescrever comissão paga; seção 9 ganhou o 1e (as duas portas daqui que ele
confere). A premissa 20 ficou com a porta aberta para o **BV já pago ao parceiro** quando a venda
sobe — a 1b-Q12 é sobre a comissão do vendedor, não sobre o BV.

**Conferidas e sem efeito aqui**: 3b-Q3 (a proposta mostra o desconto arredondado; o padrão de 5%
segue automático) e 3b-Q8 (desconto bilateral) — a `bv_que_acompanha` usa a razão venda ÷ total
(ou `bruto`), qualquer que seja o jeito de digitar o desconto; 1b-Q13 parcial (a comissão segue a
data de venda; o mês da receita na DRE é a confirmação 1b-Q15, aberta) — o BV segue a linha que a 1b passa de
dia; 1c-Q6/Q7 (o cancelado só para consulta, menos os dados de venda) — a guarda da B3 já não
grava BV em cancelado, e a correção do BV no cancelado é da 1b (D36); 2a-Q1 a Q6 — nada em comum.

**Perguntas**: nenhuma nova, nenhuma reescrita (as cinco estão respondidas).

**Tamanho**: igual — **~25 tarefas**, **44 cenários** (os casos novos entraram dentro do 17 e do
4), Nível 1, M, sem migration, sem script.

**Para quem consolida**: (a) a **3b-Q9** (o BV em R$ deixa de existir?) vale para a calculadora
e para o editor de Acréscimos daqui — no `DUVIDAS.md`, dizer isso na própria Q9; (b) a B1 depende
da chave `base_4h` e da função `extra_por_horas` da 3b para orçamento salvo depois dela —
combinar no plan das duas. Se o dono quiser o
acerto também do BV pago a quem indicou quando a venda sobe, é a premissa 20 daqui estendendo o 1e.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (a Q6 que saiu em 06/10 não foi reaproveitada)._

- **B6 (BV em % à mão com os outros acréscimos na base) — fiel.** As palavras da 3b-Q7 ("o BV é
  calculado em cima de tudo isso") e as da 3a-Q5 ("pega o valor do evento, aumenta 10%" — o valor
  do evento já tem os outros acréscimos) dizem a mesma coisa; não é decisão nova. Resto corrigido:
  a fórmula antiga (`líquido − acréscimos fixos que não são BV`) continuava escrita como regra no
  começo do item, antes da nota de 13/10 que a substitui — ficou riscada, apontando para a nova.
- **BV em reais no evento — infidelidade corrigida.** O plano dizia que a resposta da **3b-Q9**
  "vale também para este editor (uma decisão, as duas telas)" e que por isso não abria pergunta.
  A 3b-Q9, como o dono a lê, diz o contrário: "o BV lançado à mão na aba Comercial do evento, em %
  ou em reais, é do item 3a, não desta pergunta". Responder a 3b-Q9 não decidiria o evento, e
  estender a resposta para cá seria decisão tomada sem o dono (o único BV à mão no espelho é em
  reais). Abri a **Q7** (nasceu da resposta de 13/10), recomendada A = "vale o que você responder
  na 3b-Q9", que mantém a ideia de uma regra só sem pôr palavras na boca do dono. Ajustados:
  cabeçalho (uma dúvida aberta), B6, F2, F4, premissa 7, abertura da seção 7, seção 9 (c) e
  seção 10 (dúvida aberta e "+1 tarefa se só em %"; esteira com a Q7 no clarify). O item (a) do
  "Para quem consolida" do bloco anterior fica superado: a 3b-Q9 não precisa citar o evento.
- **1b-Q13/Q15**: o bloco anterior cita a 1b-Q15 para o mês da receita na DRE — certo (a Q13 é a
  da comissão, respondida parcial; a Q15 é a confirmação aberta da DRE). **1b-Q12 = B**,
  **3b-Q2 = C**, **3b-Q3**, **3b-Q8**, **1c-Q6/Q7**: conferidas, fiéis.

**Resumo**: 1 infidelidade (3b-Q9 citada para uma decisão que ela exclui), 1 resto (fórmula
antiga da B6), 1 pergunta nova (Q7). Fiel depois da correção: sim.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; nenhuma pergunta nova; a Q7 segue aberta, igual. Mudanças marcadas
"costura de 13/10".

- **1e** (seção 9): "ainda sem plano" → o plano existe; a seção 9 de lá diz o mesmo que esta
  sobre as duas portas daqui (B6 sincroniza no `PUT …/acrescimos`; B10 pela aba Comercial e pelo
  orçamento aplicado) e põe esta entrega antes (noite 1).
- **1c-Q11 e 1c-Q8** (seção 9): não estavam citadas. A Q11 de lá pergunta, entre outras coisas,
  se o recebedor e o PIX do BV do cancelado ainda se corrigem — o que encosta na B8 daqui. Nada
  muda aqui em nenhuma resposta; dito para o dono ler as duas sabendo.
- **3a-Q7 × 3b-Q9 — conferidas, dizem o mesmo.** A 3a-Q7 (o BV à mão na aba Comercial do evento,
  em reais ou só em %) recomenda A, "vale o que você responder na 3b-Q9"; a 3b-Q9 (o BV em reais
  na calculadora) diz que o BV do evento "é do item 3a, não desta pergunta" e, desde esta
  costura, cita a 3a-Q7 pelo número. Não há contradição: são duas telas, duas perguntas, e a
  recomendação daqui as amarra numa regra só se o dono quiser.
- **Hotfix da taxa e do vendedor** (1e): não toca BV nem acréscimos; nada aqui.

**Fora deste arquivo**: `DUVIDAS.md` — a 3b-Q9 e a 3a-Q7 devem aparecer juntas.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo, com Edit; código só leitura por `git show HEAD:` (`quote_ops.py:311-372`,
`transport.py:1-60`, `AcrescimosEditor.tsx` inteiro); banco pelo `sql_ro.py` (espelho de 30/09).
Linhas "Resposta do dono" e "Leitura" intactas; a Q7 ganhou a linha "Consequência no plano".
Acréscimos no corpo marcados "(13/10, quarta rodada)"; texto superado riscado._

**Q7 = B** ("tanto em real quanto porcentagem"). O BV lançado à mão na aba Comercial aceita reais
e %. Aplicado:
- **B6**: o BV em reais entra como digitado (`is_percent = false`, `amount_brl` = o valor
  combinado), sem conta inversa nem recálculo ao salvar; o em % segue a régua da B6. Coerência
  nova com a calculadora: com um BV em reais e um em % no mesmo evento, o em reais **fica fora da
  base** do em % (`(líquido − BVs em reais) ÷ (1 + % de BV)`) — os BVs não se veem, como no passo
  3b e na premissa 41b do plano 3b. Zero casos (nenhum orçamento nem evento com dois BVs).
- **Régua do BV em reais no evento**: entra como está e **acompanha a venda pela B10** enquanto a
  pagar — a B10 já regravava "cada linha de BV `nao_pago` em reais" e agora diz que vale também
  para a lançada à mão. Apoio nas palavras do dono: 3a-Q1 ("o BV deve acompanhar
  proporcionalmente") e 3b-Q9 = B ("encolhe com o desconto como o BV em %"). Premissa 7 diz que
  isso responde o "travado" que ela deixava ao dono; premissa 37 (nova) deixa a porta aberta se ele
  quiser o valor combinado travado só no evento.
- **Aviso** (F4): o "ou em reais" fica. **F2**: a linha de BV nova nasce com "%" marcado, como a
  3b-Q9 = B pede na calculadora (premissa 37, padrão de tela, nenhum valor muda); a ajuda ganha a
  frase do BV em reais. Contrato do `PUT`: sem recusa nova. `docs/04`: a invariante.
- **Verify**: cenário 17 ganhou o BV em reais junto do em % (R$ 130,00, mutação R$ 134,55) e o
  **49** (novo): BV em reais à mão gravado exato, comissão na mesma requisição, e acompanhando a
  venda pela B10.
- **Resto da A/C tirado**: "até a resposta da Q7" (cabeçalho, resumo, B6, F2, F4, abertura da
  seção 7, seção 10 e esteira), "+1 tarefa se for só em %" (era da C) e o "a Q7, se ainda aberta"
  do clarify. As opções A e C ficam só na própria Q7.

**3b-Q9 = B**, lida no plano de lá (o BV em reais continua na calculadora: uma vez, por cima do
valor, encolhendo com o desconto; linha nasce em %). Aqui: seção 2 (o BV em reais no passo do BV,
uma vez, fora da base de outro BV), **B1** (para orçamento salvo depois da 3b, o BV cheio em reais
é o valor digitado em qualquer duração, também na extra e nas de fora das colunas — é o que o
`valores_brl` e a função da premissa 42 de lá devolvem), premissa 7 e seção 9 (c).

**Coerência entre os dois planos sobre o BV em R$ — conferida.** (a) Orçamento (3b) → evento
(3a): o `valores_brl` da linha em reais é o valor digitado em toda coluna; a B1 o lê; a B3 grava
`bv_que_acompanha(cheio, venda, bruto)`; o número que a calculadora mostra (`bv_Xh`, passo 6a de
lá) é o que o evento grava quando a venda é o total. (b) Evento (3a, à mão) → venda que muda: a
B10 aplica a mesma função. (c) **A função do BV proporcional é uma só** — `bv_que_acompanha`,
criada aqui (B2), reusada lá (passo 6a) com o `bruto_Nh` como denominador quando existe; nenhuma
das duas respostas a muda, porque ela não distingue % de reais: recebe o BV cheio. (d) A base
do BV em %: na calculadora, a base com os acréscimos manuais, sem o BV em reais; no evento, a
mesma coisa, desfeita a partir da venda (B6). As duas telas dizem a mesma regra.

**1b-Q15, 1c-Q8/Q9/Q10/Q11, 6a-Q9, 1e-Q1/Q2 e o pedido novo do snapshot da comissão paga**
(as outras respostas da quarta rodada): conferidas; nenhuma toca a conta do BV. A 1c-Q11 = C
(acréscimos, recebedor e PIX do BV editáveis no cancelado, só pelo Superadmin — 1c-Q8 = A)
encosta na B8: se o editor de Acréscimos abrir ao Superadmin no cancelado, a regra "BV só com
quem recebe e PIX" vale lá também, na mesma função — como e onde o cancelado deixa editar é dos
planos 1b/1c (a seção 9 já diz que a recusa do PIX e o 409 do cancelado convivem no mesmo
`substituir_acrescimos`). O registro do valor pago da comissão (pedido novo, plano 1e) lê a
comissão que as duas portas daqui (B6 e B10) sincronizam; nada muda aqui.

**Perguntas**: nenhuma nova; **nenhuma aberta** (Q1–Q5 e Q7 respondidas; a Q6 saiu em 06/10).

**Tamanho**: **~25 tarefas** (igual — o editor já aceita reais; a linha nova em % cabe na
tarefa da F2), **45 cenários** (+1, o 49), Nível 1, M, sem migration, sem script.

**Para quem consolida**: `DUVIDAS.md` — 3a-Q7 e 3b-Q9 respondidas juntas (B e B); o 3a sai da
lista de abertas. `ENCAVALAMENTO.md` — 3a com 0 abertas.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
numeração intacta (a Q6 que saiu em 06/10 não foi reaproveitada; a nova é a Q8). Marcas
"(conferência da quarta rodada)"._

- **Decisão virada pergunta — o BV em reais lançado à mão acompanha a venda (B10).** A aplicação
  da Q7 = B pôs como desenho que o BV em reais digitado no evento muda sozinho, na proporção da
  venda, quando ela muda depois — e deixou na premissa 37 (c) "se o dono quiser travado, diz
  aqui". As palavras do dono ("tanto em real quanto porcentagem") só dizem que os dois tipos
  existem; a opção B que ele escolheu justificava o reais com "o combinado com quem indicou pode
  ser um valor fechado", e as duas âncoras citadas falam de outro BV (Q1 = B: o BV "definido na
  calculadora"; 3b-Q9 = B: o em reais **da calculadora**). É dinheiro de quem indicou e não está
  fechado: virou a **Q8**, recomendada A (acompanha — o desenho atual, custo zero), com a B
  (fica no valor digitado, +1 tarefa). Ajustados: cabeçalho, resumo, B6, B10, F2 (a frase da
  ajuda), `docs/04`, Consequência da Q7 (nota), abertura da seção 7, premissa 37 (c), seção 9
  (c), seção 10 (tamanho e clarify), cenário 49.
- **Fiel — o BV em reais fora da base do BV em %.** Não é decisão nova: a D2 diz "10% do preço
  antes do BV e da nota"; um BV não entra na base de outro. Dito na premissa 37 (b).
- **Fiel — a linha nova de BV nasce com "%" marcado no editor do evento** (premissa 37 a): é
  padrão de tela, nenhum valor muda, e é o que o dono escolheu na 3b-Q9 = B para a calculadora.
- **Fiel**: B1/premissa 7 (o BV em reais **do orçamento** acompanha a venda — 3b-Q9 = B e
  Q1 = B), a 1c-Q11 = C/1c-Q8 = A na seção 9 e o resto da quarta rodada (nada toca o BV).

**Resumo**: 0 infidelidades de texto, 1 decisão virada pergunta (Q8), 0 restos, 1 pergunta nova.
Fiel depois da correção: sim.

**Para quem consolida**: `DUVIDAS.md` e `ENCAVALAMENTO.md` — o 3a volta a ter 1 aberta (3a-Q8).

### Costura entre planos — 13/10/2026 (quarta rodada)

_Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono"/"Leitura" intactas; nenhuma pergunta nova nem
removida (aberta: Q8). Marcas "costura de 13/10, quarta rodada"._

**Corrigido aqui**:
- **Seção 9, 1b — o `PUT …/acrescimos` do cancelado.** O bloco dizia que a recusa do PIX da B8 e o
  409 do cancelado convivem "no mesmo `substituir_acrescimos`"; depois da 1c-Q11 = C a 1b edita os
  acréscimos do cancelado (só o Superadmin) por `alterar_acrescimos_do_cancelado`, por id — a B8
  vale ali. Corrigido no bullet da 1b e no da 1c (a 1c corrigiu a mesma frase lá).
- **Q8 — o corte de um dia da 1b.** A 1b escala o BV gravado quando corta um dia da venda; a Q8
  (BV em reais à mão acompanha a venda?) alcança esse caso e não o dizia. O "Por que importa"
  ganhou uma frase (com a A, o corte o diminui; com a B, fica no valor digitado; o cancelamento
  inteiro segue a 1b-Q2 em qualquer opção) — sem mudar opções nem recomendação. A 1b cita a Q8
  do mesmo jeito (+1 lá com a B).
- **Seção 9, 1e** — a Q8 muda o número da base, não a regra da 1e; a 1e registrou o mesmo.

**Conferido nos dois lados, sem mudança**: a Q8 citada igual na 3b (premissa 44 c, seção 9,
verify cruzado: aberta, recomendada A, a calculadora não depende dela) e na 6b (a aba lê o
`amount_brl` gravado). A 3a-Q7 = B e a 3b-Q9 = B dizem o mesmo nos dois planos.

**Fora deste arquivo**: 1b (a Q8 no corte de um dia); 1c (o PUT do cancelado); 1e (a Q8 na
base).

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

_Só este arquivo (Edit). Código e banco não abertos (nenhuma citação `arquivo:linha` nova).
Linhas "Resposta do dono"/"Leitura" intactas; numeração igual (Q1–Q8; a Q6 saiu em 06/10 e não
foi reaproveitada). **Nada muda** no desenho._

- **Q8 — reescrita, continua aberta.** O dono não entendeu a pergunta; ela foi reescrita na seção
  7 com o exemplo (BV de R$ 200 digitado, venda de R$ 2.000 que cai a R$ 1.800: continua R$ 200
  ou cai a R$ 180?), com o texto anterior guardado no "Por que importa". Não decidi. **Conferido**:
  todo o resto do plano a cita como aberta e segue a recomendada (A, acompanha) até a resposta —
  cabeçalho e resumo, B6, B10, F4 (a frase da ajuda), `docs/04`, cenário 49, premissa (c) que
  virou a Q8, seção 9 (3b e 1e), seção 10 (tamanho: +1 tarefa se for B) e o `/speckit-clarify`
  ("e a Q8, se ainda aberta"). Nenhum resto da B nem da A como decidida. O cabeçalho ganhou a
  linha da rodada.
- **1b-Q16 = A e 1b-Q17 = A** (o vendedor trocado no cancelado devolve como desconto numa comissão
  futura; corrigir a taxa ou a data de venda do cancelado refaz a comissão do retido para mais e
  para menos) — **nada a mudar**: as duas falam da **comissão** do retido; o BV do cancelado segue
  a proporção do retido (1b-Q2) e não depende de vendedor nem de taxa. O plano não as citava, e
  não precisa.
- **Conferidas, sem efeito aqui**: 1e-Q4, Q5 e Q6 (a comissão EducaManto pela data de
  realização — a base dela já desconta o BV, e a data não mexe no BV); 2b-Q10 = C (troca de tipo
  depois do repasse — comissão, não BV); 1c-Q12 = A (e-mail ao elenco).

**Perguntas**: nenhuma nova; uma aberta, a Q8. **Tamanho**: igual. **Fora deste arquivo**: nada.

### Respostas do dono aplicadas — 13/10/2026 (sexta rodada)

Contra a `main` em `f6ad283` (só leitura; nenhuma linha de código nova citada). Resposta: **3a-Q8**
= A (lido). Linhas "Resposta do dono" e "Leitura" intocadas; "Consequência no plano" acrescentada
na Q8.

- **Q8 = A — fixada.** O BV digitado em reais na aba Comercial **acompanha a venda** enquanto está
  a pagar, para baixo **e para cima**, na mesma proporção — a mesma regra do BV do orçamento (Q1 =
  B) e do em reais da calculadora (3b-Q9 = B): **uma regra só para todo BV a pagar no evento**, com
  o aviso "O BV acompanhou a venda: de R$ X para R$ Y — confira". A subida é leitura (a resposta só
  fala da venda que diminui; a Leitura diz que, se ao subir ele deve ficar no combinado, é só o
  dono dizer — ~1 tarefa, premissa 38). **Saiu o resto da B**: o BV em reais "fica no valor
  digitado e só o aviso sai" (B6, B10), a frase "não muda sozinho se a venda mudar" da ajuda (F),
  o "conforme a Q8" do `docs/04`, a variante do cenário 49, os "+1 se for B" das seções 9 e 10 e
  o "se a Q8 sair A" da costura com a 3b.
- **A observação do dono, registrada (premissa 38, resumo):** no dia a dia o intermediador pede "X
  de BV" e passa à cliente o valor cheio + X — "nesse caso o valor não muda", e o BV fica como foi
  digitado; a regra só age quando a venda muda depois (PIX à vista digitado depois, desconto, dia
  cortado). Não é exceção nem código à parte: é a proporção com a venda parada. O cenário 49 ganhou
  as três pontas (venda parada → R$ 200; cai a R$ 1.800 → R$ 180; volta a R$ 2.000 → R$ 200).
- **De outros planos, só registro (seção 9)**: a 1e confere a base (venda − BV) com o BV em reais
  como com o em %; a 1b escala esse BV no corte de um dia como todo BV gravado (o "+1 com a B"
  dela não nasce); **2b-Q2 = B** e **2b-Q4 = B** — o acréscimo do vendedor EducaManto é comissão,
  não BV, e a dependência "2b depois da 3a pela 2b-Q4 = E" deixa de existir.
- **Perguntas novas**: nenhuma. **Abertas**: nenhuma.
- **Tamanho**: igual — **~25 tarefas, 45 cenários**, sem migration, sem script.
- **Recados (não editados aqui)**: **`ENCAVALAMENTO.md`** — 3a sem aberta; o "+1 com a 3a-Q8 = B"
  sai da 3a e da 1b; a 2b deixa de depender da 3a pela 2b-Q4. **`DUVIDAS.md`** — Q8 respondida
  (regerar com `gerar_duvidas.py`).

### Conferência das respostas de 13/10/2026 (sexta rodada)

_Revisor de fidelidade; todas as passagens com "Q8" lidas linha a linha (cabeçalho, resumo, B6,
B10, F, contratos, cenário 49, premissas 37 e 38, seções 9 e 10). Linhas "Resposta do dono"/
"Leitura" intactas._

- **Q8 = A à letra**: o dono disse "se o valor diminuir, … deva diminuir proporcionalmente o BV" e
  que, no caso de todo dia, "o valor não muda". O plano: o BV em reais lançado à mão acompanha a
  venda enquanto a pagar; a descida é a palavra dele; a **subida** é a Leitura (a A inteira), dita
  como leitura em três lugares (cabeçalho, premissa 38, bloco da sexta rodada), com o custo de ~1
  tarefa se ele quiser o contrário — não é decisão escondida, é a Leitura gravada. A observação
  "o valor não muda" virou premissa 38 sem código à parte (é a proporção com a venda parada).
  Nenhum resto da B (o marcador de origem, "confira o BV" sem mudar, o "+1"). Fiel.
- **2b-Q4 = B** (o acréscimo do vendedor EducaManto não é BV) citada na seção 9; a dependência
  "2b depois da 3a pela 2b-Q4 = E" caiu. Fiel.
- **Encosta, sem mudar aqui**: a 2b-Q12 (aberta) recomenda para a comissão do vendedor EducaManto
  em reais a mesma régua desta Q8 (acompanha a venda); a 1e-Q9 (nova) pergunta o que acontece
  quando ela sobe depois de paga. O BV não é comissão: nada muda neste plano.
- **Decisão de negócio virada pergunta**: nenhuma. **Restos**: nenhum. **Fiel**: sim.

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só a seção 9 (bullet 2b) e este bloco._

- **2b-Q12 = B** (a comissão do vendedor EducaManto em reais acompanha a venda, enquanto a pagar) e
  **1e-Q9 = A** (depois de paga, não muda mais): a 2b reusa a função `bv_que_acompanha` daqui, com
  o valor da página como denominador (premissa 39 da 2b). Registrado na seção 9 (bullet 2b): a
  função fica pura e genérica; se o nome mudar no plano daqui, a 2b acompanha.
- **2b-Q11 = A** e **2b-Q13 = C**: não tocam o BV. **Tamanho**: igual. **Abertas**: nenhuma.

### Costura da nona rodada — 14/10/2026

Nenhuma dúvida daqui nesta rodada. As respostas do 6a mudam o bullet 6a da seção 9: **6a-Q2** (a
calculadora não pergunta o canal) — o 6a não toca mais o snapshot nem o prefill do orçamento, e
sobe **depois** desta entrega (a 3a é dependência dura dele, pela sugestão da 6a-Q3); **6a-Q3 =
B** (sugere, não força) — o "Quem indicou?" sugerido no "Quem recebe o BV" da F1 é o que **a
cliente** respondeu no formulário (não "do orçamento", que não tem canal), e a linha de BV nova
no editor de Acréscimos sugere o recebedor a partir do detalhe do canal do evento; nada a
construir aqui — o 6a lê a chave do prefill que diz que o BV vai nascer. **Tamanho, ordem e
abertas**: iguais (nenhuma aberta).
