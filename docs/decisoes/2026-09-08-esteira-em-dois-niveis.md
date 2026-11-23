---
data: 2026-09-08
situacao: vigente
feature: "296"
dominio: esteira
---

# Toda mudança segue uma esteira de dois níveis: feature (Nível 1) ou correção (Nível 2)

## Contexto

- O harness parou em 30/07 e o sistema seguiu sem ele. A constituição 2.2.0 dizia Railway,
  prometia comandos `/speckit.X` que não existem e não tinha a regra de RBAC.
- O `converge` abortava em 14 das 20 pastas recentes, porque exige `plan.md`. A última esteira
  completa tinha sido a 255 (20/08): seis semanas de esteira praticada diferente da declarada.
- Uma auditoria multi-agente confirmou 148 achados. O dono pediu para "voltar a trabalhar
  diretamente com spec kit".

## Decisão

- **Nível 1 (feature):** migration, endpoint ou tela nova, mais de um domínio, ou o dono chamou de
  feature. Roda os oito comandos, com hífen: specify, clarify, plan, checklist, tasks, analyze,
  implement e converge.
- **Nível 2 (correção):** `spec.md` curto, `verify` e entrada no `docs/03`. Nas palavras do dono,
  "é o que o repositório pratica".
- **Regra Zero:** o número nasce em `specs/`; o `docs/03` só registra a entrega.

## Alternativas descartadas

- Não registrado.

## Consequências

- Correção que precisar de migration ou de um segundo domínio vira Nível 1 antes de codar.
- No Nível 2 só o `/speckit-clarify` roda; os outros exigem `plan.md` e abortam.
- Hooks de auto-commit desligados, `.claude/` versionado, `deny` para `git add -A`.
- Armadilha: `/speckit-constitution` sobrescreve a constituição inteira; por isso a 3.0.0 foi
  escrita à mão. Modelo da spec curta: [`templates/spec.md`](../templates/spec.md).

## Fontes

- `docs/03`, entrada 296 · `specs/296-revisao-harness/spec.md`.
- Constituição, Princípio VI e changelog da 3.0.0 · `CLAUDE.md` §3.
