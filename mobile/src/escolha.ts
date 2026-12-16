/**
 * Tela da casca: "Abrindo…", a escolha entre Sistema e Portal (C12), o recado de erro no alto
 * (C10, C11) e a folha "Fale com a Manto" (C14). Só desenha e repassa toques; quem decide para onde
 * ir é o `main.ts`.
 */
import { Browser } from '@capacitor/browser';
import { Clipboard } from '@capacitor/clipboard';
import {
  EMAIL_DE_CONTATO,
  ENDERECO_DA_PRIVACIDADE,
  MAILTO_CONTATO,
  MAILTO_DENUNCIA,
  type Lado,
} from './destinos';

function el<T extends HTMLElement>(id: string): T {
  const achado = document.getElementById(id);
  if (!achado) throw new Error(`Elemento #${id} ausente no index.html`);
  return achado as T;
}

const abrindo = el('abrindo');
const abrindoTexto = el('abrindo-texto');
const escolha = el('escolha');
const recado = el('recado');
const recadoTitulo = el('recado-titulo');
const recadoFrase = el('recado-frase');
const tentar = el<HTMLButtonElement>('tentar');
const botoesDeLado = Array.from(document.querySelectorAll<HTMLButtonElement>('button[data-lado]'));
const folha = el<HTMLDialogElement>('folha');
const painel = el('folha-painel');
const fale = el<HTMLButtonElement>('fale');
const copiado = el('copiado');

/** Textos da seção 4 do plano do Mac. */
const TEXTO_ABRINDO = 'Abrindo…';
const RECADO = {
  sem_rede: { titulo: 'Sem conexão', frase: 'Confira a internet e tente novamente.' },
  // "A Manto", e não "O sistema": a escolha tem um botão chamado "Sistema" (Resposta do Windows,
  // Passo 2, item 7).
  servidor: { titulo: null, frase: 'A Manto não respondeu. Tente novamente em instantes.' },
} as const;

export type Falha = keyof typeof RECADO;

/** Rótulo original de cada botão de lado, para voltar depois do "Abrindo…". */
const rotuloOriginal = new Map<HTMLButtonElement, string>();
for (const botao of botoesDeLado) {
  rotuloOriginal.set(botao, botao.querySelector('[data-rotulo]')?.textContent ?? '');
}

/** Lado da última tentativa: é ele que "Tentar novamente" repete. */
let ladoDoRecado: Lado | null = null;

/**
 * A falha chegou com a folha "Fale com a Manto" aberta: o modal deixa o resto da tela inerte e o foco
 * não chega ao recado. Ele vai para o recado quando a folha fechar, em vez de voltar para "Fale com a
 * Manto". A folha não é fechada à força: a pessoa pode estar lendo ou copiando o e-mail.
 */
let recadoEsperaFoco = false;

/** Liga ou desliga o estado "ocupado" de um botão (spinner, `aria-busy`, desabilitado). */
function marcarOcupado(botao: HTMLButtonElement, ocupado: boolean): void {
  botao.setAttribute('aria-busy', String(ocupado));
  botao.querySelector('[data-girando]')?.toggleAttribute('hidden', !ocupado);
  botao.querySelector('[data-seta]')?.toggleAttribute('hidden', ocupado);
  const rotulo = botao.querySelector('[data-rotulo]');
  if (rotulo) rotulo.textContent = ocupado ? TEXTO_ABRINDO : (rotuloOriginal.get(botao) ?? '');
}

/** Durante a conferência nada mais aceita toque: nenhum botão fica "morto" sem dizer por quê. */
function travarBotoes(travados: boolean): void {
  for (const botao of [...botoesDeLado, tentar]) botao.disabled = travados;
}

/**
 * Até aqui o fundo é o escuro da abertura nativa; `pronta` libera o fundo do tema (C6, index.html).
 * Vai no mesmo passo em que a tela aparece, para o tema claro nunca surgir com a tela vazia.
 */
function marcarPronta(): void {
  document.documentElement.classList.add('pronta');
}

/** Lado lembrado (C11): só "Abrindo…" enquanto confere. */
export function mostrarAbrindo(): void {
  escolha.hidden = true;
  abrindoTexto.textContent = '';
  abrindo.hidden = false;
  marcarPronta();
  // Um quadro depois de aparecer: o status já está na árvore de acessibilidade e o texto novo é
  // anunciado (status que surge preenchido fica mudo).
  requestAnimationFrame(() => {
    abrindoTexto.textContent = TEXTO_ABRINDO;
  });
}

