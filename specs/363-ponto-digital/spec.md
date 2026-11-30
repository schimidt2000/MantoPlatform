# Feature 363 — A equipe bate o ponto pelo celular, e o RH controla jornada, ausência e férias

**Branch**: `363-ponto-digital` (da `main`, head `c2e8a5ca`) · **Created**: 2026-11-25 · **Status**: Implementada na branch
em 25/11/2026, sem merge (`verify_363` 31/31), com as decisões do dono de 25/11 ·
**Migration**: aditiva (tabelas novas do ponto, da ausência e das férias; ligação pessoa ↔ ficha de artista;
coordenada do evento; revisão definida no plano, reencadeada sobre a head da `main` no merge) · **Nível**: 1
(feature: migration, endpoints e telas novas, dois domínios: RH e agenda) — constituição, Princípio VI

**Input**: pedido do dono, ditado em 25/11/2026, e a resposta dele à primeira versão desta spec, no mesmo dia.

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

Depois de ler a primeira versão:

> Quando estiver fora do local, não quero que aceite não, quero que mostre: você não está dentro do local, ou seja,
> não pode marcar esse ponto. E a gente pode deixar um raio um pouco maior, para que o GPS não falhe.

> Acho que é interessante a batida do almoço ser possível. Às vezes a pessoa pode: hoje eu vou tirar um almoço de 2
> horas que eu tenho que resolver uma outra coisa. Isso já fica computado também.

> A gente pode colocar na mesma spec o controle de férias. Normalmente, para a maioria das pessoas, são 30 dias de
> férias a cada um ano trabalhado. Eu preciso marcar quais foram os dias de férias tirados, para eu conseguir fazer
> esse controle. Esses dias faltados podem ser descontados das férias, por exemplo. Eu preciso desse controle de
> férias por pessoa.

> Essa ligação pode ser feita, da pessoa do banco de talentos com as pessoas internas. São a mesma pessoa, só que
> são dois propósitos diferentes: um é para as coisas internas, outro é para o evento.

Em 30/11/2026, com a feature pronta na branch, depois de conversar com o sócio:

> Seria interessante que a pessoa visse um resumo dela da semana. Por exemplo, a pessoa se atrasou 10 minutos na
> segunda, na terça mais 20. Aí ela consegue acompanhar quanto que ela tá devendo, quanto que ela tá fora, para
> que ela consiga fazer esse ajuste durante a semana. Porque às vezes tudo bem, você sai 10 minutos antes um dia,
> você sai 10 minutos depois um outro e tá pago.

O que existe hoje, apurado em 25/11/2026 no código e no `manto_local`:

- **O RH é uma tela vazia.** `/rh` só responde a quem é Superadmin e não guarda nada. Jornada, falta, atestado e
  férias vivem fora do sistema.
- **Quem tem salário no sistema**: 14 pessoas, 12 com acesso. A folha já existe (histórico de salário e planilha de
  pagamentos) e não sabe quantas horas ninguém trabalhou nem quando a pessoa começou na empresa.
- **Equipe e artista são fichas diferentes, sem ligação.** Quem trabalha na sede é usuário do sistema; quem é
  escalado em evento é uma ficha de artista. A Lucimara tem as duas (7 vagas de apoio em evento nos últimos 180
  dias), e nada no banco diz que são a mesma pessoa. 8 das 14 pessoas estão nessa situação.
- **O evento sabe o endereço e a hora de término, mas não a posição no mapa.** 350 dos 357 eventos dos últimos 180
  dias têm endereço escrito; nenhum tem coordenada guardada. O sistema já consulta o mapa do Google para outra
  conta (cidade do evento, para o transporte).
- **O app interno já se instala no celular** e já manda aviso (332).

## Clarifications

### Session 2026-11-25 — respostas do dono

- Q: Fora do local, o sistema bloqueia a batida? → A: **Bloqueia.** A tela diz que a pessoa não está no local e a
  marcação não entra. O raio fica maior, para o GPS não falhar. (A primeira versão registrava com alerta; o dono
  inverteu.)
- Q: Quantas batidas por dia? → A: **Até quatro: entrada, saída para o almoço, volta do almoço e saída.** O almoço
  é opcional. Quem bate o almoço tem o intervalo real contado (o almoço de duas horas pesa duas horas); quem não
  bate tem o intervalo cadastrado descontado.
- Q: Férias entram nesta feature? → A: **Entram.** Controle por pessoa: quantos dias tem direito (30 por ano
  trabalhado, para a maioria), quais dias tirou, e falta que o RH decidir descontar das férias.
- Q: A pessoa da equipe e a ficha de artista são ligadas? → A: **São.** É a mesma pessoa com dois propósitos, um
  interno e um de evento.
- Q: O ponto entra na conta do pagamento? → A: **Não nesta feature** (confirmado). O sistema registra, soma as
  horas e mostra o saldo; a planilha de pagamentos segue como está.
- Q: Quem cuida do RH? → A: **Só o Superadmin** (confirmado).
- Q: Os riscos da última seção? → A: **O dono está ciente de todos e segue.**

### Session 2026-11-25 — decididas no fluxo autônomo

O dono pede para perguntar pouco; cada uma segue a opção recomendada e decorre do que ele respondeu:

- Q: E quando o celular não entrega a localização? → A: **Também bloqueia.** Se a falta de localização passasse,
  negar a permissão viraria o atalho para bater de qualquer lugar.
