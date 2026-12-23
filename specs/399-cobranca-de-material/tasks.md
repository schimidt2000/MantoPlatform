# Tarefas — Feature 399 (cobrança de material perdido ou danificado)

Entrada: [plan.md](./plan.md), [research.md](./research.md), [data-model.md](./data-model.md),
[contracts/api.md](./contracts/api.md). `[P]` = pode correr em paralelo (arquivos diferentes, sem
dependência). Histórias: US1 registrar e aprovar · US2 desconto na Planilha · US3 pagamento direto ·
US4 Portal · US5 alterar e cancelar.

## Fase 1 — Setup

- [x] T001 Preparar o worktree `C:\tmp\mp399`: junções `.venv` e `frontend/node_modules` para o
  checkout principal; `.local-db-url` apontando para o espelho `manto_399` (dump de 21/12, head
  `f392a1b2c3d4`).
- [x] T002 Migration à mão `migrations/versions/f399a1b2c3d4_cobrancas_de_material.py`
  (`down_revision = "f392a1b2c3d4"`): tabelas `cobrancas_de_material` e
  `cobranca_material_lancamentos` com CHECKs, índices e o único parcial (data-model.md); `downgrade`
  apaga as duas.
- [x] T003 `app/models.py`: `CobrancaDeMaterial` (com `fotos_list` tolerante) e
  `CobrancaMaterialLancamento`, com as mesmas restrições da migration.
- [x] T004 `flask db upgrade` no `manto_399`; conferir o head `f399a1b2c3d4`.

## Fase 2 — Foundational: verify antes do núcleo (Princípio VIII)

- [x] T005 `specs/399-cobranca-de-material/verify_399.py` com os 18 cenários da spec, no esqueleto do
  `verify_383.py`: usuários `__v399_` (Figurino, Casting, Financeiro, Superadmin, Comercial), dois
  talentos descartáveis com senha de portal, eventos descartáveis da plataforma com as vagas do
  próprio título (como a 368 e a 383), leitura por conexão separada, `--manter` para a conferência
  de tela. Rodar: tem de falhar no cenário 1 por 404 da rota nova, não por erro de ambiente.

## Fase 3 — US1: registrar a cobrança e aprovar (P1)

Critério: cenários 1, 2, 3 e 17 do verify verdes.

- [x] T006 [US1] `app/financeiro/cobranca_material_ops.py` (novo, puro): constantes (tipos, formas,
  situações, limite de fotos), exceções tipadas com `.status`/`.codigo`/`.fields`, `saldo`/`quitado`/
  `situacao`, `criar`, `alterar`, `excluir`, `aprovar`, `listar` (filtros e totais), `detalhar`,
  `serializar` (lançamentos só quando `ver_lancamentos`), `buscar_pessoas`, `eventos_da_pessoa`,
  `adicionar_foto`/`remover_foto`. `sem_cache_a_pagar` nasce `false` e liga na T013 (depende de
  `prever`). A auditoria (FR-006) é gravada no endpoint por `app.utils.audit` (o ator vem do
  `current_user`): criar, alterar valor ou forma, aprovar, cancelar, excluir, pagamento e exclusão
  de pagamento.
- [x] T007 [P] [US1] `app/notificacoes/notificacoes_ops.py`: `KIND_COBRANCA_MATERIAL_AGUARDANDO`
  (Superadmin, menos o autor), entrada em `DESTINATARIOS_POR_KIND` e
  `notificar_cobranca_de_material_aguardando`.
- [x] T008 [P] [US1] `app/__init__.py`: pastas `cobrancas_material` (Figurino, Casting, Financeiro,
  Superadmin) e `cobrancas_material_comprovantes` (Financeiro, Superadmin) em
  `UPLOADS_ROLE_BY_SUBFOLDER`.
- [x] T009 [US1] `app/api/cobrancas_material_read.py` (lista, detalhe, pessoas, eventos da pessoa) e
  `app/api/cobrancas_material_write.py` (criar, alterar, excluir, aprovar, fotos), com docstring de
  topo declarando o RBAC; importar os dois em `app/api/__init__.py`.
- [x] T010 [P] [US1] `frontend/apps/internal/src/lib/cobrancasMaterial.ts`: tipos, rótulos de
  situação e tipo, hooks de leitura e de escrita (TanStack Query), invalidação.
