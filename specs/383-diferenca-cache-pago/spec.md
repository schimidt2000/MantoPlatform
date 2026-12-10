# Feature 383 — Cachê que sobe depois de pago manda só a diferença para a Planilha

**Branch**: `383-diferenca-cache-pago` (da `main`, worktree `C:\tmp\mp383`) · **Created**: 2026-12-09 ·
**Status**: Spec confirmada (10/12) · **Migration**: `f383a1b2c3d4` — tabela nova e uma coluna (aditiva) · **Nível**: 1
(feature) — constituição, Princípio VI

**Input**: pedido do dono: "Eu já paguei para a Débora de forma antecipada os 900. Se eu colocar lá
1.650 […] a Gabi, que não tá sabendo, vai lá e coloca 1.650 para pagar para ela, ela vai receber
dobrado. […] Era R$ 200 o cachê, aí foi pago, atualizou para 250: eu acho que tem que ir para ser
aprovado pelo Superadmin, tem que ir para a Planilha só a diferença, porque 200 já foi pago. E aí isso
serviria para corrigir tanto o da Débora quanto os outros, os Zentais e todo o restante."

## O pedido, nas palavras do dono *(obrigatório)*

Na semana de 03 a 05/12/2026 quatro acertos de cachê chegaram depois de o pagamento da semana ter
saído, todos por WhatsApp, e nenhum tinha caminho no sistema:

| Quem | Evento | Foi pago | O certo | Falta |
|---|---|---|---|---|
| Débora Zampieri | Natal Thermas, 05/12 (Ator Cantor) | R$ 900,00 | R$ 1.650,00 (cachê + transporte) | R$ 750,00 |
| Raul Vargas | Ratatouille, 03/12 (Linguine) | R$ 250,00 | R$ 300,00 (uma hora a mais) | R$ 50,00 |
| Giovanny Novaes | Ratatouille, 03/12 (Ratatouille) | R$ 250,00 | R$ 300,00 | R$ 50,00 |
| Carla Fernanda, Izabelle e Laura | Zentais, 04/12 | R$ 300,00 cada | R$ 350,00 cada | R$ 150,00 |

