# Tarefas — Feature 401

## Fundação
- [ ] T001 Migration `f401a1b2c3d4` e modelos em `app/models.py`
- [ ] T002 `verify_401.py` com todos os cenários, rodado e vermelho antes do núcleo

## Servidor
- [ ] T003 `valor_fechado_ops.py`: criar e alterar pacote, incluir pessoa, vagas, divisão, depois do banco
- [ ] T004 `ressincronizar` e travas em `casting_ops`, `event_ops`, `hora_extra_ops`, `cancel_ops`
- [ ] T005 Planilha: `_pagamentos_roles_entre`, atrasados, agrupamento, `set-status`, lote, exclusão, CSV
- [ ] T006 `marcar_caches` com a recusa `valor_fechado`
- [ ] T007 `app/api/valores_fechados.py` e o registro em `app/api/__init__.py`
- [ ] T008 `valor_fechado` na vaga, no Portal e no convite por e-mail

## Telas
- [ ] T009 Página "Valores fechados" (lista e detalhe), rota e aba de Pagamentos
- [ ] T010 Diálogo da pessoa: valor, observação, casas, função de apoio, divisão
- [ ] T011 Planilha: linha e cartão do item, seleção, lote e Cora
- [ ] T012 Card do Casting, "Editar tudo" e "Exportar elenco" com "Valor fechado"
- [ ] T013 Portal: agenda e histórico

## Fechamento
- [ ] T014 Verify verde, regressão 368, 383 e 399, `ruff`, `typecheck`
- [ ] T015 Telas abertas em 390 px e desktop
- [ ] T016 Ensaio do Natal de 2026 no espelho: 24 pessoas, soma e Planilha conferidas
- [ ] T017 docs/01, 02, 03, 05, regras de negócio, decisão e índice de specs
