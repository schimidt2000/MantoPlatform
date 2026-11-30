# Plano de implementação: Menu lateral na ordem do fluxo e Início como caixa de entrada

**Branch**: `367-menu-e-inicio` | **Data**: 2026-11-30 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/367-menu-e-inicio/spec.md`

**Nota**: preenchido pelo `/speckit-plan`. A constituição (`.specify/memory/constitution.md`,
v3+) é lida em tempo de execução — o Constitution Check abaixo é o que ela cobra.

## Resumo

O menu do app interno passa de até 47 itens soltos para cinco grupos na ordem do trabalho, com
páginas irmãs reunidas num item que abre abas; ganha busca, grupos recolhíveis e o botão "Novo
evento". O Início deixa de ter cartões + painéis em duas colunas e vira lista de filas à esquerda e
uma fila aberta à direita.

Abordagem (detalhe em [research.md](./research.md)): a configuração declarativa de
`lib/navigation.tsx` ganha o nível "aba"; o **shell** (`AppShell`) desenha a barra de abas acima do
`<Outlet/>`, de modo que nenhuma das ~30 páginas é editada e nenhuma rota muda; o `AppLayout` do
`@manto/ui` ganha grupo recolhível e um espaço fixo acima dos grupos; o Início reusa o conteúdo dos
painéis e troca só a moldura.

## Contexto técnico

**Linguagem/Versão**: TypeScript + React 18 (Vite). Nenhum Python de produção.

**Dependências principais**: React Router (`NavLink`, `useSearchParams`), Tailwind, `@manto/ui`
(`AppLayout`, `Card`), Framer Motion, `lucide-react`. Nenhuma dependência nova.

**Armazenamento**: nenhum no servidor. `localStorage` do navegador para os grupos recolhidos
(chave por pessoa), com leitura e escrita protegidas por `try/catch`.

**Verificação**: `specs/367-menu-e-inicio/verify_367.py` empacota com o `esbuild` (já em
`frontend/node_modules`) o menu de antes (do git, commit-base `c46ce20a`) e o novo, e os executa no
Node para uma matriz de pessoas — sem banco, porque a feature não tem backend (ver Rastreamento de
complexidade); `cd frontend && npm run typecheck`; telas abertas no Browser pane em tela larga e
em 390×844.

**Plataforma-alvo**: app interno (`frontend/apps/internal`), computador e celular como app
instalado.

**Tipo de projeto**: SPA desacoplada; mudança só no frontend (deploy do `manto-frontend`, sem
queda).

**Metas de desempenho**: N/A (o menu é montado em memória; a busca filtra no máximo ~60 linhas).

**Restrições**: nenhuma rota muda; visibilidade idêntica à de antes por pessoa; 390 px sem rolagem
lateral; `useReducedMotion`; RBAC continua no servidor; o "Ver como" segue valendo no menu.

**Escala/escopo**: 0 tabelas, 0 endpoints; 3 arquivos de shell (`navigation.tsx`, `AppShell.tsx`,
`app-layout.tsx`), 2 componentes novos (`AbasDoModulo`, `ListaDeFilas`), 1 módulo puro novo
(`filasDoInicio.ts`), `DashboardPage.tsx`, `SectorPanel.tsx`, `ClientsListPage.tsx`; sai
`HomeOverview.tsx`.

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | reusa `AppLayout`, `SectorPanel`, `PageHeader`, os painéis (`PainelCobrancas`…), `LinhaDaHome`, `computeSectionStats`, as funções de visibilidade de `navigation.tsx` e o padrão "aba mora no endereço" (225f, 320) |
| II. Padrões de código | TS estrito; funções puras exportadas com JSDoc; constantes no topo; sem Python de produção (o verify passa no `ruff check`) |
| III. Camadas / API First | não toca API; a regra do menu fica num módulo só (`navigation.tsx`), o shell só desenha |
| IV. Não quebrar o que funciona | rotas intactas; `SectorPanel` ganha prop opcional (o Banco de Figurinos segue igual); `AppLayout` ganha props opcionais; paridade de menu provada por pessoa no verify |
| V. UI/UX com feedback | o Início mantém skeleton, erro e "Tentar novamente"; nenhuma ação nova |
| VI. Esteira (Nível 1) | esteira completa; mais de um domínio de tela (shell + Início + Clientes) |
| VII. Living Spec | spec antes do código; decisão de arquitetura vira nota em `docs/decisoes/` |
| VIII. Verify antes do núcleo | `verify_367.py` na fase Foundational; falha primeiro porque o menu novo ainda não exporta as funções; exceção ao "contra `manto_local`" justificada abaixo |
| IX. Dinheiro BRL | não cria valor; o que aparece continua vindo de `formatBRL` |
| X. Mobile-first público | não toca superfície pública; o interno é conferido em 390 px por decisão do dono |
| XI. Framer Motion | nenhuma animação nova: trocar de fila é instantâneo, como trocar de aba (os painéis ficam montados e só o escolhido aparece, para não perder o que a pessoa fez no outro); a entrada da página segue com o fade de antes e `useReducedMotion`; grupo recolhe sem animação de altura (lista longa) |
| XII. Combobox / Maps | não se aplica (a busca do menu filtra ~60 linhas locais, não é seleção de registro) |
| XIII. RBAC declarado | nenhum endpoint; a visibilidade repete as funções de hoje |
| XIV. Config / efeito externo | nenhuma env; nenhum efeito externo |
| XV. Texto por superfície | app interno: rótulos em caixa de frase ("Painel financeiro"), "Ir para…", "Nenhuma página encontrada.", "Tudo em dia ✓" (como o Início já dizia), "Tentar novamente"; termos de domínio preservados; quita a dívida 146 no que é menu |
| Stack | sem migration; sem Jinja; sem segredo |
| Operação e Deploy | só `frontend/`: deploy do `manto-frontend` sem queda; sobe no lote com a 363 (que reinicia o backend) |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/367-menu-e-inicio/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/menu-e-filas.md
├── checklists/
├── tasks.md
└── verify_367.py
```

