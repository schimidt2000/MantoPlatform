# Quickstart — 396

## Verify

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
python specs/396-folgas-na-agenda/verify_396.py
```

`.local-db-url` desta worktree aponta para `manto_396`. Esperado: todos os cenários OK; os cenários 6 e 10 são
os que DEVEM falhar (403) e aparecem como "recusado, como deve".

## Tela

1. Backend desta worktree e Vite em outra porta (memória `conferir-tela-em-worktree`), logado como Superadmin.
2. Lançar férias de teste para duas pessoas que se cruzam em dezembro, uma folga em 31/12 pela ficha do RH, e
   cadastrar 25/12 como dia sem expediente.
3. Agenda → Mês, dezembro: faixas atravessando os dias, empilhadas, Natal como faixa da equipe; tocar numa
   faixa abre a ficha do RH. Janeiro sem evento mostra a grade com as faixas.
4. Agenda → Dia 31/12: "Fora hoje" com o Ruan (Folga).
5. 390 px e tela larga. Papel comum: nenhuma faixa, nenhum pedido a `/api/rh/folgas`.
6. Apagar os dados de teste.
