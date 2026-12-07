# Checklist de requisitos: 376 — Ponto: justificativa fora do horário e lembretes no celular

**Propósito**: testar a QUALIDADE dos requisitos escritos (completos, claros, consistentes,
mensuráveis) nas quatro frentes de risco: a recusa da batida e a justificativa; os lembretes; RBAC e
público do aviso; texto por superfície e estados de tela. Não testa a implementação.
**Created**: 2026-12-07
**Feature**: [spec.md](../spec.md)

**Nota**: gerado pelo `/speckit-checklist` a partir da spec, do plano, da pesquisa, do modelo de
dados, dos dois contratos e das tarefas, sem rodada de perguntas (foco decidido pela sessão
principal). Profundidade: padrão. Público: revisor, antes do `/speckit-implement`. `[x]` = o
requisito está escrito e sem conflito; `[ ]` = falta algo, descrito na própria linha.

## Portões da Manto (fixos — constituição, §Portões de Qualidade)

Portões de entrega: não se avaliam nesta etapa; ficam para o fim do ciclo (T032–T038).

- [ ] CHK001 `cd frontend && npm run typecheck` limpo (três SPAs)
- [ ] CHK002 `ruff check` limpo nos arquivos Python tocados; `ruff format` só em arquivo novo
- [ ] CHK003 `verify_376.py` verde contra `manto_363b`, escrita conferida por conexão separada, um cenário que falha
- [ ] CHK004 Tela aberta de verdade ("Meu ponto" a 390 px; RH)
- [ ] CHK005 Migration manual `f376a1b2c3d4` criada e aplicada no espelho
- [ ] CHK006 `scripts/validar_startcommand.py` — não se aplica (a 376 não toca o `startCommand`)
- [ ] CHK007 Gate de RBAC declarado em todo endpoint novo/alterado e linha em `docs/01` §4.3
- [ ] CHK008 Docs por fonte única: `docs/01`, `02`, `03`, `05`, `docs/regras-de-negocio/rh.md`, notas em `docs/decisoes/`
- [ ] CHK009 `/speckit-converge` sem gaps
- [ ] CHK010 Texto novo revisado pelo Princípio XV, lido na tela aberta
- [ ] CHK011 Antes de "em produção": `git status` limpo, `git log -1` = cabeçalho do `docs/03`, sonda `/api/`

## 1. Recusa da batida e justificativa

