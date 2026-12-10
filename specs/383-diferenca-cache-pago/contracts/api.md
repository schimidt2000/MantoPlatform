# Contrato — Feature 383

## `GET /api/financeiro/pagamentos` (alterado)

Papéis: Financeiro, Superadmin (sem mudança).

Item novo em `items[]`:

```json
{
  "type": "diferenca_cache",
  "id": 12,
  "date": "2026-12-03",
  "event_title": "(R&I) RATATOUILLE + LINGUINE",
  "event_id": 1523,
  "copy_label": "03/12/2026 - (R&I) RATATOUILLE + LINGUINE",
  "sublabel": "Linguine · diferença de cachê",
  "person_name": "Raul …",
  "amount": 50.0,
  "pix_key": "…",
  "pix_key_type": "cpf",
  "status": "aguardando_aprovacao",
  "is_future": false,
  "de_mes_anterior": false,
  "diferenca": {
    "event_role_id": 4646,
    "cache_atual": 300.0,
    "ja_saiu": 250.0,
    "autor_nome": "Diogo Arajo",
    "criado_em": "2026-12-10T11:02:00",
    "aprovada_em": null,
    "aprovada_por_nome": null
  }
}
```

`status`: `aguardando_aprovacao` | `nao_pago` | `no_banco` | `pago`.

Item de cachê (`type: "cache"`) com `cache_lancado` na vaga ganha:

```json
{ "amount": 250.0, "cache_atual": 300.0, "pago_a_mais": null }
```

`amount` passa a ser o valor lançado do item da vaga; `pago_a_mais` > 0 quando o cachê desceu abaixo
do que já saiu.

`totals` ganha `aguardando` (soma das diferenças aguardando). `total`, `pendente`, `futuro` e
`anteriores` não somam o que está aguardando. Raiz ganha `pode_aprovar_diferencas` (Superadmin).

## `POST /api/financeiro/diferencas-de-cache/<id>/aprovar` (novo)

Papéis: só Superadmin → senão 403 "Só o Superadmin aprova diferenças de cachê".

Corpo: `{"valor": 50.0}` — o valor que a tela mostrou.

| Resposta | Quando |
|---|---|
| 200 `{"id", "status": "nao_pago", "aprovada_em", "aprovada_por_nome", "conferidas": n}` | aprovada; `n` alterações da 368 conferidas |
| 404 | id não existe |
| 409 `ja_aprovada` "Esta diferença já foi aprovada." | outro Superadmin aprovou antes |
| 409 `valor_mudou` "O valor desta diferença mudou. Confira e aprove novamente." | `valor` ≠ valor gravado |
| 400 `fields.valor` | `valor` ausente ou inválido |

## `POST /api/financeiro/pagamentos/set-status` (alterado)

`item_type: "diferenca_cache"` com `status` em `nao_pago`/`no_banco`/`pago`. Diferença aguardando
→ 409 `aguardando_aprovacao` "Esta diferença aguarda a aprovação de um Superadmin.". Papéis sem
mudança.

## `POST /api/financeiro/pagamentos/bulk-action` (alterado)

Lista nova `diferenca_ids`. Na mudança de situação, as aguardando são puladas (listadas em
`skipped`, como os outros tipos); no "Excluir", ignoradas (a diferença não se exclui pela Planilha).

## Portas de escrita do cachê (alteradas)

`POST /api/roles/<id>/assign`, `DELETE` da vaga, `PATCH /api/events/<id>` e a aplicação da hora
extra continuam devolvendo a frase em `warnings`; o texto passa a citar a diferença:

- "Este pagamento já estava pago. A diferença de R$ 50,00 vai para a Planilha de Pagamentos depois
  da aprovação de um Superadmin."
- (Superadmin) "Este pagamento já estava pago. A diferença de R$ 50,00 já está na Planilha de
  Pagamentos."
- (desceu) "Este pagamento já estava pago. Foram pagos R$ 50,00 a mais. Os Superadmins foram
  avisados da alteração."

## Portal do artista (alterado)

Cada vaga em `/api/portal/…` (agenda e histórico) ganha `cache_recebido` e `cache_a_receber`;
`totals.paid`/`totals.pending` do histórico passam a somar por eles.
