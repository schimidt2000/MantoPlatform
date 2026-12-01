# Plano de implementação: 363 — ponto pelo celular, ausência e férias

**Branch**: `363-ponto-digital` | **Data**: 2026-11-25 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/363-ponto-digital/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3+) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

A equipe passa a bater o ponto pelo celular, e o RH deixa de ser uma tela vazia. A pessoa bate entrada, almoço
(opcional) e saída; o servidor carimba a hora, calcula a distância até a sede e **recusa** a batida fora do raio,
sem localização ou com localização imprecisa. Quem foi barrado pede ajuste, e só o RH decide. A pessoa avisa
ausência e anexa atestado, que só ela e o RH abrem. Quem está na escala de um evento do dia bate a saída no local
do evento: o dia conta como cumprido e as horas a mais ficam à parte, fora do saldo. O RH controla as férias por
pessoa (direito por ano completo, períodos tirados, faltas descontadas, ajustes).

Abordagem: domínio novo `app/rh/` com núcleo puro, onde o **cálculo do dia é uma função sem banco** (jornada,
marcações, ausências, férias → previsto, feito, saldo, pendências), sempre recalculada e nunca gravada. A decisão
"dentro ou fora do local" é do servidor (haversine), e a posição da sede não vai ao navegador. A ligação
pessoa ↔ ficha de artista é uma coluna única em `users`. A coordenada do evento fica numa tabela à parte, com
cache da consulta ao mapa. Tudo aditivo, numa migration. A feature nasce inerte: ninguém bate ponto antes de o RH
definir a sede e cadastrar a jornada da pessoa. Decisões em [research.md](./research.md), tabelas e regras de
cálculo em [data-model.md](./data-model.md), rotas em [contracts/api.md](./contracts/api.md).

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite)
no frontend

**Dependências principais**: Flask, SQLAlchemy, Alembic (migrations à mão); React, TanStack
Query, Tailwind CSS, shadcn/ui (`@manto/ui`), Framer Motion, `@manto/api-client`
(`apiFetch`/`assetUrl`). **Nenhuma dependência nova**: a distância é haversine em Python puro; a posição vem de
`navigator.geolocation`; o geocode usa o cliente `googlemaps` que `app/maps.py` já usa. Não entra biblioteca de
mapa no frontend.

**Armazenamento**: PostgreSQL — nove tabelas novas, quatro colunas em `users`, quatro em `site_settings`.
Atestados no disco persistente do `manto-backend`, pasta `atestados/` (`app/storage.py`).

**Verificação**: `specs/363-ponto-digital/verify_363.py` contra `manto_local` (31 cenários, 12 de recusa), com o
geocode substituído por resposta fixa; `cd frontend && npm run typecheck`; telas abertas no Browser pane em
390×844 e no computador; permissão de localização conferida num celular de verdade antes de publicar.

**Plataforma-alvo**: web — app interno, usado **no celular** para bater o ponto (instalado na tela de início) e
no celular ou no computador pelo RH.

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: a batida responde em até 2 s com a posição já lida (uma escrita e, no evento, no máximo
uma consulta ao mapa por evento, com cache). `GET /api/ponto/meu` calcula um mês de uma pessoa em memória;
`GET /api/rh/pendencias` calcula 60 dias de até ~15 pessoas. Sem `N+1`: marcações, ausências e férias do período
vêm em uma consulta por tabela.

**Restrições**: 390 px sem rolagem lateral e alvos de toque ≥ 44 px (preferência do dono para toda tela nova);
hora sempre do servidor, em São Paulo (`now_sp()`), nunca do aparelho e nunca `date.today()`; ISO da API não é
instante UTC (`lib/horaLocal.ts`); localização lida só dentro do clique; a posição da sede não sai do servidor;
atestado devolve 404 a quem não é o dono nem o RH; campo novo de `/api/auth/me` é opcional no React; nenhuma rota
fora de `/api` (nada a pôr em `BACKEND_PREFIXES`).

