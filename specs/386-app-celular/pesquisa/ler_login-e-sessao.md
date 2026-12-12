# ler_login-e-sessao

## Resumo

Leitura feita em C:/tmp/mp386 (HEAD d3e9125a, árvore limpa). Equipe e artista usam o MESMO cookie assinado do Flask (`session`, HttpOnly, SameSite=Lax, Secure em produção, host-only), com chaves diferentes: Flask-Login (`_user_id`) para a equipe e `session["talent_id"]` para o artista. Os dois logins fazem `session.clear()`, então no mesmo host uma sessão derruba a outra — o que casa com o "sai e escolhe de novo" do app. A equipe NÃO tem remember-me nem sessão permanente: o cookie sai sem validade e o servidor o rejeita 31 dias depois do login (não desliza). O artista tem sessão permanente de 31 dias que renova a cada requisição. Não existe CSRF token, bloqueio de conta, MFA, versão de sessão, nem nenhum token de entrada por pessoa/aparelho (Bearer, JWT, link mágico de login); todos os tokens do banco ficam em texto puro. Trocar senha não derruba sessão; desativar usuário da equipe derruba no próximo request; não há como derrubar a sessão de um artista. Tudo do portal (primeiro acesso, termos, senha, esqueci a senha) já é React + API JSON — a premissa "ainda é Jinja" não se confirma no código; do portal só `/portal/photo` vai ao Flask. A equipe não tem tela nem endpoint para trocar a própria senha nem "esqueci a senha". Para "abrir, Face ID, entrar direto por semanas" falta no backend uma credencial de aparelho de longa duração (tabela nova, token com hash, revogável, para User e Talent) que seja TROCADA por sessão de cookie — o cookie precisa continuar, porque `/uploads` e `/portal/photo` (imagens em `<img>`) só autenticam por ele. Não verifiquei: valores reais das envs no painel do Render e o comportamento de cookie sem validade no WebView (fora do repo). O comportamento de Flask 3.1.2 / Flask-Login 0.6.3 foi lido no .venv do checkout principal (versões iguais às fixadas no requirements.txt).

## Achados (32)

### 1. Equipe — endpoints
- FATO: `POST /api/auth/login` recebe JSON {email, password}, limite 10/min, confere `has_access` e a senha, faz `session.clear()`, `login_user(user)` (sem `remember`) e devolve o usuário serializado. `POST /api/auth/logout` exige sessão, chama `logout_user()` e responde 204. `GET /api/auth/me` devolve o usuário. `POST`/`DELETE /api/auth/impersonate` (só SUPERADMIN real) grava/limpa `session["impersonate_role"]`.
- EVID: C:/tmp/mp386/app/api/auth.py:72-87, 90-95, 98-102, 116-142
- IMPL: O app pode reusar esses endpoints como estão; o que falta é a entrada sem senha.

### 1. Equipe — mecanismo
- FATO: Flask-Login 0.6.3 com `user_loader` por id. Não há `request_loader`, não há `remember=True` em lugar nenhum, não há `REMEMBER_COOKIE_*`, não há `session.permanent` para a equipe, `session_protection` não é configurado (vale o padrão `basic`: IP/aparelho mudou só marca a sessão como não-fresca, não desloga).
- EVID: C:/tmp/mp386/app/__init__.py:29-31, 972; C:/tmp/mp386/app/models.py:1859-1861; C:/tmp/mp386/requirements.txt:12; grep de `remember=|REMEMBER_COOKIE|request_loader|session_protection` em app/ sem ocorrência; flask_login/login_manager.py:385-409 (lido no .venv do checkout principal)
- IMPL: Trocar de rede (wifi/4G) no celular não derruba a sessão.

