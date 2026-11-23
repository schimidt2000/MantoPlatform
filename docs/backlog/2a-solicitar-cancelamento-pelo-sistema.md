# Cancelamento pelo sistema: "Solicitar cancelamento" do Comercial — plano e dúvidas

> **Onda** 2 · **Nível** 1 (constituição VI: endpoint novo `POST`/`DELETE
> /api/events/<id>/pedido-cancelamento` — o `DELETE` só do Superadmin, para recusar —, dois kinds
> novos no sino, a segunda frase da faixa vermelha, estado novo nas telas e duas superfícies, ERP
> e portal) · **Tamanho** M, no teto (~8–9 arquivos de backend e uma linha de Jinja, ~13 do app
> interno, nenhum da SPA do portal, 5 docs; nenhum cálculo de dinheiro — ~89 tarefas; conta na
> seção 10) · **Migration** sim, uma, escrita à mão,
> com duas colunas: o alcance do pedido (1b-Q5 = B) e a devolução combinada (Q2 = B) ·
> **Decisões que governam** D1
> (restante), D18, D21, D24, D27, D35, as respostas deste plano de 13/10/2026 (Q1 = B para
> Comercial e Superadmin, Q2 = B, Q3 = A, Q4 = C, Q5 = D, Q6 = C) e as de 06/10/2026 da 1b (Q1 =
> C, Q4 = B; na segunda rodada, Q5 = B, Q8 a Q10 = A, Q11 = B) e da 1c (Q3 = C; na segunda rodada,
> Q1 = B, Q2 = B, Q4 = A com o histórico, Q5 = B; em 13/10, Q6 = A e Q7 = A com os dados de venda
> editáveis) · **Estado** planejado; nenhuma dúvida aberta (as confirmações Q7 e Q8 saíram na
> conferência de 13/10: as respostas Q4 e Q2 já as decidem) · **Base** `main` em
> `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 · **Conferido** ver seção 11 · **Respostas
> aplicadas** 06/10 (duas rodadas, de outros planos) e 13/10 (as seis deste) — ver seção 11 ·
> **13/10, quarta rodada** (de outros planos) a **1c-Q9 = A** fecha o motivo e o autor do
> **cancelamento** com a mesma régua do pedido (2a-Q6 = C); a **1c-Q10** (ao cancelar, o sistema
> pede ao Casting que tire os escalados da escala e os avise pelo WhatsApp) vale também para o
> pedido aprovado — é a 1b quem dispara, nada a construir aqui; o texto do diálogo, do portal e
> da agenda passou a dizê-lo. Nenhuma pergunta nova · **13/10, quinta rodada** (de outro plano) a
> **1c-Q12 = A**: o e-mail do cancelamento ao elenco continua ao lado do WhatsApp do Casting, e
> tirar da escala do cancelado não manda o segundo — saíram os "1c-Q12, aberta"

O dono ganha a porta que faltava depois da 303: o Comercial pede o cancelamento **pelo sistema**,
com motivo e a devolução combinada com a cliente (Tudo/Parte/Nada, valor, nome e PIX — Q2 = B); o
Superadmin é avisado no sino e o pedido aparece na faixa vermelha do topo, que só Comercial e
Superadmin veem (Q1 = B, Q3 = A); ele decide pelo diálogo da 1b, que segue vazio com o pedido ao
lado (D27), e quem pediu fica sabendo da decisão. Enquanto espera, a equipe vê o selo
"Cancelamento pedido" na agenda e o elenco escalado vê "Evento em confirmação" no portal (Q4 = C);
só o Superadmin fecha o pedido — quem pediu não desiste sozinho (Q5 = D); e o motivo e o nome de
quem pediu só Comercial, Financeiro e Superadmin leem, cortados no servidor (Q6 = C). Hoje a 224 já
tem o pedido ("Solicitar exclusão"), mas ele não avisa ninguém, não devolve resposta e tem zero uso
desde 07/08. Muda para o Comercial: o botão passa a chamar-se "Solicitar cancelamento" e a chegar a
alguém; para o Superadmin: um aviso, o pedido na faixa, no banner e na fila, e "Recusar" com
confirmação. Este item não cancela nada — por isso sobe depois da 1b. O pedido segue o que o
cancelamento da 1b pode fazer (respostas de 06/10, duas rodadas): numa venda de vários dias, sem desagrupar, o pedido vale para
todos os dias ou para um só — no 1º dia quem pede escolhe (cancelado sozinho, ele passa a venda ao
próximo dia que fica), nos outros é sempre só aquele dia, e o alcance fica gravado (P17);
evento com cachê já pago ao elenco não recebe pedido, porque não se cancela; ensaio também não,
por premissa deste plano (P27). A multa ao elenco não vai no pedido — o Superadmin a informa ao cancelar (P28) —, e
enquanto espera o evento continua normal em tudo (P31); aprovado, ele some da agenda como todo
cancelado, e quem pediu é avisado no sino (P30) — e, como em todo cancelamento, o Casting é
chamado a tirar os escalados da escala e avisá-los pelo WhatsApp (1c-Q10, quarta rodada; é a 1b
quem chama, não este item). As seis perguntas foram respondidas em 13/10, e
nenhuma ficou aberta: o pedido sai completo — em Tudo e Parte, com nome e PIX de quem recebe, e,
num dia só de uma venda de vários dias, com o novo valor da venda (Q2 = B, "Informação
completa") —, e o "Evento em confirmação" vale como no sumiço, também no Histórico do portal para
evento que já passou (Q4 = C, "os escalados veem").

## 1. O pedido

Nas palavras do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, "Decisões do dono"):

> | D1 | Cancelamento | Passa pelo sistema **de verdade**: evento com venda ou comprovante que
> some do Google vira pedido para o dono decidir, em vez de ser apagado; "Solicitar cancelamento"
> com aviso no sino. |

> | D18 | Evento com venda que some do Google (29/09) | **Fica e avisa no sino**: continua na
> agenda, marcado, e segue contando na venda; o Superadmin é avisado e decide (volta ao Google ou
> cancela pelo sistema). Se o evento só mudou de mês, a marca some sozinha quando o sync o acha na
> data nova. |

> | D21 | Aviso do sumiço (29/09) | "Não deve ser apenas um aviso no sino": **faixa fixa no topo
> de todas as telas + sino**, para **Superadmin e Comercial**; a decisão é só do Superadmin. |

> | D35 | Intervalo entre a 1ª e a 2ª entrega (30/09) | O evento marcado **só oferece "Devolver
> ao Google"**; não pode ser cancelado nem excluído até a 2ª entrega. Nenhum cancelamento sai com
> a regra velha. |

Fato 1 da triagem, conferido:

> **O sync do Google apaga evento com dinheiro.** O fluxo "Solicitar exclusão" (224) tem zero
> uso; a equipe cancela apagando no Google, e `_cleanup_stale_events`
> (`app/calendar/routes.py:341`) apaga do banco sem consultar venda nem comprovante — só a venda
> virtual é poupada (`virtual_divergente`, mesmo arquivo, ~`:371`). No espelho: 8 apagões em
> agosto e 2 até 15/09; 31 eventos futuros com R$ 108.520,51 em comprovantes anexados expostos
> (163 eventos e R$ 997.929,49 contando todos os meses). A dívida 49 já registrava o caso do
> grupo. **Até a trava existir, a equipe não apaga no Google evento com venda.**

Recontagem em produção (29/09):

> **Sync**: 5 eventos apagados por sumiço no Google desde 01/08 (2 em agosto, 3 em setembro). Em
> 17/09 foi o `(R&I) GABBY + PANDY + GATUNO` (1244), com venda e comissão de R$ 92,39: movido no
> Google de 13 para 19/09 e depois tirado de lá; recriado pela comercial em 24/09 como evento
> novo (1336, 07/11). Hoje são **56 eventos futuros com R$ 172.447,24 em comprovantes** (no
> espelho, 31 e R$ 108 mil). "Solicitar exclusão" e "Cancelar" têm **zero** uso.

Linha da tabela de ondas:

> | 2 | Cancelamento pelo sistema (o resto) | 1 | M | a decidir no plan | D1 restante:
> "Solicitar cancelamento" do Comercial com aviso. |

Da seção "O que é do dono, sem código":

> **Agora**: orientar a equipe a não apagar no Google evento com venda — usar "Solicitar
> exclusão" até a trava da onda 2.

*O que a triagem acrescentou: a 303 (1a, em produção desde 01/10) fechou a porta do Google — o
sync não apaga mais evento com venda, comprovante ou elenco escalado; ele fica marcado, com faixa
e sino para Superadmin e Comercial, e só oferece "Devolver ao Google" (D35). A porta certa ainda
não existe: o Comercial, que hoje cancela apagando no Google, precisa de um botão no sistema que
peça o cancelamento ao Superadmin; o Superadmin decide, e o cancelamento em si (devolução, retido,
comissão) é da 1b. A 224 já tem um fluxo parecido, "Solicitar exclusão", com zero uso em produção
desde que nasceu. Este documento mapeia o que a 224 já faz, por que ninguém usa, e se este item é
uma camada em cima da 1b ou tem corpo próprio.*

## 2. O que existe hoje

Conferido em `f6ad283`. `git log 14cec75..f6ad283` sobre `app/calendar/cancel_ops.py`,
`app/api/agenda_write.py`, `app/api/agenda_read.py`, `app/notificacoes/notificacoes_ops.py`,
`app/models.py`, `app/constants.py` e `components/EventDetail/` devolve um commit só, o da 303
(`8258346`) — por isso toda linha abaixo foi reaberta; as do PLANO (`cancel_ops.py:135-137`,
`:148-149`) deslocaram 18 linhas.

**A 224, como está no banco e no núcleo**

- `app/models.py:293-299` — `cancelled_at`, `cancelled_by_id`, `cancellation_reason` (o evento
  cancelado); `:301-305` — `deletion_requested_at`, `deletion_requested_by_id`,
  `deletion_request_reason` (o pedido). O comentário de `:307-312` explica por que a 303 **não**
  reusou os três campos do pedido para a marca do sumiço: "o Comercial sobrescreveria a marca ao
  pedir exclusão, e o Recusar a zeraria".
- `app/models.py:409-412` — `has_pending_deletion_request` = pedido preenchido E não cancelado;
  `:425-438` — `situacao` com precedência cancelado > sumiu do Google > exclusão solicitada
  (constantes em `app/constants.py:569-575`); `:440-447` — `situacao_desde`.
- `app/calendar/cancel_ops.py:212-231` — `solicitar_exclusao(event, motivo, actor)`: exige motivo,
  recusa evento já cancelado, grava os três campos e um `EventLog` "Solicitou a exclusão do
  evento: <motivo>", commita. **Não emite notificação, não manda e-mail e não grava `AuditLog`**
  (`_log_sync` só aparece no `cancelar_evento`, `:331-334`). Não confere se já havia pedido (o
  segundo sobrescreve o primeiro, sem rastro além do histórico), não confere grupo, não confere a
  marca da 303.
- `cancel_ops.py:234-251` — `recusar_solicitacao`: zera os três campos e grava `EventLog`
  "Recusou a solicitação de exclusão[: motivo]". **Nenhum retorno a quem pediu**: o histórico do
  evento só vai ao Superadmin (`app/api/agenda_read.py:777-778`), então o Comercial que pediu nunca
  fica sabendo que foi recusado — o banner simplesmente some.
- `cancel_ops.py:254-341` — `cancelar_evento`: "aprovar" o pedido não existe como verbo; aprovar é
  cancelar (limpa os três campos em `:314-316`) ou excluir (`app/calendar/routes.py:4214-4248`,
  `_delete_event_flow` → `_delete_event` `:309-355`, que apaga a linha inteira e, em `:353`,
  os avisos do sino do evento). `cancelar_evento` **não avisa o elenco nem a cliente** por e-mail —
  o único efeito externo é o `delete` no Google (`:300-308`).
- `cancel_ops.py:344-405` — `listar_cancelamentos()`: a "fila" do Superadmin = pendentes
  (`deletion_requested_at IS NOT NULL AND cancelled_at IS NULL`) + os 200 últimos cancelados.
- `cancel_ops.py:47-62` — `EventoMarcadoError` (303): cancelar e excluir recusam o evento marcado
  com a mensagem "Este evento sumiu do Google Agenda. O cancelamento com devolução do dinheiro
  chega na próxima entrega — por enquanto, devolva-o ao Google Agenda" (D35).
- `cancel_ops.py:75-92` — `pode_excluir`: vazio = sem venda, sem comprovante, sem contrato, sem
  vaga com talento. `app/calendar/sumico_ops.py:175-204` — `preso_ao_evento` é a régua da 303 e
  **não** usa `pode_excluir` (desconta a vaga automática do técnico de som em SHOW; conta grupo
  comercial). São duas réguas de "vazio" vivas; a 303 registrou a diferença de propósito.

**Endpoints e RBAC (`app/api/agenda_write.py`)**

- `:92-96` — `_can_request_delete()` = `_CAN_REQUEST_DELETE` (`app/calendar/routes.py:69`:
  SUPERADMIN e COMERCIAL); `:85-89` — `_can_delete()` = `_CAN_DELETE` (`routes.py:68`: só
  SUPERADMIN). FINANCEIRO não pede nem decide.
- `:625-642` — `POST /api/events/<id>/solicitar-exclusao` `{motivo}`: 404 → 403 → 400
  `fields.motivo`; responde `{"ok": true}`, sem o detalhe do evento.
- `:645-662` — `DELETE /api/events/<id>/solicitar-exclusao` `{motivo?}` (recusar): só Superadmin.
- `:665-674` — `GET /api/events/cancelamentos`: só Superadmin; os demais recebem **403** (não
  é o padrão "200 vazio" da faixa da 303, `app/api/agenda.py:154-166`).
- `:486-503` — `GET /api/events/<id>/impacto-exclusao`: só Superadmin. **O Comercial não enxerga
  o impacto** (venda, recebido, comissão, escalados) antes de pedir — o diálogo dele só tem um
  campo de motivo.
- `:506-548` — `DELETE /api/events/<id>`: 409 "use o cancelamento" para quem não está vazio;
  409 `codigo: "sumiu_do_google"` para o marcado. `:551-585` — `POST .../cancelar`: idem.
- `app/api/agenda_read.py:731-739` — o detalhe só manda `deletion_request` (`requested_at`,
  `requested_by`, `reason`) enquanto o pedido está pendente; `:742` — `situacao`; `:93` — o
  resumo da agenda leva `situacao` e `situacao_desde` a todo papel, sem motivo nem autor.
- `agenda_read.py:195-196` — flags `can_delete` (Superadmin) e `can_request_delete` (Comercial ou
  Superadmin), respeitando o "Ver como".

**Frontend interno**

- `frontend/apps/internal/src/components/EventDetail/EventHeader.tsx:346-368` — no menu "⋯": o
  Superadmin vê "🗑 Excluir ou cancelar" (desabilitado se marcado, `:353-354`); senão, quem tem
  `can_request_delete` vê "🗑 Solicitar exclusão", desabilitado **só** quando já há pedido
  (`:361`) — em evento marcado o item continua ativo, e o servidor aceita (verify da 303, cenário
  12, `specs/303-sync-nao-apaga-venda/verify_303.py:2377-2383`).
- `EventHeader.tsx:425-459` — o banner dourado "Exclusão solicitada — aguardando decisão" com
  motivo, autor e data; para o Superadmin, "Analisar e decidir" (abre o `ExcluirEventoDialog`;
  desabilitado se marcado, `:440`) e "Recusar solicitação" (`:446-455`, dispara direto, sem
  motivo e sem confirmação). Ordem dos banners: cancelado (`:408-420`) > sumiço (`:423`) >
  pedido (`:425`). **O banner aparece a todo papel que abre o evento** *(revisão de negócio,
  02/10)*: a condição é só `event.deletion_request` (`:425`), o detalhe manda o bloco sem gate de
  papel (`app/api/agenda_read.py:731-739`) e `GET /api/events/<id>` exige só login
  (`app/api/agenda.py:137-145`) — Casting, Figurino e Ensaio já leem motivo e autor; só os botões
  são do Superadmin (`canDelete`, `:435`).
- `components/EventDetail/SolicitarExclusaoDialog.tsx` — um `Input` de uma linha para o motivo
  (`:71-76`); o texto `:64-65` diz "O pedido vai para o Superadmin, que decide entre excluir e
  cancelar — e trata a devolução" `[texto que engana]`: o pedido vai para uma coluna do banco;
  ninguém é avisado. O `title` do item do menu (`EventHeader.tsx:364`, "Pedir ao Superadmin…")
  promete o mesmo.
- `pages/EventosCancelamentosPage.tsx:34-59` — a página `/events/cancelamentos` ("Exclusões e
  cancelamentos"), com a tabela "Aguardando decisão" (`:66-118`: evento, data, venda, pedido por,
  motivo, "Abrir evento") e a de cancelados. Entrada única: item da sidebar visível só ao
  SUPERADMIN (`lib/navigation.tsx:493-502`); rota declarada antes de `/events/:id`
  (`App.tsx:99-100`).
- `lib/eventOps.ts:158-172` (`useSolicitarExclusao`), `:174-188` (`useRecusarSolicitacao`),
  `:260-268` (`useCancelamentos`), `:233-241` (`CancelamentoPendente`). Nenhum deles invalida
  `["notificacoes"]` nem `["sumidos-google"]` — não há o que invalidar, porque nada é emitido.
- **Na agenda o pedido é invisível**: `components/SeloSituacao.tsx:32` só desenha
  `sumiu_do_google`; `CalendarGrid.tsx:79` e `DayTimelineView.tsx:125` idem. O tipo
  `SituacaoEvento` (`lib/agenda.ts:11`) já inclui `"exclusao_solicitada"`, mas nenhuma tela o lê.
- **No sino não existe o pedido**: `components/notificacoes/NotificacaoItem.tsx:7-13` mapeia
  ícone por `kind` (quatro kinds; desconhecido cai em `Bell`, `:33`); `lib/notificacoes.ts:20-33`
  tipa `kind: string` — um kind novo não precisa de mudança no TypeScript para aparecer.

**Jinja (tela antiga — registrada, mas fora do proxy)**

- `app/templates/event_detail.html:116-120` — o botão "🗑 Excluir evento" aparece para
  `eff_has_role('SUPERADMIN', 'COMERCIAL')` e o modal (`:2381`) posta em `/events/<id>/delete`;
  a rota (`app/calendar/routes.py:4338-4367`) aborta **403** para quem não está em `_CAN_DELETE`
  (`:4343`) `[botão que mente]`, e não há "Solicitar exclusão" no Jinja. **Mas ninguém chega a
  essa tela pelo domínio da equipe**: `/events` não está em `BACKEND_PREFIXES`
  (`frontend/server.js:253-264`) nem em `BACKEND_PATTERNS` (`:298-302`), então `/events/<id>` é
  sempre a SPA; o Jinja só responde a quem abre o host do Flask direto (`docs/00` §7: "18 das 20
  rotas de `calendar_bp`" inalcançáveis; a 303 trata a rota de exclusão como "só pelo backend
  direto", `spec.md:521`). O Comercial **não** vê esse botão no uso normal. `[não conferido em
  produção: lidos o proxy e o registro da rota; o host do Flask não foi aberto]`
- A rota Jinja de exclusão **não passa por `pode_excluir`** (`routes.py:4223-4225`): pelo host do
  Flask, o Superadmin apaga de vez um evento com dinheiro e com pedido pendente (só o marcado e o
  líder de grupo são recusados). O pedido some com a linha e os avisos do evento são apagados
  (`:353`) — sem retorno ao autor.

**Sino e faixa da 303 — o precedente que este item copia**

- `app/notificacoes/notificacoes_ops.py:54-58` — catálogo de kinds (`form_response.nova`,
  `avaliacao.recebida`, `convite.recusado`, `recado_nfc.novo`, `evento.sumiu_google`);
  `:62-71` — destinatários por kind (o do sumiço: COMERCIAL e SUPERADMIN); `:111` — `emitir()`
  sem commit, dedupe por `(user_id, dedupe_key)`; `:309-340` — `notificar_evento_sumiu_google`:
  regime A (mesma transação do fato), `severity="urgent"`, `entidade=("calendar_event", id)`,
  `link_path=/events/<id>`, corpo com venda/recebido/escalados/contrato, chave com o carimbo da
  marca (um aviso por sumiço). `:412` — `marcar_lidas_por_entidade(entity_type, id, kind)` (a 303
  chama na desmarca, `sumico_ops.py:285-287`); `:450` — `apagar_por_entidade` (chamada em toda
  exclusão, `routes.py:353`).
- `app/api/agenda.py:148-151` — `_ve_faixa_sumidos()` (SUPERADMIN ou COMERCIAL pelo papel
  efetivo); `:154-166` — `GET /api/events/sumidos-google` responde `pode_ver: false` + lista vazia
  a quem não vê, nunca 403. `sumico_ops.py:533-571` — `faixa_sumidos()`: total exato + até 100
  itens por urgência, sem dinheiro.
- `components/FaixaSumidosGoogle.tsx:28-41` + `lib/sumidosGoogle.ts:35-47` — a faixa vermelha,
  montada uma vez no `AppShell.tsx:166-169`, poll de 60 s desligado quando `pode_ver: false`;
  `invalidarSumidosGoogle` (`:66-68`) para recarregar depois de uma ação.
- `app/talent_portal/portal_ops.py:321` — o portal recebe `em_confirmacao` só para o evento
  **marcado** (D24); o pedido de exclusão da 224 não chega ao portal.
- `specs/303-sync-nao-apaga-venda/spec.md:301-308` — a 303 deixou escrito: "Solicitação de
  exclusão (224) em evento marcado: nada muda nos dois endpoints"; a situação mostrada é
  `sumiu_do_google` enquanto marcado. `spec.md:620` — "Solicitar cancelamento pelo Comercial com
  aviso (o resto da D1): onda 2 do backlog" — este item.
- `docs/04_GUIA_DE_DOMINIOS.md:134-143` (fluxo da exclusão), `:145-155` (devolver ao Google) e
  invariantes 13–17 (`:210-231`): o 15 fixa que a tela nunca recombina as três colunas — lê
  `situacao`.

**Por que ninguém usa (o que o código e o espelho dizem, sem adivinhar)**

1. **Nada avisa.** O pedido vive numa coluna, num banner da tela do evento e numa página que só
   o Superadmin alcança pela sidebar. Nem sino, nem faixa, nem e-mail. A 272 (sino) nasceu em
   02/09, quase um mês depois da 224 (07/08), e a 224 nunca foi ligada a ela.
2. **O Comercial não vê o que está em jogo** (`impacto-exclusao` é só Superadmin) e não recebe
   resposta (a recusa só grava histórico que ele não lê).
3. **O verbo é "exclusão"**, mas o que a equipe faz é cancelar uma venda — e o dono pediu
   "Solicitar cancelamento".
4. **Até a 303, apagar no Google era mais rápido e dava no mesmo**: o sync apagava o evento com
   tudo dentro. Desde 01/10 o evento com dinheiro apagado no Google **fica**, marcado, com faixa e
   sino — mas ainda sem um botão que diga "quero cancelar este evento" e chegue ao Superadmin.
5. **O número** (seção 3): zero pedidos, zero recusas e zero cancelamentos pelo sistema desde
   que a 224 subiu; zero exclusões manuais desde 04/08; os cinco eventos que saíram do sistema
   entre 05/08 e 17/09 saíram todos pela porta do Google (`auto_deleted`).

**Onde o texto mente (não copiar para a spec)**

- `cancel_ops.py:153-155` (docstring de `aplicar_estorno_comissao`): "estorno negativo `a_pagar`,
  que a Planilha de Pagamentos desconta do próximo repasse do vendedor (via
  `_seller_payable_rows`…)" — fato 3 do PLANO; a correção é a 224g, dentro da 1b.
- `ExcluirEventoDialog.tsx:68-70`: "A comissão já paga vira estorno no próximo repasse do
  vendedor." — mesma mentira, na tela.
- `SolicitarExclusaoDialog.tsx:64-65` e `EventHeader.tsx:364`: "o pedido vai para o Superadmin".
- `event_detail.html:116-120`: "Excluir evento" para o Comercial, que leva a 403 (tela só
  alcançável pelo host do Flask — ver "Jinja" acima).
- `docs/05_DIVIDA_TECNICA.md` dívida 76: os `EventLog` de solicitar, recusar e cancelar gravam
  `created_at` em horário de São Paulo e o histórico os trata como UTC — saem 3 h adiantados.
  Dívida 84: `docs/01` §3.3 não inventaria os endpoints da 224.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Todas as consultas rodaram por transação `READ ONLY`. O espelho já tem a coluna
`google_missing_since` (a migration da 303 foi ensaiada nele), então as contagens valem para a
base de hoje.

**A 224 nunca foi usada — nem o pedido, nem a recusa, nem o cancelamento.** Zero em tudo:

```sql
SELECT (SELECT count(*) FROM calendar_events WHERE deletion_requested_at IS NOT NULL) AS pendentes_agora,
       (SELECT count(*) FROM event_logs WHERE message LIKE 'Solicitou a exclusão%')   AS solicitacoes_ever,
       (SELECT count(*) FROM event_logs WHERE message LIKE 'Recusou a solicitação%')  AS recusas_ever,
       (SELECT count(*) FROM event_logs WHERE message LIKE 'Evento cancelado%')        AS cancelamentos_log,
       (SELECT count(*) FROM calendar_events WHERE cancelled_at IS NOT NULL)           AS cancelados,
       (SELECT count(*) FROM calendar_events WHERE google_missing_since IS NOT NULL)   AS marcados;
-- 0 | 0 | 0 | 0 | 0 | 0
```

A recontagem de 29/09 em produção (PLANO) diz o mesmo: "Solicitar exclusão" e "Cancelar" têm
**zero** uso `[não conferido: número de produção — só a citação do PLANO foi conferida]`.
Recontar em produção antes do specify só para registrar o zero da data — e, agora que a 303 está
no ar, quantos eventos estão **marcados** (0 às 11:29 de 01/10, pelo log do ciclo registrado no
`docs/03`).

**Como os eventos saem do sistema desde a 224 (07/08): só pela porta do Google.**

```sql
SELECT to_char(created_at,'YYYY-MM') AS mes, action, count(*) AS n
  FROM audit_logs
 WHERE action IN ('event_cancelled','manual_deleted','auto_deleted','sumiu_do_google','google_return_failed')
   AND created_at >= '2026-06-01'
 GROUP BY 1,2 ORDER BY 1,2;
-- 2026-06 auto_deleted 6 · manual_deleted 8 | 2026-07 auto_deleted 733 · manual_deleted 6
-- 2026-08 auto_deleted 2 · manual_deleted 1 | 2026-09 auto_deleted 3
```

- `manual_deleted` por papel: COMERCIAL 1 (jun), 3 (jul), 1 (ago, dia 04 — antes da 224, quando
  o Comercial ainda podia excluir); SUPERADMIN 7 (jun), 3 (jul), **0 desde julho**. Ou seja: desde
  que excluir virou só Superadmin, **ninguém excluiu nada pelo sistema** — nem o Superadmin.
- `auto_deleted` desde 01/08: 5 eventos, todos "Não encontrado no Google Calendar" — 1206 (05/08),
  412 `(SHOW) PETER PAN…` (07/08, o caso da 224), 1265 (01/09), 1275 (10/09, o movido de mês da
  303) e 1244 `(R&I) GABBY + PANDY + GATUNO` (17/09, o da recontagem). Os 730 de 24/07 são um
  apagão em massa de um dia só (fora deste item).
- `event_cancelled`, `sumiu_do_google` e `google_return_failed`: zero linhas (as duas últimas
  nasceram com a 303, que o espelho ainda não rodou em ciclo).

**Quem seria avisado e quem pediria.** Usuários ativos com acesso, por papel:

```sql
SELECT r.name, count(DISTINCT u.id) AS n
  FROM users u JOIN user_roles ur ON ur.user_id=u.id JOIN roles r ON r.id=ur.role_id
 WHERE u.is_active AND u.has_access AND r.name IN ('SUPERADMIN','COMERCIAL','FINANCEIRO')
 GROUP BY 1;
-- COMERCIAL 3 · SUPERADMIN 3 · FINANCEIRO 0
```

Três pessoas pedem (COMERCIAL), três decidem (SUPERADMIN); **não há usuário FINANCEIRO ativo
com acesso** no espelho — o papel existe no RBAC, mas hoje não tem gente. Isso pesa na Q3
(quem mais é avisado).

**O sino hoje** — para dimensionar o ruído de um kind novo:

```sql
SELECT kind, severity, count(*) AS n, count(read_at) AS lidas FROM notifications GROUP BY 1,2;
-- avaliacao.recebida info 44 (9 lidas) · form_response.nova info 217 (176 lidas) · recado_nfc.novo info 4 (2 lidas)
```

Nenhuma linha de `evento.sumiu_google` ainda (idem). Um pedido de cancelamento é evento raro —
a produção teve 5 saídas pelo Google em 7 semanas —, então o kind novo não muda a escala do sino.

**Quantos eventos podem receber um pedido.** Futuros, não cancelados, fora ENSAIO:

```sql
SELECT count(*) AS futuros,
       count(*) FILTER (WHERE coalesce(sale_value,0)>0) AS com_venda,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM event_payments p WHERE p.event_id=e.id)) AS com_comprovante,
       count(*) FILTER (WHERE coalesce(sale_value,0)>0
                        OR EXISTS (SELECT 1 FROM event_payments p WHERE p.event_id=e.id)) AS com_dinheiro
  FROM calendar_events e
 WHERE e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL AND e.event_type <> 'ENSAIO';
