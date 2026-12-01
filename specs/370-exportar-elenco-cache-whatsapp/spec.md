# 370 — WhatsApp e cachê no "Exportar elenco"

**Branch** `370-exportar-elenco-cache-whatsapp` · **Created** 2026-12-01 · **Status** em produção (01/12 ~14h15) · **Migration** nenhuma · Nível 2 (ajuste de tela na Agenda, um domínio)

## O pedido

O dono, em 01/12: "No botão exportar elenco preciso que coloque que dá para exportar o cachê e o número do
WhatsApp."

## O que muda

* O modal "Exportar elenco" (`frontend/apps/internal/src/components/EventDetail/EventHeader.tsx`) ganha duas
  caixas, desmarcadas por padrão, no fim da lista:
  - **WhatsApp**: `WhatsApp: +5511…`, os dígitos com DDI que o servidor já manda em `talent.whatsapp`
    (`Talent.whatsapp_number`). O "+" deixa o número discável e clicável para quem recebe o texto.
  - **Cachê**: `Cachê: R$ 200,00`, de `cache_value`, formatado por `@manto/money`.
* Pessoa sem telefone ou cargo sem cachê não ganha o pedaço na linha (mesma regra dos outros campos).
* A caixa **Cachê** só aparece para quem recebe o valor: Casting e Superadmin (`flags.show_casting`). A
  Comercial também abre o modal, mas o servidor não lhe manda `cache_value` (`_serialize_role`); para ela a
  caixa não aparece. O RBAC do servidor não muda.

## Verificação

* `specs/370-exportar-elenco-cache-whatsapp/verify_370.py` (somente leitura, contra espelho no head da `main`):
  o detalhe do evento traz WhatsApp e cachê batendo com o banco para Casting e Superadmin, e **não** traz
  `cache_value` para Comercial e Figurino (cenários que devem falhar o acesso). 6/6 no `manto_363b`.
* Tela aberta no Browser pane (evento 1544 do espelho): como Casting, o texto sai com
  `— WhatsApp: +55… — Cachê: R$ 200,00`; como Comercial, a lista de campos termina em "WhatsApp", sem "Cachê".
* `npm run typecheck` limpo nas três SPAs.

## Fora de escopo

* Cachê de viagem (`travel_cache`), transporte e teto: o pedido foi o cachê.
* Mostrar o cachê para a Comercial: muda o RBAC do dinheiro do casting e pede decisão do dono.
