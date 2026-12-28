# Contrato da API — Feature 401

Erros no envelope de `json_error`. Leitura: Superadmin, Casting e Financeiro. Escrita: Superadmin pelo papel real
(403 para os outros). `limite`, `tabela`, `venda` e `elenco` só saem para o Superadmin.

| Método e rota | Corpo | Resposta |
|---|---|---|
| `GET /api/financeiro/valores-fechados` | | `{pode_editar, pacotes: [{id, nome, inicio, fim, data_pagamento, pessoas, total, situacao}]}` |
| `POST /api/financeiro/valores-fechados` | `{nome, inicio, fim, data_pagamento?}` | 201 + detalhe |
| `GET /api/financeiro/valores-fechados/<id>` | | detalhe |
| `PATCH /api/financeiro/valores-fechados/<id>` | os mesmos campos | detalhe |
| `DELETE /api/financeiro/valores-fechados/<id>` | | `{ok}`; 409 `no_banco` |
| `POST /api/financeiro/valores-fechados/<id>/pessoas` | `{talent_id, valor, observacao?, vagas}` | 201 + detalhe |
| `PATCH …/pessoas/<pid>` | `{valor?, observacao?, vagas?, divisao?}` | detalhe |
| `DELETE …/pessoas/<pid>` | | detalhe; 409 `no_banco` |

`vagas`: lista de `{role_id}` (vaga vazia ou dela) ou `{event_id, funcao}` (cria vaga de apoio). `divisao`:
`{role_id: valor}` que some o valor fechado, ou `null` para voltar à automática.

**Detalhe**: `{id, nome, inicio, fim, data_pagamento, pode_editar, resumo: {total, eventos, tabela?, venda?, elenco?},
pessoas: [{id, talent_id, nome, foto, sem_pix, valor, observacao, situacao, data_pagamento, divisao_manual, soma,
pago_a_mais, vagas: [{role_id, event_id, titulo, inicio, funcao, parte, limite, cancelado, criada}]}], eventos: [{id,
titulo, inicio, local, vagas: [{role_id, funcao, apoio, talent_id, talento, cache, pessoa_id, outro_pacote,
situacao}]}], avisos: [str]}`. `elenco` é a soma dos cachês dos eventos cobertos (com os de quem está fora do
pacote); a tela mostra `venda - elenco` como "Venda menos cachês".

| Código | Quando |
|---|---|
| 400 `fields` | nome, período, valor, pessoa ou vagas inválidos; ficha ainda não aprovada; divisão que não soma |
| 409 `ja_no_pacote` | a pessoa já está neste pacote |
| 409 `vaga_ocupada` | a vaga tem outra pessoa ou está em outro pacote |
| 409 `no_banco` | vaga No banco ou Paga; excluir ou mudar casas de quem já foi ao banco |
| 409 `valor_fechado` | mudar cachê ou situação de vaga coberta por outra porta |
| 409 `valor_mudou` | marcar o item na Planilha com `valor_esperado` diferente do atual |

**Planilha** (`GET /api/financeiro/pagamentos`): item `type: "valor_fechado"`, `id` da pessoa no pacote, `event_title`
com o nome do pacote, `sublabel` com a quantidade de eventos e a observação, `valor_fechado: {pacote_id, valor,
observacao, eventos: [{event_id, titulo, data, funcao}]}`, `role_descontos: [{id, desconto_esperado}]` quando há
desconto previsto. `set-status` recebe `item_type: "valor_fechado"`, `valor_esperado` (o bruto que a tela mostrou) e
`role_descontos`; o lote recebe `fechados: [{id, valor_esperado, role_descontos}]`.

**Vaga** (`_serialize_role`): `valor_fechado: {pacote_id, nome} | null`, para todos. **Portal** (`_role_summary`):
`valor_fechado: {id, nome, valor, observacao, eventos, situacao, recebido, a_receber, descontado, desconto_previsto}`; os campos de cachê da vaga saem zerados.
