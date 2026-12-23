# RH: jornada, ponto, ausência e férias — regras de negócio

> **Origem:** `docs/04_GUIA_DE_DOMINIOS.md` §6.1, escrito pela feature 363 e trazido para cá no lote de
> 01/12/2026, quando a 359 chegou à `main`, com o texto original. Quem cita "`docs/04` §6.1" fala desta nota.
>
> Fluxos, invariantes e armadilhas do domínio. Schema e endpoints: [docs/01](../01_SISTEMA_E_BANCO.md);
> telas: [docs/02](../02_MAPA_DE_PAGINAS_E_UX.md); por que foi assim: [decisões](../decisoes/README.md)
> e o [docs/03](../03_HISTORICO_MUTACOES.md). Arquitetura (§0), núcleo do backend (§7) e frontend
> (§8) continuam no [docs/04](../04_GUIA_DE_DOMINIOS.md).

## 6.1 RH: jornada, ponto, ausência e férias (feature 363)

**Onde mora.** `app/rh/`: `ponto_calculo.py` (o dia, puro), `ponto_ops.py` (bater, pedir e decidir ajuste, corrigir),
`jornada_ops.py`, `ausencia_ops.py`, `ferias_ops.py`, `cadastro_ops.py` (pessoa, sede, dias sem expediente),
`apuracao.py` e `rh_leitura.py` (o banco entregue ao cálculo, uma consulta por tabela), `acesso.py`, `geo.py`,
`relogio.py`, `constantes.py`; desde a 376, `lembrete_ops.py` (os lembretes do ponto no celular). Rotas: `ponto_*` é
sempre "eu"; `rh_*` é sempre o Superadmin.

**Fluxos.**

1. **Ligar o ponto de uma pessoa.** O RH define a sede (ponto e raios, em `site_settings`) e cadastra a jornada.
   Sem sede ninguém bate na sede; sem jornada vigente a pessoa não vê o ponto. A feature nasce inerte e liga
   pessoa a pessoa, sem variável de ambiente.
2. **Bater.** O navegador lê a posição dentro do toque e manda `{tipo, lat, lng, precisao_m}`. O servidor carimba a
   hora (`relogio.agora()`), decide o dia, confere a ordem e o local. Recusa por localização ou por horário do
   evento grava `ponto_tentativas`, comita e responde 409 com `codigo`. Nada vira marcação fora do local. Desde a
   376, a entrada e a saída na sede também conferem o horário (fluxo 7); essa recusa não grava tentativa.
3. **Pedir ajuste.** É o único caminho de quem foi barrado ou esqueceu. O RH vê o pedido ao lado das tentativas
   do dia e decide; aceito, nasce a marcação de `origem="ajuste"`. O RH também lança batida direto, sempre como
   ajuste, com motivo.
4. **Ausência.** A pessoa avisa (tipo, dia ou período ou trecho, motivo, atestado). O RH aceita (abona) ou recusa.
5. **Ponto no evento.** Quem tem a ficha de artista ligada (`users.talent_id`) e está na escala de um evento do
   dia bate entrada ou saída no local do evento, dentro da janela de horário.
6. **Férias.** O RH informa início na empresa e dias por ano, lança período tirado, desconta falta e ajusta saldo.
7. **Batida fora do horário pede o motivo** (376, [decisão](../decisoes/2026-12-07-batida-fora-do-horario-pede-motivo.md)).
   A pessoa toca em "Bater entrada" ou "Bater saída" longe do previsto do dia. O servidor confere o local e, se
   ela está no lugar certo, compara a hora com o previsto. Passou do limite e não veio motivo: recusa 409
   `justificativa_obrigatoria` com o previsto, a hora de agora, a diferença e o sentido. A tela abre o pedido do
   motivo e reenvia a mesma batida, com a posição já lida e o texto. A batida entra com o motivo guardado em
   `ponto_marcacoes.justificativa`. A partir do dia seguinte ela aparece nas pendências do RH como "Batida fora do
   horário", até o RH tocar em "Marcar como vista". Se o motivo não convencer, o RH conversa com a pessoa ou usa o
   que já tem (anular, ajustar). Não há aceitar nem recusar justificativa.
8. **Lembretes no celular** (376, [decisão](../decisoes/2026-12-07-lembrete-do-ponto-por-rotina-de-minuto.md)).
   Depois do "Entendi" do aviso da localização, o cartão do ponto oferece "Ativar lembretes". A permissão de
   notificação é pedida dentro do toque e o aparelho é registrado em `push_assinaturas` (o mesmo Web Push da 332).
   Uma rotina de fundo roda a cada minuto, vê que lembretes estão devidos para cada pessoa e manda. Tocar na
   notificação abre "Meu ponto". A pessoa desliga em "Meu ponto" ("Desativar lembretes").
