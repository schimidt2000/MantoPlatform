import type { PointerEvent as ReactPointerEvent, ReactNode } from "react";
import * as DialogPrimitive from "@radix-ui/react-dialog";
import { AnimatePresence, motion, useDragControls, useReducedMotion } from "framer-motion";
import { cn } from "../lib/cn";

export interface FolhaDeBaixoProps {
  aberta: boolean;
  onFechar: () => void;
  /** Lido só pelo leitor de tela (o Radix exige um título no diálogo). */
  titulo: string;
  children: ReactNode;
  className?: string;
  /**
   * Cor da alça. O padrão é para fundo escuro (o menu); folha de fundo claro passa a sua
   * (feature 386), senão a alça some.
   */
  alcaClassName?: string;
}

// Quanto arrastar (px) ou com que pressa (px/s) para a folha fechar sozinha.
const ARRASTE_FECHA = 120;
const VELOCIDADE_FECHA = 500;

/**
 * Folha que sobe do pé da tela (feature 385): o "Mais" da barra do celular. Sobre o Radix Dialog,
 * que já dá o foco preso, o Esc, o toque fora e o `aria-modal`. Fecha também arrastando a alça
 * para baixo. Só a alça arrasta: arrastar o corpo brigaria com a rolagem da lista.
 */
function FolhaDeBaixo({
  aberta,
  onFechar,
  titulo,
  children,
  className,
  alcaClassName = "bg-white/30",
}: FolhaDeBaixoProps) {
  const reduceMotion = useReducedMotion();
  const arraste = useDragControls();
  const duracao = reduceMotion ? 0 : 0.25;

  return (
    <DialogPrimitive.Root open={aberta} onOpenChange={(aberto) => !aberto && onFechar()}>
      <AnimatePresence>
        {aberta && (
          <DialogPrimitive.Portal forceMount>
            <DialogPrimitive.Overlay asChild forceMount>
              {/* Véu escuro nos dois temas: é sombra, não superfície (mesma regra do Dialog). */}
              <motion.div
                className="fixed inset-0 z-40 bg-black/50"
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                exit={{ opacity: 0 }}
                transition={{ duration: duracao }}
              />
            </DialogPrimitive.Overlay>
            <DialogPrimitive.Content asChild forceMount aria-describedby={undefined}>
              <motion.div
                className={cn(
                  "fixed inset-x-0 bottom-0 z-50 flex max-h-[85dvh] flex-col rounded-t-2xl pb-[env(safe-area-inset-bottom)] pl-[env(safe-area-inset-left)] pr-[env(safe-area-inset-right)] shadow-2xl focus:outline-none",
                  className,
                )}
                initial={{ y: reduceMotion ? 0 : "100%" }}
                animate={{ y: 0 }}
                exit={{ y: reduceMotion ? 0 : "100%", opacity: reduceMotion ? 0 : 1 }}
                transition={{ duration: duracao, ease: "easeOut" }}
                drag="y"
                dragControls={arraste}
                dragListener={false}
                dragConstraints={{ top: 0, bottom: 0 }}
                dragElastic={{ top: 0, bottom: 0.6 }}
                onDragEnd={(_, info) => {
                  if (info.offset.y > ARRASTE_FECHA || info.velocity.y > VELOCIDADE_FECHA) onFechar();
                }}
              >
                <DialogPrimitive.Title className="sr-only">{titulo}</DialogPrimitive.Title>
                <div
                  aria-hidden
                  className="flex shrink-0 cursor-grab touch-none justify-center py-2.5"
                  onPointerDown={(event: ReactPointerEvent) => arraste.start(event)}
                >
                  <span className={cn("h-1.5 w-10 rounded-full", alcaClassName)} />
                </div>
                {children}
              </motion.div>
            </DialogPrimitive.Content>
          </DialogPrimitive.Portal>
        )}
      </AnimatePresence>
    </DialogPrimitive.Root>
  );
}

export { FolhaDeBaixo };
