# Checklist do coordenador (lista de afazeres no portal) — plano e dúvidas

> **Onda** 4 · **Nível** 1 (constituição VI: migration, endpoints novos, telas novas, três domínios
> — agenda, portal, configuração) · **Tamanho** G (1 migration de 2 tabelas, 12 endpoints novos, 1
> núcleo novo, 1 tela nova de Administração, 1 painel + 1 chip no evento, 1 página + 1 seção no
> portal; ~80 tarefas, seção 10) · **Migration** sim (2 tabelas novas; nenhuma coluna em tabela
> existente) · **Decisões que governam** D13 e a premissa do PLANO para a D13; das respostas de
> 06/10 a outros planos, 1c-Q4 e 1c-Q5 (o cancelado some do portal e das telas e recusa escalar) e
> 1b-Q11 = B (e-mail de cancelamento aos escalados); ~~a **1c-Q7, aberta**, decide se a tela do
> cancelado fica só para consulta — o congelamento da lista no ERP segue ela~~ de 13/10, a
> **1c-Q7 = A com os dados de venda editáveis** (a tela do cancelado só consulta, menos valores e
> pagamentos da venda): a lista do cancelado congela no ERP; da quarta rodada de 13/10, a
> **1c-Q10** (ao cancelar, o Casting tira os escalados e os avisa pelo WhatsApp): o coordenador
> pode sair da escala do cancelado, e a lista congelada continua mostrando quem marcou o quê
> (premissa 12, 4.4); da quinta rodada, a **1c-Q12 = A** (o e-mail do cancelamento continua; tirar
> da escala do cancelado não manda o segundo — nada a construir aqui) · **Estado**
> planejado · **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 ·
> **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026, segunda rodada, e 13/10/2026
> (nenhuma dúvida daqui respondida)

O dono escreve uma vez, numa tela de Administração, a lista de afazeres do coordenador; a produção
ajusta a lista de um evento quando ele foge do padrão; o coordenador abre o portal no celular,
marca o que fez, e a produção vê no evento quem marcou o quê e quando. Hoje não existe nada disso
— só a vaga "Coordenador", que cinco trechos do sistema reconhecem de cinco jeitos. A feature sobe
vazia e não manda e-mail. Maior dúvida: a lista é uma só ou varia por tipo de evento (Q1). Evento
cancelado: a lista some do portal (1c-Q4, decidido) e, no ERP, fica só para leitura na tela do
evento — ~~o que segue a **1c-Q7, ainda aberta** (a tela do cancelado só para consulta); só com a B
de lá vira regra própria deste item (premissas 12 e 31)~~ _(13/10)_ decidido pela **1c-Q7 = A**:
a tela do cancelado só consulta, menos os dados de venda, e a lista não é dado de venda
(premissas 12 e 31).

## 1. O pedido

O `docs/specs/PLANO_BACKLOG_SETEMBRO.md` **não transcreve a nota do Keep** deste item: da nota ficaram só
a decisão do dono, a premissa da triagem, a linha da tabela de ondas e a tarefa do dono depois da
onda. Copio as quatro como estão; nenhuma frase abaixo é paráfrase.

Decisão do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md:95`, seção "Decisões do dono (22–23/09, não
reabrir)"):

> | D13 | Coordenador | Lista de afazeres padrão, personalizável por evento; o coordenador abre o portal e vai marcando. |

Premissa da triagem para a D13 (`:125-127`, "Premissas minhas (o dono pode corrigir no clarify da
feature)"):

> - D13: a lista padrão é editada numa tela do ERP pelo Superadmin (o texto deixa de ser caminho
>   crítico: a feature sobe vazia e o dono escreve direto no sistema); a produção personaliza a
>   lista de um evento e vê o que o coordenador marcou.

Linha da tabela de ondas (`:142`):

> | 4 | Checklist do coordenador | 1 | G | sim | D13. Usar `is_event_coordinator` do servidor; não criar a 6ª regra de "quem é coordenador". |

O que é do dono, sem código (`:175`):

> - Depois da onda 4: escrever a lista padrão do coordenador na tela do ERP.

Risco transversal que cita este item (`:187-188`):

> - **E-mail real**: aviso ao elenco no cancelamento, `notify_ensaio_team` no EDU com "precisa
>   ensaio", convite do coordenador. Verify com `FLASK_ENV=development` e `MANTO_SEM_THREADS=1`.

*Acrescentado pela triagem e pela rodada de 01/10 (não é fala do dono):* o dono **contrariou a
recomendação** da triagem — o coordenador **marca os itens no portal** (não é só leitura, nem a
produção marcando por ele); isso não se reabre. *A feature sobe com a lista padrão vazia; o texto
dos afazeres é do dono, escrito depois do deploy na tela do ERP.*

## 2. O que existe hoje

Tudo abaixo foi aberto nesta base (`f6ad283`). **Não existe nada de lista de afazeres**: nenhuma
tabela, endpoint ou tela (`grep -ril "checklist\|afazer"` em `app/` e `frontend/` só devolve a
`PasswordChecklist` do portal — a régua de senha —, um comentário em
`app/financeiro/cobranca_ops.py:76` e a "checklist de peças" da ficha de figurino,
`FigurinoFormPage.tsx:391-545`, que é a lista de peças de um personagem, sem marcação por evento —
a mesma lista sai em papel pela folha impressa, `app/templates/figurino_print.html:167-…`, Jinja
vivo, com caixas para marcar à caneta).
O que existe é o papel de coordenador, o portal e a tela de Administração — os três pontos em que
a feature encosta.

### 2.1 Quem é "coordenador" — as cinco regras (e dois gêmeos)

O coordenador **não é um papel de usuário**: é um talento (`talents`) escalado numa vaga de apoio
do evento — `EventRole` com `role_type="extra"` (`app/models.py:575-576`) e
`character_name="Coordenador"`. O nome da vaga é texto livre de 120 caracteres (`:574`), e cada
trecho do sistema reconhece o coordenador por uma comparação diferente:

- **Regra 1 — portal (figurino):** `is_event_coordinator(talent, event)`
  (`app/talent_portal/portal_ops.py:484-491`): vaga `extra` do próprio talento cujo nome, sem
  espaços nas pontas e sem caixa, é igual a `COORDENADOR_ROLE_NAME = "Coordenador"` (`:481`). **É a
  regra que a D13 manda usar.** Ela **não olha `invite_status`**: quem recusou o convite continua
  com `talent_id` na vaga (`reject_invite`, `:425-440`, "Mantém `talent_id`") e a função segue
  devolvendo `True`; quem a chama hoje (`get_figurino`, `:530-539`) exige antes **alguma**
  escalação `nao_recusada()` (`:98-111`) do talento no evento — quem recusou a coordenação e tem
  outro cargo no mesmo evento ainda passaria (zero casos, seção 3). Há um **segundo chamador**: o
  próprio endpoint (`app/api/portal_figurino.py:46`), que a chama de novo para montar
  `is_coordinator` depois que `get_figurino` já deixou passar — qualquer ajuste na função
  (premissa 3 e Q7) vale nos dois.
- **Gêmeo da regra 1:** `events_with_visible_figurino` repete a mesma comparação em linha
  (`portal_ops.py:139-145`), para não fazer uma consulta por evento na agenda.
- **Regra 2 — avaliação no portal:** `build_rating_context`
  (`app/talent_portal/portal_rating_ops.py:172-175`): vaga `extra` cujo nome em minúsculas
  **contém** `"coordenador"` ou `"coord"`.
- **Regra 3 — equipe do orçamento:** `aplicar_equipe_do_orcamento`
  (`app/calendar/orcamento_evento_ops.py:211-212`): vaga `extra` cujo nome normalizado (`_chave`,
  `:133-137`: sem acento, sem caixa) **começa com** `"coordenador"`.
- **Regra 4 — criação, edição e sync:** igualdade exata, com caixa, no SQL
  (`character_name="Coordenador"` + `role_type="extra"`): `_ensure_coordinator`
  (`app/calendar/routes.py:2027-2039`), `_apply_default_roles` (`:3559-3574`) e
  `_reconcile_characters` (`app/calendar/event_ops.py:341-343`).
- **Gêmeo da regra 4 no frontend:** `EventEditPage.tsx:166-167`
  (`r.role_type === "extra" && r.character_name === "Coordenador"`).
- **Regra 5 — nomes reservados do título:** `RESERVED_TITLE_NAMES` + `_is_reserved_title_name`
  (`app/calendar/routes.py:86-91`, `:116-129`): igualdade sem acento e sem caixa, **qualquer**
  `role_type`; cópia em TypeScript em `ElencoBlock.tsx:27-32`. Serve para o título e o sync, não
  para permissão.

Além delas há `talents.tags` com o comentário `"talento,coordenador,cantor"`
(`app/models.py:149`) — nenhuma regra lê a tag, e nenhum talento a tem (seção 3).

Por onde a vaga nasce com outro nome: "Adicionar pessoa" na Equipe de apoio aceita texto livre
(`CastingSection.tsx:579-585`, placeholder "Função (ex.: Coordenador)"; `api_add_role`,
`app/api/agenda_write.py:165-190`, grava o que vier). No espelho há 3 vagas assim — "Coordenadora"
(2) e "Coordenar" (1) —, que a regra 1 **não** reconhece (seção 3).

### 2.2 Como a vaga de coordenador nasce e como a pessoa é convidada

- Todo evento que não é ensaio nasce com **uma** vaga de Coordenador vazia: no sync do Google
  (`routes.py:2254-2255`, pulando título `🟧 ENSAIO`), na criação pelo sistema
  (`_apply_default_roles`, `routes.py:3537-3579`) e, com orçamento, uma vaga por coordenador
  vendido (`_create_extra_roles_from_orcamento`, `routes.py:3484-3534`;
  `orcamento_evento_ops.py:210-220`). **Pode haver mais de um coordenador por evento.** Evento
  antigo nem sempre tem a vaga: 141 dos 210 R&I passados a têm (consulta do N3, coluna
  `com_vaga_coord`). **13 dos 96 eventos futuros também não a têm** (9 R&I e 4 SHOW: ids 292, 298,
  382, 388, 389, 403, 404, 406, 421, 422, 425, 1180, 1190) — todos criados pela plataforma a
  partir de orçamento entre 31/05 e 01/08, antes de a 239 garantir a vaga em qualquer caminho
  (`ce7b66b`, 18/08). Neles a vaga nasce pelo "Coordenador específico" da edição em bloco
  (`event_ops.py:354-362`, nome certo) ou pelo "Adicionar pessoa" em texto livre (onde nascem os
  nomes do N1). A venda virtual (`virtuais_ops.py:1257-1272`, tipo `VIRTUAL`) cria evento **sem**
  vaga de coordenador — zero eventos desse tipo no espelho.
- O Novo evento e a edição em bloco têm o campo "Coordenador específico (opcional)"
  (`ElencoBlock.tsx:219-232`) → `coordinator_talent_id` (`agenda_write.py:807` e `:965`).
- Convite: quem é escalado recebe `invite_status="pending"` e **e-mail real** por `send_async(
  send_invite_email, role)` — na tela de casting (`casting_ops.py:200` e `:216`), no "Adicionar
  pessoa" (`:442`, `:467`), no reenvio (`send_invite`, `:494-515`, síncrono) e na pré-escala da
  criação/edição (`convidar_recem_escalados`, `:518-593`, que não convida evento já passado,
  `:556-560`). O e-mail (`app/email_service.py:209-266`) diz "Função: Coordenador" (`:231-233`,
  feature 302) e leva ao portal; não cita afazeres.
- Trava de ambiente: `_emails_enabled` (`email_service.py:964-977`) respeita `MAIL_SUPPRESS_SEND`,
  que `_suppress_mail` (`app/config.py:100-118`, atribuída em `:253`) liga quando o **banco é
  local** (`localhost`, `127.0.0.1` ou sqlite) — não olha `FLASK_ENV`; `MAIL_ALLOW_LOCAL_SEND=true`
  a desliga. O `FLASK_ENV=development` do verify serve para as threads de fundo, não para o e-mail.
- Trocar a pessoa da vaga zera o convite e manda e-mail de remoção à anterior
  (`casting_ops.py:144`, `:161`). Recusar avisa o Casting no sino
  (`notificar_convite_recusado`, `portal_ops.py:438`).

### 2.3 O que o portal mostra hoje a quem coordena

- Sessão própria: `session["talent_id"]` (`app/api/portal_auth.py:27-32`), decorator
  `portal_api_login_required` (`:35-44`, 401 JSON). "Não há papéis dentro do portal"
  (`app/api/portal_figurino.py:3-7`): cada endpoint parte do talento da sessão.
- `GET /api/portal/agenda` (`app/api/portal_agenda.py:18-22` → `get_agenda`,
  `portal_ops.py:335-408`) devolve `pending_invites`, `upcoming` e `history`; cada escalação sai
  por `_role_summary` (`:268-332`) com `role_type`, `invite_status`, `has_figurino`,
  `before_event` e `em_confirmacao` (303). **Não há campo dizendo "você coordena este evento"** —
  a tela só sabe pelo texto `Função: Coordenador` (`RoleLine.tsx:14-21`).
- **"Próximos eventos" corta em `start_at >= agora`** (`portal_ops.py:370-377`): no minuto em que
  o evento começa, o card sai da Agenda (`PortalAgendaPage.tsx:143-154`) e passa ao Histórico
  (`get_historico`, `portal_ops.py:909-916`), cujo card só tem data, cachê e o link de avaliar
  (`PortalHistoricoPage.tsx:23-63`) — nem o link do figurino aparece lá. É a hora exata em que o
  coordenador estaria marcando a lista.
- Evento cancelado some do portal (`portal_ops.py:353-355`, `:913`); evento marcado "sumiu do
  Google" aparece com o aviso "em confirmação" (`:318-321`).
- A agenda é pedida em **toda** página do portal: o `PortalShell` a usa para o contador da aba
  Convites (`PortalShell.tsx:35-41`). O que entrar em `_role_summary` custa em toda navegação.
- O único endpoint que usa o papel é o do figurino:
  `GET /api/portal/events/<id>/figurino` (`portal_figurino.py:31-67`) devolve `is_coordinator`
  (`:46`, `:55`) e, para quem coordena, as fichas do elenco inteiro (`portal_ops.py:539-542`).
  Recusa com **403**, não 404, por decisão registrada do dono na 302 (`portal_figurino.py:11-14`).
- Rotas do portal: `/agenda`, `/convites`, `/historico`, `/perfil`, `/fotos-documentos`,
  `/eventos/:eventId/figurino`, `/eventos/:eventId/avaliar`, `/termos`
  (`frontend/apps/portal/src/App.tsx:46-54`). Navegação inferior fixa de quatro abas
  (`PortalShell.tsx:9-14`). O bloco recolhível do card é o `AccordionRow` de `@manto/ui`
  (`AntesDoEvento.tsx:41-73`).
- Precedente de janela de tempo no portal: avaliar em até 7 dias, editar em até 30
  (`portal_rating_ops.py:37` e `:40`).
- O Jinja do portal acabou: `app/talent_portal/routes.py` só tem `/portal/photo/<path>` (`:55`).
  Não há gêmeo Jinja a manter.

### 2.4 A tela do evento no ERP

- Abas "Resumo", "Produção", "Comercial", "Histórico" (`EventDetailPage.tsx:85-166`); a aba
  Produção empilha Casting, Figurino, Ensaio, Logística, Presente 3D e Pedido virtual
  (`:105-124`). "A aba só existe se o payload trouxe algum bloco dela" (`:77-84`): quem decide é
  o servidor.
- `serialize_event_detail` (`app/api/agenda_read.py:694-…`) monta o payload; as permissões saem
  de `_role_flags` (`:155-204`), que respeita o "Ver como" do Superadmin. Evento `ENSAIO` retorna
  cedo, sem os blocos de show (`:782-785`).
- Gates de escrita do evento, cada um no início da view (`agenda_write.py:49-103`):
  `_can_edit_event` = Casting, Figurino, Comercial, Financeiro, Superadmin (`routes.py:65`);
  `_can_casting` = Casting, Superadmin; `_can_confirm` = Comercial, Superadmin. As observações do
  evento não têm gate de papel (`agenda_write.py:403-411`).
- A faixa de pendências do Resumo (`PendenciasStrip`, `ResumoSection.tsx:427-467`) desenha chips a
  partir do payload; clicar leva à aba que resolve.
- Excluir evento: `EventRole` e `EventObservation` saem por cascade do ORM
  (`app/models.py:345`, `:354-356`); as tabelas sem cascade são limpas à mão em
  `_clear_event_side_tables` (`routes.py:263-306`), chamada por `_delete_event` (`:309-334`). Um
  evento com alguém escalado nunca é "vazio" (`pode_excluir`, `cancel_ops.py:75-92`) — só pode ser
  cancelado.

### 2.5 Onde o Superadmin configura o sistema

- API: `app/api/admin_config_read.py` e `admin_config_write.py`, com `_require_superadmin()` no
  início de cada view (`admin_config_write.py:32-35`; 403 "Sem permissão"). `PATCH
  /api/admin/settings` grava a linha única de `site_settings` (`:74-88`; modelo em
  `app/models.py:857-927`: colunas escalares mais três de texto/JSON — `google_token`,
  `pricing_config`, `calendar_sync_cache`, `:889-893` — e nenhuma lista com linha própria). O
  `admin_config_read.py` tem a sua cópia de `_require_superadmin` (`:26`).
- Telas: `/admin/configuracoes` (`AdminSettingsPage`), com uma fileira de botões para as
  subpáginas — Logs, Desempenho, Sync da agenda, Anúncio do portal, Migrar arquivos, Importar
  catálogo, Gerenciar catálogo (`AdminSettingsPage.tsx:48-70`); rotas em
  `frontend/apps/internal/src/App.tsx:151-163`; item
  "Administração" da barra lateral só para Superadmin (`lib/navigation.tsx:455-468`).
- Precedente de **lista ordenada editável pelo Superadmin**: o editor de campos dos formulários —
  criar, editar, mover (`direction`) e excluir (`app/api/formularios_admin_write.py:299-363`;
  modelo `FormFieldDefinition` com coluna `order`, `app/models.py:2086-…`). Outras listas
  ordenadas usam `sort_order`/`position` (`EducaMantoMusicalItem`, `app/models.py:1481`).
- Sino: `notificacoes_ops` tem cinco tipos, cada um com seus papéis destinatários
  (`app/notificacoes/notificacoes_ops.py:54-70`); nenhum fala de coordenador.
- Última migration: `a7c3e91f4d28` (303), `down_revision = "e5a1c7d93b20"`
  (`migrations/versions/a7c3e91f4d28_evento_sumiu_do_google.py:23-24`).

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

O espelho está fresco para este item: último `event_logs` em 30/09 23:08, último `audit_logs` em
01/10 04:54 (os dois carimbos são UTC: 20:08 e 01:54 de Brasília — ver o relógio no N4).
"Futuro" abaixo = `start_at >= '2026-10-01'`. Em todas as consultas, `COORD` abrevia o predicado
da regra 1 escrito em SQL:
`r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'`.

**N1 — Como a vaga está escrita.** 329 vagas batem com a regra 1 ("Coordenador" 328,
"COORDENADOR" 1). **Três não batem** e têm gente escalada com convite aceito: "Coordenadora"
(eventos 420 e 439, 22/08) e "Coordenar" (evento 408, 29/08) — todas passadas, nenhuma futura.
Essas três pessoas não veriam a lista. Há ainda 9 personagens (`role_type='character'`, 8 nomes
diferentes) com "(COORD <apelido>)" copiado do título do Google: são personagens sem talento, não
vagas de coordenação — a regra 2 só não as pega porque exige `extra`.

```sql
SELECT role_type, character_name, count(*) AS n, count(talent_id) AS com_talento
FROM event_roles WHERE lower(character_name) LIKE '%coord%'
GROUP BY 1,2 ORDER BY n DESC;
```

**N2 — Vagas de coordenador, passado × futuro** (eventos não cancelados).

| Quando | Vagas | Com pessoa | Sem convite | Pendente | Aceito | Recusado | Eventos | Pessoas |
|---|---|---|---|---|---|---|---|---|
| Futuro | 86 | 17 | 2 | 6 | 9 | 0 | 83 | 8 |
| Passado | 243 | 199 | 2 | 3 | 194 | 0 | 230 | 19 |

Só **17 das 86** vagas futuras têm coordenador — a escala sai em cima da hora (N4). **Zero**
recusas: o furo da regra 1 com convite recusado (seção 2.1) não tem caso hoje. As 2 vagas futuras
"sem convite" são gente escalada que a regra 1 já trata como coordenador. Das 44 vagas passadas
vazias, 6 foram **dispensadas** (`dismissed_at`, feature 108, `casting_ops.py:612-635`: a vaga
fica, sem talento, e deixa de ser pendência — evento sem coordenador de propósito); nenhuma das 69
vagas futuras vazias está dispensada. Evento assim não tem quem marque: sem chip (4.4).

