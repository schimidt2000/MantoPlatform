# Tasks: Feature 395 — Busca geral

**Input**: artefatos em `/specs/395-busca-geral/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md, data-model.md,
contracts/busca.md

**Verificação (OBRIGATÓRIA — constituição, Princípio VIII)**: `specs/395-busca-geral/verify_395.py`,
contra o espelho `manto_395` (research R9). Escrito na fase Foundational, antes do núcleo: nasce
falhando com 404 em `/api/busca` e passa ao fim de cada história.

**Organização**: por história da spec.

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [x] T001 Espelho `manto_395` restaurado do dump de 18/12 e migrado até `f392a1b2c3d4`; URL em
      `C:\tmp\mp395\.local-db-url` (ignorado pelo git)

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T002 **`specs/395-busca-geral/verify_395.py`**: os 35 cenários da spec (um usuário descartável
      por papel, registros com marca única, login só por `POST /api/auth/login`, requisições fora
      de `app.app_context()`, contagem de `audit_logs` igual antes e depois, limpeza no `finally`).
      Roda e FALHA no cenário 1 (404)
- [x] T003 [P] `app/busca/__init__.py` e `app/busca/texto.py`: `Termo`, `ler_termo`, `casa`, `ordem`,
      constantes `MINIMO`, `MAXIMO`, `MAX_PALAVRAS` (plan §A regra de texto; reusa
      `strip_accents_lower`, `unaccent_lower_sql` e `event_ops._search_date`)
- [x] T004 [P] `app/busca/acesso.py`: `Leitor` e `ler_leitor(user, impersonate, canais_ligados)`
      (data-model §Leitor)
- [x] T005 `app/busca/fontes.py` (`Fonte`, `Achados`, `linha()`, registro `FONTES` vazio) e
      `app/busca/busca_ops.py` (`buscar`, savepoint por fonte, ordem dos grupos, `POR_GRUPO = 5`)
- [x] T006 `app/api/busca_read.py` (`GET /api/busca`, comentário `RBAC:` no topo) + import em
      `app/api/__init__.py` + `"/api/busca"` em `_REVENDEDOR_ALLOWED_API` (`app/__init__.py`).
      Verify: cenários 29, 30 e 31 passam

**Checkpoint**: endpoint responde `{q, minimo, tipos: [], grupos: []}` para todo papel.

---

## Phase 3: História 1 — Encontrar um evento por qualquer pista (P1) 🎯 MVP

**Verificação**: cenários 1 a 6.

- [x] T007 [US1] `app/busca/fontes_eventos.py`: fonte `eventos` (título, local, número, data;
      cliente só com `leitor.ve_cliente`; ordem próximo → passado → cancelado; selo "Cancelado";
      `ver_todos` = `/agenda?q=`) e registro em `FONTES`
- [x] T008 [US1] Rodar o verify: cenários 1 a 6 passam

---

## Phase 4: História 2 — O papel limita o que a busca mostra (P1)

**Verificação**: cenários 7 a 14 e 33. A história é transversal: cada fonte nova estende a matriz
do cenário 7.

- [x] T009 [US2] No verify, a matriz do cenário 7 lê os tipos esperados de uma tabela própria
      (escrita à mão a partir do FR-006, não importada de `app/busca/`), e os cenários 8, 9, 10 e
      12 passam com a fonte `eventos`
- [x] T010 [US2] Cenário 33 (mutação): com `leitor.ve_cliente` forçado a `True` por `mock.patch`, os
      cenários 8 e 12 acusam; registrar a saída no fim do verify

---

## Phase 5: História 3 — Cliente, talento e figurino (P1)

**Verificação**: cenários 11 e 15 a 19.

- [x] T011 [P] [US3] `app/busca/fontes_pessoas.py`: fontes `clientes` (nome, e-mail, empresa;
      telefone, CPF, CNPJ por dígitos; `motivo` quando casa por documento ou empresa) e `talentos`
      (nome, nome artístico, telefone; CPF só com `ve_cpf_do_talento`; foto redonda; selo da
      situação)
- [x] T012 [P] [US3] `app/busca/fontes_acervo.py`: fonte `figurinos` (personagem, tags; miniatura
      quadrada; destino conforme `edita_figurino`)
- [x] T013 [US3] Registrar as três em `FONTES`; verify: cenários 7 a 19 passam

---

## Phase 6: História 4 — "Buscar" e "Mais" deixam de se repetir (P1)

**Verificação**: cenários 20 e 21; conferência de tela.

- [x] T014 [US4] `frontend/apps/internal/src/lib/navigation.tsx`: `buscarNoMenu` com várias
      palavras e qualidade por linha (research R8), sem mudar o resultado para uma palavra
- [x] T015 [US4] `frontend/packages/ui/src/components/app-layout.tsx`: prop `busca`, camada única
      para celular e desktop, `navHeader(fechar, abrirBusca)`, foco devolvido ao fechar
- [x] T016 [P] [US4] `frontend/apps/internal/src/lib/busca.ts`: tipos do contrato,
      `useBuscaGeral(termo)`, `partirTermo`, `trechosDestacados`, `fraseDoQueBuscar(tipos)`
- [x] T017 [P] [US4] `frontend/apps/internal/src/lib/buscaRecentes.ts`: ler, gravar, limpar,
      filtrar por `tipos`; `frontend/apps/internal/src/lib/useAuth.ts`: logout apaga
- [x] T018 [US4] `frontend/apps/internal/src/components/busca/BuscaGeral.tsx`: campo, grupos (Telas +
      servidor), linha, destaque, "Ver todos"/"e mais N", Recentes, vazio, um caractere, erro,
      esqueleto, teclado (setas, Enter, Esc), `aria-activedescendant`
- [x] T019 [US4] `frontend/apps/internal/src/components/AppShell.tsx`: passa `busca` ao layout;
      `navHeader` sem o "Ir para…" (botão "Buscar…" só em `lg`); Ctrl+K chama `abrirBusca`
- [x] T020 [P] [US4] `frontend/apps/internal/src/pages/ClientsListPage.tsx` e
      `FigurinoListPage.tsx`: termo inicial lido de `?q=`
- [x] T021 [US4] Verify: cenários 20 e 21 (empacota `navigation.tsx` com o esbuild, como o
      `verify_385.py`); `cd frontend && npm run typecheck`

---

## Phase 7: História 5 — Orçamentos, pré-contratos e conversas (P2)

**Verificação**: cenários 22 a 24.

- [x] T022 [US5] `app/busca/fontes_venda.py`: fontes `orcamentos`, `pre_contratos` (com data) e
      `conversas` (`ver_todos` = `/conversas?busca=`); registro em `FONTES`
- [x] T023 [US5] Verify: cenários 22 a 24 passam e a matriz do 7 cobre os três

---

## Phase 8: História 6 — Tudo o mais que tem nome (P3)

**Verificação**: cenários 25 a 28.

- [x] T024 [P] [US6] `app/busca/fontes_acervo.py`: fontes `temas` (tema e personagens), `fornecedores`
      e `pedidos`
- [x] T025 [P] [US6] `app/busca/fontes_pessoas.py`: fonte `usuarios`
- [x] T026 [US6] Registro em `FONTES`; verify: cenários 25 a 28, 14, 32 e 34 passam; verify inteiro
      verde

---

## Phase 9: Polish

- [x] T027 `ruff check app/busca app/api/busca_read.py specs/395-busca-geral/verify_395.py`;
      `ruff format` nos arquivos novos
- [x] T028 Conferir a tela (skill `manto-conferir-tela`, quickstart §Conferir a tela): 390×844 e
      desktop; Superadmin, "Ver como Casting", Ensaio; tema escuro
      (feito em 390×844 e 1280×800, tema escuro, Superadmin e "Ver como Casting"; o Ensaio ficou
      só pela matriz do verify, e o tema claro não foi aberto)
- [x] T029 Docs: `docs/01` §3 e §4.3, `docs/02`, `docs/03` (entrada no topo e índice), `docs/00` §4
      e §5, `docs/05` (dívidas do research §Achados), `docs/regras-de-negocio/demais-dominios.md`
- [x] T030 Decisão: `docs/decisoes/2026-12-18-busca-geral-uma-fonte-por-tipo.md` + linha no
      `docs/decisoes/README.md`; nota da barra inferior ganha o aviso de que o "Buscar" mudou
- [x] T031 `PYTHONUTF8=1 python scripts/indice_specs.py`;
      `python specs/359-docs-vault-obsidian/verify_359.py`

---

## Dependências

- Phase 2 bloqueia tudo. T003 e T004 são paralelas; T005 depende das duas; T006 depende da T005.
- US1 → US2 (a matriz precisa de ao menos uma fonte com campo condicional).
- US3, US5 e US6 dependem só da Phase 2 e são independentes entre si; todas estendem o cenário 7.
- US4 depende da Phase 2 (endpoint); funciona com qualquer conjunto de fontes.
- Polish depende de todas.

## Paralelo

- T003 ‖ T004.
- T011 ‖ T012.
- T016 ‖ T017 ‖ T020 (arquivos diferentes), depois T018.
- T024 ‖ T025.

## Estratégia

MVP = Phase 2 + US1 + US2 + US4: a barra já deixa de repetir e a busca encontra telas e eventos com a
regra de papel provada. US3 fecha os exemplos do dono. US5 e US6 são incrementos de uma fonte cada.
