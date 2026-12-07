# Pesquisa — 376

Cada item: decisão, por quê, o que foi descartado. Lido no código em 07/12/2026.

## R-1. Onde a batida decide que precisa de motivo

**Decisão**: em `ponto_ops.bater`, depois de `_conferir_local` e antes de `_gravar_batida`, só para
`tipo in (entrada, saida)` e `evento is None`. A comparação é uma função pura nova,
`ponto_calculo.fora_do_horario(ctx, tipo, quando, limite_min)`, que usa `janela_prevista(ctx)` (o
`_janela_prevista` de hoje, tornado público).

**Por quê**: a ordem "local primeiro" mantém a tentativa fora do local guardada (FR-006) e evita pedir
motivo a quem nem pode bater. `janela_prevista` já desloca a entrada e a saída pela ausência de trecho
aceita, então a regra do motivo e a tolerância do saldo leem o mesmo previsto (FR-003).

**Descartado**: a tela decidir sozinha (relógio do celular não é fonte; o servidor é); um endpoint de
"consulta antes de bater" (duas idas para toda batida, e a resposta envelhece em segundos).

## R-2. Como a recusa chega à tela

**Decisão**: `RhRecusa(…, status=409, codigo="justificativa_obrigatoria", previsto="17:00",
agora="16:00", diferenca_min=60, sentido="antes")`, **sem** `PontoTentativa`: a recusa é levantada
direto, nunca por `ponto_ops._recusar`, que é quem grava a tentativa. A tela guarda a posição já lida,
abre o pedido do motivo e reenvia a mesma batida com `justificativa`. Motivo longo demais é erro de
campo 400 (`erros.campo`), como todo erro de campo do RH.

**Por quê**: é o formato das recusas da 363 (`json_recusa_rh` repassa os extras); a tentativa existe
para provar que a pessoa tentou bater no lugar errado, o que não é o caso.

**Detalhe**: a diferença é contada em minutos cheios, com a hora do servidor truncada no minuto
(16:45:59 a 15 minutos das 17:00 não pede). Pede quando `diferença > limite`.

## R-3. Onde o motivo mora

**Decisão**: coluna nova `ponto_marcacoes.justificativa` (texto, nula).

**Por quê**: `motivo` já é o motivo do **ajuste** e sai no payload como `ajuste.motivo` só quando
`origem == "ajuste"`. Reusar a coluna misturaria dois significados e quebraria quem lê o ajuste.

**Descartado**: tabela à parte (um para um com a marcação, sem ciclo de vida próprio).

## R-4. Como o RH vê

**Decisão**: a batida com `justificativa` e `revista_em IS NULL` entra em `_a_rever` com o motivo
`fora_do_horario`. O item da pendência leva a lista `justificativas` (marcação, tipo, hora, texto,
previsto, diferença, sentido), calculada na leitura. "Marcar como vista" é o `marcar_revista` que já
existe. Entra no dia seguinte: `pendencias()` lê até ontem (regra 7 da 363, "hoje nunca é pendência"),
e a 376 não muda isso; no mesmo dia o motivo já vem na marcação, no mês da pessoa.

**Por quê**: as pendências do RH são calculadas, nunca gravadas (invariante da 363). O mecanismo de
"vista" já existe e já tem botão. Um motivo de cobertura ou de evento (férias, evento cancelado)
continua vindo na frente; a lista de justificativas acompanha de qualquer forma.

**Descartado**: fluxo aceitar/recusar (fora de escopo, decidido na spec); aviso no celular do RH a cada
batida justificada (ruído; a pendência conta no painel).

## R-5. O limite

**Decisão**: `site_settings.ponto_justificar_apos_min`, inteiro, `NOT NULL DEFAULT 15`, de 5 a 120.
Leitura por `ponto_ops.limite_da_justificativa()`; escrita por `cadastro_ops.definir_regras`.

**Por quê**: mesmo desenho dos raios da sede (`ponto_raio_sede_m`). 5 é o piso porque abaixo disso a
regra brigaria com a tolerância de marcação (`TOLERANCIA_MARCACAO_MIN = 5`).

