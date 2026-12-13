/**
 * Onde a tela está rodando: no navegador, ou dentro do aplicativo de celular (feature 386).
 *
 * O aplicativo é uma casca nativa que abre este mesmo site. Ela se identifica acrescentando
 * `MantoApp/<versão>` ao user agent e expõe as funções do aparelho pela ponte do Capacitor
 * (`window.Capacitor`). Tudo aqui é síncrono e não importa pacote nenhum: no navegador, o custo
 * é uma expressão regular.
 */

export type Plataforma = "android" | "ios";
export type Lado = "sistema" | "portal";

/** Marca que a casca acrescenta ao user agent (`appendUserAgent` do Capacitor). */
const MARCA = /MantoApp\/([0-9A-Za-z.+-]+)/;

/** Liga o dublê do aparelho no navegador, só em desenvolvimento: `"android"` ou `"ios"`. */
export const CHAVE_DO_DUBLE = "manto.dubla_app";

/** Plugins que o dublê finge ter. */
const PLUGINS_DO_DUBLE = new Set(["Preferences", "NativeBiometric", "App"]);

interface PonteDoCapacitor {
  getPlatform?: () => string;
  isPluginAvailable?: (nome: string) => boolean;
}

function capacitor(): PonteDoCapacitor | undefined {
  return (globalThis as { Capacitor?: PonteDoCapacitor }).Capacitor;
}

/** A plataforma que o dublê finge ser, ou `null`. Fora do modo de desenvolvimento é sempre `null`. */
export function dubleLigado(): Plataforma | null {
  if (!import.meta.env.DEV) return null;
  try {
    const valor = window.localStorage.getItem(CHAVE_DO_DUBLE);
    return valor === "android" || valor === "ios" ? valor : null;
  } catch {
    return null;
  }
}

/** Versão da casca instalada, ou `null` no navegador. */
export function versaoDaCasca(): string | null {
  if (dubleLigado()) return "0.0.0-duble";
  const achado = MARCA.exec(navigator.userAgent);
  return achado ? (achado[1] ?? null) : null;
}

/** A tela está dentro do aplicativo de celular? */
export function noApp(): boolean {
  return versaoDaCasca() !== null;
}

/** `android` ou `ios` dentro do aplicativo; `null` no navegador. */
export function plataforma(): Plataforma | null {
  const duble = dubleLigado();
  if (duble) return duble;
  if (!noApp()) return null;
  const nome = capacitor()?.getPlatform?.();
  if (nome === "android" || nome === "ios") return nome;
  return /iPhone|iPad|iPod/.test(navigator.userAgent) ? "ios" : "android";
}

/**
 * A casca instalada tem esta função do aparelho?
 *
 * Toda chamada ao aparelho passa por aqui. A casca de quem não atualizou o aplicativo pode não ter
 * um plugin que a tela nova usa: nesse caso a função cai no comportamento do navegador ou some da
 * tela, em vez de quebrar.
 */
export function temPlugin(nome: string): boolean {
  if (dubleLigado()) return PLUGINS_DO_DUBLE.has(nome);
  if (!noApp()) return false;
  return capacitor()?.isPluginAvailable?.(nome) === true;
}