/** Tela de escolha, sem recado. */
export function mostrarEscolha(): void {
  abrindo.hidden = true;
  escolha.hidden = false;
  marcarPronta();
}

/**
 * A conferência falhou: a escolha inteira, com o recado e "Tentar novamente" no alto (C11). O lado
 * lembrado continua gravado; os botões voltam a aceitar toque.
 */
export function mostrarRecado(falha: Falha, lado: Lado): void {
  ladoDoRecado = lado;
  const { titulo, frase } = RECADO[falha];
  recadoTitulo.hidden = titulo === null;
  if (titulo) recadoTitulo.textContent = titulo;
  recadoFrase.textContent = frase;
  for (const botao of [...botoesDeLado, tentar]) marcarOcupado(botao, false);
  // O rótulo do "Tentar novamente" não muda; `marcarOcupado` só mexe em `[data-rotulo]`.
  travarBotoes(false);
  recado.hidden = false;
  mostrarEscolha();
  // Com o lado lembrado a escolha surge junto com o recado e a região viva não anuncia nada; numa
  // falha repetida o texto é o mesmo. O foco no recado faz o leitor de tela ler título e frase em
  // toda falha.
  if (folhaAberta()) recadoEsperaFoco = true;
  else recado.focus();
}

/** Liga os toques da tela. `abrir` confere e navega; se falhar, chama `mostrarRecado`. */
export function ligarTela(abrir: (lado: Lado) => void): void {
  for (const botao of botoesDeLado) {
    botao.addEventListener('click', () => {
      const lado = botao.dataset.lado;
      if (lado !== 'sistema' && lado !== 'portal') return;
      travarBotoes(true);
      marcarOcupado(botao, true);
      abrir(lado);
    });
  }

  tentar.addEventListener('click', () => {
    if (!ladoDoRecado) return;
    travarBotoes(true);
    marcarOcupado(tentar, true);
    abrir(ladoDoRecado);
  });

  el('privacidade').addEventListener('click', () => {
    // Navegador dentro do aplicativo, com o fechar do sistema, que volta para a escolha (C13).
    Browser.open({ url: ENDERECO_DA_PRIVACIDADE }).catch(() => undefined);
  });

  ligarFolha();
}

/* ------------------------------ Folha "Fale com a Manto" ------------------------------ */

export function folhaAberta(): boolean {
  return folha.open;
}

export function fecharFolha(): void {
  if (folha.open) folha.close();
}

function abrirFolha(): void {
  copiado.textContent = '';
  folha.showModal();
  // Foco no primeiro botão da folha (C14).
  el('enviar').focus();
  // Um quadro depois, para a transição de entrada partir do estado escondido.
  requestAnimationFrame(() => painel.classList.remove('translate-y-4', 'opacity-0'));
}

function ligarFolha(): void {
  el('folha-email').textContent = EMAIL_DE_CONTATO;
  el<HTMLAnchorElement>('enviar').href = MAILTO_CONTATO;
  el<HTMLAnchorElement>('denunciar').href = MAILTO_DENUNCIA;

  fale.addEventListener('click', abrirFolha);
  el('fechar').addEventListener('click', fecharFolha);

  // Tocar fora: o fundo escurecido pertence ao próprio <dialog>; o painel cobre todo o resto.
  folha.addEventListener('click', (evento) => {
    if (evento.target === folha) fecharFolha();
  });

  // Vale para "Fechar", toque fora, voltar do Android e Esc: o foco volta para quem abriu, ou vai
  // para o recado que chegou com a folha aberta.
  folha.addEventListener('close', () => {
    painel.classList.add('translate-y-4', 'opacity-0');
    if (recadoEsperaFoco) {
      recadoEsperaFoco = false;
      recado.focus();
    } else {
      fale.focus();
    }
  });

  el('copiar').addEventListener('click', () => {
    // Sem aplicativo de e-mail o `mailto:` não faz nada; copiar é a saída que sempre funciona.
    Clipboard.write({ string: EMAIL_DE_CONTATO }).then(
      () => {
        copiado.textContent = 'E-mail copiado.';
      },
      () => {
        // Sem área de transferência o endereço continua na tela, selecionável.
        copiado.textContent = '';
      },
    );
  });
}
