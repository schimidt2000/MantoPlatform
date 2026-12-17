# Protótipo de risco — 386 (sessão do Mac)

Roteiro: [mac.md](mac.md). Este arquivo é escrito pela sessão do Mac; a sessão do Windows responde na
seção "Resposta do Windows".

## Passo 0 — a máquina (14/12/2026)

| Item | Valor |
|---|---|
| Chip | Apple M1 Pro (Apple Silicon) |
| macOS | 27.2.1 (build 26B131) |
| Xcode | **não instalado** — só as Command Line Tools (`/Library/Developer/CommandLineTools`); `xcodebuild` e `simctl` indisponíveis |
| Node | v24.14.0 (npm 11.9.0) |
| Java padrão | Oracle JDK 24 (não serve para o Gradle) |
| JDKs instalados | 24 (Oracle), **21.0.6 (Temurin)**, 17.0.14 (Oracle), 11 (Corretto) |
| Android Studio | 2026.2, em `/Applications`; o JDK que ele traz (`jbr`) é o 25.0.3, que não serve para o Gradle |
| Kit do Android | `~/Library/Android/sdk`: plataformas 28, 36 e 37.0; build-tools 35 e 36; imagem `android-37.0 google_apis_playstore`; emuladores existentes só Android 9 e 10 (de outro projeto) |
| git / gh | git 2.39.5; gh 2.103.0, logado como o dono |
| python3 | 3.14.0; gancho de segredos instalado em `.git/hooks/pre-commit` |

Conclusão: chip da Apple, segue a linha Capacitor `9.2.x` (D2) **assim que o Xcode 27 estiver
instalado**. Para o Gradle, `JAVA_HOME` aponta para o Temurin 21 já instalado (nada a baixar). Falta
criar um emulador Android novo (API 36 ou 37) para o protótipo.

Atualização (14/12): Xcode **27.2** (27B52) instalado pelo dono, licença aceita. O `xcode-select` ainda
aponta para as Command Line Tools; até o dono rodar `sudo xcode-select -s
/Applications/Xcode.app/Contents/Developer`, os comandos usam `DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer`.

## Passo 1 — montagem do protótipo

Versões fixadas (exatas): `@capacitor/core`, `cli`, `android`, `ios` **9.2.0**; `@capacitor/app` 9.0.2;
`@capacitor/preferences` 9.0.2; `@capgo/capacitor-native-biometric` **9.0.1** (saiu em 13/12, um dia
depois da conferência da 9.0.0); Vite 8.4.3; TypeScript 5.9 (a 7.x, que é a nova, ficou de fora: troca de
compilador não é assunto do protótipo).

O que existe:

- `mobile/`: a casca (`index.html` com dois botões, `src/main.ts`, `offline.html` em HTML puro) e
  `capacitor.config.ts`. `android/` e `ios/` gerados por `npx cap add`. Alvo do Android: compileSdk e
  targetSdk **37**, minSdk 26, Gradle 9.8.2.
- `mobile/prototipo/`: o site de teste, com `package.json` próprio e a própria cópia de
  `@capacitor/core` e dos três plugins (Vite empacota), mais `servidor.mjs` (Node puro, HTTPS).
- Certificado: uma CA local gerada no Mac (`mobile/prototipo/certs/`, fora do git). O Android confia nela
  só em build de depuração (`network_security_config.xml`, `<debug-overrides>`); o simulador do iPhone
  recebe a CA por `simctl keychain add-root-cert`.

Achados da montagem (antes de rodar em aparelho):

| Achado | Consequência |
|---|---|
| Na 9.2 `initialViewportFitValueHint` não existe em `android: {}`: fica em `plugins.SystemBars` (o `tsc` recusa a forma do plano) e só vale no Android | Corrigir a D11 e o item 12: `plugins: { SystemBars: { initialViewportFitValueHint: 'cover' } }`. Existe também `SystemBars.insetsHandling` (`native` padrão, `css` injeta `--safe-area-inset-*`) |
| No Android a ponte é entregue à página remota pela regra de origem `https://<host>` (`Bridge.setAllowedOriginRules`), **sem porta**. No iPhone, `isTrusted` compara só o host (o código anota que a porta entra na 10) | O servidor de teste tem de responder na 443. Em produção não muda nada (o site já é 443) |
| No Android, se a WebView recusar qualquer regra de origem, a 9.2 volta a entregar a ponte só à casca, com um aviso no log ("Invalid url, using fallback") | Uma entrada malformada em `allowNavigation` derruba a ponte da página remota sem erro visível. A casca deve conferir na abertura se `Capacitor.isPluginAvailable` responde na página remota (a SPA, via `temPlugin`) |
| O macOS só deixa usuário comum abrir a 443 em todas as interfaces (`0.0.0.0`), não em `127.0.0.1` | O servidor de teste escuta em todas e derruba qualquer conexão que não venha do próprio Mac (conferido: a pedida pelo IP da rede local é recusada) |
| `sdkmanager` está obsoleto no kit novo: é a ferramenta `android sdk install` (Android CLI) | Atualizar o `quickstart.md` parte A quando falar de instalar pacotes |
| O build do Gradle baixou sozinho a plataforma 37.0 revisão 2 | Sem impacto; registrado porque foi download sem pedido |
| A imagem do emulador Android 37 estava com a instalação interrompida (pasta vazia) | Baixada de novo com o "pode" do dono |
| iPhone: compila para o simulador com o plugin de biometria 9.0.1 (Swift Package Manager, sem CocoaPods) | Metade da prova 7 ("instala e compila") passa no iPhone |
| Android: `assembleDebug` passa com JDK 21 (Temurin) | Metade da prova 7 passa no Android |

Achados que só apareceram ao rodar (correções já aplicadas em `mobile/android`):

| Achado | O que mudou |
|---|---|
| Android 17 (alvo 37): o app não alcança endereço de rede local (o 10.0.2.2 do servidor de teste) sem `ACCESS_LOCAL_NETWORK`, que é permissão pedida em tempo de uso. A navegação caiu em `offline.html` sem nenhuma requisição chegar ao servidor | `ACCESS_LOCAL_NETWORK` no manifesto e concedida no emulador com `pm grant`. **Só serve para desenvolvimento**: a produção é host público e não precisa dela. A casca de verdade não declara essa permissão; o `MANTO_HOST` local do `quickstart.md` passa a exigir o `pm grant` ou o pedido em tempo de uso |
| Android: a WebView grava cookies em disco de tempos em tempos (cerca de 30 s). Cookie gravado e app encerrado 1 s depois: o cookie novo some. Pior: depois de "apagar e gravar de novo", com o app em segundo plano e encerrado em 1 s, voltou o cookie **anterior**. Um "Sair" seguido de fechar o app pode ressuscitar a sessão | `MainActivity.onPause()` chama `CookieManager.getInstance().flush()`. Com isso, segundo plano e encerramento 1 s depois passou 2 de 2. Ainda perde se o app for morto **na frente** (`force-stop` com o app aberto), o que só acontece com travamento ou o sistema matando o app aberto. Ver "Pedidos" |
| Android: `<input type="file" capture>` abria o seletor de fotos, não a câmera. O Capacitor confere `resolveActivity(ACTION_IMAGE_CAPTURE)`, que do Android 11 em diante devolve `null` sem a declaração `<queries>` | `<queries><intent><action android:name="android.media.action.IMAGE_CAPTURE"/></intent></queries>` no manifesto. Com isso, o campo com `capture` abre a câmera direto |

Certificado do servidor de teste (para outra máquina repetir): gerar uma CA e um certificado com
`subjectAltName=IP:127.0.0.1,IP:10.0.2.2` em `mobile/prototipo/certs/` (fora do git), copiar a CA para
`mobile/android/app/src/main/res/raw/manto_prototipo_ca.pem` (fora do git pelo `*.pem` da raiz) e, no
simulador, `xcrun simctl keychain <aparelho> add-root-cert ca.pem`. Servidor: `cd mobile/prototipo && npx
vite build && node servidor.mjs` (porta 443).

## Passo 1 — resultado das provas (14/12/2026)

Aparelhos: **iPhone 18 Pro, simulador iOS 27.2** e **Pixel 8, emulador Android 17 (API 37, Google Play,
arm64)**. Build de depuração. O Mac ficou muito carregado durante as provas (carga entre 20 e 50, com o
Spotlight indexando o Xcode), e o emulador travou três vezes; os tempos medidos são piores que num aparelho.
Sem acesso ao painel do simulador (o dono estava fora), as provas rodaram por uma fila de comandos no
servidor de teste: a casca e a página consultam `/api/comando` e "tocam" no botão; o resultado de cada uma
vai para o log do servidor. No Android, os toques que precisam de gesto real foram feitos com
`adb shell input tap` e a página foi lida pela depuração da WebView.

| # | iPhone (simulador) | Android (emulador) |
|---|---|---|
| 1 | **Passou.** Página remota: `App.getInfo()` em 3 ms, `Preferences.get()` em 3 ms; os três plugins `isPluginAvailable = true` | **Passou** (depois da permissão de rede local, ver acima). `App.getInfo()` 3 ms, `Preferences` 5 ms |
| 2 | **Passou nos dois sentidos**: a página leu `manto.teste.casca` gravado pela casca; a casca leu `manto.teste.site` gravado pela página | **Passou nos dois sentidos** |
| 3 | **Passou.** UA termina com `MantoApp/0.0.1`. Há **dois espaços** antes (`Mobile/15E148  MantoApp/0.0.1`): o Capacitor já põe um espaço e o `appendUserAgent` também. Nota: o UA diz `iPhone OS 18_7` num iOS 27 (o sistema congela a versão); não usar o UA para versão do sistema | **Passou**, também com dois espaços. O UA diz `Android 10; K` (UA reduzido do Chrome) |
| 4 | **Passou.** Cookie com `Max-Age` sobreviveu ao encerramento forçado feito 9 s **e** 1 s depois de gravado | **Falhou como estava; passou com correção.** Ver o achado do `flush` acima. Encerrado com 35 s de espera: passou. Em segundo plano e encerrado em 1 s: passou 2 de 2 com o `flush` no `onPause`. Encerrado na frente em 1 s: perde |
| 5 | Servidor fora: **cai em `offline.html`** (captura `ios-05a`). **502: o `errorPath` não dispara**; aparece a página de erro do próprio servidor, sem caminho de volta para a casca (captura `ios-05b`), como a D12 previa. "Tentar novamente" **não testado** no iPhone (precisa de toque real) | Servidor fora: cai em `https://localhost/offline.html`. "Tentar novamente" (`href="/index.html"`) volta para a casca, e a casca entra de novo. **502: também cai em `offline.html`** (no Android o `errorPath` dispara para status de erro do documento) |
| 6 | **Passou.** `location.href = 'capacitor://localhost/'` carrega a casca (223 ms) | **Passou.** `location.href = 'https://localhost/'` carrega a casca. Com `href` a página do site fica atrás na história (`history.length` 2); o voltar na casca não voltou para ela. Usar `location.replace` também na volta |
| 7 | **Instala e compila: passou.** Sem rosto cadastrado, `isAvailable` diz `false` (erro 3), mas **`setCredentials(BIOMETRY_ANY)` gravou e `getSecureCredentials()` devolveu a chave sem pedir nada**. Com rosto cadastrado: gravar não pede nada (0 pedidos), `getCredentials` comum **não** enxerga o item (passou), mas `getSecureCredentials` devolveu em 6 ms **sem pedir o rosto**. O plugin grava o item com `SecAccessControl .biometryAny` (conferido no código, `storeProtectedCredentials`): **o simulador não aplica a trava do Keychain**. A contagem de pedidos no iPhone e o comportamento sem biometria **só se provam em aparelho** | **Instala e compila: passou.** Sem biometria: `isAvailable` `false` (erro 3, `deviceIsSecure: false`), `setCredentials` recusa com "Biometric crypto object unavailable" (35 s, no emulador lento). Com PIN e digital: **gravar = 1 pedido**, **cada leitura protegida = 1 pedido**, `getCredentials` comum não enxerga o item ("No credentials found"). É o que a D5 espera. Erro 21: ver abaixo |
| 8 | **Passou** com link na mesma janela: o app abriu o Safari e ficou no site. Com `_blank` acionado **por script** nada abriu (provável bloqueio de janela sem gesto do usuário); **falta repetir com toque real** | **Passou** nos dois (mesma janela e `_blank`): abrem o Chrome, o app fica no site |
| 9 | Não se aplica | **Passou.** Com `location.replace` na casca, a primeira tela do site tem `history.length` 1. Sem listener, o voltar na primeira tela **não faz nada** (o app não fecha e não cai na casca). Com o listener `backButton` da página: volta com `canGoBack: true` (pushState → popstate) e, na primeira tela, `canGoBack: false` → `App.minimizeApp()` minimiza. O mesmo com a tecla e com o gesto de borda (voltar preditivo do Android 17) |
| 10 | **Não testado** (precisa de toque real no simulador) | Sem `capture`: seletor de fotos do sistema, sem câmera (como a D11 previa). Com `capture`: abria o seletor de fotos (falha); **com o `<queries>` abre a câmera direto**. Trocar o atributo por script e chamar `click()` dentro do mesmo toque real: **abre a câmera** |
| 11 | Sem plugin de abertura: cerca de **1,2 s de tela preta** (tela de abertura do sistema) e **0,6 s de branco** (WebView antes de pintar) até a casca aparecer (`ios-11-abertura-quadros.png`, 10 quadros por segundo) | Cerca de **1,3 s** de tela de abertura do sistema (ícone) e **0,5 s de branco** até a casca (`android-11-abertura-quadros.png`). A abertura **não** depende da página remota: some sozinha |
| 12 | `top` 62 px, `bottom` 34 px (iPhone 18 Pro, 402×874). As variáveis `--safe-area-inset-*` não existem (só com `insetsHandling: 'css'`, que é do Android) | `top` 51 px; `bottom` **24 px com gesto** e **48 px com três botões** (Pixel 8, 411×914). As variáveis `--safe-area-inset-*` também não existem com o padrão `native` |

