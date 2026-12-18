# Feature 392 — Avisar grupo: uma imagem do evento para colar no WhatsApp da equipe

**Branch**: `392-avisar-grupo` (da `main`) · **Created**: 2026-12-18 · **Status**: Pronta na branch (18/12), sem push ·
**Migration**: uma tabela nova (aditiva) · **Nível**: 1 (feature) — constituição, Princípio VI

**Input**: pedido do dono: "Botão 'Avisar grupo' no evento: monta uma imagem para copiar e colar no
WhatsApp da equipe, com personagens, data, local e descrição por padrão, e figurino como adicional
(foto grande da ficha ou do catálogo, escolhida por personagem), mais observações livres. O aviso fica
salvo no evento, visível para todos."

## O pedido, nas palavras do dono *(obrigatório)*

> "Dá uma lida nesses grupos e veja que normalmente, quando minha mãe passa, por exemplo, entrou esse
> evento, costuma vir perguntas, qual que é o figurino? E nas prints, às vezes tá aparecendo o valor
> também. Eu queria um botão, tipo, avisar grupo. Vai pro Ctrl+C dela uma imagem que vai explicar tudo:
> quais são os personagens, qual o figurino […] mais ou menos como exportar elenco, que marca o que
> aparece. Já vem um padrão, que são todos os personagens, a data, o local, a descrição, e mostrar o
> figurino é um adicional. […] Ela pode editar qual está selecionado, e é importante ter uma
> visualização meio grande da foto da ficha, para explicitar qual é corretamente. Ou a ficha, ou a foto
> do catálogo do personagem individual."
>
> "Não só do figurino. Às vezes ela quer avisar o Casting que essa pessoa precisa ser uma pessoa
> específica ou ter uma característica diferente. Ela monta essa mensagem e isso fica salvo no
> evento. E pode escrever observações, por exemplo, é esse figurino, mas tem uma mudança. Tudo vai
> numa imagem só para o grupo, e essas informações ficam salvas no evento de uma forma visível, fácil
> para todo mundo entender."

**O que os grupos mostram hoje (lidos em 18/12/2026: MANTO - CASTING, * FIGURINOS *, Manto Produções
e um grupo de evento):**

- A Thays (Comercial) posta uma **captura da tela inteira do evento na plataforma** com "Entrou para
  dia 13/12, bjos". A captura sai minúscula e carrega as etiquetas de contrato/pagamento e o painel
  "Resumo para WhatsApp", que traz **nome, CPF, e-mail e telefone da cliente** — a descrição do
  Google é o formulário de pré-contrato.
- Logo depois vêm as perguntas: "quais os personagens do circo?", "É show?", "a galinha pode ser
  qualquer uma ou tem alguma específica?", "para o Salesiano qual Papai Noel vai? Rubi e esmeralda ou
  vai trocar?", "o papai é o tradicional, certo?", "Kylo ou Darth?" (o contrato dizia um e a ficha
  marcava outro), "precisamos de referências de qual figurino de Natal foi vendido, consegue mandar
  imagens?".
- Mudanças chegam do mesmo jeito: "Saiu Papai Noel, entrou a Cinderella", "Aumentou mais 2
  personagens", "Mudou o horário", "entrou um Papai Noel, de preferência Dornelles", "casa cheia de
  câmeras, precisa chegar pronto".
- O grupo de cada evento nasce com um recorte do Google Agenda, com o endereço cheio de `*Número:*`
  `*Complemento:*`.

## Cenários e Verificação *(obrigatório)*

### História 1 — Montar o aviso e copiar a imagem (Prioridade: P1)

No evento, a Thays clica em **Avisar grupo**. Abre uma janela com a prévia da imagem já montada no
padrão: um título ("Entrou evento"), os personagens (com quantidade quando repete), data com dia da
semana e horário, local legível e um texto "Sobre o evento" tirado da descrição **sem** os dados da
cliente. Ela marca ou desmarca cada bloco, edita o título e o texto, e clica **Copiar imagem**. A
imagem vai para a área de transferência; ela cola no grupo do WhatsApp. No celular, **Compartilhar**
abre direto o WhatsApp com a imagem.

**Por que esta prioridade**: tira a captura da tela (que vaza valor e dado da cliente) e responde de
uma vez "quais personagens", "quando" e "onde".

**Verificação**: cenários 1, 2 e 6 do `verify_392.py` (opções do aviso sem dinheiro nem dado pessoal;
texto padrão limpo) + conferência da tela.