**Escala/escopo**: 9 tabelas, 8 colunas, 33 endpoints (10 da pessoa, 23 do RH), 4 páginas novas (`/ponto`,
`/rh`, `/rh/pessoas/:id`, `/rh/configuracao`), 1 cartão no Dashboard, 4 `kind` de aviso, 1 atalho no manifest.
Equipe de ~12 pessoas, ~50 marcações por dia.

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | Upload pelo `save_file` e pelas regras do comprovante de gasto; acesso por dono generalizando o despacho de `/uploads` que já existe; avisos por `notificacoes_ops.emitir`; push por `push_ops.despachar`; geocode pelo cliente de `app/maps.py`; `Combobox` de talentos, `FileUpload`, `LinkDeArquivo`, `Modal`; critério de escala igual ao `nao_recusada()` do portal; configuração em `SiteSetting`, sem tabela nova para uma linha. |
| II. Padrões de código | type hints e docstrings; funções ≤ ~30 linhas (o cálculo do dia é quebrado em passos nomeados); constantes de tipo, situação e código de recusa em `app/rh/constantes.py`; TS estrito; `ruff check` nos tocados, `ruff format` só nos arquivos novos. |
| III. Camadas / API First | `app/rh/*_ops.py` puros, sem `flask.request`; `ponto_*`/`rh_*` só gate, chamada e serialização; `ponto_read`, `ponto_write` e `rh_write` importados em `app/api/__init__.py`; nenhuma rota pública nova. |
| IV. Não quebrar o que funciona | Tudo aditivo. `calendar_events` e `event_roles` só são lidas. Pontos compartilhados tocados, cada um conferido: `serialize_user` (duas chaves novas), `_can_read_upload` (despacho por dicionário; o cenário de `expenses` continua passando), `Permissions-Policy`, `navigation.tsx`, `DashboardPage`. `GET /api/rh/dashboard` mantém `can_manage_users`. |
| V. UI/UX com feedback | TanStack Query; o botão de bater mostra "Lendo sua localização…" e fica desabilitado até a resposta; recusa aparece na tela com a distância e os dois caminhos (tentar de novo, pedir ajuste); erro de formulário no campo; `Modal` de confirmação em anular marcação e remover lançamento. |
| VI. Esteira (Nível 1) | Esteira completa; artefatos em `specs/363-ponto-digital/`. |
| VII. Living Spec | Spec reescrita com as decisões do dono de 25/11 antes deste plano. |
| VIII. Verify antes do núcleo | `verify_363.py` na fase Foundational, depois da migration e dos models e antes de qualquer `*_ops`; 12 cenários que devem falhar. |
| IX. Dinheiro BRL | Não se aplica: a feature não tem valor em dinheiro. |
| X. Mobile-first público | Superfície interna, mas tratada como móvel por decisão do dono: 390 px, toque ≥ 44 px, conferida em viewport de celular. |
| XI. Framer Motion | Troca de estado do cartão de batida e entrada das listas, 150–350 ms, com `useReducedMotion`. |
| XII. Combobox / Maps | Ficha de artista pelo `Combobox` com `AvatarThumb`. Nenhum campo de endereço novo (a sede usa o `manto_address` já cadastrado ou a posição lida). A chave do Google não vai ao navegador: geocode só no Flask. Consulta ao mapa guardada por evento. |
| XIII. RBAC declarado | Três grupos: própria pessoa com jornada vigente; Superadmin real; arquivo do atestado (dono ou RH, senão 404). Uma linha por gate em `docs/01` §4.3. Sai o `has_permission("rh.view")`. |
| XIV. Config / efeito externo | Nenhuma variável de ambiente. Raios e sede em `SiteSetting`, com default no banco. Geocode é leitura. Push e aviso seguem as travas que já existem. Feature inerte até o RH configurar. |
| XV. Texto por superfície | Superfície interna, tom operacional. Termos fixos: "Bater entrada", "Sair para o almoço", "Voltar do almoço", "Bater saída", "Você não está no local de trabalho", "Pedir ajuste", "Avisar ausência", "Situação". Códigos de recusa são identificadores; o frontend compara o `codigo`, nunca o texto. |
| Stack | Migration à mão `f363a1b2c3d4`, `down_revision = "f364a1b2c3d4"` (nasceu sobre `f360a1b2c3d4` e foi reencadeada em 30/11, porque a 364 publicou antes; reencadear de novo se 361, 362 ou 365 publicarem antes); sem Jinja novo; sem segredo. |
| Operação e Deploy | Não toca `startCommand`. Migration aditiva (sem ensaio destrutivo). Reinicia o backend: publicar à noite, num deploy só. |

