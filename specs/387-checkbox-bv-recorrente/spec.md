# Correção 387 — BV e conta recorrente sem caixa de seleção na Planilha de Pagamentos

**Branch**: `387-checkbox-bv-recorrente` (da `main`, `d3e9125a`) · **Created**: 2026-12-14 · **Status**: Pronta na
branch, sem push · **Migration**: nenhuma · **Nível**: 2 (ajuste num domínio, financeiro) — constituição, Princípio VI

## O pedido

"Na planilha de pagamentos precisamos arrumar isso. Tudo precisa ter a checkbox" (dono, 14/12/2026, com o print
de uma conversa da equipe: "bvs nao tem check").

## A causa

A caixa só aparece nos tipos de `SELECTABLE_TYPES` (`frontend/apps/internal/src/lib/pagamentos.ts`): cachê,
salário, gasto, parcela, comissão e diferença de cachê. O BV e a conta recorrente ficaram de fora desde a 160,
porque o lote (`POST /api/financeiro/pagamentos/bulk-action`) também não os aceitava.

## O que muda

- **Tela.** `bv` e `recurring` entram em `SELECTABLE_TYPES`. Toda linha passa a ter caixa; só a diferença de
  cachê aguardando aprovação segue sem caixa (383). O lote manda `recurring_ids` e `bv_itens`
  (`[{id, valor_esperado}]`).
- **Lote no servidor.** O BV passa por `cancel_ops.marcar_status_do_bv`, a mesma função da linha: trava o evento
  e confere o valor que a Planilha mostrou. Se o BV mudou, ele fica de fora e o aviso pede para recarregar. A
  conta recorrente passa por `_marcar_recorrente`, extraída do ramo da linha (`set-status`) para os dois não
  divergirem.
- **Excluir em lote** pula BV e conta recorrente e diz onde se remove cada um.
- O lote do Cora já aceitava qualquer tipo selecionado: BV e conta recorrente passam a entrar quando marcados.

## Verificação

- `verify_387.py` (6 cenários + limpeza), sobre um BV e uma conta recorrente reais do espelho, com o estado
  restaurado no fim: a Planilha traz os dois; lote No banco muda os dois; lote Pago carimba a data da
  recorrente e o desfazer volta a `a_pagar`; BV com valor errado fica de fora com aviso (DEVE recusar);
  Excluir pula os dois; Casting no lote → 403 (DEVE recusar).
- Resultado (14/12): `verify_387` 7/7 no espelho `manto_387` (dump de produção de 14/12 02h, head
  `f383a1b2c3d4`); com o `financeiro_write.py` da `main`, 2/7 (os cenários 2 a 6 falham). Typecheck das três
  SPAs limpo; `ruff check` limpo. Tela aberta em `/financeiro/pagamentos?mes=2026-11`: 455 linhas, todas com
  caixa (os 2 BVs e a conta recorrente incluídos); marcar o BV e clicar "Não pago" na barra →
  "1 item(ns) atualizado(s)."
- O dump de 14/12 traz `SET (pg_attver=…)` em 5 tabelas, que o Postgres 18 local não conhece: o espelho foi
  restaurado pelo SQL do `pg_restore -f` sem essas linhas.

## Fora de escopo

- A Planilha Jinja legada (`app/financeiro/routes.py`): não muda.
- Excluir BV ou conta recorrente pela Planilha.