- [ ] CHK012 O operador da comparação com o limite (`>` ou `>=`) é único em todos os artefatos? [Consistency, FR-001, research R-2, História 2, R-10] — não atendido: FR-001 ("passa do limite"), a História 1 ("até o limite ... continua sem pergunta") e a R-2 ("Pede quando `diferença > limite`") dizem `>`; a História 2 ("a partir de quantos minutos de diferença o motivo é pedido") e o rótulo da R-10 ("Pedir o motivo a partir de (minutos)") dizem `>=`.
- [x] CHK013 O limite está quantificado, com faixa e padrão? [Clarity, FR-008] — atendido: 5 a 120 minutos, padrão 15; a mudança vale para as batidas seguintes.
- [x] CHK014 A unidade e o arredondamento da diferença estão definidos? [Clarity, research R-2, contracts/interno.md] — atendido: minutos cheios, hora do servidor truncada no minuto (16:45:59 a 15 min das 17:00 não pede). Só na pesquisa e no contrato interno; a spec não diz, mas o cenário 1 do verify cobre "no limite e um minuto além".
- [x] CHK015 Os quatro sentidos estão definidos, cada um com o ponto de comparação? [Completeness, FR-004, História 1 cenário 4] — atendido: entrada antes/depois contra a entrada prevista; saída antes/depois contra a saída prevista.
- [x] CHK016 O "horário previsto" está definido, inclusive o deslocamento pela ausência de trecho aceita? [Clarity, FR-003, História 1 cenário 5] — atendido; "aceita" deixa claro que a ausência a decidir não desloca.
- [ ] CHK017 As exceções à regra estão completas na spec? [Completeness, FR-005] — não atendido: almoço, volta, evento, pedido de ajuste e ajuste do RH estão; o dia coberto (férias, dia sem expediente, ausência aceita de dia inteiro), em que `fora_do_horario` devolve `None`, só aparece em `contracts/interno.md`. Falta a frase na spec (e o que acontece: a batida entra e vira "a rever" pela cobertura).
- [x] CHK018 A precedência das recusas está definida? [Consistency, FR-006, Casos de borda] — atendido: sem jornada no dia → (toque duplo devolve a existente) → local → motivo.
- [x] CHK019 Está dito que a recusa do motivo não grava tentativa e que a fora do local continua gravando? [Completeness, FR-001, FR-006, História 1 cenário 8] — atendido.
- [ ] CHK020 O status HTTP do erro de campo do motivo é coerente com a convenção do domínio? [Consistency, FR-002, contracts/api.md, contracts/interno.md, verify cenários 5, 11, 16] — não atendido: os artefatos pedem 422 e ao mesmo tempo "no mesmo formato dos erros de campo do domínio" / "no formato de `definir_sede`"; no domínio do RH esse formato é 400 (`app/rh/erros.py:39-41`, `campo()` sem `status`; contrato da 363 só usa 400). Vale também para `fields.ligado` e para `PUT /api/rh/regras-do-ponto`.
- [ ] CHK021 Está definida a ordem entre "motivo longo demais" e "motivo dispensado" (batida dentro do limite com 501 caracteres)? [Ambiguity, FR-002 × FR-007] — não atendido: um implementador recusa com erro de campo, outro descarta e registra.
- [x] CHK022 Está definido quem decide quando o tempo passa enquanto a pessoa escreve? [Edge Case, Casos de borda] — atendido: o servidor, na chegada; o motivo dispensado não é guardado.
- [x] CHK023 O toque duplo está definido com e sem motivo? [Edge Case, Casos de borda] — atendido.
- [x] CHK024 Os dados da recusa estão especificados com formato? [Completeness, contracts/api.md] — atendido: `previsto` e `agora` "HH:MM", `diferenca_min` inteiro, `sentido` "antes" | "depois".
- [ ] CHK025 O SC-001 é coerente com as exceções do FR-005? [Consistency, SC-001] — não atendido: "nenhuma batida de entrada ou saída com diferença acima do limite existe sem motivo" é falso para ajuste do RH, pedido de ajuste aceito e batida no evento. Falta restringir a "batida na sede feita pela pessoa".
- [ ] CHK026 Está definido QUANDO a batida justificada entra nas pendências do RH? [Gap, FR-009, verify cenário 9, SC-002] — não atendido: as pendências calculadas cobrem só até ontem (`app/rh/rh_leitura.py:660-663`, `inicio … ontem`), então a batida de hoje só aparece amanhã; o mês da pessoa mostra no mesmo dia. A spec e a R-4 não dizem qual dos dois é o comportamento pedido.
- [x] CHK027 A marca de "vista" está definida quando a batida tem outro motivo de revisão e quando o dia tem mais de uma batida justificada? [Coverage, FR-009, Casos de borda, contracts/api.md] — atendido: marca única por batida; motivo de cobertura ou de evento na frente; lista `justificativas` por item.
- [x] CHK028 A visibilidade do motivo está definida em todo payload que traz a marcação? [Completeness, FR-010, RBAC] — atendido: a própria pessoa (`/api/ponto/meu` e resposta da batida) e o Superadmin (pendências e mês da pessoa); ninguém mais.

## 2. Lembretes

