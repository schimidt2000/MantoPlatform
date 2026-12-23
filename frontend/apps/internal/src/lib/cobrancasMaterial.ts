import { useEffect, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import { formatBRL } from "@manto/money";

/**
 * Cobrança de material perdido ou danificado pela equipe (feature 399).
 *
 * A cobrança é registrada contra a ficha de artista, um Superadmin aprova e o saldo é quitado por
 * desconto nos próximos cachês (a Planilha de Pagamentos aplica sozinha) e/ou por pagamento direto.
 * Regra de negócio: `app/financeiro/cobranca_material_ops.py`.
 */

export type SituacaoCobranca = "aguardando_aprovacao" | "em_aberto" | "quitada" | "cancelada";
export type TipoCobranca = "perdido" | "danificado";
export type FormaCobranca = "desconto_cache" | "pagamento_direto";

export interface LancamentoCobranca {
  id: number;
  tipo: "desconto" | "pagamento";
  valor: number;
  data: string | null;
  evento_titulo: string | null;
  evento_data: string | null;
  personagem: string | null;
  event_id: number | null;
  comprovante: string | null;
  autor_nome: string;
}

export interface CobrancaMaterial {
  id: number;
  talento_id: number | null;
  talento_nome: string;
  material: string;
  tipo: TipoCobranca;
  event_id: number | null;
  evento_titulo: string | null;
  evento_data: string | null;
  valor: number;
  quitado: number;
  saldo: number;
  forma: FormaCobranca;
  /** `null` com a forma "desconto" = o cachê inteiro. */
  valor_por_cache: number | null;
  situacao: SituacaoCobranca;
  observacao: string;
  fotos: string[];
  autor_nome: string;
  criado_em: string | null;
  aprovada_em: string | null;
  aprovada_por_nome: string | null;
  cancelada_em: string | null;
  cancelada_por_nome: string | null;
  cancelamento_motivo: string | null;
  /** A pessoa marcou "Estou ciente" no Portal. Só registro: o desconto não espera por isso. */
  ciente_em: string | null;
  /** Em aberto com desconto, mas a pessoa não tem cachê a pagar na Planilha agora. */
  sem_cache_a_pagar: boolean;
  pode_alterar: boolean;
  pode_excluir: boolean;
  /** Só vem para Financeiro e Superadmin, e só no detalhe. */
  lancamentos?: LancamentoCobranca[];
}

export interface CobrancasResponse {
  items: CobrancaMaterial[];
  totais: {
    em_aberto: number;
    aguardando: number;
    quantidade_em_aberto: number;
    quantidade_aguardando: number;
  };
  pode: {
    aprovar: boolean;
    cancelar: boolean;
    registrar_pagamento: boolean;
    ver_lancamentos: boolean;
  };
}

export interface PessoaDaCobranca {
  id: number;
  nome: string;
  foto: string | null;
}

export interface EventoDaPessoa {
  event_id: number;
  titulo: string;
  data: string | null;
  personagem: string | null;
}

export const SITUACAO_LABEL: Record<SituacaoCobranca, string> = {
  aguardando_aprovacao: "Aguardando aprovação",
  em_aberto: "Em aberto",
  quitada: "Quitada",
  cancelada: "Cancelada",
};

export const SITUACAO_TOM: Record<SituacaoCobranca, "gold" | "blue" | "green" | "neutral"> = {
  aguardando_aprovacao: "gold",
  em_aberto: "blue",
  quitada: "green",
  cancelada: "neutral",
};

export const SITUACOES: SituacaoCobranca[] = ["aguardando_aprovacao", "em_aberto", "quitada", "cancelada"];

export const TIPO_LABEL: Record<TipoCobranca, string> = { perdido: "Perdido", danificado: "Danificado" };

/** Espelha `MAX_FOTOS` do núcleo. */
export const MAX_FOTOS = 6;
/** Espelha `ALLOWED_IMAGE_EXTENSIONS` (`app/storage.py`). */
export const ACEITA_FOTO = ".jpg,.jpeg,.png,.webp,.heic,.heif";
/** Espelha `ALLOWED_DOCUMENT_EXTENSIONS`: foto do papel ou PDF. */
export const ACEITA_COMPROVANTE = ".pdf,.jpg,.jpeg,.png,.webp,.heic,.heif";
export const TAMANHO_MAXIMO = 10 * 1024 * 1024;

export function brl(valor: number | null | undefined): string {
  return `R$ ${formatBRL(valor ?? 0)}`;
}

/** "2026-11-06…" → "06/11/2026", recortando a string (sem `Date`, que desloca o fuso). */
export function dataCurta(iso: string | null | undefined): string {
  if (!iso) return "";
  const [ano, mes, dia] = iso.slice(0, 10).split("-");
  return `${dia}/${mes}/${ano}`;
}

/** Como a cobrança é quitada, em uma linha. */
export function rotuloDaForma(forma: FormaCobranca, valorPorCache: number | null): string {
  if (forma === "pagamento_direto") return "Pagamento direto";
  if (valorPorCache === null) return "Desconto do cachê inteiro, a cada cachê";
  return `Desconto de ${brl(valorPorCache)} por cachê`;
}

export function rotuloDoEvento(titulo: string | null, data: string | null): string | null {
  if (!titulo) return null;
  return data ? `${titulo} · ${dataCurta(data)}` : titulo;
}

const BASE = "/api/cobrancas-de-material";
export const COBRANCAS_KEY = ["cobrancas-de-material"] as const;

export function useCobrancas(situacao: SituacaoCobranca | null) {
  return useQuery<CobrancasResponse>({
    queryKey: [...COBRANCAS_KEY, "lista", situacao],
    queryFn: () => apiFetch<CobrancasResponse>(situacao ? `${BASE}?situacao=${situacao}` : BASE),
  });
}

export function useCobranca(id: number | null) {
  return useQuery<CobrancaMaterial>({
    queryKey: [...COBRANCAS_KEY, "detalhe", id],
    queryFn: () => apiFetch<CobrancaMaterial>(`${BASE}/${id}`),
    enabled: id !== null,
  });
}

function useAtrasado<T>(valor: T, ms: number): T {
  const [atrasado, setAtrasado] = useState(valor);
  useEffect(() => {
    const timer = window.setTimeout(() => setAtrasado(valor), ms);
    return () => window.clearTimeout(timer);
  }, [valor, ms]);
  return atrasado;
}

/** Busca de fichas de artista pelo nome; uma requisição quando a pessoa para de digitar. */
export function usePessoasDaCobranca(busca: string, ligado: boolean) {
  const termo = useAtrasado(busca.trim(), 300);
  return useQuery<{ items: PessoaDaCobranca[] }>({
    queryKey: [...COBRANCAS_KEY, "pessoas", termo],
    queryFn: () => apiFetch<{ items: PessoaDaCobranca[] }>(`${BASE}/pessoas?q=${encodeURIComponent(termo)}`),
    enabled: ligado && termo.length >= 2,
    staleTime: 60 * 1000,
  });
}

export function useEventosDaPessoa(talentoId: number | null) {
  return useQuery<{ items: EventoDaPessoa[] }>({
    queryKey: [...COBRANCAS_KEY, "eventos", talentoId],
    queryFn: () => apiFetch<{ items: EventoDaPessoa[] }>(`${BASE}/pessoas/${talentoId}/eventos`),
    enabled: talentoId !== null,
    staleTime: 60 * 1000,
  });
}

/**
 * Toda escrita relê a lista, o detalhe e a Planilha de Pagamentos: o desconto previsto dos cachês
 * nasce, muda e some com a cobrança.
 */
function useInvalidar() {
  const queryClient = useQueryClient();
  return () => {
    void queryClient.invalidateQueries({ queryKey: COBRANCAS_KEY });
    void queryClient.invalidateQueries({ queryKey: ["financeiro-pagamentos"] });
    void queryClient.invalidateQueries({ queryKey: ["notificacoes"] });
  };
}

export interface CobrancaInput {
  talento_id: number;
  material: string;
  tipo: TipoCobranca;
  event_id: number | null;
  valor: number;
  forma: FormaCobranca;
  valor_por_cache: number | null;
  observacao: string;
}

export function useCriarCobranca() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: (input: CobrancaInput) =>
      apiFetch<CobrancaMaterial>(BASE, { method: "POST", body: JSON.stringify(input) }),
    onSuccess: invalidar,
  });
}

