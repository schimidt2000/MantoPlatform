# Plano de implementação: 385 — no celular, o menu vira uma barra de ícones embaixo

**Branch**: `385-barra-inferior-celular` | **Data**: 2026-12-10 | **Spec**: [spec.md](./spec.md)

**Input**: `specs/385-barra-inferior-celular/spec.md`

## Resumo

No celular (abaixo de `lg`), o shell do sistema interno troca o ☰ e a gaveta lateral por uma barra
fixa embaixo com Início, Agenda, o atalho do papel, Buscar e Mais. O "Mais" abre de baixo, numa
folha, o conteúdo que a gaveta de hoje já tem. O "Buscar" abre a busca "Ir para…" de hoje em tela
cheia. A barra é uma peça nova de `@manto/ui` (`BarraInferior`), que o Portal do Artista também passa
a usar no lugar da barra própria dele.

Os itens da barra e o título da tela saem de funções puras novas em `navigation.tsx`, testadas por um
verify sem banco nos moldes do `verify_367.py`. O computador não muda. Detalhes e alternativas:
[research.md](./research.md).

## Contexto técnico

**Linguagem/Versão**: TypeScript + React 18 (Vite). Nada de Python muda.

**Dependências principais**: Tailwind CSS, `@manto/ui`, framer-motion e `@radix-ui/react-dialog` (os
dois já são dependências do pacote), lucide-react, react-router (só nos apps). Nenhuma dependência
nova.

**Armazenamento**: nenhum. A lembrança dos grupos recolhidos continua na chave de `localStorage` de
hoje.

**Verificação**: `specs/385-barra-inferior-celular/verify_385.py`, sem banco (esbuild + Node, como a
367); `cd frontend && npm run typecheck`; tela aberta no Browser pane em 390×844, 844×390 e
1280×800.

**Plataforma-alvo**: iPhone 14+ como app instalado (PWA standalone), mais Android e navegador
comum. O computador fica igual.

**Tipo de projeto**: SPA desacoplada. Muda só o front-end.

**Metas de desempenho**: a barra e a folha não fazem requisição nova. Os contadores do portal e o
sino são os de hoje.

**Restrições**: nenhuma rolagem lateral em 320–430 px; alvo de toque ≥ 44 px; áreas seguras do
iOS; `useReducedMotion`; sem mudança visual no lg+.

**Escala/escopo**:

- **Componentes novos em `@manto/ui`**: 2 (`BarraInferior` e `FolhaDeBaixo`) e um hook
  (`useTecladoAberto`).
- **Arquivos alterados**: `AppLayout`; no interno, `AppShell` e `navigation.tsx`; 4 páginas ou
  componentes com rodapé fixo; `PortalShell`; os 2 `index.html`.

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1 (sem mudança).*

