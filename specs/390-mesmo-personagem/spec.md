# Feature 390 — "É o mesmo personagem": a vaga acompanha o nome novo do título

**Branch**: `390-mesmo-personagem` (da `main`, `a0a91452`) · **Created**: 2026-12-16 · **Status**: Rascunho ·
**Migration**: nenhuma · **Nível**: 1 (endpoint novo + tela) — constituição, Princípio VI

**Input**: pedido do dono: "antes estava escrito só Pato Donald, aí foi colocada uma pessoa e agora trocou o
nome para Pato Donald Natal. […] O que eu poderia fazer é falar que esse novo Pato Donald Natal é a pessoa que
está lá, entendeu? Para não precisar ter que excluir a pessoa, aparecer a vaga com o nome correto e trocar."

## Clarifications

### Session 2026-12-16

- Q: Figurino ao trocar o nome da vaga? → A: confirmado pelo dono ("Segue"): se existir ficha com o nome
  novo, a vaga passa a ela e o figurino volta a pendente; sem ficha do nome novo, fica a antiga (FR-010).
- Q: Quem pode usar? → A: Casting e Superadmin (premissa aceita junto).

## O pedido, nas palavras do dono *(obrigatório)*

Print do evento de 17/12/2026 (#1574, R&I, 17h40–19h40) no celular, faixa amarela no topo:

> **Vaga a mais** — PATO DONALD saiu do título do evento, e há 1 vaga ocupada. Remova da escala quem não vai
> mais; a vaga que ficar vazia sai sozinha. [Ciente]

O que aconteceu (banco de produção, 16/12/2026):

- 11/12, 21h43: o Diogo removeu a vaga "Pato Donald Natal", criou "PATO DONALD" e escalou o Kauan Augusto
  (R$ 250, convite pendente). O título passou a dizer PATO DONALD.
- 16/12, 14h04: uma edição no Google Agenda trocou o título de volta para PATO DONALD NATAL. O sync (feature 339)
  viu "PATO DONALD saiu do título", marcou a vaga do Kauan como sobrando e avisou o Casting e o Superadmin.
- Não existe vaga "PATO DONALD NATAL": o evento nasceu na plataforma, e nesse caso o sync nunca cria vaga.

Hoje a única saída que a tela oferece é tirar o Kauan da escala, criar a vaga com o nome novo e escalá-lo de
novo, o que perde a situação do convite e repete o trabalho. O dono quer dizer, no próprio aviso, que o nome
novo **é a mesma vaga**.

## Cenários e Verificação *(obrigatório)*

### História 1 — Dizer que o nome novo é a mesma vaga (Prioridade: P1)

O Casting abre o evento, vê a faixa "Vaga a mais" e, além de "Ciente", encontra **"É o mesmo personagem"**.
O botão mostra os nomes que entraram no título e ainda não têm vaga (aqui, só PATO DONALD NATAL). Ao escolher
um, a vaga do Kauan passa a se chamar PATO DONALD NATAL, com a mesma pessoa, o mesmo cachê, a mesma situação de
pagamento e o mesmo convite. A faixa some para todos, e o histórico conta o que foi feito.

**Por que esta prioridade**: é o pedido inteiro; sem isso o Casting continua excluindo e reescalando.

**Verificação**: cenários 1 a 4 do `verify_390.py`.

**Cenários de aceite**:

1. **Dado** um evento da plataforma com a vaga ocupada PATO DONALD marcada como sobrando e o título pedindo
   PATO DONALD NATAL sem vaga, **Quando** o Casting escolhe "É o mesmo personagem" → PATO DONALD NATAL,
   **Então** a vaga passa a se chamar PATO DONALD NATAL e conserva pessoa, cachê, limite, situação de
   pagamento, convite e data da escalação; deixa de estar marcada como sobrando; o aviso deixa de ser pendente
   para todos; o histórico do evento registra "PATO DONALD virou PATO DONALD NATAL (mesma pessoa)".
2. **Dado** o mesmo cenário, **Quando** a ação termina, **Então** o título do evento não muda (já está certo),
   nenhum e-mail sai para o artista e nada é escrito no Google Agenda.
3. **Dado** a vaga já No banco ou Paga, **Quando** o Casting faz a mesma ação, **Então** ela funciona igual e
   não gera alteração de cachê nem diferença (o valor não mudou).
4. **Dado** que, entre abrir a tela e clicar, o título mudou de novo e já não pede o nome escolhido (ou a vaga
   já não está sobrando), **Quando** o Casting confirma, **Então** nada muda e a tela diz o motivo.

---

### História 2 — Evento do Google, que já criou a vaga vazia do nome novo (Prioridade: P1)

Em evento que nasceu no Google Agenda, o sync cria a vaga do nome que entrou no título. Fica a vaga ocupada
PATO DONALD (sobrando) e uma vaga vazia PATO DONALD NATAL. "É o mesmo personagem" oferece PATO DONALD NATAL; ao
escolher, a vaga vazia sai e a ocupada fica com o nome.

**Por que esta prioridade**: é o mesmo problema na outra metade dos eventos; sem isso a ação deixaria duas
vagas para um personagem.

**Verificação**: cenário 5 do `verify_390.py`.

**Cenários de aceite**:

1. **Dado** a vaga ocupada PATO DONALD sobrando e uma vaga **vazia** PATO DONALD NATAL, **Quando** o Casting
   escolhe PATO DONALD NATAL, **Então** a vaga vazia sai, a ocupada passa a se chamar PATO DONALD NATAL e o
   evento fica com uma vaga só desse personagem; o título não muda.
2. **Dado** que a vaga PATO DONALD NATAL já tem outra pessoa escalada, **Então** esse nome **não** aparece
   como opção (o título já está atendido).

---

### História 3 — O mesmo atalho no card da vaga (Prioridade: P2)

No card da vaga marcada ("Saiu do título — remova o artista da escala."), o Casting encontra o mesmo
"É o mesmo personagem", para quem chega pela aba Produção e não pela faixa.

**Por que esta prioridade**: conveniência; a faixa já resolve.

**Verificação**: conferência de tela (Browser pane, 390 px).

### Casos de borda

- **Nenhum nome novo sem vaga** (o personagem só saiu do título): o botão não aparece, e a faixa fica como
  hoje.
- **O título só diminuiu a contagem** (STORMTROOPERS 2 → 1) e outro personagem tem vaga vazia: não houve
  troca de nome, então o botão não aparece (achado no implement, pelo verify da 339). O botão vale só para o
  personagem que **saiu** do título.
- **Mais de um nome novo** (o título trocou dois personagens de uma vez): o botão lista todos, e cada vaga
  sobrando escolhe um. Um nome já usado deixa de ser oferecido.
- **Várias vagas do mesmo personagem marcadas** (título pedia 2 WOODY, agora pede 2 WOODY NATAL): cada vaga é
  renomeada por vez, e cada uma consome uma ocorrência do nome novo; a faixa some quando título e vagas batem.
- **Repetição no título**: a conta é a mesma da 339 (nome normalizado, com repetição). O nome gravado na vaga
  é o do título, sem o prefixo do tipo.
- **Vaga de equipe** (Coordenador, Técnico de Som, Maquiador, presença): nunca é marcada como sobrando, então
  nunca chega aqui.
- **Evento cancelado ou de ensaio**: não tem faixa de vaga a mais; a ação recusa.
- **Duas pessoas clicam juntas**: a segunda recebe "Esta vaga já foi ajustada" e a tela recarrega.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: Na faixa "Vaga a mais" (`evento.vaga_sobrando`), o sistema DEVE oferecer "É o mesmo personagem"
  quando o título do evento pede algum nome que tem **menos vagas que ocorrências** no título. Sem esse nome,
  o botão não aparece.
- **FR-002**: As opções DEVEM ser os nomes do título com ocorrência sem vaga, cada um uma vez, como escritos
  no título.
- **FR-003**: Escolhido um nome, o sistema DEVE renomear **uma** vaga ocupada e marcada como sobrando daquele
  personagem para o nome escolhido, numa transação só, conservando pessoa, cachê, limite (`cache_cap`), teto
  autorizado, situação de pagamento, convite e data da escalação.
- **FR-004**: Se existir vaga **vazia** com o nome escolhido, o sistema DEVE removê-la na mesma transação (a
  ocupada fica no lugar dela). Vaga com o nome escolhido e com pessoa nunca é tocada.
- **FR-005**: A vaga renomeada DEVE deixar de estar marcada como sobrando. Quando título e vagas do
  personagem antigo voltarem a bater, o aviso DEVE deixar de ser pendente para todos (o mesmo fechamento da 339).
- **FR-006**: O título do evento NÃO DEVE mudar, nada vai ao Google Agenda e nenhum e-mail sai para o artista.
- **FR-007**: O histórico do evento DEVE registrar "<ANTIGO> virou <NOVO> (mesma pessoa: <nome>)" com o autor,
  e, se uma vaga vazia saiu, a remoção dela.
- **FR-008**: O sistema DEVE recusar, sem mudar nada e com o motivo na tela, quando: a vaga não está marcada
  como sobrando, o nome escolhido não é mais pedido sem vaga pelo título, o evento está cancelado ou é de ensaio.
- **FR-009**: Mudar o nome NÃO DEVE gerar alteração de cachê (368) nem diferença (383): o valor não muda.
- **FR-010**: A ficha de figurino da vaga DEVE seguir a regra de nome do resto do sistema: se existir ficha
  com o nome novo, a vaga passa a apontar para ela e o "figurino separado" volta a pendente; sem ficha do nome
  novo, a vaga mantém a que tinha. (Premissa; ver Premissas.)
- **FR-011**: O mesmo "É o mesmo personagem" DEVE aparecer no card da vaga marcada (História 3).

### RBAC *(obrigatório — endpoint novo)*

- `POST /api/roles/<role_id>/mesmo-personagem` (corpo: `{"nome": …}`; padrão das ações de vaga) — papéis: **Casting e
  Superadmin**, os mesmos que recebem o aviso de vaga a mais. Os demais: 403. Linha na tabela de `docs/01` §4.3.
- As opções do FR-002 vêm no payload do evento já lido pela tela (sem endpoint de leitura novo).

## Verificação (`verify_390.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/390-mesmo-personagem/verify_390.py`, contra `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por `POST /api/auth/login`; escrita conferida por
conexão separada; limpeza no `finally`. Nunca semear vaga com `character_name` inventado em evento que o sync
do Google alcança: o evento de teste é da plataforma, no futuro, com título próprio de verify.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Evento da plataforma, vaga ocupada A sobrando, título pede B | GET do evento traz a opção B na faixa | não |
| 2 | Casting escolhe B | vaga vira B com a mesma pessoa, cachê, pagamento e convite; sem marca; aviso encerrado; log; título igual | não |
| 3 | Vaga Paga faz a mesma ação | nenhuma `alteracoes_de_cache` nem `diferencas_de_cache` nova | não |
| 4 | Título mudou e não pede mais B | 409 com motivo; nada mudou | não |
| 5 | Vaga vazia B já existe | a vazia sai, a ocupada vira B, uma vaga só de B | não |
| 6 | Vaga B já ocupada por outra pessoa | B não é opção; POST recusado | não |
| 7 | Comercial tenta | 403 | **sim** |
| 8 | limpeza | evento, vagas, avisos e usuários descartáveis apagados (`roles.clear()` antes do usuário) | — |

Conferência de tela: evento com faixa de vaga a mais no Browser pane em 390 px (celular) e no desktop; a escolha
do nome, a faixa sumindo e o card da vaga com o nome novo.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Quando o título troca o nome de um personagem já escalado, o Casting resolve a faixa em até
  2 toques, sem tirar ninguém da escala.
- **SC-002**: Depois da ação, a vaga tem a mesma pessoa, cachê, situação de pagamento e convite de antes, em
  100% dos casos.
- **SC-003**: O caso do evento #1574 (PATO DONALD → PATO DONALD NATAL) se resolve pela faixa, sem passar pelo
  "Editar evento".

## Fora de escopo

- Adivinhar sozinho que o nome novo é o mesmo personagem (renomear sem ninguém pedir). A ação é sempre manual.
- Mudar o título a partir da vaga (o caminho contrário já existe na 339: remover/acrescentar vaga ajusta o
  título).
- Recalcular o limite de cachê pelo orçamento com o nome novo: o limite fica o da vaga.
- Avisar o artista da troca de nome. Ele vê o nome novo no portal.
- Descobrir quem editou o título no Google Agenda: o sync não sabe o autor.

## Docs a atualizar

`docs/01` §4.3 (endpoint novo), `docs/02` (detalhe do evento: faixa e card), `docs/03` (entrada no topo);
`docs/regras-de-negocio/agenda-e-eventos.md`, item 10b (título ↔ vagas): a vaga sobrando pode assumir um nome
que entrou no título.

Lidos antes desta spec: [agenda e eventos](../../docs/regras-de-negocio/agenda-e-eventos.md) (sync passo 4–5,
invariantes 5 e 10b) · spec da 339 (FR-017 a FR-023) · `app/calendar/titulo_ops.py` · decisões do índice sobre
título e vagas (nenhuma nova contradiz o pedido).

## Premissas

- **Quem pode**: Casting e Superadmin, os que recebem o aviso. A Comercial, que também edita o evento, segue
  com o "Editar evento".
- **Figurino (FR-010)**: nome novo costuma ser figurino novo (Pato Donald × Pato Donald Natal). Por isso, se
  existe ficha com o nome novo, a vaga passa a ela e o figurino volta a pendente; sem ficha, fica a antiga.
  Confirmar com o dono no clarify.
- **Sem e-mail ao artista**: mesma regra da 339 (nenhum e-mail na reconciliação de título).
- **Limite de cachê**: não muda com o nome. Se o orçamento previa outro valor para o nome novo, o Casting ajusta
  como hoje.
- **Sem migration**: renomear e limpar a marca usam colunas que já existem.
