# 404 — Quem recebe cada novidade: por evidência, não por palpite

**Branch**: `lote-2312` (sem branch própria) · **Created**: 2026-12-23 · **Status**: em produção desde 23/12/2026 ·
**Migration**: nenhuma

> Nível 2, harness: muda a skill `manto-novidades` e o `scripts/novidades.py`. Nada que o sistema serve.

## O pedido

O dono, em 23/12/2026: "Preciso que revise as políticas de classificação de quem deve receber e otimize". E:
"Tem algumas mini correções que valem ser notificadas mas não precisam de um tempo longo no vídeo. Podem ser
citadas brevemente ao final do vídeo, se for do interesse do destinatário."

## O problema

O script sugeria o grupo pelo **nome do arquivo tocado**: quem mexia em `components/EventDetail/` "era de Vendas",
quem mexia em `pages/Financeiro` "era de ninguém". A regra errava nos dois sentidos: a busca geral toca arquivo de
todo módulo, e a cobrança de material, que Figurino e Casting usam, mora em `financeiro/`. E o que valia para todos
se repetia em cada grupo.

## O que muda

- **Evidência.** `scripts/novidades.py` lê a seção RBAC da spec e os portões que o código ganhou (`RoleName.X`,
  `hasRole(…)` e os portões com nome, `_CAN_X`, traduzidos em papéis a partir do próprio código). O palpite pelo
  arquivo só aparece quando não há evidência, e vem dito que é palpite.
- **Política escrita na skill**: quem usa ou sente o efeito · quanto pesa (`muda`, `ajuda`, `correcao`,
  `nao-avisar`) · se pode ir para o grupo. Assunto de cachê, salário, folga, dívida e contrato vai só para a Maria
  Gabriella até o dono autorizar o grupo.
- **Tabela por rodada**, `docs/novidades/<data>.destinos.json`: dela saem a tabela "Quem recebe o quê" e as linhas do
  "E mais" no fim de cada vídeo. `--conferir` acusa mudança esquecida, destino sem evidência e excesso por pessoa.
- **Tetos por grupo**: 2 vídeos, 3 itens principais, 4 linhas no "E mais". O que vale para todos vai uma vez, no
  geral.
- **Grupo sem novidade própria não recebe mensagem.** Muda o costume das rodadas anteriores; assim foi a
  rodada de 23/12, aprovada pelo dono.

## Verificação

`verify_404.py` 7/7, sem banco e sem rede: papéis da spec, portão pelo nome, só linha nova do diff, histórico real,
tabela certa, sete tabelas erradas que DEVEM ser acusadas e os tetos.

## Fora de escopo

- O kit de vídeo (`C:\tmp\manto-novidades-kit`), que não é versionado: o que mudou nele está no `LEIA-ME.md` de lá.
- Escolher o destinatário sozinho: o script mostra a evidência, quem decide é quem escreve, e o dono aprova.
