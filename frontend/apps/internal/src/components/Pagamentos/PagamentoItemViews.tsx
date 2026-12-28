import { Link } from "react-router-dom";
import { Button, CopyButton, cn } from "@manto/ui";
import {
  STATUS_AGUARDANDO,
  descontoEsperado,
  esperadoDoValorFechado,
  rotuloDoCiclo,
  rotuloDoTipoDaLinha,
  useAprovarDiferenca,
  useSetPaymentStatus,
  type PagamentoItem,
  type PaymentStatus,
} from "../../lib/financeiro";
import { useCurrentUser } from "../../lib/useAuth";
import {
  BUCKET_TONE,
  STATUS_OPTIONS_BY_TYPE,
  TYPE_BADGE_CLASS,
  TYPE_LABELS,
  brl,
  bucketOf,
  formatDate,
  rawAmount,
  rotuloDoAtraso,
} from "../../lib/pagamentos";

/**
 * As duas caras de um item da planilha de pagamentos (feature 226): `PagamentoRow` (tabela,
 * a partir de `xl`) e `PagamentoCard` (cartão, no celular e no tablet).
 *
 * A tabela tem 7 colunas e 1040px de largura mínima — no telefone isso virava rolagem lateral
 * infinita, com o favorecido, o PIX e a situação todos fora da tela. O cartão mostra os mesmos
 * dados empilhados, e as duas versões leem faixa, cor e rótulo de `lib/pagamentos.ts`, então
 * nunca divergem.
 */

interface PagamentoViewProps {
  item: PagamentoItem;
  statusLabels: Record<string, string>;
  selected: boolean;
  selectable: boolean;
  onToggleSelect: (item: PagamentoItem) => void;
  /** Abre a janela de adiantamentos (só itens de salário chamam). */
  onOpenAdvances: (item: PagamentoItem) => void;
}

function descricaoDe(item: PagamentoItem): string {
  return item.event_title || item.copy_label || "—";
}

/** Chip do tipo do item (+ aviso de PIX faltando no BV). */
function TypeBadge({ item }: { item: PagamentoItem }) {
  return (
    <>
      <span
        className={cn(
          "rounded-md px-1.5 py-0.5 text-[10px] font-bold",
          TYPE_BADGE_CLASS[item.type],
        )}
      >
        {TYPE_LABELS[item.type]}
      </span>
      {item.type === "bv" && item.missing_data && (
        <span
          className="rounded-md bg-red-soft px-1.5 py-0.5 text-[10px] font-bold text-red"
          title="Falta o PIX de quem recebe o BV"
        >
          ⚠ falta PIX
        </span>
      )}
    </>
  );
}

/**
 * "De outubro · há 14 dias" (correção 331): o item é de um mês anterior e ainda espera pagamento.
 * A data continua a original; a etiqueta diz de qual planilha ele veio.
 */
function AtrasoBadge({ item, className }: { item: PagamentoItem; className?: string }) {
  const rotulo = rotuloDoAtraso(item);
  if (!rotulo) return null;
  return (
    <span
      className={cn(
        "inline-block whitespace-nowrap rounded-md bg-red-soft px-1.5 py-0.5 text-[10px] font-bold text-red",
        className,
      )}
    >
      {rotulo}
    </span>
  );
}

/**
 * Feature 383: a diferença de cachê que nenhum Superadmin aprovou. Não tem seletor (não se marca No
 * banco nem Pago); o Superadmin vê "Aprovar", que manda o valor da tela — se o cachê mudou no meio, o
 * backend recusa e a Planilha recarrega com o valor novo.
 */
function AguardandoAprovacao({ item, className }: { item: PagamentoItem; className?: string }) {
  const aprovar = useAprovarDiferenca();
  const currentUser = useCurrentUser();
  const podeAprovar = Boolean(currentUser.data?.is_superadmin);
  const tone = BUCKET_TONE.aguardando;
  return (
    <div className="flex flex-col items-start gap-1">
      <span
        className={cn(
          "inline-flex items-center rounded-md border font-bold",
          tone.select,
          className ?? "px-1.5 py-1 text-[11px]",
        )}
      >
        Aguardando aprovação
      </span>
      {podeAprovar && (
        <Button
          type="button"
          size="sm"
          className={className ? "h-11 w-full" : "h-7 px-2 text-[11px]"}
          disabled={aprovar.isPending}
          onClick={() => aprovar.mutate({ id: Number(item.id), valor: item.amount })}
        >
          {aprovar.isPending ? "Aprovando…" : "Aprovar"}
        </Button>
      )}
      {aprovar.isError && (
        <span className="max-w-[16rem] whitespace-normal text-[10px] text-red">
          {aprovar.error?.message || "Não foi possível aprovar. Tente novamente."}
        </span>
      )}
    </div>
  );
}

