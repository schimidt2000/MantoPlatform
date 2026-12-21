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
export function DescontoDeMaterial({ role, className }: { role: PortalRole; className?: string }) {
  const descontado = role.cache_descontado ?? 0;
  const previsto = role.cache_desconto_previsto ?? 0;
  const valor = descontado > 0 ? descontado : previsto;
  if (valor <= 0) return null;

  const liquido = Math.max(role.cache_total - valor, 0);
  const pago = role.payment_status === "pago";
  const texto =
    descontado > 0
      ? `Desconto de R$ ${formatBRL(valor)} por cobrança de material. ${
          pago ? "Você recebeu" : "Você recebe"
        } R$ ${formatBRL(pago ? (role.cache_recebido ?? liquido) : liquido)}.`
      : `Desconto previsto de R$ ${formatBRL(valor)} por cobrança de material. Você recebe R$ ${formatBRL(liquido)}.`;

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