- Q: E quem estava no local e o GPS falhou? → A: **Pede o ajuste ao RH**, com o motivo. É a única saída, e quem
  decide é o RH. A tentativa barrada fica guardada (hora, posição lida, distância) para o RH ver junto do pedido.
- Q: Qual o raio? → A: **300 m na sede e 500 m no evento**, ajustáveis pelo RH. O do evento é maior porque o mapa
  costuma cair no meio da rua ou na portaria de condomínio e sítio.
- Q: E a localização imprecisa? → A: **Bloqueia quando a imprecisão é maior que o próprio raio** (o caso do
  computador de mesa) e pede para tentar de novo. Dentro disso, vale a posição lida.
- Q: E o evento cujo endereço o mapa não acha? → A: **Não dá para conferir, então não bate.** A tela explica, e a
  pessoa pede o ajuste vinculando o evento.
- Q: Quem a pessoa precisa ser no evento? → A: **Qualquer vaga da escala** daquele evento (coordenação,
  personagem, técnico), com convite não recusado. O dono citou a coordenadora como exemplo.
- Q: O ponto no evento vale só na saída? → A: **Na saída e na entrada.** O espelho do caso da Lucimara (evento de
  manhã, sede depois) usa a mesma regra.
- Q: Férias contam como? → A: **Em dias corridos**, o costume do "30 dias por ano". O direito nasce a cada ano
  completo desde a data de início da pessoa na empresa.
- Q: Quem lança as férias? → A: **O RH.** A pessoa vê o próprio saldo e os períodos, não lança. Pedir férias pelo
  sistema fica para depois.
- Q: Toda falta desconta das férias? → A: **Não: o RH decide falta por falta.** O dono disse que "podem ser"
  descontadas.
- Q: E as férias tiradas antes de o sistema existir? → A: **O RH lança o período antigo ou um ajuste de saldo com
  motivo.** Sem isso o saldo nasce errado no primeiro dia.

## Cenários e Verificação *(obrigatório)*

### História 1 — Bater o ponto na sede, pelo celular (Prioridade: P1)

O RH cadastra a jornada da Lucimara: segunda a sexta, das 10h às 17h, com uma hora de intervalo. Ela chega à
sede, abre o sistema no celular e toca em "Bater entrada". O sistema lê a posição naquele instante. Dentro do
raio da sede, grava a entrada com a hora do sistema. Fora do raio, ou sem localização, a tela diz "Você não está
no local de trabalho" e nada é marcado. Na hora do almoço ela pode tocar em "Sair para o almoço" e depois em
"Voltar do almoço"; se não tocar, o sistema desconta a hora cadastrada. Às 17h, "Bater saída". Na mesma tela ela
vê o dia, a semana (horas previstas, horas feitas, saldo) e os meses anteriores.

**Por que esta prioridade**: é o registro. Sem ele não há falta, atestado, férias nem evento para ligar.

**Verificação**: cenários 1 a 9 do `verify_363.py` — jornada com vigência, batida no local, bloqueio fora do
local, bloqueio sem localização, almoço batido e não batido, toque duplo, saldo com tolerância e pessoa sem
jornada.

**Cenários de aceite**:

1. **Dado** uma pessoa com jornada vigente e a sede com posição e raio definidos, **Quando** ela bate a entrada
   dentro do raio, **Então** a marcação nasce com a hora do sistema e a tela passa a oferecer o almoço e a saída.
2. **Dado** a mesma pessoa a 2 km da sede, **Quando** ela tenta bater, **Então** a tela diz que ela não está no
   local, mostra a distância, não cria marcação, guarda a tentativa e oferece "Tentar de novo" e "Pedir ajuste".
3. **Dado** um celular que negou a localização, **Quando** a pessoa tenta bater, **Então** a tela explica como
   liberar e nada é marcado.
4. **Dado** a jornada com uma hora de intervalo, **Quando** ela sai para o almoço às 12h e volta às 14h,
   **Então** o dia desconta duas horas, e não uma.
5. **Dado** a mesma jornada, **Quando** ela não bate o almoço, **Então** o dia desconta a hora cadastrada.
6. **Dado** a jornada das 10h às 17h, **Quando** o RH a troca para 9h às 16h a partir de 1º de dezembro,
   **Então** novembro segue calculado pela jornada antiga.
7. **Dado** uma pessoa sem jornada cadastrada, **Quando** ela entra no sistema, **Então** não vê a tela do ponto,
   e a tentativa direta de bater é recusada.
8. **Dado** dois toques seguidos no mesmo botão, **Quando** os dois chegam ao sistema, **Então** existe uma
   marcação só.
9. **Dado** uma pessoa que se atrasou 10 minutos na segunda e 20 na terça, **Quando** ela abre o ponto na quarta,
   já com a entrada batida no horário, **Então** vê cada dia com o seu saldo, a frase "Você deve 30 min nesta
   semana." e a hora de saída que fecha a semana em dia (17h30, numa jornada até as 17h).
10. **Dado** a mesma pessoa, **Quando** ela sai 30 minutos depois na quarta, **Então** a semana aparece em dia.

---

### História 2 — O RH acompanha a equipe e resolve o que ficou pendente (Prioridade: P1)

