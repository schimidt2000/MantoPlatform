# Feature 363 — A equipe bate o ponto pelo celular, na sede ou no evento

**Branch**: `363-ponto-digital` (da `main`, head `c2e8a5ca`) · **Created**: 2026-11-25 · **Status**: Rascunho ·
**Migration**: aditiva (tabelas novas do ponto, ligação pessoa ↔ ficha de artista, coordenada do evento; revisão
definida no plano, reencadeada sobre a head da `main` no merge) · **Nível**: 1 (feature: migration, endpoints e telas
novas, dois domínios: RH e agenda) — constituição, Princípio VI

**Input**: pedido do dono, ditado em 25/11/2026.

## O pedido, nas palavras do dono *(obrigatório)*

> Talvez isso faça parte de uma nova seção ali de RH, onde eu preciso cadastrar, principalmente das pessoas que
> trabalham in loco, a carga horária delas, o horário de trabalho delas e tudo mais. Quando elas chegam no trabalho,
> elas batem um ponto digital com geolocalização, para que seja de verdade: mostre que ela realmente estava no local
> correto. Dias que a pessoa precisa faltar, ela já consegue marcar pelo sistema, subir um atestado médico, e isso
> fica tudo registrado.

> Pode acontecer da Lucimara, que trabalha sempre das 10 até as 17, fazer um evento das 16 até as 19. Quando acaba o
> evento, ela bate o ponto, só que nesse caso ela pode bater fora, e as horas excedentes não contam como hora extra,
> porque isso é um trabalho extra pago à parte. Ela tem que vincular ao evento em que estava; é feita a checagem se
> ela de fato era coordenadora daquele evento, estava escalada naquele evento; aí ela pode bater a geolocalização do
> local do evento, no horário de término. Isso não conta como hora extra, mas conta que ela fez o horário dela,
> porque esses eventos nós autorizamos a pessoa a fazer, mesmo que da carga horária semanal ela não complete inteira.

> Isso é algo importante para funcionar no celular, usando localização.

O que existe hoje, apurado em 25/11/2026 no código e no `manto_local`:

- **O RH é uma tela vazia.** `/rh` só responde a quem é Superadmin e não guarda nada. Jornada, falta e atestado
  vivem fora do sistema.
- **Quem tem salário no sistema**: 14 pessoas, 12 com acesso. A folha já existe (histórico de salário e planilha de
  pagamentos) e não sabe quantas horas ninguém trabalhou.
- **Equipe e artista são fichas diferentes, sem ligação.** Quem trabalha na sede é usuário do sistema; quem é
  escalado em evento é uma ficha de artista. A Lucimara tem as duas (7 vagas de apoio em evento nos últimos 180
  dias), e nada no banco diz que são a mesma pessoa. 8 das 14 pessoas estão nessa situação.
- **O evento sabe o endereço e a hora de término, mas não a posição no mapa.** 350 dos 357 eventos dos últimos 180
  dias têm endereço escrito; nenhum tem coordenada guardada. O sistema já consulta o mapa do Google para outra
  conta (cidade do evento, para o transporte).
- **O app interno já se instala no celular** e já manda aviso (332).

## Clarifications

### Session 2026-11-25

Decididas no fluxo autônomo (o dono pede para perguntar pouco), sempre com a opção recomendada. As quatro primeiras
mudam o tamanho da feature e ficam à espera do sim do dono antes do plano:

- Q: O ponto entra na conta do pagamento? → A: **Não nesta feature.** O sistema registra, soma as horas e mostra o
  saldo da semana; a planilha de pagamentos segue como está. Descontar falta ou atraso do salário é outra feature,
  depois de um mês de uso mostrando que o registro é confiável.
- Q: Fora do local, o sistema bloqueia a batida? → A: **Não bloqueia: registra com alerta.** A pessoa escreve o
  motivo e o RH aceita ou recusa. Bloquear deixaria gente sem ponto por causa de GPS ruim dentro do prédio, e a
  falta de marcação é pior que a marcação a conferir.
- Q: Quem cuida do RH (jornada, pendência, atestado)? → A: **Só o Superadmin**, como o `/rh` de hoje. Atestado é
  dado de saúde e pede poucos olhos. A regra fica numa função só, para abrir a outro papel depois.
