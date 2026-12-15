# Guia de Desenvolvimento — Manto Platform

O sistema está em produção no **Render** desde 28/08/2026 (auto-deploy do GitHub: todo push na
`main` dispara build e deploy, ~60s). O blueprint é o `render.yaml` na raiz — é o único arquivo que
descreve produção. A conta do Railway foi banida em definitivo em 28/08/2026; nenhuma instrução
antiga que o cite continua válida (história em `docs/03`, entrada 264; registro do incidente em
`docs/decisoes/CONTINGENCIA_RENDER.md`).

Este guia é o **como**: rodar localmente, escrever a verificação, publicar e operar a produção.
Princípios e portões: `.specify/memory/constitution.md`. Regras de trabalho do agente:
`CLAUDE.md`. Contrato técnico do deploy: `docs/01_SISTEMA_E_BANCO.md` §5.

---

## Branches

| Branch | Propósito |
|--------|-----------|
| `NNN-nome-da-feature` | Nível 1 (feature): criada pelo `/speckit-specify` (o hook `before_specify` aloca o `NNN` e faz o `git checkout -b`) |
| `NNNb-nome` | Nível 2 (correção): criada à mão a partir da `main`, herdando o número da feature que conserta |
| `main` | Produção — todo push dispara deploy no Render |

**Merge na `main` é o deploy.** Trabalhe sempre numa branch; só faça o merge com a mudança
verificada (portões da constituição) e quando o dono pedir. A branch `dev` que existia como
"tronco de desenvolvimento" morreu em 23/04/2026 (887 commits atrás da `main`) e foi apagada —
não a recrie.

```bash
# Nível 1 — o /speckit-specify cria a branch NNN-nome e a pasta specs/NNN-nome/ (não faça à mão)

# Nível 2 — correção pequena
git checkout main && git pull
git checkout -b 267b-nome-curto            # herda o número da feature que conserta
# ... trabalha, verifica ...
git add caminho/do/arquivo                 # nunca `git add -A`: a raiz tem tokens e untracked
git commit -F mensagem.txt                 # mensagem multi-linha por arquivo (PowerShell 5.1)

# Publicar (só quando o dono pedir — é produção)
git checkout main
git merge --no-ff 267b-nome-curto -m "merge: 267b — título"
git push origin main                       # Render detecta e deploya em ~60s
```

---

## Como nasce uma mudança (constituição, Princípio VI)

| | Nível 1 — FEATURE | Nível 2 — CORREÇÃO |
|---|---|---|
| Quando | migration, endpoint novo, tela nova, mais de um domínio, ou o dono chamou de feature | hotfix de feature entregue; ajuste pequeno num domínio sem migration; só docs/harness |
| Número | `/speckit-specify` aloca `max(specs/, branches, refs remotos) + 1` | pasta `specs/NNNb-nome/` à mão (sufixo da feature-mãe) |
| Comandos | `/speckit-specify` → `-clarify` → `-plan` → `-checklist` → `-tasks` → `-analyze` → `-implement` → `-converge` | só `/speckit-clarify` (os demais exigem `plan.md`) |
| Artefatos | `spec.md`, `plan.md`, `tasks.md`, `checklists/`, `verify_NNN.py` | `spec.md` curto, `verify_NNNb.py` se toca comportamento |
| Sempre | entrada no topo de `docs/03` + docs por fonte única + portões | idem |

- `.specify/feature.json` é o ponteiro que todos os scripts do Spec Kit leem. O `/speckit-specify`
  o grava; no Nível 2 aponte-o à mão (`{"feature_directory": "specs/NNNb-nome"}`). Nunca apague.
- Os sufixos `b`/`c` são ignorados pelo alocador: hotfix não consome número. `docs/03` registra a
  entrega, não reserva número; plano que enumera trabalho futuro usa números provisórios.
- Commits: `feat(NNN):`, `fix(NNNb):`, `docs(NNN):`, `chore(NNN):`, `merge: NNN — …`.

---

## Rodando localmente

### Pré-requisitos

```bash
pip install -r requirements.txt -r requirements-dev.txt   # ruff vem no -dev
cd frontend && npm install                                  # workspaces: 3 apps + 3 pacotes
```

### Banco: `manto_local`, a cópia da produção

