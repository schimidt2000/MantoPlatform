# Feature 385 — No celular, o menu vira uma barra de ícones embaixo

**Branch**: `385-barra-inferior-celular` (da `main`, worktree `C:\tmp\mp385`) · **Created**: 2026-12-10 ·
**Status**: Rascunho · **Migration**: nenhuma · **Nível**: 1 (feature: muda o menu de todas as telas
do sistema interno e do Portal do Artista) — constituição, Princípio VI

**Input**: pedido do dono (10/12/2026), resumido: a barra lateral funciona bem no computador, mas no
celular não. Ele quer ícones embaixo que se expliquem sozinhos, como no Instagram (casinha, lupa,
estrelinha), porque no celular é muito mais fácil navegar assim, e quer que a mudança use as
soluções modernas de front-end.

## O pedido, nas palavras do dono *(obrigatório)*

> "A visualização do celular do aplicativo poderia ser melhorada se ele não tivesse uma barra
> lateral. Isso funciona muito bem para computador, mas para celular não funciona tão bem. É melhor
> que tenhamos, por exemplo, ícones na parte de baixo, ícones autoexplicativos, […] como o
> Instagram, […] tem a casinha, tem a lupa, tem a estrelinha. É muito mais fácil de você navegar
> dessa forma no celular."

Hoje, no celular, a pessoa toca no ☰ do canto de cima, espera a gaveta abrir e procura a tela numa
lista de grupos. A equipe usa o sistema como app instalado na tela de início do iPhone, segurando o
aparelho com uma mão: o ☰ fica longe do polegar, e as telas mais usadas (Início, Agenda) custam dois
toques e uma busca visual.

Decisões do dono, tomadas em 10/12/2026:

1. **Ícones**: fixos, mais um atalho que depende do papel. Ficam Início, Agenda, o atalho do
   papel, Buscar e Mais.
2. **Portal do Artista**: entra na mesma entrega.

## Cenários e Verificação *(obrigatório)*

### História 1 — Navegar pelo sistema interno com o polegar (Prioridade: P1)

Uma pessoa da equipe abre o app no iPhone. No pé da tela há uma barra fixa com cinco ícones e um
rótulo curto embaixo de cada um: **Início** (casinha), **Agenda** (calendário), o **atalho do papel
dela**, **Buscar** (lupa) e **Mais** (☰). Um toque leva à tela. O ícone da tela em que ela está fica
aceso. A barra fica sempre no mesmo lugar, acima do indicador de início do iPhone, e nunca cobre o
último item da página.

**Por que esta prioridade**: é o pedido em si. Só esta história já entrega a navegação estilo
Instagram.

**Verificação**: cenários 1 a 3 do `verify_385.py`, mais a conferência de tela em 390×844.

**Cenários de aceite**:

1. **Dado** uma pessoa logada no celular (tela mais estreita que o ponto em que hoje a barra lateral
   aparece), **Quando** qualquer tela do sistema interno abre, **Então** a barra de baixo aparece
   com os ícones do papel dela, e o ☰ da barra de cima e a gaveta lateral não aparecem.
2. **Dado** a pessoa na Agenda ou dentro de um evento, **Quando** ela olha a barra, **Então** o ícone
   Agenda está aceso, pela mesma regra que hoje acende a Agenda no menu.
3. **Dado** a pessoa no computador (tela larga), **Quando** qualquer tela abre, **Então** a barra
   lateral é a de hoje, sem nenhuma diferença, e a barra de baixo não existe.
4. **Dado** uma página longa, **Quando** a pessoa rola até o fim, **Então** o último conteúdo e os
   botões do rodapé da página ficam inteiros acima da barra.

---

### História 2 — O atalho do meio é o trabalho de cada papel (Prioridade: P1)

O terceiro ícone muda conforme o papel. A Comercial e o Superadmin têm o "+" de Novo evento, o
Casting tem Talentos, o Figurino tem Figurinos e o Financeiro tem Pagamentos. Quem tem mais de um
papel recebe um atalho só, pela ordem de precedência (Premissas). O "Ver como" do Superadmin troca o
atalho pelo do papel simulado, como já troca o menu.

**Por que esta prioridade**: é a parte da decisão do dono que dá a cada pessoa um toque direto para
o próprio trabalho.

**Verificação**: cenários 4 a 6 do `verify_385.py` (o 6 DEVE falhar).

**Cenários de aceite**:

1. **Dado** uma pessoa só com o papel Casting, **Quando** a barra aparece, **Então** o terceiro ícone
   é Talentos e leva ao Banco de Talentos.
2. **Dado** o Superadmin com "Ver como Figurino" ligado, **Quando** a barra aparece, **Então** o
   terceiro ícone é Figurinos.
