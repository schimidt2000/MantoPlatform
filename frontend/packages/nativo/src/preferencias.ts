/**
 * Chaves que o aplicativo guarda no aparelho. A casca (`mobile/src`) usa as mesmas
 * (`specs/386-app-celular/contracts/api.md` §4): mudar um nome aqui é mudar lá.
 */
export const CHAVES = {
  /** `sistema` ou `portal`: o lado em que a pessoa entrou por último. Ausente = tela de escolha. */
  lado: "manto.lado",
  /** `"1"` quando a entrada pelo rosto ou digital está ligada neste celular. */
  entradaDireta: "manto.entrada_direta",
  /** Identificador desta instalação do aplicativo (não é do aparelho: reinstalar gera outro). */
  instalacao: "manto.instalacao_id",
  /** `"1"` depois de a pessoa aceitar ou recusar a oferta da entrada direta. */
  ofertaFeita: "manto.oferta_feita",
  /** `"1"` depois de a pessoa responder à oferta dos avisos. Sair apaga: a próxima conta ouve de novo. */
  ofertaAvisos: "manto.oferta_avisos",
  /** Os dois sais de onde saem o segredo vigente e o próximo (ver `segredos.ts`). */
  sais: "manto.sais",
  /** `"1"` quando um "Sair" foi feito sem rede e o servidor ainda não encerrou a sessão. */
  sairPendente: "manto.sair_pendente",
} as const;

/** `sessionStorage`: carimbo de que este processo do aplicativo já passou pela conferência. */
export const CHAVE_DESTRAVADO = "manto.destravado";
