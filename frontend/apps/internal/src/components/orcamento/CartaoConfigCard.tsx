import { Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import type { CartaoTaxas } from "../../lib/orcamento";
import { INPUT_PRECOS } from "./PriceTable";

const LABEL = "mb-1 block text-xs font-medium text-muted";

/**
 * Feature 382 — taxas do cartão em Configuração de Preços: uma por número de parcelas, de 1x a 12x. O servidor
 * valida item a item (`cartao.taxas.<n>`, n de 1 a 12) e o erro volta no próprio campo.
 */
export function CartaoConfigCard({
  cartao,
  erros,
  onChange,
}: {
  cartao: CartaoTaxas;
  erros: Record<string, string>;
  onChange: (cartao: CartaoTaxas) => void;
}) {
  const set = (indice: number, valor: number) =>
    onChange({ ...cartao, taxas: cartao.taxas.map((taxa, i) => (i === indice ? valor : taxa)) });
  const erroDaTabela = erros["cartao.taxas"];

  return (
    <Card>
      <CardHeader className="pb-3">
        <CardTitle className="text-base">Taxa por número de parcelas (%)</CardTitle>
        <p className="text-xs text-muted">
          A cotação soma a taxa inteira ao valor: quem paga é a cliente. Copie os percentuais da tabela do seu plano
          na InfinitePay sempre que ela mudar.
        </p>
      </CardHeader>
      <CardContent>
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-6">
          {cartao.taxas.map((taxa, indice) => {
            const parcelas = indice + 1;
            const erro = erros[`cartao.taxas.${parcelas}`];
            return (
              <div key={parcelas}>
                <label htmlFor={`cartao-taxa-${parcelas}`} className={LABEL}>
                  {parcelas === 1 ? "1x (à vista)" : `${parcelas}x`}
                </label>
                <input
                  id={`cartao-taxa-${parcelas}`}
                  type="number"
                  inputMode="decimal"
                  step="0.01"
                  min={0.01}
                  max={49.99}
                  className={`${INPUT_PRECOS} text-right${erro ? " border-red ring-1 ring-red" : ""}`}
                  aria-invalid={Boolean(erro)}
                  value={taxa}
                  onChange={(e) => set(indice, Number(e.target.value))}
                />
                {erro && <p className="mt-1 text-xs text-red">{erro}</p>}
              </div>
            );
          })}
        </div>
        {erroDaTabela && (
          <p className="mt-3 text-sm text-red" role="alert">
            {erroDaTabela}
          </p>
        )}
      </CardContent>
    </Card>
  );
}
