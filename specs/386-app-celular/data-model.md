# Modelo de dados — 386 (app de celular)

Migration à mão: `migrations/versions/f386a1b2c3d4_app_celular.py`, `down_revision = "f383a1b2c3d4"` (o
head de hoje; conferir `flask db heads` de novo antes do merge, porque a 371 e a 380 têm migration em
branch). Aditiva: duas tabelas novas, vazias, e uma coluna nula em `talents`. O `downgrade` derruba as
duas tabelas e a coluna; nada existente perde dado. Não cria `UNIQUE` em tabela existente, então não cai
na regra do ensaio em banco descartável.

Horários em UTC ingênuo (`agora_utc()` de `app/conversas/relogio.py`), como `push_assinaturas`.

## 1. `app_aparelhos` (modelo `AppAparelho`)

Uma instalação do aplicativo num celular, ligada a uma conta. Serve às três coisas: sessão presa ao
aparelho, entrada direta e avisos.

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `user_id` | Integer FK `users.id` `ON DELETE CASCADE`, nulo | dono, quando é da equipe |
| `talent_id` | Integer FK `talents.id` `ON DELETE CASCADE`, nulo | dono, quando é artista |
| `instalacao_id` | String(64), não nulo | gerado pela casca na primeira abertura (UUID); identifica a instalação |
| `plataforma` | String(10), não nulo | `android` ou `ios` (`K.PLATAFORMAS`) |
| `nome` | String(120), nulo | modelo do aparelho, para a lista de pedidos de suporte |
| `versao_casca` | String(20), nulo | versão do app instalado (D18) |
| `segredo_hash` | String(64), nulo | SHA-256 em hexadecimal do segredo vigente; nulo = entrada direta desligada |
| `segredo_anterior_hash` | String(64), nulo | o segredo que acabou de ser trocado |
| `segredo_trocado_em` | DateTime, nulo | quando o vigente nasceu; o anterior vale 10 min a partir daqui |
| `aviso_token` | Text, nulo | identificador de aviso do aparelho; nulo = avisos desligados |
| `aviso_tipo` | String(10), nulo | `fcm` (único valor hoje) |
| `aviso_token_em` | DateTime, nulo | última vez que o app confirmou o identificador |
| `ultimo_aviso_em` | DateTime, nulo | última entrega aceita |
| `criado_em` | DateTime, não nulo | |
| `ultimo_uso_em` | DateTime, não nulo | atualizado no máximo uma vez por hora; a validade de 90 dias conta daqui |
| `revogado_em` | DateTime, nulo | nulo = vale |
| `revogado_motivo` | String(20), nulo | `saiu`, `senha`, `desativado`, `exclusao`, `reuso`, `troca_de_conta` |

Restrições e índices:

- `CHECK ((user_id IS NULL) <> (talent_id IS NULL))`: exatamente um dono.
- `UNIQUE (instalacao_id) WHERE revogado_em IS NULL`: uma conta por instalação por vez.
- `UNIQUE (segredo_hash)` e índice em `segredo_anterior_hash`: a troca acha a linha pelo hash.
- `UNIQUE (aviso_token) WHERE aviso_token IS NOT NULL`: o identificador é de um aparelho só; registrado
  por outra linha, sai da antiga.
- Índices em `user_id` e em `talent_id`.

Estados:

```text
registrado (sem segredo) ──liga a entrada direta──▶ com segredo ──troca a cada abertura──▶ com segredo
        │                                                │
        └────────────── sair / senha / desativado / exclusão / reuso / outra conta ──────▶ revogado
```

Linha revogada nunca volta. Vencida (`ultimo_uso_em` há mais de 90 dias) é tratada como revogada na
conferência, sem gravar nada. Limpeza de linhas revogadas há mais de 180 dias: dívida, não faz falta agora.

O lado (Sistema ou Portal) não é coluna: sai de qual dos dois donos está preenchido.

## 2. `pedidos_de_exclusao` (modelo `PedidoDeExclusao`)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `talent_id` | Integer FK `talents.id` `ON DELETE SET NULL`, nulo | quando o pedido é de um artista identificado |
| `user_id` | Integer FK `users.id` `ON DELETE SET NULL`, nulo | quando é de alguém da equipe |
| `nome` | String(160), nulo | nome na hora do pedido (sobrevive à limpeza da ficha) |
| `identificacao` | String(160), nulo | o que foi digitado na página pública (CPF ou e-mail) |
| `origem` | String(10), não nulo | `app` ou `pagina` |
| `situacao` | String(12), não nulo | `aberto`, `concluido`, `recusado` |
| `motivo_recusa` | String(300), nulo | obrigatório quando `recusado` |
| `criado_em` | DateTime, não nulo | |
| `prazo_em` | DateTime, não nulo | `criado_em` + 30 dias (`K.PRAZO_DA_EXCLUSAO_DIAS`) |
| `concluido_em` | DateTime, nulo | |
| `concluido_por_id` | Integer FK `users.id` `ON DELETE SET NULL`, nulo | |

- `UNIQUE (talent_id) WHERE situacao = 'aberto' AND talent_id IS NOT NULL` e o mesmo para `user_id`:
  pedido repetido não cria outra linha.
- Pedido da página pública sem conta correspondente fica só com `identificacao`; o Superadmin recusa com
  motivo ou liga à ficha certa.

## 3. `talents.acesso_bloqueado_em`

DateTime nulo. Preenchido quando o artista pede a exclusão da conta. `current_talent()`
(`app/api/portal_auth.py`) e o login do Portal passam a recusar artista com a coluna preenchida, o que
derruba também as sessões de navegador (hoje não há como derrubar a sessão de um artista).

O que a conclusão da exclusão apaga, torna anônimo e guarda na ficha do artista e nas tabelas ligadas a
ela é definido na Entrega 3, depois da confirmação do dono (premissa da spec); entra aqui como seção 5.

## 4. O que não muda

- `push_assinaturas` (Web Push, 332): fica como está. A entrega passa a ler as duas tabelas.
- `notifications` (sino, 272): não é tocada.
- `users`: nenhuma coluna nova. A conferência usa `is_active` e `has_access`, que já existem.
- O cookie de sessão: mesmo nome e mesmos atributos. Ganha a chave `app_aparelho` (o id da linha) nas
  sessões abertas pelo app, e `permanent = True` nelas.

## Constantes (`app/app_celular/constantes.py`)

`ENTRADA_DIRETA_DIAS = 90`, `JANELA_DO_SEGREDO_ANTERIOR_MIN = 10`, `INTERVALO_DO_ULTIMO_USO_MIN = 60`,
`PRAZO_DA_EXCLUSAO_DIAS = 30`, `PLATAFORMAS = ("android", "ios")`, os motivos de revogação, a chave de
sessão `CHAVE_DA_SESSAO = "app_aparelho"` e os textos de erro (Princípio XV).
