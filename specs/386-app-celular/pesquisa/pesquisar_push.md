# pesquisar_push

## Resumo

PUSH (FCM + APNs) A PARTIR DO FLASK — conclusão em 12/12/2026.

1) Custo e infraestrutura: o FCM é gratuito (plano Spark, sem cartão) e não exige assinar banco de dados nem outro produto. Basta um projeto Firebase com um app Android e um app iOS, mais a chave APNs (.p8) da Apple enviada ao Firebase. O único gasto ligado a push é a anuidade do Apple Developer Program (US$ 99), que já é necessária para publicar.

2) Novidade de 2026 que muda o desenho: o FCM está trocando o "token de registro" pelo Firebase Installation ID (FID). Desde firebase-messaging Android 25.1.0 (16/06/2026) e Firebase Apple SDK 12.16/12.18 (jul-ago/2026) as APIs de token estão obsoletas, e no envio o campo `token` está obsoleto em favor de `fid`. Não há data de desligamento; o Firebase diz que os dois modos convivem. O plugin oficial @capacitor/push-notifications (9.0.2) continua em token e a equipe do Capacitor decidiu em 05/08/2026 só rever isso no 2o semestre de 2027. Portanto: lançar com token é seguro, mas a tabela de aparelhos e o remetente devem nascer agnósticos (coluna com o tipo do identificador: fcm_token | fid | apns | webpush).

3) Desenho recomendado:
- Um remetente só: FCM HTTP v1 para Android e iOS (a chave .p8 fica no Firebase, não no servidor). No Flask, usar `google-auth` + `requests`, que JÁ estão no requirements.txt (google-auth 2.41.1, requests 2.32.5), em vez de `firebase-admin`: a 7.8.0 exige `cryptography>=50.0.2` (o projeto fixa 46.0.7), fixa `httpx[http2]` em versão exata e puxa google-cloud-firestore, google-cloud-storage e gRPC sem uso aqui. O envio é um POST JSON por mensagem; não existe mais lote HTTP.
- Núcleo em `app/<dominio>/push_ops.py`, credencial carregada de forma preguiçosa por processo (depois do fork do gunicorn), sessão HTTP reutilizada, timeout curto. Variável nova nasce desligada (default em app/config.py). Criar trava `_suppress_push` igual às de e-mail/convite: o `manto_local` é cópia da produção e traria registros de aparelhos REAIS.
- Cliente: um módulo único no front (roda dentro do WebView do Capacitor) que embrulha o plugin, para trocar de plugin sem tocar no resto. Base de lançamento: @capacitor/push-notifications 9.x com a conversão para FCM no AppDelegate do iOS (guia oficial do Capacitor 9). Alternativa a conferir na hora de implementar: @capacitor-firebase/messaging, que devolve identificador FCM nas duas plataformas e já documenta o registro por FID, mas cuja versão 9 não aparecia publicada no npm (latest 8.7.0).
- Mensagem: SEMPRE `notification` (título e corpo visíveis) + `data` (rota a abrir e superfície sistema/portal). Como as telas são um WebView, com o app fechado não roda JavaScript: mensagem só-dados não chega ao código. Android: `priority: high`, `channel_id` (canais criados pelo app: mensagens do CRM, convites, ponto, financeiro), `tag` por conversa, `ttl` curto para lembrete de ponto. iOS: `apns-push-type: alert`, `apns-priority: 10`, `apns-collapse-id`, `aps.badge` com o total de não lidos, `sound: default`, `thread-id`.
- Texto do push genérico (sem valor de cachê, CPF ou dado de cliente): a diretriz 4.5.4 da Apple proíbe informação sensível em push e proíbe exigir push para o app funcionar.
- Tabela de aparelhos: uma linha por instalação (um usuário, vários aparelhos), identificador único, tipo, plataforma, superfície (sistema/portal), dono (usuário OU artista), `visto_em` atualizado a cada abertura. Como o mesmo app serve Sistema e Portal, o registro acompanha a conta logada: logout ou troca de superfície apaga/desvincula no servidor antes de vincular à outra conta. Apagar ao receber UNREGISTERED (404); INVALID_ARGUMENT (400) só apaga se o payload for comprovadamente válido; parar de enviar para registros sem `visto_em` há mais de 60-90 dias (o Android expira com 270 dias).
- Permissão: pedir depois do primeiro login, com uma tela própria explicando o motivo (iOS só mostra o diálogo uma vez; Android 13+ nasce com notificação desligada).
- Entrega com app fechado funciona nas duas plataformas para notificação visível; não funciona se o usuário der "Forçar parada" e pode falhar em Samsung (app em "suspensão profunda" após 16 dias sem uso) e em Xiaomi/Huawei: orientar a equipe a marcar o app como "nunca suspender"/"início automático".
- Lojas: declarar o identificador de push (FID/token) como "IDs do dispositivo ou outros" no Google Play e "Device ID" (finalidade Funcionalidade do app, vinculado ao usuário, sem rastreamento) na Apple; não incluir Google Analytics.

4) Alternativa sem Firebase no iOS (APNs direto + FCM só no Android): tira o SDK do Firebase do iOS e a dependência de APIs obsoletas, mas cria um segundo remetente no Flask (HTTP/2, JWT ES256 renovado entre 20 e 60 min, hosts sandbox/produção, outro conjunto de erros) e põe a .p8 no servidor. Fica como plano B se a integração do Firebase no Xcode travar.

5) Web Push no iOS (16.4+) só funciona para site adicionado à Tela de Início e com gesto do usuário; serve de complemento para artista que não instalar o app, não substitui o push nativo.

O que depende do dono: criar o projeto Firebase, registrar os dois apps, gerar a chave APNs na Apple, subir a chave no Firebase, gerar a chave da conta de serviço e guardá-la no Render (lista em passos_do_dono).

## Afirmações (53)

### A1 [informativo]
- O Firebase Cloud Messaging não tem custo no plano Spark (gratuito), que não pede forma de pagamento. Não é preciso assinar banco de dados nem outro produto do Firebase para enviar push.
- FONTE: https://firebase.google.com/pricing (página sem data; consultada em 12/12/2026)

### A2 [informativo]
- Limites do FCM: cota padrão de 600 mil mensagens por minuto por projeto; até 240 mensagens/minuto e 5.000/hora para um mesmo aparelho Android; mensagens colapsáveis têm rajada de 20 por app por aparelho com reposição de 1 a cada 3 minutos; carga máxima de 4.096 bytes por mensagem. Para cerca de 20 funcionários e centenas de artistas, nenhum limite é restrição.
- FONTE: https://firebase.google.com/docs/cloud-messaging/throttling-and-quotas (página sem data; consultada em 12/12/2026)

