---
data: 2026-12-06
situacao: vigente
feature: "375"
dominio: agenda
---

# Cliente sem horário paga o noturno; o limite de cachê segue o horário real do evento

## Contexto

Quando a cliente não informava o horário da festa, a Comercial digitava 19:00 na calculadora de
propósito, para cobrar o adicional noturno (R$ 50 por artista e coordenador, somado depois do
markup). O dono confirmou em 06/12/2026 que a cobrança é intencional e pediu um botão para fazer
isso às claras. O truque tinha dois efeitos que ninguém queria:

- a mensagem para a cliente saía com "• Horário: 19h00", um horário que ela nunca disse;
- o limite de cachê das vagas era calculado pelo horário do orçamento (`snapshot["event_time"]`), e
  não pelo do evento: festa às 14h vendida "às 19h" dava R$ 50 a mais de limite a cada vaga.

## Decisão

- A calculadora tem a caixa "Cliente não informou o horário". Marcada, o adicional noturno é
  cobrado sem horário e o orçamento grava a marca `horario_nao_informado: true` no `form_snapshot`
  (só quando marcada), sem horário nenhum. Não há coluna nova.
- Em orçamento com a marca, o noturno do limite de cachê é decidido pelo **início real do evento**
  (`CalendarEvent.start_at`, 19h ou depois), numa fonte só: `teto_ops.noturno_do_teto`. Evento de
  dia: a sobra fica com a Manto; venda e comissão seguem sobre o valor cheio. Orçamento sem a marca
  continua pela regra antiga (horário do orçamento); nada é retroativo.
- Quando o início cruza as 19h depois de o evento existir, o limite é ajustado **pela diferença** do
  noturno (`teto_ops.recalcular_tetos_pelo_horario`), não recalculado do zero. O cachê de quem está
  escalado e o limite autorizado pelo Superadmin não mudam (regra da 339).

## Alternativas descartadas

- **Coluna booleana em `orcamento_history`** — migration para um dado que só dois leitores usam e que
  o `form_snapshot` já carrega até o evento e até o "Recalcular".
- **Valor mágico em `event_time`** (`"nao_informado"`) — quebraria em silêncio `_is_noturno`, o
  prefill do Novo evento e o PDF, que tratam o campo como hora.
- **Reescrever o `event_time` do snapshot com o horário do evento** antes de calcular o limite —
  esconde a regra em três chamadores e muda o comportamento de orçamento sem a marca.
- **Recalcular o limite do zero quando o horário muda** (como a troca de tipo da 339) — o limite
  gravado depende do caminho (troca de tipo com o "show" forçado, duração do dia da criação); um
  recálculo pelo horário mudaria o limite por motivos que não são o horário. A parcela do noturno
  não escala com a duração nem muda com o show, então a diferença é a mesma em qualquer caminho.
- **Aplicar a regra nova a todo orçamento** — mexeria no limite de eventos já vendidos pelo truque
  do "19:00". O dono pediu que nada fosse retroativo.

## Consequências

- O limite de uma vaga pode mudar sozinho quando alguém mexe no horário do evento (plataforma ou
  Google Agenda). Fica registrado no histórico do evento e, na plataforma, num aviso a quem editou.
  Não há aviso pelo sino ao Casting (premissa da spec; pergunta aberta ao dono).
- `_compute_performer_caches` ganhou o parâmetro `inicio_evento`. Quem chamar a função para um
  evento que existe e não passar o início calcula o limite **sem** o noturno em orçamento com a
  marca. Chamadores de hoje: criação, vínculo 273, recálculo por tipo e o ajuste pelo horário.
- "19h" e "R$ 50" existem em dois lugares: na venda (`quote_ops`) e no limite (`teto_ops`). Mudar um
  sem o outro desalinha preço e limite (dívida registrada no `docs/05`).
- Só a calculadora de eventos (React) tem a caixa. EducaManto e a loja virtual não usam noturno.

## Fontes

- `docs/03`, entrada 375.
- `specs/375-cliente-nao-informou-horario/spec.md` e `research.md` (R1 a R6).
- `app/calendar/teto_ops.py` (`noturno_do_teto`, `recalcular_tetos_pelo_horario`) e
  `app/orcamento/quote_ops.py` (`calculate_quote`), na branch `375-cliente-nao-informou-horario`.