```sql
SELECT CASE WHEN e.start_at >= '2026-10-01' THEN 'futuro' ELSE 'passado' END AS quando,
       count(*) AS vagas, count(r.talent_id) AS com_talento,
       count(*) FILTER (WHERE r.invite_status IS NULL AND r.talent_id IS NOT NULL) AS sem_convite,
       count(*) FILTER (WHERE r.invite_status='pending')  AS pendente,
       count(*) FILTER (WHERE r.invite_status='accepted') AS aceito,
       count(*) FILTER (WHERE r.invite_status='rejected') AS recusado,
       count(DISTINCT r.event_id) AS eventos, count(DISTINCT r.talent_id) AS pessoas
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
  AND e.cancelled_at IS NULL
GROUP BY 1;
```

**N3 — Por tipo de evento** (não cancelados; "coord." = com pelo menos um coordenador escalado).

| Tipo | Passados | com coord. | com 2+ pessoas | Futuros | com coord. |
|---|---|---|---|---|---|
| R&I | 210 | 128 | 4 | 57 | 7 |
| SHOW | 99 | 44 | 6 | 20 | 5 |
| CORP | 21 | 9 | 1 | 9 | 0 |
| VM | 5 | 4 | 0 | 5 | 3 |
| EDUCAMANTO | — | — | — | 4 | 0 |
| ENSAIO | 92 | 0 | 0 | 17 | 0 |

(Fora da tabela, por serem resíduo: 9 eventos sem tipo, 3 "GRAVAÇÃO", 1 "RI" e 1 "VT". Um dos 9
sem tipo é **futuro** — id 387, 24/12, com a vaga de coordenador vazia: é o 96º do N8, que a soma
da coluna "Futuros" sem ensaio, 95, não mostra, e cai na premissa 17.) Ensaio
nunca tem vaga de coordenador. **12 eventos passados tiveram dois ou mais coordenadores ao
mesmo tempo** (os 11 da tabela mais um sem tipo), e 2 SHOWs futuros já têm — a lista é do evento,
não de uma pessoa. Nenhum coordenador tem outro cargo no mesmo evento (zero na segunda consulta).

```sql
WITH c AS (SELECT r.event_id, count(*) AS vagas, count(r.talent_id) AS preenchidas
           FROM event_roles r
           WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
           GROUP BY 1)
SELECT coalesce(e.event_type,'(nulo)') AS tipo,
       CASE WHEN e.start_at >= '2026-10-01' THEN 'futuro' ELSE 'passado' END AS quando,
       count(*) AS eventos, count(c.event_id) AS com_vaga_coord,
       count(*) FILTER (WHERE c.preenchidas > 0) AS com_coord_escalado,
       count(*) FILTER (WHERE c.preenchidas > 1) AS com_2_ou_mais_pessoas
FROM calendar_events e LEFT JOIN c ON c.event_id = e.id
WHERE e.cancelled_at IS NULL GROUP BY 1,2 ORDER BY 2,3 DESC;

SELECT count(*) FROM event_roles r
JOIN event_roles o ON o.event_id=r.event_id AND o.talent_id=r.talent_id AND o.id<>r.id
WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
  AND r.talent_id IS NOT NULL;
```

**N4 — Quando o coordenador é escalado** (eventos de 01/06 a 30/09, 183 vagas com data de
escalação): mediana de **2,9 dias antes** do evento (quartis 1,1 e 5,0). **24 das 183 (13%) foram
escaladas depois de o evento já ter começado** — lançamento retroativo para pagar o cachê; nesses
ninguém teria a lista **durante** o evento. Ela ainda abriria depois, conforme a janela da Q4: 22
foram escaladas depois do **fim** do evento (sem lista aberta com a Q4 = A), 10 depois do fim do
dia seguinte (sem lista com a B) e só 1 mais de 7 dias depois do fim (sem lista com a C).

*Relógio:* `event_roles.assigned_at` está em **UTC**, não em hora de São Paulo — `assign_role`
grava `datetime.now(tz=tz)` com fuso (`casting_ops.py:141`) numa coluna sem fuso, e o Postgres da
produção a converte para UTC; é o mesmo carimbo do `EventLog` da escalação, que
`_serialize_logs` (`agenda_read.py:216-220`) lê como UTC. `start_at` é hora de parede de São
Paulo. A consulta desconta as 3 horas; sem o desconto (como estava) davam 2,8 dias e 27 de 183.
[não conferido em produção: o fuso da sessão do Postgres do Render; a leitura "UTC" vem do código
citado e da distribuição das horas de `assigned_at` e de `event_logs.created_at` no espelho —
quase nada entre 05h e 09h, movimento das 12h à 01h, que é o expediente deslocado 3 horas.]

```sql
WITH b AS (
  SELECT e.start_at, coalesce(e.end_at, e.start_at) AS fim,
         r.assigned_at - interval '3 hours' AS escalado_sp
  FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
  WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
    AND r.talent_id IS NOT NULL AND r.assigned_at IS NOT NULL AND e.cancelled_at IS NULL
    AND e.start_at >= '2026-06-01' AND e.start_at < '2026-10-01')
SELECT count(*) AS n,
       percentile_cont(0.5)  WITHIN GROUP (ORDER BY extract(epoch FROM (start_at - escalado_sp))/86400.0) AS mediana,
       percentile_cont(0.25) WITHIN GROUP (ORDER BY extract(epoch FROM (start_at - escalado_sp))/86400.0) AS p25,
       percentile_cont(0.75) WITHIN GROUP (ORDER BY extract(epoch FROM (start_at - escalado_sp))/86400.0) AS p75,
       count(*) FILTER (WHERE escalado_sp > start_at)                  AS depois_do_inicio,
       count(*) FILTER (WHERE escalado_sp > fim)                       AS depois_do_fim,
       count(*) FILTER (WHERE escalado_sp >= fim::date + 2)            AS depois_do_dia_seguinte,
       count(*) FILTER (WHERE escalado_sp > fim + interval '7 days')   AS mais_de_7_dias_depois
FROM b;
```

**N5 — Volume e pessoas.** Eventos com coordenador escalado por mês: junho 55 (16 pessoas), julho
26 (9), agosto 49 (12), setembro 42 (10); outubro já tem 13 (8 pessoas). Desde junho, **19
pessoas** coordenaram; **todas as 19 têm senha do portal, termo aceito e e-mail**. Nenhum talento
tem a tag `coordenador` (0 em `talents.tags`). Em 7 dias-pessoa (de 193) a mesma pessoa coordenou
dois eventos no mesmo dia — a tela precisa dizer de qual evento é a lista.

```sql
SELECT to_char(e.start_at,'YYYY-MM') AS mes, count(DISTINCT e.id) AS eventos,
       count(DISTINCT r.talent_id) AS pessoas
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
  AND r.talent_id IS NOT NULL AND e.cancelled_at IS NULL AND e.start_at >= '2026-06-01'
GROUP BY 1 ORDER BY 1;

WITH coord AS (SELECT DISTINCT r.talent_id
               FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
               WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
                 AND r.talent_id IS NOT NULL AND e.cancelled_at IS NULL
                 AND e.start_at >= '2026-06-01')
SELECT count(*) AS pessoas,
       count(*) FILTER (WHERE t.password_hash IS NOT NULL)    AS com_senha,
       count(*) FILTER (WHERE t.terms_accepted_at IS NOT NULL) AS aceitou_termos,
       count(*) FILTER (WHERE coalesce(t.email_contact,'') <> '') AS com_email,
       count(*) FILTER (WHERE t.tags ILIKE '%coordenador%')    AS com_tag
FROM coord c JOIN talents t ON t.id = c.talent_id;

SELECT n, count(*) AS dias_pessoa FROM (
  SELECT r.talent_id, e.start_at::date, count(DISTINCT e.id) AS n
  FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
  WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
    AND r.talent_id IS NOT NULL AND e.cancelled_at IS NULL AND e.start_at >= '2026-06-01'
  GROUP BY 1,2) x GROUP BY 1 ORDER BY 1;
```

**N6 — O coordenador abre o portal?** Não há registro de acesso do talento ao portal (nenhuma
tabela de sessão ou log). Dois indícios: 194 das 199 vagas passadas com pessoa têm convite
**aceito** (aceitar só existe no portal, N2), e em **126 das 183** vagas de junho a setembro (69%)
o próprio coordenador **avaliou o evento pelo portal** depois (o número é por vaga; em pessoas, 14
dos 19 coordenadores do período avaliaram pelo menos um evento). O hábito de voltar ao portal depois
do evento existe; durante o evento, não há como medir. *Recontar em produção* não acrescenta nada
aqui — o espelho é de ontem.

```sql
SELECT count(*) AS vagas, count(er.id) AS com_avaliacao_do_coordenador
FROM event_roles r JOIN calendar_events e ON e.id = r.event_id
LEFT JOIN event_ratings er ON er.event_id = e.id AND er.talent_id = r.talent_id
WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
  AND r.talent_id IS NOT NULL AND e.cancelled_at IS NULL
  AND e.start_at >= '2026-06-01' AND e.start_at < '2026-10-01';
```

**N7 — Quem é "a produção" no ERP** (usuários ativos por papel): Figurino 5, Comercial 3,
Superadmin 3, Casting 2, Ensaio 2, Revendedor EducaManto 2, Artista 3D 1. Não existe papel
"Produção" (`RoleName`, `app/constants.py:505-518`) — ver Q3.

```sql
SELECT ro.name, count(*) FROM users u
JOIN user_roles ur ON ur.user_id = u.id JOIN roles ro ON ro.id = ur.role_id
WHERE u.is_active GROUP BY 1 ORDER BY 2 DESC;
```

**N8 — Eventos que ganhariam lista no dia do deploy:** 96 eventos futuros que não são ensaio (55
em outubro), dos quais 83 têm a vaga de coordenador (N2) e 15 já têm alguém escalado (N3).

```sql
SELECT count(*) AS futuros_nao_ensaio,
       count(*) FILTER (WHERE e.start_at < '2026-11-01') AS em_outubro
FROM calendar_events e
WHERE e.cancelled_at IS NULL AND e.start_at >= '2026-10-01'
  AND coalesce(e.event_type,'') <> 'ENSAIO';
```

**N9 — Quantos eventos têm coordenador, e o que já passou** *(acrescentado pela revisão de
negócio, 02/10)*. De junho a setembro, **172 dos 192 eventos** que não são ensaio (90%) tiveram
coordenador escalado: R&I 115 de 119, SHOW 42 de 43, Visita Mágica 4 de 5 — e corporativo só 9 de
17. A lista cobre quase toda a operação; onde não há coordenador (metade dos corporativos), não há
quem marque. **187 eventos passados** (não cancelados, fora ensaio) têm coordenador escalado: é o
tamanho do que apareceria como "lista em aberto" se a lista de hoje valesse para trás (premissa
27; Q4, opção D). Desses, **10** terminaram nos 7 dias antes de 01/10 — os que ainda estariam com
a janela aberta pela Q4 = C.

```sql
WITH c AS (SELECT r.event_id, count(r.talent_id) AS p FROM event_roles r
           WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
           GROUP BY 1)
SELECT coalesce(e.event_type,'(nulo)') AS tipo, count(*) AS eventos,
       count(*) FILTER (WHERE c.p > 0) AS com_coord
FROM calendar_events e LEFT JOIN c ON c.event_id = e.id
WHERE e.cancelled_at IS NULL AND e.start_at >= '2026-06-01' AND e.start_at < '2026-10-01'
  AND coalesce(e.event_type,'') <> 'ENSAIO'
GROUP BY 1 ORDER BY 2 DESC;

WITH c AS (SELECT r.event_id, count(r.talent_id) AS p FROM event_roles r
           WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
           GROUP BY 1)
SELECT count(*) FILTER (WHERE e.start_at < '2026-10-01') AS passados_com_coord,
       count(*) FILTER (WHERE e.start_at < '2026-10-01'
         AND coalesce(e.end_at, e.start_at) >= timestamp '2026-10-01' - interval '7 days')
         AS nos_ultimos_7_dias
FROM calendar_events e JOIN c ON c.event_id = e.id
WHERE e.cancelled_at IS NULL AND c.p > 0 AND coalesce(e.event_type,'') <> 'ENSAIO';
```

## 4. Desenho proposto

Três peças: (1) a **lista padrão**, editada pelo Superadmin numa tela nova de Administração; (2) a
**lista do evento**, que nasce igual à padrão e a produção pode personalizar; (3) a **página do
coordenador no portal**, onde ele marca e desmarca. O desenho abaixo já assume as respostas
recomendadas da seção 7; onde uma resposta diferente muda o desenho, está dito.

### 4.1 Dados (uma migration, duas tabelas)

```
checklist_default_items              -- a lista padrão (uma linha por afazer)
  id            PK
  text          varchar(300) NOT NULL
  event_types   text NULL            -- JSON ["SHOW","R&I"]; NULL = todos os tipos (só com Q1 = B)
  sort_order    integer NOT NULL DEFAULT 0
  created_at, updated_at

event_checklist_items                -- a lista de UM evento (cópia + personalização + marcação)
  id                  PK
  event_id            FK calendar_events.id ON DELETE CASCADE, NOT NULL, índice
  default_item_id     FK checklist_default_items.id ON DELETE SET NULL, NULL
  text                varchar(300) NOT NULL     -- o texto como estava quando foi copiado/escrito
  sort_order          integer NOT NULL
  removed_at          timestamp NULL            -- a produção tirou este item DESTE evento
  done_at             timestamp NULL            -- hora de parede de São Paulo (now_sp)
  done_by_talent_id   FK talents.id ON DELETE SET NULL, NULL
  done_by_name        varchar(160) NULL         -- nome artístico de quem marcou, na hora
  created_by_user_id  FK users.id NULL          -- quem acrescentou; NULL = veio da padrão
  created_at
  UNIQUE (event_id, default_item_id) WHERE default_item_id IS NOT NULL
```

**Regra central: o evento só ganha linhas quando alguém escreve nele.** Evento sem nenhuma linha
em `event_checklist_items` **segue a lista padrão ao vivo** — o que o dono escrever hoje vale
amanhã para os 96 eventos futuros (N8), sem script. A lista é copiada para o evento (todas as
linhas da padrão que valem para o tipo dele) na primeira escrita: a produção clica "Personalizar
para este evento", ou o coordenador marca o primeiro item. Daí em diante o evento tem a sua lista
e mudanças na padrão não o alcançam (Q2 = A).

*(Revisão de negócio, 02/10 — premissa 27.)* **"Ao vivo" só vale enquanto a janela do evento está
aberta** (Q4). Evento sem linha nenhuma cuja janela já fechou **não** recebe a padrão de hoje: a
leitura devolve lista vazia (`total: 0`, um indicador "sem lista" no bloco) e o painel diz "Este
evento não teve lista do coordenador". Como estava, a regra projetava a lista escrita hoje sobre
todo evento antigo — 187 eventos passados com coordenador (N9) ganhariam o chip "Coordenação
0/12" na faixa de pendências, que não filtra evento passado (`calcularPendencias`,
`ResumoSection.tsx:307`), sem ninguém poder marcar. Com a Q4 = D (sem prazo) a janela não fecha, e
o corte passa a ser uma data: só eventos do dia do deploy em diante.

Por que assim, e não copiar na criação do evento: hoje cinco pontos do código criam evento — o
sync do Google (`routes.py:2231`), o Novo evento (`routes.py:3324`), o ensaio pelo Jinja e pela API
(`routes.py:2567`, `event_ops.py:1649`) e a venda virtual (`app/marketing/virtuais_ops.py:1257`).
(2b e 3b **não** acrescentam um sexto: o lançamento EducaManto e o `POST
/api/events/<id>/dias-adicionais` entram pelo mesmo `_create_event_core`, `routes.py:3688`, que
chama o `_create_event_row` do Novo evento.) Pendurar a cópia em todos é o tipo de regra que um
caminho novo esquece. E a feature sobe com a padrão vazia:
copiar "vazio" para todo evento criado até o dono escrever deixaria esses eventos sem lista para
sempre.

`removed_at` em vez de apagar: se a produção tira um item da padrão **deste** evento, a linha fica
(escondida), para a cópia não o trazer de volta e para "lista personalizada e vazia" ser diferente
de "lista nunca copiada".

Duas pontas que o esquema acima deixa soltas (achadas na conferência de 02/10; decisão técnica do
`/speckit-plan`, não do dono):

- **`created_by_user_id` e a exclusão de usuário.** `delete_user` (`app/admin/user_ops.py:417-443`,
  chamado por `DELETE /api/admin/users/<id>`, `admin_users_write.py:255-271`) limpa à mão só
  algumas tabelas e dá `db.session.delete(user)`; o endpoint não captura erro de integridade. FK
  nova para `users` sem `ON DELETE` faria a exclusão de quem personalizou uma lista responder 500.
  A FK nasce `ON DELETE SET NULL` (como `form_responses.closed_by_id`, `models.py:2019-2021`) — e
  aí "NULL = veio da padrão" deixa de ser verdade para o item de quem foi excluído, do mesmo jeito
  que `default_item_id` vira nulo quando o item da padrão é apagado. A `origem` (`"padrao"` ou
  `"evento"`, 4.3) precisa de coluna própria, gravada na criação da linha.
- **"Personalizar" com zero linhas a copiar** (padrão vazia, ou — com Q1 = B — nenhum afazer vale
  para o tipo do evento): o evento continua sem linha nenhuma e, pela regra central, segue
  "seguindo a padrão ao vivo". `personalizada: false` nesse caso é o comportamento esperado, não
  defeito — o verify deve ter esse cenário.

### 4.2 Backend

- **Núcleo novo `app/calendar/checklist_ops.py`** (puro, sem `flask.request`): leitura da lista do
  evento (copiada ou ao vivo), `garantir_copia(event)` (idempotente; trava a linha do evento com
  `SELECT … FOR UPDATE` e conta com o índice único para dois coordenadores marcando ao mesmo
  tempo), personalização (acrescentar, editar texto, tirar, voltar à padrão), marcação
  (`marcar(event, talent, item, done)` — grava estado, não alterna; repetir não muda nada),
  janela (`janela_aberta(event)`), resumo em lote para a agenda do portal, e o CRUD da padrão.
- **Quem é coordenador: só `portal_ops.is_event_coordinator`** (regra 1). Para a agenda inteira,
  a comparação em linha de `events_with_visible_figurino` (`portal_ops.py:139-145`) vira uma função
  compartilhada com `is_event_coordinator` — hoje são duas cópias; com a lista seriam três. As
  regras 2 a 5 não são tocadas (seção 8, premissa 2).
- **Portal** — módulo novo `app/api/portal_checklist.py`, importado em `app/api/__init__.py`.
  `_role_summary` (`portal_ops.py:268-332`) ganha a chave `checklist`, calculada fora e passada
  pronta, como `has_figurino` e `before_event` (`:397-402`).
- **ERP, evento** — módulo novo `app/api/checklist_write.py` (cinco endpoints), reusando os gates
  de `agenda_write.py:49-103` e `_event_detail_json` (`:106-109`); `serialize_event_detail`
  (`agenda_read.py:694`) ganha o bloco `coordenacao`, depois do retorno cedo de ENSAIO (`:782-785`).
- **ERP, lista padrão** — em `admin_config_read.py` / `admin_config_write.py`, com o
  `_require_superadmin()` que já existe (`admin_config_write.py:32-35`), no molde do editor de
  campos dos formulários (`formularios_admin_write.py:299-363`: criar, editar, mover, excluir).
- **Excluir evento**: a relação nova em `CalendarEvent` nasce com `cascade="all, delete-orphan"`
  (como `observations`, `models.py:354-356`) e a FK com `ON DELETE CASCADE` — `_delete_event`
  (`routes.py:309`) não precisa de linha nova em `_clear_event_side_tables`. A lista **não** entra
  em `pode_excluir` nem na regra de "evento não vazio" da 303 (`preso_ao_evento`,
  `sumico_ops.py:175-204`). Consequência conferida nas duas funções: lista com **marcação** nunca
  é apagada pelo sync — quem marca é coordenador escalado, e vaga com talento já prende o evento
  nas duas regras (`cancel_ops.py:88-91`; `sumico_ops.py:184-201`, que só desconta o técnico de
  som automático). O que pode sumir junto com um evento vazio é só a **personalização** feita
  pela produção num evento sem venda, comprovante, contrato, escala nem grupo. O `ON DELETE
  CASCADE` no banco não é enfeite: os verifies limpam evento por `delete()` em massa
  (`verify_302.py:339-357`), que não dispara o cascade do ORM, e as FKs antigas de
  `calendar_events` são `NO ACTION`.
- **Histórico do evento**: cada ação da produção (personalizou, acrescentou, tirou, voltou à
  padrão) grava um `EventLog`, como as ações de casting (`casting_ops.py:458-464`). Marcação do
  coordenador **não** gera `EventLog` — o item já guarda quem e quando. **Dois relógios, de
  propósito**: `done_at` é hora de parede de São Paulo (`now_sp()`, premissa 9), mas o
  `created_at` do `EventLog` fica **sem valor explícito** — vale o default UTC do modelo, como a
  303 faz e registra (`sumico_ops.py:239`, `:305`, `:775`) —, ou sai com fuso, como o casting
  (`datetime.now(tz=tz)`), porque `_serialize_logs` (`agenda_read.py:216-220`) lê a coluna como
  UTC e converte. `EventLog` gravado com `now_sp()` apareceria no Histórico 3 horas mais cedo (é
  o que acontece hoje com as linhas de `cancel_ops.py:229`, `:246` e `:326`, que usam o relógio
  sem fuso — lido no código, sem linha da 224 no espelho para observar; não é deste item, interessa
  ao 1b/1c/2a).
