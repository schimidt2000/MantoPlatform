---
data: 2026-12-08
situacao: vigente
feature: "382"
dominio: financeiro
---

# A conta do cartão existe só no servidor; as taxas moram no `pricing_config`

## Contexto

O dono pediu (08/12/2026) para responder "quanto ficaria no cartão?" sem abrir o app da InfinitePay e criar um
link que a cliente depois troca pelo Pix. A regra dele: "taxa do cartao sempre repassada para a cliente; não há
parcelas sem juros"; plano básico, recebe no dia seguinte. A InfinitePay não tem API de simulação nem ambiente
de teste, e não publica a fórmula do repasse: só a tabela de taxas por parcela. A cotação aparece em duas telas
(resultado do orçamento e página do evento) e, na Entrega 2, o link gerado pelo sistema vai cobrar o mesmo
valor que a cotação mostrou.

## Decisão

- A conta mora num módulo puro, `app/orcamento/cartao.py` (`total_com_taxa`, `cotar`, `mensagem`), e as telas
  pedem o resultado a `GET /api/cartao/cotacao`. Não existe cópia da fórmula em TypeScript.
- As doze taxas (1x a 12x) moram no bloco `cartao` do `SiteSetting.pricing_config`, no molde do coral (362):
  padrão no código, normalização no `_migrate`, edição só pelo Superadmin em Config. Preços. Sem migration.
- A fórmula é total = valor ÷ (1 − taxa), parcela arredondada ao centavo para cima, total mostrado = parcela × n.
  Nasceu como premissa e o dono conferiu no app em 09/12/2026 (R$ 2.000,00: 1x de R$ 2.087,69 e 12x de
  R$ 199,99); a tela segue dizendo que é estimativa, porque quem manda é o valor do checkout.

## Alternativas descartadas

- **Calcular na tela** (fórmula em `@manto/money`, taxas vindas do settings) — duas fontes da mesma conta; o
  link da Entrega 2 é criado no servidor e teria de bater ao centavo com o que a tela mostrou.
- **Criar um link de teste na InfinitePay para ler o valor** — é exatamente o trabalho que o pedido quer
  evitar, e deixa link vivo na conta de produção.
- **Taxas em tabela própria ou em variável de ambiente** — a tabela muda quando a InfinitePay muda o plano;
  quem troca é o dono, na tela, sem deploy. O `pricing_config` já é o lugar dos números da calculadora.
- **Reusar o `_require_vendas` do orçamento** — ele recusa o Financeiro, que cota pela página do evento.

## Consequências

- Mudar a fórmula é mudar uma função (`total_com_taxa`); o verify (`verify_382.py`, cenários 1 a 3) prende o
  resultado ao centavo.
- Cada valor digitado na página do evento custa uma requisição (com espera de 400 ms e cache de um minuto na
  tela). É barato: a rota não toca o banco além de ler o `pricing_config`.
- A Entrega 2 deve cobrar pelo mesmo módulo, e não refazer a conta.
- Armadilha conhecida: a conferência cobriu um valor em dois parcelamentos (spec, SC-002), e foi ela que mostrou
  o arredondamento para cima — a primeira versão ficava um centavo abaixo. Se a InfinitePay mudar a conta, a
  diferença aparece em centavos por parcela; a correção é em `cotar` e `total_com_taxa`.

## Fontes

- `docs/03`, entrada 382.
- `specs/382-cotacao-e-link-de-cartao/spec.md` e `research.md` (R1 a R5).
- Tabela de taxas: `infinitepay.io/.well-known/taxas.md`, "Em 1 dia útil", link de pagamento, lida em 08/12/2026.
