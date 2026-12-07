# Como validar — 376

Na worktree `C:\tmp\mp363`, com o espelho `manto_363b` (URL em `.local-db-url`).

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
```

1. **Migration**: `flask db upgrade` (aplica `f376a1b2c3d4`) e `python seed.py`, nessa ordem.
2. **Verify**: `python specs/376-ponto-justificativa-lembretes/verify_376.py` — os 22 cenários da spec.
   Os de recusa (2, 5, 8, 11, 15, 16, 18) devem falhar do jeito descrito.
3. **Regressão**: `python specs/363-ponto-digital/verify_363.py` (31),
   `python specs/363b-sabado-eventual/verify_363b.py` (12) e o verify da 332.
4. **Estático**: `ruff check` nos Python tocados; `cd frontend; npm run typecheck`.
5. **Telas** (skill `manto-conferir-tela`, 390 px): "Meu ponto" com o relógio trocado para uma hora fora
   do previsto (pedido do motivo depois do toque; cancelar não registra; registrar mostra o motivo no
   mês); oferta e estados dos lembretes; "Almoço não batido" no mês. RH: pendência "Batida fora do
   horário" com o motivo e "Marcar como vista"; configuração com "Regras do ponto".
6. **O que só se confere em aparelho de verdade**: a permissão de notificação e a notificação
   chegando. No local o envio fica travado (`WEB_PUSH_SUPPRESS`); o verify dubla o envio.

Contratos: [contracts/api.md](contracts/api.md). Dados: [data-model.md](data-model.md).
