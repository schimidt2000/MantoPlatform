# Checklist de requisitos: dinheiro e quem vê o quê (374)

**Propósito**: conferir se os requisitos de dinheiro e de RBAC da spec estão completos e sem ambiguidade
antes das tasks ("teste de unidade do texto", não do código)
**Criada**: 2026-12-07
**Feature**: [spec.md](../spec.md)

## Dinheiro

- [x] CHK001 A regra do valor da pessoa diz a base, o divisor, o ajuste e o arredondamento? [FR-005]
- [x] CHK002 Está dito o que vale quando o cachê combinado é menor que a tabela da função? [FR-005a]
- [x] CHK003 O valor do cliente tem fórmula única, com multiplicador e arredondamento? [FR-011, FR-012]
- [x] CHK004 Está dito o que entra e o que não entra (noturno, fora de SP, show customizado, desconto à
      vista, nota)? [FR-005, FR-013, FR-013a, Esclarecimentos]
- [x] CHK005 Está dito quem carrega o dinheiro (venda) e o que é só informação (linha de acréscimo)?
      [FR-017]
- [x] CHK006 Está dito o que acompanha a venda sozinho e o que não acompanha? [FR-019]
- [x] CHK007 Vaga com cachê no banco ou pago tem comportamento definido ao aplicar e ao desfazer?
      [FR-019a, FR-026, FR-027]
- [x] CHK008 O limite de cachê tem regra na aplicação e no desfazer? [FR-017, FR-026]
- [x] CHK009 Duas horas extras no mesmo evento: soma e ordem do desfazer definidas? [FR-023, FR-027]
- [x] CHK010 As vagas que não entram na conta estão listadas com o motivo? [FR-007, FR-009a]

## Quem vê o quê

- [x] CHK011 Cada ação tem a lista de papéis? [seção RBAC]
- [x] CHK012 O corte do Casting está dito como corte na resposta, não só na tela? [FR-030, RBAC]
- [x] CHK013 Está dito o que o aviso do sino leva para cada lado? [FR-022]
- [x] CHK014 O "Ver como" tem regra? [FR-031]
- [x] CHK015 Há cenário de verify que deve falhar para cada recusa? [verify 9a, 10, 11, 12, 15b, 16]

## Notas

- A Comercial vê o valor a mais de cada pessoa e não o cachê inteiro: é a regra de hoje do card do
  elenco, registrada no `research.md` (R9), não na spec.