3. **Dado** qualquer combinação de papéis, **Quando** a barra é montada, **Então** o atalho é sempre
   uma tela que o menu de hoje já mostra para essa pessoa. Nenhum atalho abre o que o menu esconde.
4. **Dado** um papel sem atalho próprio (Premissas), **Quando** a barra aparece, **Então** ela mostra
   só quatro ícones, mais largos, sem buraco no meio.

---

### História 3 — Achar qualquer tela pela lupa e pelo "Mais" (Prioridade: P1)

**Buscar** abre a busca "Ir para…" que já existe, agora em tela cheia, com o teclado já aberto. A
pessoa digita, toca no resultado e chega à tela. **Mais** abre de baixo para cima uma folha com o
menu completo de hoje: os grupos recolhíveis, as abas de módulo, a troca de papel, o tema
claro/escuro e o Sair. A folha fecha ao tocar fora, ao arrastar para baixo, com o Esc ou ao escolher
uma tela.

**Por que esta prioridade**: sem a lupa e o "Mais" a barra esconderia ~40 telas. Com elas, nada do
menu de hoje fica fora de alcance.

**Verificação**: cenários 7 e 8 do `verify_385.py`, mais a conferência de tela (abrir e fechar a
folha, buscar "pagam" e chegar em Pagamentos).

**Cenários de aceite**:

1. **Dado** a pessoa em qualquer tela, **Quando** toca em Buscar e digita parte do nome de uma
   página, **Então** vê os mesmos resultados da busca de hoje, e um toque leva à página e fecha a
   busca.
2. **Dado** a pessoa toca em Mais, **Quando** a folha abre, **Então** ela traz exatamente os mesmos
   itens, grupos e abas que a gaveta de hoje mostraria a essa pessoa, e o rodapé de hoje (troca de
   papel, tema, Sair).
3. **Dado** a folha aberta, **Quando** a pessoa toca numa tela, arrasta a folha para baixo, toca fora
   dela ou aperta Esc, **Então** a folha fecha.

---

### História 4 — A barra de cima fica mais fina e guarda o sino (Prioridade: P2)

No celular, a barra de cima perde o ☰ e fica mais baixa. Mostra o título da tela atual e, à direita,
o sino de avisos, que continua visível e com o contador. Ela respeita a barra de status do iPhone no
modo app instalado.

**Por que esta prioridade**: completa o visual e devolve altura útil à tela. Se faltar, o sino não se
perde: ele já está na barra de cima hoje.

**Verificação**: conferência de tela em 390×844, com e sem aviso pendente.

**Cenários de aceite**:

1. **Dado** a pessoa no celular, **Quando** qualquer tela abre, **Então** a barra de cima mostra o
   título da tela e o sino, e não mostra o ☰.
2. **Dado** o app aberto pela tela de início do iPhone, **Quando** a tela abre, **Então** nada da
   barra de cima fica atrás do relógio ou da bateria, e nada da barra de baixo fica atrás do
   indicador de início.

---

### História 5 — Portal do Artista com a mesma barra (Prioridade: P2)

O Portal do Artista já tem barra inferior desde a feature 176 (Agenda, Convites, Histórico, Perfil,
com o contador de pendências). Nesta entrega a barra dele passa a ser a mesma peça visual do sistema
interno: mesma altura, mesmo ícone aceso, mesmo rótulo e mesmo respeito à área segura. Os quatro
destinos e os contadores continuam os de hoje.

**Por que esta prioridade**: o dono pediu o portal na mesma entrega. Como o portal já tem barra, o
trabalho aqui é igualar o visual, não criar navegação nova.

**Verificação**: conferência de tela do portal em 390×844, com um convite pendente para o contador
aparecer.

**Cenários de aceite**:

1. **Dado** um artista logado no portal pelo celular, **Quando** qualquer tela abre, **Então** a barra
   de baixo tem os quatro destinos de hoje, com o visual igual ao do sistema interno.
2. **Dado** um convite pendente, **Quando** a barra aparece, **Então** o contador continua sobre o
   ícone Convites.

### Casos de borda

- **Revendedor EducaManto** não vê Início no menu de hoje. Na barra dele, a primeira posição é o
  EducaManto, e a ordem segue sem buraco.
- **Pessoa com vários papéis**: recebe um atalho só, pela precedência. As outras telas dela seguem no
  Mais e na busca.
- **Páginas com botão fixo no rodapé** (ex.: salvar em formulário longo, barra de ações da
  calculadora): o botão sobe e fica acima da barra, sem nenhum dos dois cobrir o outro. Toda página
  com botão fixo embaixo entra na lista da conferência de tela.
