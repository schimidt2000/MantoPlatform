# Feature 396 — Quem está de folga aparece na agenda

**Branch**: `396-folgas-na-agenda` (da `main` `1938d997`) · **Created**: 2026-12-21 · **Status**: Rascunho ·
**Migration**: nenhuma · **Nível**: 1 (feature) — constituição, Princípio VI

**Input**: pedido do dono, 21/12/2026, depois de combinar as férias de fim de ano da equipe pelo WhatsApp.

## O pedido, nas palavras do dono *(obrigatório)*

> "E agora precisamos marcar tudo isso no sistema para ficar registrado."
>
> "Seria legal que para Superadmin aparecesse na agenda de alguma forma marcado os dias que tem gente de
> folga. No estilo do google quando tem um evento que dura mais de um dia."

O que foi combinado e precisa caber no sistema: férias de João, Erika, Gabi, Sérgio, Cida e Vânia de 28/12 a
10/1; férias do Ruan (único CLT) de 4/1 a 2/2; férias do Matheus de 18/1 a 16/2; o Diogo tira o dia 2/1
descontado das férias; o Ruan folga em 31/12 sem desconto; Natal (25/12) e Ano-novo (1/1) para todos.

Hoje o RH (feature 363) já guarda período de férias, ausência aceita e dia sem expediente, mas só na ficha de
cada pessoa. Quem monta a escala olha a agenda e não vê quem está fora. E a folga de um dia combinada pelo
chefe (a do Ruan em 31/12) não tem como ser lançada pelo RH: hoje só a própria pessoa avisa a ausência.

## Cenários e Verificação *(obrigatório)*

### História 1 — Ver na agenda do mês quem está fora (Prioridade: P1)

O Superadmin abre a Agenda na visão Mês. No alto de cada semana, abaixo do número do dia, aparece uma faixa
por pessoa e período, atravessando os dias como um evento de vários dias do Google Agenda: "Férias · Ruan",
"Folga · Ruan", "Ausência · Vânia". O dia sem expediente aparece como uma faixa da equipe toda ("Natal"). Tocar
na faixa de uma pessoa abre a ficha dela no RH. O mês aparece mesmo sem nenhum evento, se houver gente fora.

**Por que esta prioridade**: é o pedido; sem isso a escala de janeiro é montada às cegas.

**Verificação**: cenários 1 a 6 do `verify_396.py`.

**Cenários de aceite**:

1. **Dado** férias da pessoa A de 28/12 a 10/1, **Quando** o Superadmin pede as folgas de dezembro,
   **Então** recebe A com início 28/12, fim 10/1 e o tipo "ferias".
2. **Dado** uma folga combinada aceita de dia inteiro em 31/12, **Quando** pede as folgas de dezembro,
   **Então** ela vem como "folga"; uma ausência ainda a decidir, recusada, cancelada ou de meio período não vem.
3. **Dado** 25/12 cadastrado como dia sem expediente, **Quando** pede as folgas de dezembro, **Então** vem uma
   linha "sem_expediente" com o nome do dia e sem pessoa.
4. **Dado** um período de férias removido pelo RH, **Então** ele não aparece.
5. **Dado** um usuário que não é Superadmin, **Quando** pede as folgas, **Então** recebe 403 (deve falhar).
6. **Dado** uma semana com duas pessoas de férias ao mesmo tempo, **Quando** o Superadmin abre o mês, **Então**
   vê duas faixas empilhadas, sem uma cobrir a outra, e os eventos do dia logo abaixo.

---

### História 2 — Ver no dia quem está fora (Prioridade: P2)

Na visão Dia, o Superadmin vê no topo "Fora hoje:" com o nome e o tipo de cada pessoa fora naquele dia.

**Por que esta prioridade**: o Dia é onde se escala um evento; saber ali quem não está evita chamar quem
está de férias.

**Verificação**: conferência de tela (a leitura é a mesma da História 1).

**Cenários de aceite**:

1. **Dado** o Ruan de férias em 5/1, **Quando** o Superadmin abre o dia 5/1, **Então** lê "Férias · Ruan
   Augusto" no topo, e o nome leva à ficha do RH.

---

### História 3 — O RH lança uma folga direto para a pessoa (Prioridade: P2)

Na ficha da pessoa no RH, o Superadmin lança uma folga combinada (um dia ou um período, com motivo opcional).
Ela nasce aceita, abona o dia no ponto e aparece na agenda. Não mexe no saldo de férias.

**Por que esta prioridade**: sem isso a folga do Ruan em 31/12 não fica registrada; hoje só a pessoa avisa.

**Verificação**: cenários 7 a 10 do `verify_396.py`.

**Cenários de aceite**:

1. **Dado** o Ruan sem nada em 31/12, **Quando** o RH lança a folga de 31/12, **Então** nasce uma ausência
   tipo "combinada", situação "aceita", decidida pelo autor, e o dia deixa de ser falta.
2. **Dado** férias lançadas que cobrem o dia, **Quando** o RH tenta lançar folga no mesmo dia, **Então**
   recebe 409 `em_ferias` apontando o período.
3. **Dado** fim antes do início, **Então** recebe 400 no campo `fim`.
4. **Dado** um usuário que não é Superadmin, **Quando** tenta lançar, **Então** 403 (deve falhar).

### Casos de borda

- Período que começa antes do mês ou termina depois: a faixa é cortada na borda da grade e continua na outra
  semana, como no Google.
- Mais de 3 pessoas fora na mesma semana: todas as faixas aparecem (a célula cresce), para não esconder quem
  está fora.
- Pessoa desativada: a faixa continua aparecendo (o período existiu).
- Dia sem expediente que cai em fim de semana: aparece do mesmo jeito.
- Janela pedida maior que 100 dias ou data inválida: 400.
- Usuário sem papel Superadmin: a agenda não pede as folgas (nem aparece espaço vazio).

## Requisitos *(obrigatório)*

### Requisitos funcionais

- **FR-001**: O sistema DEVE devolver ao Superadmin, para uma janela de datas, cada período de férias vivo, cada
  ausência aceita de dia inteiro e cada dia sem expediente que cruza a janela, com pessoa (id e nome), tipo,
  primeiro e último dia.
- **FR-002**: O tipo exibido DEVE ser "Férias" (período de férias), "Folga" (ausência combinada), "Ausência"
  (atestado ou outro), ou o nome do dia sem expediente. O motivo da ausência NÃO vai para a agenda (dado de
  saúde fica no RH).
- **FR-003**: A visão Mês DEVE desenhar cada período como uma faixa contínua que atravessa os dias da semana,
  quebrando na virada da semana, empilhada sem sobreposição, acima dos eventos do dia.
- **FR-004**: A faixa de pessoa DEVE levar à ficha da pessoa no RH; a de dia sem expediente não leva a lugar.
- **FR-005**: A visão Mês DEVE mostrar a grade quando o mês não tem evento mas tem gente fora.
- **FR-006**: A visão Dia DEVE listar quem está fora naquele dia, com o tipo.
- **FR-007**: Só o Superadmin vê as faixas; para os outros papéis a agenda fica como está e nem pede os dados.
- **FR-008**: O RH DEVE poder lançar uma folga combinada para a pessoa, de um dia ou período, motivo opcional;
  ela nasce aceita, decidida pelo autor, e não consome férias.
- **FR-009**: A folga lançada pelo RH DEVE ser recusada se cruzar férias já lançadas (mesma regra da ausência
  avisada pela pessoa).

### Entidades *(se houver dados)*

Nenhuma nova. Lê `FeriasLancamento` (`tipo="periodo"`, `removido_em IS NULL`), `Ausencia`
(`situacao="aceita"`, `hora_inicio IS NULL`, `tipo` ≠ `falta`) e `DiaSemExpediente`. A folga do RH é uma
`Ausencia` `tipo="combinada"`, `situacao="aceita"`, `decidido_por` = autor.

