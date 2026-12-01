# Pesquisa — feature 368

## 1. Onde o cachê e a pessoa da vaga são escritos

| Porta | Arquivo | Muda valor | Muda pessoa | Exclui vaga | Mexe na situação hoje |
|---|---|---|---|---|---|
| Card do Casting (`POST /api/roles/<id>/assign`) e handler Jinja legado | `casting_ops.assign_role` | sim | sim (troca/tira) | não | **sempre `nao_pago` quando há talento** (linha `role.payment_status = "nao_pago"`) |
| "Remover vaga" do card (`DELETE /api/roles/<id>`) | `casting_ops.delete_role` | — | — | sim | — |
| "Editar tudo" (`PATCH /api/events/<id>`) | `event_ops._reconcile_characters` + `casting_ops.aplicar_cache_do_formulario` (356) | sim (só quem vê cachê) | sim (pré-escala) | sim (personagem que saiu) | **nunca** — trocar a pessoa de vaga No banco deixa quem entra "No banco" |
| "Editar tudo", coordenador | `_reconcile_characters` (bloco do coordenador) | não | sim | não | nunca |
| Adicionar vaga | `casting_ops.add_role` | vaga nova nasce Não pago | — | — | não dispara (não há pagamento anterior) |
| Sync do Google | `calendar/routes.py` | não | não | só vaga **sem** talento (339) | não dispara |
| Ensaio "🟧 ENSAIO" no sync | `calendar/routes.py` | — | — | todas | fora de escopo (ensaio não tem cachê na Planilha) |
| Saída de SHOW | `event_ops` (vaga do técnico de som) | — | — | sim | fora de escopo (spec) |
| "Excluir" na Planilha | `financeiro_write` em massa | — | — | sim | fora de escopo: é o próprio Financeiro |

**Decisão**: instrumentar as quatro primeiras linhas. **Por quê**: são as portas da equipe que mudam o
que foi ao banco sem o Financeiro saber; as outras ou não tocam vaga com pagamento ou são o próprio
Financeiro.

## 2. Reset da situação no `assign_role`

Hoje: `if role.talent_id and not presenca: role.payment_status = "nao_pago"` em todo salvamento — a
pendência que a rodada de 23/11 ("todo Salvar do card volta a vaga para A pagar") deixou para o dono.

**Decisão**: só volta para Não pago quando `role.talent_id != old_talent_id` (pessoa nova). Mesma regra
passa a valer no "Editar tudo" (que hoje nunca volta). **Alternativa rejeitada**: manter o reset e só
avisar — contraria a decisão do dono ("continua No banco").

## 3. Rastro: tabela própria × colunas na vaga

**Decisão**: tabela `alteracoes_de_cache`, uma linha por mudança. **Por quê**: (a) a vaga pode ser
excluída e o rastro precisa sobreviver (FK `ON DELETE SET NULL` + nomes em texto); (b) duas mudanças
seguidas antes da conferência (390 → 890 → 700) precisam das duas linhas para o histórico e da primeira
para "o que estava no banco"; (c) quem conferiu e quando é por alteração. **Alternativa rejeitada**:
colunas `valor_no_banco`/`alterado_em` na `event_roles` — perde a exclusão e o histórico, e a troca de
pessoa apagaria o rastro.

## 4. Aviso no sino

**Decisão**: `kind = "cache.alterado_depois_do_banco"`, destinatários Superadmin, **explícitos sem o
autor** (`_sem_o_autor` já existe), `dedupe_key = f"{kind}:{alteracao.id}"`, `entidade =
("alteracao_de_cache", id)`, `link_path = /financeiro/pagamentos?mes=AAAA-MM` (mês do evento; a lista do
alto aparece em qualquer mês). `severity = "urgent"` quando a situação era No banco (o dinheiro ainda
pode ser segurado), `"info"` quando era Pago. Regime A da 272: dentro da transação da mudança.
Ao conferir, `marcar_lidas_por_entidade("alteracao_de_cache", id)` apaga o ponto do sino dos outros.

## 5. Como a frase chega a quem salvou

**Decisão**: pelo `warnings` que `_event_detail_json(event, warnings)` já devolve (339). O
`assign_role` ganha `avisos: list[str] | None` (mesmo padrão de `add_role`/`delete_role`); o
`api_assign_role` passa a lista; `useAssignRole` ganha `onAvisos` como `useDeleteRole`. No "Editar
tudo" a frase entra no `warnings` que a tela já mostra em banner. Uma frase por gravação, mesmo com
várias vagas: "Este pagamento já estava no banco." vira "2 pagamentos já estavam no banco." quando há
mais de um.

## 6. Planilha

**Decisão**: o endpoint `GET /api/financeiro/pagamentos` ganha `alteracoes_pendentes` (lista, todos os
meses, mais recente primeiro) e, em cada item `type == "cache"` com pendência, `alteracao = {era_valor,
era_pessoa, situacao, desde, quantidade}` — `era_*` da pendência mais antiga da vaga. Anexado no endpoint
depois de `_build_payment_items` e dos atrasados (mesma função `anotar_itens`), sem tocar o builder que o
Jinja e o CSV também usam. **Alternativa rejeitada**: endpoint separado só para a lista — duas
requisições para a mesma tela e risco de a marca e a lista divergirem.

## 7. Concorrência na conferência

**Decisão**: `UPDATE … SET conferido_em, conferido_por WHERE id = :id AND conferido_em IS NULL`; 0 linhas
→ 409 `ja_conferida` (a tela recarrega). Quem conferiu primeiro fica.

## 8. Valor comparado

Compara `Decimal` gravado antes × gravado depois (depois do teto e do `parse_brl`), nunca o texto
digitado. `None` e `0` são diferentes só se um deles é `None` e o outro > 0 — "sem valor" → "R$ 0,00" não
é alteração de dinheiro; tratar `None` como 0 na comparação.