- **Teclado aberto** (busca, formulário): a barra sai da frente enquanto o teclado está aberto, para
  não ficar flutuando sobre ele.
- **Tela girada ou tablet**: a regra de largura é a de hoje. Acima do ponto em que a barra lateral
  aparece vale o visual de computador, abaixo vale a barra de baixo.
- **Item externo** (o catálogo público abre outra aplicação): pelo Mais ou pela busca, abre como hoje,
  em outra aba.
- **Carregando o usuário**: o esqueleto da tela já nasce com o espaço da barra, para a página não dar
  um salto quando a barra aparece.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: Em tela estreita (abaixo do ponto em que hoje aparece a barra lateral), o sistema
  interno DEVE mostrar uma barra de navegação fixa no pé da tela e DEVE deixar de mostrar o ☰ e a
  gaveta lateral.
- **FR-002**: A barra DEVE ter, nesta ordem: Início, Agenda, o atalho do papel (se houver), Buscar e
  Mais. Cada posição tem um ícone e um rótulo de uma palavra.
- **FR-003**: O atalho do papel DEVE seguir esta tabela, aplicada ao papel efetivo (que considera o
  "Ver como"), na ordem de precedência: Superadmin e Comercial → Novo evento; Financeiro →
  Pagamentos; Casting → Talentos; Figurino → Figurinos; Marketing → Painel de Marketing; Artista 3D →
  Fila de Impressão; Revendedor EducaManto → EducaManto. Ensaio fica sem atalho.
- **FR-004**: O atalho DEVE ser sempre uma tela que o menu de hoje mostra a essa pessoa. Se a tela do
  papel não estiver visível para ela, o atalho não aparece.
- **FR-005**: Sem atalho, a barra DEVE mostrar quatro posições de largura igual.
- **FR-006**: O ícone da tela atual DEVE ficar aceso pela mesma regra que hoje marca o item ativo no
  menu. Uma tela que só está no Mais acende o Mais.
- **FR-007**: Buscar DEVE abrir a busca "Ir para…" de hoje em tela cheia, com o cursor no campo e os
  mesmos resultados. Escolher um resultado navega e fecha a busca.
- **FR-008**: Mais DEVE abrir de baixo uma folha com o mesmo conteúdo da gaveta de hoje para essa
  pessoa: grupos, abas de módulo, troca de papel, tema e Sair. A folha fecha ao escolher uma tela,
  tocar fora, arrastar para baixo ou apertar Esc.
- **FR-009**: A barra de baixo e a barra de cima DEVEM respeitar as áreas seguras do iPhone no modo
  app instalado: nada atrás do indicador de início nem da barra de status.
- **FR-010**: O conteúdo da página DEVE terminar acima da barra. Nenhum texto ou botão da página fica
  escondido atrás dela, inclusive os botões fixos no rodapé de páginas que já os têm.
- **FR-011**: No celular, a barra de cima DEVE mostrar o título da tela e o sino de avisos com o
  contador, sem o ☰, e ficar mais baixa que a de hoje.
- **FR-012**: Em tela larga, nada muda: a barra lateral, a busca e o rodapé ficam exatamente como hoje.
- **FR-013**: Cada posição da barra DEVE ter área de toque de pelo menos 44×44 pt, rótulo legível no
  tamanho de fonte mínimo da casa, e nome acessível para leitor de tela. O item atual é anunciado
  como "página atual".
- **FR-014**: O Portal do Artista DEVE usar a mesma barra (mesmo visual e comportamento) com os quatro
  destinos e contadores de hoje.
- **FR-015**: A barra DEVE sair da frente enquanto o teclado do celular estiver aberto.

### Entidades

Nenhuma. Não há dado novo: a escolha do atalho sai dos papéis que o sistema já conhece.

### RBAC

Nenhum endpoint novo ou alterado. A barra não dá acesso a nada que o menu de hoje não dê: cada
destino é filtrado pelas mesmas regras de visibilidade do menu (FR-004), e a proteção real continua no
backend.

## Verificação (`verify_385.py`) *(obrigatório — Princípio VIII)*

