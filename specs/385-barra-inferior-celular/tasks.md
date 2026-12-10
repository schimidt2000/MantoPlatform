# Tasks: 385 — no celular, o menu vira uma barra de ícones embaixo

**Input**: `specs/385-barra-inferior-celular/` (spec, plan, research, data-model, contracts/ui.md,
quickstart)

**Verificação**: `specs/385-barra-inferior-celular/verify_385.py`, sem banco (esbuild + Node, como o
`verify_367.py`; ver plan §Rastreamento de complexidade). Ele é escrito na fase Foundational, ANTES
do núcleo, e nasce falhando por falta de `barraDoCelular`, `atalhoDoPapel` e `tituloDaPagina`.

## Formato: `[ID] [P?] [Story] Descrição`

---

## Phase 1: Setup

- [x] T001 [P] Acrescentar `viewport-fit=cover` à meta viewport em `frontend/apps/internal/index.html` (R5)
- [x] T002 [P] Acrescentar `viewport-fit=cover` à meta viewport em `frontend/apps/portal/index.html` (R5)

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T003 **`specs/385-barra-inferior-celular/verify_385.py`** — copiar o esqueleto do `verify_367.py`
  (esbuild de `src/lib/navigation.tsx` para `.verify_385/`, executar no Node, matriz de pessoas com 11
  combinações de papéis × "Ver como" × 16 sinalizadores) e implementar os cenários 1 a 8 da spec:
  1. Início/Agenda presentes sempre que `linhasDoMenu` os tem.
  2. Buscar (`acao: "buscar"`) e Mais (`acao: "mais"`) sempre presentes.
  3. Item ativo: `/events/123` → agenda; `/financeiro/pagamentos` → atalho do Financeiro; `/admin/logs` → mais; no máximo um ativo.
  4. Papel único → atalho da tabela do `data-model.md`.
  5. Precedência: Comercial+Financeiro → novo-evento; Superadmin "Ver como" Figurino → figurinos; Ensaio → nenhum (4 itens).
  6. Todo href do atalho ⊂ `enderecosDoMenu(user)` ∪ {`/events/new` quando `acaoNovoEvento`}; caso de controle: injeta Casting→Pagamentos e EXIGE que a checagem acuse (deve falhar).
  7. Conteúdo do Mais = `buildNavSections` (mesmo `navigation.tsx`, o shell não filtra nada).
  8. `tituloDaPagina`: `/` → "Início", `/agenda` → "Agenda", rota desconhecida → "Manto".

  Limpa `.verify_385/` no `finally`. Rodar e confirmar que falha pelos motivos certos (export ausente).
- [x] T004 [P] `useTecladoAberto` em `frontend/packages/ui/src/lib/use-teclado-aberto.ts` (visualViewport < 75% do innerHeight; sem visualViewport = false; limpa os listeners) (R7)
- [x] T005 [P] `BarraInferior` em `frontend/packages/ui/src/components/barra-inferior.tsx`, conforme `contracts/ui.md`: `<nav aria-label="Navegação principal">` fixa no pé, `bg-panel border-t border-line`, `pb-[env(safe-area-inset-bottom)]`, itens com largura igual, alvo ≥ 44 px (min-h-[56px]), ícone h-6 + rótulo `text-[11px] font-medium`, ativo em `text-accent` com `aria-current="page"`, badge (≤0 some, >9 "9+", `bg-red text-on-color`), `escondida` → `translate-y-full` com framer-motion e `useReducedMotion` (R1, R8)
- [x] T006 [P] `FolhaDeBaixo` em `frontend/packages/ui/src/components/folha-de-baixo.tsx`: Radix Dialog (Overlay `bg-black/50`, Content preso ao pé, `max-h-[85dvh]`, cantos de cima arredondados, alça visual), framer-motion `drag="y"` com `dragConstraints={{top:0}}`, fechando se arrastar > 120 px ou velocidade > 500; `Dialog.Title` sr-only; `useReducedMotion` zera a animação (R2)
- [x] T007 Exportar `BarraInferior`, `ItemDaBarra`, `FolhaDeBaixo` e `useTecladoAberto` em `frontend/packages/ui/src/index.ts`
- [x] T008 Funções puras em `frontend/apps/internal/src/lib/navigation.tsx`: `ATALHO_POR_PAPEL`, `atalhoDoPapel(user)`, `barraDoCelular(user, pathname)` e `tituloDaPagina(user, pathname)`, conforme `contracts/ui.md` e `data-model.md`. O ativo de cada item reusa o `isActive` das linhas do menu; o do Mais = nenhum outro ativo e não estar buscando.

