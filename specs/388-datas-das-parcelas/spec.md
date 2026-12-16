# Correção 388 — "Parcelado (datas)" não deixa pôr as datas das parcelas

**Branch**: `388-datas-das-parcelas` (da `main`, `d3e9125a`) · **Created**: 2026-12-14 · **Status**: Pronta na branch
· **Migration**: nenhuma · **Nível**: 2 (ajuste num domínio, só frontend) — constituição, Princípio VI

## O pedido

A Gabi quis registrar a condição combinada com a cliente ("toda sexta, R$ 2.500 em janeiro") num evento que já
existe. Na edição de "Comercial — dados da venda" ela escolheu "Parcelado (datas)" e não achou onde pôr as datas
(dono, 14/12/2026): "verifique se eu que errei ou se de fato não tem como".

## A causa

- O formulário React (`ComercialSection.tsx`, `VendaForm`) oferece "Parcelado (datas)", mas só mostra o número de
  parcelas e um vencimento único. As linhas de data + valor (feature 065) existiam só na página Jinja do evento,
  que não é mais servida.
- O servidor já grava o cronograma (`PUT /api/events/<id>/parcelas`, feature 253, `comercial_ops.substituir_parcelas`)
  e o front já tinha o `useSetParcelas`, que nenhuma tela chamava.
- A opção gravava `payment_method = "parcelado"`; o valor histórico (Jinja, banco) é `parcelado_datas`. Evento
  com `parcelado_datas` abria a edição com a forma de pagamento em branco.

## O que muda

- A opção passa a ser `parcelado_datas`. O `parcelado` que o formulário novo já gravou abre como
  `parcelado_datas` e segue com o rótulo "Parcelado (datas)" na leitura.
- Com "Parcelado (datas)": aparecem as linhas data + valor (as gravadas, ou uma vazia), "Adicionar parcela",
  remover linha e a soma das parcelas ao lado do valor de venda final (diferença acima de R$ 1,00 avisa, não
  trava — o servidor também não trava, de propósito). Somem o "Parcelas" (vai o número de linhas) e o
  "Vencimento do pagamento" (vai vazio: a data combinada passaria por cima do cronograma no vencimento do saldo,
  invariante 12 de [agenda e eventos](../../docs/regras-de-negocio/agenda-e-eventos.md)).
- Linha sem data ou sem valor trava o salvar com aviso (o servidor ignoraria a linha calado).
- "Salvar venda" grava a venda e, só se o cronograma mudou, o cronograma (o `PUT` apaga e recria as linhas).
  Se a venda grava e o cronograma não, o formulário fica aberto e diz isso. No cancelado, quem chega ao
  formulário é o Superadmin, que o servidor deixa gravar as parcelas.

## Verificação

- `verify_388.py`: o `PUT /parcelas` grava e substitui o cronograma; a venda com `parcelado_datas` volta no GET;
  Figurino barrado (DEVE falhar → 403).
- Typecheck das três SPAs; tela aberta na edição da venda.

## Fora de escopo

- Trocar de "Parcelado (datas)" para outra forma não apaga o cronograma (igual ao Jinja).
- A edição completa do evento (`PagamentoBlock`) não oferece "Parcelado (datas)" nem "Pagamento futuro". Fica
  registrado no `docs/05` para conferir se salvar por lá muda a forma de pagamento desses eventos.
