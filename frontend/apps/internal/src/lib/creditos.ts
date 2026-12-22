import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useEffect, useState } from "react";
import { apiFetch, type ApiRequestError } from "@manto/api-client";
import { invalidarFinanceiro } from "./financeiro";
import { invalidarNotificacoes } from "./notificacoes";

/**
 * Crédito da cliente e redução da festa (feature 400). O dinheiro é todo do servidor: a tela mostra a
 * prévia que ele calcula e nunca decide saldo, comissão ou mínimo a resolver.
 */
export type SituacaoDoCredito = "ativo" | "vencendo" | "vencido" | "zerado";

/** O que a imagem pode mostrar — a lista é fechada no servidor (`credito_ops.certificado`). */
export interface CertificadoDoCredito {
  numero: string;
  cliente: string;
  saldo: number;
  valor_original: number;
  festa_em: string | null;
  emitido_em: string;
  validade: string;
  saldo_em: string;
}

export interface Credito {
  id: number;
  numero: string;
  cliente: { id: number; nome: string };
  origem: { id: number | null; titulo: string; data: string | null };
  tipo: string;
  valor: number;
  saldo: number;
  validade: string;
  situacao: SituacaoDoCredito;
  faltam_dias: number;
  criado_em: string;
  criado_por: string | null;
  certificado: CertificadoDoCredito;
}

export interface MovimentoDoCredito {
  id: number;
  tipo: string;
  valor: number;
  evento: { id: number; titulo: string } | null;
  de: string | null;
  ate: string | null;
  motivo: string | null;
  comissao: number | null;
  por: string | null;
  em: string;
  pode_desfazer: boolean;
}

export interface CreditoDetalhe extends Credito {
  extrato: MovimentoDoCredito[];
  comissao_do_encerramento: number;
  pode_decidir?: boolean;
}

export interface CreditosResposta {
  itens: Credito[];
  total_em_aberto: number;
  quantidade_em_aberto: number;
  vencidos: number;
  vencendo: number;
  pode_decidir: boolean;
}

export interface PedidoDeReducao {
  id: number;
  situacao: string;
  venda_antes: number;
  venda_nova: number;
  credito: number;
  validade: string | null;
  devolucao: number;
  motivo: string | null;
  pedido_por: string | null;
  pedido_em: string | null;
  nome?: string | null;
  pix?: string | null;
}

export interface UsoDoCredito {
  id: number;
  valor: number;
  numero: string;
  credito_id: number;
  em: string;
  por: string | null;
  pode_desfazer: boolean;
}

export interface CreditoDoEventoResposta {
  cliente: { id: number; nome: string } | null;
  falta_pagar: number;
  gerados: Credito[];
  usos: UsoDoCredito[];
  disponiveis: Credito[];
  vencidos: Credito[];
  validade_padrao: string;
  reducao: { motivo_de_nao_reduzir: string | null; pedido: PedidoDeReducao | null };
  pode_decidir: boolean;
}

export interface PreviaDaReducao {
  venda: number;
  pago: number;
  ja_devolvido: number;
  valida: boolean;
  validade_padrao: string;
  venda_nova?: number;
  sobra?: number;
  minimo_a_resolver?: number;
  falta_receber?: number;
  comissao_antes?: number;
  comissao_depois?: number;
  bvs?: { recebedor: string | null; antes: number; depois: number }[];
}

export interface ReducaoInput {
  venda_nova: number;
  motivo: string;
  credito?: { valor: number; validade?: string };
  devolucao?: { valor: number; nome: string; pix: string };
  venda_esperada?: number;
}

/** `AAAA-MM-DD…` → `DD/MM/AAAA` pela string: data pura com `new Date` mostraria o dia anterior. */
export function dataBr(iso: string | null | undefined): string {
  if (!iso) return "";
  const [ano, mes, dia] = iso.slice(0, 10).split("-");
  return dia ? `${dia}/${mes}/${ano}` : "";
}

type Cliente = ReturnType<typeof useQueryClient>;

/** Tudo que mostra o crédito, o recebido, a venda ou a comissão. */
export function invalidarCreditos(queryClient: Cliente) {
  for (const chave of [
    "creditos",
    "credito",
    "creditos-cliente",
    "credito-evento",
    "event",
    "agenda",
    "agenda-dia",
    "cancelamentos",
    "clientes-detail",
    "clientes-linha-do-tempo",
    "dashboard",
    "vendas-dashboard",
    "admin-desempenho",
    "evento-impacto-exclusao",
  ]) {
    queryClient.invalidateQueries({ queryKey: [chave] });
  }
  invalidarFinanceiro(queryClient);
  invalidarNotificacoes(queryClient);
}