- [x] T011 [US1] `frontend/apps/internal/src/pages/CobrancasMaterialPage.tsx`: lista (cartões em
  390 px, tabela no desktop), cartões de total, filtros no endereço, `useRestaurarRolagem`, estado
  vazio; `components/CobrancasMaterial/CobrancaFormDialog.tsx` (pessoa e evento por `Combobox`,
  valor por `@manto/money`, forma, fotos por `FileUpload`) e `CobrancaDetalheDialog.tsx` (dados,
  fotos por `LinkDeArquivo`, aprovar com valor editável).
- [x] T012 [US1] `frontend/apps/internal/src/App.tsx` (rota `/financeiro/cobrancas-de-material`) e
  `lib/navigation.tsx` (item "Cobranças de material" no grupo Financeiro, visível a Figurino,
  Casting, Financeiro e Superadmin).

## Fase 4 — US2: o desconto sai dos próximos cachês (P1)

Critério: cenários 4 a 9, 13, 15 e 16 do verify verdes; `verify_383.py` e `verify_368.py` seguem
verdes.

- [x] T013 [US2] `app/financeiro/cobranca_material_ops.py`: `prever(talento_ids)` (R3),
  `descontos_gravados(role_ids)`, `anotar_itens(items)` (R4), `marcar_caches(role_ids, status,
  esperados, autor)` com as travas por id e a releitura (R5, R6), `vaga_tem_desconto`,
  `soltar_da_vaga` (R7).
- [x] T014 [US2] `app/api/financeiro_read.py`: `anotar_itens` depois dos atrasados e antes dos totais;
  `cache_cheio` e `desconto_material` no `_serialize_pagamento_item`; `totals.desconto_material`.
- [x] T015 [US2] `app/api/financeiro_write.py`: ramo do cachê do `set-status` e laço de vagas do
  `bulk-action` por `marcar_caches` (`desconto_esperado`, `role_descontos`, `skipped`); `Valor`
  líquido e coluna final "Desconto de material" no CSV.
- [x] T016 [P] [US2] `app/calendar/event_ops.py` (`set_payment_status` delega a `marcar_caches`) e
  `app/api/agenda_write.py` (409 `desconto_material` na página do evento).
- [x] T017 [P] [US2] `app/financeiro/alteracao_cache_ops.py`: `registrar` chama `soltar_da_vaga` na
  troca, na tirada e na exclusão.
- [x] T018 [P] [US2] Portas Jinja `app/financeiro/routes.py` (linha e lote) e
  `app/calendar/routes.py`: recusar a vaga com desconto (`vaga_tem_desconto`), sem regra nova.
- [x] T019 [US2] `frontend/apps/internal/src/lib/financeiro.ts` (tipos, `desconto_esperado`,
  `role_descontos`), `lib/coraCsv.ts` (motivo "todo descontado" para a linha a pagar R$ 0,00),
  `components/Pagamentos/PagamentoItemViews.tsx` (selo "Desconto de material", cachê cheio e valor a
  pagar, na linha e no cartão), `components/Pagamentos/ResumoLoteCora.tsx` e
  `pages/PagamentosPage.tsx` (lote).

## Fase 5 — US3: pagamento direto (P2)

Critério: cenários 10 e 11 do verify verdes.

- [x] T020 [US3] `app/financeiro/cobranca_material_ops.py`: `registrar_pagamento` (trava a cobrança,
  valor ≤ saldo) e `excluir_pagamento`.
- [x] T021 [US3] `app/api/cobrancas_material_write.py`: `POST …/pagamentos` (multipart, comprovante
  obrigatório, allowlist de extensão) e `DELETE …/pagamentos/<pid>`.
- [x] T022 [US3] `frontend/apps/internal/src/components/CobrancasMaterial/RegistrarPagamentoDialog.tsx`
  e o histórico de lançamentos no `CobrancaDetalheDialog.tsx` (comprovante por `LinkDeArquivo`,
  excluir pagamento com `ConfirmDialog`).

## Fase 6 — US5: alterar o combinado e cancelar (P2)

Critério: cenário 12 do verify verde.

- [x] T023 [US5] `app/financeiro/cobranca_material_ops.py`: `alterar` em aberto (forma e valor por
  cachê para o Financeiro; valor total ≥ quitado só para o Superadmin) e `cancelar` (motivo
  obrigatório); `app/api/cobrancas_material_write.py`: `POST …/cancelar`.
