# Feature 397 — ISS retido no comprovante: a venda fecha quando a cliente recolhe o imposto

**Branch**: `397-iss-retido-no-comprovante` (da `main`) · **Created**: 2026-12-21 · **Status**: em produção desde 23/12/2026 ·
**Migration**: `f397a1b2c3d4` (aditiva: uma coluna opcional) · **Nível**: 1 (feature) — constituição, Princípio VI

**Input**: pedido do dono, no fechamento financeiro de 2026: "arrumar essa questão do ISS retido. Como
podemos resolver isso no sistema?"

## O pedido, nas palavras do dono *(obrigatório)*

"Arrumar essa questão do ISS retido. Como podemos resolver isso no sistema?"

O sintoma, como ele viu no fechamento de 21/12/2026: shopping e associação de lojistas pagam a nota
fiscal já sem o ISS (em geral 2,5%), que a nota traz como "retido pelo tomador" e que eles mesmos
recolhem. O dinheiro que entra é menor que a venda, e a venda nunca fecha. Caso conferido no portal
da NFS-e: evento #1327 (Halloween do Litoral Plaza), nota nº 91 de R$ 46.640,00, ISS de R$ 1.166,00
retido; entraram R$ 45.474,00 e a aba Comercial mostra "falta R$ 1.166,00" para sempre. O evento
segue na lista de cobranças da Home e soma no "a receber". Em 21/12 eram oito vendas de 2026 assim
(R$ 11.588,10 "em aberto" que não são dívida de ninguém) e mais duas com parcelas a vencer.

## Clarifications

### Session 2026-12-21

Sessão sem o dono: cada pergunta foi respondida pelo código e pelos dados de produção (lidos em modo
leitura em 21/12/2026); as que são decisão dele vão no relatório final como "o que decidir".

