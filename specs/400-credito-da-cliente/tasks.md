# Tarefas — Feature 400

## Base
- [x] T001 `verify_400.py` com os cenários da spec, antes do núcleo; guardar a primeira falha
- [x] T002 Migration `f400a1b2c3d4`, modelos e constantes
- [x] T003 `credito_ops.py`: criar, saldo, extrato, serializar, certificado

## H1 — Cancelar com crédito
- [x] T010 `cancel_ops`: corpo, conta, recusas, prévia, gravação, histórico; corte de um dia
- [x] T011 `solicitacao_ops`: crédito combinado no pedido
- [x] T012 Diálogos de cancelar e de pedir; resultado

## H2 — Reduzir
- [x] T020 `reducao_ops.py`: prévia, ato, pedido, recusa, fecho no cancelamento, avisos
- [x] T021 Rotas e `ReduzirFestaDialog`

## H3 — Certificado
- [x] T030 `CertificadoCreditoDialog` sobre `certificadoCreditoImagem.ts`

## H4 — Usar
- [x] T040 Usar e desfazer, com trava; bloqueios nas portas comuns de comprovante
- [x] T041 Bloco na aba Comercial e na ficha da cliente

## H5 — Acompanhar
- [x] T050 Prorrogar, devolver, encerrar; comissão; DRE; aviso de vencimento
- [x] T051 Página de créditos

## Fecho
- [x] T060 verify 400, regressão 306/312/315, ruff, typecheck, telas no computador e em 390 px
- [x] T061 docs 01, 02, 03, regras de negócio, decisão, índice de specs
