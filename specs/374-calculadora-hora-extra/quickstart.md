# Como rodar e conferir — 374

Worktree `C:\tmp\mp374`, espelho `manto_374` (dump de 07/12, `flask db upgrade` desta branch).

## Verify

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
$env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
.venv/Scripts/python.exe specs/374-calculadora-hora-extra/verify_374.py
```

`VERIFY_374_MANTER=1` pula a limpeza e imprime os ids dos eventos descartáveis (semente das telas).

## Portões

```powershell
.venv/Scripts/python.exe -m ruff check app/calendar/hora_extra_ops.py app/api/hora_extra_read.py app/api/hora_extra_write.py app/models.py app/orcamento/settings.py app/api/orcamento_write.py app/api/agenda_read.py app/notificacoes/notificacoes_ops.py migrations/versions/f374a1b2c3d4_hora_extra_do_evento.py specs/374-calculadora-hora-extra/verify_374.py
```

```powershell
cd frontend; npm run typecheck
```

## Telas (390 px)

1. Evento de hoje → Ferramentas → "Calcular hora extra", como Casting (sem valor do cliente) e como
   Comercial (com a conta).
2. Resumo de confirmação de "Aplicar hora extra".
3. Aba Comercial → "Horas extras" com o registro e o "Desfazer".
4. Configurações de Preços → "Hora extra no dia do evento".
