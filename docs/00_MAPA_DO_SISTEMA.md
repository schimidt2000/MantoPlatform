# 00 — Mapa do Sistema

> **Comece por aqui.** Este é o documento de entrada: curto de propósito. Ele responde *o que é o
> sistema*, *onde cada coisa mora*, *quais são as regras obrigatórias* e *qual arquivo abrir* para
> cada tipo de tarefa — para você não varrer 83 KB de documentação antes de escrever a primeira
> linha.
>
> Última revisão: **2026-10-22** · Estado do repositório: pós-feature **313** (o desconto na calculadora, em
> produção desde 22/10) — a revisão inteira do mapa é a da **296** (08/09, harness; produção no **Render** desde
> 28/08/2026); de lá para cá as features 297–313 só tocaram trechos (RBAC do Financeiro e a tela do cancelado na
> 312, a linha do Orçamento na 313) · Head de migration: o do cabeçalho do `docs/01` (confira com
> `flask db heads`). O que está em produção, feature a feature: o índice do `docs/03`.

---

## 1. O que é o sistema

ERP de uma produtora de eventos infantis e artísticos. A **agenda** é o centro: eventos sincronizados
do Google Calendar, dos quais penduram elenco (casting), figurino, financeiro (venda, comissão,
gastos, folha), clientes, catálogo público e — desde a feature 205 — um canal B2C de venda de
interações virtuais.

Backend **Flask** servindo **API JSON estrita** em `/api/*`. Frontend: **três SPAs React** num
monorepo npm workspaces, servidos por um único processo Node em produção.

O Manto **nunca escreve no Google Calendar por sincronização** — ele lê. As escritas no Google
acontecem só nos fluxos explícitos de criar/editar/excluir evento e, desde a feature 303, na
**devolução ao Google Agenda**: o Superadmin recria no Google o evento marcado "Sumiu do Google
Agenda" (travada fora da produção).

---

## 2. Topologia

| Camada | Onde | Papel |
|---|---|---|
| Factory Flask | `app/__init__.py` | config, 18 blueprints, guards, **7** threads de background (o laço do review-cleanup roda DUAS rotinas desde a 272: arquivos de revisão vencidos e retenção de `notifications`), rota `/uploads` |
| Schema | `app/models.py` (2.577 linhas, **68 tabelas**: 63 models + 5 associações) | fonte única do banco |
| API JSON | `app/api/` (52 módulos, **288 endpoints**) | `<dominio>_read.py` / `<dominio>_write.py` |
| Núcleo de negócio | `app/<dominio>/<algo>_ops.py` | funções puras — sem `request`/`render_template`/`flash` |
| Blueprints Jinja | `app/<dominio>/routes.py` | **legado**; ver §7 antes de confiar |
| SPA ERP | `frontend/apps/internal` (117 `.tsx`) | interface real do staff |
| SPA Portal | `frontend/apps/portal` (23) | Portal do Artista, sob `/portal/` |
| SPA Público | `frontend/apps/public` (28) | vitrine `/catalogo`, formulários, loja virtual |
| Pacotes | `frontend/packages/{ui,api-client,money}` (21) | design system, `apiFetch`/`assetUrl`, dinheiro |
| Servidor de produção | `frontend/server.js` | serve os 3 bundles + proxy reverso para o Flask |
| Hospedagem | Render — `render.yaml` (raiz) | `manto-backend` (python, disco persistente, healthcheck), `manto-frontend` (node, healthcheck), `manto-avisos` (python, sem disco — recebe o aviso de pagamento da InfinitePay e só guarda; feature 340), `manto-postgres`; detalhe em `docs/01` §5 |
| Receptor de avisos | `servicos/avisos/app.py` | WSGI puro, **não importa `app/`**; grava em `virtual_payment_inbox`, o backend drena (`virtuais_ops.drenar_caixa_de_avisos`) |
| Deploy | push na `main` | auto-deploy só de quem mudou (`rootDir`/`buildFilter`), ~60s; o backend (disco) cai ~1 min, frontend e avisos trocam sem queda; regras em `CLAUDE.md` §2 e constituição §Operação |

**Regra de roteamento que quebra tudo se ignorada:** o Node só devolve ao Flask os prefixos de
`BACKEND_PREFIXES` (`frontend/server.js:192`) e os regexes de `BACKEND_PATTERNS` (`:237`). Rota fora
dessa lista cai no fallback da SPA e devolve `index.html` **com status 200** — a chamada "funciona",
o `JSON.parse` estoura e o erro vira lista vazia em silêncio.

---

## 3. Domínios: onde cada um mora

