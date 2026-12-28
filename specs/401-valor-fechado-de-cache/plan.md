# Plano de implementação: Feature 401 — Valor fechado de cachê por pessoa

**Branch**: `401-valor-fechado-de-cache` | **Data**: 2026-12-28 | **Spec**: [spec.md](./spec.md)

## Resumo

O combinado é do pacote e da pessoa; o custo continua na vaga. O Superadmin cria um pacote, informa um valor por
pessoa e marca as vagas dela. O sistema divide o valor e grava a parte de cada vaga em `event_roles.cache_value`,
que é o que custo, DRE, margem, diferença depois do banco (383) e desconto de material (399) já leem. Na Planilha,
as vagas de uma pessoa no pacote viram um item só, e marcar esse item marca todas.

## Contexto técnico

Python 3.11 (Flask + SQLAlchemy), React 18 + TypeScript (Vite), PostgreSQL; nenhuma biblioteca nova. Verificação:
`verify_401.py` no espelho `manto_401` (dump de produção de 28/12/2026, 14:29), `npm run typecheck`, telas no
Browser pane (interno em 390 px e desktop, Portal em viewport mobile) e regressão com os verifies 368, 383 e 399.

## Constitution Check

| Princípio | Como o plano cumpre |
|---|---|
| I. Reutilizar | `_build_payment_items`, `_pagamentos_roles_entre`, `marcar_caches`, `alteracao_cache_ops.registrar`, `teto_ops`, `convidar_recem_escalados`; no React, `Combobox`, `Dialog`, `ConfirmDialog`, `CurrencyInput` |
| II. Padrões | type hints, docstring Google, `ruff check` nos tocados e `ruff format` só nos arquivos novos |
| III. Camadas | núcleo em `app/financeiro/valor_fechado_ops.py` (puro, não comita); endpoints em `app/api/valores_fechados.py`, importado em `app/api/__init__.py` |
| IV. Não quebrar | migration aditiva; vaga fora de pacote segue idêntica (cenário do verify compara a Planilha antes e depois) |
| V, X, XV. Tela e texto | nasce em 390 px; erro no campo; "Valor fechado", "Situação", "Tirar" × "Excluir" |
| VI. Esteira | Nível 1: spec confirmada em 28/12, plano, contrato, tarefas, verify antes do núcleo |
| VIII. Verify | `verify_401.py` escrito antes do núcleo; escrita conferida por conexão separada |
| IX. Dinheiro | `Numeric(10,2)`, `Decimal`, sobra na última vaga; `@manto/money` no React |
| XIII. RBAC | função no início da view; escrita só Superadmin pelo papel real |
| Migrations | `f401a1b2c3d4`, sobre `f400a1b2c3d4`, escrita à mão |

## Decisões de projeto

- **R1. A parte mora em `cache_value`, não numa coluna nova.** Uma coluna própria obrigaria DRE, custo, margem,
  histórico do talento, hora extra, 383 e 399 a aprender o pacote.
- **R2. O vínculo é `event_roles.valor_fechado_pessoa_id`** (FK `SET NULL`). A vaga excluída some do pacote sozinha.
- **R3. A soma se refaz em dois momentos.** Nas portas principais (card do Casting, excluir vaga, "Editar tudo",
  cancelar) e, como rede, em `ressincronizar()`, chamada ao abrir a Planilha, o CSV e o pacote, como
  `_resync_pending_commissions` já faz. São nove portas que excluem vaga e sete que trocam pessoa: depender só de
  gancho em cada uma deixaria a soma errada na primeira porta esquecida.
- **R4. O mês do item** sai de `_pagamentos_roles_entre`: a vaga de pacote entra pela data de pagamento da pessoa
  (a do pacote ou a do último evento vivo dela), não pela do próprio evento. O mesmo filtro serve aos atrasados e
  ao desconto de material.
- **R5. O item da Planilha é o agrupamento dos itens de vaga já prontos**, depois dos anotadores da 368, 383 e 399.
  O valor é a soma dos `amount` e por isso já sai líquido e com o lançado congelado.
- **R6. Marcar é tudo ou nada.** `marcar_caches` recusa vaga de pacote sozinha (`valor_fechado`) e só a aceita pela
  porta do item, com todas as vagas da pessoa. Recusa de uma desfaz todas.
- **R7. Depois do banco, a mudança cai na última vaga**, pelo `registrar` da 368: nasce uma linha de diferença só, já
  aprovada, porque quem altera é o Superadmin.
- **R8. A origem da vaga no pacote** (`valor_fechado_origem`: `criada`, `escalada` ou vazio) diz o que desmarcar a
  casa desfaz.

## Estrutura do código

```text
migrations/versions/f401a1b2c3d4_valor_fechado_por_pessoa.py
app/models.py                              # ValorFechado, ValorFechadoPessoa, duas colunas em EventRole
app/financeiro/valor_fechado_ops.py        # NOVO: regra, divisão, resync, item da Planilha
app/api/valores_fechados.py                # NOVO: leitura e escrita do pacote
app/financeiro/routes.py                   # _pagamentos_roles_entre (R4)
app/financeiro/atrasados_ops.py            # a data do item é a do pagamento
app/financeiro/cobranca_material_ops.py    # marcar_caches (R6)
app/api/financeiro_read.py, financeiro_write.py   # item agrupado, marcação, lote e CSV
app/calendar/{casting_ops,event_ops,hora_extra_ops,cancel_ops}.py  # travas e resync
app/api/{agenda_read,agenda_write}.py      # `valor_fechado` na vaga; 409
app/talent_portal/portal_ops.py, app/email_service.py             # nunca a divisão
frontend/apps/internal/src/{pages,components,lib}  # página, diálogos, Planilha, Casting, edição
frontend/apps/portal/src                   # CacheLine e histórico
```

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa rejeitada |
|---|---|---|
| Verify no espelho `manto_401`, não no `manto_local` | o `manto_local` está em migration de outra branch | refazê-lo apagaria o esquema de outras sessões |
| GET que grava (`ressincronizar`) | a soma tem de estar certa quando o Financeiro paga | gancho em dezesseis portas, sem rede |
