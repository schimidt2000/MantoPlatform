# Feature 386 — A Manto vira aplicativo de celular: Sistema e Portal num app só, na App Store e no Google Play

**Branch**: `386-app-celular` (da `main`, worktree `C:\tmp\mp386`) · **Created**: 2026-12-12 ·
**Status**: Rascunho · **Migration**: `f386a1b2c3d4` — tabelas novas (aditiva; o `down_revision` se confere
de novo no merge, porque a 371 e a 380 têm migration em branch) · **Nível**: 1 (feature) — constituição,
Princípio VI

**Input**: pedido do dono (12/12/2026): "Eu quero começar a fazer o aplicativo ser utilizado via aplicativo
mesmo, iOS e Play Store. […] a gente consegue trocar mensagens por lá, mandar notificações de forma mais
adequada. […] para não ter que postar 2 aplicativos, eu postaria um só, que seria o portal e o app no mesmo.
[…] quando eu abrir o app, aí você muda se você quer entrar no portal ou se você quer entrar no sistema
normal. E aí salva o seu último login, aí você já entra direto após ler o Face ID da vida […] se porventura
você quiser trocar, você pode fazer tipo um logout e aí trocar do app pro portal. […] super importante
conferir as coisas que não deixariam esse app ser publicado. […] basicamente um clone do que já funciona no
sistema hoje, mas porém modelado para o celular. […] Se o caminho mais fácil for já executar pro Android,
porque você já está conectado no Windows, aí você pode seguir, tá liberado para desenvolver."

## O pedido, nas palavras do dono *(obrigatório)*

Hoje a equipe usa o sistema no celular pelo "adicionar à Tela de Início" do navegador, e o artista abre o
Portal pelo navegador. Funciona, mas tem três faltas que o dono quer resolver com um aplicativo de verdade:

1. **Entrar é lento.** A equipe digita e-mail e senha de novo sempre que a sessão cai (hoje ela cai 31 dias
   depois do login, sem renovar), e não existe "entrar com o rosto ou a digital".
2. **O aviso não chega direito.** O aviso no celular (feature 332) só existe para quem instalou o sistema
   pela Tela de Início e só para a equipe; o artista não recebe aviso nenhum, só e-mail.
3. **Não está nas lojas.** Não há como dizer "baixa o app da Manto".

O que o dono pediu:

- **Um aplicativo só**, nas duas lojas, que abre o **Sistema** (equipe) ou o **Portal** (artista).
- Ao abrir pela primeira vez, a pessoa **escolhe o lado** e entra com a senha. O app **lembra o último
  lado** e, dali em diante, **destrava pelo rosto ou pela digital e entra direto**.
- Para trocar de lado, a pessoa **sai** e escolhe de novo.
- **Notificação de verdade** no celular, para a equipe e para o artista.
- As telas são **as que já existem**, ajustadas para parecer aplicativo.
- **Nada que reprove nas lojas.** O dono nunca publicou um aplicativo e quer a lista exata do que precisa
  fazer.
- **Android primeiro**, porque a máquina de desenvolvimento é Windows; o iPhone vem em seguida, no Mac.

O que a pesquisa das regras das lojas mostrou (12/12/2026, `research.md`): o aplicativo é publicável, mas do
jeito mais simples (um site dentro de uma casca) ele bate em nove motivos de reprovação. Eles viram
requisito desta feature:

| # | O que reprova | De quem é a regra | O que a feature faz |
|---|---|---|---|
| 1 | "É só um site embrulhado" | Apple 4.2; Google "funcionalidade mínima" | A casca tem função própria: escolha do lado, destravar pela biometria, aviso nativo, câmera, arquivos, tela sem internet |
| 2 | Aplicativo de uma empresa só, enviado como público | Apple 3.2 | Distribuição **não listada** na Apple (só entra quem tem o link) |
| 3 | O revisor não consegue entrar | Apple 2.1; Google "Acesso ao app" | Duas contas de demonstração permanentes, com dados fictícios |
| 4 | Cria conta e não deixa excluir | Apple 5.1.1(v); Google "exclusão de conta" | "Excluir minha conta" no Portal, pedido de exclusão no Sistema e página pública de pedido |
| 5 | Política de privacidade que não cobre o aplicativo, ou sem link dentro dele | Apple 5.1.1(i); Google | Política nova cobrindo artista, equipe, localização do ponto e avisos, com link na primeira tela |
| 6 | Pede permissão sem dizer para quê, ou obriga a aceitar | Apple 5.1.1(ii), 5.1.2(i), 4.5.4 | Cada permissão só é pedida na hora do uso, com o motivo; o app funciona com aviso e localização negados |
| 7 | Página da loja com cara de app infantil ou com personagem licenciado | Google "Famílias"; Apple 2.3 e 5.2.1 | Declarado para maiores de 18 anos; ícone e capturas de ferramenta de trabalho, com dados fictícios |
| 8 | Entrar, criar conta ou recuperar a senha joga a pessoa para o navegador de fora | Apple 4 (FAQ de exclusão de conta) | Login, primeiro acesso, recuperar senha e cadastro de artista abrem dentro do app |
| 9 | Não há como falar com a empresa de dentro do app | Apple 1.5 | "Fale com a Manto" na tela de escolha e nos dois lados |

## Cenários e Verificação *(obrigatório)*

As histórias estão agrupadas em quatro entregas. Cada entrega pode ser publicada sozinha; a ordem é a do
pedido (Android primeiro) e a do que depende de cadastro do dono (lojas por último).

| Entrega | O que sai | Depende do dono |
|---|---|---|
| 1 — O app abre e entra | Histórias 1, 2 e 3, instalado pelo cabo no celular Android de teste | Abrir a sessão no Mac, autorizar lá a instalação das ferramentas e separar um celular de teste |
| 2 — Avisos no celular | Histórias 4 e 5 | Criar o projeto de avisos (gratuito) |
| 3 — O que as lojas exigem | Histórias 6, 7 e 8 | Aprovar a política, a regra de exclusão e o ambiente de demonstração |
| 4 — iPhone e publicação | História 9 | D-U-N-S, contas de desenvolvedor, Mac |

### História 1 — Abrir o app e escolher Sistema ou Portal (Prioridade: P1)

A Lucimara instala o aplicativo. Na primeira vez ela vê a marca da Manto e dois botões: **Sistema** e
**Portal**. Toca em Sistema, digita o e-mail e a senha e está no Início, com a barra de ícones embaixo. O
Raul, artista, instala o mesmo aplicativo, toca em Portal e entra com CPF e senha. Na próxima vez que cada
um abrir o app, ele já vai para o lado certo.

**Por que esta prioridade**: é o aplicativo. Sem a tela de escolha não há "um app só".

**Verificação**: conferência de tela da casca em 390×844 (Browser pane) e roteiro de aparelho Android
(`quickstart.md`, passos 1 a 4). O lado escolhido não toca o servidor: não tem cenário no `verify_386.py`.

**Cenários de aceite**:

1. **Dado** o app recém-instalado, **Quando** a pessoa abre, **Então** vê a tela de escolha com "Sistema" e
   "Portal", o link "Privacidade" e nenhum pedido de permissão.