| Princípio / seção | Como o plano cumpre |
|---|---|
| I. Reutilizar antes de criar | Reaproveita `linhasDoMenu`, `acaoNovoEvento`, `buildNavSections` e `buscarNoMenu`, o `sidebarInner` do `AppLayout` (vira o conteúdo da folha), o padrão `renderLink`, o Radix Dialog e o `estaComoAppInstalado`. A barra do portal é substituída pela peça compartilhada, sem cópia. |
| II. Padrões de código | TS estrito; constante `ATALHO_POR_PAPEL` com tipo; comentários em pt-BR explicando o porquê; `ruff` não se aplica (só o `verify_385.py`, que passa no `ruff check`). |
| III. Camadas / API First | Não se aplica: nenhum endpoint e nenhuma rota pública nova. Componentes novos exportados em `packages/ui/src/index.ts` (§1 do CLAUDE.md: senão "não existe"). |
| IV. Não quebrar o que funciona | A prop nova do `AppLayout` é opcional: sem `barraInferior`, ele segue como hoje. O verify prova que o conteúdo do Mais é igual ao `buildNavSections` de hoje e que nenhum atalho foge da visibilidade. Os 4 rodapés fixos são conferidos na tela. |
| V. UI/UX com feedback | Item ativo aceso e anunciado; folha com sombreado e animação curta; contadores mantidos. |
| VI. Esteira (Nível 1) | Esteira completa nesta pasta. |
| VII. Living Spec | A spec vem antes do código; as premissas de precedência ficam na spec. |
| VIII. Verify antes do núcleo | `verify_385.py` escrito na fase Foundational, falhando por falta de `barraDoCelular`/`tituloDaPagina`. Inclui o cenário de controle que DEVE falhar (atalho fora da visibilidade). |
| IX. Dinheiro BRL | Não se aplica. |
| X. Mobile-first público | O portal é superfície do artista no celular: conferido em 390×844. |
| XI. Framer Motion | Folha de baixo e sumiço com o teclado em framer-motion, com `useReducedMotion` zerando a duração. |
| XII. Combobox / Maps | Não se aplica. |
| XIII. RBAC declarado | Nenhum endpoint. A barra só aponta para o que o menu já mostra (FR-004), e a proteção real segue no backend. |
| XIV. Config / efeito externo | Nenhuma env, nenhum efeito externo. |
| XV. Texto por superfície | Interno, operacional: "Início", "Agenda", "Novo", "Talentos", "Figurinos", "Pagamentos", "Marketing", "Impressão", "EducaManto", "Buscar", "Mais"; "Fechar menu"/"Fechar busca" nos `aria-label`. Portal: os rótulos de hoje, sem mudança. Nenhum texto que o front compare. |
| Stack | Sem migration, sem Jinja, sem segredo. |
| Operação e Deploy | Só os serviços de front-end mudam (`manto-frontend`): troca sem queda, pode subir de dia. |

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/385-barra-inferior-celular/
├── spec.md
├── plan.md
├── research.md
├── data-model.md        # sem entidade; tipos da barra
├── quickstart.md
├── contracts/ui.md      # props das peças novas e funções puras
├── checklists/
├── tasks.md
└── verify_385.py
```

### Código

```text
frontend/packages/ui/src/components/barra-inferior.tsx   # NOVO — BarraInferior (itens, badge, ativo, renderLink)
frontend/packages/ui/src/components/folha-de-baixo.tsx   # NOVO — FolhaDeBaixo (Radix Dialog + framer-motion, arrastar fecha)
frontend/packages/ui/src/lib/use-teclado-aberto.ts       # NOVO — hook visualViewport
frontend/packages/ui/src/components/app-layout.tsx       # prop `barraInferior`; folha no lugar da gaveta; busca em tela cheia; --barra-inferior
frontend/packages/ui/src/index.ts                        # exporta as peças novas
frontend/apps/internal/src/lib/navigation.tsx            # barraDoCelular(), tituloDaPagina(), ATALHO_POR_PAPEL
frontend/apps/internal/src/components/AppShell.tsx       # passa a barra, o título e a abertura da busca
frontend/apps/internal/src/pages/PagamentosPage.tsx      # bottom = var(--barra-inferior)
frontend/apps/internal/src/components/conferencia/RodapeDaConferencia.tsx
frontend/apps/internal/src/pages/OrcamentoConfigPrecosPage.tsx
frontend/apps/internal/src/components/CatalogBulkActionBar.tsx
frontend/apps/internal/index.html                        # viewport-fit=cover
frontend/apps/portal/index.html                          # viewport-fit=cover
frontend/apps/portal/src/components/PortalShell.tsx      # usa BarraInferior
```

**Decisão de estrutura**: o que é visual e serve aos dois apps mora em `@manto/ui`. A regra de quem
vê o quê fica em `navigation.tsx`, junto da regra do menu, e as funções puras vão para o verify. A
escolha da barra inferior com atalho por papel e "Mais" como folha vira nota em `docs/decisoes/`
(muda o shell; outra sessão que mexer no menu precisa saber).

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Verify sem `manto_local` (Princípio VIII pede rodar contra a cópia) | A feature não lê nem grava banco. O que pode quebrar é a regra pura de visibilidade e o atalho. | Subir o Flask e logar 256 combinações não prova nada a mais e custa minutos, como já se decidiu na 367. A tela é conferida no Browser pane com o backend local. |
