import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { apiFetch, apiFetchBlob } from "@manto/api-client";

export type PeriodFilter = "este_mes" | "30d" | "mes_anterior" | "custom";

/** Uma das 3 visões do DRE gerencial (feature 157). */
export interface DreView {
  receita_bruta: number;
  impostos: number;
  receita_liquida: number;
  cpv: number;
  lucro_bruto: number;
  margem_bruta: number;
  marketing: number;
  comissoes: number;
  pessoal: number;
  ebitda: number;
  margem_ebitda: number;
  gastos_extras: number;
  gastos_recorrentes: number;
  resultado_liquido: number;
  n_eventos: number;
  n_normais: number;
  n_permutas: number;
  /** Feature 306: o retido dos cancelados do período (já somado na receita bruta). */
  retido_cancelamentos?: number;
  /** Feature 306: a linha do retido aparece por esta contagem, nunca pelo valor. */
  n_cancelados?: number;
  /**
   * Feature 397: ISS que as clientes retiveram nas vendas do período. Informativo: `impostos` já o
   * cobre (por venda, vale o maior entre a provisão e o ISS retido).
   */
  iss_retido?: number;
  /** Feature 400: o crédito encerrado sem uso no período (já somado na receita bruta). */
  creditos_encerrados?: number;
}

export interface FinanceiroKpis {
  ticket_medio: number;
  ratio_custo_talento: number;
  /** Margem bruta e EBITDA do consolidado (`dre.total`), já em % — feature 189. */
  margem_bruta: number;
  margem_ebitda: number;
  breakeven_pct: number;
  breakeven_atingido: boolean;
  fixed_cost: number;
  fator_r_pct: number;
  fator_r_threshold: number;
  fator_r_protegido: boolean;
  /** Alíquota de imposto provisionado (SiteSetting.tax_rate), em % — feature 189. */
  tax_rate: number;
  /** Rótulos das faixas de alíquota do Fator R (strings, ex.: "6" e "15,5"). */
  fator_r_rate_low: string;
  fator_r_rate_high: string;
}

export interface TopSeller {
  user_id: number;
  user_name: string;
  receita: number;
  lucro: number;
  /** Feature 306: quanto da receita é retido de cancelamentos (já somado). */
  retido?: number;
}

export interface MonthlyTrendItem {
  label: string;
  receita: number;
  custo: number;
  lucro: number;
  margem: number;
  n_eventos: number;
  /** Feature 306: o retido do mês (pelo mês do cancelamento), já somado na receita. */
  retido?: number;
}

/**
 * O painel dos cancelamentos do período (feature 306, contracts §19) — o dado do card
 * "Cancelamentos do período" (feature 312), igual na DRE e no Dashboard Comercial. `imposto` e
 * `efeito_resultado` só chegam a Superadmin e Financeiro (Q1 = B); os campos novos dos itens são
 * opcionais (backend antigo).
 */
export interface CancelamentosDoPeriodo {
  quantidade: number;
  pago: number;
  devolvido: number;
  devolucao_a_pagar: number;
  retido: number;
  comissao_retido: number;
  bv_retido: number;
  imposto?: number;
  efeito_resultado?: number;
  itens: {
    event_id: number;
    titulo: string;
    cancelado_em: string | null;
    retido: number;
    status?: EventoStatus;
    event_date?: string | null;
    seller_name?: string | null;
    pago?: number;
    devolvido?: number;
    devolucao_a_pagar?: number;
    comissao_retido?: number;
  }[];
}

export interface AuditoriaItem {
  event_id: number;
  title: string;
  start_at: string | null;
}

/**
 * Consolidado do canal Loja de Interações Virtuais (feature 205, FR-053).
 *
 * A receita já está somada na cascata do DRE — este bloco só diz **quanto** dela veio da loja.
 */
export interface LojaVirtualResumo {
  canal: string;
  vendas: number;
  receita: number;
  ticket_medio: number;
}

export interface FinanceiroPaineis {
  a_receber_clientes: number;
  pagamentos_pendentes: number;
  pagamentos_realizados: number;
  receita_por_tipo: Record<string, number>;
  receita_tipo_max: number;
  loja_virtual: LojaVirtualResumo;
  /** Reflete o opt-in explícito do gestor (FR-055) — por padrão `false`. */
  incluir_loja_virtual: boolean;
  top_sellers: TopSeller[];
  monthly_trend: MonthlyTrendItem[];
  auditoria: AuditoriaItem[];
  /** Feature 306 — opcional (backend antigo). */
  cancelamentos?: CancelamentosDoPeriodo;
}

