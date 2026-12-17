/**
 * `@manto/nativo`: o que as SPAs precisam saber do aplicativo de celular (feature 386).
 *
 * Tudo aqui é seguro no navegador: fora do aplicativo as funções devolvem falso, `null` ou não
 * fazem nada, e nenhum pacote do Capacitor é baixado. Contrato com a casca em
 * `specs/386-app-celular/contracts/api.md` §4.
 */
export { noApp, plataforma, temPlugin, versaoDaCasca } from "./ambiente";
export type { Lado, Plataforma } from "./ambiente";
export { aposLogin, dadosDoAparelho, ladoLembrado, sairDoApp } from "./aparelho";
export type { Aparelho } from "./aparelho";
export { baixarOuCompartilhar } from "./arquivos";
export {
  AvisosRecusados,
  aoTocarNoAviso,
  avisosNoApp,
  desligarAvisos,
  estadoDosAvisosNoApp,
  ligarAvisos,
} from "./avisos";
export type { EstadoDosAvisosNoApp } from "./avisos";
export { voltarParaACasca, voltarParaAEscolha } from "./casca";
export {
  aoMudarEntradaDireta,
  desligarEntradaDireta,
  destravar,
  deveOferecerEntradaDireta,
  ligarEntradaDireta,
  prepararAbertura,
  situacaoDaEntradaDireta,
} from "./entrada";
export type { ResultadoDaEntrada, ResultadoDeLigar, SituacaoDaEntradaDireta } from "./entrada";
export { aoVoltarParaAFrente } from "./frente";
export { ligarApp } from "./ligar";
export type { OpcoesDoApp } from "./ligar";
export { abrirFora, destinoDoLink, ligarLinksDoApp } from "./links";
export type { DestinoDoLink } from "./links";
export { ligarVoltarDoAndroid } from "./voltar";
export { EMAIL_DE_CONTATO } from "./contato";
export { FaleComAManto } from "./FaleComAManto";
export type { FaleComAMantoProps } from "./FaleComAManto";
export { InterruptorDaEntradaDireta } from "./InterruptorDaEntradaDireta";
export { InterruptorDosAvisos } from "./InterruptorDosAvisos";
export type { InterruptorDosAvisosProps } from "./InterruptorDosAvisos";
export type { InterruptorDaEntradaDiretaProps } from "./InterruptorDaEntradaDireta";
export { OfertaDaEntradaDireta } from "./OfertaDaEntradaDireta";
export { OfertasDepoisDoLogin } from "./OfertasDepoisDoLogin";
export { PortaoDoApp } from "./PortaoDoApp";
export type { PortaoDoAppProps } from "./PortaoDoApp";
export { TelaDestravar } from "./TelaDestravar";
export type { TelaDestravarProps } from "./TelaDestravar";