**Erro 21 (biometria trocada)**: no Android, o plugin só cria a chave com
`setInvalidatedByBiometricEnrollment(true)` quando o `accessControl` é `BIOMETRY_CURRENT_SET` (1)
(`AsymmetricSecureDataHelper.java`, linha 160); com `BIOMETRY_ANY` (2), cadastrar outra digital **não**
invalida a chave e não há erro 21. No iPhone, `.biometryAny` também sobrevive a rosto novo, e
`.biometryCurrentSet` não. A tentativa de cadastrar a segunda digital no emulador não abriu a tela de
cadastro (duas tentativas); fica para o aparelho. **Isso contradiz a D5** ("biometria recadastrada invalida
o item (erro 21)"): ver "Pedidos".

Ainda falta, e só se faz com toque ou aparelho de verdade:

- iPhone: "Tentar novamente" da `offline.html`; link `_blank` com toque; prova 10 inteira;
- iPhone de verdade: prova 7 inteira (contagem de pedidos de Face ID, sem biometria, rosto trocado);
- Android de verdade: prova 7 com digital trocada; prova 4 repetida (o emulador não mede bem o tempo de
  gravação em disco).

## Pedidos para a sessão do Windows

1. **Cookie no Android (D7, contracts §4)**: decidir se o `flush` no `onPause` basta. Recomendo também
   chamar o `flush` logo depois do login e do "Sair". O Capacitor não expõe isso para a página, então seria
   um plugin local de um método (`flushCookies`), chamado por `@manto/nativo` em `aposLogin()` e
   `sairDoApp()`. Fecha a janela que sobra (app morto aberto logo depois de entrar ou sair).
2. **Erro 21 (D5)**: escolher entre `BIOMETRY_ANY` (cadastrar outra digital ou rosto continua abrindo a
   entrada direta, sem erro 21) e `BIOMETRY_CURRENT_SET` (biometria nova invalida a chave e o app pede a
   senha, que é o que a D5 descreve). Recomendo `BIOMETRY_CURRENT_SET`: quem consegue cadastrar o próprio
   dedo no celular de outra pessoa não deveria herdar a entrada direta.
3. **Sem biometria no iPhone (D5, FR-007)**: no simulador, `setCredentials(BIOMETRY_ANY)` grava sem
   biometria cadastrada. A regra "celular sem rosto nem digital não tem entrada direta" não pode depender
   da recusa do cofre: `@manto/nativo` deve conferir `isAvailable()` antes de oferecer e antes de ligar.
   Confirmo no iPhone de verdade.
4. **502 no iPhone (D12)**: confirmado que fica preso na página de erro do servidor. Em produção o 502 do
   documento vem do `manto-frontend` (o Node serve o HTML), não do Flask; vale conferir se o Render serve
   página própria de 502 durante o deploy do frontend. Se servir, o iPhone fica preso nela sem saída.
5. **Manifesto do Android (D11)**: acrescentar `<queries>` do `IMAGE_CAPTURE` à lista da casca; sem ele a
   folha "Tirar foto" não funciona.
6. **Bordas (D11)**: corrigir para `plugins.SystemBars.initialViewportFitValueHint`. Se as SPAs quiserem
   as variáveis `--safe-area-inset-*` no Android, `SystemBars.insetsHandling: 'css'`; senão,
   `env(safe-area-inset-*)` já vem certo nas duas plataformas.
7. **Tela de abertura (D11)**: o branco de cerca de 0,5 s entre a abertura e a casca some com
   `backgroundColor` na configuração do Capacitor, com a cor do fundo da casca. Proponho entrar na casca de
   verdade.
8. **Volta para a casca (D1)**: `location.replace` em vez de `href` em `voltarParaACasca()`, para o site
   não ficar atrás da casca na história do Android.
9. **`quickstart.md` parte A**: `sdkmanager` virou `android sdk install`; `ACCESS_LOCAL_NETWORK` para
   testar contra servidor local no Android 17.

## Resposta do Windows

Respondido em 14/12/2026. **Protótipo aprovado: o Passo 2 está liberado.** As respostas seguem a ordem
dos pedidos. O que mudou em `@manto/nativo` já está nesta branch, no mesmo commit desta resposta.

1. **Cookie no Android: aceito, as duas partes.** O `flush` no `onPause` fica. Entra também o plugin
   local de um método só: nome **`MantoCookies`**, método **`flush(): Promise<void>`**, que chama
   `CookieManager.getInstance().flush()`. Só no Android; o iPhone não registra nada com esse nome.
   `@manto/nativo` já chama (`cookies.ts`, `gravarCookiesEmDisco()`), atrás de
   `temPlugin("MantoCookies")`: depois do login com senha, da entrada direta, do "Sair" e do "Entrar com
   a senha". Sem o plugin a chamada não faz nada.
   O "Sair" não depende disso: o servidor cancela o aparelho no `POST /api/app/sair` e confere a linha a
   cada requisição (`conferir_requisicao`), então um cookie antigo que volte do disco responde 401. O
   `flush` evita o contrário: perder a sessão nova e pedir a senha outra vez.
2. **Erro 21: `BIOMETRY_CURRENT_SET`.** Concordo com a recomendação, e é o que a D5 sempre descreveu.
   `ponte-real.ts` já grava assim. Rosto ou digital nova invalida a chave, o app pede a senha e oferece
   ligar de novo. Duas provas ficam para o aparelho de verdade:
   - o código de erro que o `getSecureCredentials()` devolve depois de cadastrar outra digital no Android
     e outro rosto no iPhone. Hoje só o 21 vira "pedir a senha"; código desconhecido conta como
     cancelamento, e a pessoa teria de tocar em "Entrar com a senha". Se vier outro código, eu acrescento;
   - a contagem de pedidos com `CURRENT_SET` (esperado: 1 ao ligar no Android, 0 no iPhone; 1 por abertura
     nos dois).
3. **Sem biometria no iPhone: já está assim.** `situacaoDaEntradaDireta()`, `deveOferecerEntradaDireta()`
   e `ligarEntradaDireta()` chamam `isAvailable({ useFallback: false })` antes de oferecer e antes de
   gravar, e exigem `strongBiometryIsAvailable`. A regra não depende da recusa do cofre. Confirme no
   iPhone de verdade que `strongBiometryIsAvailable` vem `true` com Face ID e com Touch ID.
4. **502 no iPhone: conferência na casca antes de navegar.** O documento é servido pelo
   `manto-frontend`, que troca de versão sem queda; 502 no documento só aparece se o serviço do frontend
   cair, e aí a página é a do Render, que não dá para trocar. Para o iPhone não ficar preso nela: antes
   do `location.replace`, a casca pede a raiz do site pelo HTTP nativo (`CapacitorHttp`, do
   `@capacitor/core`, que não passa pelo CORS), com prazo de 5 segundos.
   - Status 500 ou mais: a casca mostra "O sistema não respondeu. Tente novamente em instantes." com
     "Tentar novamente", e não navega.
   - Falha de rede ou prazo estourado: "Sem conexão".
   - Qualquer outro status: navega.

   Vale para as duas plataformas (um caminho só). Prove que o `CapacitorHttp` funciona a partir da casca
   na 9.2; se não funcionar, `fetch` com `mode: "no-cors"` só distingue "sem rede", e o 502 fica como
   limite conhecido. O que sobra de qualquer jeito: um carregamento inteiro no meio do uso que pegue um
   502 no iPhone (raro: as SPAs navegam sem recarregar) fica na página do Render até a pessoa fechar o
   app. Registro como dívida no fechamento da Entrega 1.
5. **`<queries>` do `IMAGE_CAPTURE`: aceito.** Entra na lista do manifesto (D11). Atenção a uma regra do
   Android: se o manifesto declarar a permissão `CAMERA`, abrir a câmera por `IMAGE_CAPTURE` passa a
   exigir que ela esteja concedida. A casca não declara `CAMERA` (não há câmera dentro da página);
   confira que nenhum plugin a acrescenta no manifesto final.
6. **Bordas: aceito.** `plugins: { SystemBars: { initialViewportFitValueHint: 'cover' } }`, e
   `insetsHandling` fica no padrão (`native`). As SPAs usam só `env(safe-area-inset-*)`, que você mediu
   certo nas duas plataformas; ninguém lê `--safe-area-inset-*`.
7. **Tela de abertura: aceito.** `backgroundColor: '#121016'` (o fundo do tema escuro das SPAs), a mesma
   cor no fundo da tela de abertura do sistema e no primeiro desenho da casca, para não haver branco em
   nenhum dos três. Se a tela de escolha seguir o tema claro do aparelho, a troca de cor acontece junto
   com o desenho dela.
8. **Volta para a casca: já está assim.** `voltarParaACasca()` usa `location.replace` (`casca.ts`).
9. **`quickstart.md` parte A: corrigido** (`android sdk install`; `ACCESS_LOCAL_NETWORK` e o `pm grant`
   para testar contra servidor local no Android 17, só em build de depuração).

Fora dos pedidos, três notas:

- **"Sair" sem internet** (achei relendo o item 1): o celular esquecia tudo, mas o cookie continuava
  valendo no servidor. Agora `sairDoApp()` grava `Preferences["manto.sair_pendente"] = "1"` quando o
  servidor não responde, e as SPAs concluem o encerramento antes de abrir qualquer tela; sem rede,
  mostram "Sem conexão". **A casca não lê nem grava essa chave** e não precisa mudar nada.
- **Dois espaços no user agent**: use `appendUserAgent: 'MantoApp/<versão>'`, sem o espaço na frente. As
  SPAs aceitam os dois jeitos.
- **Ponte que não chega à página remota**: com `allowNavigation` malformado, as SPAs veem `temPlugin()`
  falso para tudo e se comportam como navegador (login com senha, sem entrada direta). Não quebra, mas
  ninguém percebe. Inclua no roteiro de montagem a conferência de `Capacitor.isPluginAvailable` na
  página remota depois de qualquer mudança no `capacitor.config.ts`.

**Plugins que a casca de verdade instala** (as SPAs empacotam o JavaScript; a casca precisa do lado
nativo): `@capacitor/app`, `@capacitor/app-launcher`, `@capacitor/browser`, `@capacitor/clipboard`,
`@capacitor/filesystem`, `@capacitor/preferences`, `@capacitor/share`,
`@capgo/capacitor-native-biometric` e o local `MantoCookies` (só Android). `@capacitor/network` e
`@capacitor/push-notifications` são da Entrega 2. Para o iPhone, `LSApplicationQueriesSchemes` com
`whatsapp` no `Info.plist`, se o `AppLauncher.openUrl` precisar dele para abrir `https://wa.me/...` no
WhatsApp (a provar; se abrir sem, não declare).

Ainda falta do lado do Windows, sem travar o Passo 2: terminar a conferência de tela da História 3 e o
fechamento da Entrega 1 (`tasks.md`, T045 em diante).

## Passo 2 — a casca de verdade (14/12/2026)

Fechamento da Entrega 1 do lado do Mac: a casca que vai para as lojas, montada sobre a "Resposta do
Windows" acima. Está na branch `386-app-celular`, sem push. Esta seção se basta: código e configuração
apontam para commit, arquivo e linha, e o estado das telas para capturas em
`specs/386-app-celular/prototipo/`. Os números medidos (tempos, contagens) vêm de registros do Mac que não
entram no repositório.

Em quatro linhas:

- A casca está pronta e compila nas duas plataformas. O clone limpo da branch foi conferido no
  `983316de`, antes do aquecimento da ponte, e não foi refeito (ver "Provas").
- No Android (emulador) quase tudo foi provado com toque real. Falta "Privacidade" e o que só se prova em
  aparelho de verdade.
- No iPhone a casca compila e foi provada só no que não precisa de toque. Nenhum toque foi feito.
- O achado da ponte no Android (a primeira chamada nativa de uma página às vezes não respondia) foi
  corrigido na própria casca. O pedido 8 fica como defesa a mais, sem urgência.

| Commit | O que entrou |
|---|---|
| `6df05c61` | Dependências: 5 plugins novos, Tailwind e versão 0.1.0 |
| `b06f98dc` | Casca web: escolha, conferência antes de navegar, tema |
| `6d02d7e8` | Android: `MantoCookies`, permissões, fundo escuro, ícone, backup desligado, CA de teste só em depuração |
| `03edd03d` | iPhone: abertura escura, textos de permissão, pt-BR, ícone, versão |
| `2c9b4b33`, `ff961360` | Bancada de teste (já apagada, ver "Testar contra servidor local") |
| `dddd452e`, `1d074c16` | Correções da revisão: leitor de tela, área segura da folha, histórico limpo no Android, microfone e localização opcionais na Play, rótulo da tela de biometria |
| `6b187947`, `4362d295` | Capturas da primeira rodada de provas (Android e iPhone) |
| `b00f408e` | Prazo de 15 s do documento, abertura sem tela clara vazia, realce de toque que não fica preso |
| `9a1131ff` | Capturas da segunda rodada no Android. **Último commit em que a bancada existe** |
| `983316de` | Bancada apagada; o build de depuração do Android passa a confiar em CA de usuário |
| `4b6a58a6`, `6e6054b1` | Primeira versão desta seção e o acerto depois da auditoria |
| `188c6db0` | Android: aquecimento da ponte antes da primeira chamada de cada página (ver "Ponte do Android") |
| `cf9dc3de` | Casca: prazo de 3 s na leitura do lado lembrado; foco no recado quando a falha chega com a folha aberta |
| `5d2d7300` | Esta seção atualizada e a captura do APK final, refeita sobre o `cf9dc3de` |
| o commit deste acerto | Só texto desta seção, depois da verificação: números da ponte separados por tipo, limites do release e da espera pelo id, citações corrigidas. Código e APK não mudaram |

### O que a casca faz

**Identidade e versão.** `appId` `br.com.mantoproducoes.app` e nome "Manto" (provisórios). Versão `0.1.0`
em três lugares que batem: `mobile/package.json`, `versionName` (`mobile/android/app/build.gradle:17-18`, com
`versionCode 1`) e `MARKETING_VERSION` (`mobile/ios/App/App.xcodeproj/project.pbxproj:302` e `:324`). O
user agent termina em ` MantoApp/0.1.0`, com um espaço só (`mobile/capacitor.config.ts:17`).

**Host.** Um host só, `app.mantoproducoes.com.br`: Sistema em `/`, Portal em `/portal/`. O
`allowNavigation` é o host puro (`mobile/capacitor.config.ts:22`). Em desenvolvimento, `MANTO_HOST` troca o
host, sempre por `npm run sincronizar`. A função lê a variável de ambiente ou a linha `MANTO_HOST=` de
`mobile/.env.local`; sem nenhum dos dois, é a produção. Host com porta, barra, curinga ou espaço dá erro
(`mobile/host.cjs:39-50`).

**Abertura.** A casca lê `Preferences["manto.lado"]` (`mobile/src/preferencias.ts:15-23`).

- Sem lado: tela de escolha com "Manto", "Onde você quer entrar?", "Sistema" (Para a equipe da Manto),
  "Portal" (Para artistas) e, no rodapé, "Privacidade" e "Fale com a Manto". Nenhum pedido de permissão.
- Com lado `sistema` ou `portal`: "Abrindo…" e entra direto.
- A casca nunca grava nem apaga o lado. Quem grava é a SPA depois do login; quem apaga é a SPA antes de
  voltar para a casca.
- Gera `manto.instalacao_id` (UUID) se faltar, antes de navegar (`mobile/src/preferencias.ts:39-46`). Não
  toca em nenhuma outra chave nem no cofre, e não importa o plugin de biometria.
- Rede de segurança: a leitura do lado corre contra um prazo de 3 s (`mobile/src/main.ts:73-96`). A tela
  fica no escuro da abertura até a casca decidir o que mostrar; se a leitura nunca respondesse, ficaria
  escura para sempre. Vencido o prazo, aparece a escolha, e a resposta que chegar depois é ignorada.
  O prazo cobre só a tela escura: se o `Preferences` da casca não respondesse nunca, a gravação de
  `manto.instalacao_id` também pararia, e o toque em "Sistema" ou "Portal" ficaria em "Abrindo…" (ver
  "Limites conhecidos").

**Conferência antes de navegar** (a resposta ao item 4 da Resposta do Windows). Antes de trocar a página
pelo site, a casca pede a raiz do site pelo HTTP nativo (`CapacitorHttp`), com prazo de 5 s cortado no
JavaScript (`mobile/src/rede.ts:14` e `:52-62`).

- Status 500 ou mais: "O sistema não respondeu. Tente novamente em instantes." e "Tentar novamente". Não
  navega.
- Erro de rede, de certificado ou prazo estourado: "Sem conexão", "Confira a internet e tente novamente." e
  "Tentar novamente". Não navega.
- Qualquer outro status: `location.replace` para o lado (`mobile/src/main.ts:58`). Com o `replace`, a
  primeira tela do site tem `history.length` 1.
- Com o lado lembrado e a conferência falhando, aparece a escolha inteira com o recado no alto. O lado
  continua gravado.
- Em toda falha o foco vai para o recado, para o leitor de tela ler (`mobile/src/escolha.ts:120-121`). Se
  a falha chega com a folha "Fale com a Manto" aberta, a folha continua aberta (a pessoa pode estar
  copiando o e-mail) e o foco vai para o recado quando ela fechar, em vez de voltar para "Fale com a
  Manto" (`mobile/src/escolha.ts:53-58` e `:185-193`).
- O botão tocado mostra "Abrindo…" com indicador e trava os outros; numa falha, todos voltam a aceitar
  toque.

**Prazo do documento: 15 s.** A conferência pode passar e o documento do site ficar sem resposta. Antes, a
casca ficava em "Abrindo…" sem fim (medido: cerca de 7 min nas duas plataformas, sem sinal de prazo). Agora, se a casca ainda
estiver na tela 15 s depois do `replace`, ela chama `window.stop()` e mostra "Sem conexão"
(`mobile/src/main.ts:39` e `:59-65`). Nenhum texto novo.

- Como foi provado no Android (prova 18): com o recado na tela, o servidor de teste voltou ao normal
  **derrubando** a conexão pendurada, sem completar a resposta. A prova mostra que nenhuma navegação nova
  nem a `offline.html` apareceram depois disso. Ela **não** mostra o caso do comentário do código (a
  resposta atrasada chegar inteira depois do recado e o site não surgir por cima). Numa próxima prova,
  consultar a contagem de conexões penduradas da bancada (`/controle/estado`) antes de voltar ao normal,
  ou completar a resposta pendurada depois do recado.

**Página de erro.** `mobile/offline.html` é HTML puro, sem script e sem plugin, com o mesmo tema. O
Capacitor a mostra quando o documento do site falha (`errorPath`, `mobile/capacitor.config.ts:24`). Texto:
"Sem conexão" e "Não foi possível abrir a Manto. Confira a internet e tente novamente." O link "Tentar
novamente" volta para a casca, que confere de novo e entra no início do lado lembrado (sem lado gravado,
mostra a escolha).

- No Android ela aparece também para status 404 e 5xx do documento.
- No iPhone ela só aparece para falha de rede. Um 502 do documento no meio do uso continua sem saída
  (dívida registrada no item 4 da Resposta do Windows).

**Voltar do Android.**

- Na escolha: com a folha aberta, fecha a folha; sem folha, o app vai para o fundo
  (`mobile/src/main.ts:23-28`).
- No site, quem manda é a SPA: o listener da casca morre ao navegar.
- O Android limpa o histórico toda vez que a casca termina de carregar
  (`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MainActivity.java:80-107`). Assim, depois de
  "Tentar novamente" na `offline.html`, o site fica sozinho no histórico e o voltar na primeira tela
  minimiza.
- Na `offline.html` o histórico não é limpo: o voltar reabre a página que falhou. Ver "Limites conhecidos".

**Fundo escuro.** O fundo nativo é `#121016` (o fundo escuro das SPAs) nos três lugares: `backgroundColor`
(`mobile/capacitor.config.ts:19`), abertura do sistema (Android:
`mobile/android/app/src/main/res/values/colors.xml:5` e
`mobile/android/app/src/main/res/values/styles.xml:19-29`; iPhone: `mobile/ios/App/App/Base.lproj/LaunchScreen.storyboard:19`, cor
lisa, sem imagem) e primeiro
desenho da casca. A casca fica escura até decidir a tela; só então o tema claro troca a cor, junto com o
desenho (`mobile/index.html:13`). Sem plugin de tela de abertura.

**Folha "Fale com a Manto".** Folha da própria casca (`<dialog>`) com o endereço por escrito, "Enviar
e-mail", "Denunciar um conteúdo ou uma pessoa" (os dois por `mailto:`, com assunto; a denúncia também com
corpo) e "Copiar e-mail", que confirma "E-mail copiado." na própria folha. "Fechar", tocar fora e o voltar
do Android fecham; o foco volta para "Fale com a Manto" (ou vai para o recado, se uma falha chegou com a
folha aberta; ver "Conferência antes de navegar"). O endereço é **provisório**:
`contato@mantoproducoes.com.br`, numa constante só (`mobile/src/destinos.ts:30`).

**Privacidade.** Botão que abre `https://app.mantoproducoes.com.br/portal/privacidade` no navegador dentro
do app (`@capacitor/browser`), nunca na WebView (`mobile/src/destinos.ts:24`,
`mobile/src/escolha.ts:143-146`). A página ainda não existe (pedido 1).

**Permissões.**

- Android, manifesto principal (`mobile/android/app/src/main/AndroidManifest.xml:59-64`): `INTERNET`,
  `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS`, `ACCESS_COARSE_LOCATION`, `ACCESS_FINE_LOCATION`,
  `USE_BIOMETRIC`, mais o `<queries>` do `IMAGE_CAPTURE` (`:50-54`). Microfone e localização são marcados
  como recurso opcional (`:69-70`), para a Play não esconder o app de aparelho sem eles. O manifesto final
  de release traz também `USE_FINGERPRINT` (da biblioteca de biometria; serve ao Android 8) e
  `DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION` (do androidx), e o `<queries>` do `CustomTabsService` (do
  `@capacitor/browser`).
- O que o Android **não** pede: `CAMERA` (a foto é pelo app de câmera do sistema), armazenamento, mídia,
  contatos, notificação, localização em segundo plano, `AD_ID`. Conferido no manifesto final de release em
  14/12/2026.
- Só no build de depuração (`mobile/android/app/src/debug/`): `ACCESS_LOCAL_NETWORK`, para alcançar um
  servidor no Mac, e a configuração de rede que aceita CA de usuário.
- iPhone (`mobile/ios/App/App/Info.plist:29-38`): câmera, Face ID, localização só durante o uso, microfone
  e "adicionar à fototeca" (só gravar). Região e idioma `pt-BR` (`:5-15`), para os menus do sistema saírem
  em português. Sem `LSApplicationQueriesSchemes`.
- A casca em si não pede nada. Quem pede é a página do site, quando usa o recurso.

**Plugins**, versões exatas (`mobile/package.json`): Capacitor `9.2.0`; `@capacitor/app` 9.0.2,
`app-launcher` 9.0.2, `browser` 9.0.2, `clipboard` 9.0.2, `filesystem` 9.0.0, `preferences` 9.0.2, `share`
9.0.2 e `@capgo/capacitor-native-biometric` **9.0.1**. Sem `network` e `push-notifications` (Entrega 2) e
sem plugin de teclado, barra de status, câmera ou tela de abertura.

**`MantoCookies`, só no Android.** Plugin local de um método, `flush()`, que chama
`CookieManager.getInstance().flush()`
(`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MantoCookiesPlugin.java:13-20`), registrado
antes do `super.onCreate`
(`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MainActivity.java:21`). O `flush` no
`onPause` continua (`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MainActivity.java:71-78`). O
iPhone não registra nada com esse nome: lá a página vê `isPluginAvailable('MantoCookies')` falso.

