# Checklist de implementação: Fotos da festa na luminária (389)

**Purpose**: o que precisa estar verdadeiro antes de dizer "pronto na branch"
**Created**: 2026-12-16
**Feature**: [spec.md](../spec.md)

## Privacidade e segurança

- [ ] CHK001 A rota de download só repassa `file_id` presente na lista da pasta DAQUELA tag (nunca um id qualquer)
- [ ] CHK002 Nenhuma resposta pública traz o link da pasta nem o `folder_id`
- [ ] CHK003 Código inexistente, tag desativada e tag sem pasta: `tem_fotos=false` e `fotos: []` idênticos
- [ ] CHK004 Nenhuma chamada de escrita ao Drive em todo o código novo (só `files.get`, `files.list`, `alt=media`, sonda GET anônima)
- [ ] CHK005 Limiter nas duas rotas públicas novas
- [ ] CHK006 Teto de 60 MB por arquivo no download

## Não quebrar o que existe

- [ ] CHK007 `deliveries` do payload público continua só com mídia (a entrega `fotos` fica fora)
- [ ] CHK008 `video_delivery` do ERP continua achando só vídeo
- [ ] CHK009 `flask nfc reprocessar` e a fila de conversão ignoram a entrega `fotos`
- [ ] CHK010 Artista 3D continua com acesso a tudo que tinha; Marketing NÃO ganha fila nem escrita no acervo

## Tela pública

- [ ] CHK011 A palavra "Drive" não aparece para a cliente em nenhum texto
- [ ] CHK012 320px sem rolagem lateral; alvos ≥ 44px; `useReducedMotion`
- [ ] CHK013 Miniatura que falha vira espaço reservado
- [ ] CHK014 Lote: confirmação com a contagem, andamento, Parar, Tentar novamente só nas que falharam
- [ ] CHK015 iPhone: folha de compartilhar em lotes de até 20, aberta por toque da cliente

## ERP

- [ ] CHK016 Recusas com `fields.link` e texto da constituição §XV
- [ ] CHK017 Card mostra situação (`ok` com total, `vazia`, `inacessivel`, `erro`) e oferece trocar/remover
- [ ] CHK018 Menu "Tags NFC" visível para Marketing; Acervo e Fila não
- [ ] CHK019 Sino do recado da luminária avisa também o Marketing

## Docs

- [ ] CHK020 `docs/01` (contrato + §4.3), `docs/00` §4, `docs/02`, `docs/03`, `docs/05`, nota de domínio, nota de decisão
