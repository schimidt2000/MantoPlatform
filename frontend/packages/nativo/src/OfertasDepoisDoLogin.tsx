import { useState } from "react";
import { OfertaDaEntradaDireta } from "./OfertaDaEntradaDireta";
import { OfertaDosAvisos } from "./OfertaDosAvisos";

/** Tempo para a folha anterior terminar de descer antes de a próxima subir. */
const ENTRE_AS_FOLHAS_MS = 400;

/**
 * As ofertas do aplicativo depois do login (feature 386), uma folha por vez: primeiro a entrada
 * pelo rosto ou digital, depois os avisos. Cada uma decide sozinha se cabe; no navegador, nenhuma
 * aparece. Fica no shell de cada lado (Sistema e Portal).
 */
export function OfertasDepoisDoLogin() {
  const [vez, setVez] = useState<"entrada" | "avisos">("entrada");

  if (vez === "avisos") return <OfertaDosAvisos />;
  return (
    <OfertaDaEntradaDireta
      aoTerminar={() => window.setTimeout(() => setVez("avisos"), ENTRE_AS_FOLHAS_MS)}
    />
  );
}