O RH abre o ponto da equipe e vê, por pessoa e por mês, as marcações, as horas e o saldo. Uma lista separada traz
só o que pede decisão: pedido de ajuste, dia de jornada sem batida, saída esquecida, volta do almoço esquecida,
ausência a decidir e batida de evento que mudou depois. Quem foi barrado pela localização, ou esqueceu de bater,
pede o ajuste com dia, hora e motivo. O RH vê o pedido ao lado das tentativas barradas daquele dia (hora e
distância), aceita ou recusa. Aceito, a marcação entra identificada como ajuste, com quem pediu, quem aceitou e o
motivo. Nenhuma marcação some.

**Por que esta prioridade**: com o bloqueio, o pedido de ajuste é a única porta para quem estava no local e o GPS
falhou. Sem o RH decidindo, o ponto trava a equipe.

**Verificação**: cenários 10 a 13 — lista de pendências, pedido de ajuste aceito e recusado, tentativa barrada
visível no pedido, e papel sem permissão barrado (deve falhar).

**Cenários de aceite**:

1. **Dado** uma pessoa barrada às 10h02 a 400 m da sede, **Quando** ela pede o ajuste "entrei às 10h, GPS não
   pegou", **Então** o RH vê o pedido com a tentativa das 10h02 e a distância.
2. **Dado** esse pedido, **Quando** o RH aceita, **Então** o dia ganha uma entrada marcada como ajuste, com
   autor, motivo e hora da decisão; **Quando** recusa, **Então** a pessoa é avisada com o motivo e o dia segue sem
   entrada.
3. **Dado** um dia de jornada sem saída, **Quando** a pessoa pede "saí às 17h, esqueci de bater" e o RH aceita,
   **Então** o dia fecha.
4. **Dado** um usuário que não é do RH, **Quando** ele tenta abrir o ponto de outra pessoa, **Então** recebe
   recusa e nenhum dado.

---

### História 3 — Avisar a ausência e anexar o atestado (Prioridade: P2)

A pessoa abre "Avisar ausência", escolhe o tipo (atestado médico, falta combinada, outro), o dia ou o trecho do
dia, escreve o motivo e, se tiver, fotografa o atestado. Vale para amanhã e vale para a falta de ontem. O RH
recebe o aviso, abre o atestado e aceita ou recusa. Ausência aceita abona as horas daquele período: o dia não
vira débito nem pendência de batida.

**Por que esta prioridade**: fecha o registro do dia em que a pessoa não veio; depende da História 1 para ter
onde aparecer.

**Verificação**: cenários 14 a 16 — ausência aceita abona, recusada não abona, e o atestado não abre para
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
posição dela com o endereço do evento. Dentro do raio, o dia fecha como cumprido. As duas horas além das 17h
aparecem como "Em evento": não entram no saldo e não aparecem como hora extra, porque o evento é pago à parte.
Fora do raio do evento, vale o mesmo bloqueio da sede.

**Por que esta prioridade**: é a regra particular da Manto e a razão de o ponto morar dentro do sistema, que já
sabe quem está escalado onde.

**Verificação**: cenários 17 a 23 — saída no evento fecha o dia sem extra, pessoa fora da escala barrada (deve
falhar), evento cancelado barrado (deve falhar), bloqueio fora do raio do evento, evento sem endereço
localizável, evento que ainda não terminou, e ajuste vinculado a evento.

**Cenários de aceite**:

1. **Dado** a pessoa ligada à própria ficha de artista e escalada num evento de hoje que termina às 19h,
   **Quando** ela bate a saída no local do evento às 19h05, **Então** o dia conta como cumprido, o saldo do dia é
   zero e o espelho mostra "2h05 em evento".
2. **Dado** a mesma pessoa, **Quando** tenta vincular a saída a um evento em que não está escalada, **Então** o
   sistema recusa e nada é gravado.
3. **Dado** um evento cancelado, **Quando** ela tenta vincular, **Então** o evento nem aparece na lista e a
   tentativa direta é recusada.
4. **Dado** a posição a 3 km do endereço do evento, **Quando** ela tenta bater, **Então** a tela diz que ela não
   está no local do evento, nada é marcado, e ela pode pedir o ajuste vinculando o evento.
5. **Dado** um evento cujo endereço o mapa não localiza, **Quando** ela tenta bater nele, **Então** a tela
   explica que não dá para conferir o local e oferece o pedido de ajuste.
6. **Dado** o evento que termina às 19h, **Quando** ela tenta bater a saída nele às 16h30, **Então** a tela diz
   que o evento ainda não terminou e nada é marcado.
7. **Dado** um dia sem nenhuma entrada, **Quando** ela bate só a saída no evento, **Então** a saída é gravada e o
   dia fica com a pendência "Falta a entrada", que o RH resolve.
8. **Dado** uma pessoa da equipe sem ficha de artista ligada, **Quando** abre o ponto, **Então** não vê a opção
   de evento.

---

### História 5 — Controle de férias por pessoa (Prioridade: P2)

O RH informa, para cada pessoa, a data em que ela começou na empresa e quantos dias de férias tem por ano (30,
para a maioria). O sistema mostra quantos dias ela já tem direito, quantos tirou, quantos foram descontados e
quanto sobra, e a data em que nasce o próximo direito. O RH lança cada período de férias tirado. Nos dias de
férias o espelho mostra "Férias" e ninguém cobra batida. Diante de uma falta, o RH pode escolher "Descontar das
férias": sai um dia do saldo de férias e o dia deixa de pesar no saldo de horas. A pessoa vê o próprio saldo e os
períodos.

