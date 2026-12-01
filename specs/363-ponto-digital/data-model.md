# Modelo de dados — Feature 363 (ponto, ausência e férias)

Tudo aditivo: nove tabelas novas, quatro colunas em `users`, quatro em `site_settings`. Nenhuma coluna
existente muda de tipo ou de sentido. `calendar_events` e `event_roles` não são tocadas: o ponto só as lê.

**Relógio.** Toda coluna de data e hora desta feature é **horário de parede de São Paulo** (`now_sp()`), como as
tabelas `virtual_*` e `notifications` (`docs/00` §6, itens 2 e 3). Nenhuma usa `utcnow`. O "dia" de uma marcação é
uma `Date` gravada, não derivada do instante, porque a saída depois da meia-noite pertence ao dia da entrada.

**Posição.** Latitude e longitude em `Numeric(9, 6)` (precisão de ~11 cm, sem erro de `float`). Distância e
precisão em metros inteiros.

## Colunas novas em tabelas existentes

### `users`

| Coluna | Tipo | Regra |
|---|---|---|
| `talent_id` | `Integer`, FK `talents.id` `ON DELETE SET NULL`, **UNIQUE**, nulo | A ficha de artista da mesma pessoa (FR-027). `UNIQUE` garante uma ficha por pessoa; vários `NULL` não colidem no Postgres. |
| `admitido_em` | `Date`, nulo | Data de início na empresa (FR-036). Base do direito a férias. |
| `ferias_dias_por_ano` | `Integer`, nulo | Dias de férias por ano completo (FR-036). `NULL` = sem controle de férias. |
| `ponto_ciencia_em` | `DateTime`, nulo | Quando a pessoa leu o aviso de coleta da localização (FR-010). |

### `site_settings` (singleton `id=1`)

| Coluna | Tipo | Regra |
|---|---|---|
| `ponto_sede_lat` / `ponto_sede_lng` | `Numeric(9, 6)`, nulo | Posição da sede (FR-004). Enquanto `NULL`, ninguém bate ponto na sede: a tela do RH pede a definição. |
| `ponto_raio_sede_m` | `Integer`, `server_default="300"` | Raio da sede. |
| `ponto_raio_evento_m` | `Integer`, `server_default="500"` | Raio do evento (FR-030). |

A sede é uma só (fora de escopo: mais de um local), e `SiteSetting` é onde a configuração do sistema já mora
(`manto_address` inclusive). Uma tabela nova para uma linha seria a segunda versão da mesma coisa (Princípio I).

## Tabelas novas

### `rh_jornadas` — `JornadaTrabalho`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id`, índice | |
| `inicio_em` | `Date`, não nulo | Primeiro dia em que vale. |
| `fim_em` | `Date`, nulo | Último dia em que vale. `NULL` = vigente. |
| `dias_json` | `Text`, não nulo | Lista por dia da semana: `[{"dia": 0, "entrada": "10:00", "saida": "17:00", "intervalo_min": 60}, …]`, `dia` de 0 (segunda) a 6 (domingo), só os dias trabalhados. Lida pela property tolerante `dias` (`docs/00` §6, item 11). |
| `criado_por` | FK `users.id` | |
| `created_at` | `DateTime` | |

- Índice parcial único `uq_rh_jornadas_vigente` em `(user_id) WHERE fim_em IS NULL`: uma vigente por pessoa.
- Vigências da mesma pessoa não se cruzam: conferido no núcleo, com a linha do usuário travada.
- Nova vigência a partir de D fecha a anterior em D−1 (FR-002). Jornada com dia já apurado não se edita: cria-se
  outra.
- Carga semanal = soma de `(saida − entrada − intervalo_min)` dos dias; calculada, nunca gravada (FR-001).

