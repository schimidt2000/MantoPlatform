# Feature 395 — Busca geral: um campo que encontra evento, cliente, talento, figurino e tela, conforme o papel de cada um

**Branch**: `395-busca-geral` (da `main`) · **Created**: 2026-12-18 · **Status**: Rascunho ·
**Migration**: nenhuma · **Nível**: 1 (feature) — constituição, Princípio VI

**Input**: pedido do dono, por voz, em 18/12/2026.

## O pedido, nas palavras do dono *(obrigatório)*

> "Acho que eu não gostei tanto assim do menu de baixo. Tem Início, Agenda, Novo. Só que aí o outro é
> um Buscar e o outro é um Mais, que fazem exatamente a mesma coisa."

> "O Buscar pode ser uma busca geral, buscar qualquer coisa. Você pode buscar um artista, um figurino,
> um evento. Se você precisa, por exemplo, do ID do evento, ele pode aparecer. Se você buscar uma
> cliente, ela aparece. Obviamente, isso ainda limitando a cada função. Se uma pessoa do Casting
> procurar uma cliente, não vão aparecer os dados da cliente. Mas se o Comercial ou o Superadmin
> procurar, aparece."

> "Uma pessoa que não tem o Novo, que não consegue colocar um evento, o dela fica muito vazio. Essa
> super busca pode ser muito interessante. Preciso padronizar várias coisas no sistema. Ela precisa
> ser excelente."

**O sintoma, conferido no código.** Na barra de baixo do celular (385), "Buscar" e "Mais" abrem o
mesmo conteúdo para todo papel: o campo "Ir para…" e a lista do menu. Esse campo só encontra **telas**,
nunca um evento, uma cliente ou um talento. Para encontrar um dado, a pessoa tem de saber em qual
módulo ele mora, abrir o módulo e usar a busca de lá, e cada módulo busca de um jeito: em Talentos o
acento conta ("Julia" não encontra "Júlia"), a Agenda não encontra pelo número do evento nem pelo
local, Fornecedores e Figurinos não buscam no servidor.

## Cenários e Verificação *(obrigatório)*

### História 1 — Encontrar um evento por qualquer pista (Prioridade: P1)

Qualquer pessoa da equipe toca em "Buscar", digita o que lembra da festa (um pedaço do título, o
número, a data, o bairro) e vê o evento na hora, com o número dele à vista. Toca e cai na tela do
evento.

**Por que esta prioridade**: a agenda é o centro do sistema, e evento é o que todo papel procura. É
também o que dá uso à barra de quem não tem o botão "Novo".

**Verificação**: cenários 1 a 6 do `verify_395.py` — título sem acento, número com e sem "#", data,
local, ordem (próximos antes de passados, cancelado por último) e teto por grupo.

**Cenários de aceite**:

1. **Dado** um evento "Aniversário da Júlia — Frozen" no sábado, **Quando** alguém digita "julia
   froz", **Então** o evento aparece no grupo Eventos com título, dia e hora, local resumido e o
   número ("#1574").
2. **Dado** o evento de número 1574, **Quando** alguém digita "#1574" ou "1574" (com o "#", só o
   evento é procurado: nada de cliente com 1574 no telefone ou no CPF), **Então** ele é o
   primeiro resultado da busca inteira.
3. **Dado** eventos em 22/08, **Quando** alguém digita "22/08", **Então** aparecem os eventos desse
   dia, o do ano corrente primeiro.
4. **Dado** um evento cancelado que casa com o termo, **Quando** a busca responde, **Então** ele
   aparece com o selo "Cancelado", depois dos eventos vivos.
5. **Dado** mais de cinco eventos que casam, **Quando** a busca responde, **Então** aparecem cinco e a
   linha "Ver todos na Agenda", que abre a Agenda já com o termo buscado.

---

### História 2 — O papel limita o que a busca mostra (Prioridade: P1)

A mesma palavra devolve coisas diferentes conforme quem digita. O Comercial que digita o nome de uma
cliente vê a ficha dela e as festas dela. O Casting que digita o mesmo nome não vê a cliente, e também
não vê a festa por causa do nome dela: a busca não confirma para ele que aquela pessoa é cliente.

**Por que esta prioridade**: é a condição do pedido ("limitando a cada função"). Uma busca que cruza
tudo e erra o papel vira o maior vazamento do sistema.

