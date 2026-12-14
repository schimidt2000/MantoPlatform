/**
 * Casca do aplicativo Manto (feature 386, Entrega 1). Abre direto o lado lembrado ou mostra a
 * escolha; antes de trocar a página pelo site, confere se o servidor responde. Contrato com as SPAs:
 * specs/386-app-celular/contracts/api.md §4.
 */
import { App } from '@capacitor/app';
import { Capacitor } from '@capacitor/core';
import { ENDERECO_DO_LADO, ENDERECO_DO_SITE, type Lado } from './destinos';
import {
  fecharFolha,
  folhaAberta,
  ligarTela,
  mostrarAbrindo,
  mostrarEscolha,
  mostrarRecado,
} from './escolha';
import { garantirInstalacao, lerLado } from './preferencias';
import { conferir } from './rede';

// Voltar do Android, antes de tudo (C15): com o plugin App instalado e sem listener, o voltar na
// primeira tela não faz nada. Folha aberta fecha a folha; senão o aplicativo vai para o fundo. Ao
// navegar para o site o listener morre sozinho (`bridge.reset()`) e quem manda passa a ser a SPA.
if (Capacitor.getPlatform() === 'android') {
  void App.addListener('backButton', () => {
    if (folhaAberta()) fecharFolha();
    else void App.minimizeApp();
  });
}

// O id da instalação tem de existir antes de a SPA abrir: ela o manda no login.
const instalacao = garantirInstalacao();

/** Confere o site e, se ele responder, troca a casca pelo lado (C10). */
async function abrir(lado: Lado): Promise<void> {
  const [resultado] = await Promise.all([conferir(ENDERECO_DO_SITE), instalacao]);
  if (resultado === null) return;
  if (resultado === 'segue') {
    // `replace`: o voltar do Android na primeira tela do site não pode cair na casca.
    window.location.replace(ENDERECO_DO_LADO[lado]);
    return;
  }
  mostrarRecado(resultado, lado);
}

ligarTela((lado) => void abrir(lado));

void lerLado().then((lado) => {
  if (lado) {
    // Lado lembrado (C11): entra direto. A casca nunca grava nem apaga o lado.
    mostrarAbrindo();
    void abrir(lado);
  } else {
    mostrarEscolha();
  }
});
