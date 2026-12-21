import { Link } from "react-router-dom";
import { COR_DA_FOLGA, foraNoDia, rotuloDaFolga, useFolgas } from "../lib/folgas";

/**
 * "Fora hoje" no topo da visão Dia (feature 396): quem está de férias, de folga ou ausente naquele
 * dia, e o dia sem expediente. Só o Superadmin pede; sem ninguém fora, não ocupa espaço.
 */
export function ForaHoje({ date, ligado }: { date: string; ligado: boolean }) {
  const query = useFolgas(date, date, ligado);
  const fora = foraNoDia(query.data?.folgas ?? [], date);
  if (!ligado || fora.length === 0) return null;

  return (
    <section
      className="mb-4 flex flex-wrap items-center gap-2 rounded-lg border border-line bg-panel px-3 py-2"
      aria-label="Fora hoje"
    >
      <h2 className="text-xs font-semibold text-muted">Fora hoje:</h2>
      {fora.map((folga) => {
        const classe = `inline-flex min-h-8 items-center rounded px-2 text-xs font-medium ${COR_DA_FOLGA[folga.tipo]}`;
        const chave = `${folga.tipo}-${folga.pessoa?.id ?? "equipe"}-${folga.inicio}`;
        return folga.pessoa ? (
          <Link key={chave} to={`/rh/pessoas/${folga.pessoa.id}`} className={`${classe} hover:opacity-80`}>
            {rotuloDaFolga(folga)}
          </Link>
        ) : (
          <span key={chave} className={classe}>
            {rotuloDaFolga(folga)}
          </span>
        );
      })}
    </section>
  );
}
