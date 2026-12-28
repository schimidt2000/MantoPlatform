# Contratos da API — Feature 399

Erro sempre no envelope `{"error": {"message", "fields"}}` (`json_error`); o código de máquina, quando
há, vai em `error.code` (como na 368 e na 383; onde este documento escreve `codigo: "x"`, leia
`error.code == "x"`). Dinheiro trafega em reais decimais (`float` no JSON, `Decimal` no banco).

## Interno — `app/api/cobrancas_material_read.py` e `_write.py`

Papéis: **equipe** = Figurino, Casting, Financeiro, Superadmin · **fin** = Financeiro, Superadmin ·
**super** = Superadmin. Qualquer outro papel: 403.

### `GET /api/cobrancas-de-material` — equipe

Query: `situacao` (`aguardando_aprovacao|em_aberto|quitada|cancelada`, opcional), `talento_id`
(opcional), `q` (texto no nome ou no material, sem acento, opcional).

```json
{
  "items": [Cobranca],
  "totais": {"em_aberto": 450.0, "aguardando": 600.0, "quantidade_em_aberto": 1},
  "pode": {"aprovar": true, "cancelar": true, "registrar_pagamento": true, "ver_lancamentos": true}
}
```

`Cobranca`:

```json
{
  "id": 12, "talento_id": 88, "talento_nome": "Ana Souza",
  "material": "Capa da Rainha", "tipo": "perdido",
  "event_id": 1504, "evento_titulo": "Natal Thermas", "evento_data": "2026-12-19",
  "valor": 600.0, "quitado": 150.0, "saldo": 450.0,
  "forma": "desconto_cache", "valor_por_cache": 150.0,
  "situacao": "em_aberto", "observacao": "", "fotos": ["/uploads/cobrancas_material/ab12.jpg"],
  "autor_nome": "Lucimara", "criado_em": "2026-12-21T10:00:00",
  "aprovada_em": "2026-12-21T11:00:00", "aprovada_por_nome": "João",
  "cancelada_em": null, "cancelada_por_nome": null, "cancelamento_motivo": null,
  "ciente_em": null,
  "sem_cache_a_pagar": false,
  "pode_alterar": true, "pode_excluir": false
}
```

`sem_cache_a_pagar` só é `true` em cobrança em aberto na forma `desconto_cache` cuja pessoa não tem
vaga Não paga na Planilha.

### `GET /api/cobrancas-de-material/<id>` — equipe

`Cobranca` mais `lancamentos` (**só para fin**; para Figurino e Casting a chave não vem):

```json
"lancamentos": [
  {"id": 3, "tipo": "desconto", "valor": 150.0, "data": "2026-12-22",
   "evento_titulo": "Show de Natal", "evento_data": "2026-12-20", "personagem": "Coordenador",
   "event_id": 1510, "comprovante": null, "autor_nome": "Gabi"},
  {"id": 4, "tipo": "pagamento", "valor": 450.0, "data": "2026-12-23",
   "comprovante": "/uploads/cobrancas_material_comprovantes/cd34.pdf", "autor_nome": "Gabi"}
]
```

404 para id inexistente.

### `GET /api/cobrancas-de-material/pessoas?q=` — equipe

Busca de ficha de artista para o seletor (nome sem acento; até 20). `[{id, nome, foto}]`.

### `GET /api/cobrancas-de-material/pessoas/<talento_id>/eventos` — equipe

Os eventos em que a pessoa esteve escalada nos últimos 120 dias e nos próximos 30, mais recente
primeiro: `[{event_id, titulo, data, personagem}]`.

### `POST /api/cobrancas-de-material` — equipe

Corpo JSON: `talento_id`, `material`, `tipo`, `event_id?`, `valor`, `forma`, `valor_por_cache?`
(`null` = o cachê inteiro; ignorado em `pagamento_direto`), `observacao?`.

- 201 `Cobranca`. Autor Superadmin → já aprovada (e o e-mail sai).
- 400 com `fields` (`talento_id`, `material`, `tipo`, `valor`, `forma`, `valor_por_cache`,
  `event_id` quando a pessoa não esteve no evento).

### `PATCH /api/cobrancas-de-material/<id>`

| Situação | Quem | O que muda |
|---|---|---|
| aguardando | o autor e super | todos os campos do `POST`, menos a pessoa |
| em aberto | fin | `forma`, `valor_por_cache`, `observacao` |
| em aberto | super | também `valor` (≥ quitado; 400 `fields.valor`), `material`, `tipo`, `event_id` |
| quitada / cancelada | ninguém | 409 `codigo: "encerrada"` |

### `DELETE /api/cobrancas-de-material/<id>` — o autor e super, só aguardando

204. Depois de aprovada: 409 `codigo: "ja_aprovada"`.

### `POST /api/cobrancas-de-material/<id>/aprovar` — super

Corpo: `valor` (obrigatório: o valor que fica aprovado), `forma?`, `valor_por_cache?`.
200 `Cobranca`. 409 `ja_aprovada` se outro Superadmin aprovou antes; 409 `encerrada` se cancelada.

