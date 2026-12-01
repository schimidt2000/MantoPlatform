# 04 — Guia de Domínios

> **Desde 23/11/2026 (feature 359) as regras de negócio de cada domínio moram em
> [`docs/regras-de-negocio/`](regras-de-negocio/), uma nota por domínio** — as seções §1 a §6
> abaixo são só o endereço novo, com a numeração mantida para quem cita "`docs/04` §2". Aqui
> ficam a arquitetura (§0 estágios, §7 núcleo do backend, §8 frontend) e o §9. Invariante de
> domínio nova se escreve na nota do domínio, não aqui.
>
> **O que este documento é:** fluxos, invariantes e armadilhas de cada domínio — o conhecimento que
> hoje só existe espalhado em comentários e na cabeça de quem escreveu. É o que você lê **depois** do
> `docs/00_MAPA_DO_SISTEMA.md` e **antes** do código.
>
> **O que ele não é:** schema (está em `docs/01` §2), inventário de endpoints (`docs/01` §3), tabela
> de gates de RBAC (`docs/01` §4.3) nem fluxo de tela (`docs/02`). Onde o 01/02 já documenta bem,
> aqui há só a referência.
>
> Origem: auditoria de leitura de 2026-08-06 sobre ~44k linhas de Python e ~46k de TypeScript.
> Última revisão: **2026-10-23** (feature 310, lote de 23/10: o pagamento da Loja
> Virtual — a máquina de estados do pedido e do aviso, a regra única `decidir_pagamento` e as
> invariantes do §4).
> Antes: **2026-10-22** (feature 315, em branch: o pedido de cancelamento antes do ato, §1 "Antes do ato").
> Antes: **2026-10-21** (feature 313, em produção desde 22/10 ~04:58: a ordem da conta do orçamento, o desconto e o PIX na linha
> "Orçamento" de §6, e o BV do evento pelo cheio nas invariantes do BV, §1). Antes: **2026-10-20** (feature 306: o fluxo de cancelar, as invariantes 18 a 26 da Agenda e
> 6 a 10 do Financeiro, e as correções no lugar da exclusão, do grupo, da cobrança, da regra de
> comissão, do estorno, da cascata da DRE e da comissão exibida). Antes: **2026-10-20** (feature 309: produtos de tabela — preço fixo fora do markup,
> vagas congeladas e teto pela tabela — na linha Orçamento do §5). Antes: **2026-10-15** (feature 307: data especial pela data do evento na linha Orçamento
> do §5 e o teto das vagas seguindo a data do evento, §3). Antes: **2026-09-30** (feature 303: fluxos de sincronização, "Sincronizar", exclusão e
> devolução ao Google; invariantes 13-17 da Agenda; invariante 6 do frontend). Antes: **2026-08-06**.

---

## 0. Os três estágios de arquitetura

Toda estranheza deste backend se explica por uma migração Jinja → API+SPA em andamento. Cada domínio
está num destes estágios — saber qual poupa meia hora de leitura:

| Estágio | Como é | Domínios |
|---|---|---|
| **3 — nasceu desacoplado** | só `*_ops.py` puro + endpoints JSON. Sem blueprint Jinja | `impressoes3d/`, `marketing/` |
| **2 — extraiu ops, manteve Jinja** | `*_ops.py` + blueprint Jinja legado + API, os três vivos | `gastos/`, `clientes/`, `revisao/`, `orcamento/`, `educamanto/`, `formularios/`, `figurino/` |
| **1 — não extraiu** | a regra ainda mora no arquivo de rotas | `financeiro/`, `talents/`, auto-vínculo de `formularios/`, parser de Drive de `figurino/` |

**Todos os blueprints Jinja continuam registrados** (`app/__init__.py:525-542`). Onde há duplicação,
não é código morto: são **duas superfícies vivas com regras diferentes**, alcançáveis batendo direto
no host do Flask.

Convenção que se repete e vale reconhecer: docstring de módulo abrindo com *"Funções puras (sem
`request`/`render_template`/`flash`)"* — 20 arquivos declaram esse contrato e o cumprem. A única
exceção é `virtuais_ops.py:28`, que importa `current_app` para ler config (aceitável — não é
`request`).

