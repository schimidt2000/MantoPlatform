# Feature 376 — Ponto: batida fora do horário pede o motivo, e o celular lembra a hora de bater

**Branch**: `376-ponto-justificativa-lembretes` (da ponta da `363b-sabado-eventual`, que ainda não subiu;
as duas sobem juntas) · **Created**: 2026-12-07 · **Status**: Rascunho ·
**Migration**: `f376a1b2c3d4` (aditiva: quatro colunas e uma tabela) · **Nível**: 1 (feature) —
constituição, Princípio VI

**Input**: pedido do dono em 07/12/2026, primeiro dia do ponto, depois de ler o tutorial da equipe.

## O pedido, nas palavras do dono *(obrigatório)*

> "Não é que o cara pode decidir do nada marcar às 8 e sair 1 hora mais cedo de forma autônoma. Na
> realidade ele até pode fazer isso, só que exige uma justificativa. Tendo uma justificativa válida,
> tudo bem, aí ele escreve, beleza."
>
> "E o almoço, eu não sei se é uma boa bater sozinho com 1 hora, acho que tem que gerar um aviso,
> alguma coisa do tipo [...] alguma notificação no aplicativo, lembrando ela. Não sei se dá pra fazer
> push [...]. Talvez quando a primeira vez que você colocar, você libera a localização e notificação,
> e ele manda a notificação nos horários."

O que ele viu: o tutorial dizia "para fechar a semana em dia, saia hoje às 17:20" e "não bateu o
almoço? O sistema desconta sozinho a sua 1 hora". Lido assim, a pessoa escolhe o próprio horário sem
falar com ninguém, e o almoço é resolvido em silêncio pelo sistema. Ele quer as duas coisas à vista:
quem sai do horário escreve por quê, e quem esquece de bater é lembrado.

## Cenários e Verificação *(obrigatório)*

### História 1 — Batida fora do horário pede o motivo (Prioridade: P1)

A Vânia trabalha das 8h às 16h. Numa quinta ela precisa sair às 15h. Hoje ela toca em "Bater saída" e
a batida entra. Com a mudança, o sistema avisa que a saída está prevista para as 16:00 e pede o motivo;
ela escreve "Consulta do meu filho, combinei com o João" e a batida é registrada com esse texto. Sem
escrever, a batida não entra. Vale igual para entrar antes, entrar depois e sair depois do horário.
Diferença pequena (até o limite que o RH define) continua sem pergunta.

**Por que esta prioridade**: é a regra que o dono pediu primeiro, e muda o que acontece no ponto de
todos os dias.

**Verificação**: cenários 1 a 8 do `verify_376.py`.

**Cenários de aceite**:

1. **Dado** jornada das 9h às 17h e limite de 15 minutos, **Quando** a pessoa bate a saída às 16:00
   sem motivo, **Então** a batida é recusada com o código `justificativa_obrigatoria`, a resposta diz o
   horário previsto e a diferença, e nada é gravado (nem marcação, nem tentativa).
2. **Dado** a mesma situação, **Quando** ela bate a saída às 16:00 com o motivo escrito, **Então** a
   batida é registrada e o motivo fica guardado com ela.
3. **Dado** a mesma jornada, **Quando** ela bate a saída às 16:50 (10 minutos antes), **Então** a
   batida é registrada sem pedir motivo; um motivo enviado sem necessidade não é guardado.
4. **Dado** a mesma jornada, **Quando** ela bate a entrada às 8:00, a entrada às 9:40 ou a saída às
   17:40 sem motivo, **Então** cada uma é recusada pedindo o motivo.
5. **Dado** uma ausência de trecho aceita das 9h às 11h, **Quando** ela bate a entrada às 11:05,
   **Então** a batida é registrada sem pedir motivo (o previsto do dia já começa às 11h).
6. **Dado** qualquer horário, **Quando** ela bate a saída para o almoço ou a volta, **Então** nunca é
   pedido motivo.
7. **Dado** um evento do dia em que ela está na escala, **Quando** ela bate a saída no evento,
   **Então** não é pedido motivo (o evento tem a própria janela de horário).
8. **Dado** que ela está fora do local de trabalho e fora do horário, **Quando** bate a saída,
   **Então** a recusa é a do local (com a tentativa guardada), não a do motivo.

