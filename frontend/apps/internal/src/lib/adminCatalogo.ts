import { keepPreviousData, useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type { LiberadoAnuncio, LicencaOrigem } from "./marketing";

/** Resumo de um Personagem dentro da listagem de Temas (feature 186) — sem precisar do detalhe. */
export interface CatalogCharacterSummary {
  id: number;
  name: string;
  photo_url: string | null;
  figurino_sheet_id: number | null;
  is_active: boolean;
}

export interface CatalogListItem {
  id: number;
  name: string;
  slug: string;
  is_active: boolean;
  cover_url: string | null;
  category_names: string[];
  /** Termômetro de cobertura de fichas do elenco (feature 209). */
  characters_total: number;
  characters_com_ficha: number;
  /** Quando este item é a página própria de um personagem de outro tema (caso Coelho). */
  parte_de_tema: { tema_id: number; tema_name: string } | null;
  /**
   * `tema` = tem elenco; `avulso` = se contrata sozinho. Não é uma coluna do banco — o tipo de
   * um item É a presença de elenco. Vem do servidor porque essa distinção era invisível na tela
   * e é a que confundia quem organiza o catálogo (fase 1).
   */
  kind: "tema" | "avulso";
  /** Ficha do item avulso (fase 1). Sempre `null` num tema — lá a ficha é de cada personagem. */
  figurino_sheet_id: number | null;
  figurino_sheet_name: string | null;
  characters: CatalogCharacterSummary[];
  /** Licença do tema (feature 365) — a mesma marcação da tela de marketing, agora no produto. */
  licenca_origem: LicencaOrigem;
  liberado_anuncio: LiberadoAnuncio;
  licenca_sugestao: "autoral" | "licenciado" | null;
  licenca_sugestao_motivo: string | null;
}

export interface CatalogCategoryOption {
  id: number;
  name: string;
}

export interface CatalogListResponse {
  items: CatalogListItem[];
  categories: CatalogCategoryOption[];
  /** Totais do recorte INTEIRO do filtro, não só da página (feature 365). */
  resumo: {
    fichas: { personagens: number; com_ficha: number };
    licenca: Record<LicencaOrigem, number>;
    com_sugestao: number;
  };
  pode_liberar_licenciado: boolean;
  /** Só vêm quando a lista foi pedida com `pagina`. */
  total?: number;
  pagina?: number;
  paginas?: number;
  por_pagina?: number;
}

export interface CatalogFiltros {
  q?: string;
  categoria?: string;
  status?: string;
  licenca?: string;
  anuncio?: string;
  sugestao?: boolean;
  /** Com página, o servidor devolve 60 por vez; sem, devolve tudo (Árvore e Personagens). */
  pagina?: number;
}

export function useAdminCatalogo(
  filters: CatalogFiltros,
  opcoes: { manterAnterior?: boolean; ligado?: boolean } = {},
) {
  const params = new URLSearchParams();
  if (filters.q) params.set("q", filters.q);
  if (filters.categoria) params.set("categoria", filters.categoria);
  if (filters.status) params.set("status", filters.status);
  if (filters.licenca) params.set("licenca", filters.licenca);
  if (filters.anuncio) params.set("anuncio", filters.anuncio);
  if (filters.sugestao) params.set("sugestao", "1");
  if (filters.pagina) params.set("pagina", String(filters.pagina));
  return useQuery<CatalogListResponse>({
    queryKey: ["admin-catalogo", filters],
    queryFn: () => apiFetch<CatalogListResponse>(`/api/admin/catalogo?${params.toString()}`),
    // Segura a lista anterior enquanto a nova não chega: cada filtro ou letra digitada é uma
    // chave nova, e sem isto a tela pisca esqueleto a cada refinamento (mesmo padrão de
    // `agenda.ts` e `formulariosAdmin.ts`). Quem usa a lista como FONTE de opções — e não como
    // o que está sendo filtrado — desliga: ali uma lista velha oferece a escolha errada.
    placeholderData: opcoes.manterAnterior === false ? undefined : keepPreviousData,
    enabled: opcoes.ligado !== false,
  });
}

/** Lote de produtos ou de personagens (feature 365): uma requisição e uma recarga, não N. */
function useLote(rota: string) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: { ids: number[]; acao: "inativar" | "ativar" | "excluir" }) =>
      apiFetch<{ feitos: number; ignorados: number }>(rota, {
        method: "POST",
        body: JSON.stringify(input),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
      queryClient.invalidateQueries({ queryKey: ["catalogo-elenco-busca"] });
    },
  });
}

