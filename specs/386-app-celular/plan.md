<!-- ADAPTADO PARA A MANTO (2026-09-08) — reaplicar após qualquer atualização do Spec Kit; para este
     arquivo o hash em .specify/integrations/speckit.manifest.json deixa de conferir de propósito. -->
# Plano de implementação: 386 — A Manto vira aplicativo de celular

**Branch**: `386-app-celular` | **Data**: 2026-12-12 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/386-app-celular/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3.3.0) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

Um aplicativo só, para Android e iPhone, que abre o Sistema ou o Portal. Ele é uma casca Capacitor
(`mobile/`) com a tela de escolha e a tela sem conexão, que navega o WebView para o site de produção
(`app.mantoproducoes.com.br`). As telas continuam sendo as duas SPAs de hoje; o que elas precisam fazer de
diferente dentro do app mora num pacote novo, `@manto/nativo`.

No servidor entram três coisas: (1) o **aparelho do app** (`app_aparelhos`), que prende a sessão ao
celular, guarda o hash do segredo da entrada direta e o identificador de aviso; (2) o **canal nativo de
avisos** (FCM HTTP v1) dentro de `app/push`, ao lado do Web Push, com público novo para o artista; (3) a
**exclusão de conta** (pedido, bloqueio imediato, conclusão pelo Superadmin).

Decisões e alternativas: [research.md](./research.md). Dados: [data-model.md](./data-model.md).
Endpoints e o contrato casca × SPAs: [contracts/api.md](./contracts/api.md). Roteiro de aparelho e de
loja: [quickstart.md](./quickstart.md). O que só o dono faz: [pendencias-do-dono.md](./pendencias-do-dono.md).

### Entregas

| Entrega | Histórias | Conteúdo | Sai sem o dono? |
|---|---|---|---|
| 1 — O app abre e entra | 1, 2, 3 | `app_aparelhos`, endpoints de aparelho e entrada, conferência por requisição, `@manto/nativo`, ajustes das SPAs para o WebView, casca Android | Backend e telas, sim. A casca é da sessão do Mac e depende de a branch chegar ao GitHub |
| 2 — Avisos | 4, 5 | `fcm.py`, entrega pelos dois canais, público `portal`, três avisos do artista, registro no app | O código, sim (com remetente de mentira). O envio real precisa do projeto Firebase |
| 3 — Lojas | 6, 7, 8 | exclusão de conta, política e páginas públicas, "Fale com a Manto", permissões, contas de demonstração | Depende das decisões b, c e d do dono |
| 4 — iPhone e publicação | 9 | `mobile/ios`, chaves da Apple, faixas de teste, envio | Depende das contas e do Mac |

Cada entrega fecha com verify, tela conferida, docs e nota de decisão. A 385 (barra de ícones embaixo)
entra na branch por merge antes do trabalho de tela da Entrega 1; se ela subir antes, o merge vira nada.

### Quem faz o quê (duas máquinas)

| | Sessão do Windows (esta) | Sessão do Mac |
|---|---|---|
| Faz | `app/`, migration, `verify_386.py`, as SPAs, `@manto/nativo`, `render.yaml`, `.gitignore` e ganchos, `docs/` | `mobile/**` inteiro (casca, Android e iPhone), o protótipo de risco e o roteiro de aparelho |
| Não toca | `mobile/**` | `app/`, `frontend/`, `docs/`, `render.yaml` |
| Prova com | `manto_386`, Browser pane em 390×844 com o dublê de `@manto/nativo` | simulador e aparelho |

As duas conversam pelo repositório: o Mac só enxerga o GitHub. Roteiro do Mac: [mac.md](./mac.md); o
resultado do protótipo volta em `prototipo.md`, e a resposta desta sessão vai no mesmo arquivo. Enviar a
branch (`git push origin 386-app-celular`) não publica nada, mas depende do "pode" do dono.

