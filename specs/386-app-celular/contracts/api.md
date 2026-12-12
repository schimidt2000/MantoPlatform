# Contratos — 386 (app de celular)

Erros no envelope de `json_error` (`docs/00` §5). Gate em função no início da view (Princípio XIII);
comentário `RBAC:` no topo do módulo; linha em `docs/01` §4.3. Módulo: `app/api/app_celular_write.py`,
importado em `app/api/__init__.py`. Núcleo: `app/app_celular/aparelho_ops.py` (sem `flask.request`).

"Sessão" abaixo quer dizer: sessão da equipe (Flask-Login) **ou** sessão de artista (`talent_id`). O
endpoint descobre o dono pela sessão; nunca recebe id de dono no corpo.

## 1. Aparelho e entrada direta

### `POST /api/app/aparelhos` — registrar este celular

Chamado pela SPA logo depois do login com senha, quando roda dentro do app.

- **Quem**: qualquer sessão. Sem sessão: 401.
- **Corpo**: `{ "instalacao_id": "…", "plataforma": "android"|"ios", "nome": "Pixel 8"?, "versao_casca": "1.0.0"? }`
- **Faz**: revoga a linha ativa dessa instalação se for de outra conta (`troca_de_conta`); reaproveita a
  linha ativa se for da mesma conta; senão cria. Grava `session["app_aparelho"]` e
  `session.permanent = True`.
- **200**: `{ "id": 12, "entrada_direta": false, "avisos": false }`
- **400**: `instalacao_id` vazio ou maior que 64, plataforma fora da lista (campo apontado em `fields`).

### `POST /api/app/aparelhos/atual/entrada-direta` — ligar

- **Quem**: sessão presa a um aparelho (`session["app_aparelho"]`). Sem sessão: 401. Sessão sem aparelho: 409.
- **Faz**: gera o segredo, guarda só o hash, zera o anterior.
- **200**: `{ "segredo": "…" }` (a única vez em que o segredo aparece).

### `DELETE /api/app/aparelhos/atual/entrada-direta` — desligar

- **Faz**: apaga os dois hashes. A sessão continua. **204**.

### `POST /api/app/entrar` — entrar pelo segredo

- **Quem**: público. `@limiter.limit("10 per minute")`.
- **Corpo**: `{ "segredo": "…" }`
- **Faz**: acha a linha pelo hash do segredo vigente (ou do anterior, dentro de 10 min). Confere: não
  revogada; `ultimo_uso_em` há menos de 90 dias; dono válido (equipe: `is_active` e `has_access`; artista:
  existe e não está bloqueado). Gera segredo novo (o apresentado vira o anterior). `session.clear()`, abre
  a sessão do dono (`login_user` ou `session["talent_id"]`), prende ao aparelho, `permanent = True`,
  `marca_para_recolher_cookie_orfao()`, atualiza `ultimo_uso_em`.
- **200**: `{ "lado": "sistema"|"portal", "segredo": "<novo>", "perfil": { … } }` — `perfil` é o mesmo
  JSON de `/api/auth/me` ou de `/api/portal/auth/me`.
- **401** `{ "error": { "message": "Entre com a sua senha." } }` para **toda** recusa: segredo
  desconhecido, vencido, revogado, dono sem acesso. Sem sessão aberta.
- **Reuso**: segredo anterior apresentado depois dos 10 minutos revoga a linha (`reuso`) e responde o
  mesmo 401.
- **429**: limite de tentativas.

### `DELETE /api/app/aparelhos/atual` — sair deste celular

- **Quem**: sessão presa a um aparelho. Sem sessão: 204 mesmo assim (sair nunca falha).
- **Faz**: revoga a linha (`saiu`), apaga o identificador de aviso, encerra a sessão dos dois tipos.
- **204**.

### Conferência por requisição (`app/app_celular/sessao.py`, `before_request`)

Só age quando o cookie traz `app_aparelho`. Lê a linha pela chave primária. Linha inexistente, revogada,
vencida, ou cujo dono não é o da sessão: `session.clear()` e a requisição segue sem sessão (os gates
respondem 401). Linha válida com `ultimo_uso_em` há mais de 60 minutos: atualiza. Nunca levanta: falha na
conferência registra no log e trata como sessão inválida.

### Quem revoga, fora destes endpoints

| Fato | Onde | O que revoga |
|---|---|---|
| Superadmin redefine a senha de um usuário | `app/admin/user_ops.py` | todos os aparelhos do usuário (`senha`) |
| Usuário desativado ou sem acesso | conferência por requisição e na troca | nada a gravar: a conferência recusa |
| Usuário excluído | `ON DELETE CASCADE` | as linhas somem |
| Artista troca a própria senha | `app/talent_portal/portal_account_ops.py` | todos **menos** o aparelho da sessão (`senha`) |
| Artista redefine a senha pelo link do e-mail | idem | todos (`senha`) |
| Artista pede a exclusão da conta | `app/app_celular/exclusao_ops.py` | todos (`exclusao`) |

## 2. Avisos

### `PUT /api/app/aparelhos/atual/avisos` — ligar, renovar ou desligar

