# ler_topologia-do-front

## Resumo

Topologia conferida em C:/tmp/mp386 (HEAD d3e9125a, árvore limpa). Produção é UM serviço Node (`manto-frontend`, Render) com três domínios custom (app, portal, alo) na frente de um Flask sem domínio próprio; a escolha do bundle é por CAMINHO (`/` interno, `/portal/` portal, `/catalogo/` público) e vale em qualquer host, então em `app.mantoproducoes.com.br` o sistema e o portal são a MESMA origem (mesmo cookie `session`, host-only, Secure, Lax); em `portal.mantoproducoes.com.br` só existe o portal (raiz dá 302 para `/portal/`). O front fala com a API por caminho relativo (`VITE_API_BASE_URL` vazia), cookie de sessão e nada mais (sem token, sem cabeçalho próprio). Já existe meia PWA só no app interno: manifest, ícones 192/512/180, service worker só de Web Push (sem cache) e detecção de "app instalado" (`estaComoAppInstalado`). O portal não tem manifest, ícone, service worker nem push. Não existe detecção de versão nova do bundle nem aviso de "atualize"; o que existe é `index.html` com `no-cache` e assets com hash imutáveis. Não há nada de Capacitor, `.well-known`, links universais, `viewport-fit=cover` nem `apple-mobile-web-app-capable` no repositório. Pontos que travam o plano se ignorados: (1) bundle local no Capacitor muda a origem e quebra CORS + cookie Lax; (2) `apple-app-site-association` não sai pelo serve-handler (sem extensão cai no fallback da SPA) e no host do portal qualquer `/.well-known` vira 302; (3) pasta nova fora de `frontend/` reinicia o backend (1 min de queda) e pasta nova dentro de `frontend/` dispara deploy do frontend; (4) Web Push atual não funciona dentro de WebView nativo.

## Achados (27)

### (a) Hosts de produção
- FATO: O endereço público da plataforma é `https://app.mantoproducoes.com.br`; o do Portal do Artista é `https://portal.mantoproducoes.com.br`; a loja é `https://alo.mantoproducoes.com.br`. Os três são domínios custom do MESMO serviço `manto-frontend` (CNAME para `manto-frontend.onrender.com`). O Flask não tem domínio próprio: só `manto-backend.onrender.com`, usado como `BACKEND_URL` do proxy. `beta.*` está fora do ar.
- EVID: app/config.py:13 (PLATFORM_BASE_URL), :17 (PORTAL_BASE_URL), :28 (LOJA_BASE_URL); docs/01_SISTEMA_E_BANCO.md:3387-3398; frontend/server.js:18, :235-240 (PORTAL_HOSTS), :250-255 (ALO_HOSTS); docs/01:3365-3368
- IMPL: O app de celular só precisa conhecer um host (app.*). `PORTAL_HOSTS`/`ALO_HOSTS` não estão no render.yaml: valem os defaults do código.

### (a) Interno, portal e público no mesmo host?
- FATO: Sim em `app.*`: os mounts `/portal` e `/catalogo` são avaliados para qualquer host e o resto cai no bundle interno, então `app.mantoproducoes.com.br/` (sistema), `/portal/` (portal) e `/catalogo/` (vitrine) são a mesma origem. Em `portal.*` NÃO: tudo que não começa com `/portal` ou `/catalogo` (e não é prefixo de backend, `/cadastro`, `/nfc`, `/privacidade`, `/f`) recebe 302 para `/portal<caminho>`; o sistema interno é inalcançável nesse host.
- EVID: frontend/server.js:223-226 (MOUNTED_APPS), :818-825 (bloco PORTAL_HOSTS), :869-875 (loop dos mounts + fallback interno); frontend/apps/portal/index.html:10-11 (comentário: 'os dois apps são origens distintas em produção' — refere-se a app.* x portal.*)
- IMPL: Decisão de arquitetura: carregar o Portal por `app.*/portal/` (mesma origem, um cookie só, um domínio para links universais) ou por `portal.*/portal/` (origem separada, cookie e localStorage separados).

