# Pesquisa — Feature 395 (Busca geral)

Levantamento feito no código da `main` (`1938d997`) em 18/12/2026.

## R1 — Onde mora a regra de quem vê o quê

**Decisão**: um registro de fontes em `app/busca/`, cada fonte com o seu portão e com as colunas
pesquisáveis escolhidas conforme o leitor. A coluna que a pessoa não vê não entra no SQL.

**Por quê**: o FR-010 (só casa por campo visível) é uma regra de segurança. Filtrar depois da
consulta deixa a contagem e o tempo de resposta revelarem o que foi cortado; decidir na montagem da
consulta não deixa rastro. E num lugar só a regra se audita com uma leitura.

**Alternativas descartadas**: (a) chamar os `search_*` de cada módulo e juntar: eles têm regras de
texto diferentes, a de evento casa por cliente para qualquer papel, e várias não têm portão próprio (o
portão está na view); (b) uma visão ou tabela de índice no banco: exige migration, gatilho ou tarefa
de reindexação, e o volume não pede (R2).

## R2 — Banco: índice, extensão, texto completo

**Decisão**: `LIKE` com `translate(lower(col))`, sem índice, sem `unaccent`, sem `pg_trgm`.

**Por quê**: medido no espelho local: 6.251 clientes, 297 talentos, 1.576 pré-contratos, 2.484
orçamentos, cerca de 600 fichas e poucos milhares de eventos. Varredura sequencial dessas tabelas
leva poucos milissegundos. As extensões `unaccent` e `pg_trgm` existem no Postgres mas não estão
instaladas em produção (`pg_extension` só tem `plpgsql`), e instalar é migration e mudança de
operação. O cenário 34 do verify mede; se não fechar em 300 ms, o caminho é uma coluna normalizada
por tabela (como `figurino_sheets.character_name_norm` e `fornecedores.nome_normalizado` já fazem),
numa feature própria.

**Alternativas descartadas**: `tsvector` (stemming em português atrapalha nome próprio e não casa
pedaço de palavra); `pg_trgm` com GIN (útil a partir de centenas de milhares de linhas).

## R3 — Várias palavras e número

**Decisão**: cada palavra casa em qualquer coluna pesquisável do registro, todas juntas por `AND`.
Palavra só de dígitos com 4 ou mais também casa em coluna de telefone e documento, comparada só pelos
dígitos. Termo sem letra vale ainda inteiro, só em dígitos.

**Por quê**: é o que deixa "prado mariana", "frozen vila mariana" e "11 98888" funcionarem sem a
pessoa pensar em campo. O piso de 4 dígitos evita que "22" traga todo telefone com 22.

**Alternativa descartada**: frase inteira contígua (o que as buscas de hoje fazem): "mariana prado"
não encontra "Mariana de Almeida Prado".

## R4 — Data e número do evento

**Decisão**: reutilizar `event_ops._search_date` para o formato de data; `#?\d{1,9}` vira número de
evento. Termo que é data busca **só** por data nos eventos (como hoje, para "07/11" não casar
telefone por acaso) e não consulta os outros tipos que não têm data. Pré-contratos usam `event_date`.

**Por quê**: paridade com a Agenda (feature 336), que a equipe já conhece.

## R5 — "Ver como"

**Decisão**: a busca segue o papel efetivo, pela mesma regra de `_role_flags`
(`app/api/agenda_read.py:202`): Superadmin real com `session["impersonate_role"]` vale só pelo papel
simulado.

**Por quê**: o dono usa o "Ver como" para ver o que a equipe vê. O efetivo é sempre subconjunto do
real, então nunca amplia. Não existe função única de papel efetivo no backend (quatro cópias);
`app/busca/acesso.py` não cria a quinta cópia da regra espalhada: é a primeira que devolve um objeto
reutilizável, e a dívida de unificar as outras fica registrada no `docs/05`.

**Consequência conhecida**: com "Ver como Comercial", o destino `/conversas?c=` abre, porque o gate
de Conversas olha o papel real (Superadmin). Para a fonte, `usa_conversas` usa o efetivo e os canais
ligados; o resultado é coerente com o menu, que também esconde Conversas pelo efetivo.

## R6 — Revendedor EducaManto

**Decisão**: `"/api/busca"` entra em `_REVENDEDOR_ALLOWED_API` (`app/__init__.py:85`). As fontes
barram quem é só revendedor (`leitor.so_revendedor`), menos Eventos.

**Por quê**: sem a entrada, o guard devolve `redirect("/agenda")`, o front recebe o HTML da SPA com
200 e a busca quebra em silêncio para esse perfil. Eventos ele já lê por `/api/agenda` e
`/api/events`.

## R7 — A camada no shell: uma só, para celular e computador

**Decisão**: a camada "Buscar" do `AppLayout` (385) passa a servir os dois tamanhos: tela cheia
abaixo de `lg`, painel central em `lg`. Continua sempre montada e `inert` quando fechada.

**Por quê**: o foco dentro do gesto (iOS) já está resolvido ali, e Ctrl+K no desktop precisa do mesmo
`abrirBusca`. Um `Dialog` do Radix para o desktop duplicaria estado, foco e fechamento.

