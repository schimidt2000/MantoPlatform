# 363b — Dia da jornada que não é de toda semana (o sábado da Lucimara e do Ruan)

**Branch**: `363b-sabado-eventual` · **Created**: 2026-12-01 · **Status**: pronta na branch, sem merge (`verify_363b.py` 12/12; regressão `verify_363.py` 31/31) ·
**Migration**: nenhuma (`rh_jornadas.dias_json` é texto JSON; o dia ganha a chave opcional `eventual`)

> Nível 2, ajuste do ponto (363). Um domínio, sem migration.

## O pedido

O dono, em 01/12/2026, ao passar os horários da equipe para o cadastro: "Lucimara das 9 as 17h de
segunda a sexta e 2 sabados por mes das 8 as 16. Mesma coisa para o Ruan". A jornada da 363 é por dia
da semana, e a batida em dia fora dela é recusada ("Este dia não está na sua jornada."). Com isso só
havia duas saídas ruins: deixar o sábado fora (ninguém bate no sábado trabalhado) ou pôr o sábado na
jornada (todo sábado de folga vira falta e pendência do RH). Perguntado, ele escolheu ajustar o
sistema.

No mesmo cadastro apareceu um defeito da 363: a jornada dele foi salva com início em 07/12, e a lista
da equipe seguiu dizendo "Sem jornada cadastrada" para as quatro pessoas, porque só olhava a jornada
que vale hoje.

## O que muda

- **Dia que não é de toda semana.** No formulário da jornada, cada dia marcado ganha a caixa "Nem
  toda semana". O dia fica gravado com `"eventual": true` no `dias_json`.
  - A batida é aceita nesse dia, como em qualquer dia da jornada.
  - **Sem batida, o dia é folga**: não é falta, não vira pendência do RH, e o previsto do dia é zero
    (na semana, no mês e na projeção de hoje).
  - **Com batida, vale o previsto do dia** (entrada, saída e intervalo cadastrados): saldo, tolerância
    e almoço como nos outros dias. Entrada sem saída continua sendo dia incompleto, com pendência.
  - A carga semanal mostrada soma só os dias fixos. O resumo diz as duas coisas:
    "seg a sex, 9h às 17h; sáb em algumas semanas, 8h às 16h".
  - Na tela "Meu ponto", no dia eventual ainda sem batida, a pessoa vê o botão de entrada e a frase
    "Hoje não é dia fixo da sua jornada. Bata o ponto só se for trabalhar.". Na lista do RH esse dia
    aparece como "Sem jornada hoje", não como "Ainda não bateu a entrada".
- **Jornada que começa depois aparece na lista da equipe**: "seg a sex, 8h às 16h, a partir de
  07/12/2026" no lugar de "Sem jornada cadastrada". O "hoje" da pessoa segue vazio até a data.
- **Campos de hora legíveis no celular**: no formulário da jornada, entrada e saída ficam em duas
  colunas no celular (três do `sm` para cima). Com três colunas a 375 px o campo cortava os minutos
  ("10:0"); visto na conferência de tela desta correção.

O sistema não confere quantos sábados a pessoa trabalhou no mês: quem conta os "2 por mês" é o RH, no
ponto do mês.

## Verificação

`verify_363b.py` contra o espelho `manto_363b` (dump de 30/11), reaproveitando a semente e os dublês
do `verify_363.py` (relógio e mapa trocados): salvar a jornada com o sábado eventual (resumo, carga,
banco por conexão separada); `eventual` que não é verdadeiro ou falso → `400` (deve falhar); sábado
eventual passado sem batida é folga e não entra nas pendências, enquanto a sexta sem batida segue
falta; bater entrada e saída no sábado eventual fecha o dia com o previsto; sair antes vira débito;
hoje sábado eventual sem batida mostra a entrada e não cobra horas; entrada sem saída fica pendente;
sábado fora da jornada segue recusado com `409` (deve falhar); usuário comum não salva jornada, `403`
(deve falhar); a lista da equipe mostra a jornada que começa depois; o cálculo puro. Antes do código:
7 FALHA pelo motivo certo (o sábado sem batida saía como falta de 7 horas, com pendência). Depois:
12/12, e a regressão `verify_363.py` 31/31 no mesmo espelho. Telas a 375 px, com usuário descartável e
o relógio do RH num sábado: "Meu ponto" (frase do dia eventual, semana sem cobrar o sábado), o
formulário da jornada (caixa, frase de ajuda, carga sem o sábado, horas inteiras) e a lista da equipe
("a partir de", "Sem jornada hoje"); sem rolagem lateral e sem erro no console.

## Fora de escopo

Escala de sábados por data (dizer de antemão quais sábados cada um trabalha), conferência dos "2 por
mês", aviso de sábado trabalhado a mais. Turnos diferentes no mesmo dia da semana.
