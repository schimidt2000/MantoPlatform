---
data: 2026-07-20
situacao: vigente
feature: "144"
dominio: arquitetura
---

# O Flask é uma API JSON estrita e a interface são três SPAs React

## Contexto

- A auditoria da 144 contou 17 blueprints, cerca de 194 rotas e 91 templates Jinja, com
  JavaScript inline pesado: só o `event_detail.html` tinha cerca de 934 linhas.
- É um ERP sem suíte de testes, usado todos os dias pela equipe.
- Antes da 206, o Node e o Flask ficavam em dois endereços e todo `fetch` era cross-origin.

## Decisão

- O Flask responde só JSON em `/api/*`. A interface são três SPAs separadas por público
  (`frontend/apps/{internal,public,portal}`) sobre `@manto/ui`, `@manto/api-client` e
  `@manto/money`.
- A migração é por blueprint, no modelo strangler-fig. Nas palavras do dono, cortar tudo de uma
  vez num ERP sem testes "é um convite ao desastre".
- A sessão é o cookie HttpOnly do Flask-Login. Desde a 206, o `frontend/server.js` serve as SPAs
  e faz proxy para o Flask numa porta só.

## Alternativas descartadas

- **Corte de uma vez (big-bang)** — risco alto sem testes.
- **Um app só, ou dois** — os três públicos têm sessão, tom e pacote diferentes.
- **JWT** — exigiria reescrever a autenticação.
- **Turborepo/pnpm** e **envelope JSON:API** — não justificaram o custo.

## Consequências

- O Jinja segue vivo em parte dos domínios; a remoção está pausada
  ([parada de 20/08](PARADA_REMOCAO_JINJA.md)). Código novo nunca devolve HTML.
- Rota pública nova fora de `/api` exige entrada em `BACKEND_PREFIXES` do `server.js`. Sem isso,
  o Node devolve o `index.html` com status 200 e não acusa erro.
- Um `BACKEND_URL` sem esquema derrubou o Node no dia da virada.

## Fontes

- `specs/144-migracao-react-spa/spec.md` e `research.md` (as opções B escolhidas).
- `docs/historico/200-207.md`, entrada 206 · `docs/00` §2 · `CLAUDE.md` §1.
- Constituição 2.0.0 (changelog no topo da constituição atual).