export type EventoStatus = "permuta" | "sem_valor" | "pago_total" | "parcial" | "pendente" | "cancelado";

export interface FinanceiroEvento {
  event_id: number;
  title: string;
  group_label: string | null;
  start_at: string | null;
  /** Tipo do evento (SHOW/CORP/R&I…) e receita bruta da linha — feature 189. */
  event_type: string | null;
  receita: number;
  custo: number;
  lucro: number;
  comissao: number;
  rate: number;
  is_projetado: boolean;
  status: EventoStatus;
}

export interface RecebimentoPrevisto {
  date: string | null;
  event_id: number;
  event_title: string;
  amount: number;
}

export interface NotaFiscalPendente {
  id: number;
  date: string | null;
  event_id: number;
  event_title: string;
  amount: number;
  /** Feature 306: a nota de um cancelado (sobre o retido) leva o selo. */
  cancelado?: boolean;
  retido?: number;
}

export interface CustoNotaItem {
  event_id: number;
  event_title: string;
  amount: number;
  date: string | null;
  status: string;
  custo: number;
}

export interface FinanceiroPendencias {
  recebimentos_previstos: RecebimentoPrevisto[];
  recebimentos_previstos_total: number;
  nf_a_emitir: NotaFiscalPendente[];
  nf_a_emitir_total: number;
  custo_nota_itens: CustoNotaItem[];
  custo_nota_total: number;
}

export interface FinanceiroDashboard {
  period: PeriodFilter;
  period_label: string;
  start: string;
  end: string;
  is_full_month: boolean;
  dre: { realizado: DreView; projetado: DreView; total: DreView };
  kpis: FinanceiroKpis;
  paineis: FinanceiroPaineis;
  eventos: FinanceiroEvento[];
  pendencias: FinanceiroPendencias;
}

export interface PeriodParams {
  period: PeriodFilter;
  start?: string;
  end?: string;
  /** Desativa a busca (ex.: período "custom" ainda sem datas aplicadas). */
  enabled?: boolean;
  /**
   * Opt-in explícito para somar a Loja Virtual aos indicadores **de evento** (FR-055).
   *
   * Fora daqui a receita da loja já entra na cascata do DRE: o que este parâmetro muda é só o
   * ticket médio e o "a receber", que por padrão contam apenas evento presencial.
   */
  incluirLojaVirtual?: boolean;
}

/** Dashboard financeiro (DRE), feature 157 — Financeiro/Superadmin. */
export function useFinanceiroDashboard({
  period,
  start,
  end,
  enabled = true,
  incluirLojaVirtual = false,
}: PeriodParams) {
  const params = new URLSearchParams({ period });
  if (period === "custom" && start && end) {
    params.set("start", start);
    params.set("end", end);
  }
  if (incluirLojaVirtual) params.set("incluir_loja_virtual", "1");
  return useQuery<FinanceiroDashboard>({
    queryKey: ["financeiro-dashboard", period, start, end, incluirLojaVirtual],
    queryFn: () => apiFetch<FinanceiroDashboard>(`/api/financeiro/dashboard?${params.toString()}`),
    enabled: enabled && (period !== "custom" || Boolean(start && end)),
  });
}

export type CommissionStatus = "a_pagar" | "no_banco" | "pago" | "cancelado";
export type CommissionMonthStatus = "pendente" | "pago";
/** O que a linha é (feature 306): a comissão, o ajuste ligado a uma paga ou o estorno órfão. */
export type CommissionLineTipo = "comissao" | "ajuste" | "estorno";

const ROTULO_DO_TIPO: Record<CommissionLineTipo, string> = {
  comissao: "Comissão",
  ajuste: "Ajuste",
  estorno: "Estorno",
};

/** "Comissão", "Ajuste" ou "Estorno"; sem o campo (backend antigo), "Comissão". */
export function rotuloDoTipoDaLinha(
  tipo: CommissionLineTipo | null | undefined,
  origem?: CommissionOrigem | null,
): string {
  const rotulo = ROTULO_DO_TIPO[tipo ?? "comissao"] ?? "Comissão";
  // Feature 338: a linha da comissão do vendedor EducaManto diz de onde vem (é outra pessoa,
  // no mesmo evento da comissão do responsável).
  if (origem !== "vendedor_educamanto") return rotulo;
  return (tipo ?? "comissao") === "comissao"
    ? "Comissão do vendedor (EducaManto)"
    : `${rotulo} — vendedor (EducaManto)`;
}