O contrato entre as duas é a seção 4 de `contracts/api.md`. O que o protótipo pode derrubar, e o plano B
de cada ponto, está em `research.md` (D1, D5, D11, D12).

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) nas
SPAs; TypeScript sem React na casca; Kotlin/Java e Swift no que o Capacitor gera, mais dois trechos
escritos à mão: o do FCM no `AppDelegate` do iPhone (Entrega 2, exigido pelo guia oficial) e, só se o
protótipo pedir, o plugin local de "voltar para a casca" (research D1)

**Dependências principais**: as de hoje, mais:
- `mobile/` (fora dos workspaces): `@capacitor/core`, `@capacitor/cli`, `@capacitor/android`,
  `@capacitor/ios` em `9.2.x` (mínimo 9.2.0: é a versão que entrega a ponte à página remota no Android);
  plugins oficiais `app`, `browser`, `network`, `preferences`, `push-notifications`, `filesystem`, `share`,
  `clipboard`; `@capgo/capacitor-native-biometric` 9.x. Só plugin com versão 9 publicada (research D2).
  Sem plugin de câmera, de barra de status e de tela de abertura (research D11).
- `frontend/packages/nativo`: os pacotes JS dos mesmos plugins, mesma versão maior. Todo plugin que o
  pacote usa tem de constar em `mobile/package.json`: é o `cap sync` que instala o lado nativo.
- Backend: nenhuma biblioteca nova (`google-auth` e `requests` já estão no `requirements.txt`).

**Armazenamento**: PostgreSQL. Duas tabelas novas e uma coluna em `talents` (migration `f386a1b2c3d4`,
aditiva). No aparelho: `Preferences` para o que não é segredo; para o segredo, o cofre do plugin de
biometria, preso ao rosto ou à digital pelo sistema do celular

**Verificação**: `specs/386-app-celular/verify_386.py` contra `manto_386` (espelho da feature);
`cd frontend && npm run typecheck`; telas no Browser pane em 390×844; no Mac, `cd mobile && npm run
typecheck && npm run build` e o **roteiro de aparelho** (`quickstart.md`), Android na Entrega 1 e iPhone
na 4

**Plataforma-alvo**: web (como hoje) **e** aplicativo Android (alvo API 37, mínimo API 26) e iPhone (iOS 16
ou mais novo), publicado no Google Play e na App Store (não listado). Equipe e artista em celular

**Tipo de projeto**: SPA desacoplada (API JSON + React) carregada por uma casca nativa

**Metas de desempenho**: abrir e chegar à tela inicial em até 5 s com a entrada direta (SC-001); a
conferência por requisição custa uma leitura por chave primária; a troca do segredo, uma leitura e uma
escrita

**Restrições**:
- o cookie de sessão não muda de nome, domínio nem atributos;
- nenhuma mudança no `startCommand`; a mudança do `render.yaml` (`ignoredPaths`) vai no lote, fora do
  horário;
- rota pública nova fora de `/api` não há (as páginas públicas são rotas da SPA do Portal);
- 390 px sem rolagem lateral, toque de 44 px, texto de 12 px, `useReducedMotion`;
- nenhum segredo, chave ou arquivo do Firebase no repositório;
- fora da produção, nenhum aviso sai (trava da 332, estendida);
- uma tela publicada não pode quebrar numa casca antiga instalada (FR-055).

