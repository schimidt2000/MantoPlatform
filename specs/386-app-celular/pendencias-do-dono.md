# App de celular (386) — o que só você pode fazer

Atualizado em 12/12/2026. A ordem é a do prazo: o que demora mais vem primeiro. Enquanto isso, o
desenvolvimento do Android anda sozinho; nenhum item abaixo trava a primeira entrega (o app abrindo no
celular de teste), só o item 4.

Fontes e detalhes de cada regra: [pesquisa/](pesquisa/) (o levantamento e a conferência de 12/12/2026).

## Resposta curta às suas perguntas

- **Precisa assinar outro banco de dados?** Não. O app usa o mesmo banco e o mesmo servidor de hoje. O
  serviço de avisos (Firebase, do Google) é gratuito e não guarda dado da Manto. A única assinatura nova
  possível é um ambiente de demonstração para os revisores das lojas (item 5d), se você escolher esse
  caminho.
- **Precisa do Mac?** Para o Android, não. Para o iPhone, sim: só o Mac monta e envia o app da Apple.
- **Um app só com Sistema e Portal?** Sim. É o que a spec descreve.
- **Quanto custa?** Apple US$ 99 por ano. Google US$ 25 uma vez. D-U-N-S e Firebase: grátis.

## 1. Comece hoje (é o que mais demora)

### 1.1 D-U-N-S da empresa

É o número internacional de cadastro da empresa. A Apple e o Google só abrem conta de empresa com ele.

- **Onde**: https://developer.apple.com/enroll/duns-lookup/ (pede login com a Apple Account do item 1.2). A
  ferramenta consulta se a Manto já tem o número e, se não tiver, faz o pedido.
- **Custo**: grátis. Existe uma versão paga "agilizada"; não precisa.
- **Prazo**: a Apple fala em até 5 dias úteis, mais 2 para o dado chegar a ela. A empresa que emite fala em
  até 30 dias. Conte com 30.
- **Antes**: abra o cartão CNPJ na Receita e copie a razão social e o endereço **letra por letra**. Eles vão
  ser repetidos no D-U-N-S, na Apple e no Google, e qualquer diferença trava a verificação. Se o endereço do
  CNPJ estiver desatualizado, corrija antes de pedir.
- Guarde o número de 9 dígitos. Ele serve para as duas lojas.

### 1.2 Apple Account do sócio-administrador

- **Onde**: https://account.apple.com/
- Use um e-mail do domínio da empresa (não Gmail pessoal) e ligue a verificação em duas etapas.
- Quem inscreve a empresa tem de ter poder de assinar por ela.
- **Custo**: grátis. **Prazo**: 10 minutos.

## 2. Me responda aqui no chat

### 2.1 Qual é o seu Mac

No Mac: menu da maçã > Sobre Este Mac. Me diga o **chip** (Apple M1, M2… ou Intel), o **ano** e a **versão
do macOS**.

Por que importa: a ferramenta que a Apple vai exigir a partir de abril de 2027 (Xcode 27) só roda em Mac
com chip da Apple, no macOS Tahoe 26.6 ou mais novo. Mac com Intel monta o app só até abril de 2027; depois
disso seria preciso outro Mac ou montar o app na nuvem da Apple (Xcode Cloud).

### 2.2 Nome e identificador do app

- Nome embaixo do ícone. Sugestão: **Manto**.
- Identificador interno. Sugestão: `br.com.mantoproducoes.app`.

O identificador **não muda nunca mais** depois de registrado nas lojas e no Firebase. Me confirme os dois
antes de criar o projeto do Firebase (item 4).

### 2.3 Decisões que travam a Entrega 3 (o que as lojas exigem)

