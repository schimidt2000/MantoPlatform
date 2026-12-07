import { ROTULO_DA_BATIDA, horas } from "../Ponto/formatos";
import type { Justificativa, MotivoDoRever } from "../../lib/rh";

/**
 * A batida justificada vista pelo RH (feature 376), igual nas pendências e no mês da pessoa: o
 * mesmo texto nos dois lugares para o RH não ler a mesma batida de dois jeitos.
 */

export const ROTULO_FORA_DO_HORARIO = "Batida fora do horário";

/** A batida justificada o RH só lê ("vista"); as outras ele confere ("revista"). Mesma ação no servidor. */
export function textoDaRevista(motivo: MotivoDoRever): string {
  return motivo === "fora_do_horario" ? "Marcar como vista" : "Marcar como revista";
}

/** "Saída às 15:00, 1h antes do previsto (16:00)"; sem previsto (jornada alterada), só "Saída às 15:00". */
function linhaDaBatida(j: Justificativa): string {
  const base = `${ROTULO_DA_BATIDA[j.tipo] ?? j.tipo} às ${j.hora}`;
  if (j.previsto === null || j.diferenca_min === null || j.sentido === null) return base;
  return `${base}, ${horas(j.diferenca_min)} ${j.sentido} do previsto (${j.previsto})`;
}

export function JustificativasDaBatida({
  justificativas,
  compacto = false,
  semTexto = false,
}: {
  justificativas: Justificativa[] | undefined;
  /** No mês da pessoa o bloco divide espaço com tentativas e anuladas, que já são letra pequena. */
  compacto?: boolean;
  /** No mês da pessoa o motivo já está escrito sob a batida ("Motivo: …"): aqui fica só a conta. */
  semTexto?: boolean;
}) {
  if (!justificativas || justificativas.length === 0) return null;
  const tamanho = compacto ? "text-xs" : "text-sm";
  return (
    <ul className="space-y-1.5">
      {justificativas.map((j) => (
        <li key={j.marcacao_id} className="min-w-0">
          <p className={`${tamanho} tabular-nums text-ink`}>{linhaDaBatida(j)}</p>
          {/* O motivo tem até 500 caracteres e pode vir sem espaço: quebra a palavra longa para não
              abrir rolagem lateral em 390 px. */}
          {!semTexto && <p className={`${tamanho} break-words text-muted`}>"{j.texto}"</p>}
        </li>
      ))}
    </ul>
  );
}