export function useCreditos(todos: boolean) {
  return useQuery<CreditosResposta>({
    queryKey: ["creditos", todos],
    queryFn: () => apiFetch<CreditosResposta>(`/api/creditos${todos ? "?todos=1" : ""}`),
    placeholderData: keepPreviousData,
  });
}

export function useCredito(id: number | null) {
  return useQuery<CreditoDetalhe>({
    queryKey: ["credito", id],
    queryFn: () => apiFetch<CreditoDetalhe>(`/api/creditos/${id}`),
    enabled: id !== null,
  });
}

export function useCreditosDaCliente(clientId: number, enabled: boolean) {
  return useQuery<{ itens: Credito[]; saldo: number; pode_decidir: boolean }>({
    queryKey: ["creditos-cliente", clientId],
    queryFn: () => apiFetch(`/api/clientes/${clientId}/creditos`),
    enabled,
    retry: false,
  });
}

export function useCreditoDoEvento(eventId: number, enabled: boolean) {
  return useQuery<CreditoDoEventoResposta>({
    queryKey: ["credito-evento", eventId],
    queryFn: () => apiFetch<CreditoDoEventoResposta>(`/api/events/${eventId}/credito`),
    enabled,
    retry: false,
  });
}

function usePost<Resposta, Entrada>(rota: (entrada: Entrada) => { url: string; corpo?: unknown; metodo?: string }) {
  const queryClient = useQueryClient();
  return useMutation<Resposta, ApiRequestError, Entrada>({
    mutationFn: (entrada) => {
      const { url, corpo, metodo } = rota(entrada);
      return apiFetch<Resposta>(url, { method: metodo ?? "POST", body: JSON.stringify(corpo ?? {}) });
    },
    // Também na recusa: a causa comum é a tela velha (outra pessoa usou o saldo ou decidiu antes).
    onSettled: () => invalidarCreditos(queryClient),
  });
}

export function useUsarCredito(eventId: number) {
  return usePost<{ ok: true; credito: Credito }, { creditoId: number; valor: number }>(({ creditoId, valor }) => ({
    url: `/api/creditos/${creditoId}/usar`,
    corpo: { event_id: eventId, valor },
  }));
}

export function useDesfazerUso() {
  return usePost<{ ok: true; credito: Credito }, number>((usoId) => ({ url: `/api/creditos/usos/${usoId}/desfazer` }));
}

export function useProrrogarCredito(id: number) {
  return usePost<CreditoDetalhe, { validade: string }>((corpo) => ({ url: `/api/creditos/${id}/prorrogar`, corpo }));
}

export function useDevolverCredito(id: number) {
  return usePost<CreditoDetalhe, { valor: number; nome: string; pix: string; motivo?: string }>((corpo) => ({
    url: `/api/creditos/${id}/devolver`,
    corpo,
  }));
}

export function useEncerrarCredito(id: number) {
  return usePost<CreditoDetalhe, { motivo: string }>((corpo) => ({ url: `/api/creditos/${id}/encerrar`, corpo }));
}

export function useReduzirFesta(eventId: number) {
  return usePost<{ ok: true; credito: Credito | null; gasto_id: number | null; avisos: string[] }, ReducaoInput>(
    (corpo) => ({ url: `/api/events/${eventId}/reducao`, corpo }),
  );
}

export function usePedirReducao(eventId: number) {
  return usePost<{ ok: true; pedido: PedidoDeReducao }, ReducaoInput>((corpo) => ({
    url: `/api/events/${eventId}/reducao/pedido`,
    corpo,
  }));
}

export function useRecusarReducao(eventId: number) {
  return usePost<{ ok: true }, { motivo?: string }>((corpo) => ({
    url: `/api/events/${eventId}/reducao/pedido`,
    corpo,
    metodo: "DELETE",
  }));
}

/**
 * A prévia da redução, 400 ms depois da última tecla. `emDia` diz se o que está na tela é a conta do
 * valor de agora: confirmar sobre a anterior gravaria números que a tela não mostrou.
 */
export function usePreviaDaReducao(eventId: number, vendaNova: number, enabled: boolean) {
  const [atrasada, setAtrasada] = useState(vendaNova);
  useEffect(() => {
    const t = window.setTimeout(() => setAtrasada(vendaNova), 400);
    return () => window.clearTimeout(t);
  }, [vendaNova]);
  const query = useQuery<PreviaDaReducao, ApiRequestError>({
    queryKey: ["credito-evento", eventId, "previa", atrasada],
    queryFn: () =>
      apiFetch<PreviaDaReducao>(`/api/events/${eventId}/reducao/previa`, {
        method: "POST",
        body: JSON.stringify({ venda_nova: atrasada }),
      }),
    enabled,
    placeholderData: keepPreviousData,
    staleTime: 0,
    retry: false,
  });
  return { ...query, emDia: atrasada === vendaNova && !query.isFetching && !query.isPlaceholderData };
}