/** `AAAA-MM` → `MM/AAAA`; sem ciclo, "—". */
export function rotuloDoCiclo(ciclo: string | null | undefined): string {
  if (!ciclo) return "—";
  const [ano, mes] = ciclo.split("-");
  return ano && mes ? `${mes}/${ano}` : "—";
}

/** O rótulo da situação do mês de um vendedor — o mesmo na tela e no CSV. */
export function rotuloDoMesDaComissao(status: CommissionMonthStatus): string {
  return status === "pago" ? "Pago" : "Pendente";
}

/** Uma linha de comissão (`CommissionPayment`), feature 158 (payload evoluído na 187). */
export interface CommissionEntry {
  id: number;
  seller_id: number;
  seller_name: string;
  event_id: number | null;
  event_title: string;
  sale_date: string | null;
  amount: number;
  status: CommissionStatus;
  status_label: string;
  paid_at: string | null;
  // Feature 306 — opcionais: o bundle novo convive alguns minutos com o backend antigo.
  tipo?: CommissionLineTipo;
  /** A paga que o ajuste acerta. */
  original_id?: number | null;
  evento_cancelado?: boolean;
  /** O ciclo em que a linha entra no repasse, `AAAA-MM`. */
  ciclo?: string | null;
  /** O código do motivo do ajuste (`cancelamento`, `correcao`, `exclusao`…). */
  motivo?: string | null;
  /** Feature 338 — opcional: `vendedor_educamanto` = a comissão do vendedor EducaManto. */
  origem?: CommissionOrigem | null;
}

/** Feature 338: de que fonte é a linha de comissão (`null` = a comissão do evento). */
export type CommissionOrigem = "vendedor_educamanto";

export interface CommissionSeller {
  id: number;
  name: string;
}

/** Os KPIs do topo da tela de Comissões (feature 187; o "No banco" é da 306). */
export interface CommissionKpis {
  /** Pago + no banco + a pagar. */
  total_month: number;
  total_paid: number;
  total_pending: number;
  total_no_banco?: number;
}

/** Uma linha agregada por vendedor — visão "Resumo por Vendedor" (feature 187). */
export interface CommissionMonthSummaryRow {
  seller_id: number;
  seller_name: string;
  sale_count: number;
  total_amount: number;
  pending_amount: number;
  month_status: CommissionMonthStatus;
  entries: CommissionEntry[];
}

export interface ComissoesResponse {
  month: string;
  can_manage: boolean;
  title: string;
  kpis: CommissionKpis;
  by_seller: CommissionMonthSummaryRow[];
  entries: CommissionEntry[];
  sellers?: CommissionSeller[];
}

/**
 * Comissões do mês (leitura), feature 158 — reestruturada na 187.
 * `sellerId` só tem efeito para Financeiro/Superadmin (`can_manage`); o servidor ignora/força
 * ao próprio usuário caso contrário — o filtro aqui é só conveniência de UI, nunca a fonte de
 * verdade do RBAC.
 */
export function useComissoes(month: string, sellerId?: number | null) {
  const params = new URLSearchParams({ month });
  if (sellerId != null) params.set("seller_id", String(sellerId));
  return useQuery<ComissoesResponse>({
    queryKey: ["financeiro-comissoes", month, sellerId ?? null],
    queryFn: () => apiFetch<ComissoesResponse>(`/api/financeiro/comissoes?${params.toString()}`),
  });
}

export interface PagarMesComissaoInput {
  seller_id: number;
  month: string;
}

export interface PagarMesComissaoResult {
  seller_id: number;
  month: string;
  changed_count: number;
  paid_total: number;
  summary: CommissionMonthSummaryRow | null;
}

/**
 * Liquidação em lote atômica de um vendedor/mês (feature 187) — Financeiro/Superadmin.
 * Invalida a query de leitura no sucesso para refletir KPIs/status sem F5 (FR-013).
 */
export function usePagarMesComissao() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: PagarMesComissaoInput) =>
      apiFetch<PagarMesComissaoResult>("/api/financeiro/comissoes/pagar-mes", {
        method: "POST",
        body: JSON.stringify(input),
      }),
    onSuccess: () => invalidarFinanceiro(queryClient),
  });
}