### (a) Cookie de sessão
- FATO: Cookie `session` do Flask: HttpOnly, SameSite=Lax, Secure em produção, host-only (`SESSION_COOKIE_DOMAIN` vem de env e a doc manda NÃO definir). Staff e artista usam o MESMO cookie: login do staff faz `session.clear()` + `login_user(user)` (sem `remember`, sem `session.permanent` = cookie de sessão, sem Expires); login do portal faz `session.clear()` + `session['talent_id']` + `session.permanent = True`. Não encontrei `PERMANENT_SESSION_LIFETIME` em `app/` (vale o padrão do Flask).
- EVID: app/config.py:323-324, :581-584, :603; docs/01_SISTEMA_E_BANCO.md:3469-3470; app/api/auth.py:84-87; app/api/portal_auth.py:96-99
- IMPL: Na mesma origem, entrar num lado derruba o outro (casa com 'para trocar, sai e escolhe de novo'). O cookie do staff não tem validade: se o WebView o descarta ao fechar o app, 'entra direto pela biometria' não funciona para a equipe sem mudança no backend (a conferir em aparelho).

### (a) CORS
- FATO: CORS só existe para `/api/*`, com credenciais, e só para as origens de `CORS_ALLOWED_ORIGINS` = `https://beta.mantoproducoes.com.br,https://app.mantoproducoes.com.br`.
- EVID: app/__init__.py:982-989; render.yaml:71-72
- IMPL: Bundle empacotado no app (origem `capacitor://localhost` no iOS / `https://localhost` no Android) seria cross-site: origem fora da lista e cookie Lax não viaja em fetch cross-site. Ou o WebView carrega `https://app.mantoproducoes.com.br` (tudo funciona como hoje, risco da diretriz 4.2 da Apple), ou muda-se autenticação/CORS/cookie.

### (b) Ordem de decisão do Node
- FATO: Ordem real no handler: (1) backend: `BACKEND_PREFIXES` = `/api`, `/uploads`, `/catalogo/midia`, `/catalogo/og`, `/portal/photo`, `/google`, `/avaliar`, `/static` + `BACKEND_PATTERNS` = `/figurinos/<id>/print` e `/figurinos/print-event/<id>` → proxy para o Flask; (2) `/cadastro`, `/nfc`, `/privacidade` (este fora do host alo) → bundle público sem reescrever URL; (3) `/f` → 302 `/catalogo/f...`; (4) host do portal → 302 `/portal...`; (5) host alo → 302 `/catalogo/v...`; (6) crawler de prévia em `/catalogo/<slug>` → HTML com Open Graph; (7) mounts `/catalogo` (público) e `/portal` (portal), com o prefixo removido de `req.url`; (8) todo o resto → `apps/internal/dist`. Cada bundle tem fallback de SPA `** → /index.html`.
- EVID: frontend/server.js:283-294, :337-341, :713-718, :734-769 (proxy); :774-793; :799-804; :818-825; :838-846; :855-866; :869-874; :875; :184 e :220 (SPA_REWRITE/SERVE_OPTIONS)
- IMPL: Qualquer caminho novo de raiz (ex.: `/.well-known`) cai no bundle interno em app.* e vira 302 em portal.* e alo.*; rota nova de backend fora de `/api` exige entrada em BACKEND_PREFIXES.

