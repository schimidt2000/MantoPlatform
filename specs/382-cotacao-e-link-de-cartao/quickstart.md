# Como conferir — 382, Entrega 1

## Verify

```powershell
$env:DATABASE_URL = (Get-Content C:\Users\schim\Desktop\Manto_Platform\.local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'; python specs/382-cotacao-e-link-de-cartao/verify_382.py
```

Esperado: os onze cenários da spec verdes; os quatro marcados "deve falhar" recusando (400, 403, 401).

## Typecheck e lint

```powershell
cd frontend; npm run typecheck
```

```powershell
ruff check app/orcamento/cartao.py app/api/cartao_read.py app/api/orcamento_write.py app/orcamento/settings.py
```

## Telas (Browser pane, 390 px e tela larga)

1. **Resultado do orçamento**: gerar um orçamento, tocar em "Ver no cartão" numa duração; conferir doze linhas, o
   valor-base no título, "Copiar valores do cartão" → "Valores copiados".
2. **Página do evento**: venda com saldo → "Quanto fica no cartão" abre sobre o que falta; trocar o valor e ver a
   tabela refazer; venda quitada → campo vazio pedindo o valor.
3. **Config. Preços**: seção "Cartão de crédito" com doze campos; salvar 7,50 em 3x e reabrir a cotação; digitar 0
   e ver o erro no campo. Restaurar 7,01.

## Conferência contra a operadora (SC-002, antes de avisar a equipe)

Pedir ao dono o que o app da InfinitePay mostra para dois valores (ex.: R$ 1.000,00 e R$ 2.350,00) em 1x, 6x e
12x, e comparar com a tabela do sistema. Diferença além de centavos: rever a fórmula (`research.md` R1) ou a
tabela (plano de recebimento diferente do "Em 1 dia útil").
