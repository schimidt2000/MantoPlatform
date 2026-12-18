---
description: "Tasks da 392 — Avisar grupo"
---
# Tasks: 392 — Avisar grupo

**Input**: artefatos em `/specs/392-avisar-grupo/`

**Verificação**: `specs/392-avisar-grupo/verify_392.py` contra `manto_local`, escrito na fase
Foundational, antes do núcleo.

## Phase 1: Setup

- [x] T001 Constantes do aviso (limites: título 80, sobre 1500, observação 300, 30 personagens;
      fontes `ficha`/`catalogo`/`nenhuma`) no topo de `app/calendar/aviso_grupo_ops.py`

## Phase 2: Foundational

- [x] T002 Model `EventGroupNotice` em `app/models.py` (data-model.md)
- [x] T003 Migration à mão `migrations/versions/f392a1b2c3d4_avisos_ao_grupo.py`
      (`down_revision = "f383a1b2c3d4"`); aplicar no `manto_local`
- [x] T004 **`specs/392-avisar-grupo/verify_392.py`** com os 9 cenários da spec — escrito agora,
      falhando por 404 nos endpoints ainda inexistentes
- [x] T005 `_clear_event_side_tables` (`app/calendar/routes.py`) apaga os avisos do evento

## Phase 3: US1 + US2 + US3 — opções, sugestões e gravar (P1)

- [x] T006 [US1] `limpar_descricao` e `local_legivel` em `app/calendar/aviso_grupo_ops.py`
      (research.md §4–§5)
- [x] T007 [US1] `data_texto` (dia da semana, dd/mm, início–fim, horário de parede de SP)
- [x] T008 [US2] `opcoes_do_aviso(event)`: personagens agrupados por nome + ficha da vaga;
      candidatas de ficha (vaga, nome) e de catálogo (personagem pela ficha ou nome; item avulso);
      `sugestao` na ordem do FR-006; sem N+1
- [x] T009 [US3] `validar_payload` (limites, fonte, `foto_url` só `/uploads/` ou `/catalogo/midia/`)
      e `gravar_aviso(event, payload, user)` (sem commit) + `serializar_aviso`
- [x] T010 [US1] Endpoints `GET`/`POST /api/events/<id>/aviso-grupo` em
      `app/api/agenda_aviso_grupo.py` (RBAC `_can_edit_event` no início; `trava_do_cancelado` no
      POST); import em `app/api/__init__.py`
- [x] T011 [US4] `avisos_grupo` (até 10, mais novo primeiro) em `serialize_event_detail`
      (`app/api/agenda_read.py`)
- [x] T012 Rodar `verify_392.py` — todos verdes; `ruff check` nos arquivos tocados

## Phase 4: Frontend (US1–US4)

- [x] T013 [P] Tipos e hooks `useOpcoesAvisoGrupo`/`useGravarAvisoGrupo` em
      `frontend/apps/internal/src/lib/avisoGrupo.ts`; `avisos_grupo` em `EventoDetalhe`
      (`lib/agenda.ts`)
- [x] T014 [P] [US1] Desenho no canvas + copiar/compartilhar/baixar em
      `frontend/apps/internal/src/lib/avisoGrupoImagem.ts` (research.md §1–§2)
- [x] T015 [US1][US2][US3] `AvisarGrupoDialog.tsx`: blocos com caixas, título com atalhos, textos
      editáveis, aviso de "R$", figurino por personagem (Ficha/Catálogo/Outra ficha com `Combobox`/
      Sem foto), foto em tela cheia (`VisualizadorDeArquivo`), observações, prévia ao vivo, Copiar
      imagem/Compartilhar/Salvar aviso; começa do último aviso (FR-014)
- [x] T016 [US1] Botão **Avisar grupo** no cabeçalho (`EventHeader.tsx`), só com `can_edit_event` e
      fora do cancelado
- [x] T017 [US4] Painel **Aviso para a equipe** (`AvisoParaEquipe.tsx`) no topo da aba Resumo, com
      anteriores recolhidos
- [x] T018 `npm run typecheck`; conferir a tela (desktop e 390px) — skill `manto-conferir-tela`

## Phase 5: Docs

- [x] T019 `docs/01` (tabela, endpoints, §4.3), `docs/02` (janela e painel), `docs/03` (entrada no
      topo + índice), `docs/regras-de-negocio/agenda-e-eventos.md` (o que entra e o que nunca
      entra no aviso), nota em `docs/decisoes/2026-12-18-imagem-do-aviso-no-navegador.md` + linha no
      README

## Dependências

T002→T003→T004→(T005, T006–T011)→T012→T013–T017→T018→T019. T013 e T014 em paralelo.