Como o sistema se comporta hoje (feature 368, em produção desde 07/12/2026): mudar o cachê de uma vaga
No banco ou Paga é permitido, a situação da vaga **não muda**, os Superadmins são avisados e a Planilha
de Pagamentos mostra "era R$ 250,00, agora R$ 300,00" até um Superadmin clicar "Conferido". O medo do
dono (a vaga voltar a aparecer com R$ 1.650,00 para pagar) não acontece mais. O que falta é o outro
lado: **a diferença não vira linha a pagar**. Alguém tem de lembrar de fazer um Pix por fora, e nada
registra que ele foi feito. A própria spec da 368 deixou isso de fora ("Desfazer ou acertar o pagamento
automaticamente (estorno, diferença a pagar): o Financeiro decide").

O que o dono pediu em 09/12/2026:

- Cachê que **sobe** em vaga já paga gera, na Planilha, uma linha **só com a diferença**.
- Essa linha **espera a aprovação de um Superadmin** antes de poder ser paga.
- O que já foi pago continua pago: ninguém vê o valor cheio para pagar de novo.
- A mesma regra serve para a hora extra no dia do evento (feature 374), quando ela for publicada.

## Clarifications

### Session 2026-12-10

- Q: No banco vale igual a Pago (o valor lançado no banco não é reescrito, a diferença vira linha
  própria)? → A: sim.
- Q: Superadmin que altera o cachê precisa aprovar a própria diferença? → A: não; ela nasce aprovada.
- Q: Há botão "Recusar"? → A: não; nega-se alterando o cachê de volta, e a diferença some.
- Q: Cachê que desce gera desconto automático? → A: não; só o "Pago a mais" até o "Conferido".
- Q: O portal do artista (pago × a receber) entra? → A: entra como História 5 (P3), cortável.

## Cenários e Verificação *(obrigatório)*

### História 1 — A diferença vira uma linha própria na Planilha (Prioridade: P1)

O Casting corrige o cachê do Raul no Ratatouille, de R$ 250,00 para R$ 300,00, depois de a vaga já estar
Paga. A vaga continua Paga com os R$ 250,00 que saíram. Na Planilha de Pagamentos nasce uma linha
"Diferença de cachê" de R$ 50,00, no nome do Raul, com o evento e o personagem, aguardando aprovação.
Quem salvou vê, no mesmo clique, que a diferença foi para a Planilha.

**Por que esta prioridade**: é o pedido. Sem a linha, a diferença depende de alguém lembrar, e o
Financeiro não tem onde marcar que pagou.

**Verificação**: cenários 1, 5, 6 e 7 do `verify_383.py`, contra o espelho da feature, pelas portas do
card do Casting e do "Editar tudo".

**Cenários de aceite**:

1. **Dado** uma vaga Paga com o Raul e cachê R$ 250,00, **Quando** o Casting salva R$ 300,00,
   **Então** o cachê da vaga fica R$ 300,00, a vaga continua Paga, o item da vaga na Planilha mostra os
   R$ 250,00 que foram pagos, e nasce uma linha "Diferença de cachê" de R$ 50,00 para o Raul,
   aguardando aprovação.
2. **Dado** o mesmo salvamento, **Então** quem salvou vê: "Este pagamento já estava pago. A diferença
   de R$ 50,00 vai para a Planilha de Pagamentos depois da aprovação de um Superadmin."
3. **Dado** uma vaga No banco com a Débora e cachê R$ 900,00, **Quando** o cachê vai a R$ 1.650,00,
   **Então** o item da vaga continua No banco com R$ 900,00 (o que foi lançado no banco) e nasce a
   linha de diferença de R$ 750,00, aguardando aprovação.
4. **Dado** uma diferença de R$ 50,00 ainda não paga (aguardando aprovação ou aprovada), **Quando** o
   cachê sobe de novo, de R$ 300,00 para R$ 350,00, **Então** continua existindo **uma** linha de
   diferença para a vaga, agora de R$ 100,00, e ela volta a aguardar aprovação.
5. **Dado** uma diferença de R$ 50,00 já No banco ou Paga, **Quando** o cachê sobe de R$ 300,00 para
   R$ 350,00, **Então** nasce uma nova linha só com os R$ 50,00 novos; a anterior não muda.
6. **Dado** uma diferença ainda não paga, **Quando** o cachê volta ao valor que já foi pago
   (R$ 300,00 → R$ 250,00), **Então** a linha de diferença deixa de existir.
7. **Dado** uma vaga Não paga, **Quando** o cachê muda, **Então** nada disto acontece: é o fluxo normal
   do Casting.

---

### História 2 — O Superadmin aprova e o Financeiro paga só a diferença (Prioridade: P1)

A Maria Gabriella abre a Planilha e vê a linha do Raul aguardando aprovação. Ela aprova. A linha passa a
Não pago e segue o caminho de qualquer cachê: entra no lote de Pix, vai para No banco, vira Pago. Em
nenhum momento a vaga original muda de situação.

**Por que esta prioridade**: a aprovação é o controle que o dono pediu, e o pagamento da linha é o que
fecha o caso.

**Verificação**: cenários 2, 2b, 3 e 4 do `verify_383.py`.

**Cenários de aceite**:

1. **Dado** uma diferença aguardando aprovação, **Quando** um Superadmin clica "Aprovar", **Então** a
   linha passa a Não pago, fica gravado quem aprovou e quando, e as alterações pendentes daquela vaga
   (o "era R$ 250,00, agora R$ 300,00" da 368) ficam conferidas no mesmo clique.
2. **Dado** uma diferença aguardando aprovação, **Quando** um usuário do Financeiro que não é
   Superadmin tenta aprovar, **Então** recebe 403 e a linha continua aguardando (cenário que DEVE
   falhar).
3. **Dado** uma diferença aguardando aprovação, **Quando** alguém tenta marcá-la No banco ou Paga,
   **Então** a ação é recusada com "Esta diferença aguarda a aprovação de um Superadmin." (cenário que
   DEVE falhar).
4. **Dado** uma diferença aprovada, **Quando** o Financeiro a marca No banco e depois Paga, **Então**
   a situação da linha muda e a situação e o valor do item da vaga não mudam.
5. **Dado** um Superadmin que altera o cachê ele mesmo, **Então** a diferença já nasce aprovada por
   ele (Não pago), sem segundo clique.
6. **Dado** uma diferença aguardando aprovação, **Então** ela não entra no lote de Pix do Cora nem na
   soma "a pagar" da Planilha; aprovada e Não paga, entra como qualquer item, somada na mesma chave
   Pix da pessoa.

---

### História 3 — Cachê que desce mostra o que foi pago a mais (Prioridade: P2)

O Casting baixa para R$ 200,00 um cachê de R$ 250,00 que já foi pago. Não nasce linha nenhuma. A
Planilha mostra "Pago a mais: R$ 50,00" na vaga e no bloco de alterações pendentes, até um Superadmin
clicar "Conferido" depois de decidir o que fazer.

**Por que esta prioridade**: é o caso inverso, mais raro. Hoje ele já aparece como "era, agora"; a
história só troca o texto pelo número que interessa.

**Verificação**: cenário 8 do `verify_383.py`.

**Cenários de aceite**:

1. **Dado** uma vaga Paga com R$ 250,00, **Quando** o cachê vai a R$ 200,00, **Então** nenhuma linha
   de diferença nasce, o item da vaga mostra "Pago a mais: R$ 50,00" e a alteração fica pendente até o
   "Conferido" do Superadmin, como na 368.
2. **Dado** uma diferença de R$ 50,00 já paga (R$ 300,00 no total), **Quando** o cachê desce para
   R$ 280,00, **Então** a Planilha mostra "Pago a mais: R$ 20,00" e nada do que foi pago muda.

---

### História 4 — Trocar, tirar a pessoa ou excluir a vaga com diferença em aberto (Prioridade: P2)

O Casting troca a pessoa de uma vaga que tem uma diferença ainda não paga. A diferença era da pessoa que
saiu e ainda não tinha sido paga: ela deixa de existir. O resto segue a 368 (os Superadmins são
avisados, quem entra começa Não pago).

**Por que esta prioridade**: sem isto sobra na Planilha uma linha a pagar para quem não está mais na
vaga.

**Verificação**: cenário 9 do `verify_383.py`.

**Cenários de aceite**:

1. **Dado** uma vaga Paga com diferença ainda não paga, **Quando** a pessoa é trocada, tirada da
   escala ou a vaga é excluída, **Então** a diferença em aberto deixa de existir e o registro da 368
   nasce como hoje.
2. **Dado** uma vaga com diferença já No banco ou Paga, **Quando** a pessoa é trocada, tirada ou a
   vaga é excluída, **Então** a linha paga continua na Planilha como histórico, e o registro da 368
   traz o total que saiu para aquela pessoa (R$ 250,00 + R$ 50,00).

---

### História 5 — O artista vê o que já recebeu e o que falta (Prioridade: P3)

O Raul abre o portal e vê o Ratatouille com R$ 300,00: R$ 250,00 pagos e R$ 50,00 a receber. Hoje ele
veria R$ 300,00 "PAGO" sem ter recebido os R$ 50,00.

**Por que esta prioridade**: dois dos quatro casos chegaram com o print do portal. Não é o pedido do
dono; entra por último e pode sair da entrega sem prejudicar as outras histórias.

**Verificação**: cenário 12 do `verify_383.py` e conferência de tela do portal em 390 px.

**Cenários de aceite**:

1. **Dado** uma vaga Paga com diferença ainda não paga, **Quando** o artista abre o evento ou o
   histórico no portal, **Então** vê o cachê cheio, a parte paga e "A receber: R$ 50,00"; os totais
   "Recebido" e "A receber" do histórico seguem a mesma conta.

### Casos de borda

- Vaga de presença (sem cachê) e vaga sem pessoa nunca geram diferença: não há pagamento.
- Salvar o mesmo valor (inclusive "300" × "300,00") não é mudança.
- A mudança sai do teto: a conta usa o valor **gravado**, não o digitado.
- Evento cancelado: as travas da 306 e da 312 continuam recusando a mudança de valor; nenhuma
  diferença nasce.
- A diferença pertence ao **mês do evento**, como o cachê. Não paga, aparece também na Planilha do mês
  atual, pela regra dos atrasados (331).
- O custo do evento, a DRE e o teto de cachê continuam lendo o cachê da vaga. A linha de diferença é
  caixa, nunca um segundo custo: criar, aprovar ou pagar a diferença não muda nenhum relatório.
- A soma do item da vaga com as diferenças dela (em aberto, No banco e pagas) é sempre igual ao cachê
  atual, enquanto o cachê for maior ou igual ao que já saiu.
- Dois Superadmins aprovam a mesma diferença ao mesmo tempo: vale o primeiro; o segundo não muda quem
  aprovou.
- Aprovação e mudança de cachê ao mesmo tempo: se o valor da diferença mudou entre a tela e o clique, a
  aprovação é recusada com "O valor desta diferença mudou. Confira e aprove novamente."
- O "Excluir" da própria Planilha sobre o item da vaga: fora desta feature, como na 368.
- Alteração antiga já conferida (o show de 06/12, R$ 350,00 → R$ 525,00) não gera diferença retroativa.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: Para cada vaga, o sistema DEVE saber quanto já saiu para a pessoa escalada: o valor da
  vaga no momento em que foi ao banco ou foi paga, mais as diferenças dela que estão No banco ou Pagas
  ("valor que já saiu").
- **FR-002**: Quando o cachê de uma vaga No banco ou Paga muda, com a mesma pessoa, e o cachê novo é
  **maior** que o valor que já saiu, o sistema DEVE manter uma linha de diferença em aberto, de valor
  igual a cachê atual − valor que já saiu, na mesma gravação da mudança.
- **FR-003**: Cada vaga DEVE ter no máximo **uma** diferença em aberto (aguardando aprovação ou
  aprovada e Não paga). Nova mudança de cachê recalcula essa linha; se o valor dela muda, ela volta a
  aguardar aprovação; se chega a zero, ela deixa de existir.
- **FR-004**: A situação e o valor do item da vaga na Planilha NÃO DEVEM mudar por causa da diferença:
  o item mostra o que foi ao banco ou foi pago, e continua No banco ou Pago.
- **FR-005**: A linha de diferença DEVE trazer evento, data, personagem, pessoa, chave Pix da pessoa,
  valor, quem alterou o cachê, quando, e o "era → agora" que a originou.
- **FR-006**: Só o Superadmin DEVE poder aprovar uma diferença. A aprovação guarda quem e quando, leva a
  linha a Não pago e marca como conferidas as alterações pendentes daquela vaga.
- **FR-007**: Diferença aguardando aprovação NÃO DEVE poder ser marcada No banco nem Paga, não entra no
  lote de Pix e não soma no total a pagar.
- **FR-008**: Diferença aprovada DEVE seguir as mesmas regras de um item de cachê na Planilha: Não pago
  → No banco → Pago, seleção, lote de Pix do Cora (378), atrasados (331).
- **FR-009**: Mudança de cachê feita por um Superadmin DEVE gerar a diferença já aprovada por ele.
- **FR-010**: Quando o cachê novo é **menor** que o valor que já saiu, o sistema NÃO DEVE criar linha;
  a Planilha DEVE mostrar "Pago a mais: R$ X" no item da vaga e no bloco de alterações pendentes, até o
  "Conferido" do Superadmin.
- **FR-011**: Trocar a pessoa, tirá-la da escala ou excluir a vaga DEVE apagar a diferença em aberto da
  vaga; diferença No banco ou Paga fica como histórico, com o nome da pessoa guardado como texto.
- **FR-012**: A regra DEVE valer em todas as portas que hoje registram alteração de cachê depois do
  banco (card do Casting, "Editar tudo", "Remover vaga") e em qualquer porta nova que passe pelo mesmo
  núcleo, inclusive a aplicação da hora extra (374) quando publicada.
- **FR-013**: Quem salvou DEVE ver, na resposta, o valor da diferença e que ela aguarda aprovação (ou
  que já está na Planilha, se quem salvou é Superadmin). O aviso do sino aos Superadmins (368) DEVE
  dizer o valor da diferença e levar à Planilha do mês do evento.
- **FR-014**: Custo do evento, DRE, teto e totais por talento DEVEM continuar saindo do cachê da vaga;
  nenhuma diferença é somada como custo.
- **FR-015**: O portal do artista DEVE mostrar, na vaga com diferença em aberto, a parte paga e a parte
  a receber (História 5).

### Entidades

- **Diferença de cachê**: o que falta pagar a uma pessoa por uma vaga cujo cachê subiu depois de ir ao
  banco ou ser pago. Guarda vaga e evento (sem depender deles para existir), personagem e pessoa como
  texto, valor, situação de aprovação (aguardando, aprovada, por quem e quando) e situação de pagamento
  (Não pago, No banco, Pago, quando). Liga-se às alterações de cachê da 368 pela vaga. Modelo em
  `app/models.py`, migration à mão.
- **Alteração de cachê (368)**: continua como está; é conferida pela aprovação da diferença da mesma
  vaga.

### RBAC

- `GET /api/financeiro/pagamentos` (alterado: traz as linhas de diferença e o valor que já saiu de cada
  vaga) — Financeiro, Superadmin (sem mudança).
- Aprovar a diferença (endpoint novo) — só Superadmin; linha na tabela de `docs/01` §4.3.
- Marcar situação de pagamento (alterado: aceita a linha de diferença; recusa a não aprovada) —
  Financeiro, Superadmin (sem mudança).
- Portas de escrita do cachê (alteradas: devolvem a frase nova) — papéis sem mudança.
- Portal do artista (alterado: parte paga e parte a receber) — o próprio artista, como hoje.

## Verificação (`verify_383.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/383-diferenca-cache-pago/verify_383.py`, contra o espelho `manto_383` (o `manto_local`
está em migration de outra branch; exceção ao Princípio VIII a registrar no `plan.md`), com
`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`. Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; limpeza no `finally`. Vaga de teste:
uma `EventRole` existente com `talent_id IS NULL` (nunca `character_name` inventado), com valor, pessoa
e situação restaurados no fim.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Casting sobe cachê de vaga Paga (250 → 300) pelo card | vaga segue Paga; item da vaga com 250; diferença de 50 aguardando; frase na resposta | não |
| 2 | Financeiro (não Superadmin) tenta aprovar | 403; continua aguardando | **sim** |
| 2b | marcar No banco uma diferença não aprovada | recusa; situação intacta | **sim** |
| 3 | Superadmin aprova | diferença Não paga; quem/quando; alterações da vaga conferidas | não |
| 4 | Financeiro marca a diferença No banco e Paga | situação e valor do item da vaga intactos | não |
| 5 | vaga No banco sobe (900 → 1.650) | item da vaga segue No banco com 900; diferença de 750 | não |
| 6 | duas subidas antes de pagar; subida depois de aprovar; subida depois de pagar | uma linha recalculada e de volta à aprovação; depois de paga, linha nova só com o delta | não |
| 7 | cachê volta ao valor pago | diferença em aberto some; pelo "Editar tudo" vale o mesmo | não |
| 8 | cachê desce abaixo do que saiu | nenhuma linha; "pago a mais" no payload; Conferido do Superadmin | não |
| 9 | trocar pessoa, tirar pessoa, excluir vaga | diferença em aberto some; diferença paga fica; registro da 368 com o total | não |
| 10 | Superadmin altera o cachê | diferença nasce aprovada por ele | não |
| 11 | custo do evento e DRE do mês antes × depois de criar, aprovar e pagar a diferença | números idênticos (a diferença não é custo) | não |
| 12 | Planilha do mês atual com evento do mês anterior; portal do artista | diferença não paga aparece nos atrasados; portal com pago e a receber | não |
| 13 | limpeza | diferenças, alterações, avisos e usuários descartáveis apagados (`roles.clear()` antes do usuário); vaga restaurada | — |