/** Seletor de situação — a mesma mutation e as mesmas cores na tabela e no cartão. */
function StatusSelect({
  item,
  statusLabels,
  className,
}: {
  item: PagamentoItem;
  statusLabels: Record<string, string>;
  className?: string;
}) {
  const setStatus = useSetPaymentStatus();
  const currentUser = useCurrentUser();
  const tone = BUCKET_TONE[bucketOf(item)];
  const descricao = descricaoDe(item);
  // Hotfix 267c: o que já foi pago vem num item à parte ("— pago"). Ele não volta por clique
  // comum; só o Superadmin desfaz um pagamento marcado por engano, dizendo o motivo.
  const comissaoPaga = item.type === "commission" && String(item.id).endsWith(":pago");
  const podeDesfazer = Boolean(currentUser.data?.is_superadmin);

  if (item.status === STATUS_AGUARDANDO) {
    return <AguardandoAprovacao item={item} className={className} />;
  }

  if (comissaoPaga && !podeDesfazer) {
    return (
      <span
        className={cn(
          "inline-flex items-center rounded-md border font-bold",
          tone.select,
          className ?? "px-1.5 py-1 text-[11px]",
        )}
        title="Comissão já paga: só o Superadmin desfaz, com o motivo."
      >
        {statusLabels.pago ?? "Pago"}
      </span>
    );
  }

  const opcoes = comissaoPaga
    ? STATUS_OPTIONS_BY_TYPE[item.type].filter((s) => s !== "no_banco")
    : STATUS_OPTIONS_BY_TYPE[item.type];

  const mudar = (status: PaymentStatus) => {
    if (comissaoPaga && status !== "pago") {
      const motivo = window.prompt(
        "Desfazer o pagamento destas comissões? Só para pagamento marcado por engano. Informe o motivo:",
      );
      if (!motivo || !motivo.trim()) return;
      setStatus.mutate({ item_type: item.type, item_id: item.id, status, motivo: motivo.trim() });
      return;
    }
    // Feature 305: o BV a pagar acompanha a venda — marcar pago confere o valor que está na tela.
    // Feature 306: a devolução de um cancelado também (o "Alterar devolução" pode tê-la mudado).
    // Feature 399: o cachê leva o desconto de material que está na tela. Se o previsto mudou (outra
    // cobrança aprovada, outro cachê da pessoa pago antes), o backend recusa e a Planilha recarrega.
    if (item.type === "cache") {
      setStatus.mutate({
        item_type: item.type,
        item_id: item.id,
        status,
        desconto_esperado: descontoEsperado(item),
      });
      return;
    }
    // Feature 401: marca todos os eventos da pessoa de uma vez, com o valor que está na tela.
    if (item.type === "valor_fechado") {
      setStatus.mutate({
        item_type: item.type,
        item_id: item.id,
        status,
        ...esperadoDoValorFechado(item),
      });
      return;
    }
    setStatus.mutate(
      item.type === "bv" || item.type === "expense"
        ? { item_type: item.type, item_id: item.id, status, valor_esperado: item.amount }
        : { item_type: item.type, item_id: item.id, status },
    );
  };

  return (
    <div className="flex flex-col items-start gap-1">
      <select
        value={item.status}
        onChange={(e) => mudar(e.target.value as PaymentStatus)}
        disabled={setStatus.isPending}
        aria-label={`Situação de ${descricao}`}
        className={cn(
          "rounded-md border font-bold disabled:opacity-50",
          tone.select,
          className ?? "px-1.5 py-1 text-[11px]",
        )}
      >
        {opcoes.map((status) => (
          <option key={status} value={status}>
            {statusLabels[status] ?? status}
          </option>
        ))}
      </select>
      <span aria-live="polite" className="sr-only">
        {setStatus.isPending ? "Salvando situação…" : ""}
      </span>
      {setStatus.isError && (
        <span className="text-[10px] text-red">
          {setStatus.error?.message || "Não foi possível salvar. Tente novamente."}
        </span>
      )}
    </div>
  );
}

