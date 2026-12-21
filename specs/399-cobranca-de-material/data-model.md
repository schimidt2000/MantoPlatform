# Modelo de dados — Feature 399

Migration à mão: `migrations/versions/f399a1b2c3d4_cobrancas_de_material.py`,
`down_revision = "f392a1b2c3d4"`. Só cria; o `downgrade` apaga as duas tabelas.

Relógio: todas as datas com hora são **hora de parede de São Paulo, naive** (`now_sp()`), como a 383.

## `cobrancas_de_material` (`CobrancaDeMaterial`)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `talento_id` | FK `talents.id` `ON DELETE SET NULL`, índice | a pessoa cobrada |
| `talento_nome` | String(160) NOT NULL | guardado na criação |
| `material` | String(160) NOT NULL | o que foi |
| `tipo` | String(12) NOT NULL | `perdido` \| `danificado` (CHECK) |
| `event_id` | FK `calendar_events.id` `ON DELETE SET NULL` | opcional |
| `evento_titulo` | String(255) | guardado |
| `evento_data` | Date | guardado |
| `valor` | Numeric(12,2) NOT NULL | CHECK `> 0` |
| `forma` | String(20) NOT NULL | `desconto_cache` \| `pagamento_direto` (CHECK) |
| `valor_por_cache` | Numeric(12,2) NULL | NULL = o cachê inteiro; CHECK `IS NULL OR > 0` |
| `observacao` | Text | |
| `fotos` | Text | JSON `["url", …]`; ler por `fotos_list` (tolerante) |
| `autor_id` / `autor_nome` | FK `users.id` `SET NULL` / String(120) | quem registrou |
| `criado_em` / `atualizado_em` | DateTime NOT NULL | |
| `aprovada_em` / `aprovada_por` / `aprovada_por_nome` | DateTime / FK `users.id` `SET NULL` / String(120) | NULL = aguardando |
| `cancelada_em` / `cancelada_por` / `cancelada_por_nome` / `cancelamento_motivo` | DateTime / FK / String(120) / Text | |
| `ciente_em` | DateTime NULL | "Estou ciente" do Portal |

Índices: `talento_id`; `(aprovada_em, cancelada_em)` para a lista.

**Situação (derivada, nunca gravada)**: `cancelada` se `cancelada_em`; senão `aguardando_aprovacao`
se `aprovada_em IS NULL`; senão `quitada` se saldo = 0; senão `em_aberto`.

**Transições**

```text
(criar) ──> aguardando_aprovacao ──aprovar──> em_aberto <──desfazer/excluir lançamento── quitada
                    │                             │  └────────lançamento zera o saldo────────^
                    └──cancelar / excluir         └──cancelar──> cancelada
(criar por Superadmin) ──> em_aberto
```

## `cobranca_material_lancamentos` (`CobrancaMaterialLancamento`)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `cobranca_id` | FK `cobrancas_de_material.id` `ON DELETE CASCADE` NOT NULL, índice | |
| `tipo` | String(12) NOT NULL | `desconto` \| `pagamento` (CHECK) |
| `valor` | Numeric(12,2) NOT NULL | CHECK `> 0` |
| `data` | Date NOT NULL | desconto: o dia em que foi gravado; pagamento: a data informada |
| `event_role_id` | FK `event_roles.id` `ON DELETE SET NULL`, índice | só no desconto |
| `event_id` | FK `calendar_events.id` `ON DELETE SET NULL` | |
| `evento_titulo` / `evento_data` / `personagem` | String(255) / Date / String(120) | guardados |
| `comprovante` | String(255) | só no pagamento |
| `autor_id` / `autor_nome` | FK `users.id` `SET NULL` / String(120) | |
| `criado_em` | DateTime NOT NULL | |

Restrições:
- `UNIQUE (cobranca_id, event_role_id) WHERE event_role_id IS NOT NULL` — no máximo um desconto por
  cobrança em cada vaga (segunda barreira do clique duplo).
- CHECK `tipo = 'desconto' OR event_role_id IS NULL`.

## Invariantes

1. `Σ lançamentos da cobrança ≤ valor` (garantida pela trava da cobrança em toda escrita; FR-011).
2. Lançamento de desconto com `event_role_id` só existe enquanto a vaga não está Não pago (R2).
3. Num mesmo cachê, `Σ descontos da vaga ≤ coalesce(cache_lancado, cache_value)`.
4. `EventRole.cache_value` nunca muda por causa de cobrança (FR-012).
5. Cobrança aguardando ou cancelada não entra no previsto. Cobrança cancelada mantém os lançamentos.

## O que não muda de esquema

`event_roles`, `talents` e `users` não ganham coluna. Papel novo: nenhum. `seed.py`: nada.