### 1. Equipe — duração da sessão
- FATO: `PERMANENT_SESSION_LIFETIME` e `SESSION_REFRESH_EACH_REQUEST` não aparecem no repositório: valem os padrões do Flask (31 dias, refresh ligado). Como a sessão da equipe não é permanente, o cookie sai SEM validade (cookie de sessão do navegador) e só é reemitido quando a sessão é modificada; o servidor rejeita assinatura com mais de 31 dias para qualquer sessão. Resultado: a sessão da equipe morre 31 dias depois do login, sem deslizar.
- EVID: grep de `PERMANENT_SESSION|permanent_session_lifetime|SESSION_REFRESH` em *.py sem ocorrência; único `session.permanent` em C:/tmp/mp386/app/api/portal_auth.py:98; flask/sessions.py:259-261 e 344-346, flask/app.py:185 e 197 (Flask 3.1.2, C:/tmp/mp386/requirements.txt:1)
- IMPL: Num WebView, cookie sem validade pode sumir quando o app é encerrado (não verificado — fora do repo). Mesmo que fique, a pessoa volta à tela de senha em 31 dias. Sozinho, o cookie atual não sustenta 'entrar direto por semanas'.

### 1. Equipe — cookie
- FATO: Nome `session` (padrão; `SESSION_COOKIE_NAME` não é definido). `HttpOnly=True` e `SameSite=Lax` em qualquer ambiente; `Secure=True` só em produção (dev = False). `SESSION_COOKIE_DOMAIN` = env ou None; não está no render.yaml e a doc diz que não se define → cookie host-only. `SESSION_COOKIE_DOMINIOS_OBSOLETOS` (padrão `.mantoproducoes.com.br`) alimenta um `after_request` que apaga o cookie órfão do antigo beta; todo login marca esse recolhimento.
- EVID: C:/tmp/mp386/app/config.py:323-324, 331-337, 576, 581-583, 603; C:/tmp/mp386/app/__init__.py:1071-1104 (nome na :1079); C:/tmp/mp386/app/session_cookies.py:16-27; C:/tmp/mp386/docs/01_SISTEMA_E_BANCO.md:3469-3470; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:283-286
- IMPL: Qualquer mudança de domínio do cookie para o app é 'mudança de duas partes' (armadilha 19 do docs/00). Rota nova que abre sessão precisa chamar `marca_para_recolher_cookie_orfao()`.

### 1. Equipe — SECRET_KEY
- FATO: A chave que assina a sessão vem da env `SECRET_KEY` (no Render, `sync: false`) ou é gerada e guardada em `instance/.secret_key`. Trocar a chave invalida todas as sessões de uma vez.
- EVID: C:/tmp/mp386/app/config.py:273-313, 317; C:/tmp/mp386/render.yaml:73-74
- IMPL: Um token de aparelho guardado no banco sobrevive à troca da chave; a sessão de cookie, não.

### 1. Equipe — senha própria (lacuna)
- FATO: Na API e no React não existe 'trocar minha senha' nem 'esqueci a senha' para a equipe: só o reset pelo Superadmin (`POST /api/admin/users/<id>/reset-password`, que marca `must_change_password=True`). `/api/auth/me` não devolve `must_change_password` e o app interno não o cobra. As telas Jinja `/auth/login`, `/auth/change-password` e `/auth/profile` existem no Flask, mas `/auth` não está em `BACKEND_PREFIXES` — inalcançáveis pelo domínio público. A tela de login React só tem e-mail, senha e 'Entrar'.
- EVID: C:/tmp/mp386/app/api/admin_users_write.py:237-249; C:/tmp/mp386/app/admin/user_ops.py:406-414; C:/tmp/mp386/app/api/auth.py:40-55; C:/tmp/mp386/app/auth/routes.py:31-94; C:/tmp/mp386/frontend/server.js:283-294, 337-341; C:/tmp/mp386/frontend/apps/internal/src/pages/LoginPage.tsx:67-113; grep de `must_change_password|change-password|esqueci|forgot` em frontend/apps/internal/src sem ocorrência
- IMPL: No app, quem esquecer a senha depende do Superadmin, e a senha temporária nunca é forçada a trocar. Vale decidir se entra no escopo.

### 1. Equipe — detalhe do login
- FATO: `api_login` não confere `is_active` nem o retorno de `login_user`. Usuário inativo com a senha certa recebe 200 com o JSON do usuário, mas sem sessão (o `login_user` devolve False e não grava nada); a requisição seguinte responde 401.
- EVID: C:/tmp/mp386/app/api/auth.py:80-87; flask_login/utils.py:180-181 (lido no .venv do checkout principal)
- IMPL: O app não pode tratar o 200 do login como prova de sessão; confirmar com `/api/auth/me`. Corrigir de passagem não está no escopo — registrar.

