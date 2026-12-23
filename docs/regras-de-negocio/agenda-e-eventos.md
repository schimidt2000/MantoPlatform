# Agenda e Eventos — regras de negócio

> **Origem:** `docs/04_GUIA_DE_DOMINIOS.md` §1, movido pela feature 359 em 23/11/2026 com o texto
> original (só as remissões internas a outra seção do 04 viraram link). A numeração de dentro
> ("invariante 18", "armadilha 3") continua valendo para quem cita "`docs/04` §1".
>
> Fluxos, invariantes e armadilhas do domínio. Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md);
> telas: [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md); por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md). Arquitetura (§0), núcleo do backend (§7) e frontend
> (§8) continuam no [docs/04](../04_GUIA_DE_DOMINIOS.md).

## 1. Agenda e Eventos

**8.228 linhas.** O domínio mais importante e o de pior distribuição de qualidade.

### Arquivos

| Arquivo | Linhas | O que é |
|---|---|---|
| `app/calendar/routes.py` | 3.910 | ⚠️ **não é um módulo de rotas** — é a camada de ops do domínio disfarçada de Blueprint |
| `app/calendar/event_ops.py` | 1.111 | núcleo de nível-evento (34 funções) |
| `app/calendar/casting_ops.py` | 306 | **padrão-ouro do repositório** — 8 funções, 100% documentadas, zero `request` |
| `app/calendar/observation_ops.py` | 84 | o upload fica no adaptador; o núcleo recebe `file_path` pronto |
| `app/calendar/service.py` | 297 | camada fina sobre a Google Calendar API — **único arquivo que fala com o Google**, zero regra de negócio |
| `app/calendar/sync.py` | 150 | moldura do sync; excelente docstring de módulo |
| `app/calendar/sumico_ops.py` | ~900 | feature 303 — a limpeza do mês (`limpar_mes`), o retrato do que prende o evento (`preso_ao_evento`), marcar e desmarcar "Sumiu do Google Agenda", a reconferência dos marcados, a faixa e a devolução ao Google; chama o Google por atributo de `service` e os helpers de `routes.py` por import tardio |
| `app/calendar/cancel_ops.py` | ~3.330 | features 224 e 306 — o cancelamento inteiro: o ato (`cancelar_evento`, nas quatro formas de `FormaDoAto`), a prévia pela mesma conta (`previa_cancelamento`), o resumo único do cancelado em lote (`resumos_cancelados`), os cancelados do período (fonte da DRE e do Comercial), o BV da Planilha, o "Alterar devolução", as correções que recongelam, a multa ao elenco e o estorno da exclusão (`aplicar_estorno_comissao`). É "folha": no topo só importa `db` e `app.models`; o resto entra por import tardio, para `sumico_ops` e `cobranca_ops` o importarem sem ciclo |
| `app/api/agenda_read.py` | 766 | fonte única do formato JSON de leitura (sem rotas) |
| `app/api/agenda_write.py` | 1.437 | 41 rotas, 56 funções, **zero sem docstring** — melhor arquivo do domínio |
| `app/api/agenda.py` | 167 | 8 rotas de leitura |

**Mapa de `routes.py` por faixa de linha** (o arquivo não tem docstring nem índice):
`63-323` helpers de mês/sync/exclusão · `325-348` **OAuth Google (as únicas 2 rotas vivas)** ·
`349-474` views `/agenda` (mortas) · `475-1583` os 23 handlers `_handle_*` + record helpers
financeiros · `1585-1610` o dict `_EVENT_ACTIONS` · `1613-1921` `event_detail` (305 l.) ·
`1922-1953` parsers de título · `1954-2148` conflito/notificação/tipo virtual · `2149-2296`
`sync_events` · `2297-2474` talentos que trabalharam, ViaCEP, Google Maps · `2475-2680` ensaio ·
`2682-2967` precificação de orçamento e opções de formulário · `2969-3492` núcleo de criação ·
`3494-3628` wrapper Jinja de criação · `3629-3910` materiais, sync/delete flows, observações.

Constantes no topo (`:46-61`): `CALENDAR_ID`, `TZ`, os conjuntos `_CAN_ENSAIO`/`_CAN_CREATE`/
`_CAN_EDIT_EVENT`/`_CAN_DELETE`, `SOUND_TECH_TALENT_ID = 42` (técnico de som padrão de SHOW) e
`PRESENCE_CHARACTER`.

### Fluxo: sincronização Google → Manto

Entradas: thread interna a cada 600s (`app/__init__.py:215` → `_claim_auto_sync`, lock atômico em
`SiteSetting.calendar_auto_sync_at` para não rodar em todos os workers gunicorn), `sync_worker.py`,
botão do admin (`app/admin/routes.py:414`, `app/api/admin_config_write.py:77`) e sync de um evento só
(`routes.py:3723`). Todas convergem em **`sync_events(items)` (`routes.py:2149`, 146 linhas, sem
docstring)**.

Para cada item, quatro caminhos:
1. **evento virtual local** → só sinaliza divergência e pula (nunca é atualizado nem apagado);
2. **não existe** → cria + `EventLog` + coordenador padrão + técnico de som se SHOW + geocode ViaCEP
   + estimativa de rota;
3. **existe** → detecta mudança de data/hora/local, sobrescreve campos, notifica talentos
   confirmados, re-garante o técnico de som;
4. **Feature 339**: se o título mudou (e não é ENSAIO), `_reconciliar_titulo_no_sync` aplica às
   vagas o que **saiu** do título (`titulo_ops.reconciliar_vagas_pelo_titulo`: vaga vazia do
   personagem sai; sobrando só gente escalada, as vagas ganham `sobrando_desde` e o Casting e o
   Superadmin são avisados) e dá o título novo aos ensaios futuros (push ao Google depois do
   commit) — **também em evento da plataforma**, num SAVEPOINT para uma falha não derrubar a rodada;
5. depois: `source == 'platform'` → commit e **early-return preservando o elenco**; título começando
   com `🟧 ENSAIO` → **apaga todos os roles**; senão → reconcilia os personagens do título contra os
   `EventRole` existentes, renomeando com prefixo antigo para preservar casting/figurino; o
   personagem que sumiu do título só tem a vaga apagada se ela estiver **vazia** — desde a 339 o
   sync nunca apaga vaga com artista nem manda e-mail de remoção (quem tira da escala é o Casting).
   Desde a 393, vaga e personagem do título se comparam pela chave de `titulo_ops.chave_do_nome`
   (sem prefixo, acento ou caixa), como no resto do `titulo_ops`. A vaga "Fanti" criada pelo
   sistema e o "FANTI" do título são a mesma vaga, e o sync não cria uma vaga vazia a cada rodada.

Ao final, `_mark_talents_worked()`. Em seguida vem a **limpeza** (`_cleanup_stale_events`, hoje uma
delegação de uma linha para `sumico_ops.limpar_mes` — feature 303), que só roda quando a lista do
mês respondeu:
1. o evento **marcado** cujo id voltou à lista perde a marca (vale o Google; a lista já foi aplicada
   por `sync_events`);
2. cada evento do mês, com id do Google e não cancelado, que faltou na lista é **conferido no
   próprio Google** (`service.consultar_evento`, três desfechos), um por um, cada um na sua
   transação: venda virtual só gera `virtual_divergente`; o **já marcado** é pulado, sem consulta;
   **inconclusivo** (sem credencial, rede,
   5xx, 403, 429…) não apaga nem marca; **presente** → se os dados mudaram (data, quase sempre),
   `sync_events([item])` leva o evento à data nova no mesmo registro, senão nada; **ausente**
   (404, 410, `status: cancelled`) → o **vazio** é apagado (auditoria `auto_deleted` com o que o
   Google respondeu e o retrato do que estava preso) e o **com dinheiro** fica e é marcado (aviso
   no sino, histórico, auditoria `sumiu_do_google`);
