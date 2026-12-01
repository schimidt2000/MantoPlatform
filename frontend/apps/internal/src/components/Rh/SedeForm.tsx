import { useEffect, useState } from "react";
import { ExternalLink } from "lucide-react";
import { Button } from "@manto/ui";
import { ErroDePosicao, ORIENTACAO_DA_FALHA, lerPosicao } from "../../lib/geolocalizacao";
import { erroDoCampo, mensagemDoErro } from "../../lib/ponto";
import { useDefinirSede, useSedeDoEndereco, type Sede } from "../../lib/rh";
import { ERRO, INPUT, LABEL } from "../Ponto/campos";

interface Ponto {
  lat: number;
  lng: number;
}

function linkDoMapa(ponto: Ponto): string {
  return `https://www.google.com/maps?q=${ponto.lat},${ponto.lng}`;
}

/**
 * O local de trabalho: um ponto no mapa e os raios aceitos na batida. O ponto vem da posição de
 * quem está na sede agora ou do endereço cadastrado da empresa; o link confere no mapa. Enquanto a
 * sede não é definida, ninguém bate o ponto nela.
 */
export function SedeForm({ sede }: { sede: Sede }) {
  const definir = useDefinirSede();
  const doEndereco = useSedeDoEndereco();
  const [ponto, setPonto] = useState<Ponto | null>(
    sede.lat !== null && sede.lng !== null ? { lat: sede.lat, lng: sede.lng } : null,
  );
  const [raioSede, setRaioSede] = useState(String(sede.raio_sede_m));
  const [raioEvento, setRaioEvento] = useState(String(sede.raio_evento_m));
  const [lendo, setLendo] = useState(false);
  const [falha, setFalha] = useState<string | null>(null);

  useEffect(() => {
    setRaioSede(String(sede.raio_sede_m));
    setRaioEvento(String(sede.raio_evento_m));
  }, [sede.raio_sede_m, sede.raio_evento_m]);

  const usarMinhaPosicao = async () => {
    setFalha(null);
    setLendo(true);
    try {
      const lida = await lerPosicao();
      setPonto({ lat: lida.lat, lng: lida.lng });
    } catch (erro) {
      setFalha(ORIENTACAO_DA_FALHA[erro instanceof ErroDePosicao ? erro.falha : "indisponivel"]);
    } finally {
      setLendo(false);
    }
  };
  const usarEndereco = () => {
    setFalha(null);
    doEndereco.mutate(undefined, { onSuccess: setPonto });
  };
  const salvar = () =>
    ponto &&
    definir.mutate({ ...ponto, raio_sede_m: Number(raioSede) || 0, raio_evento_m: Number(raioEvento) || 0 });
  const erro = (campo: string) => erroDoCampo(definir.error, campo);
  const mudou = ponto !== null && (ponto.lat !== sede.lat || ponto.lng !== sede.lng);

  return (
    <section className="space-y-4 rounded-xl border border-line bg-panel p-4" aria-label="Local de trabalho">
      <div className="space-y-1">
        <h2 className="text-sm font-semibold text-ink">Local de trabalho</h2>
        <p className="text-sm text-muted">
          {sede.definida
            ? "A equipe só bate o ponto dentro do raio em volta deste ponto."
            : "Defina o ponto da sede. Enquanto ele não existir, ninguém bate o ponto na sede."}
        </p>
        {sede.endereco && <p className="text-xs text-muted">Endereço cadastrado: {sede.endereco}</p>}
      </div>

      <div className="flex flex-col gap-2 sm:flex-row">
        <Button variant="outline" className="h-12" loading={lendo} onClick={() => void usarMinhaPosicao()}>
          Estou na sede agora
        </Button>
        <Button variant="outline" className="h-12" loading={doEndereco.isPending} onClick={usarEndereco}>
          Usar o endereço cadastrado
        </Button>
      </div>
      {falha && <p className="text-sm text-red" role="alert">{falha}</p>}
      {doEndereco.isError && <p className="text-sm text-red" role="alert">{mensagemDoErro(doEndereco.error)}</p>}

      {ponto && (
        <div className="space-y-1 rounded-md bg-surface-2 p-3">
          <p className="text-sm text-ink">
            Ponto {mudou ? "escolhido (ainda não salvo)" : "salvo"}:{" "}
            <span className="tabular-nums">{ponto.lat.toFixed(6)}, {ponto.lng.toFixed(6)}</span>
          </p>
          <a href={linkDoMapa(ponto)} target="_blank" rel="noopener noreferrer"
            className="inline-flex min-h-11 items-center gap-1.5 text-sm text-accent underline">
            <ExternalLink className="h-4 w-4" aria-hidden />
            Conferir no mapa
          </a>
        </div>
      )}
      {erro("lat") && <p className={ERRO}>{erro("lat")}</p>}

      <div className="grid grid-cols-2 gap-3">
        <div>
          <label className={LABEL} htmlFor="sede-raio">Raio da sede (metros)</label>
          <input id="sede-raio" type="number" inputMode="numeric" min={50} max={5000} className={INPUT}
            value={raioSede} onChange={(e) => setRaioSede(e.target.value)} />
          {erro("raio_sede_m") && <p className={ERRO}>{erro("raio_sede_m")}</p>}
        </div>
        <div>
          <label className={LABEL} htmlFor="sede-raio-evento">Raio do evento (metros)</label>
          <input id="sede-raio-evento" type="number" inputMode="numeric" min={50} max={5000} className={INPUT}
            value={raioEvento} onChange={(e) => setRaioEvento(e.target.value)} />
          {erro("raio_evento_m") && <p className={ERRO}>{erro("raio_evento_m")}</p>}
        </div>
      </div>
      <p className="text-xs text-muted">
        Raio maior aceita mais variação do GPS. O do evento é maior porque o mapa costuma marcar a
        portaria ou o meio da rua.
      </p>

      {definir.isSuccess && <p className="text-sm text-green" role="status">Local de trabalho salvo.</p>}
      {definir.isError && !erro("lat") && !erro("raio_sede_m") && !erro("raio_evento_m") && (
        <p className="text-sm text-red" role="alert">{mensagemDoErro(definir.error)}</p>
      )}
      <Button disabled={!ponto} loading={definir.isPending} onClick={salvar}>
        Salvar local de trabalho
      </Button>
    </section>
  );
}
