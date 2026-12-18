# Pesquisa — 392 Avisar grupo

## 1. Como gerar a imagem

- **Decisão**: desenhar à mão num `<canvas>` no navegador (largura fixa 1080 px, altura calculada),
  com quebra de linha medida por `measureText`. Copiar por `navigator.clipboard.write([new
  ClipboardItem({"image/png": promessaDoBlob})])` dentro do clique; no celular, `navigator.share({files})`
  quando `navigator.canShare` aceita arquivo; senão, baixar o PNG.
- **Por quê**: nenhuma biblioteca de imagem existe no projeto; `html-to-image`/`html2canvas`
  dependem de clonar o DOM, quebram com fonte e `backdrop-filter`, e ainda esbarram no mesmo CORS. O
  layout do aviso é fixo (cartão, listas, grade de fotos): canvas dá resultado igual em todo
  navegador e sem dependência nova.
- **Alternativas**: render no servidor com Pillow (exige fontes no Render e tráfego de imagem; a
  prévia ao vivo ficaria lenta); `html-to-image` (dependência nova, resultado varia).
- **Pegadinha**: Safari exige que o `ClipboardItem` receba a **promessa** do blob criada dentro do
  gesto; criar o blob antes com `await` e depois chamar `write` falha fora do gesto.

## 2. Fotos no canvas (CORS)

- `/uploads/*` e `/catalogo/midia/*` passam pelo proxy do `frontend/server.js` (`BACKEND_PREFIXES`):
  mesma origem do app. `assetUrl()` devolve o caminho com `API_BASE` (vazio em produção, mesma
  origem). Link absoluto do Google Drive (fichas antigas, `thumbnail_url`) suja o canvas: a imagem é
  carregada com `crossOrigin="anonymous"`; se der erro, o quadro sai "Foto indisponível".
- Usar a miniatura de 640 px (`assetUrl(url, { largura: 640 })`) para o desenho: a imagem final tem
  1080 px e a foto ocupa no máximo meia largura numa grade de 2 colunas, ou a largura inteira quando
  é um personagem só.

## 3. Sugestão de foto por personagem

Ordem (FR-006), resolvida no servidor numa passada:

1. `EventRole.figurino_sheet_id` com `photo_url` → fonte `ficha`.
2. `FigurinoSheet.character_name_norm == normalize_name(character_name)` com foto → `ficha`.
3. `CatalogCharacter` ligado à ficha achada (`figurino_sheet_id`) ou de nome normalizado igual
   (normalização em Python sobre a lista — tabela pequena) com `photo_url` → `catalogo`.
4. `CatalogItem` avulso de nome igual com `cover_image` → `catalogo`.
5. nada → `nenhuma`.

O servidor devolve **todas** as candidatas (ficha e catálogo) para a janela trocar sem nova ida.

## 4. Texto "Sobre o evento" sem dado da cliente

A descrição do Google é o formulário de pré-contrato (nome, CPF, e-mail, WhatsApp, endereço da
contratante) com observações soltas antes ou depois. Regra (no servidor, `aviso_grupo_ops.limpar_descricao`):

- HTML → texto (mesma conversão do `descriptionToText`: `<br>` → `\n`, tags fora, entidades).
- Corta do marcador do formulário (`INFORMAÇÕES PARA PRÉ-CONTRATO`, `Manto_Contrato`, `Dados do
  Contratante`) em diante, **mas** recupera desse trecho só as linhas úteis à equipe:
  `Tema do Evento`, `Nome do Aniversariante`, `Idade`, `Quantidade de convidados` quando existirem.
- Remove toda linha com CPF (`\d{3}\.?\d{3}\.?\d{3}-?\d{2}`), e-mail, telefone (10+ dígitos),
  `R$`/valor, `CEP`, e rótulos `Nome Completo Contratante`/`Endereço completo da contratante`.
- Remove asteriscos de negrito do WhatsApp.

O texto é só o ponto de partida: ela edita. Por isso a janela também avisa quando o texto final tem
"R$" (FR-010).

## 5. Local legível

`*Rua:* X *Número:* 51 *Complemento:* 202 *Bairro:* Consolação *Cidade:* São Paulo *Estado:* SP` →
"Rua X, 51 — 202 — Consolação — São Paulo/SP". Sem os rótulos, o texto fica como veio (apenas sem
asteriscos e espaços duplos).

## 6. Onde o aviso aparece

No topo da aba Resumo (o que todos veem primeiro). Mostra o último; os anteriores em
`AccordionRow`. O `EventoDetalhe.avisos_grupo` vem no `GET /api/events/<id>` (mais novos primeiro,
até 10) para não haver segunda requisição.

## 7. Nome

"Aviso do evento" já é usado pelos alertas automáticos (`AvisosDoEvento.tsx`, feature 339). Aqui:
botão **Avisar grupo**, painel **Aviso para a equipe**, tabela `event_group_notices`.
