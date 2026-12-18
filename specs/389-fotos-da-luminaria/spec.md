# Feature 389 — Fotos da festa na luminária: a galeria abre na página, as fotos moram no Drive

**Branch**: `389-fotos-da-luminaria` (da `main` em `d3e9125a`) · **Created**: 2026-12-14 · **Status**: Rascunho ·
**Migration**: nenhuma prevista (a entrega nova cabe em `nfc_tag_deliveries`, que já tem `kind` e `link_url`
desde a 261; o plano confirma) · **Nível**: 1 (feature: endpoint novo, leitura de serviço externo e duas SPAs,
o ERP e a página pública) — constituição, Princípio VI

**Input**: pedido do dono em 14/12/2026, por voz, a escolha da opção 2 ("galeria dentro da própria página") no
mesmo dia e as respostas às duas dúvidas em 16/12/2026.

## O pedido, nas palavras do dono

> No link da luminária, eu gostaria que fosse possível eu colocar algumas fotos. Por exemplo, eu fui lá, tirei
> foto, a minha equipe de marketing estava lá, e eu queria disponibilizar algumas fotos para as pessoas. Acho
> que a melhor forma seria com um link do Google Drive. Só que seria legal se ela conseguisse pré-visualizar
> por lá e baixar por lá, só que eu não gostaria que as fotos ficassem armazenadas por lá, para não pesar no
> nosso armazenamento e não deixar mais caro.

E, ao escolher o caminho:

> De fato gostaria de fazer da forma 2, galeria dentro da própria página. É importante, quando for avisar a
> equipe, explicar como funciona essa mecânica.

Respostas do dono em 16/12/2026:

1. **Baixar tudo é na própria página, nunca pelo Drive.** "As pessoas não são tão digitalizadas, às vezes vão
   ter dificuldade de abrir o Google Drive. Ela baixa por lá, e a gente faz tudo por trás, baixando do Google
   Drive. Se ela escolher baixar todas, baixa todas separadas mesmo. Pode ter um 'tem certeza? São tantos
   arquivos'. Aí ela pode selecionar quais quer baixar."
2. **Marketing entra em tudo das tags NFC.** "Artista 3D, Superadmin e Marketing podem ter acesso. O Marketing,
   no geral, poderia ter acesso a todas as coisas de tags NFC, sem ser Artista 3D. Eles às vezes colocam os
   vídeos lá, mudam as campanhas."

O que existe hoje: a página pública da luminária (`/nfc/<code>`, features 255, 261 e 297) mostra a mensagem
especial em vídeo, Spotify e Instagram. Não há lugar para fotos. As fotos da festa ficam no Drive da Manto e,
quando chegam à cliente, chegam soltas pelo WhatsApp.

## A mecânica, em uma frase

As fotos ficam numa pasta do Google Drive, compartilhada como "qualquer pessoa com o link". A equipe cola o
link da pasta na tag da luminária, no ERP. A página da luminária passa a ter o botão "Fotos da festa", que
abre uma galeria dentro da própria página. A cliente vê, escolhe e baixa tudo ali, sem nunca ver o Drive: a
página busca as fotos no Drive por trás. A plataforma guarda só o endereço da pasta: nenhuma foto é gravada no
disco do servidor.

## Cenários e Verificação

### História 1 — A cliente vê e baixa as fotos da festa sem sair da luminária (Prioridade: P1) 🎯

A cliente encosta o celular na luminária. No menu, além da mensagem especial, aparece "Fotos da festa". Ela
toca e vê uma grade de miniaturas no mesmo visual da página (céu noturno, estrela acesa). Toca numa foto e ela
abre grande, com setas ou gesto de deslizar para a próxima. Em cada foto há "Baixar foto", que salva a imagem
na qualidade original. Ela nunca é mandada para o Drive: tudo acontece na página da luminária.

**Por que esta prioridade**: é o pedido inteiro. Sem esta história não há feature.

**Verificação**: cenários 1 a 4 do `verify_389.py` (a resposta pública traz a galeria só quando a tag está
ativa e tem pasta; a lista de fotos vem do Drive, com a leitura do Drive simulada); conferência de tela da
página pública em viewport mobile 375×812.

