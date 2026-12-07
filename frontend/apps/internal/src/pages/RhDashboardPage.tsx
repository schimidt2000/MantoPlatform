import { Link } from "react-router-dom";
import { assetUrl } from "@manto/api-client";
import { AvatarThumb, Badge, Button, PageHeader, Skeleton } from "@manto/ui";
import { PendenciaItem } from "../components/Rh/PendenciaItem";
import { diaMesAno, dias } from "../components/Ponto/formatos";
import type { SituacaoDeHoje } from "../lib/ponto";
import { useEquipe, usePendencias, useRhDashboard, type PessoaDaEquipe } from "../lib/rh";

const HOJE: Record<SituacaoDeHoje, string> = {
  sem_jornada_hoje: "Sem jornada hoje",
  falta_entrada: "Ainda não bateu a entrada",
  em_expediente: "Em expediente",
  em_almoco: "Em almoço",
  fechado: "Dia fechado",
  ferias: "De férias",
  ausencia: "Ausência aceita",
  sem_expediente: "Sem expediente",
};

function chaveDaPendencia(p: { tipo: string; pessoa: { id: number }; dia: string }, indice: number): string {
  return `${p.tipo}-${p.pessoa.id}-${p.dia}-${indice}`;
}

function Pessoa({ pessoa }: { pessoa: PessoaDaEquipe }) {
  const jornada = pessoa.jornada;
  const detalhes = [
    !jornada
      ? "Sem jornada cadastrada"
      : jornada.comeca_em
        ? `${jornada.resumo}, a partir de ${diaMesAno(jornada.comeca_em)}`
        : jornada.resumo,
  ];
  if (pessoa.hoje) detalhes.push(HOJE[pessoa.hoje]);
  if (pessoa.ferias_saldo !== null) detalhes.push(`${pessoa.ferias_saldo < 0 ? "−" : ""}${dias(pessoa.ferias_saldo)} de férias`);
  return (
    <li>
      <Link to={`/rh/pessoas/${pessoa.id}`}
        className="flex min-h-16 items-center gap-3 px-3 py-2 transition-colors hover:bg-surface-2">
        <AvatarThumb src={pessoa.foto ? assetUrl(pessoa.foto) : null} name={pessoa.nome} shape="circle" />
        <div className="min-w-0 flex-1">
          <p className="truncate text-sm font-medium text-ink">{pessoa.nome}</p>
          <p className="line-clamp-2 text-xs text-muted">{detalhes.join(" · ")}</p>
        </div>
        {pessoa.pendencias > 0 && (
          <Badge tone="gold">
            {pessoa.pendencias} {pessoa.pendencias === 1 ? "pendência" : "pendências"}
          </Badge>
        )}
      </Link>
    </li>
  );
}

/**
 * RH: o que pede decisão (pedidos de ajuste, ausências, dias que não fecharam) e a equipe, com o
 * caminho para a jornada, o ponto do mês, as ausências e as férias de cada pessoa.
 */
export function RhDashboardPage() {
  const painel = useRhDashboard();
  const pendencias = usePendencias();
  const equipe = useEquipe();
  const lista = pendencias.data?.pendencias ?? [];
  const sede = painel.data?.sede;

  return (
    <div className="mx-auto w-full max-w-3xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title="RH"
        className="mb-0"
        actions={
          painel.data && (
            <div className="flex flex-wrap gap-2">
              <Button asChild variant="outline" size="sm" className="h-11">
                <Link to="/rh/configuracao">Local e feriados</Link>
              </Button>
              {painel.data.can_manage_users && (
                <Button asChild variant="outline" size="sm" className="h-11">
                  <Link to="/admin/usuarios">Gerenciar usuários</Link>
                </Button>
              )}
            </div>
          )
        }
      />

      {painel.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar o painel de RH. Tente novamente.
        </div>
      )}

      {sede && !sede.definida && (
        <div className="space-y-2 rounded-lg border border-line bg-gold-soft p-4">
          <p className="text-sm font-medium text-gold-ink">
            Defina o local de trabalho para a equipe começar a bater o ponto.
          </p>
          <Button asChild size="sm" className="h-11">
            <Link to="/rh/configuracao">Definir o local de trabalho</Link>
          </Button>
        </div>
      )}

      <section className="rounded-xl border border-line bg-panel" aria-label="Pendências">
        <h2 className="border-b border-line p-3 text-sm font-semibold text-ink">
          Pendências{lista.length > 0 ? ` (${lista.length})` : ""}
        </h2>
        {pendencias.isLoading && <Skeleton className="m-3 h-20" />}
        {pendencias.isError && (
          <p className="p-3 text-sm text-red" role="alert">Não foi possível carregar as pendências. Tente novamente.</p>
        )}
        {pendencias.isSuccess && lista.length === 0 && (
          <p className="p-4 text-sm text-muted">Nenhuma pendência.</p>
        )}
        {lista.length > 0 && (
          <ul className="divide-y divide-line">
            {lista.map((p, indice) => <PendenciaItem key={chaveDaPendencia(p, indice)} pendencia={p} />)}
          </ul>
        )}
      </section>

      <section className="rounded-xl border border-line bg-panel" aria-label="Equipe">
        <h2 className="border-b border-line p-3 text-sm font-semibold text-ink">Equipe</h2>
        {equipe.isLoading && <Skeleton className="m-3 h-32" />}
        {equipe.isError && (
          <p className="p-3 text-sm text-red" role="alert">Não foi possível carregar a equipe. Tente novamente.</p>
        )}
        {equipe.isSuccess && equipe.data.pessoas.length === 0 && (
          <p className="p-4 text-sm text-muted">Nenhuma pessoa com salário ou jornada cadastrada ainda.</p>
        )}
        {equipe.data && equipe.data.pessoas.length > 0 && (
          <ul className="divide-y divide-line">
            {equipe.data.pessoas.map((pessoa) => <Pessoa key={pessoa.id} pessoa={pessoa} />)}
          </ul>
        )}
      </section>
    </div>
  );
}