**Ponte do Android: aquecimento antes da primeira chamada.** O Capacitor 9.2.0 do Android tem uma corrida
na ponte entre a página e o nativo
(`mobile/node_modules/@capacitor/android/capacitor/src/main/java/com/getcapacitor/MessageHandler.java:30-33`):
ao receber uma mensagem da página, ele a entrega aos plugins **antes** de guardar o canal de resposta
daquela página. Na primeira mensagem de uma página nova, um plugin que responde na hora (como o
`Preferences.get`) pode responder pelo canal da página anterior, já descarregada. A resposta se perde sem
erro nenhum e a promessa da página nunca resolve. Vale para a primeira mensagem depois de **qualquer** troca
de página: casca → site, recarga do site, site → casca.

- A correção fica só na casca do Android, sem mexer no Capacitor
  (`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MainActivity.java:26-29` e `:32-66`). No
  início de cada página das origens da ponte (a casca e o `allowNavigation`, nunca "qualquer origem"), um
  script mínimo manda uma mensagem de um tipo que o Capacitor ignora (`manto.aquecer`), só no quadro
  principal. Ela não tem efeito nem deixa linha no log, mas faz o Capacitor guardar o canal da página nova
  antes da primeira chamada de verdade.
- Só age quando a WebView tem os dois recursos que o Capacitor e o script usam (`WEB_MESSAGE_LISTENER` e
  `DOCUMENT_START_SCRIPT`) e sem `useLegacyBridge`. Precisa da biblioteca `androidx.webkit` declarada no app
  (`mobile/android/app/build.gradle:39-41`, comentário e declaração), na mesma versão que o Capacitor já usa (1.17.1).
- Nas medidas, a casca em si nunca falhou: a primeira mensagem dela é o `App.addListener('backButton')`
  (`mobile/src/main.ts:23-28`), cuja resposta o nativo não dá na hora (o listener fica aberto:
  `mobile/node_modules/@capacitor/android/capacitor/src/main/java/com/getcapacitor/Plugin.java:590-595`),
  e por isso acaba servindo de aquecimento.
  Quem falhava era a página do site.
- Números e limites: tabela de provas (linha "Ponte") e "Limites conhecidos".

**Backup desligado no Android.** `allowBackup="false"` e regras que excluem tudo, na nuvem e na troca de
aparelho (`mobile/android/app/src/main/AndroidManifest.xml:9-11`,
`mobile/android/app/src/main/res/xml/data_extraction_rules.xml`,
`mobile/android/app/src/main/res/xml/backup_rules.xml`).
Motivo: um `manto.instalacao_id` restaurado em outro celular faria um aparelho derrubar a sessão do outro.
No iPhone continua aberto (pedido 4).

**Ícone provisório**, feito de `frontend/apps/internal/public/icone-512.png`: no Android, adaptativo com
fundo liso `#322E71`; no iPhone, 1024×1024 sem transparência. A arte definitiva é do dono.

**Versões de build.** Android: compileSdk e targetSdk 37, minSdk 26, Gradle 9.8.2, JDK 21 (Temurin).
iPhone: Xcode 27.2, iOS mínimo 16.0, Swift Package Manager (sem CocoaPods).

### Conferência da ponte: passo fixo de montagem

Como a Resposta do Windows pediu, fica como regra: **depois de qualquer mudança no `capacitor.config.ts`,
na lista de plugins ou na versão do Capacitor**, conferir que a ponte chega à página remota. Uma entrada
errada no `allowNavigation` tira a ponte do site sem nenhum erro na tela.

Como conferir no Android:

1. `cd mobile && npm run sincronizar` (sem `MANTO_HOST` e sem `mobile/.env.local`: produção) e, em `mobile/android`,
   `./gradlew assembleDebug`.
2. Dentro do APK: `unzip -p app/build/outputs/apk/debug/app-debug.apk assets/capacitor.config.json` tem de
   mostrar `allowNavigation` = `["app.mantoproducoes.com.br"]` e `appendUserAgent` = `MantoApp/0.1.0`.
3. Instalar, abrir e tocar em "Sistema". Na página de login, **sem digitar nada**, abrir a página pelo
   `chrome://inspect` (o build de depuração permite) e avaliar
   `['App','AppLauncher','Browser','Clipboard','Filesystem','Preferences','Share','NativeBiometric','MantoCookies'].map(n => [n, Capacitor.isPluginAvailable(n)])`,
   `navigator.userAgent`, `location.host` e `history.length`. Depois, uma chamada nativa de leitura:
   `await Capacitor.Plugins.Preferences.get({ key: 'manto.instalacao_id' })`. Anotar só se respondeu e se
   o valor tem formato de UUID; o valor em si não se copia.
4. Esperado: os 9 verdadeiros no Android (no iPhone, `MantoCookies` falso); user agent terminando em
   ` MantoApp/0.1.0`, com um espaço só; `location.host` igual ao `allowNavigation`; `history.length` 1; a
   leitura respondendo com um UUID.
5. No log do Android (`adb logcat`), a mensagem de aquecimento não aparece: ela é silenciosa de propósito.
   O que se confere é a ausência de `Plugin execution is allowed in Main Frame only`, `Post message error`,
   `sendResponseMessage: error` e `aquecimento da ponte não registrado`.

Última conferência: 14/12/2026, no APK final (host de produção, código do `cf9dc3de`), no emulador. Os 9
nomes verdadeiros; `location.host` `app.mantoproducoes.com.br`, caminho `/login`; `history.length` 1; user
agent
`Mozilla/5.0 (Linux; Android 10; K; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/145.0.0.0 Mobile Safari/537.36 MantoApp/0.1.0`.
O `Preferences.get` de `manto.instalacao_id` respondeu em 3 ms com um UUID. Foi a primeira chamada nativa
daquela página (o log não mostra nenhuma chamada do login da produção antes dela), mas feita cerca de 20 s
depois de a página carregar: ela confirma a ponte em produção, não a corrida (a corrida foi medida contra o
servidor de teste, na tabela de provas). Nenhuma das linhas de erro acima no log. Nada foi digitado. Captura:
`prototipo/casca-android-apk-final-login-producao-claro.png` (campos vazios).

No iPhone, o mesmo se faz pelo Safari (menu Desenvolver) com build de depuração. Nesta entrega isso **não**
foi feito: a ponte do iPhone foi lida pela página de teste da bancada (prova 7), antes do prazo de 15 s.

### Provas

Aparelhos: emulador **Pixel 8, Android 17 (API 37)** e simulador **iPhone 18 Pro, iOS 27.2**. Contra o
servidor de teste do Mac (a bancada), salvo onde diz "produção".

Rodadas:

- Android, rodada 1: código do `1d074c16`. Capturas no `6b187947`.
- Android, rodada 2: código do `b00f408e` (prazo de 15 s e abertura). Refez os itens 1, 5, 6, 7, 8, 10, 12,
  14, 16, 17 e 18, com cada medida registrada no Mac (fora do repositório). Capturas no `9a1131ff`.
- Android, rodada 3: correções do `188c6db0` e do `cf9dc3de` (aquecimento da ponte, prazo de 3 s na
  leitura do lado, foco no recado com a folha aberta). A bancada foi reconstruída fora do repositório a
  partir do `9a1131ff` (como em "Testar contra servidor local"), com certificados novos e descartáveis; a
  CA entrou só no APK de teste, por uma mudança temporária que não foi commitada. Mediu a ponte e refez os
  itens 1, 2, 3, 4, 5, 6, 7, 8, 10, 16 e 18, com cada medida registrada no Mac. Sem capturas novas no
  repositório. O APK de teste desta rodada tinha a mesma correção da ponte; depois da medida só mudaram o
  comentário e a ordem das três condições que ligam o aquecimento, o que não muda o efeito quando as três
  valem (o caso do emulador).
- Android, APK final: código do `cf9dc3de`, host de produção (itens 2, 7 e 9). Substitui o APK final
  anterior, do `983316de`.
- iPhone: código do `1d074c16`, **antes** do prazo de 15 s. Sem nenhum toque: o app foi instalado e aberto
  por `simctl`, o lado foi gravado direto nas preferências e a tela foi lida por captura. Depois disso, no
  iPhone, só se compilou. Capturas no `4362d295`.

No iPhone, "passou sem toque" é provado sem tocar na tela; "pendente (sem painel)" precisa de toque, e o
dono não liberou o painel do simulador.

| # | O que se prova | Android | iPhone | Capturas em `prototipo/` |
|---|---|---|---|---|
| 1 | Primeira abertura: escolha com os 4 itens, nenhum pedido de permissão, nenhum quadro branco ou claro vazio (10 quadros/s, tema claro e escuro); `manto.instalacao_id` é UUID e não muda ao reabrir | Passou (rodada 2). Claro: abertura escura, 0,9 s de fundo escuro vazio, depois a escolha clara já desenhada. Escuro: o mesmo, com 0,6 s. Rodada 3: de novo nenhum quadro claro vazio, nos dois temas | Passou sem toque. Do escuro direto para a escolha desenhada, no mesmo quadro | `casca-android-abertura-quadros-claro.png`, `casca-android-abertura-quadros-escuro.png`, `casca-android-escolha-claro.png`, `casca-android-escolha-escuro.png`, `casca-ios-abertura-quadros-claro.png`, `casca-ios-abertura-quadros-escuro.png`, `casca-ios-escolha-claro.png`, `casca-ios-escolha-escuro.png` |
| 2 | "Sistema" e "Portal": a conferência vai pelo HTTP nativo antes do documento; o site abre em `/` e `/portal/` com `history.length` 1 | Passou (rodadas 1 e 3): o servidor viu o pedido com user agent `Dalvik` antes do pedido da WebView. No APK final, "Sistema" abriu o login da produção com `history.length` 1 | Pendente (sem painel). Indireto: na entrada direta, o pedido com user agent `CFNetwork` chega sempre antes do documento | `casca-android-apk-final-login-producao-claro.png` |
| 3 | Lado lembrado: "Abrindo…" e entra direto em `sistema` e em `portal` | Passou (rodadas 1 e 3) | Passou sem toque | `casca-android-abrindo-escuro.png`, `casca-ios-abrindo-escuro.png`, `casca-ios-site-portal-lado-lembrado.png` |
| 4 | Volta do site para a casca: apagando o lado, mostra a escolha; sem apagar, confere e entra de novo, numa navegação só, sem laço | Passou (rodadas 1 e 3) | Passou sem toque | — |
| 5 | Servidor fora: "Sem conexão" sem navegar; com lado lembrado, a escolha inteira com o recado; "Tentar novamente" entra quando o servidor volta | Passou (rodadas 2 e 3). Recado 0,9 s depois do início da página. Rodada 3: "Tentar novamente" entrou no site com `history.length` 1 quando o servidor voltou | Com lado lembrado: passou sem toque. Toque em "Sistema" e "Tentar novamente": pendente (sem painel) | `casca-android-recado-sem-conexao-claro.png`, `casca-android-recado-lado-lembrado-escuro.png`, `casca-ios-recado-sem-conexao-lado-lembrado-escuro.png` |
| 6 | Servidor em 502: "O sistema não respondeu…". Servidor que aceita e não responde: "Sem conexão" em cerca de 5 s | Passou (rodadas 2 e 3). Medido: 5,0 s do toque ao recado, nas duas | Passou sem toque. Medido: 4,5 a 5,1 s | `casca-android-recado-servidor-502-escuro.png`, `casca-ios-recado-servidor-502-escuro.png`, `casca-ios-recado-prazo-pendurar-escuro.png` |
| 7 | Ponte na página remota: os 8 plugins verdadeiros; `MantoCookies` verdadeiro no Android (e `flush()` responde) e falso no iPhone; user agent; chamadas reais dos plugins novos | Passou (rodadas 2 e 3, servidor de teste; e APK final, produção, com uma leitura do `Preferences` respondendo). `MantoCookies.flush`, `Filesystem.writeFile`, `Clipboard` (gravar e ler), `AppLauncher.canOpenUrl`, `App.getInfo` (0.1.0) e `Share.share` (abre e volta cancelado; o `Share` não foi refeito na rodada 3) | Passou sem toque, antes do prazo de 15 s. `MantoCookies` falso; `flush` recusado com "not implemented on ios". O `Share.share` abriu a folha; a resposta depois de fechar não foi provada (precisa de toque) | `casca-android-apk-final-login-producao-claro.png` |
| 8 | Folha "Fale com a Manto": foco, endereço, "Copiar e-mail", `mailto:`, voltar fecha, tocar fora fecha | Passou: foco no primeiro botão, cópia confirmada e lida de volta, voltar fecha a folha (rodadas 2 e 3, registrado). `mailto:` abre o app de e-mail (rodada 1). Tocar fora: visto na rodada 1 sem registro guardado; nas rodadas 2 e 3 a medida não registrou a folha aberta logo antes do toque: **pendente de nova medida** | Pendente (sem painel) | `casca-android-folha-escuro.png` |
| 8 e 9 | "Privacidade" abre o navegador dentro do app e o fechar volta para a escolha | Pendente: o Chrome do emulador pede o aceite dos Termos de Serviço na primeira execução, e o Mac não aceita termos | Pendente (sem painel) | — |
| 9 | Build de produção: "Sistema" abre o login da produção com a ponte, sem digitar nada | Passou (APK final do `cf9dc3de`, 14/12/2026; antes, também no do `983316de`) | Pendente (sem painel) | `casca-android-apk-final-login-producao-claro.png` (APK final); `casca-android-login-producao-sem-dados-claro.png` (rodada 1) |
| 10 | Voltar na escolha minimiza; voltar na primeira tela do site não cai na casca; cookie sobrevive a segundo plano seguido de encerramento | Passou. Cookie: encerrado 0,45 s depois de gravado (rodada 2, registrado) e 0,44 s (rodada 3, registrado), e continuou lá. Rodada 1: cerca de 1,4 s depois de ir para o segundo plano, sem registro | Não se aplica | — |
| 11 | Nada sob o entalhe nem sob a barra de gestos ou de três botões | Passou (rodada 1): três botões (48 px embaixo, com captura); gestos (24 px) medido sem registro guardado | Passou sem toque (62 px em cima, 34 px embaixo) | `casca-android-bordas-tres-botoes-escuro.png`, `casca-android-folha-tres-botoes-escuro.png` |
| 12 | Fonte do sistema em 1,3 e 2,0 na escolha, na folha e na `offline.html`: sem corte e sem rolagem lateral | Passou (rodadas 1 e 2) | Não se aplica | `casca-android-escolha-fonte13-escuro.png`, `casca-android-escolha-fonte2-escuro.png`, `casca-android-offline-fonte13-escuro.png`, `casca-android-offline-fonte2-escuro.png`, `casca-android-folha-fonte13-escuro.png`, `casca-android-folha-fonte2-escuro.png`, `casca-android-folha-paisagem-escuro.png`, `casca-android-folha-paisagem-fonte2-escuro.png` |
| 13 | Teclado: o campo do site fica acima do teclado, sem zoom | Passou (rodada 1). O teclado foi descontado uma vez só | Pendente (sem painel) | — |
| 14 | Biometria com `BIOMETRY_CURRENT_SET`: 1 pedido ao gravar, 1 por leitura | Passou (rodadas 1 e 2) | Só em iPhone de verdade (o simulador não aplica a trava do cofre; ver Passo 1) | — |
| 15 | "Salvar imagem" na folha de compartilhar; "Tentar novamente" da `offline.html`; link `_blank` com toque; campo de foto | Não se aplica (os equivalentes do Android estão no Passo 1 e nos itens 16 e 17) | Pendente (sem painel) | — |
| 16 | Depois da `offline.html`, "Tentar novamente" leva ao site com `history.length` 1, e o voltar lá minimiza | Passou (rodadas 2 e 3), com o servidor em 502 e com o servidor desligado | Não se aplica | `casca-android-offline-escuro.png` |
| 17 | Voltar do Android **na** `offline.html` | Registrado: com o servidor de volta, reabre o site (rodada 1); com o servidor em 502, recarrega a própria `offline.html` e não minimiza (rodada 2, log do Android). Com o servidor desligado não foi medido; o esperado é o mesmo do 502. Ver "Limites conhecidos" | Não se aplica | — |
| 18 | A conferência passa e o documento fica sem resposta | Passou (rodadas 2 e 3). "Sem conexão" 15,0 s depois da conferência, com o lado lembrado e com toque em "Sistema", nas duas. Com o recado na tela, o servidor voltou e a casca não navegou sozinha em 20 s. "Tentar novamente" entrou no site com `history.length` 1. Ao voltar, o servidor derrubou a conexão pendurada em vez de completar a resposta (ver "Prazo do documento") | **Pendente.** Medido antes do prazo: cerca de 7 min (419 s) em "Abrindo…". O prazo de 15 s foi só compilado | `casca-android-recado-prazo-documento-claro.png`, `casca-android-recado-prazo-documento-escuro.png`; antes do prazo: `casca-android-abrindo-documento-pendurado-7min-claro.png`, `casca-ios-abrindo-documento-pendurado-7min-escuro.png` |
| — | Leitor de tela: "Abrindo…" anunciado, recado com foco, botão ocupado | No emulador: o status nasce vazio e o "Abrindo…" entra depois de a tela aparecer; foco no recado em toda falha; "Tentar novamente" ocupado não esmaece. A leitura de verdade pelo TalkBack está pendente (aparelho) | Pendente (aparelho) | `casca-android-tentar-ocupado-claro.png` |
| — | Realce de toque não fica preso depois de uma falha | Passou (rodada 2) | Não medido | `casca-android-hover-solto-depois-da-falha-claro.png` |
| Ponte | Primeira chamada nativa de uma página nova responde (a corrida de "Ponte do Android") | **Passou com o aquecimento** (rodada 3). Critério: a página de teste faz um `Preferences.get` ao abrir e grava "carregou" quando ele responde; falha = sem resposta em 12 s. Sem a correção: 3 de 20 aberturas a frio com o lado lembrado (código do `6e6054b1`), e 4 de 20 com um build de diagnóstico: 7 de 40. Antes, 4 de 12 e 1 de 10 em rodadas anteriores. Com a correção: 0 de 40 aberturas a frio, 0 de 20 recargas do site e 0 de 10 voltas para a casca que entra de novo, sem nenhuma linha de erro nova no log. A comparação que vale é a das aberturas a frio, 7 de 40 contra 0 de 40: sem a correção, as recargas falharam 0 de 10 (build de diagnóstico) e as voltas não foram medidas. Causa confirmada pelo build de diagnóstico (fora do repositório), que registrava por qual canal cada resposta saía: nas 24 falhas medidas com ele, a resposta saiu pelo canal da página anterior; nas 27 falhas sem a correção, a chamada seguinte da mesma página respondeu. Com a janela entre receber e guardar o canal alargada de propósito (20 ms), falharam 20 de 20 aberturas a frio sem a correção e 0 de 20 com ela (mais 0 de 10 recargas e 0 de 10 voltas) | Não se aplica: a ponte do iPhone é outra; não medido | — |
| — | Rede de segurança de 3 s na leitura do lado | Passou (rodada 3), no próprio APK de teste, com a resposta do `Preferences.get` do lado segurada por um script de depuração: sem resposta, a escolha apareceu aos 3,0 s e nenhuma página foi pedida; com a resposta atrasada para 5 s, a escolha apareceu aos 3,0 s e a resposta atrasada foi ignorada (a casca continuou na escolha) | Só compilado | — |
| — | Foco no recado quando a falha chega com a folha "Fale com a Manto" aberta | Passou (rodada 3). Servidor que aceita e não responde; toque em "Sistema"; folha aberta durante a conferência; o recado chegou com a folha aberta, que continuou aberta. Ao fechar por "Fechar" e, noutra vez, pelo voltar do Android, o foco foi para o recado. Sem falha pendente, fechar devolve o foco a "Fale com a Manto" | Só compilado | — |

