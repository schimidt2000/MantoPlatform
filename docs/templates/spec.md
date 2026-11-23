# NNN — Título curto, nas palavras do dono

**Branch**: `NNN-nome-curto` (da `main`) · **Created**: AAAA-MM-DD · **Status**: Em andamento ·
**Migration**: nenhuma · **Nível**: 2 (correção: um domínio, sem migration) — constituição, Princípio VI

> Modelo da spec curta do **Nível 2** (feature 359). Ela mora em `specs/NNN-nome/spec.md`, na raiz
> do repositório, não no vault. Cresceu (migration, endpoint ou tela nova, segundo domínio)? Vira
> **Nível 1**: `/speckit-specify`, cujo modelo é `.specify/templates/spec-template.md` (o Spec Kit
> lê de lá; não copie aqui). Hotfix de feature entregue herda o número com sufixo (`267b`).
> Apague este bloco.

## Antes de escrever

- Regra de negócio do domínio: `docs/regras-de-negocio/<domínio>.md`.
- Decisões que valem para o que vai mudar: índice em `docs/decisoes/README.md`.
- A spec da feature que esta corrige, se houver: `specs/NNN-…/spec.md`.

## O pedido

O que o dono pediu, citado entre aspas, e o defeito ou a dor que motivou.

## O que muda

- Um item por mudança de comportamento, com arquivo e função quando já se sabe.
- A regra de negócio que muda (e a nota do domínio que será atualizada).

## Verificação

`specs/NNN-nome/verify_NNN.py` contra o `manto_local` (skill `manto-verify`). Cenários:

1. O caminho feliz.
2. O caso de borda que motivou o pedido.
3. O cenário de autorização que **DEVE falhar** (se toca RBAC).

Tela tocada: abrir e conferir (skill `manto-conferir-tela`); superfície pública em 390px.

## Fora de escopo

- O que parece fazer parte disto e não faz (e para onde vai, se for virar outra entrega).

## Decisões tomadas aqui

- Decisão de arquitetura → nota em `docs/decisoes/` pelo modelo `docs/templates/decisao.md`.
