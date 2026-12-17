import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/**
 * Pedidos de exclusão de conta (feature 386, Entrega 3). Contrato em
 * `specs/386-app-celular/contracts/api.md` §3; regra em `app/app_celular/exclusao_ops.py`.
 */

export type QuemPediu = "artista" | "equipe" | "pagina";
export type SituacaoDoPedido = "aberto" | "concluido" | "recusado";

export interface CandidatoDoPedido {
  tipo: "artista" | "equipe";
  id: number;
  nome: string;
}

export interface PedidoDeExclusao {
  id: number;
  quem: QuemPediu;
  nome: string | null;
  /** O que foi digitado na página pública (CPF só com dígitos ou e-mail). */
  identificacao: string | null;
  origem: "app" | "pagina";
  situacao: SituacaoDoPedido;
  talent_id: number | null;
  user_id: number | null;
  criado_em: string;
  prazo_em: string;
  atrasado: boolean;
  concluido_em: string | null;
  motivo_recusa: string | null;
  /** Só no pedido da página ainda sem dono: fichas que batem com a identificação. */
  candidatos?: CandidatoDoPedido[];
}

const CHAVE = ["admin", "pedidos-de-exclusao"] as const;

/** Lista do Superadmin: abertos primeiro, prazo mais perto em cima. */
export function usePedidosDeExclusao() {
  return useQuery<PedidoDeExclusao[]>({
    queryKey: CHAVE,
    queryFn: async () =>
      (await apiFetch<{ pedidos: PedidoDeExclusao[] }>("/api/admin/pedidos-de-exclusao")).pedidos,
  });
}

export type AcaoNoPedido =
  | { acao: "concluir" }
  | { acao: "recusar"; motivo: string }
  | { acao: "ligar"; talent_id?: number; user_id?: number };

export function useAcaoNoPedido(pedidoId: number) {
  const queryClient = useQueryClient();
  return useMutation<void, Error, AcaoNoPedido>({
    mutationFn: ({ acao, ...corpo }) =>
      apiFetch<void>(`/api/admin/pedidos-de-exclusao/${pedidoId}/${acao}`, {
        method: "POST",
        body: JSON.stringify(corpo),
      }),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: CHAVE }),
  });
}

/** Alguém da equipe pede a exclusão da própria conta. Repetir devolve o mesmo pedido. */
export function usePedirExclusaoDaMinhaConta() {
  return useMutation<{ prazo_em: string }, Error, void>({
    mutationFn: () =>
      apiFetch<{ prazo_em: string }>("/api/conta/pedido-de-exclusao", {
        method: "POST",
        body: "{}",
      }),
  });
}

/** `2027-01-16` ou `2027-01-16T10:00:00` → `16/01/2027`. */
export function dataCurta(iso: string): string {
  const [ano, mes, dia] = iso.slice(0, 10).split("-");
  return ano && mes && dia ? `${dia}/${mes}/${ano}` : iso;
}
