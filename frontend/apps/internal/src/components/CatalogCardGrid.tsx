import { Link, useNavigate } from "react-router-dom";
import { assetUrl } from "@manto/api-client";
import { Card, CardContent, Foto } from "@manto/ui";
import { KebabMenu } from "./KebabMenu";
import type { CatalogListItem } from "../lib/adminCatalogo";
import {
  LICENCA_ORIGEM_LABELS,
  type LiberadoAnuncio,
  type LicencaOrigem,
} from "../lib/marketing";
import { DA_LISTA } from "../lib/navegacao";

interface CatalogCardGridProps {
  items: CatalogListItem[];
  selectedIds: Set<number>;
  onToggleSelect: (id: number) => void;
  onToggleActive: (item: CatalogListItem) => void;
  onDelete: (item: CatalogListItem) => void;
  /** Marca a origem ou o "liberado para anúncio" do produto (feature 365). */
  onLicenca: (
    item: CatalogListItem,
    input: { licenca_origem?: LicencaOrigem; liberado_anuncio?: LiberadoAnuncio },
  ) => void;
}

const TOM_DA_LICENCA: Record<LicencaOrigem, string> = {
  autoral: "bg-green-soft text-green",
  licenciado: "bg-gold/15 text-accent-dark",
  nao_classificado: "bg-surface-2 text-muted",
};

/** Ações de licença do menu do card: o que ainda não é, mais liberar ou tirar do anúncio. */
function acoesDeLicenca(item: CatalogListItem, onLicenca: CatalogCardGridProps["onLicenca"]) {
  const acoes = (["autoral", "licenciado"] as LicencaOrigem[])
    .filter((o) => o !== item.licenca_origem)
    .map((o) => ({
      label: `Marcar como ${LICENCA_ORIGEM_LABELS[o].toLowerCase()}`,
      onClick: () => onLicenca(item, { licenca_origem: o }),
    }));
  if (item.liberado_anuncio === "sim") {
    acoes.push({
      label: "Tirar do anúncio",
      onClick: () => onLicenca(item, { liberado_anuncio: "nao" }),
    });
  } else if (item.licenca_origem !== "nao_classificado") {
    acoes.push({
      label: "Liberar para anúncio",
      onClick: () => onLicenca(item, { liberado_anuncio: "sim" }),
    });
  }
  return acoes;
}

/**
 * Modo Cards do gerenciador (feature 186, US4) — mesma grade visual de sempre, mas com checkbox
 * de seleção e as ações "Inativar"/"Excluir" agora dentro de um `KebabMenu`, sem poluir o corpo
 * do card (FR-010). "Realocar/Mover" não aparece aqui: um Tema não tem pai a que se realocar
 * neste modelo de dados — mover é uma ação de Personagem, disponível no modo Árvore.
 */
