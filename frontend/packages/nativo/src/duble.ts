/**
 * Dublê do aparelho para o navegador, só em desenvolvimento (feature 386).
 *
 * Deixa conferir no computador as telas que só existem dentro do aplicativo: escolha do lado,
 * oferta da entrada direta, tela de destravar. Liga com `localStorage["manto.dubla_app"]` igual a
 * `"android"` ou `"ios"`. Não imita segurança nenhuma: a "chave do cofre" fica em `localStorage`.
 * O código de produção nunca importa este arquivo (o `import` fica atrás de `import.meta.env.DEV`).
 *
 * Chaves que o dublê lê:
 * - `manto.dubla_biometria`: `ok` (padrão), `cancela`, `bloqueada`, `perdida` ou `sem`;
 * - `manto.dubla_sistema` e `manto.dubla_portal`: endereço de cada lado na tela de escolha
 *   (padrão `/`; em desenvolvimento os dois lados rodam em portas diferentes);
 * - `manto.dubla_avisos`: `pergunta` (padrão), `concede`, `nega` ou `falha` (o serviço de avisos
 *   não devolve o identificador). O identificador de mentira só vale contra o servidor local, onde a
 *   trava `WEB_PUSH_SUPPRESS` impede qualquer envio.
 *
 * Chaves que o dublê grava: `manto.duble.aviso`, o identificador de mentira (some no
 * `desregistrar`, como no plugin), e `manto.duble.avisos_limpos`, quantas vezes a limpeza dos avisos
 * entregues deu certo. Com `ios`, ela imita o plugin do iPhone e recusa a limpeza antes de um
 * registro na mesma página.
 */
import type { AvisosDoAparelho, Permissao } from "./avisos";
import { ErroDoCofre, type Cofre, type Ponte, type Preferencias } from "./ponte";

const PREFIXO = "manto.duble.pref.";
const CHAVE_DO_COFRE = "manto.duble.cofre";
const CHAVE_DA_BIOMETRIA = "manto.dubla_biometria";
const ESPERA_DA_BIOMETRIA_MS = 400;
const CHAVE_DOS_AVISOS_LIMPOS = "manto.duble.avisos_limpos";
/** O plugin do iPhone só limpa depois de um registro, com sucesso ou falha, no mesmo processo. */
let registroPedido = false;

const preferencias: Preferencias = {
  async ler(chave) {
    return window.localStorage.getItem(PREFIXO + chave);
  },
  async gravar(chave, valor) {
    window.localStorage.setItem(PREFIXO + chave, valor);
  },
  async apagar(chave) {
    window.localStorage.removeItem(PREFIXO + chave);
  },
};

function biometria(): string {
  return window.localStorage.getItem(CHAVE_DA_BIOMETRIA) ?? "ok";
}

/** Finge o pedido de rosto ou digital: espera um instante e responde conforme a chave de teste. */
async function conferirBiometria(): Promise<void> {
  await new Promise((resolve) => window.setTimeout(resolve, ESPERA_DA_BIOMETRIA_MS));
  const modo = biometria();
  if (modo === "cancela") throw new ErroDoCofre("cancelado");
  if (modo === "bloqueada") throw new ErroDoCofre("bloqueado");
  if (modo === "sem") throw new ErroDoCofre("indisponivel");
}

const cofre: Cofre = {
  async disponivel() {
    return biometria() !== "sem";
  },
  async guardar(chave) {
    await conferirBiometria();
    window.localStorage.setItem(CHAVE_DO_COFRE, chave);
  },
  async ler() {
    await conferirBiometria();
    const chave = biometria() === "perdida" ? null : window.localStorage.getItem(CHAVE_DO_COFRE);
    if (!chave) throw new ErroDoCofre("sem_chave");
    return chave;
  },
  async apagar() {
    window.localStorage.removeItem(CHAVE_DO_COFRE);
  },
};

export const ponteDoDuble: Ponte = { preferencias, cofre };

