# Contrato da API — Feature 389

Erro sempre no envelope de `json_error` (`docs/00` §5). Papéis "tags" = Artista 3D, Marketing, Superadmin.

## ERP

### `PUT /api/3d/nfc/<tag_id>/fotos` — papéis: tags

Corpo JSON: `{ "link": "https://drive.google.com/drive/folders/<id>?usp=sharing" }`

- 200 `{ "tag": <tag do ERP> }` — a tag com `fotos` preenchido (abaixo). Cria a entrega ou troca o link.
- 400 `fields.link`:
  - "Informe o link da pasta do Google Drive." (vazio)
  - "Use o link de uma pasta do Google Drive (não de um arquivo ou documento)." (formato)
  - "Pasta não encontrada no Google Drive. Confira o link." (`inacessivel`)
  - "Nenhuma foto encontrada nesta pasta. Coloque as fotos direto nela, sem subpastas." (`vazia`)
  - "A pasta não está compartilhada como 'Qualquer pessoa com o link'. Altere o compartilhamento no Drive e salve de novo." (sonda pública falhou)
- 502 "Não foi possível conferir a pasta no Google Drive. Tente novamente." (Drive fora do ar)
- 403 sem papel; 404 "Tag NFC não encontrada".

### `DELETE /api/3d/nfc/<tag_id>/fotos` — papéis: tags

- 200 `{ "tag": <tag do ERP> }` com `fotos: null`. Apaga só a linha da entrega; nada no Drive. Sem entrega: 200
  igual (idempotente).

### Campo novo na tag do ERP (`GET /api/3d/nfc`, e todas as respostas `{tag}`)

```json
"fotos": {
  "id": 812,
  "link": "https://drive.google.com/drive/folders/1AbC…",
  "situacao": "ok",            // ok | vazia | inacessivel | erro
  "total": 32,                 // null fora de "ok"
  "created_at": "2026-12-16T21:03:00"
}
```

`null` quando a tag não tem pasta. A situação vem do cache (10 min); a lista do ERP nunca força o Drive.

### Gate trocado

Todo `/api/3d/nfc*` (lista, lote, PATCH, entregas, mídia admin, reprocessar, moldura GET/PUT/DELETE, abertura
PUT/DELETE, recados, recados/lidos) passa a aceitar Marketing. `GET /api/3d/acervo` aceita quem tem acesso às
tags (só leitura). Os outros `/api/3d/acervo*`, `/api/3d/fila` e `/api/events/<id>/3d-*` não mudam.

## Público (sem login)

### `GET /api/nfc/<code>` — campo novo

`"tem_fotos": true | false` — `true` só com tag ativa e entrega `fotos` ativa. Código inexistente e tag
desativada: `false` (mesmo shape de sempre).

### `GET /api/nfc/<code>/fotos` — limiter 60/min

```json
{ "fotos": [
  { "id": "1xYz…", "name": "IMG_0412.jpg", "width": 4000, "height": 3000,
    "thumb_url": "https://drive.google.com/thumbnail?id=1xYz…&sz=w480",
    "preview_url": "https://drive.google.com/thumbnail?id=1xYz…&sz=w1600",
    "download_url": "/api/nfc/AB-7K2M9Q/fotos/1xYz…" }
] }
```

Código inexistente, tag desativada, tag sem pasta, pasta inacessível ou vazia: `{ "fotos": [] }`, 200 — todos
iguais. Nunca traz o link da pasta.

### `GET /api/nfc/<code>/fotos/<file_id>` — limiter 300/hora

- 200: bytes da foto em fluxo; `Content-Type` da foto; `Content-Disposition: attachment; filename*=UTF-8''<nome>`;
  `Cache-Control: private, max-age=3600`.
- 404 "Arquivo não encontrado" — idêntico para código errado, tag desativada, `file_id` fora da pasta da tag,
  arquivo acima de 60 MB ou falha do Drive.