**Verificação**: cenários 7 a 14 do `verify_395.py` — a matriz papel × tipo inteira, com os cenários
que **devem falhar** para cada papel sem acesso, e o "Ver como".

**Cenários de aceite**:

1. **Dado** uma cliente "Mariana Prado" com uma festa marcada, **Quando** o Comercial, o Financeiro ou
   o Superadmin digita "mariana prado", **Então** aparecem a cliente (grupo Clientes) e a festa dela
   (grupo Eventos, com o nome da cliente na linha).
2. **Dado** a mesma cliente, **Quando** Casting, Figurino, Ensaio, Marketing, Artista 3D ou Revendedor
   digita o nome, o telefone, o e-mail ou o CPF dela, **Então** não aparece o grupo Clientes, e a
   festa não aparece por causa desses dados.
3. **Dado** a mesma festa, cujo título é "Frozen — Vila Mariana", **Quando** o Casting digita "frozen",
   **Então** a festa aparece, sem nome nem telefone da cliente na linha.
4. **Dado** um talento com CPF cadastrado, **Quando** o Casting digita o CPF, **Então** o talento
   aparece; **Quando** o Figurino digita o mesmo CPF, **Então** não aparece.
5. **Dado** o Superadmin com "Ver como Casting" ligado, **Quando** ele busca o nome de uma cliente,
   **Então** vê exatamente o que o Casting veria.
6. **Dado** uma pessoa com dois papéis (Comercial e Casting), **Quando** ela busca, **Então** vê a
   soma do que cada papel vê.

---

### História 3 — Encontrar cliente, talento e figurino sem abrir o módulo (Prioridade: P1)

Quem pode ver clientes digita um nome, um telefone ou um CPF e chega à ficha. Quem trabalha com elenco
digita o nome ou o nome artístico do talento e chega à ficha dele. Quem precisa de um figurino digita
o personagem e chega à ficha de figurino.

**Por que esta prioridade**: são os três exemplos que o dono citou junto com evento.

**Verificação**: cenários 15 a 19 do `verify_395.py` — cliente por nome, telefone com e sem máscara,
e-mail e documento; talento por nome e nome artístico sem acento; ficha de figurino por personagem.

**Cenários de aceite**:

1. **Dado** a cliente de telefone (11) 98888-7777, **Quando** o Comercial digita "988887777",
   "98888-7777" ou "11 98888", **Então** a cliente aparece.
2. **Dado** o talento "Júlia Andrade", nome artístico "Juju", **Quando** alguém digita "julia" ou
   "juju", **Então** ele aparece com a foto redonda e o nome artístico.
3. **Dado** a ficha de figurino "Elsa (coroação)", **Quando** alguém digita "elsa", **Então** a ficha
   aparece com a miniatura quadrada; quem pode editar fichas abre a ficha, os demais abrem a lista de
   Figurinos já filtrada nela.
4. **Dado** um termo que casa com cliente, evento e talento ao mesmo tempo ("Júlia"), **Quando** a
   busca responde, **Então** cada um aparece no seu grupo, e a pessoa distingue um do outro sem abrir.

---

### História 4 — "Buscar" e "Mais" deixam de se repetir (Prioridade: P1)

No celular, "Buscar" abre a busca geral em tela cheia, com o teclado já aberto. "Mais" continua sendo
o menu completo e deixa de trazer o campo de busca. No computador, Ctrl+K (ou ⌘K) e o campo da barra
lateral abrem a mesma busca. As telas do menu continuam encontráveis: viram o grupo "Telas".

**Por que esta prioridade**: é a queixa que abriu o pedido.

**Verificação**: cenários 20 e 21 do `verify_395.py` (toda tela que o menu mostra à pessoa aparece
no grupo Telas; nenhuma que o menu esconde aparece) e conferência de tela no Browser pane em 390 px e
em desktop.

**Cenários de aceite**:

1. **Dado** o celular, **Quando** a pessoa toca em "Buscar", **Então** a busca geral abre em tela
   cheia com o cursor no campo e o teclado aberto, sem segundo toque.
2. **Dado** o celular, **Quando** a pessoa toca em "Mais", **Então** vê o menu completo (grupos, troca
   de papel, tema, Sair), sem campo de busca.
3. **Dado** a busca aberta, **Quando** a pessoa digita "pagam", **Então** "Pagamentos" aparece no
   grupo Telas, como aparecia no "Ir para…".
