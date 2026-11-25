import { useEffect, useState } from "react";
import { Button, ConfirmDialog, Skeleton } from "@manto/ui";
import { FeriasCard } from "../Ponto/FeriasCard";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";
import { diaMesAno } from "../Ponto/formatos";
import { hojeYmd } from "../../lib/horaLocal";
import {
  codigoDoErro,
  detalheDoErro,
  erroDoCampo,
  mensagemDoErro,
  type LancamentoDeFerias,
} from "../../lib/ponto";
import {
  useAtualizarPessoa,
  useFeriasDaPessoa,
  useLancarFerias,
  useRemoverFerias,
  type PessoaDetalhe,
} from "../../lib/rh";

/** Data de início na empresa e dias por ano: sem os dois, a pessoa não tem controle de férias. */
function RegraDeFerias({ detalhe }: { detalhe: PessoaDetalhe }) {
  const atualizar = useAtualizarPessoa(detalhe.pessoa.id);
  const [admitidoEm, setAdmitidoEm] = useState(detalhe.admitido_em ?? "");
  const [diasPorAno, setDiasPorAno] = useState(String(detalhe.ferias_dias_por_ano ?? 30));
  useEffect(() => {
    setAdmitidoEm(detalhe.admitido_em ?? "");
    setDiasPorAno(String(detalhe.ferias_dias_por_ano ?? 30));
  }, [detalhe.admitido_em, detalhe.ferias_dias_por_ano]);

  const salvar = () =>
    atualizar.mutate({ admitido_em: admitidoEm || null, ferias_dias_por_ano: Number(diasPorAno) });
  const erro = (campo: string) => erroDoCampo(atualizar.error, campo);

  return (
    <section className="space-y-3 rounded-xl border border-line bg-panel p-4" aria-label="Regra de férias">
      <h2 className="text-sm font-semibold text-ink">Regra de férias</h2>
      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className={LABEL} htmlFor="ferias-admissao">Início na empresa</label>
          <input id="ferias-admissao" type="date" className={INPUT} value={admitidoEm} max={hojeYmd()}
            onChange={(e) => setAdmitidoEm(e.target.value)} />
          {erro("admitido_em") && <p className={ERRO}>{erro("admitido_em")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="ferias-dias">Dias de férias por ano</label>
          <input id="ferias-dias" type="number" inputMode="numeric" min={0} max={60} className={INPUT}
            value={diasPorAno} onChange={(e) => setDiasPorAno(e.target.value)} />
          {erro("ferias_dias_por_ano") && <p className={ERRO}>{erro("ferias_dias_por_ano")}</p>}
        </div>
      </div>
      {!detalhe.admitido_em && detalhe.admissao_sugerida && (
        <button type="button" className="min-h-11 text-left text-sm text-accent underline"
          onClick={() => setAdmitidoEm(detalhe.admissao_sugerida ?? "")}>
          Usar a data do primeiro salário registrado ({diaMesAno(detalhe.admissao_sugerida)})
        </button>
      )}
      {atualizar.isError && !erro("admitido_em") && !erro("ferias_dias_por_ano") && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(atualizar.error)}</p>
      )}
      {atualizar.isSuccess && <p className="text-sm text-green" role="status">Regra de férias salva.</p>}
      <Button variant="outline" loading={atualizar.isPending} onClick={salvar}>Salvar regra</Button>
    </section>
  );
}

