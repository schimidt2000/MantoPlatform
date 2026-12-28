# Checklist de requisitos: segurança e busca — Feature 395

**Purpose**: Testar a qualidade dos requisitos (não a implementação) em três focos: autorização e
não-vazamento, regra única de texto, experiência no celular e no computador.
**Created**: 2026-12-18
**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [contracts/busca.md](../contracts/busca.md)
**Profundidade**: revisão de PR, feita pelo autor antes das tasks.

## Autorização e não-vazamento

- [x] CHK001 - Para cada tipo de resultado, está escrito quem recebe, por quais campos casa e o que abre? [Completeness, Spec §FR-006]
- [x] CHK002 - A diferença entre "o tipo não é seu" (grupo ausente) e "nenhum resultado" (grupo ausente) está definida de modo que as duas respostas tenham a mesma forma? [Clarity, Spec §FR-005, §FR-012]
- [x] CHK003 - A regra do campo visível cobre todos os caminhos pelos quais um dado de cliente poderia casar (evento, orçamento, pré-contrato, conversa), e não só o grupo Clientes? [Coverage, Spec §FR-010, Contrato §Matriz]
- [x] CHK004 - Está definido o que a linha de cada tipo NÃO pode trazer (dinheiro, cachê, salário, PIX, documento)? [Completeness, Spec §FR-011]
- [x] CHK005 - O papel considerado (efetivo × real) está definido, com o caso de mais de um papel? [Clarity, Spec §FR-013]
- [x] CHK006 - O comportamento para quem só é Revendedor EducaManto está definido (o que recebe e que não leva erro)? [Coverage, Spec §FR-014]
- [x] CHK007 - Está dito onde a decisão de autorização mora, de modo que a tela não possa decidir? [Clarity, Spec §FR-009]
- [x] CHK008 - Os requisitos dos Recentes cobrem perda de papel, "Ver como", saída do sistema e registro excluído? [Edge Case, Spec §FR-032, §FR-034, §Casos de borda]
- [x] CHK009 - Está definido que o termo digitado não é guardado, e o que os Recentes guardam no lugar? [Completeness, Spec §FR-015]
- [x] CHK010 - Há requisito de que todo resultado leve a uma tela que a pessoa consegue abrir? [Consistency, Spec §FR-007]
- [x] CHK011 - O requisito de CPF do talento é coerente com o que o módulo de Talentos já esconde? [Consistency, Spec §FR-006, Contrato §Matriz]
- [x] CHK012 - A divergência entre a busca geral e a busca da tela da Agenda (que casa por cliente para todo papel) está registrada como decisão, e não deixada implícita? [Conflict, Spec §Premissas 1 e 3]
- [x] CHK013 - A resposta sem sessão está especificada? [Completeness, Contrato §Erros]

## Regra única de texto

- [x] CHK014 - Acento, caixa e espaços repetidos estão definidos para todos os tipos, sem exceção por módulo? [Consistency, Spec §FR-016]
- [x] CHK015 - O tratamento de `%`, `_` e demais caracteres especiais está definido? [Edge Case, Spec §FR-017]
- [x] CHK016 - A regra de várias palavras (todas, em qualquer ordem, em qualquer campo do registro) é inequívoca? [Clarity, Spec §FR-018]
- [x] CHK017 - O piso para comparar como telefone ou documento está quantificado? [Clarity, Spec §FR-019]
- [x] CHK018 - O conflito "número de evento × pedaço de telefone" tem regra de ordem? [Conflict, Spec §FR-020, §Casos de borda]
- [x] CHK019 - Está definido se um termo em forma de data também é comparado como texto e telefone, e quais tipos respondem a ele? [Gap → corrigido, Spec §FR-021]
- [x] CHK020 - O mínimo e o máximo de caracteres estão quantificados? [Gap → corrigido, Spec §FR-022]
- [x] CHK021 - A ordem dentro do grupo e a ordem entre grupos têm critério e desempate escritos? [Measurability, Spec §FR-023, §FR-024]
- [x] CHK022 - O teto por grupo e o que aparece quando há mais estão definidos para os dois casos (lista que aceita o termo e lista que não aceita)? [Completeness, Spec §FR-025]

## Experiência no celular e no computador

- [x] CHK023 - O requisito de foco e teclado no primeiro toque nomeia o caso difícil (iPhone com o sistema instalado)? [Coverage, Spec §FR-001]
- [x] CHK024 - As formas de fechar e para onde o foco volta estão definidas? [Gap → corrigido, Spec §FR-004]
- [x] CHK025 - Os estados de campo vazio, um caractere, carregando, sem resultado, erro de rede e falha de um tipo só têm requisito e texto? [Completeness, Spec §FR-030, §FR-032, §FR-033, §Casos de borda, Contrato §Textos]
- [x] CHK026 - A frequência de consulta enquanto se digita tem limite escrito? [Gap → corrigido, Spec §FR-030]
- [x] CHK027 - A navegação por teclado está definida entre grupos, e não só dentro de um? [Clarity, Spec §FR-031]
- [x] CHK028 - Os requisitos de 390 px, alvo de toque, áreas seguras e movimento reduzido são mensuráveis? [Measurability, Spec §FR-035, §SC-006]
- [x] CHK029 - Há requisito de nome acessível para campo, botão de fechar e resultados? [Gap → corrigido, Spec §FR-035]
- [x] CHK030 - A linha do evento com mais de uma cliente tem regra? [Gap → corrigido, Spec §FR-027]

## Notes

- Seis itens acusaram lacuna e a spec foi corrigida no mesmo passo (CHK019, 020, 024, 026, 029, 030).
- O que continua sendo decisão do dono está nas Premissas 1 a 4 da spec.
- A segunda linha de cada tipo ("contexto") é definida no `research.md` R12, não na spec: é detalhe
  de apresentação por tipo.
