import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

const AGENDA_KEY = ["portal", "agenda"] as const;

/** Uma escalação (evento + personagem) — pendente, futura ou do histórico. */
export interface PortalRole {
  role_id: number;
  event_id: number;
  title: string;
  start_at: string | null;
  end_at: string | null;
  location: string | null;
  character_name: string;
  has_unacknowledged_change: boolean;
  change_description: string | null;
  /** Cachê da apresentação, sem o deslocamento. */
  cache_value: number;
  /** Ajuda de deslocamento, quando houver. */
  travel_cache: number;
  /** `cache_value + travel_cache` — o que o artista recebe por esta escalação. */
  cache_total: number;
  /** `false` enquanto a produção ainda não definiu o cachê — distingue de "combinado R$ 0,00". */
  cache_defined: boolean;
  /**
   * Feature 401: a pessoa combinou um valor só por vários eventos. Aqui `cache_value` vem zerado e
   * `cache_defined` falso; o número a mostrar é este, igual em todos os eventos que ele cobre.
   */
  valor_fechado?: ValorFechadoDoPortal | null;
  payment_status: string;
  /**
   * Feature 383: o que já foi pago e o que falta desta escalação (cachê + deslocamento). Diferem de
   * "tudo ou nada" quando o cachê subiu depois de pago. Opcionais: backend e bundle sobem separados.
   */
  cache_recebido?: number;
  cache_a_receber?: number;
  /**
   * Feature 399: desconto de cobrança de material neste cachê. `cache_descontado` já saiu do
   * recebido / a receber; `cache_desconto_previsto` é o que será descontado quando o cachê for
   * pago (o "a receber" ainda está cheio). Nunca os dois ao mesmo tempo. Opcionais como os de cima.
   */
  cache_descontado?: number;
  cache_desconto_previsto?: number;
  /**
   * Há ficha de figurino que ESTA pessoa pode ver neste evento — como intérprete (personagem
   * dela) ou como coordenadora (elenco inteiro). `false` esconde o link: mandar o artista para
   * uma tela que diz "ainda não há ficha" é o que fazia parecer que o figurino não subiu.
   */
  has_figurino: boolean;
  /**
   * `null` = convite nunca enviado · `pending` = enviado, sem resposta · `accepted`.
   *
   * A lista passou a incluir escalação não aceita (feature 230), então a tela precisa poder
   * avisar que falta responder — só `pending` tem o que responder.
   */
  invite_status: string | null;
  /**
   * `character` = personagem · `extra` = cargo (Coordenador, Técnico de Som, Maquiador,
   * Foto/Vídeo, Transporte). Vem o código do modelo, não o rótulo pronto — mesma convenção de
   * `payment_status` e `invite_status`. Opcional porque backend e bundle sobem como serviços
   * separados: na janela de site novo com servidor velho o campo não existe, e a tela tem de se
   * comportar como antes em vez de quebrar.
   */
  role_type?: "character" | "extra";
  /**
   * Bloco "Antes do evento": ensaio, maquiagem e saída. `null` quando não há NADA a mostrar — a
   * tela testa este nulo e não renderiza a seção. Presente em convites pendentes e eventos
   * futuros; sempre nulo no histórico, porque preparação é para o que ainda vai acontecer.
   * Opcional pelo mesmo motivo de `role_type`.
   */
  before_event?: PortalBeforeEvent | null;
  /**
   * O evento está em confirmação com a produção (feature 303). Vem o código e a tela escreve o
   * texto — o artista nunca lê o motivo. Opcional pelo mesmo motivo de `role_type`: sem o campo,
   * a tela se comporta como hoje.
   */
  em_confirmacao?: boolean;
  /**
   * Nome da cliente do evento (feature 327). Só vem para quem COORDENA o evento e já aceitou o
   * convite; para todos os outros, e no convite pendente, é `null`. Só o nome: o contato da
   * cliente fica com a produção. Opcional pelo mesmo motivo de `role_type`.
   */
  cliente?: string | null;
}

