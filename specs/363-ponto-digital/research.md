# Pesquisa — Feature 363 (ponto, ausência e férias)

Cada decisão abaixo fecha uma dúvida do plano. As citações `arquivo:linha` são da `main` em `c2e8a5ca`.

## R-1 · Onde o domínio mora

- **Decisão**: pacote novo `app/rh/`, só com núcleo puro (`jornada_ops`, `ponto_ops`, `ponto_calculo`,
  `ausencia_ops`, `ferias_ops`, `geo`, `acesso`). Endpoints em `app/api/ponto_read.py`, `ponto_write.py`,
  `rh_read.py` (existe, 22 linhas) e `rh_write.py` (novo). Sem blueprint e sem Jinja.
- **Por quê**: `app/rh/` não existe na `main` (a casca Jinja saiu na remoção do Jinja; o `docs/04:1121` ainda a
  cita). O modelo a copiar é o de gastos: view valida o gate, chama `*_ops`, serializa
  (`app/api/gastos_write.py:44,111`).
- **Alternativas**: pôr a lógica em `rh_read.py`, como hoje. Recusada: o cálculo do dia precisa ser função pura
  para o verify chamar sem HTTP.

## R-2 · Gate do RH

- **Decisão**: `app/rh/acesso.py` com `pode_gerir_rh(user) -> bool` (Superadmin **real**, lendo `user.roles`) e
  `bate_ponto(user) -> bool` (tem jornada vigente hoje e `has_access`). Cada módulo de API tem o seu
  `_require_rh()`, no molde de `_require_financeiro()` (`gastos_write.py:44`). O
  `has_permission("rh.view")` de `rh_read.py:20` sai.
- **Por quê**: a constituição XIII manda não construir sobre `permissions`. Ler `user.roles` faz o "Ver como" não
  contar, como `gastos_ops.is_financeiro` (`gastos_ops.py:149`) e `pode_editar_venda_do_cancelado`: atestado é
  dado de saúde, e papel simulado não deve abrir nem fechar essa porta.
- **Alternativas**: papel novo `RH` em `RoleName` (semeado por `seed.py`). Adiada: o dono confirmou "só
  Superadmin". A função única deixa a troca em uma linha.

## R-3 · Como a tela sabe quem bate ponto

- **Decisão**: `serialize_user` (`app/api/auth.py:31-52`) ganha `bate_ponto: bool` e `pode_gerir_rh: bool`. No
  TypeScript os dois são opcionais (`bate_ponto?: boolean`), e os itens de menu usam `user.bate_ponto === true`.
- **Por quê**: o frontend nunca decide RBAC (XIII), e campo novo do payload é opcional no React (`docs/00` §6,
  item 21): backend e bundle ficam em versões diferentes durante o deploy.
- **Custo**: uma consulta a `rh_jornadas` por `/api/auth/me`. É uma linha por índice.

## R-4 · Ler a localização no navegador

- **Decisão**: `frontend/apps/internal/src/lib/geolocalizacao.ts` embrulha
  `navigator.geolocation.getCurrentPosition` numa `Promise`, com `enableHighAccuracy: true`, `timeout: 15000` e
  `maximumAge: 0`, e traduz os três erros do navegador (permissão negada, posição indisponível, tempo esgotado)
  em estados da tela. A posição só é lida dentro do clique de bater.
- **Por quê**: não há nenhum uso de geolocalização nem de mapa no frontend hoje. `maximumAge: 0` impede o
  navegador de devolver a posição guardada de quando a pessoa estava em outro lugar.
- **Armadilha**: o Flask manda `Permissions-Policy: geolocation=()` em toda resposta dele
  (`app/__init__.py:944-946`). Hoje isso não bloqueia a SPA, porque o `index.html` sai do Node
  (`frontend/server.js` não tem esse cabeçalho) e o cabeçalho numa resposta de API não vale para o documento. O
  plano troca o valor para `geolocation=(self)` no Flask, para a feature não depender desse detalhe. A
  conferência final é num celular de verdade, com o sistema instalado na tela de início.
- **Alternativas**: `watchPosition` para esperar a precisão melhorar. Recusada: mantém o GPS ligado e contraria
  "só no instante da batida" (FR-010).

## R-5 · Decidir dentro ou fora do local

- **Decisão**: quem decide é o servidor. O cliente manda `lat`, `lng` e `precisao_m`; o núcleo calcula a
  distância por haversine até o local esperado e aplica, nesta ordem: sem posição → `sem_localizacao`;
  `precisao_m > raio` → `imprecisa`; `distancia_m > raio` → `fora_do_local`. As três recusas gravam
  `PontoTentativa` e respondem 409 com `codigo`. A posição da sede nunca vai para o navegador.
