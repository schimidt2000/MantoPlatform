# Tasks: Menu lateral na ordem do fluxo e Início como caixa de entrada (367)

**Input**: artefatos em `/specs/367-menu-e-inicio/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md, data-model.md,
contracts/menu-e-filas.md, quickstart.md

**Verificação (OBRIGATÓRIA — constituição, Princípio VIII)**: `specs/367-menu-e-inicio/verify_367.py`
escrito na fase Foundational, antes do núcleo, falhando pelos motivos certos. Sem banco: a feature
não tem backend (plan.md, Rastreamento de complexidade).

**Organização**: por história da spec, cada uma implementável e verificável sozinha.

## Formato: `[ID] [P?] [Story] Descrição`

- **[P]**: pode rodar em paralelo (arquivos diferentes, sem dependência pendente)
- **[Story]**: US1 (menu), US2 (Início), US3 (busca, recolher, botão)

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp367` na branch `367-menu-e-inicio` (da `363-ponto-digital`), com `frontend/node_modules` e `.venv` ligados e `.specify/feature.json` apontando para `specs/367-menu-e-inicio`

## Phase 2: Foundational (bloqueia as histórias)

**⚠️ CRITICAL**: nenhuma história começa antes desta fase terminar.

- [x] T002 Escrever `specs/367-menu-e-inicio/verify_367.py` com os 9 cenários da spec: empacota com o esbuild o menu de antes (`git show c46ce20a:frontend/apps/internal/src/lib/navigation.tsx`) e o novo, mais `lib/filasDoInicio.ts`, roda no Node para a matriz de pessoas e compara no Python; pasta temporária `frontend/apps/internal/.verify_367/` apagada no `finally`
- [x] T003 Rodar o verify e guardar a primeira falha em `specs/367-menu-e-inicio/verify_367_primeira_falha.txt` (deve falhar porque `navigation.tsx` ainda não exporta `enderecosDoMenu`/`buscarNoMenu` e `filasDoInicio.ts` não existe)

**Checkpoint**: verify falhando pelos motivos certos.

---

## Phase 3: História 1 — Menu curto, na ordem do trabalho (Prioridade: P1) 🎯 MVP

**Objetivo**: cinco grupos na ordem do fluxo; páginas irmãs num item com abas; ninguém perde nem ganha página.

**Verificação da história (obrigatória)**: cenários 1, 2, 4 e 5 do `verify_367.py` em PASS; telas do quickstart (menu e `/orcamento`).

- [x] T004 [US1] Reescrever a configuração de `frontend/apps/internal/src/lib/navigation.tsx` conforme a tabela "Estrutura do menu" (grupo → item → aba), reaproveitando as funções de visibilidade de hoje; exportar `buildNavSections`, `abasDaPagina`, `acaoNovoEvento` e `enderecosDoMenu`; rótulos em caixa de frase (FR-001 a FR-004, FR-006 a FR-008, FR-014)
- [x] T005 [P] [US1] Criar `frontend/apps/internal/src/components/AbasDoModulo.tsx`: barra de abas com `NavLink`, `aria-current`, quebra de linha em tela estreita (FR-005, FR-013)
- [x] T006 [US1] Em `frontend/apps/internal/src/components/AppShell.tsx`, desenhar `<AbasDoModulo>` acima do `<Outlet/>` quando `abasDaPagina` devolver abas
- [x] T007 [P] [US1] Em `frontend/apps/internal/src/pages/ClientsListPage.tsx`, tirar os atalhos "Avaliações ›" e "Parceiros ›" do cabeçalho; "Pós-evento ›" e "Aniversários ›" ficam (FR-012)
- [x] T008 [US1] Rodar o verify (cenários 1, 2, 4, 5) e `cd frontend && npm run typecheck`

**Checkpoint**: menu novo com abas, paridade provada por pessoa.

---

## Phase 4: História 2 — Início como caixa de entrada (Prioridade: P1)

**Objetivo**: lista de filas à esquerda, uma fila aberta à direita; no celular, uma coisa de cada vez.

**Verificação da história (obrigatória)**: cenários 6, 7 e 8 do `verify_367.py` em PASS; telas do quickstart (`/` em tela larga e em 390×844).