### `ponto_marcacoes` — `PontoMarcacao`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id` | De quem é. Sempre o usuário real da sessão na batida (FR-044). |
| `dia` | `Date`, não nulo | Dia do ponto a que pertence. |
| `tipo` | `String(20)` | `entrada` · `almoco_saida` · `almoco_volta` · `saida` |
| `marcado_em` | `DateTime`, não nulo | Hora do sistema na batida; hora informada, no ajuste. |
| `origem` | `String(10)` | `batida` (a própria pessoa, com localização) · `ajuste` (decisão do RH) |
| `lat` / `lng` | `Numeric(9, 6)`, nulo | Posição lida. `NULL` no ajuste. |
| `precisao_m` / `distancia_m` | `Integer`, nulo | Precisão informada pelo aparelho; distância até o local esperado. |
| `event_id` | FK `calendar_events.id` `ON DELETE SET NULL`, nulo | Evento vinculado (História 4). |
| `evento_titulo` | `String(500)`, nulo | Cópia do título na hora da batida: sobrevive à exclusão do evento (o padrão de `CommissionPayment.event_title`). |
| `pedido_id` | FK `ponto_pedidos_ajuste.id`, nulo | O pedido que originou o ajuste. |
| `substitui_id` | FK `ponto_marcacoes.id`, nulo | A marcação que este ajuste corrige. |
| `motivo` | `Text`, nulo | Obrigatório no ajuste. |
| `criado_por` | FK `users.id` | A própria pessoa na batida; o RH no ajuste. |
| `created_at` | `DateTime` | |
| `anulada_em` / `anulada_por` / `anulada_motivo` | `DateTime` / FK `users.id` / `Text`, nulos | Correção nunca apaga (FR-020): anula a antiga e cria a nova com `substitui_id`. |
| `revista_em` / `revista_por` | `DateTime` / FK `users.id`, nulos | O RH viu a marcação que pedia revisão (evento mudou depois; batida em dia de férias ou de ausência aceita). |

- Índice parcial único `uq_ponto_marcacao_viva` em `(user_id, dia, tipo) WHERE anulada_em IS NULL`. É a
  idempotência (FR-014, `docs/00` §6, item 10): o segundo toque esbarra na restrição e a API devolve a marcação
  que já existe. É também o que garante uma batida de cada tipo por dia.
- Índices: `(user_id, dia)`, `(event_id)`.
- A pessoa não tem rota de edição nem de exclusão (FR-015).
- "Pede revisão" é **calculado** na leitura (evento cancelado, pessoa fora da escala, dia de férias), e some
  quando `revista_em` é preenchido. Não há coluna de estado para envelhecer.

**Ordem das batidas** (conferida no núcleo, sobre as marcações vivas do dia):

| Marcações vivas do dia | Próxima batida aceita |
|---|---|
| nenhuma | `entrada` |
| `entrada` | `almoco_saida` ou `saida` |
| `entrada`, `almoco_saida` | `almoco_volta` |
| `entrada`, `almoco_saida`, `almoco_volta` | `saida` |
| termina em `saida` | nenhuma (dia fechado) |

Batida com evento só existe como `entrada` ou `saida`. A `saida` no evento é aceita mesmo sem `entrada` no dia
(o dia fica com a pendência "Falta a entrada").

**A que dia pertence a batida**: ao dia de hoje em São Paulo. Exceções: antes das 6h, com o dia anterior aberto
(tem `entrada` e não tem `saida`), a batida fecha o dia anterior; e a batida com evento pertence sempre ao dia
em que o evento começa (`start_at`), que só pode ser hoje ou, antes das 6h, ontem.

**Em que dia se bate**: só em dia da semana presente na jornada vigente; fora dela a batida é recusada
(`sem_jornada_no_dia`). Em dia de férias, de ausência aceita ou sem expediente a batida é aceita e vira "batida
a rever" para o RH.

**Evento sem hora de término** (`end_at` nulo; nenhum caso nos últimos 180 dias): o término vale o início mais
2 horas. Evento sem `start_at` não é evento de dia nenhum.

### `ponto_tentativas` — `PontoTentativa`