-- 96 | 82 | 59 | 82
```

82 dos 96 eventos futuros têm dinheiro: para quase todo evento, "cancelar" é o caminho da 224
(e não "excluir"), e é por isso que o pedido do Comercial precisa chamar-se cancelamento.

## 4. Desenho proposto

**Resposta à questão central.** Este item tem corpo próprio, mas pequeno: ele **não cancela nada**.
Cancelar — devolução, retido, comissão, BV, imposto — é da 1b, e o "aprovar" deste item é
exatamente o botão da 1b ("Cancelar e devolver o dinheiro") aberto a partir de um pedido. O que
este item entrega é a **porta e o aviso**: o Comercial pede o cancelamento pelo sistema, com
motivo, o alcance numa venda de vários dias (P17) e a devolução combinada com a cliente (Q2 =
B); o Superadmin recebe o aviso no sino (Q3 = A), vê o pedido na faixa vermelha do topo (Q1 = B),
na tela do evento e na fila, e decide: cancela (1b), recusa (com retorno a quem pediu) ou exclui
(evento vazio). Ninguém mais fecha o pedido — nem quem pediu (Q5 = D). A 224 é reaproveitada
inteira — colunas, endpoints, fila, banner —, trocando o verbo ("exclusão" → "cancelamento") e
ligando o que faltava: o aviso. Por isso **sobe depois da 1b** (seção 9): subir antes faria o
pedido do Comercial desaguar no `cancelar_evento` de regra velha, que a D35 recusa.

### Backend (`app/calendar/cancel_ops.py`, `app/notificacoes/notificacoes_ops.py`, `app/api/agenda_write.py`)

**Reusar.**

- As três colunas `deletion_requested_*` (`app/models.py:301-305`) continuam sendo o pedido
  pendente; `has_pending_deletion_request` (`:409-412`), `situacao` (`:425-438`, valor
  `exclusao_solicitada` mantido como contrato — só o rótulo muda) e `situacao_desde` ficam.
- `emitir()` (`notificacoes_ops.py:111-195`): regime A, dedupe por `(user_id, dedupe_key)`,
  `destinatarios` explícitos quando o aviso é para uma pessoa (o autor do pedido). O molde do
  produtor é `notificar_evento_sumiu_google` (`:309-340`) para o texto com venda/recebido/
  escalados, e `notificar_convite_recusado` (`:252-276`) para `urgent` só quando o evento é em
  ≤ 7 dias (`ANTECEDENCIA_URGENTE_DIAS`).
- `marcar_lidas_por_entidade("calendar_event", id, kind)` (`:412`) na decisão, como a 303 faz na
  desmarca (`sumico_ops.py:285-287`); `apagar_por_entidade` já roda em toda exclusão
  (`routes.py:353`) — o pedido de um evento vazio excluído some do sino sem código novo.
- `preso_ao_evento` (`sumico_ops.py:175-204`) para o retrato que vai no corpo do aviso (venda,
  recebido, comprovantes, contrato, escalados sem o técnico automático, grupo) — a mesma régua
  que a faixa e o aviso da 303 usam; `cancel_ops` o chama por import tardio (o `sumico_ops`
  importa `cancel_ops.total_recebido`, e o import de topo fecharia o ciclo).
- `_log_sync` (`routes.py:375`) para a auditoria que hoje falta ao pedido e à recusa.
- RBAC como está: `_can_request_delete()` (`agenda_write.py:92-96`) pede; `_can_delete()`
  (`:85-89`) decide — e é o único que fecha o pedido (Q5 = D); a ordem 404 → 403 → validação dos
  vizinhos. *(13/10, Q1 = B e Q6 = C.)* Dois gates de **leitura** que já existem: a faixa usa
  `_ve_faixa_sumidos()` (`app/api/agenda.py:148-151`, Superadmin ou Comercial pelo papel efetivo)
  e o motivo e o autor do pedido no detalhe usam a flag `show_comercial` (`agenda_read.py:172`:
  Comercial, Financeiro ou Superadmin, pelo papel efetivo) — exatamente o trio da Q6 = C. Nenhum
  gate novo.

**O núcleo, função a função (`cancel_ops.py`).**

- `solicitar_cancelamento(event, *, motivo, alcance, devolucao, actor)` substitui
  `solicitar_exclusao` (`:212-231`). Regras: motivo obrigatório (400 `fields.motivo`, como
  hoje); evento cancelado → recusa (como hoje); **pedido já pendente → recusa com `codigo: "pedido_pendente"`** (hoje o
  segundo pedido sobrescreve o primeiro em silêncio); evento **marcado** (303) → **aceito** — é o
  Comercial dizendo ao Superadmin "não devolva, cancele" (D18: "o Superadmin é avisado e decide");
  a marca, a faixa e o aviso do sumiço não mudam (invariante 15; verify da 303, cenário 12).
  *(Respostas de 06/10.)* Duas recusas novas, porque pedem o que o cancelar não pode dar:
  **ENSAIO** → 409 `codigo: "ensaio"` ("O ensaio segue o show: cancelar o show cancela o ensaio
  junto. Para desmarcar só o ensaio, fale com a equipe de Ensaio ou o Casting") — premissa P27,
  apoiada na 1c-Q3 = C e na recusa de ENSAIO do cancelar da 1b (a resposta do dono diz o que
  acontece com o ensaio quando o show cai; não proíbe o pedido em ensaio); **evento com cachê já
  pago ao elenco** → 409 `codigo: "cache_pago"`, com a mesma checagem e a mesma frase do cancelar
  da 1b (`cache_pago_do_evento`, uma régua só, no núcleo da 1b, importada aqui — nunca uma segunda
  conta de "cachê pago"; como no cancelar da 1b, ela olha cada dia que o pedido alcança — todos os
  dias vivos no pedido de todos os dias, só o próprio dia no pedido de um dia) — 1b-Q4 = B, P26.
  Ordem: 404 → 403 →
  400 `fields.motivo` → 400 `fields.alcance` → 409 `cancelado` → 409 `ensaio` → 409 `cache_pago`
  → claim (409 `pedido_pendente`); nenhuma recusa grava coluna, histórico ou aviso. **Grupo
  comercial** (1b-Q1 = C e, na segunda rodada, 1b-Q5 = B — P17): o pedido continua sendo do evento
  em que foi feito, e o **alcance é gravado** com ele, numa coluna curta nova,
  `deletion_request_scope` (`venda` | `dia`), ao lado das três da 224: num satélite, sempre `dia`;
  num evento sem grupo, `venda`; no principal com algum dia vivo, `alcance` é obrigatório no corpo
  (400 `fields.alcance` se faltar ou vier fora do vocabulário) — `venda` = todos os dias (o
  cancelar do principal da 1b), `dia` = só o 1º (a 1b o cancela e passa a venda para o próximo dia
  que fica). *(Costura de 06/10)* No corpo do cancelar da 1b a mesma escolha se chama
  `alcance: "todos" | "so_este_dia"` e só existe no principal com outro dia vivo: `venda` no
  principal agrupado = `"todos"`, `dia` no principal = `"so_este_dia"`; no satélite e no evento sem
  grupo o corpo não leva `alcance`. A tela de cancelar não copia o pedido para o corpo: abre sem o
  alcance marcado, com o pedido ao lado (P17); o plan das duas pode unificar o nome. Gravado, e não
  lido do grupo na hora de mostrar como o desenho de 06/10 fazia: o 1º
  dia muda quando é cancelado sozinho, e um pedido `dia` feito no dia seguinte viraria "a venda
  inteira" na troca. Alcance nulo (pedido de antes do deploy; zero hoje, P21) é lido pela posição.
  Grava as três colunas, o alcance e a devolução combinada (Q2 = B), `EventLog` com o default UTC
  do modelo (quita a parte do pedido da dívida 76), `_log_sync("cancel_requested", …)`, e **na
  mesma transação** `notificar_pedido_cancelamento(event, actor=…, preso=…)`; commita. O alcance
  e a devolução são zerados com as três colunas nas duas saídas que gravam (recusar e o fecho do
  cancelar) e somem com a linha no excluir — três saídas, todas do Superadmin (Q5 = D).
- `recusar_pedido(event, *, actor, motivo)` substitui `recusar_solicitacao` (`:234-251`): zera
  as colunas, `EventLog`, `_log_sync("cancel_request_refused", …)`, marca lidos os avisos do
  pedido e emite `notificar_pedido_decidido(event, autor_do_pedido, decisao="recusado", motivo)`.
  *(13/10, Q5 = D.)* É o único verbo que fecha um pedido sem cancelar nem excluir, e é só do
  Superadmin: **não existe** `retirar_pedido`. Se a cliente voltar atrás, quem pediu avisa o
  Superadmin por fora, e ele recusa — o motivo da recusa ("a cliente desistiu de cancelar") volta a
  quem pediu no `pedido_decidido`.
- `cancelar_evento` **é da 1b**; este item acrescenta nela três linhas, depois que a 1b estiver
  na `main`: se havia pedido, marcar lidos os avisos do pedido e emitir `pedido_decidido`
  (`decisao="cancelado"`) ao autor. A limpeza das colunas do pedido já existe (`:314-316`).
  *(06/10, 1b-Q1 = C.)* Cancelar o principal cancela os outros dias juntos: o fecho do pedido
  (zerar as colunas, marcar lidos os avisos, responder ao autor) vira **uma função deste item**,
  chamada pela 1b em **cada** dia que o laço cancela — senão sobra pedido pendente, com aviso não
  lido, em dia já cancelado. Cancelar um dia sozinho fecha só o pedido daquele dia; o pedido do
  principal (a venda inteira) continua pendente até o Superadmin cancelar o principal ou recusar.
  O ensaio que a 1b cancela junto com o show (1c-Q3 = C) não tem pedido a fechar (P27).
  *(Segunda rodada, 1b-Q5 = B.)* O 1º dia cancelado sozinho — a 1b passa a venda ao próximo dia
  que fica — também passa pelo fecho, no antigo 1º dia: fecha o pedido feito nele, qualquer que
  seja o alcance (se era "todos os dias", a resposta diz que só o 1º caiu e para onde foi a venda,
  P17, P30); os pedidos dos outros dias seguem pendentes com o alcance gravado, inclusive o do dia
  que vira o 1º. Para a resposta dizer para onde foi a venda, o ponto de extensão da 1b entrega ao
  fecho, além do dia cancelado, o dia que passou a guardar a venda.
- Excluir (evento vazio com pedido): a limpeza já existe — `_delete_event` apaga os avisos do
  evento (`routes.py:353`) e a linha some com o pedido; falta só a resposta ao autor (P18, nota
  abaixo). *(Conferência de 02/10: nesse caminho **o autor
  não recebe `pedido_decidido`** — um aviso com `entidade=("calendar_event", id)` emitido antes
  seria apagado pelo mesmo `apagar_por_entidade`, e emitido depois ficaria com link morto. Se
  "quem pediu fica sabendo" valer também para a exclusão, o aviso precisa nascer sem `entidade`
  e sem `link_path`; fica para o revisor de negócio dizer se é premissa ou dúvida. Vale igual para
  a rota Jinja `POST /events/<id>/delete`, que exclui sem `pode_excluir`.)* *(Revisão de negócio,
  02/10: é **premissa** — P18. A exclusão pelo sistema emite `pedido_decidido` com
  `decisao="excluido"`, sem entidade e sem link, depois de `_delete_event`; o sync e a rota Jinja
  não emitem.)*
- **Contrato de erro de hoje, que o desenho muda** *(acrescentado na conferência)*: o `POST`
  devolve **400 com `fields.motivo`** também para "Este evento já está cancelado"
  (`agenda_write.py:640-641` captura todo `CancelValidationError`), e o `DELETE` sem pedido
  devolve **400** (`:660-661`). Os 409 `cancelado`, `pedido_pendente` e `sem_pedido` da tabela
  abaixo são contrato novo: pedem exceção própria (molde `EventoMarcadoError`, `:47-62`,
  capturada antes da genérica, como em `:581-584`). E a ordem importa: **motivo vazio (400) antes
  de pedido pendente (409)** — o `scripts/db/verify_cancelamento_evento.py:135-140` pede duas
  vezes no mesmo evento e espera 400 na segunda, de motivo em branco.
- **Limites do `emitir`** *(acrescentado na conferência)*: título cortado em 200 e corpo em 500
  caracteres (`notificacoes_ops.py:180-181`), e o aviso `info` aparece numa linha só no painel
  (`NotificacaoItem.tsx:28-30`) — o motivo da recusa cabe melhor no corpo do que no título.
- **Concorrência** *(crítica de completude, 02/10)*: hoje o `POST` lê o evento sem trava
  (`agenda_write.py:629`) e o núcleo testa e grava em Python (`cancel_ops.py:217-223`) — dois
  Comerciais pedindo ao mesmo tempo passam os dois pelo teste, o segundo sobrescreve o primeiro e
  cada Superadmin recebe **dois** avisos (a chave leva o carimbo, e os carimbos diferem). O 409
  `pedido_pendente` só é verdade com o **claim por `UPDATE` condicional**, molde de
  `sumico_ops.marcar` (`:222-234`): `UPDATE … WHERE id = :id AND deletion_requested_at IS NULL AND
  cancelled_at IS NULL`; quem não pega a linha devolve 409 e não escreve aviso nem histórico. O
  mesmo vale para fechar o pedido — recusar e o cancelar da 1b (Q5 = D: só o Superadmin fecha, mas
  são três Superadmins, e dois podem decidir ao mesmo tempo): `UPDATE … WHERE
  deletion_requested_at = :carimbo_lido`; quem perde devolve 409 `sem_pedido` e **não** emite
  `pedido_decidido` (senão o autor recebe duas respostas — "recusado" e "cancelado" — de um pedido
  só).
- **Autor do pedido** *(crítica de completude, 02/10)*: recusar, cancelar (`:314-316`) e excluir
  zeram ou apagam `deletion_requested_by_id` — o destinatário do `pedido_decidido` é lido **antes**
  de zerar. Autor nulo (coluna aceita nulo, `models.py:304`) ou usuário que perdeu o acesso: a
  decisão segue e o aviso simplesmente não sai — `emitir` com `destinatarios` explícitos não
  filtra ativo/acesso (`notificacoes_ops.py:152-157`), o produtor filtra.
- **O `DELETE` é só recusa** *(13/10, Q5 = D — substitui a regra "um `DELETE`, dois sentidos" da
  crítica de 02/10, que separava recusa de retirada)*: o gate é `_can_delete()` pelo papel **real**
  (`agenda_write.py:85-89`), como hoje (`:645-662`). Superadmin → recusa, mesmo sendo o autor e
  mesmo em "Ver como: Comercial"; qualquer outro — inclusive o autor do pedido — → **403**, nada
  gravado, nenhum aviso lido nem emitido. Não há ramo de autor no endpoint.
- **Devolução combinada (Q2 = B)** *(crítica de completude, 02/10)*: validação no núcleo, com
  os nomes de campo que a 1b usa no cancelar (`fields.devolucao_modo`, `devolucao_valor`,
  `devolucao_nome`, `devolucao_pix`): `modo` fora de tudo/parte/nada → 400; `parte` sem valor > 0
  → 400; valor é `Decimal` em texto, nunca float; nome ≤ 200 e PIX ≤ 120 (os limites de
  `supplier_name`/`supplier_pix`, `models.py:1093-1094`). O que é obrigatório é a P23 (13/10,
  Q2 = B, "Informação completa": em Tudo e Parte, nome e PIX em branco → 400
  `fields.devolucao_nome`/`fields.devolucao_pix`; no pedido de um dia só, também o novo valor da
  venda, abaixo). Nome e PIX
  **não entram** em `EventLog`, `AuditLog` nem no sino (só modo e valor) — o histórico não se
  apaga, a coluna sim: ela é zerada junto com as três colunas do pedido nas **três** saídas
  (recusar, cancelar — a linha entra em `cancelar_evento` ao lado de `:314-316` — e excluir, onde
  some com a linha; não há retirada, Q5 = D). *(Conferência das respostas de 06/10.)* No pedido de
  **um dia só** (satélite — e, desde a segunda rodada, também o 1º dia com alcance `dia`, 1b-Q5 =
  B), a 1b-Q1 = C diz que "a venda diminui": o cancelar de um dia da 1b pede o novo
  valor da venda e não aceita "Tudo" (devolver tudo é cancelar a venda). O pedido nesse dia segue a
  mesma régua — `modo` só parte/nada e o novo valor da venda combinado com a cliente
  (`devolucao_venda_nova`, o nome que a 1b usa no corte de um dia, `venda_nova`; **obrigatório**,
  como nome e PIX — P23, Q2 = B: a opção escolhida inclui "num dia só de uma venda de vários dias,
  também o novo valor da venda"; faltando → 400 `fields.devolucao_venda_nova`). *(13/10, Q2 = B.)*
  Nome e PIX entram no pedido em qualquer modo que devolve (Tudo ou Parte), obrigatórios, como no
  diálogo da 1b; em "Nada" não são gravados (não há a quem devolver, e o diálogo nem os mostra).
- **Tipos de evento que o desenho não citava** *(crítica de completude, 02/10)*: o servidor não
  olha o tipo (`cancel_ops.py:212-231`) e o item do menu aparece em todo evento não cancelado
  (`EventHeader.tsx:348-368`). No espelho, futuros: 17 ensaios, 2 satélites e 1 principal de grupo;
  82 de 113 nasceram na plataforma e 31 vieram do Google. Fica assim (P22, ajustada em 06/10):
  **evento que veio do Google** e **evento passado** — aceitos, sem regra própria (o passado com
  cachê pago cai na recusa abaixo); **principal de grupo** — aceito, com o alcance escolhido no
  diálogo (segunda rodada, 1b-Q5 = B — P17): o corpo do aviso diz "venda de N dias — pedido para
  todos os dias" ou "1º dia de N da venda — só este dia; a venda passa para o próximo dia que
  fica";
  **satélite** — aceito, e vale só para aquele dia (1b-Q1 = C: o dia se cancela sozinho, com
  devolução de parte): o corpo diz "dia D de N da venda — só este dia" no lugar de "venda R$ 0,00"
  (o "parte de grupo comercial" do sumiço, `notificacoes_ops.py:320-323`, não basta mais — não diz
  o alcance); o aviso conta N e D no servidor, pelo principal e seus satélites; a tela lê o bloco
  `group` do detalhe (`_group_block`, `agenda_read.py:592-632`), que dá N no principal
  (`satellites`) mas manda `satellites: []` no satélite — ali o diálogo diz só "o pedido vale só
  para este dia", ou o bloco ganha N e D (decide o plan; é chave opcional nova);
  **venda virtual** — aceito, quem trata o estorno é o cancelar da 1b; **ENSAIO** — **recusado**
  (409 `ensaio`, premissa P27: segue o show, que a 1b cancela com o ensaio junto — 1c-Q3 = C);
  **evento com cachê já pago ao elenco** — **recusado** (409 `cache_pago`, P26: não se cancela —
  1b-Q4 = B; no espelho são 215, todos passados, nenhum futuro). Pagamento programado/recorrente (110/121) é
  gasto da empresa, não do evento: o pedido não o lê (P19).
- **A faixa vermelha conta os pedidos** *(13/10, Q1 = B, para Comercial e Superadmin — substitui
  o bullet "Q1 = D não está desenhada" da crítica de 02/10: não há lembrete periódico)*: uma função
  nova ao lado de `faixa_sumidos` (`app/calendar/sumico_ops.py:533-571`), no mesmo molde — total
  exato dos pedidos pendentes (`deletion_requested_at IS NOT NULL AND cancelled_at IS NULL`) e
  até 100 itens `{id, title, start_at}` por urgência (futuros por data, depois passados, sem data
  por último), **sem dinheiro, sem motivo e sem autor**. O endpoint `GET
  /api/events/sumidos-google` (`app/api/agenda.py:154-166`) ganha a chave opcional `pedidos:
  {total, items}` ao lado das que existem, com o **mesmo** gate `_ve_faixa_sumidos()`
  (`:148-151`, Superadmin ou Comercial pelo papel efetivo): quem não vê continua recebendo
  `pode_ver: false`, sem tocar no banco, e o Financeiro não vê a faixa (o dono disse "apenas para
  comercial e superadmin"). Vale **sempre** que houver pedido pendente, perto da data ou não (é a
  B, não a C). As chaves de hoje (`total`, `items`) continuam sendo só do sumiço — nenhum
  consumidor muda de sentido.

**O sino (`notificacoes_ops.py`).** Dois kinds novos no catálogo (`:54-58`, `:62-71`):

| kind | destinatários | severity | título / corpo | dedupe_key |
|---|---|---|---|---|
| `evento.pedido_cancelamento` | só SUPERADMIN (Q3 = A; nem os outros Comerciais, nem o Financeiro) | `urgent` se o evento é em ≤ 7 dias, senão `info` | "Pedido de cancelamento — <título>" / "<dd/mm/aaaa> · venda R$ … · recebido R$ … · N escalados · pedido por <nome> · <motivo>" | `<kind>:<event_id>:<requested_at>` (um por pedido; pedido novo depois de recusa = aviso novo) |
| `evento.pedido_decidido` | **só o autor do pedido** (`destinatarios=[autor]`; o catálogo lista COMERCIAL e SUPERADMIN como teto) | `info` | "Pedido recusado — <título>: <motivo>", "Evento cancelado — <título> (dd/mm)" ou "Evento excluído — <título>" (P18); num dia só, "Dia dd/mm cancelado — <título>: a venda segue nos outros dias" ou, no 1º dia, "…: a venda passou para o dia dd/mm" (P30) | `<kind>:<event_id>:<decided_at>` |

`link_path=/events/<id>`, `entidade=("calendar_event", id)` nos dois (menos no "excluído", que
nasce sem entidade e sem link — P18; e no "cancelado", só se a 1c fechar a tela do cancelado a
quem pediu — P30) — é o que deixa
`marcar_lidas_por_entidade` e `apagar_por_entidade` funcionarem sem código novo. Como no sumiço,
texto e link vêm prontos do servidor; o front só escolhe o ícone. *(06/10 e segunda rodada.)* Em
venda de vários dias o corpo do pedido leva o alcance gravado ("venda de N dias — pedido para
todos os dias"; "dia D de N da venda — só este dia", com "a venda passa para o próximo dia que
fica" quando D = 1); quando a 1b cancela os dias juntos, cada pedido fechado gera o seu
`pedido_decidido` ao seu autor (um por pedido, nunca um por dia sem pedido). O aviso que o
cancelamento manda à equipe de Ensaio (1b-Q11 = B) é outro kind, da 1b; os dois podem nascer na
mesma transação do cancelar, e um não substitui o outro. *(13/10, Q6 = C.)* O corpo do
`pedido_cancelamento` leva o motivo e o nome de quem pediu e só vai a Superadmins (Q3 = A) — dentro
do trio da Q6; o `pedido_decidido` vai só ao autor, que é Comercial ou Superadmin. Nenhum dos dois
kinds chega a quem a Q6 deixou de fora.

**Endpoints (`agenda_write.py`).** RBAC em função no início da view (Princípio XIII).

| Endpoint | Corpo | Quem pode | Resposta | Recusas |
|---|---|---|---|---|
| `POST /api/events/<id>/pedido-cancelamento` | `{motivo: str, alcance?: "venda"\|"dia", devolucao: {modo: "tudo"\|"parte"\|"nada", valor?: string, nome?: str, pix?: str, venda_nova?: string}}` (`alcance` obrigatório só no principal com dia vivo — segunda rodada, P17; `devolucao.modo` obrigatório — Q2 = B, P23; valores em texto decimal; `venda_nova` só no pedido de um dia só; obrigatórios também, pela Q2 = B ("Informação completa"), `nome` e `pix` em Tudo e Parte e `venda_nova` no pedido de um dia só — P23) | `_can_request_delete()` (COMERCIAL, SUPERADMIN) | 200 com o **detalhe do evento** (`serialize_event_detail`, como o devolver-ao-google — hoje é `{ok}` e a tela refaz o GET) | 404 inexistente; 403 outros papéis; 400 `fields.motivo`; 400 `fields.alcance`; 400 `fields.devolucao_*`; 409 `codigo: "cancelado"`; 409 `codigo: "ensaio"` (P27); 409 `codigo: "cache_pago"` (P26, frase da 1b); 409 `codigo: "pedido_pendente"` |
| `DELETE /api/events/<id>/pedido-cancelamento` | `{motivo?: str}` | só `_can_delete()` (SUPERADMIN, papel real), e é sempre **recusa** — Q5 = D: quem pediu não desiste sozinho | 200 com o detalhe | 404; 403 todo outro papel, **inclusive o autor do pedido**; 409 `codigo: "sem_pedido"` |
| `POST`/`DELETE /api/events/<id>/solicitar-exclusao` | — | — | **alias** das duas rotas acima por um deploy (o bundle velho e o `verify_303.py` cenário 12 chamam este caminho); remoção registrada no `docs/05`. *(13/10, Q2 = B)* O alias aceita o corpo velho, só `{motivo}`: sem `devolucao`, o pedido é gravado com a coluna nula ("sem devolução informada", como o pedido de antes do deploy) — exigir o modo aqui quebraria o bundle velho e os três chamadores do cenário 19 | — |
| `GET /api/events/cancelamentos` | — | `_can_delete()`; o FINANCEIRO entra na leitura pela 1b (o gate) e pela 1c (a tela) — na 1c ele lê `pendentes` também (premissa 19 de lá; deixou de ser a Q3 dela em 02/10) | `pendentes[]` ganha `requested_by_id`, `alcance` (segunda rodada) e `devolucao` (Q2 = B; nome e PIX pela régua da P20); o resto igual | 403 |
| `GET /api/events/sumidos-google` (faixa, `app/api/agenda.py:154-166`) | — | o gate de hoje, `_ve_faixa_sumidos()` (Superadmin ou Comercial, papel efetivo) — Q1 = B | chave opcional nova `pedidos: {total, items[{id, title, start_at}]}`, sem dinheiro, motivo nem autor; quem não vê segue com `pode_ver: false` | nunca 403 (padrão da 303) |
| `GET /api/events/<id>` (detalhe) | — | — | `event.deletion_request` ganha `requested_by_id: int`, `alcance?: "venda" \| "dia"` (segunda rodada; ausente = pedido de antes do deploy, lido pela posição) e `devolucao?` (opcionais; o TS nasce opcional e a tela trata ausência como "sem devolução informada"). *(13/10, Q6 = C)* `reason`, `requested_by` e `requested_by_id` só saem com `show_comercial` (Comercial, Financeiro, Superadmin, papel efetivo); para os outros o bloco vem com `requested_at` e `alcance`, sem os três — e sem `devolucao` (P20). *(06/10)* Chave opcional nova `pedido_bloqueado?: {codigo: "ensaio" \| "cache_pago", frase}` — a mesma recusa do `POST`, para o menu mostrar o item desabilitado com a frase (o front não decide por tipo nem por cachê, só pela chave) | — |
| `GET /api/events/<id>/impacto-exclusao` | — | sem mudança (só Superadmin) | — | — |

O pedido **não chama o Google** em nenhum caminho (nem o sync muda: o pedido pendente não é
"marca", e `limpar_mes` não o lê). Nada de e-mail: é o sino (D1).

*(Crítica de completude, 02/10.)* **Quem lê o pedido no detalhe** — o bloco `deletion_request` sai
hoje sem gate (`agenda_read.py:731-739`) para todo `User` logado, inclusive
REVENDEDOR_EDUCAMANTO, que alcança `/api/events/*` (`app/__init__.py:55`; 2 ativos no espelho).
*(13/10, Q6 = C — "só quem trata o cancelamento".)* O corte é **no servidor**, não na tela: em
`serialize_event_detail`, `reason`, `requested_by` e `requested_by_id` só entram no bloco com
`flags["show_comercial"]` (`agenda_read.py:172` — Comercial, Financeiro ou Superadmin, papel
**efetivo**: o Superadmin em "Ver como: Casting" também não lê). Para Casting, Figurino, Ensaio,
Artista 3D, Marketing e o revendedor o bloco continua vindo, com `requested_at` e `alcance`, para o
banner dizer "Cancelamento pedido — aguardando o Superadmin" e para quem prepara o evento saber
quais dias estão em dúvida; os três campos viram opcionais no tipo TS (`lib/agenda.ts:317-321`) e
o banner trata a ausência. Os outros lugares onde o motivo aparece já ficam dentro do trio: o
histórico do evento, onde vai o `EventLog` "Pediu o cancelamento…: <motivo>", só sai para o
Superadmin (`agenda_read.py:777-778`); o aviso do pedido só vai a Superadmins (Q3 = A); a fila é do
Superadmin (e do Financeiro, pela 1c); a faixa e o resumo da agenda não levam motivo. O motivo do
**pedido** não vira o motivo do **cancelamento** (a tela de cancelar da 1b vem vazia, D27): o
`cancellation_reason` do cancelado é escrito pelo Superadmin e a visibilidade dele é da 1b/1c
(recado na seção 11) — *(13/10, quarta rodada)* fechada pela **1c-Q9 = A** com a mesma régua
do pedido (`show_comercial`): o corte do motivo do cancelamento é construído na 1c, não aqui.
Trava de ambiente (constituição XIV): este item não cria **nenhuma** escrita externa — nem
e-mail, nem Google —, então não há trava nova a escrever. Atenção ao que ele **exercita** no
verify: cancelar (cenário 10) e excluir (cenário 11) apagam no Google sem trava de ambiente
(`_suppress_calendar_event_writes` cobre só o devolver da 303, `CLAUDE.md` §4) — os dois só rodam
com o `GoogleFalso` instalado, nunca contra o calendário real.

**Migration.** *(Reescrita na segunda rodada de 06/10 — a 1b-Q5 = B pôs o alcance no pedido — e
fechada em 13/10 pelas Q2 = B e Q5 = D.)* **Uma**, escrita à mão (nunca autogenerate — dívida
23), ao lado das três colunas da 224, mesmo padrão da `b8e4d27a91f5`, com **duas** colunas
nullable em `calendar_events`: `deletion_request_scope` (`String(10)`, `venda` | `dia`; nula = sem
pedido, ou pedido de antes do deploy, lido pela posição no grupo) e `deletion_request_refund`
(texto com JSON `{modo, valor, nome, pix, venda_nova}` — Q2 = B; `venda_nova` só no pedido de um
dia só). A Q5 = D **não** acrescenta nada: sem retirada, não há autor nem hora de desistência a
guardar, e as duas colunas são zeradas junto com as três da 224 nas duas saídas que gravam
(recusar e o fecho do cancelar da 1b) e somem com a linha no excluir. A decisão (recusa) continua
vivendo no `EventLog` e no aviso, não em coluna. *(Conferido com a 1b e a 1c, 13/10.)* A tela de
cancelar da 1b continua vindo **vazia** (D27): ela lê a devolução do pedido do detalhe
(`deletion_request.devolucao`, inteira para o Superadmin, P20) e a mostra **ao lado**, só leitura,
sem botão de copiar para os campos — o Superadmin escolhe e digita de propósito (P32). Depois do
cancelamento, a coluna está nula: o que vale na tela do cancelado é a devolução que o Superadmin
decidiu (1b), que pela 1c-Q7 continua editável como dado de venda — por quem a **1c-Q8**, aberta,
disser (até lá, só o Superadmin, D36; *costura de 13/10*); a combinada do pedido não volta
a aparecer (fica modo e valor no histórico do evento), e o cancelado não recebe pedido novo (409
`cancelado`).

*(Crítica de completude, 02/10.)* O que faltava dizer da migration: **tipo** — `app/models.py` não
tem nenhuma coluna `db.JSON`; o padrão da casa é `db.Text` com JSON dentro (`pieces`/`tags`,
`:479-480`; `snapshot`, `:1514`) e leitura tolerante a JSON corrompido — a coluna da devolução
nasce assim, com o valor como texto decimal. **Nome provisório**:
`<rev>_pedido_cancelamento_alcance_devolucao.py` *(13/10; era `…_alcance` na segunda rodada e
`…_devolucao` antes)*. **Reversível**: `downgrade` = `drop_column` das duas colunas (perde o
alcance e a devolução combinada de pedidos pendentes, inclusive nome e PIX — nunca dinheiro). **Dados existentes**: nenhum backfill (zero
pedidos; as colunas nascem nulas — alcance nulo é lido pela posição, devolução nula é "sem
devolução informada") e nenhum script no Shell do Render. **Head de hoje**:
`a7c3e91f4d28` (303); o `down_revision` real só se sabe depois da 1b (duas tabelas; a 1c não tem
migration) — e de qualquer outro item com migration que suba antes (a ordem é do dono,
`ENCAVALAMENTO.md`).
`docs/01` §2.2 e §2.11 entram na lista de docs.

### Frontend interno (`frontend/apps/internal/src`)

- `components/EventDetail/EventHeader.tsx` — item do menu "🗑 Solicitar cancelamento" (hoje
  `:357-366`, "Solicitar exclusão"), `title` honesto: "Pede ao Superadmin que cancele este
  evento — ele recebe o aviso no sino"; desabilitado com pedido pendente ("Pedido de <nome>
  aguardando o Superadmin") e, desde as respostas de 06/10, quando o detalhe traz
  `pedido_bloqueado` (ENSAIO ou cachê pago), com a frase do servidor no `title` — o molde é o
  `MOTIVO_SO_DEVOLVER` do evento marcado (`:353-354`). Banner (hoje `:425-459`): "Cancelamento
  pedido — aguardando o Superadmin", data e o alcance gravado (06/10 e segunda rodada: "para todos
  os N dias" ou "só este dia", também no 1º dia) para todo papel interno; motivo e autor só quando
  o servidor os manda (Q6 = C: Comercial, Financeiro, Superadmin — a tela não decide por papel, só
  pela presença dos campos); a devolução combinada (Q2 = B) pela régua da P20 (modo e valor a quem
  vê a venda; nome e PIX a Superadmin, Financeiro e quem pediu). Para o Superadmin, "Cancelar e
  devolver o dinheiro" (o diálogo da 1b, que substitui o `ExcluirEventoDialog` de hoje e abre
  **vazio** — sem o alcance e sem a devolução marcados, D27 — com o que o Comercial pediu ao lado,
  só leitura, P17 e P32) e "Recusar
  pedido" (abre `ConfirmDialog` com motivo opcional — hoje `:446-455` dispara no clique, sem
  confirmação: um clique errado some com o pedido; o `ConfirmDialog` não tem campo de texto, ver
  P6). *(13/10, Q5 = D.)* Para o autor, **nenhum** botão: o banner dele diz "Se a cliente voltar
  atrás, avise o Superadmin — só ele fecha o pedido". Em evento
  marcado, o banner do pedido continua abaixo do do sumiço (`:423`), e o botão de cancelar é o
  do quadro da 1b.
- `components/EventDetail/PedirCancelamentoDialog.tsx` (renomeado de `SolicitarExclusaoDialog`):
  motivo em `textarea` (hoje `Input` de uma linha, `:71-76`); um bloco "o que está em jogo" com
  venda, recebido e escalados lidos do `data` que a tela já tem para o Comercial
  (`flags.show_comercial`: `data.venda.sale_value`, `data.pagamentos.received_total` e
  `data.elenco`, `app/api/agenda_read.py:962-968`, `:1045`, `:843` — **não** o `QuadroEmJogo` da
  303 como está, que lê `kpi`, bloco de `show_financeiro`, `:1080-1083`) — **sem** abrir
  `impacto-exclusao`. *(Revisão de negócio, 02/10: "escalados" aqui é o mesmo número do aviso —
  sem a vaga automática do técnico de som em SHOW, que o dono decidiu em 30/09 que **nunca** conta
  como escalado. `data.elenco` traz todas as vagas, inclusive essa, `agenda_read.py:843`; contar
  nele daria N+1 no diálogo e N no sino. O número vem do servidor pela régua de
  `preso_ao_evento`, ou a tela desconta pela mesma regra — decide o plan; o que não pode é
  divergir.)* Os campos da devolução (Q2 = B): Tudo / Parte / Nada sem nenhum marcado (como no
  diálogo da 1b), valor só em Parte, nome e PIX de quem recebe em Tudo e Parte, e, no pedido de um
  dia só, o novo valor da venda — todos obrigatórios onde aparecem (Q2 = B, "Informação completa";
  P23): o botão de pedir só se habilita com eles preenchidos. Texto honesto: "O
  Superadmin recebe o aviso no sino e decide. Até lá o evento continua valendo em venda, comissão e
  Planilha. Depois de enviado, só o Superadmin fecha o pedido" (Q5 = D). *(Respostas de 06/10, refeitas na segunda rodada.)* O **alcance**
  em venda de vários dias, pelo bloco `group` (`agenda_read.py:592-632`): no principal, uma
  **escolha sem opção marcada** — o botão de pedir só se habilita depois dela — entre "Todos os N
  dias da venda" e "Só este dia — a venda passa para o dia dd/mm" (N e o dia seguinte contam só
  dias vivos: o bloco dá `start_at` de cada satélite, em ordem, `:615-622`, mas hoje não diz se o
  dia foi cancelado; *(costura de 06/10 — dizia "a tela pula o cancelado pela `situacao` que a 1c
  acrescenta a cada satélite": a 1c não acrescenta mais nada ali)* com a 1c no ar, o principal
  **vivo** já não traz o dia cancelado em `satellites[]` (1c, premissa 22 e Backend 9) e N e o
  próximo dia saem da lista direto; se este item subir antes da 1c, o servidor manda N e o
  próximo dia prontos — decide o plan), com a dica "para alguns dias, mas não todos, peça em
  cada um";
  num outro dia, a linha "Este dia faz parte de uma venda de vários dias: o pedido vale só para
  ele" (o bloco do satélite não traz os outros dias — "Tipos de evento", acima). E duas linhas a
  mais no "o que está em jogo", sobre o que o cancelamento faz com gente (é a 1b quem faz, não
  este item): "Se o Superadmin cancelar, os artistas escalados recebem o e-mail de cancelamento,
  e ele decide, artista por artista, se cada um recebe multa" (1b-Q11 = B, 1b-Q8 = A; P28 — sem
  número de e-mails nem valor de cachê, que o Comercial não vê) — *(13/10, quarta rodada,
  1c-Q10)* a frase passa a dizer também que "o Casting tira os escalados da escala e avisa cada
  um pelo WhatsApp"; ~~se a menção ao e-mail fica depende da **1c-Q12**, aberta (o e-mail do
  cancelamento ao lado do WhatsApp — recomendado lá: continua)~~ _(13/10, quinta rodada: 1c-Q12
  = A — a menção ao e-mail fica: ele continua ao lado do WhatsApp, e a remoção pelo Casting não
  manda o segundo)_; e, num show com ensaio, por
  `data.ensaios` (`agenda_read.py:789-798`), "N ensaio(s) marcado(s): se o Superadmin cancelar o
  show, o ensaio é cancelado junto e a equipe de Ensaio é avisada" (1c-Q3 = C, 1b-Q11 = B; no
  pedido de todos os dias, os ensaios dos outros dias também caem — a linha diz "e os dos outros
  dias da venda", sem contar). *(Costura de 06/10 — dizia que o ensaio do antigo 1º dia era a
  1b-Q14, aberta; a 1b tirou essa pergunta na conferência dela: pela 1b-Q5 = B o antigo 1º dia "é
  cancelado como um dia qualquer" e, pela 1c-Q3 = C, o ensaio do show cancelado cai junto.)* No
  pedido **só do 1º dia** de uma venda de vários dias, a linha fala só daquele dia: "o ensaio
  deste dia é cancelado junto e a equipe de Ensaio é avisada; os ensaios dos outros dias
  continuam" — o ensaio do antigo 1º dia **não** passa para o dia que recebe a venda (desenho da
  1b, seção 4, "o que fica com o antigo 1º dia").
- `pages/EventosCancelamentosPage.tsx` — título "Cancelamentos" (hoje "Exclusões e
  cancelamentos", `:47`); a tabela "Aguardando decisão" (`:66-118`) ganha a coluna da devolução
  combinada (Q2 = B; nome e PIX pela régua da P20) e o link vira "Decidir". Rota e chave `["cancelamentos"]` ficam (a 1c mexe na
  mesma página para o FINANCEIRO — seção 9). `lib/navigation.tsx:493-502` — rótulo
  "Cancelamentos".
- `lib/eventOps.ts` — `usePedirCancelamento` e `useRecusarPedido` no lugar de `:158-188` (sem
  hook de retirada — Q5 = D); `onSuccess` grava o detalhe devolvido com `setQueryData` (molde
  `:17`, `:43`) e invalida `["cancelamentos"]`, `["agenda"]`, `["agenda-dia"]` (o selo),
  `["notificacoes"]` (`invalidarNotificacoes`, `lib/notificacoes.ts:54-56`) e a faixa
  (`invalidarSumidosGoogle`, `lib/sumidosGoogle.ts:66-68` — Q1 = B; sem isso o pedido só entra ou
  sai da faixa no poll de 60 s). O cancelar e o excluir da 1b também fecham pedido: o `onSuccess`
  deles invalida a faixa (recado à 1b, seção 11).
- `components/notificacoes/NotificacaoItem.tsx:7-13` — ícone para os dois kinds (sem entrada cai
  em `Bell`, `:33`: o bundle velho continua funcionando).
- `components/SeloSituacao.tsx:32` — ramo `exclusao_solicitada` (Q4 = C), para toda a equipe
  interna, sem motivo nem autor: badge neutra
  "Cancelamento pedido" / ícone no compacto, tooltip "Cancelamento pedido em dd/mm/aaaa" por
  `situacao_desde`, que o resumo já manda (`agenda_read.py:93-94`). *(Segunda rodada, 1c-Q4.)* Na
  agenda não há selo "Cancelado" para emendar com este: o cancelado sai do calendário (nenhuma
  visão, nem a busca), então ali o evento com pedido vai de "Cancelamento pedido" direto a sumir
  quando é cancelado, ou volta ao normal quando o pedido é recusado (o que sobra do ramo
  `cancelado` do `SeloSituacao`, em outra tela, é da 1c; o botão "Mostrar cancelados" não existe na
  agenda — 1c-Q6 = A, 13/10).
  *(06/10, 1b-Q1 = C; segunda rodada, 1b-Q5 = B.)* O pedido de todos os dias (alcance `venda`) vale
  para a venda inteira, mas `situacao`
  (`models.py:425-438`) lê só a própria linha: com Q4 = C, o satélite cujo principal tem pedido
  pendente **com alcance `venda`** também sai `exclusao_solicitada` — a regra entra na propriedade
  (uma fonte, invariante
  15; precedência cancelado > sumiu > pedido mantida, e o pedido do próprio satélite vence o do
  principal no `situacao_desde`), com o principal carregado junto no resumo do mês, do dia e da
  busca (sem N+1, lição da 300). O pedido feito num satélite não sobe para o principal nem para os
  outros dias, e o pedido `dia` feito no 1º dia não desce aos outros.
- `components/FaixaSumidosGoogle.tsx` — *(13/10, Q1 = B, para Comercial e Superadmin)*: segunda
  frase "1 pedido de cancelamento aguarda decisão" / "N pedidos de cancelamento aguardam decisão",
  lida do mesmo `GET /api/events/sumidos-google` (chave nova `pedidos`, opcional — bundle novo ×
  backend velho = faixa sem a frase). Quem vê é quem já vê a faixa: o `pode_ver` do servidor, pelo
  gate de hoje (`_ve_faixa_sumidos`, `app/api/agenda.py:148-151`: Superadmin ou Comercial, papel
  efetivo) — o resto da equipe, inclusive o Financeiro, não vê, como o dono pediu ("para não gerar
  pânico em todo o time"). A frase do pedido segue o molde da do sumiço (`:36-41`): um pedido →
  link direto para o evento; vários → lista dos eventos, cada um com link para o evento (onde o
  Superadmin decide e o Comercial lê o pedido) — **nunca** para `/events/cancelamentos`, que o
  Comercial não abre (cenário 17). Não é só a frase: a faixa hoje só aparece com `total > 0`
  (`:36-38`) e tem altura fixa de 40 px numa linha (`:77`, `:82`); as duas frases dividem essa
  linha (cada uma com o seu botão e a sua lista), para a altura **não** mudar; e
  `useFaixaSumidosVisivel` (`lib/sumidosGoogle.ts:54-63`), que decide o deslocamento da régua de
  abas (`EventDetailPage.tsx:188`) e das âncoras da Home (`DashboardPage.tsx:936`), passa a olhar
  `total > 0 || pedidos.total > 0` — com a altura fixa, os dois consumidores não mudam. Em 375 px
  as duas frases encurtam ("2 sumiram do Google · 1 pedido de cancelamento"); o texto exato é do
  plan.
- **Erros que a tela precisa tratar** *(crítica de completude, 02/10)*: os 409 novos chegam com
  `codigo`, como os do devolver-ao-google (`CodigoDevolverAoGoogle`, `lib/eventOps.ts:191`).
  `pedido_pendente` (um colega pediu enquanto o diálogo estava aberto) → fecha o diálogo, recarrega
  o detalhe e anuncia "Já existe um pedido de <nome>"; `sem_pedido` no recusar (outro Superadmin
  decidiu antes) → recarrega e anuncia; `cancelado` → recarrega. Nenhum
  deles pode ficar como texto vermelho dentro de um diálogo que não faz mais sentido.
- **Deploy cruzado no outro sentido** *(crítica de completude, 02/10)*: o alias cobre bundle velho ×
  backend novo. Bundle **novo** × backend **velho** (os dois serviços do Render sobem separados):
  `POST …/pedido-cancelamento` dá 404 até o backend trocar. Aceito de propósito — ação rara, três
  usuários, deploy à noite — desde que o hook mostre o erro e **não** grave a resposta no cache
  (o `setQueryData` só roda com o detalhe na mão: resposta sem `event` → `invalidateQueries`).
- **Onde o Comercial acha os pedidos pendentes** *(crítica de completude, 02/10; refeito em
  13/10)*: a fila é só do Superadmin (403 para ele, cenário 17), mas, com as respostas de 13/10, ele
  vê **todos** os pedidos pendentes — os dele e os dos colegas — na faixa vermelha (Q1 = B) e o
  selo de cada um na agenda (Q4 = C); abrindo o evento, lê motivo e autor (Q6 = C). Fica sabendo
  do fim pelo sino (o `pedido_decidido`, só a quem pediu). *(Segunda rodada, 1c-Q4.)* Depois de
  cancelado, o evento sai também do calendário, da busca e das listas: o autor fica sabendo pelo
  sino, que o leva à tela do cancelado (ou nasce sem link, conforme a 1c — P30); a página de
  Cancelamentos continua fora do alcance dele (cenário 17), salvo se a 1c mudar isso.

### Portal (`app/talent_portal/portal_ops.py:321`) — Q4 = C

`em_confirmacao = event.is_google_missing or event.has_pending_deletion_request`. Uma linha; o
texto "Evento em confirmação — entre em contato com a produção" já existe na SPA do portal (D24).
*(13/10, Q4 = C: "os escalados veem 'evento em confirmação'".)* Vai o código, nunca o motivo nem
quem pediu (Q6 = C; o comentário de `:318-320` já diz isso do sumiço). A linha **não** olha a
data, como no sumiço: a opção C escolhida diz "como no sumiço", e o sumiço sai `em_confirmacao`
também no Histórico (conferência de 13/10 — a Q7 que perguntava isso saiu).
*(06/10, 1b-Q1 = C; segunda rodada, 1b-Q5 = B.)* Mais uma condição na mesma linha: satélite cujo
principal tem pedido pendente de todos os dias (alcance `venda`) também sai `em_confirmacao` — o
elenco de um dia da venda vê o mesmo que o do 1º dia; o pedido `dia` no 1º dia marca só ele.
*(Segunda rodada, 1c-Q4 e 1b-Q11.)* Aprovado o pedido, o evento some do portal como todo
cancelado e o elenco recebe o e-mail de cancelamento da 1b; recusado, o aviso some sozinho, sem
e-mail (P29). *(13/10, quarta rodada, 1c-Q10.)* Aprovado, o elenco recebe também a mensagem do
Casting pelo WhatsApp (o cancelamento pede ao Casting que o tire da escala e o avise); ~~se o
e-mail continua ao lado dela é a 1c-Q12, aberta~~ *(13/10, quinta rodada, 1c-Q12 = A)* o e-mail
do cancelamento continua ao lado dela, e a remoção pelo Casting não manda o segundo. Enquanto o pedido espera, o Casting **não** é
chamado — "quando cancelado", disse o dono; o elenco só vê "Evento em confirmação" (Q4 = C).
`portal_rating_ops.py:123` não muda: o evento com pedido continua avaliável, como o marcado.

*(Crítica de completude, 02/10.)* Três pontos que a linha única esconde: (1) o aviso aparece em
**três** telas do portal — Agenda, Convites e Histórico (`PortalAgendaPage.tsx:40`,
`PortalConvitesPage.tsx:42`, `PortalHistoricoPage.tsx:51`) —, e as três se conferem em 375×812
(Princípio X), não só a Agenda; (2) no **Histórico**, pedido sobre evento já realizado faria o
artista ler "Evento em confirmação" num evento que ele já fez e espera receber — *(13/10)* a Q4
respondida com C ("como no sumiço"; "os escalados veem 'evento em confirmação'") decide: aparece,
como no marcado da 303, que hoje sai `em_confirmacao` também no Histórico porque a linha não olha
a data (a Q7 que perguntava isso saiu na conferência de 13/10); desde 06/10 o caso fica menor —
evento realizado com cachê pago nem recebe pedido, P26 —, mas o realizado com cachê ainda não pago
recebe; (3) o payload não ganha campo —
`em_confirmacao` já é opcional no tipo (`lib/portalAgenda.ts:59`) —, então não há deploy cruzado
no portal. O talento logado no portal **não** alcança os endpoints do pedido: a sessão dele é
`session["talent_id"]`, não um `User` (`app/api/portal_auth.py:93`), e `api_login_required`
responde 401 (`app/api_utils.py:45-58`).

### Jinja (`app/templates/event_detail.html:116-120`)

Trocar `eff_has_role('SUPERADMIN', 'COMERCIAL')` por `eff_has_role('SUPERADMIN')`: uma linha,
para o Comercial da tela antiga não ver um "Excluir" que devolve 403 ao lado do "Solicitar
cancelamento" novo. Nenhuma UI nova no Jinja (código novo não devolve HTML). *(Conferência de
02/10: a tela não é servida pelo domínio da equipe — seção 2, "Jinja" —, então a troca não muda
nada que o Comercial veja; fica como higiene opcional, a decidir no plan contra a regra "código
velho não se limpa de passagem" do `CLAUDE.md` §1.)*

### Gêmeos Jinja e caminhos de exclusão *(crítica de completude, 02/10)*

- **Financeiro (`app/financeiro/routes.py`) e `/vendas/`: nada a igualar.** O pedido não entra em
  nenhum cálculo (P19) e nenhum template nem rota Jinja lê `deletion_request*` — a busca em `app/`
  devolve só `models.py`, `constants.py`, `cancel_ops.py`, `agenda_read.py` e `agenda_write.py`.
  Os gêmeos de dinheiro são da 1b.
- **O gêmeo que existe é o núcleo da exclusão**: `_delete_event_flow` (`routes.py:4214-4248`) é
  "reusado pelo wrapper Jinja e pelo endpoint JSON" (`agenda_write.py:537`, `routes.py:4350`). A
  resposta ao autor da P18 tem dois lugares possíveis: no adaptador da API (`api_delete_event`,
  `agenda_write.py:506-548` — a rota Jinja fica sem responder, como a P18 escreveu) ou no próprio
  núcleo (as duas portas respondem igual, com uma implementação só). Decide o plan; nos dois casos
  o autor e o título são lidos **antes** de `_delete_event`, e o aviso sai **depois** do commit
  dele, em transação própria (regime B, molde `notificar_recado_nfc`): falha no aviso não desfaz a
  exclusão. O sync não passa por aqui (`sumico_ops.py:355` chama `_delete_event` direto) e segue
  sem responder.
- **Pedido em ENSAIO — o caminho de exclusão que ninguém citou.** O ensaio sai por
  `event_ops.delete_ensaio` (`:1698-1718`; gêmeo Jinja em `routes.py:2655-2682`) ou por cascade do
  pai (`_delete_event`, `routes.py:332-334`), e **nenhum dos três** chama `apagar_por_entidade`
  para o id do ensaio: um pedido feito num ensaio (aceito hoje; recusado desde 06/10, P27)
  deixaria o aviso no sino com
  link morto, e o pedido sumiria sem resposta. Duas saídas, a decidir no plan: uma linha de
  `apagar_por_entidade("calendar_event", ensaio.id)` nos três pontos (núcleo e gêmeo Jinja iguais),
  ou o item "Solicitar cancelamento" não aparecer em ENSAIO — ensaio se desmarca direto, sem
  pedido, por Ensaio, Casting ou Superadmin (`_CAN_ENSAIO`, `routes.py:63`); o Comercial não tem
  esse verbo. **Escolhida a segunda saída, como premissa (P27)** — a resposta de 06/10 (1c-Q3 = C)
  não decide isto sozinha: ela diz que o ensaio segue o show (cancelar o show cancela o ensaio
  junto, na 1b, com aviso — pela 1b-Q11 = B, sino à equipe de Ensaio e e-mail aos artistas
  escalados), não que o Comercial deixa de
  poder pedir o cancelamento de um ensaio; a premissa copia a recusa de ENSAIO que o cancelar da 1b
  passou a ter. O pedido não vale em ENSAIO — 409 `ensaio` no servidor e o item desabilitado com a
  frase. Os três caminhos de exclusão do ensaio **não** mudam neste item; pedido antigo em ensaio
  não existe (seção 3: zero pendentes).
- **Tabela lateral**: o desenho continua sem tabela nova ligada ao evento — nada entra em
  `_clear_event_side_tables` (`routes.py:263-306`) nem na limpeza do sync. As duas colunas novas
  (o alcance e a devolução, Q2 = B) somem com a linha.

### Pedido pendente não é cancelado *(segunda rodada de 06/10)*

Pela 1c-Q4, o cancelado deixa de aparecer: sai do calendário (nenhuma visão, nem a busca), das
listas e do portal, e ver cancelados passa a ser a página de Cancelamentos; pela 1c-Q2 e Q5, ele
some das listas de escolha e recusa escalar, link de avaliação e figurino. O pedido fica do outro
lado dessa linha — e é por isso que a fila e o selo continuam fazendo sentido:

- **Enquanto espera**, o evento é um evento normal: aparece em tudo, entra nas listas de escolha e
  aceita todas as ações (P31). O que o diferencia é o quadro do pedido na tela dele (todo papel
  interno, com motivo e autor só para Comercial, Financeiro e Superadmin — Q6 = C), a faixa
  vermelha do topo para Comercial e Superadmin (Q1 = B), o selo na agenda e o aviso do portal (Q4
  = C).
- **A fila "Aguardando decisão"** é a entrada da página que a 1c-Q4 fez a "parte específica do
  sistema" de ver cancelados (ao lado do card "Cancelamentos do período", que continua, e da tela
  do próprio cancelado): o pedido entra ali pendente e, aprovado, passa ao bloco dos cancelados da
  mesma página. Nada muda no desenho dela (título "Cancelamentos", alcance e devolução na linha,
  link "Decidir").
- **O selo** (Q4 = C) é o único sinal que a agenda dá entre o pedido e a decisão. Aprovado, o
  evento sai da agenda sem selo "Cancelado" (o botão "Mostrar cancelados" não existe na agenda —
  1c-Q6 = A); recusado, volta ao normal. Como o cancelamento só
  avisa o elenco (e-mail — _(conferência da quarta rodada)_ ~~se o e-mail continua ao lado do
  WhatsApp do Casting é a 1c-Q12, aberta~~ _(quinta rodada: continua, 1c-Q12 = A; a remoção pelo
  Casting não manda o segundo)_) e a equipe de Ensaio (sino, se havia ensaio) — 1b-Q11 = B —, ~~Casting e
  Figurino perdem~~ _(13/10, quarta rodada)_ o Figurino perde o evento da agenda sem aviso — o
  Casting não: pela 1c-Q10 ele recebe, no ato, o sino e a pendência "excluir e avisar" (da 1b e da
  1c) —: o selo da espera é o que os prepara para isso.
- **Durante a espera, o Casting não é chamado** _(13/10, quarta rodada, 1c-Q10)_: o pedido para
  tirar os escalados e avisá-los pelo WhatsApp nasce **no cancelamento** ("quando cancelado"),
  não no pedido. Enquanto espera, a escala é a de um evento vivo: quem o Casting tirar recebe o
  e-mail de remoção de hoje, como em qualquer evento (P31); recusado o pedido, nada a desfazer.
- **A resposta "cancelado"** leva à tela do evento cancelado, onde a 1b mostra o que houve, com um
  texto que basta sozinho; a 1c deixa essa tela abrir por link a quem já abre evento (premissa 32
  dela); se isso mudar lá, o aviso nasce sem link (P30). Pela 1c-Q7 (13/10) essa tela é só para
  consulta, fora os dados de venda: nada nela é do pedido — as colunas do pedido estão nulas e o
  cancelado não recebe pedido novo (409 `cancelado`).
- **A recusa** só responde a quem pediu; o selo, a frase da faixa e o aviso do portal somem
  sozinhos (P29).

### Docs

`docs/01` §3.3 (os endpoints da 224 que a dívida 84 lista — `/cancelar`, `/solicitar-exclusao`
[dois verbos], `/impacto-exclusao`, `/events/cancelamentos` — e os dois novos; quita a 84) e
§4.3 (RBAC: só o Superadmin fecha o pedido — Q5 = D; motivo e autor do pedido só com
`show_comercial` — Q6 = C; a frase dos pedidos na faixa com o gate dela — Q1 = B); `docs/02`
(menu, banner, diálogo, página "Cancelamentos", sino, faixa);
`docs/03`
(entrada no topo + índice); `docs/04` (fluxo "pedido de cancelamento" ao lado de "exclusão" e
"devolver ao Google"; invariante nova: *pedido pendente nunca sobrevive a cancelar, excluir ou
recusar — inclusive em cada dia que o cancelar do principal leva junto —, só o Superadmin o fecha,
e todo pedido tem aviso na mesma transação*; e as duas recusas de 06/10, ensaio e cachê pago; e,
da segunda rodada, *o alcance é gravado com o pedido e não muda quando o 1º dia muda* e *pedido
pendente não é cancelado: não tranca ação nem sai de lista*);
`docs/05` (riscar a parte do
pedido na 76 e a 84; registrar o alias `/solicitar-exclusao` a remover).

*(Crítica de completude, 02/10.)* Faltavam na lista, com o lugar exato: **`docs/01`** — cabeçalho
(head novo), §2.2 (`calendar_events`, `:221`) e §2.11 — as duas colunas, alcance e devolução
(13/10, Q2 = B); §3.13.5 (os dois
produtores novos ao lado do da 303, `:1281`); §3.15 (`em_confirmacao`, `:1412`, passa a valer
também para o pedido — Q4 = C, sem olhar a data, como no sumiço); o contrato de `/events/sumidos-google` com a
chave `pedidos` (Q1 = B); a nota do `situacao` (`:774`) e a linha do `_can_delete()`
(`:1577`, que hoje diz "recusar solicitação"). **`docs/02`** — `:217` (ícones do sino), `:447` e
`:473` (itens "Solicitar exclusão" e "Recusar solicitação" do menu), `:1749` (a rota
`/events/cancelamentos`, hoje "Exclusões e cancelamentos … pedidos de exclusão"). **`docs/04`** —
o fluxo `:134-143` e a invariante 15 (`:219-223`): o **rótulo** vira "cancelamento pedido", o
valor `exclusao_solicitada` fica (P10). **`docs/05`** — além do alias: se ficar, a rota Jinja de
exclusão sem resposta ao autor. (O pedido em ENSAIO deixou de ser dívida a registrar: desde 06/10
é recusado, P27 — regra, que vai ao `docs/04`.)
**`docs/00`** não muda (nem topologia, nem convenção; o RBAC do pedido mora no `docs/01` §4.3).
Fora dos docs vivos: a orientação "usar Solicitar exclusão" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` é
do dono (seção 10); os artefatos da 303 em `specs/` são história e não se editam.

### O que NÃO fazer, e por quê

- **Não tocar no dinheiro**: nem `aplicar_estorno_comissao`, nem devolução, nem retido — é a 1b
  (D14, D22–D23, D25–D28, D30, D32–D33, D36 — a lista da linha 1b do PLANO; a D31 é da 1c — e
  as respostas de 06/10 da 1b, que trocaram o "BV negociado" da D26/D28 por BV e comissão
  proporcionais ao retido, na data original). Este
  item só liga o pedido ao diálogo da 1b.
- **Não mudar quem cancela** (D1: o Superadmin decide) nem o que conta como vazio (`pode_excluir`
  — a 303 deixou isso fora de escopo de propósito).
- **Não mandar e-mail** (D1 pede sino; o e-mail do formulário foi retirado na 272 por ser ruído)
  — nem ao elenco na recusa (P29). O e-mail aos artistas e o sino à equipe de
  Ensaio no cancelamento são da 1b (1b-Q11 = B), não deste item; *(13/10, quarta rodada)* o pedido
  ao Casting de excluir e avisar pelo WhatsApp também (1c-Q10: sino da 1b, pendência da 1c) — o
  fecho do pedido aprovado não o repete.
- **Não criar entidade nova** para o pedido: as três colunas da 224, as duas novas (alcance e
  devolução) + `EventLog` + sino cobrem; histórico de pedidos antigos é o histórico do evento.
- **Não dar a quem pediu um jeito de desistir** *(13/10, Q5 = D)*: nem botão, nem hook, nem ramo
  de autor no `DELETE`; só o Superadmin fecha o pedido.
- **Não esconder o motivo só na tela** *(13/10, Q6 = C)*: o corte é no servidor, pela flag
  `show_comercial`; a tela só reage à ausência dos campos. Nem pôr motivo ou autor na faixa, no
  selo, no resumo da agenda ou no portal.
- **Não pré-preencher a tela de cancelar da 1b** com o que o pedido trouxe (D27): alcance e
  devolução aparecem ao lado, só leitura (P17, P32).
- **Não reusar `deletion_requested_*` para a marca** nem o contrário (`models.py:307-312`).
- **Não apagar o aviso na decisão** — marcar lido (A5 da pesquisa da 303: preserva `/notificacoes`).
- **Não refazer a página de Cancelamentos para o Financeiro** (1c) nem o que a 1c faz com o
  cancelado (sumir da agenda e das listas, recusar ações, o que sobrar do selo — 1c-Q2, Q4, Q5).
- **Não bloquear o pedido em evento marcado**: é o caminho natural da D18, e o verify da 303 já
  prova que o pedido não mexe na marca. A exceção é o marcado com cachê já pago, que cai na recusa
  de cachê pago (P3, P26).
- **Não aceitar pedido que o cancelar recusa** *(06/10)*: evento com cachê já pago (regra do dono,
  1b-Q4 = B) e ensaio (premissa P27, que copia a recusa de ENSAIO do cancelar da 1b) — e não
  escrever uma segunda régua de "cachê pago": a checagem é a da 1b. Também **não** pedir,
  calcular nem prometer a multa ao elenco: quem a informa, artista por artista, é o Superadmin no
  diálogo da 1b (1b-Q8 a Q10 = A, segunda rodada; P28).
- **Não exigir desagrupar** para pedir (1b-Q1 = C): o pedido em qualquer dia do grupo é aceito, e
  o alcance (todos os dias ou só aquele) é **gravado** com o pedido — no 1º dia, escolhido por
  quem pede (1b-Q5 = B, segunda rodada; P17). Não ler o alcance da posição do dia: ela muda quando
  o 1º dia é cancelado sozinho.
- **Não trancar o evento com pedido pendente** nem tirá-lo de lista nenhuma (P31): as recusas da
  1c valem para o cancelado, e o pedido pode ser recusado.
- **Não dar ao Comercial o `impacto-exclusao`** (comissão de outros vendedores, gastos): o diálogo
  mostra o que ele já vê no evento.

## 5. Arquivos a tocar

**Backend**

- `app/calendar/cancel_ops.py` — `solicitar_cancelamento` e `recusar_pedido` (no lugar de
  `solicitar_exclusao`/`recusar_solicitacao`, `:212-251`; sem `retirar_pedido` — Q5 = D); a
  validação da devolução combinada (Q2 = B); três linhas em
  `cancelar_evento` depois da 1b; docstring do módulo (`:1-15`) passa a dizer "pedido de
  cancelamento". *(06/10)* As recusas `ensaio` e `cache_pago` (esta pela checagem da 1b) e o fecho
  do pedido como função própria, que o laço da 1b chama em cada dia cancelado junto. *(Segunda
  rodada)* O alcance (validação, gravação, zerado nas saídas; cachê pago conferido nos dias que
  ele cobre) e o fecho também no 1º dia cancelado sozinho, com o dia que passou a guardar a venda.
- `app/notificacoes/notificacoes_ops.py` — dois kinds no catálogo (`:54-58`, `:62-71`) e dois
  produtores (`notificar_pedido_cancelamento`, `notificar_pedido_decidido`), ao lado de `:309`.
- `app/api/agenda_write.py` — `POST`/`DELETE /pedido-cancelamento` (o `DELETE` só do Superadmin,
  Q5 = D); os `/solicitar-exclusao` (`:625-662`) viram alias; `api_listar_cancelamentos`
  (`:665-674`) sem mudança de RBAC.
- `app/api/agenda_read.py` — `deletion_request` (`:731-739`) ganha `requested_by_id`, `alcance`
  (segunda rodada) e `devolucao` (opcionais); motivo e autor (os três campos) só com
  `show_comercial` (13/10, Q6 = C); *(06/10)* chave opcional `pedido_bloqueado` (ENSAIO ou cachê
  pago).
- `app/calendar/sumico_ops.py` — *(13/10, Q1 = B)*: função da faixa dos pedidos ao lado de
  `faixa_sumidos` (`:533-571`), sem mexer nas chaves existentes.
- `app/api/agenda.py:154-166` — *(13/10, Q1 = B)*: `api_events_sumidos_google` devolve também
  `pedidos`, com o gate de hoje (`_ve_faixa_sumidos`, `:148-151`).
- `app/talent_portal/portal_ops.py:321` — *(13/10, Q4 = C)*: `em_confirmacao` inclui o pedido (sem
  olhar a data, como no sumiço).
- `app/models.py` — **sempre**: as colunas `deletion_request_scope` e `deletion_request_refund`
  (13/10, Q2 = B) ao lado de `:301-305`, com o comentário do porquê.
  `migrations/versions/<nova>.py` à mão, `down_revision` = head depois da 1b. *(06/10; 13/10, Q4 =
  C)* `situacao`/`situacao_desde` (`:425-447`) passam a
  ver no satélite o pedido de todos os dias (alcance `venda`) do principal; o resumo da agenda
  (`agenda_read.py:70-95`) carrega o principal junto.
- `app/templates/event_detail.html:116` — o `if` do "Excluir evento" só para SUPERADMIN.
- *(Crítica de completude, 02/10 — arquivos que o desenho usa e a lista não trazia.)*
  `app/api/agenda_write.py:506-548` (`api_delete_event`) **ou** `app/calendar/routes.py:4214-4248`
  (`_delete_event_flow`) — onde nasce a resposta da P18 ao autor. Com ele o backend passa de ~6
  para ~7–8 arquivos; *(13/10)* com `app/api/agenda.py` (a faixa, Q1 = B), **~8–9**. O
  `app/calendar/sync.py:78` saiu: não há lembrete periódico (Q1 = B, não D). *(06/10: `app/calendar/event_ops.py:1698-1718`,
  `routes.py:2655-2682` e `routes.py:332-334` — os três caminhos de exclusão do ensaio — saíram da
  lista: o pedido não vale em ENSAIO, P27.)*

**Frontend interno (`frontend/apps/internal/src`)**

- `components/EventDetail/EventHeader.tsx` — item do menu (`:357-366`; desde 06/10 também
  desabilitado por `pedido_bloqueado`), banner (`:425-459`, com o alcance gravado; motivo e autor
  só quando vêm — Q6 = C), diálogo de recusa; sem "Retirar pedido" (Q5 = D).
- `components/EventDetail/PedirCancelamentoDialog.tsx` — renomeado de
  `SolicitarExclusaoDialog.tsx`; `textarea`, "o que está em jogo" (com o alcance no grupo e os
  ensaios do show, 06/10; na segunda rodada, a escolha do alcance no 1º dia e as linhas do e-mail
  ao elenco e da multa decidida pelo Superadmin), devolução (Q2 = B), texto honesto.
- `pages/EventosCancelamentosPage.tsx` — título, alcance na linha do pedido (segunda rodada),
  coluna da devolução (Q2 = B), link "Decidir".
- `lib/eventOps.ts` — hooks (`:158-188`; dois, sem o de retirada) e tipos (`CancelamentoPendente`,
  `:233-241`, com `alcance?` e `devolucao?`).
- `lib/agenda.ts` — `deletion_request` (`:317-321`) com os campos opcionais novos (inclusive
  `alcance?` e `devolucao?`; `reason`, `requested_by` e `requested_by_id` opcionais — Q6 = C), e
  `pedido_bloqueado?` (06/10).
- `lib/navigation.tsx:493-502` — rótulo "Cancelamentos".
- `components/notificacoes/NotificacaoItem.tsx:7-13` — ícones dos dois kinds.
- `components/SeloSituacao.tsx` — ramo `exclusao_solicitada` (Q4 = C).
- `components/FaixaSumidosGoogle.tsx` + `lib/sumidosGoogle.ts` (tipo `FaixaSumidos` `:15-22`,
  `useFaixaSumidosVisivel` `:54-63` e `invalidarSumidosGoogle` `:66-68`) — Q1 = B, para Comercial
  e Superadmin.
- `components/EventDetail/SumiuDoGoogleBanner.tsx:42-46` — a frase do Comercial no evento marcado
  ("conte a ele por que o evento saiu do Google Agenda") passa a apontar para o "Solicitar
  cancelamento"; as linhas `:67-70` (Superadmin) são da 1b. *(acrescentado na conferência)*
- `components/CalendarGrid.tsx:78-82` (`chipTitle`) e `components/DayTimelineView.tsx:124-127` —
  **Q4 = C**: os dois montam o texto do tooltip só para `sumiu_do_google`; sem o ramo novo, o
  chip do Mês mostra o ícone do pedido sem texto. `AgendaListView.tsx:59` herda pelo
  `SeloSituacao`. *(acrescentado na conferência)*

**Portal** — nenhum arquivo da SPA: o texto de "em confirmação" já existe (303).

**Docs** — `docs/01` §3.3 e §4.3; `docs/02` (evento, página, sino); `docs/03` (entrada +
índice); `docs/04` (fluxo + invariante); `docs/05` (76 em parte, 84, alias a remover).

**Scripts** — `specs/NNN-pedido-cancelamento/verify_NNN.py` (seção 6). Nenhum script de
produção: não há pedido antigo para migrar (seção 3: zero).

## 6. Verificação

`verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`,
`MANTO_SEM_THREADS=1`, `PYTHONUTF8=1`), com o dublê do Google do `verify_303.py`
(`GoogleFalso`, `:274`) instalado desde o início — e o cenário final provando que **nenhuma**
chamada saiu para o Google: pedir e recusar não tocam o calendário. Login só por
`POST /api/auth/login`; três clientes: Superadmin, Comercial A (autor), Comercial B (e, para os
cenários de leitura da Q6, um cliente por papel de fora do trio). Eventos
descartáveis semeados sem `EventRole` inventada (usar vaga existente com `talent_id IS NULL`).

**Leitura**

1. Evento com pedido pendente, lido como Comercial B e como Superadmin: `GET /api/events/<id>`
   traz `deletion_request` com `requested_at`, `requested_by`, `requested_by_id`, `reason`,
   `alcance` e `devolucao` (Q2 = B, pela régua da P20); `situacao == "exclusao_solicitada"` e
   `situacao_desde` no resumo do mês, do dia e da busca — sem motivo nem autor no resumo.
2. `GET /api/events/cancelamentos` como Superadmin lista o pedido em `pendentes` com os campos
   novos. `GET /api/events/sumidos-google` como Superadmin **e** como Comercial A e B (Q1 = B):
   `pedidos.total` conta o pedido e `pedidos.items` o traz com `id`, `title` e `start_at` — e
   **nada mais** (a string do motivo e o nome do autor não aparecem no corpo); `total` e `items`
   do sumiço não mudam com o pedido. O mesmo como Superadmin em "Ver como: Comercial".
3. Evento marcado (303) **e** com pedido: `situacao == "sumiu_do_google"` (precedência,
   invariante 15); o detalhe traz `sumiu_do_google` e `deletion_request` ao mesmo tempo; a faixa
   conta o evento nas duas frases (é marcado e tem pedido).
4. Portal (Q4 = C): `em_confirmacao: true` para o evento futuro com pedido na Agenda e nos
   Convites do artista escalado, sem motivo nem autor no payload; `false` depois da recusa e
   depois do cancelamento (o evento some). No Histórico (evento que já passou, cachê não pago),
   também `true`, como o marcado da 303 (Q4 = C, "como no sumiço").

**Escrita (conferidas por conexão separada — hotfix 257)**

5. Comercial A pede com devolução "Parte", valor, nome e PIX semeados (Q2 = B): as três colunas
   gravadas, o alcance (`venda`, evento sem grupo) e a devolução (JSON com o valor em texto
   decimal); `EventLog` "Pediu o cancelamento…" com modo e valor, sem nome nem PIX, com
   `created_at` no default UTC (dívida 76); `AuditLog` `cancel_requested`; **uma** notificação
   `evento.pedido_cancelamento` por Superadmin ativo com acesso (3 no espelho), zero para
   Comercial A e B e para o Financeiro descartável (Q3 = A); `severity` = `urgent` para evento em
   ≤ 7 dias, `info` para evento em 30 dias; `dedupe_key` com o carimbo do pedido.
6. Comercial B pede o mesmo evento: 409 `pedido_pendente`; colunas, histórico e avisos
   **intactos** (nenhuma linha nova — prova por contagem antes/depois).
7. Superadmin recusa com motivo: as cinco colunas a nulo (as três da 224, alcance e devolução);
   `EventLog`; `AuditLog`; os avisos do pedido
   com `read_at` preenchido para os três Superadmins; Comercial A recebe **um**
   `evento.pedido_decidido` com o motivo no corpo; Comercial B, nenhum; e nenhuma notificação nova
   para mais ninguém (contagem de `notifications` antes/depois — P29, segunda rodada); a faixa
   deixa de contar o pedido.
8. Comercial A pede de novo depois da recusa: aceito; aviso **novo** (chave diferente).
9. *(13/10, Q5 = D — era "Comercial A retira o próprio pedido"; virou "deve falhar".)* Comercial A
   tenta fechar o próprio pedido pelo `DELETE` do caminho novo e do alias, com e sem motivo:
   **403** nos quatro; colunas, alcance e devolução intactos, avisos dos Superadmins **não lidos**,
   nenhum `EventLog`, `AuditLog` nem aviso novo (contagem antes/depois por conexão separada); o
   detalhe lido por ele não traz botão nem flag de retirada.
10. Superadmin cancela um evento com pedido pelo endpoint da 1b: as cinco colunas do pedido a
    nulo (`:314-316` e as duas novas), avisos do pedido lidos, Comercial A recebe
    `pedido_decidido` "cancelado"; a chave PIX semeada no pedido não sobra em lugar nenhum do
    evento (só o que o Superadmin informou no cancelar, que é da 1b).
    *(Só roda com a 1b na base; até lá, o cenário usa o `cancelar_evento` que estiver na `main`
    e confere apenas o pedido e os avisos — nunca o dinheiro.)*
11. Evento **vazio** com pedido excluído pelo Superadmin: linha some; zero notificações com
    `entity_id` do evento (`apagar_por_entidade`); Comercial A recebe **um** `pedido_decidido`
    "Evento excluído", sem entidade e sem link (P18); Comercial B, nenhum.
12. Pedido em evento **marcado** (marcado pelo **caminho real**, com o dublê: `google.apagar` +
    ciclo, como o cenário 12 da 303, `verify_303.py:2362-2365`, em mês isolado — nunca
    `google_missing_since` à mão: só `marcar`/`desmarcar` escrevem a coluna, invariante 15, e a
    marca à mão nasce sem o aviso do sumiço que este cenário confere; a lição do 13d,
    `verify_303.py:1826-1828`, é outra: para medir só a reconferência, o evento mora em mês que o
    ciclo nunca lista e é marcado pelo "Limpar eventos fantasma"): aceito; marca intacta; aviso
    do sumiço intacto; aviso do pedido emitido; `situacao` segue `sumiu_do_google`.
13. Pedido em evento cancelado: 409 `cancelado`, nada gravado. Motivo vazio: 400 `fields.motivo`.
14. Alias: `POST /api/events/<id>/solicitar-exclusao` continua respondendo igual ao caminho novo
    (o cenário 12 do `verify_303.py` depende dele) e aceita o corpo velho, só `{motivo}` — o
    pedido nasce com a devolução nula. No caminho novo, o mesmo corpo sem `devolucao` → 400
    `fields.devolucao_modo`, nada gravado.

**Deve falhar (RBAC)**

15. CASTING, FIGURINO, ENSAIO e ARTISTA_3D pedem: 403, nada gravado, nenhum aviso.
16. *(13/10, Q5 = D.)* Comercial B tenta fechar o pedido de A pelo `DELETE`: 403, nada muda. O
    Financeiro descartável também: 403 (ele lê o motivo, Q6 = C, mas não decide). Só o Superadmin
    fecha — cenários 7, 10 e 11.
17. Comercial lê `/api/events/cancelamentos`: 403 (a 1c é quem abre ao FINANCEIRO).
18. Pedido sem sessão: 401.
18a. *(13/10, Q6 = C — o "deve falhar" de leitura do motivo.)* Pedido com motivo semeado como
    string única. O detalhe lido por CASTING, FIGURINO, ENSAIO, ARTISTA_3D, MARKETING e
    REVENDEDOR_EDUCAMANTO (descartáveis onde o espelho não tem) e pelo Superadmin em "Ver como:
    Casting" traz `deletion_request` com `requested_at` e `alcance` e **sem** `reason`,
    `requested_by`, `requested_by_id` e `devolucao` — e a string do motivo e o nome do autor não
    aparecem em lugar nenhum do corpo da resposta (busca no JSON cru, não só na chave). O mesmo
    detalhe lido por Comercial B, pelo Financeiro descartável e pelo Superadmin traz os três.
    Prova por mutação: com o gate desligado no servidor, o cenário tem de ficar vermelho.
18b. *(13/10, Q1 = B.)* `GET /api/events/sumidos-google` com pedido pendente, lido por CASTING,
    FIGURINO, ENSAIO, FINANCEIRO e REVENDEDOR_EDUCAMANTO: `pode_ver: false`, sem a chave
    `pedidos` (ou com ela vazia) — a faixa é só de Comercial e Superadmin.

**Regressão**

19. `verify_303.py` 44/44 (o cenário 12 passa pelo alias); `verify_272` (dedupe e caixa) verde;
    `scripts/db/verify_cancelamento_evento.py` ainda válido segundo a dívida 85 — rodar
    `[não conferido: nenhum script foi rodado na conferência; os 44 cenários foram contados]`.
    *(Conferência de 02/10: três chamadores vivos do caminho velho, que só seguem de pé com o
    alias e com a ordem "motivo vazio antes de pedido pendente" — `verify_303.py:2377-2380`
    [cenário 12, espera 200], `verify_303.py:2575-2577` [`--semear-tela`, o pedido da conferência
    de tela] e `scripts/db/verify_cancelamento_evento.py:135-140` [200 e depois 400 no mesmo
    evento; `:176` confere a limpeza do pedido no cancelar]. Quando o alias sair, os três mudam
    de rota no mesmo commit. O pedido do `verify_303` passa a emitir aviso aos Superadmins reais
    do espelho; a limpeza dele já apaga por entidade, sem filtro de kind, `:965-970`. O
    `verify_299.py:212` semeia `deletion_requested_at` direto no modelo e não depende da rota.)*
20. Agenda do mês e do dia: eventos sem pedido continuam sem `deletion_request`; os campos novos
    são opcionais (bundle velho não quebra — conferido abrindo a tela com o backend novo).
21. O sync (`limpar_mes` com o dublê) trata o evento com pedido como qualquer outro: ausente no
    Google e com dinheiro → **marca** (pedido e aviso do pedido intactos); ausente e vazio →
    apaga (o pedido some com a linha e os avisos são apagados). O pedido não é marca e não segura
    o evento — a régua da 303 (`preso_ao_evento`) não o lê.

**Acrescentados pela crítica de completude (02/10)** — classes de cenário e papéis que a lista
acima não cobria.

22. **Concorrência.** Dois pedidos disparados juntos por Comercial A e B (duas threads, um cliente
    cada — o "clique duplo" do verify da 1b): exatamente um 200 e um 409 `pedido_pendente`; um
    aviso por Superadmin, um `EventLog`, um `AuditLog` (contagem por conexão separada). *(13/10,
    Q5 = D — era "recusa do Superadmin e retirada do autor".)* Duas recusas de dois Superadmins
    disparadas juntas, e uma recusa junto com o cancelar da 1b: um 200 e um 409 `sem_pedido` em
    cada par; **exatamente um** `pedido_decidido` ao autor.
23. **Deve falhar, papéis que faltavam.** FINANCEIRO, MARKETING e REVENDEDOR_EDUCAMANTO pedem:
    403 da view, nada gravado (o revendedor **alcança** `/api/events/*` — allowlist em
    `app/__init__.py:55` —, então o 403 dele é o do gate, não o redirect; FINANCEIRO e MARKETING
    não têm usuário ativo no espelho: o verify cria os descartáveis). Sessão do **portal** (talento
    logado): 401 nos dois verbos do caminho novo e nos dois do alias. Sem sessão: 401 também no
    alias. FINANCEIRO, MARKETING, REVENDEDOR e os papéis do cenário 15 tentam o `DELETE`: 403.
24. **"Ver como".** Superadmin em "Ver como: Comercial": o detalhe traz `can_delete: false` e
    `can_request_delete: true` (`agenda_read.py:195-196`); ele pede → 200, e recebe o próprio aviso
    (P24 — é assim que o dono testa); o `DELETE` dele é **recusa** (papel real — o único que
    fecha, Q5 = D). Em "Ver como: Comercial" ele lê motivo e autor e vê a faixa com o pedido (Q6 =
    C, Q1 = B); em "Ver como: Casting", nem um nem outro (cenários 18a e 18b). Superadmin que pede
    e recusa o próprio pedido: recusa gravada, **zero** `pedido_decidido`.
25. **Autor ausente.** Pedido semeado sem `deletion_requested_by_id` (a coluna aceita nulo) e
    pedido cujo autor foi desativado antes da decisão: recusar e cancelar respondem 200, o pedido
    fecha, nenhum `pedido_decidido` nasce e nada estoura.
26. **Tipos de evento.** Satélite e principal de grupo: pedido aceito; o corpo do aviso do
    principal diz "venda de N dias — pedido para todos os dias" e o do satélite "dia D de N da
    venda — só este dia" (06/10). *(Segunda rodada.)* No principal, sem `alcance` → 400
    `fields.alcance`, nada gravado; com `alcance: "dia"` o corpo diz "1º dia de N da venda — só
    este dia; a venda passa para o próximo dia que fica"; no satélite, `alcance` vindo `venda` é
    gravado `dia` (o satélite só pede o próprio dia). Evento passado sem cachê pago: aceito; `severity`
    conforme o plan fechar a P7. Evento que veio do Google, sem venda: aceito; corpo "sem venda".
    ENSAIO: 409 `ensaio`, nada gravado, nenhum aviso; o detalhe do ensaio lido pelo Comercial traz
    `pedido_bloqueado.codigo == "ensaio"` (P27, 06/10).
27. **Marcado + devolver.** Evento marcado com pedido, Superadmin devolve ao Google (dublê): a marca
    sai, o aviso do sumiço fica lido, e o **pedido continua pendente** com o aviso dele não lido
    (P25).
28. **Devolução combinada (Q2 = B).** Sem `devolucao`, `modo` inválido e `parte` sem valor: 400
    no campo certo, nada gravado; num pedido de um dia só (satélite, ou o 1º dia com alcance `dia`
    — segunda rodada), `modo` "tudo" também 400 e o novo valor da venda ausente, acima do atual ou
    zero → 400 (a régua do cancelar de um dia da 1b; conferência de 06/10; ausente desde 13/10).
    "Tudo" e "Parte" com nome e PIX: gravados; "Nada" com nome e PIX no corpo: gravado sem eles.
    *(13/10, Q2 = B, "Informação completa" — a Q8 saiu.)* "Tudo" e "Parte" sem nome, sem PIX ou
    com eles em branco → 400 `fields.devolucao_nome`/`fields.devolucao_pix`, nada gravado, nenhum
    aviso (contagem antes/depois). O alias com o corpo velho (cenário 14) segue aceito.
    Leitura por papel (P20, com um "deve falhar" de leitura): o detalhe lido por CASTING e por
    REVENDEDOR não traz `devolucao`; Comercial B lê modo e valor, não nome nem PIX; o autor, o
    Financeiro e o Superadmin leem tudo. A chave PIX semeada **não aparece** em `event_logs`,
    `audit_logs`, `notifications` nem no corpo da faixa (busca pela string). Depois de recusar e
    de cancelar, a coluna está nula.
29. **Motivo e autor (Q6 = C).** Coberto pelo "deve falhar" 18a; aqui, a tela: como Casting, o
    banner diz "Cancelamento pedido — aguardando o Superadmin" sem motivo nem nome, e não quebra
    com os campos ausentes.
30. *(Era "Só com Q1 = D", o lembrete diário — saiu: Q1 = B.)* **Faixa (Q1 = B).** Com o pedido
    pendente e nenhum evento marcado, a faixa aparece para Comercial e Superadmin só com a frase do
    pedido (`total` do sumiço zero); com os dois, as duas frases na mesma linha; recusado o pedido,
    a frase some no próximo GET sem esperar o poll (invalidação do hook). Pedido de evento a 30
    dias também conta (é a B, não a C).

**Acrescentados pelas respostas de 06/10/2026** (1b-Q1 = C, 1b-Q4 = B, 1c-Q3 = C).

31. **Cachê pago.** Comercial pede num evento passado do espelho com cachê já pago (215 no
    espelho; nenhuma vaga semeada — o evento já existe): 409 `cache_pago` com a frase da 1b, pelo
    caminho novo e pelo alias; colunas, histórico e avisos intactos (contagem antes/depois); o
    detalhe traz `pedido_bloqueado.codigo == "cache_pago"`. A checagem é a da 1b: o cenário prova
    que as duas portas respondem igual para o mesmo evento (o cancelar da 1b recusa o mesmo).
32. **Venda de vários dias, cancelada inteira.** Grupo descartável de três dias (principal + dois
    satélites, agrupados pela API); pedido de A no principal (alcance `venda`) e pedido de B num
    satélite; o
    Superadmin cancela o principal pela 1b (os três dias juntos, sem desagrupar): os dois pedidos
    fecham (colunas a nulo, avisos lidos), A e B recebem **um** `pedido_decidido` "cancelado" cada,
    o satélite sem pedido não gera aviso, e nenhum dia cancelado fica com pedido pendente.
33. **Venda de vários dias, um dia só.** Mesmo grupo; pedido no principal (alcance `venda`) e pedido
    num satélite; o Superadmin cancela só o satélite (1b-Q1 = C): fecha o pedido do satélite e
    responde ao autor dele; o pedido do principal **continua pendente**, com o aviso não lido.
34. **Show com ensaio.** Show descartável com ensaio ligado e pedido no show; o Superadmin cancela
    o show pela 1b (o ensaio vai junto, 1c-Q3 = C): o pedido do show fecha como no cenário 10, e
    nenhuma notificação de kind do pedido aponta para o ensaio (o sino à equipe de Ensaio é o da
    1b, 1b-Q11 = B — outro kind). *(13/10, quarta rodada, 1c-Q10)* Nenhuma notificação de kind
    do pedido vai ao Casting; o sino "excluir e avisar" que ele recebe é o da 1b, outro kind
    (`evento.cancelado_escala`, nome provisório da 1b — *costura de 13/10, quarta rodada*), um
    por dia cancelado com escalado a avisar.
35. **Alcance no grupo (Q4 = C).** Pedido no principal com alcance `venda`: o resumo do
    mês, do dia e da busca
    traz `exclusao_solicitada` no principal **e** nos satélites (o número de consultas não cresce
    com o número de satélites — sem N+1); satélite marcado pela 303 continua `sumiu_do_google`.
    Pedido no principal com alcance `dia`, ou só
    num satélite: só ele muda. `em_confirmacao` segue a mesma regra no portal.

**Acrescentados pela segunda rodada de 06/10/2026** (1b-Q5 = B, 1b-Q11 = B, 1c-Q2/Q4/Q5).

36. **Só o 1º dia, e o alcance que sobrevive à troca.** Grupo descartável de três dias; pedido de A
    no principal com alcance `dia` e pedido de B no dia 2 (`dia`): detalhe e fila trazem os dois
    alcances; selo no principal e no dia 2, não no dia 3 (Q4 = C). O Superadmin cancela só o
    1º dia pela 1b (a venda passa ao dia 2): o pedido de A fecha, e A recebe **um**
    `pedido_decidido` dizendo para que dia a venda passou; o pedido de B **continua pendente e
    continua `dia`** com o dia 2 já sendo o 1º (detalhe, aviso e banner dizem "só este dia") — a
    prova de que o alcance é gravado. Variante: pedido de A com alcance `venda` e o Superadmin
    cancela só o 1º dia → o pedido fecha, a resposta diz que só o 1º dia caiu, e nenhum pedido
    nasce no novo 1º dia. Cachê pago: no pedido `dia` do principal só esse dia é conferido; no
    `venda`, todos.
37. **O pedido pendente não tranca nada** (P31). No mesmo evento, com e sem pedido pendente, os
    verbos que a 1c-Q5 recusa no cancelado (escalar e convidar artista — com vaga existente sem
    talento e e-mail travado —, gerar link de avaliação, pedido de figurino) respondem igual, e o
    evento continua nos seletores da 1c-Q2 (grupo, formulário) e na agenda e na busca; cancelado
    pela 1b, os mesmos passam a recusar (regressão da 1c, não contrato daqui).

*(Os cenários 31–34 e 36 dependem da 1b na base — a checagem de cachê pago, o cancelar dos dias
juntos, o do 1º dia sozinho e o do ensaio são dela; este item já nasce depois do merge da 1b, P2.
O 37 depende também da 1c — a ordem `1b → 1c → 2a` do `ENCAVALAMENTO.md`; se a 2a subir antes da
1c, ele fica só com a metade "com pedido". Grupo e show são semeados pela API, com vaga existente
sem talento, nunca `EventRole` inventada.)*

Na **tela** (Browser pane), além do que já está nos portões: o 409 `pedido_pendente` com o diálogo
aberto (semear o pedido por fora e confirmar no diálogo) fecha o diálogo e mostra o banner; o
mesmo para "Recusar" sobre um pedido que outro Superadmin acabou de recusar. *(13/10)* Como
Comercial autor: o banner sem botão de desistir, com a frase "avise o Superadmin" (Q5 = D); os
campos da devolução no diálogo (Q2 = B); a faixa com a frase do pedido, em 1280 px e em 375 px, e
a régua de abas do evento sem sobrepor a faixa (Q1 = B). Como Casting: o banner sem motivo nem
nome (Q6 = C) e o selo na agenda (Q4 = C); sem faixa. Como Superadmin: a tela de cancelar da 1b
vazia, com alcance e devolução do pedido ao lado (D27, P32). *(06/10)* Como Comercial: o
item do menu desabilitado com a frase num ensaio e num evento com cachê pago; o diálogo aberto no
1º dia de um grupo pedindo o alcance (todos os N dias ou só este dia, nenhum marcado, botão de
pedir desabilitado até escolher — segunda rodada), num outro dia dizendo "só este dia", e num show
com ensaio dizendo que o ensaio é cancelado junto e a equipe de Ensaio avisada (no "só este dia"
do 1º dia, que o ensaio **deste dia** cai e os dos outros dias continuam — costura de 06/10: a
1b-Q14 saiu); o banner com o
alcance; e, como Comercial autor de um pedido aprovado, o aviso "cancelado" no sino abrindo a tela
do evento cancelado (ou sem link, conforme a 1c — P30).

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos
tocados; tela aberta no Browser pane (skill `manto-conferir-tela`) como Comercial — menu, diálogo,
banner — e como Superadmin — aviso no sino, banner com "Recusar" em diálogo, página
"Cancelamentos", faixa; portal em 375×812 nas três telas (Agenda, Convites, Histórico — Q4 = C,
com o aviso também no evento que já passou); e-mail real travado (`FLASK_ENV=development` +
`MANTO_SEM_THREADS=1`, sem o que o `manto_local` convida gente de verdade).

## 7. Dúvidas de implementação (para o dono responder)

Só o que nem o código, nem o espelho, nem as D1–D36 respondem. Quem decide o cancelamento (o
Superadmin — D1, D21), o que o cancelamento faz com o dinheiro (1b) e a tela de cancelar vir vazia
(D27) não voltam aqui. A numeração Q1–Q4 é a mesma que o `ENCAVALAMENTO.md` e o plano 1c citam; a
Q5 entrou em 02/10, e a Q6 também (crítica de completude). Também não voltam as suas respostas de
06/10 em outros planos — venda de vários dias cancela inteira ou só alguns dias (1b-Q1), evento
com cachê pago não se cancela (1b-Q4), o ensaio cai junto com o show (1c-Q3): o pedido as segue
(premissas P17, P26–P28), e Q1–Q4 tiveram o "Por que importa" atualizado por elas. Nem as da
segunda rodada — o 1º dia se cancela sozinho, passando a venda ao próximo dia que fica (1b-Q5),
a multa ao elenco é o Superadmin quem informa ao cancelar (1b-Q8 a Q10), todo cancelamento avisa
o elenco por e-mail e, se havia ensaio, a equipe de Ensaio no sino (1b-Q11), e o cancelado sai
do calendário, da busca e das listas (1c-Q2, Q4 e Q5): o pedido as segue (P17, P28 a P31), Q1 a
Q5 tiveram o "Por que importa" atualizado de novo, e nenhuma pergunta nova nasceu delas.
*(13/10, quarta rodada)* Também não voltam as de outro plano na quarta rodada: o motivo e o autor
do cancelamento ficam com o mesmo trio do pedido (1c-Q9 = A), e todo cancelamento — o do pedido
aprovado inclusive — pede ao Casting que tire os escalados e os avise pelo WhatsApp (1c-Q10); o
pedido as segue sem pergunta nova (seção 9). *(13/10)*
As seis foram respondidas. Duas confirmações nasceram das respostas (Q7, da Q4 = C; Q8, da Q2 =
B) e **saíram** na conferência de 13/10, porque as suas palavras já as decidem: a opção C da Q4
diz "como no sumiço" — e o sumiço mostra o aviso também no Histórico do portal —, e a Q2 =
"Informação completa" é o pedido com nome e PIX (e, num dia só, o novo valor da venda), não o
pedido só com o quanto. Os números não se reaproveitam. Nenhuma dúvida aberta neste plano.

### Q1 — O pedido de cancelamento aparece só no sino (e na fila), ou também na faixa vermelha do topo, como o sumiço?

**Por que importa:** a D1 diz "aviso no sino"; a D21 disse que "não deve ser apenas um aviso no
sino" — mas falava do evento que some do Google, não do pedido. Enquanto o pedido espera, o
evento continua valendo em venda, comissão e Planilha de Pagamentos: se o Superadmin não vir o
aviso, é a mesma retenção à mão do intervalo da 303. Perto da data a demora custa mais: pela sua
resposta de 06/10, o cancelamento em cima da hora pode gerar cachê a pagar ao elenco como multa —
que, pela segunda rodada, o Superadmin informa artista por artista na hora de cancelar, sem prazo
fixo no sistema (em qualquer opção abaixo, o aviso do sino já chega como urgente quando o evento é
em 7 dias ou menos). O sino sai de graça com este item; a faixa
custa mais — hoje ela só existe quando há evento sumido e tem uma linha só, e pôr pedidos nela
mexe na faixa, na tela do evento e na Home (o detalhe técnico está na seção 4, "Frontend
interno"). *(Base atualizada em 06/10: a multa do elenco em cima da hora; e na segunda rodada:
quem informa a multa.)*

**Recomendado:** Opção A — o pedido não é dinheiro em risco sem dono: é uma decisão com fila
própria, autor e motivo. O sino (urgente quando o evento é em 7 dias ou menos) + o quadro na tela
do evento + a página "Cancelamentos" bastam; pôr pedidos na faixa dilui o alarme do sumiço, que é
a única coisa que ela anuncia hoje.

| Opção | Descrição |
|---|---|
| A | Só sino (urgente se o evento é em 7 dias ou menos) + quadro na tela do evento + fila em "Cancelamentos". |
| B | A + segunda frase na faixa vermelha, "N pedidos de cancelamento aguardam decisão", visível só ao Superadmin, sempre que houver pedido pendente. |
| C | A + a mesma frase na faixa, mas só quando algum pedido pendente é de evento em 7 dias ou menos. |
| D | A + lembrete no sino enquanto o pedido estiver pendente (um aviso novo por dia útil), sem faixa. |

**Resposta do dono:** B, para Comercial e Superadmin — "Já está aparecendo uma faixa vermelha no topo. Mas eu gostaria que isso aparecesse apenas para comercial e superadmin, para não gerar pânico em todo o time." *(13/10/2026)*

**Leitura:** o pedido pendente também aparece na faixa vermelha do topo, ao lado do sumiço, e a faixa só aparece para Comercial e Superadmin — como a faixa do sumiço já faz hoje (D21; conferido no código em 13/10: o resto da equipe não a vê).

**Consequência no plano:** seção 4 (núcleo: "A faixa vermelha conta os pedidos"; endpoint da faixa com a chave `pedidos` e o gate de hoje; `FaixaSumidosGoogle` com a segunda frase, sempre que houver pedido, itens com link para o evento); o lembrete da opção D saiu; seções 5, 6 (cenários 2, 18b, 30), 10.

### Q2 — O pedido do Comercial leva a devolução combinada com a cliente (Tudo/Parte/Nada, valor, nome e PIX de quem recebe) ou só o motivo?

**Por que importa:** é quem vende que fala com a cliente e sabe o que foi combinado; sem isso, o
Superadmin recebe o aviso e precisa ir ao WhatsApp buscar valor, nome e PIX antes de cancelar.
Com isso, o pedido já chega decidido pela metade — mas a entrega cresce (o pedido passa a guardar
um dado a mais no banco) e o nome e o PIX da cliente ficam gravados no pedido até a decisão. Em
qualquer opção a tela de cancelar do Superadmin **continua vindo vazia**, como você decidiu em
29/09 (D27): o que o Comercial informou aparece ao lado, e o Superadmin escolhe de propósito.
Suas respostas de 06/10 mudam onde isso vale: numa venda de vários dias dá para cancelar só alguns
dias — inclusive só o 1º, que passa a venda para o próximo dia que fica (segunda rodada) —,
devolvendo parte do que a cliente pagou, sem soltar os dias, e a venda diminui; então o pedido de um dia só,
qualquer que seja o dia, também pode trazer o que foi combinado: a devolução (Parte ou Nada — no
plano 1b, devolver tudo é cancelar a venda inteira) e o novo valor da venda, que o cancelamento de
um dia exige; e evento com cachê já pago ao elenco não se cancela, então este plano recusa nele o
pedido na hora (premissa P26) — a devolução à cliente de um evento realizado continua indo por
Gastos Extras, como hoje. A multa ao elenco não entra no pedido em nenhuma opção: é o Superadmin
quem a informa, artista por artista, ao cancelar (segunda rodada; premissa P28). *(Base atualizada
em 06/10 e na segunda rodada.)*

**Recomendado:** Opção B — o pedido carrega a devolução combinada e a tela de cancelar a mostra
ao lado ("o Comercial informou: devolver R$ 600 — Parte — para <nome>"); ninguém precisa sair da
tela para decidir, e é o mesmo dado que o cancelamento exige de qualquer jeito (devolução de
Tudo ou Parte só sai com nome e PIX).

| Opção | Descrição |
|---|---|
| A | Só o motivo (texto livre), como hoje. A devolução é toda informada pelo Superadmin, na hora de cancelar. |
| B | Motivo + devolução combinada completa (Tudo/Parte/Nada, valor, nome e PIX de quem recebe; num dia só de uma venda de vários dias, também o novo valor da venda), gravada no pedido e mostrada ao Superadmin ao lado da tela de cancelar, que segue vazia (D27). |
| C | Motivo + só o quanto (Tudo/Parte/Nada e valor; num dia só, também o novo valor da venda), sem nome nem PIX; o Superadmin busca nome e PIX na hora de cancelar. |

**Resposta do dono:** B — "Informação completa." *(13/10/2026)*

**Leitura:** o pedido leva o motivo e a devolução combinada completa (Tudo/Parte/Nada, valor, nome e PIX de quem recebe), mostrada ao Superadmin ao lado da tela de cancelar.

**Consequência no plano:** seção 4 (validação, corpo do `POST`, alias com o corpo velho, coluna `deletion_request_refund` na migration única, campos no diálogo, devolução ao lado da tela vazia da 1b — P32); P15, P20, P23; cenários 5, 14, 28. *(Conferência de 13/10)* "Informação completa" = nome e PIX obrigatórios em Tudo e Parte e, num dia só, o novo valor da venda (P23 reescrita; cenário 28 com o "deve falhar"); a Q8 que perguntava isso saiu.

### Q3 — Quem recebe o aviso do pedido no sino: só os Superadmins, ou também os outros Comerciais e o Financeiro?

**Por que importa:** o Superadmin é quem decide (D1, D21); os outros Comerciais não agem sobre o
pedido, e hoje não há nenhum usuário ativo com o papel Financeiro (seção 3). Aviso para quem não
age é o ruído que a 272 tirou do e-mail. Quem pediu recebe a resposta (recusa com o motivo, ou
"cancelado") em qualquer opção. O elenco e a equipe de Ensaio ficam de fora desta pergunta: pela
sua resposta da segunda rodada (1b-Q11 = B), todo cancelamento — inclusive o que nasce de um
pedido — manda aos artistas escalados o e-mail de cancelamento e, quando havia ensaio marcado,
avisa a equipe de Ensaio no sino; quem avisa é o cancelamento (item 1b), não o pedido. E a
recusa, em qualquer opção, só volta a quem pediu: quem tinha recebido o aviso do pedido o vê dado
como lido, e o selo da agenda e o aviso do portal, se a Q4 os ligar, somem sozinhos — como quando
um evento sumido volta ao Google (premissa P29). Numa venda de vários dias, cada pedido (o de
todos os dias ou o de um dia só) tem o seu aviso e a sua resposta. Se o Financeiro **lê** a fila de
pedidos na página de Cancelamentos não é pergunta desta entrega: o plano 1c já assume que ele lê a
página inteira — esta aqui é só sobre quem é **avisado**. *(Base atualizada em 06/10: o aviso ao
ensaio e ao elenco é do cancelamento, não do pedido; e na segunda rodada: quem o cancelamento
avisa, e a recusa só a quem pediu.)*

**Recomendado:** Opção A — um aviso por Superadmin; a resposta volta só a quem pediu. Se o
Financeiro voltar a existir como usuário, a 1b/1c é que o liga ao cancelamento (devolução, página
de Cancelamentos), não o pedido.

| Opção | Descrição |
|---|---|
| A | Pedido → Superadmins. Decisão → quem pediu. |
| B | Pedido → Superadmins e todos os Comerciais (a equipe de vendas sabe que a venda está em dúvida). Decisão → quem pediu. |
| C | A, e a decisão "cancelado" vai também a todos os Comerciais e ao Financeiro (a devolução é dele). |

**Resposta do dono:** A — "Superadmin." *(13/10/2026)*

**Leitura:** o aviso do pedido vai aos Superadmins; a decisão volta a quem pediu.

**Consequência no plano:** é o desenho que já estava (tabela do sino); P29 perdeu o "com Q3 = B"; cenário 5 conta zero aviso para Comerciais e Financeiro.

### Q4 — Enquanto o pedido espera decisão, a equipe vê um selo "Cancelamento pedido" na agenda e o elenco escalado vê "Evento em confirmação" no portal, ou o pedido só aparece para quem abre o evento?

**Por que importa:** quem abre a tela do evento — qualquer papel da equipe interna — já vê hoje o
quadro dourado do pedido, com motivo e autor (é assim desde a 224, e este item não muda isso).
Mas na agenda (Mês, Dia, busca) o evento com pedido é igual a qualquer outro, e o portal do
artista só diz "Evento em confirmação" para o evento que sumiu do Google (D24). Se a cliente
cancelou e o Superadmin demora a decidir, Casting, Figurino e o elenco seguem preparando um evento
que não vai acontecer. Por outro lado, mostrar ao elenco antes da decisão antecipa algo que o
Superadmin pode recusar — basta o Comercial pedir para o artista passar a ver o aviso. Suas
respostas de 06/10 mudam o depois, não a espera — esta pergunta é só sobre o tempo entre o pedido
e a decisão —, e as da segunda rodada mudaram o depois de vez: aprovado o pedido, o evento
cancelado **some** do calendário (todas as visões e a busca), das listas e do portal (1c-Q4); o
cancelamento avisa os artistas escalados por e-mail e, se havia ensaio, a equipe de Ensaio no sino
(1b-Q11 = B); Casting e Figurino não recebem aviso — o evento simplesmente sai da agenda deles.
Então, com A, o evento passa de normal a sumido sem nenhum sinal na agenda no meio; com B ou C, o
selo é o único sinal da espera. O elenco fica sabendo do cancelamento pelo e-mail em qualquer
opção: o aviso do portal (C) só antecipa. Na recusa, selo e aviso do portal somem sozinhos
(premissa P29); e o pedido não tranca nada enquanto espera — escalar, convidar, figurino e
avaliação seguem valendo (P31). Numa venda de vários dias, o pedido de todos os dias marca todos os
dias da venda (com B o selo; com C também o aviso do portal); o pedido de um dia só — inclusive o
1º, quando a cliente desiste só dele — marca só aquele dia. *(Base atualizada em 06/10 e na
segunda rodada.)*

**Recomendado:** Opção C — é o mesmo estado de incerteza do sumiço, com o mesmo aviso que o
portal já tem, e a mensagem manda o artista falar com a produção; a recusa (ou a desistência do
pedido) simplesmente tira o aviso. Durante a espera, quem avisa o elenco é a produção, no WhatsApp
— o portal é complemento (D24); depois da decisão, todo cancelamento avisa os artistas escalados
por e-mail (e a equipe de Ensaio no sino, se havia ensaio — 1b-Q11 = B), e o evento some da agenda
e do portal (1c-Q4). Com A, Casting e Figurino perderiam o evento da agenda sem nenhum sinal antes.

| Opção | Descrição |
|---|---|
| A | Nada muda fora da tela do evento: o quadro do pedido continua aparecendo a quem abre o evento; agenda e portal não mostram nada. |
| B | A + selo "Cancelamento pedido" na agenda (Mês, Dia, busca) para toda a equipe interna — só o estado, sem motivo nem autor; o portal não muda. |
| C | B + o elenco escalado vê "Evento em confirmação — entre em contato com a produção" no portal enquanto o pedido estiver pendente, como no sumiço. |

**Resposta do dono:** C — "A equipe vê 'cancelamento pedido'; os escalados veem 'evento em confirmação'." *(13/10/2026)*

**Leitura:** selo "Cancelamento pedido" na agenda para a equipe interna, e "Evento em confirmação — entre em contato com a produção" no portal para o elenco escalado, enquanto o pedido espera.

**Consequência no plano:** selo, `situacao` do satélite e portal deixaram de ser condicionais (seções 4, 5, 6, 9). *(Conferência de 13/10)* O evento que já passou também mostra o aviso no Histórico do portal — a opção C diz "como no sumiço", e o sumiço não olha a data; a Q7 que perguntava isso saiu.

### Q5 — Quem pediu o cancelamento pode desistir do pedido sozinho (a cliente voltou atrás), ou só o Superadmin fecha um pedido?

**Por que importa:** hoje só o Superadmin tira um pedido do evento (recusando). Se a cliente
muda de ideia antes da decisão, o pedido fica aberto até o Superadmin recusar — e, enquanto
isso, ele pode cancelar um evento que voltou a valer. Cancelar não tem volta, e pelas suas
respostas da segunda rodada o engano ficou mais caro: o elenco escalado recebe o e-mail de
cancelamento e o evento some da agenda e das listas (1b-Q11, 1c-Q4). Deixar o Comercial desistir
é uma permissão nova para ele: pequena, mas é ele fechando sozinho algo que foi endereçado ao
Superadmin. *(Base atualizada na segunda rodada de 06/10: o custo de cancelar por engano.)*

**Recomendado:** Opção A — evita pedido parado e cancelamento por engano; o Superadmin não perde
o rastro (a desistência fica no histórico do evento, com autor e hora) e não recebe um segundo
aviso por um pedido que deixou de existir.

| Opção | Descrição |
|---|---|
| A | Só quem pediu pode desistir do próprio pedido. O aviso dos Superadmins é dado como lido e a desistência fica no histórico do evento, sem aviso novo. |
| B | Como A, e os Superadmins recebem um aviso no sino: "Pedido retirado por <nome>". |
| C | Qualquer Comercial pode desistir de um pedido, mesmo o de um colega (cobre folga e férias); o aviso é dado como lido, como em A. |
| D | Ninguém desiste sozinho: só o Superadmin fecha o pedido, recusando. O Comercial avisa o Superadmin por fora. |

**Resposta do dono:** D — "Somente superadmin." *(13/10/2026)*

**Leitura:** ninguém desiste do pedido sozinho; só o Superadmin fecha o pedido (recusando ou cancelando). Quem pediu avisa o Superadmin por fora se a cliente voltar atrás.

**Consequência no plano:** saíram `retirar_pedido`, o hook, o botão "Retirar pedido" e a regra "um `DELETE`, dois sentidos"; o `DELETE` é só recusa do Superadmin (seção 4); P4, P5, P29; cenário 9 virou "deve falhar" (o autor não fecha o próprio pedido), 16 e 22 refeitos.

### Q6 — O motivo do pedido de cancelamento (texto livre de quem vende) continua visível a todo mundo que abre o evento, inclusive os revendedores EducaManto, ou só a quem trata do cancelamento?

*(Pergunta acrescentada pela crítica de completude, 02/10.)*

**Por que importa:** hoje, quem abre a tela do evento lê o quadro do pedido com o motivo e o nome
de quem pediu, qualquer que seja o papel — Casting, Figurino, Ensaio, Artista 3D e também os 2
revendedores EducaManto ativos, que não são da equipe e conseguem abrir qualquer evento da agenda.
Isso nunca pesou porque ninguém nunca fez um pedido. Com o pedido em uso, o motivo vira o lugar
onde o Comercial escreve o que a cliente contou ("desistiu por doença na família", "fechou com
outra empresa", "vai devolver metade"). A devolução combinada (Q2) já fica restrita em qualquer
resposta — nome e PIX só para Superadmin, Financeiro e quem pediu; esta pergunta é só sobre o
texto do motivo e o nome de quem pediu. O selo "Cancelamento pedido" da agenda (Q4) não é
afetado: ele nunca leva motivo.

**Recomendado:** Opção B — a equipe interna precisa do motivo (é o que faz Casting e Figurino
pararem de preparar um evento que talvez não aconteça); o revendedor é parceiro de fora e só
precisa saber que o evento está em dúvida.

| Opção | Descrição |
|---|---|
| A | Como hoje: todo mundo que abre o evento lê o motivo e quem pediu, inclusive o revendedor EducaManto. |
| B | A equipe interna lê o motivo e quem pediu; o revendedor EducaManto vê só "Cancelamento pedido — aguardando o Superadmin", sem motivo nem nome. |
| C | Só Comercial, Financeiro e Superadmin leem o motivo e quem pediu; os demais (Casting, Figurino, Ensaio, Artista 3D e revendedor) veem só "Cancelamento pedido — aguardando o Superadmin". |

**Resposta do dono:** C — "Só quem trata o cancelamento." *(13/10/2026)*

**Leitura:** o motivo e quem pediu ficam visíveis só para quem trata do cancelamento (Comercial, Financeiro e Superadmin); os demais veem só "Cancelamento pedido — aguardando o Superadmin".

**Consequência no plano:** corte no servidor pela flag `show_comercial` (que é exatamente esse trio, `agenda_read.py:172`), seção 4 ("Quem lê o pedido no detalhe"); tipo TS com os três campos opcionais; cenário 18a ("deve falhar" de leitura, com prova por mutação) e 29. *(13/10, quarta rodada)* O par no cancelado, **1c-Q9 = A**, fecha o motivo e o autor do **cancelamento** para o mesmo trio: antes e depois da decisão, quem não trata do cancelamento não lê motivo nem autor (seção 9, bullet da 1c).

## 8. Premissas que tomei sozinho

- **P1 — Reusar a 224, não substituir.** As três colunas `deletion_requested_*`, os endpoints, a
  fila `/events/cancelamentos` e o banner são o pedido; muda o verbo e entra o aviso. Nenhuma
  tabela nova: o histórico de pedidos é o `EventLog` + `/notificacoes`.
- **P2 — Ordem: depois da 1b.** O "aprovar" é o diálogo da 1b. Subir antes faria o pedido do
  Comercial desaguar no `cancelar_evento` de regra velha (estorno no ciclo errado, BV do cancelado
  na Planilha) — o que a D35 recusou para o marcado vale, por coerência, para o pedido.
- **P3 — Pedido em evento marcado é aceito** e não toca a marca (como a 303 deixou escrito,
  `spec.md:301-308`); a precedência `sumiu_do_google > exclusao_solicitada` fica. O banner do
  pedido fica abaixo do do sumiço. *(06/10)* A exceção é o marcado com cachê já pago: recusado
  como qualquer evento com cachê pago (P26) — a 1b só lhe deixa "Devolver ao Google".
- **P4 — Segundo pedido é 409**, não sobrescrita silenciosa. Pedido novo só depois de recusa
  (aviso novo, chave nova) — não há retirada (Q5 = D).
- **P5 — virou a Q5, respondida D em 13/10** *(revisão de negócio, 02/10)*. Só o Superadmin fecha
  o pedido, como hoje (`agenda_write.py:645-662`): `retirar_pedido`, o hook e o botão "Retirar
  pedido" saíram do desenho, e o `DELETE` é só do Superadmin, sempre recusa. Quem pediu e viu a
  cliente voltar atrás avisa o Superadmin por fora; o banner dele diz isso.
- **P6 — Recusa passa por diálogo** (`ConfirmDialog` do `@manto/ui`) com motivo **opcional**; o
  motivo vai no aviso a quem pediu. Hoje o botão dispara no clique. *(02/10: o `ConfirmDialog`
  não tem campo de texto — `ConfirmDialogProps`,
  `frontend/packages/ui/src/components/confirm-dialog.tsx:11-25`, só `description: ReactNode`; o
  motivo pede um `Dialog` próprio, no molde do `SolicitarExclusaoDialog`, ou um campo dentro de
  `description`. Decide o plan.)*
- **P7 — Severidade por prazo**: `urgent` se o evento é em ≤ 7 dias (`ANTECEDENCIA_URGENTE_DIAS`,
  mesma janela da recusa de convite), senão `info`. O sumiço é sempre `urgent` porque é dinheiro
  sem dono; o pedido tem dono e fila. *(02/10: o molde, `notificacoes_ops.py:265-267`, testa
  `start_at - agora <= 7 dias` — verdadeiro também para evento **passado**; copiado como está, o
  pedido sobre evento já realizado sai `urgent`. O plan decide se é isso mesmo.)* *(Segunda rodada
  de 06/10: a 1b não tem janela de "em cima da hora" — 1b-Q9 = A, sem prazo no sistema —, então os
  7 dias ficam como estão; não há régua da 1b a alinhar.)*
- **P8 — Sem e-mail e sem Google** em pedir e recusar. O verify prova as duas coisas.
- **P9 — Rotas novas com o nome certo e alias por um deploy**: `/pedido-cancelamento`;
  `/solicitar-exclusao` continua respondendo até o próximo release (bundle velho no deploy
  cruzado; `verify_303.py` cenário 12), com a remoção no `docs/05`.
- **P10 — O valor `exclusao_solicitada` de `situacao` fica** (contrato da 303,
  `contracts/api-endpoints.md:18` e `:88`; TS da agenda, `lib/agenda.ts:11`); só os rótulos mudam
  para "cancelamento pedido". No código o valor mora em dois lugares só — a constante
  (`app/constants.py:575`, lida em `models.py:437`) e o tipo TS; o `verify_303.py` não o confere.
  Renomear é barato no código, mas quebraria o contrato publicado e o bundle velho no deploy
  cruzado, sem ganho.
- **P11 — O Comercial não ganha `impacto-exclusao`**: o diálogo mostra venda, recebido e escalados
  do `data` que ele já tem; comissão de terceiros e gastos continuam só com o Superadmin.
- **P12 — A resposta do `POST`/`DELETE` passa a ser o detalhe do evento** (molde do
  devolver-ao-google), não `{ok}`: a tela grava com `setQueryData` e não refaz o GET.
- **P13 — `EventLog` do pedido e da recusa com o default UTC** (quita a parte deles da dívida 76;
  o do cancelamento é da 1b).
- **P14 — Jinja**: só a condição do botão "Excluir evento" (`event_detail.html:116`) deixa de
  incluir COMERCIAL; nenhuma UI nova no Jinja. *(02/10: a tela está fora do proxy — a troca é
  opcional; ver seção 4, "Jinja".)*
- **P15 — Uma migration, escrita à mão, com duas colunas**, encadeada depois do head da 1b
  *(reescrita na segunda rodada de 06/10 e fechada em 13/10)*: uma coluna curta para o **alcance**
  do pedido (P17 — a 1b-Q5 = B fez do alcance uma escolha de quem pede, e escolha precisa ficar
  gravada) e a da **devolução combinada** (Q2 = B), no mesmo arquivo. A Q5 = D não acrescenta
  coluna (não há desistência a guardar).
- **P16 — RBAC de escrita não muda**: `_CAN_REQUEST_DELETE` (COMERCIAL, SUPERADMIN) pede;
  `_CAN_DELETE` decide e é o único que fecha (Q5 = D); FINANCEIRO não pede nem decide (não tem
  usuário; a 1c é quem lhe abre a página). *(13/10)* A **leitura** ganha dois cortes, os dois com
  flags que já existem: motivo e autor do pedido só com `show_comercial` (Q6 = C) e a frase dos
  pedidos na faixa só com o gate da faixa (Q1 = B).
- **P17 — Grupo comercial** *(reescrita em 06/10 pela 1b-Q1 = C; de novo na segunda rodada, pela
  1b-Q5 = B)*: o pedido é aceito em qualquer dia do grupo, sem desagrupar, e continua sendo do
  evento em que foi feito. O **alcance** é gravado com o pedido (coluna curta, P15), não lido da
  posição do dia: num dia que não é o 1º, é sempre "só este dia" (a 1b o cancela sozinho, e a venda
  diminui); no **1º dia, quem pede escolhe** — "todos os N dias" (a 1b cancela a venda inteira) ou
  "só este dia" (a 1b cancela só ele e passa a venda para o próximo dia que fica, com os mesmos
  valores e datas — a sua resposta à 1b-Q5) —, sem opção marcada no diálogo; num evento sem grupo,
  é a venda inteira, sem perguntar. Gravar é o que mantém o sentido do pedido quando o grupo muda:
  cancelado o 1º dia sozinho, o dia seguinte vira o 1º, e um pedido "só este dia" feito nele antes
  da troca passaria a ser lido como "a venda inteira" se o alcance viesse da posição. "Alguns dias,
  mas não todos" = um pedido em cada dia (cada um com o seu aviso e a sua resposta). Diálogo,
  banner, aviso e fila dizem o alcance; ninguém repete mais "desagrupe antes". Quando a 1b cancela
  os dias juntos, o fecho do pedido roda em cada dia; cancelar um dia sozinho — inclusive o 1º —
  fecha só o pedido daquele dia, e os pedidos dos outros dias seguem pendentes com o alcance que
  tinham. Se o Superadmin decidir menos do que o pedido (pedido de todos os dias, e ele cancela só o
  1º), o pedido fecha como "cancelado" e a resposta diz o que caiu ("só o 1º dia; a venda passou
  para o dia dd/mm") — o pedido não migra para o novo 1º dia; se a cliente ainda quiser cancelar o
  resto, o Comercial pede de novo. A tela de cancelar da 1b não vem com o alcance marcado (como a
  devolução, D27: o Superadmin escolhe de propósito); o que o Comercial pediu aparece ao lado (P32).
  Agrupar ou desagrupar com pedido pendente não muda o alcance gravado: o quadro mostra o alcance e
  os dias de hoje, e o Superadmin decide. Pedido de antes do deploy (alcance nulo — zero hoje, P21)
  é lido pela posição, como era.
- **P18 — Excluir também responde a quem pediu** *(revisão de negócio, 02/10)*. Quando o
  Superadmin exclui pelo sistema um evento vazio que tinha pedido, o autor recebe "Evento
  excluído — <título>", sem link (o evento não existe mais). É premissa, não dúvida: em toda
  opção da Q3 a resposta volta a quem pediu, e excluir é uma das três respostas (cancelar,
  recusar, excluir). Tecnicamente o aviso nasce **sem** `entidade` e sem `link_path`, depois da
  exclusão — com entidade ele seria apagado junto (`routes.py:353`). Ficam sem resposta, de
  propósito: o evento vazio com pedido que o **sync** apaga porque saiu do Google (ninguém
  decidiu nada; cenário 21) e a rota Jinja de exclusão (fora do proxy).
- **P19 — O pedido não segura dinheiro nem muda relatório** *(revisão de negócio, 02/10)*.
  Enquanto espera, o evento continua valendo em venda, comissão, Planilha de Pagamentos e DRE,
  exatamente como hoje com o pedido da 224 e como o evento marcado da 303 (D18: "segue contando na
  venda"; resposta de 30/09: até cancelar, quem retém é o dono, à mão). Comissão paga antes da
  decisão é acertada pelo cancelamento da 1b (D14). Fazer o pedido **segurar** pagamento seria
  regra nova de dinheiro — não está neste item; se o dono quiser, vira item próprio. *(Segunda
  rodada de 06/10: o pedido também não tranca nenhuma ação do evento — P31.)*
- **P20 — Quem vê a devolução combinada (Q2 = B)** *(revisão de negócio, 02/10)*.
  Modo e valor vão a quem já vê a venda do evento (Comercial, Financeiro, Superadmin —
  `show_comercial`); nome e PIX, só a Superadmin e Financeiro (`show_financeiro`, a mesma régua
  que a 1b usa para o PIX do cancelado) e a quem pediu. Nunca no texto do sino, na faixa nem no
  resumo da agenda. Os outros papéis veem no quadro só "Cancelamento pedido — aguardando o
  Superadmin", a data e o alcance — sem motivo nem autor desde a Q6 = C (13/10). *(13/10)* Os
  outros Comerciais leem o motivo (Q6 = C) mas não o nome e o PIX da cliente de um colega: a Q6
  falou do motivo e de quem pediu; o dado de pagamento de terceiro segue a régua do PIX da 1b. Se
  você quiser que todo Comercial veja nome e PIX, é trocar `show_financeiro` por `show_comercial`
  nesta régua.
- **P21 — Pedido que já existir no dia do deploy** *(revisão de negócio, 02/10)*. Hoje são zero
  (seção 3), mas a orientação à equipe é usar "Solicitar exclusão" até lá. O que estiver pendente
  continua pendente, com o rótulo novo, na fila "Cancelamentos", no quadro do evento e — a faixa lê
  a coluna — na faixa vermelha (Q1 = B), sem alcance e sem devolução; **não** nasce aviso
  retroativo no sino. Recontar em produção na véspera; havendo algum, o dono decide pela fila.
- **P22 — O pedido vale para qualquer evento não cancelado que o cancelar da 1b aceita**
  *(crítica de completude, 02/10; ajustada em 06/10)*. O servidor não olha origem nem data: evento
  que veio do Google, evento passado, satélite e principal de grupo (no principal, com o alcance
  escolhido — P17) e venda virtual são aceitos (seção 4, "Tipos de evento"). As duas exceções
  copiam o que o cancelar da 1b recusa desde 06/10:
  evento com cachê já pago ao elenco (P26 — a sua resposta 1b-Q4 = B) e ENSAIO (P27 — premissa,
  apoiada na 1c-Q3 = C). O ponto técnico que
  ficava em aberto — aviso órfão nos três caminhos de exclusão do ensaio — deixou de existir.
- **P23 — A devolução combinada sai completa (Q2 = B, "Informação completa")** *(crítica de
  completude, 02/10; reescrita na conferência de 13/10)*. `modo` é obrigatório e `parte` pede
  valor; em Tudo e Parte, **nome e PIX de quem recebe também são obrigatórios** (400
  `fields.devolucao_nome`/`fields.devolucao_pix`); no pedido de um dia só, o novo valor da venda
  também (400 `fields.devolucao_venda_nova`) — é o que a opção B escolhida lista ("devolução
  combinada completa … num dia só de uma venda de vários dias, também o novo valor da venda"). A
  versão de 02/10 deixava nome e PIX opcionais ("só o quanto"), que é a opção C, não escolhida; a
  confirmação Q8 que perguntava isso saiu. Consequência: se a cliente ainda não mandou o PIX, o
  pedido espera por ele (o diálogo diz o que falta). A única porta sem devolução é o alias
  `/solicitar-exclusao`, por um deploy, para o bundle velho (seção 4).
- **P24 — Quem age também é avisado, menos da própria resposta** *(crítica de completude, 02/10)*.
  O `emitir` não exclui o ator, e nenhum produtor de hoje o faz: o Superadmin que pede (pela API,
  ou em "Ver como: Comercial" — pela tela dele o item nem aparece, `EventHeader.tsx:349-357`)
  recebe o aviso do próprio pedido, como os outros Superadmins. A exceção é `pedido_decidido`
  quando quem decide **é** o autor: não sai (não há a quem responder).
- **P25 — Devolver ao Google não decide o pedido** *(crítica de completude, 02/10)*. No evento
  marcado com pedido, "Devolver ao Google" (ou a marca sair sozinha porque o evento reapareceu)
  tira a marca e deixa o pedido pendente, com o banner e o aviso: são dois estados independentes,
  como a 303 escreveu (`spec.md:301-308`). O Superadmin que devolveu fecha o pedido recusando.
  Fechar o pedido sozinho no devolver seria uma recusa sem motivo e sem resposta ao autor.
- **P26 — Evento com cachê já pago ao elenco não recebe pedido** *(06/10, pela 1b-Q4 = B)*. Você
  decidiu que esse evento não se cancela; um pedido de cancelar só poderia terminar em recusa. O
  servidor recusa na hora (409 `cache_pago`) com a mesma checagem e a mesma frase do cancelar da 1b
  — que aponta a "Devolução a cliente" em Gastos Extras —, e o item do menu vem desabilitado com a
  frase. O caminho existe para o Comercial: qualquer usuário logado registra um gasto extra ligado
  ao evento (`app/api/gastos_write.py:47-77`), que nasce pendente até o Financeiro ou o Superadmin
  aprovar (`app/gastos/gastos_ops.py:296`) — mas exige anexo (`gastos_ops.py:217-220`), então a
  frase da 1b deve dizer quem lança quando a devolução ainda não foi feita (fica para o spec da 1b,
  que é dona da frase). No espelho: 215 eventos com cachê pago, todos passados, nenhum futuro
  (seção 4). Se o cachê for pago com um pedido já pendente, o cancelar da 1b recusa e o Superadmin
  fecha o pedido recusando — o pedido não some sozinho. Se você preferir que o pedido chegue ao
  Superadmin mesmo assim (como um "a cliente quer dinheiro de volta"), é tirar a recusa.
- **P27 — Ensaio não recebe pedido** *(06/10, apoiada na 1c-Q3 = C — premissa minha, não
  resposta sua: você disse o que acontece com o ensaio quando o show é cancelado, não que o
  Comercial deixa de poder pedir o de um ensaio)*. O ensaio segue o show: cancelar o
  show cancela o ensaio junto, com sino à equipe de Ensaio e e-mail aos artistas escalados (item
  1b; 1b-Q11 = B, segunda rodada); desmarcar só o ensaio continua com Ensaio, Casting e
  Superadmin (`_CAN_ENSAIO`, `app/calendar/routes.py:63`),
  verbo que o Comercial não tem. Hoje o item "Solicitar exclusão" aparece em ensaio, porque o menu
  não olha o tipo (`EventHeader.tsx:346-368`), e o servidor aceita — zero uso (seção 3). Passa a
  409 `ensaio` com o item desabilitado e a frase. No espelho, 20 shows futuros têm ensaio ligado
  (16 com o ensaio ainda por vir — o número da 1b; os outros 4 ensaios já aconteceram).
  Se você quiser que o Comercial peça o cancelamento de um ensaio sozinho, volta o desenho de 02/10
  (apagar o aviso nos três caminhos de exclusão do ensaio).
- **P28 — O pedido não leva nem promete a multa ao elenco** *(06/10, pela 1b-Q4; reescrita na
  segunda rodada, pela 1b-Q8, Q9 e Q10 = A)*. A multa do cancelamento em cima da hora é o
  Superadmin quem informa, artista por artista, no diálogo de cancelar da 1b — com o cachê da vaga
  ao lado como referência e "faltavam N dias para o evento" —, sem prazo no sistema e sem mexer em
  comissão nem BV. O pedido não pede ao Comercial valor de multa, não a calcula nem a promete; o
  diálogo dele só diz que, se o Superadmin cancelar, é ele quem decide a multa de cada artista
  escalado. Não é pergunta, por três razões: você já decidiu quem informa a multa e quando (o
  Superadmin, no ato de cancelar); quem conversa com o elenco é a produção, não quem vende; e o
  Comercial não vê o cachê de cada vaga — no detalhe do evento o cachê só sai para Casting e
  Superadmin (`app/api/agenda_read.py:326-327`, `show_casting` em `:170`) —, então sugerir multa
  por artista abriria a ele um dado que hoje ele não vê. O que a cliente paga ou deixa de receber
  de volta já é a devolução combinada (Q2). O aviso do pedido leva a data e os escalados e é
  urgente em 7 dias ou menos (P7); como a 1b não tem prazo de "em cima da hora" (1b-Q9 = A), não há
  janela a alinhar. Se você quiser que o Comercial sugira a multa no pedido, é um campo por artista
  no diálogo dele — e a decisão de mostrar a ele o cachê de cada vaga.
- **P29 — A recusa só responde a quem pediu** *(segunda rodada de 06/10, pela 1b-Q11 = B;
  ajustada em 13/10 — não há retirada, Q5 = D, e o aviso vai só a Superadmins, Q3 = A)*. Quem o
  cancelamento avisa é a 1b, em todo cancelamento — inclusive o que nasce de um
  pedido: os artistas escalados recebem o e-mail de cancelamento que já existe, e a equipe de
  Ensaio o sino quando havia ensaio marcado; *(13/10, quarta rodada)* e o Casting o sino com o
  pedido de tirar os escalados da escala e avisá-los pelo WhatsApp (1c-Q10; kind
  `evento.cancelado_escala` da 1b, *costura de 13/10, quarta rodada*; o e-mail ao lado do
  WhatsApp ~~é a 1c-Q12, aberta~~ continua, e a remoção pelo Casting não manda o segundo —
  1c-Q12 = A, *quinta rodada*). Na recusa, ninguém além de quem pediu é avisado: os
  outros que sabiam do pedido são os Superadmins, cujo aviso do pedido é dado como lido; a frase
  da faixa (Q1 = B), o selo da agenda e o "Evento em confirmação" do portal (Q4 = C) somem
  sozinhos — como quando um evento sumido volta ao Google, que também não avisa ninguém (303; D24:
  quem fala com o elenco é a produção, no WhatsApp). O "Por que importa" da Q4 dizia isso, e a
  resposta C foi dada sobre ele. Mandar ao elenco um e-mail "o evento continua de pé" na recusa
  seria e-mail novo a gente de fora — agora que o elenco vê o aviso (Q4 = C), é a saída mais
  provável se você quiser: uma linha a mais no fecho.
- **P30 — A resposta "cancelado" leva à tela do evento cancelado** *(segunda rodada de 06/10, pela
  1c-Q4)*. Cancelado, o evento sai do calendário (nenhuma visão, nem a busca), das listas e do
  portal; ver cancelados passa a ser coisa da página de Cancelamentos. A resposta a quem pediu
  continua nascendo com `entidade` e com link para a tela do evento — é onde a 1b mostra o que
  houve (motivo, devolução, retido) e é o que a página de Cancelamentos abre em "Abrir evento"; não
  é calendário nem lista. O texto basta sozinho: "Evento cancelado — <título> (dd/mm)"; num dia
  só, "Dia dd/mm cancelado — <título>: a venda segue nos outros dias"; no 1º dia sozinho, "…: a
  venda passou para o dia dd/mm"; quando o Superadmin cancelou menos do que o pedido, o texto diz
  o que caiu (P17). Quem abre a tela de um cancelado é da 1c — **não** é a confirmação que a
  1c-Q4 abriu (essa é o botão "Mostrar cancelados", a 1c-Q6, respondida A em 13/10: não existe na
  agenda). A 1c o fixou como
  premissa dela (32): abre quem já abre evento hoje, por link, sem gate novo, e o aviso da 2a e o
  card levam link para ela; a 1c-Q7 (13/10: A, com os dados de venda editáveis) fez a tela só de
  consulta, fora os dados de venda — o Comercial que chega pelo aviso lê o que houve. Se a 1c
  mudar a premissa e fechar a tela a quem não alcança a página de Cancelamentos — o Comercial não
  alcança, cenário 17 —, o aviso nasce sem link, como o de "excluído" (P18), e os números do
  cancelamento a vendedora vê no card "Cancelamentos do período" do Dashboard Comercial (1c-Q1 =
  B).
- **P31 — O pedido pendente não tranca o evento** *(segunda rodada de 06/10, pela 1c-Q2 e
  1c-Q5)*. Pedido não é cancelamento: enquanto espera, o evento continua na agenda, na busca, nas
  listas de escolha (formulário, grupo, ensaio, presente 3D) e no portal, e continua aceitando
  escalar e convidar artista, gerar o link de avaliação e pedido de figurino — as recusas da 1c-Q2
  e da 1c-Q5 valem só para o cancelado. É o que acontece hoje (nada além do quadro e da fila lê o
  pedido: `app/api/agenda_read.py:731-739`, `app/calendar/cancel_ops.py`, `models.py` e
  `constants.py`, conferido por `git grep`) e é a mesma regra do dinheiro (P19): o pedido pode ser
  recusado, e trancar o evento durante dias seria cancelar antes da decisão. Quem vai escalar,
  gerar link ou pedir figurino abre a tela do evento e vê o quadro do pedido (todo papel interno,
  seção 2 — com motivo só para Comercial, Financeiro e Superadmin, Q6 = C) e o selo na agenda (Q4
  = C). Se você quiser que o pedido pendente já recuse convite novo a artista (o que manda e-mail a
  gente de fora), é uma regra a mais, da família da 1c-Q5.
- **P32 — A devolução do pedido aparece ao lado da tela de cancelar, sem botão de copiar** *(13/10,
  pela Q2 = B e a D27)*. O dono decidiu que a tela de cancelar vem vazia (D27) e que o pedido leva a
  devolução completa (Q2 = B), "mostrada ao Superadmin ao lado da tela de cancelar". O diálogo da 1b
  lê `deletion_request.devolucao` (e o alcance) do detalhe e os mostra num quadro só leitura ao
  lado dos campos vazios — "O Comercial informou: Parte, R$ 600,00, para <nome>, PIX <chave>" —,
  sem botão "usar o que o Comercial informou": um clique que preenchesse tudo seria a tela vindo
  preenchida por outro caminho. Copiar a chave PIX é selecionar o texto. Se você quiser o botão
  (preenche, e o Superadmin ainda confere antes de cancelar), é uma linha no diálogo da 1b.

## 9. Dependências e encavalamento

**Precisa subir antes: 1b (dinheiro do cancelamento).** O "aprovar" deste item é o diálogo
"Cancelar e devolver o dinheiro" da 1b; a 1b reescreve `cancel_ops.cancelar_evento` (`:254-341`,
onde este item acrescenta três linhas), tira o `EventoMarcadoError` (`:47-62`) do cancelar (na
exclusão ele fica — 1b, seção 4), troca o `ExcluirEventoDialog` (que o banner do pedido abre
hoje, `EventHeader.tsx:436-445`) e muda
`listar_cancelamentos`/`EventosCancelamentosPage` (devolução, retido). Branch deste item nasce da
`main` **depois** do merge da 1b; se a 1b atrasar, este item espera — não há versão útil dele
sobre a regra velha (P2). *(06/10)* Da 1b este item passa a usar também: a checagem de **cachê
pago** e a frase dela (1b-Q4 = B — P26; a 1b expõe a checagem como função do núcleo, para as duas
portas não divergirem); o cancelar do principal que leva **os dias juntos** sem desagrupar
(1b-Q1 = C), cujo laço chama o fecho do pedido deste item em cada dia (P17); e o cancelar do show
que leva **o ensaio junto**, com sino à equipe de Ensaio e e-mail aos artistas escalados (1c-Q3 =
C e 1b-Q11 = B, trabalho da 1b) — sem fecho de pedido no ensaio, que não recebe pedido (P27). O
fecho é deste item e o laço é da 1b: se a 1b subir primeiro, a chamada entra aqui, no mesmo ponto
das três linhas de `cancelar_evento`. *(Segunda rodada de 06/10)* E mais: o cancelar **só do 1º
dia**, que passa a venda ao próximo dia que fica (1b-Q5 = B) — o ponto de extensão também roda
nele e entrega ao fecho o dia que passou a guardar a venda (P17, P30); a tela de cancelar abre sem
o alcance marcado, com o que o Comercial pediu ao lado — *(13/10, Q2 = B)* e também sem a
devolução marcada, com a devolução combinada do pedido ao lado, só leitura (D27, P32); o
`onSuccess` do cancelar e do excluir invalida a faixa, porque fecham pedido (Q1 = B); a multa
ao elenco, artista por artista, no diálogo da 1b (Q8–Q10, P28); e os avisos do cancelamento ao elenco e à equipe de Ensaio (Q11,
P29). *(Costura de 06/10 — dizia que o destino do ensaio do antigo 1º dia era a 1b-Q14, aberta;
a 1b a tirou na conferência dela.)* Quando só o 1º dia cai, o ensaio dele cai junto (1b-Q5 = B,
"cancelado como um dia qualquer"; 1c-Q3 = C), com o sino à equipe de Ensaio, e não passa ao dia
que recebe a venda: a linha do ensaio no diálogo do Comercial, no pedido "só este dia" do 1º dia,
diz isso (seção 4, Frontend).

**Mesmos arquivos, qualquer ordem, com cuidado: 1c (sinalizar e filtrar cancelados).** A 1c
mexe em `SeloSituacao.tsx` pelo cancelado (desde a 1c-Q4 o cancelado sai da agenda; o que sobrar
do ramo `cancelado` é dela — este item desenha o `exclusao_solicitada`),
abre `/events/cancelamentos` ao FINANCEIRO (`navigation.tsx:493-502`, `api_listar_cancelamentos`)
e põe o retido na página; este item renomeia a página e acrescenta o alcance e a coluna da
devolução combinada. Conflitos pequenos e previsíveis; quem subir depois rebaseia. Vocabulário a
fechar com a 1c: "Cancelamentos" como nome da página — a "parte específica do sistema" de ver
cancelados da 1c-Q4, ao lado do card do período e da tela do cancelado —, com os blocos
"Aguardando decisão" (deste item) e "Cancelados" (da 1c). *(Segunda rodada)* Duas coisas daqui
dependem da 1c: **quem abre a tela de um cancelado** decide se a resposta "cancelado" leva link
(P30) — não é a confirmação que a 1c-Q4 abriu (essa é o botão "Mostrar cancelados", 1c-Q6); a 1c
o fixou na premissa 32 dela (quem já abre evento, por link), e a P30 segue; e as recusas da 1c-Q2
e Q5 têm de olhar o cancelamento, nunca o pedido pendente (P31, cenário 37 — a 1c registrou isso na
premissa 31 dela).

*(Crítica de completude, 02/10; conferência de 06/10.)* **Respostas e perguntas de outros planos
que mudam este.**

- **1b-Q1 (venda de vários dias) — respondida C em 06/10.** O pedido é sempre por evento (P17,
  P22) e segue o cancelar da 1b: cancelar o principal cancela os outros dias juntos, sem
  desagrupar — e o laço da 1b que cancela cada dia passa pelo **mesmo fecho do pedido** deste item
  (zerar as colunas, marcar lidos os avisos, responder ao autor), senão sobra pedido com aviso não
  lido em dia já cancelado; e um dia se cancela sozinho, com devolução de parte, fechando só o
  pedido daquele dia. Pedir em outro dia = só aquele dia; no principal, desde a segunda rodada,
  quem pede escolhe (abaixo) (P17). Hoje: 1 principal e 2 satélites no futuro; com os dias
  adicionais da 3b vira rotina.
- **1b-Q5 (cancelar só o 1º dia, mantendo os outros) — respondida B na segunda rodada de 06/10.**
  O 1º dia se cancela sozinho e a venda passa ao próximo dia que fica. Consequência aqui: o pedido
  no principal ganhou a escolha do alcance ("todos os dias" ou "só este dia"), **gravada** com o
  pedido — porque o 1º dia muda e o alcance lido da posição mudaria de sentido —, e por isso este
  item passou a ter migration em qualquer resposta da Q2; com a Q2 = B (13/10), a mesma migration
  leva também a devolução (P17, P15).
- **1b-Q8 a Q10 (multa ao elenco) — respondidas A; 1b-Q11 (aviso do cancelamento) — respondida B,
  na segunda rodada.** A multa é o Superadmin quem informa, artista por artista, no diálogo da 1b,
  sem prazo e sem mexer em comissão nem BV: o pedido não a leva (P28), e o `urgent` do aviso do
  pedido fica nos 7 dias, sem janela da 1b a alinhar (P7). Todo cancelamento avisa os artistas
  escalados por e-mail e a equipe de Ensaio no sino, quando havia ensaio — é da 1b; a resposta a
  quem pediu é deste item, e a recusa não avisa mais ninguém (P29).
- **1c-Q2, Q4 e Q5 — respondidas na segunda rodada de 06/10.** O cancelado sai do calendário, da
  busca, das listas de escolha e do portal, e recusa escalar, link de avaliação e figurino. O
  pedido pendente não é cancelado e fica de fora de tudo isso (P31); a fila e o selo do pedido
  continuam (seção 4, "Pedido pendente não é cancelado"); o link da resposta "cancelado" segue
  quem a 1c deixar abrir a tela do cancelado (P30; premissa 32 da 1c: quem já abre evento).
  *(13/10)* **1c-Q6 = A** (o "Mostrar cancelados" não existe na agenda): nada muda aqui — o
  selo do pedido nunca encontra um cancelado na agenda. **1c-Q7 = A, com os dados de venda
  editáveis** (a tela do cancelado só para consulta, menos valores e pagamentos, inclusive de
  multa): não muda o pedido — no cancelado as colunas do pedido estão nulas, o menu não oferece
  "Solicitar cancelamento" e o `POST` recusa com 409 `cancelado`; a devolução que se corrige ali é
  a que o Superadmin decidiu (1b), não a combinada do pedido. **1c-Q1 = B** (a vendedora vê seis
  números no card): é onde o Comercial vê os próprios cancelamentos, se o aviso nascer sem link.
  *(Costura de 13/10)* As quatro perguntas que a 1c-Q7 abriu lá, todas abertas, e o que cada uma
  faz aqui: **1c-Q8** (quem mexe nos dados de venda do cancelado — a devolução inclusive): nada
  no pedido; a devolução que se corrige no cancelado é a decidida, e quem a corrige segue a
  resposta ~~(até lá, só o Superadmin, D36)~~ _(13/10, quarta rodada: **1c-Q8 = A**, só o
  Superadmin)_. **1c-Q9** ~~(o motivo e o autor do **cancelamento** só
  para Comercial, Financeiro e Superadmin?)~~ _(13/10, quarta rodada: **= A**, "apenas para os
  comercial, financeiro e admin mesmo")_: é o par da 2a-Q6 = C, que fechou o motivo do
  **pedido** com a mesma flag (`show_comercial`); ~~com a A de lá, o Comercial que chega pelo aviso
  "cancelado" continua lendo o motivo; com a C, Casting e os outros papéis passam a ler no
  cancelado o motivo que não liam no pedido~~ agora as duas portas têm a mesma régua: o Comercial
  que chega pelo aviso "cancelado" (P30) lê o motivo e o autor; Casting, Figurino, Ensaio, Artista
  3D e revendedor não leem nem o do pedido nem o do cancelamento. O motivo do pedido continua
  **não** sendo copiado para o do cancelamento (recado já aplicado na 1b): é o Superadmin quem
  escreve o do cancelamento. **1c-Q10** _(quarta rodada: fluxo novo — "quando cancelado, pede
  para o casting excluir e avisar por WhatsApp")_: o pedido aprovado é um cancelamento como os
  outros, então o Casting recebe, no ato, o sino (`evento.cancelado_escala`, da 1b — *costura de
  13/10, quarta rodada*) e a pendência de excluir e avisar (da 1c),
  e pode tirar da escala no cancelado; **nada a construir aqui** — o fecho do pedido não manda
  nada ao Casting (cenário 34), e enquanto o pedido espera o Casting não é chamado (seção 4,
  "Pedido pendente não é cancelado"). Mudou o texto: o "o que está em jogo" do diálogo do pedido
  (seção 4), o portal, o selo da agenda (o Casting deixa de "perder o evento sem aviso"), o "O
  que NÃO fazer" e a P29. O e-mail ao elenco ao lado do WhatsApp é a **1c-Q12**, ~~aberta lá~~
  _(quinta rodada: = A, continua; a remoção pelo Casting não manda o segundo)_ — o
  pedido não depende dela (a frase do diálogo segue a resposta). **1c-Q11 = C** (vendedor,
  acréscimos com o PIX do BV e reembolsos editáveis no cancelado, pelo Superadmin): não toca o
  pedido — a devolução combinada do pedido fica como foi pedida; a que se corrige é a decidida.
- **Premissa 19 da 1c (o Financeiro lê a página de Cancelamentos inteira).** Com ela o Financeiro
  lê `pendentes`, e com a Q2 = B lê ali nome e PIX da devolução combinada — coerente com a P20
  (`show_financeiro`) — e, com a Q6 = C, o motivo e o autor. Nada a mudar aqui; fica dito para os
  dois planos não divergirem. Ele **não** vê a faixa (Q1 = B: só Comercial e Superadmin).

**Da 303 (em produção), o que reaproveita e o que altera.**

- Reaproveita sem tocar: kind/produtor/dedupe (`notificacoes_ops.py:309-340`),
  `marcar_lidas_por_entidade` (`:412`), `apagar_por_entidade` em `_delete_event`
  (`routes.py:353`), `preso_ao_evento` (`sumico_ops.py:175-204`), `situacao`/`situacao_desde`
  (`models.py:425-447`), o `GoogleFalso` do verify (`verify_303.py:274`), o padrão de resposta
  com o detalhe (`agenda_write.py:588-622`), o `ConfirmDialog` e o canal `aria-live` do
  cabeçalho.
- Altera *(13/10: as três, pelas respostas)*: o endpoint da faixa e `FaixaSumidosGoogle` (Q1 = B
  — chave e frase novas ao lado das do sumiço, sem mudar o gate nem as chaves de hoje),
  `em_confirmacao` do portal (Q4 = C) e `situacao`/`situacao_desde` (Q4 = C: o satélite vê o
  pedido de todos os dias do principal — 1b-Q1 = C, alcance gravado desde a segunda rodada). Nunca:
  `limpar_mes`, `marcar`/`desmarcar`, `devolver_ao_google`.
- O `verify_303.py` continua obrigatório como regressão (cenário 12 pelo alias de rota).

**Da 272 (notificações):** catálogo e `emitir()` como estão; dois kinds e dois produtores. Sem
mudança de tabela, endpoint ou painel; só o mapa de ícones.

**Outros itens do backlog.**

- **2b (EducaManto: tipo + equipe)** — sobe na mesma onda; toca criação de evento e vagas, não o
  cabeçalho nem `cancel_ops`. O corpo do aviso usa `preso_ao_evento`, que já desconta o técnico
  automático; vagas EDU novas entram na contagem de escalados como qualquer vaga com talento.
- **4a (aniversariantes), 4b (checklist do coordenador), 4c (acessórios)** — abas do evento e
  portal; o 4b mexe no payload do portal ao lado de `em_confirmacao` (`portal_ops.py:321`):
  chaves opcionais dos dois lados, sem conflito de contrato.
- **3a (BV ao evento), 3b (desconto e dias)** — `EventCreatePage`, orçamento, `calculate_quote`;
  nada em comum. Se a 3b criar dias adicionais como satélites, o pedido em satélite continua
  aceito e vale só para aquele dia (P17); o cancelar da 1b leva os dias juntos ou um a um, sem
  desagrupar (1b-Q1 = C, que responde também a 3b-Q6), inclusive só o 1º, com a venda passando ao
  próximo dia que fica (1b-Q5 = B, segunda rodada). As respostas de 06/10 da 3a (BV na
  calculadora, PIX de quem recebe o BV) não tocam o pedido: o BV do cancelado é da 1b (1b-Q2).
- **5a (luminária), 6a/6b (marketing)** — sem arquivo em comum.
- **Migration**: 1b tem duas tabelas; este item, uma migration com duas colunas em
  `calendar_events` — o alcance e a devolução (13/10, Q2 = B; era "no máximo uma coluna, só com
  Q2" até 06/10). Entra na fila de migration de `calendar_events` do `ENCAVALAMENTO.md`.
  `down_revision`
  encadeado depois do head da 1b; nunca autogenerate (dívida 23: `flask db check` acusa drift em
  seis tabelas e o `startCommand` roda `upgrade`).

## 10. Esteira e tamanho

**Nível 1** (constituição VI): endpoint novo (`/pedido-cancelamento`, dois verbos — o `DELETE` só
do Superadmin), kind novo no sino, chave nova na faixa, estado novo nas telas (selo, banner,
diálogo, página, faixa), migration (duas colunas: o alcance e a devolução — Q2 = B) e duas
superfícies (ERP e portal — Q4 = C). Não é hotfix da 224: muda contrato e comportamento.

**Comandos**: `/speckit-specify` (o número nasce aqui, com o `feature.json` apontando para a
pasta) → `/speckit-clarify` (Q1–Q6 respondidas em 13/10; as confirmações Q7 e Q8 saíram na
conferência de 13/10 — nenhuma aberta; o clarify só confirma) →
`/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo) →
`/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões → docs → merge quando
o dono pedir.

**Tamanho M**, com o porquê: ~6 arquivos de backend (`cancel_ops`, `notificacoes_ops`,
`agenda_write`, `agenda_read`, `portal_ops` [Q4], `models` + migration [Q2]) e uma linha de
Jinja; ~9 do app interno (cabeçalho, diálogo renomeado, página, três `lib/*`, `NotificacaoItem`,
`SeloSituacao`, faixa [Q1]); nenhum arquivo da SPA do portal; 5 docs. Nenhum cálculo de dinheiro.
Estimativa de tarefas: Setup 3 · Foundational (ops + kinds + rotas + alias + esqueleto do verify
com o dublê) 12 · História "o Comercial pede" 10 · História "o Superadmin decide, recusa, o autor
retira" 10 · História "a equipe vê" (banner, fila, selo, sino, portal) 10 · Polimento, docs e
convergência 8 — **~53 tarefas**, contra 148 da 303. *(Conta de 01/10, superada pelos dois
parágrafos abaixo: ~61 depois da crítica de 02/10 e ~67 depois das respostas de 06/10.)*

*(Crítica de completude, 02/10 — a conta bate com o desenho?)* Bate com o desenho **como estava**,
e não diz para qual combinação de respostas vale: pelas fases, inclui a retirada (Q5 ≠ D) e o
selo com o portal (Q4 = C); não inclui a faixa (Q1 = B/C), o lembrete (Q1 = D), a Q6, e é vaga
sobre a devolução (Q2). O que esta crítica acrescentou custa, em qualquer resposta, **~8 tarefas**
(claim de concorrência nos quatro fechos, exceções com `codigo`, regra do `DELETE`, resposta da
P18 no lugar certo, saída do ENSAIO, 409 na tela, cenários 22–27) → **~61**. Por resposta: Q2 =
B/C **+9** (migration e o ensaio dela, validação, P20 nos dois serializadores, quarta coluna nas
quatro saídas, coluna na fila, campos no diálogo, cenário 28); Q1 = B/C **+5**; Q1 = D **+4**;
Q6 = B/C **+3**; Q4 < C ou Q5 = D **tiram** 2 a 6. Com as recomendações (Q1 A, Q2 B, Q4 C, Q5 A,
Q6 B): **~73 tarefas**; teto perto de 80. Continua **M** — nenhum cálculo de dinheiro, no máximo
uma coluna —, mas o "~53" do cabeçalho subestima a entrega recomendada em mais de um terço, e os
arquivos são ~7–9 de backend e ~12 do app interno (não ~6 e ~9).

*(Respostas de 06/10/2026 — o que mudou na conta.)* Em qualquer resposta, **+6**: as recusas
`ensaio` e `cache_pago` no núcleo, com a chave `pedido_bloqueado` no detalhe e o item desabilitado
no menu (3); o fecho do pedido como função própria, chamada pelo laço da 1b em cada dia (1); o
alcance no grupo e os ensaios no diálogo e no aviso (2); os cenários 31–34 e a conferência de tela
(2); menos a "saída do ENSAIO" da conta de 02/10, que virou a recusa (−1), e menos os três
caminhos de exclusão do ensaio, que saíram (−1). Mínimo **~67**. Com Q4 ≥ B, **+3** (o satélite
vê o pedido do principal em `situacao`, o resumo carrega o principal sem N+1, cenário 35; com
Q4 = C, mais a condição no portal). Se a 1b-Q5 permitir cancelar só o 1º dia, **+1 a 2** (a
escolha do alcance no pedido do principal, P17). Com as recomendações: **~80 tarefas**; teto
**perto de 90**.
Arquivos: **~7–8 de backend** (os três do ensaio saíram; `models` entra também com Q4 ≥ B) e
**~12 do app interno** (nenhum arquivo novo: menu, diálogo e `lib/agenda.ts` já estavam na
lista). Continua **M**, no alto da faixa — nenhum cálculo de dinheiro (a checagem de cachê pago é
da 1b, importada), no máximo uma coluna. O cabeçalho foi atualizado para estes números.
*(Superado pelo parágrafo abaixo.)*

*(Segunda rodada de 06/10/2026 — o que mudou na conta.)* O "+1 a 2" que a P17 previa para a
escolha do alcance no 1º dia ficou curto: escolher pede gravar, gravar pede coluna, e o alcance
gravado muda também o selo e o portal do grupo. Em qualquer resposta, **+5**: o alcance no núcleo
— validação `fields.alcance`, gravação, zerado nas saídas, cachê pago pelos dias que ele cobre — e
no detalhe, na fila e no aviso (2); a escolha sem opção marcada no diálogo do 1º dia, o alcance no
banner e ao lado da tela de cancelar da 1b, as linhas do e-mail ao elenco e da multa (1); o fecho
no 1º dia cancelado sozinho, com o dia que passou a guardar a venda e o texto da resposta (P30)
(1); os cenários 36 e 37 e a tela do 1º dia (1). Com **Q2 = A**, mais **+2**: a migration que
antes não existia (arquivo, ensaio `upgrade → downgrade → upgrade`, modelo); com Q2 = B/C ela já
estava na conta e só ganha uma coluna. P28 a P31 são regra escrita e texto de tela, sem tarefa
própria. Mínimo ~67 → **~74**; com as recomendações (Q1 A, Q2 B, Q4 C, Q5 A, Q6 B) ~80 →
**~85**; teto perto de 90 → **perto de 95**. Arquivos: os mesmos **~7–8 de backend** (`models` e a
migration passam a entrar sempre) e **~12 do app interno**. Continua **M, no teto**: nenhum
cálculo de dinheiro (cachê pago, multa e a passagem da venda ao próximo dia que fica são da 1b),
nenhuma tabela nova, uma ou duas colunas, um domínio só (agenda e sino). O cabeçalho foi atualizado.
*(Superado pelo parágrafo abaixo.)*

*(Respostas deste plano, 13/10/2026 — a conta com as respostas de verdade.)* Parte dos ~85 "com
as recomendações" (Q1 A, Q2 B, Q4 C, Q5 A, Q6 B) e troca o que o dono escolheu diferente:
**Q1 = B** em vez de A, **+6** — a contagem dos pedidos no núcleo e a chave no endpoint da faixa
(1), a segunda frase com a lista e o link de cada evento no componente, as duas frases numa linha
de 40 px e a visibilidade que soma `pedidos` (2), a invalidação da faixa nos hooks daqui e o
recado ao `onSuccess` da 1b (1), os cenários 2, 18b e 30 (1), a tela em 1280 e 375 px como
Comercial e Superadmin (1); **Q5 = D** em vez de A, **−3** — saem `retirar_pedido`, o hook e o
botão, e a regra "um `DELETE`, dois sentidos"; o cenário 9 vira "deve falhar" sem custo a mais;
**Q6 = C** em vez de B, **0** — o mesmo corte, só que pela flag `show_comercial`, que já existe
(B precisaria de um teste novo só para o revendedor); o cenário 18a com prova por mutação cabe na
tarefa do corte; **Q2 = B** e **Q4 = C** eram as recomendadas, **+1** pelo que a costura de 13/10
acrescentou (o alias aceitando o corpo velho sem devolução, `venda_nova` no pedido de um dia só).
As confirmações novas saíram na conferência de 13/10 (as respostas já as decidem): a do portal
no Histórico fica como no sumiço, **0** (a linha não ganha condição de data); nome, PIX e o novo
valor da venda obrigatórios, **+1** (a validação e o "deve falhar" do cenário 28). Total: **~89
tarefas**, contra 148 da 303. Arquivos: **~8–9 de backend** (entra `app/api/agenda.py`, o endpoint da
faixa; sai `app/calendar/sync.py`, que só existia para o lembrete da Q1 = D) e uma linha de
Jinja; **~13 do app interno** (`lib/sumidosGoogle.ts` passa a contar sempre); nenhum da SPA do
portal; 5 docs. Continua **M, no teto**: nenhum cálculo de dinheiro, nenhuma tabela nova, duas
colunas, um domínio (agenda e sino) com uma linha no portal. O cabeçalho foi atualizado.

**Migrations**: 1, escrita à mão, com duas colunas no mesmo arquivo — o alcance e a devolução
(13/10, Q2 = B; a Q5 = D não acrescenta nada) —, ensaiada `upgrade → downgrade → upgrade` no
`manto_local`.

**Scripts no Shell do Render**: nenhum. Não há pedido antigo para migrar (zero na 224) e o alias
de rota dispensa janela de compatibilidade manual.

**Deploy**: em lote com a onda 2 (2b), à noite, **depois** de a 1b estar em produção e conferida
(o primeiro cancelamento real pela 1b antes de abrir a porta do pedido). Backend e frontend
sobem no mesmo push; os campos novos de payload nascem opcionais e o alias de rota cobre o
bundle velho nos ~60 s de troca. Conferência pós-deploy: `POST /api/auth/login` + um `GET` de
detalhe com JSON (não o `/health` público), sino do Superadmin com o kind novo depois do primeiro
pedido real, a faixa com a chave `pedidos` (`pode_ver: true` para Comercial e Superadmin), e
`verify_303`-style sonda de que nenhum ciclo de sync mudou ("Sumiços: …" igual).
Depois do deploy, o dono orienta a equipe: "cancelou com a cliente? Solicitar cancelamento no
evento, não apagar no Google, com o que foi combinado de devolução (quanto, nome e PIX de quem
recebe); venda de vários dias: no 1º dia, escolha todos os dias ou só ele, e nos outros dias peça
em cada um que cai; evento já realizado com cachê pago: Devolução a cliente em Gastos Extras; a
multa ao elenco não vai no pedido — quem decide é o Superadmin ao cancelar; a cliente voltou
atrás? avise o Superadmin, que recusa o pedido — quem pediu não desfaz sozinho" (P17, P26, P28,
Q2, Q5) — substitui a orientação de "O que é do dono" do PLANO ("usar Solicitar exclusão").

*(Crítica de completude, 02/10.)* "No mesmo push" não é "ao mesmo tempo": são dois serviços no
Render, cada um com a sua troca (~1 min de 502), sem ordem garantida — o alias cobre um sentido, e
o outro está em "Deploy cruzado no outro sentido" (seção 4). Sonda que prova a rota nova **sem
escrever**: `POST /api/events/1/pedido-cancelamento` sem sessão responde 401 em JSON no backend
novo (antes do deploy, 404/405) — o mesmo molde usado na 300. Na véspera: recontar em produção
os pedidos pendentes (P21) e os eventos marcados. Rollback: o código velho ignora as colunas
novas, então reverter o merge basta — o `downgrade` não precisa rodar em produção *(13/10: com
duas colunas; a devolução de um pedido pendente, com nome e PIX, fica parada na coluna até o
próximo deploy: o código velho recusa e cancela zerando só as três colunas da 224, e **não** zera
a devolução — com rollback e pedido pendente com devolução, a coluna fica com nome e PIX de um
pedido já decidido até o código novo voltar; recontar antes de reverter e, havendo, anotar para
zerar depois — nunca script no Shell sem o dono)*.

## 11. Conferência

### Conferência de código — 01/10/2026

Refutador de código, base `main` em `f6ad283`. Método: cada `arquivo:linha` reaberto nesta base;
cada "o código faz X" lido na função (não na docstring); cada SQL da seção 3 rodado de novo pelo
atalho `READ ONLY`; cada citação de spec/doc/decisão aberta. O que caiu foi corrigido no lugar
(Edit) e está listado abaixo; o que não deu para conferir ganhou `[não conferido: motivo]` no
próprio bullet. Bloco gravado por partes — se a conferência for cortada, o que está aqui vale.

**Parte 1 — núcleo e API (conferido).** `app/models.py` (colunas, `has_pending_deletion_request`,
`situacao`, `situacao_desde`, comentário da marca), `app/constants.py:569-575`,
`app/calendar/cancel_ops.py` inteiro (`solicitar_exclusao`, `recusar_solicitacao`,
`cancelar_evento`, `listar_cancelamentos`, `EventoMarcadoError`, `pode_excluir`, docstring do
estorno), `app/calendar/sumico_ops.py` (`PresoAoEvento.vazio`, `preso_ao_evento`, `marcar`,
`desmarcar`, `_decidir_candidato`, `limpar_mes`, `faixa_sumidos`), `app/api/agenda_write.py`
(`:85-96`, `:486-674`), `app/api/agenda.py:148-166`, `app/api/agenda_read.py` (resumo, flags,
detalhe, logs), `app/calendar/routes.py` (`:68-69`, `_clear_event_side_tables`, `_delete_event`,
`_log_sync`, `_delete_event_flow`, rota Jinja `/events/<id>/delete`) e o cenário 12 do
`verify_303.py` — todos abertos nesta base. O comportamento afirmado se sustenta: o pedido não
emite aviso, não grava `AuditLog`, sobrescreve o anterior, é aceito em evento marcado; a recusa
só grava histórico; `preso_ao_evento`/`vazio` não leem o pedido (o sync apaga o vazio com pedido
e marca o que tem dinheiro, com ou sem pedido).

Linhas corrigidas no lugar (o conteúdo estava certo, o intervalo não):

- `models.py` `situacao` `:425-437` → `:425-438`; `situacao_desde` `:439-447` → `:440-447`.
- `cancel_ops.py` `listar_cancelamentos` `:344-400` → `:344-405`.
- `routes.py` `_delete_event_flow` `:4214-4249` → `:4214-4248`; `_delete_event` `:309-357` →
  `:309-355`; rota Jinja `:4338-4360` → `:4338-4367`.
- `agenda_read.py` `deletion_request` `:729-738` → `:731-739` (seções 2 e 5); histórico só ao
  Superadmin `:775-776` → `:777-778` (as linhas citadas eram o comentário).
- `sumico_ops.py` `faixa_sumidos` `:533-572` → `:533-571`.

**(retomado em 02/10)** O revisor de 01/10 foi cortado depois de registrar a lista acima e
**antes de aplicá-la**: o texto ainda trazia os intervalos velhos. Reabri cada um nesta base,
confirmei os sete e apliquei no lugar (seções 2, 4, 5 e 9).

**Parte 2 — sino, faixa e régua da 303 (conferido, retomado em 02/10).**
`app/notificacoes/notificacoes_ops.py` (catálogo `:54-58`, destinatários `:62-71`, `emitir`,
`notificar_convite_recusado`, `notificar_evento_sumiu_google`, `marcar_lidas_por_objeto`,
`marcar_lidas_por_entidade` `:412`, `apagar_por_entidade` `:450`), `sumico_ops.py`
(`preso_ao_evento` `:175-204`, a desmarca `:285-287`, o import de topo de
`cancel_ops.total_recebido` em `:37`), `app/api/agenda.py:148-166` e
`app/talent_portal/portal_ops.py:321` abertos nesta base: o conteúdo afirmado se sustenta. Abrir o
evento **não** marca lido o aviso (`marcar_lidas_por_objeto` só é chamado para `form_response`,
`app/api/formularios_admin_read.py:140`) — o aviso do pedido só some na decisão, como o plano
supõe.

**Parte 3 — frontend interno (conferido, retomado em 02/10).** `EventHeader.tsx` (menu
`:346-368`, banners `:408-459`), `SolicitarExclusaoDialog.tsx` inteiro,
`ExcluirEventoDialog.tsx:67-71`, `SumiuDoGoogleBanner.tsx`, `EventosCancelamentosPage.tsx`,
`lib/navigation.tsx`, `App.tsx:99-100`, `lib/eventOps.ts`, `lib/agenda.ts`, `SeloSituacao.tsx`,
`CalendarGrid.tsx`, `DayTimelineView.tsx`, `AgendaListView.tsx`, `NotificacaoItem.tsx`,
`lib/notificacoes.ts`, `FaixaSumidosGoogle.tsx`, `lib/sumidosGoogle.ts` e `AppShell.tsx:166-169`
abertos nesta base. O comportamento afirmado se sustenta (item do menu só desabilita com pedido
pendente; "Recusar solicitação" dispara no clique; a agenda só desenha `sumiu_do_google`; quatro
kinds com ícone, o resto cai em `Bell`; os hooks não invalidam sino, faixa nem agenda).

Linhas corrigidas no lugar (conteúdo certo, intervalo deslocado em 1–3 linhas):

- `EventHeader.tsx` banner do pedido `:425-457` → `:425-459`.
- `SolicitarExclusaoDialog.tsx` `Input` `:71-77` → `:71-76`; texto `:64-66` → `:64-65`.
- `EventosCancelamentosPage.tsx` tabela `:66-116` → `:66-118`; `navigation.tsx` `:493-501` →
  `:493-502`.
- `eventOps.ts` `:174-189` → `:174-188`; `:260-269` → `:260-268`; `:158-189` → `:158-188`;
  `agenda.ts` `:317-322` → `:317-321`.
- `lib/notificacoes.ts` tipo `:19-32` → `:20-33`; `invalidarNotificacoes` `:51-53` → `:54-56`;
  `lib/sumidosGoogle.ts` `invalidarSumidosGoogle` `:69-71` → `:66-68`.
- `notificacoes_ops.py` `emitir` `:111-197` → `:111-195`; `notificar_evento_sumiu_google`
  `:309-342` → `:309-340`; `notificar_convite_recusado` `:252-278` → `:252-276`.

**Parte 4 — Jinja, portal, verify da 303, números e citações (conferido, retomado em 02/10).**

- Números da seção 3: as cinco consultas rodadas de novo pelo atalho `READ ONLY` reproduzem
  linha a linha (0|0|0|0|0|0; a tabela de `audit_logs`; COMERCIAL 3 · SUPERADMIN 3 · FINANCEIRO
  sem linha; os três kinds do sino; 96|82|59|82). As quebras também: `manual_deleted` por papel
  (COMERCIAL 1/3/1, SUPERADMIN 7/3/0; o de agosto é de 04/08), os cinco `auto_deleted` desde 01/08
  (1206, 412, 1265, 1275, 1244, nas datas citadas) e os 730 de 24/07. Nenhum usuário ativo tem
  COMERCIAL e SUPERADMIN ao mesmo tempo (consulta extra: 0) — "3 pedem, 3 decidem" são seis
  pessoas.
- Citações: D1, D18, D21, D35, fato 1, recontagem, linha da onda 2 e "O que é do dono" batem,
  palavra por palavra, com `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:83`, `:100`, `:102`, `:109`,
  `:26-32`, `:61-65`, `:137`, `:160-161`); D24 (`:105`) e D27 (dentro de D25–D29, `:106`) dizem
  o que o plano afirma. `specs/303-…/spec.md:301-308` e `:620`, `docs/04:134-155` e invariantes
  13–17 (`:210-231`), dívidas 23, 76, 84 e 85 do `docs/05`, a 224 em 07/08 com a migration
  `b8e4d27a91f5` e a 272 em 02/09 (`docs/03`), o ciclo das 11:29 de 01/10 sem marcado
  (`docs/03:305-307`), o A5 da pesquisa (`pesquisa/frente-aviso.md:128`), o `GoogleFalso`
  (`verify_303.py:274`), o cenário 12 (`:2377-2383`) e os 44 cenários: conferidos.
- Portal: `em_confirmacao` tem um ponto só no servidor (`portal_ops.py:321`) e três telas que o
  leem (`PortalAgendaPage.tsx:40`, `PortalConvitesPage.tsx:42`, `PortalHistoricoPage.tsx:51`, pelo
  `AvisoEmConfirmacao.tsx:23`); `portal_rating_ops.py:121-124` só filtra cancelado.

Refutado e corrigido no lugar:

- **"Jinja (tela antiga, viva)" / "o Comercial da tela antiga vê um Excluir"** → a tela
  `event_detail.html` está registrada mas **fora do proxy** (`frontend/server.js:253-264`,
  `:298-302`): só abre pelo host do Flask. Corrigido na seção 2; a troca da seção 4/P14 ficou
  marcada como opcional.
- **Lista de decisões da 1b** "(D22–D23, D30–D33, D36)" → "D14, D22–D23, D25–D28, D30, D32–D33,
  D36" (PLANO `:134`; a D31 é da 1c).
- **"os seis endpoints da 224"** (Docs) → os quatro caminhos / cinco verbos que a dívida 84
  lista.
- **Cenário 12 do verify** "semeado com `google_missing_since` à mão … lição do 13d" → marcar
  pelo caminho real com o dublê (a marca à mão fere a invariante 15 e nasce sem o aviso que o
  próprio cenário confere; o 13d ensina outra coisa).
- **P10** "seis serializadores e tipos" / "verify_303" → o valor mora em `constants.py:575` e
  `lib/agenda.ts:11`; o `verify_303.py` não o confere. A premissa fica de pé pelo contrato
  publicado da 303.

**Parte 5 — desenho: o que o código não sustenta como estava escrito (retomado em 02/10).**

- **Q1, "a faixa custa uma chave a mais e uma frase a mais"** → custa mais: a faixa só existe com
  `total > 0`, tem 40 px numa linha, e `useFaixaSumidosVisivel` move a régua de abas do evento e
  as âncoras da Home. Corrigido no "Por que importa" da Q1 e nas seções 4 e 5. **Muda a base da
  Q1** (o custo das opções B e C); a recomendação A sai reforçada, não invertida.
- **P6 / banner, "`ConfirmDialog` com motivo opcional"** → o `ConfirmDialog` não tem campo de
  texto (`confirm-dialog.tsx:11-25`). Anotado na P6 e na seção 4.
- **Núcleo, "evento cancelado → recusa (como hoje)" + tabela de endpoints** → hoje a recusa é
  **400 com `fields.motivo`** (e o `DELETE` sem pedido, 400); os 409 com `codigo` são contrato
  novo e pedem exceção própria. Acrescentado na seção 4, com a ordem que o verify antigo exige.
- **Seção 9, "a 1b tira o `EventoMarcadoError`"** → tira do cancelar; na exclusão ele fica (1b,
  seção 4).
- **P7** — o molde da urgência (`notificacoes_ops.py:265-267`) dá `urgent` também para evento
  passado. Anotado; decisão do plan.

**O que faltava e foi acrescentado.**

- `SumiuDoGoogleBanner.tsx:42-46` — a frase do Comercial no evento marcado, que hoje manda
  "contar ao Superadmin"; consumidor de `can_request_delete` que o batedor não citou (seção 5).
- `CalendarGrid.tsx:78-82` e `DayTimelineView.tsx:124-127` — o texto do tooltip é montado fora do
  `SeloSituacao`; com Q4 ≥ B precisam do mesmo ramo (seção 5). `AgendaListView.tsx:59` herda.
- `DashboardPage.tsx:936` e `EventDetailPage.tsx:188` — leitores de `useFaixaSumidosVisivel`,
  afetados por Q1 = B/C (seções 4, 5 e Q1).
- A rota Jinja `POST /events/<id>/delete` exclui sem `pode_excluir`, com pedido pendente e
  dinheiro (seção 2), e **nenhuma exclusão avisa o autor do pedido** — o aviso com entidade seria
  apagado junto (seção 4, "Excluir"). **Candidato a dúvida ou premissa: fica para o revisor de
  negócio** ("quem pediu fica sabendo da decisão" vale também quando o evento é excluído?).
- Os três chamadores vivos de `/solicitar-exclusao` fora do app (`verify_303.py:2377-2380` e
  `:2575-2577`, `scripts/db/verify_cancelamento_evento.py:135-140`) e a ordem de validação que
  eles exigem; o `verify_299.py:212`, que semeia o pedido pelo modelo (seção 6, item 19).
- Limites do `emitir` (título 200, corpo 500) e a linha única do aviso `info` (seção 4).
- De onde o Comercial lê "o que está em jogo": `data.venda`, `data.pagamentos`, `data.elenco` —
  o `QuadroEmJogo` da 303 lê `kpi`, que o Comercial não recebe (seção 4).
- Caminho de exclusão: o desenho não cria tabela ligada ao evento (no máximo uma coluna em
  `calendar_events`), então **nada entra** em `_clear_event_side_tables`; os avisos saem por
  `apagar_por_entidade`, que não filtra kind. Conferido, sem edição.
- Não editado, só registrado: a seção 4 propõe `requested_by_id` no payload para a tela decidir
  quem vê "Retirar pedido"; o padrão da 303 é o servidor mandar flag ("o front não decide por
  papel, só por flag", `SumiuDoGoogleBanner.tsx:19-21`) — vale pesar no plan. Com os três arquivos
  acrescentados, o "~9 do app interno" do cabeçalho e da seção 10 vira ~12 com Q4 ≥ B; o tamanho
  M não muda. No verify (item 5), "3 Superadmins" é o espelho: o Superadmin descartável do
  próprio verify também recebe o aviso.

**Fechamento (02/10/2026).**

- **Afirmações conferidas**: ~135 (todo `arquivo:linha` das seções 2, 4, 5, 6, 8 e 9; os cinco
  SQL e as quatro quebras da seção 3; as citações de D1, D18, D21, D24, D27, D35, PLANO,
  `spec.md` da 303, `docs/00`, `docs/03`, `docs/04`, `docs/05`, constituição VI e XIII; os planos
  1b e 1c nos pontos que este cita).
- **Refutadas e corrigidas**: 33 — 24 intervalos de linha (partes 1 e 3; conteúdo certo, linhas
  deslocadas) e 9 de conteúdo (parte 4: Jinja "viva", lista de decisões da 1b, "seis endpoints",
  semeadura do cenário 12, P10; parte 5: custo da faixa, `ConfirmDialog`, contrato de erro "como
  hoje", `EventoMarcadoError` na 1b).
- **Não conferidas** (ficam como estão no texto):
  - os números de **produção** citados do PLANO (5 apagados, 56 eventos futuros com R$ 172 mil,
    zero uso em 29/09) e quantos eventos estão marcados hoje — dependem de produção; o plano já
    manda recontar antes do specify;
  - que a tela Jinja responde pelo host do Flask — li o registro da rota e o proxy; não abri a
    produção;
  - `scripts/db/verify_cancelamento_evento.py` "ainda válido" e `verify_303.py` 44/44 — contei os
    44 cenários e li as chamadas, mas não rodei nenhum script (regra da rodada);
  - o nome do botão e o corpo do diálogo da 1b ("Cancelar e devolver o dinheiro") — a 1b ainda é
    plano; conferido só contra `docs/backlog/1b-dinheiro-do-cancelamento.md`;
  - a estimativa de ~53 tarefas — não é fato conferível.
- **Dúvidas da seção 7 com base alterada**: **Q1** (custo real da faixa). Q2, Q3 e Q4 seguem
  com a base que tinham: a coluna JSON da Q2 não entra em tabela lateral; "3 + 3, sem FINANCEIRO"
  da Q3 reproduz; o ponto único do portal e o resumo com `situacao` da Q4 reproduzem — a Q4 só
  ganhou dois arquivos a mais na conta da opção B.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, base `main` em `f6ad283`. Conferido contra as D1–D36 e as "Premissas minhas"
do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:79-127`), a lista do que o dono já contrariou, as respostas
de 30/09 (`specs/303-sync-nao-apaga-venda/spec.md` §Clarifications e
`entregas-2-e-3-rascunho.md:96-110`), os planos 1b e 1c nos pontos em que este se apoia, e o
código onde uma dúvida dependia de um fato. Bloco gravado por partes — o que está aqui já foi
aplicado no texto.

**Conflitos com decisão, corrigidos.**

- **Q2, opção C antiga ("a tela de cancelar já vem preenchida com o que o Comercial informou")**
  reabria a **D27** — "No cancelamento, o valor da devolução à cliente já deve vir preenchido? →
  **Vem vazio**… não dá para cancelar sem escolher" (`entregas-2-e-3-rascunho.md:104-106`).
  Opção **removida**; o "Por que importa" deixou de dizer que a pergunta "mexe na D27" e passou a
  dizer que a tela segue vazia em qualquer resposta. No lugar entrou uma opção C que é escolha de
  verdade (só o quanto, sem nome nem PIX). A recomendação (B) não mudou.
- **Diálogo do Comercial, "escalados lidos de `data.elenco`"** contrariava em silêncio a resposta
  de 30/09 ("a vaga automática do técnico de som nunca conta como escalado"): `data.elenco` traz
  todas as vagas (`agenda_read.py:843`), então o diálogo diria N+1 e o aviso do sino, que usa
  `preso_ao_evento` (`sumico_ops.py:175-204`), N. Corrigido na seção 4: o diálogo usa a mesma
  régua do aviso.

**Dúvida com a base errada, corrigida pelo código.**

- **Q4, opção A antiga ("ninguém além de Superadmin e Comercial: só o banner na tela do evento e
  o sino")** — o código diz outra coisa: o banner do pedido, com motivo e autor, aparece a **todo
  papel interno que abre o evento** (`EventHeader.tsx:425` testa só `event.deletion_request`; o
  detalhe manda o bloco sem gate, `agenda_read.py:731-739`; `GET /api/events/<id>` exige só
  login, `agenda.py:137-145`). O fato foi para a seção 2; a pergunta foi reescrita em torno do que
  está de fato em aberto (o selo na agenda e o aviso no portal), a opção A virou "nada muda fora da
  tela do evento" e o título perdeu o "quem fora Superadmin e Comercial fica sabendo". A
  recomendação (C) não mudou. O jargão (`situacao: exclusao_solicitada`) saiu do texto.

**Premissa que virou pergunta.**

- **P5 → Q5** ("quem pediu pode desistir do pedido sozinho?"). Estava escrita como decidida
  ("o autor pode retirar o próprio pedido… se o dono preferir que só o Superadmin feche pedidos,
  cai") e desenhada em três lugares (núcleo, endpoint, banner). É "quem pode": permissão nova para
  o Comercial, que hoje não zera pedido nenhum. A proposta foi como Recomendado (A); a seção 4
  (núcleo e tabela de endpoints), o cenário 16 do verify e a P5 passaram a depender da resposta.

**O que ficou como premissa (seção 8), e por quê não é pergunta.**

- **P18 — excluir também responde a quem pediu.** Era o ponto que a conferência de código deixou
  para este revisor ("premissa ou dúvida?"). Premissa: a resposta ao autor está em todas as opções
  da Q3, e excluir é uma das três respostas. O aviso nasce sem entidade e sem link; o cenário 11
  do verify e a nota do "Excluir" na seção 4 foram ajustados. O sync e a rota Jinja não respondem.
- **P19 — o pedido não segura dinheiro nem muda relatório.** A frase do diálogo ("até lá o evento
  continua valendo em venda, comissão e Planilha") decide o que acontece com o dinheiro durante a
  espera; conferi se era regra nova escondida. Não é: é o que a 224 já faz e o que a D18 e a
  resposta de 30/09 dizem do evento marcado. Fica escrita como premissa, com o aviso de que
  "segurar pagamento" seria regra nova e item próprio.
- **P20 — quem vê a devolução combinada** (só com Q2 = B/C): segue a régua que a 1b já usa para o
  PIX do cancelado; não abre visibilidade nova. O quadro do pedido chega a todo papel que abre o
  evento (fato novo na seção 2), e sem esta premissa nome e PIX da cliente iriam junto.
- **P21 — pedido que já existir no dia do deploy**: zero hoje; sem aviso retroativo; recontar na
  véspera. O espelho responde, então não é pergunta.

**Cada dúvida, pelo crivo (negócio? o código responde? já decidida? formato? linguagem?).**

- **Q1 (sino ou também faixa)** — fica. É negócio (quão alto o pedido grita). Não reabre a D1
  ("aviso no sino" continua em toda opção) nem a D21, que falou do sumiço e não do pedido; como o
  dono já recusou "só o sino" uma vez, pergunta-se em vez de supor. O "Por que importa" trazia
  seis `arquivo:linha` e nomes de função: reescrito na língua do dono, com o detalhe técnico
  apontado para a seção 4. Opções B, C e D ganharam a diferença que as separa (sempre / só perto
  do evento / lembrete sem faixa).
- **Q2 (devolução combinada no pedido)** — fica, sem a opção que reabria a D27 (acima). "Migration"
  e "coluna JSON" saíram do texto da pergunta (continuam no cabeçalho e na seção 4).
- **Q3 (quem é avisado)** — fica. Ganhou "no sino" no título, perdeu "no espelho", e passou a
  dizer que **ler** a fila é a Q3 da 1c (as duas se cruzam no `ENCAVALAMENTO.md`).
- **Q4 (selo e portal)** — fica, com a base corrigida (acima). A D24 cobre só o evento marcado;
  estender o aviso do portal ao pedido é regra nova, por isso é pergunta e não premissa.
- **Q5 (desistir do pedido)** — nova (acima).
- Nenhuma dúvida era técnica nem estava respondida inteira pelo código; nenhuma foi removida.

**Procurado e não achado (seções 4 e 8).** Reli cada frase que decide regra: segundo pedido
recusado (P4 — a tela já desabilita o botão com pedido pendente, `EventHeader.tsx:361`), pedido
aceito em evento marcado (P3 — já é assim em produção, `spec.md:301-308` da 303), recusa com
motivo opcional (P6 — como hoje), Comercial sem o impacto completo (P11 — como hoje), quem pede e
quem decide (P16 — D1, D21 e a 224), pedido em grupo (P17 — como hoje), sem e-mail (D1), ordem
depois da 1b (P2 — a ordem é do dono, no `ENCAVALAMENTO.md`). Nenhuma muda regra em relação a
hoje ou a uma decisão; ficam premissas. O pedido pendente não entra na régua do sync (cenário 21):
é a régua da 303, decidida e em produção.

**Numeração e ordem.** Não renumerei nem reordenei Q1–Q4: `ENCAVALAMENTO.md` (2a-Q2, 2a-Q3,
2a-Q4, em pelo menos doze pontos), `DUVIDAS.md` e o plano 1c ("Q4 dela") citam esses números, e
este revisor só edita este arquivo — trocar a ordem aqui deixaria os outros apontando para a
pergunta errada. A Q5 entrou no fim, que é o lugar dela (a menos importante). Pela importância, a
ordem de leitura seria Q2 (escopo e migration), Q4 (o que o elenco vê; trava o selo da 1c), Q1,
Q3, Q5.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 2a: título e opções
da Q2 e da Q4, textos da Q1 e da Q3, Q5 nova), `ENCAVALAMENTO.md` e `README.md` ("4 dúvidas" →
5). O que o `ENCAVALAMENTO.md` afirma segue valendo: "2a-Q2 = B ou C cria migration" (as duas
opções novas gravam a devolução no pedido) e "2a-Q4 = C muda o portal".

**Resumo.** Removidas: 0 perguntas (1 opção, a C antiga da Q2). Acrescentadas: 1 (Q5). Viraram
pergunta: 1 premissa (P5). Viraram premissa: 1 ponto pendente da conferência de código (P18) e 3
regras que estavam só no desenho (P19, P20, P21). Conflitos com decisão corrigidos: 2 (D27 na Q2;
resposta de 30/09 sobre o técnico de som no diálogo). Base de dúvida corrigida pelo código: 1
(Q4). **Perguntas na seção 7: 5 (Q1–Q5)**, todas com "Resposta do dono" em branco.

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283`. Pergunta única: o que falta para este plano virar
spec sem surpresa na esteira. Não reescrevi o que existe; cada lacuna foi acrescentada, curta, na
seção certa, marcada *(crítica de completude, 02/10)*, e está listada abaixo. Fatos de código
abertos nesta base antes de citar. Bloco gravado por partes — o que está listado já está no texto.

**Lacunas preenchidas.**

- **Concorrência** (seção 4, núcleo): o 409 `pedido_pendente` não se sustenta com o teste em
  Python de hoje — dois pedidos simultâneos gravam os dois e dobram os avisos. Entrou o claim por
  `UPDATE` condicional (molde `sumico_ops.marcar`), também para recusar/retirar/cancelar.
- **Autor do pedido** (seção 4): ler antes de zerar; autor nulo ou sem acesso não derruba a
  decisão.
- **`DELETE` com dois sentidos** (seção 4): regra de desempate recusa × retirada pelo papel real.
- **Devolução combinada, Q2 = B/C** (seção 4): validação e nomes dos `fields`; nome e PIX fora de
  `EventLog`/`AuditLog`/sino; a quarta coluna zerada nas quatro saídas.
- **Tipos de evento** (seção 4 + P22): evento do Google, passado, satélite, venda virtual, ENSAIO
  e pagamento programado — nenhum era citado; contagens do espelho (17 ensaios, 2 satélites, 1
  principal, 82 da plataforma e 31 do Google entre os 113 futuros).
- **Q1 = D** (seção 4): a opção existia na pergunta e não tinha desenho (produtor periódico).
- **Migration** (seção 4): tipo (`db.Text` com JSON — o modelo não tem `db.JSON`), nome
  provisório, `downgrade`, sem backfill e sem script no Render, head de hoje (`a7c3e91f4d28`).
- **Frontend** (seção 4): tratamento dos 409 novos por `codigo`; deploy cruzado no sentido bundle
  novo × backend velho (404 por ~1 min, aceito, sem gravar resposta estranha no cache); o
  Comercial não tem lista dos próprios pedidos (consequência da Q4, dita ao dono).
- **Portal** (seção 4): as três telas que leem `em_confirmacao`, todas em 375×812; o Histórico
  mostrando "em confirmação" em evento já realizado (a confirmar se Q4 = C); talento do portal
  recebe 401 nos endpoints do pedido.
- **Gêmeos Jinja e caminhos de exclusão** (seção 4, subseção nova): financeiro e `/vendas/` sem
  nada a igualar; `_delete_event_flow` é o núcleo comum das duas portas (onde mora a resposta da
  P18); **pedido em ENSAIO** sai por três caminhos que não apagam o aviso (`delete_ensaio`, o
  gêmeo Jinja e o cascade do pai).
- **Docs** (seção 4): lugares exatos que faltavam — `docs/01` cabeçalho, §2.2, §2.11, §3.13.5,
  §3.15, `:774`, `:1577`; `docs/02` `:217`, `:447`, `:473`, `:1749`; `docs/04` fluxo e invariante
  15; `docs/00` não muda.
- **Texto que mentia, corrigido** (seção 4, tabela de endpoints, e "Por que importa" da Q3): os
  dois diziam que "o Financeiro lê a fila?" era a Q3 do plano 1c. Na 1c isso virou premissa (19)
  na revisão de 02/10, e a Q3 de lá hoje é outra (ensaio de show cancelado). Só a remissão mudou;
  opções, recomendação e resposta da Q3 daqui estão intactas.
- **Arquivos a tocar** (seção 5): `api_delete_event`/`_delete_event_flow` (P18), os três caminhos
  do ensaio e `sync.py` (Q1 = D) — o backend vai a ~7–9 arquivos.
- **Verificação** (seção 6, cenários 22–30 e dois de tela): concorrência (pedir × pedir, recusar ×
  retirar); "deve falhar" para FINANCEIRO, MARKETING, REVENDEDOR_EDUCAMANTO e para a sessão do
  portal (o cenário 15 só tinha Casting, Figurino, Ensaio e Artista 3D), inclusive no alias e no
  `DELETE`; "Ver como"; autor nulo ou desativado; satélite, principal, passado, evento do Google
  e ENSAIO; marcado + devolver ao Google; leitura por papel da devolução (P20) e o PIX fora de
  histórico, auditoria e sino; os cenários condicionais de Q6 e Q1 = D.
- **Premissas novas** (seção 8): **P22** (o pedido vale para qualquer evento não cancelado — tipos,
  origem, data), **P23** (na devolução combinada só o "quanto" é exigido), **P24** (o ator também é
  avisado; `pedido_decidido` não sai quando quem decide é o autor), **P25** (devolver ao Google
  não decide o pedido). Nenhuma muda regra em relação a hoje; a P23 diz como um campo novo valida
  e traz a porta de saída ("se o dono quiser obrigar").
- **Pergunta nova — Q6** (seção 7, no fim, formato completo): quem lê o **motivo** do pedido. O
  bloco `deletion_request` sai sem gate para todo usuário logado, e o REVENDEDOR_EDUCAMANTO (2
  ativos no espelho, parceiro de fora) alcança `/api/events/*`. A revisão de negócio registrou o
  fato na seção 2 e na Q4 ("qualquer papel da equipe interna"), mas o revendedor não é equipe
  interna e restringir é mudar regra — por isso é pergunta, não texto decidido. O desdobramento
  técnico de cada opção está na seção 4 ("Quem lê o pedido no detalhe") e o cenário 29 no verify.
- **E-mail e Google** (seção 4): nenhuma escrita externa nova, logo nenhuma trava nova; mas
  cancelar e excluir (cenários 10 e 11) apagam no Google **sem** trava de ambiente — só com o
  `GoogleFalso`.
- **Encavalamento** (seção 9): o pedido em grupo segue a **1b-Q1** (com B/C, o laço que cancela os
  dias tem de fechar o pedido de cada um); a premissa 19 da 1c faz o Financeiro ler `pendentes`,
  coerente com a P20.
- **Tamanho** (seção 10): o "~53" não dizia para que respostas valia; com os acréscimos desta
  crítica são ~61 no mínimo e **~73 com as recomendações** (teto ~80); arquivos ~7–9 de backend e
  ~12 do app interno. Continua M.
- **Deploy** (seção 10): dois serviços sem ordem garantida; sonda 401 que prova a rota nova sem
  escrever; recontagem da véspera; rollback sem `downgrade`.

**Passei pela lista e não achei lacuna.**

- **Pagamento programado/recorrente**: é gasto da empresa (110/121), sem ligação com o pedido.
- **Evento cancelado**: 409 `cancelado` (cenário 13) e a fila só lista não cancelado — coberto.
- **Evento marcado (303)**: P3, cenários 3, 12 e 21 — coberto; faltava só o "devolver" (P25).
- **Vazio**: fila vazia já tem texto ("Nenhum pedido pendente", `EventosCancelamentosPage.tsx:75`);
  evento vazio com pedido é a P18 e os cenários 11 e 21.
- **Tabela nova no caminho de exclusão**: não há (a conferência de código já tinha registrado).
- **Mobile do app interno**: fora do Princípio X (vale para portal e público); o portal entrou.

**Decisões D1–D36 e respostas do dono**: nenhuma reaberta; nenhuma "Resposta do dono" estava
preenchida (conferido também no `DUVIDAS.md`, bloco 2a) e nenhuma pergunta existente teve opção,
recomendação ou resposta alterada — só a remissão errada da Q3 à 1c.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 2a: Q6 nova; a frase
da Q3 sobre a 1c), `README.md` ("5 dúvidas" → 6) e `ENCAVALAMENTO.md` (2a × 1b-Q1; 2a-Q6 mexe no
mesmo serializador que a P20). O cabeçalho deste plano ("~53 tarefas", "~6 arquivos de backend",
"~9 do app interno") ficou como estava — a correção está na seção 10.

**Resumo.** 20 itens na lista acima: 18 acréscimos (seções 4, 5, 6, 8, 9 e 10 — entre eles 9
cenários de verify e 4 premissas, P22–P25), 1 pergunta nova (**Q6**) e 1 texto que mentia
corrigido (a remissão à "Q3 da 1c", em dois lugares). **Perguntas na seção 7: 6 (Q1–Q6)**, todas
com "Resposta do dono" em branco.

### Respostas do dono aplicadas — 06/10/2026

Nenhuma pergunta deste plano foi respondida; as seis "Resposta do dono" seguem em branco e não
foram tocadas. Três respostas de outros planos mudam a base deste, e foram aplicadas no texto:
**1b-Q1 = C** (venda de vários dias cancela inteira ou só alguns dias, sem desagrupar, com
devolução de parte por dia), **1b-Q4 = B com regra nova** (evento com cachê já pago ao elenco não
se cancela; cancelamento em cima da hora pode gerar cachê-multa ao elenco) e **1c-Q3 = C com
aviso** (o ensaio é cancelado junto com o show, avisando quem o marcou e os artistas escalados —
trabalho da 1b). Fatos de código abertos nesta base antes de citar (`agenda_read.py:70-95`,
`:592-632`, `:789-798`; `models.py:425-447`; `EventHeader.tsx:346-368`; `gastos_write.py:47-77`;
`gastos_ops.py:217-220`, `:296`; `routes.py:63`); contagem nova do espelho, `READ ONLY`: 20 shows
futuros com ensaio ligado (`SELECT e.event_type, count(DISTINCT e.id), count(s.id) FROM
calendar_events e JOIN calendar_events s ON s.parent_event_id=e.id AND s.event_type='ENSAIO' WHERE
e.cancelled_at IS NULL AND e.start_at >= '2026-10-01' GROUP BY 1` → SHOW 20 | 20); 215 eventos com
cachê pago, 0 futuros; 2 satélites futuros (reproduzem os números da 1b e da seção 4).

**O desenho do pedido, ajustado.**

- **O Comercial pode pedir o cancelamento de alguns dias?** Sim, sem desagrupar: o pedido segue
  sendo do evento (sem coluna nova); no 1º dia (o principal) vale para a venda inteira, num outro
  dia vale só para aquele dia; "alguns dias" = um pedido em cada dia. Diálogo, banner e aviso dizem
  o alcance (a tela pelo bloco `group` do detalhe, o aviso pelo servidor); ninguém repete
  "desagrupe antes" (seção 4, núcleo,
  "Tipos de evento", sino e diálogo; P17 reescrita; "O que NÃO fazer").
- **O fecho do pedido** vira função deste item, chamada pelo laço da 1b em cada dia que o cancelar
  do principal leva junto; cancelar um dia sozinho não fecha o pedido do principal (seção 4,
  núcleo; seção 9; invariante nova do `docs/04`).
- **O pedido de evento com cachê pago é recusado na hora?** Sim: 409 `cache_pago` com a checagem e
  a frase da 1b (uma régua só), item do menu desabilitado com a frase pela chave nova
  `pedido_bloqueado` do detalhe; o marcado com cachê pago também (P26, P3; tabela de endpoints;
  menu).
- **Ensaio não recebe pedido**: 409 `ensaio`, item desabilitado — o ensaio segue o show. Fechou a
  "saída do ENSAIO" que o plano deixava ao plan; os três caminhos de exclusão do ensaio saíram da
  seção 5 (P27, P22; "Gêmeos Jinja"; `docs/05`).
- **Cachê-multa em cima da hora** fica com o diálogo da 1b; o pedido não o calcula nem o promete
  (P28; "O que NÃO fazer").
- **Selo e portal no grupo (só com Q4 ≥ B / Q4 = C)**: o satélite cujo principal tem pedido
  pendente também aparece "Cancelamento pedido"/"em confirmação" — regra dentro de `situacao`, com
  o principal carregado sem N+1 (seção 4, selo e portal; seção 5 `models.py`; seção 9, 303).
- **O diálogo do Comercial** mostra o alcance no grupo e, num show, que o ensaio é cancelado junto
  com aviso a quem o marcou e ao elenco (seção 4, Frontend).

**Perguntas reescritas (base, sem mudar número, opções nem recomendação).** **Q1** (a multa do
elenco em cima da hora pesa na demora); **Q2** (a devolução combinada vale também para o pedido de
um dia só; evento com cachê pago não tem pedido); **Q3** (o aviso a quem marcou o ensaio e ao
elenco é do cancelamento, não do pedido; um aviso por pedido no grupo); **Q4** (o depois da decisão
mudou — o cancelamento avisa —, a pergunta é só a espera; no grupo, o pedido do 1º dia marca todos
os dias). Q5 e Q6 sem mudança de base.

**Perguntas novas: nenhuma.** As três respostas abriram escolhas de desenho, não de regra: o
alcance do pedido no grupo copia o que a 1b faz; a recusa do cachê pago e a do ensaio aplicam a
regra que o dono deu à 1b e à 1c, e cada premissa (P26, P27) traz a porta de saída se ele quiser o
contrário. *(Corrigido na conferência abaixo: a do ensaio não é regra que o dono deu — é premissa,
P27; e o alcance no principal depende da 1b-Q5, aberta.)*

**Texto que descrevia a opção não escolhida, corrigido**: P17 ("quem tranca é o cancelar da 1b,
'desagrupe antes'"); P22 ("ENSAIO aceito… decide o plan"); seção 4 "Tipos de evento" (satélite
"parte de grupo comercial", ENSAIO "aceito como hoje"); "Pedido em ENSAIO" (duas saídas em aberto);
seção 9, 1b-Q1 (condicional A/B/C) e 3a/3b ("o cancelar da 1b é quem exige desagrupar"); seção 5
(três caminhos do ensaio, "~7–9"); cenário 26 do verify (ENSAIO "conforme a saída"); `docs/05`
("a decisão que o plan tomar sobre o pedido em ENSAIO"); Q4, recomendação ("é a produção quem
avisa o elenco" — só vale para a espera); "O que NÃO fazer" (a lista da 1b sem as respostas de
06/10).

**Verificação**: cenários 31–35 (cachê pago; venda cancelada inteira; um dia só; show com ensaio;
alcance do selo no grupo com Q4 ≥ B), cenário 26 reescrito e a conferência de tela do Comercial.

**Tamanho**: mínimo ~61 → **~67**; com as recomendações ~73 → **~80**; teto ~80 → **perto de
90**; ~7–8 arquivos de backend e ~12 do app interno; continua **M**. O cabeçalho, que ainda dizia
"~53" e "~6/~9", foi atualizado.

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 2a: o "Por que
importa" de Q1–Q4 — regerar com `docs/backlog/ferramentas/gerar_duvidas.py`); `ENCAVALAMENTO.md`
(2a × 1b-Q1 deixou de ser condicional; a 2a importa da 1b a checagem de cachê pago e o laço dos
dias juntos chama o fecho da 2a); plano 1b (expor a checagem de cachê pago como função do núcleo;
a frase da recusa precisa dizer quem lança a Devolução quando ainda não há comprovante, P26).

### Conferência das respostas de 06/10/2026

Revisor adversarial, depois do bloco acima. Método: as palavras do dono de 06/10 relidas na linha
"Resposta do dono" e na "Leitura" dos planos 1b (Q1–Q4) e 1c (Q3), e no bloco "Respostas de
06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md`; o plano 1b lido no estado de hoje (já com as
perguntas novas Q5–Q11 anunciadas no resumo e citadas no desenho, `cancel_ops` com
`cache_pago_do_evento` e as recusas `cache_pago`/`ensaio`); cada trecho deste plano que trata de
grupo, cachê pago, multa, ensaio e BV lido inteiro (não por grep de linha). As seis "Resposta do
dono" deste plano seguem em branco e não foram tocadas; nenhuma pergunta daqui ganhou resposta.

**Infidelidades corrigidas.**

1. **Ensaio atribuído ao dono.** O texto dizia "Decidido pela resposta de 06/10 (1c-Q3 = C)" e
   que a recusa do ensaio "aplica a regra que o dono deu à 1c". A resposta diz o que acontece com o
   ensaio quando o show é cancelado ("o ensaio também é cancelado", com aviso a quem o marcou e aos
   artistas escalados); não diz que o Comercial não pode pedir o cancelamento de um ensaio. A
   recusa continua no desenho, mas como **premissa** (P27, com a saída se o dono quiser o
   contrário), apoiada na 1c-Q3 e na recusa de ENSAIO do cancelar da 1b. Corrigido no resumo do
   topo, no núcleo, em "Tipos de evento", em "Pedido em ENSAIO", em "O que NÃO fazer", na P22, na
   P27 e com nota no bloco acima. A frase do 409 `ensaio` passou a dizer como desmarcar só o ensaio
   (equipe de Ensaio ou Casting, `_CAN_ENSAIO`, `routes.py:63`).
2. **"Cancelar só o 1º dia" dado como decidido.** A P17 dizia que isso "não é um verbo da 1b pela
   leitura da 1b-Q1". As palavras do dono ("todos os dias ou apenas alguns") não o excluem, e a 1b
   abriu a pergunta (1b-Q5, em branco). Agora: o desenho segue a recomendada da 1b-Q5 enquanto ela
   estiver aberta, e diz o que muda se o dono permitir (o pedido no principal ganha a escolha do
   alcance, +1 a 2 tarefas). Corrigido na P17, no núcleo, no resumo do topo, na seção 9 (bullet
   novo) e na seção 10.
3. **"A venda diminui" esquecido no pedido de um dia.** A Leitura da 1b-Q1 diz que no corte de um
   dia "a venda diminui"; o cancelar de um dia da 1b exige o novo valor da venda e não aceita
   "Tudo". O plano dizia só que o pedido de um dia "pode trazer uma devolução combinada". Agora a
   devolução combinada (Q2 = B/C) segue a mesma régua no satélite — parte/nada e, se o Comercial
   souber, o novo valor da venda (opcional, P23) —, com o caso no cenário 28.

**Restos contraditórios corrigidos.**

- "O que NÃO fazer": "Não bloquear o pedido em evento marcado" sem a exceção do marcado com cachê
  pago (P3, P26) — exceção acrescentada.
- Q4, "Por que importa": "com B ou C, o selo e o aviso do portal aparecem" — com B não há aviso no
  portal; separado (B = selo, C = selo + portal).
- Q2, "Por que importa": "nele não há pedido" (evento com cachê pago) dito como fato — passou a
  dizer que é a premissa P26 deste plano.
- P28 e seção 9: a janela de "em cima da hora" e a multa ao elenco eram tratadas como algo que "a
  1b fixar"; são perguntas abertas da 1b (Q8 a Q10), e o aviso do cancelamento a quem marcou o
  ensaio é a 1b-Q11 — citadas.
- Recusa de cachê pago no principal: o cancelar da 1b confere cada dia que alcança (extra `dias`);
  o pedido no principal passa a dizer o mesmo (uma régua só).

**Perguntas.** Q2 ajustada: o "Por que importa" e as opções B e C dizem que, num dia só de uma
venda de vários dias, o combinado inclui o novo valor da venda (sem mudar número, recomendação nem
o sentido das opções). Nenhuma pergunta nova: a 1b-Q5 é dependência (pergunta da 1b, não deste
plano), e as duas recusas são premissas com saída. Nenhuma pergunta do agente anterior a remover
(ele não abriu nenhuma).

**Conferido e sem correção**: 1b-Q2 (BV e comissão proporcionais ao retido, na data original — só
em "O que NÃO fazer", certo); 1b-Q3 (não toca o pedido); 1b-Q4 = B (recusa do cachê pago, P26, P3,
frase da 1b, Gastos Extras); 1c-Q3 (o aviso ao ensaio e ao elenco é do cancelamento, Q3 e Q4);
3a (BV e PIX do BV não tocam o pedido, seção 9); fecho do pedido em cada dia cancelado junto;
contagem nova do espelho, `READ ONLY`: 20 shows futuros com ensaio ligado, 16 com o ensaio ainda
por vir (o número da 1b) — os dois números convivem, dito na P27.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Nenhuma pergunta deste plano foi respondida; as seis "Resposta do dono" seguem em branco e não
foram tocadas. Mudam a base deste plano as respostas da segunda rodada da **1b** (Q5 = B, Q8, Q9 e
Q10 = A, Q11 = B) e da **1c** (Q2 = B, Q4 = A com o histórico, Q5 = B), lidas na linha "Resposta do
dono" e na "Leitura" dos dois planos e no bloco "Segunda rodada de 06/10/2026" do
`docs/specs/PLANO_BACKLOG_SETEMBRO.md`. O plano 1c ainda descreve o desenho de antes da segunda rodada
(selo e "Mostrar cancelados"): este bloco segue as palavras do dono, não aquele texto. Bloco
gravado por partes — o que está listado já está no texto.

**Premissas (seção 8).**

- **P17 reescrita (1b-Q5 = B)**: o alcance do pedido passa a ser **gravado**, não lido da posição
  do dia — no 1º dia quem pede escolhe "todos os N dias" ou "só este dia" (sem opção marcada); nos
  outros dias é sempre "só este dia"; sem grupo, a venda inteira. Motivo de gravar: cancelado o 1º
  dia sozinho, o dia seguinte vira o 1º, e um pedido "só este dia" feito nele mudaria de sentido.
  Decidir menos do que o pedido fecha o pedido e a resposta diz o que caiu; o pedido não migra.
- **P15 reescrita**: migration **sempre** (a coluna do alcance); com Q2 = B/C, mais a da
  devolução, no mesmo arquivo. Era "só com Q2 = B/C".
- **P28 reescrita (1b-Q8, Q9 e Q10 = A)**: o pedido não leva, não calcula e não promete multa ao
  elenco — é o Superadmin quem a informa, artista por artista, ao cancelar. **Premissa, não
  pergunta**: o dono já decidiu quem informa e quando; quem fala com o elenco é a produção; e o
  Comercial não vê o cachê de cada vaga (`agenda_read.py:326-327`, gate `show_casting` em `:170`,
  conferidos nesta base) — sugerir multa abriria a ele esse dado. Saída escrita, se o dono quiser.
- **P7**: sem janela de "em cima da hora" na 1b (1b-Q9 = A), o `urgent` em 7 dias fica como está.
- **P27**: o aviso do cancelamento do show com ensaio passou a dizer sino à equipe de Ensaio e
  e-mail aos artistas (1b-Q11 = B), no lugar de "quem o marcou".
- **P29 nova (1b-Q11 = B)** — a recusa e a retirada só respondem a quem pediu; selo e aviso do
  portal somem sozinhos, como no evento que volta ao Google (303, D24). **Premissa, não pergunta**:
  quem é avisado de uma decisão já é a Q3 (que ganhou a frase); o padrão de "sumir sem aviso" é o
  que o dono aceitou para o sumiço; e-mail "evento confirmado" ao elenco fica como saída escrita.
- **P30 nova (1c-Q4)** — a resposta "cancelado" leva à tela do evento cancelado (onde a 1b mostra
  o que houve), com texto que basta sozinho; se a 1c fechar essa tela ao Comercial, o aviso nasce
  sem link. **Premissa, não pergunta**: quem abre a tela do cancelado é a confirmação que a 1c
  abriu; a 2a segue.
- **P31 nova (1c-Q2 e Q5)** — o pedido pendente não tranca nada: o evento continua em todas as
  listas e aceita escalar, convidar, link de avaliação e figurino; as recusas da 1c valem só para
  o cancelado. **Premissa, não pergunta**: é o que o código faz hoje (`git grep` em
  `deletion_request`: só o quadro, a fila, o modelo e a constante leem o pedido) e é a regra da
  P19; trancar seria cancelar antes da decisão. Saída escrita ("recusar convite novo").
- **P19**: aponta para a P31.

**Perguntas (seção 7) — base reescrita, sem mudar número, opções nem recomendação.**

- **Introdução**: as respostas da segunda rodada entram na lista do que não volta aqui.
- **Q1**: a multa ao elenco perto da data é o Superadmin quem informa, artista por artista, sem
  prazo fixo (1b-Q8/Q9); o `urgent` em 7 dias segue.
- **Q2**: o pedido de um dia só vale para **qualquer** dia, inclusive o 1º (1b-Q5 = B) — saiu "não
  só o pedido do 1º dia, que vale para a venda inteira", que descrevia a opção que o dono não
  escolheu na 1b-Q5; a multa ao elenco não entra no pedido em nenhuma opção (P28).
- **Q3**: o elenco (e-mail) e a equipe de Ensaio (sino, se havia ensaio) são avisados pelo
  cancelamento em todo caso (1b-Q11 = B) — saiu "quem marcou o ensaio"; a recusa só volta a quem
  pediu em qualquer opção (P29).
- **Q4**: aprovado o pedido, o evento some do calendário, da busca, das listas e do portal
  (1c-Q4), e Casting e Figurino não recebem aviso do cancelamento (1b-Q11 avisa só elenco e Ensaio)
  — com A, o evento passa de normal a sumido sem sinal na agenda; o e-mail ao elenco sai em
  qualquer opção, então o portal (C) só antecipa; o pedido de um dia só marca só aquele dia,
  inclusive o 1º. A recomendação (C) ficou, pelo mesmo motivo de antes (D24); a frase final dela
  trocou "avisa quem marcou o ensaio" pelo que a 1b-Q11 decidiu.
- **Q5**: cancelar por engano ficou mais caro (e-mail ao elenco, evento some) — reforça a A.
- **Q6**: conferida, base inalterada (o pedido pendente continua visível; a 1c-Q4 trata do
  cancelado, e o selo continua sem motivo).

**Perguntas novas: nenhuma.** Cada ponto que a rodada levantou foi pesado pelo crivo "muda regra,
dinheiro, quem vê ou o que já existe, e o dono ainda não decidiu?": a multa no pedido (P28 — o dono
já decidiu quem a informa); quem mais ouve a recusa (P29 — cabe na Q3, que já pergunta quem é
avisado da decisão, e segue o precedente do sumiço); para onde leva o "cancelado" (P30 — segue a
confirmação aberta da 1c); o pedido pendente diante das recusas da 1c (P31 — mantém o que o código
faz hoje e a P19); o alcance do 1º dia (P17 — o dono decidiu que qualquer dia, inclusive o 1º, se
cancela sozinho; o pedido só espelha). Todas trazem a saída escrita, se o dono pensar diferente.

**Desenho (seção 4).**

- **Núcleo**: `solicitar_cancelamento` ganha `alcance` (coluna nova `deletion_request_scope`,
  `venda` | `dia`; obrigatório só no principal com dia vivo → 400 `fields.alcance`; satélite
  sempre `dia`; sem grupo, `venda`); a checagem de cachê pago olha os dias que o alcance cobre; o
  alcance é zerado em toda saída. Saiu "o alcance é lido do grupo na hora de mostrar, não
  gravado… enquanto a 1b-Q5 estiver aberta" — descrevia a opção que o dono não escolheu.
- **Fecho**: o 1º dia cancelado sozinho passa pelo fecho no antigo 1º dia; pedidos dos outros dias
  seguem com o alcance gravado; o ponto de extensão da 1b entrega ao fecho o dia que passou a
  guardar a venda (para a resposta dizer).
- **Sino**: textos do `pedido_decidido` para um dia só e para o 1º dia sozinho; link do
  "cancelado" conforme a 1c (P30); o sino da 1b à equipe de Ensaio é outro kind.
- **Endpoints**: `alcance` no corpo do `POST`, 400 `fields.alcance`, `alcance` no detalhe e na
  fila.
- **Migration**: sempre uma (o alcance); com Q2 = B/C, mais a coluna da devolução no mesmo
  arquivo; nome provisório `…_pedido_cancelamento_alcance.py`; `downgrade` e "sem backfill"
  reescritos para as duas colunas. Saiu "Com Q2 = A, sem migration".
- **Frontend**: banner com o alcance gravado; a tela de cancelar da 1b abre sem o alcance
  marcado, com o pedido ao lado; no diálogo do Comercial, a escolha do alcance no 1º dia sem
  opção marcada (N e o dia seguinte só de dias vivos — o bloco `group` dá `start_at` de cada
  satélite, `agenda_read.py:615-622`, conferido, mas não diz se o dia foi cancelado); a linha do
  e-mail ao elenco e da multa decidida pelo Superadmin; a do ensaio troca "quem o marcou" por "a
  equipe de Ensaio". Selo: o satélite herda só o pedido `venda` do principal; saiu "o selo
  'Cancelado' é da 1c" (na agenda não há mais cancelado — 1c-Q4). Nota do "Comercial sem lista":
  depois de cancelado, só o sino o leva ao evento.
- **Portal**: o satélite herda só o pedido `venda`; aprovado, o evento some e o elenco recebe o
  e-mail da 1b; recusado, o aviso some sem e-mail.
- **Subseção nova "Pedido pendente não é cancelado"**: responde se a fila e o selo continuam
  fazendo sentido (sim — a fila é a entrada da página que o dono escolheu para ver cancelados; o
  selo é o único sinal da espera na agenda) e reúne P29–P31.
- **Gêmeos, Docs, "O que NÃO fazer"**: "quem o marcou" → equipe de Ensaio e elenco (1b-Q11); as
  colunas novas somem com a linha; `docs/01` §2.2/§2.11 com a coluna do alcance sempre; duas
  invariantes novas no `docs/04`; "não ler o alcance da posição", "não trancar o evento com
  pedido pendente", "não mandar e-mail na recusa", "não pedir multa".

**Arquivos, verificação, dependências, tamanho e cabeçalho (seções 5, 6, 9, 10 e topo).**

- **Seção 5**: `models.py` e a migration passam a entrar **sempre** (era "só se Q2 = B/C");
  `cancel_ops`, `agenda_read`, diálogo, cabeçalho, página, `lib/eventOps.ts` e `lib/agenda.ts`
  ganham o alcance; o selo e o portal herdam só o pedido `venda`. Nenhum arquivo novo.
- **Seção 6**: cenários 1, 5, 26, 28, 32, 33 e 35 com o alcance; cenário 7 conta que a recusa não
  avisa mais ninguém (P29); 34 separa o sino da 1b do aviso do pedido; **36** (só o 1º dia, e o
  alcance que sobrevive à troca do 1º dia — prova de que é gravado) e **37** (o pedido pendente não
  tranca nada; depende também da 1c) novos; conferência de tela com a escolha do alcance e o
  aviso "cancelado" do autor.
- **Seção 9**: a 1b passa a fornecer também o cancelar só do 1º dia (com o dia que guarda a venda
  entregue ao fecho), a multa e os avisos; 1b-Q5 e 1b-Q8 a Q11 deixaram de ser "abertas"; bullet
  novo para 1c-Q1, Q2, Q4 e Q5 (o que a 2a espera da 1c: quem abre a tela do cancelado; recusas
  que olham o cancelamento, nunca o pedido); a 1c "desenha o ramo `cancelado`" virou "o que sobrar
  dele"; migration em qualquer resposta, na fila de `calendar_events`.
- **Seção 10**: Nível 1 com migration certa; parágrafo novo da conta (abaixo); migrations "1,
  sempre"; orientação à equipe com a escolha do 1º dia e a multa fora do pedido; rollback sem o
  caso "sem migration".
- **Topo**: cabeçalho (tamanho, migration, decisões da segunda rodada) e resumo (alcance escolhido
  no 1º dia, multa fora do pedido, pedido pendente normal, cancelado some).

**Tamanho**: mínimo ~67 → **~74**; com as recomendações ~80 → **~85**; teto perto de 90 → **perto
de 95**; ~7–8 arquivos de backend e ~12 do app interno; **M, no teto**. O "+1 a 2" que a P17 de
06/10 previa ficou curto: escolher o alcance pede gravá-lo (coluna), e o alcance gravado mexe também
no selo e no portal do grupo e no fecho do 1º dia (+5 em qualquer resposta; +2 a migration com
Q2 = A).

**Conferido nesta base (`f6ad283`)**: `agenda_read.py:170` (`show_casting` = Casting ou
Superadmin) e `:326-327` (`cache_value` só com `show_casting`) — base da P28;
`agenda_read.py:592-632` (`_group_block`: o principal dá `id`, `title` e `start_at` de cada satélite, em ordem, sem dizer se
o dia foi cancelado; o satélite recebe `satellites: []`); `git grep` de `deletion_request` /
`has_pending_deletion_request` em `app/` e no portal: só `agenda_read.py:731-739`,
`cancel_ops.py`, `constants.py:571` e `models.py` leem o pedido — nenhuma ação de escalar,
convidar, avaliação, figurino ou grupo o consulta (base da P31); rotas de escala e convite em
`agenda_write.py:133`, `:165`, `:215`. Não conferido: o desenho novo da 1c (o plano dela ainda não
reflete a segunda rodada — a 2a depende dela só nos dois pontos da seção 9) e o da 1b para a 1b-Q5
além do que está escrito no plano dela (`group_ops` "passar a venda", ponto de extensão por dia).

**Fora deste arquivo, a atualizar por quem os mantém**: `DUVIDAS.md` (bloco 2a: o "Por que
importa" de Q1–Q5 — regerar com `docs/backlog/ferramentas/gerar_duvidas.py`); `ENCAVALAMENTO.md`
(linha da 2a na tabela: "1 coluna se 2a-Q2 = B ou C; nenhuma se A" → **sempre uma migration**, e
tamanho ~74/~85/~95; o "+1 a 2" da 1b-Q5 = B para a 2a → +5; a linha "1b-Q5 = A ou C" da tabela
de respostas perdeu o objeto; a 2a entra na fila de migration de `calendar_events` em qualquer
resposta); plano **1b** (o ponto de extensão do laço também roda no cancelar só do 1º dia e entrega
ao fecho o dia que passou a guardar a venda; a tela de cancelar mostra ao lado o alcance pedido, sem
marcá-lo); plano **1c** (decidir quem abre a tela de um cancelado — a P30 da 2a segue; as recusas
da 1c-Q2 e Q5 olham `cancelled_at`, nunca o pedido pendente — cenário 37 da 2a).

**Resumo.** Nenhuma resposta deste plano; seis perguntas abertas, todas com "Resposta do dono" em
branco e intactas. Base reescrita em Q1–Q5 (Q6 conferida, sem mudança); recomendações mantidas.
Premissas: P15, P17 e P28 reescritas; P7, P19, P22 e P27 ajustadas; **P29, P30 e P31 novas**.
Perguntas novas: **nenhuma** (cada candidata pesada acima). Cenários novos: 36 e 37.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial, depois do bloco acima. Método: as palavras do dono e a "Leitura" relidas nos
planos 1b (Q1–Q5, Q7–Q11, e as abertas Q12–Q14) e 1c (Q1–Q5, e as abertas Q6–Q7), no bloco
"Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`) e no contexto
da rodada; cada trecho deste plano que trata de grupo, 1º dia, ensaio, multa, aviso, tela do
cancelado, agenda e fila lido inteiro (não por grep de linha). O plano 1c, que o bloco acima dizia
ainda estar no desenho velho, já está na segunda rodada (Q6 e Q7 novas, premissas 28 a 32) e foi
lido assim. As seis "Resposta do dono" seguem em branco e intactas; numeração Q1–Q6 igual.

**Infidelidades corrigidas.**

1. **Pergunta aberta da 1b dada como decidida no diálogo do Comercial.** A linha "se o Superadmin
   cancelar o show, o ensaio é cancelado junto" valia também para o pedido "só este dia" do 1º
   dia. Mas o que acontece com o ensaio do antigo 1º dia quando os outros dias continuam é a
   **1b-Q14, aberta** (passa ao novo 1º dia, cai junto, ou quem cancela escolhe — a 1b segue a C
   recomendada). Agora a linha diz que, nesse caso, segue a resposta da 1b-Q14, com o texto de cada
   opção, e este plano não escolhe (seção 4, Frontend; seção 6, tela; seção 9, bullet da 1b).
2. **P30 atribuía à 1c-Q4 uma confirmação que ela não abriu.** "Quem abre a tela de um cancelado
   … é a confirmação que a 1c-Q4 abriu" — a confirmação que a 1c-Q4 abriu é o botão "Mostrar
   cancelados" (hoje a 1c-Q6, aberta), como diz o PLANO (`:146-147`). Quem abre a tela do
   cancelado a 1c fixou como premissa dela (32: quem já abre evento, por link, sem gate novo —
   e o aviso da 2a leva link para ela); a 1c-Q7, aberta, decide só se a tela fica para consulta.
   Corrigido na P30, na seção 9 (parágrafo da 1c e bullet "1c-Q2, Q4 e Q5") e na subseção
   "Pedido pendente não é cancelado"; o "sem link" ficou como saída, se a 1c mudar a premissa.
3. **"O único lugar de ver cancelados"** (subseção "Pedido pendente não é cancelado" e seção 9):
   o dono disse "uma parte específica do sistema", e o card "Cancelamentos do período" continua
   (1c-Q1 = B; PLANO `:147`), assim como a tela do próprio cancelado. Trocado por "a parte
   específica do sistema", com o card e a tela ao lado.

**Restos de texto velho corrigidos.**

- "A venda passa para o **dia seguinte**" — a resposta da 1b-Q5 (e a Leitura) diz "o **próximo
  dia que fica**", e o dia seguinte pode já estar cancelado. Trocado nos textos que viram requisito
  (corpo do aviso em "Tipos de evento" e no sino, cenário 26) e no resumo do topo, na introdução da
  seção 7, no "Por que importa" da Q2 (só a base), na seção 9 (3b) e na seção 10. Ficaram as
  ocorrências em que "dia seguinte" é só o 2º dia do grupo (P17, núcleo) e as do histórico.
- Agenda depois da aprovação ("sem selo 'Cancelado'", `SeloSituacao`): dita como se o botão
  "Mostrar cancelados" já tivesse saído da agenda. É a 1c-Q6, aberta; o texto passou a dizer que o
  botão é da 1c e não muda o ramo do pedido.
- Seção 10, comandos: "as Q1–Q6 já respondidas neste arquivo" lia como pergunta respondida —
  passou a "respondidas antes do specify; hoje as seis estão em branco".
- Cabeçalho: a 1c-Q1 = B (usada na P30 e na seção 9) entrou na lista das respostas que governam.

**Conferido e sem correção.** 1b-Q5 = B (alcance gravado; a venda e o que vai junto, "com os
mesmos valores e datas", no núcleo, P17 e seção 9; o ponto de extensão da 1b entrega o dia que
passou a guardar a venda — a 1b diz o mesmo, `1b-…md:1027-1031`); 1b-Q8 a Q10 = A (P28: quem
informa a multa é o Superadmin, sem prazo, sem mexer em comissão nem BV; o diálogo do Comercial só
avisa); 1b-Q11 = B (e-mail a todo escalado e sino à equipe de Ensaio só com ensaio, sempre como
trabalho da 1b; P29, Q3, Q4, Q5); 1b-Q1 a Q4 da primeira rodada; 1b-Q7 e a 3a-Q4 (passado quieto)
não tocam o pedido; 1b-Q12 e Q13 (abertas) não tocam o pedido; 1c-Q2 e Q5 (P31 e cenário 37 — a 1c
registrou na premissa 31 dela que toda recusa olha só `cancelled_at`); 1c-Q4 (o cancelado sai do
calendário, da busca, das listas e do portal); 1c-Q1 = B (card da vendedora, P30); 3b-Q1 e Q4 e
1d-Q2 não tocam este plano. P28, P29, P30 e P31 são premissas com saída escrita, não perguntas do
dono travestidas: nenhuma reabre resposta. Cabeçalho, seção 9 e seção 10 batem com o desenho
(tamanho ~74/~85/~95, migration sempre, Nível 1); nenhuma das correções acima muda a conta.

**Perguntas.** Nenhuma nova e nenhuma removida: o agente não abriu pergunta, e as duas que esta
conferência tocou (1b-Q14 e 1c-Q6/Q7) são de outros planos — aqui são dependência. Base de Q1–Q6
conferida; só a base da Q2 mudou ("dia seguinte"), sem tocar opções nem recomendação.

**Fora deste arquivo, a atualizar por quem os mantém**: `ENCAVALAMENTO.md` (a linha do ensaio no
diálogo do pedido "só este dia" do 1º dia depende da 1b-Q14). Nota técnica para o plan, sem
edição: o corpo do cancelar da 1b usa `alcance` `"todos"`/`"so_este_dia"` e a coluna do pedido
aqui grava `venda`/`dia` — dois vocabulários para a mesma escolha; alinhar no plan.

**Resumo.** Plano fiel depois de 3 infidelidades e 4 restos corrigidos; 6 perguntas abertas,
intactas.

### Costura entre planos — 06/10/2026

Conferência cruzada dos 13 planos depois da segunda rodada. As seis "Resposta do dono" seguem em
branco e intactas; nenhuma pergunta nova; cada mudança no corpo está marcada "costura de 06/10".

- **A 1b-Q14 não existe mais.** A conferência da 1b a tirou (o antigo 1º dia "é cancelado como um
  dia qualquer", 1b-Q5; "O ensaio também é cancelado", 1c-Q3), e este plano a dava como aberta em
  três lugares: a linha do ensaio no diálogo do Comercial (seção 4, Frontend), a conferência de
  tela (seção 6) e a dependência da 1b (seção 9). Agora os três dizem: no pedido "só este dia" do
  1º dia, o ensaio **daquele dia** cai junto, com o sino à equipe de Ensaio, e os dos outros dias
  continuam — não passa ao dia que recebe a venda. A frase da tela deixou de ter três versões.
- **N e o próximo dia no diálogo** (seção 4, Frontend): dizia que a tela pularia o cancelado "pela
  `situacao` que a 1c acrescenta a cada satélite"; a 1c, na conferência dela, tirou o dia cancelado
  de `satellites[]` no principal vivo, sem campo novo. Com a 1c no ar, N e o próximo dia saem da
  lista direto; se este item subir antes, o servidor manda os dois prontos.
- **Os dois vocabulários do alcance** (seção 4, núcleo — a nota técnica da conferência acima):
  mapeados `venda` ↔ `"todos"` e `dia` ↔ `"so_este_dia"` no principal agrupado; no satélite e no
  evento sem grupo o corpo do cancelar da 1b não leva `alcance`. A 1b passou a dizer, na seção 9
  dela, que o alcance é gravado no pedido e que a tela de cancelar abre sem ele marcado (o texto
  de lá dizia "vai no corpo do cancelar").

**Conferido e alinhado, sem mudança**: P30 (a resposta "cancelado" leva link à tela do evento) ×
1c, premissa 32 (quem abre evento hoje abre o cancelado, por link) — e a 1b passou a dizer as
mesmas portas; o ponto de extensão do laço também no antigo 1º dia (1b, seção 4 e seção 9);
P31 (o pedido pendente não tranca nada) × 1c, premissa 31; a migration sempre (P15), que a 1b e a
1c agora citam.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

As seis perguntas deste plano foram respondidas (linhas "Resposta do dono" e "Leitura" intactas;
cada uma ganhou uma linha "Consequência no plano"): **Q1 = B, para Comercial e Superadmin** (o
pedido entra na faixa vermelha do topo, que só os dois veem), **Q2 = B** (devolução completa no
pedido), **Q3 = A** (aviso aos Superadmins; decisão a quem pediu), **Q4 = C** (selo na agenda;
"Evento em confirmação" no portal), **Q5 = D** (só o Superadmin fecha o pedido), **Q6 = C** (motivo
e autor só para Comercial, Financeiro e Superadmin). Entraram também as respostas de 13/10 da 1c
que tocam aqui (Q6 = A; Q7 = A com os dados de venda editáveis). Bloco gravado por partes.

**Desenho (seção 4).**

- **Faixa (Q1 = B)**: função da contagem dos pedidos ao lado de `faixa_sumidos`, chave opcional
  `pedidos` no `GET /api/events/sumidos-google` com o **mesmo** gate de hoje (`_ve_faixa_sumidos`,
  `app/api/agenda.py:148-151` — Superadmin ou Comercial, papel efetivo; o Financeiro não vê),
  segunda frase no componente, sempre que houver pedido (B, não C), itens com link para o evento
  (nunca para a fila, que o Comercial não abre), as duas frases na mesma linha de 40 px. Saíram o
  "visível a quem `_can_delete`" e a nota "papel real × efetivo" (o dono quis Comercial também) e o
  bullet "Q1 = D não está desenhada" (lembrete diário).
- **Devolução (Q2 = B)**: obrigatória no corpo do caminho novo (`devolucao.modo`), valores em texto
  decimal, `venda_nova` no pedido de um dia só (nome da 1b), nome e PIX em Tudo/Parte e não
  gravados em Nada; o **alias** aceita o corpo velho sem devolução (senão quebrariam o bundle velho
  e os três chamadores do cenário 19). Zerada nas **três** saídas (recusar, cancelar, excluir).
- **Migration (Q2 = B × Q5 = D)**: **uma**, duas colunas — `deletion_request_scope` e
  `deletion_request_refund` (texto com JSON `{modo, valor, nome, pix, venda_nova}`); nome
  provisório `…_pedido_cancelamento_alcance_devolucao.py`; a Q5 = D não acrescenta coluna (sem
  desistência a guardar) e tira uma saída (eram quatro). Conferido com a **1b** (D27: a tela de
  cancelar segue vazia e mostra ao lado a devolução e o alcance do pedido, só leitura — P32 nova) e
  com a **1c-Q7** (no cancelado as colunas do pedido estão nulas; a devolução editável ali como
  dado de venda é a que o Superadmin decidiu, não a combinada; o cancelado não recebe pedido). O
  rollback ganhou o aviso de que o código velho não zera a coluna da devolução.
- **Sino (Q3 = A)**: era o desenho; a tabela diz "só SUPERADMIN"; nenhum dos dois kinds chega a
  quem a Q6 deixou de fora.
- **Selo e portal (Q4 = C)**: deixaram de ser condicionais (`SeloSituacao`, `situacao` do
  satélite, `CalendarGrid`/`DayTimelineView`, `em_confirmacao`); o portal leva o código, nunca
  motivo nem autor.
- **Sem desistir (Q5 = D)**: saíram `retirar_pedido`, `useRetirarPedido`, o botão "Retirar pedido",
  o `_log_sync("cancel_request_withdrawn")` e a regra "um `DELETE`, dois sentidos"; o `DELETE` é só
  do Superadmin (papel real), sempre recusa, 403 para todo outro — inclusive o autor; o banner do
  autor diz "avise o Superadmin"; a concorrência passou a ser entre dois Superadmins (ou recusa ×
  cancelar), com exatamente um `pedido_decidido`.
- **Motivo no servidor (Q6 = C)**: `reason`, `requested_by` e `requested_by_id` só com
  `show_comercial` (`agenda_read.py:172` — é exatamente Comercial, Financeiro e Superadmin, pelo
  papel efetivo); para os outros, `requested_at` e `alcance`; tipo TS com os três opcionais; o
  histórico (só Superadmin, `:777-778`), o sino, a fila, a faixa e o resumo já ficam dentro do trio
  ou sem motivo. O motivo do pedido não vira o do cancelamento (recado à 1b/1c abaixo).
- "O que NÃO fazer" ganhou três itens (não dar jeito de desistir; não esconder o motivo só na tela;
  não pré-preencher a tela de cancelar). "Pedido pendente não é cancelado", "Onde o Comercial acha
  os pedidos" e Docs (`docs/01` §4.3 sem "autor pode retirar"; invariante "só o Superadmin o fecha";
  contrato da faixa) reescritos.

**Premissas (seção 8).** P4 (pedido novo só depois de recusa), P5 (resolvida: D), P8, P15 (uma
migration, duas colunas), P16 (escrita não muda; leitura ganha os dois cortes com flags que já
existem), P20 (sem "só com Q2 = B ou C"; os outros papéis sem motivo nem autor; saída escrita para
o Comercial ver nome e PIX de colega), P21 (o pedido antigo aparece na faixa), P23 (a confirmar na
Q8), P29 (sem retirada e sem "com Q3 = B"), P30 (1c-Q6 e Q7 respondidas), P31 (Q4 e Q6). **P32
nova** — a devolução do pedido aparece ao lado da tela de cancelar, sem botão de copiar.
**Premissa, não pergunta**: o dono decidiu a tela vazia (D27) e a devolução "ao lado"; a saída
(o botão) está escrita.

**Perguntas novas (seção 7).**

- **Q7 — o "Evento em confirmação" vale também para evento que já passou?** Nasceu da Q4 = C: o
  plano já dizia, desde 02/10, "a confirmar com o dono quando a Q4 for respondida com C". Muda
  quem vê o quê (o artista, no Histórico). Recomendada A (só futuro). Hoje o marcado da 303 sai
  `em_confirmacao` também no Histórico (`portal_ops.py:321` não olha a data) — dito na pergunta.
- **Q8 — nome e PIX são obrigatórios no pedido?** Nasceu da Q2 = B: "Informação completa" escolheu
  o pedido com nome e PIX (B, não C), mas não diz se ele pode sair sem eles — e a P23 dizia que
  não, com "se o dono quiser obrigar". Muda regra (o aviso pode atrasar). Recomendada A (só o
  quanto).
- Pesadas e **não** abertas: e-mail ao elenco na recusa, agora que ele vê o aviso (P29 — a Q4 foi
  respondida sobre um texto que dizia que o aviso some sozinho; saída escrita); outros Comerciais
  verem nome e PIX da cliente (P20 — a Q6 avisava que a devolução seguia restrita; saída escrita);
  o Financeiro fora da faixa (as palavras do dono: "apenas para comercial e superadmin").

**Verificação (seção 6).** Cenário 1 (leitura com devolução), 2 (a faixa para Comercial e
Superadmin, sem motivo nem autor no corpo), 4 (portal, com a Q7), 5 (devolução gravada, PIX fora do
histórico, zero aviso para Comerciais e Financeiro), 7 e 10 (as cinco colunas a nulo), **9 virou
"deve falhar"** (o autor tenta fechar o próprio pedido pelos dois caminhos: 403, nada muda, avisos
não lidos), 14 (o alias aceita o corpo velho; o caminho novo exige a devolução), 16 (Comercial B e
Financeiro não fecham), **18a novo** (Casting, Figurino, Ensaio, Artista 3D, Marketing, revendedor e
o Superadmin em "Ver como: Casting" não leem motivo nem autor — busca no JSON cru, com prova por
mutação), **18b novo** (Casting, Figurino, Ensaio, Financeiro e revendedor não veem a faixa), 22
(dois Superadmins), 24 ("Ver como"), 28, 29 e 30 sem condição (30 é a faixa, no lugar do lembrete
da Q1 = D), 35 e 36 sem "Q4 ≥ B"; tela e portões com a faixa, o banner sem motivo para Casting, o
banner do autor sem botão e a tela de cancelar vazia com o pedido ao lado.

**Seções 5, 9, 10 e topo.** Seção 5: sai `retirar_pedido` e "Retirar pedido", sai `sync.py`, entra
`app/api/agenda.py:154-166`; nenhuma linha "só se Q…". Seção 9: a 1b passa a mostrar a devolução
do pedido ao lado e a invalidar a faixa; 1c-Q6 e Q7 respondidas (nada muda no pedido); o Financeiro
lê motivo e devolução na fila, mas não vê a faixa; a 303 é alterada nos três pontos (não mais "se o
dono pedir"). Seção 10: Nível 1 sem condicionais, comandos com Q7/Q8 abertas, parágrafo novo da
conta, migration de duas colunas, orientação à equipe com a devolução e "avise o Superadmin",
rollback. Topo: cabeçalho (governam as respostas de 13/10; migration; tamanho; estado com Q7 e Q8)
e resumo (as seis respostas; saiu "a maior dúvida aberta é a faixa").

**Tamanho**: com as recomendações (Q1 A, Q2 B, Q4 C, Q5 A, Q6 B) eram ~85; com as respostas, **~89
tarefas** (88 a 90 conforme Q7 e Q8): Q1 = B **+6**, Q5 = D **−3**, Q6 = C **0** (flag já existe),
costura do alias e `venda_nova` **+1**, Q7 com A **+1**. Arquivos: **~8–9 de backend** (entra
`app/api/agenda.py`, sai `sync.py`) e **~13 do app interno**; nenhum da SPA do portal. **M, no
teto**; migration **1, com duas colunas**.

**Conferido nesta base (`f6ad283`, por `git show HEAD:`)**: `app/api/agenda.py:148-151`
(`_ve_faixa_sumidos`: Superadmin ou Comercial, papel efetivo) e `:154-166` (o endpoint: `pode_ver:
false` sem tocar no banco); `app/api/agenda_read.py:155-199` (`_role_flags`: `show_comercial` em
`:172` = Comercial, Financeiro ou Superadmin; `show_financeiro` em `:181`), `:731-739` (o bloco
`deletion_request` sem gate), `:777-778` (histórico só Superadmin); `app/talent_portal/portal_ops.py:318-321`
(`em_confirmacao` só da marca, sem olhar data, com o comentário "vai o código, nunca o motivo");
`components/FaixaSumidosGoogle.tsx:36-41`, `:77`, `:82` (frase, um item = link, altura 40 px);
`lib/sumidosGoogle.ts:15`, `:54`, `:66` (tipo, visibilidade, invalidação). Plano 1b, seção 4 (o
diálogo de cancelar: Tudo/Parte/Nada sem nenhum marcado, nome e PIX só em Tudo/Parte, D27; o nome
`venda_nova` na lista de arquivos) e seção 9 (o bullet da 2a: o que ela usa); plano 1c, seção 7, a
Q7 e a Leitura dela — citados por seção, não por linha, porque os dois arquivos estavam sendo
editados na mesma rodada. Não conferido: o texto exato da frase do cachê pago da 1b (é dela).

**Fora deste arquivo, a atualizar por quem os mantém**:

- **Plano 1b** — o diálogo de cancelar mostra, ao lado dos campos vazios, a devolução combinada do
  pedido (modo, valor, nome, PIX e, num dia só, o novo valor da venda), só leitura, sem botão de
  copiar (D27, P32 da 2a), lida de `deletion_request.devolucao`; não copia o motivo do pedido para
  o motivo do cancelamento; o `onSuccess` do cancelar e do excluir invalida a faixa
  (`invalidarSumidosGoogle`), porque fecham pedido; o laço do cancelar fecha o pedido pela função
  da 2a, que agora zera também a coluna da devolução.
- **Plano 1c** — o `cancellation_reason` do cancelado sai hoje sem gate a todo papel que abre a
  tela (`agenda_read.py:728-730`); com a 2a-Q6 = C o motivo do **pedido** ficou só com Comercial,
  Financeiro e Superadmin — se o motivo do **cancelamento** segue a mesma régua é decisão a pesar
  na 1c (ou na 1b), não aqui _(13/10, quarta rodada: segue — 1c-Q9 = A)_. O Financeiro lê na fila o motivo, o autor e a devolução inteira (P20
  e Q6), mas não vê a faixa.
- **`ENCAVALAMENTO.md`** — linha da 2a: migration "1, com duas colunas (alcance e devolução)";
  tamanho ~89 (88–90); as respostas Q1–Q6 de 13/10 e as abertas Q7 e Q8; a 2a passa a tocar
  `app/api/agenda.py` (endpoint da faixa da 303) e `lib/sumidosGoogle.ts`.
- **`DUVIDAS.md`** — regerar com `docs/backlog/ferramentas/gerar_duvidas.py`: as seis da 2a saem
  das abertas; entram a Q7 e a Q8.
- **4b** (checklist do coordenador) — mexe no payload do portal ao lado de `em_confirmacao`; com a
  Q4 = C e a Q7, a linha da 2a ganha uma condição (sem conflito de contrato).

**Resumo.** Seis respostas aplicadas no desenho, nas premissas, na verificação, no tamanho e na
migration; restos das opções não escolhidas tirados (retirada, lembrete diário, faixa só do
Superadmin, "só se Q…"). **Duas perguntas novas**: Q7 (portal em evento que já passou) e Q8 (nome e
PIX obrigatórios). Tamanho ~89 tarefas, M no teto; migration 1, com duas colunas.

### Conferência das respostas de 13/10/2026 (terceira rodada)

Revisor de fidelidade, contra as palavras do dono (linhas "Resposta do dono" e "Leitura" intactas;
mexi em duas linhas "Consequência no plano", Q2 e Q4, que são do aplicador).

**Fiéis, conferidas no plano inteiro.** **Q1** — o Financeiro fora da faixa é à letra ("apenas
para comercial e superadmin, para não gerar pânico em todo o time"); o gate `_ve_faixa_sumidos`
(Superadmin ou Comercial) é exatamente isso, e o Financeiro lê os pedidos na fila (1c), sem
faixa. **Q3** — só Superadmins no aviso; decisão só ao autor. **Q5 = D** — nenhum resto de
retirada no desenho, nos arquivos, na verificação nem na conta (o "o autor retira" que sobra é da
conta de 01/10, marcada como superada). **Q6 = C** — `show_comercial` conferido em
`app/api/agenda_read.py:172` (`git show HEAD:`): Comercial, Financeiro ou Superadmin, papel
efetivo — o trio da resposta.

**Infidelidades corrigidas — duas perguntas que as palavras do dono já respondiam (saíram):**

- **Q8 (nome e PIX obrigatórios?)**. A Q2 tinha três opções; o dono escolheu B, "Informação
  completa", contra a C, "só o quanto … sem nome nem PIX". A Q8 recomendava (A) justamente o pedido
  só com o quanto e nome/PIX opcionais — a opção não escolhida de volta, como recomendação. E a P23
  mantinha nome e PIX opcionais "até a resposta". Aplicado: em Tudo e Parte, nome e PIX
  obrigatórios (400 `fields.devolucao_nome`/`devolucao_pix`); no pedido de um dia só, o novo valor
  da venda também obrigatório (400 `fields.devolucao_venda_nova`) — a opção B lista os dois. Onde:
  resumo do topo, seção 4 (validação da devolução, o pedido de um dia só, tabela do `POST`, campos
  do diálogo com o botão só habilitado completo), P23 reescrita, cenário 28 (os "deve falhar" de
  nome/PIX e de `venda_nova` ausente), seção 10 (comandos e conta). O alias `/solicitar-exclusao`
  segue aceitando o corpo velho por um deploy (compatibilidade, não regra).
- **Q7 (o aviso do portal em evento que já passou?)**. A opção C escolhida diz "… no portal
  enquanto o pedido estiver pendente, **como no sumiço**", e as palavras do dono não põem exceção
  ("os escalados veem 'evento em confirmação'"); o sumiço mostra o aviso também no Histórico
  (`app/talent_portal/portal_ops.py:321` não olha data; `PortalHistoricoPage.tsx:51` desenha o
  aviso — conferidos por `git show HEAD:`). A Q7 recomendava (A) tirar o Histórico, que amacia a
  resposta. Aplicado: a linha do portal **não** ganha condição de data. Onde: resumo do topo,
  seção 4 (Portal, dois trechos), seção 5 (`portal_ops.py`), Docs (`docs/01` §3.15), cenário 4,
  portões, seção 10.

Os blocos da Q7 e da Q8 saíram da seção 7 (os números não se reaproveitam, como a 1b fez com a
Q14); a introdução da seção 7 e as linhas "Consequência" da Q2 e da Q4 dizem por quê.

**Restos corrigidos.** Cabeçalho ("~89 tarefas, 88 a 90 conforme Q7 e Q8" → "~89"; estado
"duas confirmações abertas" → "nenhuma dúvida aberta"); seção 10 (`/speckit-clarify` sem
abertas; a conta: Q7 sai com 0, a obrigatoriedade entra com +1 — total ~89, igual).

**Perguntas ajustadas.** Nenhuma aberta neste plano. Nenhuma decisão de negócio nova sem pergunta
achada: P20 (outros Comerciais não veem nome e PIX da cliente de um colega) estava dita ao dono no
"Por que importa" da Q6, que ele respondeu; P32 (sem botão de copiar) segue a D27.

**Fora deste arquivo** (corrige o bloco anterior): `DUVIDAS.md` — regerar; a 2a **não** tem
abertas (a Q7 e a Q8 não entram). `ENCAVALAMENTO.md` — linha da 2a: tamanho ~89, sem "88–90" e
sem abertas. 4b — a linha do `em_confirmacao` da 2a **não** ganha condição de data.

**Fiel**: sim, depois destas correções.

### Costura entre planos — 13/10/2026

Conferência cruzada dos 14 planos (o **1e** é novo) depois da terceira rodada. Linhas "Resposta
do dono" e "Leitura" intactas; nenhuma pergunta aberta aqui (a Q7 e a Q8 saíram na conferência
acima) nem nova. Mudanças marcadas "costura de 13/10".

- **As perguntas que a 1c-Q7 abriu na 1c** não estavam citadas aqui. Entraram na seção 4 (a
  devolução do cancelado se corrige por quem a **1c-Q8** disser; até lá, só o Superadmin) e na
  seção 9 (bullet das respostas da 1c): a **1c-Q9** é o par da 2a-Q6 = C (o motivo do
  cancelamento × o do pedido, mesma flag `show_comercial`); a 1c-Q10 e a 1c-Q11 não tocam o
  pedido.
- **A 2a sem pergunta aberta — conferido nos outros planos.** A 1b (seção 9, bullet da 2a) diz o
  pedido com a devolução completa (nome e PIX inclusive; num dia só, a venda nova), só leitura, e
  nada sobre o "em confirmação" — bate com a Q7 e a Q8 fora. A 4b (seção 9, 1c/2a) já tinha
  marcado a 2a-Q2 e a 2a-Q4 como respondidas e não põe condição de data no `em_confirmacao` — bate
  com o recado "não ganha condição de data". A 1c cita a 2a-Q1, Q4 e Q6 como este plano as lê.
  Nenhum plano cita a 2a-Q7 ou a 2a-Q8 (busca em `docs/backlog/`).
- **1e e o hotfix da taxa e do vendedor**: não tocam o pedido nem o cancelamento.

**Fora deste arquivo**: `ENCAVALAMENTO.md` — a linha da 2a: ~89, 0 abertas, migration de duas
colunas.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo (Edit; este bloco acrescentado ao fim); código e banco não abertos (nenhuma
citação `arquivo:linha` nova). Lidos o plano 1c (Q8 a Q12, a tabela "Fica livre / Trava" e o
Backend item 11) e a abertura da 1b, já com a quarta rodada. Nenhuma dúvida daqui (as seis já
respondidas; linhas "Resposta do dono"/"Leitura" intactas). Marcas no corpo: "(13/10, quarta
rodada)"; texto superado riscado._

- **1c-Q9 = A** (motivo e autor do cancelamento só para Comercial, Financeiro e Superadmin) — o
  **par da 2a-Q6 = C** fechou-se igual: as duas portas (pedido e cancelado) com a régua
  `show_comercial`. A seção 9 dizia o que cada opção da 1c-Q9 faria aqui; agora diz a régua única
  (o Comercial que chega pelo aviso "cancelado" lê; Casting e os outros, nem num nem noutro). A
  Q6 ganhou a linha "Consequência no plano" e a seção 4 ("Quem lê o pedido no detalhe") e o
  recado à 1c (seção 11, 13/10) dizem que o corte do cancelado é da 1c. Nada a construir aqui; o
  motivo do pedido continua sem ser copiado para o do cancelamento.
- **1c-Q10** (fluxo novo: "quando cancelado, pede para o casting excluir e avisar por WhatsApp")
  — **quando a 2a aprova e cancela**: o pedido aprovado é cancelado pelo diálogo da 1b, então o
  Casting recebe, no ato, o sino da 1b e a pendência "excluir e avisar" da 1c, como em qualquer
  cancelamento; o fecho do pedido não manda nada ao Casting (cenário 34 ganhou a frase: outro
  kind, uma vez). **Enquanto o pedido espera**, o Casting não é chamado ("quando cancelado"); a
  escala é a de um evento vivo e tirar alguém manda o e-mail de remoção de hoje (seção 4, "Pedido
  pendente não é cancelado", bullet novo). Texto corrigido: abertura, o "o que está em jogo" do
  diálogo do pedido (a frase passa a dizer que o Casting tira da escala e avisa pelo WhatsApp), o
  portal (aprovado, o elenco recebe a mensagem do Casting), o selo da agenda (riscado "Casting e
  Figurino perdem o evento sem aviso" — o Casting agora é avisado), "O que NÃO fazer", P29, seção 9
  e a abertura da seção 7. **Não decidido aqui** — e não é pergunta deste plano: se o e-mail de
  cancelamento ao elenco continua ao lado do WhatsApp, e se o de remoção sai quando o Casting tira
  o artista do cancelado, é a **1c-Q12**, aberta (recomendado lá: o do cancelamento continua, o de
  remoção não); a frase do diálogo do pedido segue a resposta. A multa ao elenco pela lista do ato
  (1b) não toca o pedido (P28).
- **1c-Q8 = A** e **1c-Q11 = C** (só o Superadmin mexe na venda do cancelado, inclusive vendedor,
  acréscimos e reembolsos): citadas na seção 9; a devolução **combinada** do pedido não muda — a
  que se corrige no cancelado é a decidida.
- **Conferidas, sem efeito aqui**: 1b-Q15 (DRE do mês do novo 1º dia — o pedido de "só o 1º dia"
  já segue a passagem da venda da 1b), 6a-Q9, 1e-Q1/Q2, 3a-Q7, 3b-Q5/Q9.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual (~89 tarefas; o cenário 34
ganha uma asserção). **Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
nenhuma pergunta aberta aqui. Lidas a 1c-Q9 a Q12 no plano 1c._

- **1c-Q10 × 1c-Q12 — fiel, sem decisão escondida.** Em todos os lugares em que o plano fala do
  aviso ao elenco depois da aprovação (abertura, "o que está em jogo" do diálogo, portal, P29,
  seção 9, bloco acima) o e-mail ao lado do WhatsApp aparece como a **1c-Q12, aberta**, e a frase
  do diálogo "segue a resposta". O e-mail de remoção só é afirmado **durante a espera**, quando o
  evento está vivo (como hoje) — não no cancelado. A multa ao elenco não toca o pedido (P28).
  O sino e a pendência do Casting são o "pede para o casting excluir" da resposta, construídos na
  1b/1c; aqui nada se constrói.
- **Resto corrigido**: o bullet do selo da agenda (seção 4) ainda dizia, sem ressalva, que "o
  cancelamento avisa o elenco (e-mail)" — pela B ou C da 1c-Q12 esse e-mail não sai no ato.
  Ganhou a remissão à 1c-Q12.
- **1c-Q9 = A — fiel**: motivo e autor do cancelamento com a mesma régua do pedido
  (`show_comercial`), dito na Q6 (Consequência), seção 4 e seção 9.
- **1c-Q8 = A, 1c-Q11 = C — fiel**: não tocam o pedido (a devolução combinada fica como pedida).

**Resumo**: 0 infidelidades, 0 decisões viradas pergunta, 1 resto corrigido, nenhuma pergunta
nova. Fiel: sim.

### Costura entre planos — 13/10/2026 (quarta rodada)

_Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono"/"Leitura" intactas; nenhuma pergunta aberta aqui,
nenhuma nova. Marcas "costura de 13/10, quarta rodada"._

- **O sino ao Casting por nome.** O cenário 34 e a seção 9 diziam "o sino da 1b, outro kind";
  agora dizem o kind, `evento.cancelado_escala` (nome provisório da 1b, o mesmo na 1c, 4a e 4b),
  e que ele é **um por dia cancelado** com escalado a avisar, como a 1b o desenha — o cenário 34
  dizia "uma vez por cancelamento", o que num cancelamento de vários dias não bate.
- **Conferido sem mudança**: a **1c-Q12** citada como aberta, com a mesma recomendação, aqui e
  na 1b/1c/4a/4b; a 1c-Q9 = A como par da 2a-Q6 = C nos dois planos; a 1c-Q8 = A e a 1c-Q11 = C
  (a devolução combinada do pedido não muda); a 1b passou a dizer o kind também no bullet da 2a.
  As perguntas novas da rodada (1b-Q16, Q17, 1e-Q4 a Q6, 3a-Q8) não tocam o pedido.

**Fora deste arquivo**: nada.

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

_Só este arquivo (Edit). Código e banco não abertos (nenhuma citação `arquivo:linha` nova).
Nenhuma dúvida daqui estava aberta; linhas "Resposta do dono"/"Leitura" intactas. Marcas
"(quinta rodada)"._

- **1c-Q12 = A** ("Não. Se ele já recebeu o e-mail automático de cancelamento, não precisa do
  e-mail 'sua participação foi cancelada'.") — o e-mail do cancelamento ao elenco continua ao lado
  do WhatsApp do Casting; quando o Casting tira o artista da escala do **cancelado**, o segundo
  e-mail não sai. Os cinco condicionais "1c-Q12, aberta" saíram (riscados, com a resposta ao lado):
  seção 4 — o "o que está em jogo" do diálogo do pedido (a menção ao e-mail **fica**), o portal
  (pedido aprovado), o selo da agenda —, seção 8 (P29, quem o cancelamento avisa) e seção 9 (o
  bullet da 1c-Q10); e o cabeçalho ganhou a linha da quinta rodada. Nada a construir aqui: o e-mail e a condição na remoção são da
  1b/1c. **Não muda**: durante a **espera** a escala é a de um evento vivo, e quem o Casting tirar
  recebe o e-mail de remoção de hoje (seção 4, "Durante a espera") — a 1c-Q12 fala só do cancelado.
- **Conferidas, sem efeito aqui**: 1b-Q16 e Q17, 1e-Q4 a Q6 (comissão), 2b-Q10, 3a-Q8 (reescrita,
  aberta lá).

**Perguntas**: nenhuma nova. **Tamanho**: igual. **Fora deste arquivo**: nada.

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só este bloco (nada no desenho muda)._

- **2b-Q13 = C** — o fornecedor dos técnicos entra no evento EducaManto como a vaga paga "Técnico de
  Som" já preenchida, igual ao SHOW, e a 2b estende a ela o desconto de `preso_ao_evento`
  (`sumico_ops.py:188-195`, hoje só em SHOW). Como o diálogo do pedido e o sino daqui contam os
  escalados pela mesma régua (seção 4, "escalados"), o EducaManto passa a ter o mesmo número sem
  código daqui — a vaga do fornecedor não conta como escalado. Se esta entrega subir antes da 2b
  (ordem A: noite 5 × noite 7), até lá não há EducaManto com essa vaga.
- **2b-Q14/Q15** (ensaio compartilhado) — o pedido não cancela nada sozinho; quem cancela é a 1b.
  Nada aqui. **Tamanho**: igual. **Abertas**: nenhuma nova.