- Q: Quantas batidas por dia? → A: **Duas, entrada e saída.** O intervalo de almoço fica cadastrado na jornada e é
  descontado sozinho.
- Q: Quem a pessoa precisa ser no evento para bater o ponto lá? → A: **Qualquer vaga da escala** daquele evento
  (coordenação, personagem, técnico), desde que o convite não tenha sido recusado. O dono citou a coordenadora como
  exemplo, não como limite.
- Q: O ponto no evento vale só na saída? → A: **Vale na saída e na entrada.** O caso da Lucimara é a saída; o
  espelho dele (evento de manhã, chega à sede depois) usa a mesma regra na entrada.
- Q: A pessoa que esqueceu de bater faz o quê? → A: **Pede o ajuste pelo sistema** (dia, hora e motivo) e o RH
  decide. Ninguém edita a própria marcação.

## Cenários e Verificação *(obrigatório)*

### História 1 — Bater o ponto na sede, pelo celular (Prioridade: P1)

O RH cadastra a jornada da Lucimara: segunda a sexta, das 10h às 17h, com uma hora de intervalo. Ela chega à
sede, abre o sistema no celular e toca em "Bater entrada". O sistema lê a posição naquele instante, confere que
está dentro do raio da sede e grava a entrada com a hora do sistema. Às 17h ela toca em "Bater saída". Na mesma
tela ela vê o dia, a semana (horas previstas, horas feitas, saldo) e os meses anteriores.

**Por que esta prioridade**: é o registro. Sem ele não há falta, atestado nem evento para ligar.

**Verificação**: cenários 1 a 7 do `verify_363.py` — jornada com vigência, batida no local, fora do local,
sem localização, toque duplo, saldo com tolerância e pessoa sem jornada.

**Cenários de aceite**:

1. **Dado** uma pessoa com jornada vigente e a sede com posição e raio definidos, **Quando** ela bate a entrada
   dentro do raio, **Então** a marcação nasce "No local", com a hora do sistema, e a tela passa a oferecer a saída.
2. **Dado** a mesma pessoa a 2 km da sede, **Quando** ela bate a entrada, **Então** o sistema pede o motivo, grava
   a marcação "Fora do local" com a distância, e ela entra na lista de pendências do RH.
3. **Dado** um celular que negou a localização, **Quando** a pessoa bate, **Então** o sistema explica como liberar,
   e se ela seguir mesmo assim a marcação nasce "Sem localização", com motivo, como pendência.
4. **Dado** a jornada das 10h às 17h, **Quando** o RH a troca para 9h às 16h a partir de 1º de dezembro,
   **Então** novembro segue calculado pela jornada antiga.
5. **Dado** uma pessoa sem jornada cadastrada, **Quando** ela entra no sistema, **Então** não vê a tela do ponto,
   e a tentativa direta de bater é recusada.
6. **Dado** dois toques seguidos no mesmo botão, **Quando** os dois chegam ao sistema, **Então** existe uma
   marcação só.

---

### História 2 — O RH acompanha a equipe e resolve o que ficou pendente (Prioridade: P1)

O RH abre o ponto da equipe e vê, por pessoa e por mês, as marcações, as horas e o saldo. Uma lista separada traz
só o que pede decisão: marcação fora do local, sem localização ou com localização imprecisa, dia de jornada sem
batida, saída esquecida, pedido de ajuste e ausência a decidir. O RH aceita ou recusa cada item. Quando a pessoa
esqueceu de bater, ela pede o ajuste com dia, hora e motivo; o RH aceita e a marcação entra identificada como
ajuste, com autor e motivo. A marcação original nunca some.

**Por que esta prioridade**: o ponto que aceita marcação com alerta só funciona se alguém olha o alerta.

**Verificação**: cenários 8 a 11 — lista de pendências, aceite e recusa, ajuste com trilha, e papel sem
permissão barrado (deve falhar).

**Cenários de aceite**:

1. **Dado** uma marcação "Fora do local" com motivo, **Quando** o RH a aceita, **Então** ela passa a contar nas
   horas e sai das pendências; **Quando** recusa, **Então** fica visível como recusada, com o motivo da recusa, e
   não conta.
