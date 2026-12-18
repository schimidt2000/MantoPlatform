---
data: 2026-12-18
situacao: vigente
feature: "392"
dominio: agenda
---

# A imagem do "Avisar grupo" é desenhada no navegador; o servidor guarda só o conteúdo

## Contexto

O dono pediu um botão que ponha na área de transferência uma IMAGEM explicando o evento, para
colar nos grupos de WhatsApp da equipe, e que o aviso fique salvo no evento. Até aqui a Comercial
mandava captura da tela inteira, com etiquetas de pagamento e dados da cliente.

## Decisão

- A imagem (PNG) é desenhada num canvas no navegador (`lib/avisoGrupoImagem.ts`), com as fotos
  servidas pela mesma origem (`/uploads`, `/catalogo/midia` via proxy do `server.js`).
- O servidor guarda o CONTEÚDO do aviso em JSON (`event_group_notices.payload`), não o PNG.
- A limpeza da descrição (sem dado da cliente nem dinheiro) mora no servidor
  (`aviso_grupo_ops.limpar_descricao`); a tela só edita o que já veio limpo.

## Alternativas descartadas

- **Gerar o PNG no servidor (Pillow)** — fontes, emojis e acentos teriam de ser instalados no
  Render; a prévia ao vivo pediria uma requisição a cada tecla, no backend que já sofre com a
  calculadora.
- **Guardar o PNG no disco** — o disco do backend é provisório até o armazenamento externo
  (nota de 2026-06-24) e a imagem pode ser refeita do JSON.

## Consequências

- `ClipboardItem` recebe a promessa do blob dentro do gesto (Safari); onde não há cópia de
  imagem, o botão Compartilhar ou o download fazem o papel.
- Foto que não vem da mesma origem suja o canvas e impede a exportação: só caminhos `/uploads/`
  e `/catalogo/midia/` são aceitos no payload.
- O painel "Aviso para a equipe" lê o JSON, então o aviso salvo continua legível mesmo se a
  ficha ou a foto mudarem depois.

## Fontes

- [spec 392](../../specs/392-avisar-grupo/spec.md) e `research.md`.
- [docs/03](../03_HISTORICO_MUTACOES.md), entrada 392.