| # | Decisão | O que eu assumi | Por que é sua |
|---|---|---|---|
| a | Publicar a barra de ícones embaixo (385) | Sobe antes do app ir às lojas | É a base das telas do app; está pronta na branch, sem push |
| b | Excluir conta do artista | Acesso cortado na hora; a Manto conclui a limpeza em até 30 dias e guarda só pagamento de cachê e documento fiscal | O prazo e o que se guarda são obrigação legal: confirme com o contador ou o advogado |
| c | Há artista com menos de 18 anos cadastrado? | Não; o app é declarado para maiores de 18 | Se houver, entra regra de autorização do responsável |
| d | Como o revisor da loja vê o app | Ambiente de demonstração separado, com dados inventados (cerca de US$ 20 a 25 por mês no Render, a confirmar no painel) | A alternativa é uma conta na produção, que mostraria clientes e valores de verdade a um terceiro |
| e | Quem vê o app na loja | Apple: não listado (só instala quem tem o link). Google Play: público, para maiores de 18, só no Brasil | No Google, o nome, o e-mail e o telefone da empresa ficam públicos na página |
| f | Quem responde à revisão das lojas | Você | A Apple e o Google escrevem e às vezes ligam |
| g | O artista se cadastra pelo app? | Não: o app só tem entrar. O cadastro continua pelo link de sempre, que abre fora do app | A spec previa o cadastro dentro do app. A página pública carrega o pixel da Meta, e aberta dentro do app ela alcançaria as funções do celular; para liberar, é preciso uma página de cadastro sem script de terceiros |

**Situação em 17/12 (exclusão e privacidade prontas na branch):**

- **b**: a exclusão já funciona como eu assumi. A lista exata do que sai e do que fica está no `data-model.md`
  §5; as telas dizem "por 5 anos" para nome, CPF, chave Pix e cachês. Falta o contador confirmar o prazo.
- **c**: nenhum artista menor encontrado. Há 5 artistas ativos com data de nascimento deste ano (idade 0
  no sistema): erro de cadastro. Vale corrigir as fichas antes do envio às lojas.
- **Novo**: hoje nada avisa o Superadmin quando chega um pedido de exclusão (dívida 303). Sugiro um aviso no
  sino para o Superadmin ao chegar o pedido e quando o prazo de 30 dias vencer. Me diga se quer.
- **Política**: o rascunho está em `/portal/privacidade` (na branch). Leia e aprove, ou mande ajustes.
- **Raça no cadastro (para o advogado)**: o cadastro público de artista pede a raça como campo obrigatório.
  Pela LGPD, origem racial é dado sensível e pede consentimento específico ou outra base legal. A política já
  diz que a Manto guarda a raça; a App Store também pede que ela apareça no rótulo de privacidade. Decidir com
  o advogado se o campo fica obrigatório, vira opcional ou sai.

### 2.4 Canal do "Fale com a Manto" e da denúncia

A tela de escolha do app tem "Fale com a Manto", com "Enviar e-mail" e "Denunciar um conteúdo ou uma
pessoa". Hoje o endereço é provisório: `contato@mantoproducoes.com.br`. Me diga qual canal vale (e-mail,
WhatsApp ou os dois). É o mesmo contato que vai aparecer na página do app no Google Play. Desde 17/12 o mesmo
"Fale com a Manto" está em "Minha conta" do Sistema e do Portal.

### 2.5 O que a casca pronta espera de você (15/12)

A sessão do Mac fechou a casca do aplicativo e deixou cinco coisas na sua mão:

- **No Terminal do Mac, uma vez**: `sudo xcode-select -s /Applications/Xcode.app/Contents/Developer`. Até
  lá, todo comando do iPhone precisa de um ajuste a mais.
- **Liberar o painel do simulador** para a sessão do Mac, quando ela pedir. Sem isso nenhum toque foi
  provado no iPhone: lá o app só foi compilado e aberto.
- **Capturas de tela do iPhone** (`casca-ios-*.png`): foram tiradas sem o painel liberado, só abrindo o app
  e fotografando a tela. São telas do próprio app, sem dado de ninguém. Diga se ficam no repositório.
- **Arte do ícone** em alta (1024 px ou mais, e o "M" sozinho em fundo transparente para o Android) e a
  marca da tela de escolha. O ícone de hoje é provisório.
- **"Privacidade" no Android**: o navegador do emulador pede o aceite dos termos do Chrome na primeira
  vez, e a sessão do Mac não aceita termos por você. Aceite lá, ou a prova fica para o seu celular.

O APK de teste (`manto-teste-0.1.0-debug.apk`, na pasta `entregas/` do Mac) abre o sistema de produção.
Enquanto a 386 não for publicada, ele se comporta como o navegador: sem a entrada pelo rosto ou digital.
Instale só no seu celular; não repasse o arquivo.

## 3. Ferramentas de Android (no Mac, não no Windows)

### 3.1 Android Studio no Mac

Com o Mac disponível, o aplicativo inteiro (Android e iPhone) é montado nele. O Windows fica com o
servidor, o banco e as telas. Assim não é preciso instalar nada de Android no Windows.

