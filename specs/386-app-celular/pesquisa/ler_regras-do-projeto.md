# ler_regras-do-projeto

## Resumo

Leitura só de regras (nada editado, nada executado além de git/grep de leitura). Worktree C:/tmp/mp386, branch 386-app-celular, HEAD d3e9125a = origin/main, árvore limpa. Constituição v3.3.0 lida inteira (460 linhas). Conclusão curta: (1) a 386 é Nível 1 obrigatório (migration + endpoint + tela) e hoje NÃO tem pasta em specs/ — o ponteiro .specify/feature.json ainda aponta para a 383 e o alocador do /speckit-specify daria 387 porque a branch 386 já existe; (2) head único das migrations = f383a1b2c3d4 (173 revisões; não existe f384/f385/f386), padrão f<NNN>a1b2c3d4_<slug>.py; há f371 e f380 pendentes em outras branches, então o head se confere de novo no merge; (3) backend segue o trilho normal (ops puro + api_{read,write} + gate em função + json_error + verify antes do núcleo + env nascendo desligada com trava _suppress_*), e já existe push_assinaturas/app/push (Web Push) — tabela nova de aparelhos precisa justificar por que não estende; (4) o app nativo NÃO cabe em cinco pontos das regras atuais e cada um pede nota em docs/decisoes/ (e, para dois deles, emenda da constituição): 'três SPAs' na Stack e no portão de typecheck; sessão por cookie HttpOnly SameSite=Lax host-only com JWT descartado; push que hoje é só Web Push ligado a users.id; 'push na main é o deploy'/render.yaml como única descrição de produção; verificação que não alcança aparelho; (5) riscos operacionais concretos: pasta nativa fora de frontend/ e fora das ignoredPaths redeploya o manto-backend (disco, ~1 min de queda) a cada commit; pasta dentro de frontend/ redeploya o manto-frontend; .gitignore não cobre android/ios/keystore/.p8/google-services.json; o gancho pre-commit barra por conteúdo a chave AIza… que vem dentro de google-services.json e GoogleService-Info.plist. Abaixo: fatos com arquivo:linha, o que procurei e não achei, o checklist numerado 'o plano da 386 precisa…' e a lista das notas de decisão que o nativo exige.

## Achados (54)

