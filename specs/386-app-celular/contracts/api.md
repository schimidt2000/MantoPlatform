# Contratos — 386 (app de celular)

Erros no envelope de `json_error` (`docs/00` §5). Gate em função no início da view (Princípio XIII);
comentário `RBAC:` no topo do módulo; linha em `docs/01` §4.3. Módulo: `app/api/app_celular_write.py`,
importado em `app/api/__init__.py`. Núcleo: `app/app_celular/aparelho_ops.py` (sem `flask.request`).

"Sessão" abaixo quer dizer: sessão da equipe (Flask-Login) **ou** sessão de artista (`talent_id`). O
endpoint descobre o dono pela sessão; nunca recebe id de dono nem de aparelho no corpo. Todo endpoint novo
exige corpo JSON (`request.is_json`): um formulário de outra página não o alcança.

Revisto em 12/12/2026 depois da revisão de segurança (`research.md`, "Revisão do plano").

## 1. Aparelho e entrada direta

### `POST /api/auth/login` e `POST /api/portal/auth/login` — campo novo `aparelho` (opcional)

O celular é registrado **no próprio login com senha**: não existe sessão do app sem linha de aparelho.

- **Corpo**: o de hoje, mais
  `"aparelho": { "instalacao_id": "…", "plataforma": "android"|"ios", "nome": "Pixel 8"?, "versao_casca": "1.0.0"? }`.
- **Sem `aparelho`**: comportamento de hoje, mais o carimbo `session["senha_em"]`.
- **Com `aparelho`**, depois de a senha conferir: revoga a linha ativa dessa instalação, de quem for
  (`novo_login`); cria a linha do dono; grava `session["app_aparelho"]`, `session["app_em"]`,
  `session["senha_em"]` e `session.permanent = True`.
- **Resposta**: a de hoje, mais `"app": { "entrada_direta": false, "avisos": false }`.
- **400**: `aparelho` malformado (`instalacao_id` vazio ou maior que 64, plataforma fora da lista), com o
  campo em `fields`; nenhuma sessão é aberta.
- Dois logins simultâneos da mesma instalação: o segundo vence (o índice único parcial recusa o primeiro
  `INSERT`, que é refeito depois de revogar).

### `GET /api/app/aparelhos/atual` — situação deste celular

- **Quem**: qualquer sessão.
- **200**: `{ "registrado": true|false, "entrada_direta": true|false, "avisos": true|false, "pode_ligar": true|false,
  "avisos_configurados": true|false, "avisos_para": ["conversas"|"ponto"|"portal", ...] }`. `pode_ligar` diz se a
  senha é recente o bastante para ligar a entrada direta; `avisos_configurados` (Entrega 2), se o servidor tem a
  credencial do serviço de avisos (sem ela, a tela não oferece ligar); `avisos_para` (Entrega 2, FR-027), o que a
  pessoa recebe: `conversas` (atende as Conversas), `ponto` (jornada vigente hoje), `portal` (artista não
  bloqueado). Lista vazia: a oferta dos avisos depois do login não aparece. Sessão sem aparelho (aberta
  por outro caminho dentro do app) responde `registrado: false`, e a SPA pede a senha de novo.

### `POST /api/app/aparelhos/atual/entrada-direta` — ligar

- **Quem**: sessão presa a um aparelho. Sem sessão: 401. Sessão sem aparelho: 409. Login com senha há mais
  de 10 minutos, ou sessão aberta pelo segredo: 403 ("Entre com a sua senha para ligar a entrada direta.").
- **Corpo**: `{ "segredo": "<32 bytes aleatórios em base64url, gerados pelo app>" }`.
- **Faz**: guarda o SHA-256 do segredo, zera o anterior.
- **204**. **400**: segredo com menos de 43 caracteres ou fora do alfabeto base64url.

### `DELETE /api/app/aparelhos/atual/entrada-direta` — desligar

- **Faz**: apaga os dois hashes. A sessão continua. **204**.

### `POST /api/app/entrar` — entrar pelo segredo

