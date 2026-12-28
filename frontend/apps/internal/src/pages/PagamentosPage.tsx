import { useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { ChevronLeft, ChevronRight, Search, Trash2, X } from "lucide-react";
import {
  Button,
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  ConfirmDialog,
  Input,
  PageHeader,
  Skeleton,
  cn,
} from "@manto/ui";
import {
  STATUS_AGUARDANDO,
  descontoEsperado,
  esperadoDoValorFechado,
  usePagamentos,
  useBulkPaymentAction,
  useExportPagamentosCsv,
  type PagamentoItem,
  type BulkPaymentAction,
} from "../lib/financeiro";
import {
  ANTERIORES_LABEL,
  BULK_ACTION_LABELS,
  BULK_ACTION_SHORT_LABELS,
  BUCKET_LABELS,
  BUCKET_ORDER,
  BUCKET_TONE,
  brl,
  bucketOf,
  currentMonth,
  filterLabel,
  isSelectable,
  itemKey,
  matchesFilter,
  matchesSearch,
  monthLabel,
  searchIndexOf,
  searchTerms,
  shiftMonth,
  type PagamentoBucket,
  type PagamentoFilter,
} from "../lib/pagamentos";
import { CartaoFiltro } from "../components/CartaoFiltro";
import { PagamentoCard, PagamentoRow } from "../components/Pagamentos/PagamentoItemViews";
import { SalaryAdvancesDialog } from "../components/Pagamentos/SalaryAdvancesDialog";
import { AlteracoesDepoisDoBanco } from "../components/Pagamentos/AlteracoesDepoisDoBanco";
import { ResumoLoteCora, type ResultadoCora } from "../components/Pagamentos/ResumoLoteCora";
import {
  CORA_LIMITE_LOTE,
  csvDoLote,
  itensParaCora,
  montarLoteCora,
  nomeArquivoCora,
} from "../lib/coraCsv";

/** Baixa um texto gerado no navegador como arquivo (mesmo caminho do `useExportPagamentosCsv`). */
function baixarTexto(conteudo: string, arquivo: string, tipo: string) {
  const url = URL.createObjectURL(new Blob([conteudo], { type: tipo }));
  const a = document.createElement("a");
  a.href = url;
  a.download = arquivo;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

/** Contagem dos cartões-filtro desta tela (o cartão é compartilhado com Gastos Extras). */
const UNIDADE_ITEM = ["item", "itens"] as const;

interface PagamentoBulkBarProps {
  count: number;
  /** Soma dos itens marcados, formatada com `@manto/money` na exibição. */
  total: number;
  /** Marcados que a busca/filtro esconderam — a ação em lote os inclui, então precisa avisar. */
  hiddenCount: number;
  /** Ação em execução agora — só o botão dela mostra spinner (Princípio V). */
  runningAction: BulkPaymentAction | null;
  onAction: (action: BulkPaymentAction) => void;
  /** Pede a confirmação da exclusão — quem abre o diálogo é a página, não a barra. */
  onRequestDelete: () => void;
  onClear: () => void;
}

/**
 * Barra de ações em massa da planilha — aparece assim que há 1+ itens marcados e some ao voltar
 * a 0. Segue o padrão de `CatalogBulkActionBar` (feature 186), com a diferença de mostrar a soma
 * monetária da seleção, que é o número que o financeiro confere antes de disparar o lote.
 *
 * No celular ela é **rodapé fixo** (feature 226): ancorada no topo da tabela, a barra saía da
 * tela no primeiro rolar e o operador marcava itens sem ver o que fazer com eles. No desktop
 * continua no lugar de sempre, no topo da lista.
 */
function PagamentoBulkBar({
  count,
  total,
  hiddenCount,
  runningAction,
  onAction,
  onRequestDelete,
  onClear,
}: PagamentoBulkBarProps) {
  const shouldReduceMotion = useReducedMotion();
  const busy = runningAction !== null;

  return (
    <AnimatePresence>
      {count > 0 && (
        <motion.div
          initial={shouldReduceMotion ? false : { opacity: 0, y: 8 }}
          animate={{ opacity: 1, y: 0 }}
          exit={shouldReduceMotion ? undefined : { opacity: 0, y: 8 }}
          transition={{ duration: shouldReduceMotion ? 0 : 0.2, ease: "easeOut" }}
          className={cn(
            "flex flex-wrap items-center gap-2 border-accent px-3 py-2.5",
            // Rodapé fixo no celular. Fundo OPACO (`bg-panel`): `accent-soft` é translúcido de
            // propósito e deixaria os cartões passarem por baixo da barra.
            // Feature 385: abaixo de `lg` fica acima da barra de ícones, que já cobre a área segura.
            "fixed inset-x-0 bottom-[var(--barra-inferior,0px)] z-30 border-t-2 bg-panel shadow-lg",
            "pb-2.5 lg:pb-[calc(0.625rem+env(safe-area-inset-bottom))]",
            "xl:static xl:z-auto xl:border-b-2 xl:border-t-0 xl:bg-accent-soft xl:pb-2.5 xl:shadow-none",
          )}
        >
          {/* No celular o resumo ocupa a linha inteira e os botões vêm embaixo, em UMA linha
              (rótulo curto + ícone) — é o que mantém a barra em ~80px em vez de 146px. */}
          <div className="flex w-full flex-wrap items-baseline gap-x-2 xl:mr-1 xl:w-auto">
            <span className="text-sm font-bold tabular-nums text-ink">
              {count} selecionado{count === 1 ? "" : "s"} • {brl(total)}
            </span>
            {hiddenCount > 0 && (
              <span className="text-[11px] font-semibold text-muted">
                ({hiddenCount} fora do filtro/busca)
              </span>
            )}
          </div>
          {(Object.keys(BULK_ACTION_LABELS) as Array<keyof typeof BULK_ACTION_LABELS>).map(
            (action) => (
              <Button
                key={action}
                size="sm"
                className="h-11 xl:h-9"
                variant={action === "pago" ? "default" : "outline"}
                loading={runningAction === action}
                disabled={busy && runningAction !== action}
                onClick={() => onAction(action)}
              >
                <span className="xl:hidden">{BULK_ACTION_SHORT_LABELS[action]}</span>
                <span className="hidden xl:inline">{BULK_ACTION_LABELS[action]}</span>
              </Button>
            ),
          )}
          <Button
            size="sm"
            variant="ghost"
            className="h-11 w-11 px-0 text-red xl:h-9 xl:w-auto xl:px-3"
            aria-label="Excluir selecionados"
            loading={runningAction === "delete"}
            disabled={busy && runningAction !== "delete"}
            onClick={onRequestDelete}
          >
            <Trash2 className="h-4 w-4 xl:hidden" aria-hidden />
            <span className="hidden xl:inline">Excluir</span>
          </Button>
          <Button
            size="sm"
            variant="ghost"
            className="h-11 w-11 px-0 xl:h-9 xl:w-auto xl:px-3"
            aria-label="Limpar seleção"
            disabled={busy}
            onClick={onClear}
          >
            <X className="h-4 w-4 xl:hidden" aria-hidden />
            <span className="hidden xl:inline">Limpar seleção</span>
          </Button>
        </motion.div>
      )}
    </AnimatePresence>
  );
}

export function PagamentosPage() {
  // Estado na URL (feature 267): permite o detalhe do evento linkar para o mês e o item certos.
  // ⚠️ Mês da PLANILHA = mês da REALIZAÇÃO do evento (`start_at`), diferente do mês da tela de
  // Comissões (que é o da venda). Um evento vendido em maio e realizado em agosto tem os dois
  // links em meses diferentes — usar o mesmo entrega tela vazia.
  const [searchParams, setSearchParams] = useSearchParams();
  const month = searchParams.get("mes") || currentMonth();
  const search = searchParams.get("busca") || "";
  const [selected, setSelected] = useState<Record<string, PagamentoItem>>({});
  const [filter, setFilter] = useState<PagamentoFilter>(null);

  function atualizarUrl(mudancas: Record<string, string | null>) {
    const proximo = new URLSearchParams(searchParams);
    for (const [chave, valor] of Object.entries(mudancas)) {
      if (valor) proximo.set(chave, valor);
      else proximo.delete(chave);
    }
    setSearchParams(proximo, { replace: true });
  }

  const setSearch = (valor: string) => atualizarUrl({ busca: valor || null });
  /**
   * Adiantamentos: guardamos só o **id** do lançamento de salário e derivamos o item da query
   * (nunca uma cópia em estado). O diálogo grava adiantamento e remove adiantamento — com um
   * instantâneo, ele seguiria mostrando o total anterior depois de gravar. O `open` é separado
   * do id para a janela poder animar a saída antes de desmontar.
   */
  const [advanceSalaryId, setAdvanceSalaryId] = useState<number | null>(null);
  const [advanceOpen, setAdvanceOpen] = useState(false);
  /** Confirmação da exclusão em lote — ver `ConfirmDialog` no fim do arquivo. */
  const [confirmDelete, setConfirmDelete] = useState(false);
  /** Resumo do último CSV do Cora — fica na tela até ser fechado ou o mês mudar. */
  const [resultadoCora, setResultadoCora] = useState<ResultadoCora | null>(null);

  const query = usePagamentos(month);
  const bulkAction = useBulkPaymentAction();
  const exportCsv = useExportPagamentosCsv();

  const data = query.data;
  const items = useMemo(() => data?.items ?? [], [data]);
  const statusLabels = data?.status_labels;

  /** Índice de busca por item, montado uma vez por resposta da API (não por tecla digitada). */
  const searchIndex = useMemo(() => {
    const index = new Map<string, string>();
    items.forEach((item) => index.set(itemKey(item), searchIndexOf(item, statusLabels ?? {})));
    return index;
  }, [items, statusLabels]);

  const terms = useMemo(() => searchTerms(search), [search]);

  /** Quantos itens há em cada faixa — alimenta o subtítulo dos cards de filtro. */
  const counts = useMemo(() => {
    const acc: Record<PagamentoBucket | "anteriores", number> = {
      pago: 0,
      no_banco: 0,
      pendente: 0,
      futuro: 0,
      aguardando: 0,
      anteriores: 0,
    };
    items.forEach((item) => {
      acc[bucketOf(item)] += 1;
      if (item.de_mes_anterior) acc.anteriores += 1;
    });
    return acc;
  }, [items]);

  // Correção 331: o que este mês (passado) ainda tem em aberto também está na planilha do mês
  // atual. A regra é a do backend: Não pago ou No banco, já vencido, e só desde `atrasados_desde`.
  const mesAtual = data?.mes_atual;
  const emAbertoNoMesAtual =
    mesAtual && data?.atrasados_desde && month < mesAtual && month >= data.atrasados_desde
      ? items.filter((i) => (i.status === "nao_pago" || i.status === "no_banco") && !i.is_future)
          .length
      : 0;

  // Faixa (card de KPI) e busca se somam: o card recorta a situação, a busca recorta o texto.
  const visibleItems = useMemo(
    () =>
      items.filter((item) => {
        if (!matchesFilter(item, filter)) return false;
        if (terms.length === 0) return true;
        return matchesSearch(searchIndex.get(itemKey(item)) ?? "", terms);
      }),
    [items, filter, terms, searchIndex],
  );
  const visibleSelectable = visibleItems.filter(isSelectable);
  // 383: a diferença aguardando aprovação não soma, como nos cartões (FR-007).
  const visibleTotal = visibleItems.reduce(
    (sum, item) => (item.status === STATUS_AGUARDANDO ? sum : sum + item.amount),
    0,
  );

  const toggleSelect = (item: PagamentoItem) => {
    setSelected((prev) => {
      const key = itemKey(item);
      const next = { ...prev };
      if (next[key]) {
        delete next[key];
      } else {
        next[key] = item;
      }
      return next;
    });
  };

  const selectedItems = Object.values(selected);
  /** Soma monetária da seleção — exibida na barra em lote via `@manto/money` (Princípio VII). */
  const selectedTotal = selectedItems.reduce((sum, item) => sum + item.amount, 0);
  const visibleKeys = new Set(visibleItems.map(itemKey));
  const hiddenSelectedCount = selectedItems.filter((item) => !visibleKeys.has(itemKey(item))).length;

  // "Selecionar tudo" opera sobre o que está VISÍVEL: com um filtro ligado, marcar tudo marca
  // só aquela faixa, sem tocar no que já estava selecionado fora dela.
  const allVisibleSelected =
    visibleSelectable.length > 0 && visibleSelectable.every((i) => Boolean(selected[itemKey(i)]));

  const toggleSelectAll = () => {
    setSelected((prev) => {
      const next = { ...prev };
      visibleSelectable.forEach((item) => {
        if (allVisibleSelected) {
          delete next[itemKey(item)];
        } else {
          next[itemKey(item)] = item;
        }
      });
      return next;
    });
  };

  /** Clique no card: alterna a faixa; o card neutro (ou reclicar o ativo) limpa o filtro. */
  const handleFilterClick = (bucket: PagamentoFilter) => {
    setFilter((prev) => (bucket === null || prev === bucket ? null : bucket));
  };

  const handleMonthChange = (nextMonth: string) => {
    if (!nextMonth) return;
    // Trocar o mês limpa a busca JUNTO, numa única escrita na URL: uma busca semeada por link
    // reaparecendo num mês onde ela não faz sentido pareceria filtro fantasma.
    atualizarUrl({ mes: nextMonth, busca: null });
    setSelected({});
    setFilter(null);
    setAdvanceOpen(false);
    setResultadoCora(null);
  };

  const openAdvances = (item: PagamentoItem) => {
    if (typeof item.id !== "number") return;
    setAdvanceSalaryId(item.id);
    setAdvanceOpen(true);
  };

  // O id sobrevive ao fechamento (para a animação de saída rodar), então o item continua
  // resolvível enquanto a janela desaparece.
  const advanceItem =
    advanceSalaryId === null
      ? undefined
      : items.find((item) => item.type === "salary" && item.id === advanceSalaryId);

  const runBulkAction = (action: BulkPaymentAction) => {
    bulkAction.mutate(
      {
        action,
        role_ids: selectedItems.filter((i) => i.type === "cache").map((i) => Number(i.id)),
        // 399: o desconto de material que a tela mostrou em cada cachê. Se o previsto mudou, o
        // backend pula a vaga e avisa — o Pix não sai com um valor e o sistema grava outro.
        role_descontos: selectedItems
          .filter((i) => i.type === "cache")
          .map((i) => ({ id: Number(i.id), desconto_esperado: descontoEsperado(i) })),
        salary_ids: selectedItems.filter((i) => i.type === "salary").map((i) => Number(i.id)),
        expense_ids: selectedItems.filter((i) => i.type === "expense").map((i) => Number(i.id)),
        parcela_ids: selectedItems.filter((i) => i.type === "expense_parcela").map((i) => Number(i.id)),
        diferenca_ids: selectedItems.filter((i) => i.type === "diferenca_cache").map((i) => Number(i.id)),
        recurring_ids: selectedItems.filter((i) => i.type === "recurring").map((i) => Number(i.id)),
        bv_itens: selectedItems
          .filter((i) => i.type === "bv")
          .map((i) => ({ id: Number(i.id), valor_esperado: i.amount })),
        fechados: selectedItems
          .filter((i) => i.type === "valor_fechado")
          .map((i) => ({ id: Number(i.id), ...esperadoDoValorFechado(i) })),
        commission_ids: selectedItems
          .filter((i) => i.type === "commission")
          .map((i) => String(i.id)),
        month,
      },
      {
        onSuccess: () => {
          setSelected({});
          setConfirmDelete(false);
        },
      },
    );
  };

  // `variables` da mutation em voo diz QUAL ação está rodando — assim só o botão clicado gira,
  // em vez de os quatro spinnerem juntos (Princípio V). Fora do `isPending` ele guarda o último
  // envio, por isso a guarda.
  const runningAction: BulkPaymentAction | null = bulkAction.isPending
    ? bulkAction.variables?.action ?? null
    : null;

  // Erro do lote de EXCLUSÃO fica dentro do diálogo (que continua aberto para nova tentativa);
  // a faixa de status abaixo do cabeçalho cuida das outras três ações.
  const deleteError =
    bulkAction.isError && bulkAction.variables?.action === "delete"
      ? bulkAction.error instanceof Error
        ? bulkAction.error.message
        : "Não foi possível excluir os itens selecionados."
      : null;

  /**
   * CSV de Pix em lote do Cora (feature 378). Monta no navegador, com os itens que a tela já tem:
   * a planilha já traz nome, chave Pix e valor de cada item, e o mês atual já inclui os atrasados.
   */
  const exportarParaCora = () => {
    const usouSelecao = selectedItems.length > 0;
    const lote = montarLoteCora(itensParaCora(selectedItems, visibleItems));
    if (lote.linhas.length === 0) {
      setResultadoCora({ tipo: "vazio", lote, usouSelecao });
      return;
    }
    if (lote.linhas.length > CORA_LIMITE_LOTE) {
      setResultadoCora({ tipo: "acima_do_limite", lote });
      return;
    }
    const arquivo = nomeArquivoCora(new Date());
    baixarTexto(csvDoLote(lote), arquivo, "text/csv;charset=utf-8");
    setResultadoCora({ tipo: "baixado", lote, arquivo });
  };

  const itemViewProps = (item: PagamentoItem) => ({
    item,
    statusLabels: statusLabels ?? {},
    month,
    selected: Boolean(selected[itemKey(item)]),
    selectable: isSelectable(item),
    onToggleSelect: toggleSelect,
    onOpenAdvances: openAdvances,
  });

  return (
    <div className="mx-auto max-w-[1400px] space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Planilha de Pagamentos"
        subtitle="Cachês, salários, gastos, BVs, comissões e contas recorrentes do mês"
        className="mb-0"
      />

      {/* Navegação de mês: as setas existem para o celular, onde acertar o seletor nativo de
          mês com o dedo é a parte mais difícil da tela. */}
      <div className="flex flex-wrap items-center gap-2">
        <div className="flex items-center gap-1">
          <Button
            variant="outline"
            size="sm"
            className="h-9 w-9 p-0"
            aria-label="Mês anterior"
            onClick={() => handleMonthChange(shiftMonth(month, -1))}
          >
            <ChevronLeft className="h-4 w-4" aria-hidden />
          </Button>
          <Input
            type="month"
            value={month}
            onChange={(e) => handleMonthChange(e.target.value)}
            className="h-9 w-[9.5rem]"
            aria-label="Mês de referência"
          />
          <Button
            variant="outline"
            size="sm"
            className="h-9 w-9 p-0"
            aria-label="Mês seguinte"
            onClick={() => handleMonthChange(shiftMonth(month, 1))}
          >
            <ChevronRight className="h-4 w-4" aria-hidden />
          </Button>
        </div>
        <Button
          variant="outline"
          size="sm"
          loading={exportCsv.isPending}
          onClick={() => exportCsv.mutate(month)}
        >
          Exportar CSV
        </Button>
        <Button
          variant="outline"
          size="sm"
          disabled={!data}
          title="Gera o CSV de Pix em lote do Cora com os itens selecionados ou, sem seleção, com os pendentes desta lista."
          onClick={exportarParaCora}
        >
          {selectedItems.length > 0 ? "Exportar seleção para o Cora" : "Exportar para o Cora"}
        </Button>
      </div>

      {resultadoCora && (
        <ResumoLoteCora resultado={resultadoCora} onFechar={() => setResultadoCora(null)} />
      )}

      {query.isLoading && (
        <div className="space-y-4">
          <Skeleton className="h-24 w-full" />
          <Skeleton className="h-96 w-full" />
        </div>
      )}

      {query.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar a planilha de pagamentos.
        </div>
      )}

      {data && (
        <>
          {/* "Total no período" ocupa a linha inteira no celular; as 4 faixas ficam num 2×2
              embaixo dele, em vez de um card órfão no fim da grade. "De meses anteriores" (331)
              só existe no mês atual com atraso, e também ocupa a linha inteira no celular. */}
          <div
            className={cn(
              "grid grid-cols-2 gap-2 sm:grid-cols-3 sm:gap-3",
              // 383: o cartão "Aguardando aprovação" só existe quando há diferença esperando.
              ["xl:grid-cols-5", "xl:grid-cols-6", "xl:grid-cols-7"][
                Number(counts.anteriores > 0) + Number(counts.aguardando > 0)
              ],
            )}
          >
            <CartaoFiltro
              label="Total no período"
              value={data.totals.total}
              count={items.length}
              tone={null}
              active={filter === null}
              dimmed={false}
              unidade={UNIDADE_ITEM}
              className="col-span-2 sm:col-span-1"
              onClick={() => handleFilterClick(null)}
            />
            {counts.anteriores > 0 && (
              <CartaoFiltro
                label={ANTERIORES_LABEL}
                value={data.totals.anteriores ?? 0}
                count={counts.anteriores}
                tone={BUCKET_TONE.pendente}
                unidade={UNIDADE_ITEM}
                active={filter === "anteriores"}
                dimmed={filter !== null && filter !== "anteriores"}
                className="col-span-2 sm:col-span-1"
                onClick={() => handleFilterClick("anteriores")}
              />
            )}
            {counts.aguardando > 0 && (
              <CartaoFiltro
                label={BUCKET_LABELS.aguardando}
                value={data.totals.aguardando ?? 0}
                count={counts.aguardando}
                tone={BUCKET_TONE.aguardando}
                unidade={UNIDADE_ITEM}
                active={filter === "aguardando"}
                dimmed={filter !== null && filter !== "aguardando"}
                className="col-span-2 sm:col-span-1"
                onClick={() => handleFilterClick("aguardando")}
              />
            )}
            {BUCKET_ORDER.map((bucket) => (
              <CartaoFiltro
                key={bucket}
                label={BUCKET_LABELS[bucket]}
                value={data.totals[bucket] ?? 0}
                count={counts[bucket]}
                tone={BUCKET_TONE[bucket]}
                unidade={UNIDADE_ITEM}
                active={filter === bucket}
                dimmed={filter !== null && filter !== bucket}
                onClick={() => handleFilterClick(bucket)}
              />
            ))}
          </div>

          {/* Feature 399: os cachês com desconto de material já entram líquidos em todos os totais;
              a faixa diz quanto saiu deles, para o total bater com a soma dos cachês cheios. */}
          {(data.totals.desconto_material ?? 0) > 0 && (
            <p className="rounded-md border border-line bg-surface-2 px-3 py-2 text-xs text-muted" role="note">
              Desconto de material nos cachês deste mês:{" "}
              <strong className="tabular-nums text-ink">{brl(data.totals.desconto_material)}</strong>. Os
              valores a pagar já estão com o desconto.{" "}
              <Link to="/financeiro/cobrancas-de-material" className="font-semibold text-blue hover:underline">
                Ver cobranças de material
              </Link>
            </p>
          )}

          <AlteracoesDepoisDoBanco
            alteracoes={data.alteracoes_pendentes ?? []}
            podeConferir={data.pode_conferir_alteracoes ?? false}
          />

          {mesAtual && emAbertoNoMesAtual > 0 && (
            <div className="flex flex-wrap items-center gap-x-3 gap-y-2 rounded-md border border-line bg-surface-2 px-3 py-2 text-xs text-muted">
              <span>
                {emAbertoNoMesAtual}{" "}
                {emAbertoNoMesAtual === 1
                  ? "item em aberto deste mês também aparece"
                  : "itens em aberto deste mês também aparecem"}{" "}
                na planilha de {monthLabel(mesAtual)}.
              </span>
              <Button variant="outline" size="sm" onClick={() => handleMonthChange(mesAtual)}>
                Ver {monthLabel(mesAtual)}
              </Button>
            </div>
          )}

          {/* Busca por qualquer dado da linha — a mesma da planilha antiga, agora varrendo o
              dado (e não o DOM), então ela vale igual para a tabela e para os cartões. */}
          <div className="flex flex-wrap items-center gap-2">
            <div className="relative min-w-0 flex-1 sm:max-w-lg">
              <Search
                className="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted"
                aria-hidden
              />
              <Input
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Buscar por evento, nome, função, valor, PIX, data…"
                aria-label="Buscar na planilha de pagamentos"
                autoComplete="off"
                className="pl-9 pr-10"
              />
              {search && (
                <button
                  type="button"
                  onClick={() => setSearch("")}
                  aria-label="Limpar busca"
                  title="Limpar busca"
                  className="absolute right-1 top-1/2 flex h-9 w-9 -translate-y-1/2 items-center justify-center rounded-md text-muted transition-colors hover:bg-surface-2 hover:text-ink"
                >
                  <X className="h-4 w-4" aria-hidden />
                </button>
              )}
            </div>
            {terms.length > 0 && (
              <span className="text-xs font-bold tabular-nums text-ink">
                {visibleItems.length} {visibleItems.length === 1 ? "item" : "itens"} ·{" "}
                {brl(visibleTotal)}
              </span>
            )}
          </div>

          <p aria-live="polite" className="sr-only">
            {filter || terms.length > 0
              ? `${visibleItems.length} de ${items.length} itens em exibição.`
              : "Nenhum filtro ativo."}
          </p>

          <Card>
            <CardHeader className="flex-row flex-wrap items-center justify-between gap-2 pb-2">
              <CardTitle className="text-base">
                Itens de {monthLabel(month)}
                {counts.anteriores > 0 ? " e de meses anteriores" : ""} ({visibleItems.length}
                {visibleItems.length !== items.length ? ` de ${items.length}` : ""})
              </CardTitle>
              {filter && (
                <Button variant="ghost" size="sm" onClick={() => setFilter(null)}>
                  Limpar filtro · {filterLabel(filter)} ✕
                </Button>
              )}
            </CardHeader>
            <CardContent className="p-0">
              <PagamentoBulkBar
                count={selectedItems.length}
                total={selectedTotal}
                hiddenCount={hiddenSelectedCount}
                runningAction={runningAction}
                onAction={runBulkAction}
                onRequestDelete={() => setConfirmDelete(true)}
                onClear={() => setSelected({})}
              />

              {(bulkAction.isSuccess || bulkAction.isError || bulkAction.isPending) && (
                <div className="border-b border-line px-3 py-2">
                  <span aria-live="polite" className="text-xs text-muted">
                    {bulkAction.isPending
                      ? "Aplicando ação em lote…"
                      : bulkAction.isSuccess
                        ? `${bulkAction.data?.changed ?? 0} item(ns) atualizado(s).`
                        : ""}
                  </span>
                  {bulkAction.data?.skipped.map((msg) => (
                    <span key={msg} className="block text-xs text-muted">
                      Ignorado: {msg}.
                    </span>
                  ))}
                  {bulkAction.isError && (
                    <span className="block text-xs text-red">
                      Não foi possível aplicar a ação em lote.
                    </span>
                  )}
                </div>
              )}

              {visibleItems.length === 0 ? (
                <div className="space-y-3 p-6 text-center text-sm text-muted">
                  {items.length === 0 ? (
                    <p>Nenhum item de pagamento neste mês.</p>
                  ) : (
                    <>
                      <p>
                        Nenhum item
                        {terms.length > 0 ? " para esta busca" : ""}
                        {filter ? ` na faixa “${filterLabel(filter)}”` : ""}.
                      </p>
                      <div className="flex flex-wrap justify-center gap-2">
                        {terms.length > 0 && (
                          <Button variant="outline" size="sm" onClick={() => setSearch("")}>
                            Limpar busca
                          </Button>
                        )}
                        {filter && (
                          <Button variant="outline" size="sm" onClick={() => setFilter(null)}>
                            Ver todos os {items.length} itens
                          </Button>
                        )}
                      </div>
                    </>
                  )}
                </div>
              ) : (
                <>
                  {/* Celular e tablet: cartões. Uma coluna no telefone, duas do tablet para
                      cima — sem isso, no tablet o cartão esticava para ~900px e o valor ficava
                      a meia tela de distância do nome. `[&>*]:min-w-0` vale em TODOS os
                      breakpoints de propósito: um item de grade sem isso herda
                      `min-width: auto` e se recusa a encolher abaixo do conteúdo (o vazamento
                      lateral que a chave PIX longa causava no telefone). */}
                  <div className="p-3 xl:hidden">
                    <label className="flex min-h-11 items-center gap-2 text-xs font-semibold text-muted">
                      <input
                        type="checkbox"
                        className="h-5 w-5"
                        checked={allVisibleSelected}
                        onChange={toggleSelectAll}
                        disabled={visibleSelectable.length === 0}
                      />
                      Selecionar {visibleSelectable.length}{" "}
                      {visibleSelectable.length === 1 ? "item" : "itens"} em exibição
                    </label>
                    <div className="grid gap-2 md:grid-cols-2 [&>*]:min-w-0">
                      {visibleItems.map((item) => (
                        <PagamentoCard key={itemKey(item)} {...itemViewProps(item)} />
                      ))}
                    </div>
                    {/* Respiro para o rodapé fixo de ações não cobrir o último cartão (a barra
                        tem ~94px: resumo numa linha + botões na outra). */}
                    {selectedItems.length > 0 && <div className="h-28" aria-hidden />}
                  </div>

                  {/* Desktop: a tabela densa de sempre. */}
                  <div className="hidden overflow-x-auto xl:block">
                    <table className="w-full min-w-[1040px] border-collapse text-[13px]">
                      <thead>
                        <tr className="border-b-2 border-line text-left text-[11px] font-bold uppercase tracking-wide text-muted">
                          <th className="w-8 px-2 py-2">
                            <input
                              type="checkbox"
                              checked={allVisibleSelected}
                              onChange={toggleSelectAll}
                              aria-label="Selecionar tudo"
                              disabled={visibleSelectable.length === 0}
                            />
                          </th>
                          <th className="px-3 py-2">Vencimento</th>
                          <th className="px-3 py-2">Descrição</th>
                          <th className="px-3 py-2">Favorecido</th>
                          <th className="px-3 py-2 text-right">Valor</th>
                          <th className="px-3 py-2">Chave PIX</th>
                          <th className="w-36 px-3 py-2">Situação</th>
                        </tr>
                      </thead>
                      <tbody>
                        {visibleItems.map((item) => (
                          <PagamentoRow key={itemKey(item)} {...itemViewProps(item)} />
                        ))}
                      </tbody>
                    </table>
                  </div>
                </>
              )}
            </CardContent>
          </Card>
        </>
      )}

      {/* Exclusão em lote é a única ação irreversível da tela, e desde a 226 ela é um ícone de
          lixeira de 44px colado no "limpar seleção", num rodapé fixo de celular — o alerta nativo
          do `window.confirm` não mostrava o valor em jogo nem o que a busca escondeu. */}
      <ConfirmDialog
        open={confirmDelete}
        title="Excluir itens da planilha"
        description={
          <>
            <p>
              Excluir <strong className="text-ink">{selectedItems.length}</strong>{" "}
              {selectedItems.length === 1 ? "item selecionado" : "itens selecionados"}, somando{" "}
              <strong className="text-ink tabular-nums">{brl(selectedTotal)}</strong>?
            </p>
            {hiddenSelectedCount > 0 && (
              <p className="mt-2 text-red">
                {hiddenSelectedCount}{" "}
                {hiddenSelectedCount === 1
                  ? "item marcado não está na tela"
                  : "itens marcados não estão na tela"}{" "}
                (o filtro ou a busca escondeu) e {hiddenSelectedCount === 1 ? "será" : "serão"}{" "}
                excluído{hiddenSelectedCount === 1 ? "" : "s"} também.
              </p>
            )}
            <p className="mt-2">Esta ação não pode ser desfeita.</p>
          </>
        }
        confirmLabel="Excluir"
        destructive
        pending={runningAction === "delete"}
        error={deleteError}
        onConfirm={() => runBulkAction("delete")}
        onOpenChange={(aberto) => !aberto && setConfirmDelete(false)}
      />

      {advanceItem && (
        <SalaryAdvancesDialog
          key={advanceItem.id}
          item={advanceItem}
          open={advanceOpen}
          onClose={() => setAdvanceOpen(false)}
        />
      )}
    </div>
  );
}
