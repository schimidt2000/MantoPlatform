# 381 — A busca do catálogo acha o tema pelo personagem

**Branch**: `381-busca-por-personagem` (da `main`) · **Created**: 2026-12-08 · **Status**: Em produção (09/12/2026 ~23h26) ·
**Migration**: nenhuma · **Nível**: 2 (correção: ajuste pequeno num domínio, sem migration nem endpoint novo)

## O pedido

Em 08/12/2026 o dono relatou (mensagem ditada, com a transcrição corrigida): "quando eu faço uma pesquisa no catálogo, quando eu pesquisar gambá, por exemplo,
tem que aparecer o Bosque Encantado como sugestão, porque o gambá está dentro do Bosque Encantado. Isso deve
servir para qualquer um. Se eu pesquisar Elsa, aparece Frozen, porque a Elsa está dentro do Frozen."

A busca da vitrine (`/catalogo/`) só olhava o nome, as categorias e as tags do tema. O personagem só era achado
quando alguém tinha repetido o nome dele numa tag: "elsa" funcionava por causa das tags antigas do Frozen, e
"gambá" não devolvia nada, porque o Bosque Encantado não tem tag nenhuma.

## O que muda

- `GET /api/catalogo` (a grade geral) passa a devolver, em cada item, `personagens`: os nomes dos personagens
  **ativos** do tema, na ordem do elenco. Item sem elenco devolve lista vazia. O resto da resposta não muda.
- O campo só existe na grade geral, que é onde a busca roda. A lista de uma categoria e os relacionados do
  detalhe seguem sem ele: lá custaria uma consulta por item (invariante da feature 300) e ninguém lê.
- A busca da vitrine inclui os personagens no texto procurado, com a mesma regra de sempre: sem diferença de
  maiúscula nem de acento ("GAMBA" acha "Gambá").
- Quando o tema aparece por causa de um personagem, e não pelo próprio nome, o card diz qual: "✦ Com Gambá".
  Com mais de um personagem batendo: "✦ Com Elsa (Frozen 1) e mais 1". Sem isso a cliente vê o Bosque
  Encantado numa busca por "gambá" e não tem como saber que é ali que ele está.
- No React, `personagens` é opcional: durante o deploy o bundle novo pode conversar com o backend antigo.

## Verificação

`verify_381.py` no espelho `manto_381` (dump de produção de 08/12 02h, já em `f376a1b2c3d4`): 8/8.

1. O tema traz o elenco na ordem (`position`, depois `id`); item sem elenco traz lista vazia.
2. Personagem inativo não entra. (DEVE falhar)
3. Tema inativo não aparece na grade, nem pelo personagem. (DEVE falhar)
4. O resto do item não muda: as mesmas chaves de antes, mais `personagens`.
5. A grade continua carregando tudo de uma vez: 6 consultas para 484 itens (teto 10).
6. Categoria e relacionados seguem sem `personagens` e sem consulta por item.
7. Dado real: "Gambá" está em `personagens` do Bosque Encantado, que não tem tag.
8. Limpeza.

Mutação conferida: sem o filtro de ativo e sem o carregamento antecipado do elenco, os cenários 2 e 5 falham
(489 consultas).

Tela aberta a 375 px no espelho: "gambá" e "GAMBA" devolvem o Bosque Encantado com "✦ Com Gambá"; "elsa"
devolve Elsa (Frozen Fever), sem a linha (o nome já explica), Frozen com "✦ Com Elsa (Frozen 1) e mais 1" e
Frozen 2 com "✦ Com Elsa". Sem rolagem lateral. Typecheck das três SPAs e `ruff check` limpos.

## Fora de escopo

- Sugestões enquanto a pessoa digita (lista suspensa abaixo do campo): a grade já filtra a cada letra.
- Levar a cliente direto ao personagem dentro da página do tema.
- A busca interna de elenco (`/api/catalogo/elenco-busca`), que já enxerga os personagens.
- Tolerância a erro de digitação ("ganba").
