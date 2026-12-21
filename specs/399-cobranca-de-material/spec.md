# Feature 399 — Cobrar da pessoa o material que ela perdeu ou danificou

**Branch**: `399-cobranca-de-material` (da `main`, worktree `C:\tmp\mp399`) · **Created**: 2026-12-21 ·
**Status**: Spec confirmada (21/12) · **Migration**: `f399a1b2c3d4` — duas tabelas novas (aditiva), sobre `f392a1b2c3d4`
(as branches 386, 396 e 397 também descem de heads antigos: quem subir depois reencadeia) · **Nível**: 1
(feature) — constituição, Princípio VI

**Input**: pedido do dono: "A coordenadora minha perdeu um figurino, aí nós queremos cobrar dela. E aí
acho que pode ter uma forma da gente ou descontar nos próximos cachês, ou fazer ela pagar de forma
integral pra gente. […] Da gente conseguir cobrar, acompanhar se foi pago, ou fazer esse esquema de
retirar da pessoa. Acontece bastante, tipo assim, um coordenador quebrou X coisa. A gente não cobrava
antes, mas nós estamos vendo que se faz necessário cobrar das pessoas os materiais danificados ou
perdidos."

## O pedido, nas palavras do dono *(obrigatório)*

Coordenador e artista levam figurino, acessório e equipamento da Manto para o evento. Quando uma peça
volta quebrada ou não volta, hoje não há o que fazer no sistema: a Manto absorve o prejuízo, ou alguém
combina um acerto por WhatsApp e nada registra se ele aconteceu.

Como o sistema se comporta hoje (conferido na `main` em 21/12/2026):

- Não existe nenhum registro de débito de uma pessoa da equipe. O mais próximo é o adiantamento de
  salário (o salário sai líquido do que já foi adiantado) e a diferença de cachê (feature 383), que é o
  caminho contrário: a Manto devendo à pessoa.
- A retirada e a devolução do figurino existem só no papel (a folha impressa da ficha). Peça não tem
  identidade no sistema, e não há situação "perdida" ou "danificada".
- A coordenação é uma vaga comum do evento ("Coordenador"), com cachê, paga pela Planilha de Pagamentos
  como qualquer outra. O cachê da Planilha é sempre o valor cheio da vaga.
- O Portal do Artista mostra, por evento, quanto a pessoa recebeu e quanto tem a receber.

O que o dono pediu em 21/12/2026:

- Registrar que uma pessoa deve à Manto o valor de um material perdido ou danificado.
- Receber esse valor de duas formas: **descontando dos próximos cachês** ou **a pessoa pagando direto**.
- **Acompanhar** se foi pago: quanto já entrou, quanto falta, de quem.

## Clarifications

### Session 2026-12-21

- Q: Como o desconto sai dos próximos cachês? → A: valor por cachê definido em cada cobrança (ou o
  cachê inteiro), aplicado sozinho pelo sistema na Planilha até quitar.
- Q: Quem registra e quem aprova? → A: Figurino, Casting e Financeiro registram; só o Superadmin
  aprova, e nada é descontado antes disso (a mesma regra da diferença de cachê, 383).
- Q: A pessoa vê no Portal, e o desconto espera a ciência? → A: ela recebe o e-mail na aprovação, vê a
  cobrança no Portal e pode marcar "Estou ciente"; o desconto não espera a ciência.

## Cenários e Verificação *(obrigatório)*

Exemplo usado nas histórias: Ana, coordenadora, perdeu uma capa no evento de 19/12. A reposição custa
R$ 600,00. O combinado é descontar R$ 150,00 de cada cachê. Os cachês dela são de R$ 400,00.

### História 1 — Registrar a cobrança e aprovar (Prioridade: P1)