**Por que esta prioridade**: é controle que hoje não existe em lugar nenhum, e usa o que as Histórias 1 e 3 já
sabem (dia trabalhado, falta, ausência).

**Verificação**: cenários 24 a 29 — direito pelo ano completo, período lançado baixa o saldo e libera a batida,
falta descontada, ajuste de saldo, sobreposição recusada (deve falhar) e pessoa comum tentando lançar (deve
falhar).

**Cenários de aceite**:

1. **Dado** uma pessoa que começou em 01/03/2024 com 30 dias por ano, **Quando** o RH abre as férias dela em
   25/11/2026, **Então** vê 60 dias de direito e o próximo direito em 01/03/2027.
2. **Dado** essa pessoa, **Quando** o RH lança férias de 05/01 a 19/01, **Então** o saldo baixa 15 dias, e esses
   dias aparecem como "Férias" no espelho, sem pendência de batida.
3. **Dado** uma falta em 12/11 (dia de jornada sem trabalho e sem ausência aceita), **Quando** o RH escolhe
   "Descontar das férias", **Então** o saldo de férias baixa 1 dia e o dia 12 deixa de pesar no saldo de horas;
   **Quando** o RH desfaz, **Então** os dois voltam.
4. **Dado** uma pessoa que tirou 20 dias antes de o sistema existir, **Quando** o RH lança o ajuste "−20, férias
   de julho de 2025", **Então** o saldo reflete e o motivo fica visível.
5. **Dado** um período que cruza outro já lançado para a mesma pessoa, **Quando** o RH tenta salvar, **Então** o
   sistema recusa e aponta o período em conflito.
6. **Dado** um lançamento maior que o saldo, **Quando** o RH salva, **Então** o sistema avisa quantos dias
   passam do saldo e pede a confirmação; confirmado, o saldo fica negativo.
7. **Dado** uma pessoa sem dias de férias definidos, **Quando** ela abre o ponto, **Então** não vê o bloco de
   férias.

---

### Casos de borda

- **GPS dentro de prédio**: a precisão informada pelo aparelho fica guardada. Imprecisão maior que o raio barra a
  batida com o pedido de tentar de novo perto de uma janela.
- **Computador de mesa**: a localização do navegador costuma errar por quilômetros; cai no bloqueio da
  imprecisão. O ponto é do celular.
- **Sem sinal no evento**: a batida precisa de internet. Sem ela, a pessoa pede o ajuste depois, vinculando o
  evento; a conferência da escala é a mesma.
- **Evento cancelado ou pessoa tirada da escala depois da batida**: a marcação fica, e vira pendência para o RH
  rever.
- **Evento que não encosta na jornada** (jornada até 17h, evento às 20h): a pessoa bate a saída na sede às 17h,
  como em qualquer dia. Se bater só no evento, vale a regra da História 4: há entrada no dia, o dia fecha sem
  extra.
- **Evento em dia sem jornada** (sábado): não há ponto a bater; o evento segue só como evento. A tentativa de
  bater num dia da semana fora da jornada é recusada.
- **Batida em dia sem expediente** (feriado cadastrado): é gravada, como em dia de férias, e aparece para o RH
  como pendência a rever.
- **Falta que o RH já viu**: o RH mantém como falta (o débito fica), desconta das férias, ou lança a batida que
  faltou. Nos três casos o dia sai das pendências.
- **Saiu para o almoço e não bateu a volta**: o dia fica com a pendência "Falta a volta do almoço"; a pessoa pede
  o ajuste.
- **Almoço mais curto que o cadastrado**: conta o que foi batido.
- **Feriado e recesso**: o RH cadastra o dia sem expediente uma vez, para todos; ninguém fica com pendência, e o
  dia não consome férias de ninguém.
- **Férias que atravessam feriado ou fim de semana**: contam todos os dias, porque são dias corridos.
- **Batida em dia de férias ou de ausência aceita**: é gravada (a pessoa veio trabalhar) e aparece para o RH como
  pendência a rever.
- **Ausência pedida sobre dia de férias**: recusada na hora, com o período de férias apontado.
- **Saída depois da meia-noite**: a marcação pertence ao dia da entrada aberta.
- **Virada do dia**: o dia do ponto é o de São Paulo, nunca o do servidor.
- **"Ver como"**: o Superadmin simulando outro papel continua batendo o próprio ponto; ninguém bate por ninguém.
- **Pessoa que perde o acesso ou sai da empresa**: a jornada ganha data de fim; o histórico fica.

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Jornada e local de trabalho**

- **FR-001**: O RH DEVE poder cadastrar a jornada de cada pessoa da equipe: para cada dia da semana, entrada,
  saída e intervalo previsto. A carga semanal é calculada e mostrada, não digitada.
- **FR-002**: A jornada DEVE ter vigência. Mudar a jornada cria uma vigência nova a partir de uma data; os dias
  anteriores seguem calculados pela jornada da época.
- **FR-003**: Só DEVE bater ponto quem tem jornada vigente e acesso ao sistema. Para os demais a tela não existe.
- **FR-004**: O RH DEVE poder definir o local de trabalho (a sede) como um ponto no mapa e um raio, partindo do
  endereço já cadastrado ou da própria posição no momento ("estou na sede agora"). Raio inicial: 300 m.