- **O que é**: Android Studio para Mac (arquivo `.dmg`), de https://developer.android.com/studio, cerca de
  1,3 GB; depois de instalado ele baixa mais uns 4 a 6 GB (kit do Android e o celular simulado).
- **Custo**: grátis.
- A sessão do Claude no Mac pede o seu "pode" e guia a instalação (item 6).

### 3.2 Um celular Android de teste

- Android 8 ou mais novo; de preferência 13 ou mais novo, para testar o pedido de permissão de aviso.
- No aparelho: Configurações > Sobre o telefone > toque 7 vezes em "Número da versão"; depois
  Configurações > Opções do desenvolvedor > ligue "Depuração USB".
- Ligue no Mac por um cabo USB **de dados** e aceite o aviso que aparece na tela do celular.
- Sem celular, dá para começar no simulador; biometria, aviso com o app fechado e câmera só se provam no
  aparelho.

## 4. Para os avisos no celular (Entrega 2)

### 4.1 Projeto no Firebase

- **Onde**: https://console.firebase.google.com/ > Criar um projeto.
- **Custo**: grátis (plano Spark, não pede cartão).
- Use uma conta Google **da empresa**. Desligue o Google Analytics na criação.
- Acrescente um segundo proprietário (outra conta sua), para não depender de um login só.
- Registre o app Android com o identificador do item 2.2, deixe o campo SHA-1 em branco e baixe o
  `google-services.json`. Salve numa pasta **fora** do repositório e me diga o caminho.
- Registre o app iOS com o mesmo identificador e baixe o `GoogleService-Info.plist`. Mesma pasta.

### 4.2 Chave do servidor (o código está pronto na branch desde 16/12)

- Firebase > Configurações do projeto > Contas de serviço > "Gerar nova chave privada". Sai um arquivo JSON.
- Guarde no gerenciador de senhas. Não mande por WhatsApp nem e-mail.
- Render > `manto-backend` > Environment > Secret Files > Add Secret File, com o nome **`fcm.json`** e o
  conteúdo do arquivo colado.
- Faça **depois das 19h**, de preferência na mesma noite da publicação: mexer no ambiente reinicia o
  backend (cerca de 1 minuto fora). Sem o arquivo nada quebra: o app só não oferece ligar os avisos.

### 4.3 Chaves de aviso da Apple (só depois do item 5.1)

- **Onde**: https://developer.apple.com/account/resources/authkeys/list > botão (+).
- Crie **duas** chaves "Apple Push Notifications service": uma do ambiente Sandbox (teste) e uma de
  Production. O arquivo `.p8` de cada uma **só baixa uma vez**.