A batida recusada pela localização ou pelo horário do evento (FR-013). Não é marcação e não entra em conta
nenhuma.

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id` | |
| `dia` | `Date` | |
| `tentado_em` | `DateTime` | Hora do sistema. |
| `tipo` | `String(20)` | A batida tentada. |
| `lat` / `lng` / `precisao_m` / `distancia_m` | nulos | O que o aparelho entregou. |
| `event_id` | FK `calendar_events.id` `ON DELETE SET NULL`, nulo | |
| `motivo_recusa` | `String(30)` | `fora_do_local` · `sem_localizacao` · `imprecisa` · `evento_sem_local` · `fora_do_horario_do_evento` |

- Índice `(user_id, dia)`.
- Recusa por escala, evento cancelado ou ordem de batida é erro de pedido, não tentativa: não é gravada.

### `ponto_pedidos_ajuste` — `PontoPedidoAjuste`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id` | Quem pede. |
| `dia` | `Date` | |
| `tipo` | `String(20)` | Qual batida. |
| `hora` | `Time` | A hora que a pessoa diz ter batido. |
| `motivo` | `Text`, não nulo | |
| `event_id` | FK `calendar_events.id` `ON DELETE SET NULL`, nulo | Ajuste de batida no evento. A escala é conferida também na decisão. |
| `evento_titulo` | `String(500)`, nulo | Cópia do título na hora do pedido, como na marcação: o pedido segue legível se o evento for excluído. |
| `situacao` | `String(20)`, `server_default="a_decidir"` | `a_decidir` → `aceito` · `recusado` · `cancelado` |
| `decidido_por` / `decidido_em` / `motivo_recusa` | nulos | Motivo obrigatório na recusa. |
| `created_at` | `DateTime` | |

- Aceitar cria a `PontoMarcacao` de `origem="ajuste"` com `pedido_id`. Se já houver marcação viva do mesmo
  `(user_id, dia, tipo)`, a antiga é anulada e a nova leva `substitui_id`, na mesma transação.
- Decisão trava a linha do pedido e relê a situação antes de agir (`docs/00` §6, item 26): dois cliques do RH
  não criam dois ajustes.
- Aceita dia de até 30 dias atrás, como a ausência.

### `rh_ausencias` — `Ausencia`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id` | |
| `tipo` | `String(20)` | `atestado` · `combinada` · `outro` (avisadas pela pessoa) · `falta` (registrada pelo RH, FR-020a) |
| `inicio` / `fim` | `Date`, não nulos | Um ou mais dias. De 30 dias atrás a um ano à frente (FR-022). |
| `hora_inicio` / `hora_fim` | `Time`, nulos | Trecho do dia. Só quando `inicio == fim`. |
| `motivo` | `Text` | |
| `situacao` | `String(20)`, `server_default="a_decidir"` | `a_decidir` → `aceita` · `recusada` · `cancelada` |
| `decidido_por` / `decidido_em` / `motivo_recusa` | nulos | |
| `created_at` | `DateTime` | |

- Não cruza período de férias da mesma pessoa: recusada na criação, apontando o período.
- Só a própria pessoa cancela, e só em `a_decidir` (FR-024).
- Aceita abona: dia inteiro zera as horas previstas; trecho abate os minutos que caem dentro da jornada.
- **Falta mantida** (FR-020a): o RH registra `tipo="falta"`, um dia só, já `situacao="recusada"` (não abona),
  com `decidido_por` e `decidido_em`. Não é uma tabela nova porque é o mesmo fato da ausência recusada: a pessoa
  não veio e o RH decidiu não abonar. Ausência `recusada` de dia inteiro que cobre o dia tira a pendência "Dia
  sem batida" daquele dia, venha ela do aviso da pessoa ou do registro do RH; o débito fica.

### `rh_ausencia_anexos` — `AusenciaAnexo`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `ausencia_id` | FK `rh_ausencias.id` `ON DELETE CASCADE` | |
| `path` | `String(300)` | `atestados/<arquivo>`, relativo a `instance/uploads/`. |
| `nome_original` | `String(200)` | |
| `enviado_em` | `DateTime` | |

