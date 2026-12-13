/**
 * O voltar do Android (gesto ou botão) dentro do aplicativo (feature 386).
 *
 * Sem ninguém escutando, o aplicativo volta na história e, na primeira tela, não faz nada: a
 * pessoa fica presa. Aqui o voltar fecha o que estiver aberto por cima (diálogo, folha, menu),
 * senão volta uma tela, senão minimiza o aplicativo.
 */
import { dubleLigado, plataforma, temPlugin } from "./ambiente";

/** Diálogo, folha ou menu do Radix aberto por cima da tela. */
const ABERTO_POR_CIMA = [
  '[role="dialog"][data-state="open"]',
  '[role="alertdialog"][data-state="open"]',
  '[role="menu"][data-state="open"]',
  '[role="listbox"][data-state="open"]',
].join(",");

/** Liga o voltar do Android. O retorno desliga. Fora do aplicativo Android não faz nada. */
export function ligarVoltarDoAndroid(): () => void {
  if (plataforma() !== "android" || dubleLigado() || !temPlugin("App")) return () => undefined;

  let desligado = false;
  let desligar: (() => void) | null = null;

  void import("@capacitor/app")
    .then(async ({ App }) => {
      const escuta = await App.addListener("backButton", ({ canGoBack }) => {
        if (document.querySelector(ABERTO_POR_CIMA)) {
          // O Radix fecha no Esc: é o mesmo caminho do teclado, sem conhecer cada componente.
          document.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
        } else if (canGoBack) {
          window.history.back();
        } else {
          void App.minimizeApp();
        }
      });
      if (desligado) void escuta.remove();
      else desligar = () => void escuta.remove();
    })
    .catch(() => undefined);

  return () => {
    desligado = true;
    desligar?.();
  };
}
