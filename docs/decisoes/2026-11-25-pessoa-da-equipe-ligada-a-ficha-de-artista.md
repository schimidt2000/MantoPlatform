---
data: 2026-11-25
situacao: vigente
feature: "363"
dominio: arquitetura
---

# A pessoa da equipe se liga à própria ficha de artista por `users.talent_id`

## Contexto

Quem trabalha na sede é usuário do sistema (`users`); quem é escalado em evento é ficha de artista (`talents`,
via `event_roles`). Nada no banco dizia que as duas eram a mesma pessoa: em 25/11/2026, 8 das 14 pessoas com
salário tinham as duas fichas, casando só por nome ou e-mail. O ponto no evento precisa conferir se a pessoa
"de fato estava escalada naquele evento". O dono: "São a mesma pessoa, só que são dois propósitos diferentes:
um é para as coisas internas, outro é para o evento."

## Decisão

- Coluna `users.talent_id` (FK `talents.id`, `ON DELETE SET NULL`, `UNIQUE`): uma ficha liga a uma pessoa só.
- Quem liga é o RH, na tela da pessoa. O sistema só sugere a ficha por e-mail e por nome sem acento; nunca liga
  sozinho.
- Sem relacionamento do lado de `Talent`: excluir a ficha só anula a ligação, pelo banco.

## Alternativas descartadas

- **Casar por nome ou e-mail a cada consulta** — homônimo ou e-mail trocado ligaria a pessoa à escala de outra.
- **Tabela de ligação à parte** — uma junção a mais para uma relação um para um.
- **Unificar `users` e `talents`** — são propósitos, telas, logins e permissões diferentes; fora de questão
  nesta feature.

## Consequências

- A ligação é fato do cadastro e serve a outras features (o Portal do Artista segue com sessão própria; nada
  mudou lá).
- Sem ficha ligada a pessoa não vê a opção de evento no ponto.
- O critério de "está na escala" mora num lugar só (`ponto_ops._filtro_da_escala`): vaga da pessoa, convite não
  recusado, evento não cancelado, não é ensaio. Recusar o convite não limpa o `talent_id` da vaga, por isso o
  filtro por `invite_status`.

## Fontes

- `docs/03`, entrada 363.
- `specs/363-ponto-digital/spec.md` (FR-027 a FR-029) e `research.md` (R-7, R-11).
- `app/models.py` (`User.talent_id`), `app/rh/cadastro_ops.py` (`_ligar_ficha`).
