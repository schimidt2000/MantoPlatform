# Marketing: gasto por canal e tela Desempenho — plano e dúvidas

> **Onda** 6 · **Nível** 1 (constituição VI: migration, endpoint novo, aba nova numa tela, dois
> domínios — Gastos Extras e Marketing — lendo o Financeiro) · **Tamanho** ~~M (o PLANO dizia
> M–G: 9 arquivos de backend, 6 do app interno, 5 docs, 1 migration de uma coluna; não é G porque
> a DRE e o gêmeo Jinja não são tocados)~~ — até 13/10; o de hoje está no fim deste cabeçalho
> (nona rodada) · **Migration** ~~sim (uma coluna em `special_expenses`)~~ — idem ·
> **Decisões que governam** D8 (2) e (3), D9 (a lista de canais), D2 (base do BV), D20 (gasto
> "Pago" sem prova é só dívida); e as respostas de 06/10 de outros planos que mudam a conta do BV:
> 3a-Q1 (o BV acompanha o valor final na mesma proporção) e 1b-Q2 (cancelado o evento, o BV cai; se
> sobra multa, sai proporcional ao retido) · **Estado** planejado; Q1–Q5 respondidas em 14/10,
> Q6–Q8 abertas; respostas de 06/10 aplicadas (seção 11) · **Segunda rodada de 06/10** ainda nenhuma daqui
> respondida; 3a-Q4 (BV do passado fica fora do sistema — premissa 32), 1b-Q5 (venda que passa
> de dia), 1c-Q4 (a aba não lista eventos; os números do período continuam), 3b-Q1 e a 6a-Q8 nova
> (formulários por canal — premissa 33) ajustam o texto · **13/10** nenhuma daqui respondida;
> 1b-Q13 parcial (a comissão segue a data de venda; o mês da receita na DRE virou a 1b-Q15,
> aberta), 3b-Q7 (o BV sobre o total com os acréscimos — fica maior quando há outro acréscimo),
> 3b-Q2 = C e 1c-Q6 = A ajustam o texto; nada a construir · **13/10, quarta rodada** nenhuma
> daqui respondida; a **1b-Q15 = A** (DRE do mês do novo 1º dia) fecha as citações — com a Q1 em
> B, a venda que passa de dia conta no mês do novo 1º dia; nada a construir · **14/10, nona
> rodada** Q1–Q5 respondidas (mês da venda; canal do gasto opcional; BV sempre no canal
> parceiro; **permuta e cortesia entram como canal**; só o Superadmin vê R$) e, do 6a, o canal
> vindo só do formulário (sem "orçamentos por canal") e a coluna "Formulários" (6a-Q8 = D); a Q4
> abriu **Q6–Q8**, abertas · **Tamanho agora** G com a ligação à permuta (Q6–Q8 no recomendado:
> ~84 tarefas, 13 arquivos de backend, 8 do app interno, 5 docs; ~68 e M com a Q7 em D; a
> ligação pode subir depois, como P3 — seção 10) ·
> **Migration agora** sim, aditiva: `special_expenses.acquisition_channel` e, com a Q7 fora da
> D, `calendar_events.acquisition_event_id` · **Base** `main` em `f6ad283`
> (01/10/2026) · **Escrito em** 01/10/2026 · **Conferido** ver seção 11

O dono ganha a conta que hoje não existe em tela nenhuma: por canal da D9, quanto se gastou,
quantos formulários chegaram, quantos eventos fecharam (no mês da venda), quanto faturaram e
quanto custou cada cliente, com o BV pesando sempre no canal parceiro — o BV gravado no evento,
que depois da 3a já acompanha o valor final (3a-Q1), e, no evento cancelado, o proporcional ao
retido (1b-Q2); os BVs de antes da 3a foram pagos por fora e não entram (3a-Q4), e a aba diz
isso nos meses antigos. O cachê das permutas e cortesias entra como custo de canal (Q4), e o
dono quer ver se cada permuta valeu a pena. Para quem usa: o Gasto Extra de Marketing ganha um
canal **opcional**, e a tela Desempenho (hoje, sem rodada do auditor, só um aviso) ganha a aba
"Por canal" — com R$ só para o Superadmin; o papel Marketing vê as contagens. Depende do 6a.
Maiores dúvidas abertas: em que linha pesa o cachê da permuta (Q6) e como a cliente aponta a
festa em que viu a Manto (Q7). **Achado para o dono** (não consertado aqui): a DRE de hoje perde o
cachê dos outros dias de uma permuta de vários dias — o dia extra perde a marca de permuta ao
entrar no grupo e não entra em linha nenhuma (seção 2; zero casos no espelho). Fica como dívida no
`docs/05`; consertar a DRE é pedido à parte.

## 1. O pedido

Nas palavras do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, tabela "Decisões do dono", D8):

> | D8 | Marketing | Três peças: (1) canal "Como você conheceu a Manto?" no orçamento, levado ao
> evento, e a mesma pergunta no formulário de pré-contrato; (2) canal no Gasto Extra de marketing;
> (3) a tela Desempenho mostra gasto, orçamentos, eventos, faturamento e custo por cliente por
> canal, com o **BV como custo do canal parceiro**. O Kommo segue em uso, sem origem. |

Este item é a peça **(2)** e a peça **(3)**. A peça (1) é o item 6a.

A lista de canais que as duas peças usam (D9, aprovada):

> | D9 | Lista de canais | Aprovada: Instagram ou Facebook · Google (pesquisa ou anúncio) · Vi um
> show da Manto em outra festa · Indicação de amigo ou familiar · Indicação do buffet, espaço ou
> cerimonialista (+ "Quem indicou?") · Já fui cliente da Manto · Site da Manto · Outro (+ "Qual?").
> Anúncio e orgânico juntos de propósito. |

Linha da tabela de ondas:

> | 6 | Marketing: gasto por canal e Desempenho | 1 | M–G | provável sim | D8 (2) e (3). Relatório
> de dinheiro com a DRE em duas implementações vivas. |

Ordem (seção "Por que essa ordem"):

> A onda 4 é a operação do evento; a 5 e a 6 não bloqueiam ninguém — e o marketing depende do
> snapshot do orçamento da onda 3.

O que é do dono, sem código (seção "O que é do dono, sem código"):

> - **Agora**: criar a pergunta "Como você conheceu a Manto?" (lista D9) no editor de campos dos
>   formulários comum e corporativo. A feature de marketing lê a resposta depois; os dados começam a
>   se acumular desde já.
> - Reclassificar o Google Ads de 14/07 (R$ 1.817,91, hoje em "Outros") para "Marketing".

Outras decisões que encostam no item, com o texto:

> | D2 | Base do BV | O BV é o valor em R$ que o orçamento **somou ao preço** — 10% do preço antes
> do BV e da nota. Ex.: show de R$ 1.000 com BV de 10% e nota → cliente paga R$ 1.309,52, quem
> indicou recebe **R$ 100,00** (hoje o evento gravaria R$ 130,95). |

*(Respostas de 06/10, `docs/specs/PLANO_BACKLOG_SETEMBRO.md`, bloco "Respostas de 06/10/2026".)* A D2
ganhou duas regras na 3a: o BV nasce na calculadora e **acompanha o valor final na mesma
proporção** — desconto do PIX, arredondamento e negociação encolhem o BV junto (3a-Q1 = B); e o BV
lançado à mão em % é sobre o preço antes do BV e da nota (3a-Q5 = B). E uma regra nova, que não
mexe nesta aba: ao colocar na agenda um evento com BV, é obrigatório o PIX de quem recebe o BV,
para ele ir à Planilha de Pagamentos. E a D26/D28 mudou na 1b: cancelado o evento, o BV cai (a
comissão também); se sobra multa contratual (o retido), o BV sai **proporcional ao que sobrou**,
e o que restar a pagar fica na data original do evento (1b-Q2; o que essa data muda aqui está na
seção 4, "O ramo do cancelado"). A 3a-Q1 e a 1b-Q2 mudam o número "BV" desta aba (seção 4).

*(Segunda rodada de 06/10, mesmo bloco do PLANO e as linhas "Resposta do dono"/"Leitura" dos
planos de origem: entre aspas, as palavras do dono; sem aspas, a "Leitura" de quem aplicou — na
3b-Q1, na 1b-Q5 e na 1b-Q10 o dono respondeu só com a letra.)* Nenhuma dúvida daqui respondida.
As que tocam este item:

> - 3a-Q4 = A: "Não mexer no passado. Vamos tratar daqui para frente apenas. Todos do passado já
>   foram pagos, mas não quero ter que inputar agora."
> - 1d-Q2 = A: "A, porém no futuro eu vou querer fazer filtros para ver por onde as pessoas
>   vieram, por exemplo, para análise de marketing. Então espero que seja possível mesmo com a
>   resposta não indo para o evento."
> - 3b-Q1 = A: o desconto em % incide sobre o total do orçamento (apresentação + transporte +
>   acréscimos + nota); o BV encolhe na mesma proporção.
> - 1c-Q4: "Ver esses eventos cancelados deve ser uma função apenas de uma parte específica do
>   sistema, para filtrar cancelados e ver o que houve."
> - 1b-Q5 = B: cancelado só o 1º dia, a venda passa para o próximo dia que fica, com os mesmos
>   valores e datas, e o antigo 1º dia é cancelado como um dia qualquer, com a venda diminuindo;
>   1b-Q10 = A: a multa ao elenco não diminui comissão nem BV.

O que cada uma muda aqui: a **3a-Q4** tira o retroativo do BV (a D15 ficou sem efeito) — nos
meses antigos a coluna BV mostra só o pouco que já estava gravado, e a aba diz isso (premissa 32;
base da Q3 reescrita); a **1d-Q2** é atendida pelo 6a, que passa a guardar o canal de cada
resposta num campo filtrável, e se esta aba conta formulários por canal é a **6a-Q8**, perguntada
lá (premissa 33 e desenho condicional na seção 4); a **3b-Q1** confirma que o faturamento e o BV
que a aba lê já vêm depois do desconto (seção 9); a **1c-Q4** não esconde nada aqui, porque a aba
não lista eventos (premissas 14 e 16); a **1b-Q5** muda a premissa 9 (cancelar o 1º dia já não
cancela todos) e o 6a leva o canal junto.

*(14/10, nona rodada — as respostas deste plano estão na seção 7, com as palavras do dono; as
do 6a, na seção 7 de lá.)* O que muda o pedido:

> - 6a-Q2 (nenhuma das opções): "Acho que não é de fato importante ter o onde conheceu a Manto na
>   calculadora de orçamento. Vamos deixar isso apenas como uma pergunta/resposta obrigatória no
>   formulário."
> - 6a-Q1 (A, com regra nova): "A pergunta de onde conheceu a Manto virá do formulário que a
>   cliente preencheu. Ao criar o evento e vincular um formulário, deve vir essa info do
>   formulário. E não deve ser obrigatório para criar o evento."
> - 6b-Q4: "Cortesia/permuta é um canal de marketing e a pessoa pode indicar que viu a Manto em
>   um evento X. Isso nos ajudaria a entender se o investimento por esses eventos valem a pena."

A peça (1) da D8 perdeu a metade "no orçamento": o canal nasce no formulário e chega ao evento.
Por isso a peça (3) deixa de ter "orçamentos" por canal — o orçamento não tem canal — e ganha,
no lugar, os **formulários** por canal (6a-Q8 = D), que contam também quem respondeu e não
fechou. A frase da ordem ("o marketing depende do snapshot do orçamento da onda 3") deixa de
valer para este item (seção 9). E o "Custos de Marketing" da DRE — o cachê das permutas — entra
na aba como custo de canal, com o pedido novo de medir cada permuta (Q4; Q6–Q8 abertas).

> | D20 | "Pago" sem prova de saída no Gasto Extra (29/09) | **Não agora.** Caso 1246 (Merida +
> Cavalo): três gastos marcados "Pago" à mão, com um PIX de entrada anexado como "Nota Fiscal". Vai
> como dívida no `docs/05`. |

*O que a triagem acrescentou: a tela Desempenho **já existe** (feature 256, o auditor de marketing) e
hoje mostra o que as plataformas de anúncio exportam — não mostra nada do funil comercial; a 256
também já grava, por plataforma e mês, o gasto de anúncios como Gasto Extra de Marketing (o
"reembolso mensal"). Este item depende do 6a: sem canal no cliente/evento não há "por canal". O
relatório é de dinheiro e a DRE tem duas implementações vivas (o Jinja em `app/financeiro/routes.py`
e a API em `app/api/financeiro_read.py`). "Anúncio e orgânico juntos de propósito" (D9) vale também
para o gasto: o canal do gasto é o mesmo canal da pergunta.* *(14/10: "sem canal no cliente/evento"
— o canal fica no evento e na resposta do formulário, nunca no orçamento; 6a-Q2.)*

## 2. O que existe hoje

Conferido em `f6ad283`. `git log 14cec75..f6ad283` sobre `app/marketing/`, `app/gastos/`,
`app/api/marketing_read.py`, `app/api/gastos_{read,write}.py`, `app/api/financeiro_read.py`,
`app/financeiro/`, `app/clientes/`, `app/models.py`, `app/constants.py` e as páginas
`MarketingDesempenhoPage.tsx` / `GastosExtrasPage.tsx` devolve só o commit da 303 (`8258346`), e
nesses caminhos ele tocou apenas `app/models.py` (+52, todas em `CalendarEvent`) e
`app/constants.py` (+8). As linhas abaixo já são as de hoje.

**A tela Desempenho (feature 256) — o que ela mostra**

- A tela vive em `/marketing/desempenho` (`frontend/apps/internal/src/App.tsx:119`), entra no menu
  Marketing só para `MARKETING` e `SUPERADMIN` (`lib/navigation.tsx:236-243`) e o servidor repete o
  gate em `GET /api/marketing/desempenho` (`app/api/marketing_read.py:137-168`, via
  `has_marketing_access`, `:25-28`); quem não tem o papel recebe 403. Existe **outra** tela com o
  rótulo "Desempenho" — `/admin/desempenho`, métricas por vendedor, só Superadmin
  (`App.tsx:156`, `navigation.tsx:470-475`). A D8 fala da de marketing.
- Tudo o que a tela mostra sai de `desempenho_summary` (`app/marketing/desempenho_ops.py:876-902`):
  manchete (leads com `utm_campaign` e custo por lead, ou alcance), série semanal, tabela de
  campanhas, posts medidos, metas de frequência, CAC do mês e a lista de rodadas do auditor. O
  subtítulo da página diz o que ela é: "o que os exports da Meta e do Google dizem, semana a
  semana" (`MarketingDesempenhoPage.tsx:402-403`). **Não há nada do funil comercial**: nem
  orçamento, nem faturamento, nem BV, nem Gasto Extra.
- O "gasto" da tela é a soma de `marketing_campaign_metrics.spend` (o que a plataforma exportou),
  não o que foi lançado em Gastos Extras (`desempenho_ops.py:826-851`, `_campaign_table`, e
  `:854-863`, `_cac`). São duas fontes de "gasto" que hoje não se encontram em tela nenhuma.
- "Leads" e "eventos" por campanha vêm de `attributed_clients` (`desempenho_ops.py:243-274`):
  clientes com `utm_campaign` preenchido e `kommo_created_at` na janela, e os eventos não cancelados
  desses clientes com `start_at` depois da entrada do lead. O vínculo com a campanha é pelo nome
  normalizado (`:79-84`, `:835-842`). A D8 diz "O Kommo segue em uso, sem origem" — e no espelho
  nenhum cliente tem `utm_campaign` nem `lead_origin` (seção 3): esse funil está vazio.
- O CAC da tela é gasto de anúncios do mês ÷ **clientes novos de todas as origens**
  (`desempenho_ops.py:854-863`, com `client_metrics`, `app/clientes/client_ops.py:183-225`, que
  conta por `coalesce(kommo_created_at, created_at)`). Não é "custo por cliente por canal".
- **A tela inteira some quando o auditor nunca rodou**: `empty` é
  `MarketingAgentRun.query.count() == 0` (`desempenho_ops.py:901`) e a página troca todo o conteúdo
  pelo estado vazio com as instruções de exportação (`MarketingDesempenhoPage.tsx:437`, `:64-82`).
  O espelho tem **zero** rodadas (seção 3) e a dívida 21 do `docs/05` (`:443`) registra que
  `MARKETING_AGENT_TOKEN` nunca foi preenchido no Render (`app/config.py:323`; sem token,
  `app/api/marketing_agent.py:33-36` responde 404 a tudo). Ou seja: hoje, em produção, a tela
  Desempenho é só o aviso "Nenhuma rodada do auditor de marketing ainda". [não conferido: o
  estado da produção (env do Render e contagem de rodadas lá) não se lê daqui; o que foi conferido
  é o código, o espelho com zero rodadas e a dívida 21]
- O período da tela é em semanas (4, 12 ou 26) ou intervalo livre
  (`app/api/marketing_read.py:133-167`); não há seletor de mês.
- `docs/02_MAPA_DE_PAGINAS_E_UX.md:1198-1215` descreve a tela como está (sem o por canal).

**O que a 256 grava em Gastos Extras (o "reembolso mensal")**

- `sync_ad_spend` (`desempenho_ops.py:711-736`) mantém **um Gasto Extra por plataforma × mês
  civil**: categoria `"Marketing"` (`:50`, `:645`), descrição `"Anúncios {plataforma} — {mês}
  (auditor de marketing)"` (`:644`), competência no último dia do mês (`:639`, `:647`), desembolso
  `reembolso` ao titular do cartão (`:651-652`), pendente e sem comprovante (`:657-659`). As
  plataformas são só `"Meta Ads"` e `"Google Ads"` (`app/constants.py:547`).
- O lote (`MarketingAdSpendBatch`, `app/models.py:2840-2870`) liga o gasto à plataforma e ao mês e
  guarda as linhas por campanha (`MarketingAdSpendLine`, `:2873-2886`). Enquanto o gasto está
  pendente o valor é atualizado a cada rodada; aprovado ou rejeitado, congela
  (`desempenho_ops.py:670-689`).
- Se já existe um gasto de Marketing lançado à mão no mês **com o nome da plataforma na
  descrição**, o auditor não cria outro (`_manual_expense`, `desempenho_ops.py:612-622`): a
  detecção é por texto (`lower(description) contains lower(platform)`), não por campo.
- A lista de Gastos Extras já devolve o lote junto do gasto (`marketing_batch`,
  `app/api/gastos_read.py:31-37`; `lib/gastos.ts:8-20`) e a página abre o detalhe por campanha
  (`GastosExtrasPage.tsx:457`, `:516`).
- O auditor está parado em produção (dívida 21) e não há lote nenhum no espelho: o que a 256 "já
  grava" é, hoje, nada.

**Gastos Extras — modelo, API e tela**

- `SpecialExpense` (`app/models.py:1053-1162`) tem `category` (`String(30)`, `:1079`) com lista
  fixa `CATEGORIES = ["Figurino", "Escritório", "Marketing", "Manutenção", "Devolução a cliente",
  "Outros"]` (`:1070-1072`), `expense_date` (competência, `:1081`), `status`
  pendente/aprovado/rejeitado (`:1074`, `:1083`), vínculo opcional a evento (`:1103`) e a pedido de
  figurino (`:1108-1112`). **Não há campo de canal**, nem coluna livre que sirva.
- Categoria desconhecida vira `"Outros"` em silêncio (`app/gastos/gastos_ops.py:240-242`).
- Criar gasto (`POST /api/gastos`, multipart) **não tem gate de papel**: qualquer usuário logado
  registra (`app/api/gastos_write.py:47-77`); quem não é Financeiro/Superadmin só enxerga os
  próprios (`app/api/gastos_read.py:60-74`). Editar, aprovar, rejeitar e vincular evento são de
  `FINANCEIRO`/`SUPERADMIN` (`gastos_write.py:80-185`, `gastos_ops.is_financeiro`, `:65-69`).
  **Apagar** fica no mesmo trecho mas tem regra própria *[acrescentado na retomada da conferência,
  02/10]*: Financeiro/Superadmin sempre, e o autor enquanto o gasto está pendente — checagem
  escrita na view (`gastos_write.py:151-167`), que **não** usa `gastos_ops.can_delete_expense`
  (`:349-353`, só Superadmin + autor; ficou sem chamador na API).
- `edit_expense` compara campo a campo para marcar `approved_with_edits`
  (`gastos_ops.py:408-418`, `:435-436`): campo novo editável precisa entrar nessa comparação.
- O formulário React tem um `<select>` de categoria alimentado pelo servidor
  (`GastosExtrasPage.tsx:371-378`, lista em `gastos_read.py:70`) e nasce em `categories[0]`, que é
  "Figurino" (`GastosExtrasPage.tsx:132-135`).
- Três lugares criam `SpecialExpense`: a API (`gastos_write.py:74`), o auditor de marketing
  (`desempenho_ops.py:641`) e a devolução a cliente do cancelamento (`app/calendar/cancel_ops.py:192`,
  constrói o modelo direto, categoria "Devolução a cliente").
- `[texto que mente]` Os docstrings de `app/api/gastos_read.py:4`, `app/api/gastos_write.py:5` e
  `app/gastos/gastos_ops.py:4-10` falam em paridade com `app/gastos/routes.py` — o arquivo não
  existe mais (a pasta tem só `gastos_ops.py`; saiu no `e8e17f6`, fase 3 da remoção do Jinja).
  **Gastos Extras não tem gêmeo Jinja.** Mais três textos na mesma situação *[acrescentado na
  conferência de 02/10]*: `gastos_write.py:154-156` e `gastos_read.py:98` falam da "view Jinja
  legada", e a tabela do `docs/05` (`:212`) ainda lista como dívida aberta o re-export de
  `ensure_recurring_entries` em `app/gastos/routes.py` — nenhum `import` aponta mais para lá.
- **Quem mais lê `special_expenses`, além da tela de Gastos** *[acrescentado na retomada da
  conferência, 02/10]*. Nenhum quebra com uma coluna a mais e nenhum precisa do canal; ficam
  listados para o plan não descobri-los no meio:
  - o contexto do auditor de marketing: `agent_context` (`desempenho_ops.py:277`, `:290-294`)
    devolve em `marketing_expenses` os gastos de categoria Marketing desde o mês anterior, por um
    **segundo serializador** (`_serialize_expense`, `:221-230`, sem categoria nem canal); o
    `scripts/marketing/checks.py:69-73` lê dali para acusar lote sem comprovante;
  - o auditor financeiro, por SQL com as colunas nomeadas (`scripts/auditor/collect.py:180-184`),
    e a skill `financeiro`, que **lista as colunas da tabela** para o analista
    (`.claude/skills/financeiro/SKILL.md:70-72`) — esta precisa ganhar a coluna (seção 5);
  - o custo do evento: o detalhe do evento soma no lucro (`_compute_kpi`,
    `app/api/agenda_read.py:383-387`) e lista (`_serialize_gastos`, `:507-528`) os gastos
    **aprovados** ligados a ele, de qualquer categoria; o gêmeo Jinja é `event_detail`
    (`app/calendar/routes.py:1740-1749`). Os quatro Uber de Marketing (N2; R$ 115,81 ao todo) já
    são custo dos eventos 398 e 430 ali; na aba "Por canal" serão custo do canal **do gasto**
    (premissa 8) — o mesmo dinheiro em dois recortes, sem lançamento novo;
  - a Planilha de Pagamentos, que lista o gasto aprovado a pagar (`financeiro_read.py:692-700`;
    gêmeo Jinja em `financeiro/routes.py:1032-1038`) — é onde o reembolso do auditor aparece;
  - a exclusão de evento: `_clear_event_side_tables` **desvincula** o gasto, não apaga
    (`app/calendar/routes.py:293`) — o canal do gasto sobrevive ao evento;
  - o Figurino (`producao_ops._serialize_gasto`, `app/figurino/producao_ops.py:522-530`), só para
    gasto de categoria Figurino.

**O dinheiro que a tela nova teria de mostrar — de onde sai hoje**

- A DRE soma Gastos Extras **aprovados** pela `expense_date`, sem olhar a categoria, nas duas
  implementações: API (`app/api/financeiro_read.py:243-250`) e Jinja
  (`app/financeiro/routes.py:294-301`). Coluna nova em `special_expenses` não muda a DRE.
- A linha "Custos de Marketing" da DRE **não é gasto de marketing**: é o cachê de eventos de
  permuta/cortesia (`app/financeiro/routes.py:230`, dentro de `_compute_drg`, `:205-257`; rótulo
  em `FinanceiroDashboardPage.tsx:45`, com a dica "permutas/cortesias"). O Gasto Extra de
  Marketing cai na linha "Gastos Extras", junto de figurino e manutenção.
