---
data: 2026-09-08
situacao: vigente
feature: "296"
dominio: infraestrutura
---

# Variável de ambiente nova nasce com default real em `app/config.py`; o env só sobrepõe

## Contexto

- Na migração para o Render (28/08), os `sync: false` foram copiados do `.env` local para o
  painel. `AUDIT_AGENT_TOKEN` e `MARKETING_AGENT_TOKEN` ficaram de fora, e os agentes semanais
  passaram a responder 404 (`docs/05`, dívida 21).
- `PORTAL_URL=http://localhost:5000` entrou em produção, e o link de redefinição de senha ficou
  morto (269b).
- A 269 já tinha dado default real, mas manteve a leitura do env para os e-mails do servidor, e
  isso falhou. A lição ficou registrada na 269b: "default cobre o esquecimento; não cobre o
  preenchimento errado".

## Decisão

- "Env nova é dívida operacional": o default real fica em `app/config.py`, e o env só sobrepõe.
- Segredo sem default possível: o `create_app` registra a ausência no log, e a feature entra no
  `docs/05` como desligada.

## Alternativas descartadas

- **Só default, mantendo a leitura do env (269)** — falhou com o preenchimento errado.

## Consequências

- `_url_para_fora` recusa endereço local e registra o caso em `AVISOS_DE_URL`. `PORTAL_URL` saiu
  do `render.yaml`.
- Os dois tokens dos agentes seguem com default vazio (são segredos), e o `create_app` não avisa a
  falta deles; os de WhatsApp e Instagram avisam. Dívida 21: o token de marketing foi conferido em
  17/11, o de auditoria não.

## Fontes

- Constituição, Princípio XIV · `CLAUDE.md` §2.
- `docs/03`, entradas 269, 269b e 296 · [`CONTINGENCIA_RENDER.md`](CONTINGENCIA_RENDER.md).
- `docs/01` §5 · `docs/05`, dívida 21 · `app/config.py` · `app/__init__.py` (avisos de segredo ausente).
