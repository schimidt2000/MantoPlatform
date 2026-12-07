# Tasks: 369 — Frentes por ocasião

**Entrada**: [spec.md](spec.md), [plan.md](plan.md)

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp369` da `main` e espelho `manto_369` do dump de 01/12 (URL em `.local-db-url`)

## Phase 2: Foundational

- [x] T002 Escrever `specs/369-frentes-por-ocasiao/verify_369.py` com os 8 cenários da spec (antes do núcleo)
- [x] T003 Trocar `MARKETING_FRENTES` e `MARKETING_FRENTE_PREFIXOS` em `app/constants.py` (FR-001, FR-002, FR-006)
- [x] T004 Migration `migrations/versions/f369a1b2c3d4_frentes_por_ocasiao.py` sobre `f363a1b2c3d4` (FR-003)

## Phase 3: História 1 e 2 — sete frentes e sugestão pelo formulário (P1) 🎯

- [x] T005 [US2] Sugestão com o formulário em Python e SQL e `sugestao_origem` em `app/calendar/frente_ops.py` (FR-004, FR-005, FR-007)
- [x] T006 [US2] Tipo `sugestao_origem` em `frontend/apps/internal/src/lib/agenda.ts`
- [x] T007 [US2] Texto da origem da sugestão em `frontend/apps/internal/src/components/EventDetail/ComercialSection.tsx`

## Phase 4: História 3 — painel e campanhas (P2)

- [x] T008 [US3] Prefixos no aviso de `frontend/apps/internal/src/components/marketing/PainelFrentes.tsx`
- [x] T009 [US3] Comentário de `app/marketing/comando_ops.py` (regra da frente social) e prefixos na skill `.claude/skills/marketing-auditor/SKILL.md` e em `.claude/agents/diretor-criativo.md`

## Phase 5: Portões e docs

- [x] T010 `flask db upgrade` no `manto_369`, `verify_369.py` verde, `verify_348.py` sem regressão nova
- [x] T011 `ruff check` nos arquivos tocados; `cd frontend && npm run typecheck`
- [x] T012 Conferir a aba Comercial e o painel no Browser pane
- [x] T013 Docs: `docs/01`, `docs/02`, `docs/03`, `docs/regras-de-negocio/demais-dominios.md`, nota em `docs/decisoes/` + linha no README, índice de specs

## Dependências

T003 → T004 → T005; T002 antes de T005; T006 → T007; T010 depois de T005.
