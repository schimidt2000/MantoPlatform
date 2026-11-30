import { Card, cn } from "@manto/ui";
import type { FilaDoInicio, FilasOrganizadas } from "../../lib/filasDoInicio";

interface ListaDeFilasProps {
  filas: FilasOrganizadas;
  /** A fila aberta ao lado (no celular, a que a pessoa tocou). */
  atual: string | null;
  /**
   * A fila atual abriu sozinha (não está no endereço). No celular, onde a lista é a tela inteira e
   * nenhuma fila está aberta, marcar uma linha seria mentira: o destaque vale só no computador.
   */
  atualSoNoComputador?: boolean;
  onSelect: (key: string) => void;
}

function LinhaDaFila({
  fila,
  atual,
  soNoComputador,
  onSelect,
}: {
  fila: FilaDoInicio;
  atual: boolean;
  soNoComputador?: boolean;
  onSelect: (key: string) => void;
}) {
  const fundoAtual = soNoComputador ? "hover:bg-surface-2 lg:bg-surface-2" : "bg-surface-2";
  const pesoAtual = soNoComputador ? "lg:font-semibold" : "font-semibold";
  return (
    <button
      type="button"
      onClick={() => onSelect(fila.key)}
      aria-current={atual ? "true" : undefined}
      // 44 px de altura mínima: no celular esta lista é a tela inteira e cada linha é um toque.
      className={cn(
        "flex min-h-11 w-full items-center justify-between gap-3 rounded-md px-2.5 py-2 text-left transition-colors",
        "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
        atual ? fundoAtual : "hover:bg-surface-2",
      )}
    >
      <span className="min-w-0">
        <span className={cn("flex items-center gap-2 text-sm text-ink", atual && pesoAtual)}>
          {fila.emoji && (
            <span aria-hidden="true" className="text-base leading-none">
              {fila.emoji}
            </span>
          )}
          <span className="truncate">{fila.label}</span>
        </span>
        {fila.detail && <span className="block truncate text-xs text-muted">{fila.detail}</span>}
      </span>
      <span className="flex shrink-0 items-center gap-1.5">
        {fila.falhou ? (
          <span className="rounded-full bg-red-soft px-2 py-0.5 text-xs font-medium text-red">
            não carregou
          </span>
        ) : (
          <>
            {fila.urgent > 0 && (
              <span className="rounded-full bg-red-soft px-2 py-0.5 text-xs font-medium text-red">
                {fila.urgent} urgente{fila.urgent !== 1 ? "s" : ""}
              </span>
            )}
            {fila.count > 0 && (
              <span className="min-w-6 text-right text-sm font-semibold tabular-nums text-ink">
                {fila.count}
              </span>
            )}
          </>
        )}
      </span>
    </button>
  );
}

/**
 * A lista de filas do Início (feature 367): o que era a grade de cartões virou a coluna da
 * esquerda de uma caixa de entrada. Primeiro o que tem urgência (ou não carregou), depois o que
 * tem pendência; o que está em dia cabe numa linha, para o olho ir onde há trabalho. As entradas
 * de consulta (Desempenho do período, Cargos dispensados) ficam à parte.
 *
 * A ordem vem pronta de `organizarFilas`; aqui só se desenha.
 */
export function ListaDeFilas({ filas, atual, atualSoNoComputador, onSelect }: ListaDeFilasProps) {
  const comTrabalho = [...filas.urgentes, ...filas.pendentes];
  return (
    <nav aria-label="Filas do Início">
      <Card className="space-y-0.5 p-1.5">
        {comTrabalho.map((fila) => (
          <LinhaDaFila
            key={fila.key}
            fila={fila}
            atual={fila.key === atual}
            soNoComputador={atualSoNoComputador}
            onSelect={onSelect}
          />
        ))}

        {filas.emDia.length > 0 && (
          <p
            className={cn(
              "px-2.5 py-2 text-xs leading-relaxed text-muted",
              comTrabalho.length > 0 && "border-t border-line",
            )}
          >
            <span className="mr-1 rounded-full bg-green-soft px-2 py-0.5 font-medium text-green">
              Em dia ✓
            </span>
            {filas.emDia.map((fila, index) => (
              <span key={fila.key}>
                <button
                  type="button"
                  onClick={() => onSelect(fila.key)}
                  aria-current={fila.key === atual ? "true" : undefined}
                  className={cn(
                    "rounded py-1 hover:text-ink hover:underline focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring",
                    fila.key === atual && "font-semibold text-ink",
                  )}
                >
                  {fila.label}
                </button>
                {index < filas.emDia.length - 1 && ", "}
              </span>
            ))}
          </p>
        )}

        {filas.consulta.length > 0 && (
          <>
            <p className="border-t border-line px-2.5 pb-1 pt-2.5 text-[11px] font-semibold uppercase tracking-wide text-muted">
              Consultar
            </p>
            {filas.consulta.map((fila) => (
              <LinhaDaFila
                key={fila.key}
                fila={fila}
                atual={fila.key === atual}
                soNoComputador={atualSoNoComputador}
                onSelect={onSelect}
              />
            ))}
          </>
        )}
      </Card>
    </nav>
  );
}