| Domínio | Núcleo de negócio | API | Tela |
|---|---|---|---|
| Agenda / Eventos | ⚠️ `app/calendar/routes.py` (3.910 l.) + `event_ops.py`, `casting_ops.py`, `observation_ops.py` | `api/agenda.py`, `agenda_read.py`, `agenda_write.py` | `internal/pages/Agenda*`, `components/EventDetail/` |
| Sync Google | `app/calendar/service.py` (única porta do Google), `sync.py` (moldura) | — | — |
| Financeiro | ⚠️ `app/financeiro/routes.py` (1.690 l.) + `comissoes_ops.py`, `vendas_ops.py` | `financeiro_read.py`, `financeiro_write.py` | `FinanceiroDashboardPage`, `ComissoesPage`, `PagamentosPage` |
| Gastos | `app/gastos/gastos_ops.py` — **modelo a copiar** | `gastos_read/write.py` | `GastosExtrasPage`, `GastosRecorrentesPage` |
| Talentos | `app/talents/talent_ops.py`, `rating_ops.py`, `importer.py` | `talents_read/write.py`, `ratings_*` | `TalentsPage`, `TalentDetailPage` |
| Figurino | `app/figurino/figurino_ops.py`, `drive_service.py` | `figurino_read/write.py` | `FigurinoListPage` |
| Portal do Artista | `app/talent_portal/portal_ops.py`, `portal_rating_ops.py`, `portal_account_ops.py`, `portal_links.py` — **melhor código do repo** | `api/portal_*.py` | `apps/portal` |
| Catálogo | `app/catalogo/`, `app/admin/catalog_character_ops.py` | `catalogo_read.py`, `admin_catalogo_*` | `apps/public` + `AdminCatalogo*` |
| Loja Virtual | `app/marketing/virtuais_ops.py` (2.325 l.) | `virtuais_public/read/write/webhook.py` | `apps/public` `/catalogo/v/*` + `internal` |
| Marketing | `app/marketing/marketing_ops.py` | `marketing_read/write.py` | `MarketingPage` |
| Impressões 3D | `app/impressoes3d/impressoes3d_ops.py` | `impressoes3d_read/write.py` | `Acervo3D*`, `Fila3D*` |
| Orçamento | `app/orcamento/quote_ops.py` (a ordem da conta em `aplicar_acrescimos`; desconto e PIX, 313), `pricing.py`, `settings.py`, `transport.py`, `produtos.py` (produtos de tabela, 309), `pdf.py`; o orçamento que vira evento em `app/calendar/orcamento_evento_ops.py` | `orcamento_read/write.py` | `OrcamentoCalculadoraPage`, `lib/desconto.ts` |
| EducaManto | `app/educamanto/pricing_ops.py`, `package_ops.py`, `quote_ops.py` | `educamanto_read/write.py` | `EducaManto*Page` |
| Clientes | `app/clientes/client_ops.py` | `clientes_read/write.py` | `ClientesPage` |
| Conversas (WhatsApp, 325) | `app/conversas/` (`aviso_ops`, `envio_ops`, `midia_ops`, `leitura_ops`, `varredura`) + `app/integracoes/whatsapp_client.py` (única fronteira com a Meta) | `whatsapp_webhook.py` (público, assinado), `conversas_read/write.py` | `ConversasPage` |
| Formulários | `app/formularios/formularios_ops.py` (auto-vínculo de evento em `:582`, de cliente em `attempt_auto_link_client`) | `formularios_write.py`, `formularios_admin_*` | `apps/public` `/f/*` + `FormulariosAdminPage` |
| Revisão de mídia | `app/revisao/review_ops.py`, `cleanup.py` | `revisao_read/write.py` | `Revisao*Page` |
| Feedback da cliente | `app/feedback/routes.py` (sem ops; ~167 l.) | `feedback_write.py` | `apps/public` `/avaliar/:token` |
| RH: jornada, ponto, ausência e férias (363) | `app/rh/` — `ponto_calculo.py` (o dia calculado sem banco), `ponto_ops.py` (batida com bloqueio fora do local, pedido de ajuste), `jornada_ops`, `ausencia_ops`, `ferias_ops`, `cadastro_ops`, `apuracao.py` e `rh_leitura.py` (uma consulta por tabela), `acesso.py` (os dois gates), `relogio.py` (a hora do domínio) | `ponto_read/write.py` (a própria pessoa), `rh_read/write.py` (o RH) | `MeuPontoPage`, `RhDashboardPage`, `RhPessoaPage`, `RhConfiguracaoPage` |
| Pagamentos (operadora) | `app/integracoes/infinitepay_client.py` — **única fronteira**, único lugar com centavos | — | — |

⚠️ = o núcleo do domínio **não** está num `*_ops.py`, contrariando a arquitetura declarada. Ver §7.

Detalhamento de fluxos, invariantes e armadilhas por domínio: **`docs/regras-de-negocio/`**, uma
nota por domínio (até a 359 era o `docs/04`, que hoje guarda só a arquitetura).

---

## 4. RBAC

**O modelo real:** o papel é uma **string comparada por uma função chamada no início da view** —
nunca um decorator. `SUPERADMIN` passa em tudo (`app/models.py:91`). São 247 checagens em 157 linhas
do backend.

Existe um **segundo mecanismo vestigial**: tabelas `permissions`/`role_permissions` +
`User.has_permission(code)`. Desde a 363 ele sobra em um uso só: `has_permission("user.manage")`, que o
painel do RH usa para mostrar o atalho "Gerenciar usuários". O `rh.view`, que nunca foi semeado, saiu: o RH
passa por `app/rh/acesso.pode_gerir_rh` (Superadmin pelo papel **real**). Não construa nada novo sobre
`permissions` (constituição XIII).

O RH tem dois gates próprios, os dois pelo papel real (o "Ver como" não conta): `pode_gerir_rh` e
`bate_ponto` (acesso ativo e jornada vigente hoje). Ninguém bate ponto por outra pessoa, e o atestado é dado de
saúde.

