import { useEffect, useState, type CSSProperties } from "react";
import { areaVisivel, assinarTeclado } from "./teclado";

interface OpcoesDaLista {
  /** Altura máxima (px) que a lista teria com espaço de sobra. */
  teto?: number;
  /**
   * Pode abrir para cima quando embaixo não cabe. `false` para painel que TEM o campo dentro: virar
   * no meio da digitação levaria o campo embora do dedo.
   */
  virar?: boolean;
}

const RESPIRO = 8;
/** Com isto livre embaixo (umas quatro linhas) a lista não muda de lado. */
const BASTA_EMBAIXO = 190;
const MINIMO = 120;

/**
 * Lista de sugestões que cabe entre o campo e o teclado (385b).
 *
 * O padrão das bibliotecas de posicionamento ("size" e "flip"): a lista encolhe até o espaço livre
 * e, se embaixo não sobra quase nada, abre para cima do campo. Só age com o teclado do celular
 * aberto; no computador a lista fica como a classe dela manda. Uso: `<ul {...useListaVisivel()}>`,
 * com a lista `absolute` dentro do `relative` que envolve o campo, e `overflow-y-auto`.
 */
export function useListaVisivel({ teto = 288, virar = true }: OpcoesDaLista = {}): {
  ref: (el: HTMLElement | null) => void;
  style: CSSProperties | undefined;
} {
  const [lista, setLista] = useState<HTMLElement | null>(null);
  const [style, setStyle] = useState<CSSProperties>();

  useEffect(() => {
    if (!lista) return;
    let quadro = 0;
    const medir = () => {
      quadro = 0;
      const area = areaVisivel();
      const ancora = lista.offsetParent;
      if (!area.aberto || !ancora) {
        setStyle(undefined);
        return;
      }
      let topo = area.topo;
      let pe = area.topo + area.altura;
      // Dentro de um diálogo, o que passa da caixa que rola também não aparece.
      for (let el = ancora.parentElement; el && el !== document.body; el = el.parentElement) {
        if (getComputedStyle(el).overflowY === "visible") continue;
        const caixa = el.getBoundingClientRect();
        topo = Math.max(topo, caixa.top);
        pe = Math.min(pe, caixa.bottom);
      }
      const campo = ancora.getBoundingClientRect();
      const embaixo = pe - campo.bottom - RESPIRO;
      const emCima = campo.top - topo - RESPIRO;
      const paraCima = virar && embaixo < BASTA_EMBAIXO && emCima > embaixo;
      const altura = Math.round(Math.min(teto, Math.max(MINIMO, paraCima ? emCima : embaixo)));
      setStyle((antes) => {
        if (antes?.maxHeight === altura && (antes.bottom === "100%") === paraCima) return antes;
        return paraCima
          ? { maxHeight: altura, top: "auto", bottom: "100%", marginTop: 0, marginBottom: 4 }
          : { maxHeight: altura };
      });
    };
    const agendar = () => {
      if (!quadro) quadro = requestAnimationFrame(medir);
    };
    medir();
    const sair = assinarTeclado(agendar);
    // `capture`: a rolagem de um diálogo não borbulha até o documento.
    document.addEventListener("scroll", agendar, { capture: true, passive: true });
    return () => {
      sair();
      cancelAnimationFrame(quadro);
      document.removeEventListener("scroll", agendar, { capture: true });
    };
  }, [lista, teto, virar]);

  return { ref: setLista, style };
}