const ROTULO_DA_SITUACAO_DA_LINHA: Record<string, string> = {
  a_pagar: "a pagar",
  no_banco: "no banco",
  pago: "pago",
  cancelado: "cancelado",
};

/** As linhas de um item de comissão (feature 306): o ajuste do cancelado aparece ao lado da
 * comissão que ele acerta, para quem paga entender por que o total é aquele. Recolhido por padrão;
 * sem o campo (backend antigo) ou sem linhas, nada. */
function CommissionLines({ item, toque = false }: { item: PagamentoItem; toque?: boolean }) {
  const linhas = item.type === "commission" ? item.commission_lines : undefined;
  if (!linhas || linhas.length === 0) return null;
  return (
    <details className="mt-1 text-left text-[11px]">
      {/* No cartão, alvo de toque de 44px (Princípio VIII). */}
      <summary
        className={cn(
          "cursor-pointer select-none py-1 font-semibold text-blue",
          toque && "flex min-h-11 items-center",
        )}
      >
        Ver linhas ({linhas.length})
      </summary>
      <ul className="mt-1 space-y-1">
        {linhas.map((l) => (
          <li key={l.id} className="flex flex-wrap items-baseline gap-x-1.5 border-t border-line/60 pt-1">
            <span className="font-semibold text-muted">{rotuloDoTipoDaLinha(l.tipo, l.origem)}</span>
            {l.event_id ? (
              <Link to={`/events/${l.event_id}`} className="min-w-0 break-words text-ink hover:underline">
                {l.event_title}
              </Link>
            ) : (
              <span className="min-w-0 break-words text-ink">{l.event_title}</span>
            )}
            <span className={cn("font-bold tabular-nums", l.amount < 0 ? "text-red" : "text-ink")}>
              {brl(l.amount)}
            </span>
            <span className="text-muted">
              ciclo {rotuloDoCiclo(l.ciclo)} · {ROTULO_DA_SITUACAO_DA_LINHA[l.status] ?? l.status}
            </span>
          </li>
        ))}
      </ul>
    </details>
  );
}

/** "adiantado R$ 500,00 (2x)" — só aparece em salário que já teve adiantamento. */
function AdvanceHint({ item }: { item: PagamentoItem }) {
  if (item.type !== "salary" || (item.advance_amount ?? 0) <= 0) return null;
  const count = item.advances?.length ?? 0;
  return (
    <div className="text-[10px] font-semibold text-gold-ink">
      adiantado {brl(item.advance_amount)}
      {count > 1 ? ` (${count}x)` : ""}
    </div>
  );
}

function AdvancesButton({
  item,
  onOpenAdvances,
  className,
}: {
  item: PagamentoItem;
  onOpenAdvances: (item: PagamentoItem) => void;
  className?: string;
}) {
  if (item.type !== "salary") return null;
  return (
    <Button
      type="button"
      variant="outline"
      size="sm"
      className={className}
      onClick={() => onOpenAdvances(item)}
    >
      ✎ Adiantamentos
    </Button>
  );
}

/**
 * Feature 368: o cachê (ou a pessoa) mudou depois de ir ao banco e nenhum Superadmin conferiu.
 * Mostra o que estava quando o dinheiro saiu — a lista do alto da Planilha tem o detalhe e o
 * "Conferido".
 */
