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

---

# Entrega 2 — link de cartão na venda (pesquisa de 09/12/2026)

## R9 — O que a API do checkout da InfinitePay oferece

Lido em 09/12/2026 na documentação pública do checkout e na central de ajuda (artigo atualizado em 11/11/2026).

- `POST /links`: `handle`, `items[{quantity, price em centavos, description}]`, `order_nsu`, `redirect_url`
  (opcional), `webhook_url`, `customer` (opcional) e `options`. **`options` exige a chave** (`X-Api-Key`).
- `options.assured_installments` (0 a 12): até quantas parcelas o vendedor absorve a taxa. **0 repassa a taxa em
  todas as parcelas** — é a regra do dono. `single_payment: true`: um pagamento só. `valid_until` (ISO 8601 com
  fuso, no futuro, até 1 ano): vencimento; sem ele o link não vence.
- `options.payment_methods_enabled` aceita `credit_card` e `pix`; o cartão fica sempre ligado. **Não é enviado**:
  a página não traz exemplo de "só cartão", e uma opção recusada derrubaria a criação de todo link. A cliente
  que pagar por Pix pelo link entra pelo mesmo caminho (pergunta aberta ao dono: quer o Pix desligado no link?).
- Aviso (`webhook_url`): `invoice_slug`, `amount` (o valor original), `paid_amount` (o que foi pago; maior que
  `amount` quando a taxa é da cliente), `installments`, `capture_method`, `transaction_nsu`, `order_nsu`,
  `receipt_url`. Sem assinatura: a prova é o `payment_check`. Resposta fora de 2xx é reenviada.
- `POST /payment_check`: devolve `success`, `paid`, `amount`, `paid_amount`, `installments`, `capture_method`.
- **Não existe**: cancelar link, consultar link por `order_nsu`, estorno, ambiente de teste. Mínimo de R$ 1,00
  por pagamento e por parcela.

**Decisão**: o link nasce com `assured_installments: 0`, `single_payment: true` e `valid_until`. "Cancelar" é
só do lado do sistema: o link continua pagável na operadora até vencer, e a tela diz isso. O primeiro link real
é o teste (ver `quickstart.md`, "Antes de avisar a equipe").

**O que só a chave real prova** (nada disso foi exercitado: sem chave e sem ambiente de teste): que a operadora
aceita as três opções juntas; o formato exato do aviso com taxa repassada; se `paid_amount` cobre `amount` em
toda parcela. O código trata resposta inesperada como "não sei" ou "a conferir", nunca como pago.

## R10 — O aviso entra pela caixa da loja e é roteado pelo identificador

**Decisão**: o link da venda usa o mesmo endereço de aviso da loja (`manto-avisos`, feature 340) e o mesmo
segredo. `processar_aviso` (`app/marketing/virtuais_ops.py`) procura o `order_nsu` nos pedidos da loja; se não
achar, procura nos links de cartão; só então fecha como órfão. O ramo do link reusa o registro do aviso
(`virtual_payment_notifications`: claim por linha, `UNIQUE(transaction_nsu)`, reprocessamento nos minutos 0/1/2 e
a cada 10 min por 48 h) e a reconsulta da loja (`_reconsultar`).

**Por quê**: o receptor não cai em publicação e não conhece regra de negócio — só grava o corpo. Um segundo
endereço pediria segundo segredo, mudança no `manto-avisos` e outra fila com a mesma máquina de estados.

**Alternativas descartadas**: endpoint próprio no backend (perde aviso durante o deploy — é o que a 340 resolveu);
tabela de avisos própria (duplica claim, reprocesso e "a conferir").

**Consequência**: aviso de link que passa 48 h sem desfecho aparece em "Pagamentos a conferir" da loja, com o
identificador `venda-<evento>-…`. É raro e não se perde; o título do sino segue dizendo "Loja virtual".

## R11 — Idempotência por restrição de banco

- `virtual_payment_notifications.transaction_nsu` é único (já existia): a reentrega não vira segundo registro.
- `links_cartao.transaction_nsu` único e `links_cartao.pagamento_id` único: um pagamento da operadora liga a um
  link só, e um link origina um lançamento só.
- A efetivação trava o grupo (`travar_grupo`, T1) e depois a linha do link (`FOR UPDATE`); relê a situação sob a
  trava. Dois processos com o mesmo aviso: o segundo encontra "pago" com a mesma transação e devolve duplicado.
- `links_cartao.chave` único: a tela manda uma chave por abertura do diálogo; o segundo toque devolve o link do
  primeiro.

## R12 — A chamada à operadora fica fora de toda trava

**Decisão**: validar sem trava → chamar a operadora → travar o grupo → validar de novo → gravar. Nenhuma chamada
externa dentro de trava de linha (invariante 2 da loja).

**Consequência aceita**: se a segunda validação recusar (outro link nasceu no meio, a venda foi quitada, dois
toques), o link criado na operadora fica sem dono — mas ninguém o viu, então ninguém paga. Se pagassem, o aviso
cairia como órfão em "a conferir".

