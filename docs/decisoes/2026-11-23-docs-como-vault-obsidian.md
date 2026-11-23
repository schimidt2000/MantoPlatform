---
data: 2026-11-23
situacao: vigente
feature: "359"
dominio: esteira
---

# `docs/` é o vault do Obsidian: regras de negócio e decisões ganham pasta própria, sem mover o que é lido por caminho

## Contexto

- O dono abriu `docs/` como vault do Obsidian e pediu quatro coisas: um índice (`00-inicio.md`),
  `regras-de-negocio/`, `decisoes/` (uma nota por decisão) e `specs/`, mais `templates/`, com
  links Markdown relativos. Também pediu que toda decisão de arquitetura tomada numa sessão vire
  nota.
- Os documentos 00 a 05 já seguiam a regra de uma fonte por fato e eram lidos por caminho pela
  constituição, pelo `CLAUDE.md`, pelas skills, pelo `scripts/novidades.py` e por 314 arquivos
  (1.361 citações, inclusive docstrings do código).
- As specs numeradas (281 pastas) moram em `specs/` na raiz, onde o Spec Kit lê e escreve. O
  `docs/04` misturava regra de negócio (§1–§6) com guia de arquitetura (§0, §7, §8). As decisões
  estavam diluídas no `docs/03` (723 KB).

## Decisão

- 00 a 05, `historico/`, `novidades/`, `archive/` e `backlog/` ficam onde estão.
- `regras-de-negocio/` recebe o texto das seções §1–§6 do 04, uma nota por domínio, e o conteúdo
  comercial. Invariante de domínio nova se escreve ali; o 04 guarda o endereço e a arquitetura.
- `decisoes/` guarda notas de decisão com data no nome e propriedades (data, situação, feature,
  domínio). O `docs/03` continua sendo o registro da entrega e aponta para a nota.
- `specs/` é um índice gerado (`scripts/indice_specs.py`) mais os planos que atravessam várias
  features. As specs numeradas não saem da raiz.
- O Obsidian cria link Markdown relativo e atualiza os links ao mover.

## Alternativas descartadas

- **Mover 00–05 para as pastas novas** — quebraria 1.361 citações sem erro aparente.
- **Copiar as specs para `docs/specs/`** — duas fontes para o mesmo fato; o Spec Kit escreve na raiz.
- **Abrir o vault na raiz do repositório** — o Obsidian não mostra pasta com ponto (a constituição
  em `.specify/` ficaria de fora) e varreria o `frontend/node_modules`.
- **Uma nota por entrada do docs/03** — cerca de 270 entradas, que são por feature, não por decisão.
  Em vez disso, 12 decisões que regem o dia a dia foram extraídas.

## Consequências

- Fonte única redefinida: regra de negócio → `regras-de-negocio/`; decisão de arquitetura →
  `decisoes/`; o resto como antes (`docs/00` §10, `CLAUDE.md` §6, constituição 3.3.0).
- As specs numeradas abrem fora do Obsidian (link para fora do vault).
- Branches abertas que mexem no 04 (317c, 329, 356) levam o trecho para a nota do domínio no merge.
- Publicar a 359 reinicia o backend: `CLAUDE.md`, `DEVELOPMENT.md`, `.gitignore` e `scripts/` não
  estão no filtro de build. Vai no lote da noite.
- O comentário do `render.yaml` ainda aponta o `CONTINGENCIA_RENDER.md` na raiz de `docs/`; ele
  está em `decisoes/`. O `render.yaml` não foi mexido para não disparar o blueprint.

## Fontes

- `specs/359-docs-vault-obsidian/spec.md` e `verify_359.py` · `docs/03`, entrada 359.
