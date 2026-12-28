# Modelo de dados — Feature 401

## `valores_fechados` (o pacote)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | int, PK | |
| `nome` | varchar(80), não nulo | aparece na Planilha, no Portal e no Pix |
| `inicio`, `fim` | date, não nulos | `fim >= inicio`; até 62 dias; só sugere eventos |
| `data_pagamento` | date, nulo | nulo = último evento da pessoa |
| `criado_por`, `criado_por_nome`, `criado_em`, `atualizado_em` | | autoria |

## `valores_fechados_pessoas` (o combinado)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | int, PK | id do item na Planilha |
| `valor_fechado_id` | FK `valores_fechados`, CASCADE | |
| `talent_id` | FK `talents` | único por pacote |
| `valor` | numeric(10,2), CHECK > 0 | só muda por ato do Superadmin e pela hora extra (374) |
| `observacao` | varchar(300), nulo | a pessoa vê no Portal |
| `divisao_manual` | bool, padrão falso | verdadeiro = pesos são as partes atuais |
| `casas` | int, padrão 0 | quantas vagas ela tinha no último salvar; só serve ao aviso "tinha N vagas e agora tem M" |
| `autor_id`, `criado_em`, `atualizado_em` | | |

## `event_roles` (duas colunas)

| Coluna | Tipo | Regra |
|---|---|---|
| `valor_fechado_pessoa_id` | FK `valores_fechados_pessoas`, SET NULL, índice | a vaga é coberta |
| `valor_fechado_origem` | varchar(10), nulo | `criada`, `escalada` ou nulo |

## Invariantes

1. Para a pessoa sem nada no banco: soma dos `cache_value` das vagas cobertas em evento vivo = `valor`.
2. Vaga coberta tem `talent_id` igual ao da pessoa; senão ela sai do pacote no próximo resync.
3. As vagas de uma pessoa no pacote têm todas a mesma situação de pagamento.
4. Vaga de presença nunca é coberta.
