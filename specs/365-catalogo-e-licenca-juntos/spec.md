# Feature 365 — Catálogo e licença na mesma tela, mais rápida; fotos perdidas recuperadas

**Branch**: `365-catalogo-e-licenca-juntos` (da `main`) · **Created**: 2026-11-27 · **Status**: Pronta na branch (verify 13/13) ·
**Migration**: nenhuma · **Nível**: 1 (dois domínios: catálogo e marketing; endpoints novos; tela reorganizada)

**Input**: pedido do dono, depois da gravação da 364: "Investigue [os 191 personagens antigos com foto
quebrada] e também preciso que integre e otimize a tela de gerenciamento de catálogo. Veja também a
integração com a página onde classificamos licenciados ou não. Faz sentido esse controle ser junto, não em
menus separados."

## O pedido, nas palavras do dono *(obrigatório)*

Hoje quem cuida do catálogo abre duas telas em dois menus: "Gerenciar catálogo" (Comercial) para produto,
elenco e ficha, e "Temas e licença" (Marketing) para dizer se o tema é autoral ou licenciado e se pode ir
para anúncio. As duas falam do mesmo produto (`catalog_items`). O dono quer um lugar só.

A tela do catálogo também ficou pesada: baixa os 458 produtos com todo o elenco a cada abertura e a cada
filtro (o elenco quase triplicou com a 364: 1.580 personagens), e a ação em lote dispara uma requisição
por produto, cada uma recarregando a lista inteira.

E há 191 personagens antigos (criados de 5 a 21/08/2026) com foto quebrada na vitrine.

## O que a investigação das 191 fotos achou

- **Causa**: as fotos estavam no volume do Railway, perdido no banimento de 28/08/2026. A recuperação
  daquela época listou 240 fotos de personagem "sem fonte externa" (`recuperacao/PENDENCIAS_RECUPERACAO.txt`).
  De lá para cá 49 foram reenviadas à mão; sobraram 191, em 77 temas.
- **Não há cópia**: nenhum dos 191 arquivos existe no PC do dono, na pasta de recuperação nem nos backups.
- **Dá para refazer**: os 77 temas têm galeria no ar (493 fotos). A mesma leitura que serviu à 360 acha
  cada personagem na galeria do próprio tema e propõe o recorte.

## Clarifications

### Session 2026-11-27

- Q: Quem é só Marketing (sem Superadmin) passa a ver o gerenciador inteiro? → A: Não. Vê a mesma lista de
  licença, sem as ações de produto. Ninguém ganha nem perde permissão (decidido por default; o dono pode rever).
- Q: A regra da licença muda? → A: Não. Continua em `comando_ops` (autoral sai liberado; licenciado só o
  Superadmin libera; não classificado nunca vai para anúncio). O catálogo só mostra e chama.
- Q: A foto recuperada passa por conferência antes de entrar? → A: Entra só leitura de confiança alta ou
  média; palpite não entra. O que não for recuperado fica **sem foto** (o endereço quebrado é limpo), para
  aparecer no filtro "Sem foto". Nada roda em produção sem o dono mandar publicar e acionar o botão.
- Q: Foto reenviada à mão depois da leitura é trocada? → A: Nunca. Só se mexe em personagem cuja foto
  atual não existe no disco.

## Cenários e Verificação *(obrigatório)*

### História 1 — Licença dentro do catálogo (P1)

O Superadmin abre "Gerenciar catálogo". Cada produto mostra se é autoral, licenciado ou não classificado e
se está liberado para anúncio. Ele filtra por licença, marca a origem de um produto ou de vários de uma
vez, e tem a visão "Licença" para classificar em série e confirmar as sugestões da rotina. O menu
"Temas e licença" deixa de existir para ele; o endereço antigo leva à visão nova.

**Verificação**: cenários 1 a 4 do `verify_365.py`; tela a 390 px.

1. **Dado** um produto licenciado, **Quando** a lista é pedida com `licenca=licenciado`, **Então** ele vem
   e um autoral não vem.
2. **Dado** três produtos escolhidos, **Quando** o lote marca "autoral", **Então** os três ficam autorais e
   liberados, com quem marcou e quando.
3. **Dado** um usuário só Marketing, **Quando** tenta liberar um licenciado em lote, **Então** recebe 403 e
   nada muda.

### História 2 — A tela abre e responde rápido (P1)

A visão Cards vem em páginas de 60, com o total e o termômetro de fichas calculados no servidor. Inativar
ou excluir vários produtos (ou personagens) é uma requisição só. "Inativar selecionados" inativa; hoje
ele inverte, e um produto já inativo voltava a ficar ativo.

**Verificação**: cenários 5 a 8.

1. **Dado** `pagina=1`, **Quando** a lista é pedida, **Então** vêm no máximo 60 produtos, o total e o
   número de páginas; sem `pagina`, vem tudo (Árvore e Personagens seguem como estão).
2. **Dado** um produto ativo e um inativo no lote "inativar", **Então** os dois terminam inativos.

### História 3 — Fotos perdidas recuperadas (P2)

Na visão Personagens aparece o aviso "N personagens antigos estão com a foto perdida" com o botão
"Recuperar fotos". Ao acionar, cada personagem com leitura confiável ganha a foto recortada da galeria do
tema; os demais ficam sem foto. O filtro "Sem foto" e "Sem ficha" mostra o que falta.