### 2. Artista — login e duração
- FATO: `POST /api/portal/auth/login` recebe {login (CPF ou e-mail), password}, limite 10/min, faz `session.clear()`, grava `session["talent_id"]` e `session.permanent = True`. Não confere `Talent.status`. Sessão permanente = cookie com validade de 31 dias, renovado a cada requisição (31 dias de inatividade).
- EVID: C:/tmp/mp386/app/api/portal_auth.py:85-104; C:/tmp/mp386/app/talent_portal/portal_ops.py:81-95; flask/sessions.py:259-261
- IMPL: O artista já fica logado por semanas se abrir o app pelo menos uma vez por mês; a equipe não.

### 2. Artista — primeiro acesso, senha, termos
- FATO: Nada disso é Jinja: são endpoints JSON + telas React desde a 191. `POST /api/portal/auth/first-access` (5/min; gera senha temporária de 10 caracteres e manda por e-mail), `POST .../forgot-password` (5/min; sempre 200), `GET` e `POST .../reset-password` (POST 10/min), `POST .../change-password` e `.../accept-terms` (exigem sessão), `POST .../logout` (não exige sessão; só tira `talent_id`), `GET .../me`. Rotas React: `/login`, `/first-access`, `/forgot-password`, `/reset-password/:token`, com `basename` `/portal/` em produção. Troca de senha obrigatória e aceite do termo não têm URL: o `OnboardingGate` ocupa a tela enquanto `pending_steps` não esvazia.
- EVID: C:/tmp/mp386/app/api/portal_auth.py:110-198; C:/tmp/mp386/frontend/apps/portal/src/App.tsx:28-57; C:/tmp/mp386/frontend/apps/portal/vite.config.ts:18; C:/tmp/mp386/frontend/apps/portal/src/components/OnboardingGate.tsx:16-30; C:/tmp/mp386/app/talent_portal/portal_account_ops.py:368-380
- IMPL: O app embrulha esses fluxos sem tocar em Jinja. A premissa da tarefa ('o que ainda é Jinja') não se confirma; a nota de memória que diz o contrário está velha.

### 2. Artista — o que sobrou no Flask fora de /api
- FATO: As 20 rotas Jinja do portal foram removidas; sobra só `GET /portal/photo/<caminho>`, que exige `session["talent_id"]` e é o único prefixo do portal em `BACKEND_PREFIXES`. `LEGACY_RESET_PATH` (`/portal/reset-password`) é um fallback que aponta para rota que não existe mais e só seria usado sem `PORTAL_URL`, que tem valor padrão real. O docs/01 §3.15 ainda diz que as rotas Jinja 'continuam registradas' — está desatualizado em relação ao código.
- EVID: C:/tmp/mp386/app/talent_portal/routes.py:1-18, 55-63; C:/tmp/mp386/frontend/server.js:283-294; C:/tmp/mp386/app/talent_portal/portal_links.py:23, 61-65; C:/tmp/mp386/app/config.py:413-415; C:/tmp/mp386/docs/01_SISTEMA_E_BANCO.md:2809-2812
- IMPL: Dívida de documentação a registrar no ciclo; não bloqueia o app.

### 2. Artista — link de redefinição
- FATO: O e-mail leva a `https://portal.mantoproducoes.com.br/reset-password/<token>`; o host do portal responde 302 para `/portal/reset-password/<token>` preservando o caminho. O token é `secrets.token_urlsafe(32)`, guardado em texto puro em `talents.password_reset_token` (único), vale 1 hora (7 dias em disparo em lote), é de uso único e é sobrescrito a cada emissão.
- EVID: C:/tmp/mp386/app/talent_portal/portal_links.py:47-69; C:/tmp/mp386/app/config.py:17; C:/tmp/mp386/frontend/server.js:818-824; C:/tmp/mp386/app/talent_portal/portal_account_ops.py:31, 38, 231-247, 297-336; C:/tmp/mp386/app/models.py:217-218
- IMPL: No celular com o app instalado, esse link abre o navegador, não o app, a menos que se configure link universal para os dois hosts.

