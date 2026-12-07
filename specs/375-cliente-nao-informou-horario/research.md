# Research — 375

## R1. Onde mora a marca

- **Decisão**: chave `horario_nao_informado: true` no corpo de `POST /api/orcamento/calcular`, repetida no
  `quote` e no `snapshot` **só quando marcada**. Sem coluna nova.
- **Motivo**: o `form_snapshot` já é o que o evento lê do orçamento (`snapshot_do_orcamento`) e o que o
  "Recalcular" reabre. Chave ausente = orçamento de hoje, byte a byte (FR-008); os gabaritos de paridade da
  309 e da 313 continuam valendo.
- **Alternativas**: coluna em `orcamento_history` (migration para um booleano que só dois leitores usam);
  `event_time: "nao_informado"` como valor mágico (quebraria `_is_noturno`, o prefill e o PDF em silêncio).

## R2. Quem decide: a caixa vence o horário

- **Decisão**: com a marca (`is True`), `calculate_quote` zera `event_time` antes de qualquer uso. O snapshot
  grava `event_time: ""`.
- **Motivo**: o prefill do "Novo evento" lê `snap["event_time"]`; vazio ali é o que garante que o evento não
  nasce às 19:00 nem com horário inventado (FR-010), sem código novo no prefill além da marca.

## R3. Noturno do limite: fonte única em `teto_ops`

- **Decisão**: `teto_ops.noturno_do_teto(snapshot, inicio_evento) -> int`. Com a marca: R$ 50 se
  `inicio_evento.hour >= 19`, senão 0 (sem início, 0). Sem a marca: a regra de hoje, pelo `event_time` do
  snapshot. `_compute_performer_caches` ganha `inicio_evento: datetime | None = None` e troca o bloco
  inline por essa chamada.
- **Quem passa o início**: criação (`routes.py`, `event.start_at`), vínculo 273
  (`aplicar_equipe_do_orcamento`), recálculo por tipo (`recalcular_tetos_pelo_tipo`). O prefill não passa
  (ainda não há evento): com a marca, os cachês informativos saem sem noturno; a criação recalcula.
- **Alternativa rejeitada**: reescrever `snapshot["event_time"]` com o horário do evento antes de chamar a
  função. Esconde a regra em três chamadores e muda o comportamento de orçamento sem a marca.

## R4. O horário muda depois: ajuste por diferença, não recálculo

- **Decisão**: `teto_ops.recalcular_tetos_pelo_horario(event, inicio_antigo)` só age quando o evento tem
  orçamento com a marca, não está cancelado e o início cruzou as 19h. Para cada vaga que casa com um item do
  orçamento, o limite sobe ou desce a **diferença** entre o item calculado à noite e de dia (R$ 50 para
  personagem avulso e coordenador; 0 para produto com noturno embutido, técnico e maquiador).
- **Motivo**: o `cache_cap` gravado depende do caminho. Pode ter sido refeito por troca de tipo (339, com o
  "show" forçado) e é da duração do dia da criação. Recalcular do zero pelo horário mudaria o limite por
  motivos que não são o horário (duração é assunto da 373). A parcela de noturno não escala com a duração nem
  muda com o show, então a diferença é a mesma em qualquer caminho.
- **Nota do limite**: se o limite novo é igual ao da conta canônica (o caso comum), grava a nota canônica;
  senão acrescenta à nota existente " · noturno R$ 50 (início às 19h ou depois)" ou
  " · sem noturno R$ 50 (início antes das 19h)".
- **Alternativa rejeitada**: recalcular como a troca de tipo (`_snapshot_com_show(tipo == SHOW)`). Evento CORP
  com personagens de show perderia o teto de show só por mudar de horário.
- **Casamento vaga × item**: a regra da 339 (personagem por nome normalizado, cada item serve uma vaga;
  coordenadores na ordem) sai de dentro de `recalcular_tetos_pelo_tipo` para `_casar_vagas`, usada pelos dois.
  `verify_339.py` confere que a extração não mudou o recálculo por tipo.

## R5. Onde o ajuste é chamado

- `event_ops.update_event_core` e `update_event_basics`: depois de `_reconciliar_pelo_titulo` (que dá flush e
  recarrega `event.roles`) e antes do log e do commit. O aviso entra em `warnings`.
- `routes.sync_events`, ramo do evento existente: logo depois de `event.start_at = start_at`. Sem aviso de
  tela; o histórico registra com autor "Sistema".
- Troca de tipo e de horário no mesmo salvar: o ajuste roda antes do commit e `recalcular_tetos_pelo_tipo`
  roda depois, já com o início novo. O resultado final é o da conta por tipo no horário novo.
- **Sem notificação nova** (premissa da spec): o cachê de quem está escalado não muda sozinho; o histórico e
  o aviso a quem editou registram a mudança.

## R6. Janela de deploy (bundle novo, servidor antigo)

- **Decisão**: o servidor devolve `quote.horario_nao_informado: true` quando aplicou a marca. Se a tela mandou
  a caixa e a resposta não traz a chave, mostra um alerta e desabilita "Salvar".
- **Motivo**: o servidor antigo ignora a chave e devolveria o preço sem noturno, com a tela dizendo que cobrou.

## Textos (constituição §XV, app interno)

| Onde | Texto |
|---|---|
| Caixa da calculadora | Cliente não informou o horário |
| Ajuda sob a caixa (marcada) | O adicional noturno entra no preço. A proposta sai sem horário. |
| Detalhe da linha "Adicional noturno" na memória | `N pessoa(s) × R$ 50,00 · horário não informado pela cliente` |
| Alerta da janela de deploy | O servidor não aplicou o adicional noturno sem horário — recarregue a página. (mesma frase dos alertas de produto, coral e desconto que já estão na tela) |
| "Novo evento", sob o horário | A cliente não informou o horário no orçamento. Informe o horário combinado: o adicional noturno só entra no limite de cachê se o evento começar às 19h ou depois. |
| Aviso a quem editou (sobe) | O evento passou a começar às 19h ou depois: o limite de cachê das vagas subiu com o adicional noturno. O cachê de quem já está escalado não foi alterado. |
| Aviso a quem editou (desce) | O evento passou a começar antes das 19h: o limite de cachê das vagas desceu sem o adicional noturno. O cachê de quem já está escalado não foi alterado. |
| Histórico do evento | Horário de início passou para 19h30: limites de cachê recalculados com o adicional noturno: Luke R$ 300,00 → R$ 350,00; Coordenador R$ 150,00 → R$ 200,00. |

A mensagem para a cliente não ganha texto: só perde a linha "• Horário" (o resto é texto assinado pelo dono).
