import { Badge, Button, Card, CardContent, Skeleton } from "@manto/ui";
import { formatBRL } from "@manto/money";
import { ErroDeCarregamento } from "../components/ErroDeCarregamento";
import { formatShortDate } from "../lib/format";
import {
  useCobrancasDoPortal,
  useDarCiencia,
  type PortalCobranca,
  type SituacaoDaCobranca,
} from "../lib/portalCobrancas";

const SITUACAO: Record<SituacaoDaCobranca, { rotulo: string; tom: "blue" | "green" | "neutral" }> = {
  em_aberto: { rotulo: "Em aberto", tom: "blue" },
  quitada: { rotulo: "Quitada", tom: "green" },
  cancelada: { rotulo: "Cancelada", tom: "neutral" },
};

function brl(valor: number): string {
  return `R$ ${formatBRL(valor)}`;
}

/** Como a cobrança é quitada, dito à pessoa. */
function comoEQuitada(c: PortalCobranca): string {
  if (c.forma === "pagamento_direto") {
    return "O pagamento é feito diretamente à Manto. Combine a forma com a produção.";
  }
  if (c.valor_por_cache === null) {
    return "O valor é descontado dos seus próximos cachês, até quitar.";
  }
  return `São descontados ${brl(c.valor_por_cache)} de cada um dos seus próximos cachês, até quitar.`;
}

function Cobranca({ cobranca }: { cobranca: PortalCobranca }) {
  const ciencia = useDarCiencia();
  const situacao = SITUACAO[cobranca.situacao];
  const emAberto = cobranca.situacao === "em_aberto";

  return (
    <Card>
      <CardContent className="space-y-3 p-4">
        <div className="flex flex-wrap items-start justify-between gap-x-3 gap-y-1">
          <div className="min-w-0">
            <p className="break-words font-medium text-ink">{cobranca.material}</p>
            <p className="text-xs text-muted">
              {cobranca.tipo === "perdido" ? "Material perdido" : "Material danificado"}
              {cobranca.evento_titulo
                ? ` · ${cobranca.evento_titulo}${cobranca.evento_data ? `, ${formatShortDate(cobranca.evento_data)}` : ""}`
                : ""}
            </p>
          </div>
          <Badge tone={situacao.tom}>{situacao.rotulo}</Badge>
        </div>

        <dl className="grid grid-cols-3 gap-2 rounded-lg border border-line bg-surface-2 p-3 text-center">
          <div>
            <dt className="text-[11px] text-muted">Valor</dt>
            <dd className="text-sm font-semibold tabular-nums text-ink">{brl(cobranca.valor)}</dd>
          </div>
          <div>
            <dt className="text-[11px] text-muted">Já quitado</dt>
            <dd className="text-sm font-semibold tabular-nums text-green">{brl(cobranca.quitado)}</dd>
          </div>
          <div>
            <dt className="text-[11px] text-muted">Falta</dt>
            <dd className="text-sm font-semibold tabular-nums text-ink">{brl(cobranca.saldo)}</dd>
          </div>
        </dl>

        {emAberto && <p className="text-sm text-ink">{comoEQuitada(cobranca)}</p>}
        {cobranca.situacao === "cancelada" && (
          <p className="text-sm text-muted">Esta cobrança foi cancelada pela produção. Não há mais valor a quitar.</p>
        )}

        {cobranca.lancamentos.length > 0 && (
          <div>
            <p className="text-xs font-medium uppercase tracking-wide text-muted">O que já foi quitado</p>
            <ul className="mt-1 divide-y divide-line">
              {cobranca.lancamentos.map((l, i) => (
                <li key={i} className="flex flex-wrap items-baseline justify-between gap-x-3 py-1.5 text-sm">
                  <span className="min-w-0 break-words text-ink">
                    {l.tipo === "desconto"
                      ? `Desconto no cachê${l.evento_titulo ? ` · ${l.evento_titulo}` : ""}`
                      : "Pagamento direto"}
                    <span className="block text-xs text-muted">{formatShortDate(l.data)}</span>
                  </span>
                  <span className="shrink-0 font-semibold tabular-nums text-ink">{brl(l.valor)}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {cobranca.ciente_em ? (
          <p className="text-xs text-muted">Você marcou ciência em {formatShortDate(cobranca.ciente_em)}.</p>
        ) : (
          emAberto && (
            <div className="space-y-2">
              <Button
                className="min-h-[44px] w-full"
                variant="outline"
                loading={ciencia.isPending}
                onClick={() => ciencia.mutate(cobranca.id)}
              >
                Estou ciente
              </Button>
              {ciencia.isError && (
                <p className="text-sm text-red" role="alert">
                  Não foi possível registrar sua ciência. Tente novamente.
                </p>
              )}
            </div>
          )
        )}
      </CardContent>
    </Card>
  );
}

/**
 * Cobranças de material do artista (feature 399): o que foi cobrado, quanto já foi quitado e
 * quanto falta. A tela só lista o que a produção já aprovou; não há o que pagar por aqui.
 */
export function PortalCobrancasPage() {
  const consulta = useCobrancasDoPortal();

  if (consulta.isLoading) {
    return (
      <div className="space-y-3 p-4">
        <Skeleton className="h-16 w-full" />
        <Skeleton className="h-40 w-full" />
      </div>
    );
  }

  if (consulta.isError || !consulta.data) {
    return (
      <ErroDeCarregamento
        erro={consulta.error}
        oQue="suas cobranças"
        aoTentarDeNovo={() => void consulta.refetch()}
        carregando={consulta.isFetching}
      />
    );
  }

  const { items, em_aberto } = consulta.data;

  return (
    <div className="space-y-4 p-4">
      <div>
        <h1 className="text-lg font-semibold text-ink">Cobranças de material</h1>
        <p className="mt-1 text-sm text-muted">
          Material da Manto perdido ou danificado que ficou sob sua responsabilidade. Em caso de dúvida, fale
          com a produção.
        </p>
      </div>

      {items.length === 0 ? (
        <p className="py-8 text-center text-sm text-muted">Você não tem nenhuma cobrança de material.</p>
      ) : (
        <>
          <div className="rounded-lg border border-line bg-panel p-3">
            <p className="text-xs text-muted">Total em aberto</p>
            <p className="text-lg font-semibold tabular-nums text-ink">{brl(em_aberto)}</p>
          </div>
          <div className="space-y-3">
            {items.map((c) => (
              <Cobranca key={c.id} cobranca={c} />
            ))}
          </div>
        </>
      )}
    </div>
  );
}
