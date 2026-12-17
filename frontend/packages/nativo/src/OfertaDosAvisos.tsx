import { useEffect, useState } from "react";
import { Bell } from "lucide-react";
import { Button, FolhaDeBaixo } from "@manto/ui";
import {
  AvisosRecusados,
  dispensarOfertaDosAvisos,
  ligarAvisos,
  ofertaDosAvisos,
  type AvisoPara,
} from "./avisos";

type Estado = "parada" | "ligando" | "ligados" | "falhou";

const RECADO_DE_FALHA = "Não foi possível ligar os avisos. Tente novamente.";

/** O que chega ao celular, pelo que a pessoa recebe. O artista nunca recebe aviso da equipe. */
function oQueChega(para: AvisoPara[]): string {
  if (para.includes("portal")) return "os convites e as mudanças na sua agenda";
  const partes: string[] = [];
  if (para.includes("conversas")) partes.push("as mensagens das clientes");
  if (para.includes("ponto")) partes.push("os lembretes do ponto");
  return partes.join(" e ");
}

/**
 * Oferta dos avisos depois do login no aplicativo (feature 386, FR-027): explica para que servem e
 * só no "Ligar" o celular pede a permissão. Uma vez por conta neste celular; recusar aqui ou no
 * pedido do celular não impede nada, e a pessoa liga depois pelo interruptor. Não aparece no
 * navegador nem para quem não recebe aviso nenhum.
 */
export function OfertaDosAvisos() {
  const [para, setPara] = useState<AvisoPara[] | null>(null);
  const [aberta, setAberta] = useState(false);
  const [estado, setEstado] = useState<Estado>("parada");

  useEffect(() => {
    let vivo = true;
    void ofertaDosAvisos().then((lido) => {
      if (!vivo || !lido) return;
      setPara(lido);
      setAberta(true);
    });
    return () => {
      vivo = false;
    };
  }, []);

  const fechar = () => {
    setAberta(false);
    void dispensarOfertaDosAvisos();
  };

  const ligar = () => {
    setEstado("ligando");
    ligarAvisos().then(
      (resultado) => {
        if (resultado !== "ativo") {
          setEstado("falhou");
          return;
        }
        setEstado("ligados");
        void dispensarOfertaDosAvisos();
      },
      (erro: unknown) => {
        // Quem recusou no pedido do celular já respondeu: a folha fecha sem recado.
        if (erro instanceof AvisosRecusados) fechar();
        else setEstado("falhou");
      },
    );
  };

  if (!para) return null;
  const ligados = estado === "ligados";

  return (
    <FolhaDeBaixo
      aberta={aberta}
      onFechar={fechar}
      titulo="Avisos no celular"
      className="bg-panel text-ink"
      alcaClassName="bg-line-strong"
    >
      <div className="flex flex-col items-center gap-4 px-6 pb-6 pt-2 text-center">
        <div
          aria-hidden="true"
          className="flex h-14 w-14 items-center justify-center rounded-full bg-accent-soft text-accent"
        >
          <Bell className="h-7 w-7" />
        </div>
        <div className="space-y-2">
          <h2 className="text-lg font-semibold">{ligados ? "Avisos ligados" : "Avisos no celular"}</h2>
          <p className="text-sm text-muted">
            {ligados
              ? "Os avisos chegam a este celular enquanto você estiver nesta conta."
              : `Receba no celular ${oQueChega(para)}, mesmo com o aplicativo fechado. Ao tocar em "Ligar", o celular pede a sua permissão.`}
          </p>
        </div>

        {estado === "falhou" && (
          <p className="w-full rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
            {RECADO_DE_FALHA}
          </p>
        )}

        <div className="flex w-full flex-col gap-2">
          {ligados ? (
            <Button size="lg" onClick={() => setAberta(false)}>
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
