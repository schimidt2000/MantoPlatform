# Feature 374 — Hora extra no dia do evento: quanto cada pessoa ganha e quanto cobrar do cliente

**Branch**: `374-calculadora-hora-extra` (da `main`) · **Created**: 2026-12-06 · **Status**: Em implementação ·
**Migration**: uma, aditiva (registro da hora extra aplicada) · **Nível**: 1 (feature) — constituição,
Princípio VI

**Input**: pedido do dono: "Calculadora de hora extra no evento: no dia do evento o cliente pede mais
tempo; a tela calcula, em blocos de 30 minutos, quanto cada pessoa escalada ganha a mais e quanto cobrar
do cliente. O Casting vê só os cachês; a Comercial vê também o valor do cliente. 'Aplicar' lança o
acréscimo na venda, sobe o cachê de cada vaga, estende o horário de término e guarda a conta."

## O pedido, nas palavras do dono *(obrigatório)*

Em 06/12/2026 um show vendido por 2 horas virou 4 horas a pedido do cliente, já no local. Pela tabela,
a diferença entre 2h e 4h dava R$ 50 a mais para cada artista e R$ 740 a mais para o cliente.

> "Não faz sentido o cliente contratar 2 horas, chegar no dia do evento, decidir para 4 horas e cobrar
> só essa diferença, porque fica muito pouco. Os artistas não vão aceitar ficar só por R$ 50 a mais, e é
> muito cômodo para o cliente. Preciso chegar numa razão onde de fato haja um aumento real para os
> artistas e, baseado nisso, um valor para o cliente que não seja tão pequeno, que a gente precisa ter
> lucro nessa operação."

> "A primeira coisa que é feita, quando o cliente quer contratar hora extra, é passado para o Casting, e o
> Casting tem que passar o valor para as pessoas. Então tem que ter algum botão de calculadora de horas
> extras no evento, que já mostra quanto seria o valor para cada pessoa. E esse valor está atrelado ao
> que seria cobrado do cliente. Tudo isso é interligado."

Decisões do dono na mesma conversa:

