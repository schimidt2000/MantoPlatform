# Modelo de dados — 386 (app de celular)

Migration à mão: `migrations/versions/f386a1b2c3d4_app_celular.py`, `down_revision = "f383a1b2c3d4"` (o
head de hoje; conferir `flask db heads` de novo antes do merge, porque a 371 e a 380 têm migration em
branch). Aditiva: duas tabelas novas, vazias, e uma coluna nula em `talents`. O `downgrade` derruba as
duas tabelas e a coluna; nada existente perde dado. Não cria `UNIQUE` em tabela existente, então não cai
na regra do ensaio em banco descartável.

Horários em UTC ingênuo (`agora_utc()` de `app/conversas/relogio.py`), como `push_assinaturas`.

## 1. `app_aparelhos` (modelo `AppAparelho`)

Um login com senha feito no aplicativo: a instalação, ligada a uma conta. Nasce dentro do próprio pedido
de login (campo `aparelho`) e nunca é reaproveitada: outro login com senha na mesma instalação revoga a
linha e cria outra. Serve às três coisas: sessão presa ao aparelho, entrada direta e avisos.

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
| `segredo_anterior_hash` | String(64), nulo | o segredo que acabou de ser trocado; serve para reconhecer a troca repetida e a cópia |
| `segredo_trocado_em` | DateTime, nulo | quando o vigente nasceu (só registro; nenhuma regra depende de relógio) |
| `aviso_token` | Text, nulo | identificador de aviso do aparelho; nulo = avisos desligados |
| `aviso_tipo` | String(10), nulo | `fcm` (único valor hoje) |
| `aviso_token_em` | DateTime, nulo | última vez que o app confirmou o identificador |
| `ultimo_aviso_em` | DateTime, nulo | última entrega aceita |
| `criado_em` | DateTime, não nulo | |
| `ultimo_uso_em` | DateTime, não nulo | atualizado no máximo uma vez por hora; a validade de 90 dias conta daqui |
| `revogado_em` | DateTime, nulo | nulo = vale |
| `revogado_motivo` | String(20), nulo | `saiu`, `senha`, `desativado`, `exclusao`, `reuso`, `novo_login` |

Restrições e índices:

- `CHECK ((user_id IS NULL) <> (talent_id IS NULL))`: exatamente um dono.
- `UNIQUE (instalacao_id) WHERE revogado_em IS NULL`: uma conta por instalação por vez. É também o que
  decide dois logins simultâneos da mesma instalação.
- `UNIQUE (segredo_hash) WHERE segredo_hash IS NOT NULL` e índice em `segredo_anterior_hash`: a troca acha
  a linha pelo hash.
- `UNIQUE (aviso_token) WHERE aviso_token IS NOT NULL`: o identificador é de um aparelho só; registrado
  por outra linha, sai da antiga.
- Índices em `user_id` e em `talent_id`.

Estados:

```text
login com senha ──▶ registrado (sem segredo) ──liga (senha recente)──▶ com segredo ──troca a cada abertura──▶ com segredo
                            │                                              │
                            └──────── sair / senha / exclusão / reuso / novo login ────────▶ revogado
```

A troca, sem relógio (`A` = o segredo apresentado, `N` = o próximo, gerado pelo app):

```sql
UPDATE app_aparelhos
   SET segredo_anterior_hash = segredo_hash, segredo_hash = :h_n, segredo_trocado_em = :agora
 WHERE segredo_hash = :h_a AND revogado_em IS NULL AND ultimo_uso_em >= :limite_90_dias
```

| Resultado | Leitura | O que acontece |
|---|---|---|
| 1 linha | troca normal | entra |
| 0 linhas; existe linha ativa com `anterior = h(A)` e `vigente = h(N)` | a mesma troca repetida (resposta perdida, pedido duplicado) | entra, sem gravar |
| 0 linhas; existe linha ativa com `anterior = h(A)` e outro vigente | `A` já foi trocado por outro: cópia | revoga (`reuso`), 401 |
| resto | segredo desconhecido, vencido ou revogado | 401 |

