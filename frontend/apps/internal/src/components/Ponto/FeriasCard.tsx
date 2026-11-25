import type { ReactNode } from "react";
import type { Ferias, LancamentoDeFerias } from "../../lib/ponto";
import { dias, diaMesAno, periodo, quando } from "./formatos";

const ROTULO: Record<LancamentoDeFerias["tipo"], string> = {
  periodo: "Férias",
  falta: "Falta descontada",
  ajuste: "Ajuste de saldo",
};

function descricao(lancamento: LancamentoDeFerias): string {
  if (lancamento.tipo === "ajuste") return lancamento.motivo ?? "";
  return periodo(lancamento.inicio, lancamento.fim);
}

function efeito(lancamento: LancamentoDeFerias): string {
  return `${lancamento.dias > 0 ? "+" : "−"}${dias(lancamento.dias)}`;
}

function Numero({ rotulo, valor }: { rotulo: string; valor: ReactNode }) {
  return (
    <div className="min-w-0">
      <p className="text-xs text-muted">{rotulo}</p>
      <p className="text-base font-semibold tabular-nums text-ink">{valor}</p>
    </div>
  );
}

interface Props {
  ferias: Ferias;
  /** Ação por lançamento (o "Remover" do RH). */
  acao?: (lancamento: LancamentoDeFerias) => ReactNode;
}

/**
 * Saldo de férias em dias corridos: direito pelos anos completos, o que foi tirado, o que foi
 * descontado e os ajustes. A pessoa só vê; quem lança é o RH.
 */
export function FeriasCard({ ferias, acao }: Props) {
  return (
    <section className="space-y-3 rounded-xl border border-line bg-panel p-4" aria-label="Férias">
      <div className="flex items-baseline justify-between gap-3">
        <h2 className="text-sm font-semibold text-ink">Férias</h2>
        <p className="text-sm text-muted">{ferias.dias_por_ano} dias por ano</p>
      </div>
      <p className={`text-3xl font-semibold tabular-nums ${ferias.saldo < 0 ? "text-red" : "text-ink"}`}>
        {ferias.saldo < 0 ? "−" : ""}
        {dias(ferias.saldo)}
        <span className="ml-2 text-sm font-normal text-muted">de saldo</span>
      </p>
      <div className="grid grid-cols-2 gap-3 sm:grid-cols-4">
        <Numero rotulo="Direito" valor={ferias.direito} />
        <Numero rotulo="Tirados" valor={ferias.tirados} />
        <Numero rotulo="Descontados" valor={ferias.descontados} />
        <Numero
          rotulo="Ajustes"
          valor={ferias.ajustes === 0 ? 0 : `${ferias.ajustes > 0 ? "+" : "−"}${Math.abs(ferias.ajustes)}`}
        />
      </div>
      <p className="text-sm text-muted">
        Na empresa desde {diaMesAno(ferias.admitido_em)}. Próximo direito em {diaMesAno(ferias.proximo_direito_em)}.
      </p>
      {ferias.lancamentos.length === 0 ? (
        <p className="text-sm text-muted">Nenhum lançamento de férias registrado ainda.</p>
      ) : (
        <ul className="divide-y divide-line border-t border-line">
          {ferias.lancamentos.map((l) => (
            <li key={l.id} className={`flex items-center justify-between gap-3 py-2 ${l.removido_em ? "opacity-60" : ""}`}>
              <div className="min-w-0">
                <p className="text-sm font-medium text-ink">
                  {ROTULO[l.tipo]} <span className="font-normal text-muted">· {efeito(l)}</span>
                </p>
                <p className="break-words text-xs text-muted">
                  {descricao(l)}
                  {l.autor && ` · por ${l.autor}`}
                  {l.criado_em && `, ${quando(l.criado_em)}`}
                  {l.removido_em && ` · removido em ${quando(l.removido_em)}`}
                </p>
              </div>
              {!l.removido_em && acao?.(l)}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
