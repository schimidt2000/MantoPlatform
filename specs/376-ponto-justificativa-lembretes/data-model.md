# Modelo de dados — 376

Migration à mão `f376a1b2c3d4` (`down_revision = "f363a1b2c3d4"`), aditiva. `downgrade` desfaz na
ordem inversa.

## Colunas novas

| Tabela | Coluna | Tipo | Regra |
|---|---|---|---|
| `ponto_marcacoes` | `justificativa` | `TEXT NULL` | O motivo da batida fora do horário. Só em `origem = 'batida'`, tipo entrada ou saída, sem evento. Até 500 caracteres (validado no núcleo). |
| `site_settings` | `ponto_justificar_apos_min` | `INTEGER NOT NULL DEFAULT 15` | De 5 a 120. Acima desta diferença a batida pede o motivo. |
| `site_settings` | `ponto_lembrete_almoco` | `TIME NOT NULL DEFAULT '12:00'` | Horário único do lembrete do almoço. |
| `users` | `ponto_lembretes` | `BOOLEAN NOT NULL DEFAULT TRUE` | A pessoa quer os lembretes do ponto. Só tem efeito com aparelho registrado. |

## Tabela nova: `ponto_lembretes`

O lembrete que saiu. É a trava contra o envio em dobro (R-7) e o registro do que foi mandado.

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | `SERIAL PK` | |
| `user_id` | `INTEGER NOT NULL` → `users.id` `ON DELETE CASCADE` | |
| `dia` | `DATE NOT NULL` | O dia do lembrete: a data de São Paulo em que ele é devido (`agora.date()`). |
| `tipo` | `VARCHAR(20) NOT NULL` | `CHECK (tipo IN ('entrada','almoco','almoco_volta','saida'))` |
| `enviado_em` | `TIMESTAMP NOT NULL` | Hora do servidor na reserva. |

Restrição: `UNIQUE (user_id, dia, tipo)` — `uq_ponto_lembretes_pessoa_dia_tipo`.

Sem retenção automática: quatro linhas por pessoa por dia. Limpeza fica como dívida se um dia pesar.

## Calculado, nunca gravado

- **Fora do horário**: `ponto_calculo.fora_do_horario(ctx, tipo, quando, limite_min)` →
  `ForaDoHorario(previsto: datetime, diferenca_min: int, sentido: "antes" | "depois")` ou `None`.
- **Pendência "batida a rever" por `fora_do_horario`**: marcação com `justificativa IS NOT NULL` e
  `revista_em IS NULL`.
- **Almoço descontado**: `Resultado.almoco_descontado_min` (0 quando o almoço foi batido, quando o dia
  não fechou ou em dia de evento).
- **Lembretes devidos**: `lembrete_ops.devidos(...)` (R-6).

## Constantes (`app/rh/constantes.py`)

`JUSTIFICAR_APOS_PADRAO_MIN = 15`, `JUSTIFICAR_APOS_MINIMO = 5`, `JUSTIFICAR_APOS_MAXIMO = 120`,
`JUSTIFICATIVA_MAXIMO = 500`, `RECUSA_JUSTIFICATIVA = "justificativa_obrigatoria"`,
`REVER_FORA_DO_HORARIO = "fora_do_horario"`, `SENTIDO_ANTES = "antes"`, `SENTIDO_DEPOIS = "depois"`,
`LEMBRETE_ENTRADA = "entrada"`, `LEMBRETE_ALMOCO = "almoco"`, `LEMBRETE_ALMOCO_VOLTA = "almoco_volta"`,
`LEMBRETE_SAIDA = "saida"`, `LEMBRETE_JANELA_MIN = 20`, `LEMBRETE_TTL_S = 1200`,
`LEMBRETE_ALMOCO_PADRAO = time(12, 0)`, `LEMBRETES_INTERVALO_S = 60`.

`app/push/constantes.py`: `PUBLICO_CONVERSAS = "conversas"`, `PUBLICO_PONTO = "ponto"`.