2. **Dado** um dia de jornada sem saída, **Quando** a pessoa pede o ajuste "saí às 17h, esqueci de bater" e o RH
   aceita, **Então** o dia fecha com uma saída marcada como ajuste, com quem pediu, quem aceitou e quando.
3. **Dado** um usuário que não é do RH, **Quando** ele tenta abrir o ponto de outra pessoa, **Então** recebe
   recusa e nenhum dado.

---

### História 3 — Avisar a ausência e anexar o atestado (Prioridade: P2)

A pessoa abre "Avisar ausência", escolhe o tipo (atestado médico, falta combinada, outro), o dia ou o trecho do
dia, escreve o motivo e, se tiver, fotografa o atestado. Vale para amanhã e vale para a falta de ontem. O RH
recebe o aviso, abre o atestado e aceita ou recusa. Ausência aceita abona as horas daquele período: o dia não
vira débito nem pendência de batida.

**Por que esta prioridade**: fecha o registro do dia em que a pessoa não veio; depende da História 1 para ter
onde aparecer.

**Verificação**: cenários 12 a 14 — ausência aceita abona, recusada não abona, e o atestado não abre para
quem não é a própria pessoa nem o RH (deve falhar).

**Cenários de aceite**:

1. **Dado** uma ausência de dia inteiro com atestado, **Quando** o RH aceita, **Então** o dia aparece como
   "Ausência aceita", sem débito no saldo.
2. **Dado** uma consulta das 10h às 12h, **Quando** aceita, **Então** só essas duas horas são abonadas e a pessoa
   bate o ponto no resto do dia.
3. **Dado** o atestado da Lucimara, **Quando** outro colega (de qualquer papel que não o RH) tenta abrir o
   arquivo pelo endereço, **Então** recebe "não encontrado".
4. **Dado** uma ausência ainda sem decisão, **Quando** a pessoa a cancela, **Então** ela some das pendências e o
   dia volta a pedir batida.

---

### História 4 — Bater o ponto no evento (Prioridade: P2)

A Lucimara bate a entrada na sede às 10h e sai para coordenar um evento das 16h às 19h. Às 19h05, no local do
evento, ela abre o ponto. Como está na escala de um evento daquele dia, a tela oferece "Bater saída no evento" e
mostra o evento. O sistema confere a escala, confere que o evento é de hoje e não foi cancelado, e compara a
posição dela com o endereço do evento. O dia fecha como cumprido. As duas horas além das 17h aparecem como "Em
evento": não entram no saldo e não aparecem como hora extra, porque o evento é pago à parte.

**Por que esta prioridade**: é a regra particular da Manto e a razão de o ponto morar dentro do sistema, que já
sabe quem está escalado onde.

**Verificação**: cenários 15 a 19 — saída no evento fecha o dia sem extra, pessoa fora da escala barrada (deve
falhar), evento cancelado barrado (deve falhar), fora do raio do evento vira pendência, e evento sem endereço
localizável.

**Cenários de aceite**:

1. **Dado** a pessoa ligada à própria ficha de artista e escalada num evento de hoje que termina às 19h,
   **Quando** ela bate a saída no local do evento às 19h05, **Então** o dia conta como cumprido, o saldo do dia é
   zero e o espelho mostra "2h05 em evento".
2. **Dado** a mesma pessoa, **Quando** tenta vincular a saída a um evento em que não está escalada, **Então** o
   sistema recusa e nada é gravado.
3. **Dado** um evento cancelado, **Quando** ela tenta vincular, **Então** o evento nem aparece na lista e a
   tentativa direta é recusada.
4. **Dado** a posição a 3 km do endereço do evento, **Quando** ela bate, **Então** a marcação entra com o alerta
   "Fora do local do evento", com motivo, para o RH decidir.
5. **Dado** um dia sem nenhuma entrada, **Quando** ela bate só a saída no evento, **Então** a saída é gravada e o
   dia fica com a pendência "Falta a entrada", que o RH resolve.
6. **Dado** uma pessoa da equipe sem ficha de artista ligada, **Quando** abre o ponto, **Então** não vê a opção
   de evento.

---

### Casos de borda

- **GPS dentro de prédio**: a precisão informada pelo aparelho fica guardada. Precisão pior que 100 m gera o
  alerta "Localização imprecisa", mesmo com o ponto caindo dentro do raio.
