import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type {
  Ausencia,
  DiaDoMes,
  Ferias,
  Marcacao,
  PedidoDeAjuste,
  ResumoDeHoras,
  SituacaoDeHoje,
  TipoDeBatida,
} from "./ponto";

/**
 * O RH (features 166 e 363): jornada, local de trabalho, ponto da equipe, pendências, ausências e
 * férias. Só o Superadmin real chega às rotas (`app/rh/acesso.pode_gerir_rh`); a tela usa
 * `user.pode_gerir_rh` só para mostrar o menu.
 */

export interface Sede {
  definida: boolean;
  lat: number | null;
  lng: number | null;
  raio_sede_m: number;
  raio_evento_m: number;
  endereco: string | null;
}

/** Regras do ponto definidas pelo RH (feature 376): quando pedir o motivo e a hora do lembrete do almoço. */
export interface Regras {
  justificar_apos_min: number;
  lembrete_almoco: string;
}

export interface RhDashboard {
  can_manage_users: boolean;
  /** Opcionais: backend e bundle ficam em versões diferentes por minutos em todo deploy. */
  sede?: Sede;
  pendencias_total?: number;
  regras?: Regras;
}

export interface PessoaResumida {
  id: number;
  nome: string;
}

export interface Tentativa {
  hora: string;
  tipo: TipoDeBatida;
  motivo_recusa: string;
  distancia_m: number | null;
  precisao_m: number | null;
}

/**
 * A batida que a pessoa justificou por estar fora do horário (feature 376). `previsto`,
 * `diferenca_min` e `sentido` vêm nulos quando o dia já não tem previsto (a jornada mudou depois).
 */
export interface Justificativa {
  marcacao_id: number;
  tipo: TipoDeBatida;
  hora: string;
  texto: string;
  previsto: string | null;
  diferenca_min: number | null;
  sentido: "antes" | "depois" | null;
}

/**
 * Por que uma batida pede o olhar do RH. `fora_do_horario` (376) é a batida justificada; os outros
 * são da 363. `string` fica no fim porque o backend pode mandar um motivo que o bundle não conhece.
 */
export type MotivoDoRever =
  | "fora_do_horario"
  | "evento_cancelado"
  | "fora_da_escala"
  | "dia_de_ferias"
  | "dia_de_ausencia"
  | "dia_sem_expediente"
  | (string & {});

export type Pendencia =
  | { tipo: "pedido_ajuste"; pessoa: PessoaResumida; dia: string; pedido: PedidoDeAjuste; tentativas: Tentativa[] }
  | { tipo: "ausencia"; pessoa: PessoaResumida; dia: string; ausencia: Ausencia }
  | { tipo: "dia_sem_batida"; pessoa: PessoaResumida; dia: string; previsto_min: number }
  | { tipo: "dia_incompleto"; pessoa: PessoaResumida; dia: string; falta: TipoDeBatida }
  | {
      tipo: "batida_a_rever";
      pessoa: PessoaResumida;
      dia: string;
      marcacao_id: number;
      marcacao_ids: number[];
      motivo: MotivoDoRever;
      /** Opcional: vem sempre que o dia tem batida justificada, qualquer que seja o motivo principal. */
      justificativas?: Justificativa[];
    };

export interface Ficha {
  id: number;
  nome: string;
  foto: string | null;
}

export interface PessoaDaEquipe {
  id: number;
  nome: string;
  email: string | null;
  foto: string | null;
  tem_acesso: boolean;
  /** `comeca_em` só vem na jornada que ainda não vale: a que começa numa data futura. */
  jornada: { resumo: string; carga_semanal_min: number; comeca_em?: string | null } | null;
  ficha: Ficha | null;
  ferias_saldo: number | null;
  pendencias: number;
  hoje: SituacaoDeHoje | null;
}

export interface DiaDaJornada {
  dia: number;
  entrada: string;
  saida: string;
  intervalo_min: number;
  /** Dia que não é de toda semana: sem batida é folga, não falta. A chave só vem quando é `true`. */
  eventual?: boolean;
}

export interface Jornada {
  id: number;
  inicio_em: string;
  fim_em: string | null;
  dias: DiaDaJornada[];
  carga_semanal_min: number;
  resumo: string;
}

export interface PessoaDetalhe {
  pessoa: { id: number; nome: string; email: string | null; foto: string | null; tem_acesso: boolean };
  jornadas: Jornada[];
  ficha: Ficha | null;
  fichas_sugeridas: Ficha[];
  admitido_em: string | null;
  /** A data do primeiro salário registrado: sugestão para a data de início. */
  admissao_sugerida: string | null;
  ferias_dias_por_ano: number | null;
}

