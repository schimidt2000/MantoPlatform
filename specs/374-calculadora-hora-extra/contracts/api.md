# Contrato da API — 374

Erros no envelope de sempre: `{"error": {"message", "fields"?, "codigo"?, …}}`. Valores em número (BRL
sem máscara). Gates pelo **papel real**; o que cada um vê segue `_role_flags(user, impersonate)`.

## RBAC

| Endpoint | Papéis | Arquivo |
|---|---|---|
| `POST /api/events/<id>/hora-extra/calcular` | Casting, Comercial, Financeiro, Superadmin | `hora_extra_read.py` |
| `POST /api/events/<id>/hora-extra/elenco-confirmado` | Casting, Superadmin | `hora_extra_write.py` |
| `POST /api/events/<id>/hora-extra/aplicar` | Comercial, Superadmin | `hora_extra_write.py` |
| `POST /api/horas-extras/<id>/descartar` | Comercial, Superadmin | `hora_extra_write.py` |
| `POST /api/horas-extras/<id>/desfazer` | Comercial, Superadmin | `hora_extra_write.py` |
| `POST /api/orcamento/hora-extra/previa` | Superadmin | `hora_extra_read.py` |
| `GET /api/events/<id>` (chave `hora_extra`) | quem tem `show_casting` ou `show_comercial` | `agenda_read.py` |
| `POST /api/orcamento/settings` (chave `hora_extra`) | Superadmin (já é) | `orcamento_write.py` |

Outros papéis: 403 "Sem permissão". Evento inexistente: 404.

## `POST /api/events/<id>/hora-extra/calcular`

Não grava nada. Corpo: `{"minutos": 120, "role_ids": [11, 12]}` — `role_ids` são as vagas **marcadas**;
ausente = todas as que entram na conta.

200:

```json
{
  "minutos": 120,
  "tempo_label": "2h",
  "termino_atual": "2026-12-06T14:00:00",
  "termino_novo": "2026-12-06T16:00:00",
  "linhas": [
    {"role_id": 11, "personagem": "Luke", "pessoa": "Fulana", "funcao": "Ator cara-limpa (show)",
     "referencia": "tabela", "abaixo_da_tabela": false,
     "valor_hora": 100.0, "valor_a_mais": 200.0, "marcada": true,
     "situacao_pagamento": "nao_pago",
     "cache_atual": 350.0, "cache_novo": 550.0,
     "valor_hora_funcao": 100.0, "valor_funcao": 200.0}
  ],
  "fora": [{"role_id": 15, "personagem": "Maquiador", "pessoa": "Beltrana", "motivo": "Maquiagem não é cobrada por hora."}],
  "total_caches": 2120.0,
  "texto_elenco": "Hora extra · 2h a mais\n…",
  "assinatura": "9f3c…",
  "ja_no_banco": ["Fulana"],
  "cliente": {
    "total_funcoes": 2120.0, "markup": 1.5, "base": 3180.0,
    "com_nota": false, "imposto": 0.0, "valor": 3180.0,
    "venda_atual": 8349.0, "venda_nova": 11529.0,
    "mensagem": "Oi! Para estender o evento em 2h, o valor é R$ 3.180,00. …"
  }
}
```

- `referencia`: `tabela` (a vaga casou com um item do orçamento, ou é coordenador/técnico pela linha
  própria) ou `padrao_ator` (personagem que o orçamento não conhece: hora de ator).
- `abaixo_da_tabela`: a pessoa foi combinada abaixo da tabela e recebe pela hora de ator, menor que
  a da função. Vai para todos os papéis: é fato de cachê, e explica na tela por que duas pessoas na
  mesma função recebem horas diferentes.
- `cache_atual`/`cache_novo`: só com `show_casting`.
- `valor_hora_funcao`, `valor_funcao` e o bloco `cliente`: só com `show_comercial`. Para o Casting as
  chaves **não existem**.
- 400 `minutos` inválido (`fields.minutos`).
- 409 `codigo: "antes_do_dia"` — "A hora extra vale para pedido feito no dia do evento. Antes disso, a
  mudança de duração segue a tabela."
- 409 `codigo: "fora_do_escopo"` — com a frase do motivo (cancelado, grupo, EducaManto, sem valor de
  venda, produto de tabela, coral, ninguém escalado com cachê).