Conferência de tela: Planilha de Pagamentos (linha "Diferença de cachê", selo "Aguardando aprovação",
botão "Aprovar" só para o Superadmin, item da vaga com o valor que saiu, "Pago a mais", resumo do lote
do Cora sem a diferença não aprovada), card do Casting (frase depois de salvar) e portal do artista, em
desktop e em 390 px.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Nos quatro casos de 03 a 05/12/2026, corrigir o cachê na vaga basta: a diferença aparece
  na Planilha sem ninguém mandar mensagem ao Financeiro.
- **SC-002**: Nenhuma vaga No banco ou Paga volta a aparecer com o valor cheio para pagar depois de o
  cachê subir: quem abre a Planilha sem saber da história paga, no máximo, a diferença.
- **SC-003**: 100% das diferenças pagas passaram pela aprovação de um Superadmin, com nome e hora.
- **SC-004**: O total do mês na DRE e o custo de cada evento são os mesmos antes e depois de a
  diferença existir.
- **SC-005**: O artista que abre o portal sabe quanto já recebeu e quanto falta daquele evento.

## Fora de escopo

- Descontar automaticamente o "pago a mais" de um pagamento futuro ou cobrar de volta: o Superadmin
  decide e clica "Conferido".
- Botão "Recusar": quem não concorda com a subida altera o cachê de volta, e a diferença some (cenário
  6 da História 1).
