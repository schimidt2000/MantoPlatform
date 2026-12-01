# Sinônimos do formulário (298b) — plano e dúvidas

> **Onda** 1 · **Nível** 2 (constituição VI: hotfix de feature entregue, um arquivo de código, um
> domínio, sem migration, sem endpoint novo, sem tela nova) · **Tamanho** P (duas tuplas em
> `pre_evento_ops.py`; o resto é verify, a tabela do contrato da 298 e a entrada no `docs/03`) ·
> **Migration** não · **Decisões que governam** Fato 5 do PLANO corrigido pela recontagem de 29/09
> (298b); D11 e D12 só como consumidoras (item 4a); 1d-Q1 = A (06/10), confirmada na 1d-Q2 = A
> (06/10, segunda rodada) · **Estado** planejado; Q1 e Q2 respondidas, nenhuma dúvida aberta ·
> **Base** `main` em `f6ad283` (01/10/2026) · **Escrito em** 01/10/2026 · **Conferido** ver
> seção 11

O dono ganha o cadastro de evento completo também para as respostas que vieram do WhatsForm: a
idade do aniversariante (70 respostas desde 01/06) e o telefone da assessoria (36) passam a entrar
nas observações do evento como já entram nas respostas do site. O ganho na tela hoje é pequeno —
das 19 ainda sem destino, só 1 tem festa por vir (3.6); quem precisa disto é a 4a (aniversariantes
no evento e no portal), que sem a chave deixa 11 eventos futuros sem idade. A causa é um palpite:
o mapa de sinônimos da 298 esperava `idade_do_aniversariante`, mas a carga gravou o slug do
rótulo, `idade_a_completar_do_aniversariante`; a assessoria nem tinha sinônimo. Mudam duas tuplas
num arquivo; nada de tela, endpoint ou migration. O dono respondeu as duas dúvidas em 06/10: a
resposta de uma pergunta nova criada no editor "aparece normal nas respostas do formulário" (Q1) e
fica só lá — não vai ao cadastro do evento (Q2 = A). O item fica P, sem ramificação. O pedido que
veio junto da Q2 — filtrar, no futuro, "por onde as pessoas vieram" a partir das respostas do
formulário, mesmo das que não viram evento — é do marketing (6a e 6b), não deste item; as respostas
do formulário continuam guardadas como hoje, toda pergunta com chave, rótulo e valor (seção 9).

## 1. O pedido