- **FR-005**: O RH DEVE poder cadastrar dias sem expediente (feriado, recesso), que valem para toda a equipe.

**Bater o ponto**

- **FR-006**: A pessoa DEVE bater o ponto com um toque, numa tela desenhada para o celular (390 px, sem rolagem
  lateral, alvos de toque de pelo menos 44 px). São até quatro batidas por dia, nesta ordem: entrada, saída para o
  almoço, volta do almoço e saída. O almoço é opcional e acontece uma vez por dia. Enquanto lê a localização e
  envia, o botão diz o que está fazendo e não aceita segundo toque. Só se bate em dia da semana que está na
  jornada da pessoa.
- **FR-007**: Quando o almoço é batido, o dia DEVE descontar o intervalo real. Quando não é, DEVE descontar o
  intervalo previsto na jornada, desde que a pessoa tenha ficado mais de 4 horas entre a entrada e a saída (quem
  trabalhou só meio período não perde um almoço que não tirou).
- **FR-008**: A hora da marcação DEVE ser a do sistema, no horário de São Paulo. A hora do aparelho não conta.
- **FR-009**: Toda marcação DEVE guardar a posição lida, a precisão informada pelo aparelho e a distância até o
  local esperado.
- **FR-010**: A localização DEVE ser lida só no instante da batida, nunca em segundo plano. Na primeira vez, a
  tela explica o que é coletado e para quê, e guarda a ciência da pessoa.
- **FR-011**: Fora do raio do local esperado, o sistema DEVE recusar a batida e dizer à pessoa que ela não está no
  local, com a distância. Nenhuma marcação é criada.
- **FR-012**: Sem localização, ou com imprecisão maior que o raio, o sistema DEVE recusar a batida e orientar a
  pessoa (liberar a localização; tentar de novo em lugar aberto).
- **FR-013**: Toda tentativa recusada DEVE ficar guardada (hora, posição lida, precisão, distância e o motivo da
  recusa), visível ao RH. Tentativa não é marcação e não conta nas horas.
- **FR-014**: Toque repetido ou reenvio NÃO DEVE criar duas marcações.
- **FR-015**: A pessoa NÃO DEVE poder editar nem apagar marcação, a própria inclusive.

**O ponto de cada um**

- **FR-016**: A pessoa DEVE ver o dia (falta bater a entrada, em expediente desde tal hora, em almoço, dia
  fechado), a semana com horas previstas, horas feitas e saldo, e os meses anteriores.
- **FR-016a**: A pessoa DEVE ver o resumo da semana dia a dia (pedido de 30/11): o saldo de cada dia, de segunda a
  domingo, e quanto ela deve ou tem a mais na semana, numa frase. O atraso de hoje entra na conta na hora, sem
  esperar a saída: com a entrada batida, o sistema projeta o dia como se ela saísse no horário previsto. Quando
  ela deve até 2 horas na semana e está em expediente, a tela diz a que horas sair hoje para fechar a semana em
  dia. A semana vai de segunda a domingo e cada semana começa do zero.
- **FR-017**: O saldo DEVE desprezar variações de até 5 minutos por marcação, limitadas a 10 minutos por dia. O
  saldo é informativo: não altera nenhum pagamento.
- **FR-018**: A pessoa DEVE poder pedir ajuste de marcação, informando dia, hora, qual batida, o motivo e o
  evento, quando for o caso. É o caminho de quem foi barrado pela localização e de quem esqueceu de bater.

**O RH**

- **FR-019**: O RH DEVE ver, por pessoa e por mês, marcações, horas, saldo, ausências, férias e dias de evento, e
  uma lista só com o que pede decisão.
- **FR-020**: O RH DEVE aceitar ou recusar cada pedido de ajuste (recusa com motivo), vendo as tentativas
  recusadas daquele dia, e DEVE poder lançar ou corrigir marcação com motivo. A marcação original é preservada, e
  a correção guarda autor e hora. A pessoa vê que houve ajuste.
- **FR-020a**: Diante de um dia de jornada sem batida, o RH DEVE poder mantê-lo como falta: o dia segue pesando
  no saldo de horas, sai da lista de pendências, e a pessoa vê a falta registrada. Sem isso, a falta que o RH já
  viu ficaria na lista por semanas.
- **FR-021**: A seção de RH DEVE deixar de ser uma tela vazia e passar a levar a: equipe e jornadas, ponto do mês,
  pendências, ausências e férias.

**Ausências**

- **FR-022**: A pessoa DEVE poder avisar ausência: tipo (atestado médico, falta combinada, outro), dia inteiro ou
  trecho do dia, um ou mais dias, motivo e anexo (foto ou PDF). Vale para até 30 dias atrás e até um ano à
  frente. O anexo pode chegar depois, enquanto não houver decisão.
- **FR-023**: O RH DEVE aceitar ou recusar a ausência. Aceita, abona as horas previstas do período; recusada, não
  abona.
- **FR-024**: A pessoa DEVE poder cancelar a ausência enquanto não houver decisão.
- **FR-025**: O atestado e os demais anexos de ausência DEVEM abrir só para a própria pessoa e para o RH. Para
  qualquer outro, o arquivo "não existe".
