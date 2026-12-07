import { useEffect, useState } from "react";
import { Button } from "@manto/ui";
import { erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useSalvarRegrasDoPonto, type Regras } from "../../lib/rh";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";

/**
 * Os mesmos defaults do servidor (`site_settings`, feature 376). Valem só enquanto o backend que
 * ainda não manda `regras` convive com este bundle, nos minutos de um deploy.
 */
const PADRAO: Regras = { justificar_apos_min: 15, lembrete_almoco: "12:00" };

/**
 * Regras do ponto (feature 376): acima de quantos minutos de diferença para o previsto a batida
 * pede o motivo, e a hora do lembrete do almoço. A validação (5 a 120; HH:MM) é do servidor: o erro
 * de campo (400) volta no campo.
 */
export function RegrasDoPontoForm({ regras }: { regras?: Regras }) {
  const atuais = regras ?? PADRAO;
  const salvar = useSalvarRegrasDoPonto();
  const [minutos, setMinutos] = useState(String(atuais.justificar_apos_min));
  const [almoco, setAlmoco] = useState(atuais.lembrete_almoco);

  useEffect(() => {
    setMinutos(String(atuais.justificar_apos_min));
    setAlmoco(atuais.lembrete_almoco);
  }, [atuais.justificar_apos_min, atuais.lembrete_almoco]);

  // "Regras salvas." some quando o valor muda de novo: senão confirmaria um valor que ainda não foi salvo.
  const editar = (aplicar: () => void) => {
    aplicar();
    if (salvar.isSuccess) salvar.reset();
  };
  const erro = (campo: string) => erroDoCampo(salvar.error, campo);
  const erroDeCampo = Boolean(erro("justificar_apos_min") || erro("lembrete_almoco"));

  return (
    <section className="space-y-4 rounded-xl border border-line bg-panel p-4" aria-label="Regras do ponto">
      <div className="space-y-1">
        <h2 className="text-sm font-semibold text-ink">Regras do ponto</h2>
        <p className="text-sm text-muted">
          Entrada ou saída na sede com diferença maior que este limite para o horário previsto só é
          registrada com o motivo.
        </p>
      </div>

      {/* Uma coluna no celular: o rótulo dos minutos é longo e quebraria desalinhado ao lado da hora. */}
      <div className="grid gap-3 sm:grid-cols-2">
        <div>
          <label className={LABEL} htmlFor="regras-minutos">Pedir o motivo acima de (minutos)</label>
          <input id="regras-minutos" type="number" inputMode="numeric" min={5} max={120} step={1}
            className={INPUT} value={minutos} aria-invalid={Boolean(erro("justificar_apos_min"))}
            onChange={(e) => editar(() => setMinutos(e.target.value))} />
          {erro("justificar_apos_min") && <p className={ERRO}>{erro("justificar_apos_min")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="regras-almoco">Lembrete do almoço às</label>
          <input id="regras-almoco" type="time" className={INPUT} value={almoco}
            aria-invalid={Boolean(erro("lembrete_almoco"))}
            onChange={(e) => editar(() => setAlmoco(e.target.value))} />
          {erro("lembrete_almoco") && <p className={ERRO}>{erro("lembrete_almoco")}</p>}
        </div>
      </div>

      {salvar.isSuccess && <p className="text-sm text-green" role="status">Regras salvas.</p>}
      {salvar.isError && !erroDeCampo && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(salvar.error)}</p>
      )}
      <Button
        loading={salvar.isPending}
        onClick={() => salvar.mutate({ justificar_apos_min: Number(minutos), lembrete_almoco: almoco })}
      >
        Salvar regras
      </Button>
    </section>
  );
}
