# Tasks: 390 — "É o mesmo personagem"

**Entrada**: [spec.md](spec.md), [plan.md](plan.md)

## Phase 1: Setup

- [x] T001 Worktree `C:\tmp\mp390`, branch `390-mesmo-personagem` da `main`; `.specify/feature.json` aponta para a 390

## Phase 2: Foundational (verify antes do núcleo)

- [x] T002 `specs/390-mesmo-personagem/verify_390.py` com os cenários 1–8 da spec; rodar e ver falhar pelo motivo certo (endpoint/campos inexistentes)

## Phase 3: História 1 + 2 — renomear a vaga marcada (P1) 🎯 MVP

- [x] T003 [US1] `titulo_ops.nomes_novos_do_titulo(event)` (decisão 2 do plano)
- [x] T004 [US1] `titulo_ops.assumir_nome_do_titulo(...)`: validações (FR-008), vaga vazia do nome novo sai (FR-004), renomeia, figurino (FR-010), limpa marca, log (FR-007), fecha o aviso (decisão 4)
- [x] T005 [US1] `POST /api/roles/<id>/mesmo-personagem` em `app/api/agenda_write.py` (RBAC `_can_casting`, `trava_do_cancelado`, 409 com motivo)
- [x] T006 [US1] `agenda_read`: `dados.nomes_novos` e `dados.vaga_id` na faixa; `sobrando.nomes_novos` no card
- [x] T007 [US1] Tipos em `lib/agenda.ts`; `useMesmoPersonagem` em `lib/casting.ts`
- [x] T008 [US1] Faixa (`AvisosDoEvento.tsx`): botão "É o mesmo personagem", escolha do nome, loading e erro; ligar em `EventHeader.tsx`

## Phase 4: História 3 — atalho no card (P2)

- [x] T009 [US3] Card da vaga marcada (`CastingSection.tsx`): o mesmo atalho

## Phase 5: Portões e docs

- [x] T010 `verify_390.py` verde; `ruff check` nos tocados; `npm run typecheck`
- [x] T011 Tela no Browser pane (390 px e desktop) com evento de teste no backend local
- [x] T012 Docs: `docs/01` §4.3, `docs/02`, `docs/03` (entrada no topo + índice), `docs/regras-de-negocio/agenda-e-eventos.md` (10b)

## Dependências e ordem

T002 → T003–T006 → T007–T009 → T010–T012.
