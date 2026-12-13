import { Button } from "@manto/ui";
import {
  COMO_LIBERAR_A_LOCALIZACAO,
  ORIENTACAO_DA_FALHA,
  type FalhaDaPosicao,
} from "../../lib/geolocalizacao";
import { codigoDoErro, detalheDoErro, mensagemDoErro } from "../../lib/ponto";
import { metros } from "./formatos";

/** As recusas em que a pessoa pode ter razão e o caminho é pedir o ajuste ao RH. */
const COM_PEDIDO_DE_AJUSTE = new Set([
  "sem_localizacao",
  "imprecisa",
  "fora_do_local",
  "evento_sem_local",
  "fora_do_horario_do_evento",
]);

interface Props {
  erro: unknown;
  /** Por que o aparelho não entregou a posição, quando foi esse o caso. */
  falha: FalhaDaPosicao | null;
  tentando: boolean;
  onTentar: () => void;
  onPedirAjuste: () => void;
}

function detalhe(erro: unknown, falha: FalhaDaPosicao | null): string | null {
  const codigo = codigoDoErro(erro);
  if (codigo === "fora_do_local") {
    const distancia = detalheDoErro(erro, "distancia_m");
    const raio = detalheDoErro(erro, "raio_m");
    return distancia !== null && raio !== null
      ? `Distância lida: ${metros(distancia)}. O limite é ${metros(raio)}.`
      : null;
  }
  if (codigo === "imprecisa") {
    const precisao = detalheDoErro(erro, "precisao_m");
    return precisao !== null ? `Precisão lida: ${metros(precisao)}.` : null;
  }
  if (codigo === "sem_localizacao") {
    return falha ? ORIENTACAO_DA_FALHA[falha] : COMO_LIBERAR_A_LOCALIZACAO;
  }
  return null;
}

/**
 * A batida recusada: diz o que aconteceu, com a distância quando há, e oferece os dois caminhos.
 * Nada foi marcado; a tentativa fica guardada para o RH ver junto do pedido de ajuste.
 */
export function RecusaDaBatida({ erro, falha, tentando, onTentar, onPedirAjuste }: Props) {
  const codigo = codigoDoErro(erro);
  const complemento = detalhe(erro, falha);
  return (
    <div className="space-y-3 rounded-lg border border-red bg-red-soft p-4" role="alert">
      <div className="space-y-1">
        <p className="text-base font-semibold text-red">
          {mensagemDoErro(erro, "Não foi possível bater o ponto. Tente novamente.")}
        </p>
        {complemento && <p className="text-sm text-ink">{complemento}</p>}
        <p className="text-sm text-ink">O ponto não foi marcado.</p>
      </div>
      <div className="flex flex-col gap-2 sm:flex-row">
        <Button size="lg" className="w-full sm:w-auto" loading={tentando} onClick={onTentar}>
          Tentar novamente
        </Button>
        {codigo && COM_PEDIDO_DE_AJUSTE.has(codigo) && (
          <Button size="lg" variant="outline" className="w-full sm:w-auto" onClick={onPedirAjuste}>
            Pedir ajuste
          </Button>
        )}
      </div>
    </div>
  );
}
