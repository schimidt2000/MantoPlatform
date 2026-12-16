# Tasks: Fotos da festa na luminária (389)

**Input**: spec.md, plan.md, research.md, data-model.md, contracts/api.md
**Verificação**: `verify_389.py` (Drive simulado) ANTES do núcleo; telas no Browser pane.

## Fase 1 — Preparação

- [ ] T001 Constantes `NFC_FOTOS_KIND`, `NFC_FOTOS_MAX`, `NFC_FOTO_MAX_BYTES`, `NFC_FOTOS_CACHE_OK_S`, `NFC_FOTOS_CACHE_ERRO_S` em `app/constants.py`
- [ ] T002 `_drive_service(app, escopos=_SCOPES)` em `app/backup_drive.py` (parâmetro novo, default igual)

## Fase 2 — Verificação antes do núcleo

- [ ] T003 `specs/389-fotos-da-luminaria/verify_389.py` com os 15 cenários da spec, Drive simulado por monkeypatch de `fotos_drive_ops` (`_listar_no_drive`, `_pasta_no_drive`, `_sonda_publica`, `_abrir_download`); roda e falha pelos motivos certos (módulo/rotas inexistentes)

## Fase 3 — US1 + US2 (P1): pasta na tag e galeria pública

- [ ] T004 [US2] `app/impressoes3d/fotos_drive_ops.py`: `extrair_folder_id`, `listar_fotos(folder_id, forcar=False)` com cache, `situacao_da_pasta`, `conferir_pasta_para_salvar`, `url_miniatura`, `abrir_download`
- [ ] T005 [US2] `nfc_ops`: `"fotos"` em `NFC_DELIVERY_KINDS`; `salvar_fotos(tag, link)`, `remover_fotos(tag)`, `fotos_delivery(tag)`; `serialize_tag` ganha `fotos`; `resolve_code` ganha `tem_fotos` e deixa a entrega `fotos` fora de `deliveries`
- [ ] T006 [US1] `nfc_ops.fotos_publicas(code)` e `nfc_ops.foto_para_download(code, file_id)` (mesma regra de tag ativa; id tem de estar na lista)
- [ ] T007 [US2] `PUT`/`DELETE /api/3d/nfc/<id>/fotos` em `app/api/nfc_write.py`
- [ ] T008 [US1] `GET /api/nfc/<code>/fotos` e `GET /api/nfc/<code>/fotos/<file_id>` (fluxo) em `app/api/nfc_read.py`
- [ ] T009 [US2] Conferir `app/cli.py` (reprocessar) e a fila: ignoram `kind != "video"`
- [ ] T010 [US1] `frontend/apps/public/src/lib/nfc.ts`: tipos `tem_fotos`/`FotoDaFesta`, `useNfcFotos`, `baixarFotos` (fetch → blob; share no iPhone, `<a download>` no resto)
- [ ] T011 [US1] `frontend/apps/public/src/components/nfc/FotosDaFesta.tsx`: grade, foto aberta com anterior/próxima, "Baixar foto", "Escolher fotos", "Marcar todas", confirmação, andamento, Parar, Tentar novamente
- [ ] T012 [US1] `NfcPage.tsx`: cena `"fotos"`, botão "Fotos da festa" quando a lista tem ≥ 1 foto
- [ ] T013 [US2] `frontend/apps/internal/src/lib/nfc.ts`: tipo `fotos` da tag, `useSalvarFotosNfc`, `useRemoverFotosNfc`
- [ ] T014 [US2] `frontend/apps/internal/src/components/nfc/FotosDaFestaCard.tsx` + encaixe em `Tags3DPage.tsx`

## Fase 4 — US3 (P2): pasta que mudou depois

- [ ] T015 [US3] Situação `inacessivel`/`erro` no card do ERP; resposta pública vazia sem erro (coberto por T004–T006; conferir no verify 10–11)

## Fase 5 — US4 (P2): Marketing nas tags NFC

- [ ] T016 [US4] `has_nfc_access`/`require_nfc_access` em `nfc_read.py`; trocar as 14 views de `nfc_read.py`/`nfc_write.py`
- [ ] T017 [US4] `GET /api/3d/acervo` aceita `has_nfc_access` (só a lista)
- [ ] T018 [US4] `navigation.tsx`: `Visivel` `tagsNfc` no item "Tags NFC"
- [ ] T019 [US4] `notificacoes_ops`: `KIND_RECADO_NFC` avisa também MARKETING

## Fase 6 — Portões e docs

- [ ] T020 Rodar `verify_389.py` verde; `ruff check` nos tocados; `ruff format` nos novos; `npm run typecheck`
- [ ] T021 Conferência de tela (quickstart §2): pública 375×812 e 320; ERP desktop; usuário Marketing
- [ ] T022 Docs: `docs/01` (contrato, §4.3), `docs/00` §4, `docs/02`, `docs/03` (entrada + índice), `docs/05` (dívida da busca de cliente no Associar; pasta real não conferida), `docs/regras-de-negocio/demais-dominios.md`, `docs/decisoes/2026-12-16-fotos-da-luminaria-no-drive.md` + linha no README
- [ ] T023 Commits por caminho, sem push
