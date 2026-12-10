# Tarefas — Feature 383

Entrada: [plan.md](./plan.md), [data-model.md](./data-model.md), [contracts/api.md](./contracts/api.md).
`[P]` = pode correr em paralelo (arquivos diferentes, sem dependência).

## Fase 1 — Base

- [x] T001 Migration à mão `migrations/versions/f383a1b2c3d4_diferencas_de_cache.py`
  (`down_revision = "f374a1b2c3d4"`): coluna `event_roles.cache_lancado`, tabela `diferencas_de_cache`
  com os três índices (data-model.md); `downgrade` desfaz.
- [x] T002 `app/models.py`: `EventRole.cache_lancado`; modelo `DiferencaDeCache` com o índice único
  parcial (padrão da `HoraExtraDoEvento`).
- [x] T003 `flask db upgrade` no `manto_383`.

## Fase 2 — Verify (Princípio VIII, antes do núcleo)

- [x] T004 `specs/383-diferenca-cache-pago/verify_383.py` com os cenários 1–13 da spec, no esqueleto
  do `verify_368.py` (evento próprio da plataforma, usuários `__v383_`, conexão separada, limpeza no
  `finally`). Rodar: tem de falhar no cenário 1 (não há diferença), não por erro de ambiente.

## Fase 3 — História 1 e 4: a diferença nasce, muda e some (P1/P2)

- [x] T005 `app/financeiro/diferenca_cache_ops.py`: `depois_da_mudanca(event, role, foto, autor_id,
  autor_nome, agora)` (R1, R3: sobe, desce, volta, troca/tirada/excluída, vaga Não pago com
  `cache_lancado`), `ja_saiu(role)`, `apagar_abertas(role_ids)`, `apagar_abertas_do_evento(event_id)`.
- [x] T006 `app/financeiro/alteracao_cache_ops.py`: `Foto.lancado`; `registrar` chama a regra (também
  para vaga Não pago com `cache_lancado`); `valor_antes` = o que saiu na troca, tirada e exclusão; corpo
  do sino com o valor da diferença; `frase_para_quem_salvou` com as três frases de contracts/api.md.
- [x] T007 [P] `app/calendar/routes.py` `_clear_event_side_tables`: apaga as diferenças em aberto do
  evento.

## Fase 4 — Histórias 2 e 3: Planilha, aprovação, pago a mais (P1/P2)

- [x] T008 `app/financeiro/routes.py` `_build_payment_items`: `amount = coalesce(cache_lancado,
  cache_value)`; idem no CSV de `app/api/financeiro_write.py`.
- [x] T009 `diferenca_cache_ops`: `itens_da_planilha_entre(inicio, fim, hoje, agora)` (fechadas sempre;
  abertas só com a vaga viva, mesma pessoa e evento não cancelado), `anotar_itens(items)` (`cache_atual`,
  `pago_a_mais`), `aprovar(id, valor, user)`, `marcar_situacao(dif, status)`.
- [x] T010 `app/financeiro/atrasados_ops.py`: diferenças em aberto de meses anteriores.
- [x] T011 `app/api/financeiro_read.py`: itens do mês, anotação, `pago_a_mais` no bloco de alterações,
  totais (`aguardando` fora de `total`/`pendente`/`futuro`/`anteriores`), `pode_aprovar_diferencas`,
  serialização do campo `diferenca`.
- [x] T012 `app/api/financeiro_write.py`: `POST /api/financeiro/diferencas-de-cache/<id>/aprovar`;
  ramo `diferenca_cache` no `set-status` (409 `aguardando_aprovacao`); `diferenca_ids` no
  `bulk-action`; o "Excluir" de vaga (`role_ids`) apaga as diferenças em aberto.
- [x] T013 Rodar o verify: cenários 1–11 verdes.

## Fase 5 — Front da Planilha

- [x] T014 [P] `frontend/apps/internal/src/lib/financeiro.ts`: tipo `diferenca_cache`, status
  `aguardando_aprovacao`, `DiferencaDoItem`, `cache_atual`/`pago_a_mais`, total `aguardando`,
  `useAprovarDiferenca`.
- [x] T015 [P] `lib/pagamentos.ts` e `lib/coraCsv.ts`: rótulos, selo, seleção (só aprovada), opções de
  situação, descrição do Pix.
- [x] T016 `components/Pagamentos/PagamentoItemViews.tsx`: selo "Aguardando aprovação", botão
  "Aprovar" (Superadmin), "era → agora" da diferença, `AlteracaoHint` com `cache_atual`, "Pago a mais".
- [x] T017 `pages/PagamentosPage.tsx`: `diferenca_ids` no `runBulkAction`, cartão "Aguardando
  aprovação", "Pago a mais" no bloco de alterações.

## Fase 6 — História 5: portal (P3)

- [x] T018 `app/talent_portal/portal_ops.py`: `cache_recebido`/`cache_a_receber` por vaga; totais do
  histórico por eles.
- [x] T019 [P] Portal: `CacheLine.tsx` ("Pago em parte", "A receber"), `PortalHistoricoPage.tsx`, tipos.
- [x] T020 Verify cenário 12 verde.

## Fase 7 — Portões e docs

- [x] T021 `ruff check` nos tocados; `ruff format` no módulo novo e no verify; `npm run typecheck`.
- [x] T022 Tela: Planilha (desktop e 390 px), card do Casting, portal em 390 px.
- [x] T023 Docs: `docs/01` (tabela, coluna, endpoint em §4.3, campos), `docs/02`, entrada no `docs/03`,
  `regras-de-negocio/financeiro.md` e `agenda-e-eventos.md`, nota em `docs/decisoes/` + linha no README,
  `docs/05` (dashboard e `cache_pago_do_evento` seguem no `cache_value`; Jinja sem o tipo novo).

## Dependências

T001 → T002 → T003 → T004 → T005 → T006 → T008…T013 → T014…T017; T018 depois de T005. T007 a qualquer
momento depois de T005.
