import { Badge } from "@manto/ui";
import type { Credito } from "../../lib/creditos";

/** A situação do crédito em selo; "vencendo" diz quantos dias faltam. */
export function SituacaoDoCreditoBadge({ credito }: { credito: Pick<Credito, "situacao" | "faltam_dias"> }) {
  switch (credito.situacao) {
    case "vencido":
      return <Badge tone="red">Vencido</Badge>;
    case "vencendo":
      return (
        <Badge tone="gold">
          {credito.faltam_dias === 0
            ? "Vence hoje"
            : credito.faltam_dias === 1
              ? "Vence em 1 dia"
              : `Vence em ${credito.faltam_dias} dias`}
        </Badge>
      );
    case "zerado":
      return <Badge tone="neutral">Sem saldo</Badge>;
    default:
      return <Badge tone="green">Ativo</Badge>;
  }
}
