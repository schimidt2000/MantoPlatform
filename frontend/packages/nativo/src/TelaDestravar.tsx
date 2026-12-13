import { useCallback, useEffect, useState } from "react";
import { motion, useReducedMotion } from "framer-motion";
import { Fingerprint } from "lucide-react";
import { Button } from "@manto/ui";
import type { Lado } from "./ambiente";
import { aposLogin } from "./aparelho";
import { desistirDaEntradaDireta, destravar } from "./entrada";

export interface TelaDestravarProps {
  /** O lado desta tela. Se a sessão aberta for do outro lado, o aplicativo troca de endereço. */
  lado: Lado;
  /** Sessão aberta: recebe o perfil (o mesmo corpo do `/me` do lado). */
  aoEntrar: (perfil: unknown) => void;
  /** Este celular não tem mais entrada direta e a sessão foi encerrada: mostrar o login. */
  aoPedirSenha: () => void;
}

type Estado = "pedindo" | "cancelado" | "bloqueado" | "rede" | "servidor" | "senha_sem_rede";

/** Endereço de cada lado no mesmo host (`frontend/server.js`). */
const ENDERECO_DO_LADO: Record<Lado, string> = { sistema: "/", portal: "/portal/" };

/** Texto neutro: a mesma tela serve à equipe e ao artista. */
const RECADO: Record<Exclude<Estado, "pedindo">, string> = {
  cancelado: "A confirmação foi cancelada.",
  bloqueado:
    "O celular bloqueou o rosto e a digital por excesso de tentativas. Aguarde um instante ou entre com a senha.",
  rede: "Sem conexão. Confira a internet do celular e tente novamente.",
  servidor: "Não foi possível entrar agora. Tente novamente em instantes.",
  senha_sem_rede: "Sem conexão. Para entrar com a senha, o celular precisa de internet.",
};

/**
 * Tela que o aplicativo mostra antes das rotas quando a entrada direta está ligada: pede o rosto
 * ou a digital e abre a sessão. Nunca fica sem saída: todo erro oferece "Tentar novamente" e
 * "Entrar com a senha".
 */
export function TelaDestravar({ lado, aoEntrar, aoPedirSenha }: TelaDestravarProps) {
  const [estado, setEstado] = useState<Estado>("pedindo");
  const [saindo, setSaindo] = useState(false);
  const reduzirMovimento = useReducedMotion();

  const tentar = useCallback(() => {
    setEstado("pedindo");
    void destravar().then((resultado) => {
      switch (resultado.tipo) {
        case "entrou":
          if (resultado.lado !== lado) {
            // O celular lembrava o lado errado: corrige e abre o lado da conta.
            void aposLogin(resultado.lado).then(() =>
              window.location.replace(ENDERECO_DO_LADO[resultado.lado]),
            );
            return;
          }
          aoEntrar(resultado.perfil);
          return;
        case "senha":
          aoPedirSenha();
          return;
        case "tentar_de_novo":
          setEstado(resultado.motivo);
          return;
        default:
          setEstado(resultado.tipo);
      }
    });
  }, [lado, aoEntrar, aoPedirSenha]);

  // Só na montagem: `tentar` muda de identidade quando a tela de cima redesenha, e cada mudança
  // pediria o rosto ou a digital outra vez.
  // eslint-disable-next-line react-hooks/exhaustive-deps
  useEffect(tentar, []);

  const entrarComASenha = () => {
    setSaindo(true);
    void desistirDaEntradaDireta().then((encerrou) => {
      setSaindo(false);
      if (encerrou) aoPedirSenha();
      else setEstado("senha_sem_rede");
    });
  };

  const pedindo = estado === "pedindo";

  return (
    <main className="fixed inset-0 z-[100] flex flex-col items-center justify-center gap-6 bg-bg px-6 pb-[max(1.5rem,env(safe-area-inset-bottom))] pt-[max(1.5rem,env(safe-area-inset-top))] text-center">
      <motion.div
        aria-hidden="true"
        className="flex h-20 w-20 items-center justify-center rounded-full bg-accent-soft text-accent"
        animate={pedindo && !reduzirMovimento ? { scale: [1, 1.06, 1] } : { scale: 1 }}
        transition={pedindo && !reduzirMovimento ? { duration: 1.6, repeat: Infinity } : { duration: 0 }}
      >
        <Fingerprint className="h-10 w-10" />
      </motion.div>

      <div className="max-w-xs space-y-2">
        <h1 className="text-xl font-semibold text-ink">Confirme para entrar</h1>
        <p className="text-sm text-muted" role="status" aria-live="polite">
          {pedindo ? "Use o rosto ou a digital deste celular." : RECADO[estado]}
        </p>
      </div>

      {!pedindo && (
        <div className="flex w-full max-w-xs flex-col gap-2">
          <Button size="lg" onClick={tentar} disabled={saindo}>
            Tentar novamente
          </Button>
          <Button size="lg" variant="ghost" onClick={entrarComASenha} loading={saindo}>
            Entrar com a senha
          </Button>
        </div>
      )}
    </main>
  );
}
