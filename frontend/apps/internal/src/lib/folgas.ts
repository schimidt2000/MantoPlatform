import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type { Ausencia } from "./ponto";

/**
 * Quem está fora da equipe (feature 396): férias, folga combinada, ausência aceita de dia inteiro e
 * dia sem expediente. Só o Superadmin lê (`GET /api/rh/folgas`); a agenda desenha como faixas.
 */
export type TipoDeFolga = "ferias" | "folga" | "ausencia" | "sem_expediente";

export interface Folga {
  tipo: TipoDeFolga;
  /** "YYYY-MM-DD", inclusivo. */
  inicio: string;
  fim: string;
  /** `null` no dia sem expediente (vale para a equipe toda). */
  pessoa: { id: number; nome: string } | null;
  /** Só no dia sem expediente: "Natal", "Ano-novo". */
  nome: string | null;
}

const ROTULO: Record<Exclude<TipoDeFolga, "sem_expediente">, string> = {
  ferias: "Férias",
  folga: "Folga",
  ausencia: "Ausência",
};

/** Texto da faixa: "Férias · Ruan Augusto"; no dia sem expediente, o nome do dia. */
export function rotuloDaFolga(folga: Folga): string {
  if (folga.tipo === "sem_expediente" || !folga.pessoa) return folga.nome ?? "Sem expediente";
  return `${ROTULO[folga.tipo]} · ${folga.pessoa.nome}`;
}

/** Cor por tipo, com os tokens do design system; férias é a mais calma. */
export const COR_DA_FOLGA: Record<TipoDeFolga, string> = {
  ferias: "bg-blue-soft text-blue",
  folga: "bg-green-soft text-green",
  ausencia: "bg-gold-soft text-gold-ink",
  sem_expediente: "border border-line-strong bg-surface-2 text-ink",
};

/** Folgas entre `inicio` e `fim`. `ligado=false` (quem não é Superadmin) não faz o pedido. */
export function useFolgas(inicio: string, fim: string, ligado: boolean) {
  return useQuery<{ folgas: Folga[] }>({
    // Debaixo de "rh": toda escrita do RH já invalida essa chave, então lançar férias ou folga
    // atualiza a agenda sem código a mais.
    queryKey: ["rh", "folgas", inicio, fim],
    queryFn: () =>
      apiFetch<{ folgas: Folga[] }>(
        `/api/rh/folgas?inicio=${encodeURIComponent(inicio)}&fim=${encodeURIComponent(fim)}`,
      ),
    enabled: ligado && Boolean(inicio) && Boolean(fim),
    retry: false,
  });
}

export function useLancarFolga(pessoaId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (corpo: { inicio: string; fim: string; motivo: string }) =>
      apiFetch<{ ausencia: Ausencia }>(`/api/rh/pessoas/${pessoaId}/folgas`, {
        method: "POST",
        body: JSON.stringify(corpo),
      }),
    onSettled: () => {
      void queryClient.invalidateQueries({ queryKey: ["rh"] });
      void queryClient.invalidateQueries({ queryKey: ["ponto"] });
    },
  });
}

// ── contas da grade (puras) ─────────────────────────────────────────────────────────────────────

function ymd(d: Date): string {
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}

/** Primeiro e último dia que a grade do mês mostra (de domingo a sábado, semanas vizinhas inclusas). */
export function bordasDaGrade(ym: string): { inicio: string; fim: string } {
  const [ano, mes] = ym.split("-").map(Number);
  const inicio = new Date(ano, mes - 1, 1);
  inicio.setDate(inicio.getDate() - inicio.getDay());
  const fim = new Date(ano, mes, 0);
  fim.setDate(fim.getDate() + (6 - fim.getDay()));
  return { inicio: ymd(inicio), fim: ymd(fim) };
}

export interface FaixaNaSemana {
  folga: Folga;
  /** Coluna inicial (0 = domingo) e quantas colunas ocupa. */
  coluna: number;
  colunas: number;
  /** Linha da pilha (0 = logo abaixo do número do dia). */
  pista: number;
  /** O período começou antes desta semana / continua depois: a ponta fica reta, como no Google. */
  continuaAntes: boolean;
  continuaDepois: boolean;
}

/**
 * Corta cada folga na semana (`dias` = as 7 datas "YYYY-MM-DD") e empilha sem sobrepor: a que começa
 * antes e dura mais pega a pista de cima; cada faixa vai para a primeira pista livre.
 */
export function faixasDaSemana(
  folgas: Folga[],
  dias: string[],
): { faixas: FaixaNaSemana[]; pistas: number } {
  const primeiro = dias[0];
  const ultimo = dias[dias.length - 1];
  const cortadas = folgas
    .filter((f) => f.inicio <= ultimo && f.fim >= primeiro)
    .map((folga) => {
      const coluna = folga.inicio <= primeiro ? 0 : dias.indexOf(folga.inicio);
      const fimCol = folga.fim >= ultimo ? dias.length - 1 : dias.indexOf(folga.fim);
      return {
        folga,
        coluna,
        colunas: fimCol - coluna + 1,
        continuaAntes: folga.inicio < primeiro,
        continuaDepois: folga.fim > ultimo,
      };
    })
    .sort((a, b) => a.coluna - b.coluna || b.colunas - a.colunas);

  // Última coluna ocupada em cada pista.
  const ocupadaAte: number[] = [];
  const faixas: FaixaNaSemana[] = cortadas.map((c) => {
    let pista = ocupadaAte.findIndex((ate) => ate < c.coluna);
    if (pista === -1) {
      pista = ocupadaAte.length;
      ocupadaAte.push(-1);
    }
    ocupadaAte[pista] = c.coluna + c.colunas - 1;
    return { ...c, pista };
  });
  return { faixas, pistas: ocupadaAte.length };
}

/** Quem está fora num dia ("YYYY-MM-DD"). */
export function foraNoDia(folgas: Folga[], dia: string): Folga[] {
  return folgas.filter((f) => f.inicio <= dia && f.fim >= dia);
}