**Verificação**: cenários 9 a 11.

1. **Dado** um personagem cuja foto não existe no disco e com leitura, **Quando** a recuperação roda,
   **Então** ele ganha arquivo novo recortado.
2. **Dado** um personagem cuja foto existe no disco, **Então** ele não é tocado, com ou sem leitura.
3. **Dado** um personagem sem foto no disco e sem leitura confiável, **Então** fica sem foto.

### Casos de borda

- Lote com id que não existe: ignorado e contado.
- Lote vazio ou ação desconhecida: 400.
- Excluir em lote: uma transação; falha desfaz tudo.
- Recuperar duas vezes: a segunda não acha nada a fazer.
- Marketing sem Superadmin em `/admin/catalogo`: vê só a visão Licença.

## Requisitos *(obrigatório)*

- **FR-001**: A lista do catálogo DEVE trazer, por produto, origem da licença, liberado para anúncio e a
  sugestão da rotina, e aceitar os filtros `licenca`, `anuncio` e `sugestao`.
- **FR-002**: A lista DEVE paginar quando `pagina` é enviado (60 por página), devolvendo total, páginas e
  os totais de fichas e de licença do recorte inteiro.
- **FR-003**: DEVE existir lote de produtos (`inativar`, `ativar`, `excluir`) e de personagens (`inativar`,
  `excluir`), uma requisição por lote. Só Superadmin.
- **FR-004**: DEVE existir lote de licença (marcar a origem de vários temas), com as mesmas regras de
  `marcar_licenca`. Marketing e Superadmin.
- **FR-005**: A lista de licença NÃO PODE fazer uma consulta por tema (capa e autor carregados juntos), e a
  busca espera a pessoa parar de digitar.
- **FR-006**: O gerenciador DEVE ter a visão "Licença"; o menu "Temas e licença" some para o Superadmin e
  `/marketing/temas` leva à visão. Quem é só Marketing mantém o item, que abre a mesma lista.
- **FR-007**: A visão Personagens DEVE filtrar por "Sem foto" e "Sem ficha".
- **FR-008**: A recuperação DEVE gravar foto só em personagem cuja foto atual não existe no disco, a partir
  do arquivo versionado da leitura, e limpar o endereço quebrado dos demais. Só Superadmin.
- **FR-009**: Nenhuma regra de licença muda; nenhuma permissão muda.

### RBAC

- `GET /api/admin/catalogo` — SUPERADMIN (inalterado; campos e filtros novos)
- `POST /api/admin/catalogo/lote` — SUPERADMIN
- `POST /api/admin/catalogo/personagens/lote` — SUPERADMIN
- `POST /api/marketing/temas-licenca/lote` — MARKETING, SUPERADMIN (liberar licenciado: só SUPERADMIN)
- `GET /api/admin/catalogo/personagens/fotos-perdidas` — SUPERADMIN
- `POST /api/admin/catalogo/personagens/recuperar-fotos` — SUPERADMIN

## Verificação (`verify_365.py`) *(obrigatório — Princípio VIII)*

Contra o espelho `manto_364` (dump de produção de 26/11; exceção ao `manto_local` registrada no plano).

| # | Cenário | O que prova | Deve falhar? |
|---|---|---|---|
| 1 | Lista traz a licença de cada produto | FR-001 | não |
| 2 | Filtros `licenca`, `anuncio`, `sugestao` | batem com SQL independente | não |
| 3 | Lote de licença: autoral em três temas | origem, liberado, autor e data gravados | não |
| 4 | Marketing libera licenciado em lote | 403 `so_superadmin`, nada muda | **sim** |
| 5 | Paginação | 60 por página, total e páginas; sem `pagina` vem tudo | não |
| 6 | Totais do recorte | fichas e licença batem com SQL | não |
| 7 | Lote de produtos: inativar não inverte; excluir | estado final por conexão separada | não |
| 8 | Lote de personagens: inativar e excluir | idem | não |
| 9 | Recuperar foto de personagem com foto perdida | arquivo novo, proporção do recorte | não |
| 10 | Foto que existe no disco; perdida sem leitura | a primeira intacta; a segunda fica sem foto | não |
| 11 | Recuperar de novo | nada a fazer | não |
| 12 | Comercial e sem login nos lotes e na recuperação | 403 e 401, nada muda | **sim** |
| 13 | Limpeza | tudo desfeito | — |

Conferência de tela: `/admin/catalogo` nas visões Cards e Licença e Personagens, a 390 px.

## Critérios de sucesso

- **SC-001**: Classificar a licença e cuidar do produto acontecem na mesma tela, num menu só.
- **SC-002**: A abertura da visão Cards baixa uma página, não o catálogo inteiro.
- **SC-003**: Depois da recuperação, nenhum personagem aponta para foto que não existe.

## Fora de escopo

- Paginar Árvore e Personagens (precisam da lista inteira para "mover" e "usar em outro tema").
- Trocar a regra da licença ou quem pode liberar.
- Criar fichas de figurino; conferir as fotos recuperadas uma a uma em tela própria.
- Recuperar as 120 fotos de galeria perdidas na mesma época (sem fonte).

## Docs a atualizar

`docs/01` (§3.10, §4.3), `docs/02` (gerenciador e marketing), `docs/03` (entrada), `docs/04` (catálogo e
marketing), `docs/05` (baixa da 247; dívidas novas).
