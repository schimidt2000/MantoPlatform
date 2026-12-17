/**
 * O aparelho no login e no "Sair" (feature 386).
 *
 * O login feito no aplicativo manda `aparelho` no corpo: é assim que o servidor prende a sessão a
 * este celular (`contracts/api.md` §1). No navegador, `dadosDoAparelho()` devolve `null` e o login
 * segue como sempre foi.
 */
import { plataforma, versaoDaCasca, type Lado, type Plataforma } from "./ambiente";
import { esquecerAvisosNoAparelho } from "./avisos";
import { voltarParaACasca } from "./casca";
import { gravarCookiesEmDisco } from "./cookies";
import { encerrarNoServidor, marcarDestravado, travar } from "./entrada";
import { ponte } from "./ponte";
import { CHAVES } from "./preferencias";

/** O campo `aparelho` do login. */
export interface Aparelho {
  instalacao_id: string;
  plataforma: Plataforma;
  nome?: string;
  versao_casca?: string;
}

/** Nome para a pessoa reconhecer o celular numa lista: o modelo no Android, "iPhone" na Apple. */
function nomeDoAparelho(onde: Plataforma): string {
  if (onde === "ios") return /iPad/.test(navigator.userAgent) ? "iPad" : "iPhone";
  const modelo = /Android [\d.]+; ([^;)]+?)(?: Build\/[^;)]*)?[;)]/.exec(navigator.userAgent);
  return modelo?.[1]?.trim() || "Android";
}

function novoIdentificador(): string {
  if (typeof crypto.randomUUID === "function") return crypto.randomUUID();
  const bytes = crypto.getRandomValues(new Uint8Array(16));
  return Array.from(bytes, (byte) => byte.toString(16).padStart(2, "0")).join("");
}

/** Dados deste celular para o corpo do login. `null` fora do aplicativo. */
export async function dadosDoAparelho(): Promise<Aparelho | null> {
  const aparelho = await ponte();
  const onde = plataforma();
  if (!aparelho || !onde) return null;
  let instalacao = await aparelho.preferencias.ler(CHAVES.instalacao);
  if (!instalacao) {
    // A casca gera o identificador na primeira abertura; se não gerou, nasce aqui.
    instalacao = novoIdentificador();
    await aparelho.preferencias.gravar(CHAVES.instalacao, instalacao);
  }
  return {
    instalacao_id: instalacao,
    plataforma: onde,
    nome: nomeDoAparelho(onde),
    versao_casca: versaoDaCasca() ?? undefined,
  };
}

/**
 * Depois de um login com senha no aplicativo: lembra o lado, para a casca abrir direto nele, e
 * conta o login como conferência deste processo. Fora do aplicativo não faz nada.
 */
export async function aposLogin(lado: Lado): Promise<void> {
  const aparelho = await ponte();
  if (!aparelho) return;
  await aparelho.preferencias.gravar(CHAVES.lado, lado);
  // Sessão nova: um "Sair" antigo que tivesse ficado por concluir não pode derrubá-la.
  await aparelho.preferencias.apagar(CHAVES.sairPendente);
  marcarDestravado();
  await gravarCookiesEmDisco();
}

/** O lado lembrado neste celular, ou `null`. */
export async function ladoLembrado(): Promise<Lado | null> {
  const aparelho = await ponte();
  const valor = aparelho ? await aparelho.preferencias.ler(CHAVES.lado) : null;
  return valor === "sistema" || valor === "portal" ? valor : null;
}

/**
 * "Sair" dentro do aplicativo: encerra a sessão, cancela este celular no servidor, apaga do
 * aparelho a chave da entrada direta e o lado lembrado, e volta para a escolha.
 *
 * Sem rede o celular esquece tudo do mesmo jeito: quem toca em "Sair" tem de sair. O segredo que
 * sobra no servidor ninguém mais sabe refazer; o cookie da sessão, que a página não consegue
 * apagar, fica marcado para ser encerrado antes de qualquer tela abrir de novo
 * (`prepararAbertura`).
 */
export async function sairDoApp(): Promise<void> {
  const encerrou = await encerrarNoServidor();
  // O servidor já esqueceu o aparelho (ou vai esquecer no "Sair" pendente): o celular também.
  await esquecerAvisosNoAparelho();
  const aparelho = await ponte();
  if (aparelho) {
    await aparelho.cofre.apagar();
    for (const chave of [
      CHAVES.entradaDireta,
      CHAVES.sais,
      CHAVES.ofertaFeita,
      CHAVES.ofertaAvisos,
      CHAVES.lado,
    ]) {
      await aparelho.preferencias.apagar(chave);
    }
    if (!encerrou) await aparelho.preferencias.gravar(CHAVES.sairPendente, "1");
  }
  travar();
  await gravarCookiesEmDisco();
  voltarParaACasca();
}
