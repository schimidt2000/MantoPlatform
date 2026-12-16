# Pesquisa — 385 barra de ícones embaixo no celular

Lido no código em 10/12/2026, sobre a `main` `efaaf1cd`.

## O que existe hoje

- `AppLayout` (`frontend/packages/ui/src/components/app-layout.tsx`) desenha a sidebar (lg+), a barra
  de cima do celular (☰ + `mobileTitle` + `headerActions`) e a gaveta (framer-motion). Só o
  `AppShell` do interno o usa.
- O `AppShell` (`apps/internal/src/components/AppShell.tsx`) passa a busca "Ir para…" e o destaque da
  Agenda e do "+" por `navHeader`, o rodapé (troca de papel, tema, Sair) por `footer`, o sino por
  `headerActions`. Ele não passa `mobileTitle`, então o celular mostra "Manto" fixo.
- `navigation.tsx` já tem as funções puras: `buildNavSections`, `itemEmDestaque`, `acaoNovoEvento`,
  `linhasDoMenu`, `enderecosDoMenu` e `buscarNoMenu`. O `verify_367.py` já empacota esse arquivo com
  o esbuild.
- O portal (`apps/portal/src/components/PortalShell.tsx`) já tem barra inferior própria: 4 `NavLink`,
  `NavBadge` e `pb-[env(safe-area-inset-bottom)]`.
- Os dois `index.html` declaram `width=device-width, initial-scale=1.0`, **sem** `viewport-fit=cover`.
- Elementos fixos no pé da tela no interno: `PagamentosPage` (fixed bottom-0),
  `RodapeDaConferencia` (sticky bottom-0), `OrcamentoConfigPrecosPage` (sticky bottom-0) e
  `CatalogBulkActionBar` (fixed bottom-4).
- `@manto/ui` já depende de `@radix-ui/react-dialog` e de framer-motion.

## Decisões

### R1. Uma peça só em `@manto/ui`: `BarraInferior`

- **Decisão**: componente novo `BarraInferior` em `packages/ui`, sem conhecer o router. Ele recebe
  itens `{key, label, icon, href?, onSelect?, active, badge?}` e um `renderLink`, como o
  `AppLayout`. O interno e o portal usam a mesma peça.
- **Por quê**: o FR-014 pede o mesmo visual nos dois apps. O pacote de UI já é o lugar das peças
  compartilhadas (Princípio I), e o padrão `renderLink` já existe.
- **Alternativas**: copiar a barra do portal para o interno (duas cópias divergem); levar o router
  para o pacote (o `AppLayout` evita isso de propósito).

### R2. O "Mais" é a gaveta de hoje, agora em folha de baixo

- **Decisão**: no celular, o `AppLayout` troca a gaveta lateral por uma folha que sobe de baixo
  (`FolhaDeBaixo`, Radix Dialog com framer-motion e `drag="y"` para fechar arrastando). O conteúdo é
  o mesmo `sidebarInner(false)`. Abre pelo item "Mais" da barra.
- **Por quê**: a folha reaproveita os grupos, as abas, o rodapé e a lembrança de grupos recolhidos
  sem duplicar nada (FR-008). O Radix já dá o foco preso, o Esc e o `aria-modal`.
- **Alternativas**: biblioteca `vaul` (dependência nova para o que o Radix e o framer-motion já
  fazem); manter a gaveta lateral atrás do "Mais" (contraria o pedido de tirar a barra lateral).

### R3. Buscar = a busca de hoje em tela cheia

- **Decisão**: `AppLayout` ganha o estado `buscaAberta`. No celular, "Buscar" abre uma camada de tela
  cheia que desenha o `navHeader` do app (o campo "Ir para…") e a lista de resultados, que é o mesmo
  `sections` filtrado que o `AppShell` já entrega quando há texto. O foco vai para o
  `input[data-busca-menu]` ao abrir.
