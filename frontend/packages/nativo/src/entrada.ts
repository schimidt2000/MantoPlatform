/**
 * Entrada direta: abrir o aplicativo com o rosto ou a digital, sem digitar a senha (feature 386).
 *
 * Contrato do servidor em `specs/386-app-celular/contracts/api.md` §1. Em resumo: o celular guarda
 * uma chave presa à biometria; dela saem o segredo vigente e o próximo; cada entrada troca o
 * vigente pelo próximo. Só o 400 e o 401 do servidor fazem o celular esquecer a chave: rede ruim,
 * 429 e erro do servidor são "tentar novamente".
 */
import { ApiRequestError, apiFetch } from "@manto/api-client";
import { noApp, type Lado } from "./ambiente";
import { gravarCookiesEmDisco } from "./cookies";
import { ErroDoCofre, ponte, type Ponte } from "./ponte";
import { CHAVES, CHAVE_DESTRAVADO } from "./preferencias";
import { acaso, derivar, lerSais, type Sais } from "./segredos";

/** O que a tela de destravar faz com cada desfecho. */
export type ResultadoDaEntrada =
  /** Sessão aberta. `perfil` é o mesmo corpo de `/api/auth/me` ou `/api/portal/auth/me`. */
  | { tipo: "entrou"; lado: Lado; perfil: unknown }
  /** A pessoa cancelou o pedido, ou o rosto/a digital não conferiu. */
  | { tipo: "cancelado" }
  /** O aparelho travou a biometria por excesso de tentativas. */
  | { tipo: "bloqueado" }
  /** Nada foi perdido: é só repetir. */
  | { tipo: "tentar_de_novo"; motivo: "rede" | "servidor" }
  /** Não há mais entrada direta neste celular; a sessão foi encerrada. Vai para o login. */
  | { tipo: "senha" };

export type ResultadoDeLigar =
  | "ligada"
  /** A pessoa cancelou o pedido de rosto ou digital. */
  | "cancelado"
  /** Aparelho sem biometria forte cadastrada, ou fora do aplicativo. */
  | "indisponivel"
  /** O servidor só liga logo depois de um login com senha (10 minutos). */
  | "sem_senha_recente"
  | "falhou";

export interface SituacaoDaEntradaDireta {
  /** Este celular pode ter entrada direta (está no aplicativo e tem biometria forte). */
  disponivel: boolean;
  ligada: boolean;
  /** A pessoa já respondeu à oferta (aceitou ou recusou). */
  ofertaFeita: boolean;
}

interface RespostaDeEntrar {
  lado: Lado;
  perfil: unknown;
}

interface SituacaoNoServidor {
  registrado: boolean;
  entrada_direta: boolean;
  avisos: boolean;
  pode_ligar: boolean;
}

/** Marca que este processo do aplicativo já passou pela conferência (ou por um login com senha). */
export function marcarDestravado(): void {
  try {
    window.sessionStorage.setItem(CHAVE_DESTRAVADO, String(Date.now()));
  } catch {
    // Sem `sessionStorage` a conferência se repete a cada recarga: incômodo, não inseguro.
  }
}

/** Faz a próxima abertura (ou a volta do segundo plano) pedir a conferência de novo. */
export function travar(): void {
  try {
    window.sessionStorage.removeItem(CHAVE_DESTRAVADO);
  } catch {
    // Nada a remover.
  }
}

function destravadoNesteProcesso(): boolean {
  try {
    return window.sessionStorage.getItem(CHAVE_DESTRAVADO) !== null;
  } catch {
    return false;
  }
}

async function entradaDiretaLigada(aparelho: Ponte): Promise<boolean> {
  return (await aparelho.preferencias.ler(CHAVES.entradaDireta)) === "1";
}

const ouvintes = new Set<() => void>();

/**
 * Avisa quando a entrada direta deste celular liga ou desliga. O retorno desliga a escuta.
 *
 * Existe porque a mesma informação aparece em mais de um lugar ao mesmo tempo: a oferta que sobe
 * depois do login e o interruptor do menu, que o `AppLayout` desenha duas vezes.
 */
export function aoMudarEntradaDireta(aoMudar: () => void): () => void {
  ouvintes.add(aoMudar);
  return () => ouvintes.delete(aoMudar);
}

function avisarMudanca(): void {
  for (const ouvinte of ouvintes) ouvinte();
}

/** Apaga do celular tudo o que é da entrada direta. O lado lembrado fica. */
async function esquecer(aparelho: Ponte): Promise<void> {
  await aparelho.cofre.apagar();
  await aparelho.preferencias.apagar(CHAVES.entradaDireta);
  await aparelho.preferencias.apagar(CHAVES.sais);
  avisarMudanca();
}

