# Feature 367 — Menu lateral na ordem do fluxo e Início como caixa de entrada

**Branch**: `367-menu-e-inicio` (da `363-ponto-digital`, que já traz a `main`; ver Premissas) ·
**Created**: 2026-11-30 · **Status**: Implementada na branch, sem merge (`verify_367` verde, 256
pessoas na matriz; typecheck das três SPAs limpo; telas abertas em 1440×900 e 390×844) · **Migration**: nenhuma · **Nível**: 1 (feature) —
constituição, Princípio VI

**Input**: pedido do dono, em duas mensagens de 27/11 e 30/11/2026.

## O pedido, nas palavras do dono *(obrigatório)*

Sobre o menu: "preciso que verifique os botões de acesso rápido do menu lateral, veja quais você
unificaria e por quê. Acho que hoje está difícil de achar as coisas, principalmente para
superadmins e comercial. Use uma solução de UX aderente e veja o fluxo do ERP."

Sobre o Início: "a página inicial é muito confusa. São vários quadradinhos. Quando eu abro no
computador tem um do lado do outro, um na esquerda e um na direita. Se um está minimizado, o outro
está grande, aí fica feio, porque na esquerda não tem nada mostrando."

Em 30/11 o dono escolheu, entre três desenhos, o **modo A (caixa de entrada)** para o Início e pediu
para soltar junto do lote da noite.

No mesmo dia, ao ver o menu pronto: "não tenho certeza se o botão que vale lá em cima como
destacado é o novo evento, que é coisa do pessoal comercial e superadmin. Uma coisa que todo mundo
usa seria a agenda." O destaque do alto passou a ser a **Agenda**; "Novo evento" virou o "+" ao lado
dela (FR-008).

O que a pessoa vê hoje:

- **Menu**: o Superadmin tem 46 itens em 9 grupos (cerca de três telas de rolagem) e a Comercial 26.
  O trabalho da Comercial está em quatro grupos (a calculadora no fim, em "Ferramentas"; a loja
  virtual dentro de "Marketing"; o catálogo no topo). A ordem não segue a venda. "Desempenho" aparece
  duas vezes, "Cancelamentos" em dois grupos. Não há busca nem como recolher um grupo.
- **Início**: cada fila aparece duas vezes (o cartão em cima e o painel embaixo), os painéis ficam em
  duas colunas e abrem sozinhos, então um fechado ao lado de um aberto deixa meia tela vazia, e a
  ordem é a dos setores, não a da urgência.

## Cenários e Verificação *(obrigatório)*

### História 1 — Menu curto, na ordem do trabalho (Prioridade: P1)

Quem abre o sistema encontra o menu em cinco grupos, na ordem em que o trabalho acontece: Comercial,
Elenco e produção, Marketing, Financeiro, Sistema. Páginas irmãs viraram um item só; ao abrir o
item, as irmãs aparecem como abas no alto da página. Nenhuma página deixa de existir e ninguém passa
a ver página que não via.

**Por que esta prioridade**: é a queixa original; sem ela a Comercial continua caçando a calculadora
no fim do menu.

**Verificação**: cenários 1 a 5 do `verify_367.py` (o menu de cada papel, comparado com o menu de
antes).

**Cenários de aceite**:

1. **Dado** o Superadmin, **Quando** abre o menu, **Então** vê no máximo 28 itens (eram 47 com o
   ponto) em cinco grupos, na ordem Comercial, Elenco e produção, Marketing, Financeiro, Sistema.
2. **Dado** a Comercial, **Quando** abre o menu, **Então** o primeiro grupo é "Comercial" e traz
   Conversas, Orçamentos, Vendas, Clientes, Formulários, EducaManto, Loja virtual e Catálogo.
3. **Dado** qualquer pessoa em "Orçamentos", **Quando** a página abre, **Então** há abas
   "Calculadora", "Histórico" e, só para o Superadmin, "Preços"; trocar de aba leva ao endereço que
   a página já tinha.
4. **Dado** uma pessoa do Casting, **Quando** abre "Loja virtual", **Então** cai direto em
   "Gravações" (a única que ela vê) e não há barra de abas.
5. **Dado** o Superadmin em "Ver como: Comercial", **Quando** abre o menu, **Então** vê o menu da
   Comercial, mais "Meu ponto" e "RH" se já os via (são do papel real).
