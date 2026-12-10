# Modelo de dados — Feature 383

Migration à mão `f383a1b2c3d4` (aditiva), `down_revision = "f374a1b2c3d4"` (head da `main` em
10/12/2026).

## `event_roles` — coluna nova

| Coluna | Tipo | Nulo | Significado |
|---|---|---|---|
| `cache_lancado` | `NUMERIC(10,2)` | sim | O que o item da própria vaga vale na Planilha depois que o cachê mudou com a vaga No banco ou Paga. NULL = vale o `cache_value` (todo o histórico). |

## `diferencas_de_cache` — tabela nova

| Coluna | Tipo | Nulo | Significado |
|---|---|---|---|
| `id` | `SERIAL` PK | não | |
| `event_role_id` | `INTEGER` → `event_roles.id` `ON DELETE SET NULL` | sim | A vaga. |
| `event_id` | `INTEGER` → `calendar_events.id` `ON DELETE SET NULL` | sim | O evento. |
| `talento_id` | `INTEGER` → `talents.id` `ON DELETE SET NULL` | sim | Quem recebe. |
| `talento_nome` | `VARCHAR(200)` | sim | Nome em texto (sobrevive à vaga). |
| `personagem` | `VARCHAR(120)` | não | |
| `evento_titulo` | `VARCHAR(255)` | sim | |
| `evento_data` | `DATE` | sim | Mês da Planilha (o do evento). |
| `valor` | `NUMERIC(10,2)` | não | Sempre > 0. |
| `payment_status` | `VARCHAR(20)` | não | `nao_pago` \| `no_banco` \| `pago`; padrão `nao_pago`. |
| `aprovada_em` | `TIMESTAMP` | sim | Hora de parede de SP. NULL = aguardando aprovação. |
| `aprovada_por` | `INTEGER` → `users.id` `ON DELETE SET NULL` | sim | |
| `aprovada_por_nome` | `VARCHAR(120)` | sim | |
| `autor_id` | `INTEGER` → `users.id` `ON DELETE SET NULL` | sim | Quem mudou o cachê por último. |
| `autor_nome` | `VARCHAR(120)` | não | |
| `criado_em` | `TIMESTAMP` | não | Hora de parede de SP (`now_sp`). |
| `atualizado_em` | `TIMESTAMP` | não | Última vez que o valor mudou. |

Índices:
- `ix_diferencas_de_cache_event_role_id` (`event_role_id`)
- `ix_diferencas_de_cache_evento_data` (`evento_data`)
- `uq_diferencas_de_cache_aberta_por_vaga` — único em `event_role_id` onde `payment_status = 'nao_pago'`
  (no máximo uma em aberto por vaga).

Sem relationship a partir de `EventRole` nem de `CalendarEvent`, como a `AlteracaoDeCache`: quem anula
o vínculo é o banco. A diferença **em aberto** de uma vaga que deixa de existir é apagada pelo núcleo
(troca, tirada, exclusão pelas portas da 368, "Excluir" da Planilha, exclusão do evento).

## Estados

```
cachê sobe (não Superadmin)   cachê sobe (Superadmin)
            │                          │
   aguardando aprovação ──Aprovar──▶ Não pago ──▶ No banco ──▶ Pago
   (aprovada_em NULL)               (aprovada)
            │ cachê muda de novo, valor diferente → volta a aguardar (ou nasce aprovada, se Superadmin)
            │ cachê volta ao que saiu / pessoa trocada, tirada / vaga excluída → apagada
```

A fechada (No banco ou Pago) nunca muda de valor: subida nova gera outra linha.
