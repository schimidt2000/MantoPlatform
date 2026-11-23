# Ficha de acessórios do show — plano e dúvidas

> **Onda** 4 · **Nível** 1 (constituição VI: migration, endpoint novo, painel novo, dois domínios —
> agenda e figurino) · **Tamanho** M, na ponta pequena (1 migration de 3 ou 4 colunas, 1 módulo
> `*_ops`, 2 a 4 endpoints, 1 chave no detalhe do evento, 1 painel na aba Produção, 1 folha a
> mais na impressão que já existe; ~12 arquivos) · **Migration** sim (3 colunas anuláveis em
> `calendar_events`, 4 se a Q2 for B; o PLANO dizia "provável não") · **Decisões que governam**
> D10 e a premissa do PLANO para a D10; das respostas de 06/10 a outros planos, 1c-Q2, 1c-Q4 e
> 1c-Q5 (o cancelado some das listas e das telas e recusa escalar, avaliação e pedido de
> figurino), e ~~a 1c-Q7, aberta (se a tela do cancelado ainda escreve e imprime)~~ de 13/10 a
> **1c-Q7 = A com os dados de venda editáveis** (no cancelado a ficha não se escreve e o
> "Imprimir fichas" some) · **Estado**
> planejado · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 ·
> **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026, segunda rodada, e 13/10/2026
> (nenhuma dúvida daqui respondida)

A pessoa de Ensaio passa a escrever no evento a lista de acessórios do show; o Figurino a lê no
painel de Produção e ela sai como **primeira folha** de "Imprimir fichas" — sem rota nova e sem
tocar no `server.js`. Duas premissas do PLANO caíram: a "Observação rotulada" não cabe (sem gate
de papel, edição nem autor), então há migration; e a caixa "Separado" do figurino é usada — 651
de 1.391 vagas de personagem, 100% de junho a agosto. Maiores dúvidas: o formato da ficha (Q1)
e se os acessórios ganham "Separado" (Q2). Show cancelado: a ficha sai de toda lista e de todo
aviso; ~~se a tela do cancelado ainda escreve e imprime é a 1c-Q7, aberta, que vale para todo
evento cancelado (recomendada lá: só consulta, e o "Imprimir fichas" some)~~ _(13/10)_ e, pela
1c-Q7 = A (a tela do cancelado só consulta, menos os dados de venda), a ficha do cancelado só se
lê: escrever e apagar são recusados e o "Imprimir fichas" some (4.9, premissa 10).

## 1. O pedido

O `docs/specs/PLANO_BACKLOG_SETEMBRO.md` **não transcreve a nota do Keep** deste item: da nota ficaram
só a decisão do dono, a premissa da triagem e a linha da tabela de ondas. Copio as três como
estão; nenhuma frase abaixo é paráfrase.

Decisão do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md:92`, seção "Decisões do dono (22–23/09, não
reabrir)"):

> | D10 | Acessórios | **Agora.** A pessoa de Ensaio escreve a ficha de acessórios do show; o Figurino vê; a ficha sai na impressão com prioridade, antes das fichas de figurino — como a ficha manual de hoje. |

Premissa da triagem para a D10 (`:120-122`, "Premissas minhas (o dono pode corrigir no clarify da
feature)"):

> - D10: lista de itens sem caixa "Separado" por item (a que já existe no figurino foi marcada em 4
>   de 46 escalações); sem migration se couber numa Observação rotulada "Acessórios", no padrão do
>   aniversariante.

Linha da tabela de ondas (`:143`):

> | 4 | Ficha de acessórios do show | 1 | M | provável não | D10. Impressão nova precisa de entrada no `server.js`. |

Por que a onda 4 (`:152`, "Por que essa ordem"):

> A onda 4 é a operação do evento; a 5 e a 6 não bloqueiam ninguém — e o marketing depende do
> snapshot do orçamento da onda 3.

Também já decidido e que não se reabre (regra da rodada de 01/10): **acessórios são AGORA** — o
dono contrariou a proposta de adiar.

_O que a triagem acrescentou, e que este plano confere nas seções 2 e 3:_ _quem é "a pessoa de
Ensaio" em termos de papel e permissão; o que é "a ficha manual de hoje"; como as fichas de
figurino são impressas hoje (e o que "entrada no `server.js`" quer dizer); a caixa "Separado" do
figurino e o seu uso (os "4 de 46"); e o que é de fato o "padrão do aniversariante" no código._

## 2. O que existe hoje

Tudo abaixo foi aberto nesta base (`f6ad283`). "Acessório" não existe em lugar nenhum do sistema:
a palavra só aparece nos termos do portal (`frontend/apps/portal/src/lib/termsContent.ts:59`,
"Zelar pelos figurinos, acessórios e materiais fornecidos") e num comentário sem relação
(`app/api/nfc_write.py:269`). Não há coluna, tabela, tela nem impressão de acessórios.

**Quem é "a pessoa de Ensaio"**

- É o papel `ENSAIO` (`app/constants.py:511`), um dos cinco que o Superadmin pode simular
  (`IMPERSONABLE_ROLES`, `:534-540`). No espelho são 2 usuários ativos, e nenhum dos dois acumula
  outro papel (seção 3.1).
- O que o papel **escreve** hoje, sempre pelo trio `_CAN_ENSAIO = {ENSAIO, CASTING, SUPERADMIN}`
  (`app/calendar/routes.py:63`; o gêmeo `_CAN_ENSAIO_MATERIAL`, com o mesmo conteúdo, em
  `:4072`): agendar, editar, cancelar e vincular ensaio e definir o Técnico de Som de presença
  (`app/api/agenda_write.py:1971-1975`, gate chamado em `:1997`, `:2028`, `:2061`, `:2083`,
  `:2113`), e os "Materiais de ensaio" — arquivo ou link (`:1789-1793`, `:1907-1945`,
  `:1949-1966`). Recebe ainda o e-mail "precisa de ensaio" (`notify_ensaio_team`,
  `app/calendar/event_ops.py:78-81`).
- O que o papel **não** escreve: `ENSAIO` está fora de `_CAN_EDIT_EVENT`
  (`app/calendar/routes.py:65` — Casting, Figurino, Comercial, Financeiro, Superadmin). Logo não
  salva logística, não vincula ficha de figurino e não marca "Separado".
- Na leitura, a flag é `show_ensaio` = ENSAIO, CASTING ou Superadmin
  (`app/api/agenda_read.py:182`), respeitando o "Ver como" do Superadmin (`:160-166`). A pessoa de
  Ensaio recebe `can_edit_event: false` (`:186-192`) e `show_figurino: false` (`:171`).
- `[texto que mente]` `docs/00_MAPA_DO_SISTEMA.md:103` cita `_CAN_ENSAIO_MATERIAL` em
  `app/calendar/routes.py:3627`; hoje é `:4072`. A linha de baixo (`:104`) cita o guard do
  Revendedor em `app/__init__.py:426`; hoje é `:741`.

**Onde a pessoa de Ensaio trabalha na tela do evento**

- A tela é `EventDetailPage` (`frontend/apps/internal/src/pages/EventDetailPage.tsx`). A aba
  **Produção** monta, à esquerda, `CastingSection` e, à direita, `FigurinoSection` e
  `EnsaioSection` (`:106-116`); abaixo, `LogisticaSection` (`:119`), que inclui o painel
  "Materiais de ensaio" (`components/EventDetail/LogisticaSection.tsx:203-335`, montado em
  `:385`).
- `EnsaioSection` (`components/EventDetail/EnsaioSection.tsx:324-429`) edita com
  `flags.show_ensaio` (`:325`); o botão "+ Agendar ensaio" só aparece em evento que pede ensaio
  (`needs_rehearsal` ou tipo `SHOW`, `:337-340`).
- O evento do tipo `ENSAIO` (o ensaio em si) **não tem abas**: o servidor devolve só o cabeçalho e
  o `ensaio_pai` e sai antes dos blocos de show (`app/api/agenda_read.py:782-785`); a tela mostra
  `EnsaioPanel` + `EnsaioSection` + histórico (`EventDetailPage.tsx:231-237`). Elenco, figurino e
  observações só existem na tela do **show**.

**Como as fichas de figurino são impressas hoje**

- A impressão é **Jinja**, não React: `app/figurino/routes.py` tem duas rotas e nada mais —
  `GET /figurinos/<id>/print` (uma ficha, `:27-33`) e `GET /figurinos/print-event/<event_id>`
  (todas as do evento, `:36-114`), as duas com `@login_required` e **sem gate de papel** na rota.
  A única barreira é a do `_revendedor_guard` (`app/__init__.py:741-759`): `/figurinos/` não está
  em `_REVENDEDOR_ALLOWED` (`:48`), então quem é **só** Revendedor EducaManto vê o botão, clica e
  é redirecionado para `/agenda`. As duas
  renderizam o mesmo template, `app/templates/figurino_print.html`, a partir de uma lista
  `items` de `{sheet, pieces, role, talent}`.
- `print_event_figurinos` gera **uma folha A4 por escalação** (personagem × quem veste), sem os
  cargos `role_type == "extra"` (`:64`), deduplicando por ficha e por talento (`:66-111`). Não há
  nenhuma folha "do evento": toda folha é de um personagem.
- O template (`figurino_print.html`): barra de tela com "Imprimir" e "Voltar ao evento"
  (`:254-266`); por folha, foto + nome do personagem + linhas em branco de Coordenador, data e
  horário de retirada e devolução (`:294-337`), talento e medidas (`:340-352`), a legenda
  "✓ item presente / ✕ item ausente · **M** - Montagem / **R** - Retirada / **D** - Devolução"
  (`:355-361`), a tabela de conferência com colunas **M · R · D · Qtd · Item** (`:367-409`), cinco
  linhas vazias "para adições manuais" (`:277`, `:397-406`; duas no modo compacto, acima de 14
  peças, `:276`) e duas assinaturas, "Figurino Manto Produções" e "Coordenador" (`:412-419`).
  `FigurinoSheet.notes` não é impresso.
- O React abre as duas rotas em nova aba: "Imprimir" no card do Banco de Figurinos
  (`frontend/apps/internal/src/pages/FigurinoListPage.tsx:134`) e **"Imprimir fichas"** no painel
  Figurino do evento (`components/EventDetail/FigurinoSection.tsx:158-171`,
  `${API_BASE}/figurinos/print-event/<id>`), visível a qualquer papel que receba o elenco, desde
  que o evento tenha personagem (`:157`).
- _(Conferido em 06/10, segunda rodada.)_ A impressão **não olha cancelamento**:
  `print_event_figurinos` pega o evento por id (`app/figurino/routes.py:63`, `get_or_404`) e
  imprime as folhas de um evento cancelado como as de qualquer outro. Já a lista de pendências do
  Figurino na Home pula o cancelado, com o motivo escrito no código — "escalar, cobrar ou fechar
  figurino de um evento que não vai acontecer é trabalho jogado fora" (`not_cancelled`,
  `app/api/dashboard_service.py:35-37`, usado por `compute_figurino_tasks`, `:96-121`).
- **A "entrada no `server.js`"**: o arquivo é `frontend/server.js` (não existe
  `frontend/apps/internal/server.js`). As rotas Jinja chegam ao Flask por `BACKEND_PATTERNS`
  (`frontend/server.js:298-302`), dois regex restritos ao sub-path —
  `^\/figurinos\/\d+\/print(?:[/?]|$)` e `^\/figurinos\/print-event\/\d+(?:[/?]|$)` — porque
  `/figurinos` puro é rota do React Router. O gêmeo de desenvolvimento é o proxy do Vite
  (`frontend/apps/internal/vite.config.ts:48` e `:54`), cujo regex termina em `\d+$` e por isso
  **não** aceita query string. Rota de impressão nova precisa de entrada nos dois; folha nova
  **dentro** de `print-event` não precisa de nenhuma.
- `[texto que mente]` `docs/01_SISTEMA_E_BANCO.md:1456-1458` diz que só `/figurinos/<id>/print`
  é linkada pelo React e está no proxy do `server.js`, e que a `print-event` "continua sendo link
  interno de página Jinja"; `docs/01:1920` lista só o primeiro regex do Vite. As duas estão no
  `server.js`, no Vite e são abertas pelo React desde a 207 (`docs/02_MAPA_DE_PAGINAS_E_UX.md:151`
  diz o certo).
- A constituição proíbe Jinja em código novo ("rota nova nunca retorna HTML",
  `.specify/memory/constitution.md:62`; "`render_template`, templates […] proibido em código
  novo", `:259-261`) e manda não apagar nem "limpar" o que está vivo. A 183 decidiu reusar a rota
  Jinja em vez de reescrever a impressão em React
  (`specs/183-figurinos-modulo-completo/research.md:62-77`); o hotfix `5795e01` ("1 ficha por
  escalação", 17/08) foi o último a mudar o comportamento da rota `print-event` — só o
  `routes.py`; o template não muda desde a 207 (`1ea9697`, 04/08), e o último commit no arquivo
  da rota é `5ab99db` (245, 19/08), que só tirou as outras rotas. Os três são **anteriores** à
  pausa da remoção do Jinja (20/08, `a6a7bca`): desde então nenhum commit tocou `app/templates/`.
  O bloco da folha de acessórios seria a primeira edição de template Jinja depois da pausa.

**A caixa "Separado" do figurino**

- É `EventRole.figurino_done_at` (`app/models.py:587`): um carimbo de data por escalação.
- Marca: `POST /api/roles/<id>/figurino-done` (`app/api/agenda_write.py:232-250`) →
  `set_figurino_done` (`app/calendar/casting_ops.py:596-609`), que grava o carimbo e um
  `EventLog` "Separou figurino de <personagem>" com `actor_role="Figurino"` fixo. Desmarca:
  `DELETE` da mesma rota (`agenda_write.py:1855-1872`) → `clear_figurino_done`
  (`app/calendar/event_ops.py:1372-1388`). Trocar o talento da vaga zera o carimbo
  (`casting_ops.py:142-144`). O gêmeo Jinja da marcação continua registrado: `_handle_figurino_done`
  (`app/calendar/routes.py:620-630`), despachado pelo `POST /events/<id>` (`:1560`, `:1583`).
- `[texto que mente]` a docstring de `set_figurino_done` diz "a RBAC (Figurino/superadmin) é
  aplicada nos adaptadores" (`casting_ops.py:599`); o adaptador aplica `_CAN_EDIT_EVENT`
  (`agenda_write.py:243`), que inclui Casting, Comercial e Financeiro. Só a **tela** restringe:
  a caixa aparece com `flags.show_figurino` (`FigurinoSection.tsx:107`, `:148`).
- A Home cobra a caixa: `compute_figurino_tasks` (`app/api/dashboard_service.py:96-121`) lista
  como pendência toda escalação de personagem com talento, não recusada e sem carimbo, em evento
  não cancelado **a partir da data de corte** — e não "futura": o filtro `future_events` é
  `start_at >= cutoff` (`:33`), e o corte é `SiteSetting.release_date`, ou hoje se ela estiver
  vazia (`dashboard_cutoff`, `:19-23`). No espelho o corte é **01/06/2026**: evento que já passou
  continua na lista do Figurino até alguém marcar. O painel só vai para Figurino e Superadmin
  (`:430`, `:450-458`).
- **A caixa é usada, e muito** — a premissa do PLANO ("marcada em 4 de 46 escalações") não se
  reproduz no espelho de 30/09: 651 de 1.391 vagas de personagem têm o carimbo, e de junho a
  agosto são **todas** (seção 3.2). O "todas" começa exatamente no corte da Home (01/06): a lista
  de pendências não solta o evento que já passou, e é ela que leva a 100% — os eventos de abril
  e maio, anteriores ao corte, ficaram em 33% e 39%.

**O "padrão do aniversariante" que a premissa cita (Observação rotulada)**

- `EventObservation` (`app/models.py:803-816`): `obs_type` (`text`/`link`/`image`), `content`,
  `file_path`, `label` (`String(200)`) e `created_at`. Sem autor, sem `updated_at`.
- Só existe criar e apagar (`app/calendar/observation_ops.py:19-65` e `:68-84`); não há edição.
  Os dois endpoints são **sem gate de papel** — qualquer usuário logado do ERP cria
  (`app/api/agenda_write.py:403-464`, docstring "Sem gate de papel") e apaga (`:467-480`).
- A observação "Aniversariante" é montada em `app/formularios/pre_evento_ops.py:282-299` e só
  nasce quando o evento é criado a partir do formulário; o plano 4a (seção 2) mapeia o caminho
  inteiro. No espelho ela tem **zero linhas**, e não há nenhuma observação com rótulo ou texto de
  acessório (seção 3.3).
- A tela de observações (`components/EventDetail/ObservacoesSection.tsx`) fica na aba **Resumo**
  (`EventDetailPage.tsx:99`); o conteúdo é um `<input>` de uma linha (`:123-129`), o rótulo é um
  campo livre "Rótulo (opcional)" (`:131-137`), e cada item tem um ✕ visível a todos (`:42-52`).
- A observação vai no detalhe do evento para todo papel interno
  (`app/api/agenda_read.py:908-919`, fora de qualquer `if flags[...]`).

**O que mais guarda "coisa do show" hoje**

- `EnsaioMaterial` (`app/models.py:837-854`): arquivo ou link de referência do ensaio, com
  `user_id`. É o único artefato que a pessoa de Ensaio grava no evento; no espelho há **uma**
  linha (seção 3.3).
- `FigurinoSheet.pieces` (`app/models.py:479`, lido por `pieces_list`, `:492-513`): JSON de
  `{"name", "qty"}` por **personagem**, do catálogo — o que o figurino tem, não o que o show
  daquele dia leva. É a forma que a tabela de conferência do template já sabe imprimir.
- O portal já tem uma tela de figurino do evento: `GET /api/portal/events/<id>/figurino`
  (`app/api/portal_figurino.py:31-67`) devolve ao artista a ficha do personagem dele e, a quem
  está escalado como **coordenador**, as fichas do **elenco inteiro** (`get_figurino`,
  `app/talent_portal/portal_ops.py:505`, `:539-542`; `is_event_coordinator`, `:484-491`; a tela é
  `frontend/apps/portal/src/pages/PortalFigurinoPage.tsx`). É o lugar onde a lista de acessórios
  caberia no portal, se o dono quiser (Q4). Quem está no portal não é usuário do ERP
  (`session["talent_id"]`, `app/api/portal_auth.py:93`) e não abre a impressão.

**A "ficha manual de hoje"**

- Não deixou rastro no sistema: nenhuma observação, nenhum material de ensaio, nenhum anexo de
  figurino com esse conteúdo (seção 3.3). É papel (ou arquivo) fora do ERP. O que o código mostra
  é só o costume que a cerca: a folha de figurino já reserva linhas vazias para acréscimos à mão
  e leva as colunas M/R/D e a assinatura do Coordenador. Como ela é de fato — uma lista só para o
  show, ou um bloco por personagem; com ou sem quantidade — só o dono sabe (seção 7, Q1).

**Sync do Google e exclusão (303)**

- O que prende um evento ao sistema é `PresoAoEvento` (`app/calendar/sumico_ops.py:78-104`):
  venda, comprovantes, contrato, escalados e grupo. Observação, material de ensaio e logística
  **não** contam (`:175-204`).
- `EventObservation`, `EventRole`, ensaios e `EnsaioMaterial` saem por cascade do ORM; as outras
  tabelas do evento são limpas à mão em `_clear_event_side_tables`
  (`app/calendar/routes.py:263-306`, lista em `:312-314`). Coluna nova em `calendar_events` vai
  embora com a linha; tabela nova teria de entrar num dos dois caminhos.
- A última migration é `a7c3e91f4d28` (303), filha de `e5a1c7d93b20`
  (`migrations/versions/a7c3e91f4d28_evento_sumiu_do_google.py:23-24`).

**O sino (272)**

- `notificacoes_ops.emitir` (`app/notificacoes/notificacoes_ops.py:111-195`) grava um aviso por
  destinatário, resolvido por papel (`resolver_destinatarios`, `:92-108`), com `dedupe_key` e sem
  commit próprio. Os tipos hoje são cinco (`:54-58`); nenhum é dirigido ao Figurino.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho vai até 30/09 à noite (`event_logs` até 30/09 23:08; `audit_logs` até 01/10 04:54).
Nenhuma contagem abaixo depende de algo que tenha mudado com o deploy da 303; ainda assim, as de
3.2 se repetem em produção antes do specify, porque são elas que derrubam a premissa.

### 3.1 Quem é Ensaio, Figurino e Casting

| Papel | Usuários | Ativos |
|---|---|---|
| ENSAIO | 2 | 2 |
| FIGURINO | 5 | 5 |
| CASTING | 2 | 2 |
| SUPERADMIN | 3 | 3 |

Os 2 usuários de Ensaio têm **só** esse papel; dos 5 de Figurino, 4 têm só Figurino e 1 acumula
Comercial e Artista 3D. Quem escreve a ficha (Ensaio) e quem a lê (Figurino) são pessoas
diferentes — a D10 não é formalidade.

```sql
SELECT r.name, count(DISTINCT ur.user_id) AS usuarios,
       count(DISTINCT ur.user_id) FILTER (WHERE u.is_active) AS ativos
