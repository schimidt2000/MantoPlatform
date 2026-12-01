# 359 — `docs/` como vault do Obsidian, decisões em notas e as proteções do git

**Branch**: `359-docs-vault-obsidian` (da `main`) · **Created**: 2026-11-23 · **Status**: Pronta, sem
push (`verify_359.py` 13/13) · **Migration**: nenhuma · **Nível**: 2 (docs/harness: nenhuma linha
de comportamento do sistema muda) — constituição, Princípio VI

> Publicar reinicia o backend (~1 min): `CLAUDE.md`, `DEVELOPMENT.md`, `.gitignore` e `scripts/`
> não estão no `buildFilter` do `manto-backend`. Vai no lote da noite.

## O pedido

O dono configurou `docs/` como vault do Obsidian e pediu, depois de aprovar o plano ("Executa o
plano"):

1. "Organize `docs/` em: `00-inicio.md` (índice com links pra tudo), `regras-de-negocio/`,
   `decisoes/` (uma nota por decisão: contexto, decisão, consequências), `specs/` (uma por
   funcionalidade) e `templates/` (um modelo de decisão e um de spec). Mova o que já existe pra
   pasta certa, sem apagar nada."
2. "Use links Markdown com caminho relativo."
3. Uma seção no `CLAUDE.md`: regras de negócio e decisões ficam em `docs/`; ler a spec/regra
   relevante antes de implementar; toda decisão de arquitetura da sessão vira nota em
   `docs/decisoes/`.
4. "Verifique também o que precisamos proteger no git."

## O que muda

- **`docs/regras-de-negocio/`**: o texto das seções §1–§6 do `docs/04`, uma nota por domínio
  (agenda-e-eventos, financeiro, gastos, loja-virtual, portal-do-artista, demais-dominios), mais
  `EspecificacoesEducamanto.md` e `planos.md`. O 04 guarda o endereço de cada seção (numeração
  mantida) e a arquitetura (§0, §7, §8, §9).
- **`docs/decisoes/`**: 13 notas de decisão (12 extraídas do `docs/03`, das specs e da
  constituição, mais a desta reorganização), com as propriedades data, situação, feature e
  domínio. Entram também `PARADA_REMOCAO_JINJA.md` e `CONTINGENCIA_RENDER.md`, mais o índice
  `README.md`.
- **`docs/specs/`**: `README.md` gerado por `scripts/indice_specs.py` (as 281 pastas de `specs/`,
  que continuam na raiz) mais os quatro `PLANO_*`.
- **`docs/templates/`**: `decisao.md` e `spec.md` (spec curta do Nível 2).
- **`docs/00-inicio.md`**: índice com link para tudo.
- **Links**: `git mv` com o nome de arquivo mantido. 186 citações `docs/<arquivo>` trocadas em
  arquivo vivo. Não mudaram o `docs/03`, `historico/`, `archive/`, `novidades/`, a linha de época
  da spec 296 nem o `render.yaml`. O Obsidian passa a criar link Markdown relativo
  (`docs/.obsidian/app.json`) e usa `templates/` como pasta de modelos.
- **Normas**: seção nova no `CLAUDE.md` (§0.1) e §6 ajustado; `docs/00` §3, §8 e §10; constituição
  3.3.0 (Princípio VII e portão "Documentação viva" com `regras-de-negocio/` e `decisoes/`);
  `.specify/templates/` (spec, tasks e checklist) com o mesmo item de docs.
- **Git**:
  - `.gitignore` passa a cobrir `.env.*` (com `!.env.example`), `*.pfx`/`*.p12`/`*.pem`/`*.key`
    e `.marketing-agent-token*`. Em `docs/.obsidian/`, só três arquivos de configuração
    versionam; `docs/.trash/` fica fora.
  - Gancho `scripts/hooks/pre-commit` + `checar_segredos.py`.
  - `deny` de leitura do Claude para `.env`, tokens e `.railway-db-url*`.
  - `docs/backlog/`, que só existia no disco, passa a ser versionado.

## Verificação

`specs/359-docs-vault-obsidian/verify_359.py`, sem banco:

1. Todo link Markdown relativo de `docs/` abre (fora o histórico e os templates).
2. Os movidos estão no lugar novo; nenhum arquivo vivo cita o caminho velho.
3. As linhas do §1–§6 do 04 (na `main` de antes, `551dad44`) estão todas nas notas; o 04 aponta
   para elas.
4. O índice de specs está em dia (`indice_specs.py --conferir`).
5. Toda nota de decisão tem Contexto/Decisão/Consequências e está no índice.
6. O `00-inicio.md` chega a todas as pastas e notas.
7. Os templates têm as seções.
8. `CLAUDE.md`, `docs/00` §10 e a constituição apontam para o vault.
9. O `.gitignore` ignora segredo e estado do Obsidian e versiona o exemplo e a config do vault.
10. Existem os `deny` de leitura.
11. O gancho barra segredo de verdade num repositório descartável: URL de Postgres remoto, chaves
    Anthropic e GitHub, chave privada, `.env`, `.env.production`, `.pfx` e cópia de token. **DEVE
    falhar.**
12. O gancho deixa passar banco local, `<senha>`, `${VAR}` e `.env.example`.
13. O `scripts/novidades.py` segue lendo o `docs/03`.

## Fora de escopo

- Explodir o `docs/03` em uma nota por entrada. Ficaram 12 decisões-semente, e as outras entram
  quando alguém precisar delas.
- Corrigir o `docs/00` §6 item 6, desatualizado desde a 339 (registrado na nota do Google/sync).
- Limpar as 46 worktrees em `C:\tmp` de branches já mergeadas.
- Regra de proteção da `main` no GitHub e conferir se o repositório é privado: o dono faz no site.