export const useLoteDeProdutos = () => useLote("/api/admin/catalogo/lote");
export const useLoteDePersonagens = () => useLote("/api/admin/catalogo/personagens/lote");

export interface FotosPerdidas {
  perdidas: number;
  com_leitura: number;
  sem_leitura: number;
  /** Fotos aprovadas na conferência que ainda não foram gravadas (365b). */
  conferidas: number;
}

/** Personagens que apontam para foto que não existe mais no disco (feature 365). */
export function useFotosPerdidas() {
  return useQuery<FotosPerdidas>({
    queryKey: ["admin-catalogo", "fotos-perdidas"],
    queryFn: () => apiFetch<FotosPerdidas>("/api/admin/catalogo/personagens/fotos-perdidas"),
    staleTime: 5 * 60 * 1000,
  });
}

export interface RecuperacaoDeFotos {
  recuperadas: number;
  sem_foto: number;
  conferidas: number;
}

/**
 * Refaz as fotos perdidas em lotes de 40, até não sobrar nenhuma. Devolve o total do que fez.
 * `aoAndar` recebe o parcial a cada lote, para a tela mostrar o andamento.
 */
export function useRecuperarFotos(aoAndar?: (parcial: RecuperacaoDeFotos) => void) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: async () => {
      const total: RecuperacaoDeFotos = { recuperadas: 0, sem_foto: 0, conferidas: 0 };
      // Teto de voltas: cada lote trata 40; 50 voltas cobrem 2.000 personagens.
      for (let volta = 0; volta < 50; volta += 1) {
        const lote = await apiFetch<RecuperacaoDeFotos & { restantes: number }>(
          "/api/admin/catalogo/personagens/recuperar-fotos",
          { method: "POST" },
        );
        total.recuperadas += lote.recuperadas;
        total.sem_foto += lote.sem_foto;
        total.conferidas += lote.conferidas ?? 0;
        aoAndar?.({ ...total });
        const feitas = lote.recuperadas + lote.sem_foto + (lote.conferidas ?? 0);
        if (lote.restantes === 0 || feitas === 0) break;
      }
      return total;
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

/**
 * Só as categorias (feature 300). O formulário de edição usava `useAdminCatalogo({})` para isto —
 * baixava os 458 produtos com todo o elenco, 199 KB, para desenhar 39 opções.
 *
 * Sob o prefixo `["admin-catalogo", …]` de propósito: as mutações de categoria já invalidam esse
 * prefixo, então o seletor acompanha sem precisar ser lembrado em cada uma.
 */
export function useAdminCatalogoCategorias() {
  return useQuery<{ categories: CatalogCategoryOption[] }>({
    queryKey: ["admin-catalogo", "categorias"],
    queryFn: () => apiFetch<{ categories: CatalogCategoryOption[] }>("/api/admin/catalogo/categorias"),
    staleTime: 5 * 60 * 1000,
  });
}

export interface CatalogImage {
  id: number;
  url: string;
  position: number;
}

/** Página própria de um personagem (feature 209) — o item que é a página/busca dele. */
export interface CharacterOwnItem {
  id: number;
  name: string;
  slug: string;
  is_active: boolean;
}

/** Personagem filho de um Tema (feature 185) — forma completa (admin), com `figurino_sheet_id`. */
export interface CatalogCharacter {
  id: number;
  name: string;
  slug: string;
  photo_url: string | null;
  video_url: string | null;
  figurino_sheet_id: number | null;
  position: number;
  is_active: boolean;
  own_item: CharacterOwnItem | null;
}

export interface CatalogItemDetail {
  id: number;
  name: string;
  description: string;
  tags: string[];
  is_active: boolean;
  category_ids: number[];
  video_url: string | null;
  images: CatalogImage[];
  characters: CatalogCharacter[];
  /** Ficha própria do item avulso (fase 1) — `null` num tema. */
  figurino_sheet_id: number | null;
  figurino_sheet_name: string | null;
}

export function useAdminCatalogoItem(id: number | undefined) {
  return useQuery<CatalogItemDetail>({
    queryKey: ["admin-catalogo", id],
    queryFn: () => apiFetch<CatalogItemDetail>(`/api/admin/catalogo/${id}`),
    enabled: id !== undefined,
  });
}

export function useCreateCategory() {
  return useMutation({
    mutationFn: (name: string) =>
      apiFetch<CatalogCategoryOption>("/api/admin/catalogo/categorias", {
        method: "POST",
        body: JSON.stringify({ name }),
      }),
  });
}

export interface SaveCatalogItemInput {
  name: string;
  description?: string;
  tags?: string;
  categoryIds: number[];
  newPhotos: File[];
  removePhotoIds?: number[];
  /**
   * Ordem final das fotos, item a item: o id de uma foto já salva (`"12"`) ou `"new:<i>"`
   * apontando para o i-ésimo arquivo de `newPhotos`. O índice 0 é a capa — o backend grava
   * `position` exatamente nesta ordem, então não existe campo de capa separado.
   */
  photoOrder?: string[];
  videoUrl?: string;
}

function buildCatalogFormData(input: SaveCatalogItemInput): FormData {
  const form = new FormData();
  form.set("name", input.name);
  form.set("description", input.description ?? "");
  form.set("tags", input.tags ?? "");
  form.set("video_url", input.videoUrl ?? "");
  (input.categoryIds ?? []).forEach((id) => form.append("category_ids[]", String(id)));
  input.newPhotos.forEach((file) => form.append("new_photos", file));
  (input.removePhotoIds ?? []).forEach((id) => form.append("remove_photo_ids[]", String(id)));
  if (input.photoOrder && input.photoOrder.length > 0) {
    form.set("photo_order", input.photoOrder.join(","));
  }
  return form;
}

export function useCreateCatalogItem() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: SaveCatalogItemInput) =>
      apiFetch<CatalogListItem>("/api/admin/catalogo", {
        method: "POST",
        body: buildCatalogFormData(input),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

export function useUpdateCatalogItem(id: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: SaveCatalogItemInput) =>
      apiFetch<CatalogListItem>(`/api/admin/catalogo/${id}`, {
        method: "PATCH",
        body: buildCatalogFormData(input),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

export function useToggleCatalogItemActive() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<CatalogListItem>(`/api/admin/catalogo/${id}/toggle-ativo`, { method: "POST" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

export function useDeleteCatalogItem() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<void>(`/api/admin/catalogo/${id}`, { method: "DELETE" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

/** Uma aparição: a linha do personagem dentro de um Tema. */
export interface CatalogPersonagemAparicao {
  character_id: number;
  character_name: string;
  is_active: boolean;
}

/**
 * Um tema onde o personagem aparece. Mais de uma aparição no mesmo tema é caso real e válido —
 * "Astronauta 1" e "Astronauta 2" são dois performers do mesmo figurino no mesmo show.
 */
export interface CatalogPersonagemTema {
  tema_id: number;
  tema_name: string;
  aparicoes: CatalogPersonagemAparicao[];
}

/**
 * Um personagem do catálogo visto por identidade, não por aparição (feature 235). A identidade
 * é a **ficha de figurino**: é ela que diz que o Gatuno da Gabby e o Gatuno da Gabby Humanizada
 * são o mesmo. Sem ficha, o personagem existe só dentro do tema dele — e aparece como pendência.
 */
export interface CatalogPersonagem {
  key: string;
  name: string;
  photo_url: string | null;
  figurino_sheet_id: number | null;
  figurino_sheet_name: string | null;
  /** Quantos figurinos iguais existem no acervo; `null` quando não há ficha. */
  quantidade_figurinos: number | null;
  manutencao: { abertas: number; impede_uso: boolean; titulos: string[] } | null;
  temas: CatalogPersonagemTema[];
  /** Soma das aparições em todos os temas — pode ser maior que `temas.length`. */
  total_aparicoes: number;
}

export interface CatalogPersonagensResponse {
  personagens: CatalogPersonagem[];
  totais: {
    personagens: number;
    aparicoes: number;
    com_ficha: number;
    sem_ficha: number;
    em_varios_temas: number;
    fichas_fora_do_catalogo: number;
  };
}

export function useCatalogPersonagens() {
  return useQuery<CatalogPersonagensResponse>({
    // Sob a chave ["admin-catalogo", ...] de propósito: toda mutação de personagem já invalida
    // esse prefixo, então a aba nova acompanha sem precisar ser lembrada em cada mutação.
    queryKey: ["admin-catalogo", "personagens"],
    queryFn: () => apiFetch<CatalogPersonagensResponse>("/api/admin/catalogo/personagens"),
  });
}

/** Põe no elenco de um tema um personagem que já existe, identificado pela ficha (feature 235). */
export function useReuseCharacter() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ temaId, figurinoSheetId }: { temaId: number; figurinoSheetId: number }) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/${temaId}/personagens/reaproveitar`, {
        method: "POST",
        body: JSON.stringify({ figurino_sheet_id: figurinoSheetId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
      queryClient.invalidateQueries({ queryKey: ["catalogo-elenco-busca"] });
    },
  });
}

/** Todas as tags já usadas em algum produto do catálogo — autocomplete do `ChipInput`. */
export function useCatalogTagSuggestions() {
  return useQuery<{ tags: string[] }>({
    queryKey: ["admin-catalogo-tags"],
    queryFn: () => apiFetch<{ tags: string[] }>("/api/admin/catalogo/tags"),
  });
}

export interface SaveCharacterInput {
  /** Omitido = não altera o nome (ex.: vínculo de figurino feito de fora da tela do Tema). */
  name?: string;
  videoUrl?: string;
  figurinoSheetId?: number | null;
  photo?: File;
  removePhoto?: boolean;
  position?: number;
  isActive?: boolean;
}

function buildCharacterFormData(input: SaveCharacterInput): FormData {
  const form = new FormData();
  if (input.name !== undefined) form.set("name", input.name);
  if (input.videoUrl !== undefined) form.set("video_url", input.videoUrl);
  if (input.figurinoSheetId !== undefined) {
    form.set("figurino_sheet_id", input.figurinoSheetId === null ? "" : String(input.figurinoSheetId));
  }
  if (input.photo) form.set("photo", input.photo);
  if (input.removePhoto) form.set("remove_photo", "true");
  if (input.position !== undefined) form.set("position", String(input.position));
  if (input.isActive !== undefined) form.set("is_active", String(input.isActive));
  return form;
}

export function useCreateCharacter(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: SaveCharacterInput) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/${itemId}/personagens`, {
        method: "POST",
        body: buildCharacterFormData(input),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

export function useUpdateCharacter(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, input }: { id: number; input: SaveCharacterInput }) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/personagens/${id}`, {
        method: "PATCH",
        body: buildCharacterFormData(input),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

export function useDeleteCharacter(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<void>(`/api/admin/catalogo/personagens/${id}`, { method: "DELETE" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

/** Vincula (item_id) ou remove (null) a página própria de um personagem (feature 209). */
export function useSetOwnPage(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ characterId, ownItemId }: { characterId: number; ownItemId: number | null }) =>
      apiFetch<CatalogCharacter>(
        `/api/admin/catalogo/personagens/${characterId}/pagina-propria`,
        { method: "POST", body: JSON.stringify({ item_id: ownItemId }) },
      ),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

/** Checkbox "Página única": liga/desliga a vitrine/busca do item vinculado (feature 209). */
export function useToggleOwnPage(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ characterId, enabled }: { characterId: number; enabled: boolean }) =>
      apiFetch<CatalogCharacter>(
        `/api/admin/catalogo/personagens/${characterId}/pagina-unica`,
        { method: "POST", body: JSON.stringify({ enabled }) },
      ),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

/** Adota um item existente como personagem deste tema (feature 209, caso Coelho→Alice). */
export function useAdoptItemAsCharacter(temaId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (itemId: number) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/${temaId}/adotar-item`, {
        method: "POST",
        body: JSON.stringify({ item_id: itemId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

/** Adota uma foto da galeria do Tema como foto do Personagem (drag-and-drop do admin). */
export function useAdoptGalleryPhoto(itemId: number) {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ characterId, imageId }: { characterId: number; imageId: number }) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/personagens/${characterId}/adotar-foto`, {
        method: "POST",
        body: JSON.stringify({ image_id: imageId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo", itemId] });
    },
  });
}

/**
 * Variantes "standalone" das mutações de Personagem, usadas onde o `itemId` (Tema pai) não é
 * conhecido de antemão — modo Árvore/ações em massa (feature 186, US4) e vínculo a partir da
 * Ficha (US2). Invalidam as queries de catálogo de forma ampla.
 */
export function useUpdateCharacterActiveStandalone() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, isActive }: { id: number; isActive: boolean }) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/personagens/${id}`, {
        method: "PATCH",
        body: buildCharacterFormData({ isActive }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

export function useDeleteCharacterStandalone() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<void>(`/api/admin/catalogo/personagens/${id}`, { method: "DELETE" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}

/**
 * Vincula/desvincula um Personagem a uma Ficha de Figurino a partir de um contexto que não
 * conhece o Tema pai de antemão (ex.: a tela da própria Ficha — feature 186, US2). Invalida as
 * queries de catálogo de forma ampla (não sabemos qual `itemId` foi afetado sem uma segunda
 * leitura).
 */
export function useLinkCharacterFigurino() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ characterId, figurinoSheetId }: { characterId: number; figurinoSheetId: number | null }) =>
      apiFetch<CatalogCharacter>(`/api/admin/catalogo/personagens/${characterId}`, {
        method: "PATCH",
        body: buildCharacterFormData({ figurinoSheetId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
      queryClient.invalidateQueries({ queryKey: ["catalogo-elenco-busca"] });
    },
  });
}

/** Vincula/desvincula a ficha de figurino de um item AVULSO do catálogo (fase 1). */
export function useSetItemFigurino() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ itemId, figurinoSheetId }: { itemId: number; figurinoSheetId: number | null }) =>
      apiFetch<CatalogListItem>(`/api/admin/catalogo/${itemId}/figurino`, {
        method: "POST",
        body: JSON.stringify({ figurino_sheet_id: figurinoSheetId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
      queryClient.invalidateQueries({ queryKey: ["catalogo-elenco-busca"] });
    },
  });
}

/** Transforma um tema de UM personagem só em item avulso, herdando a ficha dele (fase 1). */
export function useFlattenToAvulso() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (itemId: number) =>
      apiFetch<CatalogListItem>(`/api/admin/catalogo/${itemId}/virar-avulso`, { method: "POST" }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
      queryClient.invalidateQueries({ queryKey: ["catalogo-elenco-busca"] });
    },
  });
}

/** Realoca em massa Personagens para um novo Tema pai (feature 186, US4). */
export function useMoveCharactersBulk() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ characterIds, targetItemId }: { characterIds: number[]; targetItemId: number }) =>
      apiFetch<{ moved: number }>("/api/admin/catalogo/personagens/mover-em-massa", {
        method: "POST",
        body: JSON.stringify({ character_ids: characterIds, target_item_id: targetItemId }),
      }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["admin-catalogo"] });
    },
  });
}
