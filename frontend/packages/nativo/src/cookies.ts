/**
 * Gravar os cookies em disco agora (feature 386).
 *
 * A WebView do Android só grava os cookies em disco de tempos em tempos (perto de 30 segundos). O
 * aplicativo encerrado logo depois de um login perderia a sessão nova, e a pessoa teria de entrar
 * outra vez. A casca já grava ao ir para o segundo plano; isto fecha a janela que sobra, logo
 * depois de entrar e de sair.
 *
 * Não é o que garante o "Sair": quem garante é o servidor, que cancela o aparelho, e um cookie
 * antigo que reapareça não vale mais nada (`conferir_requisicao`). No iPhone a gravação é imediata
 * e a casca não tem este plugin.
 */
import { plataforma, temPlugin } from "./ambiente";

/** Plugin local da casca do Android, de um método só (`contracts/api.md` §4). */
const PLUGIN = "MantoCookies";

interface PluginDeCookies {
  flush(): Promise<void>;
}

let plugin: PluginDeCookies | null = null;

/** Pede à casca do Android para gravar os cookies em disco. Fora dela não faz nada. */
export async function gravarCookiesEmDisco(): Promise<void> {
  if (plataforma() !== "android" || !temPlugin(PLUGIN)) return;
  try {
    if (!plugin) {
      const { registerPlugin } = await import("@capacitor/core");
      plugin = registerPlugin<PluginDeCookies>(PLUGIN);
    }
    await plugin.flush();
  } catch {
    // Casca antiga, ou a WebView recusou: fica a gravação que a casca faz ao ir para o segundo plano.
  }
}
