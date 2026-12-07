import type { ReactNode } from "react";
import { ChevronLeft, ChevronRight } from "lucide-react";
import { Badge } from "@manto/ui";
import { hojeYmd } from "../../lib/horaLocal";
import type { DiaDoMes, Marcacao } from "../../lib/ponto";
import {
  COR_DO_DIA,
  ROTULO_DA_AUSENCIA,
  ROTULO_DA_BATIDA,
  ROTULO_DA_PENDENCIA_DO_DIA,
  ROTULO_DO_DIA,
  diaDaSemana,
  horas,
  mesPorExtenso,
  mesVizinho,
  saldo,
} from "./formatos";

interface Props {
  mes: string;
  dias: DiaDoMes[];
  onMudarMes: (mes: string) => void;
  /** Conteúdo extra por dia (as ações e os detalhes que só o RH vê). */
  extra?: (dia: DiaDoMes) => ReactNode;
  /** Conteúdo extra por marcação (o "Anular" do RH). */
  acaoDaMarcacao?: (marcacao: Marcacao, dia: DiaDoMes) => ReactNode;
}

const SETA =
  "flex h-11 w-11 items-center justify-center rounded-md border border-line bg-panel text-ink hover:bg-surface-2";

function linhaDaMarcacao(m: Marcacao): string {
  const partes = [`${ROTULO_DA_BATIDA[m.tipo]} ${m.hora}`];
  if (m.dia_seguinte) partes.push("(dia seguinte)");
  if (m.evento) partes.push(`no evento${m.evento.titulo ? ` ${m.evento.titulo}` : ""}`);
  if (m.origem === "ajuste") partes.push("· ajuste");
  return partes.join(" ");
}

function situacaoDoDia(dia: DiaDoMes): string {
  if (dia.sem_expediente) return dia.sem_expediente;
  if (dia.situacao === "falta" && dia.falta_descontada) return "Falta descontada das férias";
  return ROTULO_DO_DIA[dia.situacao];
}

function Dia({ dia, extra, acaoDaMarcacao }: { dia: DiaDoMes } & Pick<Props, "extra" | "acaoDaMarcacao">) {
  const apagado = dia.situacao === "folga" || dia.situacao === "futuro";
  return (
    <li className={`space-y-1.5 px-3 py-3 ${apagado ? "opacity-60" : ""}`}>
      <div className="flex items-center justify-between gap-2">
        <p className="text-sm font-medium text-ink">{diaDaSemana(dia.dia)}</p>
        <Badge tone={COR_DO_DIA[dia.situacao]}>{situacaoDoDia(dia)}</Badge>
      </div>
      {dia.marcacoes.length > 0 && (
        <ul className="space-y-0.5">
          {dia.marcacoes.map((m) => (
            <li key={m.id} className="flex items-center justify-between gap-2 text-sm text-ink">
              <span className="min-w-0 break-words">
                {linhaDaMarcacao(m)}
                {m.ajuste?.motivo && <span className="text-muted"> ({m.ajuste.motivo})</span>}
                {/* O motivo da batida fora do horário (376): a pessoa e o RH leem o mesmo texto. */}
                {m.justificativa && <span className="block text-xs text-muted">Motivo: {m.justificativa}</span>}
              </span>
              {acaoDaMarcacao?.(m, dia)}
            </li>
          ))}
        </ul>
      )}
      {(dia.feito_min !== null || dia.em_evento_min > 0) && dia.previsto_min + (dia.feito_min ?? 0) > 0 && (
        <p className="text-xs text-muted">
          {dia.feito_min !== null && `${horas(dia.feito_min)} de ${horas(dia.previsto_min)}`}
          {dia.saldo_min !== null && dia.saldo_min !== 0 && ` · saldo ${saldo(dia.saldo_min)}`}
          {dia.em_evento_min > 0 && ` · ${horas(dia.em_evento_min)} em evento`}
        </p>
      )}
      {/* O desconto presumido do almoço já existia; a 376 só o escreve na tela (FR-025). */}
      {(dia.almoco_descontado_min ?? 0) > 0 && (
        <p className="text-xs text-muted">Almoço não batido: {horas(dia.almoco_descontado_min ?? 0)} descontada.</p>
      )}
      {dia.pendencias.length > 0 && (
        <p className="text-xs font-medium text-gold-ink">
          {dia.pendencias.map((p) => ROTULO_DA_PENDENCIA_DO_DIA[p] ?? p).join(" · ")}
        </p>
      )}
      {dia.ausencia_tipo && dia.ausencia_situacao === "a_decidir" && (
        <p className="text-xs text-muted">{ROTULO_DA_AUSENCIA[dia.ausencia_tipo]} aguardando o RH.</p>
      )}
      {dia.ausencia_tipo === "falta" && <p className="text-xs text-muted">Falta registrada pelo RH.</p>}
      {extra?.(dia)}
    </li>
  );
}

/**
 * O mês dia a dia: batidas, horas, saldo e o que ficou pendente. A mesma lista serve à pessoa e ao
 * RH; o RH acrescenta as ações por `extra` e `acaoDaMarcacao`. Em lista, não em tabela: cabe em
 * 390 px sem rolagem lateral.
 */
export function EspelhoDoMes({ mes, dias, onMudarMes, extra, acaoDaMarcacao }: Props) {
  // Mais recente em cima. Dos dias que ainda não chegaram, só os que já têm destino (férias,
  // ausência aceita, feriado); e a folga sem batida fica de fora: esticaria a lista sem dizer nada.
  const hoje = hojeYmd();
  const comConteudo = [...dias]
    .reverse()
    .filter((d) => d.dia <= hoje || ["ferias", "ausencia", "sem_expediente"].includes(d.situacao))
    .filter((d) => d.situacao !== "folga" || d.marcacoes.length > 0);
  return (
    <section className="rounded-xl border border-line bg-panel" aria-label="Ponto do mês">
      <div className="flex items-center justify-between gap-2 border-b border-line p-3">
        <button type="button" className={SETA} aria-label="Mês anterior" onClick={() => onMudarMes(mesVizinho(mes, -1))}>
          <ChevronLeft className="h-5 w-5" aria-hidden />
        </button>
        <h2 className="text-sm font-semibold text-ink">{mesPorExtenso(mes)}</h2>
        <button type="button" className={SETA} aria-label="Próximo mês" onClick={() => onMudarMes(mesVizinho(mes, 1))}>
          <ChevronRight className="h-5 w-5" aria-hidden />
        </button>
      </div>
      {comConteudo.length === 0 ? (
        <p className="p-4 text-sm text-muted">Nenhum dia registrado neste mês.</p>
      ) : (
        <ul className="divide-y divide-line">
          {comConteudo.map((dia) => (
            <Dia key={dia.dia} dia={dia} extra={extra} acaoDaMarcacao={acaoDaMarcacao} />
          ))}
        </ul>
      )}
    </section>
  );
}