4. **Dado** o computador, **Quando** a pessoa aperta Ctrl+K em qualquer tela, **Então** a busca geral
   abre com o cursor no campo; setas escolhem, Enter abre, Esc fecha.
5. **Dado** a busca aberta e o campo vazio, **Quando** a pessoa ainda não digitou, **Então** vê o que
   abriu pela busca por último ("Recentes") e uma linha dizendo o que ela pode buscar.

---

### História 5 — Orçamentos, pré-contratos e conversas (Prioridade: P2)

O Comercial digita o nome de quem pediu orçamento e encontra, além da cliente e da festa, o orçamento,
o pré-contrato preenchido e a conversa do WhatsApp, cada um no seu grupo.

**Por que esta prioridade**: fecha o caminho da venda numa busca só, mas a busca já vale sem isso.

**Verificação**: cenários 22 a 24 do `verify_395.py`, com o cenário que deve falhar (Financeiro não
recebe orçamento nem conversa; Casting não recebe nenhum dos três).

**Cenários de aceite**:

1. **Dado** um orçamento feito para "Colégio Santa Clara", **Quando** o Comercial digita "santa
   clara", **Então** o orçamento aparece com data, local e quem fez, e abre o resultado do orçamento.
2. **Dado** um pré-contrato preenchido por "Mariana Prado", **Quando** o Comercial ou o Financeiro
   digita o nome ou o telefone, **Então** o pré-contrato aparece e abre na tela de Formulários.
3. **Dado** uma conversa com o telefone (11) 98888-7777, **Quando** alguém que usa Conversas digita o
   telefone ou o nome do perfil, **Então** a conversa aparece e abre na tela de Conversas.

---

### História 6 — Tudo o mais que tem nome (Prioridade: P3)

Temas e personagens do catálogo, fornecedores, usuários e pedidos de figurino entram como grupos, cada
um só para quem já tem a tela correspondente no menu.

**Por que esta prioridade**: completa o "buscar qualquer coisa"; cada grupo é pequeno e independente.

**Verificação**: cenários 25 a 28 do `verify_395.py`, um por tipo, cada um com o papel que deve ficar
sem o grupo.

**Cenários de aceite**:

1. **Dado** o fornecedor "Gráfica Aurora", **Quando** o Financeiro digita "aurora", **Então** o
   fornecedor aparece e abre a lista de Fornecedores filtrada nele.
2. **Dado** o tema "Frozen" no catálogo, **Quando** quem tem a tela do catálogo digita "frozen",
   **Então** o tema aparece no grupo Temas, e os personagens dele que casam aparecem junto.
3. **Dado** o usuário "Lucimara", **Quando** o Superadmin ou o Financeiro digita "luci", **Então** o
   usuário aparece, sem salário nem PIX na linha.
4. **Dado** um pedido de figurino "Capa do Olaf", **Quando** quem vê Pedidos digita "olaf", **Então**
   o pedido aparece com a situação dele.

---

### Casos de borda

- **Termo curto**: com um caractere, a busca não consulta o servidor e mostra "Digite ao menos 2
  caracteres.". Exceção: "#" seguido de número consulta com um dígito.
- **Termo só de espaços ou de pontuação**: tratado como vazio.
- **Termo com `%` ou `_`**: vale como o caractere digitado, nunca como "qualquer coisa". "100%"
  encontra só o que tem "100%".
- **Várias palavras**: todas têm de casar no mesmo registro, em qualquer ordem e em qualquer campo
  dele ("prado mariana" encontra "Mariana Prado"; "frozen vila mariana" encontra o evento de título
  "Frozen" no local "Vila Mariana").
- **Número que é número de evento e pedaço de telefone**: o evento de número exato vem primeiro; os
  telefones que contêm os dígitos vêm depois, para quem pode vê-los.
- **Resposta atrasada**: a resposta de um termo antigo nunca substitui a do termo atual.
- **Falha de rede ou do servidor**: os resultados anteriores ficam na tela, com o aviso "Não foi
  possível buscar. Tente novamente." e o botão "Tentar novamente". O grupo Telas continua
  respondendo, porque não depende do servidor.
- **Falha de um tipo só**: se a consulta de um tipo falhar, os outros grupos aparecem e o que falhou
  é omitido; a falha fica registrada no log do servidor.
- **Sessão expirada**: a busca leva ao login, como qualquer tela.
- **Registro excluído depois de aparecer em Recentes**: ao tocar, a tela de destino mostra o "não
  encontrado" dela e o item sai dos Recentes.