- **FR-026**: O RH DEVE ser avisado de ausência nova e de pedido de ajuste; a pessoa DEVE ser avisada da decisão.

**Ponto no evento**

- **FR-027**: O RH DEVE poder ligar a pessoa da equipe à própria ficha de artista. O sistema sugere a ficha por
  e-mail e nome; uma ficha liga a uma pessoa só.
- **FR-028**: Ao bater, a pessoa DEVE poder escolher "no evento" quando está na escala de um evento daquele dia.
  A lista traz só esses eventos, e nunca um cancelado. Sem ficha ligada ou sem evento no dia, a opção não aparece.
- **FR-029**: O sistema DEVE conferir de novo, ao gravar, que a pessoa está na escala daquele evento (qualquer
  vaga, convite não recusado), que o evento é do dia e que não está cancelado. Se uma dessas falhar, recusa e não
  grava.
- **FR-030**: Na batida no evento, o local esperado DEVE ser o endereço do evento (raio inicial: 500 m), com as
  mesmas regras de recusa das FR-011 a FR-013. Evento cujo endereço não pôde ser localizado no mapa DEVE recusar a
  batida, explicando o motivo.
- **FR-031**: A batida no evento DEVE respeitar o horário do evento: saída de 30 minutos antes do término a 3
  horas depois; entrada de 2 horas antes do início até o término. Fora disso o sistema recusa e diz por quê. A
  batida no evento pertence ao dia em que o evento começa, mesmo quando a saída acontece depois da meia-noite.
- **FR-032**: O dia com batida no evento (a saída, a entrada ou as duas) e com entrada e saída marcadas DEVE
  contar como jornada cumprida: saldo do dia zero, sem débito pelas horas que faltaram na sede. Vale para o caso
  da Lucimara (entrada na sede, saída no evento) e para o espelho dele (entrada no evento de manhã, saída na
  sede).
- **FR-033**: As horas além do horário contratual num dia de evento (depois da saída prevista, ou antes da
  entrada prevista) DEVEM aparecer à parte, como "Em evento", e NÃO DEVEM somar ao saldo nem aparecer como hora
  extra.
- **FR-034**: Evento cancelado ou pessoa tirada da escala depois da batida DEVE transformar a marcação em
  pendência do RH; a marcação não some.
- **FR-035**: O ponto NÃO DEVE alterar escala, cachê nem pagamento do evento. Ele só lê a agenda.

**Férias**

- **FR-036**: O RH DEVE poder definir, por pessoa, a data de início na empresa e os dias de férias por ano (30
  como valor inicial). O controle de férias da pessoa só existe com os dois informados.
- **FR-037**: O sistema DEVE calcular, por pessoa: dias de direito (um lote a cada ano completo desde o início),
  dias tirados, dias descontados, ajustes, o saldo, e a data do próximo direito.
- **FR-038**: O RH DEVE poder lançar um período de férias (primeiro e último dia, em dias corridos). Período que
  cruza outro da mesma pessoa é recusado. Período maior que o saldo pede confirmação e deixa o saldo negativo.
- **FR-039**: Dia de férias DEVE aparecer como "Férias" no espelho, sem horas previstas e sem pendência de batida.
- **FR-040**: O RH DEVE poder descontar das férias uma falta (dia de jornada sem trabalho e sem ausência aceita):
  sai um dia do saldo de férias e o dia deixa de pesar no saldo de horas. O RH DEVE poder desfazer.
- **FR-041**: O RH DEVE poder lançar ajuste de saldo de férias, para mais ou para menos, com motivo.
- **FR-042**: A pessoa DEVE ver o próprio saldo de férias, os períodos, os descontos e os ajustes. Ela não lança.
- **FR-043**: Todo lançamento de férias DEVE guardar autor e hora. Corrigir ou remover um lançamento devolve os
  dias ao saldo e deixa o registro da remoção.

**Geral**

- **FR-044**: Ninguém DEVE bater ponto por outra pessoa. O "Ver como" não muda de quem é o ponto; o RH corrige
  por ajuste identificado, nunca batendo no lugar.

### Entidades *(se houver dados)*

- **Jornada**: de quem é, vigência (início e fim) e, por dia da semana, entrada, saída e intervalo previsto —
  modelo em `app/models.py`, migration à mão.
- **Local de trabalho**: a sede, com ponto no mapa e raio. Nasce com uma linha só.
- **Marcação de ponto**: de quem, qual batida (entrada, saída para o almoço, volta do almoço, saída), hora do
  sistema, dia a que pertence, posição, precisão, distância, evento vinculado (se houver), e se é original ou
  ajuste (com quem pediu, quem aceitou, o motivo e a marcação que corrige).
- **Tentativa recusada**: de quem, hora, qual batida tentou, posição lida, precisão, distância, evento (se
  houver) e o motivo da recusa.
- **Pedido de ajuste**: de quem, dia, hora e batida pedidos, motivo, evento (se houver), situação (a decidir,
  aceito, recusado), quem decidiu e o motivo da recusa.
- **Ausência**: de quem, tipo, período (dias e, se for trecho, horário), motivo, anexos, situação (a decidir,
  aceita, recusada, cancelada), quem decidiu e quando.
- **Dia sem expediente**: data e nome.
- **Regra de férias da pessoa**: data de início na empresa e dias por ano.
- **Lançamento de férias**: de quem, tipo (período tirado, falta descontada, ajuste de saldo), datas, quantidade
  de dias, motivo, autor e hora; para a falta descontada, o dia da falta.
