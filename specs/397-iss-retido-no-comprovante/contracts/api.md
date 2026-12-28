# Contrato da API — 397

Nenhum endpoint novo. Tudo abaixo é acréscimo; o que não aparece não muda.

## Escrita

### `POST /api/events/<id>/payments` (multipart) — gate `_CAN_EDIT_EVENT`, como hoje

| Campo | Tipo | Obrigatório | Regra |
|---|---|---|---|
| `iss_retido` **(novo)** | dinheiro (`"1166.00"`) | não | Ausente, vazio ou zero = sem retenção |

Resposta `201` igual à de hoje (o detalhe do evento), agora com as chaves novas da leitura.

### `PATCH /api/payments/<id>` (JSON) — só Superadmin, como hoje

| Chave | Tipo | Regra |
|---|---|---|
| `amount` | dinheiro | Passa a ser **opcional quando `iss_retido` vem**; sem as duas → 400 como hoje |
| `iss_retido` **(nova)** | dinheiro ou `null` | **Ausente** = não mexe; `null`, `""` ou `0` = retira; valor = grava |

### Recusas novas (envelope de `json_error`, 400, `fields.iss_retido`)

| Quando | Mensagem |
|---|---|
| Não numérico ou negativo | "Informe um valor de ISS retido válido." |
| Soma da venda passa de 5% | "O ISS retido desta venda passaria de 5% do valor dela (R$ X). Confira o valor na nota fiscal." |
| Venda sem valor | "Defina o valor da venda antes de informar o ISS retido." |
| Cortesia ou permuta | "Cortesia ou permuta não tem valor a receber: não há ISS retido a informar." |
| Evento (ou venda) cancelado | "Evento cancelado não recebe ISS retido." |

Nenhuma dessas mensagens é comparada pelo frontend: o React mostra `fields.iss_retido` (ou `error`)
como veio. 403 de quem não pode continua igual.

## Leitura

### `GET /api/events/<id>` (detalhe do evento)

```jsonc
"cobranca": {
  // … chaves de hoje …
  "iss_retido": 1166.0        // nova: ISS retido da venda (grupo); 0 sem retenção
},
"pagamentos": {
  "items": [
    { "id": 581, "amount": 45474.0, "iss_retido": 1166.0 /* nova; null sem retenção */, … }
  ],
  "iss_retido_total": 1166.0  // nova: soma dos comprovantes DESTE evento
}
```

`cobranca.outstanding`, `quitado` e `sinal_pendente` passam a descontar o ISS retido.
`cobranca.recebido` e `pagamentos.received_total` continuam sendo dinheiro.

### `GET /api/dashboard` (Home — lista de cobranças, `pending_payments`)

Cada linha ganha `"iss_retido"` (0 sem retenção). `saldo` já vem descontado; `received` não muda.

### `GET /api/financeiro/dashboard`

- `dre.iss_retido` **(nova)** — ISS retido das vendas do período (pela data do evento). `0` sem
  retenção.
- `dre.impostos` — passa a incluir o excesso (venda cujo ISS retido é maior que a provisão dela).
- `paineis.a_receber_clientes` e o `status` de cada item de `eventos` — descontam o ISS retido
  dos comprovantes do próprio evento (a base por evento é a de hoje).

Sem retenção no período, o payload sai igual ao de hoje, mais a chave `dre.iss_retido = 0`.

### `GET /api/vendas/pipeline` (Dashboard Comercial)

`payment_status` de cada venda passa a considerar recebido + ISS retido. Nenhuma chave nova.
