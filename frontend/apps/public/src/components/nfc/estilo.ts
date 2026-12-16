/**
 * Classes dos botões da página da luminária (`/nfc/<code>`), num lugar só desde a feature 389: a
 * página e a galeria de fotos usam os mesmos alvos de toque, o mesmo vidro e o mesmo dourado.
 */

/**
 * Base de todo botão/link da página. `min-h-[48px]` é o alvo de toque de dedo à noite (a spec
 * exige 44px; sobra folga), e o foco visível é obrigatório para quem navega por teclado.
 */
export const BOTAO_BASE =
  "inline-flex min-h-[48px] items-center justify-center gap-2 rounded-full px-6 text-base font-bold transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold disabled:cursor-not-allowed disabled:opacity-60";

/** Vidro claro da nuvem: legível no escuro sem competir com o dourado. */
export const VIDRO = "border border-lamp-cloud/30 bg-lamp-cloud/10 text-on-color hover:bg-lamp-cloud/20";

/** Destino principal da cena: o dourado da marca sobre o céu escuro. */
export const BOTAO_PRIMARIO = `${BOTAO_BASE} w-full bg-gold text-ink shadow-lg hover:bg-gold/90`;

/** Destinos secundários do menu. */
export const BOTAO_SECUNDARIO = `${BOTAO_BASE} w-full ${VIDRO}`;

/** Volta ao menu no alto da cena: mesmo alvo de toque, largura do próprio texto. */
export const BOTAO_VOLTAR = `${BOTAO_BASE} px-5 text-sm ${VIDRO}`;

/** Volta ao menu no fim da cena: presente sem disputar atenção com o formulário. */
export const BOTAO_VOLTAR_DISCRETO = `${BOTAO_BASE} w-full text-sm font-semibold text-on-color/70 hover:bg-lamp-cloud/10`;