export function CatalogCardGrid({
  items,
  selectedIds,
  onToggleSelect,
  onToggleActive,
  onDelete,
  onLicenca,
}: CatalogCardGridProps) {
  const navigate = useNavigate();
  return (
    <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4">
      {items.map((item) => (
        <Card key={item.id}>
          <CardContent className="flex gap-3 p-3">
            <input
              type="checkbox"
              className="mt-1 h-4 w-4 flex-none"
              checked={selectedIds.has(item.id)}
              onChange={() => onToggleSelect(item.id)}
              aria-label={`Selecionar ${item.name}`}
            />
            {/* Caixa de 64px: pede a variante de 128 (retina), não o arquivo inteiro — eram 458
                originais baixados de uma vez ao abrir a tela. `Foto` cobre a foto que está no
                banco mas sumiu do disco (66 casos da migração do Railway). */}
            <div className="h-16 w-16 shrink-0 overflow-hidden rounded-md bg-surface-2">
              <Foto
                src={assetUrl(item.cover_url, { largura: 128 })}
                alt={item.name}
                loading="lazy"
                className="h-full w-full object-cover"
                fallback={null}
              />
            </div>
            <div className="min-w-0 flex-1">
              <div className="flex items-start justify-between gap-2">
                <Link
                  to={`/admin/catalogo/${item.id}/editar`}
                  state={DA_LISTA}
                  className="font-medium text-ink hover:underline"
                >
                  {item.name}
                </Link>
                <KebabMenu
                  label={`Mais ações para ${item.name}`}
                  items={[
                    // `navigate`, não `window.location`: recarregar o app jogava fora a lista e o lugar
                    // dela (feature 320).
                    {
                      label: "Editar",
                      onClick: () => navigate(`/admin/catalogo/${item.id}/editar`, { state: DA_LISTA }),
                    },
                    { label: item.is_active ? "Inativar" : "Ativar", onClick: () => onToggleActive(item) },
                    ...acoesDeLicenca(item, onLicenca),
                    { label: "Excluir", onClick: () => onDelete(item), destructive: true },
                  ]}
                />
              </div>
              {!item.is_active && (
                <span className="rounded-md bg-surface-2 px-1.5 py-0.5 text-xs text-muted">
                  inativo
                </span>
              )}
              <div className="mt-1 text-xs text-muted">{item.category_names.join(", ")}</div>
              {/* Tema x avulso (fase 1): a distinção decide o que dá para fazer com o item —
                  tema monta elenco, avulso veste ficha própria — e era invisível na tela. */}
              <div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs">
                <span
                  className={`rounded-full px-1.5 py-0.5 font-medium ${
                    item.kind === "tema"
                      ? "bg-accent-soft text-accent-dark"
                      : "bg-surface-2 text-muted"
                  }`}
                >
                  {item.kind === "tema" ? "Tema" : "Avulso"}
                </span>
                {item.kind === "avulso" && (
                  <span
                    className={`rounded-full px-1.5 py-0.5 font-medium ${
                      item.figurino_sheet_name
                        ? "bg-green-soft text-green"
                        : "bg-gold/15 text-accent-dark"
                    }`}
                  >
                    👗 {item.figurino_sheet_name ?? "sem ficha"}
                  </span>
                )}
              </div>
              {/* Licença (feature 365): pode ou não ir para anúncio. Antes só na tela do Marketing. */}
              <div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs">
                <span
                  className={`rounded-full px-1.5 py-0.5 font-medium ${TOM_DA_LICENCA[item.licenca_origem]}`}
                >
                  {LICENCA_ORIGEM_LABELS[item.licenca_origem]}
                </span>
                {item.liberado_anuncio === "sim" && (
                  <span className="rounded-full bg-green-soft px-1.5 py-0.5 font-medium text-green">
                    📣 liberado para anúncio
                  </span>
                )}
                {item.licenca_sugestao && (
                  <span className="text-muted" title={item.licenca_sugestao_motivo ?? undefined}>
                    sugestão: {LICENCA_ORIGEM_LABELS[item.licenca_sugestao].toLowerCase()}
                  </span>
                )}
              </div>
              {item.characters.length > 0 && (
                <div className="mt-1 flex flex-wrap items-center gap-1.5 text-xs text-muted">
                  <span>
                    {item.characters.length} {item.characters.length === 1 ? "personagem" : "personagens"}
                  </span>
                  {/* Termômetro de fichas (feature 209): verde = elenco 100% coberto. */}
                  <span
                    className={`rounded-full px-1.5 py-0.5 font-medium ${
                      item.characters_com_ficha === item.characters_total
                        ? "bg-green-soft text-green"
                        : "bg-gold/15 text-accent-dark"
                    }`}
                  >
                    👗 {item.characters_com_ficha}/{item.characters_total} fichas
                  </span>
                </div>
              )}
              {item.parte_de_tema && (
                <div className="mt-1 text-xs text-muted">
                  🔗 página única — elenco de <strong>{item.parte_de_tema.tema_name}</strong>
                </div>
              )}
            </div>
          </CardContent>
        </Card>
      ))}
    </div>
  );
}