---

## 1. Agenda e Eventos

Movido para [regras-de-negocio/agenda-e-eventos.md](regras-de-negocio/agenda-e-eventos.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.

---

## 2. Financeiro

Movido para [regras-de-negocio/financeiro.md](regras-de-negocio/financeiro.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.

---

## 3. Gastos — o modelo a copiar

Movido para [regras-de-negocio/gastos.md](regras-de-negocio/gastos.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.

---

## 4. Loja de Interações Virtuais (features 205 e 310)

Movido para [regras-de-negocio/loja-virtual.md](regras-de-negocio/loja-virtual.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.

---

## 5. Portal do Artista — o padrão a propagar

Movido para [regras-de-negocio/portal-do-artista.md](regras-de-negocio/portal-do-artista.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.

---

## 6. Demais domínios

Movido para [regras-de-negocio/demais-dominios.md](regras-de-negocio/demais-dominios.md) pela feature 359
(23/11/2026), com o texto e a numeração interna intactos.
RH (jornada, ponto, ausência e férias, feature 363) tem nota própria: [regras-de-negocio/rh.md](regras-de-negocio/rh.md).

---

## 7. Núcleo transversal do backend

| Arquivo | Papel | Nota |
|---|---|---|
| `app/__init__.py` (662) | factory + infra de request | `create_app()` ocupa 341-662 e acumula 13 responsabilidades |
| `app/models.py` (2.577) | fonte única de schema, 68 tabelas | sem docstring de módulo nem índice; banners de seção só a partir da linha 1162 |
| `app/constants.py` (260) | apesar do nome, 88% constantes de features; RBAC na linha 231 | contém 2 funções de negócio: `event_requires_client` (`:17`) e `now_sp` (`:114`) |
| `app/config.py` (192) | `Config` → `Development`/`Production` por `FLASK_ENV` | `_db_url()` converte `postgres://` → `postgresql://`; `_suppress_mail()` (`:21-39`) impede e-mail real quando o banco é local; `_resolve_secret_key()` (`:42-82`) nunca usa chave fraca em produção |
| `app/storage.py` (376) | abstração de arquivo (local ou S3/R2 por `USE_S3`) | **exemplar em documentação.** `save_file` (`:160`) comprime imagem (máx 1200px, JPEG q85) e grava com nome UUID |
| `app/api_utils.py` (50) | envelope de erro + `api_login_required` | curto e perfeito |
| `app/money.py` (118) | `format_brl`/`parse_brl` | puro de propósito (sem Flask/DB), para poder ser importado no factory |
| `app/utils.py` (84) | `unaccent_lower_sql` (busca sem acento sem extensão), `json_for_script` (anti-XSS), `audit()` | ⚠️ `audit()` **não comita** — quem chama comita |
| `app/maps.py` (124) | Distance Matrix + Places | a chave nunca sai do servidor |
| `app/email_service.py` (707) | Flask-Mail + HTML por helpers | `send_async` (`:21-58`) empacota objetos ORM como `(classe, pk)` e recarrega dentro da thread — sem isso a sessão estoura |

**As 7 threads de background** repetem o mesmo esqueleto: talent-sync, calendar-sync,
review-cleanup, virtual-sweep, **email-bounce** (feature 219), **invite-reminders** (231) e
**backup-drive** (264) — as três últimas não constavam nesta contagem até a feature 266.
A diferença que importa: **calendar-sync, virtual-sweep, email-bounce e invite-reminders fazem
claim atômico** entre workers gunicorn; **talent-sync e review-cleanup não**. Review-cleanup
justifica (é idempotente — e desde a 272 o mesmo laço roda também a retenção das notificações,
`notificacoes_ops.limpar_antigas`, idempotente pelo mesmo motivo); talent-sync não justifica nada, e `app/talents/importer.py` lê
`ImportState.last_row` no início (`:179`) e grava no fim (`:343`) sem lock — dois workers
processam as mesmas linhas da planilha.

`invite_reminders.py` é o **molde para qualquer aviso por data** (janela de horário, máximo de
lembretes, claim atômico); nenhuma das 7 toca cobrança de cliente — ver a spec da feature 267.

**Link que sai por e-mail nunca vem do request nem de env não conferida** (hotfix 269b).
`PORTAL_URL` e `PUBLIC_BASE_URL` passam por `config._url_para_fora`: endereço local só é aceito em
processo que não envia e-mail de verdade, senão vale a constante pública (`PORTAL_BASE_URL` /
`PLATFORM_BASE_URL`) e o boot grita no log. Segunda camada em `email_service._send`: corpo com link
local não é enviado. Motivo: a env da produção estava com `http://localhost:5000` e o convite do
artista — e o link de redefinição de senha — apontava para lá.

**E-mail local é bloqueado por config, não por banco.** `SiteSetting.email_notifications_enabled` vem
ligado na cópia local do banco de produção; a trava real é `MAIL_SUPPRESS_SEND`
(`config.py:21-39`), checada antes (`email_service.py:538`).

---

## 8. Frontend

### Pacotes compartilhados

- **`@manto/api-client`** — `apiFetch<T>` é a **única porta** para `/api/*`: manda
  `credentials: "include"`, **omite `Content-Type` de propósito quando o body é FormData** (senão o
  boundary do multipart quebra) e traduz o envelope de erro em `ApiRequestError` com `.status` e
  `.fields`. `assetUrl(path)` detecta `http(s)://` e **não** prefixa, porque fotos legadas importadas
  do Drive já guardam URL absoluta (`client.ts:44-51`).
  **`createQueryClient()` define `staleTime: 30_000` e `refetchOnWindowFocus: false`** — é por isso
  que invalidação faltante **não se conserta sozinha**: o dado errado fica na tela.
- **`@manto/money`** — `formatBRL` devolve `"1.234,56"` **sem prefixo R$**. `MoneyInput` guarda valor
  numérico cru no state e string mascarada na tela; ⚠️ renderiza `<input>` **sem classe nenhuma** (o
  pacote não depende de `@manto/ui`), então o call site precisa vestir o campo.
- **`@manto/ui`** — 21 arquivos. Componentes e helpers com docstrings boas, **mas sem README/catálogo**
  (não existe nenhum `.md` em `frontend/`). Duas regras de acessibilidade que só existem em comentário
  e valem como regra do projeto: **`text-gold` reprova AA (3.25:1) — use `text-gold-ink` para texto**
  (`badge.tsx:19-21`); **`text-line` é token de borda de 1px, invisível como ícone (1.2:1) — use
  `text-muted`** (`portal/StarRating.tsx:46-49`).

### Invariantes do frontend

1. **Horário de parede.** Para preencher `<input type=date/time>` ou comparar datas, **recorte a
   string** (`lib/horaLocal.ts`: `dataDeIsoLocal`, `horaDeIsoLocal`, `hojeYmd`).
2. **RBAC é do servidor.** Ou o payload traz a chave (bloco ausente = seção não renderiza), ou traz
   `flags.<nome>`. Filtro de UI é conveniência, nunca fonte de verdade.
3. **Papel efetivo.** Com "Ver como" ativo, o SUPERADMIN conta **só** com o papel simulado
   (`agenda_read.py:127-133`; `navigation.tsx:66`). `useImpersonate` chama `invalidateQueries()` sem
   argumento — invalida tudo, de propósito.
4. **Escrita de evento devolve o `EventoDetalhe` inteiro.** `useEventMutation`
   (`lib/eventDetail.ts:14-23`) grava a resposta com `setQueryData(["event", eventId])` — a tela
   re-renderiza sem refetch e sem merge no cliente. **Todo hook novo de escrita de evento deve seguir
   isso.**
5. Arquivo do Flask sempre via `assetUrl()`; dinheiro sempre via `formatBRL`.
6. **Todo elemento fixo no topo soma a altura da faixa** "eventos sumiram do Google Agenda"
   (feature 303): 40 px, `sticky top-14 lg:top-0 z-[25]`, só quando ela está na tela. Quem gruda
   no topo ou rola até uma âncora lê `useFaixaSumidosVisivel()` (observer passivo — nunca um
   segundo hook com poll) e escolhe entre duas classes literais inteiras (a régua de abas do evento
   vai de `top-14 lg:top-0` para `top-24 lg:top-10`; as âncoras da Home, de `scroll-mt-16
   lg:scroll-mt-4` para `scroll-mt-28 lg:scroll-mt-14`). O `z-[25]` fica acima da régua (`z-20`)
   e abaixo da barra do mobile e do sino (`z-30`).

### Armadilhas já pagas (registradas no código)

- Modal centralizado: **flex, nunca `translate`** (`dialog.tsx:45-58`) — o Framer escreve `transform`
  inline e vence a classe; o bug atingiu 11 telas.
- O grid de duas colunas do detalhe do evento precisa de `[&>*]:min-w-0`, senão o card de casting
  estoura a viewport do celular (`EventDetailPage.tsx:24-31`).
- `AccordionRow.summary` **não pode conter elemento interativo** — ele é renderizado dentro do
  `<button>` de expandir; use `actions` (`accordion-row.tsx:7-14`).
- **Invalidação por prefixo do TanStack Query só alcança chaves FILHAS**: `["gastos-recorrentes"]`
  não invalida `["gastos-recorrentes-historico", id]`.
- **`/api/financeiro/pagamentos/set-status` é poliforme**: escreve em `CommissionPayment`,
  `RecurringExpenseEntry`, `SalaryPayment` ou `Role` conforme `item_type`. Qualquer mutação sobre ele
  precisa invalidar os **quatro** domínios de cache.
- `VideoPlayer` existe duas vezes com propósitos distintos (`apps/public` = catálogo MP4/Drive/Vimeo;
  `internal/components/revisao` = player com scrubber e marcadores de comentário). **Não é
  duplicação.**

### Onde mexer para X

| Quero | Faço |
|---|---|
| Tela nova no ERP | rota em `internal/src/App.tsx` + item em `lib/navigation.tsx` (com `isVisible`) + módulo em `lib/` + página em `pages/` — exceção: `/notificacoes` (272) não tem item de menu, a entrada é o sino |
| Avisar alguém de um fato (em vez de e-mail) | constante `KIND_*` + entrada em `DESTINATARIOS_POR_KIND` + `notificar_x()` em `app/notificacoes/notificacoes_ops.py` + uma chamada no ponto do fato (mesma transação quando o fato ainda não comitou; em rotina de fundo, quem comita é a rodada) |
| Algo sempre visível no shell (sino, atalho) | slot `headerActions` do `AppLayout` (`packages/ui`) — renderizado na linha da marca (desktop) e na barra superior do mobile |
| Campo novo no evento | tipo em `lib/agenda.ts` (`EventoDetalhe`) + seção em `components/EventDetail/` + mutação via `useEventMutation` |
| Componente compartilhado | `packages/ui/src/components/` + **export nomeado em `packages/ui/src/index.ts`** |

---

## 9. O que esta auditoria NÃO cobriu

Declarado explicitamente para você não confundir ausência com inexistência:

- **`app/admin/`, `app/auth/`, `app/cadastro/`, `app/catalogo/`, `app/cli.py`, `app/drive_migration.py`**
  não foram auditados em profundidade. Aparecem aqui só onde outro domínio os cita.
- **`migrations/`** (115 arquivos): só se verificou a cadeia de revisões e o head. O conteúdo das
  migrations não foi lido.
- **`seed.py`, `sync_worker.py`, `run.py`, `reset_beta.py`** e os scripts na raiz do repositório: não
  auditados.
- **`specs/`**: não auditado.
- **Testes e2e Playwright** de `apps/internal` e `apps/public`: existência registrada, conteúdo não
  auditado. `apps/portal` **não tem nenhum teste**.
- **Templates Jinja** (`app/templates/`): contabilizados por tamanho e alcançabilidade, não lidos.
- **Cobertura de segurança**: não houve revisão de segurança dedicada. Os pontos de segurança citados
  (allowlist de `/uploads`, `portal_links.py`, webhook não assinado, `origin_hash`) apareceram como
  subproduto da leitura, não de uma varredura sistemática.
