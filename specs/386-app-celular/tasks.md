# Tasks: 386 — A Manto vira aplicativo de celular

**Input**: artefatos em `/specs/386-app-celular/`

**Pré-requisitos**: plan.md, spec.md (histórias e seção "Verificação"), research.md (D1 a D21 e "Revisão do
plano"), data-model.md, contracts/api.md, quickstart.md, mac.md

**Verificação (obrigatória, Princípio VIII)**: `specs/386-app-celular/verify_386.py` contra o espelho
`manto_386` (`.local-db-url` da worktree já aponta para ele), com `FLASK_ENV=development` e
`MANTO_SEM_THREADS=1`. Nasce na fase Foundational, falhando pelos motivos certos. Os cenários das Entregas
2 e 3 são escritos na abertura da fase de cada uma, também antes do núcleo.

**Organização**: por história da spec. Quatro entregas (plan.md): Entrega 1 = Histórias 1 a 3; Entrega 2 =
Histórias 4 e 5; Entrega 3 = Histórias 6 a 8; Entrega 4 = História 9.

## Formato: `[ID] [P?] [Story] Descrição`

- **[P]**: pode rodar em paralelo (arquivos diferentes, sem dependência)
- **[Story]**: história a que a tarefa pertence (US1 a US9)
- **[MAC]**: tarefa da sessão do Mac (`mobile/**`), executada pelo `mac.md`. Está aqui só para rastreio:
  esta sessão **não** a executa nem toca em `mobile/`
- **[DONO]**: depende de um ato do dono (lista em `pendencias-do-dono.md`)

## Caminhos

- Backend: `app/models.py` · `app/app_celular/*.py` · `app/api/app_celular_write.py` ·
  `app/api/conta_exclusao_write.py` (+ import em `app/api/__init__.py`) · `app/push/*.py` ·
  `migrations/versions/f386a1b2c3d4_app_celular.py`
- Frontend: `frontend/packages/nativo/src/` (pacote novo, só fonte, como `@manto/money`) ·
  `frontend/apps/{internal,portal}/src/`
- Casca: `mobile/` (sessão do Mac)
- Verificação: `specs/386-app-celular/verify_386.py`

---

## Phase 1: Setup

- [X] T001 Espelho `manto_386` restaurado de `backups/manto_2026-12-12_0200.dump` (`alembic_version =
      f383a1b2c3d4`) e `.local-db-url` da worktree apontando para ele
- [X] T002 `app/app_celular/__init__.py` e `app/app_celular/constantes.py`: prazos (`ENTRADA_DIRETA_DIAS`,
      `SENHA_RECENTE_MIN`, `SESSAO_DESTRAVADA_HORAS`, `INTERVALO_DO_ULTIMO_USO_MIN`,
      `PRAZO_DA_EXCLUSAO_DIAS`), `PLATAFORMAS`, motivos de revogação, chaves de sessão e textos de erro
      (data-model, seção "Constantes"; textos pelo Princípio XV)
- [X] T003 [P] `.gitignore`, `scripts/hooks/checar_segredos.py` (`NOMES_PROIBIDOS`) e `.claude/settings.json`
      (`deny` de leitura): chaves, keystores, `.p8`, `google-services.json`, `GoogleService-Info.plist`,
      `.apk`/`.aab`/`.ipa` e pastas de build de `mobile/` (research D17)
- [X] T004 [P] `render.yaml`: `mobile/**` em `buildFilter.ignoredPaths` do `manto-backend`; tirar o host
      `beta` da lista de origens do CORS. Não toca no `startCommand`
- [X] T005 Merge da branch `385-barra-inferior-celular` na `386-app-celular` (antes da T018, a primeira
      tarefa que mexe nas molduras `AppShell.tsx` e `PortalShell.tsx`). Se a 385 já estiver na `main`, vira
      merge da `main`. Conferir que não traz migration

---

## Phase 2: Foundational (bloqueia as histórias)

**⚠️ CRITICAL**: nenhuma história começa antes desta fase terminar.

- [X] T006 `app/models.py`: `AppAparelho`, `PedidoDeExclusao` e `Talent.acesso_bloqueado_em`, conforme
      `data-model.md` (docstring com o porquê; `CHECK` de dono único; índices parciais declarados)
- [X] T007 Migration manual `migrations/versions/f386a1b2c3d4_app_celular.py` (`down_revision =
      "f383a1b2c3d4"`, conferido por `flask db heads`; `upgrade` e `downgrade` completos); aplicar no
      `manto_386` e conferir tabelas, índices parciais e `alembic_version` por conexão separada
- [X] T008 `specs/386-app-celular/verify_386.py`: esqueleto (molde do `verify_383.py`: `_no_banco`,
      `cenario`, usuário e artista descartáveis com prefixo `__v386_`, login só pela API, limpeza no
      `finally`) e os cenários da Entrega 1 (1 a 8 e 22 a 28 da spec), **falhando** pelo motivo certo. O
      limite de tentativas fica desligado e é ligado só no cenário 8
- [X] T009 `app/app_celular/aparelho_ops.py`, primitivas puras: `resumo_do_segredo`, `validar_aparelho`,
      `registrar` (revoga a linha ativa da instalação e cria outra; trata `IntegrityError` de login
      simultâneo), `revogar`, `revogar_todos(dono, menos=None, motivo=...)`, `situacao`, exceção
      `AparelhoInvalido`
- [X] T010 `app/app_celular/sessao.py`: `prender`, `soltar`, `carimbar_senha`, `senha_recente`,
      `aparelho_da_sessao` e `conferir_requisicao` (o `before_request`: lê o dono direto do cookie; uma
      consulta; reprovada = `logout_user()` + `session.clear()`; erro de banco = `rollback` e 503 sem
      tocar no cookie; `ultimo_uso_em` por `UPDATE` condicional em transação própria); registrar em
      `app/__init__.py` **antes** de `_revendedor_guard`
- [X] T011 Bloqueio do artista: `current_talent()` e o login em `app/api/portal_auth.py` recusam artista
      com `acesso_bloqueado_em`; `/portal/photo` em `app/talent_portal/routes.py` passa a usar
      `current_talent()`

**Checkpoint**: modelo migrado no `manto_386`, primitivas prontas, verify falhando pelos motivos certos.

---

## Phase 3: História 1 — Abrir o app e escolher Sistema ou Portal (P1) 🎯 MVP

**Objetivo**: o app abre na escolha, entra no lado escolhido, lembra o lado e "Sair" volta para a escolha.
No servidor: o celular nasce no login e a sessão fica presa a ele.

**Verificação da história**: cenários 23 e 28 do `verify_386.py`, e a parte "sair sem sessão responde 204"
do 22, em PASS; telas com o dublê em 390×844; no aparelho, passos 1 a 4 do `quickstart.md` (Mac).

- [X] T012 [US1] `app/api/auth.py`: o login aceita `aparelho` (opcional), carimba `senha_em`, prende a
      sessão e devolve `app`; o logout revoga o aparelho da sessão e limpa a sessão inteira
- [X] T013 [US1] `app/api/portal_auth.py`: o mesmo no login e no logout do Portal
- [X] T014 [US1] `app/api/app_celular_write.py` (comentário `RBAC:` no topo; exige corpo JSON):
      `GET /api/app/aparelhos/atual` e `POST /api/app/sair`; import em `app/api/__init__.py`
- [X] T015 [US1] `verify_386.py`: cenários 23 e 28 e o "sair sem sessão" em PASS, conferidos por conexão
      separada
- [X] T016 [US1] Pacote `frontend/packages/nativo` (`@manto/nativo`): `package.json` (só fonte, com os
      pacotes JS do Capacitor 9: `core`, `app`, `preferences`, `browser`, `network`, `filesystem`, `share`,
      `clipboard`, `push-notifications`, e `@capgo/capacitor-native-biometric`), `src/index.ts`,
      `src/ambiente.ts` (`noApp`, `versaoDaCasca`, `temPlugin`), `src/preferencias.ts` (as chaves de
      `contracts/api.md` §4), `src/casca.ts` (`voltarParaACasca`), `src/duble.ts` (dublê de navegador, só
      em desenvolvimento, ligado por `localStorage["manto.dubla_app"]`); dependência nas SPAs internal e
      portal. Conferir que `npm install` roda em Node 20 (nenhum pacote com `engines` acima)
- [X] T017 [US1] `frontend/packages/nativo/src/aparelho.ts`: `dadosDoAparelho`, `aposLogin(lado)` (lembra
      o lado) e `sairDoApp` (`POST /api/app/sair`, limpa o cofre e as preferências, volta para a casca)
- [X] T018 [US1] SPA interna: `lib/useAuth.ts` (`useLogin` manda `aparelho` no app; `useLogout` usa
      `sairDoApp` no app; `useCurrentUser` só trata 401 como deslogado), `pages/LoginPage.tsx` ("Voltar
      para a escolha" no app)
- [X] T019 [US1] SPA do Portal: `lib/portalAuth.ts`, `pages/PortalLoginPage.tsx` e
      `components/PortalShell.tsx`, com o mesmo comportamento
- [X] T020 [US1] Telas conferidas no Browser pane em 390×844 com o dublê: login com `aparelho`, lado
      lembrado, "Sair" volta para a escolha (no dublê, uma página de escolha de mentira)
- [X] T021 [US1] [MAC] Protótipo de risco (`mac.md`, Passo 1, provas 1 a 12) e devolução em
      `specs/386-app-celular/prototipo.md`
- [X] T022 [US1] Responder ao protótipo em `prototipo.md` ("Resposta do Windows") e ajustar
      `contracts/api.md` §4 e `research.md` se uma prova falhar
      - Como ficou: duas respostas, ao Passo 1 (14/12, `27138637`) e ao Passo 2 (15/12). Mudaram por
        causa das provas: cofre em `BIOMETRY_CURRENT_SET`, plugin local `MantoCookies`, "Sair" sem rede
        (`manto.sair_pendente`), leitura de `Preferences` com prazo e repetição, `SystemBars.setStyle`
        por tema, biometria 9.0.1 no `frontend/`.
- [X] T023 [US1] [MAC] Casca de verdade em `mobile/`: tela de escolha, lado lembrado, `location.replace`,
      "Sem conexão", `offline.html` em HTML puro, `allowNavigation` com o host puro, `appendUserAgent`

**Checkpoint**: sessão presa ao aparelho provada no verify; telas de login e sair funcionando com o dublê.

---

## Phase 4: História 2 — Entrar direto pelo rosto ou pela digital (P1)

**Objetivo**: depois do login com senha, a pessoa liga a entrada direta; nas próximas aberturas o cofre do
celular pede o rosto ou a digital e o app troca o segredo por sessão.

**Verificação da história**: cenários 1 a 8, 22 e 24 a 27 em PASS; telas de destravar e de oferta com o
dublê; no aparelho, passos 5 a 9c (Mac).

- [X] T024 [US2] `app/app_celular/aparelho_ops.py`: `ligar_entrada_direta`, `desligar_entrada_direta` e
      `trocar(segredo, novo)` (o `UPDATE` condicional, a troca repetida e a cópia, conforme a tabela do
      `data-model.md`; conferência do dono; sem relógio)
- [X] T025 [US2] `app/api/app_celular_write.py`: `POST` e `DELETE /api/app/aparelhos/atual/entrada-direta`
      (senha recente, 403) e `POST /api/app/entrar` (`@limiter.limit("60 per minute")`, 401 único,
      `session.clear()` antes de abrir, `marca_para_recolher_cookie_orfao()`)
- [X] T026 [US2] `app/app_celular/sessao.py`: teto de 12 horas sem conferência quando a entrada direta
      está ligada (`app_em`)
- [X] T027 [US2] Revogação por senha e por desativação: `app/admin/user_ops.py` (`reset_password`,
      `grant_access`, e `update_user_identity` quando `is_active` passa a falso),
      `app/auth/routes.py` (troca da própria senha nas telas antigas: todos menos o da sessão),
      `app/talent_portal/portal_account_ops.py` (`change_password` exige `senha_atual` quando não é o
      primeiro acesso e revoga todos menos o da sessão; `reset_password_with_token` e
      `start_first_access` revogam todos) e `app/api/portal_auth.py` (repassa `senha_atual`, erro no
      campo)
- [X] T028 [US2] `verify_386.py`: cenários 1 a 8, 22 e 24 a 27 em PASS
- [X] T029 [US2] `frontend/packages/nativo/src/cofre.ts` (o par `{ a, n }` no cofre preso à biometria;
      dublê em `localStorage`) e `src/entrada.ts` (`prepararAbertura`, `destravar`, `ligarEntradaDireta`;
      429, 5xx e erro de rede = tentar de novo, só o 401 apaga o segredo)
      **Como ficou**: não existe `cofre.ts`. O cofre guarda uma chave fixa e os segredos saem dela por
      HMAC com dois sais (`manto.sais`), para o Android pedir o rosto ou a digital uma vez só por
      abertura (research D5). Arquivos: `ponte.ts`, `ponte-real.ts`, `segredos.ts`, `entrada.ts`
- [X] T030 [US2] `frontend/packages/nativo/src/TelaDestravar.tsx` e `OfertaDaEntradaDireta.tsx`
      (carregando, erro, "Tentar novamente", "Entrar com a senha"; `useReducedMotion`; texto neutro, que
      serve à equipe e ao artista)
- [X] T031 [US2] `frontend/apps/internal/src/main.tsx` e `frontend/apps/portal/src/main.tsx`:
      `prepararAbertura()` antes de desenhar as rotas; oferta depois do login; nova conferência ao voltar
      do segundo plano depois de 5 minutos
- [X] T032 [US2] `frontend/apps/portal/src/pages/PortalChangePasswordPage.tsx`: campo "Senha atual" quando
      a troca não é a do primeiro acesso, com o erro apontado no campo
      **Como ficou**: a mesma página serve o primeiro acesso (sem a senha atual, pelo `OnboardingGate`) e
      a troca por escolha própria (`voluntaria`, rota nova `/conta/senha`).
- [X] T033 [US2] Ligar e desligar depois: item no menu do usuário em
      `frontend/apps/internal/src/components/AppShell.tsx` e página nova
      `frontend/apps/portal/src/pages/PortalContaPage.tsx` (`/conta`, com "Entrada pelo rosto ou digital" e
      "Sair"; cresce na Entrega 3)
      **Como ficou**: `InterruptorDaEntradaDireta` em `@manto/nativo` (não desenha nada fora do aplicativo
      nem sem biometria); `aoMudarEntradaDireta` mantém as cópias em dia; `/conta` se alcança por
      "Minha conta" no Perfil.
- [X] T034 [US2] Telas conferidas no Browser pane em 390×844 com o dublê: oferta, destravar, erro de rede,
      recusa, troca de senha do artista
      **Não coberto pelo dublê**: troca de lado quando a conta é do outro lado e volta do segundo plano
      depois de 5 minutos (ficam para o aparelho real, protótipo do Mac).
- [ ] T035 [US2] [MAC] Plugin de biometria em `mobile/`, `NSFaceIDUsageDescription` e `USE_BIOMETRIC`;
      prova 7 fechada (um pedido só por abertura, nas duas plataformas; o cofre só é gravado ao ligar,
      research D5 "Chave fixa no cofre")

**Checkpoint**: entrada direta completa no servidor e nas telas; o que depende do aparelho está no Mac.

---

## Phase 5: História 3 — O app se comporta como aplicativo (P1)

**Objetivo**: nada do sistema quebra dentro do WebView: links, arquivos, câmera, voltar, sem conexão,
bordas e textos.

**Verificação da história**: `npm run typecheck`; telas no Browser pane com o dublê; no aparelho, passos 10
a 22 (Mac).

- [X] T036 [P] [US3] `frontend/packages/nativo/src/links.ts`: `abrirFora` e um ponto único
      (`ligarLinksDoApp`) que, dentro do app, trata `target="_blank"` e `window.open`: endereço do
      sistema abre na mesma janela; a vitrine (`/catalogo`) e todo host de fora abrem fora
- [X] T037 [P] [US3] `frontend/packages/nativo/src/arquivos.ts` (`baixarOuCompartilhar`) e troca das
      cópias de download: `lib/educamanto.ts`, `lib/financeiro.ts` (2), `lib/orcamento.ts`,
      `pages/PagamentosPage.tsx`, `pages/Acervo3DPage.tsx`, `pages/Fila3DPage.tsx` e
      `frontend/packages/ui/src/components/visualizador-de-arquivo.tsx`
- [X] T038 [P] [US3] Copiar: os sete usos diretos de `navigator.clipboard` passam por
      `frontend/apps/internal/src/lib/clipboard.ts`, e ele e
      `frontend/packages/ui/src/components/copy-button.tsx` usam o plugin quando o WebView recusa
- [X] T039 [P] [US3] `frontend/packages/nativo/src/camera.ts` (`ligarEscolhaDeCamera`, só Android),
      `src/voltar.ts` (`ligarVoltarDoAndroid`) e `src/frente.ts` (ao voltar para a frente, avisa o
      TanStack Query para atualizar as listas, FR-024), ligados nos dois `main.tsx`
- [X] T040 [US3] Sem conexão: tela "Sem conexão" com "Tentar novamente" em
      `frontend/apps/internal/src/components/RequireAuth.tsx` e
      `frontend/apps/portal/src/components/RequireTalentAuth.tsx`; erro de rede e 502 em `/me` não levam
      ao login
- [X] T041 [P] [US3] Imprimir ficha de figurino some no app, com a dica de usar o computador:
      `components/EventDetail/FigurinoSection.tsx` e `pages/FigurinoListPage.tsx`
- [X] T042 [P] [US3] Textos que falam de navegador, aba ou "Tela de Início" ganham a versão do app
      (`AvisosNoCelular.tsx`, `LembretesDoPonto.tsx`, `GravadorDeAudio.tsx`, `Ponto/RecusaDaBatida.tsx`,
      `lib/geolocalizacao.ts`, `lib/revisao.ts`, `lib/navigation.tsx`), e
      `frontend/packages/ui/src/lib/app-instalado.ts` passa a incluir o app
- [X] T043 [P] [US3] Área segura nos componentes que a 385 não cobriu: `dialog.tsx`,
      `visualizador-de-arquivo.tsx`, `Modal.tsx` e `ConversasPage.tsx`; campos sem zoom ao tocar e teclado
      que não cobre o campo da conversa (FR-023, com o `use-teclado-aberto.ts` da 385)
- [X] T044 [P] [US3] `frontend/apps/public/src/lib/pixel.ts`: não carrega script de terceiros quando o
      navegador se identifica como o app
- [X] T045 [US3] Telas conferidas no Browser pane em 390×844 com o dublê, e as mesmas telas sem o dublê
      (nada muda no navegador)
      - Como ficou (T036 a T045): um ponto único (`ligarApp()`, chamado nos dois `main.tsx`) liga
        links, voltar do Android, barras do sistema, copiar e arquivos. Os links são classificados
        pelo destino (`destinoDoLink`: tela, arquivo, fora, outro); `a[download]` e arquivo com
        `_blank` são entregues por `baixarOuCompartilhar`, por isso `Acervo3DPage` e `Fila3DPage`
        não precisaram de troca. Copiar e entregar arquivo moram num registro do `@manto/ui`
        (`lib/aparelho.ts`), que o `@manto/nativo` preenche; `lib/clipboard.ts` não foi criado. A
        escolha de câmera virou o componente `EscolhaDeCamera`, dentro do `PortaoDoApp`. Abrir fora
        usa `@capacitor/app-launcher`, depois `@capacitor/browser`. A T040 do Portal já existia
        (`ErroDeCarregamento`).
      - Conferido em tela (15/12, 390×844, dublê Android e navegador comum): dica de impressão no
        evento e em Figurinos, copiar, visualizador de arquivo, links para fora, textos do app,
        Portal, e "Sair" sem servidor até a tela "Sem conexão" e o "Tentar novamente" (aparelho
        revogado no banco). **Não conferido aqui**: Conversas com o teclado aberto (o WhatsApp não
        está ligado no espelho) e o bloco de lembretes do Ponto (o usuário de teste não tem
        jornada); ficam no roteiro de aparelho.
- [ ] T046 [US3] [MAC] Permissões no manifesto do Android e no `Info.plist`; APK de teste; roteiro de
      aparelho, passos 1 a 22, em Android

**Checkpoint**: Entrega 1 pronta nesta máquina; falta o que é do aparelho.

---

## Phase 6: Fechamento da Entrega 1

- [X] T047 `cd frontend && npm run typecheck` limpo; `ruff check` nos arquivos tocados; `ruff format` só nos
      novos; `verify_386.py` com todos os cenários da Entrega 1 em PASS
- [X] T048 Texto novo revisado pelo Princípio XV na tela aberta (Sistema operacional, Portal cordial, telas
      comuns curtas e neutras)
- [X] T049 Docs por fonte única: `docs/01` (tabelas, endpoints, §4.3 com os gates), `docs/02` (telas),
      `docs/03` (entrada no topo), `docs/05` (dívidas: e-mail do artista sem senha, sessão de navegador que
      sobrevive à troca de senha, CSP, limpeza de linhas revogadas, Restore Credentials com data, itens do
      roteiro de aparelho ainda não feitos), `docs/regras-de-negocio/app-celular.md` (nota nova do domínio)
- [X] T050 Notas de decisão 1, 2, 4 e 5 em `docs/decisoes/` (modelo `docs/templates/decisao.md`), com linha
      no `docs/decisoes/README.md` e link na entrada do `docs/03`
- [X] T051 Emenda 3.4.0 em `.specify/memory/constitution.md` (research D21) e ajuste do `CLAUDE.md` e do
      `DEVELOPMENT.md` (seção "Publicar o app")
- [X] T052 `/speckit-converge` e memória `app-celular-386.md` atualizada

---

## Phase 7: História 4 — A equipe recebe no app os avisos do navegador (P2) — Entrega 2

**Objetivo**: os avisos de conversa e de ponto chegam pelo app, no mesmo público de hoje.

**Verificação da história**: cenários 9 a 12 em PASS; no aparelho, passos 23 a 27 (Mac, com o projeto de
avisos criado pelo dono).

- [X] T053 [US4] `verify_386.py`: cenários 9 a 12, falhando, com o remetente trocado por um de mentira
- [X] T054 [US4] `app/config.py` (`FCM_CREDENCIAIS_ARQUIVO`; `_suppress_push` documentado para os dois
      canais), aviso de boot em `app/__init__.py`, `render.yaml` (`sync: false`) e linha no `docs/05`
- [X] T055 [US4] `app/push/fcm.py`: token da conta de serviço, `enviar`, `AparelhoSumiu`, `NaoEntregue`
      (mensagem conforme `contracts/api.md` §2)
- [X] T056 [US4] `app/push/push_ops.py`: `_entregar` pelos dois canais, regra do aviso em dobro, `parado()`;
      `app/rh/lembrete_ops.py`: `_candidatos` enxerga os dois canais
- [X] T057 [US4] `app/api/app_celular_write.py`: `PUT /api/app/aparelhos/atual/avisos`
- [X] T058 [US4] `frontend/packages/nativo/src/avisos.ts` (`ligarAvisos`, `aoTocarNoAviso`) e ramo nativo
      em `frontend/apps/internal/src/lib/avisos.ts`; textos de `AvisosNoCelular.tsx` e
      `LembretesDoPonto.tsx`
- [X] T059 [US4] Cenários 9 a 12 em PASS; telas conferidas com o dublê
- [ ] T060 [US4] [DONO] Projeto de avisos criado e credencial entregue (pendências, item do Firebase)
- [ ] T061 [US4] [MAC] Plugin de avisos em `mobile/`, `google-services.json` fora do git, canal e ícone no
      Android

---

## Phase 8: História 5 — O artista recebe aviso de convite, alteração e remoção (P2) — Entrega 2

**Objetivo**: o artista com o app recebe os três avisos, com texto neutro.

**Verificação da história**: cenários 13 e 14 em PASS; no aparelho, os passos da História 5 (Mac).

- [X] T062 [US5] `verify_386.py`: cenários 13 e 14, falhando (assumir `EventRole` que já existe com
      `talent_id IS NULL`; nunca semear personagem inventado)
- [X] T063 [US5] `app/push/constantes.py` (`PUBLICO_PORTAL`, tags) e `app/push/aviso_artista.py` (os
      quatro textos); `push_ops.despachar_para_artistas`
- [X] T064 [US5] `app/email_service.py`: `send_invite_email`, `send_invite_reminder_email`,
      `send_event_changed_email` e `send_removal_email` chamam o aviso, mesmo com o e-mail suprimido
- [X] T065 [US5] Portal: ligar e desligar avisos em `frontend/apps/portal/src/pages/PortalContaPage.tsx`
      e o toque no aviso levando à rota certa (`aoTocarNoAviso`)
- [X] T066 [US5] Cenários 13 e 14 em PASS; fechamento da Entrega 2 (portões, docs, nota de decisão 3)

---

## Phase 9: História 6 — Excluir a conta dentro do app (P2) — Entrega 3

**Objetivo**: o artista pede a exclusão com a senha e perde o acesso na hora; a equipe pede; o Superadmin
conclui ou recusa.

**Verificação da história**: cenários 15 a 20 em PASS; telas conferidas.

- [ ] T067 [US6] [DONO] Regra do que se apaga e do que se guarda confirmada (decisões b e c)
- [X] T068 [US6] `verify_386.py`: cenários 15 a 20, falhando
- [X] T069 [US6] `app/app_celular/exclusao_ops.py` e `app/api/conta_exclusao_write.py` (os sete endpoints
      do `contracts/api.md` §3; Superadmin real; pedido da página nunca bloqueia nem se liga sozinho a
      ficha); import em `app/api/__init__.py`
- [X] T070 [US6] Telas: "Excluir minha conta" em `PortalContaPage.tsx`; pedido de exclusão no menu do
      usuário do Sistema; lista de pedidos do Superadmin em
      `frontend/apps/internal/src/pages/PedidosDeExclusaoPage.tsx` (rota, navegação, RBAC)
- [X] T071 [US6] Cenários 15 a 20 em PASS; telas conferidas

---

## Phase 10: História 7 — Privacidade e permissões como as lojas pedem (P2) — Entrega 3

- [ ] T072 [US7] [DONO] Texto da política aprovado
- [X] T073 [US7] `frontend/apps/portal/src/pages/PrivacidadePage.tsx` e `ExcluirContaPage.tsx` (rotas sem
      login, 320 a 430 px); links na escolha (Mac), no menu do Sistema, no `/conta` do Portal e no
      cadastro público
- [X] T074 [US7] "Fale com a Manto" com "Denunciar um conteúdo ou uma pessoa" (FR-050 e FR-056) no menu do
      Sistema e no `/conta` do Portal
- [X] T075 [US7] [MAC] Textos de permissão no `Info.plist` e no manifesto; `PrivacyInfo.xcprivacy`

---

## Phase 11: História 8 — O revisor da loja entra sem ver dado de verdade (P2) — Entrega 3

- [ ] T076 [US8] [DONO] Decisão d: ambiente de demonstração separado ou conta restrita
- [ ] T077 [US8] Desenho e construção conforme a decisão (research D15); cenário 21 do verify em PASS
- [ ] T078 [US8] Fechamento da Entrega 3 (portões, docs, nota de decisão 6, `checklists/lojas.md` revisto)

---

## Phase 12: História 9 — O app chega ao iPhone e às duas lojas (P3) — Entrega 4

- [ ] T079 [US9] [DONO] D-U-N-S, contas de desenvolvedor, chaves da Apple, celulares de teste
- [ ] T080 [US9] [MAC] `mobile/ios`, FCM no `AppDelegate`, faixas de teste, envio às lojas
      (`quickstart.md`, parte C; `checklists/lojas.md`)
- [ ] T081 [US9] Roteiro de aparelho completo em iPhone e Android; o que não for feito vira dívida no
      `docs/05`

---

## Dependências e ordem

- Setup → Foundational → US1 → US2 → US3 → fechamento da Entrega 1 → US4 → US5 → US6 → US7 → US8 → US9
- T005 (merge da 385) antes da T018; T016 antes de qualquer tarefa de `@manto/nativo`
- US2 depende de US1 (a linha do aparelho nasce no login); US3 só depende da T016
- As tarefas [MAC] correm em paralelo desde a T006 e dependem de a branch estar no GitHub
- Dentro da história: `_ops` antes do endpoint; endpoint antes da tela; verify em PASS ao fim

## Paralelismo

- Phase 1: T003 e T004
- Phase 5: T036 a T039 e T041 a T044 tocam arquivos diferentes
- O Mac inteiro é paralelo a esta sessão

## Estratégia

- **MVP**: Setup + Foundational + História 1 (sessão presa ao aparelho e a escolha)
- **Incremental**: cada entrega fecha com verify, tela, docs e nota de decisão; nada vai à `main` sem o
  dono pedir
- Commit por tarefa ou grupo lógico (`feat(386):`), sempre por caminho

---

## Phase 13: Convergence

Converge da Entrega 1 (15/12): fases 1 a 6 contra a spec, o plano e a constituição. As Entregas 2 a 4
não entraram na conta; T035 e T046 seguem com o Mac.

- [X] T082 CRITICAL: linha das rotas do aparelho na tabela de gates do `docs/01_SISTEMA_E_BANCO.md` §4.3
      (hoje só há o parágrafo abaixo da tabela) per Constitution XIII (partial)
- [ ] T083 [DONO] Cadastro de artista no app: `/cadastro` está em `DA_VITRINE`
      (`frontend/packages/nativo/src/links.ts`) e abre fora do app, e a spec pede dentro. Nenhuma tela do
      app leva ao cadastro hoje. Decidir: o app não oferece cadastro (a spec ganha o esclarecimento e a
      nota ao revisor), ou a página abre dentro do app depois de provada sem script de terceiros
      per FR-006 (contradicts)
- [ ] T084 [MAC] Casca sem rede: no Android a `offline.html` reabre o início do lado, não a tela em que a
      pessoa estava; no iPhone, 502 ao carregar a página mostra o erro do servidor (dívida 300, a e c)
      per US3/AC1 e FR-016 (partial)

## Phase 14: Convergence

Converge da Entrega 2 (16/12): fases 7 e 8 contra a spec, o plano e a constituição. T060 segue com o dono e
T061 com o Mac.

- [X] T085 Oferta dos avisos depois do login, que explica para que servem e só então pede a permissão: `avisos_para`
      no `GET /api/app/aparelhos/atual` (`push_ops.avisos_para`), `OfertaDosAvisos` e `OfertasDepoisDoLogin` em
      `frontend/packages/nativo`, nos dois shells; cenário 15 do `verify_386.py` per FR-027 e US4/AC1 (missing)
