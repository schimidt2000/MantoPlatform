# Feature 368 — Cachê alterado depois de ir ao banco avisa os Superadmins

**Branch**: `368-cache-alterado-no-banco` (da `main`, worktree `C:\tmp\mp368`) · **Created**: 2026-12-01 ·
**Status**: Pronta na branch (não publicada) · **Migration**: uma tabela nova (aditiva) · **Nível**: 1 (feature) — constituição,
Princípio VI

**Input**: pedido do dono: "Quando o cachê muda um valor e esse valor já está no banco […] ele pode até
mudar, mas isso gera um alerta para os superadmins e deve aparecer lá na planilha de pagamentos também.
Que um valor já com status no banco foi alterado. E aí mostra talvez o que era antes e o que ficou
depois, porque aí fica fácil da gente arrumar. E quando o Casting fizer essa mudança, deve aparecer um
aviso para eles: esse pagamento já estava no banco. Os superadmins foram alertados para a troca."

## O pedido, nas palavras do dono *(obrigatório)*

O caso real (conversa do dono com a Maria Gabriella, 01/12/2026, 12h11–12h17): no evento de domingo
"princesas e fada madrinha", a Karen e a Sambra já estavam **No banco** na Planilha de Pagamentos. A
Karen avisou por áudio que o transporte tinha ficado com ela, e o Casting trocou os cachês no sistema —
a Karen foi de R$ 390 para R$ 890 e a Sambra de R$ 890 para R$ 390. Ninguém avisou o Financeiro. A
Maria Gabriella precisou descobrir quais eram os valores anteriores para desfazer o que tinha ido ao
banco ("preciso achar quais eram os valores anteriores"), e o dono notou que a vaga também tinha saído
do "No banco". Nas palavras dela: "por isso q quando mudam o cache, e nunca me avisam, eu fico que nem
idiota procurando o erro".

Hoje há dois defeitos juntos:

1. A mudança de cachê numa vaga que já foi ao banco (ou já foi paga) não deixa rastro para o Financeiro:
   o valor antigo some da tela e só fica no histórico do evento.
2. Todo "Salvar" do card do Casting volta a vaga para "Não pago", mesmo quando a vaga já estava No banco
   ou Paga e a pessoa é a mesma (a pendência registrada na rodada de novidades de 23/11).

Decisões do dono (01/12/2026, nesta sessão):

- Mudou o valor de uma vaga No banco ou Paga: a **situação continua a mesma** (No banco segue No banco,
  Pago segue Pago). A Planilha marca o item e o Financeiro decide o que fazer.
- O gatilho vale para **No banco e Pago**.
- **Trocar ou tirar a pessoa** de uma vaga No banco ou Paga também avisa.
- A marca na Planilha só some quando um **Superadmin clica "Conferido"** (fica registrado quem e quando).

## Clarifications

### Session 2026-12-01

- Q: Mudou o cachê de vaga No banco: em que situação fica? → A: continua No banco (Pago continua Pago).
- Q: Quais situações disparam? → A: No banco e Pago.
- Q: Trocar ou tirar a pessoa de vaga No banco/Pago também avisa? → A: sim.
- Q: Quando a marca some da Planilha? → A: só quando um Superadmin clica "Conferido".

## Cenários e Verificação *(obrigatório)*

### História 1 — O valor mudou depois do banco e os Superadmins ficam sabendo (Prioridade: P1)

A pessoa do Casting altera o cachê de uma vaga que já está No banco. O valor é gravado, a vaga continua
No banco, os Superadmins recebem um aviso no sino com o antes e o depois, e quem salvou vê, na hora, que
aquele pagamento já tinha ido ao banco.

**Por que esta prioridade**: é exatamente o caso da Karen e da Sambra. Sem isto, o Financeiro paga o
valor errado ou passa horas procurando a diferença.

**Verificação**: cenários 1, 2 e 3 do `verify_368.py` — contra `manto_local`, pelo endpoint do card.

**Cenários de aceite**:

1. **Dado** uma vaga com a Karen, cachê R$ 390,00 e situação No banco, **Quando** o Casting salva
   R$ 890,00 no card, **Então** o cachê fica R$ 890,00, a situação continua No banco, nasce um registro
   "valor alterado: R$ 390,00 → R$ 890,00" pendente de conferência, e cada Superadmin (menos quem
   salvou) recebe um aviso no sino que leva à Planilha de Pagamentos.
2. **Dado** o mesmo salvamento, **Então** a resposta traz o aviso para quem salvou: "Este pagamento já
   estava no banco. Os Superadmins foram avisados da alteração." e a tela o mostra.