Conferências sem aparelho, refeitas depois das correções (14/12/2026, sobre o `cf9dc3de`; o clone limpo é
do `983316de` e não foi refeito):

- `npm run typecheck && npm run build`: saída 0.
- `npm run sincronizar` sem `MANTO_HOST` e sem `mobile/.env.local`: saída 0. Nenhum `10.0.2.2` nem
  `127.0.0.1` em `mobile/dist`, nos assets do Android, no `public` do iPhone e no `capacitor.config.json`
  do iPhone. O host do pacote é igual ao `allowNavigation` das duas plataformas.
- Nenhuma chave proibida na casca (`manto.sais`, `sair_pendente`, `entrada_direta`, `oferta_feita`, cofre,
  biometria, fila de teste). A `offline.html` final não tem `<script`. A casca só importa
  `@capacitor/core`, `app`, `preferences`, `browser` e `clipboard`.
- Manifesto final de release: as 6 permissões, os dois `<queries>`, nenhuma permissão proibida e nenhum
  `networkSecurityConfig`.
- `./gradlew :app:assembleDebug :app:assembleRelease` e `xcodebuild … -destination 'generic/platform=iOS Simulator' build`:
  verdes. O Gradle rodou sem rede (`--offline`): a `androidx.webkit` nova no app já vinha com o Capacitor.
- **Clone limpo** da branch no `983316de`: `npm ci`, `npm run build`, `npx cap sync`,
  `./gradlew assembleDebug assembleRelease` e o `xcodebuild` para o simulador, todos com saída 0, sem
  nenhum arquivo copiado à mão.

### Testar contra servidor local, agora que a bancada saiu

A bancada (site de teste e servidor HTTPS na porta 443, com os modos `normal`, `502`, `pendurar` e
`pendurar_documento`, e a fila de comandos) foi apagada no `983316de`. O último commit em que ela existe é
o **`9a1131ff`**:

```
git show 9a1131ff:mobile/prototipo/servidor.mjs        # o comentário do topo diz como subir e as rotas
git archive 9a1131ff mobile/prototipo | tar -x -C <pasta de trabalho fora do repositório>
```

Na pasta extraída: `cd mobile/prototipo && npm ci && npx vite build && node servidor.mjs` (porta 443). A
bancada tem `package.json` e `package-lock.json` próprios, por isso o `npm ci` ali dentro. O servidor lê
`certs/servidor.key` e `certs/servidor.pem`; a CA fica em `certs/ca.pem` (usada no `curl --cacert` e no
simulador).

Para o Android, isto substitui o parágrafo "Certificado do servidor de teste" do Passo 1: a CA não vai mais
para `res/raw`.

- Certificado: gerar uma CA e um certificado com `subjectAltName=IP:127.0.0.1,IP:10.0.2.2`, fora do git.
- **Android**: o build de depuração confia nas CAs do sistema e nas de **usuário**
  (`mobile/android/app/src/debug/res/xml/network_security_config.xml`). A CA de teste tem de ser instalada
  no aparelho como certificado de CA de usuário (nas configurações de segurança do Android). Depois:
  `MANTO_HOST=10.0.2.2 npm run sincronizar -- android`, o build, e
  `adb shell pm grant br.com.mantoproducoes.app android.permission.ACCESS_LOCAL_NETWORK`. O build de
  release não confia em CA de usuário.
- **iPhone**: `xcrun simctl keychain <aparelho> add-root-cert ca.pem` e
  `MANTO_HOST=127.0.0.1 DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer npm run sincronizar -- ios`.
- Ao terminar: apagar `mobile/.env.local`, se existir, e rodar `npm run sincronizar` sem variável, para os
  gerados voltarem à produção (conferir com `grep -rE '10\.0\.2\.2|127\.0\.0\.1' mobile/dist`, que tem de
  sair vazio).

Limite: o caminho da CA de usuário foi conferido dentro do APK (a configuração tem `system` e `user`), mas
nenhuma prova rodou com ele. As provas acima usaram a CA copiada para o app, que saiu (na rodada 3, por uma
mudança temporária no build de depuração, desfeita antes do commit). A rodada 3 reconstruiu a bancada pela
receita acima, com certificados novos.

### APK de teste

- Arquivo: `manto-teste-0.1.0-debug.apk`, no Mac do dono, na pasta `Desktop/App MantoPlatform/entregas/`
  (fora do repositório).
- Tamanho: 8.117.567 bytes. SHA-256:
  `f2c42ba59a76c059ef4f5e6ff0cff31925c25ee2dd52e1da72de9d96c442c090`. Substitui o arquivo anterior de
  mesmo nome (do `983316de`).
- Feito do `cf9dc3de` (com a árvore limpa), com o host de produção, versão 0.1.0 (código 1). Conferido
  dentro do APK (assets, recursos, `resources.arsc` e manifesto): `allowNavigation` só
  `app.mantoproducoes.com.br`, nenhum `10.0.2.2` ou `127.0.0.1`, nenhuma CA de teste (nenhum recurso
  `raw`, nenhum `.pem`; a configuração de rede de depuração só tem `system` e `user`). Nos `classes*.dex`
  há um único `127.0.0.1`, da biblioteca `androidx.constraintlayout`
  (`androidx.constraintlayout.core.motion.utils.Utils.socketSend`), e não da casca nem da configuração. O
  código novo está lá: o script de aquecimento (`manto.aquecer`) nos `dex` e o prazo de 3 s no pacote da
  casca.
- É **build de depuração**: a WebView pode ser inspecionada pelo `chrome://inspect`, aceita CA de usuário,
  declara `ACCESS_LOCAL_NETWORK` e é assinado com a chave de depuração do Mac.
- Uso: instalar **só por `adb`**, no celular do dono (`adb install -r manto-teste-0.1.0-debug.apk`). **Não
  repassar** o arquivo. O teste da equipe é pelo Play Console (Entrega 4).
- Provado no emulador: abre, mostra a escolha e "Sistema" leva ao login da produção com a ponte inteira
  (ver "Conferência da ponte"). Nada foi digitado.
- Ligação entre o arquivo entregue e o testado: o APK foi gerado antes de ligar o emulador e copiado para
  um arquivo de trabalho; o registro da instalação (no Mac, fora do repositório) guarda o caminho e o
  SHA-256 desse arquivo antes do `adb install`. O app foi desinstalado antes, e o `sha256sum` do
  `base.apk` instalado, lido dentro do emulador, deu o mesmo hash. O arquivo em `entregas/` é cópia desse mesmo arquivo: mesmo SHA-256 e
  `cmp` sem diferença.

### Limites conhecidos

- Voltar na `offline.html` com o servidor em 502 recarrega a própria `offline.html` e não minimiza
  enquanto o servidor não volta (medido); com a rede fora, o esperado é o mesmo, mas não foi medido. Não
  trava nem entra em laço: "Tentar novamente" e o botão de início funcionam. Com a rede de
  volta, o voltar reabre o site.
- "Tentar novamente" da `offline.html` reabre o início do lado, não a tela em que a pessoa estava.
- No Android, a `offline.html` diz "Sem conexão" também para 404 e 5xx do documento.
- Cookie no Android: com o `flush` no `onPause`, o cookie sobreviveu ao app encerrado 0,45 s depois de
  gravado (medido no emulador). Encerrado com o app aberto na frente, ainda pode perder (Passo 1): por
  isso o `MantoCookies.flush()` depois do login e do "Sair".
- Na abertura do Android há 0,9 s (tema claro) e 0,6 s (tema escuro) de fundo escuro vazio antes da
  escolha, medidos uma vez cada no emulador. É escuro de propósito: a troca para o claro só acontece junto com o desenho da tela.
- iPhone: nenhuma prova de toque. Tudo que precisa tocar na tela está pendente.
- iPhone: o prazo de 15 s do documento não foi provado; o `window.stop()` do WebKit pode se comportar
  diferente do Android.
- iPhone: o prazo de 3 s na leitura do lado e o foco no recado com a folha aberta só foram compilados.
- iPhone: um 502 do documento no meio do uso fica na página do Render (dívida do item 4 da Resposta do
  Windows).
- Capturas `casca-ios-*.png` (commit `4362d295`): feitas por `simctl` (instalar, abrir, capturar) sem o
  painel do simulador liberado pelo dono. Nenhum toque foi simulado. **O dono decide se elas ficam**; se
  não, saem num commit próprio. Depois disso o simulador não foi mais ligado.
- Contato e denúncia só aparecem na escolha. Com o lado lembrado, a pessoa não volta a vê-los até a
  Entrega 3. O contato é provisório.
- Login da produção no tema claro do Android: a barra de status e a de navegação ficam com fundo escuro e
  ícones escuros (produção sem `viewport-fit=cover`; pedido 5).
- Ponte do Android: o aquecimento estreita a corrida, mas não a elimina por construção.
  - Uma mensagem da página anterior que chegasse ao nativo entre o aquecimento e a primeira chamada da
    página nova ainda desviaria a resposta. Hoje a casca não manda nada depois do `location.replace`.
  - Em WebView sem o recurso de script de início de página (`DOCUMENT_START_SCRIPT`), não há aquecimento e
    a corrida continua possível.
  - O aquecimento só rodou em APK de depuração. O de release passa pelo R8 (`minifyEnabled true`,
    `mobile/android/app/build.gradle:27-30`) e só foi compilado. O risco é baixo (sem reflexão; a string
    e as chamadas ao `WebViewCompat` são diretas), mas "funciona no release" não está provado: falta abrir
    um build de release e repetir a "Conferência da ponte".
  - A correção depende de como o `@capacitor/android` 9.2.0 trata as mensagens. Ao atualizar o Capacitor,
    conferir de novo `MessageHandler.java` e repetir a medida (pedido 8).
  - A medida do canal de resposta no build de diagnóstico é aproximada: ele lê o canal um instante antes
    de o Capacitor usá-lo. Por isso a causa está confirmada pelos dois lados (o registro por canal e a
    janela alargada de propósito), não só pelo registro.
- Abertura: a casca espera a gravação de `manto.instalacao_id` antes de navegar, sem prazo próprio
  (`mobile/src/main.ts:53`). Se o `Preferences` da casca nunca respondesse, o "Abrindo…" ou o botão tocado
  ficariam parados. Não foi visto nas medidas: a primeira mensagem da casca é o `App.addListener`, e a
  casca nunca falhou.
  - Nesse caso o prazo de 3 s da leitura do lado mostra a escolha, mas o toque em "Sistema" ou "Portal"
    fica em "Abrindo…" sem fim: `abrir()` espera a conferência **e** a gravação do id
    (`mobile/src/main.ts:53`), e o prazo de 15 s só começa depois do `replace` (`:59`). A prova da rede
    de 3 s segurou só a leitura do lado, não a do id. Correção possível, que muda o APK e fica para
    decisão: pôr prazo também na espera pelo id dentro de `abrir()`.

### Pendências

**Só em aparelho de verdade**

- iPhone: biometria inteira (pedidos de Face ID com `BIOMETRY_CURRENT_SET`, aparelho sem biometria,
  `strongBiometryIsAvailable` com Face ID e com Touch ID, rosto novo e o código de erro que vem).
- Android: digital nova e o código de erro que vem; cookie em aparelho.
- `wa.me`: abrir no WhatsApp pelo iPhone, com e sem `LSApplicationQueriesSchemes`.
- iPhone: localização pedida duas vezes (D11 da pesquisa); navegação cancelada que cai na `offline.html`
  (D12).
- Leitor de tela (TalkBack e VoiceOver): "Abrindo…"; o recado com foco, que pode ser lido duas vezes (está
  numa região viva e recebe foco); o rótulo "Manto" da tela de biometria do Android.
- Abertura (fundo escuro, tempo até a escolha) em aparelho sem a carga do Mac.
- Roteiro de aparelho, passos 1 a 22 (precisa da Entrega 1 publicada e do celular do dono).

**Com o painel do simulador liberado (ou no iPhone de verdade)**

- 2, 5 (toque e "Tentar novamente"), 8, 9, 13, 15, a resposta do `Share.share`, o prazo de 15 s, o prazo
  de 3 s na leitura do lado e o foco no recado com a folha aberta.

**Do dono**

- `sudo xcode-select -s /Applications/Xcode.app/Contents/Developer` (até lá, `DEVELOPER_DIR` em todo
  comando do iPhone).
- Confirmar o nome "Manto" e o identificador `br.com.mantoproducoes.app`.
- Arte do ícone em alta (1024 px ou mais, com o "M" em fundo transparente para o Android) e marca da tela de
  escolha.
- Canal do "Fale com a Manto" e da denúncia (e-mail, WhatsApp ou os dois; o mesmo que vai para a Google
  Play).
- Liberar o painel do simulador para as provas de toque no iPhone.
- Decidir se as capturas `casca-ios-*.png` do `4362d295` ficam.
- "Privacidade" no Android: aceitar os Termos do Chrome no emulador, ou provar num aparelho com o Chrome já
  configurado.
- O "pode" do push da branch.

**Entrega 3**

- `PrivacyInfo.xcprivacy` do app declarando `NSPrivacyAccessedAPICategoryUserDefaults` (CA92.1) **e**
  `NSPrivacyAccessedAPICategoryFileTimestamp` (C617.1): `@capacitor/preferences` e `@capacitor/filesystem`
  usam essas APIs e não trazem manifesto próprio. A regra da Apple foi citada de memória na revisão:
  conferir na documentação antes de enviar.
- Textos de permissão do iPhone (pedido 10).
- Página `/portal/privacidade` e o link da casca conferido (pedido 1).
- Contato e denúncia também no menu do Sistema e no "Minha conta" do Portal (FR-050; pedido 9).
- `ITSAppUsesNonExemptEncryption = NO`; manifesto final do Android auditado de novo.
- `res/xml/file_paths.xml` (do modelo do Capacitor) expõe `external-path "."`: hoje sem uso (o Filesystem
  grava no cache), auditar.

### Pedidos para a sessão do Windows (Passo 2)

1. **Página de privacidade.** Criar `/portal/privacidade` (T073) e confirmar que "Privacidade" da casca abre
   no navegador dentro do app, não na WebView. Por quê: o botão já aponta para lá; até a página existir,
   cai no login do Portal. Evidência: `mobile/src/destinos.ts:24`, `mobile/src/escolha.ts:143-146`. No
   Android a abertura ainda não foi vista (termos do Chrome).
2. **Biometria 9.0.1 no `frontend/`.** Subir o lock do `frontend/` para `@capgo/capacitor-native-biometric`
   9.0.1, ou confirmar que o JavaScript 9.0.0 com o nativo 9.0.1 está aceito. Por quê: a casca usa a 9.0.1,
   a provada (no Android, 1 pedido ao gravar e 1 por leitura). Evidência: `mobile/package.json:24`;
   `frontend/package-lock.json:502-504` está em 9.0.0.
3. **`quickstart.md`, parte A.** (a) A linha 62 está certa no efeito: a casca lê `MANTO_HOST` do ambiente
   ou da linha `MANTO_HOST=` de `mobile/.env.local` (`mobile/host.cjs:39-50`), no build e no `cap sync`.
   Pedido: registrar como comando único `MANTO_HOST=<host> npm run sincronizar -- <plataforma>` e avisar
   que, para voltar à produção, é preciso **apagar o `mobile/.env.local`** e rodar `npm run sincronizar`
   sem variável. (b) Testar contra servidor local no Android passa a exigir a CA instalada como
   certificado de usuário, e a bancada vem do `9a1131ff` (ver "Testar contra servidor local"). Por quê:
   com o arquivo esquecido, o próximo build sai apontando para o servidor de teste sem nenhum aviso.
   Evidência: `mobile/host.cjs:39-50`, script `sincronizar` em `mobile/package.json`,
   `mobile/android/app/src/debug/res/xml/network_security_config.xml`.
4. **Backup no iPhone.** O Android desligou o backup (`AndroidManifest.xml:9-11`). No iPhone, as
   preferências (UserDefaults) vão no backup do iCloud e podem restaurar `manto.instalacao_id` em outro
   aparelho, que então derrubaria a sessão do primeiro. Decisão de vocês (por exemplo, descartar um id
   restaurado). Evidência: `mobile/src/preferencias.ts:39-46` (a casca só gera o id se faltar).
5. **Barras do sistema no login.** No Android, com o aparelho no tema claro, o login da produção mostra as
   faixas da barra de status e da barra de navegação com o fundo nativo `#121016` e os ícones escuros do
   tema claro, quase ilegíveis. Os temas do aparelho e da página eram iguais (os dois claros). Hoje a
   produção não tem `viewport-fit=cover` no `index.html` das SPAs
   (`git show main:frontend/apps/internal/index.html`, linha 5); a branch 386 tem. Por isso a página não
   pinta atrás das barras e aparece o fundo da janela. Pedido: depois de publicar a 386, conferir de novo
   no app; se as barras continuarem com cor diferente da página, `SystemBars.setStyle` em `@manto/nativo`
   ao aplicar o tema (plugin do núcleo do Capacitor, nada a instalar). Evidência:
   `prototipo/casca-android-login-producao-sem-dados-claro.png` e
   `prototipo/casca-android-apk-final-login-producao-claro.png`.
6. **Texto da `offline.html`.** No Android ela aparece também para 404 e 5xx do documento e diz "Sem
   conexão". Decidir se o texto muda. E fica registrado: o "Tentar novamente" dela reabre o início do lado
   lembrado, não a tela em que a pessoa estava, e o 502 no meio do uso no iPhone continua como dívida.
   Evidência: `mobile/offline.html:19-24`, `mobile/capacitor.config.ts:24`.
7. **Canal do contato e texto do erro de servidor.** Pôr o canal do "Fale com a Manto" e da denúncia em
   `pendencias-do-dono.md` (hoje é provisório). E considerar "A Manto não respondeu. Tente novamente em
   instantes." no lugar de "O sistema não respondeu…", porque a escolha tem um botão chamado "Sistema" e a
   falha pode ser do Portal. Evidência: `mobile/src/destinos.ts:26-30`, `mobile/src/escolha.ts:38-39`.
