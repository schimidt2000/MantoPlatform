# Luminária NFC: recados especiais e vários vídeos — plano e dúvidas

> **Onda** 5 · **Nível** 1 (constituição VI: endpoint novo `PATCH .../entregas/<id>`, contrato do
> `POST` e do `DELETE` alterado, e duas SPAs — o ERP e a página pública) · **Tamanho** M (5 arquivos
> de backend sem migration, 6 do app interno, 2 do público, 4 docs; nenhuma tabela nova) ·
> **Migration** não (`title`, `sort_order` e `is_active` existem em `nfc_tag_deliveries` desde a
> 261; vira sim só se a Q5 for B) · **Decisões que governam** D6; das respostas de 06/10 a
> outros planos, 1c-Q2 = B (cancelado fora da Fila 3D, das pendências de presente e de toda
> lista de escolha — inclusive o seletor de evento do "Associar" de `/3d/tags`, que a 1c filtra
> no servidor; "Vincular presente 3D" e vínculo novo de tag com cancelado recusados) e 1c-Q4 (o
> cancelado não aparece nas telas; por premissa da 1c, o nome dele fica, com o selo, onde aparece
> uma coisa viva ligada a ele — a tag em `/3d/tags`) · **Estado** planejado · **Base** `main` em `f6ad283` (01/10/2026) ·
> **Escrito em** 01/10/2026 · **Conferido** ver seção 11 · **Respostas aplicadas** 06/10/2026,
> segunda rodada (nenhuma dúvida daqui respondida; a Q8 nasceu dela), e 13/10/2026 (nada muda: a
> 1c-Q7 trata da tela do evento, e a luminária não é tela do evento; a Q8 continua aberta)

O dono ganha duas coisas que hoje não existem: a luminária passa a carregar **até três vídeos**, cada
um com título e ordem editáveis sem reenviar o arquivo, e a página pública ganha o menu **"Recados
especiais"** com a lista deles; e os **recados que a cliente escreve** deixam de sumir do ERP depois
de lidos (hoje o único caminho até eles é o selo de "não lidos" num card que só existe quando a tag
tem vídeo). A maior dúvida aberta é de experiência pública: com um vídeo só — o caso de 19 das 19
luminárias com vídeo —, o botão leva direto ao vídeo, como hoje, ou sempre à lista (Q1)? Hoje um
evento cancelado não desliga a luminária (a página pública lê só a tag, nunca o evento; desligar
uma é o "desativar" da tag, à mão); se continua assim depois das respostas de 06/10 sobre o
cancelado é a Q8, aberta (seção 8).

## 1. O pedido

Nas palavras do dono (`docs/specs/PLANO_BACKLOG_SETEMBRO.md`, D6):

> **Recados e vários vídeos, agora.** A página pública ganha um menu "Recados especiais" com a lista
> de vídeos, cada um com o seu título.

Fato 6 da triagem, conferido:

> **Recados da luminária somem depois de lidos.** O único acesso é o selo de não lidos
> (`frontend/apps/internal/src/components/nfc/NfcVideoCard.tsx:102`), e abrir marca tudo como lido;
> tag sem vídeo nem tem card (`NfcVideoCard.tsx:40-41`) — quebra o SC-008 da 297.

Linha da tabela de ondas:

> | 5 | Luminária: recados e vários vídeos | 1 | M | não | D6 + fato 6. Fim da substituição em
> `add_delivery`; a trava por entrega cobre também o DELETE. |

Premissa do PLANO para a D6 (o dono pode corrigir aqui ou no clarify):

> D6: até 3 vídeos por luminária (a conversão é uma fila única na plataforma, com trava de banco);
> título e ordem editáveis sem reenviar o arquivo; o recado continua sendo da luminária, não de
> cada vídeo; só Artista 3D e Superadmin leem recados (como hoje).

*O que a triagem acrescentou: a recomendação original era deixar os vários vídeos para depois; o
dono contrariou — é AGORA. A spec da 297 listava "mais de uma entrega por tag" em "Fora de escopo"
(`specs/297-nfc-moldura-e-menu/spec.md`, seção "Fora de escopo"); a D6 reverte isso. Há uma colisão
de vocabulário que atravessa o item: no sistema, "recado" é o que a CLIENTE escreve de volta
(`nfc_tag_messages`, feature 297); no pedido, "Recados especiais" são os VÍDEOS que a Manto grava
para ela. Este documento chama de "vídeo" ou "mensagem especial" o que a Manto manda e de "recado
da cliente" o que ela escreve; a Q6 pergunta ao dono como o ERP deve chamar cada um.*

## 2. O que existe hoje

Conferido em `f6ad283`. `git log 14cec75..f6ad283` sobre `app/impressoes3d/`, `app/api/nfc_*.py`,
`components/nfc/`, `pages/Tags3DPage.tsx`, `apps/public/src/pages/NfcPage.tsx` e `app/models.py`
devolve só o commit da 303 (`8258346`). Nesses caminhos ele tocou **três** arquivos, não um:
`app/notificacoes/notificacoes_ops.py` (+54), `app/models.py` (+52 linhas, todas em
`CalendarEvent`, antes de `NfcTagDelivery` — as linhas do PLANO para `models.py` deslocaram; as
desta seção já são de `f6ad283`) e `NotificacaoItem.tsx` (+34/−7, o ícone `evento.sumiu_google`).
As linhas do PLANO sobre `NfcVideoCard.tsx` continuam válidas.

**Modelo e fila de conversão**

- `app/models.py:2455-2541` — `NfcTagDelivery` já tem `kind` (2493), `title` (2496), `is_active`
  (2499) e `sort_order` (2500); as colunas de conversão da 297 (`source_file_path`,
  `master_file_path`, `processing_status`…) vêm a seguir. A docstring (2471-2474) diz "Por ora **1
  vídeo ativo por tag**: `add_delivery` substitui a entrega de vídeo anterior" — verdade hoje; vira
  texto a reescrever quando esta feature subir.
- `app/models.py:2544-2583` — `NfcTagMessage` é o recado da cliente: `message`, `author_name`,
  `client_id` (fotografia do vínculo no envio), `read_at` (2577; `NULL` = não lido).
- `app/impressoes3d/nfc_ops.py:56` — `NFC_DELIVERY_KINDS = frozenset({"video"})`.
- `nfc_ops.py:456-562` — `add_delivery`: em 503 acha a entrega ativa do mesmo `kind`; em 504-509
  recusa com 400 ("Ainda estamos preparando o vídeo anterior desta tag…") se ela está em
  `pendente`/`processando`; em 544-545 apaga arquivos e linha da anterior; em 559 o audit diz
  "substituída"/"adicionada". **Não há teto** de entregas por tag — a regra "uma" é a substituição.
- `nfc_ops.py:212-245` — `resolve_code` (payload público) já devolve `deliveries` como **lista** de
  todas as entregas prontas, ordenada por `(sort_order, id)` (227-228, 233). O servidor já suporta
  N vídeos no público; quem limita é `add_delivery` e a página.
- `nfc_ops.py:186-199` — `_serialize_public_delivery`: `kind`, `title`, `media_url`, `width`,
  `height`. Sem `id` solto (ele só viaja dentro de `media_url`) e sem duração.
- `nfc_ops.py:385-389` — `_active_video_delivery` devolve a PRIMEIRA entrega de vídeo ativa;
  `serialize_tag` (341-382) expõe `video_delivery` **singular** (381).
- `nfc_ops.py:1058-1071` — `remove_delivery` apaga os três arquivos e a linha **sem olhar
  `processing_status`**: a trava de corrida da 297 mora só em `add_delivery`. Hoje é possível dar
  `DELETE` numa entrega em fila; o worker termina a conversão de uma linha que já não existe e os
  arquivos produzidos viram órfãos (dívida 37 do `docs/05`).
- `nfc_ops.py:653-685` — `reivindicar_proxima_entrega`: claim atômico com `NOT EXISTS
  (processando)` — **no máximo uma conversão na plataforma inteira**; `app/__init__.py:369-431` é a
  thread `nfc-video` (intervalo 20 s, drena a fila). Vários vídeos por tag entram nessa mesma fila
  e saem um a um; nada muda aqui.
- `app/constants.py:92-93` — extensões `.mp4/.mov/.webm/.m4v` e teto de 250 MB por envio;
  `106-116` — 1080 de largura, `crf 23`, `maxrate 5M`, timeout de 30 min, preso após 30 min.

**API**

- `app/api/nfc_write.py:79-107` — `POST /api/3d/nfc/<tag_id>/entregas`; a docstring (82-85)
  promete "Substitui a entrega de vídeo ativa da tag, se houver (1 vídeo ativo por tag por ora)".
- `nfc_write.py:110-125` — `DELETE .../entregas/<id>` sem trava (ver `remove_delivery` acima).
- `nfc_write.py:128-156` — `POST .../reprocessar` devolve 409 se já está na fila — o molde do
  envelope que o `DELETE` vai passar a usar.
- `nfc_write.py:218-228` — `POST .../recados/lidos` marca todos os recados da tag como lidos.
- `app/api/nfc_read.py:157-178` — `_serialize_admin_tag` põe `messages_count` e `messages_unread`
  em **toda** tag da lista (176-177, de uma consulta agregada); `194-214` — `GET .../recados`, gate
  `require_3d_access` (`app/api/impressoes3d_read.py:21`: `ARTISTA_3D` ou `SUPERADMIN`).
- `app/notificacoes/notificacoes_ops.py:279-300` — `notificar_recado_nfc` avisa
  `ARTISTA_3D`/`SUPERADMIN` (`DESTINATARIOS_POR_KIND`, linha 68) com
  `link_path="/3d/tags?aba=videos"` (297): o clique leva à aba Vídeos,
  não à tag do recado. `frontend/apps/internal/src/components/notificacoes/NotificacaoItem.tsx:7-13`
  não tem ícone para `recado_nfc.novo` (cai no `Bell`, linha 33).

**ERP (`/3d/tags`, app interno)**

- `frontend/apps/internal/src/lib/nfc.ts:78` — `video_delivery: NfcTagVideoDelivery | null`,
  singular; `80-81` — `messages_count` e `messages_unread` chegam na tag; `168-174` — polling de
  3 s enquanto houver entrega em fila; `286-297` — `useRemoverNfcVideo`.
- `pages/Tags3DPage.tsx:214-231` — as colunas da tabela são Nº, Código, Produto, Evento, Cliente,
  Vídeo, Acessos, Situação, Ações: **não há coluna nem botão de recados**; `385-386` — a página monta
  `AssociarDialog` e `VideoDialog`, nunca `RecadosDaTag`.
- `components/nfc/NfcVideosPanel.tsx:124` — só tags com `video_delivery` viram card; `262-289` —
  a lista "Sem vídeo" tem "Enviar vídeo" e "Ver na tabela", sem recados; `299-301` — `RecadosDaTag`
  é montado **só aqui**, e só quando `tagRecados` foi setado por um card (230).
- `components/nfc/NfcVideoCard.tsx:40-41` — `if (!delivery) return null`; `102-117` — o selo de
  recados só aparece com `messages_unread > 0` e é o **único** botão que abre `RecadosDaTag`.
  `messages_count` não é usado em tela nenhuma (`grep` em `apps/internal/src`).
- `components/nfc/RecadosDaTag.tsx:124-131` — assim que os recados chegam, `marcarComoLidos(tagId)`;
  no refetch seguinte `messages_unread` é 0, o selo some e não existe outro caminho de volta. É o
  fato 6: os recados ficam no banco, mas somem da tela.
