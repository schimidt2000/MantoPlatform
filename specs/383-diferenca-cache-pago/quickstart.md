# Quickstart — validar a 383

Pré-requisitos: worktree `C:\tmp\mp383`, espelho `manto_383` (dump de 10/12) com a migration aplicada.

```powershell
$env:DATABASE_URL = (Get-Content C:\tmp\mp383\.local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
flask db upgrade
python specs/383-diferenca-cache-pago/verify_383.py
```

Esperado: cenários 1 a 13 verdes, 2 e 2b recusados, limpeza no fim.

Tela (backend e Vite próprios da worktree, em outra porta):

1. Card do Casting num evento passado com vaga Paga: subir o cachê → frase com a diferença.
2. Planilha do mês do evento: item da vaga com o valor que saiu; linha "Diferença de cachê" com o selo
   "Aguardando aprovação", sem caixa de seleção; "Aprovar" só para o Superadmin.
3. Aprovar → a linha vira Não pago, entra na seleção e no resumo do lote do Cora.
4. Baixar o cachê abaixo do que saiu → "Pago a mais" no item e no bloco de alterações.
5. Portal do artista (histórico): "Pago em parte" e "A receber" na vaga.
6. Repetir 2 e 5 em 390 px. Restaurar a vaga usada.
