---
data: 2026-12-10
situacao: vigente
feature: "383"
dominio: financeiro
---

# Cachê que sobe depois de pago vira uma linha própria de diferença, que só conta depois da aprovação do Superadmin

## Contexto

Em 09/12/2026 o dono pagou à Débora R$ 900 adiantados. O cachê certo era R$ 1.650 (cachê mais
transporte). Pela regra da 368, subir o valor da vaga No banco ou Paga mudava o item de cachê da
Planilha para R$ 1.650. Palavras do dono: "a Gabi, que não tá sabendo, vai lá e coloca 1.650 para
pagar para ela, ela vai receber dobrado". O mesmo valia para os acertos do Raul, do Giovanny e dos
Zentais. A regra pedida: "tem que ir para ser aprovado pelo superadmin, tem que ir para planilha
só a diferença, porque 200 já foi pago".

## Decisão

- A vaga guarda o que já foi para a Planilha em `event_roles.cache_lancado`, gravado na primeira
  mudança de valor com a vaga No banco ou Paga. O item de cachê passa a mostrar
  `coalesce(cache_lancado, cache_value)`. A diferença para cima vira uma linha em
  `diferencas_de_cache`, com no máximo uma aberta (não paga) por vaga. Uma nova mudança refaz
  essa linha. Diferença para baixo não vira linha: aparece como "Pago a mais" e vai para o aviso.
- A diferença nasce **aguardando aprovação**. Nesse estado não soma nos totais, não sai no lote do
  Cora e não pode ser marcada. Só o Superadmin aprova, pelo
  `POST /api/financeiro/diferencas-de-cache/<id>/aprovar`, que recebe o valor visto e devolve 409 se
  o valor mudou. Quando quem altera é Superadmin, a diferença já nasce aprovada.
- Custo, DRE e teto continuam lendo `cache_value`, o cachê inteiro. A diferença é só caixa: nunca é
  um custo a mais. Trocar ou tirar a pessoa, ou excluir a vaga, apaga a diferença aberta e limpa o
  `cache_lancado`.

## Alternativas descartadas

- **Gasto extra para cada acerto** (o que o dono fez com o Matheus): o gasto entra no custo do
  evento uma segunda vez e não se liga à vaga. A próxima mudança de cachê não o enxerga.
- **Voltar a vaga para Não pago com o valor cheio** (o comportamento de antes da 368): era o risco
  do pagamento em dobro.
- **Item de cachê com o valor novo e um "já pago" ao lado**: a Planilha soma e exporta pelo
  `amount`, e o Cora levaria o valor cheio.

## Consequências

- Uma porta nova que muda o cachê de uma vaga continua indo pelo `alteracao_cache_ops.registrar`
  (368). É ele quem chama `diferenca_cache_ops.depois_da_mudanca`. Uma porta que escape dele pode
  mandar o valor cheio para a Planilha.
- Quem lê "quanto falta pagar ao elenco" precisa somar a diferença aberta. Ler `cache_value` não
  basta: o portal (`recebido_da_vaga`) já soma, mas o `cancel_ops.cache_pago_do_evento` não
  (docs/05, dívida 290).
- A aprovação da diferença também confere as alterações 368 pendentes da vaga, então uma decisão
  só tira as duas marcas.

## Fontes

- `docs/03`, entrada 383.
- `specs/383-diferenca-cache-pago/spec.md`, `research.md` (R1–R8).
- Decisão anterior que esta complementa: [alteração de cachê depois do banco](2026-12-01-alteracao-de-cache-depois-do-banco.md).
