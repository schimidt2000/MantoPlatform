# Aniversariantes no evento e no portal — plano e dúvidas

> **Onda** 4 · **Nível** 1 (constituição VI: migration, endpoint novo, três domínios — agenda,
> formulários, portal) · **Tamanho** M (1 migration de 3 colunas, 1 endpoint novo e 3 payloads
> alterados, 1 painel + 1 chip na tela do evento, 1 linha no card do portal, 1 comando de leitura;
> sem bloco no Novo evento — premissa 18) · **Migration** sim (3 colunas anuláveis em
> `calendar_events`; o PLANO dizia "a decidir") · **Decisões que governam** D11, D12 e a premissa
> do PLANO para a D12; das respostas de 06/10 a outros planos, 1c-Q2, 1c-Q4 e 1c-Q5 (o cancelado
> some das telas e do portal e recusa convite) e 1d-Q2 = A (pergunta nova do formulário fica só
> nas respostas e não vai ao evento sozinha; o canal da D8 vai, pelo caminho do 6a); de 13/10,
> 1c-Q7 = A com os dados de venda editáveis (o painel do cancelado fica só de leitura) e 1c-Q6 = A
> (sem "Mostrar cancelados"); da quarta rodada de 13/10, 1c-Q10 (ao cancelar, o Casting tira os
> escalados e os avisa pelo WhatsApp — a mensagem pronta nunca leva o aniversariante, premissa 12;
> nada a construir aqui); da quinta rodada, 1c-Q12 = A (o e-mail do cancelamento continua; tirar
> da escala do cancelado não manda o segundo — nada a construir aqui) · **Estado**
> planejado · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 ·
> **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026, segunda rodada, e 13/10/2026
> (nenhuma dúvida daqui respondida)

O elenco que aceitou passa a ler no card do portal para quem é a festa, e a equipe interna ganha um
painel no evento em que a comercial confere o que a cliente escreveu antes de liberar. Hoje o nome
só existe dentro do formulário: a "observação Aniversariante" da 298 tem zero linhas, porque 16 de
17 formulários desde 14/09 foram ligados sozinhos a eventos criados sem eles; 57 dos 96 eventos
futuros já têm o nome num formulário. Maior dúvida: quem é escalado sem convite vê o nome? (Q1).
Evento cancelado: a pendência apaga, o card sai do portal com o evento e o que foi conferido fica
guardado no evento, sem chegar a ninguém, e o painel dele fica só de leitura (seção 4.4, premissa
23; 1c-Q7 = A).

## 1. O pedido

O `docs/specs/PLANO_BACKLOG_SETEMBRO.md` **não transcreve a nota do Keep** deste item: da nota ficaram
só as duas decisões do dono, a premissa da triagem e a linha da tabela de ondas. Copio as quatro
como estão; nenhuma frase abaixo é paráfrase.

Decisões do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md:93-94`, seção "Decisões do dono (22–23/09, não
reabrir)"):

> | D11 | Aniversariantes: quem vê | Equipe interna e elenco que **aceitou** o evento. O convite não muda. |
> | D12 | Aniversariantes: fonte | Vem do formulário, mas **exige a conferência da comercial** antes de ir ao portal. |

Premissa da triagem para a D12 (`:123-124`, "Premissas minhas (o dono pode corrigir no clarify da
feature)"):

> - D12: a falta de conferência aparece como pendência na faixa do evento, como o chip de Logística
>   da 302.

Linha da tabela de ondas (`:141`):

> | 4 | Aniversariantes no evento e no portal | 1 | M | a decidir | D11 + D12. Depende da 298b. Nome de criança só depois do aceite. |

O que é do dono, sem código (`:172-174`):

> - Rodar no Shell do Render os scripts de produção que as features entregarem (retroativo do BV,
>   sugestão de aniversariantes nos eventos já agendados): o classificador bloqueia `--execute` por
>   SSH.

Riscos transversais que citam o item (`:189-194`):

> - **Deploy cruzado**: campo novo no payload do portal, na gestão NFC e no snapshot do orçamento
>   nasce opcional no TypeScript e neutro quando ausente.
> - **Textos que mentem** e não podem ser copiados para as specs: […] e os trechos de `docs/01`,
>   `docs/02` e `docs/04` sobre "quantidade de aniversariantes" e sobre acréscimos apontados pela
>   triagem.

Fato 5 e a recontagem de 29/09 (`:46-49` e `:66-71`), que são a razão de este item depender do
1d (298b):

> 5. **O formulário perde a idade e o nome do aniversariante** em parte das respostas:
>    `app/formularios/pre_evento_ops.py:42-43` não conhece as chaves do WhatsForm
>    `idade_a_completar_do_aniversariante` e `qual_o_nome_do_a_aniversariante` (a triagem mediu 720
>    e 360 respostas no espelho).
>
> - **298b**: dos 202 formulários desde 01/06, perdem-se de verdade só
>   `idade_a_completar_do_aniversariante` (70) e
>   `gostaria_que_a_confirmacao_do_evento_seja_com_assessoria_se_sim_digite_o_telefone` (36).
>   `qual_o_nome_do_a_aniversariante` tem **zero** ocorrências em produção — o nome chega como
>   `nome_do_aniversariante`, que já é conhecido. As outras chaves desconhecidas são de contato (vêm
>   das colunas da resposta) ou o endereço da contratante (excluído de propósito).

A premissa da D10 (`:120-122`) cita este item como padrão — "sem migration se couber numa
Observação rotulada "Acessórios", no padrão do aniversariante" — e por isso a seção 2 confere o
que esse "padrão do aniversariante" é de fato no código.

## 2. O que existe hoje

Tudo abaixo foi aberto nesta base (`f6ad283`). "Aniversariante" não é campo de nada: é um texto
dentro de uma observação, e só em um dos caminhos pelos quais o formulário chega ao evento.

**No banco e no modelo**

- `CalendarEvent` não tem coluna de aniversariante, idade nem conferência
  (`app/models.py:239-343`, lidas todas). O único "nome de criança" estruturado do sistema é o da
  Loja Virtual: `VirtualOrder.child_name`/`child_age`, serializado no detalhe do evento VIRTUAL em
  `app/api/agenda_read.py:887-888` — outro domínio, outra tabela, não se reaproveita.
- `EventObservation` (`app/models.py:803-816`) é `obs_type` (`text`/`link`/`image`), `content`,
  `file_path`, `label` (`String(200)`, "descrição opcional") e `created_at`. Não tem autor, não tem
  "conferido", não tem `updated_at`, e não existe edição: só criar e apagar
  (`app/calendar/observation_ops.py:19` e `:68`).
- `FormResponse` guarda as respostas em `data` (JSON em texto, `[chave, rótulo, valor]`) e liga-se
  ao evento por `event_id` (`app/models.py:1991`, `:2004`); a origem do vínculo fica em
  `event_link_source` (`auto_date` | `auto_client` | `manual`, `:2006`).
- O formulário **comum** pergunta "Nome do Aniversariante" (`nome_aniversariante`) e "Idade a
  Completar do Aniversariante" (`idade_aniversariante`), os dois `texto_curto` e **opcionais**; o
  **corporativo não pergunta** nenhum dos dois (tabela `form_field_definitions` do espelho, seção
  3). Não existe campo "quantidade de aniversariantes" em formulário nenhum.

**O "padrão do aniversariante" que a premissa da D10 cita**

- É uma observação de texto rotulada, montada em `app/formularios/pre_evento_ops.py:282-299`
  (`_observacoes`): `nome, idade` saem de `SINONIMOS["aniversariante"]` e `SINONIMOS["idade"]`
  (`:42-43`) e viram `"<nome>, <idade> anos"` quando a idade é só dígitos, senão os dois textos
  juntos por vírgula (`:285-289`); a lista devolve `{"label": "Aniversariante", "text": …}`
  (`:292`, `:299`).
- Esse extrato só é servido por `GET /api/formularios/respostas/<id>/para-evento`
  (`app/api/formularios_admin_read.py:167-194`), com gate de quem cria evento (`:175`) e **409
  quando o formulário já tem evento** (`:180-183`).
- Quem consome é só o Novo evento: `somarObservacoesDoFormulario`
  (`frontend/apps/internal/src/pages/EventCreatePage.tsx:118-130`) soma as observações rotuladas
  ao estado da tela (`:241`), a comercial pode editar ou apagar antes de salvar, e o `POST
  /api/events` as grava como `EventObservation` comuns (`EventCreatePage.tsx:436-440`;
  `app/calendar/routes.py:3659-3685`, `_create_observations_from_input`).
- Consequência: a observação "Aniversariante" **só nasce quando o evento é criado a partir do
  formulário**. Formulário ligado a evento que já existia (`auto_date`, `auto_client`, "Ligar a
  este evento" da Home, associação manual em `/formularios`) não escreve observação nenhuma — o
  nome fica só dentro do `FormResponse.data`. A seção 3 mede quanto é cada caminho.
- Depois de gravada, a observação é texto livre igual às outras: qualquer usuário logado do ERP
  cria (`app/api/agenda_write.py:403-464`, "Sem gate de papel") e apaga (`:467-480`), e ela vai
  no detalhe do evento para **todo** papel interno que abre a tela
  (`app/api/agenda_read.py:908-919`, fora de qualquer `if flags[...]`). Não há como saber se a
  comercial conferiu, nem quem escreveu.

**O que o 1d (298b) muda nisso**

- Hoje `SINONIMOS["idade"]` é `("idade_aniversariante", "idade_do_aniversariante")`
  (`pre_evento_ops.py:43`); a carga WhatsForm gravou `idade_a_completar_do_aniversariante`, que
  não está na tupla. Para essas respostas a observação sai só com o nome, sem idade. O nome
  (`nome_do_aniversariante`) já é conhecido (`:42`). O 1d acrescenta a chave; este item lê a idade
  pelo mesmo `SINONIMOS`, então depende dele para a idade — não para o nome.

**Quem mais lê o aniversariante hoje**

- A Fila de Impressão 3D lê o formulário cru, não a observação: `serialize_form_response`
  (`app/impressoes3d/impressoes3d_ops.py:564-589`) devolve todos os campos preenchidos, por seção,
  e o diálogo "Ver Detalhes para Impressão" os lista
  (`frontend/apps/internal/src/pages/Fila3DPage.tsx:81`).
- A tela `/formularios` também mostra o formulário cru: `GET /api/formularios/respostas/<id>`
  devolve `data_sections` (`app/api/formularios_admin_read.py:85-90`, `:126-148`), com gate
  `_require_vendas` = COMERCIAL, FINANCEIRO ou SUPERADMIN (`:34-37`). Hoje, portanto, o nome que a
  cliente escreveu só chega a esses três papéis e ao Artista 3D (Fila); CASTING, FIGURINO e ENSAIO
  não o leem em tela nenhuma — passam a ler com a `sugestao` no detalhe do evento (premissa 4).
- (crítica de completude, 02/10) **A frase acima vale só para o formulário. A descrição do evento
  já carrega o aniversariante**: o texto que vem do Google Agenda/Kommo fica em
  `CalendarEvent.description`, sai no detalhe para todo usuário logado
  (`app/api/agenda_read.py:712`, fora de qualquer flag) e é o painel "Resumo para WhatsApp" da
  aba Resumo (`frontend/apps/internal/src/components/EventDetail/ObservacoesSection.tsx:184-198`).
  No espelho, **63 dos 96 eventos futuros** têm a palavra "aniversariante" na descrição (3.8) —
  Casting, Figurino, Ensaio, o Revendedor EducaManto e quem tem acesso à agenda do Google já leem
  o nome ali hoje. O portal **não** recebe a descrição (`_role_summary`,
  `app/talent_portal/portal_ops.py:268-332`, não a serializa), e o título não traz o nome em
  nenhum dos 57 (3.8). Este item não mexe na descrição (4.7).
- `[texto que mente]` "idade e a **quantidade** de aniversariantes": a frase está em
  `app/impressoes3d/impressoes3d_ops.py:569`, `app/api/impressoes3d_read.py:59-60`,
  `Fila3DPage.tsx:81` ("idade e nº de aniversariantes"), `docs/01_SISTEMA_E_BANCO.md:1072` e
  `docs/02_MAPA_DE_PAGINAS_E_UX.md:1956`. Não existe campo de quantidade: o que há é **um** campo
  de nome em texto livre, onde a cliente às vezes escreve dois nomes. `docs/02:905` diz o certo
  ("Nome do Aniversariante" e "Idade a Completar do Aniversariante").
- `docs/04_GUIA_DE_DOMINIOS.md` **não tem a palavra "aniversariante"** nesta base (grep sem
  resultado): o PLANO (`:193`) cita o `docs/04` entre os textos que mentem, mas o trecho não
  existe lá. Nada a corrigir no `docs/04` por este motivo; ele ganha o fluxo novo (seção 5).

**A faixa de pendências e o aviso da 302 (tela interna)**

- O "chip de Logística" não mora em `EventHeader.tsx` (que de selo só tem os badges de tipo e de
  confirmado, `:383-390`; a caixa "Evento cancelado", `:408-420`, e o `SumiuDoGoogleBanner` da
  303, `:423`, também moram lá): mora em `calcularPendencias`
  (`frontend/apps/internal/src/components/EventDetail/ResumoSection.tsx:307-425`), desenhada por
  `PendenciasStrip` (`:440-467`) e montada em `EventDetailPage.tsx:92`. O chip de Logística
  (`:346-367`) acende para quem tem `can_edit_event`, em evento futuro com pelo menos uma pessoa
  escalada, e leva à aba `producao`. A regra é **calculada no React** a partir do payload; o
  servidor não manda "pendências".
- O aviso que explica o chip é `AvisoLogisticaFaltando`
  (`frontend/apps/internal/src/components/EventDetail/LogisticaSection.tsx:349-371`), com a mesma
  condição do chip "de propósito" (`:344-347`), mostrado só a quem pode editar (`:379`).
- As flags vêm de `_role_flags` (`app/api/agenda_read.py:155-204`): `can_confirm` e
  `can_edit_core` = COMERCIAL ou SUPERADMIN (`:185`, `:199`); `can_edit_event` inclui CASTING,
  FIGURINO e FINANCEIRO (`:186-192`). Todas respeitam a impersonação do Superadmin.

**O portal (302 + 303)**

- `get_agenda` (`app/talent_portal/portal_ops.py:335-408`) devolve `pending_invites`
  (`invite_status="pending"`, `:357-364`), `upcoming` e `history`. **`upcoming` não exige aceite**
  desde a 230: usa `nao_recusada()` (`:98-111`, `:370-377`), que inclui convite pendente e convite
  nunca enviado (`invite_status IS NULL`). Evento cancelado some das três listas (`:355`) e
  também do Histórico do portal (`get_historico`, `:889`, filtro em `:913`) — conferido em 06/10,
  na segunda rodada: no portal o cancelado já não aparece em lugar nenhum, que é a regra geral da
  1c-Q4.
- A fronteira entre `upcoming` e `history` é o **início** do evento, não o fim: `start_at >= now`
  (`:374`) contra `start_at < now` (`:383`). E a tela da Agenda só desenha `upcoming`
  (`PortalAgendaPage.tsx:143-154`; o `history` vem no payload e não é desenhado desde a 302). O
  card sai de "Próximos eventos" no minuto em que o show começa — e o que estiver só em `upcoming`
  sai junto (pesa na Q3).
- O bloco "Antes do evento" (`before_event`: ensaio, maquiagem, saída) é montado por
  `_antes_do_evento` (`:183-265`) numa consulta só para a agenda inteira e entregue por
  `_role_summary` (`:268-332`) **também aos convites pendentes** (`:405`). Ou seja: o caminho que a
  302 abriu **não tem portão de aceite** — reusar `before_event` para o nome da criança violaria a
  D11.
- O aceite é `accept_invite` (`:415-422`): grava `invite_status = "accepted"`. `_role_summary` já
  manda `invite_status` (`:317`) e `em_confirmacao` (303, `:321`).
- No React do portal: o card da agenda é `RoleCard`
  (`frontend/apps/portal/src/pages/PortalAgendaPage.tsx:13-106`); o bloco é `AntesDoEvento`
  (`frontend/apps/portal/src/components/AntesDoEvento.tsx:28-76`, `AccordionRow` recolhido, some
  quando vazio); o tipo é `PortalRole`/`PortalBeforeEvent`
  (`frontend/apps/portal/src/lib/portalAgenda.ts:7-77`), com os campos novos da 302/303
  opcionais. O mesmo `AntesDoEvento` aparece na tela de Convites (`PortalConvitesPage.tsx:49`).

**Como o formulário chega ao evento (os caminhos em que a sugestão teria de nascer)**

- Todo vínculo resposta→evento passa por `apply_event_link`
  (`app/formularios/formularios_ops.py:465-503`), "núcleo ÚNICO" desde a 298. Ele limpa o
  encerramento, grava `event_id`/`event_link_source`, leva a cliente e apaga o aviso — **não toca
  em observação nem em campo do evento**.
- Quem chama: a criação do evento com formulário (`app/calendar/routes.py:3635`, `source="manual"`);
  a edição em bloco (`vincular_formulario_ao_evento`, `formularios_ops.py:542-558`, chamada em
  `app/calendar/event_ops.py:950`); o painel "Pré-contrato" da aba Comercial
  (`set_event_form_response`, `event_ops.py:1173-1206`, endpoint em
  `app/api/agenda_write.py:1194-1226`); "Ligar a este evento" da Home
  (`destino_ops.confirmar_sugestao`, `app/formularios/destino_ops.py:252-282`); a associação
  manual de `/formularios` (`link_event`, `formularios_ops.py:518-539`); e o automático por data
  + telefone (`_attempt_auto_link`, `formularios_ops.py:870-905`, `source="auto_date"`), que roda
  no envio público (`app/api/formularios_write.py:124`) e no ciclo do sync
  (`retry_auto_link_pending`, `formularios_ops.py:941-966`, chamada em
  `app/calendar/sync.py:182`).
- Um evento pode ter **mais de um** formulário: `CalendarEvent.form_responses` é lista (backref em
  `app/models.py:2036`), e o detalhe do evento mostra só o primeiro
  (`app/api/agenda_read.py:934`, `event.form_responses[0]`).
- `auto_client` aparece no comentário do modelo (`app/models.py:2005`) e em 78 linhas do espelho,
  mas nenhum código desta base grava esse valor (grep em `app/`): é histórico.

**O convite e as outras superfícies que o artista lê ("o convite não muda", D11)**

- E-mail de convite: `send_invite_email` (`app/email_service.py:209-266`) manda evento (título),
  função ou personagem, data, local, saída, maquiagem e cachê. Nada de aniversariante.
- Aviso de alteração: `notify_accepted_roles` (`app/calendar/event_ops.py:60-75`) grava o texto da
  mudança em `EventRole.change_description` (lido no card do portal) **e manda e-mail** com o
  mesmo texto (`send_event_changed_email`, `app/email_service.py:375-402`). Qualquer frase que
  passe por aqui sai do portal por e-mail.
- Mensagem de confirmação para a cliente: `buildConfirmacaoMsg`
  (`frontend/apps/internal/src/lib/eventDetail.ts:207-218`) leva personagens, data e local — não
  cita o aniversariante.
- "Confirmar evento" (feature 116): `toggle_confirmed` (`event_ops.py:125-151`) grava
  `confirmed_at`/`confirmed_by_id` e um `EventLog`; gate COMERCIAL ou SUPERADMIN
  (`app/api/agenda_write.py:356-369`, `_can_confirm` em `:78-82`). É o molde mais próximo de uma
  "conferência da comercial" que o sistema já tem.

**Onde a tela interna receberia o bloco**

- A aba Resumo é `PendenciasStrip` + `DadosEventoPanel` à esquerda e `WhatsAppSummary` +
  `ObservacoesSection` à direita (`frontend/apps/internal/src/pages/EventDetailPage.tsx:88-103`).
  ENSAIO não tem abas (`:231-237`) e o servidor devolve o payload dele antes dos blocos de show
  (`app/api/agenda_read.py:782-785`).
- Comandos de manutenção com `--execute` moram em `app/cli.py` (`formularios-avisos-resolvidos`
  em `:854`, `formularios-cliente-do-evento` em `:890`, os dois da 298): padrão "só conta" sem a
  flag, grava com ela.
- A última migration é `a7c3e91f4d28` (303,
  `migrations/versions/a7c3e91f4d28_evento_sumiu_do_google.py:23`), filha de `e5a1c7d93b20`.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho desta rodada é fresco: último evento criado em 30/09 21:55, último formulário em 30/09
20:43 (os dois `created_at` são UTC: 18:55 e 17:43 em Brasília). "Futuro" abaixo = `start_at >= '2026-10-01'`, não cancelado, tipo diferente de `ENSAIO`.
Todas as consultas são `SELECT` e repetem em produção antes do specify.

**3.1 A observação "Aniversariante" nunca foi gravada.** Das 47 observações do espelho, 40 não têm
rótulo e as 7 rotuladas são texto livre da equipe; **nenhuma** tem o rótulo "Aniversariante" (nem
"Tema", "Espaço" ou "Briefing"). O "padrão do aniversariante" existe no código desde 14/09 e tem
zero linhas.

```sql
SELECT label, count(*) FROM event_observations WHERE label IS NOT NULL GROUP BY 1 ORDER BY 2 DESC;
SELECT count(*) AS total, count(*) FILTER (WHERE label IS NULL) AS sem_rotulo
FROM event_observations;
```

O motivo está no caminho: desde 14/09 (298 em produção) 17 formulários ganharam evento, **16 por
`auto_date`** (o evento foi criado sem o formulário e o sync ligou depois) e **1 por `manual`**
(evento 1336, zero observações). A comercial não cria o evento pelo formulário; o formulário
encontra o evento depois. Qualquer desenho que dependa do Novo evento para trazer o nome cobre 1
caso em 17 — **no máximo**: o formulário desse 1 (4025) tem tema, aniversariante, idade, espaço e
personagens preenchidos, e o evento não tem observação nenhuma; se tivesse nascido pelo
pré-preenchimento da 298 (`?form_response_id=`, `EventCreatePage.tsx:143-149`) teria pelo menos
quatro observações rotuladas. `manual` é também o que grava o seletor de pré-contrato do próprio
Novo evento (`EventCreatePage.tsx:683`, que só manda o id, sem pré-preencher nada), o painel
"Pré-contrato", a Home e `/formularios`. O pré-preenchimento com observação "Aniversariante" não
foi usado até o fim nenhuma vez.

```sql
SELECT fr.event_link_source, count(*)
FROM form_responses fr JOIN calendar_events e ON e.id = fr.event_id
WHERE fr.created_at >= '2026-09-14' GROUP BY 1;
```

**3.2 O que há para sugerir nos eventos já agendados** (o alvo do script do PLANO):

| Tipo | Futuros | Com formulário | Com nome no formulário | Nome + idade hoje | Nome + idade depois do 1d |
|---|---|---|---|---|---|
| R&I | 57 | 41 | 41 | 30 | 36 |
| SHOW | 20 | 16 | 14 | 9 | 14 |
| CORP | 9 | 0 | 0 | 0 | 0 |
| VM (Visita Mágica) | 5 | 2 | 2 | 1 | 1 |
| EDUCAMANTO | 4 | 0 | 0 | 0 | 0 |
| (sem tipo) | 1 | 0 | 0 | 0 | 0 |
| **Total** | **96** | **59** | **57** | **40** | **51** |

Leitura: 57 dos 96 eventos futuros já têm o nome dentro de um formulário ligado; o 1d devolve a
idade a 11 deles; 37 não têm formulário (16 R&I, 4 SHOW e todos os CORP e EDUCAMANTO), e aí o
nome só existe se a comercial digitar. `VM` é **Visita Mágica** (`DadosEventoBlock.tsx:104`), não
o canal virtual: no espelho inteiro, os 3 eventos VM com formulário trazem nome de aniversariante
(R&I: 123 de 130; SHOW: 44 de 46; CORP: 0 de 1). Não há evento `VIRTUAL` no espelho.

```sql
WITH campos AS (
  SELECT fr.id AS form_id, fr.event_id, c->>0 AS chave, btrim(c->>2) AS valor
  FROM form_responses fr, jsonb_array_elements(fr.data::jsonb) s,
       jsonb_array_elements(s->'campos') c
  WHERE jsonb_array_length(c) = 3 AND btrim(coalesce(c->>2,'')) <> ''
), por_form AS (
  SELECT form_id, event_id,
    max(valor) FILTER (WHERE chave IN ('nome_aniversariante','nome_do_aniversariante')) AS nome,
    max(valor) FILTER (WHERE chave IN ('idade_aniversariante','idade_do_aniversariante'))
      AS idade_hoje,
    max(valor) FILTER (WHERE chave IN ('idade_aniversariante','idade_do_aniversariante',
      'idade_a_completar_do_aniversariante')) AS idade_1d
  FROM campos GROUP BY 1, 2
), fut AS (
  SELECT id, event_type FROM calendar_events
  WHERE start_at >= '2026-10-01' AND cancelled_at IS NULL
    AND coalesce(event_type,'') <> 'ENSAIO'
)
SELECT coalesce(f.event_type,'(sem tipo)') AS tipo, count(DISTINCT f.id) AS futuros,
  count(DISTINCT f.id) FILTER (WHERE p.form_id IS NOT NULL) AS com_form,
  count(DISTINCT f.id) FILTER (WHERE p.nome IS NOT NULL) AS com_nome,
  count(DISTINCT f.id) FILTER (WHERE p.nome IS NOT NULL AND p.idade_hoje IS NOT NULL) AS hoje,
  count(DISTINCT f.id) FILTER (WHERE p.nome IS NOT NULL AND p.idade_1d IS NOT NULL) AS com_1d
