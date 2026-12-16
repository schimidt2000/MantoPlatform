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

/**
 * Prazo da espera pelo id (Resposta do Windows, Passo 2). Se o Preferences não responder, a casca não
 * pode ficar em "Abrindo…" por causa do id: vencido o prazo, navega mesmo sem ele. Nada se perde, porque
 * a SPA gera o id no login se ele faltar (`dadosDoAparelho()`). O relógio conta a partir de cada
 * tentativa; com o id já gravado, a espera é nenhuma.
 */
const PRAZO_DO_ID_MS = 3000;

function esperarInstalacao(): Promise<void> {
  let relogio: ReturnType<typeof setTimeout> | undefined;
  const prazo = new Promise<void>((resolver) => {
    relogio = setTimeout(resolver, PRAZO_DO_ID_MS);
  });
  return Promise.race([instalacao, prazo]).finally(() => clearTimeout(relogio));
}

/**
 * Prazo do documento (C26). A conferência pode passar e o documento do site ficar pendurado: a
 * WebView não tem prazo próprio (medido: mais de 7 min em "Abrindo…", no Android e no iPhone). Se a
 * casca ainda estiver viva quando o prazo vencer, a navegação não confirmou: para tudo e mostra o
 * mesmo "Sem conexão". Se confirmar, a casca morre e o relógio com ela.
 */
const PRAZO_DO_DOCUMENTO_MS = 15000;

/** Relógio da navegação em curso; toda tentativa nova o desarma antes de começar. */
let relogioDoDocumento: ReturnType<typeof setTimeout> | undefined;

function desarmarRelogioDoDocumento(): void {
  if (relogioDoDocumento !== undefined) clearTimeout(relogioDoDocumento);
  relogioDoDocumento = undefined;
}

/** Confere o site e, se ele responder, troca a casca pelo lado (C10). */
async function abrir(lado: Lado): Promise<void> {
  // Um relógio antigo não pode vencer no meio desta tentativa e derrubar a tela dela.
  desarmarRelogioDoDocumento();
  const [resultado] = await Promise.all([conferir(ENDERECO_DO_SITE), esperarInstalacao()]);
  // Ficha velha: outra tentativa começou depois desta e é ela quem cuida da tela e do relógio.
  if (resultado === null) return;
  if (resultado === 'segue') {
    // `replace`: o voltar do Android na primeira tela do site não pode cair na casca.
    window.location.replace(ENDERECO_DO_LADO[lado]);
    relogioDoDocumento = setTimeout(() => {
      relogioDoDocumento = undefined;
      // Cancela a navegação pendurada: sem isso o site poderia surgir depois, por cima do recado.
      window.stop();
      // `mostrarRecado` destrava os botões e prepara o "Tentar novamente" para este lado.
      mostrarRecado('sem_rede', lado);
    }, PRAZO_DO_DOCUMENTO_MS);
    return;
  }
  mostrarRecado(resultado, lado);
}

ligarTela((lado) => void abrir(lado));

/**
 * Rede de segurança da abertura. A tela fica no escuro da abertura até a casca decidir o que mostrar
 * (C6); se a leitura do lado nunca respondesse, ficaria escura para sempre. Vencido o prazo, mostra
 * a escolha; a resposta que chegar depois é ignorada (o `race` já decidiu).
 */
const PRAZO_DA_LEITURA_DO_LADO_MS = 3000;

function lerLadoComPrazo(): Promise<Lado | null> {
  let relogio: ReturnType<typeof setTimeout> | undefined;
  const prazo = new Promise<null>((resolver) => {
    relogio = setTimeout(() => resolver(null), PRAZO_DA_LEITURA_DO_LADO_MS);
  });
  return Promise.race([lerLado(), prazo]).finally(() => clearTimeout(relogio));
}

void lerLadoComPrazo().then((lado) => {
  if (lado) {
    // Lado lembrado (C11): entra direto. A casca nunca grava nem apaga o lado.
    mostrarAbrindo();
    void abrir(lado);
  } else {
    mostrarEscolha();
  }
});
