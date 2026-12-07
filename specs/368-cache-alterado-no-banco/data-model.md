# Modelo de dados — feature 368

## `alteracoes_de_cache` (nova, `AlteracaoDeCache` em `app/models.py`)

| Coluna | Tipo | Nulo | Observação |
|---|---|---|---|
| `id` | Integer PK | não | |
| `event_role_id` | Integer FK `event_roles.id` `ON DELETE SET NULL` | sim | NULL quando a vaga foi excluída |
| `event_id` | Integer FK `calendar_events.id` `ON DELETE SET NULL` | sim | o evento sobrevive à vaga; NULL se o evento for excluído |
| `tipo` | String(20) | não | `valor_alterado` · `pessoa_trocada` · `pessoa_tirada` · `vaga_excluida` |
| `situacao` | String(20) | não | situação da vaga **antes** da mudança: `no_banco` · `pago` |
| `personagem` | String(120) | não | `character_name` antes |
| `evento_titulo` | String(255) | sim | título na hora (o evento pode sair) |
| `evento_data` | Date | sim | `start_at.date()` na hora — dá o mês da Planilha |
| `valor_antes` | Numeric(10,2) | sim | cachê gravado antes |
| `valor_depois` | Numeric(10,2) | sim | cachê gravado depois (NULL em `vaga_excluida`) |
| `talento_antes_id` | Integer FK `talents.id` `ON DELETE SET NULL` | sim | |
| `talento_antes_nome` | String(200) | sim | nome na hora |
| `talento_depois_id` | Integer FK `talents.id` `ON DELETE SET NULL` | sim | |
| `talento_depois_nome` | String(200) | sim | |
| `autor_id` | Integer FK `users.id` `ON DELETE SET NULL` | sim | |
| `autor_nome` | String(120) | não | |
| `criado_em` | DateTime | não | hora de parede de SP (`now_sp`) |
| `conferido_em` | DateTime | sim | NULL = pendente |
| `conferido_por` | Integer FK `users.id` `ON DELETE SET NULL` | sim | |

Índices: `ix_alteracoes_de_cache_event_role_id (event_role_id)`;
`ix_alteracoes_de_cache_pendentes (criado_em) WHERE conferido_em IS NULL` (parcial, Postgres).

Sem relationship ORM com `EventRole` (evita o ORM tentar apagar ou anular a linha ao excluir a vaga — o
banco faz o `SET NULL`). Na `vaga_excluida`, `event_role_id` já nasce NULL.

## Regra de nascimento (núcleo `alteracao_cache_ops`)

`Foto` (dataclass, tirada antes de mexer): `role_id`, `event_id`, `situacao`, `cache`, `talento_id`,
`talento_nome`, `personagem`, `presenca`.

`registrar(event, role | None, foto, autor_id, autor_nome, agora) -> AlteracaoDeCache | None`:

1. `foto.situacao not in {"no_banco", "pago"}` ou `foto.talento_id is None` ou `foto.presenca` → nada.
2. `role is None` → `vaga_excluida`.
3. `role.talent_id is None` → `pessoa_tirada`.
4. `role.talent_id != foto.talento_id` → `pessoa_trocada`.
5. `(role.cache_value or 0) != (foto.cache or 0)` → `valor_alterado`.
6. senão → nada.

Grava a linha, faz `flush` (para o id), emite o aviso; não comita.

## Transições da situação (`event_roles.payment_status`)

| Mudança | Antes | Depois |
|---|---|---|
| mesmo talento, valor novo | `no_banco`/`pago`/`nao_pago` | **inalterada** (antes: `nao_pago`) |
| talento novo | qualquer | `nao_pago` (card: igual a hoje; "Editar tudo": novo) |
| talento tirado | qualquer | inalterada (vaga sem pessoa não entra na Planilha) |

## Conferência

`conferido_em IS NULL` → pendente. Conferir grava `conferido_em = now_sp()` e `conferido_por`; nunca
muda vaga, valor ou situação.