**Cenários de aceite**:

1. **Dado** uma tag ativa com o link de uma pasta pública que tem 30 fotos, **Quando** a cliente abre o menu da
   luminária, **Então** vê o botão "Fotos da festa", e ao tocar vê as 30 miniaturas na ordem da pasta.
2. **Dado** a galeria aberta, **Quando** ela toca numa miniatura, **Então** a foto abre em tela cheia e ela pode
   passar para a anterior e a próxima sem voltar à grade.
3. **Dado** uma foto aberta, **Quando** ela toca em "Baixar foto", **Então** o celular salva o arquivo
   original, com o nome que ele tem no Drive.
4. **Dado** uma tag ativa sem pasta de fotos, **Quando** a cliente abre o menu, **Então** o botão "Fotos da
   festa" não aparece, e o menu é o mesmo de hoje.
5. **Dado** um código inexistente ou uma tag desativada, **Quando** alguém abre a página, **Então** não aparece
   galeria e a resposta é a mesma de qualquer código inexistente (SC-006 da 255: a página nunca revela se um
   código existe).
6. **Dado** uma tag com vídeo e com fotos, **Quando** a cliente abre o menu, **Então** os dois botões aparecem,
   a mensagem especial primeiro.
7. **Dado** a galeria aberta, **Quando** a cliente usa a galeria inteira, **Então** em nenhum momento ela sai da
   página da luminária nem vê tela, login ou aviso do Google Drive.

---

### História 1b — Baixar várias de uma vez, escolhendo quais (Prioridade: P1)

Na galeria, a cliente toca em "Escolher fotos". Cada miniatura ganha uma marquinha; ela toca nas que quer, ou em
"Marcar todas". O botão mostra "Baixar 12 fotos". Ao tocar, a página confirma: "Baixar 12 fotos? Cada foto vai
ser salva separada no seu celular." Ela confirma e as fotos são baixadas uma a uma, com o andamento na tela
("Baixando 4 de 12…"), até "12 fotos baixadas".

**Por que esta prioridade**: o dono pediu explicitamente. Baixar uma por uma 40 fotos é o que faria a cliente
desistir, e mandá-la ao Drive para o .zip é o que ele não quer.

**Verificação**: conferência de tela no Browser pane em viewport mobile (escolher, marcar todas, confirmar,
andamento, conclusão, cancelar no meio); no aparelho real, o dono baixa uma seleção num Android e num iPhone,
porque o comportamento de download de vários arquivos muda de navegador para navegador.

**Cenários de aceite**:

1. **Dado** a galeria aberta, **Quando** a cliente toca em "Escolher fotos" e marca 3, **Então** o botão diz
   "Baixar 3 fotos" e a confirmação diz quantos arquivos serão salvos.
2. **Dado** o modo de escolha, **Quando** ela toca em "Marcar todas", **Então** todas ficam marcadas e o botão
   mostra o total; "Desmarcar todas" desfaz.
3. **Dado** a confirmação aberta, **Quando** ela toca em "Cancelar", **Então** nada é baixado e a seleção
   continua.
4. **Dado** o download em andamento, **Quando** ele avança, **Então** a tela mostra o número da foto atual e o
   total, e ao fim diz quantas foram baixadas.
5. **Dado** uma foto que falhou no meio do lote, **Quando** o lote termina, **Então** a tela diz quantas falharam
   e oferece "Tentar novamente" só para essas.
6. **Dado** o download em andamento, **Quando** ela toca em "Parar", **Então** as que já foram ficam salvas e o
   resto não é baixado.

---

### História 2 — A equipe cola o link da pasta na tag e vê na hora se vai funcionar (Prioridade: P1)

