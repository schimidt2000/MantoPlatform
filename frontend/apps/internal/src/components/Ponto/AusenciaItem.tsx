import type { ReactNode } from "react";
import { Paperclip } from "lucide-react";
import { Badge } from "@manto/ui";
import { LinkDeArquivo } from "../ArquivoViewer";
import type { Ausencia } from "../../lib/ponto";
import {
  COR_DA_DECISAO,
  ROTULO_DA_AUSENCIA,
  ROTULO_DA_SITUACAO_DA_AUSENCIA,
  periodo,
} from "./formatos";

interface Props {
  ausencia: Ausencia;
  /** Mostra de quem é (listas do RH). */
  comPessoa?: boolean;
  acoes?: ReactNode;
}

/** Uma ausência: tipo, período, motivo, situação e os anexos (que só o dono e o RH abrem). */
export function AusenciaItem({ ausencia, comPessoa = false, acoes }: Props) {
  const trecho =
    ausencia.hora_inicio && ausencia.hora_fim ? `, das ${ausencia.hora_inicio} às ${ausencia.hora_fim}` : "";
  // A falta registrada pelo RH nasce "recusada" no banco; para quem lê, ela é só uma falta.
  const eFalta = ausencia.tipo === "falta";
  return (
    <li className="space-y-2 px-3 py-3">
      <div className="flex items-start justify-between gap-2">
        <div className="min-w-0">
          {comPessoa && ausencia.pessoa && (
            <p className="truncate text-xs font-medium text-muted">{ausencia.pessoa.nome}</p>
          )}
          <p className="text-sm font-medium text-ink">
            {ROTULO_DA_AUSENCIA[ausencia.tipo]} · {periodo(ausencia.inicio, ausencia.fim)}
            {trecho}
          </p>
          {ausencia.motivo && <p className="break-words text-sm text-muted">{ausencia.motivo}</p>}
        </div>
        {!eFalta && (
          <Badge tone={COR_DA_DECISAO[ausencia.situacao]}>
            {ROTULO_DA_SITUACAO_DA_AUSENCIA[ausencia.situacao]}
          </Badge>
        )}
      </div>
      {ausencia.motivo_recusa && (
        <p className="text-sm text-red">Motivo da recusa: {ausencia.motivo_recusa}</p>
      )}
      {ausencia.anexos.length > 0 && (
        <ul className="flex flex-wrap gap-2">
          {ausencia.anexos.map((anexo) => (
            <li key={anexo.id}>
              <LinkDeArquivo
                caminho={anexo.url}
                nome={anexo.nome}
                className="inline-flex min-h-11 items-center gap-1.5 rounded-md border border-line px-3 text-sm text-accent hover:bg-surface-2"
              >
                <Paperclip className="h-4 w-4" aria-hidden />
                Ver anexo
              </LinkDeArquivo>
            </li>
          ))}
        </ul>
      )}
      {acoes && <div className="flex flex-wrap gap-2">{acoes}</div>}
    </li>
  );
}