/**
 * Encerra a sessão e cancela este aparelho no servidor, e só então esquece a chave.
 *
 * A ordem importa: com a entrada direta ligada, o cookie de sessão ainda vale por algumas horas.
 * Esquecer a chave sem encerrar a sessão deixaria o aplicativo abrir direto, sem conferência
 * nenhuma. Se o servidor não confirmar (sem rede, ou fora do ar), nada é esquecido e a pessoa
 * tenta de novo.
 */
async function encerrarEEsquecer(aparelho: Ponte): Promise<boolean> {
  try {
    await apiFetch<void>("/api/app/sair", { method: "POST", body: "{}" });
  } catch {
    return false;
  }
  await esquecer(aparelho);
  // Quem perdeu a entrada direta sem ter pedido (o servidor recusou, a chave sumiu) volta a
  // receber a oferta no próximo login com senha. Quem desligou pelo menu, não.
  await aparelho.preferencias.apagar(CHAVES.ofertaFeita);
  await gravarCookiesEmDisco();
  return true;
}

/**
 * Encerra a sessão no servidor e cancela este celular lá. Falso quando o servidor não chegou a
 * decidir (sem rede, 429 ou 5xx): a sessão pode continuar valendo.
 */
export async function encerrarNoServidor(): Promise<boolean> {
  try {
    await apiFetch<void>("/api/app/sair", { method: "POST", body: "{}" });
    return true;
  } catch (erro) {
    // Resposta de recusa (não havia sessão de aplicativo): não sobrou nada para encerrar.
    return erro instanceof ApiRequestError && erro.status < 500 && erro.status !== 429;
  }
}

/**
 * Um "Sair" feito sem rede fica pela metade: o celular esquece tudo, mas o cookie da sessão
 * segue valendo no servidor, e a página não consegue apagá-lo. Antes de abrir qualquer tela o
 * encerramento é refeito. Falso enquanto o servidor não responder.
 */
async function concluirSaidaPendente(aparelho: Ponte): Promise<boolean> {
  if ((await aparelho.preferencias.ler(CHAVES.sairPendente)) !== "1") return true;
  if (!(await encerrarNoServidor())) return false;
  await aparelho.preferencias.apagar(CHAVES.sairPendente);
  await gravarCookiesEmDisco();
  return true;
}

/**
 * Antes de desenhar as rotas: a tela pode seguir, ou tem de pedir a conferência primeiro?
 *
 * `travado` só com a entrada direta ligada e sem conferência neste processo. Recarregar a página
 * ou trocar de lado dentro do aplicativo não pede de novo; fechar e abrir o aplicativo pede.
 * `sem_rede` quando há um "Sair" por concluir e o servidor não respondeu: nenhuma tela abre com
 * a sessão que a pessoa mandou encerrar.
 */
export async function prepararAbertura(): Promise<"segue" | "travado" | "sem_rede"> {
  if (!noApp()) return "segue";
  const aparelho = await ponte();
  if (!aparelho) return "segue";
  if (!(await concluirSaidaPendente(aparelho))) return "sem_rede";
  if (!(await entradaDiretaLigada(aparelho))) return "segue";
  return destravadoNesteProcesso() ? "segue" : "travado";
}

let entradaEmCurso: Promise<ResultadoDaEntrada> | null = null;

/**
 * Pede o rosto ou a digital e troca o segredo por uma sessão.
 *
 * Chamadas simultâneas dividem o mesmo pedido: dois pedidos de biometria ao mesmo tempo (o
 * `StrictMode` monta o efeito duas vezes) fariam duas trocas, e a segunda pareceria uma cópia.
 */
export function destravar(): Promise<ResultadoDaEntrada> {
  entradaEmCurso ??= entrar().finally(() => {
    entradaEmCurso = null;
  });
  return entradaEmCurso;
}

async function entrar(): Promise<ResultadoDaEntrada> {
  const aparelho = await ponte();
  if (!aparelho) return { tipo: "senha" };

  const semEntradaDireta = async (): Promise<ResultadoDaEntrada> =>
    (await encerrarEEsquecer(aparelho))
      ? { tipo: "senha" }
      : { tipo: "tentar_de_novo", motivo: "rede" };

  const sais = lerSais(await aparelho.preferencias.ler(CHAVES.sais));
  if (!sais) return semEntradaDireta();

  let chave: string;
  try {
    chave = await aparelho.cofre.ler();
  } catch (erro) {
    const motivo = erro instanceof ErroDoCofre ? erro.motivo : "cancelado";
    if (motivo === "sem_chave" || motivo === "indisponivel") return semEntradaDireta();
    return { tipo: motivo === "bloqueado" ? "bloqueado" : "cancelado" };
  }

  const [segredo, novo] = await Promise.all([derivar(chave, sais.a), derivar(chave, sais.n)]);
  let resposta: RespostaDeEntrar;
  try {
    resposta = await apiFetch<RespostaDeEntrar>("/api/app/entrar", {
      method: "POST",
      body: JSON.stringify({ segredo, novo }),
    });
  } catch (erro) {
    if (!(erro instanceof ApiRequestError)) return { tipo: "tentar_de_novo", motivo: "rede" };
    // 400 e 401: o servidor não aceita mais este segredo. 429 e 5xx: é só esperar.
    if (erro.status === 400 || erro.status === 401) return semEntradaDireta();
    return { tipo: "tentar_de_novo", motivo: "servidor" };
  }

  // O servidor já trocou: o próximo virou o vigente. Se esta gravação falhar, a abertura seguinte
  // repete a mesma troca, e o servidor a aceita sem girar de novo.
  const seguintes: Sais = { a: sais.n, n: acaso() };
  try {
    await aparelho.preferencias.gravar(CHAVES.sais, JSON.stringify(seguintes));
  } catch {
    // Repete na próxima abertura.
  }
  marcarDestravado();
  await gravarCookiesEmDisco();
  return { tipo: "entrou", lado: resposta.lado, perfil: resposta.perfil };
}

