# Roteiro — 386 (app de celular)

Três partes: como rodar, o roteiro de aparelho (o portão do que é nativo) e o roteiro das lojas.

## A. Como rodar

### Servidor e verify

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim() -replace '/manto_local', '/manto_386'
$env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
python -m flask db upgrade
python specs/386-app-celular/verify_386.py
```

O espelho `manto_386` é restaurado do dump noturno (o `manto_local` costuma estar na migration de outra
branch). O verify troca o remetente do FCM por um de mentira: nunca fala com serviço de fora.

**Restaurar sem perder tabela** (dívida 292 do `docs/05`): o dump da produção traz linhas
`ALTER TABLE … ALTER COLUMN … SET (pg_attver=N);` que o Postgres local (18.4) não conhece. Com o
`pg_restore` direto, a tabela inteira falha e some (em 12/12 sumiram `event_roles`, `links_cartao`,
`horas_extras_do_evento`, `horas_extras_linhas` e `diferencas_de_cache`), e quem descarta o stderr não vê.
O caminho que funciona:

```powershell
pg_restore --no-owner --no-privileges -f dump.sql <arquivo.dump>      # vira SQL, sem tocar em banco
# tirar as linhas que contêm "SET (pg_attver=" (script à parte) e então:
psql -v ON_ERROR_STOP=1 -d manto_386 -f dump-limpo.sql                # para no primeiro erro
```

Conferir depois: `SELECT count(*) FROM event_roles` (mais de 3 mil linhas) e o número de tabelas.

### Telas no navegador (sem aparelho)

`@manto/nativo` tem um dublê só de desenvolvimento: no console do Browser pane,
`localStorage.setItem("manto.dubla_app", "android")` e recarregar. As SPAs passam a se comportar como
dentro do app (tela de destravar, oferta da entrada direta, sair volta para a escolha), com o cofre e as
preferências guardados em `localStorage`. Nada disso existe no build de produção.

Outras chaves do dublê: `manto.dubla_biometria` (`ok`, `cancela`, `bloqueada`, `perdida`, `sem`);
`manto.dubla_sistema` e `manto.dubla_portal` (os endereços da escolha de mentira, quando cada SPA roda numa
porta); `sessionStorage["manto.destravado"]` apagado simula fechar e abrir o aplicativo. Com as duas SPAs
em portas diferentes do mesmo host, o cookie é um só e as instalações são duas: entrar num lado derruba a
sessão do outro. No aplicativo de verdade a origem é uma só.

### Casca e Android (no Mac)

A casca é montada pela sessão do Mac (`mac.md`). Lá:

```bash
cd mobile
npm ci
npm run typecheck
npm run build            # gera mobile/dist (a casca)
npx cap sync android
cd android
export JAVA_HOME='<pasta do JDK 21>'     # o Capacitor 9 compila com Java 21
./gradlew assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

Em desenvolvimento, a casca aponta para outro servidor com um comando só:
`MANTO_HOST=<host> npm run sincronizar -- <android|ios>` (em `mobile/`). O host é lido do ambiente ou da
linha `MANTO_HOST=` de `mobile/.env.local`; sem nenhum dos dois, é a produção. Host com porta, barra,
curinga ou espaço dá erro (`mobile/host.cjs`). **Para voltar à produção, apague o `mobile/.env.local`** e
rode `npm run sincronizar` sem variável: com o arquivo esquecido, o próximo build sai apontando para o
servidor de teste sem nenhum aviso. Confira com `grep -rE '10\.0\.2\.2|127\.0\.0\.1' mobile/dist`, que tem
de sair vazio. Depurar o WebView: `chrome://inspect` no Chrome. Nunca publicar com a depuração do WebView
ligada.

Servidor de teste (a bancada do protótipo): foi apagada da branch; o último commit em que existe é o
`9a1131ff` (`git archive 9a1131ff mobile/prototipo`, extraído fora do repositório). O passo a passo está em
`prototipo.md`, "Testar contra servidor local". No Android, o build de depuração confia em CA de
**usuário**: a CA de teste é instalada no aparelho pelas configurações de segurança, e não vai mais dentro
do app. O build de release não confia em CA de usuário.