/**
 * Invalida TODAS as telas que o endpoint poliforme de pagamento pode ter mexido (feature 267).
 *
 * `/api/financeiro/pagamentos/set-status` escreve em `CommissionPayment` **e** em
 * `RecurringExpenseEntry`, mas as mutações invalidavam só `["financeiro-pagamentos", mês]`.
 * Comissões, Gastos Recorrentes e o Dashboard Financeiro nunca eram invalidados — e com
 * `staleTime: 30_000` + `refetchOnWindowFocus: false` o número errado **fica na tela**, o que o
 * usuário lê como "cliquei e não salvou".
 *
 * Invalida por prefixo de propósito: as chaves carregam mês/filtros, e o que mudou pode estar
 * em outro recorte (a liquidação alcança comissão de outro mês de venda).
 */
export function invalidarFinanceiro(queryClient: ReturnType<typeof useQueryClient>) {
  queryClient.invalidateQueries({ queryKey: ["financeiro-pagamentos"] });
  queryClient.invalidateQueries({ queryKey: ["financeiro-comissoes"] });
  queryClient.invalidateQueries({ queryKey: ["financeiro-dashboard"] });
  queryClient.invalidateQueries({ queryKey: ["gastos-recorrentes"] });
  // Feature 353: marcar uma parcela muda a situação do gasto na tela de Gastos Extras.
  queryClient.invalidateQueries({ queryKey: ["gastos-extras"] });
  // Feature 401: a situação de cada pessoa do pacote vem do pagamento.
  queryClient.invalidateQueries({ queryKey: ["valores-fechados"] });
}

/** Gera e baixa um CSV do resumo por vendedor do mês selecionado (feature 187) — client-side,
 * a partir dos mesmos dados já carregados na tela (garante que bate com os KPIs exibidos). */
export function exportComissoesCsv(rows: CommissionMonthSummaryRow[], month: string): void {
  const header = ["Vendedor", "Qtd de Vendas", "Valor Total (R$)", "Status"];
  const lines = rows.map((r) =>
    [
      r.seller_name,
      String(r.sale_count),
      r.total_amount.toFixed(2).replace(".", ","),
      rotuloDoMesDaComissao(r.month_status),
    ]
      .map((cell) => `"${cell.replace(/"/g, '""')}"`)
      .join(";"),
  );
  const csv = [header.join(";"), ...lines].join("\r\n");
  const blob = new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `comissoes_${month}.csv`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}

/** `expense_parcela` (feature 353): uma parcela de gasto extra parcelado; o id é o da parcela. */
export type PagamentoItemType =
  | "cache"
  | "salary"
  | "expense"
  | "expense_parcela"
  | "bv"
  | "commission"
  | "recurring"
  /** Feature 383: a diferença de um cachê que subiu depois de ir ao banco; o id é o da diferença. */
  | "diferenca_cache"
  /** Feature 401: o valor fechado de uma pessoa, que paga vários eventos; o id é o da pessoa no pacote. */
  | "valor_fechado";
export type PaymentStatus = "nao_pago" | "pago" | "no_banco";
/**
 * Situação de um item na Planilha. `aguardando_aprovacao` (feature 383) só existe na diferença de
 * cachê que nenhum Superadmin aprovou: não se marca, não se seleciona e não soma em nenhum total.
 */
export type ItemStatus = PaymentStatus | "aguardando_aprovacao";
export const STATUS_AGUARDANDO = "aguardando_aprovacao" as const;

export interface SalaryAdvanceItem {
  id: number;
  amount: number;
  date: string | null;
  proof: string;
}

