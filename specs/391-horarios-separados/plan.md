# Plano — Feature 391, Horários separados

**Spec**: [spec.md](spec.md) · **Branch**: `391-horarios-separados` · **Migration**: nenhuma

## Abordagem

O orçamento com turnos continua sendo um orçamento de quatro colunas, só que com **as quatro iguais** e `valor_unico`
ligado (decisão: [nota](../../docs/decisoes/2026-12-18-horarios-separados-valor-unico.md)). Assim tudo o que hoje
escolhe uma duração (Novo evento, BV, dedução de duração, vínculo 273) recebe o mesmo número em qualquer escolha de
1 a 4h, sem mudar uma linha desses leitores. O limite das vagas segue a mesma ideia: as quatro chaves `cache_Nh` com o
valor das horas da pessoa.

| Peça | Arquivo | O que faz |
|---|---|---|
| Leitura dos turnos | `app/orcamento/turnos.py` (novo, puro) | valida, horas cobradas (a cheia de cima), período, textos |
| Venda | `app/orcamento/quote_ops.py` | cachê e markup por pessoa; coordenador/técnico pelo período; colunas iguais; mensagem; snapshot; `preco_na_duracao` > 4h = `None` |
| Limite e prefill | `app/calendar/routes.py` | `_compute_performer_caches` achata por pessoa; `_turnos_do_prefill` |
| PDF | `app/orcamento/pdf.py` | rótulo do valor único do servidor |
| Calculadora | `TurnosCard.tsx` (novo), `PerformersEditor.tsx`, `OrcamentoCalculadoraPage.tsx`, `lib/orcamento.ts` | card, turno por personagem, campos que somem |
| Resultado salvo e Novo evento | `OrcamentoResultadoPage.tsx`, `EventCreatePage.tsx`, `lib/eventCreate.ts` | rótulo; fim, duração e descrição |

## Constituição

- I (fonte única): a leitura dos turnos mora em `turnos.py`; a venda e o limite usam a mesma.
- V (dinheiro): o núcleo segue em `float` com `round(x, 2)`, como o resto da `calculate_quote` (paridade).
- VIII (verify): `verify_391.py` com paridade contra a `main` e duas recusas que DEVEM falhar.
- XV (texto): rótulos curtos no tom interno; a proposta ao cliente diz o horário de cada personagem.

## Complexidade (exceções)

| Exceção | Por quê |
|---|---|
| Espelho próprio `manto_391` (dump de 18/12) em vez do `manto_local` | o `manto_local` compartilhado está parado em 20/10, sem as colunas novas da tabela de preços |