**Cuidado**: a camada não usa `react-remove-scroll`; quem rola é a lista dentro dela
(`overflow-y-auto` com `overscroll-contain`), então o dedo rola no celular (`docs/00` §6, item 16 vale
para painel sobre o Radix, que não é o caso).

**Alternativa descartada**: `cmdk` ou outra biblioteca de paleta de comando. O pacote não tem, e a
lista com `aria-activedescendant` são poucas dezenas de linhas (o `Combobox` do `@manto/ui` já faz
igual).

## R8 — Telas no cliente, o resto no servidor

**Decisão**: o grupo Telas continua vindo de `linhasDoMenu(user)` no navegador; o servidor não
conhece o menu.

**Por quê**: o menu é configuração do front (`SECTIONS`), já filtrada pelo que `/api/auth/me`
informa. Responde na hora, sem rede, e continua funcionando se a API falhar. Não é RBAC decidido no
cliente: é a mesma visibilidade de menu que já existe, e nenhuma tela dá dado sem a API autorizar.

`buscarNoMenu` passa a aceitar várias palavras (todas têm de casar) e devolve a qualidade de cada
linha na escala 0 a 3, para o grupo entrar na mesma ordenação. Para uma palavra só, o resultado é o
mesmo de hoje (cenário 20).

## R9 — Espelho para o verify

**Decisão**: banco `manto_395`, restaurado do dump noturno `backups/manto_2026-12-18_0200.dump`, com
a URL em `C:\tmp\mp395\.local-db-url` (ignorado pelo git).

**Por quê**: o `manto_local` está em `d334b2c4e6f8` (CRM, sem push). Receita do `pg_attver`:
`pg_restore --no-owner --no-privileges -f d.sql`, tirar as linhas `SET (pg_attver=`, `psql -f`.

## R10 — Recentes e privacidade

**Decisão**: `localStorage`, chave por usuário, até 8 itens, só do que foi **aberto**. Filtrados pelos
`tipos` que o servidor devolve na hora; fora com "Ver como"; apagados no logout.

**Por quê**: Recentes no servidor seria tabela nova e histórico de comportamento de cada pessoa
(FR-015 diz que o digitado não se guarda). No aparelho, o risco é o nome de uma cliente ficar visível
para quem perdeu o papel ou para quem pega o celular já logado: o filtro por `tipos` cobre o primeiro
caso, e o segundo é o mesmo risco de qualquer tela aberta.

## R11 — Destinos e "Ver todos"

| Tipo | Destino | Lista que aceita o termo no endereço |
|---|---|---|
| Eventos | `/events/<id>` | `/agenda?q=` (já aceita) |
| Clientes | `/clientes/<id>` | `/clientes?q=` (**passa a ler**, nesta feature) |
| Talentos | `/talents/<id>` | `/talents?q=` (já aceita) |
| Figurinos | `/figurinos/<id>/edit` para Figurino e Superadmin; `/figurinos?q=<personagem>` para os demais | `/figurinos?q=` (**passa a ler**) |
| Orçamentos | `/orcamento/<id>` | não aceita → "e mais N" |
| Pré-contratos | `/formularios?resposta=<id>` | não aceita → "e mais N" |
| Conversas | `/conversas?c=<id>` | `/conversas?busca=` (já aceita) |
| Temas | `/admin/catalogo/<id>/editar` | `/admin/catalogo?q=` (já aceita) |
| Fornecedores | `/gastos/fornecedores?busca=<nome>` | a própria |
| Usuários | `/admin/usuarios/<id>` | não aceita → "e mais N" |
| Pedidos de figurino | `/figurinos/producao/<id>` | não aceita → "e mais N" |

Ficha de figurino não tem tela de leitura; por isso quem não edita cai na lista filtrada. Peça do
Acervo 3D não tem endereço próprio e ficou fora de escopo.

## R12 — O que a linha mostra de cada tipo

Só campos que o módulo já mostra a todo mundo que recebe o tipo: evento com título, início, local e
número (o resumo `serialize_event_summary` já manda isso a todos); cliente com nome, telefone formatado
e e-mail; talento com nome, nome artístico e foto do rosto; ficha com personagem, foto e tags;
orçamento com cliente, local, data e quem fez; pré-contrato com contato, telefone e data do evento;
conversa com nome do perfil, telefone e canal; tema com nome e situação; fornecedor com nome;
usuário com nome e e-mail; pedido com título e situação. Nenhum valor em dinheiro, CPF, PIX ou
salário. Quando o registro casa por um campo que a linha não mostra (CPF, CNPJ), a linha leva um
`motivo` curto ("pelo CPF").

## Achados que ficam fora desta entrega (vão para o `docs/05`)

1. `/api/agenda/search` deixa quem não vê cliente encontrar a festa pelo nome ou telefone da cliente
   (`event_ops.search_events` casa por cliente para qualquer papel; `agenda.py:74-83` só esvazia os
   campos) e decide pelo papel real.
2. `talent_ops` devolve `history.items[].cache_value` e `total_earned` na ficha do talento para
   qualquer logado, enquanto o detalhe do evento corta o cachê por papel.
3. Sete buscas usam `ILIKE` cru, sem tirar acento e sem escapar `%` e `_`.
4. Quatro cópias da regra de papel efetivo.
