import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import { invalidarFinanceiro } from "./financeiro";

/**
 * Valores fechados de cachê por pessoa (feature 401). A conta é toda do servidor: ele divide o valor
 * nas vagas e recusa o que não fecha; a tela mostra e manda o que o Superadmin marcou.
 */
export type SituacaoDoValor = "nao_pago" | "no_banco" | "pago";

export interface PacoteResumo {
  id: number;
  nome: string;
  inicio: string;
  fim: string;
  /** `null` = cada pessoa recebe na data do último evento dela. */
  data_pagamento: string | null;
  pessoas: number;
  total: number;
  situacao: SituacaoDoValor;
}

export interface VagaDaPessoa {
  role_id: number;
  event_id: number;
  titulo: string;
  inicio: string | null;
  funcao: string;
  /** A parte desta vaga na divisão: conta interna, nunca aparece no Portal. */
  parte: number;
  limite: number | null;
  /** O evento foi cancelado: a vaga fica só como registro, fora da divisão. */
  cancelado: boolean;
  /** Vaga de apoio que o pacote criou; desmarcar exclui. */
  criada: boolean;
}

export interface PessoaDoPacote {
  id: number;
  talent_id: number;
  nome: string;
  foto: string | null;
  sem_pix: boolean;
  valor: number;
  observacao: string | null;
  situacao: SituacaoDoValor;
  data_pagamento: string | null;
  divisao_manual: boolean;
  soma: number;
  pago_a_mais: number | null;
  vagas: VagaDaPessoa[];
}

export interface VagaDoEvento {
  role_id: number;
  funcao: string;
  apoio: boolean;
  talent_id: number | null;
  talento: string | null;
  cache: number | null;
  /** Quem, neste pacote, recebe por esta vaga. */
  pessoa_id: number | null;
  /** O nome do outro valor fechado que já cobre a vaga. */
  outro_pacote: string | null;
  situacao: SituacaoDoValor;
}

export interface EventoDoPacote {
  id: number;
  titulo: string;
  inicio: string | null;
  local: string | null;
  vagas: VagaDoEvento[];
}

export interface PacoteDetalhe {
  id: number;
  nome: string;
  inicio: string;
  fim: string;
  data_pagamento: string | null;
  pode_editar: boolean;
  /** `tabela`, `venda` e `elenco` só chegam para o Superadmin. */
  resumo: { total: number; eventos: number; tabela?: number; venda?: number; elenco?: number };
  pessoas: PessoaDoPacote[];
  eventos: EventoDoPacote[];
  avisos: string[];
}

export interface PacoteInput {
  nome: string;
  inicio: string;
  fim: string;
  data_pagamento: string | null;
}

export type VagaPedida = { role_id: number } | { event_id: number; funcao: string };

export interface PessoaInput {
  valor?: number;
  observacao?: string;
  vagas?: VagaPedida[];
  /** `{role_id: parte}` com a soma igual ao valor; `null` volta à divisão automática. */
  divisao?: Record<string, number> | null;
}

export const SITUACAO_LABEL: Record<SituacaoDoValor, string> = {
  nao_pago: "Não pago",
  no_banco: "No banco",
  pago: "Pago",
};

export const SITUACAO_TOM: Record<SituacaoDoValor, "neutral" | "blue" | "green"> = {
  nao_pago: "neutral",
  no_banco: "blue",
  pago: "green",
};

const BASE = "/api/financeiro/valores-fechados";
const KEY = ["valores-fechados"] as const;

/** "24/12 às 19:30" — a mesma casa aparece várias vezes na noite; a hora é o que as distingue. */
export function quando(iso: string | null): string {
  const m = iso?.match(/^\d{4}-(\d{2})-(\d{2})T(\d{2}):(\d{2})/);
  return m ? `${m[2]}/${m[1]} às ${m[3]}:${m[4]}` : "Sem data";
}

export function contar(n: number, um: string, varios: string): string {
  return n === 1 ? `1 ${um}` : `${n} ${varios}`;
}

export function useValoresFechados() {
  return useQuery({
    queryKey: [...KEY, "lista"],
    queryFn: () => apiFetch<{ pode_editar: boolean; pacotes: PacoteResumo[] }>(BASE),
  });
}

export function useValorFechado(id: number) {
  return useQuery({
    queryKey: [...KEY, id],
    queryFn: () => apiFetch<PacoteDetalhe>(`${BASE}/${id}`),
    enabled: Number.isInteger(id) && id > 0,
  });
}

/** Toda escrita mexe em cachê e em escala: a Planilha e a agenda releem junto. */
function useEscrita<V, R>(fn: (v: V) => Promise<R>) {
  const queryClient = useQueryClient();
  return useMutation<R, Error, V>({
    mutationFn: fn,
    onSuccess: () => {
      invalidarFinanceiro(queryClient);
      queryClient.invalidateQueries({ queryKey: ["event"] });
      queryClient.invalidateQueries({ queryKey: ["events"] });
    },
    // A recusa por algo que mudou (vaga ocupada, já no banco) pede a tela de agora.
    onError: () => queryClient.invalidateQueries({ queryKey: KEY }),
  });
}

const json = (method: string, corpo?: unknown) => ({
  method,
  ...(corpo === undefined ? {} : { body: JSON.stringify(corpo) }),
});

export function useSalvarPacote() {
  return useEscrita(({ id, ...corpo }: PacoteInput & { id?: number }) =>
    apiFetch<PacoteDetalhe>(id ? `${BASE}/${id}` : BASE, json(id ? "PATCH" : "POST", corpo)),
  );
}

export function useExcluirPacote() {
  return useEscrita((id: number) => apiFetch<{ ok: boolean }>(`${BASE}/${id}`, json("DELETE")));
}

export function useSalvarPessoa(pacoteId: number) {
  return useEscrita(({ id, ...corpo }: PessoaInput & { id?: number; talent_id?: number }) =>
    apiFetch<PacoteDetalhe>(
      id ? `${BASE}/${pacoteId}/pessoas/${id}` : `${BASE}/${pacoteId}/pessoas`,
      json(id ? "PATCH" : "POST", corpo),
    ),
  );
}

export function useTirarPessoa(pacoteId: number) {
  return useEscrita((id: number) =>
    apiFetch<PacoteDetalhe>(`${BASE}/${pacoteId}/pessoas/${id}`, json("DELETE")),
  );
}