- [x] CHK029 Os quatro tipos estão definidos com hora e condição? [Completeness, FR-012] — atendido.
- [ ] CHK030 A condição do lembrete do almoço é a mesma na spec e na pesquisa? [Consistency, FR-012 × research R-6] — não atendido: a R-6 acrescenta "`hora_almoco` dentro da janela prevista", que o FR-012 não tem; também não diz se a ponta (almoço às 12:00 com saída prevista às 12:00) conta.
- [ ] CHK031 A exclusão "jornada sem intervalo" vale para o lembrete da volta em todos os artefatos? [Consistency, Casos de borda × research R-6] — não atendido: o caso de borda diz "não há lembrete de almoço nem de volta"; na tabela da R-6 a volta só exige "em almoço" (sem `intervalo_min > 0`), e com intervalo zero ela ficaria devida no minuto da saída para o almoço.
- [x] CHK032 A janela de 20 minutos tem ponta definida e coerente com o verify? [Clarity, FR-014, research R-6, verify cenário 13] — atendido pela R-6 (`devido_em <= agora < devido_em + 20`); o FR-014 ("entre a hora devida e 20 minutos depois") deixa 8:20 ambíguo, mas a pesquisa decide.
- [x] CHK033 As coberturas que calam os lembretes estão completas? [Coverage, FR-013, Casos de borda] — atendido: férias, sem expediente, ausência aceita de dia inteiro, entrada em dia eventual, saída em dia de evento, saída com a pessoa em almoço, pessoa desativada ou sem acesso. (A ausência de dia inteiro ainda a decidir não é citada; entende-se que lembra.)
- [x] CHK034 O critério de "dia de evento" está definido? [Clarity, FR-013, contracts/interno.md] — atendido por referência a `ponto_ops.eventos_do_dia` (começa no dia, na escala, não cancelado, não ensaio).
- [x] CHK035 O envio único com mais de um processo tem mecanismo e critério mensurável? [Measurability, FR-015, research R-7, verify cenário 15] — atendido: `UNIQUE (user_id, dia, tipo)`, reserva comitada antes da entrega.
- [ ] CHK036 Está definido o que acontece com o lembrete reservado e não entregue? [Consistency, research R-7 × Casos de borda "servidor reiniciando"] — não atendido na spec: o caso de borda promete "sai quando o servidor volta"; a perda do reservado-e-não-entregue (deploy no meio da entrega, serviço fora) só está na R-7 e na docstring do modelo.
- [ ] CHK037 O tempo de vida do lembrete no serviço de avisos está especificado? [Gap, FR-014] — não atendido: o FR-014 limita quando o servidor manda, não quando o celular mostra; a entrega usa `TTL_S = 24 h` (`app/push/constantes.py:4`), então o lembrete das 8:00 pode aparecer à tarde num celular que estava desligado.
- [x] CHK038 O conteúdo da notificação está limitado e especificado? [Completeness, FR-017, FR-018, R-10, contracts/api.md] — atendido: título e frase por tipo, `link: "/ponto"`, `tag` por tipo e dia, só o horário previsto da própria pessoa.
- [ ] CHK039 O "dia" do lembrete tem uma definição só? [Consistency, spec §Entidades × data-model.md] — não atendido: a spec diz "dia do ponto" (com a virada às 6h de `dia_corrente`), o modelo de dados diz "dia corrido de São Paulo".
- [ ] CHK040 Está definido o efeito do "Sair" sobre os lembretes? [Gap, FR-023, História 4] — não atendido: o "Sair" da 332 desliga o aparelho (`frontend/apps/internal/src/lib/avisos.ts:141-145`, `desativarAoSair`), porque o aviso das Conversas leva dado de cliente; o lembrete do ponto não leva, mas quem sair do sistema para de receber. A spec não diz se isso é o desejado.
- [ ] CHK041 O cenário do verify que conta envios define o universo de pessoas? [Measurability, verify cenários 14, 15, 19, 20] — não atendido: o espelho traz os aparelhos reais da equipe (`app/config.py:262`) e o `ciclo()` do contrato interno não recebe filtro de pessoas; com o envio destravado para o verify, pessoas reais com jornada e aparelho entram na conta e ganham linha em `ponto_lembretes`.

## 3. RBAC e público do aviso

- [x] CHK042 O gate do registro do aparelho está definido para os três endpoints do push? [Completeness, RBAC, FR-021] — atendido: COMERCIAL, SUPERADMIN ou jornada vigente.
- [ ] CHK043 O público de cada aviso tem a mesma definição em spec, pesquisa e contrato interno? [Consistency, FR-022 × research R-9 × contracts/interno.md] — não atendido: FR-022 e R-9 dizem "jornada, ativa e com acesso"; o contrato interno diz só "pessoa ativa" no filtro da entrega e nos candidatos do ciclo (sem `has_access`).
- [ ] CHK044 Cada gate novo ou alterado tem um cenário que deve falhar? [Coverage, Constituição VIII, História 2 cenário 4] — não atendido: há 403 para regras por não-Superadmin (11) e para registro sem jornada (18); faltam "ler o motivo de outra pessoa" (História 2, cenário 4, sem linha na tabela do verify) e `PUT /api/ponto/lembretes` sem jornada (403 no contrato, sem cenário).
- [x] CHK045 Quem configura as regras está definido e coerente? [Consistency, FR-008, FR-016, RBAC] — atendido: o RH = Superadmin real (`pode_gerir_rh`).
- [ ] CHK046 As tarefas pedem a atualização da declaração `RBAC:` do módulo do push? [Constituição XIII, T024] — não atendido: `app/api/push.py:3-5` declara "COMERCIAL e SUPERADMIN"; a T024 muda o gate e não cita o comentário.
- [x] CHK047 O "Ver como" está coberto nos endpoints novos? [Coverage, RBAC] — atendido: "sempre sobre si"; os gates herdados (`bate_ponto`, `pode_gerir_rh`) leem o papel real.