**Checkpoint**: `verify_385.py` verde nos cenários 1–8; `npm run typecheck` limpo.

---

## Phase 3: História 1 — Navegar pelo sistema interno com o polegar (P1) 🎯 MVP

**Verificação da história (obrigatória)**: cenários 1 a 3 do `verify_385.py`; tela em 390×844 e 1280×800.

- [x] T009 [US1] `AppLayout` (`frontend/packages/ui/src/components/app-layout.tsx`): props opcionais `barraInferior` e `buscaCelular` (contrato). Com `barraInferior`: some o botão ☰; a gaveta lateral dá lugar à `FolhaDeBaixo` com `sidebarInner(false)` (estado `maisAberto`); renderiza `BarraInferior` com `className="lg:hidden"`; o wrapper ganha `--barra-inferior: calc(4rem + env(safe-area-inset-bottom))` abaixo de lg (0 com o teclado aberto, 0 no lg+) e o `<main>` ganha `pb-[var(--barra-inferior)]`; `pl/pr-[env(safe-area-inset-left/right)]` abaixo de lg. O `closeDrawer` fecha a folha e a busca, e o efeito do Esc/lg+ vale para as duas. Sem a prop, o comportamento é o de hoje.
- [x] T010 [US1] `AppShell` (`frontend/apps/internal/src/components/AppShell.tsx`): monta `barraInferior` a partir de `barraDoCelular(user, pathname)`, com ícones por `key` (Home, CalendarDays, ícone do atalho, Search, Menu) e `onSelect` para buscar/mais; `renderLink` com `Link` que limpa a busca.
- [x] T011 [P] [US1] Rodapés fixos acima da barra: `frontend/apps/internal/src/pages/PagamentosPage.tsx` (`bottom-[var(--barra-inferior,0px)]`; o `pb` de área segura vale só sem a barra: `lg:pb-[...]` → conferir), `frontend/apps/internal/src/components/conferencia/RodapeDaConferencia.tsx`, `frontend/apps/internal/src/pages/OrcamentoConfigPrecosPage.tsx` (sticky `bottom-[var(--barra-inferior,0px)]`) e `frontend/apps/internal/src/components/CatalogBulkActionBar.tsx` (`bottom-[calc(var(--barra-inferior,0px)+1rem)]`).
- [x] T012 [US1] Conferir a tela (skill `manto-conferir-tela`): Superadmin em 390×844 (barra, ativo na Agenda dentro de um evento, página longa até o fim, Pagamentos e calculadora) e 1280×800 (sidebar idêntica).

---

## Phase 4: História 2 — O atalho do meio é o trabalho de cada papel (P1)

**Verificação da história (obrigatória)**: cenários 4 a 6 do `verify_385.py` (o 6 com o controle pego); tela "Ver como".

- [x] T013 [US2] Ícones do atalho no `AppShell` por chave (`novo-evento` → Plus, `pagamentos` → WalletCards, `talents` → Users, `figurinos` → Shirt, `marketing-painel` → Megaphone, `3d-fila` → Printer, `educamanto` → o ícone do item EducaManto no menu), em `frontend/apps/internal/src/components/AppShell.tsx`.
- [x] T014 [US2] Conferir na tela, em 390×844: "Ver como" Casting → Talentos; Figurino → Figurinos; Ensaio → 4 ícones sem buraco.

---

## Phase 5: História 3 — Achar qualquer tela pela lupa e pelo "Mais" (P1)

**Verificação da história (obrigatória)**: cenários 7 e 8 do `verify_385.py`; tela (abrir e fechar a folha; busca "pagam").