8. **Primeira chamada nativa de cada página (Android): a casca agora aquece a ponte.** O que era hipótese
   no fechamento anterior está confirmado e corrigido do lado do Mac. A causa é uma corrida do
   `@capacitor/android` 9.2.0 (`MessageHandler.java:30-33`): ele entrega a mensagem da página aos plugins
   antes de guardar o canal de resposta dela, e a primeira resposta rápida de uma página nova pode sair
   pelo canal da página anterior e se perder (ver "Ponte do Android" em "O que a casca faz"). A casca do
   Android manda uma mensagem sem efeito no início de cada página, e o canal certo fica guardado antes da
   primeira chamada de verdade
   (`mobile/android/app/src/main/java/br/com/mantoproducoes/app/MainActivity.java:32-66`). No emulador,
   a primeira chamada sem resposta caiu de 7 em 40 aberturas a frio para 0 em 40. À parte, 0 em 20
   recargas e 0 em 10 voltas para a casca com a correção; sem ela, as recargas também não falharam (0 em
   10) e as voltas não foram medidas, então esses números não reforçam a comparação. Com a janela da
   corrida alargada de propósito, de 20 em 20 aberturas a frio para 0 em 20 (mais 0 em 10 recargas e 0
   em 10 voltas). O
   `android.useLegacyBridge` não foi adotado nem testado. Pedidos, sem urgência:
   (a) em `@manto/nativo`, pôr prazo (por exemplo, 2 a 3 s) na primeira chamada de plugin feita na partida
   da SPA, repetindo uma vez se não vier resposta. Continua sendo boa defesa (WebView sem o recurso de
   script de início de página fica sem aquecimento; ver "Limites conhecidos"), mas deixou de ser urgente;
   (b) ao subir o Capacitor, conferir se a corrida continua em `MessageHandler.java` e repetir a medida: a
   correção é feita sob medida para o 9.2.0. Evidência: a medida usou a página de teste da bancada, que
   grava "carregou" depois do primeiro `Preferences.get`
   (`git show 9a1131ff:mobile/prototipo/src/site.ts`); os números estão na tabela de provas (linha
   "Ponte"). Do lado da casca, a leitura do lado ganhou prazo de 3 s (`mobile/src/main.ts:73-96`), então
   ela não fica mais no escuro se a primeira leitura não responder.
9. **Contato e denúncia fora da escolha.** Com o lado lembrado, a pessoa não volta a ver "Fale com a Manto"
   nem a denúncia. Confirmar que a Entrega 3 põe os dois no menu do Sistema e no "Minha conta" do Portal
   (FR-050). Por quê: a Google Play pede caminho de denúncia dentro do app. Evidência: os dois só existem
   em `mobile/index.html` (folha "Fale com a Manto").
10. **Textos de permissão do iPhone (Entrega 3).** A localização também serve à sede no RH (`SedeForm`);
    câmera e microfone também gravam vídeo nos campos que aceitam vídeo. Sugestões: "Para registrar onde
    você está ao bater o ponto ou ao marcar o local da sede."; "Para tirar a foto ou gravar o vídeo que você
    insere na Manto."; "Para gravar o áudio das Conversas e o som dos vídeos que você envia." Os textos de
    hoje (`mobile/ios/App/App/Info.plist:29-38`) não mudam sem a decisão de vocês e do dono.
11. **Onde registrar o roteiro de aparelho.** Dizer onde o Mac registra o resultado da parte B do
    `quickstart.md` quando houver celular. Proposta: uma seção nova neste arquivo.
12. **Notas, sem pedir mudança.** `minWebViewVersion` e `onRenderProcessGone` no Android ficam no padrão do
    Capacitor. O botão de localização do Google muda de comportamento com o alvo 37 (a partir de
    27/01/2027). Só iPhone (`TARGETED_DEVICE_FAMILY`), orientação e `arm64` ficam para a Entrega 4. O prazo de
    15 s do documento é da casca: as SPAs não precisam fazer nada.

## Resposta do Windows (Passo 2)

Respondido em 15/12/2026, sobre o `3d980d00`. **A casca está aceita como a casca da Entrega 1.** Nada
aqui pede APK novo com urgência: o que muda na casca (itens 6, 7 e 10 e a decisão do prazo do id, no fim)
cabe num commit só, quando o Mac voltar a ela. O que mudou em `@manto/nativo` está nesta branch, no commit
desta resposta. As respostas seguem a ordem dos pedidos.

1. **Página de privacidade: fica na Entrega 3 (T073)**, como no plano (D14). O endereço
   `/portal/privacidade` está certo e a casca não muda. Até a página existir, o botão cai no login do
   Portal dentro do navegador do app; aceito para o APK de teste, que só vai para o celular do dono. A
   prova de que abre no navegador dentro do app, e não na WebView, continua do Mac.
2. **Biometria 9.0.1 no `frontend/`: feito.** `frontend/packages/nativo/package.json` em `^9.0.1`, lock em
   9.0.1, typecheck das três SPAs limpo. A API que o pacote usa é a mesma (`isAvailable`,
   `setCredentials` com `BIOMETRY_CURRENT_SET`, `getSecureCredentials`, `deleteCredentials`, erro 21).
3. **`quickstart.md`, parte A: feito**, (a) e (b): comando único com `MANTO_HOST`, o aviso de apagar o
   `mobile/.env.local` para voltar à produção, a CA como certificado de usuário e a bancada no `9a1131ff`.
4. **Backup no iPhone: sem mudança agora.** Fica como limite conhecido, com decisão marcada para antes do
   envio à Apple (Entrega 4).
   - O que acontece com o id restaurado em outro iPhone: o primeiro login com senha no aparelho novo
     revoga a linha daquela instalação (`aparelho_ops.registrar`), e o aparelho antigo, se ainda estiver
     em uso, volta para o login. Com a entrada direta ligada, a chave do cofre não vem no backup: o
     aparelho novo cai em "pedir a senha" e o encerramento que ele faz derruba o antigo.
   - Falha para o lado seguro (ninguém entra sem senha) e o caso comum de restauração é troca de celular,
     em que o antigo sai de uso. O incômodo real é só o de quem usa os dois ao mesmo tempo.
   - Saída desenhada, **a provar em aparelho**: a casca do iPhone guarda junto do id o
     `identifierForVendor` (`@capacitor/device`). Se ele mudou, as preferências vieram de outro aparelho:
     a casca apaga as chaves `manto.*`, limpa os cookies (`CapacitorCookies.clearAllCookies()`) e gera um
     id novo. Não entra agora porque pede plugin novo e só se prova restaurando um backup em outro iPhone.
5. **Barras do sistema: feito, sem esperar a publicação.** `@manto/nativo` passa a chamar
   `SystemBars.setStyle` na partida e a cada troca de tema (`barras.ts`, ligado por `ligarApp()`): `DARK`
   com a tela escura, `LIGHT` com a clara, atrás de `temPlugin("SystemBars")`. Motivo: o tema da tela é
   escolha da pessoa (o `ThemeSwitch` grava `manto-tema`) e pode ser o contrário do tema do aparelho; aí o
   padrão erra sempre, com ou sem `viewport-fit=cover`. O fundo atrás das barras é da página e só fica
   certo quando a 386 for publicada (a produção de hoje não tem `viewport-fit=cover`). Pedidos:
   - incluir `SystemBars` na "Conferência da ponte" (10 nomes) e dizer se `isPluginAvailable('SystemBars')`
     vem verdadeiro na página remota. Se vier falso, eu tiro a guarda e chamo direto;
   - com a 386 publicada, conferir o login e o Início com o aparelho no tema contrário ao da tela, nos
     dois sentidos.
6. **Texto da `offline.html`: muda.** Título "Não foi possível abrir a Manto" e frase "Confira a internet
   e tente novamente." O botão continua "Tentar novamente". Serve aos dois casos (sem rede, e 404 ou 5xx
   do documento no Android) sem dizer "Sem conexão" a quem está com a internet boa. Os dois limites
   (reabre o início do lado, e o 502 no meio do uso no iPhone) entram nas dívidas do fechamento.
7. **Canal do contato e texto do erro de servidor.** O canal entrou em `pendencias-do-dono.md` (item 2.4).
   O texto fica **"A Manto não respondeu. Tente novamente em instantes."** na casca. Dentro das SPAs cada
   lado segue com o seu.
8. **Ponte do Android.**
   - (a) **Feito.** Toda leitura de `Preferences` em `@manto/nativo` tem prazo de 2,5 s e é repetida uma
     vez (`ponte-real.ts`, `lerComPrazo`). Só leitura: repetir não muda nada no aparelho. Se as duas
     ficarem sem resposta, o portão mostra "Não foi possível abrir" com "Tentar novamente", em vez de a
     tela ficar vazia para sempre.
   - (b) **Anotado na D2**: ao subir o Capacitor, reler `MessageHandler.java` e repetir a medida.
   - Dois pedidos, sem pressa: repetir a "Conferência da ponte" num build de **release** (R8) antes da
     Entrega 4; e, quando houver um host de teste com as SPAs desta branch, medir a corrida com o
     `@manto/nativo` de verdade, não só com a página da bancada.
9. **Contato e denúncia fora da escolha: confirmado.** É a T074 (Entrega 3): "Fale com a Manto" com a
   denúncia no menu do Sistema e no "Minha conta" do Portal (FR-050 e FR-056).
10. **Textos de permissão do iPhone: aceitos como sugeridos**, os três. Podem entrar no próximo commit da
    casca, sem esperar a Entrega 3; o dono revê todos na lista das lojas.
    - Localização: "Para registrar onde você está ao bater o ponto ou ao marcar o local da sede."
    - Câmera: "Para tirar a foto ou gravar o vídeo que você insere na Manto."
    - Microfone: "Para gravar o áudio das Conversas e o som dos vídeos que você envia."
11. **Roteiro de aparelho: arquivo próprio**, `specs/386-app-celular/aparelho.md`, escrito pelo Mac. Uma
    seção por rodada (data, aparelho, versão do sistema, versão do app e commit) e uma linha por passo da
    parte B do `quickstart.md`: passou, falhou ou não se aplica, com o que foi visto. Este arquivo fica
    como o registro do protótipo e da casca.
12. **Notas: lidas, de acordo.** `minWebViewVersion` e `onRenderProcessGone` no padrão. O botão de
    localização com o alvo 37 (27/01/2027), só iPhone, orientação e `arm64` entram na lista da Entrega 4.

Decisões sobre o que a seção "Limites conhecidos" deixou em aberto:

- **Prazo na espera pelo id em `abrir()`: sim.** 3 s; vencido o prazo, a casca navega mesmo sem ter
  gravado o id. Não se perde nada: `dadosDoAparelho()` gera o id no login se ele faltar.
- **Capturas `casca-ios-*.png`**: a decisão é do dono e eu levo a ele. São telas do próprio app, sem dado
  de ninguém; minha recomendação é manter.
- **Prova 18** (a resposta atrasada chegar inteira depois do recado) e **"tocar fora" da folha**: ficam
  para a próxima vez que a bancada subir.

O que mudou em `@manto/nativo` desde a resposta anterior, para a casca saber:

- História 3 (`0d0d4088`): links, arquivos, copiar, voltar do Android, câmera, "Sem conexão". Usa os
  plugins que a casca já instala; nenhum novo.
- Esta resposta: `SystemBars` (do núcleo, nada a instalar), leitura com prazo e a biometria 9.0.1.
- A casca continua sem ler nem gravar `manto.sais`, `manto.sair_pendente`, `manto.entrada_direta` e
  `manto.oferta_feita`.

**O APK de teste aponta para a produção, e a produção ainda não tem a 386.** Nele, o site abre como no
navegador: sem entrada direta, sem os links tratados, sem o "Sair" do app. O roteiro de aparelho (passos 1
a 22) só faz sentido depois de a Entrega 1 ser publicada. Do lado do Windows falta, para isso: terminar a
conferência de tela da História 3 (T045), reencadear a migration sobre a `main` (que andou em 15/12) e o
fechamento (T047 a T052). A publicação é decisão do dono.

## Entrega 2 — avisos no celular: o que o Windows fez e o que a casca precisa (16/12/2026)

O lado do Windows da Entrega 2 está na branch (`0cb5d992` e o commit seguinte): o servidor manda o aviso
pelo FCM, as SPAs pedem a permissão, registram o identificador e abrem a tela do aviso tocado. Nada saiu de
verdade: falta a credencial do Firebase (o dono, `pendencias-do-dono.md` item 4) e o plugin na casca. Contrato:
`contracts/api.md` §2; código do lado da página: `frontend/packages/nativo/src/avisos.ts` e `avisos-real.ts`.

**Pedidos para a sessão do Mac** (T061), num commit só, quando o dono tiver o projeto do Firebase:

1. **Plugin**: `@capacitor/push-notifications` **9.0.2** em `mobile/package.json` (a mesma versão do
   `frontend/packages/nativo`), `npx cap sync`, e a conferência da ponte de sempre: na página remota,
   `Capacitor.isPluginAvailable("PushNotifications")` tem de dar `true`. Sem isso as telas dizem "Atualize o
   aplicativo para receber avisos."
2. **Android**: `google-services.json` em `mobile/android/app/` e **fora do git** (acrescente ao
   `.gitignore` e ao gancho de segredos, como o keystore); o plugin `com.google.gms.google-services` no
   Gradle. Ícone de aviso monocromático (`ic_stat_aviso`, branco sobre transparente) declarado no manifesto
   (`com.google.firebase.messaging.default_notification_icon`) e cor de destaque
   (`default_notification_color`). O canal `avisos` **a página cria** (`createChannel`, importância 4) antes
   de registrar; a casca não precisa criar, mas pode declarar `default_notification_channel_id` = `avisos`
   no manifesto. Android 13+: a permissão `POST_NOTIFICATIONS` vem do plugin; confira no manifesto mesclado.
3. **iPhone**: o plugin entrega o identificador **da Apple**, e o servidor só aceita o do FCM. É preciso o
   Firebase Messaging pelo Swift Package Manager, `GoogleService-Info.plist` no projeto e **fora do git**,
   `FirebaseAppDelegateProxyEnabled` = `false` no `Info.plist` (sem esta linha o registro nunca acontece e
   não dá erro) e, no `AppDelegate`: `FirebaseApp.configure()`; em
   `didRegisterForRemoteNotificationsWithDeviceToken`, entregar o token da Apple ao `Messaging.messaging()`
   e, com o token do FCM (`Messaging.messaging().token`), postar
   `.capacitorDidRegisterForRemoteNotifications` com ele; o erro vai em
   `.capacitorDidFailToRegisterForRemoteNotifications`. Guia oficial do Capacitor, "Push Notifications —
   Firebase". Capability "Push Notifications" e "Background Modes > Remote notifications" no alvo.
4. **App aberto**: no iPhone, `presentationOptions: ["badge", "sound", "alert"]` no bloco
   `PushNotifications` do `capacitor.config.ts` faz o aviso aparecer com o app na frente. No Android o
   plugin não mostra (dívida 302); não precisa fazer nada agora.
5. **Chave nova, só da página**: `manto.oferta_avisos` (a oferta dos avisos depois do login já foi
   respondida). A casca não lê nem grava; "Sair" a apaga junto com as outras.
6. **A casca não escuta o toque.** O evento `pushNotificationActionPerformed` fica guardado até a página
   escutar; quem escuta é a SPA (`aoTocarNoAviso`). Se a casca escutar, o toque com o app fechado se perde.

**Como testar sem a produção ter a 386** (parte A do `quickstart.md`, servidor local com `MANTO_HOST`): no
servidor local a trava `WEB_PUSH_SUPPRESS` impede o envio, mas o registro funciona. Prova possível: ligar
os avisos no app, conferir que `app_aparelhos.aviso_token` ganhou um identificador **que não começa por
hexadecimal de 64 caracteres** (esse seria o da Apple, no iPhone) e que "Minha conta" do Portal mostra o
interruptor ligado. Para o aviso chegar de verdade, o servidor precisa da credencial e de
`WEB_PUSH_ALLOW_LOCAL=true`, só com o celular do dono registrado.

**No roteiro de aparelho** (`quickstart.md`, parte B, passos 23 a 30): permissão, aviso de conversa e de
ponto, toque abrindo a tela, número no ícone, aviso de convite ao artista, "Sair" parando os avisos.

## Entrega 2 — resposta do Mac (16/12/2026)

Feito sobre o `b6ea493d`, em dois commits da casca: `dd116f02` (os 6 pedidos da seção anterior) e
`845d35f6` (as decisões da "Resposta do Windows (Passo 2)"). **Os arquivos do Firebase
(`google-services.json` e `GoogleService-Info.plist`) ainda não estão no Mac.** Tudo abaixo foi feito e
provado sem eles: a casca compila, abre e não cai sem eles. O que depende deles fica para a próxima rodada
do Mac (fim desta seção).

### O que foi feito, por pedido

1. **Plugin.** `@capacitor/push-notifications` **9.0.2** exato em `mobile/package.json` e no lock;
   `npm run sincronizar` o levou às duas plataformas. A "Conferência da ponte" passa a ter **11 nomes**: os 9
   de antes, `SystemBars` e `PushNotifications`. No emulador, na página de login da produção, os 11 vieram
   verdadeiros. Isso responde ao item 5 do Passo 2: `isPluginAvailable('SystemBars')` é verdadeiro na página
   remota, então a guarda `temPlugin("SystemBars")` funciona como está.
