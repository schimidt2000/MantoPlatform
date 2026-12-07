# Feature 375 — "Cliente não informou o horário": cobrar o adicional noturno às claras

**Branch**: `375-cliente-nao-informou-horario` (da `main`) · **Created**: 2026-12-06 · **Status**: Pronto na branch ·
**Migration**: nenhuma (a marca mora no `form_snapshot`, que já é JSON) · **Nível**: 1 (feature: regra de dois
domínios, orçamento e agenda) — constituição, Princípio VI

**Input**: pedido do dono em 06/12/2026.

## O pedido, nas palavras do dono

Quando a cliente não informa o horário da festa, a Comercial digita 19:00 na calculadora de propósito, para
o orçamento já sair com o adicional noturno (R$ 50 por artista e por coordenador, somado depois do markup).
O dono confirmou em 06/12/2026 que isso é intencional e pediu um botão para fazer o mesmo às claras.

O que o truque de hoje causa, conferido no código:

1. A mensagem que vai à cliente sai com "• Horário: 19h00", que não é verdade.
2. O limite de cachê de cada vaga é calculado pelo horário gravado no orçamento, não pelo horário do evento.
   Num evento que acabou sendo de dia, o limite de cada artista saiu com R$ 50 de noturno.

Decisões do dono (06/12):

- Com a caixa marcada, o adicional noturno continua sendo cobrado da cliente.
- O limite de cachê só ganha os R$ 50 se o evento começar de fato às 19h ou depois.
- Quando o evento é de dia, a sobra fica com a Manto.
- A venda e a comissão do vendedor seguem normais, sobre o valor cheio vendido.

## Clarifications

### Session 2026-12-06

Respostas do dono, dadas em 06/12/2026 antes desta spec (não houve pergunta nova no clarify: sessão sem o
dono, e nenhuma dúvida restante muda o desenho):

- Q: Orçar às 19:00 quando a cliente não informa o horário é erro ou é de propósito? → A: De propósito; o
  botão faz isso às claras.
- Q: Com a caixa marcada, a cliente paga o adicional noturno? → A: Sim.
- Q: O limite de cachê das vagas leva os R$ 50 quando a caixa foi marcada? → A: Só se o evento começar de
  fato às 19h ou depois.
- Q: Em evento de dia, para onde vai a diferença? → A: Fica com a Manto.
- Q: A venda e a comissão do vendedor mudam? → A: Não; seguem sobre o valor cheio vendido.

Ficou como premissa, para confirmar na entrega: sem aviso no sino ao Casting quando o limite muda por
horário; a mudança de horário pelo Google Agenda também ajusta o limite.

## Cenários e Verificação

### História 1 — A Comercial orça sem horário e cobra o noturno (Prioridade: P1) 🎯

Na calculadora de orçamento, ao lado do campo "Horário", há a caixa "Cliente não informou o horário".
Marcada, o campo de horário esvazia e fica desabilitado, e o preço sai com o adicional noturno, como se o
evento fosse à noite. A memória de cálculo diz por que o adicional entrou. A mensagem para a cliente e o PDF
saem sem a linha de horário. Salvo o orçamento, "Recalcular" reabre com a caixa marcada.

**Por que esta prioridade**: é o pedido. Sem ela a Comercial segue digitando 19:00 e a proposta segue
mentindo o horário.

**Verificação**: cenários 1 a 4 do `verify_375.py`.

**Cenários de aceite**:

1. **Dado** um orçamento de 2 personagens e 1 coordenador sem horário, **Quando** a Comercial marca a caixa,
   **Então** o total de cada duração sobe R$ 150,00 em relação ao mesmo orçamento sem a caixa, e é igual ao
   do mesmo orçamento com horário 19:00.
2. **Dado** a caixa marcada, **Quando** o orçamento é calculado, **Então** a memória de cálculo traz a linha
   "Adicional noturno" com o motivo "horário não informado pela cliente".
3. **Dado** a caixa marcada, **Quando** a mensagem é gerada, **Então** ela não tem a linha "• Horário", e as
   linhas de data, local e modalidade seguem iguais. O PDF também sai sem "Horário".
