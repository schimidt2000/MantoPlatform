import { useEffect, useState } from "react";
import { Button } from "@manto/ui";
import { Modal } from "../Modal";
import { hojeYmd } from "../../lib/horaLocal";
import { erroDoCampo, mensagemDoErro, type TipoDeBatida } from "../../lib/ponto";
import { useLancarMarcacao } from "../../lib/rh";
import { ERRO, INPUT, LABEL, TEXTAREA } from "../Ponto/campos";
import { ROTULO_DA_BATIDA, TIPOS_DE_BATIDA } from "../Ponto/formatos";

interface Props {
  open: boolean;
  pessoaId: number;
  pessoaNome: string;
  inicial?: { dia?: string; tipo?: TipoDeBatida };
  onClose: () => void;
}

/**
 * O RH lança ou corrige uma batida direto, sempre como ajuste identificado, com motivo e autor.
 * Havendo batida do mesmo tipo no dia, a antiga fica anulada no registro, não apagada.
 */
export function LancarMarcacaoModal({ open, pessoaId, pessoaNome, inicial, onClose }: Props) {
  const lancar = useLancarMarcacao(pessoaId);
  const [dia, setDia] = useState(hojeYmd());
  const [tipo, setTipo] = useState<TipoDeBatida>("entrada");
  const [hora, setHora] = useState("");
  const [motivo, setMotivo] = useState("");

  useEffect(() => {
    if (!open) return;
    setDia(inicial?.dia ?? hojeYmd());
    setTipo(inicial?.tipo ?? "entrada");
    setHora("");
    setMotivo("");
    lancar.reset();
    // `lancar` muda de identidade a cada render; o efeito é só da abertura.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, inicial]);

  const erro = (campo: string) => erroDoCampo(lancar.error, campo);
  const semCampo = !["dia", "tipo", "hora", "motivo"].some(erro);

  return (
    <Modal open={open} onClose={onClose} title={`Lançar batida de ${pessoaNome}`}>
      <div className="space-y-3">
        <p className="text-sm text-muted">
          A batida entra como ajuste, com o seu nome e o motivo. Se já houver uma batida desse tipo no
          dia, ela fica anulada no registro.
        </p>
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className={LABEL} htmlFor="lancar-dia">Dia</label>
            <input id="lancar-dia" type="date" className={INPUT} value={dia} max={hojeYmd()}
              onChange={(e) => setDia(e.target.value)} />
            {erro("dia") && <p className={ERRO}>{erro("dia")}</p>}
          </div>
          <div>
            <label className={LABEL} htmlFor="lancar-hora">Hora</label>
            <input id="lancar-hora" type="time" className={INPUT} value={hora}
              onChange={(e) => setHora(e.target.value)} />
            {erro("hora") && <p className={ERRO}>{erro("hora")}</p>}
          </div>
        </div>
        <div>
          <label className={LABEL} htmlFor="lancar-tipo">Batida</label>
          <select id="lancar-tipo" className={INPUT} value={tipo}
            onChange={(e) => setTipo(e.target.value as TipoDeBatida)}>
            {TIPOS_DE_BATIDA.map((t) => <option key={t} value={t}>{ROTULO_DA_BATIDA[t]}</option>)}
          </select>
          {erro("tipo") && <p className={ERRO}>{erro("tipo")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="lancar-motivo">Motivo</label>
          <textarea id="lancar-motivo" className={TEXTAREA} rows={3} value={motivo}
            onChange={(e) => setMotivo(e.target.value)} />
          {erro("motivo") && <p className={ERRO}>{erro("motivo")}</p>}
        </div>
        {lancar.isError && semCampo && (
          <p className="text-sm text-red" role="alert">{mensagemDoErro(lancar.error)}</p>
        )}
        <div className="flex flex-wrap gap-2">
          <Button loading={lancar.isPending}
            onClick={() => lancar.mutate({ dia, tipo, hora, motivo }, { onSuccess: onClose })}>
            Lançar batida
          </Button>
          <Button variant="outline" onClick={onClose}>Cancelar</Button>
        </div>
      </div>
    </Modal>
  );
}