### Constituição — arquitetura (III, I)
- FATO: Rota nova nunca devolve HTML; erro no envelope único json_error. Camadas: endpoint app/api/<dominio>_read|_write.py (só RBAC + chama núcleo + serializa) → núcleo app/<dominio>/<nome>_ops.py (puro, sem flask.request, exceções próprias) → app/models.py. 'Não existe camada de repositório; não crie uma.' Registros que não acusam erro: módulo novo em app/api/ só existe se importado em app/api/__init__.py; componente novo de @manto/ui só se exportado em packages/ui/src/index.ts; rota pública fora de /api só chega ao Flask se entrar em BACKEND_PREFIXES. Princípio I: procurar o equivalente antes de criar; um comportamento = uma fonte.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:25-33 (I), :58-77 (III); decisão C:/tmp/mp386/docs/decisoes/2026-07-21-nucleo-em-ops-sem-repositorio.md (índice README:27)
- IMPL: Tabela de aparelhos + endpoints de push/registro entram como app/push/*_ops.py (ou domínio novo) + app/api/*_write.py importado em app/api/__init__.py (hoje push é importado na linha 90).

### Constituição — já existe push (Princípio I)
- FATO: Já há tabela de aparelhos: PushAssinatura / push_assinaturas (user_id FK users NOT NULL, endpoint UNIQUE, p256dh, auth, navegador, ultimo_aviso_em), módulo app/push/ (constantes.py, push_ops.py, webpush.py) e endpoints /api/push/chave, POST e DELETE /api/push/aparelhos com gate _negado() (pode_conversas OU bate_ponto). É Web Push (VAPID): só aceita endpoint https de serviço conhecido (fcm.googleapis.com, mozilla, windows, apple).
- EVID: C:/tmp/mp386/app/models.py:5261-5280; C:/tmp/mp386/app/api/push.py:1-9,26-29,37,47,61; C:/tmp/mp386/app/push/constantes.py:11-19; C:/tmp/mp386/app/api/__init__.py:90
- IMPL: 'Tabela nova de aparelhos' esbarra no Princípio I e numa alternativa já descartada ('uma tabela de aparelhos só para o ponto'). O plano tem de dizer por que estende push_assinaturas ou por que cria outra (o artista do portal não é User; token nativo não é endpoint+p256dh+auth).

### Constituição — front (II, V, X, XI, XII)
- FATO: TS estrito, proibido any; estilo só Tailwind + shadcn/@manto/ui; proibido arquivo .css solto e style inline; zero cor hardcoded fora do tema. Todo estado assíncrono com loading/erro/sucesso (TanStack Query); nenhum botão morto; erro de validação não apaga o digitado; destrutivo pede ConfirmDialog do @manto/ui. Portal é superfície mobile-first: 320–430px sem rolagem horizontal, alvo de toque ≥44px, nada informativo abaixo de 12px, conferido em viewport mobile. Framer Motion 150–350ms respeitando useReducedMotion (inegociável). Select com mais de 10 itens é Combobox.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:49-54, :88-108, :188-194, :196-202, :204-206
- IMPL: Tela de escolha Sistema × Portal, tela de destravar e qualquer ajuste 'cara de aplicativo' seguem isso; CSS de safe-area/splash que o Capacitor costuma pedir não pode virar .css solto nem style inline.

### Constituição — verify (VIII)
- FATO: Não há pytest. verify_NNN.py em specs/NNN-nome/, contra manto_local, ESCRITO ANTES do núcleo e listado na fase Foundational do tasks.md. Regras: escrita conferida por conexão separada; login só por POST /api/auth/login com usuário descartável; requisições fora de app.app_context(); cookie à mão exige test_client(use_cookies=False); todo verify de autorização tem cenário que DEVE falhar; limpeza no finally (rollback, roles.clear()). Roda com DATABASE_URL de .local-db-url, FLASK_ENV=development, MANTO_SEM_THREADS=1.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:159-173; C:/tmp/mp386/DEVELOPMENT.md:223-254; C:/tmp/mp386/.specify/templates/tasks-template.md:13-15,57
- IMPL: O verify_386 cobre só backend (registro de aparelho, RBAC, entrega dublada). Biometria, push chegando e instalação não são verificáveis por ele nem pelo Browser pane — mesma classe das dívidas 191, 250 e 273 do docs/05 (C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:985,1042,1147).

### Constituição — esteira (VI)
- FATO: Nível 1 é obrigatório com migration, endpoint novo, tela nova ou mais de um domínio: /speckit-specify → -clarify → -plan → -checklist → -tasks → -analyze → -implement → -converge, um por vez, com hífen. Artefatos mínimos: spec.md, plan.md, tasks.md, checklists/, verify_NNN.py. O número nasce em specs/ pelo /speckit-specify (hook before_specify aloca max(specs/, branches locais, refs remotos)+1 e cria a branch). .specify/feature.json tem de apontar para a pasta da feature; nunca apagar. Commits feat(NNN)/fix/docs/merge, sempre por caminho, nunca git add -A.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:110-143; C:/tmp/mp386/DEVELOPMENT.md:46-60; C:/tmp/mp386/.specify/extensions.yml (só before_specify enabled: true)
- IMPL: 386 é Nível 1 sem discussão.

### Estado da branch 386 (armadilha da esteira)
- FATO: A branch 386-app-celular já existe e é a corrente, mas NÃO existe specs/386-*; o último diretório é specs/384-bv-duplicado-acrescimos. .specify/feature.json aponta para specs/383-diferenca-cache-pago. O alocador soma 1 ao maior número entre branches e specs: rodado sem cuidado daria 387 e criaria outra branch. Com GIT_BRANCH_NAME=386-app-celular o script tenta 'git checkout -b' e sai com erro 'already exists' a menos que receba --allow-existing-branch.
- EVID: ls C:/tmp/mp386/specs (até 384); C:/tmp/mp386/.specify/feature.json; C:/tmp/mp386/.specify/extensions/git/scripts/bash/create-new-feature.sh:164-187 (max+1), :305-319 (GIT_BRANCH_NAME), :383-401 (erro se a branch existe sem --allow-existing-branch); C:/tmp/mp386/.claude/skills/speckit-specify/SKILL.md:80-107
- IMPL: O /speckit-specify da 386 precisa receber o nome exato da branch (GIT_BRANCH_NAME + --allow-existing-branch) ou SPECIFY_FEATURE_DIRECTORY=specs/386-app-celular, e gravar o feature.json; depois rodar PYTHONUTF8=1 python scripts/indice_specs.py (CLAUDE.md §0.1).

### Constituição — texto (XV)
- FATO: Três tons fixos: app interno = operacional, imperativo curto, confirmação é fato, erro 'Não foi possível X. Tente novamente.', sem 'pra/tá/colocar/mexer/nada/aqui', sem exclamação; portal do artista = cordial e profissional, 'você', sem piada; público = lúdico. Glossário comum: Inserir/Ver/Excluir comprovante; 'Situação' e não 'Status'; Excluir × Remover; verbos fixos (Inserir, Informar, Selecionar, Ver, Salvar, Cancelar, Tentar novamente); estado vazio 'Nenhum X … ainda.'; grafia 'e-mail', 'Superadmin', reticências '…'; só a primeira letra maiúscula. Ajuste de texto não toca chave JSON, enum, código de erro, string comparada em lógica, texto jurídico.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:248-319 (tom :259-281; glossário :283-308; o que não toca :310-319)
- IMPL: A tela 'Sistema ou Portal', o pedido de biometria, os textos de permissão do sistema operacional e a ficha das lojas não pertencem a nenhuma das três superfícies: o XV não define o tom delas (ver 'Decisão necessária G').

### Constituição — documentação (VII) e fonte única
- FATO: Spec muda primeiro. A própria constituição é Living Spec: mudança de infraestrutura, de esteira ou de padrão obrigatório entra nela no mesmo ciclo, com bump e Sync Impact Report. Antes de implementar lê-se a regra do domínio, as decisões e a spec. Toda decisão de arquitetura do ciclo vira nota em docs/decisoes/AAAA-MM-DD-assunto.md pelo modelo docs/templates/decisao.md (frontmatter data/situacao/feature/dominio; Contexto, Decisão, Alternativas descartadas, Consequências, Fontes), com linha no README e link na entrada do docs/03. Fonte única: 01 = contrato/schema/deploy; 02 = tela; 03 = entrega (append-only no topo); regras-de-negocio = invariante; 05 = dívida; 00 = topologia/convenção.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:145-157, :393-397; C:/tmp/mp386/docs/templates/decisao.md:1-41; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:421-427; C:/tmp/mp386/docs/decisoes/README.md:3-10
- IMPL: A 386 mexe em topologia (camada nova), então docs/00 §2 também muda, além de 01/02/03/05 e das notas de decisão.

### Constituição — RBAC (XIII)
- FATO: Papéis só os de RoleName; papel novo entra em app/constants.py e é semeado por seed.py, nunca por migration. Gate é função chamada no início da view (nunca decorator herdado), com comentário 'RBAC:' no topo do módulo e linha na tabela de docs/01 §4.3. Endpoint sem gate explícito não existe. O frontend nunca decide RBAC (payload traz a chave ou flags.*). Recurso de outro dono devolve 404, não 403.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:216-230, :388-389; C:/tmp/mp386/.specify/templates/spec-template.md:76-78
- IMPL: Registro/remoção de aparelho do artista (sessão do portal) e da equipe (User) precisam de gates distintos declarados na spec; a escolha Sistema × Portal no app não é RBAC — quem decide é o login de cada lado.

### Constituição — config, segredos e efeito externo (XIV)
- FATO: Env nova é dívida operacional: default real em app/config.py, env só sobrepõe. Segredo sem default possível: create_app grita a ausência no log do deploy e a feature entra no docs/05 como desligada até o dono preencher o painel. Endereço público é constante do código (PLATFORM_BASE_URL, PORTAL_BASE_URL, _url_para_fora); proibido url_for(_external=True)/request.url_root em conteúdo que sai. Integração externa nasce travada: _suppress_* derivada do host do banco + escape *_ALLOW_LOCAL_*=true, no MESMO commit. Segredos nunca commitados: .env local do dono e painel do Render (sync: false).
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:232-246, :341-342, :367-368; modelo pronto: C:/tmp/mp386/app/config.py:13,17,71 (constantes de URL), :258-270 (_suppress_push), :513-521 (WEB_PUSH_*); C:/tmp/mp386/app/__init__.py:902-916 (aviso de ausência no boot); C:/tmp/mp386/render.yaml:135-140; decisão C:/tmp/mp386/docs/decisoes/2026-09-08-env-nova-nasce-com-default.md:21-25
- IMPL: Credencial de push nativo (conta de serviço do Firebase, chave .p8 da Apple) é segredo sem default: entra como sync:false, avisa no boot, registra no docs/05, e a entrega nativa nasce travada no manto_local (reusar _suppress_push ou trava própria no mesmo commit). O endereço que o app abre deve sair das constantes app.mantoproducoes.com.br / portal.mantoproducoes.com.br.

### Constituição — operação e deploy
- FATO: Push na main É o deploy; não há staging; só quando o dono pede. Só redeploya o serviço cujos arquivos mudaram (rootDir/buildFilter). manto-backend tem disco e cai ~1 min a cada deploy: vai em lote, fora do horário (~19h BRT). startCommand do backend muda em commit sozinho, após scripts/validar_startcommand.py. Backend vivo se prova por endpoint /api/ com JSON. Migração destrutiva é ensaiada em banco descartável. Env nova nasce desligada. Antes de 'em produção': git status limpo, git log -1 = cabeçalho do docs/03, migrations/versions sem untracked, sonda /api/.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:344-371; C:/tmp/mp386/DEVELOPMENT.md:267-290
- IMPL: Nada aqui fala de loja de aplicativos, build nativo, assinatura ou versão instalada antiga — ver 'Decisão necessária D'.

### Constituição — portões de qualidade
- FATO: Onze portões: typecheck das TRÊS SPAs por 'cd frontend && npm run typecheck' (tsc app a app não vale); ruff check nos tocados e ruff format só em arquivo novo; verify verde contra manto_local; tela aberta de verdade (campo novo do payload é opcional no React; superfície pública em viewport mobile); migration manual aplicada no manto_local; validador do startCommand se tocado; gate de RBAC + linha em docs/01 §4.3; texto revisado pelo XV; documentação por fonte única; Nível 1 com /speckit-converge sem gaps; conferência de 'em produção'.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:373-401; espelhado em C:/tmp/mp386/.specify/templates/checklist-template.md:11-23
- IMPL: O portão de typecheck nomeia três apps: um quarto workspace com TypeScript fica fora dele até o script e o texto mudarem.

### Constituição — governança
- FATO: Complexidade adicional se justifica no planejamento; plano que viola princípio se corrige antes de implementar; /speckit-analyze trata conflito com a constituição como CRITICAL — 'princípio que precisa mudar muda aqui, não no plano'. Emenda: qualquer sessão propõe, o dono aprova; commit docs(NNN): constituição vX.Y.Z com Sync Impact Report e changelog. MINOR = seção nova ou orientação ampliada.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:403-418; versão atual 3.3.0 em :420
- IMPL: Se a 386 cria uma quarta peça de front e um canal de publicação fora do Render, o caminho regular é emenda 3.4.0 aprovada pelo dono no mesmo ciclo — não exceção silenciosa no plano.

### Decisões do índice que tocam a 386
- FATO: Sessão/cookie e front/pacotes: 2026-07-20-api-json-e-tres-spas-react.md. Notificações: 2026-12-07-aviso-no-celular-tem-publico.md e 2026-12-07-lembrete-do-ponto-por-rotina-de-minuto.md. Deploy/Render: 2026-08-28-producao-no-render.md, CONTINGENCIA_RENDER.md, 2026-11-10-aviso-de-pagamento-em-servico-proprio.md. Env/segredo: 2026-09-08-env-nova-nasce-com-default.md. Uploads: 2026-06-24-arquivos-no-disco-do-backend.md (provisória). Camadas: 2026-07-21-nucleo-em-ops-sem-repositorio.md. Migration: 2026-07-03-migrations-escritas-a-mao.md. Verify: 2026-07-03-verificacao-por-verify-sem-pytest.md. Shell/menu do interno: 2026-11-30-abas-de-modulo-no-shell.md. Celular/localização: 2026-11-25-ponto-bloqueia-fora-do-local.md. CRM pelo celular: 2026-10-30-crm-proprio-no-lugar-do-kommo.md. Equipe × artista: 2026-11-25-pessoa-da-equipe-ligada-a-ficha-de-artista.md.
- EVID: C:/tmp/mp386/docs/decisoes/README.md:16-19, :25-32, :38-40, :47-48, :52, :58-59 (todas as notas em C:/tmp/mp386/docs/decisoes/)
- IMPL: Não existe nota própria sobre PWA/instalação, sobre cookie de sessão nem sobre a barra inferior do celular (a 385 está só na branch 385-barra-inferior-celular, ponta b4de0fd7, fora da main).

### Decisão lida 1 — API JSON e três SPAs (144)
- FATO: 'A sessão é o cookie HttpOnly do Flask-Login'; server.js serve as SPAs e faz proxy numa porta só. Alternativas descartadas por escrito: 'Um app só, ou dois — os três públicos têm sessão, tom e pacote diferentes'; 'JWT — exigiria reescrever a autenticação'; Turborepo/pnpm.
- EVID: C:/tmp/mp386/docs/decisoes/2026-07-20-api-json-e-tres-spas-react.md:19-25, :29-32; cookie em C:/tmp/mp386/app/config.py:323-324 (HttpOnly, SameSite=Lax), :581-583 (Secure em produção), :603 (domínio só por env; DEVELOPMENT.md:165 manda não definir = host-only)
- IMPL: Um app único que junta interno e portal contradiz a letra de 'um app só' descartado e, se usar token em vez de cookie, a de 'JWT' descartado: pede nota nova que substitua ou delimite esta (situacao da antiga não se apaga).

### Decisão lida 2 — o aviso no celular tem público (376)
- FATO: Todo Aviso tem público (conversas | ponto) em app/push/constantes.py; o filtro de quem recebe roda NA ENTREGA (push_ops._aparelhos), não no registro; aviso novo de outro domínio declara o seu público, senão cai em 'conversas' e só chega a quem atende. Preferência é da pessoa (users.ponto_lembretes), não do aparelho. Descartada: tabela de aparelhos separada por finalidade ('o service worker é um só').
- EVID: C:/tmp/mp386/docs/decisoes/2026-12-07-aviso-no-celular-tem-publico.md:18-25, :29-34, :38-40; C:/tmp/mp386/app/push/constantes.py:21-25
- IMPL: Push no app tem de passar pelo mesmo filtro de público na entrega; aviso para artista do portal é público novo a declarar.

### Decisão lida 3 — lembrete por rotina de minuto (376)
- FATO: A rotina _start_ponto_lembretes roda no backend atrás de MANTO_SEM_THREADS; cada lembrete é reservado por restrição única (user_id, dia, tipo) antes de sair, porque o backend tem mais de um processo. Agendar no celular foi descartado porque 'o navegador não agenda notificação com o app fechado'. 'No iPhone a notificação só existe com o sistema na Tela de Início.' Local fica travado por WEB_PUSH_SUPPRESS e o verify dubla a entrega.
- EVID: C:/tmp/mp386/docs/decisoes/2026-12-07-lembrete-do-ponto-por-rotina-de-minuto.md:22-28, :34-35, :43-50
- IMPL: Com app nativo a premissa 'navegador não agenda' deixa de valer para notificação local; se o plano usar notificação local, é decisão que altera esta nota. Idempotência continua por restrição de banco (docs/00 §6 item 10, C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:256-260).

### Decisões lidas (apoio) — ponto por geolocalização e disco
- FATO: Quem decide dentro/fora do local é o servidor; sem posição a batida é recusada; a permissão de localização só se confere em aparelho (dívida 250). Arquivos ficam no disco do manto-backend (USE_S3=false); tirar o disco ficou para depois do Natal; todo deploy do backend derruba ~1 min.
- EVID: C:/tmp/mp386/docs/decisoes/2026-11-25-ponto-bloqueia-fora-do-local.md:19-25, :42-43; C:/tmp/mp386/docs/decisoes/2026-06-24-arquivos-no-disco-do-backend.md:20-23, :33-38
- IMPL: O app precisa declarar permissão de localização (ponto) e de câmera/arquivos (comprovante, foto) com texto de finalidade — sem isso o ponto para de funcionar dentro do app; upload continua indo ao disco do backend, sem banco ou armazenamento novo por causa do app.

### DEVELOPMENT.md — workspaces, portas e Vite
- FATO: 'cd frontend && npm install' instala workspaces: 3 apps + 3 pacotes. Portas do launch.json: backend 5000, internal 5173, portal 5174, public 5175, server.js 3000. Scripts: dev:internal, dev:public, dev:portal, typecheck (um comando, três apps), build (três apps). Cada app precisa do SEU proxy de mídia no vite.config.ts (/uploads, /catalogo/midia, /catalogo/og, /portal/photo). Não há seção 'novo app' nem 'novo workspace'.
- EVID: C:/tmp/mp386/DEVELOPMENT.md:68-71, :98-100, :127-140; C:/tmp/mp386/.claude/launch.json; C:/tmp/mp386/frontend/package.json:9-12 (workspaces packages/*, apps/*), :16-17 (build e typecheck enumeram internal, public, portal)
- IMPL: Pasta nova em frontend/apps/ vira workspace automaticamente (entra no npm install do Render), mas não entra no build nem no typecheck sem editar os scripts.

### DEVELOPMENT.md — Migrations
- FATO: Copiar cabeçalho de migration recente, down_revision = head atual (flask db heads), só a mudança da feature, aplicar no manto_local com DATABASE_URL de .local-db-url. Nunca flask db migrate (drift antigo). Commitar o arquivo junto do código e conferir que não ficou untracked. Ensaio em banco descartável (dump fresco, flask db upgrade && python seed.py) é obrigatório para migration que apaga, altera ou cria UNIQUE.
- EVID: C:/tmp/mp386/DEVELOPMENT.md:191-219
- IMPL: Tabela nova com UNIQUE (ex.: token do aparelho) é aditiva em tabela vazia; se a 386 puser UNIQUE em tabela existente (push_assinaturas), cai na regra do ensaio.

### DEVELOPMENT.md — Publicar
- FATO: Portões verdes; git status limpo; migrations sem untracked; lote fora do expediente; merge na main + push; sonda por /api/formularios/comum/schema; rollback por git revert do merge; depois contar à equipe (skill manto-novidades; gancho pre-push lembra).
- EVID: C:/tmp/mp386/DEVELOPMENT.md:267-290; C:/tmp/mp386/scripts/hooks/pre-push:2-4
- IMPL: O procedimento não tem passo para gerar/assinar/enviar build às lojas: é texto novo de DEVELOPMENT.md (procedimento) apoiado em nota de decisão.

### render.yaml — o que dispara deploy
- FATO: manto-backend: rootDir '.', buildCommand 'pip install -r requirements.txt', disco em /opt/render/project/src/instance, buildFilter.ignoredPaths = docs/**, specs/**, frontend/**, servicos/**, .claude/**, .specify/** — qualquer outro caminho da raiz redeploya o backend; 'Mudança no próprio render.yaml é processada sempre'. manto-frontend: rootDir frontend, buildCommand 'npm install && npm run build', startCommand 'npm run start', healthCheckPath '/', sem disco (troca sem queda). manto-avisos: rootDir servicos/avisos, buildCommand pip install, healthCheckPath /health. CORS_ALLOWED_ORIGINS lista só beta. e app.mantoproducoes.com.br.
- EVID: C:/tmp/mp386/render.yaml:22-23, :33-47, :48-51, :71-72, :157-161, :182-186
- IMPL: Projeto nativo em pasta nova na raiz (ex.: mobile/, android/, ios/) derruba o backend ~1 min a cada commit, a menos que a pasta entre em ignoredPaths (mudança de render.yaml: commit em lote, fora do horário). Projeto dentro de frontend/ dispara build do manto-frontend a cada commit nativo (sem queda, mas com npm install de dependências do Capacitor no Render).

### .gitignore — o que já cobre e o que falta
- FATO: Raiz já ignora: token.json, credentials.json, client_secret*.json, *.env, .env.* (menos .env.example), *.pfx, *.p12, *.pem, *.key, backups/, *.dump, .railway-db-url*, .local-db-url*, .audit-agent-token*, .marketing-agent-token*, .claude/settings.local.json. frontend/.gitignore ignora node_modules/, dist/, build/, .vite/, .env*. NÃO há entrada para: android/ e ios/ (builds, Pods, DerivedData, .gradle), *.jks, *.keystore, *.p8, *.mobileprovision, keystore.properties/key.properties, local.properties, google-services.json, GoogleService-Info.plist, *.apk, *.aab, *.ipa, JSON de conta de serviço do Firebase (o nome típico não é credentials.json).
- EVID: C:/tmp/mp386/.gitignore:16-30, :37, :40-47, :66, :92; C:/tmp/mp386/frontend/.gitignore:1-11
- IMPL: O plano lista as entradas novas. O 'build/' de frontend/.gitignore já esconderia android/app/build se o projeto ficar sob frontend/; *.p12 e *.key já cobrem certificado de distribuição exportado, mas não a chave .p8 de push da Apple nem o keystore do Android.

### Gancho pre-commit de segredos
- FATO: scripts/hooks/checar_segredos.py barra por NOME (lista igual à do .gitignore, sem .jks/.keystore/.p8/google-services) e por CONTEÚDO de linha nova: 'chave do Google' AIza[0-9A-Za-z_-]{35} e '-----BEGIN … PRIVATE KEY-----', entre outros. Falso positivo se corrige no padrão, nunca com --no-verify. Em worktree vale o hook do repositório principal.
- EVID: C:/tmp/mp386/scripts/hooks/checar_segredos.py:23-41 (nomes), :53 (AIza), :57 (chave privada), :61-63 (isentos); C:/tmp/mp386/scripts/hooks/pre-commit:5-6; C:/tmp/mp386/DEVELOPMENT.md:364-369
- IMPL: google-services.json e GoogleService-Info.plist trazem chave AIza…: o commit deles é barrado por conteúdo. Ou ficam fora do git (e o build no Mac/Android recebe o arquivo por fora), ou o plano decide uma isenção explícita no gancho — é decisão registrável. A conta de serviço do Firebase (chave privada) nunca entra no git.

### .claude/settings.json — allow/deny
- FATO: deny: flask db migrate (Bash e PowerShell, três formas), git add -A, git add ., git push --force/-f, Read de .env, .env.local, .env.production, .audit-agent-token*, .marketing-agent-token*, .railway-db-url*. allow relevante: git de leitura e merge/checkout, ruff, 'python -m flask db heads', 'PYTHONUTF8=1 python -m flask db upgrade', validar_startcommand, 'cd frontend && npm run typecheck' (Bash e PowerShell), node --check. Não há seção de hooks no arquivo.
- EVID: C:/tmp/mp386/.claude/settings.json:3-51 (allow; npm typecheck em :42 e :50; flask db em :31-34,45-46), :52-73 (deny)
- IMPL: npm install, npm run build, npx (cap), gradle/gradlew, adb, pod e xcodebuild não estão em allow nem em deny: cada um pedirá permissão. Leitura de keystore/.p8/google-services.json não está em deny — se forem parar no disco do projeto, vale acrescentar ao deny junto do .gitignore.

### Templates do Spec Kit — plan-template
- FATO: Seções: Resumo; Contexto técnico (já preenchido com a stack; 'Plataforma-alvo: web — Render … staff em desktop, público e portal em smartphone'; 'Tipo de projeto: SPA desacoplada'); Constitution Check como GATE antes da Phase 0 e reavaliado após a Phase 1, tabela de 17 linhas (I a XV, Stack, Operação e Deploy); Estrutura do projeto (docs da feature: research.md, data-model.md, quickstart.md, contracts/, checklists/, tasks.md, verify; e caminhos reais de código); 'Decisão de estrutura'; 'Rastreamento de complexidade' (Violação | Por que é necessária | Alternativa mais simples rejeitada porque) — preencher só se o Constitution Check tiver violação.
- EVID: C:/tmp/mp386/.specify/templates/plan-template.md:12-14, :16-47 (plataforma em :37-38, tipo em :40), :49-71, :73-102, :104-110
- IMPL: Na 386 a tabela de complexidade NÃO fica vazia (ver 'Decisão necessária A–E'); 'Plataforma-alvo' e 'Estrutura do projeto' ganham a casca nativa; 'staff em desktop' deixa de ser premissa.

### Templates do Spec Kit — spec-template
- FATO: Cabeçalho: Branch · Created · Status · Migration (nenhuma | <rev> aditiva|destrutiva) · Nível. Seções obrigatórias: 'O pedido, nas palavras do dono'; 'Cenários e Verificação' (histórias priorizadas e independentes, cada uma nomeando o cenário do verify); 'Requisitos' (FR-xxx; no máximo 3 NEEDS CLARIFICATION na spec inteira; Entidades; RBAC obrigatório se houver endpoint); 'Verificação (verify_NNN.py)' com tabela # | Cenário | O que prova | Deve falhar? e conferência de tela (mobile 375×812); 'Critérios de sucesso'; 'Fora de escopo'; 'Docs a atualizar' + 'Lidos antes desta spec'; 'Premissas'.
- EVID: C:/tmp/mp386/.specify/templates/spec-template.md:5-7, :11, :16-57, :59-78, :80-95, :97-100, :102-104, :106-113, :115-117
- IMPL: O pedido do dono tem mais de 3 pontos em aberto (banco novo?, lojas, biometria, troca de lado): o que passar de 3 vai para Premissas ou para o /speckit-clarify.

### Migrations — head e padrão
- FATO: Head único = f383a1b2c3d4 (arquivo f383a1b2c3d4_diferencas_de_cache.py; ninguém o usa como down_revision; 173 revisões, conferidas nas duas grafias de aspas). Não existe f384, f385 nem f386. Cadeia das últimas: f363 → f368 → f369 → f376 → f382 → f374 → f383 (a ordem da cadeia NÃO é a numérica: f374 revisa f382). Padrão das últimas 5: arquivo f<NNN>a1b2c3d4_<slug_em_pt>.py; revision = "f<NNN>a1b2c3d4"; docstring com resumo, 'Revision ID', 'Revises', 'Create Date: AAAA-MM-DD'; import sqlalchemy as sa / from alembic import op; branch_labels = None; depends_on = None; upgrade() -> None tipado; downgrade descrito na docstring.
- EVID: C:/tmp/mp386/migrations/versions/f383a1b2c3d4_diferencas_de_cache.py:1-23; f374a1b2c3d4_hora_extra_do_evento.py:12-23; f382a1b2c3d4_links_cartao.py:19-30; f376a1b2c3d4_ponto_justificativa_lembretes.py:21-32; f369a1b2c3d4_frentes_por_ocasiao.py:15-29; C:/tmp/mp386/docs/03_HISTORICO_MUTACOES.md:7-9 (head f383a1b2c3d4 em produção)
- IMPL: Migration da 386: migrations/versions/f386a1b2c3d4_<slug>.py com down_revision = "f383a1b2c3d4" hoje. Há migrations não mergeadas em outras branches locais — f380a1b2c3d4 (branch 380-crm-copiloto-ia, revisa f376) e f371a1b2c3d4 (branch 371-crm-conectar-whatsapp, revisa f363): quem subir depois reencadeia, então 'flask db heads' se confere de novo antes do merge.

### NÃO ENCONTRADO (procurei e não há)
- FATO: (a) Nenhuma menção a Capacitor, Cordova, React Native, Expo, Gradle, Xcode, Firebase ou APNs em arquivo de texto versionado — só o host fcm.googleapis.com na lista do Web Push. (b) Nenhuma pasta android/ ou ios/ e nenhum .jks/.keystore/.p8/.mobileprovision/google-services.json/GoogleService-Info.plist versionado. (c) Nenhuma nota em docs/decisoes/ sobre app nativo, loja de aplicativos, biometria, PWA/instalação ou cookie de sessão como assunto próprio. (d) Nenhum princípio da constituição sobre app nativo, loja, biometria, armazenamento seguro no aparelho ou versão mínima do app. (e) DEVELOPMENT.md sem 'novo app'/'novo workspace' (grep = 0). (f) Portal sem manifest nem service worker: só o interno tem (frontend/apps/internal/public/manifest.webmanifest e sw.js). (g) settings.json sem regra para npm install/build, npx, gradle, adb, pod, xcodebuild. (h) specs/386-* inexistente. (i) Nenhum arquivo assetlinks.json / apple-app-site-association.
- EVID: git grep -il 'capacitor|cordova|react-native|gradle|xcodeproj|google-services|firebase|fcm|apns' em C:/tmp/mp386 (só C:/tmp/mp386/app/push/constantes.py:15 e specs/332 research.md:62 como texto); git ls-files filtrado por android/ios/keystore; grep em C:/tmp/mp386/docs/decisoes/ por 'cookie|sessão|PWA|service worker|manifest'; git ls-files C:/tmp/mp386/frontend/apps/*/public
- IMPL: Tudo que é nativo nasce do zero na 386, sem precedente no repositório nem regra escrita.

