# Quickstart — verificar a 385

## 1. Verify (sem banco)

```powershell
cd C:\tmp\mp385
$env:PYTHONUTF8 = '1'; python specs/385-barra-inferior-celular/verify_385.py
```

Esperado: os cenários 1 a 8 OK. O cenário 6 mostra que o caso de controle foi pego.

## 2. Tipos

```powershell
cd C:\tmp\mp385\frontend; npm run typecheck
```

## 3. Tela (skill `manto-conferir-tela`)

Backend e Vite próprios da worktree, em outra porta (memória "conferir tela em worktree"). No Browser
pane:

| Viewport | O que conferir |
|---|---|
| 390×844 | Barra com 5 ícones (Superadmin) · Início/Agenda/evento acendem certo · Mais abre de baixo, fecha tocando fora, com Esc e escolhendo · Buscar "pagam" → Pagamentos · rodapé fixo de Pagamentos e da calculadora acima da barra · página longa até o fim · tema escuro |
| 390×844 | "Ver como" Casting → Talentos; Figurino → Figurinos; Ensaio → 4 ícones |
| 390×844 | Foco num campo de texto: a barra sai (onde o pane simula o teclado; senão, conferir a regra do hook pelo console) |
| 844×390 | Deitado: nada sob o entalhe, sem rolagem lateral |
| 1280×800 | Sidebar idêntica à de hoje; nenhuma barra embaixo |
| Portal 390×844 | 4 destinos, contador em Convites, mesmo visual do interno |
