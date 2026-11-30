# Data model — 367 Menu e Início

Nenhuma tabela, coluna ou campo de API. Os "dados" são estruturas em memória do frontend.

## Menu (`lib/navigation.tsx`)

| Estrutura | Campos | Regras |
|---|---|---|
| Grupo | `label?`, `items[]` | sem `label` = grupo do topo (não recolhe); grupo sem item visível some |
| Item | `key`, `label`, `icon`, `href?`, `external?`, `hint?`, `isActive`, `isVisible`, `tabs?[]` | com `tabs`, `href` e visibilidade derivam das abas visíveis |
| Aba | `key`, `label`, `href`, `isActive`, `isVisible` | `key` e `isVisible` iguais aos do item de antes |
| Destaque | o item com `destaque` (a Agenda) | botão acima dos grupos, para todos; não se repete na lista |
| Ação | "Novo evento": `href`, `isVisible` | "+" ao lado do destaque; mesma regra do item de antes |

Derivados (funções puras, exportadas):

- `buildNavSections(user, pathname)` → grupos com itens visíveis (`href` = primeira aba visível;
  `active` = alguma aba ativa).
- `abasDaPagina(user, pathname)` → `{ titulo, abas[] } | null` (só quando há 2+ abas visíveis e o
  endereço é a raiz de uma delas).
- `buscarNoMenu(user, termo)` → linhas `{ key, label, href, external }`, abas como "Item › Aba".
- `acaoNovoEvento(user, pathname)` → `{ href, active } | null`.
- `enderecosDoMenu(user)` → conjunto de endereços alcançáveis (usado pelo verify).

## Grupos recolhidos (navegador)

`localStorage["manto.menu.recolhidos.<user.id>"]` = JSON com a lista de rótulos recolhidos. Ausente
ou ilegível = nenhum recolhido.

## Filas do Início (`lib/filasDoInicio.ts`)

| Campo | Origem |
|---|---|
| `key` | chave da seção de hoje (`notas`, `minhas_pecas`, `oficina`, `casting`, `cancelados`, `confirmacoes`, `figurino`, `ensaio`, `pix_conferir`, `pix_sem_comprovante`, `comercial`, `contratos`, `sem_valor`, `formularios`, `recorrentes`) |
| `label`, `count`, `urgent`, `detail`, `emDia`, `falhou` | `computeSectionStats` (números de hoje) |
| `consulta` | `true` para `desempenho` e `dispensados` |

Faixas, nesta ordem: **urgentes** (`urgent > 0` ou `falhou`), **pendentes** (não em dia),
**em dia**; **consulta** à parte. Dentro da faixa, a ordem de entrada.

Fila padrão: primeira urgente; senão primeira pendente; senão nenhuma. `?fila=` que não está em
nenhuma faixa nem em consulta é ignorado.