- **Por quê**: o dono mandou bloquear. Decidir no cliente seria confiar no aparelho; e mandar a coordenada da sede
  ao navegador entregaria o alvo a quem quisesse falsificar a posição.
- **Limite conhecido**: o servidor confia na posição que o navegador informa. Posição falsificada no aparelho
  passa. Está nos riscos da spec, e o dono está ciente.

## R-6 · Posição do evento

- **Decisão**: função nova `coordenadas_do_endereco(endereco) -> tuple[Decimal, Decimal] | None` em
  `app/maps.py`, usando o mesmo cliente e a mesma chave de `cidade_do_endereco` (`maps.py:80-118`), lendo
  `geometry.location` do primeiro resultado. O resultado fica em `evento_posicoes` (ver `data-model.md`). A
  consulta acontece na primeira batida ou no primeiro "ver eventos de hoje" de alguém escalado, nunca em lote.
- **Por quê**: nenhuma função de `maps.py` devolve coordenada hoje; o geocode já é chamado, só descarta a
  geometria. Guardar evita gastar quota a cada toque (XII, item 5).
- **Chave e trava**: a chave vem de `SiteSetting.google_maps_api_key` (`maps.py:28-33`). É leitura, não escrita
  em serviço de fora: a regra das travas `_suppress_*` (XIV) não se aplica. O verify substitui a função por
  resposta fixa e não chama o Google.
- **Sem chave ou sem resultado**: `lat`/`lng` nulos → recusa `evento_sem_local`. A pessoa pede o ajuste.
- **Alternativas**: colunas em `calendar_events`. Recusada: é o model mais consumido do sistema, com edição em
  bloco e sync do Google; tabela à parte com `ON DELETE CASCADE` não toca nada disso.

## R-7 · Conferir a escala

- **Decisão**: `ponto_ops.eventos_do_dia(user, dia)` devolve os eventos em que
  `EventRole.talent_id == user.talent_id`, `invite_status IS NULL OR != 'rejected'`,
  `CalendarEvent.cancelled_at IS NULL`, `event_type != 'ENSAIO'` e `start_at` no dia. A mesma função é a
  conferência da batida, do pedido de ajuste e da decisão do RH.
- **Por quê**: recusar o convite não limpa o `talent_id` (`portal_ops.py:515-537`), então o filtro por
  `invite_status` é obrigatório; é o mesmo critério de `nao_recusada()` (`portal_ops.py:98-111`).
  `EventRole.dismissed_at` é dispensa de tarefa do casting, não do talento, e não entra no filtro.
- **Evento que atravessa a meia-noite**: vale o dia de `start_at`.
- **Reuso**: `portal_ops.get_agenda` devolve dicts serializados para o portal e não filtra ensaio; não serve
  como está. O critério é o mesmo, a consulta é própria.

## R-8 · Idempotência e concorrência

- **Decisão**: índice parcial único `(user_id, dia, tipo) WHERE anulada_em IS NULL`. O segundo `INSERT` igual
  cai em `IntegrityError` dentro de savepoint; a API devolve 200 com a marcação que já existia. Decisão de
  pedido e de ausência trava a linha (`SELECT … FOR UPDATE`) e relê a situação antes de agir. Vigência de
  jornada e período de férias travam a linha do `users` da pessoa antes de conferir sobreposição.
- **Por quê**: "idempotência é por restrição de banco" (`docs/00` §6, item 10) e "travar não relê" (item 26).

## R-9 · Atestado no disco, aberto só ao dono e ao RH

- **Decisão**: `save_file(file, "atestados", nome_unico)` (`app/storage.py:266`), com as mesmas regras do
  comprovante de gasto: extensões de `ALLOWED_DOCUMENT_EXTENSIONS`, 10 MB, nome
  `<timestamp>_<uuid6>_<secure_filename>` (`gastos_ops.py:271-306`). Em `app/__init__.py`, a constante
  `UPLOADS_OWNER_CHECKED_SUBFOLDER = "expenses"` (`:109`) vira um dicionário pasta → função, e
  `_can_read_upload` (`:154-173`) despacha por ele. A função nova aceita o dono da ausência ou
  `pode_gerir_rh`. Negado devolve 404.
- **Por quê**: é a segunda pasta conferida por dono; generalizar a constante evita um `elif` por pasta.
  `atestados` fica fora de `SUBPASTAS_COM_VARIANTE`: sem miniatura e sem cache `immutable`.
