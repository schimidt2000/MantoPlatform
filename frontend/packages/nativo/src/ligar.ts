/**
 * Liga o que muda no sistema quando ele roda dentro do aplicativo de celular (feature 386).
 *
 * Um ponto só, chamado no `main.tsx` de cada SPA antes de desenhar a tela. No navegador não faz
 * nada: nenhum plugin é carregado e nenhuma escuta é registrada.
 */
import { definirFuncoesDoAparelho } from "@manto/ui";
import { noApp, temPlugin } from "./ambiente";
import { baixarOuCompartilhar } from "./arquivos";
import { renovarAvisos } from "./avisos";
import { ligarBarrasDoSistema } from "./barras";
import { aoVoltarParaAFrente } from "./frente";
import { ligarLinksDoApp } from "./links";
import { ligarVoltarDoAndroid } from "./voltar";

/** Tempo fora da frente a partir do qual a tela é atualizada ao voltar. */
const FORA_POR_TEMPO_DEMAIS_MS = 60_000;

/** Copia pelo plugin do aparelho, para quando o WebView recusa a área de transferência. */
async function copiarPeloAparelho(texto: string): Promise<boolean> {
  if (!temPlugin("Clipboard")) return false;
  try {
    const { Clipboard } = await import("@capacitor/clipboard");
    await Clipboard.write({ string: texto });
    return true;
  } catch {
    return false;
  }
}

/**
 * Tocar num campo de letra pequena faz o iPhone dar zoom na tela, e ela não volta sozinha. Com
 * `maximum-scale=1` o zoom automático some. Só no aplicativo: no navegador a pessoa segue podendo
 * ampliar a página com os dedos.
 */
function travarZoomDosCampos(): void {
  const viewport = document.querySelector<HTMLMetaElement>('meta[name="viewport"]');
  if (!viewport || /maximum-scale/.test(viewport.content)) return;
  viewport.content = `${viewport.content}, maximum-scale=1`;
}

export interface OpcoesDoApp {
  /**
   * Chamado quando o aplicativo volta para a frente depois de mais de um minuto fora, para a
   * tela buscar de novo o que mostra (as consultas das SPAs não se atualizam sozinhas ao voltar).
   */
  aoVoltarDepoisDeUmTempo?: () => void;
}

/** Liga os comportamentos do aplicativo. Fora dele, não faz nada. */
export function ligarApp({ aoVoltarDepoisDeUmTempo }: OpcoesDoApp = {}): void {
  if (!noApp()) return;

  definirFuncoesDoAparelho({
    dentroDoApp: true,
    copiar: copiarPeloAparelho,
    entregarArquivo: baixarOuCompartilhar,
  });
  ligarLinksDoApp();
  ligarVoltarDoAndroid();
  ligarBarrasDoSistema();
  travarZoomDosCampos();
  // Abrir o app limpa os avisos entregues (e o número do ícone) e renova o identificador.
  void renovarAvisos();
  aoVoltarParaAFrente((foraPorMs) => {
    void renovarAvisos();
    if (aoVoltarDepoisDeUmTempo && foraPorMs >= FORA_POR_TEMPO_DEMAIS_MS) aoVoltarDepoisDeUmTempo();
  });
}
