---
data: 2026-12-07
situacao: vigente
feature: "376"
dominio: rh
---

# Batida fora do horário é aceita com o motivo escrito; o RH lê, não aprova

## Contexto

No primeiro dia do ponto (07/12/2026) o dono leu o tutorial da equipe e viu que a pessoa podia entrar uma hora
antes e sair uma hora antes por conta própria, e que o resumo da semana ainda dizia a que horas sair para "fechar
em dia". O pedido, nas palavras dele: "ele até pode fazer isso, só que exige uma justificativa. Tendo uma
justificativa válida, tudo bem, aí ele escreve". A outra ponta também importa: ele não quer hora extra em excesso.

A regra anterior ([ponto bloqueia fora do local](2026-11-25-ponto-bloqueia-fora-do-local.md)) só olhava o
**lugar** da batida. O horário entrava apenas no saldo.

## Decisão

- Entrada e saída **na sede**, a mais de um limite em minutos do previsto do dia, só registram com o motivo
  escrito. Vale nos quatro sentidos (entrar antes ou depois, sair antes ou depois). O limite é do RH
  (`site_settings.ponto_justificar_apos_min`, 15 por padrão, de 5 a 120).
- Quem decide é o servidor, dentro de `ponto_ops.bater`, **depois** de conferir o local. Sem motivo, a batida é
  recusada com o código `justificativa_obrigatoria` (409) e os dados para a tela perguntar; **não** vira
  tentativa. Com motivo, grava em `ponto_marcacoes.justificativa`.
- A justificativa **não é um fluxo de aprovação**. A batida justificada entra nas pendências calculadas do RH como
  "batida a rever" (motivo `fora_do_horario`) até o RH marcar que viu. Se o motivo não convencer, o RH usa o que
  já existe: conversar, anular, ajustar.

## Alternativas descartadas

- **A tela decidir pelo relógio do celular** — a hora que vale é a do servidor; o relógio do aparelho não é fonte.
- **Um endpoint de consulta antes de bater** — duas idas para toda batida, e a resposta envelhece em segundos.
- **Reusar a coluna `motivo`** — ela é o motivo do ajuste lançado pelo RH e já sai no payload como
  `ajuste.motivo`. Dois significados na mesma coluna quebrariam quem lê o ajuste.
- **Aprovar ou recusar a justificativa** — vira trabalho diário para o RH e trava a pessoa na porta. O dono pediu
  registro, não autorização.
- **Guardar a recusa como tentativa** — a tentativa prova que a pessoa tentou bater no lugar errado; aqui ela está
  no lugar certo e só falta escrever.

## Consequências

- O previsto da regra é o mesmo do saldo (`ponto_calculo.janela_prevista`), já deslocado pela ausência de trecho
  aceita: quem tem consulta aceita das 8h às 10h e chega às 10h não está fora do horário.
- Almoço, batida no evento e ajuste do RH ficam fora da regra (não têm previsto, têm janela própria ou já têm
  motivo).
- A batida ganha uma leitura do dia (`apuracao.carregar` de um dia) só para entrada e saída na sede.
- Armadilha: o limite não pode descer abaixo de 5, a tolerância da marcação; abaixo disso a regra pediria motivo
  de uma diferença que o saldo nem conta.

## Fontes

- `docs/03`, entrada 376.
- `specs/376-ponto-justificativa-lembretes/spec.md` (FR-001 a FR-010) e `research.md` (R-1 a R-5).
- [Regras do RH](../regras-de-negocio/rh.md).
