# Tasks — Feature 391, Horários separados

- [x] T001 `verify_391.py`: paridade sem turnos contra a `main`, casos #1596 e Grinch + Noel, hora quebrada, recusas (DEVE falhar), Casting 403
- [x] T002 `app/orcamento/turnos.py`: leitura, validação, horas cobradas, período, textos
- [x] T003 `quote_ops.calculate_quote`: conta por pessoa, coordenador e técnico pelo período, colunas iguais, valor único, mensagem, snapshot
- [x] T004 `quote_ops.preco_na_duracao`: sem preço acima de 4h com turnos
- [x] T005 `calendar/routes._compute_performer_caches`: limite por pessoa nas quatro chaves, nota e perfil com o turno
- [x] T006 `calendar/routes._build_orcamento_prefill`: início, fim, duração e descrição dos turnos
- [x] T007 `pdf.py` e `OrcamentoResultadoPage.tsx`: rótulo do valor único do servidor
- [x] T008 `TurnosCard.tsx`, `PerformersEditor.tsx`, `OrcamentoCalculadoraPage.tsx`, `lib/orcamento.ts`: o modo na calculadora
- [x] T009 `EventCreatePage.tsx`, `lib/eventCreate.ts`: Novo evento pelo período
- [x] T010 Portões: `verify_391` 13/13, typecheck das três SPAs, `ruff check`, tela aberta (calculadora, gerar, Novo evento)
- [x] T011 Docs: `docs/01`, `docs/02`, `docs/03`, `docs/05`, nota de domínio, nota de decisão, índice de specs
