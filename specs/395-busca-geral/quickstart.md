# Quickstart — Feature 395

## Pré-requisitos

- Worktree `C:\tmp\mp395`, branch `395-busca-geral`.
- Espelho `manto_395` (research R9) e a URL em `C:\tmp\mp395\.local-db-url`.

## Rodar o verify

```powershell
$env:DATABASE_URL = (Get-Content C:\tmp\mp395\.local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'; python specs/395-busca-geral/verify_395.py
```

Esperado: os 35 cenários da tabela da spec, com os que devem falhar marcados como "falhou como
devia". Antes do núcleo existir, o verify falha no cenário 1 com 404 em `/api/busca`.

## Portões

```powershell
cd frontend; npm run typecheck
```

```powershell
ruff check app/busca app/api/busca_read.py specs/395-busca-geral/verify_395.py
```

## Conferir a tela

Backend e Vite próprios do worktree, em portas livres (`conferir-tela-em-worktree`), com o
`DATABASE_URL` do `manto_395`. No Browser pane, em 390×844 e depois em desktop:

1. Como Superadmin: tocar em "Buscar", digitar o título de um evento, o número com "#", o nome de uma
   cliente, o nome de um talento e "pagam". Conferir grupos, destaque, "#N", "Ver todos".
2. "Ver como Casting": o mesmo nome de cliente não traz Clientes nem a festa dela.
3. "Mais": menu completo, sem campo de busca.
4. Desktop: Ctrl+K abre o painel; setas, Enter, Esc.
5. Campo vazio: Recentes depois de abrir dois resultados; "Limpar recentes".
6. Rede desligada no DevTools do pane: aviso de erro e "Tentar novamente"; Telas continuam.
7. Tema escuro.

Detalhes do contrato: [contracts/busca.md](./contracts/busca.md). Formas: [data-model.md](./data-model.md).