3. um disjuntor por mês: a primeira consulta sem resposta por rede, 5xx ou credencial encerra as
   consultas daquele mês.

Antes do laço de meses, o ciclo automático **reconfere os marcados pelo próprio id**
(`sumico_ops.reconferir_marcados`): o que voltou perde a marca e recebe os dados do Google, mesmo
num mês que o ciclo não lista. **Só o ciclo automático reconfere**: o "Limpar eventos fantasma" não
chama a reconferência — nele o marcado só perde a marca se o id voltar à lista do mês. O resumo do ciclo (`AuditLog` `sync_ok`/`sync_erro`) traz os totais
"Sumiços: …" antes da lista de meses.

### Fluxo: "Sincronizar" de um evento

`POST /api/events/<id>/sync` (e o wrapper Jinja) → `_sync_single_event_flow` → `consultar_evento`
no próprio id **antes de mexer** (feature 303). Ausente → nada muda (nem evento, nem escala, nem
marca) e a API responde 409; inconclusivo → 502; presente → se estava marcado, a marca sai com o
histórico em nome de quem clicou, e então `sync_events([item])`. Antes da 303 o item apagado (que o
`get` do Google devolve com `status: cancelled`) ia direto para `sync_events` e virava "Sem título",
sem datas e sem escala, com e-mail de remoção.

### Fluxo: criação de evento (Manto → Google)

`POST /api/events` (`agenda_write.py:528`) → `_build_create_event_data` → `_validate_event_core`
(`routes.py:2969`) → **`insert_event` no Google** → `_create_event_core` (`routes.py:3283`) → linha do
evento, vínculos de cliente, pré-contrato, roles a partir dos personagens, cargos padrão, reembolso,
observações, `EventLog`, `AuditLog`, `_sync_commission_payment`, commit, notificação de ensaio,
checagem de conflito (avisos não bloqueantes).

⚠️ **O Google é chamado ANTES do banco e não há compensação.** Se `_create_event_core` estourar,
sobra um evento órfão no Google Calendar que o próximo sync importa como evento novo — sem venda, sem
cliente, sem elenco, indistinguível de um evento criado direto no Google.

### Fluxo: exclusão

`DELETE /api/events/<id>` (e a rota Jinja `POST /events/<id>/delete`) → `_delete_event_flow` →
**trava o evento e relê** (`refresh(…, with_for_update=True)`, feature 306: um cancelamento ou uma
marca no meio do caminho mudaria o que a decisão leu) → **recusa evento cancelado**
(`EventoCanceladoError`, feature 306 — 409 `cancelado` para todos, o Superadmin inclusive: cancelar não
tem volta, e o cancelado por engano se recria à mão; o Jinja volta ao evento com o aviso) → **recusa
evento marcado "Sumiu do Google Agenda"** (`EventoMarcadoError`, feature 303 — a API
responde 409 `sumiu_do_google`, o Jinja volta ao evento com a mensagem, que oferece as duas saídas:
devolver ao Google ou cancelar. Desde a 306 o cancelar aceita o marcado e o desmarca com o motivo
"cancelado" antes de gravar o cancelamento; antes da 306, `cancelar_evento` recusava
pela mesma regra) → recusa líder de grupo → `AuditLog 'manual_deleted'` →
`_delete_event(also_from_google=True)` → `_clear_event_side_tables` do evento **e de cada
ensaio-filho** (o histórico do ensaio estourava a exclusão do pai) + tratamento de comissão
(`cancel_ops.aplicar_estorno_comissao`: a pendente vira `cancelado`; a paga **ou no banco** gera um
estorno órfão negativo no **primeiro repasse aberto** do vendedor, com o motivo "Exclusão do evento" —
antes da 306 ele copiava a data da venda e caía num repasse já pago —, e as duas perdem o vínculo com
o evento; ver [Financeiro](financeiro.md), Estorno) → delete no Google (falha não trava) →
apaga os avisos do sino do evento → delete local. A limpeza do sync (`sumico_ops._apagar_vazio`) trava
e relê do mesmo jeito antes de apagar, e o evento que se descobre cancelado ali fica.

### Fluxo: devolver ao Google (feature 303)

`POST /api/events/<id>/devolver-ao-google` (só Superadmin) → `sumico_ops.devolver_ao_google`:
valida (marcado, não cancelado, não virtual, com datas) → **trava de ambiente**
(`CALENDAR_SUPPRESS_EVENT_WRITES`, ligada fora da produção) → consulta o id velho (sem ausência
confirmada, nada é criado) → `SELECT … FOR UPDATE` e revalida → histórico (e `source = "platform"`
quando há vaga de personagem fora do título) com `flush` → id velho **ausente**: `insert_event` com
os dados ATUAIS do sistema (dia inteiro como dia inteiro), troca o id e o link; id velho
**presente** (alguém restaurou da lixeira): nada é criado, o cabeçalho do sistema é empurrado ao id
velho se diferir → desmarca → commit. Falha do Google: rollback, auditoria `google_return_failed`
com o tipo do erro, 502 com mensagem fixa — a marca continua.

### Fluxo: cancelar (features 224 e 306)

`POST /api/events/<id>/cancelar` (só o Superadmin, `_can_delete()`) → `cancel_ops.cancelar_evento`,
numa transação e numa ordem só (as travas: `docs/00` §6, itens 25 e 26): **T1** trava o grupo inteiro
(`travar_grupo`: o principal e todos os dias, vivos e cancelados, com os ids por consulta) e relê →
recusa o já cancelado (409 `ja_cancelado`) e o Ensaio (409 `ensaio`) → decide a **forma**
(`_forma_do_ato`): `avulso` (também o principal cujos outros dias já foram todos cortados), `todos`
(pelo principal: ele no regime `venda`, cada outro dia vivo em `satelite`), `corte` (um dia que não é o
principal: `dia`, e a venda fica no principal, menor) ou `passagem` (só o 1º dia: `dia`, e a venda passa
ao dia vivo mais cedo) → T3 a T6 (acréscimos, linhas de comissão, devoluções do grupo, escalações dos
dias alcançados) → recusa cachê pago (409 `cache_pago`) e devolução pendente em qualquer dia (409
`devolucao_pendente`) → valida todos os campos de uma vez (400 com `fields`) e o "Tudo" contra o máximo
de agora (409 `max_devolucao_mudou`) → desmarca o marcado (`sumico_ops.desmarcar`, motivo "cancelado")
→ congela (`event_cancellations`, os BVs em `event_cancellation_bvs`, o elenco em
`event_cancellation_elenco`) → na passagem, marca a comissão própria do novo 1º dia e chama
`group_ops.passar_venda` → a devolução, quando há, nasce como Gasto Extra **aprovado** ligado ao evento
da URL → a comissão: no `venda`, a reconciliação pelo retido; no corte e na passagem, a venda nova do
principal que fica, com o BV a pagar acompanhando uma vez e a comissão refeita quando a cheia muda →
`cancelled_at` e `ao_cancelar` (o ponto de extensão da 2a, hoje sem efeito) de cada dia → os ensaios
saem do banco, os sinos e as multas nascem → um `EventLog` por dia → commit → **depois do commit**, fora
da trava, a remoção do Google (dias e ensaios) e o e-mail ao elenco. O marcado e o `virtual-local-…` não
chamam o Google; `CALENDAR_SUPPRESS_EVENT_WRITES` é lida a cada chamada (chave ausente = travado); falha
ou trava viram `aviso` e nunca desfazem o cancelamento. A venda da Loja Virtual (regime `virtual`) só
pede o motivo: sem retido, devolução nem multa por aqui. O clique duplo para em T1 (409
`ja_cancelado`), com o `UNIQUE(event_id)` como segunda barreira; o deadlock vira 409 `tente_de_novo`
(`cancel_ops.traduzir_erro_de_banco`).

