# Tasks: Catálogo e licença juntos (365)

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp365`, espelho `manto_364`, `.specify/feature.json`
- [x] T002 Investigar as 191 fotos (causa, cópias, galeria) e ler as 77 galerias → `app/admin/dados/fotos_recuperadas.json`

## Phase 2: Foundational

- [x] T003 `specs/365-catalogo-e-licenca-juntos/verify_365.py` (13 cenários; o 4 e o 12 DEVEM falhar)

## Phase 3: História 1 — licença dentro do catálogo (P1)

- [x] T004 [US1] Campos e filtros de licença em `app/api/admin_catalogo_read.py` (`catalog_lote_ops.filtrar_itens`)
- [x] T005 [US1] `marcar_licenca_em_lote` em `app/marketing/comando_ops.py` e `POST /api/marketing/temas-licenca/lote`
- [x] T006 [US1] `components/catalogo/LicencaDosTemas.tsx` (lista e filtros compartilhados); `MarketingTemasPage` redireciona o Superadmin
- [x] T007 [US1] Visão "Licença", filtros, selo e ações de licença em `AdminCatalogoListPage`, `CatalogCardGrid`, `CatalogBulkActionBar`
- [x] T008 [US1] Menu: "Temas e licença" só para quem é só Marketing (`lib/navigation.tsx`)

## Phase 4: História 2 — tela rápida (P1)

- [x] T009 [US2] Paginação opcional e `resumo` na listagem
- [x] T010 [US2] `app/admin/catalog_lote_ops.py` + `POST /api/admin/catalogo/lote` e `…/personagens/lote`; a tela usa os lotes
- [x] T011 [US2] `selectinload` na lista de licença; busca com pausa; Personagens de 80 em 80

## Phase 5: História 3 — fotos perdidas (P2)

- [x] T012 [US3] `app/admin/catalog_foto_ops.py` + `GET …/fotos-perdidas` e `POST …/recuperar-fotos`
- [x] T013 [US3] Aviso "Recuperar fotos" e contador "sem foto" em `CatalogPersonagensView`

## Phase 6: Portões e fechamento

- [x] T014 `verify_365.py` verde
- [x] T015 `npm run typecheck`; `ruff check` nos tocados
- [x] T016 Tela aberta a 375 px (Cards, Licença, Personagens) e recuperação acionada no espelho
- [x] T017 Docs 01, 02, 03, 04, 05
