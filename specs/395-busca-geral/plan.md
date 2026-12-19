# Plano de implementação: Feature 395 — Busca geral

**Branch**: `395-busca-geral` | **Data**: 2026-12-18 | **Spec**: [spec.md](./spec.md)

**Input**: `/specs/395-busca-geral/spec.md`

## Resumo

Um endpoint novo, `GET /api/busca?q=`, devolve os resultados em grupos por tipo. Cada tipo é uma
**fonte** declarada num registro único (`app/busca/`): quem recebe, por quais campos casa (os campos
dependem do que a pessoa pode ver), como a linha aparece e para onde leva. A regra de texto é uma só
(`app/busca/texto.py`), usada por todas as fontes. O papel considerado é o **efetivo** ("Ver como").

No front, a camada "Buscar" do shell deixa de hospedar o "Ir para…" e passa a hospedar a busca geral
(`BuscaGeral`), no celular em tela cheia e no computador como painel central (Ctrl+K). O grupo Telas
continua vindo do `linhasDoMenu`, no cliente. "Mais" perde o campo. Recentes ficam em `localStorage`.

Sem migration. Sem dependência nova, nem no Python nem no npm.

## Contexto técnico

**Linguagem/Versão**: Python 3.11 (Flask + SQLAlchemy) no backend; TypeScript + React 18 (Vite) no
frontend

**Dependências principais**: as de sempre. Nada novo: a busca usa `ILIKE`/`translate` do Postgres
(os helpers `unaccent_lower_sql` e `strip_accents_lower` de `app/utils.py`), TanStack Query, Radix
Dialog (já no `@manto/ui`) e Framer Motion.

**Armazenamento**: PostgreSQL, só leitura. Nenhuma tabela, coluna, índice ou extensão nova
(research R2).

**Verificação**: `specs/395-busca-geral/verify_395.py` contra o espelho próprio `manto_395`
(research R9: o `manto_local` está na migration `d334b2c4e6f8`, de outra branch); `cd frontend && npm
run typecheck`; `ruff check` nos arquivos tocados; tela aberta no Browser pane em 390×844 e desktop.

**Plataforma-alvo**: app interno, celular primeiro (iPhone com o sistema na Tela de Início) e desktop.

**Tipo de projeto**: SPA desacoplada (API JSON + React)

**Metas de desempenho**: resposta do servidor abaixo de 300 ms no espelho (cenário 34); espera de
250 ms depois da última tecla; uma requisição por termo, com a anterior cancelada.

**Restrições**: 390 px sem rolagem lateral; alvo de toque de 44 px; teclado do iOS só abre com foco
dado dentro do toque (a camada fica montada e `inert`, como na 385); `useReducedMotion`; o front não
decide RBAC; o termo digitado não é gravado; o endpoint entra em `_REVENDEDOR_ALLOWED_API`
(`app/__init__.py`), senão o revendedor recebe o HTML da SPA no lugar do JSON.

**Escala/escopo**: 1 endpoint; 1 pacote novo no backend (`app/busca/`, 11 fontes); 1 componente novo
e 2 módulos `lib/` no app interno; alteração no `AppLayout` (`@manto/ui`) e no `AppShell`; 2 listas
passam a ler o termo do endereço (Clientes e Figurinos). Tabelas lidas: `calendar_events`,
`event_clients`, `clients`, `talents`, `figurino_sheets`, `orcamento_history`, `form_responses`,
`conversas`, `catalog_items`, `catalog_characters`, `fornecedores`, `users`, `figurino_producoes`.

## Constitution Check

*GATE: aprovado antes da Phase 0; reavaliado após a Phase 1.*

