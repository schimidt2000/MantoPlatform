---
data: 2026-12-09
situacao: vigente
feature: "382"
dominio: financeiro
---

# O link de cartão da venda usa a caixa de avisos e a fila da loja, roteado pelo identificador

## Contexto

A Entrega 2 da 382 gera na InfinitePay o link de cartão de uma venda de evento e precisa saber quando ele foi
pago. A operadora avisa por uma chamada sem assinatura a um endereço que vai junto na criação do link, e reenvia
quando não recebe 2xx. A loja virtual já resolveu esse caminho inteiro: o serviço `manto-avisos` recebe e guarda
o aviso sem depender do backend (340), o backend drena a caixa, e cada aviso passa por registro, reconsulta
(`payment_check`) e fila de reprocessamento por 48 horas (310). O backend cai cerca de um minuto a cada deploy; um
endereço próprio no backend perderia avisos nesse intervalo ou dependeria só do reenvio da operadora.

## Decisão

- O link da venda manda o aviso para o mesmo endereço da loja (`/api/webhooks/infinitepay/<segredo>`, no
  `manto-avisos`), com o mesmo segredo e a mesma InfiniteTag (`SiteSetting`). Não existe rota nova.
- `virtuais_ops.processar_aviso` roteia pelo `order_nsu`: pedido da loja; senão link de venda (prefixo `venda-`,
  tabela `links_cartao`); senão órfão. O ramo do link repete os passos da loja — reconsulta, "não sei" e "não
  pago" voltam à fila — e entrega o efeito a `link_cartao_ops.efetivar`.
- O que pede olho humano no link toca o sino próprio (`cartao.link_a_conferir`), não o "Loja virtual: pagamento
  a conferir".

## Alternativas descartadas

- **Rota e tabela próprias para o aviso do link** — duplicaria registro, deduplicação por `transaction_nsu`,
  reivindicação por linha e a fila de 48 horas, e o endereço no backend ficaria surdo durante o deploy.
- **Segundo serviço de avisos** — mais um serviço no Render para o mesmo corpo de mensagem.
- **Consultar a operadora de tempos em tempos, sem aviso** — a InfinitePay não tem consulta por `order_nsu`
  sozinho com resposta garantida (a reconsulta da loja usa os identificadores que chegam no aviso).

## Consequências

- `virtual_payment_notifications` e `virtual_payment_inbox` passam a guardar avisos que não são da loja:
  `order_id` fica nulo e o `order_nsu` começa com `venda-`. Quem ler essas tabelas não pode supor pedido.
- O aviso de link que esgota as 48 horas sem desfecho cai no sino e na lista "Pagamentos a conferir" da loja, com
  o título da loja (dívida 284 do `docs/05`).
- Trocar o segredo do aviso na loja vale para os dois; o link gerado antes da troca segue aceito pelo segredo
  anterior durante a janela que a loja já tem.
- O `servicos/avisos/` não mudou: ele guarda o corpo sem interpretar.

## Fontes

- `docs/03`, entrada "382, Entrega 2".
- `specs/382-cotacao-e-link-de-cartao/research.md`, R10 · `app/marketing/virtuais_ops.py` (`processar_aviso`,
  `_processar_aviso_de_link`) · [o aviso de pagamento em serviço próprio](2026-11-10-aviso-de-pagamento-em-servico-proprio.md).