### A3 [exige_acao]
- Registro do app Android no Firebase pede o nome do pacote, que diferencia maiúsculas e NÃO pode ser alterado depois; ele tem de ser igual ao `appId` do Capacitor. O arquivo `google-services.json` vai em `android/app/`. O plugin oficial de push do Capacitor já traz o firebase-messaging; não é preciso adicionar o SDK à mão.
- FONTE: https://capacitorjs.com/docs/guides/push-notifications-firebase (documentação do Capacitor v9; consultada em 12/12/2026 (regra do pacote imutável: https://firebase.google.com/docs/android/setup))
- FAZER: Fechar o identificador do app (ex.: formato br.com.empresa.app) ANTES de registrar no Firebase, na Apple e no Google Play; o mesmo valor vale para os três.

### A4 [informativo]
- A impressão digital SHA-1 do certificado NÃO é necessária para o FCM. O Google a exige para serviços como Google Sign-In; no Firebase ela é opcional no registro e pode ser adicionada depois em Configurações do projeto > Seus apps > Adicionar impressão digital. O guia de push do Capacitor nem a menciona.
- FONTE: https://developers.google.com/android/guides/client-auth (página sem data; consultada em 12/12/2026 (adição posterior: https://support.google.com/firebase/answer/9137403))
- FAZER: Deixar o campo SHA-1 em branco no registro.

### A5 [exige_acao]
- Registro do app iOS no Firebase pede o Bundle ID (não pode ser alterado depois) e gera o `GoogleService-Info.plist`, que entra na raiz do projeto Xcode em todos os targets. O Firebase Apple SDK atual (13.3.0, 09/12/2026) é distribuído só por Swift Package Manager (CocoaPods encerrado na versão 12.19; a 13.0.0 saiu em 07/10/2026) e exige Xcode 26.2 ou superior e iOS 15 como mínimo.
- FONTE: https://firebase.google.com/docs/ios/setup (consultada em 12/12/2026; versões em https://firebase.google.com/support/release-notes/ios (13.3.0 de 09/12/2026))
- FAZER: Criar o projeto iOS do Capacitor com Swift Package Manager e manter o Xcode do Mac atualizado (26.2+).

