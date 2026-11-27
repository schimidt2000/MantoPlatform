import { useEffect, useState } from "react";
import { Navigate, useLocation, useSearchParams } from "react-router-dom";
import { Card, Input, PageHeader } from "@manto/ui";
import { FiltrosDeLicenca, LicencaDosTemas } from "../components/catalogo/LicencaDosTemas";
import type { LiberadoAnuncio, LicencaOrigem } from "../lib/marketing";
import { useCurrentUser } from "../lib/useAuth";

/**
 * Temas e licença para quem é só do Marketing (features 345 e 365).
 *
 * A licença passou a morar no gerenciador do catálogo: quem é Superadmin é levado para lá (um lugar
 * só para cuidar do produto e da licença). O gerenciador é só do Superadmin, então quem é do
 * Marketing continua com esta tela — a mesma lista, sem as ações de produto.
 */
export function MarketingTemasPage() {
  const [params, setParams] = useSearchParams();
  const location = useLocation();
  const user = useCurrentUser().data;
  const q = params.get("q") ?? "";
  const filtros = {
    // `origem`/`liberado` eram os nomes desta tela até a 365; link antigo continua valendo.
    licenca: (params.get("licenca") ?? params.get("origem") ?? "") as LicencaOrigem | "",
    anuncio: (params.get("anuncio") ?? params.get("liberado") ?? "") as LiberadoAnuncio | "",
    sugestao: params.get("sugestao") === "1",
  };
  const pagina = Math.max(1, Number(params.get("pagina")) || 1);

  // A busca só vai ao servidor quando a pessoa para de digitar (antes era uma requisição por tecla).
  const [buscaComPausa, setBuscaComPausa] = useState(() => q.trim());
  useEffect(() => {
    const t = setTimeout(() => setBuscaComPausa(q.trim()), 300);
    return () => clearTimeout(t);
  }, [q]);

  function setFiltro(chave: string, valor: string | null) {
    setParams(
      (atual) => {
        const proximo = new URLSearchParams(atual);
        if (valor) proximo.set(chave, valor);
        else proximo.delete(chave);
        if (chave === "licenca") proximo.delete("origem");
        if (chave === "anuncio") proximo.delete("liberado");
        if (chave !== "pagina") proximo.delete("pagina");
        return proximo;
      },
      { replace: true, state: location.state },
    );
  }

  // "Ver como" conta: o Superadmin simulando o Marketing vê o que o Marketing vê.
  const papeis = user ? (user.impersonating ? [user.impersonating] : user.roles) : [];
  if (papeis.includes("SUPERADMIN")) {
    const destino = new URLSearchParams(params);
    destino.set("visao", "licenca");
    for (const [antigo, novo] of [["origem", "licenca"], ["liberado", "anuncio"]] as const) {
      const valor = destino.get(antigo);
      if (valor && !destino.get(novo)) destino.set(novo, valor);
      destino.delete(antigo);
    }
    return <Navigate to={`/admin/catalogo?${destino.toString()}`} replace />;
  }

  return (
    <div className="w-full px-4 py-6 sm:px-8">
      <PageHeader
        title="Temas e licença"
        subtitle="O que pode ir para anúncio. Licenciado só vai se o Superadmin liberar; não classificado nunca vai."
      />
      <Card className="mb-3 flex flex-wrap items-center gap-2 px-4 py-3">
        <Input
          type="search"
          aria-label="Buscar tema"
          placeholder="🔍 Buscar tema…"
          className="h-9 w-full sm:w-64"
          value={q}
          onChange={(e) => setFiltro("q", e.target.value || null)}
        />
        <FiltrosDeLicenca valor={filtros} onChange={setFiltro} />
      </Card>
      <LicencaDosTemas
        q={buscaComPausa}
        filtros={filtros}
        pagina={pagina}
        onPagina={(n) => setFiltro("pagina", n > 1 ? String(n) : null)}
      />
    </div>
  );
}
