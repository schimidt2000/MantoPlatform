# Pesquisa — 396

## R1. Onde mora a leitura das folgas

- **Decisão**: `app/rh/folgas_ops.py` + `GET /api/rh/folgas` em `rh_read.py`.
- **Por quê**: o dado e o gate são do RH (`pode_gerir_rh`, Superadmin real, sem "Ver como"); a ausência
  pode ser atestado (dado de saúde). Pôr em `/api/agenda/*` criaria um segundo gate para o mesmo dado.
- **Alternativas**: embutir no `GET /api/agenda?ym=` (rejeitada: mistura RBAC do RH numa leitura que todos os
  papéis fazem, e o mês da API não cobre os dias das semanas vizinhas que a grade mostra).

## R2. O que conta como "fora"

- **Decisão**: período de férias vivo; ausência aceita de dia inteiro (`hora_inicio IS NULL`, tipo ≠ `falta`);
  dia sem expediente. Tipo na tela: `ferias` → "Férias", `combinada` → "Folga", `atestado`/`outro` →
  "Ausência", dia sem expediente → o nome dele.
- **Por quê**: é o que o ponto já trata como "dia coberto" (`docs/regras-de-negocio/rh.md`, Falta). Meio período
  não tira a pessoa do dia.
- **Alternativas**: mostrar ausência a decidir (rejeitada: ainda não é fato).

## R3. Faixas estilo Google na grade

- **Decisão**: cada semana da grade ganha uma camada de faixas posicionada sobre as células, abaixo do número
  do dia. Os períodos são cortados na semana, ordenados por início e duração (maior primeiro), e encaixados
  na primeira "pista" livre. A célula reserva a altura das pistas da semana antes dos eventos.
- **Por quê**: é o desenho do Google Agenda pedido pelo dono; o empilhamento por pista evita sobreposição.
- **Alternativas**: chip repetido em cada dia (rejeitada: não é o "dura mais de um dia" pedido).

## R4. Folga lançada pelo RH

- **Decisão**: ausência `tipo="combinada"`, `situacao="aceita"`, `decidido_por/decidido_em` = autor, motivo
  opcional, sem aviso no sino. Mesmas validações de data da ausência avisada (`_periodo`) e a mesma recusa
  sobre férias, com texto para o RH.
- **Por quê**: reusa o modelo; o ponto já abona ausência aceita; a remoção segue o caminho existente.
- **Alternativas**: tabela nova de folgas (rejeitada: duplicaria a ausência aceita).
