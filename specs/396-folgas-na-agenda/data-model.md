# Modelo de dados — 396

Nenhuma tabela ou coluna nova.

## Folga (leitura, não gravada)

| Campo | Tipo | Origem |
|---|---|---|
| `tipo` | `"ferias"` \| `"folga"` \| `"ausencia"` \| `"sem_expediente"` | ver research R2 |
| `inicio`, `fim` | `AAAA-MM-DD` | `inicio`/`fim` do lançamento ou da ausência; `dia` duas vezes no dia sem expediente |
| `pessoa` | `{id, nome}` ou `null` | `users`; `null` no dia sem expediente |
| `nome` | texto ou `null` | só no dia sem expediente (`rh_dias_sem_expediente.nome`) |

Regras de leitura (janela `[inicio, fim]`, cruzamento = `registro.inicio <= fim AND registro.fim >= inicio`):

- `rh_ferias_lancamentos`: `tipo='periodo' AND removido_em IS NULL`.
- `rh_ausencias`: `situacao='aceita' AND hora_inicio IS NULL AND tipo <> 'falta'`. O `motivo` não sai.
- `rh_dias_sem_expediente`: `dia BETWEEN inicio AND fim`.

Ordem: por `inicio`, depois pelo nome da pessoa (sem expediente primeiro).

## Folga lançada pelo RH (escrita)

Uma linha em `rh_ausencias`: `tipo='combinada'`, `situacao='aceita'`, `inicio`, `fim`, `motivo` (opcional),
`decidido_por` = autor, `decidido_em` = `created_at` = `relogio.agora()`. Recusa: cruza período de férias vivo
→ 409 `em_ferias`.
