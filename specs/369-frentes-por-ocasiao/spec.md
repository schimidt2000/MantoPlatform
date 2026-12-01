# Feature 369 — Frentes por ocasião: infantil, 15 anos, casamento, corporativo, adulta, EducaManto e loja

**Branch**: `369-frentes-por-ocasiao` (da `main`) · **Created**: 2026-12-01 · **Status**: Pronto na branch ·
**Migration**: `f369a1b2c3d4` (troca de dados nas frentes: entra `quinze_anos`, `casamento` e `adulta`, sai
`social`; reversível) · **Nível**: 1 (feature: migration, regra de dois domínios — agenda e marketing)

**Input**: pedido do dono em 01/12/2026.

## O pedido, nas palavras do dono

> "Acho que precisamos revisar um pouco as frentes que decidimos: Festas infantil, Festa de 15 anos,
> Casamentos, Corporativos, Festas adultas. Acredito que isso seja mais aderente. Pq aí fica mais fácil de
> categorizar a frente de cada evento."
>
> "Dá para saber às vezes de onde é a festa pelo formulário. E sigo essa sua recomendação do que você faria.
> Adicione também EducaManto e Loja Virtual, claro."

As frentes de 16/11 (345) eram cinco: Corporativo, Social (15 anos e casamento), EducaManto, Festas e Loja
virtual. "Social" juntava duas clientes que não se parecem: a debutante e os noivos. "Festas" juntava o
aniversário de criança e a festa de adulto, como a de Halloween. A vendedora não tinha onde pôr a festa
adulta, e o painel media o custo por venda de públicos diferentes como se fossem um só.

O que a produção mostrou em 01/12, só em leitura:
- 7 eventos têm frente gravada (5 festas, 1 loja, 1 corporativo). Nenhum evento, peça ou proposta usa "social".
- As metas e a verba do ano estão vazias nas cinco frentes.
- O título do evento lista só personagens. Ele não diz a idade nem a ocasião.
- O formulário de pré-contrato pergunta a "Idade a Completar do Aniversariante". 212 eventos ligados a
  formulário têm essa idade, e 28 formulários de eventos corporativos são do tipo corporativo.

## Cenários e Verificação

### História 1 — A vendedora escolhe entre as sete frentes (P1) 🎯

Na aba Comercial, o seletor "Frente" mostra, nesta ordem: Festa infantil, Festa de 15 anos, Casamento,
Corporativo, Festa adulta, EducaManto e Loja virtual. "Social" some. As festas já marcadas como "Festas"
passam a aparecer como "Festa infantil", sem ninguém mexer.

**Aceite:**
1. Dado um evento sem frente, quando a vendedora salva a venda com "Festa adulta", então o evento fica com
   essa frente e o painel de marketing conta a venda nela (verify cenários 2 e 3).
2. Dado um pedido com a frente "social", então a API recusa com "Selecione uma frente da lista." (cenário 4,
   **deve falhar**).

### História 2 — O sistema sugere a frente pelo título e pelo formulário (P1)

A sugestão segue esta ordem; a primeira regra que vale decide:

1. Tipo ou título de EducaManto → EducaManto. Tipo `CORP` → Corporativo. Tipo `VM`/`VIRTUAL` → Loja virtual.
2. "15 anos" ou "debut" no título → Festa de 15 anos. "Casamento", "noiv" ou "bodas" → Casamento.
3. Formulário corporativo ligado ao evento → Corporativo.
4. Idade do aniversariante no formulário ligado: até 12 anos → Festa infantil; 15 → Festa de 15 anos; 18 ou
   mais → Festa adulta. Vale o primeiro número da resposta ("Chloe (6 anos), Lucca (4)" → 6). Havendo mais de
   um formulário ligado, vale o mais recente.
5. O resto → Festa infantil, **por exclusão**.

As regras 1 a 4 são sugestões **certas**: a aba Comercial já abre com a frente marcada, e a vendedora só
confere. A sugestão por exclusão não vem marcada: a vendedora escolhe. 13, 14, 16 e 17 anos caem por
exclusão, porque a festa de adolescente pode ser de qualquer jeito. A tela diz de onde veio a sugestão:
"sugerida pelo título" ou "sugerida pelo formulário".

**Aceite:**
1. Evento "(R&I) …" sem frente, com formulário de idade "4 anos" → Festa infantil, certa, pelo formulário
   (cenário 5).
2. Idade "15 anos" → Festa de 15 anos; "35" → Festa adulta; "16 anos" → Festa infantil por exclusão (cenário 5).
3. Formulário corporativo → Corporativo (cenário 5).
4. O título vence o formulário: "(R&I) … 15 ANOS" com formulário de 4 anos → Festa de 15 anos (cenário 5).
5. A frente gravada vence tudo (cenário 5).
6. A sugestão em SQL (painel) é igual à de Python em **todo** evento do banco (cenário 6).

### História 3 — O painel de marketing e as campanhas usam as sete frentes (P2)

O painel por frente, o calendário do ano, as metas e a verba mostram as sete. O nome da campanha continua
dizendo a frente pela primeira palavra: `FESTA` ou `INFANTIL` (infantil), `15ANOS`, `CASAMENTO`, `CORP`,
`ADULTO`, `EDU` e `LOJA`. As campanhas que já começam com `FESTA` seguem na festa infantil.

**Aceite:**
1. `frente_por_prefixo("15ANOS · Debutantes")` = `quinze_anos`; `"ADULTO Halloween"` = `adulta`;
   `"SOCIAL …"` = nenhuma (cenário 7).