| Papel | Escopo | Notas |
|---|---|---|
| `SUPERADMIN` | tudo | `has_permission()` sempre `True`; único que ultrapassa o teto de cachê e único que corrige os dados de venda do evento cancelado (regra única, abaixo) |
| `CASTING` | escalar elenco, talentos, materiais de ensaio | |
| `FIGURINO` | fichas de figurino, peças, sync do Drive | |
| `COMERCIAL` | venda, clientes, orçamento, campanhas da Loja Virtual | |
| `FINANCEIRO` | comissões, planilha de pagamentos, gastos, folha, usuários; lê a página de Cancelamentos (feature 312) | não exclui, não cancela, não altera devolução (`_can_delete` é só do Superadmin) |
| `ENSAIO` | agenda + bloco de ensaio + painel próprio + EducaManto (uso) | `_CAN_ENSAIO_MATERIAL` em `app/calendar/routes.py:3627` |
| `REVENDEDOR_EDUCAMANTO` | agenda (leitura) + EducaManto | guard próprio em `app/__init__.py:426` |
| `MARKETING` | calendário editorial + espaços de revisão + Tags NFC inteiras (vídeos, fotos, moldura, abertura, recados — feature 389) | não vê a Fila nem edita o Acervo 3D |
| `ARTISTA_3D` | Acervo e Fila 3D + leitura de evento | precisa do elenco e do pré-contrato |

Fonte: `app/constants.py:231-243`. Tabela completa de gates por endpoint: `docs/01` §4.3.

**"Ver como" (impersonação).** `IMPERSONABLE_ROLES` = CASTING, FIGURINO, COMERCIAL, FINANCEIRO,
ENSAIO (`app/constants.py:254`). ⚠️ **Não é uniforme**: `session['impersonate_role']` é consultado em
agenda/dashboard/auth (`app/api/agenda.py:138`, `agenda_write.py` — `_can_create_event`, `dashboard.py:23`,
`auth.py:38`) mas **ignorado** pelas ~12 cópias de `_has_role` em `app/api/`. Com "Ver como" ativo, a
agenda respeita o papel simulado e clientes/financeiro/admin não.

**Armadilha de nome:** `_require_vendas()` significa conjuntos **diferentes** conforme o arquivo —
`{COMERCIAL, SUPERADMIN}` em `app/api/orcamento_read.py` (`_require_vendas`), `{COMERCIAL, FINANCEIRO, SUPERADMIN}`
em `clientes_read.py:24`, `clientes_write.py:25` e `formularios_admin_read.py:24`. Ler o nome do gate
não basta: abra o arquivo.

**RBAC de arquivo** (feature 216): `/uploads/<path>` despacha por primeiro segmento do caminho —
`UPLOADS_ROLE_BY_SUBFOLDER` (`app/__init__.py:66-71`) e `expenses` checado por **dono** no banco
(`_can_read_expense_receipt`, `app/__init__.py:94`). Devolve **404, não 403**, para não confirmar
existência.

**No frontend, RBAC nunca é decidido no cliente:** ou o payload traz a chave (bloco ausente = seção
não renderiza) ou traz `flags.<nome>` (14 flags geradas por `_role_flags`,
`app/api/agenda_read.py`; o detalhe do evento soma as duas do cancelado, `can_edit_venda_cancelado`
e `can_edit_pagamentos`, em `flags_do_detalhe`).

**Terceiro padrão (feature 272): RBAC na emissão, escopo por dono na leitura.** As notificações
internas (`notifications`) são endereçadas por papel **quando o fato acontece**
(`notificacoes_ops.DESTINATARIOS_POR_KIND`) e gravadas como `user_id`; os endpoints
`/api/notificacoes*` não têm gate de papel — filtram sempre por `current_user.id` no servidor e
devolvem 404 (não 403) para id alheio. "Ver como" **não** troca a caixa: ela é da pessoa, não do
papel.

**Regra única do evento cancelado (feature 306): o papel passa, o estado recusa.** No cancelado, só o
**Superadmin real** corrige os dados de venda: comprovantes, devolução e imposto, a aba Comercial
inteira (valor, taxa, cortesia, vendedor, datas, pagamento), acréscimos, parcelas, notas fiscais,
reembolsos e multa ao elenco. É **uma** função, sem parâmetro de "qual dado":
`pode_editar_venda_do_cancelado(user)` (`app/calendar/cancel_ops.py`), a régua de `_can_delete()`.
Ela lê `user.roles`, então o "Ver como" não conta. Cada porta mantém o gate de hoje e aplica a regra
depois dele, em geral por `cancel_ops.recusar_se_cancelado`, que trava o evento e relê
`cancelled_at` antes de decidir (§6, item 26). Quem passa no gate e não é Superadmin recebe **409
`codigo: "cancelado"`** (`EventoCanceladoError`); quem não passava continua no 403. O 403 diz "seu
papel não faz isso"; o 409, "faz, mas não neste evento". Os dois endpoints novos, `PATCH …/devolucao`
e `POST …/multas`, usam a própria regra como gate (403). Onde a porta **não recongela**, o cancelado
leva o mesmo 409 **para todos, o Superadmin inclusive**: "Editar tudo" (`PATCH /api/events/<id>`) com
campo de venda diferente do gravado, orçamento, exclusão, agrupar, desagrupar e soltar dia, e as
ações da tela Jinja do evento (desde a 312, todas: `_recusa_jinja_do_cancelado`, `app/calendar/routes.py`).
O Superadmin corrige pela tela nova, que refaz o retido, a comissão e o BV do retido na mesma
transação. As flags `can_edit_venda_cancelado` e `can_edit_pagamentos` seguem a impersonação, como
`can_group`, mas quem decide é o servidor. ⚠️ O `"cancelado"` do 409 (`CODIGO_EVENTO_CANCELADO`,
`app/constants.py`) tem o mesmo nome que `sumico_ops.CODIGO_CANCELADO` (recusa da devolução ao Google)
e que `SITUACAO_CANCELADO`: nunca compare um com o outro. Gate e 409 de cada porta: `docs/01` §4.3.

