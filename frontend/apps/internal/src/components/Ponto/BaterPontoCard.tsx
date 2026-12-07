import { useState } from "react";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { CalendarClock, CheckCircle2 } from "lucide-react";
import { Button } from "@manto/ui";
import { ErroDePosicao, lerPosicao, type FalhaDaPosicao } from "../../lib/geolocalizacao";
import {
  codigoDoErro,
  erroDoCampo,
  foraDoHorarioDoErro,
  mensagemDoErro,
  useBater,
  useDarCiencia,
  type CorpoDaBatida,
  type EventoDoDia,
  type ForaDoHorario,
  type MeuPonto,
  type SituacaoDeHoje,
  type TipoDeBatida,
} from "../../lib/ponto";
import { AvisoDeLocalizacao } from "./AvisoDeLocalizacao";
import { ROTULO_DA_BATIDA, VERBO_DA_BATIDA } from "./formatos";
import { JustificarBatidaModal } from "./JustificarBatidaModal";
import { LembretesDoPonto } from "./LembretesDoPonto";
import { PedirAjusteModal, type PedidoInicial } from "./PedirAjusteModal";
import { RecusaDaBatida } from "./RecusaDaBatida";

interface Batida {
  tipo: TipoDeBatida;
  evento?: EventoDoDia;
}

/** A batida que voltou pedindo o motivo, guardada com o corpo (e a posição) do primeiro envio. */
interface BatidaAJustificar {
  corpo: CorpoDaBatida;
  fora: ForaDoHorario;
}

type Fase = "parado" | "lendo" | "enviando";

function ultimaHora(ponto: MeuPonto, tipo: TipoDeBatida): string | null {
  return ponto.hoje.marcacoes.find((m) => m.tipo === tipo)?.hora ?? null;
}

function textoDaSituacao(ponto: MeuPonto): string {
  const { hoje } = ponto;
  // Dia que não é de toda semana: a entrada fica disponível, mas ninguém está devendo batida.
  const entradaPrevista = hoje.previsto?.eventual
    ? "Hoje não é dia fixo da sua jornada. Bata o ponto só se for trabalhar."
    : `Entrada prevista para as ${hoje.previsto?.entrada ?? ""}.`;
  const textos: Record<SituacaoDeHoje, string> = {
    sem_jornada_hoje: "Hoje não é dia da sua jornada.",
    falta_entrada: hoje.previsto ? entradaPrevista : "Você ainda não bateu a entrada.",
    em_expediente: `Em expediente desde as ${ultimaHora(ponto, "almoco_volta") ?? ultimaHora(ponto, "entrada") ?? ""}.`,
    em_almoco: `Em almoço desde as ${ultimaHora(ponto, "almoco_saida") ?? ""}.`,
    fechado: `Dia fechado. Saída às ${ultimaHora(ponto, "saida") ?? ""}.`,
    ferias: "Você está de férias hoje.",
    ausencia: "Você tem ausência aceita para hoje.",
    sem_expediente: "Hoje não há expediente.",
  };
  return textos[hoje.situacao];
}

function rotuloDoBotao(batida: Batida, fase: Fase, ativo: boolean): string {
  if (ativo && fase === "lendo") return "Lendo sua localização…";
  if (ativo && fase === "enviando") return "Registrando…";
  return batida.evento ? `${VERBO_DA_BATIDA[batida.tipo]} no evento` : VERBO_DA_BATIDA[batida.tipo];
}

/**
 * O cartão de bater o ponto: um toque por batida, com a posição lida dentro do toque (FR-010).
 * Enquanto lê e envia, o botão diz o que está fazendo e não aceita segundo toque. Sem posição, o
 * pedido segue mesmo assim: é o servidor que recusa e guarda a tentativa para o RH.
 */