- Anote o Key ID de cada chave e o Team ID (em https://developer.apple.com/account > Membership details).
- Suba as duas no Firebase: Configurações do projeto > Cloud Messaging > app Apple.
- Guarde os `.p8` no gerenciador de senhas.

## 5. Contas das lojas (dependem do D-U-N-S)

### 5.1 Apple Developer Program, como organização

- **Onde**: https://developer.apple.com/programs/enroll/
- **Custo**: US$ 99 por ano, no cartão de crédito internacional; o valor em reais aparece na tela.
- **Prazo**: a Apple não promete; de alguns dias a poucas semanas. Pode ligar ou pedir documento.
- **Antes**: D-U-N-S já emitido; Apple Account do item 1.2; site e e-mail no domínio da empresa.
- Depois de aprovado: App Store Connect > Negócios > aceite o contrato de apps **gratuitos**. Não inicie o
  de apps pagos.
- **Cuidado**: nunca escolha "distribuição privada" (custom app). App aprovado como privado não vira não
  listado depois; teria de registrar tudo de novo.

### 5.2 Google Play Console, como organização

- **Onde**: https://play.google.com/console/signup
- **Custo**: US$ 25, uma vez só, no cartão (pré-pago não é aceito).
- **Prazo**: cadastro em 1 hora; a verificação dos documentos leva alguns dias.
- **Antes**: D-U-N-S; conta Google da empresa; documento com foto do sócio; documento oficial da empresa;
  o site da empresa verificado em https://search.google.com/search-console (pede acesso ao DNS do domínio);
  um e-mail e um telefone da empresa que possam ficar públicos.
- Conta de organização não passa pelo teste obrigatório de 12 pessoas por 14 dias, que vale para conta de
  pessoa física. É mais um motivo para abrir como empresa.

## 6. O Mac (já pode começar)

O Mac monta o aplicativo inteiro, Android e iPhone. O servidor, o banco e as telas continuam no Windows e
no Render. Você faz quatro coisas; o resto a sessão do Claude no Mac conduz.

1. **Sobre Este Mac** (menu da maçã). Se aparecer "Chip: Apple M…", siga. Se aparecer "Processador: Intel",
   me avise antes de instalar qualquer coisa: o plano muda (item 2.1).
2. **Atualize o macOS** (Ajustes do Sistema > Geral > Atualização de Software) e **instale o Xcode** pela
   App Store do Mac. Abra o Xcode uma vez, aceite a licença e deixe instalar os componentes de iOS. De 1 a
   3 horas, quase tudo download: comece por aqui.
3. **Instale o aplicativo Claude** para Mac (o mesmo do Windows, em https://claude.com/download) e entre com
   a sua conta.
4. No Claude do Mac, aba Code: crie uma pasta vazia (por exemplo `Manto`, em Documentos), abra uma sessão
   nela e cole esta mensagem:

   > Você está no Mac do dono da Manto. Clone o repositório `schimidt2000/MantoPlatform` do GitHub nesta
   > pasta, mude para a branch `386-app-celular`, leia `specs/386-app-celular/mac.md` e siga o roteiro a
   > partir do Passo 0. Se faltar alguma ferramenta (git, acesso ao GitHub, Node, Android Studio), diga o
   > que é, de onde vem e o tamanho, e me guie passo a passo.

A sessão do Mac vai pedir, uma de cada vez: o login no GitHub (você confirma no navegador), o Node 24 e o
Android Studio (item 3.1). Ela começa por um protótipo que prova, no simulador, as quatro suposições
técnicas em que o plano se apoia, e me devolve o resultado pelo repositório.

Mais adiante, quando a conta de desenvolvedor da Apple existir (item 5.1):

- Xcode > Settings > Accounts: entre com a Apple Account da conta de desenvolvedor.
- iPhone de teste (iOS 16 ou mais novo) ligado por cabo: toque em "Confiar" e ligue Ajustes > Privacidade e
  Segurança > Modo de Desenvolvedor.

**Não copie para o Mac** o `.env`, o `.local-db-url` nem os arquivos de token da raiz. A sessão do Mac só
monta o aplicativo.

## 7. Na reta final (Entregas 3 e 4)

- **Política de privacidade do app**: eu escrevo a partir do que o app coleta de verdade; você aprova. O
  ideal é o advogado olhar, junto com o parecer que já está pendente: ela precisa citar a localização na
  batida do ponto, a biometria que não sai do aparelho, os avisos, o envio de dados a servidores fora do
  país (Apple e Google) e o prazo de guarda.
- **Encarregado de dados (LGPD)**: nome e contato publicados no site. Veja com o advogado quem pode ser;
  o sócio acumulando a função pode ser visto como conflito de interesse.
- **Documento do ECA Digital**: uma ou duas páginas explicando por que o app, fechado à equipe e a artistas
  adultos aprovados, não é de acesso provável por crianças. Eu redijo, você guarda.
- **Chaves para guardar no gerenciador de senhas**: a chave de envio do Android (eu gero, a guarda é sua,
  com cópia fora deste computador), os dois `.p8` da Apple e o JSON do Firebase. Perder a chave do Android
  complica toda atualização futura.
- **Formulários das lojas**: na véspera do envio, preenchemos juntos a classificação etária, a declaração
  de privacidade e o acesso do revisor. Uma a duas horas.
- **Instalação pela equipe e pelos artistas**: quando o app sair, vai um aviso com o link e três cuidados
  de Android (aceitar os avisos; em Samsung e Xiaomi, liberar o app da economia de bateria).

## O que não precisa fazer

- Assinar outro banco de dados.
- Registrar o programa no INPI: as lojas não pedem.
- Ter Mac para o Android.
- Ter celular Android no dia de abrir a conta do Google (isso é só para conta de pessoa física).

## Um aviso fora do app

A conferência das regras do Brasil apontou que o ponto eletrônico por programa próprio tem exigências da
Portaria 671 (atestado técnico assinado com certificado de pessoa física, arquivos assinados com o
certificado da empresa, guarda que não se altera). Isso **já vale hoje** para o ponto no navegador e não
muda com o app. Não trava a publicação, mas vale levar ao contador. Detalhe em
[pesquisa/conferir_brasil.md](pesquisa/conferir_brasil.md).
