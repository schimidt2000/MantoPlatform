# Plano — Feature 400, crédito da cliente

**Spec**: [spec.md](spec.md) · **Data**: 2026-12-22

## Resumo

O crédito é um lançamento em partida dobrada nos comprovantes. Ao nascer, grava um pagamento
**negativo** no evento de origem; ao ser usado, um pagamento **positivo** na festa nova. Tudo que já
soma comprovante (cobrança, painéis, retido, "Alterar devolução") fica certo sem mudar de fórmula.
Decisão: [`docs/decisoes/2026-12-22-credito-em-partida-dobrada.md`](../../docs/decisoes/2026-12-22-credito-em-partida-dobrada.md).

## Portão da constituição

- Núcleo em `app/financeiro/credito_ops.py` e `app/calendar/reducao_ops.py`, sem `flask.request`.
- Endpoints em `app/api/creditos_{read,write}.py`: papel no início da view, chama o núcleo, serializa.
- Migration à mão. Dinheiro em `Numeric(12,2)` e `@manto/money`.
- `verify_400.py` antes do núcleo.

## Dados (`f400a1b2c3d4`, sobre `f392a1b2c3d4`)

- `event_payments`: o CHECK passa a aceitar `origem = 'credito'` sem arquivo.
- `client_credits`: `numero` (único), `client_id`, `origin_event_id`, `kind` (`cancelamento`|`reducao`),
  `amount`, `valid_until`, `payment_id` (o negativo da origem), `sale_base` e `commissions` (JSON
  `[{user_id, cheia}]`, congelados para o encerramento), autor, data.
- `client_credit_moves`: `credit_id`, `kind` (`criacao`|`uso`|`estorno_uso`|`devolucao`|`prorrogacao`|
  `encerramento`), `amount` (com sinal; prorrogação = 0), `event_id`, `payment_id`,
  `special_expense_id`, `reverses_id` (único: um uso só se desfaz uma vez), `valid_from`/`valid_to`,
  `reason`, `commission` (JSON do encerramento), autor, data. **Saldo = soma de `amount`.**
- `event_sale_reductions`: `event_id`, `status` (`pendente`|`aprovado`|`recusado`), venda antes e nova,
  crédito, validade, devolução (valor, nome, PIX), motivo, quem pediu, quem decidiu, motivo da recusa,
  `credit_id`, `special_expense_id`. Índice único parcial: um `pendente` por evento.

## Regras

- **Travas**: grupo → congelados → acréscimos → comissões → devoluções → elenco → crédito. O uso trava o
  grupo da festa e depois o crédito (`FOR UPDATE`).
- **Cancelar**: o corpo ganha `credito: {valor, validade?}`. Retido = pago − devolvido − devolução −
  crédito. "Devolver tudo" com crédito é recusado. Vale também no corte de um dia: o crédito conta para o
  mínimo a devolver.
- **Reduzir**: só o principal vivo. Crédito + PIX entre o mínimo (`_devolucao_minima`) e
  pago − devolvido − venda nova. Segue o caminho do corte: venda, preço cheio, BV, nota pedida, comissão.
- **Usar**: cliente ligada ao evento, dentro da validade, até o saldo e até o que falta pagar.
- **Encerrar**: receita e comissão no mês do encerramento, por parâmetro próprio de `_compute_drg`. Mês
  sem encerramento sai idêntico. Comissão com `source = 'credito_encerrado'`.
- **DRE**: a devolução da redução e a do saldo saem dos gastos extras (o dinheiro nunca foi receita).

## Rotas

| Rota | Quem |
|---|---|
| `GET /api/events/<id>/credito` | Comercial, Superadmin |
| `POST /api/events/<id>/reducao/previa` | Comercial, Superadmin |
| `POST /api/events/<id>/reducao/pedido` · `DELETE` (recusa) | Comercial, Superadmin · Superadmin |
| `POST /api/events/<id>/reducao` | Superadmin |
| `GET /api/creditos` · `/api/creditos/<id>` · `/api/clientes/<id>/creditos` | Comercial, Superadmin |
| `POST /api/creditos/<id>/usar` · `/api/creditos/usos/<id>/desfazer` | Comercial, Superadmin |
| `POST /api/creditos/<id>/{prorrogar,devolver,encerrar}` | Superadmin |

## Telas

`ExcluirEventoDialog`, `PedirCancelamentoDialog`, `ResultadoCancelamento`; novos `ReduzirFestaDialog`,
`CertificadoCreditoDialog`, `CreditoDoEvento` (aba Comercial), bloco na ficha da cliente e página
`/clientes/creditos`.
