# Tarefas — Feature 401

## Fundação
- [x] T001 Migration `f401a1b2c3d4` e modelos em `app/models.py`
- [x] T002 `verify_401.py` com todos os cenários, rodado e vermelho antes do núcleo

## Servidor
- [x] T003 `valor_fechado_ops.py`: criar e alterar pacote, incluir pessoa, vagas, divisão, depois do banco
- [x] T004 `ressincronizar` e travas em `casting_ops`, `event_ops`, `hora_extra_ops`, `cancel_ops`
- [x] T005 Planilha: `_pagamentos_roles_entre`, atrasados, agrupamento, `set-status`, lote, exclusão, CSV
- [x] T006 `marcar_caches` com a recusa `valor_fechado`
- [x] T007 `app/api/valores_fechados.py` e o registro em `app/api/__init__.py`
- [x] T008 `valor_fechado` na vaga, no Portal e no convite por e-mail

## Telas
- [x] T009 Página "Valores fechados" (lista e detalhe), rota e aba de Pagamentos
- [x] T010 Diálogo da pessoa: valor, observação, casas, função de apoio, divisão
- [x] T011 Planilha: linha e cartão do item, seleção, lote e Cora
- [x] T012 Card do Casting, "Editar tudo" e "Exportar elenco" com "Valor fechado"
- [x] T013 Portal: agenda e histórico

## Fechamento
- [x] T014 Verify verde, regressão 368, 383 e 399, `ruff`, `typecheck`
- [x] T015 Telas abertas em 390 px e desktop
- [x] T016 Ensaio do Natal de 2026 no espelho: 23 pessoas, R$ 43.750,00, soma e Planilha conferidas
- [x] T017 docs/01, 02, 03, 05, regras de negócio, decisão e índice de specs
