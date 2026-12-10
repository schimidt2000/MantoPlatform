import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { ApiRequestError, apiFetch } from "@manto/api-client";
import type { EventoDetalhe } from "./agenda";
import { invalidarComercial } from "./eventOps";
import { invalidarNotificacoes } from "./notificacoes";

/**
 * Hora extra no dia do evento (feature 374).
 *
 * A conta inteira mora no servidor (`app/calendar/hora_extra_ops.py`): a tela manda o tempo e quem
 * fica, e recebe as linhas prontas. O que o Casting não pode ver (valor da função vendida, o que a
 * cliente paga) não chega na resposta dele — por isso essas chaves são opcionais aqui.
 */

/** Blocos de 30 minutos, de 30 minutos a 4 horas (a mesma lista do servidor). */
export const MINUTOS_DA_HORA_EXTRA = [30, 60, 90, 120, 150, 180, 210, 240] as const;

/** `90` → "1h30" — o mesmo rótulo de `tempo_label` do servidor. */
export function tempoLabel(minutos: number): string {
  const horas = Math.floor(minutos / 60);
  const resto = minutos % 60;
  if (!horas) return `${resto} min`;
  return resto ? `${horas}h${String(resto).padStart(2, "0")}` : `${horas}h`;
}

export type ReferenciaDaHoraExtra = "tabela" | "padrao_ator";

export interface LinhaDaHoraExtra {
  role_id: number;
  personagem: string;
  pessoa: string;
  funcao: string;
  /** `padrao_ator`: personagem que o orçamento não conhece (ou evento sem orçamento) — hora de ator. */
  referencia: ReferenciaDaHoraExtra;
  /** Cachê combinado abaixo da tabela: a pessoa recebe pela hora de ator, menor que a da função. */
  abaixo_da_tabela?: boolean;
  valor_hora: number;
  valor_a_mais: number;
  marcada: boolean;
  situacao_pagamento: string;
  /** Só para quem vê cachê inteiro (Casting, Superadmin). */
  cache_atual?: number;
  cache_novo?: number;
  /** Só para quem vê o lado da cliente (Comercial, Financeiro, Superadmin). */
  valor_hora_funcao?: number;
  valor_funcao?: number;
}

export interface ForaDaHoraExtra {
  role_id: number;
  personagem: string;
  pessoa: string | null;
  motivo: string;
}

export interface ClienteDaHoraExtra {
  total_funcoes: number;
  markup: number;
  base: number;
  com_nota: boolean;
  imposto: number;
  valor: number;
  venda_atual: number;
  venda_nova: number;
  mensagem: string;
}

export interface ContaDaHoraExtra {
  minutos: number;
  tempo_label: string;
  termino_atual: string | null;
  termino_novo: string | null;
  linhas: LinhaDaHoraExtra[];
  fora: ForaDaHoraExtra[];
  total_caches: number;
  texto_elenco: string;
  /** Impressão do estado do evento: o servidor recusa gravar se ele mudou desde a conta. */
  assinatura: string;
  ja_no_banco: string[];
  cliente?: ClienteDaHoraExtra;
}

export type SituacaoDaHoraExtra = "aguardando" | "aplicada" | "descartada" | "desfeita";

export interface LinhaDoRegistro {
  role_id: number | null;
  personagem: string;
  pessoa: string | null;
  funcao: string;
  referencia: ReferenciaDaHoraExtra;
  valor_hora: number;
  valor_a_mais: number;
  valor_hora_funcao?: number;
  valor_funcao?: number;
}

export interface RegistroDaHoraExtra {
  id: number;
  situacao: SituacaoDaHoraExtra;
  situacao_label: string;
  minutos: number;
  tempo_label: string;
  criado_em: string | null;
  confirmado_por: string | null;
  confirmado_em: string | null;
  aplicado_por: string | null;
  aplicado_em: string | null;
  encerrado_por: string | null;
  encerrado_em: string | null;
  termino_antes: string | null;
  termino_depois: string | null;
  mexeu_no_termino: boolean;
  total_caches: number;
  linhas: LinhaDoRegistro[];
  total_funcoes?: number;
  markup?: number;
  ajuste?: number;
  imposto?: number;
  valor_cliente?: number;
}

/** O bloco `hora_extra` do detalhe do evento. */
export interface HoraExtraDoEvento {
  disponivel: boolean;
  /** `antes_do_dia` (a regra só vale no dia) ou `fora_do_escopo` (o evento não entra na regra). */
  codigo: "antes_do_dia" | "fora_do_escopo" | null;
  motivo: string | null;
  pode_confirmar_elenco: boolean;
  pode_aplicar: boolean;
  ve_cliente: boolean;
  /** Mais novo primeiro. */
  registros: RegistroDaHoraExtra[];
}

export interface PedidoDaHoraExtra {
  minutos: number;
  role_ids: number[];
  assinatura: string;
}

const CHAVE_DA_CONTA = "hora-extra-conta";

