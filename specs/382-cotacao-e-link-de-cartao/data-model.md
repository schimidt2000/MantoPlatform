# Modelo de dados — 382, Entrega 1

Sem tabela, sem coluna, sem migration.

## `SiteSetting.pricing_config` → chave `cartao`

```json
{ "cartao": { "taxas": [4.2, 6.09, 7.01, 7.91, 8.8, 9.67, 12.59, 13.42, 14.25, 15.06, 15.87, 16.66] } }
```

| Campo | Tipo | Regra |
|---|---|---|
| `taxas` | lista de 12 números | índice 0 = 1x … índice 11 = 12x; cada um de 0,01 a 49,99, duas casas |

- **Leitura** (`settings.load` → `_migrate`): bloco ausente, com tamanho errado ou com item fora da regra volta
  ao padrão inteiro (`cartao.normalizar`). A cotação nunca roda com tabela pela metade.
- **Gravação** (`POST /api/orcamento/settings`): só quando o corpo traz `cartao`; `cartao.validar` recusa com
  `fields` por item (`cartao.taxas.3`) e nada é gravado.
- **Congelamento**: nenhum. A cotação é estimativa do dia; orçamento salvo não guarda cotação de cartão.

## Linha da cotação (resposta, não persistida)

| Campo | Tipo | Significado |
|---|---|---|
| `parcelas` | int 1–12 | número de parcelas |
| `taxa_pct` | número | a taxa usada, em % |
| `parcela` | reais | valor de cada parcela, ao centavo, arredondado para cima |
| `total` | reais | `parcela × parcelas` |

## Entrega 2 (só referência; plano próprio)

Tabela nova para o link de cartão da venda (venda, valor, identificador que volta no aviso, endereço, validade,
situação, autor, pagamento originado), migration aditiva sobre o head da `main` no dia.