A **prévia** (`GET /api/events/<id>/impacto-exclusao?devolucao=…`, `previa_cancelamento`) faz a mesma
conta do ato, sem trava e sem escrita: o retido, a comissão do retido, o ajuste, o ciclo, a data do
repasse e o BV do retido que ela mostra são os que o ato grava logo depois, também nos dias 1 a 5.
Depois do ato, só o Superadmin corrige, e a correção refaz o dinheiro na mesma transação: "Alterar
devolução" (`PATCH /api/events/<id>/devolucao`, `alterar_devolucao`), comprovante
(`gravar_comprovante_no_grupo` → `reaplicar_por_dinheiro`), aba Comercial e acréscimos
(`recongelar_do_comercial`). Multa (`POST /api/events/<id>/multas`), reembolsos, parcelas e notas não
mexem no congelado. **Relógio**: `cancelled_at`, `event_cancellations.created_at/updated_at` e a data
da devolução e da multa em São Paulo sem fuso (`now_sp()`); o `EventLog` da 306 (ato, passagem e
correções) sai sem `created_at`, pelo default UTC do modelo — o do cancelamento da 224 saía 3 h antes.
Modelo e transições: `specs/306-dinheiro-do-cancelamento/data-model.md` §5 a §8.

### Antes do ato: o pedido de cancelamento (feature 315)

**Fluxo.** O Comercial não cancela: pede ("Solicitar cancelamento", `POST /api/events/<id>/pedido-cancelamento`), com o
motivo, o alcance numa venda de vários dias (no 1º dia com outro dia vivo: todos ou só este) e a devolução combinada com
a cliente (tudo, parte com o valor, ou nada; quem recebe e PIX em tudo e parte; no pedido de um dia só, o novo valor da
venda). Cada Superadmin é avisado no sino na mesma transação. **Só o Superadmin fecha o pedido**, de três jeitos:
recusando (`DELETE …/pedido-cancelamento`), cancelando (o ato da 306 fecha o pedido de cada dia que encerra, em
`cancel_ops.ao_cancelar`) ou excluindo o evento vazio; cada saída responde a quem pediu, uma vez, no sino. Devolver ao
Google não mexe no pedido; editar o evento com pedido continua valendo (o pedido não tranca nada).

**Invariantes.**
1. O pedido mora no evento, nas cinco colunas (`deletion_requested_at/_by_id`, `deletion_request_reason`,
   `deletion_request_scope`, `deletion_request_refund`), e **só `app/calendar/solicitacao_ops.py` as escreve**. Pedir e
   recusar são `UPDATE` condicional (o claim): dois pedidos ao mesmo tempo dão um pedido e um 409 `pedido_pendente`;
   duas decisões dão uma decisão e um 409 `sem_pedido` — nunca duas respostas.
2. O pedido não confere dinheiro: o máximo, o mínimo e o "nada pago" são do cancelar, com o pago daquele momento. O
   que o pedido recusa é estado: cancelado (trava da 312), ensaio e cachê pago ao elenco (no próprio dia; nos outros
   dias só quando "todos" os alcança).
3. Corte por papel na leitura (Q6): todos veem que há pedido (data e alcance); motivo, autor, modo e valor da devolução
   só quem trata do cancelamento (`show_comercial`); quem recebe e PIX também exigem Financeiro ou ser o autor sem "Ver
   como". O sino, o histórico e a auditoria nunca levam nome nem PIX; a faixa e o portal não levam motivo.
4. Num pedido de "todos os dias", os outros dias da venda mostram o pedido (selo, detalhe, portal) — calculado em lote
   por quem serializa (`solicitacoes_da_venda`), nunca na propriedade do modelo.
5. Pedido de antes da 315 (alcance e devolução nulos) vale como "todos" e "sem devolução informada"; o caminho velho
   `/solicitar-exclusao` continua nas mesmas views até o bundle novo ser o único (dívida em `docs/05`).

**Armadilha.** O fecho no cancelamento roda dentro do ato, com o dia já travado: não há claim ali — a recusa que chegar
depois não acha mais o carimbo. A resposta da exclusão sai **depois** do commit (o objeto morre nele): uma recusa que
commita entre a leitura e a trava do núcleo dá ao autor "recusado" e depois "excluído" (corrida aceita, research R10).

### Depois do ato: o cancelado fora das listas (feature 312)

**Invariante.** O cancelado não aparece em lista nenhuma do sistema — agenda (Mês, Lista, Dia), busca, Home (fora a
pendência do Casting, abaixo), fichas de talento e de cliente, listas de escolha (vínculo de ensaio, tag NFC, grupo,
seletor por data de Gastos Extras, pedido de figurino e formulário, candidatos automáticos do formulário), filas do 3D,
painel "Grupo comercial" do principal vivo, lista de vendas, tabela da DRE e o aviso de conflito de agenda do talento.
Vê-se em três lugares: a página de Cancelamentos, o card "Cancelamentos do período" (DRE e Comercial) e a tela dele.
Todo filtro e toda recusa olham **só** `cancelled_at`: o pedido de exclusão e a marca "Sumiu do Google" não escondem
nem travam nada. Onde uma coisa viva já ligada a ele aparece (gasto, tag, pedido de figurino, formulário), o nome do
evento leva o selo "Cancelado"; o vínculo não se desfaz sozinho.

**Nada novo se liga a ele.** Ensaio (agendar e vincular), tag NFC nova, presente 3D novo, formulário, escala, convite,
link de avaliação e pedido de figurino são recusados no núcleo (`cancel_ops.recusar_se_cancelado_para_ligar`), antes de
e-mail ou Google, com `codigo: "cancelado"`. Ligar Gasto Extra por chamada direta continua valendo (a devolução e a
multa da 306 se ligam ali); só não é oferecido na lista.

**A tela dele só se consulta.** Toda escrita na tela do cancelado leva 409 `cancelado` para todo papel
(`cancel_ops.exigir_evento_vivo`), menos as portas com regra própria — os dados de venda (só o Superadmin, 306), o
motivo (Superadmin e Comercial, 306b) — e os desfazer: desligar o formulário, soltar tag ou presente, tirar o artista da
escala. O motivo e o autor do cancelamento só saem a Comercial, Financeiro e Superadmin (Q9).

**Fluxo: o Casting tira e avisa (Q10).** O ato da 306 manda o e-mail a cada escalado e o sino `evento.cancelado_escala`
ao Casting, um por dia. A Home do Casting mostra "Eventos cancelados — excluir e avisar", **derivada da escala de
hoje** pela régua do ato (`cancel_ops.elenco_dos_dias`: com talento, sem quem recusou, sem a vaga de presença), com o
WhatsApp pronto. No cancelado, só Casting e Superadmin tiram da escala, e só tiram (`assign` sem talento; cachê e
transporte não mudam); a vaga fica vazia como registro; nenhum e-mail de remoção sai; quando sai o último escalado de
um dia, o sino daquele dia fica lido para todos, na mesma transação. A multa tardia ao elenco sai da lista congelada do
ato (306), não da vaga de hoje.

### Hora extra no dia do evento (feature 374)

Regra do dono (06 e 07/12/2026), nascida de um show vendido com 2h que virou 4h no local. Por que foi assim:
[decisão](../decisoes/2026-12-07-hora-extra-no-dia-do-evento.md). Núcleo: `app/calendar/hora_extra_ops.py`.

