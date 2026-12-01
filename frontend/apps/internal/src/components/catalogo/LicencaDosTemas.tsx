import { useRef, useState } from "react";
import { AvatarThumb, Badge, Button, Card, Skeleton } from "@manto/ui";
import { ApiRequestError, assetUrl } from "@manto/api-client";
import {
  LIBERADO_LABELS,
  LICENCA_ORIGEM_LABELS,
  useConfirmarSugestoes,
  useMarcarLicenca,
  useTemasLicenca,
  type LiberadoAnuncio,
  type LicencaOrigem,
  type TemaLicenca,
} from "../../lib/marketing";

const SELECT = "h-9 rounded-md border border-line bg-panel px-2 text-sm text-ink";

export interface FiltrosDeLicencaValor {
  licenca: LicencaOrigem | "";
  anuncio: LiberadoAnuncio | "";
  sugestao: boolean;
}

/** Os três filtros de licença — os mesmos no gerenciador do catálogo e na tela do Marketing. */
export function FiltrosDeLicenca({
  valor,
  onChange,
}: {
  valor: FiltrosDeLicencaValor;
  onChange: (chave: "licenca" | "anuncio" | "sugestao", valor: string | null) => void;
}) {
  return (
    <>
      <select
        aria-label="Filtrar por licença"
        className={SELECT}
        value={valor.licenca}
        onChange={(e) => onChange("licenca", e.target.value || null)}
      >
        <option value="">Toda licença</option>
        {(Object.keys(LICENCA_ORIGEM_LABELS) as LicencaOrigem[]).map((o) => (
          <option key={o} value={o}>
            {LICENCA_ORIGEM_LABELS[o]}
          </option>
        ))}
      </select>
      <select
        aria-label="Filtrar por liberado para anúncio"
        className={SELECT}
        value={valor.anuncio}
        onChange={(e) => onChange("anuncio", e.target.value || null)}
      >
        <option value="">Anúncio: todos</option>
        {(Object.keys(LIBERADO_LABELS) as LiberadoAnuncio[]).map((o) => (
          <option key={o} value={o}>
            {LIBERADO_LABELS[o]}
          </option>
        ))}
      </select>
      <label className="flex h-9 items-center gap-1.5 text-sm text-ink">
        <input
          type="checkbox"
          className="h-4 w-4 accent-accent"
          checked={valor.sugestao}
          onChange={(e) => onChange("sugestao", e.target.checked ? "1" : null)}
        />
        Só com sugestão
      </label>
    </>
  );
}

const LIBERADO_TONE: Record<LiberadoAnuncio, "green" | "red" | "neutral"> = {
  sim: "green",
  nao: "red",
  nao_decidido: "neutral",
};

