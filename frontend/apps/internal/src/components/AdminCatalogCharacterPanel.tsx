import { useEffect, useMemo, useState } from "react";
import { assetUrl, ApiRequestError } from "@manto/api-client";
import { Button, Card, CardContent, CardHeader, CardTitle, cn, Foto } from "@manto/ui";
import {
  useAdminCatalogo,
  useAdoptItemAsCharacter,
  useCreateCharacter,
  useDeleteCharacter,
  useReuseCharacter,
  useSetOwnPage,
  useToggleOwnPage,
  useUpdateCharacter,
  type CatalogCharacter,
  useSetItemFigurino,
  useFlattenToAvulso,
} from "../lib/adminCatalogo";
import { useFigurinoSheets } from "../lib/figurino";
import { FigurinoPicker } from "./FigurinoPicker";

const LABEL = "mb-1 block text-xs font-medium text-muted";
const INPUT = "h-10 w-full rounded-md border border-line bg-panel px-2 text-sm text-ink";

interface AdminCatalogCharacterPanelProps {
  itemId: number;
  characters: CatalogCharacter[];
  /**
   * Personagem sob o ponteiro enquanto uma foto da galeria está sendo arrastada. Quem detecta
   * o alvo é o card arrastado (`CatalogPhotoManager`), pelo atributo `data-catalog-character-drop`
   * marcado aqui; este painel só desenha o realce e mostra o resultado.
   */
  photoDropTargetId?: number | null;
  /** Personagem com adoção de foto em andamento — mostra o spinner sobre a miniatura. */
  adoptingCharacterId?: number | null;
  /** Erro da última adoção de foto por arraste. */
  photoDropError?: string | null;
  /** Ficha própria do item quando ele é avulso (fase 1). */
  itemFigurinoSheetId?: number | null;
}

interface DraftState {
  name: string;
  videoUrl: string;
  figurinoSheetId: number | null;
  photo: File | null;
}

const EMPTY_DRAFT: DraftState = { name: "", videoUrl: "", figurinoSheetId: null, photo: null };

/**
 * Busca de itens do catálogo para vincular/adotar (feature 209). O próprio tema fica de
 * fora; item que já é página de alguém ou que tem elenco próprio (é um tema) APARECE na
 * lista, mas bloqueado e com o motivo no lugar do botão. Esconder em silêncio fazia
 * "Nenhum item disponível" significar tanto "não existe" quanto "existe mas não pode" —
 * quem organiza o catálogo não tinha como saber a diferença (caso Cinderella: a versão
 * Desenho é um tema com elenco próprio e sumia da busca sem explicação). O backend valida
 * as mesmas regras de novo.
 *
 * Exportado para a conferência de tela da feature 300: a lógica de tempo desta busca — pausa ×
 * lista anterior × ida ao servidor — só se prova rodando, e o painel inteiro exige sessão.
 */