FROM fut f LEFT JOIN por_form p ON p.event_id = f.id GROUP BY 1 ORDER BY 2 DESC;
```

**3.3 Como a cliente escreve** (204 formulários desde 01/06; 195 com nome, 186 com idade contando
a chave do 1d):

| Medida | Respostas |
|---|---|
| Nome com separador (" e ", vírgula, "&", "/", "+") — mais de um aniversariante num campo só | 25 de 195 |
| Nome de um aniversariante só, com uma palavra | 91 de 195 |
| Nome de um aniversariante só, com duas palavras (composto ou nome + sobrenome) | 41 |
| Nome de um aniversariante só, com três palavras ou mais (nome completo) | 38 |
| Nome com mais de 40 caracteres (o maior tem 59) | 5 |
| Idade só com dígitos ("5") | 44 de 186 |
| Idade "N anos" / "N aninhos" | 123 |
| Idade com dois números ("4 e 1 ano") | 13 |
| Idade com outro texto e número | 4 |
| Idade sem número nenhum | 2 |
| Idade de adulto (18 ou mais, entre as só-dígitos) | 4 |
| Idade preenchida sem nome | 0 |

Leitura: a idade é **texto** em 76% das respostas e não dá para tratar como número; um em cada
oito formulários traz dois aniversariantes no mesmo campo — é isso que a conferência da comercial
vai separar. O campo "quantidade de aniversariantes" dos docs não existe (seção 2).

```sql
-- forma da idade (mesma CTE `campos`, com fr.created_at >= '2026-06-01' e as três chaves)
SELECT CASE
    WHEN valor ~ '^\d{1,3}$' THEN '1 so digitos'
    WHEN valor ~ '^\d{1,3}\s*(anos?|aninhos?)\.?$' THEN '2 N anos'
    WHEN valor ~ '\d.*(\se\s|,|/|&).*\d' THEN '4 duas idades'
    WHEN valor ~ '\d' THEN '5 outro texto com numero'
    ELSE '6 sem numero' END AS forma, count(*)
FROM (SELECT lower(valor) AS valor FROM campos
      WHERE chave IN ('idade_aniversariante','idade_do_aniversariante',
                      'idade_a_completar_do_aniversariante')) t GROUP BY 1 ORDER BY 1;
-- nomes com separador: count(*) FILTER (WHERE nome ~* '(\s+e\s+|,|&|/|\+)')
-- palavras por nome (revisão de negócio, 02/10; pesa na Q4): entre os nomes SEM separador,
--   array_length(regexp_split_to_array(btrim(nome), '\s+'), 1) = 1 | = 2 | >= 3  →  91 | 41 | 38
```

**3.4 Mais de um formulário no mesmo evento.** 148 eventos têm 1 formulário, 28 têm 2, 4 têm 3 e 1
tem 4. Entre os futuros, 5 têm mais de um formulário e **1** tem formulários com nomes de
aniversariante diferentes — a sugestão precisa aceitar lista.

```sql
SELECT n AS forms_no_evento, count(*) FROM (
  SELECT event_id, count(*) n FROM form_responses WHERE event_id IS NOT NULL GROUP BY 1
) t GROUP BY 1 ORDER BY 1;
```

**3.5 Quem veria no portal (D11).** Escalações com talento em eventos futuros: 108.

| Convite | Escalações | Quem são |
|---|---|---|
| `accepted` | 57 (36 talentos, 15 eventos) | 46 personagens, 9 Coordenador, 2 Técnico de Som |
| `pending` | 24 (19 talentos, 15 eventos) | 17 personagens, 6 Coordenador, 1 Transporte |
| nunca enviado (`NULL`) | 27 (7 talentos, 18 eventos) | 15 Técnico de Som (Presença), 10 Técnico de Som, 2 Coordenador |

Hoje as três linhas aparecem em "Próximos eventos" do portal (`nao_recusada()`); pela D11 só a
primeira vê o aniversariante. Dos 15 eventos com aceite, **8 têm nome no formulário** (38 aceites)
e 7 não têm. São esses 8 que mudam para o elenco no dia em que a comercial conferir.

As 27 escalações sem convite são três situações diferentes (revisão de negócio, 02/10; é a base
da Q1):

- **15 — "Técnico de Som (Presença)"**, quem vai ao evento (em 15 SHOW; 6 pessoas). A vaga é
  preenchida pela equipe de ensaio por `assign_tech_presence` (`app/calendar/event_ops.py:1733`),
  que não manda convite, e o card dela na tela de casting é somente leitura, "sem convite"
  (`frontend/apps/internal/src/components/EventDetail/CastingSection.tsx:475-483`). É desenho da
  feature 239 (decisões 9 e 11; `app/calendar/casting_ops.py:164-166`: "a presença sai daqui sem
  convite, sem e-mail e sem valor"), não esquecimento. Essa pessoa **não tem como aceitar**.
- **10 — "Técnico de Som"**, a vaga automática do PIX: todas do talento fixo
  (`SOUND_TECH_TALENT_ID`, `app/calendar/routes.py:72`), em SHOW. É a vaga que, pela resposta do
  dono de 30/09, nunca conta como escalado. Outras 2 dessa mesma vaga têm convite aceito.
- **2 — Coordenador** (1 R&I, 1 Visita Mágica): o casting pode clicar em "Convidar"
  (`CastingSection.tsx:412`).

```sql
-- as vagas de apoio, por convite, cargo e se é o talento fixo do som
SELECT coalesce(r.invite_status,'(nunca)') AS convite, r.character_name, e.event_type,
  (r.talent_id = 42) AS talento_fixo, count(*), count(DISTINCT r.talent_id) AS talentos
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
WHERE r.talent_id IS NOT NULL AND r.role_type = 'extra' AND e.start_at >= '2026-10-01'
  AND e.cancelled_at IS NULL AND coalesce(e.event_type,'') <> 'ENSAIO'
GROUP BY 1, 2, 3, 4 ORDER BY 1, 2, 3;
```

```sql
SELECT coalesce(r.invite_status,'(nunca enviado)') AS convite, r.role_type,
  CASE WHEN r.role_type = 'extra' THEN r.character_name ELSE '(personagem)' END AS cargo,
  count(*)
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
WHERE r.talent_id IS NOT NULL AND e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL
  AND coalesce(e.event_type,'') <> 'ENSAIO'
GROUP BY 1, 2, 3 ORDER BY 1, 2, 3;
```

**3.6 Quanto a faixa de pendências acenderia.** 34 eventos futuros têm alguém escalado (16 SHOW,
14 R&I, 3 VM, 1 EDUCAMANTO); 20 deles têm formulário. Dos 30 SHOW/R&I com elenco, 11 não têm
formulário (4 SHOW, 7 R&I). O chip de Logística da 302 foi dimensionado para "11 eventos, pouco o
bastante para ser lido" (`ResumoSection.tsx:350`); um chip de aniversariante em todo evento com
nome a conferir acenderia em **57** no primeiro dia (Q2).

```sql
SELECT e.event_type, count(*) AS futuros_com_elenco,
  count(*) FILTER (WHERE NOT EXISTS (
    SELECT 1 FROM form_responses fr WHERE fr.event_id = e.id)) AS sem_form
FROM calendar_events e
WHERE e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL
  AND coalesce(e.event_type,'') <> 'ENSAIO'
  AND EXISTS (SELECT 1 FROM event_roles r WHERE r.event_id = e.id AND r.talent_id IS NOT NULL)
GROUP BY 1 ORDER BY 2 DESC;
```

As quatro opções da Q2, recontadas na revisão de negócio de 02/10. "Escalado" aqui **não conta a
vaga automática do técnico de som** (resposta do dono de 30/09): 1 SHOW futuro com nome no
formulário só tem essa vaga preenchida.

| Tipo | Futuros | Com nome | Com nome e escalado | Sem nome e escalado |
|---|---|---|---|---|
| R&I | 57 | 41 | 7 | 7 |
| SHOW | 20 | 14 | 10 (11 contando a vaga automática) | 5 |
| VM (Visita Mágica) | 5 | 2 | 1 | 2 |
| **Soma** | **82** | **57** | **18** | **14** |

Opção A = 18; B = 57; C = 57 + 14 = 71; D = 82. Nenhum CORP nem EDUCAMANTO futuro tem nome no
formulário (3.2).

```sql
WITH com_nome AS (
  SELECT DISTINCT fr.event_id
  FROM form_responses fr, jsonb_array_elements(fr.data::jsonb) s,
       jsonb_array_elements(s->'campos') c
  WHERE fr.event_id IS NOT NULL AND jsonb_array_length(c) = 3
    AND c->>0 IN ('nome_aniversariante','nome_do_aniversariante')
    AND btrim(coalesce(c->>2,'')) <> ''
)
SELECT e.event_type, count(*) AS futuros,
  count(*) FILTER (WHERE n.event_id IS NOT NULL) AS com_nome,
  count(*) FILTER (WHERE n.event_id IS NOT NULL AND esc.ok) AS com_nome_e_escalado,
  count(*) FILTER (WHERE n.event_id IS NULL AND esc.ok) AS sem_nome_e_escalado
FROM calendar_events e
LEFT JOIN com_nome n ON n.event_id = e.id
CROSS JOIN LATERAL (SELECT EXISTS (
  SELECT 1 FROM event_roles r
  WHERE r.event_id = e.id AND r.talent_id IS NOT NULL
    AND NOT (e.event_type = 'SHOW' AND r.role_type = 'extra'
             AND r.character_name = 'Técnico de Som' AND r.talent_id = 42)) AS ok) esc
WHERE e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL
  AND e.event_type IN ('R&I','SHOW','VM')
GROUP BY 1 ORDER BY 2 DESC;
```

**3.7 O hábito de "Confirmar evento"** (o molde da conferência): eventos confirmados por mês do
evento — junho 0 de 63, julho 6 de 26, **agosto 40 de 54, setembro 28 de 49**, outubro 4 de 55,
novembro 0 de 23. A comercial confirma perto da data, não quando o evento nasce; o elenco aceita
semanas antes (premissa 8).

```sql
SELECT to_char(date_trunc('month', start_at), 'YYYY-MM') AS mes, count(*) AS eventos,
  count(*) FILTER (WHERE confirmed_at IS NOT NULL) AS confirmados
FROM calendar_events
WHERE start_at >= '2026-06-01' AND start_at < '2026-12-01' AND cancelled_at IS NULL
  AND coalesce(event_type,'') <> 'ENSAIO' GROUP BY 1 ORDER BY 1;
```

**3.8 O nome que já está na descrição do evento** (crítica de completude, 02/10). Os 96 eventos
futuros vieram todos do Google (`google_event_id` preenchido) e 95 têm descrição.

| Tipo | Futuros | Descrição cita "aniversariante" | Formulário e descrição | Só na descrição | Só no formulário |
|---|---|---|---|---|---|
| R&I | 57 | 48 | 40 | 8 | 1 |
| SHOW | 20 | 13 | 13 | 0 | 1 |
| VM (Visita Mágica) | 5 | 2 | 2 | 0 | 0 |
| CORP, EDUCAMANTO, sem tipo | 14 | 0 | 0 | 0 | 0 |
| **Total** | **96** | **63** | **55** | **8** | **2** |

Leitura: (i) a equipe interna inteira já lê o nome na descrição de 63 eventos — a conferência da
D12 não esconde nada de ninguém dentro do ERP, ela decide o que vai **ao portal**; (ii) em 8 R&I
sem nome no formulário o painel nasce "não informado" com o nome a um painel de distância, na
mesma aba — a comercial digita; o sistema não lê a descrição (4.7); (iii) o título não leva o
primeiro nome do aniversariante em nenhum dos 57 eventos com nome, então o convite e a lista de
"Próximos eventos" de quem não aceitou não o mostram hoje.

```sql
WITH com_nome AS ( /* a mesma CTE da 3.6 */ )
SELECT coalesce(e.event_type,'(sem tipo)') AS tipo, count(*) AS futuros,
  count(*) FILTER (WHERE e.description ILIKE '%aniversariante%') AS desc_cita,
  count(*) FILTER (WHERE n.event_id IS NOT NULL AND e.description ILIKE '%aniversariante%')
    AS form_e_desc,
  count(*) FILTER (WHERE n.event_id IS NULL AND e.description ILIKE '%aniversariante%') AS so_desc,
  count(*) FILTER (WHERE n.event_id IS NOT NULL
    AND coalesce(e.description,'') NOT ILIKE '%aniversariante%') AS so_form
FROM calendar_events e LEFT JOIN com_nome n ON n.event_id = e.id
WHERE e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL
  AND coalesce(e.event_type,'') <> 'ENSAIO' GROUP BY 1 ORDER BY 2 DESC;
