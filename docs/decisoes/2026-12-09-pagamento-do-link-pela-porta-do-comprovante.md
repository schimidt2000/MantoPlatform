---
data: 2026-12-09
situacao: vigente
feature: "382"
dominio: financeiro
---

# O pagamento do link de cartão entra pela porta do comprovante, pelo valor do link e sem arquivo

## Contexto

Quando a InfinitePay confirma o pagamento de um link gerado na venda (382, Entrega 2), o sistema lança o
recebimento sozinho. O recebido de uma venda é a soma dos `event_payments` do grupo, e tudo o que depende dele
(cobrança, quitação, comissão, cancelamento) passa por uma porta só, `cancel_ops.gravar_comprovante_no_grupo`,
sob a trava do grupo (306). Até aqui todo pagamento tinha arquivo, menos o de PIX lido do aviso do banco (318).
A cliente paga no cartão mais do que a Manto recebe: a taxa do parcelamento é dela (regra do dono, 08/12/2026) e
fica com a operadora. E o dinheiro do cartão chega ao banco um dia útil depois, num PIX da InfinitePay
("Prime Dreams") que a 318 lê e, sem saber do link, sugeriria ligar à mesma venda.

## Decisão

- O lançamento do link é um `EventPayment` criado por `gravar_comprovante_no_grupo`, com origem `link_cartao`,
  sem arquivo (a prova é a reconsulta à operadora) e na conta InfinitePay. O CHECK do banco aceita pagamento sem
  arquivo para as origens `pix_email` e `link_cartao`.
- O valor lançado é o **valor do link**, não o que a cliente pagou. O pago com a taxa, as parcelas e o recibo
  ficam em `links_cartao`.
- O PIX de repasse que corresponde a links pagos vira `conta_propria` (transferência entre contas da empresa) e
  marca os links que explicou; cada link explica um repasse só.

## Alternativas descartadas

- **Escrever o `EventPayment` direto no núcleo do link** — pularia a trava do grupo e a recusa do cancelado; foi
  assim que nasceram as divergências que a 306 fechou.
- **Lançar o valor pago com a taxa** — a venda apareceria recebida acima do vendido, e a comissão incidiria sobre
  dinheiro que não é da Manto.
- **Deixar o repasse sugerir a venda, como hoje** — o Financeiro confirmaria o "É esta?" e o mesmo dinheiro
  entraria duas vezes.
- **Gerar um PDF de recibo para ter arquivo** — arquivo fabricado pelo sistema não prova nada a mais que a
  reconsulta, e ocuparia disco.

## Consequências

- Quem lê `EventPayment.origem` tem três valores: `comprovante`, `pix_email`, `link_cartao`. Pagamento sem
  arquivo deixou de significar "PIX": use `EVENT_PAYMENT_ORIGENS_SEM_ARQUIVO` (`app/constants.py`).
- Em evento cancelado o "Sistema" não lança (regra da 306): o link fica pago, sem lançamento, com a pendência
  `evento_cancelado`, e o Financeiro é avisado.
- O casamento do repasse é por valor e data (até 3 links pagos nos 15 dias anteriores, com folga de centavos).
  Transferência que mistura maquininha com link não casa e segue o caminho antigo (dívida 283 do `docs/05`).
- Excluir o lançamento de um link pago (Superadmin) deixa o link "pago" sem lançamento; não há estorno pela API
  da operadora.

## Fontes

- `docs/03`, entrada "382, Entrega 2".
- `specs/382-cotacao-e-link-de-cartao/research.md`, R13 a R15 · `app/financeiro/link_cartao_ops.py` (`efetivar`,
  `links_do_repasse`) · `app/calendar/cancel_ops.py` (`gravar_comprovante_no_grupo`) ·
  `migrations/versions/f382a1b2c3d4_links_cartao.py`.
