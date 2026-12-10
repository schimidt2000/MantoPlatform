import { Link } from "react-router-dom";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { AlertTriangle } from "lucide-react";
import { formatBRL } from "@manto/money";
import { Button, formatShortDate } from "@manto/ui";
import { useConferirAlteracao, type AlteracaoDeCache } from "../../lib/financeiro";

interface AlteracoesDepoisDoBancoProps {
  alteracoes: AlteracaoDeCache[];
  /** Só o Superadmin confere (decisão do dono, 01/12/2026); o Financeiro vê a lista. */
  podeConferir: boolean;
}

/** "30/11/2026 21:40" a partir do ISO do servidor (hora de parede de São Paulo, sem fuso). */
function quando(iso: string | null): string {
  if (!iso) return "";
  const [dia, hora] = iso.split("T");
  return `${formatShortDate(dia)} ${hora?.slice(0, 5) ?? ""}`.trim();
}

/**
 * Feature 368: cachê alterado, pessoa trocada ou vaga excluída depois de o pagamento ir ao banco
 * (ou de ser pago). Fica no alto da Planilha, em qualquer mês, até um Superadmin clicar
 * "Conferido" — inclusive a vaga que não existe mais e por isso não tem item na lista de baixo.
 * Nasceu do domingo das princesas: o Financeiro procurou por horas os valores que tinham ido ao
 * banco.
 */
export function AlteracoesDepoisDoBanco({ alteracoes, podeConferir }: AlteracoesDepoisDoBancoProps) {
  const conferir = useConferirAlteracao();
  const reduzir = useReducedMotion();
  if (alteracoes.length === 0) return null;

  return (
    <section
      className="rounded-md border border-gold/40 bg-gold-soft px-3 py-3 sm:px-4"
      aria-labelledby="alteracoes-depois-do-banco"
    >
      <h2
        id="alteracoes-depois-do-banco"
        className="flex items-center gap-2 text-sm font-semibold text-ink"
      >
        <AlertTriangle className="h-4 w-4 text-gold-ink" aria-hidden />
        Alterações depois do banco
        <span className="font-normal text-muted">
          · {alteracoes.length} {alteracoes.length === 1 ? "pendente" : "pendentes"}
        </span>
      </h2>
      <ul className="mt-2 space-y-2">
        <AnimatePresence initial={false}>
          {alteracoes.map((a) => (
            <motion.li
              key={a.id}
              layout={!reduzir}
              initial={reduzir ? false : { opacity: 0, y: -4 }}
              animate={{ opacity: 1, y: 0 }}
              exit={reduzir ? { opacity: 0 } : { opacity: 0, height: 0 }}
              className="flex flex-col gap-2 rounded-md border border-line bg-panel px-3 py-2 text-sm sm:flex-row sm:items-center"
            >
              <div className="min-w-0 flex-1">
                <p className="font-medium text-ink">
                  {a.tipo_label}: {a.resumo}
                </p>
                {/* Feature 383: o cachê ficou abaixo do que já saiu — o Superadmin decide e confere. */}
                {(a.pago_a_mais ?? 0) > 0 && (
                  <p className="mt-0.5 w-fit rounded-md bg-red-soft px-1.5 py-0.5 text-xs font-semibold text-red">
                    Pago a mais: R$ {formatBRL(a.pago_a_mais ?? 0)}
                  </p>
                )}
                <p className="mt-0.5 text-xs text-muted">
                  {a.personagem}
                  {a.talento_antes_nome && a.tipo === "valor_alterado" ? ` · ${a.talento_antes_nome}` : ""} ·{" "}
                  {a.event_id ? (
                    <Link to={`/events/${a.event_id}`} className="underline hover:text-ink">
                      {a.evento_titulo ?? "Evento"}
                    </Link>
                  ) : (
                    (a.evento_titulo ?? "Evento excluído")
                  )}
                  {a.evento_data ? ` (${formatShortDate(a.evento_data)})` : ""}
                </p>
                <p className="mt-0.5 text-xs text-muted">
                  Estava {a.situacao_label.toLowerCase()} · alterado por {a.autor_nome} em{" "}
                  {quando(a.criado_em)}
                </p>
              </div>
              {podeConferir && (
                <Button
                  size="sm"
                  variant="outline"
                  className="h-11 shrink-0 sm:h-9"
                  loading={conferir.isPending && conferir.variables === a.id}
                  onClick={() => conferir.mutate(a.id)}
                >
                  Conferido
                </Button>
              )}
            </motion.li>
          ))}
        </AnimatePresence>
      </ul>
      {conferir.isError && (
        <p className="mt-2 text-sm text-red" role="alert">
          Não foi possível conferir a alteração. Tente novamente.
        </p>
      )}
    </section>
  );
}
