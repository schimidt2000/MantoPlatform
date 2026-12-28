import { Input } from "@manto/ui";
import { formatBRL, MoneyInput } from "@manto/money";

const LABEL = "mb-1 block text-xs font-semibold uppercase text-muted";
const FIELD =
  "h-10 w-full rounded-md border border-line bg-panel px-3 text-sm text-ink focus:outline-none focus:ring-2 focus:ring-blue";

export interface CreditoState {
  ligado: boolean;
  valor: number;
  /** `AAAA-MM-DD`; vazio = o servidor usa os 12 meses. */
  validade: string;
}

export const CREDITO_VAZIO: CreditoState = { ligado: false, valor: 0, validade: "" };

/** O que cabe de crédito depois da devolução, em centavos inteiros (a trava é a do servidor). */
export function restante(maximo: number, devolve: number): number {
  return Math.max(0, Math.round(maximo * 100) - Math.round(devolve * 100)) / 100;
}

interface CreditoBlocoProps {
  state: CreditoState;
  onChange: (patch: Partial<CreditoState>) => void;
  /** Quanto pode virar crédito agora; `null` quando a tela não sabe (o pedido do Comercial). */
  maximo: number | null;
  validadePadrao: string;
  /** Por que não é possível deixar crédito (sem cliente, sem pagamento): desabilita e explica. */
  motivoBloqueio?: string | null;
  /** O nome da cliente que fica com o crédito. */
  cliente?: string | null;
  /** Nota sobre crédito já usado nesta festa. */
  nota?: string | null;
  erros: Record<string, string>;
  prefixo: string;
}

/** "Deixar crédito para outra festa" (feature 400): o mesmo bloco no cancelar, no pedido e na redução. */
export function CreditoBloco({
  state,
  onChange,
  maximo,
  validadePadrao,
  motivoBloqueio,
  cliente,
  nota,
  erros,
  prefixo,
}: CreditoBlocoProps) {
  const bloqueado = Boolean(motivoBloqueio);
  return (
    <fieldset className="rounded-md border border-line p-3">
      <legend className="px-1 text-xs font-semibold uppercase text-muted">Crédito para outra festa</legend>
      <label className={`flex min-h-11 items-start gap-2 text-sm ${bloqueado ? "opacity-60" : "cursor-pointer"}`}>
        <input
          type="checkbox"
          className="mt-1 h-4 w-4"
          checked={state.ligado}
          disabled={bloqueado}
          onChange={(e) =>
            onChange(
              e.target.checked
                ? { ligado: true, valor: state.valor || maximo || 0, validade: state.validade || validadePadrao }
                : { ligado: false },
            )
          }
        />
        <span>
          <span className="block font-semibold text-ink">Deixar crédito para outra festa</span>
          <span className="block text-xs text-muted">
            {motivoBloqueio ?? `O valor fica guardado${cliente ? ` para ${cliente}` : ""}, com certificado para enviar.`}
          </span>
        </span>
      </label>
      {nota && (
        <p className="mt-1 text-xs text-gold-ink" role="note">
          {nota}
        </p>
      )}
      {state.ligado && (
        <div className="mt-3 grid gap-3 sm:grid-cols-2">
          <div>
            <label className={LABEL} htmlFor={`${prefixo}-credito-valor`}>
              Valor do crédito
            </label>
            <MoneyInput
              id={`${prefixo}-credito-valor`}
              className={FIELD}
              value={state.valor}
              onValueChange={(valor) => onChange({ valor })}
              aria-invalid={Boolean(erros.credito_valor)}
            />
            {maximo !== null && state.valor !== maximo && (
              <button
                type="button"
                className="mt-1 text-xs text-blue underline"
                onClick={() => onChange({ valor: maximo })}
              >
                Usar o máximo: R$ {formatBRL(maximo)}
              </button>
            )}
            {erros.credito_valor && (
              <p className="mt-1 text-xs text-red" role="alert">
                {erros.credito_valor}
              </p>
            )}
          </div>
          <div>
            <label className={LABEL} htmlFor={`${prefixo}-credito-validade`}>
              Válido até
            </label>
            <Input
              id={`${prefixo}-credito-validade`}
              type="date"
              value={state.validade}
              onChange={(e) => onChange({ validade: e.target.value })}
              aria-invalid={Boolean(erros.credito_validade)}
            />
            {erros.credito_validade && (
              <p className="mt-1 text-xs text-red" role="alert">
                {erros.credito_validade}
              </p>
            )}
          </div>
        </div>
      )}
      {erros.credito_cliente && (
        <p className="mt-1 text-xs text-red" role="alert">
          {erros.credito_cliente}
        </p>
      )}
    </fieldset>
  );
}