- **Computador de mesa**: pode bater, mas a localização do navegador costuma ser imprecisa e a marcação entra
  com alerta.
- **Sem sinal no evento**: a batida precisa de internet. Sem ela, a pessoa pede o ajuste depois, vinculando o
  evento; a conferência da escala é a mesma.
- **Evento com endereço vazio ou que o mapa não acha**: a marcação entra com o alerta "Endereço do evento não
  localizado" e a posição lida fica guardada para o RH conferir.
- **Evento cancelado ou pessoa tirada da escala depois da batida**: a marcação fica, e vira pendência para o RH
  rever.
- **Evento que não encosta na jornada** (jornada até 17h, evento às 20h): a pessoa bate a saída na sede às 17h,
  como em qualquer dia. Se bater só no evento, vale a regra da História 4: há entrada no dia, o dia fecha sem
  extra.
- **Evento em dia sem jornada** (sábado): não há ponto a bater; o evento segue só como evento.
- **Feriado e recesso**: o RH cadastra o dia sem expediente uma vez, para todos; ninguém fica com pendência.
- **Saída depois da meia-noite**: a marcação pertence ao dia da entrada aberta.
- **Virada do dia**: o dia do ponto é o de São Paulo, nunca o do servidor.
- **"Ver como"**: o Superadmin simulando outro papel continua batendo o próprio ponto; ninguém bate por ninguém.
- **Pessoa que perde o acesso ou sai da empresa**: a jornada ganha data de fim; o histórico fica.

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Jornada e local de trabalho**

- **FR-001**: O RH DEVE poder cadastrar a jornada de cada pessoa da equipe: para cada dia da semana, entrada,
  saída e intervalo. A carga semanal é calculada e mostrada, não digitada.
- **FR-002**: A jornada DEVE ter vigência. Mudar a jornada cria uma vigência nova a partir de uma data; os dias
  anteriores seguem calculados pela jornada da época.
- **FR-003**: Só DEVE bater ponto quem tem jornada vigente e acesso ao sistema. Para os demais a tela não existe.
- **FR-004**: O RH DEVE poder definir o local de trabalho (a sede) como um ponto no mapa e um raio, partindo do
  endereço já cadastrado ou da própria posição no momento ("estou na sede agora"). Raio inicial: 150 m.
- **FR-005**: O RH DEVE poder cadastrar dias sem expediente (feriado, recesso), que valem para toda a equipe.

**Bater o ponto**

- **FR-006**: A pessoa DEVE bater entrada e saída com um toque, numa tela desenhada para o celular (390 px, sem
  rolagem lateral). São duas batidas por dia; o intervalo cadastrado é descontado sozinho.
- **FR-007**: A hora da marcação DEVE ser a do sistema, no horário de São Paulo. A hora do aparelho não conta.
- **FR-008**: Toda marcação DEVE guardar a posição lida, a precisão informada pelo aparelho, a distância até o
  local esperado e o resultado: "No local", "Fora do local", "Localização imprecisa" ou "Sem localização".
- **FR-009**: A localização DEVE ser lida só no instante da batida, nunca em segundo plano. Na primeira vez, a
  tela explica o que é coletado e para quê, e guarda a ciência da pessoa.
- **FR-010**: Marcação fora do local, imprecisa ou sem localização NÃO DEVE ser bloqueada: exige motivo escrito e
  entra como pendência do RH.
- **FR-011**: Toque repetido ou reenvio NÃO DEVE criar duas marcações.
- **FR-012**: A pessoa NÃO DEVE poder editar nem apagar marcação, a própria inclusive.

**O ponto de cada um**

- **FR-013**: A pessoa DEVE ver o dia (falta bater a entrada, em expediente desde tal hora, dia fechado), a
  semana com horas previstas, horas feitas e saldo, e os meses anteriores.
- **FR-014**: O saldo DEVE desprezar variações de até 5 minutos por marcação, limitadas a 10 minutos por dia. O
  saldo é informativo: não altera nenhum pagamento.
- **FR-015**: A pessoa DEVE poder pedir ajuste de marcação esquecida, informando dia, hora, se é entrada ou saída
  e o motivo.

