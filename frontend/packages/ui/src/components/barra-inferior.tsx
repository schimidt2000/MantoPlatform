import type { ReactNode } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { cn } from "../lib/cn";

/**
 * Um item da barra de ícones do celular (feature 385). Com `href` vira link (o app injeta o do
 * router pelo `renderLink`); sem `href`, botão que chama `onSelect` (Buscar, Mais).
 */
export interface ItemDaBarra {
  key: string;
  /** Uma palavra: cabe embaixo do ícone em 390 px com cinco itens. */
  label: string;
  icon: ReactNode;
  href?: string;
  onSelect?: () => void;
  active?: boolean;
  /** Contador sobre o ícone. Zero ou menos não aparece; acima de 9 vira "9+". */
  badge?: number;
  /** Nome para o leitor de tela quando o rótulo sozinho não basta. */
  ariaLabel?: string;
}

export interface BarraInferiorProps {
  itens: ItemDaBarra[];
  renderLink: (args: { item: ItemDaBarra; className: string; children: ReactNode }) => ReactNode;
  /** Sai da frente (teclado aberto). */
  escondida?: boolean;
  className?: string;
}

function Contador({ valor }: { valor: number }) {
  if (valor <= 0) return null;
  return (
    <span
      // `text-on-color` e não `text-white`: no tema escuro o vermelho clareia, e o branco perderia
      // contraste. O token acompanha a inversão.
      className="absolute -right-2 -top-1.5 flex h-[18px] min-w-[18px] items-center justify-center rounded-full bg-red px-1 text-xs font-bold leading-none text-on-color"
      aria-label={`${valor} ${valor === 1 ? "pendência" : "pendências"}`}
    >
      {valor > 9 ? "9+" : valor}
    </span>
  );
}

/**
 * Barra de navegação fixa no pé da tela, no estilo dos apps de celular: ícone com rótulo curto,
 * largura igual, o atual aceso. Serve ao sistema interno e ao Portal do Artista, com o mesmo
 * visual (FR-014). A altura útil é 4rem; a área do indicador de início do iPhone entra por baixo,
 * em `env(safe-area-inset-bottom)`, e só tem valor com `viewport-fit=cover` no `index.html`.
 */
function BarraInferior({ itens, renderLink, escondida = false, className }: BarraInferiorProps) {
  const reduceMotion = useReducedMotion();
  const classeDoItem = (ativo: boolean | undefined) =>
    cn(
      // 56 px de altura e um quinto da largura: alvo de toque folgado mesmo em 320 px.
      "flex h-16 min-w-0 flex-1 flex-col items-center justify-center gap-1 px-1 text-[11px] font-medium leading-none transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-inset focus-visible:ring-ring",
      ativo ? "text-accent" : "text-muted hover:text-ink",
    );

  const conteudo = (item: ItemDaBarra) => (
    <>
      <span aria-hidden className="relative flex h-6 w-6 items-center justify-center [&>svg]:h-6 [&>svg]:w-6">
        {item.icon}
        {item.badge !== undefined && <Contador valor={item.badge} />}
      </span>
      {/* `leading-tight`: com `truncate` (que corta o que passa da caixa) uma linha justa demais
          comia a perna do "g" de "Agenda". */}
      <span className="max-w-full truncate leading-tight">{item.label}</span>
    </>
  );

  return (
    <motion.nav
      aria-label="Navegação principal"
      aria-hidden={escondida || undefined}
      initial={false}
      animate={{ y: escondida ? "100%" : 0 }}
      transition={{ duration: reduceMotion ? 0 : 0.18, ease: "easeOut" }}
      className={cn(
        "fixed inset-x-0 bottom-0 z-30 border-t border-line bg-panel pb-[env(safe-area-inset-bottom)] pl-[env(safe-area-inset-left)] pr-[env(safe-area-inset-right)]",
        className,
      )}
    >
      <ul className="flex">
        {itens.map((item) => (
          <li key={item.key} className="flex min-w-0 flex-1">
            {item.href
              ? renderLink({
                  item,
                  className: classeDoItem(item.active),
                  children: conteudo(item),
                })
              : (
                  <button
                    type="button"
                    onClick={item.onSelect}
                    aria-label={item.ariaLabel}
                    aria-current={item.active ? "page" : undefined}
                    tabIndex={escondida ? -1 : undefined}
                    className={classeDoItem(item.active)}
                  >
                    {conteudo(item)}
                  </button>
                )}
          </li>
        ))}
      </ul>
    </motion.nav>
  );
}

export { BarraInferior };