2. **Dado** a tela de escolha, **Quando** a pessoa toca em "Sistema", **Então** vê o login da equipe; em
   "Portal", o login do artista. Em nenhum dos dois aparece barra de endereço.
3. **Dado** que a pessoa entrou no Portal e fechou o app, **Quando** abre de novo, **Então** o app vai direto
   para o Portal, sem passar pela tela de escolha.
4. **Dado** a pessoa dentro de um lado, **Quando** toca em "Sair", **Então** a sessão termina e o app volta
   à tela de escolha, onde ela pode entrar no outro lado.
5. **Dado** a pessoa na tela de login de um lado, **Quando** quer o outro, **Então** há um caminho de volta
   à tela de escolha sem precisar entrar.

---

### História 2 — Entrar direto pelo rosto ou pela digital (Prioridade: P1)

Depois do primeiro login com senha, o app pergunta à Lucimara se quer entrar com o rosto ou a digital nas
próximas vezes. Ela aceita. No dia seguinte abre o app, o celular confere o rosto e ela está no Início, sem
digitar nada. Isso vale por semanas, enquanto ela usar o app. Se ela trocar a senha, perder o acesso ou
sair, aquele celular volta a pedir a senha.

**Por que esta prioridade**: é o "já entra direto após ler o Face ID" do pedido, e é uma das funções que
separam o aplicativo de um site embrulhado.

**Verificação**: cenários 1 a 8 do `verify_386.py` (o lado do servidor: a entrada sem senha, a validade e
tudo que a cancela) e roteiro de aparelho (`quickstart.md`, passos 5 a 9: o rosto e a digital só existem
no celular).

**Cenários de aceite**:

1. **Dado** o primeiro login com senha no app, **Quando** ele termina, **Então** o app oferece "Entrar com
   o rosto ou a digital nas próximas vezes"; a pessoa pode recusar e seguir usando a senha.
2. **Dado** que a pessoa aceitou, **Quando** abre o app de novo, **Então** o celular pede o rosto ou a
   digital e, conferido, ela entra no último lado sem digitar a senha.
3. **Dado** a biometria recusada três vezes ou cancelada, **Quando** a pessoa desiste, **Então** o app
   oferece entrar com a senha. A biometria nunca é o único caminho.
4. **Dado** um celular sem rosto nem digital cadastrados, **Quando** a pessoa entra com a senha, **Então**
   o app não oferece a entrada direta: ela segue logada como em qualquer login, e a senha volta a ser
   pedida quando a sessão vence. O segredo fica num cofre que só o rosto ou a digital abrem.
5. **Dado** a entrada direta ligada, **Quando** a pessoa fica 90 dias sem abrir o app, **Então** o app pede
   a senha de novo. Cada uso renova o prazo.
6. **Dado** a entrada direta ligada em dois celulares, **Quando** a pessoa toca em "Sair" em um, **Então**
   só aquele volta a pedir a senha.
7. **Dado** a entrada direta ligada, **Quando** a senha da pessoa é trocada ou redefinida, o usuário é
   desativado ou perde o acesso, ou a conta do artista é excluída, **Então** todos os celulares dela voltam
   a pedir a senha na próxima abertura.
8. **Dado** alguém com o celular de outra pessoa destravado, **Quando** tenta entrar no lado em que ela não
   tem conta, **Então** não entra: a entrada direta vale só para a conta e o lado em que foi ligada.

---

### História 3 — O app se comporta como aplicativo (Prioridade: P1)

A Gabi está sem sinal no elevador e abre o app: em vez de uma página em branco, vê "Sem conexão" e um botão
"Tentar novamente". Ela toca no endereço de um evento e o mapa abre no aplicativo de mapas; volta e está no
mesmo evento. Insere a foto de um comprovante pela câmera. Baixa o PDF de um orçamento e ele abre no
celular. No Android, o botão de voltar do aparelho volta uma tela, não fecha o app.

**Por que esta prioridade**: é o que a Apple e o Google olham primeiro, e é o que hoje quebraria dentro de
um aplicativo: avisos, anexos pela câmera, baixar arquivo, links que "abrem outra aba", área do entalhe.

**Verificação**: roteiro de aparelho (`quickstart.md`, passos 10 a 22) e conferência das telas tocadas em
390×844. Os ajustes de tela têm conferência no Browser pane; o que depende do aparelho só se prova nele.

**Cenários de aceite**:

1. **Dado** o celular sem internet, **Quando** a pessoa abre o app ou navega, **Então** vê a tela "Sem
   conexão" com "Tentar novamente", nunca uma página em branco nem o erro do navegador; quando a internet
   volta, o botão leva de volta ao ponto em que estava. Queda de rede não desloga.
2. **Dado** um link para fora (WhatsApp, mapa, Drive, Instagram, recibo), **Quando** a pessoa toca,
   **Então** ele abre no aplicativo ou no navegador do aparelho, e o app da Manto continua na tela em que
   estava.
3. **Dado** um link para outra tela do próprio sistema que hoje abre "em outra aba" (ficha de figurino,
   gastos recorrentes, catálogo), **Quando** a pessoa toca no app, **Então** a tela abre dentro do app, com
   a sessão.
4. **Dado** um arquivo para baixar (PDF do orçamento, o "Baixar" do visualizador), **Quando** a pessoa
   toca, **Então** o arquivo abre ou vai para o compartilhar do aparelho.
5. **Dado** um campo de arquivo, **Quando** a pessoa toca em "Escolher arquivo", **Então** pode tirar foto,
   escolher da galeria ou dos arquivos; a permissão da câmera é pedida nessa hora, com o motivo.
6. **Dado** a tela de Conversas, **Quando** a pessoa segura para gravar áudio, **Então** o app pede o
   microfone na primeira vez, com o motivo, e grava.
7. **Dado** o Meu Ponto, **Quando** a pessoa bate o ponto, **Então** o app pede a localização na primeira
   vez, com o motivo; se ela negar, o ponto explica o que fazer e o resto do app segue funcionando.
8. **Dado** um iPhone com entalhe ou um Android com barra de gestos, **Quando** qualquer tela abre,
   **Então** nenhum botão fica sob o relógio, o entalhe ou a barra de gestos, inclusive nas telas cheias
   (visualizador de arquivo, diálogos, conversa aberta).
9. **Dado** o Android, **Quando** a pessoa aperta o voltar do aparelho, **Então** o app volta uma tela; na
   primeira tela, sai do app.
10. **Dado** qualquer campo, **Quando** a pessoa toca para digitar, **Então** a tela não dá zoom sozinha e
    o teclado não cobre o campo.
11. **Dado** o app aberto de novo depois de um tempo parado, **Quando** ele volta para a frente, **Então**
    as listas se atualizam sem a pessoa precisar fechar e abrir.

---

### História 4 — A equipe recebe no app os avisos que hoje chegam pelo navegador (Prioridade: P2)

A Maria Gabriella atende as Conversas. Com o app, a mensagem nova de uma cliente toca no celular dela mesmo
com o app fechado; ela toca no aviso e cai na conversa. Quem tem jornada recebe o lembrete do ponto. O ícone
do app mostra quantos avisos estão sem ler. Quem prefere o navegador continua recebendo como hoje.