3. **Dado** uma vaga Paga, **Quando** o cachê muda, **Então** vale o mesmo dos itens 1 e 2, com
   "já estava pago" no lugar de "já estava no banco".
4. **Dado** uma vaga No banco, **Quando** alguém salva o card sem mudar valor nem pessoa, **Então**
   nada é registrado, ninguém é avisado e a situação continua No banco (fim do "Salvar volta para Não
   pago").

---

### História 2 — A Planilha mostra o que mudou até alguém conferir (Prioridade: P1)

Quem abre a Planilha de Pagamentos vê, em cada item afetado, o que era antes e o que ficou, e um bloco
no alto lista todas as alterações ainda não conferidas — inclusive as de vagas que saíram da Planilha
(pessoa tirada, vaga excluída). Um Superadmin clica "Conferido" depois de acertar o banco, e a marca
some.

**Por que esta prioridade**: é onde o Financeiro trabalha; o sino avisa, a Planilha é onde se arruma.

**Verificação**: cenários 4, 5 e 6 do `verify_368.py`.

**Cenários de aceite**:

1. **Dado** a alteração da História 1, **Quando** o Financeiro abre a Planilha do mês do evento,
   **Então** o item da Karen mostra "Valor alterado depois do banco: era R$ 390,00, agora R$ 890,00", e
   o bloco do alto lista a alteração com evento, personagem, pessoa, quem alterou e quando.
2. **Dado** a mesma alteração, **Quando** a Planilha do mês atual é aberta e o evento é de um mês
   anterior, **Então** o bloco do alto também a mostra (a alteração não se perde por estar em outro mês).
3. **Dado** um Superadmin, **Quando** clica "Conferido" na alteração, **Então** ela some do item e do
   bloco, e o registro guarda quem conferiu e quando.
4. **Dado** um usuário do Financeiro que não é Superadmin, **Quando** tenta conferir, **Então** recebe
   403 e a alteração continua pendente (cenário que DEVE falhar).
5. **Dado** duas alterações seguidas na mesma vaga (R$ 390 → R$ 890 → R$ 700), **Então** a Planilha
   mostra o valor que estava no banco e o valor atual ("era R$ 390,00, agora R$ 700,00"), e o bloco lista
   as duas mudanças.

---

### História 3 — Trocar ou tirar quem já foi ao banco também avisa (Prioridade: P2)

O Casting troca a pessoa de uma vaga No banco, tira a pessoa da escala ou exclui a vaga. O dinheiro já
saiu para alguém que não está mais ali: os Superadmins são avisados e a alteração fica na Planilha.

**Por que esta prioridade**: é o mesmo problema da História 1 por outra porta, menos frequente.

**Verificação**: cenários 7 e 8 do `verify_368.py`.

**Cenários de aceite**:

1. **Dado** uma vaga No banco com a Karen (R$ 390,00), **Quando** o Casting troca para outra pessoa,
   **Então** nasce o registro "pessoa trocada: Karen (R$ 390,00, no banco) → nova pessoa", os
   Superadmins são avisados, quem salvou vê o aviso, e a vaga da nova pessoa fica Não pago (ela ainda não
   recebeu).
2. **Dado** uma vaga No banco, **Quando** o Casting tira a pessoa da escala ou exclui a vaga, **Então**
   nasce o registro "pessoa tirada" ou "vaga excluída" com o nome, o valor e a situação de antes, e ele
   aparece no bloco do alto da Planilha mesmo sem item correspondente.

---

### História 4 — O "Editar tudo" do evento segue a mesma regra (Prioridade: P2)

Quem vê cachê e salva o formulário completo do evento ("Editar tudo") mudando o cachê, a pessoa ou
tirando um personagem de vaga No banco ou Paga cai na mesma regra das Histórias 1 a 3.

**Por que esta prioridade**: fecha a segunda porta de escrita do cachê; sem ela a regra vira opcional.

**Verificação**: cenário 9 do `verify_368.py`.

**Cenários de aceite**:

1. **Dado** uma vaga No banco, **Quando** o "Editar tudo" grava outro cachê para ela, **Então** a
   situação não muda, o registro nasce, os Superadmins são avisados e a resposta traz o aviso para quem
   salvou.

### Casos de borda

- Vaga de presença (sem cachê) e vaga sem pessoa nunca disparam: não há pagamento.
- Situação Não pago: nenhuma mudança dispara (é o fluxo normal do Casting).
- Evento cancelado: as travas da 306/312 já recusam mudança de valor e de pessoa; tirar a pessoa da vaga
  de um cancelado No banco dispara o registro como qualquer outro.
- A mudança sai do teto (o valor gravado é o do limite, não o digitado): o registro usa o valor
  **gravado**.
- Salvar o mesmo valor que já estava (inclusive como texto diferente, "390" × "390,00"): não é mudança.
- Exclusão do evento inteiro e a ação "Excluir" da própria Planilha (que já é do Financeiro): fora desta
  feature.
- Falha ao gravar o aviso no sino nunca desfaz a alteração do cachê nem o registro (o registro é parte
  da mesma gravação; o sino entra na mesma transação, com a proteção de duplicidade da 272).
- Dois Superadmins conferem a mesma alteração ao mesmo tempo: a segunda conferência não muda quem
  conferiu primeiro.

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: Mudar o cachê de uma vaga cuja situação é No banco ou Pago DEVE ser permitido a quem já
  pode mudar o cachê hoje, sem nova trava.
- **FR-002**: O sistema NÃO DEVE mudar a situação de pagamento de uma vaga quando a pessoa escalada
  continua a mesma, em nenhuma porta de escrita do cachê (card do Casting, "Editar tudo", tela Jinja
  legada que usa o mesmo núcleo).
- **FR-003**: Quando a pessoa escalada muda, a vaga DEVE ficar Não pago para quem entra (comportamento
  atual mantido).
- **FR-004**: Toda mudança de valor, troca de pessoa, retirada da pessoa ou exclusão de vaga cuja
  situação era No banco ou Pago DEVE gerar um registro de alteração com: vaga (quando ainda existe),
  evento, personagem, tipo (valor alterado, pessoa trocada, pessoa tirada, vaga excluída), situação na
  hora, valor antes, valor depois, pessoa antes, pessoa depois, quem alterou e quando.
- **FR-005**: O registro DEVE nascer na mesma gravação da mudança: nunca há mudança sem registro.
- **FR-006**: Cada Superadmin ativo, exceto quem fez a mudança, DEVE receber um aviso no sino com o
  evento, o personagem, a pessoa e o antes → depois, com link para a Planilha de Pagamentos do mês do
  evento.
- **FR-007**: A resposta da gravação DEVE trazer, para quem salvou, o aviso "Este pagamento já estava no
  banco. Os Superadmins foram avisados da alteração." (ou "já estava pago"), e a tela DEVE mostrá-lo.
- **FR-008**: A Planilha de Pagamentos DEVE mostrar, no item de cachê com alteração pendente, o valor que
  estava quando a primeira alteração pendente aconteceu e o valor atual.
- **FR-009**: A Planilha de Pagamentos DEVE mostrar, no alto, a lista de todas as alterações pendentes,
  de qualquer mês, inclusive as de vagas que não existem mais ou que mudaram de pessoa.
- **FR-010**: Só o Superadmin DEVE poder marcar uma alteração como "Conferido"; a conferência guarda quem
  e quando, e a alteração sai do item e da lista. Conferir não muda valor nem situação.
- **FR-011**: Alteração conferida não volta a aparecer; uma nova mudança na mesma vaga gera um novo
  registro pendente.

### Entidades

- **Alteração de pagamento de cachê**: o rastro de uma mudança numa vaga que já tinha ido ao banco ou
  sido paga. Atributos do FR-004 mais `conferido_em` e `conferido_por`. Liga-se à vaga e ao evento sem
  depender deles para existir (a vaga pode ter sido excluída) — guarda os nomes como texto. Modelo em
  `app/models.py`, migration à mão.

### RBAC

- `GET /api/financeiro/pagamentos` (alterado: passa a trazer as alterações pendentes) — Financeiro,
  Superadmin (sem mudança).
- `POST /api/financeiro/alteracoes-de-cache/<id>/conferido` (novo) — só Superadmin; linha na tabela de
  `docs/01` §4.3.
- `POST /api/roles/<id>/assign`, `DELETE` da vaga e a gravação do "Editar tudo" (alterados: passam a
  devolver o aviso) — papéis sem mudança.

## Verificação (`verify_368.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/368-cache-alterado-no-banco/verify_368.py`, contra `manto_local` (`DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por `POST /api/auth/login`;
escrita conferida por conexão separada; limpeza no `finally`. Vaga de teste: uma `EventRole` existente
com `talent_id IS NULL` (nunca `character_name` inventado), com valor e situação restaurados no fim.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Casting muda cachê de vaga No banco pelo card | valor gravado, situação continua No banco, registro pendente com antes/depois | não |
| 2 | o mesmo, conferindo o sino | Superadmins (menos o autor) com aviso; Casting sem aviso | não |
| 3 | vaga Paga muda de valor | situação continua Pago; aviso "já estava pago" na resposta | não |
| 4 | salvar sem mudar nada em vaga No banco | situação continua No banco; nenhum registro, nenhum aviso | não |
| 5 | Planilha do mês do evento e do mês atual | item marcado com era/agora; bloco do alto com a alteração | não |
| 6 | Superadmin confere | some do item e do bloco; quem/quando gravados | não |
| 6b | Financeiro (não Superadmin) tenta conferir | 403; continua pendente | **sim** |
| 7 | troca de pessoa em vaga No banco | registro "pessoa trocada"; nova pessoa Não pago | não |
| 8 | tirar a pessoa e excluir a vaga | registros "pessoa tirada"/"vaga excluída" na lista do alto | não |
| 9 | "Editar tudo" muda cachê de vaga No banco | mesma regra do cenário 1 | não |
| 10 | limpeza | registros, avisos e usuários descartáveis apagados (`roles.clear()` antes do usuário); vaga restaurada | — |

Conferência de tela: card do Casting no detalhe do evento (aviso depois de salvar) e Planilha de
Pagamentos (marca no item, bloco do alto, botão "Conferido" só para o Superadmin), no Browser pane, em
desktop e em 390 px.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: No caso da Karen e da Sambra, a Maria Gabriella encontra os dois valores que foram ao banco
  na própria Planilha, sem abrir o histórico do evento nem perguntar a ninguém.
- **SC-002**: 100% das mudanças de valor ou de pessoa em vaga No banco ou Paga, por qualquer porta da
  equipe, chegam ao sino dos Superadmins.
- **SC-003**: Nenhum "Salvar" que mantém a mesma pessoa tira a vaga de No banco ou Pago.
- **SC-004**: Quem alterou fica sabendo, no mesmo clique, que o pagamento já tinha ido ao banco.

## Fora de escopo

- Desfazer ou acertar o pagamento automaticamente (estorno, diferença a pagar): o Financeiro decide.
- Mudar quem pode alterar cachê ou o teto (238/339).
- Avisar o artista (o e-mail de mudança de cachê para o confirmado continua como está).
- Exclusão do evento inteiro, a ação "Excluir" da Planilha, o sync do Google (só apaga vaga vazia desde
  a 339) e a troca SHOW → não SHOW que remove a vaga do técnico de som.
- Comissão, BV, salário e gastos: já têm regra própria de "pago é histórico".
- A tela Jinja da Planilha (não servida em produção).

## Docs a atualizar

`docs/01` (tabela nova, endpoint novo em §4.3, campos novos de `/api/financeiro/pagamentos`), `docs/02`
(Planilha de Pagamentos e card do Casting), `docs/03` (entrada no topo), `docs/regras-de-negocio/financeiro.md`
(Planilha: alteração depois do banco) e `docs/regras-de-negocio/agenda-e-eventos.md` (o Salvar do card
não mexe mais na situação), nota em `docs/decisoes/` se o plano escolher tabela própria em vez de
colunas na vaga, `docs/05` (risca a pendência do "Salvar volta para Não pago", se registrada).

Lidos antes desta spec: `docs/regras-de-negocio/financeiro.md` (Planilha de Pagamentos, invariantes 5 e
9: "pago ou no banco é histórico") · `app/notificacoes/notificacoes_ops.py` (catálogo da 272) ·
`app/calendar/casting_ops.py` (`assign_role`, cachê pelo formulário da 356, `delete_role`) ·
`app/calendar/event_ops.py` (reconciliação do elenco no "Editar tudo").

## Premissas

- "Quem pode mudar o cachê" continua o mesmo de hoje; a feature só acrescenta rastro e aviso.
- Na troca de pessoa, quem entra fica Não pago: o dinheiro foi para quem saiu, e é isso que o registro
  guarda (inferido de "o dinheiro saiu para alguém que não está mais na vaga"; o dono decidiu só o caso
  do valor).
- A marca no item e o bloco do alto aparecem para quem já vê a Planilha (Financeiro e Superadmin); o
  botão "Conferido" só para o Superadmin.
- O sino vai só aos Superadmins (o pedido), não ao papel Financeiro.
- Mudança feita por um Superadmin também gera o registro e avisa os outros Superadmins.