-- título: lower(title) LIKE '%' || lower(split_part(nome, ' ', 1)) || '%' (nome com 3+ letras) → 0
```

**Recontar em produção antes do specify**: 3.1 (se alguma observação "Aniversariante" nasceu
depois de 30/09), 3.2 e 3.5 (mudam todo dia; a 3.5 é a base da Q1) e 3.6 (dimensiona a Q2).

## 4. Desenho proposto

A ideia em uma frase: o aniversariante passa a ser **dado do evento** (lista de nome + idade, com
quem conferiu e quando); enquanto ninguém conferiu, a tela interna mostra o que o formulário
ligado diz, **lido ao vivo**, como sugestão; o portal só recebe o que foi conferido, e só na
escalação aceita. As partes que dependem de resposta do dono estão marcadas com a pergunta (Q…).

### 4.1 Backend

**Modelo e migration** (uma migration, três colunas anuláveis em `calendar_events`, escrita à mão;
`down_revision` = a cabeça do dia — hoje `a7c3e91f4d28`):

| Coluna | Tipo | O que guarda |
|---|---|---|
| `aniversariantes` | `Text`, nulo | JSON `[{"nome": "...", "idade": "..."}]`. `NULL` = ninguém mexeu; `[]` = "este evento não tem aniversariante". Idade é **texto** (seção 3.3). |
| `aniversariantes_conferido_at` | `DateTime`, nulo | Horário de parede de São Paulo (`now_sp()`), como `cancelled_at` e `google_missing_since` (`app/models.py:297`, `:312`). `NULL` = não conferido. |
| `aniversariantes_conferido_por_id` | `Integer`, FK `users.id`, nulo | Quem conferiu, no molde de `confirmed_by_id` (`app/models.py:287`). |

Por que coluna no evento e não tabela nova: qualquer tabela ligada ao evento entra no caminho de
exclusão do sync (risco transversal do PLANO); coluna vai embora com a linha e não pede entrada em
`_clear_event_side_tables`. Por que não a observação rotulada: ela não tem autor, estado nem
edição, qualquer papel cria e apaga (seção 2) — não há onde guardar "conferido".

**Núcleo novo `app/calendar/aniversariantes_ops.py`** (puro, sem `flask.request`):

- `itens(event) -> list[dict]` — decodifica a coluna (lista vazia se nula ou corrompida, como
  `FormResponse.data_sections`, `app/models.py:2039-2047`).
- `sugestao(event) -> list[dict]` — para cada `FormResponse` ligada ao evento (por `created_at`),
  o par nome/idade lido pelo **mesmo mapa de sinônimos** da 298; sem repetir nome igual
  (comparação sem acento e caixa). Cada item leva `form_response_id`. Não separa "Ana e Caio":
  separar é a conferência.
- `estado(event) -> str` — `conferido` (conferido e com itens) · `sem_aniversariante` (conferido e
  lista vazia) · `a_conferir` (não conferido, com itens gravados ou com sugestão) ·
  `nao_informado` (o resto).
- `salvar(event, itens, conferido, *, actor)` — valida, grava as três colunas, escreve um
  `EventLog` ("Conferiu o aniversariante" / "Alterou o aniversariante" / "Tirou o aniversariante
  do portal"), **sem o nome no texto do log**, e commita. Não chama `notify_accepted_roles` (Q5).
- `para_o_portal(role) -> list[dict] | None` — a regra da D11 num lugar só: devolve os itens
  quando `role.invite_status == "accepted"`, o evento está conferido e a lista não é vazia; senão
  `None`. _(Segunda rodada de 06/10.)_ E o evento não está cancelado: as listas do portal já o
  tiram (`portal_ops.py:355`, `:913`), e a condição repete aqui a regra da 1c-Q4 para que nenhuma
  lista nova do portal leve o nome de um cancelado. Se a Q1 for B ou C, é aqui (e só aqui) que
  entra a exceção de quem foi escalado sem convite: a vaga de presença por
  `casting_ops.e_vaga_de_presenca` (`app/calendar/casting_ops.py:39`), e nunca a vaga automática
  do técnico de som sem convite aceito.

**Reuso (Princípio I)**

- A leitura do formulário reusa `_campos` e `_valor` de `app/formularios/pre_evento_ops.py:96-112`
  por uma função pública nova no mesmo arquivo (`aniversariante_da_resposta(response)`), que é o
  miolo de `_observacoes` (`:284-289`) sem a formatação "N anos". Assim a chave que o 1d
  acrescenta a `SINONIMOS["idade"]` vale aqui sem segunda lista.
- O gate de escrita é `_can_confirm` (`app/api/agenda_write.py:78-82`); a flag de tela é
  `can_confirm` (`app/api/agenda_read.py:185`), que já respeita a impersonação. Os dois **não são
  a mesma regra**: `_can_confirm` lê `current_user.roles` (os papéis reais), então o Superadmin
  "vendo como Casting" recebe `pode_conferir: false` na tela e o `PUT` dele ainda passaria — a
  mesma assimetria que o comentário de `can_group` registra (`agenda_read.py:173-175`). É o
  comportamento do "Confirmar evento" de hoje; fica igual, sem gate novo.
- Para o nome de quem conferiu há dois moldes vivos: a relação `confirmer`
  (`app/models.py:358`, lida em `agenda_read.py:725`) e `_nome_usuario(<id>)`
  (`agenda_read.py:98-103`, usado por `cancelled_by`, `:729`). A seção 5 segue o primeiro (a
  relação precisa de `foreign_keys=[…]`, porque `calendar_events` já tem quatro FKs para `users`);
  o segundo dispensa a relação.
- O log segue `toggle_confirmed` (`app/calendar/event_ops.py:143-149`).
- No portal, o campo novo entra em `_role_summary` (`app/talent_portal/portal_ops.py:268-332`)
  como entrou `em_confirmacao` na 303 (`:321`): lido do evento já carregado por `_com_evento`,
  **nenhuma consulta nova**.

**`pre_evento_ops._observacoes` perde o rótulo "Aniversariante"** (`:292`) e
`extrair_para_evento` ganha a chave `aniversariantes` (lista, mesma forma da sugestão). Motivo:
com o bloco estruturado, a observação seria uma segunda cópia do nome, sem conferência e visível a
todo papel. Não há dado a migrar (zero linhas, seção 3.1).

### 4.2 Contratos

**`GET /api/events/<id>` — alterado, aditivo.** Chave nova `aniversariantes` em todo evento que
não é ENSAIO (o ENSAIO retorna antes, `agenda_read.py:782-785`, e fica sem a chave). RBAC: a
**equipe interna** recebe o bloco (D11); só muda `pode_conferir`. O endpoint em si deixa passar
mais gente do que a equipe interna: `api_event_detail` só tem `@api_login_required`
(`app/api/agenda.py:137-145`), então abrem o evento também o usuário sem papel nenhum e o
**Revendedor EducaManto**, cujo guard libera `/api/events` inteiro (`_REVENDEDOR_ALLOWED_API`,
`app/__init__.py:55`, aplicado em `:749-753`). No espelho há 2 usuários só com esse perfil, nenhum
só MARKETING e 1 sem papel. Para esses dois casos a chave `aniversariantes` fica **ausente** e a
tela não desenha o painel nem o chip (revisão de negócio de 02/10; era a antiga Q7). "Equipe
interna" é a definição que o sistema já tem — qualquer papel menos o Revendedor EducaManto
sozinho, pelos papéis reais (`producao_ops.pode_abrir`, `app/figurino/producao_ops.py:172-177`;
`docs/01_SISTEMA_E_BANCO.md:816`) —, não uma regra nova. O resto do que o revendedor já vê ao
abrir um evento (inclusive as observações) não muda. MARKETING é equipe interna e recebe o bloco.

```json
"aniversariantes": {
  "estado": "a_conferir",
  "itens": [],
  "conferido_em": null,
  "conferido_por": null,
  "sugestao": [ { "nome": "…", "idade": "5 anos", "form_response_id": 4025 } ],
  "aceites": 3,
  "pode_conferir": true
}
```

`itens` é o que está gravado no evento; `sugestao` é o que o(s) formulário(s) ligado(s) dizem
agora (lista vazia sem formulário ou sem nome); `aceites` é quantas escalações `accepted` o evento
tem (para o aviso do painel); `pode_conferir` = COMERCIAL ou SUPERADMIN, com impersonação.
_(13/10, 1c-Q7 = A)_ E só em evento não cancelado: no cancelado `pode_conferir` é `false` para todos
(a tela só consulta, menos os dados de venda), e o painel mostra a lista e o estado sem os botões.

(crítica de completude, 02/10) **Falta uma chave: `escalados`** (inteiro) — quantas vagas com
talento, não dispensadas, **sem contar a vaga automática do técnico de som**. O chip é calculado
no React (`calcularPendencias`), e o React não tem como reconhecer essa vaga: o `elenco` do
payload traz `is_presence` (`agenda_read.py:322`), mas não o talento fixo
(`SOUND_TECH_TALENT_ID`, `app/calendar/routes.py:72`, não existe em nenhum SPA). Sem a chave, a
premissa 21 e as opções A e C da Q2 não se implementam do lado da tela. O critério é o da 303
(`sumico_ops.preso_ao_evento`, `app/calendar/sumico_ops.py:187-195`: SHOW + cargo `extra` +
"Técnico de Som" + talento fixo), contado em memória sobre `event.roles` já carregado — sem
consulta nova e sem chamar `preso_ao_evento`, que vai ao banco várias vezes. O predicado vira
função pequena em `aniversariantes_ops`; a 303 não é tocada.

**`PUT /api/events/<id>/aniversariantes` — novo.**

```json
{ "itens": [ { "nome": "Ana", "idade": "5 anos" } ], "conferido": true }
```

- RBAC: COMERCIAL ou SUPERADMIN (`_can_confirm`). Evento inexistente → **404**; papel errado →
  **403** `Sem permissão` (mesma ordem de `api_toggle_confirm`, `agenda_write.py:360-364`); sem
  sessão → 401 do `api_login_required`.
- `itens: []` com `conferido: true` = "este evento não tem aniversariante" (apaga a pendência).
- `conferido: false` grava os itens sem liberar ao portal — e é como se **tira do portal** o que
  já estava liberado.
- Validação (400 no envelope de `json_error`, com o campo): até 6 itens; `nome` obrigatório, 1 a
  80 caracteres; `idade` opcional, até 40 (era 30; 2 das 186 idades desde 01/06 passam de 30 — a
  maior tem 32 — e a sugestão delas não salvaria como veio); evento ENSAIO recusa.
- Resposta: o detalhe do evento inteiro (`_event_detail_json`, `agenda_write.py:106-109`), como as
  outras escritas da tela. Não escreve no Google, não manda e-mail.
- (crítica de completude, 02/10) **Corpo malformado** → 400 no mesmo envelope, nada gravado:
  corpo que não é objeto JSON, `itens` ausente ou que não é lista, item que não é objeto,
  `conferido` ausente ou que não é booleano. Nome e idade passam por `strip()` antes de medir.
- (crítica de completude, 02/10) **Estado do evento** (premissas 23 a 25): evento ~~**cancelado**,~~
  **passado** e marcado **"sumiu do Google"** aceitam o `PUT` _(13/10: o cancelado não — ver o fim
  deste item)_ — nenhuma escrita desta tela tem
  trava de estado (`api_toggle_confirm`, `agenda_write.py:356-369`, não tem; `grep` por
  `cancelled_at` no arquivo: nenhuma). Evento **VIRTUAL** recusa com 400, como o ENSAIO, e o
  detalhe dele fica sem a chave. Duas gravações ao mesmo tempo: vale a última, sem 409.
  _(Segunda rodada de 06/10.)_ A 1c-Q5 = B recusa no cancelado escalar ou convidar artista, link
  de avaliação e pedido de figurino — conferir o aniversariante não está na lista, e no cancelado
  ele não chega a ninguém (o portal não mostra o evento). ~~Fica aceito enquanto a **Q7 da 1c**
  (aberta: a tela do cancelado fica só para consulta, ou só recusa as ações listadas?) não for
  respondida — ela cita este painel entre os que hoje continuam editáveis. Com a A de lá (ou a C,
  que só libera as anotações), o `PUT` no cancelado é recusado com o motivo pela trava geral da
  1c, e o painel do cancelado fica só de leitura; com a B, fica como está aqui (seção 9).~~
  _(13/10, 1c-Q7 = A com os dados de venda editáveis)_ **No cancelado o `PUT` é recusado, com o
  motivo, e o painel fica só de leitura.** O dono: "dados de venda ainda devam poder ser
  editados, porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor
  não dar para mexer." O aniversariante não é dado de venda: é o "resto". A recusa é a trava
  geral que a 1c põe nas escritas da tela do cancelado (o mesmo envelope e o mesmo texto de
  motivo dela); o endpoint novo daqui entra na lista dessa trava em vez de criar uma segunda — se
  o 4a subir depois da 1c, o `PUT` já nasce com ela; se antes, a 1c o acrescenta. Passado e
  "sumiu do Google" continuam aceitos, como acima.
- (crítica de completude, 02/10) **Comentário `RBAC:` e tabela de gates** (Princípio XIII): o
  endpoint novo entra no comentário `RBAC:` do topo de `agenda_write.py` e na tabela do
  `docs/01` §4.3; o corte "equipe interna" do `GET` entra no `docs/01` §4.4 (escopo de dados no
  servidor).

**`GET /api/portal/agenda` — alterado, aditivo.** Cada item ganha `aniversariantes`:

```json
"aniversariantes": [ { "nome": "Ana", "idade": "5 anos" } ]
```

- Preenchido **só** em `upcoming`, e só na escalação `accepted` de evento conferido com lista não
  vazia. `null` em `pending_invites` (o convite não muda — D11), no `history` (Q3), em escalação
  `pending` ou com convite nunca enviado (Q1) e em evento não conferido.
- RBAC: o de hoje — a consulta já filtra pelo `talent_id` da sessão
  (`app/api/portal_agenda.py:18-22`); quem não está no evento nunca recebe o evento.
- Deploy cruzado: `aniversariantes?: … | null` no TypeScript; ausente = a tela não desenha nada.
- `GET /api/portal/historico` usa o mesmo `_role_summary` (`portal_ops.py:925`) sem passar o
  campo: sai sempre `null`.

(crítica de completude, 02/10) **Quem vê, quem edita e o "deve falhar" de cada endpoint**
(Princípio XIII), num quadro só — a spec copia daqui:

| Quem | `GET /api/events/<id>` (bloco) | `PUT …/aniversariantes` | `GET /api/portal/agenda` |
|---|---|---|---|
| Superadmin, Comercial | lê, `pode_conferir: true` | grava | 401 (não é sessão de talento) |
| Financeiro, Casting, Figurino, Ensaio, Artista 3D, Marketing | lê, `pode_conferir: false` | **403** | 401 |
| Só Revendedor EducaManto; usuário sem papel | abre o evento, **sem a chave** | **403** | 401 |
| Talento com convite aceito | **401** (sessão do portal não vale no ERP) | **401** | lê o nome em `upcoming`, se conferido |
| Talento com convite pendente, recusado ou nunca enviado | 401 | 401 | **`null`** (o nunca enviado é a Q1) |
| Talento que não está no evento | 401 | 401 | não recebe o evento |
| Público, sem sessão | 401 | 401 | 401 |

Não há superfície pública nova, e nenhuma rota pública serializa `CalendarEvent` por inteiro
(não existe `to_dict` genérico no modelo): as três colunas só saem pelos dois serializadores
acima. `GET /api/portal/historico` e `GET …/para-evento` seguem como descrito nesta seção. O
cookie é um só por navegador: quem tem as duas sessões (usuário do ERP que também é talento) passa
nos dois lados, cada um pelo seu portão.

**`GET /api/formularios/respostas/<id>/para-evento` — alterado.** `observacoes` deixa de trazer
`{"label": "Aniversariante"}`; chave nova `aniversariantes: [{nome, idade}]`. RBAC igual
(`_pode_criar_evento`, 403; 404; 409 se já tem evento). Opcional no TypeScript.

**`POST /api/events` — não muda** (premissa 18: a conferência mora só no painel do evento). O
evento nasce sem nada gravado e a sugestão aparece ao vivo no detalhe. Se o dono discordar da
premissa, o endpoint passa a aceitar `aniversariantes: {itens, conferido}` opcional, com o RBAC
de hoje (`_can_create_event`).

### 4.3 Frontend interno

- **Painel "Aniversariantes"** na aba Resumo, coluna esquerda, abaixo de "Dados do evento"
  (`EventDetailPage.tsx:94-96`). Componente novo `EventDetail/AniversariantesSection.tsx`, com o
  `Panel` de `parts.tsx`.
  - Leitura (todo papel interno): a lista "Nome — idade" e o estado em uma linha — "Conferido por
    Fulana em 12/10", "A conferir (veio do formulário)", "Não informado" ou "Este evento não tem
    aniversariante".
  - _(13/10)_ No cancelado, só a leitura (`pode_conferir: false`, 4.2; 1c-Q7 = A).
  - Edição (`pode_conferir`): linhas nome/idade com "Adicionar aniversariante" e remover (com a
    orientação "escreva só o primeiro nome" ao lado do campo, se a Q4 ficar na opção A); os
    campos nascem preenchidos com a sugestão quando nada foi gravado; botões **"Salvar e liberar
    para o elenco"**, **"Salvar sem liberar"** e **"Este evento não tem aniversariante"**. Quando
    o formulário diz algo diferente do que está gravado, uma linha "O formulário diz: …" com
    "Usar".
  - Aviso no topo do painel, no molde de `AvisoLogisticaFaltando`
    (`LogisticaSection.tsx:349-371`, par `gold-soft`/`gold-ink`): "N pessoas já aceitaram este
    evento e ainda não veem o nome do aniversariante no Portal — falta conferir." Mesma condição do
    chip.
- **Chip na faixa de pendências**: uma entrada nova em `calcularPendencias`
  (`ResumoSection.tsx:307-425`), chave `aniversariante`, rótulo "Aniversariante", valor
  "conferido" / "a conferir" / "não informado", aba `resumo`. Só para quem tem `can_confirm`, em
  evento futuro; a regra de quando acende é a Q2 — e "alguém escalado", nela, não conta a vaga
  automática do técnico de som (premissa 21). Evento marcado "sem aniversariante" não ganha chip.
  (crítica de completude, 02/10) Três condições que o molde não dá de graça: (i) "alguém
  escalado" lê `aniversariantes.escalados` do servidor (4.2), não o `elenco`; (ii) **evento
  cancelado não acende** — precisa de `!data.event.cancelled_at` explícito, porque o chip de
  Logística que serve de molde só testa futuro e elenco (`ResumoSection.tsx:351-353`) e o
  cancelado continua abrindo a tela — _(segunda rodada de 06/10)_ pela 1c-Q4 o cancelado sai do
  calendário (nenhuma visão, nem a busca) e das outras telas, e vê-lo passa a ser função da página
  de Cancelamentos (~~se o botão "Mostrar cancelados" fica em alguma tela é a Q6 da 1c, aberta~~
  _(13/10)_ o botão "Mostrar cancelados" não existe em tela nenhuma — 1c-Q6 = A); a
  tela do evento continua abrindo a partir dali, só para consulta (1c-Q7 = A) —; o aviso do painel segue a mesma condição;
  (iii) evento marcado "sumiu do Google" **acende** como qualquer outro (premissa 10: o elenco
  continua vendo).
- (crítica de completude, 02/10) **Erro e limite**: falha do `PUT` (400 de validação, 403, rede)
  mostra a mensagem do envelope e mantém o que a comercial digitou (Princípio V). Sugestão maior
  que o limite (nome com mais de 80, idade com mais de 40) nasce inteira no campo e o erro aparece
  nele ao salvar — nada de cortar em silêncio. Sem `elenco` nem aceite, o painel não mostra o
  aviso; sem formulário e sem nada gravado, mostra "Não informado" e os campos vazios.
- **Novo evento**: não ganha bloco (premissa 18). A única mudança ali vem do servidor:
  `somarObservacoesDoFormulario` (`EventCreatePage.tsx:118-130`) para de receber o rótulo
  "Aniversariante" porque o `para-evento` não o manda mais. Se o dono discordar da premissa, o
  bloco seria `EventFormBlocks/AniversariantesBlock.tsx`, preenchido por
  `para-evento.aniversariantes` com o selo "do formulário" (`SeloDoFormulario`,
  `EventCreatePage.tsx:42`) e a caixa "Conferi o nome e a idade com a cliente" **desmarcada**.

### 4.4 Portal

- Linha nova no `RoleCard` da Agenda (`PortalAgendaPage.tsx:36`, logo abaixo de `RoleLine`):
  componente `components/Aniversariantes.tsx`, ícone `Cake` do `lucide-react`, `text-sm`,
  "Aniversariante: Ana, 5 anos" (ou "Aniversariantes: Ana, 5 anos · Caio, 7 anos"). Fora do
  acordeão "Antes do evento": é para quem o show é, não preparação, e precisa ser lido sem toque.
- Devolve `null` com o campo ausente, nulo ou vazio — o card de quem não aceitou, ou de evento não
  conferido, fica exatamente como hoje. Sem texto do tipo "aguardando conferência": o artista não
  precisa saber do processo interno.
- Tela de Convites: nada muda (D11). Histórico: nada muda com a Q3 = A. Com a B ou a C, a linha
  do evento no Histórico (`frontend/apps/portal/src/pages/PortalHistoricoPage.tsx`, que hoje só
  mostra título, data e cachê) ganha o nome — na B, só enquanto for o dia do evento — e
  `get_historico` passa o campo pela mesma `para_o_portal`.
- (crítica de completude, 02/10) **Mobile (Princípio X)**: a linha quebra em vez de cortar
  (`break-words`, sem `truncate`) — o pior caso do contrato são 6 itens de 80 + 40 caracteres, e
  o maior nome real desde 01/06 tem 59; sem rolagem horizontal de **320 a 430 px**, texto de 14 px
  (`text-sm`, acima do mínimo de 12). A linha não é alvo de toque. O card não diz "aguardando" e
  não muda de altura para quem não vê o nome.
- (crítica de completude, 02/10) O que a tela mostra é o que veio na última carga da agenda
  (premissa 26): não há atualização ao vivo nem ao voltar para a aba.
- _(Segunda rodada de 06/10 — 1c-Q4 e 1c-Q5.)_ **Evento cancelado**: o card sai de "Próximos
  eventos" e do Histórico com o evento (`portal_ops.py:355`, `:913`), e o nome do aniversariante
  sai junto — em qualquer resposta da Q3. O que a comercial conferiu fica gravado no evento, sem
  chegar a ninguém; no ERP a pendência apaga (o chip e o aviso não acendem em cancelado, 4.3) e o
  comando `aniversariantes-pendentes` não o lista. Como o cancelado recusa convidar (1c-Q5 = B),
  não nasce aceite novo nele. O artista escalado recebe o e-mail de cancelamento da 1b (1b-Q11 =
  B), que leva título, personagem e data (`send_removal_email`, `app/email_service.py:341-370`) e
  nunca o nome da criança (premissa 12). Até o cancelamento ele lia o nome; depois, não lê mais.
  _(13/10, quarta rodada — 1c-Q10.)_ O cancelamento passa a pedir ao Casting que tire os
  escalados da escala e avise cada um pelo WhatsApp, com a mensagem pronta da 1c (título, data e
  personagem — nunca o aniversariante, premissa 12, que a 1c já cita); ~~se o e-mail continua ao
  lado é a 1c-Q12, aberta~~ _(13/10, quinta rodada: 1c-Q12 = A)_ o e-mail do cancelamento
  continua ao lado, e tirar da escala do cancelado não manda o segundo. Tirar o artista da escala do cancelado não mexe no que a comercial
  conferiu (as colunas são do evento, não da vaga) e não muda o que o portal mostra: o cancelado
  já não aparece lá, e `para_o_portal` já devolve `None` nele (4.1) — quem aceitou e foi tirado
  depois não lê nada que não lesse antes.

### 4.5 Comando de leitura no lugar do script que grava

`flask aniversariantes-pendentes` em `app/cli.py`: lista os eventos futuros com sugestão a
conferir (id, data, título, quantos já aceitaram), **sem `--execute` e sem escrever nada**. Como
a sugestão é lida ao vivo do formulário ligado, os "eventos já agendados" a recebem no minuto do
deploy; o comando só entrega à comercial a lista do primeiro dia (57 no espelho, 8 deles com
elenco já aceito). Ver premissa 2 na seção 8.

### 4.6 Docs

`docs/01` (as três colunas, os contratos acima e a correção de `:1072`), `docs/02` (painel do
evento, chip, card do portal, Novo evento e a correção de `:1956`), `docs/03` (entrada da
feature), `docs/04` (o fluxo formulário → sugestão → conferência → portal; hoje não há nada a
corrigir lá), `docs/05` (ver 4.7), e a linha "observação Aniversariante" do contrato
`specs/298-formulario-vira-evento/contracts/pre-evento.md:64`.

(crítica de completude, 02/10) Onde, exatamente, no `docs/01`: as colunas em §2.2 (`:217`); o
`PUT` e a chave do detalhe em §3.3 (`:695`); o campo do portal em §3.15 (`:1360`); a linha do
gate na tabela de §4.3 (`:1564`) e o corte "equipe interna" em §4.4 (`:1630`); o comando
`aniversariantes-pendentes` junto dos dois comandos da 298 (`:1291-1292`). O `docs/00` não muda
(sem papel novo, sem topologia nova, sem convenção nova). Três textos que passam a mentir quando a
feature fechar e têm de ser corrigidos no mesmo ciclo: (i) o `docs/specs/PLANO_BACKLOG_SETEMBRO.md`
(`:141`, "Migration: a decidir", e `:172-174`, que manda o dono rodar no Shell do Render a
"sugestão de aniversariantes nos eventos já agendados" — o script não existe mais, premissa 2);
(ii) a premissa da D10 no mesmo PLANO (`:120-122`), que cita o "padrão do aniversariante" como
observação rotulada — o padrão deixa de existir; (iii) a frase da seção 2 deste plano sobre
Casting, Figurino e Ensaio não lerem o nome (corrigida na seção 2). No `docs/05` entra também: a
descrição do evento leva o nome do aniversariante a todo usuário logado e ao Google Agenda (3.8).

### 4.7 O que NÃO fazer, e por quê

- **Não pôr o nome em `before_event`**: o bloco vai também aos convites pendentes
  (`portal_ops.py:405`) — seria nome de criança antes do aceite.
- **Não mexer em `send_invite_email`, no lembrete de convite nem na mensagem de WhatsApp do
  casting**: "o convite não muda" (D11). O portão é `git diff` vazio em `app/email_service.py`.
- **Não passar o nome por `notify_accepted_roles`**: a frase vira e-mail
  (`event_ops.py:60-75`). Se o dono quiser aviso (Q5), o texto é genérico, sem o nome.
- **Não gravar a sugestão no evento ao ligar o formulário**: seriam os seis chamadores de
  `apply_event_link` (seção 2) ganhando uma escrita nova no evento, e uma cópia que envelhece
  quando a cliente reenvia o formulário. `apply_event_link` fica intacto.
- **Não separar "Ana e Caio" por regex**: 25 de 195 nomes têm separador, mas "e" também aparece
  dentro de nome; quem separa é a comercial, e é isso que a conferência confere.
- **Não converter a idade em número**: 76% das respostas são texto ("5 anos", "4 e 1 ano").
- **Não trocar a fonte da Fila de Impressão 3D**: ela continua lendo o formulário cru
  (`impressoes3d_ops.py:564`); passar a Fila para o dado conferido é outra conversa.
- **Não levar o aniversariante ao título, à descrição nem ao Google Agenda**: a descrição vai para
  o Google (`EventCreatePage.tsx:115-116`) e o título lista o elenco.
- **Não tocar no portal Jinja legado nem no detalhe Jinja do evento**: código novo não devolve
  HTML (`CLAUDE.md` §1).
- (crítica de completude, 02/10) **Gêmeos Jinja: nenhum a manter igual.** O que ainda é Jinja —
  `calendar`, `financeiro` e `auth` (`docs/decisoes/PARADA_REMOCAO_JINJA.md:29-35`) — só responde pelo
  domínio direto do backend. O `app/talent_portal/routes.py` só serve foto: não há portal Jinja a
  vazar o nome. As três colunas não têm leitor nem escritor Jinja; a edição Jinja do evento não
  as zera (o ORM só grava atributo alterado); a exclusão e o cancelamento Jinja levam as colunas
  com a linha. O "Confirmar evento" tem gêmeo (`_handle_toggle_confirmado`); a conferência
  **não** ganha um. Nada em `app/financeiro/routes.py`: o item não toca em dinheiro.
- (crítica de completude, 02/10) **Não ler o nome da descrição do evento** (seção 3.8): é texto
  livre do Kommo, reescrito pelo sync a cada rodada (`app/calendar/routes.py:2273-2274`), e a D12
  fixou a fonte no formulário. Os 8 R&I com o nome só na descrição a comercial digita, com o
  "Resumo para WhatsApp" na mesma aba.
- (crítica de completude, 02/10) **Não pôr as três colunas em `SATELLITE_FIELDS_CLEARED`**
  (`app/calendar/group_ops.py:47`): agrupar apaga os campos comerciais do satélite, e
  aniversariante não é campo comercial — o dia que entra num grupo mantém o que foi conferido
  (premissa 11).
- **Não limpar as observações antigas com o contrato inteiro colado** (3 eventos passados — 294 e
  300, de julho, e 311, de setembro — têm a mensagem do WhatsForm, com CPF e dados da contratante,
  numa observação sem rótulo que todo papel interno lê; outras 2 observações sem rótulo, nos
  eventos 293 e 300, citam o aniversariante em texto livre): fica registrado como dívida no
  `docs/05`, junto com "observação sem gate de papel".

## 5. Arquivos a tocar

**Backend**

- `app/models.py` — as três colunas em `CalendarEvent` (junto do bloco de confirmação, `:284-287`)
  e a relação `aniversariantes_conferente` (para o nome de quem conferiu).
- `migrations/versions/<rev>_evento_aniversariantes.py` — novo, escrito à mão (três
  `add_column`, sem índice; `downgrade` com três `drop_column`).
  (crítica de completude, 02/10) Faltava a chave estrangeira: há dois moldes na base e a spec
  escolhe um. O da 116 declara a FK dentro do `add_column`
  (`migrations/versions/c9d0e1f2a3b4_event_confirmed.py:24`) e o `downgrade` é só `drop_column`
  — é o que "três `add_column`, três `drop_column`" supõe. O da 224 cria a FK com nome
  (`b8e4d27a91f5_cancelamento_de_evento.py:38-45`) e a derruba antes da coluna (`:56-59`). Em
  qualquer um, o modelo declara a mesma FK (`db.ForeignKey("users.id")`), como
  `confirmed_by_id` (`app/models.py:287`). Nome provisório do arquivo:
  `<rev>_evento_aniversariantes.py`. Reversível; sem dado a preencher (as colunas nascem nulas e
  nulo já é o estado "ninguém mexeu"); nenhum script de backfill.
- `app/calendar/aniversariantes_ops.py` — novo: `itens`, `sugestao`, `estado`, `salvar`,
  `para_o_portal`, validação.
- `app/formularios/pre_evento_ops.py` — função pública `aniversariante_da_resposta`; `_observacoes`
  (`:282-299`) perde o rótulo; `extrair_para_evento` (`:395-415`) ganha `aniversariantes`.
- `app/api/agenda_read.py` — o bloco `aniversariantes` no detalhe (perto de `observations`,
  `:908`, fora dos `if flags[...]`).
- `app/api/agenda_write.py` — `PUT /events/<id>/aniversariantes` (ao lado de `confirm`, `:356`).
  `_build_create_event_data` (`:748-817`) **não** é tocado (premissa 18).
- `app/calendar/routes.py` — **não** é tocado (premissa 18). Só se o dono quiser o bloco no Novo
  evento: uma chamada a `aniversariantes_ops` na criação, ao lado de
  `_create_observations_from_input` (`:3765`). É o arquivo-deus da agenda (`docs/00` §7): uma
  linha, sem refatorar. `_create_event_core` (`:3688`) tem **dois** chamadores — a API
  (`agenda_write.py:895`) e o gêmeo Jinja `create_event()` (`routes.py:3941`, chamada em
  `:4035`), que monta o `data` por `request.form` e nunca terá a chave: a leitura seria
  `data.get("aniversariantes")`, neutra quando ausente, e o Jinja não ganharia campo.
- `app/talent_portal/portal_ops.py` — `_role_summary` (`:268`) ganha o campo; `get_agenda`
  (`:397-408`) passa o valor só em `upcoming`.
- `app/cli.py` — comando `aniversariantes-pendentes` (leitura).

**Frontend interno**

- `frontend/apps/internal/src/lib/agenda.ts` — `EventoDetalhe.aniversariantes?` (`:302`).
- `frontend/apps/internal/src/lib/aniversariantes.ts` — novo: mutação do `PUT`, no molde de
  `lib/observations.ts`.
- `frontend/apps/internal/src/components/EventDetail/AniversariantesSection.tsx` — novo: painel,
  aviso e formulário.
- `frontend/apps/internal/src/components/EventDetail/ResumoSection.tsx` — o chip em
  `calcularPendencias`.
- `frontend/apps/internal/src/pages/EventDetailPage.tsx` — monta o painel na aba Resumo.
- `frontend/apps/internal/src/lib/formulariosAdmin.ts` — `ParaEvento.aniversariantes?`.
- Fora do escopo pela premissa 18 (só se o dono quiser o bloco no Novo evento):
  `frontend/apps/internal/src/pages/EventCreatePage.tsx`,
  `components/EventFormBlocks/AniversariantesBlock.tsx` (novo) e `lib/eventCreate.ts` (payload).
- `frontend/apps/internal/src/pages/Fila3DPage.tsx:81` — só o comentário que mente.

**Portal**

- `frontend/apps/portal/src/lib/portalAgenda.ts` — `PortalRole.aniversariantes?` e o tipo do item.
- `frontend/apps/portal/src/components/Aniversariantes.tsx` — novo.
- `frontend/apps/portal/src/pages/PortalAgendaPage.tsx` — a linha no `RoleCard`.

**Docs e comentários**

- `docs/01_SISTEMA_E_BANCO.md` (schema, contratos, `:1072`), `docs/02_MAPA_DE_PAGINAS_E_UX.md`
  (telas, `:401`, `:1956`), `docs/03_HISTORICO_MUTACOES.md` (entrada + índice),
  `docs/04_GUIA_DE_DOMINIOS.md` (fluxo novo), `docs/05_DIVIDA_TECNICA.md` (dívidas: observação
  sem gate de papel; contratos colados em observação; Fila 3D lendo o formulário cru; e a FK nova
  `aniversariantes_conferido_por_id`, que entra na família de `confirmed_by_id`, `cancelled_by_id`
  e `deletion_requested_by_id`: `delete_user` (`app/admin/user_ops.py:417-442`) só bloqueia por
  `seller_id` e não zera nenhuma delas, e as FKs de `calendar_events` para `users` são `NO ACTION`
  no banco — excluir um usuário que confirmou, cancelou ou conferiu evento estoura a chave
  estrangeira. Já é assim hoje com as três; não se conserta aqui, registra-se).
- `specs/298-formulario-vira-evento/contracts/pre-evento.md` (`:23`, `:64`) — a observação
  "Aniversariante" vira a chave `aniversariantes`.
- `app/impressoes3d/impressoes3d_ops.py:569` e `app/api/impressoes3d_read.py:59-60` — só a frase
  "quantidade de aniversariantes" das docstrings.

**Scripts / specs**

- `specs/NNN-aniversariantes/verify_NNN.py` — novo.
- O verify do 1d — os cenários que afirmam a observação "Aniversariante" (`"<nome>, 5 anos"`)
  passam a afirmar a chave `aniversariantes` (seção 9). O
  `specs/298-formulario-vira-evento/verify_298.py` **não precisa de re-apontamento**: o `cen_11`
  (`:595-618`) só afirma o rótulo "Tema" (`:606-607`); "Aniversariante" aparece nele só na
  fixture (`:239`). Ele continua verde sem edição — e ganha, se quiser, a afirmação nova.

Nada em `frontend/server.js` (rota nova é `/api`), em `app/api/__init__.py` (nenhum módulo novo
em `app/api/`), em `app/email_service.py` nem em `app/calendar/sync.py`.

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), escrito **antes** do núcleo. Segue a montagem do
`verify_302.py`: eventos descartáveis de plataforma criados direto no banco, dois talentos de
teste (T e U) com login no portal, limpeza no último cenário. Formulário de teste criado no banco
com as duas grafias de chave. Nenhum `POST /api/events` (ele cria o evento no Google Agenda de
verdade) e nenhum sync.

**Leitura**

1. Evento futuro com formulário ligado que tem nome e idade, nada gravado → `estado =
   "a_conferir"`, `itens = []`, `sugestao` com 1 item e o `form_response_id`.
2. Evento sem formulário → `nao_informado`, `sugestao = []`.
3. Evento ENSAIO → o payload não tem a chave `aniversariantes`.
4. Evento com dois formulários de nomes diferentes → `sugestao` com 2 itens; com o mesmo nome em
   caixa e acento diferentes → 1 item.
5. Formulário com a chave WhatsForm `idade_a_completar_do_aniversariante` → a idade aparece na
   sugestão (falha se o 1d não estiver na base — é o teste da dependência).
6. `para-evento`: `aniversariantes` presente e `observacoes` **sem** "Aniversariante", com "Tema"
   e os outros rótulos intactos.
7. `aceites` conta só `accepted` (evento com um aceito, um pendente e um sem convite → 1).

**Escrita (conferida por conexão separada — hotfix 257)**

8. COMERCIAL faz `PUT` com 2 itens e `conferido: true` → as três colunas gravadas, `conferido_por`
   = o usuário, um `EventLog` novo **sem** o nome no texto.
9. `PUT` com `itens: []` e `conferido: true` → `sem_aniversariante`.
10. `PUT` com `conferido: false` depois de conferido → `conferido_at` nulo, itens mantidos.
11. Validação: nome vazio, 7 itens, idade com 41 caracteres → 400 com o campo, nada gravado.
12. SUPERADMIN impersonando COMERCIAL lê `pode_conferir: true`; impersonando CASTING, `false`.

**Portal**

13. T com escalação `accepted` em evento conferido → `upcoming[i].aniversariantes` com os itens.
14. Depois do cenário 10 (tirou do portal) → `null` de novo.
15. `cen_13b` do 302 repetido aqui: o número de consultas de `GET /api/portal/agenda` não cresce
    com o campo novo.

**Devem falhar (RBAC e D11)**

16. CASTING, FIGURINO e FINANCEIRO fazem o `PUT` → 403, e a conexão separada confirma que nada
    mudou.
17. `PUT` sem sessão → 401; evento inexistente → 404.
18. T com convite `pending` no evento conferido → `aniversariantes` nulo em `pending_invites` **e**
    em `upcoming` (o mesmo evento aparece nas duas listas desde a 230).
19. T com convite nunca enviado (`invite_status IS NULL`) → nulo (Q1 = A; se o dono escolher B
    ou C, o cenário vira três: vaga de presença sem convite vê, convite pendente não vê, vaga
    automática do técnico de som sem convite não vê).
20. T aceito em evento com sugestão no formulário e **não conferido** → nulo.
21. T aceito em evento conferido que já passou → `history` e `/api/portal/historico` com nulo
    (Q3, se o dono mantiver).
22. U, que não está no evento, pede a agenda → o nome do aniversariante de teste não aparece em
    lugar nenhum do corpo cru da resposta (busca por uma âncora única, ex. `ZZ-ANIV-4A`).
23. O corpo de `pending_invites` de T, cru, não contém a âncora — prova por mutação: comentar o
    portão de aceite em `para_o_portal` tem de fazer 18 e 23 falharem.
23b. (acrescentado na conferência de código; firmado na revisão de negócio) Usuário só
    REVENDEDOR_EDUCAMANTO e usuário sem papel: o `PUT` → 403, e o `GET /api/events/<id>` deles
    não tem a chave `aniversariantes` nem a âncora no corpo cru (D11: não são equipe interna). Um
    usuário MARKETING recebe a chave. (O cenário 12 só afirma a flag: o `PUT` do Superadmin
    "vendo como Casting" passa, porque `_can_confirm` lê os papéis reais — seção 4.1.)

**Regressão**

24. `verify_302.py` e os cenários de leitura do `verify_303.py` continuam verdes (`before_event`,
    `em_confirmacao`, `role_type`).
25. `verify_298.py` verde sem edição (ele não afirma a observação "Aniversariante") e o verify do
    1d verde depois de re-apontado (cenário 6).
26. `git diff main -- app/email_service.py` vazio ("o convite não muda").
27. Detalhe de um evento antigo (colunas nulas) e de um evento cancelado: a tela abre, o chip não
    acende.

**Acrescentados na crítica de completude (02/10)**

28. Corpo malformado no `PUT` (não é objeto, `itens` não é lista, item não é objeto, `conferido`
    ausente ou não booleano) → 400, nada gravado. `PUT` em evento ENSAIO e em evento VIRTUAL →
    400; o detalhe do VIRTUAL não tem a chave (premissa 25).
29. Os papéis que o cenário 16 não cobre: ENSAIO, ARTISTA_3D e MARKETING fazem o `PUT` → 403 e
    **leem** o bloco no `GET`. Sessão do **portal** (talento logado, sem sessão do ERP) no `PUT`
    e no `GET /api/events/<id>` → 401; sessão do ERP sem sessão de talento em
    `GET /api/portal/agenda` → 401. São sessões diferentes (`current_user` × `talent_id`,
    `app/api_utils.py:45-56` × `app/api/portal_auth.py:27-44`).
30. Evento **cancelado** com conferência e escalação aceita: ~~o `PUT` grava (premissa 23)~~
    _(13/10, 1c-Q7 = A)_ conferido **antes** de cancelar; depois, o `PUT` é **recusado** com o
    motivo da trava da 1c e a conexão separada confirma que nada mudou (a conferência de antes do
    cancelamento fica) — premissa 23; a
    agenda de T não traz o evento, e a âncora não aparece no corpo cru. Evento **passado**: o
    `PUT` grava; portal conforme a Q3. _(Segunda rodada de 06/10.)_ No cancelado, a âncora também
    não aparece no corpo cru de `/api/portal/historico`, e `para_o_portal` chamado direto numa
    escalação aceita do cancelado devolve `None` (prova da condição nova, por mutação: tirar a
    condição faz esta afirmação falhar); o detalhe do cancelado traz o bloco, sem chip. ~~Se a Q7
    da 1c for A ou C, o "o `PUT` grava" do cancelado vira o contrário: recusado com o motivo, e a
    conexão separada confirma que nada mudou (a conferência de antes do cancelamento fica).~~ O
    detalhe do cancelado traz `pode_conferir: false` (só leitura). Com a 1c ainda fora da base, este pedaço espera a trava
    dela.
31. Evento marcado **"sumiu do Google"** (`google_missing_since` preenchido direto no banco,
    conferido, T aceito) → `upcoming` traz `aniversariantes` e `em_confirmacao: true`.
32. Formulário **desligado** do evento depois de conferido → `itens` e o portal de T iguais;
    `sugestao = []`; estado continua `conferido`. Religado com outro nome → o portal continua com
    o conferido (premissa 7).
33. Duas gravações seguidas por usuários diferentes → vale a última, `conferido_por` é o
    segundo, dois `EventLog` (premissa 24).
34. `escalados`: evento SHOW só com a vaga automática do técnico de som preenchida → 0; com um
    personagem escalado → 1; vaga dispensada não conta. A vaga de teste é montada como no
    `verify_303.py`, sem inventar `character_name`.
35. Agrupar um evento conferido como satélite → as três colunas intactas (o agrupamento só zera
    os campos comerciais).

**Limpeza do verify** (crítica de completude): a FK nova é `NO ACTION`, como as outras de
`calendar_events` para `users`. O último cenário apaga, nesta ordem: os `EventLog` dos eventos de
teste (FK sem cascade para o evento — o `PUT` passa a criar um por gravação), os eventos de teste
(ou zera `aniversariantes_conferido_por_id`) e só então os usuários de teste; fora dessa ordem a
limpeza estoura e deixa lixo no `manto_local`.

**Portões além do verify**

- `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados; `ruff format` só nos
  novos.