9. **Folga lançada pelo RH e quem está fora na agenda** (396). O RH lança uma folga combinada direto na ficha da
   pessoa (aba Ausências): é uma ausência `combinada` que já nasce `aceita`, decidida pelo RH, sem aviso no sino,
   com as mesmas regras de data da ausência avisada, e recusada sobre período de férias. Abona o dia e **não**
   consome férias; folga que desconta é período de férias. A agenda do Superadmin mostra quem está fora: período de
   férias vivo, ausência aceita de dia inteiro (a `falta` mantida não entra; ausência de trecho também não) e dia sem
   expediente. A leitura nunca leva o motivo da ausência.

**Invariantes.**

- **A hora é do servidor, em São Paulo.** Nenhum corpo de batida aceita hora. Todo o domínio lê
  `relogio.agora()`, nunca `now_sp()` direto, para o verify poder trocar o relógio.
- **Quem decide dentro ou fora do local é o servidor** (`ponto_ops._conferir_local`), nesta ordem: sem posição →
  imprecisa (`precisao_m > raio`) → fora do local (`distancia_m > raio`). A posição da sede não vai ao navegador
  de quem bate.
- **O saldo e as pendências não são gravados.** São sempre recalculados por `ponto_calculo.calcular_dia` a partir
  de jornada, marcações vivas, ausências, férias e dias sem expediente. Não crie coluna de saldo.
- **O dia da marcação é gravado** (`ponto_marcacoes.dia`), não derivado da hora: a saída depois da meia-noite
  pertence ao dia da entrada aberta (antes das 6h), e a batida no evento pertence ao dia em que o evento começa.
- **Correção nunca apaga.** Ajuste sobre batida existente anula a antiga (`anulada_*`) e aponta para ela
  (`substitui_id`). A idempotência do toque duplo é o índice parcial único das marcações vivas.
- **Dia de evento** (entrada ou saída vinculada a evento, com entrada e saída marcadas): jornada cumprida, saldo
  zero, e os minutos além do horário contratual ficam em "em evento", fora do saldo e sem virar hora extra. É a
  regra da casa: o evento é pago por cachê.
- **Almoço.** Batido, conta o intervalo real. Não batido, desconta o previsto só de quem ficou mais de 4 horas
  entre a entrada e a saída. Bater o almoço continua opcional, mas o desconto deixou de ser silencioso (376): o
  dia fechado diz "Almoço não batido: 1h descontada." no mês da pessoa e no mês que o RH vê
  (`almoco_descontado_min`, zero com almoço batido, dia aberto ou dia de evento). A conta não mudou. O lembrete
  do almoço (abaixo) existe para esse caso ficar raro.
- **Tolerância.** Entrada e saída a até 5 minutos do previsto, com saldo de até 10 minutos, zeram o saldo do dia.
- **A semana ao vivo.** O resumo da semana conta o atraso de hoje antes da saída: o dia aberto é projetado como
  se a pessoa saísse no horário previsto (ou agora, se já passou), pelo mesmo `calcular_dia`. A hora de saída que
  zera a semana é procurada minuto a minuto por esse cálculo (`ponto_calculo.saida_para_zerar`), nunca por
  fórmula à parte: assim tolerância e almoço não divergem. Em almoço não há projeção. Cada semana (segunda a
  domingo) começa do zero; não existe banco de horas entre semanas. A hora sugerida para fechar a semana não é
  licença para sair nela (376): se ela fica mais longe do previsto do que o limite do motivo, a saída pede o
  motivo como qualquer outra. Compensar dentro do limite segue sem pergunta.
- **Falta** é dia de jornada, passado, sem marcação e sem cobertura (férias, ausência aceita, dia sem
  expediente). Hoje nunca é falta. A pendência some quando o RH mantém a falta (ausência `tipo="falta"`, já
  `recusada`), desconta das férias, ou lança a batida.
- **Dia eventual** (363b, [decisão](../decisoes/2026-12-01-dia-eventual-na-jornada.md)): o dia da jornada
  marcado "Nem toda semana" (`"eventual": true` no `dias_json`; os dois sábados por mês da Lucimara e do Ruan)
  aceita batida, mas só cobra o previsto quando há batida. Sem batida é folga em qualquer tempo (passado, hoje,
  futuro): nunca falta, nunca pendência, previsto zero. Fica fora da carga semanal. Para o RH esse dia sem
  batida é "Sem jornada hoje"; para a pessoa, a entrada segue disponível. Ninguém confere quantos dias
  eventuais a pessoa trabalhou no mês: é leitura do RH.