- **Quem**: público. `@limiter.limit("60 per minute")`.
- **Corpo**: `{ "segredo": "<A, o vigente>", "novo": "<N, o próximo, gerado pelo app>" }`.
- **Faz**, sem janela de tempo:
  1. `UPDATE app_aparelhos SET segredo_anterior_hash = segredo_hash, segredo_hash = h(N), segredo_trocado_em = agora
     WHERE segredo_hash = h(A) AND revogado_em IS NULL` e dentro dos 90 dias. **Uma linha**: segue.
  2. **Nenhuma linha** e existe linha ativa com `segredo_anterior_hash = h(A)` **e** `segredo_hash = h(N)`:
     é a mesma troca repetida (resposta perdida). Segue, sem gravar.
  3. **Nenhuma linha** e existe linha ativa com `segredo_anterior_hash = h(A)` e outro vigente: cópia.
     Revoga a linha (`reuso`) e responde 401.
  4. Resto: 401.
  5. Confere o dono (equipe: `is_active` e `has_access`; artista: existe e não está bloqueado); se não
     vale, 401.
  6. `session.clear()`, abre a sessão do dono (`login_user` sem `remember`, ou `session["talent_id"]`),
     prende ao aparelho, grava `app_em`, `permanent = True`, `marca_para_recolher_cookie_orfao()`, atualiza
     `ultimo_uso_em`. **Não** grava `senha_em`.
- **200**: `{ "lado": "sistema"|"portal", "perfil": { … } }` — `perfil` é o mesmo JSON de `/api/auth/me` ou
  de `/api/portal/auth/me`.
- **401** `{ "error": { "message": "Entre com a sua senha." } }` para **toda** recusa. Sem sessão aberta.
- **400**: `novo` igual a `segredo`, ou malformado. **429**: limite de tentativas.

O app trata 429, 5xx e falha de rede como "tentar de novo" (repetir o mesmo par é seguro). Só o 401 apaga
o segredo do cofre.

### `POST /api/app/sair` — sair deste celular

- **Quem**: público.
- **Corpo**: `{ "segredo": "…"? }`.
- **Faz**: revoga (`saiu`) o aparelho da sessão, se houver, e o aparelho cujo segredo vigente ou anterior é
  o informado, se houver; apaga o identificador de aviso; encerra a sessão dos dois tipos.
- **204** sempre.

`POST /api/auth/logout` e `POST /api/portal/auth/logout` passam a fazer o mesmo quando a sessão traz
`app_aparelho` (revogam a linha e limpam a sessão inteira). Sem `app_aparelho`, não mudam.

### Conferência por requisição (`app/app_celular/sessao.py`)

`@app.before_request` registrado **antes** de `_revendedor_guard` (que toca `current_user`). Só age quando
o cookie traz `app_aparelho`; pula `OPTIONS` e os endpoints `static` e `health`.

- Lê o dono direto da sessão (`_user_id` ou `talent_id`), sem `current_user`. Os dois juntos, ou nenhum:
  inválida.
- Uma consulta: a linha pela chave primária, com `is_active`/`has_access` do usuário ou
  `acesso_bloqueado_em` do artista.
- **Inválida** quando: a linha não existe; está revogada; é de outro dono; `ultimo_uso_em` passou de 90
  dias; o dono não vale mais; ou a entrada direta está ligada e `app_em` passou de 12 horas.
- Inválida: `logout_user()` e `session.clear()`; a requisição segue sem sessão e os gates respondem 401.
- **Erro na consulta**: `db.session.rollback()` e 503 no envelope de erro, **sem tocar no cookie**. Um
  soluço do banco não desloga ninguém.
- Válida e `ultimo_uso_em` com mais de 60 minutos: `UPDATE … WHERE id = :id AND ultimo_uso_em < :limite`
  numa transação curta própria (`db.engine.begin()`), fora da sessão do ORM.

### Quem revoga, fora destes endpoints