Sem `DATABASE_URL`, o app cai em SQLite (`app/config.py`). Isso serve só para o app subir —
**nenhuma verificação vale nesse modo** (constituição, Stack e Portões). Desenvolvimento e
verificação rodam contra `manto_local`, a cópia local do Postgres de produção.

`scripts/db/` **não é versionado** (contém caminhos e credenciais locais). O que ele contém:

| Script | Faz |
|---|---|
| `run-local.ps1` | define `DATABASE_URL` a partir de `.local-db-url` e sobe o Flask (`python run.py`) |
| `refresh-local-db.ps1 [-Fresh]` | restaura o dump mais recente em `manto_local`; `-Fresh` baixa um dump novo da produção antes |
| `backup-railway.ps1` | nome herdado — dumpa o Postgres **do Render** (URL externa em `.railway-db-url`) para `backups/manto_<data>.dump`; roda sozinho às 02:00 pela Tarefa Agendada |
| `verify_<n>.py` (antigos) | verificações anteriores à 266; as novas vivem em `specs/NNN-nome/` |

Segredos de banco ficam em `.local-db-url` (local) e `.railway-db-url` (produção; nome herdado) —
ambos gitignored.

### Subir o app

```powershell
$env:MANTO_SEM_THREADS = '1'; $env:FLASK_ENV = 'development'   # SEMPRE — ver abaixo
.\scripts\db\run-local.ps1
```

Ou pelo Browser pane (`.claude/launch.json`): `manto-backend-local` (5000, já com as duas
variáveis), `manto-internal` (5173), `manto-portal` (5174), `manto-public` (5175),
`manto-prod-server` (3000, `frontend/server.js`).

⚠️ **O `manto_local` é espelho FIEL da produção**: traz `SiteSetting.google_token`, as
credenciais de e-mail e as flags ligadas. Um processo apontado para ele **escreve no calendário
real** (`eventos@mantoproducoes.com.br`) e manda e-mail para artista de verdade. As travas
`_suppress_mail` / `_suppress_calendar_invites` (`app/config.py`) derivam do host do banco e
cobrem e-mail e convite; `MANTO_SEM_THREADS=1` desliga as threads de fundo (auto-import de
talentos, sync da agenda, backup) e `FLASK_ENV=development` segura o resto. Integração nova
precisa da própria trava (constituição XIV).

A terceira trava, da feature 303 (estendida pela 306), é `_suppress_calendar_event_writes` /
`CALENDAR_SUPPRESS_EVENT_WRITES`: deriva do host do banco e cobre **só** duas escritas no Google
Agenda. A devolução de evento marcado: travada, não sai nenhuma chamada — nem a consulta; a tela
responde "Este ambiente não escreve no Google Agenda". E a remoção no cancelamento (os dias que o
ato cancela e os ensaios deles): travada, o cancelamento conclui no banco, não sai nenhuma chamada
e o diálogo fica aberto com o aviso "Neste ambiente o Google Agenda não é alterado", citando os
ensaios. O evento marcado e a venda virtual (`virtual-local-…`) nem chamam o Google ao cancelar.
A sincronização, o "Limpar eventos fantasma" e o "Sincronizar" de um evento continuam **lendo** o
Google real no local (e a limpeza altera o espelho com o que leu), e criar, editar e excluir
evento, o "Cancelar ensaio" e a troca de tipo do show continuam **escrevendo** (dívida 69 do
`docs/05`). O escape `CALENDAR_ALLOW_LOCAL_EVENT_WRITES=true` libera as duas no local: a devolução
cria evento de verdade na agenda da empresa, que a produção importa minutos depois, e o
cancelamento tira da agenda da empresa um evento que segue vivo na produção (o sync de lá o marca
"Sumiu do Google Agenda" ou, se vazio, o apaga). Para conferir tela sem
escrever no Google, suba o backend com `scripts/db/run-local-sem-google.py` (dubla
`insert`/`update`/`delete`; a leitura continua real).

### Frontend

```powershell
cd frontend
npm run dev:internal        # staff (proxy Vite /api → Flask local; rode o backend em paralelo)
npm run dev:public          # visitante anônimo (catálogo, /cadastro, formulários, loja)
npm run dev:portal          # Portal do Artista (mobile-first)
npm run typecheck           # UM comando, cobre os três apps — nunca `npx tsc --noEmit` app a app
npm run build               # produção (os três apps)
```