**Escala/escopo**: 2 tabelas, 1 coluna, 13 endpoints novos (6 do aparelho, 7 da exclusão) e 5 alterados
(os dois logins, os dois logouts, a troca de senha do artista), 1 `before_request`, 1 pacote novo, 1
projeto nativo, 7 telas novas (escolha, destravar, sem conexão, "Minha conta" do Portal, excluir conta,
pedidos de exclusão, política) e ajustes em cerca de 40 pontos das duas SPAs (links, downloads, textos,
área segura)

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | Reusa a sessão de cookie e os dois logins; `app/push` (`Aviso`, `despachar`, filtro de público, `_suppress_push`); `agora_utc`; `limiter`; `json_error`; `marca_para_recolher_cookie_orfao`; `estaComoAppInstalado` (passa a incluir o app); `lib/avisos.ts` (ganha o ramo nativo); os pontos em que o e-mail do artista já sai. Tabela nova em vez de coluna em `push_assinaturas`: aquela é de Web Push (endpoint, chaves de cifra) e só de `users` |
| II. Padrões de código | type hints e docstring Google; funções curtas; TS estrito sem `any`; constantes em `constantes.py`; `ruff check` nos tocados |
| III. Camadas / API First | `aparelho_ops.py`, `exclusao_ops.py` e `fcm.py` puros; `app_celular_write.py` só RBAC + serialização; import em `app/api/__init__.py`; nenhum HTML novo |
| IV. Não quebrar o que funciona | Aditivo no banco. O login pelo navegador só ganha o carimbo `senha_em`; sem o campo `aparelho`, responde como hoje. A conferência por requisição só age em sessão que traz `app_aparelho`, e erro de banco nela não desloga ninguém. Pontos compartilhados tocados: os dois logins e os dois logouts, `current_talent()` (bloqueio), `/portal/photo`, `push_ops._entregar`/`parado`, `lembrete_ops._candidatos`, as quatro funções de e-mail ao artista, `useCurrentUser` da SPA interna, o carregador do pixel da vitrine. **Uma mudança que o usuário percebe**: o artista passa a informar a senha atual para trocar a senha (ver Rastreamento) |
| V. UI/UX com feedback | TanStack Query; botão com carregando; erro no campo (senha da exclusão); toasts pt-BR; telas de destravar e sem conexão nunca ficam mudas |
| VI. Esteira (Nível 1) | Esteira completa; quatro entregas, cada uma com verify, tela e docs |
| VII. Living Spec | Spec corrigida com a conferência antes do plano; regra do domínio em `docs/regras-de-negocio/app-celular.md`; seis notas de decisão (research, fim) |
| VIII. Verify antes do núcleo | `verify_386.py` na fase Foundational, com 29 cenários, 9 que devem falhar. O que ele não alcança (biometria, aviso no aparelho, câmera, páginas servidas pelo Node) está escrito e vira roteiro de aparelho ou conferência de tela |
| IX. Dinheiro BRL | Não se aplica: nenhum valor novo. O aviso do artista não leva valor |
| X. Mobile-first público | Páginas públicas novas (`/portal/privacidade`, `/portal/excluir-conta`) na SPA do Portal, 320 a 430 px |
| XI. Framer Motion | Tela de destravar e de escolha com entrada suave e `useReducedMotion`; a casca, sem React, usa só transição de CSS do Tailwind |
| XII. Combobox / Maps | Não se aplica |
| XIII. RBAC declarado | Tabela na spec e em `contracts/api.md`; gate em função; Superadmin real nos pedidos de exclusão; recurso de outro dono nunca é alcançável (o endpoint só conhece "o aparelho da sessão") |
| XIV. Config / efeito externo | `FCM_CREDENCIAIS_ARQUIVO` vazia = canal desligado, aviso no boot, linha no `docs/05`; trava única `_suppress_push()` para os dois canais; `sync: false` no `render.yaml`; endereço do app vem de `PLATFORM_BASE_URL` |
| XV. Texto por superfície | Sistema: operacional. Portal: cordial. Casca (superfície nova): curto e neutro, serve aos dois públicos. Glossário: "Entrar", "Sair", "Excluir minha conta" (Excluir, não Remover: apaga de vez). Textos de permissão dizem para quê |
| Stack | Migration à mão `f386a1b2c3d4` sobre `f383a1b2c3d4`; sem Jinja novo; sem segredo. A casca e o quarto pacote fogem do texto "três SPAs + três pacotes": ver Rastreamento |
| Operação e Deploy | Sem `startCommand`. `render.yaml` ganha `mobile/**` em `ignoredPaths` (reinício único do backend, no lote, depois das 19h). Migration aditiva, sem ensaio obrigatório. Publicar o app é processo novo: ver Rastreamento |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/386-app-celular/
├── spec.md
├── plan.md
├── research.md            # 21 decisões
├── data-model.md
├── quickstart.md          # roteiro de aparelho e de loja
├── contracts/api.md
├── checklists/            # requirements.md; lojas.md (no /speckit-checklist)
├── pendencias-do-dono.md
├── pesquisa/              # levantamento e conferência de 12/12/2026
├── tasks.md
└── verify_386.py
```

### Código

```text
app/models.py                              # AppAparelho, PedidoDeExclusao, Talent.acesso_bloqueado_em
migrations/versions/f386a1b2c3d4_app_celular.py
app/app_celular/__init__.py
app/app_celular/constantes.py              # prazos, motivos, chaves de sessão, textos
app/app_celular/aparelho_ops.py            # registrar, ligar, trocar, revogar, conferir (puro)
app/app_celular/sessao.py                  # before_request: confere o aparelho da sessão; prender/soltar
app/app_celular/exclusao_ops.py            # pedido, bloqueio, conclusão (Entrega 3)
app/api/app_celular_write.py               # situação, entrada direta, entrar, sair, avisos
app/api/conta_exclusao_write.py            # endpoints de exclusão (Entrega 3)
app/api/__init__.py                        # importa os dois módulos
app/api/auth.py                            # login aceita `aparelho` e carimba `senha_em`; logout revoga
app/__init__.py                            # registra o before_request antes dos outros; aviso de boot do FCM
app/auth/routes.py                         # troca da própria senha (telas antigas) revoga os outros aparelhos
app/talent_portal/routes.py                # /portal/photo passa por current_talent()
app/config.py                              # FCM_CREDENCIAIS_ARQUIVO; _suppress_push documentado para os dois canais
app/push/constantes.py                     # PUBLICO_PORTAL, canal, tags do artista
app/push/fcm.py                            # token da conta de serviço + POST; AparelhoSumiu, NaoEntregue
app/push/push_ops.py                       # _entregar pelos dois canais; despachar_para_artistas; parado()
app/push/aviso_artista.py                  # os três avisos do artista (textos e tags)
app/rh/lembrete_ops.py                     # _candidatos enxerga os dois canais
app/api/portal_auth.py                     # current_talent() e login recusam artista bloqueado; login com
                                           #   `aparelho`; logout revoga; troca de senha pede a atual
