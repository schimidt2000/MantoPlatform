# pesquisar_capacitor

## Resumo

CAPACITOR EM 12/12/2026 — o que decide o projeto.

1) Versão: a maior atual é a 9 (9.0.0 em 30/11/2026; 9.2.0 em 11/12/2026). A 8 está em manutenção até 30/05/2027 (última: 8.7.1). A 9 exige Node 24+, Xcode 27 (macOS Tahoe 26.6+), AGP 9.4.1, Gradle 9.8.2, compile/target SDK 37, minSdk 26, iOS 16. A 8 exige Node 22+, Xcode 26 (macOS Sequoia 15.6+), AGP 8.13.0, Gradle 8.14.3, SDK 36, minSdk 24, iOS 15. Regra de decisão: se o Mac roda macOS 26.6+, começar na 9.2.x; se não roda, 8.7.x. Nos dois casos usar o JDK 21 da máquina (o JDK 25 não roda o Gradle 8.14 da linha 8 e gera aviso com o AGP 9.4.1 da linha 9). O Node 24 da máquina serve para as duas.

2) Android primeiro, no Windows, sem Android Studio: é possível. Basta JDK 21, Android SDK por linha de comando, o gradlew.bat que o Capacitor gera e adb. iOS fica para o Mac (Xcode obrigatório).

3) Padrão "casca local + site remoto": a documentação marca server.url e server.allowNavigation como "not intended for use in production". Mesmo assim, o caminho mais defensável é a casca local (seletor Sistema/Portal, biometria, tela offline) que navega para o site próprio listado em allowNavigation. A ponte nativa (window.Capacitor e plugins) funciona nas páginas remotas https do host liberado, no iOS e no Android, mas no Android só a partir de 9.2.0 / 8.7.0 / 8.3.9 (correção de 11/12/2026, issue #8661). Antes disso os plugins falhavam no Android. Fixar a versão mínima é obrigatório.

4) Pontos que quebram se ignorados:
- Cookie de sessão sem validade some a cada abertura (o Capacitor apaga no Android; o iOS descarta). O login precisa de cookie persistente emitido pelo servidor.
- window.open e target=_blank abrem fora do app no iOS, mesmo para o próprio domínio.
- Download de blob não funciona em nenhuma plataforma (issue fechada como "not planned" em 03/12/2026). Usar Filesystem + FileViewer/Share.
- window.print não funciona no WebView do Android.
- Microfone, câmera e localização exigem permissões no AndroidManifest e textos de uso no Info.plist.
- Qualquer XSS no site passa a ter acesso aos plugins nativos.

5) Plugins: os oficiais já têm versão 9 (push 9.0.2, file-viewer 3.0.0, inappbrowser 5.0.0). Não existe plugin oficial de biometria, armazenamento seguro nem badge. Para biometria na 9, @capgo/capacitor-native-biometric 9.0.0. Os da capawesome (badge, firebase messaging) e da aparajita ainda estão em 8.x no npm.

6) Apple: o risco principal é a diretriz 4.2 (app que é só um site reempacotado). Há relatos de reprovação mesmo com push e localização. A casca precisa de função nativa visível, contas de demonstração dos dois sistemas e exclusão de conta no Portal.

Limite desta pesquisa: a cota de leitura de páginas acabou no fim; os itens não confirmados estão em incertezas.

## Afirmações (39)

### A1 [informativo]
- A versão maior atual do Capacitor é a 9: 9.0.0 saiu em 30/11/2026 e a última estável é 9.2.0 (11/12/2026; dist-tag npm latest = 9.2.0, latest-8 = 8.7.1). A v8 (08/12/2025) está em manutenção até 30/05/2027, com suporte estendido até 30/11/2027. A v7 está fora de suporte.
- FONTE: https://capacitorjs.com/docs/main/reference/support-policy (Página consultada em 12/12/2026; releases em https://github.com/ionic-team/capacitor/releases (9.2.0 de 11/12/2026))
- FAZER: Começar na 9.2.x se o Mac rodar Xcode 27; caso contrário 8.7.x, sabendo que a manutenção acaba em 30/05/2027. Não usar 7 ou anterior.

### A2 [exige_acao]
- Requisitos do Capacitor 9: Node 24+; Xcode 27+; deployment target iOS 16.0; Swift Package Manager como padrão (CocoaPods só com --packagemanager CocoaPods; o guia diz que o CocoaPods Trunk deve ficar somente leitura em 02/12/2026); Android Studio 2026.1.4+; AGP 9.4.1; Gradle wrapper 9.8.2; minSdk 26, compileSdk 37, targetSdk 37; Kotlin embutido no AGP (2.2.10). A MainActivity precisa chamar EdgeToEdge.enable(this) e o build de release passa a rodar R8 por padrão.
- FONTE: https://capacitorjs.com/docs/updating/9-0 (Guia v9, consultado em 12/12/2026)
- FAZER: Criar o projeto já na estrutura da 9 (npx cap add android / ios). Testar sempre o build de release, porque o R8 pode remover classes de plugin.

### A3 [informativo]
- Requisitos do Capacitor 8 (alternativa se o Mac não rodar Xcode 27): Node 22+; Xcode 26.0+; iOS 15.0; SPM padrão para projetos novos; Android Studio Otter 2025.2.1+; AGP 8.13.0; Gradle wrapper 8.14.3; minSdk 24, compileSdk 36, targetSdk 36. android.adjustMarginsForEdgeToEdge foi removido em favor do plugin SystemBars.
- FONTE: https://capacitorjs.com/docs/updating/8-0 (Guia v8, consultado em 12/12/2026)
- FAZER: Se cair na 8, instalar com a tag latest-8 e fixar @capacitor/core, android e ios em 8.7.0 ou superior (ver A11).

### A4 [exige_acao]
- JDK: o Capacitor compila com Java 21 (sourceCompatibility e targetCompatibility VERSION_21 na biblioteca Android e no capacitor.build.gradle gerado). O AGP 9.x exige JDK 17 no mínimo. O Gradle 9.8 roda em Java 17 a 27. O Gradle 8.14.x só roda até Java 24, então o JDK 25 não serve para o Capacitor 8. Com o AGP 9.4.1 havia um aviso com JDK 25, corrigido só no AGP 9.5.0.
- FONTE: https://docs.gradle.org/current/userguide/compatibility.html (Matriz do Gradle consultada em 12/12/2026 (Gradle atual 9.9.4); build.gradle do Capacitor em https://raw.githubusercontent.com/ionic-team/capacitor/main/android/capacitor/build.gradle; notas do AGP 9.5 em https://developer.android.com/build/releases/gradle-plugin)
- FAZER: Apontar JAVA_HOME para o JDK 21 nos builds Android (nas duas linhas). Não usar o JDK 25.