Linha revogada nunca volta. Vencida (`ultimo_uso_em` há mais de 90 dias) é tratada como revogada na
conferência, sem gravar nada. Desativar um usuário pela tela de Usuários revoga os aparelhos dele
(`desativado`); além disso, a conferência recusa todo usuário inativo ou sem acesso, por onde quer que ele
tenha ficado assim. Limpeza de linhas revogadas há mais de 180 dias: dívida, não faz falta agora.

O lado (Sistema ou Portal) não é coluna: sai de qual dos dois donos está preenchido.

## 2. `pedidos_de_exclusao` (modelo `PedidoDeExclusao`)

| Coluna | Tipo | Regra |
|---|---|---|
| `id` | Integer PK | |
| `talent_id` | Integer FK `talents.id` `ON DELETE SET NULL`, nulo | quando o pedido é de um artista identificado |
| `user_id` | Integer FK `users.id` `ON DELETE SET NULL`, nulo | quando é de alguém da equipe |
| `nome` | String(160), nulo | nome na hora do pedido (sobrevive à limpeza da ficha) |
| `identificacao` | String(160), nulo | o que foi digitado na página pública, normalizado: CPF só com dígitos, e-mail em minúsculas |
| `origem` | String(10), não nulo | `app` ou `pagina` |
| `situacao` | String(12), não nulo | `aberto`, `concluido`, `recusado` |
| `motivo_recusa` | String(300), nulo | obrigatório quando `recusado` |
| `criado_em` | DateTime, não nulo | |
| `prazo_em` | DateTime, não nulo | `criado_em` + 30 dias (`K.PRAZO_DA_EXCLUSAO_DIAS`) |
| `concluido_em` | DateTime, nulo | |
| `concluido_por_id` | Integer FK `users.id` `ON DELETE SET NULL`, nulo | |

- `UNIQUE (talent_id) WHERE situacao = 'aberto' AND talent_id IS NOT NULL` e o mesmo para `user_id`:
  pedido repetido não cria outra linha.
- `UNIQUE (identificacao) WHERE situacao = 'aberto' AND origem = 'pagina'`: a página pública não repete
  pedido aberto com a mesma identificação.
- Pedido da página pública **nunca** nasce ligado a uma ficha, exista a conta ou não: fica só com
  `identificacao`. O Superadmin confere e liga à ficha certa, ou recusa com motivo. Só pedido com dono
  pode ser concluído.
- Recusar um pedido de artista limpa `talents.acesso_bloqueado_em`.

## 3. `talents.acesso_bloqueado_em`

DateTime nulo. Preenchido quando o artista pede a exclusão da conta pelo app (nunca pela página pública).
`current_talent()` (`app/api/portal_auth.py`) e o login do Portal passam a recusar artista com a coluna
preenchida, o que derruba também as sessões de navegador (hoje não há como derrubar a sessão de um
artista). `/portal/photo` (`app/talent_portal/routes.py`) lia o `talent_id` direto do cookie e passa a usar
`current_talent()`. A coluna e a recusa entram na Entrega 1, porque a conferência por requisição depende
delas; quem a preenche é a Entrega 3.

O que a conclusão da exclusão apaga, torna anônimo e guarda está na seção 5 (Entrega 3).

## 4. O que não muda

- `push_assinaturas` (Web Push, 332): fica como está. A entrega passa a ler as duas tabelas.
- `notifications` (sino, 272): não é tocada.
- `users`: nenhuma coluna nova. A conferência usa `is_active` e `has_access`, que já existem.
- O cookie de sessão: mesmo nome e mesmos atributos. Ganha três chaves:

| Chave | Quem grava | Para quê |
|---|---|---|
| `senha_em` | os dois logins com senha (app e navegador) | hora do login com senha; ligar a entrada direta exige menos de 10 minutos |
| `app_aparelho` | login com `aparelho` e `/api/app/entrar` | id da linha; é o que prende a sessão ao aparelho |
| `app_em` | os mesmos | hora da última conferência; com a entrada direta ligada, vale 12 horas |

  As sessões do app são `permanent = True`. Os horários vão como inteiro (segundos desde 1970).

## 5. O que a conclusão da exclusão faz (Entrega 3)

Premissa da decisão b, ainda sem o parecer do contador ou do advogado: guarda-se o que prova um pagamento
e o que a lei trabalhista manda guardar; o resto sai. A lista mora num lugar só, `exclusao_ops.py`
(`_CAMPOS_DO_ARTISTA_APAGADOS`), para mudar sem caçar pelo código.

**Artista** (`talents` e o que aponta para a ficha):

| Fica | Sai |
|---|---|
| `full_name`, `cpf`, `is_foreigner`: quem recebeu | `artistic_name`, `phone`, `email_contact` e os campos de verificação de e-mail |
| `pix_key`, `pix_key_secondary`, `pix_key_type`: o que a Manto ainda deve continua sendo pago | `birth_date`, `gender`, `race`, `languages`, `skills`, `tags`, medidas e tamanhos |
| `terms_accepted_at`: prova do aceite | `rg`, passaporte e visto, CNH (arquivo e validade), carro |
| vagas (`event_roles`) com cachê e situação de pagamento, alterações e diferenças de cachê, horas extras, elenco de cancelamento | fotos (`photo_face_path`, `photo_full_path`, `doc_photo_path`) e a galeria (`talent_media`): linha e arquivo |
| `created_at`, `source` | `notes`, `warning_level`, `worked_before`, `how_found_us` |
| | senha e tokens de redefinição; `email_bounces`; `app_aparelhos` |

- Avaliações: a nota fica (entra nas médias); o comentário escrito pelo artista sai, e a avaliação feita
  sobre ele perde o vínculo (`subject_talent_id = NULL`) e o comentário.
- `virtual_campaigns.talent_id = NULL`: a automação deixa de pré-escalar a pessoa.
- `status = 'excluido'`: some das listas de Talentos e do escalar, que filtram `active` e `pending`.
  `acesso_bloqueado_em` fica preenchido (o pedido ligado pela página também bloqueia ao concluir).
- Os arquivos saem do disco depois do `commit`, um a um; arquivo que falha fica para a varredura de mídia
  órfã (`flask midia-orfa`), e a linha já não aponta para ele.

**Equipe** (`users`): `is_active = false`, `has_access = false`, senha e e-mail apagados (o e-mail fica livre
para outra conta), `birth_date` e `profile_photo` (linha e arquivo) apagados, aparelhos e assinaturas de aviso
do navegador apagados. Ficam o nome, a chave Pix, os papéis, comissões, salários e o ponto (jornada,
marcações, ausências e férias são registro trabalhista).

**Quem conclui**: só o Superadmin real, e nunca o próprio pedido (sem outro Superadmin, a conta dele não
sai pelo sistema: evita trancar a empresa fora). Pedido sem dono (da página, ainda não ligado) não
conclui: 409.

## Constantes (`app/app_celular/constantes.py`)

`ENTRADA_DIRETA_DIAS = 90`, `SENHA_RECENTE_MIN = 10`, `SESSAO_DESTRAVADA_HORAS = 12`,
`INTERVALO_DO_ULTIMO_USO_MIN = 60`, `PRAZO_DA_EXCLUSAO_DIAS = 30`, `PLATAFORMAS = ("android", "ios")`, os
motivos de revogação, as chaves de sessão (`CHAVE_DO_APARELHO = "app_aparelho"`, `CHAVE_DA_CONFERENCIA =
"app_em"`, `CHAVE_DA_SENHA = "senha_em"`) e os textos de erro (Princípio XV).