4. **Dado** um pedido com a caixa marcada **e** um horário preenchido (ex.: 10:00), **Quando** o servidor
   calcula, **Então** a caixa vence: o horário é descartado, o noturno é cobrado e a mensagem sai sem horário.
5. **Dado** um orçamento salvo com a caixa, **Quando** a Comercial abre "Recalcular", **Então** a caixa vem
   marcada e o campo de horário vazio e desabilitado.
6. **Dado** a caixa marcada, **Quando** a Comercial desmarca, **Então** o campo de horário volta a aceitar
   digitação, vazio, e o adicional noturno sai do preço até ela informar um horário a partir das 19h.

---

### História 2 — O limite de cachê segue o horário real do evento (Prioridade: P1)

O evento que nasce de um orçamento com a caixa não recebe horário nenhum do orçamento: o campo de início
fica em branco e a Comercial informa o horário combinado. O limite de cachê de cada vaga só leva os R$ 50 de
noturno se o início do evento for 19h ou depois. Em evento de dia, o limite sai sem o noturno e a diferença
fica com a Manto. Vale também quando o orçamento é ligado depois a um evento que já existe.

**Por que esta prioridade**: sem ela, a caixa repete o defeito do truque: a Manto pagaria noturno em
evento de dia.

**Verificação**: cenários 5 a 8 do `verify_375.py`.

**Cenários de aceite**:

1. **Dado** um orçamento com a caixa, **Quando** a tela "Novo evento" abre a partir dele, **Então** o horário
   de início vem vazio (nunca 19:00) e a tela pede o horário antes de salvar.
2. **Dado** um orçamento com a caixa e um evento criado das 14h às 16h, **Então** o limite de cada personagem
   e do coordenador é o da tabela para 2h, sem os R$ 50, e a explicação do limite não cita noturno.
3. **Dado** o mesmo orçamento e um evento criado das 19h às 21h, **Então** o limite de cada personagem e do
   coordenador leva os R$ 50, e a explicação do limite mostra "noturno R$ 50".
4. **Dado** um orçamento **sem** a caixa, com horário 19:00, e um evento criado das 14h às 16h, **Então** o
   limite continua levando os R$ 50, como hoje (nada retroativo).
5. **Dado** um evento das 14h às 16h já existente, **Quando** um orçamento com a caixa é ligado a ele,
   **Então** as vagas que recebem limite recebem o valor sem noturno.
6. **Dado** qualquer um dos eventos acima, **Então** o valor de venda e a comissão do vendedor são os do
   orçamento, com o noturno dentro.

---

### História 3 — O horário do evento muda e o limite acompanha (Prioridade: P2)

Num evento ligado a orçamento com a caixa, quando o início passa de antes das 19h para 19h ou depois, o
limite das vagas que vieram do orçamento sobe R$ 50. Quando passa de 19h ou depois para antes das 19h, desce
R$ 50. A mudança fica no histórico do evento e quem editou vê o aviso. O cachê de quem já está escalado não
muda sozinho, e o limite autorizado pelo Superadmin não é tocado. Vale para a edição do cabeçalho, para o
"Editar tudo" e para a mudança feita direto no Google Agenda.

**Por que esta prioridade**: a festa muda de horário depois da venda com frequência. Sem isso o limite fica
preso ao horário do dia em que o evento foi criado.

**Verificação**: cenários 9 a 12 do `verify_375.py`.

**Cenários de aceite**:

1. **Dado** um evento das 14h às 16h ligado a orçamento com a caixa, **Quando** o horário passa para 19h30 às
   21h30, **Então** o limite de cada personagem e do coordenador sobe R$ 50, a explicação do limite mostra o
   noturno, e o histórico registra de quanto para quanto.
2. **Dado** o mesmo evento, agora à noite, com um artista escalado por R$ 350 (o limite), **Quando** o
   horário volta para as 15h, **Então** o limite desce R$ 50 e o cachê do artista continua R$ 350.
3. **Dado** uma mudança de horário que não cruza as 19h (14h → 16h, ou 19h → 21h), **Então** nenhum limite
   muda e o histórico não ganha linha de limite.
