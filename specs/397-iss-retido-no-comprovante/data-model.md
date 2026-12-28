# Modelo de dados — 397

## `event_payments` (modelo `EventPayment`, `app/models.py`)

| Coluna | Tipo | Nulo | Regra |
|---|---|---|---|
| `iss_retido` **(nova)** | `NUMERIC(12,2)` | sim | ISS que o tomador reteve **neste** pagamento. `NULL` = sem retenção. Nunca grava zero nem negativo: vazio e zero viram `NULL` na entrada |

Sem CHECK no banco: o limite depende do valor da venda (outra tabela, soma sobre o grupo) e é
garantido na porta de escrita, sob a trava do grupo. Sem índice: a leitura é por `event_id`, que já
tem.

Migration `f397a1b2c3d4` (`down_revision = "f392a1b2c3d4"`): `ADD COLUMN iss_retido NUMERIC(12,2)`.
`downgrade` remove a coluna. Sem backfill.

## Valores derivados (nada gravado)

| Nome | Onde | Fórmula |
|---|---|---|
| ISS retido do evento | `iss_retido_ops.por_evento(ids)` | Σ `iss_retido` dos comprovantes do evento |
| ISS retido da venda | `VendaResumo.iss_retido`; `iss_retido_ops.por_venda(ids)` | Σ sobre todos os eventos do grupo (cancelados inclusive, como o recebido) |
| Coberto | `VendaResumo.coberto` | recebido − devolvido + ISS retido |
| Saldo | `VendaResumo.saldo` | valor − coberto |
| Excesso de imposto da venda | `_compute_drg` | `max(ISS retido da venda − provisão, 0)` |

## Regras de validação (porta `gravar_comprovante_no_grupo`)

1. Vazio, `null` ou zero → `NULL` (sem retenção); nunca recusado.
2. Negativo ou não numérico → recusa.
3. Venda (o principal do grupo) cancelada → recusa.
4. Venda sem valor, cortesia ou permuta → recusa.
5. Σ ISS retido dos **outros** comprovantes da venda + o novo > 5% × valor da venda → recusa
   (`ISS_ALIQUOTA_MAXIMA`, arredondado a centavo, `ROUND_HALF_UP`).

A regra 5 não olha o valor do próprio comprovante (a retenção de várias parcelas pode vir numa só).

## Estados

O comprovante não tem máquina de estados. A **venda** muda de situação na leitura:
`em aberto → quitada` quando `saldo < R$ 1,00`, e volta quando o ISS retido é retirado ou um
comprovante é excluído (o ISS retido dele sai junto, porque mora na linha).
