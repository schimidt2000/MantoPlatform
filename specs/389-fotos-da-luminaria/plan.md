<!-- ADAPTADO PARA A MANTO (2026-09-08) — reaplicar após qualquer atualização do Spec Kit; para este
     arquivo o hash em .specify/integrations/speckit.manifest.json deixa de conferir de propósito. -->
# Plano de implementação: Fotos da festa na luminária (389)

**Branch**: `389-fotos-da-luminaria` | **Data**: 2026-12-16 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/389-fotos-da-luminaria/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3+) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

A tag da luminária ganha uma entrega nova, `kind="fotos"`, na tabela `nfc_tag_deliveries` que já existe: o
link da pasta do Drive vai em `link_url`. Sem migration. Um módulo novo, `app/impressoes3d/fotos_drive_ops.py`,
lê a pasta pela conta de serviço que já existe (só leitura, com cache de 10 minutos em memória) e confere,
ao salvar, que a pasta existe, tem foto e está pública por link. A página pública mostra miniatura e foto
grande direto do Google e baixa cada arquivo por uma rota do próprio servidor que repassa os bytes em fluxo,
sem gravar nada — é o que permite baixar várias sem sair da página e contar as que falharam (research R2/R3).
O Marketing passa a entrar em todo `/api/3d/nfc*`, na tela `/3d/tags` e na leitura da lista de peças.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: Flask, SQLAlchemy; `google-api-python-client` e `google-auth` (já no
`requirements.txt`: `AuthorizedSession` para o fluxo do download); React, TanStack Query, Tailwind, Framer
Motion, `@manto/api-client`, `@manto/ui` (internal)

**Armazenamento**: PostgreSQL (`nfc_tag_deliveries`, linha nova por tag, sem coluna nova). Nenhum arquivo
gravado em disco. Lista de fotos em memória por processo (10 min; falha 1 min).

**Verificação**: `specs/389-fotos-da-luminaria/verify_389.py` contra `manto_local`, com o Drive simulado
(monkeypatch das funções de `fotos_drive_ops`); `npm run typecheck`; telas no Browser pane (pública em
375×812 e 320); pasta real só na conferência do quickstart §3.

**Plataforma-alvo**: web — Render; página pública em smartphone; `/3d/tags` em desktop

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: resolução pública sem chamada ao Drive (o `tem_fotos` sai do banco); lista de fotos
em ≤ 1 s com cache quente; primeira fileira de miniaturas em ≤ 3 s no 4G (SC-002); download em fluxo de 64 KB,
teto 60 MB por arquivo.

**Restrições**: URL da tag imutável; página pública sem login e sem revelar se o código existe; 320–430px sem
rolagem lateral; `useReducedMotion`; a palavra "Drive" nunca aparece para a cliente; nenhuma escrita no Drive;
rotas públicas novas estão sob `/api` (já em `BACKEND_PREFIXES`).

**Escala/escopo**: 0 tabela e 0 coluna nova; 1 `kind` novo; 4 endpoints novos (2 ERP, 2 públicos); 1 campo novo
na resolução pública (`tem_fotos`) e 1 no payload de tag do ERP (`fotos`); 14 views com gate trocado + 1 leitura
do acervo; 2 telas (pública `/nfc/<code>`, ERP `/3d/tags`) e 1 item de menu.