- *(14/10, nona rodada — Q4.)* **Como a DRE acha a permuta.** Pela caixinha "Cortesia/permuta"
  do evento, `CalendarEvent.is_cortesia_permuta` (`app/models.py:277`, comentário: "venda
  tratada como 0 e cachê dos talentos vira 'Custo de Marketing'"), lida por `_is_permuta`
  (`app/financeiro/routes.py:125-126`). A lista de eventos é a da DRE — `start_at` no período,
  sem `ENSAIO`, sem cancelado (`app/api/financeiro_read.py:225-237`, gêmeo no corpo da view
  Jinja) —, separada em `normais` e `permutas` (`routes.py:215-216`), e a linha "Custos de
  Marketing" é `sum(_event_cost(e) for e in permutas)` (`:230`): o cachê das vagas com artista
  escalado, sem a vaga de presença do técnico (`app/financeiro/comissoes_ops.py:599-612`). Não
  há nada ligando a permuta à cliente que ela trouxe. A caixinha é marcada na aba Comercial
  (`ComercialSection.tsx:240-241`, gravada pelo `PATCH …/comercial`, `event_ops.py:1120-1122`) e
  no Novo evento (`ValoresBlock.tsx:58`). **Fato que a DRE esconde:** num grupo de vários dias, o
  satélite perde a caixinha ao entrar no grupo (`app/calendar/group_ops.py:47-54`) e fica fora
  de `normais` (`is_satellite`, `routes.py:215`) — então o cachê dos outros dias de uma permuta
  de vários dias não entra em linha nenhuma da DRE (a permuta usa `_event_cost`, não
  `_group_cost`, `comissoes_ops.py:615`). No espelho não há permuta com satélite (N11).
- O BV é custo do evento dentro do CPV (`routes.py:225-227`) e sai da base de comissão
  (`app/financeiro/comissoes_ops.py:677-681`). A fonte única do valor é `_event_bv_total`
  (`comissoes_ops.py:623-633`): soma `amount_brl` dos `EventAcrescimo` com `is_bv`
  (`app/models.py:1841-1875`; recebedor em texto livre, `bv_recipient`, `:1863`). A função **não
  olha `bv_payment_status`** (`:1865-1866`): soma o BV devido, pago ou não.
- A Planilha de Pagamentos lista todo BV de evento do mês sem filtrar cancelado
  (`app/api/financeiro_read.py:706-715`) — fato 4 do PLANO, é do item 1b.
- O faturamento de um evento é `sale_value` (`app/models.py:271`); a data em que a venda foi
  fechada é `sale_date` (`:274`). A DRE recorta por `start_at` (data da festa,
  `financeiro_read.py:225-237`), exclui `ENSAIO` e cancelados, tira permuta e satélite de grupo da
  receita (`routes.py:215-218`) e separa a Loja Virtual dos indicadores de evento
  (`financeiro_read.py:266-285`, `app/financeiro/vendas_ops.py:197-205`).
- O orçamento é `OrcamentoHistory` (`app/models.py:1530-1553`): data de criação, nome do cliente
  em texto, totais e dois JSON (`form_snapshot`, `result_snapshot`). O evento aponta para o
  orçamento por `CalendarEvent.orcamento_history_id` (`:341`, feature 273). O orçamento EducaManto
  é outra tabela (`EducaMantoQuote`, `:1498-1516`).
- **Canal não existe em lugar nenhum**: nem no orçamento, nem no evento, nem no cliente
  (`Client.source` é a origem do *cadastro* — kommo, formulário, manual, `:1928-1933` — e
  `lead_origin`/`utm_*` são do Kommo, `:1943-1948`), nem no formulário (seção 3). Tudo isso é o
  item 6a.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho está fresco (último orçamento e último gasto de 30/09 no fim da tarde — 17h43 e 16h34
de Brasília; o `created_at` das duas tabelas é gravado em UTC, 20h43 e 19h34). Mesmo assim, o que
decide escopo se reconta em produção antes do specify — as consultas estão aqui para isso.

**N1 — O auditor de marketing nunca gravou nada.** Zero rodadas, zero linhas de campanha, zero
lotes de reembolso; só o painel de postagens tem dado (32 cards).

```sql
SELECT (SELECT count(*) FROM marketing_agent_runs)        AS rodadas,
       (SELECT count(*) FROM marketing_campaign_metrics)  AS linhas_campanha,
       (SELECT count(*) FROM marketing_ad_spend_batches)  AS lotes,
       (SELECT count(*) FROM marketing_posts)             AS cards;
-- 0 | 0 | 0 | 32
```

Consequência: a tela Desempenho, hoje, é só o estado vazio (seção 2), e nenhum Gasto Extra de
Marketing veio do auditor. *Recontar em produção* (a dívida 21 diz que lá também é zero).

**N2 — O gasto de Marketing lançado é pequeno e quase nada dele é anúncio.** 13 gastos de
categoria Marketing (12 aprovados, R$ 5.452,24; 1 pendente, R$ 2.500,00), todos de 16/07 a 21/09.

```sql
SELECT category, status, count(*), sum(amount), min(expense_date), max(expense_date)
FROM special_expenses GROUP BY 1, 2 ORDER BY 1, 2;
-- Marketing | aprovado | 12 | 5452.24 | 2026-07-16 | 2026-09-10
-- Marketing | pendente |  1 | 2500.00 | 2026-09-21 | 2026-09-21

SELECT to_char(expense_date,'YYYY-MM') mes, count(*), sum(amount),
       count(*) FILTER (WHERE event_id IS NOT NULL) com_evento
FROM special_expenses WHERE category='Marketing' AND status<>'rejeitado' GROUP BY 1 ORDER BY 1;
-- 2026-07 | 3 | 1253.23 | 0
-- 2026-08 | 8 | 3064.01 | 4
-- 2026-09 | 2 | 3635.00 | 0
```

Lendo as 13 descrições: 7 são desenvolvimento e material de luminária/presente (R$ 7.378,93 dos
R$ 7.952,24), 2 são flyers, 4 são Uber de ida e volta a evento (ligados ao evento). **Nenhum é
gasto de anúncio.** Nenhum desses gastos pertence com clareza a um canal da lista D9 — é o que
motivava a Q2 *(14/10: canal opcional — esses gastos ficam em "Sem canal informado" até alguém
dar canal a eles)*.

**N3 — O único gasto de anúncio do espelho está fora da categoria, e misturado.** É o
lançamento que o PLANO manda o dono reclassificar: id 55, 14/07, R$ 1.817,91, categoria "Outros",
aprovado e pago. A descrição dele é "Google Ads, Bolo [nome], Conta Vivo, Webcam": **quatro
coisas num lançamento só**. Reclassificar o lançamento inteiro para Marketing/Google levaria bolo,
conta de telefone e webcam para o custo do canal (ver seção 10, "O que é do dono").

```sql
SELECT id, description, category, amount, expense_date, status FROM special_expenses
WHERE category='Marketing'
   OR lower(description) ~ '(google|meta|instagram|facebook|ads|an[uú]ncio|impulsion|tr[aá]fego)'
ORDER BY expense_date;
```

**N4 — Gasto recorrente não tem categoria.** As 17 contas recorrentes (Canva Pro, Adobe,
assinaturas, acordos) não têm campo de categoria nem de canal (`recurring_expenses` não tem a
coluna). Ficam fora deste item (seção 8).

**N5 — BV: um único em todo o banco.** Um acréscimo marcado como BV, R$ 827,80, num evento de
novembro/2026, com recebedor preenchido. É o fato 2 do PLANO (o BV do orçamento não chega ao
evento) visto pelo outro lado: "BV como custo do canal parceiro" só terá o que mostrar depois do
item 3a. *(06/10, segunda rodada: só para os eventos de daqui para a frente. Os que já estão no
banco não ganham BV — 3a-Q4 = A, "não mexer no passado… todos do passado já foram pagos" —, e a
lista do BV do passado, D15, ficou sem efeito. O que a aba mostra nos meses antigos está na
premissa 32.)*

```sql
SELECT count(*) FILTER (WHERE is_bv) bv, count(DISTINCT event_id) FILTER (WHERE is_bv) eventos,
       sum(amount_brl) FILTER (WHERE is_bv) total FROM event_acrescimos;
-- 1 | 1 | 827.80
```

**N6 — Volume do funil que a tela vai recortar.** ~460 orçamentos por mês contra ~50 vendas
fechadas por mês.

```sql
SELECT to_char(created_at,'YYYY-MM') mes, count(*) FROM orcamento_history GROUP BY 1 ORDER BY 1;
-- 2026-06 | 461 · 2026-07 | 533 · 2026-08 | 392 · 2026-09 | 464

SELECT to_char(sale_date,'YYYY-MM') mes_da_venda, count(*) vendas, sum(sale_value)
FROM calendar_events
WHERE sale_value>0 AND cancelled_at IS NULL AND event_type NOT IN ('ENSAIO','VIRTUAL')
  AND NOT is_cortesia_permuta AND sale_date>='2026-06-01' GROUP BY 1 ORDER BY 1;
-- 2026-06 | 51 | 406677.16 · 2026-07 | 37 | 138797.26
-- 2026-08 | 49 | 241805.94 · 2026-09 | 58 | 453490.40
```

O orçamento não tem cliente (só `client_name` em texto) e é refeito várias vezes para a mesma
festa: "orçamentos por canal" conta orçamentos gerados, não clientes orçados (seção 8).
*(14/10, nona rodada — 6a-Q2: a calculadora não pergunta o canal, então não há "orçamentos por
canal". Os ~460 orçamentos por mês ficam como contexto do tamanho do funil; o primeiro número
por canal da aba passa a ser o de formulários, ~50 por mês — N12 do 6a.)*

**N7 — Mês da venda × mês da festa.** Dos 234 eventos com venda e festa de junho em diante
(o recorte da consulta é pela data da festa), **161 (69%)
têm a festa num mês diferente do mês em que a venda foi fechada**; a média é de 53 dias entre a
venda e a festa. O mesmo faturamento cai em meses diferentes conforme a data escolhida (Q1).

```sql
SELECT count(*) FILTER (WHERE to_char(sale_date,'YYYY-MM') <> to_char(start_at,'YYYY-MM')) mes_diferente,
       count(*) total, round(avg(start_at::date - sale_date)) media_dias
FROM calendar_events
WHERE sale_value>0 AND cancelled_at IS NULL AND event_type<>'ENSAIO' AND start_at>='2026-06-01';
-- 161 | 234 | 53
```

**N8 — Vínculos que a tela precisa.** Dos 247 eventos com venda (não cancelados, sem ensaio), 170
têm orçamento ligado, 213 têm cliente e os 247 têm `sale_date`. 163 dos 234 de junho em diante
têm formulário ligado.

```sql
SELECT count(*) com_venda, count(orcamento_history_id) com_orcamento, count(client_id) com_cliente,
       count(sale_date) com_data_da_venda
FROM calendar_events WHERE sale_value>0 AND event_type<>'ENSAIO' AND cancelled_at IS NULL;
-- 247 | 170 | 213 | 247
```

**N9 — Canal: zero em todo lugar.** Nenhum campo de formulário com "conheceu/indicação/origem",
nenhuma das 1.576 respostas com chave de canal, nenhum dos 6.251 clientes com `lead_origin` ou
`utm_campaign`. O dia zero do "por canal" é o deploy do 6a; o passado fica todo em "Sem canal
informado". *Recontar em produção*: o dono pode já ter criado a pergunta no formulário depois do
dump.

```sql
SELECT count(*) FROM form_field_definitions
WHERE lower(label) ~ '(conhec|indic|soube)' OR lower(field_key) ~ '(conhec|indic|origem|canal)';  -- 0
SELECT count(*) total, count(lead_origin), count(NULLIF(utm_campaign,'')) FROM clients;  -- 6251 | 0 | 0
```

**N10 — Quem abre a tela hoje.** Usuários ativos com acesso, por papel: `MARKETING` **0**,
`FINANCEIRO` **0**, `SUPERADMIN` 3, `COMERCIAL` 3. Na prática a tela Desempenho só é vista pelos
três Superadmins (Q5).

```sql
SELECT r.name, count(*) FILTER (WHERE u.is_active AND u.has_access) ativos
FROM roles r LEFT JOIN user_roles ur ON ur.role_id=r.id LEFT JOIN users u ON u.id=ur.user_id
GROUP BY 1 ORDER BY 1;
```

**N11 — Permutas.** 26 eventos de permuta/cortesia (todos de junho em diante). O cachê deles é a
linha "Custos de Marketing" da DRE; se entram ou não no gasto da aba era a Q4 *(14/10: entram,
como custo de canal)*.

```sql
SELECT count(*) FROM calendar_events WHERE is_cortesia_permuta AND cancelled_at IS NULL;  -- 26
```

*[Acrescentado na revisão de negócio, 02/10]* Em dinheiro, pela mesma conta da DRE (cachê das
vagas com artista escalado, sem a vaga de presença do técnico de som — `_event_cost`,
`app/financeiro/comissoes_ops.py:599-612`; a DRE recorta pela data do show): das 26, **14 são de
junho a setembro e somam R$ 20.490,00 de cachê** — quase quatro vezes os R$ 5.452,24 de Gasto
Extra de Marketing aprovado no mesmo período (N2). As outras 12 são de outubro em diante (ainda
com elenco por escalar).

```sql
SELECT to_char(e.start_at,'YYYY-MM') mes, count(DISTINCT e.id) permutas,
       coalesce(sum(r.cache_value) FILTER (WHERE r.talent_id IS NOT NULL
                AND r.character_name NOT ILIKE '%Presen%'), 0) cache
FROM calendar_events e LEFT JOIN event_roles r ON r.event_id = e.id
WHERE e.is_cortesia_permuta AND e.cancelled_at IS NULL AND e.event_type <> 'ENSAIO'
GROUP BY 1 ORDER BY 1;
-- 2026-06 | 3 | 4130 · 2026-07 | 1 | 1200 · 2026-08 | 5 | 10650 · 2026-09 | 5 | 4510
-- 2026-10 | 7 | 2690 · 2026-11 | 1 | 0 · 2026-12 | 4 | 0
```

*(14/10, nona rodada — Q4, Q6 a Q8.)* O que a ligação "cliente → permuta" teria para trabalhar,
no espelho: das 26 permutas, **nenhuma** tem satélite (nem é satélite), nenhuma tem valor de
venda, 9 têm cliente ligado e 1 tem formulário ligado; 24 têm o local preenchido; por tipo, 13
R&I, 5 VM, 3 CORP, 3 SHOW e 2 sem tipo. São 26 dos 266 eventos principais com data desde junho
(1 em 10).

```sql
SELECT count(*) total, count(*) FILTER (WHERE group_leader_id IS NOT NULL) satelites,
       count(*) FILTER (WHERE group_leader_id IS NULL AND EXISTS (SELECT 1 FROM calendar_events s
                        WHERE s.group_leader_id = e.id)) principais_com_satelite,
       count(client_id) com_cliente,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM form_responses f WHERE f.event_id = e.id)) com_form,
       count(*) FILTER (WHERE coalesce(sale_value,0) > 0) com_venda
FROM calendar_events e WHERE is_cortesia_permuta AND cancelled_at IS NULL;
-- 26 | 0 | 0 | 9 | 1 | 0
SELECT event_type, count(*), count(NULLIF(location,'')) com_local
FROM calendar_events WHERE is_cortesia_permuta AND cancelled_at IS NULL GROUP BY 1 ORDER BY 2 DESC;
-- R&I 13/13 · VM 5/5 · CORP 3/3 · SHOW 3/2 · (sem tipo) 2/1
```

## 4. Desenho proposto

Duas peças, na ordem da D8: **(2)** o Gasto Extra de Marketing ganha o canal; **(3)** a tela
Desempenho ganha uma aba "Por canal" que cruza gasto, ~~orçamentos~~ formulários, eventos,
faturamento e custo por cliente. A DRE **não muda** — nem a API, nem o gêmeo Jinja.
*(14/10, nona rodada.)* E uma terceira, que a Q4 trouxe: **(3b)** o cachê das permutas e
cortesias entra no gasto da aba como custo de canal e, com a Q7 fora da D, a cliente fica ligada
à permuta em que viu a Manto, para a aba mostrar o retorno de cada uma (Q8). Escrito com Q6, Q7 e
Q8 no recomendado (A, A, A); o que muda nas outras opções está no fim de "O cachê das permutas".

### O que este item precisa do 6a (contrato de entrada)

O 6a foi escrito em paralelo a este plano, e os dois textos se leram enquanto eram escritos. Para
não ficarem se perseguindo: **quem fixa código de canal, nome de função, nome de chave e tamanho
de coluna é o 6a**; este plano só segue. Os nomes abaixo são os da seção 4 do
`docs/backlog/6a-marketing-canal-do-cliente.md` no fim de 01/10; se a revisão do 6a mudar algum,
muda aqui junto. O 6b só exige três coisas, e nenhuma delas é dele:

1. **Uma lista única de canais** (a D9), com código estável e rótulo: a constante
   `CANAIS_AQUISICAO` em `app/constants.py` e o núcleo puro `app/marketing/canal_ops.py` do 6a
   (`canais()`, `canal_label(codigo)`, `normalizar(codigo, detalhe)`). O 6b não cria segunda
   lista: o `<select>` do gasto e as linhas da tela leem a mesma constante. Códigos:
   `instagram_facebook`, `google`, `show_em_outra_festa`, `indicacao_amigo`, `indicacao_parceiro`,
   `ja_cliente`, `site`, `outro`.
2. **O canal do evento numa coluna**: `calendar_events.acquisition_channel` (com
   `acquisition_detail` e `acquisition_informed_by` — ~~`orcamento` |~~ `formulario` | `manual`;
   *14/10: sem canal no orçamento, ninguém informa "pelo orçamento" — 6a-Q2; o valor final da
   lista é do 6a*).
3. ~~**O canal do orçamento numa coluna**: `orcamento_history.acquisition_channel`, cópia do que
   está no snapshot — o 6a a criou justamente para este item contar ~460 orçamentos por mês (N6)
   sem abrir JSON.~~ *(14/10, nona rodada — 6a-Q2: a calculadora não pergunta o canal; a coluna
   não existe e a aba não conta orçamentos.)*

Nas APIs a chave é `canal_aquisicao` (o 6a evitou "canal" puro porque, no financeiro, "canal" já
é a Loja Virtual — `split_por_canal`).

*(06/10, segunda rodada — 1d-Q2.)* Um quarto dado, que o 6a passa a gravar em qualquer resposta
das dúvidas dele e que este item ~~só lê se a **6a-Q8** for C ou D~~ lê *(14/10: 6a-Q8 = D)*: (4)
**o canal da resposta do formulário numa coluna**, `form_responses.acquisition_channel` (o
código que a cliente escolheu, gravado no envio e pelo comando de adoção; não segue o canal do
evento — premissa 32 do 6a). ~~Com a 6a-Q8 em A ou B, a aba não conta formulários (premissa 33).~~

*(14/10, nona rodada — Q7 = A, se o dono a escolher.)* Um quinto dado, do 6a: (5) **o texto
"Em qual festa?"** que a cliente escreve quando escolhe "Vi um show da Manto em outra festa" — o
detalhe desse canal, guardado como o 6a já guarda "Quem indicou?" e "Qual?": em texto no JSON da
resposta (a resposta só tem coluna para o **código** do canal — premissa 32 do 6a) e no
`acquisition_detail` do evento. _(Corrigido na conferência de 14/10: dizia "`acquisition_detail`
da resposta", coluna que não existe.)_ É mudança na lista do 6a (o detalhe de um canal; a 6a-Q4 = A deixa
a lista fixa, e este seria o pedido do dono): o 6a acrescenta o detalhe à constante e ao
formulário público; este item só o mostra ao lado do campo de ligação (abaixo). A ligação em si
(`acquisition_event_id`) é deste item.

### Backend

**1. Migration (uma coluna; *14/10: duas, com a Q7 fora da D — abaixo*).**
`special_expenses.acquisition_channel`, `String(40)`, `nullable=True`, sem default — o mesmo
nome e tamanho das colunas de canal que o 6a cria no evento e na resposta do formulário (*14/10:
~~e no orçamento~~ — 6a-Q2*) (o 6a já a cita com este nome, `special_expenses.acquisition_channel`, nas seções
4.2 e 9 dele — o texto de lá dizia `special_expenses.canal` e foi acertado na revisão de 02/10).
Nas APIs a chave é `canal_aquisicao`. Escrita à mão (CLAUDE.md §4). No
mesmo arquivo, um `UPDATE` que carimba o canal nos gastos que já vieram do auditor (junta
`marketing_ad_spend_batches` e aplica o mapa plataforma → canal); no espelho são zero linhas
(N1). `downgrade` derruba a coluna. Aditiva: não pede ensaio de migração destrutiva.
*(Crítica de completude, 02/10.)* A junção é por `marketing_ad_spend_batches.special_expense_id`
(`app/models.py:2856`) e o carimbo só pega gasto que **ainda é** de categoria `Marketing` — o
Financeiro pode ter trocado a categoria do gasto do lote à mão, e canal fora de Marketing quebraria
a regra da premissa 6 já no primeiro dia.
*(14/10, nona rodada — com a Q7 fora da D.)* Na mesma migration, uma segunda coluna:
`calendar_events.acquisition_event_id`, `Integer`, `ForeignKey("calendar_events.id",
ondelete="SET NULL")`, `nullable=True`, com índice — "a permuta em que a cliente viu a Manto".
Aponta do evento da cliente para um evento de permuta/cortesia. Sem carimbo (nenhum evento do
passado ganha ligação — Q7, "em qualquer opção"). Continua aditiva; o `downgrade` derruba as
duas colunas.

**2. Gastos Extras (`app/gastos/gastos_ops.py`).**

- `_validate_expense_data` (`:194-253`) passa a ler `canal_aquisicao`: só vale quando a categoria
  normalizada é `"Marketing"`; em qualquer outra categoria o canal é gravado `None` (trocar a
  categoria de um gasto limpa o canal). Código fora de `CANAIS_AQUISICAO` levanta
  `GastoValidationError("canal_aquisicao", …)` — **não** cai num valor padrão em silêncio, como a
  categoria faz hoje (`:240-242`), nem vira `None` calado (o `canal_ops.normalizar` do 6a devolve
  `None` para código desconhecido; aqui o chamador compara e recusa). ~~Obrigatório ou não: Q2.~~
  *(14/10, Q2 = A.)* **Opcional**: vazio ou ausente grava `NULL`, em qualquer categoria e em
  qualquer bundle.
- `create_expense` (`:256-318`) grava o canal; `edit_expense` (`:381-442`) grava e inclui o campo
  na comparação `changed` (`:408-418`), para o selo "aprovado com edições" valer também aqui.
- Na edição, **chave `canal_aquisicao` ausente no corpo = manter o que está**;
  `canal_aquisicao: null` = limpar. O `PATCH` de hoje reescreve todos os campos a partir do corpo
  (`app/api/gastos_write.py:127-137`); sem essa regra, o bundle velho do navegador apagaria o
  canal a cada edição durante a janela de deploy (e depois dela, em aba que ficou aberta).
- Fonte única do rótulo: `canal_ops.canal_label(codigo)` do 6a; gasto com código que saiu da
  lista mostra o próprio código, nunca erro.
- ~~Se a Q2 for B: o gasto aceita um código a mais, `geral` ("Geral (não é de um canal)"), e gasto
  de Marketing sem canal é recusado (400 com `fields.canal_aquisicao`) — mas só quando a chave
  vem no corpo: exigir às cegas travaria todo lançamento feito por bundle antigo na janela do
  deploy (a mesma cautela que o 6a tomou no Novo evento). Na aba, "Geral" é linha própria, antes
  de "Sem canal informado".~~ *(14/10: Q2 = A — sem `geral`, sem obrigatoriedade, sem linha
  "Geral".)*

**3. Auditor de marketing (`app/marketing/desempenho_ops.py`).** `_create_batch` (`:635-667`)
passa `canal_aquisicao` no `create_expense`, por um mapa novo em `app/constants.py`:
`MARKETING_PLATFORM_CANAL = {"Meta Ads": "instagram_facebook", "Google Ads": "google"}`. É o
"anúncio e orgânico juntos de propósito" da D9: o gasto de anúncio da Meta é custo do canal
"Instagram ou Facebook". O lote, o congelamento e a detecção de gasto manual por texto
(`_manual_expense`, `:612-622`) ficam como estão. *(14/10, Q2 = A: "vou pensar melhor mais para
frente para deixar esses gastos mais automáticos".)* Este carimbo é a única coisa automática do
item, e só dá nome ao gasto que o auditor já lança sozinho hoje; nenhuma regra nova de lançar ou
classificar gasto à mão (premissa 7).

**4. Núcleo novo `app/marketing/desempenho_canal_ops.py`** (puro, sem `flask.request`; o nome
`canal_ops.py` já é do 6a, que guarda só a lista), com uma função pública
`desempenho_por_canal(inicio: date, fim: date) -> dict`. Regra de cada número *(tabela refeita
em 14/10, nona rodada: Q1 = A, Q3 = A, Q4 com Q6 em A; "Orçamentos" saiu com a 6a-Q2 e
"Formulários" entrou com a 6a-Q8 = D)*:

| Número | De onde sai | Regra |
|---|---|---|
| Formulários | `form_responses` | respostas do pré-contrato (comum e corporativo) no período, pelo corte de São Paulo, sem as encerradas como repetida, preenchida errado ou teste, agrupadas por `form_responses.acquisition_channel` (6a) — regra completa no parágrafo abaixo da tabela. Fora do custo |
| Gasto | `special_expenses` | categoria `Marketing`, status `aprovado`, `expense_date` no período, agrupado por `acquisition_channel` — a mesma regra de status e data da DRE (`financeiro_read.py:243-250`) |
| Gasto aguardando aprovação | idem, status `pendente` | informativo, **fora** do custo (o lote do auditor nasce pendente) |
| Cachê de permutas | `calendar_events` + `event_roles` | *(14/10, Q4; Q6 em A, o recomendado)* eventos com a caixinha "Cortesia/permuta", com data (`start_at`) no período, sem `ENSAIO` e sem cancelado — a lista da DRE —, somando `_event_cost` de cada um (`comissoes_ops.py:599-612`), **mais o dos satélites** (premissa 34): é a linha `marketing` de `_compute_drg` (`routes.py:230`) lida sem tocar a DRE. Entra no gasto da linha "Vi um show da Manto em outra festa" (`show_em_outra_festa`), e nunca em outra |
| Eventos | `calendar_events` | vendas fechadas no período: `vendas_ops.list_closed_sales` → `billable_sales` → sem Loja Virtual (`split_por_canal`), agrupadas por `calendar_events.acquisition_channel` (6a). Data-base: **mês da venda** (Q1 = A: `sale_date`; sem ela, a data da festa — a regra de `list_closed_sales`) |
| Faturamento | idem | soma de `sale_value` dos mesmos eventos; depois do 1b, mais o **retido** dos cancelados do período (premissa 14) |
| Clientes | idem | contratantes distintos (`CalendarEvent.client_id`) desses eventos (só venda viva: o cancelado não conta como cliente); evento sem cliente conta 1 |
| BV | `event_acrescimos`; no cancelado, o registro do cancelamento do 1b | **evento vivo**: soma de `_event_bv_total` dos mesmos eventos — o BV gravado, que depois da 3a já acompanha o valor final na mesma proporção (3a-Q1 = B); a aba **lê, não recalcula**. **Evento cancelado** (depois do 1b): o BV que o 1b grava para o cancelado — proporcional ao retido (1b-Q2), zero se não sobrou nada, o já pago como foi pago —, pela função do 1b (`bv_da_planilha`, seção 4 do 1b), nunca o `_event_bv_total` cheio (o 1b não reescreve o acréscimo), no mesmo mês do retido. Entra **sempre na linha do canal parceiro** (`indicacao_parceiro`), qualquer que seja o canal do evento (Q3 = A); o que vem de evento de outro canal ou sem canal entra em `avisos.bv_fora_do_canal_parceiro` |
| Custo | — | gasto aprovado + cachê de permutas + BV |
| Custo por cliente | — | custo ÷ clientes; `null` quando não há cliente no canal |

Uma linha por canal, na ordem da D9, mais uma linha final de código `null` ("Sem canal
informado"), que recebe os formulários e eventos sem canal e os gastos de Marketing sem canal; e
uma linha de totais. As somas das linhas batem com os totais por construção (menos `clientes`,
que no total são distintos no período inteiro, e `custo_por_cliente`, que é razão) — é o cenário
de conferência do verify (seção 6). Nos avisos, quantos eventos com canal foram informados pela
cliente (formulário) ou à mão — a coluna `acquisition_informed_by` do 6a existe para isso
*(14/10: "pelo orçamento" saiu, 6a-Q2)*.

*(06/10, segunda rodada — 6a-Q8; 14/10: a 6a-Q8 = D tirou o condicional.)* **Formulários.** O
primeiro número de cada linha: as respostas do formulário de pré-contrato (as duas fichas, comum e
corporativo) com `created_at` no período — cortado à meia-noite de São Paulo convertida para UTC,
como a tela Formulários já faz (`corte_de_chegada`, `app/formularios/formularios_ops.py:94-102`;
`created_at` é UTC, `app/models.py:2012`) —, menos as encerradas como "Repetido", "Preenchido
errado" ou "Teste" (`app/constants.py:380-397`), agrupadas por `form_responses.acquisition_channel`.
Ligada a evento ou não, a resposta conta igual — é o que a 1d-Q2 pediu; sem código, cai em "Sem
canal informado". Conta respostas, não clientes (quem responde duas vezes conta duas, salvo se a
comercial encerrar uma como repetida), e é recorte por período, não coorte: a resposta de setembro
pode virar evento de outubro. Entra na soma das linhas = totais; não entra em custo nem em custo
por cliente. A mesma coluna `form_responses.acquisition_channel` alimenta o filtro "Como conheceu a
Manto?" da tela Formulários, que é do 6a (a outra metade da 6a-Q8 = D). Os dois números podem
não bater: o filtro da tela é lista e mostra também as encerradas; a aba é contagem e as tira
(premissa 33).

*(Respostas de 06/10 — 3a-Q1 e 1b-Q2.)* **O ramo do cancelado.** Depois do 1b, o núcleo pede ao
1b os cancelados do período pela fonte única dele (`cancelados_do_periodo(inicio, fim)`, por
`cancelled_at` — seção 4 do 1b) e, para cada um, soma na linha do canal do evento o **retido**
(no faturamento) e o **BV do cancelado** (no BV, na linha do canal parceiro — Q3 = A), sem contar evento
nem cliente. O BV do cancelado é o proporcional ao retido que o 1b grava (no exemplo do verify do
1b: venda 2.000, BV 200, retido 400 → BV 40 = 200 × 400 ÷ 2.000); com tudo devolvido, zero; o BV
que já tinha sido pago ao parceiro antes do cancelamento fica pelo pago (regra do 1b de 02/10: BV
pago nunca some — a 1b-Q2 não falou do já pago; se a revisão do 1b mudar, a aba segue, seção
9). O "ficam na data original" da 1b-Q2 é o dia de **pagar** (a pergunta era quando se paga; a
Planilha lista esse BV no mês em que o evento aconteceria); a aba não é a Planilha — nem para o
evento vivo, cujo BV entra no mês da venda (Q1 = A) — e põe o BV do cancelado no mesmo mês do
retido, como a DRE do 1b (D30). Nos avisos, quanto do faturamento e do BV veio de cancelamentos
(`avisos.cancelados`), como a sublinha "inclui R$ X retidos de N cancelamento(s)" que o 1b põe no
Dashboard Comercial. Antes do 1b, o cancelado simplesmente não entra (premissa 14).

~~*[Acrescentado na revisão de negócio, 02/10]* O que as dúvidas novas ou reescritas mudam neste
núcleo, se o dono sair do recomendado: com a Q4 em B, uma linha fixa "Permutas e cortesias";
com a Q4 em C, coluna e campo novos no evento; com a Q3 em C, "tem BV? então canal parceiro".~~
*(14/10: Q3 = A e Q4 = entra, como canal — o desenho das permutas está logo abaixo.)*

**O cachê das permutas** *(14/10, nona rodada — Q4; escrito com Q6, Q7 e Q8 no recomendado)*.

- **A conta.** Uma função do núcleo, `cache_de_permutas(inicio, fim)`, com a lista da DRE (data do
  evento no período, sem `ENSAIO`, sem cancelado — `financeiro_read.py:225-237`) filtrada por
  `is_cortesia_permuta`, e o cachê de cada uma por `_event_cost` mais o dos satélites dela
  (premissa 34). Não chama `_compute_drg` (ela recebe a DRE inteira) nem copia o filtro de
  receita: a única coisa repetida é o recorte de data da lista, que não é função hoje (seção 4, "O
  que NÃO fazer"). O total vai para o `gasto` da linha `show_em_outra_festa` (Q6 = A) e para o
  número de topo; o detalhe por permuta vai para o bloco da Q8.
- **A ligação "viu a Manto em"** (Q7 = A). Campo novo na aba Comercial do evento da cliente,
  logo abaixo do canal (a superfície do 6a, `ComercialSection.tsx`), que só aparece quando o
  canal é "Vi um show da Manto em outra festa": um `<select>` com as permutas e cortesias com data
  nos últimos 12 meses (data, tipo e local; nunca nome de cliente nem título do evento, que pode
  trazê-lo), e acima dele o texto "Em qual festa?" que a cliente escreveu (o detalhe do 6a). Grava
  `calendar_events.acquisition_event_id` (na API, `canal_evento_id`) pelo mesmo
  `PATCH /api/events/<id>/comercial` do canal, com a regra do 6a "chave ausente = não mexe; `null` = desliga" (o endpoint regrava os outros
  onze campos a partir do corpo — `agenda_write.py:1135-1150`, `event_ops.py:1120-1139` —, então
  a chave nova não pode ser lida como "vazio = apagar"). Validação no servidor
  (`event_ops`): o alvo existe, é permuta/cortesia, não está cancelado, não é o próprio evento, e o
  canal do evento é `show_em_outra_festa` — senão 400 com `fields.canal_evento_id`; trocar o canal
  para outro desliga a ligação; satélite devolve 409 (como o canal, 6a); cancelado só lê (6a-Q9 =
  A). Cada troca grava uma linha no `EventLog` ("Viu a Manto em: … → …"), como o canal do 6a. Quem
  edita: quem edita o canal hoje no `/comercial` (o RBAC do 6a, sem papel novo).
- **Apagar a permuta.** A FK nasce com `ondelete="SET NULL"`, e `_clear_event_side_tables`
  (`app/calendar/routes.py:263`, chamada por `:334`) ganha
  `CalendarEvent.query.filter_by(acquisition_event_id=event_id).update({"acquisition_event_id":
  None})`, como já faz com o gasto (`:293`): sem isso, o `DELETE` do evento de permuta pararia na
  FK. O evento da cliente fica com o canal e o texto, sem ligação. Trocar a caixinha da permuta
  para "não é permuta" **não** desliga as clientes ligadas: o bloco da Q8 só lista permutas, e a
  ligação volta a contar se a caixinha voltar (premissa 35).
- **O bloco por permuta** (Q8 = A). Função `retorno_das_permutas(inicio, fim, hoje)`: para cada
  permuta da conta acima, o cachê, quantas clientes estão ligadas a ela, e quantas vendas vivas
  dessas clientes fecharam e quanto faturaram **da data da permuta até hoje** (`list_closed_sales`
  com início na data da permuta e fim em `hoje`, filtrado por `acquisition_event_id`; a mesma
  definição de venda do resto da aba). Mais uma linha de total. Fica fora da soma das linhas = totais
  (é coorte, não recorte do período).
- **Se o dono sair do recomendado.** Q6 em **B**: o código do canal novo entra em
  `CANAIS_AQUISICAO` (6a) e o cachê vai para ele; a ligação da Q7 passa a valer para os dois
  canais de "vi um show". Q6 em **C**: linha a mais só na aba, "Permutas e cortesias", com o cachê
  e, como eventos, faturamento e clientes, só as vendas ligadas a uma permuta (tiradas da linha
  `show_em_outra_festa`, para não contar duas vezes); sem a ligação, a linha mostra só custo. Q7 em
  **B**: o mesmo campo na aba Comercial, sem detalhe novo no formulário (nada no 6a). Q7 em **C**:
  a lista de permutas vai para o formulário público (um endpoint público novo, que expõe data e
  local; o 6a e o `server.js` entram). Q7 em **D**: sem coluna `acquisition_event_id`, sem campo,
  sem bloco — só o cachê na linha do canal (o item volta a M). Q8 em **B**: o retorno do bloco usa
  o período, não "até hoje"; em **C**, sem bloco; em **D**, o bloco vira uma tela própria (rota,
  item de menu e `docs/02` a mais).

Dois detalhes de data que a tabela não diz *[acrescentado na conferência de 02/10]*:
~~`orcamento_history.created_at` é gravado em UTC e o Histórico de orçamentos filtra a coluna
crua; a contagem "orçamentos no período" segue o mesmo corte cru~~ *(14/10: sem contagem de
orçamentos)*. `expense_date` e `sale_date` são `Date`, sem fuso; o `start_at` da permuta é hora
de parede de São Paulo, sem fuso (como na DRE). E o BV somado é o BV **devido** do evento:
`_event_bv_total` não olha `bv_payment_status` — o único BV do espelho (N5) está `nao_pago`. No
cancelado, o devido é o que sobrou para o parceiro depois do cancelamento (o ramo acima).

**5. Endpoint novo** em `app/api/marketing_read.py` (módulo já importado em `app/api/__init__.py`):
`GET /api/marketing/desempenho/canais`. Só valida RBAC, resolve o período e serializa.

**6. Quem vê o quê — o corte de R$ no servidor** *(14/10, nona rodada — Q5 = B: "só o
Superadmin vê os valores em R$; o papel Marketing vê a aba com as contagens")*. Esconder na tela
não basta: o JSON chega ao navegador de quem tem o papel Marketing e se lê no DevTools.

- **Decisão na view, não no núcleo.** O núcleo devolve sempre tudo (é puro e não conhece
  usuário); a view decide `ve_dinheiro = gastos_ops.is_superadmin(current_user)`
  (`app/gastos/gastos_ops.py:60`, já existe) e passa o resultado do núcleo por um serializador
  `_payload_por_canal(resultado, ve_dinheiro)`.
- **Lista de permitidos, não de proibidos.** Sem dinheiro, o serializador **monta** cada linha a
  partir de uma lista fixa de chaves de contagem — `codigo`, `rotulo`, `formularios`, `eventos`,
  `clientes` —, e põe `null` em toda chave de dinheiro conhecida (`gasto`, `gasto_pendente`,
  `cache_permutas`, `bv`, `custo`, `faturamento`, `custo_por_cliente`), para o TypeScript ter o
  mesmo formato nos dois papéis. Assim, uma chave de dinheiro que alguém acrescente amanhã ao
  núcleo **não vaza** para o papel Marketing: ela só aparece no payload dele se for posta na lista
  de contagens. O mesmo vale para `avisos` (contagens passam: `eventos_sem_canal`,
  `formularios_sem_canal`, `gastos_sem_canal`, `bv_fora_do_canal_parceiro.eventos`,
  `informado_por`, `cancelados.eventos`; `bv_fora_do_canal_parceiro.valor`, `cancelados.retido`,
  `cancelados.bv` e o total de gasto pendente vão `null`) e para o bloco por permuta da Q8
  (passam data, tipo, local, clientes ligadas e vendas; `cache` e `faturamento` vão `null`).
- **O payload diz o que mandou.** Chave de topo `ve_dinheiro: bool`, para a tela decidir o que
  esconder sem adivinhar pelo `null` (que também aparece em `custo_por_cliente` sem cliente).
- **O que fica de fora até para contar**: o percentual "quanto do faturamento tem canal
  informado" é razão de dois valores em R$ e vai `null` sem dinheiro (premissa 36).
- **A outra aba não muda.** "Anúncios e posts" é a tela da 256 e segue mostrando ao papel Marketing
  o que mostra hoje, inclusive o gasto por campanha que as plataformas exportam (premissa 36).

**Bordas que o desenho não dizia** *(Crítica de completude, 02/10.)*

- **Hoje é o de São Paulo.** `_resolve_period(today)` recebe o dia de quem chama; a view passa
  `datetime.now(TZ_SP).date()`, como `financeiro_read.py:136-137`. O Render roda em UTC: com
  `date.today()`, "Este mês" viraria o mês seguinte às 21h do último dia.
- **O canal nunca derruba a rodada do auditor.** `_create_batch` lê o mapa com `.get()`:
  plataforma sem entrada em `MARKETING_PLATFORM_CANAL` cria o gasto **sem** a chave do canal
  (grava `NULL`; com a Q2 = A não há obrigatoriedade que a rodada possa violar). O mapa só tem
  códigos da constante, então o 400 de "Canal inválido" nunca nasce dele.
- **Rodada do auditor não desfaz canal trocado à mão**: em gasto pendente ela só reescreve o
  valor (`_update_or_freeze`, `desempenho_ops.py:670-677`). Dois `PATCH` no mesmo gasto: vale o
  último, como hoje; "ausente = manter" impede que uma aba velha apague o canal do outro.
- **Código fora da lista** (a constante mudou) num evento, resposta de formulário ou gasto: linha
  própria no fim da tabela, com o código cru como rótulo — nunca erro, nunca somado calado em "Sem
  canal informado"; a soma das linhas continua fechando com os totais. *(14/10: o
  `nao_perguntado` do 6a não existe — 6a-Q1 = A; e não há orçamento com canal — 6a-Q2.)*
- **Não há fechamento de mês.** A aba recalcula a cada abertura: trocar o canal de um evento,
  aprovar um gasto com data antiga, cancelar ou apagar um evento, escalar ou mudar o cachê de uma
  permuta passada, ligar uma cliente a uma permuta mudam meses passados (o
  retroativo do BV da D15 não existe mais — 3a-Q4 = A, segunda rodada de 06/10). Cancelar tira a
  venda e o BV cheio do mês da venda e põe o retido e o BV proporcional no mês do cancelamento. É
  o comportamento da DRE e do Dashboard Comercial (premissa 29).
- **Mesmo conjunto em tudo**: `avisos` e a data "Canal informado desde" saem dos mesmos eventos
  das linhas (sem satélite — o satélite pode guardar canal, seção 4.3 do 6a — e sem cancelado; o
  cancelado só entra pelo retido e pelo BV do ramo acima, e é contado à parte em
  `avisos.cancelados`).
  Evento com exclusão solicitada (224) conta até ser cancelado ou apagado, como no Dashboard
  Comercial; evento criado pelo sync do Google nasce sem canal e cai em "Sem canal informado"
  (quem o preenche é a Q7 do 6a — *14/10: B, lembrete só nos eventos criados depois da subida*).
  A permuta que veio do Google entra no cachê como na DRE, se tiver a caixinha marcada.
- **Migration**: o mapa plataforma → canal do `UPDATE` vai **literal** no arquivo (migration não
  importa `app.constants`, que muda depois dela). O `downgrade` derruba a coluna e, com ela, os
  canais digitados à mão — aceitável: não há outro dado nela. *(14/10.)* Com a Q7 fora da D, o
  `downgrade` derruba também `acquisition_event_id`, e com ela as ligações feitas à mão.
- **Constituição XIV: nada novo a travar** *(retomada, 02/10)*. Nenhuma variável de ambiente
  nova, nenhum link que sai, nenhuma escrita em serviço de fora: a aba só lê o banco, e o único
  efeito externo do item é o e-mail de "gasto novo" que `create_expense` já manda hoje
  (`gastos_ops.py:314-316`), travado pelo `_suppress_mail()` (seção 6, portões). O auditor de
  marketing seguir desligado em produção (dívida 21) não muda nada aqui.

### Contratos

**`GET /api/marketing/desempenho/canais?period=este_mes|mes_anterior|custom&start=YYYY-MM-DD&end=YYYY-MM-DD`**
— RBAC: `MARKETING` ou `SUPERADMIN` (o mesmo `require_marketing_access` da tela, função no início
da view); os demais recebem **403** `json_error("Sem permissão")`; sem sessão, 401 do
`api_login_required`. *(14/10, Q5 = B.)* Os dois papéis entram; o Superadmin recebe tudo, o
papel Marketing recebe as contagens e `null` em todo campo de dinheiro (Backend 6, "Quem vê o
quê"). Período resolvido pela mesma
`_resolve_period` do Dashboard Comercial (`app/financeiro/routes.py:155-178`), limitado a 366 dias
(400 acima disso — a checagem é nova, na view: `_resolve_period` não tem limite, não devolve
erro e, com `custom` de data inválida ou faltando, cai calado em "este mês"; com `end` antes de
`start`, troca os dois). Dinheiro em string decimal, como o resto da tela (`_q2`,
`desempenho_ops.py:781-782`).

*(Exemplo refeito em 14/10, nona rodada: sem `orcamentos`, com `formularios`, `cache_permutas`,
`ve_dinheiro` e o bloco `permutas` da Q8; payload do Superadmin.)*

```json
{
  "period": "este_mes", "period_label": "Este mês", "start": "2026-11-01", "end": "2026-11-30",
  "data_base": "venda", "ve_dinheiro": true,
  "canais": [
    {"codigo": "instagram_facebook", "rotulo": "Instagram ou Facebook",
     "formularios": 19, "gasto": "412.30", "gasto_pendente": "0.00", "cache_permutas": "0.00",
     "bv": "0.00", "custo": "412.30", "eventos": 6, "faturamento": "18400.00",
     "clientes": 6, "custo_por_cliente": "68.72"},
    {"codigo": "show_em_outra_festa", "rotulo": "Vi um show da Manto em outra festa",
     "formularios": 7, "gasto": "0.00", "gasto_pendente": "0.00", "cache_permutas": "2690.00",
     "bv": "0.00", "custo": "2690.00", "eventos": 2, "faturamento": "7400.00",
     "clientes": 2, "custo_por_cliente": "1345.00"},
    {"codigo": "indicacao_parceiro", "rotulo": "Indicação do buffet, espaço ou cerimonialista",
     "formularios": 4, "gasto": "0.00", "gasto_pendente": "0.00", "cache_permutas": "0.00",
     "bv": "827.80", "custo": "827.80", "eventos": 2, "faturamento": "9105.80",
     "clientes": 2, "custo_por_cliente": "413.90"},
    {"codigo": null, "rotulo": "Sem canal informado", "gasto": "1135.00", "…": "…"}
  ],
  "totais": {"formularios": 0, "gasto": "…", "gasto_pendente": "…", "cache_permutas": "…",
             "bv": "…", "custo": "…", "eventos": 0, "faturamento": "…", "clientes": 0,
             "custo_por_cliente": null, "faturamento_com_canal_pct": "…"},
  "avisos": {"eventos_sem_canal": 12, "formularios_sem_canal": 9, "gastos_sem_canal": 3,
             "bv_fora_do_canal_parceiro": {"eventos": 0, "valor": "0.00"},
             "informado_por": {"formulario": 0, "manual": 0},
             "cancelados": {"eventos": 0, "retido": "0.00", "bv": "0.00"}},
  "permutas": {
    "itens": [{"data": "2026-11-08", "tipo": "R&I", "local": "…", "cache": "1200.00",
               "clientes_ligadas": 3, "vendas": 1, "faturamento": "3700.00"}],
    "total": {"cache": "…", "clientes_ligadas": 0, "vendas": 0, "faturamento": "…"},
    "retorno_ate": "2026-11-30"
  }
}
```

Para o papel Marketing, o mesmo formato com `"ve_dinheiro": false` e `null` em `gasto`,
`gasto_pendente`, `cache_permutas`, `bv`, `custo`, `faturamento`, `custo_por_cliente`,
`faturamento_com_canal_pct`, `avisos.bv_fora_do_canal_parceiro.valor`, `avisos.cancelados.retido`
e `.bv`, e `permutas.itens[].cache`/`.faturamento` e os do `total` (Backend 6). O bloco `permutas`
existe só com a Q7 fora da D e a Q8 em A ou B (em B, `retorno_ate` vira o fim do período); a
chave `cache_permutas` existe em qualquer resposta da Q6 (em C, vai para a linha nova).

Os valores do exemplo são ilustrativos. *(06/10.)* `avisos.cancelados` é informativo: o retido já
está dentro de `faturamento` e o BV do cancelado dentro de `bv` das linhas (ramo do cancelado,
acima); antes do 1b vem com zeros. No TypeScript nasce opcional, como todo campo novo.
*(06/10, segunda rodada; 14/10: a 6a-Q8 = D tirou o "só com C ou D".)* Cada linha e os `totais`
têm `formularios` (inteiro) e `avisos` tem `formularios_sem_canal`. E
`avisos.cancelados` é contagem e soma, nunca lista: a aba não devolve id, título nem cliente de
evento cancelado (1c-Q4 — premissa 14). O bloco `permutas` também não devolve id, título nem
cliente: data, tipo e local (o título do evento pode trazer nome de cliente).

**`GET /api/gastos`** (alterado) — RBAC inalterado (logado; Financeiro/Superadmin veem todos, os
demais só os próprios). Cada gasto ganha `canal_aquisicao: string | null` (o código) e
`canal_aquisicao_rotulo: string | null`; o envelope ganha `canais: [{codigo, rotulo}]` (a lista
da constante, para o `<select>` — a mesma `canal_ops.canais()` que o 6a põe em
`/api/orcamento/opcoes`; lá cada item traz também `detalhe_rotulo`, que o gasto ignora, porque
gasto não tem campo de detalhe).

**`POST /api/gastos`** (alterado, multipart) — RBAC inalterado (qualquer usuário logado). Campo
novo `canal_aquisicao`; ignorado se a categoria não for Marketing; código inválido ⇒ 400 com
`fields: {canal_aquisicao: "Canal inválido"}` (a mesma chave e mensagem do 6a).

**`PATCH /api/gastos/<id>`** (alterado, JSON) — RBAC inalterado (`FINANCEIRO`/`SUPERADMIN`; os
demais 403). Campo novo `canal_aquisicao`, com a regra "ausente = manter" acima.

*(Crítica de completude, 02/10.)* **Vazio não é código inválido.** O `<select>` sem escolha manda
`canal_aquisicao=""` no multipart (o `request.form` devolve string vazia, não ausência); nos dois
verbos `""` vale o mesmo que `null` — "sem canal" — e não cai no 400 de "Canal inválido".
~~Com a Q2 em B ou C, `""` com a chave presente é o caso que o 400 de obrigatoriedade pega
(cenário 17);~~ com a Q2 = A *(14/10)*, grava `NULL`.

*(14/10, nona rodada — Q7 fora da D.)* **`PATCH /api/events/<id>/comercial`** (alterado, JSON) —
RBAC inalterado (`_can_create_event()`, `app/api/agenda_write.py:1114`, `:1123-1124`; satélite
409, `:1125-1130`). Chave nova `canal_evento_id: int | null`: ausente = não mexe; `null` =
desliga; inteiro = liga, com as validações de "O cachê das permutas" (400 com
`fields.canal_evento_id`). No cancelado, recusada como o canal (6a-Q9). A leitura do evento
(`data["venda"]`, `app/api/agenda_read.py:961-972`) ganha `canal_evento_id` e
`canal_evento_rotulo` (data · tipo · local), opcionais no TypeScript.

**`GET /api/events/permutas-recentes`** (novo, em `app/api/agenda_read.py`) — RBAC
`_can_create_event()`, o mesmo de quem grava a ligação (os demais 403; sem sessão 401). Devolve as
permutas e cortesias não canceladas com data nos últimos 12 meses (até hoje, São Paulo), sem
satélites: `[{id, data, tipo, local}]`, mais recente primeiro. Sem título nem cliente.

No TypeScript todo campo novo nasce opcional (`canal_aquisicao?: string | null`, `canais?: …`): com o
frontend novo e o backend velho o `<select>` simplesmente não aparece (lista ausente = não
renderiza), e a aba "Por canal" mostra o erro de carregamento da própria aba (404 do endpoint)
sem derrubar a outra.

### Frontend interno

**Gastos Extras (`GastosExtrasPage.tsx`, `lib/gastos.ts`).** No modal, logo abaixo de Categoria
(`:371-378`), um `<select>` "Canal" que só existe quando a categoria é "Marketing" e o servidor
mandou `canais` — *(14/10, Q2 = A)* opcional, nascendo em "Sem canal", sem asterisco. Na linha da tabela, o canal aparece junto da categoria ("Marketing · Google").
Gasto do auditor (com `marketing_batch`) mostra o canal como qualquer outro. Sem filtro novo.

**Desempenho (`MarketingDesempenhoPage.tsx`, `lib/marketing.ts`).** A página ganha duas abas
(`Tabs` do `@manto/ui`, já exportado em `packages/ui/src/index.ts:40`):

- **"Por canal"** (nova, a que abre primeiro): seletor de período próprio (Este mês · Mês anterior
  · Personalizado — três dos quatro valores de `PeriodFilter`, `lib/financeiro.ts:4`; o quarto,
  `30d`, não entra na aba, mas `_resolve_period` o aceita se vier na URL); números de topo
  *(refeitos em 14/10, nona rodada)*: gasto de marketing (Gastos Extras de Marketing **+** cachê
  das permutas, com os dois valores na dica — a linha "Custos de Marketing" da DRE agora é parte
  deste número, Q4), BV de parceiros (devido, pago ou não: a conta não olha
  `bv_payment_status`), faturamento com canal informado e quanto isso é do total, custo por
  cliente geral; a tabela Canal · Formulários · Gasto · Cachê de permutas · BV · Eventos ·
  Faturamento · Clientes · Custo por cliente, com a linha "Sem canal informado" e a de totais
  (~~Orçamentos~~ saiu — 6a-Q2); e os avisos em texto ("12 eventos e 9 formulários do período
  não têm canal", "R$ 2.500,00 em gastos de Marketing aguardam aprovação e não entraram", "N
  eventos com BV (R$ X) não estão marcados como indicação de parceiro" — Q3 —, "inclui R$ X
  retidos e R$ Y de BV de N cancelamento(s)" — só quando houver, depois do 1b —, e "Canal
  informado desde DD/MM/AAAA" — a data da venda mais antiga com canal, premissa 13). Enquanto
  nenhum evento, formulário ou gasto tiver canal, a aba explica isso em vez de mostrar uma
  tabela de zeros.
  *(06/10, segunda rodada.)* O aviso "Canal informado desde DD/MM/AAAA" ganha a frase "antes
  dessa data, os eventos não têm canal e o BV pago por fora do sistema não aparece" (3a-Q4 —
  premissa 32). ~~Com a 6a-Q8 em C ou D,~~ *(14/10: 6a-Q8 = D)* a coluna **Formulários** é a
  primeira depois do canal, com o aviso "N formulários do período não têm canal" (premissa 33).
  O aviso dos cancelamentos é texto com número, sem lista nem link de evento (1c-Q4 — premissa 14).
  *(14/10, nona rodada — Q8 = A, recomendado.)* Abaixo da tabela, o bloco **"Permutas e
  cortesias"**: uma linha por permuta do período (data, tipo, local, cachê, clientes ligadas,
  vendas e faturamento delas "até hoje"), com total e a frase "o retorno conta desde a data da
  permuta até hoje; o gasto conta no mês dela". Sem permuta no período, o bloco não aparece.
  *(14/10 — Q5 = B.)* Com `ve_dinheiro: false` (papel Marketing), somem os números de topo de R$,
  as colunas Gasto, Cachê de permutas, BV, Faturamento e Custo por cliente, o R$ dos avisos e o
  cachê e o faturamento do bloco de permutas; ficam Formulários, Eventos e Clientes e as
  contagens dos avisos. Nada de "R$ 0,00" no lugar.
- **"Anúncios e posts"**: tudo o que a tela mostra hoje, sem mexer — inclusive o estado vazio do
  auditor, que passa a valer **só para esta aba** (hoje ele esconde a página inteira,
  `MarketingDesempenhoPage.tsx:437`).

Hook novo `useDesempenhoPorCanal(params)` em `lib/marketing.ts`, com `keepPreviousData` como o
vizinho (`:488-494`).

**Aba Comercial do evento (`ComercialSection.tsx`)** *(14/10, nona rodada — Q7 = A, recomendado)*.
Logo abaixo do canal que o 6a põe ali, o campo "Viu a Manto em", que só aparece com o canal "Vi
um show da Manto em outra festa": o texto "Em qual festa?" que a cliente escreveu (quando houver)
e um `<select>` com as permutas de `GET /api/events/permutas-recentes` (hook novo, carregado só
quando o campo aparece). Vai no mesmo Salvar da aba, no corpo inteiro do `/comercial`, com a
chave `canal_evento_id`. No cancelado, só leitura (6a-Q9). Trocar o canal no formulário limpa a
escolha antes de salvar (o servidor também desliga). As mutações da aba Comercial passam a
invalidar a consulta da aba "Por canal" (a mesma regra de cache do bullet abaixo). Com a Q7 em
D, nada disso existe.

**O que "sem alteração interna" não cobre** *(Crítica de completude, 02/10.)*

- **O cabeçalho é da página, não do conteúdo.** Hoje a consulta da 256
  (`useMarketingDesempenho`, `MarketingDesempenhoPage.tsx:343`), o seletor de semanas (`:346`),
  o subtítulo "o que os exports da Meta e do Google dizem, semana a semana" e os estados de
  carregando/erro (`:398-427`) estão no corpo da página. Com as abas, o `PageHeader` fica só com
  o título; seletor, subtítulo, consulta, esqueleto e erro descem para dentro de cada aba (a de
  semanas na "Anúncios e posts", a de meses na "Por canal"); e a consulta antiga só dispara com a
  aba dela aberta (`enabled`). Sem isso, a aba nova abre com o seletor de semanas no topo, com
  o subtítulo errado e, se a consulta antiga falhar, com o "Não foi possível carregar o
  desempenho" por cima.
- **Cache entre telas.** O `QueryClient` compartilhado tem `staleTime` de 30 s e não refaz ao
  voltar o foco (`packages/api-client/src/queryClient.ts:39-40`); as mutações de Gastos Extras
  só invalidam `["gastos-extras"]` (`lib/gastos.ts:134-206`). Criar, editar, aprovar, rejeitar
  ou apagar gasto passa a invalidar também o prefixo `["marketing", "desempenho", "canais"]`,
  senão quem troca o canal de um gasto e volta à aba vê o número velho.
- ~~**O que a Q5 muda na tela, se sair do recomendado.** Em C ou D: o item do menu passa a
  incluir o papel e a aba "Anúncios e posts" some para quem não passa em
  `has_marketing_access`.~~ *(14/10: Q5 = B — o menu e a rota não mudam, `navigation.tsx:242`
  continua `MARKETING`/`SUPERADMIN`; quem esconde o R$ é o servidor, e a tela segue o
  `ve_dinheiro`, como no bullet "Por canal" acima.)*
- **Texto que passa a mentir:** a dica do menu, "Alcance, gasto por campanha, leads e rodadas do
  auditor" (`navigation.tsx:241`), ganha o "por canal".

### Portal e público

Nada. Nenhuma rota fora de `/api`, nada em `frontend/server.js`.

### Docs

`docs/01` (coluna `special_expenses.acquisition_channel`, endpoint novo, campos novos de
`/api/gastos`); `docs/02` (as duas telas: Gastos Extras e Desempenho, `:1198-1215`); `docs/03`
(entrada da feature); `docs/04` (a definição de cada número da aba — uma fonte só, a tabela
acima); `docs/05` (dívidas criadas: gasto recorrente sem categoria nem canal; o funil por
`utm_campaign` sem insumo; os três docstrings que citam `app/gastos/routes.py`).
*(14/10, nona rodada.)* Mais: `docs/01` ganha `calendar_events.acquisition_event_id`, a chave
`canal_evento_id` do `/comercial` e `GET /api/events/permutas-recentes`, e o corte de R$ por papel
do endpoint novo (Q5 = B); `docs/02` ganha o campo "Viu a Manto em" na aba Comercial; `docs/04`
diz que a linha "Custos de Marketing" da DRE é, na aba, o cachê de permutas do canal "Vi um show…"
(a mesma conta, outro recorte) e que só o Superadmin vê R$ na aba; `docs/05` registra a dívida
achada na Q4 — o cachê dos outros dias de uma permuta de vários dias não entra em linha nenhuma
da DRE (seção 2) — sem consertá-la aqui (a DRE não se toca).

*(Crítica de completude, 02/10.)* Onde e o que mais, nos mesmos cinco arquivos:

- **`docs/04`**: não tem seção de Marketing (só uma linha na tabela do §6, `:506`). A definição
  dos números da aba vai no §2 Financeiro, ao lado de "Invariantes que valem para todo relatório
  financeiro" (`:363-369`) — a aba é relatório de dinheiro e obedece às três primeiras (satélite
  nunca é linha, permuta gera custo e não receita, BV é repasse). E o §3 "Gastos — o modelo a
  copiar" mente: "`gastos_ops.py` (879) + `routes.py` (507)" e "o docstring documenta a dívida
  pendente (o re-export)" (`:376-378`) — o `routes.py` saiu no `e8e17f6`. O 6b reescreve esse
  parágrafo, já que acrescenta o canal ao modelo descrito ali.
- **`docs/05`**: além das dívidas criadas, **riscar** a linha "Re-export só para não quebrar
  import antigo" (`:212`) — quitada pela fase 3 da remoção do Jinja: nenhum `import` aponta mais
  para `app.gastos.routes` (os cinco chamadores importam de `gastos_ops`; conferido com `git grep`
  em `HEAD`).

### O que reusar (Princípio I)

- `vendas_ops.list_closed_sales` (`app/financeiro/vendas_ops.py:134-194`), `billable_sales`
  (`:238-246`) e `split_por_canal` (`:208-219`): é a definição de "venda fechada" do Dashboard
  Comercial — já tira cancelado, satélite de grupo, ensaio, permuta e Loja Virtual. A aba soma
  **os mesmos eventos** que aquele painel, e o verify cobra que os totais batam.
- `_event_bv_total` (`app/financeiro/comissoes_ops.py:623-633`): a única definição de "quanto é o
  BV do evento" — a mesma do CPV e da comissão.
- *(06/10)* Do 1b, quando estiver na `main`: `cancelados_do_periodo` (o retido do período, por
  `cancelled_at` — a mesma fonte das DREs e do Dashboard Comercial) e `bv_da_planilha` (o BV que
  sobrou ao parceiro no cancelado). Nomes do plano do 1b; reconferir contra o código antes do
  specify.
- `_resolve_period` (`app/financeiro/routes.py:155-178`), como `api_vendas_pipeline` já faz
  (`app/api/financeiro_read.py:137`).
- `require_marketing_access` (`app/api/marketing_read.py:31-35`).
- *(14/10, nona rodada.)* Para as permutas: `_is_permuta` (`app/financeiro/routes.py:125-126`),
  `_event_cost` e `_group_cost` (`app/financeiro/comissoes_ops.py:599-612`, `:615`) — a definição
  de "cachê do evento" da DRE e da comissão, nunca uma soma própria de `cache_value`. Para o corte
  de R$: `gastos_ops.is_superadmin` (`app/gastos/gastos_ops.py:60`). Para a ligação: o RBAC e o
  "ausente = não mexe" do `/comercial` (`_can_create_event()`), e o `EventLog` como o 6a o grava.
- `KpiTile` e `Bloco` da própria página (`MarketingDesempenhoPage.tsx:42-62`), `Table` do
  `@manto/ui`, `formatBRL` do `@manto/money`.

### O que NÃO fazer, e por quê

- **Não mexer na DRE** (`_compute_drg`, `financeiro_read.py`, `financeiro/routes.py`): o gasto de
  Marketing já está na linha "Gastos Extras" e o BV no CPV; a aba é um **recorte** do mesmo
  dinheiro, não um lançamento novo. Mexer ali é mexer nos dois gêmeos.
- **Não criar uma terceira definição de receita**: nada de `SELECT sum(sale_value)` próprio; é
  `list_closed_sales` (Q1 = A, *14/10*). ~~Com a Q1 em B ou C, a lista de eventos da DRE, que não
  é função, teria de ser extraída ou copiada.~~ *(14/10, Q4.)* A permuta precisa do **recorte de
  data** da lista da DRE (`financeiro_read.py:225-237`: data do evento, sem ensaio, sem
  cancelado), não da receita: o núcleo repete esse filtro de três condições só para achar as
  permutas — não é definição de receita (permuta não tem venda) — e o verify confere o total
  contra a linha `marketing` da DRE do mês (cenário 3).
- *(14/10)* **Não somar cachê de permuta por conta própria**: é `_event_cost`/`_group_cost`, que
  já tiram a vaga de presença do técnico (feature 239). E não pôr o cachê da permuta no
  `faturamento`, nem contar a permuta como evento ou cliente: permuta não tem venda (invariante do
  `docs/04`, "permuta gera custo e não receita").
- *(06/10)* **Não criar uma segunda definição do BV**: a aba não calcula o BV como % do
  faturamento (a 3a grava o BV já proporcional ao valor final — 3a-Q1 = B), nem o BV do cancelado a
  partir da venda ou do retido (o 1b grava o proporcional — 1b-Q2; "nenhum lugar recalcula
  comissão, BV ou imposto do cancelado a partir da venda" é invariante do 1b). Lê os dois.
- **Não ratear** o gasto "sem canal" entre os canais, nem dividir um gasto entre dois canais: um
  gasto, um canal (ou nenhum).
- **Não inferir canal do passado** (pelo `Client.source`, pelo BV, por cliente recorrente): o que
  não tem canal fica em "Sem canal informado". Inferência, se houver, é regra do 6a.
- **Não apagar nem reescrever o funil por `utm_campaign`** da 256: fica na aba "Anúncios e posts"
  como está. A D8 diz que o Kommo segue em uso, sem origem; o funil continua vazio até alguém
  preencher utm lá.
- **Não trocar a detecção de gasto manual do auditor** (por texto) pelo canal: é outra feature.
- **Não dar canal ao gasto recorrente** (`recurring_expenses` não tem nem categoria — N4).

## 5. Arquivos a tocar

**Backend**

- `migrations/versions/<rev>_gasto_extra_canal.py` (novo) — a coluna
  `special_expenses.acquisition_channel` e o carimbo nos gastos do auditor. `down_revision` = a
  cabeça da `main` no dia do merge (hoje `a7c3e91f4d28`, a da 303; o 6a e outros itens vão
  empilhar antes — seção 9).
- `app/models.py` — `SpecialExpense.acquisition_channel` (`:1053-1162`).
- `app/constants.py` — `MARKETING_PLATFORM_CANAL` ao lado de `MARKETING_AD_PLATFORMS` (`:547`). A
  lista de canais (`CANAIS_AQUISICAO`) e `app/marketing/canal_ops.py` são do 6a: aqui só se leem.
- `app/gastos/gastos_ops.py` — validação, criação e edição com o canal (`:194-253`, `:256-318`,
  `:381-442`).
- `app/api/gastos_read.py` — `canal_aquisicao` e `canal_aquisicao_rotulo` em `_expense_dict`
  (`:31-57`) e `canais` na lista (`:60-74`).
- `app/api/gastos_write.py` — ler `canal_aquisicao` do multipart (`:59-70`) e do JSON, com
  "ausente = manter" (`:127-137`).
- `app/marketing/desempenho_ops.py` — o canal em `_create_batch` (`:635-667`). Nada mais.
- `app/marketing/desempenho_canal_ops.py` (novo) — `desempenho_por_canal`; *(14/10)*
  `cache_de_permutas` e `retorno_das_permutas`.
- `app/api/marketing_read.py` — o endpoint `GET /api/marketing/desempenho/canais`, com o
  serializador que corta o R$ por papel (*14/10*, Q5 = B).
- *(14/10, nona rodada — só com a Q7 fora da D.)* A mesma migration ganha
  `calendar_events.acquisition_event_id`; `app/models.py` também o `CalendarEvent` (`:322`, ao
  lado de `group_leader_id`, a outra FK para a própria tabela);
  `app/calendar/event_ops.py` — validar e gravar a ligação em `update_event_comercial`
  (`:1120-1139`) e o `EventLog`; `app/api/agenda_write.py` — ler `canal_evento_id`
  (`:1135-1150`); `app/api/agenda_read.py` — a ligação no `data["venda"]` (`:961-972`) e o
  endpoint `GET /api/events/permutas-recentes`; `app/calendar/routes.py` — desligar as clientes
  em `_clear_event_side_tables` (`:263`, ao lado de `:293`). São **+4 arquivos de backend**
  (13 ao todo; a migration e o `models.py` já estavam na conta). Com a Q7 em D, nenhum deles.

**Frontend interno**

- `frontend/apps/internal/src/lib/gastos.ts` — tipos (`GastoExtra`, `GastosExtrasResponse`,
  entradas de criar/editar) com os campos opcionais.
- `frontend/apps/internal/src/pages/GastosExtrasPage.tsx` — `<select>` de canal no modal, canal na
  linha.
- `frontend/apps/internal/src/lib/marketing.ts` — tipos e hook `useDesempenhoPorCanal`.
- `frontend/apps/internal/src/pages/MarketingDesempenhoPage.tsx` — as duas abas; o conteúdo atual
  vira a aba "Anúncios e posts" sem alteração interna.
- `frontend/apps/internal/src/components/marketing/DesempenhoPorCanal.tsx` (novo) — a aba nova,
  para a página não passar de 442 para ~700 linhas.
- *(Crítica de completude, 02/10.)* `frontend/apps/internal/src/lib/navigation.tsx` — a dica do
  item Desempenho (`:241`); ~~e, se a Q5 for C ou D, o `isVisible` (`:242`)~~ *(14/10: Q5 = B, o
  `isVisible` não muda)*. No `lib/gastos.ts`, além dos tipos, as seis mutações (`:134-206`)
  passam a invalidar a consulta da aba "Por canal". Com isso o frontend interno vai a **6
  arquivos** (1 novo).
- *(14/10, nona rodada — só com a Q7 fora da D.)*
  `frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx` — o campo "Viu a
  Manto em" (perto de `:240`, onde fica a caixinha de cortesia) e a chave no corpo do Salvar; e o
  arquivo de tipos/hooks do evento (o mesmo em que o 6a põe o canal) — o tipo da venda com
  `canal_evento_id` e o hook de `permutas-recentes`. **+2**, frontend interno a **8 arquivos**.
  O `DesempenhoPorCanal.tsx` ganha o bloco "Permutas e cortesias" e o corte por `ve_dinheiro`
  (mesmo arquivo).

**Portal / público** — nenhum.

**Docs** — `docs/01_SISTEMA_E_BANCO.md`, `docs/02_MAPA_DE_PAGINAS_E_UX.md` (`:1198-1215` e a
entrada de Gastos Extras), `docs/03_HISTORICO_MUTACOES.md`, `docs/04_GUIA_DE_DOMINIOS.md`,
`docs/05_DIVIDA_TECNICA.md`.

**Skill versionada** *[acrescentado na retomada da conferência, 02/10]* —
`.claude/skills/financeiro/SKILL.md` (`:70-72`): a lista de colunas de `special_expenses` que o
analista financeiro consulta ganha `acquisition_channel`; sem isso, "quanto gastamos com Google?"
continua sendo respondido pela descrição. Uma linha; não entra na conta dos 5 docs.

**Specs / scripts** — `specs/NNN-…/` inteiro pela esteira (spec, plan, tasks, checklists) e
`verify_NNN.py`. Nenhum script de produção.

**Não se toca** — `app/financeiro/routes.py`, `app/financeiro/comissoes_ops.py`,
`app/financeiro/vendas_ops.py`, `app/api/financeiro_read.py` (só leitura das funções deles),
`app/calendar/*` (só leitura de `cancel_ops`, depois do 1b: o retido e o BV do cancelado — 06/10;
*14/10: salvo `event_ops.py` e `routes.py`, acima, se a Q7 não for D*),
`frontend/server.js`, `scripts/marketing/*` (o relatório semanal por e-mail), o formulário público
(o detalhe "Em qual festa?" da Q7 = A é do 6a).

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local`, com `DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development` e `MANTO_SEM_THREADS=1`; login só por `POST /api/auth/login`; requisições
fora de `app.app_context()`. Os números de referência abaixo são do espelho de 30/09 e se
recalculam no próprio verify (nada de literal colado no script).

**Leitura**

1. `GET /api/marketing/desempenho/canais?period=custom&start=2026-09-01&end=2026-09-30` como
   Superadmin: 200; uma linha por canal da constante, na ordem dela, mais "Sem canal informado" e
   `totais`; soma das linhas = `totais` em formulários, gasto, pendente, cachê de permutas, BV,
   custo, eventos e faturamento (`clientes` do total é a contagem de distintos;
   `custo_por_cliente` é razão) *(14/10: ~~orçamentos~~ → formulários; cachê de permutas
   novo)*; `ve_dinheiro: true`.
2. **Bate com o Dashboard Comercial**: `totais.eventos` e `totais.faturamento` de setembro iguais a
   `build_kpis(split_por_canal(list_closed_sales(…))[0], …)` — no espelho, 58 vendas e
   R$ 453.490,40 (Q1 = A, mês da venda — *14/10*). *(06/10.)* Depois do 1b, o "total vendido" do Dashboard Comercial inclui o
   retido do mês (`build_kpis(…, cancelados=…)`): a conferência passa a ser `totais.faturamento`
   = total vendido com o retido, e `totais.eventos` = só venda viva, como lá.
3. **Gasto bate com Gastos Extras**: soma de `gasto` das linhas = soma dos `special_expenses` de
   categoria Marketing aprovados no período (setembro: R$ 1.135,00); `gasto_pendente` = R$ 2.500,00;
   o pendente não entra em `custo`. *(14/10, Q4 com a Q6 em A.)* **Cachê de permutas bate com a
   DRE**: `cache_permutas` da linha "Vi um show da Manto em outra festa" = `dre.total.marketing`
   de `GET /api/financeiro/dashboard` do mesmo mês (o total, realizado + projetado:
   `financeiro_read.py:264`; setembro: R$ 4.510,00 — N11), e zero em todas as
   outras linhas; `custo` da linha = gasto aprovado dela + cachê + BV. (Bate enquanto não houver
   permuta com satélite — premissa 34; o cenário 30 cobre a diferença.)
4. **BV**: em julho (a venda do evento 403 foi fechada em 02/07), `bv` da linha do canal parceiro =
   `_event_bv_total` do evento = R$ 827,80, e é zero em todas as outras linhas. (Q3 = A, *14/10*:
   o evento 403 não tem canal; o BV vai para a linha do parceiro, a venda dele fica em "Sem canal
   informado", e ele aparece em `avisos.bv_fora_do_canal_parceiro` — 1 evento, R$ 827,80.)
   *(06/10.)* **BV lido, nunca recalculado**: a soma da coluna `bv` de cada mês = soma de
   `_event_bv_total` das vendas vivas do mês (mais o BV do cancelado, cenário 27) — o verify não
   compara com `sale_value × %`. Com a 3a-Q1 = B o BV gravado já é o proporcional ao valor final;
   refazer a conta na aba seria uma segunda definição do BV. Mutação: trocar por SQL o
   `amount_brl` do BV de um evento do período e reler — o `bv` da linha muda exatamente nessa
   diferença (e volta ao desfazer, conferido por conexão separada).
   *(06/10, segunda rodada — 3a-Q4 = A.)* Nenhum BV do passado entra depois: o verify não espera
   BV novo em mês fechado — julho continua só com o do 403, e o aviso "Canal informado desde"
   traz a frase do BV pago por fora (premissa 32).
5. Antes de existir qualquer canal: todos os eventos e formulários em "Sem canal informado"
   (menos o cachê de permutas, que vai sempre para "Vi um show…"), `custo_por_cliente` `null`
   onde não há cliente — sem divisão por zero.
6. ~~Orçamentos: `totais.orcamentos` = `count(*)` de `orcamento_history` no período (setembro:
   464).~~ *(14/10, 6a-Q2: a aba não conta orçamentos.)* No lugar: nenhuma chave `orcamentos` nem
   `orcamentos_sem_canal` no payload, e `informado_por` sem `orcamento`.

**Escrita** (cada uma conferida por conexão separada — hotfix 257)

7. `POST /api/gastos` com categoria Marketing e `canal_aquisicao=google`: a linha gravada tem
   `acquisition_channel='google'`; a resposta traz `canal_aquisicao` e `canal_aquisicao_rotulo`.
8. `POST` com categoria Figurino e `canal_aquisicao=google`: grava `acquisition_channel IS NULL`.
9. `PATCH` trocando o canal de um gasto aprovado: muda e marca `approved_with_edits`; `PATCH`
   **sem** a chave `canal_aquisicao`: o canal continua o mesmo; com `canal_aquisicao: null`:
   limpa; trocando a categoria para Outros: limpa.
10. Aprovar o gasto do cenário 7 e reler o cenário 1: o `gasto` do canal Google sobe exatamente o
    valor lançado; apagá-lo devolve ao valor anterior. (Gasto aprovado **não se rejeita**:
    `reject_expense` só aceita pendente e a API devolve 409 — `gastos_ops.py:333-336`,
    `gastos_write.py:110-111`. Rejeitar se testa num gasto pendente: sai de `gasto_pendente`.)
11. Auditor: uma rodada `mode=local` com uma linha de campanha "Google Ads" (o molde é o
    `cen_04_reembolso` do `specs/256-auditor-marketing/verify_256.py`) cria o gasto do mês com
    `acquisition_channel='google'`; com "Meta Ads", `instagram_facebook`.
12. Evento do espelho com venda em setembro recebe canal pelo caminho do 6a
    (`PATCH /api/events/<id>/comercial` com `canal_aquisicao`): a venda dele sai de "Sem canal
    informado" e entra na linha do canal, com o cliente contado uma vez mesmo havendo dois eventos
    do mesmo contratante no período; `avisos.informado_por.manual` sobe 1. O verify devolve o
    evento ao estado anterior (`canal_aquisicao: null`).
    *(Crítica de completude, 02/10.)* **O corpo desse `PATCH` tem de ser o bloco comercial
    inteiro do evento, relido antes, mais a chave do canal.** A regra "ausente = não mexe" do 6a
    vale só para `canal_aquisicao`: os outros onze campos o `/comercial` regrava a partir do corpo
    (`app/api/agenda_write.py:1135-1150`; `update_event_comercial`,
    `app/calendar/event_ops.py:1120-1139`) — um corpo só com o canal zeraria `sale_value`,
    vendedor, nota e pagamento de uma venda real do espelho e recalcularia a comissão dela
    (`sincronizar_comissao`, `:1142-1143`). O verify escolhe evento principal (satélite devolve
    409) sem comissão paga, guarda as colunas da venda e a linha de comissão antes, e confere por
    conexão separada que estão idênticas depois; cada gravação deixa também uma linha "Editou os
    valores comerciais" no `EventLog` (`:1145-1151`), que entra na limpeza. O `/comercial` não
    fala com o Google (conferido: só banco).

**Deve falhar**

13. `GET …/desempenho/canais` como `FIGURINO` e como `COMERCIAL`: 403 *(14/10, Q5 = B)*; sem
    sessão: 401.
14. `PATCH /api/gastos/<id>` com `canal_aquisicao` por usuário sem Financeiro/Superadmin: 403, e
    a linha não muda (conexão separada).
15. `POST /api/gastos` com `canal_aquisicao=inventado`: 400 com `fields.canal_aquisicao`, nenhuma
    linha criada.
16. Período `custom` com mais de 366 dias: 400.
17. ~~Se a Q2 for B ou C: `POST` de Marketing com a chave vazia: 400.~~ *(14/10, Q2 = A — vira
    cenário de escrita, não "deve falhar".)* `POST` de Marketing com `canal_aquisicao=""` e
    **sem** a chave: os dois criam, com `acquisition_channel IS NULL`, e o gasto aparece em "Sem
    canal informado" depois de aprovado.

**Regressão**

18. `GET /api/marketing/desempenho?weeks=12`: mesmas chaves de hoje; `empty` continua `true` no
    espelho sem rodadas.
19. DRE intacta: `GET /api/financeiro/dashboard` de um mês fechado (setembro) devolve `dre.total`
    idêntico antes e depois dos cenários de escrita desfeitos. `_compute_drg` chamado direto
    **não** cobre o gêmeo Jinja: ele é uma função só, usada pelas duas views, e recebe
    `gastos_extras` já somado (`app/financeiro/routes.py:205`, `:235`); o que é gêmeo é a soma
    feita no corpo de cada view (`routes.py:294-301` × `financeiro_read.py:243-250`). O gêmeo se
    confere recalculando no verify a mesma soma (aprovados pela `expense_date` do mês) e
    comparando com `dre.total.gastos_extras` da API — ou com um `GET /financeiro/` direto no
    Flask, que ainda está registrado.
20. `GET /api/gastos`: todas as chaves antigas presentes; `marketing_batch` como antes.
21. Planilha de Pagamentos de setembro: mesma quantidade de itens e mesmo total.

**Acrescentados** *(Crítica de completude, 02/10.)*

22. `GET …/desempenho/canais` como `MARKETING` (sem Superadmin): 200, mesmas chaves do cenário 1 —
    o cenário 1 só prova o Superadmin, e o papel dono da tela ficava sem prova positiva.
    *(14/10, Q5 = B — "deve falhar" de vazamento.)* `ve_dinheiro: false`; `formularios`,
    `eventos` e `clientes` **iguais** aos do Superadmin no mesmo período; e uma busca recursiva
    no JSON inteiro não acha **nenhum** valor de dinheiro: toda chave da lista de dinheiro (Backend
    6) é `null`, e nenhuma string do payload casa com `^-?\d+\.\d{2}$`. Mutação: acrescentar no
    núcleo, só no verify (monkeypatch), uma chave nova de dinheiro numa linha — o payload do
    Marketing continua sem ela (prova da lista de permitidos).
23. **Deve falhar**, os papéis que faltavam: `FINANCEIRO` *(14/10: sem exceção, Q5 = B)*, `CASTING` e
    `ARTISTA_3D` → 403; sessão do portal (`session["talent_id"]`, que não é `flask_login` —
    `app/api/portal_auth.py:93`) → 401 no endpoint novo e em `GET`/`POST /api/gastos`.
24. Período sem nada (um mês futuro): 200, todas as linhas presentes com zero,
    `custo_por_cliente` `null` em todas e no total.
25. Auditor × edição à mão: depois do cenário 11, `PATCH` trocando o canal do gasto pendente do
    lote e uma segunda rodada com outro total → o valor muda e o canal escolhido à mão **fica**
    (`_update_or_freeze` só escreve `amount`, `desempenho_ops.py:670-677`).
26. *(Crítica de completude, 02/10 — retomada.)* **Recortes herdados, com estado fabricado e
    desfeito.** Nenhum desses estados existe no espelho (contado hoje: 0 eventos marcados "sumiu
    do Google", 0 com exclusão pedida, 0 cancelados com venda; 22 satélites em 7 grupos, nenhum
    com valor), então o cenário 2 sozinho não os exercita. Num evento com venda em setembro, por
    SQL direto e um de cada vez (o `verify_303.py:1202` grava a marca da 303 do mesmo jeito):
    (a) `google_missing_since` preenchido → continua na aba e no Dashboard Comercial (D18);
    (b) `deletion_requested_at` preenchido → continua; (c) `cancelled_at` preenchido → sai das
    linhas, dos `avisos` e do "Canal informado desde", e sai igual do Dashboard Comercial (depois
    do 1b, o cancelamento de verdade, com retido e BV, é o cenário 27; o `cancelled_at` por SQL
    sem a linha do 1b é o cancelado `legado`, que entra com o que o 1b der a ele — BV só o já
    pago). E (d) um satélite de grupo com `acquisition_channel`
    gravado por SQL (o `/comercial` devolve 409 em satélite) → linhas, avisos e "Canal informado
    desde" não mudam. Cada coluna volta ao valor de antes, conferido por conexão separada; com
    `MANTO_SEM_THREADS=1` nenhum ciclo do sync reage à marca no meio do cenário.
27. *(Respostas de 06/10 — 1b-Q2.)* **BV e retido do cancelado** (roda com o 1b na `main`, que é
    a ordem da seção 9). Molde: o cenário 2 do verify do 1b, com o exemplo dele — venda 2.000, BV
    200, pago 1.000, devolvidos 600 → retido 400 —, cancelado pelo caminho do 1b (com o dublê do
    `delete_event` e a trava de e-mail que aquele verify herda da 303), num evento com canal
    gravado. Prova: (a) no mês do cancelamento, a linha do canal do evento ganha +400 de
    faturamento e **não** ganha evento nem cliente; o `bv` ganha **40** (= 200 × 400 ÷ 2.000, o que
    o 1b gravou), e não 200, na linha do canal parceiro, qualquer que seja o canal do evento (Q3 =
    A, *14/10*); `avisos.cancelados` = 1 / 400 / 40; (b) no
    mês da venda original, a venda e o BV de 200 somem; (c) variante "Tudo" devolvido: faturamento
    +0 e BV 0 em todos os meses; (d) variante com o BV já pago ao parceiro antes do cancelamento: o
    `bv` é o pago (200), como a Planilha (regra do 1b de 02/10; muda se a revisão do 1b mudar —
    seção 9); (e) a soma das linhas continua batendo com `totais`, e o
    `totais.faturamento` com o total vendido do Dashboard Comercial do mês (cenário 2). O verify
    apaga o que o cancelamento criou — o evento (as linhas do 1b vão junto: a relação dele é
    `cascade`), a devolução em Gastos Extras e as linhas de comissão —, como a limpeza do verify do
    1b, e confere por conexão separada que nada ficou.
28. *(06/10, segunda rodada; 14/10: a 6a-Q8 = D tirou o "só com C ou D".)* **Formulários por
    canal.** Num mês do
    verify, `totais.formularios` = contagem por SQL das respostas com `created_at` no mês (corte
    de São Paulo convertido para UTC) sem as encerradas como "Repetido", "Preenchido errado" ou
    "Teste"; cada linha = a mesma contagem por `form_responses.acquisition_channel`. Uma resposta
    do verify com canal X e **sem evento** sobe exatamente 1 na linha X; encerrada como
    "Repetido", sai; gravada às 23h30 de São Paulo do último dia do mês, conta nesse mês, não no
    seguinte. Limpeza e telefone livre: os do envio público do verify do 6a.
29. *(06/10, segunda rodada — 1c-Q4.)* **Cancelado só em número.** No payload do cenário 27,
    nenhuma chave traz id, título ou cliente do evento cancelado (busca recursiva pelo id e pelo
    título): só `avisos.cancelados`, com contagem e somas, e o dinheiro dentro das linhas.

*(14/10, nona rodada — Q4 e Q6 a Q8, escritos com as três no recomendado; o 31 a 34 só existem
com a Q7 fora da D.)*

30. **Permuta de vários dias.** O espelho não tem permuta com satélite (N11) e fabricar um grupo
    com elenco pede `EventRole` (CLAUDE.md §4: nunca com `character_name` inventado). Então o
    cenário chama `cache_de_permutas` sobre objetos em memória, sem gravar: uma permuta com uma
    vaga escalada e um satélite com outra → o cachê é a soma das duas (premissa 34), e a conta da
    linha `marketing` de `_compute_drg` sobre os mesmos objetos dá só a primeira — a diferença é a
    dívida registrada no `docs/05`, não erro da aba.
31. **Ligação "viu a Manto em" (escrita).** Num evento com venda do espelho, sem comissão paga,
    pelo `PATCH …/comercial` com o bloco comercial inteiro relido (as cautelas do cenário 12):
    canal `show_em_outra_festa` + `canal_evento_id` de uma permuta → grava, `EventLog` com a
    linha "Viu a Manto em", e a venda sobe 1 em `clientes_ligadas`/`vendas` da permuta no bloco
    `permutas` (se a venda estiver na janela "da permuta até hoje"); chave ausente no corpo →
    não mexe; `null` → desliga; trocar o canal para outro → a ligação some sozinha. Tudo
    conferido por conexão separada e desfeito.
32. **Deve falhar — ligação.** `canal_evento_id` apontando para (a) evento que não é permuta, (b)
    permuta cancelada, (c) o próprio evento, (d) id que não existe, ou (e) com o canal do evento
    diferente de "Vi um show…": 400 com `fields.canal_evento_id`, nada gravado. Em satélite: 409.
    No evento cancelado (com o 1b na `main`): recusado como o canal (6a-Q9). Por usuário sem
    `_can_create_event()`: 403. `GET /api/events/permutas-recentes` sem o papel: 403; sem sessão:
    401; com o papel: só permutas não canceladas, dos últimos 12 meses, sem satélite, e nenhuma
    chave de título ou cliente.
33. **Retorno "até hoje" (Q8 = A).** Permuta de agosto com uma cliente ligada cuja venda é de
    setembro: na aba de **agosto**, o bloco mostra a permuta com a venda de setembro (retorno até
    hoje) e a linha do canal de agosto **não** ganha a venda; na aba de setembro, a venda está na
    linha do canal e a permuta não aparece no bloco (o cachê é de agosto). Venda **anterior** à
    data da permuta não conta no retorno dela.
34. **Apagar a permuta.** Com uma cliente ligada a ela, apagar a permuta pelo caminho do sistema
    (com o dublê do `delete_event` do molde do 1b): o `DELETE` não para na FK, a cliente fica com
    `acquisition_event_id IS NULL` e com o canal e o texto como estavam (conexão separada).
35. **Corte de R$ em todo o payload novo.** O cenário 22 repetido com o bloco `permutas`
    preenchido (depois do 31): para o papel Marketing, `cache` e `faturamento` de cada item e do
    total `null`; `clientes_ligadas` e `vendas` iguais aos do Superadmin.

*(06/10.)* O cenário 27 cria um evento: a seção 6 do 1b é quem diz como criar e apagar evento
sem tocar o Google nem o elenco (nunca `EventRole` com `character_name` inventado — CLAUDE.md §4);
o 6b copia aquele molde, não inventa outro.

Usuários do verify: hoje não há nenhum `MARKETING` nem `FINANCEIRO` ativo (N10). O verify cria os
seus com prefixo (o `_cria_usuario` do `verify_256.py:110`, usado em `:522`) e os apaga no fim —
papéis primeiro, depois o usuário.

**Limpeza.** O verify apaga os gastos, o lote, a rodada e o comprovante de teste que criou
(`DELETE /api/gastos/<id>` como Superadmin + limpeza das tabelas do auditor, como o `limpar()` do
`verify_256.py`). O cenário 12 deixa mais um rastro *[acrescentado na retomada da conferência,
02/10]*: pelo desenho do 6a, cada troca de canal grava uma linha no `EventLog` do evento ("Canal:
X → Y") e passa `acquisition_informed_by` a `manual` (seção 4.3 do 6a); devolver
`canal_aquisicao: null` não apaga a linha do log — grava outra. O verify guarda as três colunas
`acquisition_*` antes, confere por conexão separada que voltaram ao que eram e apaga as linhas de
`EventLog` que criou. *(14/10.)* Os cenários 31 e 34 também: guardam `acquisition_event_id`
(quatro colunas `acquisition_*`), devolvem e apagam as linhas "Viu a Manto em" do `EventLog`.

**Portões além do verify**

- `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados; `ruff format` só em
  `desempenho_canal_ops.py` e na migration.
- **E-mail real travado**: `create_expense` dispara `send_new_expense_alert_email` a todo
  Financeiro/Superadmin ativo (`app/gastos/gastos_ops.py:314-316`). Quem cala o envio **não é**
  o `FLASK_ENV=development` (esse só segura as threads de fundo): é `MAIL_SUPPRESS_SEND`, que
  `_suppress_mail()` liga quando o `DATABASE_URL` aponta para `localhost`/`127.0.0.1` e ninguém
  pôs `MAIL_ALLOW_LOCAL_SEND=true` (`app/config.py:100-118`, `:253`; o envio confere a
  flag em `app/email_service.py:968`). Os cenários 7, 8 e 11 só rodam contra o `manto_local`; por garantia, o verify define `MAIL_SUPPRESS_SEND=true` antes do
  `create_app()` e aborta se `app.config["MAIL_SUPPRESS_SEND"]` não for `True`.
- **Token do auditor no processo do verify**: o cenário 11 chama
  `POST /api/marketing-agent/<token>/run`, que responde 404 sem `MARKETING_AGENT_TOKEN` no
  ambiente. O `verify_256.py` (`:52-55`) lê o token de `.marketing-agent-token`; o verify novo faz
  o mesmo, ou chama `desempenho_ops.ingest_run` direto.
- **Tela aberta** (skill `manto-conferir-tela`): modal de Gastos Extras com categoria Marketing
  (o `<select>` aparece) e com Figurino (some); a Desempenho nas duas abas, com o auditor sem
  rodadas (a aba "Por canal" tem de aparecer mesmo assim) e a 375 px (a 256 prometeu a tela legível
  no celular: a tabela rola dentro do bloco). *(14/10.)* A aba "Por canal" aberta duas vezes:
  como Superadmin e como um usuário só `MARKETING` (sem nenhum "R$" na tela, nem "R$ 0,00"); o
  bloco "Permutas e cortesias"; e a aba Comercial de um evento com o canal "Vi um show…" (o campo
  "Viu a Manto em" aparece) e com outro canal (some).
- Migration: `flask db upgrade` e `downgrade` numa cópia descartável do espelho, e
  `python scripts/validar_startcommand.py` — a migration roda no `startCommand`. *(14/10.)* Com a
  FK nova para a própria `calendar_events`, o `downgrade` derruba a FK antes da coluna.

## 7. Dúvidas de implementação (para o dono responder)

Cinco decisões de negócio, da que mais muda os números para a que menos muda. Nenhuma reabre a
D8, a D9 ou a D2; todas mudam o que a tela mostra ou o que se exige de quem lança o gasto. Cinco
dúvidas do 6a também mudam esta tela (se a equipe é obrigada a informar o canal — ~~a resposta "Não
perguntei" vira linha própria~~ _(14/10: 6a-Q1 = A, sem "Não perguntei")_ —, BV puxa o canal parceiro, orçamento EducaManto, eventos que já
estão na agenda e — desde a segunda rodada de 06/10 — se a aba conta formulários por canal,
6a-Q8) — são perguntadas lá, não se repetem aqui (seção 9).

*(06/10.)* Nenhuma das cinco foi respondida. Duas respostas de outros planos mudaram a base de
duas delas, e o texto foi reescrito sem mudar a numeração: a Q1 (o BV do evento cancelado, que
agora é proporcional ao retido — 1b-Q2) e a Q3 (o BV acompanha o valor final — 3a-Q1 —, e o BV do
passado ficou na 3a-Q4, então sem resposta; respondida na segunda rodada, abaixo).

*(06/10, segunda rodada.)* Ainda nenhuma respondida. A 3a-Q4 = A ("não mexer no passado") mudou
de novo a base da **Q3** — os eventos que já estão no banco não ganham BV —, reescrita sem mudar
a numeração. Nenhuma pergunta nova aqui: a dos formulários por canal nasceu da 1d-Q2 e mora no 6a
(Q8), com o desenho condicional nesta seção 4 e a premissa 33.

*(14/10, nona rodada.)* As cinco respondidas (Q1 = A, Q2 = A, Q3 = A, Q4 = entra, como canal,
Q5 = B), e as do 6a que mudam esta tela também (6a-Q1 = A com o canal vindo do formulário,
6a-Q2 = a calculadora não pergunta, 6a-Q3 = B, 6a-Q5 = A, 6a-Q7 = B, 6a-Q8 = D). A Q4 abriu
três perguntas novas, **Q6 a Q8** (em que linha entra o cachê da permuta, como a cliente aponta
a festa em que viu a Manto, e o que a aba mostra de cada permuta). Oito ao todo, três abertas.

### Q1 — Os eventos e o faturamento de cada canal contam no mês em que a venda foi fechada ou no mês da festa?

**Por que importa:** 69% das vendas têm a festa num mês diferente do da venda, em média 53 dias
depois (N7); a mesma venda muda de mês conforme a resposta, e é esse número que fica ao lado do
gasto do mês — é dele que sai o custo por cliente. _(Acrescentado em 13/10.)_ Na 1b-Q13 você
disse que "a data importante para a comissão segue sendo a data de venda, não a data de
realização do evento" — é a regra da comissão; esta pergunta é sobre a aba de marketing, e aquela
resposta não a decide.

**Recomendado:** Opção A — o gasto de setembro se compara com o que foi vendido em setembro, não
com as festas de setembro que foram vendidas em julho; é a mesma conta do Dashboard Comercial e
da tela de Comissões, então os totais batem com telas que a equipe já usa; e é a opção mais
barata: a conta "por mês da festa" hoje só existe dentro da DRE, e usá-la aqui obriga a mexer na
DRE.

| Opção | Descrição |
|---|---|
| A | **Mês da venda** (data da venda; se não foi preenchida, a data da festa). Os totais da aba batem com o Dashboard Comercial. |
| B | **Mês da festa.** Os totais batem com a DRE; o gasto do mês fica ao lado de festas vendidas, em média, dois meses antes. A feature cresce: passa a mexer na conta da DRE. |
| C | **As duas**, com um seletor na aba ("por venda" / "por festa"). Mais uma opção na tela, o dobro de conferência e o mesmo custo da B. |

Em qualquer opção: os orçamentos contam pela data em que foram feitos, o gasto pela data do
gasto, e o BV entra no mesmo mês do evento dele. Evento cancelado com multa (o que a Manto reteve)
entra no mês do **cancelamento**, nas duas opções (é a regra que você já deu para a DRE e para a
venda do vendedor): o retido no faturamento e, junto, o BV proporcional ao retido que você decidiu
em 06/10 — o "fica na data original" vale para o dia de pagar o parceiro, na Planilha, não para
esta tela.

**Resposta do dono:** A — "A" *(14/10/2026, nona rodada)*

**Leitura:** eventos e faturamento contam no mês da venda (sem data de venda, a da festa); os totais batem com o Dashboard Comercial.

**Consequência no plano:** o desenho da A deixa de ser condicional e saem os ramos B/C — tabela do
núcleo (seção 4), "O que NÃO fazer" (a lista de eventos da DRE não precisa virar função),
cenário 2, premissas 9, 14 e 32, seção 9 (1b) e seção 10 (o "vira G" da Q1 em B ou C). O
cachê da permuta (Q4) conta pela data do evento de permuta, como todo gasto conta pela data
dele (premissa 34). O "os orçamentos contam pela data em que foram feitos", da linha "em qualquer
opção", ficou sem objeto: a aba não conta orçamentos (6a-Q2); os formulários contam pelo dia de
chegada.

### Q2 — Ao lançar um Gasto Extra de Marketing, escolher o canal é obrigatório — e o que se faz com o gasto que não é de um canal só (luminária, flyer, brinde)?

**Por que importa:** os 13 gastos de Marketing lançados até hoje são luminárias, flyers e Uber —
nenhum é de um canal da lista (N2); se o campo for opcional e ficar em branco, a coluna "Gasto"
da tela nasce quase toda em "Sem canal informado" e o custo por cliente não diz nada.

**Recomendado:** Opção B — obrigar a escolha custa um clique em ~5 lançamentos por mês e deixa
claro o que é gasto de um canal e o que é gasto da marca; "Geral" evita forçar a luminária para
dentro de um canal onde ela não cabe.

| Opção | Descrição |
|---|---|
| A | **Opcional.** Quem lança escolhe o canal se quiser; em branco, o gasto cai em "Sem canal informado". |
| B | **Obrigatório, com uma opção a mais só no gasto: "Geral (não é de um canal)".** Todo gasto de Marketing novo ou editado tem de dizer o canal ou "Geral". Na tela, "Geral" é uma linha própria: entra no total gasto, não entra no custo por cliente de nenhum canal. |
| C | **Obrigatório entre os oito canais da D9**, sem "Geral": todo gasto de marketing é atribuído a algum canal (a luminária iria, por exemplo, para "Vi um show da Manto em outra festa"). |

Em qualquer opção: os 13 gastos já lançados continuam sem canal até alguém editá-los um a um (o
sistema não adivinha o canal de gasto antigo); e o gasto de anúncio que o auditor de marketing
lança sozinho já nasce com canal (Meta → "Instagram ou Facebook"; Google Ads → "Google").

**Resposta do dono:** A — "Não quero deixar como algo obrigatório hoje. Vou pensar melhor mais para frente para deixar esses gastos mais automáticos." *(14/10/2026, nona rodada)*

**Leitura:** o canal no Gasto Extra de Marketing é opcional; em branco, cai em "Sem canal informado". Automatizar esses gastos fica para depois.

**Consequência no plano:** sem código `geral`, sem 400 de obrigatoriedade e sem linha "Geral" —
saíram da seção 4 (Backend 2, Bordas, Contratos), do cenário 17, da premissa 25 e da seção 10;
`canal_aquisicao` vazio ou ausente grava `NULL`. Nenhuma automação nova do gasto: o único
canal que nasce sozinho é o do gasto de anúncio que o auditor de marketing já lança hoje
(premissa 7).

### Q3 — Evento com BV que não está marcado como "Indicação do buffet, espaço ou cerimonialista" (está em outro canal, ou sem canal nenhum): o BV dele pesa em qual linha da tela?

**Por que importa:** a D8 diz que o BV é custo do canal parceiro, mas nem todo evento com BV vai
estar marcado nesse canal. Depois do item 3a, o evento criado de um orçamento com BV já nasce com
o BV calculado na calculadora (sua resposta de 06/10; quando a venda é digitada à mão, o BV não
entra sozinho: a tela alerta e pede que se preencha com atenção o BV e o valor total com BV) — e
nasce com o canal que o orçamento tiver, que pode ser outro ou nenhum. Os eventos que **já
estão** no banco com BV no orçamento (35 orçamentos com BV desde junho — N10 do 6a) **não** ganham
BV: em 06/10 você decidiu não mexer no passado — "todos do passado já foram pagos, mas não quero
ter que inputar agora" (3a-Q4). Então o evento com BV e sem canal fica raro: o único BV gravado
hoje (N5, num evento sem canal), os eventos que entrarem com BV entre a subida da 3a e a do canal
(6a) e os que ficarem sem canal informado depois. E pode haver a cliente que chegou pelo Instagram e fechou num buffet que cobra
BV. Conforme a resposta, o custo fica numa linha e o faturamento em outra.

**Recomendado:** Opção A — é a leitura literal da D8, e o aviso mostra quanto do BV veio de
evento fora do canal parceiro, para o canal do evento ser corrigido à mão quando estiver errado.
Em 06/10 você descreveu o BV como o extra que "a pessoa que indicou a Manto" cobra: todo BV vem
de uma indicação, então evento com BV marcado em outro canal é, quase sempre, canal marcado
errado — é exatamente o que o aviso da A mostra. (A mesma frase sua é o argumento da C: se todo
BV é de quem indicou, o evento com BV é do canal parceiro, e a tela conta assim sem esperar a
correção à mão. A A fica recomendada porque não esconde o canal marcado errado — o aviso o
mostra para ser corrigido.) Hoje há um único BV em todo o banco (N5), num
evento sem canal; o caso cresce depois do item 3a. O 6a pergunta se evento com BV já nasce
marcado como canal parceiro — se lá a resposta for "sempre", aqui só sobram os eventos sem canal.

| Opção | Descrição |
|---|---|
| A | **BV sempre na linha do canal parceiro**, qualquer que seja o canal do evento; o faturamento e o cliente ficam na linha do canal marcado (ou em "Sem canal informado"). A tela avisa: "N eventos com BV (R$ X) não estão marcados como indicação de parceiro". O custo por cliente do canal parceiro sobe com BV de eventos que não contam nele. |
| B | **O BV acompanha o canal do evento**: custo e faturamento ficam na mesma linha; o BV de evento sem canal vai para "Sem canal informado", e o canal parceiro só mostra o BV dos eventos marcados nele. |
| C | **O BV manda:** evento com BV conta inteiro (faturamento, cliente e BV) na linha do canal parceiro, qualquer que seja o canal marcado nele — inclusive os eventos antigos sem canal. O canal gravado no evento não muda; é só a conta da tela. |

Em qualquer opção, o BV somado é o gravado no evento, pago ou não (como na DRE) — que, depois da
3a, já acompanha o valor final na mesma proporção (desconto do PIX e negociação encolhem o BV,
sua resposta de 06/10); e, no evento cancelado com multa, o BV proporcional ao que a Manto reteve
(também de 06/10), na mesma linha em que estaria o BV do evento.

**Resposta do dono:** A — "A" *(14/10/2026, nona rodada)*

**Leitura:** o BV pesa sempre na linha do canal parceiro; faturamento e cliente ficam no canal marcado; a tela avisa quantos eventos com BV não estão marcados como indicação de parceiro.

**Consequência no plano:** tabela do núcleo (linha BV), ramo do cancelado, cenários 4 e 27,
premissas 13 e 14 e seção 10 sem os ramos B/C. O aviso `bv_fora_do_canal_parceiro` fica; o
valor em R$ dele só para o Superadmin (Q5). Com a 6a-Q3 = B (o evento com BV e canal vazio
sugere "Indicação do buffet, espaço ou cerimonialista"), o aviso tende a encolher sozinho. O
"nasce com o canal que o orçamento tiver" do "Por que importa" deixou de valer: o orçamento não
tem canal (6a-Q2); o evento recebe o do formulário vinculado (6a-Q1).

### Q4 — O cachê das permutas e cortesias, que a DRE já mostra como "Custos de Marketing", entra no gasto da aba "Por canal"?

**Por que importa:** de junho a setembro foram 14 eventos de permuta ou cortesia, com R$ 20.490,00
de cachê, contra R$ 5.452,24 de Gasto Extra de Marketing aprovado (N11 e N2); sem as permutas, o
"gasto de marketing" da aba é um quinto do que a empresa pôs em marketing, e a DRE e a aba passam
a mostrar dois números diferentes com quase o mesmo nome.

**Recomendado:** Opção A — a D8 pede o canal no Gasto Extra de marketing, e a permuta não tem
canal (é um show dado, não uma compra): entrando ou não, nenhum custo por cliente de canal muda —
só o total. O nome do número na aba deixa claro que é o Gasto Extra.

| Opção | Descrição |
|---|---|
| A | **Não entra.** O gasto da aba é só o Gasto Extra de categoria Marketing; o número de topo se chama "Gastos Extras de Marketing", para não se confundir com a linha "Custos de Marketing" da DRE. |
| B | **Entra como uma linha própria, "Permutas e cortesias", sem canal:** o cachê dos eventos de permuta e cortesia do período (pela data do evento, como na DRE) soma no gasto total e no custo por cliente geral, e não pesa em nenhum canal. Nada novo para preencher. |
| C | **Entra por canal:** o evento de permuta ou cortesia ganha um campo "qual canal esta permuta divulga" e o cachê vira custo desse canal. Campo novo no evento e uma pergunta a mais para quem lança a permuta. |

**Resposta do dono:** entra, como canal (lido perto da C) — "Acredito que sim. Cortesia/permuta é um canal de marketing e a pessoa pode indicar que viu a Manto em um evento X. Isso nos ajudaria a entender se o investimento por esses eventos valem a pena." *(14/10/2026, nona rodada)*

**Leitura:** o cachê das permutas e cortesias entra no gasto da aba, como gasto de um canal de marketing (quem viu a Manto num evento). O objetivo é saber se o investimento em cada um desses eventos vale a pena — o que pede ligar a cliente ao evento em que ela viu a Manto. Qual canal recebe o custo e como a cliente aponta o evento X ficam como perguntas novas.

**Consequência no plano:** a premissa 4 e o nome "Gastos Extras de Marketing" (premissa 27)
caem; o cachê das permutas entra no gasto da aba pela mesma conta da linha "Custos de
Marketing" da DRE (seção 4, "O cachê das permutas"; premissa 34; cenário 3). Ficam abertas,
como perguntas novas, as três coisas que as palavras não fecham: em que linha entra o custo
(**Q6**), como a cliente aponta o evento em que viu a Manto (**Q7**) e o que a aba mostra
por evento de permuta (**Q8**). O desenho da seção 4 está escrito com as três no recomendado,
marcado como tal. O item cresce (seção 10).

### Q5 — Quem vê a aba "Por canal", agora que ela mostra faturamento e BV?

**Por que importa:** a tela Desempenho é do papel Marketing e do Superadmin e hoje só mostra
número de anúncio e de post; a aba nova mostra quanto a empresa vendeu por canal e quanto deve de
BV. Hoje nenhum usuário ativo tem o papel Marketing (N10) — na prática só os três Superadmins
abrem a tela, e a decisão vale para quando o papel for dado a alguém.

**Recomendado:** Opção A — quem cuida do marketing precisa do retorno para decidir onde gastar,
e manter o acesso da tela como está não cria regra nova.

| Opção | Descrição |
|---|---|
| A | **Marketing e Superadmin**, como a tela já é. |
| B | **Só o Superadmin vê os valores em R$**; o papel Marketing vê a aba com as contagens (orçamentos, eventos, clientes), sem dinheiro. |
| C | **Marketing, Superadmin e Comercial**: quem registra o canal vê o resultado. Hoje cada vendedor vê no painel dele **só as próprias vendas** (o total da empresa é do Financeiro e do Superadmin); passaria a ver o faturamento da empresa toda por canal, o gasto de marketing e o BV. |
| D | **Marketing, Superadmin e Financeiro.** |

**Resposta do dono:** B — "B" *(14/10/2026, nona rodada)*

**Leitura:** só o Superadmin vê os valores em R$; o papel Marketing vê a aba com as contagens (formulários, eventos, clientes), sem dinheiro.

**Consequência no plano:** o corte é **no servidor** — o endpoint monta o payload do papel
Marketing só com as chaves de contagem e manda `null` em todo campo de dinheiro (seção 4,
"Quem vê o quê"); a tela esconde as colunas e os números de topo de R$. Cenários 13, 22 e 23
e a seção 5 (`navigation.tsx` só ganha a dica) sem os ramos C/D. As contagens da Leitura são
formulários, eventos e clientes: a de orçamentos saiu com a 6a-Q2 (seção 4).

### Q6 — (nasceu da resposta de 14/10, nona rodada) O cachê das permutas e cortesias pesa em qual linha da aba: na do canal "Vi um show da Manto em outra festa", que já está na lista, ou num canal novo só de permuta?

**Por que importa:** na Q4 você disse que "cortesia/permuta é um canal de marketing e a pessoa
pode indicar que viu a Manto em um evento X". A lista que você aprovou (D9) já tem "Vi um show da
Manto em outra festa", e você decidiu em 14/10 que ela é fixa e só muda por pedido seu (6a-Q4) —
um canal novo seria esse pedido. O ponto é que a cliente que viu a Manto numa festa **não sabe**
se aquela festa foi paga ou foi permuta: perguntar a ela "foi numa permuta?" dá resposta ruim. De
junho a setembro foram 14 permutas com cachê, R$ 20.490,00 (N11) — é o maior custo da aba, e a
linha em que ele cai é a que vai parecer cara ou barata.

**Recomendado:** Opção A — a cliente responde o que sabe ("vi um show numa festa"), a lista
continua a que você aprovou, e quem separa permuta de festa paga é a ligação ao evento (Q7) e a
lista por evento (Q8), não a memória da cliente. O custo por cliente da linha fica mais baixo do
que o das permutas sozinhas, porque a linha também recebe quem viu a Manto numa festa paga — é
exatamente o que a lista por evento da Q8 separa. Ao pé da letra, porém, "cortesia/permuta é um
canal de marketing" pode querer dizer uma linha **só** da permuta — a B (canal novo, que a
cliente escolhe) ou a C (linha só na aba, sem mudar a lista dela). A A só é a certa se, para
você, o canal de que falou é o "vi um show" que já está na lista. _(Conferência de 14/10, nona
rodada.)_

| Opção | Descrição |
|---|---|
| A | **Na linha "Vi um show da Manto em outra festa"**, que já existe. A lista da cliente não muda. O cachê de todas as permutas e cortesias do período é o gasto dessa linha; os clientes e o faturamento dela são os de quem respondeu esse canal (tenham visto uma permuta ou uma festa paga). |
| B | **Canal novo na lista fixa**, por exemplo "Vi a Manto num evento de divulgação", ao lado de "Vi um show da Manto em outra festa". O cachê das permutas vai para o canal novo; a cliente escolhe entre os dois (e muitas vezes não vai saber qual é). Muda a lista do formulário, da aba Comercial e da aba "Por canal". |
| C | **Linha própria só na aba, "Permutas e cortesias"**, sem mudar a lista da cliente: recebe o cachê e, como clientes e faturamento, só os eventos que a comercial **ligou** a uma permuta (Q7); quem respondeu "Vi um show…" sem ligação fica na linha "Vi um show…", com gasto zero. Depende da ligação da Q7 — sem ela, a linha mostra só custo. |

**Resposta do dono:** _(em branco)_

### Q7 — (nasceu da resposta de 14/10, nona rodada) Como a cliente aponta o evento em que viu a Manto — pergunta a mais no formulário, a comercial liga o evento, ou os dois?

**Por que importa:** você quer saber "se o investimento por esses eventos vale a pena" — evento a
evento. Para isso, cada cliente nova precisa ficar ligada à permuta que a trouxe; hoje nada no
sistema guarda isso. A lista aprovada não tem detalhe para "Vi um show da Manto em outra festa"
(só "Indicação do buffet…" tem "Quem indicou?" e "Outro" tem "Qual?"). E a cliente não sabe o
nome que a festa tem na nossa agenda: ela diz "foi no buffet tal, em agosto". Desde junho, 26 dos
266 eventos com data (1 em 10) são permuta ou cortesia — metade deles do tipo R&I (Receptivo e
Interativo) —, e 24 dos 26 têm o local preenchido (N11).

**Recomendado:** Opção A — a cliente escreve o que lembra (é uma caixinha que só aparece quando
ela escolhe esse canal, como o "Quem indicou?") e a comercial, que conhece a agenda, liga o evento
de verdade na aba Comercial, escolhendo numa lista curta das permutas e cortesias. Sem a ligação
não há retorno por evento; sem o texto da cliente, a comercial teria de perguntar por telefone.

| Opção | Descrição |
|---|---|
| A | **Os dois.** No formulário, escolhido "Vi um show da Manto em outra festa", aparece "Em qual festa? (lugar e mês)", em texto, não obrigatório. Na aba Comercial do evento da cliente, um campo "Viu a Manto em" com a lista das permutas e cortesias dos últimos 12 meses (data, tipo e local); a comercial escolhe lendo o que a cliente escreveu. Muda a lista aprovada só no detalhe desse canal. |
| B | **Só a comercial liga**, sem pergunta nova no formulário: ela pergunta à cliente por telefone ou WhatsApp e escolhe na mesma lista da A. A lista aprovada não muda. |
| C | **A cliente escolhe a festa no formulário**, numa lista de permutas e cortesias recentes (data e local). Sem trabalho da comercial, mas o formulário público passa a mostrar a qualquer pessoa onde e quando a Manto fez permuta — e a cliente nem sempre reconhece a festa pela data e pelo local. |
| D | **Só o texto da cliente**, sem ligar evento nenhum: a aba não mostra retorno por permuta (a Q8 deixa de existir); quem quiser ler os textos abre as respostas. |

Em qualquer opção: a ligação é opcional e só existe em evento com o canal "Vi um show da Manto em
outra festa" (_com a Q6 = B, também no canal novo_; trocar o canal desliga); no evento cancelado ela só se lê, como o canal (6a-Q9); os
eventos que já estão na agenda no dia da subida não ganham ligação sozinhos (como o canal, 6a-Q7);
e apagar a permuta desliga as clientes ligadas a ela, sem apagar nada delas.

**Resposta do dono:** _(em branco)_

### Q8 — (nasceu da resposta de 14/10, nona rodada) O que a aba mostra de cada permuta ou cortesia: uma lista com o custo e o que voltou de cada uma, e o retorno conta só no período escolhido ou desde a festa até hoje?

**Por que importa:** o cachê de uma permuta conta no mês dela, mas a cliente que a viu só fecha
depois — pede orçamento, compara, fecha —, e hoje não há dado de quanto tempo isso leva (a
ligação ainda não existe). Se o retorno contar só dentro do período
escolhido, a permuta de agosto aparece em agosto com custo cheio e quase nenhum retorno, e o
retorno dela aparece espalhado em setembro, outubro e novembro, sem dizer de qual permuta veio. Só
faz sentido se a Q7 não for D.

**Recomendado:** Opção A — responde a sua pergunta do jeito que você a fez ("se esses eventos
valem a pena"), uma permuta por linha, com o retorno inteiro dela ao lado do custo; a linha do
canal (Q6) continua mostrando o mês, como todo o resto da aba.

| Opção | Descrição |
|---|---|
| A | **Lista "Permutas e cortesias" abaixo da tabela**: uma linha por permuta ou cortesia com data no período (data, tipo e local, sem nome de cliente), com o cachê, quantas clientes foram ligadas a ela, quantas fecharam e quanto faturaram — **desde a festa até hoje**, não só no período —, e uma linha de total. O Superadmin vê os R$; o papel Marketing, só as quantidades (Q5). |
| B | **A mesma lista, mas o retorno só dentro do período escolhido** (a permuta de agosto, vista em agosto, mostra só o que fechou em agosto). Mais simples de conferir com a linha do canal; esconde o retorno que chega depois. |
| C | **Sem lista**: a aba só mostra a linha do canal (Q6), com o custo do mês e o retorno do mês; a ligação da Q7 fica gravada para uma tela futura. |
| D | **Tela própria "Permutas"**, com todas as permutas de sempre e o retorno acumulado de cada uma, fora da aba "Por canal". Uma tela a mais. |

Em qualquer opção: só entra a cliente que a comercial ligou à permuta (Q7) — quem respondeu "Vi um
show…" sem ligação fica só na linha do canal; o retorno é o valor de venda (como no resto da aba),
não o lucro; e a permuta cancelada sai da lista e do custo, como sai da DRE.

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

O dono só precisa dizer se discorda.

**Onde mora e como se comporta**

1. "A tela Desempenho" da D8 é a de marketing (`/marketing/desempenho`), não a de vendedores
   (`/admin/desempenho`). O por canal entra nela como **aba**, e é a aba que abre primeiro; o que a
   tela mostra hoje vira a aba "Anúncios e posts", sem alteração.
2. A aba nova **não depende do auditor de marketing** ter rodado: o aviso "Nenhuma rodada do
   auditor" passa a valer só para a outra aba. A dívida 21 (tokens do auditor no Render) continua
   sendo do dono e não bloqueia este item.
3. Endpoint próprio, com período em **meses** (Este mês · Mês anterior · Personalizado), em vez de
   mais chaves no endpoint em semanas da 256: o gasto tem competência mensal (o lote do auditor é
   datado no último dia do mês) e uma janela em semanas cortaria o mês ao meio. Limite de 366 dias.
4. A DRE não muda. *(Revisão de negócio, 02/10: a segunda metade desta premissa — "a linha
   'Custos de Marketing' da DRE, o cachê de permuta/cortesia, não entra na aba" — deixou de ser
   premissa e virou a **Q4**: são R$ 20.490,00 de junho a setembro, quase quatro vezes o Gasto
   Extra de Marketing do período (N11). ~~O desenho da seção 4 está escrito com a Q4 em A, o
   recomendado: não entra, e o número de topo se chama "Gastos Extras de Marketing".~~)*
   *(14/10, nona rodada: a Q4 foi respondida — entra, como canal. A DRE continua sem mudar: a aba
   lê a mesma conta da linha "Custos de Marketing" e a põe na linha de um canal — seção 4, "O
   cachê das permutas"; premissa 34.)*

**O que cada número conta**

5. **Gasto** = Gasto Extra de categoria Marketing **aprovado**, pela data do gasto — a regra da
   DRE. O pendente aparece como aviso ("aguardam aprovação"), fora do custo. Comprovante e "Pago"
   não são condição (D20: é só dívida). *(14/10.)* Mais o cachê das permutas (premissa 34), numa
   coluna própria, para não se misturar com o que foi lançado em Gastos Extras.
6. Canal só existe em gasto de categoria Marketing; trocar a categoria limpa o canal. Um gasto, um
   canal — sem rateio.
7. O gasto que o auditor cria nasce com canal: Meta Ads → "Instagram ou Facebook"; Google Ads →
   "Google (pesquisa ou anúncio)". *(14/10, Q2 = A — "vou pensar melhor mais para frente para
   deixar esses gastos mais automáticos".)* É a única coisa automática do item, e já estava no
   desenho antes da resposta: só dá o canal óbvio ao gasto que o auditor **já** lança sozinho
   (feature 256; hoje parado — dívida 21). Nenhuma automação nova de lançar ou classificar gasto.
   Se o dono preferir que até esse gasto nasça sem canal, sai o mapa e o carimbo da migration (~1
   tarefa a menos).
8. Gasto de Marketing ligado a um evento (os quatro Uber do espelho) conta pelo canal do próprio
   gasto, não pelo canal do evento.
9. **Evento** = venda fechada, na definição do Dashboard Comercial: sem cancelado, sem satélite de
   grupo (dias adicionais da D5 entram só pelo 1º dia), sem ensaio, sem permuta, sem Loja Virtual. A
   venda sem tipo fica de fora, como lá (dívida 47 do `docs/05`). Evento marcado "sumiu do Google"
   continua contando (D18). *(06/10, 1b-Q1 = C.)* No principal, dá para cancelar todos os dias
   juntos; cancelar só alguns dias, sem desagrupar e com devolução de parte, diminui a venda do
   principal (retido e comissão acompanham — o que a Manto retém do dia cortado fica **dentro** da
   venda nova, no plano do 1b). *(06/10, segunda rodada, 1b-Q5 = B — corrige o texto anterior, que
   dizia "cancelar o 1º dia cancela todos os dias juntos":)* cancelar **só o 1º dia** passa a
   venda inteira (valor, vendedor, comprovantes, comissão, BV, parcelas, nota, contrato), com os
   mesmos valores e datas, para o próximo dia que fica, que vira o principal; o antigo 1º dia é
   cancelado como um dia qualquer, **com a venda diminuindo** (o valor novo que quem cancela
   informa, como no corte de qualquer dia). A aba segue o principal: a venda continua contando uma
   vez, já pelo valor novo, na mesma linha de canal, porque o 6a leva o canal junto (premissa 16
   de lá), e — com a Q1 = A *(14/10)* — no mesmo mês, porque a data da venda não muda. A
   **1b-Q15 = A** (a DRE vai para o mês do novo 1º dia) não encosta na aba: ela conta pelo mês da
   venda, e a 1b-Q13 confirmou que "a data importante para a comissão segue sendo a data de venda".
   ~~Com a Q1 em B, a aba seguiria a DRE e contaria a venda no mês do novo 1º dia.~~ A aba lê a
   venda e o BV do principal como o 1b os deixar; não trata o dia cancelado à parte (seção 9).
10. **Faturamento** = valor de venda cheio do evento (com BV e nota dentro, como no Dashboard
    Comercial). O BV aparece ao lado, como custo — o BV **gravado** no evento, pago ou não ao
    parceiro (a mesma conta que a DRE e a comissão já fazem), no mesmo mês em que o evento entra.
    *(06/10.)* Depois da 3a, esse BV já acompanha o valor final na mesma proporção (3a-Q1 = B) e o
    lançado à mão em % é sobre o preço antes do BV e da nota (3a-Q5 = B): a aba lê o valor gravado
    e não refaz conta nenhuma. O BV que ficou no orçamento e não foi lançado no evento não
    aparece (venda digitada à mão ligada a orçamento com BV: o BV não entra sozinho; a tela alerta
    e pede que a comercial preencha com atenção o BV e o valor total com BV — 3a-Q2 = A; o alerta
    vale só para evento criado ou ligado a orçamento depois do deploy da 3a — 3a-Q4). O PIX de
    quem recebe, obrigatório ao colocar na agenda um evento com BV (regra nova da 3a), serve para
    o BV ir à Planilha de Pagamentos e não muda esta conta. No cancelado, premissa 14. *(06/10,
    segunda rodada, 3b-Q1 = A.)* O desconto em % da calculadora incide sobre o total do orçamento
    (apresentação, transporte, acréscimos e nota — a base do PIX à vista) e o BV encolhe na mesma
    proporção: o faturamento e o BV que a aba lê já vêm depois do desconto; nada a refazer. Nos
    eventos de antes da 3a, o BV é só o que já estava gravado (premissa 32).
11. **Cliente** = contratante distinto entre os eventos do canal no período (quem fechou duas
    festas conta uma vez); evento sem cliente ligado conta um. O canal é o **do evento**, não um
    "canal da cliente": quem fechou duas festas por canais diferentes conta uma vez em cada linha
    e uma vez só no total. **Custo por cliente** = (gasto aprovado + BV) ÷ clientes; sem cliente
    no canal, a célula fica vazia. *(14/10.)* Mais o cachê das permutas na linha que o recebe
    (Q6). A cliente que volta e marca outro canal conta nesse canal: a 6a-Q6 = B só avisa "Esta
    cliente já fez festa com a Manto em MM/AAAA", não troca o canal — a aba lê o que ficou.
12. ~~**Orçamentos** = orçamentos gerados no período, não clientes orçados. O orçamento EducaManto
    fica de fora.~~ *(14/10, nona rodada — 6a-Q2: a calculadora não pergunta o canal, e a
    EducaManto também não — 6a-Q5 = A.)* **A aba não conta orçamentos.** Sem canal no orçamento,
    a coluna seria um total único em "Sem canal informado", que o Histórico de orçamentos já
    mostra; o primeiro número do funil por canal passa a ser **Formulários** (premissa 33). Os
    **eventos** EducaManto entram como qualquer evento, com o canal que receberem no evento
    (6a-Q5 = A), e o total continua batendo com o Dashboard Comercial. Se o dono quiser o total
    de orçamentos do período ao lado (sem canal), é um número a mais no topo, ~1 tarefa.
13. O passado sem canal fica em "Sem canal informado". Nada de inferir canal por BV, por cliente
    recorrente ou pela origem do cadastro, e nenhum retroativo além do carimbo nos gastos que o
    auditor já tiver criado. Se alguém preenche o canal dos eventos que já estão na agenda era
    pergunta do 6a *(14/10: 6a-Q7 = B — lembrete só nos eventos criados depois da subida; os que
    já estão na agenda ficam como estão)*; a aba mostra o que estiver gravado. *(Revisão de negócio, 02/10: a
    recomendação do 6a nessa pergunta promete que "o relatório diz 'desde DD/MM'". Fica como
    premissa daqui: a aba mostra, junto dos avisos, "Canal informado desde DD/MM/AAAA" — a data
    da venda mais antiga com canal — para ninguém ler "Sem canal informado" de meses antigos
    como falha da equipe. ~~Se a Q3 for C, a ressalva "nada de inferir por BV" cede só na conta
    da tela.~~ *14/10: Q3 = A — nada se infere; só o BV pesa no parceiro.*)* *(06/10, segunda rodada:)* o
    mesmo aviso passa a dizer também que, antes dessa data, o BV pago por fora do sistema não
    aparece (premissa 32).
14. **Evento cancelado**: enquanto o 1b não sobe, cancelado não entra na aba (como hoje no
    Dashboard Comercial). Depois do 1b, a aba segue o que ele fizer naquele painel: o **retido**
    entra no faturamento do canal do evento, no mês do cancelamento (D33: "o retido conta como
    venda"), sem contar como evento nem como cliente; e o BV do cancelado segue como custo na
    linha do canal parceiro (Q3 = A, *14/10*), no mesmo mês do retido — *(06/10, 1b-Q2: no lugar do "BV negociado caso
    a caso" da D26, o BV cai com o evento e, se sobra multa, sai **proporcional ao retido**; é o
    valor que o 1b grava, lido sem recalcular — seção 4, "O ramo do cancelado". O "ficam na data
    original" da mesma resposta é a data de pagar, na Planilha; a aba põe o BV junto do retido,
    como a DRE do 1b, D30)*. É consequência de D30–D33, não regra nova — mas é
    dinheiro: se o dono não quiser retido no faturamento do canal, é só dizer. *(Revisão de
    negócio, 02/10: conferida e mantida como premissa. É a D33 aplicada à aba — "o retido conta
    como venda", que o dono afirmou contrariando a proposta oposta —, e o "soma no faturamento,
    não conta como evento" é exatamente o que o plano do 1b faz no Dashboard Comercial: o retido
    soma no total vendido; eventos fechados e ticket médio ficam só com venda viva (seção 4 do
    1b). Perguntar de novo seria reabrir a D33. ~~Vale com a Q1 em A; se a Q1 for B, a aba segue a
    DRE, onde o retido entra no mês do cancelamento — D30.~~ *14/10: Q1 = A, vale como está.*)*
    *(14/10.)* A permuta cancelada sai do cachê, como sai da DRE; se o 1b lançar multa ao elenco
    dela, é Gasto Extra "Multa de cancelamento", fora do gasto da aba (como a de qualquer evento).
    *(06/10, segunda rodada — 1c-Q4: "Ver esses eventos cancelados deve ser uma função apenas de
    uma parte específica do sistema"; o card "Cancelamentos do período" e os números do período
    continuam.)* Conferido: a aba **não lista eventos** (premissa 16), então não há o que esconder
    — o cancelado entra só em número (o retido no faturamento, o BV proporcional no BV e a
    contagem do aviso "inclui R$ X retidos e R$ Y de BV de N cancelamento(s)"), sem id, título,
    cliente nem link; ver quais foram é na página de Cancelamentos. A multa ao elenco (1b-Q8 a
    Q10) não muda esta conta: nasce como Gasto Extra de categoria "Multa de cancelamento" (plano do
    1b), fora do gasto de Marketing, e não diminui o BV do cancelado (1b-Q10 = A) — a aba continua
    lendo o proporcional ao retido.

**O que ficou de fora**

15. Gasto recorrente (assinaturas, acordos): não tem nem categoria; fora deste item, registrado
    como dívida.
16. Sem retorno sobre o investimento ~~,~~ *(14/10: salvo o retorno de cada permuta, que a Q4
    pediu — Q8)*, sem gráfico por canal, sem abrir a lista de eventos de um canal, sem
    exportação, e sem filtro por canal no Histórico de orçamentos (*14/10: nem há o que filtrar —
    o orçamento não tem canal, 6a-Q2*). *(06/10, segunda rodada.)* Por não listar evento, a aba
    não tem o que fazer com a regra da 1c-Q4 (premissa 14); o bloco de permutas mostra data, tipo
    e local, nunca cliente nem título. ~~E sem contar formulários, salvo a 6a-Q8 em C ou D~~
    *(14/10: 6a-Q8 = D — conta, premissa 33)*; o filtro de canal na lista da tela Formulários é do
    6a.
17. O relatório semanal por e-mail do auditor (`scripts/marketing/`) não ganha o por canal.
18. O funil por `utm_campaign` da 256 fica como está, vazio.

**Técnicas**

19. A coluna se chama `acquisition_channel`, como as duas do 6a; nas APIs a chave é
    `canal_aquisicao`, também como no 6a.
20. No `PATCH` do gasto, `canal_aquisicao` ausente no corpo mantém o valor; `null` limpa —
    protege o canal do bundle antigo em cache.
21. Quem lança o gasto escolhe o canal (qualquer usuário logado, como hoje); quem corrige é
    Financeiro ou Superadmin (o `PATCH` de hoje). O papel Marketing não ganha permissão de editar
    gasto alheio.
22. O núcleo novo é `app/marketing/desempenho_canal_ops.py`; `canal_ops.py` é do 6a.
23. Soma do BV por `_event_bv_total` evento a evento (uma consulta por evento com acréscimo
    carregado sob demanda): aceitável no limite de 366 dias (~600 vendas); se pesar, carrega-se
    `acrescimos` de uma vez, sem trocar a função. *(06/10.)* No cancelado, o BV vem da função do
    1b (`bv_da_planilha`, por acréscimo), nunca de `_event_bv_total` — os cancelados de um mês são
    poucos (zero com venda no espelho).
24. Tamanho revisto de "M–G" para **M**: como a DRE não é tocada, não há gêmeo Jinja a manter
    (Gastos Extras não tem mais Jinja — seção 2). *(14/10: com a ligação à permuta, G — seção
    10. A DRE continua intocada.)*
25. ~~Se a Q2 for B, "Geral" é um código próprio (`geral`), aceito só no gasto.~~ *(14/10: Q2 =
    A, não existe.)*

**Acrescentadas na revisão de negócio (02/10)**

26. ~~**"Não perguntei" é linha própria.** Se o dono escolher no 6a a opção que cria a resposta
    "Não perguntei", a aba a mostra numa linha própria.~~ *(14/10: 6a-Q1 = A — o canal é
    opcional e vem do formulário; não existe "Não perguntei". Evento sem canal fica em "Sem canal
    informado".)*
27. **Nomes na tela.** ~~O número de topo do gasto se chama "Gastos Extras de Marketing" (não
    "gasto de marketing"), porque a DRE já tem uma linha "Custos de Marketing" que é outra coisa
    (Q4)~~ *(14/10, Q4: o número de topo é "Gasto de marketing" e soma as duas coisas — Gastos
    Extras de Marketing e o cachê das permutas, que é a linha "Custos de Marketing" da DRE —, com
    as duas parcelas na dica; na tabela são colunas separadas, "Gasto" e "Cachê de permutas")*;
    e o do BV, "BV de parceiros (devido, pago ou não)" — *(06/10: era "combinado"; com a
    3a-Q1 o BV é calculado na calculadora e, no cancelado, proporcional ao retido — não é
    combinado caso a caso; o rótulo fica igual ao da seção 4, Frontend)*.
28. **Sem pergunta nova sobre quem lança e quem corrige o canal do gasto** (premissa 21): fica
    como Gastos Extras já é — qualquer usuário logado lança, Financeiro e Superadmin corrigem.
    Hoje, sem ninguém ativo no papel Financeiro (N10), quem corrige são os três Superadmins.

**Acrescentadas na crítica de completude (02/10)**

29. **Não há fechamento de mês.** A aba recalcula a cada abertura: trocar o canal de um evento
    (6a) ou de um gasto, aprovar um gasto com data antiga, cancelar ou apagar um evento, encerrar
    um formulário como repetido, escalar ou mudar cachê numa permuta passada, ligar uma cliente
    a uma permuta *(14/10)* mudam os números de meses que já
    passaram; o retroativo do BV da D15 não existe mais (3a-Q4 = A, segunda rodada de 06/10). É o
    que a DRE
    e o Dashboard Comercial fazem hoje — nenhum relatório do sistema congela mês. "Fechar"
    setembro (o número não mexe mais depois de uma data) seria feature à parte; se o dono quiser,
    é só dizer.
30. **A troca de canal do gasto deixa rastro.** O log de auditoria do `edit_expense` hoje grava
    só o valor ("Gasto editado: R$ X", `app/gastos/gastos_ops.py:438-440`); com o canal mudando,
    o detalhe ganha "Canal: X → Y" (rótulos da constante), como o 6a faz no `EventLog` do evento.
    Sem fechamento de mês (29), é o que explica por que o gasto de um canal mudou num mês antigo.

**Acrescentada com as respostas de 06/10**

31. **O passado, na aba, é o que está gravado.** As duas respostas de 06/10 sobre o passado
    falam de **comissão**, que esta aba não mostra: na 3a-Q3, a comissão já paga fica como foi
    paga ("deixa como está os do passado; fazemos diferente daqui pra frente"); na 1b-Q3, a
    comissão paga errado no passado fica para trás, **salvo a paga a menos**, que se paga a
    diferença — *(segunda rodada: nem essa; a 1b-Q7 deixa quieto também o pago a menos do
    passado)*. Nenhuma das duas muda a conta daqui. O que vale para a aba é a premissa 13: o BV
    de evento antigo é o que está gravado nele (o único do espelho, R$ 827,80, é 10% da venda
    cheia; a 3a diz que a régua da 3a-Q5 não muda evento existente); o cancelado de antes do 1b
    entra com o que o 1b der ao cancelado `legado` (BV só o já pago). A aba não tem retroativo
    próprio, e nada mais mexe no passado: a lista do BV da D15 não existe (3a-Q4 = A, segunda
    rodada) — o que isso deixa nos meses antigos é a premissa 32.

**Acrescentadas com a segunda rodada de 06/10**

32. **O BV do passado não está no sistema — a aba mostra o gravado e diz isso.** *(3a-Q4 = A:
    "Não mexer no passado. Vamos tratar daqui para frente apenas. Todos do passado já foram
    pagos, mas não quero ter que inputar agora.")* Nas vendas fechadas antes da 3a, a coluna BV
    mostra só o que já estava gravado em evento — no espelho, um BV (R$ 827,80, evento 403, venda
    de julho), que com a Q3 = A cai na linha do canal parceiro sem evento nem faturamento ao lado
    —, e os BVs pagos por fora não aparecem: o custo do canal parceiro e o custo por cliente desses
    meses ficam por baixo. Esses meses também não têm canal (o canal começa no deploy do 6a, que
    sobe depois da 3a), então quase tudo cai em "Sem canal informado" de qualquer jeito. A aba não
    estima nem esconde: o aviso "Canal informado desde DD/MM/AAAA" (premissa 13) ganha a frase
    "antes dessa data, os eventos não têm canal e o BV pago por fora do sistema não aparece". Se o
    dono preferir que a aba nem ofereça meses antes do canal, é só dizer.
33. **Formulários por canal** ~~só com a 6a-Q8 em C ou D~~ *(14/10: 6a-Q8 = D)* *(nasceu da
    1d-Q2: "espero que seja possível mesmo com a resposta não indo para o evento")*. O dado é do
    6a (o canal de cada resposta numa coluna própria, ligada a evento ou não — premissa 32 de
    lá). A aba o conta na coluna "Formulários", a primeira do funil (no lugar de "Orçamentos",
    que saiu com a 6a-Q2), com a regra da seção 4 (corte de São Paulo, sem as encerradas como
    repetida, preenchida errado ou teste; conta respostas, não clientes; fora do custo). Como o
    canal agora é "pergunta obrigatória do formulário" (6a-Q2), quase toda resposta nova terá
    canal; as de antes da subida, só se tiverem a pergunta respondida (o 6a as adota na
    instalação).

**Acrescentadas com a nona rodada (14/10)**

34. **O cachê das permutas é a conta da DRE, com os dias do grupo.** Quais permutas: a caixinha
    "Cortesia/permuta" do evento, data no período (o mês **da permuta**, como todo gasto conta
    pela data dele — a Q1 = A vale para venda), sem ensaio, sem cancelado — a lista da DRE,
    inclusive a permuta do mês que ainda não aconteceu, com o elenco que já está escalado. Quanto:
    `_event_cost` (cachê das vagas com artista, sem a vaga de presença do técnico) **somado ao
    dos satélites** (`_group_cost`): a DRE de hoje perde o cachê dos outros dias de uma permuta de
    vários dias (seção 2), e a aba não repete o defeito — o investimento numa permuta de três dias
    é o dos três. Sem permuta em grupo no espelho, as duas contas batem hoje; a diferença fica
    registrada como dívida da DRE no `docs/05`, sem consertá-la aqui. Gasto Extra ligado à permuta
    (Uber, figurino) não entra no cachê: o de Marketing já conta pelo canal dele (premissa 8), os
    outros não são marketing.
35. **A ligação é do evento da cliente, e a lista é só de permutas.** O campo "Viu a Manto em"
    aponta para uma permuta ou cortesia não cancelada, dos últimos 12 meses (Q7, opção A); tirar a
    caixinha de permuta de um evento **não** desliga as clientes ligadas a ele, só o tira do bloco
    da Q8 enquanto não for permuta (a ligação volta a contar se a caixinha voltar) — apagar desliga.
    Uma cliente, uma permuta: sem dividir o retorno entre duas festas.
36. **O corte de R$ do papel Marketing vale para a aba nova, e só para ela** (Q5 = B). O
    percentual "quanto do faturamento tem canal informado" também some para o Marketing — é a
    razão de dois valores em R$. A aba "Anúncios e posts" (256) continua mostrando ao papel
    Marketing o que mostra hoje, inclusive o gasto por campanha das plataformas: a Q5 perguntou
    sobre a aba nova, e mudar o que já existe seria regra nova. Se o dono quiser o mesmo corte lá,
    é pedido à parte (~2 tarefas).

## 9. Dependências e encavalamento

**Precisa subir antes**

- **6a** (canal do cliente) — dependência dura. Este item lê, sem criar: `CANAIS_AQUISICAO`,
  `app/marketing/canal_ops.py`, `calendar_events.acquisition_channel` (e
  `acquisition_informed_by`), ~~`orcamento_history.acquisition_channel`~~ (*14/10: não existe*) e o
  `PATCH /api/events/<id>/comercial` com `canal_aquisicao` (usado pelo verify). Se o 6a mudar
  qualquer desses nomes na revisão, muda aqui junto. Só a peça (2) — canal no gasto — dependeria
  apenas da lista. Três dúvidas do 6a mudam o que esta aba mostra: a dele sobre BV e canal
  parceiro (casa com a Q3 daqui), a do orçamento EducaManto (premissa 12) e a dos eventos que já
  estão na agenda no dia do deploy (premissa 13). O 6a escreveu "filtro por canal [no Histórico de
  orçamentos] fica para o 6b": este plano **não** o inclui (premissa 16).
  Uma quarta dúvida do 6a também chega aqui *[acrescentado na retomada da conferência, 02/10]*: a
  **Q1 dele, opção C**, põe na constante uma nona entrada "só da equipe" (`nao_perguntado`, "Não
  perguntei" — seção 4.1 do 6a), que as telas internas mostram e o formulário público ignora. Se
  o dono escolher C lá, duas coisas deste plano deixam de ser "os oito canais da D9": o
  `<select>` do gasto listaria "Não perguntei" (não faz sentido num gasto — a lista do gasto tem
  de pular a entrada marcada "só da equipe", como o formulário público faz), e a aba ganharia uma
  nona linha, "Não perguntei", separada de "Sem canal informado" (é para isso que a opção existe
  lá: separar "não perguntei" de "esqueci"). O cenário 1 do verify ("uma linha por canal da
  constante") continua valendo; o texto "na ordem da D9" não. O `canal_ops.py` do 6a tem ainda
  uma quarta função, `codigo_do_texto` (texto do formulário → código), que este item não usa.
  *(06/10, segunda rodada.)* Uma quinta dúvida do 6a chega aqui: a **Q8**, nova (nasceu da
  1d-Q2), decide se a aba conta formulários por canal — ~~recomendada C~~ *(14/10: D)*, a coluna "Formulários"
  (seção 4, premissa 33); o dado (`form_responses.acquisition_channel`) o 6a grava com qualquer
  resposta. E a 1b-Q5 fez o 6a levar o canal junto quando a venda passa de dia — a aba só lê o
  principal.
  *(14/10, nona rodada — as dúvidas do 6a respondidas.)* O que muda no contrato com o 6a:
  (a) **sem `orcamento_history.acquisition_channel`** (6a-Q2: a calculadora não pergunta) — este
  item não lê mais o orçamento, e `acquisition_informed_by` perde o `orcamento` (`formulario` |
  `manual`; o valor final é do 6a); (b) **sem `nao_perguntado`** (6a-Q1 = A) — a lista do gasto e
  as linhas da aba são os oito canais da D9, e o parágrafo acima sobre a "Q1 dele, opção C" ficou
  sem efeito; (c) a do BV e canal parceiro foi a **6a-Q3 = B** (sugere no evento, não força) e
  casa com a Q3 = A daqui (o BV pesa no parceiro, com aviso); (d) EducaManto: **6a-Q5 = A**, o
  evento conta como qualquer outro, sem orçamento; (e) eventos já na agenda: **6a-Q7 = B**
  (premissa 13); (f) **6a-Q8 = D** — a coluna "Formulários" é daqui e o filtro da tela Formulários
  é de lá, os dois lendo `form_responses.acquisition_channel`. E o que a nona rodada **pede ao
  6a**, se a Q7 daqui ficar em A: o detalhe "Em qual festa?" no canal "Vi um show da Manto em
  outra festa" (constante, formulário público, o texto no JSON da resposta e no `acquisition_detail`
  do evento) — é a
  única mudança na lista fixa (6a-Q4 = A) e só entra com a resposta do dono. Os dois itens
  passam a mexer no **mesmo bloco** da aba Comercial (`ComercialSection.tsx`, o campo do canal e,
  logo abaixo, o "Viu a Manto em") e no **mesmo `PATCH …/comercial`** (`agenda_write.py`,
  `event_ops.update_event_comercial`): o 6b vem depois do 6a e faz rebase; o "ausente = não
  mexe" das duas chaves novas é a mesma regra.
- **3a** (BV do orçamento chega ao evento) — nenhum arquivo em comum; a dependência é de **dado**:
  hoje há um BV em todo o banco (N5). A linha "BV" do canal parceiro só tem o que mostrar com a 3a
  em produção, e **só** para os eventos de daqui para a frente: *(06/10, segunda rodada)* a lista
  do BV do passado (D15) não existe — 3a-Q4 = A, "não mexer no passado… todos do passado já foram
  pagos" —, então nenhum BV antigo chega depois e nenhum mês passado muda por isso; nesses meses a
  aba mostra só o BV que já estava gravado e diz isso (premissa 32). O alerta da 3a-Q2 também vale
  só para evento criado ou ligado a orçamento depois do deploy da 3a. O que a 3a grava e a aba lê,
  pelas respostas de 06/10: o BV nasce
  na calculadora e acompanha o valor final na mesma proporção (3a-Q1 = B — é o que a aba soma, sem
  refazer); o BV em % lançado à mão segue a régua da D2 (3a-Q5 = B); o orçamento com BV ligado a
  venda digitada à mão não leva o BV sozinho: a tela alerta e pede que a comercial preencha com
  atenção o BV e o valor total com BV (3a-Q2 = A) — o que ela não lançar não aparece na aba; e o
  PIX de quem recebe, obrigatório ao colocar na agenda um evento com BV, serve à Planilha e não
  muda esta conta. A 3a-Q1 fala de "se o valor total mudar": se a 3a fizer a proporção só ao
  criar o evento, e não quando a venda é editada depois, a aba mostra o BV gravado ao lado da
  venda nova — conferir no specify da 3a, não aqui (a aba não recalcula).
- **3b** (desconto e dias) — nenhum arquivo em comum. Dois efeitos, os dois já cobertos por reusar
  `list_closed_sales` e `_event_bv_total`: o faturamento do canal é o valor de venda depois do
  desconto (D3) e, *(06/10, 3a-Q1 = B, que vale também para o desconto da 3b)*, o BV gravado
  também — encolhe na mesma proporção, e a aba só lê; e um pedido de quatro dias é uma venda só,
  contada pelo evento principal (os outros dias são satélites sem valor — D5). *(06/10, segunda
  rodada, 3b-Q1 = A.)* A base do desconto ficou decidida: o total do orçamento (apresentação,
  transporte, acréscimos e nota — a mesma base do PIX à vista), com o BV encolhendo na mesma
  proporção. Confirma o que a aba já supunha; nada muda aqui. A 3b-Q4 (proposta de vários dias
  com um total por opção) não encosta. *(13/10, terceira rodada.)* A **3b-Q7** ("o acréscimo
  adicionado manualmente é colocado por cima de tudo no valor. E o BV é calculado em cima de tudo
  isso") muda a conta do BV na calculadora e no BV em % lançado à mão no evento (3a, B6): com
  outro acréscimo junto, o BV salvo fica **maior** que pela regra de hoje (no exemplo da 3a, R$
  130,00 em vez de R$ 102,73). A aba só lê o `amount_brl` gravado — nada a construir; o custo do
  canal parceiro de antes e de depois da 3b sai de regras diferentes, e o BV do passado não se
  recalcula (3a-Q4 = A). A **3b-Q9** ~~(aberta: o BV em R$ deixa de existir?)~~ _(13/10, quarta
  rodada: B — o BV em reais continua na calculadora, reformulado)_ e a **3a-Q7 = B** (o BV lançado
  à mão no evento aceita reais e %) também não tocam a aba: ela lê o `amount_brl` gravado. A **3b-Q2 = C** (o PIX à vista a comercial digita no Valor de venda) deixa o "valor antes
  do desconto" do evento misturando o desconto negociado e o do PIX digitado — só o orçamento os
  separa; a aba não mostra desconto, e o faturamento é o valor de venda, então nada muda aqui
  (fato para quem um dia quiser "desconto por canal").
- **1b** *(06/10)* — já vinha antes pela fila de arquivos (abaixo); com a 1b-Q2 vira também
  dependência de **código**: o ramo do cancelado lê `cancelados_do_periodo` e `bv_da_planilha`
  dele. Se, por algum motivo, o 6b tivesse de subir antes do 1b, o ramo sai e o cancelado fica
  fora da aba, como hoje no Dashboard Comercial (premissa 14) — e o cenário 27 não roda.
  *(06/10, segunda rodada, 1b-Q5 = B.)* Cancelar só o 1º dia passa a venda ao próximo dia que
  fica, que vira o principal (`group_ops.passar_venda` do 1b), e o antigo 1º dia é cancelado como
  um dia qualquer, com a venda diminuindo; a aba continua contando a venda pelo principal,
  e o canal vai junto porque o 6a o acrescenta a essa função (premissa 16 do 6a). Nada a mudar
  aqui, além da premissa 9.

**Mesmos arquivos — um de cada vez**

- **1b** (dinheiro do cancelamento) — `app/gastos/gastos_ops.py`: o 1b mexe em
  `_validate_expense_data` e `edit_expense` (trava da devolução), exatamente as funções que ganham
  o canal aqui; `GastosExtrasPage.tsx`: o 1b mexe nos valores do formulário e no `buildPayload`
  (`:124-158`, `:313-316`), os mesmos blocos. O 6b vem depois e faz rebase. `vendas_ops.build_kpis`
  ganha `cancelados=` no 1b e o total vendido passa a incluir o retido: o cenário 2 do verify
  (bater com o Dashboard Comercial) e a premissa 14 seguem o que o 1b entregar.
  *(06/10.)* Com as respostas da 1b, a aba passa a **ler** do 1b, além de esperar por ele: o
  retido por `cancelados_do_periodo` e o BV do cancelado por `bv_da_planilha` (seção 4, "O ramo do
  cancelado"). A 1b-Q2 trocou o "BV negociado caso a caso" (D26/D28) por "BV proporcional ao
  retido": no plano do 1b revisado em 06/10 não existe mais a coluna `negotiated_amount` nem o
  campo "BV negociado" — o BV do cancelado é `bv_do_retido`, calculado ao vivo como a proporção do
  retido, e é o que a `bv_da_planilha` devolve; os nomes daqui seguem os do 1b. Se o 1b, ao cancelar **só
  alguns dias** com devolução (1b-Q1 = C), diminuir a venda do principal sem acompanhar o BV do
  acréscimo, a aba mostraria o BV cheio ao lado da venda menor — a 3a-Q1 e a 1b-Q2 dizem que o BV
  acompanha; e, se o retido desses dias for registrado como cancelamento à parte, ele entra pelo
  ramo do cancelado na linha do canal do principal (satélite nunca é linha). Conferir no specify
  do 1b, não aqui. *(06/10, segunda rodada.)* O plano do 1b de hoje responde as duas coisas: no
  corte de um dia (regime `dia`) o BV não pago do principal acompanha a venda nova na mesma
  proporção, e o que a Manto retém do dia cortado fica **dentro** da venda nova do principal (na
  DRE, no mês do evento; na aba, onde a venda conta — Q1) — não vira "retido no mês do
  cancelamento". A 1b-Q5 = B usa o mesmo caminho para o antigo 1º dia, com a venda diminuindo. E
  o plano do 1b já fecha o risco de contar duas vezes *[conferência da segunda rodada]*: em
  `cancelados_do_periodo`, a linha `dia` (inclusive o antigo 1º dia que passou a venda) entra com
  retido, comissão do retido e BV do retido **zero**, e não conta na quantidade de cancelados — a
  quantidade é de vendas canceladas, não de dias (seção 4 do 1b). O ramo do cancelado daqui segue
  isso: o dia cortado não soma nada e `avisos.cancelados.eventos` conta vendas. Se a venda passa
  para um dia de outro mês, o mês dela na DRE é a ~~**1b-Q13**, ainda aberta~~ ~~_(13/10)_
  **1b-Q15**, aberta~~ _(13/10, quarta rodada)_ **1b-Q15 = A**: o mês do novo 1º dia (a 1b-Q13
  saiu parcial: a comissão segue a data de venda): com a Q1 daqui = A *(14/10)* não muda nada
  (vale a data da venda — premissa 9). O ensaio
  do antigo 1º dia (cai com ele; a 1b-Q14 que perguntava isso saiu na conferência da 1b — costura
  de 06/10) não encosta. E a multa ao elenco (1b-Q8 a Q10) põe "Multa de
  cancelamento" em `SpecialExpense.CATEGORIES` — a mesma lista que o `<select>` de categoria do
  gasto lê; o canal continua só em Marketing e a multa fica fora do gasto da aba (premissa 14).
  O BV **já pago** ao parceiro antes do cancelamento fica pelo pago na regra do
  1b de 02/10 ("BV já pago nunca é reescrito", FR-019); a 1b-Q2 ("o BV também é cancelado") não
  falou do já pago — se a revisão do 1b mudar isso, o ramo do cancelado e o cenário 27(d) seguem.
  O ensaio cancelado junto do show (1c-Q3, trabalho da 1b) não encosta: ensaio não entra na aba.
  **Correção ao que o 1b e o 1c escreveram sobre este item**: os dois planos dizem que o 6b "toca
  a DRE nas duas implementações" (`1b`, seção 9) e `FinanceiroDashboardPage.tsx` /
  `financeiro_read.py` (`1c`, seção 9). Neste desenho **não toca**: o 6b só lê `_event_bv_total`,
  `vendas_ops` e (06/10) as duas funções do 1b acima. O conflito com 1b/1c se reduz a
  `gastos_ops.py`, `GastosExtrasPage.tsx` e `lib/gastos.ts`. Se o 1b entregar `dre_ops.gastos_extras_do_periodo`, o gasto por canal usa a
  mesma regra de status e data, filtrando a categoria Marketing (a devolução a cliente é outra
  categoria e nunca entra).
  *(14/10, nona rodada — Q4 e Q7.)* Dois pontos de contato novos com o 1b, só com a Q7 fora da
  D: `_clear_event_side_tables` (`app/calendar/routes.py:263`), que o caminho de apagar evento
  do 1b também usa, ganha a linha que desliga as clientes de uma permuta apagada; e o
  `update_event_comercial` (`event_ops.py:1120-1139`), em que o 1b/1c mexem para o cancelado
  (1c-Q11 = C: vendedor e acréscimos editáveis no cancelado), ganha a ligação — que no cancelado
  só se lê, como o canal. E a permuta cancelada sai do cachê pela mesma regra da DRE
  (`cancelled_at`), sem nada do 1b.
- **1c** (sinalizar e filtrar cancelados) — `GastosExtrasPage.tsx` (o selo na linha, `:535`) e
  `lib/gastos.ts` (tipos): mesmas telas, linhas diferentes. O botão "Mostrar cancelados" não chega
  à aba "Por canal". *(06/10, segunda rodada, 1c-Q4.)* Com a regra nova ("ver esses eventos
  cancelados deve ser uma função apenas de uma parte específica do sistema"), o botão pode nem
  existir mais (~~confirmação aberta na 1c~~ _(13/10)_ e não existe: 1c-Q6 = A); a aba não lista evento nenhum, então não há o que
  esconder — o cancelado entra só nos números do período, como o card "Cancelamentos do período",
  que continua (premissa 14). A 1c-Q2 (cancelado fora das listas de escolha) não encosta: a aba
  não escolhe evento; o seletor de evento do Gasto Extra é da 1c. *(14/10.)* Agora encosta: o
  `<select>` "Viu a Manto em" (Q7) **é** uma lista de escolha de evento, e segue a 1c-Q2 —
  permuta cancelada não aparece nele (`GET /api/events/permutas-recentes` já a tira).
- **6a** — `app/constants.py` e `app/models.py` (linhas diferentes) e `lib/marketing.ts` se o 6a
  expuser a lista por ali. *(14/10.)* Mais, com a Q7 fora da D: `ComercialSection.tsx`,
  `agenda_write.py`, `agenda_read.py` e `event_ops.py`, no mesmo bloco do canal (acima).

**Fila de migrations.** 1b (duas tabelas), 2b, 4a, 4b, 4c (o plano dele virou "sim"), 6a (cinco
colunas — a quinta, na resposta do formulário, desde a segunda rodada de 06/10; *14/10: menos a
do orçamento, 6a-Q2 — o número final é do 6a*) e este (uma coluna; *14/10: duas, com a Q7 fora
da D — a segunda em `calendar_events`, a mesma tabela em que o 6a põe as dele*) criam migration —
e o 2a também, se a Q2 dele ficar no recomendado
(tabela da seção 5 do `ENCAVALAMENTO.md`): cada uma nasce com `down_revision` igual à cabeça da `main` no dia do merge;
nunca duas com o mesmo pai. A deste item vem depois da do 6a.

**Sem contato** — **1d** (nenhum arquivo; o pedido da 1d-Q2 de contar formulários por canal
chega aqui pelo 6a — Q8 de lá = D, premissa 33; *14/10: o "Como você conheceu a Manto?" que o
dono criaria no editor passa a ser pergunta obrigatória do formulário, 6a-Q2 — é do 6a e da
1d, não daqui*), **2a**, **2b** (os eventos EDU entram na aba como qualquer evento; o
orçamento EducaManto não é contado), **4a**, **4b**, **4c**, **5a** (as luminárias são quase todo
o gasto de categoria Marketing de hoje — é o caso real da Q2, não um arquivo em comum).

**A ordem** *(14/10, nona rodada)*. A frase do PLANO "o marketing depende do snapshot do
orçamento da onda 3" deixa de valer: sem canal na calculadora (6a-Q2), nem o 6a nem este item
tocam o snapshot do orçamento. O que segura este item continua sendo o 6a (dependência dura) e,
por dado, a 3a (BV no evento) e o 1b (ramo do cancelado); a onda 3 deixa de ser pré-requisito
de **arquivo** — o `ENCAVALAMENTO.md` precisa dizer isso (a ordem A não muda por isso: a onda 6
continua por último).

**Da 303 (em produção)** — nada é reaproveitado nem alterado. Um efeito herdado: evento marcado
"sumiu do Google" continua contando como venda (D18), porque `list_closed_sales` não olha a marca.

**Fora do backlog** — a dívida 21 (tokens do auditor no Render) não bloqueia: sem auditor, o gasto
de anúncio entra à mão, com canal *(14/10: se quem lança escolher — é opcional)*; com auditor,
entra sozinho, já com canal. E a dívida achada na Q4 (o cachê dos outros dias de uma permuta de
vários dias some da DRE — seção 2) fica registrada no `docs/05` por este item, mas o conserto é
da DRE, fora daqui.

## 10. Esteira e tamanho

**Nível 1** (constituição VI): migration, endpoint novo, aba nova numa tela, e dois domínios
(Gastos Extras e Marketing) lendo um terceiro (Financeiro). *(14/10: com a Q7 fora da D, um
terceiro domínio escrito — a agenda, na aba Comercial do evento.)*

**Tamanho agora** *(14/10, nona rodada — Q1–Q5 respondidas, Q6–Q8 no recomendado)*: **G, ~84
tarefas**; **M, ~68**, se a Q7 for D (sem ligação nem bloco por permuta). Migration aditiva com
uma coluna (`special_expenses`) ou duas (mais `calendar_events.acquisition_event_id`); 13
arquivos de backend (2 novos), 8 de frontend interno (1 novo), 5 docs + a skill `financeiro`;
nada no portal nem no público. Verify: **35 cenários** (30 com a Q7 em D). A DRE continua
intocada — o que leva a G é a ligação à permuta (aba Comercial, `/comercial`, endpoint novo,
exclusão de evento), não o relatório. Conta na tabela "Nona rodada" abaixo; o texto a seguir é o
registro das estimativas anteriores.

**Tamanho** ~~M~~ *(até 13/10)* (o PLANO dizia M–G): 1 migration de uma coluna; 9 arquivos de backend (2 novos: o
núcleo e a migration); 6 de frontend interno (1 novo); 5 docs; nada no portal nem no público. Não
é G porque a DRE e o gêmeo Jinja ficam de fora. O que pesa é o verify: 28 cenários, 29 com a
6a-Q8 em C ou D *(eram ~21 na
primeira versão; 26 depois da crítica de 02/10; o 27, do cancelado, veio com as respostas de
06/10; *segunda rodada:* o 29, cancelado só em número, sempre, e o 28, formulários, só com a
6a-Q8 em C ou D — 28 ou 29 ao todo)*, com conferência cruzada contra o Dashboard Comercial,
Gastos Extras e a DRE.

**Comandos:** `/speckit-specify` → `/speckit-clarify` (Q1–Q5 respondidas em 14/10; sobram Q6–Q8,
se o dono não as responder antes) →
`/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo) →
`/speckit-analyze` (ele cruza artefatos, não código: as afirmações sobre `list_closed_sales`,
`_event_bv_total`, os nomes do 6a e os do 1b — `cancelados_do_periodo`, `bv_da_planilha` — se
conferem contra a base do dia) → `/speckit-implement` →
`/speckit-converge` → portões → docs → merge quando o dono pedir.

**Duas histórias, testáveis em separado:** (P1) o canal no Gasto Extra de Marketing, inclusive o
do auditor; (P2) a aba "Por canal". A P1 pode subir junto do 6a — o gasto começa a ganhar canal
no mesmo dia em que o ~~orçamento~~ evento *(14/10: o orçamento não tem canal)* — e a P2 logo
depois; ou as duas juntas. *(14/10, nona rodada.)* E uma terceira, **(P3) a permuta**: o cachê
na linha do canal (Q6) entra na P2; a ligação "Viu a Manto em" e o bloco por permuta (Q7, Q8)
são a P3, que depende do detalhe "Em qual festa?" do 6a (com a Q7 = A) e pode subir **depois**,
como entrega própria (~16 tarefas, migration de uma coluna) — assim a P1+P2 fica M e sobe sem
esperar as respostas Q7/Q8. Recomendo esse corte; a decisão de empacotar é de quem fizer o
specify, não do dono.

**Estimativa de tarefas (~49):**

| Fase | Tarefas |
|---|---|
| Preparação: recontar em produção N1, N2, N5, N9 e N10; conferir os nomes finais do 6a | 3 |
| Verify primeiro (esqueleto, leitura, "deve falhar", regressão da DRE) | 6 |
| P1 — canal no gasto: migration, modelo, constante, `gastos_ops` (3), API (2), auditor, tela de Gastos (4) | 13 |
| P2 — aba "Por canal": núcleo (6), endpoint (2), `lib/marketing.ts` (2), abas da página (3), componente novo (5) | 18 |
| Docs (`01`, `02`, `03`, `04`, `05`) | 5 |
| Portões: typecheck, ruff, tela aberta (Gastos e Desempenho, incluindo 375 px), `validar_startcommand` | 4 |

*(Crítica de completude, 02/10 — retomada.)* **A estimativa não cabia no desenho de hoje.** Ela
foi feita com 21 cenários e 5 arquivos de frontend; o plano agora tem **26 cenários** (22–26
acrescentados, e o 12 ficou mais caro: corpo inteiro do `/comercial`, comissão conferida antes e
depois, `EventLog` na limpeza) e **6 arquivos de frontend** (`navigation.tsx`). Revisão, com o
dono no recomendado em Q1–Q5:

| Fase | Antes | Agora | O que entrou |
|---|---|---|---|
| Preparação | 3 | 3 | — |
| Verify primeiro | 6 | 9 | usuários `MARKETING`/`FINANCEIRO` criados e apagados; cenários 22–26 com estado fabricado e desfeito; trava de e-mail e token do auditor no processo |
| P1 — canal no gasto | 13 | 15 | detalhe do log com o canal (premissa 30); invalidação da aba nas mutações de Gastos |
| P2 — aba "Por canal" | 18 | 20 | seletor, subtítulo, consulta e erro descendo do cabeçalho para cada aba (`enabled` na antiga); dica do menu |
| Docs | 5 | 6 | §3 do `docs/04` reescrito, linha `:212` do `docs/05` riscada, a linha da skill `financeiro` |
| Portões | 4 | 4 | — |
| **Total** | **~49** | **~57** | continua **M** |

*(Respostas de 06/10.)* Mais **~3**, com o dono ainda no recomendado em Q1–Q5: o ramo do cancelado
no núcleo (retido e BV lidos do 1b, no mês do cancelamento) e `avisos.cancelados` no contrato e
no texto da aba (P2, +2); o cenário 27 e a mutação do cenário 4 (verify, +1). **~60 tarefas,
continua M.** Nada encolheu: nenhuma dúvida daqui foi respondida.

*(Segunda rodada de 06/10.)* **+1** na base: o cenário 29 e a frase do BV do passado no aviso
"Canal informado desde" (premissa 32) — **~61, continua M**. A 3a-Q4 tira trabalho de conferência
(não há retroativo do BV mexendo em meses fechados), a 1b-Q5 e a 1c-Q4 não mudam código daqui (a
aba lê o principal e não lista eventos) e a 3b-Q1 só confirma o que a aba já supunha. A **6a-Q8
em C ou D** acrescenta ~3: a contagem por canal das respostas no núcleo (P2), a coluna
"Formulários" com o aviso e o contrato (P2) e o cenário 28 (verify) — ~64, ainda M.

~~Quanto cada resposta fora do recomendado acrescenta: Q1 em B ou C vira G; Q2 em B ~3, em C ~2;
Q3 em C ~1; Q4 em B ~3, em C vira G; Q5 em B ~3, em C ou D ~2; 6a-Q1 em C ~2; 6a-Q8 em C ou D
~3.~~ *(14/10: respondidas — conta abaixo.)*

*(14/10, nona rodada.)* **A conta com as respostas**, partindo de ~64 (a base de 06/10 com a
coluna Formulários, agora certa pela 6a-Q8 = D):

| Mudança | Tarefas | O que é |
|---|---|---|
| Q1 = A, Q2 = A, Q3 = A | 0 | eram a base (o recomendado) |
| 6a-Q2 (sem orçamentos por canal) e 6a-Q1 = A (sem "Não perguntei") | −2 | sai a contagem de orçamentos do núcleo, do contrato e da tabela |
| Q5 = B (R$ só para o Superadmin) | +3 | serializador por lista de permitidos e `ve_dinheiro` (backend), colunas e números escondidos (tela), cenário 22 com a mutação e o 35 |
| Q4 com a Q6 em A (cachê na linha do canal) | +3 | `cache_de_permutas` com os satélites, coluna e número de topo com a dica, cenários 3 e 30, dívida da DRE no `docs/05` |
| Q7 em A (ligação "Viu a Manto em") | +12 | coluna e FK, validação e `EventLog` no `update_event_comercial`, chave no `/comercial` e na leitura, endpoint `permutas-recentes`, desligar em `_clear_event_side_tables`, campo e hook na aba Comercial, cenários 31, 32 e 34, `docs/01`/`02` |
| Q8 em A (bloco por permuta, retorno até hoje) | +4 | `retorno_das_permutas`, contrato, bloco na aba, cenário 33 |
| **Total** | **~84 (G)** | **~68 (M)** com a Q7 em D, que tira as duas últimas linhas |

Fora do recomendado nas novas: **Q6 em B** (canal novo na lista) ~+2 aqui e mexe no 6a (a
constante, o formulário e o editor); **Q6 em C** (linha própria "Permutas e cortesias") ~+2;
**Q7 em B** igual à A aqui (só o 6a fica sem o detalhe); **Q7 em C** (lista no formulário
público) ~+4 e um endpoint público novo (entrada no `BACKEND_PREFIXES` do `server.js` se fora de
`/api`); **Q8 em B** ~0; **Q8 em C** −4; **Q8 em D** (tela própria) ~+4.

**Migration:** uma, aditiva (coluna anulável + carimbo nos gastos do auditor; *14/10: mais
`calendar_events.acquisition_event_id`, FK para a própria tabela com `SET NULL`, se a Q7 não for
D*). Roda no `startCommand` (`render.yaml:31`); sem ensaio de migração destrutiva.

**Scripts que o dono roda no Shell do Render:** nenhum.

**O que é do dono, sem código**

- **O Google Ads de 14/07** (lançamento 55, R$ 1.817,91, "Outros"): o PLANO manda reclassificar
  para Marketing. Atenção ao N3: o lançamento junta Google Ads, bolo, conta de telefone e webcam.
  Com este item em produção, o Superadmin edita o gasto na tela (categoria Marketing, canal
  Google); se quiser que só o anúncio conte, tem de reduzir o valor do lançamento à parte do Google
  e relançar o resto como "Outros" — à mão, com o mesmo comprovante. Um efeito colateral, se o
  auditor voltar a rodar sobre julho *[acrescentado na conferência de 02/10]*: reclassificado para
  Marketing, o lançamento 55 passa a ser, para o `_manual_expense`, "o gasto de Google Ads de
  julho lançado à mão" (categoria Marketing + "google ads" na descrição) — o auditor não cria o
  lote de julho e, se o valor reportado pela plataforma for diferente de R$ 1.817,91, acusa
  `gasto_manual_existente` no relatório (`desempenho_ops.py:612-622`, `:700-708`).
- **Dar canal aos 13 gastos de Marketing já lançados**, se quiser, editando um a um na tela
  (*14/10: Q2 = A — opcional; ~~ou "Geral"~~*). Sem isso eles ficam em "Sem canal informado".
- *(14/10.)* **Marcar a caixinha "Cortesia/permuta"** em toda permuta e cortesia: é por ela que a
  aba acha o cachê (e a DRE também). Permuta sem a caixinha não entra.
- **Preencher `MARKETING_AGENT_TOKEN` no Render** (dívida 21), se quiser que o gasto de anúncio
  volte a entrar sozinho.
- **Dar o papel Marketing a alguém**, se quiser que mais gente além dos três Superadmins veja a
  tela (N10 e Q5) — *14/10: essa pessoa vê as contagens, sem R$ (Q5 = B)*.

**Deploy sugerido:** à noite, no mesmo lote do 6a ou no seguinte; nunca junto da onda 3 (a
calculadora sangra primeiro — *14/10: sem canal na calculadora, o 6a e este item já não tocam
a calculadora; a regra fica só pela janela de 502*). Backend e frontend mudam: ~1 min de 502. Depois do deploy: abrir
Gastos Extras e a aba "Por canal" com sessão, e sondar `GET /api/marketing/desempenho/canais`
(JSON, não o `/health`).

## 11. Conferência

### Conferência de código — 02/10/2026

Refutador de código: cada afirmação do plano contra a base (`main` em `f6ad283`) e o espelho
`manto_local`. Gravado por partes: as partes 1 a 3 são da madrugada de 02/10 (o revisor foi
cortado pelo limite de uso logo depois de gravar o fecho); a parte 4 é a retomada, perto do
meio-dia.

**Parte 1 — seção 2 (código), conferida abrindo cada arquivo na linha.** Ficaram de pé, sem
mudança: o intervalo `git log 14cec75..f6ad283` (só `8258346`; em `models.py` os três blocos são
de `CalendarEvent`); `App.tsx:119` e `:156`; `navigation.tsx:236-243`; `marketing_read.py`
(`:25-28`, `:31-35`, `:133-167`, `:137-168`); `desempenho_ops.py` (`:50`, `:79-84`, `:243-274`,
`:612-622`, `:635-667` com `:639/:641/:644/:645/:647/:651-652/:657-659`, `:670-689`, `:711-736`,
`:781-782`, `:826-851`, `:835-842`, `:854-863`, `:876-902`, `:901`); `client_ops.py:183-225`
(conta por `coalesce(kommo_created_at, created_at)`); `config.py:323`;
`marketing_agent.py:33-36` (os três endpoints passam pelo `_token_valido`); `constants.py:547`;
`models.py` (`:271`, `:274`, `:341`, `:1053-1162`, `:1070-1072`, `:1074`, `:1079`, `:1081`,
`:1083`, `:1103`, `:1108-1112`, `:1498-1516`, `:1530-1553`, `:1863`, `:1928-1933`, `:1943-1948`,
`:2840-2870`, `:2873-2886`); `gastos_ops.py` (`:65-69`, `:194-253`, `:240-242`, `:256-318`,
`:314-316`, `:381-442`, `:408-418`, `:435-436`); `gastos_read.py` (`:4`, `:31-37`, `:31-57`,
`:60-74`, `:70`); `gastos_write.py` (`:5`, `:47-77`, `:59-70`, `:74`, `:80-185`, `:127-137`);
`cancel_ops.py:192`; `financeiro_read.py` (`:137`, `:225-237`, `:243-250`, `:266-285`,
`:706-715`); `financeiro/routes.py` (`:155-178`, `:205-257`, `:215-218`, `:225-227`, `:230`,
`:294-301`); `comissoes_ops.py` (`:623-633`, `:677-681`); `vendas_ops.py` (`:197-205`, `:208-219`,
`:238-246`); `MarketingDesempenhoPage.tsx` (442 linhas; `:42-62`, `:64-82`, `:402-403`, `:437`);
`GastosExtrasPage.tsx` (`:124-158`, `:132-135`, `:313-316`, `:371-378`, `:457`, `:516`, `:535`);
`lib/gastos.ts:8-20`; `lib/marketing.ts:488-494`; `lib/financeiro.ts:4`;
`packages/ui/src/index.ts:40`; `FinanceiroDashboardPage.tsx:45`; `docs/02:1198-1215`;
`docs/05:443` (dívida 21) e `:469` (dívida 47); `render.yaml:31`; cabeça das migrations
`a7c3e91f4d28`. `app/gastos/` tem mesmo só `gastos_ops.py`; só há dois construtores de
`SpecialExpense` no `app/` (`gastos_ops.py:289` e `cancel_ops.py:192`) e dois chamadores de
`create_expense` (`gastos_write.py:74`, `desempenho_ops.py:641`) — os "três lugares" fecham.

Refutadas e corrigidas no lugar (parte 1):

- `navigation.tsx:470-474` → `:470-475` (o `isVisible` de Superadmin está na 475).
- `models.py:1841-1868` (`EventAcrescimo`) → `:1841-1875`; acrescentado que `_event_bv_total`
  não olha `bv_payment_status`.
- `vendas_ops.py:134-193` (`list_closed_sales`) → `:134-194`.
- "os valores de `PeriodFilter`" → `PeriodFilter` tem quatro valores (`30d` também), e
  `_resolve_period` aceita `30d`.
- Cenário 10 do verify dizia "rejeitá-lo/apagá-lo devolve ao valor anterior" → gasto aprovado não
  se rejeita (`reject_expense` exige pendente; a API devolve 409); só apagar devolve.
- Cenário 19 dizia que `_compute_drg` chamado direto é "o caminho do gêmeo Jinja" → não é:
  `_compute_drg` é uma função só, compartilhada, e recebe `gastos_extras` pronto; o gêmeo é a
  soma no corpo de cada view.

**Parte 2 — seção 3 (números), decisões e o 6a.** Todas as consultas N1–N11 foram rodadas pelo
atalho de leitura e **reproduzem**: N1 `0|0|0|32`; N2 (12 aprovados R$ 5.452,24, 1 pendente
R$ 2.500,00; julho 3/1.253,23, agosto 8/3.064,01 com 4 ligados a evento, setembro 2/3.635,00); a
leitura das 13 descrições (7 de luminária/presente = R$ 7.378,93; 2 flyers; 4 Uber nos eventos
398 e 430; total R$ 7.952,24); N3 (id 55, 14/07, R$ 1.817,91, "Outros", aprovado e pago, quatro
coisas na descrição); N4 (17 recorrentes, tabela sem coluna de categoria); N5 (1 BV, R$ 827,80,
evento 403, festa em 07/11, venda em 02/07, recebedor preenchido — e `bv_payment_status` =
`nao_pago`); N6 (orçamentos 461/533/392/464; vendas 51/37/49/58 com os mesmos totais); N7
(`161|234|53`); N8 (`247|170|213|247`; 163 de 234 com formulário, por `form_responses.event_id`);
N9 (0 campos; 6.251 clientes, 0 com `lead_origin`/`utm_campaign`; 1.576 respostas, nenhuma com
rótulo de canal — conferido abrindo o JSON `secao/campos`); N10 (`MARKETING` 0, `FINANCEIRO` 0,
`SUPERADMIN` 3, `COMERCIAL` 3); N11 (26, todos de junho em diante). Os números do verify também:
setembro = 58 vendas / R$ 453.490,40 pela regra de `list_closed_sales` → `billable_sales` → sem
`VIRTUAL` (refeita em SQL com `group_leader_id IS NULL` e `coalesce(sale_date, start_at)`: dá
igual ao SQL do N6, porque hoje não há satélite com valor nem venda sem `sale_date`); Marketing
aprovado de setembro = R$ 1.135,00; orçamentos de setembro = 464.

Decisões: D2, D3, D5, D8, D9, D15, D18, D20, D26 (dentro de D25–D29) e D30–D33 dizem o que o plano
cita (`docs/specs/PLANO_BACKLOG_SETEMBRO.md:84-111`); as citações literais da seção 1 batem palavra por
palavra (`:90`, `:91`, `:111`, `:146`, `:162-170`); fatos 2 e 4 do PLANO (`:33`, `:44`) conferem.

Contra o `6a-marketing-canal-do-cliente.md` (seções 4.1–4.6 e 9, lidas hoje): `CANAIS_AQUISICAO`,
os oito códigos, `canal_ops.py` com `canais()`/`canal_label()`/`normalizar()`, as colunas
`acquisition_channel` (`String(40)`), `acquisition_detail`, `acquisition_informed_by`
(`orcamento`|`formulario`|`manual`), `orcamento_history.acquisition_channel`, a chave
`canal_aquisicao`, o 400 `fields.canal_aquisicao = "Canal inválido"`, o `PATCH
/api/events/<id>/comercial` ("ausente não mexe; `null` grava"), "filtro por canal fica para o 6b",
os ≈ 2,3 orçamentos por cliente (N5 de lá), a Q3 (BV × canal parceiro), a Q5 (EducaManto,
recomendado A) e a Q7 (eventos já na agenda) — tudo como o 6b descreve.

Refutadas e corrigidas no lugar (parte 2):

- "último orçamento e último gasto de 30/09 à noite" → fim da tarde: 20h43 e 19h34 **UTC**
  (`created_at` é `datetime.utcnow`), 17h43 e 16h34 de Brasília.
- N7 "234 eventos com venda de junho em diante" → o recorte da consulta é pela data da **festa**.
- "o texto do 6a cita esta como `special_expenses.canal_aquisicao`" → o 6a escreve
  `special_expenses.canal` (seções 4.2 e 9 dele).
- "`canais: [{codigo, rotulo}]` — mesmo formato do 6a" → o `canais` do 6a tem três chaves
  (`codigo`, `rotulo`, `detalhe_rotulo`).

**Parte 3 — verify, vizinhos (1b, 1c, ENCAVALAMENTO) e o que o plano não citava.** De pé: o
molde `cen_04_reembolso` (`verify_256.py:270`), o `limpar()` (`:526`) e `"mode": "local"`
(`:223`); `scripts/validar_startcommand.py` existe; `api_login_required` devolve 401
(`app/api_utils.py:45-58`); `marketing_read` está importado (`app/api/__init__.py:59`); `Table`
exportado no `@manto/ui` (`index.ts:43`); `PATCH /api/events/<id>/comercial` existe
(`agenda_write.py:1109`); `list_closed_sales` não olha a marca da 303; `dre.total` existe no
payload (`financeiro_read.py:500-503`) e a Planilha tem `totals.total` (`:731`); a tela de
Comissões recorta pelo mês da venda (`comissoes_ops.py:297-316`), como a Q2 afirma;
`CalendarEvent.client_id` serve para "contratante distinto" — nos 247 eventos com venda ele
coincide com o `EventClient` (213 com cliente, nenhum só em `event_clients`, nenhum divergente);
o que a seção 9 atribui ao 1b (`:1081`, `:1106-1108`, `build_kpis(..., cancelados=())` em `:524`,
`dre_ops.gastos_extras_do_periodo` em `:511`) e ao 1c (`:1060-1064`) está escrito lá; as contas
da seção 10 fecham (49 tarefas; 9 + 5 + 5 arquivos; 21 cenários). Nenhum verify existente quebra:
`verify_256.py` e `scripts/db/verify_177_…` conferem chaves por presença, não por igualdade, e o
endpoint antigo da Desempenho não muda.

Refutadas e corrigidas no lugar (parte 3):

- Q4, opção C: "o Comercial já vê o total vendido no painel dele" → o vendedor vê **só as
  próprias vendas** (`_resolve_vendas_scope`, `financeiro_read.py:82-106`: `seller_id =
  current_user.id`); o total da empresa é do Financeiro e do Superadmin. **Muda a base da Q4**: a
  opção C dá ao Comercial um número (faturamento da empresa por canal) que ele não vê hoje.
- "os cenários 7, 8 e 11 só rodam com `FLASK_ENV=development`" → quem cala o e-mail é
  `MAIL_SUPPRESS_SEND` / `_suppress_mail()` (banco em `localhost`), não o `FLASK_ENV`.
- "Fila de migrations: 1b, 2b, 4a, 4b, 6a e este" → faltavam o 4c (virou "sim") e o 2a
  (condicional), conforme a seção 5.1 do `ENCAVALAMENTO.md`.

**Parte 4 — (retomado em 02/10) reconferência do que mudou depois do fecho e do que o plano não
citava.** Nada das partes 1 a 3 foi refeito; foi feita uma amostra para confirmar que o registro
vale (as citações acrescentadas na própria conferência — `desempenho_ops.py:700-708`,
`gastos_ops.py:333-336`, `gastos_write.py:110-111`, `config.py:100-118` e `:253`,
`email_service.py:968`, `verify_256.py:52-55`, `financeiro/routes.py:205` e `:235`,
`orcamento_read.py:186-194`, `models.py:1539` — abrem todas no trecho descrito; `_resolve_period`
e `list_closed_sales` relidos por inteiro; N1, N2, N5 e N7 rodados de novo, mesmos números). O
6a foi relido, porque foi editado depois do fecho daqui (07h45).

Refutada e corrigida no lugar (parte 4):

- Seção 4, Backend 1: "o texto do 6a cita esta como `special_expenses.canal`" → deixou de ser
  verdade: o 6a foi acertado e hoje escreve `special_expenses.acquisition_channel` nas seções 4.2
  e 9 dele. A ressalva saiu; os três nomes de coluna batem nos dois planos.

**O que faltava e foi acrescentado** (cada trecho marcado no lugar):

1. `_event_bv_total` soma o BV **devido** e não olha `bv_payment_status` (seções 2 e 4); o rótulo
   "BV pago a parceiros" do topo da aba virou "BV de parceiros (devido, pago ou não)". O único BV
   do espelho está `nao_pago`.
2. `orcamento_history.created_at` é UTC e o Histórico filtra cru: o corte mensal de orçamentos
   herda o deslocamento de 3 horas (seção 4, depois da tabela do núcleo).
3. `_resolve_period`: aceita `30d`, não tem limite de dias e engole data inválida (seção 4,
   Contratos e Frontend).
4. Custo escondido da Q2 em B ou C: a lista de eventos da DRE não é função — está escrita no
   corpo das duas views, e o `dre_ops` do 1b não a extrai (seção 4, "O que NÃO fazer"). **Pesa na
   Q2**: A reusa o que existe; B e C obrigam a tocar os gêmeos ou a copiar o filtro.
5. Cenário 4 do verify vale com a Q3 em A; cenário 10 sem "rejeitar aprovado"; cenário 19 com o
   caminho certo do gêmeo Jinja (seção 6).
6. O cenário 11 precisa de `MARKETING_AGENT_TOKEN` no processo do verify, e a trava de e-mail é a
   do banco local (seção 6, portões).
7. Reclassificar o lançamento 55 para Marketing faz dele o "gasto manual de Google Ads de julho"
   para o `_manual_expense` (seção 10).
8. Mais três textos que citam o Jinja de Gastos que não existe (`gastos_write.py:154-156`,
   `gastos_read.py:98`, `docs/05:212`) (seção 2).
9. (retomada) Quem mais lê `special_expenses` além da tela de Gastos: o contexto do auditor de
   marketing, com um segundo serializador (`_serialize_expense`); o auditor financeiro e a skill
   `financeiro`; o custo e a lista de gastos do evento (API e gêmeo Jinja `event_detail`); a
   Planilha de Pagamentos (API e gêmeo Jinja); a exclusão de evento, que desvincula o gasto; o
   Figurino. Nenhum quebra, nenhum precisa do canal (seção 2).
10. (retomada) Apagar gasto tem regra própria na view — Financeiro/Superadmin sempre, autor
    enquanto pendente — e `gastos_ops.can_delete_expense` não tem chamador (seção 2). O cenário 10
    do verify e a limpeza ("como Superadmin") continuam certos.
11. (retomada) `.claude/skills/financeiro/SKILL.md` lista as colunas de `special_expenses` e
    precisa ganhar a nova (seção 5).
12. (retomada) A Q1 do 6a, opção C, cria uma nona entrada "só da equipe" na constante
    (`nao_perguntado`): o `<select>` do gasto tem de pulá-la e a aba ganha uma linha a mais
    (seção 9).
13. (retomada) O cenário 12 do verify deixa linhas no `EventLog` e muda
    `acquisition_informed_by`; a limpeza tem de cobrir (seção 6).

Procurado e **não** encontrado (retomada): outro verify que quebre — `verify_256.py`,
`scripts/db/verify_177_…`, `verify_189_…` (só `/api/gastos/recorrentes`) e `verify_203_…` (cria
gasto de categoria "Outros", sem canal) passam como estão; gêmeo Jinja de Gastos Extras ou da
Desempenho (não há: `app/gastos/` só tem o núcleo e um `__init__.py` vazio, e `app/marketing/`
não tem nem nunca teve `routes.py` — a Desempenho da 256 nasceu só em React); tabela
nova ligada ao evento (o plano cria uma coluna em `special_expenses`, nada no caminho de
`_clear_event_side_tables` nem do `sumico_ops`, que não cita gasto).

**Não conferido**

- Produção: contagens de N1, N2, N5, N9 e N10, o env `MARKETING_AGENT_TOKEN` no Render e se o
  dono já criou a pergunta no editor de formulários — só leitura do espelho de 30/09 foi feita.
- Os nomes do 6a (constante, funções, colunas, chaves): batem com o texto do 6a de hoje, mas o
  6a está em revisão e ainda não é código; reconferir antes do specify. (Relido na retomada, com
  o 6a das 07h45 de 02/10: continuam batendo, e a única divergência — o nome da coluna do gasto —
  foi acertada lá.)
- O que o 1b "vai entregar" (`cancelados=`, `dre_ops`): é plano, não código.
- Comportamento de tela (o `<select>` que some, a aba com bundle antigo, 375 px): depende de
  rodar o app; fica para o portão "tela aberta".

**Para o revisor de negócio.** As correções mexem na base de três dúvidas: **Q4** (opção C, acima);
**Q2** (o custo técnico de B e C, item 4); **Q3** (o BV da aba é o devido, não o pago — o texto
"pagou BV" do título da Q3 descreve um caso que o sistema hoje não distingue). E a premissa 14
(retido no faturamento do canal depois do 1b) é regra de dinheiro derivada de D30–D33: cabe ver se
fica como premissa ou vira pergunta. Nenhuma "Resposta do dono" estava preenchida; nenhuma foi
tocada. Da retomada, mais um ponto: a **Q1 do 6a em C** ("Não perguntei", só da equipe) muda o
que a aba mostra (uma nona linha, separada de "Sem canal informado") e a lista do gasto — está
descrito na seção 9 como consequência, sem decidir nada; se a linha "Não perguntei" deve aparecer
na aba ou somar em "Sem canal informado" é escolha de negócio, e cabe ver se vira pergunta ou
fica como premissa. As quatro dúvidas daqui (Q1–Q4) não mudam de base com a retomada.

**Fecho (retomado em 02/10).** Afirmações conferidas e de pé: **205** (189 das partes 1 a 3 +
16 da parte 4, que são as dos trechos acrescentados e as do 6a relido). Refutadas e corrigidas:
**14** (seis na parte 1, quatro na parte 2, três na parte 3, uma na parte 4). Acrescentadas: 13.
Na retomada nenhuma "Resposta do dono" estava preenchida (nem aqui, nem no `DUVIDAS.md`); nenhuma
foi tocada. Os números de linha **deste** arquivo andaram de novo — a seção 2 ganhou ~25 linhas —
e quem cita o 6b por linha (o 1c cita `:130-131` e `:477`) deve reabrir.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio: o plano contra D1–D36, a lista do que o dono já contrariou e as respostas de
30/09; cada dúvida da seção 7 contra o código, o espelho e as decisões; e as seções 4 e 8 atrás
de regra de negócio escrita como se já estivesse decidida. Gravado por partes. Nenhuma "Resposta
do dono" estava preenchida (nem aqui, nem no `DUVIDAS.md`); nenhuma foi tocada.

**Atenção à numeração.** As dúvidas foram reordenadas da mais importante para a menos e ganharam
uma. O bloco "Conferência de código" acima cita os números **antigos**; a correspondência é:

| Antes | Agora | Dúvida |
|---|---|---|
| Q2 | **Q1** | mês da venda ou mês da festa |
| Q1 | **Q2** | canal obrigatório no gasto, e a opção "Geral" |
| Q3 | **Q3** | BV de evento que não está no canal parceiro |
| — | **Q4** | (nova) cachê de permuta e cortesia entra no gasto da aba? |
| Q4 | **Q5** | quem vê a aba |

Quem cita as dúvidas do 6b por número e **não** foi editado aqui (este papel só escreve neste
arquivo): o `DUVIDAS.md` (gerado da seção 7 — precisa ser gerado de novo: hoje diz "4 dúvida(s)"
e traz os títulos antigos) e o `ENCAVALAMENTO.md` (`:510`, "6b-Q2 (mês da venda ou mês da
festa?)" → agora é a 6b-Q1; `:582`, "**Q2** … · **Q1** …" → agora Q1 e Q2, nessa ordem, e o item
passa a ter 5 dúvidas; `:507`, "6a-Q3 × 6b-Q3", continua certo).

**1. Decisões (D1–D36, o que o dono contrariou, respostas de 30/09).** Relidas no
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`). O desenho respeita: D8 (as peças 2 e 3, e o BV como
custo do canal parceiro — a Q3 só trata o evento com BV que **não** está nesse canal, caso que a
D8 não cobre); D9 (a lista é lida do 6a, sem segunda lista; "anúncio e orgânico juntos" vale para
o gasto: Meta Ads → "Instagram ou Facebook"); D2 (o BV somado é o gravado no evento, que a 3a
acerta); D3 e D5 (faturamento depois do desconto; venda de vários dias conta uma vez, no 1º dia);
D15 (o retroativo do BV muda o custo de meses passados — seção 9); D18 (evento marcado "sumiu do
Google" continua contando); D20 (comprovante e "Pago" não são condição para o gasto contar);
D30–D33 e "o retido conta como venda" (premissa 14). As respostas de 30/09 (comissão paga não
segura evento no sync; vaga automática do técnico; retenção à mão até a 2ª entrega) não encostam
neste item. **Nenhum conflito com decisão encontrado; nenhum desenho precisou ser corrigido.**
Nenhuma das cinco dúvidas reabre decisão.

**2. As dúvidas, uma a uma.**

- **Q1 (era Q2 — mês da venda × mês da festa).** Negócio; nem o código nem o espelho respondem
  (o Dashboard Comercial e Comissões usam o mês da venda, a DRE o da festa — as duas contas
  existem). Subiu para o primeiro lugar: muda todos os números da aba. O custo de B e C que a
  conferência de código achou (a lista de eventos da DRE não é função) entrou no "Recomendado" e
  nas opções, em linguagem do dono ("a feature cresce: passa a mexer na conta da DRE"). A linha
  "em qualquer opção" ganhou o BV (entra no mês do evento dele).
- **Q2 (era Q1 — canal obrigatório no gasto).** Negócio. O título tinha duas perguntas ("…é
  obrigatório? E o gasto que não é de um canal só…?"); virou uma só. A linha "em qualquer opção"
  agora diz o que acontece com o que já existe (os 13 gastos ficam sem canal até serem editados à
  mão; o sistema não adivinha) e com o gasto do auditor (nasce com canal).
- **Q3 (BV fora do canal parceiro).** Negócio. Reescrita por três motivos: (a) o título dizia
  "pagou BV", e a conferência de código mostrou que a aba soma o BV **combinado**, pago ou não;
  (b) a pergunta só falava do evento "marcado em outro canal", e o caso que mais vai acontecer é
  o evento **sem canal** com BV — o único BV do espelho (evento 403) está assim, e os BVs do
  passado que a 3a trouxer (35 orçamentos com BV desde junho, recontado hoje) caem todos em
  eventos sem canal; (c) as opções não diziam para onde vão o faturamento e o cliente. A
  recomendação (A, leitura literal da D8) foi mantida.
- **Q5 (era Q4 — quem vê).** Negócio (quem vê faturamento e BV da empresa). Mantida, com a
  correção que a conferência de código já tinha feito na opção C. "Quanto pagou de BV" virou
  "quanto deve de BV" (mesmo motivo da Q3). Foi para o fim: hoje ninguém tem o papel Marketing e
  só os três Superadmins abrem a tela (N10) — a resposta só pesa quando o papel for dado a alguém.

Nenhuma dúvida era técnica; nenhuma já estava decidida; nenhuma era respondida pelo código ou
pelo espelho. **Removidas: nenhuma.**

**3. Regra de negócio escrita como já decidida (seções 4 e 8).**

- **Virou pergunta — a Q4 (nova).** A premissa 4 dizia que o cachê de permuta/cortesia (a linha
  "Custos de Marketing" da DRE) "não entra na aba". É regra sobre o que a tela chama de gasto de
  marketing, e o tamanho não é pequeno: medido hoje no espelho pela mesma conta da DRE, são 14
  eventos e **R$ 20.490,00** de junho a setembro, contra R$ 5.452,24 de Gasto Extra de Marketing
  aprovado (N11, com a consulta). A proposta do plano ficou como "Recomendado" (A: não entra, e o
  número se chama "Gastos Extras de Marketing"); B é uma linha própria sem canal; C, um campo novo
  no evento. A seção 4 diz o que B e C mudam no núcleo; o cenário 3 do verify ganhou a conferência
  de B contra a DRE (setembro: R$ 4.510,00).
- **Conferida e mantida como premissa — a 14 (cancelado e retido).** A conferência de código
  pediu para ver se virava pergunta. Não virou: é a D33 ("o retido conta como venda", afirmada
  pelo dono contra a proposta oposta) aplicada à aba, e o "soma no faturamento, não conta como
  evento nem como cliente" é o que o plano do 1b faz no Dashboard Comercial (`1b`, seção 4: o
  retido soma no total vendido; eventos fechados e ticket médio só com venda viva). Perguntar
  seria reabrir a D33. A premissa ganhou essa justificativa e a ressalva da Q1 em B (segue a DRE,
  D30).
- **Mantidas como premissa, por seguirem regra que já existe** (não são proposta nova): gasto
  conta quando aprovado e pela data do gasto, pendente fora (5 — é a regra da DRE; o pendente
  aparece em aviso com o valor); "evento" é a venda fechada do Dashboard Comercial, sem Loja
  Virtual (9); faturamento com BV e nota dentro (10); quem lança e quem corrige o gasto (21 —
  é o RBAC de Gastos Extras de hoje, sem permissão nova; registrado na 28).
- **Mantida como premissa, com dúvida considerada e descartada — a 11 (o que é "cliente" no
  custo por cliente).** A alternativa seria dividir só por cliente **nova**. Não foi perguntado:
  a D9 já tem o canal "Já fui cliente da Manto" para quem volta, e o 6a pergunta ao dono o que
  fazer quando a cliente que volta é marcada em outro canal. Se o dono discordar, é trocar o
  divisor — pouco retrabalho.
- **Texto do desenho que escrevia a Q3 como decidida:** a linha "BV" da tabela do núcleo dizia
  "entra só na linha do canal parceiro". Agora diz que isso é a Q3 em A, o recomendado.

**4. O que faltava.**

- **Pergunta acrescentada:** a Q4 (acima). Foi a única. Para cada história — canal no gasto (P1)
  e aba "Por canal" (P2) — foram repassados: quem pode (Q5 e premissas 21/28), o que acontece com
  o dinheiro (Q1, Q3, Q4, premissas 5, 10 e 14), o que já existe no banco (Q2, linha "em qualquer
  opção"; premissa 13), o que cliente e elenco veem (nada: nenhuma rota pública nem do portal) e
  o que muda nos relatórios (a DRE e o Dashboard Comercial não mudam; a aba é recorte).
- **Premissas acrescentadas (26 a 28):** "Não perguntei" como linha própria, se o dono escolher
  no 6a a opção que cria essa resposta — a conferência de código perguntou se isso era escolha de
  negócio; não virou pergunta porque a própria opção do 6a já promete ao dono que "o relatório
  separa 'não perguntei' de 'esqueci'" (26); os nomes dos números de topo (27); e o RBAC do canal
  no gasto dito às claras (28).
- **Premissas completadas:** a 10 (o BV é o combinado, pago ou não, no mês do evento); a 12 (se
  o dono escolher no 6a "EducaManto fora da medição", os eventos EducaManto também saem da aba e
  o total deixa de bater com o Dashboard Comercial nessa diferença); a 13 (a aba mostra "Canal
  informado desde DD/MM/AAAA" — a recomendação do 6a sobre os eventos já na agenda promete esse
  texto e o desenho daqui não o tinha; entrou também na seção 4, Frontend).
- **Viradas premissa:** nenhuma dúvida da seção 7 virou premissa.

**5. Numeração e fecho.** Q1 a Q5, sem buracos, na ordem de quanto cada uma muda os números;
todas com "Por que importa", "Recomendado" com motivo, opções excludentes (A–C ou A–D), "Resposta
do dono" em branco e título terminando em "?". As referências às dúvidas nas seções de 0 a 10
foram trocadas para os números novos (18 lugares); as do bloco "Conferência de código" ficam com
os antigos (tabela no começo deste bloco). As referências às dúvidas **do 6a** que este revisor
escreveu são pelo assunto, não pelo número — o 6a ainda está em revisão e pode renumerar; as que
já estavam no texto (seção 9: "Q1 dele, opção C") não foram mexidas e devem ser reconferidas
quando a revisão do 6a fechar.

**Não conferido por este revisor:** o estado da produção (os números são do espelho de 30/09); o
texto final do 6a (lido às 12h de 02/10, com a seção 7 dele ainda sem bloco de revisão de
negócio); e o que o 1b "vai fazer" com o retido no Dashboard Comercial, que é plano, não código.

**Resumo:** removidas 0 · acrescentadas 1 (Q4) · viradas pergunta 1 (premissa 4 → Q4) · viradas
premissa 0 · reescritas 3 (Q1, Q2 e Q3; a Q5 só teve ajuste de texto) · conflitos com
decisão 0 · premissas novas 3 (26–28) · **5 dúvidas ao final**.

### Crítica de completude — 02/10/2026

Crítico de completude: a lista de verificação da rodada (classes de cenário, papéis, gêmeos Jinja,
e-mail e Google, deploy cruzado, caminho de exclusão, migration, docs, mobile, tamanho) passada
contra o plano e, onde a resposta dependia do código, contra a base (`main` em `f6ad283`). Nada do
que existia foi reescrito; cada acréscimo está marcado no lugar com "*(Crítica de completude,
02/10.)*". Gravado por partes. Nenhuma "Resposta do dono" estava preenchida; nenhuma foi tocada.

**Lacunas preenchidas** (na ordem em que foram gravadas):

1. **Verify, cenário 12 — o `PATCH …/comercial` só com o canal zeraria uma venda real do
   espelho** (seção 6). O endpoint regrava os onze campos da venda a partir do corpo e
   ressincroniza a comissão; "ausente = não mexe" só vale para a chave do canal. O corpo tem de
   ser o bloco inteiro relido; a restauração confere venda e comissão por conexão separada; o
   `EventLog` "Editou os valores comerciais" entra na limpeza.
2. **Verify, cenários 22–25 e os usuários do verify** (seção 6). Faltavam: a prova positiva do
   papel `MARKETING` (o cenário 1 só usa Superadmin); o "deve falhar" de `FINANCEIRO`, `CASTING`,
   `ARTISTA_3D` e da sessão do portal (401 — o portal não é `flask_login`); o período vazio; e a
   rodada do auditor depois de o canal do gasto ter sido trocado à mão (o canal fica: a rodada só
   escreve o valor). Não há `MARKETING` nem `FINANCEIRO` ativo no espelho: o verify cria os seus.

*(Retomado em 02/10.)* O revisor anterior foi cortado depois de gravar as lacunas 1 e 2; o bloco
"Bordas que o desenho não dizia" (seção 4, Backend) já estava em disco e não estava registrado
aqui. Não foi refeito: foi conferido contra a base e registrado como lacuna 3. A partir da 4, o
que esta retomada acrescentou.

3. **Bordas do desenho** (seção 4, depois do endpoint): "hoje" é o de São Paulo
   (`datetime.now(TZ_SP).date()`, conferido em `financeiro_read.py:136-137`); o canal nunca
   derruba a rodada do auditor (`.get()` no mapa); a rodada não desfaz canal trocado à mão;
   código fora da lista vira linha própria; não há fechamento de mês; `avisos` e "Canal informado
   desde" saem do mesmo conjunto das linhas — evento com exclusão solicitada conta até ser
   cancelado (conferido: `list_closed_sales`, `vendas_ops.py:134-194`, não olha
   `deletion_requested_*`); o mapa da migration vai literal. O bloco citava uma "premissa 29" que
   não existia.
4. **Premissas 29 e 30** (seção 8): sem fechamento de mês (a que o bloco citava); e a troca de
   canal do gasto entra no detalhe do log de auditoria, que hoje só grava o valor
   (`gastos_ops.py:438-440`).
5. **A página não vira aba "sem alteração interna"** (seção 4, Frontend): consulta da 256,
   seletor de semanas, subtítulo e estados de carregando/erro estão no corpo da página
   (`MarketingDesempenhoPage.tsx:343`, `:346`, `:398-427`) e descem para dentro da aba deles; a
   consulta antiga só dispara com a aba aberta.
6. **Cache entre telas** (seção 4, Frontend): `staleTime` de 30 s sem refazer no foco
   (`queryClient.ts:39-40`); as mutações de Gastos passam a invalidar também a consulta da aba.
7. **O que a Q5 em B, C ou D muda na tela** (seção 4, Frontend): menu (`navigation.tsx:242`),
   rota sem guarda (`App.tsx:119`), a aba "Anúncios e posts" escondida de quem não tem o papel, e
   os campos de dinheiro `null` em B.
8. **Texto que passa a mentir no menu**: a dica da Desempenho (`navigation.tsx:241`).
9. **`canal_aquisicao=""`** (seção 4, Contratos): o `<select>` vazio manda string vazia no
   multipart; vale `null`, não "Canal inválido"; com a Q2 em B ou C é o caso do 400 de
   obrigatoriedade.
10. **Docs** (seção 4, Docs): onde vai a definição dos números no `docs/04` (que não tem seção de
    Marketing: §2, ao lado das invariantes de relatório financeiro, `:363-369`); o §3 do
    `docs/04` mente sobre o `routes.py` de Gastos (`:376-378`); e a linha `docs/05:212` (o
    re-export) é dívida já quitada a riscar.
11. **Verify, cenário 26 — recortes herdados com estado fabricado** (seção 6): evento marcado
    "sumiu do Google" (303), com exclusão pedida (224), cancelado e satélite com canal. O espelho
    não tem nenhum desses estados (contado hoje), e o cenário 2 só compara o que existe; o
    cenário grava e desfaz cada marca por SQL, como o `verify_303.py:1202`.
12. **Arquivos** (seção 5): `navigation.tsx` entra (dica e, na Q5 em C ou D, o `isVisible`); o
    `lib/gastos.ts` ganha a invalidação nas seis mutações. Frontend interno: 6 arquivos.
13. **Constituição XIV dita às claras** (seção 4, Bordas): nenhuma env, link ou escrita externa
    nova; o único efeito de fora é o e-mail que `create_expense` já manda.
14. **Tamanho** (seção 10): a estimativa era de 21 cenários e 5 arquivos de frontend; refeita
    para 26 cenários e 6 arquivos — **~57 tarefas, continua M** — e com o quanto cada resposta
    fora do recomendado acrescenta (Q1 em B/C e Q4 em C fazem o item virar G).
15. **Carimbo da migration** (seção 4, Backend 1): junção por
    `marketing_ad_spend_batches.special_expense_id` (`models.py:2856`) e só em gasto que ainda é
    de categoria Marketing — o único outro escritor de `category` é o `edit_expense`
    (`gastos_ops.py:421`; conferido com `git grep`), e ele pode ter tirado o gasto do lote de
    Marketing.

**Passado pela lista e sem lacuna** (o plano já respondia; nada acrescentado):

- *Cenários*: erro (400/403/404 com bundle novo e backend velho, seção 4 Contratos), vazio
  (cenários 5 e 24), concorrência (dois `PATCH` no mesmo gasto e rodada × edição à mão, Bordas e
  cenário 25), cancelado (premissa 14), "sumiu do Google" (premissa 9, D18), grupo (premissa 9 e
  Bordas), evento vindo do Google (Bordas: nasce sem canal, Q7 do 6a), recorrente e pagamento
  programado (N4, premissa 15 — `recurring_expenses` não gera `SpecialExpense`: os dois únicos
  construtores são `gastos_ops.py:289` e `cancel_ops.py:192`), passado (premissas 13 e 29).
- *Papéis*: Superadmin (1), Marketing (22), Comercial e Figurino (13), Financeiro, Casting,
  Artista 3D e portal (23), público/sem sessão (13); quem lança e quem corrige o canal do gasto
  (premissas 21 e 28). Revendedor EducaManto e Ensaio caem no mesmo 403 (o gate é lista de
  permitidos, `marketing_read.py:25-28`), sem cenário próprio.
- *Gêmeos Jinja*: nenhum dos dois lados muda — Gastos Extras e Desempenho não têm Jinja; DRE,
  Planilha e `event_detail` (os que têm) só leem `special_expenses` e não precisam do canal
  (seção 2 e conferência).
- *Caminho de exclusão*: nenhuma tabela nova; a exclusão do evento desvincula o gasto
  (`calendar/routes.py:293`) e a de usuário só zera aprovador e reembolsado
  (`app/admin/user_ops.py:438-439`) — o canal sobrevive aos dois; o `sumico_ops` não toca gasto.
- *Deploy cruzado*: campos novos opcionais no TS, "ausente = manter" no `PATCH`, aba que mostra
  o erro dela sem derrubar a outra, migration aditiva no `startCommand`.
- *Mobile*: nada no portal nem no público; a 375 px está no portão "tela aberta".

**Não conferido por este crítico:** a produção (nada lido de lá); o texto final do 6a (relido
pela conferência às 07h45; os nomes que este bloco usa são os de lá); o comportamento real das
abas no navegador (fica para o portão "tela aberta").

**Fecho (retomado em 02/10).** Lacunas preenchidas: **15** (2 do crítico anterior, 1 dele
registrada agora — as Bordas — e 12 da retomada). Perguntas novas na seção 7: **nenhuma** — as
lacunas eram técnicas ou consequência de resposta que o dono ainda vai dar (Q2, Q5); a única com
cara de regra, "fechar o mês", ficou como premissa 29 por ser o que todo relatório do sistema já
faz. Nenhuma "Resposta do dono" estava preenchida; nenhuma foi tocada.

### Respostas do dono aplicadas — 06/10/2026

Nenhuma das cinco dúvidas daqui foi respondida; as cinco "Resposta do dono" seguem em branco e
nenhuma foi tocada. Onze respostas de outros planos chegaram (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`,
bloco "Respostas de 06/10/2026"); duas mudam a conta desta aba, as outras foram passadas uma a
uma.

**O que muda a conta**

- **3a-Q1 = B** — o BV nasce na calculadora e acompanha o valor final na mesma proporção. Na aba,
  o BV do evento vivo continua sendo `_event_bv_total`, mas o texto deixou de chamá-lo de
  "combinado": é o **gravado**, já proporcional, e a aba **lê, não recalcula** (seção 4, tabela
  do núcleo e "O que NÃO fazer"; premissas 10 e 27). Vale também para o desconto da 3b (seção 9).
  O verify ganhou, no cenário 4, a prova de que a coluna é a soma do gravado e a mutação do
  `amount_brl`.
- **1b-Q2 (A, com regra)** — cancelado o evento, o BV cai; se sobra multa, sai proporcional ao
  retido. Troca o "BV que o dono negociar no cancelamento (D26)" da premissa 14. A aba ganhou o
  **ramo do cancelado** (seção 4): o retido entra no faturamento da linha do canal do evento e o
  BV proporcional entra no BV, os dois no mês do cancelamento, lidos do 1b
  (`cancelados_do_periodo`, `bv_da_planilha`), sem contar evento nem cliente; o contrato ganhou
  `avisos.cancelados` e o texto da aba, a frase "inclui R$ X retidos e R$ Y de BV de N
  cancelamento(s)". O "ficam na data original" da resposta foi lido como a data de **pagar**
  (a Planilha), que a aba não segue nem para evento vivo; a aba põe o BV junto do retido, como a
  DRE do 1b (D30) — premissa 14 e a linha "em qualquer opção" da Q1. Verify: cenário 27 novo
  (exemplo do 1b: BV 200, retido 400 de 2.000 → 40 na aba, nada no mês da venda; "Tudo" → 0; BV
  já pago → o pago), cenário 2 contra o total vendido com retido, cenário 26(c) apontando para o
  27.

**O que encosta sem mudar a conta**

- **3a-Q2 = A, com alerta** — o BV do orçamento ligado a venda digitada à mão não entra sozinho:
  o que a comercial não lançar no evento não aparece na aba (premissa 10, seção 9).
- **3a-Q3 = A** e **1b-Q3** — "deixa como está os do passado": premissa 31 nova (a aba não tem
  retroativo próprio; o BV antigo é o gravado; o cancelado `legado` entra com o que o 1b der).
  A **3a-Q4** (lista do BV do passado) segue sem resposta: N5, Bordas, premissa 29 e seção 9
  deixaram de dar o retroativo como certo.
- **3a-Q5 = B** e a **regra do PIX** de quem recebe o BV — mudam o lançamento e a Planilha, não
  esta conta (premissa 10, seção 9).
- **1b-Q1 = C** (e 3b-Q6) — cancelar o 1º dia cancela todos; cancelar um dia sozinho diminui a
  venda do principal. A aba lê o principal como o 1b deixar (premissa 9); o risco de o 1b não
  encolher o BV do acréscimo junto ficou anotado na seção 9, para o specify do 1b.
- **1b-Q4** (cachê pago não cancela; multa ao elenco) e **1c-Q3** (ensaio cancelado junto) — não
  encostam: cachê não é custo desta aba (salvo a Q4 em B, só permuta) e ensaio não entra.
- **1d-Q1** — não encosta.

**Dúvidas.** Reescritas sem mudar a numeração: **Q1** (a linha "em qualquer opção" diz onde cai o
cancelado com multa e o BV proporcional dele) e **Q3** ("Por que importa": o BV do passado deixou
de ser certo — 3a-Q4 — e o de daqui para a frente nasce na calculadora, e o evento de venda
digitada só tem alerta; "Recomendado": a descrição do BV que o dono deu em 06/10 reforça o aviso
da A; "em qualquer opção": BV gravado e proporcional, e o do cancelado). Perguntas novas:
**nenhuma**. Duas foram consideradas e ficaram como premissa: o mês em que o BV do cancelado
pesa na aba (é recorte de relatório, não data de pagamento, e segue o que D30/D33 já fixaram para
a DRE e a venda — premissa 14); e avisar na aba o BV de orçamento que não chegou ao evento (o
alerta é da 3a, na hora de lançar; a aba mostra o gravado — premissa 10). Se o dono discordar de
qualquer das duas, é só dizer.

**Varredura de redação velha** (seções 0 a 10): "combinado" (premissas 10 e 27, Q3), "BV que o
dono negociar (D26)" (premissa 14), "retroativo da D15" dado como certo (Bordas, premissas 29 e
seção 9), "os BVs do passado que o item 3a vai trazer" (Q3), "~21 cenários" e "5 de frontend" na
seção 10 (restos de antes da crítica de 02/10). Os blocos de 02/10 desta seção 11 ficam como
foram escritos: são registro, e o que dizem de "combinado" e "negociado" é anterior a 06/10.

**Conferido nesta rodada.** Pelo atalho de leitura: o único BV do espelho continua o do evento
403 — R$ 827,80, `nao_pago`, venda de R$ 8.278,00 em 02/07 (10% da venda cheia, o que a premissa
31 cita); zero eventos cancelados no espelho (com ou sem venda). No plano do 1b (seções 4, 6 e 7,
lidas hoje): `event_cancellations` / `event_cancellation_bvs` com `negotiated_amount`,
`cancelados_do_periodo` por `cancelled_at` como fonte única, `bv_da_planilha` ("BV pago nunca
some"), o exemplo do verify (venda 2.000, BV 200, pago 1.000, devolvidos 600, parceiro 40) e a
frase da 1b-Q2 "na DRE os dois já contam no mês do cancelamento (D30)". No plano da 3a (seção 7):
as cinco respostas e leituras como o enunciado as resume.

**Não conferido.** Os planos do 1b e da 3a estavam recebendo as respostas de 06/10 em paralelo:
os nomes do 1b usados aqui (`cancelados_do_periodo`, `bv_da_planilha`, `negotiated_amount`) são os
do texto de 02/10 e podem mudar — reconferir antes do specify. Nada disso é código ainda. O
`DUVIDAS.md` é gerado da seção 7 e precisa ser regerado
(`docs/backlog/ferramentas/gerar_duvidas.py`) — a Q1 e a Q3 mudaram de texto; este papel não o
regerou.

**Resumo:** dúvidas respondidas aqui 0 · reescritas 2 (Q1, Q3) · novas 0 · premissas novas 1
(31) · premissas reescritas 6 (9, 10, 14, 23, 27, 29) · verify: cenário 27 novo, cenários 2, 4 e
26 ajustados (27 ao todo) · tamanho **M, ~60 tarefas** (+3).

### Conferência das respostas de 06/10/2026

Revisor adversarial, depois do bloco acima. Cada resposta de 06/10 que toca este plano foi relida
nas palavras do dono (seção 7 do 3a, do 1b, do 1c e do 1d; bloco "Respostas de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md`) e procurada no plano inteiro, lendo os trechos (frase quebrada
em duas linhas não casa com grep). As cinco "Resposta do dono" daqui seguem `_(em branco)_`;
nenhuma pergunta aberta ganhou resposta; não há linha "Leitura" neste plano.

**Infidelidades corrigidas**

- **3a-Q3 e 1b-Q3 aplicadas à aba (premissa 31).** As duas respostas são sobre **comissão** (a já
  paga fica; a paga errado fica para trás), e a premissa as fazia valer "para o que a aba lê". A
  citação da 1b-Q3 vinha cortada ("vamos deixar […] para trás"): o corte tirava justamente
  "tudo de comissão que foi pago errado no passado" e a exceção "a não ser que deveria ter pago
  mais e paguei de menos". Reescrita: as duas falam de comissão, que a aba não mostra, e não
  mudam a conta; o passado da aba é o que está gravado (premissa 13); a lista da D15 é a 3a-Q4.
- **"Só daqui para a frente" dado como certo (seção 9, 3a; e N5).** O texto afirmava o BV "só
  daqui para a frente" e, na mesma frase, dizia que o passado é a 3a-Q4, sem resposta — e citava
  o "deixa como está os do passado" da 3a-Q3 sem dizer que foi dito sobre a comissão, o que lê
  como resposta da 3a-Q4. Agora: certo para daqui para a frente; o passado depende da 3a-Q4; a
  frase da 3a-Q3 aparece com o assunto dela.
- **3a-Q2 pela metade** (Q3 "Por que importa", premissa 10, seção 9). O dono pediu que a tela
  alerte e peça para preencher com atenção "o BV **e o valor total com BV**"; o texto dizia só
  "alerta para preencher o BV" / "só alerta". Completado nos três lugares.
- **Regra do PIX pela metade** (premissa 10, seção 9, seção 1). A regra é "ao colocar na agenda um
  evento com BV, é obrigatório o PIX de quem recebe", para ir à Planilha; o texto dizia "é da
  Planilha" / "muda a Planilha", sem a obrigação na agenda, e a nota da seção 1 falava em "duas
  regras" da 3a sem ela. Completado (não muda a conta da aba).
- **1b-Q2 sem "na data original" na seção 1.** A nota depois da D2 tirava da resposta a última
  frase; agora a traz e aponta para o ramo do cancelado, que diz como a aba a lê.
- **1b-Q1 = C estreitada (premissa 9, seção 9).** O dono disse "cancelar todos os dias ou apenas
  alguns"; o texto dizia "cancelar um dia sozinho". Agora "só alguns dias, sem desagrupar".

**Restos e lacunas corrigidos**

- **BV já pago no cancelado** (ramo do cancelado, seção 9, cenário 27(d)). O plano dava "o BV já
  pago fica pelo pago" como regra fechada; ela é do 1b de 02/10 (FR-019), e a 1b-Q2 ("o BV
  também é cancelado") não falou do já pago. Ficou marcada como regra do 1b, que a aba segue se a
  revisão do 1b mudar — não é pergunta daqui.
- **"Se o valor total mudar" (3a-Q1)**: o risco de a 3a fazer a proporção só na criação do
  evento, e não quando a venda é editada depois, ficou anotado na seção 9 (3a), ao lado do risco
  do dia cancelado (1b), que ganhou o retido desses dias (entra pelo ramo do cancelado, na linha
  do principal, se o 1b o registrar à parte).
- **Q3, "Recomendado"**: a frase do dono "BV é um extra que a pessoa que indicou a Manto cobra"
  era usada só a favor da A; ela é também o argumento da C. A recomendação continua A, com o
  contraponto escrito.

**Conferido e mantido.** A leitura do "ficam na data original" (1b-Q2) como data de **pagar**: a
pergunta do 1b era literalmente "é pago na data original do evento, ou logo depois do
cancelamento?", e o "Por que importa" dela já dizia que na DRE os dois contam no mês do
cancelamento (D30) — a aba pôr o BV do cancelado junto do retido não contradiz a resposta. A
3a-Q1 aplicada como "a aba lê o BV gravado, não recalcula" (é a fonte única; a proporção é da 3a).
A 3a-Q5 (régua da D2 no % à mão) e o 403 que ela não muda (a 3a diz "não muda nenhum evento
existente"). 1b-Q4, 1c-Q3 e 1d-Q1 sem contato (a pergunta de marketing do formulário vai pelo 6a,
diz a própria 1d-Q1). Pelo atalho de leitura: o único BV do espelho é o do evento 403, R$ 827,80,
`nao_pago`, venda de R$ 8.278,00 em 02/07; zero eventos cancelados.

**Perguntas.** Nenhuma nova e nenhuma removida: nenhuma das respostas de 06/10 responde Q1–Q5
daqui, e o que elas abrem (BV já pago no cancelado, proporção na venda editada) é dos planos do 1b
e da 3a. O `DUVIDAS.md` precisa ser regerado (a Q3 mudou de texto de novo); este papel não o
regerou.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`; espelho `manto_local` (dump de 30/09), só leitura. Fontes: as linhas
"Resposta do dono"/"Leitura" dos planos 3a, 1d, 3b, 1b e 1c e o bloco "Segunda rodada de
06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`. **Nenhuma dúvida deste plano foi respondida**
(Q1–Q5 seguem em branco; nenhuma linha de resposta foi tocada). O que mudou, uma linha por mudança:

1. **3a-Q4 = A** (sem lista nem script do BV do passado; D15 sem efeito) → o que a aba mostra
   nos meses antigos virou a **premissa 32**: só o BV já gravado (no espelho, R$ 827,80 do evento
   403, em julho, que com a Q3 em A cai na linha do parceiro sem venda ao lado); os BVs pagos por
   fora não aparecem, o custo do canal parceiro e o custo por cliente desses meses ficam por baixo,
   e o aviso "Canal informado desde" ganha a frase do BV pago por fora. Saiu todo "se a lista do
   passado ainda existir": resumo, N5, Bordas ("não há fechamento de mês"), premissas 10, 13, 29 e
   31, seção 9 (3a), cenário 4 (o verify não espera BV novo em mês fechado).
2. **Q3 reescrita** (mesmo número e título): o "Por que importa" dizia que os eventos com BV no
   orçamento "só ganham BV se a lista do passado ainda for feita — 3a-Q4, sem resposta"; agora
   diz que não ganham e que o evento com BV e sem canal fica raro. Opções e recomendação (A)
   iguais.
3. **1d-Q2** (contar "por onde as pessoas vieram" nas respostas, mesmo sem evento) → o dado é do 6a
   (premissa 32 de lá: `form_responses.acquisition_channel`); se esta aba conta formulários é a
   **6a-Q8**, perguntada lá. Aqui: contrato de entrada (quarto dado), desenho condicional
   "Formulários" no núcleo (corte de São Paulo como a tela Formulários, sem as encerradas como
   repetida, preenchida errado ou teste, conta respostas, fora do custo), contrato, texto da aba,
   **premissa 33**, cenário 28 (condicional), seções 7, 9 e 10.
4. **1c-Q4** (o cancelado só aparece na página de Cancelamentos; os números do período continuam)
   → conferido: a aba **não lista eventos**; o cancelado entra só em número (retido, BV
   proporcional e a contagem do aviso), sem id, título, cliente nem link. Premissas 14 e 16,
   contrato, texto da aba, seção 9 (1c) e **cenário 29** novo (nenhuma chave do payload identifica
   o cancelado).
5. **1b-Q5 = B** → a **premissa 9 dizia o contrário** ("cancelar o 1º dia cancela todos os dias
   juntos"); corrigida: cancelar só o 1º dia passa a venda ao dia seguinte, que vira o principal,
   e a aba segue o principal, com o canal levado pelo 6a. Seção 9 (1b) ganhou o que o plano do 1b
   já responde (BV do principal acompanha o corte; o retido do dia fica dentro da venda nova) e a
   condição a conferir: a linha `dia` sem retido próprio em `cancelados_do_periodo`, senão conta
   duas vezes.
6. **1b-Q8 a Q10** → a multa ao elenco é Gasto Extra "Multa de cancelamento", fora do gasto de
   Marketing, e não diminui o BV do cancelado (1b-Q10 = A): a aba segue lendo o proporcional ao
   retido (premissa 14; seção 9, a categoria nova na mesma lista do `<select>`).
7. **1b-Q7** → premissa 31: o pago a menos de comissão do passado também fica quieto (não muda a
   conta daqui).
8. **3b-Q1 = A** → confirma que faturamento e BV lidos já vêm depois do desconto sobre o total;
   premissa 10 e seção 9 (3b). Nada muda na conta.

**Conferido nesta rodada.** No código (`git show HEAD`): `FormResponse.created_at` é UTC
(`app/models.py:2012`) e a tela Formulários corta pelo dia de São Paulo (`corte_de_chegada`,
`app/formularios/formularios_ops.py:94-102`); motivos de encerramento em
`app/constants.py:380-397`. Pelo atalho de leitura: desde 01/06 há 204 respostas (~50 por mês),
44 sem evento e 1 encerrada como "Repetido" (N12 do 6a). Nos planos: 1b, seção 4 ("Venda de
vários dias": corte de um dia com BV acompanhando e retido dentro da venda nova; a função de
`group_ops` da Q5; `cancelados_do_periodo` como fonte única; a categoria "Multa de cancelamento")
e Q5, Q7, Q8–Q11; 1c, Q2 e Q4 (com a confirmação do botão "Mostrar cancelados" ainda aberta lá);
3a-Q4; 3b-Q1 e Q4; 1d-Q2; e o 6a desta rodada (premissa 32, Q8). A aba não lista eventos
(premissa 16 e o contrato da seção 4: só linhas por canal, totais e avisos). Sem efeito aqui:
1b-Q11 (avisos), 1c-Q1 (card da vendedora), 1c-Q2 (listas de escolha — a aba não escolhe evento),
1c-Q5 (recusas no cancelado), 3b-Q4.

**Não conferido.** Se a linha `dia` de `cancelados_do_periodo` traz retido próprio — é plano do
1b, não código; fica para o specify dele (seção 9). Os nomes do 1b continuam provisórios.

**Perguntas:** nenhuma nova aqui (a dos formulários por canal mora no 6a, Q8, para não ser feita
duas vezes); **reescrita: Q3** (base da 3a-Q4). **Seção 7: 5 dúvidas, Q1–Q5**, recomendadas A,
B, A, A, A (iguais). Para quem regerar o `DUVIDAS.md`: muda o texto da Q3. **Tamanho:** M, +1 na
base (~61); com a 6a-Q8 em C ou D, +3 (~64). **Verify:** 28 cenários (29 com a 6a-Q8 em C ou D).

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial, depois do bloco acima. Cada resposta das duas rodadas que toca este plano foi
relida nas palavras do dono (linhas "Resposta do dono"/"Leitura" do 3a, 1d, 3b, 1b e 1c; bloco
"Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`) e procurada no plano inteiro,
lendo os trechos. As cinco "Resposta do dono" daqui seguem `_(em branco)_`; não há linha "Leitura"
neste plano; nenhuma pergunta ganhou resposta; a numeração Q1–Q5 não mudou.

**Infidelidades corrigidas**

- **1b-Q5 pela metade.** A Leitura é "o antigo 1º dia é cancelado como um dia qualquer, **com a
  venda diminuindo**"; a citação da seção 1, a premissa 9 e a seção 9 ("Precisa subir antes")
  paravam em "como um dia qualquer" — e a premissa dizia que a venda "continua contando" sem dizer
  que é pelo valor novo. Completado nos três lugares; a seção 9 também dizia "ao dia seguinte", e
  a regra é "o próximo dia que fica".
- **Premissa 9 decidia o que está aberto no 1b.** "Com a Q1 em B, vale a data da festa do novo
  principal" é a opção A da **1b-Q13** (venda que passa para um dia de outro mês: conta no mês do
  novo 1º dia ou no do dia cancelado?), ainda em branco. Agora: com a Q1 daqui em A nada muda (a
  data da venda não muda — "mesmos valores e datas"); com a Q1 em B, a aba segue a DRE, que segue
  a 1b-Q13. Dito também na seção 9 (1b).
- **3a-Q4 com motivo que o dono não deu** (Q3, "Por que importa"). O texto dizia "decidiu não
  mexer no passado, **porque** esses BVs já foram pagos por fora"; o dono disse "todos do passado
  já foram pagos, **mas não quero ter que inputar agora**". Trocado pelas palavras dele.
- **3a-Q4, a parte do alerta** (premissa 10). A Leitura diz que o alerta da 3a-Q2 vale só para
  evento criado ou ligado a orçamento depois do deploy; a premissa citava o alerta sem isso (a
  seção 9 já tinha). Acrescentado.
- **Paráfrase com cara de citação** (seção 1). O bloco "Segunda rodada" vinha anunciado como
  "mesmo bloco do PLANO", mas a 3b-Q1, a 1b-Q5 e a 1b-Q10 são a "Leitura" de quem aplicou (o dono
  respondeu só com a letra) e a 3b-Q1 nem está no bloco do PLANO. A fonte foi dita às claras.

**Restos de texto velho corrigidos**

- **Seção 9 (1b), "condição a conferir no specify do 1b"**: o plano do 1b já a fecha — em
  `cancelados_do_periodo` a linha `dia` (inclusive o antigo 1º dia que passou a venda) entra com
  retido, comissão e BV do retido zero e não conta na quantidade de cancelados (seção 4 do 1b,
  "o dia cortado não tem retido próprio"). Reescrito: o dia cortado não soma nada na aba e
  `avisos.cancelados.eventos` conta vendas; "dentro da venda nova, no mês do evento" ficou "na DRE,
  no mês do evento; na aba, onde a venda conta (Q1)". O "Não conferido" do bloco acima, sobre essa
  linha, deixou de valer.
- **Seção 10**: "o verify: 27 cenários" ao lado de "28 ou 29 ao todo" → 28 cenários, 29 com a
  6a-Q8 em C ou D (cenários 1–29, o 28 condicional).
- **Cabeçalho**: "5 do app interno" → 6 (a crítica de 02/10 trouxe o `navigation.tsx`; a seção 10
  já dizia 6).
- **Seção 7, abertura**: "quatro dúvidas do 6a mudam esta tela" esquecia a da obrigação de informar
  o canal (a resposta "Não perguntei" vira linha própria — premissa 26, seção 9); agora são cinco,
  como a seção 9 conta.

**Conferido e mantido.** 3a-Q4: D15 sem efeito em todo o plano (resumo, N5, Bordas, premissas 13,
29, 31 e 32, seção 9, cenário 4); a frase do BV pago por fora no aviso "Canal informado desde".
1d-Q2: a contagem de formulários por canal mora na **6a-Q8** (lida hoje: opções A–D, recomendada
C; a C diz o mesmo que o desenho condicional daqui — respostas do período, ligadas a evento ou
não, sem as encerradas como repetida, preenchida errado ou teste, só números). É pergunta
legítima: o dono pediu que seja possível filtrar e contar ("no futuro"), e o dado fica pronto no
6a em qualquer opção; se alguma tela o usa já é escopo. 1c-Q4: a aba não lista evento — o
cancelado entra só em número, como o card "Cancelamentos do período", que continua; o botão
"Mostrar cancelados" é a **1c-Q6**, aberta. 3b-Q1: base do desconto = total do orçamento, BV na
mesma proporção (premissa 10, seção 9). 1b-Q8 a Q10: multa ao elenco como Gasto Extra "Multa de
cancelamento", fora do gasto de Marketing, sem diminuir o BV (conferido na seção 4 e na Q10 do
1b). 1b-Q7, 1b-Q11, 1b-Q12, 1b-Q14, 1c-Q1, 1c-Q2, 1c-Q5, 3b-Q4: sem efeito na conta. Primeira
rodada (3a-Q1, Q2, Q3, Q5, PIX; 1b-Q1 a Q4; 1c-Q3; 1d-Q1): as aplicações do bloco "Respostas do
dono aplicadas — 06/10/2026" seguem de pé. No código (`git show HEAD`): `corte_de_chegada`
(`app/formularios/formularios_ops.py:94-102`), `FormResponse.created_at` com `utcnow`
(`app/models.py:2012`) e os motivos de encerramento (`app/constants.py:380-397`) abrem no trecho
citado.

**Perguntas.** Nenhuma nova, nenhuma removida. **Q3** só teve o "Por que importa" ajustado (a
citação da 3a-Q4); opções e recomendação iguais. Seção 7: 5 dúvidas, Q1–Q5. O `DUVIDAS.md` precisa
ser regerado (a Q3 mudou de texto); este papel não o regerou.

**Não conferido.** Os nomes do 1b (`cancelados_do_periodo`, `bv_da_planilha`, `bv_do_retido`,
`group_ops.passar_venda`) são plano, não código. O verify não tem cenário próprio para a venda que
passa de dia (o 6a tem o 34; o 1b, o 42); fica como sugestão para o `/speckit-tasks`, não como
mudança de desenho.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. Nenhuma linha "Resposta do dono"
tocada; nenhuma pergunta nova.

- **Seção 9 (1b)**: "a 1b-Q14 (o ensaio do antigo 1º dia) não encosta" — a pergunta saiu na
  conferência da 1b (o ensaio cai com o dia); a frase passou a dizer isso. O registro da
  conferência acima, que lista a 1b-Q14 entre as sem efeito, fica como foi escrito.
- **Conferido e alinhado, sem mudança**: a coluna "Formulários" (premissa 33, cenário 28, só com
  a 6a-Q8 em C ou D) bate com as opções da **6a-Q8** (C = a coluna, D = B e C; sem as encerradas
  como repetida, preenchida errado ou teste; só números) e com o pedido do dono na 1d-Q2, que o
  plano 1d cita do mesmo jeito; a multa ao elenco como Gasto Extra "Multa de cancelamento" fora do
  gasto de Marketing e sem mexer no BV (1b); a 1b-Q13 na premissa 9.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código e banco não precisaram ser abertos (nenhuma citação
`arquivo:linha` nova). Nenhuma dúvida daqui foi respondida; as cinco "Resposta do dono" seguem em
branco e não foram tocadas. Marcas no corpo: "(13/10)"; texto superado riscado. Recados do
agente da 1b (a confirmação do mês é a 1b-Q15) e do agente da 3b (efeito da Q7 no BV salvo e no
desconto) aplicados._

**1b-Q13 parcial** ("a data importante para a comissão segue sendo a data de venda, não a data de
realização do evento") e a **1b-Q15**, aberta, que ela abriu (o mês da receita na DRE quando o 1º
dia é cortado e o próximo cai em outro mês; recomendada lá: A, o mês do novo 1º dia). A premissa 9
e a seção 9 davam a 1b-Q13 como aberta e como a dona do mês da DRE; agora citam a 1b-Q15. O
desenho não muda: com a Q1 daqui em A (mês da venda) nada muda, porque passar a venda não muda a
data de venda — é o que a 1b-Q13 confirma; com a Q1 em B, a aba segue a DRE, que seguirá a 1b-Q15.
A **Q1** daqui ganhou uma frase no "Por que importa": a resposta da 1b-Q13 é a regra da comissão e
não decide o mês da aba de marketing — opções, recomendação (A) e numeração iguais.

**3b-Q7** ("o acréscimo adicionado manualmente é colocado por cima de tudo no valor. E o BV é
calculado em cima de tudo isso"): nada a construir. O BV salvo fica **maior** quando há outro
acréscimo (na calculadora depois da 3b, e no BV em % lançado à mão no evento — 3a, B6); a aba lê o
`amount_brl` gravado, então o custo do canal parceiro de antes e de depois sai de regras
diferentes, e o passado não se recalcula (3a-Q4 = A). A 3b-Q9 (BV só em %?) não toca a aba.
Registrado na seção 9 (3b).

**3b-Q2 = C** (o PIX à vista a comercial digita): o "valor antes do desconto" do evento mistura o
desconto negociado e o do PIX — só o orçamento separa. A aba não mostra desconto, e o faturamento
é o valor de venda: sem efeito; registrado como fato na seção 9 (3b).

**1c-Q6 = A** (sem "Mostrar cancelados"): a seção 9 (1c) dizia "confirmação aberta na 1c" — agora
diz que o botão não existe. Sem efeito: a aba não lista evento.

**Conferidas e sem efeito aqui**: 1b-Q12 = B (o acerto da comissão para mais é do item próprio 1e;
a aba não lê comissão); 1c-Q7 = A (a aba não é tela do evento); 2a-Q1 a Q6; 3b-Q3 e Q8 (proposta e
desconto da calculadora).

**Perguntas**: nenhuma nova; a Q1 ganhou uma frase de contexto (13/10). **Tamanho**: igual, M.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q5, abertas)._

- **1b-Q15 no lugar da 1b-Q13 — certo.** A 1b-Q13 foi respondida parcial e só fala da comissão
  ("a data importante para a comissão segue sendo a data de venda"); o mês da receita na DRE e o
  do BV na Planilha, quando o 1º dia é cortado e o próximo cai noutro mês, é a **1b-Q15**, aberta,
  que a resposta abriu (conferido no plano 1b: o título e as opções da Q15 são exatamente isso).
  Cabeçalho, Q1 ("Por que importa"), premissa 9 e seção 9 (1b) citam cada uma no seu papel; a aba
  não escolhe o mês da DRE (segue o que a 1b-Q15 decidir, com a Q1 daqui em B). A frase nova da
  Q1 — a 1b-Q13 é regra da comissão e não decide o mês da aba — é fato, não empurra a resposta:
  a recomendada (A) é a mesma de antes.
- **3b-Q7** (o BV salvo fica maior com outro acréscimo; a aba lê o `amount_brl` gravado) e
  **3b-Q2 = C** — fiéis. A 3b-Q9 e a nova **3a-Q7** (o BV em reais no evento, aberta desde a
  conferência da 3a) não tocam a aba pelo mesmo motivo: ela lê o valor gravado.
- **1c-Q6/Q7** e **2a-Q1 a Q6** — sem efeito, conferido.

**Resumo**: nenhuma infidelidade, nenhum resto, nenhuma pergunta ajustada. Fiel: sim.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo (Edit; este bloco acrescentado ao fim); código e banco não abertos (nenhuma
citação `arquivo:linha` nova). Nenhuma dúvida daqui respondida; as cinco "Resposta do dono"
seguem em branco. Marcas no corpo: "(13/10, quarta rodada)"; texto superado riscado._

- **1b-Q15 = A** ("DRE do mês novo") — **fixa as citações**. A premissa 9 e a seção 9 (1b) davam
  a 1b-Q15 como aberta ("a aba segue o que a DRE fizer, sem escolher aqui"); agora dizem a regra:
  quando só o 1º dia é cortado e o próximo cai em outro mês, receita e BV vão para a DRE do mês do
  novo 1º dia (o BV para a Planilha desse mês). Com a **Q1** daqui em A (mês da venda) nada muda
  — a data de venda não muda (1b-Q13); com a Q1 em B, a aba conta a venda no mês do novo 1º dia,
  seguindo a DRE, sem regra própria. A Q1 não muda (opções, recomendação A e numeração iguais):
  o "Por que importa" cita a 1b-Q13, não a Q15, e continua certo. Cabeçalho atualizado.
- **3b-Q9 = B** e **3a-Q7 = B** (BV em reais continua, na calculadora e no evento) — a menção
  "aberta" da seção 9 (3b) virou a resposta; sem efeito, a aba lê o `amount_brl` gravado.
- **1c-Q11 = C** (vendedor e acréscimos editáveis no cancelado, pelo Superadmin; mudar acréscimo
  refaz as contas do cancelamento) — sem efeito: a aba lê o BV do retido como a 1b o grava, e não
  lê vendedor. **6a-Q9 = A** (canal do cancelado só se lê) — o retido fica na linha do canal que
  o evento tinha, como a premissa já dizia.
- **Conferidas, sem efeito aqui**: 1c-Q8, Q9, Q10 (quem edita, motivo restrito, escala e
  WhatsApp — a aba não é tela do evento); 1e-Q1/Q2 e o pedido do pagamento registrado da comissão
  (a aba não lê comissão); 3b-Q5 (veículo fora de SP — o faturamento é o valor de venda).

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M. **Não conferido**: nada
rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
as cinco dúvidas daqui seguem abertas, com numeração e opções iguais. Lida a 1b-Q15 (opções e
resposta) no plano 1b._

- **1b-Q15 = A ("DRE do mês novo") — fiel.** A opção A diz "receita, imposto, BV, cachês e
  comissão na DRE desse mês; o BV na Planilha desse mês"; o plano diz o mesmo (premissa 9, seção
  9 — 1b, cabeçalho) e não estende a regra à aba: com a Q1 daqui em A nada muda (a data de venda
  não muda, 1b-Q13), com a Q1 em B a aba segue a DRE, sem regra própria. A Q1 continua aberta, sem
  empurrão para nenhum lado (o "Por que importa" cita a 1b-Q13 como regra da comissão, não da
  aba). Nenhum resto da opção B (o mês do dia cortado) no plano.
- **Fiel**: 3a-Q7/3b-Q9 (a aba lê o `amount_brl` gravado — a 3a-Q8 nova, sobre o BV em reais à mão
  que acompanha a venda, não muda isso: a aba lê o que estiver gravado), 1c-Q11, 6a-Q9, 1c-Q8/Q9/Q10,
  1e, 3b-Q5 — sem efeito aqui.

**Resumo**: 0 infidelidades, 0 decisões viradas pergunta, 0 restos, nenhuma pergunta nova. Fiel:
sim.

### Respostas do dono aplicadas — 14/10/2026 (nona rodada)

_Só este arquivo, com Edit, por seção. Linhas "Resposta do dono"/"Leitura" intactas; abaixo de
cada Leitura da Q1–Q5, uma linha "Consequência no plano". Código conferido por `git show HEAD:`
(`f6ad283`); banco só leitura pelo `sql_ro.py`. O 6a estava sendo editado em paralelo: o que
este plano diz dele é pelas respostas (seção 7 de lá, lida hoje) e pelo contexto da rodada, não
pela seção 4 de lá, que ainda não tinha sido reescrita quando esta foi gravada._

**As cinco daqui**

1. **Q1 = A** (mês da venda) — saíram os ramos B/C: tabela do núcleo ("Data-base: mês da
   venda"), "O que NÃO fazer" (a lista da DRE não precisa virar função), cenário 2, premissas 9,
   14 e 32, seção 9 (1b) e seção 10 (o "vira G" da Q1 em B/C).
2. **Q2 = A** (canal opcional; "vou pensar melhor mais para frente para deixar esses gastos mais
   automáticos") — saíram `geral`, a obrigatoriedade, a linha "Geral" (seção 4, Backend 2,
   Bordas, Contratos), o cenário 17 (virou escrita: vazio ou ausente grava `NULL`), a premissa
   25 e o custo na seção 10. Nenhuma automação nova: o carimbo do auditor (que já estava no
   desenho) ficou dito como a única coisa automática, removível (premissa 7).
3. **Q3 = A** (BV sempre no parceiro, com aviso) — tabela do núcleo, ramo do cancelado,
   cenários 4 e 27, premissas 13 e 14, seção 10.
4. **Q4 = entra, como canal** — premissa 4 e o nome "Gastos Extras de Marketing" (premissa 27)
   caíram. Conferido no código **como a DRE acha a permuta** (seção 2, bullet novo): a caixinha
   `is_cortesia_permuta` (`app/models.py:277`), `_is_permuta` (`app/financeiro/routes.py:125-126`),
   a lista da DRE por `start_at` sem ensaio e sem cancelado (`app/api/financeiro_read.py:225-237`),
   `permutas` separadas em `routes.py:215-216` e a linha "Custos de Marketing" =
   `sum(_event_cost(e) for e in permutas)` (`:230`; `_event_cost`,
   `app/financeiro/comissoes_ops.py:599-612`); o total da DRE é realizado + projetado
   (`financeiro_read.py:264`). **Achado**: o satélite perde a caixinha ao entrar num grupo
   (`app/calendar/group_ops.py:47-54`) e fica fora de `normais` (`routes.py:215`), e a permuta usa
   `_event_cost`, não `_group_cost` (`comissoes_ops.py:615`) — o cachê dos outros dias de uma
   permuta de vários dias some da DRE. Zero casos no espelho; vira dívida no `docs/05` (seção 4,
   Docs) e a aba não o repete (premissa 34). Desenho novo: "O cachê das permutas" (seção 4),
   coluna `cache_permutas`, contrato, tela, cenários 3 e 30, premissa 34; e, com as perguntas
   novas no recomendado, a ligação "Viu a Manto em" (coluna `calendar_events.acquisition_event_id`,
   `PATCH …/comercial` com `canal_evento_id`, `GET /api/events/permutas-recentes`, exclusão em
   `_clear_event_side_tables`), o bloco por permuta e os cenários 31–35, premissa 35.
5. **Q5 = B** (só o Superadmin vê R$) — corte **no servidor** (seção 4, Backend 6, "Quem vê o
   quê"): a view decide por `gastos_ops.is_superadmin` (`app/gastos/gastos_ops.py:60`) e o
   serializador monta o payload do papel Marketing por **lista de permitidos** (contagens), com
   `null` em toda chave de dinheiro e `ve_dinheiro` no topo — chave de dinheiro nova no núcleo
   não vaza. Contratos, tela, cenários 13, 22 (busca recursiva + mutação), 23 e 35, seção 5
   (`navigation.tsx` só a dica), premissa 36 (o percentual de faturamento também some; a aba
   "Anúncios e posts" não muda).

**As do 6a que mudam esta tela**

- **6a-Q2 (a calculadora não pergunta)** e **6a-Q1 = A** (o canal vem do formulário, não
  obrigatório) — **a aba não conta orçamentos**: saíram a coluna, o número do núcleo, as chaves
  `orcamentos`/`orcamentos_sem_canal`, o `informado_por.orcamento`, o contrato de entrada
  `orcamento_history.acquisition_channel`, o corte UTC dos orçamentos, o cenário 6 (virou "não
  há chave de orçamento") e a premissa 12 (reescrita). A aba **não dependia** de orçamentos por
  canal para nada além da própria coluna — não virou pergunta. Sem "Não perguntei" (premissa 26 e
  o parágrafo da seção 9 sobre a "Q1 dele, opção C" ficaram sem efeito). A dependência do
  snapshot do orçamento (onda 3) caiu (seção 9, "A ordem").
- **6a-Q8 = D** — a coluna "Formulários" deixa de ser condicional e passa a ser a primeira do
  funil (núcleo, contrato, tela, cenário 28, premissa 33); o filtro na tela Formulários é do 6a.
- **6a-Q3 = B**, **Q5 = A**, **Q6 = B**, **Q7 = B** — premissas 11, 12 e 13 e seção 9; nada a
  construir aqui.

**Perguntas novas** (nasceram da resposta de 14/10, nona rodada — a Q4):

- **Q6** — em que linha pesa o cachê da permuta: "Vi um show da Manto em outra festa" (A,
  recomendada — a cliente não sabe se a festa foi permuta), canal novo na lista fixa (B), ou
  linha própria só na aba (C).
- **Q7** — como a cliente aponta a festa: texto "Em qual festa?" no formulário + a comercial
  liga a permuta na aba Comercial (A, recomendada), só a comercial (B), lista no formulário
  público (C), ou só o texto, sem ligação (D).
- **Q8** — o que a aba mostra de cada permuta: lista com custo e retorno **desde a festa até
  hoje** (A, recomendada), retorno só no período (B), sem lista (C), tela própria (D).

**Tamanho**: de M (~64) para **G (~84 tarefas)** com Q6–Q8 no recomendado; **M (~68)** com a Q7
em D. Migration aditiva: uma coluna em `special_expenses` e, com a Q7 fora da D, uma FK em
`calendar_events`. Verify: 35 cenários (30 com a Q7 em D). A seção 10 sugere a ligação como P3,
entrega própria depois da P1+P2.

**O que outros planos precisam ajustar** (este papel não os editou):

- **6a**: tirar `orcamento_history.acquisition_channel` e o `informed_by = 'orcamento'` (este
  plano já não os lê); se a Q7 daqui ficar em A, acrescentar o detalhe "Em qual festa?" ao canal
  "Vi um show da Manto em outra festa" (constante, formulário público, `acquisition_detail`) —
  a única mudança na lista fixa, e só com a resposta do dono; avisar que o 6b põe o campo "Viu a
  Manto em" logo abaixo do canal na aba Comercial e a chave `canal_evento_id` no mesmo `PATCH
  …/comercial`.
- **ENCAVALAMENTO / ordem**: a frase "o marketing depende do snapshot do orçamento da onda 3"
  deixa de valer para o 6a e o 6b; a migration do 6b pode ganhar uma coluna em
  `calendar_events` (a mesma tabela das do 6a: depois do 6a, nunca com o mesmo pai); o 6b passa
  a tocar `ComercialSection.tsx`, `agenda_write.py`/`agenda_read.py`, `event_ops.py` e
  `_clear_event_side_tables` (encosta no 1b e no 1c); o tamanho do 6b vai a G (ou M + P3).
- **1d**: nada a construir; a pergunta do formulário passa a ser obrigatória para a cliente (é do
  6a/1d, não daqui).
- **DUVIDAS.md**: regerar (Q1–Q5 respondidas; Q6–Q8 novas).

**Auto-revisão** (seções 0 a 10, lidas atrás de restos): "canal obrigatório no gasto" e
"Geral" (Backend 2, Bordas, Contratos, cenário 17, premissa 25, seção 10 — riscados ou
reescritos); "Marketing vê R$" (contrato "Q5 pode alargar", cenários 13/22/23, seção 5, tela —
reescritos para B); "permuta fora" (premissas 4 e 27, número de topo, cenário 3, "Q4 em B/C" no
núcleo e na seção 10 — reescritos); "orçamentos por canal" (resumo, seção 1, contrato de entrada,
núcleo, contrato, tela, avisos, cenários 1, 5 e 6, premissas 12 e 16, seção 9, migration —
reescritos); restos da Q1 em B e da Q3 em C (premissas 9, 13, 14, 32; seção 9). Decisão de
negócio que estava como premissa e virou pergunta: as três da permuta (Q6–Q8). Ficaram como
premissa, ditas às claras para o dono corrigir: o cachê dos satélites entra (34), tirar a
caixinha não desliga a ligação (35), o percentual some para o Marketing e a aba da 256 não muda
(36), o carimbo do auditor (7). Os blocos anteriores desta seção 11 ficam como foram escritos.

**Não conferido**: a seção 4 do 6a reescrita (em edição em paralelo) — os nomes que este plano
usa dele (`acquisition_detail`, `informed_by`, a regra "ausente = não mexe" do `/comercial`) são
os do 6a de 13/10; reconferir antes do specify. Produção: nada lido.

### Conferência das respostas de 14/10/2026 (nona rodada)

_Revisor, só com Edit; linhas "Resposta do dono"/"Leitura" intactas (diff contra o backup de antes
da rodada). Lidos o cabeçalho, as seções 4, 7, 8 (premissas 7, 33–36), 9 e 10, e conferido no
código o defeito da DRE._

- **Fiel**: Q1 = A (mês da venda, sem ramos B/C); Q2 = A (canal do gasto opcional, sem `geral`,
  sem 400, sem linha "Geral" — os restos estão riscados; nenhuma automação nova: o carimbo do
  auditor já estava no "Em qualquer opção" que o dono leu, e a premissa 7 diz que sai se ele
  quiser); Q3 = A (BV sempre no parceiro, com aviso); Q5 = B (corte no servidor, por lista de
  permitidos; o Marketing não vê R$ em lugar nenhum da aba nova); Q4 = entra, como canal (o
  cachê está no gasto da aba, e as três coisas que as palavras não fecham viraram Q6–Q8, com o
  desenho marcado como recomendado). "Orçamentos por canal" fora da tabela, dos avisos, do
  contrato, do cenário 6 e da premissa 12; "Formulários" é o topo do funil.
- **Q6 — recomendação completada**: ganhou a leitura ao pé da letra ("é um canal de marketing"
  pode pedir linha só da permuta — B ou C), para a A não parecer a única leitura das palavras.
- **Q7 — "Em qualquer opção" corrigido**: dizia que a ligação só existe no canal "Vi um show…",
  o que decidia a Q6 por baixo; agora "com a Q6 = B, também no canal novo".
- **Q8**: honesta; depende da Q7 (dito).
- **Contrato com o 6a corrigido** (seção 4, item 5, e seção 9): o "Em qual festa?" ficaria
  "no `acquisition_detail` da resposta" — a resposta não tem essa coluna (só o código do canal,
  premissa 32 do 6a); o texto fica no JSON da resposta e no `acquisition_detail` do evento.
  Nomes do 6a reconferidos contra a seção 4 de lá, já reescrita: `acquisition_detail` (só no
  evento), `acquisition_informed_by` = `formulario` | `manual`, "chave ausente = não mexe" no
  `/comercial` — batem; o "Não conferido" do bloco acima fica resolvido.
- **Premissa 34 (os dias satélite da permuta entram no cachê da aba)**: não é regra de dinheiro —
  não paga, não cobra e não mexe em DRE, comissão ou Planilha; é como a aba mede o investimento
  numa permuta, e "o investimento por esses eventos" do dono é o cachê de todos os dias. Fica
  premissa, dita às claras (a aba pode diferir da DRE numa permuta de vários dias; hoje, zero
  casos). **O defeito da DRE** (o dia extra perde a marca de permuta ao entrar no grupo,
  `app/calendar/group_ops.py:47-51`, sai de `normais` em `app/financeiro/routes.py:215`, e a linha
  de marketing soma só `_event_cost` do principal em `:230`; conferido em `git show HEAD:`) fica
  **achado**, registrado como dívida no `docs/05` e não consertado; subiu para o resumo do
  cabeçalho como "Achado para o dono".
- **Seção 7, abertura**: o "Não perguntei vira linha própria" das dúvidas do 6a ganhou a marca de
  que saiu (6a-Q1 = A).
- **Decisão virada pergunta**: nenhuma além das Q6–Q8 já abertas. **Abertas**: 3 (Q6, Q7, Q8).

### Costura da nona rodada — 14/10/2026

- **6a**: lá ficou dito igual a aqui — o filtro da tela Formulários é do 6a, a coluna
  "Formulários" da aba é daqui, os dois lendo `form_responses.acquisition_channel`; sem
  `orcamento_history.acquisition_channel` nem `informed_by = 'orcamento'` nos dois; a fila de
  migration de lá diz que a daqui pode ganhar `calendar_events.acquisition_event_id` e vem depois;
  a seção 4.4 de lá registra o "Viu a Manto em" logo abaixo do canal, no mesmo `PATCH
  …/comercial`; e a seção 9 de lá diz o que volta para o 6a **só com a resposta** (canal novo com
  a Q6 = B; o detalhe "Em qual festa?" com a Q7 = A, sem coluna).
- **ENCAVALAMENTO**: o 6b deixa de depender do snapshot do orçamento da onda 3; passa a encostar
  em `agenda_write.py`/`update_event_comercial`/`_clear_event_side_tables` (os mesmos do 1b e do
  1c) se a Q7 não for D; linha do 6b com G ~84 ou M ~68 + P3 ~16.
- **Tamanho e abertas**: sem mudança — G ~84 (M ~68 com a Q7 em D); 3 abertas.
