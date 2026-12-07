import { X } from "lucide-react";
import { cn } from "@manto/ui";
import { CORA_LIMITE_LOTE, MOTIVO_FORA_LABEL, type LoteCora } from "../../lib/coraCsv";
import { TYPE_LABELS, brl, formatDate } from "../../lib/pagamentos";

/** Quantos itens de fora a lista mostra antes de resumir em "e mais N". */
const MAX_DE_FORA_LISTADOS = 12;

export type ResultadoCora =
  | { tipo: "baixado"; lote: LoteCora; arquivo: string }
  | { tipo: "vazio"; lote: LoteCora; usouSelecao: boolean }
  | { tipo: "acima_do_limite"; lote: LoteCora };

interface ResumoLoteCoraProps {
  resultado: ResultadoCora;
  onFechar: () => void;
}

/**
 * O que foi para o CSV do Cora e o que ficou de fora (feature 378).
 *
 * Fica na tela até ser fechado: é a lista que o financeiro confere contra o Cora antes de enviar
 * o lote, e quem ficou sem chave Pix ainda precisa ser pago por fora.
 */
export function ResumoLoteCora({ resultado, onFechar }: ResumoLoteCoraProps) {
  const { lote } = resultado;
  const deFora = lote.deFora;
  const listados = deFora.slice(0, MAX_DE_FORA_LISTADOS);
  const restantes = deFora.length - listados.length;
  const pix = lote.linhas.length;
  const ok = resultado.tipo === "baixado";

  return (
    <div
      role="status"
      className={cn(
        "relative rounded-md border px-3 py-2.5 pr-12 text-sm",
        ok ? "border-line bg-surface-2 text-ink" : "border-red/40 bg-red-soft text-red",
      )}
    >
      <button
        type="button"
        onClick={onFechar}
        aria-label="Fechar resumo do Cora"
        title="Fechar"
        className="absolute right-0.5 top-0.5 flex h-11 w-11 items-center sm:right-1 sm:top-1 sm:h-9 sm:w-9 justify-center rounded-md text-muted transition-colors hover:bg-surface hover:text-ink"
      >
        <X className="h-4 w-4" aria-hidden />
      </button>

      {resultado.tipo === "baixado" && (
        <>
          <p className="font-bold tabular-nums">
            CSV do Cora baixado: {pix} Pix · {brl(lote.totalCentavos / 100)}
          </p>
          <p className="mt-0.5 text-xs text-muted">
            Arquivo {resultado.arquivo}. Envie no Pix em lote do Cora e, depois do envio, marque os
            itens como No banco.
          </p>
        </>
      )}

      {resultado.tipo === "vazio" && (
        <p className="font-bold">
          {resultado.usouSelecao
            ? "Nenhum item selecionado pode ir para o Cora."
            : "Nenhum item pendente nesta lista. Selecione os itens que quer pagar."}
        </p>
      )}

      {resultado.tipo === "acima_do_limite" && (
        <p className="font-bold">
          O Cora aceita até {CORA_LIMITE_LOTE} Pix por lote, e esta lista tem {pix}. Selecione até{" "}
          {CORA_LIMITE_LOTE} pessoas e exporte em partes.
        </p>
      )}

      {deFora.length > 0 && resultado.tipo !== "acima_do_limite" && (
        <div className="mt-2 text-xs">
          <p className="font-semibold text-ink">
            {deFora.length === 1 ? "1 item ficou fora do arquivo:" : `${deFora.length} itens ficaram fora do arquivo:`}
          </p>
          <ul className="mt-1 space-y-0.5 text-muted">
            {listados.map(({ item, motivo }) => (
              <li key={`${item.type}-${item.id}`} className="tabular-nums">
                <span className="font-semibold text-ink">{item.person_name || "Sem nome"}</span>
                {" · "}
                {TYPE_LABELS[item.type]} {formatDate(item.date)} · {brl(item.amount)}
                {" · "}
                <span className={motivo === "pago" ? "" : "font-semibold text-red"}>
                  {MOTIVO_FORA_LABEL[motivo]}
                </span>
              </li>
            ))}
            {restantes > 0 && <li>e mais {restantes}.</li>}
          </ul>
        </div>
      )}
    </div>
  );
}
