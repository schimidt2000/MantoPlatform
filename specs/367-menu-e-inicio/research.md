# Research — 367 Menu e Início

## R1. Onde desenhar as abas das páginas irmãs

- **Decisão**: no shell. `AppShell` pergunta a `navigation.tsx` "esta página pertence a um item com
  abas?" (`abasDaPagina(user, pathname)`) e desenha `<AbasDoModulo>` acima do `<Outlet/>`.
- **Por quê**: zero página editada, zero rota mudada, uma fonte para "quem é irmã de quem". É a
  generalização do que a 225f fez à mão em "Produção e Compras" (um item, recorte por aba, aba no
  endereço).
- **Alternativas**: (a) `<Tabs>` do `@manto/ui` em cada página — 30 edições e a regra de papel
  duplicada; (b) rotas aninhadas com layout por módulo — mexe em `App.tsx` inteiro na noite do lote.
- **Limite aceito**: a barra fica acima do `PageHeader` da página (o título vem depois das abas).
  Em página de detalhe não há barra.

## R2. Visibilidade: como garantir que ninguém perde nem ganha página

- **Decisão**: cada aba carrega a mesma função `isVisible` do item de antes; o item agregador é
  visível se alguma aba é. O `verify_367.py` compara, pessoa a pessoa, o conjunto de endereços do
  menu de antes (arquivo lido do git no commit-base) com o do menu novo.
- **Por quê**: a regra de papel do menu tem 40 linhas espalhadas; conferir no olho não escala.
- **Achado**: "Pós-evento" e "Aniversários" (Clientes) dependem de `flags.pode_editar_base`, que só
  a API de clientes devolve. O menu não tem esse sinal, então as duas seguem como atalhos da página
  (constituição: RBAC nunca é decidido no cliente). "Parceiros" e "Avaliações" têm o mesmo gate do
  item Clientes e viram abas.
- **Achado**: "Cancelamentos" existia duas vezes (Financeiro para o Financeiro, Sistema para o
  Superadmin). Vira um item, no Financeiro, visível a `FINANCEIRO` ou `SUPERADMIN` — a união exata
  das duas regras.
- **Achado**: "Gastos Extras" estava no topo para toda a equipe. Vai para Financeiro › Gastos; quem
  não é do Financeiro vê o item "Gastos" abrindo direto os extras, sem abas.

## R3. Grupos recolhíveis e o espaço da busca no `AppLayout`

- **Decisão**: `NavSectionData` ganha `collapsible?: boolean`; `AppLayout` ganha
  `collapseStorageKey?: string` (liga a lembrança) e `navHeader?: (onNavigate) => ReactNode`
  (espaço fixo acima dos grupos, fora da rolagem). O grupo com item ativo é desenhado aberto mesmo
  se estiver guardado como recolhido.
- **Por quê**: o pacote continua sem conhecer router, papel ou busca; o app decide o que pôr no
  espaço. Tudo opcional: os outros usos de `AppLayout` não mudam.
- **Alternativa**: estado dos grupos no `AppShell` — rejeitada: o `AppLayout` desenha a navegação
  duas vezes (sidebar e gaveta) e já é ele que guarda o estado da gaveta.
- **Armazenamento**: `localStorage["manto.menu.recolhidos.<id>"]`, lista de rótulos. Leitura e
  escrita em `try/catch` (aba anônima, armazenamento bloqueado): sem ele, tudo nasce aberto.

## R4. Busca "Ir para…"

- **Decisão**: campo controlado no `AppShell`. Com texto, as seções passadas ao `AppLayout` viram
  uma só ("Resultados"), com itens e abas achatados ("Orçamentos › Histórico"). Comparação por
  `normalize("NFD")` sem diacríticos, minúscula, `includes`. Enter abre o primeiro; Esc limpa.
  Ctrl+K / ⌘K foca o campo visível.
- **Por quê**: reaproveita o desenho de item do `AppLayout` e o fechamento da gaveta ao navegar; não
  cria diálogo novo (a regra de elevação do shell fica igual).
- **Alternativa**: paleta de comandos em `Dialog` (cmdk) — dependência nova e mais uma camada
  flutuante; fica como dívida se a equipe pedir busca de registros (cliente, evento).

## R5. Início: moldura nova, conteúdo igual

- **Decisão**: `computeSectionStats` continua sendo a fonte dos números. Um módulo puro
  (`lib/filasDoInicio.ts`) ordena as filas em três faixas e escolhe a padrão. `DashboardPage`
  desenha `<ListaDeFilas>` à esquerda e, à direita, só o painel da fila escolhida, com
  `SectorPanel fixo` (cabeçalho sem botão de recolher).
- **Por quê**: os painéis (`PainelCobrancas`, `EnsaioPanel`, `FormulariosPanel`…) têm ações e regras
  delicadas (299, 317, 323); trocar a moldura sem tocar o conteúdo é o que cabe com segurança.
- **Entradas novas na lista** (hoje sem cartão): `cancelados` (cancelados a avisar), `pix_conferir`,
  `pix_sem_comprovante`; e, sob "Consultar", `desempenho` e `dispensados` (Superadmin).
  - `pix_conferir` e `pix_sem_comprovante` contam como pendência, sem urgência (como a cor de hoje:
    amarelo e cinza). Não entram na soma "N pendências no total", que continua a de antes (FR-025).
  - `cancelados` conta como pendência sem urgência, também fora da soma (não somava).
- **Endereço**: `?fila=<chave>` via `useSearchParams`. Trocar de fila usa `replace` (convenção da
  320: aba e filtro não empilham histórico); entrar numa fila sem haver `?fila=` (o caso do
  celular, que parte da lista) empilha, para o "voltar" do aparelho devolver à lista. A abertura
  padrão do computador não escreve no endereço.
- **Celular**: mesma árvore; classes `hidden lg:block` escondem a fila quando não há `?fila=` e a
  lista quando há. "Filas" (voltar) limpa o parâmetro.
- **Alternativa rejeitada**: fila única por urgência (opção B) — cada setor mede urgência de um
  jeito; fora de escopo.

## R6. Verify sem banco

- **Decisão**: `verify_367.py` (Python, como manda a constituição) escreve dois arquivos
  temporários em `frontend/apps/internal/.verify_367/` (o menu de antes, tirado de
  `git show c46ce20a:…/navigation.tsx`, e um ponto de entrada), empacota com
  `frontend/node_modules/.bin/esbuild --bundle --platform=node --format=esm` e roda no Node, que
  devolve JSON. As asserções ficam no Python. A pasta temporária é apagada no `finally`.
- **Por quê**: não há vitest nem tsx no projeto; o esbuild já vem com o Vite. O commit-base é um SHA
  fixo que segue existindo depois do merge.
- **Cenário que deve falhar**: Casting procurando "Painel financeiro" na busca devolve vazio; e uma
  mutação no próprio verify (tirar um endereço do conjunto novo) tem de acusar perda.