export function CatalogItemSearch({
  temaId,
  actionLabel,
  pending,
  onPick,
}: {
  temaId: number;
  actionLabel: string;
  pending: boolean;
  onPick: (itemId: number) => void;
}) {
  const [query, setQuery] = useState("");
  // Pausa antes de consultar (Princípio XII.5): cada tecla disparava uma varredura do catálogo
  // inteiro cujo resultado era descartado menos os 8 primeiros. 300 ms é o mesmo intervalo que o
  // `AgruparEventosDialog` já usa; o mínimo de 2 caracteres continua sendo o de hoje, então a
  // tela não passa a exigir mais do que exigia.
  const [buscaComPausa, setBuscaComPausa] = useState("");
  useEffect(() => {
    const t = setTimeout(() => setBuscaComPausa(query.trim()), 300);
    return () => clearTimeout(t);
  }, [query]);
  const list = useAdminCatalogo({ q: buscaComPausa || undefined });

  const results = useMemo(
    () =>
      (list.data?.items ?? [])
        .filter((item) => item.id !== temaId)
        .map((item) => ({
          item,
          blockedReason:
            item.characters_total > 0
              ? "É um tema com elenco próprio — não pode virar personagem de outro tema."
              : item.parte_de_tema
                ? `Já é a página de um personagem no tema “${item.parte_de_tema.tema_name}”.`
                : null,
        }))
        .slice(0, 8),
    [list.data, temaId],
  );

  // Linha com botão só quando ela corresponde ao que está digitado AGORA. Sem esta guarda, a
  // combinação pausa + "manter a lista anterior" mostrava, com o botão Adotar/Vincular ativo,
  // os 8 primeiros itens do catálogo SEM FILTRO (enquanto a pausa não dispara) ou os resultados
  // da busca ANTERIOR (enquanto a nova não chega) — e a lista trocava as linhas no lugar, então o
  // clique mirado num item podia cair em outro (revisão pré-deploy da 300). Não basta olhar
  // `isPlaceholderData`: o catálogo sem filtro é dado real, não placeholder.
  const buscando = buscaComPausa !== query.trim() || list.isPlaceholderData || list.isLoading;

  return (
    <div className="space-y-2">
      <input
        type="search"
        className={INPUT}
        placeholder="Buscar item do catálogo…"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      {query.trim().length >= 2 && (
        <ul className="max-h-56 divide-y divide-line overflow-y-auto rounded-md border border-line">
          {!buscando && !list.isError && results.map(({ item, blockedReason }) => (
            <li key={item.id} className="flex items-center gap-2 p-2">
              <span
                className={cn(
                  "h-9 w-9 flex-none overflow-hidden rounded bg-surface-2",
                  blockedReason && "opacity-50",
                )}
              >
                <Foto
                  src={assetUrl(item.cover_url, { largura: 128 })}
                  alt=""
                  loading="lazy"
                  className="h-full w-full object-cover"
                  fallback={null}
                />
              </span>
              <span className="min-w-0 flex-1">
                <span
                  className={cn("block truncate text-sm", blockedReason ? "text-muted" : "text-ink")}
                >
                  {item.name}
                </span>
                {blockedReason && <span className="block text-xs text-muted">{blockedReason}</span>}
              </span>
              {!blockedReason && (
                <Button
                  variant="outline"
                  size="sm"
                  loading={pending}
                  onClick={() => onPick(item.id)}
                >
                  {actionLabel}
                </Button>
              )}
            </li>
          ))}
          {buscando && <li className="p-2 text-xs text-muted">Buscando…</li>}
          {!buscando && list.isError && (
            <li className="p-2 text-xs text-red" role="alert">
              Não foi possível buscar agora. Tente de novo em instantes.
            </li>
          )}
          {!buscando && !list.isError && results.length === 0 && (
            <li className="p-2 text-xs text-muted">Nenhum item encontrado para “{query}”.</li>
          )}
        </ul>
      )}
    </div>
  );
}