- **No React**: `FileUpload` de `@manto/ui` (como `GastosExtrasPage.tsx:559-566`) e `LinkDeArquivo`
  (`components/ArquivoViewer.tsx:121`); arquivo nunca abre em outra aba (`docs/00` §5).

## R-10 · Avisos

- **Decisão**: quatro `kind` novos em `notificacoes_ops.py`, pelo roteiro da docstring (`:15-17`):
  `ponto.pedido_ajuste` e `rh.ausencia_nova` endereçados a `SUPERADMIN`; `ponto.pedido_decidido` e
  `rh.ausencia_decidida` com tupla vazia e `destinatarios=[pessoa]`, como `KIND_EVENTO_PEDIDO_DECIDIDO`
  (`:116`, `:651-680`). Depois do commit, `push_ops.despachar` avisa o RH no celular quando nasce um pedido de
  ajuste, sempre com `link`.
- **Por quê**: com o bloqueio, a pessoa barrada na porta depende de o RH ver o pedido logo. O push já chega a
  Superadmin (`_aparelhos` só entrega a quem passa em `e_da_equipe`, `push_ops.py:224-229`).
- **Limite**: o push **não** chega hoje a quem não tem Conversas (Figurino, Casting). A decisão do RH chega a
  essa pessoa pelo sino do sistema, não pelo celular. Abrir o push a toda a equipe é outra feature; fica como
  dívida.

## R-11 · Onde ficam os dados de RH da pessoa

- **Decisão**: `talent_id`, `admitido_em`, `ferias_dias_por_ano` e `ponto_ciencia_em` em `users`.
- **Por quê**: são um para um com a pessoa, e a ligação com a ficha de artista é fato do cadastro, útil a
  outras features. Data de admissão não existe em lugar nenhum hoje; o mais próximo é
  `SalaryHistory.start_date`, que a tela usa como sugestão.
- **Alternativas**: tabela `rh_fichas` um para um. Recusada: uma junção a mais para quatro colunas.
- **Sugestão da ficha**: `Talent` cujo `email_contact` ou `full_name` casa com o do usuário, sem diferença de
  maiúscula (`unaccent_lower_sql` da 114 para o nome). É sugestão; quem liga é o RH, pelo `Combobox` de talentos
  que já existe, com miniatura (XII).

## R-12 · Telas e acesso rápido no celular

- **Decisão**: página `MeuPontoPage` em `/ponto`; RH em `/rh` (pendências e equipe), `/rh/pessoas/:id` (abas
  Jornada, Ponto do mês, Ausências, Férias) e `/rh/configuracao` (sede, raios, dias sem expediente). Item
  "Meu ponto" no menu para quem bate ponto e "RH" para quem gere. Atalho "Bater ponto" no
  `manifest.webmanifest` (`shortcuts`) e um cartão compacto no topo do Dashboard para quem bate ponto.
- **Por quê**: não existe barra inferior no celular; o menu é um drawer atrás do hambúrguer
  (`packages/ui/src/components/app-layout.tsx:199-233`). Sem o cartão e o atalho, bater o ponto levaria três
  toques, e a spec pede dois (SC-001).
- **Local de trabalho sem mapa embutido**: o RH define a sede por "Estou na sede agora" (lê a própria posição)
  ou "Usar o endereço cadastrado" (geocode de `manto_address`), e confere pelo link que abre o mapa (347). Não
  entra biblioteca de mapa no frontend.
- **Diálogos**: o `Modal` local (`components/Modal.tsx`), como em Gastos Extras.

## R-13 · Migration

- **Decisão**: uma migration aditiva, à mão, `f363a1b2c3d4_ponto_digital.py`, `down_revision = "f360a1b2c3d4"`
  (head da `main` hoje), no estilo de `f360a1b2c3d4_conferencia_de_personagens.py` (docstring em pt-BR,
  helper `_fk`, restrições nomeadas `uq_*`/`ck_*`). Os índices parciais únicos são declarados também em
  `__table_args__` do model.
- **Atenção no merge**: 361 e 362 estão abertas em outras worktrees. Se alguma publicar migration antes, a 363
  reencadeia o `down_revision` sobre a head nova.
- **Downgrade**: derruba tabelas e colunas novas. Nada existente perde dado.

## R-14 · Entrega

- **Decisão**: uma branch, uma migration, quatro fatias de código na ordem das histórias (1 e 2 juntas; 3; 4;
  5). Publicação num deploy só, à noite: a migration e os endpoints reiniciam o `manto-backend`.
- **Ligar aos poucos**: a feature nasce inerte. Ninguém bate ponto enquanto o RH não definir a sede e cadastrar
  a jornada da pessoa. O dono liga pessoa a pessoa, sem variável de ambiente (XIV).
