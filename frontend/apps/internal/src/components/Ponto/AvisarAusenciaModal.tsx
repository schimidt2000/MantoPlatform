import { useEffect, useState } from "react";
import { Button, FileUpload } from "@manto/ui";
import { Modal } from "../Modal";
import { hojeYmd } from "../../lib/horaLocal";
import { codigoDoErro, erroDoCampo, mensagemDoErro, useAvisarAusencia, type TipoDeAusencia } from "../../lib/ponto";
import { ERRO, INPUT, LABEL, TEXTAREA } from "./campos";
import { ROTULO_DA_AUSENCIA } from "./formatos";

type TipoDaPessoa = Exclude<TipoDeAusencia, "falta">;
const TIPOS: TipoDaPessoa[] = ["atestado", "combinada", "outro"];
const DEZ_MB = 10 * 1024 * 1024;

/**
 * Aviso de ausência: tipo, dia (ou período, ou trecho do dia), motivo e atestado. Vale para data
 * futura e para até 30 dias atrás. O atestado só abre para a própria pessoa e para o RH.
 */
export function AvisarAusenciaModal({ open, onClose }: { open: boolean; onClose: () => void }) {
  const avisar = useAvisarAusencia();
  const [tipo, setTipo] = useState<TipoDaPessoa>("atestado");
  const [inicio, setInicio] = useState(hojeYmd());
  const [fim, setFim] = useState(hojeYmd());
  const [soTrecho, setSoTrecho] = useState(false);
  const [horaInicio, setHoraInicio] = useState("");
  const [horaFim, setHoraFim] = useState("");
  const [motivo, setMotivo] = useState("");
  const [anexo, setAnexo] = useState<File | null>(null);

  useEffect(() => {
    if (!open) return;
    setTipo("atestado");
    setInicio(hojeYmd());
    setFim(hojeYmd());
    setSoTrecho(false);
    setHoraInicio("");
    setHoraFim("");
    setMotivo("");
    setAnexo(null);
    avisar.reset();
    // `avisar` muda de identidade a cada render; o efeito é só da abertura.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const umDia = inicio === fim;
  const enviar = () =>
    avisar.mutate(
      {
        tipo,
        inicio,
        fim,
        motivo,
        anexo,
        ...(soTrecho && umDia ? { hora_inicio: horaInicio, hora_fim: horaFim } : {}),
      },
      { onSuccess: onClose },
    );
  const erro = (campo: string) => erroDoCampo(avisar.error, campo);
  const semCampo = !["tipo", "inicio", "fim", "hora_inicio", "motivo", "anexos"].some(erro);
  const emFerias = codigoDoErro(avisar.error) === "em_ferias";

  return (
    <Modal open={open} onClose={onClose} title="Avisar ausência">
      <div className="space-y-3">
        <div>
          <label className={LABEL} htmlFor="ausencia-tipo">Tipo</label>
          <select id="ausencia-tipo" className={INPUT} value={tipo}
            onChange={(e) => setTipo(e.target.value as TipoDaPessoa)}>
            {TIPOS.map((t) => <option key={t} value={t}>{ROTULO_DA_AUSENCIA[t]}</option>)}
          </select>
          {erro("tipo") && <p className={ERRO}>{erro("tipo")}</p>}
        </div>
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className={LABEL} htmlFor="ausencia-inicio">Primeiro dia</label>
            <input id="ausencia-inicio" type="date" className={INPUT} value={inicio}
              onChange={(e) => {
                setInicio(e.target.value);
                if (fim < e.target.value) setFim(e.target.value);
              }} />
            {erro("inicio") && <p className={ERRO}>{erro("inicio")}</p>}
          </div>
          <div>
            <label className={LABEL} htmlFor="ausencia-fim">Último dia</label>
            <input id="ausencia-fim" type="date" className={INPUT} value={fim} min={inicio}
              onChange={(e) => setFim(e.target.value)} />
            {erro("fim") && <p className={ERRO}>{erro("fim")}</p>}
          </div>
        </div>
        {umDia && (
          <label className="flex min-h-11 items-center gap-2 text-sm text-ink">
            <input type="checkbox" className="h-5 w-5" checked={soTrecho}
              onChange={(e) => setSoTrecho(e.target.checked)} />
            Só um trecho do dia (Ex.: consulta das 10h às 12h)
          </label>
        )}
        {umDia && soTrecho && (
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className={LABEL} htmlFor="ausencia-de">Das</label>
              <input id="ausencia-de" type="time" className={INPUT} value={horaInicio}
                onChange={(e) => setHoraInicio(e.target.value)} />
            </div>
            <div>
              <label className={LABEL} htmlFor="ausencia-ate">Às</label>
              <input id="ausencia-ate" type="time" className={INPUT} value={horaFim}
                onChange={(e) => setHoraFim(e.target.value)} />
            </div>
            {erro("hora_inicio") && <p className={`${ERRO} col-span-2`}>{erro("hora_inicio")}</p>}
          </div>
        )}
        <div>
          <label className={LABEL} htmlFor="ausencia-motivo">Motivo</label>
          <textarea id="ausencia-motivo" className={TEXTAREA} rows={3} value={motivo}
            onChange={(e) => setMotivo(e.target.value)} />
          {erro("motivo") && <p className={ERRO}>{erro("motivo")}</p>}
        </div>
        <FileUpload
          label="Atestado ou comprovante (foto ou PDF)"
          accept="image/*,application/pdf"
          maxSizeBytes={DEZ_MB}
          error={erro("anexos")}
          onChange={setAnexo}
        />
        <p className="text-xs text-muted">O arquivo só abre para você e para o RH. Ele pode ser enviado depois.</p>
        {avisar.isError && (semCampo || emFerias) && (
          <p className="text-sm text-red" role="alert">{mensagemDoErro(avisar.error)}</p>
        )}
        <div className="flex flex-wrap gap-2 pt-1">
          <Button loading={avisar.isPending} onClick={enviar}>Avisar ausência</Button>
          <Button variant="outline" onClick={onClose}>Cancelar</Button>
        </div>
      </div>
    </Modal>
  );
}
