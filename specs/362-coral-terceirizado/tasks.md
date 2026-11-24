# Tarefas — Feature 362

- [x] T001 `specs/362-coral-terceirizado/verify_362.py` — cenários da spec (antes do núcleo)
- [x] T002 `app/orcamento/coral.py` — padrão, normalizar, validar, aplicar, memória, mensagem, quote/snapshot
- [x] T003 `app/orcamento/settings.py` — `DEFAULTS["coral"]` e normalização no `_migrate`
- [x] T004 `app/orcamento/quote_ops.py` — coral como parte fixa, coordenador zero e valor único no coral sozinho
- [x] T005 `app/api/orcamento_write.py` — salvar o bloco `coral` validado
- [x] T006 `app/orcamento/pdf.py` — linha do coral
- [x] T007 `frontend/apps/internal/src/lib/orcamento.ts` — tipos
- [x] T008 `CoralCard` + integração em `OrcamentoCalculadoraPage.tsx` (estado, payload, recalcular, reset)
- [x] T009 `CoralConfigCard` + integração em `OrcamentoConfigPrecosPage.tsx`
- [x] T010 Portões: verify, typecheck, ruff, tela aberta
- [x] T011 Docs: `docs/01` (contrato), `docs/02` (telas), `docs/03` (entrada + decisão do `produtos_total`)