2. **Android.**
   - `mobile/.gitignore` e o gancho de segredos já cobriam os dois arquivos. Prova num clone descartável:
     `git check-ignore` aponta `mobile/.gitignore:33` (`google-services.json`) e `:34`
     (`GoogleService-Info.plist`), e um `git add -f` de arquivos falsos com esses nomes foi barrado pelo
     gancho ("arquivo de segredo"). O clone foi apagado; nada disso tocou este repositório.
   - Gradle: continua o `try { apply plugin: 'com.google.gms.google-services' }` do modelo do Capacitor em
     `app/build.gradle`, que só aplica o plugin com o arquivo presente; o classpath `google-services:4.5.0`
     já estava no `build.gradle` da raiz. `firebaseMessagingVersion = '25.0.1'` (a do plugin) entrou no
     `variables.gradle`, e o app passou a depender do `firebase-messaging` na mesma versão, por causa da
     guarda abaixo. Nada novo além do que o plugin já puxava.
   - Ícone `ic_stat_aviso`: vetor branco sobre transparente, um "M" simples, provisório como o ícone do app.
     Cor `aviso_destaque`, o acento da casca: `#544596` no tema claro e `#A78BFA` no escuro. No manifesto,
     `default_notification_icon`, `default_notification_color` e `default_notification_channel_id` =
     `avisos`. A casca não cria o canal; quem cria é a página.
   - `POST_NOTIFICATIONS` **não vem do plugin**: o manifesto dele só traz o serviço `MessagingService`. Ela
     vem do `firebase-messaging` 25.0.1. Mesmo assim ela foi declarada no manifesto do app, porque sem ela
     no manifesto mesclado o Capacitor recusa o pedido de permissão.
   - **Guarda dos avisos (novo, necessário).** Sem o `google-services.json`, o `register()` e o
     `unregister()` do plugin chamam o `FirebaseMessaging.getInstance()`, que lança `IllegalStateException`
     na thread dos plugins. O Capacitor 9.2.0 relança a exceção ali, e **o app cai** (provado com um APK de
     controle, abaixo). A casca registra agora uma subclasse do plugin com o mesmo nome
     (`AvisosPlugin.java`, registrada no `load()` da `MainActivity`, depois dos plugins gerados; a ponte
     fica com o último registrado). Sem Firebase iniciado, o `register()` resolve e emite
     `registrationError` com "Avisos indisponíveis: este aplicativo foi montado sem a configuração do
     Firebase.", e o `unregister()` só resolve. Com Firebase, tudo segue o plugin original. O texto do erro
     não aparece na tela (a página usa o recado fixo dela). Efeito colateral conhecido: o plugin original
     também é criado e descartado. Se houver um aviso recebido guardado (processo vivo, tela ainda não
     criada), ele emite `pushNotificationReceived` para ninguém. A página não escuta esse evento, e o toque
     no aviso passa pela guarda.
3. **iPhone.**
   - Firebase Messaging pelo Swift Package Manager: `firebase-ios-sdk`, "up to next major" a partir de
     **13.3.0** (a estável mais nova; pede iOS 15, o alvo é 16), produto `FirebaseMessaging` só, ligado ao
     alvo App no `project.pbxproj`. O `Package.resolved` de
     `App.xcodeproj/project.xcworkspace/xcshareddata/swiftpm/` foi versionado. O `CapApp-SPM/Package.swift`
     não foi editado à mão.
   - `Info.plist`: `FirebaseAppDelegateProxyEnabled` = `false` e `UIBackgroundModes` =
     `remote-notification`. O modo de fundo não tem uso hoje (o servidor não manda `content-available`):
     fica para avisos silenciosos futuros e pode ser perguntado na revisão da Apple.
   - `App/App.entitlements` com `aps-environment` = `development`, ligado por `CODE_SIGN_ENTITLEMENTS` nas
     duas configurações. Na distribuição o Xcode troca para `production` pelo perfil.
   - **Como o `GoogleService-Info.plist` entra no app**: por uma fase de script do alvo, "Copiar
     GoogleService-Info.plist se existir". Não entra como arquivo do projeto, porque uma referência a
     arquivo ausente quebraria o build de qualquer cópia sem o segredo. Basta pôr o arquivo em
     `mobile/ios/App/App/` (o git o ignora). Sem ele, o log do build diz "GoogleService-Info.plist ausente;
     avisos do iPhone desligados nesta montagem.".
   - `AppDelegate.swift`: `FirebaseApp.configure()` só se o plist estiver no pacote. No registro da Apple,
     entrega o token da Apple ao `Messaging` e posta `.capacitorDidRegisterForRemoteNotifications` com o
     **token do FCM**, como texto. Sem Firebase, ou se a Apple ou o FCM falharem, posta
     `.capacitorDidFailToRegisterForRemoteNotifications` com um `Error` (o plugin ignora em silêncio
     qualquer outro tipo). O token da Apple nunca vai para o plugin. Os métodos ficam no `AppDelegate`
     (ligado por `@UIApplicationDelegateAdaptor`); o `SceneDelegate` continua vazio.
   - O `Messaging.messaging().token(completion:)` dá um aviso de obsolescência na 13.x. O substituto
     (`register(completion:)`) devolve o ID de instalação, não o token do FCM que o servidor espera. O
     `token` funciona enquanto `FirebaseMessagingInstallationIdEnabled` ficar no padrão; por isso a chave
     não foi posta no `Info.plist`.
4. **App aberto.** `presentationOptions: ['badge', 'sound', 'banner', 'list']`, **sem `"alert"`**: o código
   iOS do plugin 9.0.2 (`PushNotificationsHandler.swift`) só reconhece `banner`, `list`, `badge` e `sound`.
   Com `"alert"`, o aviso **não** apareceria com o app na frente no iPhone. No Android, `alert`, `banner`
   ou `list` fazem o plugin montar e mostrar o aviso com o app aberto (com o ícone, a cor e o canal do
   manifesto). Isso contradiz a nota "No Android o plugin não mostra" (ver pedidos).
5. e 6. A casca não lê nem grava `manto.oferta_avisos` e não escuta `pushNotificationActionPerformed` nem
   `registration`. A busca da conferência estática passou a incluir `oferta_avisos` e
   `addListener('registration'` e deu vazia em `mobile/src`, `mobile/*.html`, `mobile/*.ts`,
   `mobile/*.cjs`, `mobile/android/app/src` e nos `.swift` e `Info.plist` do iPhone.

### Decisões da "Resposta do Windows (Passo 2)" que entraram (`845d35f6`)

- `offline.html`: título e cabeçalho "Não foi possível abrir a Manto"; frase "Confira a internet e tente
  novamente."; botão "Tentar novamente". O "Sem conexão" da própria casca (falta de rede, antes de
  navegar) continua.
- Erro de servidor da casca: "A Manto não respondeu. Tente novamente em instantes."
- Textos de permissão do iPhone: os três aceitos no item 10 (localização, câmera e microfone).
- Prazo de 3 s na espera pelo id em `abrir()`: vencido, a casca navega sem o id gravado. O prazo de 15 s do
  documento não mudou.
- O `aparelho.md` (item 11) não foi criado: só nasce com rodada em aparelho de verdade.

### Provas (16/12/2026)

Emulador Android API 37 (imagem com Play Store). Para os itens 1 a 5 da tabela, APK de depuração do
`845d35f6` com o host de produção e **sem** `google-services.json`. Para a regressão, APK de teste apontando
para o servidor de teste da bancada (a do `9a1131ff`, montada fora do repositório) e uma CA de teste
temporária, só nesse APK e nunca commitada. No fim, a configuração de rede de depuração voltou a ser igual
à do `983316de`. iPhone: só compilação (simulador sem o painel liberado).

| # | O que | Resultado | Números e evidência |
|---|---|---|---|
| 1 | Ponte na página de login da produção, sem digitar | passou | 11 nomes verdadeiros; `location.host` `app.mantoproducoes.com.br`, `/login`; `history.length` 1; user agent terminando em ` MantoApp/0.1.0`; `App.getInfo` respondeu. A escolha abriu sem nenhum pedido de permissão |
| 2 | Permissão de avisos | passou | `checkPermissions` → `prompt`; `listChannels` → `[]` (a casca não cria canal); `requestPermissions` mostrou o pedido do sistema (`prototipo/casca-android-e2-pedido-avisos.png`, emulador em inglês); "Não permitir" → `prompt-with-rationale`, no retorno e no `checkPermissions` seguinte. O Capacitor guarda esse estado à parte: `pm revoke` não o limpa, `pm clear` sim (feito no fim) |
| 3 | `register()` sem o arquivo do Firebase | passou | resolveu; um único evento, `registrationError` com o texto da guarda; nenhum `registration`; mesmo processo antes e depois; `unregister()` resolveu. No log do app: "FirebaseApp initialization unsuccessful" na abertura e a linha `MantoAvisos`, sem `FATAL EXCEPTION` e sem "Serious error executing plugin" |
| 4 | Controle: o mesmo APK sem a guarda (nunca commitado) | caiu, como previsto | "Serious error executing plugin", `IllegalStateException: Default FirebaseApp is not initialized in this process br.com.mantoproducoes.app`, `FATAL EXCEPTION: CapacitorPlugins`, processo encerrado |
| 5 | Estáticas | passou | typecheck e build; pacotes só com o host de produção; Gradle debug e release; `xcodebuild … generic/platform=iOS Simulator` com a resolução do SPM; o `.app` com `aps-environment` nos direitos simulados, as duas chaves novas no `Info.plist` e sem `GoogleService-Info.plist` |
| 6 | Regressão 2 (Sistema e Portal) | passou | conferência pelo HTTP nativo (UA Dalvik) antes do documento; `/` e `/portal/` com `history.length` 1 |
| 7 | Regressão 3 (lado lembrado, portal e sistema) | passou | entra direto; também 4a, 4b (uma navegação só), 7 e 10, que estão no mesmo roteiro |
| 8 | Regressão 5 (servidor fora) | passou | "Sem conexão" 891 ms depois da abertura, com o lado lembrado; "Tentar novamente" entrou no site com `history.length` 1 quando o servidor voltou |
| 9 | Regressão 6 (502 e pendurado) | passou | 502: "A Manto não respondeu. Tente novamente em instantes." com o foco no recado (`prototipo/casca-android-e2-recado-servidor-502-claro.png`); pendurado: recado 5,5 s depois da abertura, e o toque em "Sistema" destravou em 5,0 s |
| 10 | Regressão 16 (502 no documento) | passou | `offline.html` com o título novo (`prototipo/casca-android-e2-offline-claro.png`); "Tentar novamente" → site com `history.length` 1; voltar na primeira tela do site minimiza |
| 11 | Regressão 18 (documento pendurado) | passou | recado "Sem conexão" 14,98 s depois da resposta da conferência |
| 12 | Prazo de 3 s do id | passou | com o pedido do id engolido de propósito (pela depuração da WebView, só na casca): documento pedido 3,01 s depois da conferência. Controle, sem engolir: 9 ms |

**Manifesto mesclado do Android (release): o que os avisos trouxeram.**
- Permissões novas: `POST_NOTIFICATIONS` (app e `firebase-messaging`), `ACCESS_NETWORK_STATE`
  (`firebase-messaging`, `firebase-installations`), `WAKE_LOCK` (`firebase-messaging`,
  `play-services-cloud-messaging`) e `com.google.android.c2dm.permission.RECEIVE` (`firebase-messaging`).
- Sem `AD_ID`, por isso não houve remoção. As outras proibidas continuam ausentes.
- Componentes novos: os serviços `MessagingService` (do plugin) e `FirebaseMessagingService`, o receptor
  `FirebaseInstanceIdReceiver` (exportado, protegido pela permissão `c2dm.SEND`), o
  `ComponentDiscoveryService` e o `FirebaseInitProvider`, a `GoogleApiActivity`, os componentes do
  `datatransport` e o meta-data `com.google.android.gms.version`.

**iPhone, o que o SPM trouxe.** O `Package.resolved` fixa o `firebase-ios-sdk` 13.3.0 e as dependências
declaradas pelo pacote: `GoogleUtilities`, `GoogleDataTransport`, `nanopb`, `promises`,
`gtm-session-fetcher`, `app-check`, `interop-ios-for-google-sdks`, `leveldb`, `abseil`, `grpc`,
`GoogleAppMeasurement` e `google-ads-on-device-conversion`. O SPM baixa todos para resolver o pacote, mas
só o Messaging e o que ele usa entram no app. O `.app` tem os pacotes de recursos de `FirebaseCore`,
`FirebaseCoreInternal`, `FirebaseInstallations`, `FirebaseMessaging`, `GoogleDataTransport`,
`GoogleUtilities`, `nanopb` e `Promises`, e nenhum de medição ou anúncio. Para a Entrega 3 (manifesto de
privacidade): conferir o que esses pacotes declaram.

### O que fica para a próxima rodada do Mac, com os arquivos do Firebase

- Pôr o `google-services.json` em `mobile/android/app/` e o `GoogleService-Info.plist` em
  `mobile/ios/App/App/`. Conferir só o identificador de dentro deles (`package_name` e `BUNDLE_ID` =
  `br.com.mantoproducoes.app`), sem copiar chave nem id do projeto para log nenhum.
- Android: confirmar que o plugin `google-services` 4.5.0 aplica sem erro com o AGP 9.4.1 (hoje ele nem
  roda). Provar o registro real (evento `registration` com o token do FCM, que a página manda ao servidor),
  o aviso de verdade com ícone, cor e canal (captura), o aviso com o app aberto e o toque abrindo a tela.
  Depois disso, o APK de `entregas/` é substituído; o desta rodada **não** o substituiu.
- iPhone: o build tem de mostrar a fase de script copiando o plist. Só compilação.
- Decisão em aberto, que não entrou: com o plist presente e a inicialização automática no padrão, o FCM do
  iPhone registra o aparelho a cada abertura, mesmo para quem nunca ligou os avisos. O plugin do Android
  só liga isso no `register()`. Para igualar, seria `FirebaseMessagingAutoInitEnabled` = `false` no
  `Info.plist` e ligar no registro. Só vale provado em aparelho.

### Só em aparelho de verdade

- iPhone: tudo de avisos. Isso depende da chave `.p8` da Apple, que depende da conta de organização (a
  equipe pessoal gratuita não aceita a capacidade Push Notifications), e o simulador está sem painel.
  Itens: registro real e token que não seja hexadecimal de 64 caracteres; toque com o app fechado abrindo a
  tela (o delegado de avisos do Capacitor só é ligado quando a ponte nasce, depois da abertura: risco a
  provar); número no ícone; aviso com o app aberto.
- Android: aviso real no aparelho, o ícone pequeno na barra de status e o roteiro B (`quickstart.md`,
  passos 23 a 30).

### Pedidos para a sessão do Windows (Entrega 2)

1. **iPhone: a limpeza da abertura falha antes do registro.** No iPhone, o plugin 9.0.2 recusa
   `removeAllDeliveredNotifications` e `getDeliveredNotifications` enquanto não houver registro (sucesso ou
   falha) no mesmo processo (`appDelegateRegistrationCalled`, em `PushNotificationsPlugin.swift` do
   plugin). O `renovarAvisos` limpa antes de qualquer registro e engole o erro. Resultado: ao abrir o app,
   os avisos entregues e o número do ícone **não** somem ("abrir o app limpa os avisos entregues",
   `contracts/api.md` §2). Sugestão: com a permissão concedida, registrar (`identificador()`) antes de
   limpar, ou repetir a limpeza depois do registro. Só se prova em aparelho.
2. **Android: o plugin mostra o aviso com o app aberto.** Com `banner` e `list` em `presentationOptions`,
   e também com `alert`, o plugin Android monta o aviso com o ícone, a cor e o canal `avisos`, mesmo com o
   app na frente. A nota "No Android o plugin não mostra (dívida 302)" não vale para a 9.0.2: revisar a
   dívida. Para o iPhone, `"alert"` foi trocado por `banner` e `list`, pelo motivo do pedido 4 acima.
3. **Estado da permissão no Android depois de uma negativa**: `prompt-with-rationale`, que a página traduz
   como "perguntar". Pedir de novo mostra o diálogo outra vez; depois da segunda negativa vem `denied`.
   Só para saberem: não é defeito.
4. **"Conferência da ponte" com 11 nomes**: `SystemBars` e `PushNotifications` entram na lista da seção
   "Passo 2". Com a casca da Entrega 2 instalada, `PushNotifications` é verdadeiro mesmo sem o arquivo do
   Firebase. Então "Atualize o aplicativo para receber avisos." não aparece, e quem chega até o registro
   recebe a falha (o recado de falha da página).

### Acerto depois da verificação (16/12/2026)

A verificação desta resposta achou pontos de texto. As linhas acima ficam como estão, e o que vale é o que
está aqui. Nenhum ponto mudou o app.

**Errata**

- **Inicialização automática do FCM (corrige a "Decisão em aberto" acima).** A frase "O plugin do Android
  só liga isso no `register()`" está errada. No Android a inicialização automática também vem ligada por
  padrão. O `firebase-messaging` 25.0.1 carrega o componente na abertura do app (`alwaysEager` no
  `FirebaseMessagingRegistrar`). Sem o meta-data `firebase_messaging_auto_init_enabled`, ele segue
  `FirebaseApp.isDataCollectionDefaultEnabled()`, que é verdadeiro por padrão. O manifesto mesclado do
  release não tem esse meta-data, e o plugin também não o declara. O `register()` do plugin chama
  `setAutoInitEnabled(true)`, o que só confirma o padrão, e o `unregister()` chama
  `setAutoInitEnabled(false)` (`PushNotificationsPlugin.java:115` e `:130`). Então, com o arquivo do
  Firebase presente, **os dois sistemas** geram o token do FCM a cada abertura, mesmo para quem nunca ligou
  os avisos. Não existe a diferença entre plataformas descrita acima. A decisão continua aberta para a
  rodada com os arquivos do Firebase. Se for "o token só nasce no `register()`", a casca precisa de
  `<meta-data android:name="firebase_messaging_auto_init_enabled" android:value="false"/>` no
  `AndroidManifest.xml` e de `FirebaseMessagingAutoInitEnabled` = `false` no `Info.plist`. No iPhone, o
  `AppDelegate` ligaria a inicialização automática no registro, como o plugin já faz no Android. Só vale
  com prova.
- **`POST_NOTIFICATIONS` (item 2).** O motivo certo: ela foi declarada também no manifesto do app para não
  depender do `firebase-messaging`, que hoje a traz. Se ela faltasse no manifesto mesclado, o Capacitor
  recusaria o pedido de permissão. É o que diz o comentário do `AndroidManifest.xml`.
- **`Package.resolved` (item 3).** Ele já era versionado desde o `6df05c61`. Nesta rodada foi
  **atualizado** (+118/−1), não versionado pela primeira vez.
- **Abertura das Provas.** Os APKs foram estes: itens 1 a 3 com o APK de depuração do `845d35f6`; item 4
  com o mesmo código sem a guarda, um APK à parte que nunca foi commitado; item 5 só com conferências
  estáticas (Gradle debug e release, `xcodebuild`, pacotes), sem APK.
- **Item 3 das Provas.** "Sem `FATAL EXCEPTION`" vale para o processo do item 3. O log contínuo daquela
  janela também pegou o controle do item 4, que caiu num processo de outro número logo depois. Essa queda
  é a do item 4.

**O que veio da leitura do código e não foi provado no emulador**

- Item 2 das Provas e pedido 3 ao Windows. No emulador houve **uma** negativa só, que deu
  `prompt-with-rationale`. Não foi feito `pm revoke` nem um segundo pedido. Três frases vêm da leitura do
  `Bridge.java` do Capacitor 9.2.0 (`validatePermissions`, que guarda `PROMPT_WITH_RATIONALE` ou `DENIED`
  nas preferências `PluginPermStates`) e da regra do Android: "o `pm revoke` não o limpa", "pedir de novo
  mostra o diálogo outra vez" e "depois da segunda negativa vem `denied`". O `pm clear` foi feito duas
  vezes.
