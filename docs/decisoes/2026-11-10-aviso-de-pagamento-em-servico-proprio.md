---
data: 2026-11-10
situacao: vigente
feature: "340"
dominio: loja
---

# O aviso de pagamento da InfinitePay entra por um serviço próprio, sem disco

## Contexto

- A R-20 da 310 proibia deploy das 9h às 23h, de 1º/11 a 25/12, para não perder pagamento da
  loja na campanha de Natal.
- Cada push trocava os dois serviços web. O frontend não tinha healthcheck, e o backend tem
  disco, o que impede deploy sem queda.
- A InfinitePay só reenvia o aviso se receber 400. Um 502 durante o deploy perdia o aviso.

## Decisão

- O `manto-avisos` (`servicos/avisos/`) é um WSGI puro que não importa `app/`. Ele confere o
  segredo, grava em `virtual_payment_inbox` e responde 200.
- O backend drena a caixa com `FOR UPDATE SKIP LOCKED`, pela regra única de pagamento da 310.

## Alternativas descartadas

- **Tirar o disco agora** — risco alto na campanha; o dono deixou para janeiro
  ([disco do backend](2026-06-24-arquivos-no-disco-do-backend.md)).
- **Fechar a loja a cada push**, **Hookdeck**, **aviso direto no backend**, **gravar direto em
  `virtual_payment_notifications`**.

## Consequências

- A R-20 caiu: pagamento da loja não é mais motivo de janela proibida. O backend ainda cai ~1 min
  por push (dívida 202), então backend continua indo em lote, à noite.
- Três regras ficam repetidas no receptor (segredo, teto de corpo e IP), cobertas pelo verify.
- Depois de cada deploy, confira "Pagamentos a conferir". O Teste A passou em 11/11, depois do
  hotfix 310b (link com mais de 500 caracteres).

## Fontes

- `docs/03`, entradas 310, 310b e 340 · `specs/340-caixa-de-avisos/research.md` e `plan.md`.
- Constituição §Operação e Deploy · `CLAUDE.md` §2 · [regras da loja](../regras-de-negocio/loja-virtual.md).
