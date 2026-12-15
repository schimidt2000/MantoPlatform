# Feature 389 — Fotos da festa na luminária: a galeria abre na página, as fotos moram no Drive

**Branch**: `389-fotos-da-luminaria` (da `main` em `d3e9125a`) · **Created**: 2026-12-14 · **Status**: Rascunho ·
**Migration**: nenhuma prevista (a entrega nova cabe em `nfc_tag_deliveries`, que já tem `kind` e `link_url`
desde a 261; o plano confirma) · **Nível**: 1 (feature: endpoint novo, leitura de serviço externo e duas SPAs,
o ERP e a página pública) — constituição, Princípio VI

**Input**: pedido do dono em 14/12/2026, por voz, e a escolha da opção 2 ("galeria dentro da própria página") no
mesmo dia.

## O pedido, nas palavras do dono

> No link da luminária, eu gostaria que fosse possível eu colocar algumas fotos. Por exemplo, eu fui lá, tirei
> foto, a minha equipe de marketing estava lá, e eu queria disponibilizar algumas fotos para as pessoas. Acho
> que a melhor forma seria com um link do Google Drive. Só que seria legal se ela conseguisse pré-visualizar
> por lá e baixar por lá, só que eu não gostaria que as fotos ficassem armazenadas por lá, para não pesar no
> nosso armazenamento e não deixar mais caro.

E, ao escolher o caminho:

> De fato gostaria de fazer da forma 2, galeria dentro da própria página. É importante, quando for avisar a
> equipe, explicar como funciona essa mecânica.

O que existe hoje: a página pública da luminária (`/nfc/<code>`, features 255, 261 e 297) mostra a mensagem
especial em vídeo, Spotify e Instagram. Não há lugar para fotos. As fotos da festa ficam no Drive da Manto e,
quando chegam à cliente, chegam soltas pelo WhatsApp.

## A mecânica, em uma frase

As fotos ficam numa pasta do Google Drive, compartilhada como "qualquer pessoa com o link". A equipe cola o
link da pasta na tag da luminária, no ERP. A página da luminária passa a ter o botão "Fotos da festa", que
abre uma galeria dentro da própria página. Cada foto vai do Google direto para o celular da cliente. A
plataforma guarda só o endereço da pasta: nenhuma foto passa pelo disco do servidor nem fica guardada nele.

## Cenários e Verificação

### História 1 — A cliente vê e baixa as fotos da festa sem sair da luminária (Prioridade: P1) 🎯

A cliente encosta o celular na luminária. No menu, além da mensagem especial, aparece "Fotos da festa". Ela
toca e vê uma grade de miniaturas no mesmo visual da página (céu noturno, estrela acesa). Toca numa foto e ela
abre grande, com setas ou gesto de deslizar para a próxima. Em cada foto há "Baixar foto", que salva a imagem
na qualidade original. No fim da galeria há o caminho para abrir a pasta inteira no Drive.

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
6. **Dado** alguém sem papel de cuidar das tags, **Quando** tenta salvar o link pela API, **Então** recebe 403 e
   nada muda.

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

### Casos de borda

- **Pasta com vídeos, PDFs ou subpastas**: a galeria mostra só as imagens da pasta principal; o resto fica
  acessível pelo "Abrir a pasta no Drive".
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
- **FR-003**: As fotos DEVEM ir do Google direto para o navegador da cliente. Nenhuma foto, nem miniatura,
  pode ser gravada no disco do servidor ou passar por ele.
- **FR-004**: A plataforma DEVE guardar só o identificador da pasta (e o necessário para mostrar a situação no
  ERP); a lista de fotos é lida do Drive e pode ficar em memória por um intervalo curto.
