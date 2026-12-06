# Quickstart — 375

Pré-requisito: `C:\tmp\mp375\.local-db-url` aponta para o espelho `manto_375` (dump de 06/12/2026).

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
.\.venv\Scripts\python.exe specs\375-cliente-nao-informou-horario\verify_375.py
.\.venv\Scripts\python.exe specs\339-evento-mudou-avisa-casting\verify_339.py   # regressão do teto por tipo
```

```powershell
cd frontend; npm run typecheck
```

Tela (skill `manto-conferir-tela`, backend e Vite próprios da worktree):

1. Calculadora: 2 personagens, marcar a caixa → horário vazio e desabilitado; memória com "Adicional noturno
   (… · horário não informado pela cliente)"; mensagem sem "• Horário".
2. Desmarcar → horário habilitado e vazio; o adicional some.
3. Salvar, abrir "Recalcular" → a caixa volta marcada.
4. "Novo evento" a partir do orçamento salvo → início vazio e a orientação sob o horário.
