import { useCallback, useEffect, useRef, useState } from "react";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import type { PanInfo } from "framer-motion";
import {
  buscarFoto,
  compartilharFotos,
  ehIphone,
  podeCompartilhar,
  salvarComoDownload,
  type FotoDaFesta,
} from "../../lib/nfc";
import { BOTAO_PRIMARIO, BOTAO_SECUNDARIO, BOTAO_VOLTAR, BOTAO_VOLTAR_DISCRETO, VIDRO } from "./estilo";

/**
 * Galeria das fotos da festa na página da luminária (feature 389).
 *
 * A cliente vê, escolhe e baixa tudo AQUI: a palavra "Drive" não aparece, e nenhum toque leva para
 * fora da página — pedido do dono, porque boa parte das famílias se perde no Google Drive. A grade e
 * a foto aberta vêm direto do Google; o arquivo original passa pelo servidor em fluxo (`buscarFoto`).
 *
 * ```
 *   grade ──toque──▶ foto aberta (anterior/próxima, Baixar foto)
 *     │
 *     └─ Escolher fotos ─▶ marcar (ou Marcar todas) ─▶ Baixar N fotos ─▶ confirmação ─▶ lote
 *                                                                          │
 *        iPhone: junta os arquivos ─▶ "Salvar N fotos no celular" (folha de compartilhar, de 20 em 20)
 *        Android/computador: cada foto vira um download, uma por vez
 * ```
 */

interface FotosDaFestaProps {
  fotos: FotoDaFesta[];
  aoVoltar: () => void;
}

/** O Safari segura cada arquivo em memória até a folha abrir; 20 fotos por vez é folga segura. */
const LOTE_DA_FOLHA = 20;
/** Respiro entre um download e outro: alguns Android descartam cliques colados. */
const RESPIRO_ENTRE_DOWNLOADS_MS = 400;
/** Arrasto mínimo (px) para trocar de foto deslizando o dedo. */
const ARRASTO_PARA_TROCAR = 60;

type FaseDoLote = "baixando" | "salvar" | "fim";

interface Lote {
  total: number;
  feitas: number;
  falhas: FotoDaFesta[];
  fase: FaseDoLote;
  /** iPhone: arquivos já baixados esperando o toque em "Salvar no celular". */
  pendentes: File[];
  /** Quantas a folha de compartilhar já recebeu (iPhone). */
  salvas: number;
  parado: boolean;
}

function plural(n: number, um: string, varios: string): string {
  return `${n} ${n === 1 ? um : varios}`;
}

function esperar(ms: number): Promise<void> {
  return new Promise((resolve) => window.setTimeout(resolve, ms));
}

function IconeVoltar() {
  return (
    <svg viewBox="0 0 24 24" className="h-4 w-4" fill="currentColor" aria-hidden="true">
      <path d="M14.7 5.3a1 1 0 0 1 0 1.4L9.4 12l5.3 5.3a1 1 0 0 1-1.4 1.4l-6-6a1 1 0 0 1 0-1.4l6-6a1 1 0 0 1 1.4 0Z" />
    </svg>
  );
}

function IconeAvancar() {
  return (
    <svg viewBox="0 0 24 24" className="h-5 w-5" fill="currentColor" aria-hidden="true">
      <path d="M9.3 5.3a1 1 0 0 1 1.4 0l6 6a1 1 0 0 1 0 1.4l-6 6a1 1 0 1 1-1.4-1.4l5.3-5.3-5.3-5.3a1 1 0 0 1 0-1.4Z" />
    </svg>
  );
}

function IconeBaixar() {
  return (
    <svg viewBox="0 0 24 24" className="h-5 w-5" fill="currentColor" aria-hidden="true">
      <path d="M12 3a1 1 0 0 1 1 1v9.6l3.3-3.3a1 1 0 1 1 1.4 1.4l-5 5a1 1 0 0 1-1.4 0l-5-5a1 1 0 1 1 1.4-1.4l3.3 3.3V4a1 1 0 0 1 1-1Zm-7 15a1 1 0 0 1 1 1v1h12v-1a1 1 0 1 1 2 0v2a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-2a1 1 0 0 1 1-1Z" />
    </svg>
  );
}

function IconeMarcado() {
  return (
    <svg viewBox="0 0 24 24" className="h-4 w-4" fill="currentColor" aria-hidden="true">
      <path d="M9.6 16.2 5.4 12a1 1 0 1 1 1.4-1.4l2.8 2.8 7.6-7.6a1 1 0 1 1 1.4 1.4l-8.3 8.3a1 1 0 0 1-1.4 0Z" />
    </svg>
  );
}