/** Um item da planilha de pagamentos (feature 159) — forma varia um pouco por `type`. */
export interface PagamentoItem {
  type: PagamentoItemType;
  id: number | string;
  date: string | null;
  event_title: string | null;
  event_id: number | null;
  copy_label: string | null;
  sublabel: string | null;
  person_name: string | null;
  amount: number;
  pix_key: string;
  pix_key_type: string;
  status: ItemStatus;
  is_future: boolean;
  gross_amount?: number;
  advance_amount?: number;
  advances?: SalaryAdvanceItem[];
  missing_data?: boolean;
  /** As linhas do item de comissão (feature 306): o ajuste aparece ao lado da comissão que acerta. */
  commission_lines?: CommissionLine[];
  /**
   * Correção 331: item em aberto de um mês anterior, trazido para o mês atual. Mantém id, data e
   * situação do mês dele. Opcional: backend e bundle ficam em versões diferentes durante o deploy.
   */
  de_mes_anterior?: boolean;
  /** `AAAA-MM` da planilha a que o item pertence (só quando `de_mes_anterior`). */
  mes_origem?: string;
  /** Dias desde a data do item, contados em São Paulo (só quando `de_mes_anterior`). */
  dias_em_atraso?: number;
  /**
   * Feature 368: o cachê mudou depois de ir ao banco (ou de ser pago) e nenhum Superadmin conferiu.
   * `era_*` é da primeira alteração pendente — o que estava quando o dinheiro saiu.
   */
  alteracao?: AlteracaoDoItem;
  /**
   * Feature 383, item de cachê: presente quando o cachê mudou depois do banco. O `amount` passa a
   * ser o que foi lançado; `cache_atual` é o cachê de hoje; `pago_a_mais` > 0 quando desceu abaixo do
   * que já saiu.
   */
  cache_atual?: number;
  pago_a_mais?: number | null;
  /** Feature 383, item `diferenca_cache`. */
  diferenca?: DiferencaDoItem;
  /**
   * Feature 399, item de cachê com desconto de material: o `amount` já é o que sai para a pessoa e
   * `cache_cheio` é o cachê de antes do desconto. Opcionais: sem desconto, não vêm.
   */
  cache_cheio?: number;
  desconto_material?: DescontoDeMaterialDoItem;
  /** Feature 401, item `valor_fechado`: o que ele paga. `role_descontos` vai de volta ao marcar (399). */
  valor_fechado?: ValorFechadoDoItem;
  role_descontos?: { id: number; desconto_esperado: number }[];
}

/** Feature 401 — os eventos que um valor fechado cobre. */
export interface ValorFechadoDoItem {
  pacote_id: number;
  /** O combinado, sem o desconto de material. */
  valor: number;
  observacao: string | null;
  eventos: { event_id: number; titulo: string; data: string; funcao: string }[];
}

/**
 * Feature 401: o que a Planilha mostrou neste valor fechado, para mandar junto ao marcar. O servidor
 * recusa (409) se o valor ou o desconto mudou desde então, para o Pix e o sistema não divergirem.
 */
export function esperadoDoValorFechado(item: PagamentoItem) {
  return {
    valor_esperado: item.cache_cheio ?? item.amount,
    role_descontos: item.role_descontos ?? [],
  };
}

/** Feature 399 — o desconto de material de um cachê na Planilha. */
export interface DescontoDeMaterialDoItem {
  valor: number;
  /** `true` enquanto o cachê está Não pago (o desconto é gravado quando ele sai de Não pago). */
  previsto: boolean;
  cobrancas: { id: number; material: string; valor: number }[];
}

/**
 * Feature 399: o desconto que a Planilha mostrou neste cachê, para mandar junto ao marcar. Se o
 * previsto mudou desde então, o backend recusa (409 `desconto_mudou`) em vez de gravar um valor
 * diferente do Pix que saiu. Depois de gravado ele não muda mais, então vale 0.
 */
export function descontoEsperado(item: PagamentoItem): number {
  return item.desconto_material?.previsto ? item.desconto_material.valor : 0;
}

/** Feature 383 — de onde veio a diferença de cachê e quem aprovou. */
export interface DiferencaDoItem {
  event_role_id: number | null;
  /** Cachê da vaga hoje (null se a vaga não existe mais). */
  cache_atual: number | null;
  /** O que já saiu para a pessoa antes desta diferença. */
  ja_saiu: number | null;
  autor_nome: string;
  criado_em: string | null;
  aprovada_em: string | null;
  aprovada_por_nome: string | null;
}

/** Feature 368 — a marca "era → agora" no item de cachê. */
export interface AlteracaoDoItem {
  era_valor: number | null;
  era_pessoa: string | null;
  situacao: "no_banco" | "pago";
  desde: string | null;
  quantidade: number;
}

export type AlteracaoDeCacheTipo = "valor_alterado" | "pessoa_trocada" | "pessoa_tirada" | "vaga_excluida";

