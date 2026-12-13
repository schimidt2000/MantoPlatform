/**
 * O que muda quando a tela roda dentro do aplicativo de celular (feature 386).
 *
 * Este pacote não conhece o aplicativo. Quem conhece é o `@manto/nativo`, que depende deste pacote
 * e por isso não pode ser importado daqui. Ele entrega as funções do aparelho por este registro
 * (`ligarApp()`, chamado no `main.tsx` antes de desenhar), e os componentes daqui as usam quando
 * existem. No navegador o registro fica vazio e nada muda.
 */
export interface FuncoesDoAparelho {
  /** A tela está dentro do aplicativo de celular? */
  dentroDoApp: boolean;
  /** Copia um texto pelo aparelho, para quando o WebView recusa. Devolve se copiou. */
  copiar?: (texto: string) => Promise<boolean>;
  /** Entrega um arquivo à pessoa pela folha de compartilhar do aparelho. */
  entregarArquivo?: (arquivo: Blob, nome: string) => Promise<void>;
}

let funcoes: FuncoesDoAparelho = { dentroDoApp: false };

/** Troca as funções do aparelho. Chamado uma vez, antes de a tela ser desenhada. */
export function definirFuncoesDoAparelho(novas: FuncoesDoAparelho): void {
  funcoes = novas;
}

/** As funções do aparelho em vigor. */
export function funcoesDoAparelho(): FuncoesDoAparelho {
  return funcoes;
}

/**
 * Copia um texto e devolve se copiou.
 *
 * Tenta primeiro a área de transferência do navegador; se ela recusar (o WebView do aplicativo
 * pode recusar fora de um toque), tenta pelo aparelho. Ponto único de cópia do sistema.
 */
export async function copiarTexto(texto: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(texto);
    return true;
  } catch {
    const peloAparelho = funcoes.copiar;
    return peloAparelho ? peloAparelho(texto) : false;
  }
}
