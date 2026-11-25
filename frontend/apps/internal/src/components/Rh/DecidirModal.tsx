import { useEffect, useState } from "react";
import { Button } from "@manto/ui";
import { Modal } from "../Modal";
import { ERRO, LABEL, TEXTAREA } from "../Ponto/campos";

interface Props {
  open: boolean;
  titulo: string;
  /** Rótulo do campo de motivo ("Motivo da recusa", "Motivo da anulação"). */
  rotulo: string;
  confirmar: string;
  pending: boolean;
  /** Erro apontado no campo de motivo pela API. */
  erroDoMotivo?: string;
  /** Erro que não é do campo. */
  erro?: string | null;
  onConfirmar: (motivo: string) => void;
  onClose: () => void;
}

/** Pede o motivo antes de uma decisão do RH que a pessoa vai ler (recusa) ou que fica no registro. */
export function DecidirModal({
  open, titulo, rotulo, confirmar, pending, erroDoMotivo, erro, onConfirmar, onClose,
}: Props) {
  const [motivo, setMotivo] = useState("");
  useEffect(() => {
    if (open) setMotivo("");
  }, [open]);

  return (
    <Modal open={open} onClose={onClose} title={titulo}>
      <div className="space-y-3">
        <div>
          <label className={LABEL} htmlFor="decidir-motivo">{rotulo}</label>
          <textarea id="decidir-motivo" className={TEXTAREA} rows={3} value={motivo}
            onChange={(e) => setMotivo(e.target.value)} />
          {erroDoMotivo && <p className={ERRO}>{erroDoMotivo}</p>}
        </div>
        {erro && !erroDoMotivo && <p className="text-sm text-red" role="alert">{erro}</p>}
        <div className="flex flex-wrap gap-2">
          <Button loading={pending} onClick={() => onConfirmar(motivo)}>{confirmar}</Button>
          <Button variant="outline" onClick={onClose}>Cancelar</Button>
        </div>
      </div>
    </Modal>
  );
}
