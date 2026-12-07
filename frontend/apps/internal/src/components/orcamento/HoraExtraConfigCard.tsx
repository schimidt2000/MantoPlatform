import { useEffect, useState, type ReactNode } from "react";
import { Card, CardContent, CardHeader, CardTitle, Skeleton } from "@manto/ui";
import { formatBRL } from "@manto/money";
import { usePreviaDaHoraExtra } from "../../lib/horaExtra";
import { INPUT_PRECOS } from "./PriceTable";

const LABEL = "mb-1 block text-xs font-medium text-muted";
const ESPERA_DA_PREVIA_MS = 400;

/** As mesmas faixas que o servidor aceita ao salvar (`HORA_EXTRA_FAIXAS`): fora delas não há prévia. */
const FAIXA = { ajuste: [0.5, 3] as const, markup: [1, 3] as const };

type HoraExtraCfg = { ajuste: number; markup: number };

function naFaixa(valor: number, [min, max]: readonly [number, number]): boolean {
  return Number.isFinite(valor) && valor >= min && valor <= max;
}

// Fora do componente de propósito: definido dentro, cada render criaria um tipo novo e o input perderia o foco.
function Campo({
  campo,
  rotulo,
  ajuda,
  erro,
  children,
}: {
  campo: keyof HoraExtraCfg;
  rotulo: string;
  ajuda: string;
  erro?: string;
  children: ReactNode;
}) {
  return (
    <div>
      <label htmlFor={`hora-extra-${campo}`} className={LABEL}>
        {rotulo}
      </label>
      {children}
      {erro ? <p className="mt-1 text-xs text-red">{erro}</p> : <p className="mt-1 text-xs text-muted">{ajuda}</p>}
    </div>
  );
}

/**
 * Feature 374 — os dois números da hora extra no dia do evento. A prévia é calculada no
 * servidor com os números em teste (antes de salvar), para a tela não reescrever a regra.
 */
export function HoraExtraConfigCard({
  horaExtra,
  erros,
  onChange,
}: {
  horaExtra: HoraExtraCfg;
  erros: Record<string, string>;
  onChange: (horaExtra: HoraExtraCfg) => void;
}) {
  const valido = naFaixa(horaExtra.ajuste, FAIXA.ajuste) && naFaixa(horaExtra.markup, FAIXA.markup);
  // A prévia espera a pessoa parar de digitar e só pede número dentro da faixa.
  const [emTeste, setEmTeste] = useState<HoraExtraCfg | null>(valido ? horaExtra : null);
  useEffect(() => {
    const espera = window.setTimeout(
      () => setEmTeste(valido ? { ajuste: horaExtra.ajuste, markup: horaExtra.markup } : null),
      ESPERA_DA_PREVIA_MS,
    );
    return () => window.clearTimeout(espera);
  }, [horaExtra.ajuste, horaExtra.markup, valido]);
  const previa = usePreviaDaHoraExtra(emTeste?.ajuste ?? null, emTeste?.markup ?? null);

  const numero = (campo: keyof HoraExtraCfg) => (
    <input
      id={`hora-extra-${campo}`}
      type="number"
      inputMode="decimal"
      step="0.05"
      min={FAIXA[campo][0]}
      max={FAIXA[campo][1]}
      className={INPUT_PRECOS}
      aria-invalid={Boolean(erros[`hora_extra.${campo}`]) || !naFaixa(horaExtra[campo], FAIXA[campo])}
      value={Number.isFinite(horaExtra[campo]) ? horaExtra[campo] : ""}
      onChange={(e) => onChange({ ...horaExtra, [campo]: e.target.value === "" ? NaN : Number(e.target.value) })}
    />
  );

  return (
    <div className="grid items-start gap-4 [&>*]:min-w-0 xl:grid-cols-2">
      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Regra</CardTitle>
          <p className="text-xs text-muted">
            A hora extra de cada pessoa é o cachê de 4h da função ÷ 4 × ajuste, arredondado para cima
            de R$ 10 em R$ 10. A cliente paga a soma das funções vendidas × markup. Vale só para
            pedido feito no dia do evento, em blocos de 30 minutos.
          </p>
        </CardHeader>
        <CardContent className="grid gap-4 sm:grid-cols-2">
          <Campo
            campo="ajuste"
            rotulo="Ajuste do cachê"
            ajuda="De 0,5 a 3. Com 1, a hora extra é o cachê de 4h ÷ 4."
            erro={erros["hora_extra.ajuste"]}
          >
            {numero("ajuste")}
          </Campo>
          <Campo
            campo="markup"
            rotulo="Markup da hora extra"
            ajuda="De 1 a 3. Com 1,5, a cliente paga uma vez e meia a soma das funções."
            erro={erros["hora_extra.markup"]}
          >
            {numero("markup")}
          </Campo>
        </CardContent>
      </Card>

      <Card>
        <CardHeader className="pb-3">
          <CardTitle className="text-base">Prévia por hora</CardTitle>
          <p className="text-xs text-muted">Com os números informados, antes de salvar.</p>
        </CardHeader>
        <CardContent className="p-0">
          {!valido ? (
            <p className="px-4 pb-4 text-sm text-muted">Informe os dois números dentro da faixa para ver a prévia.</p>
          ) : previa.isError ? (
            <p className="px-4 pb-4 text-sm text-red" role="alert">
              Não foi possível calcular a prévia. Tente novamente.
            </p>
          ) : !previa.data ? (
            <div className="px-4 pb-4">
              <Skeleton className="h-40 w-full" />
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-line text-left text-xs text-muted">
                    <th className="px-4 py-2 font-medium">Função</th>
                    <th className="px-4 py-2 text-right font-medium">Pessoa recebe</th>
                    <th className="px-4 py-2 text-right font-medium">Cliente paga</th>
                  </tr>
                </thead>
                <tbody>
                  {previa.data.linhas.map((linha) => (
                    <tr key={linha.funcao} className="border-b border-line last:border-0">
                      <td className="px-4 py-2 text-ink">{linha.funcao}</td>
                      <td className="whitespace-nowrap px-4 py-2 text-right text-ink">R$ {formatBRL(linha.valor_hora)}</td>
                      <td className="whitespace-nowrap px-4 py-2 text-right text-ink">R$ {formatBRL(linha.cliente_hora)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
