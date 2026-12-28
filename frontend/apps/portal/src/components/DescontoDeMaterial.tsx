import { Link } from "react-router-dom";
import { formatBRL } from "@manto/money";
import type { PortalRole } from "../lib/portalAgenda";

/**
 * O desconto de cobrança de material neste cachê (feature 399) — fonte única para Convites,
 * Agenda e Histórico, como a `CacheLine`.
 *
 * Dois estados: previsto (o cachê ainda não foi pago; a produção desconta quando pagar) e já
 * descontado. Nos dois a linha diz quanto sai e quanto a pessoa recebe, e leva à tela das
 * cobranças. Sem desconto, nada aparece. Os campos são opcionais porque backend e bundle sobem
 * como serviços separados.
 */
export function descontoDoCache(role: PortalRole): { valor: number; previsto: boolean; liquido: number } {
  const descontado = role.cache_descontado ?? 0;
  const previsto = role.cache_desconto_previsto ?? 0;
  const valor = descontado > 0 ? descontado : previsto;
  return { valor, previsto: descontado <= 0, liquido: Math.max(role.cache_total - valor, 0) };
}

export function DescontoDeMaterial({
  role,
  abatido = false,
  className,
}: {
  role: PortalRole;
  /**
   * O número ao lado já é o líquido (o "Você recebe" do convite). A linha então explica de onde
   * ele veio, em vez de repetir "você recebe" com outro valor.
   */
  abatido?: boolean;
  className?: string;
}) {
  const { valor, previsto, liquido } = descontoDoCache(role);
  if (valor <= 0) return null;

  const pago = role.payment_status === "pago";
  const desconto = `${previsto ? "desconto previsto" : "desconto"} de R$ ${formatBRL(valor)} por cobrança de material`;
  const texto = abatido
    ? `Já com o ${desconto}. O valor combinado é de R$ ${formatBRL(role.cache_total)}.`
    : previsto
      ? `Desconto previsto de R$ ${formatBRL(valor)} por cobrança de material. Você recebe R$ ${formatBRL(liquido)}.`
      : `Desconto de R$ ${formatBRL(valor)} por cobrança de material. ${
          pago ? "Você recebeu" : "Você recebe"
        } R$ ${formatBRL(pago ? (role.cache_recebido ?? liquido) : liquido)}.`;

  return (
    <Link
      to="/cobrancas"
      className={`flex min-h-[44px] w-full items-center text-xs text-gold-ink ${className ?? ""}`}
    >
      <span>
        {texto} <span className="font-medium underline">Ver cobrança</span>
      </span>
    </Link>
  );
}
