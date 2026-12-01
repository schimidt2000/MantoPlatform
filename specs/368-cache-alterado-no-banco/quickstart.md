# Quickstart — validar a 368

Pré-requisitos: worktree `C:\tmp\mp368`, `manto_local` atualizado, migration aplicada
(`flask db upgrade` com as variáveis abaixo).

```powershell
$env:DATABASE_URL = (Get-Content C:\Users\schim\Desktop\Manto_Platform\.local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
python specs/368-cache-alterado-no-banco/verify_368.py
```

Esperado: todos os cenários da tabela da spec verdes, o 6b recusado com 403, limpeza no fim.

Tela (Browser pane, backend e Vite próprios da worktree — memória "conferir tela em worktree"):

1. Superadmin num evento passado com vaga No banco: alterar o cachê no card → banner "Este pagamento já
   estava no banco. Os Superadmins foram avisados da alteração."; a situação do card continua No banco.
2. Planilha de Pagamentos do mês do evento: bloco "Alterações depois do banco" com a linha; item marcado
   "era R$ X, agora R$ Y"; "Conferido" some com a marca.
3. Repetir 1–2 em 390 px.
4. Restaurar o valor e a situação da vaga usada.
