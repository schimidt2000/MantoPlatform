---
data: 2026-12-18
situacao: vigente
feature: "391"
dominio: agenda
---

# Horários separados viram um valor só, igual nas quatro colunas, e cada vaga leva o limite das horas dela

## Contexto

O cliente contrata personagens em horários diferentes (Grinch das 17h às 18h, Papai Noel das 18h às 19h) e o
coordenador fica o tempo todo. A calculadora tinha uma duração só para o evento inteiro: o evento #1596 (17/12/2026)
foi vendido pela coluna de 1 hora, a agenda mostrou só a primeira entrada e o coordenador, que ficou 2h30, teve
limite de 1 hora. A duração está em toda parte: as colunas `total_1h` … `total_4h` do orçamento, a escolha de
duração do Novo evento, o limite das vagas (`_compute_performer_caches` por chave `cache_Nh`), o BV
(`preco_na_duracao`) e a dedução de duração do vínculo.

Decisões do dono em 18/12/2026: cada personagem pelo markup das horas dele e o coordenador pelo do período; hora
quebrada conta a cheia de cima; um valor só na proposta; um evento só, com os turnos na descrição.

## Decisão

- O orçamento com turnos (`form_snapshot.turnos` + `performers[].turno`) grava **o mesmo número nas quatro
  colunas** e liga `valor_unico`. Qualquer duração de 1 a 4h que o evento escolher dá o mesmo preço, o mesmo BV e a
  mesma dedução; acima de 4h não há preço sugerido.
- O limite de cada vaga sai com **as quatro chaves iguais às horas da pessoa**: personagem pelas do turno,
  coordenador e técnico pelas do período. A chave que a criação e o vínculo escolhem pela duração do evento deixa de
  importar para esses orçamentos.
- A leitura dos turnos mora num lugar só (`app/orcamento/turnos.py`), usado pela venda, pelo limite e pelo
  pré-preenchimento. Sem turnos, tudo sai byte a byte como antes.

## Alternativas descartadas

- **Duração por personagem nas quatro colunas** (cada coluna = "o evento de N horas com o personagem fixo em h") —
  a proposta continuaria listando 1h a 4h, e o dono pediu um valor só.
- **Coluna nova no orçamento ou no evento para o período** — migration para um dado que o `form_snapshot` já leva
  até o evento; o início e o fim do período vão para o próprio evento na criação.
- **Partir em dois eventos** (como a comercial fez no #1534/1535) — dois coordenadores, duas vendas e a agenda
  quebrada; o dono escolheu um evento só.

## Consequências

- Quem ler `total_Nh` de um orçamento com turnos não deve tratar a diferença entre colunas como "preço por hora":
  elas são iguais de propósito. A régua acima de 4h não vale para esses orçamentos.
- Noturno (dono, 18/12): se algum turno começa às 19h ou depois, a cliente paga o adicional de todos e o limite de
  cada vaga o leva; o Casting decide se repassa ou se fica de sobra (`Turnos.tem_noturno`, usado pela venda e por
  `teto_ops.noturno_do_teto`).
- O horário de cada pessoa chega ao Casting no "perfil vendido" e na descrição do evento, não no convite.

## Fontes

- `docs/03`, entrada 391.
- `specs/391-horarios-separados/spec.md` · `app/orcamento/turnos.py` · `app/orcamento/quote_ops.py`
  (`calculate_quote`, `preco_na_duracao`) · `app/calendar/routes.py` (`_compute_performer_caches`,
  `_turnos_do_prefill`).