- A pasta `atestados` é conferida **por dono** em `/uploads/<path>`: abre para o dono da ausência e para o RH;
  para os demais, 404 (FR-025). É a segunda pasta desse tipo, ao lado de `expenses`.
- Anexo entra enquanto a ausência está `a_decidir`.

### `rh_dias_sem_expediente` — `DiaSemExpediente`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `dia` | `Date`, **UNIQUE** | |
| `nome` | `String(120)` | "Natal", "Recesso". |
| `criado_por` / `created_at` | | |

### `rh_ferias_lancamentos` — `FeriasLancamento`

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | PK | |
| `user_id` | FK `users.id`, índice | |
| `tipo` | `String(20)` | `periodo` (férias tiradas) · `falta` (falta descontada) · `ajuste` (acerto de saldo) |
| `inicio` / `fim` | `Date`, nulos | `periodo`: primeiro e último dia. `falta`: os dois iguais ao dia da falta. `ajuste`: nulos. |
| `dias` | `Integer`, não nulo | Efeito no saldo, **com sinal**: `periodo` = −(dias corridos), `falta` = −1, `ajuste` = ± o informado. |
| `motivo` | `Text`, nulo | Obrigatório no `ajuste`. |
| `criado_por` / `created_at` | | FR-043 |
| `removido_em` / `removido_por` | nulos | Remoção lógica: o lançamento sai da conta e o registro fica (FR-043). |

- Índice parcial único `uq_ferias_falta_viva` em `(user_id, inicio) WHERE tipo = 'falta' AND removido_em IS
  NULL`: uma falta não é descontada duas vezes.
- Períodos vivos da mesma pessoa não se cruzam: conferido no núcleo, com a linha do usuário travada.
- Lançamento não se edita: remove-se e lança-se outro.

### `evento_posicoes` — `EventoPosicao`

A coordenada do endereço do evento, para não consultar o mapa a cada batida.

| Coluna | Tipo | Regra |
|---|---|---|
| `event_id` | PK, FK `calendar_events.id` `ON DELETE CASCADE` | Uma linha por evento. |
| `endereco` | `String(500)` | O texto de `CalendarEvent.location` que foi consultado. |
| `lat` / `lng` | `Numeric(9, 6)`, nulos | `NULL` = o mapa não achou. |
| `consultado_em` | `DateTime` | |

- Vale enquanto `endereco == event.location`. Endereço mudou → consulta de novo.
- Resultado "não achou" é reconsultado depois de 24 horas, para o caso de o endereço ter sido só mal resolvido.
- Tabela à parte, e não colunas em `calendar_events`, para não tocar o model mais consumido do sistema
  (Princípio IV). `ON DELETE CASCADE` no banco cobre a exclusão do evento sem depender de
  `_clear_event_side_tables`.

## Regras de cálculo (núcleo puro, `app/rh/ponto_calculo.py`)

Entrada: a jornada vigente no dia, as marcações vivas, as ausências aceitas, os lançamentos de férias vivos e os
dias sem expediente. Saída, por dia: minutos previstos, feitos, saldo, minutos "em evento", situação e
pendências. Nada disso é gravado: é sempre recalculado.

1. **Previsto** = `saida − entrada − intervalo_min` do dia da semana na jornada vigente. Zero em dia fora da
   jornada, dia sem expediente e dia de férias. Ausência aceita abate: dia inteiro zera; trecho abate os minutos
   que caem na janela da jornada.
2. **Feito** = `saída − entrada − intervalo`. O intervalo é o **real** quando há `almoco_saida` e `almoco_volta`
   (FR-007). Sem almoço batido, é o previsto, e só quando o período bruto passa de 4 horas: quem trabalhou só
   meio período não perde uma hora de almoço que não tirou. O corte é 4 horas, e não 6, para que chegar uma hora
   atrasado numa jornada de 7 horas brutas não apague o almoço da conta e deixe o saldo melhor do que o de quem
   chegou 50 minutos atrasado.