6. **Dado** qualquer papel, **Quando** se compara o menu novo com o de antes, **Então** todo endereço
   que a pessoa alcançava pelo menu continua alcançável (por item ou por aba) e nenhum endereço novo
   aparece.

---

### História 2 — Início como caixa de entrada (Prioridade: P1)

No Início, à esquerda fica a lista das filas da pessoa (Cobranças, Escalar, Contratos…), cada uma
com a contagem e o selo de urgentes: primeiro as que têm urgência, depois as que têm pendência; as
que estão em dia ficam resumidas numa linha. À direita abre **uma** fila por vez, em largura cheia,
com as mesmas linhas e os mesmos botões de hoje.

**Por que esta prioridade**: é a segunda queixa do dono e a decisão de 30/11.

**Verificação**: cenários 6 a 8 do `verify_367.py` (ordem das filas e fila aberta por padrão) e
conferência de tela.

**Cenários de aceite**:

1. **Dado** filas com urgência, com pendência e em dia, **Quando** o Início abre no computador,
   **Então** a lista mostra as urgentes primeiro, depois as com pendência, e uma linha "Em dia" com
   o nome das demais; à direita está aberta a primeira urgente.
2. **Dado** o Início aberto, **Quando** a pessoa escolhe outra fila, **Então** só o lado direito
   troca e o endereço passa a trazer a fila escolhida (recarregar a página mantém a fila). Trocar de
   fila não empilha histórico, como as abas e os filtros do sistema; só entrar numa fila a partir da
   lista, no celular, empilha, para o "voltar" do aparelho devolver à lista.
3. **Dado** nenhuma fila com pendência, **Quando** o Início abre, **Então** o lado direito diz
   "Tudo em dia ✓" (a marca que o Início já usava) e a lista mostra só a linha "Em dia ✓".
4. **Dado** uma fila que não carregou, **Quando** o Início abre, **Então** ela aparece entre as
   urgentes com o selo "não carregou" e, aberta, mostra "Tentar novamente".
5. **Dado** o celular (390 px), **Quando** o Início abre, **Então** aparece só a lista, em uma
   coluna; tocar numa fila abre a fila na tela inteira, com "Filas" para voltar.
6. **Dado** o Superadmin, **Quando** olha a lista, **Então** "Desempenho do período" e "Cargos
   dispensados" estão no fim, separados das filas de trabalho, e abrem do mesmo jeito.

---

### História 3 — Achar pelo nome e recolher o que não usa (Prioridade: P2)

No alto do menu há um campo "Ir para…". A pessoa digita parte do nome e vê os itens e as abas que
batem; Enter abre o primeiro. Cada grupo recolhe ao clique no nome e fica como a pessoa deixou.
A Agenda é o botão em destaque acima dos grupos, para todo mundo; quem cria evento tem um "+" ao
lado dela ("Novo evento").

**Por que esta prioridade**: juntar páginas em abas esconde nomes; a busca devolve o caminho. O
menu funciona sem ela.

**Verificação**: cenário 9 do `verify_367.py` (a busca encontra abas e ignora acento) e conferência
de tela.

**Cenários de aceite**:

1. **Dado** o Superadmin, **Quando** digita "logs", **Então** vê "Administração › Logs" e Enter abre
   a página de logs.
2. **Dado** a Comercial, **Quando** digita "historico" (sem acento), **Então** vê "Orçamentos ›
   Histórico" e "EducaManto › Histórico", e não vê nada que o menu dela não tenha.
3. **Dado** um grupo recolhido, **Quando** a pessoa volta no dia seguinte no mesmo navegador,
   **Então** o grupo continua recolhido; o grupo da página aberta nunca aparece fechado.
4. **Dado** qualquer pessoa, **Quando** olha o alto do menu, **Então** vê a Agenda em destaque;
   **Dado** a Comercial, **Quando** clica no "+" ao lado ("Novo evento"), **Então** abre a criação de
   evento; quem não cria evento hoje não vê o "+".
5. **Dado** o computador, **Quando** a pessoa aperta Ctrl+K, **Então** o foco vai para "Ir para…".

---

### Casos de borda

- Item com abas em que a pessoa vê uma só: vira link direto para ela, sem barra de abas.
- Página de detalhe (ficha de cliente, edição de musical, usuário): sem barra de abas; o item do
  menu continua marcado.
