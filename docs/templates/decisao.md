---
data: AAAA-MM-DD
situacao: vigente
feature: "NNN"
dominio: arquitetura
---

# A decisão numa frase ("Produção no Render; Railway banido")

> Modelo de nota de decisão (feature 359). O arquivo vai em `docs/decisoes/` com o nome
> `AAAA-MM-DD-assunto-curto.md` — data da decisão, não número, para duas worktrees nunca
> criarem o mesmo nome. Depois, uma linha no índice `docs/decisoes/README.md` e um link na
> entrada da feature no `docs/03`. Apague este bloco.
>
> `situacao`: vigente · provisória · substituída (diga por qual nota). `dominio`: infraestrutura ·
> arquitetura · esteira · agenda · financeiro · loja · crm · marketing · outro.

## Contexto

O problema ou a força que obrigou a decidir, com fato concreto: o incidente, o número, a
restrição, o pedido do dono nas palavras dele. Sem isto a decisão parece capricho daqui a seis
meses.

## Decisão

- O que passou a valer, no presente ("o backend drena a caixa", "não existe camada de repositório").
- No máximo três itens; detalhe de implementação fica na spec.

## Alternativas descartadas

- **A alternativa** — por que não. Escreva "não registrado" se ninguém anotou; não invente.

## Consequências

- A regra, o portão ou o hábito que nasceu daqui (e onde está escrito: constituição, CLAUDE.md, código).
- O custo: o que ficou mais lento, mais caro ou mais frágil.
- A armadilha conhecida, se houver.

## Fontes

- `docs/03`, entrada NNN (cite a entrada, não a linha: o 03 cresce pelo topo).
- `specs/NNN-nome/spec.md` · `arquivo:linha` conferido contra HEAD na hora de escrever.
