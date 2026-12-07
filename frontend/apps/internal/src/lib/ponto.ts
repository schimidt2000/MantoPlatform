import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { ApiRequestError, apiFetch } from "@manto/api-client";

/**
 * O ponto de cada um (feature 363): bater, pedir ajuste, avisar ausência e ver as próprias férias.
 *
 * A hora é sempre a do servidor e quem decide "dentro ou fora do local" é a API: a recusa volta em
 * 409 com `codigo`, e a tela compara o `codigo`, nunca o texto. Horas e datas chegam como texto de
 * São Paulo ("10:01", "2026-11-26"): exibir por recorte, nunca `new Date(iso)`.
 */

export type TipoDeBatida = "entrada" | "almoco_saida" | "almoco_volta" | "saida";
export type SituacaoDeHoje =
  | "sem_jornada_hoje"
  | "falta_entrada"
  | "em_expediente"
  | "em_almoco"
  | "fechado"
  | "ferias"
  | "ausencia"
  | "sem_expediente";
export type SituacaoDoDia =
  | "fechado"
  | "incompleto"
  | "falta"
  | "ferias"
  | "ausencia"
  | "sem_expediente"
  | "folga"
  | "em_evento"
  | "hoje"
  | "futuro";
export type TipoDeAusencia = "atestado" | "combinada" | "outro" | "falta";
export type SituacaoDaAusencia = "a_decidir" | "aceita" | "recusada" | "cancelada";
export type SituacaoDoPedido = "a_decidir" | "aceito" | "recusado" | "cancelado";

export interface EventoDaMarcacao {
  id: number | null;
  titulo: string | null;
}

export interface Marcacao {
  id: number;
  tipo: TipoDeBatida;
  hora: string;
  /** A batida aconteceu depois da meia-noite e pertence ao dia anterior. */
  dia_seguinte: boolean;
  origem: "batida" | "ajuste";
  evento: EventoDaMarcacao | null;
  ajuste: { motivo: string | null } | null;
  /** Só na visão do RH. */
  distancia_m?: number | null;
  precisao_m?: number | null;
  revista?: boolean;
  anulada?: { em: string; motivo: string | null } | null;
  /** O motivo da batida fora do horário (feature 376); `null` ou ausente quando não houve. */
  justificativa?: string | null;
}

export interface EventoDoDia {
  id: number;
  titulo: string;
  dia: string;
  inicio: string;
  fim: string;
  endereco: string | null;
  /** `false` = o mapa não localizou o endereço; a batida será recusada. */
  local_conferivel: boolean;
  /** O que o horário do evento e a ordem do dia permitem bater agora. */
  batidas: TipoDeBatida[];
}

export interface Hoje {
  dia: string;
  situacao: SituacaoDeHoje;
  proximas: TipoDeBatida[];
  /** `eventual`: hoje é um dia que não é de toda semana na jornada (bate só quem for trabalhar). */
  previsto: { entrada: string; saida: string; intervalo_min: number; eventual?: boolean } | null;
  marcacoes: Marcacao[];
  /** Ausente para quem não tem ficha de artista ligada. */
  eventos?: EventoDoDia[];
}

export interface DiaDoMes {
  dia: string;
  situacao: SituacaoDoDia;
  previsto_min: number;
  feito_min: number | null;
  saldo_min: number | null;
  em_evento_min: number;
  marcacoes: Marcacao[];
  pendencias: string[];
  ausencia_id: number | null;
  ausencia_tipo: TipoDeAusencia | null;
  ausencia_situacao: SituacaoDaAusencia | null;
  falta_descontada: boolean;
  /** Nome do feriado ou recesso, quando o dia é sem expediente. */
  sem_expediente: string | null;
  /**
   * Minutos do intervalo descontados sem o almoço batido (feature 376). A conta do dia não muda:
   * o campo só torna visível o desconto que já existia. Opcional: backend antigo não manda.
   */
  almoco_descontado_min?: number;
}

export interface ResumoDeHoras {
  previsto_min: number;
  feito_min: number;
  saldo_min: number;
  em_evento_min: number;
}

/** Um dia no resumo da semana: a conta do dia, sem as batidas (que ficam no mês). */
export interface DiaDaSemana {
  dia: string;
  situacao: SituacaoDoDia;
  previsto_min: number;
  /** `null` enquanto o dia não fecha (hoje aberto, dia incompleto, dia que ainda não chegou). */
  feito_min: number | null;
  saldo_min: number | null;
  em_evento_min: number;
  pendencias: string[];
}

/**
 * A semana de segunda a domingo. Os campos "ao vivo" são opcionais: backend e bundle ficam em
 * versões diferentes por minutos em todo deploy.
 */
export interface Semana extends ResumoDeHoras {
  inicio: string;
  dias?: DiaDaSemana[];
  /** O dia aberto como se a pessoa saísse às `saida`; `null` sem entrada, em almoço ou com o dia fechado. */
  hoje_projetado?: { dia: string; saida: string; saldo_min: number } | null;
  /** O saldo dos dias fechados mais o de hoje projetado: é o "quanto devo" que a tela mostra. */
  saldo_projetado_min?: number;
  /** A hora de sair hoje que fecha a semana em dia; `null` sem débito ou quando passa de 2 horas. */
  saida_para_zerar?: string | null;
}

