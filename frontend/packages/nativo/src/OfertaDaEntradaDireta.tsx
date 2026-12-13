import { useEffect, useState } from "react";
import { Fingerprint } from "lucide-react";
import { Button, FolhaDeBaixo } from "@manto/ui";
import { noApp } from "./ambiente";
import {
  deveOferecerEntradaDireta,
  dispensarOferta,
  ligarEntradaDireta,
  type ResultadoDeLigar,
} from "./entrada";

type Estado = "parada" | "ligando" | "ligada" | Exclude<ResultadoDeLigar, "ligada" | "cancelado">;

/** Texto neutro: a mesma oferta serve à equipe e ao artista. */
const RECADO: Record<Exclude<Estado, "parada" | "ligando" | "ligada">, string> = {
  sem_senha_recente: "Para ligar, saia do aplicativo e entre com a sua senha.",
  indisponivel: "Este celular não tem rosto nem digital cadastrados.",
  falhou: "Não foi possível ligar a entrada pelo rosto ou digital. Tente novamente.",
};

/**
 * Oferta da entrada direta, uma vez por login com senha feito no aplicativo. Sobe sozinha quando
 * cabe (celular com biometria, oferta ainda não respondida, senha digitada há pouco) e não
 * aparece no navegador. Fechar a folha conta como "Agora não".
 */
export function OfertaDaEntradaDireta() {
  const [aberta, setAberta] = useState(false);
  const [estado, setEstado] = useState<Estado>("parada");

  useEffect(() => {
    if (!noApp()) return;
    let vivo = true;
    void deveOferecerEntradaDireta().then((oferecer) => {
      if (vivo && oferecer) setAberta(true);
    });
    return () => {
      vivo = false;
    };
  }, []);

  const fechar = () => {
    setAberta(false);
    if (estado !== "ligada") void dispensarOferta();
  };

  const ligar = () => {
    setEstado("ligando");
    void ligarEntradaDireta().then((resultado) => {
      setEstado(resultado === "cancelado" ? "parada" : resultado);
    });
  };

  const ligada = estado === "ligada";
  const recado = estado in RECADO ? RECADO[estado as keyof typeof RECADO] : null;

  return (
    <FolhaDeBaixo
      aberta={aberta}
      onFechar={fechar}
      titulo="Entrada pelo rosto ou digital"
      className="bg-panel text-ink"
      alcaClassName="bg-line-strong"
    >
      <div className="flex flex-col items-center gap-4 px-6 pb-6 pt-2 text-center">
        <div
          aria-hidden="true"
          className="flex h-14 w-14 items-center justify-center rounded-full bg-accent-soft text-accent"
        >
          <Fingerprint className="h-7 w-7" />
        </div>
        <div className="space-y-2">
          <h2 className="text-lg font-semibold">
            {ligada ? "Entrada pelo rosto ou digital ligada" : "Entrar com o rosto ou a digital"}
          </h2>
          <p className="text-sm text-muted">
            {ligada
              ? "Nas próximas vezes, o aplicativo abre depois de confirmar o rosto ou a digital deste celular."
              : "Nas próximas vezes, o aplicativo abre sem pedir a senha: basta confirmar o rosto ou a digital deste celular. A senha continua valendo."}
          </p>
        </div>

        {recado && (
          <p className="w-full rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
            {recado}
          </p>
        )}

        <div className="flex w-full flex-col gap-2">
          {ligada ? (
            <Button size="lg" onClick={fechar}>
              Fechar
            </Button>
          ) : (
            <>
              <Button size="lg" onClick={ligar} loading={estado === "ligando"}>
                Ligar
              </Button>
              <Button size="lg" variant="ghost" onClick={fechar} disabled={estado === "ligando"}>
                Agora não
              </Button>
            </>
          )}
        </div>
      </div>
    </FolhaDeBaixo>
  );
}