Em `/3d/tags`, no card da tag, quem cuida da luminária encontra "Fotos da festa": um campo para colar o link
da pasta do Drive. Ao salvar, o sistema confere a pasta e responde na hora: "32 fotos encontradas" ou o motivo
de não funcionar, em linguagem de quem resolve ("A pasta não está compartilhada como 'qualquer pessoa com o
link'. Altere o compartilhamento no Drive e salve de novo."). Dá para trocar o link e para remover as fotos da
luminária sem apagar nada no Drive.

**Por que esta prioridade**: sem o cadastro não existe galeria. E a conferência na hora evita o pior caso: a
cliente tocar em "Fotos da festa" e encontrar uma tela vazia.

**Verificação**: cenários 5 a 9 do `verify_389.py` (aceita os formatos de link de pasta do Drive; recusa link
que não é de pasta do Drive; recusa pasta que não está pública ou não tem foto; remover tira a galeria sem
tocar no Drive; papel sem permissão é recusado — **deve falhar**); conferência de tela em `/3d/tags`.

**Cenários de aceite**:

1. **Dado** uma tag sem fotos, **Quando** a pessoa cola o link de uma pasta pública com fotos e salva, **Então**
   o card mostra "32 fotos encontradas" e a página pública passa a ter a galeria.
2. **Dado** um link de arquivo, de documento ou de outro site, **Quando** ela salva, **Então** o sistema recusa
   e diz que o campo aceita só link de pasta do Google Drive.
3. **Dado** uma pasta restrita (não compartilhada por link), **Quando** ela salva, **Então** o sistema recusa e
   explica como compartilhar.
4. **Dado** uma pasta pública sem nenhuma imagem, **Quando** ela salva, **Então** o sistema recusa com
   "Nenhuma foto encontrada nesta pasta."
5. **Dado** uma tag com fotos, **Quando** a pessoa toca em "Remover fotos da luminária" e confirma, **Então** o
   botão some da página pública e a pasta no Drive continua intacta.
6. **Dado** alguém de Marketing, **Quando** cola e salva o link, **Então** funciona como para o Artista 3D.
7. **Dado** alguém sem papel de cuidar das tags (ex.: Comercial), **Quando** tenta salvar o link pela API,
   **Então** recebe 403 e nada muda.

---

### História 3 — A pasta mudou depois: a página não quebra na frente da cliente (Prioridade: P2)

Meses depois, alguém da equipe apaga, move ou fecha o compartilhamento da pasta. A cliente toca na luminária.
A página não mostra erro nem galeria vazia: o botão "Fotos da festa" simplesmente não aparece. No ERP, o card da
tag avisa que as fotos deixaram de estar acessíveis, para a equipe corrigir.

**Por que esta prioridade**: a pasta vive fora da plataforma e pode mudar sem a plataforma saber. A luminária é
um presente eterno; erro na frente da cliente custa mais do que a falta das fotos.

**Verificação**: cenários 10 e 11 do `verify_389.py` (Drive simulado devolvendo pasta inexistente ou sem
acesso: a resposta pública vem sem galeria e o card do ERP traz o aviso).

**Cenários de aceite**:

1. **Dado** uma tag cuja pasta foi apagada ou deixou de ser pública, **Quando** a cliente abre a página,
   **Então** o menu aparece sem "Fotos da festa" e sem mensagem de erro.
2. **Dado** a mesma tag, **Quando** a equipe abre `/3d/tags`, **Então** o card avisa "As fotos desta luminária
   não estão mais acessíveis no Drive." e oferece trocar o link.
3. **Dado** que a equipe acrescentou fotos na pasta, **Quando** a cliente abre a galeria depois do intervalo de
   atualização, **Então** as fotos novas aparecem sem ninguém mexer no ERP.

---

### História 4 — O Marketing cuida das tags NFC sem ser Artista 3D (Prioridade: P2)

Quem é do Marketing passa a ver "Tags NFC" no menu e a fazer tudo o que o Artista 3D faz na área das tags: gerar
lote, associar tag a evento ou cliente, inserir e trocar vídeo, título, fotos da festa, moldura e abertura da
luminária, e ler os recados que as clientes escrevem. O resto da área 3D (fila de impressão, acervo de peças)
continua só do Artista 3D e do Superadmin.

**Por que esta prioridade**: é o Marketing quem grava os vídeos, tira as fotos e muda as campanhas. Hoje
depende de alguém do 3D ou do Superadmin para colocar no ar.

**Verificação**: cenários 12 a 14 do `verify_389.py` (Marketing lê a lista de tags, salva uma alteração e lê os
recados; Marketing tenta a fila de impressão do 3D e recebe 403 — **deve falhar**); conferência de tela com um
usuário só de Marketing (o menu mostra "Tags NFC" e não mostra o resto do 3D).

**Cenários de aceite**:

1. **Dado** um usuário só com o papel Marketing, **Quando** abre o menu, **Então** vê "Tags NFC" e, em
   `/3d/tags`, consegue fazer tudo o que a tela oferece.
2. **Dado** o mesmo usuário, **Quando** tenta a fila de impressão ou o acervo 3D, **Então** o menu não mostra
   esses itens e a API responde 403.
3. **Dado** um Artista 3D, **Quando** usa a área de tags, **Então** nada mudou para ele.

### Casos de borda

- **Pasta com vídeos, PDFs ou subpastas**: a galeria mostra só as imagens da pasta principal; o resto é ignorado
  (a cliente não é mandada ao Drive).
- **Navegador que pede "permitir vários downloads"**: a página avisa antes, em linguagem simples, que o celular
  pode perguntar se permite salvar vários arquivos e que é só tocar em "Permitir".
- **Foto muito pesada (arquivo cru de câmera)**: baixa normalmente; o andamento mostra que está em curso. A
  equipe é orientada, no aviso, a pôr na pasta as fotos já tratadas.
- **Pasta muito grande (centenas de fotos)**: as miniaturas carregam aos poucos, conforme a cliente rola; a
  página não trava nem baixa tudo de uma vez.
- **Foto que falha ao carregar**: vira o espaço reservado da casa, nunca um quadrado quebrado (Princípio XII.2).
- **Foto na vertical e na horizontal misturadas**: a grade recorta em quadrado; a foto aberta aparece inteira.
- **Drive fora do ar ou lento no momento do acesso**: vale o mesmo da História 3 — sem botão, sem erro; quem já
  abriu a galeria recentemente vê a última lista conhecida.
- **A mesma pasta em duas tags**: permitido (duas luminárias da mesma festa mostram as mesmas fotos).
- **Link colado com espaços, com `?usp=sharing` ou no formato `/drive/u/0/folders/…`**: aceito; o sistema
  guarda só o identificador da pasta.

## Requisitos

### Requisitos funcionais

- **FR-001**: A página pública da luminária DEVE mostrar o botão "Fotos da festa" quando, e só quando, a tag
  está ativa, tem uma pasta cadastrada e essa pasta tem ao menos uma foto acessível.
- **FR-002**: A galeria DEVE abrir dentro da própria página, no visual da luminária, com grade de miniaturas,
  foto em tela cheia, navegação entre fotos e "Baixar foto" em cada uma.
- **FR-003**: Nenhuma foto, nem miniatura, pode ser gravada no disco do servidor. O caminho preferido é a foto
  ir do Google direto para o navegador da cliente. Se o plano provar que o download no celular sem sair da
  página exige passar pelo servidor, ela passa em fluxo, sem ser gravada, e o plano mede o custo de banda.
- **FR-004**: A plataforma DEVE guardar só o identificador da pasta (e o necessário para mostrar a situação no
  ERP); a lista de fotos é lida do Drive e pode ficar em memória por um intervalo curto.
- **FR-005**: A galeria DEVE permitir escolher várias fotos (uma a uma ou "Marcar todas") e baixá-las sem sair da
  página, cada uma como arquivo separado, depois de uma confirmação que diz quantos arquivos serão salvos, com
  andamento, "Parar" e "Tentar novamente" para as que falharem. A cliente NUNCA é mandada ao Google Drive: não
  há link, botão nem tela do Drive na página pública.
- **FR-006**: O ERP DEVE permitir colar, trocar e remover o link da pasta no card da tag em `/3d/tags`,
  conferindo a pasta na hora de salvar e dizendo quantas fotos encontrou ou por que não funciona.
- **FR-007**: Remover as fotos da luminária NUNCA DEVE apagar, mover ou alterar nada no Drive. A integração com
  o Drive é só de leitura.
- **FR-008**: Pasta que deixou de ser acessível DEVE sumir da página pública sem mensagem de erro e DEVE gerar
  aviso no card da tag no ERP.
- **FR-009**: A resposta pública para código inexistente ou tag desativada DEVE continuar idêntica à de hoje
  (sem pista de que o código existe), com ou sem pasta cadastrada.
- **FR-010**: Toda a área de tags NFC — leitura e escrita em `/api/3d/nfc*`, a tela `/3d/tags` e o item "Tags
  NFC" do menu, incluindo vídeos, moldura, abertura, recados da cliente e a pasta de fotos — DEVE aceitar
  Artista 3D, Marketing e Superadmin. O resto da área 3D (fila de impressão, acervo) NÃO muda: segue só
  Artista 3D e Superadmin.
- **FR-011**: A página pública DEVE seguir o Princípio X (sem rolagem lateral de 320 a 430px, toque ≥ 44px) e o
  XI (transições do Framer Motion, respeitando `prefers-reduced-motion`).
- **FR-012**: O aviso à equipe depois do deploy (skill `manto-novidades`) DEVE explicar a mecânica, e não só a
  novidade: (1) as fotos ficam numa pasta do Drive, não na plataforma; (2) a pasta precisa estar como
  "qualquer pessoa com o link"; (3) onde colar o link (`/3d/tags`, card da tag); (4) apagar, mover ou fechar a
  pasta tira as fotos da luminária da cliente; (5) foto nova colocada na pasta aparece sozinha; (6) não usar
  no nome da pasta o nome completo da criança; (7) a cliente vê e baixa tudo na página da luminária, sem
  precisar abrir o Drive; (8) pôr na pasta as fotos já tratadas, não o arquivo cru da câmera; (9) o Marketing
  passa a ter "Tags NFC" no menu e cuida de vídeos, fotos e recados sem depender do 3D.

### Entidades

- **Entrega "fotos" da tag** (`nfc_tag_deliveries`, `kind` novo para a pasta de fotos): uma linha por tag, com o
  link da pasta em `link_url`, título opcional e ativa ou não. Nenhuma tabela nova; o plano confirma se o
  identificador da pasta e a última situação conferida cabem nas colunas que existem ou pedem migration aditiva.
- **Foto da galeria**: não é guardada. É o que o Drive devolve na hora (nome, identificador, largura e altura
  quando houver), servido à página pública.

### RBAC

- Escrita: endpoint(s) de salvar e remover a pasta da tag sob `/api/3d/nfc/<id>/…` — papéis: Artista 3D,
  Marketing e Superadmin.
- **Todos os endpoints existentes de `/api/3d/nfc*`** (`nfc_read.py` e `nfc_write.py`: lista, lote, PATCH da tag,
  entregas, mídia de prévia, reprocessar, moldura, abertura, recados e "lidos") passam de Artista 3D/Superadmin
  para Artista 3D/Marketing/Superadmin. `impressoes3d_read.py`/`impressoes3d_write.py` (fila e acervo) não
  mudam. Linhas na tabela de `docs/01` §4.3; menu em `frontend/apps/internal/src/lib/navigation.tsx`.
- Leitura pública: a lista de fotos sai pela resolução pública da tag (`/api/nfc/<code>`) ou por endpoint
  público irmão, sem login, com a mesma regra de tag ativa e sem revelar se o código existe.

## Verificação (`verify_389.py`)

Arquivo: `specs/389-fotos-da-luminaria/verify_389.py`, contra `manto_local` (`DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por `POST /api/auth/login`; escrita
conferida por conexão separada; limpeza no `finally`. **A leitura do Drive é simulada** em todos os cenários: o
verify não depende de rede nem de pasta real. A prova com pasta real é a conferência de tela.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | tag ativa + pasta com fotos (Drive simulado) | resposta pública traz a galeria, na ordem da pasta | não |
| 2 | tag ativa sem pasta | resposta pública sem galeria, igual a hoje | não |
| 3 | tag desativada com pasta / código inexistente | respostas idênticas, sem galeria | não |
| 4 | pasta com imagens, vídeo, PDF e subpasta | galeria só com as imagens | não |
| 5 | salvar link de pasta em três formatos | os três guardam o mesmo identificador | não |
| 6 | salvar link de arquivo, de documento e de outro site | 400 com o campo e a mensagem | não |
| 7 | salvar pasta restrita / pasta sem imagem | 400 com a explicação | não |
| 8 | remover as fotos | galeria some; nenhuma chamada de escrita ao Drive | não |
| 9 | papel sem permissão (ex.: Comercial) tenta salvar | 403, nada gravado | **sim** |
| 10 | pasta passou a falhar no Drive | resposta pública sem galeria e sem erro | não |
| 11 | mesma situação, vista no ERP | card traz o aviso de pasta inacessível | não |
| 12 | usuário só Marketing: lista de tags, salva a pasta, lê recados | 200 nos três | não |
| 13 | usuário só Marketing tenta a fila de impressão/acervo 3D | 403 | **sim** |
| 14 | resposta pública nunca traz endereço do Drive para a cliente abrir | sem link de pasta no payload | não |
| 15 | baixar uma foto da pasta | arquivo inteiro em fluxo, `attachment` com o nome da foto | não |
| 16 | baixar arquivo que não está na pasta da tag (ou de tag desativada) | 404 genérico | **sim** |
| 17 | limpeza | tags descartáveis (entregas em cascata) e usuários apagados (`roles.clear()` antes do usuário) | — |

*Os cenários 15 e 16 entraram no plano (download pelo servidor, research R2); a tabela foi alinhada ao
`verify_389.py` na implementação.*

O papel MARKETING não vem semeado no `manto_local` (nota da 170): o verify cria e remove o que precisar.

Conferência de tela: `/nfc/<code>` em viewport mobile 375×812 e 320 de largura, com uma pasta real de teste do
Drive da Manto (galeria, foto aberta, baixar uma, escolher várias, marcar todas, confirmação, andamento, parar,
tag sem pasta); `/3d/tags` no desktop (colar, mensagem de fotos encontradas, recusa, remover) e com um usuário só
de Marketing (menu). No aparelho real, o dono baixa uma seleção num Android e num iPhone.

## Critérios de sucesso

- **SC-001**: A cliente chega da luminária a uma foto aberta em tela cheia em até 3 toques.
- **SC-002**: A primeira fileira de miniaturas aparece em até 3 segundos numa conexão 4G comum.
- **SC-003**: O espaço em disco do servidor não cresce com nenhuma foto, em nenhuma quantidade de galerias.
- **SC-004**: A equipe cadastra as fotos de uma festa em menos de 1 minuto, do link copiado no Drive ao
  "fotos encontradas".
- **SC-005**: Em nenhum caso a cliente vê uma galeria vazia ou uma mensagem de erro por causa da pasta.
- **SC-006**: A cliente baixa as fotos que escolheu em até 4 toques depois de abrir a galeria (escolher, marcar,
  baixar, confirmar), sem nunca sair da página da luminária.
- **SC-007**: O Marketing coloca vídeo e fotos numa luminária sem pedir ajuda a ninguém do 3D.

## Fora de escopo

- Subir fotos pela plataforma, editar, recortar ou escolher quais fotos aparecem (a escolha é o que está na
  pasta).
- Vídeos da festa na galeria (os vídeos da Manto continuam na mensagem especial).
- Baixar tudo num único .zip (decisão do dono em 16/12: cada foto separada).
- Dar ao Marketing a fila de impressão ou o acervo 3D.
- Fotos no portal da cliente, no e-mail ou em outra página que não a da luminária.
- Os vários vídeos e o menu "Recados especiais" (backlog `5a`, outra feature; quando vier, o menu da luminária
  terá os dois).
- Criar a pasta ou mudar o compartilhamento dela pela plataforma.

## Docs a atualizar

`docs/01` (contrato do endpoint novo, `kind` novo de `nfc_tag_deliveries`, RBAC de todo `/api/3d/nfc*` em
§4.3), `docs/00` §4 (RBAC: Marketing nas tags NFC), `docs/02` (página pública `/nfc/<code>`, card da tag e menu
de `/3d/tags`), `docs/03` (entrada no topo),
`docs/regras-de-negocio/demais-dominios.md` (Impressões 3D: a galeria lê o Drive e nunca escreve nele), nota
nova em `docs/decisoes/` ("Fotos da luminária ficam no Drive; a plataforma guarda só o link" — complementa
[arquivos no disco do backend](../../docs/decisoes/2026-06-24-arquivos-no-disco-do-backend.md)), `docs/05` se
ficar dívida (por exemplo, a dependência de a pasta seguir pública).

Lidos antes desta spec: `docs/regras-de-negocio/demais-dominios.md` (Impressões 3D) · decisão
[arquivos no disco do backend](../../docs/decisoes/2026-06-24-arquivos-no-disco-do-backend.md) ·
`specs/297-nfc-moldura-e-menu/spec.md` · backlog `docs/backlog/5a-luminaria-recados-e-varios-videos.md` ·
`app/models.py` (`NfcTag`, `NfcTagDelivery`) · `app/backup_drive.py` (acesso ao Drive pela conta de serviço).

## Premissas

- **A pasta é da tag, não do evento.** No `manto_local`, nenhum evento tem mais de uma tag (19 eventos, 19 tags
  com evento, 1 tag de cliente direta); ligar à tag cobre também a luminária de brinde sem evento.
- **Uma pasta por tag.** Trocar o link substitui a anterior.
- **Ordem das fotos = ordem do nome do arquivo na pasta.** Quem quer outra ordem renomeia no Drive.
- **Leitura pela conta de serviço que já existe** (a mesma do backup e do Sheets), só com permissão de leitura
  na chamada; nenhuma credencial nova, nenhuma variável de ambiente nova. Se a conta de serviço não conseguir
  listar pasta compartilhada só por link, o plano decide entre pedir que a pasta seja compartilhada com ela ou
  outro caminho de leitura, e a mensagem do ERP (História 2) muda junto.
- **Atualização da lista**: a lista de fotos fica em memória por cerca de 10 minutos; foto nova aparece em até
  esse intervalo.
- **Download de vários arquivos no celular** é o ponto técnico mais incerto: navegadores tratam diferente
  (Chrome pede "permitir vários downloads", o iPhone salva em Arquivos ou oferece "Salvar imagem"). O plano
  pesquisa e escolhe o caminho que, em cada aparelho, salva sem sair da página; se no iPhone a folha de
  compartilhar ("Salvar N imagens" na galeria do celular) for o caminho mais simples, ela vale como "baixar".
- **Marketing nas tags inclui os recados da cliente.** A premissa da D6 ("só Artista 3D e Superadmin leem
  recados") muda por esta resposta do dono; o backlog `5a` herda a mudança.
- **"Mudar as campanhas"** citado pelo dono = o que a luminária anuncia (abertura, moldura e a campanha que a
  página mostra, como a do Papai Noel na 355), tudo dentro de `/api/3d/nfc*` ou da resolução pública. Se o plano
  achar configuração de campanha da luminária fora dessa área, ela entra no mesmo RBAC.
- **Privacidade**: quem tem o link da luminária vê as fotos, o mesmo nível de hoje para o vídeo. As fotos são da
  festa da própria cliente; a equipe evita o nome completo da criança no nome da pasta e dos arquivos.
- **Custo**: as fotos ocupam o Drive da Manto (Google Workspace), onde o marketing já guarda o material; a
  plataforma não paga armazenamento (e só paga banda se a FR-003 cair no caminho em fluxo).
- **Texto da página pública** no tom lúdico e claro da constituição §XV ("Fotos da festa", "Baixar foto",
  "Escolher fotos", "Marcar todas", "Baixar 12 fotos"); a palavra "Drive" não aparece para a cliente. No ERP,
  tom operacional.
