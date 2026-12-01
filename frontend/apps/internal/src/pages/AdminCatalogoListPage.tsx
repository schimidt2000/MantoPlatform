import { useEffect, useRef, useState } from "react";
import { Link, useLocation, useSearchParams } from "react-router-dom";
import { Button, PageHeader, Skeleton, useRestaurarRolagem } from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import {
  useAdminCatalogo,
  useDeleteCatalogItem,
  useLoteDePersonagens,
  useLoteDeProdutos,
  useToggleCatalogItemActive,
  useUpdateCharacterActiveStandalone,
  useDeleteCharacterStandalone,
  useMoveCharactersBulk,
  useLinkCharacterFigurino,
  type CatalogCharacterSummary,
  type CatalogListItem,
} from "../lib/adminCatalogo";
import {
  useMarcarLicenca,
  useMarcarLicencaEmLote,
  type LiberadoAnuncio,
  type LicencaOrigem,
} from "../lib/marketing";
import { FiltrosDeLicenca, LicencaDosTemas } from "../components/catalogo/LicencaDosTemas";
import { FigurinoPicker } from "../components/FigurinoPicker";
import { CatalogCardGrid } from "../components/CatalogCardGrid";
import { CatalogTreeView } from "../components/CatalogTreeView";
import { CatalogPersonagensView } from "../components/CatalogPersonagensView";
import { CatalogBulkActionBar } from "../components/CatalogBulkActionBar";
import { Modal } from "../components/Modal";
import { useChegouPeloHistorico } from "../lib/navegacao";

type ViewMode = "cards" | "tree" | "personagens" | "licenca";
const VIEW_MODE_KEY = "manto_admin_catalogo_view";
/** Nome no endereço (`?visao=`) de cada modo — o endereço fala português, o código não muda. */
const VISAO_NA_URL: Record<ViewMode, string> = {
  cards: "cards",
  tree: "arvore",
  personagens: "personagens",
  licenca: "licenca",
};
const VISOES: { modo: ViewMode; rotulo: string }[] = [
  { modo: "cards", rotulo: "🗂️ Cards" },
  { modo: "tree", rotulo: "🌳 Árvore" },
  // Cards olha pelo produto, Árvore pela hierarquia — as duas repetem o mesmo personagem uma vez
  // por tema. Personagens olha pelo personagem: uma linha por identidade.
  { modo: "personagens", rotulo: "🎭 Personagens" },
  // Feature 365: a licença (autoral × licenciado, liberado para anúncio) era uma tela à parte no
  // menu do Marketing. É o mesmo produto: classificar em série fica aqui.
  { modo: "licenca", rotulo: "🛡️ Licença" },
];

function loadViewMode(): ViewMode {
  const saved = window.localStorage.getItem(VIEW_MODE_KEY);
  return saved === "tree" || saved === "personagens" || saved === "licenca" ? saved : "cards";
}

function viewModeDaUrl(valor: string | null): ViewMode | null {
  const achado = (Object.keys(VISAO_NA_URL) as ViewMode[]).find((m) => VISAO_NA_URL[m] === valor);
  return achado ?? null;
}