**Por que esta prioridade**: é o segundo motivo do pedido ("mandar notificações de forma mais adequada") e
o que faz o CRM servir no celular. Vem depois da entrada porque depende de o app existir.

**Verificação**: cenários 9 a 12 do `verify_386.py` (registro do aparelho, público de cada aviso, o envio
com remetente de mentira e a trava fora da produção) e roteiro de aparelho (`quickstart.md`, passos 23 a
27).

**Cenários de aceite**:

1. **Dado** o primeiro login no app, **Quando** a pessoa chega à tela inicial, **Então** o app explica para
   que servem os avisos e só então pede a permissão. Recusar não impede nada.
2. **Dado** a permissão concedida, **Quando** acontece um fato que hoje gera aviso no navegador (mensagem
   nova da cliente, espera de 15 minutos, transferência de conversa, lembrete do orçamento, lembrete do
   ponto, pedido de ajuste de ponto), **Então** o aviso chega ao celular, com o app aberto, em segundo plano
   ou fechado.
3. **Dado** um aviso na tela do celular, **Quando** a pessoa toca, **Então** o app abre (passando pela
   biometria, se ligada) e vai para a tela daquele aviso.
4. **Dado** quem não atende as Conversas, **Quando** chega mensagem de cliente, **Então** essa pessoa não
   recebe o aviso: o público de cada aviso é o mesmo de hoje (decisão de 07/12/2026).
5. **Dado** a pessoa que saiu do app ou entrou com outra conta no mesmo celular, **Quando** um aviso da
   conta antiga é emitido, **Então** ele não chega àquele celular.
6. **Dado** avisos sem ler, **Quando** a pessoa olha o ícone do app, **Então** vê a contagem; ao ler, ela
   zera.
7. **Dado** o banco de desenvolvimento (cópia da produção), **Quando** um aviso é emitido, **Então** nada é
   enviado a aparelho de verdade.

---

### História 5 — O artista recebe aviso de convite, de alteração e de remoção (Prioridade: P2)

O Raul é convidado para um evento. Hoje ele só sabe se abrir o e-mail. Com o app, o celular toca: "Você tem
um novo convite". Ele toca, o Portal abre no convite e ele responde. Se o evento mudar de horário ou ele for
removido da escala, o celular avisa também. O e-mail continua saindo como hoje.

**Por que esta prioridade**: o artista não tem aviso nenhum hoje, e a resposta rápida ao convite é o que
mais economiza tempo do Casting.

**Verificação**: cenários 13 e 14 do `verify_386.py` (o aviso nasce para os aparelhos do artista certo, e o
texto não leva valor) e roteiro de aparelho (`quickstart.md`, passos 28 a 30).

**Cenários de aceite**:

1. **Dado** um artista com o app e a permissão de aviso, **Quando** o Casting o convida, **Então** o celular
   mostra um aviso de convite novo, e o toque abre o convite no Portal.
2. **Dado** o mesmo artista escalado, **Quando** o evento muda de data, horário ou local, ou ele é removido
   da escala, **Então** o celular avisa.
3. **Dado** qualquer aviso ao artista, **Quando** aparece na tela bloqueada, **Então** não mostra valor de
   cachê, CPF nem dado de cliente.
4. **Dado** um artista sem o app, **Quando** é convidado, **Então** recebe o e-mail de hoje, sem mudança.

---

### História 6 — Excluir a conta dentro do app (Prioridade: P2)

O Raul decide não trabalhar mais com a Manto. No Portal, em "Minha conta", ele toca em "Excluir minha
conta", lê o que será apagado e o que a lei manda guardar, confirma com a senha e pronto: sai do app e não
entra mais. A equipe da Manto conclui a exclusão dos dados dentro do prazo informado. Um funcionário que
queira o mesmo encontra "Solicitar exclusão da minha conta" no Sistema. Quem já desinstalou o app faz o
pedido por uma página pública.

**Por que esta prioridade**: sem isso a Apple e o Google reprovam (o Portal cria conta). Não é P1 porque não
impede o app de funcionar no celular da equipe enquanto as contas das lojas não saem.

**Verificação**: cenários 15 a 19 do `verify_386.py` e conferência das telas em viewport de celular.

**Cenários de aceite**:

1. **Dado** o artista logado no Portal, **Quando** abre "Minha conta", **Então** vê "Excluir minha conta",
   sem precisar procurar.
2. **Dado** a tela de exclusão, **Quando** o artista lê, **Então** ela diz o que é apagado, o que fica
   guardado por obrigação legal (registros de pagamento de cachê e documentos fiscais), por quanto tempo, e
   em quantos dias a exclusão é concluída.
3. **Dado** a confirmação com a senha certa, **Quando** o artista confirma, **Então** o acesso é bloqueado
   na hora, todos os celulares dele saem, os avisos param, e o pedido fica registrado para a equipe
   concluir. Com a senha errada nada acontece e o campo aponta o erro.
4. **Dado** um pedido registrado, **Quando** o Superadmin abre a lista de pedidos, **Então** vê quem pediu,
   quando, e o prazo; ao concluir, os dados pessoais do artista são apagados ou tornados anônimos e os
   registros que a lei manda guardar ficam sem identificar a pessoa além do exigido.
5. **Dado** um funcionário logado no Sistema, **Quando** toca em "Solicitar exclusão da minha conta",
   **Então** o pedido vai para o Superadmin; o acesso dele não é cortado na hora (a conta é da empresa).
6. **Dado** alguém sem o app, **Quando** abre a página pública de exclusão, **Então** consegue pedir a
   exclusão informando o CPF ou o e-mail da conta; a página não confirma se a conta existe.

---

### História 7 — Privacidade e permissões como as lojas pedem (Prioridade: P2)

Quem abre o app pela primeira vez encontra o link "Privacidade" já na tela de escolha, antes de entrar. A
política fala do aplicativo: o que guarda do artista e da equipe, a localização na batida do ponto, a
câmera, o microfone, os avisos, por quanto tempo guarda e como pedir a exclusão. Cada permissão do celular
só é pedida quando a pessoa usa a função, com uma frase que diz para quê.

**Por que esta prioridade**: reprova se faltar, mas não muda o uso do dia a dia.

**Verificação**: conferência de tela (link na tela de escolha, no menu do Sistema e no "Minha conta" do
Portal; a página abre sem login, em celular) e roteiro de aparelho (`quickstart.md`, passos 31 a 34: cada
permissão aparece só na hora do uso). O `verify_386.py` cobre o endereço público no cenário 20.

**Cenários de aceite**:

1. **Dado** a tela de escolha, o menu do Sistema e o "Minha conta" do Portal, **Quando** a pessoa procura
   "Privacidade", **Então** encontra o link, e ele abre a política sem pedir login.
2. **Dado** a política, **Quando** a pessoa lê, **Então** ela cobre o aplicativo, o artista, a equipe, a
   localização do ponto, a câmera, o microfone, os arquivos, os avisos, a guarda e a exclusão, e traz um
   contato.
3. **Dado** o app recém-instalado, **Quando** a pessoa abre e entra, **Então** nenhuma permissão é pedida
   antes de ela usar a função correspondente (a de avisos é pedida depois da explicação da História 4).
