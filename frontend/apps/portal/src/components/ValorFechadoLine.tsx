import { Badge } from "@manto/ui";
import { formatBRL } from "@manto/money";
import { situacaoDoValorFechado, type ValorFechadoDoPortal } from "../lib/portalAgenda";

/** "por 5 eventos" — o valor é um só; a frase diz quantos eventos ele paga. */
export function porQuantosEventos(fechado: ValorFechadoDoPortal): string {
  return fechado.eventos === 1 ? "por 1 evento" : `por ${fechado.eventos} eventos`;
}

/**
 * O valor fechado da pessoa (feature 401), no lugar do cachê do evento. Aparece igual em cada evento
 * que ele cobre, por isso a frase diz que o valor é por todos eles. A divisão entre os eventos é conta
 * interna da produção e não vem para cá.
 */
export function ValorFechadoLine({
  fechado,
  variant = "linha",
  payment = false,
}: {
  fechado: ValorFechadoDoPortal;
  variant?: "destaque" | "linha";
  payment?: boolean;
}) {
  const situacao = situacaoDoValorFechado(fechado);
  const desconto = fechado.descontado || fechado.desconto_previsto;
  const detalhes = (
    <>
      {fechado.observacao && <p className="w-full text-xs text-muted">{fechado.observacao}</p>}
      {desconto > 0 && (
        <p className="w-full text-xs text-muted">
          Desconto de material: R$ {formatBRL(desconto)}. Você recebe R${" "}
          {formatBRL(Math.max(fechado.valor - desconto, 0))}.
        </p>
      )}
    </>
  );

  if (variant === "destaque") {
    return (
      <div className="rounded-lg border border-line bg-surface-2 px-3 py-2.5">
        <p className="text-xs font-medium uppercase tracking-wide text-muted">Você recebe</p>
        <p className="text-2xl font-semibold tabular-nums text-ink">
          R$ {formatBRL(Math.max(fechado.valor - desconto, 0))}
        </p>
        <p className="text-xs text-muted">
          {fechado.nome}, {porQuantosEventos(fechado)}
        </p>
        {detalhes}
      </div>
    );
  }

  return (
    <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
      <p className="text-sm text-ink">
        {fechado.nome}{" "}
        <strong className="font-semibold tabular-nums">R$ {formatBRL(fechado.valor)}</strong>{" "}
        {porQuantosEventos(fechado)}
      </p>
      {payment && (
        <Badge tone={situacao === "Pago" ? "green" : "neutral"}>{situacao.toUpperCase()}</Badge>
      )}
      {payment && situacao === "Pago em parte" && (
        <span className="w-full text-xs text-muted">
          R$ {formatBRL(fechado.recebido)} recebidos · R$ {formatBRL(fechado.a_receber)} a receber
        </span>
      )}
      {detalhes}
    </div>
  );
}
