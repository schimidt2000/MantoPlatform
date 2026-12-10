# Plano de implementação: 382 — Cartão pelo sistema (Entrega 2: link na venda)

**Branch**: `382-cotacao-e-link-de-cartao` | **Data**: 2026-12-09 | **Spec**: [spec.md](./spec.md)

**Escopo deste plano**: a **Entrega 2** (histórias 4 a 6, FR-020 a FR-031). A Entrega 1 (cotação) tem plano em
[plan.md](./plan.md) e está pronta na branch. Pesquisa em [research.md](./research.md) (R9 a R19), modelo em
[data-model.md](./data-model.md), contrato em [contracts/api-382.md](./contracts/api-382.md).

## Resumo

A página do evento ganha "Gerar link de cartão". O link nasce na InfinitePay pelo valor que a Manto quer receber
(a taxa do parcelamento é da cliente), vale por um pagamento e vence em 7 dias ou na véspera do evento. O evento
lista os links com a situação. Quando a cliente paga, o aviso chega pela caixa da loja (`manto-avisos`), o
backend reconsulta a operadora e, provado o pagamento, lança o valor do link na venda pela porta de todo
comprovante, na conta InfinitePay. O sino avisa a Comercial e o Financeiro. O Pix de repasse que corresponde a
links já lançados deixa de sugerir a venda.

A operadora é **dublada** em todo o desenvolvimento: a chave de API não existe (só o dono gera), a API não tem
ambiente de teste e a trava de ambiente proíbe chamada fora da produção.

## Contexto técnico

**Dependências**: nenhuma nova. Reusa `app/integracoes/infinitepay_client.py`, a caixa de avisos (340), a fila e
a reconsulta da loja (310), `gravar_comprovante_no_grupo` (306/318) e o sino (272).

**Armazenamento**: tabela nova `links_cartao`; CHECK de `event_payments` ampliado. Migration `f382a1b2c3d4`, à
mão, sobre `f376a1b2c3d4` (reencadear se outra subir antes).

**Verificação**: `specs/382-cotacao-e-link-de-cartao/verify_382_link.py` contra o espelho `manto_382`, com a
operadora dublada (`ipc._post` trocado) e a trava ligada no cenário que prova a trava. Arquivo próprio para não
tocar os onze cenários já provados da Entrega 1.

**Restrições**: nenhuma chamada externa dentro de trava de linha; a chave nunca sai do processo; campos novos do
detalhe do evento são opcionais no React (janela de deploy); 390 px sem rolagem lateral.

**Escala/escopo**: 1 tabela, 1 CHECK alterado, 2 rotas novas, 1 bloco novo no detalhe do evento, 1 ramo em
`processar_aviso`, 1 ramo em `pix_ops.vincular`, 2 `kind` de sino, 1 componente novo e o painel de comprovantes.

## Constitution Check

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar antes de criar | cliente da InfinitePay, caixa de avisos, fila e reconsulta da loja, porta do comprovante, sino, `CotacaoCartaoDialog` (a tabela de parcelas dentro do diálogo de gerar) — nada disso é recriado |
| II. Padrões de código | type hints, docstrings, `Decimal`, constantes em `app/constants.py`, `ruff check` |
| III. Camadas / API First | núcleo em `app/financeiro/link_cartao_ops.py` (sem `flask.request`); rotas em `app/api/link_cartao_write.py` só com RBAC, parse e serialização; import em `app/api/__init__.py`; centavos seguem só no cliente da operadora |
| IV. Não quebrar o que funciona | o caminho do pedido da loja em `processar_aviso` não muda (o ramo novo só entra quando o `order_nsu` não é de pedido); `criar_link_pagamento` ganha parâmetros opcionais com o comportamento antigo como padrão; `_add_payment_record` mantém a assinatura para os chamadores atuais |
| V. UI/UX com feedback | botão com carregamento, erro no campo, "Link copiado", situação por selo; a lista se atualiza sozinha enquanto há link aguardando |
| VI. Esteira (Nível 1) | spec → plano → tasks → implementação; clarify dispensado (o dono respondeu em 08 e 09/12) |
| VIII. Verify antes do núcleo | `verify_382_link.py` escrito antes de `link_cartao_ops.py`, falhando por falta do módulo; três cenários DEVEM falhar (segredo errado, valor acima do que falta, cancelado) e um quarto prova a recusa de papel |
| IX. Dinheiro BRL | `Decimal` de reais no núcleo; centavos só em `infinitepay_client.py` |
| XIII. RBAC declarado | gerar e cancelar: `_CAN_EDIT_EVENT` (o gate do comprovante) + recusa no cancelado; linhas em `docs/01` §4.3 |
| XIV. Trava de escrita externa | `INFINITEPAY_SUPPRESS_CALLS` (padrão travado) vale para a criação e a reconsulta; o verify confere que travado nada é gravado |
| XV. Texto | interno operacional; a mensagem copiada no tom de conversa da casa |

## Estrutura do código

```text
migrations/versions/f382a1b2c3d4_links_cartao.py      # NOVO — tabela + CHECK de event_payments
app/models.py                                         # LinkCartao; CHECK novo em EventPayment
app/constants.py                                      # origem link_cartao, situações, pendências, validade
app/integracoes/infinitepay_client.py                 # criar_link_pagamento: redirect opcional + parcelas da cliente
app/financeiro/link_cartao_ops.py                     # NOVO — gerar, cancelar, efetivar, serializar, repasse
app/api/link_cartao_write.py                          # NOVO — POST gerar, POST cancelar
app/api/__init__.py                                   # import do módulo novo
app/api/agenda_read.py                                # bloco links_cartao + link_cartao no item de pagamento
app/calendar/cancel_ops.py · app/calendar/routes.py   # origem sem arquivo generalizada (pix_email, link_cartao)
app/marketing/virtuais_ops.py                         # processar_aviso: ramo do link da venda
app/financeiro/pix_ops.py                             # vincular: repasse que já está na venda
app/notificacoes/notificacoes_ops.py                  # cartao.link_pago, cartao.link_a_conferir
app/clientes/linha_do_tempo_ops.py                    # rótulo do pagamento por link

frontend/apps/internal/src/lib/linkCartao.ts                          # NOVO — tipos + mutações
frontend/apps/internal/src/components/EventDetail/LinksCartao.tsx     # NOVO — lista + diálogo de gerar
frontend/apps/internal/src/components/EventDetail/FinanceiroSection.tsx  # botão, lista, item de pagamento
frontend/apps/internal/src/lib/agenda.ts                              # tipos opcionais
```

## Decisões de arquitetura (viram nota em `docs/decisoes/`)

1. **O link da venda usa a caixa de avisos e a fila da loja, roteado pelo identificador** (R10).
2. **O pagamento do link entra pela porta do comprovante, com origem própria e sem arquivo** (R13).

## Rastreamento de complexidade

| Desvio | Por que foi preciso | Alternativa mais simples, e por que não |
|---|---|---|
| Verify contra o espelho `manto_382` | o mesmo motivo da Entrega 1 (`plan.md`) | — |
| Verify em arquivo próprio (`verify_382_link.py`), não no `verify_382.py` | os onze cenários da Entrega 1 já estão provados e publicáveis sozinhos; a Entrega 2 exige migration no espelho | um arquivo só — misturaria uma entrega que pode subir hoje com outra que espera a chave |
| Nada foi exercitado contra a InfinitePay real | sem chave, sem ambiente de teste, trava de ambiente | pedir a chave antes de codar — o dono decide quando gerar; o primeiro link real é o teste (`quickstart.md`) |