Pacotes do kit do Android: no kit novo o `sdkmanager` está obsoleto; instala-se com `android sdk install`
(Android CLI). No Android 17 (alvo 37) o app só alcança um servidor da rede local com a permissão
`ACCESS_LOCAL_NETWORK`, que é pedida em tempo de uso: para testar contra o servidor local, declare-a
**só no manifesto de depuração** e conceda com `adb shell pm grant <pacote>
android.permission.ACCESS_LOCAL_NETWORK`. A casca que vai para a loja não declara essa permissão (a
produção é host público). Depois de mexer no `capacitor.config.ts`, na lista de plugins ou na versão do
Capacitor, faça a "Conferência da ponte" de `prototipo.md` (Passo 2): uma entrada malformada em
`allowNavigation` tira a ponte da página sem erro visível.

O `google-services.json` (Entrega 2) é copiado à mão para `mobile/android/app/`. Ele não entra no git.

## B. Roteiro de aparelho

Feito em celular de verdade, com o app instalado pelo cabo (ou pela faixa de teste). Cada passo tem um
resultado esperado; o que falhar vira correção antes do envio, ou dívida no `docs/05` com o motivo. Anotar
aparelho, versão do sistema e versão do app.

### História 1 — escolha

1. Instalar e abrir. Aparece a tela de escolha, com "Sistema", "Portal", "Privacidade" e "Fale com a
   Manto". Nenhum pedido de permissão. Nenhuma barra de endereço.
2. Tocar em "Sistema": login da equipe. Voltar para a escolha sem entrar. Tocar em "Portal": login do
   artista.
3. Entrar no Portal, fechar o app (tirar da lista de recentes) e abrir: vai direto para o Portal.
4. "Sair": volta para a escolha. Entrar no Sistema.

### História 2 — entrada direta

5. Primeiro login com senha: o app oferece "Entrar com o rosto ou a digital nas próximas vezes". Recusar.
   Fechar e abrir: continua logado (a sessão sobreviveu), sem pedir rosto.
6. Sair, entrar de novo e aceitar a oferta. Fechar e abrir: o celular pede o rosto ou a digital e entra
   sem senha, em até 5 segundos.
   **Um pedido de rosto só** por abertura, também no Android (o cofre é lido e regravado em seguida).
7. Errar a biometria três vezes ou cancelar: aparece "Entrar com a senha", e ela funciona.
8. Deixar o app em segundo plano por mais de 5 minutos e voltar: pede a conferência de novo.
9. Com dois celulares na mesma conta: "Sair" em um não mexe no outro. No Sistema, o Superadmin redefine
   a senha dessa pessoa: os dois pedem a senha na próxima abertura.
9a. Abrir o app em modo avião com a entrada direta ligada, conferir o rosto, ver "Tentar novamente",
    ligar a rede e tocar: entra. Repetir três vezes seguidas: a entrada direta continua valendo.
9b. Num celular sem rosto nem digital cadastrados: o app não oferece a entrada direta e segue logado.
9c. Cadastrar uma digital nova nos ajustes do celular e abrir o app: pede a senha, e oferece a entrada
    direta de novo.

### História 3 — comportamento de app

10. Modo avião, abrir o app: "Sem conexão" e "Tentar novamente". Ligar a rede e tocar: entra.
11. Com o app aberto, cortar a rede e navegar: aviso de sem conexão, sem voltar para o login.
12. Tocar num WhatsApp, num endereço e num link do Drive: abrem fora; ao voltar, o app está na mesma tela.
13. Abrir os gastos recorrentes pelo atalho do Início: abre dentro do app, logado. O atalho do catálogo
    abre fora do app (navegador). "Imprimir" da ficha de figurino não aparece; no lugar, a dica de usar o
    computador.
14. Baixar o PDF de um orçamento: abre o compartilhar do aparelho. O "Baixar" do visualizador, idem.
15. Inserir comprovante: o app oferece tirar foto ou escolher arquivo (no Android, pela folha "Tirar foto"
    / "Escolher arquivo"; no iPhone, pelo seletor do sistema). Um campo que só aceita PDF abre direto os
    arquivos.
16. Conversas: segurar para gravar. Pede o microfone na primeira vez, grava e envia.
17. Meu Ponto: bater o ponto. Pede a localização na primeira vez. Negar: a tela explica o que fazer e o
    resto do app funciona.