- Migration: `flask db upgrade` no `manto_local` e `downgrade`/`upgrade` num banco descartável;
  nada de `flask db migrate`.
- Tela aberta (skill `manto-conferir-tela`): painel e chip no detalhe do evento nos quatro
  estados, como COMERCIAL e como CASTING; Novo evento a partir de um formulário (as observações
  rotuladas continuam, sem a "Aniversariante"); **portal em viewport mobile** (375 px) com
  escalação aceita, pendente e sem convite.
- E-mail real travado: nenhum cenário dispara convite; o `PUT` não manda e-mail (a não ser que a
  Q5 seja B ou C, e aí o verify roda com as travas de `app/config.py` e confere o corpo sem o
  nome).
- Deploy cruzado: abrir o portal novo contra o servidor antigo (campo ausente) e o portal antigo
  contra o servidor novo — nenhum dos dois quebra.
- (crítica de completude, 02/10) Mobile pelo Princípio X: o card do portal também em **320 px e
  430 px**, com dois aniversariantes de nome longo (59 caracteres) — sem rolagem horizontal, sem
  texto cortado.
- (crítica de completude, 02/10) Deploy cruzado, os dois pares que faltavam: a tela interna nova
  contra o servidor antigo (sem a chave `aniversariantes` o painel e o chip não aparecem, e o
  `PUT` nunca é chamado) e a tela interna antiga contra o servidor novo (o Novo evento por
  formulário deixa de receber a observação "Aniversariante" e ignora a chave nova — nada quebra,
  só não há observação). O bundle antigo aberto no navegador da comercial não mostra o painel
  até recarregar.
- (crítica de completude, 02/10) Constituição XIV: nenhuma escrita externa nova (nem Google, nem
  e-mail, nem WhatsApp) e **nenhuma variável de ambiente nova**. Se a Q5 for B ou C, o e-mail sai
  por `notify_accepted_roles` → `send_event_changed_email`, já coberto pela trava de e-mail de
  `app/config.py`; nenhuma trava nova a criar.

## 7. Dúvidas de implementação (para o dono responder)

Cinco dúvidas, todas de regra, da mais importante para a menos (reordenadas e renumeradas na
revisão de negócio de 02/10 — a correspondência com os números antigos está na seção 11). Nenhuma
reabre a D11 nem a D12: elas decidem as bordas que as duas decisões não cobrem.

### Q1 — Quem está escalado mas nunca recebeu convite — a começar pelo técnico de som que vai ao evento, que não tem como aceitar — vê o aniversariante?

**Por que importa:** a D11 diz "elenco que **aceitou**", e 27 das 108 escalações em eventos
futuros nunca tiveram convite. 15 são o técnico de som que vai ao evento (a vaga "Presença", que a
equipe de ensaio preenche e que **não tem botão de convite**: ele nunca aceita nada). 10 são a
vaga automática do técnico de som, a do PIX (pela sua resposta de 30/09 ela não conta como
escalado). 2 são coordenadores que o casting ainda pode convidar. O plano do checklist do
coordenador (4b) propõe o contrário para a lista de afazeres: o coordenador vê desde que é
escalado, mesmo sem convite.

**Recomendado:** Opção A — é a letra da D11 ("nome de criança só depois do aceite"). Quem conduz
a festa (personagens e coordenador) tem convite para aceitar; o técnico de som, se precisar do
nome, pergunta ao coordenador.

| Opção | Descrição |
|---|---|
| A | Só quem aceitou o convite vê. O técnico de som de presença nunca vê (a vaga dele não tem convite); o coordenador sem convite passa a ver quando for convidado e aceitar. |
| B | Quem aceitou e também o técnico de som de presença, a partir do momento em que a equipe de ensaio o escala. O coordenador sem convite só vê depois de aceitar. |
| C | Quem aceitou e também todo escalado que nunca recebeu convite (técnico de presença e coordenador). |

Em qualquer opção, quem está com o convite pendente ou recusou não vê, e a vaga automática do
técnico de som só vê se tiver convite aceito (hoje, 2).

**Resposta do dono:** _(em branco)_

### Q2 — Em quais eventos a falta de conferência do aniversariante aparece como pendência na faixa do evento?

**Por que importa:** decide quantos eventos amanhecem com a pendência acesa para a comercial no
dia do deploy (de 18 a 82, pelos números do espelho) e se o sistema também cobra o nome onde a
cliente não informou. Para comparar: a pendência de Logística, que serviu de modelo, foi pensada
para acender em 11 eventos — "pouco o bastante para ser lido".

**Recomendado:** Opção C — conferir é barato quando o formulário chega e inútil depois da festa,
então todo nome que chegou pede conferência; e, em festa com gente já escalada e nada informado,
a pendência lembra a comercial de perguntar à cliente. A comercial apaga a pendência com "Este
evento não tem aniversariante".

| Opção | Descrição |
|---|---|
| A | Só quando há nome a conferir **e** alguém já escalado — a regra da pendência de Logística, sem contar a vaga automática do técnico de som. Hoje: 18 eventos. |
| B | Sempre que há nome a conferir, com ou sem elenco. Hoje: 57 eventos. |
| C | B + todo SHOW, R&I e Visita Mágica futuro com alguém escalado e nenhum aniversariante informado. Hoje: 57 + 14 = 71 eventos. |
| D | Todo SHOW, R&I e Visita Mágica futuro sem conferência, com ou sem nome, com ou sem elenco. Hoje: 82 eventos. |

