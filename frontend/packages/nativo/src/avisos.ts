/**
 * Avisos no aplicativo de celular (feature 386, Entrega 2).
 *
 * O aviso do aparelho substitui, dentro do app, o Web Push do navegador (feature 332): o servidor
 * entrega o mesmo aviso aos dois, e quem tem o app com avisos num sistema deixa de receber pelo
 * navegador do celular desse sistema. Aqui ficam o pedido de permissão, o registro do identificador
 * (`PUT /api/app/aparelhos/atual/avisos`), a renovação a cada abertura e o toque no aviso.
 *
 * No navegador tudo responde "sem suporte" e nada é carregado. Contrato:
 * `specs/386-app-celular/contracts/api.md` §2.
 */
import { apiFetch } from "@manto/api-client";
import { dubleLigado, noApp, plataforma, temPlugin } from "./ambiente";
import { ponte } from "./ponte";
import { CHAVES } from "./preferencias";

export type Permissao = "concedida" | "negada" | "perguntar";

/** O que o pacote precisa do plugin de avisos; o real e o dublê seguem a mesma forma. */
export interface AvisosDoAparelho {
  permissao(): Promise<Permissao>;
  /** Abre o pedido do sistema. Chame no gesto do toque: o iPhone recusa o pedido feito depois. */
  pedirPermissao(): Promise<Permissao>;
  prepararCanal(android: boolean): Promise<void>;
  /** O identificador do aparelho no serviço de avisos. Levanta se o serviço não responder. */
  identificador(): Promise<string>;
  limparEntregues(): Promise<void>;
  /**
   * Apaga o identificador no aparelho. No Android também desliga a inicialização automática do FCM,
   * que o registro religou; no iPhone o plugin só cancela o registro na Apple.
   */
  desregistrar(): Promise<void>;
  aoTocar(aoTocar: (dados: Record<string, unknown>) => void): () => void;
}

/**
 * - `sem_suporte`: navegador, ou casca sem o plugin de avisos;
 * - `desligado`: o servidor ainda não tem a credencial do serviço de avisos, ou a sessão não é do app;
 * - `negado`: a pessoa recusou as notificações nos ajustes do celular;
 * - `inativo` / `ativo`.
 */
export type EstadoDosAvisosNoApp = "sem_suporte" | "desligado" | "negado" | "inativo" | "ativo";

/** A pessoa recusou o pedido de notificações. */
export class AvisosRecusados extends Error {}

/** O que a pessoa recebe no celular: Conversas e lembretes do ponto (equipe) ou Portal (artista). */
export type AvisoPara = "conversas" | "ponto" | "portal";

interface SituacaoDoAparelho {
  registrado: boolean;
  avisos: boolean;
  avisos_configurados?: boolean;
  avisos_para?: AvisoPara[];
}

interface RespostaDosAvisos {
  avisos: boolean;
  configurado: boolean;
}

const ROTA = "/api/app/aparelhos/atual/avisos";
/** O servidor descarta o identificador parado há 90 dias; renovar a cada seis horas sobra. */
const RENOVAR_A_CADA_MS = 6 * 60 * 60_000;
let renovadoEm = 0;

/** O plugin de avisos, ou `null` fora do app. */
async function aparelho(): Promise<AvisosDoAparelho | null> {
  if (import.meta.env.DEV && dubleLigado()) return (await import("./duble")).avisosDoDuble;
  if (!noApp() || !temPlugin("PushNotifications")) return null;
  return (await import("./avisos-real")).avisosReais;
}

/** O app tem como receber avisos aqui (dentro do app e com o plugin). Síncrono. */
export function avisosNoApp(): boolean {
  if (import.meta.env.DEV && dubleLigado()) return true;
  return noApp() && temPlugin("PushNotifications");
}

async function registrar(avisos: AvisosDoAparelho): Promise<boolean> {
  await avisos.prepararCanal(plataforma() === "android");
  const token = await avisos.identificador();
  const resposta = await apiFetch<RespostaDosAvisos>(ROTA, {
    method: "PUT",
    body: JSON.stringify({ token, tipo: "fcm" }),
  });
  renovadoEm = Date.now();
  return resposta.avisos;
}

/** O estado dos avisos neste celular, para a conta logada. Falha de rede levanta. */
export async function estadoDosAvisosNoApp(): Promise<EstadoDosAvisosNoApp> {
  const avisos = await aparelho();
  if (!avisos) return "sem_suporte";
  const situacao = await apiFetch<SituacaoDoAparelho>("/api/app/aparelhos/atual");
  if (!situacao.registrado || !situacao.avisos_configurados) return "desligado";
  const permissao = await avisos.permissao();
  if (permissao === "negada") return "negado";
  return situacao.avisos && permissao === "concedida" ? "ativo" : "inativo";
}

/**
 * Pede a permissão (ainda no gesto do toque, antes de qualquer espera), prepara o canal e registra
 * o identificador para a conta logada.
 *
 * @throws AvisosRecusados quando a pessoa recusa o pedido.
 */
