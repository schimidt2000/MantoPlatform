# 372 — Loja entre uma edição e outra: "Novas datas em breve"

**Branch** `372-loja-novas-datas-em-breve` · **Created** 2026-12-05 · **Status** em produção (05/12 ~18h15) · **Migration** nenhuma · Nível 2 (ajuste de tela na loja virtual, um domínio, só frontend)

## O pedido

O dono, em 05/12: a chamada com o Papai Noel não vendeu. "Pode fechar a página por enquanto. […] se alguém
entrar no link, deixa algo como novas datas em breve, acompanhe no Instagram […] Próxima data, próximo tema
[…] Deixa bem legal essa página quando a pessoa cair no Alô. Mostra que já rolou esse do Papai Noel." A única
venda paga era um teste dele (pedido 9): "pode cancelar ela", sem devolução.

## O que muda

* **Página nova, `EntreTemporadas`** (`frontend/apps/public/src/components/loja/EntreTemporadas.tsx`): "Alô ·
  Novas datas em breve", o que é o Alô em uma frase, "Próximo tema" e "Próxima data" como "Em breve", o
  Instagram `@mantoproducoes` como caminho principal, "Como é uma chamada do Alô" em três passos e a edição de
  Natal de 2026 em "Já passou pelo Alô", com o selo "Edição encerrada". WhatsApp no fim. O texto mora em
  `ENTRE_TEMPORADAS` (`lib/lojaTema.ts`).
* **`/v` (raiz de `alo.*`)**: sem campanha publicada, mostra `EntreTemporadas` no lugar da landing do Papai
  Noel, que seguia vendendo a chamada com "A agenda do Papai Noel abre em breve". Enquanto a vitrine carrega,
  nenhuma das duas aparece (esqueleto). Com campanha publicada, a landing da estação volta como era.
* **`/v/:slug` de campanha fechada (410)**: a mesma página, com "As reservas desta edição estão encerradas."
  no topo, no lugar de "As reservas estão fechadas por enquanto". O 404 não muda.
* **Prévia de link** (`frontend/server.js`, `OG_SOURCES.loja`): título "Alô: novas datas em breve", descrição
  nova e **sem imagem**, porque a arte `og-natal.jpg` diz "Reservas abertas para o Natal".
* **O texto descreve a oferta, não um resultado.** A edição de Natal aparece como encerrada; a página não diz
  que chamadas aconteceram.

## Feito em produção (05/12, fora do código)

* Campanha `papai-noel` (id 1) pausada por `virtuais_ops.alterar_status` no Shell do `manto-backend`: a API
  pública responde 410 e a vitrine sai vazia.
* Pedido 9 (vídeo, R$ 70, teste do dono em 23/11) desfeito por
  `specs/310-pagamento-loja-virtual/limpar_venda_teste.py --pedido 9 --forcar --execute`: pedido `cancelado`,
  evento 1551 e o do Google removidos, nenhuma devolução aberta. O script não devolve a vaga de vídeo;
  `recorded_sold` foi de 1 para 0 à mão, com `AuditLog` (dívida 270).
* Anúncio da Meta `LOJA · Alô Papai Noel` pausado. No Google não havia campanha da loja.

## Verificação

* Tela aberta em viewport de celular (Playwright, 390 px e 320 px), com a API da loja no estado da produção
  (vitrine vazia, campanha 410): `/v`, `/v/papai-noel?origem=meta` e `/v/nao-existe`. Sem rolagem lateral;
  título da aba "Alô · Manto Produções" nas duas primeiras; o 404 segue com o texto antigo.
* `npm run typecheck` limpo nas três SPAs.
* Sonda em produção depois de pausar: `GET /api/virtuais/campanhas/papai-noel` → 410;
  `GET /api/virtuais/vitrine` → `{"campanhas": []}`.
* Sem `verify_372.py`: nenhuma linha do backend mudou.

## Fora de escopo

* Lista de espera ou "avise-me" com cadastro: pede campo novo, aceite (LGPD) e endpoint.
* Arte nova para a prévia de link (dívida 269).
* Apagar `AnuncioPapaiNoel.tsx` da luminária (dívida 237): com a campanha pausada o cartão já não aparece.
* Tema e paleta da próxima edição: troca-se `lojaTema.ts` quando ela existir.