/** Feature 368 — uma alteração pendente na lista do alto da Planilha (de qualquer mês). */
export interface AlteracaoDeCache {
  id: number;
  tipo: AlteracaoDeCacheTipo;
  tipo_label: string;
  situacao: "no_banco" | "pago";
  situacao_label: string;
  event_id: number | null;
  event_role_id: number | null;
  evento_titulo: string | null;
  /** `AAAA-MM-DD`. */
  evento_data: string | null;
  personagem: string;
  valor_antes: number | null;
  valor_depois: number | null;
  talento_antes_nome: string | null;
  talento_depois_nome: string | null;
  autor_nome: string;
  criado_em: string | null;
  /** O antes → depois pronto em pt-BR ("R$ 390,00 → R$ 890,00"). */
  resumo: string;
  /** Feature 383: o cachê da vaga ficou abaixo do que já saiu. */
  pago_a_mais?: number | null;
}

/** Uma linha de `CommissionPayment` dentro do item de comissão da Planilha (feature 306). */
export interface CommissionLine {
  id: number;
  tipo: CommissionLineTipo;
  event_id: number | null;
  event_title: string;
  amount: number;
  /** `AAAA-MM`. */
  ciclo: string | null;
  status: CommissionStatus;
  /** Feature 338 — opcional no backend antigo. */
  origem?: CommissionOrigem | null;
}

export interface PagamentoTotals {
  total: number;
  pago: number;
  no_banco: number;
  pendente: number;
  futuro: number;
  /** Soma dos itens de meses anteriores (correção 331); 0 fora do mês atual. */
  anteriores?: number;
  /** Feature 383: diferenças de cachê aguardando aprovação — fora de todos os outros totais. */
  aguardando?: number;
  /** Feature 399: soma dos descontos de material dos cachês do mês (já fora dos outros totais). */
  desconto_material?: number;
}

export interface PagamentosResponse {
  month: string;
  /** `AAAA-MM` de hoje em São Paulo — o único mês que recebe os itens de antes (correção 331). */
  mes_atual?: string;
  /** `AAAA-MM` da primeira planilha cujos itens em aberto vêm para o mês atual. */
  atrasados_desde?: string;
  totals: PagamentoTotals;
  status_labels: Record<PaymentStatus, string>;
  items: PagamentoItem[];
  /** Feature 368 — opcional: backend e bundle ficam em versões diferentes durante o deploy. */
  alteracoes_pendentes?: AlteracaoDeCache[];
  pode_conferir_alteracoes?: boolean;
  /** Feature 383 — só o Superadmin aprova diferença de cachê. */
  pode_aprovar_diferencas?: boolean;
}

/**
 * Feature 383: o Superadmin aprova a diferença de cachê. Manda o valor que a tela mostrou: se o
 * cachê mudou entretanto, o backend recusa com 409 `valor_mudou` e a Planilha recarrega.
 */
export function useAprovarDiferenca() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, valor }: { id: number; valor: number }) =>
      apiFetch<{ id: number }>(`/api/financeiro/diferencas-de-cache/${id}/aprovar`, {
        method: "POST",
        body: JSON.stringify({ valor }),
      }),
    onSettled: () => {
      invalidarFinanceiro(queryClient);
    },
  });
}

/** Feature 368: o Superadmin confere uma alteração de cachê depois do banco; a marca some. */
export function useConferirAlteracao() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) =>
      apiFetch<{ id: number }>(`/api/financeiro/alteracoes-de-cache/${id}/conferido`, {
        method: "POST",
      }),
    // No 409 (outro Superadmin conferiu antes) a lista recarrega e a linha some do mesmo jeito.
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["financeiro-pagamentos"] });
    },
  });
}

/** Planilha de pagamentos do mês (leitura), feature 159 — Financeiro/Superadmin. */
export function usePagamentos(month: string) {
  return useQuery<PagamentosResponse>({
    queryKey: ["financeiro-pagamentos", month],
    queryFn: () => apiFetch<PagamentosResponse>(`/api/financeiro/pagamentos?month=${month}`),
  });
}

export interface SetPaymentStatusInput {
  item_type: PagamentoItemType;
  item_id: number | string;
  status: PaymentStatus;
  /** Hotfix 267c: obrigatório para o Superadmin desfazer um pagamento de comissão. */
  motivo?: string;
  /** Feature 305: o valor do BV que a Planilha mostrou — mudou desde então (a venda mudou), 409. */
  valor_esperado?: number;
  /** Feature 399, cachê: o desconto de material que a Planilha mostrou (`descontoEsperado`). */
  desconto_esperado?: number;
  /** Feature 401, valor fechado: o desconto de material que a Planilha mostrou em cada vaga. */
  role_descontos?: { id: number; desconto_esperado: number }[];
}

