import { useEffect, useState } from "react";
import { Button } from "@manto/ui";
import { Modal } from "../Modal";
import { hojeYmd } from "../../lib/horaLocal";
import {
  erroDoCampo,
  mensagemDoErro,
  useEventosDoDia,
  usePedirAjuste,
  type TipoDeBatida,
} from "../../lib/ponto";
import { ERRO, INPUT, LABEL, TEXTAREA } from "./campos";
import { ROTULO_DA_BATIDA, TIPOS_DE_BATIDA } from "./formatos";

export interface PedidoInicial {
  dia?: string;
  tipo?: TipoDeBatida;
  hora?: string;
  evento?: { id: number; titulo: string };
}

interface Props {
  open: boolean;
  onClose: () => void;
  /** Preenchimento ao abrir a partir de uma batida recusada ou de um dia do espelho. */
  inicial?: PedidoInicial;
}

function horaDeAgora(): string {
  const agora = new Date();
  return `${String(agora.getHours()).padStart(2, "0")}:${String(agora.getMinutes()).padStart(2, "0")}`;
}

/**
 * Pedido de ajuste de uma batida: o caminho de quem foi barrado pela localização ou esqueceu de
 * bater. Só o RH decide. A hora pedida é a que a pessoa diz ter batido; a batida comum nunca aceita
 * hora digitada.
 */
export function PedirAjusteModal({ open, onClose, inicial }: Props) {
  const pedir = usePedirAjuste();
  const [dia, setDia] = useState(hojeYmd());
  const [tipo, setTipo] = useState<TipoDeBatida>("entrada");
  const [hora, setHora] = useState("");
  const [motivo, setMotivo] = useState("");
  // Pedido feito depois (sem sinal no local, batida esquecida): a pessoa escolhe o evento do dia.
  const [eventoEscolhido, setEventoEscolhido] = useState("");
  const eventosDoDia = useEventosDoDia(dia, open && !inicial?.evento);
  const opcoesDeEvento = eventosDoDia.data?.eventos ?? [];

  useEffect(() => {
    if (!open) return;
    setDia(inicial?.dia ?? hojeYmd());
    setTipo(inicial?.tipo ?? "entrada");
    setHora(inicial?.hora ?? horaDeAgora());
    setMotivo("");
    setEventoEscolhido("");
    pedir.reset();
    // `pedir` muda de identidade a cada render; o efeito é só da abertura.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, inicial]);

  const eventoId = inicial?.evento?.id ?? (eventoEscolhido ? Number(eventoEscolhido) : null);
  const noEvento = eventoId !== null;
  const enviar = () =>
    pedir.mutate(
      { dia, tipo, hora, motivo, ...(eventoId !== null ? { event_id: eventoId } : {}) },
      { onSuccess: onClose },
    );
  const semCampo = !["dia", "tipo", "hora", "motivo", "event_id"].some((campo) =>
    erroDoCampo(pedir.error, campo),
  );

  return (
    <Modal open={open} onClose={onClose} title="Pedir ajuste de batida">
      <div className="space-y-3">
        <p className="text-sm text-muted">
          O RH recebe o pedido e decide. Aceito, a batida entra identificada como ajuste.
        </p>
        {inicial?.evento && (
          <p className="rounded-md bg-accent-soft px-3 py-2 text-sm text-ink">
            No evento: <span className="font-medium">{inicial.evento.titulo}</span>
          </p>
        )}
        <div className="grid grid-cols-2 gap-3">
          <div>
            <label className={LABEL} htmlFor="ajuste-dia">Dia</label>
            <input id="ajuste-dia" type="date" className={INPUT} value={dia} max={hojeYmd()}
              onChange={(e) => {
                setDia(e.target.value);
                setEventoEscolhido("");
              }} />
            {erroDoCampo(pedir.error, "dia") && <p className={ERRO}>{erroDoCampo(pedir.error, "dia")}</p>}
          </div>
          <div>
            <label className={LABEL} htmlFor="ajuste-hora">Hora</label>
            <input id="ajuste-hora" type="time" className={INPUT} value={hora}
              onChange={(e) => setHora(e.target.value)} />
            {erroDoCampo(pedir.error, "hora") && <p className={ERRO}>{erroDoCampo(pedir.error, "hora")}</p>}
          </div>
        </div>
        <div>
          <label className={LABEL} htmlFor="ajuste-tipo">Batida</label>
          <select id="ajuste-tipo" className={INPUT} value={tipo}
            onChange={(e) => setTipo(e.target.value as TipoDeBatida)}>
            {TIPOS_DE_BATIDA.filter((t) => !noEvento || t === "entrada" || t === "saida").map((t) => (
              <option key={t} value={t}>{ROTULO_DA_BATIDA[t]}</option>
            ))}
          </select>
          {erroDoCampo(pedir.error, "tipo") && <p className={ERRO}>{erroDoCampo(pedir.error, "tipo")}</p>}
        </div>
        {!inicial?.evento && opcoesDeEvento.length > 0 && (
          <div>
            <label className={LABEL} htmlFor="ajuste-evento">Onde foi a batida</label>
            <select id="ajuste-evento" className={INPUT} value={eventoEscolhido}
              onChange={(e) => {
                setEventoEscolhido(e.target.value);
                // No evento só se bate a entrada ou a saída.
                if (e.target.value && tipo !== "entrada" && tipo !== "saida") setTipo("saida");
              }}>
              <option value="">Na sede</option>
              {opcoesDeEvento.map((evento) => (
                <option key={evento.id} value={evento.id}>
                  No evento {evento.titulo} ({evento.inicio} às {evento.fim})
                </option>
              ))}
            </select>
            {erroDoCampo(pedir.error, "event_id") && <p className={ERRO}>{erroDoCampo(pedir.error, "event_id")}</p>}
          </div>
        )}
        <div>
          <label className={LABEL} htmlFor="ajuste-motivo">Motivo</label>
          <textarea id="ajuste-motivo" className={TEXTAREA} rows={3} value={motivo}
            placeholder="Ex.: estava na sede e a localização não funcionou."
            onChange={(e) => setMotivo(e.target.value)} />
          {erroDoCampo(pedir.error, "motivo") && <p className={ERRO}>{erroDoCampo(pedir.error, "motivo")}</p>}
        </div>
        {pedir.isError && semCampo && (
          <p className="text-sm text-red" role="alert">{mensagemDoErro(pedir.error)}</p>
        )}
        <div className="flex flex-wrap gap-2 pt-1">
          <Button loading={pedir.isPending} onClick={enviar}>Enviar pedido</Button>
          <Button variant="outline" onClick={onClose}>Cancelar</Button>
        </div>
      </div>
    </Modal>
  );
}