O Figurino abre a página "Cobranças de material", clica em "Registrar cobrança", seleciona a Ana,
informa o que foi ("Capa da Rainha"), marca "Perdido", liga ao evento de 19/12, informa R$ 600,00,
escolhe "Descontar dos cachês" com R$ 150,00 por cachê e insere a foto. A cobrança nasce "Aguardando
aprovação" e não desconta nada. Os Superadmins recebem o aviso. Um Superadmin abre, confere, ajusta o
valor se for o caso e aprova. A cobrança passa a "Em aberto" com saldo de R$ 600,00.

**Por que esta prioridade**: sem o registro não há o que cobrar nem o que acompanhar. A aprovação do
Superadmin evita que um lançamento errado tire dinheiro do cachê de alguém.

**Verificação**: cenários 1 a 3 e 17 do `verify_399.py` — a cobrança nasce aguardando, não toca a
Planilha, só o Superadmin aprova, e quem não tem o papel não lê nem cria.

**Cenários de aceite**:

1. **Dado** que o Figurino registra uma cobrança de R$ 600,00 para a Ana, **Quando** salva, **Então** a
   cobrança aparece na lista como "Aguardando aprovação", com saldo de R$ 600,00, e nenhum cachê da Ana
   muda na Planilha.
2. **Dado** uma cobrança aguardando aprovação, **Quando** o Figurino, o Casting ou o Financeiro tenta
   aprovar, **Então** o sistema recusa: só o Superadmin aprova.
3. **Dado** uma cobrança aguardando aprovação, **Quando** o Superadmin altera o valor para R$ 500,00 e
   aprova, **Então** ela fica "Em aberto" com saldo de R$ 500,00, e a tela mostra quem aprovou e quando.
4. **Dado** que quem registra é Superadmin, **Quando** salva, **Então** a cobrança já nasce aprovada.
5. **Dado** uma cobrança aguardando aprovação, **Quando** quem a registrou altera ou exclui, **Então** a
   mudança vale. Depois de aprovada, ela não se exclui: cancela-se, com motivo (História 5).

---

### História 2 — O desconto sai sozinho dos próximos cachês (Prioridade: P1)

Com a cobrança da Ana em aberto, o Financeiro abre a Planilha de Pagamentos. O cachê da Ana no evento
de 20/12 aparece com o selo "Desconto de material": cachê de R$ 400,00, desconto de R$ 150,00, a pagar
R$ 250,00. O lote do Cora leva R$ 250,00. Quando o Financeiro marca a linha como No banco ou Pago, o
desconto fica gravado e o saldo da cobrança cai para R$ 450,00. Isso se repete nos cachês seguintes
até o saldo zerar. A cobrança passa a "Quitada" e os cachês da Ana voltam a sair cheios.

**Por que esta prioridade**: é a metade do pedido que hoje não tem como ser feita à mão sem erro. Sem
ela o Financeiro teria de lembrar, a cada pagamento, de quem descontar e quanto.

**Verificação**: cenários 4 a 9, 13, 15 e 16 do `verify_399.py` — o desconto previsto aparece no cachê
Não pago, é gravado quando a linha vai para o banco, nunca passa do saldo nem do cachê, é desfeito
quando a linha volta a Não pago, sobrevive à troca e à exclusão da vaga, e o custo do evento não muda.

**Cenários de aceite**:

1. **Dado** uma cobrança em aberto de R$ 600,00 com R$ 150,00 por cachê, **Quando** o Financeiro abre a
   Planilha, **Então** o primeiro cachê Não pago da Ana (pela data do evento) mostra o desconto previsto
   de R$ 150,00 e o valor a pagar de R$ 250,00, e os totais do mês somam o valor a pagar.
2. **Dado** esse cachê com desconto previsto, **Quando** o Financeiro o marca como No banco ou Pago,
   **Então** o desconto de R$ 150,00 fica gravado na cobrança, com o evento e o personagem, e o saldo
   passa a R$ 450,00.
3. **Dado** um cachê com desconto gravado, **Quando** o Financeiro o devolve a Não pago, **Então** o
   desconto é desfeito e o saldo volta.