**A tela do cancelado só se consulta (feature 312).** Fora as portas de venda acima e o motivo (Superadmin e
Comercial, 306b), toda escrita na tela de um evento cancelado leva 409 `cancelado` **para todo papel** (a trava
`cancel_ops.exigir_evento_vivo`), e ligar algo novo a ele (ensaio, tag, presente, formulário, escala, convite,
avaliação, pedido de figurino) é recusado no núcleo. Duas regras de papel no cancelado: **o motivo e o autor do
cancelamento só saem a Comercial, Financeiro e Superadmin** (`show_comercial`, segue o "Ver como"; Q9 do dono), e
**só Casting e Superadmin tiram artista da escala** (`_can_casting`, só a remoção; Q10). Detalhe: `docs/01` §4.3, "O
cancelado fora das listas".

**Busca geral: portão por tipo e por coluna (feature 395).** `GET /api/busca` é de qualquer logado e nunca
devolve 403. Quem decide o que cada pessoa encontra é o `Leitor` (`app/busca/acesso.py`), montado do papel
**efetivo** (segue o "Ver como"): cada tipo de resultado é uma `Fonte` com o seu `pode(leitor)`, e o tipo que a
pessoa não recebe some da resposta. Dentro do tipo vale a regra do campo visível: **um registro só casa por uma
coluna que o leitor pode ver**, e a coluna proibida nem entra na consulta (quem não vê cliente não encontra a
festa pelo telefone da cliente; quem não é do Casting não encontra o talento pelo CPF). Nenhuma linha leva
dinheiro, CPF ou PIX. Matriz papel × tipo: `docs/01` §4.3. Decisão:
`docs/decisoes/2026-12-18-busca-geral-uma-fonte-por-tipo.md`.

---

## 5. Convenções obrigatórias

**Python** — type hints em todas as funções; docstring Google style em classes e funções públicas;
funções de até ~30 linhas; constantes `UPPER_CASE` no topo; **nunca** `except Exception` sem logar
(o padrão adotado é `except Exception as exc:  # noqa: BLE001 — <motivo>` + `logger.warning`).
Routes só validam RBAC, chamam `*_ops` e serializam. `*_ops.py` nunca importam `flask.request`.

**Frontend** — só Tailwind + `@manto/ui`, zero CSS solto. Dinheiro sempre via `formatBRL`/`parseBRL`
de `@manto/money`. Arquivo servido pelo Flask sempre via `assetUrl()` de `@manto/api-client`.
Toda ação tem loading/erro/sucesso via TanStack Query; erro da API nunca apaga o que o usuário
digitou — aponte no campo (`ApiRequestError.fields`).

**Lista e arquivo (feature 320)** — busca, filtros, aba e página de lista moram no **endereço**
(`useSearchParams`, sempre `replace`), e a lista chama `useRestaurarRolagem` (`@manto/ui`) para
voltar no mesmo ponto; o link lista → detalhe leva `state={DA_LISTA}` e o "Voltar" do detalhe usa
`LinkVoltarParaLista`/`useVoltarParaLista` (`apps/*/src/lib/navegacao.tsx`). Arquivo do sistema no
app interno **nunca** abre em outra aba: use `LinkDeArquivo` (`components/ArquivoViewer.tsx`), que
abre o `VisualizadorDeArquivo` — no iPhone com o sistema na Tela de Início, "outra aba" é uma janela
sem saída.

**Busca por texto (feature 395)** — a regra é uma só e mora em `app/busca/texto.py`: sem acento nem
caixa, palavras em qualquer ordem, `%` e `_` literais (`LIKE … ESCAPE`), número de 4+ dígitos comparado
só pelos dígitos. Busca nova usa `texto.ler_termo` + `texto.casa`; não escreva outro `ILIKE` cru. As
buscas antigas das telas ainda têm regra própria (dívida 310). Tipo novo que deva aparecer na busca
geral é uma `Fonte` em `app/busca/fontes_*.py`, registrada em `app/busca/fontes.py`, com linha na
matriz do `specs/395-busca-geral/verify_395.py`.

**Texto que o usuário lê** (tela, e-mail, PDF, mensagem de erro da API): tom por superfície e
glossário único na constituição, Princípio XV (correção 316b).

**Comentário explica o PORQUÊ** (a armadilha, a razão da escolha), nunca o óbvio. Tudo em pt-BR.

**Contrato de erro da API** — envelope único `{"error": {"message": str, "fields": {campo: msg}}}`
via `json_error` (`app/api_utils.py:16`). `api_login_required` devolve **401 JSON**, nunca redirect.

**Novo módulo em `app/api/`** só existe se for importado em `app/api/__init__.py` (linhas 12-68) —
sem isso a rota não é registrada e **não há erro nenhum**.

**Novo componente em `@manto/ui`** só existe se for exportado em `packages/ui/src/index.ts`.

**Página irmã vira aba, não item de menu (feature 367).** O menu do app interno é grupo → item → aba,
tudo em `frontend/apps/internal/src/lib/navigation.tsx`. Tela nova que é irmã de outra (mesmo assunto,
mesma pessoa) entra em `tabs` do item existente, com a `isVisible` da rota; o shell desenha a barra de abas
acima da página (`AbasDoModulo`), sem a página saber. O `specs/367-menu-e-inicio/verify_367.py` confere que
todo endereço do menu existe em `App.tsx`. Decisão:
`docs/decisoes/2026-11-30-abas-de-modulo-no-shell.md`.

---

## 6. Armadilhas transversais

As que quebram em silêncio. Leia esta seção inteira uma vez.