4. **Dado** um evento ligado a orçamento **sem** a caixa, **Quando** o horário cruza as 19h, **Então** nenhum
   limite muda (como hoje).
5. **Dado** uma vaga com limite autorizado pelo Superadmin, **Quando** o horário cruza as 19h, **Então** o
   limite autorizado continua o mesmo.

### Casos de borda

- **Produto de tabela com noturno embutido** (a Visita Mágica): a caixa não soma nada por ele, como já
  acontece às 19h, e as vagas dele não mudam de limite com o horário.
- **Só coral no orçamento**: sem artista nem coordenador da Manto, a caixa não soma nada.
- **Orçamento personalizado** (valor final digitado ou multiplicador): o noturno já não entra no preço hoje;
  com a caixa também não. A mensagem sai sem a linha de horário e o limite das vagas segue o horário real.
- **Técnico de som e maquiador**: não têm adicional noturno; o limite deles não muda com o horário.
- **Vaga sem limite, ou que não veio do orçamento** (nome que não casa): não é alterada.
- **Evento sem `start_at`**: não há horário real; o limite sai sem noturno.
- **Evento de vários dias (grupo)**: cada dia é um evento com o seu início. A regra olha o dia que tem o
  orçamento ligado e as vagas desse dia.
- **Evento que começa antes das 19h e termina depois**: vale o início, como já vale no orçamento.
- **Bundle novo com servidor antigo** (minutos do deploy): a tela marca a caixa, o servidor antigo ignora e
  devolveria o preço sem noturno. A tela avisa que a opção ainda não foi aplicada, em vez de mostrar um preço
  errado como certo.
- **EducaManto e a calculadora antiga (Jinja)**: não mandam a marca; a conta deles não muda.

## Requisitos

### Requisitos funcionais

**Calculadora**

- **FR-001**: A calculadora DEVE ter a caixa "Cliente não informou o horário" junto do campo "Horário".
- **FR-002**: Com a caixa marcada, o campo "Horário" DEVE ficar vazio e desabilitado; desmarcada, volta a
  aceitar digitação, vazio.
- **FR-003**: Com a caixa marcada, o cálculo DEVE cobrar o adicional noturno pela mesma regra de um evento às
  19h: R$ 50 por artista avulso, por coordenador da fórmula e por pessoa de produto que não embute o noturno,
  somado depois do markup.
- **FR-004**: Com a caixa marcada, o servidor DEVE descartar qualquer horário enviado junto. Quem decide é o
  servidor, não a tela.
- **FR-005**: A linha "Adicional noturno" da memória de cálculo DEVE dizer que o adicional foi cobrado porque
  o horário não foi informado pela cliente.
- **FR-006**: Com a caixa marcada, a mensagem para a cliente DEVE sair sem a linha "• Horário", e o PDF sem o
  campo "Horário". O resto do texto não muda.
- **FR-007**: A marca DEVE ser gravada com o orçamento salvo, e "Recalcular" DEVE devolver a caixa marcada.
- **FR-008**: Orçamento calculado sem a caixa DEVE sair igual ao de hoje, na conta, na mensagem e no que é
  gravado (nenhuma chave nova quando a caixa está desmarcada).
- **FR-009**: Se a tela mandou a caixa marcada e a resposta não confirma a marca, a tela DEVE avisar que a
  opção não foi aplicada e não tratar o preço como final.

**Evento e limite de cachê**

- **FR-010**: O pré-preenchimento do "Novo evento" a partir de orçamento com a caixa DEVE trazer o horário de
  início vazio e dizer à tela que o orçamento foi feito sem horário; a tela DEVE orientar a informar o horário
  combinado.
- **FR-011**: Para orçamento com a caixa, o limite de cachê das vagas DEVE levar o adicional noturno só quando
  o início real do evento for 19h ou depois. Vale na criação do evento, no vínculo posterior do orçamento e no
  recálculo por troca de tipo (entrar ou sair de SHOW).
