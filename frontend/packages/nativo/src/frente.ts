/**
 * O aplicativo voltou para a frente (feature 386).
 *
 * O WebView avisa pela visibilidade da página, igual a uma aba do navegador. O aviso carrega há
 * quanto tempo a tela estava fora, para quem escuta decidir o que fazer: pedir a conferência de
 * novo, ou só atualizar as listas.
 */

/**
 * Escuta a volta para a frente. O retorno desliga a escuta.
 *
 * @param aoVoltar Recebe quantos milissegundos a tela ficou fora.
 */
export function aoVoltarParaAFrente(aoVoltar: (foraPorMs: number) => void): () => void {
  let saiuEm: number | null = document.visibilityState === "hidden" ? Date.now() : null;
  const escuta = () => {
    if (document.visibilityState === "hidden") {
      saiuEm = Date.now();
      return;
    }
    if (saiuEm === null) return;
    const fora = Date.now() - saiuEm;
    saiuEm = null;
    aoVoltar(fora);
  };
  document.addEventListener("visibilitychange", escuta);
  return () => document.removeEventListener("visibilitychange", escuta);
}
