/**
 * Conferência antes de navegar (C10): a casca só troca a página pelo site se o servidor responder.
 * Assim a falta de rede e o servidor fora aparecem na casca, com "Tentar novamente", em vez de uma
 * página de erro do sistema.
 */
import { Capacitor, CapacitorHttp } from '@capacitor/core';

export type Resultado = 'segue' | 'servidor' | 'sem_rede';

/**
 * Prazo que vale. Os prazos do CapacitorHttp não garantem o total: no iPhone contam tempo parado,
 * no Android não contam a resolução de nome. Por isso o corte é aqui, no JavaScript.
 */
const PRAZO_MS = 5000;

/** Ficha da tentativa em curso: resposta de uma tentativa anterior é ignorada. */
let fichaAtual = 0;

/** No aplicativo: HTTP nativo, que distingue servidor fora (status) de sem rede (rejeição). */
async function pedirPeloNativo(endereco: string): Promise<Resultado> {
  try {
    const resposta = await CapacitorHttp.get({
      url: endereco,
      connectTimeout: PRAZO_MS,
      readTimeout: PRAZO_MS,
      headers: { 'Cache-Control': 'no-cache' },
    });
    return resposta.status >= 500 ? 'servidor' : 'segue';
  } catch {
    // Sem rede, nome que não resolve ou certificado recusado: para a pessoa é tudo "Sem conexão".
    return 'sem_rede';
  }
}

/**
 * Fora do aplicativo (navegador comum, só para conferir a tela): o site não libera CORS para esta
 * origem, então `no-cors`, que só distingue "sem rede".
 */
async function pedirPeloNavegador(endereco: string): Promise<Resultado> {
  try {
    await fetch(endereco, { mode: 'no-cors', cache: 'no-store' });
    return 'segue';
  } catch {
    return 'sem_rede';
  }
}

/**
 * Confere o site. Devolve `null` quando outra tentativa começou depois desta (a resposta atrasada
 * não pode mexer na tela).
 */
export async function conferir(endereco: string): Promise<Resultado | null> {
  const ficha = ++fichaAtual;
  let relogio: ReturnType<typeof setTimeout> | undefined;
  const prazo = new Promise<Resultado>((resolver) => {
    relogio = setTimeout(() => resolver('sem_rede'), PRAZO_MS);
  });
  const pedido = Capacitor.isNativePlatform() ? pedirPeloNativo(endereco) : pedirPeloNavegador(endereco);
  const resultado = await Promise.race([pedido, prazo]);
  clearTimeout(relogio);
  return ficha === fichaAtual ? resultado : null;
}
