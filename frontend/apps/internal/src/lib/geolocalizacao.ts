/**
 * Leitura da posição do aparelho para o ponto (feature 363).
 *
 * A posição é lida só dentro do toque de bater (FR-010): nunca em segundo plano e nunca com
 * `watchPosition`, que manteria o GPS ligado. `maximumAge: 0` impede o navegador de devolver a
 * posição guardada de quando a pessoa estava em outro lugar. Quem decide "dentro ou fora do local" é
 * o servidor; esta função só entrega o que o aparelho leu.
 */

export interface PosicaoLida {
  lat: number;
  lng: number;
  /** Precisão informada pelo aparelho, em metros. */
  precisao_m: number;
}

export type FalhaDaPosicao = "negada" | "indisponivel" | "tempo_esgotado" | "sem_suporte";

export class ErroDePosicao extends Error {
  readonly falha: FalhaDaPosicao;

  constructor(falha: FalhaDaPosicao) {
    super(falha);
    this.name = "ErroDePosicao";
    this.falha = falha;
  }
}

const PRAZO_MS = 15000;

function falhaDe(erro: GeolocationPositionError): FalhaDaPosicao {
  if (erro.code === erro.PERMISSION_DENIED) return "negada";
  if (erro.code === erro.TIMEOUT) return "tempo_esgotado";
  return "indisponivel";
}

/** Lê a posição uma vez. Rejeita com `ErroDePosicao`, que diz o que orientar à pessoa. */
export function lerPosicao(): Promise<PosicaoLida> {
  return new Promise((resolve, reject) => {
    if (!("geolocation" in navigator)) {
      reject(new ErroDePosicao("sem_suporte"));
      return;
    }
    navigator.geolocation.getCurrentPosition(
      (posicao) =>
        resolve({
          lat: posicao.coords.latitude,
          lng: posicao.coords.longitude,
          precisao_m: Math.round(posicao.coords.accuracy),
        }),
      (erro) => reject(new ErroDePosicao(falhaDe(erro))),
      { enableHighAccuracy: true, timeout: PRAZO_MS, maximumAge: 0 },
    );
  });
}

/** O que dizer à pessoa quando o aparelho não entrega a posição. */
export const ORIENTACAO_DA_FALHA: Record<FalhaDaPosicao, string> = {
  negada:
    "A localização está bloqueada para este site. Libere a localização nas permissões do navegador e tente novamente.",
  indisponivel:
    "O aparelho não conseguiu ler a localização. Ative a localização do celular e tente novamente em um lugar aberto.",
  tempo_esgotado:
    "A localização demorou demais para responder. Tente novamente em um lugar aberto.",
  sem_suporte: "Este navegador não informa a localização. Bata o ponto pelo celular.",
};