### 2. Artista — regras de senha e imposição
- FATO: Senha do artista: 8+ caracteres com maiúscula, minúscula, número e símbolo. Equipe: o reset do Superadmin só exige não-vazio; a tela Jinja antiga exigia 6. O backend não cobra as etapas pendentes do artista: `portal_api_login_required` só confere se há sessão — termo e troca de senha são impostos só pela tela.
- EVID: C:/tmp/mp386/app/talent_portal/portal_account_ops.py:47-53; C:/tmp/mp386/app/admin/user_ops.py:408-410; C:/tmp/mp386/app/auth/routes.py:85; C:/tmp/mp386/app/api/portal_auth.py:35-44
- IMPL: Se o app reusar a SPA do portal, o gate vem junto. Uma tela nativa própria teria de repetir a regra.

### 3. Convivência das duas sessões
- FATO: Mesmo cookie `session`, chaves diferentes. Os dois logins fazem `session.clear()`: no mesmo host, entrar como equipe apaga o artista e vice-versa. Cookie de artista não autentica na API da equipe nem o contrário.
- EVID: C:/tmp/mp386/app/api/auth.py:84; C:/tmp/mp386/app/api/portal_auth.py:96; C:/tmp/mp386/app/api_utils.py:88-92; C:/tmp/mp386/docs/01_SISTEMA_E_BANCO.md:2814-2817
- IMPL: Com o WebView numa origem só, 'Sistema' e 'Portal' nunca ficam logados juntos — coerente com o desenho pedido. Para alternar rápido, o app teria de guardar uma credencial de aparelho por lado.

### 3. Convivência — hosts
- FATO: No navegador, hoje, dá para estar logado nos dois ao mesmo tempo, mas em hosts diferentes: o ERP vive em `app.mantoproducoes.com.br` e o portal em `portal.mantoproducoes.com.br` (302 para `/portal/` no próprio host), cada um com seu cookie host-only. O portal também responde em `app.mantoproducoes.com.br/portal/` (mount por caminho) e ali divide o cookie com o ERP.
- EVID: C:/tmp/mp386/frontend/server.js:223-226, 235-240, 818-824; C:/tmp/mp386/app/config.py:13, 17, 603; C:/tmp/mp386/docs/01_SISTEMA_E_BANCO.md:3393-3397
- IMPL: O plano precisa escolher de que host o app carrega cada lado; isso define se os cookies se separam ou se anulam.

### 3. users.talent_id
- FATO: FK única para `talents` (ON DELETE SET NULL), criada na 363: liga a pessoa da equipe à própria ficha de artista para o ponto conferir se ela estava escalada no evento. Quem liga é o RH. Não é login único: a decisão registra que 'o Portal do Artista segue com sessão própria; nada mudou lá'. Em 25/11/2026, 8 das 14 pessoas com salário tinham as duas fichas.
- EVID: C:/tmp/mp386/app/models.py:81-88; C:/tmp/mp386/docs/decisoes/2026-11-25-pessoa-da-equipe-ligada-a-ficha-de-artista.md:13-36; C:/tmp/mp386/app/rh/ponto_ops.py:87-110; C:/tmp/mp386/app/rh/cadastro_ops.py:30-39
- IMPL: Quem é equipe e artista tem duas credenciais (e-mail+senha da equipe; CPF/e-mail+senha do portal). A coluna permitiria, no futuro, trocar de lado sem segunda senha — hoje não existe e seria decisão de arquitetura.

### 4. Proteções — CSRF
- FATO: Não existe token de CSRF. `flask-wtf` está no requirements mas não é usado em nenhum .py nem template. A defesa é o cookie `SameSite=Lax` mais o corpo JSON (`get_json(silent=True)`).
- EVID: C:/tmp/mp386/requirements.txt:13; grep (sem diferenciar maiúsculas) de `csrf` em app/**/*.py e app/templates sem ocorrência; C:/tmp/mp386/app/config.py:324
- IMPL: Se o cookie passar a `SameSite=None` para atender um app com bundle local, a única defesa de CSRF some — não fazer sem pôr outra no lugar.