- **Pessoa que perdeu um papel**: os Recentes de um tipo que ela não vê mais não aparecem.
- **"Ver como" ligado**: os Recentes não aparecem nem são gravados.
- **Quem só tem o papel de Revendedor EducaManto**: a busca funciona e devolve Telas e Eventos, sem
  erro e sem redirecionamento.
- **Teclado aberto no celular**: a lista de resultados rola por inteiro; o último resultado não fica
  atrás do teclado.
- **Texto longo** (título de evento, nome de empresa): corta com reticências; nunca cria rolagem
  lateral em 390 px.
- **Evento de vários dias ou agrupado**: cada dia é um evento e aparece com a sua data.
- **Talento inativo e fornecedor arquivado**: aparecem depois dos ativos, com o selo da situação, só
  para quem já os vê na lista do módulo.

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Acesso à busca**

- **FR-001**: No celular, o botão "Buscar" da barra de baixo DEVE abrir a busca geral em tela cheia,
  com o cursor no campo e o teclado aberto no mesmo toque (também no iPhone com o sistema instalado
  na Tela de Início).
- **FR-002**: No celular, "Mais" DEVE continuar abrindo o menu completo e DEVE deixar de exibir o
  campo de busca. Os outros itens da barra (Início, Agenda, atalho do papel) não mudam.
- **FR-003**: No computador, Ctrl+K / ⌘K e o campo da barra lateral DEVEM abrir a mesma busca geral,
  sobre a tela atual, sem sair dela.
- **FR-004**: A busca DEVE fechar com Esc, com o botão de fechar e ao abrir um resultado. Fechar sem
  escolher devolve a pessoa à tela em que estava, no mesmo ponto, com o foco no que a abriu.

**O que se encontra**

- **FR-005**: A busca DEVE devolver os resultados em grupos por tipo. Um grupo só existe na resposta
  de quem pode ver aquele tipo; para os demais ele é ausente, não vazio.
- **FR-006**: Os tipos e quem os recebe (a regra de cada um é a que o módulo já aplica hoje):

  | Tipo | Quem recebe | Casa por | Abre |
  |---|---|---|---|
  | Telas | todos, conforme o menu de cada um | nome da tela e da aba | a tela |
  | Eventos | toda pessoa com acesso ao sistema | título, número, data, local; nome e telefone da cliente só para quem vê cliente | o evento |
  | Clientes | Comercial, Financeiro, Superadmin | nome, telefone, e-mail, empresa, CPF/CNPJ | a ficha da cliente |
  | Talentos | todo papel interno (menos quem só é Revendedor) | nome, nome artístico, telefone; CPF só para Casting e Superadmin | a ficha do talento |
  | Figurinos | todo papel interno (menos quem só é Revendedor) | personagem e tags da ficha | a ficha, para quem edita; a lista filtrada, para os demais |
  | Orçamentos | Comercial, Superadmin | nome da cliente, local | o resultado do orçamento |
  | Pré-contratos | Comercial, Financeiro, Superadmin | nome e telefone do contato, data do evento | a resposta, em Formulários |
  | Conversas | quem usa a tela de Conversas | nome do perfil, nome da cliente, telefone | a conversa |
  | Temas | quem tem a tela do catálogo no menu | nome do tema e dos personagens | o tema |
  | Fornecedores | Financeiro, Superadmin | nome | a lista de Fornecedores filtrada |
  | Usuários | Superadmin, Financeiro | nome, e-mail | o usuário |
  | Pedidos de figurino | todo papel interno (menos quem só é Revendedor) | título e descrição | o pedido |

- **FR-007**: Todo resultado DEVE levar a uma tela que a pessoa consegue abrir. Se o papel dela não
  abre a tela de destino de um tipo, ela não recebe o tipo.
- **FR-008**: O grupo Telas DEVE encontrar toda tela e toda aba que o menu mostra à pessoa, e nenhuma
  que o menu esconde, com a mesma regra de texto dos outros grupos. Nada que o "Ir para…" encontrava
  deixa de ser encontrado.

**Autorização (o servidor decide)**

- **FR-009**: Quem decide os grupos, os campos de cada linha e o destino é o servidor. A tela só
  desenha o que recebeu; nenhuma regra de papel mora na tela.
