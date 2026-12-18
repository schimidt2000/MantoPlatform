# Contrato — aviso ao grupo (392)

## `GET /api/events/<id>/aviso-grupo`

RBAC: `_can_edit_event` (Casting, Figurino, Comercial, Financeiro, Superadmin). 404 evento
inexistente; 403 sem papel.

```json
{
  "titulo_padrao": "Entrou evento",
  "data_texto": "Domingo, 20/12 · 13:00–14:00",
  "local_texto": "Rua Visconde de Ouro Preto, 51 — 202 — Consolação — São Paulo/SP",
  "sobre_padrao": "Tem que ser Dornelles\nLevar saco vermelho para colocar presentes",
  "cancelado": false,
  "personagens": [
    {"nome": "Papai Noel", "quantidade": 2,
     "sugestao": "ficha",
     "fichas": [{"id": 12, "nome": "Papai Noel Tradicional", "foto_url": "/uploads/…", "origem": "vaga"}],
     "catalogo": [{"nome": "Papai Noel", "foto_url": "/catalogo/midia/…"}]}
  ],
  "ultimo": { ...aviso serializado... } | null
}
```

`fichas[].origem`: `vaga` (ligada à vaga), `nome` (mesmo nome) ou `parecido` (todas as palavras do personagem no nome da ficha: "Mickey" → "Mickey Tradicional (Novo)"; até 8, "Tradicional" primeiro). Nenhuma chave de dinheiro.

## `POST /api/events/<id>/aviso-grupo`

RBAC igual. Corpo = `payload` do data-model. Respostas: 201 `{aviso}`; 400 `json_error` com
`fields` (`titulo`, `sobre`, `observacao`, `personagens`); 403; 404; 409 evento cancelado
(`trava_do_cancelado`).

## Aviso serializado (também em `GET /api/events/<id>` → `avisos_grupo`, até 10, mais novo primeiro)

```json
{"id": 5, "created_at": "2026-12-18T15:02:00", "autor": "Thays Regina", ...payload}
```