- Revendedor EducaManto: continua vendo só Agenda e EducaManto (com as duas abas dele).
- Endereço com `?fila=` de uma fila que a pessoa não tem (link colado, papel trocado): abre a fila
  padrão, sem erro.
- Servidor antigo durante o deploy (campos novos ausentes): o Início mostra as filas que vieram.
- Busca sem resultado: "Nenhuma página encontrada."
- Navegador sem armazenamento local: os grupos nascem abertos e o menu funciona.
- Abas em 390 px: quebram em duas linhas; não há rolagem lateral.

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Menu**

- **FR-001**: O menu DEVE ter, nesta ordem: o botão da Agenda (FR-008), o grupo sem nome (Início,
  Meu ponto) e os grupos Comercial, Elenco e produção, Marketing, Financeiro, Sistema.
- **FR-002**: Os itens de cada grupo DEVEM ser os da tabela "Estrutura do menu", abaixo.
- **FR-003**: Cada item e cada aba DEVEM aparecer exatamente para quem via a página correspondente
  no menu de antes (mesmo papel efetivo, mesmo comportamento no "Ver como", mesmos sinais do
  servidor para Conversas, Funil, Meu ponto e RH).
- **FR-004**: Item que agrupa abas DEVE aparecer quando a pessoa vê ao menos uma delas e DEVE levar
  à primeira aba visível; com uma só aba visível, não há barra de abas.
- **FR-005**: A barra de abas DEVE aparecer no alto da página, nas páginas-raiz das abas, com a aba
  atual marcada; as abas DEVEM quebrar linha em tela estreita, sem rolagem lateral.
- **FR-006**: Todos os endereços de hoje DEVEM continuar valendo (nenhuma rota muda).
- **FR-007**: Os rótulos do menu e das abas DEVEM ter só a primeira letra maiúscula, salvo nome
  próprio e termo de domínio (EducaManto, PIX, Tags NFC, RH, Impressão 3D).
- **FR-008**: A Agenda DEVE ser o botão em destaque, fixo acima dos grupos, para todos os papéis
  (é a página que todos usam), marcado quando a pessoa está na agenda ou dentro de um evento, e NÃO
  DEVE se repetir na lista de itens. "Novo evento" DEVE ser um "+" ao lado desse botão, com o nome
  na dica e para leitor de tela, visível para quem hoje vê o item "Novo Evento".
- **FR-009**: O campo "Ir para…" DEVE procurar em itens e abas visíveis à pessoa, sem diferenciar
  maiúscula nem acento, mostrar a aba como "Item › Aba" e abrir o primeiro resultado no Enter;
  Ctrl+K (ou ⌘K) leva o foco ao campo.
- **FR-010**: Cada grupo com nome DEVE recolher e abrir ao clique; a escolha fica guardada por
  pessoa, no navegador; o grupo que contém a página atual é mostrado aberto e, enquanto a pessoa
  está nele, o rótulo não é clicável (um rótulo que recebe o clique e não recolhe seria botão morto).
- **FR-011**: No celular, a gaveta DEVE trazer o mesmo menu (busca, botão, grupos), com alvos de
  toque de pelo menos 44 px no campo de busca e no botão.
- **FR-013**: Rótulo de grupo, abas, campo de busca e linhas da lista de filas DEVEM funcionar pelo
  teclado e dizer o estado a leitor de tela (grupo aberto ou recolhido; aba e fila atuais).
- **FR-014**: A contagem de itens dos critérios de sucesso considera os itens dos grupos e o botão
  da Agenda; o "+" de "Novo evento" e o campo de busca não contam.
- **FR-012**: Na página de Clientes, os atalhos "Avaliações ›" e "Parceiros ›" do cabeçalho DEVEM
  sair (viraram abas); "Pós-evento ›" e "Aniversários ›" ficam onde estão, porque quem os libera é
  o servidor.

**Início**

- **FR-020**: O Início DEVE mostrar uma lista de filas e, ao lado, a fila escolhida; no celular,
  uma coisa de cada vez.
- **FR-021**: As filas DEVEM ser as mesmas de hoje, com o mesmo conteúdo, as mesmas ações e os
  mesmos números: Notas a emitir, Minhas peças e compras, Oficina, Escalar (Casting), Cancelados a
  avisar, Confirmações, Figurino, Ensaio, PIX para conferir, PIX sem comprovante, Cobranças,
  Contratos, Sem valor, Formulários e Contas do mês, cada uma só para quem já a recebe.