4. **Dado** que a Ana tem três cachês Não pagos e saldo de R$ 200,00, **Quando** a Planilha é aberta,
   **Então** o primeiro mostra R$ 150,00 de desconto, o segundo R$ 50,00 e o terceiro nenhum.
5. **Dado** uma cobrança com "o cachê inteiro" e um cachê de R$ 400,00, **Quando** a Planilha é aberta,
   **Então** a linha mostra a pagar R$ 0,00, fica fora do lote do Cora e pode ser marcada como Pago
   para gravar o desconto.
6. **Dado** que o desconto de um cachê mudou depois que a tela foi aberta (outra cobrança foi aprovada,
   ou um pagamento direto entrou), **Quando** o Financeiro marca a linha, **Então** nada é gravado e a
   tela pede para recarregar a Planilha: o Pix não pode sair com um valor e o sistema gravar outro.
7. **Dado** qualquer desconto, previsto ou gravado, **Quando** se abre a DRE, o custo do evento ou o
   teto de cachê, **Então** os números são os mesmos de antes: eles leem o cachê cheio.

---

### História 3 — A pessoa paga direto e o Financeiro registra (Prioridade: P2)

A Ana prefere quitar de uma vez e faz um Pix de R$ 450,00 para a Manto. O Financeiro abre a cobrança,
clica em "Registrar pagamento", informa a data e o valor e insere o comprovante. O saldo zera, a
cobrança fica "Quitada" e os próximos cachês dela saem sem desconto. Numa cobrança em que a forma
escolhida é só "Pagamento direto", nenhum cachê é descontado: o saldo espera o pagamento.

**Por que esta prioridade**: é a outra metade do pedido, mas o registro é manual e simples. A cobrança
já é útil só com o desconto.

**Verificação**: cenários 10 e 11 do `verify_399.py` — o pagamento baixa o saldo, exige comprovante e
não pode passar do que falta.

**Cenários de aceite**:

1. **Dado** uma cobrança em aberto com saldo de R$ 450,00, **Quando** o Financeiro registra um
   pagamento de R$ 450,00 com comprovante, **Então** a cobrança fica "Quitada" e o desconto previsto
   some dos cachês Não pagos da Ana.
2. **Dado** um saldo de R$ 450,00, **Quando** o Financeiro informa R$ 500,00, **Então** o campo aponta
   que o valor passa do que falta e nada é gravado.
3. **Dado** um pagamento registrado por engano, **Quando** o Financeiro ou o Superadmin o exclui,
   **Então** o saldo volta e a cobrança reabre.
4. **Dado** uma cobrança com forma "Pagamento direto", **Quando** a Planilha é aberta, **Então** nenhum
   cachê da pessoa mostra desconto.

---

### História 4 — A pessoa vê a cobrança no Portal do Artista (Prioridade: P2)

Quando a cobrança é aprovada, a Ana recebe um e-mail avisando. No Portal ela encontra "Cobranças de
material": o que foi, o evento, o valor, quanto já foi descontado ou pago e quanto falta. Ela pode
clicar em "Estou ciente". No histórico de eventos, cada cachê que teve desconto mostra quanto ela
recebeu e quanto foi descontado.

**Por que esta prioridade**: o Pix menor não pode ser surpresa, e a ciência registrada protege a Manto
numa contestação. Cortável sem quebrar as histórias 1 a 3.

**Verificação**: cenário 14 do `verify_399.py` — a dona vê só as próprias cobranças, outro talento
recebe 404, e a ciência fica gravada com data.

**Cenários de aceite**:

1. **Dado** uma cobrança aprovada, **Quando** a Ana abre o Portal, **Então** ela vê a cobrança com o
   motivo, o valor, o que já foi quitado e o que falta. Cobrança aguardando aprovação ou cancelada antes
   de aprovada não aparece.
2. **Dado** um cachê Pago com desconto, **Quando** a Ana abre o histórico, **Então** a linha mostra
   "R$ 250,00 recebidos · R$ 150,00 descontados", e o total "Recebido" soma só o que entrou em dinheiro.
