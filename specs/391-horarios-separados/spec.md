# Feature 391 — Horários separados na calculadora de orçamento

**Branch**: `391-horarios-separados` (da `main`, `a0a91452`) · **Created**: 2026-12-18 · **Status**: Em implementação
· **Migration**: nenhuma · **Nível**: 1 (o dono chamou de feature; toca orçamento e agenda) — constituição, Princípio VI

## O pedido

Dono, 18/12/2026: o cliente contrata, por exemplo, 1 hora de Grinch (17h às 18h) e depois 1 hora de Papai Noel
(18h às 19h). Cada personagem trabalha 1 hora, mas o coordenador fica as 2 horas. A maquiagem é uma por personagem
(o Grinch com implante é a especial). A calculadora não tem como montar esse orçamento.

## O que os eventos reais mostram (produção, consulta de leitura em 18/12/2026)

- **#1596, 17/12, coordenação do Matheus.** Rainha de Bolas das 16h15 às 17h15; Carinho, Fofura e Malabares Gold
  das 17h45 às 18h45. O orçamento (#3098) vendeu tudo pela coluna de 1 hora (venda de R$ 5.550, cheio R$ 5.938,10).
  A agenda mostra 16h15 às 17h15: a segunda entrada não aparece. O coordenador ficou 2h30 com limite de 1 hora
  (R$ 300 com o noturno). A maquiagem saiu certa (4 especiais, limite R$ 1.200): ela não depende de hora.
- **#1534 + #1535, 05/12.** A comercial partiu o evento em dois, com dois coordenadores (R$ 525 e R$ 340).
- **#1307, 24/10.** Baloeiros das 15h às 21h e personagens das 16h30 às 19h, sem orçamento: tudo à mão.
- **#1588, 11/12.** Noelete e Pinheiro recebem e voltam com o Noel; vendido 2h para todos (serve).

A causa: a calculadora tem **uma duração só** para o evento inteiro. É ela que decide o cachê de cada personagem, o
markup (2,6 em 1h, 2,5 em 2h, 2,45 em 3h, 2,4 em 4h), o limite de cada vaga na criação do evento e o horário da
agenda. Hoje quem vende escolhe entre deixar o coordenador sem a hora a mais ou cobrar do cliente horas de
personagem que não foram contratadas.

## Decisões do dono (18/12/2026)

- **D1 — Markup.** Cada personagem leva o markup das horas dele; o coordenador, o das horas do período inteiro.
- **D2 — Hora quebrada.** Conta a hora cheia de cima: 1h30 é 2h; 2h30 é 3h. Vale para o turno e para o período.
- **D3 — Um valor só.** No modo "Horários separados" a proposta sai com um valor, sem a tabela de 1h a 4h.
- **D4 — Agenda.** Um evento só, cobrindo o período inteiro; os turnos vão na descrição.
- **D5 — Noturno** (depois da entrega): "Se um tiver turno noturno, melhor cobrar já o adicional por todos. Aí
  depois o casting vê se paga ou se fica como sobra." Algum turno às 19h ou depois = noturno de todos, na venda e no
  limite das vagas.

## Como funciona

### Na calculadora

- Uma chave **"Horários separados"** no card Equipe. Ligada, aparecem os **turnos**: cada turno tem início e fim
  (hora:minuto). Nascem dois turnos; dá para acrescentar e tirar (mínimo dois).
- Cada personagem avulso ganha o campo **Turno**. Turnos podem se sobrepor (baloeiros das 15h às 21h e turma das
  16h30 às 19h).
- **Período** = do menor início ao maior fim. A tela mostra: "Coordenador: 16h15 às 18h45 · cobra 3h".
- O campo "Horário" do evento some (o início é o do primeiro turno); a caixa "Cliente não informou o horário" e a
  escolha de durações (1h a 4h, "Outra", "Horas × Entradas") também somem. O "Personalizado" fica indisponível
  nesse modo.

### A conta (o servidor decide; a tela só mostra)

- **Personagem**: cachê da tabela nas horas do turno dele (D2), × markup dessas horas (D1).
- **Coordenador da fórmula** e **técnico de som**: horas do período (D2); o coordenador × markup do período (D1).
  O técnico segue com o markup de serviço de sempre.
- Produtos de tabela (Visita Mágica), coral, maquiador, brinde, noturno, transporte, BGE, acréscimos, nota e
  desconto: **iguais a hoje** — nenhum deles depende da duração. A maquiagem continua contada por quantidade.
- **Noturno**: se algum turno começa às 19h ou depois, a cliente paga o adicional de todos (elenco e coordenação)
  e o limite de cada vaga leva o adicional; o Casting decide se repassa ou se fica de sobra (D5, dono, 18/12).
- O resultado é **um valor só** (D3): o mesmo número nas quatro colunas gravadas (`total_1h` … `total_4h`), com
  `valor_unico` ligado e o rótulo "Horários separados · 16h15 às 18h45".

### Na proposta (texto e PDF)

- Cada personagem sai com o horário do turno ("• Rainha de Bolas — 16h15 às 17h15").
- O investimento sai em um bloco: "⏱️ *Horários separados (16h15 às 18h45)*" com o VALOR TOTAL; PIX em uma linha.
- "• Horário" mostra o período ("16h15 às 18h45").

### No Novo evento (D4)

- Com o orçamento escolhido, o evento nasce com início e fim do período, a duração do período e a descrição
  começando pelos turnos (só nos campos que a pessoa não mexeu, como hoje).
- O limite de cada vaga sai das horas que ela trabalha: personagem pelas horas do turno, coordenador e técnico
  pelas do período. Qualquer duração escolhida na tela dá o mesmo preço (as quatro colunas são iguais).
- O "perfil vendido" da vaga (que o Casting lê) leva o horário do turno: "Ator cara-limpa · com maquiagem ·
  16h15 às 17h15".

## Requisitos

- **R1** O payload de `/api/orcamento/calcular` aceita `turnos: [{inicio, fim}]` e `performers[].turno` (índice).
  Sem `turnos` (ou com menos de dois), a conta é **byte a byte a de hoje**.
- **R2** Validação (envelope `json_error`, campo `turnos`): horário em `HH:MM`; fim depois do início no mesmo dia;
  turno até 4h; período até 4h; todo personagem avulso num turno existente; "Personalizado" com turnos é recusado.
- **R3** A conta segue D1 e D2; produto, coral e demais parcelas como hoje.
- **R4** `valor_unico` ligado, quatro colunas iguais, rótulo do valor no quote (`rotulo_valor_unico`), lido pela
  calculadora, pelo resultado salvo e pelo PDF.
- **R5** `turnos` e o período vão ao snapshot; reabrir o orçamento salvo traz os turnos de volta.
- **R6** O limite das vagas (`_compute_performer_caches`) segue as horas de cada pessoa, nas quatro chaves; a nota
  do limite diz o turno.
- **R7** O pré-preenchimento do Novo evento traz início, fim, duração e o texto dos turnos.
- **R8** Duração acima de 4h num evento de orçamento com turnos não tem preço sugerido (a venda é digitada).

## Premissas

- **P1** ~~Noturno pelo início do primeiro turno~~ — resolvida pelo dono em 18/12 (D5): um turno noturno dá o
  noturno a todos, na venda e no limite.
- **P2** Período de até 4h (a tabela de cachês vai até 4h). Acima disso, o modo recusa e a comercial usa a régua de
  sempre.
- **P3** Turno que atravessa a meia-noite fica fora (raro; recusado com mensagem).
- **P4** O técnico de som fica o período inteiro, como o coordenador.

## Verificação

- `verify_391.py` contra o `manto_local`:
  - sem turnos, o quote é idêntico ao de antes para um conjunto de orçamentos reais (paridade);
  - o caso #1596 (4 atores com maquiagem especial, turnos 16h15–17h15 e 17h45–18h45): personagens a 1h × 2,6,
    coordenador a 3h × 2,45, quatro colunas iguais, `valor_unico`;
  - Grinch + Papai Noel (17h–18h e 18h–19h): coordenador a 2h;
  - hora quebrada (1h30 → 2h) e sobreposição;
  - recusas de R2 (DEVE falhar → 400);
  - limites das vagas pela função do teto e o pré-preenchimento (início, fim, duração, descrição).
- `npm run typecheck`; `ruff check` nos arquivos tocados; a calculadora aberta no Browser pane.

## Fora de escopo

- Horário próprio de cada pessoa no convite e no Portal do Artista (a descrição do evento leva os turnos).
- Turnos no EducaManto e na loja virtual.
- Produtos de tabela por turno (o produto já é preço por visita).
- Mudar os orçamentos e eventos já vendidos (#1596 segue como foi).