- Q: O ISS retido mora no comprovante, na venda ou na nota fiscal? → A: no comprovante. A retenção
  chega junto com cada pagamento; três das dez vendas com retenção nem têm nota lançada no sistema, e
  o "ISS retido pelo tomador" dos dados da nota estava errado em três das cinco que o tinham
  preenchido (#1572, #1539 e #1504 dizem "não retido").
- Q: O limite de digitação vale por comprovante ou pela venda? → A: pela venda (5% do valor da venda,
  somando o grupo). No #1326 e no #1504 a cliente descontou a retenção de várias parcelas numa só; um
  limite por comprovante recusaria o lançamento certo.
- Q: Quem corrige um comprovante já lançado? → A: só o Superadmin, a régua de hoje para corrigir o
  valor. Inserir com ISS retido segue quem já insere comprovante.
- Q: Na DRE o ISS retido soma por cima do imposto provisionado? → A: não. Na venda "com nota" a
  provisão (16% por padrão) já cobre o ISS, e o ISS retido aparece dentro dela. Na venda sem a marca
  "com nota" (cinco das dez estão assim) o ISS retido é o imposto dela.
- Q: O "a receber de clientes" do Painel Financeiro passa a somar o grupo, como a Home? → A: não.
  Continua por evento principal, como hoje; trocar a base mudaria o número de vendas sem retenção
  (FR-010). A diferença entre as duas telas é anterior a esta feature e vai para o `docs/05`.

## Cenários e Verificação *(obrigatório)*

### História 1 — Informar o ISS retido ao inserir o comprovante (Prioridade: P1)

Quem insere o comprovante de um pagamento que veio menor que a nota informa, no mesmo lançamento,
quanto de ISS a cliente reteve. O que falta da venda passa a descontar o recebido **e** o ISS
retido: a venda aparece quitada, sai da lista de cobranças e a mensagem de cobrança deixa de pedir
um dinheiro que a cliente não deve.

**Por que esta prioridade**: é o conserto do sintoma. Sem ela a venda com retenção nunca fecha.

**Verificação**: cenários 2, 3, 4 e 7 do `verify_397.py`: o lançamento com ISS retido grava o valor,
quita a venda, tira-a das cobranças; a venda em grupo fecha pelo comprovante de qualquer dia; o que
ainda falta de verdade continua em aberto; a parcela paga com retenção fica coberta.

**Cenários de aceite**:

1. **Dado** uma venda de R$ 46.640,00 sem pagamento, **Quando** alguém insere o comprovante de
   R$ 45.474,00 e informa R$ 1.166,00 de ISS retido, **Então** a aba Comercial mostra o recebido, o
   ISS retido e "Quitado", sem "falta", e a venda sai da lista de cobranças da Home.
2. **Dado** uma venda de R$ 150.000,00 com R$ 68.250,00 recebidos, **Quando** se informa R$ 1.750,00
   de ISS retido num dos comprovantes, **Então** a venda continua em aberto e o que falta é
   R$ 80.000,00 (e não R$ 81.750,00).
3. **Dado** um grupo de eventos cuja venda está no principal, **Quando** o comprovante com ISS retido
   é inserido em outro dia do grupo, **Então** a venda do grupo fecha do mesmo jeito, e o principal e
   os outros dias mostram a mesma conta.
4. **Dado** uma venda com cronograma de parcelas, **Quando** a primeira parcela é paga com retenção
   (recebido + ISS retido = valor da parcela), **Então** o vencimento da venda passa à parcela
   seguinte; a primeira não aparece como atrasada.
5. **Dado** um lançamento sem ISS retido, **Quando** ele é inserido, **Então** tudo se comporta como
   hoje.

---

### História 2 — Corrigir um comprovante já lançado (Prioridade: P1)

O Superadmin abre um comprovante que já está na venda e informa, altera ou retira o ISS retido, no
mesmo lugar em que hoje corrige o valor. É por aqui que as vendas de 2026 serão acertadas: os
comprovantes delas já existem.

**Por que esta prioridade**: sem ela o conserto vale só para pagamentos novos, e as dez vendas que
motivaram o pedido continuam abertas.

**Verificação**: cenários 5 e 6 do `verify_397.py`: o Superadmin informa, altera e retira o ISS
retido de um comprovante; quem não é Superadmin é recusado e nada muda.

**Cenários de aceite**:

1. **Dado** um comprovante de R$ 45.474,00 numa venda de R$ 46.640,00, **Quando** o Superadmin
   informa R$ 1.166,00 de ISS retido nele, **Então** a venda fica quitada, sem mudar o valor recebido.
2. **Dado** um comprovante com ISS retido, **Quando** o Superadmin apaga o ISS retido, **Então** a
   venda volta a mostrar o que falta.
3. **Dado** uma pessoa do Comercial, **Quando** ela tenta corrigir um comprovante, **Então** o sistema
   recusa, como já recusa hoje a correção do valor.
4. **Dado** um ISS retido maior que 5% do valor da venda, negativo, ou numa venda sem valor,
   **Quando** alguém tenta gravá-lo, **Então** o sistema recusa, diz o motivo no campo e mantém o
   que a pessoa digitou.

---

### História 3 — O financeiro para de contar o ISS retido como pendência (Prioridade: P2)

Quem abre o Painel Financeiro vê o "a receber de clientes" sem o ISS retido, a venda com retenção
como "Pago total" (também no Dashboard Comercial) e a DRE com a receita cheia. O ISS retido aparece
dentro dos impostos, como a parte que a cliente já recolheu.

**Por que esta prioridade**: fecha a leitura dos números; a História 1 já tira a venda das cobranças.

**Verificação**: cenário 8 do `verify_397.py`: com a retenção informada, o "a receber" cai
exatamente o ISS retido, a situação vira "Pago total", a receita da DRE não muda e o ISS retido do
período sai na DRE; no mês sem retenção a DRE sai idêntica à de antes (cenário 1).

**Cenários de aceite**:

1. **Dado** uma venda com nota de R$ 46.640,00, R$ 45.474,00 recebidos e R$ 1.166,00 de ISS retido,
   **Quando** se abre o Painel Financeiro do mês do evento, **Então** o "a receber de clientes" não
   conta esses R$ 1.166,00, a venda aparece como "Pago total" e a receita bruta continua contando os
   R$ 46.640,00.
2. **Dado** a mesma venda marcada "com nota", **Quando** se lê a linha de impostos, **Então** o
   imposto provisionado não aumenta (a provisão já cobre o ISS) e a tela diz quanto dele a cliente
   já recolheu.
3. **Dado** uma venda com ISS retido que **não** está marcada "com nota", **Quando** se lê a DRE,
   **Então** o ISS retido conta como imposto dela (o imposto de uma venda nunca é menor do que o que
   a cliente já recolheu).
4. **Dado** um mês sem nenhuma retenção, **Quando** se abre a DRE, **Então** todos os números saem
   iguais aos de antes.

---

### Casos de borda

- **Retenção inteira numa parcela só.** No #1326 a cliente pagou a primeira metade cheia e
  descontou os 2,5% da nota inteira na segunda; no #1504, os 2,5% das duas primeiras parcelas
  vieram na segunda. Por isso o limite é pela venda (5% do valor da venda, somando todos os
  comprovantes do grupo), não pelo comprovante.
- **Recebido + ISS retido acima da venda.** Não é recusado além do limite de 5%: a venda fica
  quitada, como já fica hoje quando entra dinheiro a mais.
- **Diferença de centavos.** Vale a folga que já existe: menos de R$ 1,00 por receber é quitada.
- **Devolução à cliente.** Continua saindo do recebido (feature 306); o ISS retido soma por cima.
- **Evento cancelado.** O cancelado tem conta própria (o que a Manto reteve = pago − devolvido) e
  não lê o ISS retido. Informar ISS retido num evento cancelado é recusado; o que já estava
  informado antes do cancelamento fica guardado e não entra em conta nenhuma.
- **Pagamento que entrou sozinho** (PIX lido do banco, link de cartão). Nasce sem ISS retido. No
  PIX ainda sem arquivo, quem anexa o comprovante informa o ISS retido no mesmo ato ("Sim, anexar"):
  o valor vai para o pagamento que já existia, e campo vazio não apaga o que havia. Fora isso, o
  Superadmin informa pela correção do comprovante. (Achado na convergência: sem isso, o Comercial
  não teria como informar a retenção de um PIX que o sistema já lançou.)
- **Tela antiga na janela de deploy.** A tela que ainda não conhece o campo continua inserindo e
  corrigindo comprovantes; o ISS retido já gravado não se perde quando ela corrige só o valor.
- **Venda sem valor, cortesia ou permuta.** Não há venda para abater: informar ISS retido é recusado.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: Cada comprovante de pagamento DEVE poder guardar, além do valor recebido, o valor do
  ISS retido pelo tomador naquele pagamento. O campo é opcional; vazio ou zero quer dizer "sem
  retenção".
- **FR-002**: Quem insere um comprovante DEVE poder informar o ISS retido no mesmo lançamento, num
  campo próprio ao lado do valor recebido, com texto que diga o que é e de onde tirar o número (a
  nota fiscal).
- **FR-003**: O Superadmin DEVE poder informar, alterar e retirar o ISS retido de um comprovante já
  lançado, no mesmo lugar em que corrige o valor. Correção que não menciona o ISS retido NÃO o
  altera.
- **FR-004**: O que falta de uma venda DEVE ser o valor da venda menos o recebido (líquido das
  devoluções) menos o ISS retido, somando os comprovantes de todos os eventos do grupo. "Quitado",
  "sinal pendente", a parcela a vencer, o valor sugerido para o link de cartão e a mensagem de
  cobrança DEVEM sair dessa mesma conta.
- **FR-005**: O valor **recebido** mostrado NÃO muda: continua sendo o dinheiro que entrou. O ISS
  retido aparece à parte, com esse nome, na aba Comercial (no resumo e em cada comprovante) e na
  linha da venda na lista de cobranças.
- **FR-006**: A lista de cobranças e o total em aberto da Home NÃO DEVEM contar o ISS retido: a
  venda cujo recebido + ISS retido cobre o valor sai da lista; a que ainda tem saldo aparece com o
  saldo já descontado.
- **FR-007**: O sistema DEVE recusar ISS retido negativo; ISS retido que, somado aos outros da
  mesma venda, passe de 5% do valor da venda (a alíquota máxima do ISS); ISS retido em venda sem
  valor, cortesia ou permuta; e ISS retido em evento cancelado. A recusa aponta o campo e diz o que
  fazer.
- **FR-008**: O "a receber de clientes" do Painel Financeiro e a situação de recebimento da venda
  ("Pago total", "Parcial", "Pendente"), no Painel Financeiro e no Dashboard Comercial, DEVEM contar
  o ISS retido como coberto.
- **FR-009**: A DRE DEVE manter a receita bruta pelo valor cheio da venda. O ISS retido do período
  DEVE aparecer dentro dos impostos, identificado. O imposto de cada venda é a provisão de hoje
  (alíquota × venda, só "com nota") ou o ISS retido dela, o que for maior.
- **FR-010**: Num período sem ISS retido informado, todos os números (cobranças, "a receber",
  situação de recebimento e DRE) DEVEM sair idênticos aos de antes.
- **FR-011**: Inserir, alterar ou retirar o ISS retido DEVE ficar no histórico do evento, com quem
  fez e os valores.
- **FR-012**: Comissão, BV, total vendido, ticket médio e o que a Manto retém de um cancelamento NÃO
  mudam.

### Entidades *(se houver dados)*

- **Comprovante de pagamento** (`EventPayment`): ganha o valor do **ISS retido** (dinheiro, opcional).
  Continua pertencendo a um evento; a venda soma os comprovantes do grupo. Modelo em
  `app/models.py`, migration à mão.
- **Venda** (o evento principal e o seu grupo): passa a ter, na leitura, o **ISS retido** somado e o
  **coberto** (recebido líquido + ISS retido). Nada novo é gravado na venda.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

Nenhum endpoint novo; dois ganham um campo e mantêm o gate de hoje (Princípio XIII):

- `POST /api/events/<id>/payments` — quem insere comprovante hoje (`_CAN_EDIT_EVENT`); no evento
  cancelado, só o Superadmin real, e sem ISS retido.
- `PATCH /api/payments/<id>` — só Superadmin, como a correção do valor.

A linha dos dois em `docs/01` §4.3 ganha a menção ao campo.

## Verificação (`verify_397.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/397-iss-retido-no-comprovante/verify_397.py`, contra o espelho da produção
(`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; limpeza no `finally`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Venda simples, sem retenção | Saldo, quitação, linha de cobrança, "a receber", situação e DRE iguais aos de antes; payload traz ISS retido zero | não |
| 2 | Inserir comprovante com ISS retido | O valor é gravado (conexão separada); a venda fica quitada, sai das cobranças e o detalhe mostra o ISS retido | não |
| 3 | Recebido + ISS retido abaixo da venda | **Continua em aberto**: segue nas cobranças, com o saldo já descontado do ISS retido | **sim** (não pode quitar) |
| 4 | Venda em grupo | Comprovante com ISS retido em outro dia do grupo quita a venda do principal; os dois dias mostram a mesma conta | não |
| 5 | Superadmin corrige o comprovante | Informa, altera e retira o ISS retido; correção só do valor não mexe no ISS retido | não |
| 6 | Quem não pode, e valor inválido | Comercial corrigindo → 403 e nada muda; negativo, acima de 5% da venda, venda sem valor e evento cancelado → recusa com o campo apontado | **sim** |
| 7 | Venda com parcelas | Parcela paga com retenção fica coberta; o vencimento passa à próxima | não |
| 8 | Painel Financeiro e Dashboard Comercial | "A receber" cai o ISS retido; situação "Pago total"; receita da DRE cheia; ISS retido do período na DRE; imposto da venda sem nota = ISS retido; com nota, a provisão não aumenta | não |
| 9 | Anexar o comprovante a um PIX que já entrou | O ISS retido digitado vai para o mesmo pagamento (não nasce outro), quita a venda e entra no histórico; acima de 5% → recusa sem gravar arquivo nem valor; anexar sem o campo não muda o ISS retido | **sim** |
| 10 | Limpeza | Eventos, comprovantes e usuários descartáveis apagados (`roles.clear()` antes do usuário) | — |

Conferência de tela: aba Comercial de um evento (inserir com ISS retido, corrigir, ver o resumo e o
"Quitado"), em desktop e em 390 px; lista de cobranças da Home; Painel Financeiro (linha de impostos
e "a receber").

## Critérios de sucesso *(obrigatório)*

- **SC-001**: As oito vendas de 2026 com retenção (#1490, #1533, #1327, #1321, #1243, #1572, #1539,
  #1326) saem da lista de cobranças depois de o ISS retido ser informado nos comprovantes que já
  existem, sem lançar dinheiro que não entrou e sem mudar o valor da venda.
- **SC-002**: O total em aberto da Home e o "a receber de clientes" caem exatamente a soma do ISS
  retido informado, nem um centavo a mais.
- **SC-003**: Informar o ISS retido custa um campo a mais no lançamento do comprovante; nenhuma tela
  nova.
- **SC-004**: Para toda venda sem retenção, nenhum número muda em nenhuma tela.
- **SC-005**: A receita bruta da DRE de qualquer mês é a mesma antes e depois de informar o ISS retido.

## Fora de escopo

- **Preencher os dados de 2026 em produção.** Fica para depois do deploy, pela tela, quando o dono
  mandar; a lista do que preencher está em `dados-2026.md`.
- **Desconto comercial** (os 5% à vista de #1172 e #276): não é imposto; corrige-se o valor da venda.
- **Outras retenções** (IRRF, INSS, PIS/COFINS/CSLL).
- **Emissão direta de NFS-e (329)**: quando subir, ela pode sugerir o ISS retido da nota no
  lançamento do comprovante; nada dela é tocado aqui.
- **Evento cancelado**: o que a Manto retém do cancelamento continua pago − devolvido.
- **Comissão**: a base continua a venda cheia (o ISS retido é imposto, não desconto).
- **Sugerir a retenção sozinho** (pelo PIX que veio 2,5% menor, ou pelo "ISS retido pelo tomador"
  dos dados da nota).
- **Tela Jinja legada do evento**: não muda (não é servida em produção).
- **Marcar "Precisa de nota fiscal"** nas vendas que tiveram nota e não estão marcadas.

## Docs a atualizar

`docs/01` (coluna nova em `event_payments`; campo nos dois endpoints, §4.3; chaves novas do detalhe,
das cobranças e do painel financeiro), `docs/02` (aba Comercial do evento; Painel Financeiro),
`docs/03` (entrada no topo), `docs/regras-de-negocio/financeiro.md` (a conta do que falta, a DRE e a
invariante nova), nota em `docs/decisoes/` (ISS retido mora no comprovante), `docs/05` (o que ficou
de fora), skill `financeiro` (receita do "a receber").

Lidos antes desta spec: `docs/00` §4–§7 e §9 · `docs/regras-de-negocio/financeiro.md` · decisões
[pagamento do link pela porta do comprovante](../../docs/decisoes/2026-12-09-pagamento-do-link-pela-porta-do-comprovante.md),
[núcleo em `*_ops.py`](../../docs/decisoes/2026-07-21-nucleo-em-ops-sem-repositorio.md),
[migration à mão](../../docs/decisoes/2026-07-03-migrations-escritas-a-mao.md) e
[dinheiro pelo `@manto/money`](../../docs/decisoes/2026-06-04-dinheiro-so-pelo-manto-money.md).

## Premissas

- **Onde mora.** O ISS retido é informado por comprovante, não por venda nem por nota: a retenção
  chega junto com cada pagamento (a decisão e as alternativas estão na nota de `docs/decisoes/`).
- **Quem informa.** Ao inserir, quem já insere comprovante; ao corrigir, só o Superadmin, a régua
  de hoje para corrigir o valor. Abrir a correção ao Financeiro é decisão do dono.
- **Limite de 5% da venda.** É a alíquota máxima do ISS; serve para pegar erro de digitação, não
  para conferir a nota.
- **A provisão de imposto já cobre o ISS.** A alíquota das Configurações (16% por padrão) é a carga
  total estimada; por isso o ISS retido de uma venda "com nota" aparece dentro dos impostos, sem
  somar por cima. Quem confirma a leitura fiscal é o contador.
- **O ISS retido entra na DRE pelo mês do evento**, como a receita da venda (regime de competência
  da DRE).
- **"ISS retido" é o nome na tela**, o mesmo que a aba Comercial já usa nos dados da nota ("ISS
  retido pelo tomador"); "Retido", sozinho, continua sendo o que a Manto retém de um cancelamento.