## R-6. Quais lembretes são devidos (função pura)

**Decisão**: `lembrete_ops.devidos(ctx, agora, *, hora_almoco, janela_min)` devolve os tipos devidos
agora, a partir do `Contexto` do dia:

| Tipo | Devido em | Condição |
|---|---|---|
| `entrada` | entrada prevista (`janela_prevista`) | nenhuma batida no dia; dia não eventual |
| `almoco` | `hora_almoco` do dia | em expediente; `intervalo_min > 0`; sem saída para o almoço; `hora_almoco` dentro da janela prevista |
| `almoco_volta` | saída para o almoço batida + `intervalo_min` | em almoço; `intervalo_min > 0` |
| `saida` | saída prevista | em expediente |

Nenhum é devido com cobertura (férias, sem expediente, ausência aceita de dia inteiro) nem sem previsto.
Devido agora = `devido_em <= agora < devido_em + janela_min` (20). O corte "dia com evento na escala"
do lembrete de saída fica no ciclo, porque depende da agenda e a função é pura.

**Por quê**: reusa `Contexto`, `janela_prevista` e `situacao_de_hoje`; a tabela inteira é testável sem
banco (cenário 12 do verify).

## R-7. Não mandar duas vezes

**Decisão**: tabela `ponto_lembretes (user_id, dia, tipo, enviado_em)` com `UNIQUE (user_id, dia,
tipo)`. O ciclo faz `INSERT … ON CONFLICT DO NOTHING RETURNING id`; só quem inseriu manda. A reserva é
comitada antes da entrega, e a entrega da passada é uma chamada só a `push_ops.despachar_varios` (a 332
não quer uma thread por aviso). O aviso vai com prazo de 20 minutos no serviço de avisos
(`K.LEMBRETE_TTL_S`), não as 24 horas das Conversas: celular desligado não recebe lembrete velho.

