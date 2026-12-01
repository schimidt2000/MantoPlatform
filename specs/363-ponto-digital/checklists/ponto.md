# Checklist de qualidade dos requisitos: cálculo do dia, bloqueio e ajuste, RBAC e celular (363)

**Purpose**: testar se os requisitos do ponto, da ausência e das férias estão completos, claros e mensuráveis
antes de implementar (não testa o código)
**Created**: 2026-11-25
**Feature**: [spec.md](../spec.md) · [plan.md](../plan.md) · [data-model.md](../data-model.md) ·
[contracts/api.md](../contracts/api.md)
**Público**: quem implementa, antes das tarefas · **Profundidade**: padrão

## Cálculo do dia

- [x] CHK001 O intervalo descontado está definido para os dois casos (almoço batido e não batido), com o corte que separa meio período de dia cheio? [Clarity, Spec §FR-007, data-model §Regras 2]
- [x] CHK002 A regra do almoço não batido evita que chegar mais tarde resulte em saldo melhor? [Consistency, data-model §Regras 2]
- [x] CHK003 A tolerância está quantificada (por marcação e por dia) e diz o que acontece fora dela? [Measurability, Spec §FR-017, data-model §Regras 3]
- [x] CHK004 A tolerância está definida para o dia com ausência de trecho, em que a entrada ou a saída prevista muda? [Edge Case, data-model §Regras 3]
- [x] CHK005 "Dia de evento" está definido para a saída no evento e para o espelho (entrada no evento, saída na sede)? [Completeness, Spec §FR-032]
- [x] CHK006 "Em evento" tem fórmula única, e está dito que não soma ao saldo nem aparece como hora extra? [Clarity, Spec §FR-033, data-model §Regras 4]
- [x] CHK007 Os estados do dia que não fecham (sem saída, sem volta do almoço, saída no evento sem entrada) estão definidos quanto ao que somam à semana? [Completeness, data-model §Regras 6]
- [x] CHK008 "Falta" tem definição objetiva (dia de jornada, passado, sem marcação, sem cobertura) e está dito que hoje nunca é falta? [Clarity, data-model §Regras 5 e 7]
- [x] CHK009 Estão definidas todas as saídas de uma falta para o RH (manter, descontar das férias, lançar batida) e o efeito de cada uma no saldo e na lista de pendências? [Coverage, Spec §FR-020a, §FR-040, §Casos de borda]
- [x] CHK010 Está definido a que dia pertence a batida depois da meia-noite, com e sem evento? [Edge Case, Spec §FR-031, data-model §A que dia pertence]
- [x] CHK011 A vigência da jornada diz como o passado é calculado depois de uma troca, e quem pode ter jornada sobreposta? [Consistency, Spec §FR-002, data-model §rh_jornadas]
- [x] CHK012 Está dito o que o dia mostra quando há batida em dia de férias, de ausência aceita ou sem expediente? [Edge Case, Spec §Casos de borda]

## Bloqueio por localização e caminho do ajuste

- [x] CHK013 As três recusas por localização (sem posição, imprecisa, fora do raio) estão definidas com ordem e critério numérico? [Clarity, Spec §FR-011, §FR-012, research §R-5]
- [x] CHK014 Os raios iniciais estão quantificados e está dito quem os altera e dentro de que faixa? [Measurability, Spec §FR-004, §FR-030, contracts §PUT /api/rh/sede]
- [x] CHK015 Está definido o que a tentativa recusada guarda e que ela não conta como marcação? [Completeness, Spec §FR-013]
- [x] CHK016 Está definido quais recusas viram tentativa guardada e quais são erro de pedido (escala, cancelado, ordem)? [Consistency, data-model §ponto_tentativas]
- [x] CHK017 O pedido de ajuste é o único caminho de quem foi barrado, e os limites dele (dias para trás, repetição, cancelamento) estão escritos? [Completeness, Spec §FR-018, contracts §POST /api/ponto/pedidos]
- [x] CHK018 A decisão do RH sobre o pedido diz o que nasce (marcação de ajuste), o que acontece com a marcação que já existia, e o que a pessoa fica sabendo? [Completeness, Spec §FR-020, data-model §ponto_pedidos_ajuste]
- [x] CHK019 Há requisito para o estado "sede ainda não definida"? [Coverage, contracts §sede_nao_definida, research §R-14]
- [x] CHK020 A janela de horário da batida no evento está quantificada para entrada e saída, incluindo evento sem hora de término? [Clarity, Spec §FR-031, data-model §Evento sem hora de término]
- [x] CHK021 Está definido o que acontece quando o mapa não localiza o endereço do evento, e por quanto tempo esse resultado vale? [Edge Case, Spec §FR-030, data-model §evento_posicoes]
- [x] CHK022 A conferência da escala usa o mesmo critério na lista, na batida, no pedido e na decisão do RH? [Consistency, research §R-7, Spec §FR-029]
- [x] CHK023 Está dito o que acontece com a marcação quando o evento é cancelado ou a pessoa sai da escala depois? [Coverage, Spec §FR-034]
- [x] CHK024 A idempotência da batida (toque duplo, reenvio) está definida com o que a resposta devolve? [Clarity, Spec §FR-014, contracts §POST /api/ponto/marcacoes]

## RBAC e dado sensível