- **Nenhum e-mail, nenhum aviso no sino** (Q6 = A). O convite do coordenador não muda.

*Acrescentado pela crítica de completude (02/10) — o que o backend acima ainda não dizia:*

- **Uma trava só para toda escrita na lista do evento.** Não é só `garantir_copia`: marcar,
  acrescentar, corrigir, tirar e voltar à padrão pegam o mesmo `FOR UPDATE` na linha do evento
  **antes** de ler o estado. Sem isso os dois 409 (`item_ja_marcado`, `lista_com_marcacao`) são
  conferir-e-depois-gravar: a produção tira o item no instante em que o coordenador o marca, e a
  marca fica num item escondido.
- **O molde vizinho manda e-mail — não copiar essa parte.** `save_logistics`
  (`event_ops.py:154`), o gêmeo de permissão da Q3 = C, termina em `notify_accepted_roles`
  (`event_ops.py:60-75`): grava `EventRole.change_description` ("Este evento teve uma alteração"
  no card do portal) e dispara `send_event_changed_email`. A personalização da lista **não** chama
  nada disso (premissa 22) — o cenário 28 tem de cobrir as cinco escritas do ERP, não só a
  marcação.
- **Nenhuma escrita no Google**: a lista não entra na descrição do evento no Google Agenda e
  `checklist_ops` não importa `app/calendar/service.py`. Não há trava de ambiente nova a criar
  (constituição XIV) porque não há escrita externa nova.
- **Lista padrão deixa rastro no `AuditLog`.** O precedente da tela de Administração grava
  `audit("edit", "settings", …)` (`app/admin/config_ops.py:134`, helper em `app/utils.py:46`); o
  molde do editor de formulários não grava nada. Criar, corrigir, mover e excluir afazer da padrão
  chamam `audit(...)` — é o único registro de "quem apagou o afazer" (o `EventLog` é por evento e
  a padrão não tem evento). Aparece em Administração → Logs.
- **O `EventLog` da personalização só é lido pelo Superadmin**: `logs` só entra no payload com
  `flags["is_superadmin"]` (`agenda_read.py:777-778`). Para os outros papéis, "quem acrescentou"
  não aparece em lugar nenhum — aceito; o painel mostra a `origem` do item, não o autor.
- **Venda virtual** (`VIRTUAL`): o evento passa pelo caminho comum de `serialize_event_detail`
  (o bloco próprio dele é só um acréscimo, `agenda_read.py:878`) e nunca tem vaga de coordenador
  (2.2). Sem tratamento, todo pedido virtual ganharia o painel dizendo "Nenhum coordenador
  escalado". O bloco `coordenacao` fica **ausente** em `VIRTUAL`, como em `ENSAIO`, e os cinco
  endpoints do evento respondem 409 nos dois tipos (premissa 30).
- **Evento sem data**: `start_at` é anulável no modelo (`models.py:264`); zero casos no espelho
  (553 eventos, nenhum sem início nem sem fim). `janela_aberta` devolve fechado e a leitura não
  estoura.
- **`default_item_id` depois da cópia** *(retomado em 02/10)*. Dois celulares com a página aberta
  na lista "ao vivo" (`item_id: null`): A marca e o evento é copiado; B marca outro item ainda
  pelo `default_item_id`. O `marcar` resolve `default_item_id` para a linha copiada daquele
  evento (o índice único garante uma só) e só responde 404 se ela foi tirada (`removed_at`) ou
  se o afazer não vale mais para o evento. Item acrescentado pela produção só se marca por
  `item_id`. Sem isso, o segundo coordenador recebe "Lista não encontrada" no meio do evento.
- **Depois do prazo, a lista congela também para a produção** *(retomado em 02/10; premissa
  31)*. As cinco escritas do ERP respondem **409** `janela_encerrada` quando a janela do evento
  fechou, como a marcação. Sem isso a produção personalizaria um evento passado sem lista — a
  linha nasce, o evento deixa de ser "sem lista" e ganha o chip "Coordenação 0/N" que ninguém
  resolve, o que a premissa 27 proíbe.
- **O lote da agenda, por dentro** *(retomado em 02/10)*. `past` em `get_agenda` não tem limite
  (`portal_ops.py:379-386`: todo o histórico do talento) e o comentário de `:390-392` já explica
  por que o histórico ficou fora de `_antes_do_evento`. O lote da lista só olha os eventos
  coordenados **com a janela aberta** (os outros saem `null` sem consulta): uma consulta agrupada
  por `event_id` nas linhas copiadas e uma na padrão, em vez de carregar itens. Se usar
  `selectinload` na relação nova, é função, não constante de módulo — o motivo está em
  `_com_evento` (`portal_ops.py:168-180`).
- **Cancelamento não se desfaz**: `cancel_ops.py` não tem "reativar" (`:65-344`); a lista do
  evento cancelado, congelada (1c-Q7 = A, abaixo), fica assim para sempre, e o elenco continua nele
  (`cancelar_evento`, `:264-265`) — é por isso que o painel e o chip precisam saber do
  cancelamento (4.4). _(13/10, quarta rodada — 1c-Q10.)_ O elenco continua **até o Casting
  tirá-lo**: o cancelamento passa a pedir ao Casting que tire os escalados da escala e os avise
  pelo WhatsApp, e tirar da escala no cancelado continua possível. Tirar o coordenador não mexe
  na lista: quem marcou fica em `done_by_talent_id` e `done_by_name` (gravados na hora da
  marcação, acima), não na vaga — a lista congelada segue dizendo quem marcou o quê.
  _(Segunda rodada de 06/10.)_ No portal as respostas à 1c confirmam o desenho: o cancelado não
  aparece para o talento (1c-Q4) — a lista dele sai da seção "Listas do coordenador" porque
  `get_agenda` e `get_historico` já tiram o cancelado (`portal_ops.py:355`, `:913`), e a página
  responde 404 pela regra de 4.3. ~~**No ERP, o congelamento não foi decidido por resposta
  nenhuma**: segue a **1c-Q7, aberta** ("a tela do evento cancelado fica só para consulta?"),
  que cita esta lista pelo nome. Com a A (recomendada lá) ou a C, a regra geral da tela já
  congela a lista e o 409 `cancelado` daqui coincide com o dela; com a B, cada item decide se
  trava, e este plano fica com a trava da premissa 31 como regra própria, que o dono pode
  contestar. O texto principal abaixo é o de lista congelada.~~ _(13/10)_ **No ERP, a lista
  congela — decidido pela 1c-Q7 = A**: "dados de venda ainda devam poder ser editados […], mas
  de resto melhor não dar para mexer." A lista não é dado de venda: personalizar, acrescentar,
  corrigir, tirar e voltar à padrão respondem 409 no cancelado. É a trava geral da 1c; os cinco
  endpoints novos daqui entram na lista de escritas que ela cobre, com o mesmo envelope e o
  mesmo motivo (o código `cancelado` daqui é o dela, não um segundo texto). Só leitura, ela se lê na tela do
  evento, que a 1c deixa abrir pela página de Cancelamentos, pelo card "Cancelamentos do
  período", por link direto e pelo sino (1c, premissas 28 e 32). E o cancelado recusa escalar ou
  convidar (1c-Q5 = B): ninguém novo vira coordenador dele, então ninguém ganha acesso à lista.
  O e-mail que avisa o coordenador escalado é o do cancelamento (1b-Q11 = B, da 1b), não um
  deste item.

### 4.3 Contratos

**Portal** (sessão de talento; `@portal_api_login_required` → 401 sem sessão).

`GET /api/portal/agenda` — cada escalação de `pending_invites`, `upcoming` e `history` ganha:

```
"checklist": { "total": 12, "done": 7, "open": true } | null
```

`null` quando o talento não coordena o evento, quando a lista não tem item nenhum, ou quando a
janela fechou. No TypeScript nasce `checklist?: {...} | null`: ausente (servidor velho) = a tela
se comporta como hoje. **Segundo consumidor do mesmo serializador**: `GET /api/portal/historico`
(`get_historico`, `portal_ops.py:925`) também monta cada linha por `_role_summary`, e o tipo dele
(`PortalHistoricoItem`, `lib/portalHistorico.ts:6`) estende `PortalRole` — a chave `checklist`
sai lá também, sempre `null` (o Histórico não calcula a lista nem ganha link; seção 4.5).

`GET /api/portal/events/<event_id>/checklist` → 200

```
{
  "event": { "id": 1300, "title": "…", "start_at": "…", "end_at": "…", "location": "…" },
  "open": true,                       // dentro da janela: pode marcar e desmarcar
  "closes_at": "2026-10-25T23:00:00", // null com Q4 = D
  "total": 12, "done": 7,
  "items": [
    { "item_id": 881, "default_item_id": 12, "text": "…", "done": true,
      "done_at": "2026-10-18T14:02:11", "done_by_name": "…", "done_by_me": true },
    { "item_id": null, "default_item_id": 13, "text": "…", "done": false,
      "done_at": null, "done_by_name": null, "done_by_me": false }
  ]
}
```

`item_id` nulo = evento ainda seguindo a padrão ao vivo. Quem pode: o talento da sessão que é
coordenador do evento pela regra 1, com a vaga não recusada. **Quem não pode recebe 404** ("Lista
não encontrada.") — evento inexistente, cancelado, talento em outro cargo ou de outro evento: a
mesma resposta, para não confirmar que o evento existe (Princípio XIII). A exceção do 403 da ficha
de figurino (`portal_figurino.py:11-14`) não é herdada.

`POST /api/portal/events/<event_id>/checklist/marcar` — corpo `{"item_id": 881, "done": true}`
ou `{"default_item_id": 13, "done": true}` → 200 com o mesmo corpo do GET. Mesma regra de 404
(inclui item que não é deste evento ou foi tirado dele); **409** com `codigo: "janela_encerrada"`
fora da janela; 400 para corpo inválido. O código vai **dentro do envelope** de `json_error`
(`app/api_utils.py:16-43`: `{"error": {"message": "…", "codigo": "…"}}`) e a chave é `codigo`, em
português, como a 303 já faz (`agenda_write.py:543`, `:582`, `:616`); o cliente o lê em
`ApiRequestError.details`. Vale igual para os dois 409 do ERP abaixo (`item_ja_marcado`,
`lista_com_marcacao`).

**ERP, evento** (sessão de staff; `@api_login_required`).

`GET /api/events/<id>` (e toda escrita que devolve o evento) ganha, fora de ENSAIO:

```
"coordenacao": {
  "personalizada": true,            // false = seguindo a lista padrão ao vivo
  "total": 12, "feitos": 7,
  "itens": [ { "item_id": 881, "default_item_id": 12, "texto": "…",
               "origem": "padrao" | "evento",
               "feito": true, "feito_em": "…", "feito_por": "…" } ]
}
```

e `flags.can_edit_checklist` (em `_role_flags`, `agenda_read.py:155-204`, para respeitar o "Ver
como"). **Todo papel que abre o evento lê** o bloco (não é dado financeiro nem pessoal — como a
logística, `agenda_read.py:763-768`). `coordenacao?` nasce opcional no TypeScript; ausente = o
painel não é desenhado. Com Q3 = C a flag nova seria idêntica a `flags.can_edit_event`, que já
existe (`agenda_read.py:186-192`) e é a que a Logística lê (`LogisticaSection.tsx:19` e `:375`):
reusar em vez de criar a gêmea — `can_edit_checklist` só nasce se a Q3 for A, B, D ou E. `flags`
é `Record<string, boolean>` (`lib/agenda.ts:368`): flag nova não muda tipo.

| Endpoint | Faz | Quem pode (Q3 = C) | Quem não pode |
|---|---|---|---|
| `POST /api/events/<id>/checklist/personalizar` | copia a padrão para o evento (idempotente) | `_can_edit_event` | 403 "Sem permissão" |
| `POST /api/events/<id>/checklist/itens` `{texto}` | acrescenta item só deste evento (copia antes, se preciso) | idem | 403 |
| `PATCH /api/checklist-itens/<item_id>` `{texto}` | corrige o texto | idem | 403 |
| `DELETE /api/checklist-itens/<item_id>` | tira o item deste evento (`removed_at`) | idem | 403 |
| `DELETE /api/events/<id>/checklist` | volta a seguir a lista padrão | idem | 403 |

Todos devolvem o evento serializado (`_event_detail_json`). 404 para evento ou item inexistente;
400 para texto vazio ou maior que 300 caracteres; **409** `item_ja_marcado` ao editar ou tirar item
que o coordenador já marcou; **409** `lista_com_marcacao` ao voltar à padrão com algum item
marcado; **409** em evento cancelado (~~segue a 1c-Q7, aberta~~ _(13/10)_ a trava geral da 1c,
1c-Q7 = A — ver 4.2 e premissa 31).

*Acrescentado pela crítica de completude (02/10):*

- **Chaves que o desenho pede e o bloco `coordenacao` acima não traz.** O painel e o chip (4.4)
  precisam saber, pelo servidor, cinco chaves que hoje não estão no contrato:
  `"tem_coordenador": bool` (regra 1, para o estado "Nenhum coordenador escalado" e para o chip),
  `"aberta": bool` e `"fecha_em": "…" | null` (a janela da Q4, para esconder os botões e o chip
  depois do prazo), `"sem_lista": bool` (evento passado sem lista, premissa 27) e
  `"somente_leitura": bool` (`aberta` falso **ou** evento cancelado — `_role_flags` não olha o
  evento, `agenda_read.py:155-204`, e `can_edit_event` continua verdadeiro num evento
  cancelado). Todas opcionais no TypeScript; ausente = o painel se comporta como "aberta".
- **Mais um 409 nas cinco escritas do ERP**: `janela_encerrada` (premissa 31), o mesmo `codigo`
  da marcação. O de evento cancelado ganha `codigo: "cancelado"`, o valor que a 303 já usa para o
  mesmo caso (`CODIGO_CANCELADO`, `sumico_ops.py:641`; `EventHeader.tsx:258` o lê) — a tela
  distingue os dois sem ler a frase.
- **Portal, `default_item_id` depois da cópia**: aceito e resolvido para a linha copiada (4.2);
  404 só se ela foi tirada.
- **ENSAIO e VIRTUAL** (premissa 30): bloco `coordenacao` ausente; as cinco escritas do ERP
  respondem 409 `codigo: "sem_lista"`; no portal, GET e POST da lista respondem 404 e a agenda
  traz `checklist: null`, mesmo que alguém tenha sido escalado numa vaga "Coordenador" num ensaio.

**ERP, lista padrão** (só Superadmin; os demais 403 "Sem permissão").

| Endpoint | Corpo / resposta |
|---|---|
| `GET /api/admin/checklist-padrao` | `{ "itens": [ { "id", "texto", "tipos": null \| ["SHOW"], "ordem" } ], "tipos_disponiveis": ["R&I","SHOW","CORP","VM","EDUCAMANTO"] }` |
| `POST /api/admin/checklist-padrao/itens` | `{ "texto", "tipos"? }` → 201 com o item |
| `PATCH /api/admin/checklist-padrao/itens/<id>` | `{ "texto"?, "tipos"? }` → item |
| `POST /api/admin/checklist-padrao/itens/<id>/mover` | `{ "direction": "up" \| "down" }` → lista |
| `DELETE /api/admin/checklist-padrao/itens/<id>` | 204 (as cópias já feitas em eventos ficam, com `default_item_id` nulo) |

Com Q1 = A a chave `tipos` e `tipos_disponiveis` não existem; com Q1 = C viram um parâmetro
`?tipo=` e cinco listas.

### 4.4 Frontend interno

- **Tela nova `/admin/lista-do-coordenador`** (`AdminChecklistCoordenadorPage`): a lista em
  ordem, cada linha com o texto, (Q1 = B) os tipos em que vale, setas de subir/descer, editar e
  excluir; um campo no fim para acrescentar. Estado vazio com o texto que explica o efeito: "Nenhum
  afazer cadastrado — o coordenador ainda não vê lista nenhuma no portal". Entra como mais um botão
  na fileira de `AdminSettingsPage.tsx:48-70`; o item "Administração" da barra lateral já fica
  ativo em qualquer `/admin/*` fora das exceções (`navigation.tsx:460-466`).
- **Painel novo "Lista do coordenador"** (`CoordenacaoSection`) na aba Produção do evento, ao lado
  da Logística (`EventDetailPage.tsx:105-124`): os itens com ✓, quem marcou e quando; o progresso
  ("7 de 12"); para quem tem `can_edit_checklist`, "Personalizar para este evento" → acrescentar,
  corrigir e tirar itens, e "Voltar à lista padrão". Com a padrão vazia e nada personalizado, o
  painel diz isso e aponta a tela de Administração (para o Superadmin) em vez de sumir. *(Revisão
  de negócio, 02/10.)* Dois estados a mais, ditos por extenso no painel: **"Nenhum coordenador
  escalado neste evento"** quando a regra 1 não acha ninguém (é o que denuncia a vaga escrita
  "Coordenar" ou outro nome que a Q7 deixe de fora — hoje nada avisa a produção), e **"Este evento
  não teve lista do coordenador"** para evento passado sem lista (premissa 27).
- **Chip "Coordenação 7/12"** na faixa de pendências do Resumo (`calcularPendencias`,
  `ResumoSection.tsx:307`), só quando a lista tem item e há coordenador escalado; verde quando
  tudo foi marcado; clique leva à aba Produção. "Há coordenador escalado" tem de **vir do
  servidor**, calculado pela regra 1 (uma chave a mais no bloco `coordenacao` — o contrato de 4.3
  ainda não a traz): `calcularPendencias` deriva tudo de `data.elenco` (`:309-310`), e comparar
  `character_name` ali seria a 6ª regra, agora em TypeScript.
- Erro de cada mutação aparece na tela (Princípio V) — nada de falha silenciosa.

*Acrescentado pela crítica de completude (02/10):*

