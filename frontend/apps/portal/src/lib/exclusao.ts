import { useMutation } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/**
 * Exclusão de conta (feature 386, Entrega 3). O que sai e o que fica é premissa da decisão b do
 * dono (`specs/386-app-celular/data-model.md` §5), espelhada no servidor em `exclusao_ops.py`.
 */

/** Dias para a Manto concluir a exclusão (`PRAZO_DA_EXCLUSAO_DIAS` no servidor). */
export const DIAS_PARA_CONCLUIR = 30;

/** Anos de guarda dos registros de pagamento. Premissa da decisão b, a confirmar com o contador. */
export const ANOS_DE_GUARDA = 5;

/** Resposta do pedido feito com login: a data limite da conclusão, `AAAA-MM-DD`. */
export interface PrazoDaExclusao {
  prazo_em: string;
}

/** O artista confirma com a senha; o acesso acaba na hora. */
export function useExcluirMinhaConta() {
  return useMutation<PrazoDaExclusao, Error, string>({
    mutationFn: (senha) =>
      apiFetch<PrazoDaExclusao>("/api/portal/conta/excluir", {
        method: "POST",
        body: JSON.stringify({ senha }),
      }),
  });
}

/** Pedido pela página pública: a resposta é a mesma exista a conta ou não. */
export function usePedidoPelaPagina() {
  return useMutation<{ recebido: boolean }, Error, string>({
    mutationFn: (identificacao) =>
      apiFetch<{ recebido: boolean }>("/api/publico/pedido-de-exclusao", {
        method: "POST",
        body: JSON.stringify({ identificacao }),
      }),
  });
}

/** `2027-01-16` → `16/01/2027`. */
export function dataDoPrazo(iso: string): string {
  const [ano, mes, dia] = iso.split("-");
  return ano && mes && dia ? `${dia}/${mes}/${ano}` : iso;
}