### Inconsistências achadas na leitura (cuidado ao citar)
- FATO: (1) DEVELOPMENT.md §Publicar ainda diz que 'o manto-frontend não tem healthcheck'; o render.yaml tem healthCheckPath '/' desde a 340 — o render.yaml prevalece. (2) docs/00 §2 cita frontend/server.js:192 e :237; em HEAD BACKEND_PREFIXES está na linha 283 e BACKEND_PATTERNS na 337. (3) A ref local 'main' deste repositório está em 33b5b11d (27/11); origin/main = HEAD = d3e9125a.
- EVID: C:/tmp/mp386/DEVELOPMENT.md:274-275 × C:/tmp/mp386/render.yaml:146-161; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:52 × C:/tmp/mp386/frontend/server.js:283,337; git rev-parse main / origin/main
- IMPL: Citar server.js por nome de constante; antes de qualquer merge, atualizar a main local (DEVELOPMENT.md:32 'git checkout main && git pull').

### CHECKLIST 01 — o plano da 386 precisa…
- FATO: …declarar-se Nível 1 e seguir a esteira inteira, um comando por vez, com spec.md, plan.md, tasks.md, checklists/ e verify_386.py em specs/386-app-celular/.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:124-129

### CHECKLIST 02
- FATO: …criar specs/386-app-celular/ pelo /speckit-specify sem deixar o alocador pular para 387 (passar o nome exato da branch com --allow-existing-branch ou o diretório), apontar .specify/feature.json para ela (hoje aponta para a 383) e regenerar o índice com scripts/indice_specs.py.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:114-122; C:/tmp/mp386/.specify/extensions/git/scripts/bash/create-new-feature.sh:164-187,383-401; C:/tmp/mp386/.specify/feature.json