Em qualquer opção, Corporativo e EducaManto nunca são cobrados quando ninguém informou o nome, e
só a Comercial e o Superadmin veem a pendência.

**Resposta do dono:** _(em branco)_

### Q3 — Até quando o elenco continua vendo o nome do aniversariante no portal: só até o evento começar, até o fim do dia do evento, ou para sempre no Histórico?

**Por que importa:** decide por quanto tempo o nome de uma criança fica no celular de quem
trabalhou na festa. Hoje o card sai de "Próximos eventos" na hora em que o evento **começa** e
vai para o Histórico do portal, que guarda todos os eventos passados, sem prazo. _(Segunda rodada
de 06/10.)_ Evento cancelado fica fora em qualquer opção: ele já some do portal inteiro,
inclusive do Histórico, como você pediu na 1c-Q4.

**Recomendado:** Opção A — o nome serve para se preparar para o show, e é o que o bloco "Antes do
evento" (ensaio, maquiagem, saída) já faz. Se o elenco sentir falta do nome durante a festa, a B
é um acréscimo pequeno.

| Opção | Descrição |
|---|---|
| A | Só até o evento começar: o nome aparece em "Próximos eventos" e nunca no Histórico. Quem abrir o portal no meio da festa já não acha o nome. |
| B | Até o fim do dia do evento: quando o card vai para o Histórico, o nome vai junto e fica lá até a meia-noite; depois some. |
| C | Fica no Histórico do portal, sem prazo. |

**Resposta do dono:** _(em branco)_

### Q4 — O elenco lê o nome e a idade do jeito que a comercial conferiu, ou o sistema corta para só o primeiro nome?

**Por que importa:** é nome de criança no celular de quem foi contratado para um dia. Dos 195
formulários que trouxeram o nome desde junho, 91 têm uma palavra só, 41 têm duas, 38 têm três ou
mais (nome completo) e 25 trazem mais de um aniversariante no mesmo campo. A resposta decide se
existe um corte automático (e o que ele faz com "Ana Clara" e "João Pedro").

**Recomendado:** Opção A — a conferência já é o filtro humano que a D12 pediu; a tela orienta
"escreva só o primeiro nome", e um corte automático erraria todo nome composto.

| Opção | Descrição |
|---|---|
| A | O portal mostra exatamente o que a comercial conferiu: nome e idade. O campo de conferência traz a orientação "só o primeiro nome". |
| B | O sistema mostra só a primeira palavra do nome, mais a idade, mesmo que a comercial tenha escrito o nome inteiro. |
| C | O portal mostra só o nome (como conferido), sem a idade. |

**Resposta do dono:** _(em branco)_

### Q5 — O elenco que já aceitou é avisado quando o aniversariante é liberado ou corrigido?

**Por que importa:** o aviso de alteração do portal vem com um e-mail para cada pessoa que
aceitou; em qualquer opção o e-mail **não** leva o nome da criança — só diz que há novidade no
portal. No dia em que a comercial conferir os eventos que já têm elenco, a opção C avisaria 38
escalações de 8 eventos.

**Recomendado:** Opção A — o nome aparece no card quando a pessoa abre o portal; correção de
grafia não justifica e-mail para o elenco inteiro. Se o nome trocado virar problema na prática, a
B é pequena de acrescentar depois.

| Opção | Descrição |
|---|---|
| A | Não avisa. O card do portal simplesmente passa a mostrar o nome (ou o nome corrigido). |
| B | Avisa só quando o aniversariante **muda depois de já liberado**: "Este evento teve uma alteração: aniversariante atualizado" no card, com o botão Ciente, e o e-mail de alteração sem o nome. |
| C | Como a B, e avisa também na **primeira** liberação, quando já há gente com o convite aceito: "O nome do aniversariante já está no portal". |

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

1. **Migration sim: três colunas anuláveis em `calendar_events`.** O PLANO deixou "a decidir"; a
   D12 pede um estado ("conferido por quem, quando") que a observação rotulada não tem onde
   guardar. Coluna e não tabela, para não entrar no caminho de exclusão do sync.
2. **O script do PLANO deixa de gravar.** "Sugestão de aniversariantes nos eventos já agendados"
   vira leitura ao vivo do formulário ligado: nada a rodar com `--execute` no Shell do Render. Fica
   o comando `flask aniversariantes-pendentes`, só de leitura, para a comercial ter a lista do
   primeiro dia. Se o dono preferir a sugestão **gravada** no evento (por exemplo, para ela
   sobreviver a um formulário desligado), o script com `--execute` volta e `apply_event_link`
   ganha a escrita — é mais código e mais risco, por isso não foi o desenho.
3. **A sugestão não se conserta sozinha.** Um campo com dois nomes ("Ana e Caio", 25 de 195)
   chega como uma linha só; a comercial separa. A idade vai como texto, do jeito que a cliente
   escreveu.
4. **A equipe interna vê antes da conferência.** A D12 exige a conferência "antes de ir ao
   portal"; dentro do ERP, todo papel da equipe interna (premissa 19) que abre o evento vê o que
   está gravado e a sugestão do formulário, marcada "a conferir". O Artista 3D já lê o formulário
   cru hoje.
5. **Quem confere é COMERCIAL ou SUPERADMIN** — o mesmo par do "Confirmar evento". Casting,
   Figurino, Ensaio, Financeiro, Artista 3D e Marketing leem e recebem 403 na escrita. O
   Revendedor EducaManto também abre o evento (seção 4.2), não lê (premissa 19) e recebe 403 na
   escrita.
6. **Editar é conferir.** Só quem confere edita, e o botão principal salva e libera de uma vez;
   "Salvar sem liberar" e o `conferido: false` existem para tirar do portal um nome liberado por
   engano. Não há fluxo "alguém digita, outro confere".
7. **Formulário novo não derruba a conferência.** Se a cliente reenviar o formulário com outro
   nome depois de conferido, o painel mostra "O formulário diz: …" e a comercial decide; o portal
   continua com o que foi conferido.
8. **A conferência é independente do "Confirmar evento".** A comercial confirma o evento perto da
   data (40 de 54 em agosto, mas 4 de 55 em outubro até agora), e o elenco aceita semanas antes;
   amarrar as duas coisas atrasaria o nome. A mensagem de confirmação para a cliente não muda.
9. **"Este evento não tem aniversariante" é um estado**, para a pendência poder ser apagada em
   ação de shopping, evento de empresa com tipo R&I, formatura.
10. **Evento marcado "sumiu do Google" (303) continua mostrando o aniversariante** a quem aceitou;
    o aviso "Evento em confirmação" já está no card. Evento cancelado some do portal inteiro, como
    hoje. _(13/10, 2a-Q4 = C)_ O evento com **pedido de cancelamento** esperando o Superadmin
    também mostra "Evento em confirmação" ao elenco escalado (plano 2a); o aniversariante continua
    no card, pela mesma razão do sumiço — o evento ainda não foi cancelado. Cancelado o evento,
    some com ele; recusado o pedido, nada muda.
11. **Evento de grupo (055) confere cada dia por si.** Há 2 satélites futuros no espelho; herdar
    do principal fica para os "dias adicionais" da 3b, se o dono quiser. (crítica de
    completude, 02/10) Medido: dos 22 satélites do espelho (13 CORP, 7 R&I, 2 EDUCAMANTO),
    **nenhum tem formulário próprio**; em 4 dos 7 R&I o formulário está no principal. Ou seja, em
    dia adicional de festa a sugestão nasce vazia e o painel diz "não informado" mesmo com o
    principal conferido — hoje sem efeito (nenhum satélite futuro de festa), mas é o caso que a
    3b vai criar. Saída técnica, sem regra nova: a `sugestao` do satélite lê também os
    formulários do principal (`group_leader_id`); continua sendo sugestão, e cada dia continua
    pedindo a conferência. Fica para o plan decidir junto com a 3b. _(Segunda rodada de 06/10.)_
    Pela 1b-Q5 = B, cancelar só o 1º dia passa a venda ao dia seguinte, que vira o principal; o
    que cada dia conferiu fica nele. O "passar a venda" da 1b já leva o formulário de pré-contrato
    ao novo 1º dia e deixa com cada dia o que é do dia (plano 1b, seção 4, "Cancelar só este dia",
    e a linha da 4a na seção 9 de lá): a sugestão segue a venda, o novo 1º dia pede a conferência
    dele se ainda não tinha, e o que o antigo 1º dia conferiu fica no cancelado, sem chegar a
    ninguém (seção 9).
12. **Nome de criança fora de log e de e-mail.** O `EventLog` registra que houve conferência, sem
    o nome; nenhum e-mail carrega o nome, em nenhuma resposta da Q5. _(13/10, quarta rodada —
    1c-Q10.)_ Nem a mensagem pronta do WhatsApp que a 1c monta para o Casting avisar o cancelamento
    (título, data, personagem; plano 1c, Frontend item 13, que cita esta premissa).
13. **A observação "Aniversariante" da 298 deixa de ser gerada**, e nenhuma observação antiga é
    convertida (não existe nenhuma).
14. **Limites**: até 6 aniversariantes por evento, nome com até 80 caracteres (o maior desde 01/06
    tem 59; no espelho inteiro, 79), idade com até 40 (a maior desde 01/06 tem 32; nenhuma das que
    passam de 30 está em evento futuro).
15. **A Fila de Impressão 3D não muda de fonte**; só se corrige a frase "quantidade de
    aniversariantes" nas duas docstrings, no comentário da tela e nos docs.
16. **O `docs/04` não tem o texto que o PLANO diz que mente** — conferido por busca; a correção
    fica em `docs/01:1072`, `docs/02:1956` e nos três comentários de código.
17. **Rótulo de tela**: "Aniversariante" no singular quando há um, "Aniversariantes" quando há
    mais; o painel interno se chama "Aniversariantes".
18. **A comercial confere num lugar só: o painel "Aniversariantes" do evento.** O Novo evento não
    ganha bloco de aniversariante, mesmo quando nasce de um formulário (era a antiga Q5; virou
    premissa na revisão de negócio de 02/10). O espelho responde: desde 14/09, 16 de 17
    formulários foram ligados sozinhos a um evento criado sem eles, e o único ligado à mão não
    passou pelo pré-preenchimento (3.1) — o bloco serviria a zero casos e poria este item na fila
    do Novo evento, que o BV (3a) e o desconto/dias (3b) vão mexer. O evento criado pelo
    formulário já nasce com a sugestão no painel e a pendência acesa. Criar o evento **não** conta
    como conferência (a D12 pede a conferência da comercial). Se o dono quiser o bloco também no
    Novo evento, é acréscimo sem migration: umas 5 tarefas, três arquivos de tela e dois de
    servidor.
19. **"Equipe interna" (D11) é a definição que o sistema já usa**: qualquer papel menos o
    Revendedor EducaManto sozinho (`producao_ops.pode_abrir`, `app/figurino/producao_ops.py:172`).
    Quem só tem o perfil Revendedor EducaManto (2 usuários no espelho) e o usuário sem papel (1)
    abrem o evento como hoje, sem o painel e sem o nome (era a antiga Q7). Se o dono considerar o
    revendedor parte da equipe para isto, é tirar uma condição. (crítica de completude, 02/10)
    "Sem o nome" vale para o painel, não para a tela: a descrição do evento, que esses usuários
    já recebem, cita o aniversariante em 63 dos 96 eventos futuros (seções 2 e 3.8). A chave
    ausente cumpre a D11 no dado novo; não é sigilo, e esconder a descrição de quem não é equipe
    interna seria regra nova, fora deste item (dívida no `docs/05`).
20. **Festa, para a pendência, é SHOW, R&I e Visita Mágica.** São os três tipos em que o
    formulário traz aniversariante (R&I 123 de 130, SHOW 44 de 46, Visita Mágica 3 de 3; CORP 0 de
    1). Corporativo e EducaManto têm o painel (a comercial pode digitar um nome), mas nunca são
    cobrados quando ninguém informou. Quais eventos acendem é a Q2.
21. **"Alguém escalado" não conta a vaga automática do técnico de som** (resposta do dono de
    30/09) na regra da pendência (Q2). O aviso do painel conta aceites, e nessa conta a vaga só
    entra quando tem convite aceito (Q1). A pendência e o aviso só aparecem para quem pode
    conferir (Comercial e Superadmin); o resto da equipe interna lê o painel.
22. **"Elenco que aceitou" (D11) é toda escalação com convite aceito**, personagem ou cargo de
    apoio (Coordenador, Técnico de Som, Maquiador, Foto/Vídeo, Transporte) — o portal é o mesmo
    para todos e a D11 põe o corte no aceite, não no cargo. Hoje os aceites em eventos futuros são
    46 personagens, 9 coordenadores e 2 da vaga do técnico de som (3.5); nenhum maquiador, fotógrafo
    ou motorista. Quem nunca recebe convite é a Q1.

Premissas acrescentadas na crítica de completude (02/10) — todas técnicas, nenhuma muda regra:

23. **Evento ~~cancelado (salvo a Q7 da 1c),~~ passado ou "sumiu do Google" continua editável no
    painel; o cancelado não** _(13/10: 1c-Q7 = A — ver o fim desta premissa)_. Nenhuma escrita da tela do evento tem trava de estado hoje, e o `PUT` segue o
    "Confirmar evento". O efeito fora do ERP é nenhum no cancelado (some do portal inteiro,
    `portal_ops.py:355`) e no passado (Q3); no "sumiu do Google" o elenco aceito continua vendo
    (premissa 10). A pendência e o aviso do painel não aparecem em evento cancelado nem passado; o
    comando `aniversariantes-pendentes` lista só futuro não cancelado. Cancelar não apaga a
    conferência.
    _(Segunda rodada de 06/10.)_ Com as respostas à 1c: o cancelado sai do calendário e das
    outras telas, e vê-lo passa a ser função da página de Cancelamentos (1c-Q4; ~~o botão "Mostrar
    cancelados" é a Q6 da 1c, aberta~~ _(13/10)_ sem botão "Mostrar cancelados" em tela nenhuma,
    1c-Q6 = A) — a tela do evento continua abrindo a partir dali;
    formulário novo não se liga a ele (1c-Q2), então a sugestão não ganha fonte nova depois do
    cancelamento (desligar formulário continua livre, e no corte só do 1º dia o formulário vai com
    a venda para o novo 1º dia — premissa 11); e ele recusa convidar (1c-Q5), então não nasce
    aceite novo. ~~Conferir continua aceito enquanto a Q7 da 1c (aberta) não for respondida: não
    está entre as ações que a 1c-Q5 recusa e não chega a ninguém. Se a Q7 da 1c for A ou C (a
    tela do cancelado só para consulta), o `PUT` no cancelado é recusado com o motivo e o painel
    dele fica só de leitura (4.2, cenário 30).~~ _(13/10, 1c-Q7 = A com os dados de venda
    editáveis)_ **Conferir no cancelado é recusado, com o motivo, e o painel dele fica só de
    leitura** (4.2, 4.3, cenário 30): a tela do cancelado só consulta, menos os dados de venda, e
    o aniversariante não é dado de venda. A conferência feita antes do cancelamento continua
    gravada e aparece na leitura.
24. **Duas pessoas ao mesmo tempo: vale a última gravação**, sem versão nem 409 — como o
    "Confirmar evento" e as observações. Seis usuários podem conferir no espelho (3 Comercial, 3
    Superadmin). O risco é uma tela aberta há tempo gravar "não tem aniversariante" por cima de
    uma conferência feita por outra pessoa; cada gravação deixa um `EventLog`, e a resposta do
    `PUT` devolve o detalhe inteiro, que a tela mostra ("Conferido por … em …").
25. **Evento VIRTUAL fica fora, como o ENSAIO**: sem a chave no detalhe, `PUT` recusado. O nome
    da criança da Loja Virtual já mora no pedido (`VirtualOrder.child_name`,
    `agenda_read.py:887-888`) e tem tela própria; um segundo campo de nome no mesmo evento seria
    cópia. Não há evento VIRTUAL no espelho. Levar o nome do pedido virtual ao card do portal é
    outro item.
26. **"Tirar do portal" e o corte no início do evento valem na próxima carga da agenda.** O
    portal não guarda nada no aparelho (sem `localStorage`, sem service worker), mas a consulta
    fica 30 s em memória e não é refeita ao voltar para a aba
    (`frontend/packages/api-client/src/queryClient.ts:39-40`): quem está com a Agenda aberta
    continua lendo o nome até recarregar ou trocar de tela. Aceitar o convite recarrega a agenda
    na hora (`portalAgenda.ts`, `invalidateQueries` no `onSuccess`), então o nome aparece logo
    depois do aceite.
27. **Pagamento programado, recorrente, comissão e planilha: não se aplicam.** O item não lê nem
    grava dinheiro; nenhuma consulta financeira passa pelas três colunas.
28. **O sync do Google não toca as três colunas.** Na atualização ele regrava título, descrição,
    local, início, fim e — só quando o título muda — o tipo (`app/calendar/routes.py:2273-2285`).
    Evento vazio que some do Google é apagado com a conferência junto (seção 9, 303); se o Google
    o devolver com id novo, o formulário religa sozinho (`_clear_event_side_tables`,
    `app/calendar/routes.py:294-306`, o desvincula sem apagar) e a sugestão volta "a conferir".

## 9. Dependências e encavalamento

- **1d (298b) — sobe antes.** A idade das respostas WhatsForm só chega com a chave que o 1d põe em
  `SINONIMOS["idade"]`; sem ele, 11 dos 57 eventos futuros com nome ficam sem idade na sugestão
  (3.2). Os dois itens mexem no mesmo arquivo (`app/formularios/pre_evento_ops.py`) e este item
  **desfaz parte do que o 1d verifica**: os cenários do verify do 1d que afirmam a observação
  `"<nome>, 5 anos"` têm de ser re-apontados para a chave `aniversariantes`, assim como a linha
  `:64` do contrato da 298. _(Segunda rodada de 06/10.)_ A 1d-Q1 e a 1d-Q2 foram respondidas
  **A**: pergunta criada no editor fica só nas respostas do formulário e não vai ao evento sozinha.
  O cuidado que existia aqui para a B (nome e idade contando como chaves conhecidas, senão o nome
  que este item tira das observações voltaria por ela) deixou de existir. A idade chega pela chave
  que o 1d põe em `SINONIMOS["idade"]`, como já estava. Este item não cria pergunta nova no
  formulário (a comercial separa "Ana e Caio" na conferência, premissa 3); se um dia o formulário
  ganhar campos por aniversariante, eles só chegam à sugestão se entrarem em `SINONIMOS` — é o
  "pede-se caso a caso" da regra do 1d.
- **4b (checklist do coordenador)** — mesma superfície do portal (`portal_ops.py`,
  `PortalAgendaPage.tsx`, `portalAgenda.ts`) e também tem migration: a segunda a entrar re-aponta
  o `down_revision`. O coordenador é quem mais usa o nome; ele o lê pela mesma regra da D11
  (aceitou), sem atalho por `is_event_coordinator` em nenhuma opção da Q1 — a opção C alarga por
  "convite nunca enviado", não por "é coordenador". O 4b propõe, como premissa dele, que o
  coordenador veja a lista de afazeres desde que é escalado, com convite pendente inclusive: no
  mesmo card, a lista apareceria antes do nome. É coerente com a D11 (o nome é só depois do
  aceite), mas o dono responde a Q1 sabendo disso. Podem subir juntos, na onda 4.
- **4c (ficha de acessórios)** — a premissa da D10 fala em "Observação rotulada, no padrão do
  aniversariante". Este plano mostra que esse padrão tem **zero linhas**, não tem autor, não tem
  edição e qualquer papel cria e apaga (seções 2 e 3.1), e que ele só nasce no Novo evento por
  formulário. A 4c precisa decidir sabendo disso; o PLANO a marca "provável não" para migration,
  e se isso mudar ela entra na mesma fila do `down_revision`.
- **3a (BV chega ao evento, 099b) e 3b (desconto e dias)** — não colidem: pela premissa 18 este
  item não mexe em `EventCreatePage.tsx` nem em `_build_create_event_data`; a única mudança no
  Novo evento é do servidor (a observação some do `para-evento`). Só colidiriam se o dono quisesse
  o bloco de aniversariante no Novo evento. A 3b cria "dias
  adicionais iguais ao primeiro" (D5): se o dono quiser que o aniversariante conferido acompanhe
  os dias, é lá que se copia.
- **6a (canal do cliente)** — a D8 leva ao evento a resposta de uma pergunta nova do formulário;
  se ela for lida pelo `pre_evento_ops.SINONIMOS`, é o mesmo arquivo, com conflito de merge
  trivial e sem regra em comum. Migration "provável sim" no PLANO: mesma fila do
  `down_revision`. _(Segunda rodada de 06/10, conferência.)_ Com a 1d-Q2 = A, essa é a única
  pergunta nova que vai ao evento, e só como **canal**, pelo caminho próprio do 6a
  (`extrair_para_evento` e o vínculo tardio dele) — mesmo arquivo `pre_evento_ops.py`, sem regra
  em comum. O pedido do dono na 1d-Q2 (filtrar "por onde as pessoas vieram" nas respostas,
  inclusive as que não viram evento) o 6a atende com uma coluna em `form_responses`; o plano do
  6a fechou migration **sim** (5 colunas, 3 delas em `calendar_events`, como as 3 deste item):
  mesma fila do `down_revision`, sem conflito de conteúdo.
