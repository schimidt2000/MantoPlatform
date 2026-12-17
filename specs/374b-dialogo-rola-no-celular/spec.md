# 374b — Diálogo alto não rolava no celular (Hora extra no dia do evento)

**Branch**: `374b-dialogo-rola-no-celular` · **Created**: 2026-12-17 · **Status**: pronta na branch, sem merge ·
**Migration**: nenhuma

> Nível 2, hotfix da 374. Só front-end (`@manto/ui`), sobe só o `manto-frontend`, sem queda.

## O pedido

O dono, em 17/12/2026, com print do celular: na "Hora extra no dia do evento" não dá para descer. Com
cinco pessoas no elenco, o total e o botão de confirmar ficam abaixo da tela. "Isso já aconteceu algumas
vezes antes": pediu também que a solução fique registrada nos documentos sempre consultados.

## A causa

O `DialogContent` do `@manto/ui` (212) deixava a rolagem num `div fixed overflow-y-auto` EM VOLTA do
painel. O Radix Dialog trava a página com `react-remove-scroll`, que só deixa o toque rolar um elemento
de DENTRO do `DialogPrimitive.Content`. No mouse o container rolava; no dedo, o gesto era engolido.
Os casos anteriores foram remendados diálogo a diálogo com `max-h-[85vh] overflow-y-auto` no próprio
`DialogContent` (239, Figurino, Formulários, Fila 3D, Post de marketing), o que funciona justamente por
pôr a rolagem dentro do `Content` — mas cada diálogo novo nascia com o defeito.

## O que muda

- `packages/ui/src/components/dialog.tsx`: o painel ganha, por padrão,
  `max-h-[calc(100dvh-2rem)] overflow-y-auto overscroll-contain`. Vale para todo diálogo do sistema
  (os três SPAs). Quem já passava `max-h-[85vh]` continua igual (o `cn` resolve o conflito a favor
  de quem chama).
- Regra registrada onde sempre se lê: `docs/00` §6 item 16 e um ponteiro no `CLAUDE.md` §5.

## Verificação

- Página temporária com o `Dialog` real do `@manto/ui` e conteúdo de ~1.600 px, aberta no Chromium em
  iPhone 13 (toque emulado), quatro deslizadas de dedo por eventos de toque do CDP:
  - painel no formato antigo (rolagem fora do `Content`): botão do fim segue em y = 1541 numa tela de
    664 px — **reproduz o defeito**;
  - painel novo: botão em y = 583, visível.
- `npm run typecheck` das três SPAs limpo. A página temporária foi apagada antes do commit.
- Não conferido: a própria tela da Hora extra num iPhone de verdade.

## Fora de escopo

- Remover os `max-h-[85vh]` que já existem nos diálogos (são inofensivos; seria refatoração lateral).
- O `Modal.tsx` do internal (não é Radix; já rola dentro do painel).
