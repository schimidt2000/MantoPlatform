# Contratos — 396

## `GET /api/rh/folgas?inicio=AAAA-MM-DD&fim=AAAA-MM-DD`

Só Superadmin real (403 `{"error": "Sem permissão"}` para os outros). 400 com `fields.inicio`/`fields.fim`
quando falta data, a data é inválida, `fim < inicio` ou a janela passa de 100 dias.

```json
{
  "folgas": [
    {"tipo": "sem_expediente", "inicio": "2026-12-25", "fim": "2026-12-25", "pessoa": null, "nome": "Natal"},
    {"tipo": "ferias", "inicio": "2026-12-28", "fim": "2027-01-10", "pessoa": {"id": 3, "nome": "Erika Lopes Soares"}, "nome": null},
    {"tipo": "folga", "inicio": "2026-12-31", "fim": "2026-12-31", "pessoa": {"id": 12, "nome": "Ruan Augusto"}, "nome": null}
  ]
}
```

## `POST /api/rh/pessoas/<id>/folgas`

Só Superadmin real. Corpo `{"inicio": "2026-12-31", "fim": "2026-12-31", "motivo": "Combinado no fim de ano"}`
(`fim` opcional = `inicio`; `motivo` opcional).

- 201 `{"ausencia": <ausencia_ops.serializar>}`
- 400 `fields.inicio` / `fields.fim` (mesmas regras de data da ausência avisada)
- 404 pessoa não encontrada
- 409 `{"codigo": "em_ferias", "periodo": {"inicio", "fim"}}`
