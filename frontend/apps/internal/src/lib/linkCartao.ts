import { useMutation, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type { EventoDetalhe } from "./agenda";
import { invalidarFinanceiro } from "./financeiro";

/**
 * Link de cartão da venda (feature 382, Entrega 2). Contrato:
 * `specs/382-cotacao-e-link-de-cartao/contracts/api-382.md`.
 *
 * O link nasce na InfinitePay pelo valor que a Manto quer receber; a taxa do parcelamento é da cliente. Quando a
 * operadora confirma o pagamento, o servidor lança o valor na venda sozinho — a tela só mostra.
 */

export type SituacaoDoLink = "aguardando" | "pago" | "cancelado" | "vencido";

export interface LinkCartaoItem {
  id: number;
  valor: number;
  situacao: SituacaoDoLink;
  /** Só enquanto o link aguarda pagamento. */
  url: string | null;
  /** Texto pronto para o WhatsApp, montado no servidor; só enquanto o link aguarda. */
  mensagem: string | null;
  criado_em: string;
  criado_por: string | null;
  valido_ate: string;
  pago_em: string | null;
  /** O que a cliente pagou, com a taxa. O lançado na venda é `valor`. */
  valor_pago: number | null;
  parcelas: number | null;
  forma: string | null;
  recibo_url: string | null;
  /** `null` no link pago com o evento cancelado: o valor não foi lançado. */
  pagamento_id: number | null;
  pendencia: string | null;
  pendencia_texto: string | null;
  pode_cancelar: boolean;
}

export interface LinksCartao {
  /** Há chave da InfinitePay configurada. Sem ela a tela não oferece o botão. */
  disponivel: boolean;
  pode_gerar: boolean;
  /** O que falta da venda: o valor sugerido e o teto do link. */
  falta: number;
  valido_ate_sugerido: string;
  items: LinkCartaoItem[];
}

/** O link que originou um lançamento (parcelas e recibo), no item de pagamento do evento. */
export interface LinkDoPagamento {
  id: number;
  parcelas: number | null;
  forma: string | null;
  recibo_url: string | null;
  valor_pago: number | null;
  /** A hora do pagamento, em São Paulo. */
  pago_em: string | null;
}

/** "Cartão pelo link · 6x" ou "Pix pelo link". */
export function rotuloDaForma(forma: string | null, parcelas: number | null): string {
  if (forma === "pix") return "Pix pelo link";
  return parcelas ? `Cartão pelo link · ${parcelas}x` : "Cartão pelo link";
}

function useMutacaoDoEvento<TVars>(eventId: number, mutationFn: (vars: TVars) => Promise<EventoDetalhe>) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, TVars>({
    mutationFn,
    onSuccess: (atualizado) => {
      // O link pertence ao principal da venda: a resposta é do evento aberto; os outros do grupo releem.
      queryClient.setQueryData(["event", eventId], atualizado);
      queryClient.invalidateQueries({ queryKey: ["event"] });
      invalidarFinanceiro(queryClient);
    },
  });
}

export interface GerarLinkInput {
  valor: number;
  /** Uma por tentativa de mesmo valor: dois toques no botão devolvem o mesmo link. */
  chave: string;
  /** A pessoa viu o aviso de link aberto e quer trocar pelo novo. */
  confirmarOutro: boolean;
}

export function useGerarLinkCartao(eventId: number) {
  return useMutacaoDoEvento<GerarLinkInput>(eventId, ({ valor, chave, confirmarOutro }) =>
    apiFetch<EventoDetalhe>(`/api/events/${eventId}/links-cartao`, {
      method: "POST",
      body: JSON.stringify({ valor: valor.toFixed(2), chave, confirmar_outro: confirmarOutro }),
    }),
  );
}

export function useCancelarLinkCartao(eventId: number) {
  return useMutacaoDoEvento<number>(eventId, (linkId) =>
    apiFetch<EventoDetalhe>(`/api/links-cartao/${linkId}/cancelar`, { method: "POST" }),
  );
}