function LinhaTema({
  tema,
  podeLiberarLicenciado,
  marcado,
  onMarcar,
}: {
  tema: TemaLicenca;
  podeLiberarLicenciado: boolean;
  marcado: boolean;
  onMarcar: (marcado: boolean) => void;
}) {
  const marcar = useMarcarLicenca();
  const erro =
    marcar.error instanceof ApiRequestError ? marcar.error.message : marcar.error ? "Não foi possível salvar." : null;
  // Liberar licenciado é do Superadmin (o servidor recusa os outros com 403) — a tela nem oferece.
  const podeLiberar = tema.licenca_origem !== "nao_classificado" && (tema.licenca_origem === "autoral" || podeLiberarLicenciado);

  return (
    <li className="flex flex-col gap-2 py-2.5 sm:flex-row sm:items-center sm:gap-3">
      <div className="flex min-w-0 flex-1 items-center gap-3">
      {tema.licenca_sugestao ? (
        <input
          type="checkbox"
          className="h-4 w-4 accent-accent"
          aria-label={`Selecionar ${tema.name}`}
          checked={marcado}
          onChange={(e) => onMarcar(e.target.checked)}
        />
      ) : (
        <span className="w-4" aria-hidden />
      )}
      <AvatarThumb src={assetUrl(tema.cover_url)} name={tema.name} shape="square" size="md" fallbackIcon="🎭" />
      <div className="min-w-0 flex-1">
        <p className="truncate text-sm font-medium text-ink">{tema.name}</p>
        {tema.licenca_sugestao && (
          <p className="text-xs text-muted">
            Sugestão da rotina: <strong className="text-ink">{LICENCA_ORIGEM_LABELS[tema.licenca_sugestao]}</strong>
            {tema.licenca_sugestao_motivo ? ` — ${tema.licenca_sugestao_motivo}` : ""}
          </p>
        )}
        {erro && (
          <p className="text-xs text-red" role="alert">
            {erro}
          </p>
        )}
      </div>
      </div>
      <div className="flex flex-wrap items-center gap-2 pl-7 sm:pl-0">
      {/* 345c: botão em vez de lista — classificar centenas de temas pede um toque por tema, não dois. */}
      <div role="group" aria-label={`Origem de ${tema.name}`} className="flex flex-wrap gap-1">
        {(Object.keys(LICENCA_ORIGEM_LABELS) as LicencaOrigem[]).map((o) => {
          const atual = tema.licenca_origem === o;
          // "Não classificado" é o estado de partida: só aparece como botão para desfazer uma marcação.
          if (o === "nao_classificado" && atual) return null;
          return (
            <Button
              key={o}
              type="button"
              size="sm"
              variant={atual ? "default" : "outline"}
              aria-pressed={atual}
              disabled={marcar.isPending}
              onClick={() => {
                if (!atual) marcar.mutate({ id: tema.id, input: { licenca_origem: o } });
              }}
            >
              {LICENCA_ORIGEM_LABELS[o]}
            </Button>
          );
        })}
      </div>
      <Badge tone={LIBERADO_TONE[tema.liberado_anuncio]}>{LIBERADO_LABELS[tema.liberado_anuncio]}</Badge>
      {tema.liberado_anuncio === "sim" ? (
        <Button
          type="button"
          size="sm"
          variant="outline"
          disabled={marcar.isPending}
          onClick={() => marcar.mutate({ id: tema.id, input: { liberado_anuncio: "nao" } })}
        >
          Tirar do anúncio
        </Button>
      ) : (
        podeLiberar && (
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={marcar.isPending}
            onClick={() => marcar.mutate({ id: tema.id, input: { liberado_anuncio: "sim" } })}
          >
            Liberar para anúncio
          </Button>
        )
      )}
      </div>
    </li>
  );
}

/**
 * Lista de licença dos temas: o que pode ir para anúncio (features 345 e 365).
 *
 * Duas marcações por tema — a origem (autoral ou licenciado) e o "liberado para anúncio". O
 * autoral confirmado já sai liberado; o licenciado sai não liberado e só o Superadmin libera caso a
 * caso. Tema não classificado nunca vai para anúncio (risco jurídico).
 *
 * Não tem filtros próprios: quem hospeda (o gerenciador do catálogo ou a tela do Marketing) manda a
 * busca já com a pausa e os filtros, e cuida do endereço. Assim a mesma lista serve às duas telas.
 */