- **Por quê**: a busca, o Enter e o Esc já existem no `AppShell` (FR-007). Basta mudar onde ela é
  desenhada no celular.
- **Alternativa**: abrir a folha do "Mais" com o foco no campo. Funciona, mas a lista de grupos
  aparece antes do teclado e a pessoa vê dois passos.

### R4. O atalho do papel é uma função pura em `navigation.tsx`

- **Decisão**: `barraDoCelular(user, pathname)` devolve os itens da barra. Início e Agenda saem das
  linhas do menu, o atalho sai de `ATALHO_POR_PAPEL` (ordem = precedência), filtrado por
  `linhasDoMenu(user)` (FR-004). "Mais" acende quando nenhum outro acende. `tituloDaPagina(user,
  pathname)` devolve o rótulo da linha ativa, para a barra de cima.
- **Por quê**: a regra fica onde mora a de visibilidade, e o verify a testa do mesmo jeito que o
  `verify_367`.
- **Atalho e chave do menu**: Superadmin e Comercial → `novo-evento` (via `acaoNovoEvento`);
  Financeiro → `pagamentos`; Casting → `talents`; Figurino → `figurinos`; Marketing →
  `marketing-painel`; Artista 3D → `3d-fila`; Revendedor → `educamanto`; Ensaio → nenhum.

### R5. Área segura do iPhone

- **Decisão**: acrescentar `viewport-fit=cover` à meta viewport dos dois `index.html`. A barra usa
  `pb-[env(safe-area-inset-bottom)]` e a barra de cima usa `pt-[env(safe-area-inset-top)]`. O wrapper
  do celular usa `pl/pr-[env(safe-area-inset-left/right)]` para o iPhone deitado.
- **Por quê**: sem `viewport-fit=cover` o iOS devolve 0 em `env(safe-area-inset-bottom)`, e o
  `pb-[env(...)]` que o portal e a `PagamentosPage` já usam hoje não tem efeito nenhum (FR-009).
- **Risco**: com `cover` e o iPhone deitado, o conteúdo pode entrar sob o entalhe. O padding lateral
  cobre isso, e a conferência de tela inclui a tela deitada (844×390). A barra de status segue a
  padrão (sem `black-translucent`), então o topo não muda.

### R6. Espaço da barra como variável CSS

- **Decisão**: quando a barra está visível, o `AppLayout` põe `--barra-inferior: calc(4rem +
  env(safe-area-inset-bottom))` no wrapper, e o `<main>` ganha esse padding embaixo. Os quatro
  elementos fixos do rodapé trocam `bottom-0` / `bottom-4` por `bottom-[var(--barra-inferior,0px)]`
  (+ o respiro que já tinham). No lg+ a variável vale 0.
- **Por quê**: um valor só, e páginas futuras com rodapé fixo sabem a quem seguir (FR-010).

### R7. Teclado aberto

- **Decisão**: um hook `useTecladoAberto` em `@manto/ui` considera o teclado aberto quando o
  `visualViewport.height` fica abaixo de 75% do `innerHeight`. Com o teclado aberto, a barra sai
  (`translate-y-full`) e o `--barra-inferior` volta a 0. Sem `visualViewport`, considera fechado.
- **Por quê**: no iOS, um `position: fixed` no pé da tela fica flutuando sobre o teclado (FR-015).
  Escutar o foco nos campos erraria com o teclado físico do iPad.

### R8. Tema e contraste

- **Decisão**: a barra usa `bg-panel`, `border-line` e `text-muted` / `text-accent` (os tokens do
  portal), que já invertem no tema escuro. O rótulo fica em `text-[11px]` (mínimo da casa nos rótulos
  do menu, como `SECTION_LABEL_CLASS`) e `font-medium`. O item ativo tem ícone e rótulo em
  `text-accent` e `aria-current="page"`.
- **Movimento**: a troca de folha e o sumiço com o teclado respeitam `useReducedMotion`
  (Princípio XI).