function AlteracaoHint({ item }: { item: PagamentoItem }) {
  const alt = item.alteracao;
  if (!alt) return null;
  const onde = alt.situacao === "pago" ? "depois de pago" : "depois do banco";
  const trocou = alt.era_pessoa != null && item.person_name != null && alt.era_pessoa !== item.person_name;
  // Feature 383: com o cachê alterado depois do banco, o `amount` do item é o que foi lançado; o
  // "agora" é o cachê de hoje.
  // "agora" é o cachê de hoje. Com desconto de material (399) o `amount` é o líquido, então o cachê
  // é o `cache_cheio`.
  const agora = item.cache_atual ?? item.cache_cheio ?? item.amount;
  const texto = trocou
    ? `Pessoa trocada ${onde}: era ${alt.era_pessoa}, ${brl(alt.era_valor ?? 0)}`
    : `Valor alterado ${onde}: era ${brl(alt.era_valor ?? 0)}, agora ${brl(agora)}`;
  return (
    <div
      className="mt-1 w-fit rounded-md bg-gold-soft px-1.5 py-0.5 text-left text-[11px] font-semibold text-gold-ink"
      role="note"
    >
      {texto}
      {alt.quantidade > 1 ? ` (${alt.quantidade} alterações)` : ""}
    </div>
  );
}

/**
 * Feature 383: de onde veio a diferença (o cachê de hoje e o que já tinha saído) e, no item da vaga,
 * o que foi pago a mais quando o cachê desceu.
 */
function DiferencaHint({ item }: { item: PagamentoItem }) {
  const dif = item.diferenca;
  if (item.type === "diferenca_cache" && dif) {
    const origem =
      dif.cache_atual != null && dif.ja_saiu != null
        ? `Cachê agora ${brl(dif.cache_atual)}; já saiu ${brl(dif.ja_saiu)}`
        : "Diferença de cachê";
    const quem = dif.aprovada_por_nome
      ? `Aprovada por ${dif.aprovada_por_nome}`
      : `Alterado por ${dif.autor_nome}`;
    return (
      <div className="mt-1 w-fit rounded-md bg-accent-soft px-1.5 py-0.5 text-left text-[11px] font-semibold text-accent">
        {origem} · {quem}
      </div>
    );
  }
  if ((item.type === "cache" || item.type === "valor_fechado") && (item.pago_a_mais ?? 0) > 0) {
    return (
      <div
        className="mt-1 w-fit rounded-md bg-red-soft px-1.5 py-0.5 text-left text-[11px] font-semibold text-red"
        role="note"
      >
        Pago a mais: {brl(item.pago_a_mais)}
      </div>
    );
  }
  return null;
}

/**
 * Feature 399: o cachê tem desconto de material. O valor da linha já é o que sai para a pessoa; a
 * marca mostra o cachê de antes, quanto sai dele e de qual cobrança (o nome abre a cobrança). Com o
 * cachê em "Não pago" o desconto é previsto; ele é gravado quando a situação muda.
 */
function DescontoMaterialHint({ item }: { item: PagamentoItem }) {
  const desconto = item.desconto_material;
  const comDesconto = item.type === "cache" || item.type === "valor_fechado";
  if (!comDesconto || !desconto || desconto.valor <= 0) return null;
  const cheio = item.cache_cheio ?? item.amount + desconto.valor;
  return (
    <div
      className="mt-1 w-fit max-w-[17rem] whitespace-normal rounded-md bg-blue-soft px-1.5 py-0.5 text-left text-[11px] font-semibold text-blue"
      role="note"
    >
      {item.type === "valor_fechado" ? "Valor fechado" : "Cachê"} {brl(cheio)} · desconto de material {brl(desconto.valor)}
      <span className="block font-normal">
        {desconto.cobrancas.map((c, i) => (
          <span key={c.id}>
            {i > 0 ? ", " : ""}
            <Link to={`/financeiro/cobrancas-de-material?cobranca=${c.id}`} className="underline">
              {c.material}
            </Link>
          </span>
        ))}
      </span>
    </div>
  );
}

/** Feature 401: os eventos que o valor fechado paga. Recolhido, como as linhas da comissão. */
function EventosDoValorFechado({ item, toque = false }: { item: PagamentoItem; toque?: boolean }) {
  const eventos = item.valor_fechado?.eventos;
  if (!eventos || eventos.length === 0) return null;
  return (
    <details className="mt-0.5 text-[11px]">
      <summary
        className={cn(
          "w-fit cursor-pointer select-none py-1 font-semibold text-blue",
          toque && "flex min-h-11 items-center",
        )}
      >
        Ver eventos ({eventos.length})
      </summary>
      <ul className="space-y-1">
        {eventos.map((e, i) => (
          <li key={`${e.event_id}-${i}`} className="border-t border-line/60 pt-1">
            <span className="text-muted">{formatDate(e.data)} · </span>
            <Link to={`/events/${e.event_id}`} className="break-words text-ink hover:underline">
              {e.titulo}
            </Link>
            <span className="text-muted"> · {e.funcao}</span>
          </li>
        ))}
      </ul>
    </details>
  );
}

