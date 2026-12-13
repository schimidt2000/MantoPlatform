import { type ReactNode } from "react";
import { Navigate } from "react-router-dom";
import { Button, Skeleton } from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import { useCurrentUser } from "../lib/useAuth";

/** Guarda de rota: redireciona para /login quando não há sessão válida. */
export function RequireAuth({ children }: { children: ReactNode }) {
  const { data: user, isLoading, isError, error, refetch, isFetching } = useCurrentUser();

  if (isLoading) {
    return (
      <div className="mx-auto max-w-2xl space-y-4 p-6">
        <Skeleton className="h-8 w-1/3" />
        <Skeleton className="h-40 w-full" />
      </div>
    );
  }

  // Erro de rede ou de servidor não é "deslogado" (feature 386): mandar para o login quem só
  // está sem sinal faz a pessoa digitar a senha à toa. Com o usuário ainda em cache a tela segue;
  // sem ele, oferece tentar de novo. O 401 continua virando `null` e caindo no login abaixo.
  if (isError && !user) {
    const semRede = !(error instanceof ApiRequestError);
    return (
      <div className="flex min-h-screen items-center justify-center bg-bg p-6">
        <div className="w-full max-w-sm space-y-4 text-center" role="alert">
          <h1 className="text-lg font-semibold text-ink">
            {semRede ? "Sem conexão" : "Não foi possível carregar"}
          </h1>
          <p className="text-sm text-muted">
            {semRede
              ? "Confira a internet e tente novamente."
              : "O sistema não respondeu. Tente novamente em instantes."}
          </p>
          <Button onClick={() => void refetch()} loading={isFetching} className="w-full">
            Tentar novamente
          </Button>
        </div>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
}