4. **Dado** qualquer permissão negada, **Quando** a pessoa usa o app, **Então** só a função que dependia
   dela fica indisponível, com a explicação de como liberar nos ajustes do celular.
5. **Dado** a página pública do cadastro de artista, **Quando** a pessoa vai preencher, **Então** há o link
   para a política antes de enviar.

---

### História 8 — O revisor da loja entra e vê o app funcionando, sem ver dado de verdade (Prioridade: P2)

A Apple e o Google testam o app antes de aprovar. O revisor recebe dois acessos: um do Sistema e um do
Portal. Com eles, entra nos dois lados, vê agenda, evento, convite e cachê de exemplo, e não vê nenhum
cliente, artista, CPF ou valor de verdade. Os acessos não vencem e não pedem código por e-mail.

**Por que esta prioridade**: sem acesso o revisor reprova na primeira rodada; com acesso a dados reais, a
Manto mostraria dados de clientes e de crianças a terceiros.

**Verificação**: cenário 21 do `verify_386.py` (as contas de demonstração entram e não alcançam dado de
fora do conjunto de demonstração) e conferência de tela com as duas contas.

**Cenários de aceite**:

1. **Dado** as contas de demonstração, **Quando** o revisor escolhe Sistema ou Portal e entra, **Então**
   chega às telas principais de cada lado.
2. **Dado** o revisor dentro do Sistema de demonstração, **Quando** navega, **Então** só vê dados
   fictícios: nenhum nome de cliente, de artista, CPF, telefone ou valor de verdade.
3. **Dado** o revisor usando o app, **Quando** dispara uma ação que mandaria e-mail, WhatsApp ou convite,
   **Então** nada sai para gente de verdade.
4. **Dado** as contas de demonstração, **Quando** passam meses, **Então** continuam entrando; a senha só
   muda junto com a informação cadastrada nas lojas.

---

### História 9 — O app chega ao iPhone e às duas lojas (Prioridade: P3)

O dono instala o app no próprio iPhone pelo TestFlight e a equipe com Android instala pelo teste interno
do Google Play. Depois dos testes, o app é enviado às lojas: na Apple, como não listado (quem tem o link
instala); no Google Play, como aplicativo para maiores de 18 anos. A equipe e os artistas recebem o link.

**Por que esta prioridade**: é o fim do caminho, e depende de cadastros do dono que levam de dias a
semanas (D-U-N-S, contas de desenvolvedor). O desenvolvimento não espera por eles.

**Verificação**: roteiro de publicação (`quickstart.md`, parte "Lojas") e a lista de conferência das
lojas (`checklists/lojas.md`), item a item, com a evidência de cada um (captura da tela da loja ou do
aparelho).

**Cenários de aceite**:

1. **Dado** o Mac do dono com a ferramenta da Apple, **Quando** o app é montado, **Então** instala num
   iPhone e cumpre as Histórias 1 a 8.
2. **Dado** o app nas faixas de teste, **Quando** a equipe testa por uma semana, **Então** nenhum item do
   roteiro de aparelho falha em iPhone nem em Android.
3. **Dado** o envio à Apple, **Quando** a revisão começa, **Então** as notas da revisão explicam quem usa o
   app, listam as funções nativas, trazem as duas contas de demonstração e pedem a distribuição não listada.
4. **Dado** o envio ao Google Play, **Quando** o formulário é preenchido, **Então** público-alvo, segurança
   dos dados, classificação, acesso ao app e exclusão de conta estão respondidos de acordo com o que o app
   faz de verdade.
5. **Dado** a aprovação, **Quando** o dono distribui o link, **Então** a equipe e os artistas instalam e
   entram.

---

### Casos de borda

- **A mesma pessoa é da equipe e é artista** (a ficha de usuário ligada a um talento): são duas contas e
  duas senhas, como hoje. O app guarda a entrada direta só do último lado; trocar de lado pede a senha do
  outro.
- **Dois celulares, uma conta**: cada celular tem a sua entrada direta e recebe os avisos; sair de um não
  mexe no outro.
- **Um celular, duas pessoas** (aparelho emprestado): sair apaga a entrada direta e desliga os avisos da
  conta anterior naquele aparelho, antes de a outra pessoa entrar.
- **Celular perdido ou roubado**: trocar ou redefinir a senha cancela a entrada direta de todos os
  celulares da pessoa; o Superadmin consegue o mesmo desativando o acesso.
- **Biometria trocada no aparelho** (rosto ou digital novos cadastrados): o app pede a senha de novo.
- **O servidor está em deploy** (o backend cai cerca de 1 minuto): o app mostra "Sem conexão" e "Tentar
  novamente", não desloga.
- **Versão antiga do app** depois de uma mudança nas telas: as telas vêm do servidor e se atualizam
  sozinhas; quando a casca precisar ser atualizada pela loja, o app avisa.
- **Aviso tocado com o app travado pela biometria**: primeiro destrava, depois abre a tela do aviso.
- **Aviso para conta que saiu**: não chega (o aparelho é desligado da conta na saída).
- **Aparelho que desinstalou o app**: o servidor apaga o registro quando o serviço de avisos devolve
  "aparelho não existe mais".
- **Pedido de exclusão repetido**: o segundo pedido da mesma conta não cria outro registro.
- **Artista com cachê a receber pede exclusão**: o pedido é aceito e o acesso é cortado; o que a Manto deve
  a ele continua na Planilha de Pagamentos até ser pago.
- **Imprimir a ficha de figurino** pelo celular: no app, a ficha abre como arquivo para compartilhar ou
  imprimir pelo aparelho; a impressão direta fica no computador.
- **Telas de tabela larga** (Comissões, Pipeline, Funil e outras sete): continuam abrindo no app como
  abrem hoje no celular; o redesenho delas não é desta feature.
- **Menores de idade**: o app é declarado para maiores de 18 anos; se houver artista menor cadastrado, o
  dono decide a regra antes da Entrega 3 (ver Premissas).

## Requisitos *(obrigatório)*

### Requisitos funcionais

**O aplicativo e a escolha do lado**

- **FR-001**: O aplicativo DEVE ser um só, instalável em Android e em iPhone, e abrir o Sistema (equipe) e
  o Portal (artista).
- **FR-002**: Na primeira abertura, e sempre que não houver lado lembrado, o app DEVE mostrar a tela de
  escolha com "Sistema", "Portal" e o link "Privacidade", sem pedir permissão nenhuma.
- **FR-003**: O app DEVE lembrar o último lado em que a pessoa entrou e abrir nele nas próximas vezes.
- **FR-004**: "Sair", em qualquer dos lados, DEVE encerrar a sessão, apagar a entrada direta daquele
  celular, desligar os avisos da conta naquele celular e voltar à tela de escolha.
- **FR-005**: As telas de dentro DEVEM ser as do Sistema e do Portal que já existem, vindas do servidor da
  Manto, de modo que uma mudança de tela publicada chegue ao app sem nova versão na loja.
- **FR-006**: O app NÃO PODE navegar para a loja nem para o catálogo do site público, que têm rastreamento
  de anúncio; link para eles abre fora do app. Entrar, primeiro acesso, recuperar a senha e o cadastro de
  artista DEVEM abrir dentro do app, sem rastreamento de anúncio.

