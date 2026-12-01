# Calculadora: desconto em %, PIX à vista e dias adicionais — plano e dúvidas

> **Onda** 3 (3b) · **Nível** 1 (constituição VI: endpoint novo, contrato do `calculate_quote` e
> do prefill alterados, card novo em duas telas, e três domínios — orçamento, agenda/grupo
> comercial e a função compartilhada com o EducaManto) · **Tamanho** G (~106 tarefas, igual depois
> da quarta rodada — _sexta rodada, 2b-Q1 = B_: **~99** se a 2b subir antes e construir o
> mecanismo de criar os dias do grupo, que a noite dos dias daqui reusa; ~106 se esta noite vier
> primeiro — _costura da sexta rodada: é a ordem mantida, então **~106**_; seção 10; 50 cenários: o núcleo de
> 500 linhas do orçamento refeito em "por dia + do pedido", desconto bilateral sobre o total com o
> BV que acompanha, acréscimo manual uma vez e BV sobre tudo, mensagem e PDF, calculadora, Novo
> evento com criação dos dias, aba Comercial; ~48 na noite do desconto e ~58 na dos dias; ver
> seção 10) · **Migration** não (desconto e dias moram
> no snapshot JSON do orçamento; o evento já tem os dois valores e o grupo já existe — salvo a
> coluna da premissa 28, decisão do plan) · **Decisões que governam** D3, D4, D5, a D2 pela 3a, e
> as respostas de 06/10 (3a-Q1 = B: o BV acompanha o valor final; 1b-Q1 = C, que responde a Q6: o
> cancelamento de vários dias é da 1b) e da segunda rodada de 06/10 (Q1 = A: o desconto vale
> sobre o total, a base do PIX; Q4 = A: a proposta de vários dias mostra um total por opção de
> duração, sem preço por dia; 1b-Q5 = B: cancelado só o 1º dia, a venda passa ao próximo dia que
> fica; 1c-Q4 = A, com o cancelado fora também do histórico, e 1c-Q5 = B: o cancelado some das
> telas e recusa escalar) e da terceira rodada de 13/10 (Q8 = B: o desconto é bilateral, % ou
> valor final; Q3 = A: a proposta mostra "de/por" e o desconto arredondado, e o PIX de 5% continua
> sozinho; Q2 = C: o PIX à vista no evento a comercial digita, sem botão; Q7: o acréscimo manual
> entra uma vez, por cima do valor, e o BV é calculado sobre tudo isso, antes da nota) e da quarta
> rodada de 13/10 (Q9 = B: o BV em reais continua, reformulado — uma vez, no passo do BV, encolhendo
> com o desconto, e a linha do BV nasce em %; Q5 = A: o dia fora de SP sem transporte perde só o
> veículo — é o "deslocamento por conta da contratante" da 262, reaproveitado por dia) ·
> **Depende de** 1b em produção para a noite dos dias (seção 9) — _sexta rodada_: e, pela
> **2b-Q1 = B** (os dias do EducaManto nascem todos juntos, agrupados), do mecanismo comum de
> criar o dia do grupo: a opção escolhida diz que ele vai para a 2b e que "o 3b passa a depender
> dele"; quem constrói e quem reusa segue a ordem do `ENCAVALAMENTO.md` (seção 9) — _costura da
> sexta rodada: na ordem A, recomendada e mantida no mapa, **a 3b constrói (noite 6) e a 2b reusa (noite 7)**, com a ponta
> `educamanto` no corpo do endpoint, que é da 2b (seção 4.2); esta noite não depende da 2b_ ·
> **Estado** planejado · **Base** `main` em `f6ad283`
> (01/10/2026) · **Escrito em** 01/10/2026 · **Conferido** ver seção 11 · **Respostas aplicadas**
> 06/10/2026 (duas rodadas) e 13/10/2026 (terceira e quarta rodadas — nenhuma dúvida aberta;
> sexta rodada: a 2b-Q1 = B muda quem constrói o "criar o dia do grupo", seção 9)

O dono ganha o desconto negociado **dentro do orçamento**: a comercial digita o % **ou** o valor
final de uma duração, e um calcula o outro (Q8 = B, 13/10); a proposta e o PDF mostram "de R$ X
por R$ Y" e o desconto arredondado (Q3 = A, 13/10), e o evento nasce com "valor antes do
desconto" e "valor de venda" separados (hoje 75 de 233 vendas têm desconto, todo digitado à mão
no evento); o PIX à vista de 5% continua calculado sozinho e deixa de somar com o negociado —
vale o maior (D4). No evento, o PIX à vista a comercial continua digitando, sem botão (Q2 = C).
O acréscimo digitado à mão entra **uma vez**, por cima do valor, também na "Duração extra" (não
se multiplica pelas horas), e o BV em % é calculado **sobre tudo isso**, antes da nota (Q7,
13/10). O BV de quem indicou **encolhe junto, na mesma proporção** (3a-Q1 = B, respondida em
06/10): a calculadora mostra o BV a repassar já com o desconto e no PIX à vista, e o evento grava
o BV pela mesma conta. O desconto vale sobre o **total do orçamento**, transporte, acréscimos e
nota inclusive — a mesma base do PIX à vista (Q1 = A, segunda rodada de 06/10). A calculadora
passa a orçar **vários dias** num pedido só — a venda fica no 1º dia e os outros viram eventos do
mesmo grupo, sem valor; a proposta lista os dias e mostra **um total por opção de duração**, sem
preço por dia (Q4 = A). Cancelar a venda inteira ou só alguns dias, sem desagrupar, é construído
na 1b (1b-Q1 = C) — inclusive só o 1º dia, que passa a venda e o orçamento ao próximo dia que fica
(1b-Q5 = B), por isso nada aqui supõe que o principal é o 1º dia do orçamento —, e a noite dos
dias sobe depois dela. ~~Restam duas perguntas, as duas para o clarify: o que o dia "sem
transporte" tira da conta (Q5) e, nascida da resposta de 13/10, o que acontece com o BV digitado
em reais, que a calculadora aceita hoje (Q9).~~ _(quarta rodada de 13/10)_ **Nenhuma pergunta
aberta.** O BV digitado em **reais** continua (Q9 = B): entra uma vez, por cima do valor, no
passo do BV, também na duração extra, e encolhe com o desconto como o em %; a linha do BV passa a
nascer com o "%" marcado. O dia adicional fora de SP sem transporte perde **só o veículo** (Q5 =
A) — o dono lembrou que isso é raro e, na prática, é o deslocamento pago pela cliente: o dia usa
o "deslocamento por conta da contratante" da 262, a mesma conta e o mesmo zero do motorista.

## 1. O pedido

Linha da tabela de ondas (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, §Features e ordem):

> | 3 | Calculadora: desconto e dias | 1 | G | não (snapshot JSON) | D3 + D4 + D5.
> `calculate_quote` é compartilhado com o EducaManto: chave nova neutra quando ausente. |

Decisões do dono que governam (copiadas do plano, não reabrir):

> | D3 | Desconto | % na calculadora, salvo no orçamento, mostrado na mensagem e no PDF, e levado
> ao evento como "valor antes do desconto" e "valor de venda". |
> | D4 | PIX à vista | Não soma com o desconto negociado: **vale o maior**. |
> | D5 | Dias adicionais | **Agora.** Cada dia adicional nasce igual ao primeiro e pode ser
> personalizado (personagens, duração, horário, transporte sim/não). A venda fica no 1º dia; os
> outros dias entram no grupo comercial (feature 055) sem valor. |

Respostas de 06/10/2026 que governam este item (mesmo documento, bloco "Respostas de
06/10/2026"; as palavras do dono estão na 3a-Q1 e na 1b-Q1 dos planos irmãos e na Q6 daqui):

> - **D2** — o BV nasce na calculadora e **acompanha o valor final na mesma proporção** (desconto
>   de PIX, arredondamento e negociação encolhem o BV junto) — 3a-Q1 = B. […] Regra nova: evento
>   com BV **exige o PIX de quem recebe o BV**, para ir à Planilha de Pagamentos.
> - **Cancelamento** — venda de vários dias cancela inteira ou só alguns dias, sem desagrupar, com
>   devolução parcial por dia (1b-Q1 = C, que responde também a 3b-Q6); […] o ensaio do show
>   cancelado **é cancelado junto**, com aviso a quem o marcou e aos artistas escalados (1c-Q3 =
>   C, trabalho da 1b).

Segunda rodada de 06/10/2026 (mesmo documento, bloco "Segunda rodada de 06/10/2026"; as palavras
do dono estão na Q1 e na Q4 daqui e na 1b-Q5, 1c-Q4 e 1c-Q5 dos planos irmãos):

> - **D31 — o cancelado deixa de aparecer, em vez de aparecer sinalizado.** "Ver esses eventos
>   cancelados deve ser uma função apenas de uma parte específica do sistema, para filtrar
>   cancelados e ver o que houve. Não deve ser algo que fica poluindo o calendário e outras coisas"
>   (1c-Q4); […]
> - **Cancelamento (1b)** — cancelar só o 1º dia passa a venda para o próximo dia que fica (1b-Q5 =
>   B); […]

A Q1 = A (o desconto vale sobre o total do orçamento, a base do PIX) e a Q4 = A (a proposta de
vários dias lista os dias e mostra um total por opção de duração, sem preço por dia) não mexem em
decisão D: estão na seção 7. A 1c-Q5 = B (o cancelado recusa escalar, convidar, link de avaliação
e pedido de figurino) está no plano 1c e alcança os dias daqui sem nada daqui.

Terceira rodada de 13/10/2026 (mesmo documento, bloco "Terceira rodada de 13/10/2026"; as
palavras do dono estão na Q2, Q3, Q7 e Q8 daqui):

> - **D3/D4** — o desconto é bilateral (digita o % ou o valor, um calcula o outro — 3b-Q8); a
>   proposta mostra quanto foi o desconto, arredondado, e o padrão de 5% do PIX continua
>   automático (3b-Q3); o PIX à vista no evento a comercial digita, como hoje (3b-Q2).
> - **D2 e a duração extra** — "o acréscimo adicionado manualmente é colocado por cima de tudo no
>   valor, e o BV é calculado em cima de tudo isso" (3b-Q7).

A premissa da triagem para a D5, logo abaixo, cita "BV em R$" entre o que entra uma vez: com a
Q7 o BV é calculado (%), e o BV digitado em reais virou a **Q9** (nasceu da resposta de 13/10).

Quarta rodada de 13/10/2026 (mesmo documento, bloco "Quarta rodada de 13/10/2026"; as palavras do
dono estão na Q5 e na Q9 daqui e na 3a-Q7 do plano irmão):

> - **D2** — o BV aceita reais e % no evento (3a-Q7) e continua em reais na calculadora,
>   reformulado (3b-Q9).

Com isso a premissa da triagem volta a valer ao pé da letra: o BV em R$ entra uma vez. A Q5 = A
não mexe em decisão D: está na seção 7.

Premissa da triagem para a D5 (`PLANO_BACKLOG_SETEMBRO.md`, "Premissas minhas" — o dono pode
corrigir no clarify da feature):

> - D5: o que é do pedido, e não do dia, entra uma vez — BV em R$ e taxa de urgência; a nota
>   incide sobre a soma (como o EducaManto, FR-016). Hoje a "Duração extra" multiplica tudo em
>   linha reta, inclusive o BV fixo.

Por que a ordem (mesmo documento, "Por que essa ordem"):

> As duas features da onda 3 tocam os mesmos arquivos e sobem juntas, à noite (a calculadora
> sangra primeiro), com verify cruzado de comissão, BV e DRE (o BV entra no CPV).

Riscos transversais que o plano já aponta para este item:

> - **Comissão por quatro portas** (tipo EDU, estorno no ciclo, BV fora da base, desconto e
>   retido): cada verify confere a comissão a pagar resultante; as ondas 1–3 pedem um verify
>   cruzado da Planilha e da DRE.
> - **Deploy cruzado**: campo novo no payload do portal, na gestão NFC e no snapshot do orçamento
>   nasce opcional no TypeScript e neutro quando ausente.
> - **Textos que mentem** e não podem ser copiados para as specs: […] a ajuda da Duração extra em
>   `OrcamentoCalculadoraPage.tsx` […].

_O que a triagem acrescentou (não é fala do dono): dias adicionais, vários vídeos e acessórios
eram "depois" na primeira leitura e o dono contrariou — são AGORA. A 3a (BV do orçamento chega ao
evento, 099b) mexe no mesmo prefill do `EventCreatePage` e vai primeiro; as duas sobem no mesmo
deploy, à noite._

## 2. O que existe hoje

Tudo aberto nesta base (`main` em `f6ad283`). A 303 **não** tocou o orçamento, o EducaManto, o
financeiro, `group_ops.py`, `orcamento_evento_ops.py`, `casting_ops.py` nem as páginas citadas;
dos arquivos que este plano cita ou vai tocar, ela tocou `app/calendar/routes.py`,
`event_ops.py`, `cancel_ops.py`, `app/api/agenda.py`, `agenda_read.py` (onde mora
`serialize_event_detail`), `agenda_write.py`, `app/models.py`, `app/constants.py`,
`frontend/apps/internal/src/lib/agenda.ts` (onde mora `OrcamentoResumo`) e o `docs/02`, e criou
`sumico_ops.py` (`git diff --stat 14cec75 f6ad283`; a lista inteira tem 39 arquivos) — as linhas
abaixo são as de **depois** dela, reabertas uma a uma.

**A conta do orçamento (`calculate_quote`)**

- `app/orcamento/quote_ops.py:58` — `calculate_quote(payload)` é uma função só, de 500 linhas, que
  devolve `{"quote", "snapshot"}`. Calcula **quatro colunas ao mesmo tempo** (1h, 2h, 3h, 4h): todo
  valor intermediário é uma lista de 4 posições (`cache_totals`, `totals`).
- Ordem da conta, por coluna: cachês de tabela + coordenador (`:151-233`) → markup (`:247-253`) →
  brinde do show (`:255-258`) → adicional noturno (`:260-267`) → técnico de som (`:269-274`) →
  maquiador (`:276-284`) → transporte especial e adicional BGE (`:286-309`) → transporte fora de SP
  (`:311-343`) → acréscimos (`:345-360`) → nota fiscal `÷ 0,84` (`:362-368`).
- **Não existe desconto em lugar nenhum da calculadora**: nenhuma chave no payload, no `quote` ou
  no `snapshot` (`:501-563`); `grep -i desconto` em `quote_ops.py` só acha a frase do PIX.
- **Acréscimos** (`:95-107` leitura, `:345-360` aplicação): percentual incide sobre o total já com
  transporte; valor fixo soma inteiro em cada coluna; `is_bv` é derivado do tipo `"BV"`
  (`app/constants.py:37`). A nota vem depois, então incide sobre os acréscimos.
  _(terceira rodada de 13/10)_ Os percentuais **não se compõem**: todo acréscimo em % — o BV
  inclusive — incide sobre o mesmo `t` de antes dos acréscimos (`:357-358`), então o BV de 10%
  **não** vê o "Outro" de R$ 200 da linha ao lado. A Q7 muda isso (passo 3 da seção 4.1). E o BV
  pode ser digitado em reais: no editor de acréscimos a caixinha "%" é por linha e nasce
  **desmarcada** em toda linha nova (`components/orcamento/AcrescimosEditor.tsx:50-60`, `:70`),
  BV inclusive — o mesmo editor serve à contratação Manto do EducaManto (`:7-10`). _(quarta
  rodada de 13/10 — Q9 = B)_ O BV em reais continua; a linha do BV passa a nascer com o "%"
  marcado (seção 4.3).
- _(quarta rodada de 13/10 — Q5)_ **O deslocamento por conta da contratante (262) já existe e é
  a conta da Q5 = A.** Com `deslocamento_responsavel == "cliente"` (`quote_ops.py:89-91`), o
  transporte fora de SP passa por `aplicar_deslocamento_cliente` (`app/orcamento/transport.py:37`,
  chamada em `quote_ops.py:324-325`): o veículo zera e ficam o adicional por pessoa e o adicional
  de show (`CLIENTE_INCLUI_ADICIONAL_SHOW = True`, `transport.py:4-6`, decisão do dono de 26/08);
  esses adicionais ficam fora da linha "Logística e Transporte" da mensagem, embutidos na
  apresentação (`quote_ops.py:330-336`), e a mensagem diz "_O deslocamento é por conta da
  contratante._" (`:464-465`). A mesma função serve ao prefill (`routes.py:3161-3164`), e o
  carrinho do motorista vale zero (`casting_ops.py:301-305`). Hoje vale para o pedido inteiro.
- **"Duração extra"** (`:370-372`): `total_custom = round(totals[3] / 4 * duracao_custom, 2)` — o
  total de 4h **já com transporte, acréscimos (fixos inclusive) e nota**, dividido por 4 e
  multiplicado pelas horas. É a "linha reta" do plano: transporte, brinde, BV em R$ e taxa de
  urgência em R$ são multiplicados junto. Só vale para `duracao_custom` fora de 1–4.
  _(terceira rodada de 13/10)_ O dono respondeu (Q7) que o acréscimo manual entra uma vez, por
  cima do valor: a régua passa a valer só para a base (seção 4.1, passo 4).
- **PIX à vista**: 5% fixo, escrito em dois lugares independentes — a mensagem
  (`quote_ops.py:453-458`, `tot * 0.95`, e a frase `:489` "_(desconto especial de 5%
  aplicado)_") e o PDF (`app/orcamento/pdf.py:196-203`, `totals[i]*0.95` e o rótulo "PIX à vista
  (5% desc.):"). O PDF **não** imprime o PIX da duração extra; a mensagem imprime (`:457-458`).
  O valor do PIX não é gravado em chave nenhuma do `quote`: só existe dentro do texto.
- **A mensagem parte o total em dois** quando há transporte da Manto (`_dur_block`, `:421-428`):
  "Valor da Apresentação" = total − transporte e "Logística e Transporte" = transporte, e depois
  o "VALOR TOTAL". Na duração extra o transporte **não** é multiplicado nessa linha (o total é),
  então a diferença cai inteira na "Apresentação". O PDF não tem essa quebra. Com desconto, é
  preciso dizer em qual das duas linhas ele aparece: a Q1 = A (segunda rodada de 06/10) pôs o
  desconto sobre o total, as duas linhas inclusive, e `total − transporte` feito sobre o valor
  final (`:424`) o jogaria inteiro na apresentação — as duas linhas mostram o valor cheio e
  somam o "de" (Q3 = A, 13/10; seção 4.1, passo 9).
  No espelho, 577 dos 1.773 orçamentos com a proposta guardada têm essa quebra (557 fora de SP).
- **Coordenadores e horário noturno são resolvidos antes da conta** (`:75-85`, `:92-93`): a
  quantidade de coordenadores sobe ao mínimo do personagem especial. No "só DJ" o piso cai para 0
  (`:76-79`), mas na prática **nunca zera**: o `or 1` da `:75` transforma o 0 em 1 e o mínimo
  padrão do especial é 1 (`:84`; o DJ não tem regra própria na configuração do espelho) — nenhum
  dos 2.484 snapshots tem 0 coordenadores. O snapshot guarda a quantidade **já normalizada**
  (`:535`), e `_compute_performer_caches` confia nela sem reaplicar o mínimo (`routes.py:2809`).
- **Personalizado** (`:374-399`): o valor final é digitado (ou cachê-base × multiplicador);
  transporte, nota e acréscimos **não** entram, e `total_custom` vira `None`.
- **Snapshot** (`:533-563`): guarda a entrada inteira (`performers`, `acrescimos`, `event_date`,
  `event_time`, `duracao_custom`, …). O `quote` (`:501-531`) guarda os quatro totais, a mensagem
  pronta e a memória de cálculo.
- `[texto que mente]` `quote_ops.py:3` diz que o núcleo foi "extraído de … `app/orcamento/routes.py`"
  e que é reusado "pela view Jinja": `app/orcamento/routes.py` não existe mais nesta base (a pasta
  só tem `__init__.py`, `pdf.py`, `pricing.py`, `quote_ops.py`, `settings.py`, `transport.py` e o
  fundo `Orcamento_blank.pdf`).

**Congelamento (020) e histórico**

- `app/models.py:1530-1553` — `OrcamentoHistory` tem `total_1h..total_4h` em colunas e dois textos
  JSON: `form_snapshot` (entrada) e `result_snapshot` (o `quote` congelado). Não há coluna para
  desconto nem para dias: tudo que for novo cabe no JSON, **sem migration**.
- `quote_ops.py:568-585` — `save_quote_history` grava o que recebe. `app/api/orcamento_write.py:57-70`
  (`POST /api/orcamento/salvar`) **não recalcula**: persiste o `quote` e o `snapshot` que o
  navegador devolveu do `/calcular`. O que a tela mandar, fica.
- `quote_ops.py:633-640` — `quote_for_entry` devolve o `result_snapshot` como está (020: "Ver",
  PDF e e-mail mostram o congelado); `legacy_quote` (`:588-630`) cobre os 711 registros sem
  `result_snapshot`.
- `app/api/orcamento_read.py:198-205` — os filtros de valor do histórico comparam `total_4h`.

**EducaManto usa a mesma função**

- `app/educamanto/quote_ops.py:109-156` — `_totais_contratacao` copia o `payload` que veio do
  navegador (`:121`), força `nota_fiscal=False` e `fora_sp=False` (`:122-123`), chama
  `calculate_quote` e lê `total_1h..4h` e `total_custom` (`:143-155`). Qualquer chave nova que
  mude o significado de `total_Xh` chega aqui.
- `app/educamanto/pricing_ops.py:364-374` — o EducaManto soma a parte Manto ao seu líquido e
  aplica a nota **uma vez, sobre a soma** (`_combinado`, FR-016); o PIX à vista dele é próprio
  (`AVISTA_FATOR = 0.95`, `:29`). O EducaManto já tem "dias" (`d1`, `d2`) e desconto por duração
  (`_fechar`, `:357-361`) — modelo dele, não compartilhado.

**A tela da calculadora**

- `frontend/apps/internal/src/pages/OrcamentoCalculadoraPage.tsx:299-313` — cálculo reativo: todo
  campo que muda dispara `POST /api/orcamento/calcular` depois de 400 ms (`:40`). É a "request por
  tecla".
- `OrcamentoCalculadoraPage.tsx:562-571` — o campo "Duração extra". `[texto que mente]` a ajuda
  da linha `:570`, "(preço = 4h + N × 4h × markup × 4h)", não descreve conta nenhuma: o código faz
  `total de 4h ÷ 4 × N`.
- `OrcamentoCalculadoraPage.tsx:183-209` — "Recalcular" repopula o formulário pelo `form_snapshot`,
  campo a campo. Não restaura `incluirDuracao`, o critério do personalizado nem os valores
  digitados do personalizado. O critério e os valores o snapshot tem (`quote_ops.py:553-561`) e o
  efeito não lê; o `incluir_duracao` **não é gravado no snapshot** (`:533-563` não tem a chave) —
  só sobrevive como `show_1h..show_4h` no `quote` congelado (`:513-516`). Recalcular um orçamento
  de "só 2h" pelo snapshot devolve as quatro durações.
- `OrcamentoCalculadoraPage.tsx:672-703` — o card "Resultado" mostra um valor por duração
  marcada; não mostra o PIX nem a duração extra.
- `frontend/apps/internal/src/lib/orcamento.ts:83-114` (`CalcularOrcamentoInput`), `:141-171`
  (`Quote`), `:345-365` (`OrcamentoFormSnapshot`) — os três contratos em TypeScript; campos que
  vieram depois (`memoria`, `deslocamento_responsavel`) já nasceram opcionais.
- `frontend/apps/internal/src/pages/OrcamentoResultadoPage.tsx:37-51` — a tela do orçamento gerado
  lista as durações marcadas e a duração extra, e mostra `quote.message` para copiar (`:205`);
  o botão "Criar evento" leva a `/events/new?orcamento_id=` (`:199`).
- `app/orcamento/pdf.py:78-244` — o PDF **re-deriva** o texto a partir do `quote` (não usa a
  mensagem): linhas por duração (`:142-169`), nota (`:171-175`), deslocamento (`:179-189`), formas
  de pagamento (`:196-216`). Uma página só, sem quebra.

**Do orçamento ao evento**

- `app/calendar/routes.py:3124-3201` — `_build_orcamento_prefill` (serve `GET
  /api/events/new/prefill`, `app/api/agenda.py:182`): devolve os quatro totais das colunas do
  histórico, recalcula o transporte pelo snapshot e **re-deriva** `total_custom` como
  `total_4h ÷ 4 × duracao_custom` (`:3176-3181`) em vez de ler o congelado.
- `frontend/apps/internal/src/pages/EventCreatePage.tsx:200-226` — o prefill grava o **mesmo
  número** em "Valor antes do desconto" e em "Valor de venda" (`:206-207`); trocar a duração faz o
  mesmo (`:280-308`). O desconto, hoje, é a comercial digitando por cima do "Valor de venda".
- `EventCreatePage.tsx:432` — `acrescimos: []` fixo (é o fato 2 do plano, assunto da 3a).
- `app/models.py:271-273` — o evento já tem `sale_value` e `sale_value_gross` ("valor antes do
  desconto (preço cheio); desconto = sale_value_gross - sale_value"), da feature 032.
- `frontend/apps/internal/src/components/EventFormBlocks/ValoresBlock.tsx:131-180` — os dois
  campos lado a lado e o selo "N% de desconto" calculado na tela (`:64`, `:176-180`).
  `ComercialSection.tsx:823-869` mostra "Valor antes do desconto" e "Desconto" no detalhe.
- `app/financeiro/vendas_ops.py:270-276` — o Dashboard Comercial já soma `desconto_concedido`
  (bruto − venda) das vendas do período.
- `app/financeiro/comissoes_ops.py:656-686` — a comissão é `% × (sale_value − BV)`: o desconto já
  reduz a comissão, porque a base é o valor de venda. Em evento EducaManto a base é o lucro
  (`venda − BV − cachês`, com o custo do grupo inteiro quando é principal, `:669-677`): o desconto
  reduz do mesmo jeito, e os cachês dos dias adicionais entram na base.
- `app/calendar/orcamento_evento_ops.py:275-313` — `aplicar_valores_do_orcamento` (273, vínculo
  posterior): grava `sale_value = sale_value_gross = total` (`:302-303`), só para duração 1–4 e só
  em evento sem venda.
- `app/calendar/routes.py:3273-3305` — `_criar_acrescimos_do_orcamento` calcula o percentual sobre
  `event.sale_value` (`:3283`, `:3291-3294`) — o defeito de base do BV que a 3a corrige.
- `app/calendar/orcamento_evento_ops.py:318-325` e `app/api/agenda_write.py:863-877` — **um
  orçamento só pode estar em um evento vivo** (1:1): a criação responde 409 "Esse orçamento já
  virou o evento #N", e o vínculo posterior levanta `OrcamentoJaVinculado` (`:392-394`).
- `app/calendar/routes.py:3688-3793` — `_create_event_core` cria **um** evento por chamada, depois
  de **um** `insert_event` no Google (`agenda_write.py:880`). Com orçamento, recalcula os cachês
  pelo snapshot para a duração real (`:3724-3731`, feature 236) e cria as vagas padrão.
- `app/calendar/routes.py:3322` — "SHOW sempre pede ensaio" é regra do servidor; com
  `needs_rehearsal` o núcleo chama `_notify_ensaio_team` (`:3779-3780`), que manda e-mail.
  A mesma regra vive em **mais dois lugares**: o sync do Google religa `needs_rehearsal` e manda o
  e-mail em todo evento de tipo SHOW que esteja com o flag desligado (`routes.py:2289-2296`), e a
  troca de tipo **para** SHOW religa (`_entrar_em_show`, `event_ops.py:423-428`). A edição sem
  troca de tipo **não** reimpõe: grava a caixinha que a tela mandar (`update_event_core`,
  `event_ops.py:941`; `save_logistics`, `:194`) — quem religa depois é o sync. Evento SHOW criado
  "sem ensaio" (ou desmarcado à mão) volta a pedir ensaio, com novo e-mail, na rodada seguinte do
  sync. E a pendência de Ensaio da Home **nem olha a caixinha** quando o tipo é SHOW: lista todo
  evento futuro com `needs_rehearsal` **ou** de tipo SHOW que ainda não tenha ensaio ligado
  (`app/api/dashboard_service.py:149-163`). "Dia adicional de SHOW sem ensaio" exigiria exceção
  em três lugares (criação, sync e pendência) — por isso virou a premissa 24, não pergunta.
- `app/calendar/routes.py:3433-3476` — as vagas de **personagem** nascem de `data["characters"]`
  (a lista que a tela manda); `orc_caches` só empresta o teto, por posição (`:3430`, `:3445`). Sem
  `characters`, o evento nasce só com as vagas de apoio (`_create_extra_roles_from_orcamento`,
  `:3484-3534`). Hoje quem monta `characters` é o React, a partir de `prefill.caches`
  (`EventCreatePage.tsx:212-224`).
- `app/calendar/routes.py:2782` — `_compute_performer_caches(snapshot, horas_extra)`: os tetos de
  cachê por papel saem do snapshot (performers, horário noturno, fora de SP e km).
- O gêmeo Jinja da criação continua registrado (`app/calendar/routes.py:3939`, `create_event`,
  com `templates/event_create.html`); a SPA atende `/events/new`
  (`frontend/apps/internal/src/App.tsx:98`).

**Grupo comercial (053/054/055) e a cobrança como uma venda só (299)**

- `app/calendar/group_ops.py:1-32` — não há tabela de grupo: o outro evento aponta para o
  principal por `group_leader_id` (`app/models.py:322`); `group_name` só no principal (`:324`).
- `group_ops.py:47-52` e `:96-99` — agrupar **apaga 14 campos comerciais** do outro evento
  (venda, bruto, data da venda, vendedor, comissão, forma de pagamento, transporte, acréscimo,
  nota e o `orcamento_history_id`); desagrupar não devolve (`:204-231`).
- `group_ops.py:116-139` — travas: principal não pode ser satélite de outro; ENSAIO não entra;
  evento que já é de um grupo não entra em outro.
- `app/api/agenda_write.py:2226-2289` — `POST /api/events/<id>/grupo`; RBAC de
  `group_ops.pode_agrupar` (`:102-113`): Comercial, Financeiro ou Superadmin.
- `app/financeiro/cobranca_ops.py:1-18`, `:217-243`, `:301-324`, `:403-430` — a venda é do
  principal; o recebido soma os comprovantes de todos os eventos do grupo; a data do grupo é a
  **menor** data entre os eventos vivos; `vendas_desde` só lista principais
  (`group_leader_id IS NULL`), então o outro evento do grupo nunca aparece em "Sem valor".
- `app/financeiro/comissoes_ops.py:615-620` e `app/api/financeiro_read.py:374-376`, `:394-399` — o
  custo de cachês do grupo soma os satélites no principal; receita e auditoria pulam o satélite.
- `app/calendar/cancel_ops.py:289-292` — o principal não pode ser cancelado enquanto tiver
  satélites ("Desagrupe os eventos satélites antes de cancelar este evento"). É o que a 1b muda
  (1b-Q1 = C, 06/10): cancelar todos os dias ou só alguns, sem desagrupar.
- `app/calendar/sumico_ops.py:95-104`, `:166-172` — para a trava do sync (303), evento de grupo
  (principal ou satélite) **nunca é "vazio"**: some do Google → é marcado, não apagado.
- `app/api/agenda_write.py:1258-1263` — vincular orçamento a um satélite é recusado com 409 ("o
  orçamento é do evento principal").

**Cachê por duração (236) e 3 horas (098)**

- `specs/236-cache-por-duracao/spec.md` (decisão 5 e FR-007): em 14/08 o dono decidiu que **o
  preço ao cliente da duração extra não mudava** naquela feature ("a regra `total de 4h ÷ 4 ×
  horas` do orçamento permanece como está"); só o cachê ganhou a régua "base de 4h ÷ 4 × horas +
  adicionais fixos sem escalar".
- `EventCreatePage.tsx:295-308` e `:735-760` — "Outra (h)" no card do orçamento: usa o
  `total_custom` do orçamento quando a duração bate, senão a mesma régua linear.
- `app/calendar/orcamento_evento_ops.py:293-296` — o vínculo posterior não aplica valores para
  duração acima de 4h.

**Docs**

- `docs/02_MAPA_DE_PAGINAS_E_UX.md:1748` descreve a calculadora sem citar a "Duração extra" nem a
  ajuda; `:2031-2033` (entrada da 236) descreve o "Outra (h)" do Novo evento. Nenhum dos dois
  trechos fala em desconto, PIX ou dias.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho desta rodada é fresco (orçamentos até 30/09). Mesmo assim, os três primeiros números se
recontam em produção antes do specify, porque decidem o que entra no verify.

**Orçamentos** — 2.484 no histórico (13/04 a 30/09), todos com `form_snapshot`; 1.773 com
`result_snapshot` (os outros 711 caem no `legacy_quote`). Ritmo: 392 a 533 por mês desde julho.

```sql
SELECT count(*), count(form_snapshot), count(result_snapshot),
       min(created_at)::date, max(created_at)::date
FROM orcamento_history;

SELECT to_char(created_at,'YYYY-MM') AS mes, count(*),
       count(*) FILTER (WHERE COALESCE(NULLIF(form_snapshot::jsonb->>'duracao_custom','')::numeric,0) > 4)
FROM orcamento_history WHERE form_snapshot LIKE '{%' GROUP BY 1 ORDER BY 1;
```

**"Duração extra" (acima de 4h)** — 107 orçamentos (4,3%), 90 deles desde julho (34 em julho, 23
em agosto, 33 em setembro). As durações: 6h (43), 5h (18), 8h (17), 7h (11), 9h (7), 10h, 12h
(3 cada), 11h, 18h (2 cada) e um de 46h. Desses 107: 46 com nota fiscal, 27 fora de SP (o
transporte é multiplicado pelas horas), 13 com acréscimo e **8 com acréscimo em R$ fixo**
(multiplicado pelas horas). **Nenhum** tem BV em R$ fixo — o caso "BV fixo multiplicado" do plano
existe no código e não aconteceu no espelho.

```sql
WITH x AS (
  SELECT form_snapshot::jsonb AS f,
         COALESCE(NULLIF(form_snapshot::jsonb->>'duracao_custom','')::numeric,0) AS dc
  FROM orcamento_history WHERE form_snapshot LIKE '{%')
SELECT count(*) FILTER (WHERE dc > 4) AS dur_extra,
       count(*) FILTER (WHERE dc > 4 AND (f->>'fora_sp')::boolean) AS fora_sp,
       count(*) FILTER (WHERE dc > 4 AND (f->>'nota_fiscal')::boolean) AS com_nota,
       count(*) FILTER (WHERE dc > 4 AND EXISTS (
         SELECT 1 FROM jsonb_array_elements(COALESCE(f->'acrescimos','[]'::jsonb)) a
         WHERE NOT (a->>'is_percent')::boolean)) AS acrescimo_fixo,
       count(*) FILTER (WHERE dc > 4 AND EXISTS (
         SELECT 1 FROM jsonb_array_elements(COALESCE(f->'acrescimos','[]'::jsonb)) a
         WHERE (a->>'is_bv')::boolean AND NOT (a->>'is_percent')::boolean)) AS bv_fixo
FROM x;
```

**Acréscimos** — 177 orçamentos têm algum; 35 têm BV. Por tipo: "Outro" em R$ (164), BV em %
(33, todos de 10%), "Deslocamento/Logística" em R$ (25), "Outro" em % (24), "Taxa de urgência" em
R$ (2) e **BV em R$ (2, os dois com valor 10 — têm cara de "10%" digitado sem marcar o
percentual)**. Nenhum acréscimo negativo e nenhum com "desconto" na descrição: o desconto não está
sendo improvisado pelos acréscimos. O "Personalizar valores" foi usado em 6 orçamentos.

```sql
WITH a AS (
  SELECT jsonb_array_elements(COALESCE(form_snapshot::jsonb->'acrescimos','[]'::jsonb)) AS a
  FROM orcamento_history WHERE form_snapshot LIKE '{%')
SELECT a->>'tipo', (a->>'is_percent')::boolean, count(*),
       min((a->>'value')::numeric), max((a->>'value')::numeric)
FROM a GROUP BY 1, 2 ORDER BY 3 DESC;
```

_(terceira rodada de 13/10 — Q7)_ **O que a regra nova do dono muda nos orçamentos de hoje.**
(a) "O BV é calculado em cima de tudo isso": **9** dos 35 orçamentos com BV têm BV em % e mais
um acréscimo (nos 9, um "Outro" ou "Deslocamento/Logística" em R$; de julho e setembro) — neles
o BV passa a incidir também sobre o outro acréscimo, e o preço sobe de BV% × esse acréscimo.
Nenhum deles virou evento. (b) "O acréscimo manual entra uma vez": os **8** de duração extra com
acréscimo em R$ (seção acima) — neles o preço da duração extra cai. (c) O BV digitado **em
reais** continua nos **2** de valor 10 (13/07 e 12/08); **1** deles virou evento (o 1218 do
plano 3a, que hoje não tem acréscimo nenhum gravado — o BV se perdeu no caminho, o defeito que a
3a conserta). No evento, o BV lançado à mão também pode ser em reais, e o único BV da tabela de
acréscimos de evento do espelho inteiro é em reais (lançado na aba Comercial, não veio de
orçamento) — esse lado é da 3a (3a-Q5), não desta pergunta. É a base da **Q9**. Na contratação Manto do EducaManto, nenhum dos 39 snapshots traz a
palavra `acrescimos` (5 têm contratação Manto). _(quarta rodada de 13/10 — Q9 = B)_ Os 2 de BV em
reais (orçamentos 1277 e 1784, conferidos pelo `sql_ro.py`) têm só o BV como acréscimo e nenhuma
duração extra: pela regra reformulada dão **o mesmo preço** de hoje (o BV em reais já entrava uma
vez em cada coluna) — não são exceção da paridade.

```sql
WITH o AS (
  SELECT id, created_at, form_snapshot::jsonb AS f,
         COALESCE(NULLIF(form_snapshot::jsonb->>'duracao_custom','')::numeric,0) AS dc
  FROM orcamento_history WHERE form_snapshot LIKE '{%'),
a AS (
  SELECT o.id, o.created_at, o.dc, x->>'tipo' AS tipo, (x->>'is_percent')::boolean AS pct,
         (x->>'value')::numeric AS v
  FROM o, jsonb_array_elements(COALESCE(o.f->'acrescimos','[]'::jsonb)) x
  WHERE COALESCE(x->>'tipo','') <> '' AND COALESCE((x->>'value')::numeric,0) <> 0),
bvo AS (SELECT DISTINCT a1.id FROM a a1 WHERE a1.tipo = 'BV' AND a1.pct
          AND EXISTS (SELECT 1 FROM a a2 WHERE a2.id = a1.id AND a2.tipo <> 'BV'))
SELECT (SELECT count(*) FROM bvo) AS bv_pct_com_outro,
       (SELECT count(DISTINCT id) FROM a WHERE tipo = 'BV' AND NOT pct) AS bv_em_reais,
       (SELECT count(DISTINCT id) FROM a WHERE dc > 4 AND tipo <> 'BV' AND NOT pct) AS extra_fixo,
       (SELECT count(*) FROM calendar_events e
         WHERE e.orcamento_history_id IN (SELECT id FROM bvo)) AS eventos_bvo;

SELECT count(*) FILTER (WHERE is_bv), count(*) FILTER (WHERE is_bv AND NOT is_percent)
FROM event_acrescimos;

SELECT e.id, (SELECT count(*) FROM event_acrescimos ea WHERE ea.event_id = e.id)
FROM calendar_events e JOIN orcamento_history o ON o.id = e.orcamento_history_id
WHERE o.form_snapshot::jsonb->'acrescimos' @> '[{"tipo":"BV","is_percent":false}]';

SELECT count(*), count(*) FILTER (WHERE snapshot LIKE '%acrescimos%'),
       count(*) FILTER (WHERE snapshot LIKE '%contratacao_manto%')
FROM educamanto_quotes;
```

_(terceira rodada de 13/10 — Q3)_ **O desconto acima dos 5% não é só de quem paga à vista.** Dos
17 eventos com desconto acima de 5% desde junho (principais, não cancelados), 8 são "à vista", 8
"PIX parcelado" e 1 faturado: a equipe dá o desconto a mais também a quem não paga à vista — é o
que a Q3 = A desenha (o negociado vale no valor total de cada duração, em toda forma de
pagamento, e o PIX à vista fica com o maior dos dois).

```sql
WITH d AS (
  SELECT payment_method, (sale_value_gross - sale_value)/sale_value_gross*100 AS pct
  FROM calendar_events
  WHERE cancelled_at IS NULL AND group_leader_id IS NULL AND start_at >= '2026-06-01'
    AND sale_value_gross > sale_value AND sale_value_gross > 0)
SELECT payment_method, count(*) FROM d WHERE pct > 5.1 GROUP BY 1 ORDER BY 2 DESC;
```

**Desconto, hoje, é digitado no evento** — dos 233 eventos com venda desde 01/06 (principais, não
cancelados), **75 têm desconto** (bruto > venda), R$ 23.323,68 no total, 6,0% em média. Em 72 dos
74 que vieram de orçamento, o "valor antes do desconto" é exatamente um dos totais do orçamento:
a comercial deixa o bruto e digita a venda por cima. Por faixa: **53 de ~5%** (43 "à vista", 9
PIX parcelado, 1 faturado), 15 entre 5% e 10%, 5 abaixo de 5%, 2 acima de 10%. Dos 89 eventos "à
vista", 53 têm desconto e **36 não têm** — ou a cliente não levou os 5%, ou o desconto foi dado
sem registrar o bruto.

```sql
WITH d AS (
  SELECT payment_method, round((sale_value_gross - sale_value)/sale_value_gross*100, 1) AS pct
  FROM calendar_events
  WHERE cancelled_at IS NULL AND group_leader_id IS NULL AND start_at >= '2026-06-01'
    AND sale_value_gross > sale_value AND sale_value_gross > 0)
SELECT CASE WHEN pct < 4.9 THEN '<4,9' WHEN pct <= 5.1 THEN '~5' WHEN pct <= 10.1 THEN '5-10'
            WHEN pct <= 15.1 THEN '10-15' ELSE '>15' END AS faixa,
       count(*), count(*) FILTER (WHERE payment_method = 'avista') AS avista
FROM d GROUP BY 1 ORDER BY 1;

SELECT payment_method, count(*), count(*) FILTER (WHERE sale_value_gross > sale_value)
FROM calendar_events
WHERE cancelled_at IS NULL AND group_leader_id IS NULL AND start_at >= '2026-06-01'
  AND sale_value >= 1 GROUP BY 1 ORDER BY 2 DESC;
```

_(crítica de completude, 02/10)_ **O desconto negociado, hoje, é um valor redondo — não um
percentual.** Dos 75 descontos, 53 são o do PIX (~5%; 51 deles 5% exatos). Dos outros **22**, só
**1** é um percentual inteiro; **21** fecharam num valor de venda sem centavos, 18 em múltiplo de
R$ 10 e 16 em múltiplo de R$ 50. A equipe negocia o **valor final** ("fecha por R$ 2.200") e o
percentual é o que sobra da conta. A D3 manda digitar o % — a consequência foi a Q8, respondida
em 13/10: B, o desconto é bilateral (% ou valor final, um calcula o outro).

```sql
WITH d AS (
  SELECT sale_value, (sale_value_gross - sale_value)/sale_value_gross*100 AS pct
  FROM calendar_events
  WHERE cancelled_at IS NULL AND group_leader_id IS NULL AND start_at >= '2026-06-01'
    AND sale_value_gross > sale_value AND sale_value_gross > 0)
SELECT CASE WHEN pct BETWEEN 4.9 AND 5.1 THEN 'pix_5' ELSE 'negociado' END AS grupo, count(*),
       count(*) FILTER (WHERE abs(pct - round(pct)) < 0.005) AS pct_inteiro,
       count(*) FILTER (WHERE sale_value = trunc(sale_value)) AS venda_sem_centavos,
       count(*) FILTER (WHERE mod(sale_value, 10) = 0) AS mult_10,
       count(*) FILTER (WHERE mod(sale_value, 50) = 0) AS mult_50
FROM d GROUP BY 1;
```

**Grupos comerciais** — só **7 grupos** no banco inteiro, com 22 satélites (um grupo CORP tem 13,
todos no mesmo dia). **4 são de vários dias** (um de 4 dias seguidos em junho, dois de 2 dias, e o
EducaManto 1321 com 3 datas em outubro); 6 têm nome (055). Em dois deles o principal **não** é o
primeiro dia (principal em 21/06, satélite em 20/06). 20 dos 22 satélites vieram do Google; 2
nasceram na plataforma. Nenhum satélite tem valor nem orçamento (o agrupamento apaga). Só 1
principal tem orçamento vinculado. **Os três grupos de vários dias de junho são de tipo R&I, e em
dois deles os personagens mudam de um dia para o outro** (grupo 364, de 18 a 21/06: "BOB ESPONJA +
SANDY", "MAPLE + ZAYU", "CONFEITEIRO MALUKO…", "SUPER MAN + MULHER MARAVILHA"; no 288 é a mesma
"SEREIA BRILHANTE" nos dois dias); **nenhum grupo de vários dias é SHOW**, nenhum evento deles
pede ensaio, e só o EducaManto 1321 está marcado fora de SP (revisão de negócio, 02/10 —
primeira consulta abaixo).

```sql
-- tipo, ensaio e fora de SP de cada dia dos grupos de vários dias
SELECT l.id, l.event_type, l.start_at::date, l.needs_rehearsal, l.is_outside_sp,
       s.id, s.event_type, s.start_at::date, s.needs_rehearsal, s.is_outside_sp
FROM calendar_events l JOIN calendar_events s ON s.group_leader_id = l.id
WHERE s.start_at::date <> l.start_at::date ORDER BY l.id, s.start_at;

SELECT l.id, l.start_at::date, l.sale_value, l.orcamento_history_id,
       (SELECT count(*) FROM calendar_events s WHERE s.group_leader_id = l.id) AS satelites,
       (SELECT string_agg(DISTINCT to_char(s.start_at,'DD/MM'), ', ')
        FROM calendar_events s WHERE s.group_leader_id = l.id) AS datas
FROM calendar_events l
WHERE EXISTS (SELECT 1 FROM calendar_events s WHERE s.group_leader_id = l.id)
ORDER BY l.start_at;

SELECT count(*), count(*) FILTER (WHERE sale_value IS NOT NULL),
       count(*) FILTER (WHERE orcamento_history_id IS NOT NULL),
       count(*) FILTER (WHERE source = 'platform')
FROM calendar_events WHERE group_leader_id IS NOT NULL AND cancelled_at IS NULL;
```

**Eventos nascidos de orçamento** — 170 eventos vivos apontam para um orçamento; em 9 o orçamento
tinha duração extra e 8 eventos duram mais de 4h30.

```sql
SELECT count(*),
       count(*) FILTER (WHERE COALESCE(NULLIF(o.form_snapshot::jsonb->>'duracao_custom','')::numeric,0) > 4),
       count(*) FILTER (WHERE extract(epoch FROM (e.end_at - e.start_at))/3600 > 4.5),
       count(*) FILTER (WHERE e.sale_value_gross > e.sale_value AND e.sale_value_gross IN
                        (o.total_1h, o.total_2h, o.total_3h, o.total_4h))
FROM calendar_events e JOIN orcamento_history o ON o.id = e.orcamento_history_id
WHERE e.cancelled_at IS NULL;
```

_(segunda rodada de 06/10)_ **A proposta que separa apresentação e transporte** — 577 dos 1.773
orçamentos com `result_snapshot` têm, na mensagem, as linhas "Valor da Apresentação" e
"Logística e Transporte" (557 deles fora de SP; os outros, transporte especial de personagem);
458 dos 1.389 desde julho. É onde a Q1 = A (desconto sobre o total) encontrou a Q3 —
respondida em 13/10: A, as duas linhas com o valor cheio.

```sql
SELECT count(*),
       count(*) FILTER (WHERE result_snapshot LIKE '%Logística e Transporte%'),
       count(*) FILTER (WHERE result_snapshot LIKE '%Logística e Transporte%'
                          AND form_snapshot::jsonb->>'fora_sp' = 'true'),
       count(*) FILTER (WHERE created_at >= '2026-07-01'),
       count(*) FILTER (WHERE created_at >= '2026-07-01'
                          AND result_snapshot LIKE '%Logística e Transporte%')
FROM orcamento_history WHERE result_snapshot IS NOT NULL;
```

**O que os números dizem sobre o tamanho.** O desconto e o PIX tocam 1 em cada 3 vendas: é a
parte de maior uso e a menor em código. Os dias adicionais são a parte grande do código e a de
menor volume — 4 grupos de vários dias em quatro meses. Não muda a decisão (D5 é AGORA), mas muda
o desenho: vale o caminho mais simples que entregue os dias sem reescrever a criação de evento.

**Recontar em produção antes do specify** (só leitura): as três primeiras consultas, mais os 2 BV
em R$ fixo de valor 10 (se virarem evento depois do deploy, a 3a leva o erro de digitação ao BV
do evento; se já viraram, ficam como estão — 3a-Q4 = A, segunda rodada de 06/10: o passado não
se mexe). _(terceira rodada de 13/10)_ E as três contagens da Q7 acima (BV em % com outro
acréscimo, duração extra com acréscimo em R$, BV em reais): dizem quantas propostas mudariam de
preço se fossem recalculadas, e o BV em reais é o que a Q9 decide. _(quarta rodada: Q9 = B — o BV
em reais só muda de preço se tiver duração extra ou outro BV junto; recontar também isso.)_

## 4. Desenho proposto

Três peças, na ordem em que o risco cresce: (A) desconto, em % ou pelo valor final (Q8 = B), (B)
PIX à vista "vale o maior", (C) dias adicionais. A e B são a mesma mexida na ponta da conta; C
mexe no meio dela e na criação de evento. _(13/10)_ A resposta da Q7 acrescenta uma mexida no
meio que vale para todo orçamento, com ou sem dias: a ordem de acréscimos e BV (passos 3 e 4) —
sobe com A e B, na noite do desconto. Onde o desenho depende de uma resposta da seção 7, está
marcado **[Qn]**.

### 4.1 Backend — `calculate_quote` (`app/orcamento/quote_ops.py`)

**Contrato de entrada (chaves novas, todas opcionais; ausentes = a conta de hoje, byte a byte):**

```
desconto_pct?: number          # 0 < d < 100. Ausente, 0 ou vazio = sem desconto.
desconto_valor?: number        # (Q8 = B, 13/10) o valor final digitado para UMA duração
desconto_duracao?: "1h"|"2h"|"3h"|"4h"|"extra"   # a duração a que o valor se refere
                               # Com os dois: o servidor acha o % (passo 6) e ignora
                               # desconto_pct. Ausentes = o % digitado (ou sem desconto).
dias_adicionais?: [            # Ausente ou [] = orçamento de um dia só (o de hoje).
  {
    event_date?: "AAAA-MM-DD",
    event_time?: "HH:MM",
    performers?: Performer[],   # ausente = os mesmos do 1º dia ("nasce igual")
    coordenador_qty?: number,   # ausente = o do 1º dia
    duracao?: number | null,    # null/ausente = acompanha a coluna (1h, 2h, 3h, 4h, extra);
                                # N = este dia tem sempre N horas, em todas as colunas
    deslocamento_responsavel?: "manto" | "cliente"
                                # (Q5 = A, quarta rodada de 13/10 — era `transporte?: boolean`)
                                # só pesa fora de SP; ausente = o do pedido (a chave da 262).
                                # "cliente" = o dia "sem transporte": sai o veículo, ficam os
                                # adicionais (aplicar_deslocamento_cliente, transport.py:37)
  }
]
```

**Contrato de saída — `quote` (chaves novas opcionais; ausentes em tudo que já está salvo):**

```
total_1h..total_4h, total_custom   # PASSAM A SER o valor final (com desconto, soma dos dias).
                                   # Sem desconto e sem dias: idênticos aos de hoje.
bruto_1h..bruto_4h, bruto_custom?  # preço cheio (antes do desconto). Ausente = igual ao total.
base_4h?                           # (Q7, 13/10) apresentação + transporte de 4h, antes dos
                                   # acréscimos: o ponto de partida da duração extra (passo 4),
                                   # congelado para o "Outra (h)" do Novo evento (premissa 42)
desconto_pct?: number | null       # o % exato (com o valor digitado, sem arredondar)
desconto_pct_texto?: string        # o % como a proposta mostra, arredondado ("8,3") — Q3 = A
pix_pct?: number                   # % efetivo do PIX à vista = max(5, desconto_pct)
pix_1h..pix_4h, pix_custom?        # bruto × (1 − pix_pct/100). Ausente = total × 0,95 (legado).
bv_1h..bv_4h, bv_custom?           # BV a repassar com o desconto: BV cheio × total ÷ bruto
                                   # (3a-Q1 = B, passo 6a). Ausente = orçamento sem BV.
bv_pix_1h..bv_pix_4h, bv_pix_custom?  # o mesmo, no PIX à vista: BV cheio × pix ÷ bruto
dias?: [ { indice, fmt_date, fmt_time, team_lines, duracao, has_show,
           deslocamento_responsavel } ]   # (Q5 = A) era `transporte`
                                   # só quando há dias adicionais; o 1º dia é o índice 0.
                                   # Sem valor por dia (Q4 = A): o total de cada dia fica
                                   # só na memória de cálculo (passo 8)
```

O "BV cheio" é a soma, na coluna, dos `valores_brl` das linhas de BV do snapshot — a chave que a
3a cria (B2 de lá) e que **continua sendo o valor cheio**, o que o acréscimo somou ao preço antes
do desconto. As chaves `bv_*` são internas: a mensagem e o PDF não falam de BV (hoje também não).

**Contrato de saída — `snapshot`:** ganha `desconto_pct` e `dias_adicionais` (a entrada
normalizada), para o "Recalcular" e para a criação dos eventos — e, quando a comercial digitou o
valor final (Q8 = B), `desconto_valor` e `desconto_duracao`, para o "Recalcular" reabrir o campo
como ela digitou. Ausentes = neutro. _(Q9 = B, quarta rodada de 13/10)_ A linha de BV em reais
fica no `snapshot["acrescimos"]` como foi digitada (`is_percent: false`, `value` = o valor), com
`valores_brl` = o valor em todas as colunas (zeros no personalizado) — nenhuma chave nova; o
"Recalcular" a reabre em reais, como foi cotada (o "%" marcado é só da linha nova, 4.3).

**Por que `total_Xh` vira o valor final, e o cheio ganha chave nova (e não o contrário).** Todo
consumidor que eu não tocar continua lendo `total_Xh`: as colunas do histórico e o filtro de valor
(`orcamento_read.py:198-205`), os chips da aba Comercial (`orcamento_evento_ops.py:96-99`), o PDF
de um deploy atrás, o EducaManto. Se algum ficar para trás, mostra o que a cliente **paga** — o
erro inofensivo. Com a escolha inversa, o consumidor esquecido mostraria o preço cheio como se
fosse o fechado.

**A conta nova, na ordem:**

1. **Por dia** — o trecho de hoje que vai de `compute_show_pricing` até o transporte fora de SP
   (`quote_ops.py:114-343`) vira uma função interna `_calcular_dia(dia, regras)`, chamada uma vez
   para o 1º dia e uma vez por dia adicional. Devolve os quatro totais do dia, o cachê-base, as
   linhas de equipe, o transporte e as linhas da memória. É **extração, sem mudar conta**: com
   `dias_adicionais` ausente, o resultado é o de hoje. O que é **do dia**: cachês × markup,
   coordenador, brinde do show, adicional noturno (pelo horário daquele dia), técnico de som,
   maquiador, transporte especial, adicional BGE e transporte fora de SP ~~(se o dia tem
   `transporte`; **[Q5]** diz o que sai quando não tem)~~. _(Q5 = A, quarta rodada de 13/10)_ O
   transporte fora de SP de cada dia segue o `deslocamento_responsavel` do dia (ausente = o do
   pedido) pelo **mesmo trecho de hoje** (`quote_ops.py:311-343`), que passa para dentro de
   `_calcular_dia`: "cliente" chama `aplicar_deslocamento_cliente` — sai só o veículo, ficam o
   adicional por pessoa e o de show — e põe os adicionais na apresentação, não na "Logística e
   Transporte"; "manto", a conta inteira. Nenhuma regra nova: é a 262 por dia.
2. **Soma dos dias, por coluna** — dia que "acompanha" entra com o valor da coluna; dia com
   `duracao` fixa entra com o valor daquela duração em todas as colunas (1–4h pela tabela do dia;
   acima de 4h pela régua de hoje, `4h do dia ÷ 4 × horas`).
3. **O que é do pedido, uma vez só, na ordem que o dono deu** (premissa do plano para a D5 e
   Q7, 13/10: "o acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é
   calculado em cima de tudo isso"), por coluna, sobre a **base** (a soma dos dias, ou o dia
   único: apresentação + transporte): (3a) os acréscimos manuais que não são BV — em R$ somam
   **uma vez**, inteiros; em % incidem sobre a base, como hoje; (3b) o **BV** em % incide sobre a
   base **mais** os acréscimos de 3a — "em cima de tudo isso" —, e não sobre a nota (D2: "10% do
   preço antes do BV e da nota"); com mais de uma linha de BV, cada uma sobre o mesmo número, sem
   uma ver a outra; ~~o BV digitado em reais é a **[Q9]**~~ _(Q9 = B, quarta rodada de 13/10)_ o
   **BV digitado em reais** entra **aqui, no passo do BV** — depois dos acréscimos manuais de 3a e
   antes da nota —, inteiro, **uma vez** por coluna, como o dono pediu ("entra uma vez, por cima
   do valor"); não entra na base do BV em % (nem o em % na dele: os BVs não se veem, premissa
   41b). Em 3a ele seria base do BV em %, um BV sobre outro BV — o que a premissa 41b recusa; para
   o preço dá o mesmo em todo orçamento com um BV só (todos os do espelho). Fica dentro da nota,
   como o em % (D2: a nota vem depois do BV); (3c) a nota fiscal sobre a soma
   (`÷ 0,84`, como no EducaManto, `pricing_ops.py:364-374`). **Muda o preço de hoje** onde o BV
   em % divide o orçamento com outro acréscimo: hoje todo % incide sobre o mesmo `t` de antes dos
   acréscimos (`quote_ops.py:357-358`) e o BV não vê o "Outro" da linha ao lado — 9 dos 35
   orçamentos com BV do espelho (seção 3). O `valores_brl` da linha do BV, que a 3a lê, sai desta
   conta (o BV cheio já sobre tudo).
4. **Duração extra** (Q7, 13/10) — a régua de hoje (`:370-372`, `total de 4h ÷ 4 × horas`, com
   acréscimos e nota dentro) passa a valer **só para a base**: `base_extra = base de 4h ÷ 4 ×
   horas` (cachês, markup, adicionais, brinde, transporte — a linha reta que o dono manteve em
   14/08 e não mudou agora). Sobre ela, o passo 3 inteiro, como em qualquer coluna: o acréscimo
   em R$ entra **uma vez** (a urgência de R$ 300 não vira R$ 600 em 8h), o acréscimo em % sobre a
   base da extra, o BV sobre tudo isso, a nota no fim. O acréscimo em % e o BV em % já
   escalavam na mesma proporção da base, então só o acréscimo em R$ (e o BV sobre ele) muda de
   valor — 8 dos 107 orçamentos de duração extra do espelho. _(Q9 = B)_ O BV em reais também
   entra **uma vez** na extra (R$ 100 em 6h continua R$ 100, não R$ 150); nenhum dos 107 tem BV
   em reais. O transporte fora de SP continua na
   régua (o dono não escolheu a opção C da Q7; premissa 41). Com dias adicionais, a coluna extra é
   montada como as outras (passos 2 e 3), nunca "total ÷ 4 × horas" sobre um total que já tem dias
   de duração fixa dentro.
5. **Personalizado** — continua valendo o valor digitado (`:374-399`); com dias adicionais, o
   valor digitado é o do pedido inteiro.
6. **Desconto** — `bruto = total` até aqui; `total = round(bruto × (1 − d/100), 2)`, em todas as
   colunas (inclusive personalizado e extra). **A base é o total do orçamento** (Q1 = A,
   respondida na segunda rodada de 06/10): apresentação, transporte, acréscimos e nota — o mesmo
   número sobre o qual o PIX à vista incide (passo 7). Nenhuma parcela fica de fora e o desconto
   é o último passo da conta, depois da nota; "10%" é 10% do número que a cliente vê.
   **Bilateral (Q8 = B, 13/10: "ou digita o valor e mostra a porcentagem, ou digita a
   porcentagem e calcula o valor").** Com `desconto_valor` e `desconto_duracao`, o servidor acha
   `d = (1 − valor ÷ bruto daquela duração) × 100`, **sem arredondar**, e a duração digitada sai
   com o valor exato que a comercial digitou (R$ 2.200,00, não R$ 2.199,99); as outras durações
   recebem o mesmo `d`, arredondadas ao centavo. Sem os dois, vale o `desconto_pct` digitado. O
   número que a calculadora devolve é o mesmo nos dois sentidos: digitou o %, a tela mostra o
   valor de cada duração; digitou o valor, mostra o % (arredondado, como a proposta, passo 9).
6a. **BV que acompanha o valor final** (3a-Q1 = B, respondida em 06/10: "se o valor total do
   orçamento mudar, o BV deve acompanhar proporcionalmente") — por coluna,
   `bv = round(BV cheio × total ÷ bruto, 2)`. Com a base da Q1 = A, na calculadora é o BV cheio
   menos os mesmos N% do desconto (a menos do centavo do arredondamento); a razão `total ÷ bruto`
   fica na fórmula porque a mesma função serve ao evento, onde a venda salva pode ser outra (PIX,
   arredondamento). Sem desconto, `bv` = BV cheio, ao centavo. A conta mora numa função só, em
   `quote_ops.py` (`bv_que_acompanha(bv_cheio, venda, bruto)`, nome provisório), que a 3a chama ao gravar o BV no evento com a venda de verdade
   (seção 9): o número que a calculadora mostra é o que o evento grava quando a venda é o total
   do orçamento. Personalizado: o BV cheio é zero (a 3a grava zeros em `valores_brl`), logo não
   há `bv_*`. Duração extra: o BV cheio é o que a coluna extra somou — pela Q7 (13/10), o % do BV
   sobre a base da extra mais os acréscimos manuais, que entram uma vez (passo 4). _(Q9 = B,
   quarta rodada)_ **O BV em reais segue a mesma conta**: o BV cheio da linha é o valor digitado
   em toda coluna, a extra inclusive (`valores_brl = [v, v, v, v]`), e `bv_Xh` o encolhe pela
   mesma razão `total ÷ bruto` — "encolhe com o desconto como o BV em %". No exemplo da premissa
   25 com o BV de R$ 100 digitado em reais (preço R$ 1.100, desconto de 10%): R$ 90,00, como o de
   10%. A função não distingue % de reais: recebe o BV cheio.
7. **PIX à vista** — `pix_pct = max(5, desconto_pct)`; `pix = round(bruto × (1 − pix_pct/100), 2)`
   (D4: não soma, vale o maior). O 5 vira **uma** constante em `quote_ops.py`; o PDF deixa de ter
   o seu `0.95` próprio e lê `pix_*` do `quote` (com o `× 0,95` de hoje como legado para
   orçamento salvo sem a chave). O BV acompanha também aqui: `bv_pix = BV cheio × pix ÷ bruto`
   (a 3a-Q1 cita o "desconto de PIX" pelo nome). _(Q3 = A, 13/10: "quando fizer o orçamento, ele
   faz o cálculo de 5% automaticamente")_ O 5% continua nascendo sozinho, como hoje, num bloco
   próprio da proposta; o campo do desconto nasce **vazio** — não em 5% —, porque o negociado vale
   em toda forma de pagamento (cartão e reserva inclusive) e o 5% é só de quem paga à vista
   ("ainda segue valendo o padrão dos 5%"). O "vale o maior" compara o % **exato** do negociado,
   não o arredondado da proposta: 4,96% negociado dá PIX de 5%. _(conferência de 13/10)_ É o que
   a opção A escolhida já pressupõe: o bloco do PIX dela tem o caso "negociado menor que 5% → o
   valor com 5% e a frase de hoje", que só existe se o negociado não nasce em 5%; e "o vendedor
   altera, dando mais desconto" é a comercial digitando no campo um % maior — o PIX acompanha
   (vale o maior), e na tela o 5% do resultado vira o N% dela. Nascer em 5% seria baixar 5% do
   cartão e da reserva em todo orçamento, coisa que a resposta não diz.
8. **Memória de cálculo** — ganha, antes do "TOTAL FINAL AO CLIENTE" e depois da nota (a base é
   o total, Q1 = A), a linha "Desconto (N%)" com
   valores negativos, no tipo `pos` que já existe (`lib/orcamento.ts:134-139`): a tela de um
   deploy atrás pinta sem saber de nada. Depois do total, quando há BV, a linha "BV a repassar a
   quem indicou (acompanha o desconto)" com `bv_*`, no tipo `subtotal` — linha que não soma,
   nunca tipo novo (o `FUNDO` de `MemoriaDeCalculo.tsx:19` só conhece os cinco de hoje). Com dias
   adicionais, as linhas de cada dia vêm prefixadas ("Dia 2 · …") e há uma linha `subtotal` por
   dia — é a conta, para a comercial (calculadora e orçamento gerado, que já mostra a memória,
   `OrcamentoResultadoPage.tsx:278`); não é rotulada como preço do dia e não vai à mensagem, ao
   PDF nem aos valores das telas (Q4 = A, premissa 38).
9. **Mensagem e PDF** — o "À Vista (PIX)" usa `pix_*` e o texto do percentual deixa de ser fixo;
   o "INVESTIMENTO" mostra o desconto **no valor total** de cada opção (Q1 = A). A quebra da
   mensagem "Valor da Apresentação" / "Logística e Transporte" (`_dur_block`, `:421-428`) deixa de
   ser `total − transporte` sobre o valor final (`:424`) — conta que jogaria o desconto inteiro na
   apresentação, que é o desenho da Q1 = B, recusada — e passa a sair do **bruto**: as duas
   linhas mostram o valor cheio e somam o "de" (Q3 = A, 13/10). **As frases (Q3 = A: "na
   proposta deve ser mostrado de quanto foi o desconto, de forma arredondada"):** com desconto,
   o "VALOR TOTAL" de cada duração vira "de R$ X por R$ Y" e ganha a linha "_(desconto de N%
   aplicado)_", com N arredondado a uma casa, para baixo, sem o ",0" ("8,3%", "10%") — a
   proposta nunca promete mais desconto do que dá (premissa 39). No "À Vista (PIX)": negociado
   menor que 5% → o valor com 5% e a frase de hoje ("desconto especial de 5% aplicado");
   negociado de 5% ou mais → "À Vista (PIX): o mesmo valor — o desconto de N% já está aplicado",
   sem os valores repetidos. Sem desconto, a proposta é a de hoje, palavra por palavra. O PDF diz
   o mesmo, nas linhas dele (`pdf.py:142-169`, `:196-203`). **Vários dias (Q4 =
   A, respondida na segunda rodada de 06/10):** com mais de um dia, "DETALHES DO EVENTO" e
   "PERSONAGENS E EXPERIÊNCIA" viram um bloco por dia — data, horário, modalidade e personagens
   daquele dia, e a duração quando o dia tem a sua ("Dia 2 — 2 horas"); o local fica uma vez (é
   do pedido). O "INVESTIMENTO" continua com **um** valor total por opção de duração — o do pedido
   inteiro, com o que é do pedido dentro —, e nenhum valor por dia, nem na mensagem nem no PDF
   (premissa 38). _(quarta rodada de 13/10)_ **O BV, em % ou em reais (Q9 = B), continua fora da
   proposta** (FR-004 da 099; hoje também): está dentro do total de cada duração e do "de/por", e
   a palavra "BV" não aparece. **O dia com o deslocamento por conta da contratante (Q5 = A):** a
   frase do pedido continua a da 262 (`quote_ops.py:464-470`, pelo `deslocamento_responsavel` do
   pedido); o bloco do dia cujo deslocamento difere do pedido ganha uma linha — "_O deslocamento
   deste dia é por conta da contratante._" (ou "… da Manto Produções.") — premissa 43.

**Validação (400 com `fields`, como o `QuoteValidationError` de hoje, `quote_ops.py:37-43`):**
`desconto_pct` fora de `0 ≤ d < 100` → campo `desconto_pct`; `desconto_valor` sem
`desconto_duracao` (ou o contrário), duração não incluída no orçamento, valor ≤ 0 ou maior que o
cheio daquela duração → campo `desconto_valor` (Q8 = B); ~~a linha de BV em reais → conforme a
**[Q9]** (pela A, campo `acrescimos[i]`, "o BV é em %");~~ _(Q9 = B: o BV em reais é aceito como
hoje — nenhuma recusa nova)_; mais de 10 dias adicionais → campo
`dias_adicionais` (limite técnico, seção 8); personagem removido da tabela num dia adicional →
`dias_adicionais[i].performers` (mesma mensagem da 254, `:184-189`).

**EducaManto** — `_totais_contratacao` (`app/educamanto/quote_ops.py:121-123`) passa a remover
`desconto_pct`, `desconto_valor`, `desconto_duracao` e `dias_adicionais` do payload antes de
chamar, no mesmo lugar em que já força
`nota_fiscal=False` e `fora_sp=False`: desconto, nota e dias são do fechamento do EducaManto, que
tem os dele. A tela do EducaManto não manda essas chaves; a remoção é cinto e suspensório.
**O que a remoção não cobre:** a contratação Manto do EducaManto manda `acrescimos` e aceita uma
duração acima de 4h, lida de `total_custom` (`app/educamanto/quote_ops.py:126-135`, `:149-155`;
`EducaMantoCalculadoraPage.tsx:177`). _(Q7, 13/10)_ A regra do dono muda **também** a
contratação Manto do EducaManto, porque a conta é a mesma função: o acréscimo em R$ entra uma
vez na duração acima de 4h, e o BV em % passa a incidir sobre os outros acréscimos (a nota já é
desligada lá, `:122`, e o EducaManto a aplica uma vez sobre a soma, `pricing_ops.py:364-374` —
nada muda nessa ponta). O editor de acréscimos é o mesmo (`AcrescimosEditor.tsx:7-10`), então a
resposta da ~~**[Q9]**~~ **Q9 = B** vale lá também: a linha do BV nasce em % e o BV em reais entra
uma vez acima de 4h. No espelho, nenhum dos 39 orçamentos EducaManto tem
contratação Manto acima de 4h (busca por texto no `snapshot`), e nenhum dos 39 snapshots traz a
palavra `acrescimos` (5 têm contratação Manto): a mudança não mexe em nenhum preço salvo de lá.
Recado à 2b, que mexe no EducaManto (seção 9).

**Transporte por dia — as chaves são do pedido.** `km_ida`, `transporte_tipo`, `carretinha`,
`num_carros` e `num_colaboradores` vêm uma vez no payload (`quote_ops.py:313-322`); quando
`num_colaboradores` vem vazio, vale a contagem do elenco (`num_going`). O dia personalizado com
outro elenco usa a contagem **do dia**; se a comercial digitou `num_colaboradores`, o número
digitado vale para todos os dias (o contrato de `dias_adicionais` não tem a chave).

### 4.2 Endpoints

| Endpoint | Muda | RBAC (quem pode · o que recebe quem não pode) |
|---|---|---|
| `POST /api/orcamento/calcular` | aceita `desconto_pct` e `dias_adicionais`; devolve as chaves novas | `_require_vendas` (`orcamento_read.py:43-46`): COMERCIAL, SUPERADMIN · **403** para os demais (FINANCEIRO inclusive). Não muda. |
| `POST /api/orcamento/salvar` | nada (persiste o que recebe) | idem · 403 |
| `GET /api/orcamento/historico` | cada linha ganha `dias?: number` e `desconto_pct?: number` (lidos do snapshot) para um selo na tabela | idem · 403 |
| `GET /api/orcamento/historico/<id>` e `/pdf`, `POST …/enviar-email` | o `quote` congelado traz as chaves novas quando existem; o PDF as lê | idem · 403; orçamento inexistente → 404 |
| `GET /api/events/new/prefill?orcamento_id=` | ganha `bruto_1h..4h`, `bruto_custom`, `desconto_pct`, `dias_adicionais: [{indice, date, start_time, duracao, personagens, has_show}]` — sem valor por dia (Q4 = A): o "Valor de venda" do 1º dia é o total do pedido inteiro; `total_custom` passa a ser lido do `quote` congelado (hoje é re-derivado, `routes.py:3176-3181`); _(Q7, 13/10)_ e ganha `extra_por_horas: {"5": {bruto, total}, …, "12": …}`, o preço de cada duração acima de 4h pela conta do passo 4 sobre a base congelada, para o "Outra (h)" (premissa 42; ausente = a régua de hoje). Nenhuma chave de BV daqui: o BV do evento é da 3a, que o grava ao salvar pela função do passo 6a, com `bruto_*` como denominador. Sem `pix_pct` nem `pix_*`: o PIX à vista no evento a comercial digita, como hoje (Q2 = C, 13/10) | `_CAN_CREATE` (`app/api/agenda.py:182-194`): COMERCIAL, SUPERADMIN · 403. Não muda. |
| `POST /api/events` | corpo igual; a tela passa a mandar `sale_value_gross = bruto` e `sale_value = total` | `_can_create_event` (`agenda_write.py:99`) · 403. Não muda. |
| `PATCH /api/events/<id>/orcamento` (273) | `aplicar_valores_do_orcamento` grava bruto e venda separados (hoje iguais, `orcamento_evento_ops.py:302-303`) | `_can_manage_sale` + a guarda de autoria da 301 (`agenda_write.py:1256`, `:1307-1317`) · 403 / 404 / 409. Não muda. |
| **`POST /api/events/<id>/dias-adicionais`** (novo) | cria o evento de **um** dia adicional do orçamento do principal, já dentro do grupo, sem valor | ver abaixo |

**Endpoint novo — `POST /api/events/<int:event_id>/dias-adicionais`**

- **Quem pode:** `_can_create_event()` — COMERCIAL e SUPERADMIN, a mesma regra de `POST
  /api/events` (quem não cria evento não cria dia). **Quem não pode recebe 403** "Sem permissão",
  checado antes de carregar o evento. Evento inexistente → **404**.
- **Corpo:** `{"dia": 1, "date": "AAAA-MM-DD", "start": "HH:MM", "end": "HH:MM", "title"?: string,
  "location"?: string, "description"?: string}` — `dia` é o índice (a partir de 1) em
  `dias_adicionais` do orçamento vinculado ao evento principal.
- **409** (com a mensagem dizendo o porquê): o evento é satélite (devolve `leader_id`); está
  cancelado, marcado "Sumiu do Google" ou é ENSAIO; não tem orçamento, ou o orçamento não tem
  aquele dia; **já existe outro evento vivo do grupo na mesma data e no mesmo horário de início**
  (devolve `event_id` — é a guarda contra o clique duplo, que não precisa de coluna nova).
  _(segunda rodada de 06/10)_ A guarda conta **o próprio principal**: cancelado só o 1º dia, a 1b
  passa a venda e o orçamento ao próximo dia que fica (1b-Q5 = B), e o principal passa a ser um
  dos dias adicionais — pedir o `dia` dele devolve 409 com `event_id` = ele mesmo. O 1º dia do
  orçamento (índice 0) nunca é criado por aqui: ele é o evento do `POST /api/events` (ou do
  vínculo da 273), e "qual dia é cada evento" é a premissa 28, que não supõe que o principal é
  o 1º.
- **400** com `fields` para data/horário inválidos (o mesmo `_validate_event_core`, com
  `satelite=True`: nada da venda é validado, `routes.py:3258-3262`). **502** se o Google recusar
  (mesma frase de `agenda_write.py:884-889`).
- **201:** o detalhe do evento novo (`serialize_event_detail`) + `leader_id` + `warnings`.
- **O que faz, em ordem:** valida → um `insert_event` no Google → `_create_event_core` com `data`
  **sem venda e sem `orcamento_history_id`**, e com `orc_caches` calculado **no servidor** por
  `_compute_performer_caches(<sub-snapshot do dia>, horas_extra)` (o núcleo já aceita a lista
  pronta quando não há orçamento vinculado, `routes.py:3715-3731`) → marca fora de SP e a
  quilometragem do dia → `group_ops.agrupar(principal, [novo], group_name=…)`
  (`group_ops.py:147-201`), que grava os dois históricos e mantém a regra do grupo num lugar só.
  Dia adicional de tipo SHOW pede ensaio como qualquer SHOW (premissa 24): o núcleo de criação
  não ganha exceção.
- _(Costura de 13/10, sexta rodada — 2b-Q1 = B.)_ **A ponta do EducaManto é da 2b, que sobe
  depois (noite 7) e reusa este endpoint.** A 2b acrescenta ao corpo `educamanto?: {pagina: int,
  sessoes: 1 | 2}` (a página é a do principal, `educamanto_quote_id`): com ela o endpoint **não**
  lê `dias_adicionais` do orçamento comum (o principal do musical não tem `orcamento_history_id`)
  e, no lugar de `orc_caches`, chama as funções da 2b (`vagas_da_pagina`,
  `gravar_pagina_na_criacao`) — a equipe e o teto do musical naquele dia —; resposta com
  `relatorio_educamanto?`; 400 para sessões incompatíveis com a página. As guardas e recusas
  daqui (satélite, cancelado, "Sumiu do Google", ENSAIO, dia vivo na mesma data e hora) valem
  iguais. Por isso o "criar o dia do grupo" daqui nasce **sem saber de qual orçamento veio** e
  aceita a lista de vagas pronta. O dia do EducaManto pede ensaio e manda o e-mail ao Ensaio como
  o dia de SHOW (a 2b liga o flag no núcleo para todo EducaManto, 2b-Q7 = B). Nada disso é tarefa
  daqui (+~3 na 2b).
- **`agrupar` tem mais argumentos do que a linha acima mostra** (`group_ops.py:147-154`):
  `actor_name`, `agora` e `sincronizar_comissao` — a API de hoje sempre injeta
  `_sync_commission_payment` (`agenda_write.py:2281-2288`), e o endpoint novo faz igual.
  `group_name` preenchido **sobrescreve** o nome que o principal já tem (`:170-171`): para a
  premissa 15 valer ("fica o que está"), o endpoint passa `None` quando o principal já tem nome.
  `validar_agrupamento` roda **antes** do `insert_event`, para não deixar órfão no Google.
- **`characters` é montado no servidor.** O corpo não traz elenco, e `_create_roles_from_input`
  só cria vaga de personagem para o que vier em `data["characters"]` (`routes.py:3433-3476`); sem
  a lista, o dia nasceria só com Coordenador, Técnico de Som e Maquiador. O endpoint monta
  `characters` a partir dos itens `role_type == "character"` do `orc_caches` do dia — a mesma
  conta que o React faz hoje com `prefill.caches` (`EventCreatePage.tsx:212-224`).
- **`_validate_event_core` exige `title`** (`routes.py:3225-3231`), e **`duracao` ausente vira 1
  hora** sem erro (`_parse_duracao`, `:3382`): o endpoint tem de passar a duração do dia (a fixa,
  ou a do principal), senão o teto de cachê do dia nasce pela coluna de 1h — o defeito que a 236
  consertou na criação comum.
- **`transport_value` do prefill** — hoje é recalculado pelas chaves do 1º dia
  (`routes.py:3138-3165`). Com dias fora de SP que cobram transporte, o campo do principal passa a
  somar os dias (o outro evento do grupo não guarda `transport_value`: o agrupamento apaga). É só
  exibição — nenhuma conta do sistema lê `event.transport_value` (`grep` em `app/`). Com a Q1 = A
  o desconto é do total: o `transport_value` continua sendo o transporte cheio. _(Q5 = A, quarta
  rodada)_ O dia com o deslocamento por conta da contratante entra nessa soma como o pedido
  "cliente" entra hoje (`routes.py:3161-3164`): só os adicionais, pela mesma
  `aplicar_deslocamento_cliente`.

_Acrescentado pela crítica de completude (02/10) — o que o endpoint novo ainda não dizia:_

- **Trava de ambiente (constituição XIV).** `service.insert_event` não tem trava nenhuma
  (`app/calendar/service.py:342-396`; a `CALENDAR_SUPPRESS_EVENT_WRITES` da 303 cobre só a
  devolução, `sumico_ops.py:707-714`; dívida 69 do `docs/05`). O endpoint novo é uma escrita nova
  no Google e **nasce travado no mesmo commit**: lê a mesma chave a cada chamada (ausente =
  travado) e, travado, responde sem chamar o Google nem gravar nada. Não cria env nova. O
  `POST /api/events` do 1º dia continua sem trava (dívida 69, fora deste item).
- **Tipo do dia.** O corpo ganha `event_type?` (ausente = o do principal). O orçamento sabe se
  cada dia tem show (`dias[i].has_show`), e um pedido pode ter show num dia e receptivo no outro:
  com o tipo do principal imposto, o dia sem show nasceria SHOW — com vaga de Técnico de Som,
  pendência de Ensaio e e-mail à equipe de Ensaio (`routes.py:3322`, `:3779-3780`). A tela sugere
  o tipo pelo `has_show` do dia; ENSAIO é recusado (400).
- **Dois cliques ao mesmo tempo.** A guarda "já existe evento vivo do grupo nesta data e horário"
  é consulta-depois-grava, e o dia nasce **avulso** antes de entrar no grupo (dois commits,
  premissa 14): duas chamadas simultâneas passam as duas, e ainda fazem dois inserts no Google.
  O advisory lock transacional que a casa já usa (`gastos_ops.py:486-493`) é solto no primeiro
  commit — não cobre. O plan escolhe: bloqueio que atravesse os dois commits (por principal, pela
  requisição inteira) ou aceitar a corrida (a tela desabilita o botão durante a chamada e a fase
  2 é sequencial; o sintoma é visível — dois eventos iguais no grupo). Ver premissa 29.
- **Repetição depois de resposta perdida.** Se o servidor criou o dia e a resposta não chegou
  (502 da troca de container, queda de rede), o "tentar de novo" recebe o 409 com `event_id`: a
  tela trata como **criado** (mostra o link do dia), não como erro.
- **Órfão no Google.** Como em `POST /api/events`, o Google é chamado antes do banco e não há
  compensação (`docs/04`, "Fluxo: criação de evento"): se `_create_event_core` estourar, sobra um
  evento na Agenda que o sync importa 5 minutos depois como evento novo, sem grupo. O endpoint
  herda o defeito; o que ele pode evitar é validar **tudo** antes do insert (dia do orçamento,
  título montado e com até 480 caracteres, `validar_agrupamento` do lado do principal).
- **Corrida com o sync.** A regra da 254 — evento do Google com menos de 5 minutos e sem linha
  local fica para o ciclo seguinte (`routes.py:2172-2190`) — vale para o dia adicional sem
  mudança, desde que a ordem "Google, depois banco" seja a de hoje.
- **A guarda só conta evento vivo do grupo**: dia excluído pode ser recriado. Dia marcado "Sumiu
  do Google" conta como vivo (a saída dele é devolver ao Google, 303). _(respostas de 06/10)_ Com
  a 1b-Q1 = C, "cancelado" passa a querer dizer, quase sempre, "a cliente desistiu deste dia"
  (às vezes com parte do dinheiro de volta). _(segunda rodada de 06/10)_ A guarda continua a
  mesma — pelo endpoint, um dia cancelado ainda poderia ser recriado —, mas nenhuma tela oferece:
  o dia cancelado sai da lista "Dias deste orçamento" (1c-Q4: o cancelado só aparece na página
  de Cancelamentos; seção 4.3, "Dia cancelado", e premissa 35).
- _(respostas de 06/10)_ **O cancelamento dos dias não passa por aqui.** Cancelar a venda inteira
  (todos os dias juntos) ou só alguns dias, sem desagrupar, é o cancelamento da 1b (1b-Q1 = C). O
  dia criado por este endpoint é um evento comum do grupo (`group_leader_id` = principal): a 1b o
  alcança sem saber que ele nasceu de um orçamento, e este item não ganha botão de cancelar nem
  regra de devolução. _(segunda rodada de 06/10)_ E ele pode **virar o principal**: cancelado só
  o 1º dia, a 1b passa a venda — com o vínculo do orçamento, os comprovantes, a comissão, o BV,
  as parcelas, a nota e o contrato — ao próximo dia que fica (1b-Q5 = B; no desenho da 1b, o
  "passar a venda para outro dia" de `group_ops`). Daí em diante é nele que a aba Comercial
  mostra o orçamento e a lista dos dias, e é nele que este endpoint é chamado; o que precisa
  saber "qual dia do orçamento é este evento" lê a premissa 28, nunca "principal = 1º dia".

**Quem vê e quem faz (Princípio XIII) — o item inteiro, por papel:**

| Papel | Calculadora, histórico, PDF | Novo evento / prefill | "Dias deste orçamento" e "Criar este dia" | O dia adicional depois de criado |
|---|---|---|---|---|
| Superadmin | tudo | tudo | vê e cria | evento comum |
| Comercial | tudo, de qualquer colega (301) | tudo | vê e cria, autor ou não do orçamento | evento comum; edita |
| Financeiro | **403** | **403** | **não vê**: `venda.orcamento` vai `null` para ele (`agenda_read.py:940`); o endpoint novo responde **403** — embora ele possa agrupar à mão (`pode_agrupar`) | vê na aba Comercial do principal como mais um evento do grupo |
| Casting, Figurino, Ensaio | 403 | 403 | não recebem o bloco `venda` | escalam e produzem cada dia como evento próprio; não veem valor; no dia cancelado, escalar, convidar e pedir figurino novo são recusados com o motivo (1c-Q5 = B, regra da 1c) |
| Marketing, Artista 3D | 403 | 403 | — | — |
| Revendedor EducaManto | 403 na calculadora comum; na do EducaManto, `desconto_pct` e `dias_adicionais` mandados na contratação Manto são descartados (seção 4.1) | 403 | — | — |
| Talento (portal) | — | — | — | cada dia é um convite e um evento, com o cachê do dia; nada de grupo nem de valor de venda; o dia cancelado some do portal, como todo cancelado (`app/talent_portal/portal_ops.py:353-355`) |
| Público | — | — | — | — |

O botão "Criar este dia" aparece para quem recebe `venda.orcamento.dias` no payload — o mesmo
conjunto que passa em `_can_create_event()` (Comercial e Superadmin); a tela não decide papel.

### 4.3 Frontend interno

- **Calculadora (`OrcamentoCalculadoraPage.tsx`)** — (a) bloco "Desconto" no card "Ajustes
  Finos", **bilateral** (Q8 = B, 13/10): o campo "%" e, ao lado, "ou fechar [duração] por R$" —
  um seletor com as durações marcadas (e a extra) e o valor final; quem a comercial digitar por
  último manda, e o outro é preenchido pela resposta do servidor (o % arredondado como na
  proposta, ou o valor da duração escolhida). Nasce **vazio**: o 5% do PIX não é desconto
  digitado, continua sozinho no seu bloco (Q3 = A, passo 7); (b) card novo "Dias adicionais": botão "+ Adicionar dia"; cada dia nasce "Igual ao 1º
  dia" (sem `performers` no payload) com data e horário próprios, e um "Personalizar este dia"
  que abre o mesmo `PerformersEditor` (`components/orcamento/PerformersEditor.tsx`), a duração
  (acompanha a opção escolhida / fixa em N horas) e, fora de SP, ~~"Transporte neste dia:
  sim/não"~~ _(Q5 = A, quarta rodada)_ "Deslocamento deste dia: por conta da Manto / por conta
  da contratante" — os mesmos rótulos do seletor da 262, nascendo no que o pedido tem; "por conta
  da contratante" é o "sem transporte" da D5 (sai o veículo, ficam os adicionais);
  (c) card "Resultado": valor final por duração, o cheio riscado quando há desconto, e a linha do
  PIX à vista — com dias adicionais, um valor por opção, o do pedido inteiro, sem valor por dia
  (Q4 = A); quando o orçamento tem BV, a linha "BV a repassar" por duração (`bv_*`) e o do PIX
  à vista (`bv_pix_*`), com a frase "acompanha o desconto" quando há desconto — é ali que o BV é
  "calculado e definido na calculadora" (3a-Q1); (d) a ajuda da "Duração extra" (`:570`) passa
  a dizer a conta de verdade, a da Q7 (13/10): "preço = (apresentação e transporte de 4h ÷ 4 ×
  horas) + acréscimos, uma vez + BV sobre tudo isso, e a nota no fim"; e o editor de acréscimos
  ganha a frase "o acréscimo em R$ entra uma vez, em qualquer duração; o BV é calculado sobre o
  valor com os acréscimos" ~~(e a linha do BV conforme a **[Q9]**)~~ _(Q9 = B, quarta rodada)_ e
  "o BV em reais também entra uma vez e acompanha o desconto"; a linha nova cujo tipo é BV — e a
  linha que troca de tipo para BV — nasce com o "%" marcado ("para evitar o engano"), e a
  comercial desmarca para digitar em reais; a linha que já existe (ou que o "Recalcular" reabre)
  fica como foi gravada (`AcrescimosEditor.tsx:33-35`, `:70`, onde hoje toda linha nasce
  desmarcada); (e) o "Recalcular" (`:183-209`)
  restaura `desconto_pct` e `dias_adicionais` — e, quando a comercial digitou o valor final,
  `desconto_valor` e `desconto_duracao`, para o campo reabrir como ela digitou. O alerta "Já na agenda neste dia" (`:84-108`) é
  reusado por dia adicional; ele já ignora evento cancelado (`personagens_no_dia`,
  `quote_ops.py:654-656`), como a 1c-Q4 pede.
- **Orçamento gerado (`OrcamentoResultadoPage.tsx`)** — lista os dias (data, horário, personagens
  e a duração própria, quando houver), mostra "de R$ X por R$ Y" e o PIX por duração — um valor
  por opção, o do pedido inteiro, nenhum por dia (Q4 = A) —, e o BV a repassar (com o desconto e
  no PIX) quando há BV — fora da mensagem, que vai à cliente; a mensagem já vem pronta do
  servidor. O card "Detalhamento do transporte" (`:231-262`) continua com o transporte cheio: o
  desconto é do total (Q1 = A) e aparece só nos valores por duração.
- **Histórico (`OrcamentoHistoricoPage.tsx`)** — selo "N dias" e "−N%" na linha.
- **Novo evento (`EventCreatePage.tsx`)** — (a) o prefill e a troca de duração gravam
  `sale_value_gross = bruto` e `sale_value = total` (`:206-207`, `:284-286`, `:301-307`): o selo
  "N% de desconto" do `ValoresBlock` (`:176-180`) aparece sozinho. _(Q7, 13/10)_ O "Outra (h)"
  com uma duração que não é a extra do orçamento deixa de fazer a régua `total de 4h ÷ 4 ×
  horas` no navegador (`EventCreatePage.tsx:295-307`), que multiplicaria de novo o acréscimo em
  R$ e o BV: a sugestão vem do servidor, pela conta do passo 4 (premissa 42). O BV que o evento grava é o
  da 3a (quadro do BV e PIX obrigatório de quem recebe, regra nova de 06/10), pela função do
  passo 6a sobre a venda que for salva — se a comercial mexer na venda antes de salvar (PIX,
  arredondamento), o BV acompanha; (b) card "Dias adicionais do orçamento": uma linha por dia
  com data, início e fim editáveis e os personagens do dia, sem valor (Q4 = A: a venda é o total
  do pedido, no 1º dia); (c) os
  dias são criados na **fase 2** que a tela já tem para os anexos (`:310-370`, com estado por item
  e "tentar de novo" no `PendingAttachmentsPanel`): depois que o 1º dia existe, uma chamada ao
  endpoint novo por dia, em sequência. Falhou o dia 3? O 1º e o 2º existem, e a linha do 3º
  oferece repetir. _(Q2 = C, 13/10: "comercial digitando")_ O PIX à vista **não** ganha botão
  nem conta automática: o evento nasce com o desconto negociado do orçamento (se houver), e o do
  PIX a comercial digita por cima do "Valor de venda", como hoje — o selo "N% de desconto" do
  `ValoresBlock` (`:176-180`) mostra o resultado, e o BV acompanha a venda salva pela gravação da
  3a.
- **Detalhe do evento → Comercial (`ComercialSection.tsx`)** — no painel do orçamento do
  principal (`:517-625`), a lista "Dias deste orçamento" com "Criar este dia" (abre um diálogo
  curto com data e horário) para o caso de o orçamento ter sido vinculado depois (273) ou de um
  dia ter falhado na criação. A lista de outros eventos do grupo que a tela já mostra é a
  conferência de quais dias existem. _(segunda rodada de 06/10)_ "Principal" é o evento que
  estiver com o orçamento: cancelado só o 1º dia, é o próximo dia que fica (1b-Q5 = B), e a lista
  passa com ele — mostrando o dia dele como "este evento", não o 1º dia do orçamento.
- **Tipos (`lib/orcamento.ts`, `lib/eventCreate.ts`)** — toda chave nova nasce **opcional** e a
  tela trata ausência como "sem desconto, um dia só" (deploy cruzado: o backend e o frontend
  sobem separados; na janela de ~1 min, tela nova com servidor velho mostra o orçamento sem
  desconto — nunca um número errado como certo). [não conferido: depende de rodar as duas
  versões lado a lado] O sentido inverso dura mais que 1 min — aba aberta com o bundle antigo: o
  Novo evento antigo grava bruto = venda = `total_Xh` (o valor **com** desconto: a venda nasce
  certa e o bruto se perde; o BV, calculado no servidor pelo bruto do orçamento, sai encolhido
  como deve — seção 9) e não cria os dias (a aba Comercial oferece depois); o "Recalcular"
  antigo descarta `desconto_pct` e `dias_adicionais` do snapshot e recalcula o preço cheio de um
  dia só (`OrcamentoCalculadoraPage.tsx:183-209` repopula campo a campo).

_Acrescentado pela crítica de completude (02/10) — estados que as telas ainda não diziam:_

- **Vazio.** Orçamento sem `dias_adicionais` (todos os 2.484 de hoje): o card "Dias adicionais do
  orçamento" do Novo evento e a lista "Dias deste orçamento" da aba Comercial **não aparecem**.
  Dia do orçamento **sem data ou sem horário** (premissa 9): a linha pede os dois; a fase 2 pula
  o dia que ficou sem eles e ele segue pendente na aba Comercial — não trava a criação do 1º dia.
- **Dia que já existe.** 20 dos 22 outros eventos de grupo vieram do Google (seção 3): a comercial
  costuma ter os dias já lançados na Agenda. A lista "Dias deste orçamento" mostra, por dia, o
  evento vivo do grupo que cai na mesma data (qualquer horário), com link; "Criar este dia"
  continua disponível, mas o caminho certo ali é agrupar o evento que já existe (055).
- **Orçamento trocado ou desvinculado** (273) depois de criados os dias: os dias ficam no grupo;
  a lista passa a ser a do orçamento novo e casa pelos mesmos critérios. Nada é apagado.
- **Principal marcado "Sumiu do Google":** a lista aparece só para leitura, sem "Criar este dia"
  (o endpoint recusaria com 409). No outro evento do grupo a lista não existe: ele não tem
  orçamento. _(segunda rodada de 06/10 — reescrito: dizia que o principal cancelado mostrava a
  lista só para leitura, com cada dia como cancelado)_ **Principal cancelado** — a venda inteira
  cancelada, todos os dias juntos (1b-Q1 = C): a lista **não aparece**. Não há o que criar, e
  ver os dias cancelados é da página de Cancelamentos (1c-Q4). **Só o 1º dia cancelado** (1b-Q5 =
  B): a venda e o orçamento passam ao próximo dia que fica, a lista vai com eles para a aba
  Comercial dele, e o antigo 1º dia some dela, como todo dia cancelado (abaixo).
- _(reescrito na segunda rodada de 06/10 — 1c-Q4)_ **Dia cancelado** (a cliente desistiu de um
  dia só, pelo cancelamento da 1b, com ou sem devolução): o dia **sai da lista** — sem linha,
  sem link para o evento cancelado e sem "Criar este dia". O servidor reconhece o dia cancelado
  pela leitura da premissa 28, justamente para não o mostrar como pendente (o que convidaria a
  criar de novo, com convite ao elenco). Se a cliente voltar atrás, o dia se lança pelo Novo
  evento e se agrupa (055), como qualquer evento (premissa 35). _(A versão de 06/10, primeira
  rodada, mostrava "cancelado em DD/MM" com link e um "Criar este dia" com confirmação — não
  vale mais.)_
- **Dois na mesma tela.** Enquanto a fase 2 roda, o botão de cada dia fica desabilitado; o 409
  com `event_id` de outra pessoa que criou o mesmo dia vira "já criado", com link.
- _(reescrito na terceira rodada de 13/10 — Q2 = C: "comercial digitando"; a versão anterior
  desenhava o botão "Aplicar PIX à vista" da opção A, que não vale mais)_ **O PIX à vista
  digitado no evento.** Nenhum botão, nenhuma conta automática e nenhuma chave nova no prefill
  ou no detalhe: a comercial (ou o Superadmin — quem edita valor de venda) digita o valor com o
  PIX por cima do "Valor de venda", como hoje, no Novo evento ou na edição. O que este item muda
  em volta disso é só o "valor antes do desconto", que passa a nascer com o cheio do orçamento:
  o selo "N% de desconto" mostra o PIX junto do negociado. O BV acompanha a venda digitada
  (3a-Q1 = B): no Novo evento, ao salvar, pela gravação da 3a; na edição de um evento que **já
  tem** o BV gravado, o BV ainda não pago acompanha na mesma proporção (B10 da 3a); o pago ou no
  banco não muda. A comissão já paga de um evento cuja venda **desce** depois — o PIX digitado
  depois de a comissão paga — não é descontada da vendedora (1b-Q12 = B, 13/10: só a venda que
  sobe gera diferença, num item próprio depois da 1b); este item não decide nada sobre ela.

### 4.4 Portal e público

Nada. O portal do artista lê o evento, e cada dia adicional é um evento comum para o elenco — o
dia cancelado some do portal como todo cancelado (`app/talent_portal/portal_ops.py:353-355`).

_(crítica de completude, 02/10)_ Sem tela pública, o Princípio X não pede viewport mobile. O que
a cliente abre no celular é a **mensagem** colada no WhatsApp e o **PDF**: a lista de dias da
mensagem e o PDF de mais de uma página entram na conferência final (seção 6, portões).

### 4.5 O que reusar (Princípio I)

- A venda com bruto e líquido no evento: `sale_value_gross` / `sale_value` (`models.py:271-273`),
  `ValoresBlock.tsx:131-180`, `ComercialSection.tsx:823-869`, `vendas_ops.py:270-276`. **Nenhum
  campo novo no evento.**
- O grupo comercial inteiro: `group_ops.agrupar` / `validar_agrupamento`, o nome do grupo (055), a
  cobrança como uma venda só (`cobranca_ops.py`), o custo do grupo (`comissoes_ops.py:615-620`).
- A criação de evento: `_validate_event_core`, `_create_event_core`, `build_gc_title`
  (`event_ops.py:385`) — um evento por chamada, um insert no Google por chamada.
- Os tetos de cachê por papel: `_compute_performer_caches` (`routes.py:2782`), alimentado com o
  sub-snapshot do dia.
- A fase 2 da criação e o `PendingAttachmentsPanel`.
- A memória de cálculo com os tipos de linha que já existem.

### 4.6 O que não fazer, e por quê

- **Migration** — não precisa: desconto e dias moram no JSON do orçamento; o evento já tem os
  dois valores; o grupo já existe. Uma coluna "dia do orçamento" no evento resolveria a
  conferência de "quais dias já viraram evento", mas a guarda por data + horário e a lista do
  grupo bastam para 4 casos em quatro meses. _(segunda rodada de 06/10)_ Vale só com a premissa
  28 na saída (a): com a 1b-Q5 = B o principal pode passar a ser outro dia do orçamento, e a
  coluna é o jeito firme de saber qual.
- **Criar os N dias numa requisição só** — seriam N inserts no Google dentro de uma transação;
  falha no terceiro deixa dois eventos órfãos na Agenda. Um por chamada, com repetição por item.
- **Afrouxar o 1:1 orçamento ↔ evento** — o outro evento do grupo continua sem
  `orcamento_history_id` (o agrupamento apaga, `group_ops.py:47-52`); o orçamento é do principal
  — e vai com ele: cancelado só o 1º dia, a 1b passa o vínculo ao próximo dia que fica, que vira
  o principal (1b-Q5 = B). Continua um evento vivo por orçamento.
- **Mexer no cálculo do EducaManto** — ele tem dias, desconto e PIX próprios; só se protege a
  chamada compartilhada.
- **Recalcular orçamento salvo** (020) — o que foi cotado sem desconto continua sem desconto.
  _(Q7, 13/10)_ Idem o preço: os 9 orçamentos com BV e outro acréscimo e os 8 de duração extra
  com acréscimo em R$ (seção 3) continuam com o valor que a cliente recebeu; só o "Recalcular"
  pela comercial — que gera um orçamento novo — sai pela regra nova.
- **Tocar o gêmeo Jinja** `create_event` (`routes.py:3939`) — não se limpa nem se estende
  (`docs/decisoes/PARADA_REMOCAO_JINJA.md`); ele lê o mesmo prefill e ignora as chaves novas.
- **Regra de comissão** — não muda: a base já é o valor de venda (com desconto) menos o BV. O
  que muda é o número do BV, que passa a encolher com o desconto (3a-Q1 = B) e é gravado pela 3a.
- **Mexer no cancelamento** — `cancel_ops.py` não é tocado aqui: cancelar a venda de vários dias
  (inteira ou só alguns dias, com devolução parcial) é da 1b (1b-Q1 = C, que respondeu a Q6). Nem
  o "passar a venda para outro dia" de quando só o 1º dia é cancelado (1b-Q5 = B), que a 1b põe
  em `group_ops`.

_Acrescentado pela crítica de completude (02/10):_

- **Gêmeos Jinja — o que fica igual e o que não fica.** (a) `create_event` (só pelo host do
  backend; `frontend/server.js` não repassa `/events`): lê o mesmo prefill e grava o mesmo número
  em bruto e venda (`event_create.html:409`, `:419`) — depois deste item esse número é o **com
  desconto**: a venda nasce certa, o bruto se perde e os dias não são criados, igual à aba com o
  bundle antigo; o BV sai certo, porque o denominador é o bruto do orçamento, não o do evento
  (seção 9). Aceito, não se estende. (b) `app/financeiro/routes.py`: nenhum gêmeo é tocado
  porque nenhuma regra financeira muda — o que muda é o dado (mais vendas com bruto ≠ venda, mais
  grupos). Os dois lados já leem `sale_value` e pulam o outro evento do grupo
  (`financeiro/routes.py:215`, `:404`, `:420`; `financeiro_read.py:374-376`); o "desconto
  concedido" só existe na API (`vendas_ops.py:270-276`). O verify cruzado confere a API.
- **Caminho de exclusão.** Sem tabela nova, não há o que acrescentar ao CASCADE, a
  `_clear_event_side_tables` (`routes.py:263`) nem à limpeza do sync (`sumico_ops.py`). O dia
  adicional é um evento comum: excluí-lo não toca o principal, e a guarda deixa recriar;
  cancelá-lo é o cancelamento de um dia da 1b, que, com devolução, diminui a venda do principal
  (1b-Q1 = C). Excluir o **principal** com dias continua recusado — "desagrupe antes"
  (`routes.py:4238`). O cancelamento deixa de ser recusado, mas pela 1b (todos os dias ou só
  alguns, sem desagrupar), não por este item. Se o plan escolher a coluna da premissa 28, ela é
  coluna do evento (vai embora com ele), fica fora de `SATELLITE_FIELDS_CLEARED` e é limpa ao
  desagrupar. _(segunda rodada de 06/10)_ Fica também fora do que a 1b leva de um evento a outro
  quando só o 1º dia é cancelado (1b-Q5 = B): é do dia, não da venda.
- **E-mail.** Nenhum envio novo. Os que já existem e passam a disparar mais: `_notify_ensaio_team`
  a cada dia de tipo SHOW (premissa 24) e o convite a quem for escalado em cada dia — os dois
  sob `_suppress_mail` / `_suppress_calendar_invites`. O `enviar-email` do orçamento manda o PDF
  novo à cliente pela trava de e-mail que já tem; o verify gera o PDF sem enviar. _(segunda rodada
  de 06/10)_ No cancelamento, o aviso é da 1b (1b-Q11 = B): os artistas escalados em cada dia
  cancelado recebem o e-mail que já existe, e a equipe de Ensaio o sino, quando havia ensaio.

## 5. Arquivos a tocar

**Backend**

- `app/orcamento/quote_ops.py` — o núcleo: extrair `_calcular_dia`; soma dos dias; acréscimos e
  nota sobre a soma; desconto sobre o total (Q1 = A); PIX "vale o maior" com a constante única; o
  BV que acompanha (`bv_*`, `bv_pix_*` e a função única do passo 6a, que a 3a importa); chaves
  novas no `quote` e no `snapshot`; mensagem — a quebra apresentação/transporte de `_dur_block`
  deixa de ser `total − transporte` sobre o valor final (`:424`, Q1 = A): sai do bruto, com as
  duas linhas cheias (Q3 = A) — e um bloco por dia, sem valor por dia (Q4 = A); as frases do
  desconto e do PIX da Q3 = A, com o % arredondado (premissa 39); o desconto bilateral (Q8 = B,
  passo 6); a ordem do dono para acréscimos e BV (Q7: o manual uma vez, o BV sobre tudo, antes
  da nota — passos 3 e 4) e a `base_4h`, com uma função para o preço de uma duração acima de 4h
  que o prefill e a 3a usam (premissa 42); memória; validação. Corrigir a docstring do topo
  (`:3`). _(quarta rodada de 13/10)_ O BV em reais no passo do BV, uma vez (Q9 = B); o
  `deslocamento_responsavel` de cada dia dentro de `_calcular_dia`, pelo trecho de hoje (Q5 = A);
  a linha do dia na mensagem quando o deslocamento difere do pedido (premissa 43).
- `app/orcamento/pdf.py` — ler `bruto_*`, `desconto_pct`, `pix_*` e `dias` do `quote`; lista de
  dias, sem valor por dia (Q4 = A); quebra de página quando os dias não cabem (hoje é uma página
  só).
- `app/educamanto/quote_ops.py` — `_totais_contratacao` remove as duas chaves novas do payload.
- _(quarta rodada de 13/10 — Q5 = A)_ `app/orcamento/transport.py` — **nada**:
  `aplicar_deslocamento_cliente` (`:37`) é reusada por dia, sem mudança. Idem o zero do motorista
  em `casting_ops.py:301-305`, que passa a ler o `deslocamento_responsavel` do sub-snapshot do dia
  (premissa 13).
- `app/calendar/routes.py` — `_build_orcamento_prefill` (chaves novas; `total_custom` do
  congelado; `extra_por_horas` da premissa 42). Só essa função: o resto do arquivo (5 mil linhas, com o gêmeo Jinja) não se toca.
  A regra "SHOW sempre pede ensaio" (`_create_event_row`, `:3322`; o sync, `:2289-2296`) fica
  como está — premissa 24.
- `app/calendar/orcamento_evento_ops.py` — `aplicar_valores_do_orcamento` (bruto ≠ venda);
  `resumo_do_orcamento` ganha `desconto_pct` e `dias` para os chips e para a lista "Dias deste
  orçamento" — sem o dia cancelado (1c-Q4) e com o dia do principal lido pela premissa 28, que
  não supõe que ele é o 1º (1b-Q5 = B); função nova `dia_do_orcamento(entry, indice)` que monta o
  sub-snapshot de um dia (herdando do 1º o que o dia não personalizou) — fonte única para a
  calculadora-evento.
- `app/api/agenda_write.py` — o endpoint novo `POST /api/events/<id>/dias-adicionais` (só RBAC,
  corpo e resposta; a regra mora em `orcamento_evento_ops.py` e `group_ops.py`).
- `app/api/orcamento_read.py` — `_entry_summary` (`:125`) ganha `dias` e `desconto_pct`. A lista
  devolve até 300 linhas (`:209`) e hoje não abre JSON nenhum: ler as duas chaves do
  `form_snapshot` são até 300 `json.loads` por listagem — medir no verify (tempo da rota antes e
  depois), e só abrir o JSON de quem tem a chave (`LIKE`) se pesar.
- `app/calendar/group_ops.py` — **só se** o agrupamento do dia recém-criado precisar de um texto
  de histórico próprio ("Dia 2 do orçamento #N"); a regra do grupo não muda.
- _(crítica de completude, 02/10 — faltavam na lista)_ `app/calendar/casting_ops.py` —
  `_parcela_veiculo_do_orcamento` (`:266`) passa a achar o dia do orçamento do **principal** quando
  o evento é o outro do grupo: é o que faz as premissas 13 e 27 valerem (dia "sem transporte" ou
  com a cliente levando o elenco não oferece pagamento de motorista). Depende da premissa 28.
  _(segunda rodada de 06/10)_ Vale também para o **próprio principal**: depois que a 1b passa a
  venda a um dia adicional (1b-Q5 = B), o evento que aponta para o orçamento pode ser o dia 2, e
  a função hoje lê o pedido como se fosse o 1º dia — o show do orçamento inteiro
  (`entry.has_show`, `:320`, `:324`) e nada de "sem transporte".
- _(idem)_ `app/calendar/orcamento_evento_ops.py` — `aplicar_fora_sp_do_orcamento` (`:105-128`)
  recebe hoje o registro do orçamento inteiro; para o dia adicional precisa aceitar o
  sub-snapshot do dia (o "marca fora de SP e a quilometragem do dia" da seção 4.2 passa por aqui).
- _(idem)_ `app/config.py` — **nada**: a trava do endpoint novo reusa `CALENDAR_SUPPRESS_EVENT_WRITES`
  (`:145-168`, `:266`); o texto da docstring ("Cobre SÓ a devolução") ganha o endpoint novo.
- _(idem)_ `migrations/versions/` — **só se** o plan escolher a coluna da premissa 28.
- _(respostas de 06/10)_ `app/calendar/cancel_ops.py` — **nada**: o cancelamento de vários dias
  (1b-Q1 = C) é construído na 1b; este item só o confere no verify (cenário 27).

**Frontend interno**

- `frontend/apps/internal/src/lib/orcamento.ts` — tipos (`CalcularOrcamentoInput`, `Quote`,
  `OrcamentoFormSnapshot`, `OrcamentoHistoricoEntry`), tudo opcional.
- `frontend/apps/internal/src/pages/OrcamentoCalculadoraPage.tsx` — bloco do desconto bilateral
  (% ou valor final de uma duração, Q8 = B), card dos
  dias, resultado com bruto/PIX e o BV a repassar, ajuda da Duração extra, "Recalcular". O
  arquivo tem 720 linhas e 21 campos de formulário em `useState` (`:123-143`): o card dos dias
  nasce como componente próprio.
- `frontend/apps/internal/src/components/orcamento/DiasAdicionaisEditor.tsx` (novo) — a lista de
  dias, reusando `PerformersEditor`.
- `frontend/apps/internal/src/pages/OrcamentoResultadoPage.tsx` — dias, bruto, PIX, BV a repassar.
- `frontend/apps/internal/src/pages/OrcamentoHistoricoPage.tsx` — selos.
- `frontend/apps/internal/src/components/MemoriaDeCalculo.tsx` — valor negativo (a linha do
  desconto) e o subtotal por dia; conferir, talvez sem mudança.
- `frontend/apps/internal/src/lib/eventCreate.ts` — `OrcamentoPrefill` com as chaves novas; hook
  `useCriarDiaAdicional`.
- `frontend/apps/internal/src/pages/EventCreatePage.tsx` — prefill bruto/venda; o "Outra (h)" lê
  `extra_por_horas` (premissa 42); card dos dias; os dias na fase 2. **Mesmo trecho que a 3a mexe** (`:200-226`, `:428-432`).
- `frontend/apps/internal/src/components/PendingAttachmentsPanel.tsx` — aceitar o item "dia
  adicional" na lista de pendências.
- `frontend/apps/internal/src/components/EventFormBlocks/ValoresBlock.tsx` — **nada** (Q2 = C,
  13/10: o PIX à vista a comercial digita; sem atalho).
- `frontend/apps/internal/src/components/orcamento/AcrescimosEditor.tsx` — a frase da Q7 ("o
  acréscimo em R$ entra uma vez; o BV é calculado sobre o valor com os acréscimos") e a linha do
  BV ~~conforme a **[Q9]** (pela A, sem a caixinha "R$": o BV é em %)~~ nascendo com o "%"
  marcado — linha nova e troca de tipo para BV —, com o BV em reais ainda possível (Q9 = B,
  quarta rodada). O mesmo editor serve ao EducaManto (`:7-10`).
- `frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx` — "Dias deste
  orçamento" e "Criar este dia", sem o dia cancelado (premissa 35, 1c-Q4), no evento que estiver
  com o orçamento (1b-Q5 = B).
- `frontend/apps/internal/src/lib/agenda.ts` (`OrcamentoResumo`, `:194`, o tipo de
  `venda.orcamento`, `:473`) — chaves novas opcionais. (`lib/eventDetail.ts` não tem esse tipo.)

**Portal / público** — nada.

**Docs**

- `docs/01` — contrato do `calcular`, do prefill e do endpoint novo; a linha do endpoint na
  tabela de gates (§4.3).
- `docs/02` — `/orcamento` (linha `:1748`), `/orcamento/:id`, `/orcamento/historico`,
  `/events/new`, aba Comercial.
- `docs/04` — invariantes: `total_Xh` é o valor final e `bruto_Xh` o cheio; o desconto incide
  sobre o total (Q1 = A), digitado em % ou pelo valor final de uma duração (Q8 = B); o acréscimo
  manual entra uma vez, em qualquer duração, e o BV em % incide sobre a base com os acréscimos,
  antes da nota (Q7); o BV em reais entra uma vez, no passo do BV, fora da base do em %, e
  encolhe com o desconto como ele (Q9 = B); o dia fora de SP "sem transporte" é o deslocamento
  por conta da contratante da 262, por dia (Q5 = A); PIX à vista = o maior entre 5% e o desconto, sobre a mesma base; o BV
  a repassar = BV cheio × valor final ÷ bruto (3a-Q1 = B), numa função só para a calculadora e o
  evento; o que é do dia e o que é do pedido; a proposta de vários dias não tem preço por dia
  (Q4 = A); dia adicional = outro evento do grupo, sem valor e sem orçamento, cancelado pelo
  caminho da 1b — e que vira o principal quando só o 1º dia é cancelado (1b-Q5 = B).
- `docs/03` — a entrada da feature; `docs/05` — as dívidas que ficarem (seção 8).
- _(crítica de completude, 02/10 — trechos que passam a mentir ou a faltar)_
  `docs/04_GUIA_DE_DOMINIOS.md:507` descreve `calculate_quote` como uma função de "470 linhas"
  que "produz as 4 faixas de duração": depois da extração de `_calcular_dia` o texto fica errado
  (e já diverge hoje: a função tem 500). `docs/04`, "Fluxo: criação de evento (Manto → Google)"
  (`:122-133`) ganha o caminho do dia adicional e o aviso do órfão no Google vale para ele.
  `docs/01_SISTEMA_E_BANCO.md:980-990` é o parágrafo do contrato do orçamento (onde a 262
  registrou `deslocamento_responsavel`): as chaves novas entram ali, com "ausente ≡ sem desconto,
  um dia". `docs/05`, dívida 69 (escritas no Google sem trava): anotar que o endpoint dos dias
  nasceu travado e o resto continua. `docs/00` não muda (sem papel novo, sem topologia nova).

**Scripts / specs**

- `specs/NNN-…/gabarito_paridade.py` — roda **antes** de mexer no núcleo: recalcula uma amostra
  de `form_snapshot` reais e grava o resultado; o verify compara depois (seção 6).
- `specs/NNN-…/verify_NNN.py`.
- Nenhum script para o dono rodar em produção: nada é retroativo.

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). O Google Agenda é **dublado** antes de qualquer
cenário, como nos `verify_239b.py` e `verify_267b.py` (`app.calendar.service.insert_event` e o
reexportado em `app.calendar.routes`): criar evento de verdade escreveria na agenda da empresa.
A criação também **lê** o Google sem trava nenhuma: `_create_event_row` chama `_lookup_sp_status`
(Geocoding) e, fora de SP, `_fetch_travel_data` (Maps) — `routes.py:3374-3377`. O verify dubla os
dois como o `verify_239b.py:60-87` (`app.maps.cidade_do_endereco` e `cal_routes._fetch_travel_data`).
Login só por `POST /api/auth/login`; requisições fora do `app_context`. Os eventos do verify têm
prefixo próprio no título e são apagados no fim; nenhuma `EventRole` com nome inventado é semeada
em evento que exista de verdade.

**Antes de mexer no núcleo — o gabarito de paridade.** `gabarito_paridade.py` recalcula os
2.484 `form_snapshot` reais do espelho com o `calculate_quote` **de hoje** e grava `quote` e
`snapshot` (ou o erro de validação, quando o personagem saiu da tabela) num JSON no scratch. O
snapshot é convertido em payload do mesmo jeito nas duas rodadas (`personalizado_ativo` →
`personalizado`, como o "Recalcular" faz). É a única prova honesta de "neutro quando ausente":
comparar com o `result_snapshot` salvo não serve, porque a tabela de preços mudou desde então.

**Leitura / conta (sem escrita)**

1. **Paridade**: depois da mudança, os mesmos `form_snapshot` dão `quote` idêntico ao gabarito —
   totais, mensagem, memória, tudo — exceto as chaves novas, que vêm neutras. Cobre os 107 de
   duração extra, os 6 personalizados e os 815 fora de SP. _(Q7, 13/10)_ A paridade passa a ter
   **exceções conhecidas e listadas**, porque o dono mudou o preço: os orçamentos com BV em % e
   outro acréscimo (9 no espelho; o BV sobe de BV% × o outro acréscimo), os de duração extra com
   acréscimo em R$ (8; a extra cai de "acréscimo × (horas ÷ 4 − 1)", mais a nota sobre isso) ~~e
   os com BV em reais (2; conforme a [Q9])~~ _(Q9 = B, quarta rodada: os 2 de BV em reais não
   são exceção — só o BV, sem duração extra, dão o mesmo preço; ficam na parte idêntica)_. Cada exceção confere a diferença **pela fórmula**,
   não só "é diferente"; todo o resto, idêntico. Mutação: deixar a régua sobre o total tem de
   quebrar as 8; tirar os outros acréscimos da base do BV tem de quebrar as 9.
2. **Desconto**: 10% num orçamento simples → `bruto_Xh` = o total de antes, `total_Xh` = bruto ×
   0,9 nas quatro colunas e na extra; a memória tem a linha "Desconto (10%)"; o `snapshot` guarda
   `desconto_pct`. _(respostas de 06/10)_ Com BV de 10%: `valores_brl` da linha do BV = o de
   antes (o cheio, sem o desconto); `bv_Xh` = BV cheio × `total_Xh` ÷ `bruto_Xh` (no exemplo da
   premissa 25, R$ 90,00); sem desconto, `bv_Xh` = BV cheio ao centavo. Prova por mutação: trocar
   `total ÷ bruto` por 1 tem de quebrar. A base do desconto com transporte, acréscimo e nota é o
   cenário 45 (Q1 = A).
3. **PIX, vale o maior (D4)**: sem desconto → `pix_pct = 5` e `pix = bruto × 0,95` (o de hoje);
   desconto de 3% → `pix_pct = 5` e `pix = bruto × 0,95` (**não** `0,97 × 0,95`); desconto de 10%
   → `pix_pct = 10` e `pix = total`. A mensagem e o PDF trazem exatamente esses valores (asserção
   ancorada no bloco "À Vista", com prova por mutação: trocar o `max` por soma tem de quebrar).
   Com BV: `bv_pix_Xh` = BV cheio × `pix_Xh` ÷ `bruto_Xh`, e a palavra "BV" não aparece na
   mensagem nem no texto do PDF. _(Q3 = A, 13/10)_ As frases: com 3% → "de R$ X por R$ Y",
   "_(desconto de 3% aplicado)_" e o PIX com "desconto especial de 5% aplicado"; com 10% → "de/por",
   "desconto de 10%" e "À Vista (PIX): o mesmo valor — o desconto de 10% já está aplicado"; com
   8,333…% (valor digitado) → "desconto de 8,3%"; com 4,96% → "desconto de 4,9%" e o PIX de 5%
   (o "vale o maior" compara o exato); sem desconto → a mensagem de hoje byte a byte. As duas
   linhas "Apresentação" e "Logística e Transporte" somam o "de". Asserções ancoradas no bloco
   de cada duração e no bloco "À Vista"; mutação: arredondar para cima tem de quebrar o 4,96%.
4. **Dias, o que é do pedido entra uma vez**: 2 dias iguais, sem acréscimo nem nota → total = 2 ×
   o de um dia. Com urgência de R$ 300 → `2 × dia + 300` (não `+ 600`). _(Q7, 13/10 — dizia
   "BV de R$ 100 fixo e urgência de R$ 300 → `+ 400`": o BV em reais é a [Q9])_ Com urgência de
   R$ 300 e BV de 10% → `2 × dia + 300 + 10% × (2 × dia + 300)` — o BV sobre a soma **com** a
   urgência. Com nota → tudo isso ÷ 0,84, uma vez. _(Q9 = B, quarta rodada)_ E o caso antigo
   volta: BV de R$ 100 em reais e urgência de R$ 300 → `2 × dia + 400`, uma vez cada.
5. **Dia com duração fixa**: dia 2 fixo em 2h → entra com o valor de 2h do dia nas quatro colunas;
   na mensagem, o bloco do dia 2 diz "2 horas" (Q4 = A).
6. **Dia personalizado**: outro elenco e horário noturno só no dia 2 → o adicional noturno entra
   só naquele dia; `dias[1].team_lines` é o elenco do dia.
7. **Transporte por dia**: fora de SP, dia 2 com ~~`transporte: false` → conforme a resposta da
   **[Q5]**~~ `deslocamento_responsavel: "cliente"` e o pedido por conta da Manto (Q5 = A, quarta
   rodada) → o transporte do dia 2 = o que `aplicar_deslocamento_cliente` devolve sobre o
   breakdown do dia (veículo zero, adicional por pessoa e de show mantidos), fora da linha
   "Logística e Transporte"; o dia 1, a conta inteira; o bloco do dia 2 na mensagem traz a linha
   da premissa 43, e a frase do pedido é a de hoje. Mutação: zerar também os adicionais tem de
   quebrar. Dia sem a chave → o do pedido (pedido "cliente" → os dois dias sem veículo, como hoje).
8. **EducaManto**: `calcular_config` com contratação Manto cujo payload traz `desconto_pct: 50` e
   `dias_adicionais` → totais iguais aos do mesmo payload sem as chaves.
9. **PDF**: `gerar_orcamento_pdf` com (a) `quote` legado sem chave nenhuma, (b) com desconto, (c)
   com 6 dias → `%PDF`, texto extraído (`pypdf`) com o PIX certo, e (c) com mais de uma página e
   sem valor por dia: só os totais por opção de duração (Q4 = A; cenário 42).
10. **Orçamento antigo**: `GET /api/orcamento/historico/<id>` de um registro de antes devolve o
    `quote` sem as chaves, e o PDF dele sai com "PIX à vista (5%" como sempre (020).

**Escrita (conferida por conexão separada — hotfix 257)**

11. `POST /api/orcamento/salvar` com desconto e dias → a coluna `total_4h` é o valor **final**;
    `result_snapshot` tem `bruto_4h`; `form_snapshot` tem `dias_adicionais`.
12. `GET /api/events/new/prefill` daquele orçamento → `bruto_*`, `total_*`, `desconto_pct` e os
    dias.
13. `POST /api/events` com `sale_value_gross = bruto` e `sale_value = total` → evento com os dois
    valores; **comissão a pagar** = `% × (venda − BV)`, com o BV que acompanha o desconto (o
    `bv_Xh` do orçamento — gravado pela 3a; sem a 3a no ar, o cenário confere só a venda); o
    Dashboard Comercial soma o desconto em `desconto_concedido`.
14. `POST /api/events/<id>/dias-adicionais` (dia 1) → 201; no banco, por outra conexão: evento
    novo com `group_leader_id` = principal, `sale_value` e `orcamento_history_id` nulos, vagas com
    o teto de cachê do dia, histórico nos dois eventos; o dublê do Google foi chamado **uma** vez.
15. **Uma venda só**: `resumo_da_venda_do_evento(principal)` → valor do principal, dois eventos
    vivos, data do grupo = o 1º dia; o dia adicional **não** aparece em "Sem valor" na Home; na
    DRE do mês a receita entra uma vez e o custo soma os cachês dos dois dias.
16. `PATCH /api/events/<id>/orcamento` com `aplicar_valores_duracao` em evento sem venda → bruto
    e venda diferentes quando o orçamento tem desconto.

**Devem falhar**

17. FINANCEIRO (e um papel sem criação de evento) em `POST /api/events/<id>/dias-adicionais` →
    **403**; por conexão separada, nenhum evento novo; o dublê do Google não foi chamado.
18. FINANCEIRO em `POST /api/orcamento/calcular` com desconto → 403 (regra de hoje, não mudou).
19. Sem sessão → 401 nos dois.
20. `desconto_pct` 100, −5 e `"abc"` → 400 com `fields.desconto_pct`; 11 dias adicionais → 400.
21. Repetir o mesmo dia (mesma data e início) → **409** com `event_id`; nada criado.
22. Dia adicional pedido a um satélite → 409 com `leader_id`; a um evento cancelado → 409; a um
    evento sem orçamento → 409; `dia` que o orçamento não tem → 409.
23. Google falha (o dublê levanta) → 502 e nada no banco.

**Regressão (o que não pode quebrar)**

24. Orçamento sem desconto e sem dias → o evento nasce com bruto = venda, como hoje.
25. O 1:1 da 273: segundo evento principal para o mesmo orçamento → 409.
26. A trava do sync (303): `sumico_ops.preso_ao_evento(dia adicional).vazio` é falso — o dia sem
    valor não é apagado se sumir do Google.
27. _(reescrito pelas respostas de 06/10 — 1b-Q1 = C — e de novo na segunda rodada — 1b-Q5 = B,
    1c-Q4 = A e 1c-Q5 = B; roda com a 1b em produção no código)_
    **Os dias criados aqui obedecem ao cancelamento da 1b.** Principal + 2 dias criados pelo
    endpoint novo: (a) "Cancelar todos os dias" no principal, pelo caminho da 1b, cancela os
    três, sem desagrupar (nenhum "Desagrupe…"), e o `venda.orcamento` do principal cancelado não
    traz mais a lista dos dias (premissa 35); (b) num grupo novo, cancelar só o dia 2 com
    devolução parcial → o dia 2 cancelado, o principal e o dia 3 vivos, a venda do principal
    diminui como a 1b define; `venda.orcamento.dias` **não** traz o dia 2, nem como pendente
    (1c-Q4, premissa 35); com a 1c no ar (ela sobe antes da noite dos dias nas três variantes do
    `ENCAVALAMENTO.md`), escalar no dia 2 cancelado é recusado com o motivo (1c-Q5 = B — a regra
    é da 1c; o cenário só confere que o dia criado aqui não fica de fora); (c) o "desconto
    concedido" do Dashboard Comercial não cresce com a devolução, e o selo "N% de desconto" do
    principal é o mesmo antes e depois (premissa 36) — também no corte só do 1º dia (cenário
    46). O verify **chama** a função de cancelar da 1b; não a reimplementa.
28. Nenhum e-mail sai: caixa de saída vazia depois de criar SHOW de 3 dias (`_notify_ensaio_team`
    e convites travados em desenvolvimento).

**Acrescentados pela crítica de completude (02/10)** — classes de cenário que a lista não cobria:

29. **Trava de ambiente (XIV)**: com `CALENDAR_SUPPRESS_EVENT_WRITES` ligada (o padrão do
    `manto_local`), `POST …/dias-adicionais` recusa, o dublê do Google **não** é chamado e nada é
    gravado; os cenários 14 e 21–23 rodam com a chave desligada no processo e o dublê no lugar
    (a chave é lida a cada chamada, `sumico_ops.py:707-714`).
30. **Papel × payload (deve falhar)**: FINANCEIRO em `GET /api/events/<principal>` recebe
    `venda.orcamento: null` — sem `dias` nem `desconto_pct`; CASTING não recebe o bloco `venda`;
    FINANCEIRO em `GET /api/events/new/prefill` e em `GET /api/orcamento/historico` → 403.
31. **Comercial que não é o autor do orçamento** cria o dia → 201 (a guarda de autoria da 301 é
    só dos três verbos do vínculo) — a decisão do desenho vira asserção.
32. **Tipo do dia**: principal SHOW, dia sem show criado como receptivo → sem vaga de Técnico de
    Som, `needs_rehearsal` falso, nenhuma chamada a `_notify_ensaio_team`; `event_type` ENSAIO →
    400.
33. **Motorista do dia** (premissas 13 e 27): dia adicional fora de SP "sem transporte" → o teto
    do carrinho daquele evento é zero; dia com transporte → a parcela do veículo vem do orçamento
    do principal, não do segundo degrau (km × 2 × tarifa de carro). O mesmo para o principal que
    é um dia adicional depois do corte do 1º dia: cenário 46.
34. _(reescrito na segunda rodada de 06/10 — 1c-Q4)_ **Dia excluído libera a guarda; dia
    cancelado sai da lista**: (a) excluir o dia criado e repetir a chamada → 201 (a guarda só
    conta evento vivo); (b) cancelar o dia criado pelo cancelamento de um dia da 1b (sem
    devolução) → `venda.orcamento.dias` do principal não traz o dia, nem como pendente, e a venda
    do principal é a que a 1b deixou.
35. **Dia anterior ao 1º dia, e pedido que cruza o mês**: dia adicional em data menor que a do
    principal → criado; `resumo_da_venda_do_evento` dá a data do grupo = a menor
    (`cobranca_ops.py:403-430`); na DRE a receita e os cachês de todos os dias caem no mês do
    **principal** (`financeiro_read.py:369-377`). O verify fixa o comportamento; a premissa 31 o
    explica.
36. **Dia no passado** → 201, sem erro de data (`_validate_event_core` não recusa passado) e sem
    convite.
37. **A rodada do Google sobre o dia criado**: `sync_events` com o item dublado do dia → as vagas
    ficam (evento `source == "platform"`), o grupo fica, o valor continua vazio; com o endereço
    trocado, fora de SP e quilometragem seguem o que a premissa 28 decidir.
38. **Excluir o principal com dias** → recusado ("desagrupe antes", `routes.py:4238`).
39. **A cliente não é copiada** (premissa 30): o dia nasce sem `EventClient`;
    `client_metrics()["recurring_clients"]` é o mesmo antes e depois de criar dois dias.
40. **Dia que falhou no meio**: `agrupar` dublado para levantar depois do `_create_event_core` →
    a resposta diz que o dia ficou avulso; por outra conexão, o evento existe, sem grupo e sem
    valor (e é ele que aparece em "Sem valor" na Home, `cobranca_ops.py:403-430`).
41. **Custo por tecla**: `POST /api/orcamento/calcular` com 10 dias adicionais → o número de
    consultas ao banco não cresce com o número de dias (regras e tabela carregadas uma vez), e os
    dois tempos (1 dia, 11 dias) ficam registrados na saída do verify.
42. **Proposta de vários dias que cabe no WhatsApp**: a mensagem de 11 dias sai inteira, com um
    bloco por dia, e o título de cada dia montado tem até 480 caracteres. _(segunda rodada de
    06/10 — Q4 = A)_ Nenhum valor por dia: o texto da mensagem e o do PDF têm um "VALOR TOTAL" por
    opção de duração e nenhum "R$" dentro dos blocos dos dias (asserção ancorada no bloco
    "DETALHES DO EVENTO"; mutação: imprimir o subtotal do dia no bloco tem de quebrar); a memória
    de cálculo continua com o subtotal de cada dia (premissa 38).

**Acrescentados pelas respostas de 06/10/2026**

43. **O BV que acompanha é uma conta só** (3a-Q1 = B): para o mesmo orçamento com BV de 10%, nota,
    desconto de 10% e 2 dias, a função do passo 6a devolve, com a venda = `total_2h`, o `bv_2h` da
    calculadora **ao centavo**, e com a venda = `pix_2h`, o `bv_pix_2h`. O denominador é
    `bruto_2h`; com um orçamento antigo (sem `bruto_*`), é `total_2h` e o BV sai igual ao cheio.
    Mutação: usar `total_2h` como denominador num orçamento com desconto tem de quebrar (é o erro
    que conta o desconto zero vezes — seção 9). E um evento criado como o bundle antigo cria
    (`sale_value_gross` = `sale_value` = `total_2h`) recebe o mesmo BV encolhido.
44. **SHOW de vários dias cancelado** (premissa 24 × 1c-Q3 = C, que é da 1b): principal SHOW e um
    dia SHOW criado aqui, cada um com o seu ensaio ligado (Google dublado, como no resto) →
    cancelar a venda inteira pelo caminho da 1b cancela os dois ensaios, com o aviso da 1b — o
    e-mail que já existe aos artistas escalados e o sino à equipe de Ensaio (1b-Q11 = B; e-mail
    travado em desenvolvimento: confere a tentativa, não a entrega); num grupo novo,
    cancelar **só** o dia SHOW criado aqui cancela o ensaio dele e deixa o do principal vivo (o
    dono disse "todos os dias ou apenas alguns", e "o ensaio também é cancelado"). O cenário só
    confere que o dia criado aqui não fica de fora; a regra é da 1b. _(Sétima rodada: vale como
    está com a 2b-Q19 = B, recomendada, e enquanto nenhum ensaio for ligado a outro dia; o caso do
    ensaio ligado a dois dias, e o da 2b-Q19 = A, são cenários da 2b, 39 e 40.)_ _(Costura da
    oitava rodada: a 2b-Q19 saiu com regra nova. Este cenário vale **até a noite 7**, que é quando
    ele roda — cada ensaio é do dia em que foi marcado. Depois da 2b, com os dois ensaios do
    cenário (um no principal, um no dia criado aqui) o grupo tem vários: o resultado do "cancelar só
    o dia SHOW" depende do "Vale para" de cada um (2b-Q21 = C, nona rodada: o primeiro do grupo
    vale para todos; o segundo, pelo que a equipe escolher ao marcá-lo); esse caso, e o do ensaio único que
    continua para os dias que ficam, são os cenários 40, 44 e 45 da 2b, que rodam esta regressão de
    novo.)_

**Acrescentados pela segunda rodada de 06/10/2026**

45. **Desconto sobre o total, na conta e na mensagem** (Q1 = A): orçamento fora de SP com
    transporte da Manto, um acréscimo em R$ e nota, desconto de 10% → `total_Xh` = `bruto_Xh` ×
    0,9 com o transporte, o acréscimo e a nota dentro, e `pix_Xh` sai da mesma base (`bruto_Xh`).
    Mutação: aplicar o desconto antes do transporte, ou antes da nota, tem de quebrar. Na
    mensagem, em cada duração, "Valor da Apresentação" + "Logística e Transporte" somam o
    **cheio** — o "de" (Q3 = A, 13/10) — e a apresentação nunca absorve o
    desconto inteiro com o transporte cheio (asserção ancorada no bloco da duração; mutação:
    voltar a `total − transporte` sobre o valor final, `quote_ops.py:424`, tem de quebrar).
46. **O principal que muda** (1b-Q5 = B; roda com a 1b em produção no código): grupo novo de
    principal + dia 2 + dia 3 criados pelo endpoint, fora de SP, com desconto no orçamento e o dia
    2 orçado "sem transporte". Cancelar só o 1º dia pelo caminho da 1b → o dia 2 vira o
    principal, com a venda, o bruto e o vínculo do orçamento (a prova "soma antes = soma depois" é da 1b; aqui se confere
    que os dias criados aqui são alcançados). Então: `GET /api/events/<dia 2>` traz
    `venda.orcamento.dias` com o dia 2 como o próprio evento, o dia 3 como criado e **sem** o
    antigo 1º dia (nem como pendente); `POST /api/events/<dia 2>/dias-adicionais` com o `dia` do
    próprio dia 2 → 409 com `event_id` = dia 2, e com o do dia 3 → 409 com `event_id` = dia 3; o
    teto do carrinho do dia 2 é zero (o motorista lê o dia do principal, não o 1º — premissas 13,
    27 e 28); o dia 2 continua sabendo que é o dia 2 do orçamento, e o antigo 1º dia não ganha
    marca de dia nenhum; o selo "N% de desconto" do dia 2 é o que o antigo 1º dia tinha e o
    "desconto concedido" do Dashboard não cresce (premissa 36). O verify **chama** a função da
    1b; não a reimplementa.

**Acrescentados pela terceira rodada de 13/10/2026**

47. **Desconto bilateral** (Q8 = B): orçamento com bruto de 2h = R$ 2.400 e `desconto_valor` =
    2.200 em "2h" → `total_2h` = 2.200,00 exato, `desconto_pct` = 8,333… (sem arredondar),
    `desconto_pct_texto` = "8,3", e as outras durações = bruto × (1 − 8,333…%) ao centavo; o
    `snapshot` guarda `desconto_valor` e `desconto_duracao`. O mesmo orçamento com
    `desconto_pct` = 10 → os valores. Mutação: aplicar o % arredondado na duração digitada tem de
    quebrar (R$ 2.208,00 ≠ R$ 2.200,00). Inválidos (valor sem duração, duração não marcada, valor
    ≤ 0 ou acima do cheio) → 400 com `fields.desconto_valor`.
48. **Acréscimo uma vez e BV sobre tudo** (Q7): (a) 4h de base R$ 4.000 com urgência de R$ 300 e
    duração extra de 8h → base da extra R$ 8.000, mais R$ 300 uma vez = R$ 8.300 (hoje R$ 8.600);
    com nota, ÷ 0,84 sobre os R$ 8.300; (b) base R$ 2.000, "Outro" de R$ 200 e BV de 10% → BV =
    R$ 220 (não R$ 200), preço R$ 2.420, e o `valores_brl` da linha do BV = 220; com nota, o BV
    continua R$ 220 (antes da nota, D2); (c) o mesmo na extra de 6h: BV = 10% × (R$ 3.000 + R$ 200);
    (d) a contratação Manto do EducaManto (`calcular_config`) com acréscimo em R$ e 6h → a mesma
    conta. Mutação: multiplicar o fixo pelas horas, ou calcular o BV sem o "Outro", tem de quebrar.
49. **O "Outra (h)" do Novo evento** (premissa 42): `GET /api/events/new/prefill` de um orçamento
    novo com urgência de R$ 300 → `extra_por_horas["7"]` = a conta do passo 4 para 7h (o fixo uma
    vez), igual ao `total_custom` de um orçamento calculado com 7h; de um orçamento salvo antes
    (sem `base_4h`) → chave ausente, e a tela usa a régua de hoje.
50. **BV em reais** — ~~conforme a [Q9]. Pela A: payload com BV sem `is_percent` → 400 com
    `fields["acrescimos[i]"]`; o "Recalcular" de um dos 2 orçamentos antigos com BV em reais
    traz a linha como % com o mesmo número e o aviso; `GET /api/orcamento/historico/<id>` e o PDF
    deles continuam como foram cotados (020).~~ _(Q9 = B, quarta rodada de 13/10)_ (a) base R$
    2.000, "Outro" de R$ 200 e BV de R$ 150 em reais → preço R$ 2.350, `valores_brl` do BV = 150
    nas quatro colunas; (b) o mesmo na extra de 6h → o BV continua R$ 150 (não R$ 225), e
    `extra_por_horas["7"]` também o traz uma vez; (c) desconto de 10% → `bv_Xh` = R$ 135,00 e
    `bv_pix_Xh` pela mesma razão; (d) BV de R$ 150 em reais **e** BV de 10% no mesmo orçamento →
    o de 10% = 10% × (base + "Outro"), sem o BV em reais (premissa 41b); (e) com nota, tudo
    isso ÷ 0,84, o BV em reais dentro; (f) os 2 orçamentos antigos (1277 e 1784) recalculados →
    preço igual ao do gabarito, e o "Recalcular" reabre a linha em reais. Mutação: multiplicar o
    BV em reais pelas horas tem de quebrar (b); pô-lo na base do BV em % tem de quebrar (d). O
    "%" marcado na linha nova é de tela (portão de tela aberta).

**Limpeza (constituição VIII).** No `finally`, com `rollback()` antes: os eventos do verify saem
pelo caminho de exclusão de verdade (`_clear_event_side_tables` + as vagas + o registro de
comissão que `_sync_commission_payment` criou), os orçamentos de teste saem do
`orcamento_history`, e o usuário descartável perde os papéis antes de ser apagado. O gabarito de
paridade só lê.

**Verify cruzado da onda 3 (com a 3a)** — um cenário único: orçamento com BV de 10%, nota,
desconto e 2 dias → evento (com o PIX de quem recebe o BV preenchido, que a 3a passa a exigir) →
conferir, de ponta a ponta, o BV em R$ do evento (D2 com a 3a-Q1 = B: o `bv_Xh` do orçamento, já
encolhido pelo desconto), a comissão a pagar, a linha do BV na Planilha e a DRE (BV no CPV).
Repetir com a venda salva pelo valor do PIX à vista — digitado pela comercial no "Valor de
venda", sem botão (Q2 = C) —: o BV do evento é o `bv_pix_Xh`. _(Q7, 13/10)_ O orçamento do
cenário ganha um "Outro" em R$: o BV cheio é o % sobre a base **com** ele. _(Q9 = B, quarta
rodada)_ Repetir com o BV digitado em reais: o evento grava o `bv_Xh` dele (o valor × total ÷
bruto), pela mesma função da 3a, e uma venda mudada depois na aba Comercial o faz acompanhar
(B10 da 3a ~~— que a 3a-Q7 = B estende ao BV em reais lançado à mão~~; _(conferência da quarta
rodada)_ o BV em reais lançado à mão no evento é a 3a-Q8 ~~, aberta~~ — _sexta rodada_: A, acompanha —, e não entra neste cenário).

**Portões além do verify** — `cd frontend && npm run typecheck`; `ruff check` nos arquivos
tocados; **tela aberta** (skill `manto-conferir-tela`): calculadora com desconto — digitado em %
e digitado pelo valor final, ida e volta (Q8 = B) —, com acréscimo em R$ e duração extra (Q7), com 2 dias (um
personalizado) e com os dois juntos, e com BV e desconto (a linha "BV a repassar"), _(quarta
rodada)_ a linha de BV nova nascendo com o "%" marcado e o BV em reais desmarcado à mão (Q9 = B),
um dia fora de SP com "Deslocamento deste dia: por conta da contratante" (Q5 = A), nos temas
claro e escuro; orçamento gerado; Novo evento com a fase 2 criando os dias e com uma falha
simulada no meio; aba Comercial com "Criar este dia", com um dia cancelado (fora da lista, 1c-Q4)
e com o principal trocado pela 1b (a lista no dia que herdou a venda, 1b-Q5 = B); o **PDF aberto
de verdade** com 1 e com 4 dias (um total por opção, nenhum valor por dia). Não há superfície
pública. E-mail real travado.

_(crítica de completude, 02/10)_ **A tela "Novo evento com a fase 2 criando os dias" não pode ser
clicada de verdade contra o `manto_local`**: o 1º dia vai por `POST /api/events`, que escreve na
agenda da empresa sem trava (dívida 69 do `docs/05`) — e a produção importaria o evento 5 minutos
depois. Esse portão se cumpre com as respostas simuladas (a entrada Vite temporária da skill
`manto-conferir-tela`, com o cache pré-carregado e as duas chamadas de criação interceptadas:
sucesso, falha no dia 2, 409 "já criado"); o caminho real fica para o teste com o dono, em
produção, num pedido de verdade. A aba Comercial com "Criar este dia" se abre de verdade — com a
trava ligada ela mostra a recusa, que é uma das telas a conferir. Acrescentar aos portões: a
mensagem de vários dias **colada no WhatsApp** e o PDF de 4 dias aberto **no celular**.

## 7. Dúvidas de implementação (para o dono responder)

Sete perguntas, da que mais muda a entrega para a que menos muda. As três primeiras são do
desconto, que toca uma em cada três vendas; da Q4 à Q6, dos dias adicionais; a Q7, da "Duração
extra". Duas dúvidas da primeira versão saíram daqui. **Se o BV de quem indicou encolhe junto com
o desconto** é a pergunta **3a-Q1** (item 3a, o do BV): a resposta dada lá vale também para o
desconto que nasce na calculadora, e você responde uma vez só (premissa 25) — _respondida em
06/10: B, encolhe na mesma proporção_. **O ensaio dos dias
adicionais de um SHOW** virou a premissa 24: cada dia pede ensaio, como qualquer SHOW — nunca
houve SHOW de vários dias.

_(crítica de completude, 02/10)_ Com a **Q8**, são **oito**. Ela é do desconto e, pela ordem de
peso, viria logo depois da Q1; ficou no fim para não renumerar as outras (os planos 3a e 2b, o
`DUVIDAS.md` e o `ENCAVALAMENTO.md` citam os números). Cabe no clarify: muda só a tela da
calculadora e o jeito de escrever o percentual na proposta, e soma cerca de 4 tarefas à história
P1 se a resposta for B.

_(respostas de 06/10/2026)_ A **Q6** está respondida (C, pela 1b-Q1 — o cancelamento de vários
dias é construído na 1b). Faltam **sete**: Q1 a Q5, Q7 e Q8, e nenhuma pergunta nova nasceu das
respostas. A Q1, a Q2 e a Q4 ganharam uma frase no "Por que importa" sobre o que as respostas de
06/10 mudam nelas (o BV que acompanha, na Q1 e na Q2; o cancelamento de um dia só, na Q4); as
opções e as recomendações não mudaram. _(conferência de 06/10)_ A Q7 também ganhou uma frase (o
BV em R$ da duração extra vai igual ao preço e ao repasse), e a Q2 diz o que acontece com o BV
quando o PIX é aplicado na edição (acompanha — B10 da 3a; a 3a-Q6 que perguntava isso saiu).

_(segunda rodada de 06/10/2026)_ A **Q1** (A: o desconto vale sobre o total do orçamento, a base
do PIX) e a **Q4** (A: a proposta de vários dias mostra um total por opção de duração, sem preço
por dia) estão respondidas. Faltam **cinco**: Q2, Q3, Q5, Q7 e Q8. A **Q3** foi reescrita: com o
desconto sobre o total, ela passa a dizer também o que acontece nas duas linhas que a mensagem
separa quando há transporte ("Valor da Apresentação" e "Logística e Transporte", 577 dos 1.773
orçamentos com a proposta guardada). Nenhuma pergunta nova: o que as respostas de fora abriram
aqui (o principal que muda, pela 1b-Q5; o dia cancelado fora da lista, pela 1c-Q4) é desenho e
premissa (28, 35 e 38), e o que mexe em dinheiro da venda que passa de dia — o mês da receita na
DRE — é da 1b (seção 9). _(conferência da segunda rodada)_ A 1b abriu, das mesmas respostas,
perguntas que encostam aqui e ficam lá: o mês da venda que passa de dia, na DRE e no BV da
Planilha (**1b-Q13**), e a comissão já paga quando a venda muda (**1b-Q12**, da 1b-Q7). A Q2
ganhou uma frase no "Por que importa" sobre a última; opções e recomendação iguais. _(costura de
06/10)_ A terceira que estava aqui, a 1b-Q14 (o ensaio do 1º dia cortado), saiu na conferência da
1b: as respostas já a decidem — o antigo 1º dia "é cancelado como um dia qualquer" (1b-Q5) e o
ensaio do show cancelado cai junto (1c-Q3).

_(terceira rodada de 13/10/2026)_ Estão respondidas a **Q2** (C: o PIX à vista no evento a
comercial digita), a **Q3** (A: "de/por" e o desconto arredondado na proposta; o 5% do PIX
continua sozinho), a **Q7** (nenhuma das três: o acréscimo manual entra uma vez, por cima do
valor, e o BV é calculado sobre tudo isso) e a **Q8** (B: bilateral). Falta a **Q5**. Nasceu uma,
a **Q9**: a Q7 diz que o BV "é calculado" sobre o valor, e a calculadora de hoje aceita BV
digitado em reais (2 orçamentos do espelho) — o que acontece com ele é decisão sua. Das perguntas
da 1b que este plano citava, a 1b-Q12 foi respondida (B: só a venda que sobe depois da comissão
paga gera diferença) e a 1b-Q13 em parte (a comissão segue a data da venda); o mês da receita na
DRE quando a venda passa adiante virou a **1b-Q15**, aberta.

_(quarta rodada de 13/10/2026)_ Respondidas a **Q5** (A: sai só o veículo; o dono lembrou que o
caso é raro e, na prática, é o deslocamento pago pela cliente — o desenho reaproveita a 262 por
dia) e a **Q9** (B: o BV em reais continua, reformulado). **Nenhuma pergunta aberta**, e nenhuma
nova. De fora: a **1b-Q15** saiu A ("DRE do mês novo": a receita vai ao mês do novo 1º dia — da
1b; aqui, a premissa 31 e a seção 9) e a **3a-Q7** saiu B (o BV à mão no evento aceita reais e
%, a mesma regra da Q9 na outra tela).

_(costura da sétima rodada de 13/10/2026)_ Continua **nenhuma aberta aqui**. Encosta uma de fora,
que fica **na 2b** (dona da leitura do grupo e do ensaio compartilhado): a **2b-Q19** — no SHOW de
vários dias que esta entrega cria, o ensaio de um dia vale sozinho para todos os dias do grupo,
como o dono decidiu para o musical (2b-Q16 = A)? Recomendada B (não; a equipe de Ensaio liga o
ensaio aos dias em que ele serve). Ela não muda esta entrega (noite 6): muda o que a 2b (noite 7)
faz com o grupo de SHOW — premissa 24.

_(costura da oitava rodada de 13/10/2026)_ A **2b-Q19** foi respondida com regra nova ("se tem
apenas um ensaio para os 5 dias, significa que é apenas 1; se vários forem marcados e associados,
são diferentes ensaios"); a 2b a leu para o SHOW de vários dias e para o musical. Encosta agora a
**2b-Q21**, ~~aberta **na 2b**~~ — marcar um ensaio num dia do grupo já o associa àquele dia? —,
que também não muda esta entrega (premissa 24). _(Nona rodada, 14/10: a 2b-Q21 foi respondida
**C** na 2b — o primeiro ensaio do grupo vale para todos os dias sem pergunta; ao marcar outro, a
tela pergunta "Vale para: todos os dias do grupo / só estes dias" e não salva sem a escolha.)_
**Nenhuma pergunta aberta aqui.**

### Q1 — O desconto em % incide sobre o total do orçamento (com transporte, acréscimos e nota) ou só sobre o valor da apresentação?

**Por que importa:** muda o valor que a cliente paga. Num show de R$ 2.000 de apresentação com
R$ 400 de transporte (total R$ 2.400), 10% de desconto dá R$ 2.160 pela opção A e R$ 2.200 pela B.
E muda o BV de quem indicou, que acompanha o total na mesma proporção (sua resposta da 3a-Q1, de
06/10): pela A ele cai os mesmos 10%; pela B, cai 8,3% (a razão entre R$ 2.200 e R$ 2.400).

**Recomendado:** Opção A — a sua decisão do PIX compara o desconto negociado com o do PIX à
vista ("vale o maior"), e o PIX de hoje já é 5% sobre o total, transporte inclusive: só dá para
comparar os dois se a base for a mesma. É também a conta que a equipe já faz no evento: em 72
dos 74 eventos de orçamento com desconto, o "valor antes do desconto" é o total do orçamento.

| Opção | Descrição |
|---|---|
| A | Sobre o total do orçamento: apresentação + transporte + acréscimos + nota. "10%" é 10% do número que a cliente vê. Mesma base do PIX à vista. |
| B | Só sobre o valor da apresentação; transporte e logística ficam cheios, por serem repasse de custo. O PIX à vista continuaria sobre o total, e "vale o maior" passaria a comparar valores em R$, não percentuais. |

**Resposta do dono:** A — "A" *(06/10/2026, segunda rodada)*

**Leitura:** o desconto em % incide sobre o total do orçamento (apresentação + transporte + acréscimos + nota), a mesma base do PIX à vista; o BV encolhe na mesma proporção (3a-Q1).

**Consequência no plano:** passo 6 da seção 4.1 (a base é o total, o desconto é o último passo, depois da nota) e 6a (o BV cai os mesmos N%); memória com a linha do desconto depois da nota; a quebra "Apresentação / Logística e Transporte" da mensagem deixa de ser `total − transporte` (sai do bruto, ou com o desconto nas duas linhas se a Q3 for B), e a Q3 foi reescrita para dizer como as duas linhas aparecem (seções 2, 3 e 4.1, passo 9); orçamento gerado com o transporte cheio no detalhamento (4.3); cenário 45; tamanho +1 na P1. _(13/10: a Q3 saiu A — as duas linhas saem do bruto, cheias.)_

### Q2 — Quando a cliente fecha à vista, quem aplica o desconto do PIX no "Valor de venda" do evento: o sistema, por um botão, ou a comercial digitando, como hoje?

**Por que importa:** dos 89 eventos "à vista" desde junho, 53 têm o desconto registrado e 36 não;
hoje depende de alguém fazer a conta de cabeça — e com a regra "vale o maior" a conta deixa de
ser "menos 5%" (é o maior entre 5% e o negociado). O valor de venda é a base da comissão — e,
pela sua resposta da 3a-Q1 (06/10), também do BV: aplicar o PIX à vista antes de o evento ser
salvo encolhe o BV de quem indicou na mesma proporção, em qualquer das três opções. Aplicado
depois, na edição de um evento que já tem o BV, o BV ainda não pago também acompanha — é a mesma
resposta da 3a-Q1. Se a comissão daquele evento já tiver sido paga, o que acontece com a
diferença é outra pergunta, aberta no item 1b (1b-Q12, nascida da sua resposta da 1b-Q7: "pensar
em como será daqui pra frente").

**Recomendado:** Opção A — tira a conta de cabeça sem mudar valor nenhum sem clique: se parte
daqueles 36 "à vista" foi mesmo vendida pelo preço cheio, o automático (opção B) derrubaria o
valor deles sozinho.

| Opção | Descrição |
|---|---|
| A | No Novo evento e na edição, com a forma "À vista" escolhida, aparece o botão "Aplicar PIX à vista" ao lado do Valor de venda: põe o valor cheio menos o maior entre 5% e o desconto negociado. Editável depois. |
| B | Automático: escolher "À vista" já muda o Valor de venda. |
| C | Como hoje: o evento nasce com o desconto negociado no orçamento (se houver), e o do PIX a comercial digita. |

**Resposta do dono:** C — "comercial digitando" *(13/10/2026)*

**Leitura:** como hoje: o evento nasce com o desconto negociado no orçamento (se houver), e o do PIX à vista a comercial digita no Valor de venda. Sem botão nem automático.

**Consequência no plano:** saiu o botão "Aplicar PIX à vista" da opção A (4.3, o estado que o desenhava foi reescrito; `ValoresBlock.tsx` sai da seção 5; `pix_pct` sai do prefill, 4.2); o Novo evento diz que o PIX é digitado e que o BV acompanha a venda salva pela 3a (4.3, seção 9); verify cruzado com a venda do PIX digitada; tamanho −1 na P1.

### Q3 — Como a proposta (mensagem do WhatsApp e PDF) mostra o desconto negociado, e o que diz o bloco "À Vista (PIX)" quando o negociado já é de 5% ou mais?

*[reescrita na segunda rodada de 06/10: a base mudou com a sua resposta da Q1]*

**Por que importa:** é o texto que a cliente lê; as frases da mensagem são suas (as do
deslocamento foram ditadas em 26/08), e hoje a do PIX afirma "desconto especial de 5% aplicado"
sempre. Hoje a proposta não fala em desconto negociado em lugar nenhum. E, como você decidiu na
Q1 que o desconto vale sobre o total — transporte inclusive —, falta dizer o que acontece nas
duas linhas que a mensagem já separa quando há transporte da Manto, "Valor da Apresentação" e
"Logística e Transporte": elas aparecem em 577 dos 1.773 orçamentos com a proposta guardada
(quase todos fora de SP). Pela A e pela C, as duas ficam com o valor cheio e somam o "de"; pela
B, as duas já vêm com o desconto e somam o valor final. Em nenhuma delas o desconto cai só na
apresentação com o transporte cheio — isso mostraria a outra opção da Q1, a que você não
escolheu. Num pedido de vários dias, o valor de cada opção é o do pedido inteiro (sua resposta
da Q4).

**Recomendado:** Opção A — o "de/por" é o que faz o desconto valer na conversa, e quem perguntar
do PIX já lê a resposta na própria proposta.

| Opção | Descrição |
|---|---|
| A | Cada duração mostra, no valor total, "de R$ X por R$ Y" e a linha "_(desconto de N% aplicado)_"; quando a proposta separa apresentação e transporte, as duas linhas mostram o valor cheio. No "À Vista (PIX)": negociado menor que 5% → o valor com 5% e a frase de hoje; negociado de 5% ou mais → "À Vista (PIX): o mesmo valor — o desconto de N% já está aplicado". |
| B | Só o valor final e a linha "_(desconto de N% já aplicado)_"; o preço cheio não aparece — quando a proposta separa apresentação e transporte, as duas linhas já vêm com o desconto. PIX como na opção A. |
| C | Como a A (apresentação e transporte com o valor cheio), mas o bloco "À Vista (PIX)" some quando o negociado é de 5% ou mais; ficam a reserva programada e o cartão. |

**Resposta do dono:** A — "A ideia é: quando fizer o orçamento, ele faz o cálculo de 5% automaticamente. Porém algumas vezes os clientes choram por desconto adicional e o vendedor altera, dando mais desconto. Ou seja, na proposta deve ser mostrado de quanto foi o desconto (de forma arredondada). Mas ainda segue valendo o padrão dos 5%." *(13/10/2026)*

**Leitura:** a proposta mostra quanto foi o desconto, arredondado ("de R$ X por R$ Y", "desconto de N%"); o padrão dos 5% do PIX à vista continua sendo calculado sozinho, e o desconto a mais que o vendedor der aparece como tal — vale o maior (D4).

**Consequência no plano:** passo 9 da seção 4.1 com as frases da A (as duas linhas "Apresentação" e "Transporte" cheias, "de/por", "desconto de N%" e o bloco do PIX nos dois casos); passo 7 e 4.3: o campo do desconto nasce vazio e o 5% continua no bloco do PIX — o negociado vale em toda forma de pagamento (8 dos 17 descontos acima de 5% não são à vista, seção 3); premissa 39 (o % arredondado a uma casa, para baixo; o "vale o maior" compara o exato); cenário 3 com as frases. Tamanho igual: era a recomendada.

### Q4 — Num orçamento de vários dias, a proposta mostra um valor só por opção de duração (a soma dos dias) ou o valor de cada dia?

**Por que importa:** decide a mensagem, o PDF e a tela do resultado — e se a cliente recebe o
preço de cada dia na mão (e pode pedir para tirar um dia pelo preço dele). Como o BV em R$, a taxa
de urgência e a nota entram uma vez no pedido, a soma dos "preços por dia" não fecharia com o
total sem uma linha a mais. Em dois dos três pedidos de vários dias de junho os personagens
mudavam de um dia para o outro. E, pela sua resposta da 1b-Q1 (06/10), a cliente pode cancelar só
um dos dias e receber parte de volta: com a B, ela tem na mão o preço de cada dia e tende a pedir
esse valor de volta; com a A ou a C, a proposta não dá preço por dia. Em qualquer opção, quem diz
quanto a venda passa a valer ao cancelar um dia é a comercial, na tela de cancelar (item 1b) — o
sistema não tira o número do orçamento.

**Recomendado:** Opção A — é o que você decidiu para os dias adicionais (a venda é uma só, fica
no 1º dia, e os outros dias não têm valor), e mantém as opções de 1h a 4h que a proposta de hoje
oferece.

| Opção | Descrição |
|---|---|
| A | A proposta lista os dias (data, horário e personagens de cada um) e mostra **um total por opção de duração**; dia com duração própria aparece com ela ("Dia 2 — 2 horas"). |
| B | Mostra o valor de cada dia e o total, com uma linha para o que é do pedido (acréscimos e nota). |
| C | Com mais de um dia, cada dia tem duração fechada e a proposta mostra **um total só**, sem as opções de 1h a 4h. |

**Resposta do dono:** A — "A" *(06/10/2026, segunda rodada)*

**Leitura:** a proposta de vários dias lista os dias (data, horário e personagens de cada um) e mostra um total por opção de duração; dia com duração própria aparece com ela ("Dia 2 — 2 horas"). Sem preço por dia.

**Consequência no plano:** `dias` do `quote` sem valor (4.1, contrato); mensagem e PDF com um bloco por dia e um total por opção (4.1, passo 9, e premissa 38); card Resultado, orçamento gerado, prefill e card dos dias do Novo evento sem valor por dia (4.2 e 4.3); o subtotal de cada dia fica só na memória de cálculo, interna (passo 8); cenários 5, 9 e 42; premissa 37 sem o "se a Q4 for B". Tamanho igual: era a recomendada.

### Q5 — Num dia adicional fora de SP marcado "sem transporte", o que sai da conta daquele dia: só o veículo, ou também os adicionais da equipe por estar fora de SP?

**Por que importa:** é preço e é cachê. Você pediu que cada dia possa ser marcado "transporte
sim/não"; falta dizer o que o "não" tira. Fora de SP a conta de hoje tem três parcelas: o veículo
(van ou carro, por km), o adicional por pessoa (a 100 km, R$ 66,67 por pessoa) e o adicional de
show. O adicional por pessoa entra também no teto de cachê de cada artista do dia. Dos 4 pedidos
de vários dias que existem hoje, o único marcado fora de SP é o do EducaManto, que tem
calculadora própria — o caso ainda não aconteceu nesta. Nas duas opções o dia "sem transporte"
não oferece pagamento de motorista (o veículo da Manto não roda), como já é quando a cliente leva
o elenco.

**Recomendado:** Opção A — é a regra que você deu em 26/08 para o caso parecido, "deslocamento
por conta da cliente": sai o veículo, ficam os adicionais. A equipe continua fora de casa no 2º
dia.

| Opção | Descrição |
|---|---|
| A | Sai só o veículo (van ou carro); o adicional por pessoa e o adicional de show continuam naquele dia, e o teto de cachê do dia leva o adicional. |
| B | Sai tudo: o dia fica sem nenhum valor de deslocamento, e o teto de cachê do dia não leva o adicional fora de SP. |

**Resposta do dono:** A — "Os adicionais de equipe são mantidos, mas o veículo fica de fora. Mas, sendo honesto, costuma ser raro ser fora de SP e não cobrar transporte. A não ser que o transporte seja pago pela cliente." *(13/10/2026, quarta rodada)*

**Leitura:** no dia adicional fora de SP sem transporte sai só o veículo; o adicional por pessoa e o de show continuam. O caso é raro e, na prática, é o "deslocamento por conta da cliente" da feature 262.

**Consequência no plano:** o desenho **reaproveita a 262** em vez de criar o "sem transporte": a chave do dia passa de `transporte?: boolean` a `deslocamento_responsavel?: "manto" | "cliente"` (ausente = o do pedido), e o dia "cliente" passa pela mesma `aplicar_deslocamento_cliente` (`transport.py:37`) — conta do passo 1, prefill (`transport_value`), carrinho do motorista em zero (`casting_ops.py:301-305`, premissas 13 e 27) e os rótulos do seletor da 262 no editor de dias (4.3); seção 2 (o que a 262 já faz), contrato (4.1), passo 9 e premissa 43 (a linha do dia na mensagem), seção 5 (`transport.py` sem mudança), `docs/04`, cenário 7 reescrito. Tamanho igual: era a recomendada.

### Q6 — Com os dias adicionais, cancelar uma venda de vários dias passa a cancelar todos os dias de uma vez, ou continua como estiver depois do item 1b (soltar os dias e cancelar um por um)?

**Por que importa:** é a pergunta 1b-Q1 voltando, como a opção A de lá avisa. **Se você respondeu
B ou C na 1b-Q1, pule esta** — o que escolheu lá já vale para os dias adicionais. Hoje o sistema
recusa cancelar o dia principal de um grupo: para cancelar uma venda de três dias é preciso soltar
os dois outros dias, cancelar o principal (é nele que moram a venda, a devolução e a comissão) e
depois cancelar ou excluir cada dia solto. Com este item, todo orçamento de vários dias vira um
grupo desses. O volume é pequeno — 4 vendas de vários dias em quatro meses, e nenhuma cancelada —,
e as opções B e C aumentam este item (de 10 a 15 tarefas a mais, na regra de cancelar, que é do
item 1b) e só podem subir depois dele. Vale saber: quando a cliente cancela **só um** dos dias e
recebe parte do dinheiro de volta, as opções A e B não têm lugar certo para essa devolução
(lançada à mão em Gastos Extras, ela aparece como gasto e a comissão não acompanha — está dito na
1b-Q1).

**Recomendado:** Opção A — o caminho de hoje funciona e a tela de cancelar já o explica; o caso é
raro e este item já é dos grandes. Se o primeiro cancelamento de vários dias doer, B ou C entram
como pedido próprio, com o caso real na mão.

| Opção | Descrição |
|---|---|
| A | Fica como estiver depois do 1b: soltar os dias, cancelar o principal (com a devolução e a comissão da venda) e cancelar cada dia solto só com o motivo. Este item não mexe no cancelamento. |
| B | Cancelar o principal cancela todos os dias juntos, numa confirmação só; a devolução, o retido e a comissão são os da venda. Entra neste item, na parte dos dias, depois do 1b. |
| C | B, e cancelar um dia sozinho também aceita devolver parte do que a cliente pagou: o valor da venda diminui, e o retido e a comissão acompanham. É regra nova de dinheiro e a maior das três. |

**Resposta do dono:** C, pela 1b-Q1 (a mesma decisão) — "Pode-se cancelar todos os dias ou apenas alguns. De qualquer forma, não necessariamente deve-se ter que desagrupar para cancelar. Ou seja, resposta C." *(06/10/2026, dada na 1b-Q1)*

**Leitura:** o cancelamento de vários dias (todos ou só alguns, sem desagrupar, com devolução parcial por dia) é construído na 1b; a 3b só precisa respeitá-lo na parte dos dias.

**Consequência no plano:** a 3b não toca `cancel_ops.py` nem soma as 10 a 15 tarefas que a B/C traziam; a noite dos dias (P2 + P3) passa a depender da 1b em produção (seções 9 e 10); o dia criado aqui é evento comum do grupo e o verify confere que o cancelamento da 1b o alcança (cenários 27, 34 e 44); a lista "Dias deste orçamento" mostra o dia cancelado (seção 4.3, premissas 35 e 36) — _segunda rodada de 06/10: não mostra mais; o dia cancelado sai da lista (1c-Q4), e o corte só do 1º dia passa a venda adiante (1b-Q5 = B, cenário 46)_.

### Q7 — Na "Duração extra" (acima de 4h), o acréscimo em R$ — BV em R$ e taxa de urgência inclusive — continua sendo multiplicado pelas horas?

**Por que importa:** hoje o preço da duração extra é "total de 4h ÷ 4 × horas" sobre tudo. Um
show de R$ 4.000 em 4h com R$ 300 de urgência dentro custa R$ 8.000 em 8h (a urgência entra duas
vezes); pela opção B custaria R$ 7.700. Em 14/08 (feature 236) você manteve o preço da duração
extra como estava, naquela entrega; para os dias adicionais a regra combinada é a contrária (o
que é do pedido entra uma vez), e um orçamento de vários dias com duração extra já segue a regra
dos dias em qualquer resposta. A pergunta é sobre o orçamento de um dia só. A mesma conta serve à
contratação de personagens Manto dentro do orçamento EducaManto: B ou C mudam o preço lá também
(nenhum dos 39 orçamentos EducaManto usa mais de 4h). E, pela sua resposta da 3a-Q1 (06/10: o
BV acompanha o valor), o BV em R$ que o preço cobra é o que quem indicou recebe: pela A, um BV
de R$ 100 num orçamento de 6h vira R$ 150 no preço **e** no repasse; pela B ou C, R$ 100 nos
dois (premissa 7 do plano 3a, revista em 06/10).

**Recomendado:** Opção B — é a mesma regra que os dias adicionais vão usar ("o que é do pedido
entra uma vez"), atinge 8 dos 107 orçamentos com duração extra do espelho, e impede que um BV em
R$ dobre no preço sem ter sido combinado em dobro com quem indicou (nenhum caso até hoje). A
opção C baixaria o preço dos orçamentos fora de SP com duração extra (27 dos 107): só com você
dizendo.

| Opção | Descrição |
|---|---|
| A | Nada muda no preço: continua a linha reta sobre tudo, como você manteve em 14/08. Só o texto de ajuda do campo é corrigido. |
| B | O acréscimo em R$ (BV, urgência, outros) entra uma vez; apresentação, transporte e nota continuam em linha reta. |
| C | Como a B, e o transporte fora de SP também entra uma vez (é a mesma viagem). |

**Resposta do dono:** nenhuma das três — "Acho que misturou conceitos. O acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é calculado em cima de tudo isso." *(13/10/2026)*

**Leitura:** o acréscimo manual entra uma vez, por cima do valor (não se multiplica pelas horas da duração extra); e o BV não é um acréscimo em R$ que se multiplica — é calculado sobre o total, já com os acréscimos (antes da nota, como na D2).

**Consequência no plano:** passos 3 e 4 da seção 4.1 (a régua da duração extra só na base; o acréscimo manual uma vez; o BV em % sobre a base com os acréscimos — hoje ele não vê o acréscimo da linha ao lado, `quote_ops.py:357-358` —; a nota no fim) e 6a (o BV cheio da extra); `base_4h` no `quote` e o "Outra (h)" do Novo evento pelo servidor (premissa 42); EducaManto (a mesma conta, nenhum preço salvo muda); números novos na seção 3 (9 orçamentos com BV e outro acréscimo, 8 de duração extra com acréscimo em R$, 2 com BV em reais); cenários 1 (exceções da paridade), 4 e 48 a 50; premissas 19, 20 e 41; seção 9 (3a e 2b). O BV digitado em reais virou a **Q9**. Tamanho +3 na P1.

### Q8 — Quando o desconto negociado é para fechar num valor redondo ("por R$ 2.200"), a comercial digita só o percentual, ou pode digitar o valor final e o sistema acha o percentual?

**Por que importa:** você decidiu que o desconto entra em % no orçamento. Só que, dos 22 descontos
negociados desde junho (fora os 5% do PIX), apenas 1 é um percentual inteiro: 21 fecharam num
valor sem centavos e 16 em múltiplo de R$ 50 — a equipe negocia o valor final, e o percentual é o
que sobra da conta. Só com o campo de %, fechar R$ 2.400 por R$ 2.200 pede digitar 8,33%, e a
proposta diz "desconto de 8,33%"; com 8% redondo sairia R$ 2.208,00. Muda a tela do orçamento e
o número que a cliente lê.

**Recomendado:** Opção B — mantém o que você decidiu (o orçamento guarda e mostra o desconto em
%) e deixa a comercial trabalhar como já trabalha, pelo valor; custa pouco (cerca de 4 tarefas).

| Opção | Descrição |
|---|---|
| A | Só o percentual, com casas decimais. Para fechar num valor redondo a comercial faz a conta por fora (8,33%), ou põe um percentual inteiro no orçamento e acerta o "Valor de venda" no evento à mão, como hoje. |
| B | O campo aceita o percentual **ou** o valor final de uma das durações ("fechar as 2 horas por R$ 2.200"): o sistema calcula o percentual, aplica o mesmo às outras durações e mostra na proposta arredondado ("desconto de 8,3%"). |
| C | Como a A, e o sistema arredonda o valor com desconto para o real inteiro, para baixo (a favor da cliente), em todas as durações. |

**Resposta do dono:** B — "Tem que funcionar bilateral: ou digita o valor e mostra a porcentagem, ou digita a porcentagem e calcula o valor." *(13/10/2026)*

**Leitura:** o campo do desconto aceita o percentual ou o valor final; um calcula o outro, e a proposta mostra o percentual arredondado.

**Consequência no plano:** contrato de entrada com `desconto_valor` e `desconto_duracao`, e de saída com o % exato e o texto arredondado (4.1); passo 6 (a duração digitada sai com o valor exato; as outras com o mesmo %); validação; snapshot e "Recalcular" guardam o que foi digitado; bloco "Desconto" da calculadora com os dois campos (4.3); premissa 40; cenário 47. Tamanho +4 na P1 (o que a crítica de 02/10 estimava para a B).

### Q9 — (nasceu da resposta de 13/10) O BV digitado em reais, que a calculadora aceita hoje, continua existindo?

**Por que importa:** você respondeu na Q7 que "o BV é calculado em cima de tudo isso" — um
percentual sobre o valor com os acréscimos. Só que a calculadora de hoje deixa digitar o BV em
reais: cada acréscimo tem uma caixinha "%" que nasce **desmarcada**, o BV inclusive. Em 2.484
orçamentos, só 2 têm BV em reais, os dois de valor 10 (julho e agosto) — com cara de "10%"
digitado sem marcar a caixinha. Um deles virou evento, um show de R$ 8.497,75 em que quem indicou
receberia R$ 10. Os outros 33 BVs são de 10%. O mesmo editor serve à contratação Manto do
EducaManto. Os orçamentos já enviados não mudam em nenhuma opção (a cliente recebeu aquele
preço); o BV lançado à mão na aba Comercial do evento, em % ou em reais, é do item 3a, não
desta pergunta — é a **3a-Q7**, que recomenda valer lá o que você responder aqui (costura de
13/10).

**Recomendado:** Opção A — é o que a sua resposta descreve (o BV é calculado sobre o valor), e
tira a armadilha que já produziu os dois erros de digitação. Custa uma tarefa.

| Opção | Descrição |
|---|---|
| A | Na calculadora o BV passa a ser só em %: a linha do BV não tem mais a opção em reais. Reabrir ("Recalcular") um dos dois orçamentos antigos traz o BV como % com o mesmo número e um aviso para conferir. |
| B | O BV em reais continua possível, como um acréscimo manual: entra uma vez, por cima do valor (não se multiplica na duração extra), e encolhe com o desconto como o BV em %. A linha do BV passa a nascer marcada em %, para evitar o engano. |
| C | Como a B, mas sem marcar nada: a caixinha continua nascendo desmarcada, como hoje. |

**Resposta do dono:** B — "Sim, mas reformulado para funcionar com todas essas mudanças atuais." *(13/10/2026, quarta rodada)*

**Leitura:** o BV em reais continua na calculadora, reformulado: entra uma vez, por cima do valor (não se multiplica na duração extra), e encolhe com o desconto como o BV em %; a linha do BV nasce marcada em %, para evitar o engano.

**Consequência no plano:** passo 3 (o BV em reais entra no passo do BV — depois dos acréscimos manuais, antes da nota —, uma vez, fora da base do BV em %), passo 4 (uma vez na extra), passo 6a (BV cheio = o valor em toda coluna; `bv_*` o encolhe pela mesma razão), contrato do `snapshot` (a linha fica como digitada, `valores_brl` = o valor), passo 9 (o BV continua fora da proposta), validação sem recusa nova, editor com a linha do BV nascendo em % (4.3, seção 5), EducaManto (mesmo editor e mesma conta), premissas 34, 41b, 42 e 44 (nova), seção 9 (3a: a mesma regra no evento, 3a-Q7 = B), cenários 1 (os 2 antigos não são exceção), 4 e 50 (reescrito). Saíram a recusa do BV em reais da opção A, o "Recalcular" que convertia em % e o "sem a caixinha R$". Tamanho igual ao que a A custava (+1).

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho; o dono só precisa dizer se discorda.

1. **Sem migration.** Desconto e dias moram no `form_snapshot` / `result_snapshot`; o evento já
   tem "valor antes do desconto" e "valor de venda"; o grupo já existe.
2. **`total_Xh` passa a ser o valor final e o preço cheio ganha `bruto_Xh`** — não o contrário.
   As colunas `total_1h..4h` do histórico guardam o valor final; quem ficar sem atualizar mostra o
   que a cliente paga.
3. **A conta vira "por dia" + "do pedido"**, com paridade provada por gabarito sobre os
   orçamentos reais antes e depois (seção 6). Sem as chaves novas, o resultado é o de hoje.
4. **O que é do dia**: cachês, coordenador, brinde do show, adicional noturno, técnico de som,
   maquiador, transporte especial, adicional BGE e transporte fora de SP. **O que é do pedido**:
   todo acréscimo (em R$ uma vez; em % sobre a soma), a nota e o desconto. É a premissa do plano
   para a D5, estendida aos itens que ela não citou — em especial o **brinde do show, que cobrei
   por dia com show**: se o brinde é um por contrato, o dono diz.
   _(revisão de negócio, 02/10)_ São duas regras de dinheiro que ficam como premissa, ditas às
   claras para o dono poder discordar: **(a)** a premissa do plano só cita o BV em R$ e a taxa de
   urgência; aqui **todo** acréscimo em R$ entra uma vez — também o "Outro" (o mais usado: 164
   orçamentos) e o "Deslocamento/Logística" (25). Não é conta escondida: o valor é digitado pela
   comercial, que vê o total; num pedido de 3 dias ela digita o valor do pedido inteiro, e a tela
   diz isso ao lado dos acréscimos quando há dias adicionais. **(b)** o brinde do show (R$ 100
   na configuração do espelho) entra a cada dia que tem show. Nenhum dos grupos de vários dias de
   hoje é de show (seção 3): a regra só vai pesar quando o primeiro acontecer.
5. **Não há desconto automático por quantidade de dias** (o EducaManto tem; a calculadora comum,
   não). O desconto de vários dias é o negociado, em %, da D3.
6. **Sem teto para o desconto**: qualquer Comercial digita de 0 a menos de 100%, como hoje digita
   qualquer valor de venda no evento. O Dashboard Comercial já mostra o "desconto concedido" do
   período. Se o dono quiser um teto por papel, vira regra nova (e pergunta). _(revisão de
   negócio)_ Fica premissa porque não muda quem pode o quê: é a liberdade que a Comercial já tem
   hoje no "Valor de venda". Dos 75 descontos desde junho, 2 passam de 10%.
7. **O desconto vale também no "Personalizar valores"**: o valor digitado é o cheio. Com dias
   adicionais, o valor digitado é o do pedido inteiro (o "Personalizar" foi usado em 6 dos 2.484
   orçamentos).
8. **Dia adicional "igual ao 1º dia" acompanha o 1º dia** enquanto não for personalizado: mexer
   no elenco do 1º dia muda os dias iguais. Personalizar copia o elenco e dali em diante o dia é
   independente.
9. **Data e horário do dia adicional são opcionais no orçamento** (como já são os do 1º dia) e
   obrigatórios para criar o evento do dia.
10. **Limite técnico de 10 dias adicionais por orçamento** — cada dia é uma repetição da conta a
    cada tecla (a calculadora é a primeira a sangrar no 502) e um bloco no PDF. O maior grupo de
    vários dias do banco tem 4.
11. **Um evento por chamada**: o 1º dia nasce pelo `POST /api/events` de sempre; cada dia
    adicional, por uma chamada ao endpoint novo, na fase 2 da tela. Não há criação em lote.
12. **Quais dias já viraram evento não fica gravado em coluna**: a guarda é "já existe evento
    vivo do grupo nesta data e horário" (409), e a conferência visual é a lista do grupo. Se a
    comercial trocar a data na hora de criar, o sistema não sabe que aquele era "o dia 2". (Vale
    na saída (a) da premissa 28, que também cuida do principal que deixa de ser o 1º dia.)
13. **O evento do dia adicional não aponta para o orçamento** (o 1:1 da 273 fica intacto) — até
    virar o principal: cancelado só o 1º dia, a 1b passa o vínculo a ele (1b-Q5 = B), e daí em
    diante ele é o evento que aponta para o orçamento sem ser o 1º dia dele. Efeito
    conhecido: no carrinho de transporte (239) o dia adicional cai no segundo degrau (km × 2 ×
    tarifa de carro, `casting_ops.py:372-377`) em vez do recálculo pelo orçamento. Vai ao
    `docs/05` como dívida. **Um caso deixa de ser dívida e vira dinheiro:** o zero deliberado do
    carrinho — "a cliente leva o elenco, não se paga motorista" (`casting_ops.py:364-370`) — só
    vale para evento que aponta para o orçamento. Num dia adicional de orçamento com deslocamento
    por conta da cliente, ou num dia marcado "sem transporte" (Q5), o segundo degrau **oferece**
    km × 2 × tarifa a quem for marcado motorista. Nenhum dos 815 orçamentos fora de SP do espelho
    usa "por conta da cliente", mas o "sem transporte" por dia nasce neste item. Saída técnica
    (entra no plan): `_parcela_veiculo_do_orcamento` (`casting_ops.py:266`) consulta o orçamento
    do **principal** quando o evento é de grupo, lendo o dia pela mesma `dia_do_orcamento` — o que
    exige saber qual dia é (ver premissa 12) ou gravar o zero no próprio evento. _(segunda rodada
    de 06/10)_ E lê o dia **também quando o evento é o próprio principal**: depois do corte do 1º
    dia ele pode ser o dia 2 "sem transporte", e a função de hoje leria o pedido como se fosse o
    1º dia (o show do orçamento inteiro, `casting_ops.py:320`, `:324`, e nada do "sem
    transporte") — oferecendo motorista a quem não vai dirigir (cenário 46). _(quarta rodada de
    13/10 — Q5 = A)_ Com o dia "sem transporte" sendo o `deslocamento_responsavel: "cliente"` do
    dia, os dois casos desta premissa viram um só, e a saída fica mais curta: a função lê o
    sub-snapshot do dia (`dia_do_orcamento`) e a linha que já existe
    (`casting_ops.py:301-305`, "cliente" → zero) responde por ele, sem ramo novo.
14. **Entre criar o evento do dia e agrupá-lo há dois commits** (`_create_event_core` comita
    sozinho; `agrupar` também). Se o segundo falhar, o dia fica como evento avulso sem valor — a
    resposta diz isso e a tela oferece agrupar pelo diálogo que já existe.
15. **Nome do grupo (055)**: o grupo nasce com o nome da cliente do orçamento, editável pelo
    renomear que já existe; se o principal já tem nome de grupo, fica o que está.
16. **O título do dia adicional** é montado na tela a partir dos personagens do dia (a prática da
    casa) e passa por `build_gc_title` com o tipo do principal.
17. **O PIX à vista de 5% vira uma constante de código** (hoje são dois `0.95` soltos). Não vira
    configuração de tela: mudar o percentual não foi pedido.
18. **O PDF ganha quebra de página** quando os dias não cabem; o fundo é reaplicado.
19. **A ajuda da "Duração extra"** passa a dizer a conta que o código faz — a da Q7 (13/10): a
    base de 4h ÷ 4 × horas, os acréscimos uma vez, o BV sobre tudo isso e a nota no fim (texto
    na seção 4.3); é texto interno, não vai à cliente.
20. **`_build_orcamento_prefill` passa a ler `total_custom` do orçamento congelado**, em vez de
    re-derivar — com dias de duração fixa (e com a regra da Q7, 13/10) a re-derivação daria
    outro número.
    **A re-derivação de hoje fica como reserva** para orçamento sem `result_snapshot`: 12 dos 107
    de duração extra do espelho são legados (o `legacy_quote` devolve `total_custom: None` e
    `duracao_custom: 0`, `quote_ops.py:611-612`) e perderiam o "Outra (h)" do Novo evento. Nos
    outros 95 o congelado é igual à re-derivação ao centavo (conferido no espelho): a troca é
    neutra para o que já existe.
21. **O "Recalcular" não é consertado além do necessário**: restaura as chaves novas; a perda de
    `incluirDuracao` e dos valores do personalizado (seção 2) é dívida anotada, fora deste item.
22. **`POST /api/orcamento/salvar` continua confiando no navegador** (não recalcula): já é assim,
    e quem pode salvar é quem pode calcular. Anotado, não alterado.
23. **O vínculo posterior (273)** de um orçamento de vários dias a um evento já existente aplica
    só o 1º dia; os outros se criam pela aba Comercial ("Criar este dia").
24. **Dia adicional de tipo SHOW pede ensaio como qualquer SHOW** — a regra de hoje (239), sem
    exceção: cada dia entra na pendência de Ensaio e avisa a equipe de Ensaio por e-mail. Era a
    Q8 da primeira versão (recomendava "só o 1º dia pede"); saiu da lista porque (a) **nunca
    houve SHOW de vários dias**: os 4 grupos de vários dias do espelho são 3 de receptivo (R&I)
    e 1 EducaManto (seção 3); (b) a exceção mexeria em três lugares
    — a criação, a rodada do Google, que religa o ensaio de todo SHOW (área da 303), e a
    pendência da Home, que lista todo SHOW futuro sem ensaio ligado, com ou sem a caixinha
    (seção 2). Efeito conhecido: um SHOW de 4 dias gera 4 pendências e 4 e-mails. Se acontecer e
    incomodar, é pedido próprio — e o dono diz se discorda. _(respostas de 06/10)_ Na volta, o
    mesmo: cancelar a venda cancela o ensaio de cada dia, e cancelar só um dia SHOW cancela o
    ensaio daquele dia, com aviso a quem marcou o ensaio no sistema e aos artistas já escalados
    (1c-Q3 = C, trabalho da 1b — quem é avisado e por onde é desenho de lá; cenário 44). _(segunda
    rodada de 06/10)_ Lá ficou decidido (1b-Q11 = B): os artistas escalados recebem o e-mail que
    já existe, a equipe de Ensaio recebe o sino quando havia ensaio, e quem recusou o convite não
    recebe nada. Quando o dia cortado é o 1º e a venda passa adiante (1b-Q5 = B), o ensaio dele
    cai junto e não passa ao novo principal — o antigo 1º dia "é cancelado como um dia qualquer"
    (1b-Q5) e o do show cancelado cai (1c-Q3); a equipe de Ensaio recebe o sino e marca outro se
    os dias que ficam precisarem. _(Costura de 06/10: dizia "é a 1b-Q14, aberta" — a 1b tirou a
    pergunta na conferência dela.)_ _(Costura da sétima rodada, 13/10.)_ A 2b-Q15 = B abriu o ensaio
    que serve a mais de um evento também ao SHOW (Peça 3 da 2b, noite 7), e a **2b-Q19**, aberta
    **lá** (a pergunta mora na 2b, que é dona da leitura do grupo), pergunta se no SHOW de vários
    dias o ensaio de um dia vale sozinho para todos os dias do grupo — recomendada B, não: a equipe
    de Ensaio liga o ensaio aos dias em que ele serve. Com a B esta premissa fica como está (cada
    dia pede o seu ensaio); a partir da 2b, o ensaio que a equipe ligou a outro dia não cai com o
    dia cancelado — continua para os que ficam e cai com o último (2b-Q14 = A) —, e, se o dia
    cortado era a origem, a origem passa ao próximo dia vivo. Com a A, o grupo de SHOW passa a ser
    lido como um só, como o do musical (2b-Q16 = A): o ensaio de um dia vale para todos, e cancelar
    um dia não derruba o ensaio do grupo. Até a noite 7 a regra acima é exata. _(Costura da oitava
    rodada, 13/10.)_ A **2b-Q19** foi respondida com regra nova: "Se tem apenas um ensaio para os 5
    dias, significa que é apenas 1. Agora se vários forem marcados e associados, significa que são
    diferentes ensaios." Esta premissa **continua** — cada dia SHOW nasce com "precisa ensaio" e o
    e-mail ao Ensaio, e o código desta entrega não muda. O que muda é a leitura do grupo, que é da
    2b (noite 7): a partir dela, o ensaio **único** do grupo vale para todos os dias (a fila deixa
    de cobrar os outros, e o portal o mostra a quem está em qualquer dia — o "4 pendências" do
    efeito conhecido acima vira uma só); com **vários**, cada um vale para os dias a que foi
    associado ("Vale para" na 2b), e ~~se marcar um ensaio num dia já o associa àquele dia é a
    **2b-Q21**, aberta lá (recomendada C: a tela pergunta ao marcar o segundo)~~ _(nona rodada:
    a **2b-Q21** saiu **C** — o primeiro ensaio do grupo vale para todos sem pergunta; ao marcar
    outro, a tela pergunta "Vale para" e não salva sem a escolha)_. Cancelar um dia, a
    partir da noite 7: o ensaio único e os de "todos os dias" continuam para os dias que ficam; o
    de "só este dia" cai com ele. Até a noite 7, a regra acima, exata.
25. **O BV com desconto segue a resposta da 3a-Q1 — respondida em 06/10: B.** "Se o valor total
    do orçamento mudar, o BV deve acompanhar proporcionalmente." A pergunta era a Q2 da primeira
    versão daqui e ficou só na 3a, que é o item do BV. Aplicada: no exemplo de preço R$ 1.000 +
    BV de 10% (R$ 100) = R$ 1.100, com 10% de desconto (cliente paga R$ 990), o BV a repassar é
    **R$ 90**; se a cliente fechar à vista com 5% e sem negociado, R$ 95. A calculadora mostra os
    dois (`bv_*` e `bv_pix_*`, passo 6a) e o evento grava, pela mesma função, o que corresponde à
    venda salva. O que o desconto tira do preço sai, na mesma proporção, da parte da Manto **e**
    do BV. _(Antes da resposta, este item dizia que a opção A — BV fixo no valor cheio — era a
    recomendada lá; não vale mais.)_
26. **O que o dia adicional herda do 1º dia é só o que o orçamento diz** (personagens, duração,
    horário, transporte); título, local e descrição vão na criação de cada dia (seção 4.2).
    **Não herda:** (a) o elenco escalado — cada dia nasce com as vagas vazias, como todo evento
    criado de orçamento, e quem escala repete a escolha em cada dia; copiar a escala de um dia
    para o outro não foi pedido; (b) o aniversariante conferido do item 4a — cada evento confere
    o seu (premissa 11 de lá). Nenhum dos dois planos copia. Não virou pergunta porque os grupos
    de vários dias de hoje não são festa de aniversário pelo que os títulos mostram: três
    receptivos, dois deles com personagens que mudam a cada dia, e um EducaManto (seção 3). Se o
    dono quiser o aniversariante repetido nos dias, é pedido novo, pequeno.
27. **O dia marcado "sem transporte" não oferece pagamento de motorista** — é a regra que já
    vale quando a cliente leva o elenco (262): o veículo da Manto não roda, ninguém dirige. Vale
    para as duas respostas da Q5; a saída técnica está na premissa 13. _(quarta rodada: Q5 = A —
    e o dia "sem transporte" **é** o deslocamento por conta da contratante, a mesma chave da 262.)_

_Premissas 28 a 33 — acrescentadas pela crítica de completude (02/10): decisões técnicas que o
desenho usava sem ter tomado._

28. **Saber "qual dia do orçamento é este evento" é uma decisão só, e quatro pontos dependem
    dela**: a lista "Dias deste orçamento" (premissa 12), o motorista do dia (13 e 27), a guarda
    do clique duplo, e a proteção de fora de SP na rodada do Google — hoje a caixinha do orçamento
    vale mais que o endereço só para evento que aponta para o orçamento (`routes.py:2301-2319`);
    o dia adicional não aponta, então um retoque de endereço na Agenda reclassifica o dia pelo
    endereço e refaz a quilometragem. Duas saídas, para o plan: **(a)** casar por data + horário
    de início contra os dias do orçamento do principal — o 1º e os adicionais (abaixo) — sem
    migration, mas trocar a data do dia desliga tudo isso em silêncio; **(b)** uma coluna anulável
    no evento (nome provisório `orcamento_dia`, inteiro), gravada no dia criado pelo endpoint —
    migration escrita à mão, **reversível** (`drop_column`), sem backfill (nenhum evento de hoje é
    dia de orçamento) e sem script no Shell do Render; fica fora de `SATELLITE_FIELDS_CLEARED` e
    é limpa ao desagrupar. Recomendo a (b): é a única que mantém a premissa 27 de pé depois de uma
    troca de data. **Com a (b), o cabeçalho deste plano passa a "Migration: sim, uma coluna"** e
    o item entra na fila de `down_revision` da seção 9.
    _(segunda rodada de 06/10 — 1b-Q5 = B e 1c-Q4)_ **Nenhuma das leituras supõe "principal = 1º
    dia do orçamento".** Cancelado só o 1º dia, a 1b passa a venda e o vínculo do orçamento ao
    próximo dia que fica, que vira o principal. Pela (a), o principal também se casa por data +
    horário, contra todos os dias do orçamento; pela (b), o dia criado aqui leva a sua coluna
    quando vira principal — ela é do dia, não da venda, e fica fora do que a 1b passa de um
    evento a outro —, e o evento que aponta para o orçamento **sem** a coluna se lê por data +
    horário, como na (a): em geral é o 1º dia, mas a 1b passa a venda ao dia vivo mais cedo,
    venha de onde vier, e esse dia pode ser um evento agrupado à mão (055, o caminho que a seção
    4.3 indica para o "dia que já existe"), sem a coluna. Nas duas, a leitura reconhece também o
    dia **cancelado**, e é por ela que a lista o tira em vez de mostrá-lo como pendente
    (premissa 35). O antigo 1º dia, cancelado e sem o vínculo, não
    precisa ser achado: o 1º dia nunca é criado pelo endpoint, então nunca aparece como
    pendente. A troca de principal é mais um motivo para a (b): é mais uma mudança que o
    casamento por data atravessa mal.
29. **Dois cliques ao mesmo tempo** (seção 4.2): `SELECT … FOR UPDATE` no principal e o advisory
    lock transacional são soltos no commit do `_create_event_core`, antes de o dia entrar no
    grupo. Saídas: lock de sessão do Postgres por principal, solto no fim da requisição, ou
    aceitar a corrida. Recomendo aceitar nesta entrega — 4 pedidos de vários dias em quatro
    meses, botão desabilitado durante a chamada, sintoma visível e desfazível (excluir o dia
    repetido) — e anotar no `docs/05`.
30. **A cliente não é copiada para os dias adicionais.** O corpo do endpoint não traz cliente, e é
    o que já acontece: dos 22 outros eventos de grupo do espelho, só 1 tem cliente ligada. Copiar
    faria um pedido de 3 dias contar como recompra — "clientes recorrentes" são os que têm 2 ou
    mais eventos (`client_ops.py:216-226`). Efeito: a ficha da cliente lista o 1º dia, não os
    outros. Se o dono quiser os dias na ficha, é pedido novo, e a métrica passa a contar pelo
    principal.
31. **O "1º dia" é o do formulário principal, não o de menor data**, e a calculadora não obriga
    ordem (em 2 dos 4 grupos de vários dias de hoje o principal é o segundo dia, seção 3). O que
    já vale e
    continua: a cobrança conta a venda pela **menor** data do grupo (299), e a DRE reconhece a
    receita e os cachês de todos os dias no mês do **principal** (`financeiro/routes.py:213-227`;
    o painel, `financeiro_read.py:369-377`) — um pedido de 30/06 e 01/07 cai inteiro em junho.
    Parcelas e vencimento (PIX parcelado, reserva programada) ficam no principal; a frase "50% até
    2 dias antes do evento" da proposta não muda. A tela avisa, sem bloquear, quando um dia
    adicional é anterior ao 1º. _(segunda rodada de 06/10)_ **O principal pode mudar depois de
    criado**: cancelado só o 1º dia, a venda passa ao próximo dia que fica, com os mesmos valores
    e datas (1b-Q5 = B). Pela regra de hoje, o mês da receita e dos cachês na DRE seguiria o novo
    principal (o pedido de 30/06 e 01/07 com o 30/06 cancelado iria para julho); a resposta não
    fala do mês, e se é isso ou se a venda fica no mês do dia cancelado era a **1b-Q13** —
    _(terceira rodada de 13/10)_ respondida em parte: a comissão segue a data da venda, que não
    muda; o mês da **receita** na DRE virou a **1b-Q15**, ~~aberta~~ _(quarta rodada)_ respondida
    A ("DRE do mês novo": vai ao mês do novo 1º dia — é a regra de hoje, o mês do principal). Este
    item só cria os dias e não decide (seção 9).
32. **Dia adicional no passado é aceito**, como qualquer evento lançado depois de acontecer
    (`_validate_event_core` não recusa data passada); não gera convite.
33. **A conta por dia não repete as leituras**: `_calcular_dia` recebe as regras e a tabela de
    preços já carregadas; com 10 dias adicionais são 11 contas e as mesmas consultas de um dia
    (cenário 41). É o que segura a calculadora, que dispara uma requisição a cada tecla.

_Premissas 34 a 37 — acrescentadas ao aplicar as respostas de 06/10/2026 (3a-Q1 = B e 1b-Q1 =
C): como este item cumpre as duas, sem mudar regra._

34. **O BV que acompanha vale para todo BV do orçamento — em % e em R$.** A resposta não separa
    ("se o valor total do orçamento mudar, o BV deve acompanhar proporcionalmente"), e a conta é
    uma só: BV cheio × valor final ÷ bruto. Hoje são 33 BVs em % e 2 em R$, os dois de valor 10,
    com cara de "10%" digitado sem marcar o percentual (seção 3). **O `valores_brl` da 3a
    continua guardando o valor cheio** (o que o acréscimo somou ao preço), e o encolhimento é
    feito na hora — na calculadora, sobre o total e o PIX; no evento, sobre a venda salva. Com
    isso a mesma regra cobre desconto do orçamento, PIX à vista e venda arredondada no Novo
    evento, sem gravar dois números que possam divergir (a venda digitada à mão sem vir do
    orçamento é a 3a-Q2 = A: alerta, não BV automático). Os centavos: `round(…, 2)` no fim,
    sobre o total já arredondado, nos dois lados — é o que faz a tela e o evento baterem ao
    centavo (cenário 43). _(quarta rodada de 13/10 — Q9 = B)_ O dono confirmou para o BV em reais:
    "encolhe com o desconto como o BV em %". Os 2 de valor 10 ficam como foram cotados.
35. _(reescrita na segunda rodada de 06/10 — 1c-Q4)_ **Dia cancelado sai da lista "Dias deste
    orçamento"** (seção 4.3). O dono decidiu que o cancelado não aparece em tela nenhuma além da
    página de Cancelamentos ("não deve ser algo que fica poluindo o calendário e outras coisas")
    _(costura de 06/10: e do card do período e da tela do próprio cancelado, que a 1c mantém —
    premissa 28 de lá)_; o painel "Grupo comercial", na mesma aba, também deixa de mostrar o dia
    cancelado no principal vivo, pela 1c (premissa 22 de lá) — a lista e o painel ficam iguais.
    A lista reconhece o dia cancelado pela leitura da premissa 28 e tira a linha inteira — sem
    link, sem "Criar este dia" —, em vez de esconder só o evento e deixar a linha com cara de
    pendente (o que convidaria a criar o dia de novo, com convite ao elenco). No principal
    cancelado a lista não aparece. A guarda do endpoint não muda (conta só evento vivo): recriar
    um dia cancelado não é proibido, só não é oferecido aqui — se a cliente voltar atrás, o dia se
    lança pelo Novo evento e se agrupa (055), como qualquer evento. A lista não ganha "Mostrar
    cancelados" em resposta nenhuma da confirmação que a 1c abriu sobre esse botão (1c-Q6 —
    respondida em 13/10: A, o botão sai de todas as telas): ela serve para criar dias, não para
    consultar o que houve. _(Antes, esta premissa mantinha o dia na lista,
    "cancelado em DD/MM", com "Criar este dia" pedindo confirmação — não vale mais.)_
36. **A devolução de um dia não pode aparecer como desconto.** O "desconto concedido" do
    Dashboard Comercial é `sale_value_gross − sale_value` (`vendas_ops.py:270-276`); com este
    item a venda de orçamento passa a nascer com o bruto do orçamento. Se a 1b, ao cancelar só um
    dia com devolução, diminuir a venda do principal e deixar o bruto como estava, a devolução
    entra no Dashboard como desconto dado pela vendedora, e o selo "N% de desconto" do evento
    cresce. Invariante para as duas: um cancelamento parcial não aumenta o desconto — o selo
    "N% de desconto" do principal fica o mesmo e o "desconto concedido" do Dashboard não cresce
    (cenário 27c). _(conferência de 06/10: dizia "o desconto é o mesmo", o que o bruto
    proporcional da seção 9 não cumpre em R$.)_ Como a 1b grava a redução é do plano dela
    (seção 9). _(segunda rodada de 06/10)_ Vale também quando o dia cortado é o 1º e a venda passa
    adiante diminuindo (1b-Q5 = B): bruto e venda vão juntos para o novo principal, e o desconto
    não cresce (cenário 46).
37. **O preço de cada dia não vai para a devolução da 1b.** O novo valor da venda e a devolução
    de um dia cancelado são os que a 1b pede na tela (digitados), não o preço do dia na
    calculadora: com a Q4 = A (respondida na segunda rodada de 06/10) a cliente nem recebe o preço
    por dia, e o "dia" do orçamento não divide os acréscimos e a nota. O subtotal do dia que a
    memória de cálculo mostra à comercial (premissa 38) também não é sugerido na tela de cancelar.

_Premissa 38 — acrescentada ao aplicar a segunda rodada de 06/10/2026 (Q4 = A): como a proposta
cumpre a resposta._

38. **A proposta de vários dias, por dentro.** A Q4 = A diz o que a cliente vê: os dias (data,
    horário, personagens; "Dia 2 — 2 horas" quando o dia tem duração própria) e um total por
    opção de duração, sem preço por dia. O resto é desenho: na mensagem, "DETALHES DO EVENTO" e
    "PERSONAGENS E EXPERIÊNCIA" viram um bloco por dia, com a modalidade do dia (um dia pode ter
    show e o outro não); o local aparece uma vez, porque é do pedido; o rótulo de cada opção
    continua o de hoje ("🕐 *1 hora*") e vale para cada dia que acompanha a opção; o "VALOR TOTAL"
    de cada opção é o do pedido inteiro. O PDF segue a mesma ordem, com quebra de página. Na
    memória de cálculo — interna, na calculadora e no orçamento gerado — ficam as linhas de cada
    dia e o subtotal do dia, porque é a conta que a comercial confere; o subtotal não é chamado
    de preço e não sai da memória (nem para o card Resultado, nem para o prefill do evento, nem
    para a mensagem e o PDF). Se o dono quiser outra frase no rótulo das opções (por exemplo "1
    hora por dia"), é texto, e entra no clarify junto da Q3.

_Premissas 39 a 42 — acrescentadas ao aplicar a terceira rodada de 13/10/2026 (Q3 = A, Q8 = B e
Q7): como o desenho cumpre as respostas, sem regra nova._

39. **O desconto na proposta, arredondado** (Q3 = A: "de forma arredondada"; Q8 = B, cuja opção
    escolhida dava o exemplo "desconto de 8,3%"). Uma casa decimal, **para baixo**, sem o ",0"
    ("8,3%", "10%"): a proposta nunca promete mais desconto do que dá, e 4,96% aparece "4,9%",
    distinto do 5% do PIX. O % exato é o que a conta usa — no valor de cada duração, no "vale o
    maior" com o PIX (4,96% → PIX de 5%) e no BV que acompanha. Se o dono quiser o inteiro ("8%"),
    é texto, e muda só a frase.
40. **O desconto bilateral, por dentro** (Q8 = B). O valor final digitado é o de **uma** duração
    (a opção B: "fechar as 2 horas por R$ 2.200"), e as outras recebem o mesmo %. O servidor
    guarda o que a comercial digitou (`desconto_valor` e `desconto_duracao` no snapshot) e o %
    exato; a duração digitada sai com o valor exato, as outras ao centavo. É o valor do total da
    proposta (toda forma de pagamento), não o do PIX: o PIX segue "vale o maior" sobre ele (D4).
    Com dias adicionais, o valor digitado é o do pedido inteiro naquela duração (como o
    "Personalizar", premissa 7).
41. **A ordem da conta, onde a resposta da Q7 não fala.** (a) **Acréscimo em % que não é BV**
    ("Outro" em %, 24 linhas no espelho) continua sobre a base, como hoje — a resposta fala do BV sobre
    tudo, não dos outros percentuais entre si. (b) **Mais de uma linha de BV**: cada uma sobre o
    mesmo número (base + acréscimos manuais), sem uma ver a outra. _(quarta rodada, Q9 = B)_ Vale
    também para o BV em reais: ele não entra na base do BV em % (premissa 44). (c) **O transporte fora de SP
    na duração extra** continua na régua linear, como hoje: a resposta ("nenhuma das três") fala
    do acréscimo digitado à mão e do BV, não do transporte que a calculadora soma sozinha, e a
    opção C, que o fazia entrar uma vez, não foi a escolhida — 27 dos 107 orçamentos de duração
    extra. As três ficam **como hoje** (nenhum preço muda por elas), por isso são premissa e não
    pergunta. _(conferência de 13/10, no espelho pelo `sql_ro.py`)_ Quanto pesam: (a) **1**
    orçamento tem "Outro" em % e "Outro" em R$ juntos, e **nenhum** tem BV em % junto de outro
    acréscimo em % (ali o BV já vê tudo, pelo passo 3); (b) **nenhum** orçamento tem mais de uma
    linha de BV. Se o dono discordar de alguma, é uma linha da conta.
42. **O "Outra (h)" do Novo evento segue a mesma conta.** Hoje, para uma duração que não é a
    extra do orçamento, a tela faz `total de 4h ÷ 4 × horas` no navegador
    (`EventCreatePage.tsx:295-307`), o que multiplicaria de novo o acréscimo em R$ e o BV que o
    dono mandou entrar uma vez. A conta passa a ser uma função só no servidor (`quote_ops.py`),
    a partir da `base_4h` congelada no `quote` e dos acréscimos, da nota e do desconto do
    snapshot — nunca a tabela de preços de hoje (020) —, e o prefill entrega o resultado de 5 a
    12 horas (`extra_por_horas`; cobre todas as durações extras do espelho menos 3 — duas de 18h
    e uma de 46h, que ficam na régua editável). Orçamento salvo antes (sem `base_4h`) fica com a
    régua de hoje, que é a conta com que foi cotado. A mesma função dá à 3a o BV cheio de uma
    duração que não está no orçamento (seção 9). Não muda o vínculo posterior (273), que não
    aplica valor acima de 4h (`orcamento_evento_ops.py:293-296`). _(quarta rodada, Q9 = B)_ O BV
    em reais entra uma vez em toda duração que a função devolve; o BV cheio que ela dá à 3a, para
    essa linha, é o valor digitado.

_Premissas 43 e 44 — acrescentadas ao aplicar a quarta rodada de 13/10/2026 (Q5 = A e Q9 = B):
como o desenho cumpre as respostas, sem regra nova._

43. **O dia "sem transporte" é o deslocamento por conta da contratante (262), por dia.** O dono
    respondeu a Q5 = A e lembrou: "costuma ser raro ser fora de SP e não cobrar transporte. A não
    ser que o transporte seja pago pela cliente." A conta que a A pede já existe, para o pedido
    inteiro: `aplicar_deslocamento_cliente` (`transport.py:37`). Em vez de um "transporte: não"
    novo, o dia ganha a mesma chave do pedido (`deslocamento_responsavel`, ausente = a do pedido)
    e passa pelo mesmo trecho: conta, prefill, carrinho do motorista e os rótulos do seletor
    ("por conta da Manto" / "por conta da contratante"). O que é novo é só **texto**: o bloco do
    dia cujo deslocamento difere do pedido ganha a linha "_O deslocamento deste dia é por conta da
    contratante._" (ou "… da Manto Produções."), e a frase do pedido continua a da 262 — as frases
    da 262 foram ditadas pelo dono (26/08); se ele quiser outra, é texto, e entra no clarify junto
    da premissa 38. Dia "por conta da Manto" num pedido "da contratante" fica possível (a chave
    aceita os dois valores), sem caso conhecido.
44. **O BV em reais, por dentro** (Q9 = B). (a) **Onde entra**: no passo do BV (3b), depois dos
    acréscimos manuais e antes da nota, inteiro, uma vez por coluna — não junto dos acréscimos
    manuais de 3a, onde seria base do BV em % (um BV sobre outro, o que a premissa 41b recusa).
    Com um BV só no orçamento — todos os do espelho — dá o mesmo preço nos dois lugares. (b) **A
    linha nasce em %**: linha nova cujo tipo é BV e troca de tipo para BV marcam o "%"; desmarcar
    é o BV em reais; a linha gravada abre como foi gravada (o "Recalcular" dos 2 antigos reabre em
    reais, R$ 10). É padrão de tela; nenhum valor muda por ele. (c) **No evento**: a 3a leva o BV
    em reais como leva o em % — o cheio do `valores_brl`, na proporção da venda pela
    `bv_que_acompanha` —, e o BV em reais lançado à mão na aba Comercial (3a-Q7 = B) ~~acompanha a
    venda que muda depois pela mesma função (B10 de lá)~~ _(conferência da quarta rodada)_ entra
    como digitado; se acompanha a venda que muda depois (B10 de lá) é a **3a-Q8** ~~, aberta~~ —
    _sexta rodada_: **A**, acompanha, para baixo e para cima, enquanto a pagar —; nada daqui muda
    em nenhuma resposta (a calculadora não grava evento).

## 9. Dependências e encavalamento

**Sobe junto, e depois de: 3a (BV do orçamento chega ao evento, 099b).** É o encavalamento de
verdade — os mesmos arquivos e a mesma conta:

- `EventCreatePage.tsx` — a 3a mexe no prefill e no `acrescimos: []` (`:200-226`, `:432`); este
  item mexe no mesmo efeito (bruto ≠ venda) e acrescenta o card e a fase 2 dos dias.
- `app/calendar/orcamento_evento_ops.py` — a 3a põe ali a função "o que o orçamento somou" e
  troca `_criar_acrescimos_do_orcamento` por uma que grava em reais; este item mexe em
  `aplicar_valores_do_orcamento` e `resumo_do_orcamento`, no mesmo arquivo.
- `app/calendar/routes.py` — a 3a mexe em `_build_orcamento_prefill` (chave nova, `:3183-3201`),
  em `_create_event_row` e tira `_criar_acrescimos_do_orcamento` (`:3273-3305`); este item mexe no
  mesmo `_build_orcamento_prefill` (e não toca `_create_event_row`: premissa 24). Idem
  `lib/eventCreate.ts` (`OrcamentoPrefill`) e `resumo_do_orcamento` (a 3a põe a chave `bv`).
- `app/orcamento/quote_ops.py` — a 3a grava `valores_brl` em cada linha de
  `snapshot["acrescimos"]`; este item muda a base desses valores (acréscimo em % passa a incidir
  sobre a soma dos dias) e **tem de manter `valores_brl` certo** — é a chave que a 3a lê para não
  adivinhar a conta.
- A conta inversa da 3a (orçamentos antigos) lê `total_Nh` e, acima de 4h, `total_4h ÷ 4 ×
  horas`. Orçamento antigo não tem desconto nem dias, então ela continua valendo; mas para
  orçamento **novo** com dia de duração fixa — e, pela Q7 (13/10), com **qualquer** duração
  extra que tenha acréscimo —, "÷ 4 × horas" não vale mais: a 3a tem de ler `valores_brl` e os
  totais congelados, e, para uma duração que não está no orçamento, a função da premissa 42 (a
  mesma do "Outra (h)" do Novo evento). Combinar no plan das duas.
- _(terceira rodada de 13/10 — Q7)_ **A base do BV muda.** O plano 3a descreve, na seção 2, que
  "o % incide sobre o total antes dos acréscimos, e os acréscimos não se compõem entre si" e que
  isso "é a D2". O dono respondeu aqui que "o BV é calculado em cima de tudo isso" — sobre o
  valor **com** os acréscimos manuais, antes da nota. Para o 3a: (a) o `valores_brl` que a 3a lê
  passa a ser esse número (o BV cheio já sobre tudo), escrito por este item; (b) a conta
  inversa da 3a para orçamento salvo antes do deploy continua certa para eles, porque foram
  cotados pela regra velha (nada é retroativo, 3a-Q4 = A); (c) a premissa 7 de lá ("o BV fixo em
  reais segue a régua da duração extra: R$ 100 em 6h = R$ 150") deixa de valer — o BV não se
  multiplica pelas horas; se o BV em reais continua existindo é a **Q9** daqui; (d) o BV em %
  lançado à mão no evento (3a-Q5 = B, "sobre o preço antes do BV e da nota") — se esse "preço"
  inclui os outros acréscimos do evento, como agora no orçamento, o 3a confere e diz. A função
  do BV que acompanha (`bv_que_acompanha`, passo 6a) **não muda**: continua BV cheio × venda ÷
  bruto; muda só o BV cheio que entra nela.
- _(quarta rodada de 13/10 — Q9 = B e 3a-Q7 = B)_ **O BV em reais, nas duas telas.** Aqui (Q9 =
  B) ele continua: entra uma vez no passo do BV, fora da base do em %, e o `valores_brl` da linha
  é o valor digitado em toda coluna — a 3a o lê como lê o em % (B1 de lá, que já diz isso) e o
  grava na proporção da venda pela mesma `bv_que_acompanha`. No evento (3a-Q7 = B) o BV lançado à
  mão aceita reais e %; o em reais entra como digitado, fica fora da base do em % (B6 de lá, a
  mesma regra da premissa 41b daqui) e ~~acompanha a venda que muda depois (B10 de lá)~~
  _(conferência da quarta rodada)_ se acompanha a venda que muda depois (B10 de lá) é a
  **3a-Q8** ~~, aberta~~ (a 3a-Q7 não disse; o BV do orçamento acompanha pela 3a-Q1) —
  _sexta rodada_: respondida **A**, acompanha, como o daqui e o do orçamento. O (c)
  acima fica respondido: o BV em reais existe e não escala com as horas; o (d) a 3a já conferiu
  (B6, terceira rodada de lá). A função do BV proporcional continua **uma só**, criada na 3a e
  reusada aqui, sem distinguir % de reais.
- **O BV com desconto é a 3a-Q1, respondida em 06/10: B** (premissa 25). O contrato entre as
  duas: (a) `valores_brl` continua sendo o BV **cheio**, por coluna e já somado sobre os dias
  (premissa 34); (b) o BV que acompanha sai de **uma** função, em `quote_ops.py` (passo 6a),
  que a calculadora usa com o total e o PIX e a gravação da 3a usa com a venda salva; (c) o
  denominador é **`bruto_Nh` do orçamento** quando existe e `total_Nh` só no orçamento sem a
  chave — nunca o `sale_value_gross` do evento, que o bundle antigo em aba aberta e o gêmeo
  Jinja gravam igual à venda (seções 4.3 e 4.6) e daria razão 1. A
  armadilha: depois deste item `total_Nh` já vem com desconto, e a 3a que dividir a venda por
  `total_Nh` acha razão 1 — o desconto não encolhe o BV (cenário 43). Se a 3a subir **antes**
  deste item, sem `bruto_*` no mundo, a razão dela é venda ÷ total (os dois são o cheio): o
  mesmo resultado. Combinar no plan das duas quem cria a função (quem subir primeiro).
- _(respostas de 06/10)_ **O que mais da 3a encosta aqui.** A regra nova "evento com BV exige o
  PIX de quem recebe" vale para o 1º dia (é ele que tem venda e BV): se a criação for recusada
  por falta do PIX, a fase 2 dos dias não começa — o mesmo que qualquer falha do 1º dia. O dia
  adicional nasce sem venda e sem BV, e não pede PIX. A 3a-Q2 = A (venda digitada sem vir do
  orçamento: alerta, não BV automático) não muda o vínculo da 273 daqui
  (`aplicar_valores_do_orcamento`, só em evento sem venda). Se o alerta da 3a-Q2 mostrar um
  valor de BV, num orçamento com desconto é o que acompanha (`bv_Nh`), não o cheio. A venda que
  muda **depois** de o BV nascer (o PIX à vista digitado pela comercial na edição — sem botão,
  Q2 = C, 13/10 —, um desconto dado depois, uma hora a mais): o BV ainda não pago acompanha na
  mesma proporção (B10 da 3a, pela 3a-Q1 = B; a 3a-Q6 que perguntava isso saiu na conferência de
  06/10), e o pago não muda. O BV que acompanha sai da função da 3a; este item não regrava BV
  por conta própria (seção 4.3). _(13/10)_ O plano 3a cita, na seção 9 dele, o "Aplicar PIX à
  vista" na edição do evento: o botão não existe mais (Q2 = C); a B10 vale para a venda digitada.
- Ordem: 3a primeiro (é pequena e conserta dinheiro que já está errado); este item por cima, na
  mesma noite, com o verify cruzado da seção 6.

_(Costura de 13/10)_ **1e (comissão que acompanha a venda depois do repasse — 1b-Q12 = B; plano
`1e-comissao-acompanha-a-venda.md`)** — o desconto é uma das portas por onde a venda viva muda
depois de a comissão ter sido paga (o PIX à vista digitado depois, Q2 = C; um desconto dado depois
no evento): pela 1e, a venda que **sobe** depois do repasse paga a diferença no próximo repasse, e
a que **desce** — o caso típico do desconto — não desconta. A 1e sobe **depois da noite do
desconto** (restrição 23 do `ENCAVALAMENTO.md`; noite própria entre a 4 e a 5 da ordem A) e
alcança esta porta pela sincronização da aba Comercial e do orçamento aplicado, sem código aqui;
o caso fica no verify **dela** (cenário 12, com o desconto). A noite dos dias (6) vem depois da
1e e só cria dias de grupo — o agrupamento é coberto lá (cenário 25). Nada muda neste plano. O
**hotfix da taxa e do vendedor** que a 1e registrou (Nível 2, antes da 1e) não toca a
calculadora nem o prefill.

**2b (EducaManto: tipo + equipe do musical)** — três pontos de contato: (a) `calculate_quote` é
chamado pela contratação Manto do EducaManto (protegido na seção 4.1); (b) `EventCreatePage.tsx`
ganha na 2b os parâmetros do orçamento EducaManto e o cartão "Equipe do musical"; (c) a **2b-Q1**
pergunta se o EducaManto de vários dias cria um dia por vez ou todos de uma vez, e aponta para
este item como dono do mecanismo (_sexta rodada_: respondida **B**, todos de uma vez — ver o
bloco logo abaixo, que muda quem constrói). O desenho daqui é "um dia por chamada, já agrupado e sem valor":
a função que cria o dia do grupo deve nascer **sem saber de qual orçamento veio** (recebe data,
horário, cachês e o principal), para a 2b chamá-la com a equipe do musical. Quem subir depois
reusa; o grupo 1321 (EducaManto, três datas) é o caso real. **Ninguém conta a ponta do
EducaManto:** a 2b (Q1 = A, recomendada lá) diz que "o lote chega com o 3b, para os dois
orçamentos", mas o endpoint daqui lê `dias_adicionais` do orçamento da **calculadora**
(`orcamento_history`); o orçamento EducaManto mora em outra tabela (`educamanto_quotes`) e tem
os dias dele (`d1`, `d2`). Ligar o lote à página do EducaManto não está nas ~106 tarefas daqui nem
nas da 2b — entra no plan de quem subir depois, como tarefa a mais.

_(13/10, sexta rodada — **2b-Q1 = B**: "Nascem juntos, agrupados automaticamente.")_ O dono
escolheu, para o EducaManto, **todos os dias de uma vez**, já agrupados, venda no 1º dia, equipe
em todos — e a opção dizia: "Antecipa para o 2b o mecanismo da D5 — o 2b fica maior e o 3b passa a
depender dele". Isso muda **quem constrói e quem reusa** (a regra de negócio daqui não muda: a
calculadora comum continua criando os dias pelo card e pela fase 2 do Novo evento). O que é
**comum** aos dois (a peça que nasce uma vez só, sem saber de qual orçamento veio): criar o dia do
grupo — `insert_event` no Google com a trava de ambiente (XIV), `_create_event_core` sem venda e
sem orçamento, as vagas de uma lista dada (no 3b, os personagens do sub-snapshot; na 2b, a equipe
do musical), `validar_agrupamento` antes do insert, `agrupar` com a comissão injetada, a guarda
contra o clique duplo (o advisory lock), as recusas 409 (principal satélite, cancelado, "Sumiu do
Google", ENSAIO, dia que já existe) e os estados de "falhou, tentar de novo". O que é **só
daqui** (a ponta da calculadora): `dias_adicionais` no núcleo (P2 inteira), a leitura do dia
pelo índice no orçamento (`dia`), o sub-snapshot (cachês, `has_show` → tipo do dia, fora de SP e
km do dia, deslocamento da 262), o motorista do dia, a premissa 28, o card do Novo evento com os
dias do orçamento comum e "Dias deste orçamento" na aba Comercial. Duas ordens possíveis — a
escolha é do `ENCAVALAMENTO.md`, não deste plano nem da 2b:

- **A letra da opção (a 2b constrói)**: a 2b sobe **antes** da noite dos dias e cria a peça
  comum; a noite dos dias a reusa e acrescenta só a ponta da calculadora, e passa a depender da
  **2b em produção**, além da 1b. Na ordem A de hoje (noite 6 = dias, noite 7 = 2b) isso inverte as
  duas noites. Aqui saem ~7 tarefas da P3 (a peça comum, seção 10) e os cenários dela continuam no
  verify daqui como regressão pelo endpoint da calculadora.
- **A ordem de hoje (a 3b constrói)**: a noite dos dias vem antes e cria a peça comum, como o
  desenho já dizia ("quem subir depois reusa"); a 2b reusa e acrescenta a ponta do EducaManto. Os
  ~106 daqui ficam; a "antecipação" da opção B não acontece, e é a 2b que passa a depender da
  noite dos dias em produção.

_(Costura de 13/10, sexta rodada.)_ **Fica a ordem de hoje** — a 2b a adotou (premissa 35 de
lá) e o `ENCAVALAMENTO.md` a mantém na variante A, a recomendada: noite 6 = dias daqui, que
constrói a peça comum; noite 7 = 2b, que reusa e acrescenta a ponta do EducaManto (seção 4.2, a
ponta `educamanto` no corpo do endpoint). Para o dono nada muda — a comercial cria todos os dias do musical num clique, como pediu
—; a "antecipação" da letra da opção B não acontece; esta noite não ganha dependência nova, e o
tamanho daqui é **~106**. O "Criar este dia" e a lista "Dias deste orçamento" da aba Comercial
também servem ao principal do musical, com os dias da **página** (a 2b liga). Se a ordem mudar
(variantes B e C do mapa), vale a primeira saída acima (~99).

Nas duas, a peça comum é **uma só** (nada de dois "criar dia do grupo"), e a ponta do EducaManto
— ligar o lote às datas da página (`d1`, `d2`) e à equipe do musical por dia — é da 2b, que pela
2b-Q1 = B passa a contá-la (deixa de ser "tarefa a mais de quem subir depois"). _(terceira rodada de
13/10 — Q7)_ Um quarto ponto: a regra do dono para acréscimo e BV muda a contratação Manto do
EducaManto junto, porque a conta é a mesma função (seção 4.1) — o acréscimo em R$ entra uma vez
acima de 4h e o BV em % vê os outros acréscimos; e a **Q9** (BV em reais) vale no mesmo editor
— _(quarta rodada)_ respondida B: a linha do BV nasce em % e o BV em reais entra uma vez lá
também.
Nenhum dos 39 orçamentos EducaManto do espelho tem acréscimo nem duração acima de 4h na
contratação Manto; o verify daqui confere a conta lá (cenário 48d). Se a 2b mexer na contratação
Manto, herda a regra.

**6a (Marketing: canal do cliente)** — ~~toca o snapshot do orçamento, a calculadora e o prefill do
Novo evento: os três arquivos centrais daqui. O plano já manda a 6a depois da onda 3; este item
deixa o padrão (chave opcional no snapshot, neutra quando ausente).~~ _(Costura da nona rodada,
14/10 — 6a-Q2: a calculadora não pergunta o canal.)_ O 6a não toca o snapshot, a calculadora nem
o prefill do orçamento: não há `canal_aquisicao` entre as chaves do snapshot, e o 6a deixa de
depender deste item. Sobra contato só de arquivo no Novo evento (`EventCreatePage.tsx`,
`ValoresBlock.tsx` — o campo de canal ao lado do que esta entrega muda); quem subir depois faz o
rebase. **6b (Desempenho)** — conta
"eventos" e "faturamento" por canal: um pedido de 4 dias é **uma** venda e quatro eventos, três
deles sem valor; a 6b tem de contar pelo principal. _(respostas de 06/10)_ O BV que a 6b soma
como custo do canal parceiro é o do evento, que já acompanha o desconto (3a-Q1 = B) — a 6b lê o
gravado, não recalcula pelo orçamento. _(terceira rodada de 13/10)_ Continua assim: pela Q7 o BV
gravado passa a ser maior quando o orçamento tem outro acréscimo (sobre tudo), e a 6b o soma
como está; o "desconto concedido" do Dashboard segue `bruto − venda`, com o PIX digitado pela
comercial dentro (Q2 = C) — se a 6b separar "desconto negociado" de "PIX", só o orçamento sabe
(`desconto_pct`), o evento não.

**1b (dinheiro do cancelamento)** — dois arquivos em comum, em funções diferentes:
`app/calendar/orcamento_evento_ops.py` (lá, `set_event_orcamento` recusa cancelado; aqui,
`aplicar_valores_do_orcamento` e `resumo_do_orcamento`) e `app/api/agenda_write.py`. Dois
efeitos: (a) a comissão do retido lê `sale_value`, que passa a nascer com desconto — o desconto é
a quarta porta da comissão, e o verify cruzado das ondas 1–3 cobre; (b) hoje cancelar o principal
de um grupo exige desagrupar antes (`cancel_ops.py:289-292`).

_(reescrito pelas respostas de 06/10/2026)_ O dono respondeu a **1b-Q1 = C**, que responde também
a **Q6** daqui: a venda de vários dias cancela inteira ou só alguns dias, **sem desagrupar**, e
cancelar um dia sozinho aceita devolver parte (a venda diminui; retido e comissão acompanham, e
o BV também — 3a-Q1 e 1b-Q2). Isso é **construído na 1b**; este item só o respeita:

- **Ordem.** A noite dos dias (P2 + P3) sobe **depois da 1b em produção**. Sem ela, cada venda de
  vários dias que este item cria só se cancela soltando os dias — o caminho que o dono recusou.
  A noite do desconto (Preparação + P1) não depende da 1b. Nas três variantes do
  `ENCAVALAMENTO.md` a 1b já vem antes dos dias (na A, noite 2 contra noite 6); a dependência
  fica escrita para o caso de a ordem mudar. _(Sexta rodada)_ Se a 2b construir a peça comum de
  criar o dia do grupo (a letra da 2b-Q1 = B, bloco 2b acima), a noite dos dias depende também da
  2b em produção — e a 2b, por sua vez, já sobe depois da 1b (o musical agrupado se cancela por
  ela).
- **Nada de `cancel_ops.py` aqui**, nem as 10 a 15 tarefas que a B/C traziam para este item.
- **O dia criado aqui é evento comum do grupo** (`group_leader_id`, sem venda, sem orçamento): a
  1b o alcança sem saber de onde veio. O verify daqui chama o cancelamento da 1b sobre ele
  (cenários 27, 34 e 44), não reimplementa.
- **Pontos de encosto**, para o plan das duas: (a) a devolução de um dia não pode virar
  "desconto concedido" (premissa 36) — se a 1b diminuir a venda do principal, o bruto acompanha
  na mesma proporção, ou a 1b grava a redução em outro campo; (b) _(reescrito na segunda rodada
  de 06/10 — 1c-Q4)_ a lista "Dias deste orçamento" **não** mostra o dia cancelado (premissa 35);
  (c) _(segunda rodada de 06/10 — 1b-Q5 = B)_ **o principal pode mudar**: cancelado só o 1º dia,
  o "passar a venda para outro dia" da 1b leva ao próximo dia que fica os 14 campos comerciais,
  os comprovantes, a comissão, o BV, as parcelas, a nota, o contrato, as clientes e o vínculo do
  orçamento; a 3b lê o dia do novo principal pela premissa 28 e, se a coluna existir, a 1b não a
  move (é do dia, não da venda). Nada aqui supõe que o principal é o 1º dia do orçamento — a
  lista, o motorista e a guarda leem o dia do evento (cenário 46). O preço de cada dia não
  alimenta a devolução (premissa 37).
- _(segunda rodada de 06/10)_ **O mês da receita quando a venda passa adiante** — a DRE põe a
  receita e os cachês de todos os dias no mês do principal (premissa 31); se o próximo dia que
  fica cai noutro mês, pela regra de hoje a troca de principal leva a receita junto. A resposta
  ("com os mesmos valores e datas") não fala do mês: a 1b abriu a **1b-Q13** (o mês do novo
  principal ou o do dia cancelado, na DRE e no BV da Planilha) — _(terceira rodada de 13/10)_
  respondida em parte ("a data importante para a comissão segue sendo a data de venda"); o mês
  da receita na DRE é a **1b-Q15**, ~~aberta~~ _(quarta rodada)_ respondida A ("DRE do mês
  novo": a receita vai ao mês do novo 1º dia). A 3b só cria os dias.
- **O ensaio de cada dia SHOW** (premissa 24) é cancelado junto com o dia — na venda inteira e
  no corte de um dia só —, com aviso à equipe de Ensaio e aos artistas já escalados (1c-Q3 = C,
  trabalho da 1b; pela 1b-Q11 = B, o e-mail que já existe aos artistas e o sino à equipe de
  Ensaio) — cenário 44. _(segunda rodada de 06/10; costura de 06/10 — dizia que, no corte só do
  1º dia, o ensaio podia passar ao novo principal, "1b-Q14, aberta": a 1b tirou a pergunta)_ No
  corte só do 1º dia também: o ensaio dele cai com ele e não passa ao novo principal (1b-Q5, "como
  um dia qualquer"; 1c-Q3). _(Costura da sétima rodada, 13/10.)_ Vale até a 2b (noite 7): com a
  2b-Q14 = A e a 2b-Q15 = B, o ensaio que serve também a outro dia ou evento só perde o dia
  cancelado e cai com o último; se o grupo de SHOW é lido como um só é a **2b-Q19**, aberta na 2b
  (recomendada B: não, a equipe liga) — premissa 24. _(Costura da oitava rodada, 13/10: a 2b-Q19
  saiu com regra nova — um ensaio só no grupo vale para todos os dias; vários "marcados e
  associados", cada um os seus. A partir da noite 7, cancelar um dia SHOW derruba só o ensaio que
  era só daquele dia; o único do grupo e os de "todos os dias" continuam para os que ficam, com a
  origem passando ao dia vivo mais cedo. ~~Se marcar já associa é a 2b-Q21, aberta lá.~~ _(Nona
  rodada: a 2b-Q21 saiu C — a tela pergunta "Vale para" ao marcar o segundo.)_ Ensaios de
  grupos de SHOW marcados entre as noites 6 e 7, em grupo com mais de um, ganham "só o dia em que
  foi marcado" na subida da 2b — nada muda para o artista; premissa 43 da 2b.)_
- **1b-Q4** (evento com cachê já pago não se cancela; cancelamento em cima da hora pode gerar
  cachê de multa): cada dia criado aqui é um evento com os seus cachês, e a 1b confere o cachê
  pago **em todos os dias do grupo** — no desenho de lá, cachê pago em qualquer dia recusa
  "cancelar todos os dias" e diz qual. Nada aqui.

**1c (sinalizar e filtrar cancelados)** — a 1c tira o evento cancelado do seletor de grupo, e
`group_ops.validar_agrupamento` passa a recusar cancelado _(costura de 06/10: essa recusa ficou
com a 1b, que sobe antes — seção 9 dos dois planos)_; o endpoint novo daqui recusa principal
cancelado (409) e agrupa por `validar_agrupamento`/`agrupar`. Arquivos em comum:
`app/calendar/group_ops.py` (só se este item precisar do texto de histórico próprio) e
`app/api/agenda_write.py` (funções diferentes). _(segunda rodada de 06/10)_ Com a 1c-Q4 o
cancelado sai de toda tela que não seja a página de Cancelamentos: a lista "Dias deste orçamento"
segue a mesma regra, feita aqui, no `resumo_do_orcamento` (premissa 35) — não depende de código
da 1c, e não ganha "Mostrar cancelados" em resposta nenhuma da confirmação que a 1c abriu sobre o
botão (1c-Q6). _(Costura de 06/10)_ O painel "Grupo comercial", na mesma aba Comercial, também
deixa de mostrar o dia cancelado no principal vivo — pela 1c, no servidor (`satellites[]` sem o
dia cancelado; premissa 22 de lá) —; o dia continua no grupo, no banco, como a 1b precisa. Com a
1c-Q5 = B, o dia criado aqui, depois de cancelado, recusa escalar, convidar e pedido
de figurino novo pela regra da 1c, sem nada daqui (cenário 27b). A 1c sobe antes da noite dos
dias nas três variantes do `ENCAVALAMENTO.md`, mas a noite dos dias não depende dela.

**2a (solicitar cancelamento)** — o pedido em satélite continua aceito; nada a combinar além do
arquivo `app/api/agenda_write.py`, onde os dois acrescentam endpoint.

**4a (aniversariantes)** — a 4a **não pergunta** isso ao dono: assume que cada evento do grupo
confere o aniversariante por si (premissa 11 dela) e deixa para este item copiar do principal "se
o dono quiser" (seção 9 dela). Aqui cada dia é um evento próprio e nada é copiado do principal
além do que vem do orçamento — ou seja, **nenhum dos dois planos copia**; se o dono quiser o
aniversariante nos dias adicionais, é pedido novo. Só colidem em `EventCreatePage.tsx` se a
4a-Q5 for B ou C. **4b (checklist do
coordenador)** e **4c (acessórios)** — cada dia é um evento, com checklist e ficha próprios; sem
arquivo em comum. **1d**, **5a** — nada em comum.

**303 (em produção)** — este item **reaproveita, sem alterar**: evento de grupo nunca é "vazio"
para a trava do sync (`sumico_ops.py:95-104`, `:166-172`), então o dia adicional sem valor não é
apagado se sumir do Google — vira marcado, com faixa e sino; e o endpoint novo recusa criar dia
num principal marcado "Sumiu do Google". `app/api/agenda_write.py` (que a 303 tocou) ganha uma
função nova no fim do bloco de grupo; nenhuma função da 303 muda. A trava
`_suppress_calendar_event_writes` cobre só a devolução ao Google: o verify dubla `insert_event`.

**Migration** — nenhuma; não entra na fila de `down_revision` das outras.
_(crítica de completude, 02/10)_ Vale enquanto a premissa 28 ficar na saída (a). Com a coluna
(saída b), este item ganha uma migration em `calendar_events` e **entra na fila**: a ordem de
`down_revision` se combina com os itens que também têm migration e sobem perto (o 6a tem quatro
colunas, e vem depois deste), e a noite dos dias (P2 + P3) é a que a leva — a do desconto (P1)
continua sem migration nas duas formas de deploy da seção 10. _(segunda rodada de 06/10)_ A
1b-Q5 = B não muda isso: a coluna, se vier, continua sendo uma só e nasce nesta noite; a 1b só
precisa não movê-la quando passa a venda (premissa 28).

## 10. Esteira e tamanho

**Nível 1** (constituição VI): endpoint novo, contrato do `calcular` e do prefill alterados, card
novo em duas telas, e três domínios (orçamento, agenda/grupo, e a função compartilhada com o
EducaManto). Sem migration, salvo a coluna da premissa 28 (decisão do plan).

**Comandos:** `/speckit-specify` (com este arquivo e as respostas da seção 7) → `/speckit-clarify`
→ `/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (gabarito de paridade e verify
**antes** do núcleo) → `/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões →
docs → merge quando o dono pedir.

**Antes do specify:** nenhuma resposta do dono — as duas que mudavam a conta e a proposta saíram
na segunda rodada de 06/10 (Q1 = A: desconto sobre o total; Q4 = A: um total por opção de
duração, sem preço por dia), e a 3a-Q1 (o BV acompanha o desconto: B) e a Q6 (C, pela 1b-Q1: o
cancelamento de vários dias é da 1b) já estavam respondidas. _(terceira rodada de 13/10)_ A Q2,
a Q3, a Q7 e a Q8 também; ~~as duas que restam (Q5 e a Q9, nova) cabem no clarify — a Q9 decide
uma linha do editor de acréscimos, a Q5 só a noite dos dias.~~ _(quarta rodada de 13/10)_ e a Q5
(A) e a Q9 (B): **nenhuma aberta**; o clarify só confere a spec contra as respostas. Falta só a
recontagem em produção da seção 3. _(Sexta rodada)_ E saber, pelo `ENCAVALAMENTO.md`, se a noite
dos dias constrói ou reusa a peça comum de criar o dia do grupo (2b-Q1 = B, seção 9) — muda a P3,
não a regra.

**Três histórias, nesta ordem** (cada uma se verifica sozinha):

| História | O que entrega | Tarefas (estimativa) |
|---|---|---|
| Preparação | gabarito de paridade; extração de `_calcular_dia` sem mudar conta; paridade verde | 8 |
| P1 — Desconto e PIX | `desconto_pct` sobre o total (Q1 = A), bilateral com o valor final de uma duração (Q8 = B), `bruto_*`, `pix_*` no núcleo; o BV que acompanha (`bv_*`, `bv_pix_*`, a função única do passo 6a, a linha da memória e do card Resultado); a ordem da Q7 (acréscimo manual uma vez, BV sobre tudo, `base_4h`, a função da duração acima de 4h e o "Outra (h)" do Novo evento) e o BV em reais da Q9 = B (uma vez, no passo do BV; a linha nascendo em %); mensagem e PDF com as frases da Q3 = A (a quebra apresentação/transporte sobre o bruto, "de/por", o % arredondado, o PIX nos dois casos); calculadora, orçamento gerado e histórico; prefill e vínculo (273) com bruto ≠ venda; sem atalho do PIX (Q2 = C) | 32 (20 + 4 de 06/10 + 1 da segunda rodada + 7 da terceira) |
| P2 — Dias na calculadora | `dias_adicionais` no núcleo (do dia × do pedido); editor de dias; mensagem e PDF com um bloco por dia e um total por opção, sem valor por dia (Q4 = A), PDF com quebra de página, memória por dia; "Recalcular" | 22 |
| P3 — Dias viram eventos | endpoint novo (com trava, tipo do dia, motorista e fora de SP do dia, premissa 28 — que não supõe que o principal é o 1º dia); card e fase 2 no Novo evento; "Dias deste orçamento" na aba Comercial, com os estados (vazio, dia que já existe, 409, dia cancelado fora da lista, principal que mudou) | 24 (16 + 7 da crítica de completude + 1 de 06/10; a segunda rodada troca uma tarefa por outra) |
| Fecho | verify (50 cenários, os de cancelamento chamando a 1b) e verify cruzado com a 3a; telas abertas; PDF aberto; docs 01/02/03/04/05 | 20 (14 + 4 da crítica + 1 de 06/10 + 1 da segunda rodada; os cenários da terceira estão na P1) |

Cerca de **106 tarefas** — tamanho **G** _(era ~99 antes da terceira rodada de 13/10)_: a 302 teve 51 tarefas, a 299 teve 77 e a 303, 148. O
peso está em P2 e P3 (os dias), que atendem ao caso menos frequente (seção 3); P1 é tamanho M e é
o que a equipe usa toda semana. _(Era "cerca de 80" na primeira versão; os dois parágrafos
abaixo dizem de onde veio cada acréscimo.)_

_(crítica de completude, 02/10)_ **A estimativa não contava o que o próprio desenho promete.**
Faltavam, em P3: a trava de ambiente do endpoint (XIV), o `event_type` do dia, o motorista do dia
em `casting_ops.py` (premissas 13 e 27 — estava só como "entra no plan"), o fora de SP do dia
pelo sub-snapshot, a decisão da premissa 28 (com a coluna: modelo, migration e leitura nos quatro
pontos) e os estados da tela (vazio, dia que já existe, repetição que volta 409) — de 16 para
cerca de **23**. No Fecho: o verify passa de 28 para **42 cenários**, a tela da fase 2 se confere
com respostas simuladas, e os trechos de `docs/04` e `docs/05` — de 14 para cerca de **18**.
Total: **cerca de 90 tarefas**, ainda G. Nos dois deploys: a noite do desconto (Preparação + P1 +
a parte dela do Fecho) fica em ~35 tarefas e sem migration; a dos dias, em ~55, e é ela que leva
a coluna se a premissa 28 for (b).

_(respostas de 06/10/2026)_ **A Q6 saiu C, pela 1b-Q1, e não soma aqui**: as 10 a 15 tarefas do
cancelamento de vários dias ficam na 1b, que o constrói. A 3a-Q1 = B soma cerca de **4** à P1 (o
BV que acompanha: chaves, função única, memória e card, e o cenário 43); o respeito ao
cancelamento da 1b soma cerca de **2** à noite dos dias (o estado "dia cancelado" na lista e os
cenários 27 reescrito e 44). Total: **cerca de 97 tarefas**, ainda G — ~40 na noite do desconto
e ~57 na dos dias. A noite dos dias passa a ter uma dependência: **a 1b em produção** (seção 9).

_(segunda rodada de 06/10/2026)_ **A Q1 = A e a Q4 = A eram as recomendadas**, e as estimativas
já as supunham; o que soma é o que o desenho não dizia. Na **noite do desconto**, +1: a quebra
"Apresentação / Logística e Transporte" da mensagem deixa de ser `total − transporte` (que
jogaria o desconto inteiro na apresentação) e sai do bruto ou, se a Q3 for B, das duas parcelas
com o desconto, com o cenário 45 _(13/10: a Q3 saiu A — sai do bruto)_. Na **noite dos dias**, +1
líquido: a premissa 28 passa a cobrir o principal que deixa de ser o 1º dia (1b-Q5 = B) — a
lista, o motorista e a guarda leem o dia do evento —, com o cenário 46 (+2); e o dia cancelado
sai da lista em vez de aparecer com "Criar este dia" pedindo confirmação (1c-Q4), o que tira o
diálogo de confirmação (−1). A 1c-Q5 = B não soma (a recusa é da 1c; o cenário 27b só a
confere). Total: **cerca de 99 tarefas**, ainda G — ~41 na noite do desconto e ~58 na dos dias.
Sem migration nova; a dependência da noite dos dias continua só a 1b em produção.

_(terceira rodada de 13/10/2026)_ **Tudo cai na noite do desconto; a dos dias não muda.** A Q8 =
B soma **+4** (a estimativa da crítica de 02/10 para a B: contrato, passo 6 bilateral, bloco da
calculadora com os dois campos, "Recalcular" e o cenário 47). A Q7 soma **+3** (os passos 3 e 4
com a ordem do dono e as exceções da paridade, cenários 1 e 48; a `base_4h` com a função da
duração acima de 4h e o "Outra (h)" do Novo evento, premissa 42 e cenário 49; a frase da ajuda
já estava contada). A Q9, pela recomendada (A), soma **+1** (a linha do BV no editor, a recusa
no servidor e o cenário 50). A Q2 = C tira **−1** (o botão do PIX, a chave do 5 no prefill e a
mexida no `ValoresBlock`). A Q3 = A era a recomendada e já estava contada. Saldo **+7** →
**cerca de 106 tarefas** (a tabela soma 8 + 32 + 22 + 24 + 20), ainda G — **~48 na noite do
desconto** e **~58 na dos dias**. Sem migration nova.

_(quarta rodada de 13/10/2026)_ **Tamanho igual: ~106 tarefas.** A Q9 saiu B, não a A
recomendada, e custa o mesmo **+1** que a A estava contada: em vez da recusa no servidor e da
caixinha "R$" tirada, o BV em reais no passo do BV (uma linha da conta), a linha do BV nascendo em
% no editor, e o cenário 50 reescrito. A Q5 = A era a recomendada e já estava contada; reaproveitar
a 262 por dia (premissa 43) troca o "transporte: não" novo pela conta que já existe — não soma
(a linha do dia na mensagem cabe na tarefa da mensagem por dia, P2). Continua **~48 na noite do
desconto** e **~58 na dos dias**; verify com **50 cenários** (7 e 50 reescritos, nenhum novo).

_(sexta rodada de 13/10/2026 — 2b-Q1 = B)_ **A noite do desconto não muda (~48); a dos dias
depende de quem constrói a peça comum de criar o dia do grupo** (seção 9, bloco 2b). Se a **2b
subir antes** e a construir — a letra da opção que o dono escolheu ("antecipa para o 2b o
mecanismo da D5 — o 2b fica maior e o 3b passa a depender dele") —, saem da P3 daqui **~7**: o
núcleo de criação sem venda com as vagas de uma lista dada, a trava de ambiente, o lock contra o
clique duplo, a validação antes do insert e o `agrupar` com a comissão injetada, as recusas 409 e
os estados de "falhou, tentar de novo" (a P3 vai de 24 a ~17; ficam o endpoint da calculadora
como casca — índice `dia`, sub-snapshot, tipo pelo `has_show`, fora de SP e km, motorista,
premissa 28 —, o card, a fase 2 e "Dias deste orçamento"): **~51 na noite dos dias, ~99 no
todo**; os 50 cenários ficam (os da peça comum viram regressão pelo endpoint daqui). Se a
**noite dos dias vier antes**, como na ordem A de hoje, a peça é daqui e o total fica **~106**. A
escolha é do `ENCAVALAMENTO.md`; este plano não decide pela 2b (a 2b conta lá o que construir).
_(Costura da sexta rodada: o mapa mantém a ordem A e a 2b reusa — **~106**, ~48 + ~58.)_

**Agrupamento de deploy sugerido.** O plano pede a onda 3 num deploy só, à noite, com a 3a. Duas
formas de cumprir, para o dono escolher a ordem no `ENCAVALAMENTO.md`:

- **Um deploy**: 3a + este item inteiro, na mesma noite — que só pode ser depois da 1b em
  produção, por causa dos dias. Um verify cruzado, uma janela de 502.
- **Dois deploys**: 3a + P1 (desconto e PIX) numa noite; P2 + P3 (dias) noutra, depois da 1b em
  produção. O dinheiro do desconto chega antes, e um defeito nos dias não obriga a reverter o
  desconto — o mesmo argumento que dividiu a 303 em três (D34). A D5 continua sendo "agora": é
  ordem dentro da onda, não adiamento.

Em qualquer das duas: push a partir das ~19h, com a calculadora fechada pela equipe (ela dispara
request a cada tecla e é a primeira a mostrar o 502 da troca de container); backend e frontend
podem subir em qualquer ordem, porque toda chave nova é opcional; sonda por um endpoint `/api/`
devolvendo JSON, e um orçamento de verdade calculado na produção logo depois.

**Migrations:** nenhuma. **Scripts para o dono rodar no Shell do Render:** nenhum — nada é
retroativo; orçamento salvo antes continua como foi cotado (020).

_(crítica de completude, 02/10)_ **"Nenhuma" depende da premissa 28.** Com a coluna: uma
migration (nome provisório `add_orcamento_dia_to_calendar_events`), escrita à mão, só
`add_column` anulável — reversível, sem backfill, sem script no Shell do Render, aplicada pelo
`flask db upgrade` do `startCommand` (que não muda). Não é destrutiva: dispensa o ensaio em banco
descartável, mas roda no `manto_local` antes do push. **No deploy** (uma ou duas noites): o
backend novo com o bundle antigo aceita tudo (chaves ausentes = hoje); o bundle novo com o
backend antigo recebe **404** em `POST …/dias-adicionais` durante a troca — a fase 2 mostra o
dia como "falhou, tentar de novo", e o 1º dia já foi criado. Sonda depois do push, sem sessão e
sem criar nada: `POST /api/events/1/dias-adicionais` responde **404** em JSON no backend antigo
(rota inexistente, `app/__init__.py:862-865`) e **401** no novo.

## 11. Conferência

### Conferência de código — 02/10/2026

_Refutador de código. Base: `main` em `f6ad283`, lida no disco (os arquivos citados não têm
alteração pendente em relação ao HEAD — conferido por `git status`)._

**Conferido e de pé (seção 2, arquivo por arquivo).** `quote_ops.py` inteiro (ordem da conta e
todas as faixas de linha, duração extra, PIX, personalizado, snapshot, `save_quote_history`,
`legacy_quote`, `quote_for_entry`); `pdf.py` (re-deriva o texto, `0.95` próprio, sem PIX da duração
extra, uma página); `models.py:271-273`, `:322`, `:324`, `:1530-1553`; `orcamento_write.py:57-70`
(não recalcula); `orcamento_read.py:43-46`, `:198-205`; `educamanto/quote_ops.py:109-156` e
`pricing_ops.py:29`, `:357-361`, `:364-374`; `OrcamentoCalculadoraPage.tsx` (`:40`, `:84-108`,
`:123-143`, `:183-209`, `:299-313`, `:562-571`, `:672-703`); `lib/orcamento.ts` (`:83-114`,
`:134-139`, `:141-171`, `:345-365`); `OrcamentoResultadoPage.tsx:37-51`, `:199`, `:205`;
`routes.py` (`:2782`, `:3124-3201`, `:3258-3262`, `:3273-3305`, `:3322`, `:3688-3793`, `:3939`);
`agenda.py:182-194`; `agenda_write.py` (`:99`, `:863-889`, `:1256-1263`, `:1307-1317`,
`:2226-2289`); `orcamento_evento_ops.py` (`:96-99`, `:275-313`, `:318-325`, `:392-394`);
`group_ops.py` inteiro; `cobranca_ops.py` (`:1-18`, `:217-243`, `:301-324`, `:403-430`);
`comissoes_ops.py:615-620`, `:656-686`; `vendas_ops.py:270-276`; `financeiro_read.py:374-376`,
`:394-399`; `cancel_ops.py:289-292`; `sumico_ops.py:95-104`, `:166-172`; `casting_ops.py:372-377`;
`transport.py:37-54`; `event_ops.py:78-81`, `:385`; `EventCreatePage.tsx` (`:200-226`,
`:280-308`, `:310-370`, `:432`, `:735-760`); `ValoresBlock.tsx:64`, `:131-180`;
`ComercialSection.tsx:517-625`, `:823-869`; `App.tsx:98`; `docs/02:1748`, `:2031-2033`;
`specs/236` (decisão 5 de 14/08 e FR-007); as citações do `PLANO_BACKLOG_SETEMBRO.md` (linha da
onda, D2–D5, D34, premissa da D5, "Por que essa ordem", riscos) batem palavra por palavra; as
perguntas irmãs citadas existem com esse número (3a-Q1, 2b-Q1, 4a-Q5).

**Números da seção 3 — todos reproduzidos** pelo atalho de leitura no espelho: 2.484 / 1.773 /
711; 392–533 por mês; 107 de duração extra (27 fora de SP, 46 com nota, 13 com acréscimo, 8 com
fixo, 0 com BV fixo) e a distribuição por horas; 177 com acréscimo, 35 com BV, os seis tipos;
233 vendas, 75 com desconto, R$ 23.323,68, 6,0%; as faixas (53 / 15 / 5 / 2) e a divisão dos 53;
89 à vista, 53 e 36; 72 de 74; 7 grupos, 22 satélites (20 do Google, 2 da plataforma), 4 de
vários dias, 6 com nome, 1 com orçamento; 170 eventos de orçamento, 9 com duração extra, 8 acima
de 4h30; 815 fora de SP e 6 personalizados (seção 6).

**(retomado em 02/10)** — o revisor anterior foi cortado depois dos dois parágrafos acima, sem
registrar correções. Não refiz o que ele listou; conferi o que ficou fora da lista dele e os
passos 5 e 6. O que segue é gravado conforme sai.

**Refutado e corrigido no lugar**

1. Seção 2, ensaio do SHOW — dizia "a troca de tipo/edição reimpõe (`event_ops.py:423-428`,
   `:988-989`)" → só a troca de tipo **para** SHOW religa (`_entrar_em_show`); a edição sem troca
   grava o que a tela mandar (`event_ops.py:941`, `:194`), e quem religa é o sync
   (`routes.py:2289-2296`, conferido: roda em toda rodada, para todo evento SHOW com o flag
   desligado, e manda o e-mail de novo).
2. Seção 5 — dizia `lib/eventDetail.ts` (tipo do `venda.orcamento`) → o tipo é `OrcamentoResumo`,
   em `lib/agenda.ts:194` (`venda.orcamento` na `:473`); `eventDetail.ts` não fala em orçamento.
3. Seção 10 — dizia "a 299 teve 80 [tarefas]" → **77** (`specs/299-sem-valor-cobrancas/tasks.md`
   vai de T001 a T077; o 80 contava três linhas de link do cabeçalho que começam com `- [`). A 302
   (51) e a 303 (148) batem. Não muda o tamanho G.
4. Seção 2, abertura — dizia que a 303 "tocou" seis arquivos e "nenhuma das telas citadas" → a
   lista estava curta: ela tocou também `app/api/agenda_read.py`, `app/constants.py` e
   `lib/agenda.ts`, que este plano cita ou vai tocar (39 arquivos no `git diff --stat`). As linhas
   citadas desses três foram reabertas e batem (`constants.py:37`, `agenda.ts:194`).
5. Seção 2, coordenadores — dizia que a quantidade "zera no 'só DJ'" → o piso cai para 0, mas o
   `or 1` da `quote_ops.py:75` e o mínimo padrão 1 da `:84` devolvem 1; nenhum dos 2.484
   snapshots do espelho tem 0. O dia adicional "só DJ" herda um coordenador, como hoje.
6. Seção 9, 4a — dizia "a 4a pergunta se o aniversariante conferido acompanha os dias adicionais"
   → a 4a não pergunta: assume "cada dia confere por si" (premissa 11 dela) e empurra a cópia
   para cá "se o dono quiser". Nenhum dos dois planos copia. Fica para o revisor de negócio
   dizer se isso merece pergunta (lá ou aqui).
7. Seção 9, 1b / 1c / 2a — dizia "sem arquivo em comum" (1b e 1c) → há: a 1b toca
   `orcamento_evento_ops.py` e `agenda_write.py`; a 1c toca `group_ops.validar_agrupamento` e
   `agenda_write.py`; a 2a acrescenta endpoint em `agenda_write.py`. Funções diferentes, mesmo
   arquivo. E "a 1b decide se o diálogo explica" → virou a **1b-Q1** (plano 1b, revisão de
   02/10): com a resposta A, o "cancelar todos os dias juntos" e o "cancelar um dia só com
   devolução" voltam como pergunta junto deste item — escopo que este plano não conta.

**Faltava e acrescentei (curto, na seção certa)**

- 4.1 — a contratação Manto do EducaManto manda `acrescimos` e duração acima de 4h: a resposta da
  Q7 (B ou C) muda também o preço dela. **Mexe na base da Q7** (a pergunta não cita o EducaManto).
- 4.1 — as chaves de transporte (`km_ida`, `num_colaboradores`…) são do pedido, não do dia.
- 4.2 — o endpoint novo tem de montar `characters` no servidor (sem isso o dia nasce só com as
  vagas de apoio), passar a `duracao` do dia (ausente vira 1h) e dizer o que o `transport_value`
  do prefill soma.
- 5 — `routes.py` não fica em "só o prefill" se a Q8 for A ou C: a regra "SHOW sempre pede
  ensaio" mora em `_create_event_row` **e** no sync, que religa a cada rodada. **Mexe na base da
  Q8**: as opções A e C exigem uma exceção dentro do sync (área da 303); a B não toca em nada.
- 6 — o verify dubla também o Geocoding e o Maps (a criação lê o Google sem trava).
- 8.20 — a re-derivação do `total_custom` fica como reserva: 12 dos 107 orçamentos de duração
  extra não têm `result_snapshot`.
- 2 — comissão de evento EducaManto: a base é o lucro (venda − BV − cachês do grupo), não a venda.
- 4.2 — `agrupar` pede `actor_name`, `agora` e `sincronizar_comissao`; `group_name` preenchido
  sobrescreve o nome do grupo (a premissa 15 só vale passando `None`); validar antes do Google.
- 5 — a lista do histórico devolve até 300 linhas e hoje não abre JSON: medir o custo dos selos.
- 8.13 — o "zero deliberado" do carrinho de transporte (a cliente leva o elenco / dia sem
  transporte) não alcança o dia adicional, que não aponta para o orçamento: o segundo degrau
  oferece km × 2 × tarifa. É dinheiro, não só dívida; a saída técnica está na premissa. **Encosta
  na Q6** (o "sem transporte" por dia): qualquer opção que deixe um dia sem veículo precisa disso.
- 9 — a 3a também mexe em `_build_orcamento_prefill`, `_create_event_row`, `lib/eventCreate.ts`
  e `resumo_do_orcamento`; a ponta do EducaManto no "lote" de dias (2b-Q1 = A) não está contada
  em nenhum dos dois planos.
- 4.3 — o deploy cruzado no sentido "bundle antigo em aba aberta" (o bruto se perde no Novo
  evento antigo; o "Recalcular" antigo descarta desconto e dias).

**Conferido nesta retomada e de pé** (o que o primeiro passe não listou): `constants.py:37`;
`routes.py:2289-2296`, `:2809`, `:3430`, `:3433-3476`, `:3445`, `:3484-3534`, `:3715-3731`,
`:3779-3780`, `:3939` (o decorador; o `def` está na `:3941`), `:3950` (o gêmeo Jinja lê o mesmo
prefill e grava o mesmo total em bruto e venda, `event_create.html:409`, `:419`);
`event_ops.py:423-428`; `agenda_write.py:880`; `group_ops.py:147-201` (comita e grava os dois
históricos — a premissa 14 vale: são dois commits); `quote_ops.py:37-43`, `:114-343`, `:184-189`,
`:462-463` (frases do deslocamento, 26/08); `EventCreatePage.tsx:212-224`, `:284-286`,
`:301-307`, `:428-432`; `PendingAttachmentsPanel.tsx` (estado por item e "Tentar novamente");
`MemoriaDeCalculo.tsx` (o tipo `pos` pinta valor negativo sem mudança: `formatBRL` aceita);
`OrcamentoCalculadoraPage.tsx` com 720 linhas e os cards "Ajustes Finos" e "Resultado";
`casting_ops.py:372-377` relido; `transport.py` e o divisor 3 na configuração do espelho (Q6:
66,67 a 100 km); a aritmética dos exemplos de Q1, Q2 e Q7; os nomes de função citados existem
(`resumo_da_venda_do_evento`, `calcular_config`, `gerar_orcamento_pdf`, `serialize_event_detail`,
`_entry_summary`, `resumo_do_orcamento`, `preso_ao_evento(...).vazio`); `pypdf==5.1.0` no
`requirements.txt`; `verify_239b.py` e `verify_267b.py` dublam o `insert_event` nos dois lugares;
a tabela de gates do `docs/01` §4.3 existe; 302 = 51 e 303 = 148 tarefas; a tabela da seção 10
soma 80 e a seção 6 tem 28 cenários; nos planos irmãos, `valores_brl` e a "conta inversa" (3a),
a 2b-Q1 e a 4a-Q5 dizem o que este plano afirma. Reconferi por amostra, no espelho, 2.484 /
1.773, 233 / 75 / R$ 23.323,68 e 815 — batem. Nenhum `verify_*.py` existente (em `specs/` e em
`scripts/db/`) afirma o texto do PIX, o `0.95` da calculadora ou `total_custom` do prefill: nenhum
quebra pela mudança (o `verify_235.py:125` confere o à vista **do EducaManto**, que não muda).
O RBAC do endpoint novo ("quem cria evento cria dia", sem guarda de autoria) é coerente com o
`POST /api/events`, que também cria evento de orçamento alheio sem conferir o autor
(`agenda_write.py:863-877` só confere o 1:1); a guarda de autoria da 301 é dos três verbos do
vínculo (`:1307-1317`).

**Não conferido**

- A recontagem em produção pedida na seção 3 — produção não se toca nesta rodada.
- A janela de deploy cruzado ("tela nova com servidor velho", "PDF de um deploy atrás") e o
  comportamento do sync do Google sobre o dia criado pelo endpoint novo — dependem de rodar o
  app e do Google.
- O que as citações do `PLANO_BACKLOG_SETEMBRO.md` e das decisões D2–D5 e D34 dizem: ficou com a
  conferência do primeiro passe (palavra por palavra); não reabri.
- Os planos irmãos estão sendo revistos nesta mesma rodada (os números de linha deles mudaram
  enquanto eu lia): as referências daqui a eles vão por número de pergunta e de premissa, nunca
  por linha.

**Fecho.** Afirmações conferidas: cerca de 185 (≈ 140 do primeiro passe, entre citações de
`arquivo:linha` e números da seção 3, mais 45 nesta retomada). Refutadas e corrigidas: **7**
(lista acima). Acrescentadas: **12**. Para o revisor de negócio: as correções mexem na base da
**Q7** (o EducaManto usa a mesma duração extra), da **Q8** (as opções A e C exigem exceção no
sync), encostam na **Q6** (carrinho de transporte do dia) e abrem dois pontos sem dono — o
aniversariante nos dias adicionais (4a) e o cancelamento da venda de vários dias (1b-Q1 = A
devolve a pergunta para cá). Nenhuma "Resposta do dono" estava preenchida; nenhuma pergunta foi
reescrita.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, base `main` em `f6ad283`. Conferido contra as D1–D36 e as "Premissas minhas"
do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`), a lista do que o dono já contrariou, as respostas
de 30/09, o bloco de conferência de código acima, as perguntas irmãs que este plano cita (3a-Q1,
1b-Q1, 2b-Q1) e o código e o espelho onde uma dúvida dependia de um fato. Nenhuma "Resposta do
dono" estava preenchida. Bloco gravado por partes — o que está escrito aqui já foi aplicado no
texto. *(Os números "Q6", "Q7" e "Q8" do bloco de conferência de código acima são os da numeração
**antiga**; a tabela de troca está no fim deste bloco.)*

**Conflito com decisão, corrigido.**

- **Dia "sem transporte" (antiga Q6), opção C** — "não existe 'sem transporte' por dia: fora de
  SP, todo dia cobra o transporte inteiro" reabria a **D5**, que lista "transporte sim/não" entre
  o que cada dia adicional pode personalizar. Opção **removida**; a pergunta ficou só com o que a
  D5 não diz (o que o "não" tira da conta: só o veículo, ou também os adicionais da equipe).
  Saíram a fórmula e o `arquivo:linha` do texto; entrou o que o espelho diz (dos 4 grupos de
  vários dias, só o EducaManto 1321 está marcado fora de SP) e a consequência que a conferência
  de código apontou (o dia sem veículo não oferece pagamento de motorista — premissa 13).

**Virou premissa (saiu da seção 7).**

- **Antiga Q8 — "num SHOW de vários dias, cada dia adicional pede ensaio, ou só o 1º?"** → premissa
  24 (pede, como qualquer SHOW). O espelho responde o tamanho do problema: **nunca houve SHOW de
  vários dias** — os 4 grupos de vários dias são 3 R&I e 1 EducaManto, nenhum evento deles pede
  ensaio (consulta nova na seção 3). E o código diz o custo da opção que era recomendada: além
  da criação e do sync (já apontados pela conferência de código), a pendência de Ensaio da Home
  lista todo SHOW futuro sem ensaio ligado, **com ou sem** a caixinha
  (`dashboard_service.py:149-163`, fato novo na seção 2) — "só o 1º dia pede" era exceção em três
  lugares, um deles na área da 303, para um caso que não existe. Manter a regra de hoje não mexe
  em regra de negócio; o efeito (N pendências e N e-mails) está escrito na premissa para o dono
  discordar. Referências à Q8 trocadas nas seções 2, 4.2, 5 e 9.

**Removida (a mesma decisão já é perguntada em outro plano).**

- **Antiga Q2 — "com desconto e BV no mesmo orçamento, quem indicou recebe o BV sobre o preço
  cheio ou sobre o preço com desconto?"** É a **3a-Q1** palavra por palavra na decisão (o próprio
  texto dizia "uma resposta só vale para os dois itens"; a 3a-Q1 diz "a mesma resposta vale para
  o desconto que o item 3b vai pôr dentro da calculadora"). Perguntar duas vezes custa a atenção
  do dono e abre a porta a duas respostas diferentes — a terceira opção não era a mesma nos dois
  planos (lá, "a comercial digita outro valor no Novo evento"; aqui, "caixa na calculadora").
  Ficou só na 3a, que é o item do BV, é governado pela D2 e sobe primeiro. Aqui virou a
  **premissa 25**, que diz o que cada resposta de lá faz na calculadora e guarda o exemplo de
  R$ 1.000 + BV. Trocados o resumo do topo, a seção 4.1 (passo 6), a seção 9 e a seção 10.
  **Para quem consolidar:** o plano 3a (Q1, seção 9 e bloco de revisão) e o `DUVIDAS.md` ainda
  chamam esta de "3b-Q2"; na numeração nova a 3b-Q2 é o PIX à vista no evento.

**Acrescentada.**

- **Cancelar a venda de vários dias** (hoje Q6). Era ponto sem dono: a 1b-Q1 (opção A,
  recomendada lá) diz "a pergunta volta quando a 3b entrar", e este plano dizia só "não tem esse
  escopo" (seção 9). Entrou como pergunta condicional — "se respondeu B ou C na 1b-Q1, pule" —,
  com as mesmas três opções de lá para o dono não ler duas formulações. Recomendado: A (não
  entra neste item): 4 vendas de vários dias em quatro meses, nenhuma cancelada, e B/C encostam
  em `cancel_ops.py`, que é da 1b. Seções 9 (1b) e 10 ("Antes do specify") ajustadas.

**Regra de negócio escondida nas seções 4 e 8 — o que achei e o que fiz.**

- **Nenhuma virou pergunta nova** além da Q6 (que veio de fora, da 1b). As quatro abaixo ficam
  premissa, agora ditas às claras para o dono poder discordar — regra de dinheiro com zero casos,
  ou comportamento que já existe:
  - *Premissa 4* — "todo acréscimo em R$ entra uma vez" vai além da premissa do plano para a D5
    (que só cita BV em R$ e taxa de urgência): inclui o "Outro" (164 orçamentos) e o
    "Deslocamento/Logística" (25). Fica premissa porque o valor é digitado pela comercial, que
    vê o total — não há conta escondida —, e a tela passa a dizer "valor do pedido inteiro". O
    **brinde do show por dia com show** (R$ 100 na configuração do espelho) também fica: nenhum
    grupo de vários dias é de show.
  - *Premissa 6* (sem teto de desconto) — é "quem pode", mas não muda nada: a Comercial já
    digita qualquer valor de venda. Dado acrescentado (2 de 75 descontos passam de 10%).
  - *Premissa 7* — com dias adicionais o "Personalizar valores" é o valor do pedido inteiro
    (estava só na seção 4.1); 6 usos em 2.484.
  - *Premissa 13 → 27 (nova)* — o dia "sem transporte" não paga motorista: é a regra da 262 ("a
    cliente leva o elenco") estendida ao dia sem veículo. Dita também dentro da Q5.
- **Premissa 26 (nova)** — o que o dia adicional herda: nem o elenco escalado nem o
  aniversariante conferido (4a). Era o segundo "ponto sem dono" que a conferência de código
  deixou para este papel; a revisão de negócio do plano 4a devolveu a bola para cá ("se o dia
  nasce copiado, é lá que o aniversariante vai junto"). Não virou pergunta: os grupos de vários
  dias do espelho são receptivos com personagens trocando e um EducaManto (consulta nova na
  seção 3) [não conferido além do tipo e do título dos eventos].
- **4.2, RBAC do endpoint novo** (Comercial e Superadmin criam o dia; Financeiro recebe 403) —
  não é regra nova: é a de `POST /api/events`. Fica no desenho.

**Cada dúvida, pelo crivo (negócio? o código ou o espelho respondem? já decidida? formato?
linguagem?).**

- **Q1 (base do desconto)** — negócio (o valor que a cliente paga); a D3 diz "%" sem dizer de
  quê; o código não responde (não existe desconto). Fica, em primeiro. Saiu o `arquivo:linha`
  do "Recomendado"; entrou o número do espelho (72 de 74).
- **Q2 (era Q3 — PIX à vista no evento)** — negócio: o sistema muda ou não o valor de venda
  sozinho, e o valor de venda é a base da comissão. A D4 diz quanto vale, não quem aplica.
  Fica. "com a D4" virou "com a regra 'vale o maior'".
- **Q3 (era Q4 — texto da proposta)** — negócio (o que a cliente lê; as frases são do dono).
  A D3 diz "mostrado na mensagem e no PDF", não como. Fica. Saiu o `arquivo:linha`; a opção A
  diz em que linha o "de/por" aparece (no valor total).
- **Q4 (era Q5 — proposta de vários dias)** — negócio (a cliente recebe ou não o preço de cada
  dia). Fica. "D5" virou "o que você decidiu"; entrou o dado dos grupos de junho.
- **Q5 (era Q6 — dia sem transporte)** — negócio (preço e teto de cachê). Fica, sem a opção C
  (conflito com a D5, acima). O código tem a regra do caso vizinho (26/08, deslocamento por
  conta da cliente), que virou a recomendação — não a resposta: no dia sem transporte ninguém
  disse se a equipe dorme lá ou volta.
- **Q6 (nova — cancelar a venda de vários dias)** — negócio e escopo. Condicional à 1b-Q1.
- **Q7 (duração extra)** — negócio (preço de 8 dos 107 orçamentos de duração extra). A decisão
  de 14/08 foi "nesta feature" (236, decisão 5) e não está entre as D1–D36; a premissa do plano
  para a D5 aponta o caso. Fica, por último. Entraram o EducaManto (a mesma conta serve à
  contratação Manto de lá — achado da conferência de código) e o aviso de que o orçamento de
  vários dias já segue a regra dos dias em qualquer resposta. Manteve o número, que o plano 3a
  e o `ENCAVALAMENTO.md` citam ("3b-Q7").

Todas com "Por que importa", "Recomendado" com motivo, opções excludentes e "Resposta do dono"
em branco; os títulos terminam em "?" e não trazem nome de função, de arquivo nem FR.

**Decisões conferidas e de pé (sem mudança).** D3 (% na calculadora, no orçamento, na mensagem,
no PDF e no evento como bruto e venda): desenho conforme. D4 (não soma, vale o maior):
`pix_pct = max(5, desconto)` sobre o bruto, com prova por mutação no verify. D5: nasce igual,
personaliza personagens, duração, horário e transporte; venda no 1º dia; os outros no grupo
(055), sem valor — conforme, e a seção 10 trata a divisão em dois deploys como ordem dentro da
onda, não como adiamento ("dias adicionais são AGORA"). D2 (base do BV): não é reaberta — a
premissa 25 só aponta para a 3a-Q1. Nada aqui encosta nas respostas de 30/09, no retido, no
portal do coordenador nem na D20.

**Numeração nova da seção 7.**

| Antiga | Virou |
|---|---|
| Q1 (base do desconto) | **Q1** |
| Q2 (BV com desconto) | removida — é a 3a-Q1; premissa 25 |
| Q3 (PIX à vista no evento) | **Q2** |
| Q4 (texto da proposta com desconto) | **Q3** |
| Q5 (proposta de vários dias) | **Q4** |
| Q6 (dia sem transporte) | **Q5**, sem a opção C |
| Q7 (duração extra) | **Q7** (mesmo número) |
| Q8 (ensaio dos dias de um SHOW) | premissa 24 |
| — | **Q6**, nova: cancelar a venda de vários dias (condicional à 1b-Q1) |

**Para quem consolida** (este papel só edita o plano 3b): o `DUVIDAS.md` (bloco 3b: 8 → 7
dúvidas, textos e números novos); o `ENCAVALAMENTO.md` — "3b-Q3" (atalho do PIX) → **3b-Q2**;
"3a-Q1 = 3b-Q2" → a pergunta agora é só a 3a-Q1; "3b-Q8 × 2b × 4c (ensaio)" → a ponta da 3b
virou premissa (a regra de hoje, que serve a qualquer resposta das outras duas); "3b-Q7" segue
valendo; e a linha do grupo (cancelar venda de vários dias) agora tem pergunta dos dois lados
(1b-Q1 e 3b-Q6). O plano 3a cita "3b-Q2" na Q1, na seção 9 e no bloco de revisão; o plano 2b
cita "3b-Q8" no bloco de revisão.

**Não conferido.** O que os planos 3a, 1b, 2b e 4a dizem foi lido hoje, com os arquivos ainda
em revisão — as referências daqui a eles vão por número de pergunta e de premissa, como estavam
em 02/10. A recontagem em produção da seção 3 continua pendente (produção não se toca nesta
rodada).

**Resumo.** Removida: 1 pergunta (Q2 antiga, duplicata da 3a-Q1) e 1 opção (C da antiga Q6,
contra a D5). Virou premissa: 1 (Q8 antiga → premissa 24). Acrescentada: 1 (Q6, cancelar a venda
de vários dias). Virou pergunta a partir das seções 4 e 8: nenhuma — quatro regras ficaram
premissa, explicitadas (4, 6, 7, 27), e uma premissa nova (26). Conflitos com decisão
corrigidos: 1 (D5). **Sete perguntas no fim** (eram oito).

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283`. Pergunta única: o que falta para este plano
virar spec sem surpresa. Nada do que existia foi reescrito; cada acréscimo está marcado no lugar
("crítica de completude") e listado aqui conforme foi gravado. Nenhuma "Resposta do dono" estava
preenchida; nenhuma pergunta da seção 7 foi tocada.

**Lacunas preenchidas**

1. **4.2 — trava de ambiente do endpoint novo (XIV).** `insert_event` não tem trava
   (`service.py:342-396`); o endpoint nasce lendo `CALENDAR_SUPPRESS_EVENT_WRITES`, sem env nova.
2. **4.2 — tipo do dia adicional.** `event_type?` no corpo: o dia sem show não pode nascer SHOW
   só porque o principal é (vaga de som, pendência e e-mail de Ensaio).
3. **4.2 — concorrência.** A guarda do clique duplo é consulta-depois-grava e o dia nasce avulso
   antes de entrar no grupo: duas chamadas simultâneas passam. Decisão do plan (premissa 29).
4. **4.2 — repetição depois de resposta perdida** (409 com `event_id` = "criado"), **órfão no
   Google** quando o banco falha depois do insert, a regra dos 5 minutos do sync
   (`routes.py:2172-2190`) e o dia cancelado/excluído/sumido diante da guarda.
5. **4.2 — tabela por papel** (Superadmin, Comercial, Financeiro, Casting/Figurino/Ensaio,
   Marketing/Artista 3D, Revendedor EducaManto, Talento, público): quem vê, quem cria, e o que
   recebe quem não pode. O Financeiro agrupa à mão mas não cria dia nem vê a lista
   (`agenda_read.py:940`).
6. **4.3 — estados das telas**: vazio (orçamento sem dias; dia sem data ou horário não trava o
   1º dia), dia que já existe no grupo vindo do Google (20 de 22), orçamento trocado ou
   desvinculado depois dos dias, principal cancelado ou marcado, duas pessoas na mesma tela.
7. **4.3 — [Q2 = A] o botão do PIX à vista** calcula pelos dois valores do evento e recebe o 5 do
   servidor; quem edita valor é Comercial e Superadmin (`agenda_write.py:1123`).
8. **4.4 — mobile**: sem superfície pública; a mensagem no WhatsApp e o PDF de várias páginas é
   que a cliente abre no celular, e entram nos portões.
9. **4.6 — gêmeos Jinja**: o `create_event` Jinja passa a gravar o valor com desconto em bruto e
   venda (o bruto se perde, como no bundle antigo); nenhum gêmeo de `app/financeiro/routes.py` é
   tocado, e por quê (os dois lados já pulam o outro evento do grupo; "desconto concedido" só
   existe na API).
10. **4.6 — caminho de exclusão e e-mail**: sem tabela nova, nada entra em CASCADE,
    `_clear_event_side_tables` ou na limpeza do sync; excluir o principal com dias é recusado
    (`routes.py:4238`); nenhum e-mail novo — os de Ensaio e de convite passam a disparar por dia,
    sob as travas que já existem (`email_service.py:968`).
11. **5 — arquivos que faltavam**: `casting_ops.py` (é o que sustenta as premissas 13 e 27),
    `aplicar_fora_sp_do_orcamento` para o sub-snapshot do dia, a docstring da trava em
    `config.py`, a migration condicional; e os trechos de `docs/04:507`, `docs/04:122-133`,
    `docs/01:980-990` e a dívida 69 do `docs/05`.
12. **6 — catorze cenários novos (29 a 42)**: trava de ambiente; papel × payload (Financeiro com
    `venda.orcamento: null`, Casting sem `venda`); comercial não autor; tipo do dia; motorista do
    dia sem transporte; dia cancelado libera a guarda; dia anterior ao 1º e pedido que cruza o
    mês; dia no passado; a rodada do Google sobre o dia criado; excluir o principal; a cliente
    não copiada; dia que ficou avulso; custo por tecla com 10 dias; mensagem de 11 dias. Mais a
    regra de limpeza no `finally`.
13. **6 — portão de tela que escreveria na agenda real**: a fase 2 do Novo evento não se clica
    contra o `manto_local` (o 1º dia vai por `POST /api/events`, sem trava — dívida 69); confere-se
    com respostas simuladas, e o caminho real fica para o teste com o dono.
14. **8 — premissa 28 (a maior lacuna): "qual dia do orçamento é este evento".** As premissas 12,
    13 e 27, a guarda do clique duplo e a proteção de fora de SP no sync (`routes.py:2301-2319`,
    que só vale para evento que aponta para o orçamento) dependem da mesma decisão, que o plano
    não tinha tomado: casar por data + horário (sem migration, frágil) ou uma coluna anulável no
    evento (migration pequena, reversível, sem backfill). **O "Migration: não" do cabeçalho só
    vale com a primeira.** Recomendei a coluna; a decisão é do plan.
15. **8 — premissas 29 a 33**: a corrida dos dois cliques (aceitar e anotar no `docs/05`); a
    cliente não é copiada para os dias (1 de 22 hoje; copiar inflaria "clientes recorrentes",
    `client_ops.py:216-226`); o 1º dia não é o de menor data — cobrança pela menor data, DRE pelo
    mês do principal, parcelas e vencimento no principal; dia no passado aceito; a conta por dia
    não repete as leituras.
16. **3 e 7 — pergunta nova, Q8 (decisão de negócio).** O espelho mostra que o desconto negociado
    de hoje é um **valor redondo**, não um percentual: dos 22 descontos fora do PIX, 1 é percentual
    inteiro, 21 fecharam sem centavos e 16 em múltiplo de R$ 50 (consulta nova na seção 3). A D3
    (digitar o %) não se reabre; a Q8 pergunta como a comercial chega ao valor redondo — só o %,
    % ou valor final, ou arredondamento. Entrou no fim da seção 7, no formato completo, com nota
    na abertura (são oito perguntas agora).
17. **9 — fila de migrations**: o "nenhuma; não entra na fila" só vale com a premissa 28 na saída
    (a); com a coluna, a migration vai na noite dos dias.
18. **10 — tamanho**: a tabela não contava a trava do endpoint, o tipo do dia, o motorista do dia
    (`casting_ops.py`), o fora de SP pelo sub-snapshot, a premissa 28 nem os estados de tela — P3
    de 16 para ~23, Fecho de 14 para ~18 (verify de 28 para 42 cenários), **~90 tarefas**, ainda
    G; ~35 na noite do desconto e ~55 na dos dias. A Q8 = B soma ~4 à P1.
19. **10 — migration e deploy cruzado**: nome provisório, reversível, sem backfill e sem script
    no Render (se houver coluna); bundle novo com backend antigo recebe 404 no endpoint dos dias
    (a fase 2 oferece repetir); sonda sem sessão: 404 → 401 no endpoint novo
    (`app/__init__.py:862-865`).

**Conferido para escrever isto** (aberto nesta base): `service.py:342-396` (sem trava),
`config.py:145-168`, `sumico_ops.py:707-714`; `routes.py:263-293`, `:2166-2420` (a rodada do
Google inteira: regra dos 5 minutos, fora de SP, vagas preservadas em evento da plataforma),
`:3205-3270`, `:3307-3380`, `:3599-3607`, `:3688-3793`, `:4238`; `agenda_write.py:68-103`,
`:823-889`, `:1111-1124`; `agenda_read.py:933-975`; `agenda.py:171-194`;
`orcamento_evento_ops.py:105-128`; `casting_ops.py:266-300`, `:340-380`; `cancel_ops.py:282-292`;
`group_ops.py:96-145`; `cobranca_ops.py:403-430`; `financeiro_read.py:365-400`;
`financeiro/routes.py` (as linhas com `is_satellite` e `_group_cost`; nenhuma com desconto);
`client_ops.py:183-226`; `orcamento_write.py:40-175`; `quote_ops.py:400-500`;
`email_service.py:968`; `gastos_ops.py:486-493`; `event_create.html:405-419`;
`frontend/server.js:253-264`; `app/__init__.py:740-752`, `:862-865`; constituição X, XIII, XIV,
VIII e os portões; `docs/04:122-133`, `:507`; `docs/01:980-990`; `docs/05`, dívida 69. No
espelho: cliente ligada em 1 dos 22 outros eventos de grupo; 2 grupos com o principal no segundo
dia; os 22 descontos negociados (consulta na seção 3).

**Não conferido.** O comportamento real do Google e do deploy cruzado (dependem de rodar);
`update_event_core` na edição do dia adicional (só li a rodada do Google para o fora de SP); os
gêmeos Jinja de `app/financeiro/routes.py` além das linhas de satélite; a contagem de tarefas
nova é estimativa minha, não soma de um `tasks.md`.

**Para quem consolida** (este papel só edita o plano 3b): o `DUVIDAS.md` ganha a **3b-Q8**
(bloco 3b: 7 → 8 dúvidas), e o `README.md` conta 7 dúvidas na linha da 3b; o `ENCAVALAMENTO.md`
diz "G (~80)" e migration "não" para a 3b — passam a "~90" e "não, salvo a coluna da premissa 28
(decisão do plan)".

**Resumo.** 19 lacunas preenchidas: 5 no endpoint novo (trava, tipo do dia, concorrência,
repetição/órfão/sync, papéis), 3 nas telas e no mobile, 2 em Jinja/exclusão/e-mail, 1 na lista de
arquivos e docs, 2 na verificação (14 cenários e o portão de tela), 2 em premissas (seis novas,
28 a 33), 1 pergunta de negócio nova (**Q8**), 3 em migration, tamanho e deploy. Nenhuma decisão
D1–D36 reaberta; nenhuma pergunta existente alterada.

### Respostas do dono aplicadas — 06/10/2026

Base `main` em `f6ad283`; respostas do bloco "Respostas de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md`. Duas mudam este plano. Das outras, encostam e estão ditas no
lugar a 3a-Q2 e a regra nova do PIX de quem recebe o BV (seção 9), a 1b-Q2 e a 1b-Q4 (seção 9) e
a 1c-Q3 (premissa 24, cenário 44); a 1d-Q1, a 1b-Q3, a 3a-Q3 e a 3a-Q5 não tocam este item.
As linhas "Resposta do dono" e "Leitura" não foram tocadas. Os blocos de conferência acima são o
registro de 02/10 e ficam como estavam: onde falam da Q6 como aberta ou recomendam a A, vale este
bloco.

**3a-Q1 = B — o BV acompanha o valor final na mesma proporção.**

- 4.1: passo 6a novo (`bv = BV cheio × total ÷ bruto`, numa função só, que a 3a também usa ao
  gravar o BV no evento); passo 7 com o BV no PIX à vista; passo 8 com a linha "BV a repassar"
  na memória; contrato de saída com `bv_*` e `bv_pix_*`; `valores_brl` continua o cheio. Saiu o
  "o BV segue a resposta da 3a-Q1" do passo 6.
- 4.2: o prefill não ganha chave de BV — o BV do evento é da 3a, com `bruto_*` como denominador.
- 4.3: card Resultado e orçamento gerado mostram o BV a repassar; o Novo evento e o botão do PIX
  (Q2 = A) dizem que o BV acompanha a venda salva e que a correção posterior é da 3a.
- 4.6: a regra de comissão não muda; muda o número do BV. 4.3 e 4.6: o bundle antigo em aba
  aberta e o gêmeo Jinja gravam bruto = venda, e o BV sai certo mesmo assim, porque o
  denominador é o bruto do **orçamento** (seção 9).
- 5: `quote_ops.py`, a calculadora e o orçamento gerado ganham o BV; `docs/04` ganha a invariante.
- 6: cenários 2, 3 e 13 conferem o BV; cenário 43 novo (conta única, ao centavo, com mutação no
  denominador); o verify cruzado exige o PIX de quem recebe o BV e repete com a venda do PIX.
- 7: a Q1 e a Q2 ganharam uma frase no "Por que importa" (o BV cai junto); opções e
  recomendações iguais.
- 8: premissa 25 reescrita como aplicada (R$ 90 no exemplo, R$ 95 no PIX à vista); premissa 34
  nova (vale para BV em % e em R$; `valores_brl` guarda o cheio; centavos).
- 9: o contrato com a 3a (cheio, uma função, denominador `bruto_Nh` do orçamento) e as duas
  armadilhas — dividir por `total_Nh` ou pelo `sale_value_gross` do evento; a regra nova do PIX
  do BV vale só para o 1º dia; a premissa 20 da 3a ("o BV não acompanha correção posterior")
  fica para a 3a conciliar; a 6b soma o BV gravado.
- 10: +4 tarefas na P1.

**3b-Q6 = C, pela 1b-Q1 — o cancelamento de vários dias é construído na 1b.**

- Cabeçalho e resumo: "Depende de 1b em produção" para a noite dos dias.
- 1: as respostas de 06/10 que governam, citadas.
- 2: o "Desagrupe…" de `cancel_ops.py:289-292` é o que a 1b muda.
- 4.2: o endpoint novo não cancela nada; o dia criado é evento comum do grupo, alcançado pela 1b.
- 4.3: o dia cancelado aparece na lista "Dias deste orçamento" e "Criar este dia" pede
  confirmação; principal cancelado = todos os dias cancelados, só leitura.
- 4.6: excluir o principal continua recusado; cancelar deixa de ser, pela 1b; `cancel_ops.py`
  não é tocado aqui.
- 5: `cancel_ops.py` — nada.
- 6: cenário 27 reescrito (era "recusado com 'Desagrupe…', como hoje" — a opção que o dono não
  escolheu); cenário 34 pelo cancelamento de um dia da 1b; cenário 44 novo (ensaio de cada dia
  SHOW cancelado junto, 1c-Q3 = C).
- 7: Q6 com a linha "Consequência no plano"; a Q4 ganhou uma frase (o preço do dia como
  referência da devolução, se for B).
- 8: premissa 24 com a volta (o ensaio de cada dia cancelado); premissas 35 (dia cancelado na
  lista), 36 (a devolução não vira "desconto concedido") e 37 (o preço do dia não alimenta a
  devolução).
- 9: o parágrafo da 1b reescrito — saíram "Com a Q6 = A (recomendada), este plano não tem esse
  escopo" e "com B ou C o item cresce de 10 a 15 tarefas e encosta em `cancel_ops.py`"; entraram
  a ordem (dias depois da 1b), os dois pontos de encosto e a 1b-Q4.
- 10: "Antes do specify" sem a Q6; a frase "Com a Q6 = B ou C, somam-se as 10 a 15" trocada; +2
  tarefas na noite dos dias; os dois jeitos de deploy dizem "depois da 1b".

**Varredura do plano inteiro** atrás de redação da opção não escolhida: "recomendada lá" sobre a
3a-Q1 (premissa 25), "o BV segue a resposta" (4.1, passo 6), "recusado como o cancelamento"
(4.6), "Desagrupe… como hoje" (cenário 27), "Q6 = A / B ou C" (seções 9 e 10), "~80 tarefas"
(cabeçalho e seção 9) e "28 cenários" (tabela da seção 10) — todos trocados. Ficaram de pé, de
propósito: a pergunta Q6 inteira (respondida, não se edita) e os blocos de conferência de 02/10.

**Perguntas.** Nenhuma nova: o que as respostas abriram ou é da 3a e da 1b (BV depois de a venda
mudar; como a 1b grava a venda que diminui) ou não muda regra (premissas 34 a 37). Reescritas: Q1,
Q2 e Q4, só no "Por que importa". Abertas: Q1 a Q5, Q7 e Q8.

**Para quem consolida** (este papel só edita o plano 3b): o `ENCAVALAMENTO.md` diz "G (~90: ~35
na noite do desconto, ~55 na dos dias)" e, na linha 6 da variante A, "se a 1b-Q1 for A e a 3b-Q6
for B ou C, é aqui que entra 'cancelar todos os dias juntos'" — passam a "~97 (~40 e ~57)" e
"depende da 1b em produção (1b-Q1 = C: o cancelamento é dela)"; a coluna "depende de" da 3b
ganha a 1b. O plano 3a precisa da premissa 20 conciliada com a 3a-Q1 e do denominador
`bruto_Nh` (seção 9 daqui). O plano 1b, da premissa 36 (a devolução de um dia não vira
desconto).

**Tamanho.** ~90 → **~97 tarefas**, G. Migration: não (salvo a coluna da premissa 28).

### Conferência das respostas de 06/10/2026

Revisor adversarial, base `main` em `f6ad283`. Reli as palavras do dono de cada resposta que toca
este item (3a-Q1, 3a-Q2, a regra do PIX de quem recebe o BV, 3a-Q3, 3a-Q5, 1b-Q1 = 3b-Q6, 1b-Q2,
1b-Q4, 1c-Q3; a 1d-Q1 e a 1b-Q3 não tocam) e li o plano inteiro atrás de cada assunto, frase
quebrada inclusive; cruzei com os planos 3a e 1b como estão hoje (os dois foram atualizados nesta
mesma rodada e abriram perguntas novas que este plano cita: **3a-Q6** e **1b-Q5**).

**Infidelidades corrigidas**

1. **4.3 (botão do PIX, Q2 = A) e seção 9 (3a)** — diziam que, na edição de um evento que já tem
   BV, "vale o que a 3a decidir (premissa 20 de lá: hoje diz 'congelado')": entregava a uma
   premissa de lá ("o BV não acompanha correção posterior") o caso que a resposta da 3a-Q1 põe em
   jogo — a leitura dela cita o desconto do PIX pelo nome. O plano 3a abriu a **3a-Q6** (nasceu
   da resposta) para a venda que muda depois de o BV nascer; os dois trechos agora apontam para
   ela, dizem que o "congelado" não vale como decidido e que, qualquer que seja a resposta, o BV
   sai da função do passo 6a. A **Q2** dizia "aplicar o PIX encolhe o BV em qualquer das três
   opções" — verdade só antes de salvar; agora diz que, na edição, vale a 3a-Q6.
2. **4.3 (principal cancelado) e cenário 27a** — "cancelar o principal cancela todos os dias
   juntos" estava como decidido; a 1b leu o "apenas alguns" do dono e abriu a **1b-Q5** (cancelar
   só o 1º dia, mantendo os outros). Os dois trechos citam a pergunta aberta e seguem o que a 1b
   construir.
3. **Premissa 24, seção 9 (1b) e cenário 44** — só "cancelar a venda" cancelava os ensaios. O dono
   disse "todos os dias ou apenas alguns" e "o ensaio também é cancelado": cancelar só um dia SHOW
   cancela o ensaio daquele dia (é o desenho da 1b: "o ensaio e o aviso do dia, como no
   cancelamento inteiro"). Acrescentado nos três, com "artistas **já** escalados", nas palavras
   dele.
4. **Seção 9 (1b-Q4)** — "a regra vale dia a dia" não é o que a 1b desenhou: cachê pago em
   **qualquer** dia recusa "cancelar todos os dias" e diz qual. Reescrito como "a 1b confere o
   cachê pago em todos os dias do grupo".

**Restos contraditórios corrigidos**

1. **Q4, "Por que importa"** — a frase de 06/10 dizia que, pela B, "o preço do dia vira a
   referência da devolução" e, pela A ou C, a devolução "é negociada caso a caso": contrariava a
   premissa 37 e o desenho da 1b (a comercial digita o novo valor da venda ao cancelar um dia; o
   sistema não sabe quanto vale um dia). Reescrita sem afirmar regra de devolução.
2. **Premissa 36 × seção 9 × cenário 27c** — "o desconto é o mesmo antes e depois" não cabia com
   "o bruto acompanha na mesma proporção" (em R$ o desconto encolhe). A invariante virou "um
   cancelamento parcial não aumenta o desconto": o selo de % fica igual e o "desconto concedido"
   do Dashboard não cresce.
3. **Premissa 37** — "a devolução é o valor que a 1b pede" → "o novo valor da venda e a
   devolução" (a 1b pede os dois).
4. **Q7, "Por que importa"** — a premissa 7 do plano 3a foi revista em 06/10 pela 3a-Q1 = B: o BV
   em R$ da duração extra vai ao repasse como foi ao preço (R$ 100 em 6h = R$ 150). A Q7 ainda
   falava só do preço; ganhou a frase (opções e recomendação iguais). O passo 6a ("o BV cheio da
   extra é o que a coluna somou") já batia com a premissa revista.
5. **Seção 9 (3a-Q2)** — se o alerta da 3a-Q2 mostrar um valor de BV, num orçamento com desconto
   é o que acompanha (`bv_Nh`), não o cheio.

**Conferido e de pé.** O BV que acompanha (contrato `bv_*`/`bv_pix_*`, passo 6a, a função única,
denominador `bruto_Nh` — o plano 3a já diz o mesmo na B1 —, premissas 25 e 34, cenários 2, 3, 13
e 43, verify cruzado); a regra do PIX de quem recebe o BV (1º dia; o dia adicional não tem BV);
a 3a-Q2 como alerta e não BV automático; a 3a-Q3 e a 3a-Q5 sem efeito aqui (nada é retroativo; o
BV lançado à mão não passa pela calculadora); a Q6 respondida aplicada em todas as seções (nenhum
"Desagrupe… como hoje", "Q6 = A" ou "B ou C somam" fora da pergunta e dos blocos de 02/10); a 1b-Q2
(BV e comissão proporcionais ao retido) só citada, sem regra daqui. As oito linhas "Resposta do
dono" (sete em branco e a Q6) e a "Leitura" da Q6 estão como foram gravadas; nenhuma pergunta
aberta ganhou resposta.

**Perguntas.** Nenhuma nova, nenhuma removida: o que as respostas abriram e não estava decidido
virou pergunta nos planos donos do assunto (3a-Q6, 1b-Q5), citadas aqui. Ajustadas no "Por que
importa": Q2, Q4 e Q7. **Para quem consolida:** a 3a-Q6 pode já estar respondida pelas palavras
do dono na 3a-Q1 (a opção B escolhida diz "10% do preço de fato cobrado", e a leitura cita o
desconto do PIX) — o revisor do plano 3a decide; o recado "premissa 20 conciliada" do bloco
anterior passa a ser "a 3a-Q6". Tamanho e migration sem mudança (~97, G).

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`; respostas do bloco "Segunda rodada de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` e das linhas "Resposta do dono" dos planos. Duas são daqui (Q1 =
A, Q4 = A); três de fora mexem no desenho (1b-Q5 = B, 1c-Q4, 1c-Q5 = B); a 1b-Q11 = B só
precisou ser citada (premissa 24, 4.6, cenário 44). Não tocam este item: 1d-Q2, 3a-Q4 (nada é
retroativo aqui), 1b-Q7, 1b-Q8 a Q10 (a multa ao elenco é da 1b; cada dia criado aqui é um
evento com o seu elenco, como qualquer outro), 1c-Q1 e 1c-Q2 (o seletor de grupo já recusava
cancelado). As linhas "Resposta do dono" e "Leitura" não foram tocadas; a Q1 e a Q4 ganharam a
linha "Consequência no plano", e a da Q6 recebeu um adendo (dizia que a lista mostra o dia
cancelado). Os blocos de 02/10 e os dois de 06/10 acima ficam como registro: onde divergem, vale
este.

**Q1 = A — o desconto vale sobre o total do orçamento, a base do PIX.**

- Cabeçalho e resumo: a base dita; a "maior dúvida que resta" deixou de ser a Q1.
- 2 e 3: a quebra "Valor da Apresentação / Logística e Transporte" da mensagem
  (`quote_ops.py:424`, `total − transporte`) jogaria o desconto inteiro na apresentação — o
  desenho da opção B; conta nova no espelho: 577 dos 1.773 orçamentos com a proposta guardada
  têm a quebra (557 fora de SP).
- 4.1: passo 6 com a base (o desconto é o último passo, depois da nota); 6a sem o "pela B, o BV
  encolhe menos"; 8 com a linha do desconto depois da nota; 9 com a quebra sobre o bruto (ou com
  o desconto nas duas linhas, se a Q3 for B). 4.2: `transport_value` continua o cheio. 4.3: o
  detalhamento do transporte no orçamento gerado continua cheio.
- 5: `quote_ops.py` e `docs/04` com a base. 6: cenário 45 novo (base com transporte, acréscimo e
  nota, mutação na ordem; a quebra da mensagem com mutação em `:424`); o 2 aponta para ele.
- 7: **Q3 reescrita** (abaixo). 10: +1 tarefa na P1.

**Q4 = A — a proposta de vários dias lista os dias e mostra um total por opção, sem preço por
dia.**

- 4.1: `dias` do `quote` sem valor; passo 8 diz que o subtotal do dia fica só na memória
  (interna); passo 9 com um bloco por dia (data, horário, modalidade, personagens, "Dia 2 — 2
  horas") e um "VALOR TOTAL" por opção, o do pedido inteiro.
- 4.2 e 4.3: prefill, card Resultado, orçamento gerado e card dos dias do Novo evento sem valor
  por dia. 5: `quote_ops.py` e `pdf.py`. 6: cenários 5, 9 e 42 (nenhum "R$" nos blocos dos dias,
  com mutação).
- 8: premissa 37 sem "(recomendada)" e sem "se a Q4 for B"; **premissa 38 nova** (a mensagem por
  dentro: local uma vez, modalidade por dia, rótulo das opções como hoje; o subtotal do dia não
  sai da memória). Tamanho igual — era a recomendada.

**1b-Q5 = B — cancelado só o 1º dia, a venda passa ao próximo dia que fica.** O desenho supunha,
em quatro lugares, que o principal é sempre o 1º dia do orçamento:

- Premissa 28: a leitura "qual dia do orçamento é este evento" cobre o principal — pela (a), ele
  também se casa por data + horário contra todos os dias; pela (b), a coluna fica no dia criado
  aqui, vai com ele quando vira principal (é do dia, não da venda: a 1b não a move), e só o
  evento que aponta para o orçamento sem coluna é o 1º dia. A troca de principal é mais um motivo
  para a (b).
- Premissa 13 e seção 5 (`casting_ops.py`): o motorista lê o dia também quando o evento é o
  próprio principal — hoje `_parcela_veiculo_do_orcamento` leria o show do orçamento inteiro
  (`:320`, `:324`) e ignoraria o "sem transporte" do dia 2 que herdou a venda.
- 4.2: a guarda conta o próprio principal (409 com `event_id` = ele); o 1º dia nunca é criado pelo
  endpoint; o dia criado aqui pode virar o principal. 4.3: a lista mora no evento que estiver com
  o orçamento e mostra o dia dele como "este evento"; o estado "principal cancelado" separa a
  venda inteira cancelada (lista some) do corte só do 1º dia (a lista vai com a venda).
- 4.6: o 1:1 orçamento ↔ evento vivo continua (o vínculo vai com a venda); `cancel_ops` e o
  "passar a venda" de `group_ops` são da 1b; a coluna fica fora do que a 1b move.
- 8: premissas 31 (o principal pode mudar, e com ele o mês da receita na DRE) e 36 (vale também
  no corte do 1º dia). 9: ponto de encosto (c) e o parágrafo do mês da receita. 6: cenário 27
  sem o "se a 1b-Q5 sair diferente", **cenário 46 novo** (o principal que muda: lista, guarda,
  motorista e a marca de dia), cenário 33 aponta para ele. 10: +2 na noite dos dias.

**1c-Q4 — o cancelado só aparece na página de Cancelamentos.**

- 4.3 e premissa 35 reescritas: o dia cancelado **sai** da lista "Dias deste orçamento" (sem
  linha, sem link, sem "Criar este dia"), em vez de aparecer "cancelado em DD/MM" com
  confirmação para recriar; no principal cancelado a lista não aparece. A guarda do endpoint não
  muda; recriar um dia cancelado é Novo evento + agrupar. A lista não ganha "Mostrar cancelados".
- 4.2 (bullet da guarda), 4.4 (o portal já esconde cancelado, `portal_ops.py:353-355`), 4.3 (o
  alerta "Já na agenda neste dia" já ignora cancelado, `quote_ops.py:654-656`), 5
  (`resumo_do_orcamento` e `ComercialSection.tsx`), 6 (cenários 27b e 34 reescritos; portões), 9
  (1b ponto (b) e parágrafo da 1c). 10: −1 (sai o diálogo de confirmação).

**1c-Q5 = B — o cancelado recusa escalar, convidar, avaliação e figurino novo.** Tabela "Quem vê"
(Casting/Figurino/Ensaio), cenário 27b (confere a recusa no dia criado aqui, com a 1c no ar) e
seção 9 (1c). Nada a construir aqui; tamanho igual.

**Varredura do plano inteiro** atrás da redação das opções não escolhidas, frase quebrada
inclusive: "[Q1] decide a base" (4.1), "pela B, a razão entre os dois totais" (6a), "pesa na
[Q1]" (seção 2), "maior dúvida que resta… (Q1)" (resumo), "As frases são do dono: [Q3] e [Q4]"
(passo 9), "(recomendada)" e "Se a Q4 for B" (premissa 37), "Antes do specify: as respostas de Q1
e Q4" (seção 10), "a 1b-Q5, aberta (o desenho da 1b segue a recomendação de lá…)" (4.3), "se a
1b-Q5 sair diferente da recomendação" (cenário 27), "mostra o dia 2 como cancelado e 'Criar este
dia' pede confirmação" (cenário 27), "Dia cancelado libera a guarda" (cenário 34), "com um dia
cancelado na lista" (portões), "com o dia cancelado mostrado como cancelado" (seção 5),
"premissa 35 — continua na lista" e "~97" (seção 9, 2b) — todos trocados. Ficaram de pé, de
propósito: as perguntas respondidas (Q1, Q4, Q6) e os blocos de conferência anteriores.

**Perguntas.** Nenhuma nova. **Reescrita: Q3** — com o desconto sobre o total, a pergunta passa a
dizer o que acontece com as duas linhas "Valor da Apresentação" e "Logística e Transporte" (A e C:
cheias, somam o "de"; B: com o desconto, somam o valor final), e que num pedido de vários dias o
valor de cada opção é o do pedido inteiro; recomendação igual (A). Conferidas e sem mudança de
base: Q2, Q5, Q7, Q8. Abertas: **Q2, Q3, Q5, Q7 e Q8** (cinco).

**Para quem consolida** (este papel só edita o plano 3b): o `DUVIDAS.md` regera o bloco 3b (Q1 e
Q4 respondidas; Q3 com o texto novo; cinco abertas). O `ENCAVALAMENTO.md` diz "G (~97: ~40 na
noite do desconto, ~57 na dos dias)" e "7" dúvidas na linha da 3b — passam a "~99 (~41 e ~58)" e
"5"; a lista "Antes da noite 4: 3b-Q1 e 3b-Q4" já foi cumprida. O plano **1b**: (a) o "passar a
venda para outro dia" não move a coluna da premissa 28 daqui, se ela existir; (b) com a DRE pelo
mês do principal, o corte do 1º dia leva a receita e os cachês do grupo para o mês do novo
principal quando ele cai noutro mês — a 1b diz se é isso, porque a resposta do dono fala em
"mesmos valores e datas"; (c) a premissa 36 daqui (a devolução não vira desconto) vale também no
corte do 1º dia. O plano **1c**: a lista "Dias deste orçamento" é mais uma tela que segue a
1c-Q4, feita aqui; se a confirmação aberta lá sobre "Mostrar cancelados" listar as telas que
ficam com o botão, esta não entra.

**Tamanho.** ~97 → **~99 tarefas**, G (~41 na noite do desconto, ~58 na dos dias; verify de 44
para 46 cenários). Migration: não (salvo a coluna da premissa 28, decisão do plan). Dependência
da noite dos dias: só a 1b em produção.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial, base `main` em `f6ad283`. Reli as palavras do dono de cada resposta da
segunda rodada que toca este item — Q1 = A, Q4 = A, 1b-Q5 = B (e as perguntas que a 1b abriu
dela, Q13 e Q14), 1b-Q7 (e a Q12 que ela abriu), 1b-Q11 = B, 1c-Q2 = B, 1c-Q4 = A, 1c-Q5 = B e
3a-Q4 = A; a 1d-Q2 e a 1b-Q8 a Q10 não tocam — e li o plano inteiro atrás de cada assunto,
frase quebrada inclusive, com o plano 1b como está hoje (seção 4, "passar a venda", e Q12 a Q14).

**Infidelidades corrigidas**

1. **Cabeçalho e cenário 27** — diziam "1c-Q4 e 1c-Q5 = B". A 1c-Q4 é **A**, "e o cancelado sai
   também do histórico"; só a 1c-Q5 é B. Trocado nos dois.
2. **Seção 5 (`quote_ops.py`), seção 10 (tabela da P1 e parágrafo do tamanho) e a linha
   "Consequência no plano" da Q1** — davam como decidido que a quebra "Valor da Apresentação /
   Logística e Transporte" sai do bruto. A Q1 = A só tira o `total − transporte` sobre o valor
   final; se as duas linhas mostram o cheio ou o final é a **Q3**, aberta (o passo 9 e o cenário
   45 já diziam isso). Os quatro trechos agora dizem "do bruto, ou com o desconto nas duas linhas
   se a Q3 for B". Na Q1 só a "Consequência" mudou; Resposta e Leitura intactas.
3. **Premissa 31 e seção 9 ("o mês da receita")** — afirmavam que, cortado só o 1º dia, a receita
   e os cachês "passam" ao mês do novo principal. A resposta da 1b-Q5 diz "com os mesmos valores
   e datas" e não fala do mês; a 1b abriu a **1b-Q13** para isso. Os dois trechos citam a pergunta
   aberta e dizem só o que a regra de hoje faria.
4. **Premissa 24 e seção 9 (ensaio de cada dia SHOW)** — "cancelar só um dia SHOW cancela o ensaio
   daquele dia", sem exceção. Quando o dia cortado é o 1º e a venda passa adiante, a 1b abriu a
   **1b-Q14** (o ensaio passa ao novo principal ou cai). Citada nos dois; a seção 9 ganhou também
   a 1b-Q11 = B, que a premissa já tinha.
5. **Premissa 28, saída (b)** — "só o evento que aponta para o orçamento sem a coluna é o 1º
   dia" não vale com a 1b-Q5 = B: a 1b passa a venda ao dia vivo mais cedo, venha de onde vier,
   e ele pode ser um evento agrupado à mão (055), sem a coluna — o caminho que a própria seção 4.3
   indica para o "dia que já existe". Esse evento agora se lê por data + horário, como na (a).

**Restos de texto velho corrigidos**

1. **Seção 3 (recontar em produção)** — "os 2 BV em R$ de valor 10 (se viraram evento, a 3a herda
   o erro de digitação)" era de antes da 3a-Q4 = A: o que já virou evento fica como está; só o
   que virar evento depois do deploy leva o erro ao BV.
2. **Cenário 46** — o cenário 27c e a premissa 36 mandavam conferir a invariante do desconto
   "também no corte só do 1º dia (cenário 46)", e o 46 não a conferia. Ganhou desconto no
   orçamento e a asserção (o selo "N% de desconto" é o do antigo 1º dia; o "desconto concedido"
   não cresce).

**Perguntas.** Nenhuma nova, nenhuma removida; abertas: Q2, Q3, Q5, Q7 e Q8, com a numeração de
antes. **Ajustada: Q2** — o "Por que importa" ganhou uma frase: a comissão já paga quando a venda
muda depois é a **1b-Q12**, aberta (nasceu da 1b-Q7, "pensar em como será daqui pra frente");
opções e recomendação iguais. O 4.3 (botão do PIX) diz o mesmo, e o parágrafo da segunda rodada
na abertura da seção 7 cita as três perguntas da 1b que encostam aqui (Q12, Q13, Q14). A Q3
reescrita foi conferida: não reabre a Q1 (diz que o desconto só na apresentação é a opção
recusada), tem recomendação com motivo e as três opções, e cobre o pedido de vários dias pela
Q4 = A. A base da Q5, da Q7 e da Q8 não mudou.

**Conferido e de pé.** Q1 = A: passo 6 (o desconto é o último passo, depois da nota), 6a, 7 (o
PIX sobre o mesmo bruto), 8 e 9; `transport_value` e o "Detalhamento do transporte" cheios;
cenários 2 e 45; o exemplo da Q8 (R$ 2.400 por R$ 2.200) sobre o total. Nenhum resto da B
(desconto só sobre a apresentação): "apresentação" e "Q1 = B" só aparecem na pergunta, na Q3,
no passo 9 como a opção recusada e nos blocos de registro. Q4 = A: `dias` do `quote` sem valor;
mensagem e PDF com um bloco por dia e um total por opção (passo 9, premissa 38); card Resultado,
orçamento gerado, prefill e Novo evento sem valor por dia; cenários 5, 9 e 42. Nenhum resto da B
(preço por dia) nem da C (um total só, sem as opções de 1h a 4h). O subtotal do dia na memória de
cálculo — interna, à comercial — fica como premissa 38, dita às claras: não chega à cliente nem à
tela de cancelar (premissa 37). 1b-Q5 = B: a guarda conta o principal (4.2), a lista vai com o
orçamento (4.3), o 1:1 (4.6), as premissas 13, 28 e 36, `casting_ops.py` na seção 5 (`:320` e
`:324` reabertos: leem `entry.has_show` do pedido) e o ponto (c) da seção 9 batem com o desenho
da 1b (`passar_venda`, dia vivo mais cedo, a coluna da premissa 28 fora do que passa). 1c-Q4: a
lista sem o dia cancelado, o portal (`portal_ops.py:353-355`) e o alerta "Já na agenda"
(`quote_ops.py:654-656`) reabertos. 1c-Q2: o seletor de grupo e o endpoint recusam cancelado.
1c-Q5 e 1b-Q11: citadas, sem regra daqui. As linhas "Resposta do dono" e "Leitura" da Q1, da Q4
e da Q6, e as cinco em branco, estão como foram gravadas (conferidas contra o `DUVIDAS.md`).

**Para quem consolida** (este papel só edita o plano 3b): o `DUVIDAS.md` regera o bloco 3b (a Q2
com a frase da 1b-Q12). Tamanho e migration sem mudança (~99, G; migration não, salvo a coluna
da premissa 28).

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. Nenhuma linha "Resposta do dono" ou
"Leitura" tocada; nenhuma pergunta nova nem reescrita; cada mudança no corpo está marcada
"costura de 06/10". Tamanho igual.

- **A 1b-Q14 saiu na conferência da 1b** e estava aqui como aberta em três lugares (abertura da
  seção 7, premissa 24, seção 9): agora, no corte só do 1º dia, o ensaio dele cai junto e não
  passa ao novo principal (1b-Q5, "como um dia qualquer"; 1c-Q3), com o sino à equipe de Ensaio.
  Na seção 9, "aviso a quem marcou o ensaio" virou "à equipe de Ensaio" (1b-Q11 = B).
- **1b-Q13**: as duas citações (premissa 31 e seção 9) passam a dizer o que ela cobre depois da
  conferência da 1b — o mês na DRE **e** o do BV na Planilha (a comissão EducaManto saiu dela).
- **Painel "Grupo comercial"** (premissa 35 e seção 9, 1c): na mesma aba da lista "Dias deste
  orçamento", a 1c também tira o dia cancelado do painel do principal vivo — a lista e o painel
  ficam iguais; a premissa 35 dizia que o cancelado só aparece na página de Cancelamentos (a 1c
  mantém também o card do período e a tela dele); o botão "Mostrar cancelados" ganhou o número,
  **1c-Q6**.
- **Seção 9, 1c**: a recusa de agrupar cancelado em `validar_agrupamento` ficou com a 1b (os dois
  planos já diziam), não com a 1c.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

Base `main` em `f6ad283`; respostas do bloco "Terceira rodada de 13/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` e das linhas "Resposta do dono" daqui. Quatro são daqui (Q2 = C,
Q3 = A, Q7 = nenhuma das três, Q8 = B); de fora, só foram citadas a 1b-Q12 = B, a 1b-Q13
(parcial, com a 1b-Q15 aberta) e a 1c-Q6 = A, que não mudam o desenho. As linhas "Resposta do
dono" e "Leitura" não foram tocadas; as quatro ganharam a linha "Consequência no plano", e a da
Q1 um adendo (dizia "se a Q3 for B"). Os blocos acima ficam como registro: onde divergem, vale
este. Lido no código para a Q7: `quote_ops.py:58-130` (entrada), `:345-372` (acréscimos, nota e
duração extra), `:421-428` e `:450-495` (mensagem e PIX); `AcrescimosEditor.tsx` inteiro;
`app/educamanto/quote_ops.py:109-156`; `EventCreatePage.tsx:280-307`;
`orcamento_evento_ops.py:290-296`; `constants.py:35-46`. Contado no espelho pelo `sql_ro.py`
(consultas na seção 3).

**Q8 = B — o desconto é bilateral.** Contrato de entrada com `desconto_valor` e
`desconto_duracao`; saída com o % exato e o texto arredondado; passo 6 (a duração digitada sai
com o valor exato, as outras com o mesmo %); validação; snapshot e "Recalcular"; bloco
"Desconto" da calculadora com os dois campos; premissa 40; cenário 47. +4 na P1.

**Q3 = A — "de/por", o desconto arredondado e o 5% sozinho.** Passo 9 com as frases (as duas
linhas "Apresentação" e "Transporte" cheias, somando o "de"; "desconto de N% aplicado"; o bloco
do PIX nos dois casos); passo 7 e 4.3: o campo do desconto **nasce vazio** e o 5% continua no
bloco do PIX — a resposta ("ele faz o cálculo de 5% automaticamente… ainda segue valendo o
padrão dos 5%") é o PIX de hoje, e nascer em 5% baixaria o preço do cartão e da reserva; o
"vale o maior" (D4) compara o % exato. A seção 3 ganhou o dado que sustenta isso: dos 17
descontos acima de 5% desde junho, só 8 são à vista. Premissa 39 (uma casa, para baixo:
"8,3%"); cenário 3 com as frases; seções 2 e 3 sem o "[Q3]". Tamanho igual.

**Q2 = C — o PIX à vista no evento a comercial digita.** Saiu o botão "Aplicar PIX à vista" da
opção A: o estado da seção 4.3 que o desenhava foi reescrito; o Novo evento diz "sem botão";
`pix_pct` saiu do prefill (4.2); `ValoresBlock.tsx` passou a "nada" (seção 5); a seção 9 (3a)
trocou "o botão da Q2 = A" pela venda digitada; o verify cruzado digita a venda do PIX. Com a
1b-Q12 = B, a venda que desce depois da comissão paga (o PIX digitado depois) não desconta. −1
na P1.

**Q7 — o acréscimo manual uma vez, o BV sobre tudo isso.** O que existe hoje (lido, não
suposto): todo acréscimo em % — o BV inclusive — incide sobre o mesmo total de antes dos
acréscimos, sem um ver o outro (`quote_ops.py:357-358`); a duração extra é `total de 4h ÷ 4 ×
horas` com acréscimos e nota dentro (`:370-372`); e o BV **pode** ser digitado em reais (a
caixinha "%" nasce desmarcada, `AcrescimosEditor.tsx:50-60`, `:70`). Aplicado:

- 4.1, passos 3 e 4: por coluna, a base (apresentação + transporte); os acréscimos manuais que não
  são BV (em R$ uma vez, em % sobre a base); o BV em % sobre a base **com** eles; a nota no fim;
  o desconto depois. Na duração extra a régua vale só para a base, e o resto da conta é o mesmo.
  Passo 6a: o BV cheio da extra. Contrato com `base_4h`.
- Premissa 42 nova: o "Outra (h)" do Novo evento deixa de fazer a régua sobre o total no
  navegador; uma função no servidor, sobre a `base_4h` congelada, dá o preço de 5 a 12 horas
  (`extra_por_horas` no prefill) — e serve à 3a para o BV de uma duração que não está no
  orçamento. Premissa 41 nova: o que a resposta não diz (o "Outro" em % continua sobre a base;
  vários BVs não se veem; o transporte continua na régua, porque a C não foi escolhida).
  Premissas 19 e 20 sem "depende da Q7".
- Números novos (seção 3): o preço muda em **9** orçamentos com BV em % e outro acréscimo (sobe)
  e em **8** de duração extra com acréscimo em R$ (cai); nenhum dos 9 virou evento; orçamentos
  salvos não mudam (4.6). Paridade (cenário 1) com essas exceções listadas e conferidas pela
  fórmula; cenários 4 (sem o "BV de R$ 100 fixo") e 48 a 50.
- **EducaManto:** a contratação Manto usa a mesma função e o mesmo editor — a regra vale lá;
  nenhum dos 39 orçamentos do espelho tem acréscimo nem duração acima de 4h na contratação Manto
  (4.1 e seção 9, 2b).
- **3a:** a função do BV que acompanha não muda; muda o BV cheio (`valores_brl`), que passa a ser
  o % sobre tudo; a premissa 7 de lá ("R$ 100 em 6h = R$ 150") cai; a conta inversa vale só para
  orçamento salvo antes (seção 9).
- +3 na P1.

**Pergunta nova: Q9** (nasceu da resposta de 13/10) — o BV digitado em reais, que a calculadora
aceita hoje (2 orçamentos, os dois de valor 10, um virou evento), continua existindo?
Recomendado: A (só em %; os antigos ficam como foram cotados). Opções A–C; resposta em branco.
Por ela, a validação (4.1), o editor (4.3, seção 5) e o cenário 50 estão marcados **[Q9]**.

**Varredura do plano inteiro** atrás das opções não escolhidas, frase quebrada inclusive:
"[Q2] decide se o PIX à vista ganha um atalho" (4.3), o estado "[Q2 = A] o botão 'Aplicar PIX à
vista'" (4.3, reescrito), "só se [Q2] pedir o atalho" (seção 5), "atalho do PIX se a Q2 pedir"
(seção 10), "pelo botão da Q2 = A daqui" e "o botão daqui só põe o valor" (seção 9), `pix_pct` no
prefill (4.2); "como as duas linhas aparecem é a [Q3]" (seção 2), "encontra a [Q3]" (seção 3),
"se a Q3 pedir o valor final sem o cheio" e "As frases do desconto são a [Q3]" (passo 9), "o
número que a Q3 manda mostrar — o cheio (A e C) ou o final (B)" (cenário 45), "se a Q3 for B"
(seção 5 e Consequência da Q1); "a consequência está na [Q8]" (seção 3), campo "Desconto (%)"
só em % (4.3); "fica como está até o dono responder a [Q7]" (passo 4), "depende da [Q7]" (6a e
4.3), "Se a [Q7] for B ou C" (EducaManto), "Q7-B" (premissa 20), "da Q7" (premissa 19), "ou com a
Q7 respondida B" (seção 9), "BV de R$ 100 fixo … + 400" (cenário 4); "Restam cinco perguntas"
(resumo); "1b-Q13, aberta" (premissa 31 e seção 9) — todos trocados. Ficaram de pé, de
propósito: as perguntas respondidas (Q2, Q3, Q7 e Q8, opções inclusive, e o "Por que importa"
da Q2, que cita a 1b-Q12 como aberta) e os blocos de registro acima.

**Perguntas.** Abertas: **Q5** e **Q9** (nova). Nenhuma reescrita.

**Para quem consolida** (este papel só edita o plano 3b): o `DUVIDAS.md` regera o bloco 3b (Q2,
Q3, Q7 e Q8 respondidas; Q9 nova; duas abertas). O `ENCAVALAMENTO.md` diz "G (~99: ~41 na noite
do desconto, ~58 na dos dias)" e "5" dúvidas na linha da 3b — passam a "~106 (~48 e ~58)" e
"2". O plano **3a**: (a) a seção 2 de lá ("o % incide sobre o total antes dos acréscimos… é a
D2") passa a valer só para orçamento salvo antes do deploy — o novo tem o BV sobre os acréscimos
(Q7); (b) a premissa 7 de lá cai (o BV não escala com a duração extra; o BV em reais é a 3b-Q9);
(c) o BV de uma duração que não está no orçamento vem da função da premissa 42 daqui, não de
"÷ 4 × horas"; (d) a seção 9 de lá cita o "Aplicar PIX à vista" na edição — o botão não existe
(Q2 = C), a B10 vale para a venda digitada; (e) se o BV em % lançado à mão no evento (3a-Q5) vê
os outros acréscimos do evento, como agora no orçamento, o 3a confere. O plano **2b**: a regra da
Q7 e a Q9 valem na contratação Manto do EducaManto (mesma função, mesmo editor); nenhum preço
salvo muda. O plano **6b**: nada a construir; o BV gravado continua sendo o que a 6b soma (passa
a ser maior quando há outro acréscimo), e o "desconto concedido" do evento mistura o negociado e
o PIX digitado — separar os dois só pelo orçamento.

**Tamanho.** ~99 → **~106 tarefas**, G (~48 na noite do desconto, ~58 na dos dias; verify de 46
para 50 cenários). Migration: não (salvo a coluna da premissa 28, decisão do plan). Dependência
da noite dos dias: só a 1b em produção.

### Conferência das respostas de 13/10/2026 (terceira rodada)

Revisor de fidelidade, contra as palavras do dono das três rodadas (linhas "Resposta do dono" e
"Leitura" intactas; nenhuma pergunta aberta mexida; Q5 e Q9 seguem abertas, numeração intacta).

**Q8 = B — fiel.** "Ou digita o valor e mostra a porcentagem, ou digita a porcentagem e calcula o
valor": contrato com `desconto_valor`/`desconto_duracao`, a duração digitada sai exata, as outras
com o mesmo %, a tela mostra o outro número (passo 6, 4.3, cenário 47) — é a opção B à letra.

**Q3 = A — fiel; nada a perguntar.** O ponto a conferir era o campo do desconto nascer **vazio**,
com o 5% num bloco à parte, diante de "ele faz o cálculo de 5% automaticamente… o vendedor
altera, dando mais desconto… ainda segue valendo o padrão dos 5%". A leitura do aplicador se
apoia no texto da própria opção A escolhida: o bloco do PIX tem o caso "negociado menor que 5% →
o valor com 5% e a frase de hoje", que só existe se o negociado não nasce em 5%; o 5% automático
é o PIX à vista de hoje (D4: vale o maior), e "altera, dando mais desconto" é digitar um % maior,
que o PIX acompanha. Nascer em 5% baixaria cartão e reserva em todo orçamento — preço novo que a
resposta não diz. Acrescentei essa âncora no passo 7 (4.1), para o spec não reabrir a leitura.

**Q2 = C — fiel, sem resto.** Varrido: nenhum botão "Aplicar PIX à vista", nenhum `pix_pct` no
prefill, `ValoresBlock` sem mexida; o que sobra do botão está só nas opções da Q2 e nos blocos de
registro.

**Q7 — fiel na ordem; a premissa 41 conferida.** A ordem nova (base → acréscimos manuais, em R$
uma vez → BV em % sobre tudo isso → nota, D2 → desconto) é a frase do dono; a nota depois do BV
segue a D2 e é a ordem de hoje (`quote_ops.py:345-368`, lido por `git show HEAD:`: acréscimos e
depois a nota). A premissa 41 decide três coisas que a resposta não diz, e as três ficam **como
hoje** (nenhum preço muda por elas) — por isso premissa, não pergunta. Contei no espelho
(`sql_ro.py`) e gravei na premissa: (a) "Outro" em % junto de "Outro" em R$, **1** orçamento; BV
em % junto de outro acréscimo em %, **nenhum**; (b) mais de uma linha de BV, **nenhum**; (c) o
transporte na duração extra, 27 dos 107, como hoje. Reescrevi o (c): a resposta foi "nenhuma das
três", então "a C não foi escolhida" vale tanto quanto "a A e a B não foram" — o argumento é que
as palavras falam do acréscimo digitado e do BV, não do transporte que a calculadora soma.

**Q9 (nova) — de negócio, bem formada.** O contexto da rodada pedia exatamente isto ("se hoje a
calculadora permite BV digitado em R$, o que acontece com ele é decisão a perguntar"); não reabre
a Q7, tem Recomendado com motivo, opções A–C e resposta em branco. Fica.

**Restos corrigidos.** Seção 10, parágrafo da segunda rodada: "se a Q3 for B" ganhou a marca de
que a Q3 saiu A (o parágrafo é registro, não foi reescrito).

**Fiel**: sim. Infidelidades: nenhuma. Perguntas ajustadas: nenhuma.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; Q5 e Q9 seguem abertas, com as mesmas opções e recomendações.
Mudanças marcadas "costura de 13/10".

- **A 1e não era citada** neste plano (só a 1b-Q12, como "respondida B"). Entrou um bloco na seção
  9: o desconto é porta da comissão paga; a 1e vem depois da noite do desconto (restrição 23) e
  leva o caso no verify dela (cenário 12); nada muda aqui. A seção 9 da 1e diz o mesmo — dizia
  "depois ou junto", corrigido na conferência de lá.
- **3b-Q9 × 3a-Q7**: a Q9 dizia que o BV do evento "é do item 3a" sem o número; agora cita a
  **3a-Q7** (que recomenda valer lá o que se responder aqui). As duas não se contradizem.
- **1b-Q15** — conferida (abertura da seção 7, premissa 31, seção 9): citada como a 1b a dá.
- **Hotfix da taxa e do vendedor** (1e): não toca a calculadora.

**Fora deste arquivo**: `ENCAVALAMENTO.md` — 3b ~106 (~48 + ~58), 2 abertas (Q5, Q9).

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo, com Edit; código só leitura por `git show HEAD:` (`quote_ops.py:89-91`,
`:311-372`, `:455-470`; `transport.py:1-60`; `casting_ops.py:295-310`; `routes.py:3155-3168`;
`AcrescimosEditor.tsx` inteiro); banco pelo `sql_ro.py` (os 2 orçamentos de BV em reais, 1277 e
1784: só o BV, sem duração extra). Linhas "Resposta do dono" e "Leitura" intactas; a Q5 e a Q9
ganharam "Consequência no plano". Acréscimos marcados "(quarta rodada)"; texto superado riscado._

**Q9 = B** ("sim, mas reformulado para funcionar com todas essas mudanças atuais"). O BV em reais
continua na calculadora. Aplicado na ordem da Q7:
- **Onde entra** (passo 3): no **passo do BV** — depois dos acréscimos manuais, antes da nota —,
  inteiro, uma vez por coluna; **não** junto dos acréscimos manuais, onde seria base do BV em %
  (um BV sobre outro BV, o que a premissa 41b recusa). Com um BV só no orçamento (todos os do
  espelho) o preço é o mesmo nos dois lugares; a nota vem depois, como no em % (D2). Premissa 44.
- **Duração extra** (passo 4) e **"Outra (h)"** (premissa 42): uma vez em toda duração — R$ 100
  em 6h continua R$ 100.
- **Encolhe com o desconto** (passo 6a): BV cheio = o valor em toda coluna (`valores_brl = [v, v,
  v, v]`), e `bv_*`/`bv_pix_*` pela mesma `bv_que_acompanha` — ela não distingue % de reais.
- **Snapshot**: a linha fica como digitada (`is_percent: false`), nenhuma chave nova; o
  "Recalcular" a reabre em reais. **Proposta**: nada muda — o BV, em % ou em reais, continua fora
  da mensagem e do PDF, dentro do total e do "de/por".
- **A linha nasce em %**: linha nova cujo tipo é BV e troca de tipo para BV marcam o "%"
  (`AcrescimosEditor.tsx:33-35`, `:70` — hoje toda linha nasce desmarcada); vale também na
  contratação Manto do EducaManto (mesmo editor).
- **Verify**: cenário 1 — os 2 antigos **não** são exceção da paridade (mesmo preço); cenário 4
  ganhou o caso do BV de R$ 100 + urgência de R$ 300 (`+ 400`, uma vez cada); **cenário 50
  reescrito** (preço, extra, desconto, BV em reais junto do em %, nota, os 2 antigos; mutações);
  verify cruzado repetido com o BV em reais; portão de tela com a linha nascendo em %.
- **Resto da A/C tirado**: a recusa do BV em reais na validação, o "Recalcular" que convertia em %
  com aviso, o "sem a caixinha R$" (seção 5), os "[Q9]" da seção 4.1, 4.3, EducaManto e cenários,
  o "conforme a Q9" da P1 e do resumo. As opções ficam só na própria Q9.

**Q5 = A** ("os adicionais de equipe são mantidos, mas o veículo fica de fora. Mas, sendo
honesto, costuma ser raro ser fora de SP e não cobrar transporte. A não ser que o transporte seja
pago pela cliente."). Fixado: sai só o veículo; ficam o adicional por pessoa e o de show, e o teto
de cachê do dia leva o adicional. **A observação do dono foi registrada e o desenho a
reaproveita**: a conta da A já existe para o pedido inteiro — o "deslocamento por conta da
contratante" da 262 (`aplicar_deslocamento_cliente`, `transport.py:37`). Em vez de um "transporte:
não" novo, o dia ganha a mesma chave (`deslocamento_responsavel`, ausente = a do pedido; contrato
4.1) e passa pelo mesmo trecho: conta (passo 1), prefill (`transport_value`, 4.2), carrinho do
motorista em zero (`casting_ops.py:301-305`, premissas 13 e 27), rótulos do seletor da 262 no
editor de dias (4.3). Novo é só texto: a linha "_O deslocamento deste dia é por conta da
contratante._" no bloco do dia que difere do pedido (passo 9, premissa 43). Seção 2 ganhou o que
a 262 faz hoje; seção 5, `transport.py` sem mudança; cenário 7 reescrito com mutação.

**Coerência com a 3a sobre o BV em R$ — conferida.** (a) Calculadora → evento: o `valores_brl`
da linha em reais é o valor em toda coluna; a B1 da 3a o lê (e, fora das colunas, a função da
premissa 42 daqui o devolve uma vez); a B3 de lá grava `bv_que_acompanha(cheio, venda, bruto)` —
o `bv_Xh` daqui é o que o evento grava quando a venda é o total. (b) No evento (3a-Q7 = B) o BV à
mão aceita reais e %; o em reais fica fora da base do em % (B6 de lá = premissa 41b daqui) e
acompanha a venda que muda depois (B10 de lá) — a mesma regra que a Q9 = B dá aqui ("encolhe com
o desconto como o BV em %"). (c) **A função do BV proporcional é uma só**: criada na 3a (B2),
reusada no passo 6a, com `bruto_Nh` como denominador quando existe; nenhuma das duas respostas a
muda. Seção 9 (3a) ganhou o bloco; o (c) antigo de lá ("se o BV em reais continua existindo é a
Q9") fica respondido.

**Outras da quarta rodada que este plano citava**: a **1b-Q15 = A** ("DRE do mês novo": a receita
vai ao mês do novo 1º dia) — premissa 31 e seção 9 deixaram de dizer "aberta"; a 3b só cria os
dias. As da 1c, 6a e 1e não tocam a calculadora nem os dias.

**Perguntas**: nenhuma nova; **nenhuma aberta** (Q1–Q9 respondidas).

**Tamanho**: **~106 tarefas**, G — igual (a Q9 = B custa o +1 que a A estava contada; a Q5 = A
era a recomendada, e reaproveitar a 262 não soma); ~48 na noite do desconto, ~58 na dos dias;
**50 cenários** (7 e 50 reescritos). Migration: não (salvo a coluna da premissa 28, decisão do
plan). Dependência da noite dos dias: só a 1b em produção.

**Para quem consolida**: `DUVIDAS.md` — Q5 e Q9 respondidas (a Q9 junto da 3a-Q7, as duas B);
a 3b sai da lista de abertas. `ENCAVALAMENTO.md` — 3b ~106 (~48 + ~58), **0** abertas.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
numeração intacta. Marcas "(conferência da quarta rodada)"._

- **Q9 = B — a ordem do BV em reais na conta: fiel.** A opção escolhida diz "entra uma vez, por
  cima do valor (não se multiplica na duração extra), e encolhe com o desconto como o BV em %"; o
  passo 3 o põe no passo do BV (depois dos acréscimos manuais, antes da nota), o passo 4 uma vez
  na extra, o 6a pela mesma `bv_que_acompanha`. Pô-lo no passo do BV e não junto dos acréscimos
  manuais não é decisão nova: a D2 diz "10% do preço antes do BV e da nota" (um BV não entra na
  base de outro), e com um BV só — todos os orçamentos do espelho — o preço é o mesmo nos dois
  lugares. A nota depois do BV é a D2. A linha nascendo em % é a própria opção B.
- **Q5 = A — fiel.** Sai só o veículo, ficam os adicionais e o teto de cachê do dia os leva; o
  reaproveitamento da 262 está na Leitura do dono ("na prática, é o 'deslocamento por conta da
  cliente' da feature 262") e não muda número nenhum da A. A frase nova da proposta para o dia
  (premissa 43) fica como premissa de texto, a conferir no clarify, como o plano já diz.
- **Resto corrigido — a 3a-Q7 citada para uma decisão que ela não toma.** Premissa 44 (c), seção
  9 (bloco da quarta rodada) e o verify cruzado diziam que o BV em reais **lançado à mão** no
  evento acompanha a venda que muda depois "pela 3a-Q7 = B". A conferência da 3a tirou isso de lá:
  as palavras da 3a-Q7 ("tanto em real quanto porcentagem") não decidem, e virou a **3a-Q8**
  (aberta, recomendada: acompanha). Aqui só a citação muda; a calculadora e o BV que vem do
  orçamento (3a-Q1 = B, 3b-Q9 = B) não dependem dela. O parágrafo "Coerência com a 3a" do bloco
  acima, item (b), fica superado nesse ponto.
- **Fiel**: 1b-Q15 = A (premissa 31 e seção 9), e o resto da quarta rodada não toca a calculadora.

**Resumo**: 0 infidelidades, 0 decisões novas viradas pergunta aqui (a do BV à mão é da 3a-Q8),
1 resto corrigido (3 lugares), nenhuma pergunta nova, **nenhuma aberta**. Fiel depois da
correção: sim.

### Respostas do dono aplicadas — 13/10/2026 (sexta rodada)

Nenhuma dúvida daqui foi respondida (não havia aberta). Duas respostas de outros planos tocam este:
**2b-Q1** = B e **3a-Q8** = A. Só leitura no código (o endpoint e o grupo citados na seção 4.2 e na
seção 9 já estavam conferidos; nenhuma citação nova de `arquivo:linha`).

- **2b-Q1 = B — "Nascem juntos, agrupados automaticamente."** Os dias do orçamento EducaManto nascem
  todos de uma vez, agrupados, venda no 1º dia, equipe em todos; a opção escolhida diz que isso
  "antecipa para o 2b o mecanismo da D5 — o 2b fica maior e o 3b passa a depender dele". A regra
  da calculadora comum não muda; muda **quem constrói e quem reusa**. Seção 9 (bloco 2b): separei
  a **peça comum** (criar o dia do grupo sem saber de qual orçamento veio — Google com a trava,
  núcleo sem venda, vagas de uma lista dada, validação antes do insert, `agrupar` com a comissão
  injetada, o lock do clique duplo, as recusas 409 e os estados de "tentar de novo") da **ponta da
  calculadora** (P2 inteira; o índice `dia`, o sub-snapshot, tipo, fora de SP e km, motorista,
  premissa 28, o card, a fase 2 e "Dias deste orçamento"), e escrevi as duas ordens possíveis: **a
  letra da opção** (a 2b sobe antes e constrói a peça comum; a noite dos dias reusa e passa a
  depender da 2b em produção — na ordem A de hoje, inverte as noites 6 e 7) ou **a ordem de hoje**
  (a noite dos dias constrói, a 2b reusa e depende dela). Não decidi pela 2b nem pela ordem: é do
  `ENCAVALAMENTO.md`. A ponta do EducaManto (ligar o lote às datas e à equipe da página) deixa de
  ser "tarefa a mais de quem subir depois" e passa a ser da 2b. Cabeçalho ("Depende de"), seção 9
  (bloco 2b e "Ordem" da 1b), seção 10 ("Antes do specify" e o tamanho).
- **3a-Q8 = A** (só citação): o BV em reais lançado à mão no evento acompanha a venda, para baixo e
  para cima, enquanto a pagar; os três lugares que a davam como aberta (cenário da seção 6, seção
  4.3 e seção 9) dizem agora a resposta. A calculadora não muda.
- **Perguntas novas**: nenhuma. **Abertas**: nenhuma.
- **Tamanho**: **~106** se a noite dos dias vier antes da 2b (ordem A de hoje); **~99** se a 2b
  subir antes e construir a peça comum (−7 na P3: ~51 na noite dos dias); a noite do desconto fica
  em ~48; 50 cenários nas duas.
- **Recados (não editados aqui)**: **2b** — a peça comum de criar o dia do grupo, se a 2b a
  construir, nasce sem saber do orçamento (data, horário, vagas, principal) para a calculadora
  reusar; e a ponta do EducaManto é dela. **`ENCAVALAMENTO.md`** — decidir a ordem 2b × noite dos
  dias (a letra da 2b-Q1 = B põe a 2b antes: inverter 6 ↔ 7 na ordem A, com a 2b já depois da 1b;
  ou manter e registrar que a "antecipação" não acontece); 3b ~106 ou ~99; a noite 7 deixa de
  dizer "reusa o criar o dia do grupo da noite 6" se a ordem inverter.

### Conferência das respostas de 13/10/2026 (sexta rodada)

_Revisor de fidelidade; cabeçalho, resumo, 4.2, seção 9 (blocos 2b e 3a) e seção 10 lidos.
Nenhuma linha "Resposta do dono"/"Leitura" mexida (não havia aberta aqui)._

- **2b-Q1 = B** ("Nascem juntos, agrupados automaticamente"): a regra da calculadora comum não
  muda, e o plano não decidiu a ordem sozinho — deixou as duas saídas ao mapa. Fiel. O que faltava
  era o fecho: a 2b adotou a ordem de hoje (premissa 35 de lá) e o mapa a mantém — feito na
  costura, abaixo.
- **3a-Q8 = A**: citada à letra nos três lugares (cenário da seção 6, 4.3, seção 9). Fiel.
- **Decisão de negócio virada pergunta**: nenhuma. **Restos**: nenhum. **Fiel**: sim.

### Costura entre planos — 13/10/2026 (sexta rodada)

_Recados do topo da seção 9 da 2b; só este arquivo (Edit)._

- **Ordem**: na variante A, recomendada e mantida no `ENCAVALAMENTO.md`, a noite dos dias daqui (6)
  constrói a peça comum de criar o dia do grupo e a 2b (7) reusa; a "antecipação" da letra da
  2b-Q1 = B não acontece; esta noite não depende da 2b. Tamanho **~106** (o ~99 só se a ordem
  mudar). Cabeçalho ("Tamanho", "Depende de") e seção 9 (bloco 2b).
- **A ponta `educamanto` no endpoint dos dias**: registrada na 4.2 — o corpo ganha `educamanto?:
  {pagina, sessoes}`, que troca `dias_adicionais`/`orc_caches` pelas funções da 2b; as guardas e
  recusas daqui valem iguais; o dia do musical pede ensaio e manda o e-mail ao Ensaio, como o dia
  de SHOW. Tarefas na 2b (+~3), não aqui.
- **"Criar este dia" e "Dias deste orçamento"** servem também ao principal do musical, com os dias
  da página (a 2b liga) — seção 9.
- **Contradição de negócio**: nenhuma.

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só Edit. Recado da 2b (topo da seção 9 de lá, "3b")._

- **2b-Q19 citada junto da premissa 24** (o ensaio de cada dia SHOW): a pergunta fica **na 2b**
  (um lugar só; aqui só aponta), recomendada B. Com a B a premissa 24 e o cenário 44 ficam como
  estão; a partir da 2b (noite 7), o ensaio ligado a outro dia só perde o dia cancelado e cai com o
  último (2b-Q14 = A, Q15 = B). Com a A, o grupo de SHOW passa a ser lido como um só, como o do
  musical. Premissa 24, seção 9 (bullet do ensaio de cada dia), cenário 44 e a abertura da seção 7.
- **Ordem**: igual (noite 6). **Tamanho**: igual (~106) — a leitura do grupo, se a Q19 sair A, é
  tarefa da 2b (+1 lá). **Abertas aqui**: nenhuma.

### Costura da oitava rodada — 13/10/2026

_Recado da 2b (topo da seção 9 de lá, "Recados da oitava rodada", 3b); só este arquivo, por
trecho. Nenhuma pergunta daqui foi respondida nesta rodada._

- **2b-Q19 respondida com regra nova** ("Se tem apenas um ensaio para os 5 dias, significa que é
  apenas 1. Agora se vários forem marcados e associados, significa que são diferentes ensaios"),
  lida pela 2b para o SHOW de vários dias e para o musical. Ajustados os quatro lugares que a
  citavam: **premissa 24** (continua: cada dia SHOW pede ensaio e manda o e-mail; a leitura do
  grupo é da 2b, noite 7 — o ensaio único vale para todos os dias, as "4 pendências" viram uma; com
  vários, cada um os seus; o cancelamento de um dia derruba só o ensaio que era só dele), **abertura
  da seção 7** (a 2b-Q19 respondida; encosta a 2b-Q21, aberta lá), **seção 9** (bullet do ensaio
  de cada dia SHOW: a regra a partir da noite 7 e o passo de subida da premissa 43 da 2b para os
  ensaios marcados entre as noites 6 e 7) e **cenário 44** (vale até a noite 7; o caso depois da
  2b são os cenários 40, 44 e 45 de lá).
- **2b-Q21** (nova, aberta na 2b, recomendada C — a tela pergunta "Vale para: todos os dias / só
  estes dias" ao marcar o segundo ensaio do grupo): mora na 2b; aqui só aponta. Não muda esta
  entrega.
- **Código, tamanho e ordem**: nada muda aqui (~106; noite 6). A leitura do grupo e o "Vale para"
  são tarefas da 2b (+4 a 5 lá). **Abertas aqui**: nenhuma.

### Respostas do dono aplicadas — 14/10/2026 (nona rodada)

Nenhuma dúvida da 3b nesta rodada. A **2b-Q21** (que encosta aqui) foi respondida **C**, a
recomendada: no grupo de vários dias, o primeiro ensaio vale para todos os dias sem pergunta; ao
marcar outro num grupo que já tem ensaio, a tela pergunta "Vale para: todos os dias do grupo / só
estes dias", mostra o que muda e não salva sem a escolha; a escolha se muda depois, na tela do
ensaio. Tirada a marca de "aberta na 2b" nos quatro lugares que a citavam: **cenário 44** (o
"Vale para" de cada ensaio segue a C), **abertura da seção 7**, **premissa 24** e **seção 9**
(bullet do ensaio de cada dia SHOW). As menções em blocos anteriores da seção 11 ficam como
histórico. **Código, tamanho e ordem**: nada muda (~106; noite 6). **Abertas aqui**: nenhuma.

### Costura da nona rodada — 14/10/2026

A **6a-Q2** (a calculadora não pergunta o canal) tirou o 6a do snapshot, da calculadora e do
prefill do orçamento: seção 9, bullet 6a, reescrito — não há `canal_aquisicao` entre as chaves do
snapshot, e o 6a deixa de depender desta entrega (sobra contato só de arquivo no Novo evento,
`EventCreatePage.tsx`/`ValoresBlock.tsx`; quem subir depois faz o rebase). Nenhuma chave, função
ou cenário daqui mudou. **Tamanho, ordem e abertas**: iguais (~106; nenhuma aberta).
