import { cn } from "@manto/ui";
import type { DiaDaSemana, Semana } from "../../lib/ponto";
import { ROTULO_DA_PENDENCIA_DO_DIA, ROTULO_DO_DIA, diaDaSemana, horas, saldo } from "./formatos";

/** O saldo da semana numa frase: é o que a pessoa lê primeiro. */
function frase(saldoMin: number): string {
  if (saldoMin < 0) return `Você deve ${horas(saldoMin)} nesta semana.`;
  if (saldoMin > 0) return `Você tem ${horas(saldoMin)} a mais nesta semana.`;
  return "Sua semana está em dia.";
}

interface Linha {
  texto: string;
  tom?: string;
}

function linhaDoDia(dia: DiaDaSemana, projecao: Semana["hoje_projetado"]): Linha {
  if (projecao && projecao.dia === dia.dia) {
    const texto = projecao.saldo_min === 0 ? "em dia" : saldo(projecao.saldo_min);
    return { texto: `${texto}, saindo às ${projecao.saida}`, tom: tomDoSaldo(projecao.saldo_min) };
  }
  if (dia.pendencias.length > 0 && dia.situacao === "incompleto") {
    return { texto: ROTULO_DA_PENDENCIA_DO_DIA[dia.pendencias[0]] ?? "A resolver", tom: "text-gold-ink" };
  }
  if (dia.situacao === "em_evento") return { texto: "em dia · em evento" };
  if (dia.situacao === "fechado" || dia.situacao === "falta") {
    const valor = dia.saldo_min ?? 0;
    const texto = valor === 0 ? "em dia" : saldo(valor);
    return { texto: dia.situacao === "falta" ? `${texto} · falta` : texto, tom: tomDoSaldo(valor) };
  }
  if (dia.situacao === "hoje") return { texto: "hoje", tom: "text-muted" };
  if (dia.situacao === "futuro") return { texto: "a vir", tom: "text-muted" };
  return { texto: ROTULO_DO_DIA[dia.situacao].toLowerCase(), tom: "text-muted" };
}

function tomDoSaldo(valor: number): string | undefined {
  if (valor < 0) return "text-red";
  if (valor > 0) return "text-green";
  return undefined;
}

function Numero({ rotulo, valor }: { rotulo: string; valor: string }) {
  return (
    <div className="min-w-0">
      <p className="text-xs text-muted">{rotulo}</p>
      <p className="text-base font-semibold tabular-nums text-ink">{valor}</p>
    </div>
  );
}

/**
 * O resumo da semana da própria pessoa (FR-016a): quanto ela deve ou tem a mais, cada dia com o
 * seu saldo, e a que horas sair hoje para fechar a semana em dia. O atraso de hoje já entra na
 * conta (o servidor projeta o dia aberto como se ela saísse no horário), para dar tempo de
 * compensar durante a semana. O saldo é informativo: não altera pagamento.
 */
export function ResumoDaSemana({ semana }: { semana: Semana }) {
  const total = semana.saldo_projetado_min ?? semana.saldo_min;
  const projecao = semana.hoje_projetado ?? null;
  // Folga sem previsão não diz nada na conta da semana.
  const dias = (semana.dias ?? []).filter((d) => d.situacao !== "folga");

  return (
    <section className="space-y-3 rounded-xl border border-line bg-panel p-4" aria-label="Esta semana">
      <h2 className="text-sm font-semibold text-ink">Esta semana</h2>
      <div className="space-y-1">
        <p className={cn("text-lg font-semibold text-ink", tomDoSaldo(total))}>{frase(total)}</p>
        {semana.saida_para_zerar && (
          <p className="text-sm text-ink">
            Para fechar a semana em dia, saia hoje às{" "}
            <span className="font-semibold">{semana.saida_para_zerar}</span>.
          </p>
        )}
        {projecao && !semana.saida_para_zerar && (
          <p className="text-sm text-muted">A conta considera a saída de hoje às {projecao.saida}.</p>
        )}
      </div>

      {dias.length > 0 && (
        <ul className="divide-y divide-line border-y border-line">
          {dias.map((dia) => {
            const linha = linhaDoDia(dia, projecao);
            return (
              <li key={dia.dia} className="flex items-center justify-between gap-3 py-2 text-sm">
                <span className="text-ink">{diaDaSemana(dia.dia)}</span>
                <span className={cn("text-right tabular-nums text-ink", linha.tom)}>{linha.texto}</span>
              </li>
            );
          })}
        </ul>
      )}

      <div className="grid grid-cols-3 gap-3">
        <Numero rotulo="Previstas" valor={horas(semana.previsto_min)} />
        <Numero rotulo="Feitas" valor={horas(semana.feito_min)} />
        <Numero rotulo="Saldo fechado" valor={saldo(semana.saldo_min)} />
      </div>
      <p className="text-xs text-muted">
        Atraso ou saída com até 5 minutos de diferença não conta.
        {semana.em_evento_min > 0 && ` ${horas(semana.em_evento_min)} em evento, fora do saldo.`}
      </p>
    </section>
  );
}