### CHECKLIST 03
- FATO: …registrar em 'Lidos antes desta spec' a regra do domínio (demais-dominios.md, bloco 'Avisos no celular (feature 332)' itens 18–23; rh.md linha 45; portal-do-artista.md) e as decisões listadas no achado 'Decisões do índice'.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:152-157; C:/tmp/mp386/.specify/templates/spec-template.md:112-113; C:/tmp/mp386/docs/regras-de-negocio/demais-dominios.md:20; C:/tmp/mp386/docs/regras-de-negocio/rh.md:45

### CHECKLIST 04
- FATO: …pôr o núcleo em *_ops.py puro e os endpoints em app/api/*_read|_write.py só com RBAC + serialização, importados em app/api/__init__.py, com erro em json_error; sem camada de repositório; funções ≤ ~30 linhas, type hints, docstring Google, ruff check limpo.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:35-48, :58-77

### CHECKLIST 05
- FATO: …justificar pelo Princípio I a relação com push_assinaturas, app/push e /api/push/* (estender × tabela nova) e manter o filtro de público na entrega, declarando o público de cada aviso novo.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:25-33; C:/tmp/mp386/app/models.py:5261-5280; C:/tmp/mp386/docs/decisoes/2026-12-07-aviso-no-celular-tem-publico.md:18-25,29-30,38

### CHECKLIST 06
- FATO: …declarar na spec o papel/gate de cada endpoint novo (função no início da view, comentário RBAC: no topo do módulo, linha em docs/01 §4.3), com 404 para recurso de outro dono e nenhum RBAC decidido no app.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:216-230, :388-389; C:/tmp/mp386/.specify/templates/spec-template.md:76-78

### CHECKLIST 07
- FATO: …escrever a migration à mão como f386a1b2c3d4_<slug>.py, down_revision = head do momento (hoje f383a1b2c3d4; conferir flask db heads de novo antes do merge por causa de f371/f380 pendentes), só com a mudança da feature, aplicada no manto_local e commitada junto do código; nunca flask db migrate (está em deny).
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:332-335, :384-385; C:/tmp/mp386/DEVELOPMENT.md:191-207; C:/tmp/mp386/.claude/settings.json:53-55,60-62

### CHECKLIST 08
- FATO: …pôr o verify_386.py na fase Foundational, antes do núcleo, contra manto_local, com conexão separada, login por POST /api/auth/login, um cenário que deve falhar e limpeza no finally; e dizer por escrito o que o verify NÃO alcança (biometria, push no aparelho, instalação), levando isso ao docs/05 como conferência em aparelho real.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:159-173, :379-380; C:/tmp/mp386/.specify/templates/tasks-template.md:13-15,57; C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:985,1042,1147

### CHECKLIST 09
- FATO: …tratar cada credencial nova como segredo sem default: env com sync:false no render.yaml, aviso de ausência no boot, feature registrada como desligada no docs/05 até o dono preencher o painel; trava _suppress_* + escape *_ALLOW_LOCAL_* no mesmo commit; endereço que o app abre vindo das constantes PLATFORM_BASE_URL / PORTAL_BASE_URL.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:232-246, :367-368; C:/tmp/mp386/app/config.py:13,17,258-270,513-521; C:/tmp/mp386/app/__init__.py:902-916

### CHECKLIST 10
- FATO: …manter o front em TS estrito sem any, só Tailwind + @manto/ui (sem .css solto, sem style inline), componente compartilhado exportado em packages/ui/src/index.ts, feedback de loading/erro/sucesso, botão que nunca fica morto, Framer Motion com useReducedMotion, e no portal 320–430px sem rolagem lateral, toque ≥ 44px, texto ≥ 12px.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:49-54, :72-75, :88-108, :188-202

### CHECKLIST 11
- FATO: …revisar todo texto pelo XV: lado da equipe em tom operacional, lado do artista cordial, glossário único; e declarar o tom das telas que não são de nenhuma superfície (escolha Sistema × Portal, destravar, permissões).
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:248-319, :390-392

### CHECKLIST 12
- FATO: …decidir onde mora o projeto nativo sabendo quem redeploya: fora de frontend/ exige entrada nova em buildFilter.ignoredPaths do manto-backend (senão cada commit derruba a produção ~1 min); dentro de frontend/ dispara o manto-frontend. Mudança de render.yaml vai em lote, fora do horário; startCommand não se toca.
- EVID: C:/tmp/mp386/render.yaml:22, :35-47, :157-158; C:/tmp/mp386/.specify/memory/constitution.md:346-350, :356-358

### CHECKLIST 13
- FATO: …se criar workspace novo em frontend/apps/, estender os scripts build/typecheck de frontend/package.json (hoje enumeram só três) e emendar o texto do portão 'três SPAs'; se não criar, dizer por que a casca fica fora dos workspaces.
- EVID: C:/tmp/mp386/frontend/package.json:9-17; C:/tmp/mp386/.specify/memory/constitution.md:375-377

### CHECKLIST 14
- FATO: …acrescentar ao .gitignore as entradas nativas (android/ios builds, *.jks, *.keystore, *.p8, *.mobileprovision, keystore/key.properties, local.properties, google-services.json, GoogleService-Info.plist, *.apk/*.aab/*.ipa) e resolver o conflito com o gancho pre-commit (padrão AIza e chave privada), sem --no-verify e sem segredo em chat ou commit.
- EVID: C:/tmp/mp386/.gitignore:16-30; C:/tmp/mp386/frontend/.gitignore:1-11; C:/tmp/mp386/scripts/hooks/checar_segredos.py:23-41,53,57; C:/tmp/mp386/.specify/memory/constitution.md:341-342

### CHECKLIST 15
- FATO: …preencher o Constitution Check (17 linhas), trocar 'Plataforma-alvo' e 'Estrutura do projeto', e preencher 'Rastreamento de complexidade' com cada ponto em que o nativo foge da regra (não deixar vazio); o /speckit-analyze trata conflito com a constituição como CRITICAL.
- EVID: C:/tmp/mp386/.specify/templates/plan-template.md:37-40, :49-71, :90-110; C:/tmp/mp386/.specify/memory/constitution.md:406-409

### CHECKLIST 16
- FATO: …fechar com os onze portões e a documentação por fonte única: docs/01 (schema, endpoints, §4.3, §5 se o deploy mudar), docs/02 (telas), docs/03 (entrada no topo, com link para as notas), docs/regras-de-negocio, docs/decisoes (nota + linha no README), docs/00 (topologia) e docs/05 (dívidas novas).
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:373-401; C:/tmp/mp386/.specify/templates/checklist-template.md:11-23; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:421-427

### CHECKLIST 17
- FATO: …commitar por caminho (feat(386):, docs(386):), mensagem em arquivo, nunca git add -A; publicar só quando o dono pedir e, se tocar backend, em lote a partir das ~19h.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:140-143, :346-350; C:/tmp/mp386/.claude/settings.json:56-57,63-64; C:/tmp/mp386/DEVELOPMENT.md:35-36

### DECISÃO NECESSÁRIA A — a casca nativa não é uma das 'três SPAs'
- FATO: A Stack e a decisão da 144 definem o front como três SPAs + três pacotes servidos por frontend/server.js, e a alternativa 'um app só, ou dois' foi descartada porque os públicos têm sessão, tom e pacote diferentes. Um app único que abre interno e portal é peça nova de topologia.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:322-325; C:/tmp/mp386/docs/decisoes/2026-07-20-api-json-e-tres-spas-react.md:19-21,30; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:42-46
- IMPL: Nota nova em docs/decisoes/ ('app de celular é uma casca sobre as duas SPAs; o que ela carrega e de onde') + emenda da Stack na constituição no mesmo ciclo (VII, linhas 150-151; Governança 410-413).

### DECISÃO NECESSÁRIA B — sessão e biometria
- FATO: A sessão é cookie HttpOnly do Flask-Login, SameSite=Lax, Secure em produção, host-only (SESSION_COOKIE_DOMAIN não se define); JWT foi descartado por escrito. Interno e portal vivem em hosts diferentes (app. e portal.mantoproducoes.com.br), logo são duas sessões. CORS só libera beta. e app. Trocar domínio de cookie é mudança de duas partes.
- EVID: C:/tmp/mp386/docs/decisoes/2026-07-20-api-json-e-tres-spas-react.md:24-25,31; C:/tmp/mp386/app/config.py:13,17,323-324,581-583,603; C:/tmp/mp386/DEVELOPMENT.md:165; C:/tmp/mp386/render.yaml:71-72; C:/tmp/mp386/frontend/server.js:235-236; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:283-287
- IMPL: Nota de decisão sobre como o app autentica (WebView nos hosts reais com o cookie atual × origem local do app, que tornaria o cookie Lax cross-site e exigiria CORS/token) e sobre o que a biometria protege e onde fica guardado. Se a escolha for token, a nota da 144 passa a 'substituída' nesse ponto.

### DECISÃO NECESSÁRIA C — push nativo ao lado do Web Push
- FATO: O que existe é Web Push com VAPID: aparelho = endpoint https de serviço conhecido + p256dh + auth, ligado a users.id (NOT NULL). Push nativo usa token do aparelho e credencial de servidor, e o artista do portal não é linha de users.
- EVID: C:/tmp/mp386/app/models.py:5261-5280; C:/tmp/mp386/app/push/constantes.py:11-19; C:/tmp/mp386/app/config.py:513-521; C:/tmp/mp386/docs/decisoes/2026-12-07-aviso-no-celular-tem-publico.md:18-25
- IMPL: Nota de decisão: canal de entrega novo × o mesmo; tabela nova × colunas em push_assinaturas; como entra o aparelho do artista; público novo para o portal; o que acontece com o registro Web Push de quem migrar para o app (aviso em dobro).

### DECISÃO NECESSÁRIA D — publicar o app não é 'push na main'
- FATO: As regras de operação só conhecem o Render: render.yaml é a única descrição de produção e push na main é o deploy. Loja de aplicativos tem build, assinatura, revisão e versões antigas instaladas convivendo com backend novo (agrava a armadilha 'campo novo do payload é opcional').
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:344-371; C:/tmp/mp386/render.yaml:1-4; C:/tmp/mp386/docs/00_MAPA_DO_SISTEMA.md:292-294; C:/tmp/mp386/DEVELOPMENT.md:267-290
- IMPL: Nota de decisão (regra de deploy do app: onde se gera, quem assina, onde ficam keystore e certificados, versão mínima aceita, o que continua vindo do Render) + seção nova em DEVELOPMENT.md + item em 'Operação e Deploy' da constituição.

### DECISÃO NECESSÁRIA E — verificação em aparelho
- FATO: Princípio VIII e o portão 'tela aberta' cobrem verify contra manto_local e Browser pane; o Browser pane não registra service worker nem entrega localização, e três dívidas abertas já dizem 'nunca conferido em aparelho de verdade'.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:159-173, :381-383; C:/tmp/mp386/docs/05_DIVIDA_TECNICA.md:985,1042,1147
- IMPL: Nota (dominio: esteira) dizendo qual é o portão do que é nativo — roteiro em aparelho real Android e iPhone no quickstart.md — e dívida no docs/05 enquanto não for feito.

### DECISÃO NECESSÁRIA F — ambiente de desenvolvimento
- FATO: A constituição fixa o ambiente em Windows 11 + PowerShell 5.1 + Git Bash, com produção Linux; não há Mac nas regras nem no ferramental.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:339-340; CLAUDE.md §7 do projeto
- IMPL: Registrar (na nota D ou em nota própria) que a parte iOS depende de um Mac e o que roda em cada máquina; ajustar DEVELOPMENT.md.

### DECISÃO NECESSÁRIA G — tom das telas da casca
- FATO: O XV só define tom para app interno, site público, portal do artista e WhatsApp copiado.
- EVID: C:/tmp/mp386/.specify/memory/constitution.md:259-281
- IMPL: Definir na spec (e, se virar regra, na emenda do XV) o tom da escolha Sistema × Portal, do destravar e dos textos de permissão e de loja.

## Perguntas abertas

- Aparelhos do app: estender push_assinaturas (hoje user_id NOT NULL, formato Web Push) ou tabela nova? O artista do portal não é User — como o aparelho dele se liga à ficha?
- Onde mora o projeto nativo: dentro de frontend/ (redeploya o manto-frontend a cada commit) ou pasta na raiz (exige nova entrada em buildFilter.ignoredPaths do manto-backend)?
- O app carrega os hosts reais (app. e portal.mantoproducoes.com.br, cookie atual) ou um bundle local (origem própria, cookie Lax vira cross-site, CORS e possivelmente token)? Isso decide se a nota da 144 ('JWT descartado') precisa ser substituída.
- google-services.json e GoogleService-Info.plist ficam fora do git ou entram com isenção explícita no gancho pre-commit (que hoje barra a chave AIza… por conteúdo)?
- A constituição é emendada neste ciclo (3.4.0: Stack 'três SPAs', portão de typecheck, Operação e Deploy, XV) ou o dono prefere exceção justificada no 'Rastreamento de complexidade' agora e emenda quando o app for publicado?
- A 385 (barra inferior no celular) não está na main (branch 385-barra-inferior-celular, ponta b4de0fd7): a 386 parte dela ou da main sem ela?
- Qual o tom do texto da tela de escolha Sistema × Portal e do destravar — operacional (interno) ou cordial (portal)?
- f371 e f380 estão em branches não mergeadas: alguma delas sobe antes da 386? Define o down_revision final.
- O pedido do dono fala em 'assinar um outro banco de dados': nada nas regras lidas exige banco novo para o app (o Postgres do Render e o disco do backend seguem sendo a única fonte) — confirmar com quem levanta a parte de dados/push se há algum serviço externo pago (Firebase é o candidato) para registrar como dependência e env nova.