**Alternativa descartada**: gravar a linha "criando" antes de chamar — pediria faxina de linha presa quando o
processo morre no meio.

## R13 — O pagamento entra pela porta de todo comprovante

**Decisão**: `gravar_comprovante_no_grupo(principal, "adicionar", actor=None, valor=<valor do link>,
origem="link_cartao", conta_id=<conta InfinitePay>)`. Origem nova, sem arquivo: a prova é a reconsulta à
operadora, e o recibo dela fica no link. O CHECK de `event_payments` passa a aceitar `link_cartao` sem arquivo.

- Valor lançado = valor do link (o que a Manto recebe), nunca o `paid_amount` (FR-025).
- Conta: `ContaRecebimento` com `banco = "infinitepay"` (a mesma busca do repasse da 318).
- Ator "Sistema": o núcleo recusa lançamento automático em evento cancelado. Nesse caso o link fica **pago, sem
  lançamento, com pendência** `evento_cancelado`, e o Financeiro é avisado — o dinheiro não some nem entra à
  revelia numa venda cancelada.
- Link cancelado ou vencido que recebe pagamento: lança na venda e marca a pendência (`pago_apos_cancelar`,
  `pago_apos_vencer`). Pagamento que deixa a venda com mais do que o valor: lança e marca `acima_do_que_falta`.
- Excluir o lançamento (Superadmin) não desfaz o link: ele segue "pago" e a tela diz que o lançamento foi excluído.

## R14 — Quando o valor confere

`paid` verdadeiro e `paid_amount >= valor do link` (a regra `_pagamento_confere` da loja). `paid_amount` menor é
**divergente**: nada é lançado, o aviso vai para "a conferir" e o Financeiro é avisado. Reconsulta que não diz
"pago" (`nao_pago`, `nao_encontrado`) volta para a fila; indisponível retém.

## R15 — O repasse que já está na venda

O dinheiro do link cai na conta InfinitePay e depois é transferido ao banco ("Prime Dreams" no MEI). Hoje esse
Pix procura venda no cartão com saldo e pergunta "É esta?". Com o link, a venda já recebeu o lançamento; se o
saldo não zerou (sinal no cartão), a sugestão levaria a lançar o mesmo dinheiro de novo.

**Decisão**: em `pix_ops.vincular`, depois de procurar o par na Prime e **antes** das sugestões de repasse,
`link_cartao_ops.links_do_repasse(pix)` procura até 3 links pagos, ainda sem repasse, pagos nos 15 dias
anteriores, cuja soma explique o Pix. Achou: o Pix vira `conta_propria`, os links guardam `repasse_pix_id` e não
servem a outro repasse.

**Faixa**: com a taxa repassada, a Manto recebe o valor do link mais a sobra do arredondamento da parcela (até
1 centavo por parcela). Por link: de `valor − 0,02` a `valor + 0,01 × parcelas + 0,02`.

**Limite conhecido**: transferência que junta link com venda de maquininha, ou taxa real diferente da tabela, não
casa — o Pix segue o caminho de hoje (sugestão ou "sem venda"), com a pessoa decidindo. Registrado no `docs/05`.

## R16 — Quando o botão existe

`disponivel` = chave de API no ambiente + InfiniteTag + segredo do aviso (os dois últimos são os da loja). Sem
qualquer um, o bloco de links some da página (FR-031) e a rota responde 409 `link_indisponivel`. O interruptor
"pagamento da loja ligado" não conta: é da loja.

Fora da produção a trava `INFINITEPAY_SUPPRESS_CALLS` faz a criação responder 503 `travado`, sem gravar nada
(FR-028). A chave nunca sai do processo: não vai no JSON, no log, no banco.

## R17 — Validade

7 dias corridos ou a véspera do primeiro evento vivo do grupo, o que vier primeiro, sempre às 23h59 de São
Paulo. Evento hoje ou já passado: o link vale até as 23h59 de hoje. "Vencido" não é gravado: é "aguardando" com
a validade no passado, calculado na leitura (sem varredura nova).

## R18 — Sino

- `cartao.link_pago` → Comercial e Financeiro (FR-029): "Cartão pago: R$ 2.000,00 em 6x — <evento>".
- `cartao.link_a_conferir` → Financeiro e Superadmin, urgente: pagamento com pendência ou divergente.

Só sino (caixa de notificações). Nada vai para o celular: o aviso no celular tem público próprio
(`docs/decisoes/2026-12-07-aviso-no-celular-tem-publico.md`) e este não foi pedido.

## R19 — Onde mora o código

Núcleo em `app/financeiro/link_cartao_ops.py` (ao lado de `pix_ops.py`: dinheiro que chega e se liga à venda).
Rotas em `app/api/link_cartao_write.py`. A leitura vai dentro do detalhe do evento (`links_cartao`, no bloco
comercial), porque toda escrita da página devolve o detalhe inteiro.