- **Jornada que começa depois** aparece na lista da equipe com `comeca_em` ("a partir de DD/MM/AAAA"); a pessoa
  só vê o ponto quando a data chega (`acesso.bate_ponto`).
- **Escala do evento**: critério único em `ponto_ops._filtro_da_escala` (vaga da pessoa, convite não recusado,
  evento não cancelado, não é ensaio), usado na lista do dia, na batida, no pedido e na decisão do RH. Recusar o
  convite não limpa `talent_id`, por isso o filtro por `invite_status`.
- **O ponto só lê a agenda.** Nenhum `*_ops` do RH escreve em `calendar_events` ou `event_roles`. Evento cancelado
  ou pessoa tirada da escala depois da batida vira "batida a rever" (calculado), não some.
- **Férias em dias corridos**, direito por ano completo desde `admitido_em`; os lançamentos levam o sinal e a
  remoção é lógica. Só o RH lança.
- **Atestado** fica em `uploads/atestados` e só abre para o dono da ausência e para o RH (404 para os demais). O
  aviso do sino não leva o motivo da ausência.
- **Os gates leem o papel real.** O "Ver como" não muda de quem é o ponto e não abre nem fecha o RH.
- **O motivo da batida fora do horário** (376, fluxo 7):
  - **Limite.** Pede o motivo quando a diferença para o previsto é **maior** que o limite; igual ao limite não
    pede. O limite é do RH (`site_settings.ponto_justificar_apos_min`, 15 por padrão, de 5 a 120) e vale para as
    batidas seguintes: as já registradas não mudam. Abaixo de 5 a regra brigaria com a tolerância de marcação.
  - **Quatro sentidos.** Entrada antes, entrada depois, saída antes, saída depois.
  - **O previsto é o do cálculo do dia** (`ponto_calculo.janela_prevista`), já deslocado pela ausência de trecho
    aceita: quem tem ausência aceita das 9h às 11h e chega às 11h05 não está fora do horário. No dia "Nem toda
    semana" vale o horário cadastrado para aquele dia.
  - **O que fica de fora.** Saída para o almoço e volta, batida no evento (tem janela própria), pedido de ajuste e
    ajuste do RH (já têm motivo próprio), e batida em dia coberto (férias, dia sem expediente, ausência aceita de
    dia inteiro), que já vira "batida a rever" pelo motivo da cobertura.
  - **Ordem.** Primeiro o local (sem posição, imprecisa, fora do local: a recusa e a tentativa de sempre), depois o
    motivo. Sem jornada no dia, a recusa de jornada vem antes de qualquer pergunta.
  - **A recusa não vira tentativa.** A tentativa prova que a pessoa tentou bater no lugar errado; aqui ela está no
    lugar certo e só falta escrever.
  - **Quem decide é o servidor, no minuto em que a batida chega** (hora truncada no minuto). Pedido às 16:44 e
    enviado às 16:46, já dentro do limite, entra sem guardar o motivo. Motivo enviado sem necessidade nunca é
    guardado. Motivo só com espaços não vale; até 500 caracteres, conferidos só quando o motivo é exigido. O toque
    duplo devolve a batida que já existe, com ou sem motivo no segundo envio.
  - **O RH lê, não aprova.** A batida com motivo e ainda não vista é "batida a rever" com o motivo
    `fora_do_horario`, calculada como toda pendência. Entra só a partir do dia seguinte (hoje nunca é pendência);
    no mesmo dia o motivo já aparece no mês da pessoa. "Marcar como vista" é a mesma marca de "revista" (uma só por
    batida). Motivo de cobertura ou de evento cancelado vem na frente; a lista dos motivos escritos acompanha.
  - **Quem lê o motivo:** a própria pessoa e o RH. Ninguém mais.
