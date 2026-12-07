---
data: 2026-12-01
situacao: vigente
feature: "363b"
dominio: outro
---

# Dia que não é de toda semana é uma marca no dia da jornada, não uma escala por data

## Contexto

Ao passar os horários da equipe para o cadastro, em 01/12/2026, o dono escreveu: "Lucimara das 9 as 17h
de segunda a sexta e 2 sabados por mes das 8 as 16. Mesma coisa para o Ruan". A jornada da 363 é por
dia da semana, e a batida em dia fora dela é recusada. Sábado fora da jornada: ninguém bate no sábado
trabalhado. Sábado dentro da jornada: os dois ou três sábados de folga de cada mês viram falta e
pendência do RH. Perguntado, ele escolheu ajustar o sistema.

## Decisão

- O dia da jornada ganha a chave opcional `"eventual": true` no `dias_json` (na tela, "Nem toda
  semana"). Sem a chave, o dia é fixo, como na 363. Não há migration nem tabela nova.
- No dia eventual a batida é aceita. **Sem batida o dia é folga** em qualquer tempo (passado, hoje,
  futuro): não é falta, não é pendência e não tem previsto. **Com batida vale o previsto do dia**, com
  saldo, tolerância e almoço como nos outros.
- O dia eventual fica fora da carga semanal. O sistema não confere quantos dias eventuais a pessoa
  trabalhou: quem conta os "2 por mês" é o RH, no ponto do mês.

## Alternativas descartadas

- **Sábado fixo na jornada, com os sábados de folga cadastrados como dia sem expediente** — o dia sem
  expediente vale para a equipe inteira; só funciona se todos folgam nos mesmos sábados, e alguém tem
  de manter o calendário todo mês.
- **Deixar o sábado fora do ponto** — o sábado trabalhado não ficaria registrado.
- **Escala por data** (o RH diz de antemão quais sábados cada pessoa trabalha) — é o único desenho que
  acusa o sábado combinado e não trabalhado, mas pede tabela nova, tela de escala e manutenção mensal.
  O pedido não diz que os sábados são conhecidos de antemão. Fica como saída da dívida 271.

## Consequências

- Sábado combinado e não trabalhado não aparece em lugar nenhum: sem batida é folga. É o custo de não
  ter escala por data (dívida 271 do `docs/05`).
- As horas do sábado trabalhado entram no saldo da semana como as de qualquer dia: quem sai 30 minutos
  antes no sábado deve 30 minutos, e quem fica a mais compensa atraso da semana.
- Quem lê `dias_json` não pode mais supor que todo dia listado cobra horas: a regra está em
  `ponto_calculo.previsto_do_dia` e `_dia_sem_batida`, e a carga em `jornada_ops.carga_semanal_min`.
- Para o RH o dia eventual sem batida é "Sem jornada hoje"; para a pessoa, a entrada segue disponível.

## Fontes

- `docs/03`, entrada 363b · `specs/363b-sabado-eventual/spec.md` ·
  [regras do RH](../regras-de-negocio/rh.md), invariante "Dia eventual".
- `app/rh/ponto_calculo.py` (`Previsto.eventual`), `app/rh/jornada_ops.py` (`_validar_dia`, `resumo`).