- **Evento cancelado**: a faixa de pendências é desenhada em qualquer evento
  (`EventDetailPage.tsx:92`, sem condição) e nenhum painel da aba Produção olha `cancelled_at`
  hoje — só o cabeçalho (`EventHeader.tsx:229`). Sem cuidado, um evento futuro cancelado com
  coordenador (o elenco fica, 4.2) mostraria "Coordenação 0/12" e os botões de personalizar, que
  responderiam 409. O chip só aparece com `somente_leitura` falso; o painel esconde os botões
  quando `somente_leitura` é verdadeiro e diz por quê ("Evento cancelado" ou "O prazo de marcar
  terminou em …"). O mesmo vale para a janela fechada. _(13/10, quarta rodada — 1c-Q10.)_ Depois
  que o Casting tira o elenco do cancelado, `tem_coordenador` vira falso; no cancelado o estado
  "Evento cancelado" vem **antes** de "Nenhum coordenador escalado": o painel mostra a lista
  congelada, com quem marcou, e não o estado vazio.
- **Tela velha**: a produção tira um item que o coordenador acabou de marcar → 409
  `item_ja_marcado`. O hook recarrega o evento no 409 de estado (`item_ja_marcado`,
  `lista_com_marcacao`, `janela_encerrada`, `cancelado`) e a mensagem diz o que mudou — o molde é
  `useDevolverAoGoogle` (`lib/eventOps.ts:221-229`, "a tela está velha — recarrega o evento").
- **Movimento** (Princípio XI): item que entra, sai ou muda de estado no painel e na tela de
  Administração anima pelo Framer Motion, respeitando `useReducedMotion()`.

### 4.5 Portal

- **Página nova `/eventos/:eventId/coordenacao`** (`PortalCoordenacaoPage`), no molde da página do
  figurino (`PortalFigurinoPage.tsx`): nome, dia e horário do evento no topo (N5: há quem coordene
  dois eventos no mesmo dia), o progresso, e a lista com uma caixa por item — alvo de toque de
  44 px, texto de 14 px ou mais. Marcar é otimista com volta atrás e mensagem se o servidor
  recusar (o molde é o `ackError` de `PortalAgendaPage.tsx:15-17`). Item marcado mostra "feito por
  <nome> às 14:02" (com dois coordenadores, é assim que um sabe o que o outro já fez). Janela
  fechada: a lista aparece só para leitura, com a frase que explica. Lista vazia: "A produção
  ainda não cadastrou a lista deste evento".
- **Seção nova "Listas do coordenador" no topo da Agenda** (`PortalAgendaPage.tsx`, acima de
  "Próximos eventos"), só para quem tem pelo menos uma lista aberta: uma linha por evento — nome,
  quando, "7 de 12" — levando à página. Ela junta as escalações de `upcoming` **e** de `history`
  que vierem com `checklist.open`, porque o card sai de "Próximos eventos" no minuto em que o
  evento começa (seção 2.3) e é aí que a lista mais importa. `history` continua vindo no payload
  da agenda de propósito (`PortalAgendaPage.tsx:136-142`).
- O card de "Próximos eventos" e o do Histórico **não** ganham um segundo link para o mesmo
  destino (a lição está em `PortalAgendaPage.tsx:24-26`).
- Tudo conferido em viewport de celular (375 px), tema claro e escuro.

*Acrescentado pela crítica de completude (02/10):*

- **Erro de carregamento não é "não é seu"**: o molde copiado mostra "Você não está escalado neste
  evento" para **qualquer** erro da consulta (`PortalFigurinoPage.tsx:39-43`), inclusive queda de
  rede no meio da festa. A página nova separa: 404 → "Lista não encontrada"; outro erro →
  `ErroDeCarregamento` com "tentar de novo", como a Agenda (`PortalAgendaPage.tsx:120-129`).
- **404 ao marcar**: pode ser item tirado pela produção ou acesso perdido (a vaga foi trocada). A
  tela relê o GET: se ele responde 200, diz "Este afazer foi tirado da lista pela produção" e
  mostra a lista nova; se responde 404, a mensagem de "não encontrada".
- **Depois de marcar**, a mutação atualiza a página com o corpo devolvido e invalida a agenda
  (`AGENDA_KEY`, `lib/portalAgenda.ts:4`), senão o "7 de 12" da seção fica velho até o próximo
  carregamento.
- **Uma linha por evento na seção**: `checklist` sai por escalação, e um talento com duas vagas no
  mesmo evento (24 pares no espelho, nenhum hoje com coordenador, N3) traria o evento duas vezes.
  A seção agrupa por `event_id`.
- **Horas**: `done_at` e `closes_at` saem sem fuso, como `start_at`, e a tela formata pelo
  `lib/format.ts` do portal (`:7-10` explica por quê); nunca `toISOString`.
- **Movimento** (Princípio XI): marcar e desmarcar animam com Framer Motion respeitando
  `useReducedMotion()` (precedente no portal: `PortalRatePage.tsx:3` e `:152`); a caixa e o texto
  do item formam um só `<label>` com 44 px de altura — o toque no texto também marca.

### 4.6 Docs

`docs/01` (as duas tabelas, os endpoints, a linha na tabela de RBAC do §4.3 e a regra "a lista
só é copiada na primeira escrita"); `docs/02` (página do portal, seção da Agenda, tela de
Administração, painel e chip do evento); `docs/03` (entrada da feature); `docs/04` (o coordenador:
`is_event_coordinator` como fonte única para permissão); `docs/05` (dívida nova: as regras 2 a 5
de "quem é coordenador" continuam diferentes entre si; vaga escrita "Coordenar" não é reconhecida).

*(Crítica de completude, 02/10.)* O que a lista acima não cobria: `docs/04` registra a invariante
"a lista congela com o prazo e com o cancelamento, para o coordenador e para a produção"
(premissas 27 e 31) e que ensaio e pedido virtual não têm lista (premissa 30); `docs/02` descreve
os estados do painel (somente leitura, cancelado, sem coordenador, sem lista) e os da página do
portal (não encontrada × erro de rede); `docs/03` registra que o rollback é só de código (seção
10); `docs/05` ganha uma dívida achada aqui e **não corrigida** por este item — a ficha de figurino
do portal diz "Você não está escalado neste evento" para qualquer erro, inclusive queda de rede
(`PortalFigurinoPage.tsx:39-43`).

### 4.7 O que NÃO fazer, e por quê

- **Não criar a 6ª regra de coordenador**, nem papel "Coordenador" de usuário, nem permissão nova
  no portal. Tudo passa por `is_event_coordinator`.
- **Não copiar a lista na criação do evento** (4.1) e **não guardar a lista como JSON** em
  `site_settings` ou em `calendar_events`: dois coordenadores marcando ao mesmo tempo se
  sobrescreveriam, e "quem marcou, quando" por item viraria texto solto.
- **Não mexer no corte de "Próximos eventos"** (`start_at >= agora`): mudar quando o evento sai
  da Agenda vale para todo o elenco e é outra decisão. A seção nova resolve só o que este item
  precisa.
- **Não mandar e-mail nem notificação ao coordenador**, e não mudar o texto do convite.
- **Não condicionar nada à lista**: cachê, avaliação e fechamento do evento seguem iguais com a
  lista incompleta (premissa 26).
- **Não deixar a produção marcar pelo coordenador** (premissa 5): a marca significa "o coordenador
  disse que fez".
- **Não tocar em `app/calendar/routes.py`** nem em `sumico_ops.py`: a exclusão sai por cascade e a
  lista não muda a regra de "evento não vazio".

## 5. Arquivos a tocar

**Backend**

- `migrations/versions/<rev>_checklist_do_coordenador.py` — **novo**, escrito à mão: as duas
  tabelas, o índice de `event_id` e o índice único parcial. `down_revision` = a cabeça do dia
  (hoje `a7c3e91f4d28`; ver seção 9).
- `app/models.py` — `ChecklistDefaultItem`, `EventChecklistItem` e a relação `checklist_items` em
  `CalendarEvent` (cascade), com o índice parcial declarado no modelo como a 303 fez
  (`models.py:244-250`).
- `app/calendar/checklist_ops.py` — **novo**: o núcleo inteiro (4.2).
- `app/talent_portal/portal_ops.py` — função compartilhada da regra 1 (hoje em dois lugares,
  `:139-145` e `:484-491`), o ajuste da premissa 3 (convite recusado) e o da Q7 (com a resposta
  B, "Coordenadora"), a chave `checklist` em `_role_summary` e o cálculo em lote em `get_agenda`.
- `app/api/portal_checklist.py` — **novo**: os dois endpoints do portal.
- `app/api/checklist_write.py` — **novo**: os cinco endpoints de personalização do evento.
- `app/api/admin_config_read.py`, `app/api/admin_config_write.py` — os cinco endpoints da lista
  padrão.
- `app/api/agenda_read.py` — bloco `coordenacao` em `serialize_event_detail` e a flag
  `can_edit_checklist` em `_role_flags`.
- `app/api/__init__.py` — importar os dois módulos novos (sem isso eles não existem, e nada
  acusa).
- *(crítica de completude, 02/10)* Os dois módulos novos abrem com a declaração `RBAC` no
  docstring (constituição XIII; molde: `portal_figurino.py:1-7`, "é o dono do recurso", e o de
  `agenda_write.py`), e os doze endpoints entram na tabela de gates do `docs/01` §4.3 — a 4.6 já
  pede a linha; aqui fica que é **por endpoint**, com o "deve falhar" de cada um.

**Frontend interno** (`frontend/apps/internal/src/`)

- `pages/AdminChecklistCoordenadorPage.tsx` — **novo**; `App.tsx` (rota
  `/admin/lista-do-coordenador`); `pages/AdminSettingsPage.tsx` (botão na fileira);
  `lib/adminConfig.ts` (tipos e hooks da lista padrão).
- `components/EventDetail/CoordenacaoSection.tsx` — **novo**; `pages/EventDetailPage.tsx` (entra
  na aba Produção); `components/EventDetail/ResumoSection.tsx` (chip); `lib/agenda.ts` (tipo
  `coordenacao?` e a flag em `EventoDetalhe`); `lib/eventDetail.ts` (hooks das cinco mutações).

**Portal** (`frontend/apps/portal/src/`)

- `pages/PortalCoordenacaoPage.tsx` — **novo**; `lib/portalChecklist.ts` — **novo** (tipos, query
  e mutação); `App.tsx` (rota `/eventos/:eventId/coordenacao`); `lib/portalAgenda.ts` (campo
  opcional `checklist`); `pages/PortalAgendaPage.tsx` (seção "Listas do coordenador").
  `lib/portalHistorico.ts` **não muda**: `PortalHistoricoItem` herda o campo opcional de
  `PortalRole` (`:6`). A caixa de marcar é o `<input type="checkbox">` nativo, como em
  `PortalTermsPage.tsx:103` e no resto da casa — `@manto/ui` não exporta um `Checkbox`
  (`packages/ui/src/index.ts`), e não é preciso criar um.
- `frontend/server.js` — **não muda**: tudo novo fica sob `/api`, que já está em
  `BACKEND_PREFIXES` (`:253-264`).

**Docs** — `docs/01_SISTEMA_E_BANCO.md`, `docs/02_MAPA_DE_PAGINAS_E_UX.md`,
`docs/03_HISTORICO_MUTACOES.md`, `docs/04_GUIA_DE_DOMINIOS.md`, `docs/05_DIVIDA_TECNICA.md` (4.6).

**Scripts / specs** — `specs/NNN-…/verify_NNN.py` e os artefatos da esteira. **Nenhum script de
produção**: não há retroativo — os eventos que já existem seguem a lista padrão no instante em que
o dono a escrever.

## 6. Verificação

`verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`,
`MANTO_SEM_THREADS=1`). **Tudo o que o verify toca nasce e morre nele**, com prefixo próprio, no
molde do `verify_302.py` (`specs/302-portal-detalhes-do-evento/verify_302.py:28-45` e `:177-252`):
talentos, staff, eventos e vagas descartáveis; a vaga de coordenador é semeada por `INSERT` com o
nome literal `Coordenador` em **evento descartável** — nunca pelo endpoint de escalar (que manda
convite) e nunca pendurada em evento real. Atenção ao copiar o molde: o `_evento` do `verify_302`
semeia a vaga de apoio como `f"{PREFIX}Coordenador"` (`:244`), nome que a regra 1 **não**
reconhece — aqui o nome é o literal e o prefixo fica só no título do evento e no talento. A lista
padrão do espelho é guardada no início e restaurada no fim (hoje ela não existe; depois do
deploy, o espelho trará a do dono). Login do
talento por `POST /api/portal/auth/login` e do staff por `POST /api/auth/login`; requisições fora
de `app.app_context()`; toda escrita conferida por **conexão separada** (hotfix 257); `_send` do
e-mail trocado por dublê que conta envios.

**Leitura**

1. Lista padrão vazia: a agenda do coordenador traz `checklist: null`; o GET da lista responde 200
   com `items: []`; o detalhe do evento traz `coordenacao` com `total: 0`.
2. Padrão com três itens, um só para SHOW: o coordenador de um SHOW vê três, o de um R&I vê dois
   (Q1 = B).
3. Evento sem linhas segue a padrão ao vivo: corrigir o texto na padrão muda o que o portal e o
   ERP mostram, sem escrever nada no evento.
4. Agenda: `checklist` com `total`, `done` e `open` em `upcoming`; presente em `history` para
   evento que começou há uma hora; `null` em `history` fora da janela; `null` para quem está no
   mesmo evento como personagem.
5. A contagem de consultas da agenda **não cresce** com o número de escalações nem de eventos
   coordenados (o molde é o cenário 13b do `verify_302`, `:653-686`, que tolera `muitos <= poucos
   + 2`). O próprio 13b do `verify_302` continua tendo de passar: o cálculo em lote da lista entra
   com custo fixo (igual para quem tem 1 ou 13 escalações), senão é ele que acusa.
6. Detalhe do evento: `coordenacao` presente para Casting, Figurino, Comercial, Ensaio e Artista
   3D; ausente em ENSAIO; `flags.can_edit_checklist` verdadeiro só para quem a Q3 autoriza, e
   falso para o Superadmin no "Ver como" de um papel sem acesso.

**Escrita** (cada uma conferida no banco por conexão separada)

7. Marcar um item de evento ainda não copiado: nascem N linhas (as da padrão que valem para o
   tipo), o item fica com `done_at`, `done_by_talent_id` e `done_by_name`; repetir o mesmo POST
   não muda `done_at`.
8. Desmarcar: `done_at`, `done_by_*` voltam a nulo.
9. Dois coordenadores no mesmo evento: B marca; A lê `done_by_name` de B e `done_by_me: false`;
   A desmarca (premissa 24).
10. `garantir_copia` chamada duas vezes seguidas: nenhuma linha duplicada (índice único).
11. Produção personaliza: acrescenta um item só do evento (`origem: "evento"`,
    `created_by_user_id`), tira um da padrão (`removed_at`; some do portal). Mudar a padrão depois
    **não** altera este evento (Q2 = A). Cada ação deixa um `EventLog`.
12. Voltar à lista padrão sem marcação: as linhas somem e o evento volta a seguir a padrão; com um
    item marcado: 409 `lista_com_marcacao` e nada muda.
13. Editar ou tirar item já marcado: 409 `item_ja_marcado`.
14. Superadmin na lista padrão: criar, corrigir, subir/descer, excluir. Excluir um item da padrão
    não apaga a cópia já feita num evento (`default_item_id` vira nulo, texto fica).
15. Excluir o evento descartável que tem lista: sem erro de chave estrangeira, linhas somem
    (cascade), `pode_excluir` inalterado para evento sem venda nem elenco.
16. Janela (Q4 = C): evento terminado há 6 dias aceita marcação; há 8 dias responde 409
    `janela_encerrada` e o GET devolve `open: false`.
16b. Evento passado sem lista (premissa 27; acrescentado pela revisão de negócio): evento
    terminado há 8 dias, com coordenador e **sem nenhuma linha**, com a padrão cheia → o detalhe
    do evento traz `coordenacao` com `total: 0` (a padrão de hoje não é projetada) e a agenda do
    coordenador traz `checklist: null`; o mesmo evento **com** linhas marcadas continua mostrando
    as suas, só para leitura.

**Deve falhar** (autorização)

17. Sem sessão: 401 no GET e no POST do portal.
18. Talento escalado como personagem no mesmo evento: 404 no GET e no POST.
19. Coordenador de **outro** evento: 404.
20. Coordenador que **recusou** o convite: 404, e a agenda dele não traz `checklist`.
21. POST com `item_id` de outro evento, ou de item tirado: 404, nada gravado.
22. Evento cancelado: 404 no portal; 409 nas escritas do ERP (~~o congelamento da 1c-Q7, aberta, ou
    a premissa 31 se ela for B — o cenário é o mesmo~~ _(13/10)_ a trava da 1c, 1c-Q7 = A, com o
    motivo dela; a conexão separada confirma a lista intacta). _(Segunda rodada de 06/10.)_ E a
    agenda do coordenador não traz o evento em `upcoming` nem em `history` — a seção "Listas do
    coordenador" não o mostra; nenhum aviso de sino nasce para ele (Q6 = B, C ou D).
23. ERP: papel fora da Q3 (Ensaio, Artista 3D, Revendedor EducaManto) → 403 nos cinco endpoints do
    evento; quem não é Superadmin (inclusive Casting e Comercial) → 403 nos cinco da lista padrão.
24. Sessões trocadas: sessão de talento nos endpoints do ERP → 401; sessão de staff nos do portal
    → 401.

**Regressão**

25. Ficha de figurino do coordenador: continua `is_coordinator: true` com as fichas do elenco
    inteiro; vaga escrita "Coordenadora" passa a valer (Q7 = B; com a Q7 = A o cenário inverte:
    continua sem valer); personagem continua vendo só as próprias.
26. Payload da agenda mantém todas as chaves de hoje (`role_type`, `before_event`,
    `em_confirmacao`, `has_figurino`, `history`).
27. Evento marcado "sumiu do Google" (303): a lista continua legível e marcável; a marca, a faixa
    e a regra de limpeza do sync não mudam.
28. **Nenhum e-mail** sai em nenhum cenário (dublê com zero envios) e nenhuma notificação do sino
    nasce. *(Crítica de completude, 02/10:)* vale para as **cinco escritas do ERP e as cinco da
    lista padrão**, não só para a marcação, e nenhuma delas grava `EventRole.change_description`
    — é o que o molde vizinho `save_logistics` → `notify_accepted_roles` faria (4.2).

*Acrescentados pela crítica de completude (02/10):*

29. **ENSAIO e VIRTUAL** (premissa 30): bloco `coordenacao` ausente; as cinco escritas do ERP →
    409 `sem_lista`; vaga "Coordenador" semeada num ensaio descartável → portal 404 e
    `checklist: null`.
30. **"Personalizar" com zero linhas** (padrão vazia; com Q1 = B, nenhum afazer do tipo): 200,
    nenhuma linha nasce, `personalizada: false` (achado da conferência, 4.1, que não tinha
    cenário).
31. **Corrida produção × coordenador**, nas duas ordens: tira e depois marca → o POST do portal
    responde 404 e nada é gravado; marca e depois tira → 409 `item_ja_marcado`. Nunca sobra item
    marcado com `removed_at`. Uma terceira rodada com duas threads e duas sessões ao mesmo tempo,
    conferindo o banco por conexão separada (a trava única de 4.2).
32. **`default_item_id` depois da cópia**: A marca o item 1 (o evento é copiado); B marca o item 2
    pelo `default_item_id` → 200, na linha copiada, sem linha duplicada.
33. **Exclusão de usuário**: o staff descartável que acrescentou um item é excluído por
    `DELETE /api/admin/users/<id>` → 2xx (não 500), `created_by_user_id` vira nulo e o item
    continua com `origem: "evento"`. A limpeza do verify apaga os eventos antes dos usuários.
34. **`AuditLog`**: criar, corrigir, mover e excluir afazer da padrão deixam uma linha cada.
35. **Prazo e cancelamento no ERP**: evento terminado há 8 dias → as cinco escritas do ERP
    respondem 409 `janela_encerrada` e o bloco traz `somente_leitura: true`; evento cancelado →
    409 `cancelado` e `somente_leitura: true`; `tem_coordenador`, `aberta`, `fecha_em` e
    `sem_lista` conferidos nos cenários 1, 16 e 16b. _(13/10, quarta rodada — 1c-Q10.)_ Evento
    cancelado com um afazer marcado e o coordenador depois tirado da escala (vaga sem talento):
    o bloco traz os itens com `done_by_name` intacto, `tem_coordenador: false` e
    `somente_leitura: true` (a tela mostra a lista, não "Nenhum coordenador escalado").
36. **Papéis que faltavam** (Q3 = C): Financeiro e Figurino personalizam (200); Financeiro e
    Revendedor EducaManto **leem** o bloco (premissa 28); Marketing — papel de `RoleName` sem
    usuário ativo hoje (N7) — lê e recebe 403 nos cinco endpoints do evento e nos cinco da padrão.
37. **Duas vagas no mesmo evento**: talento descartável coordenador e personagem do mesmo evento →
    a agenda traz `checklist` nas duas escalações, iguais; a tela agrupa (conferido na tela aberta).