1. **Dois relógios no mesmo model.** `CalendarEvent.start_at/end_at` (`app/models.py:233-234`) são
   **horário de parede de São Paulo, naive** (convenção em `app/calendar/service.py:207-211`);
   `created_at/updated_at` (`:236-237`) são **UTC**. Mesmo tipo `db.DateTime`, zero anotação. A API
   serializa com `.isoformat()` — **o ISO não é um instante UTC**. No React use `lib/horaLocal.ts`
   (recorte de string); `new Date(iso).toISOString()` desloca +3h e regrava errado no banco **e no
   Google Agenda**.
2. **Terceiro relógio.** As tabelas `virtual_*` (feature 205) usam `now_sp()`
   (`app/constants.py:114`) até em `created_at`. Comparar `VirtualOrder.created_at` com
   `CalendarEvent.created_at` mistura relógios com 3h de diferença. `notifications.created_at`
   (feature 272) também é `now_sp()` — comparar com `audit_logs.created_at` (UTC) erra 3 h. Desde a 350,
   também o aceite e a retirada da ficha (`clients.marketing_opt_in_at`/`_out_at`, que a 344 já gravava em
   SP), `cliente_consentimentos`, `cliente_criancas`, `parceiros` e `pos_eventos` — ao lado do
   `clients.created_at`, que segue UTC.
3. **`date.today()`/`utcnow()` em código de negócio é bug latente**: produção roda em UTC, então
   depois das 21h de Brasília o dia já virou. O relógio canônico é `now_sp()`.
4. **Dinheiro é `Numeric(12,2)`/`Decimal`**, `ROUND_HALF_UP` em 2 casas. JSON trafega reais decimais.
   Centavos só existem em `app/integracoes/infinitepay_client.py`. Bug Postgres-only conhecido:
   `float − Decimal`.
5. **`PATCH /api/events/<id>` é edição EM BLOCO**: reconcilia elenco e **substitui** clientes. Corpo
   incompleto apaga elenco e clientes. Para campo isolado use os endpoints estreitos da feature 215
   (`/basico`, `/comercial`, `/clients`, `/form-response`).
6. **O título do evento no Google é a fonte de verdade do elenco.** `parse_characters`
   (`app/calendar/routes.py:1935`) separa por `+`. Renomear no Google **apaga `EventRole`** e dispara
   e-mail de remoção ao talento.
7. **`parent_event_id` (ensaio → pai) ≠ `group_leader_id` (agrupamento comercial).** Nunca reutilizar
   um pelo outro. E `CalendarEvent.client_id` é denormalização — a verdade multi-cliente é
   `EventClient`.
8. **Cada SPA precisa do SEU proxy por prefixo de mídia** (`/uploads`, `/catalogo/midia`,
   `/catalogo/og`, `/portal/photo`). A entrada de um app não vale para o outro. Prefixo que colide com
   rota do React Router (`/figurinos`, `/formularios`) só entra por **regex escopado ao sub-path**.
9. **Cache do bundle.** `frontend/server.js` manda `no-cache` para HTML e `immutable` para
   `assets/*`. "Verifiquei em produção" ≠ "o usuário está com isso".
10. **Idempotência é por restrição de banco, não por confiança no fluxo**: `UNIQUE(order_id, kind)`
    para avisos, `UNIQUE(transaction_nsu)` para webhooks, `UNIQUE(user_id, due_date)` para
    salários. Siga o padrão — e quando a regra de negócio impede a restrição (os lançamentos
    recorrentes perderam a `UNIQUE(recurring_id, month_ref)` na 121, porque o pagamento programado
    gera 2 por conta/mês), serialize a geração com `pg_advisory_xact_lock` (hotfix 271).
11. **Campos JSON moram em `db.Text`** com uma property `*_list`/`*_items` tolerante que devolve `[]`
    em JSON corrompido. **Nunca** `json.loads` direto na coluna.
12. **Valores congelados por design**: `OrcamentoHistory.result_snapshot`, `EducaMantoQuote.snapshot`,
    `EventAcrescimo.amount_brl`, `VirtualOrder.price_*`, `CommissionPayment.event_title`. Mudar o
    preço depois **não** altera o histórico. É intencional.
13. **`SiteSetting` é singleton `id=1`** — 45 dos 47 acessos usam `.query.get(1)`.
14. **`CatalogItem` tem DOIS FKs vindos de `CatalogCharacter`** desde a 209 (`catalog_item_id` e
    `own_item_id`, `app/models.py:1915`) — sem `foreign_keys` explícito o mapper quebra no boot com
    `AmbiguousForeignKeysError` (`app/models.py:1853`).
15. **Migrations são escritas à mão** (Alembic, head único; `flask db migrate` é proibido — o drift
    antigo entraria e derrubaria o start). O Render roda `flask db upgrade && python seed.py` no
    start (`startCommand` do `render.yaml`); **papéis novos vêm por `seed.py`, não por
    migration**.
16. **`Dialog` centraliza por flex, nunca por `translate`** (`packages/ui/src/components/dialog.tsx:45-58`)
    — o Framer Motion escreve `transform` inline e vence a classe. **E quem rola é o PAINEL, nunca um
    container em volta dele** (374b): o Radix trava a página com `react-remove-scroll`, que só deixa o
    DEDO rolar um elemento que esteja dentro do `DialogPrimitive.Content`. Rolagem num container de
    fora funciona no mouse e morre no celular — o fim do diálogo (total, botão de confirmar) fica
    inalcançável. Desde a 374b o `DialogContent` já nasce com `max-h-[calc(100dvh-2rem)]
    overflow-y-auto`: diálogo novo não precisa (nem deve) remendar `max-h-[85vh]`; quem monta painel
    próprio sobre o Radix (`Dialog`, `Sheet`, `Popover`) põe o `overflow-y-auto` num elemento DENTRO
    do `Content`. Conferir diálogo alto = viewport mobile com toque, não roda do mouse.