3. **Dado** a cobrança aberta no Portal, **Quando** a Ana clica em "Estou ciente", **Então** a tela
   interna passa a mostrar "Ciente em 22/12/2026".
4. **Dado** outro talento logado, **Quando** tenta abrir a cobrança da Ana pelo endereço, **Então**
   recebe "não encontrado".

---

### História 5 — Alterar o combinado e cancelar (Prioridade: P2)

A Ana pede para descontar menos por cachê. O Financeiro altera de R$ 150,00 para R$ 100,00 e os
próximos cachês passam a mostrar o novo desconto. Semanas depois a capa aparece: o Superadmin cancela a
cobrança, com o motivo. O que ainda não foi descontado deixa de ser; o que já foi descontado fica no
histórico da cobrança cancelada.

**Por que esta prioridade**: o combinado muda na vida real, e cobrança lançada errada precisa de saída.

**Verificação**: cenário 12 do `verify_399.py`.

**Cenários de aceite**:

1. **Dado** uma cobrança em aberto, **Quando** o Financeiro ou o Superadmin altera o valor por cachê ou
   troca a forma, **Então** os descontos previstos se refazem e os já gravados não mudam.
2. **Dado** uma cobrança em aberto, **Quando** o Superadmin cancela informando o motivo, **Então** ela
   fica "Cancelada", os descontos previstos somem da Planilha e os gravados continuam no histórico.
3. **Dado** uma cobrança, **Quando** o Financeiro tenta cancelar, **Então** o sistema recusa: cancelar
   é abrir mão do dinheiro, e isso é do Superadmin.
4. **Dado** uma cobrança com desconto já gravado, **Quando** o Superadmin tenta reduzir o valor total
   para menos do que já foi quitado, **Então** o campo aponta o mínimo possível.

---

### Casos de borda

- **A pessoa não tem cachê a pagar.** O saldo fica em aberto e a lista mostra "Sem cachê a pagar" ao
  lado. O caminho é o pagamento direto.
- **Cachê menor que o valor por cachê.** O desconto é o cachê inteiro; a linha fica a pagar R$ 0,00 e o
  resto fica para o cachê seguinte.
- **Duas cobranças em aberto para a mesma pessoa.** Desconta a mais antiga primeiro (pela data da
  aprovação). Num mesmo cachê, cada cobrança tira até o seu valor por cachê, e a soma nunca passa do
  cachê.
- **Cachê No banco ou Pago na hora da aprovação.** Não é tocado: o Pix já saiu.
- **Cachê com desconto gravado muda depois** (feature 368: valor alterado, pessoa trocada ou tirada,
  vaga ou evento excluído). O desconto gravado fica, com o nome do evento e do personagem guardados na
  hora, porque o Pix líquido já saiu. A diferença de cachê (383) continua contando o cachê lançado como
  quitado: desconto é pagamento.
- **Evento cancelado.** O cachê Não pago sai da Planilha e o desconto previsto vai para o próximo. O
  desconto já gravado fica.
- **Marcar em lote.** O lote de situação e o lote do Cora usam o mesmo desconto da linha.
- **Marcar o pagamento pela página do evento.** A página do evento mostra o cachê cheio, então não
  grava desconto: se a vaga tem desconto previsto, ela recusa e manda para a Planilha de Pagamentos.
  Voltar a vaga a Não pago por ali desfaz o desconto gravado, como na Planilha.
- **Dois cliques ao mesmo tempo.** Duas pessoas marcando cachês da mesma pessoa no mesmo instante nunca
  descontam mais que o saldo.
- **Pessoa da equipe com salário.** A cobrança alcança só os cachês dela (pela ficha de artista). O
  salário não é tocado.
- **Ficha de artista excluída.** A cobrança guarda o nome e fica no histórico; o saldo deixa de ser
  descontado.
