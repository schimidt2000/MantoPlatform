import { useEffect, useRef, useState } from "react";
import { Button } from "@manto/ui";
import { erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useSalvarRegrasDoPonto, type Regras } from "../../lib/rh";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";

/**
 * Os mesmos defaults do servidor (`site_settings`, feature 376). Valem só enquanto o backend que
 * ainda não manda `regras` convive com este bundle, nos minutos de um deploy.
 */
const PADRAO: Regras = { justificar_apos_min: 15, lembrete_almoco: "12:00" };

type Campo = "justificar_apos_min" | "lembrete_almoco";
/** Na ordem da tela: o foco vai ao primeiro recusado. */
const CAMPOS: Campo[] = ["justificar_apos_min", "lembrete_almoco"];

/**
 * Campo recusado fica com a borda vermelha. Pelo `aria-invalid` (as classes das Conversas,
 * `EnviarModeloDialog`/`CaixaDeEnvio`), e não por um `border-red` solto: o `border-line` do `INPUT`
 * empataria em especificidade e a cor dependeria da ordem do CSS gerado. O contorno de foco do
 * navegador sai enquanto o campo está recusado: ele cobria o vermelho justo no campo que recebe o
 * foco; a borda e o anel vermelhos ficam como sinal do foco.
 */
const CAMPO = `${INPUT} aria-[invalid=true]:border-red aria-[invalid=true]:ring-1 aria-[invalid=true]:ring-red aria-[invalid=true]:outline-none`;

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
  // Campos mexidos depois da última recusa: o erro (texto e realce) deles já não vale para o valor novo.
  const [editados, setEditados] = useState<ReadonlySet<Campo>>(new Set());
  const campoMinutos = useRef<HTMLInputElement>(null);
  const campoAlmoco = useRef<HTMLInputElement>(null);

  useEffect(() => {
    setMinutos(String(atuais.justificar_apos_min));
    setAlmoco(atuais.lembrete_almoco);
  }, [atuais.justificar_apos_min, atuais.lembrete_almoco]);

  // "Regras salvas." some quando o valor muda de novo: senão confirmaria um valor que ainda não foi salvo.
  const editar = (campo: Campo, aplicar: () => void) => {
    aplicar();
    if (salvar.isSuccess) salvar.reset();
    if (salvar.isError) setEditados((atual) => new Set(atual).add(campo));
  };
  const erro = (campo: Campo) => (editados.has(campo) ? undefined : erroDoCampo(salvar.error, campo));
  // Recusa de campo não vira aviso geral, nem depois que o campo foi editado.
  const erroDeCampo = CAMPOS.some((campo) => erroDoCampo(salvar.error, campo));

  // Erro de validação leva o foco ao primeiro campo recusado (Princípio V), sem apagar o que foi
  // escrito — o mesmo jeito do `JustificarBatidaModal`. Depende do erro (objeto novo a cada recusa):
  // o segundo "Salvar" recusado volta a levar o foco.
  useEffect(() => {
    if (erroDoCampo(salvar.error, "justificar_apos_min")) campoMinutos.current?.focus();
    else if (erroDoCampo(salvar.error, "lembrete_almoco")) campoAlmoco.current?.focus();
  }, [salvar.error]);

  const salvarRegras = () => {
    setEditados(new Set());
    salvar.mutate({ justificar_apos_min: Number(minutos), lembrete_almoco: almoco });
  };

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
          <input id="regras-minutos" ref={campoMinutos} type="number" inputMode="numeric" min={5} max={120}
            step={1} className={CAMPO} value={minutos}
            aria-invalid={erro("justificar_apos_min") ? true : undefined}
            aria-describedby={erro("justificar_apos_min") ? "regras-minutos-erro" : undefined}
            onChange={(e) => editar("justificar_apos_min", () => setMinutos(e.target.value))} />
          {erro("justificar_apos_min") && (
            <p id="regras-minutos-erro" className={ERRO}>{erro("justificar_apos_min")}</p>
          )}
        </div>
        <div>
          <label className={LABEL} htmlFor="regras-almoco">Lembrete do almoço às</label>
          <input id="regras-almoco" ref={campoAlmoco} type="time" className={CAMPO} value={almoco}
            aria-invalid={erro("lembrete_almoco") ? true : undefined}
            aria-describedby={erro("lembrete_almoco") ? "regras-almoco-erro" : undefined}
            onChange={(e) => editar("lembrete_almoco", () => setAlmoco(e.target.value))} />
          {erro("lembrete_almoco") && <p id="regras-almoco-erro" className={ERRO}>{erro("lembrete_almoco")}</p>}
        </div>
      </div>

      {salvar.isSuccess && <p className="text-sm text-green" role="status">Regras salvas.</p>}
      {salvar.isError && !erroDeCampo && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(salvar.error)}</p>
      )}
      <Button loading={salvar.isPending} onClick={salvarRegras}>
        Salvar regras
      </Button>
    </section>
  );
}