**Resultado**: sem violação. Reavaliado depois da Phase 1: o desenho não introduziu nenhuma.

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/363-ponto-digital/
├── spec.md              # /speckit-specify (reescrita com as decisões do dono)
├── plan.md              # este arquivo
├── research.md          # Phase 0 — 14 decisões
├── data-model.md        # Phase 1 — tabelas, colunas e regras de cálculo
├── quickstart.md        # Phase 1 — como validar
├── contracts/api.md     # Phase 1 — rotas, corpos e recusas
├── checklists/          # /speckit-checklist
├── tasks.md             # /speckit-tasks
└── verify_363.py        # Princípio VIII — escrito antes do núcleo
```

### Código

```text
app/models.py                          # 7 models novos; 4 colunas em User; 4 em SiteSetting
migrations/versions/f363a1b2c3d4_ponto_digital.py

app/rh/__init__.py                     # pacote novo, sem blueprint
app/rh/constantes.py                   # tipos de batida, situações, códigos de recusa, janelas e tolerâncias
app/rh/acesso.py                       # pode_gerir_rh(user), bate_ponto(user)
app/rh/geo.py                          # distancia_m (haversine); posicao_do_evento (cache em evento_posicoes)
app/rh/ponto_calculo.py                # cálculo puro do dia, da semana e das pendências (sem banco)
app/rh/jornada_ops.py                  # vigências; jornada do dia
app/rh/ponto_ops.py                    # bater, recusar e registrar tentativa, pedidos de ajuste, anular, eventos do dia
app/rh/ausencia_ops.py                 # avisar, anexar, cancelar, decidir
app/rh/ferias_ops.py                   # direito, saldo, período, falta descontada, ajuste, remoção
app/rh/rh_leitura.py                   # montagem de "meu ponto", ponto da pessoa, equipe e pendências

app/api/ponto_read.py | ponto_write.py # a pessoa — registrar em app/api/__init__.py
app/api/rh_read.py | rh_write.py       # o RH (rh_read existe; troca o gate) — registrar rh_write
app/api/auth.py                        # serialize_user: bate_ponto, pode_gerir_rh
app/maps.py                            # coordenadas_do_endereco()
app/notificacoes/notificacoes_ops.py   # 4 kinds + notificar_*()
app/__init__.py                        # /uploads: pasta "atestados" conferida por dono; Permissions-Policy geolocation=(self)

frontend/apps/internal/src/lib/ponto.ts            # tipos e hooks da pessoa
frontend/apps/internal/src/lib/rh.ts               # tipos e hooks do RH (existe; cresce)
frontend/apps/internal/src/lib/geolocalizacao.ts   # lerPosicao(): Promise, com os erros traduzidos
frontend/apps/internal/src/pages/MeuPontoPage.tsx
frontend/apps/internal/src/pages/RhDashboardPage.tsx      # deixa de ser "em construção": pendências e equipe
frontend/apps/internal/src/pages/RhPessoaPage.tsx         # abas Jornada · Ponto do mês · Ausências · Férias
frontend/apps/internal/src/pages/RhConfiguracaoPage.tsx   # sede, raios, dias sem expediente
frontend/apps/internal/src/components/Ponto/              # BaterPontoCard, RecusaDaBatida, DiaDoPonto, SemanaCard,
                                                          # PedirAjusteModal, AvisarAusenciaModal, FeriasCard, AvisoDeLocalizacao