FROM roles r LEFT JOIN user_roles ur ON ur.role_id = r.id LEFT JOIN users u ON u.id = ur.user_id
GROUP BY r.name ORDER BY 1;

SELECT u.id, string_agg(r.name, '+' ORDER BY r.name) AS papeis
FROM users u JOIN user_roles ur ON ur.user_id = u.id JOIN roles r ON r.id = ur.role_id
GROUP BY u.id HAVING bool_or(r.name IN ('ENSAIO','FIGURINO','CASTING')) ORDER BY u.id;
```

O histórico **não mede** quanto a pessoa de Ensaio escreve no ERP. Desde julho ele tem 961 linhas
"Casting", 702 "Figurino", 623 "Comercial" e nenhuma "Ensaio" (uma única em todo o espelho, de
19/06) — mas `actor_role` é um rótulo fixo de cada operação, não o papel de quem clicou, e a única
operação que grava "Ensaio" é vincular ensaio órfão (`link_ensaio_to_show`,
`app/calendar/event_ops.py:1721-1730`, e o gêmeo Jinja `link_ensaio_parent`,
`app/calendar/routes.py:2692-2718`, que repete a gravação em vez de chamar o núcleo). Agendar,
editar e cancelar ensaio (`create_ensaio`,
`:1625-1661`) e os materiais não gravam `EventLog` nem `AuditLog`: não há como saber quem os fez.
O que o banco mostra é que o trio de `_CAN_ENSAIO` agenda ensaio pelo sistema todo mês — 14, 12, 6
e 11 ensaios ligados a show de junho a setembro. Na auditoria geral, o papel ENSAIO aparece em 5
ações de gastos (4 criações e 1 exclusão). A tela tem de ser curta de qualquer forma; só não dá
para afirmar que a ficha será "a primeira coisa" que essa pessoa digita.

```sql
SELECT actor_role, count(*), max(created_at)::date FROM event_logs
WHERE created_at >= '2026-07-01' GROUP BY 1 ORDER BY 2 DESC;
SELECT actor_role, entity_type, action, count(*) FROM audit_logs
WHERE actor_role ILIKE '%ensaio%' GROUP BY 1,2,3;
SELECT to_char(start_at,'YYYY-MM'), count(*), count(parent_event_id) FROM calendar_events
WHERE event_type = 'ENSAIO' GROUP BY 1 ORDER BY 1;
```

### 3.2 A caixa "Separado" — a premissa "4 de 46" não se reproduz

| Mês do evento | Vagas de personagem | Com talento | Com "Separado" |
|---|---|---|---|
| jan–mar/2026 | 263 | 0 | 0 |
| abr/2026 | 92 | 0 | 30 |
| mai/2026 | 119 | 32 | 47 |
| jun/2026 | 197 | 196 | 197 |
| jul/2026 | 86 | 86 | 86 |
| ago/2026 | 155 | 155 | 155 |
| set/2026 | 148 | 143 | 136 |
| out/2026 em diante (futuro) | 331 | 63 | 0 |
| **Total** | **1.391** | **675** | **651** |

- O que este plano chama de "escalação de personagem" é a **vaga** (`EventRole` que não é
  `extra`), com ou sem talento: das 1.391, só 675 têm `talent_id`. Até abril nenhuma vaga tem
  talento no banco, e mesmo assim 30 de abril e 16 de maio foram marcadas sem talento — o
  carimbo não exige um. De junho em diante vaga e escalação
  praticamente coincidem (437 de 438 de junho a agosto). Das 331 futuras, só 63 já têm talento:
  são essas que a Home cobra hoje (`compute_figurino_tasks` exige `talent_id`).
- De junho a agosto, **100%** das escalações foram marcadas, em todos os tipos de evento (R&I
  208/208, SHOW 137/137, CORP 72/72; as outras 21 — sem tipo, VM e "RI" — também). Na última
  semana de setembro (23–30/09), 33 de 36.
- Quem marca é o Figurino: 692 registros "Separou figurino de …" no histórico, de 1 a 3 pessoas
  por mês, em 66 dias diferentes entre abril e 30/09. Cruzando o nome gravado com os papéis de
  hoje: 665 por 3 usuários de Figurino e 27 por um Superadmin — nenhum por Casting, Comercial ou
  Financeiro, que o gate do servidor deixaria passar (é o que sustenta a premissa 13). É uso
  recorrente, mas **não é só** marca
  do dia a dia: 101 das 692 foram dadas num dia só (06/07), e 82 das 197 escalações de junho só
  foram marcadas em julho, com o evento já passado — limpeza da lista de pendências da Home, que
  desde o corte de 01/06 mantém o evento passado na fila (seção 2).
- Em agosto e setembro a marca é dada na véspera: em média 0,4 dia antes do evento, e cerca de um
  terço depois que ele já passou (50 de 155 em agosto, 49 de 136 em setembro). Em junho a média é
  de 3,9 dias **depois** do evento (111 de 197 marcadas depois); em julho, 39 de 86. Por isso
  **todo evento futuro aparece com zero** — 0 de 331 hoje. O "4 de 46" do PLANO é compatível com
  uma contagem feita só sobre os eventos que ainda iam acontecer, e não mede o uso.
- Ressalva de fuso: `figurino_done_at` é gravado com `datetime.now(tz=tz)` (com fuso) numa coluna
  sem fuso, e `start_at` é horário de parede de São Paulo. Se a sessão do Postgres de produção
  estiver em UTC — é como `_serialize_logs` lê o `EventLog`, gravado do mesmo jeito
  (`app/api/agenda_read.py:217-220`) —, o carimbo está 3 h adiantado: a média de agosto e
  setembro vira 0,5 dia e os "depois" caem para 38 e 44. A conclusão não muda. [não conferido:
  o fuso da sessão do banco de produção; no espelho é `America/Sao_Paulo`]
- Consequência: o motivo dado para "sem caixa Separado" caiu — a caixa é usada. Mas o 100% de
  junho a agosto é a caixa **com** a cobrança da Home por trás; nos eventos anteriores ao corte
  (abril e maio), que a lista de hoje não cobra, ela ficou em 33% e 39%. Ter ou não a caixa nos
  acessórios, e com ou sem a Home, deixa de ser premissa e vira a Q2.

```sql
SELECT to_char(e.start_at,'YYYY-MM') AS mes, count(*) AS vagas, count(er.talent_id) AS com_talento,
       count(*) FILTER (WHERE er.figurino_done_at IS NOT NULL) AS separado
FROM event_roles er JOIN calendar_events e ON e.id = er.event_id
WHERE er.role_type <> 'extra' GROUP BY 1 ORDER BY 1;

SELECT to_char(e.start_at,'YYYY-MM') AS mes, count(*) AS marcadas,
       count(*) FILTER (WHERE er.figurino_done_at <  e.start_at) AS antes,
       count(*) FILTER (WHERE er.figurino_done_at >= e.start_at) AS depois,
       round(avg(extract(epoch FROM (e.start_at - er.figurino_done_at))/86400)::numeric, 1)
FROM event_roles er JOIN calendar_events e ON e.id = er.event_id
WHERE er.figurino_done_at IS NOT NULL AND er.role_type <> 'extra' GROUP BY 1 ORDER BY 1;

SELECT to_char(created_at,'YYYY-MM'), count(*), count(DISTINCT actor_name)
FROM event_logs WHERE message LIKE 'Separou figurino de %' GROUP BY 1 ORDER BY 1;

-- acrescentadas na conferência de 02/10: dias de marcação, mês da marca × mês do evento, corte
SELECT created_at::date, count(*) FROM event_logs
WHERE message LIKE 'Separou figurino de %' GROUP BY 1 ORDER BY 2 DESC;
SELECT to_char(er.figurino_done_at,'YYYY-MM') AS marcado_em, to_char(e.start_at,'YYYY-MM') AS mes,
       count(*)
FROM event_roles er JOIN calendar_events e ON e.id = er.event_id
WHERE er.figurino_done_at IS NOT NULL AND er.role_type <> 'extra' GROUP BY 1, 2 ORDER BY 1, 2;
SELECT release_date FROM site_settings;
-- papéis (de hoje) de quem marcou, pelo nome gravado no histórico
SELECT (SELECT string_agg(r.name, '+' ORDER BY r.name) FROM users u
        JOIN user_roles ur ON ur.user_id = u.id JOIN roles r ON r.id = ur.role_id
        WHERE u.name = l.actor_name) AS papeis, count(*), count(DISTINCT l.actor_name)
FROM event_logs l WHERE l.message LIKE 'Separou figurino de %' GROUP BY 1;
```

### 3.3 Onde a ficha manual poderia estar hoje — e não está

| O quê | Linhas | Observação |
|---|---|---|
| `event_observations` | 47 em 35 eventos (26 texto, 21 imagem, 0 link) | só 7 com rótulo, todos frases soltas |
| Observação com rótulo "Aniversariante" | 0 | o "padrão" que a premissa cita nunca gravou uma linha |
| Observação com rótulo ou texto de acessório | 0 | |
| `ensaio_materials` | 1 (um arquivo, de 01/06) | o painel "Materiais de ensaio" não é usado |
| `figurino_sheets` | 634 (630 com peças; média 6,9 peças, máximo 21; 1 com `notes`) | |
| Peças de ficha que são objeto de cena (varinha, espada, escudo, microfone, cetro…) | 19 em 18 fichas, de 4.329 peças | o catálogo guarda roupa, não acessório de show |

A ficha manual não passa pelo ERP. A observação é um recurso de uso raro (47 linhas em quatro
meses) e sem rótulo padronizado: uma "Observação rotulada Acessórios" não herdaria hábito nenhum.

```sql
SELECT count(*), count(DISTINCT event_id), count(*) FILTER (WHERE label IS NOT NULL),
       count(*) FILTER (WHERE obs_type='text'), count(*) FILTER (WHERE obs_type='image')
FROM event_observations;
SELECT count(*) FROM event_observations
WHERE label ILIKE '%acess%' OR content ILIKE '%acess_ri%' OR label ILIKE '%aniversariante%';
SELECT count(*), count(DISTINCT event_id) FROM ensaio_materials;
SELECT count(*), round(avg(json_array_length(pieces::json)), 1), max(json_array_length(pieces::json))
FROM figurino_sheets WHERE pieces IS NOT NULL AND pieces <> '';
SELECT count(*), count(DISTINCT fs.id)
FROM figurino_sheets fs, json_array_elements(fs.pieces::json) p
WHERE fs.pieces IS NOT NULL AND fs.pieces <> '' AND json_typeof(p) = 'object'
  AND p->>'name' ~* '(microfone|varinha|espada|escudo|cesta|cetro|arco e|flecha|instrumento|viol[aã]o|bolha|bal[aã]o|martelo|tridente|livro|lanterna|bast[aã]o)';
```

### 3.4 Quantas fichas, e quando

| Tipo de evento (futuros, não cancelados, a partir de 01/10) | Eventos | Com ensaio agendado |
|---|---|---|
| R&I | 57 | 0 |
| SHOW | 20 | 20 |
| CORP | 9 | 0 |
| VM | 5 | 0 |
| EDUCAMANTO | 4 | 0 |
| sem tipo | 1 | 0 |
| **Total** | **96** | **20** |

- "Show", no sistema, é o tipo `SHOW` — o único que tem ensaio: os 20 futuros têm ensaio
  agendado, e nenhum evento de outro tipo tem `needs_rehearsal`. São de 8 a 15 shows por mês (13,
  9, 9, 15, 10 de maio a setembro), com 4,3 personagens em média (máximo 13); os 20 futuros têm
  5,6 em média (máximo 14). É esse o volume de fichas que a pessoa de Ensaio escreveria se a
  ficha for só de show: **duas a quatro por semana** (se a ficha existe também nos outros tipos
  é a Q6; R&I e corporativo somam mais 66 eventos futuros, e todos os não-show, 76).
- A ordem natural favorece a D10: de junho a setembro, 31 dos 43 shows tiveram ensaio pelo
  sistema, com o último ensaio em mediana **3,3 dias antes** do show; o Figurino separa na
  véspera. Em só 1 dos 43 a separação começou antes do último ensaio. Quem imprime na véspera
  encontra a ficha escrita, se ela for escrita no ensaio.
- 2 dos 96 eventos futuros são satélites de grupo (055/246).
- Quase não há show repetido de onde copiar uma ficha inteira: os 76 shows de maio em diante
  (56 passados e os 20 futuros) têm **74** conjuntos de personagens diferentes — só 2 elencos
  idênticos aparecem duas vezes. E nenhum evento do tipo SHOW, de maio em diante, é líder ou
  satélite de grupo comercial (os grupos são de CORP, R&I e EDUCAMANTO). É o que sustenta a
  premissa 9. _(acrescentado na revisão de negócio de 02/10)_

```sql
-- acrescentadas na revisão de negócio de 02/10: elencos repetidos e shows em grupo
WITH s AS (
  SELECT e.id, (SELECT string_agg(x.cn, ' | ' ORDER BY x.cn)
                FROM (SELECT DISTINCT lower(trim(r.character_name)) AS cn FROM event_roles r
                      WHERE r.event_id = e.id AND r.role_type <> 'extra') x) AS elenco
  FROM calendar_events e
  WHERE e.event_type = 'SHOW' AND e.cancelled_at IS NULL AND e.start_at >= '2026-05-01'),
g AS (SELECT elenco, count(*) AS n FROM s WHERE elenco IS NOT NULL GROUP BY 1)
SELECT count(*) AS conjuntos, sum(n) AS shows, count(*) FILTER (WHERE n > 1) AS repetidos,
       max(n) FROM g;
SELECT event_type, count(*) FILTER (WHERE group_leader_id IS NOT NULL) AS satelites,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM calendar_events c
                                      WHERE c.group_leader_id = e.id)) AS lideres
FROM calendar_events e
WHERE e.start_at >= '2026-05-01' AND e.cancelled_at IS NULL GROUP BY 1 ORDER BY 1;
```

```sql
SELECT event_type, count(*) AS futuros, count(*) FILTER (WHERE needs_rehearsal) AS precisa_ensaio,
       count(*) FILTER (WHERE EXISTS (SELECT 1 FROM calendar_events c
                                      WHERE c.parent_event_id = e.id)) AS com_ensaio
FROM calendar_events e
WHERE e.start_at >= '2026-10-01' AND e.cancelled_at IS NULL AND coalesce(e.event_type,'') <> 'ENSAIO'
GROUP BY 1 ORDER BY 2 DESC;

WITH s AS (
  SELECT e.id, e.start_at,
         (SELECT max(c.start_at) FROM calendar_events c WHERE c.parent_event_id = e.id) AS ultimo_ensaio,
         (SELECT min(r.figurino_done_at) FROM event_roles r
          WHERE r.event_id = e.id AND r.role_type <> 'extra') AS primeira_separacao
  FROM calendar_events e
  WHERE e.event_type = 'SHOW' AND e.cancelled_at IS NULL
    AND e.start_at >= '2026-06-01' AND e.start_at < '2026-10-01')
SELECT count(*), count(ultimo_ensaio),
       percentile_cont(0.5) WITHIN GROUP (ORDER BY extract(epoch FROM (start_at - ultimo_ensaio))/86400),
       count(*) FILTER (WHERE primeira_separacao < ultimo_ensaio)
