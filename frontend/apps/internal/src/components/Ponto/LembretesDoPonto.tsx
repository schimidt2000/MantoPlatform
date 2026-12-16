import { useEffect, useState, useSyncExternalStore } from "react";
import { avisosNoApp, noApp } from "@manto/nativo";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { Bell, BellOff, BellRing, CheckCircle2 } from "lucide-react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { Button } from "@manto/ui";
import {
  AvisosNegados,
  ativarAvisos,
  estadoDosAvisos,
  useChaveDosAvisos,
  type EstadoDosAvisos,
} from "../../lib/avisos";
import { useLembretesDoPonto, type MeuPonto } from "../../lib/ponto";

/**
 * Lembretes do ponto no celular (feature 376, FR-024), sobre o registro de aparelho da 332
 * (`lib/avisos.ts`). Dois modos, porque o cartão do ponto aparece no Início e em "Meu ponto":
 *
 * - `oferta`: dentro do cartão, logo depois do "Entendi" do aviso da localização. Só a oferta e o
 *   retorno do toque; nada que fique ali todo dia.
 * - `estado`: em "Meu ponto", discreto. O que o aparelho está fazendo (ativado, bloqueado, sem
 *   suporte) e o caminho para ativar depois de "Agora não" ou para desativar.
 *
 * Desativar só desliga a preferência no servidor: o aparelho segue registrado, porque quem atende
 * as Conversas recebe os avisos de lá pelo mesmo registro.
 */

const TEXTO = {
  titulo: "Receba um lembrete na hora de bater o ponto",
  descricao: "O celular avisa na entrada, no almoço e na saída.",
  ativados: "Lembretes ativados neste aparelho.",
  desativados: "Lembretes desativados.",
  negado: noApp()
    ? "As notificações do aplicativo estão bloqueadas. Libere nos ajustes do celular para receber os lembretes."
    : "O navegador bloqueou as notificações. Libere nas configurações do navegador para receber os lembretes.",
  iphone:
    "No iPhone, os lembretes funcionam com a Plataforma na Tela de Início. Toque em Compartilhar, depois em Adicionar à Tela de Início, e abra por lá.",
  semSuporte: noApp() ? "Atualize o aplicativo para receber lembretes." : "Este navegador não recebe lembretes.",
  erroAtivar: "Não foi possível ativar os lembretes. Tente novamente.",
  erroDesativar: "Não foi possível desativar os lembretes. Tente novamente.",
} as const;

/** "Agora não" vale para este aparelho (navegador), não para a pessoa: fica no localStorage. */
const CHAVE_AGORA_NAO = "manto.ponto.lembretes.agora_nao";
/** Avisa a outra instância da mesma tela (oferta no cartão, estado abaixo) que a dispensa mudou. */
const EVENTO_AGORA_NAO = "manto:ponto-lembretes-agora-nao";

function lerDispensa(): boolean {
  try {
    return window.localStorage.getItem(CHAVE_AGORA_NAO) === "1";
  } catch {
    // Navegação privada pode negar o localStorage: a oferta volta a aparecer, sem quebrar a tela.
    return false;
  }
}

function gravarDispensa(): void {
  try {
    window.localStorage.setItem(CHAVE_AGORA_NAO, "1");
  } catch {
    // Sem localStorage a dispensa dura só até recarregar; nada a fazer.
  }
  window.dispatchEvent(new Event(EVENTO_AGORA_NAO));
}

function assinarDispensa(aoMudar: () => void): () => void {
  window.addEventListener(EVENTO_AGORA_NAO, aoMudar);
  window.addEventListener("storage", aoMudar);
  return () => {
    window.removeEventListener(EVENTO_AGORA_NAO, aoMudar);
    window.removeEventListener("storage", aoMudar);
  };
}

function chaveDoEstado(chavePublica: string | null) {
  return ["push", "estado", chavePublica] as const;
}

/**
 * O estado deste aparelho, numa query: as duas instâncias de "Meu ponto" dividem a mesma leitura
 * (a leitura de "ativo" registra o aparelho de novo no servidor; uma vez basta).
 */