/**
 * "Entrar com a senha" na tela de destravar: encerra a sessão, cancela o aparelho no servidor e
 * esquece a chave. Falso quando não há rede (nada muda).
 */
export async function desistirDaEntradaDireta(): Promise<boolean> {
  const aparelho = await ponte();
  return aparelho ? encerrarEEsquecer(aparelho) : true;
}

/** O que este celular tem de entrada direta, sem falar com o servidor. */
export async function situacaoDaEntradaDireta(): Promise<SituacaoDaEntradaDireta> {
  const aparelho = await ponte();
  if (!aparelho) return { disponivel: false, ligada: false, ofertaFeita: false };
  const [disponivel, ligada, oferta] = await Promise.all([
    aparelho.cofre.disponivel(),
    entradaDiretaLigada(aparelho),
    aparelho.preferencias.ler(CHAVES.ofertaFeita),
  ]);
  return { disponivel, ligada, ofertaFeita: oferta === "1" };
}

/**
 * A tela deve oferecer a entrada direta agora? Só logo depois de um login com senha feito no
 * aplicativo, num celular com biometria, a quem ainda não respondeu à oferta.
 */
export async function deveOferecerEntradaDireta(): Promise<boolean> {
  const local = await situacaoDaEntradaDireta();
  if (!local.disponivel || local.ligada || local.ofertaFeita) return false;
  try {
    const servidor = await apiFetch<SituacaoNoServidor>("/api/app/aparelhos/atual");
    return servidor.registrado && servidor.pode_ligar;
  } catch {
    return false;
  }
}

/** Registra que a pessoa respondeu à oferta, para ela não reaparecer a cada login. */
export async function dispensarOferta(): Promise<void> {
  const aparelho = await ponte();
  if (aparelho) await aparelho.preferencias.gravar(CHAVES.ofertaFeita, "1");
}

/** Liga a entrada direta neste celular. Pede o rosto ou a digital no Android. */
export async function ligarEntradaDireta(): Promise<ResultadoDeLigar> {
  const aparelho = await ponte();
  if (!aparelho || !(await aparelho.cofre.disponivel())) return "indisponivel";

  const chave = acaso();
  const sais: Sais = { a: acaso(), n: acaso() };
  try {
    await aparelho.cofre.guardar(chave);
  } catch (erro) {
    return erro instanceof ErroDoCofre && erro.motivo === "cancelado" ? "cancelado" : "falhou";
  }

  try {
    // Os sais antes do servidor: sem a chave eles não servem, e assim o servidor nunca fica com
    // um segredo que o celular não sabe refazer.
    await aparelho.preferencias.gravar(CHAVES.sais, JSON.stringify(sais));
    await apiFetch<void>("/api/app/aparelhos/atual/entrada-direta", {
      method: "POST",
      body: JSON.stringify({ segredo: await derivar(chave, sais.a) }),
    });
  } catch (erro) {
    await esquecer(aparelho);
    return erro instanceof ApiRequestError && erro.status === 403 ? "sem_senha_recente" : "falhou";
  }

  await aparelho.preferencias.gravar(CHAVES.entradaDireta, "1");
  await aparelho.preferencias.gravar(CHAVES.ofertaFeita, "1");
  marcarDestravado();
  avisarMudanca();
  return "ligada";
}

/** Desliga a entrada direta deste celular. A sessão continua. */
export async function desligarEntradaDireta(): Promise<void> {
  const aparelho = await ponte();
  if (!aparelho) return;
  try {
    await apiFetch<void>("/api/app/aparelhos/atual/entrada-direta", { method: "DELETE" });
  } catch {
    // Sem rede o servidor fica com um segredo que ninguém mais sabe refazer: sem a chave, é letra
    // morta, e ele vence sozinho.
  }
  await esquecer(aparelho);
}