- Diferença retroativa para alterações já conferidas antes desta feature.
- Pagar parte do cachê antes do evento (o adiantamento de combustível que a Débora pediu): a vaga
  continua sendo um pagamento só.
- Mudar quem pode alterar cachê, o teto ou a conta da hora extra (374).
- Comissão, BV, salário e gastos: têm regra própria.
- A tela Jinja da Planilha (não servida em produção).
- Avisar o artista por e-mail ou WhatsApp sobre a diferença.

## Docs a atualizar

`docs/01` (tabela nova, endpoint de aprovação em §4.3, campos novos de `/api/financeiro/pagamentos` e
do portal), `docs/02` (Planilha de Pagamentos, card do Casting, portal), `docs/03` (entrada no topo),
`docs/regras-de-negocio/financeiro.md` (Planilha: diferença de cachê, ao lado do parágrafo da 368) e
`docs/regras-de-negocio/agenda-e-eventos.md` (item 10, frase para quem salvou), nota nova em
`docs/decisoes/` (a diferença é linha própria e a aprovação confere a alteração; liga-se à decisão de
2026-12-01, que continua vigente), `docs/05` se sobrar dívida.

Lidos antes desta spec: `docs/regras-de-negocio/financeiro.md` (Planilha de Pagamentos, feature 368,
atrasados da 331, lote do Cora da 378) · `docs/regras-de-negocio/agenda-e-eventos.md` (item 10) ·
`docs/decisoes/2026-12-01-alteracao-de-cache-depois-do-banco.md` ·
`specs/368-cache-alterado-no-banco/spec.md` · specs da 373 e da 374 nas branches (as duas só seguem a
368) · `docs/00` §4, §5 e §6 · constituição, Princípio XV.

## Premissas

Decididas por mim onde o pedido não disse; as quatro primeiras foram confirmadas pelo dono em
10/12/2026 (ver Clarifications).

- **No banco vale igual a Pago.** O valor lançado no banco não é reescrito; a diferença vira linha
  própria. (O dono falou de "foi pago"; a 368 trata as duas situações juntas, e reexportar um item No
  banco é pagar duas vezes.)
- **Superadmin que altera o cachê não precisa aprovar a si mesmo**: a diferença nasce aprovada.
- **Não há "Recusar"**: para negar, altera-se o cachê de volta.
- **Cachê que desce não gera desconto automático**: só o "Pago a mais" até o "Conferido".
- A linha em aberto que muda de valor volta a aguardar aprovação, mesmo se já estava aprovada.
- A aprovação confere, no mesmo clique, as alterações pendentes da vaga (não há dois cliques para o
  mesmo fato).
- A diferença pertence ao mês do evento, como o cachê.
- O sino continua indo só aos Superadmins, menos o autor (368).
- O portal entra como História 5 (P3) e pode ser cortado.