### (b) Roteadores e base dos bundles
- FATO: Interno: `BrowserRouter` sem basename, `base` do Vite na raiz, 82 `<Route>`, `/login` e catch-all `* → /`. Portal: `base: '/portal/'` só em produção e `basename={import.meta.env.BASE_URL}`; rotas `/login`, `/first-access`, `/forgot-password`, `/reset-password/:token`, `/agenda`, `/convites`, `/historico`, `/perfil`, `/fotos-documentos`, `/eventos/:id/figurino`, `/eventos/:id/avaliar`, `/termos`. Público: `base: '/catalogo/'` em produção.
- EVID: frontend/apps/internal/src/App.tsx:101, :107, :203; frontend/apps/portal/vite.config.ts:18; frontend/apps/portal/src/App.tsx:28-57; frontend/apps/public/vite.config.ts:13
- IMPL: Os dois bundles usam history API com caminho absoluto: num WebView com bundle local servido de outra raiz o portal precisaria de outro `base`; carregando a URL remota, nada muda.

### (b/API) Cliente HTTP
- FATO: `API_BASE` = `VITE_API_BASE_URL` sem barra final, ou vazio. Em produção fica VAZIA (não está no render.yaml; a doc exige vazia), então toda chamada é relativa à origem da página. `apiFetch`: `credentials: 'include'`, `Content-Type: application/json` (omitido com FormData), erro vira `ApiRequestError`, 204 devolve undefined. `apiFetchBlob`: `credentials: 'include'`, devolve Blob. `assetUrl()`: prefixa `API_BASE`, devolve URL absoluta http(s) sem mexer, aceita `largura` para miniatura. Nenhum cabeçalho de autenticação, token, CSRF ou versão é enviado. Uploads grandes usam XHR com `API_BASE` (nfc.ts, revisao.ts). Exceções que NÃO passam por `API_BASE`: `fetch('/api/push/aparelhos')` no sw.js e `fetch(arquivo.url, {credentials:'same-origin'})` no visualizador.
- EVID: frontend/packages/api-client/src/client.ts:46-49, :60-68, :139-158, :171-182; render.yaml:162-168 (sem VITE_*); docs/01_SISTEMA_E_BANCO.md:3455-3457, :3547; frontend/apps/internal/src/lib/nfc.ts:113; frontend/apps/internal/src/lib/revisao.ts:60; frontend/apps/internal/public/sw.js:69; frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:205
- IMPL: O gancho para apontar um bundle para outro host já existe (`VITE_API_BASE_URL`), mas a sessão é 100% cookie: com base absoluta cross-origin entram CORS e SameSite.

### (b/API) TanStack Query
- FATO: `createQueryClient`: `staleTime` 30 s, `refetchOnWindowFocus: false`, retry só para erro >= 500 (até 2x); 401 em qualquer consulta chama `aoPerderSessao` (os dois apps zeram o usuário em cache e mandam ao login).
- EVID: frontend/packages/api-client/src/queryClient.ts:28-54; frontend/apps/internal/src/main.tsx:19-27; frontend/apps/portal/src/main.tsx:13-15
- IMPL: App que volta do segundo plano não recarrega dados sozinho (foco não refaz consulta); sessão vencida leva ao login web, e é aí que a biometria teria de reentrar.

### (c) Cabeçalhos do Node (HTML e assets)
- FATO: O `server.js` só define `Cache-Control`: `no-cache` para tudo e `public, max-age=31536000, immutable` para `assets/**`. `etag` está desligado de propósito (vai `Last-Modified`). O serve-handler acrescenta `Content-Type`, `Content-Length`, `Content-Disposition: inline` e `Accept-Ranges`. NÃO há CSP, X-Frame-Options, HSTS, Permissions-Policy nem X-Content-Type-Options nas respostas servidas pelo Node (index.html e bundles). Não encontrei compressão (gzip/brotli) no server.js.
- EVID: frontend/server.js:204-210, :212-220; setHeader só em :654-656, :743, :801, :821, :842; serve-handler 6.1.7 `src/index.js:214-241` (lido em C:/tmp/mp310/frontend/node_modules, mesma versão do lock)
- IMPL: Nada no HTML das SPAs impede carregar em WebView. Cada abertura a frio revalida o index.html e pega o bundle novo.