**Por quê**: o `render.yaml` pede três workers do gunicorn e a rotina pode rodar em mais de um
processo; o código não conta com rodar numa cópia só (como a varredura do
WhatsApp, que reclama linha a linha). A restrição única é a trava; não precisa de lock de ciclo.
Lembrete reservado cujo envio falha se perde, como todo aviso da 332 ("aviso que se perde num deploy
não volta").

**Descartado**: lock consultivo do Postgres (some com a conexão, e não deixa registro do que saiu);
agendador externo (cron do Render: outro serviço para manter).

## R-8. A thread

**Decisão**: `_start_ponto_lembretes(app)` em `app/__init__.py`, atrás de `MANTO_SEM_THREADS`, no
padrão de `_start_whatsapp_sweep`: não sobe no processo pai do reloader, dorme 75 s antes da primeira
passada, laço de 60 s com `try/except` que só registra. Cada passada abre `app.app_context()` e fecha a
sessão.

**Por quê**: o `startCommand` roda `flask db upgrade && python seed.py` sem `MANTO_SEM_THREADS`; nesses
processos a tabela ainda pode não existir, e eles terminam antes de 75 s. O ciclo sai cedo, sem tocar o
banco, quando o push está parado (sem chaves ou travado no local).

## R-9. A quem o aparelho pertence

**Decisão**: `Aviso` ganha `publico` (`"conversas"` por padrão, `"ponto"` nos lembretes) e `ttl_s`
(o prazo no serviço de avisos; vazio = as 24 horas de hoje).
`push_ops._aparelhos` filtra pelo público: Conversas = `e_da_equipe` (como hoje); ponto = pessoa ativa
e com acesso. `app/api/push.py::_negado` passa a aceitar `pode_conversas(user) or bate_ponto(user)`.

**Por quê**: a 332 fechou o aparelho a quem atende as Conversas porque o aviso leva nome e trecho de
cliente. Esse cuidado continua: o filtro por público roda no envio, então um aparelho do Figurino nunca
recebe aviso de conversa, mesmo que alguém o enderece por engano (cenário 19).

**Preferência da pessoa**: `users.ponto_lembretes` (booleano, `DEFAULT TRUE`). Desligar não remove o
aparelho (quem atende as Conversas segue recebendo os avisos de lá). O "Sair" continua removendo o
aparelho, como na 332; ao entrar de novo a oferta volta.

**Na tela**: "Agora não" guarda a escolha no aparelho (`localStorage`), sem prazo. A oferta aparece no
cartão do ponto (Início e "Meu ponto"); os estados sem ação e "Desativar lembretes" só em "Meu ponto".

## R-10. Textos (Princípio XV, app interno)

- Recusa da API: "Informe o motivo da batida fora do horário."
- Campo: "O motivo pode ter até 500 caracteres."
- Pedido do motivo (título): "Entrada antes do horário" · "Entrada depois do horário" · "Saída antes
  do horário" · "Saída depois do horário".
- Corpo: "Sua saída está prevista para as 17:00 e agora são 16:00. Informe o motivo para registrar a
  batida."
- Campo: rótulo "Motivo", exemplo "Ex.: consulta médica, combinado com o RH". Botões: "Cancelar" e o
  verbo da batida ("Bater saída").
- Mês: "Motivo: …" sob a batida; "Almoço não batido: 1h descontada."
- Pendência do RH: "Batida fora do horário" e, por batida, "Saída às 15:00, 1h antes do previsto
  (16:00)" seguido do motivo entre aspas; botão "Marcar como vista".
- Lembretes: "Receba um lembrete na hora de bater o ponto" / "O celular avisa na entrada, no almoço e
  na saída." / "Ativar lembretes" / "Agora não" / "Lembretes ativados neste aparelho." / "Desativar
  lembretes" / "Lembretes desativados." / "O navegador bloqueou as notificações. Libere nas
  configurações do navegador para receber os lembretes." / "No iPhone, os lembretes funcionam com a
  Plataforma na Tela de Início. Toque em Compartilhar, depois em Adicionar à Tela de Início, e abra por
  lá." / "Este navegador não recebe lembretes."
- Notificações: "Hora de bater o ponto" + "Sua entrada está prevista para as 08:00." · "Vai almoçar?"
  + "Bata a saída para o almoço antes de sair." · "Voltou do almoço?" + "Bata a volta do almoço." ·
  "Hora de bater a saída" + "Sua saída está prevista para as 16:00."
- Configuração do RH: seção "Regras do ponto", com a linha de ajuda "Entrada ou saída na sede com
  diferença maior que este limite para o horário previsto só é registrada com o motivo."; "Pedir o
  motivo acima de (minutos)"; "Lembrete do almoço às"; "Salvar regras"; "Regras salvas."
  Erros de campo: "Informe um número de 5 a 120." e "Informe a hora do lembrete, como 12:00."
- Falha ao ligar ou desligar: "Não foi possível ativar os lembretes. Tente novamente." e "Não foi
  possível desativar os lembretes. Tente novamente."
- Pedido do motivo sem os dados do previsto (resposta incompleta): título "Entrada fora do horário" ou
  "Saída fora do horário" e corpo "Informe o motivo para registrar a batida."
- Diferença em minutos: o formato do ajudante `horas()` que o app já usa ("1h", "1h15", "20 min").
- Textos de reserva, que a tela e a rotina não chegam a provocar: "Escolha ligar ou desligar os
  lembretes." (o `PUT /api/ponto/lembretes` sem `ligado` booleano) e "Bata a entrada." / "Bata a
  saída." (lembrete sem o horário previsto).

**Urgência do lembrete**: alta (`URGENCIA_MENSAGEM`). Com a urgência normal o celular em economia de
bateria pode segurar o aviso além do prazo de 20 minutos, e o serviço de avisos o descarta.

## R-11. O que NÃO muda

O cálculo do saldo, a tolerância, o corte do almoço, a semana ao vivo, o pedido de ajuste, o ponto no
evento, os avisos das Conversas e o service worker (`/sw.js` já abre o `link` do aviso e cai em
`/conversas` só quando o link falta).