3. **Tolerância** (FR-017): entrada e saída a até 5 minutos do previsto, com saldo do dia de até 10 minutos →
   saldo zero. Fora disso, o saldo é o real, sem abatimento. Com ausência aceita de trecho que encosta no começo
   ou no fim da jornada, a entrada ou a saída prevista é a borda da ausência.
4. **Dia de evento** (FR-032, FR-033): havendo `entrada` ou `saida` com evento, e o dia com `entrada` e
   `saida`, o saldo do dia é zero. "Em evento" = minutos da `saida` no evento além da saída prevista, mais os
   minutos da `entrada` no evento antes da entrada prevista. Esses minutos não entram em saldo nenhum.
5. **Falta**: dia de jornada, já passado, sem marcação e sem cobertura (ausência aceita, férias, dia sem
   expediente) → saldo = −previsto e pendência "Dia sem batida". A pendência some quando o RH mantém a falta
   (FR-020a; o saldo continua −previsto). Com falta descontada das férias (FR-040), o saldo do dia volta a
   zero e a pendência também some.
6. **Dia incompleto** (passado, com `entrada` e sem `saida`; ou com `almoco_saida` e sem `almoco_volta`): feito
   e saldo ficam "a resolver" e não somam à semana até o ajuste.
7. **Hoje** nunca gera pendência: o dia ainda está correndo.
8. **Saldo da semana** = soma dos saldos dos dias resolvidos, de segunda a domingo.
9. **A semana ao vivo** (FR-016a): o dia aberto (entrada batida, sem saída, fora do almoço) é projetado como se a
   pessoa saísse na **saída de referência**: a prevista, ou agora se ela já passou. A projeção reusa a regra do
   dia fechado, então tolerância, almoço e dia de evento valem igual. **Saldo projetado** = saldo da semana + o
   de hoje projetado. **Saída para zerar** = o primeiro minuto, a partir da referência, em que o saldo projetado
   chega a zero, procurado pelo próprio cálculo; não existe sem débito nem quando passaria de 2 horas. Em almoço
   não há projeção: sem a volta batida não se sabe o intervalo. Cada semana começa do zero.

**Férias** (núcleo puro, `app/rh/ferias_ops.py`):

- **Regra de férias** = `admitido_em` e `ferias_dias_por_ano` preenchidos. Faltando um dos dois, a pessoa não
  tem controle de férias (FR-036) e lançar devolve `sem_regra_de_ferias`.
- **Direito** = `ferias_dias_por_ano × anos completos desde admitido_em`, na data da consulta.
- **Próximo direito** = o próximo aniversário de `admitido_em`.
- **Saldo** = direito + soma de `dias` dos lançamentos vivos (os lançamentos já levam o sinal).
- Dias de um `periodo` = `fim − inicio + 1`, corridos.

**Distância**: fórmula de haversine entre a posição lida e o local esperado, em metros. Dentro do local =
`distancia_m ≤ raio`. Recusa por imprecisão = `precisao_m > raio`.

## Pendências do RH (consulta calculada, sem tabela)

| Pendência | De onde vem |
|---|---|
| Pedido de ajuste | `ponto_pedidos_ajuste.situacao = 'a_decidir'` |
| Ausência a decidir | `rh_ausencias.situacao = 'a_decidir'` |
| Dia sem batida | regra 5, nos últimos 60 dias |
| Falta a saída / Falta a volta do almoço / Falta a entrada | regra 6, nos últimos 60 dias |
| Batida a rever | marcação viva com `revista_em IS NULL` cujo evento foi cancelado, cuja pessoa saiu da escala, ou que caiu em dia de férias, de ausência aceita de dia inteiro ou sem expediente |

## Avisos (tabela `notifications`, já existente)

| Fato | Para quem |
|---|---|
| Pedido de ajuste novo; ausência nova | Superadmin |
| Pedido decidido; ausência decidida | A própria pessoa |