17. **`BACKEND_URL` precisa do esquema** (`https://manto-backend.onrender.com`); sem ele o `http-proxy`
    estoura `TypeError` síncrono e mata o processo. É envVar `sync: false` do `manto-frontend`
    (`render.yaml`). Backend vivo se prova por um endpoint `/api/` — nunca pelo `/health` público,
    que cai no fallback da SPA (`docs/01` §5.3).
18. **Rota pública nova precisa entrar no proxy.** O Node só devolve ao Flask `BACKEND_PREFIXES` e
    `BACKEND_PATTERNS` (`frontend/server.js`); rota fora da lista cai no fallback da SPA com 200 (§2).
    Entra no mesmo commit da rota.
19. **Cookie de sessão é mudança de DUAS partes.** Trocar `SESSION_COOKIE_DOMAIN` exige inscrever o
    domínio antigo em `Config.SESSION_COOKIE_DOMINIOS_OBSOLETOS` (`app/config.py`). Desligar a
    variável não recolhe o cookie já gravado: ele viaja na frente do host-only, o Werkzeug lê o
    primeiro, e a pessoa fica em 401 para sempre — e todo teste de agente passa, porque cliente
    limpo não tem o órfão (feature 295).
20. **Contratos imutáveis — URLs gravadas fora do software.** `/nfc/<code>` está gravado em tags NFC
    físicas já entregues (`NFC_PREFIX`, `frontend/server.js`); `/avaliar/<token>` e `/cadastro`
    circulam em mensagens já enviadas. Renomear prefixo quebra coisa que já saiu daqui, sem sintoma
    no código.
21. **Campo novo do payload é opcional no React.** Backend e bundle ficam em versões diferentes por
    minutos em todo deploy (e por horas quando o cache morde): `data.campo_novo.x` derruba a árvore
    inteira (tela branca). Tipar `campo?:` e sair com `null`. `tsc` limpo não pega isso.
22. **`onError` de `<img>` não pega 404 vindo do cache** (o evento não borbulha e dispara antes do
    commit): use `<Foto>` de `@manto/ui`, que decide num `useEffect` por `complete && naturalWidth
    === 0`. E hook criado com id de `useState` fica preso ao valor antigo dentro do próprio
    `onSuccess` — passe o id por argumento.
23. **"Vídeo corrompido" quase nunca é corrupção: meça o peso primeiro** (feature 297). Os dez
    vídeos das tags NFC eram arquivos crus de câmera — 4K, até 76 Mbps, 147 MB para 16 segundos —
    íntegros, H.264 válido, servidos com `206` correto. O que falhava era a decodificação: dez
    players 4K na mesma tela esgotam o navegador, e nenhuma cliente em 4G carrega isso. Antes de
    suspeitar de codec, MIME ou proxy, rode `ffprobe` e olhe resolução, bitrate e tamanho.
24. **O `ffmpeg` existe no contêiner do Render mas NÃO está no `render.yaml`** (`/usr/bin/ffmpeg`,
    5.1.9, com `libx264`): ele vem da imagem base do runtime Python. Todo código que depende dele
    checa `video_ops.ffmpeg_disponivel()` e degrada com segurança. Dívida 34 do `docs/05`. Na
    máquina de desenvolvimento o ffmpeg é LGPL e **não** tem `libx264` — só `libopenh264`; por isso
    `video_ops.encoder_disponivel()` escolhe em vez de fixar.
25. **Trava é sempre evento → dependentes, e trava de várias linhas é sempre `ORDER BY id`** (feature
    306, sobre a regra da 305). O cancelamento e as correções do cancelado descem de T1 a T6 e podem
    pular degrau, nunca subir: **T1** `cancel_ops.travar_grupo` (o principal e todos os dias, vivos e
    cancelados, com os ids **por consulta**, nunca `event.satellites`); **T2** os congelados, só
    leitura; **T3** os acréscimos do principal; **T4** as linhas de comissão num SELECT só (as do
    grupo **e** as abertas dos beneficiários); **T5** as devoluções do grupo; **T6** as escalações dos
    dias alcançados, só no ato. A porta de um evento só trava com `orcamento_evento_ops.travar_evento`
    e só depois o dependente. Google e e-mail saem depois do commit, nunca com a trava na mão. Duas
    travas de várias linhas sem ordem fecham ciclo: por isso `liquidar_periodo` e `pay_seller_month`
    ordenam por id e `_resync_pending_commissions` trava um evento por vez (`SKIP LOCKED`). O clique
    duplo para em T1, e o `UNIQUE(event_id)` de `event_cancellations` é a segunda barreira (409
    `ja_cancelado`). O deadlock que sobra (40P01) vira rollback + 409 `tente_de_novo`
    (`cancel_ops.traduzir_erro_de_banco`). A ordem de cada operação:
    `specs/306-dinheiro-do-cancelamento/plan.md` §Travas.