function LancarPeriodo({ pessoaId }: { pessoaId: number }) {
  const lancar = useLancarFerias();
  const [inicio, setInicio] = useState("");
  const [fim, setFim] = useState("");
  const passa = codigoDoErro(lancar.error) === "passa_do_saldo";
  const enviar = (confirmar: boolean) =>
    lancar.mutate(
      { pessoaId, tipo: "periodo", inicio, fim, confirmar },
      { onSuccess: () => { setInicio(""); setFim(""); } },
    );
  return (
    <div className="space-y-2">
      <h3 className="text-sm font-medium text-ink">Lançar período de férias</h3>
      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className={LABEL} htmlFor="ferias-inicio">Primeiro dia</label>
          <input id="ferias-inicio" type="date" className={INPUT} value={inicio}
            onChange={(e) => { setInicio(e.target.value); lancar.reset(); }} />
          {erroDoCampo(lancar.error, "inicio") && <p className={ERRO}>{erroDoCampo(lancar.error, "inicio")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="ferias-fim">Último dia</label>
          <input id="ferias-fim" type="date" className={INPUT} value={fim} min={inicio}
            onChange={(e) => { setFim(e.target.value); lancar.reset(); }} />
          {erroDoCampo(lancar.error, "fim") && <p className={ERRO}>{erroDoCampo(lancar.error, "fim")}</p>}
        </div>
      </div>
      {passa ? (
        <div className="space-y-2 rounded-md bg-gold-soft p-3">
          <p className="text-sm text-gold-ink">
            O período passa do saldo em {detalheDoErro(lancar.error, "faltam")} dia(s). Confirmado, o
            saldo fica negativo.
          </p>
          <Button size="sm" className="h-11" loading={lancar.isPending} onClick={() => enviar(true)}>
            Lançar mesmo assim
          </Button>
        </div>
      ) : (
        <>
          {lancar.isError && !erroDoCampo(lancar.error, "inicio") && !erroDoCampo(lancar.error, "fim") && (
            <p className="text-sm text-red" role="alert">{mensagemDoErro(lancar.error)}</p>
          )}
          <Button variant="outline" loading={lancar.isPending} onClick={() => enviar(false)}>
            Lançar período
          </Button>
        </>
      )}
    </div>
  );
}

function LancarAjuste({ pessoaId }: { pessoaId: number }) {
  const lancar = useLancarFerias();
  const [dias, setDias] = useState("");
  const [motivo, setMotivo] = useState("");
  return (
    <div className="space-y-2">
      <h3 className="text-sm font-medium text-ink">Ajustar o saldo</h3>
      <p className="text-xs text-muted">
        Para férias tiradas antes de o sistema existir ou outro acerto. Ex.: −20 tira vinte dias do saldo.
      </p>
      <div className="grid grid-cols-3 gap-3">
        <div>
          <label className={LABEL} htmlFor="ferias-ajuste-dias">Dias (+ ou −)</label>
          <input id="ferias-ajuste-dias" type="number" inputMode="numeric" className={INPUT} value={dias}
            onChange={(e) => setDias(e.target.value)} />
        </div>
        <div className="col-span-2">
          <label className={LABEL} htmlFor="ferias-ajuste-motivo">Motivo</label>
          <input id="ferias-ajuste-motivo" type="text" className={INPUT} value={motivo}
            placeholder="Ex.: férias de julho de 2025" onChange={(e) => setMotivo(e.target.value)} />
        </div>
      </div>
      {lancar.isError && <p className="text-sm text-red" role="alert">{mensagemDoErro(lancar.error)}</p>}
      <Button
        variant="outline"
        loading={lancar.isPending}
        onClick={() =>
          lancar.mutate(
            { pessoaId, tipo: "ajuste", dias: Math.trunc(Number(dias)) || 0, motivo },
            { onSuccess: () => { setDias(""); setMotivo(""); } },
          )
        }
      >
        Lançar ajuste
      </Button>
    </div>
  );
}

/**
 * As férias de uma pessoa, para o RH: a regra, o saldo, os lançamentos (com autor) e o que lançar.
 * Lançamento não se edita: remove-se (os dias voltam ao saldo, o registro fica) e lança-se outro.
 */
export function FeriasDaPessoa({ detalhe }: { detalhe: PessoaDetalhe }) {
  const pessoaId = detalhe.pessoa.id;
  const query = useFeriasDaPessoa(pessoaId);
  const remover = useRemoverFerias();
  const [aRemover, setARemover] = useState<LancamentoDeFerias | null>(null);
  const ferias = query.data?.ferias ?? null;

  return (
    <div className="space-y-4">
      <RegraDeFerias detalhe={detalhe} />
      {query.isLoading && <Skeleton className="h-40 w-full" />}
      {query.isSuccess && !ferias && (
        <p className="rounded-md bg-surface-2 px-4 py-3 text-sm text-muted">
          Informe o início na empresa e os dias por ano para o sistema calcular o saldo de férias.
        </p>
      )}
      {ferias && (
        <>
          <FeriasCard
            ferias={ferias}
            acao={(lancamento) => (
              <Button variant="ghost" size="sm" className="h-11 shrink-0" onClick={() => setARemover(lancamento)}>
                Remover
              </Button>
            )}
          />
          <section className="space-y-4 rounded-xl border border-line bg-panel p-4" aria-label="Lançar férias">
            <LancarPeriodo pessoaId={pessoaId} />
            <hr className="border-line" />
            <LancarAjuste pessoaId={pessoaId} />
            <p className="text-xs text-muted">
              Para descontar uma falta das férias, use "Descontar das férias" no dia da falta, na aba
              Ponto do mês ou nas pendências.
            </p>
          </section>
        </>
      )}
      <ConfirmDialog
        open={aRemover !== null}
        title="Remover este lançamento?"
        description="Os dias voltam ao saldo de férias. O registro da remoção fica guardado."
        confirmLabel="Remover lançamento"
        destructive
        pending={remover.isPending}
        error={mensagemDoErro(remover.error)}
        onOpenChange={(aberto) => !aberto && setARemover(null)}
        onConfirm={() => aRemover && remover.mutate(aRemover.id, { onSuccess: () => setARemover(null) })}
      />
    </div>
  );
}