| Princípio / seção | Como o plano cumpre (ou por que não se aplica) |
|---|---|
| I. Reutilizar antes de criar | Normalização: `strip_accents_lower` e `unaccent_lower_sql` (`app/utils.py`). Data: `_search_date` de `app/calendar/event_ops.py` (importada, não copiada). Camada e foco do iOS: a camada "Buscar" do `AppLayout` (385). Menu: `linhasDoMenu`/`normalizarBusca` (`navigation.tsx`). Miniatura: `AvatarThumb`/`Foto` do `@manto/ui`. Horário: `lib/horaLocal.ts`. Gates: os conjuntos de papéis de cada módulo, citados no `contracts/busca.md`. |
| II. Padrões de código | Type hints e docstrings; funções de até ~30 linhas (uma fonte = funções pequenas: condição, ordem, linha); constantes no topo (`MINIMO`, `POR_GRUPO`); `ruff check` nos tocados, `ruff format` só nos arquivos novos. |
| III. Camadas / API First | `app/busca/*.py` puro, sem `flask.request` nem `session`: a view lê a sessão e passa o `Leitor`. `app/api/busca_read.py` só autentica, monta o leitor, chama `busca_ops.buscar` e devolve JSON; importado em `app/api/__init__.py`. Rota em `/api`, não precisa de `BACKEND_PREFIXES`. |
| IV. Não quebrar o que funciona | Aditivo no backend: nenhuma busca existente muda (FR-038). No front muda o que a camada "Buscar" hospeda e o `navHeader`; o grupo Telas usa o mesmo `linhasDoMenu`, e o verify prova que toda tela continua encontrável (cenários 20 e 21). `AppLayout` é compartilhado com o Portal? Não: o Portal usa `PortalShell`; a prop nova é opcional. |
| V. UI/UX com feedback | TanStack Query: esqueleto na primeira busca, resultado anterior mantido enquanto carrega, erro com "Tentar novamente". Nenhum botão de ação que grave. |
| VI. Esteira (Nível 1) | Esteira completa; endpoint novo e tela nova. |
| VII. Living Spec | Spec escrita antes do código; premissas 1 a 4 levadas ao dono. |
| VIII. Verify antes do núcleo | `verify_395.py` na fase Foundational, com 35 cenários, 12 que devem falhar e um de mutação (33). |
| IX. Dinheiro BRL | Não se aplica: nenhuma linha traz valor (FR-011), e o cenário 14 prova. |
| X. Mobile-first público | Superfície interna, mas nasce em 390 px (preferência do dono, `ux-celular-app-instalado`). |
| XI. Framer Motion | A camada já anima por classe com `reduceMotion`; as linhas não animam entrada (lista que muda a cada tecla). |
| XII. Combobox / Maps | Miniatura redonda para pessoa e quadrada para figurino/tema (XII.2). Espera de 250 ms e mínimo de 2 caracteres, como os seletores internos (`OrcamentoPicker`, `FormResponsePicker`); os 350 ms/3 caracteres do XII.5 são da quota do Google e não se aplicam a consulta interna. |
| XIII. RBAC declarado | Comentário `RBAC:` no topo de `busca_read.py`; matriz por tipo em `app/busca/fontes.py` e em `docs/01` §4.3. O front não decide nada: recebe `tipos`, `grupos` e `href`. |
| XIV. Config / efeito externo | Nenhuma env nova; nenhuma escrita, nem em banco nem fora. |
| XV. Texto por superfície | App interno, tom operacional. Rótulos pelo nome do módulo no menu. Textos novos listados em `contracts/busca.md` §Textos. Nenhum texto comparado em lógica. |
| Stack | Sem migration; sem Jinja; sem segredo. |
| Operação e Deploy | Backend e frontend mudam: um deploy só, fora do horário. Não toca `startCommand`. Durante a troca, o bundle novo pode falar com o backend velho (404 em `/api/busca`): o grupo Telas funciona sozinho e o erro mostra "Tentar novamente" (`docs/00` §6, item 21). |

**Resultado**: sem violação. Uma exceção operacional registrada abaixo (espelho próprio).

## Estrutura do projeto

### Documentação (esta feature)

```text
specs/395-busca-geral/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/busca.md
├── checklists/
├── tasks.md
└── verify_395.py
```

### Código