FROM s;
```

**Recontar em produção** (só leitura, antes do specify): a tabela de 3.2 e a de 3.4. Motivo: 3.2
contradiz uma premissa escrita no PLANO, e o dono vai querer ver o número de produção antes de
responder a Q2.

## 4. Desenho proposto

Em uma frase: a ficha é **uma lista de itens (quantidade + nome) guardada no próprio evento**,
escrita num painel novo da aba Produção por quem hoje cuida dos ensaios, lida por todos os papéis
internos, e impressa como **primeira folha** da impressão de fichas que já existe.

O desenho abaixo está escrito com as respostas **recomendadas** da seção 7. Quatro pontos dele
são regra de negócio e só valem se o dono confirmar: o formato de lista (Q1), quem escreve (Q7 —
o trio dos ensaios), em quais eventos a ficha existe (Q6 — todos, menos o ensaio) e a caixa
"Separado" (Q2). Onde a resposta muda o desenho, o texto diz.

### 4.1 Onde a ficha mora — e por que não numa Observação

A premissa do PLANO era condicional: "sem migration **se couber** numa Observação rotulada". Não
cabe, por cinco fatos da seção 2:

1. **Quem escreve.** A D10 diz que a pessoa de Ensaio escreve. O endpoint de observação não tem
   gate de papel (`agenda_write.py:403-411`): qualquer usuário cria, e qualquer usuário apaga com
   um ✕ (`:467-480`). Pôr a regra só na tela contraria o Princípio XIII.
2. **Não há edição.** Observação só se cria e se apaga; corrigir "2 varinhas" para "3" seria
   apagar e recriar.
3. **Não há autor nem data de alteração.** O Figurino precisa saber se a ficha mudou depois que
   ele imprimiu.
4. **O rótulo é texto livre** (`ObservacoesSection.tsx:131-137`): a impressão teria de achar a
   ficha comparando string ("Acessórios", "acessorios", "Acessório"…).
5. **Apareceria duas vezes** — no painel novo e na lista de Observações do Resumo.

O que cabe sem inventar tabela: **três colunas anuláveis em `calendar_events`** (o mesmo tamanho
de migration que a 303 fez com uma coluna, e que o 4a propõe com três):

| Coluna | Tipo | Significado |
|---|---|---|
| `acessorios` | `Text` nulo | JSON `[{"name": str, "qty": int}]` — a **mesma forma** de `FigurinoSheet.pieces` (`app/models.py:479`). `NULL` = o Ensaio nunca salvou; `[]` = salvou dizendo que o show não leva acessórios |
| `acessorios_updated_at` | `DateTime` nulo | quando foi salva pela última vez, em horário de parede de São Paulo — `now_sp()`, o relógio de `google_missing_since` (`sumico_ops.py:222`) e, por expressão equivalente, de `cancelled_at` (`cancel_ops.py:294`) (premissa 11). **Não** a convenção de `figurino_done_at`, que grava `datetime.now(tz=tz)` com fuso numa coluna sem fuso (seção 3.2) |
| `acessorios_updated_by_id` | `Integer` nulo, FK `users.id` com `ondelete="SET NULL"` | quem salvou. Sem o `SET NULL` (ou uma linha a mais em `delete_user`, `app/admin/user_ops.py:417-443`, que hoje solta `EnsaioMaterial.user_id`, `:437`, e não as colunas de autoria de `calendar_events`), excluir o usuário que salvou uma ficha estoura chave estrangeira |

Se a resposta da Q2 for B, entra a quarta coluna, `acessorios_done_at` (`DateTime` nulo). Se for
C, a lista deixa de ser JSON e vira tabela `event_accessories` (item por linha, com `done_at`),
declarada com `cascade="all, delete-orphan"` no relacionamento para sair junto com o evento.
_(Acréscimo da crítica de completude:)_ o cascade do ORM basta porque toda exclusão de evento
passa por `_delete_event` (`app/calendar/routes.py:309-355`, `db.session.delete`) — inclusive a
do sync (`sumico_ops.py:342-355`) — e não há `DELETE` em massa de `calendar_events` em `app/`
(conferido por `grep`). Ainda assim a FK `event_id` nasce com `ondelete="CASCADE"`, como as de
`e5a1c7d93b20` (`:69-70`), para um `DELETE` feito à mão no Shell do Render não estourar.

### 4.2 Backend

- **Migration** escrita à mão, filha da cabeça que existir no dia (hoje `a7c3e91f4d28`), só
  `add_column` anulável; `downgrade` com `drop_column`. Sem backfill.
  _(Acréscimo da crítica de completude:)_ a chave estrangeira de `acessorios_updated_by_id` nasce
  **com nome** e com `ondelete="SET NULL"`, e o `downgrade` a derruba pelo nome antes da coluna —
  o precedente é `e5a1c7d93b20` (`batch.create_foreign_key(... ondelete="SET NULL")`, `:42-47`, e
  `drop_constraint("fk_form_responses_closed_by_id_users")`, `:83`); aqui,
  `fk_calendar_events_acessorios_updated_by_id_users`. O modelo declara o mesmo
  `db.ForeignKey("users.id", ondelete="SET NULL")` — sem isso o `flask db check` acusa drift
  novo. O `downgrade` **apaga as fichas escritas**: serve ao ensaio no `manto_local`; em produção,
  voltar atrás depois do primeiro uso é reverter o código e deixar as colunas (anuláveis, ninguém
  as lê), nunca rodar o `downgrade`.
- **Modelo**: as colunas declaradas em `CalendarEvent` e uma propriedade `acessorios_list` nos
  moldes de `FigurinoSheet.pieces_list` (`app/models.py:492-513`) — JSON corrompido devolve lista
  vazia e registra aviso, nunca quebra a tela. O nome de quem salvou sai por consulta ao id, como
  `_nome_usuario` faz para `cancelled_by` (`app/api/agenda_read.py:98-103`, `:729`), sem
  relacionamento novo: o modelo já tem quatro FKs para `users` (`:278`, `:287`, `:298`, `:304`),
  e um `relationship("User")` sem `foreign_keys=` (como em `:357-358`) quebra o mapeamento na
  subida do app.
- **Núcleo novo** `app/calendar/acessorios_ops.py` (puro, sem `flask.request`):
  `normalizar_itens(raw)` (tira espaços, descarta nome vazio, `qty` inteiro de 1 a 99 com padrão
  1, nome até 120 caracteres, no máximo 60 itens; erro com `fields`), `salvar_ficha(event, itens,
  *, actor)` (grava as três colunas e um `EventLog` "Ficha de acessórios: N itens" ou "Ficha de
  acessórios: show sem acessórios", com `actor_role="Ensaio"`; **não comita** — o endpoint
  comita) e `serializar(event)`. Dois relógios na mesma função, de propósito: a coluna
  `acessorios_updated_at` leva `now_sp()`, mas o `EventLog` nasce **sem** `created_at` — o
  default é `datetime.utcnow` (`app/models.py:631`) e `_serialize_logs` lê o valor sem fuso como
  UTC (`app/api/agenda_read.py:217-220`); `now_sp()` ali poria a linha 3 h atrás no histórico.
  É o que a 303 faz (`sumico_ops.py:307`).
- **Endpoint** em `app/api/agenda_write.py`, junto dos de ensaio (`:1971-2113`), reusando
  `_can_ensaio()` (`:1971-1975`).
- **Leitura**: `serialize_event_detail` ganha `data["acessorios"]` logo depois de
  `data["materiais"]` (`app/api/agenda_read.py:867`), para todo papel — "o Figurino vê" sem flag
  nova. O evento do tipo `ENSAIO` continua saindo antes (`:782-785`), sem a chave.
- **Impressão**: `print_event_figurinos` (`app/figurino/routes.py:36-114`) passa ao template
  `acessorios=acessorios_ops.serializar(event)`; `print_sheet` (`:27-33`) passa `None`. O template
  ganha **um bloco antes do `{% for item in items %}`** (`figurino_print.html:270`): uma
  `.sheet-page` "Acessórios do show", só quando há itens.
- **Sem e-mail.** Nenhuma chamada a `send_async`/`email_service`. Sino: depende da Q5.
  _(Acréscimo da crítica de completude:)_ também sem variável de ambiente nova, sem escrita no
  Google e sem link que saia do sistema — a constituição XIV não pede trava nova. O sino é tabela
  local: `notificacoes_ops` só importa `db`, `models`, `constants` e `money` (`:8`, `:41-44`), e o
  `link_path` é relativo da SPA. O `CalendarEvent.updated_at` (`onupdate=datetime.utcnow`,
  `app/models.py:268`) muda a cada salvamento da ficha, e não faz mal: nada em `app/calendar/` nem
  em `app/api/agenda*.py` o lê (conferido por `grep`), nem o sync para decidir o que mandar ao
  Google.

### 4.3 Contratos

**`PUT /api/events/<event_id>/acessorios`** — novo.

```json
{ "itens": [ { "name": "Varinha da Fada", "qty": 2 }, { "name": "Cesta de maçãs", "qty": 1 } ] }
```

- Substitui a lista inteira (um autor por vez; não há mescla). `{"itens": []}` grava a lista
  vazia: é o "este show não leva acessórios".
- **RBAC**: `_CAN_ENSAIO` — ENSAIO, CASTING, SUPERADMIN (o recomendado da Q7; se a resposta for
  A, sai o CASTING, que passa a receber 403). Qualquer outro papel logado (inclusive
  Figurino, Comercial e o Revendedor EducaManto, cujo guard deixa passar `/api/events`) recebe
  **403** `{"error": {"message": "Sem permissão"}}`. Sem sessão: 401 do `api_login_required`.
- **404** evento inexistente. **400** se o evento é do tipo `ENSAIO` ("A ficha de acessórios é do
  show, não do ensaio.") e se algum item é inválido, com `fields`.
  _(Acréscimo da crítica de completude:)_ as chaves de `fields` seguem o padrão de lista que já
  existe (`configs[{i}].` em `app/educamanto/quote_ops.py:241`; `post_metrics[{i}].…` em
  `app/marketing/desempenho_ops.py:364-370`): `itens[<i>].name` e `itens[<i>].qty`, com o índice
  da lista **enviada** (base 0, antes de descartar as linhas vazias), e `itens` sozinho para o
  erro da lista inteira (ausente, não é lista, mais de 60). É o que deixa a tela marcar a linha
  certa.
- **200**: o detalhe do evento inteiro (`_event_detail_json`, `agenda_write.py:106-109`), como
  toda escrita da tela.

**`DELETE /api/events/<event_id>/acessorios`** — novo. Devolve a ficha ao estado "nunca
escrita" (as colunas voltam a `NULL`), para quem escreveu no evento errado. Mesmo RBAC do `PUT`
(403 aos demais), 404 para evento inexistente, 200 com o detalhe do evento; grava no histórico
"Ficha de acessórios apagada". Sem ele, a única forma de desfazer seria salvar a lista vazia —
que significa outra coisa ("não leva acessórios").

**`GET /api/events/<id>`** — alterado: chave nova, presente em todo evento que não é ensaio.

```json
"acessorios": {
  "itens": [ { "name": "Varinha da Fada", "qty": 2 } ],
  "preenchida": true,
  "updated_at": "2026-10-03T16:40:00",
  "updated_by": "Nome de quem salvou"
}
```

- `preenchida: false` + `itens: []` = o Ensaio nunca salvou. `preenchida: true` + `itens: []` =
  salvou dizendo que não há acessórios.
- No TypeScript nasce **opcional** (`acessorios?: EventoAcessorios`): backend velho com tela nova
  não mostra o painel; backend novo com tela velha ignora a chave.
- Se a Q2 for B: mais `separado_em: string | null`, e dois endpoints —
  `POST` e `DELETE /api/events/<id>/acessorios/separado`, RBAC **FIGURINO ou SUPERADMIN** (o que
  a tela mostra com `show_figurino`; 403 aos demais), 409 quando a ficha não tem itens.

**`GET /figurinos/print-event/<event_id>`** — alterado (HTML, Jinja existente): quando a ficha
tem itens, a primeira folha é a de acessórios; as folhas de figurino seguem como hoje. Mesmo
gate (`@login_required`, sem papel). Nenhuma rota nova: **nada muda no `frontend/server.js` nem
no `vite.config.ts`** — a nota do PLANO ("impressão nova precisa de entrada no `server.js`") só
valeria para uma rota separada.

**Quem pode o quê, papel a papel** (acréscimo da crítica de completude — com as respostas
recomendadas; é a matriz que o verify percorre, Princípio XIII):

| Quem | Lê a ficha (`GET /api/events/<id>`) | Escreve (`PUT` / `DELETE`) | "Separado" (Q2 = B/D) | Abre a impressão |
|---|---|---|---|---|
| Superadmin | sim | sim | sim | sim |
| Ensaio | sim | sim | **403** | sim |
| Casting | sim | sim (com a Q7 = A: **403**) | **403** | sim |
| Figurino | sim | **403** | sim | sim |
| Comercial, Financeiro, Artista 3D, Marketing | sim | **403** | **403** | sim |
| Só Revendedor EducaManto | sim | **403** | **403** | não — o guard redireciona para `/agenda` |
| Talento no portal (`session["talent_id"]`) | **401** | **401** | **401** | não — `@login_required` manda ao login |
| Sem sessão | **401** | **401** | **401** | não — idem |

- O detalhe do evento não tem gate de papel (`app/api/agenda.py:137-145`): quem entra no ERP lê.
- Com a Q4 = A, `GET /api/portal/events/<id>/figurino` **não** ganha a chave `acessorios`, nem
  para o coordenador — é um "deve faltar" do verify.
- Superadmin em "Ver como Figurino": a tela esconde a edição (`show_ensaio` segue a simulação,
  `agenda_read.py:160-166`), mas o `PUT` dele continua passando — `_can_ensaio()` lê os papéis
  reais (`agenda_write.py:1971-1975`). É o comportamento de todas as escritas da tela (o
  comentário de `can_group`, `agenda_read.py:173-175`, diz o mesmo); não muda aqui.

### 4.4 A folha impressa

Mesma gramática da folha de figurino, para o ritual de conferência ser um só:

- Título "ACESSÓRIOS DO SHOW" no lugar do nome do personagem; abaixo, o título do evento, a data
  e o horário, e o local.
- As mesmas linhas em branco: Coordenador, data e horário de retirada, data e horário de
  devolução; a mesma legenda ✓ / ✕ e M / R / D.
- A mesma tabela **M · R · D · Qtd · Item**, com os itens na ordem em que o Ensaio os escreveu, e
  cinco linhas vazias para acréscimos à mão (duas no modo compacto, acima de 14 itens).
- As mesmas duas assinaturas. Uma linha pequena no rodapé: "Ficha escrita por <nome> em
  dd/mm às HH:MM" — é o que permite ver, com o papel na mão, se ele está velho.
- Na barra de tela (que não sai no papel): "1 ficha de acessórios + N ficha(s) de figurino".
  Quando a ficha não foi escrita, o que aparece ali depende da Q3.
- _(Acréscimo da crítica de completude.)_ **O limite de 60 itens (premissa 6) não cabe numa A4.**
  O modo compacto do template baixa a linha para 20 px (`figurino_print.html:234`) e foi feito
  para o figurino, cujo máximo no espelho é 21 peças; a folha de acessórios não tem foto e cabe
  mais, mas não 60 itens de até 120 caracteres. As linhas já não se partem ao meio
  (`break-inside: avoid`, `:29`) e a `.sheet-page` só força quebra **depois** de si (`:15-16`):
  acima do que couber, a tabela continua na página seguinte, com o cabeçalho M · R · D · Qtd ·
  Item repetido (`thead` como `table-header-group`) e as assinaturas só no fim. O portão de A4
  (seção 6) passa a abrir 0, 3, 20 **e 60** itens: até onde couber, uma folha; com 60, duas
  páginas legíveis, a contagem de `.sheet-page` continuando +1. Baixar o limite para o que cabe
  numa folha é a alternativa, se a medição mostrar que 60 não se lê.

### 4.5 Frontend interno

- **`AcessoriosSection.tsx`** (novo, em `components/EventDetail/`), montado na aba Produção
  **acima** de `FigurinoSection` (`EventDetailPage.tsx:115`) — a mesma prioridade da impressão.
  - Leitura (todos): lista "02 · Varinha da Fada", e "Atualizada em dd/mm às HH:MM por <nome>".
    Vazia e nunca salva: uma linha neutra, "Sem ficha de acessórios." — o aviso "O Ensaio ainda
    não escreveu a ficha de acessórios." só aparece se a Q3 for B, C ou D, e só em show que
    ainda não aconteceu (premissa 16). Salva sem itens: "Este show não leva acessórios."
  - Edição (com `flags.show_ensaio`, a mesma flag do painel de Ensaios): uma linha por item —
    quantidade (numérico, padrão 1) e nome —, "+ item", remover, **Salvar** (um `PUT` com a
    lista inteira), o atalho "Este show não leva acessórios" e "Apagar ficha" (o `DELETE`, com
    confirmação). Campos de 44 px no celular: quem escreve está no ensaio, com o telefone na
    mão.
- **`lib/eventDetail.ts`**: `useSaveAcessorios(eventId)` sobre `useEventMutation`, como
  `useToggleFigurinoDone` (`:50-56`). **`lib/agenda.ts`**: o tipo, opcional, em `EventoDetalhe`
  (`:302`).
- _(Acréscimo da crítica de completude.)_ "Atualizada em dd/mm às HH:MM" e o rodapé da folha leem
  um ISO **sem fuso** em horário de parede. A fonte única de data é
  `frontend/packages/ui/src/lib/date.ts` (o cabeçalho, `:9-15`, explica por que string sem fuso
  é lida como hora local); ela tem `formatShortDate` e `formatRelativeDay`, nenhum com hora. Se
  não houver formatador de data + hora reaproveitável no app, ele nasce **ali** (exportado em
  `packages/ui/src/index.ts`), não dentro do painel.
- **`FigurinoSection.tsx`**: "Imprimir fichas" passa a aparecer também quando há acessórios e
  nenhum personagem (`:157`). _(13/10, 1c-Q7 = A)_ No evento cancelado o botão não aparece, e o
  painel de acessórios mostra a ficha sem a edição (a trava do servidor é da 1c; 4.9).
- **`EnsaioSection.tsx`** (`EnsaioOwnPanel`, `:184`): na tela do ensaio, um link "Ficha de
  acessórios do show" para `/events/<show>?aba=producao`. A pessoa abre o ensaio pela agenda; a
  ficha mora no show. _(Costura de 13/10, sexta rodada — 2b-Q7 = B, Peça 3 da 2b.)_ Com o ensaio
  que serve a mais de um evento, o link passa a ser **um por evento a que o ensaio serve** (o pai
  e os ligados, `serve_tambem_a` no detalhe do ensaio), cada um com o nome do evento; quem subir
  depois (a 2b na noite 7, a 4c na 9, ordem A) rebaseia o `EnsaioOwnPanel`. _(Costura da sétima
  rodada, 13/10 — 2b-Q15 = B.)_ O ensaio compartilhado vale entre **quaisquer** eventos (SHOW com
  SHOW, SHOW com EducaManto, e até um corporativo, que pode ter ensaio sem "precisa ensaio" —
  premissa 40 da 2b), então o link é um por evento servido também entre shows, não só no musical.
  Com a **Q6 = A** daqui (ficha só nos eventos que pedem ensaio), o evento servido que não pede
  ensaio (o corporativo) não tem ficha e não ganha link; com a B, recomendada, todos ganham.

### 4.6 Portal e público

Nada. A D10 nomeia Ensaio, Figurino e a impressão; o portal só entra se o dono responder B ou C
na Q4. Nesse caso o caminho é uma chave **opcional** `acessorios` na resposta de
`GET /api/portal/events/<id>/figurino` (`app/api/portal_figurino.py:48-67`), preenchida só para
quem a Q4 liberar, e um bloco no topo de `PortalFigurinoPage.tsx` — sem endpoint novo.
_(Segunda rodada de 06/10 — 1c-Q4: "Evento cancelado não deve ficar mostrando para o talento".)_
No evento cancelado a chave não vai: o cartão do evento já some do portal, mas essa tela, aberta
por endereço direto, não olha cancelamento (`app/api/portal_figurino.py:31-67`) e a 1c não a
toca — a lista de acessórios, que é conteúdo novo nela, não reabre o cancelado ao talento.

A opção D da Q4 (o coordenador marca retirada e devolução item por item) não está desenhada
aqui: pede item por linha (a tabela da Q2 = C), endpoint de escrita no portal e a regra de "até
quando marca" que o 4b discute para o checklist — é entrega própria, a planejar se o dono a
escolher.

### 4.7 Docs

`docs/01` (colunas, endpoint, e a correção de `:1456-1458` e `:1920`, que mentem sobre a
`print-event`), `docs/02` (painel e folha), `docs/03` (entrada da feature), `docs/04` (o fluxo
Ensaio → Figurino → papel), `docs/00:103` (a linha do papel ENSAIO, com a referência de linha
vencida), `docs/05` (dívidas da seção 8).

_(Acréscimo da crítica de completude — onde, em cada doc, para o `/speckit-implement` não
procurar:)_ no `docs/01`, a linha de `calendar_events` da tabela de modelos (`:221`: as três
colunas e a FK `acessorios_updated_by_id`→`users`, `SET NULL`), o cabeçalho de "head" das
migrations (`:11`), a tabela de endpoints da agenda (uma linha `PUT`/`DELETE` junto de
`:700-713`), o payload do detalhe do evento e a lista "RBAC das escritas novas" (`:715-725`), e a
tabela de gates do §4.3 — a constituição XIII manda o gate novo para lá
(`:218`): os dois endpoints entram na linha de `_CAN_ENSAIO` (`:1598`). As linhas vizinhas
também mentem e são corrigidas junto, porque são as mesmas que se vai editar: `:1598` cita
`_CAN_ENSAIO` em `routes.py:50` (hoje `:63`), `:1599` e `:1540` citam `_CAN_ENSAIO_MATERIAL` em
`:3627` (hoje `:4072`), e `:1540` cita `show_ensaio` em `agenda_read.py:141` (hoje `:182`) e o
painel do Ensaio em `dashboard_service.py:451` (hoje `:462`). No `docs/04`, a linha do domínio
Figurino (`:501`, "impressão por evento") ganha a folha de acessórios. O comentário `RBAC:` do
topo de `agenda_write.py` (`:6`) já diz "cada view chama o seu" e não muda.

### 4.8 O que NÃO fazer, e por quê

- **Não usar `EventObservation` nem `EnsaioMaterial`** — 4.1. O material de ensaio tem o gate
  certo, mas é arquivo ou link: item de acessório gravado ali apareceria como link quebrado no
  painel "Materiais de ensaio" de quem estiver com a tela velha.
- **Não criar rota nem template Jinja novos, nem reescrever a impressão em React.** A
  constituição proíbe Jinja novo; a impressão em React seria um segundo trabalho de impressão, e a
  D10 pede a ficha **na mesma impressão, antes** das de figurino. Um bloco a mais no template
  vivo é manutenção do que existe — mas sem precedente: o hotfix `5795e01` mexeu só na rota, e
  nada em `app/templates/` foi editado depois da pausa de 20/08 (seção 2). A leitura "bloco em
  template existente não é Jinja novo" é minha; a constituição (`:259-261`) cita "templates" na
  lista do proibido em código novo, e por isso vai como premissa 5, para o dono discordar.
- **Não mexer em `FigurinoSheet.pieces`**: é o catálogo do personagem, vale para todos os
  eventos; a ficha de acessórios é do show daquele dia.
- **Não mexer em `PresoAoEvento`** (303): ficha de acessórios, como observação e material de
  ensaio, não prende evento ao sistema.
- **Não mudar o gate do "Separado" do figurino** (`_CAN_EDIT_EVENT`) nem a docstring que mente:
  vai como dívida no `docs/05`, fora desta entrega.
- **Não copiar ficha entre eventos, não sugerir itens, não ter cadastro de acessórios** — quase
  não há show de elenco idêntico de onde copiar (74 elencos diferentes em 76 shows, seção 3.4);
  atalhos entram depois, se o uso pedir (premissa 9).

### 4.9 Cenários de borda, por classe (acréscimo da crítica de completude)

O que a ficha faz em cada classe de cenário — para a spec não descobrir no meio. Onde a linha
só repete uma premissa, ela aponta a premissa.

| Classe | O que acontece |
|---|---|
| Erro de entrada | Corpo que não é JSON, `itens` ausente ou que não é lista, item que não é objeto → **400** com `fields`, nada gravado. `qty` booleano (`true` é `int` no Python) ou decimal → 400, não "vira 1". Nome repetido é aceito (duas linhas iguais são duas linhas). |
| Vazio | `NULL` × `[]` (premissa 7). Evento **sem personagem** e com ficha: a rota de impressão já renderiza com `items` vazio, sem redirecionar (`figurino/routes.py:64`, `:113`) — sai só a folha de acessórios. Sem personagem e sem ficha: a página só com a barra, como hoje. |
| Concorrência | Dois salvando a ficha: o último vence (premissa 8). Se a Q2 for B ou D, há uma corrida que importa — o Figurino marca "separado" olhando uma lista que o Ensaio trocou há um minuto: premissa 18. |
| Evento cancelado | Aceita `PUT`/`DELETE` e imprime, como as escritas da tela que a 1c não recusa (premissa 10; o que o cancelado passa a recusar é assunto da 1c — a 1c-Q2 e a 1c-Q5 já listaram ações, e a 1c-Q7~~, aberta,~~ decide o resto da tela — _conferência de 13/10_: respondida A, ver o fim desta linha). Mas **não avisa nem cobra**: o aviso da Q3, o sino da Q5 e as listas da Home (Q2 = D, Q3 = C) pulam evento com `cancelled_at`, como a Home já faz (`dashboard_service.py:37`, `:157`). _(Segunda rodada de 06/10 — 1c-Q2, Q4 e Q5.)_ **Sai de toda lista**: Home do Figurino, aviso, sino, e nenhuma lista de escolha do sistema mostra o cancelado; a ficha fica só na tela do evento, que sai da agenda e das outras telas e se abre pela parte do sistema que mostra cancelados (a página de Cancelamentos e o card do período, da 1c) ou por link direto. **"Imprimir fichas" não é lista**: é o botão do painel Figurino dessa tela, e a rota imprime o cancelado hoje (`figurino/routes.py:63`). **Escrever a ficha** não está entre o que a 1c-Q5 recusa no cancelado (escalar ou convidar, link de avaliação, pedido de produção de figurino — a ficha não abre pedido nem fala com ninguém de fora). ~~Se a tela do cancelado ainda escreve e imprime é a **1c-Q7, aberta**, regra para todo cancelado: com A (a recomendada lá) ou C, o `PUT` e o `DELETE` passam pela trava única da 1c (recusa com o motivo, código `cancelado`, nada gravado), o "Imprimir fichas" some e a rota recusa, e o painel esconde a edição; com B, fica como está nesta linha (seção 9).~~ _(13/10, 1c-Q7 = A com os dados de venda editáveis — "de resto melhor não dar para mexer")_ **A ficha do cancelado só se lê**: o `PUT` e o `DELETE` (e o marcar/desmarcar "Separado", se a Q2 for B) passam pela trava única da 1c (recusa com o motivo, código `cancelado`, nada gravado); o "Imprimir fichas" some do painel e a rota recusa pela mesma trava; o painel mostra a lista sem a edição. A ficha não é dado de venda. O "Aceita `PUT`/`DELETE` e imprime" do começo desta linha vale até a trava da 1c estar na base. |
| Sumiu do Google (303) | Evento **marcado** (tem dinheiro ou elenco): continua lendo, salvando e imprimindo a ficha; aviso e cobrança seguem valendo — a Home de hoje também não pula o marcado. Evento **vazio** que some: é apagado com a ficha (premissa 10), e a linha de auditoria (`sumico_ops.py:341-355`, `descricao()` em `:106-118`) não diz que havia ficha. Se o Google devolver o evento com id novo (`calendar/routes.py:300-303`), nasce outra linha, **sem** ficha. Só atinge show sem venda, sem contrato e sem ninguém escalado. |
| Grupo comercial (055/299) | Cada evento tem a sua ficha; satélite não herda e agrupar/desagrupar não toca nas colunas (premissa 9). Nenhum SHOW do espelho está em grupo. |
| Evento que veio do Google | Igual ao criado no Manto: a ficha é coluna da linha e o sync não a lê nem a escreve. Nada da ficha vai para o Google (título, descrição) — `PUT`/`DELETE` não chamam `gcal`. |
| Troca de tipo | O tipo muda pela edição do evento (`event_ops.py:930`, `:1047`) e pelo sync, quando o título muda no Google (`calendar/routes.py:2283-2285`). Show com ficha que vira `ENSAIO`: as colunas ficam, o detalhe sai sem a chave e a impressão **não** imprime a folha (mesma regra do serializador); voltando o tipo, a ficha reaparece. O `DELETE` aceita evento do tipo `ENSAIO` — é a saída para limpar; só o `PUT` devolve 400. |
| Pagamento programado / recorrente | Não se aplica: a entrega não toca em dinheiro, venda, comissão nem gasto. |
| Evento no passado | Lê, edita e imprime sem trava (nenhuma escrita do detalhe trava por data). Sem aviso (premissa 16) e **sem sino**: a regra "a 2 dias ou menos" da Q5 = B tem piso — show que já começou não avisa (premissa 19). |
| Usuário excluído | Quem salvou é excluído: `acessorios_updated_by_id` vira `NULL` pelo `SET NULL` (4.1) e a tela mostra "Atualizada em dd/mm às HH:MM", sem nome. |
| Q1 = B (por personagem) | O vínculo do item é com o **nome do personagem** (normalizado, como a impressão já casa cargos — `figurino/routes.py:71`), nunca com `EventRole.id`: o sync apaga a vaga cujo nome saiu do título do Google (`calendar/routes.py:2355-2374`), e trocar o talento não pode levar o item junto. Item cujo personagem saiu do elenco vai para um grupo "Outros" na tela e na folha; não some. |
| Cabeçalho da folha sem dado _(retomada da crítica)_ | `location` vazio em 10 dos 553 eventos do espelho (4 shows); `start_at` é anulável no modelo (`app/models.py:264`), embora nenhum evento esteja sem. A folha omite a linha que falta — nunca imprime "None" nem chama `strftime` em `None`, o que daria **500** na impressão inteira, folhas de figurino junto. Um cenário do verify cobre (seção 6). |
| Escrita simultânea em outra parte do evento _(retomada da crítica)_ | Salvar logística, editar o evento ou o sync mexendo no título enquanto o Ensaio salva a ficha: nada se perde, porque o `UPDATE` do ORM só leva as colunas alteradas e nenhuma rotina da agenda copia ou reconstrói a linha inteira (nenhum `__table__.columns` nem "duplicar evento" em `app/calendar/` e `app/api/agenda*.py`). |
| Show deixa de ser show pela edição _(retomada da crítica)_ | `aplicar_troca_de_tipo` (`event_ops.py:505`, fonte única, chamada pela edição) cancela ensaios e vagas de som ao sair de SHOW e devolve `warnings` (`docs/01:279-284`). A ficha **não** entra nessa limpeza nem nos avisos: com a Q6 = B ela vale em qualquer tipo. Com a Q6 = A, o evento que deixa de ser show fica com a ficha lida e impressa mas sem `PUT` (premissa 4) — e aí `aplicar_troca_de_tipo` acrescenta um aviso "A ficha de acessórios continua no evento; apague-a se não vale mais", para ninguém imprimir lista velha sem saber. |

## 5. Arquivos a tocar

**Backend**

- `migrations/versions/<rev>_acessorios_do_show.py` — novo, à mão: três colunas anuláveis em
  `calendar_events` (quatro se Q2 = B; tabela se Q2 = C).
- `app/models.py` — as colunas em `CalendarEvent` (perto de `needs_rehearsal`, `:316`) e a
  propriedade `acessorios_list`.
- `app/calendar/acessorios_ops.py` — novo: normalizar, salvar, serializar (e marcar/desmarcar
  separado, se Q2 = B).
- `app/api/agenda_write.py` — `PUT` e `DELETE /api/events/<id>/acessorios` (e os dois de
  "separado", se Q2 = B). O módulo já está importado em `app/api/__init__.py` (`:15`); nada a
  registrar.
- `app/admin/user_ops.py` — nada, se a FK de `acessorios_updated_by_id` nascer com
  `ondelete="SET NULL"` (4.1); sem isso, uma linha em `delete_user` (`:417-443`) para soltar a
  autoria antes de apagar o usuário.
- `app/api/agenda_read.py` — `data["acessorios"]` em `serialize_event_detail` (depois de `:867`).
- `app/figurino/routes.py` — `print_event_figurinos` passa `acessorios` ao template;
  `print_sheet` passa `None`. Atualizar a docstring do módulo (`:1-17`), que descreve as rotas.
- `app/templates/figurino_print.html` — o bloco da folha de acessórios antes do laço (`:270`) e a
  contagem da barra de tela (`:260-262`).
- `app/notificacoes/notificacoes_ops.py` — só se Q5 ≠ A: constante do tipo, entrada em
  `DESTINATARIOS_POR_KIND` (`:62`) e `notificar_ficha_acessorios()`. A entidade do aviso tem de
  ser `("calendar_event", event.id)`: é por ela que `_delete_event` apaga os avisos do evento
  excluído (`app/calendar/routes.py:353`).

**Frontend interno**

- `frontend/apps/internal/src/components/EventDetail/AcessoriosSection.tsx` — novo.
- `frontend/apps/internal/src/pages/EventDetailPage.tsx` — montar o painel acima de
  `FigurinoSection` (`:115`).
- `frontend/apps/internal/src/lib/agenda.ts` — tipo `EventoAcessorios` e a chave opcional em
  `EventoDetalhe`.
- `frontend/apps/internal/src/lib/eventDetail.ts` — `useSaveAcessorios` e o do `DELETE` ("Apagar
  ficha") (e o de "separado", se Q2 = B).
- `frontend/apps/internal/src/components/EventDetail/FigurinoSection.tsx` — condição do botão
  "Imprimir fichas" (`:157`); aviso de ficha não escrita, se Q3 = B, C ou D.
- `frontend/apps/internal/src/components/EventDetail/EnsaioSection.tsx` — link para a ficha do
  show na tela do ensaio.
- `frontend/apps/internal/src/components/notificacoes/NotificacaoItem.tsx` — ícone do tipo novo
  (`:12`), só se Q5 ≠ A.
- `frontend/apps/internal/src/components/EventDetail/ResumoSection.tsx` e
  `app/api/dashboard_service.py` + a Home — só se Q3 = C (chip na faixa e lista na Home do
  Ensaio). O `dashboard_service.py` e a Home entram também com **Q2 = D**: a lista de figurino
  de hoje é de vagas (`serialize_task_ref`, `:234-243`, um item por `EventRole`, com `role_id` e
  `character_name`), e a pendência de acessórios é por **evento** — forma nova no payload e na
  Home do Figurino, não uma linha a mais na consulta.

**Portal** — nenhum arquivo (só se Q4 = B, C ou D: `app/api/portal_figurino.py`,
`frontend/apps/portal/src/lib/portalFigurino.ts` e
`frontend/apps/portal/src/pages/PortalFigurinoPage.tsx`, com chave opcional).

**Não se toca**: `frontend/server.js`, `frontend/apps/internal/vite.config.ts`,
`app/calendar/observation_ops.py`, `app/calendar/sumico_ops.py`, `app/calendar/routes.py`. Nem o
gêmeo Jinja da tela do evento: `app/templates/event_detail.html` (rota `event_detail`,
`app/calendar/routes.py:1583-1585`) continua registrado, tem o seu próprio "Imprimir fichas"
(`:959`) e **não** ganha painel de acessórios. Ele não é servido pelo `frontend/server.js`
(`/events/<id>` é do React Router; só responde a quem bate direto no Flask), mas a folha de
acessórios sai também para quem imprimir por ali, porque a rota de impressão é a mesma.
_(Acréscimo da crítica de completude:)_ a mesma rota Jinja despacha o evento do tipo `ENSAIO`
para um segundo template, `app/templates/ensaio_detail.html` (`calendar/routes.py:1625-1636`) —
gêmeo do `EnsaioOwnPanel`. Também não ganha o link "Ficha de acessórios do show"; fica igual.

**Docs** — `docs/01_SISTEMA_E_BANCO.md`, `docs/02_MAPA_DE_PAGINAS_E_UX.md`,
`docs/03_HISTORICO_MUTACOES.md`, `docs/04_GUIA_DE_DOMINIOS.md`, `docs/00_MAPA_DO_SISTEMA.md`
(`:103`), `docs/05_DIVIDA_TECNICA.md`.

**Scripts** — `specs/NNN-ficha-acessorios/verify_NNN.py`. Nenhum script de produção: não há dado
antigo a migrar (a ficha manual está no papel).

## 6. Verificação

`verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), login só por `POST /api/auth/login`, requisições
fora de `app.app_context()`. O verify cria dois usuários descartáveis (um só ENSAIO, um só
FIGURINO) e usa um evento `SHOW` futuro já existente com elenco — **sem criar `EventRole`** — e,
no fim, devolve as três colunas ao que eram e apaga os usuários (limpando `user_roles` antes).

