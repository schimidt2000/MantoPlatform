# Data model — 375

Sem tabela nem coluna nova.

## `OrcamentoHistory.form_snapshot` (JSON em `db.Text`)

| Chave | Tipo | Quando existe | Quem lê |
|---|---|---|---|
| `horario_nao_informado` | `true` | só em orçamento calculado com a caixa marcada | `teto_ops.noturno_do_teto`, o prefill do "Novo evento", o "Recalcular" da calculadora |
| `event_time` | `""` | sempre vazio quando a marca existe (o servidor descarta o horário) | prefill (`start_time`) |

## `OrcamentoHistory.result_snapshot` (o `quote` congelado)

| Chave | Tipo | Quando existe |
|---|---|---|
| `horario_nao_informado` | `true` | só com a caixa; `fmt_time` vem `""` |

## `EventRole`

`cache_cap` e `cache_cap_note` continuam os mesmos campos. Invariante nova, só para evento ligado a orçamento
com a marca: a parcela de noturno do `cache_cap` das vagas que casam com o orçamento existe se, e só se,
`event.start_at.hour >= 19`. `cache_value` e `teto_autorizado` nunca são tocados por esta regra.

## Estados

```text
orçamento sem a marca ──► limite = conta de hoje (noturno pelo event_time do orçamento); horário do evento não mexe
orçamento com a marca ──► criação / vínculo / troca de tipo: noturno pelo início real
                          início cruza as 19h: cache_cap ± adicional da vaga, nota acompanha, EventLog
```
