# Correção 384 — "BV" aparece duas vezes no tipo do acréscimo das calculadoras

**Branch**: `384-bv-duplicado-acrescimos` (da `main`, `67122d01`) · **Created**: 2026-12-09 · **Status**: Em produção
(09/12/2026 ~23h26) · **Migration**: nenhuma · **Nível**: 2 (ajuste num domínio, só frontend) — constituição, Princípio VI

## O pedido

"No campo de acréscimos, lá na calculadora, tem 2 BVs. Precisa corrigir isso aí" (dono, 09/12/2026). É a dívida
140 do [docs/05](../../docs/05_DIVIDA_TECNICA.md).

## A causa

`GET /api/orcamento/opcoes` manda `acrescimo_tipos` pelo `acrescimo_tipos_list()` (`app/orcamento/settings.py`),
que já junta os tipos salvos + `BV` + `Outro`, sem repetição (feature 100). As duas calculadoras somavam
`acrescimo_tipo_bv` a essa lista ao montar o seletor do `AcrescimosEditor`: o BV saía duas vezes.

## O que muda

- `OrcamentoCalculadoraPage.tsx` e `EducaMantoCalculadoraPage.tsx` passam `opcoes.data.acrescimo_tipos` como o
  servidor manda. `tipoBv` continua igual (é ele que marca o "%" quando se escolhe o BV).
- Nada no servidor: o helper já garante o BV uma vez só, inclusive com "BV" salvo nas Configurações.

## Verificação

- `verify_384.py` (4 cenários + limpeza): BV uma vez em `acrescimo_tipos`; BV salvo nas Configurações não se
  repete; as duas telas não somam o BV; Figurino barrado nas opções (DEVE falhar → 403).
- Typecheck das três SPAs; seletor aberto nas duas calculadoras.
- Resultado (09/12): `verify_384` 5/5 no espelho `manto_384` (dump de produção de 09/12 02h, head
  `f376a1b2c3d4`); typecheck limpo; seletor aberto em `/orcamento` e em `/educamanto` (contratação Manto): Taxa de
  urgência, Deslocamento/Logística, Domingo/Feriado, Hora extra, BV, Outro — o BV uma vez; escolher BV marca o "%".

## Fora de escopo

- O formulário Jinja do evento (`event_detail.html`) e o `orcamento.js` legado: já usam a lista do helper sem
  somar o BV.