- **1b (dinheiro do cancelamento)** — migration de 2 tabelas na mesma corrente do Alembic; sobe
  antes (onda 1), então este item nasce em cima dela. Sem arquivo de regra em comum além de
  `agenda_read.py` (blocos diferentes). _(Segunda rodada de 06/10.)_ Em todo cancelamento o
  elenco escalado recebe o e-mail "Sua participação neste evento foi cancelada" (1b-Q11 = B): ele
  leva título, personagem e data, nunca o aniversariante (premissa 12 de pé). _(13/10, quarta
  rodada — 1c-Q10.)_ E o Casting recebe da 1b o sino de tirar os escalados e avisá-los pelo
  WhatsApp (kind `evento.cancelado_escala`, nome provisório da 1b — _costura de 13/10, quarta
  rodada_; pendência da 1c); a mensagem pronta também não leva o aniversariante (premissa 12); o
  e-mail ao lado do WhatsApp ~~é a 1c-Q12, aberta~~ continua, e a remoção pelo Casting no
  cancelado não manda o segundo (1c-Q12 = A, _quinta rodada_) — este item não depende dela. Cancelar só o 1º
  dia passa a venda ao dia seguinte (1b-Q5 = B): o "passar a venda" da 1b não leva as três
  colunas (cada dia confere por si, premissa 11) e já leva o formulário de pré-contrato ao novo
  1º dia (plano 1b, seção 4, e a linha da 4a na seção 9 de lá), então a sugestão segue a venda —
  o recado que este plano mandava à 1b já está respondido lá.
- **1c (sinalizar cancelados) e 2a (solicitar cancelamento)** — mexem no detalhe do evento
  (`EventHeader`, faixa, selo). A faixa de pendências ganha um chip aqui; se a 1c mexer em
  `calcularPendencias`, é o mesmo arquivo (`ResumoSection.tsx`), em trechos diferentes.
  _(Segunda rodada de 06/10.)_ A regra geral das respostas à 1c vale aqui e já estava no desenho:
  o cancelado não aparece no calendário, nas listas nem no portal (1c-Q2 e 1c-Q4) — o chip e o
  aviso não acendem, o comando não o lista, o portal o tira inteiro (inclusive do Histórico,
  `portal_ops.py:913`); e recusa convidar (1c-Q5), então não nasce aceite novo nele. ~~Se o painel
  de um cancelado aceita gravar é a **Q7 da 1c**, aberta (a tela do cancelado fica só para
  consulta, ou só recusa as ações listadas?), que cita este painel entre os que hoje continuam
  editáveis; a 1c-Q5 não o inclui (premissa 23). Se o botão "Mostrar cancelados" fica em alguma
  tela é a Q6 da 1c, também aberta — não muda nada aqui (o chip e o aviso não acendem em
  cancelado de qualquer jeito).~~ _(13/10)_ **1c-Q7 = A, com os dados de venda editáveis**: o
  painel do cancelado não grava — o `PUT` é recusado pela trava geral da 1c, com o motivo, e o
  painel fica só de leitura (premissa 23, cenário 30). Este endpoint entra na lista de escritas
  que a trava da 1c cobre (quem subir depois acrescenta). **1c-Q6 = A**: o botão "Mostrar
  cancelados" não existe — não muda nada aqui (o chip e o aviso já não acendiam em cancelado).
- **2b (EducaManto: tipo + equipe)** — evento EDUCAMANTO nunca cobra aniversariante (premissa
  20); nada a combinar além de não tratar `EDUCAMANTO` como festa.
- **5a e 6b** — sem arquivo, tabela ou tela em comum.
- **303 (em produção)** — reaproveita: o molde do campo opcional no `_role_summary`
  (`em_confirmacao`), a convenção de horário de parede de `google_missing_since`, o cuidado de
  declarar no modelo o que a migration cria. Não altera `sumico_ops`: aniversariante conferido
  **não** entra na regra de "evento não vazio" — evento sem venda nem elenco que some do Google
  continua sendo apagado, e as colunas vão junto. Não há tabela nova para o
  `_clear_event_side_tables`.
- **302 (em produção)** — reaproveita `PendenciasStrip`, o molde do `AvisoLogisticaFaltando` e o
  teste de "a consulta não cresce"; não toca em `before_event`.

## 10. Esteira e tamanho

**Nível 1**: tem migration, endpoint novo, tela nova (painel) e três domínios (agenda,
formulários, portal do artista) em dois SPAs. **Tamanho M**, do porte da 302 mais uma migration.

Esteira: `/speckit-specify` → `/speckit-clarify` (deve sobrar pouco: as cinco dúvidas acima) →
`/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo) →
`/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões → docs → merge quando o
dono pedir. Antes do specify: recontar 3.1, 3.2, 3.5 e 3.6 em produção, só leitura.

Estimativa de tarefas (sem bloco no Novo evento — premissa 18; com ele seriam umas 5 a mais; a
conta supõe as opções recomendadas das cinco dúvidas):

| Fase | Tarefas |
|---|---|
| Preparação (branch, ponteiro, recontagem, migration à mão + ensaio de upgrade/downgrade) | 4 |
| Verify primeiro (27 cenários, com os "deve falhar" e a prova por mutação) | 6 |
| Núcleo (`aniversariantes_ops`, `pre_evento_ops`, modelo) | 6 |
| API (detalhe, `PUT`, `para-evento`, portal) | 5 |
| Tela interna (painel, aviso, chip, tipos) | 7 |
| Portal (tipo, componente, card) | 3 |
| Comando `aniversariantes-pendentes` | 1 |
| Re-apontar o verify do 1d (o da 298 não afirma a observação); contrato da 298 | 2 |
| Portões (typecheck, ruff, telas abertas — portal em mobile —, deploy cruzado) | 5 |
| Docs (01, 02, 03, 04, 05 e os três comentários) | 5 |
| Acréscimos da crítica de completude (02/10): chave `escalados` no servidor (1); cenários 28–35 do verify e a ordem da limpeza (2); tabela de gates do `docs/01` §4.3 e os textos do PLANO que passam a mentir (1) | 4 |
| **Total** | **~48** (eram ~44 antes da crítica de completude) |

**Migration**: uma, três `add_column` anuláveis em `calendar_events` — não reescreve a tabela, não
trava, e o `startCommand` não muda (o `flask db upgrade` já está nele). Sem ensaio de migração
destrutiva; basta o `upgrade` no `manto_local` e o `downgrade` num banco descartável.

**Scripts que o dono roda no Shell do Render**: nenhum com `--execute`. Opcional, só leitura,
depois do deploy: `MANTO_SEM_THREADS=1 flask aniversariantes-pendentes` — imprime a lista de
eventos futuros com nome a conferir, para a comercial começar pelos que já têm elenco aceito (8
no espelho).

**Deploy**: depois do 1d em produção. Junto com a onda 4 (4b e 4c), à noite, num push só; o
backend e o frontend sobem separados, e os campos novos são opcionais nos dois sentidos, então a
janela de versões diferentes não quebra tela. No dia seguinte a comercial confere os eventos da
lista; o elenco só passa a ver depois de cada conferência — o deploy sozinho não mostra nome
nenhum a ninguém.

(crítica de completude, 02/10) **Tamanho conferido contra o desenho**: continua M. As linhas da
tabela batem com as seções 4 e 5 (7 arquivos de servidor, contando o `cli.py`; 6 de tela interna
e um comentário; 3 do portal; 1 migration); o verify passou de 28 para 36 cenários com os acréscimos, e por isso
ganhou tarefas. O que faria o item crescer: Q1 = B ou C (a exceção em `para_o_portal` e três
cenários no lugar de um), Q3 = B ou C (o Histórico do portal entra: tela, `get_historico` e mais
uma conferência em mobile) e Q5 = B ou C (texto de aviso, e-mail travado e a conferência do
corpo do e-mail) — cada uma soma de 2 a 4 tarefas; as três juntas ainda cabem em M.
_(Segunda rodada de 06/10.)_ De fora, a Q7 da 1c em A ou C (tela do cancelado só para consulta):
a trava do servidor é da 1c; aqui sobram o painel do cancelado sem os botões e o cenário 30
invertido — cabe nas tarefas da tela interna e do verify. _(13/10)_ A 1c-Q7 saiu A (com os
dados de venda editáveis): é esse o desenho, sem condicional; tamanho igual (~48, M).

(crítica de completude, 02/10) **Volta atrás**: `git revert` do código é seguro para o schema —
as três colunas são anuláveis e o código antigo não as lê nem grava (o mesmo raciocínio da
migration da 303, `migrations/versions/a7c3e91f4d28_evento_sumiu_do_google.py:11-13`). **Não
rodar o `downgrade` em produção**: ele apaga o que a comercial já conferiu. Revertido o código, o
portal para de mostrar o nome na hora e as conferências ficam guardadas para quando o código
voltar. A observação "Aniversariante" da 298 volta a ser gerada no revert, sem efeito colateral.

## 11. Conferência

_(a preencher pelos revisores)_

### Conferência de código — 02/10/2026

Refutador de código, contra a `main` em `f6ad283` e o espelho `manto_local` (só leitura). Bloco
gravado por partes; o fecho (contagem) vem no fim.

**Andamento**

- Seção 1 — conferida: as oito citações do PLANO batem palavra por palavra. As linhas citadas
  (`:46-49`, `:66-71`, `:93-94`, `:120-124`, `:141`, `:172-174`, `:189-194`) são as do arquivo **em
  disco**, que tem alteração não commitada (`git status`: ` M docs/specs/PLANO_BACKLOG_SETEMBRO.md`); no
  `HEAD` (`f6ad283`) cada uma está 3 linhas acima (D11 em `:90`, a linha da onda em `:138`).
- Seção 2 — conferida linha por linha (modelo, `pre_evento_ops`, `formularios_admin_read`,
  `EventCreatePage`, `routes.py`, `agenda_read`/`agenda_write`, `impressoes3d_*`, `Fila3DPage`,
  `ResumoSection`, `LogisticaSection`, `EventDetailPage`, `portal_ops`, o React do portal,
  `formularios_ops`, `event_ops`, `destino_ops`, `email_service`, `eventDetail.ts`, `cli.py`,
  a migration `a7c3e91f4d28` — que é mesmo a cabeça: nenhum arquivo a tem como `down_revision`).
  Os seis chamadores de `apply_event_link` são seis. O que caiu está em "Corrigido".
- Seção 3 — todas as consultas rodadas de novo pelo atalho de leitura; **todos os números
  reproduzem** (3.1: 47/40/7 e 16+1; 3.2: a tabela inteira, 96/59/57/40/51; 3.3: 204/195/186,
  25, 5, 59, 44/123/13/4/2, 4, 0; 3.4: 148/28/4/1, 5 e 1; 3.5: 57/24/27 com talentos e eventos,
  8 eventos e 38 aceites; 3.6: 34, 20, 30, 11; 3.7: os seis meses). Os números da Q4 (19, 57,
  57 + 12 = 69, 77 + 2) também reproduzem. `dismissed_at` é nulo nas 108 escalações futuras, então
  a diferença entre "escalado" do SQL e o `!r.dismissed` do chip não muda nada hoje.
- Seções 4–10 — (retomado em 02/10, segunda passada: o revisor anterior foi cortado aqui)
  conferidas; o detalhe está abaixo, seção por seção, e o fecho no fim do bloco.
- Seção 4.1 e 4.2 (retomado em 02/10) — conferidas contra o código: `app/models.py:284-287`,
  `:297`, `:312`, `:2039-2047`; `cancel_ops.py:294`/`:310` e `sumico_ops.py:222` gravam horário de
  parede (`now_sp()` ou o equivalente `datetime.now(tz=TZ).replace(tzinfo=None)`);
  `pre_evento_ops.py:96-112`, `:282-299`, `:395-415`; `_can_confirm` (`agenda_write.py:78-82`),
  `can_confirm` (`agenda_read.py:185`); o log de `toggle_confirmed` (`event_ops.py:143-149`);
  `_role_summary` (`portal_ops.py:268-332`, `em_confirmacao` em `:321`), `_com_evento` (`:170`);
  ENSAIO retorna antes (`agenda_read.py:782-785`); `api_toggle_confirm` responde 404 antes de 403
  (`agenda_write.py:360-364`); `_event_detail_json` (`:106-109`); `portal_agenda.py:18-22`;
  `get_historico` chama `_role_summary` em `portal_ops.py:925`; `para-evento` responde 403, 404 e
  409 nessa ordem; `_can_create_event` existe (`agenda_write.py:99`). Nenhuma linha caiu.
- Seções 4.3 e 4.4 (retomado em 02/10) — conferidas: `EventDetailPage.tsx:88-103` (coluna
  esquerda em `:94-96`), `Panel` em `parts.tsx:85`, `AvisoLogisticaFaltando`
  (`LogisticaSection.tsx:349-371`, par `gold-soft`/`gold-ink` em `:360`), `calcularPendencias`
  (`ResumoSection.tsx:307-425`; o chip "Evento" de quem tem `can_confirm` está em `:414-422`),
  `SeloDoFormulario` importado em `EventCreatePage.tsx:42`, `somarObservacoesDoFormulario`
  (`:118-130`), `RoleLine` em `PortalAgendaPage.tsx:36`; o ícone `Cake` existe no `lucide-react`
  instalado (`^0.462.0`). O texto da opção B da Q6 ("Este evento teve uma alteração: …", botão
  "Ciente") é o do card de hoje (`PortalAgendaPage.tsx:42-58`).
- Seções 4.5–4.7 e 5 (retomado em 02/10) — conferidas: os comandos da 298 em `app/cli.py:854` e
  `:890`; `docs/01:1072`, `docs/02:401`, `:905`, `:1956`; o contrato da 298 (`:23`, `:64`);
  `before_event` vai aos pendentes (`portal_ops.py:405`); `send_invite_reminder_email`
  (`email_service.py:271`) e `buildConviteMsg` (`eventDetail.ts:291`) existem e não citam
  aniversariante; `notify_accepted_roles` (`event_ops.py:60-75`) manda e-mail só na primeira
  alteração ainda não lida (`already_pending`, `:71-75`) — a Q6 continua de pé; a descrição vai ao
  Google (`EventCreatePage.tsx:115-116`); `serialize_form_response` (`impressoes3d_ops.py:564`,
  frase em `:569`; `impressoes3d_read.py:59-60`); `_build_create_event_data`
  (`agenda_write.py:748-817`), a chamada em `routes.py:3765`, `get_agenda` (`:397-408`),
  `EventoDetalhe` em `lib/agenda.ts:302`, `lib/observations.ts`, `ParaEvento`
  (`lib/formulariosAdmin.ts:196`), `lib/eventCreate.ts`, `PortalRole` (`portalAgenda.ts:7`).
  `extrair_para_evento` tem um consumidor só (o endpoint `para-evento`, lido só pelo
  `EventCreatePage`); `grep` por "aniversariante" em `app/` e nos três SPAs não acha outro leitor
  além dos listados na seção 2; o portal (API e Jinja) não lê `EventObservation`.
- Seção 6 (retomado em 02/10) — conferida: o `verify_302.py` monta mesmo dois talentos (T e U),
  eventos descartáveis e limpeza no último cenário; `cen_13b_consulta_nao_cresce` está em `:653`;
  `POST /api/events` chama o Google antes do núcleo (`_create_event_core`, `routes.py:3688`,
  docstring) e a trava `CALENDAR_SUPPRESS_EVENT_WRITES` só é lida em `sumico_ops.py:713`. Nenhum
  verify existente afirma o **conjunto exato** de chaves do portal nem do detalhe do evento
  (`grep` em 298, 301, 302 e 303): as chaves novas, aditivas, não quebram nenhum.
- Seções 7–10 (retomado em 02/10) — conferidas contra o código, o PLANO e os planos vizinhos: os
  números da Q2 batem com 3.5; "três arquivos de tela e dois de servidor" da Q5 batem com a seção
  5; `before_event` é mesmo nulo no histórico (`portal_ops.py:401`, `:407`, `:925`); os 2 satélites
  futuros da premissa 11 existem (eventos 1322 e 1323, os dois EDUCAMANTO, do grupo 1321 — nunca
  cobrariam aniversariante); a tabela de ondas do PLANO diz "sim" para o 4b, "provável não" para
  o 4c, "provável sim" para o 6a e "sim (2 tabelas)" para a 1b; `is_event_coordinator` existe
  (`portal_ops.py:484`); a regra de "vazio" da 303 é `preso_ao_evento` (`sumico_ops.py:175-204`:
  venda, comprovante, contrato, escalado fora o técnico de som automático, grupo) e nenhuma das
  três colunas entra nela; o `startCommand` do `render.yaml` (`:31`) já tem `flask db upgrade`; a
  cabeça do Alembic é `a7c3e91f4d28`.

**Corrigido no lugar (o que dizia → o que é)**

1. Seção 2: `_create_observations_from_input` em `app/calendar/routes.py:3659-3679` → `:3659-3685`
   (a função termina no `))` do `db.session.add`).
2. Seção 2: `EventHeader.tsx` "só tem os badges de tipo e de confirmado, `:383-389`" → os badges
   vão até `:390`, e o cabeçalho também carrega a caixa "Evento cancelado" (`:408-420`) e o
   `SumiuDoGoogleBanner` da 303 (`:423`). A conclusão (o chip mora em `calcularPendencias`) fica.
3. Seção 2: `auto_client` "em 77 linhas do espelho" → **78** (`SELECT event_link_source, count(*)
   FROM form_responses GROUP BY 1`: nulo 1355, `auto_date` 129, `auto_client` 78, `manual` 14).
4. Seção 3.1: "o Novo evento cobre 1 caso em 17" → **no máximo 1**. O único `manual` (formulário
   4025 → evento 1336, criado pela plataforma em 24/09) tem tema, aniversariante, idade, espaço e
   personagens no formulário e **zero** observações no evento: não passou pelo pré-preenchimento
   da 298 (ou a comercial apagou as quatro antes de salvar). `source="manual"` é gravado também
   pelo seletor de pré-contrato do Novo evento (`EventCreatePage.tsx:683`), que não pré-preenche.
   **Muda a base da Q5** (o "1 de 17" do "Por que importa" é teto, e esse 1 não gerou a
   observação) — reforça a opção A, não a inverte. O texto da Q5 ficou como estava (é do revisor
   de negócio).
5. Seção 4.7: "3 eventos de junho/julho têm a mensagem do WhatsForm colada" → são os eventos
   294 e 300 (julho) e **311 (setembro)**; nenhum de junho. Há ainda 2 observações sem rótulo
   (eventos 293 e 300) que citam o aniversariante em texto livre. Todos passados.
6. Seções 4.2, 6 (cenário 11) e 8 (premissa 14): limite da idade "até 30" → **até 40**. Medido:
   2 das 186 idades desde 01/06 têm mais de 30 caracteres (a maior, 32; 5 no espelho inteiro) —
   com 30 a sugestão delas voltaria 400 ao salvar como veio. Nenhuma está em evento futuro. O
   nome: 59 é o maior desde 01/06; no espelho inteiro o maior tem 79 (cabe nos 80).
7. Seções 5, 6 (cenário 25) e 10: "`verify_298.py` afirma a observação 'Aniversariante' e precisa
   ser re-apontado" → **não afirma**. O `cen_11` (`:595-618`) só confere o rótulo "Tema"
   (`:606-607`); a palavra só aparece na fixture (`:239`). Quem afirma `"<nome>, 5 anos"` é o
   verify do 1d (cenários 1 e 2 do plano dele), ainda não escrito. O contrato
   `contracts/pre-evento.md` (`:23`, `:64`) confere.
8. (retomado em 02/10) Seção 4.2 e premissa 5: "todo papel interno que abre o evento" e a lista
   "Casting, Figurino, Ensaio, Financeiro e Artista 3D" → a lista estava **incompleta**.
   `GET /api/events/<id>` só tem `@api_login_required` (`app/api/agenda.py:137-145`): passam
   também MARKETING, usuário sem papel e o Revendedor EducaManto, cujo guard libera `/api/events`
   (`app/__init__.py:55`, `:749-753`). No espelho: 2 usuários só REVENDEDOR_EDUCAMANTO, 0 só
   MARKETING, 1 sem papel. Virou a **Q7** (é borda da D11: o revendedor é "equipe interna"?).
9. (retomado em 02/10) Q3, opção A: "Some quando o evento **passa**" → some quando o evento
   **começa**. `upcoming` é `start_at >= now` e `history` é `start_at < now`
   (`portal_ops.py:374`, `:383`), e a Agenda só desenha `upcoming`
   (`PortalAgendaPage.tsx:143-154`). Corrigi a descrição da opção A e acrescentei o fato na seção
   2. **Muda a base da Q3**: com a opção A, o nome some do portal na hora em que o show começa,
   não quando termina; se o dono quiser o nome durante a festa, é outra opção (o revisor de
   negócio decide se ela entra) — o recomendado não foi tocado.
10. (retomado em 02/10) Seção 9: "A Q1 do 1d não muda nada aqui" → muda **se a resposta for B**
    (toda pergunta nova vira observação sozinha): as chaves de nome e idade saem de
    `_observacoes`, mas têm de continuar "conhecidas" para aquela regra. O `ENCAVALAMENTO.md`
    (seção 3) já dizia isso, e fala em "B ou D" — a Q1 do 1d hoje só tem A, B e C.
11. (retomado em 02/10) Seção 5: `_build_create_event_data` em `agenda_write.py:748-818` →
    `:748-817` (o `return data`).

**Acrescentado (o que o plano não citava)**

- Seção 2: a tela `/formularios` como segundo leitor do formulário cru
  (`formularios_admin_read.py:85-90`, gate COMERCIAL/FINANCEIRO/SUPERADMIN) — CASTING, FIGURINO e
  ENSAIO hoje não leem o nome em tela nenhuma e passam a ler com a `sugestao`.
- Seção 2: a fronteira `upcoming`/`history` é o início do evento (item 9 acima).
- Seção 4.1: `_can_confirm` (escrita) lê os papéis reais e `can_confirm` (tela) respeita a
  impersonação — não são a mesma regra; e os dois moldes vivos para "nome de quem conferiu"
  (`confirmer`, `app/models.py:358`, e `_nome_usuario`, `agenda_read.py:98-103`).