**A conta.**

- Vale **só para pedido feito no dia do evento** (data de hoje ≥ data de início). Antes disso a mudança de
  duração segue a tabela (alteração do que foi vendido, feature 373); a tela explica e não calcula.
- Tempo em **blocos de 30 minutos**, de 30 minutos a 4 horas.
- **Hora da função** = cachê de 4h da função ÷ 4 × ajuste, arredondado para cima de R$ 10 em R$ 10. Com a tabela
  de hoje: R$ 100 no ator de show, R$ 80 no ator de receptivo. A faixa de Natal entra; o adicional noturno, o de
  fora de SP e o "show customizado" não entram.
- **A pessoa recebe** a hora da função × o tempo. Combinada **abaixo da tabela** (cachê menor que o da função na
  duração vendida), recebe pela **hora de ator** do tipo do evento, nunca mais que a da função.
- **A cliente paga** a soma das horas das **funções vendidas** × markup (1,5), com a nota por dentro quando a
  venda tem nota. Quem foi combinado abaixo da tabela entra pela função vendida, não pelo que recebe.
- Ajuste (0,5 a 3,0; padrão 1) e markup (1,0 a 3,0; padrão 1,5) ficam nas Configurações de Preços.

**Quem entra.**

- Vaga casada com um item do orçamento: pela função do item. Coordenador e Técnico de Som sem item: pela linha
  própria da tabela. Personagem que o orçamento não conhece, ou evento sem orçamento: hora de ator.
- **Fora da conta**, sempre com o motivo na tela: vaga de presença, vaga sem pessoa, Maquiador, outra vaga de
  apoio sem linha na tabela e pessoa sem cachê na vaga.
- Evento **fora da regra** (a ação nem aparece): cancelado, membro de grupo, EducaManto, virtual, ensaio, sem
  horário, cortesia ou sem valor de venda, orçamento com produto de tabela ou coral, ninguém escalado com cachê.

**Quem faz o quê.**

- **Casting** calcula, copia a lista para o WhatsApp e marca **"Elenco confirmado"**: a conta fica guardada
  (`aguardando`, no máximo uma por evento) e a Comercial e o Superadmin são avisados. O Casting **não aplica** e
  **não vê valor de cliente** (as chaves não existem na resposta dele).
- **Comercial e Superadmin** veem também o que a cliente paga e **aplicam depois de a cliente confirmar**; podem
  descartar a conta do Casting. O Financeiro só consulta.