## `POST /api/events/<id>/hora-extra/elenco-confirmado`

Corpo: `{"minutos", "role_ids", "assinatura"}`. Guarda (ou regrava) a conta `aguardando` do evento e
avisa Comercial e Superadmins. Não muda venda, cachê nem horário.

200: o detalhe do evento (`serialize_event_detail`). 409 `conta_mudou` com `conta` (a resposta do
cálculo refeita) quando a assinatura não bate. 400 quando nenhuma pessoa está marcada. 409 dos mesmos
códigos do cálculo.

## `POST /api/events/<id>/hora-extra/aplicar`

Corpo: `{"minutos", "role_ids", "assinatura", "manter_termino": false}`. Grava tudo ou nada (ver
`data-model.md`). Se o evento tem conta `aguardando`, ela vira a aplicada.

200: o detalhe do evento, com `warnings` (lista de frases: cachê que já estava no banco, BV que
acompanhou, término que não foi ao Google). 409 `conta_mudou` (com `conta`), 409 `antes_do_dia` /
`fora_do_escopo`, 400 sem pessoa marcada.

## `POST /api/horas-extras/<id>/descartar`

Só de `aguardando`. 200: detalhe do evento. 409 `codigo: "situacao"` se já não está aguardando.

## `POST /api/horas-extras/<id>/desfazer`

Só de `aplicada`. 200: detalhe do evento, com `warnings`. 409 com `codigo`:

| `codigo` | Quando |
|---|---|
| `situacao` | já desfeita, ou nunca aplicada |
| `cache_no_banco` | alguma vaga da hora extra está No banco ou Paga (a mensagem diz quem) |
| `cache_mudou` | o cachê ou a pessoa de alguma vaga já não é o que a hora extra deixou (inclui hora extra mais nova por cima) |
| `acrescimo_mudou` | não existe mais a linha de acréscimo "Hora extra" daquele valor |
| `venda_mudou` | a venda ficou menor que o valor da hora extra |

## `GET /api/events/<id>` — chave `hora_extra`

Presente com `show_casting` ou `show_comercial`; ausente para os demais.

```json
"hora_extra": {
  "disponivel": true,
  "codigo": null,
  "motivo": null,
  "pode_confirmar_elenco": true,
  "pode_aplicar": false,
  "ve_cliente": false,
  "registros": [
    {"id": 3, "situacao": "aguardando", "situacao_label": "Aguardando a cliente",
     "minutos": 120, "tempo_label": "2h", "criado_em": "…",
     "confirmado_por": "Diogo", "confirmado_em": "…",
     "aplicado_por": null, "aplicado_em": null, "encerrado_por": null, "encerrado_em": null,
     "termino_antes": null, "termino_depois": null,
     "total_caches": 2120.0,
     "linhas": [{"role_id": 11, "personagem": "Luke", "pessoa": "Fulana", "funcao": "…", "valor_hora": 100.0, "valor_a_mais": 200.0}],
     "total_funcoes": 2120.0, "markup": 1.5, "ajuste": 1.0, "imposto": 0.0, "valor_cliente": 3180.0}
  ]
}
```

- `codigo`: `null`, `"antes_do_dia"` (a ação aparece e explica) ou `"fora_do_escopo"` (a ação não
  aparece).
- `total_funcoes`, `markup`, `ajuste`, `imposto`, `valor_cliente`: só com `show_comercial`.
- `pode_confirmar_elenco` e `pode_aplicar` seguem o "Ver como".

## `POST /api/orcamento/hora-extra/previa`

Corpo: `{"ajuste": 1.0, "markup": 1.5}`. 200:

```json
{"linhas": [{"funcao": "Ator de receptivo", "valor_hora": 80.0, "cliente_hora": 120.0}, …]}
```

Funções: ator de receptivo, ator de show, cantor de show, coordenador de receptivo, coordenador de show,
técnico de som. 400 por campo fora da faixa.

## `POST /api/orcamento/settings` — chave `hora_extra`

`{"hora_extra": {"ajuste": 1.0, "markup": 1.5}}`. Ausente mantém o salvo. Ajuste fora de 0,5–3,0 ou
markup fora de 1,0–3,0: 400 com `fields["hora_extra.ajuste"]` / `fields["hora_extra.markup"]`, nada
gravado.