---

### História 2 — O RH lê o motivo (Prioridade: P1)

O João abre o RH e vê, nas pendências, "Vânia, quinta 10/12: saída às 15:00, 1h antes do previsto (16:00).
Motivo: Consulta do meu filho, combinei com o João." Ele toca em "Marcar como vista" e a pendência
some. Se o motivo não convencer, ele conversa com a pessoa ou usa o que o RH já tem (anular, ajustar).
No mês da Vânia, a batida segue mostrando o motivo. A Vânia também vê o que escreveu.

O RH define, na configuração do RH, até quantos minutos de diferença a batida entra sem motivo
(diferença maior que o limite pede; igual ao limite, não).

A pendência aparece a partir do dia seguinte ao da batida, como toda pendência de dia do RH; no mesmo
dia o motivo já está no mês da pessoa.

**Por que esta prioridade**: "justificativa válida" só existe se alguém lê. Sem esta história a
justificativa é um campo que ninguém abre.

**Verificação**: cenários 9 a 11 do `verify_376.py`.

**Cenários de aceite**:

1. **Dado** uma batida registrada com motivo, **Quando** o RH abre as pendências, **Então** ela aparece
   como batida a ver, com a pessoa, o dia, a batida, a diferença em minutos, o sentido (antes ou
   depois) e o texto do motivo.
2. **Dado** essa pendência, **Quando** o RH marca como vista, **Então** ela sai das pendências e o
   motivo continua visível no mês da pessoa.
3. **Dado** o limite em 15 minutos, **Quando** o RH muda para 5, **Então** uma batida 10 minutos fora
   do previsto passa a pedir motivo; batidas já registradas não mudam.
4. **Dado** alguém que não é do RH, **Quando** tenta mudar o limite ou ler o motivo de outra pessoa,
   **Então** é barrado.

---

### História 3 — O celular lembra a hora de bater (Prioridade: P2)

O Sergio ativou os lembretes no celular. Às 8:00, sem ter batido a entrada, chega a notificação "Hora
de bater o ponto. Sua entrada está prevista para as 08:00." Ao meio-dia, em expediente e sem ter batido
o almoço: "Vai almoçar? Bata a saída para o almoço antes de sair." Uma hora depois de bater a saída
para o almoço, sem a volta: "Voltou do almoço? Bata a volta do almoço." Às 16:00, ainda em expediente:
"Hora de bater a saída. Sua saída está prevista para as 16:00." Tocar na notificação abre "Meu ponto".
Quem já bateu não recebe o lembrete daquela batida.

**Por que esta prioridade**: é o que troca o desconto silencioso do almoço por um aviso, e o que evita
a batida esquecida, que hoje vira pedido de ajuste para o RH.

**Verificação**: cenários 12 a 16 do `verify_376.py`.

**Cenários de aceite**:

1. **Dado** lembretes ativados, jornada das 8h às 16h e nenhuma batida hoje, **Quando** dá 8:00,
   **Então** o aparelho recebe o lembrete da entrada, uma única vez.
2. **Dado** que a pessoa já bateu a entrada às 7:58, **Quando** dá 8:00, **Então** não há lembrete de
   entrada.
3. **Dado** a pessoa em expediente, com intervalo previsto e sem almoço batido, **Quando** dá o horário
   do lembrete do almoço (12:00 por padrão), **Então** ela recebe o lembrete do almoço.
4. **Dado** a saída para o almoço batida às 12:10 e intervalo de 60 minutos, **Quando** dá 13:10 sem a
   volta batida, **Então** ela recebe o lembrete da volta.
5. **Dado** a pessoa em expediente, **Quando** dá a hora da saída prevista, **Então** ela recebe o
   lembrete da saída; se está na escala de um evento naquele dia, não recebe (a saída é no evento).
6. **Dado** férias, dia sem expediente ou ausência aceita de dia inteiro, **Quando** chega qualquer
   horário, **Então** nenhum lembrete é mandado; em dia "Nem toda semana" não há lembrete de entrada.
7. **Dado** que o sistema ficou fora do ar das 7:55 às 8:10, **Quando** volta, **Então** o lembrete das
   8:00 ainda é mandado; se voltasse às 8:30, não seria (lembrete com mais de 20 minutos de atraso é
   descartado).