Cada app precisa do SEU proxy de mídia no `vite.config.ts` (`/uploads`, `/catalogo/midia`,
`/catalogo/og`, `/portal/photo`); rota do React Router que compartilha prefixo com rota Jinja
(`/figurinos`) só entra por regex escopada ao sub-path.

---

## Variáveis de ambiente

O `.env` local (nunca commitado) carrega via `python-dotenv` **apenas em `run.py`** —
`python script.py` não o lê. Modelo comentado: `.env.example`. O que o código lê está em
`app/config.py` (`os.getenv`).

| Variável | Local | Produção (Render) |
|----------|-------|-------------------|
| `FLASK_ENV` | `development` | `production` |
| `DATABASE_URL` | `manto_local` (de `.local-db-url`) | injetada pelo `manto-postgres` (`fromDatabase`) |
| `MANTO_SEM_THREADS` | `1` em todo script e no preview | só em comando de manutenção no Shell/SSH |
| `SECRET_KEY` | qualquer valor | chave segura (`sync: false`) |
| `MAIL_*` | supressão automática (banco em localhost); `MAIL_ALLOW_LOCAL_SEND=true` só de propósito | reais (`sync: false`) |
| `CALENDAR_SUPPRESS_EVENT_WRITES` / `CALENDAR_ALLOW_LOCAL_EVENT_WRITES` | (ausentes) — a devolução ao Google, a remoção do Google no cancelamento e o evento de venda da loja virtual nascem **travados** (banco em localhost); `CALENDAR_ALLOW_LOCAL_EVENT_WRITES=true` só de propósito | **não definir** — destravadas por padrão; `CALENDAR_SUPPRESS_EVENT_WRITES=true` trava todas em qualquer ambiente (features 303, 306 e 310) |
| `INFINITEPAY_SUPPRESS_CALLS` / `INFINITEPAY_ALLOW_LOCAL_CALLS` | (ausentes) — a InfinitePay nasce **travada** (banco em localhost): reservar responde "Pagamento travado neste ambiente (cópia de teste)" e a reconsulta não sai, mesmo com a tag e o segredo reais do espelho. `INFINITEPAY_ALLOW_LOCAL_CALLS=true` **cobra de verdade** e o aviso iria para a produção — não use | **não definir** — destravada; `INFINITEPAY_SUPPRESS_CALLS=true` trava em qualquer ambiente (feature 310) |
| `INFINITEPAY_API_KEY` | (ausente) | opcional, `sync: false`, segredo — o dono cola no painel, nunca pelo chat. Com ela o link da loja vence junto com a reserva e aceita um pagamento só; sem ela, o link sem validade (`docs/05` 163). O log do deploy diz `[infinitepay] travada=… api_key=…` |
| `MANTO_PROXY_SECRET` | (ausente) | `sync: false`, segredo, o **mesmo** valor no `manto-backend` e no `manto-frontend` (feature 310). O Node manda em `X-Manto-Proxy-Secret`; o Flask só aceita o `X-Manto-Client-Ip` com essa prova. Ausente no backend = IP aceito sem prova e o boot avisa `[proxy] MANTO_PROXY_SECRET ausente`. Ordem segura: frontend primeiro, backend depois |
| `PORTAL_URL` | `http://localhost:5000` (opcional) | **não definir** — o default é `PORTAL_BASE_URL` (`https://portal.mantoproducoes.com.br`); valor local é ignorado por quem envia e-mail de verdade (269b) |
| `PUBLIC_BASE_URL` | (ausente) | **não definir** — default `PLATFORM_BASE_URL` |
| `GOOGLE_OAUTH_REDIRECT_URI` | `http://localhost:5000/google/callback` | URL pública registrada no Google Cloud Console + `/google/callback` (`sync: false`) — nunca copiar o valor local |
| `GOOGLE_CLIENT_ID/SECRET`, `GOOGLE_MAPS_API_KEY` | do `.env` | `sync: false` |
| `SESSION_COOKIE_DOMAIN` | (ausente) | **não definir** — cookie host-only basta; trocar o domínio é mudança de duas partes (`SESSION_COOKIE_DOMINIOS_OBSOLETOS`) |
| `CORS_ALLOWED_ORIGINS` | (ausente) | lista dos domínios públicos (`render.yaml`) |
| `AUDIT_AGENT_TOKEN`, `MARKETING_AGENT_TOKEN` | arquivos `.audit-agent-token` / `.marketing-agent-token` | `sync: false` — **hoje ausentes no painel** (os agentes semanais respondem 404; pendência em `docs/05`) |
| `BACKUP_DRIVE_FOLDER_ID` | (ausente = backup desligado) | id do Drive compartilhado |
| `USE_S3` | `false` | `false` — os arquivos moram no disco persistente do `manto-backend` |