| Fato | Onde | O que revoga |
|---|---|---|
| Superadmin redefine a senha ou concede acesso | `app/admin/user_ops.py` (`reset_password`, `grant_access`) | todos os aparelhos do usuário (`senha`) |
| Usuário desativado | `app/admin/user_ops.py` (`update_user_identity`, quando `is_active` passa a falso) | todos (`desativado`); reativar não devolve a entrada direta (FR-011) |
| Usuário desativado ou sem acesso, por qualquer outro caminho | conferência por requisição e na troca | nada a gravar: a conferência recusa enquanto ele estiver assim |
| Usuário excluído | `ON DELETE CASCADE` | as linhas somem |
| Equipe troca a própria senha (telas antigas `/auth/change-password` e `/auth/profile`) | `app/auth/routes.py` | todos **menos** o aparelho da sessão (`senha`) |
| Artista troca a própria senha | `app/talent_portal/portal_account_ops.py` (`change_password`) | todos **menos** o aparelho da sessão (`senha`) |
| Artista redefine pelo link do e-mail, ou refaz o primeiro acesso | idem (`reset_password_with_token`, `start_first_access`) | todos (`senha`) |
| Artista pede a exclusão da conta | `app/app_celular/exclusao_ops.py` | todos (`exclusao`) |

`change_password` do artista passa a receber `senha_atual` e a exigi-la quando `must_change_password` é
falso (400 com `fields.senha_atual`). `/portal/photo` passa a usar `current_talent()`.

## 2. Avisos

### `PUT /api/app/aparelhos/atual/avisos` — ligar, renovar ou desligar

- **Quem**: sessão presa a um aparelho. 401 / 409 como acima.
- **Corpo**: `{ "token": "…", "tipo": "fcm" }` para ligar ou renovar; `{ "token": null }` para desligar.
- **Faz**: grava o identificador e o carimbo; se outra linha tinha o mesmo identificador, tira de lá.
- **200**: `{ "avisos": true|false, "configurado": true|false }` — `configurado` falso quando o servidor
  está sem a credencial do serviço de avisos (o app mostra "Os avisos ainda não foram configurados").
- **400**: token vazio, maior que 4096 ou com caractere fora de `[A-Za-z0-9_:.-]`; tipo fora da lista.
- **Depois de desligar** (e no "Sair"), a página apaga também o identificador no aparelho
  (`PushNotifications.unregister()`, falha ignorada). No Android isso desliga de novo a inicialização
  automática do FCM e apaga o token; no iPhone o plugin 9.0.2 só cancela o registro na Apple, e a
  inicialização automática fica ligada depois do primeiro registro.

### Entrega (`app/push/`)

- `Aviso` não muda de forma. Público novo: `K.PUBLICO_PORTAL`.
- `push_ops.despachar(user_ids, aviso)` e `despachar_varios` continuam com a mesma assinatura; a entrega
  passa a incluir os aparelhos do app dos mesmos usuários, depois do mesmo filtro de público, e pula as
  assinaturas de navegador de celular do mesmo sistema de quem tem o app (`research.md` D10).
- Novo: `push_ops.despachar_para_artistas(talent_ids, aviso)`, só para o público `portal`.
- `parado()` = travado, ou nenhum dos dois canais configurado. `lembrete_ops._candidatos` passa a aceitar
  quem tem assinatura de navegador **ou** aparelho do app com avisos.
- `fcm.enviar(token, tipo, plataforma, aviso, sem_ler=None)`: monta a mensagem e faz o `POST`. Levanta
  `fcm.AparelhoSumiu` (apaga o identificador) ou `fcm.NaoEntregue` (registra e segue).
- Mensagem (FCM HTTP v1):

```json
{
  "message": {
    "token": "<aviso_token>",
    "notification": { "title": "<titulo>", "body": "<corpo>" },
    "data": { "link": "<link>", "tag": "<tag>" },
    "android": {
      "priority": "HIGH",
      "ttl": "86400s",
      "notification": { "tag": "<tag>", "channel_id": "avisos" }
    },
    "apns": {
      "headers": { "apns-collapse-id": "<tag>", "apns-priority": "10" },
      "payload": { "aps": { "sound": "default", "badge": 3 } }
    }
  }
}
```

