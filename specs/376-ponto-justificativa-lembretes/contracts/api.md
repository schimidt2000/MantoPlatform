# Contratos da API — 376

Erros no envelope de `json_error` (`docs/00` §5). Recusa de domínio do RH: `{error, codigo, ...extras}`.
Campos novos de leitura são opcionais para a tela (deploy troca backend e bundle em minutos diferentes).

## Alterados

### `POST /api/ponto/marcacoes` — logado com jornada vigente

Corpo ganha `justificativa?: string`.

- **409** `codigo: "justificativa_obrigatoria"` quando a batida é de entrada ou saída na sede, a
  diferença para o previsto passa do limite e não há motivo (ausente ou só espaços). Extras:
  `previsto: "17:00"`, `agora: "16:00"`, `diferenca_min: 60`, `sentido: "antes" | "depois"`. Não grava
  marcação nem tentativa.
- **400** `fields.justificativa` quando o motivo é exigido e passa de 500 caracteres (o erro de campo
  do RH é 400, `app/rh/erros.py::campo`).
- **201** como hoje. `marcacao.justificativa` vem com o texto guardado, ou `null`.

### Marcação (em todo payload que a traz)

```json
{ "id": 1, "tipo": "saida", "hora": "16:00", "justificativa": "Consulta do meu filho." }
```

### `GET /api/ponto/meu` — logado com jornada vigente

Acrescenta:

```json
{ "lembretes": { "ligado": true } }
```

e, em cada dia de `mes.dias`, `almoco_descontado_min: number`.

### `GET /api/push/chave`, `POST /api/push/aparelhos`, `DELETE /api/push/aparelhos`

Gate ampliado: COMERCIAL, SUPERADMIN **ou** jornada vigente. Corpo e respostas iguais.

### `GET /api/rh/dashboard` (`rh_leitura.painel`) — SUPERADMIN

Acrescenta:

```json
{ "regras": { "justificar_apos_min": 15, "lembrete_almoco": "12:00" } }
```

### `GET /api/rh/pendencias` — SUPERADMIN

Só dias até ontem (regra da 363: hoje nunca é pendência). O item `batida_a_rever` aceita
`motivo: "fora_do_horario"` e leva, sempre que houver:

```json
{
  "justificativas": [
    { "marcacao_id": 9, "tipo": "saida", "hora": "15:00", "texto": "Consulta do meu filho.",
      "previsto": "16:00", "diferenca_min": 60, "sentido": "antes" }
  ]
}
```

`previsto`, `diferenca_min` e `sentido` vêm `null` quando o dia já não tem previsto (jornada alterada).

### `GET /api/rh/pessoas/<id>/ponto` — SUPERADMIN

Cada marcação traz `justificativa`; cada dia traz `almoco_descontado_min`; `rever` pode ser
`{motivo: "fora_do_horario", marcacao_ids, justificativas}`.

## Novos

### `PUT /api/ponto/lembretes` — logado com jornada vigente, sobre si

Corpo `{ "ligado": boolean }`. **200** `{ "lembretes": { "ligado": boolean } }`. **400**
`fields.ligado` se não for booleano. **403** sem jornada vigente.

### `PUT /api/rh/regras-do-ponto` — SUPERADMIN

Corpo `{ "justificar_apos_min": number, "lembrete_almoco": "HH:MM" }` (os dois obrigatórios).
**200** `{ "regras": { "justificar_apos_min": 15, "lembrete_almoco": "12:00" } }`.
**400** `fields.justificar_apos_min` fora de 5 a 120 ou não inteiro; `fields.lembrete_almoco` fora do
formato. **403** para quem não é Superadmin.

## Notificação (corpo entregue ao service worker — contrato da 332, sem mudança)

```json
{ "titulo": "Hora de bater o ponto", "corpo": "Sua entrada está prevista para as 08:00.",
  "link": "/ponto", "tag": "ponto-entrada-2026-12-07" }
```