- **FR-022**: A ordem da lista DEVE ser: filas com urgência ou que não carregaram; filas com
  pendência; depois uma linha "Em dia" com os nomes das demais (cada nome abre a fila). Dentro de
  cada faixa vale a ordem de hoje.
- **FR-023**: "Desempenho do período" e "Cargos dispensados" (Superadmin) DEVEM ficar no fim da
  lista, sob "Consultar", e abrir no mesmo lugar das filas.
- **FR-024**: A fila escolhida DEVE morar no endereço (`?fila=`); sem escolha, no computador abre a
  primeira da lista (urgente, senão com pendência); sem nenhuma, o lado direito diz "Tudo em dia ✓".
- **FR-025**: A linha de resumo ("N pendências no total", "N urgentes", "uma lista não carregou")
  DEVE continuar no alto, com os mesmos números de antes: as entradas que não tinham cartão
  (Cancelados a avisar, PIX para conferir, PIX sem comprovante) aparecem na lista com a própria
  contagem, como pendência sem urgência, e não entram nessa soma.
- **FR-028**: Enquanto o resumo carrega, o Início DEVE mostrar um esqueleto com a silhueta nova
  (lista e fila); a fila aberta que está "em dia" fica com o nome marcado na linha "Em dia".
- **FR-026**: O bloco do ponto (363) DEVE continuar acima de tudo, para quem bate ponto.
- **FR-027**: Fila que não carregou DEVE aparecer com o selo "não carregou" e nunca como "em dia".

*Sem marcações de dúvida: as três decisões abertas (Comissões e PIX no Financeiro, Cancelamentos só
no Financeiro, rótulos em minúscula) foram propostas ao dono em 30/11 como padrão e ele seguiu com
elas.*

### Estrutura do menu (FR-002)

| Grupo | Item | Abas (endereço de hoje) |
|---|---|---|
| *(botão em destaque)* | Agenda | — |
| — | Início | — |
| — | Meu ponto | — |
| Comercial | Conversas | — |
| Comercial | Orçamentos | Calculadora `/orcamento` · Histórico `/orcamento/historico` · Preços `/orcamento/configuracoes` |
| Comercial | Vendas | Pipeline `/vendas` · Funil `/funil` |
| Comercial | Clientes | Lista `/clientes` · Parceiros `/clientes/parceiros` · Avaliações `/clientes/avaliacoes` |
| Comercial | Formulários | — |
| Comercial | EducaManto | Calculadora `/educamanto` · Musicais `/educamanto/musicais` · Histórico `/educamanto/historico` |
| Comercial | Loja virtual | Campanhas `/virtuais/campanhas` · Gravações `/virtuais/producao` · Devoluções `/virtuais/devolucoes` |
| Comercial | Catálogo (abre o catálogo público) | — |
| Comercial | Gerenciar catálogo | — |
| Elenco e produção | Talentos | — |
| Elenco e produção | Avaliação de casting | — |
| Elenco e produção | Figurinos | — |
| Elenco e produção | Produção e compras | — |
| Elenco e produção | Impressão 3D | Fila `/3d/fila` · Acervo `/3d/acervo` · Tags NFC `/3d/tags` |
| Marketing | Marketing | Painel · Metas · Desempenho · Decisões · Temas (`/marketing/*`) |
| Marketing | Revisão | — |
| Financeiro | Gastos | Extras `/gastos` · Recorrentes `/gastos/recorrentes` · Fornecedores `/gastos/fornecedores` |
| Financeiro | Comissões | — |
| Financeiro | PIX recebidos | — |
| Financeiro | Painel financeiro | — |
| Financeiro | Pagamentos | — |
| Financeiro | Cancelamentos | — |
| Sistema | Usuários | — |
| Sistema | RH | Equipe `/rh` · Configuração `/rh/configuracao` |
| Sistema | Administração | Configurações `/admin/configuracoes` · Desempenho `/admin/desempenho` · Logs `/admin/logs` · Sincronização `/admin/sync` |

Não se juntam, de propósito: Figurinos × Produção e compras e Talentos × Avaliação de casting
(objetos diferentes, uso diário); Conversas, Formulários, Comissões e PIX recebidos (fila de trabalho
própria).

### RBAC