app/admin/user_ops.py, app/talent_portal/portal_account_ops.py   # revogam aparelhos na troca de senha
app/email_service.py                       # as quatro funções de e-mail ao artista chamam aviso_artista
render.yaml                                # mobile/** em ignoredPaths; FCM_CREDENCIAIS_ARQUIVO sync:false;
                                           #   sai o host `beta` do CORS
.gitignore, scripts/hooks/checar_segredos.py, .claude/settings.json   # research D17

frontend/packages/nativo/                  # @manto/nativo (novo): src/{index,ambiente,cofre,entrada,aparelho,
                                           #   avisos,links,arquivos,camera,voltar,casca,duble}.ts
                                           #   + TelaDestravar.tsx, OfertaDaEntradaDireta.tsx
frontend/packages/ui/src/lib/app-instalado.ts        # inclui o app
frontend/packages/api-client/src/{client,queryClient}.ts   # gancho do 401 e do erro de rede
frontend/apps/internal/src/main.tsx, lib/useAuth.ts, lib/avisos.ts, lib/clipboard.ts,
        pages/LoginPage.tsx, components/AppShell.tsx   # abertura, login, sair, avisos
frontend/apps/portal/src/main.tsx, lib/portalAuth.ts, pages/PortalLoginPage.tsx,
        pages/PortalChangePasswordPage.tsx (senha atual), components/PortalShell.tsx,
        pages/PortalContaPage.tsx (nova, /conta), pages/PrivacidadePage.tsx, pages/ExcluirContaPage.tsx
frontend/apps/public/src/lib/pixel.ts      # não carrega script de terceiros dentro do app
frontend/apps/{internal,portal}/index.html # viewport-fit=cover (vem da 385)
frontend/package.json                      # typecheck e build passam a incluir o pacote novo, se preciso