8. **Dado** dois processos do servidor rodando ao mesmo tempo, **Quando** os dois chegam ao mesmo
   lembrete, **Então** só um manda.

---

### História 4 — Ativar e desativar os lembretes no aparelho (Prioridade: P2)

Na primeira vez em "Meu ponto", depois de ler o aviso da localização e tocar em "Entendi", a Vânia vê
"Receba um lembrete na hora de bater o ponto" e o botão "Ativar lembretes". Ela toca, o celular
pergunta se permite notificações, ela permite, e a tela passa a dizer "Lembretes ativados neste
aparelho". Se tocar em "Agora não", a oferta vira uma linha discreta que continua ali. No iPhone, fora
da Tela de Início, a tela explica como adicionar em vez de mostrar um botão que não funciona. Para
parar, ela toca em "Desativar lembretes".

Quem atende as Conversas e já tem os avisos ativados no aparelho passa a receber os lembretes do ponto
sem novo passo, e pode desativar só os do ponto.

**Por que esta prioridade**: sem aparelho registrado nenhum lembrete chega, e hoje o registro só é
aceito de quem atende as Conversas; quem bate ponto é do Figurino.

**Verificação**: cenários 17 a 20 do `verify_376.py`; a permissão do navegador se confere em aparelho
de verdade (o Browser pane não entrega notificação).

**Cenários de aceite**:

1. **Dado** uma pessoa com jornada e sem papel de Conversas, **Quando** ativa os lembretes, **Então** o
   aparelho é registrado para ela.
2. **Dado** uma pessoa sem jornada e sem papel de Conversas, **Quando** tenta registrar um aparelho,
   **Então** é barrada.
3. **Dado** uma pessoa do Figurino com aparelho registrado, **Quando** chega uma mensagem de cliente
   nas Conversas, **Então** ela não recebe aviso de conversa (só o lembrete do ponto é dela).
4. **Dado** lembretes ativados, **Quando** a pessoa toca em "Desativar lembretes", **Então** nenhum
   lembrete do ponto é mandado a ela, e os outros avisos do aparelho, se houver, continuam.
5. **Dado** que o envio de notificações não está configurado no servidor, **Quando** a pessoa abre
   "Meu ponto", **Então** a oferta de lembretes não aparece.

---

### História 5 — O almoço não batido aparece no dia (Prioridade: P3)

A Lucimara esqueceu de bater o almoço na terça. No mês dela, a terça mostra "Almoço não batido: 1h
descontada.". O RH vê a mesma linha no mês da Lucimara. A conta do dia não muda: é a regra que já vale
(desconta o intervalo previsto de quem ficou mais de 4 horas), só que agora escrita na tela.

**Por que esta prioridade**: o dono estranhou o desconto feito "sozinho". O lembrete (História 3)
reduz os casos; esta história tira o silêncio dos que sobrarem.

**Verificação**: cenário 21 do `verify_376.py`.

**Cenários de aceite**:

1. **Dado** um dia fechado, com mais de 4 horas entre a entrada e a saída e sem almoço batido,
   **Quando** a pessoa ou o RH abre o mês, **Então** o dia informa os minutos descontados de almoço.
2. **Dado** um dia com saída para o almoço e volta batidas, **Quando** abre o mês, **Então** não há
   essa informação.

---

### Casos de borda

- **Motivo em branco ou só com espaços**: não vale como motivo; a batida segue recusada.
- **O tempo passa enquanto a pessoa escreve**: quem decide se o motivo é necessário é o servidor, na
  hora em que a batida chega. Pedido às 16:44 (16 minutos antes) e enviado às 16:46 com motivo: entra
  sem guardar o motivo, porque já está dentro do limite.
- **Toque duplo**: a batida repetida devolve a que já existe, com ou sem motivo no segundo envio.
- **Sem jornada no dia**: a recusa atual ("Este dia não está na sua jornada.") vem antes de qualquer
  pergunta de motivo.
- **Dia "Nem toda semana"**: quando a pessoa vai trabalhar, a batida segue a mesma regra do motivo,
  com o horário cadastrado para aquele dia.
- **Ajuste do RH e pedido de ajuste**: não pedem esta justificativa; já levam motivo próprio.
- **Batida já vista pelo RH por outro motivo** (evento cancelado): a marca de "vista" é uma só por
  batida; a batida justificada no evento não existe (História 1, cenário 7).
