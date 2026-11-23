---
data: 2026-07-03
situacao: vigente
feature: "107"
dominio: esteira
---

# Não há pytest: cada mudança se prova por um `verify_NNN.py` contra o espelho da produção

## Contexto

- O portão da constituição 1.2.0 exigia `pytest tests/`, mas a pasta `tests/` nunca existiu.
- A prática real, vista nas features 104, 105 e 106, era um script com o test client do Flask
  contra uma cópia do banco. A spec 144 fala em cerca de 30 features já verificadas assim.

## Decisão

- A verificação funcional é por mudança, contra o `manto_local` (Postgres, espelho da produção),
  nunca contra o SQLite. Virou regra na 107 (constituição 1.3.0).
- O verify é escrito **antes** do núcleo (constituição 2.2.0, 30/07) e mora em
  `specs/NNN-nome/verify_NNN.py` (3.0.0, 08/09).

## Alternativas descartadas

- **Montar uma suíte pytest do zero** — mudaria a prática no meio do ciclo e exigiria fixtures.
  Ficou no backlog.
- **Instalar o mypy** — geraria centenas de erros legados. Ficou no backlog.

## Consequências

- Escrita se confere por conexão separada. Lição da 257: o autoflush escondeu a falta de commit.
- Todo verify de autorização tem um cenário que DEVE falhar. Requisições fora do `app_context`.
- O espelho traz credenciais reais: `MANTO_SEM_THREADS=1` e as travas de e-mail e calendário são
  obrigatórias (`CLAUDE.md` §4, skill `manto-verify`).
- Ressalva: a frase "os verifies anteriores à 266 vivem em `scripts/db/`" não é exata. Há verifies
  versionados em `specs/` desde a 173; não há entrada que decida a mudança.

## Fontes

- `specs/107-constituicao-auditoria-sistema/research.md` · `specs/144-migracao-react-spa/research.md`.
- Constituição, Princípio VIII · `docs/00` §9 · `DEVELOPMENT.md` §Escrever um verify · `pyproject.toml`.
- `docs/03`, entrada 257.
