---
data: 2026-08-28
situacao: vigente
feature: "264"
dominio: infraestrutura
---

# Produção no Render; o Railway está banido

## Contexto

- Em 28/08/2026, perto da meia-noite, o Railway suspendeu a conta por "ToS Violation". O único
  recurso enviado foi negado no mesmo dia e o banimento ficou permanente.
- A produção voltou no Render a partir do dump local de 27/08. O dia 27 se perdeu e a equipe
  digitou de novo o que tinha lançado.
- Descobriu-se ali que os arquivos do volume nunca tinham tido cópia fora dele: o que não foi
  recuperado está perdido.

## Decisão

- O `render.yaml` é a única descrição de produção: `manto-backend`, `manto-frontend`,
  `manto-avisos` (desde a 340) e `manto-postgres`. Blueprint e roteiro de contingência
  entraram no mesmo dia (commit `93c5073c`).
- O Railway vira só história. Os quatro arquivos do Railway saíram do repositório na 296.

## Alternativas descartadas

- Não registrado. O registro não diz por que o Render e não outro provedor.

## Consequências

- Backup automático para um Drive compartilhado. A conta de serviço não tem cota no "Meu Drive",
  então o backup só funciona em Shared Drive.
- Todo deploy troca o container: mata processo em `nohup` e limpa o `/tmp`, que é RAM
  (`DEVELOPMENT.md` §Operar a produção).
- Copiar o `.env` local para o painel levou `PORTAL_URL` com localhost à produção (269b) e deixou
  de fora dois tokens dos agentes. Daí veio a regra da
  [variável nova com default real](2026-09-08-env-nova-nasce-com-default.md).
- A 296 revisou o harness inteiro para o Render (constituição 3.0.0).

## Fontes

- `docs/03`, entrada 264 (e a correção sobre o recurso negado na entrada 296).
- [`CONTINGENCIA_RENDER.md`](CONTINGENCIA_RENDER.md) — o registro do incidente.
- `render.yaml` (cabeçalho) · `CLAUDE.md` §2 · constituição, Princípio XIV.
