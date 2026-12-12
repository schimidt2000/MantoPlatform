# Pesquisa e decisões — 386 (app de celular)

**Data**: 2026-12-12 · **Fontes**: `pesquisa/ler_*.md` (oito leituras do código em `d3e9125a`),
`pesquisa/pesquisar_*.md` (cinco pesquisas na web) e `pesquisa/conferir_*.md` (a conferência, que
corrigiu 18 das 143 afirmações que olhou). Cada decisão abaixo diz o que foi escolhido, por quê, o que
foi descartado e o que ainda precisa ser provado em aparelho.

## D1 — Capacitor, com casca local que navega para o site de produção

**Decisão**: o aplicativo é um projeto Capacitor. O pacote instalado traz uma casca pequena (tela de
escolha e tela sem conexão) e navega o WebView para `https://app.mantoproducoes.com.br` (lista
`server.allowNavigation` com esse host exato, sem `server.url`).

**Por quê**: o login é cookie `HttpOnly`, `SameSite=Lax`, de mesma origem, e as imagens (`/uploads`,
`/portal/photo`) só autenticam por ele. Carregar o site de produção mantém tudo como está e faz uma tela
publicada chegar ao app sem passar pela loja (FR-005).

**Descartado**:
- *Bundle das SPAs dentro do app*: a origem vira `https://localhost` / `capacitor://localhost`, o cookie
  `Lax` não viaja em `fetch` entre sites e o CORS só libera dois hosts. Exigiria token no lugar do cookie,
  o que quebra toda foto e arquivo, e cada mudança de tela passaria pela loja. Fica como plano B escrito.
- *React Native / Flutter*: reescrever 3 SPAs. O pedido é "um clone do que já funciona".
- *PWA / TWA*: não entra na App Store e não resolve biometria nem aviso no iPhone.

**Risco assumido**: a documentação do Capacitor marca `allowNavigation` como "não indicado para
produção", e a Apple reprova "site embrulhado" (4.2). Resposta: a casca abre sem rede e o app tem função
nativa visível (escolha, biometria, aviso, câmera, compartilhar arquivo, tela sem conexão), mais
distribuição não listada (D20).