### (c) Cabeçalhos do Flask (respostas proxyadas)
- FATO: Toda resposta do Flask (`/api`, `/uploads`, mídia, páginas Jinja) sai com `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy: geolocation=(self), microphone=(), camera=()`, `X-Robots-Tag: noindex...`, CSP `object-src 'none'; base-uri 'self'; frame-ancestors 'self'; form-action 'self'` e HSTS `max-age=31536000; includeSubDomains` sob HTTPS.
- EVID: app/__init__.py:1020-1044
- IMPL: WebView de primeiro nível não é afetado por `frame-ancestors`/X-Frame-Options (só iframes). HSTS com includeSubDomains exige HTTPS válido em todo subdomínio. `camera=()`/`microphone=()` só valem em documentos servidos pelo Flask (Jinja), não nas SPAs.

### (c) Prazos do proxy
- FATO: Proxy para o Flask com prazo de inatividade de 180 s (600 s em mídia); `requestTimeout` do servidor 30 min, `headersTimeout` 60 s. Falha de backend responde 502 texto puro.
- EVID: frontend/server.js:691-692, :694-705, :736-745, :888-889
- IMPL: Upload por 4G no app tem folga; 502 logo após um push de backend é troca de container (~1 min).

### (d) Estáticos de raiz (public/)
- FATO: `frontend/apps/internal/public/` tem 5 arquivos (`manifest.webmanifest`, `sw.js`, `icone-192.png`, `icone-512.png`, `apple-touch-icon.png`), servidos na raiz `/`. `frontend/apps/portal/public/` NÃO existe (o que entrasse ali sairia em `/portal/<arquivo>`). `frontend/apps/public/public/` só tem `loja/og-natal.jpg` (sai em `/catalogo/loja/...`). O Vite copia `public/` inteiro para o `dist`, inclusive pastas com ponto.
- EVID: listagem de frontend/apps/*/public; frontend/server.js:44, :875; vite 6.4.3 `copyDir` (dist/node/chunks/dep-Dm0c1Wj2.js:6859-6873, lido em C:/tmp/mp310)
- IMPL: Arquivo de raiz do domínio mora em `apps/internal/public/`.

### (d) /.well-known/assetlinks.json (Android)
- FATO: Dá para servir sem mexer no server.js, só em `app.*`: um arquivo em `apps/internal/public/.well-known/assetlinks.json` tem extensão, então o serve-handler faz stat antes do rewrite e entrega o arquivo com `Content-Type: application/json; charset=utf-8`. O `Cache-Control: no-cache` NÃO se aplica a ele (o minimatch de `**` não casa segmento iniciado por ponto). Conferido avaliando as funções do serve-handler 6.1.7, não num servidor de pé.
- EVID: serve-handler `src/index.js:608-622` (stat só com extensão, depois rewrite) e :194-209 (cabeçalhos por minimatch); teste em node: `extname('/.well-known/assetlinks.json')='.json'`, `minimatch('/.well-known/assetlinks.json','/**')=false`, `mime.contentType('assetlinks.json')='application/json; charset=utf-8'`
- IMPL: App Links do Android no host app.* custam um arquivo estático e um deploy do frontend.

### (d) /.well-known/apple-app-site-association (iOS)
- FATO: NÃO sai pelo caminho de arquivo estático: o nome não tem extensão, o serve-handler pula o stat, aplica o rewrite `** → /index.html` e responde 200 com o HTML da SPA. Além disso `mime.contentType('apple-app-site-association')` é `false` (sem Content-Type JSON). Precisa de rota explícita no `server.js`, antes dos blocos de host.
- EVID: serve-handler `src/index.js:608-622`; teste em node: `extname(...)=''`, regex do rewrite casa o caminho, mime `false`; frontend/server.js:184, :220
- IMPL: Links universais do iOS exigem mudança no server.js (resposta JSON, sem redirect).

### (d) .well-known nos hosts portal.* e alo.*
- FATO: Em `portal.mantoproducoes.com.br`, `/.well-known/...` recebe 302 para `/portal/.well-known/...`; em `alo.*`, 302 para `/catalogo/v/.well-known/...`. Não há exceção para esse prefixo.
- EVID: frontend/server.js:818-825, :838-846
- IMPL: Validação de domínio de Apple e Google não segue redirect: para associar o app ao host do portal é preciso exceção antes do bloco PORTAL_HOSTS. Os links que o artista recebe por e-mail apontam para portal.* (app/config.py:17).

### (e) Build do manto-frontend no Render
- FATO: `runtime: node`, `plan: starter`, `rootDir: frontend`, `buildCommand: npm install && npm run build`, `startCommand: npm run start` (= `node server.js`), `healthCheckPath: /`, `autoDeploy: true`, `NODE_VERSION: "20"`, envs `BACKEND_URL` e `MANTO_PROXY_SECRET`. Esse serviço NÃO tem `buildFilter`: o filtro é só o `rootDir`. `npm run build` chama, por nome, os workspaces `apps/internal`, `apps/public`, `apps/portal`; `typecheck` idem.
- EVID: render.yaml:152-168; frontend/package.json:6-8, :16, :18, :26; docs/01_SISTEMA_E_BANCO.md:3544-3552
- IMPL: O deploy do frontend é sem queda (healthcheck, sem disco), mas todo commit dentro de `frontend/` dispara build.

### (e) Workspace frontend/apps/mobile
- FATO: Os workspaces são `packages/*` e `apps/*`: uma pasta `frontend/apps/mobile` com package.json vira workspace sozinha e as dependências dela (Capacitor) ENTRAM no `npm install` do Render. O build de produção NÃO a compilaria (a lista é explícita). As devDependencies são instaladas no build (vite/typescript/tailwind estão em devDependencies e o build funciona). Qualquer alteração nela, inclusive projetos nativos `android/` e `ios/` se ficarem ali, dispara deploy do `manto-frontend`.
- EVID: frontend/package.json:9-12, :16; frontend/apps/internal/package.json:26-37; render.yaml:157-158
- IMPL: Mais peso e mais tempo de install a cada deploy, e deploy de tela a cada commit de app nativo. Alternativas: manter o mobile fora de `frontend/` ou filtrar no blueprint.

### (e) Pasta nova fora de frontend/
- FATO: Pasta nova na raiz (ex.: `mobile/`) não dispara `manto-frontend` (rootDir frontend) nem `manto-avisos` (rootDir servicos/avisos), mas DISPARA `manto-backend`: `rootDir: .` e `buildFilter.ignoredPaths` só lista `docs/**`, `specs/**`, `frontend/**`, `servicos/**`, `.claude/**`, `.specify/**`. O backend tem disco: cada deploy é ~1 min de queda.
- EVID: render.yaml:22, :35-47, :177-182; docs/01_SISTEMA_E_BANCO.md:3481-3484
- IMPL: Se o projeto mobile for para a raiz, a pasta tem de entrar em `ignoredPaths` do backend no mesmo commit que a cria (mudança no render.yaml 'é processada sempre', render.yaml:37).

### (e) .gitignore do front
- FATO: `frontend/.gitignore` ignora `node_modules/`, `dist/`, `build/`, `.env`, `.env.*`, `.vite/`. `build/` ignorado em qualquer nível pega pastas `build/` de projeto Android/iOS; não há regra para `android/`, `ios/`, keystore, `google-services.json` ou `GoogleService-Info.plist`.
- EVID: frontend/.gitignore:1-11
- IMPL: Segredos de assinatura (keystore, .p8, google-services) precisam de regra própria antes do primeiro commit do app; a raiz do repo proíbe `git add -A`.

### (f) Versões
- FATO: React 18.3.1 (spec ^18.3.1), React DOM 18.3.1, Vite 6.4.3 (^6.0.5), react-router-dom 6.30.4 (^6.28.0), @tanstack/react-query 5.101.3 (^5.62.0), Tailwind 3.4.19 (^3.4.17), TypeScript 5.9.3, framer-motion 11.18.2, zod 3.25.76, react-hook-form 7.82.0; servidor: serve-handler 6.1.7 e http-proxy 1.18.1; Node 20 no Render (`engines.node >=20`). Preset Tailwind do design system é usado por internal e portal; o público tem config própria.
- EVID: frontend/package-lock.json:3455-3456, :4074-4075, :3568-3569, :2093-2094, :3837-3838, :3972-3973; frontend/apps/internal/package.json:18-36; frontend/package.json:6-8, :28-31; render.yaml:163-164; frontend/apps/internal/tailwind.config.ts:8; frontend/apps/portal/tailwind.config.ts:15
- IMPL: Stack compatível com Capacitor (qualquer app Vite/React serve). Conferir a exigência de Node da versão do Capacitor escolhida contra o Node 20 do Render se o workspace entrar no install.

### (g) Manifest (só no app interno)
- FATO: `frontend/apps/internal/public/manifest.webmanifest`: name 'Plataforma Manto', short_name 'Manto', lang pt-BR, `start_url: '/'`, `scope: '/'`, `display: 'standalone'`, background `#f4f5f7`, theme `#544596`, ícones `/icone-192.png` e `/icone-512.png` (purpose `any`, sem maskable), atalho 'Bater ponto' → `/ponto`. PNGs são RGB sem alfa: 192x192, 512x512 e apple-touch 180x180. Ligado no index.html interno por `<link rel="manifest">`, `apple-touch-icon`, `apple-mobile-web-app-title` = 'Manto' e `theme-color`.
- EVID: frontend/apps/internal/public/manifest.webmanifest:1-22; frontend/apps/internal/index.html:10-13; `file` nos três PNGs
- IMPL: Não há arte 1024x1024 nem ícone adaptativo/maskable nem splash: precisam ser produzidos para as lojas. Outros ícones no repo: `app/static/apple-touch-icon-app.png` e `apple-touch-icon-portal.png`.

### (g) Portal e público sem PWA
- FATO: O index.html do portal não tem manifest, ícone, theme-color nem meta apple-*; o do público também não. Nenhum dos três index.html tem `<link rel="icon">`. O `viewport` dos três é `width=device-width, initial-scale=1.0` (sem `viewport-fit=cover`).
- EVID: frontend/apps/portal/index.html:1-30; frontend/apps/public/index.html:1-19; frontend/apps/internal/index.html:5
- IMPL: `env(safe-area-inset-*)` já é usado em 4 pontos (RodapeDaConferencia.tsx:57, PagamentosPage.tsx:123, PortalShell.tsx:85, AvisoCookies.tsx:52), mas sem `viewport-fit=cover` vale zero; num WebView de borda a borda a área segura precisa ser tratada.

### (g) Detecção de 'app instalado'
- FATO: Existe `estaComoAppInstalado()` em `@manto/ui` (`navigator.standalone === true` ou `matchMedia('(display-mode: standalone)')`), exportada no index. Usos: menu lateral abre link externo na mesma janela em vez de `_blank` (app-layout) e a faixa '← Voltar ao sistema' no catálogo público. Há uma cópia local `instalado()` em `avisos.ts`. Única leitura de user-agent do front: `eIphone()` em avisos.ts. Nada de Capacitor/`isNativePlatform`.
- EVID: frontend/packages/ui/src/lib/app-instalado.ts:9-14; frontend/packages/ui/src/index.ts:21; frontend/packages/ui/src/components/app-layout.tsx:144, :185, :187; frontend/apps/public/src/components/VoltarAoSistema.tsx:23-24; frontend/apps/internal/src/lib/avisos.ts:38-46
- IMPL: Dentro de um WebView do Capacitor essas duas condições são falsas: o front se comportaria como aba de navegador (links `_blank`, 39 ocorrências de `target="_blank"` e 5 arquivos com `window.open`). O ponto único para ensinar 'estou no app nativo' é essa função.

### (g) Service worker e Web Push atuais
- FATO: `/sw.js` (app interno, escopo `/`) trata só `push`, `notificationclick` e `pushsubscriptionchange`; não tem handler de `fetch` nem cache, de propósito. É registrado só quando a pessoa ativa os avisos (`navigator.serviceWorker.register('/sw.js', {scope:'/'})`). Backend: `GET /api/push/chave`, `POST`/`DELETE /api/push/aparelhos`, tabela `push_assinaturas`, chaves VAPID por env (vazias = desligado). Estado `iphone_fora_da_tela_de_inicio` mostra 'adicione a Plataforma à Tela de Início' quando é iPhone sem suporte e não instalado.
- EVID: frontend/apps/internal/public/sw.js:1-77; frontend/apps/internal/src/lib/avisos.ts:48-50, :63-79, :105-125; app/api/push.py:37, :47, :61; app/models.py:5269; app/config.py:516-517; render.yaml:135-140; frontend/apps/internal/src/components/conversas/AvisosNoCelular.tsx:31-32; frontend/apps/internal/src/components/Ponto/LembretesDoPonto.tsx:36
- IMPL: Web Push depende de `PushManager`, que WebView nativo não oferece: no app iOS a tela atual mandaria 'adicionar à Tela de Início'. Push do app exige canal nativo (APNs/FCM) com registro de aparelho próprio no backend e tratamento dessas duas telas. O portal não tem push nenhum hoje.

### (h) Versão nova do bundle
- FATO: Não existe detecção de versão nem aviso de 'atualize': não há endpoint de versão, constante de build, `define` no Vite, handler de `vite:preloadError` nem service worker com cache. O mecanismo é só HTTP: `index.html` com `no-cache` (revalida a cada carga) e `assets/*` com hash e `immutable`. Uma aba/janela já aberta segue no JavaScript antigo até uma recarga completa. Só há um `import()` dinâmico (`pdf-paginas` no visualizador de arquivo); os três vite.config não têm `build`/`rollupOptions`.
- EVID: frontend/server.js:186-210; frontend/apps/internal/public/sw.js:4-6; frontend/packages/ui/src/components/visualizador-de-arquivo.tsx:20; frontend/apps/*/vite.config.ts (internal:16-60, portal:16-40, public:11-32); grep sem resultado por `preloadError|__APP_VERSION__|api/version|RENDER_GIT_COMMIT|define:` em frontend/ e app/api
- IMPL: WebView apontando para a URL remota pega o bundle novo a cada abertura a frio, sem passar pela loja; um app que fica dias em segundo plano continua no bundle velho. Com bundle empacotado, cada mudança de tela exigiria nova versão na loja ou atualização ao vivo.