### 4. Proteções — limite de tentativas
- FATO: flask-limiter 3.9.0, chave = IP do cliente informado pelo Node (`X-Manto-Client-Ip`, só aceito com `X-Manto-Proxy-Secret`), sem limite padrão e sem storage configurado (contagem em memória, por processo; produção roda 3 workers). Limites: login da equipe 10/min, login do portal 10/min, primeiro acesso e esqueci a senha 5/min, redefinir 10/min. 429 sai no envelope JSON.
- EVID: C:/tmp/mp386/app/__init__.py:37, 1258-1270; C:/tmp/mp386/app/api_utils.py:104-126; C:/tmp/mp386/app/api/auth.py:73; C:/tmp/mp386/app/api/portal_auth.py:86, 111, 126, 149; C:/tmp/mp386/render.yaml:32; grep de `RATELIMIT|storage_uri|redis` sem ocorrência
- IMPL: O limite real pode chegar a ~3x o declarado. Celulares atrás do mesmo IP de operadora dividem o balde. Um endpoint de 'entrar pelo token do aparelho' precisa de limite próprio.

### 4. Proteções — o que não existe
- FATO: Procurei e não encontrei: bloqueio de conta por tentativas, contador de falhas de login, MFA/TOTP/passkey/WebAuthn, registro de último login, checagem de `Origin`/`Referer` em /api, cabeçalho obrigatório além do `Content-Type` JSON.
- EVID: greps em app/**/*.py sem ocorrência: `lockout|failed_login|login_attempt`, `totp|two_factor|2fa|webauthn|passkey|biometr|last_login`, `headers.get("Origin")|headers.get("Referer")` (só `request.referrer` em redirects Jinja: app/calendar/routes.py:4970, app/financeiro/routes.py:617)
- IMPL: A biometria será só do aparelho (destrava o segredo guardado); o servidor não tem como saber que ela aconteceu.

### 4. Proteções — CORS
- FATO: flask-cors só em `/api/*`, com as origens da env `CORS_ALLOWED_ORIGINS` e `supports_credentials=True`; sem a env, CORS fica desligado. No render.yaml o valor é `https://beta.mantoproducoes.com.br,https://app.mantoproducoes.com.br`. O cliente HTTP manda `credentials: "include"` e aceita base de API por `VITE_API_BASE_URL` (vazia = mesma origem).
- EVID: C:/tmp/mp386/app/__init__.py:982-993; C:/tmp/mp386/render.yaml:71-72; C:/tmp/mp386/frontend/packages/api-client/src/client.ts:46-49, 139-148
- IMPL: Se o app carregar o bundle de dentro do aparelho (origem `capacitor://localhost` / `https://localhost`), as chamadas viram cross-site: o cookie Lax não vai em fetch e o CORS recusa a origem. Se o WebView carregar `https://app.mantoproducoes.com.br`, tudo funciona como hoje. É a decisão técnica que mais pesa no login. (Inferência minha sobre o WebView; não está no repo.)

### 4. Proteções — cabeçalhos de segurança
- FATO: Toda resposta do Flask leva `X-Frame-Options: SAMEORIGIN`, CSP `frame-ancestors 'self'`, `Permissions-Policy: geolocation=(self), microphone=(), camera=()` e HSTS sob HTTPS. O `index.html` das SPAs sai do Node, que não põe nenhum cabeçalho de segurança.
- EVID: C:/tmp/mp386/app/__init__.py:1020-1044; C:/tmp/mp386/frontend/server.js (únicos `setHeader`: 161-162, 654-656, 743, 801, 821, 842)
- IMPL: Sem impacto direto no login; registrar para o plano do WebView.

### 4. Mídia depende do cookie
- FATO: `/uploads/<caminho>` e `/uploads/t/<largura>/<caminho>` usam `@login_required` do Flask-Login (sem sessão: 302 para `/auth/login`). `/portal/photo/<caminho>` confere `session["talent_id"]`. São carregados por `<img src>` via `assetUrl()`.
- EVID: C:/tmp/mp386/app/__init__.py:30, 1350-1352, 1383-1384; C:/tmp/mp386/app/talent_portal/routes.py:62-63; C:/tmp/mp386/frontend/packages/api-client/src/client.ts:60-68
- IMPL: Trocar o cookie por cabeçalho `Authorization` quebraria toda foto e arquivo. O token do aparelho tem de ser trocado por sessão de cookie, não substituí-la.