- **Ligação pessoa ↔ ficha de artista**: uma por pessoa. É o que permite conferir a escala do evento.
- **Posição do evento**: a coordenada do endereço do evento, guardada na primeira consulta ao mapa e refeita
  quando o endereço muda.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

Os nomes das rotas fecham no plano; a regra de cada grupo é esta (Princípio XIII, linha por rota em `docs/01`
§4.3):

- **O ponto de cada um** (ver o próprio ponto e as próprias férias, bater, pedir ajuste, avisar e cancelar
  ausência): qualquer usuário logado **com jornada vigente**, sempre sobre os próprios dados, decidido pelo
  usuário da sessão e nunca por id vindo do cliente. Recurso de outra pessoa devolve 404.
- **O RH** (jornadas, local de trabalho, dias sem expediente, ponto da equipe, pendências, decisão de ausência e
  de ajuste, ligação com a ficha de artista, regra e lançamentos de férias): **Superadmin**, por uma função única
  chamada no início de cada view. O gate vestigial `has_permission("rh.view")` do painel de RH sai.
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
| 2 | Entrada dentro do raio da sede | marcação com hora do sistema, posição e distância | não |
| 3 | Entrada a 2 km | recusa; nenhuma marcação; tentativa guardada com a distância | **sim** |
| 4 | Batida sem posição, e com imprecisão maior que o raio | recusa nos dois; nenhuma marcação | **sim** |
| 5 | Almoço batido, de duas horas | o dia desconta o intervalo real | não |
| 6 | Almoço não batido | o dia desconta o intervalo previsto | não |
| 7 | Dois envios iguais seguidos | uma marcação só | não |
| 8 | Semana com atrasos de 4 e de 20 minutos | tolerância: só o de 20 pesa no saldo; o resumo da semana traz os sete dias, conta o atraso de hoje antes da saída e diz a que horas sair para zerar (segunda −10, terça −20, quarta no horário → 17h30) | não |
| 9 | Pessoa sem jornada tenta bater; pessoa com jornada tenta bater em dia fora dela | recusa nos dois, nada gravado | **sim** |
| 10 | Lista de pendências do RH | traz pedido de ajuste, dia sem batida, volta do almoço faltando; não traz dia normal; o dia mantido como falta sai da lista e segue com débito | não |
| 11 | Pedido de ajuste aceito | marcação de ajuste com quem pediu, quem aceitou e motivo; o pedido mostra a tentativa recusada do dia | não |
| 12 | Pedido de ajuste recusado | nenhuma marcação; a pessoa é avisada | não |
| 13 | Usuário comum abre o ponto de outra pessoa e as telas do RH | 403/404, nenhum dado | **sim** |
| 14 | Ausência de dia inteiro aceita | dia abonado, sem débito | não |
| 15 | Ausência recusada | dia segue com débito | não |
| 16 | Colega tenta abrir o atestado pelo endereço | 404 | **sim** |
| 17 | Entrada na sede, saída no evento em que está escalada; e o espelho (entrada no evento, saída na sede) | dia cumprido, saldo zero, horas "em evento" fora do saldo, nos dois | não |
| 18 | Vincular evento em que não está escalada | recusa, nada gravado | **sim** |
| 19 | Vincular evento cancelado | recusa, nada gravado | **sim** |
| 20 | Saída no evento a 3 km do endereço | recusa; tentativa guardada | **sim** |
| 21 | Evento com endereço que o mapa não acha | recusa com o motivo próprio | **sim** |
| 22 | Saída no evento duas horas e meia antes do término | recusa: evento não terminou | **sim** |
| 23 | Pedido de ajuste vinculado a evento, aceito | marcação de ajuste no evento; escala conferida também no ajuste | não |
| 24 | Início em 01/03/2024, 30 dias por ano, consulta em 25/11/2026 | 60 dias de direito; próximo direito em 01/03/2027 | não |
| 25 | Período de férias de 15 dias | saldo baixa 15; os dias saem das pendências de batida | não |
| 26 | Falta descontada das férias, e desfeita | saldo de férias −1 e dia fora do saldo de horas; desfazer devolve os dois | não |
| 27 | Ajuste de saldo com motivo | saldo reflete; motivo guardado | não |
| 28 | Período de férias que cruza outro | recusa | **sim** |
| 29 | Usuário comum tenta lançar férias, e ler as de outra pessoa | 403/404 | **sim** |
| 30 | "Ver como" ligado | a marcação é do usuário real | não |
| 31 | Limpeza | usuários, jornadas, marcações, tentativas, pedidos, ausências, férias e arquivos descartáveis apagados; vaga devolvida | — |

Conferência de tela: "Meu ponto" (com o bloqueio e o almoço), "Avisar ausência", "Pedir ajuste" e a batida no
evento em 390×844 (o uso real é o celular); equipe, ponto do mês, pendências e férias do RH em 390 px e no
computador. A permissão de localização do navegador se confere num celular de verdade antes de publicar: o
Browser pane não a reproduz.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Com o sistema aberto no celular, bater o ponto leva até 10 segundos e no máximo 2 toques.
- **SC-002**: Não existe marcação feita fora do raio do local esperado, a não ser a que o RH aceitou como ajuste,
  com autor e motivo.
