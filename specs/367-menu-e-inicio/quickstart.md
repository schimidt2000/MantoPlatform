# Quickstart — validar a 367

## 1. Verify (sem banco)

```powershell
$env:PYTHONUTF8 = '1'; .venv\Scripts\python.exe specs\367-menu-e-inicio\verify_367.py
```

Esperado: 9 cenários verdes; o cenário 3 mostra que a busca da pessoa do Casting por "Painel
financeiro" volta vazia.

## 2. Typecheck (três SPAs)

```powershell
cd frontend; npm run typecheck
```

## 3. Telas (Browser pane, skill `manto-conferir-tela`)

Backend e Vite do worktree em portas próprias (memória "conferir tela em worktree"), login com
usuário descartável.

| Tela | O que conferir |
|---|---|
| Menu, Superadmin, tela larga | cinco grupos na ordem; ≤ 28 itens; "Ir para…", a Agenda em destaque e o "+" de "Novo evento" no alto |
| Menu, "Ver como: Comercial" | primeiro grupo Comercial; grupo Financeiro com Gastos, Comissões, PIX recebidos |
| `/orcamento` | abas Calculadora · Histórico · Preços; trocar de aba muda o endereço |
| Busca | "logs" → "Administração › Logs"; "historico" acha as duas; Enter abre; Ctrl+K foca |
| Recolher | recolher "Marketing", recarregar: continua recolhido; abrir `/marketing/painel`: aparece aberto |
| `/` tela larga | lista à esquerda (urgentes primeiro, linha "Em dia"), uma fila à direita; trocar fila; voltar do navegador |
| `/` 390×844 | só a lista; tocar abre a fila; "Filas" volta; sem rolagem lateral |
| Menu 390×844 | gaveta com busca, botão e grupos; abas de `/marketing/painel` quebram em duas linhas |

## 4. Portões

`ruff check specs/367-menu-e-inicio/verify_367.py`; docs do §"Docs a atualizar" da spec;
`/speckit-converge` sem gaps.