26. **Travar não relê: decida só depois de travar e reler** (feature 306). O `SELECT … FOR UPDATE` que
    esperou outro ato devolve a linha nova, mas o SQLAlchemy não a copia para o objeto que já estava
    no mapa de identidade da sessão: `event.is_cancelled`, a venda e as coleções do grupo ficam com o
    valor de antes da espera — o comprovante que esperou o ato entraria no cancelado sem refazer o
    retido. As regras: `db.session.flush()` antes de toda releitura com `populate_existing` (que
    sobrescreve o que a sessão ainda não enviou); `travar_evento` relê **só** `sale_value`,
    `with_invoice`, `is_cortesia_permuta` e `cancelled_at`; `travar_grupo` relê todas as colunas,
    confere a composição do grupo (mudou → 409 `grupo_mudou`) e expira as coleções do grupo. A porta
    que decidiu vivo × cancelado antes da trava confere de novo depois dela e responde 409
    `estado_mudou`, nunca 200 sem ter gravado.
27. **O teclado do celular cobre a tela, não a encolhe** (385b): com ele aberto, `100dvh`, `inset-0` e
    `bottom-0` medem a tela inteira e o que está embaixo some. Camada, folha ou diálogo próprio com campo
    usa as classes de `packages/ui/src/teclado.css`; lista de sugestões usa `useListaVisivel`.
    `DialogContent`, `Modal`, `FolhaDeBaixo` e `Combobox` já nascem certos. Não leia `visualViewport` em
    outro lugar. Prova: `specs/385b-teclado-no-celular/verify_385b.mjs` (o Browser pane não tem teclado).

---

## 7. Antes de refatorar: onde a arquitetura declarada não vale

O repositório está no meio de uma migração Jinja → API+SPA e há **três estágios** convivendo. A regra
"o núcleo está em `*_ops.py`" **falha exatamente nos dois domínios mais importantes**:

- `app/calendar/routes.py` (3.910 linhas) exporta **39 símbolos privados** consumidos por 10 módulos
  (`app/api/agenda_write.py` sozinho importa 25). `event_ops.py` importa 8 de lá.
- `app/financeiro/routes.py` (1.690 linhas) exporta `_event_commission`, `_commission_beneficiary`,
  `_is_permuta`, `_resolve_period`, `_compute_drg` para `vendas_ops.py` e `financeiro_read.py`.

Os imports são **tardios (dentro das funções)** para quebrar ciclo — renomear um `_helper` ali quebra
a API em silêncio e **não aparece em análise estática de topo**.

Além disso, boa parte da superfície Jinja está **inalcançável em produção** (fora de
`BACKEND_PREFIXES`) mas ainda registrada: 18 das 20 rotas de `calendar_bp` e 20 das 21 rotas de
`app/talent_portal/routes.py`. Onde há duplicação Jinja↔API, **as duas implementações estão vivas
via acesso direto ao host do Flask** e já divergem.

Inventário completo, com o que é morto, o que é duplicado e como fatiar: **`docs/05_DIVIDA_TECNICA.md`**.

---

## 8. Por onde começar, por tipo de tarefa

| Tarefa | Leia, nesta ordem |
|---|---|
| **Qualquer tarefa** | este arquivo (§4, §5, §6) → nota do domínio em `docs/regras-de-negocio/` → decisões que tocam o assunto (`docs/decisoes/README.md`) → a spec |
| Campo novo no evento | `docs/regras-de-negocio/agenda-e-eventos.md` → `app/models.py` (`CalendarEvent`, 217-361) → `app/api/agenda_read.py:502` (`serialize_event_detail`) → `internal/src/lib/agenda.ts` → `components/EventDetail/` |
| Endpoint novo | `docs/01` §3 (inventário) → módulo `app/api/<dominio>_{read,write}.py` → **registrar em `app/api/__init__.py`** |
| Regra de comissão / DRE | `docs/regras-de-negocio/financeiro.md` (a regra completa está lá, em 9 pontos) → `app/financeiro/routes.py:120-350` |
| Mexer no sync do Google | `docs/regras-de-negocio/agenda-e-eventos.md` + `docs/decisoes/2026-09-30-google-manda-no-elenco-sync-nao-apaga-venda.md` → `app/calendar/sync.py` (moldura) → `sync_events` em `app/calendar/routes.py` → limpeza, marca e devolução em `app/calendar/sumico_ops.py` (303) |
| Pedido de cancelamento (o Comercial pede, o Superadmin decide) | `docs/regras-de-negocio/agenda-e-eventos.md` "Antes do ato" → `app/calendar/solicitacao_ops.py` (315: o único que escreve as cinco colunas do pedido) → o fecho em `cancel_ops.ao_cancelar` → `components/EventDetail/PedirCancelamentoDialog.tsx` e `QuadroDoPedido.tsx` |
| Tela nova no ERP | `docs/02` (telas vizinhas) → rota em `internal/src/App.tsx` → item em `lib/navigation.tsx` (`isVisible`) → módulo em `lib/` → página em `pages/` |
| Componente compartilhado | `packages/ui/src/components/` → **exportar em `packages/ui/src/index.ts`** |
| Loja Virtual / pagamento | `docs/regras-de-negocio/loja-virtual.md` → `app/marketing/virtuais_ops.py` → `app/integracoes/infinitepay_client.py` |
| Portal do Artista | `app/talent_portal/portal_ops.py` (o padrão a copiar) — **não** `app/talent_portal/routes.py` |
| Entender uma decisão antiga | `docs/decisoes/README.md` → se não houver nota, `docs/03` (índice) → `Read` com `offset` só na entrada da feature |
| Tomar uma decisão de arquitetura | nota nova em `docs/decisoes/` pelo modelo `docs/templates/decisao.md` + linha no índice + link na entrada do 03 |
| RBAC de um endpoint | docstring de **topo** do módulo (é onde a intenção está escrita) → `docs/01` §4.3 |
| Shape do JSON de um endpoint | não há atalho nem OpenAPI: ache o serializer (`serialize_*`/`_*_dict`) no `_read.py` e cruze com a interface TS em `frontend/apps/*/src/lib/` |