- Seção 4.2 e Q7: quem passa em `GET /api/events/<id>` (item 8) e o que muda com a Q7 = B
  (`_is_revendedor_only`, `app/__init__.py:35-44`).
- Seção 5: o gêmeo Jinja da criação — `_create_event_core` tem dois chamadores
  (`agenda_write.py:895` e `create_event()`, `routes.py:3941`/`:4035`); só pesa se a Q5 for B ou C.
- Seção 5 (`docs/05`): a FK nova para `users` entra na família que `delete_user`
  (`app/admin/user_ops.py:417-442`) não zera; as FKs de `calendar_events` são `NO ACTION` no
  espelho (`pg_constraint.confdeltype = 'a'` nas oito).
- Seção 6: cenário 23b (Revendedor EducaManto; e a nota sobre o `PUT` do Superadmin
  impersonando).

**Não conferido**

- Produção: todos os números da seção 3 são do espelho de 30/09 — a própria seção manda recontar
  3.1, 3.2, 3.5 e 3.6 antes do specify. [não conferido: depende de produção]
- "Deploy cruzado" (seção 6, último portão) e a aparência das telas: não rodei o app nem abri
  tela (regra desta rodada). [não conferido: depende de rodar o app]
- Os planos vizinhos (1b, 1c, 2a, 2b, 3a, 3b, 5a, 6a, 6b) foram lidos só pelo que a seção 9
  afirma deles (migration, arquivo em comum) contra a tabela de ondas do PLANO e o
  `ENCAVALAMENTO.md`; o conteúdo de cada um é do refutador dele.

**Fecho**

- Afirmações conferidas: cerca de **230** nas duas passadas — as 8 citações do PLANO na seção 1,
  cerca de 75 `arquivo:linha` e comportamentos da seção 2, cerca de 55 números da seção 3 (todos
  os SQL rodados de novo) e, na retomada, cerca de 92 nas seções 4–10.
- Refutadas e corrigidas: **11** (itens 1–11 acima). Três são só de linha (1, 2, 11), duas de
  número (3, 6) e seis de comportamento ou alcance (4, 5, 7, 8, 9, 10).
- Não conferidas: 3 grupos (acima), nenhuma delas afirmação de código.
- Acrescentado: 7 itens (acima), entre eles uma dúvida nova (Q7).
- **Para o revisor de negócio**: a Q5 (item 4: o "1 de 17" é teto e esse 1 não gerou a
  observação — reforça a A); a Q3 (item 9: a opção A some no **início** do evento); a Q7 é nova e
  as contagens "6 dúvidas" de `DUVIDAS.md:17` e do `ENCAVALAMENTO.md` (linha da 4a) ficaram uma
  atrás — não editei esses arquivos, que não são do meu papel.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, `main` em `f6ad283`, espelho `manto_local` só leitura (atalho `READ ONLY`).
Lidos: este arquivo inteiro (com a conferência de código acima), o `docs/specs/PLANO_BACKLOG_SETEMBRO.md`
(D1–D36, premissas, ondas), a premissa 4 do plano 4b e o item 8 da seção 5.3 do
`ENCAVALAMENTO.md`. Bloco gravado por partes; o fecho (contagem) vem no fim.

**Numeração.** A seção 7 foi reordenada e renumerada. O bloco "Conferência de código" acima fala
das dúvidas pelos números **antigos**; a correspondência é:

| Antes | Agora |
|---|---|
| Q1 (nome inteiro ou só o primeiro) | **Q4** |
| Q2 (escalado sem convite) | **Q1** (reescrita) |
| Q3 (depois do evento) | **Q3** (opções refeitas) |
| Q4 (onde acende a pendência) | **Q2** (números refeitos) |
| Q5 (conferir também no Novo evento) | saiu — virou a **premissa 18** |
| Q6 (avisar o elenco) | **Q5** |
| Q7 (Revendedor EducaManto) | saiu — a D11 e o código já respondem; virou a **premissa 19** |

O `DUVIDAS.md` (linha `:17` e o bloco da 4a em `:530`) e o `ENCAVALAMENTO.md` (linha da 4a,
`:198`, `:200`, `:473-477`, `:502`) ainda usam os números antigos; este revisor só edita este
arquivo — a lista única e o encavalamento precisam ser regerados.

**1. Decisões (D1–D36, o que o dono contrariou, respostas de 30/09).** D11 e D12 governam o item
e nenhuma pergunta as reabre. Três pontos em que o desenho ou uma pergunta encostava numa
decisão, corrigidos:

- **D11 × "todo usuário logado recebe o bloco"** (4.2, depois da conferência de código): o
  desenho entregava o aniversariante — inclusive a sugestão ainda não conferida — a quem só tem o
  perfil Revendedor EducaManto e a usuário sem papel, e deixava a decisão para a antiga Q7. A D11
  diz "equipe interna", e o sistema já tem a definição: `producao_ops.pode_abrir`
  (`app/figurino/producao_ops.py:172-177`, "Revendedor EducaManto não é equipe interna";
  `docs/01_SISTEMA_E_BANCO.md:816`: "interno" = qualquer papel menos o Revendedor sozinho; e o
  menu usa `notRevendedor`, `frontend/apps/internal/src/lib/navigation.tsx:85`). Desenho corrigido
  para a decisão: a chave `aniversariantes` fica ausente para quem não é equipe interna por essa
  regra. A Q7 saiu (premissa 19).
- **Resposta de 30/09 (a vaga automática do técnico de som nunca conta como escalado) × a opção A
  da pendência**: "alguém já escalado" contava a vaga automática. Recontado sem ela: 1 SHOW futuro
  com nome só tem essa vaga preenchida — a opção A acende em **18**, não 19. As outras opções não
  mudam por isso (os 14 eventos da C têm gente escalada de verdade). Virou também a premissa 21.
- **Resposta de 30/09 × a antiga Q2**: a pergunta somava "25 vagas de Técnico de Som" numa conta
  só. São duas coisas (consulta nova em 3.5): 10 são a vaga automática do PIX (talento fixo, só em
  SHOW) e 15 são a vaga "Presença", de quem vai ao evento. A pergunta agora separa as duas e diz,
  fora das opções, que a automática só vê com convite aceito.

O resto confere: o convite não muda (D11 — nada em `app/email_service.py`, nem no lembrete, nem
na mensagem de WhatsApp do casting); nada vai ao portal sem a conferência (D12); a pendência na
faixa é a premissa da triagem para a D12, e a Q2 só decide em quais eventos; evento marcado
"sumiu do Google" segue a D24 (premissa 10). Dinheiro, comissão, cancelamento e relatórios não
são tocados por este item — D14, D20, D22–D36 e as outras respostas de 30/09 não se aplicam.

**2. Cada pergunta da seção 7.**

- **Q1 (antiga Q2) — mantida, reescrita.** Não reabre a D11: convite pendente ou recusado
  continua sem ver em qualquer opção. O que a D11 não cobre é quem o sistema escala **sem**
  convite. Fato novo, conferido no código: a vaga "Técnico de Som (Presença)" é preenchida por
  `assign_tech_presence` (`app/calendar/event_ops.py:1733`), que não convida, e o card dela na
  tela de casting é somente leitura, "sem convite" (`CastingSection.tsx:475-483`) — a pessoa que
  vai ao evento não tem como aceitar. A recomendação antiga ("recebe o convite e aceita") só
  valia para os 2 coordenadores. Opções refeitas (A letra da D11; B + técnico de presença; C +
  todo escalado sem convite); a opção antiga "só o coordenador sem convite" saiu, porque para ele
  basta o casting clicar em "Convidar". Recomendação mantida (A), com o custo dela escrito.
  Passou a ser a primeira: é a única que mexe em quem vê nome de criança.
- **Q2 (antiga Q4) — mantida, números refeitos.** Dois erros de base: (i) o plano chamava o tipo
  `VM` de "virtual"; `VM` é **Visita Mágica** (`DadosEventoBlock.tsx:104`,
  `ResumoSection.tsx:17`), não o canal virtual; os 3 eventos VM com formulário do espelho
  trazem nome de aniversariante. Não há nenhum evento `VIRTUAL` no espelho. As opções C e D
  passaram a incluir a Visita Mágica (C: 57 + 14 = 71; D: 82), e a frase "virtual não é cobrado"
  saiu. (ii) a vaga automática (item 1 acima): A = 18. Acrescentei a comparação com a pendência
  de Logística (11 eventos), para o dono pesar o ruído. Recomendação mantida (C).
- **Q3 — mantida, opções refeitas.** A conferência de código mostrou que o card sai de "Próximos
  eventos" no **início** do evento. Com a opção A o nome some na hora em que o show começa; isso
  agora está escrito na opção. A opção "7 dias no Histórico" (prazo sem motivo) deu lugar a "até
  o fim do dia do evento", que é a alternativa que o fato novo pede. Recomendação mantida (A).
- **Q4 (antiga Q1) — mantida.** É "o que o elenco vê", e nem a D11 nem a D12 dizem se é o nome
  inteiro. Ganhou o número que faltava (consulta nova em 3.3): 91 de 195 nomes têm uma palavra,
  41 duas, 38 três ou mais, 25 mais de um aniversariante.
- **Q5 (antiga Q6) — mantida.** Ganhou o tamanho do primeiro dia (38 escalações de 8 eventos na
  opção C) e a opção C diz que inclui a B.
- **Antiga Q5 (conferir também no Novo evento) — saiu; virou a premissa 18.** O espelho responde:
  desde 14/09, 16 de 17 formulários foram ligados sozinhos a evento criado sem eles, e o único
  `manual` não passou pelo pré-preenchimento (item 4 da conferência de código) — o bloco no Novo
  evento serviria a zero casos. A opção C dela ("criar pelo formulário já conta como conferido")
  enfraquecia a D12. Se o dono quiser o bloco depois, é acréscimo sem migration.
- **Antiga Q7 (Revendedor EducaManto) — saiu; a D11 e o código respondem** (item 1 acima).

**3. Regra de negócio escondida nas seções 4 e 8 — nenhuma virou pergunta nova; o motivo de cada
uma.**

- *Tipos de evento que o sistema cobra* (estava dentro da recomendação da antiga Q4, com o `VM`
  lido como "virtual") — agora está **dentro das opções da Q2**, por extenso (SHOW, R&I e Visita
  Mágica), e na premissa 20. O dono decide ao responder a Q2.
- *Premissa 4 (a equipe interna vê a sugestão antes da conferência)* — Casting, Figurino, Ensaio,
  Financeiro e Marketing passam a ler o que a cliente escreveu, marcado "a conferir". A D11 dá o
  nome à equipe interna e a D12 só põe a conferência "antes de ir ao portal": é a leitura direta
  das duas, não regra nova.
- *Premissas 5 e 6 (só Comercial e Superadmin conferem; editar é conferir)* — a D12 diz "a
  conferência da comercial". Em evento sem formulário (37 dos 96 futuros) o nome só entra se a
  comercial digitar; o Casting não digita.
- *Premissa 7 (formulário novo depois da conferência)* — o portal continua com o nome conferido e
  o painel mostra "O formulário diz: …"; a pendência não reacende. Caso raro: 5 eventos futuros
  têm mais de um formulário e 1 tem nomes diferentes (3.4). Fica premissa.
- *Premissa 11 (evento de vários dias confere cada dia por si)* — os 2 satélites futuros são
  EducaManto, que nunca cobra. A D5 ("cada dia adicional nasce igual ao primeiro") é da 3b: se o
  dia nasce copiado, é lá que o aniversariante conferido vai junto. Nada a decidir aqui hoje.
- *"Quem aceitou" inclui cargo de apoio* — não estava escrito; virou a premissa 22 (a D11 corta
  pelo aceite, não pelo cargo; hoje não há maquiador, fotógrafo nem motorista com aceite futuro).
- *Quem vê a pendência* — só quem pode conferir; estava em 4.3, agora também na premissa 21.
- *O script do PLANO deixa de gravar (premissa 2)* e *a conferência não depende do "Confirmar
  evento" (premissa 8)* — desenho técnico, com os números em 3.1 e 3.7; tiram trabalho do dono,
  não mudam regra.

**4. Perguntas que faltavam — nenhuma.** Histórias do desenho, uma a uma: (i) a comercial confere
no painel — quem pode é a D12; onde, a premissa 18; (ii) a equipe interna lê — D11 e premissa 19;
(iii) o elenco que aceitou lê no card — quem (Q1), o quê (Q4), até quando (Q3), com ou sem aviso
(Q5); (iv) a pendência lembra a comercial — Q2; (v) a lista do primeiro dia — comando de leitura,
sem decisão. Dinheiro: nenhum. Cliente: não vê nada novo (a mensagem de confirmação não muda).
Relatórios: nenhum. O que já existe no banco: zero observações "Aniversariante" (3.1), nada a
converter; os 57 eventos futuros com nome ganham a sugestão sozinhos e nenhum nome vai ao portal
sem conferência. Pensei em perguntar se a comercial precisa de uma **lista** dos eventos a
conferir fora do evento (na Home); não entrou: a premissa da triagem para a D12 já fixou o lugar
("pendência na faixa do evento") e a comercial abre o evento antes da data (3.7).

**5. Correções de fato feitas no caminho** (além das perguntas): `VM (virtual)` → `VM (Visita
Mágica)` em 3.2, com os números por tipo; 3.3 ganhou a contagem de palavras do nome; 3.5 ganhou a
separação das 27 escalações sem convite, com a consulta; 3.6 ganhou a tabela das opções da Q2,
com a consulta (rodada: R&I 57/41/7/7, SHOW 20/14/10/5, VM 5/2/1/2); 4.1 diz onde entraria a
exceção da Q1; 4.2, 4.3, 5, 6 (cenários 19 e 23b), 9 e 10 deixaram de depender das antigas Q5 e
Q7; 4.4 diz o que muda no Histórico se a Q3 for B ou C; o resumo do topo aponta a Q1 como a
maior dúvida.

**Não conferido.** Produção (os números são do espelho de 30/09 — recontar 3.5 e 3.6 antes do
specify, que são a base da Q1 e da Q2). Não abri tela nem rodei o app. A vaga "Presença" sem
convite é desenho da feature 239 (decisões 9 e 11), não acidente: os três caminhos que a
preenchem — `assign_tech_presence`, o `assign_role` do casting (`app/calendar/casting_ops.py:164-166`:
"sai daqui sem convite, sem e-mail e sem valor") e o "Adicionar pessoa" (`:435-442`) — pulam o
convite, e as 15 do espelho confirmam. O `send_invite` do servidor (`:494`) não recusa a vaga se
alguém chamar a API direto; a tela não oferece o botão.

**Fecho.** Perguntas: 7 antes, **5** depois. Removidas: 2 (antiga Q5 → premissa 18, o espelho
responde; antiga Q7 → premissa 19, a D11 e `producao_ops.pode_abrir` respondem). Acrescentadas:
0. Viraram pergunta: 0. Viraram premissa: 2 (as duas removidas), mais 3 premissas novas que só
escrevem o que estava implícito (20, 21, 22). Reescritas: Q1 (fato novo: a vaga de presença não
tem convite), Q2 (Visita Mágica, vaga automática, números) e Q3 (o card sai no início do
evento); Q4 e Q5 só ganharam número. Conflitos com decisão corrigidos: 3 (D11 × Revendedor e
usuário sem papel; resposta de 30/09 × contagem da pendência; resposta de 30/09 × as "25 vagas de
Técnico de Som" da antiga Q2). Nenhuma "Resposta do dono" estava preenchida.

### Crítica de completude — 02/10/2026

Crítico de completude, `main` em `f6ad283`, espelho `manto_local` só leitura. A pergunta: o que
falta para o plano virar spec sem surpresa. Nada do que existia foi reescrito; cada lacuna abaixo
foi acrescentada na seção indicada e registrada aqui assim que gravada. Bloco gravado por partes;
o fecho vem no fim.

**Lacunas preenchidas**

1. **A descrição do evento já carrega o nome** (seção 2, bullet novo em "Quem mais lê"; seção 3.8,
   nova, com a consulta). O plano tratava o formulário como a única fonte e dizia que Casting,
   Figurino e Ensaio "não leem o nome em tela nenhuma": 63 dos 96 eventos futuros têm
   "aniversariante" na descrição que todo usuário logado recebe (`agenda_read.py:712`) — 55 dos
   57 com nome no formulário e mais 8 R&I sem. O portal não recebe a descrição e o título não
   traz o nome (0 de 57). Consequências registradas: a premissa 19 não é sigilo (nota nela), o
   sistema não lê a descrição (4.7) e a dívida vai ao `docs/05` (4.6).
2. **Gêmeos Jinja** (4.7, bullet novo): o plano só dizia "não tocar"; faltava dizer o que tem de
   ficar igual — nada. Conferido: o Jinja vivo é `calendar`, `financeiro` e `auth`
   (`docs/decisoes/PARADA_REMOCAO_JINJA.md:29-35`); `app/talent_portal/routes.py` só tem a rota de foto
   (`:55`); o gêmeo do "Confirmar" é `_handle_toggle_confirmado` (`app/calendar/routes.py:1363`) e
   a conferência não ganha um; `app/financeiro/routes.py` não é tocado.
3. **Evento de grupo (055)** (4.7, bullet novo): agrupar zera 14 campos comerciais do satélite
   (`group_ops.py:47`); as três colunas ficam de fora da lista, de propósito.
4. **A vaga automática do técnico de som não é reconhecível no React** (4.2, parágrafo novo; 4.3,
   condição i). A premissa 21 e as opções A e C da Q2 pedem "escalado sem contar a vaga
   automática", o chip é calculado na tela e o payload não marca essa vaga (`grep` por
   `SOUND_TECH` nos SPAs: nada). Acrescentada a chave `escalados` ao bloco, contada no servidor
   pelo critério da 303 (`sumico_ops.py:187-195`), em memória.
5. **Evento cancelado na faixa** (4.3, condição ii): o cenário 27 afirmava "o chip não acende" e
   o desenho não dizia como — o molde (chip de Logística, `ResumoSection.tsx:351-353`) não testa
   `cancelled_at` (`grep` em `ResumoSection`, `LogisticaSection` e `EventDetailPage`: nenhuma
   ocorrência). Condição explícita acrescentada; o
   "sumiu do Google" acende normalmente (condição iii).
6. **Classe "erro" e "vazio" na tela interna** (4.3, bullet novo): falha do `PUT`, sugestão maior
   que o limite, evento sem elenco e sem formulário.
7. **Corpo malformado do `PUT`** (4.2, bullet novo): o plano só validava o conteúdo dos itens.
8. **Evento cancelado, passado e "sumiu do Google" na escrita** (4.2 e premissa 23): o plano
   dizia o que o portal faz, não se o `PUT` aceita. Aceita — nenhuma escrita da tela tem trava
   de estado (`agenda_write.py:356-369`; `grep` por `cancelled_at` no arquivo sem resultado em
   código).
9. **Concorrência** (4.2 e premissa 24): vale a última gravação; 6 usuários conferem no espelho
   (`SELECT` em `user_roles`: 3 COMERCIAL, 3 SUPERADMIN).
10. **Evento VIRTUAL** (4.2 e premissa 25): o desenho dava o painel a "todo evento que não é
    ENSAIO"; o VIRTUAL já tem o nome da criança no pedido (`agenda_read.py:887-888`). Fica fora,
    como o ENSAIO.
11. **Cache do portal** (premissa 26; 4.4): "tirar do portal" e a opção A da Q3 valem na próxima
    carga — 30 s de `staleTime`, sem refazer ao focar (`queryClient.ts:39-40`); nada fica gravado
    no aparelho (`grep` por `localStorage`, `sessionStorage` e service worker no portal: nada).
12. **Pagamento programado/recorrente** (premissa 27): não se aplica; registrado para a spec não
    perguntar.
13. **Evento que veio do Google** (premissa 28): os 96 futuros vieram todos do Google; o sync
    regrava título, descrição, local, datas e tipo (`routes.py:2273-2285`) e não toca as colunas.
14. **Tabela de gates e comentário `RBAC:`** (4.2, bullet novo): Princípio XIII pede o endpoint
    novo no comentário do módulo (`agenda_write.py:6`) e na tabela do `docs/01` §4.3 (`:1564`).
15. **Mobile** (4.4, bullet novo; portões da seção 6): o plano conferia só 375 px; o Princípio X
    pede 320 a 430 px, sem rolagem horizontal, com nome longo quebrando em vez de cortar.
16. **Docs** (4.6, parágrafo novo): as seções exatas do `docs/01` (§2.2, §3.3, §3.15, §4.3, §4.4
    e a linha dos comandos, `:1291-1292`); o `docs/00` não muda; três textos que passam a mentir —
    o PLANO (`:141` e `:172-174`, o script que deixou de existir), a premissa da D10 (`:120-122`)
    e a frase da seção 2 deste plano; dívida nova no `docs/05` (a descrição leva o nome).
17. **Migration** (seção 5): a FK para `users` não estava no desenho da migration ("três
    `add_column`"); dois moldes na base (116, FK dentro do `add_column`; 224, FK com nome e
    `drop_constraint`). Nome provisório, reversível, sem backfill — escrito.
18. **Verify** (seção 6, cenários 28 a 35 e a ordem da limpeza): corpo malformado; ENSAIO e
    VIRTUAL; os três papéis que faltavam no "deve falhar" (ENSAIO, ARTISTA_3D, MARKETING) e as
    sessões cruzadas portal × ERP (401); cancelado, passado e "sumiu do Google"; formulário
    desligado; concorrência; `escalados`; agrupamento. A limpeza apaga `EventLog` → eventos →
    usuários, porque a FK nova é `NO ACTION` e o `EventLog` não tem cascade.
19. **Deploy cruzado e constituição XIV** (portões da seção 6): os dois pares da tela interna que
    faltavam (só o portal estava coberto) e a frase "nenhuma escrita externa nova, nenhuma env
    nova" — com a Q5 em B ou C o e-mail sai pela trava que já existe.
