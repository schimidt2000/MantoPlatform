/**
 * Links dentro do aplicativo de celular (feature 386).
 *
 * No aplicativo não existe "outra aba". Um link que abriria outra aba tem três destinos possíveis,
 * decididos aqui, num ponto só, para nenhuma tela precisar saber disso:
 *
 * - **outra tela do sistema** abre na mesma janela;
 * - **arquivo do sistema** (comprovante, PDF, modelo 3D) vai para a folha de compartilhar;
 * - **endereço de fora** (WhatsApp, mapa, Drive) e a **vitrine pública** saem do aplicativo, para
 *   o navegador ou o aplicativo do aparelho.
 *
 * A vitrine sai mesmo sendo do mesmo host, e mesmo sem `target="_blank"`: ela carrega script de
 * terceiros (o pixel de anúncios), que dentro do aplicativo alcançaria as funções do aparelho.
 */
import { dubleLigado, noApp, temPlugin } from "./ambiente";
import { entregarDoEndereco } from "./arquivos";

/**
 * Caminhos do mesmo host servidos pela SPA pública (a vitrine) ou por página pública do Flask.
 * Espelha `frontend/server.js`: mount `/catalogo`, `PUBLIC_FORM_PREFIX`, `CADASTRO_PREFIX`,
 * `NFC_PREFIX`, `PRIVACIDADE_PREFIX` e a página de avaliação.
 */
const DA_VITRINE = ["/catalogo", "/f", "/cadastro", "/nfc", "/privacidade", "/avaliar"];

/**
 * Caminhos do mesmo host que devolvem arquivo, e não tela (`BACKEND_PREFIXES` do `server.js`).
 * A mídia do catálogo fica sob `/catalogo`, mas é imagem servida pelo backend, não a vitrine.
 */
const DE_ARQUIVO = ["/uploads", "/api", "/static", "/portal/photo", "/catalogo/midia", "/catalogo/og"];

function comecaCom(caminho: string, prefixo: string): boolean {
  return caminho === prefixo || caminho.startsWith(`${prefixo}/`);
}

export type DestinoDoLink = "tela" | "arquivo" | "fora" | "outro";

/**
 * Para onde um endereço leva: `tela` e `arquivo` são do sistema; `fora` é outro site ou a vitrine;
 * `outro` é o que não é página (`mailto:`, `tel:`, `blob:`), que segue o caminho normal.
 */
export function destinoDoLink(endereco: string): DestinoDoLink {
  let url: URL;
  try {
    url = new URL(endereco, window.location.href);
  } catch {
    return "outro";
  }
  if (url.protocol !== "http:" && url.protocol !== "https:") return "outro";
  if (url.origin !== window.location.origin) return "fora";
  if (DE_ARQUIVO.some((prefixo) => comecaCom(url.pathname, prefixo))) return "arquivo";
  return DA_VITRINE.some((prefixo) => comecaCom(url.pathname, prefixo)) ? "fora" : "tela";
}

/** O `window.open` de verdade, guardado antes de `ligarLinksDoApp` trocá-lo. */
const abrirJanela: typeof window.open = window.open.bind(window);

/**
 * Abre um endereço fora do aplicativo: no aplicativo do aparelho que responde por ele (WhatsApp,
 * mapa) ou no navegador. No navegador comum, abre outra aba.
 */
export async function abrirFora(endereco: string): Promise<void> {
  const url = new URL(endereco, window.location.href).href;
  if (noApp() && !dubleLigado()) {
    try {
      if (temPlugin("AppLauncher")) {
        const { AppLauncher } = await import("@capacitor/app-launcher");
        if ((await AppLauncher.openUrl({ url })).completed) return;
      }
      if (temPlugin("Browser")) {
        const { Browser } = await import("@capacitor/browser");
        await Browser.open({ url });
        return;
      }
    } catch {
      // Aplicativo antigo, ou o aparelho recusou: cai no caminho do navegador.
    }
  }
  abrirJanela(url, "_blank", "noopener");
}

/** Leva um endereço do sistema ao lugar certo dentro do aplicativo. */
function abrirNoApp(endereco: string, destino: DestinoDoLink, nome?: string): void {
  if (destino === "fora") {
    void abrirFora(endereco);
  } else if (destino === "arquivo") {
    void entregarDoEndereco(endereco, nome).then((entregue) => {
      if (!entregue) abrirJanela(endereco, "_blank", "noopener");
    });
  } else {
    window.location.assign(endereco);
  }
}

/**
 * Liga o tratamento dos links no aplicativo. O retorno desliga. Fora do aplicativo não faz nada.
 *
 * Escuta o clique no fim do caminho (depois do React): link que a própria tela já tratou, como os
 * do roteador e o do visualizador de arquivo, chega aqui com o padrão cancelado e é deixado em paz.
 */
export function ligarLinksDoApp(): () => void {
  if (!noApp()) return () => undefined;

  const aoClicar = (evento: MouseEvent) => {
    if (evento.defaultPrevented || evento.button !== 0) return;
    const link = evento.target instanceof Element ? evento.target.closest("a[href]") : null;
    if (!(link instanceof HTMLAnchorElement)) return;

    const destino = destinoDoLink(link.href);
    if (destino === "outro") return;
    const baixar = link.hasAttribute("download");
    const outraAba = link.target === "_blank";
    // Link comum para outra tela do sistema: o navegador (ou o roteador) já faz o certo.
    if (destino === "tela" && !outraAba && !baixar) return;
    if (destino === "arquivo" && !outraAba && !baixar) return;

    evento.preventDefault();
    abrirNoApp(link.href, baixar && destino !== "fora" ? "arquivo" : destino, link.download || undefined);
  };

  const abrirTrocado: typeof window.open = (endereco, alvo, recursos) => {
    const texto = endereco === undefined ? "" : String(endereco);
    const destino = texto ? destinoDoLink(texto) : "outro";
    if (destino === "outro") return abrirJanela(endereco, alvo, recursos);
    abrirNoApp(new URL(texto, window.location.href).href, destino);
    return null;
  };

  document.addEventListener("click", aoClicar);
  window.open = abrirTrocado;
  return () => {
    document.removeEventListener("click", aoClicar);
    if (window.open === abrirTrocado) window.open = abrirJanela;
  };
}
