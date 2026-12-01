---
data: 2026-07-21
situacao: vigente
feature: "146"
dominio: arquitetura
---

# O núcleo de negócio mora em `*_ops.py` puro; o endpoint só valida RBAC; não há camada de repositório

## Contexto

- Para a API servir o casting sem duplicar o handler Jinja (cerca de 90 linhas de regra, com
  e-mail e limite), a 146 extraiu o núcleo para `app/calendar/casting_ops.py`, e o Jinja virou um
  invólucro fino. Foi o primeiro `_ops.py`.
- A constituição 2.1.0 ainda declarava a cadeia "Serviço → Repositório → Modelo" e RBAC "via
  decorators ou middlewares", coisas que o código nunca teve.

## Decisão

- Camadas reais: endpoint em `app/api/<dominio>_{read,write}.py` → `app/<dominio>/<nome>_ops.py`
  → models. O ops não importa `flask.request`.
- O gate de RBAC é uma função chamada no início da view, nunca decorator herdado do Jinja.
- Não existe camada de repositório, e não se cria uma. A regra virou texto na constituição 3.0.0,
  feature 296, em 08/09/2026.

## Alternativas descartadas

- **Reimplementar a regra na API** — duas cópias divergiriam.
- **Manter a camada de repositório da 2.1.0** — saiu na 3.0.0 sem justificativa registrada; o
  código nunca a teve.

## Consequências

- Exceções conhecidas: `calendar` e `financeiro` (`docs/00` §7). O `app/calendar/routes.py`
  exporta 39 símbolos privados por import tardio (achado da 217). Não refatore sem ler.
- A 243 achou 5 módulos importando lógica de `routes.py`. Desde então, rode `grep` antes de apagar
  um blueprint.
- Na 257, a extração esqueceu o commit: o comprovante aparecia na tela e sumia no refresh.
- Modelos a copiar: gastos ([regras](../regras-de-negocio/gastos.md)) e o Portal do Artista
  ([regras](../regras-de-negocio/portal-do-artista.md)).

## Fontes

- `specs/146-agenda-escrita-casting/research.md` · constituição, Princípios III e XIII.
- `docs/03`, entradas 217, 243 e 257 · `docs/00` §5 e §7 · `CLAUDE.md` §1.