**A provar no primeiro protótipo Android**: os plugins respondem na página remota (só a partir da 9.2.0,
issue #8661); o cookie persiste entre aberturas; a tela de erro aparece; a volta da página remota para a
casca funciona.

## D2 — Linha 9.2.x do Capacitor

**Decisão**: `@capacitor/core`, `android` e `ios` fixados em `9.2.x` (mínimo 9.2.0). JDK 21 nos builds
(o JDK 25 da máquina dá problema com o Gradle). Node 24 para a CLI.

**Por quê**: a 9 mira o Android 17 (API 37) e exige Xcode 27, que é o que a Apple passa a exigir em abril
de 2027. A 8 entra em fim de manutenção em 30/05/2027. Começar na 8 seria migrar em cinco meses.

**Ressalva**: a linha 9 tem doze dias e quatro versões. Só entra plugin com versão 9 publicada
(`@capgo/capacitor-native-biometric` 9.0.0 confere). Se um plugin indispensável não tiver versão 9, ou se
o Mac do dono for Intel (Xcode 27 só roda em chip da Apple), a alternativa é a 8.7.x até abril de 2027.

**Alvo 37 traz regras do Android 17**: borda a borda sem opção de sair, gesto de voltar preditivo e
declaração de rede local. Entram no roteiro de aparelho.

## D3 — Onde mora o código

**Decisão**:
- `mobile/` na raiz do repositório: projeto Capacitor com `package.json` e lockfile próprios, a casca
  (`mobile/src`, Vite + TypeScript + Tailwind com o preset de `@manto/ui`, sem React) e as pastas
  `mobile/android` e `mobile/ios` versionadas. **Fora** dos workspaces de `frontend/`.
- `frontend/packages/nativo` (`@manto/nativo`): o que as SPAs usam quando rodam dentro do app
  (detecção, entrada direta, registro do aparelho, avisos, abrir link fora, baixar e compartilhar).
- `mobile/**` entra em `buildFilter.ignoredPaths` do `manto-backend` no `render.yaml`, no mesmo commit
  que cria a pasta.

**Por quê**: o `manto-frontend` roda `npm install` com Node 20 e a CLI do Capacitor 9 pede Node 24; fora
dos workspaces, o deploy de produção nunca instala a CLI. `mobile/` fora de `frontend/` não dispara o
deploy do frontend, e com a entrada em `ignoredPaths` não derruba o backend (FR-052). Os pacotes JS dos
plugins, que as SPAs importam, não têm exigência de Node e ficam no workspace.

**Descartado**: `frontend/apps/mobile` como quarto workspace (instala a CLI no Render e dispara deploy de
tela a cada commit nativo); casca em React com `@manto/ui` (duas telas não pagam o peso, e a casca tem de
abrir em milissegundos e sem rede).

**Consequência**: a mudança do `render.yaml` reinicia o backend uma vez; vai no lote de publicação, fora
do horário. `startCommand` não é tocado. A constituição ganha a emenda 3.4.0 (D21).

**Regra de versão**: os pacotes JS dos plugins em `@manto/nativo` têm a mesma versão maior dos nativos em
`mobile/`. Trocar a maior dos dois lados é mudança de casca (loja) e de site ao mesmo tempo.

## D4 — Um host só

**Decisão**: o app carrega `app.mantoproducoes.com.br`: Sistema em `/`, Portal em `/portal/`.

**Por quê**: mesma origem, um cookie, um host em `allowNavigation`. Os dois logins já fazem
`session.clear()`, então entrar num lado derruba o outro, que é o "sai e escolhe de novo" do pedido.
`portal.mantoproducoes.com.br` continua existindo para o navegador e para os links de e-mail.

## D5 — Entrada direta: segredo de aparelho trocado por sessão de cookie

**Decisão**: tabela nova `app_aparelhos` (uma linha por instalação do app e conta). Depois do login com
senha, o app registra o aparelho; se a pessoa aceitar a entrada direta, o servidor gera um segredo
aleatório (`secrets.token_urlsafe(32)`), guarda só o SHA-256 e devolve o segredo uma vez. O app guarda no
cofre do aparelho. Na abertura, depois da conferência do rosto, da digital ou do código, o app troca o
segredo por uma sessão de cookie (`POST /api/app/entrar`).

Regras:
- **A sessão do app é presa ao aparelho**: o cookie leva o id da linha. A cada requisição, um
  `before_request` confere a linha; revogada, vencida ou de outro dono, a sessão é limpa e a resposta é
  401. É o que faz "trocar a senha tira os outros celulares" valer de verdade: hoje o cookie assinado
  sobrevive à troca de senha.
- **Rotação a cada uso**: cada troca devolve um segredo novo. O anterior vale por 10 minutos (resposta
  perdida por queda de rede). Segredo já rotacionado apresentado depois disso revoga o aparelho (sinal de
  cópia).
- **Validade**: 90 dias sem uso (`ultimo_uso_em`), renovada a cada uso.
- **Revogação**: "Sair" (só aquele aparelho); senha redefinida pelo Superadmin, usuário desativado ou sem
  acesso, artista bloqueado ou excluído (todos); senha trocada pela própria pessoa (todos **menos** o
  aparelho de onde ela trocou).
- **Resposta única**: toda recusa responde 401 com o mesmo corpo; limite de 10 por minuto por IP.
- **Um celular, uma conta por vez**: a casca gera um `instalacao_id`; registrar outra conta na mesma
  instalação revoga a linha anterior.

**Por quê não JWT / Bearer**: a decisão da 144 descartou, e o motivo continua: as imagens em `<img>` só
autenticam por cookie. O segredo não substitui o cookie; ele o reabre.

**Descartado**: tornar o cookie da equipe permanente e usar a biometria só como trava de tela (não dá
revogação por aparelho nem por troca de senha); guardar o segredo em texto puro (os outros tokens do banco
estão assim, mas este vale 90 dias); passar o segredo pela URL (fica em histórico).

**Limite conhecido**: o cofre do plugin de biometria não é preso à biometria pelo sistema operacional (o
próprio README avisa que `verifyIdentity` não deve ser a única barreira). Um script malicioso rodando na
página leria o segredo sem o rosto. Mitigações: rotação com detecção de reuso, revogação, React sem HTML
injetado. Se o plugin escolhido oferecer guarda presa à biometria na versão 9, usar. Dívida registrada:
`Content-Security-Policy` no HTML das SPAs.

## D6 — Onde roda a conferência do rosto

**Decisão**: nas próprias SPAs, pelo `@manto/nativo`, antes de desenhar qualquer rota. A casca só escolhe
o lado e confere a rede.

**Por quê**: o pedido de troca precisa ser de mesma origem (o cookie nasce `Lax`), então quem faz o `POST`
é a página do site. Rodando ali, o segredo nunca passa por URL, há um prompt só, e a correção de um defeito
na entrada sai por deploy, sem loja. A mesma tela serve para a sessão que cai no meio do uso.

**Como**: na abertura a frio, com a entrada direta ligada e sem a marca "destravado neste processo"
(`sessionStorage`), a SPA mostra a tela de destravar, confere, troca, grava o segredo novo e segue. Ao
voltar do segundo plano depois de 5 minutos, pede a conferência de novo (sem troca). "Entrar com a senha"
encerra a sessão antes de mostrar o login, para o cookie vivo não furar a trava.

## D7 — Cookie da sessão do app tem validade

**Decisão**: ao registrar o aparelho e ao entrar pelo segredo, `session.permanent = True` (31 dias
deslizantes, como o artista já tem). O login pelo navegador não muda.

**Por quê**: cookie sem validade pode sumir quando o Android encerra o app (FR-015). Com validade,
dispensa `CapacitorCookies: { disabled: true }`.

## D8 — Aviso nativo pelo FCM, dentro de `app/push`

**Decisão**: o servidor envia pelo FCM HTTP v1 para Android e iPhone (a Apple recebe pelo FCM, com as
chaves APNs cadastradas no Firebase). Sem biblioteca nova: `google-auth` assina o token da conta de
serviço e `requests` faz o `POST`; os dois já estão no `requirements.txt`. Módulo novo `app/push/fcm.py`;
`push_ops._entregar` passa a montar a lista de aparelhos dos dois canais.

- **Uma trava só**: `_suppress_push()` (já existe, feature 332) trava os dois canais. `parado()` passa a
  ser "travado, ou nenhum dos dois canais configurado".
- **Credencial**: env `FCM_CREDENCIAIS_ARQUIVO` (caminho do JSON; no Render, um Secret File). Vazia =
  canal desligado, com aviso no boot e linha no `docs/05` (Princípio XIV). Conta de serviço com o papel
  mínimo (`Firebase Cloud Messaging API Admin`).
- **Mensagem**: sempre `notification` + `data` (`link`, `tag`); `android.notification.tag` e
  `apns-collapse-id` com a `tag` do aviso (avisos da mesma conversa se substituem); TTL do `Aviso`.
- **Erros**: `UNREGISTERED` apaga o identificador do aparelho; `INVALID_ARGUMENT` só apaga se o erro for
  do token; 429 e 5xx registram e seguem, sem repetir (o sino continua valendo, como na 332).
- **Identificador**: colunas `aviso_token` e `aviso_tipo` (`fcm` hoje; o FCM está migrando para outro
  identificador, e a coluna de tipo evita migration). Carimbo `aviso_token_em`; o app reenvia o token a
  cada abertura, e token parado há mais de 90 dias deixa de receber.

**Descartado**: `firebase-admin` (dependência pesada para um `POST`); APNs direto (pede HTTP/2, biblioteca
nova e um segundo caminho de envio); pendurar o aviso em `notificacoes_ops.emitir()` (roda dentro da
transação de quem chama; os 27 tipos do sino ficam fora desta feature).

## D9 — Público `portal` e os avisos do artista

**Decisão**: público novo `K.PUBLICO_PORTAL`. `despachar_para_artistas(talent_ids, aviso)` entrega aos
aparelhos do app ligados a esses artistas. Três avisos: convite novo, alteração do evento, remoção da
escala, disparados nos mesmos pontos em que o e-mail já sai, depois do commit. Texto neutro, sem valor,
CPF nem cliente (FR-030, Apple 4.5.4). O e-mail não muda.

A equipe continua com os dois públicos de hoje (`conversas`, `ponto`). O registro do aparelho do app é
aberto a qualquer pessoa da equipe com acesso; o filtro de público na entrega é o que decide quem recebe.

## D10 — Aviso em dobro (navegador e app no mesmo celular)

**Decisão**: quem tem aparelho do app com avisos ligados num sistema (Android ou iPhone) deixa de receber
pelo Web Push dos navegadores **do mesmo sistema** (lido do `navegador` gravado em `push_assinaturas`). O
computador continua recebendo.

**Por quê**: não há como saber que um registro do Chrome e um do app são o mesmo aparelho. A regra é
simples e reversível. Efeito colateral aceito: quem tem dois celulares do mesmo sistema, um com o app e
outro só com o navegador, recebe só no do app.

## D11 — O que muda nas telas para o WebView

Um ponto único por comportamento, em `@manto/nativo`, usado pelas duas SPAs:

| Hoje | No app |
|---|---|
| `target="_blank"` / `window.open` para fora (WhatsApp, mapa, Drive) | `abrirFora(url)`: navegador ou aplicativo do aparelho |
| `window.open` / `_blank` para outra tela do sistema (3 pontos + o atalho do Início) | navegação na mesma janela |
| `<a download>` de blob (5 cópias da mesma lógica) | `baixarOuCompartilhar(blob, nome)`: grava no cache e abre o compartilhar |
| `window.print()` da ficha de figurino | botão escondido no app, com a dica de imprimir pelo computador |
| `navigator.clipboard` chamado direto em 7 telas | helper único, com o plugin se o WebView recusar |
| `estaComoAppInstalado()` | passa a responder verdadeiro também no app |
| Textos "navegador", "aba", "Tela de Início" | texto do app (Princípio XV) |
| Web Push (`PushManager`) | ramo nativo em `lib/avisos.ts` |

Câmera: mantém `<input type="file">` e declara as permissões; plugin de câmera só se o seletor do Android
não oferecer a câmera. Localização e microfone: mantêm a API do navegador, com as permissões nativas
declaradas.

## D12 — Sem conexão e servidor em deploy

**Decisão**: três camadas. (1) A casca confere a rede antes de navegar e mostra "Sem conexão". (2)
`server.errorPath` aponta para uma página local simples, para falha de carregamento do documento. (3) Nas
SPAs, erro de rede ou 502 em `/api/auth/me` deixa de ser tratado como "deslogado" na SPA interna (o portal
já faz certo) e mostra "Sem conexão, tentar novamente".

**Por quê**: no iPhone o `errorPath` não dispara por status HTTP, e nas duas plataformas ele só vale para
o documento principal. O 502 da janela de deploy do backend tem de ser tratado dentro das SPAs.

## D13 — Excluir conta

**Decisão**: pedido com efeito imediato no acesso, concluído pelo Superadmin.
- Portal: `POST /api/portal/conta/excluir` com a senha. Marca `talents.acesso_bloqueado_em`, revoga os
  aparelhos, limpa a sessão, grava `pedidos_de_exclusao` com prazo de 30 dias.
- Sistema: `POST /api/conta/pedido-de-exclusao`. Só grava o pedido.
- Página pública `/portal/excluir-conta` (Google exige link web): grava o pedido com o que a pessoa
  informou; mesma resposta exista a conta ou não.
- Superadmin conclui: dados pessoais do artista apagados ou tornados anônimos; ficam os registros de
  pagamento e os documentos fiscais.

`current_talent()` passa a devolver `None` para artista bloqueado, o que derruba também as sessões de
navegador dele (hoje não há como).

**A lista exata do que se apaga e do que se guarda** sai no `data-model.md` da Entrega 3, depois da
confirmação do dono (premissa da spec). A tabela do pedido e a coluna de bloqueio não dependem dela.

## D14 — Política e páginas públicas na SPA do Portal

**Decisão**: `/portal/privacidade` e `/portal/excluir-conta`, rotas sem login na SPA do Portal.

**Por quê**: a SPA pública tem rastreamento de anúncio (FR-006) e a `/privacidade` de hoje (354) está
cadastrada na Meta e fala só de cliente. A do Portal não tem rastreamento, já é feita para celular e está
no host que o app carrega. A URL pública das lojas é `https://app.mantoproducoes.com.br/portal/privacidade`.

## D15 — O que o revisor da loja vê

**Recomendação** (decisão do dono, premissa da spec): ambiente de demonstração separado no Render, com
banco próprio e dados inventados, e desvio no login: as duas contas de demonstração, digitadas na tela de
login normal do app, são levadas para o host de demonstração (que entra em `allowNavigation`). O revisor
não precisa de instrução especial e ninguém mais vê o desvio.

**Alternativa**: conta do Portal com artista e eventos inventados na produção (o artista só vê o que é
dele) e conta do Sistema com papel restrito. Mais barato, mas a conta do Sistema mostra dados reais e
evento inventado suja a agenda.

Desenho fechado só depois da resposta do dono; não trava as Entregas 1 e 2.

## D16 — Como se verifica

- `verify_386.py` contra `manto_386`: tudo que é servidor (23 cenários da spec), com o remetente do FCM
  trocado por um de mentira.
- Browser pane em 390×844: tela de destravar, oferta da entrada direta, "Sem conexão", exclusão, pedidos,
  política. O Browser pane não tem ponte nativa: as telas são abertas com um dublê de `@manto/nativo`
  ligado por `localStorage` (só em desenvolvimento).
- Roteiro de aparelho (`quickstart.md`): Android de verdade na Entrega 1, iPhone na Entrega 4. É portão:
  `tsc` limpo e tela no navegador não provam o app. Enquanto um item não for feito em aparelho, vira dívida
  no `docs/05`.
- `cd mobile && npm run typecheck` e `npm run build` para a casca; `gradlew assembleDebug` para o Android.

## D17 — Segredos e repositório

- `.gitignore` ganha: `*.jks`, `*.keystore`, `*.p8`, `*.mobileprovision`, `keystore.properties`,
  `local.properties`, `google-services.json`, `GoogleService-Info.plist`, `*.apk`, `*.aab`, `*.ipa`, e os
  diretórios de build de `mobile/android` e `mobile/ios`.
- `scripts/hooks/checar_segredos.py` ganha os mesmos nomes. Os arquivos do Firebase trazem chave `AIza…`,
  que o gancho já barra por conteúdo: ficam **fora do git**, copiados à mão para `mobile/android/app/` e
  `mobile/ios/App/App/` em cada máquina.
- `.claude/settings.json`: `Read` desses arquivos entra em `deny`.
- Chave de envio do Android, `.p8` e JSON da conta de serviço: gerenciador de senhas do dono.

## D18 — Casca antiga com tela nova

**Decisão**: a casca se identifica com `appendUserAgent: "MantoApp/<versão>"`. `@manto/nativo` expõe
`noApp()`, `versaoDaCasca()` e `temPlugin(nome)`; toda chamada a função do aparelho passa por
`temPlugin`. Função que a casca instalada não tem cai no comportamento do navegador ou some da tela
(FR-055). O servidor guarda `versao_casca` no aparelho, para saber quando uma versão antiga saiu de uso.

## D19 — Dívidas com data

- **Continuar logado ao trocar de celular** (Google Play, abril de 2027): API Restore Credentials, com
  código nativo e validação no servidor. Fora desta feature; entra no `docs/05` com a data.
- **Capturas do iPhone dobrável** (Apple, abril de 2027, para app feito com o SDK novo).
- **Limites de memória** do Google Play (15/02/2027): acompanhar no painel depois de publicar.

## D20 — Lista das lojas

Vira `checklists/lojas.md` no `/speckit-checklist`. Itens que nasceram da conferência e não estavam na
primeira pesquisa: login e cadastro dentro do app; contato dentro do app; rede só IPv6 (o app usa só nome
de domínio); nada de conteúdo digital à venda; nunca pedir distribuição privada na Apple; prova de que o
domínio é da empresa (Google, política de WebView); `PrivacyInfo.xcprivacy` do próprio app; duas chaves
APNs (teste e produção); canal e ícone de notificação no Android; transferência internacional de dados na
política (LGPD); teste da equipe só pelas faixas das lojas (verificação de desenvolvedor do Android no
Brasil desde 30/09/2026).

## D21 — Emenda da constituição (3.4.0)

No fechamento da Entrega 1: a Stack passa a citar a casca (`mobile/`) e o quarto pacote
(`@manto/nativo`); os Portões ganham o roteiro de aparelho e o `typecheck` da casca; Operação e Deploy
ganha "publicar o app não é push na main" (gerar, assinar, enviar à loja; versões antigas instaladas
convivem com backend novo); o Princípio XV ganha o tom das telas da casca (curto e neutro: serve à equipe
e ao artista). O ambiente passa a citar o Mac para a parte do iPhone.

## Notas de decisão a escrever (`docs/decisoes/`)

1. O app carrega o site de produção numa casca local (D1, D3, D4).
2. Entrada direta: segredo de aparelho trocado por sessão de cookie, sessão presa ao aparelho (D5 a D7).
   Liga-se à nota de 20/07/2026 (cookie, JWT descartado), que continua valendo.
3. Aviso nativo ao lado do Web Push, no mesmo público (D8 a D10). Liga-se à nota de 07/12/2026.
4. Publicar o app não é push na main (D17, D18, D21).
5. O portão do que é nativo é o roteiro de aparelho (D16).
6. Como a conta é excluída (D13) e o que o revisor vê (D15), na Entrega 3.