**O RH**

- **FR-016**: O RH DEVE ver, por pessoa e por mês, marcações, horas, saldo, ausências e dias de evento, e uma
  lista só com o que pede decisão.
- **FR-017**: O RH DEVE aceitar ou recusar cada pendência (recusa com motivo) e lançar ou corrigir marcação com
  motivo. A marcação original é preservada, e a correção guarda autor e hora. A pessoa vê que houve ajuste.
- **FR-018**: Marcação recusada NÃO DEVE contar nas horas; continua visível como recusada.
- **FR-019**: A seção de RH DEVE deixar de ser uma tela vazia e passar a levar a: equipe e jornadas, ponto do mês,
  pendências e ausências.

**Ausências**

- **FR-020**: A pessoa DEVE poder avisar ausência: tipo (atestado médico, falta combinada, outro), dia inteiro ou
  trecho do dia, um ou mais dias, motivo e anexo (foto ou PDF). Vale para data futura e para até 30 dias atrás. O
  anexo pode chegar depois, enquanto não houver decisão.
- **FR-021**: O RH DEVE aceitar ou recusar a ausência. Aceita, abona as horas previstas do período; recusada, não
  abona.
- **FR-022**: A pessoa DEVE poder cancelar a ausência enquanto não houver decisão.
- **FR-023**: O atestado e os demais anexos de ausência DEVEM abrir só para a própria pessoa e para o RH. Para
  qualquer outro, o arquivo "não existe".
- **FR-024**: O RH DEVE ser avisado de ausência nova e de pedido de ajuste; a pessoa DEVE ser avisada da decisão.

**Ponto no evento**

- **FR-025**: O RH DEVE poder ligar a pessoa da equipe à própria ficha de artista. O sistema sugere a ficha por
  e-mail e nome; uma ficha liga a uma pessoa só.
- **FR-026**: Ao bater, a pessoa DEVE poder escolher "no evento" quando está na escala de um evento daquele dia.
  A lista traz só esses eventos, e nunca um cancelado. Sem ficha ligada ou sem evento no dia, a opção não aparece.
- **FR-027**: O sistema DEVE conferir de novo, ao gravar, que a pessoa está na escala daquele evento (qualquer
  vaga, convite não recusado), que o evento é do dia e que não está cancelado. Se uma dessas falhar, recusa e não
  grava.
- **FR-028**: Na batida no evento, o local esperado DEVE ser o endereço do evento (raio inicial: 300 m) e o
  horário esperado, o do evento: saída de 30 minutos antes a 2 horas depois do término; entrada de 2 horas antes
  do início até o término. Fora do raio ou do horário, a marcação entra com alerta e motivo, como na FR-010.
- **FR-029**: O dia com saída no evento e alguma entrada (na sede ou no evento) DEVE contar como jornada cumprida:
  saldo do dia zero, sem débito pelas horas que faltaram na sede.
- **FR-030**: As horas além do horário contratual num dia de evento DEVEM aparecer à parte, como "Em evento", e
  NÃO DEVEM somar ao saldo nem aparecer como hora extra.
- **FR-031**: Evento cancelado ou pessoa tirada da escala depois da batida DEVE transformar a marcação em
  pendência do RH; a marcação não some.
- **FR-032**: O ponto NÃO DEVE alterar escala, cachê nem pagamento do evento. Ele só lê a agenda.

**Geral**

- **FR-033**: Ninguém DEVE bater ponto por outra pessoa. O "Ver como" não muda de quem é o ponto; o RH corrige
  por ajuste identificado, nunca batendo no lugar.

### Entidades *(se houver dados)*

- **Jornada**: de quem é, vigência (início e fim) e, por dia da semana, entrada, saída e intervalo — modelo em
  `app/models.py`, migration à mão.
- **Local de trabalho**: a sede, com ponto no mapa e raio. Nasce com uma linha só.
- **Marcação de ponto**: de quem, entrada ou saída, hora do sistema, dia a que pertence, posição, precisão,
  distância, resultado da localização, motivo escrito, evento vinculado (se houver), situação (válida, a decidir,
  aceita, recusada), e se é original ou ajuste (com autor, motivo e a marcação que corrige).