### 5. SPA interna — 401 e logout
- FATO: Qualquer consulta que tome 401 zera o usuário em cache e o `RequireAuth` manda para `/login` (sem guardar para onde a pessoa ia). `useCurrentUser` trata QUALQUER erro de `/api/auth/me` — inclusive rede fora e 500 — como 'deslogado'. 401 em mutação não dispara nada. URL de login: `https://app.mantoproducoes.com.br/login`. Logout: botão 'Sair' do rodapé → remove o aparelho de push (até 3 s) → `POST /api/auth/logout` → navega para `/login`.
- EVID: C:/tmp/mp386/frontend/apps/internal/src/main.tsx:19-20; C:/tmp/mp386/frontend/packages/api-client/src/queryClient.ts:30-41; C:/tmp/mp386/frontend/apps/internal/src/components/RequireAuth.tsx:19-21; C:/tmp/mp386/frontend/apps/internal/src/lib/useAuth.ts:29-41, 59-71; C:/tmp/mp386/frontend/apps/internal/src/App.tsx:107; C:/tmp/mp386/frontend/apps/internal/src/components/AppShell.tsx:122-131; C:/tmp/mp386/frontend/apps/internal/src/lib/avisos.ts:141-145
- IMPL: No celular, abrir o app sem sinal joga a equipe na tela de senha. No app, o ponto de entrada da reentrada silenciosa é o 401 (`aoPerderSessao`) e o `useCurrentUser`.

### 5. SPA do portal — 401 e logout
- FATO: 401 zera o talento em cache e o `RequireTalentAuth` manda para `/login?destino=<rota>` (em produção `/portal/login`). Erro de rede ou de servidor NÃO manda para o login: mostra tela de erro com 'tentar de novo'. Logout: 'Sair' do `PortalShell` → `POST /api/portal/auth/logout` → cache nulo → guarda leva ao login.
- EVID: C:/tmp/mp386/frontend/apps/portal/src/main.tsx:13-15; C:/tmp/mp386/frontend/apps/portal/src/components/RequireTalentAuth.tsx:26-41; C:/tmp/mp386/frontend/apps/portal/src/lib/portalAuth.ts:37-49, 79-87; C:/tmp/mp386/frontend/apps/portal/src/lib/destino.ts; C:/tmp/mp386/frontend/apps/portal/src/components/PortalShell.tsx:34, 72-75
- IMPL: O portal já se comporta bem sem rede; a SPA interna precisa do mesmo cuidado antes de virar app.

### 5. Cliente HTTP
- FATO: `apiFetch`/`apiFetchBlob` são o único ponto de saída para a API: `credentials: "include"`, sem cabeçalho de autenticação, sem interceptador de 401, sem refresh.
- EVID: C:/tmp/mp386/frontend/packages/api-client/src/client.ts:139-158, 171-182
- IMPL: Existe um lugar só para encaixar 'tomou 401 → tenta entrar com o token do aparelho → repete a chamada'.

### 6. Tokens de agente
- FATO: `AUDIT_AGENT_TOKEN` e `MARKETING_AGENT_TOKEN` são um segredo único de ambiente, passado no caminho da URL e comparado com `==`; errado ou sem env responde 404. Não são por pessoa nem por aparelho, não têm validade nem revogação individual.
- EVID: C:/tmp/mp386/app/api/audit_agent.py:43-52, 55-63; C:/tmp/mp386/app/api/marketing_agent.py:34-37; C:/tmp/mp386/app/config.py:527-532
- IMPL: Não servem de molde para token de aparelho.