/** Marca o status de um item de pagamento (feature 160). */
export function useSetPaymentStatus() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: SetPaymentStatusInput) =>
      apiFetch<{ status: PaymentStatus }>("/api/financeiro/pagamentos/set-status", {
        method: "POST",
        body: JSON.stringify(input),
      }),
    onSuccess: () => {
      invalidarFinanceiro(queryClient);
      // 399: marcar o cachê grava (ou desfaz) o desconto e muda o saldo da cobrança.
      queryClient.invalidateQueries({ queryKey: ["cobrancas-de-material"] });
    },
    // O 409 do BV que mudou (e o do desconto de material, 399) pede a Planilha nova: recarrega
    // para mostrar o valor de agora.
    onError: () => {
      invalidarFinanceiro(queryClient);
    },
  });
}

export type BulkPaymentAction = PaymentStatus | "delete";

export interface BulkPaymentActionInput {
  action: BulkPaymentAction;
  role_ids: number[];
  salary_ids: number[];
  expense_ids: number[];
  /** Feature 353: ids das parcelas de gasto (inteiros, como os outros arrays). */
  parcela_ids: number[];
  /** Feature 383: diferenças de cachê (as aguardando aprovação o backend pula). */
  diferenca_ids?: number[];
  /** 387: contas recorrentes do mês. */
  recurring_ids?: number[];
  /** 387: o BV leva o valor que a Planilha mostrou; mudou desde então, o backend pula (305). */
  bv_itens?: { id: number; valor_esperado: number }[];
  /** 399: o desconto de material que a Planilha mostrou em cada cachê; mudou, o backend pula. */
  role_descontos?: { id: number; desconto_esperado: number }[];
  /** 401: os valores fechados, com o que a Planilha mostrou; mudou, o backend pula. */
  fechados?: { id: number; valor_esperado: number; role_descontos: { id: number; desconto_esperado: number }[] }[];
  commission_ids: string[];
  month: string;
}

export interface BulkPaymentActionResult {
  changed: number;
  skipped: string[];
}

/** Aplica uma ação em massa (status ou excluir) sobre itens selecionados (feature 160). */
export function useBulkPaymentAction() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (input: BulkPaymentActionInput) =>
      apiFetch<BulkPaymentActionResult>("/api/financeiro/pagamentos/bulk-action", {
        method: "POST",
        body: JSON.stringify(input),
      }),
    onSuccess: () => {
      invalidarFinanceiro(queryClient);
      queryClient.invalidateQueries({ queryKey: ["cobrancas-de-material"] });
    },
  });
}

export interface AddSalaryAdvanceInput {
  salaryPaymentId: number;
  amount: string;
  advanceDate?: string;
  proof: File;
}

/** Registra um adiantamento de salário (valor + comprovante), feature 160. */
export function useAddSalaryAdvance() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ salaryPaymentId, amount, advanceDate, proof }: AddSalaryAdvanceInput) => {
      const form = new FormData();
      form.set("amount", amount);
      if (advanceDate) form.set("advance_date", advanceDate);
      form.set("advance_proof", proof);
      return apiFetch<SalaryAdvanceItem>(
        `/api/financeiro/pagamentos/salary/${salaryPaymentId}/advance`,
        { method: "POST", body: form },
      );
    },
    onSuccess: () => {
      invalidarFinanceiro(queryClient);
    },
  });
}

/** Exclui um adiantamento de salário já registrado (feature 160). */
export function useDeleteSalaryAdvance() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (advanceId: number) =>
      apiFetch<void>(`/api/financeiro/pagamentos/salary/advance/${advanceId}/delete`, {
        method: "POST",
      }),
    onSuccess: () => {
      invalidarFinanceiro(queryClient);
    },
  });
}

/** Baixa o CSV de pagamentos do mês (feature 160) — dispara o download via blob. */
export function useExportPagamentosCsv() {
  return useMutation({
    mutationFn: async (month: string) => {
      const blob = await apiFetchBlob(`/api/financeiro/pagamentos/export?month=${month}`);
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = `pagamentos_${month}.csv`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
    },
  });
}
