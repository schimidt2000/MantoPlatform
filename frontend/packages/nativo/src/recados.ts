import type { ResultadoDeLigar } from "./entrada";

/**
 * O que dizer quando ligar a entrada pelo rosto ou digital não dá certo.
 *
 * Um texto só para a oferta do login e para o interruptor do menu, e neutro: os dois servem à equipe
 * e ao artista. "Cancelado" não tem recado: a pessoa desistiu, não houve erro.
 */
export const RECADO_DE_LIGAR: Record<Exclude<ResultadoDeLigar, "ligada" | "cancelado">, string> = {
  sem_senha_recente: "Para ligar, saia do aplicativo e entre com a sua senha.",
  indisponivel: "Este celular não tem rosto nem digital cadastrados.",
  falhou: "Não foi possível ligar a entrada pelo rosto ou digital. Tente novamente.",
};