```text
app/busca/__init__.py
app/busca/texto.py            # regra única: Termo, tokens, dígitos, número, data, condição SQL, ordem
app/busca/acesso.py           # Leitor: papéis efetivos e o que eles deixam ver
app/busca/base.py             # Fonte (dataclass), linha(), colher(), POR_GRUPO (saiu de fontes.py
                              # na implementação: as fontes_* importam daqui, sem ciclo)
app/busca/fontes.py           # só o registro FONTES, na ordem do FR-006
app/busca/fontes_eventos.py   # eventos
app/busca/fontes_pessoas.py   # clientes, talentos, usuários
app/busca/fontes_venda.py     # orçamentos, pré-contratos, conversas
app/busca/fontes_acervo.py    # figurinos, pedidos de figurino, temas, fornecedores
app/busca/busca_ops.py        # buscar(termo, leitor): roda as fontes, isola falha, ordena grupos
app/api/busca_read.py         # GET /api/busca
app/api/__init__.py           # + import
app/__init__.py               # + "/api/busca" em _REVENDEDOR_ALLOWED_API

frontend/packages/ui/src/components/app-layout.tsx   # prop `busca`; camada única (celular e desktop)
frontend/apps/internal/src/lib/busca.ts              # tipos, useBuscaGeral, texto (tokens, destaque)
frontend/apps/internal/src/lib/buscaRecentes.ts      # Recentes em localStorage
frontend/apps/internal/src/lib/navigation.tsx        # buscarNoMenu: várias palavras, nota de casamento
frontend/apps/internal/src/components/busca/BuscaGeral.tsx # campo, grupos, linhas, estados, teclado
frontend/server.js                                   # mascara a query de /api/busca no log do proxy
frontend/apps/internal/src/components/AppShell.tsx   # liga a busca; navHeader sem o "Ir para…"
frontend/apps/internal/src/lib/useAuth.ts            # logout apaga os Recentes
frontend/apps/internal/src/pages/ClientsListPage.tsx # lê ?q= do endereço ("Ver todos")
frontend/apps/internal/src/pages/FigurinoListPage.tsx# lê ?q= do endereço (destino de quem não edita)
```

**Decisão de estrutura**: a busca é um domínio transversal, então ganha pacote próprio
(`app/busca/`), como `app/conversas/` e `app/gastos/`. As fontes ficam nele, e não espalhadas nos
`*_ops` de cada domínio, porque a regra do campo visível (FR-010) precisa ser lida num lugar só: é a
parte que não pode ter treze variações. Cada fonte importa o modelo e os conjuntos de papéis do seu
domínio, não as funções de busca dele. No front, o componente mora no app interno (único consumidor);
o `@manto/ui` só ganha o encaixe na camada.

## Desenho

### A regra de texto (`texto.py`)

`ler_termo(bruto) -> Termo`, imutável:

| Campo | O que é |
|---|---|
| `palavras` | o termo sem acento, em minúsculas, partido em espaços; no máximo 6 palavras de até 60 caracteres |
| `frase` | as palavras juntas por um espaço (para "igual" e "começa com") |
| `digitos` | só os dígitos do termo inteiro |
| `so_numeros` | o termo não tem letra |
| `numero` | inteiro quando o termo é `#?\d{1,9}`; senão `None` |
| `data` | `(dia, mês, ano ou None)` por `event_ops._search_date`; senão `None` |
| `consultavel` | 2+ caracteres úteis, ou `numero` preenchido |

`casa(termo, textos, digitaveis=())` devolve a condição SQL de um registro:

- cada palavra tem de casar em **alguma** coluna de `textos` (`unaccent_lower_sql(coalesce(col, ''))
  LIKE '%palavra%' ESCAPE '\'`), ou, quando a palavra é só dígitos com 4 ou mais, em alguma coluna de
  `digitaveis` (`regexp_replace(col, '\D', '', 'g') LIKE '%palavra%'`);
- as palavras se juntam por `AND`;
- quando `so_numeros` e há 4+ dígitos, vale também o termo inteiro só em dígitos contra `digitaveis`
  ("11 98888" → `1198888`), com a variante sem o `55` inicial.

`ordem(termo, coluna)` devolve o `CASE` de qualidade: 0 igual à frase, 1 começa com a frase, 2 alguma
palavra do valor começa com a primeira palavra do termo, 3 contém. A fonte ordena por ele e depois
pelo desempate do tipo.

Quem passa `textos` e `digitaveis` é a fonte, e ela só passa as colunas que o leitor pode ver. É aí
que o FR-010 vira código: não existe filtro depois da consulta, a coluna proibida nem entra no SQL.

### O leitor (`acesso.py`)

`Leitor` é um `dataclass(frozen=True)` com `user_id`, `papeis` (efetivos, em maiúsculas),
`so_revendedor` e as perguntas prontas: `ve_cliente`, `ve_cpf_do_talento`, `edita_figurino`,
`usa_conversas`. `ler_leitor(user, impersonate, canais_ligados)` aplica a regra de `_role_flags`
(`app/api/agenda_read.py`): se o usuário é Superadmin real e há `impersonate`, os papéis efetivos são
só o simulado; senão, os reais. O papel efetivo nunca é maior que o real, então seguir o "Ver como"
nunca amplia acesso.

### Uma fonte (`fontes.py`)

