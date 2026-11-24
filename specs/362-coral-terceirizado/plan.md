# Plano — Feature 362 (coral terceirizado)

**Spec**: [spec.md](spec.md) · **Migration**: nenhuma

## Desenho

- **Núcleo novo `app/orcamento/coral.py`** (puro, sem `flask.request`, sem banco): padrão `CORAL_PADRAO`,
  `normalizar` (config salva → bloco limpo, campo a campo, nunca preço 0 em silêncio), `validar` (corpo da tela →
  bloco limpo ou `SettingsValidationError` por campo `coral.<campo>`), `aplicar(selecao, cfg)` (payload →
  coral precificado ou `None`; levanta `CoralInvalido(mensagem)`), `linha_da_memoria`, `linhas_do_elenco`,
  `bloco_da_mensagem`, `para_quote`, `para_snapshot`.
- **`settings.py`**: `DEFAULTS["coral"]` a partir de `coral.CORAL_PADRAO`; `_migrate` chama `coral.normalizar`.
- **`quote_ops.calculate_quote`**: lê `payload["coral"]` (`{cantores, tecnica: "manto"|"cliente"}`), soma o preço
  no mesmo ponto do produto de tabela (309). A variável local `parte_fixa = produtos_total + coral_total` substitui
  `produtos_total` em todo uso de "parte que não escala" (régua >4h, multiplicador, valor único). Coral sem
  personagens nem produto → `coordenador_qty = 0` e valor único.
- **Contrato do snapshot (decisão)**: `snapshot.produtos_total` / `quote.produtos_total` passam a significar a
  **parte fixa** do orçamento (produtos de tabela + coral). Quem lê (`calendar/orcamento_evento_ops.py`,
  `calendar/routes.py` prefill, `quote_ops.preco_na_duracao`) já trata o número como "não escala com a duração" —
  exatamente o que o coral precisa — e não muda. Alternativa recusada: chave `coral_total` separada, que obrigaria
  a mexer nas três leituras do calendário (código sem índice, `docs/00` §7) para o mesmo efeito. O coral vendido
  vai em `snapshot.coral` / `quote.coral` (exibição, PDF, "Recalcular").
- **API**: `orcamento_write.api_orcamento_settings_save` valida `coral` pelo núcleo (chave ausente mantém o salvo);
  `QuoteValidationError("coral", …)` já vira 400 por campo no `calcular`.
- **PDF**: linha do coral logo abaixo dos produtos.
- **React**: `CoralCard` na calculadora (liga/desliga, cantores 8–14, técnica nossa/contratante, preço que o
  servidor resolveu); `CoralConfigCard` em Configurações de Preços; tipos em `lib/orcamento.ts`.

## Portões

`verify_362.py` contra o `manto_local` (conta pura + `POST /api/orcamento/calcular` + settings save com cenário que
DEVE falhar), `npm run typecheck`, `ruff check` nos arquivos tocados, tela aberta (calculadora em 390 px e config).