**Entrada direta**

- **FR-007**: Depois de um login com senha no app, num celular com rosto ou digital cadastrados, ele DEVE
  oferecer a entrada direta; a pessoa pode recusar. Ligar a entrada direta só é possível logo depois de
  entrar com a senha.
- **FR-008**: Com a entrada direta ligada, abrir o app DEVE pedir a conferência do aparelho e, conferida,
  entrar no último lado sem senha.
- **FR-009**: A entrada direta DEVE valer só para a conta e o lado em que foi ligada, e só naquele celular.
- **FR-010**: A entrada direta DEVE vencer depois de 90 dias sem uso e renovar o prazo a cada uso.
- **FR-011**: A entrada direta de todos os celulares da pessoa DEVE ser cancelada, e a sessão aberta neles
  encerrada, quando: a senha é redefinida; o usuário da equipe é desativado ou perde o acesso; o artista
  tem a conta excluída ou o acesso bloqueado. Quando a própria pessoa troca a senha de dentro do app, saem
  todos os outros celulares e fica o que ela está usando; essa troca exige a senha atual. Entrar de novo
  com a senha num celular cancela a entrada direta que estava ligada nele.
- **FR-012**: O servidor NÃO PODE guardar o segredo da entrada direta em forma que permita usá-lo se o
  banco vazar; no celular, o segredo fica no cofre do aparelho, protegido pela conferência do aparelho.
- **FR-013**: A entrada direta recusada (segredo errado, vencido, cancelado ou do outro lado) DEVE responder
  igual em todos os casos e levar a pessoa ao login com senha; tentativas repetidas são limitadas.
- **FR-014**: A senha DEVE continuar sendo caminho de entrada sempre; a biometria nunca é obrigatória.
- **FR-015**: A sessão aberta pelo app DEVE sobreviver ao fechamento do app, para a pessoa não voltar ao
  login quando a entrada direta não está ligada e o app foi só fechado.

**Comportamento de aplicativo**

- **FR-016**: Sem internet, ou com o servidor fora, o app DEVE mostrar a tela "Sem conexão" com "Tentar
  novamente"; queda de rede NÃO PODE deslogar nem mostrar página em branco.
- **FR-017**: Link para fora do sistema DEVE abrir no aplicativo ou no navegador do aparelho; link para
  outra tela do sistema DEVE abrir dentro do app.
- **FR-018**: Baixar arquivo (PDF de orçamento, "Baixar" do visualizador, planilhas) DEVE funcionar no app,
  abrindo o arquivo ou o compartilhar do aparelho.
- **FR-019**: Todo campo de arquivo DEVE permitir câmera, galeria e arquivos do aparelho.
- **FR-020**: Gravar áudio nas Conversas e a localização no Meu Ponto DEVEM funcionar no app, com a
  permissão pedida na hora do uso.
- **FR-021**: Nenhum elemento tocável PODE ficar sob o relógio, o entalhe ou a barra de gestos, nas telas
  comuns e nas telas cheias.
- **FR-022**: O voltar do Android DEVE voltar uma tela; na primeira, sair do app.
- **FR-023**: Tocar num campo NÃO PODE dar zoom na tela, e o teclado NÃO PODE cobrir o campo em uso.
- **FR-024**: Ao voltar para a frente depois de um tempo parado, o app DEVE atualizar o que está na tela.
- **FR-025**: Os textos que hoje dizem "navegador" ou "adicione à Tela de Início" DEVEM dizer o certo
  quando a pessoa está no app.
- **FR-026**: Copiar texto (link de pagamento, mensagem para a cliente) DEVE funcionar no app.

**Avisos**

- **FR-027**: O app DEVE registrar o celular para avisos depois do login, só depois de explicar o motivo e
  de a pessoa permitir; recusar não bloqueia nada.
- **FR-028**: Todo aviso que hoje vai ao navegador da equipe DEVE ir também ao app de quem o tem, com o
  mesmo público de hoje (Conversas só para quem atende; ponto para quem tem jornada).
- **FR-029**: O artista DEVE receber aviso de convite novo, de alteração do evento em que está escalado e
  de remoção da escala; o e-mail de hoje continua.
- **FR-030**: O aviso ao artista NÃO PODE mostrar valor, CPF nem dado de cliente; o aviso à equipe mostra o
  mesmo texto que o navegador mostra hoje.
- **FR-031**: Tocar no aviso DEVE abrir a tela a que ele se refere, depois da conferência do aparelho.
- **FR-032**: O ícone do app DEVE mostrar a contagem de avisos sem ler da pessoa.
- **FR-033**: Um celular DEVE receber avisos só da conta que está logada nele; sair ou trocar de conta
  desliga os da conta anterior antes de ligar os da nova.
- **FR-034**: Aparelho que não existe mais DEVE ser apagado quando o serviço de avisos avisar; aparelho sem
  uso há mais de 90 dias deixa de receber.
- **FR-035**: Fora da produção (banco local, cópia da produção), nenhum aviso PODE sair para aparelho de
  verdade.
- **FR-036**: O aviso pelo navegador (feature 332) DEVE continuar funcionando para quem não usa o app.
- **FR-037**: Aviso NÃO PODE ser usado para propaganda.

**O que as lojas exigem**

- **FR-038**: O Portal DEVE ter "Excluir minha conta" em "Minha conta", com confirmação por senha, que
  bloqueia o acesso na hora, tira todos os celulares e registra o pedido com prazo de conclusão.
- **FR-039**: A tela de exclusão DEVE dizer o que é apagado, o que fica guardado por obrigação legal, por
  quanto tempo e em quantos dias a exclusão é concluída.
- **FR-040**: O Superadmin DEVE ver os pedidos de exclusão, com quem pediu, quando e o prazo, e concluir
  cada um; ao concluir, os dados pessoais são apagados ou tornados anônimos, e ficam só os registros que a
  lei manda guardar.
- **FR-041**: O Sistema DEVE ter "Solicitar exclusão da minha conta", que registra o pedido para o
  Superadmin sem cortar o acesso.
- **FR-042**: DEVE existir uma página pública, sem login, para pedir a exclusão da conta; ela não confirma
  se a conta existe e limita tentativas.
- **FR-043**: DEVE existir uma política de privacidade pública que cubra o aplicativo, o artista, a equipe,
  a localização do ponto, a câmera, o microfone, os arquivos, os avisos, a guarda, a exclusão e o contato,
  com link na tela de escolha, no menu do Sistema, no "Minha conta" do Portal e no cadastro público de
  artista.
- **FR-044**: Cada permissão do aparelho (câmera, microfone, localização, avisos, biometria) DEVE ser
  pedida só no uso, com frase que diz o motivo, e o app DEVE seguir funcionando com qualquer uma negada.
- **FR-045**: O app NÃO PODE pedir permissão que não usa (galeria ampla, localização em segundo plano,
  alarme exato) nem rastrear a pessoa para anúncio.
- **FR-046**: DEVEM existir duas contas de demonstração permanentes (uma do Sistema, uma do Portal) que
  entram sem código extra, mostram só dados fictícios e não disparam e-mail, WhatsApp nem convite a gente
  de verdade.