- **Aparelho que sumiu** (navegador desinstalado, permissão retirada): o registro é apagado no
  primeiro envio recusado, como já acontece nos avisos das Conversas.
- **Pessoa desativada ou sem acesso**: não recebe lembrete, mesmo com aparelho registrado.
- **Servidor reiniciando na hora do lembrete** (deploy): o lembrete sai quando o servidor volta, se
  não passou de 20 minutos. O lembrete já reservado cujo envio falhou não é reenviado.
- **Celular desligado ou sem rede na hora**: o serviço de avisos guarda o lembrete por 20 minutos; depois
  disso ele não chega (lembrete da entrada à tarde só atrapalha).
- **Sair do sistema**: o "Sair" remove o aparelho (regra da 332, que vale para todos os avisos). Ao
  entrar de novo, a oferta de lembretes volta.
- **Dia coberto** (férias, dia sem expediente, ausência aceita de dia inteiro): a batida não pede
  motivo; ela já vira batida a rever pelo motivo da cobertura.
- **Reenvio com motivo recusado por outra razão** (a pessoa saiu do raio enquanto escrevia): o pedido
  do motivo fecha e a recusa do local aparece como sempre; o texto escrito não é guardado.
- **Jornada sem intervalo** (intervalo zero): não há lembrete de almoço nem de volta.
- **Pessoa em almoço na hora da saída prevista**: não recebe o lembrete de saída (falta a volta).

## Requisitos *(obrigatório)*

### Requisitos funcionais

**Justificativa**

- **FR-001**: O sistema DEVE recusar a batida de entrada ou de saída feita na sede quando a diferença
  para o horário previsto do dia é maior que o limite configurado (igual ao limite não pede) e não há
  motivo escrito. A recusa diz o
  horário previsto, a diferença em minutos e o sentido (antes ou depois), e não grava marcação nem
  tentativa.
- **FR-002**: O sistema DEVE registrar a batida fora do horário quando o motivo vem escrito, guardando o
  texto junto da marcação. Motivo: obrigatório, até 500 caracteres, não pode ser só espaço. O tamanho só é conferido quando o
  motivo é exigido.
- **FR-003**: O horário previsto usado na comparação DEVE ser o da jornada do dia, já deslocado pela
  ausência de trecho aceita que encosta na entrada ou na saída (o mesmo previsto do cálculo do dia).
- **FR-004**: A regra DEVE valer nos quatro sentidos: entrada antes, entrada depois, saída antes, saída
  depois.
- **FR-005**: A regra NÃO se aplica à saída para o almoço, à volta do almoço, à batida vinculada a
  evento, ao pedido de ajuste, ao ajuste lançado pelo RH e à batida em dia coberto (férias, dia sem
  expediente, ausência aceita de dia inteiro).
- **FR-006**: A conferência do local continua vindo antes: fora do local, sem localização ou com
  localização imprecisa, a recusa é a que já existe.
- **FR-007**: O motivo enviado numa batida que não precisa dele NÃO é guardado.
- **FR-008**: O RH DEVE poder definir o limite, em minutos (de 5 a 120; padrão 15). A mudança vale para
  as batidas seguintes.
- **FR-009**: A batida registrada com motivo DEVE entrar nas pendências do RH como batida a ver, com a
  pessoa, o dia, o tipo, a hora, a diferença, o sentido e o texto, até o RH marcar como vista. Entra a
  partir do dia seguinte ao da batida (hoje nunca é pendência, regra da 363).
- **FR-010**: O motivo DEVE aparecer junto da batida no mês da pessoa: para o RH e para a própria
  pessoa. Ninguém mais lê.
- **FR-011**: Na tela, a pessoa DEVE ver o pedido do motivo logo depois do toque, com o horário
  previsto e a hora de agora, um campo de texto e o botão que registra a batida; cancelar não registra.

**Lembretes**