- **Diferença de cachê (383) e multa de cancelamento paga ao elenco.** Não recebem desconto: só o item
  de cachê.

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Registro e aprovação**

- **FR-001**: O sistema DEVE permitir registrar uma cobrança de material contra uma ficha de artista,
  com: pessoa (obrigatório), o que foi (obrigatório), tipo (Perdido ou Danificado), evento (opcional,
  entre os eventos em que a pessoa esteve escalada), valor (obrigatório, maior que zero), forma de
  quitação, fotos (opcional, até seis) e observação (opcional).
- **FR-002**: A forma de quitação DEVE ser "Descontar dos cachês" (com um valor por cachê, ou "o cachê
  inteiro") ou "Pagamento direto". O desconto é automático: ninguém escolhe linha a linha.
- **FR-003**: Figurino, Casting, Financeiro e Superadmin DEVEM poder registrar. A cobrança DEVE nascer
  "Aguardando aprovação", e só o Superadmin aprova, podendo alterar valor e forma antes. Cobrança
  registrada por Superadmin nasce aprovada.
- **FR-004**: Enquanto aguarda aprovação, a cobrança NÃO DEVE descontar nada nem aparecer para a
  pessoa. Quem registrou e o Superadmin podem alterar ou excluir nesse estado.
- **FR-005**: Os Superadmins DEVEM receber um aviso interno quando uma cobrança espera aprovação, menos
  o autor.
- **FR-006**: O sistema DEVE guardar quem registrou, quem aprovou e quando, e gravar na auditoria cada
  mudança de situação, de valor e de forma.

**Desconto nos cachês**

- **FR-007**: Para cada pessoa com cobrança em aberto na forma "Descontar dos cachês", o sistema DEVE
  calcular o desconto previsto dos cachês Não pagos, do evento mais antigo para o mais novo, até o
  saldo acabar, respeitando o valor por cachê e nunca passando do valor do cachê.
- **FR-008**: A Planilha de Pagamentos DEVE mostrar, na linha do cachê com desconto, o selo "Desconto de
  material", o cachê cheio, o desconto e o valor a pagar. O valor da linha, os totais do mês, a
  exportação e o lote do Cora DEVEM usar o valor a pagar.
- **FR-009**: O desconto DEVE ser gravado quando a linha do cachê é marcada como No banco ou Pago, pela
  linha ou em lote, e desfeito quando ela volta a Não pago. Linha a pagar R$ 0,00 DEVE poder ser marcada.
  Toda outra porta que marca o pagamento de uma vaga (a página do evento, que também grava "Fora do
  banco") DEVE recusar a vaga com desconto previsto, apontando a Planilha, e desfazer o desconto
  gravado quando devolve a vaga a Não pago.
- **FR-010**: Se o desconto de uma linha mudou desde que a tela foi carregada, o sistema DEVE recusar a
  marcação daquela linha, sem gravar nada, e pedir para recarregar a Planilha.
- **FR-011**: A soma dos descontos gravados e dos pagamentos diretos de uma cobrança NUNCA DEVE passar
  do valor dela, mesmo com marcações simultâneas.
- **FR-012**: O desconto é caixa, nunca custo: DRE, custo do evento, teto de cachê e comissões DEVEM
  continuar lendo o cachê cheio. A diferença de cachê (383) DEVE continuar contando o cachê lançado
  como quitado.
- **FR-013**: O desconto gravado DEVE guardar a pessoa, o evento, o personagem e a data como estavam na
  hora, e sobreviver à alteração, à troca ou à exclusão da vaga e do evento.

**Pagamento direto**

- **FR-014**: Financeiro e Superadmin DEVEM poder registrar um pagamento direto numa cobrança em
  aberto, de qualquer forma de quitação, com data, valor (até o saldo) e comprovante obrigatório, e
  excluir um pagamento registrado por engano.

**Situação, saldo e acompanhamento**

- **FR-015**: O saldo DEVE ser o valor da cobrança menos os descontos gravados e os pagamentos diretos.
  A situação DEVE ser derivada: "Aguardando aprovação", "Em aberto" (saldo maior que zero), "Quitada"
  (saldo zero) ou "Cancelada". Desfazer um desconto ou excluir um pagamento reabre a quitada.
- **FR-016**: A página "Cobranças de material" DEVE listar as cobranças com pessoa, material, evento,
  valor, quitado, saldo e situação; filtrar por situação e por pessoa; e mostrar no topo o total em
  aberto e o total aguardando aprovação. O detalhe DEVE mostrar o histórico de descontos e pagamentos.
- **FR-017**: O histórico de descontos e pagamentos e os comprovantes DEVEM aparecer só para Financeiro
  e Superadmin. Figurino e Casting veem a lista, o valor, o saldo e a situação.
- **FR-018**: Financeiro e Superadmin DEVEM poder alterar a forma e o valor por cachê de uma cobrança em
  aberto. Só o Superadmin altera o valor total (nunca abaixo do já quitado) e cancela, com motivo
  obrigatório. Cancelar tira os descontos previstos e mantém os gravados.

**Portal do Artista**

- **FR-019**: A pessoa DEVE ver no Portal as próprias cobranças aprovadas (em aberto, quitadas e as
  canceladas depois de aprovadas), com material, tipo, evento, valor, quitado e saldo, e nunca as de
  outra pessoa.
- **FR-020**: A pessoa DEVE poder registrar "Estou ciente" uma vez por cobrança; a data aparece na tela
  interna. O desconto não espera a ciência.
- **FR-021**: No Portal, o cachê com desconto DEVE mostrar o que foi recebido em dinheiro e o que foi
  descontado, e os totais "Recebido" e "A receber" DEVEM considerar o desconto. O cachê ainda não
  pago com desconto previsto DEVE mostrar "Desconto previsto: R$ X", sem mudar o "A receber" até o
  desconto ser gravado.
- **FR-022**: Ao aprovar, o sistema DEVE enviar um e-mail à pessoa com o material, o valor e a forma de
  quitação, no tom do Portal (constituição XV), respeitando a trava de e-mail fora de produção.

### Entidades *(se houver dados)*

- **Cobrança de material**: a dívida de uma pessoa com a Manto por um material perdido ou danificado.
  Pessoa (ficha de artista, com o nome guardado), material, tipo, evento opcional (com título e data
  guardados), valor, forma de quitação, valor por cachê, observação, fotos, autor, aprovação (quem e
  quando), cancelamento (quem, quando e motivo), ciência da pessoa. Tabela nova; modelo em
  `app/models.py`, migration à mão.
- **Lançamento da cobrança**: cada valor que abate o saldo. É um desconto em cachê (ligado à vaga, com
  evento e personagem guardados) ou um pagamento direto (com data e comprovante). Tabela nova. No
  máximo um desconto por cobrança em cada vaga.
- **Vaga do evento** (`EventRole`, existente): não ganha coluna. O valor a pagar da Planilha passa a
  ser o cachê lançado menos os descontos da vaga.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- `GET /api/cobrancas-de-material` e `GET …/<id>` — Figurino, Casting, Financeiro, Superadmin; o
  histórico de lançamentos e os comprovantes só saem para Financeiro e Superadmin (decidido na
  serialização).
- `POST /api/cobrancas-de-material` — Figurino, Casting, Financeiro, Superadmin.
- `PATCH …/<id>` e `DELETE …/<id>` — aguardando aprovação: o autor e o Superadmin; em aberto: forma e
  valor por cachê para Financeiro e Superadmin, valor total só Superadmin; `DELETE` nunca depois de
  aprovada.
- `POST …/<id>/aprovar` e `POST …/<id>/cancelar` — só Superadmin.
- `POST …/<id>/pagamentos` e `DELETE …/<id>/pagamentos/<pid>` — Financeiro, Superadmin.
- `POST …/<id>/fotos` e `DELETE …/<id>/fotos/<fid>` — quem pode alterar a cobrança naquele estado.
- `GET /api/financeiro/pagamentos`, `POST …/pagamentos/set-status`, `POST …/pagamentos/bulk-action` e
  `GET …/pagamentos/export` (alterados) — o gate de hoje (Financeiro, Superadmin).
- `GET /api/portal/cobrancas-de-material` e `POST /api/portal/cobrancas-de-material/<id>/ciente` — o
  dono do recurso: filtra pelo talento da sessão, 404 para id alheio.
- Arquivos (fotos e comprovantes): pasta própria em `/uploads`, com o papel conferido pelo despacho de
  arquivos (feature 216). Linhas novas na tabela de `docs/01` §4.3.

## Verificação (`verify_399.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/399-cobranca-de-material/verify_399.py`, contra o espelho `manto_399` (o `manto_local`
está numa migration anterior à 363; exceção registrada no `plan.md`), com `FLASK_ENV=development` e
`MANTO_SEM_THREADS=1`. Login só por `POST /api/auth/login`; escrita conferida por conexão separada;
limpeza no `finally`. Os eventos são descartáveis da plataforma (`source="platform"`, `google_event_id`
com o prefixo do verify, como nos verifies da 368 e da 383: o sync do Google não os toca), com as
vagas do próprio título, e os talentos são descartáveis: o desconto previsto alcança todo cachê Não
pago da pessoa, então talento real do espelho não serve.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Figurino registra a cobrança | nasce aguardando, saldo = valor, Planilha intocada | não |
| 2 | Figurino, Casting e Financeiro tentam aprovar | 403 | **sim** |
| 3 | Superadmin altera o valor e aprova; Superadmin registra outra | em aberto com quem e quando; a dele nasce aprovada | não |
| 4 | Planilha com a cobrança em aberto | desconto previsto no primeiro cachê Não pago, valor a pagar e totais líquidos | não |
| 5 | Marcar No banco | lançamento gravado, saldo cai, `cache_value` igual, custo do evento e DRE iguais ao centavo | não |
| 6 | Marcar com o desconto visto diferente do atual | 409, nada gravado | **sim** |
| 7 | Voltar a Não pago | lançamento desfeito, saldo volta | não |
| 8 | Três cachês, saldo menor que dois descontos | 150, 50 e zero; quitada ao gravar o segundo | não |
| 9 | "O cachê inteiro" e cachê menor que o valor por cachê | a pagar R$ 0,00, marcável, fora do lote | não |
| 10 | Pagamento direto com comprovante; depois excluído | saldo cai e quita; excluir reabre | não |
| 11 | Pagamento maior que o saldo; pagamento sem comprovante | 400 com o campo apontado | **sim** |
| 12 | Superadmin cancela com motivo; Financeiro tenta cancelar; cancelar sem motivo | previsto some, gravado fica; 403; 400 | **sim** (os dois últimos) |
| 13 | Marcar em lote duas vagas da mesma pessoa | mesmo resultado da linha, soma ≤ saldo | não |
| 14 | Portal: a dona lê e dá ciência; outro talento lê a mesma | dados e ciência gravados; 404 | **sim** (o segundo) |
| 15 | Duas marcações simultâneas de vagas da mesma pessoa | soma dos descontos nunca passa do saldo | não |
| 16 | Vaga Paga com desconto é excluída e tem a pessoa trocada | o lançamento fica com evento e personagem guardados | não |
| 17 | Comercial e Marketing leem e criam | 403 | **sim** |
| 18 | Limpeza | cobranças, lançamentos, arquivos, eventos, talentos e usuários descartáveis (`roles.clear()` antes) | — |

Conferência de tela: "Cobranças de material" (lista, registro, detalhe, aprovação), a Planilha de
Pagamentos com uma linha descontada e uma a pagar R$ 0,00, e o resumo do lote do Cora — em 390 px e em
desktop. Portal do Artista: a lista de cobranças e o histórico com um cachê descontado, em viewport
mobile.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Registrar uma cobrança leva menos de um minuto, sem sair da página.
- **SC-002**: Todo cachê pago pela Planilha a uma pessoa com cobrança em aberto sai com o desconto
  certo sem nenhuma conta manual, e o total do lote do Cora bate com a soma dos valores a pagar ao
  centavo.
- **SC-003**: Em nenhuma situação a soma do que foi descontado e pago passa do valor da cobrança.
- **SC-004**: O dono responde "quanto a equipe deve à Manto, e quem" numa tela só.
- **SC-005**: DRE, custo do evento e comissões de qualquer mês são iguais, ao centavo, antes e depois de
  uma cobrança ser descontada.
- **SC-006**: A pessoa cobrada encontra no Portal, sem perguntar a ninguém, o motivo, o valor e quanto
  falta.

## Fora de escopo

- Desconto em salário de quem é contratado (CLT): tem regra legal própria e passa pelo contador.
- Inventário de peças por unidade e registro digital de retirada e devolução do figurino.
- Ligar a cobrança ao pedido de manutenção ou de compra do Figurino (o conserto e a reposição seguem
  como gasto, pelo caminho de hoje).
- Devolver à pessoa o que já foi descontado de uma cobrança cancelada: paga-se por gasto extra.
- Linha própria na DRE para o valor recuperado. A página mostra o total; a DRE não muda.
- Juros, multa e parcelamento por data. O ritmo do desconto é o dos cachês.
- Foto do material visível no Portal (o Portal mostra o texto).
- Texto de contrato ou termo que autorize o desconto: é texto jurídico.
- Página Jinja de pagamentos (não servida em produção): não ganha o desconto.

## Docs a atualizar

`docs/01` §3 (endpoints), §4.3 (gates) e schema das duas tabelas; `docs/02` (página nova, Planilha,
Portal); `docs/03` (entrada no topo); `docs/regras-de-negocio/financeiro.md` (Planilha: desconto de
material) e `portal-do-artista.md`; nota em `docs/decisoes/` ("Desconto de material é lançamento da
cobrança, gravado quando o cachê vai para o banco; o cachê cheio continua sendo o custo"); `docs/05`
(a página Jinja de pagamentos sem o desconto; o valor recuperado fora da DRE).

Lidos antes desta spec: `docs/regras-de-negocio/financeiro.md` (Planilha de Pagamentos, 331, 353, 368,
378, 383, 387), `gastos.md`, `portal-do-artista.md` · decisões
`2026-12-10-diferenca-de-cache-linha-propria.md`, `2026-12-01-alteracao-de-cache-depois-do-banco.md`,
`2026-11-25-pessoa-da-equipe-ligada-a-ficha-de-artista.md`, `2026-11-30-abas-de-modulo-no-shell.md`,
`2026-07-21-nucleo-em-ops-sem-repositorio.md`.

## Premissas

- A pessoa cobrada é sempre uma ficha de artista (`Talent`): é nela que o cachê mora. Quem é da equipe
  e também é escalado tem as duas fichas ligadas (363).
- O valor é informado por quem registra e conferido pelo Superadmin. O sistema não calcula preço de
  reposição.
- O desconto vale para qualquer cachê ainda Não pago, inclusive de evento anterior ao registro.
- O adicional de viagem (fora de SP) não entra no item de cachê da Planilha e por isso não é descontado.
- Não há botão "Recusar": o Superadmin cancela a cobrança que espera aprovação, com o motivo.
- O valor recuperado não é receita na DRE nesta entrega. Como tratar na contabilidade é pergunta para o
  contador.
- O nome na tela é "Cobrança de material"; na Planilha, o selo é "Desconto de material".
- Risco a conhecer: descontar de prestador sem combinado escrito pode ser contestado. A ciência no
  Portal e o e-mail ajudam, mas não substituem o combinado no contrato ou termo de quem trabalha com a
  Manto.
