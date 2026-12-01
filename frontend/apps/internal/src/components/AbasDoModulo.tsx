import { Link } from "react-router-dom";
import { cn } from "@manto/ui";
import type { AbaDaPagina } from "../lib/navigation";

interface AbasDoModuloProps {
  /** Nome do item do menu que reúne as abas ("Orçamentos"). */
  titulo: string;
  abas: AbaDaPagina[];
}

/**
 * Barra de abas de um módulo (feature 367): as páginas irmãs que o menu juntou num item só. Quem
 * decide quais abas existem e quem as vê é `lib/navigation.tsx`; o shell desenha esta barra acima
 * da página, então nenhuma página precisa conhecê-la. Cada aba é um endereço que já existia.
 *
 * O desenho repete o `TabsList` do `@manto/ui` de propósito (a pessoa lê como "abas"), mas são
 * links: trocar de aba é trocar de rota. Em tela estreita as abas quebram linha — nunca rolam de
 * lado.
 */
export function AbasDoModulo({ titulo, abas }: AbasDoModuloProps) {
  return (
    <nav aria-label={`Seções de ${titulo}`} className="px-6 pt-5 sm:px-8">
      <div className="inline-flex max-w-full flex-wrap items-center gap-1 rounded-md border border-line bg-surface-2 p-1">
        {abas.map((aba) => (
          <Link
            key={aba.key}
            to={aba.href}
            aria-current={aba.active ? "page" : undefined}
            className={cn(
              // 44 px de altura no celular (alvo de toque); compacta do `sm` para cima.
              "inline-flex min-h-11 items-center rounded-md px-3 text-sm font-medium transition-colors sm:min-h-0 sm:py-1.5",
              "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
              aba.active ? "bg-panel text-ink shadow-sm" : "text-muted hover:text-ink",
            )}
          >
            {aba.label}
          </Link>
        ))}
      </div>
    </nav>
  );
}
