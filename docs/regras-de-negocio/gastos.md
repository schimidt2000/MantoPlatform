# Gastos — regras de negócio

> **Origem:** `docs/04_GUIA_DE_DOMINIOS.md` §3, movido pela feature 359 em 23/11/2026 com o texto
> original (só as remissões internas a outra seção do 04 viraram link). A numeração de dentro
> ("invariante 18", "armadilha 3") continua valendo para quem cita "`docs/04` §3".
>
> Fluxos, invariantes e armadilhas do domínio. Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md);
> telas: [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md); por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md). Arquitetura (§0), núcleo do backend (§7) e frontend
> (§8) continuam no [docs/04](../04_GUIA_DE_DOMINIOS.md).

## 3. Gastos — o modelo a copiar

`gastos_ops.py` (879) + `routes.py` (507). **É a referência do padrão routes-finas + ops**: ops puro e
completo, rotas finas, API importando o mesmo ops. O docstring do módulo documenta até a dívida
pendente (o re-export de `ensure_recurring_entries`).

- **Gastos extras** (`SpecialExpense`): criar → aprovar/rejeitar (`:283`, `:295`).
  `paid_at_creation=True` marca gasto quitado no ato (PIX direto) e o exclui da planilha. Pode ser
  vinculado a evento (`link_expense_to_event`, `:325`) e então vira custo do evento.
- **Contas recorrentes** (`RecurringExpense` + `RecurringExpenseEntry`): `debito_automatico` e
  `assinatura` geram lançamento `registrado` automaticamente (`ensure_recurring_entries`, `:445` —
  geração preguiçosa idempotente, serializada por `pg_advisory_xact_lock` por mês — hotfix 271; a `UNIQUE(recurring_id, month_ref)` caiu na 121 porque o pagamento programado gera 2 lançamentos/mês); `variavel` espera
  alguém preencher o valor e vira alerta na home a partir do vencimento (`recurring_alerts`, `:482`).
- Vencimento: dia do mês **clampado no último dia** (`_clamp_day`, `:417` — dia 31 num mês de 30 vira
  30) ou, para frequência semanal, a primeira ocorrência do dia da semana dentro do mês ∩ vigência
  (`_weekly_first_date`, `:423`).
- **Fornecedores (feature 352, `fornecedor_ops.py`).** Todo gasto a fornecedor salvo por `create_expense`/
  `edit_expense` liga a um `Fornecedor`: o id escolhido, senão o de mesmo `nome_normalizado` (sem acento,
  minúsculas, pontuação vira espaço; `UNIQUE` no banco), senão um novo. Invariantes:
  1. o gasto guarda o PIX do lançamento (`supplier_pix`, o que a Planilha paga); o cadastro só preenche e
     **se completa** com o gasto (PIX/categoria vazios), nunca é substituído por ele;
  2. `supplier_name` do gasto ligado = `fornecedores.nome` — renomear e juntar reescrevem o nome, nunca o PIX;
  3. devolução (`cliente`) e **multa de cancelamento** (306, paga o artista) nunca ligam;
  4. só Financeiro/Superadmin alteram, arquivam e juntam (juntar trava as duas linhas por id e apaga a origem).
- **Parcelas (feature 353, `parcela_ops.py`).** Gasto com desembolso pode ter 2 a 24 parcelas (`gasto_parcelas`).
  Invariantes: `amount` = soma; `expense_date` = competência (DRE e custo do evento); `payment_status` do gasto =
  derivado (`pago` se todas, `no_banco` se nenhuma falta e alguma no banco, senão `nao_pago`); parcela paga/no banco não
  muda nem sai na edição; não parcelam devolução e multa (o `cancel_ops` reescreve o valor delas), "já pago no cadastro"
  e o reembolso do auditor de marketing (ele reescreve o valor do pendente). A renumeração passa por números negativos
  e um flush: trocar 1↔2 de uma vez esbarraria no `UNIQUE(special_expense_id, numero)`.

⚠️ Usa `date.today()` em ~10 pontos, não `now_sp()`.
