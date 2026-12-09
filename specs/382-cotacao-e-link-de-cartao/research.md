# Pesquisa — 382, Entrega 1 (cotação do cartão)

## R1 — A fórmula do repasse

**Decisão**: total = valor ÷ (1 − taxa); parcela = total ÷ n, arredondada ao centavo **para cima**
(`ROUND_CEILING`); o total mostrado é parcela × n.

**Conferência (09/12/2026)**: o dono simulou R$ 2.000,00 no app da InfinitePay: 1x de R$ 2.087,69 e 12x de
R$ 199,99. A divisão dá 2.087,6827 e 199,9840: a conta é esta, e a operadora sobe o centavo (a primeira versão
usava `ROUND_HALF_UP` e ficava um centavo abaixo nos dois). Arredondar o total para cima e depois a parcela dá o
mesmo resultado que arredondar só a parcela. Falta conferir um segundo valor e uma parcela do meio.

**Por quê**: o dono disse que a taxa é sempre da cliente e que não há parcela sem juros. Para a Manto receber o
valor inteiro com a taxa incidindo sobre o que é cobrado, a conta é a divisão. A documentação pública do
Checkout diz só que, com o repasse ligado, "o checkout aplica as taxas sobre o valor que recebe", sem fórmula
(relida em 08/12/2026).

**Alternativa**: valor × (1 + taxa). Em 12x (16,66%), R$ 2.000,00 dariam R$ 2.333,20 em vez de R$ 2.399,88 — a
Manto receberia R$ 1.944,49. Descartada pela conferência de 09/12: em 1x daria R$ 2.084,00, e o app mostra
R$ 2.087,69. A fórmula mora numa função só (`cartao.total_com_taxa`).

**Conferência pendente (SC-002)**: comparar com o checkout real em dois valores e três parcelamentos antes de
avisar a equipe. Sem efeito colateral: o dono informa o que o app mostra, ou confere-se num link que ele mesmo
gerar. Este plano não cria link na conta de produção.

## R2 — Onde mora a tabela de taxas

**Decisão**: `pricing_config["cartao"] = {"taxas": [4.2, 6.09, …, 16.66]}` — lista de doze percentuais, índice 0 =
1x. Padrão em `cartao.TAXAS_PADRAO`; `settings._migrate` normaliza (config antiga ou bloco ilegível recebe o
padrão); o "Salvar" de Config. Preços valida com `cartao.validar` e só troca o bloco se a chave vier no corpo.

**Por quê**: é o molde do coral (362): sem migration, editável pelo Superadmin na tela que já existe, e a tela
aberta desde antes do deploy não apaga o bloco.

**Alternativas**: constante no código (cada mudança de taxa da operadora viraria publicação); coluna nova em
`site_settings` (migration para doze números); tabela própria (exagero).

**Tabela padrão** (plano "Em 1 dia útil", link de pagamento, `infinitepay.io/.well-known/taxas.md`, 08/12/2026):
4,20 · 6,09 · 7,01 · 7,91 · 8,80 · 9,67 · 12,59 · 13,42 · 14,25 · 15,06 · 15,87 · 16,66. Os três valores que a
pesquisa da 310 já tinha conferido em 19/10 (2x, 6x, 12x) continuam iguais.

## R3 — A conta existe só no servidor

**Decisão**: `GET /api/cartao/cotacao?valor=<reais>` devolve as doze linhas e a mensagem. O React não refaz a
conta.

**Por quê**: Princípio IX e a regra "fonte única": duas implementações (Python e TypeScript) divergem em
arredondamento. O verify cobre a conta de verdade. O custo é um GET leve por cotação; o campo do evento espera
400 ms.

**Alternativa**: mandar a tabela no payload e calcular em `@manto/money`. Rejeitada: a fórmula sairia do alcance
do verify e a Entrega 2 (que mostra o valor do link) teria de repeti-la.

## R4 — Um diálogo, dois lugares

**Decisão**: `CotacaoCartaoDialog` (valor inicial, valor editável ou não, título). No resultado do orçamento, um
botão "Ver no cartão" em cada duração abre o diálogo com o valor final daquela duração, fixo. No evento, "Quanto
fica no cartão" abre com `cobranca.outstanding` e campo editável.

**Por quê**: um request por abertura (e não quatro ao carregar o resultado); a tabela de doze linhas não cabe
dentro da coluna da duração a 390 px; mesmo componente e mesmo texto nas duas telas.

## R5 — RBAC

**Decisão**: gate próprio no módulo novo — COMERCIAL, FINANCEIRO ou SUPERADMIN pelo papel real
(`current_user.has_role`), no início da view. Outros papéis: 403. A tela não decide: o botão do evento vive
dentro do bloco de comprovantes, que só existe no payload de quem tem `show_comercial`; o do orçamento vive numa
página que já é de `_require_vendas`.

**Por quê**: a cotação revela a política de preço no cartão, não dado de cliente; os três papéis já veem o
dinheiro da venda. O "Ver como" não é consultado, como nas demais cópias de `_has_role` (`docs/00` §4).

## R6 — Entrada e limites

**Decisão**: `valor` em reais com ponto decimal (o que `MoneyInput` entrega como número); aceita também vírgula
via `parse_brl`. Recusa: ausente, não numérico, ≤ 0, > 1.000.000,00 → 400 com `fields.valor`. Taxa aceita na
tabela: 0,01 a 49,99, duas casas; exatamente doze itens; erro por item em `cartao.taxas.<n>` (n de 1 a 12).

## R7 — A mensagem que a equipe copia

**Decisão**: montada no servidor (`cartao.mensagem`), tom de WhatsApp da casa (Princípio XV), sem o nome da
cliente (a cotação não conhece a conversa):

```text
No cartão de crédito, R$ 2.000,00 ficam assim:

1x de R$ 2.087,69
2x de R$ 1.064,85 (total R$ 2.129,70)
…
12x de R$ 199,99 (total R$ 2.399,88)

Os valores já incluem a taxa da operadora do cartão. O valor exato aparece na hora do pagamento.
```

## R8 — O que a Entrega 2 herda

A tabela e a conta servem para mostrar, ao gerar o link, quanto a cliente vai ver no checkout. O link em si é
criado pelo valor da venda com `assured_installments: 0` (a operadora soma a taxa). Nada da Entrega 1 precisa
mudar para isso.