- `badge` só vai para a equipe: o número de avisos do sino sem ler (`notifications`). Para o artista, não
  vai. O app não tem como ajustar o número: ele vem sempre do servidor, e abrir o app limpa os avisos
  entregues, depois da renovação do identificador (no iPhone o plugin só limpa depois de um registro no
  mesmo processo).
- Trava: `WEB_PUSH_SUPPRESS` (a mesma da 332) impede os dois canais. Sem `FCM_CREDENCIAIS_ARQUIVO`, o canal
  do app fica desligado e o Web Push segue.

### Avisos do artista

Disparados dentro das funções de e-mail que já existem (`research.md` D9), uma chamada por tipo.

| Fato | Título | Corpo | Link | Tag |
|---|---|---|---|---|
| Convite novo | "Novo convite" | "Você tem um convite para responder." | `/portal/convites` | `convite-<role_id>` |
| Lembrete de convite | "Convite esperando resposta" | "Você tem convites para responder." | `/portal/convites` | `convites-pendentes` |
| Evento mudou | "Evento alterado" | "Um evento da sua agenda mudou. Toque para ver." | `/portal/agenda` | `evento-<event_id>` |
| Removido da escala | "Escala atualizada" | "Você não está mais escalado em um evento." | `/portal/agenda` | `evento-<event_id>` |

Textos finais passam pelo Princípio XV (portal: cordial). Nenhum leva valor, CPF, cliente, nome do evento
nem endereço. Os links são conferidos contra as rotas reais do Portal na Entrega 2.

## 3. Exclusão de conta (Entrega 3)

### `POST /api/portal/conta/excluir`

- **Quem**: artista logado. `@limiter.limit("5 per minute")` com chave no `talent_id`.
- **Corpo**: `{ "senha": "…" }`.
- **Faz**: confere a senha; marca `acesso_bloqueado_em`; revoga os aparelhos; grava o pedido (`app`, prazo
  de 30 dias); limpa a sessão.
- **200**: `{ "prazo_em": "2027-01-11" }`. **400** com `fields.senha` se a senha não confere; nada muda.

### `POST /api/conta/pedido-de-exclusao`

- **Quem**: qualquer usuário da equipe logado, para a própria conta. Corpo JSON vazio (`{}`).
- **200**: `{ "prazo_em": "…" }`. Repetir devolve o pedido aberto, sem criar outro. O acesso continua.

### `POST /api/publico/pedido-de-exclusao`

- **Quem**: público. `@limiter.limit("5 per minute")`, mais teto diário de pedidos pela página
  (`TETO_DIARIO_DA_PAGINA = 30` nas últimas 24 h; acima dele, **429**).
- **Corpo**: `{ "identificacao": "CPF ou e-mail" }`. E-mail vai em minúsculas; CPF vai só com os dígitos e
  com os dígitos verificadores conferidos. Fora disso, **400** com `fields.identificacao`.
- **200** sempre com o mesmo corpo `{ "recebido": true }`, exista a conta ou não: o endpoint nunca consulta
  as fichas. **Não bloqueia acesso nenhum e não liga o pedido a ficha nenhuma**: qualquer um pode digitar o
  CPF de outra pessoa. Pedido aberto com a mesma identificação não é repetido.

### `GET /api/admin/pedidos-de-exclusao`, `POST …/<id>/ligar`, `…/<id>/concluir`, `…/<id>/recusar`

- **Quem**: só SUPERADMIN real (`_require_real_superadmin`; "Ver como" não conta). Outro papel: 403.
- `GET` devolve `{ "pedidos": [...] }`: os abertos, do prazo mais perto ao mais longe, e depois os 100
  últimos fechados. Cada item: `id`, `quem` (`artista`, `equipe` ou `pagina`, este enquanto não tem dono),
  `nome`, `identificacao`, `origem` (`app` ou `pagina`), `situacao` (`aberto`, `concluido`, `recusado`),
  `talent_id`, `user_id`, `criado_em`, `prazo_em`, `atrasado`, `concluido_em`, `motivo_recusa`. O pedido
  da página sem dono traz também `candidatos` (`[{ "tipo": "artista"|"equipe", "id", "nome" }]`):
  artistas não excluídos com o mesmo CPF ou e-mail e usuários com o mesmo e-mail. A lista só sugere; quem
  liga é o Superadmin.