**Cenários de aceite**:

1. **Dado** um evento com 2 Papai Noel e 1 Grinch, **Quando** abro Avisar grupo, **Então** a prévia
   mostra "2× Papai Noel" e "Grinch", a data como "Domingo, 20/12 · 13:00–14:00" e o local sem
   `*Número:*`.
2. **Dado** uma descrição com o bloco "INFORMAÇÕES PARA PRÉ-CONTRATO" (nome, CPF, e-mail, WhatsApp),
   **Quando** o texto "Sobre o evento" é montado, **Então** nenhum CPF, e-mail, telefone ou "R$" entra
   no texto padrão.
3. **Dado** que digitei "R$ 300" numa observação, **Quando** olho a prévia, **Então** aparece o
   aviso "Este texto tem valor em dinheiro. A imagem vai para a equipe toda." e o botão de copiar
   segue disponível (a decisão é dela).
4. **Dado** um navegador que não deixa copiar imagem, **Quando** clico Copiar imagem, **Então** a
   imagem é baixada e a mensagem diz "Não foi possível copiar a imagem. Ela foi baixada para você
   enviar pelo WhatsApp.".

---

### História 2 — Figurino de cada personagem, com foto grande (Prioridade: P1)

Ela liga o bloco **Figurino**. Para cada personagem aparece a foto sugerida: a ficha de figurino
ligada à vaga; sem ficha ligada, a ficha com o mesmo nome; sem ficha, a foto individual do catálogo.
Ao tocar na foto, ela abre grande (tela cheia) para conferir. Ela pode trocar a fonte: **Ficha**,
**Catálogo**, **Outra ficha** (busca em todas as fichas: "Papai Noel Russo" no lugar do
"tradicional") ou **Sem foto**. Na imagem final cada personagem sai com sua foto grande e o nome da
ficha.