const CHAVE_DOS_AVISOS = "manto.dubla_avisos";
const CHAVE_DO_IDENTIFICADOR = "manto.duble.aviso";

function modoDosAvisos(): string {
  return window.localStorage.getItem(CHAVE_DOS_AVISOS) ?? "pergunta";
}

/** Os avisos de mentira: a permissão segue a chave de teste; o toque não acontece no computador. */
export const avisosDoDuble: AvisosDoAparelho = {
  async permissao(): Promise<Permissao> {
    const modo = modoDosAvisos();
    if (modo === "nega") return "negada";
    return modo === "pergunta" ? "perguntar" : "concedida";
  },
  async pedirPermissao(): Promise<Permissao> {
    await new Promise((resolve) => window.setTimeout(resolve, ESPERA_DA_BIOMETRIA_MS));
    // A resposta ao pedido fica lembrada, como no celular.
    if (modoDosAvisos() === "pergunta") window.localStorage.setItem(CHAVE_DOS_AVISOS, "concede");
    return this.permissao();
  },
  async prepararCanal() {},
  async identificador() {
    registroPedido = true;
    if (modoDosAvisos() === "falha") throw new Error("sem identificador");
    let token = window.localStorage.getItem(CHAVE_DO_IDENTIFICADOR);
    if (!token) {
      token = `duble:${crypto.randomUUID()}`;
      window.localStorage.setItem(CHAVE_DO_IDENTIFICADOR, token);
    }
    return token;
  },
  async limparEntregues() {
    if (window.localStorage.getItem("manto.dubla_app") === "ios" && !registroPedido) {
      throw new Error("o iPhone recusa a limpeza antes do registro");
    }
    const vezes = Number(window.localStorage.getItem(CHAVE_DOS_AVISOS_LIMPOS) ?? "0") + 1;
    window.localStorage.setItem(CHAVE_DOS_AVISOS_LIMPOS, String(vezes));
  },
  async desregistrar() {
    window.localStorage.removeItem(CHAVE_DO_IDENTIFICADOR);
  },
  aoTocar() {
    return () => undefined;
  },
};

/**
 * Tela de escolha de mentira, no lugar da casca. Desenhada à mão, sem React, porque substitui a
 * página inteira, como a casca de verdade faz.
 */
export function mostrarEscolhaDoDuble(): void {
  const destinos: Array<[string, string, string]> = [
    ["sistema", "Sistema", window.localStorage.getItem("manto.dubla_sistema") ?? "/"],
    ["portal", "Portal do Artista", window.localStorage.getItem("manto.dubla_portal") ?? "/"],
  ];
  const tela = document.createElement("div");
  tela.setAttribute("data-testid", "duble-da-casca");
  tela.style.cssText =
    "position:fixed;inset:0;z-index:9999;display:flex;flex-direction:column;gap:16px;" +
    "align-items:center;justify-content:center;padding:24px;background:#16121f;color:#fff;" +
    "font-family:system-ui,sans-serif;";
  const titulo = document.createElement("h1");
  titulo.textContent = "Manto";
  titulo.style.cssText = "font-size:28px;font-weight:700;margin:0;";
  const aviso = document.createElement("p");
  aviso.textContent = "Dublê da casca (só em desenvolvimento). Onde você quer entrar?";
  aviso.style.cssText = "font-size:14px;opacity:.75;margin:0 0 8px;text-align:center;";
  tela.append(titulo, aviso);
  for (const [lado, rotulo, endereco] of destinos) {
    const botao = document.createElement("button");
    botao.type = "button";
    botao.textContent = rotulo;
    botao.style.cssText =
      "width:100%;max-width:320px;padding:16px;border:0;border-radius:14px;font-size:17px;" +
      "font-weight:600;background:#7c5cff;color:#fff;";
    botao.addEventListener("click", () => {
      window.localStorage.setItem(`${PREFIXO}manto.lado`, lado);
      window.location.replace(endereco);
    });
    tela.append(botao);
  }
  document.body.append(tela);
}