export function BaterPontoCard({
  ponto,
  estadoDosLembretesNaTela = false,
}: {
  ponto: MeuPonto;
  /** "Meu ponto" mostra o estado dos lembretes logo abaixo do cartão; o Início não. */
  estadoDosLembretesNaTela?: boolean;
}) {
  const reduceMotion = useReducedMotion();
  const bater = useBater();
  const ciencia = useDarCiencia();
  const [fase, setFase] = useState<Fase>("parado");
  const [ultima, setUltima] = useState<Batida | null>(null);
  const [falha, setFalha] = useState<FalhaDaPosicao | null>(null);
  const [registrada, setRegistrada] = useState<string | null>(null);
  const [pedido, setPedido] = useState<PedidoInicial | null>(null);
  const [justificando, setJustificando] = useState<BatidaAJustificar | null>(null);

  const enviar = (corpo: CorpoDaBatida) => {
    setFase("enviando");
    bater.mutate(corpo, {
      onSuccess: (resposta) => {
        setJustificando(null);
        setRegistrada(`${ROTULO_DA_BATIDA[resposta.marcacao.tipo]} registrada às ${resposta.marcacao.hora}.`);
      },
      onError: (erro) => {
        // Fora do horário sem motivo: não é recusa, é pergunta. A batida fica guardada com a posição
        // já lida e o pedido do motivo abre (ou continua aberto, com os extras novos).
        const fora = foraDoHorarioDoErro(erro);
        if (fora) {
          const { justificativa: _descartada, ...semMotivo } = corpo;
          setJustificando({ corpo: semMotivo, fora });
          return;
        }
        // Erro do reenvio sem código de recusa (motivo inválido, rede, servidor): o pedido segue
        // aberto com o que a pessoa escreveu. Recusa com código (fora do local, ordem…) fecha o
        // pedido e aparece no cartão, como qualquer outra recusa.
        if (codigoDoErro(erro) !== null && erroDoCampo(erro, "justificativa") === undefined) {
          setJustificando(null);
        }
      },
      onSettled: () => setFase("parado"),
    });
  };

  const executar = async (batida: Batida) => {
    if (fase !== "parado") return;
    setUltima(batida);
    setRegistrada(null);
    setFalha(null);
    setJustificando(null);
    bater.reset();
    setFase("lendo");
    let posicao = null;
    try {
      posicao = await lerPosicao();
    } catch (erro) {
      setFalha(erro instanceof ErroDePosicao ? erro.falha : "indisponivel");
    }
    enviar({
      tipo: batida.tipo,
      lat: posicao?.lat ?? null,
      lng: posicao?.lng ?? null,
      precisao_m: posicao?.precisao_m ?? null,
      ...(batida.evento ? { event_id: batida.evento.id } : {}),
    });
  };

  /** Reenvia a MESMA batida, agora com o motivo: a posição não é lida de novo. */
  const confirmarMotivo = (justificativa: string) => {
    if (!justificando || fase !== "parado") return;
    enviar({ ...justificando.corpo, justificativa });
  };

  /** Cancelar não registra nada: some o pedido e o 409 que o abriu. */
  const cancelarMotivo = () => {
    setJustificando(null);
    bater.reset();
  };

  const pedirAjuste = () =>
    setPedido({
      dia: ultima?.evento?.dia ?? ponto.hoje.dia,
      tipo: ultima?.tipo,
      ...(ultima?.evento ? { evento: { id: ultima.evento.id, titulo: ultima.evento.titulo } } : {}),
    });

  const { hoje } = ponto;
  const eventos = (hoje.eventos ?? []).filter((e) => e.batidas.length > 0 || !e.local_conferivel);
  const naSede: Batida[] = ponto.sede_definida ? hoje.proximas.map((tipo) => ({ tipo })) : [];
  const ocupado = fase !== "parado";
  const ativo = (b: Batida) => ocupado && ultima?.tipo === b.tipo && ultima?.evento?.id === b.evento?.id;

  return (
    <section className="space-y-4 rounded-xl border border-line bg-panel p-4" aria-label="Bater o ponto">
      <div className="space-y-1">
        <p className="text-lg font-semibold text-ink">{textoDaSituacao(ponto)}</p>
        {hoje.previsto && hoje.situacao !== "fechado" && (
          <p className="text-sm text-muted">
            Jornada de hoje: {hoje.previsto.entrada} às {hoje.previsto.saida}
          </p>
        )}
      </div>

      {!ponto.sede_definida && hoje.proximas.length > 0 && (
        <p className="rounded-md bg-gold-soft px-3 py-2 text-sm text-gold-ink">
          O RH ainda não definiu o local de trabalho. O ponto na sede abre assim que ele for definido.
        </p>
      )}

      {/* O aviso só aparece quando há o que bater: com o dia fechado ele seria ruído. */}
      {ponto.ciencia_em === null && naSede.length + eventos.length > 0 ? (
        <AvisoDeLocalizacao
          salvando={ciencia.isPending}
          erro={mensagemDoErro(ciencia.error, "Não foi possível registrar. Tente novamente.")}
          onCiente={() => ciencia.mutate()}
        />
      ) : (
        <>
          {naSede.length > 0 && (
            <div className="flex flex-col gap-2">
              {naSede.map((batida, indice) => (
                <Button
                  key={batida.tipo}
                  size="lg"
                  variant={indice === 0 ? "default" : "outline"}
                  className="h-14 w-full text-base"
                  disabled={ocupado}
                  loading={ativo(batida)}
                  onClick={() => void executar(batida)}
                >
                  {rotuloDoBotao(batida, fase, ativo(batida))}
                </Button>
              ))}
            </div>
          )}

          {eventos.map((evento) => (
            <div key={evento.id} className="space-y-2 rounded-lg border border-line bg-surface-2 p-3">
              <div className="flex items-start gap-2">
                <CalendarClock className="mt-0.5 h-5 w-5 shrink-0 text-accent" aria-hidden />
                <div className="min-w-0">
                  <p className="line-clamp-2 text-sm font-semibold text-ink">{evento.titulo}</p>
                  <p className="text-sm text-muted">
                    Evento das {evento.inicio} às {evento.fim}
                  </p>
                  {evento.endereco && <p className="line-clamp-2 text-xs text-muted">{evento.endereco}</p>}
                </div>
              </div>
              {!evento.local_conferivel && (
                <p className="text-sm text-gold-ink">
                  O mapa não localizou o endereço deste evento. Peça o ajuste da batida ao RH.
                </p>
              )}
              {evento.batidas.map((tipo) => {
                const batida = { tipo, evento };
                return (
                  <Button
                    key={tipo}
                    size="lg"
                    className="h-14 w-full text-base"
                    disabled={ocupado}
                    loading={ativo(batida)}
                    onClick={() => void executar(batida)}
                  >
                    {rotuloDoBotao(batida, fase, ativo(batida))}
                  </Button>
                );
              })}
              {!evento.local_conferivel && evento.batidas.length === 0 && (
                <Button
                  variant="outline"
                  className="w-full"
                  onClick={() => setPedido({ dia: evento.dia, tipo: "saida", evento: { id: evento.id, titulo: evento.titulo } })}
                >
                  Pedir ajuste
                </Button>
              )}
            </div>
          ))}
        </>
      )}

      <AnimatePresence initial={false}>
        {registrada && (
          <motion.p
            key="registrada"
            initial={reduceMotion ? false : { opacity: 0, y: 6 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
            className="flex items-center gap-2 rounded-md bg-green-soft px-3 py-2 text-sm font-medium text-green"
            role="status"
          >
            <CheckCircle2 className="h-4 w-4 shrink-0" aria-hidden />
            {registrada}
          </motion.p>
        )}
        {/* O pedido do motivo não é recusa: com ele aberto (ou com o 409 que o abre), o cartão
            não mostra erro. */}
        {bater.isError &&
          !ocupado &&
          ultima &&
          !justificando &&
          codigoDoErro(bater.error) !== "justificativa_obrigatoria" && (
          <motion.div
            key="recusa"
            initial={reduceMotion ? false : { opacity: 0, y: 6 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
          >
            <RecusaDaBatida
              erro={bater.error}
              falha={falha}
              tentando={ocupado}
              onTentar={() => void executar(ultima)}
              onPedirAjuste={pedirAjuste}
            />
          </motion.div>
        )}
      </AnimatePresence>

      {/* A oferta dos lembretes mora no cartão porque o cartão aparece no Início e em "Meu ponto",
          e é nele que a pessoa toca em "Entendi" na primeira vez. Fica por último: não empurra o
          botão de bater para baixo. */}
      <LembretesDoPonto
        ponto={ponto}
        modo="oferta"
        confirmarAtivacao={!estadoDosLembretesNaTela}
      />

      <JustificarBatidaModal
        open={justificando !== null}
        tipo={justificando?.corpo.tipo ?? ultima?.tipo ?? "entrada"}
        fora={justificando?.fora ?? null}
        enviando={justificando !== null && fase === "enviando"}
        erro={justificando ? bater.error : null}
        onConfirmar={confirmarMotivo}
        onCancelar={cancelarMotivo}
      />

      <PedirAjusteModal open={pedido !== null} onClose={() => setPedido(null)} inicial={pedido ?? undefined} />
    </section>
  );
}