- **Quem**: sessão presa a um aparelho. 401 / 409 como acima.
- **Corpo**: `{ "token": "…", "tipo": "fcm" }` para ligar ou renovar; `{ "token": null }` para desligar.
- **Faz**: grava o identificador e o carimbo; se outra linha tinha o mesmo identificador, tira de lá.
- **200**: `{ "avisos": true|false, "configurado": true|false }` — `configurado` falso quando o servidor
  está sem a credencial do serviço de avisos (o app mostra "Os avisos ainda não foram configurados").
- **400**: token vazio ou maior que 4096, tipo fora da lista.

### Entrega (`app/push/`)

- `Aviso` não muda de forma. Público novo: `K.PUBLICO_PORTAL`.
- `push_ops.despachar(user_ids, aviso)` e `despachar_varios` continuam com a mesma assinatura; a entrega
  passa a incluir os aparelhos do app dos mesmos usuários, depois do mesmo filtro de público.
- Novo: `push_ops.despachar_para_artistas(talent_ids, aviso)`, só para o público `portal`.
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
  vai.
- Trava: `WEB_PUSH_SUPPRESS` (a mesma da 332) impede os dois canais. Sem `FCM_CREDENCIAIS_ARQUIVO`, o canal
  do app fica desligado e o Web Push segue.

### Avisos do artista

| Fato | Título | Corpo | Link | Tag |
|---|---|---|---|---|
| Convite novo | "Novo convite" | "Você tem um convite para responder." | `/portal/convites` | `convite-<role_id>` |
| Evento mudou | "Evento alterado" | "Um evento da sua agenda mudou. Toque para ver." | `/portal/agenda` | `evento-<event_id>` |
| Removido da escala | "Escala atualizada" | "Você não está mais escalado em um evento." | `/portal/agenda` | `evento-<event_id>` |

Textos finais passam pelo Princípio XV (portal: cordial). Nenhum leva valor, CPF, cliente, nome do evento
nem endereço.

## 3. Exclusão de conta (Entrega 3)

### `POST /api/portal/conta/excluir`

- **Quem**: artista logado. **Corpo**: `{ "senha": "…" }`.
- **Faz**: confere a senha; marca `acesso_bloqueado_em`; revoga os aparelhos; grava o pedido (`app`, prazo
  de 30 dias); limpa a sessão.
- **200**: `{ "prazo_em": "2027-01-11" }`. **400** com `fields.senha` se a senha não confere; nada muda.

### `POST /api/conta/pedido-de-exclusao`

- **Quem**: qualquer usuário da equipe logado, para a própria conta. Sem corpo.
- **200**: `{ "prazo_em": "…" }`. Repetir devolve o pedido aberto, sem criar outro. O acesso continua.

### `POST /api/publico/pedido-de-exclusao`

- **Quem**: público. `@limiter.limit("5 per minute")`. **Corpo**: `{ "identificacao": "CPF ou e-mail" }`.
- **200** sempre com o mesmo corpo `{ "recebido": true }`, exista a conta ou não. Não bloqueia acesso
  nenhum (qualquer um pode digitar o CPF de outra pessoa): só cria o pedido para o Superadmin conferir.

### `GET /api/admin/pedidos-de-exclusao` e `POST /api/admin/pedidos-de-exclusao/<id>/concluir` | `/recusar`

- **Quem**: só SUPERADMIN real (`_require_real_superadmin`; "Ver como" não conta). Outro papel: 403.
- `concluir` roda a limpeza definida na Entrega 3; `recusar` exige `motivo`.

## 4. Contrato entre a casca e as SPAs (`@manto/nativo`)

| O quê | Onde | Valor |
|---|---|---|
| Identificação da casca | `navigator.userAgent` | termina com `MantoApp/<versão>` |
| Lado lembrado | `Preferences["manto.lado"]` | `sistema`, `portal` ou ausente |
| Entrada direta ligada | `Preferences["manto.entrada_direta"]` | `"1"` ou ausente |
| Id da instalação | `Preferences["manto.instalacao_id"]` | UUID gerado pela casca |
| Oferta já feita | `Preferences["manto.oferta_feita"]` | `"1"` depois de a pessoa aceitar ou recusar |
| Segredo | cofre do plugin de biometria, servidor `mantoproducoes.app` | só o segredo |
| Destravado neste processo | `sessionStorage["manto.destravado"]` | carimbo de hora |
| Endereço da casca | constante | `https://localhost/` (Android), `capacitor://localhost/` (iPhone) |

Funções públicas do pacote (todas seguras fora do app: devolvem falso ou caem no comportamento do
navegador):

```ts
noApp(): boolean
versaoDaCasca(): string | null
temPlugin(nome: string): boolean
prepararAbertura(): Promise<"segue" | "travado">     // usada no main.tsx antes de desenhar
destravar(): Promise<ResultadoDaEntrada>              // conferência + POST /api/app/entrar
aposLogin(lado: "sistema" | "portal"): Promise<void>  // registra o aparelho; oferece a entrada direta
ligarEntradaDireta(): Promise<boolean>
sairDoApp(): Promise<void>                            // revoga, limpa o cofre e volta para a casca
voltarParaACasca(): void
abrirFora(url: string): Promise<void>
baixarOuCompartilhar(blob: Blob, nome: string): Promise<void>
ligarAvisos(): Promise<EstadoDosAvisos>
aoTocarNoAviso(navegar: (link: string) => void): () => void
```

A casca (`mobile/src`) usa as mesmas chaves de `Preferences`. Ela nunca lê o segredo.
