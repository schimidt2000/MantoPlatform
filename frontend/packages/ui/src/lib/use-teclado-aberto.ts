import { useEffect, useState } from "react";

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
    const medir = () => setAberto(vv.height < window.innerHeight * 0.75);
    medir();
    vv.addEventListener("resize", medir);
    return () => vv.removeEventListener("resize", medir);
  }, []);

  return aberto;
}
