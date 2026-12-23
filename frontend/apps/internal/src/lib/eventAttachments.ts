import { useMutation, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type { EventoDetalhe } from "./agenda";
import { invalidarFinanceiro } from "./financeiro";

/**
 * Hooks de upload e gestão de anexos do evento (feature 153): nota fiscal, contrato,
 * comprovante de pagamento e reembolso. Mesmo padrão de `eventOps.ts`/`observations.ts` —
 * `useMutation` + `onSuccess → queryClient.setQueryData(["event", id], updated)`. As mutações
 * de upload enviam `FormData` (o `apiFetch` detecta e não força `Content-Type`, ver
 * `packages/api-client/src/client.ts`).
 *
 * Cada upload existe também como **função solta** (`enviarComprovante`, `enviarContrato`,
 * `enviarReembolso`), que recebe o `eventId` como argumento. É o que a tela de CRIAÇÃO usa: lá o
 * evento só ganha id na resposta do `POST /api/events`, e um hook criado com o id do render
 * anterior ainda estaria preso em `0` quando os anexos sobem — era esse o bug que fazia todo
 * comprovante falhar logo depois de "evento criado".
 */

export function enviarComprovante(
  eventId: number,
  { amount, file, contaId, anexarA, forcarNovo, issRetido }: AddPaymentInput,
) {
  const form = new FormData();
  form.append("amount", String(amount));
  form.append("file", file);
  // Feature 397: o ISS que a cliente reteve neste pagamento. Sem valor, o campo nem vai.
  if (issRetido) form.append("iss_retido", String(issRetido));
  // Feature 318: a conta que recebeu (opcional) e a resposta à "possível duplicata" com o PIX.
  if (contaId) form.append("conta_id", String(contaId));
  if (anexarA) form.append("anexar_a", String(anexarA));
  if (forcarNovo) form.append("forcar_novo", "1");
  return apiFetch<EventoDetalhe>(`/api/events/${eventId}/payments`, { method: "POST", body: form });
}

export function enviarContrato(eventId: number, { file, is_signed }: AddContractInput) {
  const form = new FormData();
  form.append("file", file);
  if (is_signed) form.append("is_signed", "true");
  return apiFetch<EventoDetalhe>(`/api/events/${eventId}/contracts`, { method: "POST", body: form });
}

export function enviarReembolso(
  eventId: number,
  { description, amount, file }: AddReimbursementInput,
) {
  const form = new FormData();
  form.append("description", description);
  form.append("amount", String(amount));
  if (file) form.append("file", file);
  return apiFetch<EventoDetalhe>(`/api/events/${eventId}/reimbursements`, {
    method: "POST",
    body: form,
  });
}

function useEventMutation<TVars>(
  eventId: number,
  mutationFn: (vars: TVars) => Promise<EventoDetalhe>,
  { mudaCobranca = false }: { mudaCobranca?: boolean } = {},
) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, TVars>({
    mutationFn,
    onSuccess: (updated) => {
      queryClient.setQueryData(["event", eventId], updated);
      // Comprovante muda o recebido do grupo: a linha de Cobranças sai ou muda (feature 299).
      if (mudaCobranca) queryClient.invalidateQueries({ queryKey: ["dashboard"] });
      // Feature 306: no grupo e no cancelado, o comprovante (e o reembolso, a nota, a parcela)
      // muda também o principal, o retido e a comissão — as telas do financeiro e de vendas.
      queryClient.invalidateQueries({ queryKey: ["event"] });
      queryClient.invalidateQueries({ queryKey: ["vendas-dashboard"] });
      queryClient.invalidateQueries({ queryKey: ["cancelamentos"] });
      invalidarFinanceiro(queryClient);
    },
  });
}

// ── Nota fiscal ───────────────────────────────────────────────────────────────

export interface AddInvoiceInput {
  amount?: number;
  issue_date?: string;
  file?: File;
}

export function useAddInvoice(eventId: number) {
  return useEventMutation<AddInvoiceInput>(eventId, (input) => {
    const form = new FormData();
    if (input.amount !== undefined) form.append("amount", String(input.amount));
    if (input.issue_date) form.append("issue_date", input.issue_date);
    if (input.file) form.append("file", input.file);
    return apiFetch<EventoDetalhe>(`/api/events/${eventId}/invoices`, { method: "POST", body: form });
  });
}

// ── Contrato ──────────────────────────────────────────────────────────────────

