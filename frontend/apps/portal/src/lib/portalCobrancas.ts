import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/**
 * Cobranças de material no Portal do Artista (feature 399).
 *
 * A pessoa vê as cobranças já aprovadas em nome dela — o que foi, quanto é, quanto já foi quitado
 * e quanto falta — e pode marcar "Estou ciente". A ciência é só registro: o desconto nos cachês
 * não espera por ela.
 */

const COBRANCAS_KEY = ["portal", "cobrancas-de-material"] as const;

export type SituacaoDaCobranca = "em_aberto" | "quitada" | "cancelada";

export interface LancamentoDaCobranca {
  tipo: "desconto" | "pagamento";
  valor: number;
  data: string | null;
  evento_titulo: string | null;
  personagem: string | null;
}

export interface PortalCobranca {
  id: number;
  material: string;
  tipo: "perdido" | "danificado";
  evento_titulo: string | null;
  evento_data: string | null;
  valor: number;
  quitado: number;
  saldo: number;
  forma: "desconto_cache" | "pagamento_direto";
  /** `null` com desconto em cachê = o cachê inteiro. */
  valor_por_cache: number | null;
  situacao: SituacaoDaCobranca;
  aprovada_em: string | null;
  ciente_em: string | null;
  lancamentos: LancamentoDaCobranca[];
}

export interface PortalCobrancas {
  items: PortalCobranca[];
  /** Soma do que falta nas cobranças em aberto. */
  em_aberto: number;
}

export function useCobrancasDoPortal() {
  return useQuery({
    queryKey: COBRANCAS_KEY,
    queryFn: () => apiFetch<PortalCobrancas>("/api/portal/cobrancas-de-material"),
  });
}

/** Marca "Estou ciente" numa cobrança. Repetir não muda a data. */
export function useDarCiencia() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<{ id: number; ciente_em: string }>(`/api/portal/cobrancas-de-material/${id}/ciente`, {
        method: "POST",
      }),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: COBRANCAS_KEY });
    },
  });
}

/** Cobranças em aberto que a pessoa ainda não marcou como vistas — o número do selo na barra. */
export function semCiencia(cobrancas: PortalCobrancas | undefined): number {
  return (cobrancas?.items ?? []).filter((c) => c.situacao === "em_aberto" && !c.ciente_em).length;
}