18. Entalhe e barra de gestos: Início, evento, conversa aberta, visualizador de arquivo e um diálogo.
    Nada tocável sob o relógio nem sob a barra de gestos. Repetir com navegação por três botões.
19. Voltar do Android: volta uma tela; fecha diálogo e visualizador; na primeira tela, minimiza o app
    (nunca cai na tela de escolha nem fica preso).
20. Tocar em campos de texto: sem zoom; o teclado não cobre o campo (testar o campo de mensagem da
    conversa).
21. Copiar o link de pagamento e a mensagem de orçamento: colam certo no WhatsApp.
22. Deixar o app parado 10 minutos e voltar: as listas se atualizam.

### História 4 — avisos da equipe

23. Depois do primeiro login: o app explica os avisos e só então pede a permissão. Negar: nada trava.
    Permitir pelos ajustes: o app passa a receber.
24. Com o app fechado, uma cliente manda mensagem: o aviso chega em até 30 segundos a quem atende, e não
    chega a quem não atende.
25. Tocar no aviso: destrava e abre a conversa certa.
26. Sair e entrar com outra conta no mesmo celular: avisos da conta antiga não chegam.
27. iPhone: o número no ícone acompanha os avisos sem ler e zera ao ler. Android: o ponto de notificação.
    Samsung e Xiaomi: conferir a entrega com o app fora da economia de bateria.

### História 5 — avisos do artista

28. Convidar o artista de teste: o aviso chega em até 1 minuto; o toque abre os convites.
29. Mudar o horário do evento e depois remover da escala: chega um aviso para cada.
30. Na tela bloqueada, nenhum aviso mostra valor, CPF, cliente, nome do evento ou endereço.

### História 7 — permissões e privacidade

31. App recém-instalado: nenhuma permissão é pedida até a função ser usada.
32. Com câmera, microfone, localização e avisos negados, percorrer as telas principais: só a função
    negada fica indisponível, com a explicação.
33. "Privacidade" abre sem login na escolha, no menu do Sistema e no "Minha conta" do Portal.
34. "Fale com a Manto" abre um contato que funciona, nos três lugares.

### Exclusão de conta (História 6)

35. Portal > Minha conta > "Excluir minha conta": a tela diz o que se apaga e o que se guarda. Senha
    errada: erro no campo. Senha certa: sai do app e não entra mais, nem pelo navegador.

## C. Roteiro das lojas (Entrega 4)

A lista completa, item a item e com evidência, fica em `checklists/lojas.md`. A ordem:

1. **Antes de tudo**: D-U-N-S, contas de organização, política publicada, contas de demonstração criadas,
   nome e identificador definitivos (`pendencias-do-dono.md`).
2. **Android**: gerar a chave de envio (`keytool`), guardar com o dono, montar o pacote assinado
   (`gradlew bundleRelease`), enviar para a faixa de **teste interno**, convidar a equipe, rodar o roteiro
   B. Preencher "Conteúdo do app": política, anúncios (não), acesso ao app (as duas contas, instruções em
   inglês), público-alvo (18+), classificação, segurança dos dados, exclusão de conta (link web). Promover
   para produção, só Brasil.
3. **iPhone** (no Mac): `npx cap add ios`, copiar o `GoogleService-Info.plist`, ligar "Push Notifications"
   no Xcode, textos de permissão no `Info.plist`, `PrivacyInfo.xcprivacy`, montar, enviar ao TestFlight,
   rodar o roteiro B. No App Store Connect: privacidade do app, classificação etária, capturas (com dados
   inventados, sem personagem licenciado), URL de suporte e de privacidade, notas da revisão (quem usa o
   app, funções nativas, as duas contas, pedido de distribuição não listada). Enviar para revisão como
   público e pedir "não listado" pelo formulário da Apple. Nunca escolher distribuição privada.
4. **Durante a revisão**: o backend não pode cair. Nenhum deploy de backend enquanto houver revisão
   aberta, ou só depois das 19h com sondagem.
5. **Depois de aprovado**: avisar a equipe e os artistas com o link (skill `manto-novidades`), com os três
   cuidados de Android.