- [x] T009 [P] [US2] Criar `frontend/apps/internal/src/lib/filasDoInicio.ts` (puro): `organizarFilas`, `filaPadrao`, `filaEfetiva` (FR-022, FR-024)
- [x] T010 [P] [US2] Dar a `frontend/apps/internal/src/components/SectorPanel.tsx` a prop opcional `fixo` (sempre aberto, cabeçalho sem botão), sem mudar o uso do Banco de Figurinos
- [x] T011 [P] [US2] Criar `frontend/apps/internal/src/components/home/ListaDeFilas.tsx`: faixas urgentes e pendentes, linha "Em dia", bloco "Consultar", fila atual marcada (FR-020, FR-022, FR-023, FR-013)
- [x] T012 [US2] Refazer a moldura de `frontend/apps/internal/src/pages/DashboardPage.tsx`: `?fila=` no endereço, lista + fila aberta, entradas novas (cancelados, PIX para conferir, PIX sem comprovante, desempenho, dispensados), esqueleto na silhueta nova, "Tudo em dia.", voltar "Filas" no celular; conteúdo dos painéis intacto; bloco do ponto no alto (FR-020 a FR-028)
- [x] T013 [US2] Remover `frontend/apps/internal/src/components/HomeOverview.tsx` (substituído pela lista) e conferir que nada mais o importa
- [x] T014 [US2] Rodar o verify (cenários 6, 7, 8) e o typecheck

**Checkpoint**: Início novo, sem área vazia ao lado de lista aberta.

---

## Phase 5: História 3 — Achar pelo nome e recolher o que não usa (Prioridade: P2)

**Objetivo**: campo "Ir para…", grupos recolhíveis lembrados, botão "Novo evento".

**Verificação da história (obrigatória)**: cenários 3 e 9 do `verify_367.py` em PASS; telas do quickstart (busca, recolher, gaveta em 390×844).

- [x] T015 [US3] Em `frontend/apps/internal/src/lib/navigation.tsx`, exportar `buscarNoMenu(user, termo)` (itens e abas visíveis, sem acento nem caixa, aba como "Item › Aba") (FR-009)
- [x] T016 [US3] Em `frontend/packages/ui/src/components/app-layout.tsx`, acrescentar `collapsible` em `NavSectionData`, `collapseStorageKey` e `navHeader` em `AppLayoutProps`: grupo recolhe ao clique no rótulo (`aria-expanded`), lembrança em `localStorage` com `try/catch`, grupo com item ativo sempre aberto (FR-010, FR-013; contrato em contracts/menu-e-filas.md)
- [x] T017 [US3] Em `frontend/apps/internal/src/components/AppShell.tsx`, preencher o `navHeader` com o campo "Ir para…" e o botão "Novo evento"; com texto, as seções viram "Resultados" (ou "Nenhuma página encontrada."); Enter abre o primeiro, Esc limpa, Ctrl+K/⌘K foca o campo visível (FR-008, FR-009, FR-011)
- [x] T018 [US3] Rodar o verify completo (9 cenários) e o typecheck

**Checkpoint**: as três histórias funcionam.

---

## Phase 6: Polimento e transversais

- [x] T019 Conferir as telas do `quickstart.md` §3 no Browser pane (tela larga e 390×844), com o texto lido pelo Princípio XV
- [x] T020 `ruff check specs/367-menu-e-inicio/verify_367.py`; gravar o resultado do verify em `specs/367-menu-e-inicio/verify_367_resultado.txt`
- [x] T021 [P] Nota de decisão `docs/decisoes/2026-11-30-abas-de-modulo-no-shell.md` (a linha no `docs/decisoes/README.md` entra no merge do lote: o índice nasce na 359, que ainda não está nesta branch)
- [x] T022 [P] `docs/02_MAPA_DE_PAGINAS_E_UX.md` (shell, menu, abas, Início) e `docs/00_MAPA_DO_SISTEMA.md` §5 (página irmã vira aba em `lib/navigation.tsx`)
- [x] T023 `docs/05_DIVIDA_TECNICA.md`: riscar a 146 no que é menu e registrar as dívidas novas; `docs/03_HISTORICO_MUTACOES.md`: entrada no topo e linha no índice
- [x] T024 Marcar a spec como "Implementada, sem merge" e commitar por caminho (`feat(367):`, `docs(367):`)
- [x] T025 Ajuste pedido pelo dono ao ver o menu (30/11): em `frontend/apps/internal/src/lib/navigation.tsx` a Agenda leva `destaque` e sai da lista (`itemEmDestaque`); em `frontend/apps/internal/src/components/AppShell.tsx` o botão do alto passa a ser a Agenda, com o "+" de "Novo evento" ao lado; cenário 4 do `specs/367-menu-e-inicio/verify_367.py` cobre os dois (FR-001, FR-008, FR-014)

## Dependências e ordem

- Phase 2 bloqueia tudo. US1 antes de US3 (a busca e os grupos usam a estrutura nova). US2 é
  independente de US1 e US3 (toca só o Início).
- T004 → T006, T015. T009, T010, T011 → T012 → T013.
- Paralelizáveis: T005 e T007 (com T004); T009, T010 e T011 entre si; T021 e T022.

## Estratégia

MVP = US1 (o menu já resolve a queixa original). US2 entra em seguida por ser decisão do dono para o
mesmo lote. US3 fecha: sem ela o menu funciona, mas juntar páginas em abas pede a busca. Um commit
por história, mais um de docs.
