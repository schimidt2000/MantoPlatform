# Roteiro de conferência — 397

Contratos em [contracts/api.md](./contracts/api.md); regras em [data-model.md](./data-model.md).

## Preparar (PowerShell, na raiz da worktree)

```powershell
$env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'
.venv\Scripts\python.exe -m flask db upgrade
```

`.local-db-url` desta worktree aponta para o espelho `manto_397` (dump de produção de 21/12/2026).
Sem as três variáveis o app sobe as threads de fundo com credencial real — não rode sem elas.

## Verify

```powershell
$env:PYTHONUTF8 = '1'; .venv\Scripts\python.exe specs\397-iss-retido-no-comprovante\verify_397.py
```

Esperado: os nove cenários da spec em verde, com os dois que **devem falhar** (3 e 6) recusando.
Antes do núcleo, o mesmo comando falha por faltar a coluna.

## Portões

```powershell
cd frontend; npm run typecheck; cd ..
.venv\Scripts\python.exe -m ruff check app specs\397-iss-retido-no-comprovante migrations\versions\f397a1b2c3d4_iss_retido_no_comprovante.py
```

## Tela (skill `manto-conferir-tela`; backend e Vite próprios, por `127.0.0.1`)

1. Evento com venda e sem pagamento → aba Comercial → "Inserir comprovante" com valor recebido menor
   que a venda e o ISS retido que completa: aparece "Quitado", o resumo cita o ISS retido, a linha do
   comprovante mostra o valor dele.
2. Como Superadmin, corrigir o comprovante: retirar o ISS retido → volta o "falta"; informar de novo.
3. Digitar um ISS retido absurdo (acima de 5% da venda): a recusa aparece junto do campo e o que foi
   digitado continua lá.
4. Home → lista de cobranças: a venda quitada pela retenção não está; a que ainda tem saldo mostra o
   saldo já descontado e cita o ISS retido.
5. Painel Financeiro do mês do evento: "A receber" sem o ISS retido; na DRE, a sublinha do ISS retido
   sob os impostos.
6. Repetir 1 e 2 em 390 px: sem rolagem lateral, os dois campos de dinheiro com rótulo visível.