/** O servidor refez a conta porque o evento mudou desde que ela foi aberta. */
export function contaMudou(erro: unknown): boolean {
  return erro instanceof ApiRequestError && erro.details.codigo === "conta_mudou";
}

/** Mensagem do servidor quando há; a genérica só para falha de rede. */
export function mensagemDoErro(erro: unknown, generica: string): string {
  return erro instanceof ApiRequestError ? erro.message : generica;
}

/**
 * A conta da hora extra, refeita no servidor a cada mudança de tempo ou de pessoas. Não grava.
 *
 * @param marcadas `null` = todas as vagas que entram na conta.
 */
export function useContaDaHoraExtra(
  eventId: number,
  minutos: number,
  marcadas: number[] | null,
  ligado: boolean,
) {
  const ordenadas = marcadas === null ? null : [...marcadas].sort((a, b) => a - b);
  return useQuery<ContaDaHoraExtra, Error>({
    queryKey: [CHAVE_DA_CONTA, eventId, minutos, ordenadas === null ? "todas" : ordenadas.join(",")],
    queryFn: () =>
      apiFetch<ContaDaHoraExtra>(`/api/events/${eventId}/hora-extra/calcular`, {
        method: "POST",
        body: JSON.stringify(ordenadas === null ? { minutos } : { minutos, role_ids: ordenadas }),
      }),
    enabled: ligado,
    // A conta depende de cachê, pessoa e horário, que mudam em outras telas: nunca reaproveitar.
    staleTime: 0,
    gcTime: 0,
    retry: false,
    // Trocar o tempo não pisca a lista: a conta anterior fica na tela até a nova chegar.
    placeholderData: keepPreviousData,
  });
}

function aoGravar(queryClient: ReturnType<typeof useQueryClient>, eventId: number) {
  return {
    onSuccess: (atualizado: EventoDetalhe) => {
      queryClient.setQueryData(["event", eventId], atualizado);
      invalidarComercial(queryClient, eventId);
      invalidarNotificacoes(queryClient);
      void queryClient.invalidateQueries({ queryKey: [CHAVE_DA_CONTA, eventId] });
    },
    // Recusa por evento mudado (ou por regra): o detalhe e a conta são relidos para a tela mostrar
    // o estado de agora.
    onError: () => {
      void queryClient.invalidateQueries({ queryKey: ["event", eventId] });
      void queryClient.invalidateQueries({ queryKey: [CHAVE_DA_CONTA, eventId] });
    },
  };
}

/** "Elenco confirmado": o Casting guarda a conta e avisa a Comercial. Não mexe em dinheiro. */
export function useElencoConfirmado(eventId: number) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, PedidoDaHoraExtra>({
    mutationFn: (pedido) =>
      apiFetch<EventoDetalhe>(`/api/events/${eventId}/hora-extra/elenco-confirmado`, {
        method: "POST",
        body: JSON.stringify(pedido),
      }),
    ...aoGravar(queryClient, eventId),
  });
}

/** Aplica: sobe a venda, cria o acréscimo, soma os cachês e estende o término. */
export function useAplicarHoraExtra(eventId: number) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, PedidoDaHoraExtra & { manter_termino: boolean }>({
    mutationFn: (pedido) =>
      apiFetch<EventoDetalhe>(`/api/events/${eventId}/hora-extra/aplicar`, {
        method: "POST",
        body: JSON.stringify(pedido),
      }),
    ...aoGravar(queryClient, eventId),
  });
}

/** Descarta a conta que o Casting deixou pronta (a cliente desistiu). */
export function useDescartarHoraExtra(eventId: number) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, number>({
    mutationFn: (registroId) =>
      apiFetch<EventoDetalhe>(`/api/horas-extras/${registroId}/descartar`, { method: "POST" }),
    ...aoGravar(queryClient, eventId),
  });
}

/** Desfaz uma hora extra aplicada; o servidor recusa com o motivo quando já não dá. */
export function useDesfazerHoraExtra(eventId: number) {
  const queryClient = useQueryClient();
  return useMutation<EventoDetalhe, Error, number>({
    mutationFn: (registroId) =>
      apiFetch<EventoDetalhe>(`/api/horas-extras/${registroId}/desfazer`, { method: "POST" }),
    ...aoGravar(queryClient, eventId),
  });
}

export interface LinhaDaPrevia {
  funcao: string;
  valor_hora: number;
  cliente_hora: number;
}

/**
 * A hora extra das funções mais comuns com os números em teste nas Configurações de Preços. A
 * conta é do servidor, para a tela não reescrever a regra.
 */
export function usePreviaDaHoraExtra(ajuste: number | null, markup: number | null) {
  return useQuery<{ linhas: LinhaDaPrevia[] }, Error>({
    queryKey: ["hora-extra-previa", ajuste, markup],
    queryFn: () =>
      apiFetch<{ linhas: LinhaDaPrevia[] }>("/api/orcamento/hora-extra/previa", {
        method: "POST",
        body: JSON.stringify({ ajuste, markup }),
      }),
    enabled: ajuste !== null && markup !== null,
    retry: false,
    placeholderData: keepPreviousData,
  });
}
