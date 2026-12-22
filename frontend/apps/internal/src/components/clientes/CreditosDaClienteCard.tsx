import { Link } from "react-router-dom";
import { Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { formatBRL } from "@manto/money";
import { dataBr, useCreditosDaCliente } from "../../lib/creditos";
import { SituacaoDoCreditoBadge } from "../creditos/SituacaoDoCreditoBadge";

/** O crédito na ficha (feature 400). Some quando a cliente nunca teve crédito ou o papel não o vê. */
export function CreditosDaClienteCard({ clientId, enabled }: { clientId: number; enabled: boolean }) {
  const { data } = useCreditosDaCliente(clientId, enabled);
  if (!data || data.itens.length === 0) return null;
  return (
    <Card>
      <CardHeader>
        <CardTitle>Crédito</CardTitle>
      </CardHeader>
      <CardContent>
        <p className="mb-2 text-sm text-muted">
          Disponível para uma nova festa:{" "}
          <span className="font-semibold tabular-nums text-ink">R$ {formatBRL(data.saldo)}</span>
        </p>
        <ul className="divide-y divide-line">
          {data.itens.map((c) => (
            <li key={c.id} className="flex items-start justify-between gap-3 py-2 text-sm">
              <span className="min-w-0">
                <Link to={`/clientes/creditos?credito=${c.id}`} className="text-blue underline">
                  {c.numero}
                </Link>{" "}
                <span className="text-muted">{c.origem.titulo}</span>
                <span className="mt-0.5 flex flex-wrap items-center gap-2 text-xs text-muted">
                  <SituacaoDoCreditoBadge credito={c} /> até {dataBr(c.validade)}
                </span>
              </span>
              <span className="shrink-0 tabular-nums text-ink">R$ {formatBRL(c.saldo)}</span>
            </li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}
