# Specification Quality Checklist: ISS retido no comprovante

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-21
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

- As seções "RBAC" e "Verificação" citam endpoints e o arquivo do verify: é o que o modelo de spec da
  Manto pede (constituição, Princípios VIII e XIII), não vazamento de implementação.
- Nenhuma marcação de dúvida: as quatro escolhas que o pedido não fechou (quem corrige, limite de 5%,
  provisão × ISS retido, mês da DRE) estão em "Premissas" e vão ao dono no relatório final.
- Números dos casos de borda (#1326, #1504) conferidos em produção, em modo leitura, em 21/12/2026.