mobile/                                    # projeto Capacitor (novo, fora dos workspaces) — sessão do Mac
├── package.json, package-lock.json, tsconfig.json, vite.config.ts, tailwind.config.ts
├── capacitor.config.ts
├── index.html, offline.html
├── src/{main,escolha,rede,preferencias}.ts
├── android/                               # gerado por `npx cap add android`, versionado
└── ios/                                   # Entrega 4, gerado no Mac
```

**Decisão de estrutura**: o servidor ganha um domínio pequeno (`app/app_celular/`) e estende `app/push`
em vez de criar outra camada de entrega. O que é do aparelho fica em dois lugares com papéis diferentes:
`mobile/` é o que vai para a loja (muda devagar, por versão); `@manto/nativo` é o que as telas usam (muda
por deploy). O contrato entre os dois é a tabela 4 de `contracts/api.md`.

## Ordem de construção (Entrega 1)

1. Espelho `manto_386` (feito), migration, modelos.
2. `verify_386.py` cenários 1 a 8 e 22 a 28, falhando pelos motivos certos.
3. `aparelho_ops`, `sessao`, endpoints; os dois logins e os dois logouts; revogação nos pontos de troca de
   senha; senha atual na troca do artista; `/portal/photo`; verify verde.
4. Merge da 385. `@manto/nativo` com dublê para o navegador; tela de destravar; abertura, login e sair nas
   duas SPAs; "Minha conta" do Portal; erro de rede que não desloga; links, downloads, textos, área segura.
   Telas conferidas em 390×844.
5. **No Mac**, em paralelo desde o passo 1: protótipo de risco (`mac.md`), depois a casca de verdade em
   `mobile/` e o Android. Esta sessão responde ao protótipo em `prototipo.md` e ajusta o contrato se uma
   prova falhar.
6. Roteiro de aparelho (Mac), docs, notas de decisão 1, 2, 4 e 5, emenda 3.4.0.

As Entregas 2 a 4 seguem a mesma forma e têm fase própria no `tasks.md`.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Stack "três SPAs + três pacotes": entram a casca (`mobile/`) e `@manto/nativo` | App de loja precisa de projeto nativo; as SPAs precisam de um ponto único para falar com o aparelho | Pôr o código do aparelho dentro de `@manto/ui` levaria as dependências do Capacitor à SPA pública, que não roda no app. Emenda 3.4.0 no fechamento da Entrega 1 |
| Casca fora do workspace e sem React / `@manto/ui` | A CLI do Capacitor 9 pede Node 24 e o deploy do frontend roda Node 20; a casca tem de abrir sem rede e em milissegundos | Workspace `frontend/apps/mobile` instalaria a CLI em todo deploy de produção e redeployaria o frontend a cada commit nativo. A casca usa o preset do Tailwind de `@manto/ui` para ter as mesmas cores |
| `before_request` global (a conferência do aparelho) | A sessão é um cookie assinado sem estado: sem conferir a linha a cada requisição, revogar não derruba ninguém | Conferir só em `/api/auth/me` deixaria imagens e os outros endpoints abertos até o cookie vencer. Só age em sessão do app |
| Verificação fora do `verify` e do Browser pane | Biometria, aviso com o app fechado, câmera, voltar do Android e entalhe só existem no aparelho | Não há simulação fiel no navegador. O roteiro de aparelho vira portão escrito, e item não feito vira dívida no `docs/05` |
| Operação: publicar o app não é "push na main" | Loja tem geração, assinatura, revisão e versões antigas instaladas | Não há como evitar. Seção nova no `DEVELOPMENT.md` e nota de decisão 4 |
| Ambiente: Mac para o iPhone e para a casca inteira | Só o Xcode monta e envia app da Apple; com o Mac disponível, ele monta também o Android e o trabalho nativo fica numa máquina só | Montar na nuvem (Xcode Cloud) fica como alternativa se o Mac for Intel. Instalar as ferramentas de Android no Windows dividiria a casca entre duas máquinas |
| Corrige dois defeitos antigos que ninguém pediu: senha atual na troca de senha do artista; `/portal/photo` respeitando o bloqueio | Com um segredo de 90 dias no celular, quem pega uma sessão de artista trocaria a senha e ficaria com a conta; e a foto continuaria abrindo para artista bloqueado | Deixar como dívida manteria o caminho aberto justamente no que a feature cria. O que não é agravado pela feature (trocar o e-mail sem senha, sessão de navegador que sobrevive à troca de senha) fica como dívida no `docs/05` |