- **FR-005**: A galeria DEVE oferecer "Abrir a pasta no Drive" para quem quiser baixar tudo de uma vez ou ver o
  que não é foto. [NEEDS CLARIFICATION: "baixar todas" — basta o atalho para o Drive (que já tem "Baixar
  tudo" em .zip), ou o botão deve baixar todas sem sair da página?]
- **FR-006**: O ERP DEVE permitir colar, trocar e remover o link da pasta no card da tag em `/3d/tags`,
  conferindo a pasta na hora de salvar e dizendo quantas fotos encontrou ou por que não funciona.
- **FR-007**: Remover as fotos da luminária NUNCA DEVE apagar, mover ou alterar nada no Drive. A integração com
  o Drive é só de leitura.
- **FR-008**: Pasta que deixou de ser acessível DEVE sumir da página pública sem mensagem de erro e DEVE gerar
  aviso no card da tag no ERP.
- **FR-009**: A resposta pública para código inexistente ou tag desativada DEVE continuar idêntica à de hoje
  (sem pista de que o código existe), com ou sem pasta cadastrada.
- **FR-010**: Cadastrar e remover a pasta DEVE seguir o RBAC das tags NFC. [NEEDS CLARIFICATION: hoje só Artista
  3D e Superadmin cuidam das tags. O Marketing, que tira as fotos, também deve poder colar o link?]
- **FR-011**: A página pública DEVE seguir o Princípio X (sem rolagem lateral de 320 a 430px, toque ≥ 44px) e o
  XI (transições do Framer Motion, respeitando `prefers-reduced-motion`).
- **FR-012**: O aviso à equipe depois do deploy (skill `manto-novidades`) DEVE explicar a mecânica, e não só a
  novidade: (1) as fotos ficam numa pasta do Drive, não na plataforma; (2) a pasta precisa estar como
  "qualquer pessoa com o link"; (3) onde colar o link (`/3d/tags`, card da tag); (4) apagar, mover ou fechar a
  pasta tira as fotos da luminária da cliente; (5) foto nova colocada na pasta aparece sozinha; (6) não usar
  no nome da pasta o nome completo da criança.

### Entidades

- **Entrega "fotos" da tag** (`nfc_tag_deliveries`, `kind` novo para a pasta de fotos): uma linha por tag, com o
  link da pasta em `link_url`, título opcional e ativa ou não. Nenhuma tabela nova; o plano confirma se o
  identificador da pasta e a última situação conferida cabem nas colunas que existem ou pedem migration aditiva.
- **Foto da galeria**: não é guardada. É o que o Drive devolve na hora (nome, identificador, largura e altura
  quando houver), servido à página pública.

### RBAC

- Escrita: endpoint(s) de salvar e remover a pasta da tag sob `/api/3d/nfc/<id>/…` — papéis: Artista 3D e
  Superadmin (mais Marketing se a FR-010 disser que sim); linha na tabela de `docs/01` §4.3.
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
| 12 | limpeza | entregas e usuários descartáveis apagados (`roles.clear()` antes do usuário) | — |

Conferência de tela: `/nfc/<code>` em viewport mobile 375×812 e 320 de largura, com uma pasta real de teste do
Drive da Manto (galeria, foto aberta, baixar, abrir no Drive, tag sem pasta); `/3d/tags` no desktop (colar,
mensagem de fotos encontradas, recusa, remover).

## Critérios de sucesso

- **SC-001**: A cliente chega da luminária a uma foto aberta em tela cheia em até 3 toques.
- **SC-002**: A primeira fileira de miniaturas aparece em até 3 segundos numa conexão 4G comum.
- **SC-003**: O espaço em disco do servidor não cresce com nenhuma foto, em nenhuma quantidade de galerias.
- **SC-004**: A equipe cadastra as fotos de uma festa em menos de 1 minuto, do link copiado no Drive ao
  "fotos encontradas".
- **SC-005**: Em nenhum caso a cliente vê uma galeria vazia ou uma mensagem de erro por causa da pasta.

## Fora de escopo

- Subir fotos pela plataforma, editar, recortar ou escolher quais fotos aparecem (a escolha é o que está na
  pasta).
- Vídeos da festa na galeria (seguem pelo "Abrir a pasta no Drive"; os vídeos da Manto continuam na mensagem
  especial).
- Fotos no portal da cliente, no e-mail ou em outra página que não a da luminária.
- Os vários vídeos e o menu "Recados especiais" (backlog `5a`, outra feature; quando vier, o menu da luminária
  terá os dois).
- Criar a pasta ou mudar o compartilhamento dela pela plataforma.

## Docs a atualizar

`docs/01` (contrato do endpoint novo, `kind` novo de `nfc_tag_deliveries`, linha de RBAC em §4.3), `docs/02`
(página pública `/nfc/<code>` e card da tag em `/3d/tags`), `docs/03` (entrada no topo),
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
- **Privacidade**: quem tem o link da luminária vê as fotos, o mesmo nível de hoje para o vídeo. As fotos são da
  festa da própria cliente; a equipe evita o nome completo da criança no nome da pasta e dos arquivos.
- **Custo**: as fotos ocupam o Drive da Manto (Google Workspace), onde o marketing já guarda o material; a
  plataforma não paga armazenamento nem banda por elas.
- **Texto da página pública** no tom lúdico e claro da constituição §XV ("Fotos da festa", "Baixar foto",
  "Abrir a pasta no Drive"); no ERP, tom operacional.