### Downloads e janelas (afeta WebView)
- FATO: Exportações usam Blob + `<a download>` (CSV de comissões e pagamentos, PDF de orçamento, EducaManto, lote de Pix) e a ficha de figurino abre por `window.open(API_BASE + '/figurinos/<id>/print', '_blank')` (página Jinja).
- EVID: frontend/apps/internal/src/lib/financeiro.ts:419-422, :743-746; frontend/apps/internal/src/lib/orcamento.ts:641-644; frontend/apps/internal/src/lib/educamanto.ts:307-310; frontend/apps/internal/src/pages/PagamentosPage.tsx:62-65; frontend/apps/internal/src/pages/FigurinoListPage.tsx:134; frontend/apps/internal/src/components/EventDetail/FigurinoSection.tsx:165
- IMPL: `<a download>` de blob e `window.open` não funcionam por padrão em WKWebView/Android WebView: cada um precisa de ponte nativa (salvar/compartilhar arquivo, abrir navegador) ou fica quebrado no app.

### Procurado e NÃO encontrado
- FATO: Nada de Capacitor, Cordova, Ionic, Expo, React Native, Workbox ou vite-plugin-pwa (lock e package.json); nenhum `.well-known`, `assetlinks.json` ou `apple-app-site-association`; nenhuma meta `apple-mobile-web-app-capable`, `apple-mobile-web-app-status-bar-style` ou `mobile-web-app-capable`; nenhum `beforeinstallprompt`; nenhum redirect canônico de domínio no server.js além dos de host portal/alo; nenhum `.env` de front versionado (só `.env.example` na raiz, sem `VITE_*`); nenhum link no React para `/google/connect` (o prefixo `/google` existe só no proxy e no Flask); `frontend/node_modules` não existe nesta worktree (versões lidas do lock; fontes de serve-handler e vite lidas em C:/tmp/mp310, mesmas versões).
- EVID: node sobre frontend/package-lock.json (lista vazia para capacitor|ionic|workbox|vite-plugin-pwa|cordova|expo|react-native); `git ls-files | grep -iE 'manifest|service-?worker|sw\.js|well-known|assetlinks|apple-app-site'` devolve só manifest.webmanifest e sw.js; `git grep` por `VITE_` só acha client.ts:42,46 e server.js:21; app/calendar/routes.py:432; frontend/server.js:260-264
- IMPL: O app de celular parte do zero em tudo que é nativo; o que se reaproveita é o manifest/ícones do interno, a função `estaComoAppInstalado` e o gancho `VITE_API_BASE_URL`.