Mudança só de front-end, sem banco. Como o `verify_367.py`, o verify empacota com o esbuild os módulos
de navegação e compara as regras para todas as combinações de papel (256 = 2^8 papéis internos, cada
uma com e sem "Ver como"). Roda sem `manto_local`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Todas as combinações: Início e Agenda na barra sempre que o menu de hoje os mostra | a barra não esconde o que todo mundo usa | não |
| 2 | Todas as combinações: Buscar e Mais presentes | nada do menu fica fora de alcance | não |
| 3 | Rota ativa: `/events/123` acende Agenda; `/financeiro/pagamentos` acende o atalho do Financeiro; `/admin/logs` acende Mais | regra de item ativo herdada do menu | não |
| 4 | Papel único: cada papel recebe o atalho da tabela do FR-003 | tabela aplicada | não |
| 5 | Vários papéis: Comercial + Casting → Novo evento; Financeiro + Figurino → Pagamentos | precedência | não |
| 6 | Atalho de toda combinação ⊂ itens visíveis do menu de hoje; o caso de controle força Casting a receber Pagamentos e precisa ser pego | barra nunca abre o que o menu esconde | **sim** (o controle) |
| 7 | Conteúdo do Mais = `buildNavSections` de hoje para cada combinação | a folha não perde nem ganha item | não |
| 8 | Busca: mesmos resultados da busca de hoje para 5 termos ("pagam", "agenda", "talent", "figur", "log") | busca reaproveitada | não |

Conferência de tela (skill `manto-conferir-tela`), no Browser pane em 390×844 e em 1280×800:

- **Sistema interno**: Início, Agenda, um evento, Pagamentos, a calculadora de orçamento (rodapé
  fixo), uma página longa até o fim; abrir e fechar o Mais (tocando fora e com Esc); Buscar e navegar.
  Ver como Casting e como Figurino. Tema claro e escuro.
- **Portal do Artista**: Agenda e Convites com um convite pendente.
- **Computador**: a sidebar idêntica à de antes.

`cd frontend && npm run typecheck` limpo.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: No celular, Início, Agenda e o atalho do papel ficam a um toque de qualquer tela. Hoje
  são dois toques mais a procura na gaveta.
- **SC-002**: Qualquer tela que a pessoa vê no menu de hoje fica a no máximo dois toques (Mais e o
  item) ou a uma busca.
- **SC-003**: Em 390 px de largura nenhuma tela conferida tem rolagem lateral, e nenhum conteúdo ou
  botão fica escondido atrás das barras.
- **SC-004**: No computador, nenhuma diferença visual ou de comportamento no menu.
- **SC-005**: Uma semana depois do deploy, a equipe consultada no aviso de novidades não relata
  "não acho a tela X" que antes achava.

## Fora de escopo

- Mudar o que aparece no menu do computador, reorganizar grupos ou fundir páginas (pendências da 367).
- Deixar a pessoa escolher os próprios ícones (opção recusada pelo dono em 10/12).
- Novos destinos ou contadores no Portal do Artista.
- Refazer o layout interno de cada página para o celular. Só se ajusta o espaço do rodapé para a barra
  não cobrir conteúdo.
- Site público e catálogo público (não são app instalado).
- Gestos de deslizar entre abas, animação de transição entre telas.

## Docs a atualizar

`docs/02` (shell no celular: barra de baixo, Mais, Buscar; portal), `docs/03` (entrada no topo),
nota em `docs/decisoes/` (navegação do celular por barra inferior em `@manto/ui`, atalho por papel
com precedência; complementa a decisão das abas de módulo de 30/11), `docs/05` se surgir dívida.
`docs/01` não muda (sem contrato).

Lidos antes desta spec: memória da 367 (menu por fluxo, destaque da Agenda e "+" de Novo evento),
`docs/decisoes/2026-11-30-abas-de-modulo-no-shell.md`, preferência do dono "celular como app
instalado" (iPhone 14+, sem rolagem lateral, ação ao alcance do polegar).

## Premissas

- **Precedência do atalho** (FR-003), da mais forte para a mais fraca: Superadmin, Comercial,
  Financeiro, Casting, Figurino, Marketing, Artista 3D, Revendedor EducaManto. A ordem segue o papel
  que mais decide no dia a dia. O dono pode trocá-la no clarify.
- **Atalhos dos papéis que o dono não citou**: Marketing → Painel de Marketing; Artista 3D → Fila de
  Impressão; Revendedor → EducaManto, que vira a primeira posição porque ele não tem Início; Ensaio
  fica sem atalho, porque o trabalho dele é a Agenda.
- **"Celular"** é toda tela mais estreita que o ponto em que a barra lateral aparece hoje. A regra de
  largura não muda.
- **Rótulos**: Início, Agenda, Novo / Talentos / Figurinos / Pagamentos / Marketing / Impressão /
  EducaManto, Buscar, Mais. Uma palavra, no tom interno (constituição §XV).
- **Portal**: como ele já tem barra inferior, entra só para igualar o visual (FR-014).
- **Sino**: fica na barra de cima, não vira posição da barra de baixo (proposta aceita pelo dono em
  10/12).