- **FR-047**: A página do app nas lojas DEVE declarar o público como maiores de 18 anos e usar ícone,
  capturas e descrição de ferramenta de trabalho, com dados fictícios, sem personagem licenciado e sem
  visual infantil.
- **FR-048**: Na Apple, o app DEVE ser pedido como não listado (instala quem tem o link); a disponibilidade
  fica só no Brasil.
- **FR-049**: As declarações de privacidade das duas lojas DEVEM bater com o que o app coleta de verdade:
  contato, localização precisa (ponto), fotos, áudio, arquivos, dados financeiros do artista,
  identificadores da conta e do aparelho; sem rastreamento.
- **FR-050**: A tela de escolha, o menu do Sistema e o "Minha conta" do Portal DEVEM ter "Fale com a Manto",
  com um meio de contato que funcione.
- **FR-051**: Nenhuma tela aberta dentro do app PODE vender conteúdo digital; o que o app cobra é serviço
  prestado fora dele (evento, cotação, link de pagamento).
- **FR-056**: "Fale com a Manto" DEVE oferecer também "Denunciar um conteúdo ou uma pessoa", que leva ao
  mesmo contato com o assunto já preenchido. O Google exige um caminho de denúncia dentro do app mesmo
  quando só gente cadastrada pela empresa usa; o app não tem bate-papo entre usuários nem conteúdo público.

**Operação**

- **FR-052**: O trabalho no aplicativo NÃO PODE derrubar a produção: mexer só nos arquivos do aplicativo
  nativo não reinicia o backend nem o frontend.
- **FR-053**: Nenhuma chave de assinatura, de avisos ou de loja PODE entrar no repositório.
- **FR-054**: O que precisar de chave nova (serviço de avisos) DEVE nascer desligado na produção até o dono
  preencher, e registrado como pendente.
- **FR-055**: Uma tela publicada no servidor NÃO PODE quebrar num app já instalado com a casca antiga: a
  tela confere o que a casca instalada sabe fazer antes de usar uma função do aparelho.

### Entidades *(se houver dados)*

- **Aparelho do app**: uma instalação do aplicativo num celular. Pertence a um usuário da equipe **ou** a um
  artista (nunca aos dois), sabe o lado, a plataforma (Android ou iPhone), quando foi usado pela última vez,
  o resumo do segredo da entrada direta e o identificador para avisos. Uma pessoa pode ter vários. Modelo em
  `app/models.py`, migration à mão.
- **Pedido de exclusão de conta**: quem pediu (artista, funcionário ou alguém pela página pública), quando,
  por onde (app ou página), a situação (aberto, concluído, recusado com motivo), o prazo e quem concluiu.
  Modelo em `app/models.py`, migration à mão.
- **Aviso ao artista**: o fato que gera aviso para o artista (convite, alteração, remoção), endereçado aos
  aparelhos dele. Reaproveita o desenho de aviso com público da feature 376; se precisa de tabela própria,
  o plano decide.
- **Conjunto de demonstração**: os dados fictícios e as duas contas que o revisor usa. Onde ele mora
  (ambiente próprio ou não) é decisão do plano e do dono (ver Premissas).

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

Os caminhos são indicativos; os nomes finais saem no plano. Todos com gate em função no início da view
(Princípio XIII) e linha na tabela de `docs/01` §4.3.

- `POST /api/auth/login` e `POST /api/portal/auth/login` (alterados) — públicos, como hoje. Aceitam o campo
  opcional `aparelho`: com ele, o login registra o celular e prende a sessão a ele. Sem ele, nada muda.
- `POST` e `DELETE /api/app/aparelhos/atual/entrada-direta` (liga e desliga a entrada direta) — o dono do
  aparelho da sessão. Sem sessão: 401; sessão que não é do app: 409; ligar sem login com senha nos últimos
  10 minutos: 403.
- `POST /api/app/entrar` (troca o segredo do aparelho por sessão) — sem sessão, público, com limite de
  tentativas; resposta única para toda recusa.
- `POST /api/app/sair` (sair deste celular) — público: cancela o aparelho da sessão ou o do segredo
  informado, e nunca falha (204).
- `POST /api/auth/logout` e `POST /api/portal/auth/logout` (alterados) — como hoje; quando a sessão é do
  app, cancelam também o aparelho.
- `PUT /api/app/aparelhos/atual/avisos` (liga ou desliga os avisos deste celular) — o dono do aparelho da
  sessão. Nenhum endpoint recebe id de aparelho: o de outra pessoa não é alcançável.
- `POST /api/portal/auth/change-password` (alterado) — o artista logado; passa a exigir a senha atual
  quando a troca não é a do primeiro acesso.
- `POST /api/portal/conta/excluir` — o artista logado, com a senha.
- `POST /api/conta/pedido-de-exclusao` — qualquer usuário da equipe logado, para a própria conta.
- `POST /api/publico/pedido-de-exclusao` (página pública) — sem sessão, com limite de tentativas; nunca
  confirma existência.
- `GET /api/admin/pedidos-de-exclusao` e `POST /api/admin/pedidos-de-exclusao/<id>/concluir` e
  `/recusar` — só SUPERADMIN (papel real; "Ver como" não conta).
- Endpoints de aviso da 332 (`/api/push/*`): seguem com o gate de hoje; o canal do app entra por dentro.

## Esclarecimentos

### Sessão de 2026-12-12 (no plano, sem perguntas ao dono)

O que só o dono decide está em "Premissas", com o default adotado; nenhuma dessas decisões trava a
Entrega 1. O plano fechou quatro pontos que a spec deixava em aberto:

- A sessão aberta pelo app fica presa ao celular: cancelar o celular encerra a sessão dele na hora, não só
  a entrada direta (FR-011).
- Trocar a própria senha de dentro do app não desloga o celular em uso; redefinir (pelo Superadmin ou pelo
  link do e-mail) desloga todos.
- A conferência do rosto ou da digital se repete quando o app volta do segundo plano depois de 5 minutos.
- Quem tem o app num celular deixa de receber o mesmo aviso pelo navegador de celular do mesmo sistema; o
  computador continua recebendo.

### Revisão do plano de 2026-12-12 (segurança, Capacitor e mapa do código)

Três revisões independentes mudaram o desenho antes das tarefas; o detalhe está em `research.md`, seção
"Revisão do plano":

- A troca do segredo a cada abertura não usa mais janela de tempo: o app gera o próximo segredo e a mesma
  troca pode ser repetida sem risco. Segredo já trocado que reaparece cancela o aparelho.
- O celular é registrado no próprio login com senha, e ligar a entrada direta exige senha recente.
- A entrada direta passa a exigir rosto ou digital: o segredo fica num cofre que o sistema do celular só
  abre com a biometria. O código do aparelho deixa de ser alternativa (FR-007).
- Com a entrada direta ligada, a sessão vale no máximo 12 horas sem nova conferência.
- O Portal ganha a página "Minha conta" (hoje ele só tem o perfil e o "Sair").
- Dois defeitos antigos são corrigidos porque o segredo os tornaria graves: trocar a senha do artista sem
  a senha atual, e a foto do Portal que não respeitaria o bloqueio.