### RBAC *(obrigatório se houver endpoint novo ou alterado)*

- `GET /api/rh/folgas?inicio=AAAA-MM-DD&fim=AAAA-MM-DD` — só Superadmin (gate do RH, `app/rh/acesso.py`);
  linha na tabela de `docs/01` §4.3.
- `POST /api/rh/pessoas/<id>/folgas` — só Superadmin; linha na tabela de `docs/01` §4.3.

## Verificação (`verify_396.py`) *(obrigatório — Princípio VIII)*

Arquivo: `specs/396-folgas-na-agenda/verify_396.py`, contra o espelho `manto_396` (dump de produção de
21/12/2026 02h; o `manto_local` está sem as tabelas da 363 — exceção ao Princípio VIII registrada no plano).
`DATABASE_URL` de `.local-db-url`, `FLASK_ENV=development`, `MANTO_SEM_THREADS=1`. Login só por
`POST /api/auth/login`; escrita conferida por conexão separada; limpeza no `finally`.

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | férias de A cruzando a janela | vem com tipo, início, fim, pessoa | não |
| 2 | ausência combinada aceita de dia inteiro | vem como "folga"; a decidir, recusada, cancelada e meio período não vêm | não |
| 3 | dia sem expediente na janela | vem sem pessoa, com o nome | não |
| 4 | período removido | não vem | não |
| 5 | janela invertida, inválida ou > 100 dias | 400 | não |
| 6 | usuário comum pede as folgas | 403 | **sim** |
| 7 | RH lança folga de 31/12 | ausência combinada aceita, decidida pelo autor, lida por conexão separada | não |
| 8 | RH lança folga sobre férias | 409 `em_ferias` | não |
| 9 | fim antes do início | 400 campo `fim` | não |
| 10 | usuário comum lança folga | 403 | **sim** |
| 11 | limpeza | pessoas e registros descartáveis apagados (`roles.clear()` antes do usuário) | — |

Conferência de tela: Agenda Mês de dezembro/janeiro com faixas (390 px e tela larga), Agenda Dia, ficha do
RH com "Lançar folga"; logado como Superadmin e como papel comum (sem faixas).

## Critérios de sucesso *(obrigatório)*

- **SC-001**: Abrindo janeiro na agenda, o Superadmin diz quem está fora em qualquer dia sem abrir outra tela.
- **SC-002**: Todo o combinado de fim de ano (férias, folga do Ruan, feriados) fica registrado no sistema e
  aparece na agenda.
- **SC-003**: Nenhum outro papel vê quem está de folga.

## Fora de escopo

- Ausência de meio período (o 24/12 à tarde) na agenda.
- Visão Lista da agenda.
- Mostrar folgas para papéis além do Superadmin.
- Cadastro dos feriados de 2027 (o dono combina depois; só Natal e Ano-novo, a pedido dele, entram agora).
- Editar ou remover a folga pela agenda (remove-se pelo caminho que o RH já tem).

## Docs a atualizar

`docs/01` §4.3 (duas rotas), `docs/02` (Agenda Mês/Dia e ficha do RH), `docs/03` (entrada no topo),
`docs/regras-de-negocio/rh.md` (fluxo da folga lançada pelo RH; a agenda lê as folgas). Sem decisão de
arquitetura nova: o endpoint segue o padrão `rh_*` = Superadmin.

Lidos antes desta spec: `docs/regras-de-negocio/rh.md` · decisões `2026-11-25-rh-por-funcao-e-papel-real`,
`2026-11-25-ferias-em-dias-corridos-lancadas-pelo-rh`.

## Premissas

- "Gente de folga" = férias + ausência aceita de dia inteiro + dia sem expediente (interpretação minha).
- A folga lançada pelo RH é sempre do tipo "combinada" e não desconta férias; folga descontada (o 2/1 do Diogo)
  é um período de férias de um dia.
- As faixas usam as cores do design system, uma por tipo; a de férias é a mais calma.
