import { useEffect, useState } from "react";
import { Fingerprint } from "lucide-react";
import { cn } from "@manto/ui";
import { noApp } from "./ambiente";
import {
  aoMudarEntradaDireta,
  desligarEntradaDireta,
  ligarEntradaDireta,
  situacaoDaEntradaDireta,
  type SituacaoDaEntradaDireta,
} from "./entrada";
import { RECADO_DE_LIGAR } from "./recados";

export interface InterruptorDaEntradaDiretaProps {
  className?: string;
  /**
   * Superfície onde o interruptor está apoiado, como no `ThemeSwitch`: `escuro` (padrão) para o
   * menu do Sistema, que é escuro nos dois temas; `claro` para um painel que inverte com o tema.
   */
  tom?: "escuro" | "claro";
}

const TOM_CLASSES: Record<"escuro" | "claro", string> = {
  escuro:
    "text-white/70 hover:bg-white/5 hover:text-white focus-visible:ring-sidebar-accent focus-visible:ring-offset-sidebar-bg",
  claro:
    "text-ink hover:bg-surface-2 focus-visible:ring-ring focus-visible:ring-offset-panel",
};

/**
 * Liga e desliga a entrada pelo rosto ou digital deste celular, depois da oferta do login.
 *
 * Só existe dentro do aplicativo e num celular com biometria: no navegador não desenha nada.
 * Desligar não encerra a sessão; ligar pede o rosto ou a digital e exige uma senha digitada há
 * pouco (regra do servidor).
 */
export function InterruptorDaEntradaDireta({
  className,
  tom = "escuro",
}: InterruptorDaEntradaDiretaProps) {
  const [situacao, setSituacao] = useState<SituacaoDaEntradaDireta | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [recado, setRecado] = useState<string | null>(null);

  useEffect(() => {
    if (!noApp()) return;
    let vivo = true;
    const ler = () =>
      void situacaoDaEntradaDireta().then((lida) => {
        if (vivo) setSituacao(lida);
      });
    ler();
    const desligar = aoMudarEntradaDireta(ler);
    return () => {
      vivo = false;
      desligar();
    };
  }, []);

  if (!situacao?.disponivel) return null;
  const ligada = situacao.ligada;

  const alternar = () => {
    setOcupado(true);
    setRecado(null);
    const feito = ligada
      ? desligarEntradaDireta()
      : ligarEntradaDireta().then((resultado) => {
          if (resultado !== "ligada" && resultado !== "cancelado") {
            setRecado(RECADO_DE_LIGAR[resultado]);
          }
        });
    void feito.finally(() => setOcupado(false));
  };

  return (
    <div className={className}>
      <button
        type="button"
        role="switch"
        aria-checked={ligada}
        aria-label="Entrada pelo rosto ou digital"
        disabled={ocupado}
        onClick={alternar}
        className={cn(
          "flex min-h-[44px] w-full items-center rounded-md px-2 py-2 text-left text-sm font-medium transition-colors disabled:opacity-60",
          // No painel claro a linha acompanha as vizinhas (ícone de 20 px na cor de destaque).
          tom === "escuro" ? "gap-2.5" : "gap-3",
          "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2",
          TOM_CLASSES[tom],
        )}
      >
        <Fingerprint
          aria-hidden
          className={cn("shrink-0", tom === "escuro" ? "h-4 w-4" : "h-5 w-5 text-accent")}
        />
        <span className="flex-1">Entrada pelo rosto ou digital</span>
        <span
          aria-hidden
          className={cn(
            "relative h-5 w-9 shrink-0 rounded-full transition-colors",
            ligada
              ? tom === "escuro"
                ? "bg-sidebar-accent"
                : "bg-accent"
              : tom === "escuro"
                ? "bg-white/25"
                : "bg-line-strong",
          )}
        >
          <span
            className={cn(
              "absolute top-0.5 h-4 w-4 rounded-full transition-[left] duration-200 motion-reduce:transition-none",
              ligada ? "left-[18px]" : "left-0.5",
              ligada
                ? tom === "escuro"
                  ? "bg-sidebar-bg"
                  : "bg-on-color"
                : tom === "escuro"
                  ? "bg-white"
                  : "bg-panel",
            )}
          />
        </span>
      </button>
      {recado && (
        <p
          role="alert"
          className={cn("px-2 pb-1 text-xs", tom === "escuro" ? "text-white/80" : "text-red")}
        >
          {recado}
        </p>
      )}
    </div>
  );
}
