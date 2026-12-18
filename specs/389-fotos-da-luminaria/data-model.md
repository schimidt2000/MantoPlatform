# Modelo de dados — Feature 389

Nenhuma tabela e nenhuma coluna nova.

## `nfc_tag_deliveries`, linha com `kind = "fotos"`

| Coluna | Uso na entrega de fotos |
|---|---|
| `tag_id` | a tag da luminária |
| `kind` | `"fotos"` (entra na allowlist `NFC_DELIVERY_KINDS`) |
| `link_url` | link canônico da pasta: `https://drive.google.com/drive/folders/<folder_id>` |
| `title` | não usado (a página diz "Fotos da festa") |
| `is_active` | `true`; remover apaga a linha (como o vídeo), o Drive não é tocado |
| `processing_status` | `"pronto"` (default) — a fila de conversão nunca a vê |
| `file_path` e colunas de vídeo | `NULL` |

Regras:

- **No máximo uma entrega `fotos` por tag.** Salvar de novo troca `link_url` da mesma linha.
- O `folder_id` é derivado do `link_url` (não é coluna); o padrão aceito é `[A-Za-z0-9_-]{10,}`.
- A entrega `fotos` não entra em `deliveries` do payload público nem em `video_delivery` do ERP.

## Foto (não persistida)

Vem de `fotos_drive_ops.listar_fotos(folder_id)`:

| Campo | Origem |
|---|---|
| `id` | `files.id` do Drive |
| `name` | `files.name` |
| `mime_type` | `files.mimeType` (só `image/*`) |
| `size` | `files.size` (bytes; pode faltar) |
| `width`, `height` | `imageMediaMetadata` (pode faltar) |

Ordem: `name_natural`. Teto: 500 fotos (`NFC_FOTOS_MAX`); acima disso, as primeiras 500.

## Situação da pasta (calculada, não persistida)

`ok` (lista com ≥ 1 foto) · `vazia` · `inacessivel` (pasta apagada, sem acesso, não é pasta) · `erro` (Drive
fora do ar / falha inesperada). O ERP mostra; a página pública só conhece "tem foto" ou "não tem".