## Perguntas abertas

- O Portal dentro do app carrega por `app.mantoproducoes.com.br/portal/` (mesma origem do sistema, um cookie `session` só, um domínio para links universais) ou por `portal.mantoproducoes.com.br/portal/` (origem separada, e é o host dos links que o artista recebe por e-mail)?
- WebView apontando para a URL de produção ou bundle empacotado? Com bundle empacotado a origem muda (capacitor://localhost / https://localhost): CORS só libera app.* e beta.*, e o cookie é SameSite=Lax; exigiria token ou cookies/HTTP nativos. Com URL remota, o risco é a diretriz 4.2 da Apple (app que é só um site embrulhado) e precisa de função nativa real (biometria, push, seletor).
- O cookie de sessão do staff não tem validade (`login_user(user)` sem remember nem `session.permanent`). Ele sobrevive ao fechamento do app no WKWebView e no WebView do Android? Não conferido em aparelho; se não sobreviver, 'entrar direto após a biometria' pede mudança no backend (sessão permanente ou credencial guardada no cofre do aparelho).
- No Render, `buildFilter.ignoredPaths` do `manto-frontend` (que tem `rootDir: frontend`) aceita `apps/mobile/**` relativo ao rootDir ou só caminho da raiz do repo? O comentário do render.yaml fala em caminhos da raiz, mas só para o backend; não conferi na documentação do Render.
- Acrescentar uma pasta ao `ignoredPaths` do backend muda o render.yaml, que 'é processado sempre': esse commit reinicia o backend uma vez? Não conferido.
- A versão do Capacitor escolhida aceita Node 20 (o do Render e o `engines` do repo)? Só importa se o workspace mobile entrar no `npm install` do Render.
- Push nativo: reaproveitar `push_assinaturas` (hoje assinatura Web Push com VAPID, só staff) ou tabela nova para token APNs/FCM? E o portal passa a ter aviso? Hoje não tem nenhum.
- Links universais serão declarados para qual domínio: só app.*, ou também portal.* (que exige exceção no bloco PORTAL_HOSTS do server.js)?
- O WebView do Capacitor trata `target="_blank"`, `window.open` e `<a download>` de blob de que forma em cada plataforma? Não é fato do repositório; precisa de ensaio no primeiro build Android.

