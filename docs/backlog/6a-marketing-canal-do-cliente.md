# Marketing: "Como você conheceu a Manto?" (canal do cliente) — plano e dúvidas

> **Onda** 6 (6a) · **Nível** 1 (constituição VI: migration, mais de um domínio — agenda,
> formulários, clientes) · **Tamanho** M (_14/10, nona rodada:_ **~63 tarefas**, ~16 arquivos de
> backend, ~15 do app interno, 2 do público, 4 telas internas + o formulário público, 1 migration,
> 1 comando; a calculadora saiu; nenhuma regra de dinheiro — ver seção 10) · **Migration** sim
> (_nona rodada:_ **4 colunas** `NULL`, só DDL — a do orçamento saiu) · **Decisões que governam** D8 (1), D9
> · **Estado** planejado · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 ·
> **Conferido** ver seção 11 · **Respostas de 06/10** nenhuma dúvida daqui respondida; três respostas
> de outros itens tocam este (1d-Q1, 3a-Q1 e a regra do PIX do BV) — Q3 reescrita, seção 11 ·
> **Segunda rodada de 06/10** ainda nenhuma daqui respondida; a 1d-Q2 (filtrar "por onde as
> pessoas vieram" nas respostas do formulário) põe o canal da resposta num campo filtrável
> (premissa 32) e abre a **Q8**; 3a-Q4, 1b-Q5, 1c-Q2 e 1c-Q4 ajustam o texto — seção 11 ·
> **13/10** nenhuma daqui respondida; a 1c-Q7 = A (a tela do cancelado só consulta, menos valores e
> pagamentos) ~~trava o canal do cancelado~~ não diz se o canal, que mora no formulário de venda,
> trava: abriu a **Q9** (recomendada: só leitura, o desenho até a resposta) — seção 11 ·
> **13/10, quarta rodada** **Q9 = A** (o canal do cancelado só se lê — fixado, sem condicional);
> a 1c-Q11 = C deixa o **vendedor** editável no cancelado (pelo Superadmin, 1c-Q8 = A), então o
> canal trava sozinho, não "como o vendedor" — seção 11 · **14/10, nona rodada** **Q1–Q8
> respondidas**: o canal **vem do formulário da cliente** (pergunta obrigatória para ela) e chega
> ao evento quando o formulário é vinculado; não é obrigatório para salvar o evento (Q1); a
> **calculadora não pergunta** — nem a normal (Q2) nem a EducaManto (Q5), e tudo o que punha o
> canal no orçamento saiu; com BV e canal vazio o evento **sugere** "Indicação do buffet…" e o
> nome de quem recebe o BV vem do "Quem indicou?" (Q3 = B); lista fixa (Q4 = A); avisa a cliente
> que já fez festa, sem trocar (Q6 = B); lembrete só nos eventos criados depois da subida (Q7 =
> B); filtro na tela Formulários **e** coluna "Formulários" na aba do 6b (Q8 = D). Abriu a
> **Q10** (a resposta da cliente × o que a equipe escolheu) — seção 11

O dono passa a saber **por onde cada venda chegou**: o canal da lista D9 fica gravado no evento, e
é isso que o 6b soma depois. _(14/10, nona rodada.)_ A fonte é **a cliente**: "Como você conheceu
a Manto?" vira pergunta obrigatória dos dois formulários de pré-contrato, e a resposta chega ao
evento quando o formulário é vinculado — ao criar o evento a partir dele ou depois, por qualquer
caminho de vínculo. A calculadora de orçamento (a normal e a EducaManto) **não** pergunta. Para
quem usa, é um campo "Como conheceu a Manto?" no Novo evento e na aba Comercial, que vem
preenchido do formulário e que a equipe só preenche quando não há resposta da cliente (evento
sem formulário, vindo do Google…) — nunca obrigatório para salvar; com BV e canal vazio, o campo
sugere "Indicação do buffet, espaço ou cerimonialista". A resposta da cliente também guarda o
canal num campo que dá para filtrar e contar, inclusive a que nunca vira evento (1d-Q2): a tela
Formulários ganha o filtro, e a aba "Por canal" do 6b, a coluna "Formulários" (Q8 = D). Hoje não
existe canal em lugar nenhum (zero no CRM, zero nos formulários). Dúvida aberta: quando a resposta
da cliente e o que a equipe escolheu divergem, qual fica (Q10).

## 1. O pedido

Linha da tabela de ondas (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, §Features e ordem):

> | 6 | Marketing: canal do cliente | 1 | M | provável sim | D8 (1) + D9. Toca o snapshot do
> orçamento: depois da onda 3. |

Decisões do dono que governam (copiadas da tabela "Decisões do dono"):

> | D8 | Marketing | Três peças: (1) canal "Como você conheceu a Manto?" no orçamento, levado ao
> evento, e a mesma pergunta no formulário de pré-contrato; (2) canal no Gasto Extra de marketing;
> (3) a tela Desempenho mostra gasto, orçamentos, eventos, faturamento e custo por cliente por
> canal, com o **BV como custo do canal parceiro**. O Kommo segue em uso, sem origem. |

> | D9 | Lista de canais | Aprovada: Instagram ou Facebook · Google (pesquisa ou anúncio) · Vi um
> show da Manto em outra festa · Indicação de amigo ou familiar · Indicação do buffet, espaço ou
> cerimonialista (+ "Quem indicou?") · Já fui cliente da Manto · Site da Manto · Outro (+
> "Qual?"). Anúncio e orgânico juntos de propósito. |

Deste item é só a peça **(1)** da D8. As peças (2) e (3) são o item **6b** ("Marketing: gasto por
canal e Desempenho"), que lê o que este item grava.

Do "O que é do dono, sem código":

> - **Agora**: criar a pergunta "Como você conheceu a Manto?" (lista D9) no editor de campos dos
>   formulários comum e corporativo. A feature de marketing lê a resposta depois; os dados começam a
>   se acumular desde já.

Do "Por que essa ordem":

> A onda 4 é a operação do evento; a 5 e a 6 não bloqueiam ninguém — e o marketing depende do
> snapshot do orçamento da onda 3.

Dos "Riscos transversais":

> - **Deploy cruzado**: campo novo no payload do portal, na gestão NFC e no snapshot do orçamento
>   nasce opcional no TypeScript e neutro quando ausente.

_O que a triagem acrescentou: mapear como uma resposta de formulário chegaria ao evento (298/126)
e como a chave da pergunta criada pelo dono seria reconhecida; mapear onde o canal entraria no
orçamento (calculadora + snapshot + PDF?), no evento e no cliente (CRM 165/094/258). O auditor de
marketing (256) já grava histórico de Meta/Google Ads — é vizinho, não fonte do canal do cliente._

**Respostas de 06/10/2026 que tocam este item** (dadas em outros planos; nenhuma dúvida daqui foi
respondida — as palavras do dono estão na seção 7 de cada plano):

> - 1d-Q1 = A (provável, com confirmação pedida na 1d-Q2, entre A e B — confirmada A na segunda
>   rodada, abaixo): "Como terá uma pergunta nova, ela deve agir como as outras. Aparece normal
>   nas respostas do formulário."
> - 3a-Q1 = B, com a definição do BV: "BV é um extra que a pessoa que indicou a Manto cobra de um
>   terceiro. Aí, quando a cliente nos paga, nós repassamos o BV para o intermediador." O BV nasce
>   na calculadora e acompanha o valor final na mesma proporção.
> - Regra nova da 3a: "é de extrema importância que, ao colocar na agenda um evento com BV, seja
>   obrigatório colocar o PIX de quem receberá o BV. Para que isso vá para a planilha de
>   pagamentos."

O que cada uma muda aqui: a 1d-Q1 não muda o desenho (a resposta de canal continua aparecendo nas
respostas do formulário como qualquer outra, e chega ao evento como **canal**, pelo caminho deste
item — seção 9); a 3a-Q1 muda o valor do BV que o 6b soma, e nada do que este item grava; a
definição do BV e a regra do PIX mudam a base da **Q3** (quem recebe o BV é quem indicou a Manto),
reescrita na seção 7.

**Segunda rodada de 06/10/2026 que toca este item** (de novo, nenhuma dúvida daqui respondida):

> - 1d-Q2 = A: "A, porém no futuro eu vou querer fazer filtros para ver por onde as pessoas
>   vieram, por exemplo, para análise de marketing. Então espero que seja possível mesmo com a
>   resposta não indo para o evento."
> - 3a-Q4 = A: "Não mexer no passado. Vamos tratar daqui para frente apenas. Todos do passado já
>   foram pagos, mas não quero ter que inputar agora."
> - 1b-Q5 = B: ao cancelar só o 1º dia, a venda (valor, vendedor, comprovantes, comissão, BV,
>   parcelas, nota, contrato) passa para o próximo dia que fica, com os mesmos valores e datas.
> - 1c-Q2 = B e 1c-Q4: formulário não se liga a evento cancelado; "Ver esses eventos cancelados
>   deve ser uma função apenas de uma parte específica do sistema".

O que cada uma muda aqui: a **1d-Q2** é a principal — o dono quer poder filtrar e contar o canal
a partir das próprias respostas do formulário, inclusive das que nunca viram evento. Hoje (e no
desenho de antes desta rodada) a resposta guarda o canal só como **texto** dentro do JSON da
resposta, e o 6a só o lia para levá-lo ao evento: dá para garimpar, não para filtrar. O canal da
resposta passa a ficar também num campo próprio da resposta (premissa 32, seções 4.2 e 4.3); se
alguma tela usa isso já nesta entrega é escopo e virou a **Q8**. A **3a-Q4** fecha a premissa 17
(não há BV do passado a gravar, então nada dele puxa canal). A **1b-Q5** faz o canal ir junto
quando a venda passa para outro dia (premissa 16, seção 9). A **1c-Q2** tira o cancelado do
vínculo de formulário (seção 4.3, item e) e a **1c-Q4** só toca a ficha da cliente (premissa 1).

**Nona rodada de 14/10/2026 — as dúvidas deste item respondidas** (palavras do dono na seção 7):

> - Q1 = A, com regra nova: "A pergunta de onde conheceu a Manto virá do formulário que a cliente
>   preencheu. Ao criar o evento e vincular um formulário, deve vir essa info do formulário. E não
>   deve ser obrigatório para criar o evento."
> - Q2 (nenhuma das opções): "Acho que não é de fato importante ter o onde conheceu a Manto na
>   calculadora de orçamento. Vamos deixar isso apenas como uma pergunta/resposta obrigatória no
>   formulário."
> - Q3 = B · Q4 = A · Q5 = A · Q6 = B · Q7 = B · Q8 = D (só a letra).

O que muda aqui: a peça (1) da D8 dizia "no orçamento, levado ao evento"; o dono tirou o
orçamento dela (Q2). As duas citações acima que falam do "snapshot do orçamento da onda 3" (a
linha da tabela de ondas e o "Por que essa ordem") ficam como foram escritas em setembro, mas
**deixam de valer para este item**: o 6a não toca a calculadora, o snapshot, o histórico de
orçamentos nem o vínculo de orçamento da 273 (seção 9). O canal tem **uma fonte de verdade**, a
resposta da cliente, e uma de reserva, a equipe, no evento, quando não há resposta (seção 4).
_(O que a triagem acrescentou sobre "onde o canal entraria no orçamento" ficou sem objeto.)_ A
**6b-Q4** (permuta e cortesia "é um canal de marketing e a pessoa pode indicar que viu a Manto em
um evento X"), respondida no mesmo dia, encosta neste item pela lista de canais e pelo
formulário — seção 9.

## 2. O que existe hoje

Tudo aberto nesta base (`main` em `f6ad283`). `git log 14cec75..f6ad283` sobre `app/formularios/`,
`app/orcamento/`, `app/clientes/`, `app/marketing/`, `app/api/{orcamento,formularios,clientes,
marketing}_*.py`, `frontend/apps/public/`, `OrcamentoCalculadoraPage.tsx`, `EventCreatePage.tsx` e
`lib/eventCreate.ts` devolve **vazio**: a 303 não tocou nenhum deles. Tocou `app/models.py`
(+52), `app/constants.py` (+8), `app/calendar/routes.py`, `app/calendar/event_ops.py`,
`app/api/agenda*.py` e `lib/agenda.ts` (+25) — as linhas abaixo desses arquivos já são as de
hoje.

**Resumo em uma frase:** hoje não existe canal de aquisição do cliente em lugar nenhum — nem
coluna, nem chave de snapshot, nem campo de formulário. O único "Como conheceu a Manto" do
sistema é do **talento** (`Talent.how_found_us`, `app/models.py:190`; opções em
`frontend/apps/public/src/lib/cadastro.ts:15`; no app interno, o rótulo "Como conheceu a Manto"
já aparece na ficha do talento, `TalentDetailPage.tsx:589` e `:619`), não do cliente, e não se
reusa.

### Orçamento (calculadora, snapshot, PDF)

_(14/10, nona rodada — 6a-Q2 e Q5: a calculadora não pergunta o canal.)_ Este item **não toca** mais
nada desta subseção: os fatos ficam como registro do que não se mexe (e do que se mexeria se um dia
o dono quiser o canal no orçamento — snapshot de lista fechada, "Recalcular" campo a campo, RBAC
que deixa o FINANCEIRO de fora). O único fio que sobra é o BV: o orçamento com BV é o que, depois
da 3a, faz o evento nascer com BV, e é isso que a sugestão da Q3 lê no Novo evento (seção 4.4).

- O orçamento salvo é `OrcamentoHistory` (`app/models.py:1530-1553`): colunas de busca
  (`client_name`, `event_location`, `event_date`, `total_1h..4h`, `has_show`) e dois JSON em texto
  — `form_snapshot` (o estado de entrada, `:1548`) e `result_snapshot` (o resultado congelado,
  `:1551`). Não há coluna de canal nem de cliente (`client_name` é texto livre; o orçamento não
  aponta para `clients`).
- O snapshot é montado **só** por `calculate_quote` (`app/orcamento/quote_ops.py:533-563`), com
  lista fechada de chaves: chave que venha no payload e não esteja nessa lista é descartada. O
  `quote` (o que vai para a mensagem e o PDF) é outro dicionário (`:501-531`).
- `POST /api/orcamento/salvar` grava `quote` e `snapshot` **como o cliente mandou**, sem recalcular
  nem validar (`app/api/orcamento_write.py:57-70`, `save_quote_history` em `quote_ops.py:568-585`).
  A tela devolve exatamente o que o `calcular` respondeu (`OrcamentoCalculadoraPage.tsx:318-326`,
  `lib/orcamento.ts:190-200`).
- A calculadora recalcula a cada mudança do payload, com debounce
  (`OrcamentoCalculadoraPage.tsx:241-313`); o cartão "Dados do Evento" começa em `:356` com
  "Cliente" (texto livre, `:362-363`) e "Local/Endereço" (`:366-376`).
- "Recalcular" repovoa a tela a partir do `form_snapshot`, campo a campo
  (`OrcamentoCalculadoraPage.tsx:183-209`): chave nova que não entre nessa lista **se perde** ao
  recalcular um orçamento antigo.
- O PDF lê só o `quote` congelado (`app/api/orcamento_write.py:85-86`, `app/orcamento/pdf.py:78`);
  a mensagem de WhatsApp é montada em `quote_ops.py:473-494`. Nenhum dos dois lê o snapshot.
- RBAC do módulo: `_require_vendas()` de `app/api/orcamento_read.py:43-46` — COMERCIAL ou SUPERADMIN;
  **FINANCEIRO leva 403** (docstring de `orcamento_write.py:4-9`). O histórico é do time inteiro
  desde a 301 (`orcamento_read.py:152-241`).
- O EducaManto tem calculadora e tabela próprias (`EducaMantoQuote`, `app/models.py:1498`); não
  passa por `OrcamentoHistory`.

### Do orçamento ao evento

_(14/10, nona rodada.)_ Daqui o item continua usando a criação do evento (`POST /api/events`, a
ordem dentro de `_create_event_core`), os dois `PATCH` da venda e o payload de leitura; o prefill
do orçamento (`_build_orcamento_prefill`) e o vínculo de orçamento da 273 (`set_event_orcamento`,
`resumo_do_orcamento`) deixam de ser tocados — o canal não vem do orçamento.

- "Criar evento" do orçamento abre `/events/new?orcamento_id=N` (`OrcamentoResultadoPage.tsx:199`,
  `OrcamentoHistoricoPage.tsx:292`); a tela busca `GET /api/events/new/prefill`
  (`app/api/agenda.py:182-194`), montado por `_build_orcamento_prefill`
  (`app/calendar/routes.py:3124-3201`) a partir do `form_snapshot` — devolve data, hora, local,
  totais, transporte, acréscimos e cachês. O efeito de pré-preenchimento está em
  `EventCreatePage.tsx:200-226`; o tipo é `OrcamentoPrefill` (`lib/eventCreate.ts:51-69`).
- `POST /api/events` (`app/api/agenda_write.py:820-916`) converte o corpo em `data` por
  `_build_create_event_data` (`:748-817`, lista fechada de chaves) e grava por `_create_event_row`
  (`app/calendar/routes.py:3308-3379`; o construtor do evento é `:3324-3357`), que guarda
  `orcamento_history_id` (`:3356`). Dentro de `_create_event_core` a ordem é linha do evento
  (`:3702`) → clientes → `_link_form_response` (`:3705`). O corpo que a
  tela manda está em `EventCreatePage.tsx:403-441` (`EventCreateInput`, `lib/eventCreate.ts:119-151`).
- A 273 liga orçamento a evento **já criado** (inclusive vindo do Google):
  `PATCH /api/events/<id>/orcamento` (`api_set_event_orcamento`,
  `app/api/agenda_write.py:1229-1231`, RBAC `_can_manage_sale`) → `set_event_orcamento`
  (`app/calendar/orcamento_evento_ops.py:350-429`), que aplica fora de SP, equipe e, se pedido,
  valores. O resumo que a aba Comercial mostra em chips é
  `resumo_do_orcamento` (`orcamento_evento_ops.py:70-100`).
- O evento é `CalendarEvent` (`app/models.py:239`); o bloco de venda vai de `:270-282` e o de
  pagamento de `:335-343`. Não há coluna de canal. Satélite de grupo comercial tem os campos de
  venda zerados ao entrar no grupo (`SATELLITE_FIELDS_CLEARED`, `app/calendar/group_ops.py:47-52`).
- A edição da venda na aba Comercial é `PATCH /api/events/<id>/comercial`
  (`app/api/agenda_write.py:1109-1168`, RBAC `_can_create_event()` = COMERCIAL/SUPERADMIN; recusa
  satélite com 409) → `update_event_comercial` (`app/calendar/event_ops.py:1087-1152`), que
  sobrescreve **todos** os campos do bloco a cada gravação. A edição em bloco é
  `PATCH /api/events/<id>` (`agenda_write.py:973`, `_build_update_event_data` em `:919-970`).
- O payload de leitura do evento traz o bloco `venda` só para quem tem `show_comercial`
  (COMERCIAL/FINANCEIRO/SUPERADMIN): `app/api/agenda_read.py:933-1001`; o tipo TypeScript é
  `EventoDetalhe.venda` (`frontend/apps/internal/src/lib/agenda.ts:448`).
- Gêmeo Jinja: a criação por `/events/new` (Jinja) ainda existe (`app/calendar/routes.py:3941`,
  `data` montado por `_parse_create_event_form`, `:3796`, dicionário em `:3902-3936`) e chama o
  mesmo `_create_event_core` (`:4035`); não passa pelo `server.js`, só o host do backend a alcança
  (nota em `routes.py:3619-3620`). O outro gêmeo é a edição da venda no detalhe Jinja,
  `_handle_update_comercial` (`routes.py:811-958`, ações `update_comercial`/`update_sale` em
  `:1562-1563`): grava campo a campo, então coluna nova que ele não conhece fica como está.
- Na edição em bloco, quem grava o bloco de venda é `_gravar_venda_da_edicao`
  (`event_ops.py:846-873`), que **sai sem gravar nada em satélite** (feature 299) — o `PATCH` em
  bloco não devolve 409 para satélite, só ignora a venda.
- O corpo do `/comercial` é tipado em `lib/eventInline.ts:84-96` (`EventComercialInput`), não em
  `lib/eventCreate.ts`; o único chamador é a `VendaForm` (`useUpdateEventComercial`, `:102`).

### Formulário de pré-contrato (editor 123, vínculo 126, cadastro 298)

- Os dois formulários públicos (`comum` e `corporativo`) são definidos por linhas de
  `FormFieldDefinition` (`app/models.py:2086-2132`); tipos possíveis em `FIELD_TYPES`
  (`:2101-2104`), incluindo `selecao` com `options` em JSON (`:2115`).
- O editor é só do SUPERADMIN (`_require_superadmin`, `app/api/formularios_admin_read.py:40-44`;
  endpoints em `formularios_admin_write.py:299-363`; tela `FormFieldEditor.tsx`, aberta em
  `FormulariosAdminPage.tsx:808`).
- **Como a chave nasce:** `create_field` (`app/formularios/formularios_ops.py:622-661`) grava
  `field_key = _unique_field_key(form_type, label)` (`:592-604`): o rótulo sem acento, minúsculo,
  com tudo que não é letra ou número virando `_`, e sufixo `_2`, `_3` se já existir. O rótulo
  "Como você conheceu a Manto?" vira `como_voce_conheceu_a_manto`; "Quem indicou?" vira
  `quem_indicou`; "Qual?" vira `qual`. Rótulo escrito diferente gera chave diferente. O campo
  nasce com `is_system=False` (`:657`) e **pode ser apagado** pelo editor (`delete_field`,
  `:706-719`, só protege `is_system`).
- **O que muda depois:** `update_field` (`:664-688`) troca rótulo, ajuda, obrigatoriedade e a
  **lista de opções**; `field_key` e `field_type` nunca mudam. A resposta guarda o **texto** da
  opção escolhida, não um código — renomear uma opção muda o que as próximas respostas gravam.
- **Sem lógica condicional entre campos.** A única exceção é fixa no código, pela chave:
  `descreva_outros` só é obrigatório (`formularios_ops.py:1015-1020`) e só aparece
  (`frontend/apps/public/src/components/formularios/DynamicForm.tsx:107` e `:136`) quando
  `forma_pagamento == "Outros"`. O comentário de `:1015-1017` diz que generalizar ficou fora da
  123. Logo "Quem indicou?" e "Qual?", criados pelo editor, aparecem **sempre**, para toda cliente.
- O servidor **não valida** que o valor de uma `selecao` está entre as opções
  (`_validate_dynamic`, `:991-1021`): aceita qualquer texto.
- A resposta é `FormResponse` (`app/models.py:1975-2052`); `data` é o JSON
  `[{"secao", "campos": [[chave, rótulo, valor], ...]}]` (`:1988-1991`), montado por
  `_build_sections_dynamic` (`formularios_ops.py:1024-1044`) — **todo** campo da definição entra,
  com a chave. A mesma lista vira a mensagem de WhatsApp que a cliente envia (`_build_message`,
  `:810-820`): a resposta de "Como você conheceu" vai aparecer nessa mensagem.
- Ler um valor pela chave já tem função: `_field_value_by_key` (`formularios_ops.py:189-198`) e,
  no extrator da 298, `_campos` + `_valor` com a tabela `SINONIMOS`
  (`app/formularios/pre_evento_ops.py:25-53`, `:96-112`).
- **A resposta de marketing hoje não chega a lugar nenhum.** `extrair_para_evento`
  (`pre_evento_ops.py:395-415`) só lê as chaves de `SINONIMOS`; "chave desconhecida é ignorada sem
  erro" (`:23-24`). As observações rotuladas são sete, fixas (`_observacoes`, `:282-299`). A
  pergunta que o dono criar agora fica guardada em `FormResponse.data` e visível no detalhe da
  resposta (`_response_detail`, `formularios_admin_read.py:85-90`) — e só.
- _(06/10, segunda rodada — o que a 1d-Q2 pede, conferido nesta base)_ **Como a resposta fica
  guardada, e por que hoje não se filtra por ela.** `data` é `db.Text` (`models.py:1991`), não
  JSONB: o JSON vai como texto, com o **texto** da opção escolhida, sob a chave que o editor gerou
  do rótulo. As colunas de busca da resposta são as extraídas no envio — nome, telefone e data do
  evento (docstring em `:1979-1981`) — e quem as extrai é o **único** construtor de
  `FormResponse` em `app/`, `_save_response` (`formularios_ops.py:830-843`, chamado só pelo
  envio público, `formularios_write.py:112`), que comita antes de abrir o WhatsApp (fora de
  `app/`, só os verifies 267 e 298 criam resposta direto). Nada regrava `data` depois (`git grep`
  no `HEAD`). `created_at` é UTC (`models.py:2012`; a tela converte o
  corte para São Paulo, `corte_de_chegada`, `formularios_ops.py:94-102`). A lista da tela
  Formulários (`GET /api/formularios/respostas`, `formularios_admin_read.py:93-112`, gate
  `_require_vendas`) só filtra por destino — com evento, encerrados, sem destino, histórico —, até
  200 linhas (`list_responses`, `formularios_ops.py:289-309`). Contar respostas por canal hoje
  exigiria abrir o JSON de cada uma, saber a chave que o dono criou e traduzir o texto em canal.
- O padrão para "opção de seleção → valor do cadastro" já existe: `_PAGAMENTOS`
  (`pre_evento_ops.py:74-79`) casa o texto normalizado da opção com a forma de pagamento; o que
  não casa vira alerta `sem_correspondente` com o texto da cliente (`_pagamento`, `:195-207`,
  mensagem em `:64`).
- **Como a resposta chega ao evento (126/298):** todo vínculo resposta→evento passa por um núcleo
  único, `apply_event_link` (`formularios_ops.py:465-503`, sem commit). Os chamadores, todos
  abertos: criação do evento (`_link_form_response`, `app/calendar/routes.py:3610-3635`); edição em
  bloco (`vincular_formulario_ao_evento`, `formularios_ops.py:542-558`); aba Comercial
  (`set_event_form_response`, `app/calendar/event_ops.py:1173-1206`); tela Formulários
  (`link_event`, `formularios_ops.py:518-539`); sugestão da Home (`confirmar_sugestao`,
  `app/formularios/destino_ops.py:282`); e o automático por data + telefone (`_attempt_auto_link`,
  `formularios_ops.py:870-905`), que roda no envio público (`app/api/formularios_write.py:124`) e a
  cada ciclo do sync (`retry_auto_link_pending`, `formularios_ops.py:941-966`, chamado em
  `app/calendar/sync.py:182`). O núcleo leva a **cliente** nos dois sentidos (`_levar_cliente`,
  `:447-462`) e mais nada do conteúdo.
- O cadastro a partir do formulário (`/events/new?form_response_id=N`) lê
  `GET /api/formularios/respostas/<id>/para-evento` (`formularios_admin_read.py:167-194`, gate
  `_pode_criar_evento`) e aplica em `EventCreatePage.tsx:231-246`.

### Cliente (CRM 094/165/258) e o auditor de marketing (256)

- `Client` (`app/models.py:1902-1972`) tem `source` (`:1932`) — **como a ficha foi criada**
  (`kommo_import`, `whatsform_import`, `formulario`, `manual`), não por onde a cliente chegou — e
  quatro campos de atribuição da 256: `lead_origin`, `utm_source`, `utm_medium`, `utm_campaign`
  (`:1945-1948`), preenchidos só pelo importador do Kommo quando a coluna existe no export
  (`_apply_attribution`, `app/clientes/importer.py:125-134`).
- A Desempenho liga lead a campanha paga por `utm_campaign` (`attributed_clients`,
  `app/marketing/desempenho_ops.py:243-274`; `platform_from_utm_source`, `:87-95`); a tela avisa
  "leads e eventos vêm do utm_campaign dos leads importados do CRM"
  (`MarketingDesempenhoPage.tsx:305`). No espelho, **nenhum** cliente tem origem ou utm (seção 3):
  é o "Kommo segue em uso, sem origem" da D8.
- A ficha da cliente (`GET /api/clientes/<id>`, `app/api/clientes_read.py:64-106`; RBAC
  COMERCIAL/FINANCEIRO/SUPERADMIN, `:24-27`) lista eventos (`id`, `title`, `start_at`, `relation`)
  e o histórico de formulários; não mostra origem nenhuma. O gráfico "novos por mês" agrupa por
  `source` (`client_metrics`, `app/clientes/client_ops.py:183-225`).
- O evento se liga a clientes por `EventClient` (`app/models.py:1878-1899`), com
  `CalendarEvent.client_id` denormalizado para o contratante (`:282`).

### Textos que não descrevem este item

- `[texto que mente]` não achei nenhum sobre canal (não existe o que mentir). Atenção a um falso
  amigo: `venda.source` no payload do evento (`agenda_read.py:963`) é `CalendarEvent.source`
  (`google_calendar` | `platform`, `models.py:317-318`) — onde o **evento** nasceu, não o canal da
  cliente. O nome novo não pode ser `source` nem `origem`.
- Segundo falso amigo: a palavra **"canal" já existe no financeiro** com outro sentido — o canal
  de venda (Loja Virtual × presencial): `split_por_canal` (`app/financeiro/vendas_ops.py:208`,
  usado em `app/api/financeiro_read.py:150`) separa presenciais e loja, e é `resumo_loja_virtual`
  (`vendas_ops.py:222-235`) que devolve `"canal": "Loja Virtual"` (`:231`), levado ao payload em
  `financeiro_read.py:172` e `:285` e tipado em `lib/financeiro.ts:74` (`canal: string`). Por isso
  as chaves novas se chamam `canal_aquisicao` (seção 4.6).

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho vai até 30/09 (último evento criado, última resposta e último orçamento em 30/09;
última edição de campo de formulário em 09/07). Consultas pelo atalho de leitura; "evento" abaixo
exclui ensaio (`title LIKE '🟧 ENSAIO%'`), satélite de grupo e cancelado.

**N1 — A pergunta ainda não existe nos formulários (no espelho).** Zero linhas. **Recontar em
produção antes do specify**: é esta consulta que diz qual chave o dono criou (e se criou "Quem
indicou?" e "Qual?"), e a seção 4 depende dela.

```sql
SELECT id, form_type, field_key, field_type, is_system, label, options
FROM form_field_definitions
WHERE label ILIKE '%conhec%' OR label ILIKE '%indic%'
   OR field_key ILIKE '%conhec%' OR field_key ILIKE '%indic%' OR field_key IN ('qual','quem_indicou');
```

**N2 — Os formulários de hoje.** `comum`: 26 campos (3 de seleção, 11 de sistema), em 4 seções
(Dados do Contratante 6 · Dados do Evento 9 · Endereço do Evento 8 · Pagamento e Observações 3).
`corporativo`: 16 campos (1 de seleção, 6 de sistema), em 4 seções (Informações da Empresa 6 ·
Responsável pelo Preenchimento 3 · Dados do Evento Corporativo 5 · Condições de Pagamento 2).

```sql
SELECT form_type, count(*) AS campos, count(*) FILTER (WHERE field_type='selecao') AS selecao,
       count(*) FILTER (WHERE is_system) AS sistema
FROM form_field_definitions GROUP BY 1;
SELECT form_type, section_name, count(*), min("order") FROM form_field_definitions GROUP BY 1,2 ORDER BY 1,4;
```

**N3 — Nenhuma resposta antiga traz a informação.** Zero chaves ou rótulos com "conhec", "indic",
"soube" ou "chegou" em todas as respostas (nativas e carga WhatsForm). Não há retroativo a
garimpar nos formulários.

```sql
SELECT c->>0 AS chave, count(*)
FROM form_responses f, jsonb_array_elements(f.data::jsonb) s, jsonb_array_elements(s->'campos') c
WHERE jsonb_array_length(c)=3 AND (c->>0 ILIKE '%conhec%' OR c->>0 ILIKE '%indic%'
   OR c->>0 ILIKE '%soube%' OR c->>0 ILIKE '%chegou%' OR c->>1 ILIKE '%conhec%' OR c->>1 ILIKE '%indica%')
GROUP BY 1;
```

**N4 — O CRM não tem origem nenhuma.** 6.251 clientes (5.492 `kommo_import`, 665
`whatsform_import`, 94 `manual`); **zero** com `lead_origin`, `utm_source` ou `utm_campaign`. A
atribuição por campanha da 256 não tem insumo — confirma o "Kommo segue em uso, sem origem".

```sql
SELECT source, count(*),
       count(*) FILTER (WHERE lead_origin IS NOT NULL AND lead_origin<>'') AS com_origem,
       count(*) FILTER (WHERE utm_campaign IS NOT NULL AND utm_campaign<>'') AS com_utm
FROM clients GROUP BY 1 ORDER BY 2 DESC;
```

**N5 — Volume de orçamentos: muitos, e poucos viram evento.** 2.484 orçamentos desde 13/04, todos
com snapshot, de 4 autores. Por mês: junho 461 (47 viraram evento), julho 533 (37), agosto 392
(42), setembro 464 (32). Desde 01/06 são 1.850 orçamentos para cerca de 794 nomes de cliente
distintos (≈ 2,3 por cliente; só 4 sem nome). É o número que pesava na Q1: canal obrigatório no
orçamento é uma pergunta a mais em ~460 orçamentos por mês, dos quais ~9% fecham. _(14/10, nona
rodada: a calculadora não pergunta — Q2 e Q5; o número fica como registro do porquê.)_

```sql
SELECT to_char(created_at,'YYYY-MM') AS mes, count(*) AS orcamentos,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM calendar_events e
                                      WHERE e.orcamento_history_id = o.id)) AS viraram_evento
FROM orcamento_history o GROUP BY 1 ORDER BY 1 DESC;
SELECT count(*), count(DISTINCT lower(trim(client_name))) FROM orcamento_history
WHERE created_at >= '2026-06-01';
```

**N6 — De onde o canal poderia vir, por evento criado desde 01/06.** 220 eventos criados (21
vindos do Google, 199 criados no ERP): **165 com orçamento** (75%), **133 com formulário** (60%),
**170 com pelo menos um dos dois** (77%) e **50 sem nenhum** (23%), dos quais 24 têm venda
lançada. Só o orçamento cobre quase tudo o que o formulário cobre (o formulário sozinho acrescenta
5 eventos); os 50 sem nenhum só ganham canal por edição à mão no evento.

_(14/10, nona rodada — o orçamento deixou de ser fonte; recontado no espelho de 30/09.)_ Com o
formulário como fonte única, **133** dos 220 eventos (60%) teriam de onde tirar o canal; **87**
(40%) não têm formulário, **61** deles com venda (18 vindos do Google, 20 de permuta ou cortesia,
37 com orçamento mas sem formulário). Esses 87 só ganham canal pela equipe, no evento: são os que
a sugestão do BV (Q3) e o lembrete da Q7 (nos criados depois da subida, com venda) alcançam.

```sql
WITH ev AS (
  SELECT e.*, EXISTS (SELECT 1 FROM form_responses f WHERE f.event_id=e.id) AS tem_form
  FROM calendar_events e
  WHERE e.created_at >= '2026-06-01' AND e.title NOT LIKE '🟧 ENSAIO%'
    AND e.group_leader_id IS NULL AND e.cancelled_at IS NULL)
SELECT count(*) AS criados,                                                   -- 220
       count(*) FILTER (WHERE tem_form) AS com_form,                          -- 133
       count(*) FILTER (WHERE NOT tem_form) AS sem_form,                      -- 87
       count(*) FILTER (WHERE NOT tem_form AND sale_value > 0) AS sem_form_com_venda,  -- 61
       count(*) FILTER (WHERE NOT tem_form AND source='google_calendar') AS sem_form_google, -- 18
       count(*) FILTER (WHERE NOT tem_form AND is_cortesia_permuta) AS sem_form_permuta,    -- 20
       count(*) FILTER (WHERE NOT tem_form AND orcamento_history_id IS NOT NULL) AS sem_form_com_orc -- 37
FROM ev;
```

```sql
WITH ev AS (
  SELECT e.*, EXISTS (SELECT 1 FROM form_responses f WHERE f.event_id=e.id) AS tem_form
  FROM calendar_events e
  WHERE e.created_at >= '2026-06-01' AND e.title NOT LIKE '🟧 ENSAIO%'
    AND e.group_leader_id IS NULL AND e.cancelled_at IS NULL)
SELECT count(*) AS criados,
       count(*) FILTER (WHERE orcamento_history_id IS NOT NULL) AS com_orc,
       count(*) FILTER (WHERE tem_form) AS com_form,
       count(*) FILTER (WHERE orcamento_history_id IS NOT NULL OR tem_form) AS com_algum,
       count(*) FILTER (WHERE orcamento_history_id IS NULL AND NOT tem_form) AS sem_nenhum,
       count(*) FILTER (WHERE orcamento_history_id IS NULL AND NOT tem_form AND sale_value > 0)
         AS sem_nenhum_com_venda,
       count(*) FILTER (WHERE source='google_calendar') AS vindos_do_google
FROM ev;
```

**N7 — O formulário chega ANTES do evento existir.** Dos 128 eventos criados desde 01/06 que têm
orçamento e formulário, em **127** a (primeira) resposta chegou antes de o evento ser criado; em 1,
depois. O fluxo real é orçamento → cliente preenche o pré-contrato → comercial cria o evento. Ou
seja: na tela Novo evento a resposta da cliente quase sempre já está na mão — _(14/10, nona
rodada)_ e é dela que o canal vem (Q1); o vínculo que chega depois é o caso raro (1 em 128) e o
dos eventos que nascem sem passar pelo Novo evento (Google, ligados pelo automático).

```sql
SELECT count(*) AS com_orc_e_form,
       count(*) FILTER (WHERE f.created_at < e.created_at) AS form_antes,
       count(*) FILTER (WHERE f.created_at >= e.created_at) AS form_depois
FROM calendar_events e
JOIN LATERAL (SELECT min(created_at) AS created_at FROM form_responses fr
              WHERE fr.event_id=e.id) f ON f.created_at IS NOT NULL
WHERE e.created_at >= '2026-06-01' AND e.orcamento_history_id IS NOT NULL
  AND e.cancelled_at IS NULL;
```

**N8 — Respostas desde 01/06 e vínculo.** 204 respostas (198 `comum`, 6 `corporativo`); 160 com
evento: 93 ligadas pelo automático (`auto_date`), 52 pelo automático antigo da 126
(`auto_client`, valor que o código de hoje não grava mais — só `models.py:2005` o cita), 14 à
mão e 1 sem origem registrada. (Fora das 160, duas respostas guardam a origem `auto_date` /
`auto_client` com `event_id` vazio — o evento saiu.) **33 eventos têm mais de uma resposta**
ligada — a regra "qual resposta vale" precisa existir (seção 8).

```sql
SELECT (event_id IS NOT NULL) AS com_evento, coalesce(event_link_source,'(nulo)') AS origem,
       count(*)
FROM form_responses WHERE created_at >= '2026-06-01' GROUP BY 1,2 ORDER BY 1,3 DESC;
SELECT count(*) FROM (SELECT event_id FROM form_responses WHERE event_id IS NOT NULL
                      GROUP BY 1 HAVING count(*)>1) x;
```

**N9 — "Já fui cliente" que o sistema enxerga sozinho.** Dos 266 eventos com data a partir de
01/06, 220 têm cliente; em **17** a cliente já tinha outro evento anterior na agenda, e em **64**
já tinha um formulário de festa mais antiga (o histórico pré-2026 vem dos formulários). Serve de
conferência para a opção "Já fui cliente da Manto", não de fonte (Q6). _(14/10, nona rodada —
Q6 = B: é a regra do aviso "Esta cliente já fez festa com a Manto em MM/AAAA", seção 4.3.)_

```sql
WITH ev AS (SELECT e.id, e.start_at, e.client_id FROM calendar_events e
            WHERE e.start_at >= '2026-06-01' AND e.title NOT LIKE '🟧 ENSAIO%'
              AND e.group_leader_id IS NULL AND e.cancelled_at IS NULL)
SELECT count(*), count(*) FILTER (WHERE client_id IS NOT NULL),
  count(*) FILTER (WHERE client_id IS NOT NULL AND EXISTS (
     SELECT 1 FROM event_clients ec JOIN calendar_events p ON p.id=ec.event_id
     WHERE ec.client_id=ev.client_id AND p.start_at < ev.start_at AND p.id<>ev.id
       AND p.cancelled_at IS NULL)) AS com_evento_anterior,
  count(*) FILTER (WHERE client_id IS NOT NULL AND EXISTS (
     SELECT 1 FROM form_responses f WHERE f.client_id=ev.client_id
       AND f.event_date < ev.start_at::date - 30)) AS com_formulario_antigo
FROM ev;
```

**N10 — BV e o canal "Indicação do buffet, espaço ou cerimonialista".** 35 orçamentos desde 01/06
têm acréscimo de BV no snapshot; só **1** evento com data desde 01/06 tem BV gravado (com
recebedor) — é o defeito que a 3a corrige. Depois da 3a, evento com BV é evento em que alguém
indicou a Manto — é a definição do dono de 06/10 ("BV é um extra que a pessoa que indicou a Manto
cobra"), e quem recebe o BV é quem indicou: o canal e o BV contam a mesma história e têm de
conversar (Q3; _14/10, nona rodada:_ B — sugere, não força). _(06/10)_ Esse único BV do espelho — é também a única linha de BV do banco
inteiro — tem recebedor e **não tem PIX** (`event_acrescimos.bv_recipient`/`bv_pix`,
`app/models.py:1863-1864`): é o caso que a regra nova do dono (PIX obrigatório em evento com BV,
item 3a) passa a impedir.

```sql
SELECT count(*) FROM orcamento_history WHERE created_at >= '2026-06-01'
  AND form_snapshot::jsonb->'acrescimos' @> '[{"is_bv": true}]';
SELECT count(*), count(*) FILTER (WHERE a.bv_recipient IS NOT NULL AND a.bv_recipient<>'')
FROM event_acrescimos a JOIN calendar_events e ON e.id=a.event_id
WHERE a.is_bv AND e.start_at >= '2026-06-01';
-- (06/10) todas as linhas de BV do banco: 1 linha, 1 com recebedor, 0 com PIX, 1 evento
SELECT count(*), count(*) FILTER (WHERE coalesce(bv_recipient,'')<>'') AS com_recebedor,
       count(*) FILTER (WHERE coalesce(bv_pix,'')<>'') AS com_pix, count(DISTINCT event_id)
FROM event_acrescimos WHERE is_bv;
```

**N11 — Bordas.** 22 satélites e 7 principais de grupo comercial desde 01/06 (o canal é da venda,
mora no principal). 94 eventos com data a partir de 01/10, 82 com venda — o estoque que nasce "não
informado" no deploy (Q7; _nona rodada:_ B, ficam como estão, sem lembrete). 39 orçamentos
EducaManto no total (último em 16/09) e 2 eventos `EDUCAMANTO` (Q5; _nona rodada:_ A, a
calculadora do musical não pergunta). Tipos desde 01/06 (os 266 do N9): R&I 169, SHOW 63, CORP 13, VM 10, sem tipo
8, EDUCAMANTO 2, `RI` 1. Zero pedidos da loja virtual (`virtual_orders`) no espelho.

```sql
SELECT count(*) FROM calendar_events WHERE group_leader_id IS NOT NULL AND start_at >= '2026-06-01';
SELECT count(*), count(*) FILTER (WHERE sale_value > 0) FROM calendar_events e
WHERE e.start_at >= '2026-10-01' AND e.title NOT LIKE '🟧 ENSAIO%'
  AND e.group_leader_id IS NULL AND e.cancelled_at IS NULL;
SELECT count(*), max(created_at)::date FROM educamanto_quotes;
```

**N1b — Respostas que já trazem o canal (acrescentado na crítica de completude, 02/10).** No
espelho é zero, porque a pergunta não existe (N1). Em produção, com a chave que o N1 devolver, é
este número que diz quantos eventos o segundo relato do `flask formularios-canal` preenche
(seção 4.3, acréscimo 2). A forma da consulta foi testada no espelho com `forma_pagamento` (131
respostas com valor, 106 já ligadas).

```sql
SELECT count(DISTINCT f.id) AS respostas_com_canal,
       count(DISTINCT f.id) FILTER (WHERE f.event_id IS NOT NULL) AS ja_ligadas
FROM form_responses f, jsonb_array_elements(f.data::jsonb) s, jsonb_array_elements(s->'campos') c
WHERE jsonb_array_length(c)=3 AND c->>0 = '<chave do N1>' AND coalesce(c->>2,'') <> '';
```

O mesmo número é o que o terceiro relato do comando preenche na coluna nova da resposta
(premissa 32): `respostas_com_canal`, ligadas a evento ou não. _(06/10, segunda rodada)_

**N12 — Respostas que não viram evento (acrescentado em 06/10, segunda rodada — base da Q8).**
Desde 01/06 (meia-noite de São Paulo): **204** respostas, ~50 por mês (junho 56, julho 51, agosto
50, setembro 47); **44 sem evento** (16, 4, 10 e 14 — cerca de 1 em cada 5), das quais só **1**
encerrada (motivo "Repetido") e 43 sem destino. São essas que a 1d-Q2 quer enxergar por canal
"mesmo com a resposta não indo para o evento" — _(14/10, nona rodada: Q8 = D)_ e que o filtro da
tela Formulários e a coluna "Formulários" da aba do 6b passam a mostrar.

```sql
SELECT to_char(created_at - interval '3 hours','YYYY-MM') AS mes, count(*) AS respostas,
       count(*) FILTER (WHERE event_id IS NOT NULL) AS com_evento,
       count(*) FILTER (WHERE event_id IS NULL) AS sem_evento,
       count(*) FILTER (WHERE closed_at IS NOT NULL) AS encerradas,
       string_agg(DISTINCT closed_reason, ',') AS motivos
FROM form_responses WHERE created_at >= '2026-06-01 03:00' GROUP BY 1 ORDER BY 1;
```

**Recontar em produção (só leitura) antes do specify:** N1 (obrigatório — a chave real), N6 e N7
(o espelho é de 30/09; a proporção muda pouco, mas é ela que sustenta o desenho), o N1b e o N12.

## 4. Desenho proposto

**Ideia central** _(reescrita em 14/10, nona rodada — Q1, Q2 e Q5)_. O canal é um dado **da
venda**, guardado no evento. A **fonte é a cliente**: "Como você conheceu a Manto?" é pergunta
obrigatória dos dois formulários de pré-contrato (Q2), e a resposta chega ao evento quando o
formulário é vinculado — no Novo evento aberto a partir do formulário (N7: quase sempre ele já
existe nessa hora), no pré-contrato escolhido ao criar, ou depois, por qualquer caminho de
vínculo (Q1). A calculadora de orçamento — a normal e a EducaManto — **não** pergunta (Q2, Q5).
Quando não há resposta da cliente (evento sem formulário, vindo do Google, formulário anterior à
pergunta), a equipe pode informar o canal no Novo evento ou na aba Comercial, **sem obrigação**
(Q1); com BV e canal vazio, o campo sugere "Indicação do buffet, espaço ou cerimonialista" (Q3 =
B); se a cliente já fez festa com a Manto, um aviso ao lado do campo (Q6 = B); nos eventos criados
depois da subida, com venda e sem canal, um lembrete na aba Comercial (Q7 = B). Uma lista só (D9),
fixa, no servidor (Q4 = A); nenhuma tela tem cópia. O que acontece quando a resposta da cliente e
a escolha da equipe divergem é a **Q10**; o desenho segue a recomendada até a resposta. _(06/10,
segunda rodada — 1d-Q2.)_ À parte do canal da venda, a **resposta** da cliente guarda o canal que
ela mesma escolheu, num campo de busca da própria resposta: é o que deixa filtrar e contar "por
onde as pessoas vieram" também nas respostas que nunca viram evento (premissa 32) — e, com a Q8 =
D, a tela Formulários filtra por ele e a aba "Por canal" do 6b o conta.

### 4.1 Lista de canais — fonte única

`app/constants.py` ganha `CANAIS_AQUISICAO`, ao lado de `ACRESCIMO_TIPOS` e `CLIENT_RELATION_TIPOS`
(`app/constants.py:39-56`), na ordem da D9:

| Código | Rótulo (D9, literal) | Pergunta de detalhe |
|---|---|---|
| `instagram_facebook` | Instagram ou Facebook | — |
| `google` | Google (pesquisa ou anúncio) | — |
| `show_em_outra_festa` | Vi um show da Manto em outra festa | — |
| `indicacao_amigo` | Indicação de amigo ou familiar | — |
| `indicacao_parceiro` | Indicação do buffet, espaço ou cerimonialista | Quem indicou? |
| `ja_cliente` | Já fui cliente da Manto | — |
| `site` | Site da Manto | — |
| `outro` | Outro | Qual? |

Os códigos são os mesmos que o plano do 6b já usa como provisórios (seção "O que este item precisa
do 6a" de `6b-marketing-gasto-por-canal-e-desempenho.md`) — ficam fixados aqui. _(14/10, nona
rodada — Q1 = A, Q4 = A.)_ São só estas oito, para a cliente e para a equipe: não há opção "só da
equipe" (o "Não perguntei" das antigas opções C e D da Q1 saiu — o canal não é obrigatório, então
"não sei" é deixar em branco). A lista é **fixa**: muda por pedido de alteração no sistema, não
pelo editor (Q4 = A). Se a 6b-Q4 (permuta e cortesia como canal) pedir um canal novo, é por esse
caminho — seção 9.

Núcleo puro novo, `app/marketing/canal_ops.py` (sem `flask.request`, sem modelo):
`canais()` (a lista serializada), `canal_label(codigo)` (o rótulo; código que saiu da lista devolve
o próprio código, nunca erro — o 6b conta com isso), `normalizar(codigo, detalhe)` → `(codigo |
None, detalhe | None)` (código fora da lista vira `None`; detalhe só sobrevive em canal que pede
detalhe, aparado em 200 caracteres) e `codigo_do_texto(texto)` → código, casando o texto
normalizado (sem acento, minúsculo, espaços únicos — o mesmo `_normalizar` de
`pre_evento_ops.py:92-93`) com os rótulos e com uma pequena tabela de apelidos (o que o dono
tiver digitado diferente no editor — sai do N1 recontado em produção). É o mesmo desenho de
`_PAGAMENTOS` (`pre_evento_ops.py:74-79`): o que não casa **não é adivinhado**, vira alerta.

### 4.2 Banco (uma migration, só DDL)

_(14/10, nona rodada.)_ **Quatro** colunas, todas `NULL`, sem default, sem backfill na
migration, sem índice. Eram cinco: `orcamento_history.acquisition_channel` (a cópia do canal do
snapshot do orçamento, para o 6b contar "orçamentos por canal") **saiu** com a Q2 — o orçamento não
tem canal, e a coluna "Orçamentos" da aba do 6b sai junto (seção 9).

- `calendar_events.acquisition_channel` `String(40)` — o código (40 como o
  `special_expenses.acquisition_channel` que o 6b propõe, para as colunas de canal terem o mesmo
  nome e o mesmo tamanho).
- `calendar_events.acquisition_detail` `String(200)` — "Quem indicou?" / "Qual?".
- `calendar_events.acquisition_informed_by` `String(20)` — `formulario` | `manual` _(nona rodada:
  o `orcamento` saiu)_: quem disse — a resposta da cliente ou a equipe. Serve para a marca na tela
  ("da cliente" / "da equipe") e para o 6b saber quanto do dado veio da cliente. O nome evita
  `source`/`origem` de propósito (falso amigo da seção 2).
- `form_responses.acquisition_channel` `String(40)` — _(06/10, segunda rodada — 1d-Q2)_ o código
  do canal que **a cliente** escolheu na resposta, no mesmo papel das
  colunas que a resposta já extrai no envio (nome, telefone, data do evento — `models.py:1979-1981`):
  filtrar e contar respostas por canal, ligadas a evento ou não, sem abrir o JSON. Só o código; o
  detalhe ("Quem indicou?" / "Qual?") continua só no JSON, em texto livre (premissa 11). Não é o
  canal do evento: não muda quando a resposta é ligada, desligada ou encerrada (premissa 32).

Em coluna do evento, e não em tabela nova: tabela ligada ao evento entraria no caminho de exclusão
(`_clear_event_side_tables` — risco transversal do plano de setembro). Nada em `clients`; em
`form_responses`, só a coluna de busca acima (seção 8, premissas 1 e 32).

### 4.3 Backend

**Orçamento — não muda** _(14/10, nona rodada — Q2 e Q5)_. Nenhum endpoint, tela ou função do
orçamento é tocado: nem `GET /api/orcamento/opcoes`, nem o `salvar` (`save_quote_history` segue sem
validar nada), nem o histórico, nem `calculate_quote`, nem o prefill do orçamento
(`_build_orcamento_prefill`, `routes.py:3124-3201`), nem o vínculo de orçamento da 273
(`set_event_orcamento` e `resumo_do_orcamento`, `orcamento_evento_ops.py:70-100`, `:350-429`). O
EducaManto também não. O orçamento só aparece aqui como **leitor de uma chave da 3a**: o Novo evento
sabe, pelo prefill que a 3a amplia, se o BV vai nascer — é o gatilho da sugestão da Q3 (4.4).

**Formulário.**
- _(14/10, nona rodada — Q2: "uma pergunta/resposta obrigatória no formulário".)_ A pergunta de
  canal é **obrigatória para a cliente** nos dois formulários: o comando de adoção (abaixo) marca o
  campo `required=True` (e o cria assim quando falta), e `_validate_dynamic`
  (`formularios_ops.py:991-1021`), que já cobra todo campo `required`, recusa o envio sem resposta
  — 400 com `fields.<chave>`, como qualquer obrigatório de hoje. O "obrigatório" continua uma
  caixinha do editor (Q4 = A deixa texto, ajuda e "obrigatório" com o dono); se um dia ele a
  desmarcar, o envio sem canal volta a passar e o evento fica sem canal da cliente. Os dois
  detalhes ("Quem indicou?", "Qual?") nascem **não** obrigatórios e só são cobrados, se o dono os
  marcar, quando aparecem (abaixo, "Campos condicionais"). Obrigatória quer dizer **ter uma
  resposta**, não casar com a lista: o servidor continua sem recusar texto fora das opções numa
  `selecao` (seção 2) — texto que não casa vira `NULL` na coluna da resposta e alerta no
  `para-evento` (regra 1 abaixo, "não pode levantar"); o formulário nunca deixa de ser enviado por
  causa do **valor** do canal, só pela falta dele.
- `formularios_ops.py` ganha, junto das `SYSTEM_KEY_*` (`:36-39`), as chaves reconhecidas:
  `CHAVES_CANAL = ("como_conheceu", "como_voce_conheceu_a_manto", …)`,
  `CHAVES_CANAL_QUEM_INDICOU = ("como_conheceu_quem_indicou", "quem_indicou")`,
  `CHAVES_CANAL_QUAL = ("como_conheceu_qual", "qual")` — a primeira de cada é a canônica (criada
  pelo comando abaixo quando falta); as outras são as que o editor gera a partir dos rótulos da D9
  (`_unique_field_key`, `:592-604`). **A lista final sai do N1 recontado em produção.**
- `canal_da_resposta(response)` (novo, em `formularios_ops.py`, sobre `_field_value_by_key`,
  `:189-198`) devolve `{"codigo", "detalhe", "texto"}` ou `None`. `texto` é o que a cliente
  escolheu; `codigo` é `None` quando o texto não casa com a lista.
- **O canal da resposta num campo próprio** _(06/10, segunda rodada — 1d-Q2; premissa 32)_.
  `_save_response` (`formularios_ops.py:830-843`) grava `form_responses.acquisition_channel` com o
  `codigo` que `canal_da_resposta` tirar das seções que ele mesmo recebe — no mesmo lugar e do
  mesmo jeito que já extrai nome, telefone e data do evento. Duas regras: (1) **não pode
  levantar** — a resposta é gravada antes de abrir o WhatsApp da cliente (docstring de
  `_save_response`, SC-002), e um canal estranho não pode derrubar o envio: texto que não casa,
  pergunta ausente ou resposta em branco gravam `NULL`, e o texto continua no JSON, como hoje;
  (2) a coluna é **o que a cliente disse**, não o canal do evento: vincular, desvincular, encerrar
  ou trocar o canal do evento na aba Comercial não a mexe. `data` não é regravado depois do envio
  (seção 2), então coluna e JSON não divergem. As respostas que chegaram antes do deploy com a
  pergunta respondida ganham a coluna pelo terceiro relato do comando de adoção (abaixo). Com a
  coluna, o passo do vínculo tardio pode ler o código dela em vez de reabrir o JSON — escolha do
  plan; o `para-evento` continua lendo o JSON, porque o alerta precisa do texto da cliente.
  _(14/10, nona rodada — Q8 = D.)_ O campo é usado já nesta entrega por duas telas: o filtro
  "Como conheceu a Manto?" da tela Formulários (abaixo, "Lista de respostas", e 4.4) e a coluna
  "Formulários" da aba "Por canal", que é do 6b e lê esta coluna.
- **Lista de respostas filtrada por canal** _(14/10, nona rodada — Q8 = D)_. `GET
  /api/formularios/respostas` (`formularios_admin_read.py:93-112`) aceita `?canal=<código>|sem`,
  que se combina com o `filtro` de destino; `list_responses` (`formularios_ops.py:289-309`) aplica
  a condição na coluna da resposta **antes** do limite de 200, como o `filtro`; código
  desconhecido é ignorado (lista inteira), como o `filtro` desconhecido. `_response_summary`
  (`formularios_admin_read.py:53-82`) ganha `canal_aquisicao` (o rótulo, ou `null`). Quem vê não
  muda (`_require_vendas`: Comercial, Financeiro e Superadmin).
- `extrair_para_evento` (`pre_evento_ops.py:395-415`) passa a pôr em `valores` as chaves
  `canal_aquisicao` e `canal_aquisicao_detalhe` (e `"canal_aquisicao"` em `origem`, a marca "do
  formulário" da 298); texto que não casa gera o alerta `canal_sem_correspondente` com o texto
  da cliente, no padrão de `_alerta` (`:115-121`).
- **O canal chega ao evento pelo vínculo** _(reescrito em 14/10, nona rodada — Q1: "Ao criar o
  evento e vincular um formulário, deve vir essa info do formulário")_. `apply_event_link`
  (`formularios_ops.py:465-503`) ganha um passo: se o evento **não tem canal** e a resposta tem um
  canal reconhecido, grava no evento (código e detalhe) com `informed_by="formulario"` e um
  `EventLog`. Como é o núcleo único, os seis chamadores da seção 2 ganham o comportamento — a
  criação do evento com pré-contrato, o painel "Pré-contrato" da aba Comercial, a tela
  Formulários, a sugestão da Home, a edição em bloco e o automático (envio público e sync).
  `clear_event_link` não apaga o canal. **Evento que já tem canal** (escolhido pela equipe, ou
  vindo de outra resposta): o passo não troca — é a recomendada da **Q10** (B), não fato
  consumado; com a A ou a C de lá, a resposta da cliente passa por cima do que a equipe escolheu,
  e o `EventLog` guarda o anterior. Com a B, a resposta divergente fica à vista na aba Comercial
  (4.4, "A cliente respondeu: …").
  Dois detalhes do núcleo, conferidos em 02/10: (a) `apply_event_link` não recebe quem age, e dois
  dos caminhos não têm usuário (envio público, `formularios_write.py:124`; thread do sync) —
  `EventLog.actor_name` é `NOT NULL` (`models.py:628`), então o registro sai com
  `actor_name="Sistema"`, como `sumico_ops.py:243`; (b) na criação, `_link_form_response` roda
  **depois** de `_create_event_row` (`routes.py:3702` → `:3705`). _(Nona rodada — Q1.)_ É essa a
  ordem que o pedido do dono quer: se a comercial salvou o Novo evento com o campo vazio e um
  pré-contrato escolhido — inclusive pelo seletor "Pré-contrato" do bloco Cliente
  (`ClienteBlock.tsx:52`, que só guarda o id e não preenche nada na tela, `EventCreatePage.tsx:683`)
  —, o passo preenche com o canal da resposta. (O desenho anterior chamava o núcleo sem o passo
  na criação, para o "vazio" da tela valer contra o formulário; saiu: com a Q1, vazio quer dizer
  "não informado", e a resposta da cliente entra.) O canal que a tela mandou **preenchido** fica —
  o passo só grava em evento sem canal.
  Mais dois, acrescentados na retomada de 02/10: (c) a **edição em bloco tem a mesma ordem** —
  `update_event_core` grava a venda em `event_ops.py:943` e só depois liga o formulário em `:950`
  (`vincular_formulario_ao_evento`); quem limpar o canal e escolher um pré-contrato no mesmo
  Salvar tem o canal reposto pelo passo — _(nona rodada)_ é o que a Q1 pede (o pré-contrato
  vinculado traz o canal), e o parâmetro que o impedia saiu também daqui. (d) O núcleo **não tem guarda de satélite**: o automático por
  data + telefone pode ligar a resposta a um satélite de grupo, e o passo novo gravaria ali um
  canal que nenhuma tela mostra nem edita. O passo pula evento com `is_satellite` (coerente com
  a premissa 16).
  E um dado para a premissa 7: `CalendarEvent.form_responses` é um backref **sem `order_by`**
  (`models.py:2036`) e o payload do evento usa `form_responses[0]` (`agenda_read.py:934`); com 33
  eventos de mais de uma resposta, nada do desenho pode depender de "a primeira da lista" — a
  regra é a ordem em que os vínculos acontecem (só grava em evento sem canal — Q10 = B, a
  recomendada), não a posição no backref.
  _Acréscimos da crítica de completude (02/10):_
  (e) **Precisão do item (d):** o automático **não** liga a satélite — `_real_event_candidates`
  (`formularios_ops.py:849-859`) já filtra `group_leader_id IS NULL`. Quem pode ligar a satélite
  são os caminhos manuais: `link_event` (`:518-539`, tela Formulários) e o
  `PATCH /api/events/<id>/form-response` (`agenda_write.py:1194`), que não recusam satélite. A
  guarda do passo novo continua necessária, por eles. O mesmo filtro **não** exclui evento
  cancelado nem marcado "Sumiu do Google Agenda": o automático pode ligar a eles (no espelho, zero
  cancelados), e o passo grava o canal ali — coerente com "cancelado mantém o canal".
  _(06/10, segunda rodada — 1c-Q2 = B: "formulário não se liga a cancelado".)_ A 1c sobe antes
  deste item e fecha o cancelado em **todo** caminho de vínculo: `_real_event_candidates` passa a
  filtrar `cancelled_at IS NULL` (o automático nunca chega a ele) e a recusa mora no próprio
  `apply_event_link`, o núcleo único — cobre a tela Formulários, o painel "Pré-contrato" da aba
  Comercial e a edição em bloco (plano da 1c, seção 4, item 8; o caminho da 298 já recusava).
  Com ela na `main`, nenhum vínculo novo chega a cancelado, e o passo novo deste item fica
  **depois** da recusa da 1c no núcleo — não grava canal em cancelado por caminho nenhum. O canal
  que o evento já tinha quando foi cancelado fica. O marcado "Sumiu do Google Agenda" continua
  ligável (a 1c não o bloqueia). _[Conferência de 06/10, segunda rodada: dizia que a 1c fechava só
  o automático e a tela Formulários, "por esses caminhos" — a resposta do dono vale para todo
  vínculo, e o plano da 1c põe a recusa no núcleo.]_
  (f) **O passo novo não pode levantar exceção.** No envio público ele roda dentro do `try` de
  `formularios_write.py:116-133`: uma exceção desfaz também o vínculo da **cliente**
  (`attempt_auto_link_client`), que nada tem a ver com canal. No sync, `retry_auto_link_pending`
  comita **uma vez** no fim do laço (`formularios_ops.py:965`) e o chamador engole tudo sem log
  (`sync.py:180-184`, `except Exception: pass`) — e depois comita o `AuditLog` do ciclo na mesma
  sessão (`sync.py:195-207`). Exceção de banco no passo: a sessão falha, o `AuditLog` faz rollback
  e os vínculos de **todas** as pendentes se perdem, a cada ciclo, em silêncio. Exceção de Python:
  o commit do `AuditLog` grava o que o laço já tinha atribuído — inclusive o vínculo **pela
  metade** da resposta que quebrou — e as seguintes ficam para o próximo ciclo. Por isso o passo
  só atribui coluna e acrescenta `EventLog` — texto que não casa é ignorado (o alerta mora no
  `para-evento`), código desconhecido vira `None` em `canal_ops.normalizar`, nada de consulta
  extra que possa falhar. Cenário 26.
  (g) **Concorrência.** O passo lê "o evento não tem canal" e grava; entre a leitura e o commit a
  comercial pode salvar um canal na aba Comercial (o sync roda numa thread com sessão própria).
  Para o "só grava em evento sem canal" valer de fato (Q10 = B, a recomendada), a gravação é um
  `UPDATE … WHERE id = :id AND acquisition_channel IS NULL` — o padrão de
  "idempotência por restrição de banco, não por confiança no fluxo" (`docs/00` §6, item 10) —,
  ou relê o evento com `SELECT … FOR UPDATE` como `bloquear_formulario` (`formularios_ops.py:172`)
  já faz com a resposta. Escolha do plan; o `EventLog` só nasce se a linha mudou. _(Nona rodada:
  saíram o `nao_perguntado` da condição e o "vale também para `set_event_orcamento`" — o vínculo
  de orçamento não leva canal.)_
  (h) **Vínculo errado leva canal errado.** `clear_event_link` (`formularios_ops.py:506-516`) não
  desfaz nada além da resposta — nem a cliente que o núcleo levou ao evento; o canal segue o mesmo
  precedente. Consequência: o automático que ligar a resposta errada (houve 25 vínculos desfeitos
  na correção de 06/08, docstring de `_attempt_auto_link`, `:877-879`) deixa no evento o canal
  daquela resposta, marcado "a cliente". O `EventLog` do passo diz de qual resposta veio (id), e
  quem desvincula troca o canal na aba Comercial. _(Nona rodada.)_ É também o motivo da
  recomendada da Q10: se a resposta da cliente passasse por cima do que a equipe escolheu (A ou C
  de lá), um vínculo automático errado trocaria um canal certo por um errado sem ninguém ver.
- **Campos condicionais no formulário público:** `_field_schema`
  (`app/api/formularios_write.py:39-49`) acrescenta `show_when: {"key", "equals"}` nos dois campos
  de detalhe (a chave do campo de canal daquele formulário e o texto da opção que pede o detalhe).
  O servidor ignora o detalhe quando o canal escolhido não o pede (`canal_ops.normalizar`). O par
  fixo `descreva_outros` (`formularios_ops.py:1015-1020`) fica como está — sem refatoração lateral.
  Duas consequências que o código de hoje impõe (conferidas em 02/10): (a) a validação é só do
  servidor e `_validate_dynamic` (`:1001-1004`) cobra todo campo `required` — se o dono marcar
  "Quem indicou?" como obrigatório no editor, a cliente que escolheu Instagram não vê o campo e
  não consegue enviar; a regra nova pula o `required` do campo de detalhe quando a condição não
  vale (o inverso do par fixo: `descreva_outros` é `required=false` na definição dos dois
  formulários e `:1018-1020` o **cobra** só quando a condição vale); (b) o `DynamicForm` envia **todos**
  os campos, visíveis ou não (`buildFormData`, `DynamicForm.tsx:24-38`): detalhe digitado e depois
  escondido iria para `FormResponse.data` e para a mensagem de WhatsApp — o `buildFormData` passa a
  mandar vazio o campo escondido por `show_when`.
- **Adotar a pergunta que o dono criou:** comando `flask formularios-canal` (padrão dos
  `formularios-*` de `app/cli.py:854-923`: sem `--execute` só relata). Para cada formulário:
  acha o campo de canal e os dois de detalhe pelas chaves; marca `is_system=True` (o editor deixa
  de poder apagá-los, `delete_field`, `:706-719`); cria os que faltarem, com a chave canônica, na
  última seção — _(14/10, nona rodada — Q2)_ o de canal **obrigatório** (e marca `required=True` no
  que o dono já criou), os dois de detalhe não obrigatórios —; e relata as opções que não casam
  com a lista. Fica fora da
  migration de propósito: depende de dado que o dono está criando agora, e migration que falha
  derruba o `startCommand` (`render.yaml:31`). _(Nona rodada — Q4 = A, lista fixa.)_ O `--execute`
  regrava as `options` do campo de canal com os rótulos da D9 — as respostas já dadas com o texto
  antigo seguem reconhecidas pelos apelidos de `codigo_do_texto`. A marca `is_system` (não dá para
  apagar) está dita ao dono na Q4.
  _Acréscimos da crítica de completude (02/10):_ (1) **Pergunta em dobro.** Se o mesmo
  formulário tiver dois campos que casam com `CHAVES_CANAL` (o dono criou a pergunta duas vezes,
  ou criou depois de o comando já ter criado a canônica), o comando relata e **não** cria um
  terceiro nem escolhe sozinho; `canal_da_resposta` lê a primeira chave da lista que tenha valor.
  (2) **As respostas que já chegaram ligadas.** A pergunta existe para os dados "começarem a se
  acumular desde já" (seção 1): toda resposta com canal que for ligada a evento **antes** do
  deploy nunca passa pelo passo novo de `apply_event_link`, e o canal dela não chega ao evento.
  O comando ganha um segundo relato (e, com `--execute`, a gravação): evento principal **sem**
  canal, ligado a resposta com canal reconhecido → grava o canal, `informed_by = 'formulario'`,
  `EventLog` com `actor_name = "Sistema"` — a mesma regra do vínculo tardio, aplicada uma vez ao
  que já está ligado (premissa 26). Quantas são sai do N1b em produção (seção 3). (3) **Uma
  transação só** por execução: falhou no meio, nada fica pela metade (os `formularios-*` de hoje
  seguem o mesmo padrão de relatar antes de gravar). (4) _(Nona rodada — Q4 = A.)_ Com a lista
  fixa, o `show_when.equals` é o rótulo da constante (as opções do campo são as da D9, regravadas
  pelo comando e travadas no editor). O cuidado que valia para a Q4 = B (ler a opção do campo)
  saiu com ela.
  _(06/10, segunda rodada — 1d-Q2.)_ (5) **Terceiro relato: o canal das respostas que já
  chegaram.** Resposta com a pergunta respondida e `form_responses.acquisition_channel` vazio →
  grava o código (com `--execute`), **ligada a evento ou não** — é o que faz as respostas
  acumuladas desde que o dono criou a pergunta entrarem no filtro e na contagem. Roda antes do
  segundo relato, na mesma transação; texto que não casa fica `NULL` e sai no relato com o texto
  da cliente (um apelido novo em `codigo_do_texto` e uma segunda execução o recuperam). Segunda
  execução sem apelido novo → zero. Quantas são: o `respostas_com_canal` do N1b.
- **Lista fixa no editor** _(14/10, nona rodada — Q4 = A)_: `update_field`
  (`formularios_ops.py:664-688`) recusa mudar as
  `options` do campo de canal (400, "a lista de canais é do sistema"); rótulo, ajuda e
  obrigatoriedade seguem editáveis. A trava **compara** a lista recebida com a do sistema, não a
  presença da chave: o editor manda `options` em toda gravação de campo `selecao`, e `update_field`
  exige a lista (`:676-682`) — recusar a chave impediria trocar o rótulo. A tela do editor
  (`FormFieldEditor.tsx`) esconde a caixa de opções desse campo.

**Evento.**
- `GET /api/events/new/options` (`_build_event_create_options`, `routes.py:3113-3121`) ganha
  `canais` — a aba Comercial já consome esse endpoint (`ComercialSection.tsx:203`).
- `POST /api/events`: `_build_create_event_data` (`agenda_write.py:779-815`) lê
  `canal_aquisicao` e `canal_aquisicao_detalhe`; `_create_event_row` (`routes.py:3324-3357`)
  grava as três colunas.
  `informed_by` é decidido **no servidor**: igual ao canal do formulário ligado → `formulario`;
  senão `manual` _(nona rodada: o ramo "igual ao do orçamento → `orcamento`" saiu)_. Corpo com o
  canal vazio e pré-contrato escolhido → o passo do vínculo (acima) grava o canal da resposta,
  depois da linha do evento (Q1). **Nunca obrigatório**: o servidor não recusa evento sem canal,
  em nenhum caminho (Q1: "não deve ser obrigatório para criar o evento").
- `PATCH /api/events/<id>` (`update_event_core`, `event_ops.py:876`) e
  `PATCH /api/events/<id>/comercial` (`update_event_comercial`, `event_ops.py:1087-1152`): **chave
  `canal_aquisicao` ausente no corpo não mexe em nada; presente (inclusive `null`) grava.** É a
  regra que protege o deploy cruzado: o `/comercial` de hoje sobrescreve o bloco inteiro a cada
  gravação, e um bundle antigo em cache apagaria o canal de todo evento que alguém editasse.
  Mudança de canal vira `informed_by="manual"` e uma linha no `EventLog` ("Canal: X → Y").
  _(Crítica de completude, 02/10)_ `canal_aquisicao: null` limpa **as três** colunas (canal,
  detalhe e `informed_by`); mudar **só o detalhe** mantém o `informed_by` (ele diz quem informou
  o **canal**, que é o que o 6b mede) e registra no `EventLog`; mandar o mesmo código e o mesmo
  detalhe não grava nada nem registra. O `/comercial` chama `_sync_commission_payment` a cada
  gravação (`agenda_write.py:1161-1167`; a função é `comissoes_ops.py:804`): uma edição só de
  canal também recalcula a linha de comissão **a pagar** com a régua do dia — é o comportamento de
  hoje para qualquer gravação da aba, não algo que este item cria; o verify confere que a linha
  não muda quando só o canal mudou e a régua é a mesma.
  No `PATCH` em bloco o canal é gravado dentro de `_gravar_venda_da_edicao`
  (`event_ops.py:846-873`), depois do `return` de satélite — a edição completa de um satélite não
  devolve 409, só não grava a venda, e o canal segue a mesma guarda.
- _(14/10, nona rodada — Q2.)_ O vínculo de orçamento a evento já criado (273,
  `set_event_orcamento`) **não** mexe no canal: o orçamento não tem canal. (O desenho anterior
  levava o canal do orçamento ao evento sem canal; saiu.)
- Leitura: `venda.canal_aquisicao` em `serialize_event_detail` (`agenda_read.py:962-1001`) =
  `null | {"codigo", "rotulo", "detalhe", "informado_por"}`. O rótulo vai pronto: o FINANCEIRO lê
  o bloco `venda` mas leva 403 no `/events/new/options`. _(14/10, nona rodada)_ O mesmo bloco
  ganha três chaves de leitura, todas calculadas no servidor (regra de negócio não mora no
  navegador) e opcionais no TypeScript:
  - `venda.canal_da_cliente` — _(Q10, recomendada B)_ `null | {"codigo", "rotulo", "detalhe"}`:
    o canal da resposta ligada ao evento (a coluna da resposta; com mais de uma, a de vínculo mais
    antigo que tenha código) **quando difere** do canal do evento; `null` quando é igual, quando
    não há resposta ligada ou quando ela não tem código. É o que a aba Comercial mostra como "A
    cliente respondeu: …". Com a Q10 em A ou C, a chave não é necessária (a resposta passa por
    cima).
  - `venda.cliente_ja_fez_festa` — _(Q6 = B)_ `null | "AAAA-MM"`: o mês da festa anterior mais
    recente do contratante (`CalendarEvent.client_id`), pela função nova de `client_ops` (abaixo,
    "Cliente"); `null` sem contratante ou sem festa anterior. A tela mostra o aviso quando o
    canal do evento não é "Já fui cliente da Manto".
  - `venda.falta_canal` — _(Q7 = B)_ booleano: evento criado depois da subida (pela
    `created_at` do evento contra uma data de corte gravada no código no dia do merge — como a
    data se guarda é decisão do plan), com venda (`sale_value > 0`), sem canal, que não é
    satélite, cancelado, permuta/cortesia nem marcado "Sumiu do Google Agenda" (premissa 30). É o
    lembrete da aba Comercial.
- Satélite de grupo: não mostra nem edita canal (o `/comercial` já recusa com 409,
  `agenda_write.py:1125-1130`); o canal do grupo é o do principal. Os três campos **não** entram
  em `SATELLITE_FIELDS_CLEARED` (não são dinheiro; apagar em silêncio é pior que sobrar).
  Consequência a levar ao 6b: `orcamento_history_id` **está** nessa lista (`group_ops.py:51`),
  então o evento que entra num grupo já com canal fica com o canal (e `informed_by`) mas sem o
  orçamento, e fora de toda tela — a contagem por canal tem de filtrar `group_leader_id IS NULL`.
- _(13/10, 1c-Q7 = A com os dados de venda editáveis — "de resto melhor não dar para mexer")_
  **Evento cancelado: mostra o canal e não o edita** — _(13/10, quarta rodada: **Q9 = A**,
  "Não.")_ O canal não é valor nem pagamento. O `/comercial` continua sendo porta de venda no
  cancelado, **só para o Superadmin** (1c-Q8 = A), e o que passa por ela são os dados de venda
  (plano 1c, Backend item 10: valor, taxa, datas, parcelas e nota; e, pela 1c-Q11 = C, também o
  **vendedor** — _(conferência da quarta rodada)_ os acréscimos com o recebedor e o PIX do BV e os
  reembolsos também ficam editáveis, mas pelas portas deles, `PUT …/acrescimos` e as dos
  reembolsos, não pelo `/comercial`). O canal fica de
  fora — trava sozinho, não "como o vendedor" (que ~~a 1b travava dentro do `/comercial`~~ agora
  se edita): no cancelado, a chave do canal no corpo do `/comercial` diferente do gravado → 409
  `codigo: "cancelado"`, com o motivo da 1c, nada gravado, para qualquer papel (inclusive o
  Superadmin); igual ao gravado ou ausente → passa (o bundle que manda o bloco inteiro, com o
  vendedor ou o valor novos, não quebra). Na `VendaForm` do cancelado o par "Como conheceu"
  aparece só para leitura. É a leitura da 1c para os clientes do evento (travados: "não são
  valor nem pagamento", premissa 33 de lá). O canal que o evento tinha quando foi cancelado fica,
  e o 6b o conta com o retido — trocar o **vendedor** do cancelado não mexe no canal.
  `desagrupar` (`group_ops.py:204-232`) não restaura nada: o ex-satélite volta com o canal que
  tinha e a venda vazia.
  _(06/10, segunda rodada — 1b-Q5 = B.)_ **Quando a venda muda de dia, o canal vai junto.** Ao
  cancelar só o 1º dia, a 1b passa a venda para o próximo dia que fica, que vira o principal:
  `group_ops` ganha "passar a venda para outro dia do grupo", com os 14 campos comerciais,
  comprovantes, parcelas, notas, BV, contrato, clientes, vínculo do orçamento e as linhas de
  comissão (plano da 1b, seção 4, "Venda de vários dias"). A 1b sobe antes e não conhece as
  colunas daqui; este item acrescenta **as três colunas do canal** (código, detalhe e quem
  informou) ao que essa função leva — saem do antigo 1º dia e entram no novo principal, no mesmo
  `EventLog` da passagem. Sem isso, a venda continuaria contando, mas no novo principal sem canal
  ("Sem canal informado" na aba do 6b), e o canal ficaria no dia cancelado, onde nenhuma tela o
  mostra.
- Jinja de criação (`_parse_create_event_form`, `routes.py:3902-3936`): não ganha o campo; o
  evento nasce sem canal. A edição Jinja da venda (`_handle_update_comercial`,
  `routes.py:811-958`) também não: grava campo a campo e não apaga o canal de quem salvar por lá.
  Não se mexe nos gêmeos (`docs/decisoes/PARADA_REMOCAO_JINJA.md`).
- _(14/10, nona rodada — Q1 = A.)_ **Sem obrigatoriedade para a equipe**: nem o `zod` da tela nem o
  servidor exigem canal, em criação ou edição, em evento nenhum. (O desenho anterior tinha a
  exigência condicional às opções B, C e D da Q1, com as saídas de permuta, satélite e edição;
  saiu inteiro.) A pergunta obrigatória é a do formulário, para a cliente (acima, "Formulário").

**Cliente.**
- `GET /api/clientes/<id>` (`clientes_read.py:81-89`): cada evento da lista ganha
  `canal_aquisicao` (rótulo ou `null`), e a ficha ganha `como_conheceu` = canal do evento **mais
  antigo** que tenha canal (`null` se nenhum). Derivado na leitura; sem coluna. A lista vem de
  `get_client_detail` (`app/clientes/client_ops.py:132-159`): mais recente primeiro, sem filtro de
  cancelado e com evento sem data no fim — "o mais antigo" se calcula por `start_at`, não pela
  posição, e hoje incluiria evento cancelado (coerente com "cancelado mantém o canal", seção 9).
  _(06/10, segunda rodada — 1c-Q4: o cancelado não aparece nas telas, só na página de
  Cancelamentos.)_ A 1c tira o cancelado da lista de eventos da ficha da cliente
  (`get_client_detail` passa a devolver só os eventos vivos, com `cancelamentos` à parte — plano
  da 1c, seção 4), e o canal dele sai junto da lista (é uma chave de cada item). Por isso o "Como
  conheceu" **não** se tira dessa lista: é uma consulta à parte, que continua podendo achar um
  evento cancelado — diz por onde a cliente chegou, e mostra só o rótulo do canal, nada do evento
  cancelado (premissa 1). _[Conferência de 06/10, segunda rodada: dizia "se a 1c tirar" — a 1c já
  tira, pela resposta do dono.]_
- _(14/10, nona rodada — Q6 = B.)_ **"Esta cliente já fez festa com a Manto em MM/AAAA".** Função
  nova em `app/clientes/client_ops.py`, ao lado de `get_client_detail` (`:132`) e
  `list_client_form_history` (`:162-176`, a que já é "a fonte do que ela já fechou para
  marketing"): `festa_anterior(client_id, antes_de, sem_evento=None) -> date | None` — a data
  mais recente entre (a) os eventos da cliente (`EventClient`) com `start_at` antes de `antes_de`,
  sem contar o próprio evento, ensaio, satélite nem cancelado (a festa cancelada não aconteceu;
  1c-Q4), e (b) as respostas de formulário dela com `event_date` pelo menos 30 dias antes de
  `antes_de` (a margem do N9, que deixa de fora o formulário da própria festa) e que não estejam
  encerradas como "Repetido", "Preenchido errado" ou "Teste" (`app/constants.py:380-397`). Dois
  leitores: `venda.cliente_ja_fez_festa` no detalhe do evento (acima) e, para o Novo evento, que
  ainda não tem evento, `GET /api/clientes/<id>?antes_de=AAAA-MM-DD` ganha `festa_anterior`
  (`"AAAA-MM"` ou `null`; sem o parâmetro, a chave não vem) — mesmo gate de hoje
  (`_require_vendas`, que inclui os dois papéis que criam evento). Só avisa: nenhum caminho grava
  "Já fui cliente da Manto" sozinho.

### 4.4 Frontend interno

- **Calculadora e Histórico de orçamentos — não mudam** _(14/10, nona rodada — Q2 e Q5)_: nem a
  normal (`OrcamentoCalculadoraPage.tsx`, `OrcamentoHistoricoPage.tsx`) nem a EducaManto.
- **Novo evento e edição** (`EventFormBlocks/ValoresBlock.tsx:214-237`): o par de campos "Como
  conheceu a Manto?" (+ detalhe quando o canal pede) logo depois de "Vendedor responsável",
  **opcional** (Q1); entra no `eventSchema` (`lib/eventFormSchema.ts:30-56`) sem regra de
  obrigatório e em `EventCreateInput`/`EventUpdateInput` (`lib/eventCreate.ts:119-183`).
  _(Reescrito em 14/10, nona rodada.)_ Pré-preenchimento em `EventCreatePage.tsx` **só do
  formulário**, no efeito de `:231-246` (`preencherCamposDoFormulario`), com a marca "do
  formulário" e o alerta `canal_sem_correspondente` que a 298 já sabe mostrar (`doFormulario`,
  `alertas`, `:172-173`); o efeito do orçamento (`:200-226`) não preenche canal. Pré-contrato
  escolhido pelo seletor do bloco Cliente (que não preenche a tela, `:683`) com o campo vazio: uma
  linha sob o campo diz "Vem da resposta da cliente ao salvar" — o servidor grava pelo vínculo
  (4.3). Com a Q10 = B (recomendada) o campo vindo do formulário pode ser trocado antes de salvar;
  com a A, fica travado quando a resposta tem canal.
  - **Sugestão do BV** _(Q3 = B)_: com o canal vazio e o orçamento ligado trazendo BV (a chave
    da 3a no prefill que diz que o BV vai nascer — 3a, F1), o campo vem preenchido com
    "Indicação do buffet, espaço ou cerimonialista", marcado "sugerido: o orçamento tem BV", e dá
    para trocar ou limpar. Se o canal veio do formulário (qualquer um), não há sugestão — o canal
    não está vazio. Com um pré-contrato escolhido pelo seletor (cujo canal a tela não conhece)
    também não: a sugestão gravaria `manual` por cima da resposta da cliente, que o servidor só
    traz para o evento **sem** canal; a linha "vem da resposta da cliente ao salvar" fica no
    lugar. E o "Quem indicou?" da resposta da cliente, quando o canal é a indicação de
    parceiro, vem como sugestão do campo **"Quem recebe o BV"** do quadro do BV que a 3a põe no
    Novo evento (dá para trocar); o PIX, nunca (a comercial digita — regra de 06/10).
  - **Aviso da cliente que volta** _(Q6 = B)_: com o contratante escolhido e uma data, a tela
    pede `GET /api/clientes/<id>?antes_de=<data>` e, havendo `festa_anterior` e o canal não sendo
    "Já fui cliente da Manto", mostra "Esta cliente já fez festa com a Manto em MM/AAAA" ao lado
    do campo. Não troca nada.
- **Aba Comercial** (`ComercialSection.tsx`): `VendaPanel` (`:815-935`) ganha a linha "Como
  conheceu" com o rótulo, o detalhe e quem informou ("da cliente" / "da equipe"); `VendaForm`
  (`:185-417`) ganha o par de campos, opcional. O chip do orçamento (`chipsDoOrcamento`, `:517`)
  **não** muda _(nona rodada: o orçamento não tem canal)_. _(14/10, nona rodada:)_
  - **Lembrete** _(Q7 = B)_: o `VendaPanel` mostra "Falta informar como a cliente conheceu a
    Manto" quando `venda.falta_canal` (4.3) — só nos eventos criados depois da subida, com venda e
    sem canal; os que já estavam na agenda ficam como estão. Sem lista, sem trava.
  - **Sugestão do BV** _(Q3 = B)_: com o evento com BV (linha de BV nos acréscimos) e o canal
    vazio, a `VendaForm` abre com "Indicação do buffet, espaço ou cerimonialista" no campo,
    marcado "sugerido: o evento tem BV" — dá para trocar ou limpar; vai ao servidor só se a pessoa
    salvar com ele (a regra "só manda o que mudou", abaixo, compara com o **gravado**, então a
    sugestão aceita é uma mudança e o `informed_by` fica `manual`). No editor de Acréscimos
    (`AcrescimosPanel`, `ColecoesComerciaisPanel.tsx:38`; o campo de quem recebe em `:115` e a
    linha nova em `:138`), a linha de BV nova vem com "Quem recebe" sugerido do detalhe do canal do
    evento quando ele é a indicação de parceiro — dá para trocar; o PIX, nunca.
  - **Aviso da cliente que volta** _(Q6 = B)_: `venda.cliente_ja_fez_festa` com o canal diferente
    de "Já fui cliente da Manto" → "Esta cliente já fez festa com a Manto em MM/AAAA" ao lado do
    campo, no painel e no formulário de edição. Não troca nada.
  - **A cliente respondeu outra coisa** _(Q10, recomendada B)_: `venda.canal_da_cliente` →
    "A cliente respondeu: Instagram ou Facebook" sob a linha, com "Usar a resposta da cliente"
    (que só preenche a `VendaForm`; grava quem salvar). Com a Q10 em A ou C, a linha não existe (a
    resposta da cliente passa por cima).
  - _(Costura da nona rodada, 14/10.)_ **Vizinho do 6b**: com a 6b-Q7 fora da D, o 6b põe, logo
    abaixo do campo de canal, o "Viu a Manto em" (a permuta ou cortesia em que a cliente viu a
    Manto), no mesmo `PATCH …/comercial`, com a mesma regra "chave ausente = não mexe". Não é
    deste item; o 6a só deixa o bloco do canal pronto para receber o campo ao lado (seção 9).
  _Crítica de completude (02/10):_ **formulário aberto com dado velho.** A `VendaForm` copia o
  bloco `venda` para um `useState` **na abertura** (`ComercialSection.tsx:204`) e manda o
  formulário inteiro no Salvar (`:406`); o `PreContratoPanel` fica **na mesma aba, ao lado**
  (`:766`, renderizado em `:1124`) e liga o pré-contrato na hora (`:796`). Sequência real: a
  comercial abre a edição da venda (canal vazio), escolhe o pré-contrato no painel de baixo — o
  passo novo de `apply_event_link` grava o canal da cliente —, volta e salva os valores: a
  `VendaForm` manda `canal_aquisicao: null` e **apaga** o canal que acabou de chegar. O mesmo vale
  para o canal gravado pela thread do sync com a tela aberta. Regra: a `VendaForm` e a
  `EventEditPage` só põem `canal_aquisicao`/`canal_aquisicao_detalhe` no corpo quando a pessoa
  **mexeu** no campo (valor diferente do inicial); sem isso, a chave fica ausente e o servidor não
  mexe (a mesma regra do bundle antigo, premissa 9). Cenário 27. O lembrete da Q7 (= B) não
  aparece no cancelado (o canal dele não se edita, Q9 = A) nem no evento com a marca "Sumiu do
  Google Agenda" (303) — ele está para ser apagado ou devolvido, e o canal não o prende (seção 9).
  Premissa 30.
- **Ficha da cliente** (`ClientDetailPage.tsx`): "Como conheceu" no cabeçalho e o canal em cada
  evento da lista.
- **Tela Formulários** _(06/10, segunda rodada; 14/10, nona rodada — Q8 = D, fixado)_: a lista
  de respostas (`FormulariosAdminPage.tsx`, consulta `useFormResponses` em
  `lib/formulariosAdmin.ts:71-81`, hoje só com o filtro de destino dos cartões) ganha um `select`
  "Como conheceu a Manto?" (os oito canais, mais "Sem canal informado"), que se combina com o
  cartão escolhido e vai ao servidor como `?canal=`; o servidor aplica a condição na coluna da
  resposta **antes** do limite de 200 (4.3), e cada linha mostra o rótulo do canal. Quem vê não
  muda (`_require_vendas`: Comercial, Financeiro e Superadmin). A outra metade da Q8 = D, a coluna
  "Formulários" da aba "Por canal", é construída no 6b, que lê a coluna da resposta.
- **Editor de campos** (`FormFieldEditor.tsx`) _(Q4 = A)_: no campo de canal, a caixa de opções
  some (as opções são as da D9); texto, ajuda e "obrigatório" seguem editáveis.
- Tipos: tudo novo é **opcional** (`canal_aquisicao?: … | null`, `canais?: …`) e a tela trata
  ausente como "sem canal" / lista vazia (o `select` não aparece) — backend e frontend sobem
  separados.

### 4.5 Formulário público

`DynamicForm.tsx:135-146`: além do filtro fixo de `descreva_outros`, um filtro genérico por
`show_when` (campo aparece só se `values[show_when.key] === show_when.equals`). `FieldSchema`
(`frontend/apps/public/src/lib/formularios.ts:19-27`) ganha `show_when?` opcional. Bundle antigo
com backend novo, ou o contrário, mostra os campos sempre — é o comportamento de hoje. Conferir em
viewport mobile (superfície pública). _(14/10, nona rodada — Q2.)_ A pergunta de canal aparece
com o asterisco de obrigatória, como os outros campos `required` (o `DynamicField` já desenha o
`required` que vem no schema, `DynamicField.tsx:35` e `:123`); sem resposta, o envio volta com a mensagem no campo, pelo 400 do
servidor — nada de novo no público por isso.

### 4.6 Contratos e RBAC

Nenhum endpoint novo, nenhuma tela nova. Chaves novas em endpoints que já existem; o RBAC de cada
um **não muda**:

| Endpoint | O que muda | Quem pode | Quem não pode |
|---|---|---|---|
| `GET /api/events/new/options` | `canais: [{codigo, rotulo, detalhe_rotulo}]` | COMERCIAL, SUPERADMIN (`_CAN_CREATE`) | 403 |
| `GET /api/formularios/respostas/<id>/para-evento` | `valores.canal_aquisicao`, `valores.canal_aquisicao_detalhe`, alerta `canal_sem_correspondente` | idem | 403 |
| `POST /api/events` | corpo aceita `canal_aquisicao`, `canal_aquisicao_detalhe` (opcionais); vazio + pré-contrato com canal → grava o da resposta | idem | 403 |
| `PATCH /api/events/<id>` e `/comercial` | idem; ausente = não mexe | idem | 404 se o evento não existe, depois 403; satélite 409 no `/comercial` |
| `GET /api/events/<id>` | `venda.canal_aquisicao: null \| {codigo, rotulo, detalhe, informado_por}`; _(nona rodada)_ `venda.canal_da_cliente` (Q10 = B), `venda.cliente_ja_fez_festa` (Q6), `venda.falta_canal` (Q7) | COMERCIAL, FINANCEIRO, SUPERADMIN | os outros papéis não recebem o bloco `venda` |
| `GET /api/clientes/<id>` | `como_conheceu`, `events[].canal_aquisicao`; _(nona rodada, Q6)_ com `?antes_de=AAAA-MM-DD`, `festa_anterior: "AAAA-MM" \| null` | COMERCIAL, FINANCEIRO, SUPERADMIN | 403 |
| `GET /api/formularios/<tipo>/schema` (público) | `campos[].show_when?: {key, equals}`; o campo de canal com `required: true` (dado, não contrato novo) | qualquer um | — |
| `PATCH /api/formularios/editor/campo/<id>` | _(Q4 = A)_ recusa mudar `options` do campo de canal | SUPERADMIN | 403; 400 na recusa |
| `POST /api/formularios/<tipo>` (público) | _(06/10, 2ª rodada)_ grava `form_responses.acquisition_channel`; corpo, 201 e `wa_link` iguais — canal que não casa nunca vira 400; _(nona rodada, Q2)_ canal **em branco** → 400 em `fields.<chave>`, como todo obrigatório | qualquer um | — |
| `GET /api/formularios/respostas` | _(Q8 = D)_ aceita `?canal=<código>\|sem`, junto do `filtro`; cada resposta ganha `canal_aquisicao` (rótulo ou `null`) | COMERCIAL, FINANCEIRO, SUPERADMIN (`_require_vendas`) | 403 |

_(14/10, nona rodada — Q2 e Q5.)_ Saíram da tabela as linhas do orçamento (`/orcamento/opcoes`,
`/orcamento/salvar`, `/orcamento/historico`), a do `/events/new/prefill` e a do
`PATCH …/orcamento` da 273: nenhuma muda.

Código de canal inválido no corpo: 400 com `fields: {canal_aquisicao: "Canal inválido"}`
(envelope de `json_error`). O portal do artista e o elenco **nunca** recebem o canal: ele só
existe no bloco `venda`.

_Crítica de completude (02/10) — o que a frase acima não cobre:_ o **canal gravado** só existe no
bloco `venda`, mas a **resposta da cliente** à pergunta fica em `FormResponse.data`, e há um leitor
fora do bloco `venda`: a Fila de Impressão do Artista 3D (`GET /api/3d/fila`,
`impressoes3d_read.py:99`, gate ARTISTA_3D/SUPERADMIN) leva o pré-contrato ligado ao evento com
**todos os campos preenchidos** (`serialize_form_response`, `impressoes3d_ops.py:564-589`; montado
em `impressoes3d_read.py:64-68`). A partir do dia em que o dono criar a pergunta, o Artista 3D vê
"Como você conheceu a Manto?" e "Quem indicou?" — junto do telefone e do resto que ele já vê hoje.
Fica como está (premissa 27); o cenário 16 do verify passa a dizer isso em vez de "nenhum papel
fora da venda recebe". Os outros leitores de `FormResponse.data` (`GET /api/formularios/respostas/…`,
`_require_vendas` = COMERCIAL/FINANCEIRO/SUPERADMIN, `formularios_admin_read.py:34-37`) são os
mesmos papéis que leem o bloco `venda`.

Papéis que a tabela não nomeia, para o "deve falhar" (Princípio XIII; papéis de `RoleName`):
**sem sessão** → 401 JSON em todos os endpoints da tabela, menos o schema público;
**MARKETING**, **ENSAIO**, **REVENDEDOR_EDUCAMANTO** e **ARTISTA_3D** → 403 em `/clientes/<id>`,
`/formularios/respostas` e `/events/new/options`, e `GET /api/events/<id>` sem o bloco `venda`;
**FINANCEIRO** → 403 em `/events/new/options` e `para-evento` (a tabela diz, o verify não
provava). "Ver como": o `_can_create_event` respeita o papel simulado (`docs/00` §4) —
Superadmin "vendo como Financeiro" leva 403 no `/comercial`; é o comportamento de hoje, escrito
para não virar surpresa. _(Nona rodada: saíram os gates do orçamento, que este item não toca.)_

**Por que `canal_aquisicao` e não `canal`.** No financeiro, "canal" já quer dizer outra coisa: o
canal **de venda** (Loja Virtual × presencial), em `vendas_ops.split_por_canal`
(`app/financeiro/vendas_ops.py:208`) e em `resumo_loja_virtual`, que devolve
`"canal": "Loja Virtual"` (`:231`). As chaves novas levam o sufixo para as duas ideias não se
confundirem num mesmo relatório do 6b.

### 4.7 O que não fazer

- **Não** criar tabela de canais nem tela de cadastro: a lista é uma decisão do dono (D9) e fica
  **fixa** no código (Q4 = A, 14/10); mudar a lista é pedido de alteração no sistema.
- **Não** reusar `Client.lead_origin`/`utm_*` (são do export do Kommo, 256) nem `Client.source`
  (como a ficha nasceu) nem `Talent.how_found_us` (é do artista).
- **Não** tocar o orçamento — calculadora, snapshot, histórico, PDF, mensagem, prefill nem o
  vínculo da 273 — nem a calculadora EducaManto _(14/10, nona rodada: Q2 e Q5)_.
- **Não** exigir canal para salvar evento, em tela nenhuma nem no servidor (Q1).
- **Não** gravar "Já fui cliente da Manto" sozinho nem trocar o canal pelo histórico da cliente:
  só o aviso (Q6 = B). **Nem** forçar o canal parceiro pelo BV: só a sugestão (Q3 = B).
- **Não** copiar a resposta de marketing para uma observação do evento (era a opção B da Q1 do
  item 1d): observação é texto livre, o 6b não soma texto. _(06/10)_ A 1d-Q1 saiu **A**, e a
  confirmação (1d-Q2, segunda rodada) também: pergunta nova fica só nas respostas do formulário.
  A de canal também aparece ali, como as outras, e vai ao evento **só** como canal, pelo caminho
  deste item; a lista de exclusão que a B do 1d pediria não existe mais (seção 9).
- **Não** filtrar nem contar o canal das respostas abrindo o JSON (`data`) a cada consulta
  _(06/10, segunda rodada — 1d-Q2)_: a chave depende do rótulo que o dono escreveu e o valor é o
  texto da opção; quem filtra ou conta lê a coluna `form_responses.acquisition_channel`
  (premissa 32). E **não** apagar nem regravar o texto do JSON quando a coluna é preenchida: ele é o
  que a cliente mandou (e o que a mensagem de WhatsApp mostrou).
- **Não** adivinhar canal por palavra solta nem gravar canal pelo BV: o que não casa vira alerta,
  e o BV só **sugere** o canal na tela (Q3 = B). Nem o contrário: o canal e o "Quem indicou?" nunca preenchem o
  **PIX** de quem recebe o BV — a regra de 06/10 o torna obrigatório em evento com BV, e quem o
  digita é a comercial, no BV (item 3a).
- **Não** ler valor de BV aqui: quanto o BV vale (desde 06/10, proporcional ao valor final —
  3a-Q1 = B) é do 3a, e quanto ele pesa como custo do canal é do 6b.
- **Não** tocar a Desempenho nem o Gasto Extra: é o 6b.

### 4.8 Docs

`docs/01` (colunas novas; contrato de `events/new/options`, `events`, `para-evento`, da lista de
respostas e da ficha da cliente), `docs/02` (campo no Novo evento e na aba Comercial, com a
sugestão do BV, o aviso da cliente que volta e o lembrete; filtro na tela Formulários; ficha da
cliente; os campos condicionais e a pergunta obrigatória do formulário público), `docs/03`
(entrada da feature + linha no índice), `docs/04` (invariante, _reescrita em 14/10_: "o canal é da
venda, mora no evento; vem da resposta da cliente quando o formulário é vinculado; a equipe só
informa quando não há resposta; nunca é obrigatório para salvar; o orçamento não tem canal" — e a
regra da Q10),
`docs/05` (dívidas da seção 8) e a nota de contrato em
`specs/177-migracao-ferramentas-react/contracts/api-endpoints.md` não se altera — o contrato novo
nasce na pasta da feature.

_Textos que passam a mentir no dia do deploy (crítica de completude, 02/10 — abertos nesta base):_

- `docs/01_SISTEMA_E_BANCO.md:1344-1345` e a linha **Formulários** de `docs/04_GUIA_DE_DOMINIOS.md`
  §6 (`:504`) descrevem o que `apply_event_link` leva ("a cliente nos dois sentidos…"): passa a
  levar também o canal, só para evento sem canal. A linha do `docs/04` também precisa de "o
  automático não liga a satélite nem a ensaio, mas liga a cancelado" — _(06/10, segunda rodada)_
  com a 1c-Q2 = B a frase vira "nem a cancelado", e mais: nenhum vínculo, automático ou à mão,
  chega a cancelado (a recusa é do núcleo). Quem a escreve é a 1c, que sobe antes; aqui só se
  confere que ela está lá e se acrescenta o canal ao que o núcleo leva.
- _(06/10, segunda rodada — 1d-Q2.)_ `docs/01`: a coluna `form_responses.acquisition_channel` (o
  que a cliente respondeu, preenchido no envio e pelo comando; não segue o canal do evento); e, na
  definição da resposta do formulário, que ela tem uma coluna de busca a mais. Com a Q8 = D
  (14/10), `docs/02` §`/formularios` ganha o filtro "Como conheceu a Manto?".
- `docs/02` §`/formularios`, bullet do **Editor de campos** (`:1503-1507`): "criar, editar,
  reordenar (↑/↓) e excluir" — a pergunta de canal e os dois detalhes deixam de ser excluíveis
  e, com a Q4 = A, as opções do canal deixam de ser editáveis; e o formulário público passa a ter
  campo que aparece conforme a resposta (hoje só o par fixo `descreva_outros`).
- `docs/01` §4.3 (tabela de gates): nenhum gate muda, mas a constituição pede a linha conferida
  para endpoint **alterado** (Portões de Qualidade) — conferir que as linhas da 4.6 estão lá (as
  dez da tabela, _nona rodada_: as do orçamento saíram, a lista de respostas entrou de vez).
- `docs/05`: dívida nova — `sync.py:180-184` engole com `except Exception: pass`, sem log, a falha
  de `retry_auto_link_pending`, que comita uma vez por ciclo; uma resposta que quebre o laço para
  todo vínculo automático sem ninguém saber (este item acrescenta código dentro do laço; não
  conserta o `except`, que é do sync — sem refatoração lateral).

## 5. Arquivos a tocar

**Backend**

_(14/10, nona rodada: ~16 arquivos — saíram `quote_ops.py`, `orcamento_read.py`,
`orcamento_write.py` e `orcamento_evento_ops.py`; entraram de vez `formularios_admin_read.py`
(Q8 = D) e `client_ops.py` (Q6 = B).)_

- `migrations/versions/<rev>_canal_de_aquisicao.py` (novo, à mão) — **quatro** colunas (três em
  `calendar_events`, uma em `form_responses`; a de `orcamento_history` saiu na nona rodada). Só
  DDL, aditiva. `down_revision` = a cabeça da `main` no dia do merge (hoje `a7c3e91f4d28`, a da
  303; a 1b e a 4b empilham antes — seção 9).
- `app/models.py` — três colunas em `CalendarEvent` (junto do bloco de venda, `:270-282`) e uma em
  `FormResponse` (`:1975-2052`, junto das colunas extraídas; o comentário diz que é o que a
  cliente respondeu, não o canal do evento). `OrcamentoHistory` não muda.
- `app/constants.py` — `CANAIS_AQUISICAO` (código, rótulo, pergunta de detalhe), ao lado de
  `CLIENT_RELATION_TIPOS` (`:50-56`).
- `app/marketing/canal_ops.py` (novo) — `canais`, `canal_label`, `normalizar`, `codigo_do_texto`.
- `app/calendar/routes.py` — `_build_event_create_options` (`:3113-3121`), `_create_event_row`
  (`:3324-3357`); `_build_orcamento_prefill` **não** (nona rodada). Arquivo sem
  índice e gêmeo Jinja ao lado: `Grep` antes, nada de "limpar". O 400 de "Canal inválido" do
  `POST` e do `PATCH` em bloco nasce em `_validate_event_core` (`:3204`), que é o mapa
  campo→mensagem dos dois — e é **compartilhado** com o `/basico` (`agenda_write.py:1089`) e com a
  criação Jinja (`routes.py:4007`): a regra nova só olha a chave quando ela vem em `data`, para
  esses dois chamadores seguirem iguais. No `/comercial` o mapa é
  `erros_do_valor_na_aba_comercial` (`agenda_write.py:1157`).
- `app/api/agenda_write.py` — `_build_create_event_data` (`:779-815`),
  `_build_update_event_data` (`:943-968`), corpo do `/comercial` (`:1136-1150`): leitura de
  `canal_aquisicao`/`canal_aquisicao_detalhe` com a regra "ausente não mexe".
- `app/calendar/event_ops.py` — `update_event_core` (`:876`, pelo `_gravar_venda_da_edicao` de
  `:846-873`, que já pula satélite) e `update_event_comercial` (`:1087-1152`): gravar canal,
  `informed_by`, `EventLog`. Uma função só (`aplicar_canal(event, data, *, informado_por)`)
  chamada pelos dois e pela criação.
- `app/api/agenda_read.py` — `venda.canal_aquisicao` (`:962-1001`); _(nona rodada)_
  `venda.canal_da_cliente` (Q10 = B), `venda.cliente_ja_fez_festa` (Q6) e `venda.falta_canal`
  (Q7, com a data de corte numa constante de `app/constants.py`).
- `app/clientes/client_ops.py` — _(nona rodada, Q6 = B)_ `festa_anterior(client_id, antes_de,
  sem_evento=None)`, ao lado de `list_client_form_history` (`:162-176`).
- `app/formularios/formularios_ops.py` — chaves reconhecidas (`:36-39`), `canal_da_resposta`,
  passo novo em `apply_event_link` (`:465-503`), `required` condicional do detalhe em
  `_validate_dynamic` (`:991-1021`), trava de opções em `update_field` (`:664-688`, Q4 = A).
  _(06/10, segunda rodada)_ `_save_response` (`:830-843`) grava a coluna nova da resposta, sem
  poder levantar; _(Q8 = D)_ `list_responses` (`:289-309`) aceita o canal.
- `app/calendar/group_ops.py` — _(06/10, segunda rodada — 1b-Q5 = B)_ as três colunas do canal
  entram no que a função da 1b "passar a venda para outro dia do grupo" leva ao novo principal
  (a função é da 1b, que sobe antes; aqui só a lista dela cresce).
- `app/api/formularios_admin_read.py` — _(Q8 = D)_ `?canal=` na lista (`:93-112`) e o rótulo do
  canal em `_response_summary` (`:53-82`).
- `app/formularios/pre_evento_ops.py` — `canal_aquisicao` e `canal_aquisicao_detalhe` em
  `valores`, alerta novo em `_MENSAGENS` (`:56-69`), chamada em `_cadastro` (`:379-392`).
- `app/api/formularios_write.py` — `show_when` em `_field_schema` (`:39-49`).
- `app/api/clientes_read.py` — `como_conheceu` e `events[].canal_aquisicao` (`:75-106`);
  _(nona rodada, Q6)_ `festa_anterior` com `?antes_de=`.
- `app/cli.py` — comando `formularios-canal` (dry-run por padrão), depois dos `formularios-*`
  (`:854-923`); _(nona rodada)_ marca o campo de canal obrigatório e regrava as opções (Q2, Q4). _(Crítica de completude, 02/10:)_ com o segundo relato (respostas já ligadas →
  canal do evento sem canal) e o relato da pergunta em dobro, numa transação só. _(06/10,
  segunda rodada:)_ e o terceiro relato (o canal das respostas que já chegaram, ligadas ou não, na
  coluna nova da resposta), antes do segundo.
- `app/calendar/sync.py` — **não** se toca (o `except: pass` de `:180-184` vira dívida no
  `docs/05`, seção 4.8); está aqui para ninguém "consertar de passagem".

**Frontend interno** (`frontend/apps/internal/src/`)

_(14/10, nona rodada: ~15 arquivos — saíram `lib/orcamento.ts`, `OrcamentoCalculadoraPage.tsx`
e `OrcamentoHistoricoPage.tsx`; entraram de vez `FormulariosAdminPage.tsx` (Q8 = D) e
`FormFieldEditor.tsx` (Q4 = A), e entrou `ColecoesComerciaisPanel.tsx` (Q3 = B).)_

- `lib/eventCreate.ts` — `EventCreateOptions.canais?`, `EventCreateInput`/`EventUpdateInput`
  (`:21-26`, `:119-183`); `OrcamentoPrefill` só é **lido** (a chave do BV da 3a, para a sugestão).
- `lib/eventFormSchema.ts` — `canal_aquisicao`, `canal_aquisicao_detalhe` no `eventSchema`
  (`:30-56`), opcionais, e em `DEFAULT_EVENT_FORM_VALUES` (`:121`).
- `components/EventFormBlocks/ValoresBlock.tsx` — o par de campos (`:214-237`), a marca
  "sugerido" e o aviso da cliente que volta.
- `pages/EventCreatePage.tsx` — pré-preenchimento do formulário (`:231-246`; a função
  `preencherCamposDoFormulario` em si está em `:69`), a sugestão do BV ao lado do quadro da 3a, a
  linha "vem da resposta da cliente ao salvar" e o corpo (`:403-441`).
- `pages/EventEditPage.tsx` — carregar e mandar o canal.
- `lib/formulariosAdmin.ts` — `ValoresDoFormulario.canal_aquisicao?`/`canal_aquisicao_detalhe?`;
  _(Q8 = D)_ o canal em `useFormResponses` (`:71-81`) e no tipo da linha.
- `pages/FormulariosAdminPage.tsx` — _(Q8 = D)_ o `select` "Como conheceu a Manto?" ao lado dos
  cartões e o canal na linha (seção 4.4).
- `lib/agenda.ts` — `venda.canal_aquisicao?`, `venda.canal_da_cliente?`,
  `venda.cliente_ja_fez_festa?`, `venda.falta_canal?` (`:448`).
- `lib/eventInline.ts` — `EventComercialInput` (`:84-96`) ganha `canal_aquisicao?` e
  `canal_aquisicao_detalhe?`: é o tipo do corpo do `/comercial` (faltava na lista).
- `components/FormFieldEditor.tsx` — _(Q4 = A)_ esconder a caixa de opções do campo de canal.
- `components/EventDetail/ComercialSection.tsx` — `VendaPanel` (linha, lembrete, aviso, "A cliente
  respondeu"), `VendaForm` (campo e sugestão do BV); o chip do orçamento **não** muda.
  _(Crítica de completude, 02/10:)_ a `VendaForm` (e a `EventEditPage`) só manda as chaves do
  canal quando o campo difere do **gravado** (seção 4.4).
- `components/EventDetail/ColecoesComerciaisPanel.tsx` — _(Q3 = B)_ "Quem recebe" da linha de BV
  nova sugerido do detalhe do canal (`AcrescimosPanel`, `:38`, `:115`, `:138`).
- `lib/clientes.ts` e `pages/ClientDetailPage.tsx` — "Como conheceu" e o canal por evento;
  `festa_anterior` no tipo (Q6).
- Um componente pequeno `CanalField` (select + detalhe + marcas) dentro de `components/`, usado
  pelo `ValoresBlock` e pela `VendaForm` — duas telas, um campo.

**Frontend público** (`frontend/apps/public/src/`)

- `lib/formularios.ts` — `FieldSchema.show_when?` (`:19-27`).
- `components/formularios/DynamicForm.tsx` — filtro por `show_when` (`:135-146`) e
  `buildFormData` (`:24-38`) mandando vazio o campo escondido.

**Portal** — nada. O canal nunca vai ao portal.

**Docs** — `docs/01`, `docs/02`, `docs/03`, `docs/04`, `docs/05` (seção 4.8).

**Specs / scripts** — `specs/NNN-canal-do-cliente/` (spec, plan, research, data-model, contracts,
tasks, `verify_NNN.py`). Nenhum script em `scripts/`: o único comando de produção é o
`flask formularios-canal`.

## 6. Verificação

`specs/NNN-canal-do-cliente/verify_NNN.py`, contra o `manto_local` (`DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). **O Google nunca é chamado**:
`app.calendar.routes.insert_event` é trocado por um falso, como em `verify_298.py:103` e
`verify_273.py:80-83`; o `PATCH` em bloco empurra o cabeçalho ao Google quando título, data,
horário, local ou descrição mudam (`_push_cabecalho_ao_google`, `event_ops.py:541`, chamado sob
`changed_core` em `:644`), então os cenários de edição usam o
`/comercial` (que não fala com o Google) e o do `PATCH` em bloco troca também o `update_event`
do serviço. Login só por `POST /api/auth/login`; tudo que o verify cria leva prefixo e é apagado
no fim; nenhuma `EventRole` semeada com personagem inventado.

**Leitura**

_(14/10, nona rodada: os números ficam — premissas e seções citam cenários pelo número; os que
saíram dizem "saiu", e os novos vão de 36 em diante.)_

1. `GET /api/events/new/options` (COMERCIAL) traz `canais` com 8 itens, na ordem da D9, e só
   `indicacao_parceiro` e `outro` com `detalhe_rotulo`. _(Nona rodada: o `/orcamento/opcoes`
   saiu — e ele **não** traz `canais`, regressão.)_
2. _(Trocado na nona rodada — o prefill do orçamento não leva canal.)_ Regressão no lugar dele: o
   prefill de um orçamento do espelho devolve exatamente as chaves de antes (nenhuma de canal).
3. `para-evento` de uma resposta com a pergunta respondida traz `valores.canal_aquisicao` e
   `"canal_aquisicao"` em `origem`; com um texto que não casa, traz o alerta
   `canal_sem_correspondente` com o texto e **não** traz `valores.canal_aquisicao`; de uma
   resposta antiga (sem a pergunta) não traz nem chave nem alerta, e o resto do payload é
   idêntico ao de antes (regressão da 298).
4. `GET /api/events/<id>`: `venda.canal_aquisicao` com código, rótulo, detalhe e
   `informado_por`; evento sem canal devolve `venda.canal_aquisicao = null`.
5. `GET /api/clientes/<id>`: `como_conheceu` é o canal do evento mais antigo que tem canal;
   cliente sem nenhum → `null`.
6. `GET /api/formularios/comum/schema` (sem login): o campo "Quem indicou?" vem com `show_when`
   apontando para a chave do campo de canal; os demais campos sem a chave.

**Escrita** (cada um conferido por **conexão separada** — hotfix 257)

7. _(Saiu na nona rodada — o `salvar` do orçamento não muda.)_
8. `POST /api/events` com formulário ligado e corpo igual ao canal do formulário → três colunas
   gravadas, `informed_by = 'formulario'`; com outro canal → `'manual'` (Q10 = B: a equipe pode
   trocar); sem formulário e com canal → `'manual'`; sem formulário e sem canal → 201, as três
   colunas `NULL` (Q1: nunca obrigatório). Com orçamento ligado, o canal gravado é o do corpo —
   o orçamento não interfere.
9. `PATCH /api/events/<id>/comercial` **sem** a chave `canal_aquisicao` num evento que tem canal
   → o canal continua lá (a regra do bundle antigo); com `canal_aquisicao: null` → limpa; com
   outro código → troca, `informed_by = 'manual'` e uma linha nova no `EventLog`.
10. `apply_event_link` num evento **sem** canal, com resposta de canal reconhecido → evento ganha
    o canal, `'formulario'`; num evento **com** canal → nada muda (prova por valor diferente; é a
    Q10 = B — com a A ou a C, troca e o `EventLog` guarda o anterior).
    Rodado também pelo caminho automático (`retry_auto_link_pending`), sem commit perdido.
11. _(Nona rodada, invertido.)_ `PATCH /api/events/<id>/orcamento` (273) num evento sem canal →
    o canal continua `NULL` e nenhum `EventLog` de canal nasce (o orçamento não tem canal).
12. Canal que pede detalhe sem detalhe → grava com detalhe `NULL` (não é erro); canal que não pede
    com detalhe no corpo → detalhe descartado.
13. `flask formularios-canal` sem `--execute` → nada muda no banco (contagem antes = depois);
    com `--execute` num banco sem os campos → três campos por formulário, `is_system = true`, o
    de canal com `required = true` e as opções da D9, os de detalhe com `required = false`
    _(nona rodada — Q2 e Q4)_; num banco com o campo criado à mão, não obrigatório e com uma
    opção escrita diferente → passa a obrigatório e com as opções da D9;
    segunda execução → zero mudanças (idempotente). Atenção à limpeza: os campos que o comando
    cria têm a chave canônica (sem o prefixo do verify) e `is_system = true`, que `delete_field`
    recusa — o verify guarda os ids de antes e apaga os novos por SQL direto no fim, senão o
    `manto_local` fica com três campos a mais em cada formulário público.
13a. Formulário público com "Quem indicou?" marcado **obrigatório** e canal "Instagram ou
    Facebook" → 201 (o `required` do detalhe só vale com a condição satisfeita); com o canal
    parceiro e o detalhe vazio → 400 em `fields.<chave do detalhe>`.
13b. _(Invertido na nona rodada — Q1.)_ `POST /api/events` com pré-contrato de canal
    reconhecido (`form_response_id`, como o seletor do bloco Cliente manda) e corpo
    `canal_aquisicao: null` → o evento nasce **com** o canal da resposta, `informed_by =
    'formulario'` (o vínculo da criação traz o canal); com corpo de outro canal → fica o do corpo,
    `'manual'` (Q10 = B). O `EventLog` do vínculo tardio pelo caminho automático sai com
    `actor_name = 'Sistema'`.
13c. `PATCH /api/events/<id>` (em bloco) num **satélite** com `canal_aquisicao` no corpo → 200 e
    canal do satélite intacto (a guarda de `_gravar_venda_da_edicao`).

**Deve falhar**

14. _(Trocado na nona rodada — o orçamento saiu.)_ `GET /api/formularios/respostas?canal=…` e
    `GET /api/clientes/<id>?antes_de=…` sem sessão → 401 JSON; como MARKETING → 403.
15. `POST /api/events` e `PATCH …/comercial` como FINANCEIRO, FIGURINO ou CASTING → 403; evento
    inexistente → 404.
16. `GET /api/events/<id>` como CASTING/FIGURINO/ENSAIO → resposta **sem** o bloco `venda` (e
    portanto sem canal); portal do artista (`/api/portal/…` do mesmo evento) → nenhuma chave
    contendo "canal" ou "acquisition" no payload inteiro. _(Crítica de completude, 02/10:)_ a busca
    por "canal"/"acquisition" não pega a **resposta** da cliente, cuja chave é a do editor
    (`como_voce_conheceu_a_manto`…): procure também a chave real (N1) e o rótulo "conheceu"; e o
    Artista 3D é a exceção documentada (cenário 29, premissa 27).
17. Código inventado (`"canal_aquisicao": "tiktok"`) em `POST /api/events` e `/comercial` → 400
    com `fields.canal_aquisicao`, nada gravado.
18. `PATCH …/comercial` em satélite de grupo → 409 como hoje, canal do satélite intacto.
    _(13/10, 1c-Q7 = A; com a 1c e a 1b na base)_ Em evento **cancelado**, como Superadmin:
    corpo com canal diferente do gravado → 409 `codigo: "cancelado"`, canal intacto (conexão
    separada); corpo com o mesmo canal e valor novo → 200, valor gravado, canal igual.
    _(13/10, quarta rodada — Q9 = A, 1c-Q11 = C:)_ corpo com o mesmo canal e **vendedor** novo
    → 200, vendedor trocado, canal igual (o bundle que manda o bloco inteiro não quebra).
19. _(Q4 = A.)_ `PATCH /api/formularios/editor/campo/<id>` mudando as opções do campo de canal
    → 400; mudando só o rótulo ou o "obrigatório" → 200. Como COMERCIAL → 403.
20. _(Invertido na nona rodada — Q1 = A: nunca obrigatório.)_ `POST /api/events` com a chave
    `canal_aquisicao` vazia e sem pré-contrato → 201, sem canal; idem com
    `is_cortesia_permuta = true` e com "Valor a definir"; `PATCH …/comercial` limpando o canal →
    200.
20a. _(Saiu na nona rodada — não há "Não perguntei".)_
20b. _(06/10, Q3; nona rodada: B.)_ Nenhum caminho deste item **grava** `bv_recipient` nem
    `bv_pix` (`event_acrescimos`) nem grava canal pelo BV — evento criado de orçamento com BV,
    corpo sem canal e sem pré-contrato → nasce sem canal (a sugestão é só da tela, e só vai ao
    banco se a pessoa salvar com ela, como qualquer canal `manual`); evento com BV e corpo com
    `canal_aquisicao = "instagram_facebook"` → 201, gravado (sugere, não força). As sugestões
    (canal "Indicação do buffet…" e "Quem recebe" a partir do "Quem indicou?") se conferem na tela
    aberta.

**Regressão**

21. _(Saiu na nona rodada — o item não toca `calculate_quote`; a regressão do orçamento é a do
    cenário 2.)_
22. _(Saiu na nona rodada — o orçamento não tem canal.)_
23. Formulário público: enviar resposta com a pergunta preenchida → 201, `wa_link` presente, e a
    resposta guarda a chave do campo; _(nona rodada — Q2)_ **sem** a pergunta preenchida, com o
    campo de canal obrigatório → 400 em `fields.<chave>` e nenhuma resposta gravada (conexão
    separada); com o campo desmarcado como obrigatório no editor → 201 sem canal.
24. Evento vindo do sync do Google (sem orçamento, sem formulário) abre com
    `venda.canal_aquisicao = null` e salva o `/comercial` normalmente.
25. Excluir evento com canal (vazio de dinheiro) segue funcionando — o canal é coluna, não tabela.

**Acrescentados na crítica de completude (02/10)**

26. **Erro no caminho automático não perde vínculo.** Duas respostas pendentes para dois eventos
    do verify, uma com texto de canal que não casa e outra que casa: `retry_auto_link_pending()`
    devolve 2, os dois vínculos estão no banco (conexão separada), só o segundo evento ganhou
    canal. Envio público com texto de canal desconhecido → 201 e o vínculo da cliente por telefone
    (`client_link_source = 'auto_phone'`) continua gravado.
27. **Formulário aberto com dado velho.** Evento sem canal; `PATCH /api/events/<id>/form-response`
    liga uma resposta com canal → o evento ganha o canal; em seguida `PATCH …/comercial` **sem** a
    chave `canal_aquisicao` (o que a `VendaForm` manda quando ninguém mexeu no campo) → o canal
    continua; a linha de comissão do evento não muda quando só o canal mudou. A metade de tela
    (a `VendaForm` não manda a chave intocada) se confere na tela aberta.
28. **Deve falhar, papéis que faltavam (4.6).** Sem sessão → 401 JSON em `/events/new/options`,
    `para-evento`, `POST /api/events`, `/comercial`, `/clientes/<id>` e
    `/formularios/respostas`; MARKETING, ENSAIO, REVENDEDOR_EDUCAMANTO e ARTISTA_3D → 403 em
    `/clientes/<id>`, `/formularios/respostas` e `/events/new/options`, e `GET /api/events/<id>`
    sem o bloco `venda`; FINANCEIRO → 403 em `/events/new/options` e `para-evento`. _(Nona
    rodada: saíram os endpoints do orçamento.)_
29. **Artista 3D.** Se a Fila de Impressão do espelho tiver presente em evento com pré-contrato
    que responda à pergunta, `GET /api/3d/fila` como ARTISTA_3D traz a resposta no extrato
    (premissa 27, comportamento documentado, não falha); fila vazia → conferido por leitura de
    `serialize_form_response` e anotado no relatório do verify.
30. **Comando — o que já estava ligado e a pergunta em dobro.** Evento principal sem canal ligado a
    resposta com canal: sem `--execute` nada muda; com `--execute` → canal, `informed_by =
    'formulario'`, `EventLog` com `actor_name = 'Sistema'`; evento com canal e satélite intactos;
    segunda execução → zero. Formulário com dois campos de canal → relatado, nenhum campo criado.
31. **"Só grava em evento sem canal" sob concorrência** (Q10 = B). Sessão A carrega um evento sem canal; uma conexão
    separada grava canal X e comita; o passo do vínculo tardio roda na sessão A → o canal continua
    X e nenhum `EventLog` de canal nasce (prova por valor diferente).

**Acrescentados com a segunda rodada de 06/10**

32. **O canal da resposta fica no campo, com ou sem evento (1d-Q2).** Envio público com
    "Instagram ou Facebook" e data sem evento → 201, a resposta sem `event_id` e
    `form_responses.acquisition_channel = 'instagram_facebook'` (conexão separada); com um texto
    que não casa (`"TikTok"`) → 201, `wa_link` presente e a coluna `NULL` (o texto no JSON); sem a
    pergunta preenchida e o campo desmarcado como obrigatório no editor → `NULL` (com ele
    obrigatório, o envio é recusado — cenário 23). Ligar a resposta a um evento, desligar e encerrar → a coluna não
    muda; trocar o canal do evento no `/comercial` → a coluna da resposta não muda. E a coluna bate
    com `canal_da_resposta` sobre o JSON em **todas** as respostas do espelho que têm a pergunta
    (no espelho de 30/09 são zero — N1; o cenário cria as suas).
33. **Comando — terceiro relato.** Resposta do verify com a pergunta e a coluna vazia (gravada por
    SQL, como se tivesse chegado antes do deploy), uma ligada e outra sem evento: sem `--execute`
    nada muda; com `--execute` as duas ganham o código; texto que não casa fica `NULL` e sai no
    relato; segunda execução → zero. Junto do cenário 30, na mesma execução.
34. **A venda muda de dia e o canal vai junto (1b-Q5 = B; roda com a 1b na `main`).** Grupo do
    verify com canal, detalhe e `informed_by` no principal; cancelar só o 1º dia pelo caminho da
    1b (com o dublê do Google e a trava de e-mail do verify dela) → as três colunas estão no novo
    principal e vazias no antigo 1º dia (conexão separada). Molde e limpeza: os do verify da 1b.
35. _(Q8 = D.)_ `GET /api/formularios/respostas?canal=instagram_facebook` como
    COMERCIAL → só respostas com esse código, inclusive as sem evento, combinando com `filtro`;
    `?canal=sem` → as sem código; código inventado → lista inteira, como o `filtro` desconhecido;
    cada linha traz `canal_aquisicao` (rótulo ou `null`); como MARKETING → 403 (deve falhar).

**Acrescentados com a nona rodada de 14/10**

36. **A cliente que volta (Q6 = B).** Cliente do verify com um evento vivo anterior (data X), um
    cancelado mais recente que X e formulários de festa com `event_date` 60 e 10 dias antes da
    data pedida, mais um encerrado como "Teste": `GET /api/clientes/<id>?antes_de=…` →
    `festa_anterior` = o mês do mais recente entre X e o de 60 dias (o cancelado, o de 10 dias e o
    "Teste" não contam); sem `antes_de` a chave não vem; `GET /api/events/<id>` do evento novo
    dessa cliente → `venda.cliente_ja_fez_festa` igual. Nada no banco muda (o canal do evento
    continua o que era — conexão separada).
37. **Lembrete (Q7 = B).** `venda.falta_canal`: evento criado pelo verify (depois da data de
    corte), com venda e sem canal → `true`; com canal → `false`; sem venda, permuta/cortesia ou
    satélite → `false`; um evento do espelho criado antes do corte, com venda e sem canal →
    `false`; com a 1c na base, cancelado → `false`.
38. **A cliente respondeu outra coisa (Q10 = B).** Evento com canal `manual` X; liga-se uma
    resposta de canal Y → o canal continua X (conexão separada) e `venda.canal_da_cliente` = Y;
    resposta de canal X → `venda.canal_da_cliente = null`; sem resposta ligada → `null`. (Com a
    Q10 em A ou C, o cenário vira "passa a Y, com o `EventLog` do anterior".)

**Limpeza dos envios públicos (13a, 23, 26, 32).** O envio cria, além da resposta, a notificação
interna "Nova resposta" para COMERCIAL/SUPERADMIN reais do espelho quando a resposta não liga a
evento (`notificar_resposta_formulario`, `notificacoes_ops.py:205`) — o verify apaga pela entidade
da resposta. E o telefone do envio **não** pode bater com ficha nenhuma do espelho: com uma só,
`attempt_auto_link_client` liga a resposta e completa CPF/CNPJ e endereço na ficha de uma cliente
de verdade (comentário em `formularios_write.py:117-121`). Use um telefone conferido como livre
antes do envio, ou o da ficha que o próprio verify cria.

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados
(`ruff format` só em `canal_ops.py` e na migration); migration aplicada no `manto_local` e
`flask db downgrade -1` + `upgrade` de novo; **telas abertas** (skill `manto-conferir-tela`),
_reescrito em 14/10, nona rodada_: Novo evento a partir de formulário (o canal "do formulário", o
alerta de texto que não casa), a partir de orçamento com BV e sem formulário (a sugestão
"Indicação do buffet…" e, com formulário de indicação de parceiro, o "Quem recebe o BV" sugerido),
com o pré-contrato escolhido no seletor (a linha "vem da resposta da cliente ao salvar") e com
cliente que já fez festa (o aviso); aba Comercial (ler e editar; o lembrete; a sugestão do BV na
`VendaForm` e no editor de Acréscimos; "A cliente respondeu"; o aviso); tela Formulários com o
filtro de canal; editor de campos (sem a caixa de opções no campo de canal); ficha da cliente; a
calculadora **sem** campo novo; **formulário público em viewport mobile** (a pergunta com o
asterisco de obrigatória, "Quem indicou?" e "Qual?" aparecendo e sumindo); e-mail real travado (nenhum caminho deste item envia e-mail, mas
o `create_app` do verify sobe com as travas de sempre).

## 7. Dúvidas de implementação (para o dono responder)

A D8 e a D9 decidem **o quê** e **a lista**. O que falta é regra de uso. Nenhuma das perguntas
abaixo reabre a lista nem as três peças. (Se a pergunta é obrigatória **para a cliente** no
formulário já é escolha sua, hoje, na caixinha "obrigatório" do editor de campos — não é dúvida
da feature.) São oito: as sete primeiras, da que mais muda o desenho para a que menos muda, e a
Q8, que nasceu da sua resposta de 06/10 no item 1d. _(Conferência de 13/10.)_ E a **Q9**, que
nasceu da sua resposta de 13/10 na 1c-Q7 (o canal do cancelado ainda se corrige?) — nove ao todo
_(a Q9 respondida em 13/10, quarta rodada: A)_. "Relatório por canal" é a aba nova da tela
Desempenho (item 6b), que soma o que este item grava; quatro perguntas daqui (Q3, Q5, Q7 e Q8)
mudam o que ela mostra e por isso não se repetem lá. _(14/10, nona rodada.)_ Q1 a Q8 respondidas
(a Q2 com "nenhuma das opções": a calculadora não pergunta, e a pergunta fica obrigatória no
formulário). Da sua resposta nasceu a **Q10** (no fim): quando a resposta da cliente e o que a
equipe escolheu divergem, qual fica — é a única aberta. _(A frase do começo, "se a pergunta é
obrigatória para a cliente é escolha sua, na caixinha do editor", continua certa: você escolheu
que é, na Q2, e a instalação já a marca — seção 4.3.)_

### Q1 — A equipe é obrigada a informar o canal, e em que momento: já no orçamento, só ao criar o evento, ou nunca?

**Por que importa:** o relatório por canal que você já decidiu (a aba nova da tela Desempenho)
mostra **orçamentos** e **eventos** por canal, e cada coluna só vale pelo que a equipe preencher.
São ~460 orçamentos por mês e só ~9% viram evento: obrigar no orçamento é uma pergunta a mais em
toda cotação; não obrigar em lugar nenhum deixa o relatório com um balde grande de "Sem canal
informado".

**Recomendado:** Opção C — o orçamento continua rápido; todo evento criado pelo sistema nasce com
uma resposta (como o "Vendedor responsável", que o Novo evento já exige hoje); e quando a
vendedora não sabe, ela diz que não sabe, em vez de inventar um canal ou escolher "Outro". O
preço: a coluna "orçamentos por canal" só conta os orçamentos em que a vendedora preencheu por
conta própria — quem quer medir também o orçamento que não fechou escolhe a D.

| Opção | Descrição |
|---|---|
| A | Opcional sempre (orçamento e evento). Quem não preencher cai em "Sem canal informado" no relatório. Nada trava. |
| B | Opcional no orçamento; **obrigatório para salvar o Novo evento**. Sem resposta da cliente, a vendedora escolhe "Outro" e escreve. |
| C | Como a B, mais uma opção **só da equipe**, "Não perguntei", que não aparece no formulário da cliente (a lista que você aprovou para a cliente não muda): o Salvar nunca fica preso, mas alguém teve de escolher, e o relatório separa "não perguntei" de "esqueci". Se a cliente responder depois no formulário, a resposta dela entra no lugar do "Não perguntei". |
| D | Obrigatório **já no orçamento** (toda cotação) e no evento, com o mesmo "Não perguntei" da C para quando a vendedora não souber. Mede também os orçamentos que não fecharam, ao custo de uma escolha a mais em cada um dos ~460 por mês. |

Em qualquer opção: (1) permuta e cortesia nunca exigem canal (foram 18 dos 199 eventos criados no
sistema desde junho), nem os outros dias de uma venda de vários dias — o canal é o do 1º dia; (2)
evento que vem do Google Agenda nasce sem canal (21 de 220 desde junho, 13 deles com venda) e não
é travado — o que fazer com ele é a Q7; (3) editar um evento que já existe nunca fica preso por
falta de canal.

**Resposta do dono:** A, com regra nova — "A pergunta de onde conheceu a Manto virá do formulário que a cliente preencheu. Ao criar o evento e vincular um formulário, deve vir essa info do formulário. E não deve ser obrigatório para criar o evento." *(14/10/2026, nona rodada)*

**Leitura:** a fonte do canal é a resposta da cliente no formulário. Ao criar o evento com um formulário vinculado, o canal vem dele; o campo não é obrigatório para salvar o evento. O orçamento não pergunta (6a-Q2).

**Consequência no plano:** cabeçalho e resumo; ideia central da seção 4; 4.1 (sem "Não
perguntei"); 4.3 (o passo do vínculo preenche o evento sem canal também na criação — saiu o
parâmetro que fazia o "vazio" da tela valer; nenhuma exigência no servidor); 4.4 (campo opcional,
prefill só do formulário, a linha "vem da resposta da cliente ao salvar"); cenários 8, 13b, 20 e
20a; premissas 6, 9 e 25; seção 10. Abriu a **Q10** (resposta da cliente × escolha da equipe).

### Q2 — Quando o orçamento diz um canal e a cliente respondeu outro no formulário, qual vai para o evento?

**Por que importa:** em 127 de 128 eventos com as duas fontes o formulário já tinha chegado
quando o evento foi criado — as duas respostas vão se encontrar na tela Novo evento quase sempre,
e uma delas tem de vir preenchida. No caso raro em que o formulário chega depois (1 em 128), o
evento já tem um canal que alguém escolheu, e é preciso dizer se a resposta da cliente passa por
cima.

**Recomendado:** Opção A — a cliente sabe por onde chegou melhor do que a anotação da primeira
conversa; a tela mostra a outra resposta logo abaixo e a comercial troca se quiser. E o que
alguém já conferiu não muda sozinho depois.

| Opção | Descrição |
|---|---|
| A | No Novo evento, o campo vem preenchido com a **resposta da cliente** (formulário), marcada "do formulário"; abaixo, "No orçamento: …". A comercial pode trocar antes de salvar. Formulário que chega **depois** de o evento já ter canal não troca nada sozinho. |
| B | Vem preenchido com o do **orçamento** (o que a vendedora anotou); abaixo, "A cliente respondeu: …". Formulário que chega depois não troca nada sozinho. |
| C | Quando divergem, o campo vem **vazio**, com as duas respostas à vista, e a comercial escolhe. Formulário que chega depois não troca nada sozinho. |
| D | **A resposta da cliente manda sempre**: vem preenchida como na A e, se o formulário chegar depois, **troca sozinha** o canal do evento, mesmo que a comercial já tenha escolhido outro (a troca fica no histórico do evento). |

Em qualquer opção: evento **sem** canal (ou com "Não perguntei", se a Q1 for C ou D) recebe
sozinho o canal do formulário ou do orçamento que for ligado a ele depois; e a comercial pode
trocar o canal na aba Comercial quando quiser — a tela mostra quem informou (a cliente, o
orçamento ou a equipe).

**Resposta do dono:** nenhuma das opções — "Acho que não é de fato importante ter o onde conheceu a Manto na calculadora de orçamento. Vamos deixar isso apenas como uma pergunta/resposta obrigatória no formulário." *(14/10/2026, nona rodada)*

**Leitura:** a calculadora de orçamento NÃO pergunta o canal; não há conflito orçamento × formulário porque o orçamento não tem canal. O canal é uma pergunta obrigatória do formulário da cliente (obrigatória para ela responder, não para a equipe salvar o evento — 6a-Q1).

**Consequência no plano:** saiu tudo o que punha o canal no orçamento — a coluna
`orcamento_history.acquisition_channel` (migration de 5 para 4 colunas), `/orcamento/opcoes`,
`salvar`, histórico, calculadora, "Recalcular", o canal no prefill do orçamento e no vínculo da
273, o chip do orçamento, os cenários 2, 7, 11, 14, 21 e 22 (trocados ou invertidos) e ~10
tarefas; o comando de adoção marca a pergunta como obrigatória (4.3); a coluna "Orçamentos" da aba
do 6b fica sem fonte (seção 9). A dependência do snapshot do orçamento (onda 3) cai; fica a da 3a,
pela sugestão da Q3.

### Q3 — Orçamento ou evento com BV deve puxar o canal "Indicação do buffet, espaço ou cerimonialista"?

**Por que importa:** em 06/10 você definiu o BV — "um extra que a pessoa que indicou a Manto cobra
de um terceiro", repassado a ela quando a cliente paga — e mandou que evento com BV só vá para a
agenda com o PIX de quem recebe (item 3a). Então todo BV tem alguém que indicou, e quem recebe o
BV é essa pessoa. A mesma história passa a ficar em dois lugares: no canal ("Indicação do buffet,
espaço ou cerimonialista" + "Quem indicou?") e no BV (quem recebe + PIX). E você decidiu que o BV
é o custo do canal parceiro (D8): se um evento com BV estiver marcado "Instagram ou Facebook", o
relatório por canal fica com o BV como custo do parceiro e a venda como resultado do Instagram —
custo de um lado, faturamento do outro. São 35 orçamentos com BV desde junho. Esta pergunta é só
sobre **o que a tela faz na hora de lançar**; em que linha do relatório pesa o BV de um evento
marcado em outro canal é a pergunta do BV no plano do relatório (6b) — com C aqui, lá sobram só
os eventos sem canal; com D, sobram também os de "Indicação de amigo ou familiar".

**Recomendado:** Opção B — pela sua definição, todo BV vem de alguém que indicou a Manto, então a
sugestão acerta na maioria das vezes e poupa escrever duas vezes o nome de quem indicou. Mas a
lista tem duas indicações ("de amigo ou familiar" e "do buffet, espaço ou cerimonialista"), e a
cliente pode ter respondido outro canal no formulário: travar (C) passa por cima das duas coisas,
exigir (D) passa por cima da resposta da cliente, e a sugestão custa um clique para corrigir. Se
você quer que o relatório nunca mostre BV fora de uma indicação, a escolha é a D.

| Opção | Descrição |
|---|---|
| A | Não liga uma coisa à outra. O canal é o que foi informado; o BV (quem recebe e PIX) é o que foi cobrado, cada um digitado no seu lugar. Como somar fica só para o relatório. |
| B | **Sugere**: ao incluir BV no orçamento com o canal vazio, o canal vem como "Indicação do buffet, espaço ou cerimonialista" (dá para trocar, inclusive por "Indicação de amigo ou familiar"). No evento, o que foi escrito em "Quem indicou?" já vem como sugestão do **nome** de quem recebe o BV (dá para trocar); o PIX a comercial digita. Esta segunda parte só existe depois que o BV do orçamento passar a chegar ao evento (item 3a). |
| C | **Força**: orçamento ou evento com BV é sempre do canal "Indicação do buffet, espaço ou cerimonialista"; o campo fica travado enquanto houver BV, e a resposta diferente que a cliente der no formulário fica só registrada no formulário. |
| D | **Exige uma indicação**: com BV, o canal tem de ser "Indicação do buffet, espaço ou cerimonialista" ou "Indicação de amigo ou familiar" — a comercial escolhe qual; as outras opções (inclusive "Não perguntei", se a Q1 for C ou D) ficam bloqueadas enquanto houver BV, e a resposta diferente da cliente fica só no formulário. O nome de quem recebe o BV vem sugerido a partir do "Quem indicou?", como na B. |

Em qualquer opção: o PIX de quem recebe o BV nunca vem do formulário nem do canal — a cliente não
é perguntada sobre isso; a comercial o digita no BV, e evento com BV não vai para a agenda sem ele
(sua regra de 06/10; onde e como isso é cobrado é do item 3a). O "Quem indicou?" continua
opcional para a equipe: o que fica obrigatório com BV é o PIX, no BV, não o detalhe do canal.

**Resposta do dono:** B — "b" *(14/10/2026, nona rodada)*

**Leitura:** sugere, não força. Como o orçamento não pergunta o canal (6a-Q2), a sugestão vale no evento: com BV e canal vazio, o canal vem sugerido como "Indicação do buffet, espaço ou cerimonialista" (dá para trocar); o nome de quem recebe o BV vem sugerido do "Quem indicou?" (dá para trocar).

**Consequência no plano:** 4.4 — no Novo evento (orçamento com BV, pela chave da 3a, e o "Quem
recebe o BV" do quadro da 3a a partir do "Quem indicou?" da cliente) e na aba Comercial (`VendaForm`
com BV nos acréscimos; "Quem recebe" da linha de BV nova no editor de Acréscimos); nada se grava
sozinho (cenário 20b); a 3a continua antes deste item (seção 9).

### Q4 — A lista de canais fica fixa no sistema, ou você quer poder mudar as opções pelo editor de campos, como em qualquer pergunta?

**Por que importa:** a mesma lista aparece em cinco lugares (calculadora, Novo evento, aba
Comercial, formulário comum, formulário corporativo) e é por ela que o relatório por canal
agrupa; hoje o editor de campos deixa você trocar o texto de qualquer opção da pergunta que criou,
e uma opção renomeada só no formulário deixa de casar com as outras telas.

**Recomendado:** Opção A — a lista é uma decisão sua (D9), não um ajuste do dia a dia; mudar um
canal muda relatório, e é melhor que isso passe por um pedido do que aconteça por um clique no
editor.

| Opção | Descrição |
|---|---|
| A | **Fixa.** No editor, a pergunta de canal permite mudar o texto da pergunta, a ajuda e o "obrigatório", mas não as opções. Mudar a lista é pedir uma alteração no sistema. Se você já criou a pergunta com alguma opção escrita de outro jeito, na instalação as opções são acertadas para a lista aprovada; as respostas que as clientes já deram continuam valendo. |
| B | **Editável no editor, só para o formulário.** O que a cliente escolher e não casar com a lista aparece no Novo evento como alerta ("a cliente respondeu X — escolha o canal"). Calculadora e evento seguem com a lista aprovada. |
| C | **Cadastro de canais** numa tela própria (incluir, renomear, desativar), valendo para todas as telas. É outra feature, do tamanho desta (tela nova, tabela nova), e esta espera por ela. |

Em qualquer opção: a pergunta de canal e as duas de detalhe ("Quem indicou?" e "Qual?") deixam
de poder ser **apagadas** no editor, como os campos que o sistema já usa (nome, data, WhatsApp);
e os dois detalhes passam a aparecer para a cliente só quando ela escolhe a opção que os pede.

**Resposta do dono:** A — "A" *(14/10/2026, nona rodada)*

**Leitura:** a lista de canais é fixa no sistema; no editor, só texto, ajuda e "obrigatório".

**Consequência no plano:** 4.1, 4.3 (o comando regrava as opções; `update_field` recusa mudar as
opções do campo de canal), 4.4 (o editor esconde a caixa de opções), 4.7, cenário 19 sem
condicional, seção 10 (+2). O cuidado da opção B (ler o `show_when` da opção do campo) saiu.

### Q5 — O orçamento EducaManto também pergunta o canal?

**Por que importa:** o EducaManto tem calculadora e histórico próprios (39 orçamentos e 2 eventos
até hoje); incluir é mexer em mais uma tela e em mais um tipo de orçamento salvo, e a lista que
você aprovou foi pensada para festa, não para escola. Sem a pergunta lá, os orçamentos do musical
não entram na coluna "orçamentos por canal" do relatório.

**Recomendado:** Opção A — o evento EducaManto ganha o canal no Novo evento ou na aba Comercial,
como qualquer evento; a calculadora do musical não muda.

| Opção | Descrição |
|---|---|
| A | Não. O canal de um evento EducaManto se informa no evento (Novo evento / aba Comercial), com a mesma lista e a mesma regra da Q1. O relatório conta os eventos EducaManto por canal, mas não os orçamentos do musical. |
| B | Sim: a mesma pergunta e a mesma lista na calculadora EducaManto, levada ao evento quando ele passar a nascer do orçamento do musical (item 2b) — este item passa a esperar por aquele. |
| C | EducaManto fica **fora** da medição de canais: nem a calculadora nem o evento perguntam, e ele não aparece no relatório por canal. |

**Resposta do dono:** A — "A" *(14/10/2026, nona rodada)*

**Leitura:** a calculadora EducaManto não pergunta; o evento EducaManto recebe o canal como qualquer evento.

**Consequência no plano:** nada a construir na calculadora do musical; a dependência condicional
do 2b saiu (seção 9). O evento EducaManto recebe o canal pelo formulário vinculado ou pela equipe,
como qualquer evento.

### Q6 — Quando a ficha mostra que a cliente já fez festa com a Manto, o sistema faz alguma coisa com o canal?

**Por que importa:** cliente que volta e é marcada como "Instagram ou Facebook" entra no
relatório por canal como cliente conquistada pelo Instagram, e barateia o custo por cliente desse
canal; dos 266 eventos com data desde junho, 17 são de cliente com evento anterior na agenda e 64
de cliente com formulário de festa mais antiga.

**Recomendado:** Opção B — avisa sem trocar: a cliente pode ter voltado justamente por um anúncio,
e quem decide é a comercial.

| Opção | Descrição |
|---|---|
| A | Nada. Vale o que foi respondido. |
| B | **Avisa**: no Novo evento e na aba Comercial, se a cliente ligada já tem evento ou formulário anterior e o canal é outro, aparece "Esta cliente já fez festa com a Manto em MM/AAAA" ao lado do campo. Não troca nada. |
| C | **Marca sozinho**: cliente com evento ou formulário anterior entra como "Já fui cliente da Manto" — passa na frente do que o orçamento e o formulário disserem (Q2) —, e a comercial pode trocar. |

**Resposta do dono:** B — "B" *(14/10/2026, nona rodada)*

**Leitura:** avisa "Esta cliente já fez festa com a Manto em MM/AAAA" ao lado do campo; não troca nada.

**Consequência no plano:** 4.3 ("Cliente": `festa_anterior` em `client_ops`, lida por
`venda.cliente_ja_fez_festa` e por `GET /api/clientes/<id>?antes_de=`), 4.4 (o aviso no Novo
evento e na aba Comercial), cenário 36, premissa 34, seção 10 (+3).

### Q7 — E os eventos que ficam sem canal — os que já estão na agenda no dia em que a feature subir e os que continuam chegando pelo Google Agenda: alguém preenche o canal deles?

**Por que importa:** no dia em que a feature subir, 94 eventos com data a partir de outubro (82
com venda) estarão sem canal; e, depois disso, cerca de 1 em cada 10 eventos novos continua
nascendo pelo Google Agenda, sem passar pela tela que pergunta (21 de 220 desde junho, 13 deles
com venda). Sem eles, o relatório por canal só enxerga o que foi lançado pelo Novo evento depois
da subida.

**Recomendado:** Opção B — a medição começa no dia da subida e o relatório diz "desde DD/MM":
perguntar agora a 82 clientes por onde chegaram, semanas depois, dá resposta ruim. Mas o evento
novo que entra pelo Google não deveria escapar da pergunta só por ter nascido fora do sistema.

| Opção | Descrição |
|---|---|
| A | Não. Evento sem canal fica "Sem canal informado"; quem abrir pode preencher, sem cobrança. |
| B | Lembrete discreto na aba Comercial ("Falta informar como a cliente conheceu a Manto") **só nos eventos criados depois da subida** que têm venda e estão sem canal — na prática, os que chegam pelo Google Agenda (e, se a Q1 for A, os que a equipe deixar em branco). Os 82 que já estão na agenda ficam como estão. Sem lista, sem trava. |
| C | O mesmo lembrete em **todo evento futuro com venda e sem canal**, inclusive os 82 que já estão na agenda. Sem lista, sem trava. |
| D | Uma lista "Eventos sem canal" na Home da comercial, para um mutirão de preenchimento. Tela a mais. |

**Resposta do dono:** B — "b" *(14/10/2026, nona rodada)*

**Leitura:** lembrete discreto na aba Comercial só nos eventos criados depois da subida, com venda e sem canal; os que já estão na agenda ficam como estão; sem lista, sem trava.

**Consequência no plano:** 4.3 (`venda.falta_canal`, com a data de corte), 4.4 (o lembrete no
`VendaPanel`), cenário 37, premissa 30, seção 10 (+2). Com a Q1 = A, o lembrete vale para todo
evento novo com venda e sem canal — os do Google e os criados sem formulário (61 de 220 desde
junho tinham venda e nenhum formulário, N6).

### Q8 — (nasceu da resposta de 06/10, segunda rodada) O "por onde as pessoas vieram" das respostas do formulário, inclusive das que não viram evento, já aparece em alguma tela nesta entrega, ou fica só o dado pronto para quando você pedir?

**Por que importa:** na confirmação do item 1d você escreveu: "no futuro eu vou querer fazer
filtros para ver por onde as pessoas vieram, por exemplo, para análise de marketing. Então espero
que seja possível mesmo com a resposta não indo para o evento." É possível, e fica garantido em
qualquer opção abaixo: cada resposta passa a guardar, num campo próprio que dá para filtrar e
contar, o canal que a cliente escolheu — também a que nunca vira evento. Sem esse campo, o canal
ficaria só no texto da resposta, e contar exigiria abrir resposta por resposta. Desde junho chegam
cerca de 50 respostas por mês, e 1 em cada 5 não está ligada a evento (44 de 204). O que falta
decidir é se alguma tela usa o dado já agora: a aba "Por canal" (a análise de marketing do item
6b) conta orçamentos e eventos por canal, não respostas de formulário; e a tela Formulários só
filtra pela situação da resposta (com evento, encerrada, sem destino).

**Recomendado:** Opção C — a análise de marketing que você descreveu é a aba "Por canal"; com a
coluna "Formulários" ela mostra o caminho inteiro por canal (formulários → orçamentos → eventos
→ faturamento) e conta também quem respondeu e não fechou, que é o caso que você levantou — por
cerca de três tarefas a mais e sem tela nova. O filtro na lista da tela Formulários (B) fica para
quando você pedir, como você disse ("no futuro"): o dado já estará lá desde o primeiro dia. Ao
pé da letra, porém, o seu "no futuro" vale para os filtros **e** para a análise de marketing, e
isso é a A: nada se perde com ela, porque o dado fica guardado desde a subida. A C só é a certa
se, para você, "no futuro" quer dizer "quando a análise de marketing por canal for feita".

| Opção | Descrição |
|---|---|
| A | **Só o dado, agora.** Nenhuma tela muda por isso; o filtro e a contagem viram um pedido futuro, pequeno e sem mexer no banco. |
| B | **Filtro na tela Formulários**: a lista de respostas ganha a escolha "Como conheceu a Manto?" (que se combina com os cartões de hoje), e o canal aparece na linha de cada resposta. Quem vê não muda (Comercial, Financeiro e Superadmin). A aba "Por canal" não conta formulários. |
| C | **Coluna "Formulários" na aba "Por canal"**: quantas respostas chegaram por canal no período, ao lado de orçamentos e eventos, inclusive as que não viraram evento; as encerradas como repetidas, preenchidas errado ou teste não contam. Só números, sem nome de cliente. A tela Formulários não muda. |
| D | **B e C.** |

Em qualquer opção: o campo vale a partir da subida, e as respostas que chegarem antes com a
pergunta respondida ganham o campo de uma vez, na instalação; ele guarda o que a cliente
respondeu e não muda quando a resposta é ligada a um evento, desligada ou encerrada, nem quando o
canal do evento é trocado; e quem vê a resposta não muda — ela já aparece hoje na tela
Formulários, na mensagem de WhatsApp da cliente e, nos eventos com impressão 3D, na Fila de
Impressão.

**Resposta do dono:** D — "D" *(14/10/2026, nona rodada)*

**Leitura:** as duas: filtro "Como conheceu a Manto?" na tela Formulários (com o canal na linha de cada resposta) e a coluna "Formulários" na aba "Por canal".

**Consequência no plano:** o filtro e o canal na linha são construídos aqui (4.3 "Lista de
respostas", 4.4, 4.6, cenário 35, seção 10 +4); a coluna "Formulários" é do 6b, que lê
`form_responses.acquisition_channel` (seção 9).

### Q9 — (nasceu da resposta de 13/10) Depois que o evento é cancelado, o canal ("Como conheceu a Manto?") ainda pode ser corrigido?

**Por que importa:** você decidiu que a tela do evento cancelado fica só para consulta, menos os
dados de venda — "podemos alterar valores e inserir pagamentos de multas, mas de resto melhor
não dar para mexer" (1c-Q7). O canal fica no mesmo formulário de venda da aba Comercial, ao lado
do valor e da forma de pagamento, mas não é valor nem pagamento; a resposta não diz de que lado
ele cai. Não mexe em dinheiro: o evento cancelado entra no relatório por canal com o que sobrou
(o retido), no canal que tiver — corrigir o canal depois só muda em que linha do relatório ele
aparece. Quem pode mexer nos dados de venda do cancelado é a 1c-Q8, aberta; esta pergunta é só
se o canal está entre eles. _(Costura de 13/10)_ A mesma pergunta, para o vendedor, os
acréscimos (com o PIX do BV) e os reembolsos, é a 1c-Q11, aberta no item dos cancelados
(recomendada lá: o PIX do BV e os reembolsos editáveis, o vendedor não) — convém responder as
duas juntas.

**Recomendado:** Opção A — segue o "de resto melhor não dar para mexer": o canal não é valor
nem pagamento, e a tela do cancelado fica um registro do que houve. O canal chega preenchido do
orçamento e do formulário, e quem quiser acertá-lo o faz antes de cancelar. Custa o mesmo que a
B (uma recusa e um cenário).

| Opção | Descrição |
|---|---|
| A | No cancelado o canal só se lê: o campo aparece travado, com o motivo, e o lembrete de "evento sem canal" (se a Q7 o trouxer) não aparece nele. |
| B | O canal conta como dado de venda: no cancelado, quem pode mexer nos dados de venda (a 1c-Q8) também corrige o canal; o lembrete da Q7, se houver, aparece também no cancelado sem canal. |

**Resposta do dono:** A — "Não." *(13/10/2026, quarta rodada)*

**Leitura:** no evento cancelado o canal só se lê.

**Consequência no plano:** o desenho da A deixa de ser condicional — seção 4.4 ("Evento
cancelado"), cenário 18, premissa 30, seção 9 (1b e 1c). Com a 1c-Q11 = C o vendedor passa a ser
editável no cancelado (pelo Superadmin, 1c-Q8 = A); o canal fica travado sozinho, não "como o
vendedor".

### Q10 — (nasceu da resposta de 14/10, nona rodada) Quando a resposta da cliente no formulário e o canal que a equipe escolheu no evento são diferentes, qual fica?

**Por que importa:** você disse que o canal "virá do formulário que a cliente preencheu" e que,
ao criar o evento e vincular um formulário, "deve vir essa info do formulário". Isso fecha o caso
comum (o formulário chega antes e preenche o evento). Ficam dois casos que a frase não decide: (1)
no Novo evento, o canal vem da resposta da cliente — a comercial pode trocá-lo antes de salvar,
ou ele fica travado? (2) o evento já tem um canal que a equipe escolheu (sem formulário: veio do
Google, ou a sugestão do BV foi aceita, ou o lembrete foi atendido) e **depois** o formulário da
cliente é vinculado com outra resposta — ela troca o que a equipe escolheu? Desde junho, 61 dos
220 eventos criados tinham venda e nenhum formulário — é onde a equipe escolhe —, e em 1 de 128
eventos com formulário ele chegou depois do evento. Lembre que o vínculo automático já errou: em
06/08 foram desfeitos 25 vínculos de formulário com o evento errado.

**Recomendado:** Opção B — é o mesmo jeito que você escolheu para o BV ("sugere, não força") e para
a cliente que já fez festa ("avisa, não troca"): a resposta da cliente entra sempre que o campo
está vazio e fica à vista quando é diferente, e quem decide é a comercial, com um clique. Na A e
na C, um vínculo automático errado troca um canal certo por um errado sem ninguém perceber. Ao pé
da letra, porém, "virá do formulário que a cliente preencheu" pode querer dizer que a resposta da
cliente **manda** — a equipe só escolhe quando não há resposta —, e isso é a A (ou a C, se a
comercial puder voltar o anterior à mão). A B só é a certa se, para você, "vir do formulário"
quer dizer "chegar preenchido do formulário", e não "ficar como a cliente respondeu". _(Conferência
de 14/10, nona rodada.)_

| Opção | Descrição |
|---|---|
| A | **A cliente manda, sempre.** Com resposta da cliente, o campo fica travado no Novo evento e na aba Comercial ("da cliente"); a equipe só escolhe quando não há resposta. Formulário vinculado depois troca o canal que a equipe tinha escolhido (a troca fica no histórico do evento). |
| B | **A cliente preenche, a equipe corrige.** O campo vem da resposta, marcado "da cliente", e a comercial pode trocar (no Novo evento e na aba Comercial). Formulário vinculado depois só preenche evento **sem** canal; se o evento já tem outro, a aba Comercial mostra "A cliente respondeu: …" ao lado, com um botão para usar a resposta. Nada troca sozinho. |
| C | **A cliente vence a equipe, mas a equipe pode corrigir depois.** Como a B no Novo evento (dá para trocar), mas o formulário vinculado depois **troca** o canal que a equipe tinha escolhido (fica no histórico); quem quiser volta o anterior à mão. |

Em qualquer opção: o canal nunca é obrigatório para salvar o evento (Q1); evento sem canal recebe
o da resposta da cliente quando o formulário é vinculado, por qualquer caminho; e a resposta da
cliente continua guardada no formulário como ela respondeu, para o filtro da tela Formulários e a
coluna "Formulários" da aba "Por canal" (Q8), qualquer que seja o canal do evento.

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho; o dono só precisa dizer se discorda.

1. **O canal é da venda e mora no evento** (três colunas em `calendar_events`). _(Nona rodada: o
   orçamento não guarda canal — Q2.)_ O formulário guarda na resposta — o texto no JSON, como
   toda pergunta, e, desde 06/10 (segunda rodada), o código num campo de busca da própria resposta
   (premissa 32) —, e a ficha da cliente **não ganha coluna**: mostra, como "Como conheceu", o
   canal do evento mais antigo que tenha canal (é só exibição — se preferir o da festa mais
   recente, é dizer). O relatório do 6b **não usa** "canal da cliente": lá o canal é sempre o do
   evento (premissa 11 do 6b), então o que a ficha mostra não muda número nenhum. _(06/10,
   segunda rodada — 1c-Q4.)_ Esse evento mais antigo pode ser um cancelado: o "Como conheceu" diz
   por onde a cliente chegou e mostra só o rótulo do canal, nada do evento — a regra "o cancelado
   não aparece nas telas" vale para a lista de eventos da ficha, que é da 1c.
2. **Coluna, não tabela**: nada novo entra no caminho de exclusão de evento.
3. **Nomes**: colunas `acquisition_channel` / `acquisition_detail` / `acquisition_informed_by`
   (inglês, como o resto do modelo); chaves de payload `canal_aquisicao` e
   `canal_aquisicao_detalhe` (o "canal" puro já é do financeiro); constante `CANAIS_AQUISICAO`.
4. **Códigos estáveis, rótulos literais da D9.** O banco guarda o código; o rótulo sai de
   `canal_label`. Trocar um rótulo no futuro não reescreve dado.
5. **O orçamento não tem canal** _(reescrita na nona rodada — Q2 e Q5; era "o canal fica fora do
   cálculo, entra no snapshot ao salvar")_: nem a calculadora normal nem a EducaManto perguntam,
   e a mensagem de WhatsApp e o PDF do orçamento não mudam.
6. **Resposta da cliente × escolha da equipe** — _é a **Q10** (nasceu em 14/10)_. Enquanto o dono
   não responder, o desenho segue a recomendada (B): o vínculo de formulário só preenche evento
   **sem** canal; o canal que a equipe escolheu fica, e a resposta diferente aparece ao lado
   ("A cliente respondeu: …"); desvincular não apaga; quem troca canal é gente, pela tela.
   _(Antes era a Q2, cujas opções falavam de orçamento × formulário; a Q2 saiu "nenhuma", porque
   o orçamento não tem canal, e o que sobrou da pergunta virou a Q10.)_
7. **Evento com mais de uma resposta** (33 casos no espelho): vale o canal da primeira resposta
   ligada que tenha um canal reconhecido; as seguintes não mexem (consequência da 6; com a Q10 em
   A ou C, vale a da resposta ligada por último).
8. **Quem disse é decidido no servidor** (`informed_by`: `formulario` | `manual`), comparando o
   que foi salvo com o que o formulário ligado diz — a tela não manda essa informação. A sugestão
   do BV aceita pela equipe é `manual`.
9. **Chave ausente não mexe** nos dois `PATCH` do evento: backend e frontend sobem separados, e
   bundle antigo fica horas no navegador. _(Nona rodada: não há obrigatoriedade a proteger — Q1.)_
10. **Texto que não casa não é adivinhado**: vira alerta com o texto da cliente, como a forma de
    pagamento da 298. Sem heurística por palavra solta.
11. **"Quem indicou?" e "Qual?" são texto livre** (até 200 caracteres), sem cadastro de parceiros
    e sem autocompletar. Consequência: o 6b agrupa por canal, não por parceiro ("Buffet X" e
    "buffet x" são dois textos). Ranking de parceiros, se um dia quiser, é outra feature — vai
    como dívida no `docs/05`. _(06/10)_ Pela definição do dono, quem recebe o BV é quem indicou:
    o nome de quem recebe (`bv_recipient`, `app/models.py:1863`, também texto livre de até 200
    caracteres) e o "Quem indicou?" falam da mesma pessoa e não se casam sozinhos — a ligação entre
    os dois é a Q3 (_nona rodada: B_ — o "Quem indicou?" só **sugere** o nome de quem recebe), e
    nenhum deles vira cadastro aqui.
12. **Campos condicionais** só para os dois detalhes, por um `show_when` que o servidor manda no
    schema; o par fixo `descreva_outros` fica como está.
13. **A pergunta que o dono criou é adotada por comando** (`flask formularios-canal`, sem
    `--execute` só relata), não pela migration: depende de dado criado à mão em produção, e
    migration que falha derruba o `startCommand`. A migration é só DDL, aditiva, sem ensaio de
    migração destrutiva.
14. **A resposta de canal aparece na mensagem de WhatsApp que a cliente envia** ao terminar o
    formulário, como todo campo preenchido (`_build_message`); não se filtra. _(06/10)_ É o que
    a 1d-Q1 = A pede para toda pergunta nova — "aparece normal nas respostas do formulário": a de
    canal segue visível no detalhe da resposta, na mensagem e no extrato do Artista 3D (premissa
    27), como as outras; o que este item acrescenta é levá-la ao evento como canal. _(06/10,
    segunda rodada)_ A confirmação (1d-Q2 = A) manteve isso, e acrescentou guardar o código
    também num campo de busca da resposta, para filtrar e contar sem o evento (premissa 32).
15. **RBAC sem novidade**: edita quem já edita a venda (COMERCIAL e SUPERADMIN); lê quem já lê o
    bloco `venda` (mais o FINANCEIRO); portal, elenco e os outros papéis nunca recebem. _(13/10,
    quarta rodada — Q9 = A:)_ no evento cancelado ninguém edita o canal, nem o Superadmin, que é
    o único a mexer nos dados de venda dele (1c-Q8 = A).
16. **Satélite de grupo comercial**: o canal é o do principal; o satélite não mostra nem edita, e
    os campos não entram em `SATELLITE_FIELDS_CLEARED`. Vale para os "dias adicionais" da 3b (D5:
    a venda fica no 1º dia). Resposta de formulário que o automático ligar a um satélite **não
    grava canal** (nem no satélite, nem no principal): no espelho há **zero** respostas ligadas a
    satélite, então levar o canal ao principal seria regra nova para caso que não existe.
    _(06/10, segunda rodada — 1b-Q5 = B.)_ Quando a cliente desiste só do 1º dia, a venda passa
    ao próximo dia que fica, que vira o principal — e o canal (código, detalhe e quem informou) vai
    junto, porque é dado da venda: este item acrescenta as três colunas ao que a função da 1b leva
    (seção 4.3, "Evento"; cenário 34). O antigo 1º dia, cancelado, fica sem canal.
17. **Sem inferência do passado**: nada de preencher canal dos eventos que já existem por
    `Client.source`, por BV ou por cliente recorrente. O que não tem canal fica vazio (o 6b chama
    de "Sem canal informado"). Para os eventos **novos**, o BV e a cliente que volta só sugerem ou
    avisam (_nona rodada: Q3 = B, Q6 = B_), nunca gravam. _(06/10, segunda rodada — 3a-Q4 = A: "Não mexer no
    passado. Vamos tratar daqui para frente apenas. Todos do passado já foram pagos, mas não quero
    ter que inputar agora.")_ Não há lista nem script do BV do passado (a D15 ficou sem efeito):
    os eventos que já existem não ganham BV, e não há BV do passado que pudesse puxar canal — a
    regra da Q3 vale só para o que for lançado depois do deploy da 3a. (A ressalva antiga, "se a
    lista do passado continuar", saiu.)
18. **A criação Jinja de evento não ganha o campo**; o evento nasce sem canal.
19. _(Nona rodada — Q2.)_ **O Histórico de orçamentos não muda**: o orçamento não tem canal.
20. **Loja Virtual fora**: pedido da loja não tem orçamento nem formulário de pré-contrato; o
    evento de venda virtual nasce sem canal de aquisição (o 6b já separa a loja pelo canal de
    venda).
21. **Um componente `CanalField`** para as duas telas internas que editam o canal (Novo evento /
    edição e aba Comercial), e a lista vinda do endpoint de opções do evento, que já existe —
    nenhum endpoint novo.
22. **`Client.lead_origin` e os `utm_*` ficam como estão** (256): continuam vazios enquanto o
    Kommo não exportar origem, e não se misturam com o canal declarado.
23. **O detalhe nunca é obrigatório para a equipe** (acrescentada na revisão de negócio, 02/10 —
    estava só no cenário 12 do verify): quem escolhe "Indicação do buffet, espaço ou
    cerimonialista" ou "Outro" no Novo evento ou na aba Comercial pode deixar
    "Quem indicou?" / "Qual?" em branco. Para a **cliente**, no formulário, vale a caixinha
    "obrigatório" do editor (só cobrada quando ela escolhe a opção que pede o detalhe); _(nona
    rodada)_ o comando cria os dois detalhes **não** obrigatórios — a Q2 fala da pergunta de
    canal, não dos detalhes.
    _(06/10)_ Continua valendo com BV: a regra nova do dono torna obrigatório o **PIX de quem
    recebe o BV**, que mora no BV (item 3a), não o "Quem indicou?" do canal — está dito ao dono no
    "Em qualquer opção" da Q3.
24. **A pergunta de canal e as duas de detalhe viram campo do sistema** nos dois formulários (não
    dá para apagar no editor), como os 11 campos do `comum` e os 6 do `corporativo` que o sistema
    já usa — dito ao dono no "Em qualquer opção" da Q4. _(Nona rodada — Q2.)_ O de canal nasce
    (ou passa a ser) **obrigatório** para a cliente; o "obrigatório" continua uma caixinha do
    editor (Q4 = A), então o dono pode desmarcar.
25. _(Saiu na nona rodada — Q1 = A: não há exigência de canal para a equipe em lugar nenhum.)_

_Acrescentadas na crítica de completude (02/10):_

26. **As respostas que já chegaram com canal levam o canal ao evento, uma vez, pelo comando.** Não
    é inferência (premissa 17): é a resposta da própria cliente, a mesma regra do vínculo tardio
    (só evento principal **sem** canal), aplicada ao que já estava ligado antes
    do deploy. É o que dá sentido ao "os dados começam a se acumular desde já" do pedido (seção
    1). Os eventos sem resposta ficam como estão (Q7 = B: sem lembrete nos de antes da subida). Se
    a Q10 sair A ou C, o comando segue a mesma regra do vínculo daquela opção (troca o canal da
    equipe pelo da resposta).
27. **O Artista 3D continua vendo o pré-contrato inteiro**, agora com a resposta de canal: é o
    comportamento de hoje (ele já vê telefone e tudo o que a cliente preencheu), e esconder um
    campo dali seria regra nova. Se o dono não quiser, é um filtro por chave em
    `serialize_form_response`. _(06/10, segunda rodada — 1c-Q2 = B: o evento cancelado sai da
    Fila e das pendências de presente; o extrato do pré-contrato dele sai junto.)_
28. **"Só grava em evento sem canal" é garantido no banco** (Q10 = B, a recomendada), não por
    leitura em Python: `UPDATE` condicional (ou `FOR UPDATE`) no passo do vínculo; e as telas de
    edição só mandam a chave do canal quando ela difere do gravado (seção 4.4). _(Nona rodada: o
    `set_event_orcamento` saiu daqui.)_
29. **`informed_by` diz quem informou o código**: mudar só o detalhe não o troca; limpar o canal
    limpa as três colunas.
30. **Lembrete da Q7** _(14/10, nona rodada: B — só nos eventos criados depois da subida, com
    venda e sem canal)_: não aparece em cancelado (13/10, abaixo), em evento marcado "Sumiu do
    Google Agenda", em satélite nem em permuta/cortesia (sem venda); a data de corte é a do deploy,
    gravada no código no dia do merge (como, é do plan).
    _(06/10, segunda rodada — 1c-Q4.)_ Conferido contra "o cancelado não aparece nas telas": o
    lembrete não é lista nem calendário — fica só na aba Comercial do próprio evento, que, depois
    da 1c, se abre pela página de Cancelamentos, pelo card "Cancelamentos do período", por link
    direto ou pelo sino (plano da 1c, seção 4). Não polui nada e o retido segue no relatório.
    _(A frase sobre a lista "Eventos sem canal" da Q7 = D saiu na nona rodada: a Q7 saiu B, sem
    lista.)_
    _(13/10, 1c-Q7 = A.)_ **O lembrete não aparece mais em cancelado** _(13/10, quarta rodada:
    Q9 = A, fixado)_: o canal do cancelado não
    se edita (seção 4.4), e um lembrete que pede um campo travado é pedido que ninguém cumpre. O
    retido segue no relatório, com o canal que o evento tinha ou como "Sem canal informado".
    Quem quiser o canal certo num evento que vai ser cancelado o informa antes.
31. **Desfazer o deploy é reverter o código, não a migration.** O `downgrade` derruba as quatro
    colunas e apaga todo canal gravado (o do evento e o da resposta); ele se testa
    no `manto_local` (seção 6) e não se roda em produção. Código antigo com as colunas a mais
    funciona (são `NULL`, ninguém as lê).

_Acrescentada com a segunda rodada de 06/10:_

32. **O canal da resposta fica num campo próprio da resposta, filtrável e contável — com ou sem
    evento** (1d-Q2: "espero que seja possível mesmo com a resposta não indo para o evento").
    É garantir o dado que o dono pediu, não tela nova: `form_responses.acquisition_channel` guarda
    o código que a cliente escolheu, gravado no envio (`_save_response`, sem poder levantar) e, para
    as respostas que chegaram antes do deploy, pelo terceiro relato do comando; o texto continua no
    JSON. É o que **a cliente disse** — não segue o canal do evento, não muda ao ligar, desligar ou
    encerrar a resposta, e não entra no relatório como canal da venda (lá vale o do evento,
    premissa 1). Só o código: o "Quem indicou?" fica no texto livre do JSON (premissa 11). Quem vê
    não muda (a resposta já é lida por Comercial, Financeiro e Superadmin, e pelo Artista 3D no
    extrato da Fila). _(Nona rodada — Q8 = D.)_ Duas telas usam o campo já nesta entrega: o filtro
    da tela Formulários (aqui) e a coluna "Formulários" da aba "Por canal" (6b).

_Acrescentadas com a nona rodada de 14/10:_

33. **A pergunta obrigatória se garante pelo comando de adoção, não pela migration** (Q2): o
    `--execute` marca `required=True` no campo de canal dos dois formulários (o comum e o
    corporativo — a D8 fala do "formulário de pré-contrato", e a tarefa do dono cobre os dois). Até
    o comando rodar, vale o que o dono marcou no editor.
34. **"Já fez festa" (Q6 = B)** = evento vivo da cliente com data anterior (sem o próprio evento,
    ensaio, satélite nem cancelado) **ou** formulário dela com data de festa pelo menos 30 dias
    antes, que não esteja encerrado como repetido, preenchido errado ou teste — a regra do N9. O
    aviso mostra o mês da mais recente; aparece com o canal vazio também (é quando mais ajuda) e
    some quando o canal é "Já fui cliente da Manto". É a cliente contratante
    (`CalendarEvent.client_id`; no Novo evento, a primeira cliente da lista).
35. **A sugestão do BV (Q3 = B) é só de tela** e, aceita, é um canal `manual` como qualquer
    outro; no Novo evento ela vem no campo (como os outros pré-preenchimentos), na `VendaForm` ela
    abre no campo quando há BV e o canal está vazio; com um pré-contrato escolhido e ainda não
    gravado, não há sugestão (a resposta da cliente vem ao salvar). O "Quem recebe o BV" sugerido vem do detalhe
    do canal (o "Quem indicou?") só quando o canal é a indicação de parceiro; o PIX nunca.
36. **O canal chega na criação pelo mesmo passo do vínculo** (Q1): o seletor "Pré-contrato" do
    bloco Cliente não preenche a tela, e o servidor grava o canal da resposta depois da linha do
    evento, se o corpo veio sem canal — a tela só avisa ("vem da resposta da cliente ao salvar").

## 9. Dependências e encavalamento

**Precisa subir antes**

- **3a** — _(reescrito em 14/10, nona rodada.)_ Dependência dura, agora **só pela Q3 = B**: a
  sugestão do canal no Novo evento lê a chave da 3a que diz que o BV vai nascer, e o "Quem recebe
  o BV" sugerido a partir do "Quem indicou?" é um campo do quadro do BV que a 3a cria no Novo
  evento — sem a 3a no ar, nenhum dos dois existe. Mesmos arquivos: o corpo do
  `EventCreatePage.tsx` (`:403-441` — a 3a **mantém** o `acrescimos: []` de `:432`, é o servidor
  que passa a gravar o BV; ela acrescenta um quadro sob os valores), `ValoresBlock.tsx`,
  `lib/eventCreate.ts`, `ColecoesComerciaisPanel.tsx` (o editor de Acréscimos). O que punha este
  item depois da onda 3 **inteira** era o canal no snapshot do orçamento —
  `_build_orcamento_prefill`, `OrcamentoCalculadoraPage.tsx`, `quote_ops.py` e o padrão de chave
  do snapshot que a 3b fixa. Com a Q2, nada disso é tocado aqui: a **3b** deixa de ser dependência
  (passa a "convém antes", abaixo, só por arquivo) e a amarra "o marketing depende do snapshot do
  orçamento da onda 3" do plano de setembro cai para este item.
  _(06/10)_ As respostas da 3a aumentam o que ela põe na mesma tela: o alerta da 3a-Q2 (valor de
  venda digitado à mão em evento ligado a orçamento com BV: o BV **não** entra sozinho, e a tela,
  nas palavras do dono, "alerta sobre isso e pede para que seja preenchido com atenção o BV e o
  valor total com BV" — _segunda rodada, 3a-Q4 = A:_ só em evento criado ou ligado a orçamento
  depois do deploy da 3a; os do passado ficam sem BV) e o **PIX obrigatório** de quem recebe o BV
  ao pôr na agenda um evento com BV. Onde esse PIX é pedido (Novo evento ou aba Comercial) é do
  plano da 3a — que o pede **no Novo evento** (quadro do BV com "Quem recebe o BV" e "PIX de quem
  recebe", obrigatórios quando o BV vai nascer — plano 3a, F1) e no editor de Acréscimos: o campo
  de canal deste item e o quadro do BV ficam lado a lado no `ValoresBlock`, e a sugestão da Q3 = B
  (nome de quem recebe a partir de "Quem indicou?") acontece na própria criação — nunca o PIX
  (seção 4.7). O valor do BV, que desde a 3a-Q1 = B acompanha o valor final na mesma proporção,
  não é lido por este item.
- **A pergunta criada pelo dono no editor** (tarefa dele, "agora"): não trava o código, mas a
  lista de chaves reconhecidas e a tabela de apelidos saem do que ele tiver criado (N1 em
  produção).
- **1b (dinheiro do cancelamento)** — _(06/10, segunda rodada — 1b-Q5 = B)_ passa a ser
  dependência de **código**: a função que passa a venda para o próximo dia do grupo
  (`group_ops`, plano da 1b, seção 4) é da 1b, e este item a estende com as três colunas do canal
  (seção 4.3, premissa 16, cenário 34). A 1b sobe na onda 1, antes de qualquer jeito; se a
  função dela listar os campos numa constante, é nela que as três entram.

**Convém subir antes** (mesmo arquivo, sem regra em comum)

- **3b** _(nona rodada — era dependência dura)_ — só por arquivo: a 3b mexe no prefill e no corpo
  do `EventCreatePage.tsx` (bruto ≠ venda, os dias) e no `ValoresBlock.tsx`; este item não toca
  `calculate_quote`, o snapshot nem a calculadora. Quem subir depois faz o rebase.
- **1d (298b)** — `pre_evento_ops.py` (`SINONIMOS`). Conflito de merge trivial. _(06/10)_ A Q1
  do 1d saiu **A (provável)**: "Como terá uma pergunta nova, ela deve agir como as outras. Aparece
  normal nas respostas do formulário." Com a A, o 1d não leva pergunta nova nenhuma ao evento e
  este item não precisa de lista de exclusão nem de aviso: a resposta de canal fica nas respostas
  do formulário como as outras (premissa 14) e vai ao evento só como **canal**, por
  `extrair_para_evento` e pelo vínculo tardio deste item (4.3) — que é a pergunta nova "pedida
  caso a caso" que a opção A de lá prevê, aqui pedida pela D8. _(06/10, segunda rodada)_ A
  confirmação veio: **1d-Q2 = A** — pergunta nova fica só nas respostas do formulário. A B de lá
  (pergunta nova vira observação do evento) e a C (o aviso) saíram, e com elas a lista de exclusão
  que este item acrescentaria: não há regra de "pergunta nova vai ao evento" para excluir as
  chaves de canal. A mesma resposta trouxe o pedido de filtrar "por onde as pessoas vieram" a
  partir das respostas, mesmo as que não viram evento — atendido aqui pelo campo da resposta
  (premissa 32) e, com a Q8 = D (14/10), pelo filtro da tela Formulários e pela coluna da aba do
  6b. O 1d não muda por isso. _(Nona rodada — Q2.)_ A pergunta de canal passa a ser obrigatória
  para a cliente; as chaves de `SINONIMOS` do 1d não a incluem e não precisam (o canal tem caminho
  próprio, 4.3).
- **4a (aniversariantes)** — `pre_evento_ops.py`, `EventCreatePage.tsx` e
  `_build_create_event_data`. Sem regra em comum; quem subir depois faz o rebase.

**Fila de migration** (cabeça hoje: `a7c3e91f4d28`, da 303)

- **1b** (2 tabelas) e **4b** (2 tabelas) sobem antes na ordem das ondas; o PLANO dava **4a**,
  **2a** e **2b** como "a decidir", e os planos dos itens já fecharam: **4a** sim (3 colunas em
  `calendar_events`), **2b** sim (uma, com coluna em `calendar_events`), **2a** só se a Q2 dele
  for B/C (uma coluna). A migration daqui nasce com `down_revision` = a cabeça da `main` no dia do
  merge; se outro item mergear primeiro, troca-se só essa linha. Não há conflito de conteúdo: nenhum outro
  item mexe em `form_responses` (a coluna da resposta é de 06/10, segunda rodada; grep em
  `docs/backlog/`), e em `calendar_events` cada um acrescenta colunas próprias. _(Nona rodada: a
  migration daqui passa a ter **quatro** colunas — a de `orcamento_history` saiu.)_
- **6b** tem a própria migration (`special_expenses.acquisition_channel`) e vem **depois** desta.
  _(Costura da nona rodada, 14/10.)_ Com a 6b-Q7 fora da D, a de lá ganha também uma coluna em
  `calendar_events` — `acquisition_event_id` (FK para o próprio evento, `ON DELETE SET NULL`, a
  ligação "Viu a Manto em") —, a mesma tabela das três daqui: a do 6b nasce com `down_revision` na
  daqui (ou na cabeça do dia, se outra subir entre as duas), nunca com o mesmo pai.

**Quem consome o que este item grava**

- **6b (gasto por canal e Desempenho)** — é o cliente deste item. O contrato de entrada que o
  plano do 6b pede está atendido: (1) lista única `CANAIS_AQUISICAO` + `canal_label` em
  `app/constants.py`/`canal_ops.py`, com os mesmos códigos que ele usa; (2) canal do evento em
  coluna (`calendar_events.acquisition_channel`, com `acquisition_informed_by` agora só
  `formulario` | `manual`); ~~(3) canal do orçamento em coluna
  (`orcamento_history.acquisition_channel`)~~ — _(14/10, nona rodada — Q2) **não existe mais**: o
  orçamento não tem canal, e a coluna "Orçamentos" da aba do 6b (e tudo que a cita: a tabela de
  números, os avisos de "orçamentos sem canal", o cenário 6 e a premissa 12 de lá, o "Em qualquer
  opção" da 6b-Q1) fica sem fonte; quem a tira ou a troca é o plano do 6b. A 6b-Q5 (Leitura do
  dono) já lista as contagens do Marketing como "formulários, eventos, clientes"._ O que fica
  para o 6b decidir — e o plano de lá já decidiu: grupo comercial e dias adicionais contam pelo
  principal; não existe "canal da cliente", o custo por cliente usa o canal de cada evento
  (premissa 11 de lá); e o BV de evento que não é do canal parceiro fica na linha do parceiro, com
  aviso (6b-Q3 = A, 14/10). Com a Q3 daqui em B (sugere, não força), o evento com BV marcado em
  outro canal continua possível — é o caso que o aviso de lá mostra. _(Nona rodada: a frase sobre
  a linha "Não perguntei" saiu — a Q1 saiu A, sem essa opção.)_ _(06/10)_ Quanto vale o BV que o 6b soma como custo do canal
  parceiro mudou (acompanha o valor final na mesma proporção, 3a-Q1 = B); este item não lê nem
  grava valor de BV, então o contrato de entrada do 6b não muda.
  O dia zero do "por canal" é o deploy deste item — subir o 6a algumas semanas antes do 6b dá ao
  relatório dado para mostrar.
  _(06/10, segunda rodada.)_ Um quarto dado fica pronto para o 6b: (4) o canal da **resposta** em
  coluna (`form_responses.acquisition_channel`, premissa 32). _(Nona rodada — Q8 = D.)_ O 6b o lê
  para a coluna "Formulários" da aba, que passa de condicional a certa — e, sem a coluna
  "Orçamentos", é ela o topo do funil por canal (formulários → eventos → faturamento). E duas respostas
  de outros itens mudam o que o 6b recebe sem mudar o contrato: com a 1b-Q5, a venda que passa de
  dia leva o canal junto (premissa 16), então o 6b continua contando a venda na linha certa; com a
  3a-Q4, não há BV do passado a chegar — o que isso faz nos meses antigos da aba está no plano de
  lá.
- **6b-Q4 — permuta e cortesia como canal** _(14/10, nona rodada; respondida no plano do 6b)_: "Cortesia/permuta
  é um canal de marketing e a pessoa pode indicar que viu a Manto em um evento X. Isso nos
  ajudaria a entender se o investimento por esses eventos valem a pena." O custo (o cachê da
  permuta na aba) é do 6b, mas as duas coisas que a frase não fecha caem **neste** item, se o dono
  responder que sim: (a) se o custo vai para o canal que já existe ("Vi um show da Manto em outra
  festa") ou para um canal **novo** na lista fixa (Q4 = A: a lista muda por pedido — este seria
  um), o que muda `CANAIS_AQUISICAO`, as opções que o comando regrava nos dois formulários e a trava
  do editor; e (b) como a cliente aponta "o evento X" — uma pergunta nova no formulário (que
  apareceria só com aquela opção, pelo `show_when` daqui), a comercial escolhendo o evento de
  permuta na aba Comercial, ou só pela data e o local —, o que pode pedir uma coluna a mais no
  evento (o evento de permuta de onde a cliente veio) e um campo a mais no `CanalField`. As
  perguntas são do plano do 6b, que as abre com recomendação; este plano **não** as repete, e o
  tamanho daqui (seção 10) não as conta. ~~Com a resposta, voltam para cá: um canal novo custa ~+2
  tarefas (constante, comando, cenário); "em qual evento?" no formulário ou na aba, ~+5 a 8 e uma
  coluna na migration.~~ _(Costura da nona rodada, 14/10 — o 6b abriu as perguntas: **6b-Q6**, em
  que linha pesa o cachê da permuta — rec. A, a de "Vi um show da Manto em outra festa", sem
  canal novo; **6b-Q7**, como a cliente aponta a festa — rec. A, texto "Em qual festa?" no
  formulário e a comercial liga a permuta na aba Comercial; **6b-Q8**, o que a aba mostra por
  permuta.)_ O que volta para cá, e **só com a resposta do dono**: (a) 6b-Q6 = B → um canal novo
  em `CANAIS_AQUISICAO`, nas opções que o comando regrava e na trava do editor (~+2 tarefas); (b)
  6b-Q7 = A → o detalhe "Em qual festa?" (texto, não obrigatório) no canal "Vi um show da Manto em
  outra festa": constante, campo criado pelo comando com `show_when`, `acquisition_detail` do
  evento e o detalhe no `CanalField` (~+2 tarefas, sem coluna nova — o texto fica no JSON da
  resposta e no `acquisition_detail` do evento); com a Q7 em B ou D, nada aqui; em C, um endpoint
  público e o formulário (do 6b, que o conta). A **ligação** ao evento de permuta
  (`acquisition_event_id`, o campo "Viu a Manto em" logo abaixo do canal na aba Comercial e a
  chave `canal_evento_id` no mesmo `PATCH …/comercial`) é **do 6b**, com a coluna na migration de
  lá — este item só divide com ele o bloco da `VendaForm`/`VendaPanel` e o `update_event_comercial`
  (a regra "ausente = não mexe" é a mesma). Até a resposta, nada disso entra no desenho daqui.

**Sem contato, ou contato só de arquivo**

- **1b (dinheiro do cancelamento)** e **1c (sinalizar cancelados)** — tocam a aba Comercial e o
  payload do evento em outros blocos. Evento cancelado **mantém** o canal; se entra ou não na
  contagem por canal é do 6b. _(Crítica de completude, 02/10:)_ o 1b deixa o resto da aba
  Comercial **editável** no cancelado (plano do 1b, `:587`) e só trava pagamentos — ~~o canal, que
  mora no `/comercial`, segue editável no cancelado, por quem já edita a venda; nenhuma trava
  nova aqui~~ _(13/10, 1c-Q7 = A com os dados de venda editáveis)_ o canal, que mora no
  `/comercial`, **trava no cancelado** ~~, como o vendedor~~ _(13/10, quarta rodada: **Q9 = A**
  fixa a trava; a **1c-Q11 = C** deixa o vendedor, os acréscimos e os reembolsos editáveis no
  cancelado, pelo Superadmin — 1c-Q8 = A —, então o canal trava sozinho)_ (seção 4.4, "Evento
  cancelado"): o `/comercial` segue livre, no cancelado, só para os dados de venda e só para o
  Superadmin. E nem o 1b nem o 1c tocam `serialize_form_response` (o 1c mexe nas **listas** do
  módulo 3D — Fila e pendências, conforme a Q2 de lá —, não no extrato do pré-contrato): a
  premissa 27 não colide com eles (grep em `docs/backlog/`). _(06/10)_ As respostas do 1b não
  mudam isso: cancelar todos os dias de uma venda de vários dias ou só alguns, sem desagrupar
  (1b-Q1 = C), mexe na venda do principal e no dia cancelado — o canal mora no principal e o dia
  (satélite) não tem canal (premissa 16), então nada aqui muda; BV e comissão proporcionais ao retido (1b-Q2) e
  a multa de cachê (1b-Q4) são dinheiro, que este item não lê; o ensaio cancelado junto do show
  (1c-Q3, trabalho do 1b) não tem canal (ensaio fica fora, seção 3).
  _(06/10, segunda rodada.)_ Uma exceção, que tirou o 1b daqui de "sem contato": cancelar **só o
  1º dia** passa a venda ao dia seguinte (1b-Q5 = B), e o canal tem de ir junto — virou
  dependência de código, em "Precisa subir antes". A multa ao elenco (1b-Q8 a Q11) é dinheiro e
  aviso, sem contato. Do 1c: a Q2 = B fecha o vínculo de formulário a cancelado em todo caminho,
  no próprio `apply_event_link` (seção 4.3, item e — o passo novo daqui fica depois da recusa) e
  tira o cancelado da Fila 3D (premissa 27); a Q4 ("ver cancelados é função de uma parte
  específica do sistema") só toca a lista da ficha da cliente, que é da 1c (premissa 1), e foi
  conferida contra o lembrete da Q7 (premissa 30). Contato de arquivo com a 1c, que o plano de lá
  já registra: o **mesmo bloco** do serializador da ficha (`clientes_read.py:81-89` — a 1c tira o
  cancelado da lista e põe `cancelamentos` ao lado; este item põe `events[].canal_aquisicao` e
  `como_conheceu`) e a mesma lista de `ClientDetailPage.tsx`/`lib/clientes.ts` — conflito de
  texto certo; a 1c sobe antes e este item faz o rebase. ~~O canal continua editável no cancelado,
  pela aba Comercial dele (a 1c-Q5 recusa escalar, link de avaliação e figurino, não a venda).~~
  _(13/10)_ Pela **1c-Q7 = A**, o canal do cancelado só se lê (a tela só consulta, menos valores e
  pagamentos); a trava é a da 1c, com o mesmo motivo, aplicada à chave do canal dentro do
  `/comercial` (seção 4.4). _(13/10, quarta rodada: Q9 = A — o canal não é dado de venda; quem
  mexe na venda do cancelado é só o Superadmin, 1c-Q8 = A.)_ A **1c-Q6 = A** (sem "Mostrar cancelados") não toca este item.
- **2a (solicitar cancelamento)** — `agenda_write.py`, outras funções.
- **2b (EducaManto)** — _(14/10, nona rodada: Q5 = A)_ sem dependência: a calculadora do musical
  não pergunta, e o evento EducaManto recebe o canal como qualquer evento (pelo formulário ou pela
  equipe). Contato só de arquivo, se o 2b mexer no `ValoresBlock`/`EventCreatePage.tsx` do evento
  EducaManto.
- **4b (checklist)**, **4c (acessórios)**, **5a (luminária)** — nenhum arquivo, tabela ou tela em
  comum (o 4b só na fila de migration).

**Da 303 (em produção)**

- Nada é alterado no comportamento da 303. Os arquivos que ela mexeu e este item também mexe
  (`app/models.py`, `app/constants.py`, `app/calendar/routes.py`, `app/calendar/event_ops.py`,
  `app/api/agenda_read.py`, `app/api/agenda_write.py`, `lib/agenda.ts`) estão citados com as
  linhas de hoje.
- Um ponto de atenção: o passo novo de `apply_event_link` roda também dentro do ciclo do sync
  (`retry_auto_link_pending`, `app/calendar/sync.py:182`). É uma atribuição de coluna e um
  `EventLog`, sem chamada ao Google e sem commit próprio — não muda a trava nem a marca "Sumiu do
  Google Agenda". Evento marcado mantém o canal.
- O canal **não** entra no que prende o evento: `PresoAoEvento.vazio` (`sumico_ops.py:95-104`)
  olha venda, comprovante, contrato, escalado e grupo. Evento que só tem canal (sem nada disso) e
  some do Google continua sendo apagado pelo sync, e o canal vai junto — é o comportamento da 303,
  que este item não altera.

## 10. Esteira e tamanho

_(Seção refeita em 14/10, nona rodada — Q1 a Q8 respondidas; a conta rodada a rodada de antes
está nos blocos da seção 11.)_

**Nível 1** — migration (quatro colunas) e três domínios (agenda, formulários, clientes), mais um
núcleo novo em `app/marketing/`. O orçamento saiu (Q2, Q5). Não há endpoint novo nem tela nova: são
chaves novas em endpoints e telas que já existem, um filtro novo na tela Formulários (Q8 = D) e
um parâmetro novo na ficha da cliente (Q6).

**Esteira**: `/speckit-specify` → `/speckit-clarify` (as dez dúvidas daqui — nove respondidas e a
Q10, se ainda aberta — viram Clarifications) → `/speckit-plan` → `/speckit-checklist` →
`/speckit-tasks` (o `verify` antes do núcleo) → `/speckit-analyze` (confere artefatos entre si,
não o código — as linhas citadas se reabrem na base do dia) → `/speckit-implement` →
`/speckit-converge` → portões → docs → merge quando o dono pedir.

**Tamanho M — ~63 tarefas.** Cerca de 16 arquivos de backend (1 migration e 1 módulo novos), 15
do app interno, 2 do formulário público, 1 comando de CLI e 1 verify de **39** cenários (seção
6: 6 de leitura, 9 de escrita, 8 de "deve falhar", 3 de regressão, 6 da crítica de 02/10, 4 da
segunda rodada e 3 desta; os que saíram ficaram marcados no lugar). Nenhuma regra de dinheiro:
comissão, DRE e Planilha não são tocadas. O que pesa é a largura (Novo evento, aba Comercial,
tela Formulários, editor de campos, ficha da cliente e o formulário público), não a
profundidade.

| Fase | Tarefas (estimativa) |
|---|---|
| Preparação: pasta da feature, esqueleto do verify com os "deve falhar" | 6 |
| Fundação: migration (4 colunas), modelo, constante, `canal_ops` | 5 |
| Evento: criar (o canal pelo vínculo), dois `PATCH`, leitura, Novo evento, edição, aba Comercial, a chave só quando difere do gravado, as colunas na passagem da venda da 1b | 12 |
| Formulário: chaves, `canal_da_resposta`, coluna da resposta no envio, `para-evento`, `apply_event_link` com `UPDATE` condicional, `show_when`, comando `formularios-canal` (três relatos, obrigatório, opções da D9) | 15 |
| Cliente: ficha | 3 |
| Portões, telas abertas, docs | 6 |
| **Base** | **~47** |
| Q3 = B: sugestão do canal no Novo evento e na `VendaForm`; "Quem recebe o BV" sugerido no quadro da 3a e no editor de Acréscimos | +4 |
| Q4 = A: trava das opções no `update_field` e no editor | +2 |
| Q6 = B: `festa_anterior`, `?antes_de=`, `venda.cliente_ja_fez_festa`, o aviso nas duas telas | +3 |
| Q7 = B: `venda.falta_canal` com a data de corte, o lembrete | +2 |
| Q8 = D: `?canal=` antes do limite de 200, `select` e canal na linha da tela Formulários, cenário 35 (a coluna da aba é do 6b) | +4 |
| Q10 = B (recomendada): `venda.canal_da_cliente` e "A cliente respondeu" com o botão | +1 |
| **Total** | **~63** |

**O que saiu com esta rodada** (~−13 sobre os ~72 de antes): a fase Orçamento inteira (8 —
opções, salvar, coluna, calculadora, "Recalcular", histórico), o canal no vínculo de orçamento da
273 (1), a quinta coluna (1), a obrigatoriedade e o "Não perguntei" da antiga recomendada C da Q1
(2) e cenários do orçamento (1). **A Q10**: A, +2 (campo travado nas duas telas quando há
resposta, troca no vínculo com o `EventLog` do anterior; ~64); C, +1 (~63). **A 6b-Q4** (permuta
como canal), se trouxer canal novo ou "em qual evento?", soma aqui (seção 9: +2, ou +5 a 8 e uma
coluna). _(Costura da nona rodada: com as perguntas abertas no 6b, o que volta para cá é ~+2 com a
6b-Q6 = B e ~+2 com a 6b-Q7 = A, sem coluna — a ligação e a coluna dela são do 6b; seção 9.)_

**Migration**: uma, só DDL, aditiva (**quatro** colunas `NULL` — três em `calendar_events`, uma
em `form_responses` —, sem default, sem índice, sem backfill — o preenchimento da coluna da
resposta para o que já chegou é do comando, não da migration). Não é destrutiva; basta aplicar no
`manto_local` e conferir `downgrade`/`upgrade`. _(Crítica de completude, 02/10:)_ o `downgrade`
**é** destrutivo depois que houver canal gravado — apaga as quatro colunas e o que elas guardam.
Desfazer o deploy em produção é reverter o código, nunca rodar o `downgrade` (premissa 31).

**O que o dono roda**

- **Agora** (já está na lista dele): criar a pergunta nos dois formulários. Sugestão para o
  comando de adoção ter menos a fazer: usar os rótulos exatos da D9 — "Como você conheceu a
  Manto?", tipo Seleção, **obrigatória** (Q2, 14/10), com as oito opções escritas como na lista;
  e dois campos de texto curto, "Quem indicou?" e "Qual?", logo abaixo. (Se ele não marcar o
  "obrigatório" agora, o comando marca depois do deploy.)
- **Antes do specify** (só leitura, no Shell do Render): a consulta N1, para o plano conhecer as
  chaves e as opções que existem em produção — e, com a chave que ela devolver, o N1b (quantas
  respostas já trazem o canal e já estão ligadas a evento; é o que o segundo relato do comando
  vai preencher). _(acrescentado na crítica de completude, 02/10)_ _(06/10, segunda rodada:)_ o
  `respostas_com_canal` do N1b é também quantas respostas o terceiro relato preenche; e o N12 é a
  base da Q8.
- **Depois do deploy** (Shell do Render, `MANTO_SEM_THREADS=1` na frente):
  `flask formularios-canal` (só relata) e, conferido o relato, `flask formularios-canal --execute`
  — que adota a pergunta (obrigatória, com as opções da D9), preenche o canal das respostas que já
  chegaram (ligadas a evento ou não) e leva ao evento sem canal o da resposta ligada a ele.
  O `--execute` não passa por SSH. [não conferido: é o classificador da sessão do Claude que
  barra o `--execute` por SSH, como nos backfills da 267b e da 239b; não é regra do código nem
  do Render, e o dono no Shell não tem essa trava]

**Deploy**: um push só (backend e frontend sobem separados, ~1 min de 502), **à noite** — a
calculadora dispara requisição a cada tecla e é a primeira a sangrar no 502 de qualquer deploy,
mesmo sem ser tocada aqui. Todo campo novo é opcional no TypeScript e neutro quando ausente, então
a ordem em que os dois serviços terminam de subir não importa. Pode ir no mesmo lote de qualquer
item que não toque estes arquivos (5a, 4b, 4c); _(nona rodada)_ **depois da 3a** (a sugestão da
Q3 lê o quadro do BV dela) e, com a 3b, só rebaseado (mesmos arquivos do Novo evento, sem regra em
comum); e **antes do 6b** (a migration daqui é a base da de lá).

## 11. Conferência

_(a preencher pelos revisores)_

### Conferência de código — 02/10/2026

Refutador de código. Base: `main` em `f6ad283`; espelho `manto_local` (dump de 30/09), só leitura.
Bloco gravado por partes — o que está abaixo já foi conferido abrindo o arquivo na linha.

**Conferido e de pé (parte 1 — orçamento, evento, núcleo de vínculo).** `git log
14cec75..f6ad283` nos caminhos da abertura da seção 2 devolve vazio (rodado); `app/models.py`
(`Talent.how_found_us`, `OrcamentoHistory`, `CalendarEvent` venda/pagamento/`source`, `EventClient`,
`Client.source`/`lead_origin`/`utm_*`, `FormResponse`, `FormFieldDefinition`) — todas as linhas
batem; `quote_ops.py` (`quote` `:501-531`, `snapshot` `:533-563` com 29 chaves fechadas, mensagem
`:473-494`, `save_quote_history` `:568-585`); `orcamento_write.py` (`salvar` `:57-70` não valida
nem captura nada; PDF `:85-86`); `orcamento_read.py` (`_require_vendas` `:43-46`, `opcoes`
`:55-71`, `_entry_summary` `:125-149`, histórico `:152-241`); `OrcamentoCalculadoraPage.tsx`
(`:183-209`, `:211-236`, `:241-295`, `:297-313`, `:318-326`, `:356-376`); `lib/orcamento.ts`
(`:45-53`, `:190-200`, `:286-303`, `:345-365`); `agenda.py:182-194`; `routes.py`
(`_build_event_create_options` `:3113-3121`, `_build_orcamento_prefill` `:3124-3201`,
construtor do evento `:3324-3357`, `_link_form_response` `:3610-3635`, nota `:3619-3620`);
`agenda_write.py` (`:748-817`, `:820-916`, `:919-970`, `:973`, `:1109-1168`, satélite 409
`:1125-1130`, corpo `:1136-1150`, `:1229-1231`); `event_ops.py` (`:541`, `:876`, `:1087-1152`,
`:1173-1206`); `orcamento_evento_ops.py` (`:70-100`, `:350-429`, `:396-402`);
`agenda_read.py` (`:933-1001`, `venda` `:962`, `source` `:963`); `group_ops.py:47-52`;
`formularios_ops.py` (`:36-39`, `:189-198`, `:201-221`, `:447-462`, `:465-503`, `:518-539`,
`:542-558`, `:592-604`, `:622-661`, `:657`, `:664-688`, `:706-719`, `:810-820`, `:870-905`,
`:941-966`, `:991-1021`, `:1015-1020`, `:1024-1044`); os **seis** chamadores de
`apply_event_link` (grep: são exatamente seis); `formularios_write.py:39-49` e `:124`;
`sync.py:182`; `destino_ops.py:282`; `DynamicForm.tsx:107`, `:135-146`; público
`lib/formularios.ts:19-27`; `EventCreatePage.tsx` (`:172-173`, `:200-226`, `:231-246`,
`:403-441`, `:432`); `lib/eventCreate.ts` (`:21-26`, `:51-69`, `:119-183`);
`lib/eventFormSchema.ts` (`:30-56`, `:121`); `ValoresBlock.tsx:214-237`; `lib/agenda.ts:448`;
`ComercialSection.tsx` (`:203`, `:517`, `VendaPanel` `:815-935`); `constants.py:39-56`. O slug
de `_unique_field_key` foi refeito à mão para os três rótulos: `como_voce_conheceu_a_manto`,
`quem_indicou`, `qual`.

_(retomado em 02/10 — a parte 1 acima não foi refeita; faltavam pre_evento_ops, clientes,
marketing, CLI, seção 3 e verify, que entram nas partes abaixo conforme são conferidos)_

**Conferido e de pé (parte 2 — formulário/298, clientes, marketing, financeiro, CLI, verify).**
`pre_evento_ops.py` inteiro nas linhas citadas (`:23-24`, `SINONIMOS` `:25-53`, `_MENSAGENS`
`:56-69` com `sem_correspondente` em `:64`, `_PAGAMENTOS` `:74-79`, `_normalizar` `:92-93`,
`_campos`/`_valor` `:96-112`, `_alerta` `:115-121`, `_pagamento` `:195-207`, `_observacoes`
`:282-299` — sete rótulos contados —, `_cadastro` `:379-392`, `extrair_para_evento` `:395-415`);
`formularios_admin_read.py` (`:40-44`, `_response_detail` `:85-90`, `para-evento` `:167-194` com
gate `_pode_criar_evento`); `formularios_admin_write.py:299-363` (os quatro endpoints do editor);
`FormulariosAdminPage.tsx:808`; `formularios_ops.py` `:676-682`, `:1001-1004`, `:1015-1017`,
`:1018-1020`; `DynamicForm.tsx` `buildFormData` `:24-38` (manda todo campo, visível ou não) e
`:136`; `importer.py:125-134`; `desempenho_ops.py` (`:87-95`, `:243-274`);
`MarketingDesempenhoPage.tsx:305`; `clientes_read.py` (`:24-27`, `:64-106`, `:81-89`;
`_client_summary` não devolve `source` nem origem); `client_ops.py` (`:132-159` — ordem
`start_at DESC NULLS LAST`, sem filtro de cancelado —, `:183-225`); `vendas_ops.py` (`:208`,
`:222-235`, `:231`); `financeiro_read.py` (`:150`, `:172`, `:285`); `lib/financeiro.ts:74`;
`routes.py` (`_create_event_row` `:3308-3379`, `:3356`, `:3702`, `:3705`, `:3728`, `:3137`,
`_parse_create_event_form` `:3796` e dicionário `:3902-3936`, `create_event` `:3941`, `:4035`,
`_handle_update_comercial` `:811-958`, ações `:1562-1563`); `event_ops.py` (`:644`, `:846-873`);
`casting_ops.py:296` (é `app/calendar/casting_ops.py`); `orcamento_evento_ops.py:57`; os leitores
de `form_snapshot` em `app/` são exatamente os cinco citados (grep); `orcamento_read.py:267-288`;
`orcamento_write.py:4-9`; `pdf.py:78`; `OrcamentoResultadoPage.tsx:199`;
`OrcamentoHistoricoPage.tsx:292`; `models.py` (`:628`, `:1498`, `:1537-1551`, `:1540-1547`,
`:2005`); `lib/eventInline.ts` (`:84-96`, `:102`; chamador único: `VendaForm`,
`ComercialSection.tsx:196`); `VendaForm` `:185-417`; `sumico_ops.py:243`; `cli.py:854-923`;
`render.yaml:31`; `verify_298.py:103`; `verify_273.py:80-83`; cabeça das migrations
`a7c3e91f4d28` (nenhum arquivo aponta para ela como `down_revision`).

**Conferido e de pé (parte 3 — RBAC da 4.6 e os números da seção 3).** Tabela 4.6, lida nas
views: `/events/new/options` e `/prefill` checam `_CAN_CREATE` (`agenda.py:177`, `:191`;
`routes.py:64` = COMERCIAL/SUPERADMIN); os dois `PATCH` do evento devolvem 404 **antes** do 403
(`agenda_write.py:980-984`, `:1120-1124`) e só o `/comercial` recusa satélite; o
`PATCH …/orcamento` é 404 → 403 (`_can_manage_sale`) → 409 de satélite; `show_comercial` =
COMERCIAL/FINANCEIRO/SUPERADMIN (`agenda_read.py:172`); o formulário público não tem gêmeo Jinja
(`app/formularios/` só tem os `*_ops.py`; `app/orcamento/routes.py` também não existe mais).
**Seção 3**, todas as consultas rodadas pelo atalho: N1 (0 linhas), N2 (26/3/11 e 16/1/6; as
oito seções com as contagens citadas), N3 (0), N4 (5.492 + 665 + 94 = 6.251; zero origem, zero
utm), N5 (2.484 desde 13/04, 4 autores, todos com snapshot; 461/47, 533/37, 392/42, 464/32;
1.850 e 794 nomes, 4 sem nome; 158 de 1.850 = 8,5%), N6 (220 · 165 · 133 · 170 · 50 · 24 · 21;
só formulário = 5), N7 (128 · 127 · 1), N9 (266 · 220 · 17 · 64), N10 (35 e 1), N11 (22
satélites, 7 principais, 94/82, 39 EducaManto com o último em 16/09, zero `virtual_orders`; os
tipos batem um a um) e o cabeçalho (último evento e última resposta em 30/09; último campo de
formulário em 09/07). `descreva_outros` é `required=false` e `is_system=false` nos dois
formulários (consultado).

**Conferido e de pé (parte 4 — citações de plano, seção 9 e seção 10).** `PLANO_BACKLOG_SETEMBRO.md`:
a linha da onda 6 (`:145`), D8 e D9 literais (`:90-91`), o "Agora" do dono (`:162-164`), "Por que
essa ordem" (`:152-153`) e "Deploy cruzado" (`:189-190`) — copiados sem alteração. Plano do 6b: a
seção "O que este item precisa do 6a" existe (`:368`), com os mesmos oito códigos (`:380-381`),
`String(40)` (`:393`) e as duas colunas daqui (`:382-384`). Plano do 1d: a Q1 tem A/B/C, e a B já
diz que a pergunta de marketing fica de fora. Fila de migration: cabeçalhos do 1b (duas tabelas),
4b (2 tabelas), 4a (3 colunas), 2b (uma migration, três colunas, duas em `calendar_events`), 2a
(só com Q2 = B/C), 3a e 3b (sem migration). 3a mantém `acrescimos: []` (`EventCreatePage.tsx:432`
e 3a `:586`, `:628`). `git diff --stat 14cec75..f6ad283`: a 303 tocou oito dos arquivos deste
plano (lista corrigida abaixo). Contas da seção 10: 17 arquivos de backend, 15/16 de frontend
interno, 2 do público; fases somam 49; recomendadas somam +11 = 60. Existem
`docs/decisoes/PARADA_REMOCAO_JINJA.md`, `specs/177-…/contracts/api-endpoints.md`,
`QuoteValidationError` (`quote_ops.py:37`), `ValoresDoFormulario` (`formulariosAdmin.ts:176`),
`lib/clientes.ts`, `ClientDetailPage.tsx`, `EventEditPage.tsx`, `FormFieldEditor.tsx`
(`is_system` em `:211` e `:241`). Portal: nenhum `portal_*.py` chama `serialize_event_detail`
nem monta bloco `venda` (grep).

**Verifies existentes — nenhum quebra.** Nenhum `verify_*.py` de `specs/` compara conjunto exato
de chaves dos payloads que ganham chave (o único `set(...) ==` é o da faixa da 303,
`verify_303.py:1893`, que este item não toca). `verify_266.py:119-160` e `verify_272.py:124-150`
montam o envio do formulário público **a partir dos campos `required` do banco** (seleção = 1ª
opção): se o dono marcar a pergunta como obrigatória, eles seguem passando — e passam a enviar
"Instagram ou Facebook". O 272 usa sempre data livre (sem auto-vínculo); o 266 passa data
explícita em parte dos cenários para provocar o auto-vínculo, e ali o passo novo gravaria canal
no evento ligado [não conferido: não abri os cenários do 266 para ver se o evento é sempre o
que o próprio verify cria — conferir no plan].

**Fechamento do bloco (02/10/2026).**

- **Afirmações conferidas:** ~270 (parte 1, do revisor anterior: ~100 citações `arquivo:linha`;
  retomada: ~170 — ~90 citações de código, 8 regras de RBAC lidas nas views, os 12 blocos de
  número da seção 3 rodados um a um, ~25 citações de plano, decisão e contas).
- **Refutadas e corrigidas (4):**
  1. N8 — dizia "94 ligadas pelo automático (`auto_date`)" entre as 160 com evento → são **93**,
     mais **1 sem origem registrada**; a 94ª `auto_date` não tem mais evento. A consulta do bloco
     foi trocada pela que separa com/sem evento.
  2. Seção 4.3, `show_when` (a) — dizia que pular o `required` é "o mesmo que `:1018-1020` faz
     para `descreva_outros`" → é o **inverso**: `descreva_outros` é `required=false` na definição
     e o código o cobra quando a condição vale.
  3. Seção 9 — `PresoAoEvento.vazio` em `sumico_ops.py:95-103` → `:95-104`.
  4. Seção 2 (abertura) e seção 9 ("Da 303") — a lista do que a 303 tocou omitia
     `app/constants.py` (+8) e `lib/agenda.ts` (+25), dois arquivos que este item também toca →
     acrescentados.
  Precisão, sem mudar o fato: `cadastro.ts:15` é a lista de opções (`HOW_FOUND_US_OPTIONS`), o
  campo está em `:111`; `casting_ops.py` é o de `app/calendar/`.
- **Não conferidas:**
  - N1 **em produção** (se o dono já criou a pergunta, com que chave e que opções) e a recontagem
    de N6/N7 — produção não se toca nesta rodada; o plano já manda recontar antes do specify.
  - "O `--execute` não passa por SSH" (seção 10) — depende do classificador da sessão; marcado no
    bullet.
  - Portal sem nenhuma chave de canal — provado por leitura (o portal não usa o serializador do
    evento), não rodado; é o cenário 16 do verify.
  - Comportamento de bundle antigo em cache e a janela de 502 — só em deploy real.
  - Correções silenciosas da parte 1: o revisor anterior foi cortado antes de listar o que
    corrigiu; só dá para reconhecer o que ele **acrescentou**, pelas marcas no texto (abaixo).
- **O que faltava e foi acrescentado:**
  - _Parte 1 (pelas marcas "conferidos em 02/10" / "faltava na lista")_: seção 2 —
    `_gravar_venda_da_edicao` não grava em satélite e o tipo do corpo do `/comercial` mora em
    `lib/eventInline.ts`; seção 4.3 — (a) `EventLog` sem usuário sai como "Sistema" e (b) a ordem
    `_create_event_row` → `_link_form_response` na criação; as duas consequências do `show_when`
    (`required` condicional e `buildFormData`); a trava da Q4 compara a lista em vez de recusar a
    chave; a ordem de `get_client_detail`; seção 5 — `lib/eventInline.ts`; seção 6 — cenários
    13a, 13b, 13c.
  - _Retomada_: seção 4.3 — (c) a **edição em bloco** tem a mesma ordem venda → vínculo
    (`event_ops.py:943` → `:950`) e precisa do mesmo parâmetro da criação; (d) o passo novo de
    `apply_event_link` **não tem guarda de satélite** e o automático pode ligar resposta a
    satélite; o backref `form_responses` não tem `order_by` (`models.py:2036`). Satélite —
    `orcamento_history_id` está em `SATELLITE_FIELDS_CLEARED`: o evento que entra num grupo fica
    com canal e sem orçamento, e `desagrupar` não restaura nada (o 6b filtra o principal). Seção
    2 — o rótulo "Como conheceu a Manto" já existe na ficha do **talento** no app interno. Seção
    5 — o 400 de canal inválido nasce em `_validate_event_core`, compartilhado com o `/basico` e
    com a criação Jinja, e em `erros_do_valor_na_aba_comercial` no `/comercial`;
    `preencherCamposDoFormulario` está em `EventCreatePage.tsx:69`. Seção 6 — a limpeza do
    cenário 13 (campos `is_system` com chave canônica não saem por `delete_field`).
- **Impacto na seção 7:** nenhuma correção muda a base de uma dúvida. Os números que as perguntas
  citam (Q1: ~460/mês e ~9%; Q2: 127 de 128; Q3: 35; Q5: 39 e 2; Q6: 17 e 64; Q7: 94 e 82)
  reproduzem exatamente; o N8 corrigido não é usado em nenhuma. Para o revisor de negócio: os
  itens (c) e (d) acima são técnicos (premissa), mas o (d) encosta na premissa 16 — "o canal do
  grupo é o do principal" hoje não diz o que acontece com a resposta de formulário que o
  automático liga a um satélite (o texto propõe pular; levar o canal ao principal seria regra
  nova).

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio: o plano contra D1–D36, a lista do que o dono já contrariou e as respostas de
30/09; cada dúvida da seção 7 contra o código, o espelho e as decisões; as seções 4 e 8 atrás de
regra de negócio escrita como se já estivesse decidida. Gravado por partes. Nenhuma "Resposta do
dono" estava preenchida (nem aqui, nem no `DUVIDAS.md`); nenhuma foi tocada.

**Numeração mantida de propósito.** Continuam sete dúvidas, Q1–Q7, com os mesmos números e os
mesmos assuntos: o 6b cita "a Q1 do 6a, opção C" e o `ENCAVALAMENTO.md` cita "6a-Q5 = B", e a ordem
que estava (obrigatoriedade → qual fonte vale → BV → lista fixa → EducaManto → cliente que volta →
estoque do deploy) já vai da que mais muda o desenho para a que menos muda. O que mudou foi o
**texto** de todas e as **opções** de três (Q1, Q2 e Q7) — o `DUVIDAS.md` é cópia e precisa ser
regerado.

_(bloco gravado por partes e **concluído** em 02/10 — partes 1 a 4 e fecho abaixo)_

**Parte 1 — decisões (D1–D36) e cada dúvida.** O plano respeita a D8 (só a peça 1; Kommo sem
origem — premissa 22), a D9 (oito rótulos literais na 4.1, na ordem aprovada, anúncio e orgânico
juntos), a D5 (dias adicionais = satélite, canal no 1º dia — premissa 16), a D18 (evento marcado
"sumiu" mantém o canal) e a D19 (EducaManto pelo 2b). Nada aqui toca dinheiro, cancelamento,
comissão ou sync, então as respostas de 30/09 e a lista do que o dono contrariou não se aplicam.
Nenhuma pergunta reabria decisão; nenhuma foi removida. As sete são de negócio (regra de uso, o
que a equipe é obrigada a fazer, o que acontece com o que já está no banco, o que o dono pode
mexer no próprio editor), e nem o código nem o espelho respondem nenhuma delas. O que mudou:

- **Linguagem, em todas**: saíram "o 6b", "snapshot", "a 2b", "tamanho M" e as remissões "(N5)",
  "(N7)", "(N9)", "(N10)" do corpo das perguntas; "o relatório do 6b" virou "o relatório por
  canal (a aba nova da tela Desempenho)", explicado uma vez na abertura da seção.
- **Q1** — (a) o "Por que importa" passou a dizer que a coluna "orçamentos por canal" do
  relatório (D8, peça 3) depende do que for preenchido no orçamento: com A, B ou C essa coluna é
  parcial, e isso é o preço da recomendada; (b) a recomendação dizia "nenhuma venda lançada pelo
  sistema escapa da pergunta" — **não é verdade**: 21 dos 220 eventos criados desde 01/06 vieram
  do Google (13 com venda) e não passam pelo Novo evento (consulta abaixo); o texto agora diz
  "todo evento criado pelo sistema", e o que fazer com os do Google foi para a Q7; (c) a opção C
  ganhou a frase "se a cliente responder depois no formulário, a resposta entra no lugar do 'Não
  perguntei'" — sem ela, a regra "nunca sobrescreve" congelaria o "Não perguntei" mesmo com a
  resposta da cliente em mãos; (d) a opção D não dizia o que a vendedora faz quando não sabe —
  ganhou o mesmo "Não perguntei" da C; (e) o "Em qualquer opção" passou a dizer que permuta e
  cortesia não exigem canal (18 dos 199 eventos criados no ERP desde 01/06; o 6b não as conta
  como venda) nem os outros dias de uma venda de vários dias (D5). O precedente citado é real: o
  Novo evento já exige "Vendedor responsável" (`lib/eventFormSchema.ts:69-72`).
- **Q2** — ganhou a **opção D** e a frase final. A premissa 6 ("nunca sobrescreve": formulário
  que chega depois não troca o canal que alguém escolheu) era regra de negócio escrita como
  decidida; agora A, B e C dizem isso por extenso e a D é a alternativa ("a resposta da cliente
  manda sempre").
- **Q3** — o "Por que importa" separa esta pergunta (o que a tela faz ao lançar) da pergunta do BV
  no 6b (em que linha do relatório o BV pesa), que é vizinha e não é a mesma; a opção B diz que a
  segunda metade depende do 3a; a opção C diz o que acontece com a resposta diferente da cliente.
- **Q4** — a opção A diz o que acontece com a pergunta que o dono **já criou** (opções acertadas
  para a lista; respostas dadas continuam valendo); a C diz que este item esperaria pela outra
  feature; e uma frase "Em qualquer opção" tira de dentro da A duas coisas que o desenho faz
  sempre: a pergunta deixa de poder ser apagada (vira campo do sistema, como os 11 do `comum` e
  os 6 do `corporativo` — nome, data, WhatsApp…) e os detalhes viram condicionais.
- **Q5** — as opções A e C dizem o efeito no relatório (com A, conta o evento EducaManto e não o
  orçamento do musical; com C, nem um nem outro — o 6b já registrou a mesma leitura).
- **Q6** — a opção C dizia "cliente com evento anterior"; o número citado inclui formulário
  anterior (64) — agora diz "evento ou formulário anterior" e que passa na frente da Q2.
- **Q7** — reescrita: além do estoque do deploy (94 eventos, 82 com venda), cobre os eventos que
  **continuam** nascendo sem canal pelo Google (~1 em 10). O lembrete virou duas opções (B: só nos
  criados depois da subida; C: em todo futuro com venda), a lista da Home passou a ser a D, e a
  recomendação foi de A para **B** — o motivo da A (não perguntar a 82 clientes semanas depois)
  continua valendo para o estoque, e a B o respeita.

```sql
-- base das frases novas da Q1 e da Q7 (espelho de 30/09, só leitura)
WITH ev AS (SELECT e.* FROM calendar_events e
            WHERE e.created_at >= '2026-06-01' AND e.title NOT LIKE '🟧 ENSAIO%'
              AND e.group_leader_id IS NULL AND e.cancelled_at IS NULL)
SELECT count(*) AS criados,                                              -- 220
       count(*) FILTER (WHERE source='google_calendar') AS do_google,    -- 21
       count(*) FILTER (WHERE source='google_calendar' AND sale_value>0) -- 13
         AS do_google_com_venda,
       count(*) FILTER (WHERE source<>'google_calendar') AS do_erp,      -- 199
       count(*) FILTER (WHERE source<>'google_calendar' AND is_cortesia_permuta)
         AS permuta_no_erp                                               -- 18
FROM ev;
```

**Parte 2 — regra de negócio que estava escrita como decidida (seções 4 e 8).**

Viraram pergunta (dentro de uma dúvida que já existia, para não gastar número):

- **Premissa 6, "nunca sobrescreve"** (e o passo de `apply_event_link` da 4.3) → **Q2, opção D**.
  A premissa e a 4.3 agora dizem que seguem a recomendada enquanto o dono não responder.
- **"Evento que vem do Google nasce sem canal"** (frase solta no fim da Q1, sem dizer que ninguém
  cobraria depois) → **Q7** (opções B e C).
- **"Não perguntei" × vínculo tardio**: pela regra da premissa 6, o formulário que chegasse depois
  nunca substituiria o "Não perguntei" → dito na **opção C da Q1** e corrigido na 4.1, na 4.3
  (`apply_event_link`, `set_event_orcamento`) e no cenário 20a do verify: `nao_perguntado` conta
  como sem canal.

Viraram premissa (técnicas, ou regra pequena dita ao dono dentro de uma pergunta):

- **Formulário que o automático liga a um satélite** — o ponto que a conferência de código deixou
  para este revisor (item d). Consultado: **zero** respostas ligadas a satélite no espelho
  (`form_responses` × `calendar_events.group_leader_id IS NOT NULL`). Fica como premissa 16
  (o passo pula o satélite; levar ao principal seria regra nova para caso que não existe).
- **Premissa 23** (nova): o detalhe ("Quem indicou?", "Qual?") nunca é obrigatório para a equipe —
  só existia como cenário 12 do verify.
- **Premissa 24** (nova): a pergunta de canal e os dois detalhes viram campo do sistema (não dá
  para apagar) com qualquer resposta da Q4 — a 4.3 fazia isso sempre, mas a seção 7 só o dizia
  dentro da opção A. Agora está no "Em qualquer opção" da Q4.
- **Premissa 25** (nova): onde a exigência da Q1 não vale (cortesia/permuta, satélite, evento do
  Google, edição) — a 4.3 só falava do bundle antigo. Está no "Em qualquer opção" da Q1 e na 4.3,
  com as saídas que o `eventSchema` já tem (`lib/eventFormSchema.ts:22`, `:69`).

Ficaram como premissa, conferidas: 1 (canal no evento; a ficha da cliente só exibe), 5 e 14 (o
canal não vai ao PDF nem à mensagem do orçamento; aparece na mensagem que a própria cliente manda
ao fim do formulário), 11 (detalhe em texto livre, sem cadastro de parceiros — a D8 fala em custo
do **canal** parceiro, não por parceiro), 15 (RBAC do bloco `venda`, sem permissão nova), 17 (sem
inferência do passado — agora dizendo que, para evento novo, BV e cliente que volta são a Q3 e a
Q6), 20 (Loja Virtual fora — o 6b a exclui da contagem de eventos).

**Parte 3 — conflitos corrigidos.** Nenhum com D1–D36. Três internos ou entre planos:

1. **4.7 × Q4** — a 4.7 dizia "a lista é uma decisão do dono (D9), fixa", como fato; se a lista
   fica fixa no código é exatamente a Q4. Reescrito para apontar a pergunta.
2. **Premissa 1 e seção 9 × plano do 6b** — diziam que "o canal da cliente para o custo por
   cliente é regra do 6b"; o 6b já decidiu que **não existe** canal da cliente (premissa 11 de lá:
   o custo por cliente usa o canal de cada evento). Corrigido nos dois lugares; a ficha da cliente
   ficou explicitamente como exibição.
3. **Premissa 19 e 4.4 × plano do 6b** — deixavam o filtro por canal do Histórico de orçamentos
   "para o 6b"; o 6b o deixou de fora (premissa 16 de lá). Hoje o filtro não está em plano nenhum
   — registrado nos dois lugares, sem prometer.

Também acertado: a 4.1 passou a dizer "Q1 = C ou D" (a D agora usa o "Não perguntei"); o comando
`formularios-canal` diz o que faz com as opções que o dono digitou conforme a Q4 (A regrava, B só
relata); a 4.4 ganhou o lembrete da Q7; a seção 10 ganhou Q1 = D, Q2 = D e a Q7 redividida (total
com as recomendadas: 60 → 62); o verify ganhou a permuta no cenário 20 e o cenário 20a.

**Parte 4 — perguntas que faltavam.** Procurado por história (canal na calculadora; Novo evento
pré-preenchido; aba Comercial; formulário público com detalhe condicional; vínculo que chega
depois; ficha da cliente; Histórico; editor do dono; comando de adoção) e por tipo de decisão:

- _Quem pode / quem vê_: nada novo — edita quem já edita a venda, lê quem já lê o bloco `venda`,
  portal e elenco nunca recebem. Quem vê o **relatório** é pergunta do 6b.
- _Dinheiro_: nenhum. Comissão, DRE e Planilha não leem o canal.
- _O que a cliente vê_: a pergunta e os dois detalhes condicionais no formulário; obrigatória ou
  não é a caixinha do editor (abertura da seção 7). Nada no PDF nem na mensagem do orçamento.
- _O que já existe no banco_: Q7 (eventos) e Q4-A (a pergunta que o dono já criou). Orçamentos e
  respostas antigas não têm a informação (N3) e ninguém propõe inventar.
- _Relatórios_: este item não muda nenhum; o que cada resposta faz no relatório por canal está
  dito nas próprias perguntas (Q1, Q3, Q5, Q6, Q7).

A única lacuna de verdade era a dos eventos que **continuam** nascendo sem canal pelo Google
depois do deploy (≈ 10%), fundida na Q7.

**Fecho.** Removidas: 0. Acrescentadas como número novo: 0 (uma lacuna fundida na Q7; uma opção
nova na Q2). Viradas pergunta: 3. Viradas premissa: 4. Conflitos com D1–D36: 0; internos ou entre
planos corrigidos: 3. **Dúvidas na seção 7: 7 (Q1–Q7).** Recomendadas: C, A, B, A, A, B, **B**
(a da Q7 mudou). Para quem regerar o `DUVIDAS.md` e reler o `ENCAVALAMENTO.md`: os números e os
assuntos não mudaram ("6a-Q5 = B" e "Q1 do 6a, opção C" continuam certos); mudaram os textos, a
Q1-D (agora com "Não perguntei"), a Q2 (opção D) e a Q7 (quatro opções; a lista da Home era C e
virou D).

### Crítica de completude — 02/10/2026

Crítico de completude: o plano contra a lista de verificação da rodada (classes de cenário, papéis,
gêmeos Jinja, escrita externa, deploy cruzado, exclusão, migration, docs, mobile, tamanho). Base
`main` em `f6ad283`; espelho de 30/09, só leitura. Cada acréscimo foi gravado no lugar certo e
registrado aqui assim que feito; o que já estava coberto não foi reescrito. Nenhuma "Resposta do
dono" estava preenchida; nenhuma pergunta da seção 7 foi tocada.

_(bloco gravado por partes — itens abaixo conforme entram no plano)_

**Parte 1 — o núcleo de vínculo (seção 4.3, itens e a h).**

1. _Precisão_: o automático não liga a satélite (`_real_event_candidates` filtra o principal); quem
   liga são os caminhos manuais (`link_event`, `/form-response`), que não recusam. Cancelado e
   "sumido" entram no automático.
2. _Erro_: exceção no passo novo desfazia o vínculo da cliente no envio público e, no sync, ou
   perdia em silêncio os vínculos de todas as pendentes do ciclo (erro de banco) ou deixava o
   commit do `AuditLog` gravar um vínculo pela metade (erro de Python) — commit único no laço +
   `except: pass` + `AuditLog` na mesma sessão (`sync.py:180-207`, lido). Regra: o passo não
   levanta.
3. _Concorrência_: "nunca sobrescreve" por `UPDATE` condicional (ou `FOR UPDATE`), não por leitura
   em Python — a thread do sync e a aba Comercial gravam o mesmo evento.
4. _Vínculo errado_: desvincular não desfaz o canal (mesmo precedente da cliente); o `EventLog`
   guarda o id da resposta.

**Parte 2 — comando de adoção e dado que já existe (seções 3 e 4.3).**

5. _Dados existentes_: as respostas com canal que forem ligadas a evento **antes** do deploy nunca
   passariam pelo passo novo — o comando ganhou um segundo relato/gravação para elas (premissa 26)
   e a seção 3 ganhou o **N1b** (consulta testada no espelho) para recontar em produção.
6. _Vazio/erro do comando_: pergunta criada em dobro no mesmo formulário (relata, não escolhe);
   uma transação por execução (conferido: os dois `formularios-*` de `cli.py:854-923` comitam
   uma vez no fim).
7. _Q4 = B_: `show_when.equals` vem da opção do campo que casa com o código, não da constante.

**Parte 3 — evento e aba Comercial (seções 4.3 "Evento" e 4.4).**

8. _Concorrência na mesma tela_: a `VendaForm` guarda o bloco da abertura e manda tudo no Salvar;
   o `PreContratoPanel`, ao lado, grava o canal da cliente na hora — salvar os valores depois
   apagaria esse canal. Regra: a chave só vai no corpo quando a pessoa mexeu no campo (vale também
   para a `EventEditPage`).
9. _Semântica da gravação_: `null` limpa as três colunas; mudar só o detalhe não troca o
   `informed_by`; mesmo valor não grava nem registra. A sincronização de comissão que o
   `/comercial` já faz em toda gravação passa a rodar também na edição só de canal (comportamento
   de hoje, conferido em `comissoes_ops.py:804`).
10. _Cancelado e "sumido" no lembrete da Q7_: cancelado entra (o 6b soma o retido no canal);
    "Sumiu do Google Agenda" não mostra.

**Parte 4 — papéis (seção 4.6).**

11. _Artista 3D_: a Fila de Impressão (`/api/3d/fila`) leva o pré-contrato inteiro preenchido —
    a resposta "Como você conheceu" e "Quem indicou?" chega a ele. A frase "portal e elenco nunca
    recebem" vale para o canal **gravado**, não para a resposta; corrigido na 4.6, premissa 27.
12. _Deve falhar que faltava_: sem sessão (401), MARKETING / ENSAIO / REVENDEDOR_EDUCAMANTO /
    ARTISTA_3D (403 nos gates do orçamento, clientes e Novo evento; detalhe do evento sem `venda`
    — conferido: `GET /api/events/<id>` não tem gate de papel, `agenda.py:137-145`), FINANCEIRO
    nos quatro endpoints que a tabela dava como 403 sem cenário; "Ver como" descrito.

**Parte 5 — premissas e verify (seções 8 e 6).**

13. _Premissas 26 a 31_: canal das respostas já ligadas, pelo comando; Artista 3D vê a resposta;
    "nunca sobrescreve" garantido no banco; `informed_by` é do código; lembrete da Q7 com
    cancelado e sem "sumido"; desfazer o deploy é reverter código, nunca o `downgrade` (que apaga
    o canal gravado) — a seção 10 dizia "não destrutiva" sem dizer isso.
14. _Verify, cenários 26 a 31_: erro no automático, formulário aberto com dado velho, os papéis
    que faltavam, Artista 3D, o comando sobre o que já estava ligado e a pergunta em dobro,
    concorrência por prova de valor diferente. O cenário 16 ganhou nota: buscar "canal" /
    "acquisition" no payload passaria em branco sobre a resposta da cliente, cuja chave é a do
    editor (o portal não lê `FormResponse` — grep: nenhum `portal_*` a cita).
15. _Limpeza do verify_: o envio público cria notificação interna para usuários reais do espelho
    e, se o telefone bater com uma ficha, **completa CPF e endereço de uma cliente de verdade**
    (`attempt_auto_link_client` → `fill_client_from_response`, `formularios_ops.py:933-938`) —
    telefone livre conferido antes do envio. Nenhum dos dois é escrita externa (as travas de
    e-mail e Google seguem as de sempre), mas sujam o espelho.

**Parte 6 — docs (seção 4.8).**

16. _Textos que passam a mentir_: `docs/01:1344-1345` e `docs/04` §6 (`:504`) sobre o que o
    núcleo de vínculo leva; `docs/02` editor de campos (`:1503-1507`, "excluir" e opções
    editáveis); `docs/01` §4.3 conferida para os 13 endpoints alterados; `docs/05` ganha a dívida
    do `except: pass` do sync, que este item torna mais cara.

**Parte 7 — dependências, arquivos, migration e tamanho (seções 5, 9 e 10).**

17. _1b_: o 1b deixa a aba Comercial editável no cancelado (`1b:587`) — o canal segue editável
    ali; nenhum plano toca `serialize_form_response`.
18. _Migration_: o `downgrade` apaga o canal gravado — desfazer o deploy é reverter código
    (seção 10 e premissa 31).
19. _O que o dono roda_: o N1b entra no "antes do specify".
20. _Arquivos_: `app/cli.py` com o segundo relato; `ComercialSection.tsx`/`EventEditPage` com a
    chave só quando mexeu; `sync.py` listado como **não** tocar.
21. _Tamanho_: +6 tarefas (base ~55; com as recomendadas ~68, ainda M); o verify tinha 29
    cenários, não ~27, e passa a 35.

**Passado pela lista sem lacuna nova** (conferido, nada a acrescentar): gêmeos Jinja (criação e
`_handle_update_comercial` já tratados na 4.3; nenhum Jinja do financeiro lê venda para canal);
escrita externa (nenhuma nova — o passo do vínculo não chama Google nem e-mail, e o envio público
não manda e-mail desde a 272, só notificação interna, `formularios_write.py:72-86`); exclusão
(coluna; o `EventLog` novo sai com o evento, `routes.py:279`); evento de grupo e dias adicionais
(premissa 16); evento do Google (Q1 e Q7); evento no passado (o `/comercial` não trava por data,
`event_ops.py:1087-1152`, e a exigência da Q1 vale na criação mesmo com data passada — "todo
evento criado pelo sistema"); pagamento programado/recorrente (não se aplica: nada aqui toca
`EventPayment` nem gasto); mobile (só o formulário público, já na seção 6); Princípio XII (a lista
tem 8 opções, 9 com "Não perguntei": `<select>` nativo é permitido abaixo de 11 — se um dia virar
cadastro, Q4 = C, e passar de 10, vira `Combobox`).

**Fechamento do bloco (02/10/2026).** Lacunas preenchidas: 21 (acima). Nenhuma virou pergunta nova:
as que encostavam em regra de negócio ficaram como premissa porque mantêm o comportamento de hoje
(Artista 3D, premissa 27; desvincular não desfaz, mesmo precedente da cliente) ou aplicam uma
regra que o próprio plano já tem (o vínculo tardio sobre o que já estava ligado, premissa 26; o
lembrete da Q7 seguindo o que o 6b conta, premissa 30). Se o dono discordar de alguma, é dizer —
nenhuma muda número de dúvida. **Seção 7 intacta: 7 dúvidas, Q1–Q7**, nenhuma resposta tocada.
Correção de fato no texto de outro revisor: uma (4.3, item d — o automático não liga a
satélite), feita por acréscimo (item e), sem apagar o original.

### Respostas do dono aplicadas — 06/10/2026

Base `main` em `f6ad283`; espelho `manto_local` (dump de 30/09), só leitura. Fontes: as linhas
"Resposta do dono"/"Leitura" dos planos 1d e 3a e o bloco "Respostas de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md`. **Nenhuma dúvida deste plano foi respondida** (Q1–Q7 seguem em
branco; nenhuma linha de resposta foi tocada). Três respostas de outros itens tocam este:

1. **1d-Q1 = A (provável; o 1d pede confirmação).** Não muda o desenho. A resposta de canal já
   aparecia "normal nas respostas do formulário" (detalhe da resposta, mensagem de WhatsApp,
   extrato do Artista 3D — premissas 14 e 27) e vai ao evento como **canal** pelo caminho deste
   item (`extrair_para_evento` + vínculo tardio, 4.3), que é a pergunta nova "pedida caso a caso"
   da opção A de lá — aqui pedida pela D8. Resposta à pergunta da rodada: **sim**, o canal chega
   ao evento pelo caminho próprio do 6a, e a 1d-Q1 = A não o bloqueia. Com a A, a lista de
   exclusão (B de lá) e a lista do aviso (C de lá) não são necessárias; as duas ficam escritas
   como condicionais até a confirmação do 1d. Aplicado em: seção 1 (citação), 4.7, premissa 14,
   seção 9 (bullet do 1d).
2. **3a-Q1 = B (o BV acompanha o valor final na mesma proporção).** Não muda nada que este item
   grave ou leia: o 6a não lê valor de BV. Muda o número que o 6b soma como custo do canal
   parceiro — registrado na seção 9 (bullet do 6b, "o contrato de entrada não muda") e num "não
   fazer" novo na 4.7.
3. **Definição do BV (3a-Q1) + regra nova do PIX obrigatório de quem recebe o BV.** Resposta à
   pergunta da rodada: **sim, quem recebe o BV é quem indicou a Manto** — pelas palavras do dono,
   "BV é um extra que a pessoa que indicou a Manto cobra de um terceiro… nós repassamos o BV para
   o intermediador". Isso muda a **base da Q3**: o canal ("Indicação…" + "Quem indicou?") e o BV
   (quem recebe + PIX) passam a contar a mesma história em dois lugares. **Q3 reescrita** (mesmo
   número e mesmo título): "Por que importa" com a definição e a regra do PIX; recomendação
   mantida em **B**, com motivo novo (a definição diz "a pessoa que indicou", e a lista tem duas
   indicações — "de amigo ou familiar" e "do buffet, espaço ou cerimonialista"; o motivo antigo, "a
   cliente que chegou pelo Instagram e fechou num buffet que cobra BV", não cabia bem na
   definição); a B passou a dizer que a sugestão é só do **nome** de quem recebe, nunca do PIX;
   **opção D nova** ("exige uma das duas indicações"), que é a leitura literal da definição sem
   trocar "amigo ou familiar" por "buffet"; "Em qualquer opção" novo (o PIX nunca vem do
   formulário nem do canal; "Quem indicou?" segue opcional para a equipe). Aplicado também em:
   N10 (seção 3), 4.7, premissas 11, 17 e 23, seção 9 (3a e 6b), seção 10 (custo da Q3 = C ou D,
   +5; recomendada inalterada, totais iguais) e verify (cenário 20b novo; 36 cenários).

**Conferido nesta rodada (aberto/rodado agora):** `app/models.py:1863-1864` (`bv_recipient`
`String(200)`, `bv_pix` `String(140)`, comentário "preenchidos na tela comercial do evento";
`git show HEAD` igual ao disco); `AcrescimosEditor.tsx:24-27` (a ajuda da calculadora já diz que o
PIX é informado no evento); consulta nova no N10 — **1** linha de BV no banco inteiro, com
recebedor e **sem PIX**; plano 1d, Q1 (tabela A/B/C, `:619-643`); plano 3a, seção 1 (a regra do PIX
e a definição, citadas sem alteração) e premissa 10 (quem recebe e PIX na aba Comercial — a 3a
pode mudar isso com a regra nova; este plano não afirma onde, seção 9).

**Outras respostas de 06/10, varridas e sem efeito aqui:** 3a-Q2 (alerta quando o valor foi
digitado — mesma tela, seção 9), 3a-Q3 e 3a-Q5 (comissão do passado e régua do % — dinheiro do
3a), 1b-Q1 = C (cancelar só alguns dias sem desagrupar — o canal mora no principal, o dia não tem
canal), 1b-Q2, 1b-Q3 e 1b-Q4 (BV/comissão proporcionais ao retido, pago a menos, multa de cachê —
dinheiro), 1c-Q3 (ensaio cancelado junto — ensaio não tem canal), 3b-Q6. Registro curto na seção 9
(bullet do 1b). Texto que descrevesse opção não escolhida: procurado em cabeçalho, seções 1 a 10
(desenho, premissas, verify, dependências, tamanho) — o único era a seção 9 tratando a 1d-Q1 como
aberta entre A/B/C sem dizer qual saiu; corrigido, mantendo B e C como condicionais porque o
próprio 1d pede confirmação.

**Perguntas novas:** nenhuma — as três respostas ou não mudam regra deste item (1d-Q1, 3a-Q1) ou
mudam a base de uma pergunta que já existe (Q3), que foi reescrita. **Seção 7: 7 dúvidas,
Q1–Q7**, recomendadas C, A, B, A, A, B, B (iguais). Para quem regerar o `DUVIDAS.md`: muda o texto
da Q3 (por que importa, recomendação, opções B e C, opção D nova, "em qualquer opção"); a
referência "6a-Q3 × 6b-Q3" do `ENCAVALAMENTO.md` continua certa. **Tamanho:** M, sem mudança (base
~55, ~68 com as recomendadas; Q3 = C ou D, +5).

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`; espelho `manto_local` (dump de 30/09), só leitura. Fontes: as linhas
"Resposta do dono"/"Leitura" dos planos 1d, 3a, 1b, 1c e 3b e o bloco "Segunda rodada de
06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`. **Nenhuma dúvida deste plano foi respondida**
(Q1–Q7 seguem em branco; nenhuma linha de resposta foi tocada). O que mudou, uma linha por mudança:

1. **1d-Q2 = A, com o pedido de filtrar "por onde as pessoas vieram" a partir das respostas,
   mesmo as que não viram evento.** Resposta à pergunta da rodada: o 6a **não** gravava o canal da
   resposta de forma filtrável — só o texto da opção, dentro do JSON em `Text`, sob a chave que o
   editor tira do rótulo, lido resposta a resposta para ir ao evento. Garantir o dado é premissa
   (**32**): coluna de busca `form_responses.acquisition_channel` (o código), gravada no envio por
   `_save_response` sem poder levantar, e preenchida pelo comando para o que já chegou; não segue
   o canal do evento. Aplicado em: cabeçalho e resumo, seção 1 (bloco da segunda rodada), seção 2
   (como a resposta fica guardada), N12 (novo) e nota no N1b, 4 (ideia central), 4.2 (quinta
   coluna; "nada em `form_responses`" saiu), 4.3 (gravação no envio; terceiro relato do comando),
   4.6 (envio público e, com a Q8, a lista), 4.7 (não filtrar pelo JSON), 4.8 (docs), 5, 6
   (cenários 32, 33 e 35), 8 (premissas 1, 14, 31 e 32), 9 (1d e 6b), 10.
2. **Se alguma tela usa o campo já agora é escopo → Q8 nova** (filtro na tela Formulários,
   coluna "Formulários" na aba "Por canal" do 6b, as duas, ou só o dado), recomendada **C** (a
   coluna na aba: o funil inteiro por canal, contando quem não fechou, por ~3 tarefas no 6b; o
   filtro da lista fica para "o futuro" que o dono disse). O 6b ganhou o desenho condicional da C.
3. **1d-Q2 confirmou A** → a lista de exclusão das chaves de canal (para a B do 1d) e a ressalva
   "se a confirmação virar B" saíram (4.7, seção 9); a citação da 1d-Q1 na seção 1 ganhou "confirmada".
4. **3a-Q4 = A** (sem lista nem script do BV do passado; D15 sem efeito) → premissa 17 reescrita
   (saiu "se a lista do passado continuar"); seção 9 (o alerta da 3a-Q2 só vale para evento criado
   ou ligado depois do deploy da 3a). A Q3 não muda de base: ela trata da hora de lançar.
5. **1b-Q5 = B** (a venda passa ao próximo dia quando só o 1º é cancelado) → o canal vai junto:
   as três colunas entram na função da 1b que passa a venda (4.3 "Evento", premissa 16, seção 5 —
   `group_ops.py`, seção 9 — a 1b vira dependência de código, cenário 34).
6. **1c-Q2 = B** (formulário não se liga a cancelado) → 4.3 item (e) e 4.8 (a linha do `docs/04`
   vira "nem a cancelado", escrita pela 1c); premissa 27 (o cancelado sai da Fila 3D).
7. **1c-Q4** (o cancelado só aparece na página de Cancelamentos) → 4.3 "Cliente" e premissa 1 (o
   "Como conheceu" pode vir de cancelado e só mostra o rótulo; a lista da ficha é da 1c); premissa
   30 conferida (o lembrete da Q7 fica na aba Comercial do próprio evento, não em lista).

**Conferido nesta rodada (aberto agora, `git show HEAD`):** `FormResponse` — `data` é `db.Text`
(`models.py:1991`), docstring das colunas extraídas (`:1979-1981`), `created_at` UTC (`:2012`);
`_save_response` (`formularios_ops.py:830-843`) é o **único** construtor de `FormResponse` em
`app/` (fora dele, só `verify_267.py` e `verify_298.py`), chamado só por
`formularios_write.py:112`, e nada regrava `data` depois (`git grep`); `list_responses`
(`:289-309`) e `corte_de_chegada` (`:94-102`); a lista `GET /api/formularios/respostas` (`formularios_admin_read.py:93-112`) só filtra por destino;
`_response_summary` (`:53-82`); `useFormResponses` (`lib/formulariosAdmin.ts:71-81`); motivos de
encerramento (`app/constants.py:380-397`). Pelo atalho de leitura: o N12 (204 respostas desde
01/06, 44 sem evento, 1 encerrada como "Repetido"). Nos planos: 1b, seção 4 "Venda de vários dias"
(a função de `group_ops` e o que ela leva) e Q5; 1c, seção 4 item 8 (o cancelado sai do
automático e da tela Formulários) e Q2/Q4; 3a-Q4; nenhum outro plano acrescenta coluna em
`form_responses` (grep em `docs/backlog/`). Outras respostas da rodada, sem efeito aqui: 1b-Q7
(comissão do passado), 1b-Q8 a Q11 (multa e avisos — dinheiro e e-mail), 1c-Q1 (card da
vendedora), 1c-Q5 (recusas no cancelado — não tocam a venda), 3b-Q1 (desconto sobre o total — este
item não lê BV) e 3b-Q4 (proposta de vários dias).

**Perguntas:** uma nova, a **Q8** (no fim da seção 7, marcada "nasceu da resposta de 06/10,
segunda rodada"); nenhuma reescrita — a 3a-Q4 só fecha a premissa 17, e as outras não mudam a
base de Q1–Q7. **Seção 7: 8 dúvidas, Q1–Q8**, recomendadas C, A, B, A, A, B, B, **C**. Para quem
regerar o `DUVIDAS.md` (`docs/backlog/ferramentas/gerar_duvidas.py`): entra a Q8; o
`ENCAVALAMENTO.md` ganha a relação "6a-Q8 × aba do 6b" e a fila de migration passa a dizer "6a
(cinco colunas)". **Tamanho:** M, +4 na base (~59; ~72 com as recomendadas, no limite de cima do
M); Q8 = B ou D, +4 aqui; C, +3 no 6b. **Verify:** 39 cenários (40 com a Q8 em B ou D).

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor de fidelidade. Base `main` em `f6ad283` (`git show HEAD`); espelho de 30/09, só leitura.
Relidas as palavras do dono da segunda rodada que tocam este plano (1d-Q2 no plano do 1d, `:750`;
3a-Q4; 1b-Q5; 1c-Q2; 1c-Q4) e o plano inteiro, seção a seção (não por grep de linha). Nenhuma
dúvida daqui tem resposta; nenhuma linha "Resposta do dono" foi tocada; Q1–Q7 com os mesmos
números e textos.

**O pedido do dono na 1d-Q2 — "espero que seja possível mesmo com a resposta não indo para o
evento" — está atendido como ele disse.** A coluna `form_responses.acquisition_channel` é gravada
no envio por `_save_response`, que é o **único** construtor de `FormResponse` em `app/` (conferido:
`formularios_ops.py:833`; fora de `app/`, só `verify_267.py:387`, `:412` e `verify_298.py:185`;
nenhum `INSERT` cru em `app/` nem em `scripts/`), chamado antes de qualquer vínculo
(`formularios_write.py:112`, e o vínculo vem depois, `:116-133`) — logo, toda resposta ganha o
código, ligada a evento ou não; o que chegou antes do deploy ganha pelo terceiro relato do comando
(ligada ou não); a coluna não segue o canal do evento. Com qualquer resposta da Q8 o dado existe;
a Q8 só decide se alguma tela o usa já. Conferidos também: `data` em `db.Text`
(`models.py:1991`), `created_at` UTC (`:2012`), `list_responses` (`:289-309`), a lista e o gate
`_require_vendas` = COMERCIAL/FINANCEIRO/SUPERADMIN (`formularios_admin_read.py:34-37`,
`:93-112`), `_response_summary` (`:53-82`), os motivos de encerramento
(`constants.py:380-397`) e o N12 rodado de novo (56/51/50/47 = 204; 16/4/10/14 = 44 sem evento;
1 encerrada "Repetido", sem evento; 43 sem evento e abertas). O desenho da coluna "Formulários"
no 6b (só com a Q8 em C ou D) bate com a opção C daqui.

**Infidelidades corrigidas (3).**

1. **1c-Q2 amaciada na 4.3, item (e)** — dizia que a 1c fechava o cancelado só no automático e na
   tela Formulários e que o passo novo deixava de gravar canal em cancelado "por esses caminhos".
   O dono disse "formulário não se liga a cancelado" (a Leitura do 1c: "nem sozinho, nem à mão"),
   e o plano da 1c põe a recusa no próprio `apply_event_link` (seção 4, item 8): cobre também o
   painel "Pré-contrato" da aba Comercial e a edição em bloco. Reescrito; o passo novo fica depois
   da recusa. Acertados no mesmo sentido a 4.8 (linha do `docs/04`) e a seção 9 (bullet do 1c).
2. **1c-Q4 como condicional na 4.3, "Cliente"** — "se a 1c tirar o cancelado da lista da ficha da
   cliente": a 1c já tira (`get_client_detail` só com os vivos, `cancelamentos` à parte). Virou
   fato, e o texto passou a dizer que o "Como conheceu" é consulta à parte da lista (senão, tirado
   da lista, nunca viria de um cancelado, como a premissa 1 afirma).
3. **1c-Q4 sem efeito na lista da Q7 = D** — a premissa 30 tratava só do lembrete (B ou C). A
   opção D é uma lista na Home; pela regra geral do dono, o cancelado fica fora dela. Acrescentado
   na premissa 30 (sem decidir a Q7).

**Restos de texto velho corrigidos (4).**

1. Seção 10, "Tamanho M": "1 verify de ~27 cenários" (de 01/10, contradito pelos parágrafos de
   baixo) → **39** (40 com a Q8 em B ou D) — recontado na seção 6: 6 + 7 + 3 + 7 + 2 + 5 + 6 + 3.
2. Seção 10, tabela de fases: o total "~49" ficou sem dizer que é a estimativa de 01/10 — ganhou
   "com os acréscimos abaixo, a base é ~59".
3. Premissa 30: "se abre pela página de Cancelamentos" → também pelo card, por link direto e pelo
   sino (tabela da 1c, seção 4).
4. Seção 9 ("Sem contato"): faltava o contato de arquivo com a 1c que o plano de lá já registra —
   mesmo bloco de `clientes_read.py:81-89` (aberto: a lista `events` da ficha) e mesma lista de
   `ClientDetailPage.tsx`/`lib/clientes.ts`; conflito de texto, a 1c sobe antes, este item faz o
   rebase.

**Pergunta ajustada (1).** **Q8** — é de negócio (escopo de tela, quem vê não muda), não reabre a
1d-Q2 e tem recomendação, opções A–D e resposta em branco; fica. Mas a recomendação usava o "no
futuro" do dono só contra a B, e ele pôs no futuro os filtros **e** a análise de marketing: o
recomendado (C) ganhou a frase de que a A é a leitura ao pé da letra, que nada se perde com ela, e
que a C só é a certa se "no futuro" quer dizer "quando a análise por canal for feita". A recomendada
continua C (escolha do agente que a abriu; o dono decide). Nenhuma outra pergunta mudou de base.

**Cabeçalho, seções 9 e 10 e resumo:** batem com o desenho (Nível 1; M; migration de cinco colunas
`NULL`, só DDL; 18 arquivos de backend contados na seção 5, 15 de frontend interno + 2 do
público; Q8 aberta). **Plano fiel: sim**, com as correções acima.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código e banco não precisaram ser abertos; lido o plano
da 1c (Backend item 10, a tabela "Fica livre / Trava", reescrita em 13/10). Nenhuma dúvida daqui
foi respondida; as oito "Resposta do dono" seguem em branco e não foram tocadas. Marcas no corpo:
"(13/10)"; texto superado riscado._

**1c-Q7 = A, com os dados de venda editáveis** — **muda uma coisa**. O plano dizia que o canal,
por morar no `/comercial`, "segue editável no cancelado, por quem já edita a venda" (seção 9,
duas passagens). Pela resposta ("dados de venda ainda devam poder ser editados, porque podemos
alterar valores e inserir pagamentos de multas, mas de resto melhor não dar para mexer"), o canal
não é valor nem pagamento. A 1c deixa o `/comercial` livre no cancelado só como porta de venda,
e a 1b já trava o **vendedor** dentro dele; o canal segue a mesma regra — e a dos clientes do
evento, que a 1c trava por "não são valor nem pagamento". Desenho fixado: **no cancelado o canal
se lê e não se edita** (canal diferente do gravado no corpo → 409 `cancelado` com o motivo da 1c;
igual ou ausente → passa, para o bundle que manda o bloco inteiro não quebrar); na `VendaForm` do
cancelado o par "Como conheceu" é só leitura. Aplicado: seção 4.4 (bullet novo "Evento
cancelado"), seção 9 (1b e 1c), premissa 30 (o lembrete da Q7 deixa de aparecer em cancelado —
pediria um campo travado), cenário 18 (o cancelado, com a 1c e a 1b na base), cabeçalho. O canal
que o evento tinha quando foi cancelado fica, e o 6b o conta com o retido. Não abri pergunta: é a
leitura direta das palavras do dono; se ele entender o canal como "dado de venda" (está na mesma
`VendaForm`), é desfazer a recusa da chave no cancelado — uma linha no `plan.md`.

**1c-Q6 = A** (sem "Mostrar cancelados" na agenda): nada aqui — o canal não aparece na agenda.

**2a-Q6 = C** (motivo e autor do pedido só para Comercial, Financeiro e Superadmin) e **2a-Q4 = C**
(selo "Cancelamento pedido" na agenda; "Evento em confirmação" no portal): nada aqui — o evento
com pedido pendente continua vivo, com o canal editável como qualquer evento vivo (a trava da 1c é
só por `cancelled_at`, premissa 31 de lá), e nenhuma tela deste item mostra selo nem motivo do
pedido.

**Conferidas e sem efeito aqui**: 1b-Q12 e Q13 (comissão), 3b-Q2, Q3, Q7 e Q8 (calculadora: o canal
mora no snapshot do orçamento, que a 3b muda em outras chaves), 2a-Q1 a Q3 e Q5.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M (a recusa da chave no
cancelado e o cenário cabem nas tarefas do `/comercial` e do verify).
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das abertas intacta (Q1–Q8) e a nova no fim (Q9)._

- **Decisão tomada sem o dono — virou pergunta.** O bloco anterior fixou que o canal trava no
  cancelado por não ser "valor nem pagamento" e disse "não abri pergunta: é a leitura direta das
  palavras do dono". Não é: o dono deixou editáveis os "dados de venda" e o canal mora no mesmo
  formulário de venda (`VendaForm`, no `/comercial`); a resposta não diz de que lado ele cai, e a
  comparação com o vendedor e os clientes do evento é escolha do plano 1c, não palavra do dono.
  A 1c-Q8 (quem mexe na venda do cancelado) não cobre isto — pergunta quem, não o quê. Abri a
  **Q9** (nasceu da resposta de 13/10), recomendada A (só leitura — "de resto melhor não dar para
  mexer"), opção B (o canal como dado de venda, para quem a 1c-Q8 deixar). O desenho segue a A até
  a resposta, marcado como tal: cabeçalho, abertura da seção 7 (nove dúvidas), 4.4 ("Evento
  cancelado"), cenário 18 (o inverso com a B), premissa 30 (o lembrete volta com a B), seção 9
  (1b e 1c) e a esteira da seção 10.
- **1c-Q6 = A**, **2a-Q4 = C**, **2a-Q6 = C** e as outras de 13/10 — conferidas, sem efeito aqui.

**Resumo**: 1 decisão de negócio tomada em silêncio, virada pergunta (Q9); nenhum resto de opção
não escolhida. Tamanho igual. Fiel: sim, depois da correção.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; as nove dúvidas seguem abertas, sem mudança de opção nem de
recomendação. Mudanças marcadas "costura de 13/10".

- **Q9 × 1c-Q11 — irmãs, agora citadas nos dois lados.** A Q9 (o canal no cancelado) e a 1c-Q11
  (vendedor, acréscimos com o PIX do BV e reembolsos) perguntam a mesma coisa — o que conta como
  "dado de venda" no cancelado — para campos diferentes; **quem** mexe é a 1c-Q8, que as duas
  citam. A seção 9 (1b e 1c) dizia que o canal trava "como o vendedor", como se o vendedor já
  estivesse decidido: está travado só no desenho da 1b, até a 1c-Q11. O "Por que importa" da Q9
  ganhou a irmã; a 1c-Q11 e a seção 9 da 1c passaram a citar a Q9 daqui. As recomendações batem
  (Q9 A: canal só leitura; 1c-Q11 B: vendedor travado, PIX do BV e reembolsos editáveis) — sem
  contradição de negócio.
- **1c-Q8** — citada igual nos dois planos (6a-Q9 B; seção 9).
- **1e e o hotfix da taxa e do vendedor** — não tocam o canal; o vendedor do vivo volta à regra do
  Jinja no hotfix, o que não muda a "aba Comercial" daqui (o canal é chave à parte no
  `/comercial`).

**Fora deste arquivo**: nada além do `DUVIDAS.md` (regerar: a Q9 ganhou uma frase).

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo, com Edit; código e banco não abertos (nada aqui cita linha nova); lido o plano
1c (Q8 a Q11, com as respostas). Linhas "Resposta do dono"/"Leitura" intactas; numeração igual
(Q1–Q9); marcas no corpo: "(13/10, quarta rodada)"._

- **Q9 = A** ("Não.") — **fixada**. O desenho já seguia a A; saíram as condicionais "com a Q9 = A,
  a recomendada; com a B…" do bullet "Evento cancelado" (4.4), do cenário 18, da premissa 30 e
  das duas passagens da seção 9. A Q9 ganhou a linha "Consequência no plano"; a abertura da seção
  7 diz que ela está respondida.
- **1c-Q11 = C** (vendedor, acréscimos e reembolsos editáveis no cancelado) — **muda uma frase de
  base**. A 6a dizia que o canal trava "como o vendedor", porque a 1b travava o vendedor dentro do
  `/comercial`. Agora o vendedor se edita no cancelado; o canal trava **sozinho**. Reescritos: o
  bullet da 4.4 (o `/comercial` do cancelado leva valor, taxa, datas, parcelas, nota, vendedor,
  acréscimos e reembolsos, nunca o canal; o bundle que manda o bloco inteiro com vendedor novo e
  canal igual passa) e a seção 9 (1b e 1c, "como o vendedor" riscado). O cenário 18 ganhou o
  caso "mesmo canal + vendedor novo → 200, canal igual". Trocar o vendedor não mexe no canal; o 6b
  segue contando o retido no canal que o evento tinha.
- **1c-Q8 = A** (só o Superadmin mexe na venda do cancelado) — citada onde a 6a dizia "para quem a
  1b deixar"/"a 1c-Q8, aberta" (4.4, seção 9, premissa 15: no cancelado, nem o Superadmin edita o
  canal). O cenário 18 já era como Superadmin.
- **Conferidas, sem efeito aqui**: 1c-Q9 (motivo restrito — nenhuma tela daqui o mostra), 1c-Q10
  (escala e WhatsApp — o canal não toca escala), 1b-Q15 (DRE do mês novo — este item não lê DRE;
  a passagem da venda ao novo 1º dia já leva o canal, premissa 16), 1e-Q1/Q2 (comissão), 3a-Q7 e
  3b-Q5/Q9 (BV e veículo — o canal mora no snapshot em outra chave).

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M. **Fora deste arquivo**:
`DUVIDAS.md` a regerar (a Q9 passou a respondida).

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
numeração igual (Q1–Q9). Lidas a 1c-Q8 e a 1c-Q11 no plano 1c (tabela "Fica livre" e contratos).
Marcas "(conferência da quarta rodada)"._

- **Q9 = A ("Não.") — fiel e fixada.** No cancelado o canal só se lê, para qualquer papel,
  inclusive o Superadmin (premissa 15); canal diferente do gravado no `/comercial` → 409 com o
  motivo da 1c; o lembrete da Q7 não aparece no cancelado (premissa 30) — as três partes da opção
  A. Nenhuma condicional "se a Q9…" sobrou (4.4, cenário 18, premissa 30, seção 9).
- **1c-Q11 = C (vendedor editável no cancelado) × canal não — fiel.** O vendedor passa no
  `/comercial` só para o Superadmin (1c-Q8 = A); o canal, no mesmo corpo, trava sozinho; o
  cenário 18 prova os dois lados (mesmo canal + vendedor novo → 200; canal novo → 409). Trocar o
  vendedor não mexe no canal (o 6b conta o retido no canal que o evento tinha).
- **Resto corrigido (fato, não decisão)**: o bullet "Evento cancelado" (4.4) punha os acréscimos e
  os reembolsos entre o que "passa pelo `/comercial`"; no plano 1c eles têm portas próprias
  (`PUT …/acrescimos` e as dos reembolsos). Ajustado para não virar requisito errado na spec.
- **Fiel**: 1c-Q9, 1c-Q10, 1b-Q15 (o canal vai com a venda ao novo 1º dia, premissa 16), 1e,
  3a-Q7, 3b — sem efeito aqui.

**Resumo**: 0 infidelidades, 0 decisões viradas pergunta, 1 resto corrigido, nenhuma pergunta
nova; Q1–Q8 seguem abertas, iguais. Fiel: sim.

### Respostas do dono aplicadas — 14/10/2026 (nona rodada)

_Só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas (Q1–Q8 respondidas
nesta rodada; cada uma ganhou "Consequência no plano"); marcas no corpo: "(14/10, nona rodada)".
Código conferido em `git show main:` (= `f6ad283`; o checkout está na branch da 304, que não toca
estes arquivos); espelho de 30/09 só leitura. Lido o 6b (o que ele espera daqui) e a 3a (onde fica
o "Quem recebe o BV"), sem editar._

**A mudança grande — Q1 = A com regra nova, Q2 "nenhuma", Q5 = A: o canal sai do orçamento.** A
fonte do canal é a resposta da cliente; a pergunta é obrigatória para ela no formulário; o evento
recebe o canal quando o formulário é vinculado; a equipe só informa quando não há resposta, e
nunca é obrigada. Saiu tudo o que existia por causa do orçamento:

- **Banco**: `orcamento_history.acquisition_channel` — migration de **5 para 4 colunas** (4.2,
  seção 5, premissa 31, seção 10); `acquisition_informed_by` perde o valor `orcamento`.
- **Backend**: `/orcamento/opcoes`, o `salvar` (`save_quote_history` e o 400 em
  `orcamento_write.py`), `_entry_summary`, `_build_orcamento_prefill`, `resumo_do_orcamento` e
  `set_event_orcamento` deixam de ser tocados (4.3 "Orçamento — não muda"; 4.6 perdeu cinco
  linhas); quatro arquivos de backend saíram (`quote_ops.py`, `orcamento_read.py`,
  `orcamento_write.py`, `orcamento_evento_ops.py`).
- **Frontend**: calculadora, Histórico de orçamentos, `lib/orcamento.ts`, o canal no prefill do
  orçamento, a linha "No orçamento: …" e o chip do orçamento (4.4, seção 5).
- **Regra de criação invertida (Q1)**: o desenho antigo chamava o vínculo sem o passo do canal
  na criação e na edição em bloco, para o "vazio" da tela valer contra o formulário; agora o
  pré-contrato vinculado **traz** o canal ao evento sem canal (4.3 itens b e c; cenário 13b
  invertido; premissa 36). Achado ao conferir: o seletor "Pré-contrato" do bloco Cliente
  (`ClienteBlock.tsx:52`, ligado em `EventCreatePage.tsx:683`) só guarda o id e não preenche a
  tela — a tela passa a avisar "vem da resposta da cliente ao salvar", e a sugestão do BV não
  aparece nesse caso (gravaria `manual` por cima da cliente).
- **Obrigatoriedade**: saiu a exigência condicional no Novo evento (4.3), o "Não perguntei"
  (4.1, premissa 6), a premissa 25 e os cenários 20/20a (20 invertido: cria sem canal). Entrou a
  obrigatoriedade **para a cliente**: o comando de adoção marca `required=True` no campo de canal
  (4.3, premissa 33, cenários 13, 23 e 32); `_validate_dynamic` já cobra todo `required`, e o
  asterisco já sai do schema (`DynamicField.tsx:35`, `:123`, conferido).
- **Verify**: cenários 2, 7, 11, 14, 17, 21, 22 e 28 trocados, invertidos ou podados; 36 a 38
  novos (Q6, Q7, Q10). Continua com **39** (numeração mantida, os que saíram marcados).

**As outras**: **Q3 = B** — a sugestão passou para o evento: Novo evento (gatilho = a chave da 3a
que diz que o BV vai nascer; "Quem recebe o BV" do quadro da 3a sugerido do "Quem indicou?") e
aba Comercial (`VendaForm` com BV nos acréscimos; "Quem recebe" da linha de BV nova no
`AcrescimosPanel`, `ColecoesComerciaisPanel.tsx:38`/`:115`/`:138`, conferido); nada se grava
sozinho (cenário 20b). **Q4 = A** — trava e editor sem condicional; o cuidado da B (ler o
`show_when` da opção do campo) saiu. **Q6 = B** — `festa_anterior` em `client_ops.py` (ao lado de
`list_client_form_history`, `:162-176`, conferido), `venda.cliente_ja_fez_festa` e
`GET /api/clientes/<id>?antes_de=`; regra na premissa 34 (cancelado e formulário encerrado como
repetido/errado/teste não contam; margem de 30 dias do N9). **Q7 = B** — `venda.falta_canal` com
data de corte (premissa 30). **Q8 = D** — filtro e canal na linha da tela Formulários construídos
aqui; a coluna "Formulários" é do 6b.

**Número novo na seção 3** (N6, recontado no espelho): 87 dos 220 eventos criados desde junho
(40%) não têm formulário, 61 com venda — é onde a equipe escolhe o canal, a sugestão do BV e o
lembrete alcançam.

**Pergunta nova (1): Q10** — "Quando a resposta da cliente no formulário e o canal que a equipe
escolheu no evento são diferentes, qual fica?" (nasceu da Q1: "virá do formulário" fecha o caso
comum, não o formulário que chega depois de a equipe escolher, nem se a comercial pode trocar a
resposta da cliente). Recomendada **B** (a cliente preenche, a equipe corrige; o formulário que
chega depois só preenche evento sem canal e mostra "A cliente respondeu: …") — o mesmo "sugere,
não força"/"avisa, não troca" que o dono escolheu na Q3 e na Q6. Era a premissa 6 (antes ligada à
Q2); o desenho segue a B até a resposta, marcado (4.3, 4.4, cenários 10, 13b, 31, 38; premissas
6, 7, 26, 28). **Reescritas**: nenhuma aberta (a Q9 já estava respondida).

**Decisão que pareceu premissa e foi conferida**: (a) os detalhes "Quem indicou?"/"Qual?" ficam
**não** obrigatórios — a Q2 fala da pergunta de canal (premissa 23); (b) o "obrigatório" continua
uma caixinha do editor (é o que a Q4 = A diz) — se o dono desmarcar, o envio sem canal volta a
passar; (c) o aviso da Q6 aparece também com o canal vazio e usa a contratante — exibição, não
regra de dinheiro nem de quem vê.

**6b-Q4 (permuta como canal)** — encosta aqui (lista fixa e formulário); as perguntas que ela
abriu são do plano do 6b e **não** se repetem aqui; a seção 9 diz o que voltaria para cá (canal
novo, ~+2; "em qual evento?", ~+5 a 8 e uma coluna).

**Auto-revisão** (cabeçalho, resumo, seções 1–10, procurando canal no orçamento, "Não
perguntei", obrigatório para salvar, sugestão no orçamento, troca sozinha pelo formulário e
decisão de negócio tomada como premissa): os restos que sobraram estão só em perguntas já
respondidas (texto das opções, que não se edita) ou em notas "saiu"; corrigidos no caminho: o
`UPDATE` condicional com `nao_perguntado` e "vale também para `set_event_orcamento`" (4.3 g), a
frase "nunca sobrescreve" sem a Q10 (4.3, premissas 7 e 28), o "Q2 = D" das premissas 6, 7 e 26,
a lista "Eventos sem canal" da Q7 = D (premissa 30), a sugestão do BV por cima de um pré-contrato
escolhido (4.4).

**Tamanho**: M, **~63 tarefas** (base ~47 + Q3 4 + Q4 2 + Q6 3 + Q7 2 + Q8 4 + Q10-B 1; eram
~72); ~16 arquivos de backend, ~15 do app interno, 2 do público; **migration de 4 colunas**;
verify de 39 cenários. **Dependências**: a 3a continua antes (só pela Q3); a 3b e o "snapshot da
onda 3" deixam de ser dependência (3b vira "convém antes", por arquivo); a 2b sai (Q5 = A); 1b
(código) e 6b (depois) iguais.

**Fora deste arquivo** (para quem costurar): **6b** — tirar a coluna "Orçamentos" e o que a cita
(tabela da seção 4, avisos, cenário 6, premissa 12, "Em qualquer opção" da Q1, o contrato de
entrada item 3), ler `acquisition_informed_by` só como `formulario`/`manual`, a coluna
"Formulários" deixa de ser condicional (Q8 = D); **ENCAVALAMENTO** — linha do 6a (4 colunas, ~63,
1 aberta — a Q10), restrição 5 ("3a e 3b antes do 6a" → só a 3a, pela Q3), restrição 6 (sem
`orcamento_history.acquisition_channel`), restrição 11 (o 6a sai da fila do orçamento), §4.1 (o 6a
não toca `save_quote_history`), §4.2 (o 6a sai do `_build_orcamento_prefill` e do
`resumo_do_orcamento`/`set_event_orcamento`), a linha "6a-Q5 = B → 2b antes do 6a" (respondida
A), a 6a-Q8 (respondida D); **3a** — a linha "o item 6a traz 'Quem indicou?'" continua certa, e o
quadro do BV ganha a sugestão do "Quem recebe" (encosto de tela, sem regra); **3b** — o 6a sai das
chaves do snapshot (`canal_aquisicao`) e da calculadora; **1d** — nada; `DUVIDAS.md` a regerar.

### Conferência das respostas de 14/10/2026 (nona rodada)

_Revisor, só com Edit; linhas "Resposta do dono"/"Leitura" intactas (diff contra o backup de antes
da rodada). Lidos o cabeçalho, as seções 1, 4, 6, 7, 8, 9 e 10 inteiras._

- **Fiel**: Q1 (fonte = formulário; nada obrigatório para a equipe em tela ou servidor — 4.3
  "Evento", 4.7, cenário 20 invertido); Q2 (a calculadora e o snapshot não aparecem em desenho,
  contrato, arquivos ou tarefas; os restos estão só no texto das opções já respondidas e em
  marcas "saiu"); Q3 = B (sugestão só de tela, no evento — nada no orçamento; cenário 20b prova
  que nada se grava sozinho); Q4 = A; Q5 = A; Q6 = B (só aviso); Q7 = B (o lembrete com data de
  corte; os de antes ficam como estão); Q8 = D (filtro e canal na linha aqui, coluna da aba no 6b).
  Nenhum "Não perguntei" fora de opção respondida ou nota de "saiu".
- **O comando marca `required=True`** — é o que a Q2 pediu ("pergunta/resposta obrigatória no
  formulário"), só no campo de canal e só nos dois formulários de pré-contrato (`comum` e
  `corporativo`, os únicos que existem — `FORM_TIPO_ROTULOS`, `app/constants.py:411`); os dois
  detalhes nascem não obrigatórios (premissa 23) e nenhum outro campo ou formulário é tocado. A
  caixinha "obrigatório" continua do dono (Q4 = A). De pé.
- **Q10 — aberta de verdade, em parte fechada pelas palavras da Q1.** "Ao criar o evento e
  vincular um formulário, deve vir essa info do formulário" fecha o comum às três opções: na
  criação, com formulário, o campo vem da resposta; e o evento **sem** canal recebe a resposta por
  qualquer vínculo (está no "Em qualquer opção"). Não fecha (1) se a comercial pode trocar a
  resposta antes de salvar nem (2) se o formulário ligado depois troca o que a equipe escolheu
  ("ao criar" não fala do vínculo tardio). A pergunta já citava as palavras; a recomendação
  ganhou a leitura ao pé da letra ("virá do formulário" puxa para a A), para não esconder que a B
  é a menos literal das três. Opções A–C honestas; o desenho segue a B marcado como recomendado.
- **Corrigido**: cenário 11 dizia "o relatório não ganha chave de canal" (não há relatório no
  `PATCH …/orcamento`) → "nenhum `EventLog` de canal nasce".
- **Conferido sem mudar**: a premissa 26 (o comando leva ao evento sem canal a resposta **da
  própria cliente** já ligada antes do deploy) não colide com a Q7 = B ("os que já estão na agenda
  ficam como estão"): a Q7 é o lembrete à equipe; o comando aplica a regra da Q1 ao que já estava
  ligado, e os sem resposta ficam vazios.
- **Decisão virada pergunta**: nenhuma nova (a Q10 já era a dúvida certa). **Abertas**: 1 (Q10).

### Costura da nona rodada — 14/10/2026

- **6b**: a coluna "Orçamentos" saiu de lá em todo lugar (tabela do núcleo, avisos, cenário 6,
  premissa 12, contrato de entrada item 3 riscado); "Formulários" é o topo do funil; o filtro da
  tela Formulários é daqui e a coluna da aba é de lá, dito igual nos dois;
  `orcamento_history.acquisition_channel` e `informed_by = 'orcamento'` fora dos dois.
- **Seção 9**: a fila de migration diz que a do 6b pode ganhar `calendar_events.acquisition_event_id`
  (FK para o próprio evento, `ON DELETE SET NULL`) e vem depois desta; o bullet da 6b-Q4 passou a
  citar a 6b-Q6/Q7/Q8 e o que volta para cá **só com a resposta** (canal novo ~+2 com a Q6 = B;
  "Em qual festa?" ~+2 com a Q7 = A, sem coluna — a ligação e a coluna são do 6b; o "uma coluna na
  migration" daqui saiu). **4.4**: o "Viu a Manto em" do 6b fica logo abaixo do canal, no mesmo
  `PATCH …/comercial`. **Seção 10**: nota da conta da 6b-Q4.
- **3a** (`:2149`): o 6a deixou de mexer no snapshot e no prefill do orçamento; o "Quem indicou?"
  sugerido no "Quem recebe o BV" é o **da cliente** (formulário), não "do orçamento".
- **3b** (`:2478`): o 6a não depende mais da 3b; nenhuma chave `canal_aquisicao` no snapshot;
  contato só de arquivo no Novo evento.
- **ENCAVALAMENTO**: bloco "14/10/2026 — depois da nona rodada".
- **Tamanho e abertas**: ~63 tarefas, 1 aberta (Q10); migration de 4 colunas. Sem mudança.
