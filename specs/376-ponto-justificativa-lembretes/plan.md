# Plano de implementação: 376 — Ponto: justificativa fora do horário e lembretes no celular

**Branch**: `376-ponto-justificativa-lembretes` | **Data**: 2026-12-07 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/376-ponto-justificativa-lembretes/spec.md`

**Nota**: a constituição (`.specify/memory/constitution.md`, v3.3.0) é lida em tempo de execução — o
Constitution Check abaixo é o que ela cobra.

## Resumo

Três mudanças no ponto da 363, todas em cima do que já existe:

1. **Justificativa.** `ponto_ops.bater` passa a comparar a batida de entrada ou de saída na sede com o
   previsto do dia (o mesmo `janela_prevista` do cálculo). Acima do limite configurado e sem motivo,
   recusa com `justificativa_obrigatoria` (409, sem tentativa). Com motivo, grava em
   `ponto_marcacoes.justificativa`. A batida justificada entra nas pendências calculadas do RH pelo
   mecanismo de "batida a rever" (`revista_em`), com um motivo novo, `fora_do_horario`.
2. **Lembretes.** Módulo novo `app/rh/lembrete_ops.py`: uma função pura diz que lembretes são devidos
   agora para um dia; o ciclo reserva cada um na tabela `ponto_lembretes` (restrição única) e entrega
   pelo Web Push da 332. Uma thread de minuto em `app/__init__.py` chama o ciclo. O aviso ganha um
   **público**: o das Conversas segue só para quem atende; o do ponto vai a quem tem jornada. O registro
   do aparelho passa a aceitar quem tem jornada.
3. **Almoço à vista.** `ponto_calculo.Resultado` ganha `almoco_descontado_min`; o mês mostra a linha.

Sem variável de ambiente nova, sem dependência nova, sem mudança no cálculo do saldo.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) no
frontend

**Dependências principais**: as do projeto. Web Push é o módulo próprio `app/push/webpush.py` (332),
sem biblioteca nova.

**Armazenamento**: PostgreSQL. Migration à mão `f376a1b2c3d4` (aditiva), `down_revision =
"f363a1b2c3d4"` (ponta da `main` e desta branch).

**Verificação**: `specs/376-ponto-justificativa-lembretes/verify_376.py` contra o espelho `manto_363b`
(`.local-db-url` da worktree), com o relógio do RH trocado e `webpush.enviar` dublado; regressão
`verify_363.py`, `verify_363b.py` e `verify_332.py`; `npm run typecheck`; telas abertas a 390 px.

**Plataforma-alvo**: web; "Meu ponto" é usado no celular (390 px, sem rolagem lateral).

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: o ciclo de lembretes roda a cada 60 s em cada processo (três em produção) e
faz, sem ninguém a lembrar, uma consulta por passada (pessoas com jornada, lembretes ligados e aparelho). A batida ganha uma leitura do dia
(`apuracao.carregar` de um dia, cinco consultas pequenas) só para entrada e saída na sede.

**Restrições**: a hora é a do servidor (`relogio.agora()`); a recusa nova não grava tentativa; o push
nunca derruba quem chamou; o `startCommand` roda `flask db upgrade && python seed.py` sem
`MANTO_SEM_THREADS`, então a thread dorme antes de tocar o banco e tolera tabela ausente; campo novo
do payload é opcional no React (backend e bundle ficam em versões diferentes por minutos no deploy).

**Escala/escopo**: 1 tabela nova, 4 colunas, 2 endpoints novos, 8 alterados, 1 módulo novo, 1 thread,
3 componentes novos e 6 alterados no app interno.

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1 — segue aprovado.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | Web Push, service worker e `lib/avisos.ts` da 332; `janela_prevista` e `apuracao.contexto` da 363; pendência "batida a rever" e `marcar_revista`; `Dialog` e `Button` do `@manto/ui`; formulário e estilos de `components/Ponto/campos`. Nada é duplicado. |
| II. Padrões de código | type hints e docstrings; constantes em `app/rh/constantes.py` e `app/push/constantes.py`; TS estrito; `ruff check` nos tocados, `ruff format` só nos novos. |
| III. Camadas / API First | regra em `app/rh/*_ops.py` e `ponto_calculo.py` (puros, sem `flask.request`); `app/api/ponto_*.py`, `rh_*.py` e `push.py` só validam RBAC, chamam e serializam. Nenhum módulo novo em `app/api/`. |
| IV. Não quebrar o que funciona | migration aditiva; `Aviso.publico` nasce com o valor das Conversas, então os chamadores da 332 não mudam; a recusa nova só existe acima do limite; `verify_363`, `verify_363b` e `verify_332` como regressão. |
| V. UI/UX com feedback | TanStack Query; botão com `loading`; erro no campo do motivo; estados dos lembretes escritos. |
| VI. Esteira (Nível 1) | specify → plan → checklist → tasks → analyze → implement → converge. O `/speckit-clarify` não abriu rodada: as dúvidas viraram premissas na spec (pedido do dono: o mínimo de confirmações). |
| VII. Living Spec | spec escrita antes do código; `docs/regras-de-negocio/rh.md`, `docs/01`, `02`, `03`, `05` e notas de decisão ao fechar. |
| VIII. Verify antes do núcleo | `verify_376.py` escrito na fase Foundational, falhando pelos motivos certos antes do núcleo. |
| IX. Dinheiro BRL | não se aplica. |
| X. Mobile-first público | não toca superfície pública; "Meu ponto" é interno, mas nasce em 390 px. |
| XI. Framer Motion | o pedido do motivo usa o `Dialog` do `@manto/ui` (já animado); a oferta de lembretes entra com o padrão do cartão (`useReducedMotion`). |
| XII. Combobox / Maps | não se aplica. |
| XIII. RBAC declarado | tabela na spec; gate no início de cada view (`_require_ponto`, `_require_rh`, `_negado` do push ampliado); linhas em `docs/01` §4.3. |
| XIV. Config / efeito externo | nenhuma env nova. O único efeito externo é o Web Push, já travado por `WEB_PUSH_SUPPRESS` (derivado do host do banco) e desligado sem as chaves VAPID. O ciclo nem reserva lembrete quando o push está parado. |
| XV. Texto por superfície | app interno: operacional. Textos novos na `research.md` §R-10, lidos na tela aberta. Notificação: título curto e uma frase. Nenhum texto comparado em lógica (a tela compara `codigo`). |
| Stack | migration à mão, `down_revision` = head; sem Jinja; sem segredo. |
| Operação e Deploy | não toca `startCommand`. Backend: sobe junto com a 363b, num deploy só, à noite. |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/376-ponto-justificativa-lembretes/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/api.md
├── checklists/
├── tasks.md
└── verify_376.py
```

### Código

```text
migrations/versions/f376a1b2c3d4_ponto_justificativa_lembretes.py   # novo, à mão
app/models.py                      # PontoMarcacao.justificativa; SiteSetting (2); User.ponto_lembretes; PontoLembrete
app/rh/constantes.py               # limites, tipos de lembrete, código da recusa, motivo do "a rever"
app/rh/ponto_calculo.py            # janela_prevista (pública), fora_do_horario, almoco_descontado_min
app/rh/ponto_ops.py                # bater(justificativa=...), limite_da_justificativa
app/rh/lembrete_ops.py             # novo: devidos (puro), ciclo, ligar
app/rh/cadastro_ops.py             # definir_regras (limite e horário do almoço)
app/rh/rh_leitura.py               # justificativa na marcação; "a rever" fora_do_horario; almoço descontado; regras no painel; lembretes no meu_ponto
app/push/constantes.py, push_ops.py  # público do aviso; `parado()` público
app/api/push.py                    # gate: Conversas OU jornada
app/api/ponto_write.py             # justificativa na batida; PUT /ponto/lembretes
app/api/rh_write.py                # PUT /rh/regras-do-ponto
app/__init__.py                    # _start_ponto_lembretes
frontend/apps/internal/src/lib/{ponto,rh}.ts
frontend/apps/internal/src/components/Ponto/{BaterPontoCard,EspelhoDoMes,formatos}.ts(x)
frontend/apps/internal/src/components/Ponto/{JustificarBatidaModal,LembretesDoPonto}.tsx   # novos
frontend/apps/internal/src/components/Rh/{PendenciaItem}.tsx, {RegrasDoPontoForm,JustificativasDaBatida}.tsx (novos)
frontend/apps/internal/src/pages/{MeuPontoPage,RhConfiguracaoPage,RhPessoaPage}.tsx
```

**Decisão de estrutura**: a justificativa é parte de "bater", fica em `ponto_ops`; a comparação com o
previsto é conta do dia, fica em `ponto_calculo`. Os lembretes ganham módulo próprio porque têm ciclo
de vida próprio (thread, reserva, entrega) e não devem engordar `ponto_ops`. O público do aviso mora no
`push`, que é a camada que decide a quem entregar.

## Rastreamento de complexidade

Sem violação a justificar.
