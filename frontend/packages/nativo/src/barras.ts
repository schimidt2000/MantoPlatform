/**
 * Ícones das barras do sistema (relógio, bateria, barra de gestos) na cor certa para o tema da
 * tela (feature 386).
 *
 * Sem isto os ícones seguem o tema do aparelho, não o da tela: com o celular no claro e o sistema
 * no escuro (ou o contrário, a escolha é do `ThemeSwitch`), ficam escuros sobre fundo escuro. O
 * protótipo do Mac viu o caso no login. O tema da tela é a classe `dark` no `<html>`, posta pelo
 * script do `index.html` antes do primeiro desenho e pelo `ThemeSwitch` depois.
 */
import { noApp, temPlugin } from "./ambiente";

let aplicado: boolean | null = null;

async function aplicar(): Promise<void> {
  const escuro = document.documentElement.classList.contains("dark");
  if (escuro === aplicado) return;
  aplicado = escuro;
  try {
    const { SystemBars, SystemBarsStyle } = await import("@capacitor/core");
    // `Dark` é conteúdo claro sobre fundo escuro; `Light`, o contrário.
    await SystemBars.setStyle({ style: escuro ? SystemBarsStyle.Dark : SystemBarsStyle.Light });
  } catch {
    // Casca antiga ou plataforma sem a função: ficam os ícones do padrão do aparelho.
    aplicado = null;
  }
}

/**
 * Mantém os ícones das barras do sistema de acordo com o tema da tela. O retorno desliga. Fora do
 * aplicativo, e no dublê, não faz nada.
 */
export function ligarBarrasDoSistema(): () => void {
  if (!noApp() || !temPlugin("SystemBars")) return () => undefined;
  void aplicar();
  const observador = new MutationObserver(() => void aplicar());
  observador.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
  return () => observador.disconnect();
}
