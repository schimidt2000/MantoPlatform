---
data: 2026-12-23
situacao: vigente
feature: "385b"
dominio: arquitetura
---

# O teclado do celular tem uma medição só, e a superfície encolhe até a área livre

## Contexto

O dono relatou que, na busca do celular, o teclado escondia o que se digitava. No iPhone o teclado cobre a
página sem encolhê-la, então `100dvh`, `inset-0` e `bottom-0` mentem enquanto ele está aberto. Folha de
baixo, busca, diálogos e listas de sugestão tinham o mesmo defeito, cada um no seu canto.

## Decisão

- `packages/ui/src/lib/teclado.ts` é o único lugar que lê `visualViewport` para o teclado. Ele publica
  `data-teclado`, `--area-visivel` e `--area-topo` no `<html>`.
- Superfície presa à tela usa as classes do `teclado.css` e encolhe até a área livre; o campo não se move.
- Lista flutuante de sugestões usa `useListaVisivel` (encolhe; sem espaço embaixo, abre para cima).

## Alternativas descartadas

- **Só empurrar a página para cima** — o campo aparece, os resultados continuam cobertos.
- **`interactive-widget=resizes-content` no viewport** — resolve no Android; o Safari do iPhone, que a
  equipe usa, não oferecia suporte.
- **Biblioteca de posicionamento (Floating UI)** — dependência nova para uma lista que só precisa de altura
  e lado; não resolveria folha nem diálogo.

## Consequências

- Camada, folha ou lista nova que tenha campo precisa da classe ou do hook (`docs/00` §6).
- O Browser pane não tem teclado virtual: quem prova é o `verify_385b.mjs`, que o simula.

## Fontes

- `docs/03`, entrada 385b · `specs/385b-teclado-no-celular/spec.md`
