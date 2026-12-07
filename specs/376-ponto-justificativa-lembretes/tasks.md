# Tasks: 376 — Ponto: justificativa fora do horário e lembretes no celular

**Input**: artefatos em `/specs/376-ponto-justificativa-lembretes/`

**Pré-requisitos**: plan.md, spec.md (histórias e tabela "Verificação"), research.md, data-model.md,
contracts/api.md, contracts/interno.md

**Verificação (constituição, Princípio VIII)**: `specs/376-ponto-justificativa-lembretes/verify_376.py`
contra o espelho `manto_363b`. Nasce na fase Foundational, falhando pelos motivos certos, antes do
núcleo.

**Organização**: por história da spec. US1 justificativa na batida (P1) · US2 o RH lê o motivo e
define o limite (P1) · US3 lembretes (P2) · US4 ativar e desativar no aparelho (P2) · US5 almoço
descontado à vista (P3).

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [ ] T001 Constantes em `app/rh/constantes.py` (data-model §Constantes: limites da justificativa,
      código da recusa, motivo `fora_do_horario`, sentidos, tipos e janela dos lembretes)
- [ ] T002 [P] `app/push/constantes.py`: `PUBLICO_CONVERSAS` e `PUBLICO_PONTO`

---

## Phase 2: Foundational (bloqueia as histórias)

- [ ] T003 Modelos em `app/models.py`: `PontoMarcacao.justificativa`,
      `SiteSetting.ponto_justificar_apos_min`, `SiteSetting.ponto_lembrete_almoco`,
      `User.ponto_lembretes` e a classe `PontoLembrete` (data-model.md)
- [ ] T004 Migration manual `migrations/versions/f376a1b2c3d4_ponto_justificativa_lembretes.py`
      (`down_revision = "f363a1b2c3d4"`, upgrade e downgrade completos); aplicar no `manto_363b` com
      `flask db upgrade && python seed.py`
- [ ] T005 **`specs/376-ponto-justificativa-lembretes/verify_376.py`** — os 22 cenários da spec
      (login pela API; escrita conferida por conexão separada; recusas 2, 5, 8, 11, 15, 16 e 18;
      relógio do RH trocado; `webpush.enviar` dublado; limpeza no `finally`) — escrito AGORA e
      FALHANDO nos cenários ainda não construídos

**Checkpoint**: colunas e tabela no espelho; verify falhando pelos motivos certos.

---

## Phase 3: História 1 — A batida fora do horário pede o motivo (P1) 🎯 MVP

**Objetivo**: entrada ou saída na sede além do limite só registra com o motivo escrito.

**Verificação da história**: cenários 1 a 8 em PASS; "Meu ponto" aberto a 390 px.

- [ ] T006 [US1] `app/rh/ponto_calculo.py`: `janela_prevista` pública, `ForaDoHorario` e
      `fora_do_horario(ctx, tipo, quando, limite_min)` (R-1, R-2)
- [ ] T007 [US1] `app/rh/ponto_ops.py`: `limite_da_justificativa()` e `bater(..., justificativa=None)`
      — depois de `_conferir_local`, antes de `_gravar_batida`; recusa `justificativa_obrigatoria` sem
      tentativa; motivo até 500 caracteres; dentro do limite o motivo enviado é descartado (FR-007)
- [ ] T008 [US1] `app/api/ponto_write.py` (lê `justificativa` do corpo) e
      `app/rh/rh_leitura.py::serializar_marcacao` (devolve `justificativa`)
- [ ] T009 [P] [US1] `frontend/apps/internal/src/lib/ponto.ts`: `Marcacao.justificativa`,
      `CorpoDaBatida.justificativa`, código `justificativa_obrigatoria` e leitura dos extras da recusa
      (`previsto`, `agora`, `diferenca_min`, `sentido`)
- [ ] T010 [US1] `frontend/apps/internal/src/components/Ponto/JustificarBatidaModal.tsx` (novo):
      título por tipo e sentido, corpo com previsto e agora, campo "Motivo", erro no campo (R-10)
- [ ] T011 [US1] `frontend/apps/internal/src/components/Ponto/BaterPontoCard.tsx`: guarda a posição
      lida, abre o pedido na recusa `justificativa_obrigatoria` e reenvia a mesma batida com o motivo;
      cancelar não registra
