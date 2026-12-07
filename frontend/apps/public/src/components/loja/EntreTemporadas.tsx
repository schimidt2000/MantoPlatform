import { useEffect } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { ENTRE_TEMPORADAS, INSTAGRAM_LOJA, TITULO_LOJA, whatsappLink } from "../../lib/lojaTema";
import { BOTAO_PRINCIPAL, BOTAO_SECUNDARIO, Ornamento, TituloSecao } from "./LojaLayout";
import noelHero from "../../assets/noel-hero.webp";

/**
 * A loja entre uma edição e outra (372).
 *
 * Aparece em dois lugares: na raiz de `alo.*` quando não há campanha publicada, e no link de uma
 * campanha que já fechou (410). Antes, a raiz seguia vendendo a chamada do Papai Noel com "a
 * agenda abre em breve" e o link da campanha dizia só "reservas fechadas" — quem chegava por um
 * story antigo não descobria que a edição acabou nem onde a próxima seria anunciada.
 *
 * Não promete nada que ainda não existe: tema e data aparecem como "Em breve" e o caminho é o
 * Instagram. A edição passada entra como histórico, descrita pela oferta (ver `lojaTema.ts`).
 *
 * Mobile-first (Princípio X): coluna única, alvos ≥ 44px, texto informativo ≥ 12px.
 */

interface EntreTemporadasProps {
  /** Linha no topo para quem abriu o link de uma campanha fechada. */
  aviso?: string;
}

/** As fotos das edições, na ordem de `ENTRE_TEMPORADAS.edicoes`. */
const FOTOS_DAS_EDICOES = [noelHero];