- **FR-010**: Um registro só PODE casar por um campo que a pessoa pode ver. Quem não vê cliente não
  encontra evento, orçamento nem qualquer outro registro pelo nome, telefone, e-mail ou documento de
  uma cliente; quem não vê o CPF do talento não o encontra pelo CPF.
- **FR-011**: A linha de um resultado só PODE trazer campos que a pessoa vê naquele registro. O
  evento sai sem nome e telefone da cliente para quem não vê cliente; nenhum tipo traz valor em
  dinheiro, cachê, salário, PIX ou documento na linha.
- **FR-012**: A resposta NÃO PODE distinguir "não existe" de "existe, mas você não pode ver": nos dois
  casos o registro simplesmente não está lá, com a mesma forma de resposta.
- **FR-013**: A busca DEVE seguir o papel efetivo: com "Ver como" ligado, o Superadmin recebe o que o
  papel simulado receberia. Quem tem mais de um papel recebe a soma.
- **FR-014**: Quem só tem o papel de Revendedor EducaManto DEVE poder usar a busca e recebe Telas e
  Eventos.
- **FR-015**: O sistema NÃO DEVE guardar o que a pessoa digitou (nem em log de auditoria, nem em
  histórico de termos). Os Recentes guardam só o que ela **abriu**, e só no aparelho dela.

**Regra única de texto**

- **FR-016**: A comparação DEVE ignorar acento, maiúscula e minúscula e espaços repetidos, em todos os
  tipos.
- **FR-017**: `%`, `_` e os demais caracteres especiais DEVEM valer pelo que são, nunca como curinga.
- **FR-018**: Com mais de uma palavra, todas DEVEM casar no mesmo registro, em qualquer ordem e em
  qualquer campo pesquisável dele.
- **FR-019**: Termo com quatro ou mais dígitos DEVE ser comparado também como telefone e documento,
  só pelos dígitos, ignorando máscara, espaços e o "+55".
- **FR-020**: Termo que é um número, com ou sem "#", DEVE encontrar o evento com esse número, que vem
  antes de qualquer outro resultado.
- **FR-021**: Termo em forma de data ("22/08", "22/08/2026", "22-08") DEVE encontrar os eventos desse
  dia e os pré-contratos com essa data de evento, e SÓ por data: não é comparado como texto nem como
  telefone, e os tipos sem data não respondem a ele (o grupo Telas responde normalmente).
- **FR-022**: O mínimo para consultar é de 2 caracteres ("#" seguido de um dígito também consulta). O
  que passar de 200 caracteres é ignorado.

**Ordem e quantidade**

- **FR-023**: Dentro de um grupo, o que está de pé vem antes do que não está (evento e pedido
  cancelados, talento pendente, tema e usuário inativos, fornecedor arquivado ficam por último):
  com cinco lugares por grupo, o cancelado não tira o lugar de um registro vivo. Depois, a ordem é:
  igual ao termo, começa com o termo, uma palavra começa com o termo, contém. No empate, Eventos
  mostram o próximo mais perto de hoje e depois o passado mais recente; os outros tipos, ordem
  alfabética (Orçamentos, Pré-contratos, Conversas e Pedidos: o mais recente primeiro). O evento
  encontrado pelo número exato (FR-020) vem antes de tudo, mesmo cancelado.
- **FR-024**: Os grupos aparecem pela qualidade do melhor resultado de cada um; no empate, na ordem da
  tabela do FR-006.
- **FR-025**: Cada grupo mostra até 5 resultados. Havendo mais, mostra a linha "Ver todos em
  [módulo]", que abre a lista daquele módulo já com o termo buscado, quando a lista aceita o termo no
  endereço; quando não aceita, o grupo mostra "e mais N".

**Como cada resultado aparece**

- **FR-026**: Toda linha tem título, uma segunda linha de contexto e a miniatura do tipo: redonda para
  pessoa (talento, cliente, usuário), quadrada para figurino e tema, ícone para os demais. Sem foto,
  o marcador padrão; foto que falha vira o marcador, nunca imagem quebrada.
- **FR-027**: A linha do evento DEVE mostrar título, dia da semana, data e hora, local resumido e o
  número do evento ("#1574"); o selo "Cancelado" quando for o caso; o nome da cliente só para quem a
  vê (a primeira cliente do evento; havendo outras, "e mais N").
- **FR-028**: O trecho que casou com o termo DEVE aparecer destacado no título ou na segunda linha.
- **FR-029**: Selos de situação usam as palavras que o módulo já usa ("Cancelado", "Inativo",
  "Arquivado").