**Leitura**

1. `GET /api/events/<show>` como Figurino, antes de qualquer escrita: `acessorios` presente,
   `itens: []`, `preenchida: false`, `updated_at: null`.
2. `GET /api/events/<ensaio>` (evento do tipo `ENSAIO`): **sem** a chave `acessorios`.
3. Depois da escrita do cenário 5: Figurino, Comercial e Superadmin leem a mesma lista, na mesma
   ordem, com `updated_by` e `updated_at`.

**Escrita** (cada uma conferida por **conexão separada** ao banco — hotfix 257)

4. Ensaio faz `PUT` com dois itens → 200; no banco, `acessorios` é o JSON normalizado,
   `acessorios_updated_by_id` é o usuário de Ensaio, e há um `EventLog` novo "Ficha de
   acessórios: 2 itens".
5. `PUT` de novo com três itens (um com espaços nas pontas e `qty` ausente) → a lista é
   **substituída**, o nome sai aparado, `qty` vira 1.
6. `PUT` com `{"itens": []}` → `acessorios = '[]'` (não `NULL`); a leitura devolve
   `preenchida: true`.
7. Casting faz `PUT` → 200 (mesmo trio dos ensaios; com a Q7 = A o cenário inverte e passa para
   os "devem falhar": 403, nada gravado). Ensaio faz `DELETE` → 200; no banco as três
   colunas voltam a `NULL` e a leitura devolve `preenchida: false`.

**Devem falhar**

8. Figurino faz `PUT` → **403**, e a conexão separada confirma que nada mudou. Figurino faz
   `DELETE` → 403, e a ficha continua lá.
9. Comercial faz `PUT` → 403. Sem sessão → 401.
10. `PUT` num evento do tipo `ENSAIO` → 400. `PUT` em id inexistente → 404.
11. `PUT` com item sem nome, `qty` 0, `qty` "abc", nome com 500 caracteres, 61 itens → 400 com
    `fields`, nada gravado. _(Crítica de completude: "sem nome" aqui é item **sem a chave**
    `name` ou com `name` que não é texto. Nome vazio ou só de espaços é a linha em branco que a
    tela manda ao clicar "+ item" e não preencher: 4.2 diz que `normalizar_itens` a **descarta**
    — vale isso, sem 400, e o limite de 60 conta depois do descarte. Cenário a mais: lista com
    uma linha em branco no meio grava só as preenchidas, na ordem.)_
12. Se Q2 = B: Ensaio tenta marcar "separado" → 403; Figurino marca → 200; marcar com a ficha
    vazia → 409.

**Impressão** (HTML — asserção com âncora e prova por mutação, lição da 302)

13. `GET /figurinos/print-event/<show>` com a ficha preenchida: o texto "ACESSÓRIOS DO SHOW"
    aparece **uma** vez e **antes** do primeiro `class="char-name"`; cada item aparece com a
    quantidade em dois dígitos; o número de `.sheet-page` é o de antes **+ 1**.
14. Com a ficha vazia (`[]`) e com a ficha nunca escrita (`NULL`): nenhuma folha de acessórios;
    o número de `.sheet-page` é o de antes. (O texto da barra de tela segue a Q3.)
15. `GET /figurinos/<sheet_id>/print` (uma ficha só): sem folha de acessórios.
16. Mutação: trocar a ordem do bloco no template faz o cenário 13 falhar — rodar uma vez, ver
    vermelho, desfazer.
17. Item com `<b>` no nome sai escapado no HTML (o template usa `{{ }}`, autoescape ligado).

**Regressão**

18. O detalhe de um evento que nunca teve ficha tem as mesmas chaves de antes, mais
    `acessorios`; a contagem de consultas do `GET /api/events/<id>` não cresce (são colunas da
    própria linha).
19. "Separado" do figurino (`POST`/`DELETE /api/roles/<id>/figurino-done`) continua igual e não
    toca na ficha.
20. Observações e materiais de ensaio: criar e apagar continuam como antes.
21. Evento sem venda, sem elenco e **com** ficha de acessórios continua "vazio" para a 303
    (`preso_ao_evento(...).vazio` verdadeiro) — conferido chamando o núcleo, sem tocar no Google.
22. Excluir um evento com ficha (pelo núcleo, em evento descartável) não deixa resto.
23. `scripts/db/verify_207_pacote_melhorias.py` (`:141-143`) é o único verify que abre a
    `print-event`: conta `class="sheet-page` e espera **1** num evento que ele mesmo cria, sem
    ficha. Continua verde enquanto evento sem ficha não imprimir folha nenhuma — rodar depois da
    mudança. Mesmo com a Q3 = D (folha de aviso) ele segue verde: o evento dele tem "(SHOW)" só
    no título, com `event_type` vazio e `needs_rehearsal` falso (`:108-113`) — não "pede ensaio".
    O arquivo vive em `scripts/db/`, que é gitignored: não aparece em diff nem em revisão.

**Acréscimos da crítica de completude** — 4.9 e as premissas 18 a 20 não tinham cenário, e o
verify não tinha como logar nos papéis que os cenários 3, 7 e 9 citam.

- **Usuários descartáveis, um por linha da matriz de 4.3** — SUPERADMIN, ENSAIO, CASTING,
  FIGURINO, COMERCIAL, FINANCEIRO, ARTISTA_3D, MARKETING e REVENDEDOR_EDUCAMANTO, cada um com um
  papel só. O login é só por `POST /api/auth/login` com usuário descartável (constituição VIII,
  `:161`); não há senha conhecida de usuário real, então "Comercial faz `PUT`" sem um Comercial
  descartável não roda.
- **Limpeza além das colunas e dos usuários**, no `finally`, com `rollback()` antes: as linhas
  "Ficha de acessórios…" que o verify grava no histórico do show real (`EventLog` não tem FK de
  usuário e o evento não é apagado, `app/models.py:620-633`) — apagar pelos ids guardados; e os
  avisos do sino a usuários **reais** de Figurino (`Notification.user_id` só tem cascade do
  usuário, `:685`) — apagar pela `dedupe_key` do verify.
- **O show do verify fica a mais de 2 dias**, para os cenários HTTP não emitirem sino; o sino é
  exercitado pelo núcleo com o relógio injetado (cenário 30).
- **Cenário 22** chama `_delete_event(event, also_from_google=False)` (`calendar/routes.py:309`)
  com o argumento escrito: com `True` o núcleo chama o Google com o token real do espelho
  (`:344-346`).

24. Matriz inteira (4.3): Financeiro, Artista 3D e Marketing fazem `PUT` → 403. Revendedor faz
    `PUT` → 403 em JSON (não redirect, `app/__init__.py:749-753`) e abre
    `/figurinos/print-event/<show>` → 302 para `/agenda`. Superadmin faz `PUT` e `DELETE` → 200.
    Sessão de portal (cookie assinado só com `talent_id`, `test_client(use_cookies=False)`) →
    401 no `GET /api/events/<show>` e no `PUT`. Com a Q2 = B ou D, a coluna "Separado" da matriz
    também: Casting, Comercial e Revendedor no `POST` e no `DELETE …/acessorios/separado` → 403,
    nada marcado (o cenário 12 só cobre o Ensaio).
25. Corpo malformado (4.9, "Erro de entrada"): corpo que não é JSON, `itens` ausente, `itens`
    objeto, item que é string, `qty: true`, `qty: 1.5`, lista só de linhas em branco (premissa
    21) → 400 com `fields`; a conexão separada confirma que nada mudou.
26. Evento cancelado (um cancelado existente; colunas devolvidas no fim): `PUT` → 200, e o
    núcleo do sino (cenário 30) diz "não avisar" mesmo com o relógio a 1 dia. _(Segunda rodada de
    06/10.)_ A Home não traz o cancelado nem na lista do Figurino (Q2 = D) nem na do Ensaio
    (Q3 = C). ~~Com a 1c-Q7 = A ou C (aberta; A é a recomendada lá), o cenário se inverte:~~
    _(13/10, 1c-Q7 = A)_ Com a trava da 1c na base, o cenário é o invertido:
    `PUT`/`DELETE` recusados com o motivo e o código `cancelado` da 1c, nada gravado (conexão
    separada), e a `print-event` recusada pela mesma trava~~; com a 1c-Q7 = B, fica como está~~.
    O "`PUT` → 200" do começo só vale se este item subir antes da 1c.
27. Troca de tipo: `DELETE` num evento do tipo `ENSAIO` → 200 (não 400). No evento descartável
    do cenário 22, com ficha e o tipo trocado para `ENSAIO` direto no banco: o detalhe sai sem a
    chave e a `print-event` sem a folha; de volta a `SHOW`, as duas reaparecem.
28. Usuário excluído: o Ensaio descartável salva a ficha e é apagado por `delete_user`
    (`app/admin/user_ops.py:417-443`) **antes** de as colunas serem devolvidas — a exclusão não
    estoura FK, `acessorios_updated_by_id` vira `NULL` (conexão separada), a leitura dá
    `updated_by: null` com o `updated_at` intacto.
29. Só com a Q2 = B ou D (premissa 18): `POST …/acessorios/separado` com o `updated_at` velho →
    409 e nada marcado; salvar a mesma lista não desmarca; salvar lista diferente desmarca;
    "Apagar ficha" desmarca.