export type AlterarCobrancaInput = { id: number } & Partial<Omit<CobrancaInput, "talento_id">>;

export function useAlterarCobranca() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, ...input }: AlterarCobrancaInput) =>
      apiFetch<CobrancaMaterial>(`${BASE}/${id}`, { method: "PATCH", body: JSON.stringify(input) }),
    onSuccess: invalidar,
  });
}

export function useExcluirCobranca() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: (id: number) => apiFetch<void>(`${BASE}/${id}`, { method: "DELETE" }),
    onSuccess: invalidar,
  });
}

export function useAprovarCobranca() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, valor }: { id: number; valor: number }) =>
      apiFetch<CobrancaMaterial>(`${BASE}/${id}/aprovar`, { method: "POST", body: JSON.stringify({ valor }) }),
    // Mesmo na recusa a lista relê: "já aprovada" quer dizer que a tela estava velha.
    onSettled: invalidar,
  });
}

export function useCancelarCobranca() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, motivo }: { id: number; motivo: string }) =>
      apiFetch<CobrancaMaterial>(`${BASE}/${id}/cancelar`, { method: "POST", body: JSON.stringify({ motivo }) }),
    onSettled: invalidar,
  });
}

export interface PagamentoDiretoInput {
  id: number;
  /** Texto em BRL ("150,00"), como o endpoint lê do formulário. */
  valor: string;
  data: string;
  comprovante: File;
}

export function useRegistrarPagamento() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, valor, data, comprovante }: PagamentoDiretoInput) => {
      const form = new FormData();
      form.set("valor", valor);
      form.set("data", data);
      form.set("comprovante", comprovante);
      return apiFetch<CobrancaMaterial>(`${BASE}/${id}/pagamentos`, { method: "POST", body: form });
    },
    onSettled: invalidar,
  });
}

export function useExcluirPagamento() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, lancamentoId }: { id: number; lancamentoId: number }) =>
      apiFetch<CobrancaMaterial>(`${BASE}/${id}/pagamentos/${lancamentoId}`, { method: "DELETE" }),
    onSettled: invalidar,
  });
}

export function useInserirFoto() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, foto }: { id: number; foto: File }) => {
      const form = new FormData();
      form.set("foto", foto);
      return apiFetch<CobrancaMaterial>(`${BASE}/${id}/fotos`, { method: "POST", body: form });
    },
    onSuccess: invalidar,
  });
}

export function useRemoverFoto() {
  const invalidar = useInvalidar();
  return useMutation({
    mutationFn: ({ id, url }: { id: number; url: string }) =>
      apiFetch<CobrancaMaterial>(`${BASE}/${id}/fotos`, { method: "DELETE", body: JSON.stringify({ url }) }),
    onSuccess: invalidar,
  });
}