function useEstadoDoAparelho(habilitado: boolean) {
  const chave = useChaveDosAvisos(habilitado);
  const chavePublica = chave.data?.chave_publica ?? null;
  const estado = useQuery<EstadoDosAvisos>({
    queryKey: chaveDoEstado(chavePublica),
    queryFn: () => estadoDosAvisos(chavePublica),
    enabled: habilitado && chave.isSuccess,
    staleTime: 60_000,
    retry: false,
  });
  // Chave que falha (backend antigo, sem acesso) ou leitura que falha: os lembretes são extra, a
  // tela segue sem eles em vez de mostrar erro de algo que a pessoa não pediu.
  return { chavePublica, estado: estado.data ?? null };
}

interface Props {
  ponto: MeuPonto;
  modo: "oferta" | "estado";
  /**
   * Só no modo `oferta`: mostra "Lembretes ativados neste aparelho." no cartão depois do toque.
   * Em "Meu ponto" a linha de estado logo abaixo já diz o mesmo, e a frase sairia duas vezes.
   */
  confirmarAtivacao?: boolean;
}

export function LembretesDoPonto({ ponto, modo, confirmarAtivacao = true }: Props) {
  const reduceMotion = useReducedMotion();
  const queryClient = useQueryClient();
  const preferencia = useLembretesDoPonto();
  const dispensado = useSyncExternalStore(assinarDispensa, lerDispensa, () => false);
  const [ocupado, setOcupado] = useState<"ativar" | "desativar" | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [aviso, setAviso] = useState<"ativados" | "desativados" | null>(null);

  // Sem `lembretes` no payload (backend anterior à 376) ou antes do aviso da localização: nada.
  const habilitado = ponto.lembretes !== undefined && ponto.ciencia_em !== null;
  const { chavePublica, estado } = useEstadoDoAparelho(habilitado);
  const ligado = ponto.lembretes?.ligado ?? false;

  // O retorno de "ativados" no cartão é passageiro: o cartão também está no Início, e o estado
  // permanente fica em "Meu ponto".
  useEffect(() => {
    if (modo !== "oferta" || aviso !== "ativados") return;
    const relogio = window.setTimeout(() => setAviso(null), 6000);
    return () => window.clearTimeout(relogio);
  }, [modo, aviso]);

  if (!habilitado || estado === null || estado === "desligado") return null;

  const podeAtivar = estado === "inativo" || (estado === "ativo" && !ligado);

  const ativar = async () => {
    // No aplicativo o aviso é do aparelho e não usa a chave do navegador (feature 386).
    if ((!chavePublica && !avisosNoApp()) || ocupado) return;
    setErro(null);
    setAviso(null);
    setOcupado("ativar");
    try {
      if (estado !== "ativo") {
        // `ativarAvisos` pede a permissão logo de saída, ainda no gesto do toque: o iPhone recusa
        // o pedido feito depois de outra espera. Por isso nada é aguardado antes dele.
        await ativarAvisos(chavePublica);
        queryClient.setQueryData<EstadoDosAvisos>(chaveDoEstado(chavePublica), "ativo");
      }
      await preferencia.mutateAsync(true);
      setAviso("ativados");
    } catch (falha) {
      if (falha instanceof AvisosNegados) {
        // Recusou ou fechou o pedido: relê o estado. No cartão, bloqueado vira instrução perto do
        // botão (a oferta some); em "Meu ponto" a linha do estado já diz o mesmo.
        const novo = await estadoDosAvisos(chavePublica).catch(() => null);
        if (novo) queryClient.setQueryData<EstadoDosAvisos>(chaveDoEstado(chavePublica), novo);
        if (novo === "negado" && modo === "oferta") setErro(TEXTO.negado);
      } else {
        setErro(TEXTO.erroAtivar);
      }
    } finally {
      setOcupado(null);
    }
  };

  const desativar = async () => {
    if (ocupado) return;
    setErro(null);
    setAviso(null);
    setOcupado("desativar");
    try {
      await preferencia.mutateAsync(false);
      // Quem desativou não recebe a oferta de novo no cartão; o caminho para religar fica aqui.
      gravarDispensa();
      setAviso("desativados");
    } catch {
      setErro(TEXTO.erroDesativar);
    } finally {
      setOcupado(null);
    }
  };

  const animacao = {
    initial: reduceMotion ? false : { opacity: 0, y: 6 },
    animate: { opacity: 1, y: 0 },
    exit: { opacity: 0 },
    transition: { duration: 0.2 },
  } as const;

  const linhaDeErro = erro && (
    <motion.p key="erro" {...animacao} className="px-1 text-sm text-red" role="alert">
      {erro}
    </motion.p>
  );

  if (modo === "oferta") {
    const ofertaVisivel = podeAtivar && !dispensado;
    return (
      <AnimatePresence initial={false}>
        {ofertaVisivel && (
          <motion.div
            key="oferta"
            {...animacao}
            className="space-y-3 rounded-lg border border-line bg-surface-2 p-4"
            role="region"
            aria-label="Lembretes do ponto"
          >
            <div className="flex items-start gap-3">
              <Bell className="mt-0.5 h-5 w-5 shrink-0 text-accent" aria-hidden />
              <div className="min-w-0 space-y-1 text-sm text-ink">
                <p className="font-semibold">{TEXTO.titulo}</p>
                <p>{TEXTO.descricao}</p>
              </div>
            </div>
            {erro && (
              <p className="text-sm text-red" role="alert">
                {erro}
              </p>
            )}
            <div className="flex flex-col gap-2 sm:flex-row">
              <Button
                size="lg"
                className="w-full sm:w-auto"
                loading={ocupado === "ativar"}
                onClick={() => void ativar()}
              >
                Ativar lembretes
              </Button>
              <Button
                size="lg"
                variant="ghost"
                className="w-full sm:w-auto"
                disabled={ocupado !== null}
                onClick={gravarDispensa}
              >
                Agora não
              </Button>
            </div>
          </motion.div>
        )}
        {!ofertaVisivel && confirmarAtivacao && aviso === "ativados" && (
          <motion.p
            key="ativados"
            {...animacao}
            className="flex items-center gap-2 rounded-md bg-green-soft px-3 py-2 text-sm font-medium text-green"
            role="status"
          >
            <CheckCircle2 className="h-4 w-4 shrink-0" aria-hidden />
            {TEXTO.ativados}
          </motion.p>
        )}
        {/* A oferta some quando o navegador bloqueia: a instrução fica onde a pessoa tocou. */}
        {!ofertaVisivel && linhaDeErro}
      </AnimatePresence>
    );
  }

  // Modo `estado` ("Meu ponto"): linhas discretas, sem cartão.
  const informativo: Partial<Record<EstadoDosAvisos, string>> = {
    negado: TEXTO.negado,
    iphone_fora_da_tela_de_inicio: TEXTO.iphone,
    sem_suporte: TEXTO.semSuporte,
  };
  const textoInformativo = informativo[estado];
  const ativadoAqui = estado === "ativo" && ligado;
  // Antes do "Agora não", quem oferece é o cartão; repetir aqui seria a mesma oferta duas vezes.
  const ativarDiscreto = podeAtivar && dispensado;

  if (!textoInformativo && !ativadoAqui && !ativarDiscreto) return null;

  return (
    <div className="space-y-1" aria-label="Lembretes do ponto" role="region">
      {textoInformativo && (
        <p className="flex items-start gap-2 px-1 text-sm text-muted">
          <BellOff className="mt-0.5 h-4 w-4 shrink-0" aria-hidden />
          <span className="min-w-0">{textoInformativo}</span>
        </p>
      )}
      {ativadoAqui && (
        <div className="flex flex-wrap items-center justify-between gap-x-2">
          <p className="flex min-w-0 items-center gap-2 px-1 text-sm text-muted" role="status">
            <BellRing className="h-4 w-4 shrink-0 text-accent" aria-hidden />
            {TEXTO.ativados}
          </p>
          <Button
            variant="ghost"
            size="sm"
            className="h-11"
            loading={ocupado === "desativar"}
            onClick={() => void desativar()}
          >
            Desativar lembretes
          </Button>
        </div>
      )}
      {ativarDiscreto && (
        <div className="flex flex-wrap items-center justify-between gap-x-2">
          {aviso === "desativados" && (
            <p className="min-w-0 px-1 text-sm text-muted" role="status">
              {TEXTO.desativados}
            </p>
          )}
          <Button
            variant="ghost"
            size="sm"
            className="h-11"
            loading={ocupado === "ativar"}
            onClick={() => void ativar()}
          >
            <Bell className="h-4 w-4" aria-hidden />
            Ativar lembretes
          </Button>
        </div>
      )}
      <AnimatePresence initial={false}>{linhaDeErro}</AnimatePresence>
    </div>
  );
}