export async function ligarAvisos(): Promise<EstadoDosAvisosNoApp> {
  const avisos = await aparelho();
  if (!avisos) return "sem_suporte";
  let permissao = await avisos.permissao();
  if (permissao === "perguntar") permissao = await avisos.pedirPermissao();
  if (permissao !== "concedida") throw new AvisosRecusados();
  return (await registrar(avisos)) ? "ativo" : "inativo";
}

/**
 * A oferta dos avisos depois do login (FR-027): o app explica para que servem e só então pede a
 * permissão. Devolve o que a pessoa receberia, ou `null` quando não há o que oferecer: fora do app,
 * oferta já respondida nesta conta, servidor sem a credencial do serviço, avisos já ligados,
 * notificações bloqueadas no celular ou pessoa que não recebe aviso nenhum. Nunca levanta.
 */
export async function ofertaDosAvisos(): Promise<AvisoPara[] | null> {
  try {
    const [avisos, doApp] = await Promise.all([aparelho(), ponte()]);
    if (!avisos || !doApp) return null;
    if ((await doApp.preferencias.ler(CHAVES.ofertaAvisos)) === "1") return null;
    const situacao = await apiFetch<SituacaoDoAparelho>("/api/app/aparelhos/atual");
    const para = situacao.avisos_para ?? [];
    if (!situacao.registrado || !situacao.avisos_configurados || situacao.avisos) return null;
    if (para.length === 0 || (await avisos.permissao()) === "negada") return null;
    return para;
  } catch {
    return null;
  }
}

/** Registra que a pessoa respondeu à oferta dos avisos, para ela não voltar nesta conta. */
export async function dispensarOfertaDosAvisos(): Promise<void> {
  const doApp = await ponte();
  await doApp?.preferencias.gravar(CHAVES.ofertaAvisos, "1");
}

/** Desliga os avisos deste celular. A sessão continua. */
export async function desligarAvisos(): Promise<void> {
  await apiFetch<RespostaDosAvisos>(ROTA, { method: "PUT", body: JSON.stringify({ token: null }) });
  await esquecerAvisosNoAparelho();
}

/**
 * Limpa os avisos entregues e apaga o identificador no aparelho, depois de o servidor esquecê-lo
 * (desligar) ou de a sessão acabar ("Sair"). Sem isso, no Android, o FCM mantém o identificador vivo
 * para quem não recebe mais aviso. Nunca levanta: a falha aqui não pode travar o desligar nem o sair.
 */
export async function esquecerAvisosNoAparelho(): Promise<void> {
  try {
    const avisos = await aparelho();
    if (!avisos) return;
    // No iPhone a limpeza só é aceita depois de um registro no processo: vem antes de desregistrar.
    await avisos.limparEntregues().catch(() => undefined);
    await avisos.desregistrar().catch(() => undefined);
  } catch {
    // Plugin ausente ou falha ao carregar: nada a esquecer.
  }
}

/**
 * A cada abertura e a cada volta para a frente: no máximo a cada seis horas renova o identificador,
 * que o serviço pode trocar, e depois limpa os avisos já entregues (o número do ícone some junto).
 * A ordem importa no iPhone: o plugin recusa a limpeza enquanto não houver um registro, com sucesso
 * ou falha, no mesmo processo. Como `renovadoEm` nasce zerado com a página, a primeira abertura de
 * cada processo sempre registra antes de limpar. Sem permissão ou com os avisos desligados para esta
 * conta, só tenta limpar. Nunca levanta: é trabalho de fundo.
 */
export async function renovarAvisos(): Promise<void> {
  let avisos: AvisosDoAparelho | null = null;
  try {
    avisos = await aparelho();
    if (!avisos) return;
    if (Date.now() - renovadoEm < RENOVAR_A_CADA_MS) return;
    if ((await avisos.permissao()) !== "concedida") return;
    const situacao = await apiFetch<SituacaoDoAparelho>("/api/app/aparelhos/atual");
    if (situacao.registrado && situacao.avisos) await registrar(avisos);
  } catch {
    // Sem rede ou sessão expirada: a próxima abertura tenta de novo.
  } finally {
    await avisos?.limparEntregues().catch(() => undefined);
  }
}

/**
 * Escuta o toque no aviso e entrega o endereço da tela (`link` do aviso). O toque que abriu o app
 * chega quando a escuta começa. A conferência do aparelho (destravar) acontece antes de a tela
 * aparecer, pelo portão do app. O retorno desliga a escuta.
 */
export function aoTocarNoAviso(navegar: (link: string) => void): () => void {
  if (!avisosNoApp()) return () => undefined;
  let desligar: (() => void) | null = null;
  let cancelado = false;
  void aparelho().then((avisos) => {
    if (!avisos || cancelado) return;
    desligar = avisos.aoTocar((dados) => {
      const link = dados.link;
      // Só caminho do próprio site: o aviso vem do servidor, mas um endereço de fora não abre aqui.
      if (typeof link === "string" && link.startsWith("/") && !link.startsWith("//")) navegar(link);
    });
  });
  return () => {
    cancelado = true;
    desligar?.();
  };
}
