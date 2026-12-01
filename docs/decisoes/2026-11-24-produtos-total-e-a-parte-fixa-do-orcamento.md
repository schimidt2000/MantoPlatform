---
data: 2026-11-24
situacao: vigente
feature: "362"
dominio: financeiro
---

# `produtos_total` é a parte fixa do orçamento: produtos de tabela + coral

## Contexto

O dono pediu o coral terceirizado na calculadora de orçamentos, "com o markup de 2,5": R$ 600 por cantor mais
R$ 3.500 de produtor e diretor, de 8 a 14 cantores, e a técnica do Panda, que é nossa ou da contratante. O coral
tem um valor por apresentação e não cresce com a duração do evento.

O orçamento já tinha um número com esse comportamento: `produtos_total`, a soma dos produtos de tabela (feature
309). A régua de duração do calendário lê esse número como "não escala com a duração" em três lugares.

## Decisão

- `produtos_total`, no quote e no snapshot, passa a ser a **parte fixa** do orçamento: produtos de tabela + coral.
- O coral entra no mesmo ponto da conta do produto de tabela: BV % e nota fiscal incidem; o markup da fórmula não
  (o coral tem o markup próprio, `pricing_config.coral`).
- Quem precisa só do valor dos produtos soma `produtos[].preco_aplicado`.

## Alternativas descartadas

- **Uma chave `coral_total` separada** — obrigaria a mexer nas três leituras do calendário
  (`calendar/orcamento_evento_ops.py`, `calendar/routes.py` e `quote_ops.preco_na_duracao`), que já tratam
  `produtos_total` do jeito que o coral precisa.

## Consequências

- O nome `produtos_total` diz menos do que o campo guarda. Código novo que o lê como "só produtos" erra quando há
  coral no orçamento.
- Outro item de valor fixo por apresentação entra nessa mesma soma, sem chave nova.

## Fontes

- `docs/03`, entrada 362.
- `specs/362-coral-terceirizado/spec.md` · `app/orcamento/coral.py`.
