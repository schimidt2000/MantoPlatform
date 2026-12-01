import { Link } from "react-router-dom";
import { Skeleton } from "@manto/ui";
import { useMeuPonto } from "../../lib/ponto";
import { BaterPontoCard } from "./BaterPontoCard";

/**
 * O ponto no topo do Início, só para quem tem jornada: abrir o sistema e bater leva um toque. Sem
 * este cartão o caminho seria abrir o menu, tocar em "Meu ponto" e só então bater.
 */
export function PontoNoInicio() {
  const ponto = useMeuPonto();
  if (ponto.isLoading) return <Skeleton className="mb-4 h-32 w-full max-w-xl" />;
  // Falha aqui não ocupa o Início: a tela "Meu ponto" mostra o erro e o que fazer.
  if (!ponto.data) return null;
  return (
    <div className="mb-4 max-w-xl space-y-1">
      <BaterPontoCard ponto={ponto.data} />
      <Link to="/ponto" className="inline-flex min-h-11 items-center px-1 text-sm text-accent underline">
        Ver meu ponto
      </Link>
    </div>
  );
}
