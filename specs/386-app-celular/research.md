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

**Conferido no código da 9.2.0** (12/12): no Android, a ponte só passou a ser entregue às páginas de
`allowNavigation` nesta versão (issue #8661, fechada em 11/12; antes o plugin respondia "não implementado").
Nas duas plataformas, só o frame principal de origem `https` confiável fala com a ponte. A entrada de
`allowNavigation` é o host puro, sem esquema nem curinga. Nenhuma função do aparelho roda em iframe.

**A provar no protótipo** (roteiro em `mac.md`): os plugins respondem na página remota, Android e iPhone;
o cookie persiste entre aberturas, inclusive matando o app segundos depois do login; a tela de erro
aparece; a volta da página remota para a casca funciona.

**Volta para a casca**: por `window.location` (nunca por redirecionamento do servidor: no iPhone, 30x para
`capacitor://` falha). Não é caminho documentado. **Plano B escrito**: plugin local de um método que
recarrega a URL inicial (`bridge.reload()` no Android; `webView.load` da URL do servidor local no iPhone),
cerca de 30 linhas nativas.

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

**Corrida na ponte do Android, 9.2.0** (achada e medida pelo Mac, 14/12): o Capacitor entrega a mensagem
da página aos plugins antes de guardar o canal de resposta dela (`MessageHandler.java`), e a primeira
resposta rápida de uma página nova pode sair pelo canal da anterior e se perder, sem erro. Duas defesas: a
casca do Android aquece a ponte no início de cada página (7 falhas em 40 aberturas viraram 0 em 40), e
`@manto/nativo` dá prazo de 2,5 s às leituras de `Preferences`, com uma repetição. **Ao subir o
Capacitor**: reler `MessageHandler.java`, repetir a medida e a "Conferência da ponte" (inclusive num build
de release, que passa pelo R8).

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

**Decisão**: tabela nova `app_aparelhos` (uma linha por login com senha feito no app). O aparelho é
registrado **no próprio pedido de login** (campo `aparelho` opcional nos dois logins). Se a pessoa aceitar
a entrada direta, o app sorteia uma chave de 32 bytes e a guarda no cofre do aparelho; o segredo que vai ao
servidor sai dela (ver "Chave fixa no cofre", abaixo), e o servidor guarda só o SHA-256 do segredo. Na
abertura, o cofre só entrega a chave depois do rosto ou da digital, e o app troca o segredo por uma sessão
de cookie (`POST /api/app/entrar`).

Regras (revistas na revisão de segurança de 12/12, ver "Revisão do plano" no fim):
- **A sessão do app é presa ao aparelho**: o cookie leva o id da linha. A cada requisição, um
  `before_request` confere a linha; revogada, vencida ou de outro dono, a sessão é encerrada e a resposta
  é 401. É o que faz "trocar a senha tira os outros celulares" valer de verdade: hoje o cookie assinado
  sobrevive à troca de senha. Registrar no próprio login garante que não existe sessão do app sem linha.
- **Rotação a cada uso, com o próximo segredo gerado pelo app**: o app já tem guardado o sal do próximo
  segredo `N` e manda `{segredo: A, novo: N}`. O servidor troca num `UPDATE` só
  (`… WHERE segredo_hash = h(A)`). Repetir o mesmo par (resposta perdida, pedido duplicado) entra de novo
  sem girar. `A` já trocado apresentado com outro `N` é sinal de cópia: revoga o aparelho. Não há janela de
  tempo nem relógio, então perda repetida de resposta e pedidos simultâneos dão o mesmo resultado.
- **Login com senha sempre cria linha nova**: a linha ativa daquela instalação é revogada (`novo_login`),
  de quem for. Assim, quem roubou um segredo perde a sessão quando o dono entra de novo com a senha.
- **Ligar a entrada direta pede senha recente**: só nos 10 minutos seguintes a um login com senha
  (`session["senha_em"]`). Uma sessão roubada, ou aberta pelo próprio segredo, não consegue cunhar um
  segredo novo de 90 dias.
- **Validade**: 90 dias sem uso (`ultimo_uso_em`), renovada a cada uso.
- **Revogação**: "Sair" (só aquele aparelho; os dois logouts que já existem também revogam o aparelho da
  sessão); senha redefinida pelo Superadmin ou pelo link do e-mail, artista bloqueado ou excluído (todos);
  senha trocada pela própria pessoa (todos **menos** o aparelho de onde ela trocou). Usuário desativado ou
  sem acesso é recusado na conferência, sem gravar nada.
- **Resposta única**: toda recusa responde 401 com o mesmo corpo. Limite de 60 por minuto por IP: com 256
  bits o limite não protege contra adivinhação, só contra abuso, e rede de evento divide o mesmo IP.
- **Um celular, uma conta por vez**: a casca gera um `instalacao_id`; índice único parcial garante uma
  linha ativa por instalação.

**Por quê não JWT / Bearer**: a decisão da 144 descartou, e o motivo continua: as imagens em `<img>` só
autenticam por cookie. O segredo não substitui o cookie; ele o reabre.

**Descartado**: tornar o cookie da equipe permanente e usar a biometria só como trava de tela (não dá
revogação por aparelho nem por troca de senha); guardar o segredo em texto puro (os outros tokens do banco
estão assim, mas este vale 90 dias); passar o segredo pela URL (fica em histórico).

**Cofre preso à biometria pelo sistema do celular** (conferido no código do plugin, versão 9.0.0):
`setCredentials({ accessControl: BIOMETRY_CURRENT_SET })` grava e `getSecureCredentials()` lê. No iPhone é um item
do Keychain com controle de acesso; no Android, uma chave do Keystore que só abre com o `BiometricPrompt`.
O `getCredentials` comum não enxerga o item. Consequências:
- um script rodando na página não lê o segredo sem a pessoa pôr o rosto ou o dedo;
- **celular sem rosto nem digital não tem entrada direta** (o cofre protegido não aceita o código do
  aparelho no iPhone). A spec dizia "ou o código do aparelho"; mudou (FR-007);
- a conferência e a leitura são um ato só: não existe `verifyIdentity` seguido de leitura;
- biometria recadastrada no aparelho invalida o item (erro 21): o app trata como recusa e pede a senha.
  Isso só vale com `BIOMETRY_CURRENT_SET`: o protótipo do Mac (14/12) mostrou que com `BIOMETRY_ANY`,
  que este plano usava, rosto ou digital nova **não** invalida nada. Ficou `CURRENT_SET`: quem cadastra
  o próprio dedo no celular de outra pessoa não herda a entrada direta. O código de erro exato em cada
  plataforma depois do recadastro ainda se prova em aparelho;
- o cofre do iPhone aceita gravar sem biometria cadastrada (visto no simulador): a regra acima não
  depende da recusa do cofre, e sim de `isAvailable()` conferido antes de oferecer e antes de ligar.

**Chave fixa no cofre, segredos derivados** (decidido na implementação, 12/12; substitui o "par no
cofre" que este plano descrevia): o cofre guarda **uma chave** de 32 bytes, que não muda enquanto a entrada
direta estiver ligada. Os segredos saem dela: `segredo = HMAC-SHA256(chave, sal)`. Os dois sais (o do
segredo vigente e o do próximo, já sorteado) ficam em `Preferences["manto.sais"]`, fora do cofre: sem a
chave não servem para nada. O servidor não mudou: continua recebendo dois segredos de 43 caracteres.
- **Por quê**: no Android, gravar no cofre preso à biometria também pede o rosto ou a digital. Com o par
  no cofre, cada abertura leria e depois gravaria: dois pedidos seguidos. Com a chave fixa, a abertura só
  lê (um pedido) e a troca regrava só os sais. O cofre é gravado uma vez, ao ligar.
- **A cópia continua aparecendo**: o sal do próximo segredo é sorteado, não calculado. Quem copiar a chave
  e os sais faz uma troca igual à do dono (o servidor aceita o par repetido); na seguinte, cada um sorteia
  um sal diferente, o segundo a chegar apresenta um segredo já trocado com outro `novo`, e o servidor
  revoga o aparelho.
- **O que piora**: a chave não gira. Quem a obtiver uma vez (teria de vencer o cofre do celular) e voltar
  a ler as preferências refaz o segredo da vez, até o dono entrar com a senha (linha nova) ou religar a
  entrada direta (chave nova). Antes, cada segredo era independente do anterior.
- **Descartado**: `authValidityDuration` (a chave do Keystore fica aberta por alguns segundos depois de uma
  conferência) para ler e gravar com um pedido só: dependia de prova em aparelho e de um tempo arbitrário.
  Trocar o segredo só uma vez por semana (o antigo plano B): enfraquece a detecção de cópia.
- **A provar no protótipo** (prova 7 do `mac.md`): a leitura mostra um pedido só; a gravação, ao ligar,
  mostra no máximo um; o `getCredentials` comum não enxerga a chave.

Com o cofre preso à biometria, a rotação é a segunda barreira, não a primeira.

Dívida registrada: `Content-Security-Policy` no HTML das SPAs.

**Script de terceiros nunca roda dentro do app**: a vitrine pública (`/catalogo`) é servida no mesmo host
e carrega o pixel da Meta (`frontend/apps/public/src/lib/pixel.ts`). `allowNavigation` libera por host,
não por caminho, então dentro do app esse script teria a ponte nativa e o cofre. Duas travas: todo link
para a vitrine sai por `abrirFora()` (D11), e o carregador do pixel não faz nada quando o navegador se
identifica como o app.

**Dois defeitos antigos que o segredo de 90 dias tornaria graves**, corrigidos nesta feature:
- o artista troca a própria senha sem informar a atual (`portal_account_ops.change_password`). Passa a
  exigir a senha atual quando `must_change_password` é falso; o fluxo do primeiro acesso não muda;
- `/portal/photo` lê `session["talent_id"]` sem passar por `current_talent()`, então o bloqueio do artista
  não o alcançaria. Passa a usar `current_talent()`.

Ficam como dívida no `docs/05`: trocar o e-mail de contato do artista sem pedir a senha (o link de
redefinição vai para esse e-mail); sessão de navegador que sobrevive à troca de senha; `beta` na lista de
origens do CORS (`render.yaml`), host desativado, que sai no mesmo commit do `render.yaml` desta feature.

## D6 — Onde roda a conferência do rosto

**Decisão**: nas próprias SPAs, pelo `@manto/nativo`, antes de desenhar qualquer rota. A casca só escolhe
o lado e confere a rede.

**Por quê**: o pedido de troca precisa ser de mesma origem (o cookie nasce `Lax`), então quem faz o `POST`
é a página do site. Rodando ali, o segredo nunca passa por URL, há um prompt só, e a correção de um defeito
na entrada sai por deploy, sem loja. A mesma tela serve para a sessão que cai no meio do uso.

**Como**: na abertura a frio, com a entrada direta ligada e sem a marca "destravado neste processo"
(`sessionStorage`), a SPA mostra a tela de destravar, lê a chave do cofre (é a leitura que pede o rosto ou
a digital), deriva o segredo vigente e o próximo, troca e, com a resposta, regrava os sais. Ao voltar do
segundo plano depois de 5 minutos, a tela cobre o que estava aberto (sem desmontar) e faz o mesmo de novo.
"Entrar com a senha" encerra a sessão antes de mostrar o login, para o cookie vivo não furar a trava.

**Os sais guardam o par** `{ a: vigente, n: próximo }` (`Preferences["manto.sais"]`; ver "Chave fixa no
cofre", na D5): o próximo já nasce sorteado, então não há gravação antes da troca. Se a gravação de depois
falhar, os sais antigos ficam e a abertura seguinte repete a mesma troca, que o servidor aceita.

**Erro não é recusa**: 429, 5xx e falha de rede na troca mostram "Tentar novamente" e mantêm a chave e os
sais como estão (repetir o mesmo par é seguro). Só o 400 e o 401 apagam a chave e levam à senha; nesse
caso a oferta volta no login seguinte (quem desligou pelo menu não a recebe de novo).

## D7 — Cookie da sessão do app tem validade

**Decisão**: ao registrar o aparelho e ao entrar pelo segredo, `session.permanent = True` (31 dias
deslizantes, como o artista já tem). O login pelo navegador não muda. Com a entrada direta **ligada**, a
sessão vale no máximo 12 horas desde a última conferência (`session["app_em"]`, conferido no mesmo
`before_request`): passado isso, o cookie sozinho não entra, e o app troca o segredo de novo.

**Por quê**: cookie sem validade pode sumir quando o Android encerra o app (FR-015). Com validade,
dispensa `CapacitorCookies: { disabled: true }`. O teto de 12 horas existe para a biometria não ser só uma
trava de tela: quem escolheu a entrada direta não deixa no aparelho um cookie que vale um mês.

**A WebView do Android grava os cookies em disco só de tempos em tempos** (perto de 30 segundos; protótipo
do Mac, 14/12): app encerrado logo depois do login perdia a sessão nova, e depois de um "Sair" podia
voltar o cookie anterior. Duas medidas na casca: `CookieManager.flush()` no `onPause`, e um plugin local
de um método (`MantoCookies.flush()`), que `@manto/nativo` chama depois de entrar e de sair. O cookie
antigo que volte não entra: o "Sair" cancela o aparelho no servidor, e a sessão do app é conferida contra
essa linha a cada requisição (D5).

**Backup do iPhone** (limite conhecido; decidir antes do envio à Apple): o Android desligou o backup do
app, o iPhone não tem como. Um `manto.instalacao_id` restaurado em outro iPhone faz o login com senha de um
aparelho derrubar a sessão do outro (`registrar` revoga a linha da instalação). Falha para o lado seguro, e
o caso comum é troca de celular. Saída desenhada, a provar em aparelho: guardar o `identifierForVendor`
junto do id e, se mudou, apagar as chaves `manto.*`, limpar os cookies e gerar id novo.

**"Sair" sem rede**: a página não consegue apagar o cookie (é `HttpOnly`) e o servidor não ficou sabendo.
`sairDoApp()` marca `Preferences["manto.sair_pendente"]`, e as SPAs concluem o encerramento antes de
abrir qualquer tela (`prepararAbertura`); enquanto o servidor não responder, mostram "Sem conexão".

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

**O que o iPhone exige a mais** (guia oficial do Capacitor, conferido em 12/12): o plugin entrega o token
da Apple, não o do FCM. Para receber o do FCM é preciso o SDK do Firebase no projeto do Xcode e um trecho
de Swift escrito à mão no `AppDelegate` (configurar o Firebase, entregar o token da Apple a ele e repassar
o token do FCM ao Capacitor), mais `FirebaseAppDelegateProxyEnabled = false` no `Info.plist`; sem esta
última linha o registro nunca acontece e não dá erro. É trabalho da sessão do Mac, na Entrega 2.

**Toque no aviso com o app fechado**: o evento fica guardado e vai para o primeiro que escutar, mesmo
depois das navegações da abertura. Por isso a casca nunca escuta: quem escuta é a SPA.

**Número no ícone**: o plugin não tem como ajustar. O servidor manda o número no próprio aviso do iPhone,
e abrir o app limpa os avisos entregues. Android: canal `avisos` criado pelo app e ícone próprio declarado
no manifesto.

## D9 — Público `portal` e os avisos do artista

**Decisão**: público novo `K.PUBLICO_PORTAL`. `despachar_para_artistas(talent_ids, aviso)` entrega aos
aparelhos do app ligados a esses artistas. Três avisos: convite (novo e lembrete), alteração do evento,
remoção da escala. Texto neutro, sem valor, CPF nem cliente (FR-030, Apple 4.5.4). O e-mail não muda.

**Onde disparar**: num ponto só por tipo, dentro das funções de e-mail que já existem
(`app/email_service.py`: `send_invite_email` :281, `send_invite_reminder_email` :343,
`send_event_changed_email` :447, `send_removal_email` :413). Elas já são chamadas dos doze lugares certos
(`casting_ops`, `event_ops.notify_accepted_roles`, `hora_extra_ops`, `cancel_ops`, `invite_reminders`), na
thread do `send_async` ou depois do commit, e já carregam as regras de quando avisar (convite recusado,
vaga de presença, evento cancelado). O aviso sai mesmo com o e-mail suprimido ou sem e-mail cadastrado.
Três desses chamadores disparam antes do commit de quem chama (`notify_accepted_roles`, a remoção em
`assign_role`, o lembrete): o aviso herda o comportamento do e-mail, que já é assim.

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
| Imprimir ficha de figurino (`window.open` de uma página do Flask, 2 pontos) | botão escondido no app, com a dica de imprimir pelo computador |
| `navigator.clipboard` chamado direto em 7 telas (já existe `lib/clipboard.ts`) | todas passam pelo helper, com o plugin se o WebView recusar |
| `navigator.share` do visualizador de arquivo, com `<a download>` de reserva | `baixarOuCompartilhar` |
| Erro de rede em `/api/auth/me` vira "deslogado" na SPA interna (`useAuth.ts:33`) | só o 401 desloga; o resto mostra "Sem conexão" (o Portal já faz assim) |
| O Portal não tem "Minha conta" (só `/perfil` e "Sair" no cabeçalho) | página nova `/conta`: Privacidade, Fale com a Manto, Excluir minha conta, Sair |
| `estaComoAppInstalado()` | passa a responder verdadeiro também no app |
| Textos "navegador", "aba", "Tela de Início" | texto do app (Princípio XV) |
| Web Push (`PushManager`) | ramo nativo em `lib/avisos.ts` |

**Câmera** (corrigido pela leitura do código do Capacitor): no Android, `<input type="file">` sem `capture`
abre só o seletor de arquivos, e com `capture` abre direto a câmera, sem escolha. Nenhum dos muitos campos
de arquivo do sistema tem `capture`. Em vez de mexer em cada tela, `@manto/nativo` liga um ponto único
(`ligarEscolhaDeCamera`): no app Android, o toque num campo de arquivo que aceita imagem abre uma folha
"Tirar foto" ou "Escolher arquivo"; "Tirar foto" reabre o mesmo campo com `capture`. No iPhone o seletor
do sistema já oferece as duas coisas. Sem plugin de câmera e sem permissão `CAMERA` no manifesto.

**Microfone e localização**: mantêm a API do navegador. Android: `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS`,
`ACCESS_COARSE_LOCATION` e `ACCESS_FINE_LOCATION` no manifesto. iPhone: `NSMicrophoneUsageDescription`,
`NSLocationWhenInUseUsageDescription`, `NSFaceIDUsageDescription` e `NSCameraUsageDescription` (o seletor
de arquivos oferece a câmera). No iPhone o pedido de localização pode aparecer duas vezes (do sistema e da
página): a provar no aparelho.

**Voltar do Android**: sem ninguém escutando, o Capacitor volta na história e, na primeira tela, não faz
nada (o app não fecha). `@manto/nativo` registra o gesto: volta se houver para onde, senão minimiza o app.
A casca navega com `location.replace()`, para a primeira tela do site não ter a casca atrás dela.

**Bordas**: `viewport-fit=cover` nos dois `index.html` (a 385 já traz) e `env(safe-area-inset-*)`; na
configuração do Capacitor, `plugins: { SystemBars: { initialViewportFitValueHint: 'cover' } }` (na 9.2 a
opção mora em `SystemBars`, não em `android`; corrigido pelo protótipo). `insetsHandling` fica no padrão:
as SPAs não leem `--safe-area-inset-*`. Sem o plugin de barra de status, que não vale mais no Android 15
em diante.

**Tela de abertura**: fica o padrão (some sozinha em meio segundo). Com `launchAutoHide: false`, uma página
remota que não carrega deixaria a tela de abertura presa para sempre. Para não haver branco entre a
abertura e a casca, `backgroundColor: '#121016'` na configuração do Capacitor, a mesma cor no fundo da
abertura do sistema e no primeiro desenho da casca.

**Ícones das barras do sistema**: o padrão segue o tema do aparelho, e o tema da tela é escolha da pessoa
(`ThemeSwitch`). `@manto/nativo` chama `SystemBars.setStyle` na partida e a cada troca de tema
(`barras.ts`): `DARK` na tela escura, `LIGHT` na clara. É plugin do núcleo do Capacitor.

**Câmera no Android**: o manifesto declara `<queries>` com `android.media.action.IMAGE_CAPTURE`; sem isso
o campo com `capture` abre o seletor de fotos em vez da câmera (protótipo). A casca não declara a
permissão `CAMERA`.

## D12 — Sem conexão e servidor em deploy

**Decisão**: três camadas. (1) A casca confere a rede antes de navegar e mostra "Sem conexão". (2)
`server.errorPath` aponta para uma página local simples, para falha de carregamento do documento. (3) Nas
SPAs, erro de rede ou 502 em `/api/auth/me` deixa de ser tratado como "deslogado" na SPA interna (o portal
já faz certo) e mostra "Sem conexão, tentar novamente".

**Por quê**: no iPhone o `errorPath` não dispara por status HTTP (no Android dispara para qualquer 400 ou
mais do documento principal), e nas duas plataformas ele só vale para o documento principal. O 502 da
janela de deploy do backend tem de ser tratado dentro das SPAs.

**502 do documento no iPhone** (confirmado no protótipo: a pessoa fica na página de erro do servidor, sem
volta): antes de navegar, a casca pede a raiz do site pelo HTTP nativo (`CapacitorHttp`), com prazo de 5
segundos. Status 500 ou mais: mostra "O sistema não respondeu" com "Tentar novamente" e não navega. Sobra
o carregamento inteiro no meio do uso que pegue um 502 (raro; vira dívida).

**Texto da página de erro**: "Não foi possível abrir a Manto" e "Confira a internet e tente novamente." No
Android ela aparece também para 404 e 5xx do documento, e "Sem conexão" seria mentira para quem está com a
internet boa.

**A página de erro é HTML puro**: no Android ela não tem acesso aos plugins. "Tentar novamente" é um link
para a casca, que confere a rede e navega de novo. No iPhone o código não filtra o tipo de erro: uma
navegação cancelada pode cair nela (a provar no aparelho).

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

Cuidados que a revisão de segurança acrescentou:
- o pedido da página pública **nunca** bloqueia acesso nem é ligado sozinho a uma ficha: qualquer um pode
  digitar o CPF de outra pessoa. Ele fica sem dono até o Superadmin conferir; `concluir` só roda em pedido
  com dono (o do app, ou o da página depois de ligado à ficha pelo Superadmin);
- a página pública valida o formato, não repete pedido aberto com a mesma identificação e tem teto diário;
- `recusar` desfaz o bloqueio do artista;
- a confirmação por senha tem limite de tentativas próprio (5 por minuto por conta).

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

- `verify_386.py` contra `manto_386`: tudo que é servidor (29 cenários da spec, 9 que devem falhar), com o
  remetente do FCM trocado por um de mentira. O limite de tentativas fica desligado no verify e é ligado só
  nos cenários que o provam.
- Browser pane em 390×844: tela de destravar, oferta da entrada direta, "Sem conexão", exclusão, pedidos,
  política. O Browser pane não tem ponte nativa: as telas são abertas com um dublê de `@manto/nativo`
  ligado por `localStorage` (só em desenvolvimento).
- Roteiro de aparelho (`quickstart.md`): Android de verdade na Entrega 1, iPhone na Entrega 4. É portão:
  `tsc` limpo e tela no navegador não provam o app. Enquanto um item não for feito em aparelho, vira dívida
  no `docs/05`.
- `cd mobile && npm run typecheck` e `npm run build` para a casca; `gradlew assembleDebug` para o Android.
  Rodam no Mac (ver "Quem faz o quê" no `plan.md`); nesta máquina não há ferramentas de Android.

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

## Revisão do plano (12/12/2026)

Três leituras independentes antes das tarefas. O que cada uma mudou já está aplicado nas decisões acima;
aqui fica o registro do que foi achado, para ninguém desfazer.

**Segurança** (leitura do código de sessão, login e senha em `98efce6c`):

| Achado | O que mudou |
|---|---|
| "O segredo anterior vale 10 minutos" falhava de três jeitos: dois pedidos simultâneos, duas respostas perdidas seguidas (cancelava o aparelho de quem só estava no elevador) e dez minutos de porta aberta para uma cópia | O app gera o próximo segredo; a troca é um `UPDATE` condicional; repetir o par é aceito; não há relógio (D5) |
| Erro de banco na conferência por requisição deslogaria todo mundo de uma vez | Erro vira 503 sem tocar no cookie; só linha lida e reprovada encerra a sessão |
| A conferência no `api_bp` não cobriria `/uploads` nem `/portal/photo` | É `before_request` do app, antes dos outros, e lê o dono direto do cookie |
| Qualquer sessão cunhava um segredo de 90 dias (cookie roubado virava acesso permanente) | Ligar a entrada direta exige login com senha nos últimos 10 minutos |
| Registrar o aparelho num pedido separado deixava uma janela com sessão do app sem linha | O aparelho nasce no próprio login |
| Com a entrada direta ligada, o cookie de 31 dias furava a biometria | Teto de 12 horas sem nova conferência (D7) |
| 10 por minuto por IP travava a equipe inteira numa rede de evento | 60 por minuto; 429 não apaga o segredo |
| Artista trocava a senha sem a atual; a foto do Portal ignorava o bloqueio | Corrigidos nesta feature |
| Página pública de exclusão bloquearia a conta de terceiros | Pedido da página nunca bloqueia nem se liga sozinho a uma ficha (D13) |
| A vitrine pública roda script de terceiros no mesmo host | Sai do app por `abrirFora`; o pixel não carrega dentro do app |

Conferido e mantido: SHA-256 sem sal (o segredo tem 256 bits de acaso); segredo só no corpo do pedido;
`session.clear()` antes de abrir a sessão; resposta única para toda recusa.

**Capacitor** (documentação da versão 9 e código da tag 9.2.0): cofre preso à biometria existe (D5);
`<input type="file">` do Android não oferece a câmera (D11); o voltar do Android não fecha o app e cairia
na casca (D11); a ponte em página remota só existe a partir da 9.2.0 (D1); o iPhone pede Swift escrito à
mão para o FCM (D8); a tela de abertura não pode depender da página remota (D11); a página de erro não tem
plugins no Android (D12).

**Mapa do código**: doze pontos de e-mail ao artista, reduzidos a quatro funções (D9); o Portal não tem
"Minha conta" (D11); a SPA interna trata erro de rede como "deslogado" (D11); imprimir ficha é página do
Flask, não `window.print` (D11); a 385 toca os mesmos arquivos de moldura e entra antes do trabalho de tela.

**Lojas**: faltava "Denunciar um conteúdo ou uma pessoa" dentro do app, exigido pelo Google para app com
conteúdo de usuário mesmo sendo interno (FR-056, CHK067).
