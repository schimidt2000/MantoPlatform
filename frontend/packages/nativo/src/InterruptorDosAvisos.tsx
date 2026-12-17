import { useEffect, useState } from "react";
import { Bell } from "lucide-react";
import { cn } from "@manto/ui";
import {
  AvisosRecusados,
  avisosNoApp,
  desligarAvisos,
  estadoDosAvisosNoApp,
  ligarAvisos,
  type EstadoDosAvisosNoApp,
} from "./avisos";

export interface InterruptorDosAvisosProps {
  /** O que os avisos trazem, abaixo do nome (cada lado diz o seu). */
  descricao: string;
  className?: string;
}

const RECADO_BLOQUEADO =
  "As notificações do aplicativo estão bloqueadas. Libere nos ajustes do celular e tente novamente.";
const RECADO_DE_FALHA = "Não foi possível alterar os avisos. Tente novamente.";

/**
 * Liga e desliga os avisos deste celular para a conta logada (feature 386, Entrega 2), num painel
 * claro como o de "Minha conta" do Portal.
 *
 * Só existe dentro do aplicativo e com o servidor pronto para avisos: no navegador, ou sem a
 * credencial do serviço no servidor, não desenha nada.
 */
export function InterruptorDosAvisos({ descricao, className }: InterruptorDosAvisosProps) {
  const [estado, setEstado] = useState<EstadoDosAvisosNoApp | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [recado, setRecado] = useState<string | null>(null);

  useEffect(() => {
    if (!avisosNoApp()) return;
    let vivo = true;
    void estadoDosAvisosNoApp().then(
      (lido) => {
        if (vivo) setEstado(lido);
      },
      () => undefined,
    );
    return () => {
      vivo = false;
    };
  }, []);

  if (estado === null || estado === "sem_suporte" || estado === "desligado") return null;
  const ligado = estado === "ativo";
  const bloqueado = estado === "negado";

  const alternar = () => {
    setOcupado(true);
    setRecado(null);
    // `ligarAvisos` pede a permissão logo de saída, ainda no toque: o iPhone recusa o pedido feito
    // depois de outra espera.
    const feito = ligado
      ? desligarAvisos().then(() => setEstado("inativo"))
      : ligarAvisos().then(setEstado);
    void feito
      .catch((erro: unknown) => {
        if (erro instanceof AvisosRecusados) setEstado("negado");
        else setRecado(RECADO_DE_FALHA);
      })
      .finally(() => setOcupado(false));
  };

  return (
    <div className={className}>
      <button
        type="button"
        role="switch"
        aria-checked={ligado}
        aria-label="Avisos neste celular"
        disabled={ocupado || bloqueado}
        onClick={alternar}
        className={cn(
          "flex min-h-[44px] w-full items-center gap-3 rounded-md px-2 py-2 text-left text-ink transition-colors",
          "hover:bg-surface-2 disabled:opacity-60",
          "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-panel",
        )}
      >
        <Bell aria-hidden className="h-5 w-5 shrink-0 text-accent" />
        <span className="min-w-0 flex-1">
          <span className="block text-sm font-medium">Avisos neste celular</span>
          <span className="block text-sm text-muted">{descricao}</span>
        </span>
        <span
          aria-hidden
          className={cn(
            "relative h-5 w-9 shrink-0 rounded-full transition-colors",
            ligado ? "bg-accent" : "bg-line-strong",
          )}
        >
          <span
            className={cn(
              "absolute top-0.5 h-4 w-4 rounded-full transition-[left] duration-200 motion-reduce:transition-none",
              ligado ? "left-[18px] bg-on-color" : "left-0.5 bg-panel",
            )}
          />
        </span>
      </button>
      {(bloqueado || recado) && (
        <p role="alert" className="px-2 pb-1 text-xs text-red">
          {bloqueado ? RECADO_BLOQUEADO : recado}
        </p>
      )}
    </div>
  );
}