```python
@dataclass(frozen=True)
class Fonte:
    tipo: str                                   # "eventos", "clientes"…
    rotulo: str                                 # "Eventos"
    pode: Callable[[Leitor], bool]              # portão do tipo
    buscar: Callable[[Termo, Leitor, int], Achados]   # (linhas, total)
    ver_todos: Callable[[Termo, Leitor], str | None]  # endereço da lista filtrada, se houver
    aceita_data: bool = False                   # tem um dia: responde a "22/08"
    tem_numero: bool = False                    # tem "#N": com o "#", só ela é consultada
```

`FONTES` é uma tupla na ordem do FR-006. Tipo novo = uma entrada nova.

`busca_ops.buscar(bruto, leitor)`:

1. `tipos` = os tipos cujo `pode(leitor)` é verdadeiro (vai na resposta mesmo com termo vazio).
2. Termo não consultável → `{q, tipos, grupos: []}`.
3. Para cada fonte permitida: `buscar(termo, leitor, POR_GRUPO)` dentro de um savepoint (a
   fonte devolve as linhas e o total, contado na mesma consulta por `count(*) over ()`)
   (`db.session.begin_nested()`); exceção → `logger.warning` e o grupo é omitido.
4. Grupo vazio não entra. Ordena os grupos por `melhor` (a menor qualidade entre as linhas) e, no
   empate, pela ordem do registro. Evento de número exato leva qualidade −1.

### O front

- **`AppLayout`** ganha `busca?: (acoes: { aberta: boolean; fechar: () => void }) => ReactNode`. Com a
  prop, a camada "Buscar" desenha esse conteúdo no lugar de `navHeader` + `SidebarNav`, e deixa de ser
  `lg:hidden`: abaixo de `lg` é tela cheia; em `lg` é um painel central (largura máxima de 42rem, a
  6rem do topo, sobre um véu). A camada continua sempre montada e `inert`, e `abrirBusca` continua
  focando o `input` dentro do gesto. O `AppLayout` expõe `abrirBusca` também para o `navHeader`
  (assinatura passa a `navHeader(fechar, abrirBusca)`), e Ctrl+K passa a chamá-lo.
- **`AppShell`**: o `navHeader` perde o `input` "Ir para…". No desktop mostra um botão com cara de
  campo ("Buscar…" e o chip "Ctrl K") que abre a camada; no celular (folha do "Mais") não mostra
  nada de busca. O botão da Agenda e o "+" continuam onde estão.
- **`BuscaGeral`**: campo, lista (`role="listbox"`, linhas `role="option"`, `aria-activedescendant`),
  grupos com cabeçalho, linha de 56 px (miniatura, título, contexto, número, selos), "Ver todos",
  Recentes, vazio, erro, esqueleto. Junta o grupo Telas (cliente) aos grupos do servidor pela mesma
  escala de qualidade.
- **`useBuscaGeral(termo)`**: espera de 250 ms, `queryKey ["busca", termo]`, `signal` para cancelar,
  `placeholderData: keepPreviousData`, `staleTime` de 30 s, `retry: false`. Com termo vazio a chave é
  `["busca", ""]` e traz só `tipos`.
- **Recentes**: `manto.busca.recentes.<userId>`, até 8, gravados ao abrir um resultado; filtrados
  pelos `tipos` da resposta; não lidos nem gravados com `user.impersonating`; apagados no logout.

### Ordem de entrega (bate com as histórias)

1. Fundação: espelho, verify, `texto.py`, `acesso.py`, `Fonte`, `busca_ops`, endpoint (com zero fontes).
2. P1: eventos; clientes, talentos, figurinos; camada e `BuscaGeral` com Telas; barra e Ctrl+K.
3. P2: orçamentos, pré-contratos, conversas; Recentes e "Ver todos".
4. P3: temas, fornecedores, usuários, pedidos de figurino.
5. Portões, tela conferida, docs, decisão.

## Rastreamento de complexidade

| Violação | Por que é necessária | Alternativa mais simples rejeitada porque |
|---|---|---|
| Verify contra `manto_395`, não `manto_local` (Princípio VIII) | O `manto_local` está na migration `d334b2c4e6f8`, de uma branch do CRM sem push; `flask db upgrade` a partir da `main` não acha a revisão | Refazer o `manto_local` apagaria o esquema das sessões do CRM (`espelho-proprio-por-feature`) |
| Fontes em `app/busca/`, e não no `*_ops` de cada domínio (leitura do Princípio III) | A regra do campo visível precisa ser auditável num lugar só | Treze funções espalhadas em treze módulos repetiriam o problema que a feature veio resolver |