- **FR-012**: O sistema DEVE mandar, a quem tem lembretes ligados e aparelho registrado, no máximo um
  lembrete de cada tipo por dia:
  - **entrada**: na hora da entrada prevista, se não há nenhuma batida no dia;
  - **almoço**: no horário do lembrete do almoço, se a pessoa está em expediente, a jornada do dia tem
    intervalo, a saída para o almoço não foi batida e o horário do lembrete cai dentro do expediente
    previsto do dia;
  - **volta do almoço**: quando termina o intervalo previsto, contado da saída para o almoço batida, se
    a jornada do dia tem intervalo e a volta não foi batida;
  - **saída**: na hora da saída prevista, se a pessoa está em expediente.
- **FR-013**: O sistema NÃO manda lembrete em dia de férias, dia sem expediente ou ausência aceita de
  dia inteiro; não manda o de entrada em dia "Nem toda semana"; não manda o de saída quando a pessoa
  está na escala de um evento do dia.
- **FR-014**: O lembrete DEVE sair entre a hora devida e 20 minutos depois. Passado isso, é descartado.
  O serviço de avisos guarda o lembrete pelos mesmos 20 minutos, não pelas 24 horas dos avisos das
  Conversas.
- **FR-015**: O mesmo lembrete NUNCA sai duas vezes, mesmo com mais de um processo do servidor rodando.
- **FR-016**: O RH DEVE poder definir o horário do lembrete do almoço (padrão 12:00), um só para todos.
- **FR-017**: Tocar no lembrete DEVE abrir "Meu ponto".
- **FR-018**: O lembrete NÃO leva dado pessoal além do horário previsto da própria pessoa.
- **FR-019**: A falha no envio de um lembrete NUNCA impede uma batida nem derruba a rotina: o próximo
  minuto segue.
- **FR-020**: Sem o envio de notificações configurado no servidor, ou no ambiente local, nada é
  mandado (a trava que já existe para os avisos das Conversas vale aqui).

**Aparelho**

- **FR-021**: Quem tem jornada vigente DEVE poder registrar e remover o próprio aparelho, mesmo sem
  papel de Conversas.
- **FR-022**: O aviso de conversa continua indo só a quem atende as Conversas; o lembrete do ponto vai a
  quem tem jornada, está ativo e tem acesso.
- **FR-023**: A pessoa DEVE poder ligar e desligar os lembretes do ponto sem mexer nos outros avisos do
  aparelho. Nasce ligado: quem registra o aparelho recebe. Desligar grava só a preferência; o aparelho
  continua registrado.
- **FR-024**: "Meu ponto" DEVE oferecer "Ativar lembretes" depois do aviso da localização, com o pedido
  de permissão dentro do toque, e mostrar o estado do aparelho: ativado, desativado, bloqueado pelo
  navegador, iPhone fora da Tela de Início, ou navegador sem suporte. Sem envio configurado no
  servidor, a oferta não aparece. "Agora não" guarda a escolha no aparelho, sem prazo: a oferta some do
  cartão e fica, em "Meu ponto", uma linha discreta com "Ativar lembretes". A oferta aparece onde o
  cartão do ponto aparece (Início e "Meu ponto"); os estados sem ação só em "Meu ponto".

**Almoço**

- **FR-025**: O dia fechado em que o intervalo foi descontado sem almoço batido DEVE informar, à pessoa
  e ao RH, os minutos descontados. O cálculo do dia não muda.

### Entidades *(se houver dados)*

- **Marcação de ponto** (`ponto_marcacoes`): ganha o motivo da batida fora do horário (texto, opcional)
  — modelo em `app/models.py`, migration à mão.
- **Configuração do RH** (`site_settings`): ganha o limite da justificativa em minutos e o horário do
  lembrete do almoço. Vazio = o padrão do código (15 minutos; 12:00).
- **Pessoa** (`users`): ganha a preferência "lembretes do ponto" (ligada por padrão).
- **Lembrete enviado** (tabela nova): pessoa, dia (a data de São Paulo), tipo e hora do envio; um por pessoa, dia e
  tipo. É a trava contra o envio em dobro e o registro do que saiu.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- `POST /api/ponto/marcacoes` (alterado: aceita o motivo; recusa `justificativa_obrigatoria`) — logado
  com jornada vigente, sempre sobre si (Princípio XIII).
- `PUT /api/ponto/lembretes` (novo) — logado com jornada vigente, sempre sobre si.
- `GET /api/ponto/meu` (alterado: preferência de lembretes, motivo nas próprias batidas, almoço
  descontado) — logado com jornada vigente.