- **Os lembretes do ponto** (376, fluxo 8):
  - **Quatro tipos, no máximo um de cada por pessoa por dia:**
    - entrada: na entrada prevista, se não há nenhuma batida no dia;
    - almoço: no horário do lembrete do almoço (do RH, 12:00 por padrão, um só para todos), se a pessoa está em
      expediente, a jornada do dia tem intervalo, o almoço não foi batido e o horário cai dentro do expediente
      previsto;
    - volta do almoço: na saída para o almoço batida mais o intervalo previsto, se a volta não foi batida;
    - saída: na saída prevista, se a pessoa está em expediente (em almoço não recebe).
  - **Janela e prazo de 20 minutos.** O lembrete sai entre a hora devida e 20 minutos depois; passado isso é
    descartado. O serviço de avisos guarda o lembrete pelos mesmos 20 minutos, não pelas 24 horas das Conversas:
    lembrete da entrada à tarde só atrapalha. Servidor fora do ar das 7:55 às 8:10 ainda manda o das 8:00; às
    8:30, não.
  - **Coberturas.** Férias, dia sem expediente e ausência aceita de dia inteiro: nenhum lembrete. Dia "Nem toda
    semana": sem lembrete de entrada. Jornada sem intervalo: sem almoço e sem volta.
  - **Dia de evento.** Quem está na escala de um evento do dia não recebe o lembrete de saída: a saída é no
    evento.
  - **Reserva única.** Cada lembrete é reservado numa linha de `ponto_lembretes` (`UNIQUE (user_id, dia, tipo)`)
    antes de sair, e só quem conseguiu inserir manda. Lembrete reservado cujo envio falhou não é reenviado. A
    falha do envio nunca impede uma batida nem derruba a rotina.
  - **Quem recebe.** Pessoa ativa, com acesso, com jornada vigente no dia, com os lembretes ligados e com pelo
    menos um aparelho registrado. Pessoa desativada não recebe, mesmo com aparelho.
  - **Preferência da pessoa × aparelho.** "Quero os lembretes" é da pessoa (`users.ponto_lembretes`, ligado por
    padrão: quem registra o aparelho recebe). Desligar grava só a preferência: o aparelho continua registrado e os
    outros avisos dele seguem chegando. "Agora não" é do aparelho (fica no navegador, sem prazo).
  - **"Sair" remove o aparelho** (regra da 332, vale para todos os avisos). Quem sai do sistema deixa de receber os
    lembretes até entrar e ativar de novo.
  - **Sem envio configurado** (sem as chaves de aviso, ou no ambiente local), nada sai e a tela não oferece os
    lembretes.
- **O aviso no celular tem público** (376, [decisão](../decisoes/2026-12-07-aviso-no-celular-tem-publico.md)).
  O aparelho pode ser de quem atende as Conversas ou de quem tem jornada; o filtro de quem recebe roda na
  entrega, pelo público do aviso. O aviso de conversa só chega a quem atende as Conversas; o lembrete do ponto
  chega à pessoa ativa. Um aparelho do Figurino nunca recebe aviso de conversa. Aviso novo de outro domínio
  declara o seu público; sem declarar, é das Conversas.

**Armadilhas.**

- `User.roles` é carregado por junção externa: `FOR UPDATE` sobre `User.query` quebra no Postgres. Trave só o id
  (`jornada_ops.travar_pessoa`).
- A consulta ao mapa (`maps.coordenadas_do_endereco`) é guardada em `evento_posicoes` e vale enquanto o endereço
  não muda; "não achou" é reconsultado depois de 24 horas. `GET /api/ponto/meu` pode consultar o mapa (e comita o
  cache) na primeira vez que alguém escalado abre a tela no dia.
- O Browser pane não entrega localização: nele a batida sempre cai em `sem_localizacao`. A permissão do
  navegador se confere em aparelho de verdade.
- A recusa `justificativa_obrigatoria` é levantada direto (`RhRecusa`), nunca por `ponto_ops._recusar`: é o
  `_recusar` que grava a tentativa, e a recusa do motivo não pode virar tentativa.
- Erro de campo do RH é 400 (`app/rh/erros.py`), não 422: o motivo longo demais e os campos das regras do ponto
  voltam em `fields` com 400.
- Os lembretes não se conferem no espelho local: lá o envio fica travado (`WEB_PUSH_SUPPRESS`) e o verify dubla a
  entrega. A notificação de verdade só se vê em aparelho, e no iPhone só com o sistema na Tela de Início. Em
  produção os lembretes dependem das chaves de aviso da 332 estarem preenchidas.
- A rotina dos lembretes pode rodar em mais de um processo do gunicorn (o `render.yaml` pede três workers, e o
  código não conta com rodar numa cópia só). Quem segura o envio em dobro é a restrição
  única de `ponto_lembretes`, não um lock: não troque o `INSERT … ON CONFLICT DO NOTHING` por uma consulta antes
  de inserir.
- A rotina dos lembretes dorme antes da primeira passada e sai sem tocar o banco quando o envio está parado: os
  processos curtos do `startCommand` (`flask db upgrade`, `seed.py`) rodam sem `MANTO_SEM_THREADS` e podem ainda
  não ter a tabela.
- `ponto_lembretes` não tem retenção: quatro linhas por pessoa por dia (dívida 272 no
  [docs/05](../05_DIVIDA_TECNICA.md)).