- [ ] T012 [US1] `frontend/apps/internal/src/components/Ponto/EspelhoDoMes.tsx`: "Motivo: …" sob a
      batida

**Checkpoint**: história 1 verificada sozinha.

---

## Phase 4: História 2 — O RH lê o motivo e define o limite (P1)

**Objetivo**: a batida justificada vira pendência "a ver" com o texto; o limite é do RH.

**Verificação da história**: cenários 9 a 11 em PASS; pendências e configuração do RH abertas.

- [ ] T013 [US2] `app/rh/rh_leitura.py`: `_a_rever` com o motivo `fora_do_horario` e a lista
      `justificativas` (R-4) em `pendencias()` e `ponto_da_pessoa`; `painel` devolve `regras`
- [ ] T014 [US2] `app/rh/cadastro_ops.py`: `definir_regras(dados)` — `justificar_apos_min` de 5 a 120
      e `lembrete_almoco` em `HH:MM` (R-5)
- [ ] T015 [US2] `app/api/rh_write.py`: `PUT /api/rh/regras-do-ponto` (gate `_require_rh`)
- [ ] T016 [P] [US2] `frontend/apps/internal/src/lib/rh.ts`: tipos `Regras` e `Justificativa`, motivo
      `fora_do_horario`, `useSalvarRegrasDoPonto`
- [ ] T017 [US2] `frontend/apps/internal/src/components/Rh/PendenciaItem.tsx`: "Batida fora do
      horário", uma linha por batida com o motivo entre aspas, botão "Marcar como vista"
- [ ] T018 [US2] `frontend/apps/internal/src/components/Rh/RegrasDoPontoForm.tsx` (novo) e
      `frontend/apps/internal/src/pages/RhConfiguracaoPage.tsx`: seção "Regras do ponto"
- [ ] T019 [US2] `frontend/apps/internal/src/pages/RhPessoaPage.tsx`: o "a rever" por
      `fora_do_horario` mostra as justificativas

**Checkpoint**: histórias 1 e 2 funcionam de forma independente.

---

## Phase 5: História 3 — O celular lembra a hora de bater (P2)

**Objetivo**: quatro lembretes por dia, um de cada, sem envio em dobro.

**Verificação da história**: cenários 12 a 16 em PASS.

- [ ] T020 [US3] `app/rh/lembrete_ops.py` (novo): `devidos(ctx, agora, *, hora_almoco, janela_min)`,
      função pura (R-6)
- [ ] T021 [US3] `app/push/push_ops.py`: `Aviso.publico` e `Aviso.ttl_s`, `_aparelhos` filtrando pelo
      público e `parado()` público (R-9)
- [ ] T022 [US3] `app/rh/lembrete_ops.py`: `hora_do_almoco()` e `ciclo(agora=None, *, user_ids=None)`
      — sai cedo com o push parado; pessoas ativas e com acesso, com jornada, lembretes ligados e
      aparelho; reserva em `ponto_lembretes` comitada antes da entrega (R-7); uma chamada a
      `despachar_varios` por passada; prazo de 20 minutos no serviço de avisos; sem lembrete de saída
      em dia com evento na escala; textos da R-10
- [ ] T023 [US3] `app/__init__.py`: `_start_ponto_lembretes(app)` atrás de `MANTO_SEM_THREADS` (R-8)

**Checkpoint**: lembretes saem uma vez só, no minuto certo.

---

## Phase 6: História 4 — Ativar e desativar os lembretes no aparelho (P2)

**Objetivo**: quem tem jornada registra o aparelho e liga ou desliga os lembretes do ponto.

**Verificação da história**: cenários 17 a 20 em PASS; oferta e estados abertos em "Meu ponto".

- [ ] T024 [US4] `app/api/push.py`: gate `pode_conversas(user) or bate_ponto(user)` e o comentário
      `RBAC:` do topo do módulo atualizado (Princípio XIII)
- [ ] T025 [US4] `app/rh/lembrete_ops.py::ligar`, `app/api/ponto_write.py` (`PUT /api/ponto/lembretes`)
      e `app/rh/rh_leitura.py::meu_ponto` (`lembretes: {ligado}`)
- [ ] T026 [P] [US4] `frontend/apps/internal/src/lib/ponto.ts`: `MeuPonto.lembretes` e
      `useLembretesDoPonto`