export function LicencaDosTemas({
  q,
  filtros,
  pagina,
  onPagina,
}: {
  q: string;
  filtros: FiltrosDeLicencaValor;
  pagina: number;
  onPagina: (pagina: number) => void;
}) {
  const query = useTemasLicenca({
    q,
    origem: filtros.licenca,
    liberado: filtros.anuncio,
    sugestao: filtros.sugestao,
    pagina,
  });
  const confirmar = useConfirmarSugestoes();
  const [selecionados, setSelecionados] = useState<Set<number>>(new Set());
  const [aviso, setAviso] = useState<string | null>(null);
  const topoDaLista = useRef<HTMLDivElement>(null);

  const paginas = query.data?.paginas ?? 1;
  const paginaAtual = query.data?.pagina ?? pagina;
  const itens = query.data?.items ?? [];
  const comSugestao = itens.filter((t) => t.licenca_sugestao);

  // Trocar de página com o botão do rodapé leva ao topo da lista nova (senão a pessoa cai no fim dela).
  function irParaPagina(numero: number) {
    setSelecionados(new Set());
    onPagina(numero);
    topoDaLista.current?.scrollIntoView({ block: "start" });
  }

  function confirmarSelecionados(ids: number[]) {
    setAviso(null);
    confirmar.mutate(ids, {
      onSuccess: (r) => {
        setSelecionados(new Set());
        setAviso(`${r.confirmados} tema(s) confirmado(s).`);
      },
    });
  }

  return (
    <div>
      {query.data && (
        <div className="mb-3 flex flex-wrap gap-2 text-sm">
          <Badge tone="green">Autoral: {query.data.contagem.autoral}</Badge>
          <Badge tone="gold">Licenciado: {query.data.contagem.licenciado}</Badge>
          <Badge tone="neutral">Não classificado: {query.data.contagem.nao_classificado}</Badge>
          {query.data.com_sugestao > 0 && <Badge tone="accent">{query.data.com_sugestao} com sugestão da rotina</Badge>}
        </div>
      )}

      {comSugestao.length > 0 && (
        <Card className="mb-3 flex flex-wrap items-center gap-2 border-accent/40 px-4 py-3">
          <p className="mr-auto text-sm text-ink">
            {selecionados.size > 0
              ? `${selecionados.size} selecionado(s) para confirmar a sugestão.`
              : `${comSugestao.length} tema(s) nesta página com sugestão da rotina.`}
          </p>
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={confirmar.isPending}
            onClick={() => confirmarSelecionados(comSugestao.map((t) => t.id))}
          >
            Confirmar as sugestões desta página
          </Button>
          <Button
            type="button"
            size="sm"
            disabled={confirmar.isPending || selecionados.size === 0}
            onClick={() => confirmarSelecionados([...selecionados])}
          >
            {confirmar.isPending ? "Confirmando…" : "Confirmar selecionados"}
          </Button>
        </Card>
      )}
      {aviso && <p className="mb-3 text-sm text-green">{aviso}</p>}
      {confirmar.isError && (
        <p className="mb-3 text-sm text-red" role="alert">
          Não foi possível confirmar. Tente de novo.
        </p>
      )}

      <div ref={topoDaLista} className="scroll-mt-20" />
      {query.isLoading && <Skeleton className="h-64 w-full" />}
      {query.isError && (
        <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar os temas.
        </p>
      )}
      {query.data && (
        <Card className={`px-4 transition-opacity ${query.isPlaceholderData ? "opacity-60" : ""}`}>
          {itens.length === 0 ? (
            <p className="py-6 text-center text-sm text-muted">Nenhum tema com esses filtros.</p>
          ) : (
            <ul className="divide-y divide-line">
              {itens.map((tema) => (
                <LinhaTema
                  key={tema.id}
                  tema={tema}
                  podeLiberarLicenciado={query.data.pode_liberar_licenciado}
                  marcado={selecionados.has(tema.id)}
                  onMarcar={(m) =>
                    setSelecionados((s) => {
                      const novo = new Set(s);
                      if (m) novo.add(tema.id);
                      else novo.delete(tema.id);
                      return novo;
                    })
                  }
                />
              ))}
            </ul>
          )}
        </Card>
      )}
      {query.data && paginas > 1 && (
        <nav className="mt-3 flex items-center justify-between gap-2" aria-label="Páginas dos temas">
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={paginaAtual <= 1 || query.isFetching}
            onClick={() => irParaPagina(paginaAtual - 1)}
          >
            Anterior
          </Button>
          <span className="text-sm text-muted">
            Página {paginaAtual} de {paginas} · {(query.data.total ?? 0).toLocaleString("pt-BR")} temas
          </span>
          <Button
            type="button"
            size="sm"
            variant="outline"
            disabled={paginaAtual >= paginas || query.isFetching}
            onClick={() => irParaPagina(paginaAtual + 1)}
          >
            Próxima
          </Button>
        </nav>
      )}
    </div>
  );
}