- `ligar` (`{ "talent_id": … }` ou `{ "user_id": … }`): o Superadmin confere e liga um pedido da página à
  ficha certa. **409** se o pedido não é da página, já tem dono ou a ficha já tem pedido aberto; **400**
  com `fields.ficha` sem ficha válida.
- `concluir`: só pedido com dono (**409** sem dono) e nunca o próprio pedido de quem conclui (**409**).
  Roda a limpeza do `data-model.md` §5 e apaga os arquivos do disco depois do commit.
- `recusar`: exige `motivo` (**400** com `fields.motivo`); desfaz `acesso_bloqueado_em` do artista.
- As três ações: **404** para pedido que não existe, **409** para pedido já concluído ou recusado; todas
  gravam `audit_logs`; respondem `{ "ok": true }`.

## 4. Contrato entre a casca e as SPAs (`@manto/nativo`)

| O quê | Onde | Valor |
|---|---|---|
| Identificação da casca | `navigator.userAgent` | termina com `MantoApp/<versão>` |
| Lado lembrado | `Preferences["manto.lado"]` | `sistema`, `portal` ou ausente |
| Entrada direta ligada | `Preferences["manto.entrada_direta"]` | `"1"` ou ausente |
| Id da instalação | `Preferences["manto.instalacao_id"]` | UUID gerado pela casca |
| Oferta já feita | `Preferences["manto.oferta_feita"]` | `"1"` depois de a pessoa aceitar ou recusar |
| Oferta dos avisos feita | `Preferences["manto.oferta_avisos"]` | `"1"` depois de a pessoa responder à oferta dos avisos (Entrega 2); "Sair" apaga. A casca não lê nem grava |
| Chave | cofre do plugin de biometria, servidor `mantoproducoes.app`, `accessControl` preso à biometria | 32 bytes de acaso em base64url (43 caracteres); não muda enquanto a entrada direta estiver ligada |
| Sais | `Preferences["manto.sais"]` | JSON `{ "a": "<sal do vigente>", "n": "<sal do próximo>" }`, cada um com 43 caracteres |
| "Sair" por concluir | `Preferences["manto.sair_pendente"]` | `"1"` quando o "Sair" foi feito sem resposta do servidor; só as SPAs leem e gravam |
| Gravar os cookies | plugin local `MantoCookies`, só Android | `flush(): Promise<void>` chama `CookieManager.getInstance().flush()`; as SPAs chamam depois de entrar e de sair |
| Destravado neste processo | `sessionStorage["manto.destravado"]` | carimbo de hora |
| Endereço da casca | constante | `https://localhost/` (Android), `capacitor://localhost/` (iPhone) |

**O cofre guarda uma chave; os segredos saem dela**: `segredo = HMAC-SHA256(chave, sal)`, em base64url
(research D5, "Chave fixa no cofre"). Cada abertura faz uma leitura do cofre (é ela que pede o rosto ou a
digital), deriva o vigente e o próximo e, depois da resposta do servidor, regrava só os sais:
`{ a: n, n: <sal novo, sorteado> }`. O cofre só é gravado ao ligar a entrada direta. Se a gravação dos sais
falhar, os antigos continuam e a próxima abertura repete a mesma troca, o que o servidor aceita (passo 2 do
`/api/app/entrar`).

Regras da casca que as SPAs supõem:

- a casca navega para o site com `location.replace()`: o voltar do Android na primeira tela do site não
  cai na casca;
- a casca nunca lê o segredo e nunca registra o listener do toque no aviso (o evento fica retido para o
  primeiro listener, que tem de ser o da SPA);