### A5 [bloqueia]
- O Xcode 27 (exigido pelo Capacitor 9) só roda em macOS Tahoe 26.6 ou posterior. O Xcode 26.0 a 26.3 roda a partir do macOS Sequoia 15.6; o 26.4 em diante pede macOS Tahoe 26.2+.
- FONTE: https://developer.apple.com/support/xcode/ (Tabela consultada em 12/12/2026)
- FAZER: Conferir modelo e versão do macOS do Mac antes de escolher a linha. Lista de Macs compatíveis com o Tahoe: https://support.apple.com/en-us/122867. Se o Mac não chega ao 26.6, usar Capacitor 8 com Xcode 26.

### A6 [bloqueia]
- Requisitos de loja em vigor: a Apple exige build com Xcode 26+ e SDK 26 desde 28/04/2026. O Google Play exige target API 36 (Android 16) para apps novos e atualizações desde 31/08/2026. O Capacitor 8 (Xcode 26, target 36) e o 9 (Xcode 27, target 37) atendem hoje.
- FONTE: https://developer.apple.com/news/upcoming-requirements/ (Apple consultada em 12/12/2026; Google Play em https://support.google.com/googleplay/android-developer/answer/11926878 consultada em 12/12/2026)
- FAZER: Não começar em Capacitor 7 ou anterior. Reconferir as duas páginas antes de enviar; as exigências de 2027 ainda não estão publicadas.

### A7 [exige_acao]
- Dá para montar e gerar APK e AAB no Windows sem Android Studio. A documentação do Android descreve o build pelo Gradle wrapper (gradlew assembleDebug, installDebug, bundle<Variante>) e a assinatura por linha de comando (keytool para gerar o keystore, signingConfigs no Gradle, jarsigner para AAB, apksigner para APK). O SDK vem do pacote commandlinetools-win_latest.zip, descompactado em <sdk>/cmdline-tools/latest, com sdkmanager "platform-tools" "platforms;android-37" e sdkmanager --licenses. A página do sdkmanager agora o marca como deprecated em favor do Android CLI (winget install --id Google.AndroidCLI; android sdk install). ANDROID_HOME aponta para a pasta do SDK.
- FONTE: https://developer.android.com/build/building-cmdline (Consultada em 12/12/2026; sdkmanager em https://developer.android.com/tools/sdkmanager; Android CLI em https://developer.android.com/tools/agents/android-cli/download; variáveis em https://developer.android.com/tools/variables)
- FAZER: No Windows: definir JAVA_HOME (JDK 21) e ANDROID_HOME; instalar platform-tools, a plataforma android-37 (ou android-36 na linha 8) e build-tools; aceitar as licenças. Depois, dentro de apps/mobile: npx cap sync android, e em android/: gradlew.bat assembleDebug (teste) ou bundleRelease (loja).

### A8 [informativo]
- A CLI do Capacitor cobre o ciclo sem IDE. npx cap run android faz sync, compila e instala no aparelho escolhido (--list, --target). npx cap build android gera AAB ou APK assinado (--keystorepath, --keystorepass, --keystorealias, --keystorealiaspass, --androidreleasetype AAB|APK, --signing-type). Para iOS, as opções de assinatura do Xcode ficam no mesmo comando e exigem o Mac.
- FONTE: https://capacitorjs.com/docs/cli/commands/build (Docs v9, consultadas em 12/12/2026; run em https://capacitorjs.com/docs/cli/commands/run)
- FAZER: Usar npx cap run android --target <id> no dia a dia. Senhas do keystore ficam fora do repositório.

### A9 [exige_acao]
- Monorepo com npm workspaces funciona. A CLI localiza @capacitor/android por resolução do Node a partir da raiz do app e grava caminhos relativos em android/capacitor.settings.gradle, então node_modules içado na raiz é encontrado. No Capacitor 9 o iOS (SPM) compila a partir de node_modules/@capacitor/ios, e não mais do pacote pré-compilado.
- FONTE: https://raw.githubusercontent.com/ionic-team/capacitor/main/cli/src/android/update.ts (Código da branch main em 12/12/2026; nota do iOS em https://capacitorjs.com/docs/updating/9-0)
- FAZER: Criar apps/mobile com package.json próprio, capacitor.config.ts, webDir 'dist' (casca feita com Vite) e as pastas android/ e ios/ versionadas ali dentro. Rodar npx cap sempre de dentro de apps/mobile. No Mac, rodar npm ci na raiz antes de npx cap sync ios.

### A10 [exige_acao]
- A documentação de configuração diz que server.url carrega uma URL externa no WebView, é para servidores de live-reload e não é para uso em produção. server.allowNavigation recebe o mesmo aviso de não ser para produção; por padrão toda URL externa abre no navegador do sistema. Em 2020, 'max' respondeu no fórum da Ionic (cargo não confirmado na página) que a Apple provavelmente reprovaria por o app não ser 'self-contained' e que não recomendavam server.url em produção.
- FONTE: https://capacitorjs.com/docs/config (Docs v9 consultadas em 12/12/2026; fórum em https://forum.ionicframework.com/t/apple-app-store-approval-issue-with-this/199417 (11/11/2020, fonte antiga))
- FAZER: Assumir o risco de forma consciente: o padrão é possível e usado, mas está fora do uso recomendado. Preferir casca local + allowNavigation (o app abre mesmo sem rede e tem conteúdo próprio no pacote) a server.url puro.