---

## 9. Como se verifica trabalho aqui

**Não existe suíte de testes.** Não há `tests/`, não há `pytest` (`pyproject.toml` declara isso).
O que faz as vezes de teste são os `specs/NNN-nome/verify_NNN.py` (versionados; os anteriores à 266
em `scripts/db/`, que é gitignored), rodados contra a cópia local do Postgres de produção
(`manto_local`) com `DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development` e
`MANTO_SEM_THREADS=1` — o espelho traz credenciais reais (`docs/01` §5.4). Esqueleto e os cinco
modos de um verify passar verde sem testar nada: `DEVELOPMENT.md` §Escrever um verify e a skill
`manto-verify`.

Typecheck do frontend: `cd frontend && npm run typecheck` — cobre os **três** apps
(`frontend/package.json`). Não use `npx tsc --noEmit` app a app: esquece o portal. `tsc` limpo não
é verificação de UI: abra a tela (skill `manto-conferir-tela` — inputs no Browser pane não chegam
ao react-hook-form sem o setter nativo + `dispatchEvent`; Radix ignora `.click()`).

Produção é PostgreSQL. Verificação contra o SQLite vazio de `instance/` não pega bugs Postgres-only.

---

## 10. Mapa dos documentos

`docs/` é um vault do Obsidian (feature 359). Links entre notas são Markdown com caminho relativo,
e o índice para humanos é o `00-inicio.md`.

| Documento | Contém | Custo |
|---|---|---|
| `00-inicio.md` | índice do vault, com link para tudo (para humanos; o Claude começa por este 00) | ~1k |
| `00_MAPA_DO_SISTEMA.md` | este arquivo: topologia, RBAC, convenções, armadilhas, por onde começar | ~5k tokens |
| `01_SISTEMA_E_BANCO.md` | schema por domínio, inventário de endpoints, tabela de gates de RBAC, build/deploy e operação no Render (§5) | ~25k |
| `02_MAPA_DE_PAGINAS_E_UX.md` | uma entrada por tela: objetivo, acesso, UX, API consumida, vínculos | ~25k |
| `03_HISTORICO_MUTACOES.md` | **índice** de features + as mais recentes (append-only) | ~4k o índice |
| `docs/historico/*.md` | entradas arquivadas por faixa de feature — leia só por `offset` | — |
| `04_GUIA_DE_DOMINIOS.md` | arquitetura: estágios (§0), núcleo transversal do backend (§7), frontend (§8); §1–§6 só apontam para as regras de negócio | ~4k |
| `regras-de-negocio/*.md` | fluxos, invariantes e armadilhas por domínio: agenda-e-eventos, financeiro, gastos, loja-virtual, portal-do-artista, rh, demais-dominios; e o conteúdo comercial (`planos.md`, `EspecificacoesEducamanto.md`) | agenda ~10k; as demais até ~7k |
| `decisoes/*.md` | uma nota por decisão de arquitetura (contexto, decisão, alternativas, consequências); índice em `decisoes/README.md`. Inclui a `PARADA_REMOCAO_JINJA.md` (leia antes de retomar a remoção do Jinja) e a `CONTINGENCIA_RENDER.md` (registro da migração Railway → Render; não é runbook) | ~1k cada |
| `specs/README.md` | índice gerado (`scripts/indice_specs.py`) das pastas de `specs/` da raiz; os planos multi-feature ficam ao lado: `PLANO_CRM_PROPRIO.md` e, **pausados**, `PLANO_REMOCAO_JINJA.md` e `PLANO_EXTRACAO_CALENDAR.md`; mais o `PLANO_BACKLOG_SETEMBRO.md` | — |
| `templates/` | modelos de nota de decisão (`decisao.md`) e de spec curta do Nível 2 (`spec.md`) | — |
| `backlog/` | um plano por item antes de virar spec; `DUVIDAS.md` com as respostas do dono | — |
| `05_DIVIDA_TECNICA.md` | achados priorizados, com arquivo:linha e ação concreta; pendências operacionais | ~9k |
| `render.yaml` (raiz) | **não é doc, é o que roda**: blueprint de produção; prevalece sobre qualquer texto | — |
| `archive/` | morto: `CLAUDE_2026-07.md`, `constitution-2.1.0.md`, `changelog.html` (congelado) | — |

**Fonte única por tipo de fato** (para as cópias não divergirem): contrato de API e schema só no 01;
infra/deploy/operação só no 01 §5 (o `render.yaml` prevalece sobre o texto); fluxo de tela só no 02;
entrega, motivação e pegadinha histórica só no 03; decisão de arquitetura só em `decisoes/` (a entrada
do 03 aponta para a nota); fluxo e invariante de domínio só em `regras-de-negocio/`; dívida só no
05. Regras de trabalho do agente: `CLAUDE.md`; princípios: constituição; procedimento: `DEVELOPMENT.md`.
Citação `arquivo:linha` se confere contra HEAD na hora de escrever — arquivo que muda na mesma
rodada (`.gitignore`, `render.yaml`) se cita pela entrada/chave, não pela linha.

Arquivos de leitura cara, para planejar o orçamento de token: `app/models.py` ≈ 39k tokens ·
`app/calendar/routes.py` ≈ 49k · `app/financeiro/routes.py` ≈ 21k · `app/marketing/virtuais_ops.py`
≈ 28k. Nenhum deles tem índice interno — prefira `Grep` e `Read` com `offset`.