- **Ausência**: de quem, tipo, período (dias e, se for trecho, horário), motivo, anexos, situação (a decidir,
  aceita, recusada, cancelada), quem decidiu e quando.
- **Dia sem expediente**: data e nome.
- **Ligação pessoa ↔ ficha de artista**: uma por pessoa. É o que permite conferir a escala do evento.
- **Posição do evento**: a coordenada do endereço do evento, guardada na primeira consulta ao mapa e refeita
  quando o endereço muda.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

Os nomes das rotas fecham no plano; a regra de cada grupo é esta (Princípio XIII, linha por rota em `docs/01`
§4.3):

- **O ponto de cada um** (ver o próprio ponto, bater, pedir ajuste, avisar e cancelar ausência): qualquer usuário
  logado **com jornada vigente**, sempre sobre os próprios dados, decidido pelo usuário da sessão e nunca por id
  vindo do cliente. Recurso de outra pessoa devolve 404.
- **O RH** (jornadas, local de trabalho, dias sem expediente, ponto da equipe, pendências, decisão de ausência,
  ajuste, ligação com a ficha de artista): **Superadmin**, por uma função única chamada no início de cada view. O
  gate vestigial `has_permission("rh.view")` do painel de RH sai.
- **Arquivo do atestado**: dono ou RH; para os demais, 404.

## Verificação (`verify_363.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/363-ponto-digital/verify_363.py`, contra `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por `POST /api/auth/login`; escrita conferida por
conexão separada; limpeza no `finally`. A consulta ao mapa é substituída por resposta fixa: o verify não chama o
Google. Para o evento, o verify assume uma vaga existente sem artista (`talent_id IS NULL`) e a devolve no fim;
nunca cria vaga com personagem inventado.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | RH cadastra jornada e troca a partir de uma data | vigência: o passado segue pela jornada antiga | não |
| 2 | Entrada dentro do raio da sede | marcação "No local", hora do sistema | não |
| 3 | Entrada a 2 km | "Fora do local", motivo obrigatório, vira pendência | não |
| 4 | Batida sem posição | "Sem localização", motivo obrigatório | não |
| 5 | Dois envios iguais seguidos | uma marcação só | não |
| 6 | Semana com atrasos de 4 e de 20 minutos | tolerância: só o de 20 pesa no saldo | não |
| 7 | Pessoa sem jornada tenta bater | recusa, nada gravado | **sim** |
| 8 | Lista de pendências do RH | traz fora do local, sem batida e pedido de ajuste; não traz marcação normal | não |
| 9 | RH aceita uma pendência e recusa outra | aceita conta nas horas; recusada não conta e fica visível | não |
| 10 | Pedido de ajuste aceito | marcação de ajuste com autor e motivo; original intacta | não |
| 11 | Usuário comum abre o ponto de outra pessoa e as telas do RH | 403/404, nenhum dado | **sim** |
| 12 | Ausência de dia inteiro aceita | dia abonado, sem débito | não |
| 13 | Ausência recusada | dia segue com débito | não |
| 14 | Colega tenta abrir o atestado pelo endereço | 404 | **sim** |
| 15 | Entrada na sede, saída no evento em que está escalada | dia cumprido, saldo zero, horas "em evento" fora do saldo | não |
| 16 | Vincular evento em que não está escalada | recusa, nada gravado | **sim** |
| 17 | Vincular evento cancelado | recusa, nada gravado | **sim** |
| 18 | Saída no evento a 3 km do endereço | alerta "Fora do local do evento", pendência | não |
| 19 | Evento com endereço que o mapa não acha | alerta "Endereço do evento não localizado", posição guardada | não |
| 20 | "Ver como" ligado | a marcação é do usuário real | não |
| 21 | Limpeza | usuários, jornadas, marcações, ausências e arquivos descartáveis apagados; vaga devolvida | — |

Conferência de tela: "Meu ponto", "Avisar ausência" e a batida no evento em 390×844 (o uso real é o celular);
equipe, ponto do mês e pendências do RH em 390 px e no computador. A permissão de localização do navegador se
confere num celular de verdade antes de publicar: o Browser pane não a reproduz.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Com o sistema aberto no celular, bater o ponto leva até 10 segundos e no máximo 2 toques.
- **SC-002**: Toda marcação tem hora do sistema e resultado de localização; nenhuma depende do relógio do aparelho.
- **SC-003**: No caso da Lucimara (jornada das 10h às 17h, evento das 16h às 19h, saída às 19h05 no evento), o
  espelho mostra dia cumprido, zero de hora extra e "2h05 em evento".
