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
`relogio.py`, `constantes.py`. Rotas: `ponto_*` é sempre "eu"; `rh_*` é sempre o Superadmin.

**Fluxos.**

1. **Ligar o ponto de uma pessoa.** O RH define a sede (ponto e raios, em `site_settings`) e cadastra a jornada.
   Sem sede ninguém bate na sede; sem jornada vigente a pessoa não vê o ponto. A feature nasce inerte e liga
   pessoa a pessoa, sem variável de ambiente.
2. **Bater.** O navegador lê a posição dentro do toque e manda `{tipo, lat, lng, precisao_m}`. O servidor carimba a
   hora (`relogio.agora()`), decide o dia, confere a ordem e o local. Recusa por localização ou por horário do
   evento grava `ponto_tentativas`, comita e responde 409 com `codigo`. Nada vira marcação fora do local.
3. **Pedir ajuste.** É o único caminho de quem foi barrado ou esqueceu. O RH vê o pedido ao lado das tentativas
   do dia e decide; aceito, nasce a marcação de `origem="ajuste"`. O RH também lança batida direto, sempre como
   ajuste, com motivo.
4. **Ausência.** A pessoa avisa (tipo, dia ou período ou trecho, motivo, atestado). O RH aceita (abona) ou recusa.
5. **Ponto no evento.** Quem tem a ficha de artista ligada (`users.talent_id`) e está na escala de um evento do
   dia bate entrada ou saída no local do evento, dentro da janela de horário.
6. **Férias.** O RH informa início na empresa e dias por ano, lança período tirado, desconta falta e ajusta saldo.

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
  entre a entrada e a saída.
- **Tolerância.** Entrada e saída a até 5 minutos do previsto, com saldo de até 10 minutos, zeram o saldo do dia.
- **A semana ao vivo.** O resumo da semana conta o atraso de hoje antes da saída: o dia aberto é projetado como
  se a pessoa saísse no horário previsto (ou agora, se já passou), pelo mesmo `calcular_dia`. A hora de saída que
  zera a semana é procurada minuto a minuto por esse cálculo (`ponto_calculo.saida_para_zerar`), nunca por
  fórmula à parte: assim tolerância e almoço não divergem. Em almoço não há projeção. Cada semana (segunda a
  domingo) começa do zero; não existe banco de horas entre semanas.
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

**Armadilhas.**

- `User.roles` é carregado por junção externa: `FOR UPDATE` sobre `User.query` quebra no Postgres. Trave só o id
  (`jornada_ops.travar_pessoa`).
- A consulta ao mapa (`maps.coordenadas_do_endereco`) é guardada em `evento_posicoes` e vale enquanto o endereço
  não muda; "não achou" é reconsultado depois de 24 horas. `GET /api/ponto/meu` pode consultar o mapa (e comita o
  cache) na primeira vez que alguém escalado abre a tela no dia.
- O Browser pane não entrega localização: nele a batida sempre cai em `sem_localizacao`. A permissão do
  navegador se confere em aparelho de verdade.