30. Só com a Q5 ≠ A (premissas 19 e 20): `deve_avisar_figurino` com `agora` injetado — show a 1
    dia → sim; a 3 dias → não; já começado → não; cancelado → não. A emissão pelo núcleo, com o
    mesmo relógio, duas vezes no mesmo dia → **uma** `Notification` por usuário de Figurino (a
    UNIQUE `uq_notifications_user_dedupe`, `:674`), nenhuma para Superadmin nem para quem salvou,
    com `entity_type = "calendar_event"`. Com a Q2 = B, marcar "separado" dá os avisos por lidos.
31. Cabeçalho sem local (4.9): `print-event` de um show com `location` vazio (4 no espelho) e com
    ficha → 200, a folha sem o texto "None".
32. O cenário 18 vale para evento **sem** ficha. Com ficha, o `GET /api/events/<id>` cresce no
    máximo **uma** consulta — o nome de quem salvou sai por `User.query.get`
    (`_nome_usuario`, `app/api/agenda_read.py:96-101`).

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos
tocados (`ruff format` só em `acessorios_ops.py` e na migration, que são novos); ensaio da
migration no `manto_local` (`flask db upgrade` e `downgrade` de uma revisão); **tela aberta**
(skill `manto-conferir-tela`): painel como Ensaio (edita), como Figurino (só lê) e como
Superadmin, em desktop e em **viewport de celular** — a pessoa de Ensaio digita no telefone;
**impressão aberta** no navegador, pré-visualização em A4, com 0, 3 e 20 itens (o modo compacto
não pode vazar para uma segunda folha) e com 60 (o limite; continua na página seguinte, com o
cabeçalho repetido — 4.4, acréscimo da crítica); e-mail real travado (a feature não manda
e-mail: o verify confere que nenhuma chamada a `send_async` acontece no `PUT`).

_(Acréscimo da crítica de completude.)_ **Se a Q4 for B ou C**, o portal é superfície pública
(constituição X, `:184-190`): o bloco de acessórios em `PortalFigurinoPage.tsx` é conferido em
viewport de 320 a 430 px, sem rolagem horizontal, texto de 12 px para cima — uma lista de 60
itens com nome de 120 caracteres tem de quebrar linha, não alargar a tela. E o verify ganha o
"deve faltar" do avesso: o coordenador **recebe** a chave; o artista que não é coordenador, com a
Q4 = B, **não** recebe; e, num evento cancelado, ninguém recebe — nem o coordenador (4.6, 1c-Q4).

## 7. Dúvidas de implementação (para o dono responder)

Sete decisões de negócio, em ordem de importância: as duas primeiras mudam o formato do que se
guarda e o tamanho da entrega; as duas últimas só confirmam onde a ficha existe e quem a
escreve. Nenhuma reabre a D10: quem escreve é o Ensaio, o Figurino vê, a ficha sai primeiro na
impressão, e é para agora.

### Q1 — A ficha de acessórios é uma lista única do show, é separada por personagem, ou é um texto livre?

**Por que importa:** é o que define o formato da tela, do que fica guardado e da folha impressa,
e trocar depois é refazer a entrega; a D10 pede a ficha "como a ficha manual de hoje", e a ficha
manual não deixou rastro nenhum no sistema (seção 3.3). Se puder, mande uma foto de uma ficha
manual recente — a folha impressa copia o que ela tiver.

**Recomendado:** Opção A — lista única, com quantidade e nome do item; quem usa vai escrito no
próprio item ("Varinha — Fada"). É o formato da tabela que a folha de figurino já imprime, e não
quebra quando o casting troca o personagem de mãos.

| Opção | Descrição |
|---|---|
| A | Lista única do show: Qtd + Item, na ordem em que o Ensaio escreveu. |
| B | Por personagem: cada item é ligado a um personagem do elenco e a folha agrupa por personagem. |
| C | Texto livre: um campo grande, impresso como foi escrito, sem quantidade nem colunas de conferência. |

**Resposta do dono:** _(em branco)_

### Q2 — A conferência dos acessórios fica só no papel (colunas M / R / D da folha) ou a tela do evento também ganha uma caixa "Separado", como a do figurino?

**Por que importa:** a triagem deixou os acessórios sem a caixa porque a do figurino parecia
quase não ser usada ("4 de 46"), mas no espelho ela foi marcada em 651 de 1.391 vagas de
personagem — em **todas** de junho a agosto (seção 3.2); a resposta decide se o Figurino tem
onde registrar que os acessórios foram separados, e muda o tamanho da entrega (uma caixa é
pouco; uma por item, ou a lista na Home, é bem mais).

**Recomendado:** Opção B — uma caixa só, para a ficha inteira. É o hábito que o Figurino já tem
(uma marca por unidade de trabalho), custa pouco, e a conferência item a item continua no papel,
onde já é feita. Ressalva: no figurino, o 100% de marcação vem com a lista de pendências da Home
cobrando por trás; se quiser a mesma cobrança para os acessórios, é a opção D, que custa uma
lista nova na Home do Figurino.

| Opção | Descrição |
|---|---|
| A | Sem caixa na tela. A conferência é a do papel (M / R / D), como a triagem supôs. |
| B | Uma caixa "Acessórios separados" para a ficha inteira, marcada pelo Figurino (ou Superadmin). Se o Ensaio mudar a ficha depois, a marca cai sozinha. |
| C | Uma caixa por item, como numa lista de compras. Mais cliques por show e entrega maior. |
| D | Opção B **e** os acessórios ainda não separados entram na lista de pendências do Figurino na Home, ao lado dos figurinos. |

**Resposta do dono:** _(em branco)_

### Q3 — Quando um show ainda não tem ficha de acessórios, o sistema avisa ou cobra alguém?

**Por que importa:** sem isso, quem imprime na véspera não distingue "este show não leva
acessórios" de "o Ensaio ainda não escreveu" — e a folha que falta é justamente a que a D10 quer
garantir.

**Recomendado:** Opção B — avisa quem está prestes a imprimir, sem criar cobrança nova para o
Ensaio. O Ensaio resolve o aviso escrevendo a ficha ou marcando "este show não leva acessórios".

| Opção | Descrição |
|---|---|
| A | Não avisa nem cobra. Ficha vazia simplesmente não imprime. |
| B | Nos shows que ainda não aconteceram (os eventos que pedem ensaio — hoje, os do tipo SHOW), o painel do evento e a barra da tela de impressão dizem "O Ensaio ainda não escreveu a ficha de acessórios". Nada sai no papel e ninguém é cobrado. |
| C | Opção B **e** vira pendência do Ensaio: chip na faixa de pendências do evento e uma lista "Shows sem ficha de acessórios" na Home dele. |
| D | Opção B **e** a impressão sai com uma folha de aviso no lugar da ficha, para o papel denunciar a falta. |

**Resposta do dono:** _(em branco)_

### Q4 — Além do ERP e da folha impressa, o coordenador ou o elenco vê a lista de acessórios no Portal do Artista?

**Por que importa:** quem confere os acessórios no evento é o coordenador (a folha tem a
assinatura dele), e o portal já mostra a ele as fichas de figurino do elenco inteiro; a D10 fala
só em Ensaio, Figurino e impressão, então pôr no portal é escopo a mais — e é mostrar a lista a
quem não usa o ERP.

**Recomendado:** Opção A — entregar a D10 como está: o coordenador continua com a folha
impressa, que ele assina. Se a conferência pelo celular fizer falta, ela já cabe no checklist do
coordenador (item 4b) sem nada a mais aqui: dois afazeres na lista padrão ("conferir os
acessórios na retirada" e "na devolução"). A opção B é um acréscimo pequeno (a lista numa tela
que já existe), mas amarra esta entrega à do checklist — sobe junto ou depois dela.

| Opção | Descrição |
|---|---|
| A | Não. Só o ERP e a folha impressa. |
| B | Só o coordenador do evento vê a lista, no portal, no topo da tela "ficha de figurino" do evento. Só lê. |
| C | Todo o elenco escalado vê a lista nessa mesma tela. Só lê. |
| D | O coordenador vê a lista e marca no portal, item por item, o que retirou e o que devolveu (no lugar das colunas R e D do papel). É outra entrega, bem maior: cada item passa a ter as suas marcas. |

**Resposta do dono:** _(em branco)_

### Q5 — O Figurino é avisado no sino quando a ficha de acessórios é escrita ou muda?

**Por que importa:** o último ensaio acontece, na mediana, 3 dias antes do show e o Figurino
separa na véspera (seção 3.4); uma mudança de última hora, depois da impressão, só chega ao
papel se alguém avisar. Hoje o Figurino não recebe nenhum aviso no sino, de nenhum tipo.

**Recomendado:** Opção B — avisa só quando importa. Aviso a cada salvamento vira ruído; nenhum
aviso deixa a mudança de véspera depender do WhatsApp.

| Opção | Descrição |
|---|---|
| A | Não avisa. O Figurino vê a ficha ao abrir o evento e ao imprimir. |
| B | Avisa só na reta final: quando a ficha é salva com o show a 2 dias ou menos (e, se a Q2 for B ou D, também quando ela muda depois de marcada como separada). No máximo um aviso por evento por dia, para todos os usuários de Figurino. |
| C | Avisa toda vez que a ficha é salva, em qualquer data. |

**Resposta do dono:** _(em branco)_

### Q6 — Em quais eventos existe a ficha de acessórios: só nos shows, ou em qualquer evento (R&I, Corporativo, Visita Mágica, EducaManto)?

**Por que importa:** a D10 fala em "ficha de acessórios do show", e só o show tem ensaio — os 20
shows futuros têm ensaio agendado, os outros 76 eventos futuros não têm nenhum (seção 3.4); a
resposta decide se o painel "Acessórios" aparece nesses outros 76 e se dá para escrever a ficha
de um R&I ou de um corporativo que leve objeto de cena. _(Costura de 13/10, sexta rodada.)_ No
item 2b você decidiu que **todo** evento EducaManto nasce pedindo ensaio, como o show, e que um
ensaio pode servir a dois eventos (2b-Q7): com a A, o musical EducaManto entra — **cada dia** dele
—, e a pessoa de Ensaio escreve a ficha do musical também; com a B, ele já estava dentro.

**Recomendado:** Opção B — custa o mesmo e não impede a ficha num evento sem ensaio (R&I ou
corporativo com objeto de cena). Fora dos shows o painel vazio é uma linha discreta, sem aviso e
sem cobrança (a Q3 vale só para show). _(Sexta rodada: saiu "não fica dependendo do que for
decidido sobre o ensaio do musical EducaManto" — a 2b-Q7 foi respondida, e o musical pede ensaio
nas duas opções.)_

| Opção | Descrição |
|---|---|
| A | Só nos shows — os eventos que pedem ensaio (hoje, os do tipo SHOW; ~~o musical EducaManto entra se passar a pedir ensaio~~ _sexta rodada: e, depois do item 2b, todo dia do musical EducaManto, que passa a pedir ensaio — 2b-Q7_). Nos outros o painel não aparece e a ficha não pode ser escrita. |
| B | Em todo evento, menos no próprio ensaio. O aviso de ficha faltando (Q3) continua só nos shows. |

**Resposta do dono:** _(em branco)_

### Q7 — Além da pessoa de Ensaio, o Casting também pode escrever e corrigir a ficha de acessórios?

**Por que importa:** a D10 nomeia só a pessoa de Ensaio; no sistema, tudo o que é de ensaio
(agendar ensaio, anexar material de ensaio) é feito hoje pelo mesmo grupo — Ensaio, Casting e
Superadmin. São 2 pessoas de Ensaio e 2 de Casting: a resposta decide quem cobre quando o Ensaio
não está, e quem mais pode mexer na lista que o Figurino vai separar.

**Recomendado:** Opção B — é o grupo que já cuida dos ensaios, e não cria uma regra diferente só
para a ficha. O Figurino continua só lendo, como na D10.

| Opção | Descrição |
|---|---|
| A | Só a pessoa de Ensaio (e o Superadmin). |
| B | Ensaio, Casting e Superadmin — o mesmo grupo que hoje agenda ensaio e anexa material de ensaio. |

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho; o dono só precisa dizer se discorda.

1. **Há migration.** O PLANO dizia "provável não, se couber numa Observação rotulada". Não cabe
   (4.1): a observação não tem gate de papel, edição, autor nem data, e o "padrão do
   aniversariante" tem zero linhas no espelho. São três colunas anuláveis em `calendar_events`,
   sem backfill — o menor formato que cumpre "a pessoa de Ensaio escreve" no servidor.
2. **Quem escreve — virou a Q7.** A D10 nomeia só a pessoa de Ensaio; incluir o Casting é regra
   de negócio, não premissa. O desenho segue o recomendado: o trio dos ensaios — ENSAIO, CASTING
   e SUPERADMIN (`_CAN_ENSAIO`), o mesmo de agendar ensaio e de anexar material. Se a resposta
   for A, o endpoint ganha um gate próprio (ENSAIO e SUPERADMIN) e a tela uma flag própria, no
   lugar de `show_ensaio`; o contrato não muda. **O Figurino só lê** (D10).
3. **Quem lê é todo papel interno que abre o evento**, sem flag nova — como elenco, materiais e
   observações. Inclui Comercial, Artista 3D e o Revendedor EducaManto (que já lê o evento; a
   **impressão** ele não abre — o guard dele não libera `/figurinos/`, seção 2 —, e fica assim).