export function EntreTemporadas({ aviso }: EntreTemporadasProps) {
  const reduceMotion = useReducedMotion();
  const t = ENTRE_TEMPORADAS;

  // O `LojaLayout` põe o título da estação ("Uma chamada com o Papai Noel"); aqui ele mentiria.
  useEffect(() => {
    document.title = t.titulo;
    return () => {
      document.title = TITULO_LOJA;
    };
  }, [t.titulo]);

  const entrada = (ordem: number) =>
    reduceMotion
      ? {}
      : {
          initial: { opacity: 0, y: 14 },
          animate: { opacity: 1, y: 0 },
          transition: { duration: 0.5, delay: 0.08 * ordem, ease: [0.22, 1, 0.36, 1] as const },
        };

  return (
    <div className="mx-auto max-w-lg px-4 pt-8">
      {aviso && (
        <p
          role="status"
          className="mb-6 rounded-xl border border-alo-line bg-alo-surface px-4 py-3 text-center text-[14px] text-alo-ink"
        >
          {aviso}
        </p>
      )}

      {/* ── Hero ─────────────────────────────────────────────────────────── */}
      <motion.header className="text-center" {...entrada(0)}>
        <p className="text-[12px] uppercase tracking-[0.3em] text-alo-muted">{t.sobretitulo}</p>
        <Ornamento className="mt-3" />

        {/* O telefone tocando: dois anéis que se abrem em volta do aparelho. Enfeite — some para
            leitor de tela e fica parado com "reduzir movimento". */}
        <div aria-hidden="true" className="relative mx-auto mt-7 h-20 w-20">
          <span className="absolute inset-0 rounded-full border border-alo-gold/50 motion-safe:animate-ping [animation-duration:2.4s]" />
          <span className="absolute inset-2 rounded-full border border-alo-gold/40 motion-safe:animate-ping [animation-delay:0.6s] [animation-duration:2.4s]" />
          <span className="absolute inset-0 flex items-center justify-center rounded-full border border-alo-gold/70 bg-alo-surface shadow-[0_8px_24px_rgba(0,0,0,0.35)]">
            <svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth={1.5}
              className="h-8 w-8 text-alo-gold"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M2.25 6.75c0 8.284 6.716 15 15 15h2.25a2.25 2.25 0 0 0 2.25-2.25v-1.372c0-.516-.351-.966-.852-1.091l-4.423-1.106c-.44-.11-.902.055-1.173.417l-.97 1.293c-.282.376-.769.542-1.21.38a12.035 12.035 0 0 1-7.143-7.143c-.162-.441.004-.928.38-1.21l1.293-.97c.363-.271.527-.734.417-1.173L6.963 3.102a1.125 1.125 0 0 0-1.091-.852H4.5A2.25 2.25 0 0 0 2.25 4.5v2.25Z"
              />
            </svg>
          </span>
        </div>

        <h1 className="mt-5 font-alo-display text-alo-ink">
          <span className="block bg-gradient-to-b from-[#f6e2ad] to-alo-gold-deep bg-clip-text text-[68px] italic leading-[1.05] text-transparent">
            {t.marca}
          </span>
          <span className="mt-1 block text-[26px] leading-tight">{t.chamada}</span>
        </h1>
        <p className="mt-4 text-[15px] leading-relaxed text-alo-ink">{t.texto}</p>
      </motion.header>

      {/* ── Próximo tema e próxima data ──────────────────────────────────── */}
      <motion.dl className="mt-8 grid grid-cols-2 gap-3" {...entrada(1)}>
        {t.proximos.map((item) => (
          <div
            key={item.rotulo}
            className="rounded-2xl border border-alo-line bg-alo-surface px-3 py-4 text-center"
          >
            <dt className="text-[12px] uppercase tracking-[0.15em] text-alo-muted">{item.rotulo}</dt>
            <dd className="mt-1 font-alo-display text-[22px] italic text-alo-gold">{item.valor}</dd>
          </div>
        ))}
      </motion.dl>

      {/* ── Instagram: onde a próxima edição é anunciada ─────────────────── */}
      <motion.section
        className="mt-4 rounded-2xl border border-alo-gold/50 bg-alo-surface-2 p-5 text-center"
        {...entrada(2)}
      >
        <p className="font-alo-display text-[20px] leading-snug text-alo-ink">{t.instagramTitulo}</p>
        <p className="mt-1 text-[14px] text-alo-muted">{t.instagramTexto}</p>
        <a
          href={INSTAGRAM_LOJA.url}
          target="_blank"
          rel="noopener noreferrer"
          className={`mt-4 ${BOTAO_PRINCIPAL}`}
        >
          {t.instagramBotao}
        </a>
        <p className="mt-2 text-[14px] font-semibold tracking-wide text-alo-gold">
          {INSTAGRAM_LOJA.arroba}
        </p>
      </motion.section>

      {/* ── O que é o Alô, para quem nunca viu ───────────────────────────── */}
      <motion.section className="mt-12" {...entrada(3)}>
        <TituloSecao>{t.comoTitulo}</TituloSecao>
        <ol className="mt-4 space-y-4">
          {t.como.map((passo, i) => (
            <li key={passo.titulo} className="flex gap-3">
              <span
                aria-hidden="true"
                className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-alo-gold/70 font-alo-display text-[15px] text-alo-gold"
              >
                {i + 1}
              </span>
              <div>
                <p className="font-semibold text-alo-ink">{passo.titulo}</p>
                <p className="text-[14px] text-alo-muted">{passo.texto}</p>
              </div>
            </li>
          ))}
        </ol>
      </motion.section>

      {/* ── Edições que já passaram ──────────────────────────────────────── */}
      <motion.section className="mt-12" {...entrada(4)}>
        <TituloSecao>{t.edicoesTitulo}</TituloSecao>
        <ul className="mt-4 space-y-4">
          {t.edicoes.map((edicao, i) => (
            <li
              key={edicao.titulo}
              className="overflow-hidden rounded-2xl border border-alo-line bg-alo-surface"
            >
              <div className="relative">
                <img
                  src={FOTOS_DAS_EDICOES[i]}
                  alt={edicao.fotoAlt}
                  width={960}
                  height={732}
                  loading="lazy"
                  className="block h-56 w-full object-cover object-[50%_30%]"
                />
                <div className="pointer-events-none absolute inset-x-0 bottom-0 h-20 bg-gradient-to-t from-alo-surface to-transparent" />
                <span className="absolute left-3 top-3 rounded-full border border-alo-gold/70 bg-alo-bg/85 px-3 py-1 text-[12px] font-semibold uppercase tracking-[0.12em] text-alo-gold">
                  {edicao.selo}
                </span>
              </div>
              <div className="p-4">
                <p className="text-[12px] uppercase tracking-[0.15em] text-alo-muted">
                  {edicao.quando}
                </p>
                <h3 className="mt-1 font-alo-display text-[22px] leading-tight text-alo-ink">
                  {edicao.titulo}
                </h3>
                <p className="mt-2 text-[14px] leading-relaxed text-alo-muted">{edicao.texto}</p>
              </div>
            </li>
          ))}
        </ul>
      </motion.section>

      <a
        href={whatsappLink()}
        target="_blank"
        rel="noopener noreferrer"
        className={`mt-8 ${BOTAO_SECUNDARIO}`}
      >
        {t.whatsappBotao}
      </a>
    </div>
  );
}
