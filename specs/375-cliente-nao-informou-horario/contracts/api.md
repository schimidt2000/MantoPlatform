# Contratos — 375

Nenhum endpoint novo. Gates iguais aos de hoje (`docs/01` §4.3).

## `POST /api/orcamento/calcular` (Comercial, Superadmin)

Corpo: ganha `horario_nao_informado?: boolean`. Com `true`, `event_time` é ignorado.

Resposta com a marca:

- `quote.horario_nao_informado: true`; `quote.fmt_time: ""`;
- `quote.memoria[]`: a linha `Adicional noturno` (quando há quem some) tem `detalhe` terminando em
  `· horário não informado pela cliente`;
- `quote.message`: sem a linha `• Horário: …`;
- `snapshot.horario_nao_informado: true`; `snapshot.event_time: ""`.

Resposta sem a marca: idêntica à de hoje; as chaves novas **não aparecem**.

## `POST /api/orcamento/salvar` e `GET /api/orcamento/historico/<id>`

Sem mudança de código: gravam e devolvem `quote` e `form_snapshot` como vieram, com a marca dentro.

## `GET /api/events/new/prefill?orcamento_id=`

Com a marca: `start_time: ""` e `horario_nao_informado: true`; `caches[]` sem a parcela de noturno. Sem a
marca: como hoje, sem a chave.

## `POST /api/events`, `PATCH /api/events/<id>/orcamento`

Sem campo novo. O `cache_cap` das vagas de orçamento com a marca sai com noturno só se o início do evento for
19h ou depois.

## `PATCH /api/events/<id>` e `PATCH /api/events/<id>/basico`

Sem campo novo. Quando o início cruza as 19h em evento de orçamento com a marca, `warnings[]` ganha o aviso do
limite e o histórico do evento ganha a linha com os valores.