- Requisito novo de loja: "Denunciar um conteúdo ou uma pessoa" (FR-056).

## Verificação (`verify_386.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/386-app-celular/verify_386.py`, contra o espelho da feature (`manto_386`, restaurado do dump
noturno, porque o `manto_local` costuma estar numa migration de outra branch), com `DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`. Login só por `POST /api/auth/login` e
`POST /api/portal/auth/login`; escrita conferida por conexão separada; requisições fora de
`app.app_context()`; limpeza no `finally`. O remetente de avisos é trocado por um de mentira: o verify
nunca fala com serviço de fora.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Login da equipe com `aparelho`, depois ligar a entrada direta | Nasce uma linha do aparelho; o banco guarda só o resumo do segredo, nunca o segredo | não |
| 2 | Entrar com o segredo (equipe) | Abre sessão de equipe; `GET /api/auth/me` responde 200 com a pessoa certa; o segredo gira | não |
| 3 | Ligar e entrar como artista | Abre sessão de artista; o perfil do Portal responde com o artista certo | não |
| 4 | Segredo errado, vencido (91 dias) ou cancelado | Resposta igual nos três casos, sem sessão | **sim** |
| 5 | Segredo de artista não abre sessão de equipe (e o contrário) | A sessão aberta é sempre a do dono do aparelho; `GET /api/auth/me` segue 401 para o artista | **sim** |
| 6 | Sair deste celular | O segredo antigo deixa de entrar; o outro celular da mesma pessoa continua entrando | não |
| 7 | Senha redefinida pelo Superadmin, usuário desativado, artista bloqueado | Todos os segredos da pessoa deixam de entrar. Senha trocada pelo próprio artista: o celular em uso fica, os outros saem; sem a senha atual a troca é recusada | não |
| 8 | Entrar sem senha repetidas vezes com segredo errado | Limite de tentativas responde 429 | **sim** |
| 9 | Registrar o identificador de aviso (equipe e artista) | Uma linha por celular; o mesmo identificador com outra conta troca de dono, não duplica | não |
| 10 | Aviso de conversa e aviso de ponto com aparelhos do app | Cada aviso chega só ao público dele; quem não atende não recebe conversa; quem tem o app não recebe em dobro pelo navegador de celular do mesmo sistema | não |
| 11 | Envio com remetente de mentira | O texto e a tela de destino chegam ao remetente; "aparelho não existe mais" apaga o registro | não |
| 12 | Trava fora da produção | Com o banco local, o remetente de verdade não é chamado | não |
| 13 | Convite, alteração e remoção de um artista com aparelho | Nasce um aviso para os aparelhos do artista certo, e de mais ninguém | não |
| 14 | Texto do aviso ao artista | Não contém valor de cachê, CPF nem nome de cliente | não |
| 15 | Excluir conta com senha errada | Recusa com o campo apontado; nada muda | **sim** |
| 16 | Excluir conta com senha certa | Acesso bloqueado (API e foto do Portal), aparelhos cancelados, pedido registrado com prazo; repetir não cria segundo pedido | não |
| 17 | Pedido de exclusão da equipe | Pedido registrado; o acesso continua | não |
| 18 | Lista e conclusão de pedidos por papel que não é Superadmin | 403 | **sim** |
| 19 | Página pública de pedido | Mesma resposta para conta que existe e que não existe; não bloqueia ninguém; não repete pedido aberto; limite de tentativas | não |
| 20 | Recusar um pedido | O bloqueio do artista é desfeito e ele volta a entrar | não |
| 21 | Contas de demonstração | Entram; não alcançam registro de fora do conjunto de demonstração | não |
| 22 | Ligar a entrada direta e ligar avisos sem sessão | 401; sair sem sessão responde 204 e não muda nada | **sim** |
| 23 | Sessão presa ao aparelho | Depois de sair, ou de o aparelho ser cancelado, o cookie antigo responde 401 em `/api/auth/me` e em `/uploads` | **sim** |
| 24 | Repetir a mesma troca (resposta perdida) | O mesmo par entra de novo, sem girar o segredo outra vez | não |
| 25 | Segredo já trocado apresentado com outro próximo (cópia) | O aparelho é cancelado; a sessão dele cai; o segredo vigente também deixa de entrar | **sim** |
| 26 | Ligar a entrada direta numa sessão aberta pelo segredo, ou mais de 10 minutos depois da senha | 403; nenhum segredo novo é gravado | **sim** |
| 27 | Entrada direta ligada e mais de 12 horas sem conferir | O cookie sozinho responde 401; trocar o segredo reabre | não |
| 28 | Novo login com senha na mesma instalação | A linha antiga é cancelada (de quem for) e a sessão presa a ela cai | não |
| 29 | limpeza | Usuários, talentos, aparelhos e pedidos descartáveis apagados (`roles.clear()` antes do usuário) | — |

As páginas públicas (`/portal/privacidade`, `/portal/excluir-conta`) são rotas da SPA do Portal, servidas
pelo servidor Node: o `verify` não as alcança, e elas são conferidas na tela, pelo servidor Node local.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Quem já ligou a entrada direta abre o app e está na tela inicial do seu lado em até 5
  segundos, sem digitar nada.
- **SC-002**: Em 30 dias de uso, ninguém da equipe precisa digitar a senha no celular mais de uma vez, fora
  quando troca de senha ou de aparelho.
- **SC-003**: O aviso de mensagem nova de cliente chega ao celular de quem atende em até 30 segundos, com o
  app fechado.
- **SC-004**: O artista convidado recebe o aviso no celular em até 1 minuto depois do convite.
- **SC-005**: O app é aprovado na Apple e no Google Play em no máximo duas rodadas de revisão cada, sem
  reprovação por site embrulhado, acesso do revisor, exclusão de conta, privacidade ou permissões.
- **SC-006**: Nenhum item do roteiro de aparelho falha em Android nem em iPhone antes do envio às lojas.
- **SC-007**: Um artista consegue excluir a própria conta em menos de 2 minutos, sem falar com ninguém.
- **SC-008**: Trabalhar no aplicativo nativo não causa nenhuma queda da produção.
- **SC-009**: Em 60 dias depois da publicação, pelo menos 80% da equipe e metade dos artistas ativos usam o
  app em vez do navegador.

## Fora de escopo

- **Bate-papo interno** entre equipe e artistas ("trocar mensagens por lá"): é função nova, não existe hoje
  no sistema; fica para feature própria, depois do app. As Conversas (CRM com a cliente) entram como estão.
- **Redesenhar as telas de tabela larga** (Comissões, Pipeline, Funil, Histórico de orçamentos,
  Cancelamentos, Marketing, Gastos recorrentes, Formulários, histórico do EducaManto) e os atritos da
  Agenda no mês, de Talentos e da calculadora: cada uma vira correção própria.
- **Enxugar a tela da conversa aberta** no celular e converter o áudio do iPhone em nota de voz (dívida
  184): seguem com as features do CRM (371, 379, 380).
