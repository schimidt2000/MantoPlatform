---
data: 2026-12-10
situacao: vigente
feature: "385"
dominio: arquitetura
---

# No celular, a navegação é uma barra de ícones embaixo, com um atalho por papel

> **Mudou em parte na 395 (18/12/2026):** o "Buscar" abre a busca geral, não mais o "Ir para…"; o "Mais"
> ficou sem campo de busca; e o computador ganhou a mesma busca (Ctrl+K). Ver
> [busca geral: uma fonte por tipo](2026-12-18-busca-geral-uma-fonte-por-tipo.md). O resto desta nota vale.

## Contexto

A equipe usa o sistema como app instalado no iPhone. Até a 385, no celular o menu era o ☰ do canto
de cima, que abria uma gaveta lateral com cerca de 40 telas em grupos. O dono pediu em 10/12/2026:
"a barra lateral funciona muito bem para computador, mas para celular não funciona tão bem", e quis
ícones embaixo, como no Instagram. A barra só comporta cinco posições, e o menu muda com o papel.

## Decisão

- Abaixo de `lg`, o shell mostra a `BarraInferior` de `@manto/ui` com Início, Agenda, o atalho do
  papel, Buscar e Mais. O ☰ e a gaveta lateral não aparecem; o "Mais" abre o mesmo conteúdo da gaveta
  numa folha de baixo (`FolhaDeBaixo`), e o "Buscar" abre a busca "Ir para…" em tela cheia. O
  computador não muda.
- O atalho do papel sai de `ATALHO_POR_PAPEL` em `apps/internal/src/lib/navigation.tsx`, cuja ordem
  é a precedência (Superadmin/Comercial → Novo evento, Financeiro → Pagamentos, Casting → Talentos,
  Figurino → Figurinos, Marketing → Painel, Artista 3D → Fila de impressão, Revendedor → EducaManto;
  Ensaio sem atalho). Ele só vale se a tela estiver no menu da pessoa.
- A altura da barra é a variável CSS `--barra-inferior`. Todo rodapé fixo de página usa
  `bottom-[var(--barra-inferior,0px)]`. Os `index.html` dos apps instalados levam `viewport-fit=cover`.

## Alternativas descartadas

- **Cada pessoa escolhe os ícones** — oferecida ao dono e recusada em 10/12: mais trabalho, guarda
  preferência por pessoa, e o atalho do papel já resolve.
- **Ícones iguais para todos (com o sino na barra)** — oferecida e recusada: tira o atalho do
  trabalho de cada um; o sino continua na barra de cima.
- **Biblioteca de folha de baixo (`vaul`)** — o Radix Dialog e o framer-motion que o pacote já tem
  bastam.

## Consequências

- Página nova com botão fixo no pé da tela tem de seguir `--barra-inferior`, senão a barra o cobre
  no celular.
- Papel novo precisa de uma linha em `ATALHO_POR_PAPEL` (ou fica sem atalho, com 4 ícones).
  `verify_385.py` prova que nenhum atalho abre o que o menu esconde.
- O Portal do Artista usa a mesma `BarraInferior`, com os destinos dele.
- Sem `viewport-fit=cover`, o iOS devolve 0 em `env(safe-area-inset-*)`: até a 385 o
  `pb-[env(safe-area-inset-bottom)]` do portal e de Pagamentos não fazia nada.

## Fontes

- `docs/03`, entrada 385.
- `specs/385-barra-inferior-celular/spec.md`, `research.md` (R1–R8).
- Complementa [abas de módulo no shell](2026-11-30-abas-de-modulo-no-shell.md).
