/**
 * Volta para a casca do aplicativo: a página local que mostra a escolha entre Sistema e Portal.
 */
import { dubleLigado, plataforma, type Plataforma } from "./ambiente";
import { ponte } from "./ponte";
import { CHAVES } from "./preferencias";

/** Endereço da página local da casca em cada plataforma (padrão do Capacitor). */
const ENDERECO_DA_CASCA: Record<Plataforma, string> = {
  android: "https://localhost/",
  ios: "capacitor://localhost/",
};

/**
 * Troca o site pela casca. `replace`, e não `assign`: o voltar do Android na casca não pode
 * reabrir a tela de onde a pessoa acabou de sair. Fora do aplicativo não faz nada.
 */
export function voltarParaACasca(): void {
  if (import.meta.env.DEV && dubleLigado()) {
    void import("./duble").then((duble) => duble.mostrarEscolhaDoDuble());
    return;
  }
  const onde = plataforma();
  if (onde) window.location.replace(ENDERECO_DA_CASCA[onde]);
}

/**
 * Esquece o lado lembrado e volta para a casca, que então mostra a escolha. É o "Voltar para a
 * escolha" da tela de login: não mexe em sessão nem na entrada direta.
 */
export async function voltarParaAEscolha(): Promise<void> {
  const aparelho = await ponte();
  if (aparelho) await aparelho.preferencias.apagar(CHAVES.lado);
  voltarParaACasca();
}
