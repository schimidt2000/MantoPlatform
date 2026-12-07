import { useState } from "react";
import { Link } from "react-router-dom";
import { Button, ConfirmDialog, PageHeader, Skeleton } from "@manto/ui";
import { RegrasDoPontoForm } from "../components/Rh/RegrasDoPontoForm";
import { SedeForm } from "../components/Rh/SedeForm";
import { ERRO, INPUT, LABEL } from "../components/Ponto/campos";
import { diaDaSemana } from "../components/Ponto/formatos";
import { hojeYmd } from "../lib/horaLocal";
import { erroDoCampo, mensagemDoErro } from "../lib/ponto";
import {
  useCriarDiaSemExpediente,
  useDiasSemExpediente,
  useExcluirDiaSemExpediente,
  useRhDashboard,
  type DiaSemExpediente,
} from "../lib/rh";

function DiasSemExpediente() {
  const [ano, setAno] = useState(Number(hojeYmd().slice(0, 4)));
  const query = useDiasSemExpediente(ano);
  const criar = useCriarDiaSemExpediente();
  const excluir = useExcluirDiaSemExpediente();
  const [dia, setDia] = useState("");
  const [nome, setNome] = useState("");
  const [aExcluir, setAExcluir] = useState<DiaSemExpediente | null>(null);
  const lista = query.data?.dias ?? [];
  const erro = (campo: string) => erroDoCampo(criar.error, campo);

  return (
    <section className="space-y-4 rounded-xl border border-line bg-panel p-4" aria-label="Dias sem expediente">
      <div className="space-y-1">
        <h2 className="text-sm font-semibold text-ink">Dias sem expediente</h2>
        <p className="text-sm text-muted">
          Feriado ou recesso: vale para toda a equipe, ninguém fica com pendência de batida e o dia não
          consome férias.
        </p>
      </div>

      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className={LABEL} htmlFor="feriado-dia">Dia</label>
          <input id="feriado-dia" type="date" className={INPUT} value={dia}
            onChange={(e) => setDia(e.target.value)} />
          {erro("dia") && <p className={ERRO}>{erro("dia")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="feriado-nome">Nome</label>
          <input id="feriado-nome" type="text" className={INPUT} value={nome} placeholder="Ex.: Natal"
            onChange={(e) => setNome(e.target.value)} />
          {erro("nome") && <p className={ERRO}>{erro("nome")}</p>}
        </div>
      </div>
      {criar.isError && !erro("dia") && !erro("nome") && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(criar.error)}</p>
      )}
      <Button
        variant="outline"
        loading={criar.isPending}
        onClick={() =>
          criar.mutate({ dia, nome }, {
            onSuccess: () => {
              if (dia) setAno(Number(dia.slice(0, 4)));
              setDia("");
              setNome("");
            },
          })
        }
      >
        Cadastrar dia
      </Button>

      <div className="flex items-center justify-between gap-2 border-t border-line pt-3">
        <Button variant="ghost" size="sm" className="h-11" onClick={() => setAno(ano - 1)}>{ano - 1}</Button>
        <p className="text-sm font-semibold text-ink">{ano}</p>
        <Button variant="ghost" size="sm" className="h-11" onClick={() => setAno(ano + 1)}>{ano + 1}</Button>
      </div>
      {query.isLoading && <Skeleton className="h-16 w-full" />}
      {query.isSuccess && lista.length === 0 && (
        <p className="text-sm text-muted">Nenhum dia sem expediente cadastrado em {ano}.</p>
      )}
      {lista.length > 0 && (
        <ul className="divide-y divide-line">
          {lista.map((item) => (
            <li key={item.id} className="flex items-center justify-between gap-3 py-2">
              <div className="min-w-0">
                <p className="truncate text-sm font-medium text-ink">{item.nome}</p>
                <p className="text-xs text-muted">{diaDaSemana(item.dia)}</p>
              </div>
              <Button variant="ghost" size="sm" className="h-11 shrink-0" onClick={() => setAExcluir(item)}>
                Excluir
              </Button>
            </li>
          ))}
        </ul>
      )}
      <ConfirmDialog
        open={aExcluir !== null}
        title="Excluir este dia sem expediente?"
        description={aExcluir ? `${aExcluir.nome}: o dia volta a cobrar batida de quem tem jornada nele.` : ""}
        confirmLabel="Excluir dia"
        destructive
        pending={excluir.isPending}
        error={mensagemDoErro(excluir.error)}
        onOpenChange={(aberto) => !aberto && setAExcluir(null)}
        onConfirm={() => aExcluir && excluir.mutate(aExcluir.id, { onSuccess: () => setAExcluir(null) })}
      />
    </section>
  );
}

/** Configuração do RH: o local de trabalho (ponto e raios), as regras do ponto e os dias sem expediente. */
export function RhConfiguracaoPage() {
  const painel = useRhDashboard();
  return (
    <div className="mx-auto w-full max-w-2xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Local e feriados"
        className="mb-0"
        breadcrumbs={[{ label: "RH", href: "/rh" }, { label: "Local e feriados" }]}
        renderCrumb={(crumb, className) => (
          <Link to={crumb.href ?? "/rh"} className={className}>{crumb.label}</Link>
        )}
      />
      {painel.isLoading && <Skeleton className="h-48 w-full" />}
      {painel.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar a configuração. Tente novamente.
        </div>
      )}
      {painel.data?.sede && <SedeForm sede={painel.data.sede} />}
      {/* Sem `regras` no payload (backend anterior à 376 no meio do deploy), o form abre nos defaults. */}
      {painel.data && <RegrasDoPontoForm regras={painel.data.regras} />}
      {painel.data && <DiasSemExpediente />}
    </div>
  );
}