export function AdminCatalogoListPage() {
  // Filtros e modo de visão no endereço (feature 320): voltar da edição, salvar ou recarregar
  // devolve a mesma lista. Sempre `replace` — mudar filtro não cria um passo de "voltar".
  const [params, setParams] = useSearchParams();
  const location = useLocation();
  const categoria = params.get("categoria") ?? "";
  const status = params.get("situacao") ?? "todos";
  const viewMode = viewModeDaUrl(params.get("visao")) ?? loadViewMode();
  const q = params.get("q") ?? "";
  const licenca = {
    licenca: (params.get("licenca") ?? "") as LicencaOrigem | "",
    anuncio: (params.get("anuncio") ?? "") as LiberadoAnuncio | "",
    sugestao: params.get("sugestao") === "1",
  };
  const pagina = Math.max(1, Number(params.get("pagina")) || 1);

  function setFiltros(mudancas: Record<string, string | null>) {
    setParams(
      (atual) => {
        const proximo = new URLSearchParams(atual);
        // Mudar qualquer filtro volta à página 1: a página 4 do filtro antigo não existe no novo.
        if (!("pagina" in mudancas)) proximo.delete("pagina");
        for (const [chave, valor] of Object.entries(mudancas)) {
          if (valor) proximo.set(chave, valor);
          else proximo.delete(chave);
        }
        return proximo;
      },
      { replace: true, state: location.state },
    );
  }
  const setCategoria = (valor: string) => setFiltros({ categoria: valor });
  const setStatus = (valor: string) => setFiltros({ situacao: valor === "todos" ? null : valor });
  const setQ = (valor: string) => setFiltros({ q: valor || null });
  const [selectedTemaIds, setSelectedTemaIds] = useState<Set<number>>(new Set());
  const [selectedCharacterIds, setSelectedCharacterIds] = useState<Set<number>>(new Set());
  const [linkingCharacter, setLinkingCharacter] = useState<CatalogCharacterSummary | null>(null);

  // A pausa vale só para o que vai ao SERVIDOR. O mesmo `q` alimenta o filtro client-side da
  // visão Personagens (`busca={q}`, mais abaixo), que continua instantâneo — atrasar aquilo
  // seria travar a digitação de graça.
  // Começa já com a busca do endereço: na volta da edição a lista sai na hora, sem a pausa.
  const [buscaComPausa, setBuscaComPausa] = useState(() => q.trim());
  useEffect(() => {
    const t = setTimeout(() => setBuscaComPausa(q.trim()), 300);
    return () => clearTimeout(t);
  }, [q]);

  // No modo Personagens a busca é client-side: a lista de temas precisa vir INTEIRA, porque é
  // dela que sai o "usar em outro tema" — filtrar no servidor esconderia o tema de destino.
  // Sem "manter a anterior" no modo Personagens: ali a lista é FONTE das opções do "usar em outro
  // tema", e receber por um instante a lista filtrada dos Cards oferecia opções que trocavam no
  // lugar quando a lista inteira chegava (revisão pré-deploy da 300).
  // Feature 365: os Cards vêm em páginas de 60 (eram os 458 produtos com todo o elenco a cada
  // filtro). A Árvore segue inteira porque o "mover para" precisa de todos os temas de destino. A
  // visão Licença tem lista própria e não pede esta.
  const filtrosDaLista = { q: buscaComPausa, categoria, status, ...licenca };
  const query = useAdminCatalogo(
    viewMode === "personagens"
      ? {}
      : viewMode === "cards"
        ? { ...filtrosDaLista, pagina }
        : filtrosDaLista,
    { manterAnterior: viewMode !== "personagens", ligado: viewMode !== "licenca" },
  );
  const loteDeProdutos = useLoteDeProdutos();
  const loteDePersonagens = useLoteDePersonagens();
  const marcarLicenca = useMarcarLicenca();
  const marcarLicencaEmLote = useMarcarLicencaEmLote();
  const topoDaLista = useRef<HTMLDivElement>(null);
  const toggleActive = useToggleCatalogItemActive();
  const deleteItem = useDeleteCatalogItem();
  const toggleCharacterActive = useUpdateCharacterActiveStandalone();
  const deleteCharacter = useDeleteCharacterStandalone();
  const moveCharacters = useMoveCharactersBulk();
  const linkCharacter = useLinkCharacterFigurino();
  const [linkTargetSheetId, setLinkTargetSheetId] = useState<number | null>(null);

  function setViewMode(mode: ViewMode) {
    setFiltros({ visao: VISAO_NA_URL[mode] });
    window.localStorage.setItem(VIEW_MODE_KEY, mode);
    setSelectedTemaIds(new Set());
    setSelectedCharacterIds(new Set());
  }

  function toggleTemaSelect(id: number) {
    setSelectedTemaIds((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }

  function toggleCharacterSelect(id: number) {
    setSelectedCharacterIds((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }

  // Feature 365: um pedido por lote. Antes era um por produto, cada um recarregando a lista
  // inteira — e "inativar" chamava o "trocar situação", que reativava o que já estava inativo.
  async function handleBulkDeactivateTemas() {
    if (!window.confirm(`Inativar ${selectedTemaIds.size} produto(s)?`)) return;
    await loteDeProdutos.mutateAsync({ ids: [...selectedTemaIds], acao: "inativar" });
    setSelectedTemaIds(new Set());
  }

  async function handleBulkDeleteTemas() {
    if (!window.confirm(`Excluir ${selectedTemaIds.size} produto(s) definitivamente? Personagens filhos também serão excluídos.`)) return;
    await loteDeProdutos.mutateAsync({ ids: [...selectedTemaIds], acao: "excluir" });
    setSelectedTemaIds(new Set());
  }

  async function handleBulkDeactivateCharacters() {
    if (!window.confirm(`Inativar ${selectedCharacterIds.size} personagem(ns)?`)) return;
    await loteDePersonagens.mutateAsync({ ids: [...selectedCharacterIds], acao: "inativar" });
    setSelectedCharacterIds(new Set());
  }

  async function handleBulkDeleteCharacters() {
    if (!window.confirm(`Excluir ${selectedCharacterIds.size} personagem(ns) definitivamente?`)) return;
    await loteDePersonagens.mutateAsync({ ids: [...selectedCharacterIds], acao: "excluir" });
    setSelectedCharacterIds(new Set());
  }

  async function handleBulkLicenca(origem: "autoral" | "licenciado") {
    await marcarLicencaEmLote.mutateAsync({ ids: [...selectedTemaIds], licenca_origem: origem });
    setSelectedTemaIds(new Set());
  }

  function irParaPagina(numero: number) {
    setFiltros({ pagina: numero > 1 ? String(numero) : null });
    setSelectedTemaIds(new Set());
    topoDaLista.current?.scrollIntoView({ block: "start" });
  }

  async function handleBulkMove(targetItemId: number) {
    await moveCharacters.mutateAsync({ characterIds: [...selectedCharacterIds], targetItemId });
    setSelectedCharacterIds(new Set());
  }

  const items: CatalogListItem[] = query.data?.items ?? [];
  const voltou = useChegouPeloHistorico();
  useRestaurarRolagem(location.key, { restaurar: voltou, pronto: Boolean(query.data) });
  // Enquanto o que está na tela ainda é o filtro ANTERIOR (placeholder, ou a pausa da busca que
  // ainda não disparou), a lista não pode dizer "nenhum produto" nem contar fichas como se fosse a
  // atual: esmaece e avisa (revisão pré-deploy da 300).
  const atualizando =
    query.isPlaceholderData || (viewMode !== "personagens" && buscaComPausa !== q.trim());
  const listaDeProdutos = viewMode === "cards" || viewMode === "tree";

  // Termômetro de cobertura de fichas (feature 209): sobre o recorte filtrado INTEIRO. Vem somado
  // do servidor (feature 365), porque nos Cards só uma página está na tela.
  const fichaTotais = {
    personagens: query.data?.resumo.fichas.personagens ?? 0,
    comFicha: query.data?.resumo.fichas.com_ficha ?? 0,
  };
  const paginas = query.data?.paginas ?? 1;
  const paginaAtual = query.data?.pagina ?? pagina;
  const erroDeLicenca = marcarLicenca.error ?? marcarLicencaEmLote.error;
  const erroDoLote = loteDeProdutos.error ?? loteDePersonagens.error;

  return (
    <div className="mx-auto max-w-[1400px] space-y-4 p-4 pb-24 sm:p-6">
      <PageHeader
        title="Catálogo"
        className="mb-0"
        actions={
          <div className="flex flex-wrap gap-2">
            {/* Conferência da leitura das fotos (feature 360): fila própria, fora desta lista. */}
            <Button asChild size="sm" variant="outline">
              <Link to="/admin/catalogo/conferencia">Conferir personagens</Link>
            </Button>
            <Button asChild size="sm">
              <Link to="/admin/catalogo/novo">+ Novo produto</Link>
            </Button>
          </div>
        }
      />

      <div className="flex flex-wrap items-center gap-1 rounded-md border border-line bg-surface-2 p-1 text-sm">
        {VISOES.map(({ modo, rotulo }) => (
          <button
            key={modo}
            type="button"
            aria-pressed={viewMode === modo}
            onClick={() => setViewMode(modo)}
            className={`rounded px-3 py-1.5 font-medium ${viewMode === modo ? "bg-panel text-ink shadow-sm" : "text-muted"}`}
          >
            {rotulo}
          </button>
        ))}
      </div>

      <div className="flex flex-wrap gap-2">
        <input
          className="h-9 min-w-56 flex-1 rounded-md border border-line bg-panel px-2 text-sm text-ink sm:max-w-md"
          placeholder={
            viewMode === "personagens" ? "Buscar personagem ou tema…" : "Buscar por nome…"
          }
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        {query.data && listaDeProdutos && (
          <select
            className="h-9 rounded-md border border-line bg-panel px-2 text-sm text-ink"
            value={categoria}
            onChange={(e) => setCategoria(e.target.value)}
          >
            <option value="">Todas as categorias</option>
            {query.data.categories.map((c) => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>
        )}
        {listaDeProdutos && (
          <select
            className="h-9 rounded-md border border-line bg-panel px-2 text-sm text-ink"
            value={status}
            onChange={(e) => setStatus(e.target.value)}
          >
            <option value="todos">Todas as situações</option>
            <option value="ativo">Ativos</option>
            <option value="inativo">Inativos</option>
          </select>
        )}
        {viewMode !== "personagens" && (
          <FiltrosDeLicenca valor={licenca} onChange={(chave, valor) => setFiltros({ [chave]: valor })} />
        )}
      </div>

      {(erroDeLicenca || erroDoLote) && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          {erroDeLicenca instanceof ApiRequestError
            ? erroDeLicenca.message
            : erroDoLote instanceof ApiRequestError
              ? erroDoLote.message
              : "Não foi possível salvar. Tente de novo."}
        </div>
      )}

      {viewMode === "licenca" && (
        <LicencaDosTemas
          q={buscaComPausa}
          filtros={licenca}
          pagina={pagina}
          onPagina={(n) => setFiltros({ pagina: n > 1 ? String(n) : null })}
        />
      )}

      {query.isLoading && (
        <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4">
          {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
            <Skeleton key={i} className="h-24 w-full" />
          ))}
        </div>
      )}
      {query.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar o catálogo.
        </div>
      )}

      {query.data && !atualizando && items.length === 0 && listaDeProdutos && (
        <p className="text-sm text-muted">Nenhum produto encontrado.</p>
      )}

      {/* No modo Personagens quem conta as fichas é o termômetro da própria visão. */}
      {query.data && !atualizando && listaDeProdutos && fichaTotais.personagens > 0 && (
        <p className="text-sm text-muted">
          {query.data.total !== undefined &&
            `${query.data.total.toLocaleString("pt-BR")} produto${query.data.total === 1 ? "" : "s"} · `}
          👗 Fichas de figurino do elenco:{" "}
          <span className="font-semibold text-ink">
            {fichaTotais.comFicha} de {fichaTotais.personagens}
          </span>{" "}
          personagens com ficha vinculada
          {fichaTotais.comFicha < fichaTotais.personagens &&
            ` — faltam ${fichaTotais.personagens - fichaTotais.comFicha}`}
          .
        </p>
      )}

      {viewMode === "personagens" && (
        <CatalogPersonagensView temas={items} temasCarregando={query.isPending} busca={q} />
      )}

      <div ref={topoDaLista} className="scroll-mt-20" />
      {atualizando && items.length > 0 && listaDeProdutos && (
        <p className="text-xs text-muted" role="status">
          Atualizando…
        </p>
      )}

      {/* Esmaecida e sem clique enquanto mostra o filtro anterior: um clique aqui agiria sobre um
          produto que talvez nem esteja no resultado novo. */}
      <div
        aria-busy={atualizando}
        className={
          atualizando
            ? "pointer-events-none opacity-60 motion-safe:transition-opacity"
            : "motion-safe:transition-opacity"
        }
      >
        {items.length > 0 && viewMode === "cards" && (
          <CatalogCardGrid
            items={items}
            selectedIds={selectedTemaIds}
            onToggleSelect={toggleTemaSelect}
            onToggleActive={(item) => toggleActive.mutate(item.id)}
            onDelete={(item) => {
              if (window.confirm(`Excluir "${item.name}" definitivamente?`)) {
                deleteItem.mutate(item.id);
              }
            }}
            onLicenca={(item, input) => marcarLicenca.mutate({ id: item.id, input })}
          />
        )}

        {viewMode === "cards" && query.data && paginas > 1 && (
          <nav className="mt-4 flex items-center justify-between gap-2" aria-label="Páginas do catálogo">
            <Button
              type="button"
              size="sm"
              variant="outline"
              disabled={paginaAtual <= 1}
              onClick={() => irParaPagina(paginaAtual - 1)}
            >
              Anterior
            </Button>
            <span className="text-sm text-muted">
              Página {paginaAtual} de {paginas}
            </span>
            <Button
              type="button"
              size="sm"
              variant="outline"
              disabled={paginaAtual >= paginas}
              onClick={() => irParaPagina(paginaAtual + 1)}
            >
              Próxima
            </Button>
          </nav>
        )}

        {items.length > 0 && viewMode === "tree" && (
          <CatalogTreeView
            items={items}
            selectedCharacterIds={selectedCharacterIds}
            onToggleCharacterSelect={toggleCharacterSelect}
            onToggleCharacterActive={(character) =>
              toggleCharacterActive.mutate({ id: character.id, isActive: !character.is_active })
            }
            onDeleteCharacter={(character) => {
              if (window.confirm(`Excluir "${character.name}" definitivamente?`)) {
                deleteCharacter.mutate(character.id);
              }
            }}
            onQuickLinkCharacter={setLinkingCharacter}
          />
        )}
      </div>

      <CatalogBulkActionBar
        count={viewMode === "cards" ? selectedTemaIds.size : selectedCharacterIds.size}
        kind={viewMode === "cards" ? "tema" : "character"}
        temaOptions={items}
        onMove={viewMode === "tree" ? handleBulkMove : undefined}
        moving={moveCharacters.isPending}
        onDeactivate={viewMode === "cards" ? handleBulkDeactivateTemas : handleBulkDeactivateCharacters}
        deactivating={loteDeProdutos.isPending || loteDePersonagens.isPending}
        onDelete={viewMode === "cards" ? handleBulkDeleteTemas : handleBulkDeleteCharacters}
        deleting={loteDeProdutos.isPending || loteDePersonagens.isPending}
        onMarcarLicenca={viewMode === "cards" ? handleBulkLicenca : undefined}
        marcandoLicenca={marcarLicencaEmLote.isPending}
        onClearSelection={() => {
          setSelectedTemaIds(new Set());
          setSelectedCharacterIds(new Set());
        }}
      />

      <Modal
        open={linkingCharacter !== null}
        onClose={() => {
          setLinkingCharacter(null);
          setLinkTargetSheetId(null);
        }}
        title={`Vincular "${linkingCharacter?.name ?? ""}" a uma ficha de figurino`}
      >
        <div className="space-y-3">
          <FigurinoPicker
            value={linkTargetSheetId}
            characterName={linkingCharacter?.name}
            onChange={setLinkTargetSheetId}
            ariaLabel="Buscar figurino"
          />
          <Button
            loading={linkCharacter.isPending}
            disabled={linkTargetSheetId === null}
            onClick={() => {
              if (!linkingCharacter || linkTargetSheetId === null) return;
              linkCharacter.mutate(
                { characterId: linkingCharacter.id, figurinoSheetId: linkTargetSheetId },
                {
                  onSuccess: () => {
                    setLinkingCharacter(null);
                    setLinkTargetSheetId(null);
                  },
                },
              );
            }}
          >
            Confirmar
          </Button>
        </div>
      </Modal>
    </div>
  );
}
