# 394 — A abertura da luminária toca no iPhone; vídeos prontos recolhem

**Branch**: `394-luminaria-abertura-e-videos-recolhidos` (da `main`) · **Created**: 2026-12-18 ·
**Status**: pronta na branch · **Migration**: nenhuma · **Nível**: 2 (correção, só front-end)

## O pedido

"Pessoas que estão abrindo o link do presente, das tags, não estão recebendo o vídeo que era para
abrir a primeira vez." E, na mesma correção: a página dos presentes (aba **Vídeos** de `/3d/tags`)
"está muito bagunçada": o que já tem vídeo e não pede mais nada deve recolher numa lista que se
expande, como a estética do sistema.

## Causa

O vídeo de abertura (297) só montava depois que a capa terminava de sair (`AnimatePresence
mode="wait"`, ~220 ms), e o `play()` rodava num callback ref, fora do toque. O Chrome aceita
(a ativação do toque dura 5 s); o Safari do iPhone recusa vídeo com som fora do gesto. A recusa era
engolida e a cliente via um quadro parado. Prova: com `play()` recusado fora do clique, a produção
registra a chamada fora do toque; a versão nova, dentro dele.

Agravante: falha de carregamento (`onError`) marcava a abertura como vista para sempre naquele
aparelho.

## O que muda

- `apps/public/src/pages/NfcPage.tsx`: capa e abertura viram uma cena só; o `<video>` já existe
  escondido na capa e o `play()` sai dentro do toque em "Tocar para abrir". Se o navegador recusar
  com som, toca mudo com o botão "Ativar o som"; se recusar tudo (modo economia), um botão grande
  "Tocar o vídeo" sobre o vídeo. `onError` volta ao menu sem marcar a abertura como vista.
- `apps/internal/src/components/nfc/NfcVideosPanel.tsx`: tag com vídeo **pronto** e recados lidos
  vai para "Prontos", recolhida, uma linha por evento (data, acessos, nº de vídeos) que expande
  para os players (`AccordionRow`). Preparando, falhou e recado novo continuam abertos em cima.
  A busca abre os grupos encontrados.

## Verificação

- `npm run typecheck` (três SPAs) limpo.
- Página pública em 375×812 contra a API pública de produção, com `play()` patchado para só
  aceitar dentro do clique: abre com som, termina e cai no menu; com tudo recusado, aparece
  "Tocar o vídeo" e o toque toca com som. A mesma patch na produção atual registra o `play()` fora
  do toque.
- Aba Vídeos com 9 tags simuladas: atenção em cima, "Prontos" recolhido com 3 eventos, expande;
  a seção cabe em 375 px.
- Não conferido: iPhone de verdade.

## Fora de escopo

- A faixa de números do topo da aba Vídeos estoura 375 px (já era assim).
- Lembrança "uma vez por aparelho" da abertura segue global (decisão da 297).