**Portões além do verify**: `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados
(`ruff format` só nos novos); `flask db upgrade` e `downgrade` ensaiados no espelho; **tela
aberta** — portal em 375 px (seção da Agenda, página da lista, marcar, erro de rede, janela
fechada, tema escuro), tela de Administração e painel do evento no ERP (skill
`manto-conferir-tela`); e-mail real travado (`MAIL_SUPPRESS_SEND`, que `_suppress_mail` liga
porque o banco do verify é local — conferir que `MAIL_ALLOW_LOCAL_SEND` não está no ambiente).
*(Crítica de completude, 02/10:)* a tela aberta também passa por: evento **cancelado** no ERP (sem
chip, sem botões, a frase do porquê); a corrida do cenário 31 vista do painel (o 409 recarrega e
mostra a marca); no portal, rede cortada ao abrir a página (tem de aparecer "tentar de novo", não
"não encontrada") e o item tirado enquanto a página estava aberta; e `prefers-reduced-motion`
ligado nos dois apps.

## 7. Dúvidas de implementação (para o dono responder)

Sete decisões de negócio, da que mais muda a entrega para a que menos muda. Nenhuma reabre a D13
nem o que você já contrariou (o coordenador marca no portal). "ok" vale como "aceito o
recomendado". *(Revisão de negócio, 02/10: eram oito; duas viraram premissa — 24 e 25 —, uma
premissa virou pergunta — a Q7 —, e a do EducaManto passou de Q8 para Q5. Tabela de-para na
seção 11.)*

### Q1 — A lista padrão é uma só, igual para todo evento, ou cada afazer diz para quais tipos de evento vale (SHOW, R&I, Corporativo, Visita Mágica, EducaManto)?

**Por que importa:** entre os eventos que já aconteceram, tiveram coordenador 128 R&I, 44 SHOWs
e 9 corporativos (N3); se "testar o microfone" estiver na lista única, a produção terá de tirá-lo
à mão de cada R&I — hoje há 57 R&I futuros contra 20 SHOWs.

**Recomendado:** Opção B — continua sendo uma lista só, como na D13, e cada afazer vale para todos
os tipos a menos que você marque "só para SHOW" (ou outro). Custa pouco (uma marcação a mais em
cada afazer, na tela onde você escreve a lista) e evita que "personalizar por evento" vire rotina.

| Opção | Descrição |
|---|---|
| A | Uma lista só, idêntica para todo evento; o que não se aplica a produção tira evento a evento. |
| B | Uma lista só, e cada afazer pode ser restrito a um ou mais tipos de evento; sem restrição, vale para todos. |
| C | Uma lista separada para cada tipo de evento (cinco listas para manter). |

**Resposta do dono:** _(em branco)_

### Q2 — Quando você muda a lista padrão, o que acontece com os eventos que já estão na agenda e ainda não aconteceram?

**Por que importa:** a novidade entra no ar com a lista vazia e você a escreve depois — a resposta
decide se os 96 eventos futuros de hoje (N8) recebem a lista sozinhos e se uma correção sua na
semana do evento chega ao coordenador.

**Recomendado:** Opção A — a mudança vale na hora para todo evento que ninguém personalizou e em
que nenhum item foi marcado; evento já personalizado ou já em andamento fica como está, para o
coordenador não ver a lista mudar debaixo do dedo.

| Opção | Descrição |
|---|---|
| A | Vale na hora para os eventos ainda não personalizados e sem item marcado; os outros não mudam. |
| B | Só vale para eventos criados depois da mudança; os que já estão na agenda ficam com a lista de quando nasceram (os 96 de hoje ficariam sem lista até alguém personalizar um a um). |
| C | Vale para todo evento que ainda não aconteceu, inclusive os personalizados: afazer novo entra no fim, afazer excluído some se não foi marcado. Mais trabalho (a mistura tem de ser escrita e testada). |

**Resposta do dono:** _(em branco)_

### Q3 — Quem, no ERP, pode personalizar a lista de um evento?

**Por que importa:** "a produção" não é um papel do sistema; os usuários ativos hoje são 5 de
Figurino, 3 de Comercial, 3 Superadmin, 2 de Casting e 2 de Ensaio (N7). A resposta define quem
recebe os botões de acrescentar e tirar afazer; quem fica de fora só lê a lista e o que o
coordenador marcou.

**Recomendado:** Opção C — os mesmos papéis que hoje já salvam a logística do evento (maquiagem,
saída): é o dado mais parecido, não cria uma combinação nova de permissões, e todo papel que abre
o evento continua lendo a lista e as marcações.

| Opção | Descrição |
|---|---|
| A | Casting e Superadmin (quem escala o coordenador). |
| B | Casting, Comercial e Superadmin. |
| C | Quem já edita a logística do evento: Casting, Figurino, Comercial, Financeiro e Superadmin. |
| D | Casting, Comercial, Ensaio e Superadmin (combinação nova; o Ensaio hoje não edita logística). |
| E | Só o Superadmin. |

**Resposta do dono:** _(em branco)_

### Q4 — Até quando o coordenador pode marcar e desmarcar os afazeres de um evento?

**Por que importa:** parte dos afazeres acontece depois da festa (devolver figurino, entregar
material); se a lista fechar no horário final, esses itens nunca são marcados — e se nunca fechar,
uma marcação de meses depois não diz nada.

**Recomendado:** Opção C — até 7 dias depois do evento, o mesmo prazo que o portal já dá para
avaliar o evento; em 69% das coordenações de junho a setembro o coordenador voltou ao portal nesse
prazo para avaliar (N6). Depois disso a lista some da Agenda dele e fica só para leitura. O prazo
também decide quem fica sem lista por ter sido lançado no sistema depois da festa (acontece para
pagar o cachê): das 183 coordenações de junho a setembro, 22 com a opção A, 10 com a B e 1 com a
C (N4).

| Opção | Descrição |
|---|---|
| A | Só até o horário final do evento. Afazer de depois da festa nunca é marcado; em 22 das 183 coordenações a lista nem chegaria a abrir. |
| B | Até o fim do dia seguinte ao evento (em 10 das 183 a lista não abriria). |
| C | Até 7 dias depois do evento, igual à avaliação (em 1 das 183 a lista não abriria). |
| D | Sem prazo: pode marcar e desmarcar para sempre. Só vale para eventos do dia da publicação em diante — sem esse corte, os 187 eventos já coordenados apareceriam todos como lista em aberto (N9). |

**Resposta do dono:** _(em branco)_

### Q5 — No EducaManto, quem marca a lista: quem está na vaga "Coordenador" (que continua nascendo em todo evento) ou quem está nas vagas de "Produção" do musical?

**Por que importa:** a entrega do EducaManto (2b) cria as vagas do musical por função (cara limpa,
bonecos, produção, técnico) e mantém a vaga "Coordenador". Se no musical quem coordena é a
Produção e ninguém é escalado como Coordenador, a lista fica sem quem marque. Não há histórico
para decidir por você: nenhum evento do tipo EducaManto aconteceu ainda no sistema, e os 4
futuros têm a vaga "Coordenador" vazia (N3).

**Recomendado:** Opção A — vale a vaga "Coordenador", como em todo evento: nenhuma regra nova. O
custo: se quem coordena o musical é alguém da Produção, o casting precisa escalá-la também na
vaga de Coordenador (a tela de casting aceita a mesma pessoa em duas vagas, mas são dois
convites).

| Opção | Descrição |
|---|---|
| A | Só a vaga "Coordenador", como nos outros tipos; quem coordena o musical é escalado nela. |
| B | No EducaManto, quem está nas vagas de "Produção" também vê e marca a lista — e passa a ver as fichas de figurino do elenco inteiro, como o coordenador vê hoje. Só entra depois de o EducaManto (2b) estar em produção. |
| C | EducaManto não tem lista do coordenador por enquanto. |

**Resposta do dono:** _(em branco)_

### Q6 — A produção precisa ser avisada no sino sobre a lista, ou basta ver no evento?

**Por que importa:** aviso no sino é mais um tipo de notificação para alguém ler todo dia; sem
aviso, lista esquecida só aparece para quem abrir o evento — nenhuma tela junta "as listas que
ficaram incompletas".

**Recomendado:** Opção A — sem aviso nesta entrega: o evento ganha o chip "Coordenação 7/12" na
faixa de pendências e o painel com quem marcou o quê. Dá para acrescentar o sino depois, sabendo
se a lista pegou.

| Opção | Descrição |
|---|---|
| A | Sem aviso; o chip na faixa do evento e o painel bastam. |
| B | Sino para Casting e Superadmin quando o prazo de marcar (Q4) fecha com afazer em aberto. Não existe se a Q4 for "sem prazo". |
| C | Sino para Casting e Superadmin quando o coordenador marca o último afazer. |
| D | Os dois avisos (B e C). |

**Resposta do dono:** _(em branco)_

### Q7 — A vaga de coordenação que a produção escreveu de outro jeito — "Coordenadora", por exemplo — vale como "Coordenador" para a pessoa ver a lista e as fichas de figurino do elenco?

**Por que importa:** o nome da vaga de apoio é digitado à mão em "Adicionar pessoa", e o portal
só trata como coordenador quem está na vaga escrita "Coordenador". Três pessoas já coordenaram em
vaga escrita de outro jeito — "Coordenadora" (2 eventos de agosto) e "Coordenar" (1) —, contra
329 vagas com o nome certo (N1): pela regra de hoje elas não têm acesso às fichas de figurino do
elenco inteiro, e não veriam a lista. A resposta muda também quem vê essas fichas, que é regra já
em produção.

**Recomendado:** Opção B — "Coordenadora" é o mesmo cargo, no feminino. Qualquer outra grafia
continua fora, e o painel do evento diz "nenhum coordenador escalado" — o sinal para a produção
corrigir o nome da vaga antes da festa.

| Opção | Descrição |
|---|---|
| A | Só "Coordenador", como hoje. Quem for escalada como "Coordenadora" não vê a lista nem as fichas do elenco até a produção refazer a vaga com o nome certo. |
| B | "Coordenador" e "Coordenadora". Outras grafias ("Coordenar", "Coord. geral") continuam não valendo. |
| C | Qualquer vaga de apoio cujo nome comece com "Coord" ("Coordenadora", "Coordenar", "Coordenação", "Coord. de palco"): todas veem e marcam a lista e veem as fichas de figurino do elenco inteiro. |

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

Decisões técnicas e de desenho. Você só precisa dizer se discorda de alguma.

1. **A lista só é copiada para o evento na primeira escrita** (4.1). Até lá o evento segue a
   padrão ao vivo. É o que faz a feature poder subir vazia e os eventos já agendados receberem a
   lista sem script.
2. **Só a regra 1 decide permissão.** As regras 2 a 5 de "quem é coordenador" (seção 2.1)
   continuam como estão — unificá-las mexeria em avaliação, orçamento e sync, fora deste item — e
   a diferença entre elas vai registrada como dívida no `docs/05`.
3. **Um ajuste dentro da própria regra 1** (`is_event_coordinator`), sem criar regra nova: vaga
   de coordenador com convite **recusado** deixa de contar — quem recusou a coordenação não vê a
   lista nem as fichas do elenco. É a definição que o portal já usa em toda parte ("esse trabalho
   é seu" = escalação não recusada, `nao_recusada`, `portal_ops.py:98-111`); a ficha de figurino
   já a exige para entrar, e o furo só existe para quem recusou a coordenação **e** tem outro
   cargo no mesmo evento (zero casos, N2 e N3). Vale também para a ficha de figurino, que usa a
   mesma função. *(Revisão de negócio, 02/10: o segundo ajuste que estava aqui — a vaga escrita
   "Coordenadora" passar a valer — muda quem vê as fichas do elenco, regra em produção: deixou de
   ser premissa e virou a **Q7**. O desenho assume a Q7 = B.)*
4. **Quem vê e marca**: o coordenador, desde o momento em que é escalado — com convite pendente
   ou nunca enviado também, pela mesma definição de "esse trabalho é seu" da agenda e do figurino
   (`nao_recusada`, `portal_ops.py:98-111`). O resto do elenco não vê a lista.
5. **A produção não marca nem desmarca pelo ERP** — nem o Superadmin. A marca quer dizer "o
   coordenador disse que fez"; se o ERP pudesse marcar, o painel deixaria de dizer isso.
6. **Item já marcado não se edita nem se tira** (409), e "Voltar à lista padrão" é recusado se
   houver marcação. Para mexer, o coordenador desmarca primeiro.
7. **Sem reordenar por evento**: o afazer acrescentado num evento entra no fim. A ordem da lista
   padrão é a que o Superadmin definir (subir/descer).
8. **Afazer é texto puro, até 300 caracteres**, sem seção "antes/durante/depois", sem horário,
   sem obrigatório/opcional. A ordem da lista é a única estrutura.
9. **A marcação guarda quem e quando** (hora de parede de São Paulo, `now_sp()`, como
   `cancelled_at` e `google_missing_since`) e o **nome de quem marcou na hora**: trocar o
   coordenador da vaga não apaga nem reatribui o que o anterior marcou.
10. **Quem não coordena recebe 404, não 403**, nos endpoints novos do portal (Princípio XIII). A
    ficha de figurino continua com o 403 que você decidiu manter na 302.
11. **Lista sem nenhum afazer não aparece**: nem a seção na Agenda do portal, nem o chip no
    evento. O painel do evento aparece e diz que a lista está vazia.
12. **Evento cancelado**: some do portal (404) e fica só para leitura no ERP. **Evento marcado
    "sumiu do Google"** (303): a lista segue funcionando — o evento continua na agenda.
    _(Segunda rodada de 06/10 — 1c-Q4, 1c-Q5 e 1b-Q11.)_ Para o coordenador, a lista **some**:
    sai da seção "Listas do coordenador" junto com o evento e a página dele responde "Lista não
    encontrada" (o mesmo 404 de sempre, que não confirma nada a quem não está no evento); quem
    estava escalado — com convite aceito, pendente ou ainda não enviado; quem recusou, não — fica
    sabendo pelo e-mail "Sua participação neste evento foi cancelada" que a 1b manda em todo
    cancelamento, e não por um aviso deste item. _(13/10, quarta rodada — 1c-Q10.)_ E pela
    mensagem do Casting no WhatsApp: o cancelamento pede ao Casting que tire os escalados — o
    coordenador inclusive — e avise cada um; ~~se o e-mail continua ao lado é a 1c-Q12, aberta~~
    _(13/10, quinta rodada: 1c-Q12 = A)_ o e-mail do cancelamento continua ao lado, e tirá-lo da
    escala do cancelado não manda o segundo. Tirar
    o coordenador do cancelado não muda a lista congelada (4.2, 4.4). Para a produção, a lista **congela**: fica como
    estava, com quem marcou o quê, só para leitura, na tela do evento — que a 1c deixa abrir pela
    página de Cancelamentos, pelo card "Cancelamentos do período", por link e pelo sino; nenhum
    chip, nenhum botão, e as escritas respondem 409 `cancelado`. ~~**Esse congelamento segue a
    1c-Q7, ainda aberta** (a tela do cancelado só para consulta): com a A ou a C de lá, é a regra
    geral da tela; com a B, fica como regra própria deste item (premissa 31), que você pode
    contestar.~~ _(13/10)_ **Esse congelamento é a 1c-Q7 = A** (a tela do cancelado só consulta,
    menos os dados de venda; a lista não é dado de venda) — regra geral da tela, não deste item. Nenhum sino sai para evento cancelado em nenhuma resposta da Q6 (no portal ninguém
    mais marca a lista dele, 1c-Q4, e ela não fica "em aberto"). Cancelar só o 1º dia de uma venda
    de vários dias (1b-Q5 = B: a venda passa ao próximo dia que fica): cada dia tem a sua lista
    (premissa 14); a do dia cancelado fica como a de todo cancelado, a dos outros segue.
13. **Troca de tipo do evento**: evento ainda não copiado passa a seguir os afazeres do tipo novo;
    evento já copiado não muda sozinho.
14. **Cada evento tem a sua lista**: satélite de grupo comercial e dia adicional (3b) não herdam
    personalização nem marcação do evento principal.
15. **Sem modo offline**: marcar exige rede. Se o servidor não responder, o item volta ao estado
    anterior e a tela diz que não gravou.
16. **Nomes**: tabelas em inglês (como o resto do banco), núcleo `checklist_ops`, rótulo na tela
    "Lista do coordenador" (não "checklist").
17. **Tipos da Q1 = B**: os quatro do Novo evento (`DadosEventoBlock.tsx:101-104` — SHOW, CORP,
    R&I, VM) mais EDUCAMANTO. Evento sem tipo ou de tipo fora dessa lista recebe só os afazeres
    sem restrição.
18. **Tela própria em Administração**, ligada por botão em Configurações (como "Anúncio do
    portal"), e não mais um campo dentro de `site_settings`.
19. **A janela** conta do horário final do evento (do inicial, se não houver final — o mesmo
    `coalesce(end_at, start_at)` da avaliação, `portal_rating_ops.py:73-75`) e **abre na hora em
    que a pessoa é escalada** — sem "só N dias antes do evento". Diferença para a avaliação: lá os
    7 dias contam do **mais recente** entre o fim do evento e a escalação (`assigned_at`,
    `portal_rating_ops.py:100-101` e `:120`, feature 085), para quem entra tarde ganhar o prazo
    cheio; a lista **não** copia essa extensão — é do evento, não da pessoa (premissa 24). Efeito
    medido: 1 das 183 coordenações de junho a setembro foi lançada mais de 7 dias depois do fim
    (N4) e ficaria sem lista aberta.
20. **`EventLog` só para as ações da produção** (personalizou, acrescentou, tirou, voltou à
    padrão); a marcação do coordenador fica no próprio item.
21. **O coordenador encontra a lista por uma seção no topo da Agenda**, e não por um link no card
    de "Próximos eventos": o card some no minuto em que o evento começa (seção 2.3). O corte de
    "Próximos eventos" não muda.
22. **Nenhum e-mail novo e o convite não muda.** O coordenador descobre a lista abrindo o portal
    — que é o que a D13 descreve.
23. **O verify cria tudo descartável** (talentos, eventos, vagas), no molde do `verify_302`, em
    vez de assumir vaga de evento real.

*Acrescentadas pela revisão de negócio (02/10). As cinco abaixo têm efeito que você enxerga; estão
aqui, e não na seção 7, porque a D13 ou uma regra que já vale no sistema as responde — discorde
se for o caso.*

24. **A lista é do evento, não de cada coordenador** *(era a Q5)*. A D13 diz "personalizável por
    evento": com dois coordenadores (12 eventos passados, 2 futuros, N3) há uma lista só; qualquer
    um dos dois marca e desmarca, e cada afazer mostra quem marcou e a que horas. Não há "só quem
    marcou pode desmarcar" nem uma lista por pessoa.
25. **A lista é só de marcar: sem campo de observação** *(era a Q7)*. A D13 não pede, e o relato
    do coordenador já tem lugar no portal — a avaliação do evento (nota, comentário e categorias),
    preenchida em 69% das coordenações de junho a setembro (N6). Se fizer falta, um campo
    "Observações do coordenador" por evento é acréscimo pequeno depois (uma coluna e um campo).
26. **A lista não segura nada.** Cachê, avaliação, confirmação e fechamento do evento seguem
    iguais com a lista incompleta ou vazia; nenhum relatório muda. E a lista **não prende o
    evento** na agenda: não entra na regra de "evento vazio" da trava do sync (D17) — o que
    prende é o coordenador escalado, que já prendia.
27. **Evento que já passou não ganha lista retroativa.** A lista padrão só é mostrada "ao vivo"
    enquanto o prazo de marcar do evento está aberto (Q4). Evento cujo prazo fechou sem ninguém
    ter marcado nem personalizado fica **sem lista**: o painel diz "Este evento não teve lista do
    coordenador" e não há chip. Sem isso, no dia em que você escrever a lista, os 187 eventos já
    coordenados (N9) ganhariam todos um chip "Coordenação 0/12" que ninguém pode resolver. Efeito
    no primeiro dia, com a Q4 = C: os eventos dos 7 dias anteriores **recebem** a lista, ainda
    aberta — 10 eventos na contagem de 30/09 (N9).
28. **Quem lê no ERP**: todo usuário que abre o evento vê a lista e o que foi marcado, como já vê
    o elenco e a logística — inclusive quem só tem o perfil Revendedor EducaManto. Só os botões
    de personalizar dependem do papel (Q3). A lista não tem dado de cliente nem de dinheiro; o
    único nome que aparece é o nome artístico de quem marcou, que o bloco de elenco já mostra.

*Acrescentadas pela crítica de completude (02/10). Técnicas ou consequência direta de uma
premissa acima; discorde se for o caso.*

29. **Quem mexeu na lista fica registrado, mas só o Superadmin lê.** Mudança na lista padrão vai
    para Administração → Logs (`AuditLog`); personalização de um evento vai para o Histórico do
    evento (`EventLog`), que só o Superadmin recebe (`agenda_read.py:777-778`). O painel mostra
    de onde veio cada afazer ("da lista padrão" ou "só deste evento"), não quem o acrescentou.
30. **Ensaio e pedido virtual não têm lista.** Ensaio nunca tem vaga de coordenador (N3) e o
    pedido virtual também não (2.2); sem esta regra, todo pedido virtual ganharia o painel
    "Nenhum coordenador escalado". O painel não aparece, o ERP recusa personalizar (409) e o
    portal responde "não encontrada" mesmo para quem foi escalado numa vaga "Coordenador" num
    ensaio. Se o tipo do evento mudar para um desses, as linhas ficam no banco e voltam a
    aparecer se o tipo voltar.
31. **Depois do prazo de marcar (Q4) ou do cancelamento, a lista congela para todos** — também
    para a produção: personalizar, acrescentar, corrigir, tirar e voltar à padrão passam a ser
    recusados. É a premissa 27 vista do ERP: sem isso, alguém personalizaria um evento já
    passado e criaria uma lista que ninguém pode marcar. O cancelamento não tem volta no sistema
    (`cancel_ops.py` não tem "reativar"); a lista do evento cancelado fica como estava.
    _(Conferência de 06/10, segunda rodada.)_ ~~A metade "do cancelamento" desta premissa agora
    depende da **1c-Q7, aberta**, que pergunta se a tela inteira do cancelado fica só para
    consulta e cita esta lista: com a A ou a C, a regra geral cobre a lista e esta premissa só
    repete; com a B ("cada item decide se trava"), a trava fica como decisão deste item — discorde
    aqui se quiser a lista do cancelado editável pela produção.~~ _(13/10)_ A metade "do
    cancelamento" desta premissa deixou de ser premissa: é a **1c-Q7 = A** (a tela do cancelado só
    consulta, menos os dados de venda), e aqui só se repete. A metade "do prazo" não depende
    da 1c.

*Nota da crítica de completude sobre a premissa 14 (grupo comercial):* "cada evento tem a sua
lista" tem custo concreto num grupo grande — o grupo do evento 319 (27/06) tem 14 eventos no mesmo
dia, 7 com coordenador, e nenhum satélite tem o mesmo coordenador do principal (consulta abaixo);
nos 22 satélites, só 2 dividem o coordenador com o principal (183 e 287). Personalizar o grupo
inteiro são 14 cliques de "Personalizar". A D13 diz "por evento" e a Q1 = B diminui a necessidade;
fica dito para o dono saber.

```sql
WITH c AS (SELECT r.event_id, r.talent_id FROM event_roles r
           WHERE r.role_type='extra' AND lower(btrim(r.character_name))='coordenador'
             AND r.talent_id IS NOT NULL)
SELECT s.id AS satelite, s.group_leader_id AS principal,
       EXISTS (SELECT 1 FROM c WHERE c.event_id = s.id) AS satelite_tem_coord,
       EXISTS (SELECT 1 FROM c cs JOIN c cl ON cl.talent_id = cs.talent_id
               WHERE cs.event_id = s.id AND cl.event_id = s.group_leader_id) AS mesma_pessoa