/** Miniatura que falha vira um espaço reservado da casa — nunca um quadrado quebrado (Princípio XII). */
function Miniatura({ foto }: { foto: FotoDaFesta }) {
  const [falhou, setFalhou] = useState(false);
  if (falhou) {
    return (
      <span className="flex h-full w-full items-center justify-center bg-lamp-cloud/10 px-1 text-xs text-on-color/50">
        Foto indisponível
      </span>
    );
  }
  return (
    <img
      src={foto.thumb_url}
      alt=""
      loading="lazy"
      decoding="async"
      referrerPolicy="no-referrer"
      onError={() => setFalhou(true)}
      className="h-full w-full object-cover"
    />
  );
}

export function FotosDaFesta({ fotos, aoVoltar }: FotosDaFestaProps) {
  const reducedMotion = useReducedMotion();
  const [aberta, setAberta] = useState<number | null>(null);
  const [direcao, setDirecao] = useState(0);
  const [escolhendo, setEscolhendo] = useState(false);
  const [marcadas, setMarcadas] = useState<Set<string>>(new Set());
  const [confirmando, setConfirmando] = useState<FotoDaFesta[] | null>(null);
  const [lote, setLote] = useState<Lote | null>(null);
  const [previewFalhou, setPreviewFalhou] = useState(false);
  const parar = useRef<AbortController | null>(null);
  const iphone = ehIphone();

  const sobreposto = aberta !== null || confirmando !== null || lote !== null;

  // Com a foto aberta ou o lote na tela, o fundo não rola por baixo do dedo.
  useEffect(() => {
    if (!sobreposto) return;
    const anterior = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.body.style.overflow = anterior;
    };
  }, [sobreposto]);

  const mostrar = useCallback(
    (indice: number, passo: number) => {
      setDirecao(passo);
      setPreviewFalhou(false);
      setAberta((indice + fotos.length) % fotos.length);
    },
    [fotos.length],
  );

  // Teclado (computador): setas trocam a foto, Esc fecha.
  useEffect(() => {
    if (aberta === null || lote) return;
    function tecla(e: KeyboardEvent) {
      if (aberta === null) return;
      if (e.key === "Escape") setAberta(null);
      if (e.key === "ArrowRight") mostrar(aberta + 1, 1);
      if (e.key === "ArrowLeft") mostrar(aberta - 1, -1);
    }
    window.addEventListener("keydown", tecla);
    return () => window.removeEventListener("keydown", tecla);
  }, [aberta, lote, mostrar]);

  function alternar(id: string) {
    setMarcadas((atual) => {
      const nova = new Set(atual);
      if (nova.has(id)) nova.delete(id);
      else nova.add(id);
      return nova;
    });
  }

  function sairDaEscolha() {
    setEscolhendo(false);
    setMarcadas(new Set());
  }

  async function baixar(lista: FotoDaFesta[]) {
    setConfirmando(null);
    const controle = new AbortController();
    parar.current = controle;
    const novo: Lote = {
      total: lista.length,
      feitas: 0,
      falhas: [],
      fase: "baixando",
      pendentes: [],
      salvas: 0,
      parado: false,
    };
    setLote(novo);

    const pendentes: File[] = [];
    const falhas: FotoDaFesta[] = [];
    let feitas = 0;
    for (const foto of lista) {
      if (controle.signal.aborted) break;
      try {
        const arquivo = await buscarFoto(foto, controle.signal);
        if (iphone) {
          pendentes.push(arquivo);
        } else {
          salvarComoDownload(arquivo);
          await esperar(RESPIRO_ENTRE_DOWNLOADS_MS);
        }
        feitas += 1;
      } catch {
        if (controle.signal.aborted) break;
        falhas.push(foto);
      }
      setLote((l) => (l ? { ...l, feitas, falhas: [...falhas] } : l));
    }

    const parado = controle.signal.aborted;
    parar.current = null;
    // iPhone sem folha de compartilhar com arquivos (iOS antigo): cai no download comum.
    if (iphone && pendentes.length > 0 && !podeCompartilhar(pendentes.slice(0, 1))) {
      pendentes.forEach(salvarComoDownload);
      pendentes.length = 0;
    }
    setLote({
      total: lista.length,
      feitas,
      falhas,
      fase: pendentes.length > 0 ? "salvar" : "fim",
      pendentes,
      salvas: 0,
      parado,
    });
    if (!iphone && falhas.length === 0 && !parado) sairDaEscolha();
  }

  async function salvarProximas() {
    if (!lote) return;
    const grupo = lote.pendentes.slice(0, LOTE_DA_FOLHA);
    const salvou = await compartilharFotos(grupo);
    if (!salvou) return; // fechou a folha sem salvar: o botão continua ali
    const resto = lote.pendentes.slice(LOTE_DA_FOLHA);
    setLote({
      ...lote,
      pendentes: resto,
      salvas: lote.salvas + grupo.length,
      fase: resto.length > 0 ? "salvar" : "fim",
    });
    if (resto.length === 0 && lote.falhas.length === 0) sairDaEscolha();
  }

  function fecharLote() {
    parar.current?.abort();
    setLote(null);
  }

  function pedirParaBaixar(lista: FotoDaFesta[]) {
    if (lista.length === 0) return;
    // Uma foto só não precisa de "tem certeza?": é o que a cliente acabou de tocar.
    if (lista.length === 1) void baixar(lista);
    else setConfirmando(lista);
  }

  const escolhidas = fotos.filter((f) => marcadas.has(f.id));
  const todasMarcadas = marcadas.size === fotos.length;
  const fotoAberta = aberta !== null ? fotos[aberta] : null;
  const transicao = { duration: reducedMotion ? 0 : 0.22, ease: "easeOut" as const };

  function aoSoltar(_: unknown, info: PanInfo) {
    if (aberta === null) return;
    if (info.offset.x < -ARRASTO_PARA_TROCAR) mostrar(aberta + 1, 1);
    else if (info.offset.x > ARRASTO_PARA_TROCAR) mostrar(aberta - 1, -1);
  }

  return (
    <>
      <button type="button" onClick={aoVoltar} className={`${BOTAO_VOLTAR} self-start`}>
        <IconeVoltar />
        Voltar ao menu
      </button>

      <div className="w-full space-y-1">
        <h1 className="font-display text-3xl leading-tight text-on-color">Fotos da festa</h1>
        <p className="text-sm leading-relaxed text-on-color/70">
          {escolhendo
            ? "Toque nas fotos que você quer guardar."
            : `${plural(fotos.length, "foto", "fotos")} com carinho da Manto. Toque numa foto para ver grande.`}
        </p>
      </div>

      <div className="flex w-full flex-wrap gap-2">
        {escolhendo ? (
          <>
            <button
              type="button"
              onClick={() => setMarcadas(todasMarcadas ? new Set() : new Set(fotos.map((f) => f.id)))}
              className={`${BOTAO_VOLTAR} flex-1 whitespace-nowrap !px-3`}
            >
              {todasMarcadas ? "Desmarcar todas" : "Marcar todas"}
            </button>
            <button
              type="button"
              onClick={sairDaEscolha}
              className={`${BOTAO_VOLTAR} flex-1 whitespace-nowrap !px-3`}
            >
              Cancelar
            </button>
          </>
        ) : (
          <button type="button" onClick={() => setEscolhendo(true)} className={BOTAO_SECUNDARIO}>
            <IconeBaixar />
            Escolher fotos para baixar
          </button>
        )}
      </div>

      <ul className="grid w-full grid-cols-3 gap-1.5" aria-label="Fotos da festa">
        {fotos.map((foto, indice) => {
          const marcada = marcadas.has(foto.id);
          return (
            <li key={foto.id} className="aspect-square">
              <button
                type="button"
                onClick={() => (escolhendo ? alternar(foto.id) : mostrar(indice, 0))}
                aria-pressed={escolhendo ? marcada : undefined}
                aria-label={escolhendo ? `Escolher foto ${indice + 1}` : `Ver foto ${indice + 1}`}
                className={`relative block h-full w-full overflow-hidden rounded-lg border bg-ink focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-gold ${
                  marcada ? "border-gold ring-2 ring-gold" : "border-lamp-cloud/20"
                }`}
              >
                <Miniatura foto={foto} />
                {escolhendo && (
                  <span
                    aria-hidden="true"
                    className={`absolute right-1.5 top-1.5 flex h-6 w-6 items-center justify-center rounded-full border-2 ${
                      marcada ? "border-gold bg-gold text-ink" : "border-on-color/80 bg-ink/40"
                    }`}
                  >
                    {marcada && <IconeMarcado />}
                  </span>
                )}
              </button>
            </li>
          );
        })}
      </ul>

      {escolhendo && escolhidas.length > 0 && (
        // Barra presa embaixo: com dezenas de fotos, o botão de baixar não pode sumir rolando. Só
        // aparece com uma foto marcada — desabilitada, ficava translúcida por cima da grade.
        <div className="sticky bottom-3 z-10 w-full">
          <button type="button" onClick={() => pedirParaBaixar(escolhidas)} className={BOTAO_PRIMARIO}>
            <IconeBaixar />
            Baixar {plural(escolhidas.length, "foto", "fotos")}
          </button>
        </div>
      )}

      <button type="button" onClick={aoVoltar} className={BOTAO_VOLTAR_DISCRETO}>
        <IconeVoltar />
        Voltar ao menu
      </button>

      {/* Foto aberta em tela cheia. */}
      <AnimatePresence>
        {fotoAberta && aberta !== null && (
          <motion.div
            key="foto-aberta"
            role="dialog"
            aria-modal="true"
            aria-label={`Foto ${aberta + 1} de ${fotos.length}`}
            className="fixed inset-0 z-40 flex flex-col bg-ink px-3 pb-[max(1rem,env(safe-area-inset-bottom))] pt-[max(0.75rem,env(safe-area-inset-top))]"
            initial={reducedMotion ? false : { opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={reducedMotion ? undefined : { opacity: 0 }}
            transition={transicao}
          >
            <div className="flex items-center justify-between gap-3">
              <p className="text-sm tabular-nums text-on-color/70">
                {aberta + 1} de {fotos.length}
              </p>
              <button type="button" onClick={() => setAberta(null)} className={BOTAO_VOLTAR}>
                Fechar
              </button>
            </div>

            <div className="relative flex flex-1 items-center justify-center overflow-hidden py-3">
              <AnimatePresence initial={false} custom={direcao} mode="popLayout">
                <motion.div
                  key={fotoAberta.id}
                  custom={direcao}
                  className="flex h-full w-full touch-pan-y items-center justify-center"
                  initial={reducedMotion ? false : { opacity: 0, x: direcao * 60 }}
                  animate={{ opacity: 1, x: 0 }}
                  exit={reducedMotion ? undefined : { opacity: 0, x: direcao * -60 }}
                  transition={transicao}
                  drag={fotos.length > 1 ? "x" : false}
                  dragConstraints={{ left: 0, right: 0 }}
                  dragElastic={0.5}
                  onDragEnd={aoSoltar}
                >
                  {previewFalhou ? (
                    <p className="max-w-xs text-sm leading-relaxed text-on-color/70">
                      Não conseguimos mostrar esta foto agora. Você ainda pode baixá-la no botão abaixo.
                    </p>
                  ) : (
                    // A miniatura já carregada fica de fundo enquanto a foto grande chega.
                    <img
                      src={fotoAberta.preview_url}
                      alt={`Foto ${aberta + 1} da festa`}
                      referrerPolicy="no-referrer"
                      draggable={false}
                      onError={() => setPreviewFalhou(true)}
                      style={{ backgroundImage: `url("${fotoAberta.thumb_url}")` }}
                      className="max-h-full max-w-full select-none rounded-lg bg-contain bg-center bg-no-repeat object-contain"
                    />
                  )}
                </motion.div>
              </AnimatePresence>
            </div>

            <div className="flex items-center gap-2">
              {fotos.length > 1 && (
                <button
                  type="button"
                  onClick={() => mostrar(aberta - 1, -1)}
                  aria-label="Foto anterior"
                  className={`${VIDRO} flex h-12 w-12 shrink-0 items-center justify-center rounded-full`}
                >
                  <span className="rotate-180">
                    <IconeAvancar />
                  </span>
                </button>
              )}
              <button type="button" onClick={() => pedirParaBaixar([fotoAberta])} className={BOTAO_PRIMARIO}>
                <IconeBaixar />
                Baixar foto
              </button>
              {fotos.length > 1 && (
                <button
                  type="button"
                  onClick={() => mostrar(aberta + 1, 1)}
                  aria-label="Próxima foto"
                  className={`${VIDRO} flex h-12 w-12 shrink-0 items-center justify-center rounded-full`}
                >
                  <IconeAvancar />
                </button>
              )}
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* "Tem certeza?" antes de baixar várias, e o andamento do lote. */}
      <AnimatePresence>
        {(confirmando || lote) && (
          <motion.div
            key="painel"
            className="fixed inset-0 z-50 flex items-end justify-center bg-ink/70 px-3 pb-[max(1rem,env(safe-area-inset-bottom))] sm:items-center"
            initial={reducedMotion ? false : { opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={reducedMotion ? undefined : { opacity: 0 }}
            transition={transicao}
          >
            <motion.div
              role="dialog"
              aria-modal="true"
              aria-labelledby="painel-titulo"
              className="w-full max-w-md space-y-4 rounded-2xl border border-lamp-cloud/20 bg-accent-dark p-5 text-center shadow-2xl"
              initial={reducedMotion ? false : { y: 24 }}
              animate={{ y: 0 }}
              transition={transicao}
            >
              {confirmando && !lote && (
                <>
                  <h2 id="painel-titulo" className="font-display text-2xl text-on-color">
                    Baixar {plural(confirmando.length, "foto", "fotos")}?
                  </h2>
                  <p className="text-sm leading-relaxed text-on-color/75">
                    Cada foto vai ser salva separada no seu celular.
                    {iphone
                      ? " Quando estiverem prontas, toque em “Salvar no celular” e depois em “Salvar imagens”."
                      : " Se o celular perguntar se pode baixar vários arquivos, toque em “Permitir”."}
                  </p>
                  <button type="button" onClick={() => void baixar(confirmando)} className={BOTAO_PRIMARIO}>
                    <IconeBaixar />
                    Baixar {plural(confirmando.length, "foto", "fotos")}
                  </button>
                  <button type="button" onClick={() => setConfirmando(null)} className={BOTAO_VOLTAR_DISCRETO}>
                    Cancelar
                  </button>
                </>
              )}

              {lote && lote.fase === "baixando" && (
                <>
                  <h2 id="painel-titulo" className="font-display text-2xl text-on-color">
                    {iphone ? "Preparando as fotos…" : "Baixando as fotos…"}
                  </h2>
                  <p aria-live="polite" className="text-sm tabular-nums text-on-color/75">
                    {Math.min(lote.feitas + lote.falhas.length + 1, lote.total)} de {lote.total}
                  </p>
                  <div className="h-2 w-full overflow-hidden rounded-full bg-lamp-cloud/15">
                    <motion.div
                      className="h-full rounded-full bg-gold"
                      // Sem largura inicial a div nasce com 100% e a barra "desce" até o valor real.
                      initial={{ width: 0 }}
                      animate={{ width: `${((lote.feitas + lote.falhas.length) / lote.total) * 100}%` }}
                      transition={transicao}
                    />
                  </div>
                  {lote.total > 1 && (
                    <button type="button" onClick={() => parar.current?.abort()} className={BOTAO_VOLTAR_DISCRETO}>
                      Parar
                    </button>
                  )}
                </>
              )}

              {lote && lote.fase === "salvar" && (
                <>
                  <h2 id="painel-titulo" className="font-display text-2xl text-on-color">
                    Fotos prontas!
                  </h2>
                  <p className="text-sm leading-relaxed text-on-color/75">
                    Toque no botão e escolha “Salvar imagens” para guardar na galeria do celular.
                  </p>
                  <button type="button" onClick={() => void salvarProximas()} className={BOTAO_PRIMARIO}>
                    <IconeBaixar />
                    {lote.pendentes.length > LOTE_DA_FOLHA
                      ? `Salvar fotos ${lote.salvas + 1} a ${lote.salvas + LOTE_DA_FOLHA} no celular`
                      : `Salvar ${plural(lote.pendentes.length, "foto", "fotos")} no celular`}
                  </button>
                  <button type="button" onClick={fecharLote} className={BOTAO_VOLTAR_DISCRETO}>
                    Fechar
                  </button>
                </>
              )}

              {lote && lote.fase === "fim" && (
                <>
                  <h2 id="painel-titulo" className="font-display text-2xl text-on-color">
                    {lote.feitas === 0
                      ? "Não conseguimos baixar"
                      : lote.parado
                        ? "Download parado"
                        : "Fotos no seu celular!"}
                  </h2>
                  <p aria-live="polite" className="text-sm leading-relaxed text-on-color/75">
                    {lote.feitas > 0 && `${plural(lote.feitas, "foto baixada", "fotos baixadas")}.`}
                    {lote.falhas.length > 0 &&
                      ` ${plural(lote.falhas.length, "foto não foi baixada", "fotos não foram baixadas")}. Confira a internet e tente novamente.`}
                  </p>
                  {lote.falhas.length > 0 && (
                    <button type="button" onClick={() => void baixar(lote.falhas)} className={BOTAO_PRIMARIO}>
                      Tentar novamente
                    </button>
                  )}
                  <button type="button" onClick={fecharLote} className={BOTAO_VOLTAR_DISCRETO}>
                    Fechar
                  </button>
                </>
              )}
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
