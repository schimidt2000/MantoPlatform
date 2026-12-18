# Pesquisa — Feature 389 (fotos da festa na luminária)

## R1. Como a plataforma lê a pasta do Drive

- **Decisão**: conta de serviço que já existe (`GOOGLE_SHEETS_CREDENTIALS` / `instance/credentials/sheets_service_account.json`),
  pela mesma função `_drive_service` de `app/backup_drive.py`, ganhando um parâmetro de escopos para pedir só
  `drive.readonly`. Duas chamadas: `files.get(fileId=<pasta>)` (a pasta existe, é pasta e a conta consegue ler)
  e `files.list(q="'<pasta>' in parents and trashed = false and mimeType contains 'image/'", orderBy="name_natural")`
  com `id, name, mimeType, size, imageMediaMetadata(width,height)`, paginado até 500 fotos.
- **Por quê**: nenhuma credencial nova, nenhuma env nova (Princípio XIV), e a conta de serviço lê tanto pasta
  "qualquer pessoa com o link" quanto pasta compartilhada com ela.
- **Alternativas**: chave de API do Google sem conta de serviço (env nova, só pasta pública); OAuth do usuário do
  ERP (o token do Google do `manto_local` é do calendário da empresa — misturar escopos é risco).
- **Risco aberto**: se a conta de serviço listar vazio uma pasta só pública por link (comportamento do
  `files.list` para arquivo fora do "corpus" da conta), a mensagem do ERP manda conferir as duas coisas
  (fotos direto na pasta; compartilhamento) e a alternativa é compartilhar a pasta com o e-mail da conta. A
  conferência com pasta real (quickstart §3) é o que decide; o código não muda.

## R2. Por onde a foto chega à cliente

- **Decisão (híbrido)**:
  - **Ver** (miniatura e foto grande) vem direto do Google para o navegador:
    `https://drive.google.com/thumbnail?id=<id>&sz=w<largura>` (480 na grade, 1600 aberta). Nada passa pelo
    servidor. Exige a pasta pública por link — por isso o ERP confere isso ao salvar (R4).
  - **Baixar** passa pelo servidor **em fluxo**, sem gravar: `GET /api/nfc/<code>/fotos/<id>` abre
    `https://www.googleapis.com/drive/v3/files/<id>?alt=media` com a conta de serviço (`AuthorizedSession`,
    `stream=True`) e repassa em pedaços de 64 KB, com `Content-Disposition: attachment`.
- **Por quê**: baixar sem sair da página e saber quais falharam exige `fetch` do arquivo; o Google não manda
  CORS no download, então o `fetch` direto morre no navegador, e o atributo `download` é ignorado em outro
  domínio (o celular abriria a tela do Google — o que o dono proibiu). Mesmo domínio resolve as duas coisas.
  Ver pelo Google direto mantém a banda do servidor só no que a cliente escolheu baixar.
- **Custo**: 40 fotos × 4 MB = 160 MB por cliente que baixa tudo; dezenas de luminárias por mês = poucos GB,
  dentro da franquia de saída do Render. O gunicorn roda `gthread` 3 × 12 (`render.yaml`): um download de
  alguns segundos ocupa uma thread, não um worker. Teto por arquivo: 60 MB (`NFC_FOTO_MAX_BYTES`).
- **Segurança**: o servidor só repassa um `id` que está na lista da pasta DAQUELA tag (lista em cache, R5).
  Sem isso, a rota viraria um proxy de qualquer arquivo que a conta de serviço lê (backup do banco inclusive).
- **Alternativas**: tudo pelo servidor (banda e threads gastas até em miniatura); tudo direto do Google
  (download sai da página e não há como contar falhas); copiar as fotos para o disco (o que o dono não quer).

## R3. Baixar várias no celular