### `POST /api/cobrancas-de-material/<id>/cancelar` — super

Corpo: `motivo` (obrigatório; 400 `fields.motivo`). 200 `Cobranca`. 409 `encerrada` se quitada ou já
cancelada. Aguardando ou em aberto: cancela.

### `POST /api/cobrancas-de-material/<id>/pagamentos` — fin (multipart)

Campos: `valor` (BRL), `data` (ISO; padrão hoje em SP), `comprovante` (arquivo, obrigatório; PDF ou
imagem). 201 `Cobranca` com `lancamentos`. 400 `fields.valor` ("Passa do que falta: R$ X") ou
`fields.comprovante`. 409 `nao_esta_em_aberto`.

### `DELETE /api/cobrancas-de-material/<id>/pagamentos/<pid>` — fin

200 `Cobranca`. Só lançamento do tipo `pagamento` (o desconto se desfaz voltando o cachê a Não
pago): 409 `e_desconto`. Em cobrança cancelada: 409 `encerrada`.

### `POST /api/cobrancas-de-material/<id>/fotos` (multipart `foto`) e `DELETE …/fotos` (`{"url"}`)

Quem pode alterar a cobrança naquele estado. Até 6 fotos (400 acima disso). 200 `Cobranca`.

## Planilha de Pagamentos (alterados)

### `GET /api/financeiro/pagamentos`

O item `cache` com desconto ganha (todos opcionais para o bundle):

```json
"amount": 250.0,
"cache_cheio": 400.0,
"desconto_material": {
  "valor": 150.0, "previsto": true,
  "cobrancas": [{"id": 12, "material": "Capa da Rainha", "valor": 150.0}]
}
```

`previsto: true` = vaga Não paga (calculado); `false` = gravado. `totals` continuam somando
`amount`. Novo: `totals.desconto_material` (soma dos descontos dos itens do mês).

### `POST /api/financeiro/pagamentos/set-status` (item `cache`)

Corpo ganha `desconto_esperado` (número; ausente = 0). Na passagem de Não pago para outra situação,
se o desconto previsto agora é diferente: **409** `codigo: "desconto_mudou"`, mensagem "O desconto
de material deste cachê mudou. Recarregue a Planilha de Pagamentos.", nada gravado. Resposta de
sucesso ganha `desconto_material` (o valor gravado ou desfeito).

### `POST /api/financeiro/pagamentos/bulk-action`

Corpo ganha `role_descontos: [{id, desconto_esperado}]` (vagas de `role_ids`; ausente = 0). A vaga
cujo desconto divergiu fica de fora e entra em `skipped`: "N cachê(s) com desconto de material
alterado — recarregue a Planilha". `action: "delete"` não muda.

### `GET /api/financeiro/pagamentos/export`

A coluna `Valor` passa a trazer o valor a pagar; coluna nova **no fim**: `Desconto de material`. Os
nomes das colunas existentes não mudam (constituição XV).

### `POST /api/roles/<id>/payment-status` (página do evento)

Vaga com desconto previsto saindo de Não pago: **409** `codigo: "desconto_material"`, "Este cachê tem
desconto de material. Marque o pagamento pela Planilha de Pagamentos.". Voltar a Não pago desfaz o
desconto gravado, como na Planilha.

## Portal do Artista — `app/api/portal_cobrancas.py`

RBAC = dono do recurso: toda consulta filtra pelo talento da sessão; id alheio → 404.

### `GET /api/portal/cobrancas-de-material`

```json
{
  "items": [{
    "id": 12, "material": "Capa da Rainha", "tipo": "perdido",
    "evento_titulo": "Natal Thermas", "evento_data": "2026-12-19",
    "valor": 600.0, "quitado": 150.0, "saldo": 450.0,
    "forma": "desconto_cache", "valor_por_cache": 150.0,
    "situacao": "em_aberto", "aprovada_em": "2026-12-21T11:00:00", "ciente_em": null,
    "lancamentos": [{"tipo": "desconto", "valor": 150.0, "data": "2026-12-22",
                     "evento_titulo": "Show de Natal", "personagem": "Coordenador"}]
  }],
  "em_aberto": 450.0
}
```

Só cobranças aprovadas (em aberto, quitadas, e canceladas **depois** de aprovadas). Sem fotos, sem
comprovante, sem nomes da equipe.

### `POST /api/portal/cobrancas-de-material/<id>/ciente`

200 `{ "ciente_em": "…" }`. Idempotente: a segunda chamada devolve a data da primeira.

### `GET /api/portal/agenda` e `/api/portal/historico` (alterados)

Cada vaga ganha `cache_descontado` (número: o desconto gravado) e `cache_desconto_previsto` (número:
o desconto previsto da vaga ainda Não paga; 0 quando não há). `cache_recebido` e `cache_a_receber`
passam a descontar o desconto **gravado**; o previsto não muda o "a receber". Os totais do histórico
acompanham.