FROM calendar_events s WHERE s.group_leader_id IS NOT NULL AND s.cancelled_at IS NULL
ORDER BY s.id;
```

*Nota da revisão sobre a premissa 4:* "desde o momento em que é escalado, mesmo sem ter aceitado"
é o contrário do que a D11 manda para o nome do aniversariante (4a), e de propósito: lá é nome de
criança; aqui é a lista de trabalho de quem já está na vaga. Na prática quase não muda: 194 das
199 coordenações passadas tinham convite aceito (N2).

## 9. Dependências e encavalamento

- **4a (aniversariantes no evento e no portal)** — é o vizinho de verdade. Mesmos arquivos:
  `portal_ops.py` (`_role_summary`, `get_agenda`), `portalAgenda.ts`, `PortalAgendaPage.tsx`,
  `agenda_read.py` (`serialize_event_detail`), `ResumoSection.tsx` (`calcularPendencias` — os dois
  acrescentam um chip), `lib/agenda.ts`. Chaves novas dos dois lados são opcionais; o conflito é
  só de merge. **As duas têm migration**: a segunda a entrar re-aponta o `down_revision`. A 4a
  **não** depende de `is_event_coordinator`: a pergunta dela sobre quem vê o nome sem ter aceitado
  é a **4a-Q1**, e nenhuma opção usa a regra do coordenador (a C alarga por "convite nunca
  enviado") — o ajuste da premissa 3 e o da Q7 não chegam lá. O que as duas combinam é o card do
  portal: a lista aparece desde a escalação (premissa 4), o nome do aniversariante só depois do
  aceite (D11). Sobem juntas na onda 4.
- **4c (ficha de acessórios)** — mesma aba Produção do evento (`EventDetailPage.tsx`), painéis
  diferentes; sem tabela em comum. O plano da 4c diz migration **sim** (3 colunas em
  `calendar_events`; o PLANO dizia "provável não"): mesma fila do `down_revision`. Se a 4c-Q4 for
  B (o coordenador vê os acessórios no portal), ela usa `is_event_coordinator` e herda o ajuste
  da premissa 3 e a resposta da Q7 — sobe junto ou depois deste item.
- **2b (EducaManto: tipo + equipe)** — sobe antes (onda 2). Mantém a vaga "Coordenador" em todo
  evento (premissa 7 do 2b) e deixou a pergunta "no musical quem coordena é a Produção?" para
  este item: é a **Q5** (era a Q8 até a revisão de negócio de 02/10; o plano do 2b e o
  `ENCAVALAMENTO.md` ainda a chamam de 4b-Q8). O tipo `EDUCAMANTO` entra na lista de tipos da
  Q1 = B. Migration do 2b na mesma corrente.
- **3b (desconto e dias adicionais)** — cada dia adicional é um evento e ganha a sua lista
  sozinho, por seguir a padrão ao vivo (premissa 14); nenhum arquivo em comum.
- **1b (dinheiro do cancelamento)** — migration de duas tabelas na mesma corrente do Alembic;
  sobe antes, e este item nasce em cima dela. O evento cancelado pela 1b cai na premissa 12.
  _(Segunda rodada de 06/10.)_ Em todo cancelamento a 1b manda aos escalados o e-mail "Sua
  participação neste evento foi cancelada" (1b-Q11 = B) — o coordenador escalado inclusive, uma
  vez por pessoa no grupo; o e-mail não cita a lista e este item não manda outro (premissa 22 de
  pé). Cancelar só o 1º dia passa a venda ao próximo dia que fica (1b-Q5 = B); a lista não é
  dado da venda e fica em cada dia (premissa 14). _(13/10, quarta rodada — 1c-Q10.)_ A 1b também
  manda ao Casting o sino de tirar os escalados e avisá-los pelo WhatsApp (kind
  `evento.cancelado_escala`, nome provisório da 1b — _costura de 13/10, quarta rodada_;
  pendência da 1c); este item não manda nada e não depende da 1c-Q12 (o e-mail ao lado do
  WhatsApp — _quinta rodada: = A, continua; a remoção pelo Casting no cancelado não manda o
  segundo_).
- **1c (sinalizar cancelados)** e **2a (solicitar cancelamento)** — mexem no cabeçalho e na faixa
  do evento; `ResumoSection.tsx` em trechos diferentes. _(Segunda rodada de 06/10.)_ A regra geral
  das respostas à 1c — o cancelado não aparece no portal, no calendário nem em outra lista
  (1c-Q2, 1c-Q4) e recusa escalar ou convidar (1c-Q5) — já é a deste item no portal: a lista sai
  com o evento. No ERP, a lista congelada com 409 nas escritas (premissas 12 e 31) ~~segue a
  **1c-Q7, aberta** ("a tela do cancelado fica só para consulta?"), que cita esta lista pelo nome
  e diz que o desenho daqui é o da A: com a A ou a C, a regra geral coincide com o 409
  `cancelado` daqui; com a B, a trava fica como exceção deste item (premissa 31).~~ _(13/10)_ é a
  **1c-Q7 = A** (só consulta, menos os dados de venda): a trava geral da 1c cobre os cinco
  endpoints do evento daqui, com o mesmo motivo; quem subir depois os põe na lista dela. A 2a pode
  acrescentar uma coluna ~~(2a-Q2 = B ou C)~~ _(conferência de 13/10: acrescenta — 2a-Q2 = B,
  respondida; a migration da 2a tem duas colunas)_: mesma fila de `down_revision`. Com a 2a-Q4 = C
  ~~(o recomendado lá)~~ _(respondida em 13/10)_, a 2a
  também mexe em `_role_summary` (`em_confirmacao` passa a incluir o pedido de cancelamento,
  `portal_ops.py:321`): mesmo arquivo, chave diferente. Sem regra em comum.
- **6a e 6b (marketing)** — os dois planos dizem migration **sim** (4 colunas e 1 coluna): mesma
  fila. Nenhum arquivo em comum.
- **1d, 3a, 5a** — nada em comum (nem arquivo, nem tabela, nem tela).
- **303 (em produção)** — reaproveita: o molde da chave opcional em `_role_summary`
  (`em_confirmacao`, `portal_ops.py:318-321`), a convenção de hora de parede, o índice parcial
  declarado também no modelo (`models.py:244-250`). **Não altera** `sumico_ops`, `cancel_ops`
  nem `_clear_event_side_tables`: a lista sai por cascade e não torna o evento "não vazio". Evento
  marcado continua com lista (D24: o portal mostra "em confirmação" ao lado).
- **302 (em produção)** — reaproveita o molde da página do figurino, a `RoleLine`, o teste de "a
  consulta da agenda não cresce" e a regra de campo opcional entre backend e bundle.
- **Regra de migration**: nunca dois arquivos com o mesmo `down_revision`. A cabeça hoje é
  `a7c3e91f4d28`; quando este item for implementado será a da última migration que tiver entrado
  (1b, 2b, 2a, 4a, 4c, 6a ou 6b).

## 10. Esteira e tamanho

**Nível 1** (constituição VI): migration (duas tabelas), doze endpoints novos, duas telas novas
(Administração e portal) mais um painel e uma seção, e três domínios (agenda, portal,
configuração). O PLANO já o marcava como Nível 1, tamanho G, migration sim — confirmado.

**Comandos**: `/speckit-specify` → `/speckit-clarify` (as sete dúvidas da seção 7 chegam
respondidas) → `/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo)
→ `/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões → docs → merge quando
o dono pedir.

**Estimativa**: ~70 tarefas.

| Fase | Tarefas |
|---|---|
| Verify primeiro (esqueleto, fixtures descartáveis, os 28 cenários e o 16b falhando) | ~8 |
| Migration e modelos | ~4 |
| Núcleo `checklist_ops` (leitura, cópia, personalização, marcação, janela, padrão) | ~10 |
| Regra 1 compartilhada + `_role_summary` + agenda em lote | ~4 |
| API do portal (2), do evento (5), da lista padrão (5), serializer e flag | ~14 |
| ERP: tela de Administração | ~6 |
| ERP: painel do evento e chip | ~7 |
| Portal: página da lista e seção da Agenda | ~8 |
| Portões (typecheck, ruff, telas abertas em celular e desktop, ensaio da migration) e docs | ~9 |

O que encolhe: Q1 = A tira a coluna de tipos e o seletor (−4 tarefas); Q7 = A tira o ajuste do
nome da vaga (−1). O que cresce: Q2 = C (+8, a mistura da padrão com listas já copiadas), Q5 = B
(+3, e passa a depender do 2b em produção), Q6 ≠ A (+5, tipo novo de notificação e a varredura do
prazo). Se você discordar de uma premissa nova: uma lista por coordenador em vez da premissa 24
(+6), campo de observação em vez da premissa 25 (+4). *(Revisão de negócio, 02/10: números das
perguntas atualizados; as estimativas são as mesmas.)* *(Conferência de 06/10, segunda rodada.)*
~~A **1c-Q7**, aberta, não muda o tamanho daqui em nenhuma opção (a lista do cancelado congela pela
regra geral da 1c ou pela premissa 31); só se você contestar a premissa 31 com a 1c-Q7 = B as
cinco escritas deixam de recusar o cancelado (−1).~~ _(13/10)_ A **1c-Q7 = A** não muda o tamanho
(~80): a lista do cancelado congela pela trava geral da 1c, como o desenho já previa.

*(Crítica de completude, 02/10.)* A tabela acima não contava o que a 4.2–4.5 ganharam depois:
verify **+2** (cenários 29–37 e o 28 ampliado); núcleo **+2** (a trava única em toda escrita,
`default_item_id` resolvido na cópia, o congelamento do ERP depois do prazo, ENSAIO e VIRTUAL);
API **+2** (as cinco chaves e os `codigo` novos no bloco; `AuditLog` na lista padrão); ERP **+2**
(somente leitura e cancelado no painel e no chip; o 409 que recarrega; movimento); portal **+2**
(404 × erro de rede, o 404 ao marcar que relê a lista, uma linha por evento, invalidar a agenda,
movimento). **~80 tarefas.** Continua G e Nível 1.

**Migration**: uma, escrita à mão (`flask db migrate` é proibido): dois `create_table`, um índice
e um índice único parcial. Não reescreve tabela existente, não tem preenchimento de dados, o
`downgrade` é dois `drop_table`. Roda no `flask db upgrade` do `startCommand`, **sem mudar o
`startCommand`**.

**Scripts no Shell do Render**: nenhum.

**Do dono, depois do deploy**: escrever a lista padrão em Administração → "Lista do coordenador"
(PLANO, "O que é do dono"). Até lá nada aparece para o coordenador.

**Deploy**: com a onda 4 (4a e 4c), à noite, num push só. Backend e frontend sobem separados e
qualquer ordem é segura: sem a chave `checklist` a Agenda do portal não desenha a seção; sem
`coordenacao` o evento não desenha o painel. No minuto em que o bundle novo estiver no ar com o
servidor velho, só a tela de Administração nova mostra erro de carregamento.

*(Crítica de completude, 02/10.)* Duas pontas de operação que faltavam:

- **Celular com o portal aberto desde antes do deploy** segue com o bundle velho até recarregar
  (não há service worker no portal; o `index.html` sai `no-cache`, `frontend/server.js:175`, mas
  só vale na próxima carga). O payload novo não quebra a tela velha — ela só não desenha a seção.
  Na primeira semana, o coordenador que "não vê a lista" recarrega a página.
- **Desfazer o deploy depois que o dono escreveu a lista**: o `downgrade` (dois `drop_table`)
  apaga o texto do dono e todas as marcações, sem volta. Rollback desta feature é **só de
  código** — as tabelas ficam, inertes, até um novo deploy; `flask db downgrade` só antes de o dono
  escrever. E o revert **mantém o arquivo da migration**: o `startCommand` começa por `flask db
  upgrade` (`render.yaml:31`), e um banco numa revisão que o código não conhece faz o Alembic
  parar ("Can't locate revision") — com disco, sem sobreposição, é produção fora. O `docs/03` da
  entrada registra isso.

## 11. Conferência

### Conferência de código — 02/10/2026

Refutador de código, contra a `main` em `f6ad283` e o espelho `manto_local` (só leitura). Bloco
gravado por partes e **fechado** — as contagens estão no "Fecho", no fim. **(retomado em
02/10)**: a primeira passada foi cortada depois das seções 1, 2, 3 e 9; a segunda não refaz essas
e cobre as seções 4, 5, 6, 7 (a base de cada pergunta), 8 e 10, mais o que faltava.

**Seção 1 (PLANO)** — conferida: as cinco citações (`:95`, `:125-127`, `:142`, `:175`,
`:187-188`) batem palavra por palavra com o `docs/specs/PLANO_BACKLOG_SETEMBRO.md` **do disco**. O
arquivo está modificado e não commitado (`git status`: ` M`); no `HEAD` as linhas são outras — a
citação vale para a cópia de trabalho, que é a que todos os planos desta pasta usam.

**Seções 2.1–2.3 (portal, casting, e-mail)** — conferidas, linha a linha, em `portal_ops.py`,
`portal_rating_ops.py`, `portal_figurino.py`, `portal_auth.py`, `portal_agenda.py`,
`talent_portal/routes.py`, `casting_ops.py`, `email_service.py`, `orcamento_evento_ops.py`,
`event_ops.py`, `calendar/routes.py` e `agenda_write.py`. Refutado e corrigido:

- 2.2 e seção 6 diziam que `MAIL_SUPPRESS_SEND` é ligado "só com `FLASK_ENV=development`" → quem
  liga é `_suppress_mail` (`app/config.py:100-118`) quando o **banco é local**; `FLASK_ENV` não
  entra na conta (ele segura as threads de fundo, `app/__init__.py:927-934`).
- 2 (abertura) dizia que o `grep` por "checklist|afazer" só devolve três coisas → devolve quatro:
  faltava a folha impressa do figurino (`app/templates/figurino_print.html`, Jinja vivo).
- 2.1 dizia que `is_event_coordinator` tem um chamador (`get_figurino`) → tem dois: o endpoint
  `portal_figurino.py:46` a chama de novo. Acrescentado.
- 2.5 dizia que `site_settings` tem "só colunas escalares" → tem três colunas de texto/JSON
  (`models.py:889-893`); o que não tem é lista com linha própria. Reescrito.

Acrescentado em 2.2 (o batedor não citava): **13 dos 96 eventos futuros não têm a vaga de
Coordenador** (consulta abaixo; é a diferença 96 − 83 do N8, agora com causa e ids), e a venda
virtual cria evento sem a vaga.

```sql
SELECT e.id, e.event_type, e.start_at::date, e.created_at::date, e.source
FROM calendar_events e
WHERE e.cancelled_at IS NULL AND e.start_at >= '2026-10-01'
  AND coalesce(e.event_type,'') <> 'ENSAIO'
  AND NOT EXISTS (SELECT 1 FROM event_roles r WHERE r.event_id = e.id AND r.role_type='extra'
                  AND lower(btrim(r.character_name))='coordenador')