- **FR-012**: Para orçamento sem a caixa, o limite DEVE continuar saindo do horário gravado no orçamento.
- **FR-013**: Em evento ligado a orçamento com a caixa, quando o início cruza as 19h (nos dois sentidos), o
  limite de cada vaga que casa com o orçamento e tem adicional noturno DEVE subir ou descer o valor do
  adicional, e a explicação do limite DEVE acompanhar. Vale para a edição do cabeçalho, para o "Editar tudo"
  e para a mudança de horário vinda do Google Agenda.
- **FR-014**: A mudança de limite por horário DEVE ficar no histórico do evento, com o valor de antes e o de
  depois de cada vaga; na edição pela plataforma, quem editou DEVE ver um aviso.
- **FR-015**: A mudança de limite por horário NÃO DEVE alterar o cachê de quem está escalado nem o limite
  autorizado pelo Superadmin.
- **FR-016**: Venda, valor antes do desconto, BV e comissão NÃO mudam: saem do orçamento, com o noturno.

### Entidades

- **Orçamento salvo** (`OrcamentoHistory.form_snapshot`): ganha a marca `horario_nao_informado: true` quando a
  caixa foi marcada; ausente nos demais. Sem coluna nova.
- **Vaga do evento** (`EventRole.cache_cap`, `cache_cap_note`): os mesmos campos; muda só de onde vem a
  parcela de noturno.

### RBAC

Nenhum endpoint novo e nenhum gate alterado. `POST /api/orcamento/calcular` e `POST /api/orcamento/salvar`
seguem Comercial e Superadmin; `GET /api/events/new/prefill`, `POST /api/events`, `PATCH /api/events/<id>`,
`PATCH /api/events/<id>/basico` e `PATCH /api/events/<id>/orcamento` mantêm os gates de hoje. O limite em
reais continua visível só a quem já o via.

## Verificação (`verify_375.py`)

