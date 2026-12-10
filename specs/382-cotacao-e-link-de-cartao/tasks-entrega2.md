# Tasks: 382 — Cartão pelo sistema (Entrega 2: link na venda)

**Input**: `plan-entrega2.md`, `spec.md` (histórias 4 a 6), `research.md` (R9 a R19), `data-model.md`,
`contracts/api-382.md`

**Escopo**: só a Entrega 2. As tarefas da Entrega 1 estão em `tasks.md` (T001 a T018).

## Phase 1: Fundação

- [x] T101 Migration `migrations/versions/f382a1b2c3d4_links_cartao.py`, à mão, sobre `f376a1b2c3d4`: tabela
      `links_cartao` e o CHECK `ck_event_payments_arquivo_ou_aviso`; `flask db upgrade` no espelho `manto_382`
- [x] T102 `app/models.py`: `LinkCartao`; CHECK novo em `EventPayment`. `app/constants.py`: origem
      `link_cartao`, origens sem arquivo, situações, pendências, validade, janela e faixa do repasse
- [x] T103 **`verify_382_link.py`** — cenários abaixo, com a operadora dublada; escrito agora e falhando por
      falta de `app/financeiro/link_cartao_ops.py`

## Phase 2: História 4 — gerar o link (P2)

- [x] T104 `app/integracoes/infinitepay_client.py`: `redirect_url` opcional e `parcelas_por_conta_do_vendedor`
      (envia `options.assured_installments`) em `criar_link_pagamento`, sem mudar as chamadas da loja
- [x] T105 `app/financeiro/link_cartao_ops.py`: `disponivel`, `validade`, `gerar` (valida → operadora → trava →
      valida → grava), `cancelar`, `serializar_do_evento`, `mensagem`
- [x] T106 `app/api/link_cartao_write.py` + import em `app/api/__init__.py`: `POST /api/events/<id>/links-cartao`
      e `POST /api/links-cartao/<id>/cancelar`
- [x] T107 `app/api/agenda_read.py`: bloco `links_cartao` e `link_cartao` no item de pagamento

## Phase 3: História 5 — o pagamento entra sozinho (P2)

- [x] T108 `app/calendar/cancel_ops.py` e `app/calendar/routes.py`: origem sem arquivo generalizada
- [x] T109 `link_cartao_ops.efetivar`: trava do grupo → trava do link → confere → lança → marca pago; pendências
- [x] T110 `app/marketing/virtuais_ops.py`: ramo do link em `processar_aviso`
- [x] T111 `app/notificacoes/notificacoes_ops.py`: `cartao.link_pago` e `cartao.link_a_conferir`
- [x] T112 `app/clientes/linha_do_tempo_ops.py`: rótulo do pagamento por link

## Phase 4: História 6 — o repasse (P3)

- [x] T113 `link_cartao_ops.links_do_repasse` e o ramo em `pix_ops.vincular`

## Phase 5: Tela

- [x] T114 `lib/linkCartao.ts`, `lib/agenda.ts` (tipos opcionais)
- [x] T115 `components/EventDetail/LinksCartao.tsx` (lista, diálogo de gerar, cancelar) e o painel de
      comprovantes (`FinanceiroSection.tsx`): botão, lista, item de pagamento por link

## Phase 6: Portões e documentação

- [x] T116 `verify_382_link.py` verde; `verify_382.py` (Entrega 1) segue 11/11
- [x] T117 `npm run typecheck`; `ruff check` nos tocados; `ruff format` só nos arquivos novos
- [x] T118 Tela aberta a 390 px e em tela larga, com a operadora dublada (skill `manto-conferir-tela`)
- [x] T119 Texto pelo Princípio XV
- [x] T120 Docs: `docs/01` (schema, §3, §4.3), `docs/02`, `docs/03` (entrada e índice), `docs/05` (quita a 157;
      registra o que criou), `docs/regras-de-negocio/` (agenda-e-eventos, financeiro, loja-virtual), duas notas
      em `docs/decisoes/` + índice, `scripts/indice_specs.py`
- [ ] T121 **Depende do dono**: gerar a chave de API no app da InfinitePay e cadastrar `INFINITEPAY_API_KEY` no
      `manto-backend` do Render (fora do horário: reinicia o backend)
- [ ] T122 **Depende do dono**: primeiro link real, de valor baixo, pago no cartão — o roteiro está no
      `quickstart.md` ("Antes de avisar a equipe")

## Cenários do `verify_382_link.py`

1. Sem chave de API: o detalhe do evento diz `disponivel: false` e a rota responde 409 `link_indisponivel`.
2. Gerar com a operadora dublada: 201, link "aguardando" com valor, validade e autor; a operadora recebeu
   `assured_installments: 0`, `single_payment: true`, `valid_until` e o valor em centavos; a chave não aparece
   em nenhuma resposta.
3. Dois toques (mesma `chave`): um link só.
4. Já existe link aguardando: 409 `link_aberto`; com `confirmar_outro`, o anterior é cancelado e o novo nasce.
5. Valor acima do que falta — **DEVE falhar** (400, `fields.valor`).
6. Evento cancelado — **DEVE falhar** (409 `cancelado`).
7. Papel sem permissão — **DEVE falhar** (403).
8. Operadora indisponível: 503 e nenhuma linha gravada. Trava de ambiente: 503 `travado`, nenhuma linha e
   nenhuma chamada.
9. Aviso com o segredo errado — **DEVE falhar** (404; nenhum lançamento; o link segue aguardando).
10. Aviso verdadeiro, reconsulta "pago" em 6x: um lançamento de origem `link_cartao`, pelo valor do link, na
    conta InfinitePay, sem arquivo; link "pago" com parcelas, valor pago e recibo; o que falta da venda diminui;
    sino para Comercial e Financeiro.
11. O mesmo aviso de novo: continua um lançamento só.
12. Reconsulta "não sei": nada lançado, aviso de volta à fila; "não pago": idem.
13. Valor pago menor que o do link: nada lançado, aviso divergente.
14. Link cancelado que é pago: lança e marca `pago_apos_cancelar`.
15. Repasse: Pix de "Prime Dreams" no valor do link pago vira `conta_propria` e não sugere a venda; um segundo
    Pix igual, com o link já usado, sugere a venda (o comportamento de antes).
16. Limpeza.

## Dependências

T101 → T102 → T103 → T104 → T105 → T106 → T107; T108 → T109 → T110; T111 e T112 em paralelo com T109; T113
depois de T109; T114 → T115 depois de T107; T116 a T120 no fim; T121 e T122 fora da branch.