- [x] CHK025 Cada rota nova tem grupo de acesso declarado (própria pessoa, RH, arquivo) e o que os demais recebem? [Completeness, Spec §RBAC, contracts]
- [x] CHK026 Está dito que "própria pessoa" vem da sessão e nunca de id do cliente, e que recurso de outro devolve 404? [Clarity, Spec §RBAC]
- [x] CHK027 O efeito do "Ver como" está definido para bater, para gerir o RH e para abrir atestado? [Coverage, Spec §FR-044, research §R-2]
- [x] CHK028 O acesso ao atestado diz quem abre, o que os outros recebem, e há cenário que deve falhar? [Measurability, Spec §FR-025, §Verificação 16]
- [x] CHK029 Está definido que a posição da sede não vai ao navegador de quem bate ponto? [Completeness, research §R-5]
- [x] CHK030 A coleta da localização está limitada no tempo (só no toque) e a ciência da pessoa tem registro? [Completeness, Spec §FR-010]
- [x] CHK031 O prazo de guarda de marcações, tentativas e atestados está decidido ou registrado como dívida? [Assumption, Spec §Premissas]
- [x] CHK032 Cada história nomeia os cenários do verify que a provam, com os que devem falhar? [Traceability, Spec §Verificação]

## Uso no celular

- [x] CHK033 O requisito de 390 px é objetivo (sem rolagem lateral, alvo mínimo em px)? [Measurability, Spec §FR-006, §SC-008]
- [x] CHK034 O número de toques e o tempo para bater estão quantificados, e há caminho previsto para cumprir (cartão no início, atalho no ícone)? [Measurability, Spec §SC-001, research §R-12]
- [x] CHK035 Os estados do botão de bater estão definidos (lendo a localização, enviando, recusado, gravado) e o segundo toque está tratado? [Completeness, Spec §FR-006, §FR-014]
- [x] CHK036 Os três erros do aparelho ao ler a posição (permissão negada, posição indisponível, tempo esgotado) têm orientação definida para a pessoa? [Coverage, Spec §FR-012, research §R-4]
- [x] CHK037 Os textos fixos da tela estão listados e seguem o tom do app interno? [Consistency, plan §Constitution Check XV]
- [x] CHK038 Os estados vazios estão definidos (sem jornada hoje, dia fechado, sem evento no dia, sem regra de férias, sem pendências)? [Coverage, contracts §GET /api/ponto/meu]
- [x] CHK039 Está registrado o que só se confere em aparelho de verdade (permissão de localização com o sistema instalado)? [Dependency, Spec §Verificação, quickstart §5]

## Férias

- [x] CHK040 O direito está definido por fórmula, com a data do próximo, e está dito o que falta para a pessoa ter controle de férias? [Clarity, Spec §FR-036, §FR-037, data-model §Férias]
- [x] CHK041 Os três tipos de lançamento têm sinal, validação e desfazer definidos? [Completeness, data-model §rh_ferias_lancamentos, Spec §FR-043]
- [x] CHK042 Está definido o que conta como "falta" para o desconto, e que não se desconta duas vezes? [Clarity, Spec §FR-040, contracts §POST ferias]
- [x] CHK043 Período maior que o saldo e período que cruza outro têm comportamento distinto e descrito? [Consistency, Spec §FR-038]

## Dependências e premissas

- [x] CHK044 A premissa "o saldo é informativo, não altera pagamento" está escrita e confirmada pelo dono? [Assumption, Spec §Clarifications, §FR-017]
- [x] CHK045 O limite do aviso no celular (só quem tem Conversas recebe) está registrado como risco e dívida? [Dependency, plan §Riscos, research §R-10]
- [x] CHK046 A dependência do espelho `manto_363` no lugar do `manto_local` está registrada? [Dependency, plan §Rastreamento de complexidade]
- [x] CHK047 O risco do desconto de falta nas férias para quem é registrado está escrito para o dono decidir? [Assumption, Spec §Riscos]

## Notas

- Lacunas achadas nesta rodada e fechadas antes de marcar:
  - **FR-032 e FR-033**: o dia de evento só valia para a saída no evento; o espelho (entrada no evento de
    manhã, saída na sede) estava nas Clarifications e fora do requisito. Sem isso a manhã no evento viraria
    saldo positivo, que é a hora extra que o dono não quer.
  - **FR-007** e regra 2 do `data-model.md`: o corte do almoço não batido era de 6 horas; numa jornada de 7
    horas brutas, quem chegasse 1h05 atrasado teria saldo melhor do que quem chegasse 50 minutos atrasado.
    Passou para 4 horas.
  - **FR-020a** (novo): a falta que o RH já viu ficaria 60 dias na lista de pendências. O RH passa a poder
    mantê-la como falta. Sem tabela nova: é uma ausência `tipo="falta"`, já recusada.
  - **FR-006**: alvo de toque de 44 px, estados do botão e a regra "só se bate em dia da semana que está na
    jornada" (recusa `sem_jornada_no_dia`).
  - **FR-022**: limite de um ano à frente para a ausência.
  - **FR-031**: a batida no evento pertence ao dia em que o evento começa; evento sem hora de término vale
    início mais 2 horas.
  - **FR-036**: o controle de férias exige data de início e dias por ano.
  - Batida em dia sem expediente entra como "batida a rever", como a de dia de férias.
- CHK046: o `manto_local` está em `d334b2c4e6f8` (migration de outra branch, sem push); o verify roda num
  espelho próprio, `manto_363`, restaurado do dump de 25/11. Registrado no `plan.md`.
- Contagem de rotas depois desta rodada: 32 (9 da pessoa, 23 do RH). A implementação acrescentou a 33ª,
  `GET /api/ponto/eventos?dia=`, para o pedido de ajuste feito depois poder vincular o evento.
