---
data: 2026-12-22
situacao: vigente
feature: "400"
dominio: financeiro
---

# O crédito da cliente é um pagamento negativo na festa de origem e positivo na festa nova

## Contexto

O dono pediu que a cliente que cancela, ou diminui a festa, possa deixar o que pagou como crédito. O
"recebido" é somado de `event_payments` em pelo menos oito lugares (cobrança, painéis, resumo do
cancelado, régua da devolução). Uma tabela de crédito à parte obrigaria cada um deles a descontar o
crédito, e o primeiro esquecido contaria o mesmo dinheiro duas vezes.

## Decisão

- Criar o crédito grava em `event_payments` um lançamento `origem = 'credito'` **negativo** na festa de
  origem; usá-lo grava um **positivo** na festa nova. O recebido de cada festa é sempre o líquido.
- O crédito e o extrato moram em `client_credits` e `client_credit_moves`. O saldo é a soma do extrato,
  nunca um campo.
- O crédito não é receita ao nascer. Vira receita na festa nova, pela venda dela, ou no encerramento.

## Alternativas descartadas

- **Campo `credito` no congelado do cancelamento, descontado em cada conta** — não cobre a festa que
  continua e exige mudar toda soma de recebido.
- **Desconto na venda nova** — a venda nova valeria menos do que vale, e a comissão dela sairia menor.
- **Devolver e receber de novo** — criaria um PIX a pagar que não existe na Planilha.

## Consequências

- Quem soma `event_payments` como **dinheiro que entrou na conta** (relatório por conta e mês) precisa
  excluir `origem = 'credito'`. Quem soma como **valor pago da venda** não precisa de nada.
- O lançamento de crédito não se edita nem se exclui pelas rotas de comprovante: só por "Desfazer uso".
- O evento com lançamento de crédito não pode ser excluído, só cancelado.

## Fontes

- `specs/400-credito-da-cliente/spec.md` e `plan.md` · `docs/03`, entrada 400.