Regra: **nunca copiar o `.env` inteiro para o painel** — foi assim que `PORTAL_URL=localhost`
entrou em produção e todo link de e-mail saiu morto (269b). Os `sync: false` são preenchidos um a
um pelo dono.

### Google OAuth em desenvolvimento

O Google OAuth exige que a URI de redirecionamento esteja registrada no Console do Google. Para
usar localmente:

1. Acesse [console.cloud.google.com](https://console.cloud.google.com) → seu projeto →
   **APIs & Serviços → Credenciais**
2. Edite o **OAuth 2.0 Client ID**
3. Em **URIs de redirecionamento autorizados**, adicione: `http://localhost:5000/google/callback`
4. O `.env` local já aponta para essa URI:
   ```
   GOOGLE_OAUTH_REDIRECT_URI=http://localhost:5000/google/callback
   ```

---

## Migrations

Migrations são **escritas à mão**. Copie o cabeçalho de uma migration recente em
`migrations/versions/`, ponha `down_revision` = head atual (`flask db heads`), escreva `upgrade()`
e `downgrade()` com **só a mudança da sua feature**, e aplique no `manto_local`:

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
python -m flask db heads
python -m flask db upgrade
```

**Nunca rode `flask db migrate`** (autogenerate; está em `deny` no `.claude/settings.json`):
`flask db check` acusa um drift antigo entre `models.py` e o banco (índices, FKs, a UNIQUE de
`clients.phone`) que não é seu — ele entraria na migration e o `flask db upgrade` do start
derrubaria a produção. Commite o arquivo da migration junto do código que a motivou e confira
que não ficou untracked.

### Ensaio de migração destrutiva (obrigatório antes do merge)

O `manto_local` já está migrado e não prova nada sobre o estado da produção. Antes de mergear
uma migration que apaga, altera ou cria UNIQUE:

1. Dump fresco da produção (`.\scripts\db\backup-railway.ps1`).
2. `psql -c "CREATE DATABASE manto_preflight"` + `pg_restore --no-owner --no-privileges` do dump
   (URL com esquema `postgresql+psycopg://`).
3. `DATABASE_URL=<preflight>` e a sequência real do deploy: `flask db upgrade` e `python seed.py`.
4. Exercite os dados que só existem lá; guarde um recorte pré-migração em arquivo.
5. Drope o banco descartável (é cópia de dados reais).

---

## Escrever um `verify_<n>.py` (constituição, Princípio VIII)

Vive em `specs/NNN-nome/verify_NNN.py`, versionado. Modelo: `specs/266-costuras-funil/verify_266.py`.
Skill: `manto-verify`.

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'
.venv\Scripts\python.exe specs\NNN-nome\verify_NNN.py
```

Esqueleto:

- docstring com os cenários e o comando; `sys.stdout.reconfigure(encoding="utf-8")`;
  `REPO_ROOT` no `sys.path`; `FLASK_ENV`/`DATABASE_URL` com `setdefault`;
- `app = create_app()`; `TESTING = True`; `RATELIMIT_ENABLED = False`;
- **conexão separada** (`create_engine(DATABASE_URL)` + `_no_banco(sql)`) para TODA asserção de
  escrita — o autoflush da sessão do app esconde falta de commit (hotfix 257);
- usuário descartável com `set_password()` e login **só** por `POST /api/auth/login` — sessão
  montada com `session_transaction()` devolve 401;
- setup de banco dentro de `app.app_context()`, requisições HTTP **fora** dele — contexto
  persistente faz o `g` sobreviver e `/api/auth/me` responde 200 até para cookie inválido;
- teste de cookie (duplicado, domínio, ordem) exige `app.test_client(use_cookies=False)` — o
  test_client reescreve o cabeçalho a partir do próprio jar;
- um cenário que **deve falhar** (papel sem permissão → 403/404);
- limpeza no `finally`: `db.session.rollback()` → `user.roles.clear()` → `db.session.delete(user)`
  (delete em massa estoura a FK de `user_roles`);
- prefixo único nos dados (`__vNNN_`); saída `N/N OK`; código de retorno 1 se algo falhou.

Fixtures que não explodem: nunca criar `EventRole` com `character_name` inventado (o sync do
Google apaga a role e dispara e-mail de remoção a artista real — assuma role com
`talent_id IS NULL`); datas distantes para isolar cenários de agenda; excluir show cascateia para
ensaios.

### Estado conhecido do `manto_local`

- `SiteSetting.manto_address` costuma ter lixo de verify antigo → toda conta de distância devolve
  400 "Endereço não encontrado pelo Google Maps". Restaure um endereço real (ou
  `refresh-local-db.ps1`) antes de suspeitar do código.
- `SiteSetting.google_maps_api_key` está vazia no espelho; a chave vem do `.env`, que script cru
  não lê.
- A senha do SUPERADMIN local muda a cada verify (eles chamam `set_password`): redefina, não peça.

---

## Publicar (skill `manto-deploy`)

1. Portões da constituição verdes: `cd frontend && npm run typecheck`, `ruff check` nos tocados,
   `verify_NNN.py`, tela aberta, docs por fonte única.
2. `git status --short` limpo; `migrations/versions/` sem untracked.
3. Tocou o `startCommand` do `render.yaml`? `python scripts/validar_startcommand.py` verde e
   **commit sozinho**, fora do horário, com os Events do Render abertos.
4. Horário: em lote e fora do expediente (~19h BRT em diante). Cada deploy abre ~1 min de 502 na
   porta pública (o `manto-frontend` não tem healthcheck).
5. Merge na `main` + `git push origin main`. Acompanhe os Events dos dois serviços.
6. Sonda o **backend** por um endpoint `/api/`:
   ```powershell
   curl.exe -s https://app.mantoproducoes.com.br/api/formularios/comum/schema
   ```
   JSON = Flask no ar e migration aplicada. **Nunca** `/health` na URL pública (cai no fallback da
   SPA e devolve 200 com o Flask morto). 502 isolado nos primeiros minutos é troca de container —
   repita. `curl -w '%{http_code}' || echo 000` vira `000000` em falha.
7. Caiu? `git revert <merge>` + push. Antes de um segundo deploy às cegas, peça ao dono o log do
   painel.
8. **Conte à equipe** (skill `manto-novidades`): `PYTHONUTF8=1 python scripts/novidades.py` lista
   o que entrou na `main` desde o último aviso (`docs/novidades/ULTIMO_AVISO`); `--rascunho` monta
   `docs/novidades/<hoje>.md` com uma mensagem de WhatsApp por grupo; depois de enviar, `--marcar`.
   O gancho `scripts/hooks/pre-push` (copie para `.git/hooks/pre-push` em máquina nova) imprime
   no push da `main` quantas mudanças ainda não foram contadas.

---

## Publicar o app (feature 386)

Publicar o app **não é** push na `main` (constituição, Operação e Deploy, item 8;
`docs/decisoes/2026-12-12-publicar-o-app-nao-e-push-na-main.md`).

- **Tela e servidor**: o push de sempre (seção acima). O aplicativo instalado carrega o site e recebe
  a tela nova na abertura seguinte. Nada a fazer nas lojas.
- **Casca** (`mobile/`): só quando ela própria muda (plugin, permissão, ícone, versão do Capacitor).
  É trabalho do Mac, a pedido do dono. `mobile/**` está fora do `buildFilter` do `render.yaml`.

Antes de mexer na casca ou em `@manto/nativo`:

1. Toda chamada a função do aparelho passa por `temPlugin()`. Quem não atualizou o app carrega as
   SPAs de hoje: função que a casca instalada não tem some da tela ou cai no comportamento do navegador.
2. Plugin novo entra nos dois lados com a **mesma versão**: `frontend/packages/nativo/package.json`
   (o JavaScript, que vai no bundle do site) e `mobile/package.json` (a parte nativa).
3. Depois de mexer no `mobile/capacitor.config.ts`, na lista de plugins ou na versão do Capacitor,
   refaça a "Conferência da ponte" de `specs/386-app-celular/prototipo.md` (Passo 2), inclusive num
   build de release.

Gerar para teste (no Mac; detalhe em `specs/386-app-celular/quickstart.md`, parte A):

```bash
cd mobile
npm ci && npm run typecheck
npm run sincronizar -- android      # ou ios; sem MANTO_HOST aponta para a produção
```

- Para testar contra outro servidor: `MANTO_HOST=<host> npm run sincronizar -- android`. Para voltar,
  **apague o `mobile/.env.local`**: esquecido, o próximo build sai apontando para o servidor de teste.
- O APK de depuração instala-se por `adb` e não se repassa.
- Chave de envio do Android, `.p8` da Apple, `google-services.json` e `GoogleService-Info.plist` ficam
  no gerenciador de senhas do dono e na máquina que gera o pacote. Nunca no git (o `.gitignore` e o
  gancho `scripts/hooks/checar_segredos.py` conhecem os nomes) e nunca no Windows.

O que é do aparelho se prova pelo roteiro de aparelho (`quickstart.md`, parte B), registrado em
`specs/386-app-celular/aparelho.md`. O envio às lojas (assinatura, formulários, revisão) é a Entrega 4
da 386 e ganha o passo a passo aqui quando as contas de desenvolvedor existirem.

---

## Operar a produção (Render)

- **SSH**: `ssh -i ~/.ssh/render_manto_ed25519 <srv-id>@ssh.oregon.render.com` — ids e o mapa do
  disco em `docs/01` §5.3. O backend tem o disco (`/opt/render/project/src/instance`) e o
  `.venv/bin/flask`; a sessão já vem com as env vars do serviço. Plano B: Shell do painel.
- **Comando de app**: `cd /opt/render/project/src && MANTO_SEM_THREADS=1 PYTHONPATH=$PWD
  .venv/bin/flask <cmd>` — sem `MANTO_SEM_THREADS` sobem auto-import de talentos (escreve no
  banco), sync da agenda e backup; sem `PYTHONPATH` o 3.11 não põe o CWD no `sys.path`.
- **Rodada longa**: `setsid nohup … > instance/x.log &` só sem push na fila — deploy troca o
  container (mata `nohup`, limpa `/tmp`, que é RAM: temporário grande vai para `instance/`).
- **Mídia**: `flask fix-heic → compress-images → warm-thumbnails` e `midia-orfa` rodam LÁ, com
  dry-run antes de `--execute`; o conjunto de arquivos local é outro.
- **Bug com dado real**: dump noturno (`backups/manto_AAAA-MM-DD_0200.dump`) restaurado em banco
  descartável — nunca conexão direta na produção. Timestamps do banco são UTC.
- **"Não consigo acessar"**: exonere o servidor em três níveis com a sessão REAL da pessoa (ops
  direto no ORM; gunicorn no ar; caminho público com cookie assinado) antes de culpá-lo — na 294 o
  defeito era o portal engolir o motivo.
- **Env nova**: o dono preenche o painel; mudar env redeploya (janela de 502).

### Loja de Interações Virtuais — pagamento (feature 310)

- **Ligar e desligar a loja**: `/admin/configuracoes` → card "Pagamento da Loja de Interações
  Virtuais" → caixa **"Pagamento da loja ligado"** → Salvar (Superadmin; fica no `AuditLog`). Nasce
  desligada — depois do deploy da 310 a loja fica fechada até alguém ligar. Desligada, a campanha
  publicada continua visível, reservar responde "As reservas estão fechadas por enquanto." sem travar
  horário, e publicar é recusado; aviso, retorno e reconsulta dos pedidos já abertos continuam
  fechando, então desligar não perde pagamento. "Gerar segredo novo" só se o segredo vazou: a tela
  mostra quantos pedidos aguardam pagamento, e o anterior vale 24 h.
- **Teste de R$ 1** (à noite, com o dono — o Pix sai da conta dele): roteiro em
  `specs/310-pagamento-loja-virtual/quickstart.md` §2. Campanha de teste publicada com **"Aparece na
  vitrine" desmarcada** e horários a mais de 2 h; o dono paga e devolve pelo app da InfinitePay. A
  limpeza (spec R-21) é um script com simulação, no Shell do `manto-backend`, com OK do dono:
  ```bash
  cd /opt/render/project/src && MANTO_SEM_THREADS=1 PYTHONPATH=$PWD \
    .venv/bin/python specs/310-pagamento-loja-virtual/limpar_venda_teste.py --pedido N            # confira
  # … e então o mesmo comando com --execute
  ```
  O pedido fica `cancelado` (histórico e avisos ficam), o horário volta a livre, saem evento,
  escala, entrega, presente 3D e o evento do Google, e a venda sai de vendas, comissão e DRE. Recusa
  pedido de campanha listada na vitrine sem `--forcar`. Depois, pausar a campanha de teste.
- **Trava local**: `INFINITEPAY_SUPPRESS_CALLS` nasce verdadeira com o banco em localhost — no
  `manto_local` nenhum link nasce e nenhuma reconsulta sai, mesmo com a tag e o segredo reais do
  espelho (o aviso local apontaria para a produção). Para testar o fluxo, os verifies usam dublês;
  não ligue `INFINITEPAY_ALLOW_LOCAL_CALLS`.
- **Deploy durante a campanha** (a R-20 da 310 caiu na feature 340): o aviso de pagamento entra pelo
  `manto-avisos`, um serviço sem disco que não cai num push, e espera na caixa
  (`virtual_payment_inbox`) até o backend voltar — não há mais janela proibida por pagamento. O que
  continua: push que mexe no backend abre ~1 min de 502 para a equipe (de preferência a partir das
  19h); migration e `startCommand` só à noite; depois de **cada** deploy, conferir a aba
  **"Pagamentos a conferir"** (`/virtuais/devolucoes`) e o painel "Seus Checkouts" da InfinitePay.
- **Receptor vivo**: `GET https://manto-avisos.onrender.com/health/banco` → 200 `{"ok": true}`
  (o `/health` só prova o processo). Log do receptor: `[avisos] <código> id=<linha>`, sem a URL; log
  do backend: `[caixa-de-avisos] {...}` quando drena.
- **Desligar o caminho novo sem deploy de código**: env `INFINITEPAY_AVISO_BASE_URL =
  https://app.mantoproducoes.com.br` no `manto-backend` — os links novos voltam a avisar a rota antiga
  do backend, que continua registrada. Links já abertos seguem com o endereço com que nasceram.
- **Linha parada na caixa**: o sino "Loja virtual: aviso de pagamento parado na caixa" sai com 1 h
  sem dreno. Ver `select id, received_at, attempts, error from virtual_payment_inbox where drained_at
  is null` no Shell do backend e o log `[virtuais] caixa:`.

---

## Estado do repositório nesta máquina

- Vivo e **não versionado**: `scripts/db/`, `scripts/oneoff/`, `.env`, `.local-db-url`,
  `.railway-db-url`, `.audit-agent-token`, `.marketing-agent-token`, `recuperacao/`, `backups/`,
  `instance/`. "Pode apagar que o git guarda" é falso para tudo isso — mova para
  `Desktop\Manto_Platform_arquivo\` (nada foi apagado na limpeza de 19/08/2026; está lá).
- A pasta é sincronizada pelo Google Drive Desktop (`.tmp.drive*` na raiz). Se for intencional,
  exclua `.git/`, `instance/` e `backups/` do sync — são segredos e dados reais.
- **Gancho de segredos (359).** `scripts/hooks/pre-commit` (copie para `.git/hooks/pre-commit` em
  máquina nova) barra o commit que leva arquivo de segredo (`.env*`, tokens, `*.pfx`, dump — mesmo
  com `git add -f`) ou linha nova com senha de Postgres remoto, chave de API ou chave privada. A
  regra mora em `scripts/hooks/checar_segredos.py`; falso positivo se corrige lá, nunca com
  `--no-verify`. O Claude também não lê `.env`, tokens nem `.railway-db-url*` (`deny` em
  `.claude/settings.json`); o `.local-db-url` fica liberado porque os verifies precisam dele.

---

## Estrutura de módulos

Mapa completo: `docs/00_MAPA_DO_SISTEMA.md` §3. Em resumo: `app/api/<dominio>_read.py` |
`_write.py` = endpoints JSON (registrados em `app/api/__init__.py`); `app/<dominio>/<nome>_ops.py`
= núcleo de negócio puro; `app/<dominio>/routes.py` = resíduo Jinja (remoção pausada);
`frontend/apps/{internal,public,portal}` + `frontend/packages/{ui,api-client,money}`.
