import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { ApiRequestError } from "@manto/api-client";
import { formatBRL } from "@manto/money";
import { Badge, Button, Card, CardContent, PageHeader, Skeleton, formatShortDate } from "@manto/ui";
import { PacoteFormDialog } from "../components/ValoresFechados/PacoteFormDialog";
import { SITUACAO_LABEL, SITUACAO_TOM, contar, useValoresFechados } from "../lib/valoresFechados";

/**
 * Valores fechados (feature 401): quem recebe um valor só por vários eventos. A lista dos pacotes; o
 * detalhe tem as pessoas. Casting e Financeiro leem, o Superadmin altera.
 */
export function ValoresFechadosPage() {
  const consulta = useValoresFechados();
  const navigate = useNavigate();
  const [novo, setNovo] = useState(false);
  const semAcesso = consulta.error instanceof ApiRequestError && consulta.error.status === 403;
  const podeEditar = Boolean(consulta.data?.pode_editar);
  const pacotes = consulta.data?.pacotes ?? [];

  return (
    <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Valores fechados"
        subtitle="Quando a pessoa combina um valor só por vários eventos. Na Planilha ela aparece numa linha."
        actions={
          podeEditar && (
            <Button type="button" onClick={() => setNovo(true)}>
              Novo pacote
            </Button>
          )
        }
      />

      {semAcesso && (
        <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Esta tela é do Casting, do Financeiro e do Superadmin.
        </p>
      )}
      {consulta.isError && !semAcesso && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          <p>Não foi possível carregar os valores fechados.</p>
          <Button type="button" size="sm" variant="outline" className="mt-2" onClick={() => consulta.refetch()}>
            Tentar novamente
          </Button>
        </div>
      )}
      {consulta.isLoading && (
        <div className="space-y-2" aria-busy="true">
          <Skeleton className="h-20 w-full" />
          <Skeleton className="h-20 w-full" />
        </div>
      )}
      {consulta.data && pacotes.length === 0 && (
        <Card>
          <CardContent className="p-6 text-center text-sm text-muted">
            Nenhum valor fechado ainda.
          </CardContent>
        </Card>
      )}
      {pacotes.length > 0 && (
        <ul className="space-y-2">
          {pacotes.map((p) => (
            <li key={p.id}>
              <Link
                to={`/financeiro/valores-fechados/${p.id}`}
                className="block rounded-lg border border-line bg-panel p-3 transition-colors hover:bg-surface-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
              >
                <div className="flex flex-wrap items-start justify-between gap-x-2 gap-y-1">
                  <span className="min-w-0 break-words text-sm font-semibold text-ink">{p.nome}</span>
                  {p.pessoas > 0 && <Badge tone={SITUACAO_TOM[p.situacao]}>{SITUACAO_LABEL[p.situacao]}</Badge>}
                </div>
                <p className="mt-0.5 text-xs text-muted">
                  {formatShortDate(p.inicio)} a {formatShortDate(p.fim)} ·{" "}
                  {contar(p.pessoas, "pessoa", "pessoas")}
                </p>
                <p className="mt-1 text-sm font-bold tabular-nums text-ink">R$ {formatBRL(p.total)}</p>
              </Link>
            </li>
          ))}
        </ul>
      )}

      <PacoteFormDialog
        open={novo}
        pacote={null}
        onClose={() => setNovo(false)}
        onSalvo={(pacote) => navigate(`/financeiro/valores-fechados/${pacote.id}`)}
      />
    </div>
  );
}