/** Para onde a descrição leva: o evento, ou o pacote do valor fechado (401). */
function destinoDe(item: PagamentoItem): string | null {
  if (item.event_id) return `/events/${item.event_id}`;
  if (item.valor_fechado) return `/financeiro/valores-fechados/${item.valor_fechado.pacote_id}`;
  return null;
}

/** Linha da tabela — desktop (`xl` e acima, onde os 1040px da tabela cabem). */
export function PagamentoRow({
  item,
  statusLabels,
  selected,
  selectable,
  onToggleSelect,
  onOpenAdvances,
}: PagamentoViewProps) {
  const bucket = bucketOf(item);
  const tone = BUCKET_TONE[bucket];
  const descricao = descricaoDe(item);
  const destino = destinoDe(item);

  return (
    <tr className={cn("border-b border-line align-top transition-colors last:border-0", tone.row)}>
      {/* Seleção em lote — barra lateral roxa marca a linha marcada. A borda existe sempre
          (transparente quando não selecionada) para a linha não "pular" 4px ao marcar. */}
      <td
        className={cn(
          "border-l-4 border-l-transparent px-2 py-2",
          selected && "border-l-accent bg-accent-soft",
        )}
      >
        {selectable && (
          <input
            type="checkbox"
            checked={selected}
            onChange={() => onToggleSelect(item)}
            aria-label={`Selecionar ${descricao}`}
          />
        )}
      </td>

      {/* Vencimento */}
      <td className="whitespace-nowrap px-3 py-2 text-xs text-muted">
        {formatDate(item.date)}
        <AtrasoBadge item={item} className="mt-1 block w-fit" />
      </td>

      {/* Descrição detalhada: tipo + item */}
      <td className="px-3 py-2">
        <div className="flex flex-wrap items-center gap-1.5">
          <TypeBadge item={item} />
          {destino ? (
            <Link to={destino} className="font-bold text-ink hover:underline">
              {descricao}
            </Link>
          ) : (
            <span className="font-bold text-ink">{descricao}</span>
          )}
          {item.copy_label && (
            <CopyButton value={item.copy_label} label="Copiar descrição e data" />
          )}
        </div>
        {item.sublabel && <div className="mt-0.5 text-[11px] text-muted">{item.sublabel}</div>}
        <EventosDoValorFechado item={item} />
      </td>

      {/* Favorecido */}
      <td className="px-3 py-2 font-bold text-ink">{item.person_name || "—"}</td>

      {/* Valor */}
      <td className="whitespace-nowrap px-3 py-2 text-right">
        <div
          className={cn(
            "flex items-center justify-end gap-1 font-bold tabular-nums",
            item.amount < 0 ? "text-red" : "text-ink",
          )}
        >
          <span>{brl(item.amount)}</span>
          <CopyButton value={rawAmount(item.amount)} label="Copiar valor" />
        </div>
        <CommissionLines item={item} />
        <AdvanceHint item={item} />
        <div className="flex flex-col items-end">
          <DescontoMaterialHint item={item} />
          <AlteracaoHint item={item} />
          <DiferencaHint item={item} />
        </div>
        <AdvancesButton item={item} onOpenAdvances={onOpenAdvances} className="mt-1 h-7 px-2 text-[11px]" />
      </td>

      {/* Chave PIX + cópia rápida */}
      <td className="px-3 py-2 text-[11px]">
        {item.pix_key ? (
          <div className="flex items-start gap-1">
            <div className="min-w-0">
              <span className="break-all text-ink">{item.pix_key}</span>
              {item.pix_key_type && (
                <span className="mt-0.5 block text-[10px] font-semibold uppercase text-muted">
                  {item.pix_key_type}
                </span>
              )}
            </div>
            <CopyButton value={item.pix_key} label="Copiar chave PIX" />
          </div>
        ) : (
          <span className="text-muted">—</span>
        )}
      </td>

      {/* Situação */}
      <td className="whitespace-nowrap px-3 py-2">
        {bucket === "futuro" && (
          <span className="mb-1 inline-block rounded-md bg-gold-soft px-1.5 py-0.5 text-[10px] font-bold text-gold-ink">
            ⏳ Futuro
          </span>
        )}
        <StatusSelect item={item} statusLabels={statusLabels} />
      </td>
    </tr>
  );
}