export interface PedidoDeAjuste {
  id: number;
  dia: string;
  tipo: TipoDeBatida;
  hora: string;
  motivo: string;
  evento: EventoDaMarcacao | null;
  situacao: SituacaoDoPedido;
  motivo_recusa: string | null;
  criado_em: string;
}

export interface LancamentoDeFerias {
  id: number;
  tipo: "periodo" | "falta" | "ajuste";
  inicio: string | null;
  fim: string | null;
  /** Efeito no saldo, com sinal. */
  dias: number;
  motivo: string | null;
  /** Só na visão do RH. */
  autor?: string | null;
  criado_em?: string;
  removido_em?: string | null;
}

export interface Ferias {
  dias_por_ano: number;
  admitido_em: string;
  direito: number;
  tirados: number;
  descontados: number;
  ajustes: number;
  saldo: number;
  proximo_direito_em: string;
  lancamentos: LancamentoDeFerias[];
}

export interface MeuPonto {
  /** `null` = mostrar o aviso da localização antes da primeira batida. */
  ciencia_em: string | null;
  /** `false` = o RH ainda não definiu o local de trabalho. */
  sede_definida: boolean;
  hoje: Hoje;
  semana: Semana;
  mes: { ref: string; dias: DiaDoMes[] };
  pedidos: PedidoDeAjuste[];
  /** Ausente para quem não tem regra de férias. */
  ferias?: Ferias;
  /**
   * A preferência dos lembretes do ponto (feature 376). Ausente = backend anterior à 376 (minutos
   * de deploy): a tela não oferece nada.
   */
  lembretes?: { ligado: boolean };
}

export interface AnexoDaAusencia {
  id: number;
  nome: string;
  url: string;
}

export interface Ausencia {
  id: number;
  tipo: TipoDeAusencia;
  inicio: string;
  fim: string;
  hora_inicio: string | null;
  hora_fim: string | null;
  motivo: string | null;
  situacao: SituacaoDaAusencia;
  motivo_recusa: string | null;
  criado_em: string;
  anexos: AnexoDaAusencia[];
  /** Só nas listas do RH. */
  pessoa?: { id: number; nome: string };
}

/** Os códigos de recusa da batida que a tela trata (``app/rh/constantes.py``). */
export type CodigoDaRecusa =
  | "sem_localizacao"
  | "imprecisa"
  | "fora_do_local"
  | "evento_sem_local"
  | "fora_do_horario_do_evento"
  | "sede_nao_definida"
  | "ordem"
  | "evento_cancelado"
  | "nao_escalado"
  | "sem_jornada_no_dia"
  | "evento_fora_do_dia"
  | "justificativa_obrigatoria";

export interface CorpoDaBatida {
  tipo: TipoDeBatida;
  lat: number | null;
  lng: number | null;
  precisao_m: number | null;
  event_id?: number;
  /** O motivo da batida fora do horário, reenviado depois da recusa `justificativa_obrigatoria`. */
  justificativa?: string;
}

export type SentidoDaDiferenca = "antes" | "depois";

/**
 * Os extras da recusa `justificativa_obrigatoria` (feature 376). Cada um pode faltar: a tela abre o
 * pedido do motivo mesmo assim, só com menos detalhe.
 */
export interface ForaDoHorario {
  /** "17:00". */
  previsto: string | null;
  /** A hora do servidor na tentativa, "16:00". */
  agora: string | null;
  diferenca_min: number | null;
  sentido: SentidoDaDiferenca | null;
}

const CHAVE = "ponto";

export function codigoDoErro(erro: unknown): string | null {
  if (!(erro instanceof ApiRequestError)) return null;
  const codigo = erro.details["codigo"];
  return typeof codigo === "string" ? codigo : null;
}

export function detalheDoErro(erro: unknown, chave: string): number | null {
  if (!(erro instanceof ApiRequestError)) return null;
  const valor = erro.details[chave];
  return typeof valor === "number" ? valor : null;
}

/** Extra de texto da recusa ("previsto", "agora"…); o `detalheDoErro` só devolve número. */
export function textoDoErro(erro: unknown, chave: string): string | null {
  if (!(erro instanceof ApiRequestError)) return null;
  const valor = erro.details[chave];
  return typeof valor === "string" ? valor : null;
}

/** A recusa que pede o motivo, com os extras; `null` para qualquer outro erro. */
export function foraDoHorarioDoErro(erro: unknown): ForaDoHorario | null {
  if (codigoDoErro(erro) !== "justificativa_obrigatoria") return null;
  const sentido = textoDoErro(erro, "sentido");
  return {
    previsto: textoDoErro(erro, "previsto"),
    agora: textoDoErro(erro, "agora"),
    diferenca_min: detalheDoErro(erro, "diferenca_min"),
    sentido: sentido === "antes" || sentido === "depois" ? sentido : null,
  };
}