### A6 [exige_acao]
- A chave de autenticação APNs (.p8) é criada em Certificates, Identifiers & Profiles > Keys > botão (+), marcando Apple Push Notifications service e clicando em Configure para escolher ambiente e tipo (Team Scoped ou Topic Specific). Só Account Holder ou Admin podem criar. O arquivo .p8 só pode ser baixado UMA vez ('you won't be able to download it again'). O Key ID aparece abaixo do nome da chave na mesma tela; o Team ID (10 caracteres) fica em developer.apple.com/account > Membership details.
- FONTE: https://developer.apple.com/help/account/keys/create-a-private-key (página sem data; consultada em 12/12/2026 (Key ID: https://developer.apple.com/help/account/keys/get-a-key-identifier ; Team ID: https://developer.apple.com/help/glossary/team-id/))
- FAZER: Dono gera a chave, guarda o .p8 em gerenciador de senhas e anota Key ID e Team ID.

### A7 [exige_acao]
- Desde 17/02/2025 as chaves APNs novas do tipo team-scoped são restritas a um ambiente (desenvolvimento/sandbox ou produção) e existe o tipo topic-specific (preso a um Bundle ID). O Firebase aceita chave de desenvolvimento, de produção ou as duas ('At least one is required'). Para um app só, a escolha prática é uma chave que cubra os dois ambientes, do tipo Team Scoped.
- FONTE: https://developer.apple.com/news/?id=wy4tb0uo (17/02/2025 (detalhe em https://developer.apple.com/documentation/usernotifications/establishing-a-token-based-connection-to-apns e https://firebase.google.com/docs/cloud-messaging/ios/get-started))
- FAZER: Na tela Configure, escolher o ambiente que cobre Sandbox e Production e 'Team Scoped (All Topics)'; se a tela só oferecer um ambiente por chave, criar duas chaves e subir as duas no Firebase.

### A8 [exige_acao]
- A chave .p8 é enviada ao Firebase em Configurações do projeto > Cloud Messaging > configuração do app Apple > 'APNs authentication key' > Upload, informando o Key ID. Com isso o FCM entrega no iOS via APNs e o servidor da empresa não precisa guardar a .p8. Erro THIRD_PARTY_AUTH_ERROR (401) no envio indica chave APNs ausente ou inválida no Firebase.
- FONTE: https://firebase.google.com/docs/cloud-messaging/ios/certs (página sem data; consultada em 12/12/2026)
- FAZER: Dono sobe o .p8 com Key ID (e Team ID, se o console pedir).

### A9 [exige_acao]
- No iOS o push exige: App ID com o serviço Push Notifications habilitado na conta de desenvolvedor, a capability Push Notifications ligada no Xcode (gera o entitlement `aps-environment`) e conta paga do Apple Developer Program. Sem o entitlement o registro falha. O app deve pedir o token a cada abertura e nunca guardá-lo em cache local, porque ele muda em restauração de backup, aparelho novo e reinstalação do sistema.
- FONTE: https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns (página sem data; consultada em 12/12/2026)
- FAZER: Marcar Push Notifications no App ID e no Xcode; registrar o aparelho no backend a cada abertura do app.

### A10 [informativo]
- `google-services.json` e `GoogleService-Info.plist` contêm identificadores 'unique, but non-secret' (chave de API, ID do projeto, ID do app); as chaves de API do Firebase 'are OK to include in code or checked-in config files'. A ressalva do Firebase é para projetos de código aberto. Em repositório privado, podem ser versionados.
- FONTE: https://firebase.google.com/docs/projects/api-keys (página sem data; consultada em 12/12/2026 (ressalva de código aberto: https://firebase.google.com/docs/projects/learn-more))
- FAZER: Versionar os dois arquivos por caminho explícito (nunca `git add -A`) se o repositório for privado.

### A11 [exige_acao]
- São SEGREDOS e nunca vão para o git: a chave .p8 da Apple ('this key must remain private') e o JSON da conta de serviço do Google ('Extremely high security awareness is required when working with service account keys'). Quem tem o JSON envia push em nome do projeto; quem tem a .p8 envia push para qualquer app do time.
- FONTE: https://firebase.google.com/docs/admin/setup (página sem data; consultada em 12/12/2026 (Apple: https://developer.apple.com/documentation/usernotifications/establishing-a-token-based-connection-to-apns))
- FAZER: Guardar em gerenciador de senhas; acrescentar os nomes desses arquivos ao .gitignore; em produção, usar Secret File do Render.

### A12 [exige_acao]
- No Render, um Secret File fica disponível em tempo de execução em `/etc/secrets/<nome-do-arquivo>` (e na raiz do serviço em serviços não Docker); o total de arquivos secretos por serviço é limitado a 1 MB. O Firebase recomenda apontar a credencial pela variável `GOOGLE_APPLICATION_CREDENTIALS` em vez de caminho no código.
- FONTE: https://render.com/docs/configure-environment-variables (página sem data; consultada em 12/12/2026)
- FAZER: Subir o JSON da conta de serviço como Secret File do `manto-backend` e ler o caminho por configuração com default desligado em app/config.py.

### A13 [exige_acao]
- Organizações do Google Cloud criadas a partir de 03/05/2024 nascem com a política que bloqueia a criação de chaves de conta de serviço (`iam.managed.disableServiceAccountKeyCreation`). Se o projeto Firebase for criado com uma conta Google Workspace dentro de uma organização assim, o botão 'Gerar nova chave privada' falha até alguém com o papel Organization Policy Administrator liberar a restrição.
- FONTE: https://docs.cloud.google.com/resource-manager/docs/secure-by-default-organizations (página sem data; consultada em 12/12/2026)
- FAZER: Se a geração da chave der erro de política, liberar a restrição só nesse projeto ou criar o projeto com uma conta fora da organização.

### A14 [informativo]
- API HTTP v1 do FCM: `POST https://fcm.googleapis.com/v1/projects/PROJECT_ID/messages:send` com `Authorization: Bearer <token OAuth2>`; o token de acesso, de curta duração, é emitido a partir do JSON da conta de serviço com o escopo `https://www.googleapis.com/auth/firebase.messaging` (exemplo oficial em Python usa `google.oauth2.service_account` do pacote google-auth). O Admin SDK faz essa autorização sozinho. A resposta de sucesso traz o `name` da mensagem.
- FONTE: https://firebase.google.com/docs/cloud-messaging/send/v1-api (página sem data; consultada em 12/12/2026)

### A15 [exige_acao]
- firebase-admin para Python está na 7.8.0 (11-12/11/2026): exige Python >= 3.10 (3.10 já obsoleto, recomendado 3.11+), classificado até Python 3.15. Dependências declaradas: cachecontrol, google-api-core[grpc], google-cloud-firestore, google-cloud-storage, pyjwt[crypto], cryptography>=50.0.2 e httpx[http2] fixado em versão exata. O backend do projeto roda Python 3.11.9 e fixa cryptography==46.0.7, o que conflita; além disso Firestore, Storage e gRPC não teriam uso.
- FONTE: https://pypi.org/project/firebase-admin/ (versão 7.8.0, novembro/2026 (notas: https://firebase.google.com/support/release-notes/admin/python))
- FAZER: Enviar pela API HTTP v1 com `google-auth` + `requests`, que já estão no requirements.txt; só adotar firebase-admin se o projeto aceitar subir o cryptography e as dependências extras.

### A16 [informativo]
- No firebase-admin, `send_all()` e `send_multicast()` foram removidos na 7.0.0 (17/07/2025). O envio em lote é `send_each()` / `send_each_for_multicast()` (até 500 por chamada), que no modo síncrono faz uma requisição HTTP por mensagem em um ThreadPoolExecutor; as variantes `_async` (desde 6.9.0) usam httpx. Não existe mais endpoint de lote: quem envia por HTTP direto faz um POST por mensagem.
- FONTE: https://firebase.google.com/support/release-notes/admin/python (notas até 7.8.0 (11/11/2026); código em https://github.com/firebase/firebase-admin-python/blob/main/firebase_admin/messaging.py)

### A17 [exige_acao]
- A documentação do firebase-admin e do google-auth não trata de fork do gunicorn nem de uso com threads; `initialize_app()` com o mesmo nome duas vezes levanta erro ('already exists').
- FONTE: https://firebase.google.com/docs/reference/admin/python/firebase_admin (página sem data; consultada em 12/12/2026)
- FAZER: Criar credencial e sessão HTTP de forma preguiçosa dentro de cada processo (na primeira chamada, depois do fork), protegidas por lock, com timeout curto; não criar no import do módulo.

### A18 [exige_acao]
- O FCM está migrando do token de registro para o Firebase Installation ID (FID): firebase-messaging Android 25.1.0 (16/06/2026) adicionou o registro por FID e tornou obsoletos `getToken`, `deleteToken` e `onNewToken`; o Firebase Apple SDK adicionou a nova API na 12.16.0 (08/07/2026) e tornou as de token obsoletas na 12.18.0 (19/08/2026). No envio, o campo `token` está marcado 'Deprecated: Use fid instead' e, durante a migração, também aceita FIDs. Não há data de remoção publicada; a documentação diz que os dois modos são 'fully co-supported'.
- FONTE: https://firebase.google.com/support/release-notes/android (notas de 16/06/2026 a 09/12/2026 (envio: https://firebase.google.com/docs/cloud-messaging/send/admin-sdk ; gestão: https://firebase.google.com/docs/cloud-messaging/manage-tokens))
- FAZER: Guardar o identificador com uma coluna de tipo (fcm_token | fid) e montar o JSON com `token` ou `fid` conforme o tipo; assim a troca futura não exige migração de dados.

### A19 [informativo]
- O plugin oficial @capacitor/push-notifications (9.0.2 no npm, licença MIT) usa firebase-messaging 25.0.1 e continua com token. Em 05/08/2026 a equipe do Capacitor fechou o pedido de migração para FID: 'we've decided against migrating to FID for now', sem prazo do Firebase, com revisão prevista para o segundo semestre de 2027.
- FONTE: https://github.com/ionic-team/capacitor-plugins/issues/2570 (05/08/2026)
- FAZER: Lançar com token é aceitável; acompanhar as notas de versão do Firebase por uma data de fim.

### A20 [exige_acao]
- O plugin @capacitor-firebase/messaging (Capawesome, Apache-2.0) devolve identificador do FCM nas duas plataformas e, na documentação atual, descreve a linha 9.x com `register()`/evento `registered` (FID) e `getToken()` obsoleto, exige Swift Package Manager no iOS e não pode conviver com outro plugin de push. Porém o npm mostrava `latest` = 8.7.0 (peer @capacitor/core >= 8) em 12/12/2026, sem 9.x publicada.
- FONTE: https://github.com/capawesome-team/capacitor-firebase/blob/main/packages/messaging/README.md (consultada em 12/12/2026 (npm: https://registry.npmjs.org/@capacitor-firebase/messaging/latest))
- FAZER: Na implementação, rodar `npm view @capacitor-firebase/messaging versions` e decidir; isolar o plugin atrás de um módulo único no front para a troca custar um arquivo.

### A21 [exige_acao]
- No plugin oficial, o evento `registration` devolve token APNs no iOS e token FCM no Android ('On iOS it contains the APNS token. On Android it contains the FCM token'). Para ter FCM no iOS, o guia oficial manda adicionar FirebaseMessaging por SPM, chamar `FirebaseApp.configure()` e, no AppDelegate, converter com `Messaging.messaging().token` antes de publicar o evento; no Capacitor 9 também é preciso `FirebaseAppDelegateProxyEnabled` = false no Info.plist, senão o evento pode nunca disparar. O plugin oficial não suporta push silencioso no iOS.
- FONTE: https://capacitorjs.com/docs/guides/push-notifications-firebase (documentação do Capacitor v9; consultada em 12/12/2026 (API: https://capacitorjs.com/docs/apis/push-notifications))
- FAZER: Aplicar as alterações do AppDelegate no Mac; testar o registro em aparelho físico (push não funciona de forma confiável em simulador).

### A22 [exige_acao]
- Mensagem `notification` é exibida pelo SDK/sistema quando o app está em segundo plano; mensagem só `data` é entregue ao código do app. No Capacitor, mensagem só de dados 'will NOT call pushNotificationReceived if the app has been killed'. Em mensagem combinada, a parte `data` chega ao app quando o usuário toca na notificação.
- FONTE: https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type (página sem data; consultada em 12/12/2026 (Capacitor: https://capacitorjs.com/docs/apis/push-notifications))
- FAZER: Como as telas são um WebView, enviar SEMPRE `notification` com título e corpo completos + `data` com a rota; nunca depender de mensagem só-dados para avisar o usuário.

### A23 [informativo]
- Campos do Android na mensagem v1: `android.priority` (normal ou high; high é o padrão de mensagem de notificação), `android.ttl`, `android.collapse_key`, `android.notification.channel_id` (o canal precisa ter sido criado pelo app, senão cai no canal padrão), `tag` (mesma tag substitui a notificação anterior), `notification_count` (número para launchers que mostram contagem), `click_action`, `default_sound`. No Android 8+ a importância vem do canal, não do campo de prioridade da notificação.
- FONTE: https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages (referência sem data; consultada em 12/12/2026)
- FAZER: Criar no app os canais (mensagens do CRM, convites, ponto, financeiro) com `createChannel` e enviar o `channel_id` correspondente; usar `tag` por conversa no CRM.

### A24 [informativo]
- Campos do iOS via `apns`: cabeçalhos `apns-push-type` (alert), `apns-priority` (10 imediato, 5 econômico; o FCM usa 10 por padrão e exige 5 em mensagem só-dados), `apns-collapse-id` (até 64 bytes; substitui a notificação anterior), `apns-expiration` (padrão do FCM: 30 dias). No payload `aps`: `badge` (número absoluto; 0 remove), `sound` ('default'), `thread-id` (agrupa), `interruption-level` (passive, active, time-sensitive, critical). Carga máxima de 4 KB.
- FONTE: https://developer.apple.com/documentation/usernotifications/sending-notification-requests-to-apns (página sem data; consultada em 12/12/2026 (payload: https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification))

### A25 [informativo]
- Mensagem de prioridade alta no Android deve resultar em notificação visível: se o FCM detectar, numa janela de 7 dias por instalação, que não resulta, rebaixa para prioridade normal; se o usuário desligou as notificações do app, as mensagens também são rebaixadas.
- FONTE: https://firebase.google.com/docs/cloud-messaging/android/message-priority (página sem data; consultada em 12/12/2026)
- FAZER: Usar prioridade alta só para aviso visível (mensagem de cliente, convite, lembrete de ponto).

### A26 [exige_acao]
- Não existe campo de 'link' para Android/iOS na mensagem v1 (`fcm_options.link` é só de Web Push). Para abrir uma tela, envia-se a rota no bloco `data` e o app a trata no evento de toque do plugin (`pushNotificationActionPerformed` no oficial, `notificationActionPerformed` no Capawesome).
- FONTE: https://firebase.google.com/docs/reference/fcm/rest/v1/projects.messages (referência sem data; consultada em 12/12/2026 (evento: https://capacitorjs.com/docs/apis/push-notifications))
- FAZER: Padronizar `data` = {superficie: sistema|portal, rota: caminho relativo}; no toque, a casca nativa escolhe a superfície e navega o WebView para a rota (só caminho do próprio domínio).

### A27 [informativo]
- O FCM guarda no máximo 4 chaves de colapso diferentes por aparelho e até 100 mensagens não colapsáveis pendentes no Android (ao estourar, descarta todas e avisa o app); mensagens de notificação são sempre colapsáveis. TTL padrão de 4 semanas, máximo de 28 dias; `ttl` 0 significa 'agora ou nunca'. Aparelho Android sem conexão há mais de um mês tem a mensagem aceita e descartada.
- FONTE: https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types (página sem data; consultada em 12/12/2026 (TTL: https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan))
- FAZER: TTL curto para lembrete de ponto (minutos) e de horas para mensagem do CRM.

### A28 [informativo]
- Existe um novo bloco `android_v2` (tipos RemoteNotification e BackgroundSync) no mesmo endpoint v1, mutuamente exclusivo com `android`. A página do FCM o descreve como prévia que exige o SDK cliente 26.1.0-eap01; a página de Doze do Android já chama o modelo antigo de 'deprecated'. Não há cronograma, e os plugins do Capacitor ainda não tratam os novos callbacks.
- FONTE: https://firebase.google.com/docs/cloud-messaging/send/v2-api (página sem data; consultada em 12/12/2026)
- FAZER: Começar com `android` clássico; concentrar a montagem da mensagem numa função só para trocar depois.

### A29 [exige_acao]
- Erros do envio v1: UNREGISTERED (404) manda remover o registro e parar de enviar; INVALID_ARGUMENT (400) pode ser registro inválido OU payload errado; SENDER_ID_MISMATCH (403) é registro de outro projeto; QUOTA_EXCEEDED (429) pede recuo exponencial a partir de 1 minuto; UNAVAILABLE (503) e INTERNAL (500) pedem nova tentativa com recuo, respeitando Retry-After; THIRD_PARTY_AUTH_ERROR (401) aponta credencial APNs inválida. A orientação oficial é apagar o registro em UNREGISTERED e, em INVALID_ARGUMENT, só quando houver certeza de que o payload é válido.
- FONTE: https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode (referência sem data; consultada em 12/12/2026 (regra de apagar: https://firebase.google.com/docs/cloud-messaging/manage-tokens))
- FAZER: Apagar em 404 UNREGISTERED e 403 SENDER_ID_MISMATCH; em 400, registrar em log e só apagar se o mesmo payload funcionou para outro aparelho; 429/500/503 com no máximo uma ou duas tentativas.

### A30 [exige_acao]
- Boas práticas oficiais de registros: guardar no servidor o identificador com carimbo de data atualizado a cada envio do app ('We strongly recommend implementing a registration timestamp'); por padrão o FCM considera o registro parado após um mês sem conexão; no Android, após 270 dias de inatividade o registro expira e os envios são rejeitados; no iOS (APNs) não há essa expiração, então a limpeza cabe ao servidor. Com o SDK em auto-inicialização, a renovação é automática.
- FONTE: https://firebase.google.com/docs/cloud-messaging/manage-tokens (página sem data; consultada em 12/12/2026)
- FAZER: O app reenvia o registro a cada abertura e a cada evento de novo token; o servidor atualiza `visto_em` e deixa de enviar para registros sem atualização há 60-90 dias.

### A31 [informativo]
- O FID muda em reinstalação, limpeza de dados do app e após 270 dias de inatividade; apagar pelo cliente (`Installations.delete()`) gera outro imediatamente. Restauração de backup pode fazer duas instalações compartilharem o mesmo FID e causar erros 404; o Firebase recomenda excluir o arquivo de instalação do backup. As APIs de servidor do Instance ID e os grupos de aparelhos serão desligados em 29/09/2027 (não afeta este desenho, que não os usa).
- FONTE: https://firebase.google.com/docs/projects/manage-installations (página sem data; consultada em 12/12/2026 (backup e desligamento: https://firebase.google.com/docs/cloud-messaging/troubleshooting))

### A32 [exige_acao]
- A Apple orienta associar o token à conta do usuário no servidor e prever vários aparelhos por usuário ('a user can have multiple devices, prepare your app to handle multiple device tokens').
- FONTE: https://developer.apple.com/documentation/usernotifications/registering-your-app-with-apns (página sem data; consultada em 12/12/2026)
- FAZER: Tabela de aparelhos com uma linha por instalação: identificador único, tipo, plataforma, superfície (sistema/portal), dono (usuário OU artista), versão do app, criado_em, visto_em. Registrar = upsert pelo identificador, transferindo para a conta logada. Logout e troca Sistema/Portal apagam o vínculo no servidor ANTES do novo login, para aviso de funcionário nunca cair em sessão de artista no mesmo aparelho.

### A33 [exige_acao]
- Regra do próprio projeto: o banco de desenvolvimento `manto_local` é cópia da produção e scripts que sobem o app podem falar com serviços reais; e-mail e convites já têm travas (`_suppress_mail`, `_suppress_calendar_invites`). Uma tabela de aparelhos copiada da produção permitiria que um verify disparasse push para celulares reais.
- FONTE: C:\tmp\mp386\CLAUDE.md (seção 4) e app/config.py (repositório, branch 386-app-celular em 12/12/2026)
- FAZER: Criar `_suppress_push` no mesmo padrão, ligado por default fora de produção; push só envia com credencial presente E chave de configuração ligada.

### A34 [exige_acao]
- iOS: a Apple recomenda pedir a permissão em contexto, e não na primeira abertura ('Make the request in a context that helps people understand why your app needs authorization'); o diálogo do sistema aparece uma única vez, e pedidos seguintes não mostram nada. Existe a autorização provisória (`.provisional`), sem diálogo, em que as notificações chegam em silêncio só na Central de Notificações com botões Manter/Desativar.
- FONTE: https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications (página sem data; consultada em 12/12/2026)
- FAZER: Mostrar uma tela própria depois do primeiro login ('Quer ser avisado de convites e mensagens?') e só então chamar o pedido do sistema; se negado, oferecer atalho para os Ajustes.

### A35 [exige_acao]
- Android 13+ (API 33): `POST_NOTIFICATIONS` é permissão em tempo de execução e, em instalação nova, as notificações nascem desligadas. Apps com alvo 13+ controlam quando o diálogo aparece; a recomendação é esperar o usuário conhecer o app e pedir em contexto. No Capacitor, `register()` não pede permissão: é preciso chamar `requestPermissions()` antes.
- FONTE: https://developer.android.com/develop/ui/views/notifications/notification-permission (página sem data; consultada em 12/12/2026)
- FAZER: Mesmo fluxo do iOS: explicação própria depois do login, depois `requestPermissions()`, depois `register()`.

### A36 [bloqueia]
- Diretriz 4.5.4 da App Store: 'Push Notifications must not be required for the app to function, and should not be used to send sensitive personal or confidential information'; promoção por push só com consentimento explícito e opção de sair. A 5.1.2(i) proíbe exigir que o usuário ative push para acessar funcionalidades.
- FONTE: https://developer.apple.com/app-store/review/guidelines/ (diretrizes vigentes em 12/12/2026 (página sem data visível na extração))
- FAZER: O app funciona inteiro com push negado; texto do push genérico (sem valor de cachê, CPF, nome ou dado de cliente); não usar push para propaganda.

### A37 [informativo]
- Doze e App Standby adiam rede e tarefas com o aparelho parado, mas o FCM é o canal recomendado: mensagens urgentes e visíveis são entregues mesmo em Doze, com acesso temporário à rede; mensagens de prioridade normal podem atrasar até a janela de manutenção. Pedir isenção de otimização de bateria não é aceitável pela política do Google Play para apps que podem usar FCM.
- FONTE: https://developer.android.com/training/monitoring-device-state/doze-standby (página sem data; consultada em 12/12/2026)
- FAZER: Não pedir a permissão de ignorar otimização de bateria; usar notificação visível de prioridade alta.

### A38 [informativo]
- App em estado 'parado' (usuário usou 'Forçar parada') permanece assim até o usuário abri-lo de novo; no Android 15 o sistema também cancela os pending intents do app. Nesse estado o app não recebe push.
- FONTE: https://developer.android.com/about/versions/15/behavior-changes-all (Android 15; consultada em 12/12/2026)
- FAZER: Incluir na orientação à equipe: não usar 'Forçar parada'; se usou, abrir o app uma vez.

### A39 [exige_acao]
- Samsung (One UI): apps sem uso por muito tempo ('currently set to 16 days') entram em suspensão profunda e 'can't perform any activities, including notifications'; o usuário isenta o app em Configurações > Assistência do aparelho > Bateria > Limites de uso em segundo plano > 'Apps que nunca entram em suspensão'.
- FONTE: https://developer.samsung.com/mobile/app-management.html (seção 'Changes in One UI 6 (Android 14)'; página sem data; consultada em 12/12/2026)
- FAZER: Guia de uma tela para a equipe e para artistas com Samsung: marcar o app como 'nunca suspender'.

### A40 [informativo]
- Fonte comunitária (não oficial) classifica Huawei, Xiaomi, OnePlus e Samsung como os fabricantes que mais encerram apps em segundo plano, o que afeta a entrega de push; em Xiaomi costuma ser preciso liberar 'início automático' do app.
- FONTE: https://dontkillmyapp.com/ (site comunitário sem data; consultado em 12/12/2026)
- FAZER: Testar em pelo menos um Samsung e um Xiaomi reais antes de anunciar o recurso.

### A41 [informativo]
- iOS com app fechado: notificação de alerta é exibida pelo sistema sem o app rodar. Já a notificação silenciosa (`content-available`) é de baixa prioridade, sem garantia de entrega, limitada na prática a duas ou três por hora, e é descartada se o app foi encerrado à força.
- FONTE: https://developer.apple.com/documentation/usernotifications/pushing-background-updates-to-your-app (página sem data; consultada em 12/12/2026)
- FAZER: Não desenhar nada que dependa de push silencioso.

### A42 [informativo]
- O cliente FCM no Android exige Android 7.0+ com a Google Play Store instalada (Google Play services); o firebase-messaging 26.0.0 (07/10/2026) elevou o mínimo para API 24. Aparelhos sem serviços do Google não recebem push pelo FCM.
- FONTE: https://firebase.google.com/docs/cloud-messaging/android/get-started (página sem data; consultada em 12/12/2026)

### A43 [exige_acao]
- Contador no ícone, iOS: o servidor envia `aps.badge` com o número absoluto (0 remove); o sistema não soma sozinho.
- FONTE: https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification (página sem data; consultada em 12/12/2026)
- FAZER: O backend calcula o total de pendências do usuário e envia em cada push; o app zera/atualiza ao abrir.

### A44 [informativo]
- Contador no ícone, Android: desde o 8.0 o launcher mostra um ponto automaticamente enquanto houver notificação ativa do app; alguns launchers mostram número (`setNumber` / `notification_count`). 'On Android there is no official API to set a badge'; plugin de badge não mostra nada em launchers padrão como o do Pixel, e no iOS limpar o badge pelo plugin também limpa as notificações.
- FONTE: https://developer.android.com/develop/ui/views/notifications/badges (página sem data; consultada em 12/12/2026 (plugin: https://capawesome.io/docs/sdks/capacitor/badge/))
- FAZER: No Android, aceitar o ponto automático e enviar `notification_count`; não prometer número no ícone.

### A45 [bloqueia]
- Google Play, formulário 'Segurança dos dados': o desenvolvedor responde também pelos SDKs de terceiros; o tipo 'IDs do dispositivo ou outros' cita expressamente o Firebase installation ID; envio a prestador que processa em nome do desenvolvedor não conta como 'compartilhamento'; política de privacidade é obrigatória para concluir o formulário, que também pergunta se há mecanismo de exclusão de dados.
- FONTE: https://support.google.com/googleplay/android-developer/answer/10787469 (página sem data; consultada em 12/12/2026)
- FAZER: Declarar 'IDs do dispositivo ou outros' como coletado, finalidade 'Funcionalidade do app', criptografado em trânsito, não compartilhado.

### A46 [exige_acao]
- Dados que os SDKs do Firebase para Android coletam por causa do push: firebase-installations gera e coleta o FID ('does not uniquely identify a user or physical device') e o user agent do Firebase (versão do SO, modelo, marca); firebase-messaging coleta a versão do app. Tudo trafega por HTTPS e o Firebase permite exclusão. Endereço IP não é listado para esses SDKs.
- FONTE: https://firebase.google.com/docs/android/play-data-disclosure (página sem data; consultada em 12/12/2026)
- FAZER: Não adicionar Google Analytics ao app (aumentaria o que declarar).

### A47 [bloqueia]
- Apple, rótulos de privacidade: o desenvolvedor declara também as práticas dos SDKs. O Firebase informa que o Cloud Messaging no iOS 'Records the APNs token and associates it with a collected app installation ID' e que o Installations coleta o user agent; o Firebase Core não coleta dados. A categoria da Apple para isso é Identificadores > Device ID ('device-level ID'); a finalidade aplicável é App Functionality; não é rastreamento, pois não há uso para publicidade nem corretor de dados.
- FONTE: https://firebase.google.com/docs/ios/app-store-data-collection (página sem data; consultada em 12/12/2026 (definições: https://developer.apple.com/app-store/app-privacy-details/))
- FAZER: No App Store Connect, declarar Device ID: coletado, vinculado ao usuário (o servidor liga o identificador à conta), finalidade Funcionalidade do app, sem rastreamento.

### A48 [bloqueia]
- A Apple exige manifesto de privacidade (e assinatura, quando binário) para os SDKs da sua lista, que inclui FirebaseCore, FirebaseInstallations, FirebaseMessaging, GoogleUtilities, GoogleDataTransport, nanopb, Promises, Capacitor e Cordova. O Firebase inclui os manifestos desde a 10.22.0 (04/03/2024).
- FONTE: https://developer.apple.com/support/third-party-SDK-requirements/ (página sem data; consultada em 12/12/2026 (Firebase 10.22.0: https://firebase.google.com/support/release-notes/ios))
- FAZER: Usar as versões atuais (Firebase 13.x, Capacitor 9); não fixar SDK antigo.

### A49 [informativo]
- Alternativa APNs direto: conexão HTTP/2 com TLS 1.2+ para `api.push.apple.com` (produção) ou `api.sandbox.push.apple.com` (desenvolvimento), `POST /3/device/<token>`, cabeçalho `authorization: bearer <JWT>` assinado em ES256 com a .p8 (`kid` = Key ID, `iss` = Team ID), renovado no máximo a cada 20 minutos e no mínimo a cada 60. Respostas que mandam apagar o token: 410 Unregistered/ExpiredToken e 400 BadDeviceToken/DeviceTokenNotForTopic; 429 TooManyProviderTokenUpdates indica JWT renovado com frequência demais.
- FONTE: https://developer.apple.com/documentation/usernotifications/establishing-a-token-based-connection-to-apns (página sem data; consultada em 12/12/2026 (erros: https://developer.apple.com/documentation/usernotifications/handling-notification-responses-from-apns))

### A50 [exige_acao]
- Comparação das rotas. FCM nas duas plataformas: um remetente, uma credencial no servidor (JSON da conta de serviço), um conjunto de erros, a .p8 fica só no Firebase e o FCM cuida de sandbox/produção; custo: SDK do Firebase no iOS e a conversão de token no AppDelegate, que usa API marcada como obsoleta desde 08/2026. APNs direto no iOS + FCM no Android: nenhum SDK do Firebase no iOS (o plugin oficial já devolve o token APNs), mas dois remetentes no Flask, cliente HTTP/2 (que o `requests` não faz), .p8 no servidor e controle de ambiente por aparelho.
- FONTE: https://capacitorjs.com/docs/apis/push-notifications (documentação do Capacitor v9; consultada em 12/12/2026)
- FAZER: Adotar FCM nas duas plataformas; manter APNs direto como plano B documentado se a integração do Firebase no Xcode travar.

### A51 [informativo]
- Web Push no iOS/iPadOS existe desde a 16.4 apenas para site adicionado à Tela de Início; a permissão só pode ser pedida em resposta a gesto do usuário; usa VAPID e os padrões Push API/Service Worker; não exige Apple Developer Program; o Safari revoga a permissão se o push não exibir notificação imediatamente.
- FONTE: https://developer.apple.com/documentation/usernotifications/sending-web-push-notifications-in-web-apps-and-browsers (página sem data; consultada em 12/12/2026 (anúncio: https://webkit.org/blog/13878/web-push-for-web-apps-on-ios-and-ipados/ de 16/02/2023))
- FAZER: Tratar como complemento opcional e posterior (artista que não instala o app); a coluna de tipo da tabela já prevê `webpush`.

### A52 [exige_acao]
- O Apple Developer Program custa US$ 99 por ano e é pré-requisito para criar a chave APNs, habilitar Push Notifications e distribuir o app.
- FONTE: https://developer.apple.com/programs/ (página sem data; consultada em 12/12/2026)
- FAZER: Concluir a inscrição antes dos passos da Apple.

### A53 [informativo]
- Os relatórios de entrega do console do Firebase (enviadas, recebidas, aberturas) exigem Google Analytics, e a API de dados de entrega só cobre Android com até 5 dias de atraso. Sem Analytics, o diagnóstico vem das respostas da API de envio.
- FONTE: https://firebase.google.com/docs/cloud-messaging/understand-delivery (página sem data; consultada em 12/12/2026)
- FAZER: Registrar no próprio banco cada envio (aparelho, tipo de aviso, resultado/erro) para diagnosticar sem Analytics.

## Passos do dono

1. Definir, junto com quem desenvolve, o identificador único do app (mesmo valor para pacote Android, Bundle ID do iOS e appId do Capacitor). Depois de registrado no Firebase e nas lojas, não muda.
   - onde: Decisão interna (formato de domínio invertido, ex.: br.com.suaempresa.app)
   - custo: R$ 0
   - prazo: 10 minutos
   - antes: Nenhum
2. Escolher a conta Google que será dona do projeto Firebase (de preferência uma conta da empresa, não pessoal) e criar o projeto: nome livre, Google Analytics DESLIGADO na criação.
   - onde: https://console.firebase.google.com/ > Criar um projeto
   - custo: R$ 0 (plano Spark, sem cartão)
   - prazo: 5 minutos
   - antes: Conta Google. Se for conta Workspace de organização criada depois de 03/05/2024, ver o passo da chave da conta de serviço.
3. Adicionar um segundo proprietário ao projeto (outra conta sua ou da empresa), para não depender de um login só.
   - onde: https://console.firebase.google.com/project/_/settings/iam > Adicionar membro > papel Proprietário
   - custo: R$ 0
   - prazo: 2 minutos
   - antes: Projeto criado
4. Registrar o app Android: informar o nome do pacote combinado, deixar o campo SHA-1 em branco, baixar o `google-services.json` e salvar numa pasta fora do repositório, avisando o caminho na sessão de desenvolvimento.
   - onde: https://console.firebase.google.com/project/_/settings/general > Seus apps > ícone do Android
   - custo: R$ 0
   - prazo: 5 minutos
   - antes: Identificador do app definido
5. Na Apple, criar (ou abrir) o App ID com o mesmo Bundle ID e marcar o serviço Push Notifications.
   - onde: https://developer.apple.com/account/resources/identifiers/list > (+) App IDs > App > marcar Push Notifications
   - custo: Incluído na anuidade de US$ 99 do Apple Developer Program
   - prazo: 5 minutos
   - antes: Inscrição no Apple Developer Program aprovada; papel Account Holder ou Admin
6. Criar a chave APNs: nome livre, marcar 'Apple Push Notifications service (APNs)', clicar em Configure, escolher o ambiente que cobre Sandbox e Production e o tipo Team Scoped (All Topics), confirmar e BAIXAR o arquivo .p8 (só dá para baixar uma vez). Anotar o Key ID que aparece abaixo do nome da chave.
   - onde: https://developer.apple.com/account/resources/authkeys/list > botão (+)
   - custo: R$ 0 (incluído na anuidade)
   - prazo: 5 minutos
   - antes: Papel Account Holder ou Admin
7. Anotar o Team ID (10 caracteres).
   - onde: https://developer.apple.com/account > Membership details
   - custo: R$ 0
   - prazo: 1 minuto
   - antes: Inscrição ativa
8. Guardar o .p8, o Key ID e o Team ID em um gerenciador de senhas. Não mandar por WhatsApp nem e-mail, e não colocar na pasta do repositório.
   - onde: Gerenciador de senhas da empresa
   - custo: R$ 0
   - prazo: 2 minutos
   - antes: Chave criada
9. Registrar o app iOS no Firebase com o mesmo Bundle ID e baixar o `GoogleService-Info.plist` (salvar junto do arquivo do Android, fora do repositório).
   - onde: https://console.firebase.google.com/project/_/settings/general > Seus apps > Adicionar app > ícone do iOS
   - custo: R$ 0
   - prazo: 5 minutos
   - antes: Bundle ID definido
10. Subir a chave APNs no Firebase: enviar o arquivo .p8 e informar o Key ID (e o Team ID, se o console pedir).
   - onde: https://console.firebase.google.com/project/_/settings/cloudmessaging > app Apple > Chave de autenticação de APNs > Fazer upload
   - custo: R$ 0
   - prazo: 3 minutos
   - antes: App iOS registrado no Firebase; .p8, Key ID e Team ID em mãos
11. Gerar a chave da conta de serviço que o servidor usa para enviar push: clicar em 'Gerar nova chave privada' e guardar o JSON no gerenciador de senhas. Se aparecer erro de política da organização, liberar a restrição de criação de chaves para este projeto (papel Administrador de políticas da organização) ou recriar o projeto com conta fora da organização.
   - onde: https://console.firebase.google.com/project/_/settings/serviceaccounts/adminsdk
   - custo: R$ 0
   - prazo: 3 minutos (mais, se houver bloqueio de política)
   - antes: Ser proprietário do projeto
12. Colocar o JSON da conta de serviço no Render como arquivo secreto do serviço `manto-backend` (nome combinado com o desenvolvimento). Fazer fora do horário da equipe (a partir das 19h), porque alterar o ambiente pode reiniciar o backend.
   - onde: https://dashboard.render.com/ > manto-backend > Environment > Secret Files > Add Secret File
   - custo: R$ 0 (sem serviço novo no Render)
   - prazo: 5 minutos
   - antes: JSON gerado; código de push já publicado ou pronto para publicar com o recurso desligado por padrão
13. Abrir uma sessão no Mac com Xcode 26.2 ou mais novo, entrar com o Apple ID da conta de desenvolvedor no Xcode e conectar o GitHub, para compilar o app iOS, ligar a capability Push Notifications e testar o push em um iPhone físico.
   - onde: Mac: App Store > Xcode; Xcode > Settings > Accounts
   - custo: R$ 0
   - prazo: 1 a 2 horas na primeira vez (download do Xcode)
   - antes: Apple Developer Program ativo; repositório com o projeto iOS; arquivos do Firebase entregues
14. Fazer um envio de teste pelo console do Firebase para um aparelho Android e um iPhone de teste, com o app fechado.
   - onde: https://console.firebase.google.com/project/_/messaging > Nova campanha > Notificações > Enviar mensagem de teste
   - custo: R$ 0
   - prazo: 10 minutos
   - antes: App instalado nos aparelhos de teste e identificador de registro copiado da tela de diagnóstico do app
15. Preencher as declarações de privacidade das lojas incluindo o identificador de push: no Google Play, 'IDs do dispositivo ou outros' (coletado, funcionalidade do app, criptografado em trânsito, não compartilhado); na Apple, Identificadores > Device ID (vinculado ao usuário, Funcionalidade do app, sem rastreamento).
   - onde: https://play.google.com/console > app > Conteúdo do app > Segurança dos dados; https://appstoreconnect.apple.com > app > Privacidade do app
   - custo: R$ 0
   - prazo: 30 minutos (junto com o restante do formulário)
   - antes: Contas das lojas criadas; política de privacidade publicada
16. Orientar equipe e artistas na instalação: aceitar as notificações quando o app pedir; em Samsung, pôr o app em 'Apps que nunca entram em suspensão'; em Xiaomi, liberar 'Início automático'; não usar 'Forçar parada'.
   - onde: No aparelho de cada pessoa: Configurações > Bateria (Samsung: Assistência do aparelho > Bateria > Limites de uso em segundo plano)
   - custo: R$ 0
   - prazo: 2 minutos por aparelho
   - antes: App publicado ou em teste interno

## Incertezas

- Não há data oficial para o fim dos tokens de registro do FCM: a documentação só diz que `token` 'will be removed' e que os dois modos convivem. A equipe do Capacitor prometeu rever no 2o semestre de 2027. Acompanhar as notas de versão do Firebase.
- @capacitor-firebase/messaging: a documentação (README e capawesome.io) descreve a linha 9.x com registro por FID, mas o registro do npm mostrava `latest` 8.7.0 e nenhuma 9.x em 12/12/2026, e o CHANGELOG não cita FID. Não consegui confirmar se a 9 já foi publicada nem se a 8.7.0 funciona no Capacitor 9. Conferir com `npm view` antes de escolher.
- Não confirmei se `Messaging.messaging().token` (usado no guia oficial do Capacitor para obter o FCM no iOS) continua compilando no Firebase Apple SDK 13.x; a documentação do Firebase diz que está obsoleto, mas ainda utilizável. Só um build no Mac confirma.
- Status do `android_v2` (RemoteNotification/BackgroundSync): a página do FCM o trata como prévia (SDK 26.1.0-eap01), enquanto a página de Doze do Android já chama o modelo anterior de 'deprecated'. Sem cronograma oficial.
- Não encontrei fonte primária sobre firebase-admin ou google-auth com gunicorn `--preload` e threads (segurança no fork). A recomendação de inicializar de forma preguiçosa por processo é prática de engenharia, não regra documentada. O `startCommand` do render.yaml não mostra `--preload` na linha lida; a memória do projeto diz que há preload.
- O 'peso' do firebase-admin não foi medido (tamanho instalado); a conclusão vem da lista de dependências. O PyPI da 7.8.0 fixa httpx 0.28.1 e o setup.py do ramo principal já fixa 0.29.0: em ambos é pino exato.
- O rótulo exato da opção de ambiente na tela da Apple ('Sandbox & Production') e o limite de duas chaves APNs team-scoped por time vêm de guias de terceiros (OneSignal, Airship); a página da Apple só diz 'choose the environment configuration'.
- A documentação do Firebase só cita o Key ID no envio da .p8; que o console também pede o Team ID vem de guias de terceiros.
- Não achei frase oficial do Firebase dizendo que app com 'Forçar parada' não recebe FCM; a página do Android 15 descreve o estado parado, e o efeito sobre push é comportamento conhecido da plataforma. Para Xiaomi/Huawei só há fonte comunitária.
- O enquadramento do identificador de push como 'Device ID' nos rótulos da Apple é interpretação minha: o Firebase deixa a classificação para o desenvolvedor. No Google Play o enquadramento é explícito.
- Não confirmei se os plugins do Capacitor expõem a autorização provisória do iOS (`.provisional`); os tipos documentados não a mencionam.
- A Apple documenta Web Push para apps web da Tela de Início e Safari; não há frase explícita sobre o WKWebView dentro de app nativo, mas nada indica suporte ali.
- Quase todas as páginas do Firebase, Apple e Android vieram sem data de atualização na extração; onde não havia data, registrei a data da consulta. As diretrizes da App Store têm mais de 100 mil caracteres e só o trecho inicial foi lido (4.5.4 e 5.1.2(i) estavam nele).
- Os endereços do console do Firebase com `project/_/` (seletor de projeto) seguem o padrão usado nos links da documentação oficial, mas não foram abertos nesta pesquisa (exigem login).
- Não confirmei em fonte do Render se salvar um Secret File reinicia o serviço automaticamente ou oferece 'salvar sem implantar'.