**Por que esta prioridade**: é a pergunta que mais aparece no grupo do Figurino ("qual Papai Noel
vai?", "Kylo ou Darth?") e o dono pediu a visualização grande para não haver dúvida.

**Verificação**: cenários 1 e 3 do `verify_392.py` (sugestão de ficha por vínculo, por nome e foto do
catálogo) + conferência da tela.

**Cenários de aceite**:

1. **Dado** uma vaga ligada a uma ficha com foto, **Quando** ligo Figurino, **Então** a foto dessa
   ficha vem marcada.
2. **Dado** uma vaga sem ficha ligada, mas com ficha de mesmo nome (sem acento e caixa), **Quando**
   ligo Figurino, **Então** essa ficha vem marcada.
3. **Dado** um personagem sem ficha e com foto individual no catálogo, **Quando** ligo Figurino,
   **Então** a foto do catálogo vem marcada.
4. **Dado** que escolhi "Outra ficha" e busquei "russo", **Quando** seleciono "Papai Noel Russo",
   **Então** a prévia troca a foto e o nome da ficha; o vínculo da vaga não muda.

---

### História 3 — Observações para o Casting e o Figurino (Prioridade: P1)

Na mesma janela ela escreve uma **observação geral** ("casa cheia de câmeras, precisa chegar pronto")
e, por personagem, uma **observação** ("tem que ser o Dornelles", "é este figurino, mas com a saia
vermelha"). As observações saem na imagem, em destaque, ao lado do personagem.

**Por que esta prioridade**: o dono disse "não só do figurino"; é o pedido de pessoa específica e de
mudança no figurino.

**Verificação**: cenário 4 do `verify_392.py` (observações gravadas e devolvidas).

**Cenários de aceite**:

1. **Dado** uma observação no Papai Noel, **Quando** copio a imagem, **Então** a observação aparece
   junto do Papai Noel, não solta no fim.

---

### História 4 — O aviso fica salvo no evento (Prioridade: P1)

Ao copiar (ou ao clicar **Salvar aviso**), o aviso é gravado no evento. Na aba Resumo do evento,
no topo, aparece o painel **Aviso para a equipe** com o último aviso: título, quem enviou e quando,
observação geral, e cada personagem com a foto escolhida e a observação. Todo mundo que abre o evento
vê o painel. Os avisos anteriores ficam numa lista recolhida. Abrir Avisar grupo de novo começa do
último aviso salvo (ela ajusta e reenvia: "Saiu Papai Noel, entrou a Cinderella").

**Por que esta prioridade**: "essas informações ficam salvas no evento, de uma forma visível". Quem
não estava no grupo (ou chegou depois) encontra no evento.

**Verificação**: cenários 4, 5 e 7 do `verify_392.py`.

**Cenários de aceite**:

1. **Dado** um aviso salvo, **Quando** alguém do Casting abre o evento, **Então** vê o painel com o
   aviso, as fotos e as observações.
2. **Dado** dois avisos salvos, **Quando** abro o evento, **Então** o painel mostra o mais novo e
   "1 aviso anterior" recolhido.
3. **Dado** um usuário sem papel de edição de evento, **Quando** tenta gravar um aviso pela API,
   **Então** recebe 403 e nada é gravado.

### Casos de borda

- Evento sem personagem (ensaio, evento só de coordenação): o bloco Personagens some; o resto
  funciona.
- Foto de ficha antiga que é link do Google Drive: não é possível desenhar no canvas (origem
  externa); a imagem sai com o quadro "Foto indisponível" e o nome da ficha, e a janela avisa.
- Personagem repetido (2× Papai Noel) com fichas diferentes em cada vaga: uma linha por ficha
  distinta; mesmo personagem com a mesma ficha agrupa com "2×".
- Evento cancelado (somente consulta): o botão não aparece; o painel salvo continua visível.
- Título do evento mudou depois do aviso: o painel mostra o aviso como foi enviado (é um registro),
  e o botão reabre com os personagens atuais do evento, mantendo as observações de quem continua.
- Muitos personagens com figurino (6+): a imagem cresce em altura; fotos em grade de 2 colunas.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: O menu de ações do evento DEVE ter **Avisar grupo** para quem edita o evento (Casting,
  Figurino, Comercial, Financeiro, Superadmin — o mesmo `can_edit_event`), fora de evento cancelado.
- **FR-002**: A janela DEVE montar a prévia da imagem em tempo real, com os blocos: Título,
  Personagens, Data e horário, Local, Sobre o evento, Observação geral, Figurino. Ligados por padrão:
  Título, Personagens, Data e horário, Local, Sobre o evento. Figurino desligado por padrão.
- **FR-003**: O título DEVE vir "Entrou evento" e ser editável, com atalhos "Entrou evento",
  "Mudança no evento" e "Lembrete".
- **FR-004**: O texto "Sobre o evento" DEVE vir da descrição do evento em texto puro, sem o bloco do
  formulário de pré-contrato e sem linha com CPF, e-mail, telefone ou valor em reais; é editável.
- **FR-005**: O local DEVE sair legível: sem os rótulos `*Rua:*`/`*Número:*` do formulário e sem
  asteriscos.
- **FR-006**: Para cada personagem, a sugestão de figurino DEVE seguir a ordem: ficha ligada à vaga
  com foto → ficha de mesmo nome normalizado com foto → foto individual do catálogo
  (`CatalogCharacter.photo_url`, achada pela ficha ou pelo nome normalizado) → foto do item avulso
  do catálogo → sem foto.
- **FR-007**: A escolha de cada personagem DEVE poder ser trocada entre Ficha, Catálogo, Outra ficha
  (busca por nome em todas as fichas) e Sem foto, sem alterar o vínculo da vaga.
- **FR-008**: Toda foto na janela DEVE abrir em tela cheia ao toque.
- **FR-009**: DEVE haver observação geral e observação por personagem, em texto livre, que saem na
  imagem junto do que descrevem.
- **FR-010**: A imagem NUNCA DEVE conter cachê, preço, BV, pagamento ou situação de contrato; o
  servidor não entrega nenhum desses dados às opções do aviso. Texto digitado com "R$" mostra um
  aviso na janela.
- **FR-011**: **Copiar imagem** DEVE pôr a imagem PNG na área de transferência; se o navegador
  recusar, a imagem é baixada e a mensagem diz isso. No celular, **Compartilhar** usa o
  compartilhamento do aparelho.
- **FR-012**: Copiar ou compartilhar DEVE gravar o aviso no evento (autor, data e conteúdo);
  **Salvar aviso** grava sem copiar.
- **FR-013**: O detalhe do evento DEVE mostrar a todos que abrem o evento o painel **Aviso para a
  equipe** no topo das abas Resumo e Produção (onde o Casting e o Figurino trabalham), com o último
  aviso e os anteriores recolhidos. A imagem traz também o nome do evento, abaixo do título.
- **FR-014**: Reabrir Avisar grupo DEVE começar do último aviso salvo, com os personagens atuais do
  evento.
- **FR-015**: Excluir o evento DEVE apagar os avisos junto (tabela sem cascade —
  `_clear_event_side_tables`).

### Entidades

- **EventGroupNotice** (`event_group_notices`): `id`, `event_id` (FK `calendar_events`), `payload`
  (JSON: título, blocos ligados, texto "Sobre o evento", observação geral, lista de personagens com
  nome, quantidade, fonte da foto, `figurino_sheet_id`/nome da ficha, URL da foto e observação),
  `created_by_user_id` (FK `users`, nulo se o usuário sair), `created_at`. Migration à mão, aditiva.

### RBAC

- `GET /api/events/<id>/aviso-grupo` (opções: personagens, sugestões de foto, texto limpo, último
  aviso) — quem edita o evento (`can_edit_event`); sem dinheiro.
- `POST /api/events/<id>/aviso-grupo` (grava) — quem edita o evento; evento cancelado → 409.
- `GET /api/events/<id>` passa a trazer `avisos_grupo` (todos os papéis que já abrem o detalhe).
- A busca de "Outra ficha" usa o `GET /api/figurino` existente.

## Verificação (`verify_392.py`) *(obrigatório — Princípio VIII)*

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Comercial lê as opções de um evento com vaga ligada a ficha, vaga sem ficha com ficha de mesmo nome e personagem só no catálogo | sugestões na ordem do FR-006; URLs de foto preenchidas | não |
| 2 | Opções de evento com descrição de pré-contrato | texto padrão sem CPF, e-mail, telefone, "R$"; local sem `*Número:*` | não |
| 3 | Payload das opções | nenhuma chave de dinheiro (`cache`, `price`, `valor`, `bv`, `pag`) em lugar nenhum | não |
| 4 | Comercial grava aviso com observações | 201; conferido por conexão separada; autor e conteúdo certos | não |
| 5 | Casting abre o detalhe | `avisos_grupo` traz o aviso gravado, mais novo primeiro | não |
| 6 | Payload inválido (sem título, observação acima do limite) | 400 com `fields` | não |
| 7 | Talento/usuário sem papel de edição grava | 403, nada gravado | **sim** |
| 8 | Evento cancelado | 409 | **sim** |
| 9 | Limpeza | avisos, usuários e dados de teste apagados | — |

Conferência de tela: evento real no Browser pane (desktop e 390px): abrir Avisar grupo, ligar
Figurino, abrir foto grande, trocar por Outra ficha, escrever observações, copiar, conferir o painel.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Do clique em Avisar grupo até a imagem copiada, no padrão, em menos de 15 segundos.
- **SC-002**: Nenhuma imagem gerada contém valor em dinheiro ou dado pessoal da cliente sem que a
  pessoa tenha digitado.
- **SC-003**: Num evento com figurino, a imagem responde "quais personagens, quando, onde e qual
  figurino" sem pergunta de volta no grupo.
- **SC-004**: Qualquer pessoa que abre o evento encontra o último aviso sem procurar no WhatsApp.

## Fora de escopo

- Enviar ao WhatsApp automaticamente (o envio continua manual: colar no grupo).
- Mudar o vínculo de ficha da vaga a partir do aviso (Outra ficha vale só para o aviso).
- Editar ou excluir aviso já salvo (é registro do que foi enviado; um novo aviso substitui na tela).
- Aviso automático quando o evento muda (a 339 já avisa o Casting por outro caminho).

## Docs a atualizar

`docs/01` (tabela nova, endpoints, RBAC §4.3), `docs/02` (janela e painel do evento), `docs/03`
(entrada no topo), `docs/regras-de-negocio/agenda-e-eventos.md` (aviso ao grupo: o que entra, o que
nunca entra), nota em `docs/decisoes/` (imagem gerada no navegador, sem biblioteca).

Lidos antes desta spec: `docs/regras-de-negocio/agenda-e-eventos.md` (arquivos, exclusão) ·
decisões de agenda do `docs/decisoes/README.md` (Google manda no elenco; nenhuma toca este fluxo).

## Premissas

- "Minha mãe" é a Thays Regina (Comercial), que posta "Entrou para dia…" no Manto Produções.
- O grupo de destino não muda o conteúdo: a mesma imagem serve ao Casting, ao Figurino e ao geral;
  ela liga e desliga blocos.
- As fotos da plataforma (`/uploads`, `/catalogo/midia`) são servidas pelo mesmo endereço do app,
  então podem ser desenhadas na imagem; link do Drive não.
- Limites: título 80 caracteres, "Sobre o evento" 1.500, observação 300, até 30 personagens.