export function mensagemDoErro(erro: unknown, padrao = "Não foi possível salvar. Tente novamente."): string | null {
  if (!erro) return null;
  return erro instanceof ApiRequestError ? erro.message : padrao;
}

export function erroDoCampo(erro: unknown, campo: string): string | undefined {
  return erro instanceof ApiRequestError ? erro.fields?.[campo] : undefined;
}

export function useMeuPonto(mes?: string, ligado = true) {
  return useQuery<MeuPonto>({
    queryKey: [CHAVE, "meu", mes ?? "atual"],
    queryFn: () => apiFetch<MeuPonto>(`/api/ponto/meu${mes ? `?mes=${mes}` : ""}`),
    enabled: ligado,
    // Trocar de mês não pode esvaziar a tela: o cartão de bater segue visível enquanto carrega.
    placeholderData: keepPreviousData,
  });
}

export function useDarCiencia() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: () => apiFetch<{ ciencia_em: string }>("/api/ponto/ciencia", { method: "POST" }),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export function useBater() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (corpo: CorpoDaBatida) =>
      apiFetch<{ marcacao: Marcacao; hoje: Hoje }>("/api/ponto/marcacoes", {
        method: "POST",
        body: JSON.stringify(corpo),
      }),
    // Sucesso e recusa mudam o que a tela mostra (a tentativa recusada também fica guardada).
    onSettled: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

/**
 * Liga ou desliga os lembretes do ponto da própria pessoa (feature 376). Só a preferência: o
 * aparelho continua registrado, porque quem atende as Conversas recebe os avisos de lá pelo mesmo
 * registro.
 */
export function useLembretesDoPonto() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (ligado: boolean) =>
      apiFetch<{ lembretes: { ligado: boolean } }>("/api/ponto/lembretes", {
        method: "PUT",
        body: JSON.stringify({ ligado }),
      }),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export interface CamposDoPedido {
  dia: string;
  tipo: TipoDeBatida;
  hora: string;
  motivo: string;
  event_id?: number;
}

export function usePedirAjuste() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (campos: CamposDoPedido) =>
      apiFetch<{ pedido: PedidoDeAjuste }>("/api/ponto/pedidos", {
        method: "POST",
        body: JSON.stringify(campos),
      }),
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export interface EventoParaAjuste {
  id: number;
  titulo: string;
  inicio: string;
  fim: string;
}

/** Os eventos de um dia em que a pessoa está na escala, para vincular ao pedido de ajuste. */
export function useEventosDoDia(dia: string, ligado: boolean) {
  return useQuery<{ eventos: EventoParaAjuste[] }>({
    queryKey: [CHAVE, "eventos", dia],
    queryFn: () => apiFetch<{ eventos: EventoParaAjuste[] }>(`/api/ponto/eventos?dia=${dia}`),
    enabled: ligado && dia.length === 10,
  });
}

export function useCancelarPedido() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (pedidoId: number) =>
      apiFetch<{ pedido: PedidoDeAjuste }>(`/api/ponto/pedidos/${pedidoId}`, { method: "DELETE" }),
    onSettled: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export function useMinhasAusencias(ligado = true) {
  return useQuery<{ ausencias: Ausencia[] }>({
    queryKey: [CHAVE, "ausencias"],
    queryFn: () => apiFetch<{ ausencias: Ausencia[] }>("/api/ponto/ausencias"),
    enabled: ligado,
  });
}

export interface CamposDaAusencia {
  tipo: Exclude<TipoDeAusencia, "falta">;
  inicio: string;
  fim: string;
  hora_inicio?: string;
  hora_fim?: string;
  motivo: string;
  anexo: File | null;
}

export function useAvisarAusencia() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (campos: CamposDaAusencia) => {
      const corpo = new FormData();
      corpo.set("tipo", campos.tipo);
      corpo.set("inicio", campos.inicio);
      corpo.set("fim", campos.fim);
      corpo.set("motivo", campos.motivo);
      if (campos.hora_inicio) corpo.set("hora_inicio", campos.hora_inicio);
      if (campos.hora_fim) corpo.set("hora_fim", campos.hora_fim);
      if (campos.anexo) corpo.append("anexos", campos.anexo);
      return apiFetch<{ ausencia: Ausencia }>("/api/ponto/ausencias", { method: "POST", body: corpo });
    },
    onSuccess: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export function useAnexarNaAusencia() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ ausenciaId, arquivo }: { ausenciaId: number; arquivo: File }) => {
      const corpo = new FormData();
      corpo.append("anexos", arquivo);
      return apiFetch<{ ausencia: Ausencia }>(`/api/ponto/ausencias/${ausenciaId}/anexos`, {
        method: "POST",
        body: corpo,
      });
    },
    onSettled: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}

export function useCancelarAusencia() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (ausenciaId: number) =>
      apiFetch<{ ausencia: Ausencia }>(`/api/ponto/ausencias/${ausenciaId}`, { method: "DELETE" }),
    onSettled: () => queryClient.invalidateQueries({ queryKey: [CHAVE] }),
  });
}