export interface DiaDoRh extends DiaDoMes {
  tentativas: Tentativa[];
  anuladas: Marcacao[];
  rever: { motivo: MotivoDoRever; marcacao_ids: number[]; justificativas?: Justificativa[] } | null;
}

export interface PontoDaPessoa {
  pessoa: PessoaDetalhe["pessoa"];
  semana: ResumoDeHoras & { inicio: string };
  mes: ResumoDeHoras & { ref: string; dias: DiaDoRh[] };
}

export interface DiaSemExpediente {
  id: number;
  dia: string;
  nome: string;
}

const RH = "rh";

/** Depois de qualquer escrita do RH: tudo o que ele vê pode ter mudado (pendências, dias, saldos). */
function useInvalidarRh() {
  const queryClient = useQueryClient();
  return () => {
    void queryClient.invalidateQueries({ queryKey: [RH] });
    void queryClient.invalidateQueries({ queryKey: ["ponto"] });
  };
}

function enviar<T>(caminho: string, method: string, corpo?: unknown): Promise<T> {
  return apiFetch<T>(caminho, { method, ...(corpo === undefined ? {} : { body: JSON.stringify(corpo) }) });
}

// ── leitura ─────────────────────────────────────────────────────────────────────────────────────

export function useRhDashboard() {
  return useQuery<RhDashboard>({
    queryKey: [RH, "dashboard"],
    queryFn: () => apiFetch<RhDashboard>("/api/rh/dashboard"),
  });
}

export function usePendencias() {
  return useQuery<{ pendencias: Pendencia[] }>({
    queryKey: [RH, "pendencias"],
    queryFn: () => apiFetch<{ pendencias: Pendencia[] }>("/api/rh/pendencias"),
  });
}

export function useEquipe() {
  return useQuery<{ pessoas: PessoaDaEquipe[] }>({
    queryKey: [RH, "equipe"],
    queryFn: () => apiFetch<{ pessoas: PessoaDaEquipe[] }>("/api/rh/equipe"),
  });
}

export function usePessoa(pessoaId: number) {
  return useQuery<PessoaDetalhe>({
    queryKey: [RH, "pessoa", pessoaId],
    queryFn: () => apiFetch<PessoaDetalhe>(`/api/rh/pessoas/${pessoaId}`),
  });
}

export function usePontoDaPessoa(pessoaId: number, mes?: string) {
  return useQuery<PontoDaPessoa>({
    queryKey: [RH, "ponto", pessoaId, mes ?? "atual"],
    queryFn: () => apiFetch<PontoDaPessoa>(`/api/rh/pessoas/${pessoaId}/ponto${mes ? `?mes=${mes}` : ""}`),
    placeholderData: keepPreviousData,
  });
}

export function useAusenciasDaPessoa(pessoaId: number) {
  return useQuery<{ ausencias: Ausencia[] }>({
    queryKey: [RH, "ausencias", pessoaId],
    queryFn: () => apiFetch<{ ausencias: Ausencia[] }>(`/api/rh/ausencias?pessoa=${pessoaId}`),
  });
}

export function useFeriasDaPessoa(pessoaId: number) {
  return useQuery<{ ferias: Ferias | null }>({
    queryKey: [RH, "ferias", pessoaId],
    queryFn: () => apiFetch<{ ferias: Ferias | null }>(`/api/rh/pessoas/${pessoaId}/ferias`),
  });
}

export function useDiasSemExpediente(ano: number) {
  return useQuery<{ dias: DiaSemExpediente[] }>({
    queryKey: [RH, "dias-sem-expediente", ano],
    queryFn: () => apiFetch<{ dias: DiaSemExpediente[] }>(`/api/rh/dias-sem-expediente?ano=${ano}`),
  });
}

// ── escrita ─────────────────────────────────────────────────────────────────────────────────────

export interface CamposDaPessoa {
  talent_id?: number | null;
  admitido_em?: string | null;
  ferias_dias_por_ano?: number | null;
}

export function useAtualizarPessoa(pessoaId: number) {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (campos: CamposDaPessoa) => enviar<PessoaDetalhe>(`/api/rh/pessoas/${pessoaId}`, "PATCH", campos),
    onSuccess: invalidar,
  });
}

export function useCriarJornada(pessoaId: number) {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (campos: { inicio_em: string; dias: DiaDaJornada[] }) =>
      enviar<{ jornada: Jornada }>(`/api/rh/pessoas/${pessoaId}/jornadas`, "POST", campos),
    onSuccess: invalidar,
  });
}