- **Decisão**: `fetch` de cada foto escolhida (mesmo domínio), uma por vez, com andamento e "Parar".
  - **iPhone/iPad**: junta os arquivos e, quando prontos, mostra "Salvar N fotos no celular"; o toque abre a
    folha de compartilhar (`navigator.share({ files })`), onde "Salvar N imagens" põe tudo na galeria de
    fotos. Em lotes de até 20 (memória do Safari). O toque extra é obrigatório: o Safari só abre a folha a
    partir de um gesto recente, e baixar 12 fotos passa do prazo.
  - **Android e computador**: cada arquivo vira `URL.createObjectURL` + `<a download>` clicado por código; o
    arquivo vai para Downloads, que a galeria do Android mostra. O Chrome pode perguntar "permitir vários
    downloads" — a confirmação avisa antes.
  - Falha de um arquivo não para o lote; ao fim, "N não foram baixadas" + "Tentar novamente" só nelas.
- **Por quê**: no iPhone, download vai para o app Arquivos, que a cliente pouco digital não encontra; a folha
  de compartilhar salva onde ela procura (Fotos). No Android, Downloads já aparece na galeria.
- **Alternativas**: .zip (recusado pelo dono); só folha de compartilhar em todo aparelho (no Android a folha
  não tem "salvar na galeria").

## R4. Como o ERP confere a pasta ao salvar

- **Decisão**: `link` → `folder_id` (aceita `/drive/folders/<id>`, `/drive/u/N/folders/<id>`, `open?id=<id>`,
  com `?usp=…`; recusa `/file/d/`, `docs.google.com`, outro domínio) → `files.get` (existe e é pasta) →
  `files.list` (≥ 1 imagem) → **sonda pública**: `GET` anônimo (sem credencial) na miniatura da primeira foto;
  200 com `Content-Type: image/*` = pública; qualquer outra coisa = "não está compartilhada como 'qualquer
  pessoa com o link'". Tudo é leitura; nenhuma escrita no Drive (FR-007), por isso sem trava `_suppress_*`.
- **Alternativa**: ler `permissions` da pasta (a conta de serviço não tem esse direito em pasta alheia).

## R5. Cache da lista

- **Decisão**: dicionário em memória por processo, `folder_id → (expira_em, fotos | erro)`, 10 minutos para
  sucesso e 1 minuto para falha (o Drive fora do ar não vira martelada). Sem tabela, sem Redis. Salvar no ERP
  passa por cima do cache (`forcar=True`). Três workers = até três leituras por pasta a cada 10 minutos.
- **Alternativa**: guardar a lista no banco (vira cópia que envelhece e precisa de rotina de atualização).

## R6. Onde a galeria entra na página pública

- **Decisão**: a resolução pública (`GET /api/nfc/<code>`) ganha `tem_fotos: bool` (tag ativa com entrega
  `fotos` ativa; sem chamar o Drive, para a abertura não ficar mais lenta). Código inexistente e tag desativada
  devolvem `false` — mesmo shape (SC-006). Com `true`, a página busca `GET /api/nfc/<code>/fotos` em segundo
  plano e o botão "Fotos da festa" só aparece se a lista vier com ≥ 1 foto (FR-001, FR-008). A entrega `fotos`
  **não** entra em `deliveries` (o array é de mídia com `media_url`, e a página procura vídeo nele).
- Cena nova `"fotos"` no `NfcPage`, componente novo `frontend/apps/public/src/components/nfc/FotosDaFesta.tsx`
  (o `ProductGallery` do catálogo é outro desenho — palco de produto com vídeo — e não serve).

## R7. Marketing nas tags NFC

- **Decisão**: `has_nfc_access` / `require_nfc_access` em `app/api/nfc_read.py` (Artista 3D, Marketing,
  Superadmin) troca `require_3d_access` nas 14 views de `/api/3d/nfc*`. `GET /api/3d/acervo` (lista de peças)
  passa a aceitar também quem tem acesso às tags, só leitura, porque o "Gerar lote" escolhe a peça nela; o resto
  do acervo e a fila seguem `require_3d_access`. Menu: `Visivel` novo `tagsNfc` em `navigation.tsx` para o item
  "Tags NFC"; Acervo e Fila continuam `artista3d`.
- **Achado fora de escopo**: a aba "Cliente" do "Associar" chama `/api/clientes/search`, que exige Comercial,
  Financeiro ou Superadmin — o Artista 3D já recebe 403 nela hoje, e o Marketing vai receber igual. Não se abre
  dado de cliente a mais papéis de passagem; vira dívida no `docs/05`.