export interface AddContractInput {
  file: File;
  /** Feature 184 — marca o contrato como já assinado no momento do envio (distinto do toggle
   * pós-criação, restrito a superadmin). */
  is_signed?: boolean;
}

// Feature 317: o anexo marcado à mão muda a situação do contrato na Home ("Venda sem contrato",
// "Para cobrar") — por isso o contrato também invalida o painel.
export function useAddContract(eventId: number) {
  return useEventMutation<AddContractInput>(eventId, (input) => enviarContrato(eventId, input), {
    mudaCobranca: true,
  });
}

export function useDeleteContract(eventId: number) {
  return useEventMutation<number>(
    eventId,
    (contractId) => apiFetch<EventoDetalhe>(`/api/contracts/${contractId}`, { method: "DELETE" }),
    { mudaCobranca: true },
  );
}

export function useToggleContractSigned(eventId: number) {
  return useEventMutation<number>(
    eventId,
    (contractId) =>
      apiFetch<EventoDetalhe>(`/api/contracts/${contractId}/toggle-signed`, { method: "POST" }),
    { mudaCobranca: true },
  );
}

// ── Pagamento (comprovante de cachê) ────────────────────────────────────────────

export interface AddPaymentInput {
  amount: number;
  file: File;
  /** Feature 318: conta da empresa que recebeu (opcional). */
  contaId?: number | null;
  /** Feature 318: anexa o arquivo ao pagamento de PIX que já entrou (não cria outro). */
  anexarA?: number | null;
  /** Feature 318: "Não, é outro pagamento" — cria mesmo com PIX de mesmo valor na venda. */
  forcarNovo?: boolean;
  /**
   * Feature 397: ISS retido pelo tomador neste pagamento (a cliente pagou a nota já sem o imposto).
   * Abate do que falta da venda sem contar como dinheiro recebido. Zero ou ausente = sem retenção.
   */
  issRetido?: number;
}

/** O pagamento de PIX que o 409 `possivel_duplicata` devolve (feature 318). */
export interface PossivelDuplicata {
  id: number;
  valor: string;
  conta: string | null;
  recebido_em: string | null;
  pagador: string | null;
}

export function useAddPayment(eventId: number) {
  return useEventMutation<AddPaymentInput>(eventId, (input) => enviarComprovante(eventId, input), {
    mudaCobranca: true,
  });
}

export function useEditPayment(eventId: number) {
  // Feature 397: `issRetido` ausente não manda a chave (o servidor mantém o gravado); zero retira.
  return useEventMutation<{ paymentId: number; amount: number; issRetido?: number }>(
    eventId,
    ({ paymentId, amount, issRetido }) =>
      apiFetch<EventoDetalhe>(`/api/payments/${paymentId}`, {
        method: "PATCH",
        body: JSON.stringify(
          issRetido === undefined ? { amount } : { amount, iss_retido: issRetido || null },
        ),
      }),
    { mudaCobranca: true },
  );
}

export function useDeletePayment(eventId: number) {
  return useEventMutation<number>(
    eventId,
    (paymentId) => apiFetch<EventoDetalhe>(`/api/payments/${paymentId}`, { method: "DELETE" }),
    { mudaCobranca: true },
  );
}

// ── Reembolso ─────────────────────────────────────────────────────────────────

export interface AddReimbursementInput {
  description: string;
  amount: number;
  file?: File;
}

export function useAddReimbursement(eventId: number) {
  return useEventMutation<AddReimbursementInput>(eventId, (input) =>
    enviarReembolso(eventId, input),
  );
}

export interface CollectReimbursementInput {
  reimbursementId: number;
  collected_amount: number;
  file: File;
}

export function useCollectReimbursement(eventId: number) {
  return useEventMutation<CollectReimbursementInput>(
    eventId,
    ({ reimbursementId, collected_amount, file }) => {
      const form = new FormData();
      form.append("collected_amount", String(collected_amount));
      form.append("file", file);
      return apiFetch<EventoDetalhe>(`/api/reimbursements/${reimbursementId}/collect`, {
        method: "POST",
        body: form,
      });
    },
  );
}

export function useDeleteReimbursement(eventId: number) {
  return useEventMutation<number>(eventId, (reimbursementId) =>
    apiFetch<EventoDetalhe>(`/api/reimbursements/${reimbursementId}`, { method: "DELETE" }),
  );
}