2. O calendário do ano tem 12 meses para cada uma das sete frentes, e o foco de mês que era de "social" vai
   para 15 anos e casamento (cenário 1).

### Casos de borda

- Evento gravado como "social" antes da troca (não há em produção): a migration o deixa sem frente, e a
  sugestão refaz pelo título e pelo formulário.
- Peça, proposta ou correção de campanha com "social": a frente fica vazia (peça, proposta) ou a correção é
  apagada (a campanha volta a valer pelo nome).
- Formulário com idade sem número ("bebê", vazio) não sugere nada.
- Satélite (evento agrupado) responde com o principal, como na 348.
- Downgrade: 15 anos e casamento voltam para "social", festa adulta volta para "festas".

## Requisitos

### Requisitos funcionais

- **FR-001**: As frentes são sete, nesta ordem e com estes nomes: `festas` "Festa infantil", `quinze_anos`
  "Festa de 15 anos", `casamento` "Casamento", `corporativo` "Corporativo", `adulta` "Festa adulta",
  `educamanto` "EducaManto", `loja` "Loja virtual". `social` deixa de existir.
- **FR-002**: O slug `festas` fica (a frente infantil): as festas já gravadas e as campanhas `FESTA` não mudam.
- **FR-003**: A migration cria as três frentes novas, os 12 meses do calendário de cada uma (com o foco de
  "social" copiado para 15 anos e casamento), limpa as referências a "social" e apaga a frente "social".
- **FR-004**: A sugestão segue a ordem da História 2, igual em Python e em SQL.
- **FR-005**: A resposta da frente do evento diz a origem da sugestão (`titulo`, `formulario` ou nada), e a aba
  Comercial mostra "sugerida pelo título" ou "sugerida pelo formulário".
- **FR-006**: Prefixos de campanha: `FESTA`/`INFANTIL`, `15ANOS`, `CASAMENTO`, `CORP`, `ADULTO`, `EDU`, `LOJA`.
- **FR-007**: A criação do evento continua gravando só a sugestão certa **pelo título** (o formulário se liga
  depois; a sugestão por ele é lida na hora).

### Entidades

- `marketing_frentes`: linhas `quinze_anos`, `casamento`, `adulta` entram; `social` sai.
- `marketing_calendario`: 36 linhas novas; as 12 de `social` saem (cascade).
- `calendar_events.frente`, `marketing_posts.frente`, `marketing_propostas.frente`: "social" vira nulo.
- `marketing_campanha_frentes`: linhas "social" apagadas.
- Nenhuma coluna nova.

### RBAC

Nenhum endpoint novo. O bloco `venda` do detalhe do evento (`GET /api/events/<id>`, aba Comercial) ganha o
campo `frente.sugestao_origem`; o `PATCH /api/events/<id>/comercial` aceita as sete frentes. Os papéis não
mudam.

## Verificação (`verify_369.py`)

Arquivo: `specs/369-frentes-por-ocasiao/verify_369.py`, contra o espelho `manto_369` (dump noturno de 01/12,
exceção registrada no `plan.md`). Rede de saída bloqueada; tudo de teste leva `v369-`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | migration | sete frentes na ordem; sem `social`; 84 linhas no calendário; foco de social em 15 anos e casamento | não |
| 2 | aba Comercial salva "Festa adulta" | o evento grava `adulta`; conexão separada confere | não |
| 3 | painel conta a venda | `vendas_por_frente` põe a venda em `adulta` | não |
| 4 | frente "social" no corpo | 400 com "Selecione uma frente da lista." | **sim** |
| 5 | sugestão | idade 4/15/35/16, formulário corporativo, título vence formulário, gravada vence tudo, origem certa | não |
| 6 | Python = SQL | `frente_sql` e `frente_do_evento` iguais em todo evento principal do banco | não |
| 7 | prefixos | 15ANOS, CASAMENTO, ADULTO, INFANTIL, FESTA; SOCIAL não vale | não |
| 8 | limpeza | eventos, formulários e usuários `v369-` apagados | — |

Conferência de tela: aba Comercial de um evento (seletor com as sete, texto da sugestão) e o painel de
marketing (sete linhas), no Browser pane.

## Critérios de sucesso

- **SC-001**: A vendedora consegue marcar festa adulta, 15 anos e casamento separadamente.
- **SC-002**: Dos eventos ligados a formulário com idade, a maioria já abre com a frente marcada.
- **SC-003**: Nenhum número antigo do painel muda de lugar, salvo o que era "social" (não havia nenhum).

## Fora de escopo

- Perguntar a ocasião no formulário (campo novo "Tipo de festa"). Fica como sugestão ao dono.
- Gravar sozinha a frente sugerida pelo formulário.
- Renomear campanhas na Meta ou no Google.

## Docs a atualizar

`docs/01` (seed das frentes e campo `sugestao_origem`), `docs/02` (aba Comercial), `docs/03` (entrada),
`docs/regras-de-negocio/demais-dominios.md` (regra da frente), nota em `docs/decisoes/` (frentes por
ocasião e sugestão pelo formulário), skill `marketing-auditor` e agente `diretor-criativo` (frentes e prefixos).

Lidos antes desta spec: `docs/regras-de-negocio/demais-dominios.md` (invariante 45, frente da campanha) ·
spec 348 · `calendar/frente_ops.py`.

## Premissas

- "Festa infantil" vai até 12 anos; adulto é 18 ou mais; 13, 14, 16 e 17 ficam para a vendedora.
- O slug `festas` continua para não mexer nas festas gravadas nem nas campanhas `FESTA`.
- O teto de cada frente nova sai da margem mediana dela, como as outras (com poucas vendas, o dono edita).
