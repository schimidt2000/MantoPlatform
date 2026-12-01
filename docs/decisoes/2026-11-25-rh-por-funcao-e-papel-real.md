---
data: 2026-11-25
situacao: vigente
feature: "363"
dominio: arquitetura
---

# O gate do RH é uma função sobre o papel real, sem `permissions`

## Contexto

O painel do RH era a única tela cujo endpoint usava o segundo mecanismo de RBAC, `has_permission("rh.view")`,
e a permissão `rh.view` nunca foi semeada: na prática só o Superadmin entrava, por acaso. A 363 põe atrás
desse gate jornada, ponto, férias e atestado, que é dado de saúde. O dono confirmou em 25/11/2026 que quem
cuida do RH é só o Superadmin.

## Decisão

- `app/rh/acesso.py` tem os dois gates do domínio: `pode_gerir_rh(user)` (Superadmin) e `bate_ponto(user)`
  (acesso ativo e jornada vigente hoje). Cada módulo de API chama `_require_rh()` ou `_require_ponto()` no
  início da view.
- Os dois leem o papel **real** (`user.roles`): o "Ver como" não abre nem fecha o RH, e não muda de quem é o
  ponto.
- O `has_permission("rh.view")` saiu. Nada novo se constrói sobre `permissions`.

## Alternativas descartadas

- **Semear `rh.view` e seguir no mecanismo antigo** — a constituição (XIII) manda não construir sobre
  `permissions`; seria ressuscitar um segundo RBAC.
- **Papel novo `RH` em `RoleName`** — adiado: o dono quer só o Superadmin. A função única deixa a troca em uma
  linha.
- **Papel efetivo, respeitando o "Ver como"** — o Superadmin simulando outro papel perderia o próprio RH no
  meio de uma decisão e, pior, um papel simulado poderia abrir atestado.

## Consequências

- `/api/auth/me` ganhou `bate_ponto` e `pode_gerir_rh` (opcionais no React); o menu mostra "Meu ponto" e "RH"
  por eles, não por papel efetivo.
- Com "Ver como" ligado o Superadmin continua vendo "RH" no menu: é de propósito.
- Sobra um uso de `has_permission`: `user.manage`, que o painel do RH lê para mostrar o atalho "Gerenciar
  usuários" (`docs/05` §7.1).

## Fontes

- `docs/03`, entrada 363.
- `specs/363-ponto-digital/research.md` (R-2, R-3).
- `app/rh/acesso.py`, `app/api/rh_read.py` (`_require_rh`), `app/api/ponto_read.py` (`_require_ponto`).
