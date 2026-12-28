---
data: 2026-12-21
situacao: vigente
feature: "397"
dominio: financeiro
---

# O ISS retido pelo tomador mora no comprovante; a venda fecha por recebido + ISS retido, e a receita continua cheia

## Contexto

Shopping e associação de lojistas pagam a nota fiscal já sem o ISS (em geral 2,5%): a nota o traz como "retido
pelo tomador" e são eles que o recolhem. O sistema guardava a venda cheia (`calendar_events.sale_value`) e somava
só o dinheiro que entrou (`event_payments.amount`), então a venda nunca fechava. No fechamento de 21/12/2026
eram oito vendas de 2026 com "falta" que não é dívida de ninguém (R$ 11.588,10) e duas com parcela a vencer; o
caso conferido no portal da NFS-e foi o #1327 (nota de R$ 46.640,00, ISS de R$ 1.166,00 retido, entraram
R$ 45.474,00). Pedido do dono: "arrumar essa questão do ISS retido. Como podemos resolver isso no sistema?"

Lido em produção, em modo leitura, no mesmo dia: das dez vendas com retenção, todas têm comprovante, sete têm
nota lançada, cinco estão marcadas "Precisa de nota fiscal", e o "ISS retido pelo tomador" dos dados da nota
(323/342) estava preenchido em cinco e errado em três delas. Em duas (#1326 e #1504) a cliente descontou numa
parcela só a retenção de mais de uma.

## Decisão

- O ISS retido é um valor opcional **de cada comprovante** (`event_payments.iss_retido`), informado ao inserir o
  comprovante e corrigido pelo Superadmin no mesmo lugar em que se corrige o valor. Entra pela porta única
  `cancel_ops.gravar_comprovante_no_grupo`, sob a trava do grupo, com limite de 5% do valor da venda somando o
  grupo (`ISS_ALIQUOTA_MAXIMA`).
- O que falta de uma venda sai do **coberto** = recebido − devolvido + ISS retido (`cobranca_ops.VendaResumo`).
  O **recebido** continua sendo só o dinheiro que entrou. Quitação, sinal, parcela a vencer, link de cartão,
  cobranças da Home, "a receber" e situação de recebimento leem o coberto.
- Na DRE a receita é a venda cheia. O ISS retido não soma por cima da provisão: o imposto de cada venda é a
  provisão de hoje (alíquota × venda, só "com nota") ou o ISS retido dela, o que for maior, e o total retido do
  período aparece identificado dentro dos impostos.

## Alternativas descartadas

- **Um campo de retenção na venda** (percentual ou valor) — não acompanha a parcela (no #1504 metade da venda
  ainda vence, e a retenção futura contaria como já coberta), pede um segundo lugar de digitação longe do
  comprovante, precisa ser recalculado quando o valor da venda muda, e o percentual esconde a base (no #1534 a
  venda é R$ 24.750 e a nota, R$ 22.000).
- **Guardar na nota fiscal** (`event_invoices` ou o `nota_iss_retido` que já existe) — é onde a retenção nasce,
  mas três das dez vendas não têm nota no sistema, lançar nota é fluxo do Superadmin e o campo existente estava
  errado em três de cinco. A emissão direta (329), quando subir, pode sugerir o valor no lançamento do
  comprovante; a coluna continua sendo a fonte.
- **Lançar um comprovante do valor retido** — fecharia a venda inflando o recebido, o caixa da conta e a
  conciliação com o extrato: o dinheiro não entrou.
- **Baixar o valor da venda** — derruba receita, comissão e a base da nota; ISS é imposto da Manto, não desconto.
- **Somar o ISS retido como linha própria de imposto na DRE** — conta o imposto duas vezes na venda "com nota",
  cuja provisão já o inclui.
- **Limite por comprovante** — recusaria o #1326, em que a retenção da venda inteira (2,5%) veio na segunda
  parcela (5,26% daquele comprovante).

## Consequências

- Quem precisa de "quanto falta" lê `VendaResumo.coberto`/`.saldo`; `recebido_liquido` é "quanto dinheiro ficou"
  e não serve mais para decidir saldo. Quem soma `event_payments.amount` por conta própria para achar saldo está
  errado em venda com retenção (hoje: a tela Jinja do evento e a heurística do `audit_agent`, dívidas no
  `docs/05`).
- "Retido" tem dois sentidos no financeiro: o **retido do cancelamento** (o que a Manto fica, pago − devolvido,
  `cancel_ops`) e o **ISS retido** (o que a cliente recolheu por nós). No código o segundo é sempre
  `iss_retido`; na tela, sempre "ISS retido". O cancelado não lê `iss_retido`.
- Desconto comercial não usa este campo: corrige-se o valor da venda. Usar o ISS retido para fechar desconto
  infla receita, imposto e comissão.
- `PATCH /api/payments/<id>` sem a chave `iss_retido` não altera o valor gravado: a tela antiga, na janela de
  deploy, corrige só o valor sem apagar a retenção.
- O "a receber" do Painel Financeiro segue por evento principal e a Home pelo grupo; a diferença é anterior e
  não foi unificada aqui (mudaria número de venda sem retenção).
- A alíquota de imposto das Configurações é tratada como carga total (ISS incluído). Se o contador disser que
  não é, a regra do "o que for maior" na DRE precisa ser revista.

## Fontes

- `docs/03`, entrada 397.
- `specs/397-iss-retido-no-comprovante/research.md` (§1 a §5) · `specs/397-iss-retido-no-comprovante/dados-2026.md`
  (os números lidos em produção) · `app/financeiro/cobranca_ops.py` (`VendaResumo`) ·
  `app/financeiro/iss_retido_ops.py` · `app/calendar/cancel_ops.py` (`gravar_comprovante_no_grupo`) ·
  `migrations/versions/f397a1b2c3d4_iss_retido_no_comprovante.py`.