## Constitution Check

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar antes de criar | `nfc_tag_deliveries` com `link_url` (feito na 261 para isto); `_drive_service` do `backup_drive.py` (ganha parâmetro de escopo); `NfcValidationError` e `json_error(fields=)`; padrão de cena do `NfcPage`; `assetUrl`/`apiFetch`; limiter do Flask; `Dialog`/`Button`/`Input` do `@manto/ui` no ERP. `ProductGallery` não serve (research R6). |
| II. Padrões de código | type hints e docstrings pt-BR; constantes em `app/constants.py` (`NFC_FOTOS_*`); TS estrito; `ruff check` nos tocados, `ruff format` só nos novos |
| III. Camadas / API First | regra em `fotos_drive_ops.py` e `nfc_ops.py` (puros); `nfc_read`/`nfc_write` só RBAC + serialização; rotas em módulos já importados em `app/api/__init__.py` |
| IV. Não quebrar | aditivo: `deliveries` público não muda (entrega `fotos` fica fora); `_active_video_delivery` já filtra `kind`; fila de conversão só olha `processing_status <> 'pronto'` e a entrega `fotos` nasce `pronto`; `cli nfc reprocessar` filtra vídeo (conferir); Artista 3D mantém tudo |
| V. UI/UX com feedback | TanStack Query; botão com carregando; erro no campo (`fields.link`); andamento do lote; estado de erro sem tela branca |
| VI. Esteira (Nível 1) | esteira completa; endpoint novo e duas SPAs |
| VII. Living Spec | spec fechada em 16/12 antes do plano |
| VIII. Verify antes do núcleo | `verify_389.py` na fase 2, antes do `fotos_drive_ops` |
| IX. Dinheiro BRL | não se aplica |
| X. Mobile-first público | galeria em grade de 3 colunas a 320px, alvos ≥ 44px, sem rolagem lateral, conferida em 375×812 e 320 |
| XI. Framer Motion | troca de cena e foto aberta com `AnimatePresence` 150–350ms; `useReducedMotion` |
| XII. Combobox / fallback | miniatura que falha vira o espaço reservado (nunca quadrado quebrado) |
| XIII. RBAC declarado | `require_nfc_access` (Artista 3D, Marketing, Superadmin) em todo `/api/3d/nfc*`; `GET /api/3d/acervo` aceita também `has_nfc_access`; públicas sem login com limiter; tabela em `docs/01` §4.3 |
| XIV. Config / efeito externo | sem env nova (credencial existente); só leitura no Drive, sem trava `_suppress_*` (não há escrita); o verify simula o Drive e não chama a rede |
| XV. Texto por superfície | público lúdico e claro ("Fotos da festa", "Escolher fotos", "Baixar 12 fotos", "Tentar novamente"); ERP operacional ("Inserir link das fotos", "Remover fotos da luminária", "Não foi possível conferir a pasta. Tente novamente."); estado vazio "Nenhuma foto encontrada nesta pasta." |
| Stack | sem migration; sem Jinja; sem segredo novo |
| Operação e Deploy | não toca `startCommand`; deploy só de backend + frontend no lote noturno |

Reavaliado depois da Phase 1: sem violação.

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/389-fotos-da-luminaria/
├── spec.md · plan.md · research.md · data-model.md · quickstart.md
├── contracts/api.md
├── checklists/requirements.md
├── tasks.md
└── verify_389.py
```

### Código

```text
app/constants.py                            # NFC_FOTOS_KIND, NFC_FOTOS_MAX, NFC_FOTO_MAX_BYTES, NFC_FOTOS_CACHE_*
app/backup_drive.py                         # _drive_service(app, escopos=...) — parâmetro novo, default igual
app/impressoes3d/fotos_drive_ops.py         # NOVO: extrair id, listar pasta (cache), sonda pública, abrir download
app/impressoes3d/nfc_ops.py                 # kind "fotos" (salvar/remover), tem_fotos, serialização admin e pública
app/api/nfc_read.py                         # has_nfc_access/require_nfc_access; GET /api/nfc/<code>/fotos[/<id>]
app/api/nfc_write.py                        # PUT/DELETE /api/3d/nfc/<id>/fotos; gates trocados
app/api/impressoes3d_read.py                # GET /api/3d/acervo aceita quem cuida das tags
app/cli.py                                  # conferir que o reprocessar ignora kind != video
frontend/apps/public/src/lib/nfc.ts         # tipos + useNfcFotos + baixarFotos (fetch/blob/share)
frontend/apps/public/src/components/nfc/FotosDaFesta.tsx   # NOVO: grade, foto aberta, escolha, lote
frontend/apps/public/src/pages/NfcPage.tsx  # cena "fotos" e botão no menu
frontend/apps/internal/src/lib/nfc.ts       # tipos + useSalvarFotosNfc/useRemoverFotosNfc
frontend/apps/internal/src/components/nfc/FotosDaFestaCard.tsx  # NOVO: link, situação, remover
frontend/apps/internal/src/pages/Tags3DPage.tsx                 # encaixa o card
frontend/apps/internal/src/lib/navigation.tsx                   # Visivel tagsNfc
```

**Decisão de estrutura**: a leitura do Drive é um `_ops` próprio dentro de `impressoes3d/` (é do domínio da
luminária e é o único consumidor), e `nfc_ops` chama ele — nunca o contrário. A rota de download fica em
`nfc_read.py` ao lado da rota de mídia do vídeo, com a mesma revalidação de tag ativa a cada pedido.

## Rastreamento de complexidade

Sem violação.
