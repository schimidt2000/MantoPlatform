# Aplicativo de celular — regras de negócio

> Nota do domínio, criada pela feature 386 (Entrega 1, 15/12/2026). Fluxos, invariantes e armadilhas.
> Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md) §2.10.4, §3.13.8 e §4.3; telas:
> [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md) seção E; por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md), entrada 386. Passo a passo de máquina:
> `specs/386-app-celular/quickstart.md` e `DEVELOPMENT.md`, "Publicar o app".
>
> **Situação**: as Entregas 1 e 2 (avisos no celular) estão prontas na branch `386-app-celular`, sem
> publicação. As Entregas 3 (o que as lojas exigem) e 4 (envio às lojas) acrescentam seções aqui.

**Onde mora.** Servidor: `app/app_celular/` (`aparelho_ops.py`, `sessao.py`, `constantes.py`) e
`app/api/app_celular_write.py`. SPAs: `frontend/packages/nativo` (`@manto/nativo`), ligado nos
`main.tsx` do interno e do Portal por `ligarApp()` e pelo componente `PortaoDoApp`. Casca:
`mobile/` (Capacitor 9, Android e iPhone), montada pela sessão do Mac.

## Fluxos

1. **Abrir o app.** A casca mostra "Onde você quer entrar?" (Sistema ou Portal), guarda a
   escolha (`manto.lado`) e navega para o site de produção. Nas aberturas seguintes vai direto ao
   último lado. Sem internet, ou se o servidor não responde em 5 segundos, mostra o recado com
   "Tentar novamente" e não navega.
2. **Entrar com senha.** O login do lado escolhido manda `aparelho` no mesmo pedido
   (`instalacao_id`, `plataforma`, `nome`, `versao_casca`). O servidor cria a linha de
   `app_aparelhos` e abre a sessão presa a ela. Uma instalação tem uma conta por vez: login novo na
   mesma instalação revoga a linha anterior, de quem for.
3. **Ligar a entrada pelo rosto ou digital.** Depois do login o app oferece uma vez ("Ligar" ou
   "Agora não"). Ligar grava no cofre do aparelho uma chave de 32 bytes, atrás da biometria, e manda
   ao servidor o primeiro segredo derivado dela. O servidor só aceita se a senha foi digitada nos
   últimos 10 minutos. Também se liga e desliga depois, pelo interruptor no menu do Sistema e em
   "Minha conta" do Portal.
4. **Entrar direto.** Ao abrir com a entrada ligada, a tela de destravar pede o rosto ou a digital
   uma vez, lê a chave e troca o segredo por uma sessão (`POST /api/app/entrar`), já entregando o
   próximo segredo. Se a biometria falha, se a chave sumiu ou se o servidor recusa, a pessoa entra
   com a senha.
5. **Trocar de lado ou de conta.** "Sair" encerra a sessão no servidor, revoga o aparelho, apaga a
   chave, o lado e o identificador dos avisos, e volta para a tela de escolha.
6. **Usar como aplicativo.** Link para tela do sistema abre na mesma janela; a vitrine pública e todo
   endereço de fora abrem fora do app; arquivo é entregue pela folha de compartilhar do aparelho;
   copiar usa a área de transferência do aparelho; o voltar do Android volta uma tela ou minimiza.
7. **Ligar os avisos (Entrega 2).** Depois do login, logo após a oferta da entrada direta, o app explica para
   que servem os avisos e oferece "Ligar" ou "Agora não", uma vez por conta neste celular, só a quem recebe
   algum (Conversas, jornada vigente ou artista). Depois, a equipe liga nos mesmos lugares do navegador
   ("Avisos no celular" das Conversas e os lembretes do ponto); o artista, em "Minha conta" do Portal. O toque pede a
   permissão do celular, e o app registra o identificador do aparelho
   (`PUT /api/app/aparelhos/atual/avisos`). A cada abertura o app renova o identificador, no máximo a
   cada seis horas, e depois limpa os avisos entregues. Desligar não encerra a sessão; o servidor esquece
   o identificador e o celular também o apaga.
8. **Receber e tocar.** O mesmo aviso que vai ao navegador da equipe vai ao app, no mesmo público. O
   artista recebe quatro: "Novo convite", "Convite esperando resposta", "Evento alterado" e "Escala
   atualizada", disparados junto dos e-mails de hoje. O toque abre a tela do aviso, depois da
   conferência do aparelho.

## Invariantes

- **Sessão do app é presa ao aparelho.** Toda requisição de uma sessão com aparelho confere a linha
  (`conferir_requisicao`). Linha revogada, dono desativado ou artista bloqueado: a sessão é encerrada e
  a requisição segue sem ninguém logado.
  Erro de banco nessa conferência responde 503 e não encerra nada.
- **O servidor nunca guarda o segredo**, só o SHA-256. O app nunca guarda o segredo: guarda a chave no
  cofre e os sais em `Preferences`. Segredo só viaja no corpo do pedido.
- **Segredo usado é segredo trocado.** Cada entrada entrega o próximo. Reapresentar um segredo já
  trocado é tratado como cópia e revoga o aparelho (`reuso`).
- **Toda recusa de `POST /api/app/entrar` responde igual** (401 com o mesmo texto): segredo errado,
  vencido, revogado ou de conta desativada. 429 não apaga nada no aparelho.