### Código

```text
frontend/apps/internal/src/lib/navigation.tsx        # estrutura nova: grupo → item → aba; busca; abas da página
frontend/apps/internal/src/lib/filasDoInicio.ts      # NOVO, puro: ordem das filas e fila padrão
frontend/apps/internal/src/components/AppShell.tsx   # busca, botão "Novo evento", barra de abas, Ctrl+K
frontend/apps/internal/src/components/AbasDoModulo.tsx   # NOVO: barra de abas do módulo
frontend/apps/internal/src/components/home/ListaDeFilas.tsx  # NOVO: a lista da esquerda
frontend/apps/internal/src/components/SectorPanel.tsx    # prop `fixo` (sem recolher)
frontend/apps/internal/src/components/HomeOverview.tsx   # REMOVIDO (substituído pela lista)
frontend/apps/internal/src/pages/DashboardPage.tsx   # moldura nova; conteúdo dos painéis intacto
frontend/apps/internal/src/pages/ClientsListPage.tsx # saem dois atalhos que viraram aba
frontend/packages/ui/src/components/app-layout.tsx   # grupo recolhível + espaço fixo acima dos grupos
```

**Decisão de estrutura**: a regra (quem vê o quê, que páginas são irmãs) fica toda em
`lib/navigation.tsx`, o único arquivo que já a tinha. O `AppLayout` continua sem conhecer router
nem papel: recebe seções prontas e um espaço para o app preencher. A barra de abas é do app interno
(usa `NavLink` e a config), não do `@manto/ui`.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| `verify_367.py` não roda contra o `manto_local` (Princípio VIII) | a feature não lê nem grava nada no servidor; o que pode quebrar é a regra de visibilidade do menu e a ordem das filas, que são funções puras de TypeScript | um verify contra o banco exercitaria só o `/api/dashboard`, que não muda — passaria sem provar nada, que é o defeito que o princípio proíbe |
| A barra de abas mora no shell, não em cada página | 30 páginas ganhariam a mesma linha, e a próxima página irmã seria esquecida | componente por página foi rejeitado: mais arquivos tocados numa noite de lote e duas fontes para "quem é irmã de quem" |
