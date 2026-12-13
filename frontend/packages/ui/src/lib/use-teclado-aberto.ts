import { useEffect, useState } from "react";

/** A área visível encolheu bem abaixo da janela: é o teclado virtual. */
function tecladoCobrindo(vv: VisualViewport): boolean {
  return vv.height < window.innerHeight * 0.75;
}

/**
 * O teclado virtual do celular está aberto? (feature 385, FR-015)
 *
 * No iOS, um elemento `position: fixed` no pé da tela fica flutuando sobre o teclado. A barra de
 * ícones precisa sair da frente enquanto ele está aberto. O sinal é o `visualViewport`: com o
 * teclado, a área visível encolhe bem abaixo da janela. Ouvir o foco nos campos erraria com o
 * teclado físico do iPad, que não encolhe nada.
 */
export function useTecladoAberto(): boolean {
  const [aberto, setAberto] = useState(false);

  useEffect(() => {
    const vv = typeof window === "undefined" ? undefined : window.visualViewport;
    if (!vv) return;
    const medir = () => setAberto(tecladoCobrindo(vv));
    medir();
    vv.addEventListener("resize", medir);
    return () => vv.removeEventListener("resize", medir);
  }, []);

  return aberto;
}

/**
 * A altura, em px, do que sobra visível acima do teclado virtual; `null` com ele fechado
 * (feature 386, FR-023).
 *
 * Para a tela que ocupa a janela inteira e tem o campo no pé (a conversa aberta). No iPhone o
 * teclado não encolhe a janela, só a área visível: uma coluna de `100dvh` fica com o campo atrás
 * dele. Com esta altura a coluna cabe no que se vê. A página volta ao topo a cada medida, porque
 * o iPhone a rola sozinho para mostrar o campo e a deixaria deslocada depois de a coluna encolher.
 * No Android a janela encolhe junto e isto devolve `null`: o `dvh` já resolve.
 */
export function useAlturaAcimaDoTeclado(): number | null {
  const [altura, setAltura] = useState<number | null>(null);

  useEffect(() => {
    const vv = typeof window === "undefined" ? undefined : window.visualViewport;
    if (!vv) return;
    const medir = () => {
      const nova = tecladoCobrindo(vv) ? Math.round(vv.height) : null;
      setAltura(nova);
      if (nova !== null) window.scrollTo(0, 0);
    };
    medir();
    vv.addEventListener("resize", medir);
    return () => vv.removeEventListener("resize", medir);
  }, []);

  return altura;
}