- `components/nfc/VideoDialog.tsx:87` — `delivery = tag?.video_delivery`; `98-102` e `301-319` — o
  título é pré-carregado e só se grava **junto com um reenvio** ("Substituir grava o título acima
  junto com o vídeo novo"); `393-414` — rodapé Substituir/Remover; "Remover" só é desabilitado
  enquanto `enviando`, então fica clicável com a entrega em fila (a corrida do `DELETE` acima).

**Página pública (`/nfc/<code>`, app público)**

- `frontend/apps/public/src/lib/nfc.ts:20-32` — `NfcDelivery` (`kind`, `title`, `media_url`,
  `width`, `height`); `46-60` — `NfcResolution.deliveries: NfcDelivery[]` já é lista.
- `pages/NfcPage.tsx:40` — cenas `capa | abertura | menu | mensagem` (+ `agradecimento` derivado);
  `272` — `videoDelivery = dados?.deliveries.find((d) => d.kind === "video")`: **só o primeiro**
  vídeo chega à tela; `433-444` — o menu tem um botão só, "Ver a mensagem especial", e só quando há
  vídeo pronto (SC-006); `477-502` — a cena `mensagem` mostra `title || "Um vídeo especial para
  você"`; `540` — o formulário do recado da cliente vive **dentro** da cena do vídeo. Consequência:
  tag sem vídeo pronto não tem como receber recado pela página — o formulário não aparece em
  lugar nenhum do menu.
- `frontend/apps/public/src/App.tsx:65` — rota `/nfc/:code`; `frontend/server.js:632` —
  `MEDIA_PATTERNS` isenta `/api/3d/nfc/<id>/entregas…` do prazo curto do proxy (upload de 250 MB).

**Docs e specs**

- `docs/01_SISTEMA_E_BANCO.md:353-355` e `:1096` — "**1 vídeo ativo por tag por ora**" (texto certo
  hoje, a reescrever); `docs/02_MAPA_DE_PAGINAS_E_UX.md:1078-1079` — o menu com "Ver a mensagem
  especial" (e `:1087`, o menu genérico sem ele); `:1012-1013` — o card da aba Vídeos com "selo de
  **recados não lidos** (abre a lista da tag)" — descreve exatamente o caminho único que o fato 6
  denuncia.
- `specs/297-nfc-moldura-e-menu/spec.md`, SC-008: "nenhum recado enviado se perde: todo envio
  confirmado em tela aparece no ERP". O recado não se perde no banco; perde-se o **acesso** a ele.
- `specs/297-nfc-moldura-e-menu/tasks.md:314` — T045 (`[~]`): o passeio pela página pública num
  navegador que anime **nunca foi feito**. Como esta feature mexe nas mesmas cenas, o passeio vira
  portão daqui.
- `docs/05_DIVIDA_TECNICA.md:457` (dívida 35, retenção dos recados) e `:459` (dívida 37, órfãos do
  reinício) — nenhuma das duas é tocada; a 37 é a razão da trava no `DELETE`.

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Nenhum código de tag entra aqui de propósito: o sufixo é, na prática, o token de acesso à página da
cliente (SC-006). Tags são citadas por id e nº.

```sql
SELECT count(*) AS tags, count(*) FILTER (WHERE is_active) AS ativas,
       count(*) FILTER (WHERE event_id IS NOT NULL) AS com_evento,
       count(*) FILTER (WHERE client_id IS NOT NULL) AS cliente_direta,
       sum(access_count) AS acessos, count(*) FILTER (WHERE access_count > 0) AS acessadas
FROM nfc_tags;
-- 35 | 35 | 19 | 1 | 109 | 21
```

```sql
SELECT kind, processing_status, is_active, has_frame, count(*) AS n,
       count(*) FILTER (WHERE title IS NOT NULL) AS com_titulo, count(DISTINCT tag_id) AS tags,
       round(sum(file_size_bytes)/1048576.0,1) AS mb, round(avg(duration_seconds),1) AS dur_media,
       max(duration_seconds) AS dur_max,
       count(*) FILTER (WHERE master_file_path IS NOT NULL) AS com_mestre
FROM nfc_tag_deliveries GROUP BY 1,2,3,4;
-- video | pronto | true | true | 19 | 16 | 19 | 262.3 | 25.9 | 47.93 | 19
```

```sql
SELECT max(n), count(*) FILTER (WHERE n > 1)
FROM (SELECT tag_id, count(*) AS n FROM nfc_tag_deliveries GROUP BY tag_id) s;
-- 1 | 0          (uma entrega por tag, como add_delivery garante)
SELECT sort_order, count(*) FROM nfc_tag_deliveries GROUP BY 1;
-- 0 | 19         (sort_order nunca foi usado: a ordem de hoje é o id)
```

- **19 tags com vídeo, 16 sem vídeo**; todas as 19 entregas estão `pronto`, com moldura e com
  mestre (a 297 reprocessou tudo). 3 das 19 não têm título (a página usa "Um vídeo especial para
  você"). Peso médio do entregue: 13,8 MB; mestre de tamanho parecido → **~28 MB por vídeo** no
  disco [não conferido: o tamanho do mestre não está no banco — só o `du` por SSH diz]. Dois fora
  do padrão: a tag 14 tem vídeo **deitado** (1080x608) e a tag 17 veio de fonte menor (720x1280).
- Disco no pior caso com teto 3: 35 tags × 3 × 28 MB ≈ 2,9 GB (disco do Render tem 9,8 GB, 1,7 em
  uso em 02/09 [não conferido: produção] — recontar com `du` por SSH antes do specify); backup de
  mídia no Drive já usa 6,5 dos 15 GB (número do comentário em `app/models.py:2518-2519`, não
  remedido). É o número que sustenta a Q2.

```sql
SELECT count(*) AS recados, count(*) FILTER (WHERE read_at IS NULL) AS nao_lidos,
       count(DISTINCT tag_id) AS tags_com_recado,
       count(*) FILTER (WHERE client_id IS NOT NULL) AS com_cliente,
       min(created_at), max(created_at), round(avg(length(message))) AS tam_medio
FROM nfc_tag_messages;
-- 1 | 1 | 1 | 0 | 2026-09-13 14:19 | 2026-09-13 14:19 | 40
SELECT m.tag_id, t.is_active, count(m.id),
       (SELECT count(*) FROM nfc_tag_deliveries d
         WHERE d.tag_id = m.tag_id AND d.is_active AND d.processing_status = 'pronto') AS prontos
FROM nfc_tag_messages m JOIN nfc_tags t ON t.id = m.tag_id GROUP BY 1,2;
-- 14 | true | 1 | 1
```

- **Um recado da cliente em três semanas de 297**, não lido, na tag 14 (que tem vídeo — o card
  existe e o selo está lá). `client_id` é `NULL`: `registrar_recado` copia só a cliente DIRETA da
  tag (`nfc_recados_ops.py:69`), e a tag 14 é de evento (1277). Não é escopo deste item; fica
  anotado na seção 8.

```sql
SELECT kind, count(*), count(*) FILTER (WHERE read_at IS NULL) FROM notifications
WHERE kind LIKE 'recado_nfc%' GROUP BY 1;
-- recado_nfc.novo | 4 | 2       (4 usuários avisados do mesmo recado — 1 dedupe_key; 2 não leram)
SELECT count(*), sum(access_count) FROM nfc_tags t
WHERE NOT EXISTS (SELECT 1 FROM nfc_tag_deliveries d WHERE d.tag_id = t.id) AND access_count > 0;
-- 3 | 5                          (tags SEM vídeo já abertas: ids 21, 22 e 23, as três de ESTOQUE —
--                                 sem evento e sem cliente; a única de cliente direta, id 11, tem 0)
```

- **Recontar em produção** antes do specify: recados e tags com recado (o espelho tem 1; o deploy
  da 297 é de 09/09 e as luminárias são entregues a cada show), tags sem vídeo já acessadas, e o
  `du` de `instance/nfc_media/` — todos por leitura.

## 4. Desenho proposto

### Backend (`app/impressoes3d/nfc_ops.py`, `app/api/nfc_write.py`, `app/constants.py`)

- **`add_delivery` acrescenta em vez de substituir.** Sai o bloco 503-509 (a trava "aguarde o
  anterior") e o 544-545 (apagar a anterior). Entra o teto `NFC_MAX_VIDEOS_POR_TAG = 3`
  (`app/constants.py`, ao lado de `NFC_DELIVERY_VIDEO_MAX_BYTES`), contado sobre **todas** as
  linhas de `kind="video"` da tag, em qualquer `processing_status` — uma entrega que falhou ocupa
  a vaga até ser removida, senão a tag acumula lixo invisível. A nova entrega nasce com
  `sort_order = max + 1`. A trava de corrida deixa de ser necessária aqui porque nada mais apaga
  nada no envio; três envios seguidos viram três linhas `pendente` que a fila única drena uma a uma.
- **A trava muda para o `DELETE`.** `remove_delivery` (1058) passa a levantar
  `NfcValidationError("delivery", …)` quando a entrega está `pendente`/`processando`, e o endpoint
  responde **409** no envelope — o mesmo molde de `.../reprocessar` (`nfc_write.py:128-156`). É a
  frase do PLANO: "a trava por entrega cobre também o DELETE".
- **`update_delivery(delivery, *, title=..., position=...)`**, função nova: `title` com trim
  (vazio vira `None`, mesma regra de `add_delivery`), `position` reposiciona a entrega e **renumera
  as irmãs 0..n-1 na mesma transação** (uma única escrita atômica — nada de dois `PATCH` para
  trocar duas de lugar). `audit("edit", "NfcTag", …)` como as outras.
- **`serialize_tag`** ganha `video_deliveries: [...]` (todas as entregas de vídeo, ordem
  `(sort_order, id)`, mesmo shape de `_serialize_admin_video_delivery`) e **mantém**
  `video_delivery` = o primeiro item por um ciclo de deploy (o bundle antigo continua funcionando
  enquanto o backend novo sobe). A remoção do singular fica registrada como limpeza em `docs/05`.
- **`_serialize_public_delivery`** ganha `id` e `duration_seconds` (opcionais, neutros quando
  ausentes) — a lista pública precisa de uma chave estável e mostra a duração ("23 s"). O shape
  vazio continua `deliveries: []` (SC-006 intacto).
- **`notificar_recado_nfc`**: `link_path` passa de `/3d/tags?aba=videos` para
  `/3d/tags?recados=<tag_id>` — o clique no sino abre os recados daquela tag. `NotificacaoItem.tsx`
  ganha o ícone `MessageSquareHeart` (já importado em `RecadosDaTag.tsx:3`) para `recado_nfc.novo`.
- **Reusar sem tocar**: `resolve_code` (já lista N), `reivindicar_proxima_entrega` e
  `processar_entrega` (fila e conversão), `reprocessar_delivery`, `_remover_arquivos_da_entrega`,
  `nfc_recados_ops.py` inteiro, `require_3d_access`. *[06/10, segunda rodada: `resolve_code` e
  `registrar_recado` só ficam sem toque com a Q8 = A; com B ou C os dois passam a olhar o
  cancelamento do evento da tag.]*

**Corridas e bordas** *[completude, 02/10]* — o desenho acima não dizia o que acontece com duas
pessoas ao mesmo tempo (são 4 usuários com acesso: 1 Artista 3D e 3 Superadmin ativos no espelho):

- **Teto conferido duas vezes, a segunda sob trava.** `add_delivery` conta `tag.deliveries` em
  Python (`nfc_ops.py:503`): dois envios simultâneos leem "2" e gravam a quarta linha. A primeira
  conferência fica no começo da função (recusa antes de gravar até 250 MB em `entrada/`); a segunda,
  logo antes do `INSERT`, com a linha da tag travada (`SELECT … FOR UPDATE` em `nfc_tags`), na mesma
  transação que calcula `sort_order = max + 1`. A trava é tomada **depois** de o arquivo estar no
  disco, nunca antes: `resolve_code` faz `UPDATE nfc_tags SET access_count` (`nfc_ops.py:236-238`) e
  ficaria esperando a cópia inteira — a página da cliente travaria. Reprovado na segunda
  conferência: apaga o arquivo cru (`_apagar_arquivo`) e responde o mesmo 400 do teto.
- **`PATCH` de posição** trava a mesma linha da tag antes de renumerar (dois ↑/↓ simultâneos não
  deixam duas irmãs com o mesmo `sort_order`). O `PATCH` é **aceito com a entrega em fila**: o
  worker só grava colunas de conversão (`processar_entrega`, `nfc_ops.py:778-793`), nunca `title`
  nem `sort_order`.
- **`DELETE`** relê `processing_status` com a linha da entrega travada: sem isso, um "Tentar de
  novo" de outra pessoa entre a leitura e o `delete` devolve a entrega à fila
  (`reprocessar_delivery`, `:917`) e a corrida da dívida 37 volta pela janela. `DELETE` **não**
  renumera as irmãs: buracos em `sort_order` são inofensivos (a ordem é `(sort_order, id)`) e o
  próximo `PATCH` de posição os fecha.
- **Corpo do `PATCH`**: sem `title` nem `position` → 400 com mensagem geral; `position` que não é
  inteiro (string, booleano, decimal) → 400 `fields.position`; `title` que não é texto nem `null` →
  400 `fields.title`; `position` igual à atual → 200 sem linha de auditoria.
- **Tag desativada**: `POST`, `PATCH` e `DELETE` seguem aceitos, como hoje (`add_delivery` não olha
  `tag.is_active`; tag inativa "continua auditável por dentro", `nfc_read.py:133-134`); o público
  devolve o payload vazio de sempre.
- **Vazio**: tag sem entrega → `video_deliveries: []` e `video_delivery: null`; tag só com entregas
  que falharam → o ERP lista as falhas (e elas ocupam vaga), o público fica vazio.
- **Reassociar a tag a outro evento ou cliente** (`update_tag`, `nfc_ops.py:289-335`) não apaga
  vídeo nem recado — é assim hoje e continua. Passa a pesar mais: com a coluna "Recados" sempre
  visível, o recado antigo aparece sob o evento novo, e em tag de evento ele não guarda de quem era
  (`client_id` nulo — a dívida da seção 8). Entra no texto da dívida, não no escopo.

**Contratos** (RBAC de tudo em `/api/3d/nfc*`: `ARTISTA_3D` ou `SUPERADMIN`; sem sessão 401; outro
papel 403 — o `require_3d_access` de hoje):

| Endpoint | Mudança | Resposta |
|---|---|---|
| `POST /api/3d/nfc/<tag_id>/entregas` | *alterado*: acrescenta; `400` `fields.file` ao passar do teto ("Esta luminária já tem 3 vídeos — remova um para enviar outro.") | `{tag}` com `video_deliveries` |
| `PATCH /api/3d/nfc/<tag_id>/entregas/<id>` | *novo*: JSON `{ "title"?: string \| null, "position"?: int }`; `400` `fields.title` (> 200) ou `fields.position` (fora de 0..n-1); `404` tag ou entrega de outra tag | `{tag}` |
| `DELETE /api/3d/nfc/<tag_id>/entregas/<id>` | *alterado*: `409` `fields.delivery` com a entrega em fila | `{tag}` |
| `GET /api/3d/nfc` | *alterado*: `video_deliveries` por tag; `video_delivery` mantido = primeiro | lista |
| `GET /api/nfc/<code>` | shape igual; cada item de `deliveries` ganha `id` e `duration_seconds` | público, sempre 200 |

Pegadinha do `{tag}` das rotas de escrita (conferido em `nfc_write.py:76/107/125/156`): elas chamam
`_serialize_admin_tag(tag)` **sem** `contagens`, então `messages_count`/`messages_unread` saem **0**
em toda resposta de `POST`/`DELETE`/`PATCH`. Os hooks de hoje invalidam a lista em vez de gravar a
resposta no cache (`lib/nfc.ts:293-295`); o `useAtualizarNfcVideo` novo faz o mesmo — gravar o
`{tag}` no cache zeraria a coluna "Recados" a cada título salvo.

**Quem vê, quem edita, e o que deve falhar** *[completude, 02/10]* (Princípio XIII — o gate é o
mesmo `require_3d_access()` chamado no início da view; a tabela de gates do `docs/01` §4.3, linha
1596, já o lista e não muda):

| Papel | Vídeos (enviar, título, ordem, remover) | Recados da cliente (ler, marcar lidos) | Sino `recado_nfc.novo` |
|---|---|---|---|
| Superadmin, Artista 3D | sim | sim | sim |
| Comercial, Financeiro, Casting/Produção, Figurino, Ensaio, Marketing, Revendedor | 403 em todo `/api/3d/nfc*` | 403 | não recebe |
| Talento (portal) | nenhum endpoint do portal lê tag, vídeo ou recado (`grep nfc` em `app/api/` só acha `nfc_*.py` e `impressoes3d_write.py`; `apps/portal/src` não cita) | — | — |
| Público (sem sessão) | só `GET /api/nfc/<code>` (200 sempre) e `.../media` (404 genérico) | só `POST /api/nfc/<code>/recados` (201 sempre; 429 no 11º por hora) | — |

"Deve falhar" de cada endpoint que muda: `POST` — 401, 403, 400 no teto, 400 com título de 201
caracteres; `PATCH` — 401, 403, 400 com posição fora da faixa, 404 com entrega de outra tag;
`DELETE` — 401, 403, 409 em fila, 404 com entrega de outra tag; `GET /api/3d/nfc` — 401, 403 (já
coberto pelo cenário 8 da 297 para os recados). A rota React `/3d/tags` **não tem guarda**
(`App.tsx:112`; só o item de menu some, `lib/navigation.tsx:209`): quem digita a URL — ou
`?recados=<id>` — sem os dois papéis vê a tela vazia com o erro da API. Não muda aqui; o frontend
não decide RBAC.

### Frontend interno (`/3d/tags`)

- `lib/nfc.ts`: `video_deliveries?: NfcTagVideoDelivery[]` (opcional no TypeScript — docs/00 §6
  item 21) e um `videosDaTag(tag)` que devolve `video_deliveries ?? (video_delivery ? [it] : [])`;
  `useAtualizarNfcVideo` (o `PATCH`); `temEntregaNaFila` passa a olhar a lista.
- **Aba Tags**: a coluna "Vídeo" vira "Vídeos" (badge "2 vídeos" com o estado agregado: preparando
  se algum está na fila, falhou se algum falhou) e entra a coluna **"Recados"** — badge com
  `messages_count` (dourado quando `messages_unread > 0`, "—" quando zero), clicável, abrindo
  `RecadosDaTag`. O diálogo passa a ser montado em `Tags3DPage.tsx` (não só no painel), com estado
  `tagRecados` e leitura de `?recados=<id>` na URL ao carregar (abre o diálogo e limpa o parâmetro
  com `replace`, molde do `?aba=`).
- **`VideoDialog`** vira "Vídeos da tag nº X": lista de até 3 itens, cada um com o estado (player
  pequeno quando pronto; "Preparando…"/"Falhou" como hoje), título editável em linha com "Salvar",
  botões ↑/↓ de ordem, "Tentar de novo" e "Remover" (desabilitado com motivo enquanto em fila — o
  409 do servidor é a rede, não a única defesa); abaixo, o bloco "Enviar outro vídeo" (título +
  caixinha da moldura + escolher arquivo, na mesma ordem de hoje) enquanto houver vaga; no teto, a
  frase "Limite de 3 vídeos por luminária — remova um para enviar outro."
- **Aba Vídeos**: um card por **entrega** (chave `delivery.id`), com o título em destaque e
  "vídeo 1 de 3" quando a tag tem mais de um; o selo de recados aparece em **todo** card e em
  **toda** linha de "Sem vídeo" sempre que `messages_count > 0` (dourado se há não lidos, neutro se
  todos lidos). KPIs: "Com vídeo"/"Sem vídeo" continuam contando tags; entra "Vídeos" (total de
  entregas) e "Preparando" passa a contar entregas.
- `RecadosDaTag` não muda de comportamento (marca lidos ao abrir) — só passa a ser alcançável.
- *[completude, 02/10]* **Bordas da tela que o desenho não dizia:**
  - `?recados=<id>` é lido **a cada mudança da URL**, não só ao carregar: quem já está em
    `/3d/tags` e clica outro aviso do sino não remonta a página. Id que não é número ou não está na
    lista → limpa o parâmetro e não abre nada; lista ainda carregando → espera ela chegar. Tag sem
    recado aberta pelo link (recado apagado, ou link digitado) → o estado vazio que o
    `RecadosDaTag` já tem.
  - `VideoDialog` sem nenhum vídeo → só o bloco de envio (o caso das 16 tags sem vídeo); erro do
    `PATCH` (título, posição) aparece **na linha do vídeo**, não no topo; um envio por vez no
    diálogo, como hoje (`enviando`) — título, ordem e remover dos outros vídeos seguem ativos
    durante o envio.
  - **Tela aberta em duas máquinas**: a lista só se atualiza sozinha enquanto há entrega em fila
    (polling de 3 s); fora disso, quem ficou com a tela velha recebe do servidor a recusa certa —
    400 do teto, 404 da entrega já removida, 409 do `DELETE` — e o hook invalida a lista **também no
    erro**, para a tela se corrigir sem F5.
  - **Fila comprida**: com três vídeos por tag, uma leva de dez luminárias são trinta conversões em
    série; o terceiro vídeo da última tag pode esperar mais de uma hora [não conferido: tempo real
    de conversão]. O estado "Preparando…" de quem ainda está em `pendente` diz "na fila", e o de
    quem está em `processando` diz "convertendo" — os dois valores já chegam em `processing_status`.

### Público (`/nfc/<code>`)

- `lib/nfc.ts`: `NfcDelivery` ganha `id?` e `duration_seconds?` opcionais.
- `NfcPage.tsx`: cena nova **`lista`** ("Recados especiais"): um botão por vídeo, com o título (ou
  "Mensagem especial 1/2/3" quando vazio — Q4) e a duração, na ordem do payload. No menu, o botão
  "Ver a mensagem especial" vira **"Recados especiais"** e leva à lista (ou, com um só, mantém o
  texto de hoje e abre o vídeo direto — Q1). A cena `mensagem` recebe o vídeo escolhido
  (`videoEscolhido` por `id`, com fallback no índice) e o palco continua reservado por
  `width`/`height`; "Voltar" devolve à lista (ou ao menu quando se veio direto). O formulário do
  recado da cliente continua embaixo do vídeo (Q3) e o agradecimento volta ao mesmo lugar. Payload
  vazio = menu sem "Recados especiais", como hoje sem "Ver a mensagem especial" (SC-006).
- *[completude, 02/10]* **Armadilhas da máquina de cenas** (lidas em `NfcPage.tsx` nesta base) e
  o que o Princípio X pede da cena nova:
  - O estado do recado é da **página**, não do vídeo: `cenaVisivel` vira `agradecimento` sempre que
    `cena === "mensagem" && recado.enviado` (`:349-350`), e só `voltarAoMenu` chama
    `recado.limpar()` (`:324-333`). Com a lista, enviar embaixo do vídeo 1, voltar e abrir o vídeo
    2 cairia direto no agradecimento antigo — "Voltar à lista" faz a mesma limpeza de
    `voltarAoMenu`.
  - `videoFalhou` (`:262`) é um booleano só: zera ao trocar de vídeo, senão o defeito de um
    arquivo marca os outros dois.
  - O rascunho (`mensagem`, `nome`) continua um só e acompanha a cliente de um vídeo a outro (com
    a Q5 = A é o mesmo recado da luminária; com B, vale o vídeo aberto na hora do envio).
  - **A lista não monta `<video>`**: a duração vem do payload e só o vídeo escolhido carrega
    (`preload="metadata"`, `:533`). Três players na lista gastariam o plano de dados da cliente e
    encostariam no limite de 120 requisições por minuto da rota de mídia (`nfc_read.py:84`).
  - **Vídeo que some no meio da visita** (removido ou devolvido à fila enquanto a página está
    aberta): o refetch tira o item; a rede de segurança que já existe (`:664`) devolve a cliente à
    lista, ou ao menu se não sobrou nenhum. Lista que cai de dois para um com a cliente nela
    continua lista até ela sair — a tela não pula sozinha.
  - **"Voltar" do celular**: as cenas são estado do React (`:257`), sem histórico do navegador; o
    gesto de voltar sai da página, hoje e depois — agora de um nível mais fundo. Não muda aqui.
  - **Mobile**: título pode ter 200 caracteres — o botão da lista quebra em no máximo duas linhas,
    com reticências; alvo de toque `min-h-[48px]` como os botões do menu; nada de rolagem
    horizontal de 320 a 430 px; três itens mais "Voltar" cabem sem rolar em 375x812 (com teto
    maior — Q2 = C ou D — a lista rola). Conferir vídeo deitado logo depois de vídeo em pé (a tag
    14 tem 1080x608): o palco muda de proporção ao trocar de vídeo.

### Docs

`docs/01` §2.2.1 (o parágrafo "1 vídeo ativo por tag") e §3.13.2b (linhas do `POST`, `DELETE`,
`PATCH` novo e `GET /api/3d/nfc`); `docs/02` (`/3d/tags` nas duas abas, `/nfc/<code>` com a cena
`lista` no diagrama); `docs/03` (entrada nova); `docs/05` (limpeza futura de `video_delivery`
singular). `docs/00` e `docs/04` não mudam (RBAC e topologia iguais).

*[completude, 02/10]* **Textos que passam a mentir e não estavam na lista:**
- `docs/02:986-996` — o diálogo "Vídeo" descrito com um player e o botão **Substituir** ("o novo
  upload apaga arquivo e linha do vídeo anterior — 1 vídeo ativo por tag"); `:965` — a URL da tela
  ganha `?recados=<id>` ao lado de `?aba=videos`.
- `docs/05` — três linhas, não uma: a limpeza do `video_delivery` singular; a dívida do `client_id`
  do recado em tag de evento (seção 8), agora com o agravante de que reassociar a tag leva o recado
  antigo para debaixo do evento novo; e, na dívida 35 (retenção dos recados), "o volume hoje é
  zero" deixa de valer — os recados passam a ficar à vista para sempre.
- Comentários e docstrings no código: `app/api/nfc_read.py:39`
  ("hoje só vídeo, no máximo um") e `:134-135` ("substituir o vídeo cria uma entrega nova");
  `nfc_ops.py:379-380`, `:386`, `:464`, `:483` e o comentário da corrida em `:499-502`;
  `apps/public/src/pages/NfcPage.tsx:271`; `apps/internal/src/lib/nfc.ts:231` ("Envia (ou
  substitui)").
- `docs/04` não cita tag, luminária nem vídeo NFC (`grep -i nfc` vazio) — conferido, não muda.
  `docs/01` §4.3 também não: o `PATCH` novo usa o gate que a tabela já lista (linha 1596).
- Não há gêmeo Jinja: `app/impressoes3d/` não tem `routes.py` e `app/templates` não cita NFC — o
  domínio nasceu API + React (255). Nada a manter igual em dois lados.

### O que NÃO fazer, e por quê

- **Recado por vídeo** (coluna `delivery_id` em `nfc_tag_messages`): só se o dono pedir na Q5 — a
  Opção A (recomendada) mantém o recado da luminária, como ele pediu em 09/09; a B exigiria
  migration e mudaria o contrato público do recado.
- **"Ocultar sem apagar"** (`is_active=false` por botão): a coluna existe, mas vira um terceiro
  estado para explicar à equipe; remover já resolve, e o mestre torna reenvio barato.
- **Arrastar para ordenar**: ↑/↓ em lista de três itens é mais simples, acessível por teclado e não
  pede biblioteca nova.
- **Tela própria de recados, resposta ao recado, e-mail**: decisão do dono em 09/09 (spec 297,
  "Fora de escopo"); a D6 não a reabre.
- **Moldura por vídeo ou por tag, `kind` novo (foto/link), mudar a conversão ou a abertura**: fora
  do pedido. A URL `/nfc/<code>` não muda (docs/00 §6 item 20).

## 5. Arquivos a tocar

**Backend**
- `app/constants.py` — `NFC_MAX_VIDEOS_POR_TAG = 3`.
- `app/impressoes3d/nfc_ops.py` — `add_delivery` (teto, sem substituição, `sort_order`),
  `update_delivery` (novo), `remove_delivery` (trava), `serialize_tag` (`video_deliveries`),
  `_serialize_public_delivery` (`id`, `duration_seconds`).
- `app/api/nfc_write.py` — `PATCH .../entregas/<id>` (novo), `DELETE` com 409, docstring do `POST`.
- `app/models.py` — só a docstring de `NfcTagDelivery` (2471-2474), que passaria a mentir.
- `app/notificacoes/notificacoes_ops.py` — `link_path` de `notificar_recado_nfc`.

**Frontend interno**
- `frontend/apps/internal/src/lib/nfc.ts` — tipos, `videosDaTag`, `useAtualizarNfcVideo`, polling.
- `frontend/apps/internal/src/pages/Tags3DPage.tsx` — colunas Vídeos/Recados, `RecadosDaTag`
  montado aqui, `?recados=<id>`.
- `frontend/apps/internal/src/components/nfc/VideoDialog.tsx` — lista de vídeos, título em linha,
  ordem, remover com trava.
- `frontend/apps/internal/src/components/nfc/NfcVideoCard.tsx` — card por entrega, selo de recados
  sempre que houver recado.
- `frontend/apps/internal/src/components/nfc/NfcVideosPanel.tsx` — cards por entrega, KPIs, selo na
  lista "Sem vídeo", `RecadosDaTag` sobe para a página.
- `frontend/apps/internal/src/components/notificacoes/NotificacaoItem.tsx` — ícone do
  `recado_nfc.novo`.

**Público**
- `frontend/apps/public/src/lib/nfc.ts` — `id?`, `duration_seconds?`.
- `frontend/apps/public/src/pages/NfcPage.tsx` — cena `lista`, botão "Recados especiais", vídeo
  escolhido, caminhos de volta.

**Docs** — `docs/01_SISTEMA_E_BANCO.md`, `docs/02_MAPA_DE_PAGINAS_E_UX.md`,
`docs/03_HISTORICO_MUTACOES.md`, `docs/05_DIVIDA_TECNICA.md`.

**Scripts** — nenhum. Não há dado a migrar: as 19 entregas ficam como item único da lista com
`sort_order = 0`; nada para o dono rodar no Shell do Render.

*[completude, 02/10]* **Faltavam nesta lista:**
- `app/api/nfc_read.py` — só docstrings (`:39`, `:134-135`); nenhuma linha de código muda, mas o
  arquivo entra no diff.
- `app/impressoes3d/nfc_ops.py` — além do que está acima: `list_tags` (`:248-263`) ganha
  `selectinload(NfcTag.deliveries)` (premissa nova na seção 8) e saem as docstrings/comentários de
  "uma por tag" (`:379-380`, `:386`, `:464`, `:483`, `:499-502`).
- `specs/297-nfc-moldura-e-menu/verify_297.py` — o cenário 13 e os cinco reenvios para a mesma
  tag (nota da seção 6) são adaptados **no mesmo commit** que tira a substituição do `POST`; senão
  o verify da 297 fica vermelho na `main`.
- `frontend/apps/internal/src/components/nfc/RecadosDaTag.tsx` — só se a Q6 for A ou B (o título
  do diálogo e os textos mudam); com a Q6 = C não é tocado.
- `docs/02_MAPA_DE_PAGINAS_E_UX.md` — também `:965` e `:986-996` (ver "Docs", seção 4).
- *[06/10, segunda rodada]* Só se a Q8 for B ou C: `resolve_code` em `nfc_ops.py` e
  `registrar_recado` em `app/impressoes3d/nfc_recados_ops.py` (olhar o cancelamento do evento da
  tag); com C, também `apps/public/src/pages/NfcPage.tsx` (a tela de "evento cancelado"). Com a
  Q8 = A (recomendada), nenhum arquivo a mais.

## 6. Verificação

`specs/NNN-…/verify_NNN.py` contra o `manto_local` (`DATABASE_URL` de `.local-db-url`,
`FLASK_ENV=development`, `MANTO_SEM_THREADS=1`), reaproveitando o esqueleto do `verify_297.py`:
fixtures descartáveis (tag, usuário por papel, vídeo curto gerado com `libopenh264` —
`_gerar_video`, 156), `limiter.enabled = False` (103), conversão determinística por
`nfc_ops.processar_proxima()` em vez da thread, HTTP **fora** de `app.app_context()`, conferência de
escrita por conexão separada (`_no_banco`, 112), limpeza no `finally` com `roles.clear()`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | dois envios na mesma tag | duas linhas, dois arquivos no disco, `sort_order` 0 e 1; a primeira **não** foi apagada (regressão da substituição) | não |
| 2 | quarto envio | `400` com `fields.file`; as três linhas e os três arquivos intactos (conexão separada) | **sim** |
| 3 | `PATCH` título | título novo, `file_path` igual, nada entrou na fila; aparece no payload público com o texto novo | não |
| 4 | `PATCH` posição | a terceira vira primeira; irmãs renumeradas 0..2 numa transação; `GET /api/nfc/<code>` devolve na ordem nova | não |
| 5 | `DELETE` de entrega `pendente` | `409` no envelope; depois de `processar_proxima()` o `DELETE` dá 200 e os três arquivos somem | **sim** (a primeira metade) |
| 6 | payload público com 3 prontas e 1 pendente | `deliveries` traz exatamente as 3, na ordem, com `id` e `duration_seconds`; a pendente não vaza (cenário 11 da 297) | não |
| 7 | SC-006 | código inexistente, tag desativada e tag sem vídeo pronto: três respostas idênticas, inclusive `deliveries: []` | não |
| 8 | recado em tag **sem vídeo** (POST público) | gravado; `GET /api/3d/nfc` traz `messages_count = 1`; `GET .../recados` 200; o sino aponta `link_path=/3d/tags?recados=<id>` | não |
| 9 | RBAC do `PATCH` e do `DELETE` | sem sessão 401; com papel `COMERCIAL` 403; nada mudou no banco | **sim** |
| 10 | compatibilidade | `video_delivery` (singular) continua igual ao primeiro de `video_deliveries` | não |
| 11 | fila única | três `pendente` da mesma tag: nunca mais de uma `processando` (cenário 18 da 297 reaproveitado) | não |
| 12 | limpeza | tag, entregas, recados, notificações, arquivos e usuários descartáveis apagados | — |

**Verify existente que esta feature quebra:** o cenário 13 do `verify_297.py` ("Enviar um segundo
vídeo enquanto o primeiro está na fila é RECUSADO", docstring linha 20; função em 497-508) está na
lista dos que DEVEM ser recusados (linha 29) e passa a ser aceito com três linhas `pendente` — a
entrega reescreve esse cenário na 297 (vira o cenário 11 desta tabela) ou o retira com a razão
anotada; os outros 18 continuam válidos. Os `scripts/db/verify_261_nfc_entregas.py` e
`verify_265_nfc_revisao.py` (gitignored, anteriores à 266) afirmam a substituição e "`DELETE` →
`video_delivery` null"; são história, não portão.

*[completude, 02/10]* **O `verify_297.py` quebra em mais do que o cenário 13** — "os outros 18
continuam válidos" não se sustenta. O verify reenvia vídeo para a **mesma** tag
(`estado["tag_video_id"]`) cinco vezes, contando com a substituição: `cen_01` (`:304`), `cen_04`
(`:352`), `cen_13` (`:512`), `cen_16` (`:623`) e `cen_17` (`:652`). Sem substituição, a primeira
quebra é o `cen_05` (`:375`: `len(deliveries) == 1` no payload público, logo depois do segundo
envio do `cen_04`); `cen_09` (`:449`) passa a ler em `video_delivery` o **primeiro** vídeo, não o
último enviado; e, com teto 3, o quarto envio (`cen_16`) recebe o 400 do teto e o `_enviar_ok`
(`:198-206`) derruba a rodada. A adaptação é um ajudante "remover a entrega anterior e enviar" no
lugar do `_enviar_ok` nesses pontos (e o campo `acrescentar`, se a premissa da seção 8 ficar), no
mesmo commit que tira a substituição; rodar o `verify_297.py` inteiro entra nos portões desta
feature. Atenção à numeração: as funções 12 e 13 estão trocadas em relação à docstring — o
"cenário 13" (segundo envio recusado) é `cen_12_segundo_envio_na_fila_e_recusado` (`:496`) e o
"cenário 12" (vídeo deitado) é `cen_13_…` (`:511`).

*[completude, 02/10]* **Cenários que faltavam** (a tabela acima cobre o caminho feliz e um papel
só; estes cobrem erro, concorrência e o resto do Princípio XIII):

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 13 | título de 201 caracteres no `POST` e no `PATCH` | 400 `fields.title` nos dois (hoje o `POST` dá 500); nada gravado; o arquivo cru do `POST` recusado não ficou em `entrada/` | **sim** |
| 14 | `PATCH` com `position` fora de 0..n-1, com texto no lugar do número e com corpo vazio | 400 nos três; ordem intacta por conexão separada | **sim** |
| 15 | `PATCH` e `DELETE` com a entrega de **outra** tag na URL | 404; a entrega da outra tag intacta | **sim** |
| 16 | RBAC do `POST` (contrato alterado) e mais dois papéis além de `COMERCIAL` (`FINANCEIRO`, `CASTING`) no `PATCH`/`DELETE` | 401/403; nenhuma linha, nenhum arquivo | **sim** |
| 17 | teto com entrega que falhou | duas prontas + uma `falhou`: o quarto envio é recusado; removida a falha, o envio é aceito | **sim** (a primeira metade) |
| 18 | segunda conferência do teto (a corrida, sem threads) | com `tag.deliveries` já carregada e velha (2 linhas), inserir a terceira por conexão separada e chamar `add_delivery`: recusa, e o cru não fica em `entrada/` | **sim** |
| 19 | `PATCH` de título com a entrega `pendente` | 200; depois de `processar_proxima()` a entrega está `pronto` **com** o título novo (o worker não sobrescreve) | não |
| 20 | tag desativada com três prontas | `POST`/`PATCH` aceitos; o público devolve o payload vazio idêntico e a mídia 404 | não |
| 21 | buraco na ordem | três entregas, remove a do meio, envia outra: nasce com `max + 1`; um `PATCH` de posição renumera 0..2 | não |
| 22 | avisos antigos do sino | `notifications` anteriores com `link_path=/3d/tags?aba=videos` não são reescritas (4 no espelho) e o link continua abrindo a aba | não |
| 23 | _(segunda rodada de 06/10)_ tag com vídeo pronto ligada a evento descartável que é cancelado (`cancelled_at` gravado direto no banco) | **com a Q8 = A**: `GET /api/nfc/<code>` devolve o mesmo payload de antes do cancelamento; `POST` de recado aceito; a tag continua ligada ao evento (conexão separada) — o cancelamento não desliga a luminária (seção 8). Com a Q8 = B, o cenário se inverte: payload genérico idêntico ao da tag desativada, recado respondido 201 e não gravado, e passa à lista dos que devem falhar; com C, a página diz que o evento foi cancelado e não grava o recado | não (com A) |

A lista "DEVEM ser recusados" do verify novo: 2, 5, 9, 13, 14, 15, 16, 17 e 18. Nenhuma escrita
externa entra nesta feature — não há e-mail, Google, WhatsApp nem pagamento no domínio; o sino é
tabela interna e o backup do Drive (`app/backup_drive.py:31`) já empacota `nfc_media` inteira —,
então a trava do Princípio XIV não tem o que cobrir; o verify roda com `FLASK_ENV=development` e
`MANTO_SEM_THREADS=1` de qualquer forma, porque `create_app()` sobe threads com credencial real.

Tela aberta, o que faltava no passeio: o teto em **duas abas** (a segunda recebe o 400 e a lista se
corrige sozinha); o sino clicado **com `/3d/tags` já aberta** (o diálogo abre sem recarregar); na
página pública, enviar recado embaixo do vídeo 1, voltar à lista e abrir o vídeo 2 (não pode cair
no agradecimento), e trocar de vídeo em pé para vídeo deitado.

Portões além do verify: `cd frontend && npm run typecheck`; `ruff check` nos arquivos tocados;
tela aberta — `/3d/tags` (tabela com a coluna Recados, diálogo com três vídeos, reordenar, o 409 do
Remover em fila) e `/nfc/<code>` em **viewport mobile 375x812, num navegador visível que anime**
(menu → Recados especiais → lista → vídeo → recado → agradecimento → voltar, mais "reduzir
movimento") — este passeio quita também o T045 da 297; e-mail real travado (nenhum e-mail sai deste
domínio, mas as flags ficam ligadas de qualquer forma).

## 7. Dúvidas de implementação (para o dono responder)

*Ordem: da que mais muda a entrega para a que menos. Numeração antiga (conferência de código
acima) → nova: Q1 = Q1 · Q3 → Q2 · Q5 → Q3 · Q4 = Q4 · Q2 → Q6; a Q5 é nova.*

### Q1 — Com um vídeo só na luminária, o botão leva direto ao vídeo (como hoje) ou sempre à lista "Recados especiais"?

**Por que importa:** hoje 19 de 19 luminárias com vídeo têm exatamente um; a lista de um item custa
um toque a mais em todas elas e quebra a regra da 297 de que todo destino do menu fica a um toque.
O texto do botão vem junto: hoje ele se chama "Ver a mensagem especial".

**Recomendado:** Opção A — a lista só aparece quando há dois ou mais; com um só, o botão abre o
vídeo e a cliente não percebe diferença da página de hoje. A lista com título por vídeo (D6)
continua existindo em toda luminária com dois ou mais.

| Opção | Descrição |
|---|---|
| A | Um vídeo: o botão continua "Ver a mensagem especial" e abre o vídeo direto; dois ou mais: "Recados especiais" abre a lista. |
| B | Sempre "Recados especiais" e sempre a lista, mesmo com um vídeo (o menu fica igual para toda luminária). |
| C | Um vídeo: o botão já se chama "Recados especiais", mas abre o vídeo direto, sem lista; dois ou mais: a lista. |

**Resposta do dono:** _(em branco)_

### Q2 — Cada luminária carrega até 3 vídeos, como o plano assumiu, ou outro teto?

**Por que importa:** cada vídeo custa ~28 MB no disco (versão entregue + mestre), alguns minutos
de conversão numa fila que atende um vídeo por vez na plataforma inteira [não conferido: o tempo
real só o log de produção diz] e espaço no backup do Drive (6,5 de 15 GB); com 35 tags, o teto 3
vale até 2,9 GB, e sem teto não há como estimar. O teto também é o tamanho da lista que a cliente
rola no celular.

**Recomendado:** Opção B — 3 cabe no disco e no backup, e a lista continua legível no celular.

| Opção | Descrição |
|---|---|
| A | 2 vídeos por luminária. |
| B | 3 vídeos por luminária (premissa do PLANO). |
| C | 5 vídeos por luminária. |
| D | Sem teto (o limite passa a ser o disco; a lista pública vira rolável). |

**Resposta do dono:** _(em branco)_

### Q3 — A cliente escreve o recado só depois de assistir a um vídeo (como hoje) ou o menu ganha um botão próprio "Deixar um recado", disponível também em luminária sem vídeo?

**Por que importa:** hoje o formulário do recado fica embaixo do vídeo; luminária sem vídeo pronto
não tem como receber recado — e 3 tags sem vídeo já foram abertas 5 vezes no espelho (as três de
**estoque**, ids 21, 22 e 23, sem evento e sem cliente). A única tag de cliente direta (id 11,
brinde de campanha sem show) nunca foi aberta — mas é nela que o recado seria o único retorno.

**Recomendado:** Opção A — manter como o dono desenhou em 09/09 ("ao entrar na mensagem especial, a
pessoa pode enviar uma mensagem"); o pedido deste item é ler os recados no ERP, não mudar onde a
cliente escreve. A Opção B é barata (o envio público já aceita recado de qualquer luminária ativa,
e a página continua sem revelar se o código existe — detalhe na seção 8) e vale se o dono quiser
retorno também das luminárias sem vídeo.

| Opção | Descrição |
|---|---|
| A | Como hoje: o formulário fica embaixo de cada vídeo; luminária sem vídeo não recebe recado. |
| B | Formulário embaixo de cada vídeo **e** botão "Deixar um recado" no menu, em toda luminária (inclusive sem vídeo e no menu genérico). |
| C | Só o botão do menu; o formulário sai de baixo do vídeo. |

**Resposta do dono:** _(em branco)_

### Q4 — O título do vídeo passa a ser obrigatório a partir do segundo vídeo da mesma luminária?

**Por que importa:** a D6 diz "cada um com o seu título". Com um vídeo, "sem título" cai no texto
padrão e ninguém nota; numa lista, dois itens sem título viram "Mensagem especial 1" e "Mensagem
especial 2", e a cliente não sabe qual abrir. Hoje 3 das 19 entregas não têm título.

**Recomendado:** Opção B — o primeiro continua como hoje (nada muda para as 19 existentes); do
segundo em diante o envio exige título, porque a lista só faz sentido com nome.

| Opção | Descrição |
|---|---|
| A | Título sempre opcional; sem título a lista mostra "Mensagem especial N". |
| B | Opcional no primeiro vídeo, obrigatório do segundo em diante. |
| C | Obrigatório sempre, inclusive nos envios de hoje (as 3 entregas sem título ficam como estão). |

**Resposta do dono:** _(em branco)_

### Q5 — Quando a cliente escreve embaixo de um dos vídeos, o recado fica guardado só na luminária (como hoje) ou também diz a qual vídeo ela respondeu?

**Por que importa:** com até três vídeos de pessoas diferentes na mesma luminária, a resposta da
cliente pode ser para um deles, e o ERP não teria como saber qual. Guardar o vídeo junto do recado
exige coluna nova no banco (migration — o cabeçalho "Migration não" muda), muda o que a página
pública envia, e deixa recado apontando para vídeo que a equipe removeu. Em 09/09 o dono pediu o
recado "associada a cliente e também associada ao link" — a luminária —, e o PLANO manteve isso
como premissa da D6; a pergunta só existe porque agora há mais de uma "mensagem especial".

**Recomendado:** Opção A — só a luminária, como em 09/09: a equipe lê o recado na tag, os vídeos
de uma luminária são da mesma família, e quem responde a alguém costuma dizer no texto. Sem
migration e sem mudar o que a página envia.

| Opção | Descrição |
|---|---|
| A | Só a luminária, como hoje (sem migration). |
| B | A luminária **e** o vídeo que estava aberto quando ela escreveu; o ERP mostra "respondendo a: <título do vídeo>" (migration e mudança no envio da página; recado de vídeo removido mostra "vídeo removido"). |

**Resposta do dono:** _(em branco)_

### Q6 — Como o ERP e o sino devem chamar os vídeos e as mensagens da cliente, agora que a página pública chama os vídeos de "Recados especiais"?

**Por que importa:** desde a 297 "recado" no ERP é o que a **cliente** escreve (card "1 recado
novo", diálogo "Recados — tag nº X", sino "deixou um recado na luminária"); se o vídeo também vira
"recado", a equipe fala de duas coisas com a mesma palavra — a mesma confusão que a 298 teve de
desfazer com "formulário/evento".

**Recomendado:** Opção A — a palavra do público fica como o dono escreveu; dentro do ERP, vídeo é
"vídeo" e o que a cliente escreve é sempre "recado da cliente".

| Opção | Descrição |
|---|---|
| A | Público: "Recados especiais" (vídeos). ERP: "Vídeos" para os vídeos; "Recados da cliente" (coluna, diálogo e sino) para o que ela escreve. |
| B | Renomear o que a cliente escreve para "Mensagens da cliente" no ERP e no sino; "recado" passa a ser só o vídeo, dentro e fora. |
| C | Deixar "recado" para as duas coisas e distinguir pelo contexto da tela. |

**Resposta do dono:** _(em branco)_

### Q7 — Na página da cliente, o que ela escreve de volta continua se chamando "recado", agora que o menu chama os vídeos de "Recados especiais"?

*[pergunta acrescentada pela crítica de completude, 02/10 — a Q6 decide as palavras do ERP e do
sino; esta decide as da página que a cliente vê.]*

**Por que importa:** hoje a página diz, embaixo do vídeo, "Escreva um recado para a Manto",
"Enviar recado", "Recado enviado" e "Escrever outro recado". Com o menu novo, a cliente toca em
"Recados especiais", escolhe um vídeo e, logo abaixo dele, lê "Escreva um recado" — a mesma
palavra para o que a Manto mandou e para o que ela responde, na mesma tela. Trocar por "mensagem"
não resolve sozinho: se a Q1 ficar na opção A, a luminária de um vídeo só continua com o botão
"Ver a mensagem especial", e aí é "mensagem" que se repete.

**Recomendado:** Opção C — "resposta" não esbarra em nenhuma das duas palavras, qualquer que seja a
resposta da Q1, e a página já agradece com "Obrigada por escrever de volta". São quatro frases
numa tela só; o que a equipe lê no ERP é decidido na Q6 e não depende desta.

| Opção | Descrição |
|---|---|
| A | Como hoje: "Escreva um recado para a Manto", "Enviar recado", "Recado enviado" — mesmo com o menu "Recados especiais". |
| B | Trocar por "mensagem": "Escreva uma mensagem para a Manto", "Enviar mensagem", "Mensagem enviada". |
| C | Trocar por "resposta": "Escreva de volta para a Manto", "Enviar resposta", "Resposta enviada", "Escrever outra resposta". |

**Resposta do dono:** _(em branco)_

### Q8 — (nasceu da resposta de 06/10, segunda rodada) Quando o show é cancelado, a página da luminária ligada a ele continua mostrando os vídeos e aceitando recado da cliente, como hoje, ou deixa de funcionar?

**Por que importa:** hoje a página da luminária não olha o evento: show cancelado não muda nada
nela, e o recado que a cliente escrever chega ao Artista 3D como qualquer outro. Nenhuma resposta
sua decidiu isso. Para o que já estava ligado ao show cancelado você escolheu que o presente sai da
Fila 3D e das pendências (continua ligado ao evento, mas ninguém trabalha mais nele); e para o link
de avaliação, que também é uma página que a cliente abre, você escolheu que o link antigo passa a
dizer que o evento foi cancelado e não aceita nota. A luminária fica no meio: é um presente que
pode já estar na mão da cliente, mas é ligado a um show que não aconteceu. Hoje não há nenhuma
luminária de show cancelado (o espelho de 30/09 não tem evento cancelado). _(Acrescentado em
13/10.)_ Você decidiu também que a tela do evento cancelado fica só para consulta, menos os dados
de venda (1c-Q7). A luminária não está nessa tela — ela se edita em `/3d/tags` e a cliente a abre
na página pública —, então aquela resposta não responde esta.

**Recomendado:** Opção A — a página da luminária nunca mostra o evento, então nada do cancelado
aparece para a cliente; com o show cancelado fora da Fila 3D, a luminária que ainda não foi
impressa não é mais feita, e a que já foi entregue é um presente com vídeo na mão da cliente; e
para o caso raro já existe o "Desativar" da tag no ERP, que faz a página cair no menu genérico.
Não custa nada.

| Opção | Descrição |
|---|---|
| A | Como hoje: a página continua igual (vídeos e recado) mesmo com o show cancelado; quem quiser desligar uma usa "Desativar" na tag. |
| B | A luminária de show cancelado passa a se comportar sozinha como luminária desativada: menu genérico, sem vídeos e, portanto, sem o formulário do recado (se a Q3 trouxer o botão "Deixar um recado" ao menu, o recado responde "enviado" e não é guardado, como numa luminária desativada). Volta a funcionar se a tag for ligada a outro evento ou cliente. Umas 2 tarefas a mais. |
| C | Como o link de avaliação: a página diz à cliente que o evento foi cancelado e não aceita recado. A página passa a revelar que aquele código existe, coisa que a 297 proibiu, e a citar um evento que ela nunca mostrou. Umas 3 tarefas a mais. |

**Resposta do dono:** _(em branco)_

## 8. Premissas que tomei sozinho

- **Sem migration.** `title`, `sort_order` e `is_active` existem desde a 261; o teto é constante,
  não coluna. As 19 entregas atuais seguem com `sort_order = 0` e viram o item único da lista.
- **O teto conta linhas de vídeo em qualquer estado** (inclusive `falhou`): vaga só volta ao
  remover. Contar só as prontas deixaria uma tag acumular falhas invisíveis.
- **A trava "aguarde o anterior" sai do `POST`** porque não há mais substituição; três envios
  seguidos entram na fila e saem um a um (a fila única da 297 não muda). A corrida passa a existir
  só no `DELETE`, e é lá que a trava mora (409) — sem apagar nada no meio de uma conversão.
- **Ordem padrão = ordem de envio**; a equipe reordena com ↑/↓; o servidor renumera 0..n-1 numa
  transação. Nada de arrastar.
- **Título continua opcional no primeiro vídeo** (regra de hoje); a Q4 decide o resto. Sem título,
  a lista pública mostra "Mensagem especial N" e a cena do vídeo mantém "Um vídeo especial para
  você".
- **Um card por entrega** na aba Vídeos (e não um card por tag com abas internas): mantém
  `preload="metadata"` por player e o agrupamento por evento que já existe; "vídeo 1 de 3" liga os
  cards da mesma tag.
- **`video_delivery` singular fica por um ciclo** (= primeiro da lista) por causa do deploy
  cruzado; a remoção é limpeza registrada em `docs/05`, não parte desta feature.
- **`id` e `duration_seconds` no payload público** são opcionais e neutros quando ausentes; o
  `id` já viaja dentro de `media_url`, então não revela nada novo.
- **O recado continua da luminária até a Q5**: na Opção A (recomendada) não há coluna nova e o
  sistema não registra qual vídeo estava aberto quando ela escreveu; se o dono escolher B, entra
  migration (`delivery_id` nulo nos recados antigos), o `POST` público ganha o id do vídeo e o
  cabeçalho ("Migration não") muda — o item cresce.
- **Marcar lidos ao abrir continua**: o defeito do fato 6 é a falta de entrada, não a marcação.
  A entrada passa a ser a coluna "Recados" (sempre) e o selo em todo card/linha com
  `messages_count > 0`.
- **Quem lê e quem é avisado dos recados não muda**: Artista 3D e Superadmin (premissa do PLANO
  para a D6; é o RBAC da 297). O Comercial continua sem acesso a `/3d/tags`.
- **A cliente só vê vídeo pronto**: um vídeo em fila ou que falhou não entra na lista nem muda o
  menu (regra da 297; cenário 6 da seção 6); com um pronto e outro na fila, a página se comporta
  como luminária de um vídeo só (Q1).
- **A Opção B da Q3 não cria oráculo de códigos**: `POST /api/nfc/<code>/recados` já responde 201
  para qualquer código (`nfc_write.py:254-256`) e `aceita_recado` já viaja `True` no payload vazio
  (`nfc_read.py:48`); o botão do menu seria igual em toda luminária.
- **`?recados=<tag_id>` na URL** abre o diálogo (link do sino); o parâmetro é limpo com `replace`,
  como o `?aba=`. Lição da 272/303: o sino só serve se aterrissa na coisa certa.
- **`is_active` da entrega fica sem botão** (remover é a única saída); a coluna continua lá para
  o dia em que "ocultar" for pedido.
- **"Substituir" sai do diálogo**: trocar o arquivo de um vídeo passa a ser remover + enviar outro
  (o título se edita em linha e a posição se ajusta com ↑/↓); "Substituir" ao lado de "Enviar outro
  vídeo" seriam dois caminhos para a mesma coisa.
- **Título: o `POST` de hoje não valida tamanho** (`add_delivery` só faz trim, `nfc_ops.py:550`;
  a coluna é `String(200)`): um título de 201+ caracteres hoje vira erro de banco (500), não 400.
  O `400 fields.title` proposto para o `PATCH` entra também no `POST`, pela mesma
  `NfcValidationError("title", …)`; o `VideoDialog` já lê `fieldError(enviar.error, "title")`
  (`VideoDialog.tsx:95`). Maior título no espelho: 32 caracteres.
- **`client_id` do recado continua copiando só a cliente DIRETA** (`nfc_recados_ops.py:69`) — as
  tags de evento gravam `NULL`. Corrigir pede `client_of_event`, que mora na camada de API e ops não
  importa; fica como dívida a registrar em `docs/05` na entrega, não como escopo.
- **`MEDIA_PATTERNS` do `server.js:632`** também casa o `PATCH` novo (`.../entregas/<id>`); efeito:
  prazo de inatividade longo numa chamada JSON — inofensivo, sem mudança no proxy.
- **O passeio animado pela página pública (T045 da 297) vira portão desta feature**, num navegador
  visível, porque as cenas são as mesmas e nunca foram vistas em movimento.
- **Verify com fixtures próprias** (o espelho tem 19 entregas reais, mas nenhuma com mais de um
  vídeo); vídeo gerado com `libopenh264`, como na 297.
- **Nada para o dono rodar** no Shell do Render; a recontagem pré-specify é só leitura.

*[completude, 02/10]* Premissas que faltavam (todas técnicas; confirmar no `/speckit-plan`):

- **Aba velha depois do deploy: "Substituir" passaria a ACRESCENTAR.** O bundle de hoje manda o
  mesmo `POST` para trocar o vídeo (`VideoDialog.tsx:144`, botão em `:397`). Com o backend novo,
  uma aba aberta antes do deploy acrescenta em vez de substituir, continua mostrando o vídeo antigo
  (`video_delivery` = o primeiro) e nem liga o polling; a pessoa tenta de novo, e a cliente passa
  a ver o vídeo velho mais duas cópias do novo. O "qualquer ordem de subida é segura" da seção 9
  vale para a leitura, não para esta escrita. Saída proposta: o bundle novo manda um campo
  multipart `acrescentar=1`; **sem o campo e com a tag já tendo vídeo**, o servidor recusa com 400
  `fields.file` ("Esta tela está desatualizada — recarregue a página para enviar outro vídeo."),
  texto que o diálogo antigo já sabe mostrar (`fieldError(enviar.error, "file")`). Sem o campo e
  sem vídeo, aceita como hoje. São três linhas e saem junto do `video_delivery` singular (mesma
  linha no `docs/05`). O `_enviar` do `verify_297.py` (`:184`) não manda o campo — pesa na
  adaptação dele (nota da seção 6). Alternativa mais barata: aceitar o risco e pedir aos 4
  usuários que recarreguem `/3d/tags` depois do deploy.
- **`list_tags` carrega as entregas de uma vez** (`selectinload(NfcTag.deliveries)`,
  `nfc_ops.py:254-259`): hoje `serialize_tag` dispara uma consulta por tag (`deliveries` é
  `lazy=True`, `models.py:2538-2541`) — 35 consultas por listagem, repetidas a cada 3 s enquanto
  houver fila, no mesmo contêiner de uma CPU que está convertendo. Com fila três vezes mais
  comprida, a janela de polling triplica. Uma linha, na função que a feature já toca.
- **Pico de disco é o arquivo cru, não os ~28 MB do entregue.** Cada entrega `pendente` segura o
  cru em `nfc_media/entrada/` — até 250 MB — até converter, e a que falha o segura até ser
  removida (`_limpar_entrada` só roda no sucesso, `nfc_ops.py:792`). Sem a trava "aguarde o
  anterior", uma tag pode ter três crus na fila em vez de um: dez luminárias de um show são até
  7,5 GB transitórios num disco de 9,8 GB [não conferido: produção]. Disco cheio não derruba o
  envio (vira 400 "Não foi possível guardar o vídeo agora", `:535-537`), mas derruba o resto da
  plataforma que grava em `instance/`. O backup das 02:00 empacota `nfc_media` inteira
  (`app/backup_drive.py:31`), cru incluído. Não há teto de fila no desenho; se o `du` da seção 3
  vier apertado, o teto entra no plan (constante, sem pergunta ao dono).
- **Nenhuma variável de ambiente, nenhuma flag** (Princípio XIV): o teto é constante em
  `app/constants.py`; produção não precisa de nada no painel do Render.
- **As classes de cenário da agenda não se aplicam, com número**: das 35 tags, 19 têm evento — os
  19 já passaram, os 19 vieram do Google, nenhum cancelado, nenhum marcado como sumido (303),
  nenhum de grupo nem filho, nenhum com pedido de exclusão (espelho, 02/10). O vídeo e o recado
  não leem data, situação, grupo nem pagamento do evento; a tag de evento cancelado ou sumido
  continua servindo a página (a luminária já está na mão da cliente). *[06/10, segunda rodada:
  para o sumido, continua; para o cancelado, é o comportamento de hoje e não premissa — a Q8
  decide, e com a 1c-Q2 = B a luminária de show cancelado nem sempre chegou à mão da cliente.]* O
  selo de cancelado na lista de `/3d/tags` é da **1c** (premissa 20 dela), não daqui.
  _(Segunda rodada de 06/10 — 1c-Q2 = B; corrigido na conferência de 06/10.)_ **Hoje a luminária
  de um evento cancelado continua funcionando na página pública** — fato do código, não decisão:
  `resolve_code` (`app/impressoes3d/nfc_ops.py:212-242`) decide só pela tag — existe e está ativa
  — e monta o payload com o produto e os vídeos prontos, sem ler o evento; `registrar_recado`
  (`nfc_recados_ops.py:30`, condição em `:62`) grava com a mesma regra; o cancelamento não toca a
  tag (`cancel_ops.py` não cita `nfc`). **Nenhuma resposta do dono decide a página da luminária**: a
  1c-Q2 = B trata das filas do 3D e das listas de escolha (o presente já ligado continua ligado e
  só sai da fila), e a frase "isso é mais quando já tiver coisas associadas a um evento que é
  cancelado" diz de que trata a pergunta, não que a página continua; a resposta mais parecida, a
  do link de avaliação (1c-Q5 = B: o link antigo passa a dizer à cliente que o evento foi
  cancelado e não aceita nota), vai no sentido oposto. É "o que acontece com o que já existe", e
  por isso virou a **Q8** (recomendada A, como hoje), em vez de premissa. Até a resposta, o desenho
  não toca `resolve_code` nem `registrar_recado`, e o cenário 23 da seção 6 vale para a Q8 = A. O
  "desativar" da tag no ERP já existe e faz a página cair no menu genérico (cenário 7). Como
  `/3d/tags` mostra a tag ligada a um cancelado é da 1c, e ela manteve o selo "Cancelado" ao lado
  do evento da tag (premissa 20 dela, agora pela premissa 28: depois da 1c-Q4 — "Não deve ser algo
  que fica poluindo o calendário e outras coisas" —, o cancelado só aparece como o "evento de" uma
  coisa viva ligada a ele). Na tela que esta feature redesenha, o evento da tag aparece em mais
  dois lugares além da coluna Evento: o título do grupo de cards da aba Vídeos
  (`NfcVideosPanel.tsx:137`) e a coluna "Evento / cliente" da lista "Sem vídeo" (`:275`) — quem
  subir depois, 1c ou 5a, mantém o selo neles.

## 9. Dependências e encavalamento

- **Arquivos**: nenhum outro item do backlog toca `app/impressoes3d/*`, `app/api/nfc_*.py`,
  `components/nfc/*`, `Tags3DPage.tsx` nem `apps/public/src/pages/NfcPage.tsx` [conferido nos
  quatro arquivos que existem em `docs/backlog/` — 1b, 1c, 1d, 2a; os demais ainda não têm
  arquivo]. O único ponto
  compartilhado é o catálogo de `app/notificacoes/notificacoes_ops.py` (`DESTINATARIOS_POR_KIND`)
  e o mapa de ícones de `NotificacaoItem.tsx`: a 303 já mexeu neles (`KIND_EVENTO_SUMIU_GOOGLE`), e
  **2a** (cancelamento com aviso no sino) e **4b** (checklist do coordenador) provavelmente
  acrescentam `kind`s — conflito de merge trivial, uma linha cada; aqui só muda o `link_path` de um
  `kind` existente.
- **Tabelas**: `nfc_tag_deliveries` (escrita), `nfc_tag_messages` (leitura), `notifications` (só o
  `link_path` gravado em avisos novos). Ninguém mais no backlog as toca. **Sem migration**, então
  sem conflito de cabeça de Alembic com **1b** (duas tabelas), **2a** ("a decidir no plan"), **4b**
  (sim) ou **6a/6b** (provável) [4b e 6a/6b não conferidos: sem arquivo em `docs/backlog/`].
- **Caminho de exclusão do evento não chega à tag**: `nfc_tags.event_id` é FK `ondelete="SET
  NULL"` (`app/models.py:2435-2437`); `_clear_event_side_tables` (`app/calendar/routes.py:263`),
  `cancel_ops.py` e `sumico_ops.py` (303) não citam `nfc`. Entregas e recados só caem em cascata
  da **tag** (`models.py:2540` e `2581`), que não é apagada por contrato. O único laço com a agenda
  é `impressoes3d_ops.py:354` → `sync_event_gift_tags` (cria tags quando o evento ganha brinde), que
  não toca entrega. Cancelar, retirar ou apagar evento (1b, 1c, 2a) não mexe em nada daqui
  *[06/10: salvo se a Q8 for B ou C — aí a página pública passa a ler o cancelamento do evento]*.
- **Ordem**: não depende de nada e nada depende dele — **1b, 1c, 1d, 2a, 2b, 3a, 3b, 4a, 4b, 4c,
  6a, 6b** podem subir antes ou depois. É o único item do backlog que toca uma superfície pública
  sem mexer em dinheiro, então pode ser puxado para frente se o dono quiser uma entrega visível
  cedo, ou ir junto da onda 4 (**4a/4b/4c**) num deploy noturno.
- **Fila de conversão**: nada mais a usa; a dívida 36 do `docs/05` (vídeo da loja virtual pesado)
  reusaria `video_ops.py`, mas não está no backlog.
- **Da 303**: nada se altera. Reaproveita-se a lição de método — o que mexe em regra desenhada pelo
  dono vai como pergunta (Q1, Q3, Q5), e o `_suppress_*` do `app/config.py` continua irrelevante aqui
  (nenhum e-mail nem Google neste domínio).
- **Deploy cruzado**: `video_deliveries` nasce opcional no TypeScript; o bundle antigo com backend
  novo continua lendo `video_delivery`; backend antigo com bundle novo cai no `videosDaTag`
  (lista de um). Qualquer ordem de subida é segura.

*[completude, 02/10]* O que faltava nesta seção:

- **A 1c toca o mesmo arquivo e a mesma tela** — o "nenhum outro item toca `app/impressoes3d/*`" do
  primeiro bullet foi escrito quando a 1c ainda não tinha as premissas de 02/10. Hoje ela mexe em
  `nfc_ops.update_tag` (recusa vínculo novo com evento cancelado), em `serialize_tag` (põe
  `situacao` dentro do `event` resumido — premissa 20 dela), em `lib/nfc.ts`, ~~em
  `AssociarDialog.tsx`~~ *[06/10, segunda rodada: saiu da 1c — pela regra geral da 1c-Q2, o
  cancelado some da busca de eventos no servidor, e o diálogo não muda]* e desenha o selo onde
  `/3d/tags` mostra o evento. Aqui, `serialize_tag`
  ganha `video_deliveries` e a tabela ganha as colunas Vídeos/Recados: mesmo arquivo, blocos
  diferentes, conflito de merge trivial — quem subir depois rebaseia. A 4c só cita
  `nfc_write.py:269` como evidência de varredura; não toca. _(Segunda rodada de 06/10; corrigido
  na conferência de 06/10.)_ A 1c-Q2 foi respondida **B**, com a regra geral de que o cancelado
  não aparece em nenhuma lista de escolha: o seletor de evento do "Associar" de `/3d/tags` deixa
  de oferecê-lo (filtro no servidor, pela 1c), o vínculo novo de tag com cancelado é recusado, e a
  1c também tira o cancelado da Fila 3D e das pendências de presente e recusa "Vincular presente
  3D" nele — nada disso é código deste item. Depois da 1c-Q4, a 1c **manteve** o selo "Cancelado"
  ao lado do evento da tag em `/3d/tags` (premissas 20 e 28 dela: o cancelado só aparece como o
  "evento de" uma coisa viva ligada a ele). O encontro com este item é de merge em `serialize_tag`
  e na tela: a coluna Evento da tabela, o título do grupo de cards da aba Vídeos e a coluna
  "Evento / cliente" da lista "Sem vídeo" (`NfcVideosPanel.tsx:137` e `:275`), que esta feature
  redesenha — quem subir depois mantém o selo. A página pública não muda por nenhuma das duas;
  se muda por causa do cancelamento é a Q8 (seção 8; cenário 23). _(13/10.)_ A **1c-Q7 = A** (a
  tela do evento cancelado só consulta, menos os dados de venda) não alcança este item: a
  luminária (tag, vídeos, recados) não é tela do evento — vive em `/3d/tags` e na página pública
  —, e nenhuma escrita daqui passa pela trava da 1c. O que a tela do evento tem de 3D é o painel
  "Presentes 3D" (`frontend/apps/internal/src/components/EventDetail/Presente3DSection.tsx`:
  status e remover, só para Artista 3D e Superadmin), que no cancelado ~~fica só de leitura pela
  1c~~ _(conferência de 13/10)_ segue a regra da 1c: o status trava, e **remover (soltar o
  presente) e soltar a tag continuam livres** — a opção A que o dono escolheu na 1c-Q7 os deixa
  livres pelo nome ("soltar tag NFC ou presente"), para reaproveitar — não é peça deste item. A **1c-Q6 = A** (sem "Mostrar cancelados") também não muda nada
  aqui: o selo "Cancelado" ao lado do evento da tag em `/3d/tags` é da 1c e segue.
- **Deploy cruzado, três casos que o último bullet não cobria**: (1) aba velha do ERP com backend
  novo — "Substituir" passaria a acrescentar (premissa nova na seção 8; é escrita, não leitura);
  (2) aviso novo do sino (`/3d/tags?recados=<id>`) aberto num bundle antigo cai na aba Tags sem
  abrir o diálogo — inofensivo; (3) página pública antiga com backend novo mostra só o primeiro
  vídeo (`find`, `NfcPage.tsx:272`), e página nova com backend antigo fica sem `id` e sem duração
  — cai no índice e esconde a duração.
- **Deploy no meio de uma conversão**: trocar o contêiner mata o ffmpeg; a entrega fica em
  `processando` até `destravar_presas` devolvê-la à fila, 30 minutos depois (`nfc_ops.py:688-703`),
  e nesse intervalo a fila inteira para (o `NOT EXISTS` de `:676-677`). Já é assim; com filas mais
  compridas, a chance de o push cair no meio de uma cresce. Antes do push desta e das próximas:
  conferir que não há entrega `pendente`/`processando`.
- **Se a Q5 for B, a migration que o cabeçalho anuncia**: nome provisório
  `NNN_recado_nfc_guarda_o_video`; uma coluna, `nfc_tag_messages.delivery_id`, inteira, nula, FK
  para `nfc_tag_deliveries.id` com `ON DELETE SET NULL` — `remove_delivery` apaga a linha do vídeo,
  e `CASCADE` levaria o recado da cliente junto (quebra o SC-008 da 297). Sem backfill (recado
  antigo fica nulo = "da luminária"); `downgrade` derruba a coluna (reversível; perde só o
  vínculo); escrita à mão, saindo da cabeça do dia (hoje `a7c3e91f4d28`, a da 303) — entra na fila
  de migrations do `ENCAVALAMENTO.md`. No `POST` público, `delivery_id` é opcional e um id que não
  é daquela tag é **ignorado em silêncio** (gravar nulo), nunca 400: resposta diferente viraria
  oráculo. Nada para o dono rodar no Shell do Render nem neste caso.

## 10. Esteira e tamanho

- **Nível 1** porque há endpoint novo (`PATCH`), contrato alterado em dois existentes (`POST` passa a
  acrescentar; `DELETE` ganha 409), tela pública e tela interna no mesmo item — dois apps React e o
  Flask. Sem migration.
- **Comandos**: `/speckit-specify` → `/speckit-clarify` (com as Q1–Q8 respondidas, deve sair quase
  vazio) → `/speckit-plan` → `/speckit-checklist` → `/speckit-tasks` (verify antes do núcleo) →
  `/speckit-analyze` → `/speckit-implement` → `/speckit-converge` → portões → docs → merge quando o
  dono pedir. Antes do specify: a recontagem de produção da seção 3.
- **Estimativa de tarefas**: verify e fixtures 2; backend 6 (constante, `add_delivery`,
  `update_delivery`, `remove_delivery`/409, `PATCH`, serializações + `link_path`); app interno 7
  (tipos/hooks, tabela, diálogo, card, painel, `?recados=`, ícone do sino); público 4 (tipos, cena
  `lista`, menu/vídeo escolhido, caminhos de volta); docs 4; conferência de tela 2 — **~25 tarefas**,
  metade da 302 (51 tarefas em `specs/302-portal-detalhes-do-evento/tasks.md`, T001–T051).
- **Migrations**: nenhuma. **Scripts no Shell do Render**: nenhum.
- **Deploy**: um push só, à noite, em lote com o que estiver pronto da onda 4 ou sozinho — não toca
  a calculadora nem a agenda, então a janela de 502 do Render é o único custo. Depois do deploy:
  sondar `GET /api/3d/nfc` com sessão (JSON com `video_deliveries`) e abrir uma luminária real no
  celular (lista ou vídeo direto, conforme a Q1) — sem tocar `access_count` de ninguém, usar a
  própria tag de teste da equipe.

*[completude, 02/10]* O que a conta acima não trazia:

- **A estimativa de ~25 não bate com o desenho depois desta crítica.** Ela vale para todas as
  respostas recomendadas e não contava: a adaptação do `verify_297.py` (1); os dez cenários novos
  (o verify passa de 2 para 4 tarefas); a segunda conferência do teto sob trava e o título
  validado no `POST` (1); o campo `acrescentar` e a recusa da aba velha (1, se a premissa ficar);
  `selectinload` e as docstrings (1); as bordas da tela do ERP (1) e as armadilhas da máquina de
  cenas (1); a recontagem de produção antes do specify (1) e a conferência depois do deploy (1) —
  **~35 tarefas** antes das respostas; com as duas recomendadas que custam (Q4 = B, Q7 = C),
  **~38**. Continua M.
- **Quanto cada resposta fora do recomendado acrescenta**: Q2 = D, +1 (lista rolável, sem teto no
  servidor); Q3 = B, +3 (botão do menu, cena própria do formulário, menu genérico); Q4 = B ou C,
  +2 (validação nos dois lados e cenário — a B é a recomendada e **não** estava nas 25); Q5 = B,
  +6 (migration, envio público, serialização, "respondendo a" no ERP, dois cenários — e o item
  deixa de ser "sem migration"); Q6 = B, +2; Q7 = B ou C, +1. Pior caso perto de 50, o tamanho da
  302 (51); só Q5 = B junto com Q3 = B tira o item da faixa M. *[06/10, segunda rodada]* Q8 = A
  (recomendada), 0 (o cenário 23 cabe na tarefa do verify); Q8 = B, +2 (a condição na leitura da
  página e no envio do recado, e o cenário invertido); Q8 = C, +3 (mais a tela de "evento
  cancelado" na página pública). Continua M em qualquer delas.
- **Clarify**: são sete perguntas (Q1–Q7), não seis; a Q7 ainda não está no
  `docs/backlog/DUVIDAS.md`. *[06/10, segunda rodada: oito, com a Q8.]*
- **Deploy, dois passos a mais**: antes do push, a fila de conversão vazia (nenhuma entrega
  `pendente`/`processando` — seção 9); depois, pedir aos 4 usuários do módulo que recarreguem
  `/3d/tags` e, no dia seguinte, contar por leitura as tags com mais de um vídeo — se a premissa
  do campo `acrescentar` não for adotada, é assim que se acha o "Substituir" de aba velha.

## 11. Conferência

### Conferência de código — 01/10/2026

Refutador de código, base `main` em `f6ad283`, espelho `manto_local` só leitura. Método: cada
`arquivo:linha` reaberto nesta base; cada comportamento afirmado lido na função (não na docstring);
cada SQL da seção 3 rodado de novo pelo atalho. Bloco gravado por partes — o que está aqui foi
conferido mesmo que a rodada seja cortada.

**Parcial gravado (seções 1–3):** todas as citações `arquivo:linha` das seções 1 e 2 reabertas em
`f6ad283` — modelo (2455-2541, 2471-2474, 2493/2496/2499/2500, 2544-2583, 2577), `nfc_ops.py`
(56, 186-199, 212-245, 341-389, 456-562, 503-509, 544-545, 559, 580-594, 653-685, 1058-1071),
`app/__init__.py:369-431`, `constants.py:92-93/106-116`, `nfc_write.py` (79-107, 82-85, 110-125,
128-156, 218-228), `nfc_read.py` (157-178, 194-214), `impressoes3d_read.py:21`, as sete telas React
e os dois `lib/nfc.ts`, `App.tsx:65`, `server.js:632`, `docs/01:353-355/1096`, spec 297 (SC-005,
SC-006, SC-008, "Fora de escopo" 368/370, dono em 09/09 na 402), `tasks.md:314`, `docs/05:457-459`,
migration `e08e454c4780` (`title`/`is_active`/`sort_order` desde a 261). Os oito SQL da seção 3
reproduzem ao número. Refutados até aqui: o escopo do commit `8258346` nesses caminhos; as linhas de
`docs/02`; `nfc_recados_ops.py:72` (é 69); "inclusive a tag de cliente direta" na Q5 (as três são de
estoque).

**Seções 4–10:** molde do 409 (`reprocessar_delivery`, `nfc_ops.py:907-910`, e `nfc_write.py:155`),
`audit("edit", "NfcTag", …)`, `MessageSquareHeart` em `RecadosDaTag.tsx:3`, as seis funções
"reusar sem tocar" existem com esses nomes, molde do `?aba=` com `replace`
(`Tags3DPage.tsx:141-144`), `docs/00` §6 itens 20 e 21, trim do título (`nfc_ops.py:550`),
`MEDIA_PATTERNS` casa `.../entregas/<id>`; âncoras do `verify_297.py` (103, 112, 156) e os cenários
11 e 18 (docstring 18 e 25); SC-005; `marcar_lidos` marca todos os não lidos da tag
(`nfc_recados_ops.py:87-97`); `POST /api/nfc/<code>/recados` responde 201 para qualquer código
(`nfc_write.py:254-256`); `KIND_EVENTO_SUMIU_GOOGLE` nos dois catálogos; `_suppress_*` em
`app/config.py:100/121/145`; dívida 36 cita `video_ops.py`; 1b tem migration; `app/cli.py`
(`nfc-reprocessar`, linhas 40-45) itera entregas por linha e `impressoes3d_ops.py:354` só cria
tags — nada neles assume "uma por tag".

**Fechamento.** Afirmações conferidas: **127** (cabeçalho 3, seção 1 6, seção 2 71, seção 3 18,
seção 4 9, seção 6 5, seção 7 6, seção 8 3, seção 9 5, seção 10 1).

Refutadas e corrigidas no lugar (7):
1. "o commit `8258346` tocou apenas `notificacoes_ops.py`" → tocou também `app/models.py` (+52,
   em `CalendarEvent`) e `NotificacaoItem.tsx` (+34/−7) — seção 2.
2. `docs/02:1083-1085` (menu) → `:1078-1079`; `:1087` para o menu genérico.
3. `docs/02:1017-1019` (selo de recados no card) → `:1012-1013`.
4. `nfc_recados_ops.py:72` → `:69` (`client_id=tag.client_id`), nas seções 3 e 8.
5. Q5: "3 tags sem vídeo já abertas, inclusive a de cliente direta" → as três são de ESTOQUE (ids
   21, 22, 23); a única de cliente direta (id 11) tem `access_count = 0`. Corrigido na Q5 e no
   comentário do SQL.
6. "~25 tarefas, na faixa da 302" → a 302 teve 51 tarefas (T001–T051); é metade.
7. Faixas que engoliam o cabeçalho da seção seguinte: `nfc_ops.py:456-565` → `456-562`;
   `notificacoes_ops.py:279-301` → `279-300`; `NFC_DELIVERY_KINDS` é `frozenset`.

Não conferidas (marcadas no próprio bullet):
- **~28 MB por vídeo** (entregue + mestre): o tamanho do mestre não está no banco; só `du` por SSH.
- **Disco do Render 9,8 GB / 1,7 em uso**: produção, fora do alcance desta rodada.
- **Drive 6,5 de 15 GB**: é o número do comentário em `app/models.py:2518-2519`, não remedido.
- **~4 min de conversão**: só o log do worker em produção diz; o código promete "poucos minutos".
- **Itens 3a–6b do backlog não tocam estes arquivos / migrations de 4b e 6a/6b**: só 1b, 1c, 1d e
  2a têm arquivo em `docs/backlog/`.

O que faltava e foi acrescentado:
- **Seção 6**: o cenário 13 do `verify_297.py` (segundo envio recusado com a fila ocupada) passa a
  ser aceito — é o verify existente que esta feature quebra; `verify_261`/`verify_265` em
  `scripts/db/` afirmam a substituição (história, não portão).
- **Seção 4**: o `{tag}` das rotas de escrita sai com `messages_count`/`messages_unread` = 0
  (`_serialize_admin_tag` sem `contagens`); o hook do `PATCH` invalida a lista, não grava a
  resposta no cache.
- **Seção 8**: o `POST` de hoje não valida o tamanho do título (`String(200)`, só trim) — o `400
  fields.title` do `PATCH` entra também no `POST`.
- **Seção 9**: exclusão, cancelamento e sumiço de evento não chegam à tag (`event_id` com
  `SET NULL`; `_clear_event_side_tables`, `cancel_ops.py` e `sumico_ops.py` não citam `nfc`); a
  cascata de entregas e recados é só da tag; `sync_event_gift_tags` é o único laço com a agenda.
- **Q5**: `aceita_recado` já viaja `True` no payload vazio (`nfc_read.py:48`) — a Opção B não cria
  diferença entre payloads.
- **Seção 2**: `DESTINATARIOS_POR_KIND` (linha 68) como fonte do "avisa ARTISTA_3D/SUPERADMIN".

### Revisão de negócio e das dúvidas — 01/10/2026

Revisor de negócio, base `main` em `f6ad283`. Método: cada Q da seção 7 conferida contra D1–D36
(`docs/specs/PLANO_BACKLOG_SETEMBRO.md`), contra a lista do que o dono já contrariou e as respostas de
30/09, contra o código (`nfc_write.py:230-256`, `nfc_recados_ops.py:40-97`) e contra a spec 297
(palavras do dono em 09/09, "Fora de escopo", decisões 4 e 6); seções 4 e 8 varridas atrás de regra
de negócio escrita como premissa. Gravado por partes (seção 7 primeiro, depois este bloco, depois
as seções 1, 3, 4, 8, 9 e 10 e o cabeçalho).

**Decisões.** D6 respeitada: menu "Recados especiais" com a lista e título por vídeo; é a única
decisão que governa o item. Nada aqui toca D1–D5 nem D7–D36 (dinheiro, cancelamento, sync, portal,
coordenador, acessórios, dias adicionais) nem as respostas de 30/09. As três premissas do PLANO
para a D6 (teto 3, recado da luminária, só Artista 3D e Superadmin leem) continuam como o PLANO as
deixou — "o dono pode corrigir no clarify": duas viram pergunta (Q2, Q5), a terceira fica premissa
(seção 8). A decisão de 09/09 (spec 297) de que o recado é "associada a cliente e também associada
ao link" não é reaberta: a Q5 recomenda mantê-la e só existe porque a 297 tinha uma "mensagem
especial" e agora há até três.

**Conflitos com decisões corrigidos (2):**
1. Q1, opção C ("Sem lista: o botão abre o primeiro vídeo e 'Próximo recado' passa ao seguinte")
   oferecia ao dono abrir mão da lista que a D6 pede. Removida; no lugar, a opção C decide só o
   texto do botão com um vídeo ("Recados especiais" abrindo o vídeo direto) — o que a opção A
   deixava implícito ao dizer "a cliente não percebe diferença" ficou explícito nas três opções.
2. Q4 não citava a D6 ("cada um com o seu título"): a opção A (título sempre opcional) afrouxa a
   letra da decisão; o "Por que importa" agora diz isso, para o dono decidir sabendo.

**Removidas (1):** a opção C da Q1 (acima). Nenhuma pergunta inteira saiu: nenhuma das cinco é
respondida pelo código ou pelo espelho, e nenhuma está decidida em D1–D36.

**Acrescentada (1):** Q5 — recado ligado só à luminária (como hoje) ou também ao vídeo em que a
cliente escreveu. Estava na seção 8 como "O recado continua da luminária (premissa do PLANO)" e em
"O que NÃO fazer" da seção 4 como já decidido — regra de negócio escrita como premissa (lição da
303). Recomendado A (sem migration); a B muda o cabeçalho ("Migration não") e o contrato público.

**Viradas premissa (seção 8, 4 bullets novos):** "Substituir" sai do diálogo (trocar o arquivo =
remover + enviar outro — o desenho da seção 4 já não tinha o botão, mas não dizia); a cliente só vê
vídeo pronto (regra da 297, dita para a Q1); quem lê e quem é avisado dos recados não muda
(Artista 3D e Superadmin — premissa do PLANO e RBAC da 297); a Opção B da Q3 não cria oráculo de
códigos (detalhe técnico que estava dentro da Q3, com `arquivo:linha`, e saiu da seção 7).

**Linguagem e formato:** jargão tirado da seção 7 — "SC-005 da 297", "SC-006", `NfcPage.tsx:540`,
`nfc_write.py:236-256`, `aceita_recado`/`nfc_read.py:48`, `constants.py:111-112` viraram frase do
dono ou foram para a seção 8. Toda Q termina em "?", se entende sozinha, tem "Por que importa",
"Recomendado" com motivo, opções exclusivas e "Resposta do dono". A Q2 (teto) ganhou o custo que a
cliente paga (tamanho da lista no celular), não só o do disco.

**Ordem e numeração:** Q1 (vídeo direto ou lista), Q2 (teto), Q3 (onde a cliente escreve), Q4
(título obrigatório), Q5 (recado por vídeo), Q6 (vocabulário do ERP). Mapa antigo → novo no topo
da seção 7; referências das seções 1, 3, 4, 9 e 10 e o cabeçalho ("Migration não; vira sim só se
a Q5 for B") atualizados; o bloco de conferência de código acima mantém a numeração antiga (o
"Q5" dele é a Q3 daqui).

**Perguntas que faltavam e NÃO entraram, com o porquê:** quem envia e edita vídeos (Artista 3D e
Superadmin, como hoje — ninguém pediu Comercial); o que acontece com os 19 vídeos e as 3 entregas
sem título (ficam como item único; a Q4-C diz que ficam como estão); dinheiro e relatórios (nada
muda — os KPIs da aba Vídeos são contagem interna); avisar a cliente de vídeo novo (e-mail está
fora de escopo desde 09/09, spec 297); "ocultar sem apagar" (fica em "O que NÃO fazer": remover já
resolve e o mestre torna o reenvio barato — se o dono quiser, é uma linha no clarify).

**Não conferido:** nada deste bloco depende de produção; os números citados são os da seção 3.

### Conferência de código — 01/10/2026 (segunda passada, depois da revisão de negócio)

Refutador de código, de novo, base `main` em `f6ad283` (conferido: `git log --oneline -1`), espelho
`manto_local` só leitura. Por que existe: a primeira passada (bloco acima) foi escrita ANTES da
revisão de negócio, que renumerou as dúvidas, criou a Q5 e pôs quatro premissas novas na seção 8
com `arquivo:linha`; e, quando ela rodou, só 1b, 1c, 1d e 2a tinham arquivo em `docs/backlog/` —
hoje os doze têm. Método igual: cada `arquivo:linha` reaberto, comportamento lido na função, SQL
rodado de novo. Gravado por partes.

### Crítica de completude — 02/10/2026

Crítico de completude, base `main` em `f6ad283` (`git log --oneline -1`), espelho `manto_local` só
leitura. Pergunta única: o que falta para este plano virar spec sem surpresa. Nada do que existia
foi reescrito; cada acréscimo está marcado *[completude, 02/10]* na seção em que entrou. Gravado
por partes — a lista abaixo cresce a cada acréscimo.

**Lacunas preenchidas:**
1. **Seção 4, "Corridas e bordas"** (concorrência, erro, vazio): teto conferido duas vezes, a
   segunda com a linha da tag travada e só depois de o arquivo estar no disco (`resolve_code`
   escreve `access_count` na mesma linha); `PATCH` de posição sob a mesma trava e aceito com a
   entrega em fila; `DELETE` relê o estado com a entrega travada e não renumera; corpo inválido do
   `PATCH`; tag desativada; tag vazia ou só com falhas; reassociar a tag não limpa vídeo nem recado.
2. **Seção 4, "Quem vê, quem edita, e o que deve falhar"** (Princípio XIII): matriz por papel
   (Superadmin e Artista 3D; os outros sete papéis em 403; talento sem acesso — o portal não lê
   NFC; público só com as três rotas de sempre) e a lista de recusas esperadas de `POST`, `PATCH`,
   `DELETE` e `GET`. A rota React `/3d/tags` não tem guarda (`App.tsx:112`) — registrado, não muda.
3. **Seção 4, frontend interno**: `?recados=<id>` lido a cada mudança de URL (sino clicado com a
   página já aberta), id inválido, lista carregando; diálogo sem vídeo; erro do `PATCH` na linha;
   tela aberta em duas máquinas (hook invalida a lista também no erro); fila comprida ("na fila" ×
   "convertendo").
4. **Seção 4, público**: cinco armadilhas da máquina de cenas — `recado.enviado` é da página e
   jogaria o vídeo 2 no agradecimento do vídeo 1 (`NfcPage.tsx:349-350`), `videoFalhou` único,
   rascunho único, lista sem `<video>` (dados móveis e limite de 120/min), vídeo que some no meio
   da visita — mais o "voltar" do celular (sem histórico, não muda) e o que o Princípio X pede da
   lista (título de 200 caracteres em duas linhas, alvo de 48 px, 320–430 px, vídeo deitado depois
   de vídeo em pé).
5. **Seção 4, Docs**: textos que passam a mentir e não estavam listados — `docs/02:986-996` (o
   diálogo com "Substituir") e `:965`; três linhas no `docs/05` em vez de uma (inclui a dívida 35,
   retenção dos recados); sete docstrings/comentários de "um vídeo por tag" em `nfc_read.py`,
   `nfc_ops.py`, `NfcPage.tsx` e `lib/nfc.ts`. Conferido que `docs/04` e `docs/01` §4.3 não mudam e
   que **não há gêmeo Jinja** (sem `routes.py` em `app/impressoes3d/`, sem template com NFC).
6. **Seção 5**: arquivos que faltavam — `app/api/nfc_read.py` (docstrings), `list_tags`,
   `verify_297.py` (adaptado no mesmo commit que tira a substituição), `RecadosDaTag.tsx` (se
   Q6 = A ou B).
7. **Seção 6**: dez cenários novos (13–22) — título longo, `PATCH` inválido, entrega de outra tag,
   RBAC do `POST` e de mais dois papéis, teto com falha, a corrida do teto simulada sem threads,
   `PATCH` em fila, tag desativada, buraco na ordem, avisos antigos do sino; a lista dos que devem
   falhar; a nota de que o Princípio XIV não tem escrita externa a travar aqui; quatro passos a
   mais no passeio de tela.
8. **Seção 6, o `verify_297.py` quebra em mais do que o cenário 13** — a afirmação "os outros 18
   continuam válidos" foi refutada lendo o arquivo: ele reenvia para a mesma tag em cinco funções
   (`:304`, `:352`, `:512`, `:623`, `:652`) contando com a substituição; a primeira quebra é o
   `cen_05` (`:375`, `len(deliveries) == 1`), depois o teto no quarto envio. Entrou a adaptação
   (ajudante "remover e enviar"), o `verify_297.py` inteiro como portão, e o aviso de que as
   funções 12 e 13 estão trocadas em relação à docstring. O texto original não foi apagado; a
   nota está logo abaixo dele.
9. **Seção 7, Q7 (pergunta nova, de negócio)**: na página da cliente, o que ela escreve já se
   chama "recado" (`NfcPage.tsx:549`, `:604`, `:634`, `:650`) e passaria a conviver com o menu
   "Recados especiais" na mesma tela; "mensagem" esbarra em "Ver a mensagem especial" se a Q1 = A.
   A Q6 só cobria ERP e sino. Recomendado C ("resposta"). **Falta levar a Q7 ao
   `docs/backlog/DUVIDAS.md`** — este papel só edita este arquivo.
10. **Seção 8, cinco premissas**: (a) aba velha depois do deploy — "Substituir" do bundle antigo
    passaria a acrescentar, com a saída proposta (campo `acrescentar`; sem ele e com vídeo na tag,
    400 pedindo para recarregar) e a alternativa barata; (b) `selectinload` das entregas em
    `list_tags` (35 consultas por listagem, a cada 3 s de polling, na CPU que converte); (c) o pico
    de disco é o arquivo cru em `entrada/` (até 250 MB por pendente, 7,5 GB para dez luminárias com
    três vídeos), não os ~28 MB do entregue, e o backup das 02:00 leva o cru junto; (d) nenhuma
    variável de ambiente nem flag; (e) as classes de cenário da agenda (cancelado, sumido da 303,
    grupo, vindo do Google, passado, pagamento) não se aplicam — com a contagem do espelho: 19
    tags com evento, 19 passados, 19 do Google, 0 cancelado, 0 sumido, 0 de grupo.
11. **Seção 9**: a 1c toca `nfc_ops.py` (`update_tag`, `serialize_tag`), `lib/nfc.ts`,
    `AssociarDialog.tsx` e a mesma tabela de `/3d/tags` — o "nenhum outro item toca" era de antes
    das premissas de 02/10 da 1c; três casos de deploy cruzado que faltavam (aba velha que
    escreve, link novo do sino em bundle antigo, página pública nas duas ordens); deploy no meio
    de uma conversão (fila parada por 30 minutos); e a migration da Q5 = B descrita por inteiro
    (nome provisório, `ON DELETE SET NULL` e não `CASCADE`, sem backfill, reversível, cabeça
    `a7c3e91f4d28`, id de outra tag ignorado em silêncio no envio público).
12. **Seção 10**: a estimativa não batia — ~35 tarefas antes das respostas e ~38 com as
    recomendadas (a Q4 = B recomendada não estava nas 25), tabela de quanto cada resposta fora do
    recomendado acrescenta (pior caso ~50), sete perguntas no clarify, e dois passos de deploy
    (fila vazia antes; recarregar e contar depois).

**Passei e não havia o que acrescentar:** caminho de exclusão (não há tabela nova; `event_id` é
`SET NULL`, entregas e recados caem só com a tag, que não se apaga — a seção 9 já dizia, e
`_clear_event_side_tables` e `sumico_ops.py` seguem sem citar NFC); e-mail e Google (nenhuma
escrita externa); gêmeo Jinja (não existe neste domínio); pagamento programado e recorrente (o
domínio não lê dinheiro); mobile do ERP (o Princípio X cobre superfície pública e portal; `/3d/tags`
é tela interna de mesa).

**Contagens novas (espelho, 02/10, só leitura):** tags com evento por situação do evento — 19 com
evento, 19 no passado, 19 com `google_event_id`, 0 com `cancelled_at`, 0 com
`google_missing_since`, 0 com `group_leader_id`/`parent_event_id`, 0 com `deletion_requested_at`;
usuários ativos com acesso ao módulo — 1 `ARTISTA_3D`, 3 `SUPERADMIN`; cabeça do Alembic —
`a7c3e91f4d28`.

**Não conferido:** tempo real de conversão por vídeo e ocupação do disco em produção (os dois
sustentam "fila comprida" e "pico de disco" e só o Render diz); se o bundle antigo mostra de fato
a mensagem do 400 proposto para a aba velha (lido no código — `VideoDialog.tsx:93` —, não aberto
em tela). O bloco "segunda passada" logo acima ficou cortado no primeiro parágrafo; não foi
retomado por este papel.

**O que ainda impede o specify, na ordem:** (1) o dono responder Q1–Q7; (2) a recontagem de
produção da seção 3, com o `du` de `instance/nfc_media/` separando `entrada/`; (3) o plan decidir
entre o campo `acrescentar` e o aviso para recarregar; (4) levar a Q7 ao `DUVIDAS.md` e a
estimativa nova (~38) ao `ENCAVALAMENTO.md`, que ainda diz "M (~25)".

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

Base `main` em `f6ad283`, código por `git show HEAD:` e nada rodado. Lidos: este plano inteiro; o
bloco "Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`); a seção 7
da 1c (Q2 e Q4). Nenhuma dúvida deste plano foi respondida (as sete "Resposta do dono" seguem em
branco). Este plano não tinha bloco da primeira rodada; das respostas daquela vez, nenhuma passa
por aqui.

**1c-Q2 = B** ("B, porém um evento cancelado não deve ficar aparecendo no sistema poluindo as
escolhas; isso é mais quando já tiver coisas associadas a um evento que é cancelado"): o cancelado
sai da Fila 3D e das pendências de presente; "Vincular presente 3D" e tag nova num cancelado são
recusados. Nada disso é tela deste item. **A luminária de um evento cancelado continua funcionando
na página pública?** Sim — conferido no código, não decidido aqui: `resolve_code`
(`app/impressoes3d/nfc_ops.py:212-242`) só olha se a tag existe e está ativa, e o payload não leva
nada do evento; o cancelamento não toca a tag. É também a leitura da resposta (o que já estava
ligado quando o evento foi cancelado fica). Desligar uma luminária é o "desativar" da tag, que já
existe. Aplicado em: cabeçalho, resumo, seção 8 (o bullet das classes de cenário), cenário 23
novo no verify, seção 9 (bullet da 1c).

**1c-Q4** (o cancelado não aparece nas telas): só pesa em como `/3d/tags` mostra a tag ligada a um
cancelado — o selo era premissa da 1c e continua sendo dela (seção 9).

**Sem efeito aqui, conferidas:** 1b-Q5 e Q7 a Q11, 1c-Q1 e 1c-Q5, 1d-Q2, 3a-Q4, 3b-Q1 e 3b-Q4 —
nenhuma passa por tag, vídeo ou recado da luminária.

**Perguntas reescritas:** nenhuma. **Perguntas novas:** nenhuma — manter a página da luminária
viva no cancelado é o comportamento de hoje e a leitura da 1c-Q2; se o dono quiser que o
cancelamento desative a luminária sozinho, é pedido novo.

**Tamanho:** M, ~38 tarefas, sem mudança (o cenário 23 cabe na tarefa do verify).

**Contagem:** 1 resposta com efeito (1c-Q2) e 1 com nota (1c-Q4); 0 perguntas reescritas ou
novas; 1 premissa ampliada; 1 cenário novo (23); 0 linhas "Resposta do dono" ou "Leitura" tocadas.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor de fidelidade, base `main` em `f6ad283` (`git log --oneline -1`), código por `git show
HEAD:`, espelho só leitura. Lidos: este plano inteiro; as respostas das duas rodadas; na 1c, a Q2,
a Q4, a Q5 e a Q7 (com as "Leitura") e as premissas 20, 21, 28 e 29 e as notas de encavalamento
com a 5a (o bullet "5a (luminária)" e o parágrafo "5a — Luminária" da 1c; sem linha, porque a 1c
está sendo editada em paralelo). Nenhuma dúvida deste plano tem resposta; as respostas que
passam por aqui são as da 1c.

**Infidelidades corrigidas (2):**
1. **A luminária de evento cancelado foi apresentada como leitura da 1c-Q2.** A seção 8 dizia "a
   resposta da 1c-Q2 vai no mesmo sentido" e usava "isso é mais quando já tiver coisas associadas
   a um evento que é cancelado" como apoio para a página continuar no ar. A frase diz de que trata a
   pergunta (a Leitura: "o que esta pergunta trata é o que já estava ligado"); a B fala das filas
   do 3D e das listas de escolha, não da página pública. E a resposta mais parecida, a do link de
   avaliação (1c-Q5 = B: o link antigo diz à cliente que o evento foi cancelado e não aceita nota),
   vai no sentido oposto. Como é "o que acontece com o que já existe", virou a **Q8** (recomendada
   A, como hoje), e o comportamento de hoje ficou escrito como fato do código, não como decisão:
   resumo do topo, seção 4 ("Reusar sem tocar" condicionado à Q8 = A), seção 5 (arquivos só com
   B/C), seção 6 (cenário 23 vale para a Q8 = A, com o inverso de B e C), seção 8 (o bullet da
   segunda rodada reescrito e a nota no bullet das classes de cenário), seção 9 (o "cancelar não
   mexe em nada daqui" e o bullet da 1c) e seção 10 (custo da Q8, oito perguntas).
2. **A 1c-Q4 citada com palavras que não são dela e com efeito que a 1c não tirou.** As seções 8
   e 9 atribuíam à 1c-Q4 a frase "o cancelado não deve ficar aparecendo" (é da 1c-Q2) e diziam que
   ela "pode trocar o selo de `/3d/tags` por outro jeito"; a 1c manteve o selo ao lado do evento da
   tag (premissa 20, agora pela 28 — o cancelado só aparece como "evento de" uma coisa viva). Agora
   cita a frase da 1c-Q4 e diz o que a 1c decidiu, como premissa dela.

**Restos de texto velho corrigidos (4):**
1. Seção 9: "a 1c mexe em `AssociarDialog.tsx`" — saiu da 1c na segunda rodada (o cancelado some
   da busca de eventos no servidor; o diálogo não muda). Riscado, com a nota.
2. Cabeçalho e seção 9: a 1c-Q2 resumida sem a regra geral ("nenhuma lista de escolha"), que é a
   parte que toca `/3d/tags` (o seletor de evento do "Associar"); e "tag NFC nova recusada" como se
   fosse da B — a recusa do vínculo novo de tag estava em todas as opções da 1c-Q2. Reescrito.
3. Seção 9: o encontro com a 1c era dito "só de merge, em `serialize_tag`"; com o selo mantido, ele
   é também na tela que esta feature redesenha — o título do grupo de cards da aba Vídeos
   (`NfcVideosPanel.tsx:137`) e a coluna "Evento / cliente" da lista "Sem vídeo" (`:275`), onde o
   evento da tag aparece além da coluna Evento. Quem subir depois mantém o selo (seções 8 e 9).
4. Seção 10: "com as Q1–Q6 respondidas" (a Q7 existia desde 02/10) → Q1–Q8.

**Perguntas ajustadas:** **Q8 nova** (no fim da seção 7, marcada como nascida da segunda rodada,
com por que importa, recomendado A e três opções). Nenhuma outra nova; nenhuma removida; Q1–Q7 com
o mesmo número e o mesmo texto; nenhuma tinha base mudada pelas respostas (nenhuma passa pelo
cancelamento). Falta levar a Q8 ao `docs/backlog/DUVIDAS.md` (`gerar_duvidas.py`) — este papel só
edita este arquivo.

**Conferido sem achado:** `resolve_code` (`nfc_ops.py:212-242`) e `registrar_recado`
(`nfc_recados_ops.py:30`, `:62`) decidem só pela tag; `app/calendar/cancel_ops.py` não cita
`nfc`; espelho: 0 eventos cancelados, 0 tags ligadas a cancelado, 19 tags com evento. As demais
respostas (1b-Q5, Q7 a Q11; 1c-Q1, Q5 fora do paralelo acima; 1d-Q2; 3a-Q4; 3b-Q1, Q4) não passam
por tag, vídeo ou recado. Tamanho: M, ~38 tarefas com as recomendadas (Q8 = A não acrescenta).
Nenhuma linha "Resposta do dono" ou "Leitura" existe ou foi tocada neste plano.

**Fiel depois das correções:** sim.

### Respostas do dono aplicadas — 13/10/2026 (terceira rodada)

_Só este arquivo foi editado, com Edit; código só leitura
(`frontend/apps/internal/src/components/EventDetail/Presente3DSection.tsx`, aberto nesta base).
Nenhuma dúvida daqui foi respondida; as oito "Resposta do dono" seguem em branco. Marcas no
corpo: "(13/10)"._

**Nada muda no desenho.** Conferido:

- **1c-Q7 = A, com os dados de venda editáveis** (a tela do evento cancelado só consulta): a
  luminária não é tela do evento — tag, vídeos e recados se editam em `/3d/tags`, e a cliente abre
  a página pública, que lê só a tag. Nenhuma escrita deste item passa pela trava da 1c. A única
  coisa de 3D na tela do evento é o painel "Presentes 3D" (status e remover, Artista 3D e
  Superadmin), que no cancelado fica só de leitura pela regra da 1c — não é peça deste item.
  Registrado na seção 9.
- **A Q8 continua aberta** (a página da luminária de show cancelado continua funcionando?): a
  1c-Q7 fala da tela do evento, não da página pública. A Q8 ganhou uma frase no "Por que importa"
  dizendo isso, para o dono não ler a 1c-Q7 como resposta; opções, recomendação (A) e numeração
  iguais. O cenário 23 segue "com a Q8 = A".
- **1c-Q6 = A** (sem "Mostrar cancelados"): sem efeito — o selo "Cancelado" ao lado do evento da
  tag em `/3d/tags` é da 1c (premissas 20 e 28 de lá) e segue.
- **2a-Q1 a Q6, 1b-Q12 e Q13, 3b-Q2, Q3, Q7 e Q8**: não passam por tag, vídeo nem recado.

**Perguntas**: nenhuma nova; a Q8 ganhou uma frase de contexto (13/10), sem mudar opções.
**Tamanho**: igual, M, ~38 tarefas. **Não conferido**: nada rodado.

### Conferência das respostas de 13/10/2026 (terceira rodada)

_Revisor de fidelidade; só este arquivo, com Edit; nenhuma linha "Resposta do dono"/"Leitura"
tocada; numeração das dúvidas intacta (Q1–Q8, abertas)._

- **Q8 continua aberta — fiel.** A 1c-Q7 decide a tela do evento; a página pública da luminária
  não é essa tela, e o plano não tirou dela resposta para a Q8: cabeçalho, resumo, seção 4
  ("Reusar sem tocar" condicionado), cenário 23 ("com a Q8 = A") e seção 10 seguem tratando a Q8
  como aberta, com a A só como recomendada. A frase de 13/10 no "Por que importa" é fato, não
  opção.
- **Infidelidade corrigida (seção 9, 1c)**: o plano dizia que o painel "Presentes 3D" (status e
  remover) fica "só de leitura" no cancelado pela 1c. A opção A que o dono escolheu na 1c-Q7 deixa
  livres, pelo nome, "soltar tag NFC ou presente"; o plano 1c põe soltar presente e tag na tabela
  "Fica livre". Agora: o status trava, remover/soltar continua livre.
- **1c-Q6 = A** e as outras de 13/10 — sem efeito aqui, conferido.

**Resumo**: 1 infidelidade (o "remover" do presente dado como travado); nenhum resto; nenhuma
pergunta ajustada. Fiel: sim, depois da correção.
