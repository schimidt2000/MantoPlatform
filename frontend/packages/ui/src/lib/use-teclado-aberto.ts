import { useSyncExternalStore } from "react";
import { areaVisivel, assinarTeclado } from "./teclado";

/**
 * O teclado virtual do celular está aberto? (feature 385, FR-015)
 *
 * No iOS, um elemento `position: fixed` no pé da tela fica flutuando sobre o teclado, e a barra de
 * ícones precisa sair da frente. A medição é a de `teclado.ts`, uma só para o sistema (385b).
 */
export function useTecladoAberto(): boolean {
  return useSyncExternalStore(
    assinarTeclado,
    () => areaVisivel().aberto,
    () => false,
  );
}