### 6. Tokens no banco
- FATO: Todos ficam em texto puro: `talents.password_reset_token`, `talents.email_verify_token`, `calendar_events.feedback_token`, `public_token` e `client_token` do pedido da loja, `infinitepay_webhook_token` (com `_anterior` e `_anterior_ate`). Nenhum é guardado como hash. O melhor precedente de validação é o do aviso de pagamento: comparação em tempo constante e rotação em que o token anterior vale por uma janela (24 h).
- EVID: C:/tmp/mp386/app/models.py:154, 217, 309, 1235-1239, 4427, 4478; C:/tmp/mp386/app/marketing/virtuais_ops.py:1731-1738, 2503-2518; C:/tmp/mp386/app/admin/config_ops.py:96-103; grep de `hashlib.sha256` só em HMAC de webhook e deduplicação
- IMPL: Token de aparelho de longa duração deve nascer com hash no banco (padrão novo no projeto — decisão de arquitetura, vira nota em docs/decisoes) e pode copiar a rotação com janela.

### 6. O que não existe
- FATO: Procurei e não encontrei: autenticação de entrada por `Authorization: Bearer`, JWT, `itsdangerous` usado direto, link mágico de login, `request_loader`, qualquer coisa de Capacitor no frontend. `Authorization`/`Bearer` só aparecem em chamadas de SAÍDA (WhatsApp, ClickSign, VAPID).
- EVID: grep de `Authorization|Bearer|itsdangerous|URLSafeTimedSerializer|jwt` em app/**/*.py (ocorrências só em app/integracoes/*_client.py e app/push/webpush.py:152); requirements.txt sem PyJWT; grep de `capacitor|cordova` em frontend sem ocorrência
- IMPL: A credencial de aparelho é construção nova, sem biblioteca nova obrigatória (`secrets` + `hashlib` bastam).

### 6. 'Aparelho' já existe, mas só para aviso
- FATO: `PushAssinatura` (`push_assinaturas`) guarda um aparelho por `endpoint` (único), ligado a `user_id`, com navegador e datas — só para Web Push e só para a equipe (sem `talent_id`). Os endpoints `/api/push/*` exigem papel de Conversas ou jornada de ponto. O portal não tem aviso nenhum.
- EVID: C:/tmp/mp386/app/models.py:5261-5280; C:/tmp/mp386/app/api/push.py:26-69; grep de `push|Notification|serviceWorker` em frontend/apps/portal/src sem ocorrência
- IMPL: Faz sentido o plano tratar 'aparelho do app' (credencial + token de push nativo) como um cadastro só, cobrindo User e Talent, em vez de duas tabelas soltas.

### 7. Invalidação — senha
- FATO: Não há versão de sessão nem nada equivalente. Trocar ou resetar senha (equipe ou artista) não derruba sessões abertas: o cookie guarda só o id e continua válido enquanto a assinatura valer.
- EVID: C:/tmp/mp386/app/admin/user_ops.py:406-414; C:/tmp/mp386/app/talent_portal/portal_account_ops.py:324-336, 353-357; C:/tmp/mp386/app/models.py:112-118, 228-234 (sem coluna de versão)
- IMPL: Celular perdido com sessão aberta não se resolve trocando a senha. Com token de aparelho isso piora se não houver revogação.

### 7. Invalidação — desativar
- FATO: Equipe: desativar o usuário (`is_active=False`) derruba no próximo request, porque `is_active` é coluna e no Flask-Login 0.6.3 `is_authenticated` devolve `is_active`; excluir o usuário também derruba. `has_access` só é conferido no login e nada no código o põe em False. Artista: não há como derrubar a sessão sem apagar a ficha — `current_talent()` só busca o registro e `Talent` não tem flag de acesso (o `status` não é conferido).
- EVID: C:/tmp/mp386/app/models.py:72-73, 162; C:/tmp/mp386/app/admin/user_ops.py:192, 399; C:/tmp/mp386/app/api_utils.py:88-92; flask_login/mixins.py:16-17 (lido no .venv do checkout principal); C:/tmp/mp386/app/api/portal_auth.py:27-32
- IMPL: A troca token→sessão precisa conferir `is_active`/`has_access` da equipe, e o artista precisa de um jeito de ser bloqueado (a revogação do aparelho resolve).

### 7. Invalidação — logout
- FATO: O logout só apaga o cookie do lado do cliente; não há estado de sessão no servidor. Um cookie copiado antes do 'Sair' continua válido até completar 31 dias da assinatura.
- EVID: C:/tmp/mp386/app/api/auth.py:90-95; C:/tmp/mp386/app/api/portal_auth.py:187-190; flask/sessions.py:344-346
- IMPL: O 'sair para trocar de lado' do app precisa também revogar (ou ao menos descartar) o token do aparelho daquele lado.

### Conclusão — o que falta no backend (proposta, não fato)
- FATO: 1) Cadastro de aparelho com credencial de longa duração: tabela nova com dono (`user_id` OU `talent_id`), hash do token, nome/plataforma do aparelho, criado em, último uso, expira em, revogado em. 2) Emitir o token logo depois de um login com senha (uma vez; o app guarda no Keychain/Keystore atrás da biometria). 3) Dois endpoints de troca 'token do aparelho → sessão de cookie' (um para equipe, um para artista), com limite de tentativas próprio, rotação do token a cada uso, `session.clear()` + `marca_para_recolher_cookie_orfao()` e conferência de `is_active`/`has_access`. 4) Revogação: no 'Sair' do app, por lista 'meus aparelhos', pelo Superadmin, e automática em reset/troca de senha e em desativação. 5) Sessão da equipe: ou vira permanente (31 dias deslizantes), ou o app refaz a troca a cada abertura e a cada 401. 6) Decidir a origem do WebView (site remoto × bundle local) antes de tudo: é o que define se cookie e CORS mexem. 7) Ajuste de cliente: `apiFetch`/`aoPerderSessao` tentam a reentrada antes de mostrar o login, e `useCurrentUser` da SPA interna para de tratar falha de rede como sessão caída.
- EVID: Síntese dos achados acima: C:/tmp/mp386/app/api/auth.py:72-87; C:/tmp/mp386/app/api/portal_auth.py:85-104; C:/tmp/mp386/app/__init__.py:1350-1352; C:/tmp/mp386/frontend/packages/api-client/src/client.ts:139-158; C:/tmp/mp386/frontend/apps/internal/src/lib/useAuth.ts:29-41
- IMPL: É migration + endpoints novos + dois domínios (auth da equipe e portal): Nível 1 na esteira. A escolha 'token com hash trocado por sessão de cookie' é decisão de arquitetura e pede nota em docs/decisoes.

## Perguntas abertas

- O WebView vai abrir o site publicado (https://app.mantoproducoes.com.br e /portal/) ou um bundle embarcado no aparelho? No primeiro caso o cookie e o CORS ficam como estão; no segundo, precisam mudar (e o SameSite=Lax é hoje a única defesa de CSRF).
- Quais são os valores reais de SESSION_COOKIE_DOMAIN e CORS_ALLOWED_ORIGINS no painel do Render? O repositório só mostra o render.yaml (SESSION_COOKIE_DOMAIN não está lá; a doc diz que não se define) — não conferi o painel.
- Por quanto tempo o aparelho entra sem senha (30, 60, 90 dias, ou enquanto for usado)? E o que acontece em aparelho sem biometria: pede a senha sempre ou aceita o código do aparelho?
- O app guarda as duas credenciais (Sistema e Portal) para alternar rápido, ou só a do último lado e trocar de lado sempre pede senha de novo? Hoje, no mesmo host, entrar num lado apaga a sessão do outro.
- Quem é equipe e também artista (users.talent_id liga as duas fichas) deve poder trocar de lado sem digitar a segunda senha? Hoje são duas credenciais independentes e a decisão da 363 manteve o portal com sessão própria.
- A sessão da equipe pode virar permanente (31 dias que renovam a cada uso) também no navegador, ou só no app? Hoje ela vence 31 dias depois do login e o cookie não tem validade.
- Trocar ou resetar a senha deve derrubar os aparelhos já logados? Hoje não derruba nada.
- Entra no escopo dar à equipe 'trocar minha senha' e 'esqueci a senha'? Hoje só o Superadmin reseta, e a senha temporária nunca é forçada a trocar no React.
- O link de redefinição de senha do artista (e-mail → portal.mantoproducoes.com.br/reset-password/<token>) deve abrir dentro do app (link universal) ou pode continuar abrindo no navegador?
- Não verifiquei o comportamento de cookie sem validade no WKWebView (iOS) e no WebView do Android ao encerrar o app — está fora do repositório e precisa de teste em aparelho.