- [ ] T027 [US4] `frontend/apps/internal/src/components/Ponto/LembretesDoPonto.tsx` (novo): oferta
      ("Ativar lembretes" e "Agora não", guardado no aparelho), ativado, desativar, bloqueado, iPhone
      fora da Tela de Início e sem suporte (reusa `lib/avisos.ts`)
- [ ] T028 [US4] `frontend/apps/internal/src/pages/MeuPontoPage.tsx` e
      `components/Ponto/BaterPontoCard.tsx`: a oferta aparece depois do aviso da localização

**Checkpoint**: aparelho do Figurino recebe lembrete e nunca aviso de conversa.

---

## Phase 7: História 5 — O almoço não batido aparece no dia (P3)

**Objetivo**: o desconto automático deixa de ser invisível.

**Verificação da história**: cenário 21 em PASS; linha no mês.

- [ ] T029 [US5] `app/rh/ponto_calculo.py`: `Resultado.almoco_descontado_min`
- [ ] T030 [US5] `app/rh/rh_leitura.py::serializar_dia`: `almoco_descontado_min`
- [ ] T031 [US5] `frontend/apps/internal/src/components/Ponto/EspelhoDoMes.tsx` e `lib/ponto.ts`:
      "Almoço não batido: 1h descontada."

---

## Phase 8: Polimento e transversais

- [ ] T032 Regressão: `verify_363.py` (31), `verify_363b.py` (12) e o verify da 332 em PASS
- [ ] T033 `cd frontend && npm run typecheck` limpo (três SPAs) e `ruff check` nos arquivos tocados
      (`ruff format` só nos novos)
- [ ] T034 Telas abertas a 390 px (skill `manto-conferir-tela`): pedido do motivo, mês com motivo e
      almoço descontado, oferta e estados dos lembretes, pendência do RH, "Regras do ponto"
- [ ] T035 Texto novo conferido pelo Princípio XV, na tela aberta junto dos vizinhos
- [ ] T036 Gates de RBAC na tabela de `docs/01` §4.3
- [ ] T037 Docs por fonte única: `docs/01`, `docs/02`, `docs/03` (entrada no topo), `docs/05`,
      `docs/regras-de-negocio/rh.md`, notas em `docs/decisoes/` e índice de specs
- [ ] T038 `quickstart.md` executado de ponta a ponta

---

## Dependências e ordem

- Setup → Foundational (T003 → T004 → T005) → histórias → Polimento
- T005 termina, e falha, antes de T006, T007, T013, T014, T020, T022 e T029
- Dentro da história: `_ops` antes do endpoint; a tela só depende do contrato (`contracts/api.md`)
- US2 lê o que a US1 grava; US4 usa o módulo da US3; US5 é independente

## Divisão entre agentes (um dono por arquivo)

| Frente | Tarefas | Arquivos |
|---|---|---|
| Fundação (sessão principal) | T001–T004 | `app/rh/constantes.py`, `app/push/constantes.py`, `app/models.py`, a migration |
| Verify | T005 | `verify_376.py` |
| Núcleo do ponto | T006–T008, T013–T015, T025 (endpoint e leitura), T029, T030 | `app/rh/{ponto_calculo,ponto_ops,rh_leitura,cadastro_ops}.py`, `app/api/{ponto_write,rh_write}.py` |
| Lembretes e push | T020–T024, T025 (`ligar`) | `app/rh/lembrete_ops.py`, `app/push/push_ops.py`, `app/api/push.py`, `app/__init__.py` |
| Telas do ponto | T009–T012, T026–T028, T031 | `lib/ponto.ts`, `components/Ponto/*`, `pages/MeuPontoPage.tsx` |
| Telas do RH | T016–T019 | `lib/rh.ts`, `components/Rh/*`, `pages/Rh*.tsx` |

Só uma frente roda verify por vez: os verifies do ponto dividem as mesmas pessoas de teste.

## Estratégia

- **MVP**: Setup + Foundational + US1 + US2 (a justificativa de ponta a ponta)
- **Incremental**: US3 + US4 (lembretes) e US5 (almoço à vista) não mudam o que a US1 entrega
- Commit por grupo lógico (`feat(376):`, `docs(376):`), sempre por caminho
