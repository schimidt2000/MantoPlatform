# Checklist de requisitos — UX e paridade de acesso: Menu e Início (367)

**Purpose**: testar a qualidade do que está escrito na spec (clareza, completude, consistência)
antes de implementar — não testa o código
**Created**: 2026-11-30
**Feature**: [spec.md](../spec.md)
**Foco**: UX do menu e do Início; paridade de acesso por papel · **Profundidade**: padrão ·
**Para**: o autor, antes do implement

## Completude dos requisitos

- [x] CHK001 - A estrutura do menu está enumerada item a item, com as abas e os endereços de cada um? [Completeness, Spec §Estrutura do menu]
- [x] CHK002 - Está escrito o que NÃO se junta e por quê? [Completeness, Spec §Estrutura do menu]
- [x] CHK003 - Todas as filas do Início estão nomeadas, inclusive as que hoje não têm cartão? [Completeness, Spec §FR-021, §FR-025]
- [x] CHK004 - Há requisito para o estado de carregamento do Início na silhueta nova? [Completeness, Spec §FR-028]
- [x] CHK005 - Há requisito de teclado e leitor de tela para grupo, aba, busca e lista de filas? [Completeness, Spec §FR-013]

## Clareza dos requisitos

- [x] CHK006 - "Mesma visibilidade de antes" está definido de forma verificável (por endereço, por pessoa)? [Clarity, Spec §FR-003, §Verificação 1–2]
- [x] CHK007 - A regra de ordem das filas (urgente, pendente, em dia) define o que é cada faixa e o desempate? [Clarity, Spec §FR-022]
- [x] CHK008 - A fila aberta por padrão está definida para os três casos (urgente, só pendente, nada)? [Clarity, Spec §FR-024]
- [x] CHK009 - Está claro o que conta como "item" nos limites de 28 e 19? [Clarity, Spec §FR-014]
- [x] CHK010 - O comportamento da busca (o que procura, como compara, o que o Enter faz) está especificado sem adjetivo vago? [Clarity, Spec §FR-009]
- [x] CHK011 - Está dito onde a lembrança dos grupos recolhidos vale (navegador, por pessoa)? [Clarity, Spec §FR-010, §Premissas]

## Consistência

- [x] CHK012 - Os rótulos da tabela do menu seguem a regra de caixa do próprio FR-007? [Consistency, Spec §FR-007]
- [x] CHK013 - A soma "N pendências no total" é coerente com as entradas novas da lista? [Consistency, Spec §FR-025]
- [x] CHK014 - A exceção de "Pós-evento" e "Aniversários" está alinhada entre FR-012, a tabela do menu e o Fora de escopo? [Consistency, Spec §FR-012, §Fora de escopo]
- [x] CHK015 - O "Ver como" tem o mesmo tratamento no menu e nos itens do papel real (Meu ponto, RH)? [Consistency, Spec §História 1 cenário 5]

## Qualidade dos critérios de aceite

- [x] CHK016 - Os critérios de sucesso são mensuráveis sem citar tecnologia? [Measurability, Spec §SC-001–SC-006]
- [x] CHK017 - Cada história aponta o cenário do verify que a prova? [Traceability, Spec §Histórias 1–3]
- [x] CHK018 - Existe um cenário que deve falhar? [Acceptance Criteria, Spec §Verificação 3]

## Cobertura de cenários e bordas

- [x] CHK019 - Está definido o item com uma só aba visível? [Edge Case, Spec §FR-004, §Casos de borda]
- [x] CHK020 - Está definido o comportamento em página de detalhe? [Edge Case, Spec §Casos de borda]
- [x] CHK021 - Está definido o `?fila=` inválido e o servidor antigo durante o deploy? [Edge Case, Spec §Casos de borda]
- [x] CHK022 - Fila que não carregou tem requisito próprio, distinto de "em dia"? [Coverage, Spec §FR-027]
- [x] CHK023 - O celular tem requisito para menu, abas e Início, com largura nomeada? [Coverage, Spec §FR-005, §FR-011, §História 2 cenário 5]
- [x] CHK024 - Navegador sem armazenamento local e busca sem resultado estão cobertos? [Edge Case, Spec §Casos de borda]

## Dependências e premissas

- [x] CHK025 - A dependência da 363 e o ajuste da 365 no merge estão registrados? [Dependency, Spec §Premissas]
- [x] CHK026 - As três decisões do dono (Comissões e PIX no Financeiro, Cancelamentos, caixa dos rótulos) estão registradas como decididas? [Assumption, Spec §Requisitos, nota final]

## Notes

- CHK004, CHK005, CHK009 e CHK013 eram lacunas na primeira leitura; a spec ganhou FR-013, FR-014,
  FR-028 e o complemento do FR-025 antes do plano de tarefas.