- **SC-003**: No caso da Lucimara (jornada das 10h às 17h, evento das 16h às 19h, saída às 19h05 no evento), o
  espelho mostra dia cumprido, zero de hora extra e "2h05 em evento".
- **SC-004**: O almoço de duas horas batido pela pessoa aparece como duas horas no dia, sem ninguém corrigir.
- **SC-005**: O RH responde "quantos dias de férias a pessoa tem, e quais tirou" numa tela, sem planilha.
- **SC-006**: O RH fecha o mês de uma pessoa (marcações, ausências, pendências resolvidas) sem planilha paralela.
- **SC-007**: Nenhum papel além da própria pessoa e do RH consegue abrir um atestado.
- **SC-008**: Nenhuma tela do ponto tem rolagem lateral em 390 px.

## Fora de escopo

- Descontar falta ou atraso do salário, pagar hora extra, banco de horas com compensação formal.
- Pagamento de férias (terço, adiantamento), 13º, rescisão, holerite.
- A pessoa pedir férias pelo sistema; aviso de férias vencendo; redução automática do direito pela quantidade de
  faltas (candidatos a seguinte).
- Fechamento mensal com ciência da pessoa, e exportação do espelho para o contador (candidatos a seguinte).
- Lembrete no celular de "você ainda não bateu o ponto" (candidato a seguinte; o aviso da 332 já existe).
- Bater o ponto sem internet.
- Rastrear a pessoa ao longo do dia, foto no ato da batida, biometria.
- Ponto para quem não tem acesso ao sistema, e para artista que não é da equipe.
- Mais de um local fixo de trabalho; mais de um almoço por dia.
- Homologar o sistema como registrador de ponto por programa (Portaria 671/2021).
- Mudar escala, cachê ou pagamento de evento.

## Docs a atualizar

`docs/01` (§3 inventário das rotas, §4.3 gates, tabelas novas), `docs/02` (telas "Meu ponto" e RH), `docs/03`
(entrada no topo), nota de domínio do RH (`docs/regras-de-negocio/rh.md` depois do merge da 359; até lá, a seção de
RH do `docs/04`), `docs/00` §3 e §4 (o RH ganha núcleo e deixa o gate vestigial), `docs/05` (quita o `rh.view`
nunca semeado; abre as dívidas do registrador não homologado e do prazo de guarda). Decisões a virar nota em
`docs/decisoes/`: ligação pessoa ↔ ficha de artista; batida fora do local é bloqueada e o ajuste passa pelo RH;
gate do RH por função, sem `permissions`; férias em dias corridos, lançadas só pelo RH.

## Premissas

- A equipe bate o ponto pelo app interno, com o próprio acesso. Hoje 12 das 14 pessoas com salário têm acesso; quem
  não tem (uma pessoa só de pagamento) fica fora até ganhar acesso.
- Uma sede só. Raios iniciais de 300 m (sede) e 500 m (evento), ajustáveis pelo RH.
- Tolerância de 5 minutos por marcação e 10 por dia, a prática usual da CLT.
- Ensaio não é evento para o ponto: ensaio na sede é expediente comum.
- O endereço do evento é o da agenda.
- A data de início na empresa é informada pelo RH; o sistema sugere a do primeiro salário registrado.
- Dia sem expediente não consome férias. Recesso que deva consumir é lançado como férias, pessoa a pessoa.
- Os arquivos de atestado ficam no disco do backend, como os demais (decisão de 24/06/2026).
- Marcações, tentativas e atestados não têm expurgo automático nesta feature; o prazo de guarda fica registrado
  como dívida.

## Riscos que o código não resolve (para o dono)

O dono leu os quatro primeiros em 25/11/2026 e segue ciente. O quinto e o sexto nasceram das decisões dele no
mesmo dia.

- **Evento além da jornada, pago como cachê, fora da conta de hora extra.** É a regra da casa e a feature a
  registra assim. Para quem é registrado em carteira, a lei pode entender essas horas como extra mesmo com
  pagamento à parte. O sistema guarda as horas "em evento" separadas, e a informação existe qualquer que seja a
  leitura.
- **Não é um ponto eletrônico homologado.** O registro é controle interno. Ele não emite o comprovante nem o
  arquivo fiscal que a Portaria 671/2021 pede de um registrador por programa.
- **Localização prova menos do que parece.** O navegador não detecta posição falsificada no aparelho. A feature
  levanta a barra (posição, precisão, hora do sistema, bloqueio, ajuste só pelo RH), mas não é à prova de fraude.
- **Localização e atestado são dados pessoais**, e o atestado é dado de saúde. A feature coleta só no ato, avisa a
  pessoa e restringe o acesso.
- **Descontar falta das férias.** Para quem é registrado em carteira, a CLT proíbe descontar falta do período de
  férias (art. 130, §1º); o que ela prevê é reduzir o direito conforme a quantidade de faltas sem justificativa no
  ano. A feature deixa o RH descontar falta por falta, porque é o controle pedido, e guarda cada desconto com
  autor. Vale confirmar a regra com o contador antes de aplicar a quem é registrado.
- **O bloqueio transfere trabalho para o RH.** GPS ruim deixa de virar marcação com alerta e passa a virar pedido
  de ajuste. Nas primeiras semanas os pedidos devem ser frequentes; o raio é ajustável para calibrar.