### A11 [bloqueia]
- A ponte nativa fica disponível nas páginas remotas do host liberado, nas duas plataformas, com um limite de versão no Android. No iOS as mensagens são aceitas do quadro principal de origem confiável (a origem do app ou um host https de allowNavigation). No Android o script da ponte é injetado, e o canal 'androidBridge' é registrado, para a origem do app, o server.url e os hosts de allowNavigation. Até 11/12/2026 o Android não injetava a ponte em páginas alcançadas por allowNavigation: os plugins respondiam UNIMPLEMENTED (issue #8661). A correção saiu em 9.2.0, 8.7.0 e 8.3.9.
- FONTE: https://github.com/ionic-team/capacitor/issues/8661 (Issue aberta em 15/10/2026 e fechada em 11/12/2026; release 9.2.0 em https://github.com/ionic-team/capacitor/releases/tag/9.2.0; código em https://raw.githubusercontent.com/ionic-team/capacitor/main/android/capacitor/src/main/java/com/getcapacitor/Bridge.java)
- FAZER: Fixar @capacitor/core, android e ios em 9.2.0 ou superior (ou 8.7.0 ou superior). Servir tudo em https. Conferir no aparelho Android, logo no primeiro protótipo, se os plugins respondem na página remota.

### A12 [exige_acao]
- Segurança do padrão. A 9.2.0 passou a aceitar chamadas à ponte só do quadro principal de origens liberadas; iframes de outra origem e páginas http de allowNavigation deixaram de receber a ponte. Um aviso crítico anterior (CVE-2026-103922, CVSS 9.3) permitia carregar conteúdo remoto na origem do app pelo caminho interno de proxy HTTP; foi corrigido em 6.2.2, 7.6.9, 8.4.3 e 8.5.1. O mantenedor escreveu na issue #8661 que o acesso de sites fora da origem do app a window.Capacitor nunca foi intencional. Na prática, um XSS no site remoto ganha acesso a todos os plugins instalados.
- FONTE: https://github.com/advisories/GHSA-rvm3-566m-v7fv (Aviso publicado em 31/08/2026 e atualizado em 05/10/2026; notas da 9.2.0 de 11/12/2026)
- FAZER: Listar em allowNavigation só o host exato de produção (sem curinga). Não instalar plugin que não será usado. Aplicar Content-Security-Policy no servidor. Não embutir iframes de terceiros. Abrir links externos fora do WebView. Manter CapacitorHttp desligado.

### A13 [exige_acao]
- Cookies de sessão. No Android, o plugin CapacitorCookies (embutido no core) apaga os cookies sem data de expiração ao carregar e ao ser destruído, mesmo com enabled: false; só disabled: true (desde 9.1.0) impede. No iOS, cookies de terceiros são bloqueados desde o iOS 14, mas com o site como origem principal do WebView os cookies dele são de primeira parte. Pela documentação do WebKit, cookies de primeira parte gravados por Set-Cookie não têm teto de validade (salvo CNAME ou IP de terceiros); o limite de 7 dias vale para armazenamento gravável por script (localStorage, IndexedDB) sem interação do usuário com o site.
- FONTE: https://capacitorjs.com/docs/apis/cookies (Docs v9 consultadas em 12/12/2026; código em https://raw.githubusercontent.com/ionic-team/capacitor/main/android/capacitor/src/main/java/com/getcapacitor/plugin/CapacitorCookies.java; WebKit em https://webkit.org/tracking-prevention/ (sem data) e https://webkit.org/blog/10882/app-bound-domains/ (26/06/2020, antiga))
- FAZER: Garantir que o cookie de login das duas superfícies saia do servidor com Max-Age ou Expires, HttpOnly e Secure. Não guardar o login em localStorage. Sem isso o usuário precisa digitar a senha a cada abertura do app.

### A14 [informativo]
- CapacitorHttp e CapacitorCookies só alteram fetch, XMLHttpRequest e document.cookie quando enabled: true; por padrão ficam desligados. Com o site remoto como origem da página, as chamadas a /api são de mesma origem e não precisam deles.
- FONTE: https://capacitorjs.com/docs/apis/http (Docs v9, consultadas em 12/12/2026)
- FAZER: Deixar os dois com enabled: false. Não usar disabled: true sem testar, porque no Android o CapacitorCookies também compartilha cookies entre o WebView e as requisições nativas.

### A15 [exige_acao]
- Links e novas janelas. No iOS, navegação de topo para host fora do app e de allowNavigation é entregue ao sistema (Safari). window.open e target=_blank sempre abrem fora do app, porque o Capacitor não cria um segundo WebView e não verifica se o destino é o próprio domínio. No Android, URL de host não liberado vira Intent.ACTION_VIEW (navegador externo) e não há suporte a múltiplas janelas.
- FONTE: https://raw.githubusercontent.com/ionic-team/capacitor/main/ios/Sources/Capacitor/WebViewDelegationHandler.swift (Código da branch main em 12/12/2026)
- FAZER: Nas SPAs, quando rodando dentro do app: trocar target=_blank e window.open de links internos (PDF em nova aba, por exemplo) por navegação na mesma janela ou visualizador nativo. Para link de pagamento e wa.me, chamar @capacitor/browser ou InAppBrowser.openInExternalBrowser.

### A16 [exige_acao]
- Download de arquivo não é tratado pelo Capacitor. O Bridge do Android não registra DownloadListener e o delegate do iOS não implementa WKDownload. A issue 'Blob downloads don't work on iOS & Android' (#5478, aberta em 2022) foi fechada como 'not planned' em 03/12/2026. Filesystem.downloadFile está depreciado em favor de @capacitor/file-transfer. O FileViewer (3.0.0, peer @capacitor/core >=9) abre documento por caminho local nas duas plataformas.
- FONTE: https://github.com/ionic-team/capacitor/issues/5478 (Fechada em 03/12/2026; Filesystem em https://capacitorjs.com/docs/apis/filesystem e FileViewer em https://capacitorjs.com/docs/apis/file-viewer, consultadas em 12/12/2026)
- FAZER: Criar um único utilitário de 'baixar e abrir' nas SPAs: no app, converter o blob em base64, gravar com Filesystem.writeFile em Directory.Cache e abrir com FileViewer.openDocumentFromLocalPath (ou Share). No navegador, manter o comportamento atual.

### A17 [exige_acao]
- Impressão. A documentação do Android afirma que não é possível usar JavaScript no documento HTML para disparar a impressão no WebView; a impressão é feita por código nativo (PrintManager com createPrintDocumentAdapter). Portanto window.print() não funciona no app Android.
- FONTE: https://developer.android.com/training/printing/html-docs (Consultada em 12/12/2026)
- FAZER: Onde hoje há window.print(), gerar PDF no servidor e abrir pelo visualizador nativo (que oferece imprimir e compartilhar), ou esconder o botão no app. Plugin de impressão só se for indispensável.

### A18 [exige_acao]
- Microfone e câmera por getUserMedia. No Android, o Capacitor converte o pedido da página em permissões do sistema (áudio: RECORD_AUDIO e MODIFY_AUDIO_SETTINGS; vídeo: CAMERA), só para origem confiável, e nega para as demais. No iOS, o Capacitor concede direto para origem confiável (app ou host https de allowNavigation) e deixa o aviso do sistema para as outras. As permissões precisam estar declaradas no AndroidManifest; no iOS o app precisa dos textos de uso no Info.plist.
- FONTE: https://raw.githubusercontent.com/ionic-team/capacitor/main/android/capacitor/src/main/java/com/getcapacitor/BridgeWebChromeClient.java (Código da branch main em 12/12/2026; lado iOS em WebViewDelegationHandler.swift)
- FAZER: Declarar RECORD_AUDIO e MODIFY_AUDIO_SETTINGS no AndroidManifest e NSMicrophoneUsageDescription no Info.plist, com texto claro em português sobre o áudio do atendimento. Testar a gravação nos dois aparelhos.

### A19 [exige_acao]
- Localização. navigator.geolocation funciona no WebView do Android: o Capacitor liga a geolocalização e, no pedido da página, solicita ACCESS_COARSE_LOCATION e ACCESS_FINE_LOCATION (sem checagem de origem nesse ponto). O plugin @capacitor/geolocation exige no iOS NSLocationWhenInUseUsageDescription e também NSLocationAlwaysAndWhenInUseUsageDescription, mesmo sem uso em segundo plano; no Android pede as duas permissões no manifest.
- FONTE: https://capacitorjs.com/docs/apis/geolocation (Docs v9 consultadas em 12/12/2026; código em BridgeWebChromeClient.java)
- FAZER: Para a batida de ponto, manter navigator.geolocation (menos textos de permissão) ou usar o plugin se a precisão ou o timeout atrapalharem. Declarar as permissões no manifest e o texto 'durante o uso' no Info.plist. Não pedir localização em segundo plano.

### A20 [exige_acao]
- Campo de arquivo com câmera. No Android, o Capacitor trata <input type=file>: com capture e accept de imagem abre a câmera; se a permissão CAMERA estiver declarada no manifest ela precisa ser concedida; se a câmera não puder abrir, cai no seletor de arquivos. O plugin Camera (opcional) lista para iOS NSCameraUsageDescription, NSPhotoLibraryUsageDescription e NSPhotoLibraryAddUsageDescription; desde a 8.1.0 a API nova é takePhoto e chooseFromGallery, e getPhoto está depreciado.
- FONTE: https://capacitorjs.com/docs/apis/camera (Docs v9 consultadas em 12/12/2026; código em BridgeWebChromeClient.java)
- FAZER: Manter os <input type=file> atuais e testar anexo por câmera e por galeria nos dois sistemas. Incluir no Info.plist os textos de câmera e fotos. Só adotar o plugin Camera se o input nativo não atender.

### A21 [exige_acao]
- Push. O plugin oficial @capacitor/push-notifications está em 9.0.2 (peer @capacitor/core >=9). No Android usa FCM e pede o google-services.json em android/app; no Android 13+ a permissão é pedida em tempo de execução. No iOS exige a capability Push Notifications e dois métodos no AppDelegate, e entrega o token da APNs. Para ter token FCM também no iOS, o guia oficial manda adicionar FirebaseMessaging por SPM, o GoogleService-Info.plist, a chave APNs (.p8) no Firebase e, no Capacitor 9, FirebaseAppDelegateProxyEnabled = false. Limites: sem push silencioso no iOS; mensagem só de dados não dispara o listener com o app Android encerrado. A alternativa @capacitor-firebase/messaging está em 8.7.0 no npm (peer >=8) e no iOS só funciona com SPM.
- FONTE: https://capacitorjs.com/docs/guides/push-notifications-firebase (Guia v9 consultado em 12/12/2026; plugin em https://capacitorjs.com/docs/apis/push-notifications; capawesome em https://capawesome.io/plugins/firebase/cloud-messaging/ (08/07/2026))
- FAZER: Usar o plugin oficial e seguir o guia do Firebase para o iOS, de modo que o servidor envie por uma API só (FCM) às duas plataformas. Enviar mensagens com bloco 'notification', não só 'data'. Pedir a permissão depois do login, com contexto.

### A22 [exige_acao]
- Biometria. A lista de plugins oficiais do Capacitor (38) não tem plugin de biometria, armazenamento seguro nem badge. Opções mantidas: @capgo/capacitor-native-biometric 9.0.0 (peer @capacitor/core ^9; verifyIdentity e guarda de credenciais no Keychain/Keystore; exige NSFaceIDUsageDescription e a permissão USE_BIOMETRIC; só a última versão maior é mantida ativamente) e @aparajita/capacitor-biometric-auth 10.0.0 (README declara Capacitor 8+; checkBiometry, authenticate, allowDeviceCredential; suporta SPM). O README do capgo avisa que verifyIdentity não deve ser a única verificação para operações sensíveis.
- FONTE: https://github.com/Cap-go/capacitor-native-biometric (README consultado em 12/12/2026; npm em https://registry.npmjs.org/@capgo/capacitor-native-biometric/latest; aparajita em https://github.com/aparajita/capacitor-biometric-auth)
- FAZER: Na linha 9, usar o plugin do capgo; na linha 8, qualquer um dos dois. Tratar a biometria como trava local da casca (abrir o app e ao voltar do segundo plano). Quem autentica de fato é o cookie do servidor; se ele expirar, o usuário entra com senha na página.

### A23 [exige_acao]
- Armazenamento. O plugin Preferences grava em UserDefaults (iOS) e SharedPreferences (Android), sem menção a criptografia, e exige declarar no privacy manifest a categoria UserDefaults com o motivo CA92.1. O guia de segurança do Capacitor recomenda manter segredos só em memória ou em Keychain/Keystore por meio de plugin. @aparajita/capacitor-secure-storage 8.0.1 usa Keychain no iOS e AES-GCM com chave do KeyStore no Android, e declara Capacitor 8.
- FONTE: https://capacitorjs.com/docs/apis/preferences (Docs v9 consultadas em 12/12/2026; segurança em https://capacitorjs.com/docs/guides/security; secure-storage em https://github.com/aparajita/capacitor-secure-storage)
- FAZER: Guardar em Preferences só a última escolha (Sistema ou Portal) e se a biometria está ligada. Não guardar senha. Se for preciso guardar segredo, usar Keychain/Keystore (na linha 9, o próprio plugin de biometria do capgo oferece isso).

### A24 [exige_acao]
- Plugin App. appUrlOpen recebe links de esquema próprio, Universal Links e App Links. backButton (Android) desliga o comportamento padrão do botão voltar quando há listener. pause, resume e appStateChange permitem travar de novo com biometria ao voltar. Há a opção enableEdgeGestureHandler desde a 9.0.0. No Android 16 (target 36) o gesto de voltar preditivo vem ligado e onBackPressed deixa de ser chamado.
- FONTE: https://capacitorjs.com/docs/apis/app (Docs v9 consultadas em 12/12/2026; Android 16 em https://developer.android.com/about/versions/16/behavior-changes-16)
- FAZER: Testar o voltar do Android nas telas principais (modais, menus, formulários). Só adicionar listener de backButton se for implementar o comportamento completo. Usar resume para a trava por biometria.

### A25 [exige_acao]
- Borda a borda no Android. Apps com target 36 não conseguem mais sair do modo edge-to-edge em aparelhos Android 16. No Capacitor o plugin SystemBars (embutido no core) cuida disso: insetsHandling é só Android e, na 9, o padrão passou de 'css' para 'native', que não injeta mais as variáveis --safe-area-inset-*. Com viewport-fit=cover o WebView vai até as bordas e env(safe-area-inset-*) vale em WebView 140+; em versões mais antigas esses valores não vêm corretos, e 'css' fornece as variáveis.
- FONTE: https://capacitorjs.com/docs/apis/system-bars (Docs v9 consultadas em 12/12/2026; mudança de padrão em https://capacitorjs.com/docs/updating/9-0)
- FAZER: Nas duas SPAs: meta viewport com viewport-fit=cover e espaçamento de cabeçalho e barra inferior com var(--safe-area-inset-*, env(safe-area-inset-*)). Na config, SystemBars.insetsHandling: 'css'. Conferir em aparelho com gestos e com três botões.

### A26 [exige_acao]
- Tela de erro e falta de internet. server.errorPath aponta uma página local exibida em erro de carregamento. No Android ela é carregada quando o quadro principal falha por erro de rede ou por resposta HTTP de erro, e essa página não tem acesso aos plugins. No iOS é carregada nas falhas de navegação. O plugin Network dá o estado da conexão (getStatus e networkStatusChange).
- FONTE: https://capacitorjs.com/docs/config (Docs v9 consultadas em 12/12/2026; código em https://raw.githubusercontent.com/ionic-team/capacitor/main/android/capacitor/src/main/java/com/getcapacitor/BridgeWebViewClient.java)
- FAZER: Incluir na casca um offline.html simples, com JavaScript puro e botão 'Tentar de novo'. Ele também aparece quando o backend devolver 502 na janela de deploy. Na casca, checar a rede antes de navegar para o site.

### A27 [informativo]
- Links universais. iOS: arquivo apple-app-site-association (JSON, sem extensão) em https://<domínio>/.well-known/, com appID = <Team ID>.<bundle id>, mais a capability Associated Domains (applinks:<domínio>). Android: assetlinks.json em /.well-known/ com o pacote e a impressão SHA-256 do certificado, mais intent-filter com android:autoVerify="true". O app trata a URL em App.addListener('appUrlOpen').
- FONTE: https://capacitorjs.com/docs/guides/deep-links (Guia v9, consultado em 12/12/2026)
- FAZER: Não é requisito para a primeira versão: o toque na notificação já pode levar a rota no payload. Se adotar, publicar os dois arquivos pelo servidor de produção, sem redirecionamento.

### A28 [informativo]
- Atualização ao vivo. O contrato da Apple (3.3.1(B)) permite baixar código interpretado desde que não mude o propósito principal do app, não contorne assinatura ou sandbox e não crie loja de outros apps. A diretriz 2.5.2 exige app autocontido que não baixe código que introduza ou altere funcionalidades. O Google Play proíbe o app de se atualizar fora da loja, mas isenta código que roda em interpretador, citando JavaScript em webview.
- FONTE: https://developer.apple.com/support/terms/apple-developer-program-license-agreement/ (Contrato consultado em 12/12/2026 (data da versão não visível); diretrizes em https://developer.apple.com/app-store/review/guidelines/; Google em https://support.google.com/googleplay/android-developer/answer/9888379)
- FAZER: No padrão escolhido, o deploy do site já atualiza as telas. Mudança na casca nativa (plugin, permissão, ícone) exige nova versão nas lojas. O código web deve detectar o que a casca instalada suporta, porque haverá cascas antigas em uso.

### A29 [bloqueia]
- Riscos de revisão da Apple com este padrão. A diretriz 4.2 pede recursos, conteúdo e interface que elevem o app acima de um site reempacotado; a 4.2.2 veta apps que sejam principalmente 'web clippings'. Há relatos no fórum de desenvolvedores da Apple de reprovação por 4.2 em apps WebView mesmo com push e localização nativos. Também se aplicam: conta de demonstração ou modo demo com acesso completo e backend no ar durante a revisão; exclusão de conta dentro do app quando há criação de conta (5.1.1(v)); link da política de privacidade no app (5.1.1(i)); textos de permissão claros (5.1.1(ii)). Pagamento de serviço prestado fora do app deve usar meio diferente da compra no app (3.1.3(e)).
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (Diretrizes consultadas em 12/12/2026 (sem data visível); relatos em https://developer.apple.com/forums/thread/835422 e correlatos (não oficiais))
- FAZER: Dar à casca função nativa visível: seletor, biometria, push com toque que abre a tela certa, tela offline, visualizador e compartilhamento nativos. Enviar nas notas de revisão as contas de teste do Sistema e do Portal e a explicação de quem usa o app. Garantir exclusão de conta e política de privacidade acessíveis no Portal.

### A30 [informativo]
- Google Play e WebView. A política de spam proíbe apps cujo propósito principal é oferecer um webview de um site sem permissão do dono ou administrador do site. Um app que exibe o site da própria empresa não entra nessa proibição.
- FONTE: https://support.google.com/googleplay/android-developer/answer/9899034 (Consultada em 12/12/2026)
- FAZER: Publicar com a conta de desenvolvedor da própria empresa dona do domínio e guardar prova de titularidade do domínio caso peçam.

### A31 [informativo]
- Teste em aparelho. Android pelo Windows: ativar Opções do desenvolvedor (tocar 7 vezes no número da versão) e Depuração USB; o adb vem no pacote platform-tools; instalar com gradlew installDebug, adb -d install <apk> ou npx cap run android. O WebView é inspecionado no Chrome do PC em chrome://inspect; o Capacitor liga a depuração do WebView sozinho em desenvolvimento. iOS pelo Mac: npx cap open ios ou npx cap run ios (--list mostra os aparelhos; por Wi-Fi é preciso parear pelo Finder). Em build de release, a inspeção web no iOS 16.4+ depende de ios.webContentsDebuggingEnabled.
- FONTE: https://developer.android.com/build/building-cmdline (Consultada em 12/12/2026; WebView em https://developer.chrome.com/docs/devtools/remote-debugging/webviews; iOS em https://capacitorjs.com/docs/ios)
- FAZER: Manter um Android físico ligado por USB ao PC para o ciclo diário e validar no iPhone pelo Mac a cada marco. Nunca publicar com webContentsDebuggingEnabled ligado.

### A32 [exige_acao]
- Privacy manifest no iOS. Desde 01/05/2024 o envio exige motivos aprovados para APIs de 'required reason'. A documentação do Capacitor cita Filesystem (NSPrivacyAccessedAPICategoryFileTimestamp, motivo recomendado C617.1) e Preferences (NSPrivacyAccessedAPICategoryUserDefaults, CA92.1) e manda criar o arquivo PrivacyInfo.xcprivacy em ios/App.
- FONTE: https://capacitorjs.com/docs/ios/privacy-manifest (Docs v9, consultadas em 12/12/2026)
- FAZER: Criar o PrivacyInfo.xcprivacy com as duas categorias ao adicionar Filesystem e Preferences, e revisar a cada plugin novo.

### A33 [informativo]
- Badge do ícone. @capawesome/capacitor-badge está em 8.0.4 no npm (peer @capacitor/core >=8); a página do plugin lista a série 9.x para Capacitor 9. O Android não tem API oficial de badge: o plugin usa ShortcutBadger, lançadores como o do Pixel não mostram número e, desde o Android 8, o indicador depende de haver notificação ativa. No iOS é preciso permissão para exibir o badge.
- FONTE: https://capawesome.io/plugins/badge/ (Página datada de 08/07/2026; npm em https://registry.npmjs.org/@capawesome/capacitor-badge/latest consultado em 12/12/2026)
- FAZER: Na primeira versão, controlar o número no iOS pelo campo badge do próprio push e aceitar o ponto de notificação do Android. Plugin de badge só depois, se fizer falta.

### A34 [informativo]
- Navegador para links externos. Browser.open usa SFSafariViewController no iOS e a biblioteca androidx.browser no Android. O InAppBrowser oficial (5.0.0, peer @capacitor/core >=9) oferece openInExternalBrowser (navegador padrão, fora do app), openInSystemBrowser (SFSafariViewController ou Custom Tabs) e openInWebView; a URL precisa começar com http ou https.
- FONTE: https://capacitorjs.com/docs/apis/inappbrowser (Docs v9, consultadas em 12/12/2026; Browser em https://capacitorjs.com/docs/apis/browser)
- FAZER: Um plugin só basta: para link de pagamento e wa.me, abrir no navegador externo (o sistema entrega ao WhatsApp se instalado).

### A35 [informativo]
- Teclado e splash. Keyboard: resize (padrão 'native') é só iOS; resizeOnFullScreen contorna, no Android, o teclado que não redimensiona o WebView em tela cheia; setAccessoryBarVisible é só iPhone. SplashScreen: launchAutoHide (padrão true) e launchShowDuration (500 ms); com launchAutoHide: false o app chama SplashScreen.hide() quando estiver pronto; no Android 12+ a API de splash do sistema não pode ser desligada; na 9 o launchFadeOutDuration padrão no Android passou de 200 para 0.
- FONTE: https://capacitorjs.com/docs/apis/splash-screen (Docs v9, consultadas em 12/12/2026; Keyboard em https://capacitorjs.com/docs/apis/keyboard)
- FAZER: Esconder o splash quando a casca terminar de decidir (biometria e destino), para não piscar tela branca. Testar o campo de mensagem do CRM com o teclado aberto nos dois sistemas.

### A36 [exige_acao]
- Plugins de comunidade e a linha 9. O guia de migração de plugins para a 9 exige mudanças de build (AGP 9.4.1, Gradle 9.8.2, compileSdk 37, minSdk 26, iOS 16, dependência SPM apontando para o repositório do Capacitor a partir de 9.0.0) e remove APIs antigas. Em 12/12/2026 o npm mostrava @capacitor-firebase/messaging em 8.7.0, @capawesome/capacitor-badge em 8.0.4 e @aparajita/capacitor-secure-storage em 8.0.1; já tinham versão 9 os oficiais e o @capgo/capacitor-native-biometric (9.0.0).
- FONTE: https://capacitorjs.com/docs/updating/plugins/9-0 (Guia v9 e registro npm consultados em 12/12/2026)
- FAZER: Na linha 9, instalar só plugins com versão 9 publicada. Se algum plugin 8.x for indispensável, isso é motivo para ficar na linha 8.

### A37 [informativo]
- Service worker. O guia de problemas do Android do Capacitor avisa que service workers podem impedir a injeção do código do Capacitor e recomenda evitá-los ou aplicar o contorno indicado.
- FONTE: https://capacitorjs.com/docs/android/troubleshooting (Docs v9, consultadas em 12/12/2026)
- FAZER: Conferir se alguma das SPAs registra service worker. Se registrar, testar a ponte no Android com ele ativo ou desativá-lo dentro do app.

### A38 [exige_acao]
- Configuração-esqueleto para casca local + site remoto (Capacitor 9.2+ ou 8.7+), montada a partir das opções documentadas:

import type { CapacitorConfig } from '@capacitor/cli';
const HOST = 'HOST-DE-PRODUCAO'; // host exato, sem curinga
const config: CapacitorConfig = {
  appId: 'br.com.empresa.app', // definitivo
  appName: 'Nome do App',
  webDir: 'dist', // casca local: seletor, biometria, offline
  server: {
    androidScheme: 'https',
    allowNavigation: [HOST], // sem server.url
    errorPath: 'offline.html',
  },
  appendUserAgent: 'CascaApp/1',
  android: { allowMixedContent: false },
  ios: { contentInset: 'never', allowsLinkPreview: false },
  plugins: {
    SplashScreen: { launchAutoHide: false },
    SystemBars: { insetsHandling: 'css' },
    Keyboard: { resizeOnFullScreen: true },
    PushNotifications: { presentationOptions: ['badge', 'sound', 'alert', 'banner', 'list'] },
    CapacitorHttp: { enabled: false },
    CapacitorCookies: { enabled: false },
  },
};
export default config;

A casca decide o destino e faz window.location.replace('https://' + HOST + rota). As páginas remotas usam window.Capacitor e os plugins.
- FONTE: https://capacitorjs.com/docs/config (Opções das docs v9 consultadas em 12/12/2026; a combinação é recomendação desta pesquisa, não um exemplo oficial)
- FAZER: Usar como ponto de partida e validar no primeiro protótipo Android: ponte na página remota, cookie persistente, tela offline e volta para a casca ao trocar de sistema.

### A39 [informativo]
- Alternativa oficial, se a Apple reprovar por 4.2. O modelo recomendado pelo Capacitor é embutir o build web no pacote (webDir) e atualizar por loja ou por serviço de live update. Nesse modelo a origem da página passa a ser local (capacitor://localhost no iOS), as chamadas à API viram entre origens e os cookies do servidor passam a ser de terceiros, bloqueados por padrão desde o iOS 14; a documentação de cookies indica WKAppBoundDomains no Info.plist para melhorar o suporte.
- FONTE: https://capacitorjs.com/docs/apis/cookies (Docs v9 consultadas em 12/12/2026; contexto em https://capawesome.io/blog/the-right-way-to-update-your-capacitor-app-remotely/ (02/04/2026, fonte de terceiro))
- FAZER: Não fazer agora. Manter como plano B documentado: exigiria CORS, autenticação por token ou cookies nativos e um canal de atualização do build web.

## Passos do dono

1. Conferir o modelo e a versão do macOS do Mac disponível. Isso decide a linha do Capacitor: macOS Tahoe 26.6 ou mais novo permite Xcode 27 e Capacitor 9; só macOS Sequoia 15.6+ limita a Xcode 26.0–26.3 e Capacitor 8.
   - onde: No Mac: menu Apple > Sobre Este Mac. Lista de Macs compatíveis com o Tahoe: https://support.apple.com/en-us/122867. Tabela Xcode × macOS: https://developer.apple.com/support/xcode/
   - custo: Gratuito
   - prazo: 5 minutos
   - antes: Acesso ao Mac
2. Atualizar o macOS até a versão mais nova que o Mac aceitar e instalar o Xcode (27 se o macOS for 26.6+; senão o 26.x compatível). Abrir o Xcode uma vez, aceitar a licença e deixar instalar os componentes de iOS.
   - onde: Ajustes do Sistema > Geral > Atualização de Software. Xcode atual pela Mac App Store; versões específicas em https://developer.apple.com/download/all/ (pede login com Apple ID)
   - custo: Gratuito
   - prazo: 1 a 3 horas, quase tudo download (estimativa)
   - antes: Passo anterior; espaço livre em disco; Apple ID
3. Preparar o Mac para a sessão de desenvolvimento: instalar o Node 24 LTS e as ferramentas de linha de comando do Xcode, instalar o Claude Code, entrar no GitHub e clonar o repositório.
   - onde: Node: https://nodejs.org (versão 24 LTS). No Terminal do Mac: xcode-select --install. GitHub: login pela conta que tem acesso ao repositório
   - custo: Gratuito
   - prazo: 30 a 60 minutos
   - antes: Xcode instalado; credenciais do GitHub
4. Separar um celular Android de teste (Android 8 ou mais novo; de preferência 13+ para testar a permissão de notificação), ativar as Opções do desenvolvedor e a Depuração USB, ligar por cabo ao PC Windows e aceitar o aviso de depuração na tela do aparelho.
   - onde: No aparelho: Configurações > Sobre o telefone > tocar 7 vezes em 'Número da versão'; depois Configurações > Opções do desenvolvedor > Depuração USB
   - custo: Gratuito (usa um aparelho que já exista)
   - prazo: 10 minutos
   - antes: Cabo USB de dados
5. Separar um iPhone de teste (iOS 16 ou mais novo), ligar ao Mac por cabo, tocar em 'Confiar', ativar o Modo de Desenvolvedor e o Web Inspector do Safari.
   - onde: No iPhone: Ajustes > Privacidade e Segurança > Modo de Desenvolvedor; Ajustes > Safari > Avançado > Web Inspector
   - custo: Gratuito (usa um aparelho que já exista)
   - prazo: 10 minutos
   - antes: Xcode instalado no Mac. Os caminhos de menu não foram conferidos em fonte lida nesta pesquisa
6. Decidir o identificador definitivo do app (formato de domínio invertido, o mesmo no Android e no iOS) e o nome que aparece embaixo do ícone, e informar ao desenvolvedor.
   - onde: Decisão interna
   - custo: Gratuito
   - prazo: Antes de criar os projetos nativos e o projeto no Firebase
   - antes: Depois de publicado, o identificador não muda
7. Criar o projeto no Firebase para as notificações: registrar o app Android com o identificador escolhido e baixar o google-services.json; registrar o app iOS com o mesmo identificador e baixar o GoogleService-Info.plist. Entregar os dois arquivos ao desenvolvedor. Quando a conta Apple estiver ativa, criar a chave de APNs (.p8) no portal da Apple e enviá-la em Configurações do projeto > Cloud Messaging.
   - onde: https://console.firebase.google.com (passo a passo no guia https://capacitorjs.com/docs/guides/push-notifications-firebase)
   - custo: Preço não verificado nesta pesquisa
   - prazo: 20 a 30 minutos; a parte da chave .p8 depende da conta Apple
   - antes: Conta Google da empresa; identificador do app decidido; para a .p8, conta Apple Developer ativa
8. Com a conta Apple Developer ativa: entrar com o Apple ID da conta no Xcode do Mac e passar ao desenvolvedor o Team ID.
   - onde: Xcode > Settings > Accounts. Team ID em https://developer.apple.com/account (Membership details)
   - custo: A inscrição no programa é paga; valor na pesquisa de contas
   - prazo: 10 minutos depois da conta aprovada
   - antes: Inscrição no Apple Developer Program concluída
9. Guardar em cofre de senhas, com cópia de segurança, o keystore de upload do Android (.jks), as senhas dele e a chave .p8 da Apple. O desenvolvedor gera o keystore; a guarda é da empresa. Nada disso entra no repositório.
   - onde: Cofre de senhas da empresa e um backup fora do computador de desenvolvimento
   - custo: Gratuito
   - prazo: No dia em que os arquivos forem gerados
   - antes: Keystore gerado com keytool, conforme https://developer.android.com/build/building-cmdline
10. Criar duas contas de demonstração permanentes para os revisores das lojas (uma no Sistema, com papel que mostre as telas principais sem dados sensíveis, e uma no Portal do Artista já aprovada) e definir quem responde às mensagens da revisão.
   - onde: No próprio sistema em produção; as credenciais vão no campo de notas de revisão das lojas
   - custo: Gratuito
   - prazo: Antes do primeiro envio para revisão
   - antes: A Apple pede acesso completo por conta demo e backend no ar durante a revisão (https://developer.apple.com/app-store/review/guidelines/)
11. Aprovar a inclusão, no Portal do Artista, de exclusão de conta feita pelo próprio artista e de link visível para a política de privacidade. O cadastro público de artista cria conta, e a Apple exige exclusão dentro do app.
   - onde: Decisão interna; a implementação é do desenvolvedor
   - custo: Gratuito
   - prazo: Antes do primeiro envio para a Apple
   - antes: Definir o que acontece com cachês e documentos do artista que pede exclusão

## Incertezas

- A cota de leitura de páginas acabou no fim da pesquisa. Não consegui abrir a página de utilitários do Capacitor (isNativePlatform, isPluginAvailable), a do plugin Share e o tópico 829592 do fórum da Apple sobre PWA empacotada em WebView (erro 429).
- O Capacitor 9 tem 12 dias (30/11/2026). Não confirmei em fonte primária se os plugins de comunidade ainda em 8.x (capawesome badge e firebase messaging, aparajita secure-storage) compilam na linha 9. As páginas da capawesome (datadas de 08/07/2026) listam uma série 9.x, mas o npm ainda mostra 8.x como latest.
- Não confirmei se o Xcode 27 roda em Mac Intel. A página da Apple só diz 'macOS Tahoe 26.6 or later', e a página de notas de versão do Xcode 27 não carregou o conteúdo.
- A Apple ainda não publicou a data em que o Xcode 27 passa a ser obrigatório para envio, nem o Google a exigência de target API para 2027. Se vierem no ritmo dos anos anteriores, a linha 8 pode precisar de migração para a 9 ao longo de 2027.
- A página do aviso de segurança GHSA-7h4g-wwcm-g79w devolveu 404. O que afirmo sobre ele vem das notas da release 9.2.0.
- Voltar da página remota para a casca local (https://localhost no Android, capacitor://localhost no iOS), para 'trocar de sistema', é uma leitura minha do código-fonte: as duas plataformas tratam a origem do app como navegação permitida. Não achei documentação nem teste que confirme. Precisa ser validado em aparelho. Se falhar, a troca terá de ser feita por um pequeno plugin nativo ou por uma tela de troca servida pelo próprio site.
- Persistência no iOS: a documentação da Apple sobre WKWebsiteDataStore e HTTPCookie não carregou o conteúdo. Que o WKWebView descarta cookie de sessão sem validade ao encerrar o app, e que guarda os persistentes em disco, é conhecimento geral, não citação. Os textos do WebKit não descrevem regra específica do limite de 7 dias para apps WKWebView; o post que diz que o ITP vem ligado em todo app WKWebView é de 2020.
- window.print() no WKWebView do iOS: não achei fonte primária. Só o comportamento do Android está documentado.
- Não há posição oficial da Apple sobre apps Capacitor que carregam site remoto. Os relatos de reprovação por 4.2 são de desenvolvedores no fórum, e a aprovação não é garantida por nenhuma combinação de recursos nativos.
- Não verifiquei se npx cap add ios roda no Windows. A recomendação é criar a pasta ios/ no Mac.
- Não verifiquei como @capacitor/file-transfer e CapacitorHttp lidam com o cookie de sessão quando a página é remota. Por isso a rota recomendada para arquivos é blob, Filesystem e FileViewer.
- As datas de publicação dos pacotes npm (por exemplo @aparajita/capacitor-biometric-auth 10.0.0 em fevereiro de 2026 e @capgo/capacitor-native-biometric 9.0.0 por volta de 01/12/2026) foram inferidas de um carimbo interno do registro, não de um campo de data. O README do plugin do capgo tem um cabeçalho contraditório ('Only supports Capacitor 7') ao lado da tabela que indica v9 para Capacitor 9.
- ios.limitsNavigationsToAppBoundDomains com WKAppBoundDomains poderia restringir o WebView ao domínio próprio, mas não confirmei se convive com a origem local capacitor://localhost. Deixei fora do esqueleto.
- A sintaxe exata de 'android sdk install' no novo Android CLI (nomes de pacote no formato platforms/android-37, aceite de licenças) não foi lida em detalhe. O caminho pelo sdkmanager está documentado e ainda funciona, apesar de marcado como deprecated.
- Custos e passos das contas Apple Developer e Google Play, e o preço do Firebase Cloud Messaging, não foram verificados aqui; ficam com a pesquisa de contas. Os caminhos de menu do iPhone (Modo de Desenvolvedor, Web Inspector) e os tempos estimados nos passos do dono também não vêm de fonte lida nesta pesquisa.