20. **Quadro de papéis** (4.2, tabela nova): Superadmin, Comercial, Financeiro, Casting, Figurino,
    Ensaio, Artista 3D, Marketing, Revendedor, sem papel, talento (aceito, pendente, sem convite,
    fora do evento) e público, com o "deve falhar" de cada um nos três endpoints. Conferido que
    não há serializador genérico de `CalendarEvent` (`grep` por `to_dict`/`__table__.columns` em
    `app/`): as colunas novas não vazam por rota pública.
21. **Dia adicional de festa sem formulário próprio** (premissa 11, nota): 0 dos 22 satélites do
    espelho têm formulário; em 4 dos 7 R&I ele está no principal. Sugestão do satélite lendo o
    principal fica como decisão técnica do plan, junto com a 3b.
22. **Tamanho e volta atrás** (seção 10): a tabela ganhou uma linha (+4 tarefas, ~48; continua
    M) e o que faria o item crescer (Q1, Q3 e Q5 fora do recomendado); `git revert` é seguro para
    o schema e o `downgrade` **não** se roda em produção (apagaria as conferências).

**Passado pela lista e sem lacuna** (o plano já cobria; conferido, nada acrescentado)

- Caminho de exclusão: não há tabela nova — as três colunas vão com a linha; nada entra em
  `_clear_event_side_tables` (`app/calendar/routes.py:263-306`) nem na limpeza do sync
  (`sumico_ops`); a conferência não entra em `preso_ao_evento` (seção 9). A FK para `users` e o
  `delete_user` já estavam como dívida (seção 5).
- Talento no portal: o portão de aceite num lugar só (`para_o_portal`), com prova por mutação
  (cenários 18 a 23); `_com_evento` carrega o evento inteiro (`portal_ops.py:170-180`), então ler
  as colunas no `_role_summary` não abre consulta por linha.
- Deploy cruzado do portal, e-mail travado, `FLASK_ENV=development` + `MANTO_SEM_THREADS=1` no
  verify, nenhum `POST /api/events` nem sync no verify: já escritos na seção 6.
- Evento "sumiu do Google" no portal (premissa 10), evento de grupo (premissa 11, com a nota
  nova), formulário reenviado (premissa 7): já escritos.

**Perguntas novas na seção 7: nenhuma.** Três lacunas encostavam em regra e ficaram fora da seção
7, com o motivo: (i) a descrição do evento leva o nome a quem não é equipe interna — esconder
seria regra nova sobre um campo que este item não toca; virou fato (3.8), nota na premissa 19 e
dívida; (ii) evento VIRTUAL — não existe nenhum no espelho e o nome já mora no pedido; premissa
25, reversível; (iii) editar em evento cancelado ou passado — o `PUT` segue o que toda escrita da
tela já faz e não tem efeito fora do ERP; premissa 23. Nenhuma "Resposta do dono" estava
preenchida; as cinco perguntas não foram tocadas.

**Não conferido.** Não rodei o app nem abri tela (regra da rodada): a quebra de linha em 320 px,
o comportamento do cache do portal na prática e os dois pares novos de deploy cruzado são
afirmações de leitura de código, a provar nos portões. Os números novos (3.8 e a nota da
premissa 11) são do espelho de 30/09 e entram na recontagem em produção antes do specify. A
afirmação "o título não traz o nome" é uma busca pelo primeiro nome com 3 letras ou mais dentro
do título — um apelido no título escaparia.

**Fecho.** Lacunas preenchidas: **22**. Por seção: 2 e 3 (1 fato novo, com a seção 3.8); 4.1–4.4
(8: `escalados`, corpo malformado, estado do evento, gates, quadro de papéis, chip em cancelado,
erro/vazio, mobile e cache); 4.6 e 4.7 (4); 5 (1, a FK da migration); 6 (8 cenários, a ordem da
limpeza e 3 portões); 8 (6 premissas novas, 23 a 28, e 2 notas, nas premissas 11 e 19); 10 (a
linha da estimativa, o que faz crescer e a volta atrás). A que mais pesa para a spec: a chave
`escalados` — sem ela a Q2 nas opções A e C e a premissa 21 não têm como ser implementadas na
tela. A que mais pesa para o dono ler: a descrição do evento já mostra o aniversariante à equipe
inteira em 63 dos 96 eventos futuros; a conferência decide o portal, não o ERP.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`, código por `git show HEAD:` e nada rodado. Lidos: este plano inteiro; o
bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`); a seção 7
da 1c (Q2, Q4, Q5), da 1b (Q5, Q11) e da 1d (Q2). Nenhuma dúvida deste plano foi respondida (as
cinco "Resposta do dono" seguem em branco). Este plano não tinha bloco da primeira rodada: das
respostas de 06/10 daquela vez, a única que passa por aqui é a 1d-Q1, confirmada agora pela 1d-Q2.

**Respostas que pesam neste plano, e onde:**

- **1c-Q4** (o cancelado não aparece para o talento, no calendário nem nas outras telas; ver
  cancelados é a página de Cancelamentos) — já era o comportamento do portal, conferido agora:
  `get_agenda` tira o cancelado (`app/talent_portal/portal_ops.py:355`) e `get_historico` também
  (`:913`). O que acontece quando o evento é cancelado ficou escrito (resumo e 4.4): **a pendência
  de conferência apaga** (chip e aviso não acendem em cancelado; o comando não o lista) e **o card
  sai do portal com o evento**, levando o nome junto, em qualquer resposta da Q3; o que foi
  conferido fica gravado no evento e não chega a ninguém. Acréscimo técnico: `para_o_portal` passa
  a exigir evento não cancelado (4.1), para nenhuma lista nova do portal levar o nome de um
  cancelado — com prova por mutação no cenário 30. Q3 ganhou uma frase ("cancelado fica fora em
  qualquer opção"); seção 2, 4.3 (a tela do cancelado só abre pela página de Cancelamentos),
  premissa 23 e seção 9 ("1c").
- **1c-Q5 = B** (o cancelado recusa convidar) — no cancelado não nasce aceite novo; a D11 (só
  quem aceitou) não ganha porta nova. Conferir o aniversariante não está entre as ações que a
  1c-Q5 recusa e não chega a ninguém: o `PUT` continua aceito; se a 1c fechar uma regra geral de
  "evento cancelado não se edita", o painel a segue (4.2, premissa 23, seção 9).
- **1c-Q2** (formulário não se liga a cancelado; cancelado fora das listas de escolha) — a
  sugestão de um cancelado não muda depois do cancelamento (premissa 23).
- **1d-Q2 = A** (a resposta de pergunta nova fica só no formulário) — o bullet do 1d na seção 9
  perdeu a ramificação da B (nome e idade contando como chaves conhecidas). A idade chega pela
  chave que o 1d põe em `SINONIMOS`; este item não cria pergunta nova no formulário, e campo
  novo por aniversariante, se um dia vier, só chega à sugestão se entrar no mapa.
- **1b-Q11 = B** (e-mail aos escalados em todo cancelamento) — o e-mail leva título, personagem e
  data (`send_removal_email`, `app/email_service.py:341-370`), nunca o nome da criança: premissa
  12 de pé (4.4, seção 9).
- **1b-Q5 = B** (só o 1º dia cancelado passa a venda ao dia seguinte) — cada dia confere por si
  (premissa 11); se o "passar a venda" da 1b não levar o formulário ligado ao antigo 1º dia, a
  sugestão dos outros dias perde a fonte (premissa 11, seção 9).
- Sem efeito aqui, conferidas: 1b-Q7 a Q10, 1c-Q1, 3a-Q4, 3b-Q1 e 3b-Q4 (nenhuma passa por
  aniversariante, portal ou formulário deste item).

**Perguntas reescritas:** Q3, com uma frase (o cancelado fica fora em qualquer opção). Opções e
recomendação intactas. **Perguntas novas:** nenhuma — o que acontece com o cancelado já decorre
das respostas à 1c; editar o painel de um cancelado é regra da 1c para todo o sistema.

**Texto velho corrigido:** o bullet do 1d na seção 9 (a condição "se a Q1 do 1d for B"). O resto
do plano já tratava o cancelado como a 1c agora manda; só ganhou o que faltava dizer.

**Tamanho:** M, ~48 tarefas, sem mudança (a condição nova em `para_o_portal` e as afirmações a
mais no cenário 30 cabem nas tarefas que já existem).

**Para quem consolida:** `DUVIDAS.md` — regerar (Q3 com uma frase). **Plano 1b** — no "passar a
venda" da 1b-Q5 = B, dizer se o formulário de pré-contrato ligado ao antigo 1º dia vai junto (o 4a
lê a sugestão dele). **Plano 1c** — se a regra geral de editar evento cancelado mudar, o 4a
(painel) e o 4b/4c seguem.

**Contagem:** 6 respostas com efeito (1c-Q2, Q4, Q5; 1d-Q2; 1b-Q5, Q11); 1 pergunta com uma frase
(Q3); 0 perguntas novas; 1 condição técnica nova (`para_o_portal`); 1 cenário ampliado (30); 0
linhas "Resposta do dono" ou "Leitura" tocadas.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor de fidelidade, `main` em `f6ad283`, código por `git show HEAD:`, nada rodado. Lidos: este
plano inteiro; as respostas das duas rodadas de 06/10; a seção 7 da 1c (Q1 a Q7), da 1b (Q5 e
Q11) e da 1d (Q1 e Q2); a seção 4 ("Cancelar só este dia") e a linha da 4a na seção 9 do plano
1b; o cabeçalho, a seção 4.2 e a seção 9 do plano 6a. Cada correção foi gravada ao ser feita.

**Infidelidades corrigidas**

1. **1c-Q4** — "a tela do cancelado só se abre pela página de Cancelamentos" (4.3, condição ii;
   premissa 23) ia além da resposta e decidia a **Q6 da 1c**, aberta (se o botão "Mostrar
   cancelados" fica em alguma tela). Agora as duas passagens dizem o que o dono disse: o cancelado
   sai do calendário (nenhuma visão, nem a busca) e das outras telas, vê-lo é função da página de
   Cancelamentos, o botão é a Q6 da 1c, e a tela do evento continua abrindo a partir dali.
2. **1c-Q5 e a Q7 da 1c** — "fica aceito, salvo se a 1c fechar uma regra geral de 'evento
   cancelado não se edita'" (4.2, premissa 23, seção 9) tratava como hipótese o que já é pergunta
   aberta: a **Q7 da 1c** pergunta exatamente isso e cita este painel entre os que continuam
   editáveis. O plano agora a nomeia e diz o que muda em cada opção (A ou C: o `PUT` no cancelado
   é recusado com o motivo pela trava da 1c e o painel fica só de leitura; B: como está); o título
   da premissa 23 ganhou "(salvo a Q7 da 1c)", o cenário 30 diz o que inverte e a seção 10 diz
   que cabe nas tarefas que já existem. O padrão "aceito" ficou, condicionado — não é decisão
   nova.
3. **1d-Q2** — o cabeçalho dizia "nenhuma pergunta nova do formulário vai ao evento". A resposta é
   "fica só nas respostas e não vai ao evento sozinha", e o canal da D8 vai ao evento pelo caminho
   do 6a (o próprio plano 1d diz isso na Q2). Corrigido no cabeçalho.

**Restos de texto velho corrigidos**

4. **1b-Q5** — a premissa 11 e o bullet da 1b na seção 9 ainda condicionavam ("se o formulário
   ligado ao antigo 1º dia não for junto com a venda, a sugestão perde a fonte — recado à 1b"). O
   plano 1b já respondeu: o formulário de pré-contrato passa com a venda e o que é do dia fica com
   o dia. Os dois trechos dizem isso agora; o recado à 1b do bloco anterior ("Para quem
   consolida") está atendido.
5. **1c-Q2** — a premissa 23 dizia "a sugestão não muda depois do cancelamento"; desligar
   formulário continua livre em qualquer opção da Q7 da 1c, e no corte só do 1º dia o formulário
   vai com a venda. Agora: "não ganha fonte nova".
6. **6a × 1d-Q2** — o bullet do 6a na seção 9 ganhou o que a 1d-Q2 mudou lá (o canal é a única
   pergunta nova que vai ao evento, e só como canal; o filtro pedido pelo dono vira coluna em
   `form_responses`; o 6a fechou migration **sim**, 5 colunas). O texto anterior ficou.
7. Forma: duas linhas de prosa acima de 100 colunas (4.1, `para_o_portal`; premissa 23)
   requebradas. O registro do bloco anterior ("4.3 (a tela do cancelado só abre pela página de
   Cancelamentos)") ficou como foi escrito; vale a correção do item 1.

**Conferido e sem mudança.** 1c-Q4 no portal: `get_agenda` filtra o cancelado
(`app/talent_portal/portal_ops.py:355`, usado em `:361`, `:374`, `:383`) e `get_historico`
(`:889`) também (`:913`). 1b-Q11: `send_removal_email` (`app/email_service.py:341-370`) leva
título, personagem e data, assunto "Atualização de elenco — <título>", nunca o aniversariante.
1c-Q2: o comando lista só futuro não cancelado e o item não cria lista de escolha nova. 1c-Q5:
sem aceite novo no cancelado. A frase da Q3 sobre o cancelado; o resumo do topo; a seção 2.
Tamanho M, ~48 tarefas, Nível 1, migration de 3 colunas — sem mudança. Sem efeito aqui: 1b-Q1 a
Q4 e Q7 a Q10, 1c-Q1 e Q3, 1d-Q1 (confirmada pela Q2), 3a-Q1 a Q5, a regra do PIX do BV, 3b-Q1 e
3b-Q4.

**Perguntas.** Nenhuma nova, nenhuma removida, nenhuma reescrita nesta conferência: Q1 a Q5 com a
numeração de antes e as cinco "Resposta do dono" em branco; nenhuma linha "Resposta do dono" ou
"Leitura" tocada. A Q6 e a Q7 da 1c não viram pergunta aqui — são da 1c; este plano só diz o que
muda com cada resposta delas.

**Para quem consolida.** `DUVIDAS.md`: nada novo deste plano. Quem regerar o `ENCAVALAMENTO.md`:
o painel do aniversariante no cancelado depende da Q7 da 1c.

**Fiel:** sim, depois das sete correções acima.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código, git e banco não precisaram ser abertos (nenhuma
citação `arquivo:linha` nova). Nenhuma dúvida daqui foi respondida; as cinco "Resposta do dono"
seguem em branco e nenhuma linha "Resposta do dono" ou "Leitura" foi tocada. Marcas no corpo:
"(13/10)"; texto superado riscado._

**1c-Q7 = A, com os dados de venda editáveis** ("dados de venda ainda devam poder ser editados,
porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor não dar para
mexer"). O plano dizia "segue a 1c-Q7" em seis lugares, com o desenho de cada opção; agora é um
desenho só: **o painel do aniversariante no cancelado fica só de leitura e o `PUT` é recusado
com o motivo** — o aniversariante não é dado de venda. A recusa é a trava geral da 1c (este
endpoint entra na lista de escritas que ela cobre; quem subir depois acrescenta), não uma segunda
trava. Aplicado em: cabeçalho e resumo; 4.2 ("Estado do evento" e `pode_conferir: false` no
cancelado); 4.3 (o painel do cancelado sem os botões); premissa 23 (o título e o fim); cenário 30
(conferido antes de cancelar; depois, `PUT` recusado e nada muda pela conexão separada); seção 9
(1c); seção 10 (sem condicional, tamanho igual). A conferência feita antes do cancelamento
continua gravada e aparece na leitura.

**1c-Q6 = A** (o botão "Mostrar cancelados" não existe na agenda): as menções à "Q6 da 1c,
aberta" (4.3, premissa 23, seção 9) passaram a dizer que o botão não existe — sem efeito: o chip e
o aviso já não acendiam em cancelado.

**2a-Q4 = C** (o elenco escalado vê "Evento em confirmação" enquanto o pedido de cancelamento
espera): premissa 10 ganhou a frase — o aniversariante continua no card, como no evento que sumiu
do Google, porque o evento ainda não foi cancelado. Não é decisão nova: segue a premissa 10.

**Conferidas e sem efeito aqui**: 1b-Q12 e Q13 (comissão), 3b-Q2, Q3, Q7 e Q8 (calculadora), 2a-Q1
a Q3, Q5 e Q6 (quem vê e fecha o pedido) — nada no painel, no portal nem no comando.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M, ~48 tarefas, 36 cenários.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q5, abertas)._

- **Trava no cancelado (1c-Q7 = A, com os dados de venda editáveis) — fiel.** A 1c-Q7 que o dono
  respondeu citava, entre o que a opção A trava, "a conferência do aniversariante (4a)"; ele
  escolheu A e abriu exceção só para "dados de venda… valores e pagamentos de multas". O painel
  só de leitura e o `PUT` recusado pela trava geral da 1c seguem isso à letra. Varrido o plano:
  premissa 23, 4.2, 4.3, cenário 30 e seções 9 e 10 sem condicional restante (os "aberta" que
  sobram estão riscados ou na seção 11, que é histórico).
- **1c-Q6 = A** e **2a-Q4 = C** (premissa 10: o aniversariante continua no card enquanto o pedido
  espera, porque o evento não foi cancelado) — fiéis; não é decisão nova.

**Resumo**: nenhuma infidelidade, nenhum resto, nenhuma pergunta ajustada. Fiel: sim.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo (Edit; este bloco acrescentado ao fim); código e banco não abertos (nenhuma
citação `arquivo:linha` nova). Lido o plano 1c (Q10, Q12 e Frontend item 13). Nenhuma dúvida
daqui respondida; numeração igual. Marcas no corpo: "(13/10, quarta rodada)"._

- **1c-Q10** (fluxo novo: o cancelamento pede ao Casting que tire os escalados da escala e os
  avise pelo WhatsApp; tirar da escala no cancelado continua possível) — **conferido, mexe pouco**.
  O que a 4a dizia do cancelado continua certo: o aniversariante só chega a quem **aceitou**, por
  `para_o_portal`, que já devolve `None` em cancelado (4.1); o card sai do portal com o evento; a
  conferência mora nas colunas do evento, não na vaga — tirar o artista da escala do cancelado
  não apaga nem expõe nada. O que entrou: o artista passa a receber também a mensagem do Casting
  pelo WhatsApp, e ela **nunca leva o nome da criança** — a 1c já cita a premissa 12 daqui; a
  premissa 12 passou a dizê-lo também (4.4, "Evento cancelado"; premissa 12; seção 9, 1b;
  cabeçalho). O e-mail ao lado do WhatsApp é a 1c-Q12, aberta — este item não depende dela.
- **Conferidas, sem efeito aqui**: 1c-Q8, Q9 e Q11 (venda, motivo e vendedor do cancelado — o
  painel do aniversariante segue só leitura no cancelado, 1c-Q7); 1b-Q15 (o "passar a venda" não
  leva as três colunas, premissa 11); 6a-Q9; 1e-Q1/Q2; 3a-Q7; 3b-Q5/Q9.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M. **Não conferido**: nada
rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
numeração igual. Lidas a 1c-Q10 e a 1c-Q12 no plano 1c._

- **1c-Q10 — aplicada no mínimo, fiel.** O plano só registra o que muda para o aniversariante:
  tirar da escala no cancelado não apaga nem expõe nada (a conferência mora no evento, e o
  cancelado já não aparece no portal), e a mensagem do WhatsApp ao elenco não leva o nome da
  criança (premissa 12, que já valia para e-mail e log). Não constrói nada nem decide quem tira da
  escala. Os três pontos que a 1c-Q10 deixou abertos — o e-mail do cancelamento ao lado do
  WhatsApp, o e-mail de remoção ao tirar da escala e a multa ao elenco — aparecem aqui só como a
  **1c-Q12, aberta** (4.4, seção 9) ou nem aparecem (a multa não toca este item); as menções ao
  "e-mail de cancelamento da 1b" são a 1b-Q11 = B, com a ressalva da Q12 ao lado. Nada corrigido.
- **Fiel**: 1c-Q7/Q8/Q9/Q11, 1b-Q15 (premissa 11), 6a-Q9, 1e, 3a-Q7, 3b — sem efeito aqui.

**Resumo**: 0 infidelidades, 0 decisões viradas pergunta, 0 restos, nenhuma pergunta nova. Fiel:
sim.

### Costura entre planos — 13/10/2026 (quarta rodada)

_Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono"/"Leitura" intactas; as cinco dúvidas seguem
abertas, sem mudança._

- **O sino ao Casting por nome** (seção 9, 1b): `evento.cancelado_escala`, o nome provisório da
  1b, o mesmo na 1c, 2a e 4b. Este item não o emite nem o lê.
- **Conferido sem mudança**: a **1c-Q12** citada como aberta (4.4 e seção 9), igual à 1b, 1c, 2a
  e 4b; este item não depende dela. A mensagem pronta do WhatsApp do Casting sem o nome do
  aniversariante (premissa 12 daqui) — a 1c diz o mesmo (premissa 36 e Frontend 13 de lá). As
  perguntas novas da rodada (1b-Q16, Q17, 1e-Q4 a Q6, 3a-Q8) não tocam o aniversariante.

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

_Só este arquivo (Edit). Código e banco não abertos (nenhuma citação `arquivo:linha` nova).
Nenhuma dúvida daqui respondida; linhas "Resposta do dono"/"Leitura" intactas; numeração igual.
Marcas "(quinta rodada)"._

- **1c-Q12 = A** — o e-mail do cancelamento ao elenco continua ao lado do WhatsApp do Casting;
  tirar da escala do cancelado não manda o segundo e-mail. Saíram os dois condicionais "1c-Q12,
  aberta" (4.4 e seção 9, 1b), riscados com a resposta ao lado, e o cabeçalho ganhou a linha.
  Nada a construir aqui; o e-mail que sai (o de cancelamento, `send_removal_email`) continua sem o
  nome do aniversariante (premissa 12), e o segundo, que não sai mais, também não o levava.
- **Conferidas, sem efeito aqui**: 1b-Q16 e Q17, 1e-Q4 a Q6, 2b-Q10, 3a-Q8 (reescrita, aberta lá).

**Perguntas**: nenhuma nova. **Tamanho**: igual. **Fora deste arquivo**: nada.