Arquivo: `specs/375-cliente-nao-informou-horario/verify_375.py`, contra um espelho local do banco
(`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; limpeza no `finally`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Calcular com a caixa × sem a caixa × com 19:00 | com a caixa = 19:00 nos totais; sem a caixa, R$ 50 a menos por pessoa (FR-003) | não |
| 2 | Memória e mensagem com a caixa | motivo na linha "Adicional noturno"; mensagem sem "• Horário"; `fmt_time` vazio (FR-005, FR-006) | não |
| 3 | Caixa marcada + horário 10:00 no corpo | o servidor descarta o horário e cobra o noturno (FR-004) | não |
| 4 | Sem a caixa: paridade | resultado e snapshot sem nenhuma chave nova; orçamento das 10h não cobra noturno; mensagem com "• Horário" (FR-008) | não |
| 5 | Salvar e reabrir | `form_snapshot` gravado com a marca (lido por conexão separada); o detalhe do histórico devolve a marca (FR-007) | não |
| 6 | Prefill do "Novo evento" | orçamento com a caixa → `start_time` vazio e marca presente; sem a caixa → horário do orçamento (FR-010) | não |
| 7 | Criar evento de dia e de noite pelo `POST /api/events` | dia: limite sem R$ 50 e nota sem "noturno"; noite: limite com R$ 50 e nota com "noturno"; venda igual nos dois (FR-011, FR-016) | não |
| 8 | Orçamento antigo (sem a caixa, 19:00) em evento de dia | limite com R$ 50, como hoje (FR-012) | não |
| 9 | Horário muda de dia para noite (`PATCH …/basico`) | limite +R$ 50, nota com noturno, linha no histórico, aviso na resposta (FR-013, FR-014) | não |
| 10 | Horário volta para o dia com artista escalado no limite | limite −R$ 50; `cache_value` e `teto_autorizado` intactos (FR-015) | não |
| 11 | Mudança que não cruza as 19h; e evento de orçamento sem a caixa cruzando | nenhum limite muda, nenhuma linha no histórico (FR-013) | não |
| 11b | "Editar tudo" (`PATCH /api/events/<id>`) cruza as 19h | mesma regra do cabeçalho: limite +R$ 50 e aviso (FR-013) | não |
| 11c | Horário mudado no Google Agenda (`sync_events`) | limite −R$ 50, linha no histórico com autor "Sistema" (FR-013) | não |
| 11d | Limite fora da conta do orçamento cruza as 19h, ida e volta | só a parcela do noturno muda; a nota ganha e perde o sufixo (FR-013) | não |
| 11e | Troca de tipo para SHOW (339) em evento de dia e em evento à noite | o recálculo por tipo lê o início real: sem e com noturno (FR-011) | não |
| 12 | Vínculo posterior (`PATCH …/orcamento`) em evento de dia e de noite | vagas recebem limite sem e com noturno (FR-011) | não |
| 13 | Papel sem acesso (Casting) chama `POST /api/orcamento/calcular` com a caixa | 403 | **sim** |
| 14 | Limpeza | usuários, orçamentos e eventos descartáveis apagados (`roles.clear()` antes do usuário) | — |

Nenhuma vaga é semeada com personagem inventado no banco real de eventos existentes: os eventos do verify são
criados pelo próprio verify, com `source="platform"`, e apagados no fim. Google e e-mail travados.

Conferência de tela: calculadora de orçamento no Browser pane (marcar, desmarcar, memória, mensagem, salvar,
"Recalcular") e "Novo evento" a partir de um orçamento com a caixa (horário vazio e orientação).

## Critérios de sucesso

- **SC-001**: A Comercial orça uma festa sem horário em um clique a mais, sem digitar horário falso.
- **SC-002**: Nenhuma proposta feita com a caixa mostra um horário à cliente.
- **SC-003**: Em todo evento criado de orçamento com a caixa, o limite de cachê leva o noturno se, e só se, o
  evento começa às 19h ou depois.
- **SC-004**: Orçamentos e eventos que não usam a caixa saem com os mesmos números de antes.

## Fora de escopo

- Corrigir orçamentos e eventos antigos feitos com o 19:00 digitado (nada retroativo).
- Mudar o limite quando a **duração** do evento muda depois da criação (assunto da 373).
- Aviso no sino para o Casting quando o limite muda por horário (fica o histórico do evento e o aviso a quem
  editou; pergunta ao dono na entrega).
- Calculadora antiga (Jinja), EducaManto e loja virtual.
- Mudar o valor do adicional (R$ 50) ou o corte das 19h.

## Docs a atualizar

`docs/01` (§3: campo novo do corpo de `/api/orcamento/calcular`, chave do prefill e do snapshot), `docs/02`
(calculadora de orçamento e "Novo evento"), `docs/03` (entrada no topo), `docs/regras-de-negocio/demais-dominios.md`
(linha Orçamento: a caixa) e `docs/regras-de-negocio/agenda-e-eventos.md` (item 10: o limite e o horário real),
nota em `docs/decisoes/` (a marca mora no snapshot e o noturno do limite segue o horário real do evento).

Lidos antes desta spec: `docs/00` §4–§6 e §9 · `docs/regras-de-negocio/demais-dominios.md` (Orçamento) ·
`docs/regras-de-negocio/agenda-e-eventos.md` (itens 10 e 11) · `docs/decisoes/README.md`
(`2026-07-21-nucleo-em-ops-sem-repositorio`, `2026-11-24-produtos-total-e-a-parte-fixa-do-orcamento`) ·
constituição §VI, §VIII e §XV.

## Premissas

- "19h ou depois" olha o horário de **início** do evento, em hora de parede de São Paulo (`start_at`), o mesmo
  corte que o orçamento já usa.
- O adicional do limite é o mesmo R$ 50 por vaga que a conta de hoje já soma; produto com noturno embutido,
  técnico de som e maquiador continuam sem ele.
- A caixa marcada vence um horário enviado junto (o campo fica desabilitado na tela; o servidor garante).
- No pré-preenchimento do "Novo evento" ainda não há horário real: os cachês informativos saem sem noturno, e
  a criação recalcula no servidor com o horário informado.
- A mudança de horário feita no Google Agenda também ajusta o limite (o sync já é a porta por onde o horário
  do Google entra), com registro no histórico e sem aviso de tela.
- Sem notificação nova: o histórico do evento e o aviso a quem editou bastam nesta entrega.