- **Aplicar** faz tudo numa transação: sobe `sale_value` e `sale_value_gross`, cria o acréscimo "Hora extra", soma
  o valor ao cachê, ao limite (`cache_cap`) e ao teto autorizado de cada vaga, estende o término (salvo "O
  horário já está certo"), refaz a comissão e guarda a conta inteira. Vaga **No banco** ou **Paga** não bloqueia:
  o valor a mais segue o caminho da 368 (alteração de cachê, aviso ao Financeiro).
- **Desfazer** devolve tudo. É recusado, com o motivo, quando uma vaga já está no banco ou paga, quando o cachê
  ou a pessoa mudou depois, quando o acréscimo "Hora extra" daquele valor não existe mais, ou quando a venda
  ficou menor que o valor. Com duas horas extras, desfaz-se a mais nova primeiro.

**Invariantes.**

- Calcular não grava. Toda escrita leva a `assinatura` da conta; se o evento mudou desde que ela foi aberta
  (cachê, pessoa, horário, venda), o servidor recusa com `conta_mudou`, devolve a conta refeita e nada é gravado.
- O que não acompanha sozinho vira aviso para quem aplicou: comissão já paga, nota já emitida, contrato já
  assinado, falha ao levar o novo término ao Google.
- A conta guardada tem os números do dia (ajuste, markup, hora de cada pessoa): mudar a configuração depois não
  altera hora extra já aplicada.

**Armadilha.** Depois de o término ser estendido, reaplicar o orçamento ou trocar o tipo do evento recalcula
pela duração nova, por cima da hora extra (dívida 287, [docs/05](../05_DIVIDA_TECNICA.md)).

### Reduzir a festa (feature 400)

A cliente diminuiu a festa e a venda cai. O Comercial **pede**, o Superadmin **aprova** (ou faz direto).

- Exige motivo e valor novo menor que a venda. A exceção é a festa cuja venda já foi reduzida à mão e
  ficou com sobra: aí o valor pode ser o mesmo, só para gerar o crédito.
- A sobra (recebido − devolvido − venda nova) pode virar crédito, PIX ou as duas coisas. O que não for
  dividido continua como pago a mais na festa.
- **Não mexe em vaga, cachê, título nem horário**: a tela avisa, e o elenco se ajusta no evento.
- A comissão e o BV acompanham a venda nova. Um pedido pendente por evento; cancelar o evento o fecha.
- Evento com lançamento de crédito não se exclui, só se cancela. As regras do dinheiro estão em
  [financeiro](financeiro.md).

### Aviso para a equipe (feature 392)

Quem edita o evento monta, no botão "Avisar grupo", uma imagem para colar nos grupos de WhatsApp
(Casting, Figurino, Manto Produções) e o aviso fica salvo no evento.

- **Entra por padrão**: personagens com quantidade, data e horário, local legível e o "Sobre o
  evento". Figurino com foto é opcional. Observação geral e uma observação por personagem ("tem
  que ser o Dornelles", "esse figurino, mas com saia") são texto livre.
- **Nunca entra**: valor, preço, cachê, situação de pagamento e dado da cliente. O "Sobre" nasce
  da descrição do evento já limpa: o formulário de pré-contrato é cortado (sobram tema,
  aniversariante, idade e convidados) e linhas com CPF, e-mail, telefone ou "R$" saem. Se a pessoa
  digitar "R$", a janela avisa, mas não bloqueia.
- **Foto do personagem**: primeiro a ficha ligada à vaga; depois a ficha de mesmo nome; depois a
  foto do catálogo; por fim uma ficha de nome parecido. Escolher outra foto não muda a ficha da vaga.
- O aviso salvo é uma fotografia do que foi mandado: não se edita nem se apaga; um aviso novo
  fica por cima. Evento cancelado não recebe aviso (409). Excluir o evento apaga os avisos.

### Invariantes

1. **O título do evento no Google é a fonte de verdade do elenco.** `parse_characters`
   (`routes.py:1935`) separa por `+` e remove o prefixo `(TIPO)`.
   Ex.: `(R&I) HOMEM ARANHA + MARIO` → `['HOMEM ARANHA', 'MARIO']`.
2. `parse_event_type` extrai o tipo do prefixo entre parênteses; título iniciado por `🟧 ENSAIO`
   força `event_type = 'ENSAIO'`.
3. `start_at`/`end_at` são **naive em horário de São Paulo** (`service.py:203-207`) — o Postgres usa
   `TIMESTAMP WITHOUT TIME ZONE` e converteria aware para UTC. **Nunca gravar aware.** Exceção
   isolada: `SiteSetting.calendar_sync_cache` usa `utcnow` (`routes.py:88`, `:101`).
4. Evento com fim < início cruza a meia-noite → fim vai para o dia seguinte (`_build_start_end`,
   `routes.py:63`).
5. `source == 'platform'` protege o elenco do sync — **exceto** o que sai do título, que desde a
   339 vale também para ele (vaga vazia sai, ocupada é marcada; nunca criação de vaga); roles com
   `role_type == 'extra'` (Coordenador, Maquiador, Técnico) nunca são tocados; `parent_event_id`
   nunca é sobrescrito pelo Google.
6. Evento de venda virtual é **intocável** pelo sync — nem atualizado, nem apagado; só gera log
   `virtual_divergente`.
7. `group_leader_id` (grupo comercial) ≠ `parent_event_id` (show ↔ ensaio). Satélite tem os campos
   comerciais zerados (`_apply_satellite`, `routes.py:1424`).
8. `EventLog`, `EventContract`, `EventPayment`, `EventRating`, `ClientFeedback` e
   `EventReimbursement` **não têm cascade** — sem `_clear_event_side_tables` (`routes.py:189`) o
   delete estoura violação de FK.
9. Falha do Google **nunca** bloqueia escrita local (`event_ops.py:404`, `routes.py:238`, `:2629`) —
   vira aviso.
10. `cache_cap` em `EventRole` é **teto** vindo do orçamento: `casting_ops.assign_role` trunca para
    não-superadmin e gera nota de auditoria quando ultrapassado. **Feature 339**: o limite aplicado é
    `teto_ops.teto_efetivo` = `max(cache_cap + parcela do carrinho, teto_autorizado, cachê atual)` —
    a mesma função serve a trava e a tela; o cachê atual só conta para a **mesma pessoa** (no
    "Salvar" que troca o artista ele não vira limite de quem entra). O `teto_autorizado` é **da vaga**: só o Superadmin o grava
    (salvando acima do limite, com artista e cachê > 0; salvar dentro do limite o limpa), tirar a
    pessoa não o mexe, e recálculo de tipo e vínculo de orçamento (que reescrevem o `cache_cap`)
    nunca o tocam. Trocar o tipo entrando ou saindo de SHOW refaz o `cache_cap` pela conta da criação
    com o show trocado (`teto_ops.recalcular_tetos_pelo_tipo`) e avisa Casting, Ensaio e Superadmin
    (menos o autor) com faixa de "Ciente" por pessoa (`notifications.ciente_em`). A troca feita
    direto no Google (prefixo do título) também recalcula e avisa pelo sync
    (`event_ops.avisar_troca_de_tipo_do_google`), sem a parte destrutiva da saída de SHOW, que segue
    só na troca pela plataforma. O cachê de quem já está escalado nunca muda sozinho.
    **Hotfix 356 — o cachê só muda por quem o vê e pela mesma régua.** O "Editar tudo"
    (`_reconcile_characters`) só escreve cachê com `pode_ver_cache` (a `show_casting` da leitura,
    com o "Ver como") e por `casting_ops.aplicar_cache_do_formulario`. Essa função aplica o mesmo
    limite e o mesmo teto autorizado do card e grava "Atualizou cachê … (formulário completo)" no
    log. Vazio ou igual ao gravado não é alteração: quem não recebe o cachê na tela devolve `null`, e
    `null` nunca apaga. `assigned_at` ("Atribuído em") é o dia em que a pessoa **entrou** na vaga:
    só muda quando a pessoa muda.
    **Feature 368 — a situação de pagamento também só muda com a pessoa.** O "Salvar" do card e o
    "Editar tudo" põem Não pago só em quem **entra**. Mudar valor ou pessoa de vaga No banco/Paga, ou
    excluí-la, avisa os Superadmins e vai para a Planilha (regra em
    [financeiro](financeiro.md), "Cachê alterado depois do banco"). **Feature 383**: se o valor subiu,
    o item de cachê fica com o que já saiu e só a diferença vai para a Planilha, aguardando a aprovação do
    Superadmin ([financeiro](financeiro.md), "Só a diferença vai para a Planilha").
10b. **Título ↔ vagas ↔ ensaio (feature 339, `app/calendar/titulo_ops.py`).** O título conta
    personagens com repetição (`parse_characters` + `orcamento_evento_ops._chave`). O que **sai** do
    título (antigo × novo, por sync ou edição) mexe nas vagas; diferença antiga de grafia nunca.
    Remover/acrescentar vaga pelo sistema ajusta **uma** ocorrência do título só se título e vagas
    ficaram desiguais na direção certa — a vaga que sai *porque* o título perdeu o nome não o tira
    de novo. Toda mudança de título dá "🟧 ENSAIO — <título>" aos ensaios futuros não cancelados.
    Google depois do commit; falha vira aviso, nunca desfaz. A "Editar" completa manda no título do
    formulário (sem ajuste automático).
    **"É o mesmo personagem" (feature 390, `titulo_ops.assumir_nome_do_titulo`).** A vaga ocupada e
    marcada de um personagem que **saiu** do título (o título pede 0) pode assumir um nome do título que
    tem mais ocorrências que vagas **ocupadas** (`nomes_novos_do_titulo`): troca só o nome — pessoa,
    cachê, limite, pagamento e convite ficam —, a vaga vazia desse nome sai (evento do Google, onde o
    sync já a criou), a ficha de figurino do nome novo entra se existir (e o figurino volta a pendente),
    a marca sai e o aviso do nome antigo fecha para todos. Título, Google e e-mail não mudam. Título que
    só diminuiu a contagem (2 → 1) não oferece nada: lá o caminho segue sendo tirar alguém da escala.
    Ação manual, Casting e Superadmin; o sistema nunca adivinha que dois nomes são o mesmo personagem.
11. **O que o orçamento diz sobre o evento entra por um lugar só** (feature 273):
    `app/calendar/orcamento_evento_ops.py` — fora de SP + quilometragem, equipe vendida com teto
    (coordenadores × quantidade, Técnico de Som, Maquiador, maquiagem/cantor por personagem casado
    pelo nome) e, em evento sem venda, os valores. Usado na criação, no vínculo posterior
    (`PATCH /events/<id>/orcamento`) e em `reclassificar_fora_de_sp`. **Nunca apaga nem rebaixa**
    o que o casting fez à mão; o que não casa vai ao relatório, não vira vaga nova. **Exceção da
    339**: o vínculo de um orçamento **novo** (troca) reescreve o `cache_cap` das vagas casadas,
    inclusive para baixo — o teto autorizado pelo Superadmin fica por cima; reaplicar o mesmo
    orçamento segue "só onde não havia teto".
    **Feature 322 — personagem com maquiagem traz o maquiador**: depois de criar, editar ou ligar
    orçamento (as três edições: completa, cabeçalho e comercial), `casting_ops.garantir_vaga_de_maquiador`
    cria a vaga `Maquiador` (extra, sem talento, sem teto, `criada_pelo_sistema`) se algum personagem tem
    `needs_makeup` e nenhuma vaga de APOIO tem "maquiad" no nome — o critério de `ehVagaDeMaquiador`. Nunca em cancelado, nunca por
    script. Depois que o evento existe, `needs_makeup` só muda pelo superadmin (edição) ou pelo
    orçamento (vínculo); o sistema não apaga a vaga quando a maquiagem sai de todos.
11b. **O noturno do limite de cachê segue o horário real quando a cliente não informou o horário** (feature 375,
    `teto_ops.noturno_do_teto`). Orçamento feito com a caixa "Cliente não informou o horário" cobra o adicional
    noturno da cliente sem saber a hora; o artista só o recebe se o evento **começar às 19h ou depois** (hora de
    São Paulo, `start_at.hour >= 19`; termina de noite mas começa de dia = sem adicional). Evento de dia: a sobra
    fica com a Manto; venda e comissão seguem sobre o valor cheio. Vale onde o limite nasce ou é refeito (criação,
    vínculo 273, troca de tipo da 339). Quando o início **cruza** as 19h depois (cabeçalho, "Editar tudo" ou
    Google Agenda), `teto_ops.recalcular_tetos_pelo_horario` sobe ou desce o `cache_cap` das vagas casadas com o
    orçamento **pela diferença** do noturno (R$ 50 no avulso e no coordenador; zero em produto com noturno
    embutido, técnico e maquiador), com linha no histórico e aviso a quem editou. Não toca o cachê de quem está
    escalado nem o limite autorizado pelo Superadmin (regra da 339), não age em cancelado e não avisa o Casting
    pelo sino. Orçamento **sem** a marca segue a regra antiga: o noturno do limite vem do horário gravado no
    orçamento e não muda com o horário do evento (nada retroativo). Decisão:
    [o noturno do limite segue o horário real](../decisoes/2026-12-06-noturno-do-limite-pelo-horario-real.md).
12. **Venda e cobrança: o grupo é uma venda só** (feature 299, `app/financeiro/cobranca_ops.py`,
    fonte única da Home e da página do evento). O valor é o do principal e o recebido é a soma dos
    comprovantes de TODOS os eventos do grupo, cancelados inclusive; nada é movido de lugar (a
    cobrança soma na leitura; só a passagem da venda da 306 move linhas, invariante 20). Desde a 306, o
    saldo, a quitação, o sinal e a parcela descoberta contam o recebido **menos as devoluções à cliente
    aprovadas** ligadas a qualquer dia do grupo (`VendaResumo.devolvido` e `recebido_liquido`; o
    recebido mostrado segue bruto): venda 2.000, pago 1.500 e devolvido 300 dão 800 a receber. A data
    do grupo é a do 1º evento não cancelado e que não é compromisso interno.
    Desde a **397**, soma-se ao recebido o **ISS retido pela cliente** informado nos comprovantes do
    grupo (`VendaResumo.coberto`): venda 46.640, pago 45.474 e ISS retido 1.166 dão zero a receber. O
    recebido mostrado continua sendo só o dinheiro. Regra em [financeiro](financeiro.md), "ISS retido
    pela cliente".
    - **"Sem valor" tem duas definições, de propósito**: na Home, vazio, zero ou abaixo de R$ 1,00
      (`event_ops.sem_valor_de_venda`); no Financeiro e na Auditoria, `<= 0`. Não unificar de
      passagem.
    - **Compromisso interno** é o título que começa com 🟧 ou 🟠: nunca é venda e não conta na data
      do grupo. O tipo vazio NÃO é ensaio — a venda 395, de R$ 35 mil, não tem tipo.
    - **Vencimento do saldo**: data combinada > 1ª parcela que o recebido não cobre > 2 dias antes;
      os dois últimos nunca antes da data da venda. Com data combinada ou cronograma, não há sinal
      pendente.
    - **Folga de centavos**: R$ 1,00 — no saldo, no sinal e no "Quitado" da página.
    - **Comissão tardia**: quando o valor chega depois (evento cadastrado e vendido num mês
      anterior), a comissão entra no ciclo do mês do valor (`payable_from = hoje`, com a marca "Ciclo: mês em que o valor foi posto" nas notas da linha, que não volta a
      `NULL`); a venda lançada agora com a data de um mês anterior segue a data da venda. A linha de
      R$ 0,00 já paga não conta como paga quando há comissão de verdade a pagar — pagar zero não
      é pagar; com a comissão calculada também em zero, ela vale —, e a comissão paga de valor
      real nunca é paga de novo. Essa regra vale só na comissão comum: a EducaManto fica como antes
      da 299, e a linha que sai da EducaManto não leva a data da realização para o ramo comum.
    - **Cortesia ou permuta nunca comissiona** (dono, 15/09): a sincronização não cria linha e
      cancela a `a_pagar`, mesmo na cortesia antiga que tem valor gravado.
12b. **PIX recebido → venda** (feature 318, `app/financeiro/pix_ops.py`). O pagamento lido do aviso do banco é
    um `event_payments` como qualquer outro (`origem='pix_email'`, sem arquivo), gravado **sempre** pelo núcleo de
    comprovante (`gravar_comprovante_no_grupo`, trava do grupo e recálculo da 306) — a soma do recebido não muda de
    fórmula. Liga sozinho só com **uma** venda aberta de valor forte (saldo, sinal, parcela descoberta, total; ao
    centavo) **e** nome do pagador batendo (≥ 2 termos ou semelhança ≥ 0,85) **ou** "já pagou antes" (PIX do mesmo
    pagador ligado à venda/cliente), **e** DKIM do Inter aprovado pelo `mx.google.com` com remetente exato.
    Conciliação com comprovante manual **nunca** é automática (sinal e saldo de 50% têm valor igual) e não cruza
    contas. "Prime Dreams" no MEI: repasse do Inter Prime (par de 1–3 PIX da Prime em 3 dias, cada par usado uma vez)
    é `conta_propria`; o resto é repasse da InfinitePay ("É esta?" só do Financeiro, pago pelo valor cobrado e com
    a conta InfinitePay). Comprovante manual igual a PIX sem arquivo → 409 `possivel_duplicata` (sob a trava);
    pagamento ligado a PIX não se exclui, se desfaz. O padrão "liga sozinho / É esta?" é o mesmo da 298 e da 317.
12c. **Cotação do cartão na venda** (feature 382, Entrega 1). "Quanto fica no cartão", no bloco dos comprovantes,
    sugere **o que falta da venda** (`cobranca.outstanding`, que no grupo já é o saldo do grupo) e aceita outro
    valor; venda quitada, cortesia, sem valor ou cancelada (menos o cancelamento no dia, que segue devendo) não
    sugere nada. É só consulta: não cria link, não grava
    pagamento e não muda saldo. A conta e as taxas são as do orçamento
    ([demais domínios](demais-dominios.md), "Orçamento — cotação do cartão").
12d. **Link de cartão da venda** (feature 382, Entrega 2; `app/financeiro/link_cartao_ops.py`). Quem pode inserir
    comprovante gera, no bloco dos comprovantes, um link de cartão da InfinitePay para a venda.
    - **O link é do principal da venda** e nasce pelo valor que a Manto quer receber: maior que zero, de pelo menos
      R$ 1,00 e nunca acima do que falta. A taxa do parcelamento é da cliente (a operadora soma no checkout). Aceita
      um pagamento só e vale 7 dias ou até a véspera do primeiro evento vivo do grupo, o que vier primeiro, às
      23h59. Evento ou principal cancelado não gera link, para ninguém.
    - **Um link aguardando por venda.** Gerar outro exige confirmação e cancela o anterior na mesma gravação; se
      a operadora não responder, o anterior continua valendo. O mesmo toque duas vezes devolve o mesmo link.
    - **Cancelar é só no sistema**: a InfinitePay não cancela link, que segue pagável lá até vencer. "Vencido" é
      calculado na leitura (aguardando com a validade no passado).
    - **O aviso é gatilho; a reconsulta é a prova** (a regra da loja). Pago e conferido, o sistema lança na venda
      o **valor do link** (não o pago com a taxa), com origem `link_cartao`, sem arquivo, na conta InfinitePay, e
      avisa Comercial e Financeiro no sino. O mesmo pagamento nunca entra duas vezes (restrição de banco).
    - **Pagamento provado nunca é descartado.** Link cancelado ou vencido que é pago lança e fica marcado para
      conferir; valor pago menor que o do link não lança e avisa o Financeiro; em evento cancelado o link fica
      pago **sem lançamento** (o "Sistema" não lança em cancelado, regra da 306) e o Financeiro decide.
    - **O repasse não conta de novo.** O PIX da InfinitePay ("Prime Dreams") que leva ao banco o dinheiro de links
      pagos é `conta_propria` e não sugere a venda; cada link explica um repasse só. Sem link que explique o
      valor, vale a regra de antes (12b).
    - **Sem a chave da InfinitePay no ambiente o botão não existe**, e fora da produção nenhuma chamada sai.
    Decisões: [o aviso pela caixa da loja](../decisoes/2026-12-09-aviso-do-link-de-cartao-pela-caixa-da-loja.md) e
    [o pagamento pela porta do comprovante](../decisoes/2026-12-09-pagamento-do-link-pela-porta-do-comprovante.md).
13. **O sync nunca apaga evento com dinheiro** (feature 303, `sumico_ops.preso_ao_evento`): segura o
    evento ter venda, qualquer comprovante (mesmo sem valor), contrato, escala com talento — menos,
    em SHOW, a vaga automática do técnico de som com o técnico padrão — ou pertencer a grupo
    comercial (principal ou satélite). Comissão já paga **não** segura (decisão do dono, 30/09): o
    evento vazio é apagado e o estorno sai contra o vendedor — desde a 306, no primeiro repasse aberto
    dele ([Financeiro](financeiro.md), Estorno). A limpeza trava e relê o evento antes de apagar, e o cancelado nunca é apagado.
14. **Ausência só vale confirmada.** A falta na lista do mês não basta: só 404, 410 ou `status:
    cancelled` na consulta ao próprio evento contam. Inconclusivo não apaga nem marca — na dúvida,
    o evento fica. Mudança de data não é sumiço: o evento presente com outros dados recebe a data
    nova no mesmo registro.
15. **"Marcado" = `google_missing_since` preenchida E `cancelled_at` nulo** (fonte única:
    `sumico_ops.filtro_marcados()` no SQL, `CalendarEvent.is_google_missing` no objeto). A
    situação única do evento (`CalendarEvent.situacao`) resolve a precedência cancelado > sumiu do
    Google > exclusão solicitada; a tela nunca recombina as colunas. Só `marcar`/`desmarcar`
    escrevem a coluna.
16. **Marcado que reaparece sozinho: vale o Google.** A lista, a reconferência ou o "Sincronizar"
    tiram a marca e aplicam os dados do Google — o que foi editado no sistema enquanto marcado se
    perde, e a escala é reconciliada pelo título do Google (vagas fora do título saem, com e-mail
    de remoção). Só a **devolução** faz valer o sistema (e passa o elenco ao sistema quando há vaga
    fora do título). Risco aceito na 303.
17. **Relógio de cada carimbo da 303**: `google_missing_since` e `notifications.created_at` em
    horário de parede de São Paulo (`now_sp()`); o `EventLog` novo usa o default UTC do modelo (a
    tela converte); `AuditLog.created_at` é UTC.
18. **Cancelar tem uma regra de dinheiro só, e não tem volta** (feature 306). O avulso, o marcado pela
    303, a venda inteira pelo principal e o corte de um dia passam pelo mesmo `cancelar_evento`; a
    exceção é a venda da Loja Virtual (regime `virtual`), que passa pelo ato sem retido nem devolução e
    mantém o estorno próprio da loja. O regime e o modo da devolução nunca mudam depois do ato; o
    cancelado sem linha congelada (anterior à 306) é `legado`. O cancelado não se exclui (409
    `cancelado`), não se "descancela" e não volta pelo Google (o sync o pula desde a 224); aplicar
    orçamento nele também dá 409 para todos, porque recriaria venda e acréscimos de uma vez.
19. **Grupo: cancelar não desagrupa.** No principal com outro dia vivo, o alcance é obrigatório: "todos"
    cancela todos os dias vivos numa confirmação (o principal em `venda`, os outros em `satelite`, sem
    dinheiro próprio); "só este dia" no principal faz a passagem (invariante 20). Num dia que não é o
    principal, só o corte (invariante 21). O dia cancelado **fica no grupo** — é o histórico da venda —
    e não entra nem sai dele: agrupar com cancelado, desagrupar ou tirar o dia cancelado dá 409
    `cancelado` para todos, o Superadmin inclusive (`group_ops.recusar_cancelado_no_grupo`). Como
    `is_group_leader` continua verdadeiro com os outros dias cancelados, quem lê o grupo vivo usa
    `group_ops.dias_vivos`: o custo de cachês (`_group_cost`, base da EducaManto e CPV), o KPI e os
    gastos do principal vivo não contam o dia cancelado.
20. **A passagem muda o dono, não o valor nem a data** (`group_ops.passar_venda`). O novo principal é o
    dia vivo mais cedo que **não** é compromisso interno (🟧/🟠, que a cobrança da Home não lista; só
    compromisso interno vivo → 409 `sem_outro_dia_vivo`) (início, depois id; se mudou enquanto o diálogo
    estava aberto, 409
    `grupo_mudou`). Passam as mesmas linhas, só com o `event_id` trocado — nunca apagar e recriar:
    comprovantes, parcelas, notas, contratos, reembolsos, acréscimos (com o estado do BV), formulários e
    **todas** as linhas de comissão, pagas e no banco inclusive (`TABELAS_DA_PASSAGEM`), mais a devolução
    aprovada do antigo e as clientes que faltam no novo; os campos de venda e o nome do grupo passam por
    `CAMPOS_DA_PASSAGEM`. Quem acrescentar tabela ou campo de venda acrescenta nessas listas. Todo dia
    passa a apontar para o novo, e o antigo, cancelado, vira satélite dele. Ficam no antigo o elenco, os
    ensaios (que caem), a logística, o histórico, os outros Gastos Extras e a devolução do próprio ato.
    A comissão comum segue a data da venda (o mesmo repasse); a EducaManto **a pagar** vai à data do
    novo 1º dia, pela sincronização de sempre; a DRE segue o evento que guarda a venda (receita,
    imposto, BV, cachês dos dias vivos e comissão vão ao mês do novo 1º dia, e o BV à Planilha desse
    mês). A comissão própria que o novo dia já tinha de quando era venda avulsa fica marcada
    (`NOTA_COMISSAO_PROPRIA_DO_DIA`) e fora da conta da venda, da sincronização e da comissão exibida.
21. **Corte de um dia: a venda do grupo diminui e ninguém fica com retido.** O Superadmin informa a
    venda nova (maior que zero e até a atual) e devolve Parte ou Nada, com teto (pago do grupo − já
    devolvido) e **piso**: a cliente nunca fica com mais pago do que a venda nova
    (`cancel_ops._devolucao_minima`). No principal, que segue vivo e na DRE do mês do evento, o valor
    cheio cai na mesma proporção (o percentual de desconto fica), o BV a pagar acompanha uma vez só
    (`acompanhar_bv_da_venda`), o pago fica, e a comissão vai ao alvo da venda nova pela reconciliação
    ("Corte de dia: venda diminuiu") só quando a cheia muda. A devolução nasce ligada ao dia, conta no
    "já devolvido" do grupo e se corrige pelo "Alterar devolução" do dia, que só refaz o principal se
    ele já foi cancelado inteiro.
22. **Cachê pago impede o cancelamento**, por papel nenhum: 409 `cache_pago`, com os dias alcançados que
    têm cachê pago, e nada é gravado nem avisado. A régua é única (`cancel_ops.cache_pago_do_evento`,
    que a 2a importa): escalação com artista em pago ou no banco, fora a vaga de presença do técnico de
    som. Para devolver dinheiro nesse caso, a Devolução se lança em Gastos Extras.
23. **O ensaio segue o show.** Ensaio não passa pelo cancelar (409 `ensaio`). Todo ensaio dos dias
    cancelados sai do banco na transação do ato (`event_ops._apagar_ensaio_no_banco`, a mesma do
    "Cancelar ensaio" e da troca de tipo) e do Google depois do commit, com a mesma trava de ambiente; o
    histórico do show guarda data, hora e local de cada um. Na passagem, o ensaio do antigo 1º dia cai e
    não passa ao novo. Ensaio que o Google não apagou volta no próximo sync como ensaio órfão (dívida
    no `docs/05`).
24. **Multa ao elenco: um Gasto Extra por escalação** (vaga × dia). O ato congela a lista
    (`event_cancellation_elenco`: com artista, sem quem recusou o convite e sem a vaga de presença);
    tirar o artista da vaga depois não apaga a linha nem o direito à multa, e só quem está na lista
    recebe multa, no ato ou depois (`POST …/multas`, uma por linha). O gasto nasce aprovado e a pagar ao
    artista (categoria "Multa de cancelamento", PIX do cadastro), ligado ao dia, com a data do ato ou do
    lançamento — é gasto extra desse mês na DRE e na Planilha. Corrige-se em Gastos Extras, sem trava, e
    **não mexe em comissão nem em BV**. Vazio ou 0 é "sem multa".
25. **Permissão: uma regra só para os dados de venda do cancelado** —
    `cancel_ops.pode_editar_venda_do_cancelado`, o Superadmin pelo papel real (o "Ver como" não conta),
    aplicada depois da trava e da releitura (em geral por `cancel_ops.recusar_se_cancelado`). Quem passa
    no gate da porta e não é Superadmin recebe 409 `cancelado`; nas portas que não recongelam, o 409
    vale para todos. As portas e o 409 de cada uma: `docs/00` §4 e `docs/01` §4.3.
26. **Avisos do ato.** Cada artista alcançado recebe uma vez o e-mail de remoção que já existe
    (`send_removal_email`), depois do commit — só quem tem e-mail, nunca quem recusou o convite nem a
    vaga de presença; no corte, só o elenco daquele dia. Tirar da vaga um artista de evento cancelado
    **não** manda o e-mail de remoção (`casting_ops._manda_email_de_remocao`): ele já recebeu o do ato.
    Na transação, dois sinos: a equipe de Ensaio recebe `evento.cancelado` só quando caiu ensaio; o
    Casting recebe `evento.cancelado_escala` por dia cancelado com escalados (`urgent` a 7 dias ou
    menos). A `dedupe_key` é a do evento da URL do ato (`cancel_ops._chave_do_sino`): um corte de dia e
    depois o "todos" dão dois sinos a cada pessoa. Cancelamento recusado não avisa ninguém.

### Armadilhas

- **Renomear qualquer `_helper` de `routes.py` quebra a API em silêncio.** 39 símbolos privados são
  importados por 10 módulos, e os imports são **tardios** (dentro das funções) — não aparecem em
  análise estática de topo.
- ~~Comissão diverge entre Jinja e React~~ — **desatualizado** (conferido na 299):
  `event_ops.update_event_core` e `update_event_comercial` recebem `sincronizar_comissao` e chamam
  `_sync_commission_payment` antes do commit, como o handler Jinja; os endpoints de
  `app/api/agenda_write.py` passam a função. A venda preenchida depois pelo React gera a comissão,
  no ciclo do invariante 12.
- ~~Agrupar/desagrupar só existe no Jinja morto~~ — **desatualizado** (corrigido na 299): desde a
  feature 246 a aba Comercial agrupa, desagrupa, tira satélite e nomeia o grupo
  (`group_ops`, `PATCH|DELETE /api/events/<id>/grupo`). `_delete_event_flow` continua recusando o
  líder de grupo: para **excluir**, desagrupar antes. Para **cancelar**, não (feature 306): pelo
  principal, "todos" cancela o grupo inteiro e "só este dia" passa a venda; num outro dia, o corte.
  ⚠️ Desde a 306 **o principal pode mudar**: cancelar só o 1º dia leva a venda ao dia vivo mais cedo
  (`group_ops.passar_venda`), que vira o principal, e o antigo vira satélite dele — não guarde o id do
  principal como fixo. O dia cancelado fica no grupo e não entra nem sai dele (409 `cancelado`, também
  ao Superadmin). Invariantes 19 e 20, acima.
- ~~Acréscimos, notas e parcelas só têm escrita no Jinja~~ — **desatualizado** desde a 251: a API
  grava (`PUT /api/events/<id>/acrescimos|parcelas`, notas pela aba Comercial), pelo mesmo núcleo
  `comercial_ops` que o Jinja usa.
- **BV (feature 305) — invariantes.** O acréscimo que nasce do orçamento chega em **reais**, já na
  proporção da venda (`orcamento_evento_ops.gravar_acrescimos_do_orcamento`), com a origem na
  descrição, e não é recalculado do orçamento depois. O BV em % lançado à mão é sobre o preço **com**
  os outros acréscimos e **antes** do BV e da nota (`comercial_ops.valor_do_bv_percentual`); o BV em
  reais à mão é gravado como digitado e fica fora da base do em %. Nenhum BV é gravado sem quem
  recebe e PIX (criação antes do Google, vínculo, editor). O BV **a pagar** acompanha a venda que
  muda depois (`acompanhar_bv_da_venda`: reais pelo líquido, % pela régua); `pago` e `no_banco`
  nunca mudam de valor e não saem pelo editor. O editor herda status, PIX e descrição só da linha
  de mesmo `id` (o mesmo `id` duas vezes é recusado). A lista `acrescimos` do corpo da criação é
  sempre ignorada. A proporção (criação, alerta, B10) é sempre entre valores **líquidos** (× 0,84 de
  quem tem nota): o mesmo preço com e sem nota dá o mesmo BV. Nenhum BV sem valor, zero ou negativo.
  **Desconto negociado (feature 313)**: no orçamento novo (`versao_conta: 2`) o `total_Nh` já vem com o desconto, e
  a proporção do BV passa a ser venda ÷ **cheio** da duração (`brutos` do snapshot) — com o total no denominador a
  razão daria 1 e o BV não encolheria; `deduzir_duracao` procura a duração pelo cheio primeiro e depois pelo final.
  O `sale_value_gross` do evento nasce com o cheio e o `sale_value` com o final. Orçamento sem a marca: o
  denominador e a régua acima de 4h de antes (a 305 inteira lê o salvo; nada muda no que já foi cotado).
  Quem lê a venda para gravar BV trava o evento antes (`orcamento_evento_ops.travar_evento`, chamado
  por `estado_da_venda`, `substituir_acrescimos` e `set_event_clients`; `delete_client` anula o
  evento antes de apagar os vínculos); a ordem é sempre evento → dependentes. O editor que abriu antes de uma mudança de venda não desfaz a B10 (`valor_visto`). O "Vincular
  e aplicar" que põe a venda num evento que já tinha BV roda a B10 como a aba Comercial.
- ~~`flash()` aparece dentro de `_delete_event`~~ — **desatualizado** (conferido na 303): desde a
  224 `_delete_event` devolve o aviso de falha do Google em vez de chamar `flash`, e não depende de
  request context; a limpeza do sync passou para `sumico_ops` e chama `_delete_event` sem
  `also_from_google`.
- `_compute_performer_caches` (`routes.py:2835`, ~270 l.) é **precificação de orçamento** morando no
  módulo de calendário; `app/orcamento/pricing.py:13` aponta de volta para ela. Preço de cachê não
  está onde se procura.
- Código morto puro: `travel_estimate` (`routes.py:2424`, perdeu o decorator, sem chamador — a
  estimativa que roda é `_fetch_travel_data`, `:2377`) e `_is_outside_sp` (`:2365`).
- **Docstrings mentem sobre o Jinja.** `agenda.py:3`, `agenda_write.py:4`, `casting_ops.py:3`,
  `event_ops.py:4` e `observation_ops.py:4` afirmam que existem "DOIS adaptadores finos" e que "as
  views Jinja seguem intactas". Não seguem: estão inalcançáveis. Não planeje refactor confiando nisso.