- a página de erro (`offline.html`) é HTML puro, sem plugin: "Tentar novamente" é um link para a casca;
- a casca não esconde nem segura a tela de abertura: fica o padrão (some sozinha);
- a casca do Android grava os cookies em disco no `onPause` e expõe `MantoCookies.flush()`; sem o plugin
  (casca antiga) as SPAs seguem sem ele;
- a chave do cofre é gravada com `accessControl: BIOMETRY_CURRENT_SET`: rosto ou digital nova invalida a
  entrada direta;
- a casca do Android aquece a ponte no início de cada página; as SPAs, por sua vez, dão prazo de 2,5 s às
  leituras de `Preferences` e repetem uma vez (research D2);
- os ícones das barras do sistema seguem o tema da **tela**: as SPAs chamam `SystemBars.setStyle` (plugin
  do núcleo) na partida e a cada troca de tema.

Plugins que as SPAs usam e a casca instala: `@capacitor/app`, `app-launcher`, `browser`, `clipboard`,
`filesystem`, `preferences`, `share`, `@capgo/capacitor-native-biometric` (9.0.1 dos dois lados), o
`SystemBars` do núcleo e o local `MantoCookies` (só Android). `network` e `push-notifications` são da
Entrega 2. Todo uso passa por `temPlugin()`: casca antiga sem um plugin cai no comportamento do navegador.

Funções públicas do pacote (todas seguras fora do app: devolvem falso ou caem no comportamento do
navegador):

```ts
noApp(): boolean
versaoDaCasca(): string | null
temPlugin(nome: string): boolean                      // Capacitor.isPluginAvailable
prepararAbertura(): Promise<"segue" | "travado" | "sem_rede">  // PortaoDoApp, antes de desenhar; "sem_rede" = "Sair" por concluir
destravar(): Promise<ResultadoDaEntrada>              // leitura do cofre + POST /api/app/entrar
dadosDoAparelho(): Promise<Aparelho | null>           // vai no corpo do login
aposLogin(lado: "sistema" | "portal"): Promise<void>  // lembra o lado
situacaoDaEntradaDireta(): Promise<{ disponivel: boolean; ligada: boolean }>
deveOferecerEntradaDireta(): Promise<boolean>
ligarEntradaDireta(): Promise<"ligada" | "cancelado" | "sem_senha_recente" | "indisponivel" | "falhou">
desligarEntradaDireta(): Promise<void>                // a sessão continua
aoMudarEntradaDireta(aoMudar: () => void): () => void // ligou ou desligou; o retorno desliga a escuta
aoVoltarParaAFrente(aoVoltar: () => void): () => void
sairDoApp(): Promise<void>                            // POST /api/app/sair, apaga o identificador dos avisos,
                                                      // limpa o cofre, volta para a casca
voltarParaACasca(): void
voltarParaAEscolha(): Promise<void>                   // esquece o lado e volta para a casca
ligarApp(opcoes?): void                               // chamada única no main.tsx, antes de desenhar:
                                                      // links, voltar do Android, barras, copiar e arquivos
destinoDoLink(url: string): "tela" | "arquivo" | "fora" | "outro"
abrirFora(url: string): Promise<void>
baixarOuCompartilhar(blob: Blob, nome: string): Promise<void>
ligarAvisos(): Promise<EstadoDosAvisos>
aoTocarNoAviso(navegar: (link: string) => void): () => void
ligarVoltarDoAndroid(): () => void                    // history.back() ou minimizar o app
// "Tirar foto" ou "Escolher arquivo" no Android é o componente <EscolhaDeCamera />, dentro do PortaoDoApp
```

Componentes do pacote (Entrega 1): `PortaoDoApp` (em volta das rotas, no `main.tsx`), `TelaDestravar`,
`OfertaDaEntradaDireta` (folha que sobe depois do login) e `InterruptorDaEntradaDireta` (menu do Sistema e
"Minha conta" do Portal). Fora do aplicativo o portão deixa passar e os outros não desenham nada.

A casca (`mobile/src`) usa as mesmas chaves de `Preferences` e **não lê nem grava** `manto.sais`.