- **SC-004**: O RH fecha o mês de uma pessoa (marcações, ausências, pendências resolvidas) sem planilha paralela.
- **SC-005**: Nenhum papel além da própria pessoa e do RH consegue abrir um atestado.
- **SC-006**: Nenhuma tela do ponto tem rolagem lateral em 390 px.

## Fora de escopo

- Descontar falta ou atraso do salário, pagar hora extra, banco de horas com compensação formal.
- Férias, 13º, rescisão, holerite.
- Fechamento mensal com ciência da pessoa, e exportação do espelho para o contador (candidatos a seguinte).
- Lembrete no celular de "você ainda não bateu o ponto" (candidato a seguinte; o aviso da 332 já existe).
- Bater o ponto sem internet.
- Rastrear a pessoa ao longo do dia, foto no ato da batida, biometria.
- Ponto para quem não tem acesso ao sistema, e para artista que não é da equipe.
- Mais de um local fixo de trabalho.
- Homologar o sistema como registrador de ponto por programa (Portaria 671/2021).
- Mudar escala, cachê ou pagamento de evento.

## Docs a atualizar

`docs/01` (§3 inventário das rotas, §4.3 gates, tabelas novas), `docs/02` (telas "Meu ponto" e RH), `docs/03`
(entrada no topo), nota de domínio do RH (`docs/regras-de-negocio/rh.md` depois do merge da 359; até lá, a seção de
RH do `docs/04`), `docs/00` §3 e §4 (o RH ganha núcleo e deixa o gate vestigial), `docs/05` (quita o `rh.view`
nunca semeado; abre as dívidas do registrador não homologado e do prazo de guarda). Decisões a virar nota em
`docs/decisoes/`: ligação pessoa ↔ ficha de artista; marcação fora do local é aceita com alerta; gate do RH por
função, sem `permissions`.

## Premissas

- A equipe bate o ponto pelo app interno, com o próprio acesso. Hoje 12 das 14 pessoas com salário têm acesso; quem
  não tem (uma pessoa só de pagamento) fica fora até ganhar acesso.
- Uma sede só. Raios iniciais de 150 m (sede) e 300 m (evento), ajustáveis pelo RH.
- Tolerância de 5 minutos por marcação e 10 por dia, a prática usual da CLT.
- Ensaio não é evento para o ponto: ensaio na sede é expediente comum.
- O endereço do evento é o da agenda. Endereço vago gera alerta, não bloqueio.
- Os arquivos de atestado ficam no disco do backend, como os demais (decisão de 24/06/2026).
- Marcações e atestados não têm expurgo automático nesta feature; o prazo de guarda fica registrado como dívida.

## Riscos que o código não resolve (para o dono)

- **Evento além da jornada, pago como cachê, fora da conta de hora extra.** É a regra da casa e a feature a
  registra assim. Para quem é registrado em carteira, a lei pode entender essas horas como extra mesmo com
  pagamento à parte. Vale confirmar com o contador ou um advogado trabalhista antes de usar o espelho como prova.
  O sistema guarda as horas "em evento" separadas, e a informação existe qualquer que seja a leitura.
- **Não é um ponto eletrônico homologado.** O registro é controle interno. Ele não emite o comprovante nem o
  arquivo fiscal que a Portaria 671/2021 pede de um registrador por programa. Até onde sei, empresa com até 20
  empregados não é obrigada a controlar ponto (CLT, art. 74, §2º); confirmar com o contador.
- **Localização prova menos do que parece.** O navegador não detecta posição falsificada no aparelho. A feature
  levanta a barra (posição, precisão, hora do sistema, alerta, conferência do RH), mas não é à prova de fraude.
- **Localização e atestado são dados pessoais**, e o atestado é dado de saúde. A feature coleta só no ato, avisa a
  pessoa e restringe o acesso. O aviso à equipe e o prazo de guarda pedem a mesma revisão jurídica da 350.
