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
 *   (padrão `/`; em desenvolvimento os dois lados rodam em portas diferentes).
 */
import { ErroDoCofre, type Cofre, type Ponte, type Preferencias } from "./ponte";

const PREFIXO = "manto.duble.pref.";
const CHAVE_DO_COFRE = "manto.duble.cofre";
const CHAVE_DA_BIOMETRIA = "manto.dubla_biometria";
const ESPERA_DA_BIOMETRIA_MS = 400;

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