/** Controles da "página única" de um personagem (feature 209, caso Coelho). */
function OwnPageControls({
  itemId,
  character,
}: {
  itemId: number;
  character: CatalogCharacter;
}) {
  const setOwnPage = useSetOwnPage(itemId);
  const togglePage = useToggleOwnPage(itemId);
  const [linking, setLinking] = useState(false);
  const own = character.own_item;

  if (own) {
    return (
      <div className="space-y-1.5">
        <label className={LABEL}>Página própria</label>
        <div className="flex flex-wrap items-center gap-3 text-sm">
          <label className="flex items-center gap-2 text-ink">
            <input
              type="checkbox"
              checked={own.is_active}
              disabled={togglePage.isPending}
              onChange={(e) =>
                togglePage.mutate({ characterId: character.id, enabled: e.target.checked })
              }
            />
            Página única (aparece na vitrine e na busca)
          </label>
          <a
            href={`/catalogo/${own.slug}`}
            target="_blank"
            rel="noopener noreferrer"
            className="text-xs text-accent hover:underline"
          >
            Abrir página ↗
          </a>
          <button
            type="button"
            className="text-xs text-muted hover:text-red"
            onClick={() => setOwnPage.mutate({ characterId: character.id, ownItemId: null })}
          >
            Desvincular
          </button>
        </div>
        <p className="text-xs text-muted">
          Desmarcar esconde a página da vitrine sem apagar nada — o personagem continua no
          elenco deste tema.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-1.5">
      <label className={LABEL}>Página própria</label>
      {linking ? (
        <CatalogItemSearch
          temaId={itemId}
          actionLabel="Vincular"
          pending={setOwnPage.isPending}
          onPick={(pickedId) =>
            setOwnPage.mutate(
              { characterId: character.id, ownItemId: pickedId },
              { onSuccess: () => setLinking(false) },
            )
          }
        />
      ) : (
        <Button variant="outline" size="sm" onClick={() => setLinking(true)}>
          Vincular a um item existente…
        </Button>
      )}
      <p className="text-xs text-muted">
        Sem página própria, o personagem existe só no elenco do tema (não aparece na busca).
      </p>
    </div>
  );
}

/**
 * Troca do nome do personagem ali mesmo (feature 377). Antes não havia como corrigir o nome
 * depois de criado: quem errava excluía e refazia o personagem e perdia foto, ficha e página
 * própria junto. O slug não muda de propósito — é o endereço já publicado. Ocupa a largura toda
 * da linha porque, no celular, a coluna do nome é estreita demais para um campo de texto.
 */
function RenameCharacterForm({
  itemId,
  character,
  onDone,
}: {
  itemId: number;
  character: CatalogCharacter;
  onDone: () => void;
}) {
  const updateCharacter = useUpdateCharacter(itemId);
  const [value, setValue] = useState(character.name);
  const [error, setError] = useState<string | null>(null);

  function save() {
    const clean = value.trim();
    if (clean === character.name) {
      onDone();
      return;
    }
    setError(null);
    updateCharacter.mutate(
      { id: character.id, input: { name: clean } },
      {
        onSuccess: onDone,
        onError: (err) => {
          setError(err instanceof ApiRequestError ? err.message : "Não foi possível salvar o nome.");
        },
      },
    );
  }

  return (
    <div className="mt-2 space-y-2 rounded-md bg-surface-2/50 p-3">
      <label className={LABEL} htmlFor={`nome-personagem-${character.id}`}>
        Nome do personagem
      </label>
      <input
        id={`nome-personagem-${character.id}`}
        className={INPUT}
        value={value}
        autoFocus
        disabled={updateCharacter.isPending}
        onChange={(e) => setValue(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") save();
          if (e.key === "Escape") onDone();
        }}
      />
      {error && (
        <p className="text-xs text-red" role="alert">
          {error}
        </p>
      )}
      <div className="flex justify-end gap-2">
        <Button
          variant="outline"
          size="sm"
          disabled={updateCharacter.isPending}
          onClick={onDone}
        >
          Cancelar
        </Button>
        <Button size="sm" loading={updateCharacter.isPending} onClick={save}>
          Salvar nome
        </Button>
      </div>
    </div>
  );
}

/** Painel de gerenciamento de Personagens filhos de um Tema (feature 185, FR-010). */
export function AdminCatalogCharacterPanel({
  itemId,
  characters,
  photoDropTargetId = null,
  adoptingCharacterId = null,
  photoDropError = null,
  itemFigurinoSheetId = null,
}: AdminCatalogCharacterPanelProps) {
  const figurinoQuery = useFigurinoSheets();
  const createCharacter = useCreateCharacter(itemId);
  const updateCharacter = useUpdateCharacter(itemId);
  const deleteCharacter = useDeleteCharacter(itemId);

  const [draft, setDraft] = useState<DraftState>(EMPTY_DRAFT);
  const [fieldError, setFieldError] = useState<string | null>(null);
  const [expandedId, setExpandedId] = useState<number | null>(null);
  const [renamingId, setRenamingId] = useState<number | null>(null);
  const [showAdopt, setShowAdopt] = useState(false);
  const adoptItem = useAdoptItemAsCharacter(itemId);
  const reuseCharacter = useReuseCharacter();
  const [reuseError, setReuseError] = useState<string | null>(null);
  const setItemFigurino = useSetItemFigurino();
  const flattenToAvulso = useFlattenToAvulso();
  const [itemFichaError, setItemFichaError] = useState<string | null>(null);

  // O tipo do item É a presença de elenco — não existe flag no banco (fase 1).
  const isAvulso = characters.length === 0;
  const isTemaDeUmSo = characters.length === 1;

  const sorted = [...characters].sort((a, b) => a.position - b.position);
  const figurinoSheets = figurinoQuery.data?.items ?? [];

  function handleCreate() {
    setFieldError(null);
    createCharacter.mutate(
      {
        name: draft.name,
        videoUrl: draft.videoUrl,
        figurinoSheetId: draft.figurinoSheetId,
        photo: draft.photo ?? undefined,
      },
      {
        onSuccess: () => setDraft(EMPTY_DRAFT),
        onError: (err) => {
          if (err instanceof ApiRequestError) setFieldError(err.message);
        },
      },
    );
  }

  function moveCharacter(index: number, direction: -1 | 1) {
    const target = index + direction;
    if (target < 0 || target >= sorted.length) return;
    const a = sorted[index];
    const b = sorted[target];
    updateCharacter.mutate({ id: a.id, input: { name: a.name, position: b.position } });
    updateCharacter.mutate({ id: b.id, input: { name: b.name, position: a.position } });
  }

  function handleRemove(character: CatalogCharacter) {
    if (!window.confirm(`Excluir o personagem "${character.name}"? Esta ação não pode ser desfeita.`)) {
      return;
    }
    deleteCharacter.mutate(character.id);
  }

  return (
    <Card>
      <CardHeader>
        <CardTitle>Personagens</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        {/* Tipo do item e o que ele aceita (fase 1). Item avulso veste ficha própria; tema
            monta elenco e a ficha pertence a cada personagem. Era a distinção invisível que
            levava a criar um "elenco" de um personagem só dentro do próprio item. */}
        {isAvulso ? (
          <div className="space-y-2 rounded-md border border-dashed border-line p-3">
            <p className="text-xs font-semibold text-muted">
              Item avulso · ficha de figurino
            </p>
            <p className="text-xs text-muted">
              Este item não tem elenco — ele se contrata sozinho, então a ficha do figurino é
              dele mesmo. Ao montar um elenco, ele vira um tema e a ficha passa a ser de
              cada personagem.
            </p>
            <FigurinoPicker
              value={itemFigurinoSheetId}
              ariaLabel="Ficha de figurino deste item"
              disabled={setItemFigurino.isPending}
              onChange={(sheetId) => {
                setItemFichaError(null);
                setItemFigurino.mutate(
                  { itemId, figurinoSheetId: sheetId },
                  {
                    onError: (err) => {
                      if (err instanceof ApiRequestError) setItemFichaError(err.message);
                    },
                  },
                );
              }}
            />
            {itemFichaError && (
              <p className="text-xs text-red" role="alert">
                {itemFichaError}
              </p>
            )}
          </div>
        ) : (
          isTemaDeUmSo && (
            <div className="space-y-2 rounded-md border border-dashed border-line p-3">
              <p className="text-xs font-semibold text-muted">Tema com um personagem só</p>
              <p className="text-xs text-muted">
                Se “{sorted[0]?.name}” é o próprio item e não um elenco, transforme em item
                avulso: o personagem sai, o item herda a ficha dele e a vitrine deixa de
                mostrar um “Elenco Individual” repetindo a mesma foto da capa.
              </p>
              <Button
                variant="outline"
                size="sm"
                loading={flattenToAvulso.isPending}
                onClick={() => {
                  setItemFichaError(null);
                  flattenToAvulso.mutate(itemId, {
                    onError: (err) => {
                      if (err instanceof ApiRequestError) setItemFichaError(err.message);
                    },
                  });
                }}
              >
                Transformar em item avulso
              </Button>
              {itemFichaError && (
                <p className="text-xs text-red" role="alert">
                  {itemFichaError}
                </p>
              )}
            </div>
          )
        )}
        {sorted.length > 0 && (
          <p className="text-xs text-muted">
            Dica: arraste uma foto <strong>já salva</strong> da galeria acima até um personagem
            para usá-la como foto dele (fotos recém-adicionadas precisam ser salvas antes).
          </p>
        )}
        {photoDropError && (
          <p className="text-xs text-red" role="alert">
            {photoDropError}
          </p>
        )}
        {sorted.length > 0 && (
          <ul className="space-y-3">
            {sorted.map((character, idx) => (
              <li
                key={character.id}
                // Zona de soltura do arraste de fotos — o atributo é lido pelo hit-test em
                // `CatalogPhotoManager` (constante `CATALOG_CHARACTER_DROP_ATTR`).
                data-catalog-character-drop={character.id}
                className={`rounded-md border-b border-line pb-3 transition-shadow duration-200 last:border-none ${
                  photoDropTargetId === character.id ? "ring-2 ring-accent" : ""
                }`}
              >
                <div className="flex items-center gap-3">
                  <div className="relative h-12 w-12 flex-none overflow-hidden rounded-md bg-surface-2">
                    <Foto
                      src={assetUrl(character.photo_url, { largura: 128 })}
                      alt=""
                      loading="lazy"
                      className="h-full w-full object-cover"
                      fallback={null}
                    />
                    {adoptingCharacterId === character.id && (
                      <span className="absolute inset-0 flex items-center justify-center bg-panel/70 text-xs">
                        …
                      </span>
                    )}
                  </div>
                  <div className="min-w-0 flex-1">
                    <div className="flex min-w-0 items-center gap-1">
                      <p className="truncate text-sm font-medium text-ink">{character.name}</p>
                      <button
                        type="button"
                        onClick={() =>
                          setRenamingId((prev) => (prev === character.id ? null : character.id))
                        }
                        className="flex-none rounded px-1 text-sm text-muted hover:text-ink"
                        aria-label={`Alterar o nome de ${character.name}`}
                        title="Alterar o nome"
                      >
                        ✎
                      </button>
                    </div>
                    <div className="mt-0.5 flex flex-wrap items-center gap-1.5">
                      {/* O selo é o próprio atalho para vincular: é nele que o olho bate ao
                          procurar o que está faltando, e sem isso a ação só existe atrás do
                          botão "Ficha & página" — dá a impressão de que não dá para vincular
                          depois de criar o personagem. */}
                      <button
                        type="button"
                        onClick={() =>
                          setExpandedId((prev) => (prev === character.id ? null : character.id))
                        }
                        title={
                          character.figurino_sheet_id
                            ? "Trocar a ficha de figurino deste personagem"
                            : "Vincular uma ficha de figurino a este personagem"
                        }
                        className={`rounded-full px-2 py-0.5 text-xs font-medium underline-offset-2 hover:underline ${
                          character.figurino_sheet_id
                            ? "bg-green-soft text-green"
                            : "bg-red-soft text-red"
                        }`}
                      >
                        {character.figurino_sheet_id
                          ? `✓ ${
                              figurinoSheets.find((f) => f.id === character.figurino_sheet_id)
                                ?.character_name ?? "figurino vinculado"
                            }`
                          : "⚠ Sem ficha vinculada — vincular"}
                      </button>
                      {character.own_item && (
                        <span
                          className={`rounded-full px-2 py-0.5 text-xs font-medium ${
                            character.own_item.is_active
                              ? "bg-accent-soft text-accent-dark"
                              : "bg-surface-2 text-muted"
                          }`}
                        >
                          {character.own_item.is_active ? "🔗 página única" : "🔗 página oculta"}
                        </span>
                      )}
                    </div>
                  </div>
                  <div className="flex items-center gap-1">
                    <Button
                      variant={expandedId === character.id ? "default" : "outline"}
                      size="sm"
                      onClick={() =>
                        setExpandedId((prev) => (prev === character.id ? null : character.id))
                      }
                    >
                      Ficha & página
                    </Button>
                    <button
                      type="button"
                      className="text-muted disabled:opacity-30"
                      disabled={idx === 0}
                      onClick={() => moveCharacter(idx, -1)}
                      aria-label="Mover para cima"
                    >
                      ‹
                    </button>
                    <button
                      type="button"
                      className="text-muted disabled:opacity-30"
                      disabled={idx === sorted.length - 1}
                      onClick={() => moveCharacter(idx, 1)}
                      aria-label="Mover para baixo"
                    >
                      ›
                    </button>
                    <button
                      type="button"
                      className="text-red"
                      onClick={() => handleRemove(character)}
                      aria-label={`Excluir ${character.name}`}
                    >
                      ✕
                    </button>
                  </div>
                </div>

                {renamingId === character.id && (
                  <RenameCharacterForm
                    itemId={itemId}
                    character={character}
                    onDone={() => setRenamingId(null)}
                  />
                )}

                {expandedId === character.id && (
                  <div className="mt-2 space-y-3 rounded-md bg-surface-2/50 p-3">
                    <div>
                      <label className={LABEL}>Ficha de figurino</label>
                      <FigurinoPicker
                        value={character.figurino_sheet_id}
                        characterName={character.name}
                        disabled={updateCharacter.isPending}
                        onChange={(sheetId) =>
                          updateCharacter.mutate({
                            id: character.id,
                            input: { figurinoSheetId: sheetId },
                          })
                        }
                      />
                    </div>
                    <OwnPageControls itemId={itemId} character={character} />
                  </div>
                )}
              </li>
            ))}
          </ul>
        )}

        {/* Reaproveitar vem ANTES de "novo personagem" de propósito: o Gatuno que já existe na
            Gabby não deve ser recadastrado na Gabby Humanizada — é o mesmo figurino físico, e
            recriá-lo quebraria a conta de "em quantos temas este personagem é usado". */}
        <div className="space-y-2 rounded-md border border-dashed border-line p-3">
          <p className="text-xs font-semibold text-muted">
            Reaproveitar personagem que já existe
          </p>
          <p className="text-xs text-muted">
            Busque pela <strong>ficha de figurino</strong> — é ela que diz que é o mesmo
            personagem. Ele entra no elenco deste tema com a foto e o nome que já tem, sem
            duplicar nada.
          </p>
          <FigurinoPicker
            value={null}
            ariaLabel="Buscar ficha para reaproveitar o personagem"
            disabled={reuseCharacter.isPending}
            onChange={(sheetId) => {
              if (sheetId === null) return;
              setReuseError(null);
              reuseCharacter.mutate(
                { temaId: itemId, figurinoSheetId: sheetId },
                {
                  onError: (err) => {
                    if (err instanceof ApiRequestError) setReuseError(err.message);
                  },
                },
              );
            }}
          />
          {reuseError && (
            <p className="text-xs text-red" role="alert">
              {reuseError}
            </p>
          )}
        </div>

        <div className="space-y-2 rounded-md border border-dashed border-line p-3">
          <p className="text-xs font-semibold text-muted">Novo personagem</p>
          <div>
            <label className={LABEL} htmlFor="new-character-name">
              Nome
            </label>
            <input
              id="new-character-name"
              aria-label="Nome do personagem"
              className={INPUT}
              value={draft.name}
              onChange={(e) => setDraft((d) => ({ ...d, name: e.target.value }))}
            />
          </div>
          <div>
            <label className={LABEL} htmlFor="new-character-video-url">
              URL de vídeo (Drive/MP4/Vimeo)
            </label>
            <input
              id="new-character-video-url"
              aria-label="URL de vídeo do personagem"
              className={INPUT}
              value={draft.videoUrl}
              onChange={(e) => setDraft((d) => ({ ...d, videoUrl: e.target.value }))}
            />
          </div>
          <div>
            <label className={LABEL}>Foto</label>
            <input
              type="file"
              accept="image/jpeg,image/png,image/webp"
              className="text-sm text-ink"
              onChange={(e) => setDraft((d) => ({ ...d, photo: e.target.files?.[0] ?? null }))}
            />
          </div>
          <div>
            <label className={LABEL}>Ficha de figurino</label>
            <FigurinoPicker
              value={draft.figurinoSheetId}
              characterName={draft.name}
              onChange={(sheetId) => setDraft((d) => ({ ...d, figurinoSheetId: sheetId }))}
            />
          </div>
          {fieldError && <p className="text-xs text-red">{fieldError}</p>}
          <Button
            variant="outline"
            size="sm"
            loading={createCharacter.isPending}
            disabled={!draft.name.trim()}
            onClick={handleCreate}
          >
            + Adicionar personagem
          </Button>
        </div>

        <div className="space-y-2 rounded-md border border-dashed border-line p-3">
          <p className="text-xs font-semibold text-muted">
            Adotar item existente como personagem
          </p>
          <p className="text-xs text-muted">
            Para itens que já têm página própria no catálogo (ex.: Coelho Branco → tema
            Alice): o item entra no elenco deste tema e CONTINUA com página e busca próprias.
          </p>
          {showAdopt ? (
            <CatalogItemSearch
              temaId={itemId}
              actionLabel="Adotar"
              pending={adoptItem.isPending}
              onPick={(pickedId) =>
                adoptItem.mutate(pickedId, {
                  onSuccess: () => setShowAdopt(false),
                  onError: (err) => {
                    if (err instanceof ApiRequestError) setFieldError(err.message);
                  },
                })
              }
            />
          ) : (
            <Button variant="outline" size="sm" onClick={() => setShowAdopt(true)}>
              🔗 Buscar item para adotar…
            </Button>
          )}
        </div>
      </CardContent>
    </Card>
  );
}
