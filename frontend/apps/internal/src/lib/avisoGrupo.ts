import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/**
 * Aviso ao grupo do WhatsApp (feature 392). A janela "Avisar grupo" monta uma imagem com os
 * personagens, a data, o local, o figurino e observações; o aviso fica gravado no evento.
 * Nada aqui carrega dinheiro: o servidor nem entrega cachê ou preço a estas opções.
 */

export type FonteDaFoto = "ficha" | "catalogo" | "nenhuma";
export type BlocoDoAviso = "personagens" | "data" | "local" | "sobre" | "observacao" | "figurino";

export interface FichaSugerida {
  id: number;
  nome: string;
  foto_url: string | null;
  /** `vaga` = ligada à vaga; `nome` = mesmo nome; `parecido` = variação ("Mickey Natal"). */
  origem: "vaga" | "nome" | "parecido";
}

export interface FotoDoCatalogo {
  nome: string;
  foto_url: string;
}

export interface PersonagemDasOpcoes {
  nome: string;
  quantidade: number;
  sugestao: FonteDaFoto;
  fichas: FichaSugerida[];
  catalogo: FotoDoCatalogo[];
}

/** Um personagem como sai na imagem e fica gravado. */
export interface PersonagemDoAviso {
  nome: string;
  quantidade: number;
  fonte: FonteDaFoto;
  ficha_id: number | null;
  ficha_nome: string | null;
  foto_url: string | null;
  observacao: string;
}

export interface ConteudoDoAviso {
  titulo: string;
  blocos: Record<BlocoDoAviso, boolean>;
  sobre: string;
  observacao: string;
  data_texto: string;
  /** Título do evento como está na agenda ("(SHOW) TURMA DISNEY…"). */
  evento_titulo: string;
  local_texto: string;
  personagens: PersonagemDoAviso[];
}

export interface AvisoGravado extends ConteudoDoAviso {
  id: number;
  autor: string | null;
  created_at: string | null;
}

export interface OpcoesDoAviso {
  titulo_padrao: string;
  data_texto: string;
  evento_titulo: string;
  local_texto: string;
  sobre_padrao: string;
  cancelado: boolean;
  personagens: PersonagemDasOpcoes[];
  ultimo: AvisoGravado | null;
  limites: { titulo: number; sobre: number; observacao: number; personagens: number };
}

export function useOpcoesAvisoGrupo(eventId: number, enabled: boolean) {
  return useQuery<OpcoesDoAviso>({
    queryKey: ["aviso-grupo", eventId],
    queryFn: () => apiFetch<OpcoesDoAviso>(`/api/events/${eventId}/aviso-grupo`),
    enabled,
    // Cada abertura começa do estado atual do evento e do último aviso.
    staleTime: 0,
  });
}

export function useGravarAvisoGrupo(eventId: number) {
  const qc = useQueryClient();
  return useMutation<{ aviso: AvisoGravado }, Error, ConteudoDoAviso>({
    mutationFn: (corpo) =>
      apiFetch<{ aviso: AvisoGravado }>(`/api/events/${eventId}/aviso-grupo`, {
        method: "POST",
        body: JSON.stringify(corpo),
      }),
    // Só o detalhe do evento: recarregar as opções agora remontaria a janela aberta e apagaria a
    // confirmação. Elas recarregam sozinhas na próxima abertura (`staleTime: 0`).
    onSuccess: () => {
      void qc.invalidateQueries({ queryKey: ["event", eventId] });
    },
  });
}