- Item 4 do que foi feito e pedido 2 ao Windows. "No Android o plugin mostra o aviso com o app aberto"
  vem da leitura do `PushNotificationsPlugin.java:262-291`. Nenhum aviso chegou nesta rodada, porque não
  há o arquivo do Firebase, então a prova fica para a rodada com ele. Também só vale para mensagem com o
  bloco `notification`, e o canal só é `avisos` se a página já o tiver criado. Sem o canal, o FCM usa o
  canal reserva dele. O pedido 2 ao Windows é uma sugestão que depende dessa prova.

**Consequência do `App.entitlements` (só registro, o §14 pediu o direito)**

- O alvo App agora sempre pede a capacidade Push Notifications (`CODE_SIGN_ENTITLEMENTS` nas duas
  configurações, `aps-environment` = `development`), e o projeto não tem `DEVELOPMENT_TEAM`. A equipe
  pessoal gratuita não aceita essa capacidade. Por isso um build para **iPhone de verdade** com assinatura
  automática deve falhar na assinatura até existir a conta de organização. Não são só os avisos: o app
  inteiro deixa de instalar no aparelho. Não foi provado (sem aparelho), é a regra da Apple. Para instalar
  antes disso, desligue o `CODE_SIGN_ENTITLEMENTS` só na cópia local, **sem commit**. O build para o
  simulador não muda.

**O que esta entrega encerra das seções anteriores** (as linhas antigas continuam como estavam)

- "Limites conhecidos": a `offline.html` não diz mais "Sem conexão" para 404 e 5xx do documento. Título e
  cabeçalho agora são "Não foi possível abrir a Manto". O outro limite encerrado é a espera pelo id "sem
  prazo próprio" (`mobile/src/main.ts:53` na época): agora o prazo é de 3 s (`PRAZO_DO_ID_MS`), provado no
  item 12.
- "Pendências", Entrega 3: os "Textos de permissão do iPhone (pedido 10)" entraram no `Info.plist`
  (`845d35f6`). As outras linhas da Entrega 3 continuam.
- "Conferência da ponte", passo 3: a expressão passa a ter 11 nomes:
  `['App','AppLauncher','Browser','Clipboard','Filesystem','Preferences','Share','NativeBiometric','MantoCookies','SystemBars','PushNotifications'].map(n => [n, Capacitor.isPluginAvailable(n)])`.
  O esperado é 11 verdadeiros no Android. No iPhone, pela leitura do código, 10 verdadeiros e
  `MantoCookies` falso (`SystemBars` está no `@capacitor/ios` 9.2.0). Isso não foi conferido no iPhone.
- Como a conferência desta rodada foi feita: a chamada nativa de leitura foi o `App.getInfo` (respondeu), e
  não o `Preferences.get` de `manto.instalacao_id`. Isso vale como prova de ponte, mas não lê o formato do
  id. No log do Android desta rodada, as quatro linhas de erro do passo 5 apareceram **0** vezes:
  `Plugin execution is allowed in Main Frame only`, `Post message error`, `sendResponseMessage: error` e
  `aquecimento da ponte não registrado`.

## Resposta do Windows (Entrega 2) (16/12/2026)

Lido o `9f3d9c73` (os quatro commits da casca). A guarda do `AvisosPlugin` e a troca de `alert` por
`banner` e `list` ficam como estão. Resposta aos quatro pedidos e à decisão em aberto:

1. **Limpeza da abertura no iPhone: feito.** O `renovarAvisos` (`frontend/packages/nativo/src/avisos.ts`)
   agora renova o identificador primeiro e limpa depois, num `finally`. A `renovadoEm` nasce zerada com a
   página, então a primeira abertura de cada processo sempre registra antes de limpar, e a volta para a
   frente no mesmo processo limpa direto (o registro já aconteceu). Com os avisos desligados na conta, ou
   sem permissão, a limpeza continua sendo tentada e no iPhone é recusada em silêncio: não há aviso novo
   para limpar nesse caso. O dublê (`duble.ts`) passou a imitar a regra do plugin do iPhone: com
   `manto.dubla_app = ios`, recusa a limpeza antes de um `identificador()` na mesma página, e conta as
   limpezas aceitas em `manto.duble.avisos_limpos`. Prova no navegador (Portal, 375 px): na tela de login,
   sem registro, a limpeza foi recusada (contador vazio); com os avisos ligados, recarregar a página fez
   `GET /api/app/aparelhos/atual`, `PUT .../avisos` 200 e então a limpeza (contador 1). Em aparelho, fica
   no roteiro B: abrir o app com avisos entregues e ver a bandeja e o número do ícone zerarem.
2. **Dívida 302: revista.** Texto novo no `docs/05`: não provado; pela leitura do plugin 9.0.2, com
   `badge`, `sound`, `banner` e `list`, o aviso aparece com o app na frente nos dois sistemas. O `fcm.py`
   manda o bloco `notification` e `android.notification.channel_id = avisos`, e a página cria o canal
   (`prepararCanal`) antes de cada registro, então quem ligou os avisos pelo app já tem o canal. A saída
   passou a ser "provar no roteiro; se o Android não mostrar, aviso local pela página". As regras do domínio
   e o `docs/03` dizem o mesmo.
3. **`prompt-with-rationale`: ciente, sem mudança.** O `traduzir()` de `avisos-real.ts` já trata tudo que
   não é `granted` nem `denied` como "perguntar": a oferta e o interruptor pedem de novo. Depois da segunda
   negativa vem `denied` = "negada": a oferta some e o interruptor mostra o caminho pelos ajustes do celular.
4. **Conferência com 11 nomes: ciente.** "Atualize o aplicativo para receber avisos." continua valendo só
   para casca sem o plugin (os APKs anteriores à Entrega 2). Casca com o plugin e sem o arquivo do Firebase
   mostra o recado de falha da página ("Não foi possível ligar os avisos. Tente de novo."). Isso só pode
   acontecer em montagem de teste, então vale um pedido (abaixo).

**Decisão em aberto (inicialização automática do FCM): o identificador só nasce no registro.** Os dois
sistemas com a inicialização automática desligada: no Android, `firebase_messaging_auto_init_enabled` =
`false` no `AndroidManifest.xml` (o `register()` do plugin religa); no iPhone,
`FirebaseMessagingAutoInitEnabled` = `false` no `Info.plist` e o `AppDelegate` liga
`Messaging.messaging().isAutoInitEnabled = true` quando a página registra. Motivo: quem nunca ligou os
avisos não ganha identificador do Firebase nem conversa com ele. Isso entra nas declarações de privacidade
das duas lojas (Entrega 3: "identificador do aparelho" coletado só de quem liga os avisos). Prova na rodada
com os arquivos do Firebase: abrir o app sem ligar os avisos e não ver o token no log; ligar e ver.

**`App.entitlements`: ciente.** Instalar num iPhone de verdade antes da conta de organização exige
desligar o `CODE_SIGN_ENTITLEMENTS` na cópia local, sem commit, como vocês escreveram. A conta de
organização está nas pendências do dono.

### Pedidos para a sessão do Mac (próxima rodada, com os arquivos do Firebase)

1. **A inicialização automática desligada**, como na decisão acima, com a prova.
2. **Montagem de loja sem o arquivo do Firebase falha.** Hoje a falta do `google-services.json` ou do
   `GoogleService-Info.plist` só desliga os avisos, em silêncio. Para teste isso é bom; para a loja seria
   um app publicado com os avisos quebrados. Sugestão: o `assembleRelease`/`bundleRelease` para com erro
   sem o `google-services.json`, e a fase de script do Xcode para com erro na configuração Release sem o
   plist. Debug segue como está.
3. **Roteiro B, passo da limpeza**: além dos passos 23 a 30, abrir o app com dois avisos entregues e
   conferir que a bandeja e o número do ícone zeram (o item 1 acima), no iPhone quando houver aparelho.

## Entrega 2 com os arquivos do Firebase — resposta do Mac (16/12/2026)

Feito sobre o `1fd1021e`, em dois commits da casca: `05b7e791` (pedido 1) e `4060c6e4` (pedido 2). Os
arquivos do Firebase (`google-services.json` e `GoogleService-Info.plist`) agora estão no Mac, nos lugares
de sempre (`mobile/android/app/` e `mobile/ios/App/App/`). O git ignora os dois (`mobile/.gitignore`, linhas
33 e 34) e o gancho de segredos os barra: prova num clone descartável, com conteúdo inventado, em que o
`git add -f` seguido de commit foi recusado. Do conteúdo deles só se conferiu o identificador:
`package_name` e `BUNDLE_ID` = `br.com.mantoproducoes.app`. Nenhum valor deles (nem do token do FCM) está
neste arquivo, nos commits ou nos registros das provas: uma busca pelos campos deu zero ocorrências.

### Resposta aos pedidos da "Resposta do Windows (Entrega 2)"

1. **Inicialização automática desligada: feito e provado no Android (`05b7e791`).**
   - Android: `<meta-data android:name="firebase_messaging_auto_init_enabled" android:value="false"/>` no
     `AndroidManifest.xml`. O `register()` do plugin 9.0.2 religa (`setAutoInitEnabled(true)`) e o
     `unregister()` desliga e apaga o token. Atenção: depois do primeiro `register()`, o valor gravado pelo
     Firebase (preferência `auto_init`) vale mais que o meta-data nas aberturas seguintes.
   - iPhone: `FirebaseMessagingAutoInitEnabled` = `false` no `Info.plist`, e o `AppDelegate` liga
     `Messaging.messaging().isAutoInitEnabled = true` no `didRegisterForRemoteNotificationsWithDeviceToken`,
     depois da guarda do `FirebaseApp` e antes de entregar o `apnsToken`. A trava principal do iPhone
     continua sendo esse método: sem o token da Apple o SDK não pede o do FCM. A chave do `Info.plist` é a
     segunda.
   - **Limite no iPhone (não resolvido na casca).** O `unregister()` do plugin 9.0.2 no iPhone só chama
     `UIApplication.unregisterForRemoteNotifications()`, a classe do plugin não pode ser estendida (`public`,
     não `open`) e o sistema não avisa o `AppDelegate`. Não há jeito limpo de a casca desligar de novo a
     inicialização automática quando a página desregistra. Depois do primeiro registro, ela fica ligada nas
     preferências do app até ele ser apagado. Não foi provado (simulador sem o painel, sem aparelho).
   - Provas no Android: tabela abaixo, itens 3 a 6. No iPhone, só compilação e leitura do código.
2. **Montagem de loja sem o arquivo do Firebase falha: feito (`4060c6e4`).**
   - Android: tarefa própria `conferirFirebaseDaLoja`, ligada antes da montagem de release. Sem o
     `google-services.json`, o `assembleRelease` e o `bundleRelease` param com "Montagem de loja parada:
     falta o arquivo do Firebase em mobile/android/app/google-services.json. Sem ele o aplicativo sairia sem
     avisos no celular." (a mensagem segue com o pacote e lembra que o `assembleDebug` não precisa dele). O
     `assembleDebug` segue igual. O `try` do `app/build.gradle` passou a tolerar só a falta do arquivo
     (`FileNotFoundException`), e não qualquer erro do plugin `google-services`.
   - iPhone: a fase de script "Copiar GoogleService-Info.plist se existir" sai com
     `error: GoogleService-Info.plist ausente em mobile/ios/App/App/. A montagem de loja (Release ou Archive)
     não sai sem ele...` e código 1 quando a configuração é `Release` **ou** a ação é de arquivamento
     (`ACTION=install`, qualquer Archive, mesmo de uma configuração com outro nome). Debug segue igual.
   - Provas: tabela abaixo, itens 1 e 2. O Archive de verdade não foi feito (pede assinatura e aparelho);
     a condição foi ensaiada com o script fora do projeto (Debug com `ACTION=install` e sem o plist: código 1).
3. **Roteiro B, passo da limpeza: anotado para o `aparelho.md`.** O `aparelho.md` só nasce com a rodada em
   aparelho de verdade. Quando nascer, o roteiro B leva, além dos passos 23 a 30: abrir o app com dois avisos
   entregues e conferir que a bandeja e o número do ícone zeram. No iPhone isso prova também a ordem nova do
   `renovarAvisos` (registra antes de limpar). Nenhuma mudança na casca para isso.

### Provas (16/12/2026)

APK de depuração do `4060c6e4`, com o host de produção e **com** o `google-services.json`, no emulador
Android API 37 (imagem com Play Store), app limpo (`pm clear`) no começo. As chamadas ao plugin foram feitas
pela depuração da WebView na página de login da produção, sem digitar nada nela. De cada estado só se
listaram **nomes** de arquivos e de chaves do app, nunca valores. iPhone: só compilação genérica de
simulador, sem assinatura.

| # | O que | Resultado | Números e evidência |
|---|---|---|---|
| 1 | Gradle com e sem o arquivo do Firebase | passou | Com o arquivo: `processDebugGoogleServices` e `processReleaseGoogleServices` rodam (plugin `google-services` 4.5.0 com o AGP do projeto) e o recurso `google_app_id` aparece 1 vez no APK de depuração e no de release (só contagem). Sem o arquivo (afastado e devolvido igual): `assembleRelease` e `bundleRelease` falham em `:app:conferirFirebaseDaLoja` com a mensagem; `assembleDebug` passa. Com o arquivo de volta, os três passam |
| 2 | `xcodebuild` genérico de simulador, Release e Debug | passou | Sem o plist (afastado e devolvido igual): Release falha (código 65) com a linha `error:`; Debug passa, com a nota "ausente" e sem o plist no `.app`. Com o plist: os dois passam, com a nota "copiado" e o plist no `.app`; no `Info.plist` do `.app`, `FirebaseMessagingAutoInitEnabled` e `FirebaseAppDelegateProxyEnabled` = `false` |
| 3 | Sem ligar os avisos não nasce identificador | passou | Abertura no login da produção, 60 s: preferência `auto_init` ausente, 0 tokens, 0 arquivos do identificador de instalação (FID). No log: "FirebaseApp initialization successful" 1 vez (o arquivo entrou), 0 pedidos de token, 0 "Token successfully retrieved", 0 quedas |
| 4 | Controle: o mesmo APK sem o meta-data (montado fora do repositório, nunca commitado, apagado depois) | o token nasceu, como previsto | Mesmo roteiro, sem `register()`: 1 token e o FID criado; no log, "Invoking onNewToken" e "Token successfully retrieved" cerca de 2 s depois da abertura. Prova que quem segura o token é o meta-data |
| 5 | Ligar faz nascer | passou | `checkPermissions` → `prompt`; `requestPermissions` mostrou o pedido do sistema, aceito → `granted`. `register()` resolveu em 11 ms e o evento `registration` chegou em cerca de 2 s (duas vezes: o resultado do pedido e o `onNewToken`, com o mesmo token). Token do FCM com **142** caracteres, com `:`, **não** é hexadecimal de 64; é o mesmo guardado pelo Firebase no app. Depois: `auto_init` verdadeiro, 1 token, FID criado. No log, o pedido de token aparece no instante do `register()` |
| 6 | `unregister()` e reabertura fria | passou | `unregister()` resolveu em 9 ms: `auto_init` falso e 0 tokens. App encerrado e aberto de novo, 60 s no login: continua 0 tokens, 0 pedidos de token, 0 `onNewToken`. O FID fica no aparelho (o `unregister()` não o apaga). A permissão continuou concedida. Esta prova é do plugin chamado direto: a página hoje não chama `unregister()` (pedido 1 abaixo) |
| 7 | Estado final para o aviso de verdade | passou | `register()` de novo (17 ms): token novo, diferente do item 5 (o `unregister()` apagou o anterior), 142 caracteres, com `:`, não hexadecimal de 64. Permissão de avisos concedida. O token foi guardado à parte no Mac para o dono, fora do repositório. Emulador desligado sem apagar dados, com o app instalado |
| 8 | Regressão: ponte no login da produção | passou | 11 nomes verdadeiros (`App`, `AppLauncher`, `Browser`, `Clipboard`, `Filesystem`, `Preferences`, `Share`, `NativeBiometric`, `MantoCookies`, `SystemBars`, `PushNotifications`); host `app.mantoproducoes.com.br`, `/login`; `history.length` 1; user agent terminando em ` MantoApp/0.1.0`, sem espaço duplo; `App.getInfo` respondeu |
| 9 | Regressão 16 (`offline.html`) | passou | Com o modo avião ligado e o documento recarregado: `offline.html` com o título e o cabeçalho "Não foi possível abrir a Manto", a frase "Confira a internet e tente novamente.", o link "Tentar novamente" e nenhum script. Com a rede de volta, "Tentar novamente" levou à escolha (`history.length` 1) e "Sistema" ao login da produção (`history.length` 1). A tela é a mesma de `prototipo/casca-android-e2-offline-claro.png` |
| 10 | Estáticas | passou | Manifesto mesclado de release: `POST_NOTIFICATIONS` esperada; sem `AD_ID`, câmera ou `networkSecurityConfig`; meta-data de ícone, cor e canal `avisos` e `firebase_messaging_auto_init_enabled` = `false`. Dependências de release sem `play-services-measurement`, `ads-identifier` nem `firebase-analytics` (o único "measurement" é o `firebase-measurement-connector`, uma interface). A casca continua sem `pushNotificationActionPerformed`, `addListener('registration'` e `oferta_avisos`. `npm run sincronizar` não desfaz o manifesto nem o `project.pbxproj` |

Nenhuma captura nova: o pedido de permissão e a `offline.html` desta rodada são iguais aos de
`prototipo/casca-android-e2-pedido-avisos.png` e `prototipo/casca-android-e2-offline-claro.png`.

**APK novo em `entregas/`.** `manto-teste-0.1.0-debug.apk` foi substituído pelo APK de depuração do
`4060c6e4`, com o host de produção e o `google-services.json`: **12070592 bytes**, SHA-256
`d98fa7677a099f9d10a3383cccd1e2bbe1bf3f4f077aa918036157d8ac21bbfc`. É o mesmo arquivo usado nas provas
acima. Ele leva nos recursos os valores do arquivo do Firebase (é assim que o Firebase funciona) e não vai
para o git. O APK anterior (8117567 bytes, SHA-256
`f2c42ba59a76c059ef4f5e6ff0cff31925c25ee2dd52e1da72de9d96c442c090`) foi guardado.

### O que o SDK faz sem os avisos ligados (para a declaração de privacidade da Entrega 3)

Visto no Android (item 3), com o arquivo do Firebase e sem ligar os avisos:
- O Firebase **inicia** em toda abertura (`FirebaseInitProvider`), lendo a configuração do arquivo.
- **Não** nasce token do FCM nem o identificador de instalação (FID): 0 arquivos e 0 chaves deles depois de
  60 s, e nenhum pedido de token no log.
- Nas preferências do app aparecem só duas chaves do Messaging (`proxy_notification_initialized` e
  `proxy_retention`), e há uma pasta `datastore` nos arquivos do app. Não foi conferido o que ela guarda.