export function useEncerrarJornada() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ jornadaId, fim_em }: { jornadaId: number; fim_em: string }) =>
      enviar<{ jornada: Jornada }>(`/api/rh/jornadas/${jornadaId}/encerrar`, "POST", { fim_em }),
    onSuccess: invalidar,
  });
}

export interface Decisao {
  aceitar: boolean;
  motivo?: string;
}

export function useDecidirPedido() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ pedidoId, ...decisao }: Decisao & { pedidoId: number }) =>
      enviar<{ pedido: PedidoDeAjuste }>(`/api/rh/pedidos/${pedidoId}/decidir`, "POST", decisao),
    // 409 (outra aba já decidiu) também muda a lista.
    onSettled: invalidar,
  });
}

export function useDecidirAusencia() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ ausenciaId, ...decisao }: Decisao & { ausenciaId: number }) =>
      enviar<{ ausencia: Ausencia }>(`/api/rh/ausencias/${ausenciaId}/decidir`, "POST", decisao),
    onSettled: invalidar,
  });
}

export interface CamposDaMarcacao {
  dia: string;
  tipo: TipoDeBatida;
  hora: string;
  motivo: string;
}

export function useLancarMarcacao(pessoaId: number) {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (campos: CamposDaMarcacao) =>
      enviar<{ marcacao: Marcacao }>(`/api/rh/pessoas/${pessoaId}/marcacoes`, "POST", campos),
    onSuccess: invalidar,
  });
}

export function useManterFalta() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ pessoaId, dia }: { pessoaId: number; dia: string }) =>
      enviar<{ ausencia: Ausencia }>(`/api/rh/pessoas/${pessoaId}/faltas`, "POST", { dia }),
    onSettled: invalidar,
  });
}

export function useAnularMarcacao() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ marcacaoId, motivo }: { marcacaoId: number; motivo: string }) =>
      enviar<{ marcacao: Marcacao }>(`/api/rh/marcacoes/${marcacaoId}/anular`, "POST", { motivo }),
    onSuccess: invalidar,
  });
}

export function useMarcarRevista() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: async (marcacaoIds: number[]) => {
      for (const id of marcacaoIds) {
        await enviar<{ marcacao: Marcacao }>(`/api/rh/marcacoes/${id}/revista`, "POST");
      }
    },
    onSettled: invalidar,
  });
}

export type LancamentoNovo =
  | { tipo: "periodo"; inicio: string; fim: string; confirmar?: boolean }
  | { tipo: "falta"; dia: string }
  | { tipo: "ajuste"; dias: number; motivo: string };

export function useLancarFerias() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: ({ pessoaId, ...lancamento }: LancamentoNovo & { pessoaId: number }) =>
      enviar<{ ferias: Ferias }>(`/api/rh/pessoas/${pessoaId}/ferias`, "POST", lancamento),
    onSettled: invalidar,
  });
}

export function useRemoverFerias() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (lancamentoId: number) => enviar<{ ferias: Ferias }>(`/api/rh/ferias/${lancamentoId}`, "DELETE"),
    onSettled: invalidar,
  });
}

export interface CamposDaSede {
  lat: number;
  lng: number;
  raio_sede_m: number;
  raio_evento_m: number;
}

export function useDefinirSede() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (campos: CamposDaSede) => enviar<RhDashboard>("/api/rh/sede", "PUT", campos),
    onSuccess: invalidar,
  });
}

export function useSalvarRegrasDoPonto() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (regras: Regras) => enviar<{ regras: Regras }>("/api/rh/regras-do-ponto", "PUT", regras),
    // O painel (`[RH, "dashboard"]`) traz as regras; `useInvalidarRh` cobre tudo do RH.
    onSuccess: invalidar,
  });
}

export function useSedeDoEndereco() {
  return useMutation({
    mutationFn: () => enviar<{ lat: number; lng: number }>("/api/rh/sede/do-endereco", "POST"),
  });
}

export function useCriarDiaSemExpediente() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (campos: { dia: string; nome: string }) =>
      enviar<{ dia: DiaSemExpediente }>("/api/rh/dias-sem-expediente", "POST", campos),
    onSuccess: invalidar,
  });
}

export function useExcluirDiaSemExpediente() {
  const invalidar = useInvalidarRh();
  return useMutation({
    mutationFn: (diaId: number) => enviar<{ ok: boolean }>(`/api/rh/dias-sem-expediente/${diaId}`, "DELETE"),
    onSettled: invalidar,
  });
}
