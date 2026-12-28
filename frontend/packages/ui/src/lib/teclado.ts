/**
 * O teclado do celular e a área que sobra visível (385b): a única medição do sistema.
 *
 * No iPhone (e no Chrome do Android) o teclado COBRE a página, não a encolhe: `100dvh`,
 * `inset-0` e `bottom-0` continuam medindo a tela inteira, e o que está embaixo some atrás dele.
 * Quem sabe a verdade é o `visualViewport`. Aqui ele vira três coisas no `<html>`, que só existem
 * com o teclado aberto e que o `teclado.css` usa:
 *   - `data-teclado="aberto"`
 *   - `--area-visivel`: altura livre acima do teclado
 *   - `--area-topo`: quanto o iOS já empurrou a área visível para baixo
 */

export interface AreaVisivel {
  aberto: boolean;
  topo: number;
  altura: number;
}

/** Menos que isto é a barra de atalhos do teclado físico do iPad ou a barra de endereço. */
const ALTURA_MINIMA_DO_TECLADO = 120;
/** O iOS rola o campo por conta própria ao abrir; só conferimos depois que ele assenta. */
const ESPERA_ASSENTAR_MS = 320;
const RESPIRO = 8;

/** Campos que não abrem teclado (abrem seletor próprio, ou nada). */
const SEM_TECLADO = new Set([
  "button", "checkbox", "color", "date", "datetime-local", "file", "hidden", "image", "month",
  "radio", "range", "reset", "submit", "time", "week",
]);

const FECHADO: AreaVisivel = { aberto: false, topo: 0, altura: 0 };
let atual: AreaVisivel = FECHADO;
let instalado = false;
const ouvintes = new Set<() => void>();

export function areaVisivel(): AreaVisivel {
  return atual;
}

export function assinarTeclado(ouvinte: () => void): () => void {
  instalarTeclado();
  ouvintes.add(ouvinte);
  return () => ouvintes.delete(ouvinte);
}

function abreTeclado(el: Element | null): el is HTMLElement {
  if (el instanceof HTMLTextAreaElement) return !el.readOnly;
  if (el instanceof HTMLInputElement) return !el.readOnly && !SEM_TECLADO.has(el.type);
  return el instanceof HTMLElement && el.isContentEditable;
}

/** Traz o campo em foco para a área livre, só se ele estiver coberto. */
function revelarCampo() {
  const campo = document.activeElement;
  if (!atual.aberto || !abreTeclado(campo)) return;
  const { top, bottom } = campo.getBoundingClientRect();
  const coberto = bottom > atual.topo + atual.altura - RESPIRO || top < atual.topo;
  // Um textarea mais alto que a área livre nunca "cabe": mexer nele brigaria com o cursor.
  if (coberto && bottom - top < atual.altura) campo.scrollIntoView({ block: "center" });
}

/** Liga a medição. Chamar uma vez no `main.tsx` de cada app; repetir não faz nada. */
export function instalarTeclado(): void {
  const vv = typeof window === "undefined" ? undefined : window.visualViewport;
  if (instalado || !vv) return;
  instalado = true;

  const raiz = document.documentElement;
  const toque = window.matchMedia("(pointer: coarse)");
  // Altura da janela sem teclado. Alguns navegadores encolhem a própria janela ao abri-lo, e aí
  // comparar com o `innerHeight` do momento diria que nada aconteceu.
  let base = { largura: window.innerWidth, altura: window.innerHeight };
  let quadro = 0;
  let espera = 0;

  const medir = () => {
    quadro = 0;
    const digitando = abreTeclado(document.activeElement);
    if (!digitando && !atual.aberto) base = { largura: window.innerWidth, altura: window.innerHeight };
    // Girou o aparelho com o teclado aberto: a base antiga é da outra orientação.
    else if (base.largura !== window.innerWidth) {
      base = { largura: window.innerWidth, altura: window.innerHeight };
    }
    // `* scale`: o zoom de pinça também encolhe a área visível, e não é teclado.
    const coberto = base.altura - vv.height * vv.scale;
    const aberto =
      toque.matches && coberto > ALTURA_MINIMA_DO_TECLADO && (digitando || atual.aberto);

    const novo: AreaVisivel = aberto
      ? { aberto, topo: Math.round(vv.offsetTop), altura: Math.round(vv.height) }
      : FECHADO;
    if (novo.aberto === atual.aberto && novo.topo === atual.topo && novo.altura === atual.altura) return;

    const mudouDeTamanho = novo.altura !== atual.altura;
    atual = novo;
    if (aberto) {
      raiz.dataset.teclado = "aberto";
      raiz.style.setProperty("--area-visivel", `${novo.altura}px`);
      raiz.style.setProperty("--area-topo", `${novo.topo}px`);
    } else {
      delete raiz.dataset.teclado;
      raiz.style.removeProperty("--area-visivel");
      raiz.style.removeProperty("--area-topo");
    }
    ouvintes.forEach((avisar) => avisar());
    if (aberto && mudouDeTamanho) conferirCampo();
  };
  const agendar = () => {
    if (!quadro) quadro = requestAnimationFrame(medir);
  };
  const conferirCampo = () => {
    window.clearTimeout(espera);
    espera = window.setTimeout(revelarCampo, ESPERA_ASSENTAR_MS);
  };

  vv.addEventListener("resize", agendar);
  vv.addEventListener("scroll", agendar);
  document.addEventListener("focusin", () => {
    agendar();
    // Pulou para o próximo campo com o teclado já aberto: não há `resize` para avisar.
    if (atual.aberto) conferirCampo();
  });
  document.addEventListener("focusout", agendar);
}