- **Doze horas.** Com a entrada direta ligada, a sessão vale 12 horas sem nova conferência; depois o
  servidor responde 401 e o app pede o rosto de novo. O segredo vale 90 dias sem uso.
- **Quem revoga o quê.** Trocar a própria senha tira o app dos outros celulares e mantém o que está em
  uso. Senha redefinida por outra pessoa e desativação tiram de todos. Reativar não devolve.
- **Os lados não se misturam.** Segredo de artista não abre o Sistema e o de equipe não abre o
  Portal. `GET /api/app/aparelhos/atual` responde para o dono da sessão, seja qual for o lado.
- **Nada do app abre sem o servidor confirmar um "Sair" pendente.** "Sair" sem internet grava
  `manto.sair_pendente`; a abertura seguinte conclui o encerramento antes de mostrar qualquer tela, e
  sem rede mostra "Sem conexão".
- **Script de terceiros não roda dentro do app.** A vitrine (`/catalogo`, `/f`, `/cadastro`, `/nfc`,
  `/privacidade`, `/avaliar`) sai por `abrirFora`, e o pixel não carrega quando o User-Agent traz
  `MantoApp/`.
- **O navegador não muda.** Fora do app, `noApp()` é falso e nada do pacote age: sem oferta, sem
  destravar, `window.open` e `target="_blank"` intactos, zoom dos campos liberado.
- **Um celular, uma conta nos avisos.** O identificador é do aparelho: gravá-lo tira de qualquer outra
  linha, e sair, trocar de conta, senha nova ou desativação o apagam junto com o aparelho.
- **Aviso não chega em dobro.** Quem tem o app com avisos num sistema não recebe pelo navegador de
  celular do mesmo sistema. O computador continua recebendo.
- **Aviso do artista é neutro.** Sem valor, CPF, cliente, nome do evento, personagem nem endereço; só
  vai ao app, nunca ao navegador nem à equipe; artista bloqueado não recebe. Falha no aviso nunca
  impede o e-mail, e o aviso sai mesmo sem e-mail cadastrado.
- **Fora da produção nada sai.** A trava `WEB_PUSH_SUPPRESS` vale para os dois canais; sem o arquivo
  `fcm.json` no servidor, o canal do app fica desligado e as telas não oferecem ligar.

## Armadilhas

- **Casca antiga com tela nova.** Quem não atualizou o app carrega as SPAs de hoje. Toda chamada a
  função do aparelho passa por `temPlugin()`; função ausente some da tela ou cai no navegador.
- **Android, primeira chamada nativa de uma página.** No Capacitor 9.2.0 a resposta pode se perder
  sem erro. A casca aquece a ponte e `@manto/nativo` dá prazo de 2,5 s às leituras, com uma
  repetição. Ao subir o Capacitor, repetir a medida (`prototipo.md`, Passo 2).
- **Cookie em disco.** No Android o WebView grava cookie com atraso. A casca expõe `MantoCookies.flush()`
  e as SPAs chamam depois de login, saída e entrada pelo segredo.
- **Rosto ou digital nova** invalida a chave (`BIOMETRY_CURRENT_SET`): a pessoa entra com a senha e
  liga de novo. É de propósito.
- **Imprimir não existe no app.** As fichas de figurino trocam o botão por "Para imprimir as fichas,
  use o computador."
- **Tema da tela e tema do aparelho são coisas diferentes.** Os ícones das barras do sistema seguem o
  tema da tela (`barras.ts`), senão ficam escuros sobre fundo escuro.
- **O dublê não é o app.** `localStorage["manto.dubla_app"]` liga as telas do app no navegador de
  desenvolvimento, sem segurança nenhuma. Com dois Vites no mesmo host o cookie é um só: entrar num
  lado derruba o outro.
- **iPhone e o identificador da Apple.** O plugin de avisos entrega o identificador da Apple; sem o
  Firebase Messaging no `AppDelegate` da casca trocando-o pelo do FCM (e
  `FirebaseAppDelegateProxyEnabled = false` no `Info.plist`), o primeiro envio é recusado e o
  servidor apaga o registro, sem erro na tela.
- **App aberto.** A casca pede ao plugin que mostre o aviso também com o app na frente
  (`presentationOptions`: `badge`, `sound`, `banner`, `list`; no plugin 9.0.2 do iPhone, `alert` não existe e
  o aviso não apareceria). Provado no Android em 17/12; no iPhone, não: dívida 302. Sem o canal `avisos`,
  o Android usa o canal reserva do FCM, que toca mas não aparece por cima da tela: a página cria o canal
  antes de cada registro.
- **No iPhone, limpar os avisos entregues exige um registro antes, no mesmo processo.** O plugin recusa a
  limpeza até o `register()` responder (com sucesso ou falha). Por isso `renovarAvisos` registra primeiro e
  limpa depois; com os avisos desligados na conta, a limpeza não acontece no iPhone.
- **O identificador do Firebase só nasce quando a pessoa liga os avisos** (inicialização automática
  desligada na casca). No Android, desligar ou sair apaga o token e desliga de novo; no iPhone, depois do
  primeiro registro a inicialização automática fica ligada até o app ser apagado (o plugin 9.0.2 não deixa
  a casca desfazer). O servidor não guarda o token de quem desligou, nos dois sistemas.
- **Dois defeitos antigos corrigidos de passagem**, porque um segredo de 90 dias os tornaria graves:
  o artista agora informa a senha atual para trocar a senha, e `/portal/photo` respeita o bloqueio do
  artista.
