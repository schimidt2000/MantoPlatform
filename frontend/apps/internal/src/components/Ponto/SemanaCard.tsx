import { cn } from "@manto/ui";
import type { ResumoDeHoras } from "../../lib/ponto";
import { horas, saldo } from "./formatos";

function Numero({ rotulo, valor, tom }: { rotulo: string; valor: string; tom?: string }) {
  return (
    <div className="min-w-0">
      <p className="text-xs text-muted">{rotulo}</p>
      <p className={cn("text-lg font-semibold tabular-nums text-ink", tom)}>{valor}</p>
    </div>
  );
}

/**
 * Horas de um período: previstas, feitas e saldo. O saldo é informativo (não altera pagamento) e
 * as horas "em evento" ficam à parte: não somam ao saldo nem são hora extra.
 */
export function SemanaCard({ titulo, resumo }: { titulo: string; resumo: ResumoDeHoras }) {
  const corDoSaldo = resumo.saldo_min < 0 ? "text-red" : resumo.saldo_min > 0 ? "text-green" : undefined;
  return (
    <section className="space-y-3 rounded-xl border border-line bg-panel p-4" aria-label={titulo}>
      <h2 className="text-sm font-semibold text-ink">{titulo}</h2>
      <div className="grid grid-cols-3 gap-3">
        <Numero rotulo="Previstas" valor={horas(resumo.previsto_min)} />
        <Numero rotulo="Feitas" valor={horas(resumo.feito_min)} />
        <Numero rotulo="Saldo" valor={saldo(resumo.saldo_min)} tom={corDoSaldo} />
      </div>
      {resumo.em_evento_min > 0 && (
        <p className="text-sm text-muted">
          {horas(resumo.em_evento_min)} em evento, fora do saldo.
        </p>
      )}
    </section>
  );
}