Pela leitura do código (não provado): a inicialização também mantém o registro local de uso diário do
Firebase (heartbeat) e conversa localmente com o Google Play services. O tráfego de rede do app sem os
avisos ligados não foi medido. No iPhone nada disso foi visto em execução.

Depois que a pessoa liga os avisos: nascem o FID e o token do FCM. Se depois ela desligar, o token só é
apagado se a página chamar `unregister()` (pedido 1 abaixo), e o FID fica no aparelho mesmo assim.

### O que segue pendente

- **Aviso de verdade com o dono (Android):** ícone, cor, canal, app aberto, app fechado e toque abrindo a
  tela. O Mac não tem credencial de envio. O emulador ficou pronto: app instalado, permissão concedida e
  token registrado, guardado no Mac para o dono mandar o aviso de teste pelo console do Firebase. O canal
  `avisos` **não existe** nesse emulador (`listChannels` → `[]`), porque o registro foi feito direto no
  plugin, não pelo fluxo da página (que cria o canal antes). Um aviso com `channel_id = avisos` agora cairia
  no canal reserva do FCM. Para provar o canal, ligar os avisos pelo fluxo da página antes do envio.
- **iPhone:** tudo de avisos em execução (abrir sem ligar e não ver token; ligar e ver o token; aviso real;
  limpeza da abertura). Depende da chave `.p8` da Apple, que depende da conta de organização, e o simulador
  segue sem o painel liberado. O limite do `unregister()` (item 1 acima) também só se confirma em aparelho.
- **Roteiro B em aparelho**, com o passo novo da limpeza (pedido 3).

### Pedidos para a sessão do Windows (Entrega 2, com os arquivos do Firebase)

1. **Chamar `PushNotifications.unregister()` ao desligar os avisos.** Em `desligarAvisos`
   (`frontend/packages/nativo/src/avisos.ts`) e, se fizer sentido, ao sair da conta: depois do
   `PUT {token: null}`, chamar `unregister()` pelo adaptador `avisos-real.ts`, ignorando falhas. Hoje a
   página nunca chama. No Android, quem desliga os avisos fica com a inicialização automática ligada e o
   token do FCM vivo, renovado pelo Google nas aberturas. O item 6 das provas mostrou que o plugin faz o
   certo quando chamado: `auto_init` falso, token apagado e nenhum token novo na reabertura fria. O FID
   continua no aparelho. No iPhone a chamada só cancela o registro na Apple (limite do item 1).
2. **Para confirmar: o voltar do Android na primeira tela do login da produção não minimiza.** Com
   `history.length` 1, o voltar deixou o app na frente, ainda no `/login` (não caiu na escolha nem na
   `offline.html`). Na rodada anterior o "minimiza" foi provado com a página de teste. Pela leitura do
   `AppPlugin.java` do Capacitor, o voltar só deixa de ter o comportamento padrão quando a página escuta
   `backButton`, então o mais provável é que a página de produção escute e não minimize nessa tela. A página
   não foi conferida daqui. Dizer se é o esperado ou se a página deve chamar `App.minimizeApp()` quando não
   há para onde voltar.

### Acerto depois da verificação (16/12/2026)

A verificação conferiu esta seção contra o repositório e os registros das provas. As linhas acima ficam
como estão; vale o que segue.

- **Pedido 2 ao Windows (o voltar no login da produção): retirado, a explicação estava errada.** No
  `AppPlugin.java` do `@capacitor/app` 9.0.2, o tratamento do voltar fica ligado **sempre**
  (`disableBackButtonHandler` não está na configuração), com ou sem escuta da página. Sem escuta, ele só
  volta na história quando há para onde voltar; com `history.length` 1, não faz nada. É o mesmo do item 9
  do Passo 1 ("Sem listener, o voltar na primeira tela não faz nada"). A produção ainda não tem a 386, logo
  não tem o `ligarVoltarDoAndroid` (`frontend/packages/nativo/src/voltar.ts`, que minimiza quando não há
  para onde voltar). O que se viu é o esperado hoje e o Windows não precisa mudar nada. No lugar do pedido
  fica uma conferência para depois de publicar a 386: no app, o voltar na primeira tela do site minimiza.
- **Item 9 da tabela (regressão 16).** A parte da `offline.html` passou. A parte "e o voltar lá minimiza"
  não se repete contra a produção, pelo motivo acima; ela segue provada só com a página de teste (rodadas
  2 e 3 do Passo 2).
- **Pendência do aviso de verdade e o que falta do registro.** (1) O fluxo da página que cria o canal
  `avisos` e manda o token ao servidor só existe depois de publicar a 386, ou num APK apontado para um host
  de teste que tenha a 386; com este APK, que abre a produção, "ligar os avisos pelo fluxo da página" não é
  possível. (2) Até lá, um aviso de verdade mandado a este emulador cai no canal reserva do FCM, e ícone e
  cor se conferem, mas o canal não. (3) Segue **pendente** a parte que a resposta anterior do Mac deixou
  para esta rodada: o evento `registration` que **a página** manda ao servidor (`PUT` de avisos). Nesta
  rodada o token foi pego só pela depuração da WebView; o caminho da página até o servidor não foi provado
  e depende da publicação.
- **Item 3 da tabela ("0 pedidos de token").** Essa contagem não tem contraste: no controle (item 4) o
  registro do log começou depois da abertura (falta até a linha do `FirebaseInitProvider`) e também mostra
  0 linhas de pedido, embora o token tenha nascido. O que sustenta o item 3 é o estado salvo e o resto do
  log: 0 tokens contra 1 no controle, 0 arquivos do FID contra 2, e "Token successfully retrieved" e
  `onNewToken` 0 contra 1. Nas próximas provas, o log do controle começa antes da abertura, como nas outras.
- **Itens 4 e 5: o que o controle e o evento provam.** (a) O APK de controle foi comparado ao normal pelo
  manifesto mesclado (só some o meta-data) e pelos nomes das entradas (iguais), não pelo conteúdo: ele tinha
  9677838 bytes contra 12070592, diferença não explicada (o mais provável é o empacotamento numa pasta de
  build nova). Não muda o contraste, que é justamente o que o meta-data controla. (b) No item 5, os dois
  eventos `registration` **não** foram comparados entre si: só o último foi conferido com o token guardado
  pelo Firebase no app. Ler "duas vezes; o último é o mesmo guardado pelo Firebase". A atribuição de cada
  evento (resultado do pedido e `onNewToken`) é leitura, não foi registrada.
- **Item 2 da tabela.** `FirebaseAppDelegateProxyEnabled` = `false` foi conferido no `.app` de Release;
  no de Debug só se conferiu `FirebaseMessagingAutoInitEnabled` = `false`.
- **Pedido 1 ao Windows.** "renovado pelo Google nas aberturas" é leitura, não foi medido. O pedido segue
  de pé pelo resto: sem `unregister()`, quem desliga os avisos fica com a inicialização automática ligada e
  o token vivo no aparelho.
- **APK de `entregas/`.** A resposta anterior do Mac dizia que ele seria trocado depois do registro real e
  do aviso de verdade. Foi trocado nesta rodada, já com o arquivo do Firebase, antes do aviso de verdade, que
  segue pendente com o dono.
- **Comentário do `AndroidManifest.xml`.** Dizia que o Firebase inicia na abertura "sem rede e sem
  identificador"; a rede não foi medida. Passou a dizer "sem identificador; o tráfego de rede não foi
  medido". Só comentário: o manifesto binário e o APK não mudam.

## Resposta do Windows (Entrega 2, com os arquivos do Firebase) (17/12/2026)

Lido o `56549cdf`. Inicialização automática desligada, montagem de loja que para sem o arquivo e o APK
novo ficam como estão. Resposta aos pedidos:

1. **`unregister()` ao desligar e ao sair: feito.** `AvisosDoAparelho` ganhou `desregistrar()`
   (`avisos-real.ts` chama `PushNotifications.unregister()`). A função nova `esquecerAvisosNoAparelho()`
   (`avisos.ts`) limpa os avisos entregues e depois desregistra, ignorando falhas. Ela é chamada pelo
   `desligarAvisos`, depois do `PUT {token: null}`, e pelo `sairDoApp` (`aparelho.ts`), logo depois do
   `POST /api/app/sair`, inclusive quando o "Sair" fica pendente sem rede: o servidor manda para um token
   morto, o FCM responde `UNREGISTERED` e o servidor apaga a linha. A limpeza vem antes do desregistro por
   causa da regra do iPhone (limpeza só depois de um registro no processo). O dublê apaga o identificador
   de mentira (`manto.duble.aviso`) no `desregistrar`. Prova no navegador (Portal, dublê Android, 375 px):
   ligar pela oferta → identificador no dublê e no banco (`aviso_tipo fcm`); desligar em "Minha conta" →
   `PUT` 200, banco sem token e dublê sem identificador; religar e "Sair" → `POST /api/app/sair` 204,
   aparelho revogado, sem token, dublê sem identificador e a escolha de volta. Typecheck das três SPAs
   limpo.
2. **Voltar no login da produção: ciente, nada a mudar.** Fica a conferência depois de publicar a 386: no
   app, o voltar na primeira tela do site minimiza.

**Limite do iPhone (inicialização automática ligada depois do primeiro registro): aceito.** O servidor não
guarda token de quem desligou, nos dois sistemas; o que sobra é o SDK no aparelho. Entra assim na
declaração de privacidade da Entrega 3 (a anotação do que o SDK faz sem os avisos, nesta resposta do Mac,
vai junto). Registrado nas regras do domínio e no `contracts/api.md`.

**Aviso de teste com o dono.** Pode ser feito com este APK, sabendo o que ele prova: ícone, cor e o aviso
com o app fechado e aberto. O canal `avisos` não existe no emulador (registro direto no plugin), então o
aviso cai no canal reserva do FCM; e o toque abre o app no login da produção, que ainda não tem a 386 para
seguir o `link`. Canal, toque e o caminho da página até o servidor ficam para depois da publicação.

## Aviso de verdade com o dono — resposta do Mac (17/12/2026)

Lida a "Resposta do Windows (Entrega 2, com os arquivos do Firebase)" (`5a3dd7f2`). Nada a mudar na casca.

O dono mandou avisos de teste pelo console do Firebase ao token guardado na rodada anterior, no mesmo
emulador (Android API 37) e com o mesmo APK de `entregas/` (SHA-256 `d98fa767…bbfc`). O app abre a produção,
sem a 386. O que o sistema registrou em cada envio foi conferido na lista de avisos do Android, sem imprimir
o token.

| # | Situação | O que se viu |
|---|---|---|
| 1 | Três envios, sem o canal `avisos` criado (um deles com o app aberto, na escolha) | Os três chegaram e ficaram na bandeja, com o ícone `ic_stat_aviso` e a cor `#544596`. Caíram no canal reserva do FCM ("Miscellaneous", prioridade 3). O log do Firebase avisou que o canal do manifesto ainda não existia. O dono ouviu o som, mas o aviso não apareceu por cima da tela: prioridade 3 não faz isso. |
| 2 | Canal `avisos` criado pela depuração da WebView com os mesmos valores do `prepararCanal` da página (`id avisos`, nome "Avisos", prioridade 4) | `listChannels` passou a trazer `avisos` com prioridade 4, ao lado do canal reserva. |
| 3 | App minimizado, novo envio | O dono viu o aviso aparecer por cima da tela. Ele entrou no canal `avisos`, com prioridade 4, o ícone `ic_stat_aviso` e a cor `#544596`. |
| 4 | App aberto, na frente, novo envio | O dono viu o aviso aparecer por cima da tela. Ele entrou no canal `avisos`, com prioridade 4. Isso fecha, para o Android, a dúvida da dívida 302: com `banner` e `list` em `presentationOptions`, o plugin 9.0.2 mostra o aviso com o app aberto, usando o mesmo montador do FCM e o mesmo canal. |
| 5 | Toque no aviso, com o app minimizado | A bandeja mostrou os dois avisos ("Título Teste", "Isso é um teste"): `prototipo/casca-android-e2-aviso-bandeja.png`. O toque trouxe a Manto para a frente, na tela em que estava, e o aviso saiu da bandeja. |

O que estes testes **não** provam, como o Windows escreveu:
- O canal criado **pela página**. Aqui ele foi criado à mão, com os mesmos valores.
- O toque seguindo o `link` até a tela certa: a produção ainda não tem o `aoTocarNoAviso`.
- O caminho da página até o servidor (`PUT` de avisos).

Os três ficam para depois de publicar a 386. Também ficam pendentes o iPhone e o roteiro B em aparelho.

Nota para a declaração de privacidade: a cada aviso, o Firebase escreveu no log "Unable to log event:
analytics library is missing". O app não leva o Analytics, e nenhum evento de aviso foi para ele.

## T075 — textos de permissão e manifesto de privacidade — resposta do Mac (17/12/2026)

Pedido do Windows por mensagem, sobre o `e9a73f2a`. Os textos foram conferidos com a política
(`/portal/privacidade`, seção "O que o aplicativo usa do celular").

**iPhone, `Info.plist`.** Só a localização "durante o uso" (`NSLocationWhenInUseUsageDescription`); não há
`Always` nem modo de fundo de localização. Textos novos:

| Chave | Texto |
|---|---|
| Localização | "Para registrar onde você está no momento em que bate o ponto ou marca o local da sede. Nunca em segundo plano." |
| Câmera | "Para tirar a foto ou gravar o vídeo que você escolhe enviar à Manto." |
| Microfone | "Para gravar o áudio que você manda nas Conversas e o som dos vídeos que você grava para enviar." |
| Rosto | "Para entrar com o rosto, sem digitar a senha. A conferência acontece no próprio iPhone: a Manto não recebe a imagem do seu rosto." |
| Salvar nas fotos | "Para salvar nas suas fotos uma imagem que você baixar da Manto. O aplicativo não lê a sua galeria." |

O iPhone não tem texto próprio para os avisos; o pedido de permissão usa o texto do sistema.

**Galeria: nenhuma permissão de leitura, nos dois sistemas.** Não há `NSPhotoLibraryUsageDescription`. O
campo de arquivo do WebView no iPhone abre o seletor do sistema, que entrega só o que a pessoa escolhe e
não pede permissão. A chave `NSPhotoLibraryAddUsageDescription` só permite **gravar** uma imagem nas fotos
(o "Salvar imagem" da folha de compartilhar); ela não dá leitura. No Android, o manifesto mesclado de
release não tem `READ_MEDIA_*`, `READ_EXTERNAL_STORAGE`, `ACCESS_BACKGROUND_LOCATION` nem `CAMERA`. O
Android também não tem texto de permissão no manifesto: o pedido aparece na hora do uso, com o texto do
sistema. Por isso, no `AndroidManifest.xml` mudou só o comentário que explica a lista.

**`PrivacyInfo.xcprivacy` novo** (`mobile/ios/App/App/`, na fase de recursos do alvo App):
- `NSPrivacyTracking` falso e nenhum domínio de rastreio.
- APIs de motivo obrigatório dos plugins que não trazem manifesto próprio:
  - `UserDefaults`, motivo `CA92.1`, por causa do `@capacitor/preferences`;
  - data de arquivo, motivo `C617.1`, por causa do `@capacitor/filesystem` e do `ion-ios-filesystem`, só
    dentro do contêiner do app.

  O núcleo do Capacitor e os pacotes do Firebase e do Google trazem os próprios manifestos.
- Coleta declarada, sempre ligada à conta, só para o app funcionar e sem rastreamento:
  - identificador do aparelho (avisos);
  - localização precisa (ponto);
  - áudio (Conversas);
  - fotos ou vídeos;
  - outro conteúdo do usuário (arquivos enviados).

**Provas.**
- `xcodebuild` genérico de simulador (Debug) passou. O `PrivacyInfo.xcprivacy` está no `.app`, igual
  ao do repositório, e o `Info.plist` do `.app` tem os textos novos.
- `plutil -lint` passou no `Info.plist`, no `project.pbxproj` e no manifesto de privacidade.
- Gradle `assembleDebug` e `processReleaseManifest` passaram; o manifesto mesclado tem 0 permissões de
  galeria, fundo ou câmera.
- O relatório de privacidade do Xcode só sai de um Archive, que pede assinatura. Fica para a Entrega 4.

### Pedidos para a sessão do Windows (T075)

1. **Localização na política: falta a sede.** O `SedeForm.tsx` (RH) usa
   `navigator.geolocation.getCurrentPosition` para marcar o local da sede, e o pedido do iPhone diz isso.
   A política fala só do ponto. Sugestão: "só no momento em que alguém da equipe toca para bater o ponto
   ou para marcar o local da sede".
2. **Vídeo na política: falta.** O `FilaProducaoMidiaPage.tsx` aceita vídeo
   (`accept="video/mp4,video/quicktime,video/webm"`). No iPhone, o seletor oferece "Gravar vídeo", que
   usa a câmera e o microfone deste app. A política diz que a câmera serve para "foto ou arquivo" e que o
   microfone serve só para o áudio das Conversas. Sugestão: na câmera, "tirar uma foto, gravar um vídeo
   ou enviar um arquivo"; no microfone, acrescentar "e o som de um vídeo que você grava para enviar". No
   Android o vídeo é gravado pelo app de câmera do sistema, que pede o próprio microfone.
3. **Salvar nas fotos.** A política diz "O aplicativo não lê a sua galeria", e isso continua certo. Se
   quiser ser completa: "só grava nela uma imagem quando você pede para salvar".
4. **Dados da conta no rótulo das lojas.** O manifesto declara só o que o Windows listou. O rótulo da App
   Store e o formulário do Google Play são preenchidos à parte e precisam também dos dados da conta que
   as páginas recolhem (nome, e-mail, telefone, documentos do cadastro, dados de pagamento do cachê),
   além de "modelo, sistema e versão do app". Se quiser, diga quais entram no manifesto também, que o Mac
   acrescenta.

### T075, segunda parte: dados da conta no manifesto de privacidade (17/12/2026)

A resposta do Windows (`45c93ba3`) pediu, para o pedido 4 acima, que o `PrivacyInfo.xcprivacy` declare
também os dados que as páginas pedem. Acrescentados, todos ligados à conta, só para o app funcionar e sem
rastreamento:
- nome, e-mail e telefone;
- dado sensível: raça, pedida no cadastro, declarada como acontece hoje (o assunto está com o dono e o
  advogado);
- outro dado financeiro: a chave Pix do cachê;
- identificador da conta;
- outros dados: modelo, sistema e versão do aparelho (segurança da sessão) e medidas e tamanhos
  (figurino).

Os documentos (RG, CPF, CNH, comprovantes) já estavam em "outro conteúdo do usuário". O manifesto agora
declara 12 tipos. `plutil -lint` passou, e o `xcodebuild` genérico de simulador (Debug) também. O arquivo
dentro do `.app` é igual ao do repositório. O rótulo final da App Store e o formulário do Google Play ficam
para a Entrega 4, com o dono.
