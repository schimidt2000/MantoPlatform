# Contrato de UI — 385

Nenhum endpoint. O contrato são as props públicas das peças de `@manto/ui` e as funções puras de
`navigation.tsx`, que o verify executa.

## `@manto/ui`

```ts
interface ItemDaBarra {
  key: string;
  label: string;
  icon: ReactNode;
  href?: string;            // com href: renderLink
  onSelect?: () => void;    // sem href: <button>
  active?: boolean;
  badge?: number;
  ariaLabel?: string;
}

interface BarraInferiorProps {
  itens: ItemDaBarra[];     // 4 ou 5; largura igual
  renderLink: (args: { item: ItemDaBarra; className: string; children: ReactNode }) => ReactNode;
  escondida?: boolean;      // teclado aberto
  className?: string;       // o portal não usa lg:hidden; o AppLayout usa
}

interface FolhaDeBaixoProps {
  aberta: boolean;
  onFechar: () => void;
  titulo: string;           // sr-only (Radix exige título)
  children: ReactNode;
}

function useTecladoAberto(): boolean;
```

O `AppLayoutProps` ganha campos opcionais. Sem eles, o comportamento é o de hoje:

```ts
/** Itens da barra do celular. Com eles, o ☰ e a gaveta somem e o "Mais" abre a folha. */
barraInferior?: (acoes: { abrirMais: () => void; abrirBusca: () => void; maisAberto: boolean; buscaAberta: boolean }) => ItemDaBarra[];
/** Desenha a busca em tela cheia (o app passa o mesmo campo do navHeader). */
buscaCelular?: (fechar: () => void) => ReactNode;
```

`mobileTitle` já existe; o interno passa a enviá-lo.

## `navigation.tsx` (interno)

```ts
export type AcaoDaBarra = "buscar" | "mais";
export interface ItemDaBarraDoMenu { key: string; label: string; href?: string; acao?: AcaoDaBarra; active: boolean }
export function barraDoCelular(user: AuthUser, pathname: string): ItemDaBarraDoMenu[];
export function atalhoDoPapel(user: AuthUser): { key: string; label: string; href: string } | null;
export function tituloDaPagina(user: AuthUser, pathname: string): string; // "Manto" quando nada acende
```

Os ícones são postos pelo `AppShell` a partir da `key`, para as funções puras continuarem fáceis de
empacotar.
