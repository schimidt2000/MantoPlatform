# Quickstart — Feature 399

Como provar que a cobrança de material funciona de ponta a ponta. Contratos em
[contracts/api.md](./contracts/api.md); tabelas em [data-model.md](./data-model.md).

## Preparar

- Worktree `C:\tmp\mp399`, branch `399-cobranca-de-material`.
- Banco: espelho `manto_399` (dump noturno), URL em `C:\tmp\mp399\.local-db-url`.
- Antes de qualquer script que chame `create_app()`:

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'
```

- Migration: `flask db upgrade` deixa o head em `f399a1b2c3d4`.

## Verificar

```powershell
$env:PYTHONUTF8 = '1'; python specs/399-cobranca-de-material/verify_399.py
```

Os 18 cenários da spec passam; os marcados "deve falhar" recebem 400, 403, 404 ou 409. Com
`--manter` o verify deixa uma cobrança em aberto e uma vaga com desconto previsto para a conferência
de tela.

```powershell
cd frontend; npm run typecheck
```

```powershell
ruff check app/financeiro/cobranca_material_ops.py app/api/cobrancas_material_read.py app/api/cobrancas_material_write.py app/api/portal_cobrancas.py
```

## Conferir na tela

1. Interno, `/financeiro/cobrancas-de-material` como Figurino: registrar, ver "Aguardando aprovação".
2. Como Superadmin: aprovar; a cobrança vai a "Em aberto".
3. Como Financeiro, `/financeiro/pagamentos`: a linha do cachê mostra o selo "Desconto de material",
   o cachê cheio riscado e o valor a pagar; o resumo do lote do Cora soma o líquido.
4. Marcar a linha como No banco: o saldo da cobrança cai. Voltar a Não pago: o saldo volta.
5. Registrar pagamento com comprovante: a cobrança fica "Quitada".
6. Portal (viewport 390 px), `/cobrancas-de-material`: a cobrança, o saldo e "Estou ciente"; no
   histórico, o cachê descontado.

## Regressão

`verify_383.py` e `verify_368.py` continuam verdes contra o mesmo espelho: a 399 passa pelas mesmas
portas de situação do cachê.