/** Um ensaio marcado para o evento — costuma cair 2 a 4 dias antes dele. */
export interface PortalRehearsal {
  start_at: string | null;
  end_at: string | null;
  location: string | null;
}

/** O que o artista precisa saber ANTES do evento. Cada parte some quando não foi definida. */
export interface PortalBeforeEvent {
  /** `null` quando não há horário de maquiagem — o horário é que faz a linha existir. */
  makeup: { time: string | null; location: string | null } | null;
  /** `null` quando não há horário de saída. O local vem com o padrão quando está vazio. */
  departure: { time: string | null; location: string | null } | null;
  /** Lista, sempre: um evento pode ter mais de um ensaio, e esconder o segundo seria mentir. */
  rehearsals: PortalRehearsal[];
}

export interface PortalAgenda {
  pending_invites: PortalRole[];
  upcoming: PortalRole[];
  history: PortalRole[];
}

/** Agenda do talento: convites pendentes, eventos futuros e histórico com cachê. */
export function useAgenda() {
  return useQuery({
    queryKey: AGENDA_KEY,
    queryFn: () => apiFetch<PortalAgenda>("/api/portal/agenda"),
  });
}

/** Aceita um convite de casting pendente. */
export function useAcceptInvite() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (roleId: number) =>
      apiFetch<{ role_id: number; invite_status: string }>(
        `/api/portal/invites/${roleId}/accept`,
        { method: "POST" },
      ),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: AGENDA_KEY });
    },
  });
}

/** Recusa um convite de casting pendente — confirmar com `window.confirm` antes de chamar. */
export function useRejectInvite() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (roleId: number) =>
      apiFetch<{ role_id: number; invite_status: string }>(
        `/api/portal/invites/${roleId}/reject`,
        { method: "POST" },
      ),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: AGENDA_KEY });
    },
  });
}

/** Reconhece a alteração de um evento já aceito, limpando o aviso na Agenda. */
export function useAckEventChange() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (roleId: number) =>
      apiFetch<{ role_id: number }>(`/api/portal/roles/${roleId}/ack-change`, {
        method: "POST",
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: AGENDA_KEY });
    },
  });
}

/** Feature 401 — o valor fechado como a pessoa o vê: um número só, sem a divisão por evento. */
export interface ValorFechadoDoPortal {
  id: number;
  nome: string;
  valor: number;
  observacao: string | null;
  eventos: number;
  situacao: string;
  recebido: number;
  a_receber: number;
  /** Desconto de material (399) somado de todos os eventos; nunca os dois ao mesmo tempo. */
  descontado: number;
  desconto_previsto: number;
}

/** "Pago", "A receber" ou "Pago em parte": do valor inteiro, não de um evento. */
export function situacaoDoValorFechado(fechado: ValorFechadoDoPortal): string {
  if (fechado.recebido > 0 && fechado.a_receber > 0) return "Pago em parte";
  return fechado.situacao === "pago" ? "Pago" : "A receber";
}

/**
 * Feature 383: a situação do cachê no histórico. "Pago em parte" quando o cachê subiu depois de
 * pago e a diferença ainda não saiu; sem os campos novos (backend antigo), vale a situação da vaga.
 */
export function situacaoDoCache(role: PortalRole): {
  rotulo: "Pago" | "Pago em parte" | "A receber";
  recebido: number;
  aReceber: number;
} {
  const pago = role.payment_status === "pago";
  const recebido = role.cache_recebido ?? (pago ? role.cache_total : 0);
  const aReceber = role.cache_a_receber ?? (pago ? 0 : role.cache_total);
  if (recebido > 0 && aReceber > 0) return { rotulo: "Pago em parte", recebido, aReceber };
  return { rotulo: aReceber > 0 || !pago ? "A receber" : "Pago", recebido, aReceber };
}
