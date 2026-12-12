# Specification Quality Checklist: A Manto vira aplicativo de celular (386)

**Purpose**: Validar a spec antes de seguir para o plano
**Created**: 2026-12-12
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

- A seção RBAC cita caminhos de endpoint e a seção Verificação cita o `verify_386.py`: são seções
  obrigatórias do modelo de spec da Manto (Princípios VIII e XIII), não vazamento de implementação. Os
  caminhos estão marcados como indicativos; os nomes finais saem no plano.
- Nenhuma marcação de dúvida ficou na spec. As decisões que só o dono toma estão em "Premissas", marcadas
  com **(dono)**, cada uma com o default adotado e a entrega que ela trava. Nenhuma trava a Entrega 1.
  São seis: publicar a 385; regra e prazo da exclusão de conta; custo do ambiente de demonstração; artista
  menor de idade; texto da política; cadastros das lojas (D-U-N-S, contas, Mac).
- O `research.md` citado na spec é escrito no `/speckit-plan`; o material bruto do levantamento de
  12/12/2026 está em `pesquisa/`.
- A conferência das afirmações sobre as regras das lojas (um conferente por pesquisa, `pesquisa/conferir_*`)
  terminou depois da primeira redação e corrigiu 18 das 143 afirmações que conferiu. Entraram na spec: login e cadastro
  dentro do app (FR-006), "Fale com a Manto" (FR-050), nada de conteúdo digital (FR-051), casca antiga com
  tela nova (FR-055), o Mac com processador da Apple, o teste só pelas faixas das lojas e a dívida do
  "continuar logado ao trocar de celular". O resto vai para o `research.md`.
