import { useState } from "react";
import { Button } from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";
import { diaMesAno } from "../Ponto/formatos";
import { codigoDoErro, erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useLancarFolga } from "../../lib/folgas";

/** O período de férias em conflito, que a recusa `em_ferias` traz junto. */
function periodoDoErro(erro: unknown): { inicio: string; fim: string } | null {
  if (!(erro instanceof ApiRequestError)) return null;
  const p = erro.details["periodo"] as { inicio?: unknown; fim?: unknown } | undefined;
  return p && typeof p.inicio === "string" && typeof p.fim === "string"
    ? { inicio: p.inicio, fim: p.fim }
    : null;
}

/**
 * O RH lança uma folga combinada para a pessoa (feature 396): já nasce aceita, abona o dia no ponto,
 * aparece na agenda e não mexe no saldo de férias. Folga descontada das férias se lança na aba Férias.
 */
export function LancarFolga({ pessoaId }: { pessoaId: number }) {
  const lancar = useLancarFolga(pessoaId);
  const [inicio, setInicio] = useState("");
  const [fim, setFim] = useState("");
  const [motivo, setMotivo] = useState("");
  const [lancada, setLancada] = useState(false);

  const emFerias = codigoDoErro(lancar.error) === "em_ferias";
  const periodo = periodoDoErro(lancar.error);
  const erroInicio = erroDoCampo(lancar.error, "inicio");
  const erroFim = erroDoCampo(lancar.error, "fim");

  const mudou = () => {
    lancar.reset();
    setLancada(false);
  };
  const enviar = () =>
    lancar.mutate(
      { inicio, fim: fim || inicio, motivo },
      {
        onSuccess: () => {
          setInicio("");
          setFim("");
          setMotivo("");
          setLancada(true);
        },
      },
    );

  return (
    <section className="space-y-3 rounded-xl border border-line bg-panel p-4" aria-label="Lançar folga">
      <div>
        <h2 className="text-sm font-semibold text-ink">Lançar folga</h2>
        <p className="text-xs text-muted">
          Folga combinada: já entra aceita e não desconta das férias. Para descontar, lance um período na
          aba Férias.
        </p>
      </div>
      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className={LABEL} htmlFor="folga-inicio">Primeiro dia</label>
          <input id="folga-inicio" type="date" className={INPUT} value={inicio}
            onChange={(e) => { setInicio(e.target.value); mudou(); }} />
          {erroInicio && <p className={ERRO}>{erroInicio}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="folga-fim">Último dia</label>
          <input id="folga-fim" type="date" className={INPUT} value={fim} min={inicio}
            placeholder="Igual ao primeiro" onChange={(e) => { setFim(e.target.value); mudou(); }} />
          {erroFim && <p className={ERRO}>{erroFim}</p>}
        </div>
      </div>
      <div>
        <label className={LABEL} htmlFor="folga-motivo">Motivo (opcional)</label>
        <input id="folga-motivo" type="text" className={INPUT} value={motivo}
          placeholder="Ex.: combinado no fim de ano" onChange={(e) => { setMotivo(e.target.value); mudou(); }} />
      </div>
      {emFerias && periodo ? (
        <p className="text-sm text-red" role="alert">
          A pessoa está de férias de {diaMesAno(periodo.inicio)} a {diaMesAno(periodo.fim)}.
        </p>
      ) : (
        lancar.isError && !erroInicio && !erroFim && (
          <p className="text-sm text-red" role="alert">{mensagemDoErro(lancar.error)}</p>
        )
      )}
      {lancada && <p className="text-sm text-green" role="status">Folga lançada.</p>}
      <Button variant="outline" loading={lancar.isPending} disabled={!inicio} onClick={enviar}>
        Lançar folga
      </Button>
    </section>
  );
}