/** Cartão — celular e tablet (abaixo de `xl`). */
export function PagamentoCard({
  item,
  statusLabels,
  selected,
  selectable,
  onToggleSelect,
  onOpenAdvances,
}: PagamentoViewProps) {
  const bucket = bucketOf(item);
  const tone = BUCKET_TONE[bucket];
  const descricao = descricaoDe(item);
  const destino = destinoDe(item);

  return (
    <div
      className={cn(
        "rounded-lg border p-3",
        tone.row,
        selected ? "border-accent ring-2 ring-accent/30" : "border-line",
      )}
    >
      <div className="flex items-start gap-2">
        {selectable && (
          // Alvo de 44px (Princípio VIII) sem afastar o texto: o rótulo cresce com margem
          // negativa, então a caixa cresce para dentro do respiro que o card já tem.
          <label className="-m-1.5 flex h-11 w-11 shrink-0 cursor-pointer items-center justify-center">
            <input
              type="checkbox"
              className="h-5 w-5"
              checked={selected}
              onChange={() => onToggleSelect(item)}
              aria-label={`Selecionar ${descricao}`}
            />
          </label>
        )}
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-1.5">
            <TypeBadge item={item} />
            <span className="text-[11px] font-semibold text-muted">{formatDate(item.date)}</span>
            <AtrasoBadge item={item} />
            {bucket === "futuro" && (
              <span className="rounded-md bg-gold-soft px-1.5 py-0.5 text-[10px] font-bold text-gold-ink">
                ⏳ Futuro
              </span>
            )}
          </div>
          <div className="mt-1 flex flex-wrap items-center gap-1.5">
            {destino ? (
              <Link
                to={destino}
                className="break-words text-sm font-bold text-ink hover:underline"
              >
                {descricao}
              </Link>
            ) : (
              <span className="break-words text-sm font-bold text-ink">{descricao}</span>
            )}
            {item.copy_label && (
              <CopyButton value={item.copy_label} label="Copiar descrição e data" />
            )}
          </div>
          {item.sublabel && <div className="mt-0.5 text-[11px] text-muted">{item.sublabel}</div>}
          <EventosDoValorFechado item={item} toque />
          {item.person_name && (
            <div className="mt-0.5 text-xs text-muted">
              Favorecido: <span className="font-bold text-ink">{item.person_name}</span>
            </div>
          )}
        </div>
      </div>

      <div className="mt-2 flex flex-wrap items-end justify-between gap-2">
        <div className="min-w-0">
          <div className="flex items-center gap-1.5">
            <span
              className={cn("text-lg font-bold tabular-nums", item.amount < 0 ? "text-red" : "text-ink")}
            >
              {brl(item.amount)}
            </span>
            <CopyButton value={rawAmount(item.amount)} label="Copiar valor" />
          </div>
          <CommissionLines item={item} toque />
          <AdvanceHint item={item} />
          <DescontoMaterialHint item={item} />
          <AlteracaoHint item={item} />
          <DiferencaHint item={item} />
        </div>
        <StatusSelect
          item={item}
          statusLabels={statusLabels}
          className="h-11 px-2 text-sm"
        />
      </div>

      {item.pix_key && (
        <div className="mt-2 flex items-start gap-1.5 border-t border-line/70 pt-2 text-[11px]">
          <span className="shrink-0 font-semibold uppercase text-muted">
            PIX{item.pix_key_type ? ` · ${item.pix_key_type}` : ""}
          </span>
          <span className="min-w-0 flex-1 break-all text-ink">{item.pix_key}</span>
          <CopyButton value={item.pix_key} label="Copiar chave PIX" />
        </div>
      )}

      {/* Alvo de toque de 44px (Princípio VIII) — o `sm` do botão tem 36px. */}
      <AdvancesButton item={item} onOpenAdvances={onOpenAdvances} className="mt-2 h-11 w-full" />
    </div>
  );
}
