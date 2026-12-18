# Modelo de dados — 392

## `event_group_notices` (model `EventGroupNotice`)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `event_id` | Integer FK `calendar_events.id` `ON DELETE CASCADE`, NOT NULL, índice | também apagado em `_clear_event_side_tables` |
| `payload` | JSON NOT NULL | ver abaixo; validado no ops |
| `created_by_user_id` | Integer FK `users.id` `ON DELETE SET NULL`, nulo | |
| `created_by_name` | String(120) nulo | nome no momento (sobrevive ao usuário) |
| `created_at` | DateTime NOT NULL default `utcnow` | |

Migration `f392a1b2c3d4` (aditiva), `down_revision = "f383a1b2c3d4"`.

## `payload`

```json
{
  "titulo": "Entrou evento",                    // 1–80
  "blocos": {"personagens": true, "data": true, "local": true, "sobre": true,
             "observacao": true, "figurino": false},
  "sobre": "…",                                 // 0–1500
  "observacao": "…",                            // 0–300
  "data_texto": "Domingo, 20/12 · 13:00–14:00", // como saiu na imagem
  "local_texto": "Rua …",
  "personagens": [                              // 0–30
    {"nome": "Papai Noel", "quantidade": 2,
     "fonte": "ficha" | "catalogo" | "nenhuma",
     "ficha_id": 12 | null, "ficha_nome": "Papai Noel Russo" | null,
     "foto_url": "/uploads/figurino_photos/…" | null,
     "observacao": "tem que ser o Dornelles"}   // 0–300
  ]
}
```

Validação (ops): tipos, limites acima, `fonte` no conjunto, `foto_url` relativa começando com
`/uploads/` ou `/catalogo/midia/` (ou nula) — impede gravar link externo arbitrário que o painel
depois exibiria. Chaves desconhecidas são descartadas.
