# 385b — O teclado do celular não esconde mais o que se digita ou procura

**Branch**: `385b-teclado-no-celular` · **Created**: 2026-12-23 · **Status**: em produção desde 23/12/2026 ·
**Migration**: nenhuma

> Nível 2, hotfix da 385. Só front-end, sobe só o `manto-frontend`, sem queda.

## O pedido

O dono, em 23/12/2026: ao apertar a busca no celular o teclado abre e o que se digita e procura fica atrás
dele. "Isso não pode acontecer de forma alguma no celular." Pediu a revisão de todos os momentos de texto e
uma solução de prática consolidada de mercado.

## A causa

No iPhone (e no Chrome do Android) o teclado cobre a página sem encolhê-la: `100dvh`, `inset-0` e `bottom-0`
seguem medindo a tela inteira. O sistema só usava essa informação para esconder a barra de ícones.

- **"Mais"**: a folha é presa ao pé e media pelo conteúdo. Cada letra diminuía os resultados, a folha
  encolhia e o campo descia para trás do teclado. É a queixa.
- **"Buscar"**: a lista rolava até um fim que ficava atrás do teclado.
- **Diálogos e janelas**: centralizados na tela inteira; botão do fim e campos de baixo cobertos.
- **Listas de sugestão** (cliente, personagem, orçamento, pré-contrato, tags, endereço, todo `Combobox`):
  abriam para baixo, atrás do teclado.
- **Letra de 14 px nos campos**: o iPhone dá zoom na página ao focar e a tela fica cortada dos lados.

## O que muda

- `packages/ui/src/lib/teclado.ts`: a única medição (`visualViewport`), publicada no `<html>` como
  `data-teclado`, `--area-visivel` e `--area-topo`. Liga no `main.tsx` das três SPAs.
- `packages/ui/src/teclado.css`: a superfície encolhe até a área livre, com o campo parado no topo
  (`teclado-camada`, `teclado-painel`, `teclado-folha`, `teclado-tela`). Com o teclado aberto, a folha do
  "Mais" vai ao tamanho cheio e esconde marca e rodapé. Campo de texto com 16 px no toque.
- `useListaVisivel`: a lista cabe entre o campo e o teclado; sem espaço embaixo, abre para cima.
- Campo que ainda assim ficar coberto é rolado para a área livre.
- Computador: nada muda.

## Verificação

- `node specs/385b-teclado-no-celular/verify_385b.mjs`: teclado do iOS simulado em 390×844 (cobre 336 px sem
  encolher a janela). Nove cenários, cada um repetido com a correção muda, em que TEM de falhar.
- `verify_385` verde; typecheck e build das três SPAs limpos.
- **Não conferido**: iPhone e Android de verdade (dívida 324). A tela de Conversas foi provada numa
  bancada com a mesma classe, não com uma conversa aberta.

## Fora de escopo

- A busca geral da 395 (branch sem push) traz um ajuste próprio, só da camada "Buscar". No merge, fica a
  classe `teclado-camada` e o `useEffect` de `visualViewport` do `app-layout.tsx` dela sai.