- [x] T015 [US3] Busca em tela cheia no `AppLayout`: estado `buscaAberta`; camada `fixed inset-0 z-50 bg-sidebar-bg` abaixo de lg, com `pt-[env(safe-area-inset-top)]`, botão "Fechar busca", `navHeader(fechar)` e a `SidebarNav` com `sections` (que o app já troca por resultados quando há texto); ao abrir, foca o `input[data-busca-menu]` visível. Em `frontend/packages/ui/src/components/app-layout.tsx`.
- [x] T016 [US3] No `AppShell`, fechar a busca do celular limpa o texto, e escolher um resultado ou dar Enter fecha a camada (o `fecharGaveta` já passado ao `navHeader` cobre). Em `frontend/apps/internal/src/components/AppShell.tsx`.
- [x] T017 [US3] Conferir na tela: Mais abre de baixo com os grupos, as abas e o rodapé; fecha tocando fora, com Esc, arrastando e escolhendo um item. Buscar "pagam" → Pagamentos.

---

## Phase 6: História 4 — A barra de cima fica mais fina e guarda o sino (P2)

- [x] T018 [US4] Barra de cima do celular no `AppLayout`: com `barraInferior`, altura `h-12`, sem ☰, `pt-[env(safe-area-inset-top)]` (com a altura somada), título `truncate` e `headerActions` à direita. Em `frontend/packages/ui/src/components/app-layout.tsx`.
- [x] T019 [US4] `AppShell` passa `mobileTitle={tituloDaPagina(user, pathname)}`. Em `frontend/apps/internal/src/components/AppShell.tsx`.

---

## Phase 7: História 5 — Portal do Artista com a mesma barra (P2)

- [x] T020 [US5] `PortalShell` (`frontend/apps/portal/src/components/PortalShell.tsx`) passa a usar `BarraInferior` com os 4 destinos e os contadores de hoje (badge); `NavLink` no `renderLink`, com ativo pelo `useLocation`; `main` com `pb-[calc(4rem+env(safe-area-inset-bottom))]`; header com `pt-[env(safe-area-inset-top)]`; o `NavBadge` local sai.
- [x] T021 [US5] Conferir o portal em 390×844 com um convite pendente (contador em Convites). *(Conferido sem convite: semear convite é proibido pelo CLAUDE.md §4; o contador é o mesmo cálculo de antes, movido para a `BarraInferior`. Fica na dívida 289.)*

---

## Phase 8: Polimento e transversais

- [x] T022 `cd frontend && npm run typecheck`; `ruff check specs/385-barra-inferior-celular/verify_385.py`
- [x] T023 Conferência em 844×390 (deitado) e no tema escuro; nenhuma rolagem lateral em 390 *(O entalhe e o teclado virtual não se simulam no Browser pane: dívida 289.)*
- [x] T024 [P] Nota de decisão `docs/decisoes/2026-12-10-barra-inferior-no-celular.md` (modelo `docs/templates/decisao.md`) + linha em `docs/decisoes/README.md`
- [x] T025 [P] `docs/02_MAPA_DE_PAGINAS_E_UX.md`: shell do celular (barra, Mais, Buscar, atalho por papel) e portal
- [x] T026 `docs/03_HISTORICO_MUTACOES.md`: entrada no topo + linha do índice, com link para a nota de decisão; `PYTHONUTF8=1 python scripts/indice_specs.py`

---

## Dependências e ordem

- T001–T002 livres. T003 antes de T008 (o verify nasce falhando). T004–T006 em paralelo; T007 depois deles.
- US1 (T009–T012) depende da Foundational. US2 e US3 dependem de T009/T010. US4 depende de T009. US5 depende só de T005/T007.
- Polimento por último.

## Paralelo

- T004, T005, T006 (arquivos distintos em `@manto/ui`).
- T011 junto com T013 depois de T010; T020 pode correr em paralelo com US2–US4.

## Estratégia

- MVP = Setup + Foundational + US1–US3 (os três P1 juntos formam a navegação completa). US4 e US5
  fecham a entrega. Merge e push só quando o dono pedir; é só front-end, sobe sem queda.