frontend/apps/internal/src/components/Rh/                 # PendenciaItem, JornadaForm, EspelhoDoMes, FeriasDaPessoa,
                                                          # DecidirModal, SedeForm
frontend/apps/internal/src/App.tsx                 # 4 rotas
frontend/apps/internal/src/lib/navigation.tsx      # "Meu ponto" (bate_ponto) e "RH" (pode_gerir_rh)
frontend/apps/internal/src/pages/DashboardPage.tsx # cartão "Meu ponto" no topo, só para quem bate ponto
frontend/apps/internal/public/manifest.webmanifest # shortcut "Bater ponto" → /ponto
```

**Decisão de estrutura**: o RH é um domínio de verdade pela primeira vez, então ganha pacote próprio com núcleo
puro, no molde de gastos. O cálculo fica separado da escrita (`ponto_calculo.py` × `ponto_ops.py`) porque a regra
do dia é o que mais vai mudar (o dono ainda vai decidir a regra de férias, e o desconto em folha vem depois) e
precisa ser testável sem HTTP e sem banco. As rotas se dividem por quem chama, não por recurso: `ponto_*` é
sempre "eu", `rh_*` é sempre o Superadmin, o que deixa o gate de cada arquivo com uma regra só. O frontend segue
a mesma divisão: `components/Ponto` é a pessoa, `components/Rh` é o RH.

## Ordem de entrega

Uma branch e uma migration; o código entra em quatro fatias, cada uma verificável sozinha (os cenários do verify
entre parênteses).

1. **Fundação** — migration, models, constantes, `acesso.py`, esqueleto do `verify_363.py` falhando pelos motivos
   certos.
2. **Histórias 1 e 2 — ponto na sede e RH** (cenários 1 a 13, 30) — jornada, sede, batida com bloqueio, almoço,
   tentativa, cálculo do dia, "Meu ponto", pedido de ajuste, pendências, ponto da pessoa, configuração.
3. **História 3 — ausência e atestado** (14 a 16) — aviso, anexo, decisão, abono, pasta conferida por dono.
4. **História 4 — ponto no evento** (17 a 23) — ligação com a ficha, eventos do dia, posição do evento, janela
   de horário, dia cumprido e "em evento".
5. **História 5 — férias** (24 a 29) — regra por pessoa, direito e saldo, período, falta descontada, ajuste.
6. **Fecho** — portões, telas no Browser pane e num celular, docs, notas de decisão.

A fatia 2 já é útil sozinha. As fatias 3, 4 e 5 não dependem umas das outras.

## Riscos de implementação

- **Permissão de localização no iPhone com o sistema instalado**: o Browser pane não reproduz. Conferir num
  aparelho antes de publicar, incluindo negar e voltar a permitir.
- **Posição do evento errada no mapa** (condomínio, sítio, buffet sem número): vira recusa e pedido de ajuste.
  O raio de 500 m é ajustável; a tela do RH mostra a distância da tentativa para calibrar.
- **Push só chega a quem tem Conversas**: o aviso ao RH funciona (Superadmin); a decisão chega à pessoa só pelo
  sino. Dívida a registrar.
- **Head de migration**: 361 e 362 abertas em outras worktrees. Conferir `down_revision` no merge.
- **Nota de domínio do RH**: `docs/regras-de-negocio/` só existe na `main` depois do merge da 359.

## Rastreamento de complexidade

| Exceção | Por que é necessária | Alternativa mais simples recusada porque |
|---|---|---|
| O verify roda no espelho `manto_363`, e não no `manto_local` (Princípio VIII) | O `manto_local` está em `d334b2c4e6f8`, migration de outra branch ainda sem push; `flask db upgrade` a partir da `main` não acha essa revisão | Refazer o `manto_local` apagaria o esquema das sessões que dependem dele. O espelho é restaurado do dump de produção de 25/11 (head `f360a1b2c3d4`), e a URL fica em `.local-db-url` da worktree |
