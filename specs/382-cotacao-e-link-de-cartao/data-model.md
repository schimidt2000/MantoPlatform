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

## Entrega 2 — `links_cartao` (modelo `LinkCartao`)

Migration `f382a1b2c3d4`, escrita à mão, sobre `f376a1b2c3d4`. Aditiva: uma tabela nova, vazia, e o CHECK de
`event_payments` ampliado (nenhuma linha existente muda).

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | inteiro | chave |
| `event_id` | FK `calendar_events`, `ON DELETE CASCADE` | o **principal** da venda |
| `order_nsu` | texto(64), único | `venda-<event_id>-<12 hex>`; volta em todo aviso e reconsulta |
| `chave` | texto(40), único, opcional | uma por abertura do diálogo; o segundo toque devolve o mesmo link |
| `valor` | numérico(12,2), CHECK `> 0` | o que a Manto recebe; é o valor lançado na venda |
| `situacao` | texto(12), CHECK | `aguardando`, `pago`, `cancelado` ("vencido" é calculado: aguardando com a validade no passado) |
| `payment_url` | texto | o endereço que a cliente abre |
| `valido_ate` | data e hora (São Paulo, sem fuso) | R17 |
| `criado_em`, `criado_por_id` | data e hora; FK `users` `SET NULL` | quem gerou |
| `cancelado_em`, `cancelado_por_id` | opcionais | quem cancelou |
| `pago_em` | opcional | quando a reconsulta provou |
| `valor_pago` | numérico(12,2), opcional | o `paid_amount`: o que a cliente pagou, com a taxa |
| `parcelas`, `forma` | inteiro; texto(20) | `installments` e `capture_method` da operadora |
| `transaction_nsu` | texto(120), único, opcional | gravado só depois da prova |
| `invoice_slug`, `receipt_url` | opcionais | idem; o recibo é o "Ver recibo" da tela |
| `pagamento_id` | FK `event_payments` `SET NULL`, único | o lançamento que o link originou |
| `pendencia` | texto(30), opcional | `pago_apos_cancelar`, `pago_apos_vencer`, `evento_cancelado`, `acima_do_que_falta` |
| `repasse_pix_id` | FK `pix_recebidos` `SET NULL`, opcional | o Pix de repasse que este link explicou (R15) |

Índice em `event_id`. Sem relacionamento a partir de `CalendarEvent`: excluir o evento apaga os links pelo
`CASCADE` do banco, sem passar por `_clear_event_side_tables`.

**Transições**: `aguardando → pago` (reconsulta provou) · `aguardando → cancelado` (pessoa) ·
`cancelado → pago` (pagou depois de cancelado; pendência). `pago` não regride.

**`event_payments`**: `origem` ganha o valor `link_cartao`; o CHECK
`ck_event_payments_arquivo_ou_pix` é trocado por `ck_event_payments_arquivo_ou_aviso`
(`file_path IS NOT NULL OR origem IN ('pix_email','link_cartao')`). O `downgrade` volta o CHECK antigo depois de
apagar os lançamentos de link sem arquivo.
