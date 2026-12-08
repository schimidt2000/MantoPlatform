import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";

/**
 * Cotação do cartão (feature 382). Contrato: `specs/382-cotacao-e-link-de-cartao/contracts/api-382.md`.
 *
 * A conta mora só no servidor (`app/orcamento/cartao.py`): esta tela pede e mostra, nunca recalcula — duas
 * implementações divergiriam no arredondamento.
 */

export interface LinhaDaCotacao {
  parcelas: number;
  taxa_pct: number;
  /** Valor de cada parcela, em reais. */
  parcela: number;
  /** `parcela × parcelas`: o que a cliente paga no total. */
  total: number;
}

export interface CotacaoCartao {
  valor: number;
  linhas: LinhaDaCotacao[];
  /** Texto pronto para o WhatsApp, montado no servidor. */
  mensagem: string;
}

/** Cota `valor` (em reais). Com valor zero ou negativo não pergunta ao servidor. */
export function useCotacaoCartao(valor: number, ativo = true) {
  const centavos = Math.round(valor * 100);
  return useQuery<CotacaoCartao>({
    queryKey: ["cartao-cotacao", centavos],
    queryFn: () => apiFetch<CotacaoCartao>(`/api/cartao/cotacao?valor=${(centavos / 100).toFixed(2)}`),
    enabled: ativo && centavos > 0,
    // Ao trocar o valor, a tabela anterior fica na tela até a nova chegar (sem piscar o esqueleto).
    placeholderData: keepPreviousData,
    staleTime: 60_000,
  });
}