- `GET /api/push/chave`, `POST /api/push/aparelhos`, `DELETE /api/push/aparelhos` (alterados) —
  COMERCIAL, SUPERADMIN **ou** quem tem jornada vigente.
- `PUT /api/rh/regras-do-ponto` (novo: limite da justificativa e horário do lembrete do almoço) —
  SUPERADMIN.
- `GET /api/rh/dashboard`, `GET /api/rh/pendencias`, `GET /api/rh/pessoas/<id>/ponto` (alterados: as regras
  do ponto, a pendência da batida justificada, o motivo e o almoço descontado) — SUPERADMIN.

Linhas na tabela de `docs/01` §4.3.

## Verificação (`verify_376.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/376-ponto-justificativa-lembretes/verify_376.py`, contra o espelho `manto_363b`
(`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; relógio do RH trocado
(`app/rh/relogio.py`); envio de notificação dublado (nenhuma chamada a serviço de fora); limpeza no
`finally`. Pessoas descartáveis com e-mail `__v376_*`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Função pura: diferença e sentido nos quatro casos, no limite e um minuto além | FR-001, FR-004, FR-008 | não |
| 2 | Saída 60 min antes, sem motivo | 409 `justificativa_obrigatoria`, com previsto, diferença e sentido; nenhuma marcação e nenhuma tentativa no banco | **sim** |
| 3 | A mesma saída com motivo | 201; `justificativa` gravada | não |
| 4 | Saída 10 min antes, com motivo enviado (inclusive um de 501 caracteres) | 201; `justificativa` nula (FR-007) | não |
| 5 | Motivo só com espaços; motivo com 501 caracteres (batida fora do limite) | 409 e 400 | **sim** |
| 6 | Ausência de trecho aceita desloca o previsto | entrada no fim do trecho entra sem motivo (FR-003) | não |
| 7 | Almoço fora de qualquer horário | 201 sem motivo (FR-005) | não |
| 8 | Fora do local e fora do horário | 409 `fora_do_local` e tentativa gravada (FR-006) | **sim** |
| 9 | Pendências do RH, com o relógio no dia seguinte | a batida do cenário 3 aparece como batida a ver, motivo `fora_do_horario`, com texto, diferença e sentido; marcada como vista, some (FR-009) | não |
| 10 | Mês da pessoa | o motivo vem na marcação, para o RH e para a própria pessoa (FR-010) | não |
| 11 | Limite configurável | RH muda para 5 e a batida 10 min fora passa a pedir; valor 3 ou 200 é recusado; quem não é RH leva 403 | **sim** (403 e 400) |
| 12 | Função pura dos lembretes | tabela de casos: os quatro tipos, já batido, coberturas, dia eventual, intervalo zero (sem almoço e sem volta), almoço fora do expediente previsto, em almoço na hora da saída (FR-012, FR-013) | não |
| 13 | Janela de 20 minutos | devido às 8:00: sai às 8:00 e às 8:19, não sai às 7:59 nem às 8:21 (FR-014) | não |
| 14 | Ciclo com relógio trocado | com o push parado, zero reservas; destravado, um envio dublado por lembrete devido, com o prazo de 20 minutos, e a linha em `ponto_lembretes`; quem está na escala de um evento não recebe o de saída | não |
| 15 | Segundo ciclo no mesmo minuto e inserção em dobro | zero envios; a restrição única segura (FR-015) | **sim** (a segunda inserção) |
| 16 | Horário do almoço configurável | RH muda para 11:30 e o lembrete passa a ser devido às 11:30; hora inválida é recusada | **sim** (400) |
| 17 | Registro do aparelho por quem tem jornada e não é das Conversas | 201 (FR-021) | não |
| 18 | Registro do aparelho e `PUT /api/ponto/lembretes` por quem não tem jornada nem papel de Conversas | 403 | **sim** |
| 19 | Entrega por público | lembrete do ponto chega ao aparelho do Figurino; aviso de conversa endereçado a essa pessoa não é entregue (FR-022) | não |
| 20 | Desligar os lembretes | `PUT /api/ponto/lembretes` com `ligado: false`; o ciclo não manda mais; religar volta a mandar (FR-023) | não |
| 21 | Almoço descontado à vista | dia sem almoço batido e com mais de 4 h traz os minutos descontados; com almoço batido, zero (FR-025) | não |
| 22 | Limpeza | pessoas `__v376_*`, marcações, tentativas, lembretes, aparelhos e ausências apagados; `site_settings` restaurado | — |

Regressão: `verify_363.py` (31) e `verify_363b.py` (12) seguem verdes, e o `verify_332.py` dos avisos
das Conversas.

Conferência de tela (toca UI): "Meu ponto" a 390 px (pedido do motivo depois do toque; oferta e
estados dos lembretes; "Almoço não batido" no mês), RH → pendências (batida a ver com o motivo), RH →
pessoa → mês, RH → configuração (as duas regras). A notificação em si e a permissão do navegador só se
conferem em aparelho de verdade.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Nenhuma batida de entrada ou saída feita pela pessoa na sede, em dia sem cobertura, com
  diferença acima do limite existe sem motivo escrito, a partir da publicação.
- **SC-002**: O RH lê o motivo de uma batida fora do horário em até dois toques a partir da tela do RH.
- **SC-003**: Quem ativou os lembretes recebe o da entrada em até 2 minutos da hora prevista, com o
  servidor no ar.
- **SC-004**: Nenhuma pessoa recebe o mesmo lembrete duas vezes no dia.
- **SC-005**: A pessoa ativa os lembretes em no máximo dois toques (o botão e a permissão do celular).
- **SC-006**: Batida dentro do limite continua levando um toque só, como hoje.
- **SC-007**: Todo dia com almoço descontado sem batida diz isso na tela de quem trabalhou.

## Fora de escopo

- Aprovar ou recusar a justificativa: não vira fluxo de decisão. O RH lê e marca como vista.
- Tornar obrigatória a batida do almoço; mudar a regra do desconto; mudar o cálculo do saldo.
- Lembrete por e-mail ou WhatsApp; lembrete para o RH; repetir o lembrete; escolher tipo por tipo.
- Horário de almoço por pessoa ou por dia da jornada.
- Manter a pessoa conectada no celular (o login continua como está).
- Calendário de feriados de 2027 (combinado para o ano que vem).
- Notificar o RH no celular a cada batida justificada.

## Docs a atualizar

`docs/01` (§4.3 RBAC, schema das quatro mudanças, endpoints), `docs/02` (Meu ponto, RH, configuração
do RH), `docs/03` (entrada no topo), `docs/regras-de-negocio/rh.md` (justificativa, lembretes, almoço à
vista), `docs/decisoes/` (lembretes por thread com trava no banco; o aparelho deixa de ser só das
Conversas), `docs/05` (o que ficar em aberto). `docs/tutoriais/ponto/` (tutorial e PDF).

Lidos antes desta spec: `docs/regras-de-negocio/rh.md` · decisões do ponto (dia eventual, fora do local
bloqueia, semana começa do zero) · `specs/332-crm-avisos-no-celular` pelo código (`app/push/`).

## Premissas

Escolhas feitas onde o pedido não disse; o dono confirma ou troca:

- **Limite de 15 minutos** para pedir o motivo, configurável pelo RH. Fica acima da compensação de 10
  minutos combinada em 30/11 ("sai 10 min antes um dia, 10 depois no outro") e abaixo do caso que ele
  citou (1 hora).
- **A justificativa vale nos quatro sentidos**, inclusive atraso e saída depois do horário: ele disse
  que não quer hora extra em excesso nem carga horária não cumprida.
- **O RH lê e marca como vista**; não há "aceitar" ou "recusar" justificativa.
- **O desconto automático do almoço continua** para quem esquecer, agora à vista no dia.
- **Lembrete do almoço num horário único** (12:00), configurável pelo RH: a jornada não guarda a hora
  do almoço de cada um.
- **Quatro lembretes**: entrada, almoço, volta do almoço e saída. Um de cada por dia, sem repetição.
- **Lembretes ligados por padrão** para quem registra o aparelho; a pessoa desliga em "Meu ponto".
- **Dia com evento na escala não tem lembrete de saída**, porque a saída é batida no evento.
- O envio de notificações em produção depende das chaves que a feature 332 já usa; se não estiverem
  preenchidas, os lembretes ficam desligados e a tela não os oferece.
