# Specification Quality Checklist: Cartão pelo sistema — cotação e link

**Purpose**: Validar a spec antes do plano
**Created**: 2026-12-08
**Feature**: [spec.md](../spec.md)

## Content Quality

- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous
- [x] Success criteria are measurable
- [x] Success criteria are technology-agnostic (no implementation details)
- [x] All acceptance scenarios are defined
- [x] Edge cases are identified
- [x] Scope is clearly bounded
- [x] Dependencies and assumptions identified

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria
- [x] User scenarios cover primary flows
- [x] Feature meets measurable outcomes defined in Success Criteria
- [x] No implementation details leak into specification

## Notes

- A seção de RBAC e a de verificação citam o caminho do endpoint e o `verify_382.py` porque o modelo de spec da
  Manto pede (Princípios VIII e XIII); o restante fica no "o quê".
- Três pontos ficaram como premissa, não como dúvida: a fórmula do repasse (o SC-002 confere contra o checkout
  real), o plano "Em 1 dia útil" e a validade do link da Entrega 2.
- O gancho `before_specify` (criar a branch) não rodou pelo script: a branch `382-cotacao-e-link-de-cartao` e a
  worktree `C:\tmp\mp382` foram criadas à mão a partir da `origin/main`, porque a pasta principal estava em outra
  branch com alterações soltas e o script erra o número com branches em outras worktrees.
