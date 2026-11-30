# Contrato de interface — menu e filas (367)

Não há contrato de API. O que outras partes do frontend passam a poder assumir:

## `@manto/ui` — `AppLayout` (aditivo)

```ts
interface NavSectionData {
  label?: string;
  items: NavItemData[];
  /** Grupo recolhe ao clique no rótulo. Só vale com `label` e com `collapseStorageKey`. */
  collapsible?: boolean;
}

interface AppLayoutProps {
  // …o que já existia
  /** Liga a lembrança dos grupos recolhidos (chave do `localStorage`). */
  collapseStorageKey?: string;
  /** Espaço fixo acima dos grupos (busca, ação). Recebe o `onNavigate` que fecha a gaveta. */
  navHeader?: (onNavigate: () => void) => ReactNode;
}
```

Sem as props novas, o `AppLayout` se comporta como antes.

## `lib/navigation.tsx`

- Página irmã nova entra como **aba** de um item existente, com a mesma `isVisible` que teria como
  item. Não se cria item novo para página irmã.
- `key` de aba é estável: é o que o verify e a busca usam.
- Endereço de aba é sempre uma rota-raiz declarada em `App.tsx`.

## Início

- `?fila=<chave>` é endereço público dentro do app: notificações e links podem apontar para
  `/?fila=comercial`. Chave desconhecida não é erro.
- `SectorPanel` ganha `fixo?: boolean`: sempre aberto, cabeçalho sem botão.