Fato 5 da triagem, nas palavras do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (seção "Fatos conferidos que
mudam a prioridade", `:24`; o fato está em `:46-49`):

> 5. **O formulário perde a idade e o nome do aniversariante** em parte das respostas:
>    `app/formularios/pre_evento_ops.py:42-43` não conhece as chaves do WhatsForm
>    `idade_a_completar_do_aniversariante` e `qual_o_nome_do_a_aniversariante` (a triagem mediu 720
>    e 360 respostas no espelho).

Recontagem em produção (29/09, só leitura), que corrige o fato 5:

> - **298b**: dos 202 formulários desde 01/06, perdem-se de verdade só
>   `idade_a_completar_do_aniversariante` (70) e
>   `gostaria_que_a_confirmacao_do_evento_seja_com_assessoria_se_sim_digite_o_telefone` (36).
>   `qual_o_nome_do_a_aniversariante` tem **zero** ocorrências em produção — o nome chega como
>   `nome_do_aniversariante`, que já é conhecido. As outras chaves desconhecidas são de contato (vêm
>   das colunas da resposta) ou o endereço da contratante (excluído de propósito).

Linha da tabela de ondas:

> | 1 | Sinônimos do formulário (298b) | 2 | P | não | Fato 5, recontado: duas chaves (idade e
> assessoria). |

Decisões do dono que este item não implementa, mas que dependem dele (item 4a, onda 4):

> | D11 | Aniversariantes: quem vê | Equipe interna e elenco que **aceitou** o evento. O convite
> não muda. |
> | D12 | Aniversariantes: fonte | Vem do formulário, mas **exige a conferência da comercial**
> antes de ir ao portal. |

Da tabela de ondas, a linha da 4a: "Aniversariantes no evento e no portal · 1 · M · a decidir ·
D11 + D12. Depende da 298b. Nome de criança só depois do aceite." E de "O que é do dono, sem
código": "Rodar no Shell do Render os scripts de produção que as features entregarem (retroativo
do BV, sugestão de aniversariantes nos eventos já agendados)".

*O que a triagem acrescentou: o item nasce como hotfix da 298 (por isso "298b" — o sufixo segue a
regra do CLAUDE.md §3 para hotfix de feature entregue). O escopo é fazer o mapa de chaves
conhecidas do formulário reconhecer as duas chaves que de fato chegam de produção e se perdem
(idade do aniversariante; telefone da assessoria para confirmação). Não é para criar coluna nem
tela: a 4a é quem leva aniversariante ao evento e ao portal. Este plano precisa conferir no
espelho quais chaves chegam de fato e em quantas respostas, porque a triagem errou na primeira
contagem (720/360 eram contagens de ocorrência em JSON, não de respostas).*

## 2. O que existe hoje

Conferido em `f6ad283`. `git log 14cec75..f6ad283 -- app/formularios/ app/api/formularios*.py
specs/298-formulario-vira-evento/` devolve vazio: a 303 não tocou o domínio de formulários, e as
linhas abaixo foram reabertas mesmo assim.

**O extrator da 298 (núcleo do item)**

- `app/formularios/pre_evento_ops.py:25-53` — a constante `SINONIMOS` guarda, para cada informação,
  as chaves "nativo · WhatsForm". A entrada `"aniversariante"` (`:42`) é
  `("nome_aniversariante", "nome_do_aniversariante")` — a segunda é o slug que a carga WhatsForm
  gravou de fato, e por isso o NOME chega. A entrada `"idade"` (`:43`) é
  `("idade_aniversariante", "idade_do_aniversariante")` — a segunda é um **palpite** com zero
  ocorrências no espelho (seção 3); o slug real é `idade_a_completar_do_aniversariante`. A entrada
  `"assessoria"` (`:47`) é `("assessoria",)` — só a chave nativa; o slug da carga é
  `gostaria_que_a_confirmacao_do_evento_seja_com_assessoria_se_sim_digite_o_telefone`.
- `pre_evento_ops.py:23-24` — o comentário avisa: "Chave desconhecida é ignorada sem erro". É o que
  acontece: nada quebra, nada avisa, a informação some do cadastro.
- `pre_evento_ops.py:96-105` — `_campos` lê só campos com 3 elementos `[chave, rótulo, valor]` e
  fica com o primeiro valor não vazio por chave. Campo com 2 elementos (anterior à 123) é
  ignorado: zero desde 01/06 (seção 3).
- `pre_evento_ops.py:108-112` — `_valor(campos, nome)` percorre as chaves da tupla em ordem; a
  primeira não vazia vence. Acrescentar uma chave à tupla é o único ponto de mudança.
- `pre_evento_ops.py:282-299` — `_observacoes` monta a observação "Aniversariante" como
  `"{nome}, {idade} anos"` quando `idade.isdigit()`, senão junta nome e idade por vírgula; e a
  observação "Assessoria" com `_valor(campos, "assessoria")`. Só entra observação com texto
  (`:299`). Para uma resposta WhatsForm, hoje: "Aniversariante" só com o nome, e nenhuma
  "Assessoria".
- `pre_evento_ops.py:395-415` — `extrair_para_evento` devolve `{valores, origem, observacoes,
  alertas, eventos_da_cliente}`. Observação não gera alerta nem entra em `origem`: a comercial
  não tem como saber que faltou algo.
- `pre_evento_ops.py:1-11` — a docstring diz que o módulo lê "os dois vocabulários de chave … a
  carga WhatsForm, cujas chaves são slugs do rótulo". `[texto que mente]` em parte: o slug do
  rótulo "Idade a Completar do Aniversariante" é `idade_a_completar_do_aniversariante`, e o mapa
  guardou `idade_do_aniversariante`.

**Endpoint e frontend (não mudam)**

- `app/api/formularios_admin_read.py:167-194` — `GET /api/formularios/respostas/<id>/para-evento`:
  gate `_pode_criar_evento()` (COMERCIAL e SUPERADMIN; FINANCEIRO recebe 403, `:175-176`), 404 se
  a resposta não existe (`:179`), 409 se já tem destino (`:180-183`); serializa
  `extrair_para_evento` por desempacotamento (`:193`).
- `frontend/apps/internal/src/lib/formulariosAdmin.ts:165-168` — `ObservacaoRotulada { label?,
  text? }`; `ParaEvento` (`:196-210`) tem tudo opcional, inclusive `observacoes` (`:206`).
- `frontend/apps/internal/src/pages/EventCreatePage.tsx:231-246` — o efeito chaveado pelo id do
  formulário chama `somarObservacoesDoFormulario(atuais, p.observacoes ?? [])` (`:241`,
  função em `:118`): soma o que vier, sem lista de rótulos conhecidos. Rótulo novo ou texto maior
  não pede mudança no frontend.
- `frontend/apps/internal/src/pages/FormulariosAdminPage.tsx:568-570` — o botão "Criar evento com
  os dados desta resposta" aparece em qualquer partição (inclusive o histórico) quando
  `flags.pode_criar_evento !== false`: a `EventoSection` (`:473`) é renderizada para toda resposta
  (`:732-735`) e só troca o botão pelo selo do evento quando a resposta já tem `event_id` (`:485`).
  O gêmeo Jinja do cadastro (`app/calendar/routes.py:3975-3984`) só carrega id, nome e tipo do
  formulário para o `<input hidden>` do `event_create.html` — não lê o JSON — e `/events` não passa
  pelo `server.js` (`:3619-3620`): não há segundo extrator a corrigir.

**De onde vêm as duas chaves (por que os vocabulários divergem)**

- `app/formularios/formularios_ops.py:592-605` — `_unique_field_key(form_type, label)`: a chave de
  um campo criado no editor é o slug do rótulo (`strip_accents_lower` + `[^a-z0-9]+` → `_`),
  única por formulário. Mas o seed da 123 (`migrations/versions/a51ce3dc4f3c_form_field_definitions.py`)
  deu chaves curtas escritas à mão aos campos originais: no espelho, o campo nativo "Idade a
  Completar do Aniversariante" tem `field_key = idade_aniversariante` e o campo "Gostaria que a
  confirmação do evento seja com assessoria? Se sim, digite o telefone" (tipo `telefone`) tem
  `field_key = assessoria` (consulta na seção 3).
- `scripts/db/import_whatsform_history.py:331-335` (gitignored, vivo no disco) — `field_key_for`:
  NFD + `[^a-z0-9]+` → `_` + colapso de `_`. É a MESMA regra do editor, aplicada ao cabeçalho do
  CSV. `build_answer_sections` (`:538-552`) traduz por `system_keys` só CPF/CNPJ/endereço
  (`:486-487`) e usa o slug do rótulo para todo o resto (`:550`). Como o rótulo do WhatsForm era
  igual ao nativo, o slug é `idade_a_completar_do_aniversariante` — e não `idade_do_aniversariante`.
- `formularios_ops.py:664-690` — `update_field` nunca altera `field_key` nem `field_type`
  (`:667-668`): renomear um rótulo no editor NÃO quebra o extrator. `create_field` (`:622-661`)
  cria campo novo com slug do rótulo e `is_system=False`: o extrator não o conhece — e, com a
  1d-Q1 = A confirmada na Q2 (06/10), é o comportamento pedido pelo dono, não defeito (bullet
  seguinte). Vale para a pergunta "Como você conheceu a Manto?" que o dono vai criar agora
  (D8/D9) — a resposta fica só
  no formulário até a 6a, que a leva ao evento como canal, por caminho próprio (plano 6a, 4.3; no
  espelho de 30/09 a pergunta ainda não existe: `label ILIKE '%conheceu%'` em
  `form_field_definitions` devolve zero, e nenhuma das 42 linhas é posterior ao seed). Atenção:
  `is_system = False` NÃO distingue campo do editor de campo do seed — no espelho, 25 dos 42
  campos do seed têm `is_system = False` (entre eles `idade_aniversariante`,
  `nome_aniversariante`, `assessoria`, `email`, `tema_evento`); `True` marca só as 17 chaves que o
  sistema lê (`cpf`, `cnpj`, `endereco_*`, `whatsapp`, `data_evento`, `hora_evento`,
  `nome_contratante`, `razao_social`, `logradouro`…`cep`), conforme a última coluna das tuplas
  do seed (`a51ce3dc4f3c_form_field_definitions.py:30-32`).
- **Onde a resposta de uma pergunta nova já aparece hoje** (é o "aparece normal nas respostas do
  formulário" da Q1; conferido em 06/10, nada disto muda): `_build_sections_dynamic`
  (`formularios_ops.py:1024-1044`) grava TODO campo da definição com chave e rótulo; a mensagem
  de WhatsApp que a cliente manda à Manto leva todo campo preenchido (`_build_message`,
  `:810-820`); o detalhe da resposta na tela Formulários desenha todas as seções e campos, sem
  lista de rótulos (`FormulariosAdminPage.tsx:708-722`), para Comercial, Financeiro e
  Superadmin (`_require_vendas`, `formularios_admin_read.py:34-37`, chamado em `:131-133`); a
  Fila de Impressão 3D mostra todo campo preenchido ao Artista 3D e ao Superadmin
  (`serialize_form_response`, `impressoes3d_ops.py:564-589`; gate em
  `app/api/impressoes3d_read.py:19-22`) — só do formulário ligado ao evento de cada peça da fila
  (`impressoes3d_read.py:64`), não de todo formulário. No evento, o painel "Pré-contrato" da aba
  Comercial só dá o link "Ver resposta completa" para a tela Formulários
  (`ComercialSection.tsx:766-807`). O único lugar em que pergunta nova NÃO aparece é o que o
  "Criar evento com os dados desta resposta" copia para o cadastro.
- **O que as outras perguntas fazem no cadastro (conferido em 06/10, para a Q2):** no formulário
  da cliente (`comum`, 26 perguntas no espelho), **toda** pergunta tem destino quando a comercial
  cria o evento a partir da resposta — data, hora, período, tipo, endereço, pagamento e
  personagens preenchem o evento (`SINONIMOS`, `pre_evento_ops.py:25-53`); tema, aniversariante e
  idade, espaço, observações e assessoria viram observação (`_observacoes`, `:282-299`); nome,
  WhatsApp, e-mail e CPF abrem o cadastro rápido da cliente (`_clientes`, `:234-269`) e o endereço
  da contratante completa a ficha dela (`fill_client_from_response`, `formularios_ops.py:201-221`).
  Só quatro perguntas do corporativo (representante legal, telefone, nome e CPF do responsável —
  o cadastro rápido do corporativo lê só o CNPJ, `:265-267`) ficam só nas respostas. Era por isso
  que "agir como as outras" também cabia na B; o dono escolheu a A na Q2 (06/10, segunda rodada):
  a pergunta nova fica como essas quatro, só nas respostas.
- **Como a resposta fica guardada (conferido em 06/10, segunda rodada, para o pedido de filtro da
  Q2; nada disto muda):** cada envio grava, no JSON da própria resposta, toda pergunta do
  formulário com chave, rótulo e valor (`_build_sections_dynamic`, `formularios_ops.py:1024-1044`),
  tenha ou não virado evento. A chave não muda quando o rótulo é editado (`update_field`,
  `:667-668`); excluir a pergunta no editor apaga só a definição, não as respostas já dadas
  (`delete_field`, `:706-719`); "encerrar" a resposta só preenche as colunas de encerramento
  (`gravar_encerramento`, `destino_ops.py:162-178`). A resposta inteira só sai do banco pela
  exclusão do Superadmin na tela Formulários (`DELETE /api/formularios/respostas/<id>`,
  `formularios_admin_write.py:264-275`; `delete_response`, `formularios_ops.py:567-577`). Ou
  seja, a resposta de "Como você conheceu a Manto?" fica guardada, com chave fixa, também nos
  formulários que nunca viram evento — é dessa base que o filtro do marketing parte (seção 9).
  *(Conferência da segunda rodada, 06/10.)* O 6a, à parte, tira dela o código do canal para um
  campo próprio da resposta, gravado no envio e, nas respostas anteriores, pelo comando de adoção
  (premissa 32 de lá); o JSON continua o mesmo, e nada disso é deste item.
- **A carga WhatsForm é fechada.** Foi uma importação única (feature 193, `docs/01:499-506`): o
  último `created_at` com seção "(WhatsForm)" é 08/07/2026 e o primeiro nativo é 09/07/2026
  (seção 3). Nenhuma resposta nova chega com essas chaves; o item corrige um conjunto finito.
- `app/models.py:1975-2050` — `FormResponse.data` é `Text` com JSON
  `[{"secao", "campos": [[chave, rótulo, valor]]}]` (`:1988-1991`); `data_sections` (`:2040`)
  devolve `[]` se corrompido. Não há coluna de aniversariante nem de idade em `form_responses`
  nem em `calendar_events` (`grep -n aniversari app/models.py`: nada).
- `app/models.py:2109` — `FormFieldDefinition.field_key` é `String(60)`: o slug de 81 caracteres
  da assessoria nunca poderia ser chave nativa; só existe na carga.

**Outros leitores do JSON (não são afetados)**

- `app/impressoes3d/impressoes3d_ops.py:564-589` — `serialize_form_response` (Fila 3D) normaliza
  `[chave, rótulo, valor]` e devolve TODOS os campos preenchidos, por rótulo: o Artista 3D já vê a
  idade das respostas WhatsForm hoje (`docs/02:903-905` descreve isso).
- `app/api/formularios_admin_read.py:88` — o detalhe da resposta (`GET
  /api/formularios/respostas/<id>`) manda `data_sections` cru, por rótulo: a comercial VÊ a idade e
  o telefone da assessoria no detalhe do formulário; o que falta é só a cópia para o cadastro.
  Os quatro leitores de `data_sections` fora do modelo são estes (`grep -rn data_sections app`):
  `formularios_admin_read.py:88`, `formularios_ops.py:207`, `pre_evento_ops.py:99` e
  `impressoes3d_ops.py:575`. Só o extrator traduz chave → campo do evento.
- `formularios_ops.py:189-222` — `_field_value_by_key` e `fill_client_from_response` leem pelas
  chaves-sistema (`cpf`, `cnpj`, `endereco_*`), que a carga traduziu de propósito.
- `app/formularios/destino_ops.py` — telefone e data vêm das colunas da resposta, não do JSON.
- O portal não recebe observações de evento (`grep observ app/portal app/api/portal*`: nada); o
  telefone da assessoria que a 298 já põe na observação "Assessoria" das respostas nativas fica
  no ERP.

**Specs e docs que falam do assunto**

- `specs/298-formulario-vira-evento/spec.md:378-383` — FR-012: o cadastro DEVE abrir preenchido
  "nos dois formatos de formulário que existem desde 01/06", com "Observações do evento, com
  rótulo: tema, espaço, aniversariante e idade, … e assessoria". Para a carga WhatsForm, idade e
  assessoria não cumprem a FR-012.
- `specs/298-formulario-vira-evento/contracts/pre-evento.md:64` — linha "observação
  Aniversariante | `nome_aniversariante` + `idade_aniversariante` · slugs"; `:68` — "observação
  Assessoria | `assessoria` / telefone de assessoria"; `:71` — "os slugs WhatsForm, em
  `research.md`". `[texto que mente]`: `research.md:45-48` só enuncia a regra ("as chaves são
  slugs do rótulo"), não lista slug nenhum; os slugs reais só existem em `SINONIMOS`.
- `specs/298-formulario-vira-evento/verify_298.py:236-248` — fixture nativa J1 com
  `nome_aniversariante` e `idade_aniversariante`; `:249-256` — fixture WhatsForm J2 SEM
  aniversariante, idade nem assessoria; `cen_11` (`:595-618`) só confere que "Tema" está nos
  rótulos de J1 (`:606-607`) e horário/tipo de J2. Por isso o verify passou 17/17 com a chave
  errada: nunca houve cenário com a idade WhatsForm.
- `docs/02_MAPA_DE_PAGINAS_E_UX.md:396-401` — "(os dois vocabulários — site e carga WhatsForm) …
  observações rotuladas (Tema, Aniversariante, Espaço, Briefing…)". `[texto que mente]` para a
  idade e a assessoria da carga.
- `docs/03_HISTORICO_MUTACOES.md:823-824` — "Dois vocabulários de chave: metade dos formulários
  desde junho é da carga WhatsForm (slugs do rótulo…)". Certo como regra; não cita as chaves.
- `docs/specs/PLANO_BACKLOG_SETEMBRO.md:46-49` — o fato 5 mediu "720 e 360 respostas": são contagens de
  TODO o histórico (2023 em diante). Desde o corte são 70 e 0 (recontagem em `:66-70`, confirmada
  na seção 3).

## 3. Números (espelho `manto_local`, dump de 30/09/2026, só leitura)

Todas as consultas em transação `READ ONLY`. O `data::jsonb` converteu as 1.576 respostas sem erro:
não há JSON corrompido no espelho. Nomes de criança apareceram nos exemplos de uma consulta e foram
deixados de fora de propósito; só as formas (dígitos × texto) estão aqui.

**3.1 Universo.** 1.576 respostas; **204 desde 01/06** (a recontagem de 29/09 achou 202 em
produção — recontar lá antes do specify). Das 204, **73 são da carga WhatsForm** (seção
"(WhatsForm)") e 131 nativas. Último WhatsForm: 08/07/2026 12:06; primeiro nativo: 09/07/2026.

```sql
SELECT count(*) AS total,
       count(*) FILTER (WHERE created_at >= '2026-06-01') AS desde_0106,
       count(*) FILTER (WHERE created_at >= '2026-06-01' AND data LIKE '%(WhatsForm)%') AS wf_0106,
       max(created_at) FILTER (WHERE data LIKE '%(WhatsForm)%') AS wf_max,
       min(created_at) FILTER (WHERE data NOT LIKE '%(WhatsForm)%') AS nativo_min
FROM form_responses;
```

**3.2 As chaves, por resposta com valor não vazio** (confirma a recontagem):

| Chave | Total | Desde 01/06 | Só WhatsForm |
|---|---|---|---|
| `nome_do_aniversariante` (conhecida) | 753 | **70** | 753 |
| `idade_a_completar_do_aniversariante` (desconhecida) | 720 | **70** | 720 |
| `gostaria_que_a_confirmacao_…_digite_o_telefone` (desconhecida) | 211 | **36** | 211 |
| `qual_o_nome_do_a_aniversariante` (fato 5) | 360 | **0** | 360 |
| `qual_a_idade_a_completar` (vocabulário WhatsForm mais antigo) | 346 | 0 | 346 |
| `idade_do_aniversariante` (o palpite do mapa) | — | — | não aparece |
| `nome_aniversariante` (nativa) | 125 | 125 | 0 |
| `idade_aniversariante` (nativa) | 116 | 116 | 0 |
| `assessoria` (nativa) | 46 | 46 | 0 |

```sql
SELECT c->>0 AS chave,
       count(DISTINCT r.id) AS respostas,
       count(DISTINCT r.id) FILTER (WHERE r.created_at >= '2026-06-01') AS desde_0106,
       count(DISTINCT r.id) FILTER (WHERE r.data LIKE '%(WhatsForm)%') AS whatsform
FROM form_responses r,
     jsonb_array_elements(r.data::jsonb) s,
     jsonb_array_elements(s->'campos') c
WHERE jsonb_typeof(c) = 'array' AND jsonb_array_length(c) = 3 AND coalesce(c->>2, '') <> ''
GROUP BY 1 ORDER BY 2 DESC;
```

As 70 respostas WhatsForm com `nome_do_aniversariante` são as MESMAS 70 com
`idade_a_completar_do_aniversariante`: hoje cada uma delas abre o cadastro com a observação
"Aniversariante" trazendo só o nome. Zero respostas desde 01/06 têm campo sem chave (formato
anterior à 123).

**3.3 Chaves desconhecidas desde 01/06, além das duas** — todas de contato ou da contratante, que
a FR-012 deixa de propósito só no formulário: `endereco_contratante` (198), `data_evento` (131,
coluna `event_date`), `whatsapp` (131), `nome_contratante` (127), `numero_de_whatsapp` (73),
`nome_completo_contratante` (71), `endereco_empresa` / `representante_legal` / `telefone` /
`razao_social` (6 cada), `nome_responsavel` (4), `nome_completo` (2). Consulta: a de 3.2 com
`r.created_at >= '2026-06-01'` e `c->>0 NOT IN (<todas as chaves de SINONIMOS>)`, com `max(c->>1)`
para ver o rótulo. Nada mais se perde.

**3.4 Forma dos valores** (decide se o texto vai como está):

- Idade WhatsForm desde 01/06 (70): **14** só dígitos, **56** dígitos com texto ("5 anos",
  "4 e 1 ano", dois nomes com idades). Idade nativa (116): 30 só dígitos, 84 com texto, 2 sem
  dígito. Ou seja, `idade.isdigit()` (`pre_evento_ops.py:287`) raramente é verdadeiro nos dois
  vocabulários; o caminho comum é a junção por vírgula, e o resultado lê bem nos dois casos
  ("Nome, 5 anos").
- Assessoria WhatsForm desde 01/06 (36): **36** parecem telefone (8+ dígitos depois de tirar o
  resto). Assessoria nativa (46): 46 telefone — é campo do tipo `telefone`. Ninguém escreveu
  "não": quem não quis, deixou vazio (e vazio não vira observação).

```sql
-- idade: forma do valor
WITH v AS (
  SELECT r.created_at, c->>0 AS chave, trim(c->>2) AS valor
  FROM form_responses r, jsonb_array_elements(r.data::jsonb) s, jsonb_array_elements(s->'campos') c
  WHERE jsonb_typeof(c) = 'array' AND jsonb_array_length(c) = 3 AND coalesce(c->>2, '') <> ''
    AND c->>0 IN ('idade_a_completar_do_aniversariante', 'idade_aniversariante'))
SELECT chave, created_at >= '2026-06-01' AS desde_0106,
       CASE WHEN valor ~ '^[0-9]{1,3}$' THEN 'so_digitos'
            WHEN valor ~ '[0-9]' THEN 'digitos_e_texto' ELSE 'sem_digitos' END AS forma,
       count(*) FROM v GROUP BY 1, 2, 3 ORDER BY 1, 2, 3;
-- assessoria: trocar a lista de chaves e a forma por
--   regexp_replace(valor, '[^0-9]', '', 'g') ~ '^[0-9]{8,}$'  →  'parece_telefone'
```

**3.5 Destino das 73 respostas WhatsForm desde 01/06** (quem ainda pode abrir o cadastro e quem a
4a vai reler):

| Vocabulário | Destino | `event_link_source` | n | evento futuro (≥ 01/10) |
|---|---|---|---|---|
| WhatsForm | com evento | `auto_client` | 34 | 2 |
| WhatsForm | com evento | `auto_date` | 18 | 5 |
| WhatsForm | com evento | `manual` | 2 | 0 |
| WhatsForm | sem destino | — / resto de vínculo antigo | 19 | — |
| nativo | com evento | `auto_date` / `auto_client` / `manual` / — | 106 | 49 |
| nativo | sem destino | — | 24 | — |
| nativo | encerrado | — | 1 | — |

```sql
SELECT r.data LIKE '%(WhatsForm)%' AS whatsform,
       CASE WHEN r.event_id IS NOT NULL THEN 'com_evento'
            WHEN r.closed_at IS NOT NULL THEN 'encerrado' ELSE 'sem_destino' END AS destino,
       coalesce(r.event_link_source, '-') AS origem, count(*) AS n,
       count(*) FILTER (WHERE e.start_at >= '2026-10-01') AS evento_futuro
FROM form_responses r LEFT JOIN calendar_events e ON e.id = r.event_id
WHERE r.created_at >= '2026-06-01' GROUP BY 1, 2, 3 ORDER BY 1, 2, 3;
```

Leitura: (a) **19** formulários WhatsForm ainda sem destino podem abrir o cadastro da 298 e hoje
chegam sem idade/assessoria — é o ganho imediato do item; (b) o cadastro da 298 grava
`event_link_source = 'manual'` (`event_ops.py:950` → `vincular_formulario_ao_evento`,
`formularios_ops.py:542-558` → `apply_event_link`, `:465-503`, `source="manual"` por padrão) — mas
`manual` também é o que grava "Ligar a evento existente" na tela de formulários
(`destino_ops.py:282`), a aba Comercial do evento (`set_event_form_response`,
`event_ops.py:1173-1206`) e a rota Jinja
(`routes.py:3635`, fora do `server.js`): os **2** são um TETO para os eventos nascidos de
formulário WhatsForm pelo cadastro, e nenhum é futuro: não há o que corrigir retroativamente
neste item; (c) **7** eventos futuros estão ligados a formulário WhatsForm — é o
que a sugestão retroativa de aniversariantes da 4a vai reler, e ela só acha a idade se este item
subir antes. Recontar (a) e (c) em produção: o espelho é de 30/09 e a fila muda todo dia. A
revisão de 02/10 afinou (a), (b) e (c) — ver 3.6.

**3.6 Quanto o item rende de fato (revisão de negócio, 02/10)**

- **Na tela, hoje: 1 formulário.** Das 19 respostas WhatsForm sem destino desde 01/06, 17 têm a
  data informada já passada (a mais antiga, 09/06/2026) e 2 têm data ≥ 01/10: o formulário 2489
  (30/11/2026) e o 2513 (04/04/2049 — data impossível, família da dívida 41). Das 36 com telefone
  de assessoria desde 01/06, 10 estão sem destino e **nenhuma** tem data entre 01/10/2026 e 2027.
  No histórico
  (antes de 01/06) há mais 8 formulários sem destino com a chave da idade e data entre 01/10/2026
  e 2027, e 5 com a da assessoria — só alcançáveis se alguém abrir o cadastro pelo histórico.
- **Para a 4a: 11 eventos futuros.** O "7" de 3.5(c) conta respostas desde 01/06 (são 5 eventos
  distintos). Sem o corte de chegada, 13 respostas com `idade_a_completar_do_aniversariante` estão
  ligadas a **11** eventos com `start_at ≥ 01/10` — é o número que o plano 4a usa (seção 9 de lá).
  A chave nova vale para todas, porque o mapa não olha a data de chegada.
- **Ninguém gravou ainda uma observação vinda do formulário.** `event_observations` tem 47 linhas
  (10 desde 14/09, o deploy da 298) e **zero** com os rótulos que a 298 gera. O teto de "2 eventos"
  de 3.5(b) é, na prática, zero: não há observação incompleta a consertar em evento nenhum.
- **O vocabulário antigo não alcança nada vivo** (premissa 2): a última resposta com
  `qual_a_idade_a_completar` / `qual_o_nome_do_a_aniversariante` chegou em 18/06/2024; zero eventos
  futuros ligados; sem destino com data ≥ 01/10 só os formulários 3671 e 3718.
- **Nenhuma pergunta foi criada no editor**: `form_field_definitions` tem 42 linhas, todas com o
  `created_at` do seed (09/07/2026 16:22). A Q1 e a Q2 (as duas respondidas em 06/10) são sobre o
  futuro; recontado em 06/10 no mesmo espelho: 42 linhas, zero depois do seed, zero com
  "conheceu".

```sql
-- as 19 sem destino: quantas têm festa por vir
SELECT count(*) AS total, count(*) FILTER (WHERE event_date >= '2026-10-01') AS data_futura,
       min(event_date), max(event_date)
FROM form_responses
WHERE created_at >= '2026-06-01' AND data LIKE '%(WhatsForm)%'
  AND event_id IS NULL AND closed_at IS NULL;
-- a chave da idade, sem corte de chegada (trocar a chave para a da assessoria ou as antigas)
WITH f AS (
  SELECT DISTINCT r.id, r.created_at, r.event_id, r.closed_at, r.event_date
  FROM form_responses r, jsonb_array_elements(r.data::jsonb) s, jsonb_array_elements(s->'campos') c
  WHERE jsonb_typeof(c) = 'array' AND jsonb_array_length(c) = 3 AND coalesce(c->>2, '') <> ''
    AND c->>0 = 'idade_a_completar_do_aniversariante')
SELECT f.created_at >= '2026-06-01' AS desde_0106,
       count(*) FILTER (WHERE e.start_at >= '2026-10-01') AS respostas_evento_futuro,
       count(DISTINCT e.id) FILTER (WHERE e.start_at >= '2026-10-01') AS eventos_futuros,
       count(*) FILTER (WHERE f.event_id IS NULL AND f.closed_at IS NULL
                        AND f.event_date >= '2026-10-01' AND f.event_date < '2028-01-01')
         AS sem_destino_com_festa_por_vir
FROM f LEFT JOIN calendar_events e ON e.id = f.event_id GROUP BY 1;
-- observações que a 298 gera, já gravadas em evento
SELECT count(*) FROM event_observations
WHERE label IN ('Tema', 'Aniversariante', 'Espaço', 'Briefing', 'Assessoria',
                'Observações contratuais', 'Personagens pedidos (texto da cliente)');
-- perguntas criadas no editor depois do seed
SELECT count(*) AS total, count(*) FILTER (WHERE created_at > '2026-07-10') AS depois_do_seed
FROM form_field_definitions;
```

## 4. Desenho proposto

**Backend (o único lado que muda)**

- `app/formularios/pre_evento_ops.py:43` — a tupla de `"idade"` passa a
  `("idade_aniversariante", "idade_a_completar_do_aniversariante")`: a chave nativa primeiro (a
  ordem de `_valor`, `:108-112`, é a precedência) e o slug que a carga gravou de fato. O palpite
  `idade_do_aniversariante` sai (premissa 1).
- `pre_evento_ops.py:47` — a tupla de `"assessoria"` passa a
  `("assessoria", "gostaria_que_a_confirmacao_do_evento_seja_com_assessoria_se_sim_digite_o_telefone")`.
- `pre_evento_ops.py:23-24` — o comentário da constante ganha a regra que faltou: slug WhatsForm é
  `field_key_for` do importador aplicado ao rótulo do CSV (`scripts/db/import_whatsform_history.py:331`),
  e chave nova se confere no espelho (consulta 3.2), não se adivinha. E a regra do dono de 06/10
  (Q1 e Q2 = A): pergunta criada no editor de campos não vai ao cadastro — fica nas respostas do
  formulário, como todas; entra no mapa só quando alguém pedir.
- Nada mais muda no extrator: `_campos` (`:96`), `_valor` (`:108`) e `_observacoes` (`:282`) já
  fazem o resto. Com as duas chaves no mapa, a observação "Aniversariante" de uma resposta
  WhatsForm sai "Nome, 5 anos" (ou "Nome, 4 e 1 ano" — o texto da cliente, premissa 3) e a
  observação "Assessoria" passa a existir com o telefone, exatamente como nas respostas nativas.
- **Pergunta criada no editor (1d-Q1 e Q2 = A, 06/10):** nada muda no extrator — chave fora de
  `SINONIMOS` continua sem observação e sem alerta, e a resposta segue aparecendo onde já aparece
  (seção 2, "Onde a resposta de uma pergunta nova já aparece hoje"). Muda só o comentário de
  `:23-24` (bullet acima). As opções B (virar observação do evento) e C (aviso no cadastro, com
  mudança no site) saíram: o dono não as escolheu. A pergunta de marketing é a exceção que chega
  ao evento, pelo 6a, como **canal** (campo da venda), não como observação (seção 9).
- **Filtro "por onde as pessoas vieram" (pedido do dono junto da Q2, 06/10, segunda rodada):**
  não é deste item. Contar e filtrar a resposta de "Como você conheceu a Manto?" a partir das
  próprias respostas do formulário, inclusive das que nunca viraram evento, é do marketing (6a e
  6b, seção 9). O 1d não muda onde nem como a resposta é guardada (seção 2, "Como a resposta fica
  guardada"): o extrator só lê, e só quando a comercial abre o cadastro.

**Contrato** — `GET /api/formularios/respostas/<id>/para-evento` (`formularios_admin_read.py:167`)
não muda de forma nem de RBAC: COMERCIAL e SUPERADMIN recebem 200 (`_CAN_CREATE`,
`app/calendar/routes.py:64`); FINANCEIRO e CASTING, 403 (`_pode_criar_evento`, `:46-50` e
`:175-176`); sem sessão, 401 (`api_login_required`, `app/api_utils.py:45-58`); já com destino, 409
(`:180-183`). O que muda
é só o conteúdo de `observacoes` para respostas WhatsForm, que passa a poder trazer:

```json
"observacoes": [
  { "label": "Aniversariante", "text": "Nome, 5 anos" },
  { "label": "Assessoria", "text": "(11) 9xxxx-xxxx" }
]
```

**Papéis — matriz completa do endpoint (Princípio XIII; nada muda, a spec só transcreve)**

| Quem | `GET …/para-evento` | Por quê |
|---|---|---|
| SUPERADMIN, COMERCIAL | 200 | `_CAN_CREATE` (`app/calendar/routes.py:64`) |
| FINANCEIRO, CASTING, FIGURINO, ENSAIO, MARKETING, ARTISTA_3D, REVENDEDOR_EDUCAMANTO | 403 | fora de `_CAN_CREATE`; o gate é `_pode_criar_evento()` no início da view (`formularios_admin_read.py:175-176`) |
| Talento com sessão do portal | 401 | o portal guarda `session["talent_id"]` (`app/api/portal_auth.py:93`), não um usuário do Flask-Login: `api_login_required` não o reconhece |
| Público (sem sessão) | 401 | `api_login_required` (`app/api_utils.py:45-58`) |

O ARTISTA_3D é o papel que mais confunde: ele LÊ o formulário inteiro na Fila 3D
(`impressoes3d_ops.py:564-589`), mas não abre o cadastro — por isso entra no "deve falhar" do
verify (seção 6, cenário 7). Quem edita: ninguém; o endpoint é só leitura e o item não cria escrita.

**Frontend interno** — nada. `ObservacaoRotulada` já é opcional (`formulariosAdmin.ts:165-168`) e
`somarObservacoesDoFormulario` (`EventCreatePage.tsx:118`, chamada em `:241`) soma o que vier, sem
lista de rótulos. Deploy cruzado sem risco: backend novo com site velho só mostra mais duas
observações; site novo não existe.

**Portal ou público** — nada. O formulário público não muda (a 298 já fixou isso em "Fora de
escopo") e o portal não recebe observações de evento.

**Docs** — a tabela do contrato da 298 (`contracts/pre-evento.md:64`, `:68`, `:71`) passa a
listar as chaves reais e a apontar para `SINONIMOS` em vez de prometer uma lista na
`research.md`; entrada 298b no `docs/03`; `docs/02:396-401` fica como está (passa a ser verdade).
Com a Q1 e a Q2 = A (06/10), "pergunta criada no editor fica nas respostas do formulário" é
**decisão do dono, não dívida**: completa a frase que o contrato já tem ("Chave desconhecida é
ignorada sem erro", `contracts/pre-evento.md:72`) e entra nas Decisões da `spec.md` e na entrada
do `docs/03`. O `docs/05` não ganha dívida (seção 5). O pedido de filtro por origem entra na
`spec.md` como "Fora de escopo: é do 6a/6b".

**O que reusar (Princípio I)** — `_valor` e `_observacoes` (`pre_evento_ops.py:108`, `:282`); o
esqueleto do `verify_298.py`: `_usuario` (`:133`), `_chamar` (`:151`), `_secoes`/`_form`
(`:176-203`), `_para_evento` (`:589`), `limpar` no `finally` (`:716`), prefixo de teste e usuários
descartáveis.

**O que NÃO fazer e por quê**

- Coluna de aniversariante/idade em `form_responses` ou `calendar_events`: é da 4a, que vai decidir
  a estrutura com a conferência da comercial (D12). Aqui é Nível 2 sem migration.
- Script retroativo sobre eventos já criados: no máximo 2 nasceram de formulário WhatsForm pelo
  cadastro e nenhum é futuro (3.5b); a sugestão nos eventos agendados é da 4a.
- Normalizar a idade ("4 e 1 ano" → dois aniversariantes): da 4a; aqui o texto vai como a cliente
  escreveu, como já vai no vocabulário nativo.
- Trocar `field_key` dos campos nativos para o slug do rótulo: `update_field` os mantém imutáveis
  de propósito (`formularios_ops.py:667-668`) e 131 respostas nativas já gravaram as chaves curtas.
- Mexer no importador ou reimportar: carga única, gitignored, e o próximo import (se houver) gera
  os mesmos slugs, que o mapa passa a conhecer.
- Incluir o vocabulário WhatsForm anterior a 01/06 (premissa 2).
- Construir aqui o filtro "por onde as pessoas vieram" sobre as respostas do formulário (pedido do
  dono junto da 1d-Q2, 06/10): é do 6a/6b (seção 9); este item não cria coluna, índice nem tela
  para isso.

## 5. Arquivos a tocar

**Backend**

- `app/formularios/pre_evento_ops.py` — as tuplas `"idade"` (`:43`) e `"assessoria"` (`:47`) e o
  comentário de `SINONIMOS` (`:23-24`). Único arquivo de código.

**Specs**

- `specs/298b-sinonimos-do-formulario/spec.md` (novo) — curto, no formato do Nível 2 da
  constituição 3.0.0, modelo `263b` (premissa 14 e "Acréscimos da crítica de completude" abaixo;
  o `267b`, com Sintoma/Causa/Solução, é anterior a ela). As respostas da Q1 e da Q2 (06/10), com
  as palavras do dono, entram em "Decisões"; o pedido de filtro por origem que veio com a Q2 entra
  em "Fora de escopo", apontando para o 6a/6b.
- `specs/298b-sinonimos-do-formulario/verify_298b.py` (novo), `verify_298b_saida.txt` e
  `verify_298b_primeira_falha.txt` (a rodada contra a `main` sem a correção — prova por mutação).
- `specs/298-formulario-vira-evento/contracts/pre-evento.md` — linhas 64 e 68 com as chaves reais
  dos dois vocabulários; linhas 71-72 deixam de apontar para `research.md` e apontam para
  `SINONIMOS`, e a frase "Chave desconhecida é ignorada sem erro" (`:72`) ganha a regra da Q1 e
  da Q2 (06/10): pergunta criada no editor fica nas respostas do formulário e não vai ao cadastro
  do evento (decisão do dono).
- `.specify/feature.json` — apontar para a pasta nova antes de qualquer `/speckit-*` (CLAUDE.md
  §0); no Nível 2 só o `/speckit-clarify` se aplica.

**Docs**

- `docs/03_HISTORICO_MUTACOES.md` — entrada "298b" no topo e linha na tabela do índice
  (append-only). Motivação: fato 5 e recontagem; pegadinha: o verify da 298 passou 17/17 porque a
  fixture WhatsForm não tinha idade nem assessoria, e o mapa adivinhou o slug em vez de ler o
  espelho.
- `docs/05_DIVIDA_TECNICA.md` — **nada** (mudou em 06/10). A dívida "campo criado no editor é
  ignorado em silêncio pelo cadastro" só existia enquanto a Q1 estava aberta; com a Q1 e a Q2 = A
  (06/10), ficar nas respostas do formulário é a regra do dono, registrada no contrato da 298, na
  `spec.md` e no `docs/03`. A consulta 3.3 segue como prova de que hoje nada mais se perde.
- `docs/02` e `docs/04` — nada: o texto de `docs/02:396-401` passa a ser verdadeiro; o `docs/04`
  não fala de vocabulário de chave.

**Acréscimos da crítica de completude (02/10)**

- **Formato da `spec.md`**: a constituição 3.0.0 (Princípio VI, Nível 2) pede, no mínimo, o
  cabeçalho Branch · Created · Status · Migration e as seções "O pedido", "O que muda",
  "Verificação" e "Fora de escopo". O `267b` (02/09) é anterior a ela e usa Sintoma/Causa/Solução;
  o modelo a seguir é o `263b` (`specs/263b-hotfix-proxy-vazamento-sockets/spec.md`, 11/09): "O
  pedido", "O que foi encontrado", "Causa", "O que muda", "Decisões", "Verificação", "Como
  conferir em produção", "Fora de escopo". Ao fechar, a spec é marcada **Entregue** com o resultado
  do verify (portão do Nível 2). Premissa 14.
- **`.specify/feature.json`** é versionado e hoje aponta para `specs/303-sync-nao-apaga-venda`: a
  troca entra no commit (por caminho), senão o `git status --short` não fecha limpo.
- **`docs/01`** — nada a mudar, conferido: `:1339` descreve o `GET …/para-evento` apontando para
  `contracts/pre-evento.md` e `:1592` é a linha do gate `_pode_criar_evento()` na tabela do §4.3;
  nenhuma das duas cita chave. O portão "docs/01, docs/02 e docs/03 sempre" fecha com "sem mudança"
  nos dois primeiros, dito na spec.
- **`docs/05`** — sem dívida nova desde a resposta de 06/10 (bullet "Docs" acima). *Texto de
  02/10, superado:* "a dívida nova recebe o próximo número livre no fechamento" (a tabela ia até
  a 87, `:507-509`).
- **Nenhum outro texto guarda o palpite**: `grep -rn idade_do_aniversariante` fora de
  `docs/backlog/` só acha `pre_evento_ops.py:43`; os dois slugs reais só aparecem no
  `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:48`, `:67-68`). `quickstart.md`, `data-model.md` e `tasks.md`
  da 298 não precisam de correção.
- **Commit por caminho** (nunca `git add -A`; `docs/backlog/` segue untracked e fora):
  `app/formularios/pre_evento_ops.py`, `specs/298b-sinonimos-do-formulario/`,
  `specs/298-formulario-vira-evento/contracts/pre-evento.md`, `.specify/feature.json` e
  `docs/03_HISTORICO_MUTACOES.md` (o `docs/05` saiu da lista em 06/10: com a Q1 e a Q2 = A não há
  dívida a registrar).

**Frontend, portal, scripts** — nenhum.

## 6. Verificação

`specs/298b-sinonimos-do-formulario/verify_298b.py`, contra o `manto_local`, com `DATABASE_URL` de
`.local-db-url`, `FLASK_ENV=development` e `MANTO_SEM_THREADS=1`; reusa os helpers do
`verify_298.py` (seção 4). Só leitura na API (o endpoint não grava; o detalhe da resposta, usado
no W5, só marca como lidas as notificações do próprio usuário, `formularios_admin_read.py:140-141`,
e o usuário descartável não tem nenhuma), então não há cenário de escrita a conferir por conexão
separada; as fixtures são `FormResponse` descartáveis com prefixo de teste e
usuários descartáveis, limpos no `finally`. Nenhum `EventRole`, nenhum evento, nenhum Google.

Cenários:

1. **W1, carga WhatsForm completa** — resposta com `nome_do_aniversariante`,
   `idade_a_completar_do_aniversariante = "5 anos"` e o slug longo da assessoria com um telefone
   fictício (`_tel(n)`), seção "Contrato Padrão (WhatsForm)" — o `_secoes` da 298
   (`verify_298.py:176-179`) fixa a seção "Dados" e usa a chave como rótulo, então o 298b precisa
   de um parâmetro `secao`/rótulo ou de um helper próprio; o extrator ignora o nome da seção, que
   só importa para o `LIKE '%(WhatsForm)%'` das contagens. `GET …/para-evento` como COMERCIAL →
   `observacoes` contém **exatamente** `{"label": "Aniversariante", "text": "<nome>, 5 anos"}` e
   `{"label": "Assessoria", "text": "<telefone>"}`. Asserção pelo TEXTO, não por "rótulo presente":
   a asserção fraca de `verify_298.py:606-607` foi o que deixou o defeito passar.
2. **W2, idade só dígitos** — `idade_a_completar_do_aniversariante = "5"` → `"<nome>, 5 anos"`
   (ramo `isdigit`, `pre_evento_ops.py:287`). Com W1, cobre os dois ramos de `_observacoes`.
3. **W3 e W4, metade só** — W3 com idade e sem nome → `"5 anos"`; W4 com nome e sem idade →
   `"<nome>"` (comportamento atual, não pode regredir). Nenhuma observação "Assessoria" quando o
   campo está vazio ou ausente.
4. **Prova por mutação** — rodar o verify ANTES da correção: o cenário 1 tem de falhar e a saída
   fica em `verify_298b_primeira_falha.txt` (padrão de `verify_298_primeira_falha.txt`). Verify
   que já nasce verde não prova nada (Princípio VIII).
5. **N1, nativa (regressão)** — `nome_aniversariante` + `idade_aniversariante` + `assessoria` →
   as mesmas observações de hoje, texto idêntico; e, numa resposta com as DUAS chaves de idade, a
   nativa vence (documenta a precedência da tupla).
6. **W5, pergunta criada no editor (prova da Q1 e da Q2 = A, 06/10)** — resposta com uma chave
   fora do mapa (uma pergunta inventada para o teste, não a de marketing — essa é do 6a) e valor
   preenchido → `GET …/para-evento` como COMERCIAL devolve 200, **nenhuma** observação com esse
   rótulo e nenhum alerta novo; e `GET /api/formularios/respostas/<id>` (o detalhe,
   `formularios_admin_read.py:127-164`) traz o campo, com rótulo e valor, em `data_sections` — as
   duas metades da resposta do dono: não vai ao evento (Q2 = A) e "aparece normal nas respostas
   do formulário" (Q1). O filtro por origem que o dono pediu junto da Q2 não tem cenário aqui: é
   do 6a/6b (seção 9).
7. **Deve falhar (RBAC)** — FINANCEIRO e CASTING em `GET …/para-evento` de W1 → exatamente 403;
   sem sessão → 401. O `cen_15` da 298 já cobre o FINANCEIRO; o 298b tem o seu próprio "deve
   falhar" para não depender do verify da mãe.
8. **Regressão da mãe** — `verify_298.py` continua 17/17 (o `cen_11` não muda). É o único verify
   que chama `/para-evento` (`grep -rl para-evento specs/*/verify_*.py`: o da 273 só casa pelo nome
   da pasta `273-orcamento-para-evento`); nenhum outro quebra.
9. **Deve falhar, completo (acréscimo de 02/10)** — o cenário 7 ganha o ARTISTA_3D → 403 (lê o
   formulário na Fila 3D, não abre o cadastro; matriz na seção 4). O talento do portal (401) não
   precisa de fixture: é o mesmo ramo do "sem sessão".

**Como o verify se monta (acréscimo de 02/10)**

- **Arquivo autocontido — copia os helpers, não importa o `verify_298.py`.** O verify da mãe chama
  `create_app()` no nível do módulo (`verify_298.py:88`) e troca `_rotas.insert_event` (`:103`);
  importá-lo sobe um segundo app. Nenhum verify de `specs/` importa outro. Premissa 13.
- **`PREFIX = "__v298b_"`.** No `LIKE`, `_` é curinga: o `limpar` da mãe (`contact_name LIKE
  '__v298_%'`, `verify_298.py:718`) também casa `__v298b_…`. Em sequência é inofensivo (cada um
  limpa no próprio `finally`); nunca rodar os dois ao mesmo tempo.
- **`limpar` próprio.** O da mãe só apaga os usuários `comercial`, `financeiro` e `casting`
  (`verify_298.py:734`); o do 298b lista os seus (mais o `artista3d`), com `roles.clear()` antes.
- **Guarda do Google mantida** (`_google_falso` + "chamadas ao Google: 0" na última linha), mesmo
  sem nada que chame o Google: é a prova barata de que o extrator continua puro.
- **A precedência de N1 é sintética**: nenhuma das 1.576 respostas do espelho mistura os dois
  vocabulários (0 com a chave WhatsForm da idade e uma chave nativa). O cenário documenta a ordem
  da tupla; não corrige dado real.

**Classes de cenário conferidas (acréscimo de 02/10) — o que não vira cenário e por quê**

- **Erro**: JSON corrompido → `data_sections` devolve `[]` (`app/models.py:2040`) → `observacoes:
  []`, 200. Não muda. Os valores das duas chaves são todos `string` no espelho (983 ocorrências de
  cada, uma por resposta — sem chave repetida na mesma resposta).
- **Vazio**: é o caso mais comum — 772 das 983 respostas com a chave da assessoria e 263 das 983
  com a da idade têm valor vazio; `_campos` (`:103`) descarta e a observação não nasce (W3/W4).
  Valor que não é telefone: 4 respostas (2801, 2804, 2817, 2840), todas de 10/2025 com festa em
  11/2025, valor de 2 dígitos — viraria "Assessoria: 11" só se alguém abrisse o cadastro delas
  pelo histórico. Sem tratamento (premissa 4); o maior valor da assessoria tem 15 caracteres, o
  da idade, 76 — cabem em `event_observations.content` (`Text`).
- **Concorrência**: `GET` puro, sem escrita nem cache de servidor. Duas comerciais abrem o mesmo
  formulário, as duas recebem 200; a segunda a salvar leva o 409 do `POST /api/events` (298,
  inalterado).
- **Evento cancelado, sumido do Google (303), de grupo (055/299), vindo do Google, no passado**: o
  endpoint só atende resposta SEM evento (409 se `event_id` existe, `:180-183`); o estado do evento
  não entra. Evento apagado devolve o formulário à fila (`app/calendar/routes.py:304-306`), e o
  cadastro reaberto passa a trazer as duas observações. Formulário com data no passado abre
  normalmente (17 dos 19 de 3.6). `_eventos_da_cliente` (`:302-322`) não muda — e a lista "não
  é um destes?" que ela monta já tira o evento cancelado (`eventos_livres_por_telefone`,
  `destino_ops.py:454`), como pede a regra geral da 1c-Q2 (06/10, segunda rodada: evento
  cancelado não aparece em lista de escolha; formulário não se liga a cancelado).
- **Tipo de formulário**: as duas chaves só existem em `form_type = 'comum'` (720 e 211
  respostas); corporativo e EducaManto não são tocados.
- **Pagamento programado/recorrente, e-mail, Google, portal, público, mobile**: não se aplicam —
  sem escrita, sem efeito externo (Princípio XIV sem trava nova), sem superfície pública
  (Princípio X).

**Tela aberta — o que faltava dizer (acréscimo de 02/10)**

- **Qual formulário**: 2531 ou 2532 (WhatsForm, sem destino, com idade E assessoria; há dez assim
  no espelho — 2492, 2502, 2514, 2515, 2547, 2548, 2549, 2550 são os outros). O 2489, único com
  festa por vir, tem só a idade. Caminho direto: `/events/new?form_response_id=2531`
  (`App.tsx:98`, `EventCreatePage.tsx:143`).
- **NÃO clicar em Salvar.** `POST /api/events` chama `_insert_event` (`app/api/agenda_write.py:880`)
  sem trava de ambiente — `CALENDAR_SUPPRESS_EVENT_WRITES` só é lido em `sumico_ops.py:713` — e o
  `manto_local` tem o token real do Google: salvar cria o evento na agenda da empresa. A
  conferência termina ao ver o `ObservacoesBlock` preenchido.

Portões além do verify: `ruff check app/formularios/pre_evento_ops.py`; `cd frontend && npm run
typecheck` roda mesmo sem TS tocado (custa um minuto e fecha a lista da constituição); **tela
aberta** (skill `manto-conferir-tela`): no ERP contra o `manto_local`, abrir "Criar evento com os
dados desta resposta" de um dos 19 formulários WhatsForm sem destino (consulta 3.5) e ver a
observação "Aniversariante" com a idade e a "Assessoria" com o telefone no `ObservacoesBlock`;
e-mail real travado por `FLASK_ENV=development` (o endpoint não envia nada, mas o app sobe
inteiro).

## 7. Dúvidas de implementação (para o dono responder)

### Q1 — Quando você criar uma pergunta nova no formulário da cliente, a resposta dela deve aparecer sozinha no cadastro do evento (como observação), só gerar um aviso, ou continuar apenas no formulário?

**Por que importa:** hoje o "Criar evento com os dados desta resposta" só copia para o evento as
perguntas que o sistema já conhece (tema, aniversariante, espaço, briefing, assessoria…). Pergunta
criada depois no editor fica guardada e visível no detalhe do formulário, mas não vai para o evento
e ninguém é avisado. A resposta decide se este item continua pequeno (só a idade e o telefone da
assessoria) ou ganha uma regra nova, que vale para toda pergunta futura. Até 30/09 ninguém criou
pergunta nova (as 42 do formulário são as originais), e a "Como você conheceu a Manto?" **não
depende desta resposta**: o item de marketing (6a) leva o canal ao evento por caminho próprio (D8).

**Recomendado:** Opção A — não existe hoje nenhuma pergunta nova para aproveitar, a de marketing
já tem caminho próprio, e a observação do evento é lida por toda a equipe interna que abre o
evento: copiar sozinha qualquer pergunta nova levaria para lá também um dado pessoal que um dia se
pergunte (um RG, por exemplo). Fica anotado como pendência conhecida, para quem criar pergunta nova
saber que ela não vai ao evento sem pedir.

| Opção | Descrição |
|---|---|
| A | Continua só no formulário, como hoje. O item entrega a idade e o telefone da assessoria e mais nada; pergunta nova que precise ir ao evento é pedida caso a caso. O item fica pequeno. |
| B | Toda pergunta nova vira observação do evento, com o enunciado como rótulo (ex.: "Tem restrição alimentar?: glúten"), como as outras que já vêm do formulário. Vale para qualquer pergunta futura sem pedir nada; em troca, tudo o que se perguntar passa a ser visto por toda a equipe interna no evento, e o item deixa de ser pequeno. A pergunta de marketing fica de fora (vai como canal, pelo 6a). |
| C | A resposta não é copiada: o cadastro mostra um aviso "este formulário tem respostas que não vieram para o evento: <perguntas>" e a comercial abre o formulário se quiser. Não expõe nada, mas mexe na tela do Novo evento — o item cresce e passa a subir com o site junto. |

**Resposta do dono:** A (provável — ver a confirmação na Q2) — "Como terá uma pergunta nova, ela deve agir como as outras. Aparece normal nas respostas do formulário." *(06/10/2026)*

**Leitura:** a resposta da pergunta nova aparece normalmente nas respostas do formulário, como as demais. "Agir como as outras" também pode querer dizer a B (virar observação do evento, como as perguntas que já vão para o cadastro) — por isso a confirmação.

**Consequência no plano:** aplicada como A — resumo, seções 2, 4, 5, 6 (W5), 8 (premissas 10 e 11), 9 e 10; a C saiu; a B ficou numa linha da seção 4, à espera da Q2. *[06/10, segunda rodada]* Com a Q2 = A, a linha da B saiu da seção 4.

### Q2 — Confirmação (nasceu da resposta de 06/10): a resposta de uma pergunta nova que você criar fica só nas respostas do formulário, ou também vai para o evento como observação, como as perguntas que já vão?

**Por que importa:** na Q1 você escreveu que a pergunta nova "deve agir como as outras" e
"aparece normal nas respostas do formulário". Aparecer nas respostas já é assim para toda
pergunta, e não muda. A diferença está no que acontece quando a comercial cria o evento a partir
da resposta: no formulário da cliente, hoje **toda** pergunta é aproveitada no cadastro — umas
preenchem o evento (data, hora, endereço, tipo, pagamento, personagens), outras viram observação
do evento (tema, aniversariante e idade, espaço, assessoria, observações) e as de contato vão para
a ficha da cliente (nome, WhatsApp, e-mail, CPF, endereço). Só quatro perguntas do formulário
corporativo (os dados do responsável) ficam só nas respostas. Então "agir como as outras" pode ser
"aparecer nas respostas" (A) ou "ser aproveitada no evento, como as do formulário da cliente" (B),
e a escolha decide quem passa a ver o que a cliente respondeu e o tamanho deste item. A "Como
você conheceu a Manto?" fica fora desta conta: ela chega ao evento de qualquer jeito, como canal
da venda, pelo item de marketing (6a).

**Recomendado:** A — é a leitura direta de "aparece normal nas respostas do formulário"; a única
pergunta nova prevista (a de marketing) já tem caminho próprio até o evento; e o item, que
destrava os aniversariantes (4a), continua pequeno. Com a B, tudo o que um dia se perguntar à
cliente passa a aparecer no evento para toda a equipe interna, sem ninguém escolher. Se uma
pergunta nova precisar ir ao evento, pede-se aquela, caso a caso. A B é a leitura ao pé da letra
de "agir como as outras" (no formulário da cliente, todas vão ao cadastro) e é a escolha certa se
você quer que toda pergunta futura chegue ao evento sem pedir.

| Opção | Descrição |
|---|---|
| A | Fica só nas respostas do formulário — na tela Formulários (Comercial, Financeiro e Superadmin), na mensagem de WhatsApp que a cliente manda e, nos eventos com impressão 3D, na Fila de Impressão 3D, como todas as perguntas. Não vai ao cadastro do evento. Quem vê não muda. O item continua pequeno: só a idade e o telefone da assessoria. |
| B | Também vai para o evento: ao criar o evento a partir do formulário, cada pergunta nova vira uma observação com o enunciado como título (ex.: "Tem restrição alimentar?: glúten"). Passa a ser vista por toda a equipe interna que abre o evento (Casting, Figurino, Ensaio, Marketing…) — não pelo elenco nem pela cliente. O item passa de pequeno a médio, ainda sem tela nova. |

**Resposta do dono:** A — "A, porém no futuro eu vou querer fazer filtros para ver por onde as pessoas vieram, por exemplo, para análise de marketing. Então espero que seja possível mesmo com a resposta não indo para o evento." *(06/10/2026, segunda rodada)*

**Leitura:** a resposta de pergunta nova fica só nas respostas do formulário; o item continua pequeno. O pedido de filtrar "por onde as pessoas vieram" é do marketing (6a e 6b): a resposta de "Como você conheceu a Manto?" tem de poder ser filtrada e contada a partir das próprias respostas do formulário, inclusive das que nunca viraram evento.

**Consequência no plano:** aplicada como A, sem ramificação — cabeçalho, resumo, seções 2 (como a resposta fica guardada), 4 (sem a linha da B; o filtro é do 6a/6b), 5, 6 (W5), 8 (premissas 10 e 11), 9 (bullet do 6a/6b) e 10; registro na seção 11 (06/10, segunda rodada).

## 8. Premissas que tomei sozinho

1. **O palpite sai do mapa.** `idade_do_aniversariante` tem zero ocorrências em 1.576 respostas;
   `SINONIMOS` passa a listar só o que chega. Sem efeito prático — se o dono preferir manter, custa
   nada.
2. **O vocabulário WhatsForm anterior a 01/06 fica fora** (`qual_a_idade_a_completar`,
   `qual_o_nome_do_a_aniversariante`: 346 e 360 respostas, todas antes do corte). Dos 15
   formulários antigos sem destino com data informada ≥ 01/10, **13** já usam o slug recente (a
   correção os cobre, se alguém abrir o cadastro pelo histórico) e os 2 com vocabulário antigo são
   os formulários 3671 (data 09/03/2027, chegou em 12/2023) e 3718 (data 09/12/2029, chegou em
   11/2023 — dívida 41). Dos 15, quatro têm data em 2029 ou depois. A Home começa no corte; o mapa
   documenta o que a Home oferece. Revisão de 02/10: a última resposta com o vocabulário antigo
   chegou em 18/06/2024 e nenhum evento futuro está ligado a uma delas (3.6) — a 4a também não
   perde nada com isso. Por isso fica premissa, não pergunta.
3. **A idade entra como a cliente escreveu** ("4 e 1 ano", "Nome (6 anos) e Nome (4 anos)"),
   sem normalizar nem separar aniversariantes: 80% dos valores têm texto (3.4), e estruturar é
   da 4a, com a conferência da comercial (D12).
4. **O rótulo "Assessoria" fica** e o texto é o telefone, como já é nas 46 respostas nativas.
   Campo vazio não vira observação (ninguém escreveu "não"; quem não quis deixou em branco).
5. **Nada retroativo neste item.** No máximo 2 eventos nasceram de formulário WhatsForm pelo
   cadastro e nenhum é futuro (3.5b) — e nenhum evento do espelho guarda observação vinda de
   formulário (3.6), então não há observação incompleta a consertar. A sugestão de aniversariantes
   nos eventos já agendados é o script da 4a que o dono roda no Shell do Render ("O que é do
   dono"). Recontar a consulta de 3.6 em produção antes do specify: se aparecer evento futuro com
   a observação "Aniversariante" sem idade, vira pergunta ao dono (corrigir à mão ou deixar).
6. **Sem coluna nova e sem tocar `form_field_definitions`**: `field_key` é imutável desde a 123 e
   as 131 respostas nativas já gravaram as chaves curtas.
7. **O importador não muda**: `scripts/db/import_whatsform_history.py` é gitignored e de uso único;
   se rodar de novo, gera os mesmos slugs, que o mapa passa a conhecer.
8. **O verify afirma o texto exato e prova por mutação** (primeira falha registrada): a asserção
   "rótulo presente" da 298 foi o que deixou o defeito passar 17/17.
9. **A correção do contrato é no `contracts/pre-evento.md` da 298**, não num contrato novo: o
   `pre_evento_ops.py:11` aponta para lá e a spec da mãe é a fonte do mapa campo → evento.
10. **Nível 2 e tamanho P, com a Q1 e a Q2 = A (06/10).** Sem ramificação: as opções B (pergunta
    nova vira observação do evento, que levaria o item a M) e C (aviso no cadastro, que tocava o
    frontend) saíram com as respostas.
11. **Sem efeito desde a Q2 = A (06/10, segunda rodada).** Valia só se a Q2 voltasse B: a regra
    para reconhecer "pergunta nova" (chave fora das 42 do seed da 123, com as de contato e as de
    canal do 6a fora). Com a A nada disto se constrói. O fato que ela guardava continua na seção
    2: `is_system = False` não distingue campo do editor de campo do seed (25 das 42 têm `False`).
12. **A observação continua visível a todo papel interno que abre o evento**
    (`app/api/agenda_read.py:908-919`), como a 298 já faz com o nome do aniversariante e, nas
    respostas do site, com a idade e o telefone da assessoria: o item não muda quem vê, só completa
    o texto. Não vai ao Google Agenda, ao convite, ao e-mail nem ao portal. Quem vê o
    aniversariante é assunto da 4a (D11). Com a Q1 e a Q2 = A, a resposta de pergunta nova também
    não muda de público: segue com quem já vê as respostas do formulário (seção 2).
13. **O `verify_298b.py` é autocontido** (crítica de 02/10): copia os helpers da mãe em vez de
    importá-la (`create_app()` no nível do módulo, `verify_298.py:88`), com `PREFIX = "__v298b_"`,
    `limpar` próprio e a guarda do Google mantida. Detalhe na seção 6.
14. **A `spec.md` segue o formato do Nível 2 da constituição 3.0.0** ("O pedido", "O que muda",
    "Verificação", "Fora de escopo"), no modelo do `263b` — não o do `267b`, que é anterior a ela
    (crítica de 02/10; seção 5).

## 9. Dependências e encavalamento

- **4a — Aniversariantes no evento e no portal (D11 + D12)** depende deste item: vai ler
  `_valor(campos, "aniversariante")` e `_valor(campos, "idade")` (ou o que decidir estruturar em
  cima de `SINONIMOS`), e a sugestão retroativa nos eventos já agendados só acha a idade dos 11
  eventos futuros ligados a formulário WhatsForm (3.6; 5 deles com resposta desde 01/06) se as
  chaves já estiverem no mapa. O plano 4a (seção 4 de lá) **tira a observação "Aniversariante"**
  do cadastro e põe um bloco próprio no lugar: quando a 4a subir, os cenários do verify deste item
  que afirmam `"<nome>, 5 anos"` são re-apontados para a chave nova, e o que sobra deste item na
  tela é só a "Assessoria". O que dura é a chave no mapa. A 4a deve levar ao dono a pergunta que
  não cabe aqui: o formulário público ganha campos por aniversariante (nome e idade × N), já que
  hoje "4 e 1 ano" chega num campo só? *(06/10, segunda rodada)* Com a Q2 = A, pergunta criada no
  editor não vai sozinha ao evento: se a 4a criar campos novos no formulário, eles só chegam ao
  cadastro se a própria 4a os puser no mapa — é o "pede-se caso a caso" da regra.
- **6a — Marketing: canal do cliente (D8 + D9)**: a pergunta que o dono cria agora no editor
  nasce com slug do rótulo e `is_system = False`; o extrator a ignora até a 6a subir — com a
  Q1 e a Q2 = A, como qualquer pergunta nova. **Ela entra no cadastro do evento por outro
  caminho, o 6a**, e não como observação: `extrair_para_evento` passa a devolver o canal em
  `valores` (`canal_aquisicao`, com a marca "do formulário" e alerta quando o texto não casa) e o
  vínculo tardio (`apply_event_link`) grava o canal no evento que ainda não tem um (plano 6a, 4.3;
  e 4.7: "Não copiar a resposta de marketing para uma observação do evento"). Nada a combinar
  entre os dois itens além do arquivo: com a Q2 = A não há lista de exclusão a montar. O plano 6a
  (seção 9 de lá) já registra, na segunda rodada, que as opções B e C da 1d saíram.
- **6a e 6b — o filtro "por onde as pessoas vieram" (pedido do dono junto da 1d-Q2, 06/10,
  segunda rodada)**: "no futuro eu vou querer fazer filtros para ver por onde as pessoas vieram
  … espero que seja possível mesmo com a resposta não indo para o evento". É do marketing: a
  resposta de "Como você conheceu a Manto?" tem de poder ser filtrada e contada a partir das
  próprias respostas do formulário, inclusive das que nunca viraram evento. Os dois já o
  desenharam na segunda rodada: o 6a guarda o canal que a cliente escolheu num campo próprio da
  resposta, que dá para filtrar e contar, ligada a evento ou não (premissa 32 de lá); se alguma
  tela já usa esse campo nesta entrega é a 6a-Q8, aberta; e o 6b só conta formulários por canal
  se a 6a-Q8 for C ou D (premissa 33 de lá). Este item não ajuda nem atrapalha: as respostas
  continuam guardadas como hoje, toda pergunta com chave fixa, rótulo e valor, inclusive nos
  formulários sem destino e encerrados (seção 2, "Como a resposta fica guardada"); o 1d não grava
  nada.
- **4c — Ficha de acessórios** usa o padrão de observação rotulada no mesmo `ObservacoesBlock`
  ("no padrão do aniversariante", premissa do PLANO para a D10), mas não toca `pre_evento_ops`
  nem o endpoint. Sem conflito. **Corrigido em 02/10 (crítica de completude):** a frase acima
  deixou de valer — o plano 4c derrubou a premissa do PLANO (a observação rotulada não tem gate
  de papel, edição nem autor), ganhou migration própria e não toca em observação, no
  `ObservacoesBlock`, no `EventCreatePage` nem no `pre_evento_ops` (plano 4c, resumo e seção 9;
  `ENCAVALAMENTO.md` 5.3, item 4). A conclusão é a mesma: nenhum arquivo em comum.
- **Mesmo arquivo, três itens** (`ENCAVALAMENTO.md` 4.9): `pre_evento_ops.py` é editado pelo 1d
  (`SINONIMOS`), pela 4a (`_observacoes`, chave nova em `extrair_para_evento`) e pelo 6a
  (`_cadastro`, `_MENSAGENS`). Conflito de merge trivial; o 1d sobe primeiro e os outros dois
  rebaseiam.
- **1b, 1c, 2a** (dinheiro do cancelamento, cancelados, cancelamento pelo sistema): `cancel_ops`,
  financeiro, agenda — nenhum arquivo, tabela ou tela em comum.
- **2b, 3a, 3b, 4b, 5a, 6b**: nenhum arquivo, tabela ou tela em comum.
- **303 (em produção)**: não tocou formulários; nada a reaproveitar nem alterar. A 303 mexeu em
  `notificacoes_ops.py`, que a 298 usa em `apply_event_link`, mas este item não passa por lá.
- **Migrations**: nenhuma; sem conflito com as da 1b (2 tabelas) nem com a da 303.
- **Ordem**: não depende de ninguém e deve subir ANTES da 4a. Pode ir em qualquer deploy noturno,
  inclusive sozinho; não precisa esperar a 1b/1c.

## 10. Esteira e tamanho

- **Nível 2** (CLAUDE.md §3): hotfix de feature entregue, herda o número com sufixo — `298b`. Um
  arquivo de código, um domínio, sem migration, sem endpoint, sem tela. Pasta
  `specs/298b-sinonimos-do-formulario/` criada à mão (spec no modelo `263b`, premissa 14), branch
  `298b-sinonimos-do-formulario` da `main`, `verify_298b.py` (toca comportamento), entrada no
  `docs/03`. `.specify/feature.json` apontando para a pasta; no Nível 2 só o `/speckit-clarify`
  se aplica, e aqui não tem o que perguntar: a Q1 e a Q2 foram respondidas em 06/10. Cresce
  (coluna, segundo domínio)? Vira Nível 1 antes de codar — não é o caso.
- **Tamanho P**: o diff de código tem quatro ou cinco linhas (a tupla da assessoria quebra em
  duas por causa do slug de 81 caracteres; `E501` está em `ignore` no `pyproject.toml`, então o
  `ruff check` não reclamaria nem da linha inteira); o grosso é o verify (≈150 linhas) e docs.
- **Tarefas (≈9)**: T1 `spec.md`; T2 `verify_298b.py` com W1–W5, N1 e o "deve falhar"; T3 rodar o
  verify ANTES da correção e guardar `verify_298b_primeira_falha.txt`; T4 editar `SINONIMOS` e o
  comentário; T5 `verify_298b` verde + `verify_298` 17/17; T6 `ruff check` no arquivo; T7 tela
  aberta no `manto_local` com um formulário WhatsForm sem destino; T8 contrato da 298 (linhas
  64/68/71-72, com a regra da Q1 e da Q2) e `docs/03` — sem `docs/05`, porque com a Q1 e a Q2 = A
  não há dívida; T9 commit `fix(298b): …` e merge quando o dono pedir.
- **Migrations**: nenhuma. **Scripts no Shell do Render**: nenhum. **Variável de ambiente**: nenhuma.
- **Pré-specify, em produção (só leitura)**: recontar 3.1 (formulários desde 01/06), 3.2 (as duas
  chaves), 3.5 (WhatsForm sem destino e eventos futuros ligados) e 3.6 (festa por vir, observações
  já gravadas, perguntas criadas no editor) — o espelho é de 30/09 e a fila muda todo dia.
- **Deploy**: só backend, sem janela de contrato (o site não muda). Agrupar no próximo deploy
  noturno. Prova pós-deploy: com sessão de Comercial, `GET /api/formularios/respostas/<id>/para-evento`
  de um dos formulários WhatsForm sem destino (id da recontagem) devolvendo a observação
  "Aniversariante" com a idade — e `git log --oneline -1` batendo com o cabeçalho do `docs/03`.
- **Acréscimos da crítica de completude (02/10)**:
  - *Tarefas*: a estimativa (≈9) bate com o desenho. O T1 inclui o que a seção 5 lista e a lista
    de tarefas não dizia — pasta criada à mão, branch `298b-sinonimos-do-formulario` da `main` e
    `.specify/feature.json` apontado (hoje em `specs/303-sync-nao-apaga-venda`); o T2 leva o
    ARTISTA_3D no "deve falhar"; o T7 para antes do Salvar (seção 6); o T8 marca a `spec.md` como
    **Entregue** com o resultado do verify e registra "docs/01 e docs/02 sem mudança". Continua P.
  - *Pré-requisitos fora da conta*: só a recontagem em produção. *(06/10, segunda rodada: a
    confirmação da Q2 veio A; o tamanho fica P, sem ramificação — premissa 10.)*
  - *Deploy*: "só backend" vale para o contrato, não para a janela — todo push na `main`
    redeploya os DOIS serviços web (`render.yaml:2`), com ~1 min de 502. Por isso vai em lote, à
    noite.
  - *Rollback*: `git revert` do commit de código. Nada é gravado (endpoint só de leitura, sem
    migration, sem script), então não há dado a desfazer.
  - *Prova pós-deploy sem dado pessoal*: a resposta traz nome e idade de criança e telefone;
    no `docs/03` e na `spec.md` registra-se só "observação Aniversariante com idade: sim;
    Assessoria presente: sim" e o id do formulário — nunca o texto. Serve sessão de Comercial ou
    de Superadmin; sem sessão a sonda devolve 401, o que prova só que o backend está no ar.

## 11. Conferência

### Conferência de código — 01/10/2026

Refutador de código, `main` em `f6ad283`, espelho `manto_local` só leitura. Método: cada
`arquivo:linha` reaberto nesta base; comportamento provado lendo a função, não a docstring; cada
SQL da seção 3 rodado de novo pelo atalho `READ ONLY`. O bloco cresce por partes conforme a
conferência avança (o que está aqui já foi conferido mesmo que o fechamento falte).

**Base.** `git log --oneline -1` = `f6ad283`. `git log 14cec75..f6ad283 -- app/formularios/
app/api/formularios*.py specs/298-formulario-vira-evento/` devolve vazio (conferido); o diff da 303
toca `app/calendar/event_ops.py` (8 linhas) e `app/notificacoes/notificacoes_ops.py`, por isso
`event_ops.py:950` e `apply_event_link` foram reabertos — a linha 950 continua sendo
`vincular_formulario_ao_evento(event, data.get("form_response_id"))`.

**Extrator (`pre_evento_ops.py`, 415 linhas).** Confere: docstring `:1-12` com o ponteiro do
contrato em `:11`; comentário `:23-24` ("Chave desconhecida é ignorada sem erro"); `SINONIMOS`
`:25-53` (o plano dizia `:25-52`; a chave fecha em `:53`); `"aniversariante"` `:42` =
`("nome_aniversariante", "nome_do_aniversariante")`; `"idade"` `:43` = `("idade_aniversariante",
"idade_do_aniversariante")`; `"assessoria"` `:47` = `("assessoria",)`; `_MENSAGENS` `:56`;
`_campos` `:96-105` (exige `len(campo) == 3`, `campo[0]` truthy e valor não vazio; `setdefault` =
primeira vence); `_valor` `:108-112` (ordem da tupla = precedência); `_observacoes` `:282-299`
(`isdigit()` em `:287`, filtro `if texto` em `:299`); `extrair_para_evento` `:395-415` devolve as
cinco chaves. Comportamento afirmado ("nada avisa, a informação some") provado lendo `_valor` +
`_observacoes`: chave fora da tupla devolve `""` e a observação não entra.

**Endpoint, RBAC, frontend.** `formularios_admin_read.py:167-194`: `_pode_criar_evento()` em
`:175-176` chama `_has_role(*_CAN_CREATE)` (`:46-50`), e `_CAN_CREATE = {COMERCIAL, SUPERADMIN}`
em `app/calendar/routes.py:64` (arquivo tocado pela 303, reaberto); 404 `:178-179`; 409 `:180-183`;
`**extrair_para_evento` `:193`. 401 sem sessão vem de `api_login_required`
(`app/api_utils.py:45-58`). `formulariosAdmin.ts`: `ObservacaoRotulada` `:165-168`; `ParaEvento`
`:196-210` (o plano dizia `:196-213`); `observacoes?` `:206`. `EventCreatePage.tsx`:
`somarObservacoesDoFormulario` `:118` filtra só por `text?.trim()`, sem lista de rótulos; efeito
`:231-246`, chamada `:241`. `FormulariosAdminPage.tsx:568-570`: flag `pode_criar_evento !==
false`; a `EventoSection` (`:473`) é renderizada para toda resposta (`:732-735`) e só esconde o
botão quando há `event_id` (`:485`).

**Origem das chaves.** `_unique_field_key` `formularios_ops.py:592-604` (`strip_accents_lower` =
NFD sem combinantes + minúsculas, `app/utils.py:15-18`; `[^a-z0-9]+` → `_`); `field_key_for` do
importador `scripts/db/import_whatsform_history.py:331-335` faz o mesmo (NFD + regex + colapso),
arquivo gitignored (`.gitignore:40`, `/scripts/db/`); `system_keys` só CPF/endereço `:485-488`;
`build_answer_sections` `:538-552`, slug do rótulo em `:550`. Seed da 123: `assessoria` tipo
`telefone` com o rótulo longo (`a51ce3dc4f3c_form_field_definitions.py:37`) e
`idade_aniversariante` com rótulo "Idade a Completar do Aniversariante" (`:39`) — e o espelho tem
exatamente isso em `form_field_definitions`. `update_field` `:664-688` não toca `field_key` nem
`field_type` (`:667-668`); `create_field` `:622-661` grava `is_system=False` (`:657`). O slug da
assessoria tem **81** caracteres (o plano dizia 82) contra `String(60)` em `models.py:2109`.
`FormResponse` `:1975-2047`, comentário do JSON `:1988-1990`, `data_sections` `:2039-2047`;
`grep -i aniversari app/models.py`: nada.

**Outros leitores.** `serialize_form_response` `impressoes3d_ops.py:564-589` (o plano dizia
`:564-586`), `docs/02:901-905`; `_field_value_by_key` / `fill_client_from_response`
`formularios_ops.py:189-221`; `destino_ops.py` usa `contact_phone` e `event_date` (`:227-232`,
`:382-401`, `:486-503`); `grep -rni observ app/talent_portal app/api/portal_*.py`: nada (os
cinco módulos do portal são `portal_agenda/auth/figurino/profile/ratings`).

**Specs e docs.** `spec.md:378-384` FR-012 (texto bate); `contracts/pre-evento.md:64`, `:68`,
`:70-72` ("os slugs WhatsForm, em `research.md`"); `research.md:44-48` só enuncia a regra (único
"slug" do arquivo em `:47`); `verify_298.py`: `NATIVO_J1` `:236-248`, `WHATSFORM_J2` `:249-256`
(o plano dizia `:249-257`; `:257` é o `CORP_J3`), `cen_11` `:595-618` com `"Tema" in rotulos`
em `:606-607`, `cen_15` `:705-713` cobre FINANCEIRO no `para-evento` (`:709-710`),
`verify_298_saida.txt` termina em "17/17 OK · chamadas ao Google: 0"; helpers `_usuario` `:133`,
`_chamar` `:151`, `_secoes` `:176-179`, `_form` `:182-201`, `_para_evento` `:589`, `limpar`
`:716`. `docs/02:396-402` e `:903-905`; `docs/03:823-824`; `docs/01:499` (feature 193) e
`:503-506`; `docs/05` dívida 41 (`:463`, datas 2029–2049); `docs/04` não cita vocabulário de
chave (grep vazio). PLANO: fato 5 `:46-49`, recontagem 298b `:66-71`, D8–D12 `:90-94`, linha da
onda 1 `:136` (texto idêntico), linha da 4a `:141`, "no padrão do aniversariante" `:121-122`,
"O que é do dono" `:158` com a frase dos scripts em `:172-173`. CLAUDE.md §3 (sufixo de hotfix,
`267b`/`269c`) e §0 (`feature.json`). `specs/267b-hotfix-data-da-venda/spec.md`: cabeçalho
Branch · Created · Status · Migration e seções Sintoma, Causa, Solução, Decisões, Verificação,
Fora de escopo — como o plano descreve.

**Números (todas as consultas da seção 3 rodadas de novo, `READ ONLY`).** 3.1: 1.576 / 204 / 73 /
WhatsForm máx. 2026-07-08 12:06 / nativo mín. 2026-07-09 18:24 — bate. 3.2: 753/70/753,
720/70/720, 211/36/211, 360/0/360, 346/0/346, 125/125/0, 116/116/0, 46/46/0 e
`idade_do_aniversariante` ausente — bate linha a linha. Interseção: 70 respostas desde 01/06 com
nome e 70 com idade são as mesmas 70 (ambos = 70, só-nome = 0, só-idade = 0); campos de 2
elementos desde 01/06: 0. 3.3: 198, 131, 131, 127, 73, 71, 6/6/6/6, 4, 2 — bate, inclusive os
rótulos. 3.4 idade: WhatsForm desde 01/06 14 + 56 (= 80% com texto); nativa 30 + 84 + 2 — bate.
3.4 assessoria: 36 "parece telefone" e 0 "outro" desde 01/06; nativa 46 — bate (os 4 "outro" são
anteriores ao corte). 3.5: WhatsForm `auto_client` 34/2, `auto_date` 18/5, `manual` 2/0, sem
destino 17 + 1 + 1 = 19; nativo com evento 1 + 18 + 75 + 12 = 106 com 49 futuros, sem destino 24,
encerrado 1 — bate; 7 eventos futuros ligados a WhatsForm — bate. Premissa 2: 15 formulários
antigos sem destino com data ≥ 01/10 — bate; mas **13** usam o slug recente (o plano dizia 10),
2 têm o vocabulário antigo (3671 e 3718), nenhum sem os dois, e 4 dos 15 têm data ≥ 2029.

**Refutadas e corrigidas (10).**

1. `SINONIMOS` `:25-52` → `:25-53`.
2. `ParaEvento` `:196-213` → `:196-210`.
3. `serialize_form_response` `:564-586` → `:564-589`.
4. `WHATSFORM_J2` `:249-257` → `:249-256`.
5. Slug da assessoria "82 caracteres" → 81.
6. Premissa 2: "10 já usam o slug recente" → 13; os 2 antigos nomeados (3671, 3718) e o de 2029
   identificado.
7. Opção D da Q1: `is_system = False` como "criado no editor depois do seed" → falso; 25 dos 42
   campos do seed (idade, nome e assessoria entre eles) têm `False`; o discriminador teria de ser
   a lista do seed ou o `id`. Nuance acrescentada também ao bullet do `create_field` na seção 2.
8. Seção 10: "o diff de código tem três linhas" → quatro ou cinco (a tupla longa quebra; `E501`
   está ignorado no `pyproject.toml`).
9. Seção 6, W1: "reusa os helpers" + seção "Contrato Padrão (WhatsForm)" → o `_secoes` da 298
   fixa "Dados" e rótulo = chave; o 298b precisa de parâmetro ou helper próprio.
10. Seção 1: nome da seção do PLANO ("Fatos conferidos") → "Fatos conferidos que mudam a
    prioridade" (`:24`).

**Não conferidas (dependem de produção ou de rodar o app).**

- Recontagem de 29/09 em produção (202 formulários; 70 e 36): só o espelho foi lido — produção
  não se toca nesta rodada.
- Os status reais 200/403/401/409 do `GET …/para-evento` e a tela com o `ObservacoesBlock`: lidos
  no código, não exercitados (não se roda o app nem o verify nesta rodada).
- "`verify_298.py` continua 17/17": a saída gravada é de antes; a rodada atual fica para o T5.

**O que faltava e foi acrescentado.**

- `formularios_admin_read.py:88` manda `data_sections` cru no detalhe: a comercial já vê a idade e
  o telefone no detalhe do formulário — o que falta é a cópia para o cadastro (seção 2, "Outros
  leitores", com a lista completa dos quatro leitores de `data_sections`).
- O gêmeo Jinja do cadastro (`routes.py:3975-3984`) só carrega id/nome/tipo; `/events` fica fora
  do `server.js` (`:3619-3620`). Não há segundo extrator (seção 2).
- `manual` também nasce em `destino_ops.py:282`, `set_event_form_response`
  (`event_ops.py:1173-1206`) e `routes.py:3635`: os 2 de 3.5(b) são teto, não contagem do cadastro.
- `_CAN_CREATE` e `api_login_required` com arquivo:linha no contrato da seção 4.
- Só o `verify_298.py` chama `/para-evento` (seção 6, item 8).
- A pergunta de marketing ainda não existe no espelho de 30/09 (`label ILIKE '%conheceu%'`: zero).
- Caminho de exclusão (`_clear_event_side_tables`, `sumico_ops`): nada se aplica — o item não cria
  tabela nem vínculo novo; `form_responses.event_id` já é tratado pela 267/303 e não muda.

**Tally**: 61 afirmações conferidas; 10 refutadas e corrigidas; 3 não conferidas.

### Revisão de negócio e das dúvidas — 02/10/2026

Revisor de negócio, `main` em `f6ad283`, espelho `manto_local` só leitura (atalho `READ ONLY`).
Lidos: este arquivo inteiro, o `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (D1–D36, premissas, ondas) e os
trechos dos planos 4a e 6a que falam deste item. O bloco cresce por partes.

**1. Decisões (D1–D36, o que o dono contrariou, respostas de 30/09).** Nenhuma decisão governa o
item diretamente; D11 e D12 (aniversariantes) e D8/D9 (canal) só o tocam pelos vizinhos.
Conferido contra o código que a observação do evento **não sai do ERP**: `EventObservation` só é
lida no detalhe do evento (`app/api/agenda_read.py:908-919`, para todo papel interno) e no
`event_detail.html` do Jinja; não aparece em `app/calendar/service.py`, `sync.py`,
`invite_reminders.py` nem no portal — o convite não muda (D11) e nada vai ao elenco sem a
conferência da comercial (D12). A lista do que o dono contrariou e as respostas de 30/09 (comissão,
técnico de som, retenção à mão) não tocam formulário.

**2. Q1 — mantida, reescrita.** É decisão de negócio (o que a comercial vê no cadastro e o tamanho
do item), o código não a responde e nenhuma D a decide. O que mudou:

- **Linguagem do dono**: saíram "FR-012", "consulta 3.3", `docs/05`, `is_system`,
  `EventCreatePage`, "Nível 2, tamanho P"; a pergunta agora se entende sem ler o plano.
- **Encostava na D8 e contradizia o plano 6a**: o texto usava a pergunta "Como você conheceu a
  Manto?" como primeiro caso e dizia que a 6a a lê "sem passar pelo cadastro". O plano 6a (seção 4
  de lá: `extrair_para_evento` passa a devolver `valores.canal_aquisicao`; seção 9: "se o dono
  escolher B ou D … a resposta de canal passaria a nascer também como observação") leva o canal ao
  evento **pelo cadastro**, por caminho próprio — como a D8 manda. A Q1 agora diz que a pergunta de
  marketing não depende dela, e a opção B a deixa de fora.
- **Opções B e D fundidas**: para o dono davam o mesmo resultado (pergunta nova vira observação);
  a diferença era só como o código reconhece "pergunta nova" — virou a premissa 11. Ficaram A, B, C.
- **Fato novo do espelho na pergunta**: `form_field_definitions` tem 42 linhas, todas com o
  `created_at` do seed (09/07/2026 16:22) — ninguém criou pergunta no editor até 30/09. A regra é
  para o futuro; nada se perde hoje além das duas chaves (3.3).
- **Corrige a conferência de 01/10** (item 7 das refutadas): "a tabela não tem `created_at`" era
  falso — `FormFieldDefinition.created_at` existe (`app/models.py:2118`) e está no espelho.
- **Motivo da recomendação**: a observação do evento vai a todo papel interno
  (`agenda_read.py:908-919`, fora de qualquer flag) — é o que torna a cópia automática um risco.
- O `docs/backlog/DUVIDAS.md` ainda traz o título antigo da 1d-Q1 e as quatro opções; este revisor
  só edita este arquivo — a lista única precisa ser regerada.

**3. Regra de negócio escondida nas seções 4 e 8 — nenhuma virou pergunta; o motivo de cada uma.**

- *Premissa 2 (vocabulário anterior a 01/06 fica fora)* — mexe no que já existe no banco, então
  foi medida: última resposta com as chaves antigas em 18/06/2024, zero eventos futuros ligados, e
  sem destino com data por vir só os formulários 3671 e 3718 (datas de 2027 e 2029 em respostas de
  2023). O espelho responde; fica premissa, com o número.
- *Premissa 5 (nada retroativo)* — idem: `event_observations` não tem nenhuma linha com os rótulos
  da 298 (0 de 47; 10 linhas desde o deploy de 14/09). Não há observação incompleta a consertar.
  Ficou a condição: se a recontagem em produção achar evento futuro com "Aniversariante" sem
  idade, aí sim é pergunta ao dono.
- *Premissas 3 e 4 (idade como a cliente escreveu; "Assessoria" com o telefone)* — é o que a 298
  já faz com as respostas do site (FR-012 da 298, aprovada); o item só estende à carga. Não é
  regra nova.
- *"Quem vê"* — não estava escrito em lugar nenhum; virou a premissa 12 (todo papel interno, como
  hoje; nada sai do ERP). Não é pergunta porque o item não muda quem vê, e quem vê o
  aniversariante é a D11, na 4a.
- *Ordem de deploy (seções 9 e 10)* — "antes da 4a" é dependência técnica; "sozinho ou em lote" é
  escolha do dono na lista de encavalamento, não dúvida deste item.

**4. Perguntas que faltavam — nenhuma.** Histórias do item: (i) a comercial abre o cadastro de uma
resposta WhatsForm e vê idade e assessoria — quem pode não muda (Comercial e Superadmin), dinheiro
não há, elenco e cliente não veem nada, relatório nenhum muda; (ii) a 4a lê a idade pela mesma
chave — as decisões são dela (D11, D12 e as perguntas de lá). O que acontece com o que já
existe no banco foi respondido pelo espelho (item 3 acima).

**5. Números que mudam a leitura do dono (acrescentados em 3.6, com as consultas).** O resumo dizia
"70 respostas, 19 ainda sem destino" como ganho imediato; das 19, 17 têm a festa no passado e 1
tem data de 2049 — o ganho na tela é **1 formulário** (2489), e zero para a assessoria. O que
justifica o item é a 4a: **11** eventos futuros (não 7 — o 7 contava respostas desde 01/06). Resumo,
3.5, premissas 2 e 5 e seção 9 corrigidos. Também na seção 9: o plano 4a tira a observação
"Aniversariante" do cadastro; o que dura deste item é a chave no mapa e a "Assessoria".

**Tally.** Perguntas: 1 antes, 1 depois (Q1 reescrita; opções de 4 para 3). Removidas: 0.
Acrescentadas: 0. Viraram pergunta: 0. Viraram premissa: 2 (a antiga opção D → premissa 11; "quem
vê a observação" → premissa 12). Conflito com decisão: 1 corrigido (Q1 × D8/plano 6a). Fato da
conferência de 01/10 corrigido: 1 (`created_at` existe). Não conferido: produção (as contagens de
3.6 são do espelho de 30/09 — recontar antes do specify, junto das de 3.1, 3.2 e 3.5).

### Crítica de completude — 02/10/2026

Crítico de completude, `main` em `f6ad283`, espelho `manto_local` só leitura. Pergunta única: o
que falta para o plano virar spec sem surpresa na esteira. Nada do que existia foi reescrito; cada
acréscimo está na seção indicada. O bloco cresce por partes (o que está listado já está gravado).

**Lacunas preenchidas.**

1. **Papéis (seção 4)** — o plano só nomeava FINANCEIRO e CASTING no 403. Entrou a matriz dos nove
   papéis de `RoleName` (`app/constants.py:505-518`), mais talento do portal e público. Conferido
   no código: o portal usa `session["talent_id"]` (`portal_auth.py:93`), então o talento recebe 401,
   não 403.
2. **"Deve falhar" (seção 6, item 9)** — ARTISTA_3D → 403 entra no verify: é o papel que lê o
   formulário inteiro por outro caminho (Fila 3D).
3. **Montagem do verify (seção 6)** — "reusa os helpers" não dizia como: o `verify_298.py` chama
   `create_app()` no import (`:88`), então o 298b copia os helpers; `PREFIX` próprio com o aviso do
   curinga `_` do `LIKE` (`:718` casa `__v298b_…`); `limpar` próprio (o da mãe só apaga três
   usuários, `:734`); guarda do Google mantida.
4. **Classes de cenário (seção 6)** — erro, vazio, concorrência, evento cancelado/sumido/de
   grupo/do Google/no passado, tipo de formulário, pagamento programado, e-mail/Google/portal/
   mobile: cada uma com o motivo de não virar cenário e o número do espelho quando há (valores
   todos `string`, 1 ocorrência por resposta; 772/983 e 263/983 vazios; 4 valores de assessoria
   que não são telefone, todos de 2025; só `form_type = 'comum'`; 0 respostas com os dois
   vocabulários). O 409 da segunda a salvar está em `agenda_write.py:744` e `:903`; o formulário
   volta à fila em `routes.py:304-306`.
5. **Tela aberta (seção 6)** — faltava o formulário certo (2531/2532 têm idade E assessoria; o
   2489 só a idade) e a armadilha: **não salvar**, porque `POST /api/events` escreve no Google
   real a partir do `manto_local` (`agenda_write.py:880`; a trava de escrita só existe em
   `sumico_ops.py:713`).
6. **Formato da spec (seção 5, premissa 14)** — o plano mandava seguir o `267b`
   (Sintoma/Causa/Solução), anterior à constituição 3.0.0; o Nível 2 pede "O pedido", "O que
   muda", "Verificação", "Fora de escopo" — modelo `263b`. E faltava o portão "spec marcada
   Entregue".
7. **Docs (seção 5)** — `docs/01:1339` e `:1592` conferidos: sem mudança, mas a spec tem de dizer
   isso (o portão pede docs/01 e docs/02 "sempre"); número da dívida no `docs/05` só no
   fechamento (a tabela vai até a 87); `.specify/feature.json` é versionado e entra no commit;
   lista de caminhos do commit; nenhum outro arquivo guarda o palpite `idade_do_aniversariante`.
8. **Premissa 13 (seção 8)** — verify autocontido (decisão técnica, não pergunta).
9. **Texto que mentia (seção 9)** — o bullet do 4c dizia que ele usa a observação rotulada; o
   plano 4c derrubou isso e o `ENCAVALAMENTO.md` (5.3, item 4) já apontava a contradição.
   Corrigido por acréscimo; e entrou a linha do arquivo compartilhado por 1d, 4a e 6a (4.9 de lá).
10. **Esteira e deploy (seção 10)** — T1/T2/T7/T8 completados (branch, `feature.json`, ARTISTA_3D,
    não salvar, spec Entregue); a estimativa ≈9 e o tamanho P se mantêm; o push redeploya os dois
    serviços (`render.yaml:2`), então "só backend" não poupa a janela de 502; rollback por
    `git revert` sem dado a desfazer; prova pós-deploy sem colar nome, idade ou telefone.

**Passei e não achei lacuna.**

- *Gêmeos Jinja*: `app/formularios/` não tem `routes.py`; os dois templates que citam formulário
  (`event_create.html`, `event_detail.html`) não leem o JSON da resposta — o `event_detail.html`
  só lista as observações já gravadas (`:295-342`) e os formulários ligados (`:1604`). A dívida 43
  do `docs/05` (a rota Jinja de criação não checa "formulário já tem destino" antes do Google) é
  vizinha, existe desde a 298 e não é tocada aqui.
- *E-mail e Google*: nenhuma escrita externa nova; nenhuma trava a criar.
- *Deploy cruzado*: payload sem campo novo — `observacoes` já era opcional no React.
- *Caminho de exclusão e migration*: nenhuma tabela, coluna ou vínculo novo.
- *Mobile*: nem portal nem público.
- *Decisão de negócio escondida*: nenhuma — os acréscimos são todos técnicos. A seção 7 fica com
  a Q1, intocada.

**Não conferido.** Produção (recontagem), e os status HTTP da matriz de papéis exercitados de
verdade: foram lidos no código (`_has_role`, `api_login_required`, `portal_auth.py:93`); quem os
prova é o cenário 7/9 do verify.

**Tally.** Lacunas preenchidas: 10 (seção 4: 1; seção 6: 4; seção 5: 2; seção 8: 2 premissas;
seção 9: 1 correção + 1 linha; seção 10: 1 bloco). Perguntas novas: 0. Perguntas alteradas: 0.

### Respostas do dono aplicadas — 06/10/2026

`main` em `f6ad283`, espelho `manto_local` de 30/09 só leitura. Lidos: este plano inteiro, o bloco
"Respostas de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:113-131`) e o plano 6a (2, 4.3,
4.7 e 9). As linhas "Resposta do dono" e "Leitura" da Q1 não foram tocadas; abaixo delas entrou só a
"Consequência no plano".

**1d-Q1 = A (provável).** "Ela deve agir como as outras. Aparece normal nas respostas do
formulário." Aplicada assim: pergunta criada no editor não vai ao cadastro do evento (nem
observação, nem aviso) e segue aparecendo onde todas aparecem. O item continua **P**, Nível 2, um
arquivo de código.

- Resumo e cabeçalho: a "única dúvida aberta" deixou de ser a Q1; agora é a Q2, de confirmação.
- Seção 2: bullet novo "Onde a resposta de uma pergunta nova já aparece hoje", conferido nesta
  base — `_build_sections_dynamic` (`formularios_ops.py:1024-1044`), `_build_message` (`:810-820`),
  detalhe na tela Formulários (`FormulariosAdminPage.tsx:708-722`) com o gate `_require_vendas`
  (`formularios_admin_read.py:34-37`, chamado em `:131-133`), Fila 3D (`impressoes3d_ops.py:564-589`,
  gate `impressoes3d_read.py:19-22`) e o painel "Pré-contrato" do evento, que só dá o link
  (`ComercialSection.tsx:766-807`).
- Seção 4: o bullet que descrevia B e C virou "nada muda no extrator" + uma linha para o caso
  B; o comentário de `SINONIMOS` (`:23-24`) ganha a regra decidida; "Docs" troca a dívida do
  `docs/05` por decisão registrada no contrato da 298 (`contracts/pre-evento.md:72`), na `spec.md`
  e no `docs/03`.
- Seção 5: `docs/05` sai (bullet, acréscimo de 02/10 e lista do commit); a frase de `:72` do
  contrato entra na lista.
- Seção 6: o W5 passa a provar as duas metades da resposta — `…/para-evento` sem observação nem
  alerta, e o detalhe da resposta (`formularios_admin_read.py:127-164`) com o campo; a nota de
  "só leitura" ganhou o efeito colateral do detalhe (marca as notificações do próprio usuário,
  `:140-141`).
- Seções 8, 9 e 10: premissas 10 e 11 (C fora; 11 só vale com Q2 = B), premissa 12 (quem vê a
  pergunta nova não muda), bullet do 6a, clarify, T8 e pré-requisitos.

**Pergunta nova: Q2 (confirmação).** "A resposta de uma pergunta nova fica só nas respostas do
formulário (A) ou também vai para o evento como observação (B)?" — com o público e o tamanho de
cada uma; recomendada A. **Se voltar B**, numa linha: `_campos` guarda o rótulo e `_observacoes`
vira observação toda chave fora das 42 do seed, das de contato e das de canal (premissa 11) — o
item passa a M, ainda Nível 2, e o W5 se inverte.

**"Como você conheceu a Manto?"** Entra no cadastro do evento por outro caminho, o **6a**, como
canal da venda (`valores.canal_aquisicao` no `extrair_para_evento` + vínculo tardio em
`apply_event_link`, plano 6a 4.3) e nunca como observação (6a 4.7). Com A, os dois itens só
dividem o arquivo. O plano 6a ainda cita a opção C da 1d na seção 9 de lá — ela saiu.

**Texto velho que descrevia a opção não escolhida, corrigido (9 pontos):** resumo; cabeçalho;
seção 4 (bullet B/C e "Docs"); seção 5 (três menções ao `docs/05`); W5; premissas 10 e 11;
bullet do 6a; seção 10 (clarify, T8, pré-requisitos). E um resto anterior à crítica de 02/10 que
contradizia a premissa 14: seções 5 e 10 ainda mandavam a `spec.md` seguir o `267b` — agora
`263b`.

**As outras respostas de 06/10 não tocam este item.** 3a (BV na calculadora, proporcional, alerta,
% sobre o preço, PIX de quem recebe o BV obrigatório), 1b (cancelar dias sem desagrupar, BV e
comissão proporcionais ao retido, pago a menos se paga, multa de cachê), 1c-Q3 e 3b-Q6: nenhuma
passa por formulário, `pre_evento_ops` ou pelas observações que o cadastro copia do formulário. A
linha da seção 9 ("1b, 1c, 2a … 2b, 3a, 3b …: nenhum arquivo, tabela ou tela em comum") continua
de pé.

**Ficou como estava, de propósito.** Os blocos de 01/10 e 02/10 desta seção citam as opções B, C
e D e a dívida do `docs/05`: são registro do que se conferiu naquela data, não requisito — este
bloco os supera. O `docs/backlog/DUVIDAS.md` precisa ser regerado (`gerar_duvidas.py`) para a Q2
aparecer.

**Recontado no espelho (06/10, `READ ONLY`):** `form_field_definitions` = 42 linhas, zero depois do
seed, zero com "conheceu"; última resposta em 30/09 — é o mesmo dump; produção continua por
recontar antes do specify (seção 10).

**Tally.** Respostas aplicadas: 1 (Q1 = A). Perguntas novas: 1 (Q2, confirmação). Perguntas
reescritas: 0. Opção descartada: C. Tamanho: P (M se a Q2 voltar B).

### Conferência das respostas de 06/10/2026

Revisor adversarial, `main` em `f6ad283`, espelho `manto_local` de 30/09 só leitura. Releitura
das palavras do dono na Q1 ("Como terá uma pergunta nova, ela deve agir como as outras. Aparece
normal nas respostas do formulário.") contra o plano inteiro, lido trecho a trecho (não por grep
de linha). As linhas "Resposta do dono" e "Leitura" da Q1 batem, palavra por palavra, com o
`DUVIDAS.md` gerado às 15:30 de 06/10 — não foram mexidas; a Q2 segue em branco; nenhuma outra
pergunta existe neste plano.

**Infidelidades corrigidas (3).**

1. *Palavras atribuídas ao dono que ele não disse.* O W5 (seção 6) citava entre aspas "não vai
   sozinha ao evento" como metade da "resposta do dono"; o resumo punha a mesma frase como parte
   do que ele respondeu. É a leitura A do plano, não palavra dele: os dois trechos agora separam a
   citação ("aparece normal nas respostas do formulário") da leitura (a confirmar na Q2).
2. *Provável virou decidido.* A resposta está gravada como "A (provável)", com a Q2 aberta, mas
   quatro textos que vão para o código e para os documentos da entrega a davam como fechada: o
   comentário de `SINONIMOS` ("a regra decidida em 06/10"), o "Docs" da seção 4 ("decisão do dono,
   não dívida"), a frase de `contracts/pre-evento.md:72` na seção 5 e o bullet do `create_field`
   na seção 2 ("comportamento decidido"). Os quatro agora dependem da Q2 e dizem o que muda com a
   B; o cabeçalho passou a "A provável".
3. *A Q2 descrevia mal "as outras".* O "Por que importa" dizia que hoje as perguntas se dividem
   em dois grupos, as copiadas para o evento e as que "ficam só no formulário". Conferido no
   código e no espelho: no formulário da cliente (26 perguntas), **toda** pergunta é aproveitada
   no cadastro — campo do evento, observação do evento ou ficha/cadastro rápido da cliente
   (`SINONIMOS`, `_observacoes`, `_clientes` em `pre_evento_ops.py:234-269`,
   `fill_client_from_response` em `formularios_ops.py:201-221`); só quatro perguntas do
   corporativo (dados do responsável; o cadastro rápido dele lê só o CNPJ, `:265-267`) ficam só
   nas respostas. Isso puxa "agir como as outras" para a B, e a pergunta escondia. Corrigido o
   "Por que importa", acrescentada a frase de que a B é a leitura ao pé da letra (a recomendação A
   ficou, com o motivo dela) e um bullet novo na seção 2 com o mapa conferido.

**Restos contraditórios corrigidos (1).** A seção 2 e a opção A da Q2 diziam que a Fila de
Impressão 3D mostra a resposta "como todas as perguntas", sem restrição; ela só mostra o
formulário ligado ao evento de cada peça da fila (`app/api/impressoes3d_read.py:64`). Corrigido
nos dois lugares.

**Conferido e de pé.** Os arquivo:linha novos do bloco de 06/10 (`formularios_ops.py:810-820` e
`:1024-1044`, `FormulariosAdminPage.tsx:708-722`, `formularios_admin_read.py:34-37`, `:127-164`,
`:131-133`, `:140-141`, `impressoes3d_ops.py:564-589`, `impressoes3d_read.py:19-22`,
`ComercialSection.tsx:766-807`) — todos contra `HEAD`. Nenhum outro leitor do JSON da resposta
filtra campos (`data_sections` só em quatro leitores; a notificação interna de formulário,
`notificacoes_ops.py:205-216`, não lista campos; nenhum template Jinja lê o JSON). A opção C saiu
de todo o plano fora do registro de 01/10 e 02/10 e da própria Q1 respondida. A Q2 é de negócio
(quem vê, tamanho), não reabre a Q1 (o dono não disse "só"), tem recomendação, opções e resposta
em branco. As outras respostas de 06/10 (3a, 1b, 1c-Q3, 3b-Q6) não passam por formulário nem por
`pre_evento_ops` — a seção 9 continua certa. Recontagem: `form_field_definitions` = 42, zero
depois do seed, zero com "conheceu"; última resposta 30/09/2026 20:43 (mesmo dump).

**Fora deste arquivo.** O `DUVIDAS.md` precisa ser regerado (`gerar_duvidas.py`) para o novo
texto da Q2; o plano 6a (seção 9 de lá) ainda descreve a opção C da 1d.

### Respostas do dono aplicadas — 06/10/2026 (segunda rodada)

`main` em `f6ad283`, espelho `manto_local` de 30/09 só leitura. Lidos: este plano inteiro, o bloco
"Segunda rodada de 06/10/2026" do `docs/specs/PLANO_BACKLOG_SETEMBRO.md` (`:133-153`), a premissa 14 e a
seção 9 do plano 6a e as linhas do 6b que falam de formulário. As linhas "Resposta do dono" e
"Leitura" da Q1 e da Q2 não foram tocadas; abaixo da Leitura da Q2 entrou a "Consequência no
plano", e a da Q1 ganhou uma frase datada (a linha da B saiu).

**1d-Q2 = A.** "A, porém no futuro eu vou querer fazer filtros para ver por onde as pessoas
vieram, por exemplo, para análise de marketing. Então espero que seja possível mesmo com a
resposta não indo para o evento." O plano fecha na A, sem ramificação: pergunta criada no editor
fica só nas respostas do formulário e não vai ao cadastro do evento. O item fica **P**, Nível 2,
um arquivo de código, sem migration.

O que mudou:

- Cabeçalho e resumo: Q1 e Q2 respondidas, nenhuma dúvida aberta; saiu o "se voltar B, o item
  vira M"; o pedido do filtro aparece como do 6a/6b.
- Seção 2: o bullet das "outras perguntas" passou ao passado ("cabia na B"); bullet novo "Como a
  resposta fica guardada", conferido contra `HEAD` — `_build_sections_dynamic`
  (`formularios_ops.py:1024-1044`) grava toda pergunta com chave, rótulo e valor, com ou sem
  evento; a chave não muda quando o rótulo é editado (`:667-668`); excluir a pergunta no editor
  apaga só a definição (`delete_field`, `:706-719`); encerrar só preenche colunas
  (`gravar_encerramento`, `destino_ops.py:162-178`); a resposta só sai do banco pela exclusão do
  Superadmin (`formularios_admin_write.py:264-275`; `delete_response`, `formularios_ops.py:567-577`).
- Seção 4: o comentário de `SINONIMOS` perdeu o parêntese da B; o bullet "Se a confirmação (Q2)
  voltar B" saiu inteiro; bullet novo do filtro (não é deste item); "Docs" sem a frase da B e com
  o filtro em "Fora de escopo" da `spec.md`; "O que NÃO fazer" ganhou o filtro.
- Seção 5: `spec.md` (Decisões com a Q1 e a Q2; filtro em "Fora de escopo"); frase de
  `contracts/pre-evento.md:72` com a regra decidida, sem a B; `docs/05` sem a frase da B.
- Seção 6: o W5 prova a Q1 e a Q2 = A; saiu "se a Q2 voltar B, a primeira metade se inverte".
- Seção 8: premissa 10 sem ramificação; premissa 11 marcada "sem efeito" (numeração mantida, o
  fato do `is_system` continua na seção 2); premissa 12 cita a Q1 e a Q2.
- Seção 9: o bullet do 6a perdeu a lista de exclusão da B; bullet novo "6a e 6b — o filtro", com as
  palavras do dono; o bullet da 4a ganhou a consequência para campos novos que a 4a criar (só
  chegam ao cadastro se ela os puser no mapa).
- Seção 10: clarify sem o que perguntar; T8 com a Q1 e a Q2; pré-requisito só a recontagem.

**Perguntas novas:** nenhuma. O filtro por origem é escopo do 6a/6b, não decisão deste item, e o
1d não muda como a resposta é guardada.

**Outras respostas da segunda rodada, conferidas e sem efeito aqui.** 3a-Q4, 1b-Q5 e Q7–Q11,
1c-Q1 e 1c-Q5, 3b-Q1 e 3b-Q4 não passam por formulário, `pre_evento_ops` nem pelas observações
do cadastro. A regra geral da 1c-Q2 e da 1c-Q4 (o cancelado não aparece em lista de escolha nem nas
telas; formulário não se liga a cancelado) é trabalho da 1c; no que este item devolve ela já vale:
o `GET …/para-evento` só atende resposta sem evento (409, `formularios_admin_read.py:180-183`) e a
lista "não é um destes?" do cadastro (`_eventos_da_cliente`, `pre_evento_ops.py:302-322`) vem de
`eventos_livres_por_telefone`, que já tira o cancelado (`destino_ops.py:454`). A linha da seção 9
"1b, 1c, 2a … nenhum arquivo, tabela ou tela em comum" continua de pé.

**Fora deste arquivo.** O `DUVIDAS.md` precisa ser regerado; o plano 6a (seção 9 de lá) ainda
descreve as opções B e C da 1d como possíveis, e nem o 6a nem o 6b dizem ainda como contar a
resposta de canal dos formulários que nunca viraram evento — é o pedido do dono na 1d-Q2.

**Tally.** Respostas aplicadas: 1 (Q2 = A). Perguntas novas: 0. Perguntas reescritas: 0.
Ramificação removida: a da B (seções 4, 5, 6, 8, 9 e 10). Tamanho: P.

### Conferência das respostas de 06/10/2026 (segunda rodada)

Revisor adversarial, `main` em `f6ad283`, só leitura. Relidas as palavras do dono na 1d-Q1 e na
1d-Q2, e as regras gerais da 1c-Q2 e da 1c-Q4 (as únicas da segunda rodada que encostam em
formulário), contra o plano inteiro, lido trecho a trecho (não por grep de linha); conferidos
contra `HEAD` os arquivo:linha novos do bloco da segunda rodada; lidos os trechos dos planos 6a e
6b que respondem ao pedido de filtro da 1d-Q2.

**Ramificação "se a Q2 for B": não sobrou nas seções 1–10.** Cabeçalho (P, Nível 2, sem
migration, Q1 e Q2 respondidas, nenhuma dúvida aberta), resumo, seções 4 (comentário de
`SINONIMOS`, "Docs", "O que NÃO fazer"), 5, 6 (W5), 8 (premissa 10 sem ramificação; a 11 marcada
"sem efeito", numeração mantida), 9 e 10 descrevem só a A. A B aparece só nas perguntas já
respondidas (intocáveis) e no registro desta seção.

**Infidelidades corrigidas: nenhuma.** A Q2 = A está aplicada à letra: pergunta criada no editor
fica só nas respostas do formulário e não vai ao cadastro do evento; o item segue P. O pedido de
filtro não foi amaciado nem esticado: o plano não promete tela nem coluna aqui, e mostra que a
resposta segue guardada, com chave fixa, também nas que nunca viram evento — o "seja possível"
que o dono pediu.

**Restos de texto velho corrigidos (3).**

1. Seção 9, bullet "6a e 6b — o filtro": dizia que o 6a só leva a resposta ao evento, que o 6b
   conta por evento e orçamento e que "quem decide como contar o formulário sem evento são eles".
   Os dois planos já decidiram na segunda rodada: campo próprio do canal na resposta, ligada a
   evento ou não (6a, premissa 32); se alguma tela o usa nesta entrega é a 6a-Q8, aberta; o 6b só
   conta formulários por canal com a 6a-Q8 em C ou D (6b, premissa 33). Reescrito.
2. Seção 9, bullet do 6a: "o plano 6a (seção 9 de lá) ainda descreve as opções B e C da 1d como
   possíveis" — falso desde a segunda rodada (a seção 9 do 6a registra que as duas saíram).
3. Seção 2, "Como a resposta fica guardada": entrou que o 6a tira da resposta o código do canal
   para um campo próprio (premissa 32 de lá), sem mudar o JSON — sem isso, "é dessa base que o
   filtro do marketing parte" escondia a coluna que o 6a cria.

**Acréscimo (regra geral da 1c-Q2).** Seção 6, classe "Evento cancelado": a lista "não é um
destes?" do cadastro (`_eventos_da_cliente`, `pre_evento_ops.py:302-322`) vem de
`eventos_livres_por_telefone`, que já tira o cancelado (`destino_ops.py:454`, conferido) — a
regra "cancelado não aparece em lista de escolha" já vale no que este item devolve. Estava só no
registro da segunda rodada; agora está no plano. O 1c não edita `pre_evento_ops.py` (grep no
plano 1c): a linha "1b, 1c, 2a … nenhum arquivo em comum" da seção 9 continua de pé.

**Perguntas.** Nenhuma aberta, nenhuma nova; numeração Q1–Q2 intacta. As linhas "Resposta do
dono" e "Leitura" da Q1 e da Q2 batem, palavra por palavra, com o `DUVIDAS.md` (`:894-902`) e com
o contexto da rodada; nenhuma foi mexida, nem o corpo das duas perguntas. Não cabe pergunta nova
aqui: a que o pedido de filtro abriu (se alguma tela já usa o campo) mora no 6a (Q8), para não
ser feita duas vezes.

**Conferido e de pé, contra `HEAD`.** `delete_field` `formularios_ops.py:706-719` (apaga só a
definição), `delete_response` `:567-577`, `DELETE` em `formularios_admin_write.py:264-275` (só
Superadmin), `gravar_encerramento` `destino_ops.py:162-178` (só as colunas), `update_field`
`:664-668` (chave imutável), `_build_sections_dynamic` `:1024`; bloco "Segunda rodada" do PLANO
em `:133-153`.

**Ficou como estava, de propósito.** Os blocos anteriores desta seção (01/10, 02/10, primeira
rodada e a conferência dela) ainda falam em "se voltar B, o item vira M", "A provável" e
"dependem da Q2": são registro do que valia naquela hora, superado pelo bloco da segunda rodada e
por este. O "Fora deste arquivo" do bloco da segunda rodada ("nem o 6a nem o 6b dizem ainda como
contar…") ficou superado pelos planos 6a e 6b de agora (item 1 acima).

**Fiel:** sim, depois das três correções de texto velho.