- **Regra do artista**: valor fixo por hora extra, por função — R$ 100 no show e R$ 80 no receptivo
  para o ator; as outras funções na mesma proporção. É a conta que o Casting já fazia à mão (cachê de 4
  horas da tabela ÷ 4). A regra proporcional ao contrato foi descartada ("ficaria muito mais caro, seria
  difícil fechar alguma vez").
- **Regra do cliente**: a hora extra das funções vendidas, vezes 1,5 (decisão de 07/12). A primeira
  versão usava o markup do contrato, deu R$ 4.860 no caso de 06/12, e o dono achou alto para a cliente.
- **Vaga combinada abaixo da tabela** (decisão de 07/12): a pessoa recebe pelo cachê que foi combinado
  com ela, e o cliente paga pela função que comprou. A diferença fica com a Manto, como já acontece na
  venda quando o Casting fecha abaixo do limite de cachê.
- **Quando vale**: só para pedido feito no dia do evento. Antes disso, mudar a duração segue a tabela
  (feature 373, "Alterar o que foi vendido").
- **Fração**: blocos de 30 minutos.
- **Quem vê o quê**: o Casting vê só os cachês.

O sintoma que diz se a feature resolveu: no evento de 06/12 ninguém sabia quanto passar ao elenco nem
quanto cobrar, cada um fez uma conta, e a venda ficou sem a hora extra lançada.

### A conta, no evento de 06/12 (2h → 4h, sem dados pessoais)

Composição vendida: 6 personagens de show, 1 apresentador cantor, 1 coordenador, técnico de som.

| Função | Cachê de 4h na tabela | Hora extra (÷ 4, arredondado) | 2h a mais |
|---|---|---|---|
| Personagem de show (×6) | R$ 400 | R$ 100 | R$ 200 cada |
| Cantor de show | R$ 550 | R$ 140 | R$ 280 |
| Coordenador de show | R$ 400 | R$ 100 | R$ 200 |
| Técnico de som | R$ 850 | R$ 220 | R$ 440 |

- Cachês a mais: R$ 1.200 + R$ 280 + R$ 200 + R$ 440 = **R$ 2.120**.
- Cliente: R$ 2.120 × 1,5 = **R$ 3.180**. Ficam R$ 1.060 para a Manto, antes da comissão. (Com todos
  combinados no valor da tabela, a hora extra das funções e a das pessoas são o mesmo número.)
- Pela tabela seriam R$ 450 de cachês e R$ 740 para o cliente. Pelo markup da venda (primeira versão
  desta spec) seriam R$ 4.860, que o dono achou alto.

### Dois casos reais, para calibrar o valor do cliente

Lidos em 06/12 no CRM e no sistema (sem dados pessoais).

| Caso | O que foi pedido | Cobrado do cliente | Pago a mais ao elenco | Como foi a conta |
|---|---|---|---|---|
| Receptivo de 4h, 4 artistas + coordenador (29/11) | 1h a mais; só 2 artistas e o coordenador puderam ficar | R$ 1.472,50 cobrados antes de confirmar o elenco; metade devolvida, ficou **R$ 736,25** | R$ 90 por artista e R$ 100 ao coordenador = **R$ 280** | Cliente: venda ÷ 4 horas ÷ metade do elenco ("pagamento proporcional"). Elenco: cachê combinado ÷ 4, arredondado |
| Show de 2h, 8 artistas + técnico (06/12) | 2h a mais, elenco inteiro | **R$ 2.800**, combinado por telefone, com termo de aceite | ainda não lançado no sistema | não registrada |

O que os dois casos mostram:

- **A ordem importa.** Em 29/11 a cliente pagou antes de o elenco confirmar e metade do valor teve de
  ser devolvida. O fluxo desta spec põe o Casting antes da cobrança.
- **O proporcional só fecha em contrato longo.** Em 4 horas, uma hora a mais custou 25% da venda. Em
  2 horas o mesmo critério dobraria o evento, e o que se cobrou foi um terço da venda.
- **O valor do cliente pelo markup da venda ficou acima do praticado**: R$ 4.860 contra R$ 2.800 no
  caso de 06/12. Por isso o dono fechou o multiplicador em 1,5 (07/12), que dá R$ 3.180 no mesmo
  caso.
- **Função especial paga como ator**: em 29/11 a tabela da função dava R$ 500 em 4 horas, e as pessoas
  estavam combinadas a R$ 350, cachê de ator. O dono decidiu (07/12): a pessoa recebe pela linha de
  ator (R$ 80 por hora; o Casting pagou R$ 90) e o cliente paga pela função vendida (R$ 130 × 1,5 =
  R$ 195 por hora). Naquele caso a regra daria R$ 250 ao elenco e R$ 525 ao cliente (pagou-se R$ 280
  e cobrou-se R$ 736,25).

## Esclarecimentos

### Sessão de 2026-12-07

- P: Qual multiplicador leva dos cachês ao valor do cliente? → R: 1,5 (dono). FR-011.
- P: Vaga de função cara combinada a cachê menor: qual valor vale? → R: opção C (dono) — a pessoa
  pelo cachê combinado, o cliente pela função vendida. FR-005a.
- P: Quem aplica? → R: só Comercial e Superadmin; o Casting calcula e combina (dono, 06/12). FR-021.
- P: A feature 368 (cachê alterado depois do banco) entrou em produção em 07/12. A hora extra ainda
  recusa pessoa com cachê no banco ou pago? → R: não recusa mais. A premissa da spec já dizia que a
  regra seria revista quando a 368 entrasse: a aplicação segue, a situação da vaga continua a mesma, e
  a mudança vai para a Planilha de Pagamentos e para o sino dos Superadmins até o "Conferido", como
  qualquer cachê alterado depois do banco. FR-019a. (Decisão minha, pela regra que o dono fechou na
  368.)
- P: O Maquiador e as outras vagas de apoio entram na conta? → R: Maquiador não (cobra por maquiagem,
  não por hora, como na régua de eventos acima de 4h). Vaga de apoio que não é coordenador nem técnico
  de som também fica fora, na lista "Fora da conta", com o motivo. (Decisão minha.)
- P: Evento sem orçamento ligado: de onde sai a função? → R: do nome da vaga — coordenador pela linha
  de coordenador, técnico de som pela linha do técnico, personagem pela linha de ator. (Decisão minha;
  refina a FR-009.)
- P: O adicional de "show customizado" entra na hora extra? → R: não; como o noturno e o fora de São
  Paulo, é adicional fixo. A faixa de data especial (Natal) entra, porque é a tabela daquele dia.

## Cenários e Verificação *(obrigatório)*

### História 1 — O Casting descobre na hora quanto passar a cada pessoa (Prioridade: P1)

No dia do evento o cliente pede mais tempo. Quem está no Casting abre o evento no celular, toca em
"Calcular hora extra", escolhe quanto tempo a mais (30 min, 1h, 1h30…) e vê a lista de quem está
escalado, com a função e o valor a mais de cada pessoa, e o total de cachês. Marca quem fica (por padrão
todos) e copia a lista para mandar no WhatsApp. Não vê o valor do cliente.

**Por que esta prioridade**: é o primeiro passo do fluxo real e o que hoje é feito de cabeça. Sem um
número único, cada pessoa do Casting passa um valor diferente.

**Verificação**: cenários 1, 2, 3 e 10 do `verify_374.py` — a conta por vaga bate com a regra, o bloco
de 30 minutos vale metade da hora, e a resposta dada ao Casting não traz nenhum valor de venda.

**Cenários de aceite**:

1. **Dado** um show no dia de hoje com personagens, cantor, coordenador e técnico escalados, **Quando**
   o Casting calcula 2 horas a mais, **Então** vê R$ 200 por personagem, R$ 280 para o cantor, R$ 200
   para o coordenador, R$ 440 para o técnico e o total de R$ 2.120.
2. **Dado** o mesmo evento, **Quando** escolhe 30 minutos, **Então** cada valor é a metade do valor de
   uma hora (R$ 50 por personagem).
3. **Dado** um receptivo, **Quando** calcula 1 hora, **Então** o ator sai por R$ 80.
4. **Dado** que uma pessoa não vai ficar, **Quando** o Casting desmarca essa pessoa, **Então** ela sai
   da lista de quem recebe, o total cai e o valor do cliente (que o Casting não vê) cai junto.
5. **Dado** qualquer cálculo, **Quando** o Casting olha a tela ou a resposta do sistema, **Então** não
   existe ali valor de venda, markup nem margem.
6. **Dado** que o elenco topou, **Quando** o Casting toca em "Elenco confirmado", **Então** a conta
   fica guardada com quem fica, a Comercial é avisada com o valor a cobrar, e nada muda ainda na
   venda, nos cachês nem no horário.

---

### História 2 — A Comercial vê, na mesma conta, quanto cobrar do cliente (Prioridade: P1)

A Comercial abre a mesma calculadora e vê tudo o que o Casting vê, mais o valor a cobrar do cliente, com
a conta aberta: hora extra das funções vendidas × markup da hora extra (1,5) = valor do cliente, e o
total de cachês ao lado. Copia uma mensagem pronta para mandar ao cliente.

**Por que esta prioridade**: o valor do cliente tem de sair do mesmo número que foi passado ao elenco,
senão a operação volta a não fechar.

**Verificação**: cenários 4, 5 e 6 — valor do cliente pela regra, o mesmo multiplicador em qualquer
venda, e mudança do valor do cliente quando alguém é desmarcado.

**Cenários de aceite**:

1. **Dado** o show do exemplo, **Quando** a Comercial calcula 2 horas a mais, **Então** vê R$ 3.180
   para o cliente, com a linha "Hora extra das funções: R$ 2.120 × 1,5 = R$ 3.180" e o total de
   cachês (R$ 2.120).
2. **Dado** um evento vendido por 1 hora e outro vendido por 4 horas, **Quando** calcula, **Então** o
   multiplicador é 1,5 nos dois; o markup da venda não entra na hora extra.
3. **Dado** a conta pronta, **Quando** toca em "Copiar mensagem para o cliente", **Então** leva um texto
   curto com o tempo a mais e o valor, sem cachê de ninguém.
4. **Dado** um receptivo com vaga de personagem especial em que a pessoa foi combinada a cachê de ator,
   **Quando** calcula 1 hora, **Então** a pessoa aparece com R$ 80 e a vaga entra no valor do cliente
   por R$ 130 × 1,5 = R$ 195; a Comercial vê os dois valores, o Casting só os R$ 80.

---

### História 3 — "Aplicar" atualiza a venda, os cachês e o horário de uma vez (Prioridade: P1)

O Casting calcula, combina com o elenco e marca "Elenco confirmado". Quando a cliente confirma, a
Comercial (ou o Superadmin) abre a conta que o Casting deixou, confere o resumo e toca em "Aplicar hora
extra". O evento passa a ter: o acréscimo "Hora extra" na venda, o cachê de cada pessoa que ficou somado
do valor dela, o horário de término estendido e o registro da conta. O Casting não aplica.

**Por que esta prioridade**: é o que impede o evento de ficar com valor desatualizado, que foi a queixa
original do dono.

**Verificação**: cenários 7, 8, 9, 11 e 12 — os quatro efeitos gravados juntos (conferidos por conexão
separada), nada gravado se uma parte falha, aviso ao outro lado, e a recusa para quem não pode.

**Cenários de aceite**:

1. **Dado** a conta do exemplo, **Quando** é aplicada, **Então** o valor da venda sobe R$ 3.180 e ganha
   a linha de acréscimo "Hora extra" nesse valor, cada personagem que ficou passa de R$ 350 para R$ 550
   de cachê, o término vai de 14h para 16h e o histórico do evento ganha a frase da hora extra.
2. **Dado** que o Casting marcou "Elenco confirmado", **Quando** a Comercial abre os avisos, **Então**
   encontra "Hora extra no evento …: elenco confirmado, valor a cobrar da cliente R$ …", com link para
   a conta pronta.
3. **Dado** que a Comercial aplicou, **Quando** o Casting abre os avisos, **Então** encontra a hora
   extra aplicada com o valor de cada pessoa, sem o valor do cliente.
3a. **Dado** que a cliente desistiu, **Quando** a Comercial descarta a conta pronta, **Então** nada muda
   no evento e o Casting é avisado de que a hora extra não vai acontecer.
3b. **Dado** alguém do Casting, **Quando** tenta aplicar, **Então** o sistema recusa.
4. **Dado** que o evento mudou desde que a tela abriu (alguém foi escalado, o horário mudou), **Quando**
   se tenta aplicar, **Então** o sistema recusa, mostra a conta refeita e pede nova confirmação.
5. **Dado** uma hora extra já aplicada, **Quando** o cliente pede mais 30 minutos, **Então** uma segunda
   aplicação soma sobre a primeira e fica como registro separado.

---

### História 4 — A conta fica guardada e pode ser desfeita (Prioridade: P2)

Cada hora extra aplicada fica na aba Comercial e no histórico do evento: quem aplicou, quando, quanto
tempo, quanto para cada pessoa, quanto para o cliente e com qual markup. Se foi lançada por engano, a
Comercial ou o Superadmin desfaz enquanto nenhum cachê daquela hora extra foi pago.

**Por que esta prioridade**: o evento de 06/12 mostrou que, sem a conta guardada, ninguém reconstitui
depois de onde saiu um valor. Desfazer evita três correções manuais em lugares diferentes.

**Verificação**: cenários 13 e 14.

**Cenários de aceite**:

1. **Dado** uma hora extra aplicada, **Quando** a Comercial abre a aba Comercial, **Então** vê a conta
   inteira, e o Casting, no histórico, vê só a parte dos cachês.
2. **Dado** uma hora extra sem cachê pago, **Quando** é desfeita, **Então** o acréscimo sai da venda, os
   cachês voltam, o término volta e o registro fica marcado como desfeito (não é apagado).
3. **Dado** que um cachê daquela hora extra já foi pago, **Quando** se tenta desfazer, **Então** o
   sistema recusa e diz o motivo.

---

### História 5 — O valor da hora extra se ajusta nas Configurações de Preços (Prioridade: P2)

O Superadmin encontra em Configurações de Preços o bloco "Hora extra no dia do evento": a regra em uma
frase, o ajuste do cachê (padrão 1,0), o markup da hora extra (padrão 1,5) e uma prévia com as funções
mais comuns (ator de receptivo R$ 80, ator de show R$ 100, cantor de show R$ 140, coordenador,
técnico) e o valor do cliente para cada uma. Mudar o ajuste para 1,25 leva o ator de show a R$ 130 e o
valor do cliente acompanha sozinho. Mudar o markup para 2,0 mexe só no valor do cliente.

**Por que esta prioridade**: o dono fechou R$ 100 e R$ 80 para começar e quer poder subir depois de
testar em alguns eventos, sem pedir mudança no sistema.

**Verificação**: cenário 15.

**Cenários de aceite**:

1. **Dado** o ajuste em 1,0, **Quando** o Superadmin abre o bloco, **Então** a prévia mostra R$ 80 e
   R$ 100.
2. **Dado** o ajuste ou o markup alterado, **Quando** alguém calcula uma hora extra depois, **Então** a
   conta usa o valor novo; horas extras já aplicadas não mudam.

---

### Casos de borda

- **Antes do dia do evento**: a ação aparece, mas explica que antes do dia a mudança de duração segue
  a tabela e não calcula nada.
- **Depois do dia do evento**: a hora extra pode ser lançada depois (o caso de 06/12 seria lançado à
  tarde ou no dia seguinte). O horário de término registrado é o que de fato aconteceu.
- **Vaga sem ninguém escalado**: não recebe e não entra no valor do cliente; aparece na lista como
  "sem pessoa escalada".
- **Vaga sem cachê** (equipe da casa lançada só como presença): não recebe hora extra e não entra no
  valor do cliente.
- **Vaga sem referência de tabela** (entrou à mão, o evento não tem orçamento ligado): usa o valor de
  ator do tipo do evento (show ou receptivo) e a tela marca "valor padrão de ator".
- **Evento sem orçamento ligado**: a conta do cliente não depende do orçamento (o multiplicador é o
  mesmo para toda venda); as vagas seguem a regra da vaga sem referência de tabela.
- **Evento cancelado**: sem ação, como em toda a agenda.
- **Evento de grupo (vários dias), EducaManto, produto de tabela e coral**: fora desta entrega; a ação
  não aparece.
- **Cachê a mais passa do limite da vaga**: o limite sobe junto, pelo mesmo valor; a hora extra nunca
  esbarra no limite de cachê.
- **Cachê da vaga já pago ou no banco**: a hora extra é aplicada mesmo assim. A situação da vaga
  continua a mesma e a mudança segue o caminho de todo cachê alterado depois do banco (feature 368):
  aviso aos Superadmins e marca na Planilha de Pagamentos até o "Conferido". O resumo de confirmação
  diz quem já está no banco ou pago.
- **Maquiador e outras vagas de apoio**: o Maquiador não recebe hora extra (cobra por maquiagem, não
  por hora). Vaga de apoio que não é coordenador nem técnico de som também fica fora. As duas aparecem
  em "Fora da conta", com o motivo.
- **O horário já foi mudado na agenda do Google** antes de alguém abrir a calculadora: o resumo mostra
  o término atual e deixa escolher "O horário já está certo", para não estender duas vezes.
- **A agenda do Google não aceita a mudança de horário**: a hora extra fica aplicada, a tela avisa que
  o horário não foi para o Google e pede para conferir a agenda.
- **Dois aplicando ao mesmo tempo**: o segundo recebe a recusa do cenário de aceite 4 da História 3.
- **Tempo máximo**: até 4 horas por aplicação (8 blocos).

## Requisitos *(obrigatório)*

### Requisitos funcionais

**A ação no evento**

- **FR-001**: O evento vendido, não cancelado, de show ou receptivo, com pelo menos uma pessoa
  escalada, DEVE mostrar a ação "Calcular hora extra" para Casting, Comercial, Financeiro e Superadmin.
- **FR-002**: A ação só DEVE calcular a partir do dia do evento. Antes, DEVE explicar em uma frase que
  a mudança de duração antes do dia segue a tabela.
- **FR-003**: A tela DEVE nascer para o celular (390 px de largura), sem rolagem lateral, com o
  seletor de tempo e a lista de pessoas na primeira dobra.

**A conta do elenco**

- **FR-004**: O tempo a mais DEVE ser escolhido em blocos de 30 minutos, de 30 minutos a 4 horas.
- **FR-005**: A hora extra de uma função DEVE ser o cachê de 4 horas dessa função na tabela de preços
  (sem adicional noturno nem adicional de fora de São Paulo) dividido por 4, vezes o ajuste das
  Configurações de Preços, arredondado para cima de R$ 10 em R$ 10.
- **FR-005a**: Cada vaga DEVE ter dois valores (decisão do dono, 07/12). O **valor da função
  vendida** é a hora extra da função da vaga, e é dele que sai o valor do cliente. O **valor da
  pessoa** é igual ao da função quando o cachê combinado é o da tabela da função para a duração
  vendida, ou maior. Quando o cachê combinado é menor, o valor da pessoa é a hora extra da linha de
  ator do tipo do evento (show ou receptivo), nunca acima do valor da função.
- **FR-006**: O bloco de 30 minutos DEVE valer metade da hora extra da vaga.
- **FR-007**: A lista DEVE trazer cada vaga com pessoa escalada e cachê: nome, função de referência,
  valor da hora extra da pessoa, valor a mais pelo tempo escolhido. Vaga vazia e vaga sem cachê
  aparecem à parte, sem valor. Para quem vê o valor do cliente, a vaga em que o valor da função
  vendida é diferente do valor da pessoa mostra os dois.
- **FR-008**: Quem calcula DEVE poder desmarcar quem não vai ficar; a conta refaz sem essa pessoa.
- **FR-009**: Vaga de personagem sem referência de tabela DEVE usar o valor de ator do tipo do evento,
  para a pessoa e para o cliente, e ser marcada como tal na tela. Sem orçamento ligado, coordenador e
  técnico de som usam a linha deles na tabela, pelo nome da vaga.
- **FR-009a**: Maquiador e vaga de apoio que não é coordenador nem técnico de som NÃO entram na conta
  e aparecem em "Fora da conta", com o motivo.
- **FR-010**: A tela DEVE oferecer "Copiar para o WhatsApp" com a lista de nomes e valores a mais, sem
  nenhum valor de venda.

**A conta do cliente**

- **FR-011**: O valor a cobrar do cliente DEVE ser a soma, nas vagas das pessoas marcadas (elenco,
  coordenação e técnico), do valor da função vendida pelo tempo escolhido, vezes o markup da hora
  extra, arredondado para o real de cima. O markup da hora extra é 1,5 (decisão do dono, 07/12) e fica
  nas Configurações de Preços. O valor do cliente não muda conforme o cachê combinado com cada pessoa.
- **FR-012**: O markup da hora extra DEVE ser um só para toda venda: não depende do markup do
  orçamento, do tipo do evento nem da duração vendida.
- **FR-013**: A hora extra NÃO recebe desconto de pagamento à vista nem adicional noturno.
- **FR-013a**: Em evento vendido com nota fiscal, o valor do cliente DEVE levar o imposto da nota pela
  mesma conta que a calculadora de orçamento usa, e a tela mostra essa linha.
- **FR-014**: A Comercial DEVE ver a conta aberta (total pela função vendida, o markup, o valor do
  cliente e o total de cachês a mais; com nota fiscal, a linha do imposto) e poder copiar uma
  mensagem para o cliente com o tempo a mais e o valor.
- **FR-015**: Nada é gravado antes de "Aplicar hora extra"; a tela recalcula a cada mudança.

**Aplicar**

- **FR-016**: "Aplicar hora extra" DEVE pedir confirmação com o resumo: tempo, pessoas e valores,
  horário de término novo e, para quem pode ver, o valor do cliente.
- **FR-017**: A aplicação DEVE gravar tudo junto ou nada: o valor da venda e o valor cheio subindo pelo
  valor do cliente, a linha de acréscimo "Hora extra" nesse valor, o cachê de cada pessoa marcada somado
  do valor dela, o limite de cachê dessas vagas subindo pelo mesmo valor, o horário de término
  estendido e o registro da conta. No sistema o acréscimo é só uma linha de informação: quem faz a
  venda, a cobrança e a comissão enxergarem a hora extra é o valor da venda.
- **FR-018**: O horário de término novo DEVE ir também para a agenda do Google, pelo caminho que a
  edição de horário do evento já usa, e o resumo DEVE permitir "O horário já está certo" para não
  mexer no horário. A mudança de cachê avisa a pessoa pelo caminho que já existe (e-mail e portal do
  artista); a mudança de horário NÃO gera outro aviso ao elenco, que está no evento.
- **FR-019**: Com a venda maior, o que já acompanha a venda DEVE acompanhar a hora extra pelas regras
  de hoje: o valor a receber, a comissão do vendedor ainda não paga (sobre a venda inteira, menos BV) e
  o BV em % a pagar. O resumo depois de aplicar DEVE listar o que não acompanha sozinho: comissão já
  paga, nota já emitida e contrato já assinado.
- **FR-019a**: Pessoa marcada com cachê no banco ou pago NÃO bloqueia a aplicação: a situação da vaga
  fica como está, a mudança é registrada como cachê alterado depois do banco (feature 368) e o resumo
  de confirmação e a resposta dizem quem são.
- **FR-020**: Se o evento mudou desde que a tela abriu, "Aplicar" DEVE recusar, mostrar a conta
  refeita e pedir nova confirmação.
- **FR-021**: Só Comercial e Superadmin DEVEM poder tocar em "Aplicar hora extra", depois de a cliente
  confirmar. O Casting calcula e combina com o elenco, e não aplica (decisão do dono, 06/12).
- **FR-021a**: O Casting DEVE poder marcar "Elenco confirmado": a conta fica guardada com o tempo e
  quem fica, na situação "aguardando a cliente", sem mudar venda, cachê nem horário. A Comercial abre
  essa conta pronta para aplicar ou descartar. Enquanto houver uma conta aguardando, a calculadora do
  evento abre nela.
- **FR-021b**: A Comercial e o Superadmin DEVEM poder calcular e aplicar sem a conta do Casting,
  marcando eles mesmos quem fica.
- **FR-022**: "Elenco confirmado" DEVE avisar a Comercial com o evento e o valor a cobrar. "Aplicar"
  e "Descartar" DEVEM avisar o Casting, sem o valor do cliente.
- **FR-023**: Uma segunda hora extra no mesmo evento DEVE somar sobre a primeira e ficar como registro
  separado.

**Guardar e desfazer**

- **FR-024**: Cada hora extra aplicada DEVE guardar: evento, quem aplicou, quando, tempo, término antes
  e depois, uma linha por pessoa (função de referência, valor da hora da função vendida, valor da hora
  da pessoa, valor a mais, cachê antes e depois), total de cachês, total pela função vendida, markup da hora extra usado, ajuste usado, valor do cliente e o acréscimo
  criado.
- **FR-025**: A aba Comercial DEVE mostrar as horas extras do evento, da mais nova para a mais antiga,
  com a conta inteira. O histórico do evento DEVE ganhar uma frase por aplicação.
- **FR-026**: Comercial e Superadmin DEVEM poder desfazer uma hora extra enquanto nenhuma vaga dela
  está no banco ou paga: o valor da venda e o valor cheio descem, a linha de acréscimo sai, os cachês e os limites
  voltam, o término volta (se foi a hora extra que o mudou) e o registro fica marcado como desfeito,
  com quem e quando.
- **FR-027**: Desfazer DEVE ser recusado, com o motivo, quando alguma vaga daquela hora extra está no
  banco ou paga, quando a linha de acréscimo "Hora extra" daquele valor já não existe ou quando o cachê
  ou a pessoa de alguma vaga da lista já não é o que a hora extra deixou. Com duas horas extras no
  evento, desfaz-se primeiro a mais nova.

**Configuração**

- **FR-028**: As Configurações de Preços DEVEM ter o bloco "Hora extra no dia do evento" com a regra
  escrita, o ajuste do cachê (padrão 1,0; de 0,5 a 3,0), o markup da hora extra (padrão 1,5; de 1,0 a
  3,0) e a prévia dos valores das funções mais comuns, com o cachê e o valor do cliente de cada uma.
- **FR-029**: Só o Superadmin altera o ajuste e o markup. A mudança vale para os cálculos seguintes;
  horas extras já aplicadas não são recalculadas.

**Quem vê o quê**

- **FR-030**: O Casting DEVE ver só a parte dos cachês, na tela, na resposta do sistema, no aviso e no
  histórico. O valor do cliente, o valor da função vendida, o markup e a margem só chegam a Comercial, Financeiro e Superadmin.
- **FR-031**: O "Ver como" segue a regra da agenda: a tela mostra o que o papel assumido veria.

### Entidades *(se houver dados)*

- **Hora extra do evento**: uma aplicação de hora extra num evento. Guarda evento, quem aplicou,
  quando, minutos, término antes e depois, total de cachês, markup, ajuste, valor do cliente, o
  acréscimo que criou e a situação (aguardando a cliente, aplicada, descartada ou desfeita, com quem
  e quando em cada passo) — modelo em
  `app/models.py`, migration à mão.
- **Linha da hora extra**: uma por pessoa que ficou. Guarda a vaga, a pessoa, a função de referência,
  o valor da hora da função vendida, o valor da hora da pessoa, o valor a mais e o cachê antes e
  depois.
- **Ajuste da hora extra**: um número nas Configurações de Preços (padrão 1,0), que mexe no cachê.
- **Markup da hora extra**: um número nas Configurações de Preços (padrão 1,5), que leva do total
  pela função vendida ao valor do cliente.
- **Acréscimo "Hora extra"**: o tipo de acréscimo de evento que já existe. A aplicação cria a linha e
  a liga ao registro; a linha informa, e o valor da venda é que carrega o dinheiro.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- Calcular a hora extra do evento (leitura) — papéis: Casting, Comercial, Financeiro, Superadmin. Para
  o Casting a resposta não traz valor de cliente, markup nem margem (Princípio XIII: o corte é na
  resposta, não só na tela).
- Marcar "Elenco confirmado" (guardar a conta para a Comercial) — papéis: Casting, Superadmin.
- Aplicar ou descartar a hora extra — papéis: Comercial, Superadmin. O Casting recebe 403. O Financeiro
  consulta e não aplica, porque hoje ele não altera o valor da venda.
- Desfazer a hora extra — papéis: Comercial, Superadmin.
- Listar as horas extras do evento — os mesmos papéis do cálculo, com o mesmo corte para o Casting.
- Alterar o ajuste e o markup da hora extra nas Configurações de Preços — Superadmin, pelo caminho que
  as Configurações já usam.
- Cada endpoint novo ganha linha na tabela de `docs/01` §4.3.

## Verificação (`verify_374.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/374-calculadora-hora-extra/verify_374.py`, contra um espelho local da produção
(`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`). Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; limpeza no `finally`. Nenhuma vaga
semeada com personagem inventado: o verify assume vagas que já existem.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Show, 2h a mais, elenco do exemplo | R$ 200 por personagem, R$ 280 cantor, R$ 200 coordenador, R$ 440 técnico; total R$ 2.120 | não |
| 2 | Mesmo evento, 30 minutos | cada valor é metade da hora | não |
| 3 | Receptivo, 1 hora | ator R$ 80 | não |
| 4 | Comercial calcula o exemplo | cliente R$ 3.180 (R$ 2.120 × 1,5), com a conta aberta | não |
| 5 | Venda de 1 hora e venda de 4 horas | multiplicador 1,5 nas duas; o markup da venda não entra | não |
| 6 | Uma pessoa desmarcada | o total de cachês cai pelo valor dela e o valor do cliente pela função da vaga × 1,5 | não |
| 6a | Receptivo, 1 hora, vaga de função especial com cachê combinado abaixo da tabela | pessoa R$ 80 (linha de ator); a vaga entra no cliente por R$ 130 × 1,5 = R$ 195; outra pessoa combinada no valor da tabela recebe os R$ 130 | não |
| 7 | Aplicar | venda e valor cheio maiores, linha "Hora extra", cachês, limites, término e registro gravados (conexão separada); comissão não paga recalculada | não |
| 7a | Aplicar com pessoa de cachê no banco marcada | aplica; a vaga continua No banco; nasce a alteração pendente da 368; a resposta traz o aviso | não |
| 7b | Aplicar com "O horário já está certo" | tudo gravado, término intocado | não |
| 8 | Aplicar com falha no meio | nada fica gravado | não |
| 9 | Casting marca "Elenco confirmado"; Comercial aplica a conta pronta | conta guardada sem mexer no evento; aviso à Comercial com o valor a cobrar; ao aplicar, aviso ao Casting sem valor de cliente | não |
| 9a | Casting tenta aplicar | 403, nada gravado | **sim** |
| 9b | Comercial descarta a conta pronta | evento intocado; Casting avisado | não |
| 10 | Casting pede o cálculo | resposta sem valor de cliente, valor da função vendida, markup ou margem | **sim** (a chave não pode existir) |
| 11 | Papel sem permissão (Figurino) calcula ou aplica | 403 | **sim** |
| 12 | Antes do dia do evento; evento cancelado; evento de grupo | recusa com a mensagem certa, nada gravado | **sim** |
| 13 | Segunda hora extra | soma sobre a primeira; dois registros | não |
| 14 | Desfazer com as vagas A pagar; desfazer com vaga no banco; desfazer a mais antiga de duas | o primeiro volta tudo e marca desfeito; os outros dois são recusados | os dois últimos, **sim** |
| 15 | Ajuste 1,25 | ator de show R$ 130; hora extra já aplicada não muda | não |
| 15a | Markup da hora extra 2,0 | cliente do exemplo R$ 4.240, cachês iguais; hora extra já aplicada não muda | não |
| 15b | Papel que não é Superadmin altera o ajuste ou o markup | 403, configuração intocada | **sim** |
| 16 | Evento mudou entre abrir e aplicar | recusa e conta refeita | **sim** |
| 17 | Vaga vazia, vaga sem cachê, Maquiador, vaga de personagem sem referência | fora da conta as três primeiras, com o motivo; a quarta com valor de ator | não |
| 18 | Limpeza | registros descartáveis apagados, evento e vagas de volta ao estado inicial | — |

Conferência de tela: evento → "Calcular hora extra" em viewport de 390 px como Casting (sem valor do
cliente) e como Comercial (com a conta); resumo de confirmação; aba Comercial com o registro;
Configurações de Preços com o bloco novo.

## Critérios de sucesso *(obrigatório)*

- **SC-001**: No dia do evento, quem está no Casting chega ao valor de cada pessoa em menos de 30
  segundos, pelo celular, sem fazer conta.
- **SC-002**: O valor passado ao elenco e o valor cobrado do cliente saem sempre da mesma conta: em
  100% das horas extras aplicadas os dois estão no mesmo registro.
- **SC-003**: Depois de aplicar, nenhum evento fica com a venda, os cachês ou o horário desatualizados:
  os três mudam juntos ou nenhum muda.
- **SC-004**: Qualquer pessoa da Comercial consegue dizer, semanas depois, de onde saiu o valor da
  hora extra de um evento, só abrindo o evento.
- **SC-005**: No evento de 06/12, a conta dá R$ 200 a mais por personagem, no lugar de R$ 50, e
  R$ 3.180 para o cliente, no lugar de R$ 740 pela tabela (cobrou-se R$ 2.800, por telefone).
- **SC-006**: O Casting nunca vê valor de venda por este caminho.

## Fora de escopo

- Mudança de duração pedida antes do dia do evento (feature 373).
- Personagem a mais no dia do evento (feature 373).
- Evento de grupo, EducaManto, produto de tabela (Visita Mágica) e coral.
- Cobrança automática do cliente (link de pagamento, parcela): a Comercial cobra e insere o
  comprovante como já faz.
- Ajuste de comissão já paga e de nota já emitida (Entrega 3 do plano "Alterar o que foi vendido").
- Valor de hora extra diferente por função fora da regra (÷ 4): se a regra não servir para uma função,
  vira pedido novo.
- Aceite da pessoa escalada pelo portal: o Casting combina por WhatsApp, como hoje.

## Docs a atualizar

`docs/01` (§4.3 RBAC, contrato dos endpoints novos, tabela nova), `docs/02` (evento → hora extra;
Configurações de Preços), `docs/03` (entrada no topo), `docs/regras-de-negocio/agenda-e-eventos.md`
(a regra da hora extra no dia e a fronteira com a alteração pela tabela), nota em `docs/decisoes/` para a
regra (cachê de 4h ÷ 4 × ajuste; cliente = hora extra das funções vendidas × 1,5; pessoa combinada
abaixo da tabela recebe pela linha de ator; por que não a tabela, o proporcional nem o markup da
venda), `docs/05` se sobrar dívida.

Lidos antes desta spec: `docs/regras-de-negocio/agenda-e-eventos.md` (invariantes 10 e 11: limite de
cachê e orçamento em evento vendido; acréscimos e BV) · `docs/regras-de-negocio/financeiro.md` (base da
comissão; comissão paga nunca é reescrita; receita do DRE) · `docs/regras-de-negocio/demais-dominios.md`
(ordem da conta do orçamento) · `specs/373-alterar-evento-fechado/spec.md` na branch da 373 (fronteira
entre as duas features) · `specs/356-cache-nao-se-perde/spec.md` (dívida 238: salvar cachê devolve a
vaga paga para "A pagar").

## Premissas

- **Arredondamento**: o dono fechou R$ 80 no receptivo, e a conta do Casting dava R$ 75. A regra
  "arredonda para cima de R$ 10 em R$ 10" dá os R$ 80 e deixa o bloco de 30 minutos redondo (R$ 40).
- **Outras funções**: seguem a mesma regra, sem tabela própria. Cantor de show R$ 140, coordenador de
  receptivo R$ 90, técnico de som R$ 220, personagem com maquiagem pela linha dele na tabela.
- **Um ajuste único**, não um valor por função: é o que permite "subir se o CEO achar pouco" mexendo em
  um número só.
- **Adicional noturno e maquiagem**: a conta que o Casting usava somava "extra maquiagem + extra
  noturno". Nesta spec a maquiagem já vem na linha da tabela e o noturno não entra na hora extra.
- **Sem desconto à vista** na hora extra.
- **Hora extra pode ser lançada depois do evento**, sem prazo, enquanto o evento não for cancelado.
- **O elenco não recebe e-mail** de mudança de horário por causa da hora extra; recebe o aviso de
  cachê alterado, como em qualquer mudança de cachê.
- **Comissão**: a hora extra entra na venda e comissiona normal, pela taxa do evento.
- **Financeiro** consulta a conta e não aplica: hoje ele não altera o valor da venda.
- **Cachê já pago ou no banco** não bloqueia mais: a feature 368 entrou em produção em 07/12 e a hora
  extra usa o caminho dela (ver Esclarecimentos).
- **Duração na agenda**: a hora extra estende o término, então a agenda passa a mostrar a duração
  nova. Quem re-aplicar o orçamento ou trocar o tipo do evento depois recalcula venda e limites pela
  duração nova, pela tabela, por cima da hora extra — dívida registrada no `docs/05`.
- **"Elenco confirmado"** (FR-021a) é leitura minha do fluxo que o dono descreveu ("o Casting calcula
  e passa aos artistas; quando a cliente confirmar, Comercial ou Superadmin confirmam"): sem a conta
  guardada, a Comercial teria de marcar de novo quem fica.
- **Técnico de som** entra no mesmo 1,5 do elenco (é também o multiplicador que o orçamento já usa
  para o técnico).
- **Markup da hora extra editável**: o dono respondeu "1,5". Deixar o número nas Configurações de
  Preços, ao lado do ajuste, é leitura minha, para ele poder mudar depois de testar em alguns eventos
  sem pedir mudança no sistema.
- **"Abaixo da tabela" vira linha de ator**: o dono decidiu que a pessoa recebe "pelo cachê
  combinado" e o cliente paga pela função. Traduzir "pelo cachê combinado" como a linha de ator do
  tipo do evento é leitura minha, a partir do caso de 29/11 (especial combinado a cachê de ator). Uma
  pessoa combinada entre a linha de ator e a da função (um cantor fechado um pouco abaixo da tabela)
  também cai na linha de ator.
- **Receptivo pequeno**: com 1,5, uma hora a mais de dois artistas e um coordenador de receptivo sai
  por R$ 375 para o cliente (R$ 250 de cachês). É o piso da regra; se parecer pouco, o markup sobe nas
  Configurações.