- **Virada do WhatsApp para o número real** (371): o app não muda o estado do CRM.
- **"Esqueci a senha" e "Trocar minha senha" para a equipe**: hoje só o Superadmin redefine; continua assim.
- **Link de e-mail abrindo direto no app** (links universais): os links seguem abrindo no navegador.
- **Uso sem internet** além da tela "Sem conexão": o app não guarda dados para trabalhar desligado.
- **Tablet e computador**: o app é para celular; em iPad roda como app de iPhone.
- **Imprimir direto do celular** a ficha de figurino.
- **Caixa de avisos dentro do Portal** (lista dos avisos recebidos): o artista recebe o aviso no celular e
  vê as pendências que o Portal já mostra.
- **Lojas alternativas, pagamento dentro do app, anúncio**: o app é gratuito e não vende nada.
- **Aviso para os 27 tipos do sino do Sistema**: nesta feature vão ao celular só os que já vão ao navegador;
  ampliar a lista é decisão posterior, por papel.
- **Continuar logado ao trocar de celular** (o Google Play passa a exigir em abril de 2027, para app com
  login): pede trabalho próprio no aparelho e no servidor; fica como dívida com data, a entrar numa
  atualização antes desse prazo.
- **Ponto eletrônico como registro oficial** (Portaria 671): a obrigação já existe para o ponto de hoje no
  navegador e não muda com o app; é assunto do dono com o contador, fora desta feature.

## Docs a atualizar

`docs/01` (§2 schema das tabelas novas; §3 endpoints; §4.3 gates; §5 deploy: a pasta do aplicativo nativo
fora do deploy, o serviço de avisos, a variável nova), `docs/02` (tela de escolha, entrada direta, "Sem
conexão", "Excluir minha conta", pedidos de exclusão), `docs/03` (entrada no topo, uma por entrega),
`docs/00` (§2 topologia: a quarta superfície; §6 armadilhas do WebView), `docs/04` (a casca e a ponte),
`docs/05` (dívidas: telas só de computador, aparelho real, o que ficou fora),
`docs/regras-de-negocio/portal-do-artista.md` (exclusão de conta, aviso ao artista) e nota nova
`docs/regras-de-negocio/app-celular.md` (entrada direta, avisos, o que as lojas exigem). Notas em
`docs/decisoes/`: o app carrega o site de produção numa casca local; a entrada direta é um segredo de
aparelho trocado por sessão de cookie (substitui em parte "JWT descartado" da 144, sem mudar o cookie); o
aviso nativo entra ao lado do Web Push, no mesmo público; onde mora o projeto nativo e por que ele não
dispara deploy; como o revisor da loja vê dados fictícios; como a conta é excluída. Emenda da constituição
(3.4.0): a Stack ganha o aplicativo, e os portões ganham o roteiro de aparelho.

Lidos antes desta spec: `docs/00` §2 a §6 e §9 · constituição v3.3.0 inteira ·
`docs/regras-de-negocio/portal-do-artista.md` (credenciais e sessão) ·
`docs/decisoes/2026-12-07-aviso-no-celular-tem-publico.md` ·
`docs/decisoes/2026-07-20-api-json-e-tres-spas-react.md` (sessão por cookie, JWT descartado) ·
`docs/decisoes/2026-09-08-env-nova-nasce-com-default.md` ·
`docs/decisoes/2026-11-25-ponto-bloqueia-fora-do-local.md` · o levantamento de 12/12/2026 (oito leituras do
código e cinco pesquisas das regras das lojas, do Capacitor, do serviço de avisos e do Brasil), resumido em
`research.md`.

## Premissas

Defaults assumidos onde o pedido não disse. As marcadas com **(dono)** dependem de confirmação antes da
entrega indicada; nenhuma trava a Entrega 1.

- **O app carrega o Sistema e o Portal do endereço de produção da Manto** (o mesmo host para os dois), numa
  casca que traz a tela de escolha, a entrada direta e a tela "Sem conexão". É o que mantém o cookie de
  sessão, as imagens e os arquivos funcionando como hoje, e o que faz uma tela publicada chegar ao app sem
  passar pela loja.
- **Um lado por vez**, como o dono descreveu: entrar num lado encerra a sessão do outro (já é assim hoje no
  mesmo endereço), e trocar de lado é sair e escolher.
- **A entrada direta vale 90 dias sem uso** e renova a cada uso.
- **Celular sem rosto nem digital** não tem entrada direta: a pessoa segue logada como em qualquer login e
  digita a senha quando a sessão vence.
- **A biometria fica no celular**: o app nunca recebe o rosto nem a digital, só o "conferido" do aparelho.
- **O aviso à equipe usa o texto que o navegador já usa** (decidido nas features 332 e 376); o aviso ao
  artista é neutro, sem valor.
- **O e-mail ao artista continua**; o aviso soma, não substitui.
- **O aviso pelo navegador continua** para quem não instalar o app.
- **A barra de ícones embaixo (feature 385) sobe antes do app ir às lojas**, e os três pontos que ela deixou
  presos à barra de cima antiga, mais a área segura das telas cheias, são corrigidos nesta feature.
  **(dono: pedir o push da 385)**
- **A exclusão de conta é um pedido com efeito imediato no acesso**: o artista é bloqueado na hora e o
  Superadmin conclui a limpeza dos dados em até 30 dias, guardando só os registros de pagamento e os
  documentos fiscais que a lei manda guardar. **(dono: confirmar o prazo e o que se guarda, de preferência
  com o parecer jurídico que já está pendente, antes da Entrega 3)**
- **As contas de demonstração moram num ambiente de demonstração separado, com dados fictícios**, porque o
  sistema de hoje não separa dados por conta e uma conta do Sistema na produção mostraria clientes de
  verdade ao revisor. Isso tem custo mensal pequeno de hospedagem. **(dono: aprovar o custo antes da
  Entrega 3; a alternativa é uma conta restrita na produção, que expõe dados reais)**
- **O app é declarado para maiores de 18 anos.** **(dono: confirmar se há artista menor de idade cadastrado;
  se houver, a regra de consentimento entra na Entrega 3)**
- **Distribuição não listada na Apple e aberta no Google Play**, só no Brasil. **(dono)**
- **O serviço de avisos é o do Google (gratuito)**, que entrega em Android e em iPhone; não é preciso
  assinar outro banco de dados para o app. **(dono: criar o projeto, Entrega 2)**
- **A política de privacidade do app fica em página nova**, sem mexer no endereço `/privacidade` que já
  está cadastrado na Meta. **(dono: aprovar o texto, Entrega 3)**
- **A conta de desenvolvedor das duas lojas é da empresa (CNPJ)**, não de pessoa física. **(dono: D-U-N-S
  e inscrições, em paralelo desde já, porque é o que mais demora)**
- **Android primeiro**; a versão do iPhone usa a mesma casca e é montada no Mac do dono. A ferramenta da
  Apple exigida a partir de abril de 2027 só roda em Mac com processador da Apple (M1 em diante); Mac com
  Intel serve só até lá. **(dono: informar o modelo e o ano do Mac)**
- **Teste pela equipe é pelas faixas de teste das lojas**, não por arquivo mandado no WhatsApp: desde
  setembro de 2026 o Android no Brasil só instala aplicativo de desenvolvedor registrado. Antes das contas
  das lojas, o app roda só no celular ligado por cabo à máquina de desenvolvimento.
