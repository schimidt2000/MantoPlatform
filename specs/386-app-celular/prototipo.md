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