Nenhum endpoint novo ou alterado. A visibilidade no menu repete a de antes (FR-003); quem decide o
acesso continua sendo o servidor, em cada rota.

## Verificação (`verify_367.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/367-menu-e-inicio/verify_367.py`. A feature não tem backend: o verify empacota o
menu **de antes** (lido do git, da base da branch) e o **novo**, mais a regra de ordem das filas, e
os executa com o Node para uma matriz de pessoas (um papel por vez, Superadmin, "Ver como",
revendedor, responsável EducaManto, com e sem Conversas, com e sem ponto). Não precisa de banco.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Paridade por pessoa | todo endereço alcançável no menu de antes segue alcançável (item, aba ou botão) | não |
| 2 | Nada a mais | nenhum endereço novo aparece para ninguém | não |
| 3 | Casting pede o Painel financeiro | o endereço não está no menu dela | **sim** (a busca por ele devolve vazio) |
| 4 | Estrutura | ordem dos grupos, contagem do Superadmin (≤ 28) e da Comercial (≤ 19), nenhum rótulo repetido no mesmo menu | não |
| 5 | Rotas | todo endereço de item e de aba existe em `App.tsx` | não |
| 6 | Ordem das filas | urgentes e falhas, depois pendentes, depois em dia; ordem estável em cada faixa | não |
| 7 | Fila padrão | primeira urgente; senão primeira pendente; senão nenhuma | não |
| 8 | `?fila=` desconhecida | cai na fila padrão | não |
| 9 | Busca | acha aba ("Administração › Logs"), ignora acento, não acha o que a pessoa não vê; todo item e aba visível aparece ao digitar as quatro primeiras letras do nome (SC-005) | não |

Conferência de tela (Browser pane, `manto-conferir-tela`): menu do Superadmin e de "Ver como:
Comercial" no computador e em 390×844; uma página com abas (Orçamentos) nos dois tamanhos; busca;
grupo recolhido que sobrevive ao recarregar; Início com fila urgente, troca de fila, voltar do
navegador, e o mesmo em 390×844.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: O Superadmin vê no máximo 28 itens no menu (eram 47) e a Comercial no máximo 19
  (eram 27).
- **SC-002**: A Comercial encontra calculadora, histórico de orçamentos, clientes, loja virtual e
  catálogo sem sair do primeiro grupo.
- **SC-003**: Nenhuma pessoa perde acesso pelo menu a uma página que alcançava, e nenhuma ganha.
- **SC-004**: No Início, no computador, não existe área vazia ao lado de uma lista aberta: há sempre
  uma única fila aberta, em largura cheia.
- **SC-005**: Qualquer página do menu é alcançada digitando até quatro letras do nome em "Ir para…".
- **SC-006**: Em 390 px não há rolagem lateral no menu, nas abas nem no Início.

## Fora de escopo

- Fila única por urgência misturando setores (opção B).
- Mudar o que cada fila conta, as linhas ou as ações de cada fila.
- Backend, permissões, rotas novas ou renomeadas.
- Favoritos ou itens fixados no menu.
- Mover "Pós-evento" e "Aniversários" para abas (dependem de um sinal do servidor que o menu não
  tem).
- Barra de abas em páginas de detalhe.
- Padronizar títulos de página (`PageHeader`) além do que o menu mostra.

## Docs a atualizar

`docs/02` (shell, menu, abas e Início), `docs/03` (entrada no topo), `docs/05` (risca a dívida 146;
registra o que ficar), `docs/00` §5 (convenção: página irmã vira aba declarada em
`lib/navigation.tsx`), nota de decisão (as abas de módulo moram no shell, não em cada página).

## Premissas

- A branch nasce da `363-ponto-digital` (que já tem a `main` de 30/11) porque a 363 mexe nos mesmos
  dois arquivos (`navigation.tsx` e `DashboardPage.tsx`) e sobe no mesmo lote. A 365 muda duas linhas
  do menu ("Temas e licença" some para o Superadmin): no merge do lote, a aba "Temas" recebe essa
  regra.
- "Home" passa a se chamar "Início" no menu, como o título da própria página.
- Com uma só aba visível o item mantém o nome do grupo de abas ("Loja virtual", "Gastos").
- A lembrança dos grupos recolhidos é por navegador, não segue a pessoa para outro aparelho.
- Sem escolha de fila, o celular mostra a lista (não abre fila sozinho).