4. **Em quais eventos a ficha existe — virou a Q6.** A D10 diz "do show"; abrir a ficha em R&I e
   corporativo é escopo, e a frase que estava aqui ("R&I e corporativo também levam objeto de
   cena") era palpite, sem base no código nem no espelho. O desenho segue o recomendado: o
   painel existe em todo evento que não é ensaio, na aba Produção, acima do Figurino, e a regra
   "pede ensaio" (`needs_rehearsal` ou tipo `SHOW`, a mesma do painel de Ensaios e da Home do
   Ensaio) só é usada para o aviso da Q3. Se a resposta for A, a mesma regra passa a decidir
   também o painel e o `PUT` (400 em evento que não pede ensaio — a regra fica no servidor,
   Princípio XIII); ficha que já exista continua sendo lida e impressa. Nos dois casos, na tela
   do ensaio fica só um link para a ficha do show.
5. **A folha entra na impressão que já existe** (`/figurinos/print-event/<id>`), como primeira
   página do mesmo documento. Sem rota nova, sem template novo, sem tela de impressão em React, e
   portanto **sem tocar no `frontend/server.js`**. Não haverá botão "imprimir só os acessórios":
   a janela de impressão do navegador já deixa escolher a página 1. O custo: é a primeira edição
   de um template Jinja desde a pausa da remoção (20/08) — um bloco novo em
   `figurino_print.html` e uma variável a mais na rota. Entendo que isso é manter o que está
   vivo, não "Jinja novo" (constituição `:259-261`); a alternativa que cumpre a letra é reescrever
   a impressão inteira em React, que é outro tamanho de entrega.
6. **Item = `{"name", "qty"}`**, a mesma forma das peças da ficha de figurino; limites de 60
   itens, 120 caracteres por nome e quantidade de 1 a 99. (Vale para a opção A da Q1.)
7. **`NULL` e `[]` são coisas diferentes**: nunca escrita × "este show não leva acessórios". É o
   que permite o aviso da Q3 sem coluna a mais.
8. **Salvar substitui a lista inteira; o último a salvar vence.** São 2 pessoas de Ensaio e de 2
   a 4 shows por semana — não justifica trava de edição simultânea.
9. **Cada evento tem a sua ficha.** Satélite de grupo comercial e (quando a 3b existir) dia
   adicional não herdam a ficha do principal. Não há "copiar de outro show", sugestão automática
   nem cadastro de acessórios: o volume é pequeno e quase não há de onde copiar uma ficha
   inteira — os 76 shows de maio em diante têm 74 conjuntos de personagens diferentes (só 2
   elencos idênticos se repetem, uma vez cada), e nenhum show está em grupo comercial (seção
   3.4). (Como nasce a ficha manual de hoje, em branco ou copiada, o sistema não mostra; a foto
   pedida na Q1 responde.) Se o uso pedir, "copiar a ficha de outro evento" é um acréscimo
   pequeno, depois.
10. **A ficha não prende evento ao sistema** (303): não entra em `PresoAoEvento`. Evento sem
    venda nem elenco que some do Google continua sendo apagado, e a ficha vai junto com a linha.
    Evento ~~cancelado ou~~ marcado "sumiu do Google" continua aceitando edição da ficha
    _(conferência de 13/10: o cancelado não — fim desta premissa)_ — nenhuma
    escrita do detalhe do evento confere `cancelled_at` hoje, e não é esta entrega que começa.
    _(Segunda rodada de 06/10.)_ Depois das respostas à 1c, isso continua premissa e não regra:
    a 1c-Q5 recusou no cancelado três ações (escalar ou convidar, link de avaliação, pedido de
    produção de figurino), e escrever ou imprimir a ficha não é nenhuma delas; o cancelado já não
    aparece em lista nenhuma (1c-Q2, 1c-Q4), então a ficha dele não chega a ninguém sem que alguém
    abra a tela pela parte do sistema que mostra cancelados (a página de Cancelamentos, o card do
    período) ou por link direto. O resto da tela do cancelado é a **1c-Q7**, ~~aberta (recomendada
    lá: A, só consulta): com A ou C,~~ _(13/10)_ respondida **A, com os dados de venda
    editáveis**: o `PUT`, o `DELETE` e o "Imprimir fichas" entram na trava
    única da 1c, como as outras escritas da tela — o 4b já congela a lista do coordenador assim —,
    e ~~esta premissa cai; com B, ela fica como está~~ a metade "cancelado" desta premissa cai (a
    ficha não é dado de venda); fica a do "sumiu do Google", que continua aceitando edição.
11. **Todo salvamento grava uma linha no histórico do evento** (`EventLog`), que só o Superadmin
    lê. `acessorios_updated_at` usa `now_sp()` (`app/constants.py:291`), horário de parede de São
    Paulo, como a 303.
12. **Nenhum e-mail**, em hipótese nenhuma. Aviso, se houver, é só o sino (Q5).
13. **Se a Q2 for B ou D**, o endpoint da caixa exige FIGURINO ou SUPERADMIN — o que a tela
    mostra, e o que a opção diz ao dono —, mais apertado que o "Separado" do figurino, que
    aceita qualquer um de `_CAN_EDIT_EVENT`. Essa folga antiga, e a docstring que afirma o
    contrário (`casting_ops.py:599`), vão como dívida no `docs/05`; não se conserta de passagem.
14. **A Home não muda** (a não ser com Q2 = D ou Q3 = C).
15. **Os textos que mentem achados na seção 2** (`docs/01:1456-1458` e `:1920`, `docs/00:103`)
    são corrigidos nos docs desta entrega, porque descrevem a rota que ela altera.
16. **Aviso e cobrança de ficha faltando valem só para show que ainda não aconteceu.** Show
    passado sem ficha mostra o painel vazio, sem aviso. Com a Q3 = C, a lista "Shows sem ficha"
    entra na Home do Ensaio, que já só lista show futuro (`dashboard_service.py:149-162`) — e
    não na regra da lista de figurino, que conta desde o corte de 01/06 e mantém o evento
    passado na fila (seção 2). No dia do deploy, os shows futuros (20 no espelho) passam a
    mostrar o aviso de uma vez: é o esperado, e não há ficha antiga a carregar.
17. **Quem lê continua sendo premissa (a 3), não pergunta**: a lista não tem dado pessoal nem
    dinheiro, e quem abre o evento já vê elenco, materiais e observações. O que sai do ERP — o
    portal — é a Q4.
18. **Corrida do "separado" (só se a Q2 for B ou D).** O `POST …/acessorios/separado` leva o
    `updated_at` que a tela mostrava; se a ficha mudou depois, **409** ("A ficha mudou — confira
    de novo") e a tela recarrega. Sem isso o Figurino marca como separada uma lista que não viu.
    A marca só cai quando a lista **normalizada** muda de fato (salvar a mesma lista não
    desmarca); "Apagar ficha" também a zera. _(Acréscimo da crítica de completude.)_
    _(Retomada da crítica:)_ a comparação só funciona com duas regras escritas. (a) A coluna é
    gravada **sem microssegundos** — `now_sp()` os mantém (`app/constants.py:302`) e o
    `isoformat()` os imprime; se o serializador cortar em segundos e o servidor comparar com o
    valor do banco, todo `POST` dá 409. (b) A tela devolve a string `updated_at` **exatamente
    como recebeu**, nunca passada por `new Date(...).toISOString()`, que acrescenta `Z` e desloca
    3 h (o horário de parede da agenda).
19. **O sino tem piso e não fala de evento cancelado (só se a Q5 não for A).** "A 2 dias ou
    menos" quer dizer show que **ainda não começou** e não está cancelado — sem o piso, corrigir
    a ficha de um show de agosto avisaria o Figurino. A decisão mora numa função pura,
    `deve_avisar_figurino(event, *, agora)`, com o relógio injetado: o verify a exercita sem
    mexer na data de evento real. Chave do aviso: `<kind>:<event_id>:<AAAAMMDD>` (é o "um por
    evento por dia"); `link_path` `/events/<id>?aba=producao`; emitido na mesma transação do
    salvamento, sem commit próprio (como a 303). Se a Q2 for B ou D, marcar "separado" dá os
    avisos do evento por lidos (`marcar_lidas_por_entidade`, como `sumico_ops.py:285`).
    _(Acréscimo da crítica de completude.)_
20. **Quem recebe o sino é só o papel FIGURINO** — a letra da Q5. Seria o primeiro tipo de aviso
    sem o Superadmin entre os destinatários (os cinco de hoje o incluem,
    `notificacoes_ops.py:62-70`): o aviso é de trabalho de bancada, e o Superadmin já vê a ficha
    ao abrir o evento. Se o dono quiser receber também, é uma palavra no catálogo — basta dizer.
    Quem salvou não recebe o próprio aviso. _(Acréscimo da crítica de completude.)_
21. **Lista só de linhas em branco não vira "não leva acessórios".** Como `normalizar_itens`
    descarta a linha de nome vazio (4.2), um "Salvar" com uma linha em branco esquecida
    viraria `[]` — e `[]` é a resposta "este show não leva acessórios" (premissa 7), que cala o
    aviso da Q3. Por isso: lista **enviada** com linhas, todas em branco → **400** ("Escreva ao
    menos um item, ou marque que o show não leva acessórios"); `{"itens": []}` explícito é o
    único caminho para o "não leva", e a tela só o manda pelo atalho dela. _(Acréscimo da
    crítica de completude.)_

## 9. Dependências e encavalamento

- **Não depende de nenhum outro item** para subir. Nenhum item depende dele. _(Segunda rodada de
  06/10.)_ Com a 1c-Q7 = A ~~ou C~~ _(respondida em 13/10)_, quem subir por último entre a 1c e este item liga o `PUT`, o
  `DELETE` e a impressão à trava única do cancelado (item 1c, abaixo).
- **4a (aniversariantes)** — os dois acrescentam colunas anuláveis em `calendar_events` e uma
  chave no `serialize_event_detail` (`app/api/agenda_read.py`), em blocos diferentes; conflito de
  merge trivial em `app/models.py` e em `EventDetailPage.tsx` (o 4a mexe na aba Resumo, este na
  aba Produção). **Migration**: quem entrar por último re-aponta o `down_revision`. O 4a concluiu
  o mesmo sobre o "padrão do aniversariante" (zero linhas, sem autor, sem edição) e também trocou
  a observação por colunas — os dois planos são coerentes entre si.
- **4b (checklist do coordenador)** — tem migration (2 tabelas; mesma fila do `down_revision`) e
  mexe no portal. No ERP os dois montam painel na **mesma aba Produção** (`EventDetailPage.tsx`;
  o 4b ao lado da Logística, este acima do Figurino) e acrescentam bloco em
  `serialize_event_detail`, tipo em `lib/agenda.ts` e classes em `app/models.py` — trechos
  diferentes, conflito só de merge (o plano do 4b, seção 9, diz o mesmo). No portal só se
  encontram se a Q4 for B: a lista de acessórios para o coordenador ficaria na mesma área em que
  ele marca o checklist. Regra de "quem é coordenador": `is_event_coordinator`
  (`portal_ops.py:484`), que o 4b mantém como fonte única **mas ajusta em dois casos** (premissa
  3 de lá: convite recusado deixa de contar, "Coordenadora" passa a contar) — com a Q4 = B (ou
  D) este item herda os dois ajustes e sobe junto ou depois do 4b. Com a Q4 = A, a conferência
  pelo celular pode ser feita no próprio 4b, sem código aqui: dois afazeres na lista padrão que
  o dono escreve (D13).
- **1d (298b)** — o plano do 1d (hoje em `:616-618`; o arquivo cresceu nesta rodada) registra que
  o 4c "usa o padrão de observação rotulada no mesmo `ObservacoesBlock`". **Deixa de valer**: este plano não toca em observação,
  em `ObservacoesBlock`, em `EventCreatePage` nem em `pre_evento_ops`. Sem arquivo em comum.
- **2b (EducaManto: tipo + equipe do musical)** — as vagas do musical aparecem no painel de
  Figurino e na impressão; a ficha de acessórios vale para o evento EDUCAMANTO como para
  qualquer outro (Q6 = B, o recomendado). Se o 2b fizer o evento do musical "pedir ensaio"
  (`needs_rehearsal`), o aviso da Q3 passa a valer para ele sem código novo — ~~mas a 2b-Q7
  recomenda ligar o "precisa ensaio" só no **primeiro** dia do musical: com a Q6 = A, os outros
  dias ficariam sem ficha, e é um dos motivos de a recomendação da Q6 ser B~~ _(costura de 13/10,
  sexta rodada: a **2b-Q7 = B** — todo evento EducaManto, cada dia, nasce pedindo ensaio; com a
  Q6 = A ou B, todo dia do musical tem ficha; e, se o aviso da Q3 = B valer para o musical, cada
  dia mostra o aviso, como o dia adicional de SHOW da 3b. A 2b-Q7 também abriu o ensaio que serve
  a dois eventos — o link da tela do ensaio vira um por evento servido, 4.5)_. Os números da seção
  3.4 ("nenhum evento de outro tipo tem `needs_rehearsal`") mudam depois do 2b. O 2b também tem
  migration (~~três colunas, duas
  delas em `calendar_events`~~ _sexta rodada: cinco colunas — três em `calendar_events` — e a
  tabela `ensaio_eventos`_): mesma fila do `down_revision` e conflito trivial em
  `app/models.py`, além de `agenda_read.py`.
- **3b (desconto e dias adicionais)** — cada dia adicional é um evento próprio, com ficha
  própria (premissa 9); na criação ainda não há ficha a copiar. Sem arquivo em comum.
  _(Acréscimo da crítica de completude:)_ efeito a saber — o dia adicional de um SHOW é SHOW e
  "pede ensaio" (premissa 24 do plano 3b), então com a Q3 = B **cada dia** mostra o aviso de
  ficha faltando e o Ensaio escreve a mesma lista uma vez por dia. É o mesmo efeito que a 3b já
  aceitou para a pendência de ensaio, pelo mesmo motivo: nenhum SHOW de vários dias no espelho
  (os 4 grupos de vários dias são 3 R&I e 1 EducaManto). Se acontecer e incomodar, "copiar a
  ficha do dia principal" é o acréscimo pequeno da premissa 9.
- **3a (BV chega ao evento)**, **5a (luminária)**, **6a** e **6b (marketing)** — nada em comum.
  6a e 6b têm migration (os planos deles dizem **sim**: 4 colunas no 6a, uma coluna em
  `special_expenses` no 6b): mesma fila do `down_revision`.
- **1b (dinheiro do cancelamento)** — só a corrente do Alembic (2 tabelas, sobe antes). Evento
  cancelado mantém a ficha (são colunas da própria linha); ~~se ela ainda se edita e se imprime é
  a 1c-Q7, aberta~~ _(13/10)_ ela só se lê — não se edita nem se imprime, pela 1c-Q7 = A (item 1c, abaixo). _(Segunda rodada de 06/10.)_ O e-mail que a 1b manda aos
  escalados em todo cancelamento (1b-Q11 = B) não fala de figurino nem de acessórios; a equipe de
  Ensaio, que é quem escreve a ficha, recebe o sino do cancelamento quando havia ensaio marcado.
  Cancelar só o 1º dia de um grupo (1b-Q5 = B): cada dia tem a sua ficha (premissa 9) — a do
  antigo 1º dia fica com ele, cancelada, e não passa ao novo 1º dia (o que passa é a venda:
  valor, vendedor, comprovantes, comissão, BV, parcelas, nota e contrato); nenhum SHOW do
  espelho está em grupo.
- **1c (sinalizar cancelados)** e **2a (solicitar cancelamento)** — mexem no cabeçalho e na
  faixa do evento; só há encontro se a Q3 for C (chip novo em `calcularPendencias`,
  `ResumoSection.tsx:307`), em trecho diferente. _(Segunda rodada de 06/10.)_ A regra geral das
  respostas à 1c — o cancelado não aparece em lista nenhuma nem nas telas (1c-Q2, 1c-Q4) — já é
  a deste item para listas, avisos e sino (4.9). O que fica com a 1c, para todo cancelado e não
  só para a ficha, é a **1c-Q7**, ~~aberta~~: se a tela do evento cancelado, que só se abre pela
  parte que mostra cancelados ou por link direto, ainda escreve e imprime — _(13/10)_ respondida
  **A, com os dados de venda editáveis**: não escreve nem imprime, salvo valores e pagamentos da
  venda. A 1c-Q5 recusou três
  ações (escalar ou convidar, avaliação, pedido de produção de figurino) e a 1c-Q2 outras três
  (agendar ensaio, vincular presente 3D, ligar formulário); a ficha e o "Imprimir fichas" não
  estão entre elas (premissa 10). A 1c já registrou o pedido dos quatro planos (o 4b congela a
  lista do coordenador no cancelado; o 4a, o 4c e o 2b aceitavam escrever) e, com a Q7 = A
  ~~(recomendada lá) ou C~~ _(a resposta de 13/10)_, põe o `PUT` e o `DELETE` da ficha e o "Imprimir fichas" na trava única
  dela (Backend, item 10, da 1c)~~; com B, ficam como estão aqui~~. Uma regra só da 1c acerta os
  quatro.
- **303 (em produção)** — reaproveita a convenção de horário (`now_sp()`), o cuidado de declarar
  no modelo o que a migration cria, e o sino. **Não altera** `sumico_ops`, `PresoAoEvento`, a
  faixa nem o portal. Coluna em `calendar_events` não exige nada em
  `_clear_event_side_tables`; se a Q2 for C (tabela), ela sai por cascade do ORM e precisa de um
  cenário de exclusão no verify.
- **Remoção do Jinja (pausada)** — a entrega acrescenta um bloco ao último template Jinja que o
  React abre de propósito. Quando a impressão for reescrita, a folha de acessórios vai junto; até
  lá, é mais um motivo para `figurino_bp` continuar registrado.

## 10. Esteira e tamanho

**Nível 1** (constituição VI): tem migration, endpoint novo e painel novo, e cruza dois domínios
(agenda e figurino).

**Tamanho M, na ponta pequena.** Com as respostas recomendadas (Q1 = A, Q2 = B, Q3 = B, Q4 = A,
Q5 = B, Q6 = B, Q7 = B): 1 migration de 4 colunas, 1 módulo `*_ops` novo, 4 endpoints (salvar,
apagar, marcar e desmarcar separado), 1 chave no detalhe do evento, 1 painel React novo e 3
arquivos React alterados, 1 bloco no template de impressão, 1 tipo de aviso no sino. Cerca de 12
arquivos de código. O que faz crescer: Q1 = B (item ligado a personagem: muda o dado, a tela e
a folha), Q2 = C (tabela e uma caixa por item) ou D (lista nova na Home do Figurino), Q3 = C
(Home do Ensaio e faixa de pendências), Q4 = B ou C (portal) — e a Q4 = D, que é outra entrega.
Q6 = A e Q7 = A não mudam o tamanho: trocam uma condição e um gate. A 1c-Q7 = A ~~ou C (aberta,
de outro plano)~~ _(respondida em 13/10)_ também não: a trava do cancelado é da 1c; aqui são as chamadas a ela, o painel
sem edição e sem "Imprimir fichas" no cancelado, e o cenário 26 invertido.

**Esteira**: `/speckit-specify` → `/speckit-clarify` (as sete respostas da seção 7 já entram na
spec; deve sobrar pouco) → `/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify
antes do núcleo) → `/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões →
docs → merge quando o dono pedir.

**Tarefas, por fase** (estimativa com as respostas recomendadas — cerca de 28):

| Fase | Tarefas |
|---|---|
| Preparação: recontar 3.2 e 3.4 em produção; foto da ficha manual (Q1) | 2 |
| Verify primeiro (`verify_NNN.py` com os cenários da seção 6, falhando) | 4 |
| Migration + modelo + `acessorios_ops.py` | 5 |
| Endpoints + leitura no detalhe | 4 |
| Impressão (rota + template) | 3 |
| Sino (Q5 = B) | 2 |
| Frontend: tipo, hooks, painel, botão de imprimir, link na tela do ensaio | 5 |
| Portões (typecheck, ruff, tela aberta em desktop e celular, impressão em A4) e docs | 3 |

**Migration**: uma, escrita à mão (`flask db migrate` é proibido), só colunas anuláveis; não é
destrutiva, não pede ensaio em banco descartável além do `upgrade`/`downgrade` no `manto_local`.
Entra na fila do `down_revision` com 1b, 2b, 4a, 4b, 6a e 6b (e 2a, se a Q2 de lá for B ou C;
e 5a, se a Q5 de lá for B).

**Scripts no Shell do Render**: nenhum. Não há dado antigo a carregar.

**O que é do dono, sem código**: responder as sete dúvidas; mandar uma foto de uma ficha manual
recente; avisar as duas pessoas de Ensaio e o Figurino no dia em que subir (a folha de
acessórios passa a sair sozinha na frente das fichas — a ficha manual deixa de ser necessária
quando a do sistema estiver escrita).

**Deploy**: junto da onda 4 (4a e 4b), à noite, num push só. Não mexe no `startCommand` nem no
`frontend/server.js`. Backend e frontend sobem separados no Render: a chave `acessorios` é
opcional no TypeScript, então a ordem em que os dois ficam prontos não importa. Depois do
deploy: abrir um show, salvar uma ficha de teste como Ensaio, abrir "Imprimir fichas" e conferir
a primeira folha — e apagar a ficha de teste com "Apagar ficha".

_(Acréscimo da crítica de completude.)_ A ficha de teste em produção deixa rastro e pode avisar
gente: grava duas linhas no histórico de um show **real** ("Ficha de acessórios: …" e "…
apagada", que `EventLog` não desfaz) e, com a Q5 = B, um show a 2 dias ou menos manda o sino a
todos os usuários de Figurino. Por isso a conferência pós-deploy é **só de leitura**: o
`GET /api/events/<show>` traz `acessorios` com `preenchida: false`, e a `print-event` de um show
sem ficha sai com o mesmo número de folhas de antes. A primeira escrita é a do Ensaio, de
verdade, num show que precisa da ficha — combinado com o dono no aviso do dia do deploy. Se o
dono quiser a escrita de teste assim mesmo, num show a mais de 2 dias, avisando o Figurino.

**Recontagem das tarefas** _(crítica de completude)_: a tabela acima soma 28, mas não conta o
que o próprio desenho pede — a caixa "separado" com a corrida de 409 na tela (Q2 = B), o ícone do
sino no front e o "marcar lidas" (Q5 = B), os nove usuários da matriz e os cenários 24 a 32 no
verify, e os cinco pontos do `docs/01` mais as referências vencidas (4.7). Recontado com as
mesmas respostas: verify 5, migration + modelo + núcleo 5, endpoints + leitura 5, impressão 3,
sino 3, frontend 7, portões 3, docs 3, preparação 2 — **cerca de 36**. Continua M (dois domínios,
uma migration aditiva); o que muda é não planejar a esteira para 28.

## 11. Conferência

### Conferência de código — 02/10/2026

_Refutador de código, contra a `main` em `f6ad283` e o espelho `manto_local`. Feito em duas
passadas (a primeira foi cortada pelo limite de uso); concluído em 02/10 — o fecho está no fim
do bloco._

**Conferido e de pé (seções 1 e 2)** — cada `arquivo:linha` foi aberto nesta base:

- Seção 1: as quatro citações do PLANO são literais. As linhas (`:92`, `:120-122`, `:143`, `:152`)
  são as do arquivo **em disco**, que está modificado e não commitado; no `HEAD` (`f6ad283`) as
  mesmas frases estão três linhas acima (`:89`, `:117-119`, `:140`, `:149`).
- "Acessório" só aparece em `termsContent.ts:59` e `nfc_write.py:269` (varredura em `app/`,
  `frontend/apps`, `frontend/packages`, `migrations`, `scripts`).
- Papel e gates: `constants.py:511`, `:534-540`, `:291`; `calendar/routes.py:63`, `:65`, `:4072`;
  `agenda_write.py:106-109`, `:232-250` (gate em `:243`), `:403-464`, `:467-480`, `:1789-1793`,
  `:1855-1872`, `:1907-1945`, `:1949-1966`, `:1971-1975` e as cinco chamadas do gate (`:1997`,
  `:2028`, `:2061`, `:2083`, `:2113`); `event_ops.py:78-81`; `agenda_read.py:160-166`, `:171`,
  `:182`, `:186-192`, `:782-785`, `:867`, `:908-919`; `docs/00:103` (cita `:3627`).
- Tela: `EventDetailPage.tsx:99`, `:106-116`, `:119`, `:231-237`; `LogisticaSection.tsx:203-335`,
  `:385`; `EnsaioSection.tsx:184`, `:324-429`, `:325`, `:337-340`; `FigurinoSection.tsx:107`,
  `:148`, `:157`, `:158-171`; `FigurinoListPage.tsx:134`; `ObservacoesSection.tsx:42-52`,
  `:123-129`, `:131-137`; `lib/eventDetail.ts:50-56`; `lib/agenda.ts:302`;
  `ResumoSection.tsx:307`; `NotificacaoItem.tsx:12`; a aba na URL é mesmo `?aba=producao`.
- Impressão: `figurino/routes.py:1-17`, `:27-33`, `:36-114`, `:64`, `:66-111`;
  `figurino_print.html:254-266`, `:260-262`, `:270`, `:276`, `:277`, `:294-337`, `:340-352`,
  `:355-361`, `:367-409`, `:397-406`, `:412-419`; `notes` não aparece no template;
  `frontend/server.js:298-302`; `vite.config.ts:48` e `:54`; `docs/01:1456-1458` e `:1920`;
  `docs/02:151`; constituição `:62` e `:259-261`; `specs/183…/research.md:62-77`.
- "Separado": `models.py:587`; `casting_ops.py:142-144`, `:596-609`, `:599`;
  `dashboard_service.py:96-121`, `:430`, `:450-458`.
- Observação e o resto: `models.py:316`, `:479`, `:492-513`, `:803-816`, `:837-854`;
  `observation_ops.py:19-65`, `:68-84`; `pre_evento_ops.py:282-299`; `portal_figurino.py:31-67`
  e `:48-67`; `portal_ops.py:484-491`, `:505`, `:539-542`; `portal_auth.py:93`;
  `sumico_ops.py:78-104`, `:175-204`; `calendar/routes.py:263-306`, `:312-314`; a migration
  `a7c3e91f4d28` é a única cabeça (`:23-24`); `notificacoes_ops.py:54-58`, `:62`, `:92-108`,
  `:111-195`; `app/__init__.py:55` (o guard do Revendedor deixa passar `/api/events`);
  `api_utils.py:55` (401); nenhuma escrita em `agenda_write.py` lê `cancelled_at`.

**(retomado em 02/10)** — o revisor anterior foi cortado depois da lista acima. O que segue é o
resto: as referências das seções 2 e 4–9 que a lista não cobre, os números da seção 3 e o que
faltava citar. Gravado por partes.

**Conferido e de pé (o que a lista acima não cobria)**

- Referências de código abertas agora: `event_ops.py:1372-1388` (`clear_figurino_done`),
  `:1625-1661`, `:1721-1730`; `calendar/routes.py:620-630`, `:1560`, `:1583`, `:353`;
  `dashboard_service.py:19-23`, `:33`; `agenda_read.py:98-103`, `:217-220`, `:729`, `:772-778`
  (o histórico só vai para o Superadmin real); `models.py:278`, `:287`, `:298`, `:304`,
  `:357-358`; `user_ops.py:417-443`, `:437`; `app/api/__init__.py:15`;
  `sumico_ops.preso_ao_evento` e `PresoAoEvento.vazio` existem (`:175`, `:96`); os cinco tipos do
  sino e os destinatários (`notificacoes_ops.py:54-70`: Comercial, Casting, Artista 3D e
  Superadmin — nenhum Figurino); constituição XIII (`:212`) e VI (`:112`).
- A regra "pede ensaio" da Home do Ensaio é mesmo `needs_rehearsal OR event_type == "SHOW"`
  (`dashboard_service.py:149-162`), e o painel só vai para ENSAIO ou Superadmin (`:462`).
- Git: `5795e01` (17/08) tocou só `app/figurino/routes.py` no backend; o template não muda desde
  `1ea9697` (04/08); `5ab99db` (19/08) é o último commit em `app/templates/` e em
  `app/figurino/routes.py`; `a6a7bca` é de 20/08. Nenhum commit em `app/templates/` depois.
- Chaves estrangeiras no espelho (`pg_constraint`): as quatro FKs de `calendar_events` para
  `users` são `NO ACTION` e `delete_user` não solta nenhuma das três de autoria — a frase de 4.1
  sobre "estoura chave estrangeira" vale (e já vale hoje para quem confirmou ou cancelou evento).
- Seção 3, tudo rodado de novo pelo atalho de leitura e reproduzido: 3.1 inteira (papéis, 961 /
  702 / 468+155 = 623 / 1 linha "Ensaio" de 19/06, 5 ações de gasto, 14-12-6-11 ensaios); a
  tabela de 3.2 (soma 1.391 / 651) e os bullets (208/137/72/21; 33 de 36; 692 em 66 dias; 101 em
  06/07; 82 de junho marcadas em julho; médias e "depois" por mês; a simulação de −3 h dá 0,5 dia
  e 38 / 44; corte `2026-06-01`; sessão do espelho em `America/Sao_Paulo`); 3.3 inteira (47 em
  35; 7 rótulos; 26/21/0; 0 "acessório"/"aniversariante"; 1 material; 634 / 630 / 6,9 / 21 /
  4.329; 1 `notes`; 19 em 18); 3.4 inteira (57/20/9/5/4/1 = 96; 20 com ensaio; `needs_rehearsal`
  só em SHOW; 13-9-9-15-10; 4,3 e 13; 5,6 e 14; 43 / 31 / 3,3 / 1; 2 satélites).
- Nenhum endpoint de ensaio ou de material (`agenda_write.py:1907-2113`) nem os núcleos
  (`event_ops.py:1422-1720`) gravam `EventLog` ou `audit()`.
- Seções 4–10: `portalFigurino.ts` e `PortalFigurinoPage.tsx` existem; `useEventMutation`
  (`lib/eventDetail.ts:14`); `ObservacoesBlock` só em `EventCreatePage` e `EventEditPage`; a
  migration da 303 é um `add_column` só; `figurino_bp` segue registrado (`app/__init__.py:834`);
  o template não usa `|safe`; `app/templates/` sem commit desde 19/08. Planos vizinhos abertos
  para as frases da seção 9: 4a (3 colunas), 4b (2 tabelas), 2b (3 colunas, 2 em
  `calendar_events`), 1b (2 tabelas), 2a (coluna só com Q2 = B/C), 1d (`:616-618`, texto
  literal), 1c/3a/3b sem migration.

**Refutado e corrigido no lugar**

1. Seção 3.2 (e o resumo do topo, a seção 2 e o "por que importa" da Q1) chamavam de "1.391
   escalações de personagem" o que são **vagas** (`EventRole` não-`extra`): só 675 têm talento;
   das 331 futuras, 63. A tabela ganhou a coluna "Com talento" e um bullet. O 100% de junho a
   agosto fica de pé (437 das 438 têm talento).
2. Seção 3.1: "a única operação que grava 'Ensaio' é `link_ensaio_to_show`" → há um segundo
   gravador, o gêmeo Jinja `link_ensaio_parent` (`calendar/routes.py:2692-2718`). Mesma operação,
   dois lugares.
3. Seção 2: a impressão "sem gate de papel" e o botão "visível a qualquer papel" → vale para a
   rota, mas o `_revendedor_guard` (`app/__init__.py:741-759`) redireciona para `/agenda` quem é
   só Revendedor EducaManto. Premissa 3 ajustada (ele lê o painel, não abre a impressão).
4. Seção 9, 4b: "com a Q4 = A, nenhum arquivo em comum" → os dois montam painel na mesma aba
   Produção e mexem em `serialize_event_detail`, `lib/agenda.ts` e `app/models.py`; e o 4b não
   só "manda usar" `is_event_coordinator`, ele a ajusta em dois casos (premissa 3 de lá).
5. Seção 9: 6a e 6b com migration "provável sim" → os planos deles dizem **sim** (4 colunas; uma
   coluna em `special_expenses`).
6. Seção 4.1: "`now_sp()`, como `cancelled_at`" → só `google_missing_since` chama `now_sp()`
   (`sumico_ops.py:222`); `cancelled_at` usa a expressão equivalente (`cancel_ops.py:294`).
7. Seção 10: a fila do `down_revision` não citava o 5a (entra se a Q5 de lá for B).

As correções da primeira passada (antes do corte) foram feitas no corpo e não ficaram listadas
aqui; o que o texto mostra delas é o bloco de SQL "acrescentadas na conferência de 02/10" em 3.2
e os números de corte da Home que dependem dele.

**Faltava e foi acrescentado**

- Seção 5 ("Não se toca"): o gêmeo Jinja da tela do evento (`event_detail.html`, com o seu
  "Imprimir fichas" em `:959`), que não ganha painel mas imprime a mesma folha.
- Seção 6, cenário 23: `scripts/db/verify_207_pacote_melhorias.py:141-143` conta `sheet-page` na
  `print-event` — único verify que abre a rota; segue verde, e por quê.
- Seção 4.2: o `EventLog` da ficha nasce sem `created_at` (default UTC que `_serialize_logs`
  converte); `now_sp()` só na coluna.
- Seção 5: Q1 = D também toca `dashboard_service.py` e a Home — a lista de hoje é por vaga
  (`serialize_task_ref`), a de acessórios seria por evento.
- Seção 3.2: quem marca "Separado", por papel (665 Figurino, 27 Superadmin), com o SQL.
- Seção 2: `docs/00:104` cita o guard do Revendedor em `app/__init__.py:426`; hoje `:741`.

**Não conferido**

- Fuso da sessão do Postgres de produção (a ressalva de 3.2 já diz) — depende de produção.
- As contagens de 3.2 e 3.4 em produção — só o espelho de 30/09 foi lido.
- De onde saiu o "4 de 46" do PLANO — não se reproduz; "compatível com contar só os futuros" é
  hipótese do plano, não fato.
- O formato da ficha manual de hoje — está fora do sistema (Q5).
- "`relationship("User")` sem `foreign_keys=` quebra o mapeamento" e o `SET NULL` na exclusão de
  usuário — regra do SQLAlchemy e do Postgres, não exercitada (rodar o app é proibido aqui).
- O redirecionamento do Revendedor na impressão e o encaixe da folha em A4 — lidos no código e
  no template, não abertos no navegador.

**Para o revisor de negócio** — nenhuma recomendação muda, mas três dúvidas tiveram a base
tocada: **Q1** (o número é de vagas, não de escalações com talento; e a opção D custa uma forma
nova na Home, não só uma coluna), **Q3** (a opção D não quebra o verify da 207) e **Q4** (a
opção B herda os dois ajustes que o 4b faz em "quem é coordenador" e sobe junto ou depois dele).

**Fecho**: cerca de 245 afirmações conferidas (121 referências da primeira passada + cerca de
125 nesta retomada, entre referências de código, números da seção 3 e frases sobre os planos
vizinhos); 7 refutadas e corrigidas; 6 não conferidas; 6 acréscimos.

### Revisão de negócio e das dúvidas — 02/10/2026

_Revisor de negócio, contra as decisões D1–D36, as premissas do PLANO, o que o dono já contrariou
e as respostas de 30/09. Gravado por partes; o fecho está no fim do bloco. **As dúvidas foram
renumeradas**: o bloco "Conferência de código" acima cita os números antigos (tabela abaixo)._

**Numeração nova da seção 7** (em ordem de importância):

| Antes | Agora | Dúvida |
|---|---|---|
| Q5 | **Q1** | formato da ficha: lista única, por personagem ou texto livre |
| Q1 | **Q2** | caixa "Separado" para os acessórios |
| Q3 | **Q3** (mesmo número) | show sem ficha: avisa ou cobra? |
| Q4 | **Q4** (mesmo número) | acessórios no Portal do Artista |
| Q2 | **Q5** | aviso no sino para o Figurino |
| — | **Q6**, nova | em quais eventos a ficha existe (era a premissa 4) |
| — | **Q7**, nova | o Casting também escreve a ficha? (era a premissa 2) |

**1. Decisões** — o plano respeita a D10 nas quatro partes (o Ensaio escreve, o Figurino vê, a
ficha sai antes das de figurino, é para agora) e não toca em nada do que as outras decisões
governam: sem dinheiro, sem comissão, sem `PresoAoEvento` (303), sem e-mail. Nenhuma pergunta
reabre decisão. A Q2 (caixa "Separado") e a migration contrariam **premissas da triagem** para a
D10 (`PLANO:120-122`, "o dono pode corrigir no clarify"), não decisões — e por isso a Q2 é
pergunta, com a caixa como recomendação e "sem caixa" como opção A. Dois pontos em que o desenho
**alargava a D10 sem perguntar** viraram pergunta (item 3 abaixo).

**2. As cinco dúvidas que existiam** — todas são decisão de negócio e ficam; nenhuma é respondida
pelo código ou pelo espelho, nenhuma está em D1–D36.

- **Q1 (era Q5, formato)** — subiu para o primeiro lugar: é a única que muda o dado, a tela e a
  folha de uma vez. O título perguntava um fato ("a ficha manual de hoje é…?"); agora pergunta a
  decisão ("a ficha é lista única, por personagem ou texto livre?"), com a D10 ("como a ficha
  manual de hoje") e o pedido da foto no "por que importa". Saiu "do dado".
- **Q2 (era Q1, "Separado")** — o "por que importa" falava em "muda a migration (três colunas,
  quatro, ou uma tabela)" e a opção C em "vira tabela nova": trocado por tamanho de entrega. A
  recomendação ganhou a ressalva que a seção 3.2 já mostrava e a pergunta escondia: o 100% do
  figurino vem com a Home cobrando; quem quiser a mesma cobrança escolhe a D.
- **Q3 (falta de ficha)** — só a opção B mudou: o aviso vale para show **que ainda não
  aconteceu** (premissa 16, nova).
- **Q4 (portal)** — ganhou a opção D (o coordenador marca retirada e devolução item por item no
  portal). O dono já firmou que o coordenador **marca** itens no portal (D13, e a lista do que
  ele contrariou nesta rodada); a pergunta só oferecia "ver". A recomendação continua A, agora
  dizendo por quê: a conferência pelo celular cabe no checklist do 4b como dois afazeres da
  lista padrão, sem escopo novo aqui.
- **Q5 (era Q2, sino)** — texto enxugado; "para o papel Figurino" virou "para todos os usuários
  de Figurino". Conferido: o sino aparece para o Figurino (`AppShell.tsx:159` só o esconde de
  quem é só Revendedor) e nenhum dos cinco tipos de hoje é dirigido a ele.

**3. Regra de negócio que estava escrita como decidida — virou pergunta** (a proposta ficou como
"Recomendado"; o desenho da seção 4 continua escrito com ela, agora dizendo que depende da
resposta):

- **Premissa 2 → Q7.** "Quem escreve é o trio dos ensaios (Ensaio, Casting, Superadmin)". A D10
  diz "a pessoa de Ensaio escreve"; pôr o Casting junto é "quem pode", e alargava a decisão sem
  perguntar. Duas opções só (com e sem Casting): dar a escrita ao Figurino seria reabrir a D10
  ("o Figurino vê") e não foi oferecido.
- **Premissa 4 → Q6.** "O painel existe em todo evento que não é ensaio (R&I e corporativo
  também levam objeto de cena)". A D10 diz "ficha de acessórios **do show**"; estender a R&I,
  corporativo, Visita Mágica e EducaManto é escopo — e a frase entre parênteses era palpite,
  sem base no código nem no espelho. Saiu. A recomendação continua "todo evento", agora com o
  motivo que se sustenta: não depende da 2b-Q7 (que recomenda ligar o "precisa ensaio" só no
  primeiro dia do musical — com "só show", os outros dias ficariam sem ficha).

**4. Perguntas que faltavam** — nenhuma além das duas acima. Conferidas e deixadas de fora, com
o motivo:

- _Copiar a ficha de outro show / dias adicionais (D5)_ — **o espelho responde**: os 76 shows de
  maio em diante têm 74 elencos diferentes (só 2 se repetem, uma vez cada) e nenhum SHOW está em
  grupo comercial. Quase não há de onde copiar uma ficha inteira; fica premissa (a 9), agora com
  o número e o SQL na seção 3.4. A frase "a ficha manual de hoje nasce em branco a cada show"
  (4.8 e premissa 9) afirmava um fato que o próprio plano diz não conhecer — trocada pelo número.
- _Quem lê dentro do ERP_ (premissa 3) — sem dado pessoal nem dinheiro, e segue o que o evento
  já mostra a todo papel interno; continua premissa (registrado na 17). O que sai do ERP é a Q4.
- _Evento cancelado ou "sumiu do Google" aceita edição da ficha_ (premissa 10) — é a regra de
  hoje para toda escrita da tela do evento; o que o cancelado passa a recusar é a 1c-Q2, e a D35
  só trata de cancelar e excluir. Continua premissa. _(Conferência de 13/10: só a metade "sumiu
  do Google"; a do cancelado é a 1c-Q7 = A — a ficha do cancelado só se lê.)_
- _O que acontece com os shows já na agenda no dia do deploy_ — não há ficha antiga a carregar;
  os 20 shows futuros passam a mostrar o aviso da Q3 de uma vez. Virou a premissa 16, junto com
  "o aviso só vale para show que ainda não aconteceu" e "a lista da Q3 = C segue a Home do
  Ensaio (só show futuro, `dashboard_service.py:149-162`), não o corte de 01/06 da lista de
  figurino" — sem isso, os 43 shows de junho a setembro, já passados, nasceriam como pendência.
- _Dinheiro, comissão, relatórios, cliente_ — o item não toca em nenhum.
- _Jinja_ (premissa 5) — é leitura da constituição, não regra de negócio; continua premissa, e o
  texto já diz ao dono que pode discordar.

**Premissas** — nenhuma dúvida virou premissa. Entraram duas premissas novas (16 e 17) e três
foram reescritas (2 e 4, que agora apontam para a Q7 e a Q6; 9, com o número do espelho).

**Conflitos com decisões, corrigidos**

1. D10 "a pessoa de Ensaio escreve" × premissa 2 (Casting também, como coisa decidida) → Q7.
2. D10 "ficha de acessórios do show" × premissa 4 (todo tipo de evento, como coisa decidida, com
   uma afirmação sem base) → Q6.
3. D13 e o que o dono já firmou ("o coordenador marca itens no portal") × Q4, que só oferecia ao
   coordenador **ver** a lista → opção D acrescentada; a recomendação (A) agora aponta o caminho
   que não cria escopo: dois afazeres no checklist do 4b.

Nenhum desenho contrariava D1–D36 em silêncio além desses alargamentos da D10.

**Outras correções no corpo** — 4.5 (o painel vazio mostra uma linha neutra; o aviso "o Ensaio
ainda não escreveu" depende da Q3 e só vale em show futuro — antes aparecia em todo evento,
mesmo com a Q3 = A); 4.6 (a opção D da Q4 não está desenhada: é entrega própria); abertura da
seção 4 (os quatro pontos do desenho que são regra de negócio e dependem de resposta); seção 9
(4b e 2b); seção 10 (respostas recomendadas, o que faz crescer, "sete dúvidas"); cabeçalho e
resumo; e todas as referências a número de dúvida nas seções 2 a 10.

**Para quem consolida** (este papel só edita o plano 4c): o `DUVIDAS.md` (bloco 4c: 5 → 7
dúvidas, ordem e textos novos); o `README.md` (linha do 4c: 7 dúvidas); o `ENCAVALAMENTO.md` —
"4c-Q1 = C" (tabela, item 4.8) → **4c-Q2 = C**; "4c-Q2 ≠ A" (sino, item 4.10) → **4c-Q5 ≠ A**;
na tabela final, "Q1 — Separado" → **Q2** e "Q5 — lista única" → **Q1**, e o 4c passa de 5 para
7 dúvidas; "4c-Q3" e "4c-Q4" seguem valendo com o mesmo número (a 4c-Q4 ganhou a opção D, que
também depende do 4b). Liga nova entre dúvidas: **4c-Q6 × 2b-Q7** (com 4c-Q6 = A e 2b-Q7 = A, os
dias 2 em diante do musical ficam sem ficha). O plano 4b (seção 9 e bloco de revisão) cita
"4c-Q4 = B": continua certo.

**Fecho**: 5 dúvidas conferidas (as 5 ficam, com texto ajustado; a do portal com opção nova;
todas renumeradas menos a Q3 e a Q4); 0 removidas; 2 premissas viraram pergunta (Q6 e Q7); 0 dúvidas
viraram premissa; 3 conflitos com decisões corrigidos; 2 afirmações sem base retiradas; 1
contagem nova no espelho (seção 3.4). **Total: 7 dúvidas.**

### Crítica de completude — 02/10/2026

_Crítico de completude: o que falta para o plano virar spec sem surpresa. Nada do que existia foi
reescrito; cada item abaixo é um acréscimo, na seção indicada. Gravado por partes — o fecho está
no fim do bloco._

**Lacunas preenchidas**

1. **Seção 4.9 (nova) — cenários de borda por classe.** O plano tratava vazio, erro de item e
   "último a salvar vence", mas não dizia o que acontece em: corpo malformado (`itens` ausente,
   `qty` booleano); evento sem personagem com ficha (conferido: a rota de impressão renderiza
   com `items` vazio, não redireciona); evento cancelado (edita, mas não avisa nem cobra — a
   Home já filtra por `cancelled_at`, `dashboard_service.py:37`, `:157`); evento marcado "sumiu
   do Google" e evento vazio apagado pelo sync (a auditoria não cita a ficha; o Google devolvendo
   com id novo cria linha sem ficha); grupo comercial; troca de tipo — pela edição
   (`event_ops.py:930`, `:1047`) ou pelo sync quando o título muda (`calendar/routes.py:2283-2285`)
   —, com show que vira `ENSAIO` guardando a ficha escondida e o `DELETE` como saída; evento no
   passado (o sino da Q5 = B não tinha piso: salvar ficha de show antigo avisaria o Figurino);
   usuário excluído; e a Q1 = B, em que o vínculo tem de ser pelo nome do personagem, porque o
   sync apaga a vaga que sai do título (`calendar/routes.py:2355-2374`). Pagamento programado e
   recorrente: não se aplica (registrado na tabela).
2. **Seção 8, premissas 18 a 20 (novas).** 18 — a corrida do "separado" (Q2 = B/D): o Figurino
   marcando uma lista que o Ensaio acabou de trocar; resolve com o `updated_at` no pedido e 409.
   19 — o sino da Q5 = B não tinha piso nem excluía cancelado, e a regra "a 2 dias" não era
   testável sem mexer na data de um evento real; vira função pura com relógio injetado, com a
   chave de dedupe, o link e a transação escritos. 20 — quem recebe é só FIGURINO (seria o
   primeiro tipo sem Superadmin, `notificacoes_ops.py:62-70`); escrito como premissa para o dono
   discordar, sem mexer na Q5.

**(retomado em 02/10)** — o crítico anterior foi cortado depois do item 2. Não refeito: 4.9 e as
premissas 18 a 20. A matriz "Quem pode o quê" de 4.3 também é dele (marcada como acréscimo no
corpo) e não estava listada; entra aqui como item 3. O resto, gravado por partes:

3. **Seção 4.3 — matriz de papéis.** Do crítico anterior; completada: faltava o papel
   `MARKETING`, um dos nove de `RoleName` (`app/constants.py:505-518`; constituição XIII lista os
   nove). Sem guard próprio em `app/__init__.py` (só o Revendedor tem, `:740-760`), ele lê o
   detalhe e abre a impressão como o Comercial, e leva 403 na escrita. Zero usuários ativos no
   espelho — entra na matriz e no verify mesmo assim, porque o papel existe.
4. **Seção 4.2 — migration.** Faltavam três coisas para ela não surpreender: a FK de autoria com
   **nome** (o `downgrade` precisa dele; precedente `e5a1c7d93b20`, `:42-47` e `:83`), o mesmo
   `ondelete` declarado no modelo (senão drift no `flask db check`) e o aviso de que o
   `downgrade` apaga as fichas — rollback em produção é reverter código, não rodar `downgrade`.
5. **Seção 4.2 — efeito externo (constituição XIV).** Escrito que não há env nova, escrita no
   Google nem link para fora, e por quê o sino não conta (`notificacoes_ops` é local). Conferido
   que o `updated_at` de `calendar_events`, que o salvamento da ficha muda, não é lido por nada da
   agenda nem do sync.
6. **Seção 4.9 — três linhas novas na tabela.** (a) Cabeçalho da folha sem local (10 eventos, 4
   shows no espelho) ou sem `start_at` (anulável): omitir a linha, senão um `None` derruba a
   impressão inteira com 500. (b) Escrita simultânea em outra parte do evento: não perde a ficha
   (o ORM só atualiza colunas alteradas; nada copia a linha inteira). (c) Show que deixa de ser
   show pela edição: `aplicar_troca_de_tipo` (`event_ops.py:505`) limpa ensaios e vagas de som e
   não toca na ficha; com a Q6 = A, ganha um aviso a mais.
7. **Seção 6 — cenários 24 a 32 e três regras do verify.** Os cenários de 4.9 e das premissas 18
   a 20 não tinham verificação nenhuma. E o verify criava só ENSAIO e FIGURINO, mas os cenários
   logam como Comercial, Casting e Superadmin, e o login é só com usuário descartável
   (constituição VIII) — agora um por linha da matriz. Entraram também: a limpeza do `EventLog` e
   dos avisos do sino gravados no show real (nenhum dos dois sai sozinho); o show do verify a
   mais de 2 dias, para o HTTP não emitir sino; `also_from_google=False` escrito no cenário 22; e
   a correção do cenário 18, que prometia "a contagem de consultas não cresce" — com ficha, cresce
   uma (`User.query.get` do nome de quem salvou).
8. **Seção 6, portões — portal no celular.** Com a Q4 = B ou C, o bloco entra no portal, que é
   superfície pública (constituição X): viewport de 320 a 430 px antes de "pronto", e o verify
   passa a conferir que o coordenador recebe a chave e o artista comum não (Q4 = B).
9. **Seção 4.7 — onde, em cada doc.** O plano listava os docs; faltava o lugar: `docs/01` em
   cinco pontos (modelo `:221`, head `:11`, endpoints `:700-713`, payload `:715-725`, gates do
   §4.3 `:1598`, que a constituição XIII exige) e `docs/04:501`. E mais quatro referências de
   linha vencidas, nas mesmas linhas que se vai editar: `docs/01:1598` (`routes.py:50` → `:63`),
   `:1599` e `:1540` (`:3627` → `:4072`), `:1540` (`agenda_read.py:141` → `:182`,
   `dashboard_service.py:451` → `:462`).
10. **Seção 10 — conferência pós-deploy só de leitura.** A "ficha de teste" em produção grava
    duas linhas que não saem do histórico de um show real e, com a Q5 = B, pode mandar sino a
    todo o Figurino. Trocada por leitura (chave `acessorios` no detalhe; `print-event` sem folha
    a mais); a primeira escrita é a do Ensaio, combinada com o dono.
11. **Seção 10 — tamanho.** A tabela somava 28 tarefas e deixava de fora a caixa "separado" com o
    409 na tela, o ícone e o "marcar lidas" do sino, a matriz de nove usuários e os cenários 24
    a 32, e os pontos do `docs/01`. Recontado: cerca de 36, ainda M.
12. **Seção 4.1 — caminho de exclusão com a Q2 = C.** A tabela `event_accessories` dependia só
    do cascade do ORM; conferido que basta (toda exclusão, a do sync inclusive, passa por
    `_delete_event` com `db.session.delete`; nenhum `DELETE` em massa de `calendar_events`), e
    acrescentado o `ondelete="CASCADE"` na FK, para a exclusão feita à mão no Shell.
13. **Seção 5 — o segundo gêmeo Jinja.** A rota `event_detail` também renderiza
    `ensaio_detail.html` para o evento do tipo `ENSAIO` (`calendar/routes.py:1625-1636`); o plano
    só citava `event_detail.html`. Registrado que ele não ganha o link para a ficha.
14. **Seção 4.3 — forma do `fields` no 400.** O contrato dizia "com `fields`" sem as chaves; a
    tela precisa delas para marcar a linha. Escrito o padrão que já existe para listas
    (`itens[<i>].name`, `itens[<i>].qty`, `itens`; precedentes em `quote_ops.py:241` e
    `desempenho_ops.py:364-370`).
15. **Seção 6, cenário 11 — contradição com 4.2.** 4.2 diz que `normalizar_itens` descarta item
    de nome vazio; o cenário 11 esperava 400 para "item sem nome". Desfeito no lugar: 400 é para
    item sem a chave `name` (ou `name` que não é texto); nome vazio é a linha em branco da tela e
    é descartado, e o limite de 60 conta depois do descarte. Um cenário a mais cobre a linha em
    branco no meio da lista.
16. **Seção 8, premissa 21 (nova).** Consequência do item 15: uma lista enviada só com linhas em
    branco viraria `[]` depois do descarte — o "não leva acessórios" da premissa 7, que cala o
    aviso da Q3. Vira 400; o "não leva" só por `{"itens": []}` explícito, pelo atalho da tela.
    Entra no cenário 25 do verify.
17. **Seção 4.4 — 60 itens numa A4.** O limite da premissa 6 contradizia o portão "o modo
    compacto não pode vazar para uma segunda folha" (o compacto foi feito para no máximo ~21
    peças). Escrito o que acontece acima do que cabe (a tabela continua na página seguinte, com
    o cabeçalho repetido e as assinaturas no fim) e que o portão de A4 abre também 60 itens.
18. **Seção 9, 3b — show de vários dias.** O dia adicional de SHOW pede ensaio (premissa 24 da
    3b), então com a Q3 = B cada dia avisa e pede a sua ficha. Registrado como efeito conhecido,
    coerente com o que a 3b aceitou (nenhum SHOW de vários dias no espelho) — não é pergunta
    nova: a premissa 9 já diz que cada evento tem a sua ficha e que copiar é acréscimo posterior.
19. **Premissa 18 — o 409 que daria sempre.** A comparação por `updated_at` falharia sempre se
    o serializador cortasse os microssegundos que `now_sp()` mantém, ou se a tela devolvesse a
    data por `toISOString()` (+3 h). Escritas as duas regras: coluna gravada sem microssegundos;
    a tela devolve a string como recebeu.
20. **Seção 4.5 — formatar data e hora.** "Atualizada em dd/mm às HH:MM" precisa de formatador
    com hora; a fonte única (`@manto/ui`, `lib/date.ts`) só tem data. Registrado que, se faltar,
    ele nasce ali e é exportado — não no painel (Princípio I).

**Conferido e não era lacuna** — a aba Produção é universal (`EventDetailPage.tsx:82`), então o
"todos leem" da matriz vale também na tela; nenhum código de `app/calendar/` ou
`app/api/agenda*.py` copia a linha do evento nem tem "duplicar evento" (só o musical do
EducaManto se duplica, `musical_ops.py:140`); o sync apaga evento só por `_delete_event`
(`sumico_ops.py:342-355`); o sino não escreve fora do banco; o gêmeo Jinja financeiro
(`app/financeiro/routes.py`) e o pagamento programado não se aplicam — a entrega não toca em
dinheiro; deploy cruzado e mobile do painel interno já estavam escritos (4.3, 4.5, seção 10).

**Perguntas de negócio novas** — nenhuma. Tudo o que entrou é técnico (forma de erro, migration,
verify, impressão, relógio) ou consequência de decisão já tomada: o show de vários dias segue a
premissa 24 da 3b, e a premissa 21 só protege a distinção `NULL` × `[]` da premissa 7, sem mudar
quem decide o quê. A seção 7 continua com **sete dúvidas**, nenhuma resposta tocada.

**Fecho**: 20 lacunas preenchidas neste bloco — 2 pelo crítico anterior (4.9 e premissas 18 a
20), a matriz de 4.3 dele completada (item 3) e 17 nesta retomada (itens 4 a 20): 1 contradição
desfeita no lugar (cenário 11 × 4.2), 1 promessa corrigida (cenário 18), 1 premissa nova (21),
9 cenários novos no verify (24 a 32, mais a linha em branco no 11 e a coluna "Separado" no
24), 3 linhas novas em 4.9, e acréscimos em 4.1, 4.2, 4.3, 4.4, 4.5, 4.7, 5, 9 e 10. Tarefas
recontadas: ~36.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`, código por `git show HEAD:` e nada rodado. Lidos: este plano inteiro; o
bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`); a seção 7
da 1c (Q2, Q4, Q5) e da 1b (Q5, Q11). Nenhuma dúvida deste plano foi respondida (as sete
"Resposta do dono" seguem em branco). Este plano não tinha bloco da primeira rodada; das respostas
daquela vez, nenhuma passa por aqui.

**As três perguntas do caso "show cancelado", respondidas pelo que o dono decidiu na 1c:**

- **A ficha sai das listas do Figurino?** Sim, e já saía no desenho: a Home do Figurino pula o
  cancelado (`not_cancelled`, `app/api/dashboard_service.py:35-37`, com o motivo escrito no
  código), e o aviso da Q3, o sino da Q5 e as listas da Q2 = D e da Q3 = C pulam também (4.9,
  premissa 19). A 1c-Q2 e a 1c-Q4 tornam isso regra geral: nenhuma lista do sistema mostra o
  cancelado. A ficha fica só na tela do evento, que se abre pela página de Cancelamentos.
- **Sai do "Imprimir fichas"?** O "Imprimir fichas" não é lista: é o botão do painel Figurino
  na tela do evento, e a rota imprime o cancelado hoje — ela não olha cancelamento
  (`app/figurino/routes.py:63`, conferido). Bloquear ou não é a mesma pergunta do item seguinte.
- **Escrever a ficha num show cancelado é recusado?** Não pelas respostas de hoje: a 1c-Q5
  recusou no cancelado escalar ou convidar, link de avaliação e pedido de **produção** de
  figurino; a ficha de acessórios não abre pedido nem fala com ninguém de fora. Se a tela do
  cancelado fica só para leitura (escrever e imprimir) é regra geral que a 1c fecha para todo
  cancelado, não desta ficha — apontado na seção 9; a ficha e a impressão seguem.

Aplicado em: cabeçalho, resumo, seção 2 (impressão sem filtro de cancelado; o filtro da Home),
4.9 (linha "Evento cancelado"), premissa 10, cenário 26, seção 9 ("1b" e "1c").

**Outras respostas:** 1b-Q11 = B (o e-mail aos escalados não fala de figurino; a equipe de Ensaio,
que escreve a ficha, recebe o sino quando havia ensaio) e 1b-Q5 = B (cada dia tem a sua ficha) —
seção 9. Sem efeito, conferidas: 1b-Q7 a Q10, 1c-Q1, 1d-Q2, 3a-Q4, 3b-Q1 e 3b-Q4.

**Perguntas reescritas:** nenhuma (a base das sete não mudou). **Perguntas novas:** nenhuma — a
dúvida que sobra é regra para todo evento cancelado, da 1c.

**Tamanho:** M, ~36 tarefas, sem mudança.

**Para quem consolida — plano 1c:** quatro planos tratam diferente a tela do evento cancelado: o
4b congela a lista do coordenador (409 `cancelado`), e o 4a (painel do aniversariante), o 4c
(ficha e "Imprimir fichas") e o 2b (troca de tipo) aceitam escrever, por não haver regra. Convém
uma confirmação só na 1c — "depois de cancelado, a tela do evento fica só para leitura, ou só
recusa as ações da 1c-Q5?" — e os quatro planos a seguem.

**Contagem:** 3 respostas com efeito (1c-Q2, Q4, Q5), confirmando o desenho para listas e avisos;
2 com nota na seção 9 (1b-Q5, Q11); 0 perguntas reescritas ou novas; 1 premissa ampliada (10);
1 cenário ampliado (26); 0 linhas "Resposta do dono" ou "Leitura" tocadas.

### Conferência das respostas de 06/10/2026 (segunda rodada)

_Revisor de fidelidade, contra as palavras do dono (contexto comum da rodada), a seção 7 da 1c
(Q2, Q4, Q5 respondidas; Q6 e Q7 abertas, `1c-sinalizar-e-filtrar-cancelados.md:1611-1825`) e da
1b (Q5, Q11), e o Backend item 10 da 1c (`:894-906`). Código por `git show HEAD:`._

**Infidelidades corrigidas**

1. **1c-Q7 não era citada em lugar nenhum.** O plano dizia "a regra geral que a 1c fechar" e, na
   seção 11, pedia "uma confirmação só na 1c" — mas a 1c já abriu essa confirmação como **Q7**
   (aberta, recomendada A: tela do cancelado só para consulta, com "Imprimir fichas" sumindo) e,
   no Backend item 10, já põe as escritas novas da 4c e a `print-event` na trava única dela com A
   ou C. Nomeada, com os três desfechos (A e C travam a ficha e a impressão; B deixa como está),
   no resumo do topo, no cabeçalho, em 4.9, na premissa 10, no cenário 26 e na seção 9 (1b, 1c e
   o primeiro item, que agora diz quem liga a ficha à trava se a resposta for A ou C).
2. **1c-Q4 ("Evento cancelado não deve ficar mostrando para o talento") não chegava ao portal.**
   Com a Q4 = B ou C, a lista de acessórios entra na tela de figurino do portal, que por endereço
   direto não olha cancelamento (`app/api/portal_figurino.py:31-67`, conferido) e que a 1c não
   toca. Escrito em 4.6 que a chave não vai para evento cancelado, e na seção 6 o "deve faltar"
   correspondente (nem o coordenador recebe).

**Restos de texto velho corrigidos**

1. 4.9, "Evento cancelado": "como toda escrita da tela" → "como as escritas da tela que a 1c não
   recusa" — a 1c-Q2 e a 1c-Q5 já recusam seis ações na tela do cancelado.
2. Seção 9, 1b: "Evento cancelado mantém a ficha, só leitura de fato para quem não é do trio" —
   redação anterior à rodada, que dava a ficha do cancelado como editável pelo trio sem ressalva →
   a ficha fica na linha; editar e imprimir é a 1c-Q7.
3. Seção 9, 1c: listava só as três recusas da 1c-Q5; faltavam as três da 1c-Q2 (agendar ensaio,
   vincular presente 3D, ligar formulário), que o dono também decidiu.
4. Cenário 26: "A Home do Figurino não traz o cancelado nas listas da Q2 = D e da Q3 = C" — a
   lista da Q3 = C é da Home do **Ensaio** (Q3, opção C). Corrigido.
5. "A tela do cancelado se abre pela página de Cancelamentos" (4.9, premissa 10, seção 9): a
   página é só de Superadmin e Financeiro; o cancelado também se abre pelo card do período e por
   link direto (1c, seção 11, e Q6). Ajustado — o que o dono pediu ("uma parte específica do
   sistema") continua dito.

**Conferido e de pé** — 1b-Q11 = B (e-mail aos escalados em todo cancelamento, sino à equipe de
Ensaio só com ensaio marcado; seção 9 bate); 1b-Q5 = B (a lista do dono do que passa ao novo 1º
dia não inclui a ficha — deixado explícito na seção 9); 1c-Q5 "pedido de figurino novo" é o pedido
de **produção** de figurino (a 1c, Q5, "por que importa"), e o plano o escreve assim; as citações
novas da seção 2 (`app/figurino/routes.py:63`, `get_or_404`; `not_cancelled` e o comentário em
`app/api/dashboard_service.py:35-37`; a Home do Ensaio com `cancelled_at` em `:150-160`);
primeira rodada (1c-Q3 = C, 1b-Q1 a Q4) sem efeito aqui. Sem efeito, como o bloco anterior disse:
1b-Q7 a Q10, 1c-Q1, 1d-Q2, 3a-Q4, 3b-Q1, 3b-Q4.

**Perguntas** — nenhuma ajustada, nenhuma nova: a dúvida que sobra (a tela do cancelado) já é a
1c-Q7, e repeti-la aqui seria perguntar duas vezes. As sete "Resposta do dono" seguem em branco;
nenhuma linha "Resposta do dono" ou "Leitura" foi tocada; a numeração Q1–Q7 não mudou.

**Cabeçalho, seções 9 e 10** — batem com o desenho depois das correções. Tamanho M, ~36 tarefas,
sem mudança: com a 1c-Q7 = A ou C a trava é da 1c, e aqui ficam as chamadas a ela e o cenário 26
invertido (anotado na seção 10).

**Para quem consolida** — o pedido "uma confirmação só na 1c" do bloco anterior já está atendido
pela 1c-Q7; nada a abrir. **Plano fiel: sim**, depois destas correções.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código, git e banco não precisaram ser abertos (nenhuma
citação `arquivo:linha` nova). Nenhuma dúvida daqui foi respondida; as sete "Resposta do dono"
seguem em branco e nenhuma linha "Resposta do dono" ou "Leitura" foi tocada. Marcas no corpo:
"(13/10)"; texto superado riscado._

**1c-Q7 = A, com os dados de venda editáveis** ("dados de venda ainda devam poder ser editados,
porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor não dar para
mexer"). A ficha de acessórios não é dado de venda: **no cancelado ela só se lê** — `PUT`,
`DELETE` (e o "Separado" dos acessórios, se a Q2 for B) recusados pela trava única da 1c, com o
motivo e o código `cancelado`, nada gravado; **"Imprimir fichas" some** do painel e a rota
`print-event` recusa pela mesma trava. Saíram os condicionais ("é a 1c-Q7, aberta"; "com B, fica
como está") no cabeçalho, no resumo, na linha "Evento cancelado" da 4.9, no cenário 26, na
premissa 10 (a metade "cancelado" caiu; a do "sumiu do Google" fica) e na seção 9 (três
passagens) e 10. A tela ganhou a frase do `FigurinoSection` (sem o botão no cancelado). Quem
subir por último entre a 1c e este item liga as escritas e a impressão à trava.

**Conferidas e sem efeito aqui**: 1c-Q6 = A (sem "Mostrar cancelados"; a ficha já saía de toda
lista); 2a-Q4 = C (o pedido pendente não cancela o evento: a ficha segue editável e imprimível até
o Superadmin fechar o pedido); 2a-Q1 a Q3, Q5 e Q6; 1b-Q12 e Q13; 3b-Q2, Q3, Q7 e Q8.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, M na ponta pequena (~12
arquivos). **Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q7, abertas)._

- **Ficha só de leitura e "Imprimir fichas" fora no cancelado (1c-Q7 = A, com os dados de venda
  editáveis) — fiel.** A 1c-Q7 citava a ficha de acessórios (4c) e o "Imprimir fichas" entre o que
  a opção A trava; o dono escolheu A, com exceção só para valores e pagamentos da venda.
- **Restos corrigidos** (três frases ainda diziam que o cancelado aceita editar a ficha, sem
  ressalva): a abertura da premissa 10 ("Evento cancelado ou marcado 'sumiu do Google' continua
  aceitando edição") — o "cancelado" riscado, com remissão ao fim da premissa; a linha "Evento
  cancelado" da 4.9 ("a 1c-Q7, aberta, decide o resto da tela") — marcada respondida; e a nota da
  crítica de completude na seção 8 ("Continua premissa") — vale só para o "sumiu do Google".
- **1c-Q6 = A** e **2a-Q4 = C** (a ficha segue editável enquanto o pedido espera, porque o evento
  não foi cancelado) — fiéis.

**Resumo**: nenhuma infidelidade; 3 restos; nenhuma pergunta ajustada. Fiel: sim.

### Costura entre planos — 13/10/2026 (sexta rodada)

_Só este arquivo (Edit). Nenhuma resposta daqui; a 2b-Q7 = B (13/10, sexta rodada: todo evento
EducaManto nasce pedindo ensaio; "às vezes um ensaio pode servir para dois eventos") mudou a base
de uma pergunta aberta e de um ponto do desenho._

- **4c-Q6 (aberta)**: o "Por que importa" ganhou o fato novo (com a A, todo dia do musical
  EducaManto entra; com a B já estava); a opção A deixou de dizer "se passar a pedir ensaio"; a
  recomendação continua **B**, com o motivo reescrito (saiu "não fica dependendo do que for
  decidido sobre o ensaio do musical" — já foi decidido). Opções e numeração iguais; resposta em
  branco.
- **4.5, `EnsaioOwnPanel`**: o link "Ficha de acessórios do show" na tela do ensaio passa a ser um
  por evento a que o ensaio serve (Peça 3 da 2b, `serve_tambem_a`); rebase de quem subir depois.
- **Seção 9, bullet 2b**: saiu a frase da 2b-Q7 recomendando o "precisa ensaio" só no 1º dia; a
  migration da 2b é de cinco colunas e uma tabela; os números da seção 3.4 mudam depois do 2b.
- **Contradição de negócio**: nenhuma. **Tamanho**: igual (~36; o link por evento é a mesma tarefa
  do link).

### Costura da sétima rodada — 13/10/2026

_Revisor da sétima rodada; só Edit (4.5, `EnsaioOwnPanel`; este bloco). Recado da 2b ("4c")._

- **2b-Q15 = B** — o ensaio que serve a mais de um evento vale entre quaisquer eventos, não só no
  musical: o link "Ficha de acessórios do show" na tela do ensaio é um por evento servido também
  entre shows. Encosta na **Q6** daqui (aberta): com a A, o evento servido que não pede ensaio (um
  corporativo ligado ao ensaio) não tem ficha nem link; com a B, recomendada, todos têm. A
  recomendação da Q6 não muda. Rebase do `EnsaioOwnPanel` entre a 2b (noite 7) e a 4c (noite 9),
  como já estava.
- **Tamanho**: igual. **Abertas**: as de antes; nenhuma nova.
