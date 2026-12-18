# Correção 393 — a vaga vazia "FANTI" voltava a cada sincronização da agenda

**Branch**: `393-vaga-fantasma-caixa` (da `main`, `a0a91452`) · **Created**: 2026-12-18 · **Status**: Pronta na branch
· **Migration**: nenhuma · **Nível**: 2 (ajuste num domínio, só backend) — constituição, Princípio VI

## O pedido

Evento 1407 (show de 13/12). O dono pôs o Fanti no evento e escalou o Matheus por R$ 300, além dos R$ 525 da
coordenação. Os dois valores foram pagos (15/12 e 17/12). Hoje (18/12) apareceu na Planilha um Fanti de R$ 0. Nos
dias 16 a 18/12 o Casting removeu a vaga "FANTI" quatro vezes, e ela sempre voltava. O pedido do dono: "inspecione
por que que ele ficou voltando e o que que a gente pode fazer para não acontecer".

## A causa

- A vaga criada pelo sistema ("Adicionar pessoa", `casting_ops.create_role`) guarda o nome como foi digitado:
  `Fanti`. Pela 339, o título do evento recebe o nome em maiúsculas: `… + FANTI`
  (`titulo_ops.acrescentar_personagem`).
- Em toda rodada, `sync_events` (`app/calendar/routes.py`) reconcilia as vagas com o título comparando o nome
  **exato**. Como `FANTI` é diferente de `Fanti`, a função criava uma vaga vazia `FANTI`. A vaga `Fanti` ficava
  porque tem artista (339, FR-023).
- O Casting removia a vaga vazia, e a rodada seguinte (a cada poucos minutos) criava outra. Em 18/12 o Diogo
  escalou o Matheus nessa vaga com cachê R$ 0, e essa é a linha que aparece na Planilha.
- O `titulo_ops` já comparava pela chave normalizada (`chave_do_nome`: sem prefixo, sem acento, sem caixa). Só o
  sync comparava por nome exato.
- Em produção (varredura de 18/12 nos eventos dos últimos 60 dias e futuros), só o 1407 está nessa situação entre
  os eventos que vêm do Google. Os eventos criados pela plataforma não passam por essa reconciliação.

## O que muda

- O sync considera que a vaga existe quando a chave normalizada do nome bate com um personagem do título: não cria
  outra e não apaga a vaga vazia que só difere em caixa ou acento. O nome da vaga fica como está. Escala, cachê e
  pagamento não mudam por causa do sync.
- Continua igual: um personagem novo no título cria a vaga, e uma vaga vazia que o título não pede sai.

## Dado do 1407 (fora do código)

A vaga `FANTI` (id 5195, Matheus, R$ 0, não paga) é duplicata da `Fanti` (id 5168, R$ 300, paga). Depois do deploy
desta correção, o Casting pode removê-la sem que ela volte. Antes do deploy, ela voltaria vazia.

## Verificação

- `verify_393.py`, num espelho `manto_393` do dump de 18/12 02h00 (o `manto_local` está atrás do schema da `main`).
  São duas rodadas reais de `sync_events` num evento descartável "(R&I) FANTI + MÁRIO + LUIGI" com as vagas
  `Fanti` (com artista), `mario` e `Bowser` (vazias). Resultado: nenhuma `FANTI`/`MÁRIO` nova, `LUIGI` nasce,
  `Bowser` sai e a segunda rodada não muda nada. **7/7 verde.**
- O mesmo verify com o `routes.py` da `main` **falha** nos itens 1 e 4 (cria `FANTI` e `MÁRIO` vazias e apaga
  `mario`). Isso reproduz o bug.
- `ruff check` no `routes.py` igual ao da `main` (o único aviso, I001, já existia).

## Fora de escopo

- Gravar o nome da vaga em maiúsculas na criação (`create_role`). O sync passou a tolerar a diferença, e mexer no
  nome mudaria o que o Casting vê.
- Remover a vaga 5195 do 1407: é ação de dado, do Casting ou do dono, depois do deploy.