**Experiência**

- **FR-030**: Os resultados aparecem enquanto a pessoa digita, sem botão de buscar, com uma consulta
  por pausa na digitação, nunca uma por tecla. Enquanto a
  resposta nova não chega, os resultados anteriores ficam na tela com sinal de carregamento; na
  primeira busca, aparece o esqueleto das linhas.
- **FR-031**: No teclado: setas sobem e descem pelos resultados de todos os grupos, Enter abre o
  resultado em foco (o primeiro, se nenhum foi escolhido), Esc fecha.
- **FR-032**: Com o campo vazio, a busca mostra "Recentes" (até 8 itens que a pessoa abriu pela busca,
  do mais novo para o mais antigo), guardados no aparelho por usuário, com "Limpar recentes", e uma
  linha que diz o que ela pode buscar, montada pelos tipos que ela recebe ("Busque por evento,
  talento, figurino ou tela.").
- **FR-033**: Sem resultado, a busca mostra "Nenhum resultado encontrado para “termo”." e a mesma
  linha do que ela pode buscar.
- **FR-034**: Sair do sistema DEVE apagar os Recentes daquele usuário no aparelho.
- **FR-035**: Tudo cabe em 390 px sem rolagem lateral; toda linha tocável tem ao menos 44 px de
  altura; a busca respeita as áreas seguras do iPhone e a preferência de movimento reduzido. O campo, o botão de
  fechar e cada resultado têm nome acessível, e o resultado em foco pelo teclado é anunciado.
- **FR-036**: Os textos seguem o tom do app interno (constituição, Princípio XV) e o vocabulário de
  domínio: "Talentos", "Figurinos", "Pré-contratos", "a cliente".

**Padronização**

- **FR-037**: A regra de texto (FR-016 a FR-022) e o formato do resultado DEVEM existir num lugar só,
  usado por todos os tipos da busca geral. Tipo novo entra declarando quem recebe, por quais campos
  casa, como aparece e o que abre, sem tocar nos outros.
- **FR-038**: As buscas que já existem dentro de cada tela (Agenda, Clientes, Talentos, Conversas,
  seletores) NÃO mudam de comportamento nesta entrega.

### Entidades *(se houver dados)*

Nenhuma tabela nova e nenhuma coluna nova. A busca lê o que já existe.

- **Resultado da busca** (não persiste): tipo, identificador, título, contexto, miniatura, selos,
  destino e o trecho que casou.
- **Recentes** (só no aparelho, por usuário): os mesmos campos de um resultado que a pessoa abriu.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- `GET /api/busca?q=` — toda pessoa com acesso ao sistema, inclusive quem só é Revendedor EducaManto
  (entra na lista de endereços liberados ao revendedor). O endpoint não tem papel próprio: cada tipo
  aplica o portão do seu módulo sobre o **papel efetivo** (FR-006, FR-013). Linha nova na tabela de
  `docs/01` §4.3, com a matriz do FR-006.
- Nenhum endpoint existente muda de portão.

## Verificação (`verify_395.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/395-busca-geral/verify_395.py`, contra um espelho do Postgres de produção
(`DATABASE_URL` de `.local-db-url` do worktree, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login
só por `POST /api/auth/login`; requisições fora de `app.app_context()`; usuários descartáveis, um por
papel; registros de teste com marca única no nome; limpeza no `finally`. A busca só lê: o verify não
confere escrita, confere que **nada** foi gravado (contagem de `audit_logs` igual antes e depois).

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Evento por pedaço do título, sem acento e com maiúsculas trocadas | FR-016 | não |
| 2 | Evento por "#N" e por "N" | FR-020: é o primeiro da resposta inteira; com "#", é o único | não |
| 3 | Evento por data ("dd/mm" e "dd/mm/aaaa") | FR-021 | não |
| 4 | Evento por local e por duas palavras em campos diferentes | FR-018 | não |
| 5 | Ordem: próximo, passado, cancelado com selo | FR-023, FR-027 | não |
| 6 | Sete eventos casam | vêm 5 e o "ver todos" com o total | não |
| 7 | Matriz papel × tipo: para cada papel, os grupos presentes são exatamente os do FR-006 | FR-005, FR-006 | não |
| 8 | Casting, Figurino, Ensaio, Marketing, Artista 3D e Revendedor buscam nome, telefone, e-mail e CPF de uma cliente de teste | sem grupo Clientes **e** sem o evento dela | **sim** |
| 9 | Os mesmos papéis buscam o título do evento da cliente | evento vem, com os campos de cliente ausentes | não |
| 10 | Comercial, Financeiro e Superadmin buscam a cliente | cliente e evento vêm, com o nome dela na linha do evento | não |
| 11 | CPF do talento: Casting encontra; Figurino, Comercial e Financeiro não | FR-010 | **sim** |
| 12 | Superadmin em "Ver como Casting" busca a cliente | resposta igual à do Casting | **sim** |
| 13 | Pessoa com Comercial + Casting | soma dos grupos | não |
| 14 | Nenhuma linha de nenhum tipo traz dinheiro, salário, PIX ou documento | FR-011 (varre a resposta inteira do Superadmin) | não |
| 15 | Cliente por nome sem acento e por duas palavras fora de ordem | FR-016, FR-018 | não |
| 16 | Cliente por telefone com máscara, sem máscara e com "+55" | FR-019 | não |
| 17 | Cliente por e-mail e por CPF/CNPJ | FR-006 | não |
| 18 | Talento por nome e por nome artístico, sem acento | FR-016 | não |
| 19 | Ficha de figurino por personagem; destino muda conforme quem edita | FR-006, FR-007 | não |
| 20 | Para cada papel, o grupo Telas contém toda tela do menu dela (lista empacotada do `navigation.tsx`, como no verify da 385) | FR-008 | não |
| 21 | Tela que o menu esconde do papel | não aparece | **sim** |
| 22 | Orçamento: Comercial encontra; Financeiro e Casting não | FR-006 | **sim** |
| 23 | Pré-contrato: Comercial e Financeiro encontram; Casting não | FR-006 | **sim** |
| 24 | Conversa: quem usa Conversas encontra; os demais não | FR-006 | **sim** |
| 25 | Fornecedor: Financeiro encontra; Casting não | FR-006 | **sim** |
| 26 | Tema e personagem do catálogo | FR-006 | não |
| 27 | Usuário: Superadmin e Financeiro encontram, sem salário na linha; Comercial não | FR-006, FR-011 | **sim** |
| 28 | Pedido de figurino: papel interno encontra; Revendedor não | FR-006 | **sim** |
| 29 | Termo com `%`, com `_`, só espaços, um caractere, 300 caracteres | FR-017, FR-022: sem erro 500, `%` não vira "tudo" | não |
| 30 | Sem sessão | 401 em JSON | **sim** |
| 31 | Revendedor-só chama a busca | 200 com Telas e Eventos, sem redirecionamento | não |
| 32 | Um tipo falha de propósito (consulta trocada por uma que estoura) | os outros grupos vêm, resposta 200 | não |
| 33 | Mutações: desligar o portão de um tipo e a regra do FR-010 faz os cenários 8, 11 e 12 acusarem | o verify não passa verde sem testar | — |
| 34 | Tempo: 20 termos variados como Superadmin | cada resposta abaixo de 300 ms no espelho | não |
| 35 | Limpeza | usuários e registros descartáveis apagados (`roles.clear()` antes do usuário) | — |

Conferência de tela (Browser pane, skill `manto-conferir-tela`), em 390×844 e em desktop, como
Superadmin, como Casting e como Ensaio: abrir pelo "Buscar", foco e teclado, digitar, grupos, destaque
do termo, "#N" do evento, selo "Cancelado", "Ver todos", Recentes, estado vazio, erro de rede, tema
escuro, "Mais" sem o campo, Ctrl+K no desktop. Falta depois da entrega: iPhone de verdade (o foco que
abre o teclado só se prova no aparelho).

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Qualquer pessoa da equipe chega a um evento, a um talento ou a um figurino em até dois
  toques e uma digitação, a partir de qualquer tela, sem passar pelo menu.
- **SC-002**: Em 95% das buscas, os resultados aparecem em menos de 1 segundo depois que a pessoa para
  de digitar, no celular em 4G.
- **SC-003**: Nenhum papel recebe, pela busca, um dado que o módulo de origem não lhe mostra: a matriz
  do verify passa inteira, com todos os cenários que devem falhar falhando.
- **SC-004**: Um termo sem acento encontra o mesmo que o termo com acento, em todos os tipos.
- **SC-005**: Toda tela que o "Ir para…" encontrava continua encontrável com as mesmas letras.
- **SC-006**: Em 390 px, nenhuma tela da busca tem rolagem lateral nem alvo de toque menor que 44 px.
- **SC-007**: "Buscar" e "Mais" abrem conteúdos diferentes para todo papel.

## Fora de escopo

- Buscar dentro do texto das mensagens das conversas, de observações do evento e de arquivos (PDF,
  contrato, comprovante).
- Lançamentos financeiros (gastos, pagamentos, comissões) como tipo de resultado.
- Orçamentos e pacotes do EducaManto, peças do Acervo 3D e tags NFC como tipo de resultado.
- Busca por voz, por foto ou tolerante a erro de digitação ("Mariena" → "Mariana").
- Refazer as buscas de cada tela e os seletores (cliente, talento, figurino) sobre a regra nova: fica
  registrado como dívida.
- Mudar o que cada papel vê na **tela** da Agenda ou em qualquer módulo (ver Premissas, item 3).
- Colocar "Conversas" na barra de baixo ou mudar o atalho de cada papel.
- Portal do Artista e site público.
- Ações a partir do resultado (ligar, copiar, escalar): a busca leva à tela, e a ação acontece lá.

## Docs a atualizar

`docs/01` §3 (endpoint novo) e §4.3 (linha da busca com a matriz), `docs/02` (a busca geral e a barra
de baixo), `docs/03` (entrada no topo), `docs/00` §4 (a busca como quarto padrão de RBAC: portão por
tipo, sobre o papel efetivo) e §5 (regra única de texto de busca), `docs/05` (dívidas: migrar as
buscas das telas para a regra única; o achado da busca da Agenda, Premissas item 3),
`docs/regras-de-negocio/demais-dominios.md` (a busca geral e a regra do campo visível). Notas em
`docs/decisoes/`: "busca geral: uma fonte por tipo, o servidor decide, só casa por campo visível" e a
substituição parcial da nota da barra inferior (o "Buscar" deixa de ser o "Ir para…").

Lidos antes desta spec: `docs/00` §4, §5, §6 e §9 ·
`docs/decisoes/2026-12-10-barra-inferior-no-celular.md` · `2026-11-30-abas-de-modulo-no-shell.md` ·
`2026-07-21-nucleo-em-ops-sem-repositorio.md` · specs 385 (FR-002, FR-007, FR-008, FR-012) e 367
(FR-009, FR-011) · constituição V, X, XII, XIII e XV.

## Premissas

Defaults que assumi onde o pedido não disse. Os quatro primeiros são decisões do dono; estão
implementados de modo que mudar a resposta seja uma linha, não uma reescrita.

1. **Quem não vê cliente não encontra a festa pelo nome ou telefone da cliente** (FR-010). O pedido
   diz "não vão aparecer os dados da cliente"; li como "a busca não confirma quem é cliente". A
   leitura mais frouxa seria mostrar a festa sem os dados da cliente, como a busca da Agenda faz hoje.
2. **No computador a busca também muda** (FR-003): Ctrl+K e o campo da barra lateral abrem a busca
   geral. A 385 dizia que o computador não mudava; aqui muda só a busca, o menu fica igual.
3. **A busca da tela da Agenda fica como está.** Achado do levantamento: nela, quem não vê cliente
   ainda encontra a festa digitando o nome ou o telefone da cliente (os dados voltam em branco, mas a
   festa aparece), e ela decide pelo papel real, não pelo "Ver como". Corrigir muda uma tela em uso,
   então fica como dívida no `docs/05` até o dono decidir.
4. **Evento cancelado aparece**, com selo e por último: é comum precisar do número de uma festa
   cancelada.
5. O número do evento é o identificador que a tela do evento já mostra ("#1574").
6. O grupo se chama pelo nome do módulo no menu: "Talentos" (não "Artistas"), "Figurinos",
   "Pré-contratos", "Telas".
7. Ensaios são eventos e aparecem no grupo Eventos.
8. Recentes ficam no aparelho, não na conta: trocar de celular começa do zero.
9. O volume é pequeno (cerca de 6,3 mil clientes, 300 talentos, 600 fichas, 2,5 mil orçamentos, 1,6
   mil pré-contratos, poucos milhares de eventos): a busca não precisa de índice nem de extensão nova
   no banco. Se o cenário 34 do verify não fechar, o plano trata.
10. "Quem usa a tela de Conversas" é o sinal que o servidor já dá hoje para mostrar a tela no menu.