- [x] T024 [US5] `frontend/apps/internal/src/components/CobrancasMaterial/CancelarCobrancaDialog.tsx`
  e as ações "Alterar" e "Cancelar cobrança" no detalhe, conforme `pode_*` do payload.

## Fase 7 — US4: a pessoa vê no Portal (P2)

Critério: cenário 14 do verify verde.

- [x] T025 [US4] `app/financeiro/cobranca_material_ops.py`: `do_portal(talento_id)`,
  `dar_ciencia(talento_id, cobranca_id)`, `descontos_do_talento(talento_id)` (R8);
  `app/api/portal_cobrancas.py` (lista e ciente; dono do recurso) importado em `app/api/__init__.py`.
- [x] T026 [US4] `app/talent_portal/portal_ops.py`: `_role_summary` recebe `descontos`;
  `get_agenda` e `get_historico` passam o lote; `cache_descontado`, `cache_desconto_previsto`,
  recebido e a receber líquidos do gravado.
- [x] T027 [P] [US4] `app/email_service.py`: `send_cobranca_material_email`; chamada depois do commit
  da aprovação e da criação por Superadmin (que nasce aprovada) em
  `app/api/cobrancas_material_write.py` (best-effort, com log).
- [x] T028 [US4] Portal: `frontend/apps/portal/src/lib/portalCobrancas.ts`,
  `pages/PortalCobrancasPage.tsx`, rota em `App.tsx`, entrada no `components/PortalShell.tsx` só
  para quem tem cobrança, `components/CacheLine.tsx` e `lib/portalAgenda.ts` (descontado e
  previsto), `pages/PortalHistoricoPage.tsx`.

## Fase 8 — Portões e documentação

- [x] T029 `verify_399.py` inteiro verde; `verify_383.py` e `verify_368.py` verdes no mesmo espelho.
  (21/12: 18/18, 14/14 e 11/11 no `manto_399`.)
- [x] T030 `cd frontend && npm run typecheck`; `ruff check` nos arquivos Python tocados; `ruff format`
  só nos arquivos novos.
- [x] T031 Conferência de tela (skill `manto-conferir-tela`): página de cobranças, Planilha com linha
  descontada e a pagar R$ 0,00, lote do Cora, Portal em viewport mobile. (21/12, com backend e Vite do
  worktree: tudo aberto, menos o diálogo do lote do Cora — o `coraCsv.ts` não mudou de regra e lê o
  `amount`, que já vem líquido; cachê a R$ 0,00 cai em "valor zerado". Ajustes saídos da conferência no
  commit `4cbc9f15`.)
- [x] T032 Docs: `docs/01` (§3 endpoints, §4.3 gates, schema), `docs/02` (página nova, Planilha,
  Portal), `docs/03` (entrada no topo e índice), `docs/regras-de-negocio/financeiro.md` e
  `portal-do-artista.md`, `docs/decisoes/2026-12-21-desconto-de-material-previsto-e-gravado.md` +
  linha no `README.md` das decisões, `docs/05` (Jinja sem o desconto; valor recuperado fora da DRE;
  painel de caixa lê o cachê cheio).
- [x] T033 `/speckit-converge` sem gaps; checklist `checklists/dinheiro-e-autorizacao.md` fechado.
  (21/12: convergiu — 22 FR, 6 SC e os 18 cenários do verify conferidos contra o código, nenhuma
  tarefa nova. No checklist ficam abertos, de propósito, CHK011, que é do dia do deploy, e CHK042, que
  espera o dono ler o texto do e-mail.)

## Dependências

- Fase 1 → Fase 2 → US1. US2, US3 e US5 dependem da cobrança aprovada da US1. US4 depende de US2
  (desconto) e de US3 (lançamentos). A ordem de execução é a das fases.
- Dentro da US2: T013 antes de T014 a T018; T019 depois de T014 e T015.

## Paralelismo

- US1: T007, T008 e T010 tocam arquivos diferentes do núcleo (T006).
- US2: T016, T017 e T018 são portas independentes, todas depois de T013.
- US4: T027 (e-mail) corre ao lado de T025 e T026.

## Estratégia

MVP = US1 + US2: a cobrança existe, é aprovada e desconta sozinha dos cachês. US3 e US5 completam o
controle do Financeiro; US4 fecha a transparência com a pessoa. Cada fase termina com os cenários
dela verdes no verify.