## 4. Texto por superfície e estados de tela

- [ ] CHK048 Todo texto novo está listado, por superfície? [Completeness, research R-10, Constituição XV] — não atendido: faltam as mensagens de erro de campo de `PUT /api/rh/regras-do-ponto` (fora de 5 a 120; hora inválida), de `fields.ligado`, e o erro de falha ao ativar ou desativar os lembretes ("Não foi possível … Tente novamente.").
- [x] CHK049 Os textos listados seguem o glossário e o tom do app interno? [Clarity, R-10, Constituição XV] — atendido: "Informe o motivo", "Ex.:", confirmação como fato ("Regras salvas.", "Lembretes ativados neste aparelho."), sem exclamação.
- [ ] CHK050 Os textos da spec e da R-10 batem entre si e com o comportamento? [Consistency, Histórias 2 e 5 × R-10] — não atendido: "1 h" (spec) × "1h" (R-10); "Motivo: …" na pendência da História 2 × motivo entre aspas na R-10; "O celular avisa na entrada, no almoço e na saída." omite a volta do almoço; rótulo "a partir de" (ver CHK012).
- [ ] CHK051 Os estados do bloco de lembretes estão definidos como combinação da preferência (ligada/desligada) com o estado do aparelho, dizendo o que "Ativar" e "Desativar" fazem em cada um? [Completeness, FR-023, FR-024, T027] — não atendido: o FR-024 lista "ativado, desativado, bloqueado, iPhone, sem suporte"; `lib/avisos.ts` tem seis estados (`desligado`, `sem_suporte`, `iphone_fora_da_tela_de_inicio`, `negado`, `inativo`, `ativo`) e a preferência é outro eixo. Não está dito se "Desativar" só grava `ligado: false` ou também remove o aparelho de quem não é das Conversas, nem o que "Ativar" faz com aparelho já registrado e preferência desligada.
- [ ] CHK052 O "Agora não" está definido? [Gap, História 4] — não atendido: onde a escolha fica guardada (aparelho, servidor), por quanto tempo, e o texto da "linha discreta"; a T027 não cita o estado.
- [ ] CHK053 Os estados do pedido do motivo estão completos? [Coverage, FR-011, Constituição V] — não atendido: cancelar, carregando e erro no campo estão (T010, T011); falta o reenvio com o motivo recusado por outra razão (saiu do raio, localização imprecisa), dizendo se o texto digitado fica preservado.
- [x] CHK054 A linha "Almoço não batido" tem condição definida, para a pessoa e para o RH? [Clarity, FR-025, História 5, contracts/interno.md] — atendido: dia fechado, mais de 4 h, sem almoço batido; zero em dia de evento.
- [x] CHK055 As restrições de celular estão especificadas para as telas novas? [Non-Functional, plan §Contexto técnico, spec §Verificação] — atendido: 390 px, sem rolagem lateral; motivo longo quebra palavra.

## Resumo

44 itens de requisito (CHK012–CHK055), 23 atendidos e 21 não atendidos: CHK012, CHK017, CHK020,
CHK021, CHK025, CHK026, CHK030, CHK031, CHK036, CHK037, CHK039, CHK040, CHK041, CHK043, CHK044,
CHK046, CHK048, CHK050, CHK051, CHK052, CHK053. Os 11 portões fixos ficam para o fim do ciclo.

## Notas

- Marque como concluído: `[x]`
- Anote achados na própria linha
- Itens numerados em sequência para referência