ORDER BY e.id;
```

**Seções 2.4–2.5 (ERP e Administração)** — conferidas em `EventDetailPage.tsx`,
`ResumoSection.tsx`, `agenda_read.py`, `agenda_write.py`, `calendar/routes.py`, `cancel_ops.py`,
`sumico_ops.py`, `models.py`, `admin_config_*.py`, `AdminSettingsPage.tsx`, `App.tsx`,
`navigation.tsx`, `formularios_admin_write.py`, `notificacoes_ops.py`, `constants.py` e a
migration `a7c3e91f4d28`: todas as linhas citadas batem. Os cinco pontos que criam evento (4.1)
são mesmo cinco (`grep 'CalendarEvent('` em `app/`), e os caminhos que apagam evento são
`_delete_event` (Excluir da 224 e `sumico_ops._apagar_vazio`, `:341-355`) mais os dois de ensaio
(`routes.py:2681`, `event_ops.py:1716`) — todos pelo ORM, então o cascade da relação nova basta.

**Seção 3 (números)** — as onze consultas rodadas de novo pelo atalho de leitura; tudo
reproduz, menos um número:

- N1 dizia "10 personagens" com "(COORD <apelido>)" → são **9** (8 nomes diferentes). Corrigido.
- Conferido à parte: os três eventos do N1 (420, 439, 408) com convite aceito e não cancelados;
  `accept_invite` (`portal_ops.py:415-422`) é o único ponto do código que grava `accepted` (N6);
  não existe tabela nem coluna de acesso do talento ao portal (N6).

**Seção 9 (vizinhos)** — conferida contra os outros planos desta pasta. Refutado e corrigido:

- "Se a 4a-Q2 for C (coordenador sem convite vê o aniversariante), ela passa a depender de
  `is_event_coordinator`" → a pergunta é a **4a-Q1**, e o plano da 4a diz que nenhuma opção usa
  `is_event_coordinator` (`4a-…md:1088-1095`). A 4a não depende da regra 1. O
  `ENCAVALAMENTO.md:198` ainda traz a frase antiga ("4a-Q2 = C … 4a junto ou depois do 4b") —
  não é meu arquivo; fica o aviso.
- 4c: "Migration 'provável não'" → o plano da 4c diz **sim** (3 colunas); e com a 4c-Q4 = B ela
  usa `is_event_coordinator` (herda a premissa 3).
- 6a/6b: "provável sim" → **sim** nos dois planos.
- 2a: faltava que, com a 2a-Q4 = C, ela mexe em `_role_summary` (`portal_ops.py:321`).
- Fila do `down_revision`: faltavam 4c, 6a e 6b na lista.

**Seção 4 (desenho) — retomado em 02/10.** Conferidas, abrindo cada arquivo, todas as linhas
citadas em 4.1–4.5: os cinco `CalendarEvent(` (`routes.py:2231`, `:2567`, `:3324`;
`event_ops.py:1649`; `virtuais_ops.py:1257`) e `_create_event_core` (`routes.py:3688`, que chama
`_create_event_row` em `:3702`; os planos 2b e 3b dizem mesmo que entram por ele);
`portal_ops.py` (`:98-111`, `:139-145`, `:268-332`, `:397-402`, `:484-491`, `:925`);
`agenda_write.py` (`:49-103`, `:106-109`; a logística é `_can_edit_event`, `:372-380`);
`agenda_read.py` (`:155-204`, `:186-192`, `:694`, `:763-768`, `:782-785`);
`casting_ops.py:458-464`; `portalHistorico.ts:6`; `lib/agenda.ts:368`;
`LogisticaSection.tsx:19` e `:375`; `ResumoSection.tsx:307`; `AdminSettingsPage.tsx:48-70`;
`navigation.tsx:460-466`; `EventDetailPage.tsx:105-124`; `PortalAgendaPage.tsx:15-17`, `:24-26`,
`:136-142`; o Princípio XIII (404 para recurso de outro dono; tabela de gates em `docs/01` §4.3)
e o V. Nenhuma linha errada. `GET /api/events/<id>` só exige login (`app/api/agenda.py:135-145`):
"todo papel que abre o evento lê" procede.

Refutado e corrigido na seção 4:

- 4.3 dizia **409** `{"code": "janela_encerrada"}` → o erro da API sai dentro do envelope de
  `json_error` (`app/api_utils.py:16-43`) e a chave que a casa usa é `codigo` (303,
  `agenda_write.py:543`). Corrigido; vale para os três 409 novos.

Acrescentado na seção 4 (o batedor não citava):

- 4.1 — `delete_user` (`app/admin/user_ops.py:417-443`): FK nova para `users` sem `ON DELETE`
  transformaria a exclusão de usuário em 500; com `SET NULL`, "NULL = veio da padrão" quebra — a
  origem do item precisa de coluna própria. E o caso "Personalizar com zero linhas a copiar".
  Consultado no espelho: das 23 FKs que apontam para `calendar_events`, só 3 são `CASCADE` e 2
  `SET NULL`; as FKs para `talents` são `NO ACTION`, menos `email_bounces` — o `ON DELETE` do
  desenho é exceção boa, não o padrão da casa, e tem de estar na migration **e** no modelo.
- 4.2 — o gêmeo da 303 de "evento vazio" (`preso_ao_evento`, `sumico_ops.py:175-204`), com a
  consequência conferida: lista com marcação nunca é apagada pelo sync; e por que o `ON DELETE
  CASCADE` do banco é necessário (limpeza em massa dos verifies, `verify_302.py:339-357`).
- 4.4 — "há coordenador escalado" (chip) tem de vir do servidor; o contrato de 4.3 não traz a
  chave, e `calcularPendencias` só tem `data.elenco` para olhar.
- Gêmeo Jinja do evento: `event_detail` (`app/calendar/routes.py:1583-1585`, `event_detail.html`)
  continua registrado no Flask, mas `/events` não está em `BACKEND_PREFIXES`
  (`frontend/server.js:253-264`) — não é superfície servida; o painel novo não ganha gêmeo, e o
  4.7 ("não tocar em `routes.py`") se mantém. O portal não tem Jinja (2.3, já conferido).

**Seção 3 — retomado em 02/10** (só o que a seção 4/7/8 me fez reabrir):

- N4 comparava `assigned_at` com `start_at` como se fossem o mesmo relógio → `assigned_at` está em
  **UTC** (`casting_ops.py:141` grava com fuso em coluna sem fuso; é o mesmo carimbo do `EventLog`,
  que `agenda_read.py:216-220` lê como UTC; no espelho, o último `assigned_at` e o `EventLog` da
  mesma escalação diferem em 24 ms), `start_at` em hora de São Paulo. Com as 3 horas descontadas:
  "mediana 2,8 dias (quartis 1,0 e 4,9), 27 de 183 (15%) depois do início" → **2,9 dias (1,1 e
  5,0), 24 de 183 (13%)**. Consulta reescrita e rodada como está no texto.
- N4 dizia que nessas escalações retroativas "a lista nunca seria marcada por ninguém" → só não
  haveria lista **durante** o evento; depois, depende da janela: 22 foram lançadas depois do fim
  (ficam sem lista aberta com a Q4 = A), 10 depois do dia seguinte (B) e 1 mais de 7 dias depois
  (C). Corrigido.
- N3: a soma dos "Futuros" sem ensaio dá 95 e o N8 diz 96 → o 96º é o evento 387 (24/12), **sem
  tipo**; acrescentado à nota. Os dois SHOWs futuros com dois coordenadores são os ids 1177 e 1326.
- N6: "69%" é por vaga (126 de 183), não por pessoa (14 de 19 avaliaram ao menos uma vez) → dito
  no N6 e corrigida a frase "69% dos coordenadores" na Q4 e na Q7 (ver "bases de dúvida" abaixo).
- N2: acrescentado que 6 das 44 vagas passadas vazias estão dispensadas (`dismissed_at`) e
  nenhuma das 69 futuras.

**Seções 5 e 6 (arquivos e verificação) — retomado em 02/10.** Conferido: os arquivos "a tocar"
que já existem, existem (`lib/adminConfig.ts`, `lib/eventDetail.ts`, `lib/agenda.ts` com
`EventoDetalhe` em `:302`, `lib/portalAgenda.ts`, as páginas e os cinco `docs/0X`); `/api` em
`BACKEND_PREFIXES` (`server.js:253-264`); o índice parcial da 303 no modelo (`models.py:244-250`);
`app/api/__init__.py` importa módulo por módulo (`:12-68`); o `verify_302` (docstring `:28-45`,
dublê do `_send` em `:108-117`, login `:143-150`, cenário 13b `:653-686`). Corrigido: as fixtures
do `verify_302` vão até `:252`, não `:249`. Acrescentado: o molde semeia a vaga de apoio com
prefixo (`:244`), nome que a regra 1 não reconhece; o 13b do `verify_302` tolera `+2` consultas e
é o verify existente que acusa se o lote da lista crescer por item; `portalHistorico.ts` não
muda; a caixa de marcar é `<input>` nativo. Outros verifies que chamam a regra 1
(`scripts/db/verify_227_portal_fotos_figurino.py:89` e `:123`, fora do git) usam
`is_event_coordinator(talento, evento)` com dois argumentos posicionais e a vaga escrita
"Coordenador": sobrevivem à premissa 3 desde que a assinatura não mude.

**Seção 7 (a base de cada pergunta) — retomado em 02/10.** Nenhuma "Resposta do dono" preenchida;
nenhuma opção nem recomendação foi mexida.

- Q1, Q2, Q5 — números batem com N3 e N8 (128/44/9, 57×20, 96, 12 e 2).
- Q3 — a logística é mesmo `_can_edit_event` (`agenda_write.py:372-380`; `routes.py:65`: Casting,
  Figurino, Comercial, Financeiro, Superadmin), e o Ensaio não está no conjunto (opção D procede).
  Fica dito para o revisor de negócio: os gates de escrita olham `current_user.roles` e **não**
  respeitam o "Ver como"; só a flag respeita (`agenda_read.py:173-175` registra o mesmo para o
  grupo) — o cenário 6 do verify testa a flag, não o endpoint.
- Q4 — os 7 dias são os de `RATING_WINDOW` (`portal_rating_ops.py:37`). **Base ajustada**: a frase
  dos 69% agora é por coordenação; a premissa 19 passou a dizer que a avaliação estica o prazo de
  quem é escalado tarde e a lista não; e o N4 agora mede o que cada opção deixa sem lista aberta
  entre as 183 coordenações de junho a setembro: A, 22; B, 10; C, 1.
- Q7 — a avaliação tem nota, comentário e sub-notas por categoria (`models.py:1560-1587`). Mesma
  troca de "69% dos coordenadores" por "69% das coordenações".
- Q8 — os 4 EducaManto futuros (354, 1321, 1322, 1323) têm a vaga "Coordenador", vazia; o 2b
  mantém a vaga (premissa 7 de lá) e cria "Produção 1…N" como `extra`. "A tela aceita a mesma
  pessoa em duas vagas" procede: `assign_role` (`casting_ops.py:61-247`) não confere, não há
  índice único em `event_roles`, e o espelho tem 24 pares evento-pessoa com duas vagas (3 futuros).
- Q6 — sem mudança (conferido na primeira passada: cinco tipos de notificação, nenhum de
  coordenador).

**Seção 8 (premissas) — retomado em 02/10.** Conferidas as que citam código: 4 (`nao_recusada`,
`portal_ops.py:98-111`), 9 (`cancelled_at` e `google_missing_since` são hora de parede de São
Paulo: `cancel_ops.py:294` e `:310`, `sumico_ops.py:222`; há **dois** `now_sp` — o de
`app/constants.py:291` é o que o `calendar` importa, o de `portal_ops.py:76` é o do portal), 10
(403 do figurino, `portal_figurino.py:11-14`), 12 (D24, `PLANO:105`), 17
(`components/EventFormBlocks/DadosEventoBlock.tsx:101-104`: SHOW, CORP, R&I, VM), 18
(`/admin/anuncio-portal`, `AdminSettingsPage.tsx:58-60`), 19 (corrigida acima). Para o revisor de
negócio: a **premissa 3** muda uma regra que já está em produção — quem vê as fichas de figurino
do elenco inteiro ("Coordenadora" passa a ver; quem recusou deixa de ver). São 2 e 0 casos, mas é
regra de negócio; pela lição da 303, pode caber como pergunta.

**Seção 10** — conferida: 12 endpoints (2 + 5 + 5), 28 cenários, a tabela soma 70 tarefas, e o
PLANO (`:142`) já dizia Nível 1, G, migration sim. Constituição VI lida (`constitution.md:112-134`).

#### Fecho — 02/10/2026

- **Afirmações conferidas**: ~215. Primeira passada (não deixou contagem; estimada pelo texto):
  ~106 citações de linha das seções 1, 2 e 9 e as 11 consultas da seção 3. Segunda passada: 85
  (≈50 citações de linha das seções 4 a 8 e 10, 12 comportamentos lidos na função, 6 decisões e
  princípios, e as bases das oito perguntas) mais 13 consultas novas no espelho.
- **Refutadas e corrigidas (13)** — primeira passada (8): `MAIL_SUPPRESS_SEND` "só com
  `FLASK_ENV=development`" → ligado por banco local; `grep` "três coisas" → quatro;
  `is_event_coordinator` "um chamador" → dois; `site_settings` "só escalares" → tem três colunas
  de texto/JSON; N1 "10 personagens" → 9; "4a-Q2 = C depende da regra 1" → é a 4a-Q1 e não
  depende; 4c "migration provável não" → sim; 6a/6b "provável sim" → sim. Segunda passada (5):
  409 `{"code": …}` → `codigo` dentro do envelope de `json_error`; N4 "mediana 2,8 dias, 27 de 183
  (15%) depois do início" → 2,9 dias, 24 de 183 (13%), porque `assigned_at` é UTC; N4 "a lista
  nunca seria marcada" → só não existiria durante o evento (sem lista aberta: 22 com a Q4 = A, 10
  com a B, 1 com a C); "69% dos coordenadores" (Q4, Q7) → 69% das coordenações (14 de 19
  pessoas); `verify_302.py:177-249` → `:177-252`.
- **Não conferidas (4)**: o fuso da sessão do Postgres de produção (a leitura "UTC" do
  `assigned_at` é por código e pela distribuição das horas no espelho — marcado no N4); o commit
  `ce7b66b` e a data 18/08 citados em 2.2 (herdados da primeira passada; não reabri); o
  comportamento das telas novas e da concorrência do `garantir_copia` (dois coordenadores
  marcando ao mesmo tempo) — desenho, só se prova rodando o app; a produção (o espelho é de
  30/09: os números da seção 3 valem para essa data).
- **Acrescentado** (o que faltava): 13 eventos futuros sem a vaga e a venda virtual sem
  coordenador (2.2, primeira passada); `delete_user` × FK de `created_by_user_id` e a coluna de
  origem (4.1); "Personalizar" com zero linhas (4.1); `preso_ao_evento` da 303 e o porquê do
  `ON DELETE CASCADE` no banco (4.2); os dois relógios — `done_at` em hora de São Paulo,
  `EventLog.created_at` em UTC (4.2); a chave do servidor para o chip (4.4); o gêmeo Jinja
  `event_detail`, que não é superfície (bloco acima); o evento 387 sem tipo (N3) e as vagas
  dispensadas (N2); a diferença de janela para a avaliação (premissa 19); os cuidados com o
  molde do `verify_302` e o verify 227 (seção 6); `portalHistorico.ts` e a caixa nativa (seção 5).
- **Bases de dúvida que mudaram** (para o revisor de negócio): **Q4** (frase dos 69%, premissa 19
  e o N4 refeito — 22, 10 e 1 coordenações sem lista aberta com A, B e C; a pergunta ainda não
  cita esses números no "Por que importa"); **Q7** (frase dos 69%); **Q2** e a premissa 17 (o 96º
  evento futuro não tem tipo). Fora da seção 7: a premissa 3 (regra do figurino em produção) e o
  "Ver como" nos gates de escrita (Q3).

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, `main` em `f6ad283`, espelho `manto_local` só leitura (atalho `READ ONLY`).
Lidos: este arquivo inteiro (com a conferência de código acima) e o
`docs/specs/PLANO_BACKLOG_SETEMBRO.md` (D1–D36, premissas, ondas, "o que é do dono"). Bloco gravado por
partes; o fecho (contagem) vem no fim. Nenhuma "Resposta do dono" estava preenchida.

**1. Decisões (D1–D36, o que o dono contrariou, respostas de 30/09).** A D13 e a premissa da
triagem para ela governam o item. Conferido contra o desenho: a lista padrão é do Superadmin, numa
tela do ERP; a feature sobe vazia; a produção personaliza por evento e vê o que foi marcado; **quem
marca é o coordenador, no portal** (o que o dono contrariou — nenhuma pergunta oferece a produção
marcando por ele); usa `is_event_coordinator`, sem 6ª regra. Evento marcado "sumiu do Google"
segue a D18 e a D24 (continua na agenda, lista funcionando). A resposta de 30/09 sobre a vaga
automática do técnico de som não é contrariada: o desenho não mexe em `pode_excluir` nem em
`preso_ao_evento`. Dinheiro, comissão, cancelamento e relatórios não são tocados — D2–D4, D14–D16,
D20, D22–D36 não se aplicam.

Um ponto em que uma pergunta encostava na decisão, corrigido: a antiga **Q5** oferecia "uma lista
por coordenador" (opção C). A D13 diz "personalizável **por evento**" — a lista é do evento. A
pergunta saiu e a proposta ficou como **premissa 24**, citando a D13.

**Numeração.** A seção 7 passou de oito para sete perguntas. O bloco "Conferência de código"
acima fala das dúvidas pelos números **antigos**; a correspondência é:

| Antes | Agora |
|---|---|
| Q1 (lista por tipo de evento) | **Q1** (texto sem jargão) |
| Q2 (mudança na lista padrão × eventos na agenda) | **Q2** |
| Q3 (quem personaliza no ERP) | **Q3** (ganhou os números do N7) |
| Q4 (até quando marca) | **Q4** (ganhou os números do N4 e o corte da opção D) |
| Q5 (dois coordenadores) | saiu — a D13 responde; virou a **premissa 24** |
| Q6 (sino para a produção) | **Q6** |
| Q7 (observação do coordenador) | saiu — escopo que a D13 não pede; virou a **premissa 25** |
| Q8 (EducaManto) | **Q5** (reescrita) |
| — (era a metade (b) da premissa 3) | **Q7** (vaga escrita "Coordenadora") |

Arquivos de fora que ainda usam os números antigos (este revisor só edita este arquivo — a lista
única e o encavalamento precisam ser regerados): `DUVIDAS.md` (`:18`, "8 dúvida(s)", e o bloco
do 4b a partir de `:589`); `ENCAVALAMENTO.md` (`:24`, `:196` e `:378` dizem "4b-Q8" para o
EducaManto — agora é **4b-Q5**; `:28` diz 8 dúvidas; `:298` diz "dois ajustes" na regra do
coordenador — agora é um ajuste e a Q7; `:363`, "4b-Q6 ≠ A", continua certo); o plano do 2b
(`:1428`, "4b-Q8"); o plano da 4c (`:1032-1034` e `:1244`, "os dois ajustes" da premissa 3).

**2. Cada pergunta da seção 7.**

- **Q1 — mantida.** Negócio (escopo e o que cada coordenador vê); nem o código nem o espelho
  respondem. Só linguagem: "espelho" e "uma coluna e um filtro" saíram do texto.
- **Q2 — mantida.** É "o que acontece com o que já existe" para os 96 eventos futuros. Só
  linguagem ("a feature sobe"). O que acontece com os eventos **passados** não é pergunta: virou
  a premissa 27 (item 3 abaixo).
- **Q3 — mantida.** A premissa da triagem diz "a produção", que não é papel do sistema; só o dono
  sabe quem é. Ganhou a contagem de usuários ativos por papel (N7). O "Ver como" nos gates de
  escrita, apontado pela conferência de código, é técnico e não muda a pergunta.
- **Q4 — mantida, números acrescentados.** A conferência de código refez o N4 e avisou que a
  pergunta não citava o efeito: agora cada opção diz em quantas das 183 coordenações a lista nem
  abriria (22, 10, 1). A opção D ("sem prazo") escondia uma consequência: sem prazo, todo evento
  já coordenado (187, N9) viraria lista em aberto; a opção agora diz que só vale do dia da
  publicação em diante.
- **Q5 (antiga) — saiu.** Ver item 1: a D13 já diz que a lista é do evento. Com 12 eventos
  passados e 2 futuros com dois coordenadores, "só quem marcou desmarca" e "uma lista por pessoa"
  eram opções sem pedido. Premissa 24.
- **Q5 (antiga Q8, EducaManto) — mantida, reescrita.** É a pergunta que o plano do 2b deixou para
  cá (premissa 7 de lá) e só o dono sabe como um musical é coordenado. O "por que importa" falava
  em "a regra precisa aprender isso num lugar só" (técnico) e a recomendação dizia "hoje não há
  nenhum caso de pessoa em duas vagas" — a conferência de código achou 24 pares evento-pessoa com
  duas vagas; a frase saiu. A opção B agora diz o efeito que ela escondia: quem está em
  "Produção" passa a ver também as fichas de figurino do elenco inteiro (é a mesma regra).
- **Q6 — mantida.** Escopo de aviso; o dono já mostrou que aviso é assunto dele (D21). A opção B
  passou a dizer que depende de haver prazo (Q4).
- **Q7 (antiga, observação) — saiu.** Oferecia escopo que a D13 não pede, com recomendação "não";
  o relato do coordenador já tem lugar (avaliação do evento). Premissa 25, com o custo de mudar
  de ideia depois (seção 10).
- **Q7 (nova) — era premissa.** Ver item 3.

**3. Regra de negócio escondida nas seções 4 e 8.**

- **Premissa 3, metade (b) — virou a Q7.** "A vaga escrita 'Coordenadora' passa a contar" muda
  quem vê as fichas de figurino do elenco inteiro, regra em produção; a conferência de código já
  tinha avisado. Pela lição da 303, vai como pergunta, com a proposta como recomendado (B). A
  seção 5, o cenário 25 e a seção 9 passaram a citar a Q7.
- **Premissa 3, metade (a) — fica premissa.** "Convite recusado deixa de contar" não é regra
  nova: é a definição que o portal usa em toda parte (`nao_recusada`, `portal_ops.py:98-111`,
  "a definição de 'esse trabalho é seu' que vale no sistema inteiro") e que `get_figurino` já
  exige para entrar (`:530-536`). O furo só alcança quem recusou a coordenação e tem outro cargo
  no mesmo evento — zero casos. O texto da premissa agora diz isso.
- **4.1, "evento sem linha segue a padrão ao vivo" — corrigido, premissa 27.** Como estava, a
  regra valia também para evento que já passou: no dia em que o dono escrevesse a lista, os 187
  eventos passados com coordenador (N9, consulta nova) ganhariam o chip "Coordenação 0/12" na
  faixa de pendências — `calcularPendencias` (`ResumoSection.tsx:307`) não filtra evento passado
  —, sem ninguém poder marcar (a janela fechou e a produção não marca). "Ao vivo" agora só vale
  com a janela aberta; evento passado sem linha fica sem lista. Cenário 16b acrescentado ao verify.
- **4.7, "não condicionar nada à lista" — virou premissa explícita (26).** Decide que a lista não
  segura cachê nem fechamento e não prende o evento no sync. É o estado de hoje (nenhuma regra
  muda), por isso não é pergunta; mas estava só na lista do "não fazer", fora do que o dono lê.
- **4.3, "todo papel que abre o evento lê" — virou premissa explícita (28)**, dizendo que inclui
  o Revendedor EducaManto (o endpoint do evento só exige login, e ele já recebe elenco e
  logística). A 4a restringiu o bloco dela à equipe interna por causa da D11; aqui não há
  decisão equivalente nem dado de cliente.
- **Premissa 4 (vê desde a escalação, mesmo sem aceitar) — fica premissa**, pela mesma regra
  `nao_recusada`. Ganhou uma nota: é o contrário da D11 (4a), de propósito; 194 das 199
  coordenações passadas tinham convite aceito.
- **Premissa 5 (a produção não marca pelo ERP) — fica**: é o que o dono decidiu ao contrariar a
  triagem. **Premissa 6** (item marcado não se edita): consequência dela; depois que a janela
  fecha, o item marcado fica congelado — é histórico, não mexe em dinheiro.
- **Premissa 22 (nenhum e-mail, o convite não muda) — fica**: a D13 descreve o coordenador
  abrindo o portal. Considerei perguntar se o convite deveria citar a lista; não perguntei porque
  são 19 pessoas desde junho (N5), que o dono avisa por fora, e acrescentar a frase depois é uma
  correção pequena.
- **4.4 — acrescentado** o estado "Nenhum coordenador escalado neste evento" no painel: é o que
  faz a produção perceber a vaga escrita com nome que a regra não reconhece (base da Q7).

**4. Perguntas que faltavam.** Percorridas as histórias do desenho (o dono escreve a lista; a
produção personaliza; o coordenador marca; a produção lê; eventos que já existem; dinheiro;
relatórios). Nenhuma pergunta nova além da Q7:

- *Evento sem coordenador* — o espelho responde (N9, novo): 172 dos 192 eventos de junho a
  setembro tiveram coordenador (R&I 115/119, SHOW 42/43); só o corporativo fica pela metade
  (9/17). A D13 é sobre o coordenador; sem ele, não há lista para marcar. Fato, não pergunta.
- *Eventos passados* — premissa 27 (acima).
- *Dinheiro e relatórios* — nada muda (premissa 26).
- *O que o elenco vê* — só o coordenador vê a lista (premissa 4); o resto do elenco, não.

#### Fecho — 02/10/2026 (revisão de negócio)

- **Perguntas**: eram 8, ficaram **7** (Q1–Q7, sem buracos, da que mais muda a entrega para a
  que menos muda).
- **Saíram da seção 7 (2)**: antiga Q5 (dois coordenadores → premissa 24, a D13 responde) e
  antiga Q7 (observação → premissa 25).
- **Virou pergunta (1)**: metade (b) da premissa 3 → Q7.
- **Viraram premissa explícita (5)**: 24, 25, 26, 27, 28.
- **Acrescentadas do zero**: nenhuma.
- **Conflito com decisão corrigido (1)**: a opção "uma lista por coordenador" contra a letra da
  D13. **Defeito de regra corrigido no desenho (1)**: a lista padrão projetada sobre eventos
  passados (4.1).
- **Consultas novas no espelho (2)**, as do N9. Código reaberto: `portal_ops.py` (`:98-145`,
  `:476-545`), `agenda_read.py` (`:155-204`, `:694-900`), `ResumoSection.tsx` (`:295-345`,
  `:420-467`), `producao_ops.py:172-177`.
- **Não conferido**: se as três pessoas das vagas "Coordenadora"/"Coordenar" de agosto chegaram a
  abrir a ficha de figurino (não há registro de acesso ao portal, N6) — a Q7 diz "pela regra de
  hoje", não "aconteceu".

### Crítica de completude — 02/10/2026

Crítico de completude, `main` em `f6ad283`, espelho só leitura. Pergunta única: o que falta para
o plano virar spec sem surpresa. Nada do que existe foi reescrito; cada lacuna abaixo foi gravada
na seção indicada assim que conferida no código. Bloco gravado por partes (o fecho vem no fim).

**(retomado em 02/10)** A primeira passada foi cortada depois de gravar só o bloco "Acrescentado
pela crítica de completude" da seção 4.2 (sete itens: uma trava para toda escrita; o molde
`save_logistics` que manda e-mail; nenhuma escrita no Google; `AuditLog` na lista padrão; o
`EventLog` lido só pelo Superadmin; venda virtual; evento sem data). Ela apontava para uma
"premissa 30" e para um "cenário 28 cobrindo as cinco escritas do ERP" que não chegou a escrever.
Não refiz esses sete; a retomada escreve o que eles prometiam e passa pelo resto da lista.

**Lacunas preenchidas:**

- *(primeira passada, 4.2)* Os sete itens acima — registrados aqui sem repetir o texto.
- **4.2 — concorrência entre dois celulares**: `default_item_id` resolve para a linha já copiada
  (senão o segundo coordenador recebe 404 no meio do evento).
- **4.2 — a produção também para quando o prazo fecha** (409 `janela_encerrada` nas cinco
  escritas do ERP; premissa 31): sem isso a premissa 27 era furável pelo ERP.
- **4.2 — o lote da agenda**: `past` não tem limite (`portal_ops.py:379-386`); o lote só olha
  evento com janela aberta e conta por `GROUP BY`; a lição do `selectinload` de backref.
- **4.2 — cancelamento não se desfaz** e o elenco fica no evento: base para o painel e o chip.
- **4.3 — cinco chaves que faltavam no bloco `coordenacao`** (`tem_coordenador`, `aberta`,
  `fecha_em`, `sem_lista`, `somente_leitura`): o 4.4 e a premissa 27 dependiam delas e o contrato
  não as trazia; mais o 409 `janela_encerrada` e o `codigo: "cancelado"` (o da 303) nas escritas
  do ERP, e o 409/404 de ENSAIO e VIRTUAL (premissa 30).
- **4.4 — evento cancelado**: a faixa de pendências não filtra cancelado e `can_edit_event`
  continua verdadeiro nele; chip e botões passam a obedecer a `somente_leitura`.
- **4.4 — tela velha**: o 409 de estado recarrega o evento (molde `useDevolverAoGoogle`).
- **4.4 — Princípio XI** (Framer Motion com `useReducedMotion`), que o desenho não citava.
- **4.5 — erro de rede ≠ "não é seu"**: o molde do figurino diz "Você não está escalado" para
  qualquer erro; a página nova separa 404 de queda de rede (`ErroDeCarregamento`).
- **4.5 — 404 ao marcar** relê a lista para distinguir item tirado de acesso perdido.
- **4.5 — invalidar a agenda** depois de marcar; **uma linha por evento** na seção; horas sem
  fuso pelo `lib/format.ts`; Princípio XI e o `<label>` de 44 px.
- **5 — declaração `RBAC`** no docstring dos dois módulos novos e uma linha **por endpoint** na
  tabela de gates do `docs/01` §4.3 (constituição XIII).
- **6 — cenário 28 completado** (as dez escritas do ERP, não só a marcação, e nenhum
  `change_description`) e **nove cenários novos (29–37)**: ENSAIO/VIRTUAL; "Personalizar" com
  zero linhas; corrida produção × coordenador nas duas ordens e com duas threads;
  `default_item_id` depois da cópia; exclusão de usuário; `AuditLog`; prazo e cancelamento no
  ERP; Financeiro, Figurino, Revendedor e **Marketing** (papel de `RoleName` que a lista de
  papéis do verify esquecia); duas vagas no mesmo evento. Mais cinco estados na tela aberta.
- **8 — premissas 29, 30 e 31**: quem mexeu na lista e quem lê esse rastro; ensaio e pedido
  virtual sem lista (a "premissa 30" que a primeira passada citava e não existia); a lista congela
  para a produção também, depois do prazo ou do cancelamento.
- **8 — nota na premissa 14** com o custo num grupo comercial (evento 319: 14 eventos no mesmo
  dia; 2 dos 22 satélites dividem o coordenador com o principal), consulta nova no espelho.
- **4.6 — docs que faltavam**: invariantes do congelamento e de ENSAIO/VIRTUAL no `docs/04`;
  estados do painel e da página no `docs/02`; rollback só de código no `docs/03`; e uma dívida
  nova no `docs/05` (o texto que mente na ficha de figurino do portal quando a rede cai).
- **10 — estimativa refeita**: +10 tarefas pelo que 4.2–4.6 ganharam depois da tabela → ~80.
- **10 — operação**: celular com o bundle velho aberto; rollback é só de código, porque o
  `downgrade` apaga o texto do dono, e o revert tem de manter o arquivo da migration
  (`render.yaml:31` começa por `flask db upgrade`).

**Passado pela lista e sem lacuna** (conferido no código; nada acrescentado):

- *Pagamento programado/recorrente* — não se aplica: a lista não toca dinheiro (premissa 26).
- *Público* — nenhuma superfície nova fora de `/api`; os endpoints do portal dão 401 sem sessão
  (cenário 17). Não há "entrar como talento": `session["talent_id"]` só é gravado pelo login
  (`portal_auth.py:93`), então ninguém do ERP marca pelo coordenador por esse caminho.
- *Gêmeos Jinja* — nenhum servido: `/events` e `/admin` não estão em `BACKEND_PREFIXES`
  (`server.js:253-264`); exclusão de usuário e de evento por qualquer caminho é coberta pelo
  `ON DELETE` do banco.
- *Evento que veio do Google* — o sync só reimpõe o tipo quando o título muda
  (`routes.py:2278-2285`; premissa 13) e só remove vaga `character` (`event_ops.py:268-286`), nunca
  a do coordenador. Não há mescla de eventos no código.
- *Exclusão de talento* — só o cadastro pendente é apagado (`reject_talent_record`,
  `talent_ops.py:327-339`); `done_by_talent_id` com `SET NULL` cobre.
- *Perguntas novas para o dono* — nenhuma: o que faltava era técnico ou consequência da D13 e das
  premissas 27 e 5. O custo no grupo comercial foi como nota, não pergunta, porque a D13 diz "por
  evento".

#### Fecho — 02/10/2026 (crítica de completude)

- **Lacunas preenchidas**: 7 da primeira passada (4.2) + 18 da retomada, em 4.2, 4.3, 4.4, 4.5,
  4.6, 5, 6, 8 e 10. Nenhuma pergunta nova na seção 7; três premissas novas (29, 30, 31) e uma
  nota na 14.
- **Consultas novas no espelho (2)**: eventos de grupo com e sem coordenador, por papel no grupo;
  satélite × coordenador do principal.
- **Não conferido**: a corrida com duas threads (cenário 31) só se prova rodando; o
  comportamento do Framer Motion e do `<label>` só na tela aberta.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`, código por `git show HEAD:` e nada rodado. Lidos: este plano inteiro; o
bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`); a seção 7
da 1c (Q2, Q4, Q5) e da 1b (Q5, Q11). Nenhuma dúvida deste plano foi respondida (as sete "Resposta
do dono" seguem em branco). Este plano não tinha bloco da primeira rodada; das respostas daquela
vez, nenhuma passa por aqui.

**Respostas que pesam neste plano, e onde:**

- **1c-Q4** (o cancelado não aparece no portal, no calendário nem nas outras telas) e **1c-Q5 =
  B** (o cancelado recusa escalar ou convidar). **A lista de um evento cancelado some ou congela?
  Os dois, cada um num lado:** some do portal (sai da seção "Listas do coordenador" com o evento;
  a página responde 404 — conferido que `get_agenda` e `get_historico` já tiram o cancelado,
  `app/talent_portal/portal_ops.py:355`, `:913`) e congela no ERP (só leitura, sem chip nem
  botões, 409 `cancelado` nas escritas; a tela do cancelado só se abre pela página de
  Cancelamentos). Ninguém novo é escalado no cancelado, então ninguém ganha acesso à lista
  congelada. Nenhum sino sai para cancelado em resposta nenhuma da Q6. O desenho já era esse; o
  plano ganhou o que faltava dizer — resumo, 4.2, premissa 12, cenário 22, seção 9 ("1c").
- **1b-Q11 = B** (e-mail aos escalados em todo cancelamento) — o coordenador escalado recebe o
  e-mail "Sua participação neste evento foi cancelada" (aceito ou pendente; quem recusou, não),
  mandado pela 1b; o e-mail não cita a lista e este item continua sem e-mail próprio (premissa 22
  de pé) — premissa 12, 4.2, seção 9 ("1b").
- **1b-Q5 = B** (só o 1º dia cancelado passa a venda ao dia seguinte) — a lista é de cada dia
  (premissa 14): a do dia cancelado congela, a dos outros segue (premissa 12, seção 9).
- Sem efeito aqui, conferidas: 1b-Q7 a Q10, 1c-Q1, 1c-Q2 (nenhuma lista de escolha deste item
  mostra evento), 1d-Q2, 3a-Q4, 3b-Q1 e 3b-Q4.

**Perguntas reescritas:** nenhuma — a base das sete não mudou (a Q6 não precisava de frase: a
regra "cancelado não gera aviso" vale em todas as opções e foi para a premissa 12). **Perguntas
novas:** nenhuma.

**Texto velho corrigido:** nenhum; nada no plano descrevia o cancelado de outro jeito.

**Tamanho:** G, ~80 tarefas, sem mudança (o cenário 22 ganhou afirmações, não tarefa).

**Para quem consolida:** nada a regerar no `DUVIDAS.md` (nenhuma pergunta mudou).

**Contagem:** 4 respostas com efeito (1c-Q4, 1c-Q5, 1b-Q11, 1b-Q5), todas confirmando o desenho;
0 perguntas reescritas ou novas; 1 premissa ampliada (12); 1 cenário ampliado (22); 0 linhas
"Resposta do dono" ou "Leitura" tocadas.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor de fidelidade, só este arquivo. Lidos: o plano inteiro; as respostas das duas rodadas; a
seção 7 da 1c (Q2, Q4, Q5 respondidas; **Q6 e Q7 abertas**, nascidas da segunda rodada) e as
premissas 28–32 e a seção 9 dela; a 1b-Q11 e o desenho do aviso (`1b:1062-1077`). Código por
`git show HEAD:` (`portal_ops.py:350-355`, `:908-916`; `casting_ops.py:150-161`;
`email_service.py:341-370`). As sete "Resposta do dono" seguem em branco, numeração Q1–Q7
intacta, nenhuma "Leitura" tocada.

**Infidelidade corrigida (1).** O plano apresentava o congelamento da lista do cancelado **no
ERP** como decidido ("as respostas à 1c confirmam o desenho"), quando nenhuma resposta o decide:
é exatamente o que a **1c-Q7, aberta**, pergunta ("a tela do cancelado fica só para consulta?"),
e ela cita esta lista pelo nome; a seção 9 da 1c (`:2090-2093`) diz que o desenho daqui é o da
1c-Q7 = A e que, com a B, a 4b decide se mantém a trava como exceção. Agora marcado como
seguindo a 1c-Q7 no resumo do topo, no cabeçalho, na 4.2, na 4.3, no cenário 22, nas premissas
12 e 31, na seção 9 ("1c") e na 10 (sem efeito no tamanho). O lado do **portal** (a lista some
com o evento) continua decidido: vem da 1c-Q4 e do código.

**Interpretação além da resposta, corrigida (1).** "A tela do evento cancelado, pela 1c-Q4, só se
abre pela página de Cancelamentos" (4.2 e premissa 12) — a 1c-Q4 não diz isso; a 1c a deixa
abrir pela página, pelo card "Cancelamentos do período", por link direto e pelo sino (premissas
28 e 32 de lá; quem abre evento hoje continua abrindo). Reescrito.

**Restos e imprecisões corrigidos (4).** (1) Premissa 12: quem recebe o e-mail do cancelamento
era "convite aceito ou pendente" — o molde da 1b (`casting_ops.py:150-161`) só exclui quem
recusou; a vaga com convite ainda não enviado também recebe (2 vagas futuras de coordenador
assim, N2). (2) Premissa 12: a razão de "nenhum sino para cancelado" dependia do congelamento
(1c-Q7); passou a ser a que vale em qualquer resposta — no portal ninguém mais marca (1c-Q4).
(3) "1º dia de um grupo" e "passa a venda ao dia seguinte" → "1º dia de uma venda de vários dias"
e "ao próximo dia que fica", as palavras da 1b-Q5 = B (premissa 12 e seção 9). (4) 4.2: a página
da lista responde 404 pela regra de 4.3, não "porque `get_agenda` tira o cancelado" (isso explica
só a saída da seção da Agenda).

**Perguntas:** nenhuma nova nem reescrita — a escolha entre lista congelada e editável no
cancelado já é pergunta (1c-Q7) e não se duplica aqui; as bases das sete não mudaram. O bloco
"Respostas do dono aplicadas" acima fica como registro do que o agente fez; onde ele diz "o
desenho já era esse" e "a tela do cancelado só se abre pela página de Cancelamentos", vale a
correção deste bloco.

**Plano fiel:** sim, depois destas correções.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código, git e banco não precisaram ser abertos (nenhuma
citação `arquivo:linha` nova). Nenhuma dúvida daqui foi respondida; as sete "Resposta do dono"
seguem em branco e nenhuma linha "Resposta do dono" ou "Leitura" foi tocada. Marcas no corpo:
"(13/10)"; texto superado riscado._

**1c-Q7 = A, com os dados de venda editáveis** ("dados de venda ainda devam poder ser editados,
porque podemos alterar valores e inserir pagamentos de multas, mas de resto melhor não dar para
mexer"). A lista do coordenador não é dado de venda: **no cancelado ela congela no ERP** —
personalizar, acrescentar, corrigir, tirar e voltar à padrão respondem 409, e a lista se lê com
quem marcou o quê, sem chip nem botão. O desenho já era esse; saíram os condicionais ("segue a
1c-Q7, aberta"; "com a B, fica como regra própria") no cabeçalho, no resumo, na 4.2 (duas
passagens), no contrato dos endpoints, no cenário 22, nas premissas 12 e 31, na seção 9 (1c) e na
seção 10. O 409 é a **trava geral da 1c**: os cinco endpoints do evento daqui entram na lista de
escritas que ela cobre, com o mesmo envelope e motivo (quem subir depois acrescenta). A premissa
31 ficou só com a metade "do prazo" como premissa; a do cancelamento é decisão do dono.

**Conferidas e sem efeito aqui**: 1c-Q6 = A (sem "Mostrar cancelados"; o plano não tinha o botão);
2a-Q4 = C (o elenco vê "Evento em confirmação" enquanto o pedido espera — a lista segue aberta ao
coordenador, porque o evento não foi cancelado; o `em_confirmacao` da 2a em `_role_summary` já
estava na seção 9); 2a-Q1 a Q3, Q5 e Q6; 1b-Q12 e Q13; 3b-Q2, Q3, Q7 e Q8 — nada na lista, no
portal nem na Administração.

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual, G, ~80 tarefas.
**Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q7, abertas)._

- **Lista congelada no cancelado (1c-Q7 = A, com os dados de venda editáveis) — fiel.** A 1c-Q7
  citava "a lista do coordenador (4b) congela e só deixa ler" e o dono escolheu A, com exceção só
  para valores e pagamentos da venda. Cabeçalho, resumo, 4.2, contratos, cenário 22, premissas 12
  e 31 e seções 9 e 10 sem condicional restante.
- **Resto corrigido (seção 9, 2a)**: "A 2a pode acrescentar uma coluna (2a-Q2 = B ou C)" e "Com a
  2a-Q4 = C (o recomendado lá)" ainda liam como abertas duas perguntas respondidas em 13/10
  (2a-Q2 = B — a migration da 2a tem as duas colunas; 2a-Q4 = C). Riscado e marcado.
- **1c-Q6 = A** e **2a-Q4 = C** (a lista segue aberta ao coordenador enquanto o pedido espera) —
  fiéis.

**Resumo**: nenhuma infidelidade; 1 resto (2a-Q2/Q4 como abertas na seção 9); nenhuma pergunta
ajustada. Fiel: sim.

### Respostas do dono aplicadas — 13/10/2026 (quarta rodada)

_Só este arquivo (Edit; este bloco acrescentado ao fim); código e banco não abertos (nenhuma
citação `arquivo:linha` nova — o desenho da tabela é o da seção 4.2 deste plano). Lido o plano 1c
(Q10, Q12, Backend item 11 e Frontend item 13). Nenhuma dúvida daqui respondida; numeração
igual. Marcas no corpo: "(13/10, quarta rodada — 1c-Q10)"._

- **1c-Q10** (fluxo novo: o cancelamento pede ao Casting que tire os escalados e os avise pelo
  WhatsApp; tirar da escala no cancelado continua possível) — **mexe pouco, e no ERP**. O que a
  4b dizia do cancelado continua de pé (a lista some do portal; no ERP congela, só leitura, 409
  `cancelado` nas cinco escritas). Mas a 4b se apoiava em "o elenco continua nele" para o painel
  e o chip: agora o elenco continua **até o Casting tirá-lo**. Conferido no desenho: quem marcou
  fica em `done_by_talent_id`/`done_by_name`, não na vaga — tirar o coordenador não apaga a
  autoria. Ajustado o mínimo: 4.2 ("Cancelamento não se desfaz"), 4.4 (no cancelado, "Evento
  cancelado" vem antes de "Nenhum coordenador escalado": a tela mostra a lista congelada mesmo
  com `tem_coordenador: false`), premissa 12 (o coordenador fica sabendo também pela mensagem do
  Casting no WhatsApp; o e-mail ao lado é a 1c-Q12, aberta), seção 9 (1b) e o cenário 35 (uma
  asserção: cancelado com afazer marcado e coordenador tirado → itens com `done_by_name`,
  `somente_leitura: true`). Este item não manda aviso nenhum e não depende da 1c-Q12.
- **Conferidas, sem efeito aqui**: 1c-Q8, Q9 e Q11 (venda, motivo e vendedor do cancelado — a
  lista não é dado de venda, segue congelada pela 1c-Q7); 1b-Q15 (cada dia tem a sua lista,
  premissa 14); 6a-Q9; 1e-Q1/Q2; 3a-Q7; 3b-Q5/Q9; 2a (o pedido pendente não chama o Casting —
  a lista segue viva enquanto ele espera, como a 2a-Q4 = C já deixava).

**Perguntas**: nenhuma nova, nenhuma reescrita. **Tamanho**: igual (~80 tarefas; uma asserção a
mais no cenário 35). **Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (quarta rodada)

_Revisor de fidelidade; só este arquivo, com Edit; linhas "Resposta do dono"/"Leitura" intactas;
numeração igual. Lidas a 1c-Q10 e a 1c-Q12 no plano 1c._

- **1c-Q10 — aplicada no mínimo, fiel.** O plano tirou a única premissa que a resposta quebrou
  ("o elenco continua nele" → "até o Casting tirá-lo") e mostrou que a autoria das marcações não
  depende da vaga; o resto é ordem de estados na tela do cancelado (padrão de tela, sem dinheiro
  nem permissão nova) e uma asserção no cenário 35. Não decide quem tira da escala, nem o e-mail
  do cancelamento ao lado do WhatsApp, nem o de remoção: os dois aparecem como a **1c-Q12,
  aberta** (premissa 12, seção 9); a multa ao elenco não toca a lista. A frase de hoje sobre o
  e-mail de remoção (seção 2) é fato do sistema no evento vivo. Nada corrigido.
- **Fiel**: 1c-Q7/Q8/Q9/Q11, 1b-Q15 (premissa 14), 2a (pedido pendente não chama o Casting),
  6a-Q9, 1e, 3a-Q7, 3b — sem efeito aqui.

**Resumo**: 0 infidelidades, 0 decisões viradas pergunta, 0 restos, nenhuma pergunta nova. Fiel:
sim.

### Costura entre planos — 13/10/2026 (quarta rodada)

_Conferência cruzada dos 14 planos depois da quarta rodada (blocos de 13/10 da seção 11 e seção
9, nos dois lados). Linhas "Resposta do dono"/"Leitura" intactas; as sete dúvidas seguem abertas,
sem mudança._

- **O sino ao Casting por nome** (seção 9, 1b): `evento.cancelado_escala`, o nome provisório da
  1b, o mesmo na 1c, 2a e 4a. Este item não manda aviso e não o lê.
- **Conferido sem mudança**: a **1c-Q12** citada como aberta (o e-mail ao lado do WhatsApp), igual
  à 1b, 1c, 2a e 4a; este item não depende dela. O recado da 1c (o coordenador também sai da
  escala; a lista congelada guarda `done_by_name` e não lê a vaga de hoje) bate com a seção 4 e o
  cenário 35 daqui. As perguntas novas da rodada (1b-Q16, Q17, 1e-Q4 a Q6, 3a-Q8) não tocam a
  lista.

### Respostas do dono aplicadas — 13/10/2026 (quinta rodada)

_Só este arquivo (Edit). Código e banco não abertos (nenhuma citação `arquivo:linha` nova).
Nenhuma dúvida daqui respondida; linhas "Resposta do dono"/"Leitura" intactas; numeração igual.
Marcas "(quinta rodada)"._

- **1c-Q12 = A** — o e-mail do cancelamento ao elenco (o coordenador inclusive) continua ao lado
  do WhatsApp do Casting; tirar da escala do cancelado não manda o segundo e-mail. Saiu o
  condicional "1c-Q12, aberta" (4.4, o cancelado), riscado com a resposta ao lado; a seção 9 (1b)
  ganhou a resposta no parêntese; o cabeçalho, a linha. Este item não manda aviso nenhum e a
  lista congelada não muda quando o coordenador sai da escala (premissa 12) — nada a construir.
- **Conferidas, sem efeito aqui**: 1b-Q16 e Q17, 1e-Q4 a Q6, 2b-Q10, 3a-Q8 (reescrita, aberta lá).

**Perguntas**: nenhuma nova. **Tamanho**: igual. **Fora deste arquivo**: nada.
