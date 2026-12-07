import { useState } from "react";
import { Button } from "@manto/ui";
import { hojeYmd } from "../../lib/horaLocal";
import { erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useCriarJornada, type DiaDaJornada, type Jornada } from "../../lib/rh";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";
import { horas } from "../Ponto/formatos";

const NOMES = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"];

interface Linha {
  ativo: boolean;
  entrada: string;
  saida: string;
  intervalo_min: number;
  /** O dia não é de toda semana (dois sábados por mês): sem batida é folga, não falta. */
  eventual: boolean;
}

function linhasDe(jornada: Jornada | null): Linha[] {
  return NOMES.map((_, dia) => {
    const existente = jornada?.dias.find((d) => d.dia === dia);
    return existente
      ? {
          ativo: true,
          entrada: existente.entrada,
          saida: existente.saida,
          intervalo_min: existente.intervalo_min,
          eventual: existente.eventual === true,
        }
      : { ativo: jornada === null && dia < 5, entrada: "10:00", saida: "17:00", intervalo_min: 60, eventual: false };
  });
}

function minutos(hora: string): number {
  const [h, m] = hora.split(":").map(Number);
  return (h || 0) * 60 + (m || 0);
}

/** Só os dias fixos: o dia que não é de toda semana não é carga da semana. */
function cargaSemanal(linhas: Linha[]): number {
  return linhas
    .filter((l) => l.ativo && !l.eventual)
    .reduce((soma, l) => soma + Math.max(0, minutos(l.saida) - minutos(l.entrada) - l.intervalo_min), 0);
}

interface Props {
  pessoaId: number;
  /** A jornada vigente, para partir dela; `null` em quem ainda não tem. */
  vigente: Jornada | null;
  onSalva: () => void;
}

/**
 * Jornada por dia da semana: entrada, saída e intervalo previsto. A carga semanal é calculada, não
 * digitada. Salvar a partir de uma data fecha a jornada atual na véspera; os dias anteriores seguem
 * pela jornada da época. "Nem toda semana" marca o dia em que a pessoa só trabalha de vez em quando
 * (dois sábados por mês): a batida é aceita, e sem batida o dia é folga.
 */
export function JornadaForm({ pessoaId, vigente, onSalva }: Props) {
  const criar = useCriarJornada(pessoaId);
  const [inicio, setInicio] = useState(hojeYmd());
  const [linhas, setLinhas] = useState<Linha[]>(() => linhasDe(vigente));

  const alterar = (dia: number, campos: Partial<Linha>) =>
    setLinhas((atual) => atual.map((l, i) => (i === dia ? { ...l, ...campos } : l)));
  const salvar = () => {
    const dias: DiaDaJornada[] = linhas.flatMap((l, dia) =>
      l.ativo
        ? [{ dia, entrada: l.entrada, saida: l.saida, intervalo_min: l.intervalo_min, ...(l.eventual ? { eventual: true } : {}) }]
        : [],
    );
    criar.mutate({ inicio_em: inicio, dias }, { onSuccess: onSalva });
  };
  const erroDosDias = erroDoCampo(criar.error, "dias");
  const erroDoInicio = erroDoCampo(criar.error, "inicio_em");

  return (
    <div className="space-y-3">
      <div className="max-w-xs">
        <label className={LABEL} htmlFor="jornada-inicio">Vale a partir de</label>
        <input id="jornada-inicio" type="date" className={INPUT} value={inicio}
          onChange={(e) => setInicio(e.target.value)} />
        {erroDoInicio && <p className={ERRO}>{erroDoInicio}</p>}
      </div>
      <ul className="divide-y divide-line rounded-lg border border-line">
        {linhas.map((linha, dia) => (
          <li key={dia} className="space-y-2 p-3">
            <label className="flex min-h-11 items-center gap-2 text-sm font-medium text-ink">
              <input type="checkbox" className="h-5 w-5" checked={linha.ativo}
                onChange={(e) => alterar(dia, { ativo: e.target.checked })} />
              {NOMES[dia]}
            </label>
            {linha.ativo && (
              <>
                {/* No celular, duas colunas: com três, o campo de hora cortava os minutos ("10:0"). */}
                <div className="grid grid-cols-2 gap-2 sm:grid-cols-3">
                  <div>
                    <label className={LABEL} htmlFor={`jornada-entrada-${dia}`}>Entrada</label>
                    <input id={`jornada-entrada-${dia}`} type="time" className={INPUT} value={linha.entrada}
                      onChange={(e) => alterar(dia, { entrada: e.target.value })} />
                  </div>
                  <div>
                    <label className={LABEL} htmlFor={`jornada-saida-${dia}`}>Saída</label>
                    <input id={`jornada-saida-${dia}`} type="time" className={INPUT} value={linha.saida}
                      onChange={(e) => alterar(dia, { saida: e.target.value })} />
                  </div>
                  <div>
                    <label className={LABEL} htmlFor={`jornada-intervalo-${dia}`}>Intervalo (min)</label>
                    <input id={`jornada-intervalo-${dia}`} type="number" inputMode="numeric" min={0} max={240}
                      className={INPUT} value={linha.intervalo_min}
                      onChange={(e) => alterar(dia, { intervalo_min: Number(e.target.value) || 0 })} />
                  </div>
                </div>
                <label className="flex min-h-11 items-center gap-2 text-sm text-ink">
                  <input id={`jornada-eventual-${dia}`} type="checkbox" className="h-5 w-5" checked={linha.eventual}
                    onChange={(e) => alterar(dia, { eventual: e.target.checked })} />
                  Nem toda semana
                </label>
                {linha.eventual && (
                  <p className="text-xs text-muted">
                    A pessoa bate o ponto só nos dias em que trabalhar. Sem batida, o dia conta como folga.
                  </p>
                )}
              </>
            )}
          </li>
        ))}
      </ul>
      {erroDosDias && <p className={ERRO}>{erroDosDias}</p>}
      <p className="text-sm text-muted">Carga semanal: {horas(cargaSemanal(linhas))}.</p>
      {criar.isError && !erroDosDias && !erroDoInicio && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(criar.error)}</p>
      )}
      <Button loading={criar.isPending} onClick={salvar}>Salvar jornada</Button>
    </div>
  );
}
