---
description: "Tasks da feature 363 — ponto pelo celular, ausência e férias"
---
# Tasks: ponto pelo celular, ausência e férias (363)

**Input**: artefatos em `/specs/363-ponto-digital/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md, data-model.md,
contracts/api.md

**Verificação (Princípio VIII)**: `specs/363-ponto-digital/verify_363.py`, contra o espelho `manto_363`
(exceção ao `manto_local` registrada no plano). Escrito na fase Foundational, antes do núcleo; nasce falhando
por rota inexistente.

**Organização**: por história da spec. As histórias 1 e 2 são P1 e formam a primeira fatia útil; 3, 4 e 5 não
dependem umas das outras.

## Formato: `[ID] [P?] [Story] Descrição`

## Phase 1: Setup

- [x] T001 Ambiente da worktree `C:\tmp\mp363`: espelho `manto_363` restaurado de
      `backups/manto_2026-11-25_0200.dump` (head `f360a1b2c3d4`), URL em `.local-db-url`, junção de
      `frontend/node_modules` para o checkout principal, Python pelo `.venv` do checkout principal;
      `.specify/feature.json` apontando para `specs/363-ponto-digital`

---

## Phase 2: Foundational (bloqueia as histórias)

- [x] T002 Pacote `app/rh/__init__.py` e `app/rh/constantes.py`: tipos de batida e a ordem aceita, origens,
      situações (pedido, ausência), tipos de ausência e de lançamento de férias, códigos de recusa, raios padrão
      e faixa (50 a 5000), tolerâncias (5 e 10 min), corte do almoço (4 h), janelas do evento (30 min, 3 h, 2 h),
      virada do dia (6 h), limites de data (30 dias atrás, 1 ano à frente), janela das pendências (60 dias)
- [x] T003 Models em `app/models.py` conforme `data-model.md`: `JornadaTrabalho` (property tolerante `dias`),
      `PontoMarcacao`, `PontoTentativa`, `PontoPedidoAjuste`, `Ausencia`, `AusenciaAnexo`, `DiaSemExpediente`,
      `FeriasLancamento`, `EventoPosicao`; colunas novas em `User` (`talent_id`, `admitido_em`,
      `ferias_dias_por_ano`, `ponto_ciencia_em`) e em `SiteSetting` (`ponto_sede_lat`, `ponto_sede_lng`,
      `ponto_raio_sede_m`, `ponto_raio_evento_m`); índices parciais únicos também em `__table_args__`;
      `foreign_keys` explícito onde há mais de uma FK para `users`
- [x] T004 Migration manual `migrations/versions/f363a1b2c3d4_ponto_digital.py`
      (`down_revision = "f360a1b2c3d4"`; FKs com `ondelete`, CHECKs de tipo e situação, índices parciais
      únicos, defaults dos raios; `downgrade` completo); aplicar no `manto_363`
- [x] T005 [P] `app/rh/acesso.py`: `pode_gerir_rh(user)` (Superadmin real, por `user.roles`) e
      `bate_ponto(user)` (acesso ativo e jornada vigente hoje)
- [x] T006 [P] `app/rh/geo.py`: `distancia_m(lat1, lng1, lat2, lng2)` por haversine, em metros inteiros
- [x] T007 **`specs/363-ponto-digital/verify_363.py`** — os 31 cenários da spec (login só pela API; escrita
      conferida por conexão separada; cenários 3, 4, 9, 13, 16, 18, 19, 20, 21, 22, 28 e 29 DEVEM falhar;
      geocode substituído por resposta fixa; relógio do núcleo substituível; vaga existente com
      `talent_id IS NULL` assumida e devolvida; limpeza no `finally`; `--manter` deixa a semente para a tela)
      — escrito AGORA e falhando por rota inexistente
- [x] T008 Esqueleto de `app/api/ponto_read.py`, `app/api/ponto_write.py`, `app/api/rh_write.py` e troca do
      gate de `app/api/rh_read.py` (comentário `RBAC:` no topo, `_require_ponto()` e `_require_rh()` no início
      de cada view; sai `has_permission("rh.view")`); três imports novos em `app/api/__init__.py`;
      `bate_ponto` e `pode_gerir_rh` em `serialize_user` (`app/api/auth.py`)

**Checkpoint**: migration aplicada no `manto_363`, verify roda e falha pelos motivos certos.

---

## Phase 3: História 1 — Bater o ponto na sede, pelo celular (P1) 🎯 MVP

**Objetivo**: a pessoa com jornada bate entrada, almoço e saída pelo celular; fora do local não marca.

**Teste independente**: cenários 1 a 9 e 30 do verify; tela `/ponto` aberta em 390×844.

- [x] T009 [US1] `app/rh/ponto_calculo.py` — núcleo puro, sem banco: previsto do dia (jornada, dia sem
      expediente, férias, ausência aceita), feito (intervalo real ou previsto com corte de 4 h), tolerância,
      dia de evento e "em evento", falta, dia incompleto, hoje sem pendência, saldo da semana, próximas batidas
      aceitas (regras 1 a 8 do `data-model.md`)
- [x] T010 [US1] `app/rh/jornada_ops.py`: `jornada_do_dia`, `criar_vigencia` (fecha a anterior em D−1, trava a
      linha do usuário, recusa sobreposição), `encerrar`, validação dos dias, carga semanal e resumo em texto
- [x] T011 [US1] `app/rh/ponto_ops.py`: `bater` na sede (dia da batida, dia fora da jornada, ordem, local pela
      regra do R-5, tentativa recusada gravada, idempotência pelo índice parcial em savepoint), `dar_ciencia`,
      exceção `PontoRecusa` com `codigo` e extras
- [x] T012 [US1] `app/rh/rh_leitura.py`: `meu_ponto(user, mes)` com `hoje`, `semana`, `mes`, `pedidos` e
      `ferias` (uma consulta por tabela, sem N+1); serializers de marcação e de dia
- [x] T013 [US1] `app/maps.py`: `coordenadas_do_endereco(endereco)`; `app/__init__.py`:
      `Permissions-Policy` com `geolocation=(self)`
- [x] T014 [US1] `app/api/ponto_read.py` (`GET /api/ponto/meu`) e `app/api/ponto_write.py`
      (`POST /api/ponto/ciencia`, `POST /api/ponto/marcacoes`); `app/api/rh_write.py`: jornadas
      (`POST /api/rh/pessoas/<id>/jornadas`, `POST /api/rh/jornadas/<id>/encerrar`), sede
      (`PUT /api/rh/sede`, `POST /api/rh/sede/do-endereco`) e dias sem expediente (GET, POST, DELETE)
- [x] T015 [P] [US1] `frontend/apps/internal/src/lib/geolocalizacao.ts` (`lerPosicao()` com os três erros
      traduzidos) e `frontend/apps/internal/src/lib/ponto.ts` (tipos e hooks; campos novos de `/api/auth/me`
      opcionais em `lib/types.ts`)
- [x] T016 [US1] `frontend/apps/internal/src/components/Ponto/`: `BaterPontoCard`, `RecusaDaBatida`,
      `AvisoDeLocalizacao`, `DiaDoPonto`, `SemanaCard`; `pages/MeuPontoPage.tsx` (390 px, alvos ≥ 44 px,
      `useReducedMotion`, horas por recorte de string)
- [x] T017 [US1] `App.tsx` (rota `/ponto`), `lib/navigation.tsx` ("Meu ponto" para `bate_ponto`),
      `pages/DashboardPage.tsx` (cartão "Meu ponto" no topo) e `public/manifest.webmanifest` (atalho "Bater
      ponto")

**Checkpoint**: cenários 1 a 9 e 30 em OK.

---

## Phase 4: História 2 — O RH acompanha a equipe e resolve o que ficou pendente (P1)

**Objetivo**: o RH vê o ponto de cada pessoa, a lista do que pede decisão, e decide os pedidos de ajuste.

**Teste independente**: cenários 10 a 13 do verify; `/rh`, `/rh/pessoas/:id` e `/rh/configuracao` abertas.

- [x] T018 [US2] `app/rh/ponto_ops.py`: `pedir_ajuste`, `cancelar_pedido`, `decidir_pedido` (trava e relê;
      anula a viva do mesmo tipo e cria o ajuste com `substitui_id`), `lancar_marcacao` (RH), `anular`,
      `marcar_revista`
- [x] T019 [US2] `app/rh/ausencia_ops.py`: `manter_falta(pessoa, dia, motivo, autor)` (FR-020a; ausência
      `tipo="falta"`, `situacao="recusada"`)
- [x] T020 [US2] `app/rh/rh_leitura.py`: `equipe()`, `pessoa(id)`, `ponto_da_pessoa(id, mes)` (com tentativas
      e anuladas) e `pendencias()` (60 dias; pedidos, ausências, dia sem batida, dia incompleto, batida a rever)
- [x] T021 [US2] `app/notificacoes/notificacoes_ops.py`: `KIND_PONTO_PEDIDO_AJUSTE` e
      `KIND_PONTO_PEDIDO_DECIDIDO` no catálogo, `notificar_pedido_de_ajuste` e `notificar_ajuste_decidido`;
      push ao RH depois do commit (`push_ops.despachar`)
- [x] T022 [US2] `app/api/ponto_write.py` (`POST /api/ponto/pedidos`, `DELETE /api/ponto/pedidos/<id>`);
      `app/api/rh_read.py` (`dashboard` com sede e total, `pendencias`, `equipe`, `pessoas/<id>`,
      `pessoas/<id>/ponto`); `app/api/rh_write.py` (`PATCH /api/rh/pessoas/<id>`, `pedidos/<id>/decidir`,
      `pessoas/<id>/marcacoes`, `pessoas/<id>/faltas`, `marcacoes/<id>/anular`, `marcacoes/<id>/revista`)
- [x] T023 [P] [US2] `frontend/apps/internal/src/lib/rh.ts`: tipos e hooks do RH
- [x] T024 [US2] `components/Ponto/PedirAjusteModal.tsx` e a lista de pedidos em `MeuPontoPage`
- [x] T025 [US2] `components/Rh/`: `PendenciaItem`, `DecidirModal`, `JornadaForm`, `EspelhoDoMes`,
      `SedeForm`; `pages/RhDashboardPage.tsx` (pendências e equipe), `pages/RhPessoaPage.tsx` (abas Jornada e
      Ponto do mês), `pages/RhConfiguracaoPage.tsx` (sede, raios, dias sem expediente); rotas em `App.tsx` e
      item "RH" em `lib/navigation.tsx` para `pode_gerir_rh`

**Checkpoint**: cenários 1 a 13 e 30 em OK. Primeira fatia útil.

---

## Phase 5: História 3 — Avisar a ausência e anexar o atestado (P2)

**Objetivo**: a pessoa avisa a ausência com anexo; o RH decide; o atestado só abre para os dois.

**Teste independente**: cenários 14 a 16 do verify.

- [x] T026 [US3] `app/rh/ausencia_ops.py`: `avisar` (validações de data, trecho e férias), `anexar`
      (extensões de documento, 10 MB, `save_file(..., "atestados", nome)`), `cancelar`, `decidir` (trava e
      relê), serializer com anexos
- [x] T027 [US3] `app/__init__.py`: pastas conferidas por dono viram dicionário pasta → função; `atestados`
      abre para o dono da ausência ou `pode_gerir_rh`, senão 404; `UPLOAD_ATESTADOS` em `app/config.py` se as
      demais pastas têm chave
- [x] T028 [US3] `app/notificacoes/notificacoes_ops.py`: `KIND_RH_AUSENCIA_NOVA` e
      `KIND_RH_AUSENCIA_DECIDIDA` com os produtores
- [x] T029 [US3] `app/api/ponto_read.py` (`GET /api/ponto/ausencias`), `app/api/ponto_write.py` (POST
      multipart, anexos, DELETE), `app/api/rh_read.py` (`GET /api/rh/ausencias`), `app/api/rh_write.py`
      (`ausencias/<id>/decidir`)
- [x] T030 [US3] `components/Ponto/AvisarAusenciaModal.tsx` (`FileUpload`, `LinkDeArquivo`), lista de
      ausências em `MeuPontoPage`; aba Ausências em `RhPessoaPage` e decisão pela `DecidirModal`

**Checkpoint**: cenários 14 a 16 em OK.

---

## Phase 6: História 4 — Bater o ponto no evento (P2)

**Objetivo**: quem está na escala de um evento do dia bate no local do evento; o dia conta como cumprido.

**Teste independente**: cenários 17 a 23 do verify.

- [x] T031 [US4] `app/rh/geo.py`: `posicao_do_evento(event)` com cache em `evento_posicoes` (vale enquanto o
      endereço não muda; "não achou" reconsultado depois de 24 h)
- [x] T032 [US4] `app/rh/ponto_ops.py`: `eventos_do_dia(user, dia)` (critério do R-7), batida com `event_id`
      (escala, cancelado, dia do evento, janela de horário, local do evento, `evento_titulo`), pedido e decisão
      com evento conferindo a escala
- [x] T033 [US4] `app/rh/rh_leitura.py`: `eventos` em `hoje` (com `local_conferivel` e `batidas`), "batida a
      rever" por evento cancelado ou pessoa fora da escala; sugestão de ficha (`fichas_sugeridas`) em
      `pessoa(id)`
- [x] T034 [US4] `app/api/rh_write.py`: `talent_id` no `PATCH /api/rh/pessoas/<id>` (inexistente; já ligada a
      outra pessoa)
- [x] T035 [US4] `components/Ponto/BaterPontoCard.tsx`: bloco do evento do dia e as recusas próprias
      (`evento_sem_local`, `fora_do_horario_do_evento`, `nao_escalado`); `PedirAjusteModal` com evento;
      `RhPessoaPage`: ligar a ficha de artista pelo `Combobox` com miniatura

**Checkpoint**: cenários 17 a 23 em OK.

---

## Phase 7: História 5 — Controle de férias por pessoa (P2)

**Objetivo**: o RH define a regra, lança períodos, desconta falta e ajusta saldo; a pessoa vê o próprio saldo.

**Teste independente**: cenários 24 a 29 do verify.

- [x] T036 [US5] `app/rh/ferias_ops.py`: `resumo(user, hoje)` (direito, tirados, descontados, ajustes, saldo,
      próximo direito), `lancar_periodo` (sobreposição, `passa_do_saldo` com `confirmar`), `descontar_falta`
      (só dia que é falta), `lancar_ajuste`, `remover`; trava a linha do usuário
- [x] T037 [US5] `app/api/rh_read.py` (`GET /api/rh/pessoas/<id>/ferias`) e `app/api/rh_write.py` (POST,
      `DELETE /api/rh/ferias/<id>`; `admitido_em` e `ferias_dias_por_ano` no PATCH da pessoa, com
      `admissao_sugerida` pelo primeiro salário)
- [x] T038 [US5] `components/Ponto/FeriasCard.tsx` em `MeuPontoPage`; `components/Rh/FeriasDaPessoa.tsx` na
      aba Férias de `RhPessoaPage` (período, falta, ajuste, remover com confirmação)

**Checkpoint**: cenários 24 a 29 em OK.

---

## Phase 8: Fecho

- [x] T039 `verify_363.py` 31/31 em OK no `manto_363`, rodado duas vezes seguidas (limpeza provada)
- [x] T040 `cd frontend && npm run typecheck` limpo; `ruff check` nos Python tocados e `ruff format` só nos
      arquivos novos
- [x] T041 Telas abertas no Browser pane: `/ponto` (recusa sem localização, pedir ajuste, avisar ausência,
      férias) em 390×844; `/rh`, `/rh/pessoas/:id` e `/rh/configuracao` em 390 px e no computador; nenhuma
      rolagem lateral; textos pelo Princípio XV
- [x] T042 Docs: `docs/01` (§3 rotas, §4.3 gates, tabelas), `docs/02` (telas), `docs/03` (entrada no topo e
      linha do índice), `docs/04` (seção RH: fluxos e invariantes; portar para `docs/regras-de-negocio/rh.md`
      no merge depois da 359), `docs/00` (§3 e §4), `docs/05` (quita o `rh.view`; abre registrador não
      homologado, prazo de guarda, push só para quem tem Conversas, conferência em aparelho)
- [x] T043 Notas de decisão em `docs/decisoes/` (quatro: ligação pessoa ↔ ficha; bloqueio fora do local com
      ajuste só pelo RH; gate do RH por função; férias em dias corridos lançadas pelo RH), com link na entrada
      do `docs/03`
- [x] T044 `/speckit-converge` sem lacuna (ver "Convergência" abaixo)
- [x] T045 [US4] Convergência: `GET /api/ponto/eventos?dia=` (`app/api/ponto_read.py`,
      `rh_leitura.eventos_para_ajuste`) e o campo "Onde foi a batida" em `PedirAjusteModal`, para o pedido de
      ajuste feito depois (sem sinal no local) vincular o evento, como pede o caso de borda da spec
- [x] T047 [US1] Pedido de 30/11 (FR-016a): `app/rh/ponto_calculo.py` (`saida_de_referencia`, `projetar_hoje`,
      `saida_para_zerar`), `rh_leitura._semana` com `dias`, `hoje_projetado`, `saldo_projetado_min` e
      `saida_para_zerar`; `components/Ponto/ResumoDaSemana.tsx` em `MeuPontoPage`; cenário 8 do verify com o
      exemplo do dono (segunda −10, terça −20, quarta no horário → 17h30)
- [ ] T046 Conferir a permissão de localização num iPhone e num Android, com o sistema instalado
      (`quickstart.md` §5). **É do dono, antes de ligar a equipe**: o Browser pane não entrega posição (dívida
      250 do `docs/05`)

## Convergência (25/11/2026)

Conferência do código contra a spec, o plano e estas tarefas, requisito a requisito (FR-001 a FR-044 e
FR-020a):

- **Lacuna achada e fechada**: o pedido de ajuste só vinculava evento quando nascia de uma batida recusada no
  evento; o pedido feito depois não tinha como escolher o evento. Virou a T045.
- **Fora da ordem**: o verify (T007) foi escrito depois do núcleo, e não antes. Passa duas vezes seguidas e,
  com a distância forçada a zero, falham os cenários do bloqueio.
- **Não conferido nesta esteira**: a T046. O caminho feliz da batida foi provado pelo verify; na tela só foi
  visto o caminho da recusa.
- **Diferenças do plano**: nove tabelas (o plano contava sete); 33 rotas (o plano contava 31); módulos a mais em
  `app/rh/` (`apuracao.py`, `cadastro_ops.py`, `erros.py`, `relogio.py`); `LancarMarcacaoModal`, `FichaDeArtista`,
  `AusenciaItem` e `PontoNoInicio` além dos componentes listados. Os documentos foram corrigidos.
- **Sem pendência de código** para as cinco histórias.

## Dependências

- Phase 2 bloqueia todas as histórias. T007 (verify) vem antes de T009.
- US1 → US2 (o RH decide pedidos sobre marcações da US1). US3, US4 e US5 dependem só de US1 e US2.
- T009 (cálculo) já contempla ausência, evento e férias como entradas; as fases 5 a 7 só passam a alimentá-lo.
- Não publicado nesta esteira: merge na `main` e deploy só quando o dono pedir, à noite. A conferência da
  permissão de localização num iPhone e num Android (quickstart §5) é do dono, antes de ligar a equipe.

## Paralelo

- T005 e T006 entre si. T015 com T009 a T014 (frontend × backend). T023 com T018 a T022.

## Estratégia

MVP = Phases 1 a 4 (ponto na sede e RH). As Phases 5, 6 e 7 entram na mesma branch, cada uma fechando os
próprios cenários do verify, e a publicação é uma só.
