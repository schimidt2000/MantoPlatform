---
data: 2026-06-04
situacao: vigente
feature: "027"
dominio: arquitetura
---

# Dinheiro só pelo `@manto/money`, no padrão brasileiro

## Contexto

- A 027 (04/06/2026) achou valores crus (`4000`), formato americano (`"{:,.2f}"` → `1,500.00`),
  campos `type=number` sem máscara e formatadores duplicados (`_fmt_brl`, `br_money`).
- A 027 criou `app/money.py` e o `money-mask.js` como fonte única do Jinja. O princípio entrou na
  constituição 1.2.0.
- Na migração para o React, a 144 (20/07/2026, FR-012) exigiu a mesma fonte única e portou o
  `money-mask.js` para TypeScript. O pacote foi criado "mesmo sem tela de valor real", para nenhuma
  fatia futura reinventar o componente.

## Decisão

- No frontend, valor monetário passa por `formatBRL`, `parseBRL`/`digitsToNumber` e pelo
  `MoneyInput` controlado de `@manto/money`. Formatação solta é proibida.
- No backend, `Decimal` com `ROUND_HALF_UP`. Centavos inteiros só existem na fronteira com a
  operadora de pagamento.

## Alternativas descartadas

- Não registrado.

## Consequências

- Constituição, Princípio IX (NÃO-NEGOCIÁVEL). Os comentários do pacote ainda citam
  "Princípio VII", a numeração antiga.
- A máscara já teve duas corridas: a 135 (17/07: digitar R$ 4.250,00 virava R$ 425,00, por
  conflito entre o `oninput` inline e o listener global) e outra em 21/07 (`453c4ffc`). A 135 é
  anterior ao pacote, mas não foi o motivo registrado dele.

## Fontes

- `specs/027-formato-valor-brasileiro/spec.md` · `specs/144-migracao-react-spa/spec.md`, `plan.md` e `tasks.md`.
- `frontend/packages/money/src/formatBRL.ts` e `MoneyInput.tsx` · constituição, Princípio IX.
- `docs/archive/constitution-2.1.0.md` · `docs/archive/changelog.html`.
