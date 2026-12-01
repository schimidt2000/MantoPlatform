---
data: 2026-06-24
situacao: provisória
feature: "087"
dominio: infraestrutura
---

# Os arquivos enviados ficam no disco persistente do backend; armazenamento externo só depois do Natal

## Contexto

- Na 087 (24/06/2026), o volume já estava montado na pasta de uploads, e 202 dos 204 talentos
  dependiam de links do Drive que precisavam vir para dentro.
- Na migração para o Render (264, 28/08), viu-se que o volume nunca teve cópia externa.
- Serviço com disco no Render não tem deploy sem queda: cerca de 1 minuto de 502 a cada push do
  backend.

## Decisão

- `USE_S3=false`. Os arquivos ficam em 10 GB de disco do `manto-backend`, montado em
  `/opt/render/project/src/instance`.
- Tirar o disco fica para "janeiro, depois do Natal", por decisão do dono na 340. O destino
  registrado é "R2/S3", sem fechar em R2.

## Alternativas descartadas

- **Tirar o disco agora (340)** — risco alto no meio da campanha de Natal.
- **Fechar a loja a cada push**, **Hookdeck** e **apontar o aviso de pagamento direto para o
  backend** — trocados pelo [serviço de avisos próprio](2026-11-10-aviso-de-pagamento-em-servico-proprio.md).

## Consequências

- Backup no Drive. Todo deploy do backend derruba o serviço por cerca de 1 minuto (`docs/05`,
  dívida 202), por isso o backend se publica em lote, a partir das ~19h.
- Vídeos e mídia NFC ficam fora de `UPLOAD_FOLDER`: com `USE_S3=true`, o `save_file` devolveria
  URL de bucket público.
- Upload tem de rodar no processo do servidor; CLI local com a URL do banco de produção não migra
  arquivo.

## Fontes

- `specs/087-migrar-drive-volume/spec.md` e `plan.md` · `app/config.py` (bloco `USE_S3`).
- `render.yaml` (`disk`) · `docs/01` §5 · `docs/05`, dívidas 202 e 203.
- `docs/03`, entradas 264 e 340 · `specs/340-caixa-de-avisos/research.md`.
