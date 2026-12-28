import { useEffect, useState } from "react";
import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/** Como a miniatura de uma linha é desenhada: redonda (gente), quadrada (figurino, tema) ou ícone. */
export type FormaDaMiniatura = "redonda" | "quadrada" | "icone";

/** Uma linha de resultado da busca geral (feature 395) — o mesmo formato para todos os tipos. */
export interface LinhaDaBusca {
  tipo: string;
  id: number;
  titulo: string;
  contexto: string;
  /** Data e hora (`2026-12-19T15:00:00`) ou só o dia (`2026-12-19`), em horário de São Paulo. */
  quando: string | null;
  /** O número do evento, já com o "#". */
  numero: string | null;
  selos: string[];
  miniatura: { forma: FormaDaMiniatura; url: string | null };
  /** Por onde o registro casou quando não foi pelo que a linha mostra ("pelo CPF"). */
  motivo: string | null;
  href: string;
  /** 0 igual, 1 começa com, 2 uma palavra começa com, 3 contém; −1 é o número exato do evento. */
  qualidade: number;
}

export interface GrupoDaBusca {
  tipo: string;
  rotulo: string;
  melhor: number;
  total: number;
  /** A lista do módulo já filtrada pelo termo, quando a lista aceita o termo no endereço. */
  ver_todos: string | null;
  itens: LinhaDaBusca[];
}

export interface RespostaDaBusca {
  q: string;
  minimo: number;
  /** Os tipos que ESTA pessoa recebe, decididos pelo servidor (o front não decide RBAC). */
  tipos: string[];
  grupos: GrupoDaBusca[];
}

const ESPERA_MS = 250;

/** O valor só muda depois que a pessoa para de digitar por `espera` ms. */
function useValorComEspera<T>(valor: T, espera: number): T {
  const [assentado, setAssentado] = useState(valor);
  useEffect(() => {
    const relogio = window.setTimeout(() => setAssentado(valor), espera);
    return () => window.clearTimeout(relogio);
  }, [valor, espera]);
  return assentado;
}

/**
 * Consulta a busca geral enquanto a pessoa digita: uma ida ao servidor por pausa na digitação, a
 * resposta atrasada de um termo antigo é cancelada, e o resultado anterior fica na tela até o novo
 * chegar (a lista não pisca). Com o termo vazio traz só os `tipos` da pessoa.
 */
export function useBuscaGeral(texto: string, ligada: boolean) {
  const limpo = texto.trim();
  // Apagar o campo não espera: os Recentes voltam na hora.
  const assentado = useValorComEspera(limpo, ESPERA_MS);
  const termo = limpo === "" ? "" : assentado;
  const consulta = useQuery({
    queryKey: ["busca", termo],
    queryFn: ({ signal }) =>
      apiFetch<RespostaDaBusca>(`/api/busca?q=${encodeURIComponent(termo)}`, { signal }),
    enabled: ligada,
    placeholderData: keepPreviousData,
    staleTime: 30_000,
    retry: false,
  });
  return {
    ...consulta,
    /** O termo que a resposta na tela responde (pode estar atrás do que está no campo). */
    termo,
    /** Há texto no campo que ainda não foi respondido. */
    esperando: ligada && limpo !== "" && (limpo !== termo || consulta.isFetching),
  };
}
