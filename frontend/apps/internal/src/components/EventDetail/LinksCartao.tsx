import { useEffect, useRef, useState } from "react";
import { copyToClipboard } from "../../lib/clipboard";
import { useQueryClient } from "@tanstack/react-query";
import {
  Badge,
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@manto/ui";
import { MoneyInput } from "@manto/money";
import { ApiRequestError } from "@manto/api-client";
import type { EventoDetalhe } from "../../lib/agenda";
import {
  rotuloDaForma,
  useCancelarLinkCartao,
  useGerarLinkCartao,
  type LinkCartaoItem,
  type LinksCartao as Links,
  type SituacaoDoLink,
} from "../../lib/linkCartao";
import { brl, formatDateTime, formatDay } from "./parts";

const LABEL = "mb-1 block text-xs font-semibold uppercase text-muted";
const INPUT = "h-11 w-full rounded-md border border-line bg-panel px-3 text-base text-ink";
/** Enquanto há link aguardando, o evento é relido para o pagamento aparecer sem recarregar a página. */
const RELER_MS = 20_000;

const SITUACAO: Record<SituacaoDoLink, { texto: string; tom: "gold" | "green" | "neutral" }> = {
  aguardando: { texto: "Aguardando pagamento", tom: "gold" },
  pago: { texto: "Pago", tom: "green" },
  cancelado: { texto: "Cancelado", tom: "neutral" },
  vencido: { texto: "Vencido", tom: "neutral" },
};

function novaChave(): string {
  if (typeof crypto !== "undefined" && "randomUUID" in crypto) return crypto.randomUUID();
  return `${Date.now()}-${Math.random().toString(36).slice(2, 12)}`;
}

/** Copia e mostra "copiado" por dois segundos; `false` quando o navegador bloqueia a área de transferência. */
function useCopiar() {
  const [copiado, setCopiado] = useState<string | null>(null);
  const copiar = async (marca: string, texto: string) => {
    if (await copyToClipboard(texto)) {
      setCopiado(marca);
      setTimeout(() => setCopiado((atual) => (atual === marca ? null : atual)), 2000);
    } else {
      // Área de transferência bloqueada: o endereço continua na tela para selecionar.
      setCopiado(null);
    }
  };
  return { copiado, copiar };
}

function BotoesDeCopiar({ link }: { link: LinkCartaoItem }) {
  const { copiado, copiar } = useCopiar();
  if (!link.url) return null;
  return (
    <>
      {link.mensagem && (
        <Button size="sm" onClick={() => copiar("mensagem", link.mensagem ?? "")}>
          {copiado === "mensagem" ? "Mensagem copiada" : "Copiar mensagem"}
        </Button>
      )}
      <Button variant="outline" size="sm" onClick={() => copiar("link", link.url ?? "")}>
        {copiado === "link" ? "Link copiado" : "Copiar link"}
      </Button>
    </>
  );
}

function LinkAberto({ link, eventId }: { link: LinkCartaoItem; eventId: number }) {
  const cancelar = useCancelarLinkCartao(eventId);
  return (
    <li className="rounded-md border border-line p-3">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <span className="flex flex-wrap items-center gap-2">
          <span className="text-sm font-semibold tabular-nums text-ink">{brl(link.valor)}</span>
          <Badge tone={SITUACAO[link.situacao].tom}>{SITUACAO[link.situacao].texto}</Badge>
        </span>
        <span className="text-xs text-muted">Vale até {formatDay(link.valido_ate)}</span>
      </div>
      <p className="mt-1 text-xs text-muted">
        Gerado{link.criado_por ? ` por ${link.criado_por}` : ""} em {formatDateTime(link.criado_em)}
      </p>
      <p className="mt-2 break-all rounded bg-surface-2 px-2 py-1 text-xs text-ink">{link.url}</p>
      <div className="mt-2 flex flex-wrap items-center gap-2">
        <BotoesDeCopiar link={link} />
        {link.pode_cancelar && (
          <Button
            variant="ghost"
            size="sm"
            className="text-red"
            loading={cancelar.isPending}
            onClick={() => {
              const aviso =
                "Cancelar este link de cartão?\n\nA InfinitePay mantém o link aberto até a validade. " +
                "Se a cliente pagar mesmo assim, o pagamento entra na venda com um aviso para conferir.";
              if (window.confirm(aviso)) cancelar.mutate(link.id);
            }}
          >
            Cancelar link
          </Button>
        )}
      </div>
      {cancelar.isError && (
        <p className="mt-2 text-sm text-red" role="alert">
          {cancelar.error?.message || "Não foi possível cancelar o link. Tente novamente."}
        </p>
      )}
    </li>
  );
}

function LinkEncerrado({ link }: { link: LinkCartaoItem }) {
  const pago = link.situacao === "pago";
  return (
    <li className="flex flex-wrap items-center justify-between gap-x-3 gap-y-1 py-1.5 text-sm">
      <span className="min-w-0 text-muted">
        <span className="tabular-nums text-ink">{brl(link.valor)}</span>
        {" · "}
        {pago
          ? `${rotuloDaForma(link.forma, link.parcelas)} em ${formatDateTime(link.pago_em)}`
          : `gerado em ${formatDateTime(link.criado_em)}`}
        {link.pendencia_texto && (
          <span className="mt-0.5 block text-xs text-red" role="status">
            Para conferir: {link.pendencia_texto}.
          </span>
        )}
      </span>
      <span className="flex items-center gap-2">
        {pago && link.recibo_url && (
          <a href={link.recibo_url} target="_blank" rel="noopener noreferrer" className="text-blue underline">
            Ver recibo
          </a>
        )}
        <Badge tone={SITUACAO[link.situacao].tom}>{SITUACAO[link.situacao].texto}</Badge>
      </span>
    </li>
  );
}

interface GerarLinkDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  eventId: number;
  links: Links;
}

/**
 * "Gerar link de cartão": o valor (sugerido: o que falta), a validade e, quando já há um link aguardando, o
 * aviso de que ele será cancelado. Depois de gerar, o mesmo diálogo mostra o link com os botões de copiar.
 */
function GerarLinkDialog({ open, onOpenChange, eventId, links }: GerarLinkDialogProps) {
  const gerar = useGerarLinkCartao(eventId);
  const [valor, setValor] = useState(links.falta);
  const [geradoId, setGeradoId] = useState<number | null>(null);
  // O 409 `link_aberto` de quem abriu o diálogo antes de outra pessoa gerar um link.
  const [abertoNoServidor, setAbertoNoServidor] = useState<{ valor: number } | null>(null);
  const chave = useRef(novaChave());

  // Cada abertura parte do que falta naquele momento, sem o resultado da anterior.
  useEffect(() => {
    if (open) {
      setValor(links.falta);
      setGeradoId(null);
      setAbertoNoServidor(null);
      chave.current = novaChave();
      gerar.reset();
    }
    // `gerar.reset` é estável; reagir a `links.falta` reabriria o formulário depois de gerar.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const aberto = links.items.find((item) => item.situacao === "aguardando" && item.id !== geradoId);
  const outro = aberto ? { valor: aberto.valor } : abertoNoServidor;
  const gerado = geradoId !== null ? links.items.find((item) => item.id === geradoId) : undefined;
  const erroDoValor = gerar.error instanceof ApiRequestError ? (gerar.error.fields?.valor ?? null) : null;
  const acima = valor > links.falta + 0.004;

  function trocarValor(novo: number) {
    setValor(novo);
    // Valor novo, tentativa nova: a chave só repete enquanto o pedido é o mesmo.
    chave.current = novaChave();
    if (gerar.isError) gerar.reset();
  }

  function enviar() {
    gerar.mutate(
      { valor, chave: chave.current, confirmarOutro: Boolean(outro) },
      {
        onSuccess: (atualizado) => {
          const novo = atualizado.links_cartao?.items.find((item) => item.situacao === "aguardando");
          setGeradoId(novo?.id ?? null);
          if (!novo) onOpenChange(false);
        },
        onError: (erro) => {
          if (erro instanceof ApiRequestError && erro.details?.codigo === "link_aberto") {
            const link = erro.details.link as { valor?: number } | undefined;
            setAbertoNoServidor({ valor: Number(link?.valor ?? 0) });
            gerar.reset();
          }
        },
      },
    );
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-md">
        <DialogHeader>
          <DialogTitle>{gerado ? "Link gerado" : "Gerar link de cartão"}</DialogTitle>
          <DialogDescription>
            {gerado
              ? "Envie o link à cliente. Quando ela pagar, o valor entra sozinho nesta venda."
              : "A cliente paga no cartão de crédito pela InfinitePay, com a taxa do parcelamento por conta " +
                "dela. Quando o pagamento for confirmado, o valor entra sozinho nesta venda."}
          </DialogDescription>
        </DialogHeader>

        {gerado ? (
          <div className="space-y-3">
            <p className="text-sm text-ink">
              <span className="font-semibold tabular-nums">{brl(gerado.valor)}</span>
              <span className="text-muted"> · vale até {formatDay(gerado.valido_ate)}</span>
            </p>
            <p className="break-all rounded bg-surface-2 px-2 py-1 text-xs text-ink">{gerado.url}</p>
            <div className="flex flex-wrap gap-2">
              <BotoesDeCopiar link={gerado} />
            </div>
          </div>
        ) : (
          <div className="space-y-3">
            <div>
              <label className={LABEL} htmlFor="link-cartao-valor">
                Valor do link
              </label>
              <MoneyInput
                id="link-cartao-valor"
                className={INPUT}
                value={valor}
                onValueChange={trocarValor}
                aria-invalid={Boolean(erroDoValor) || acima}
              />
              {erroDoValor || acima ? (
                <p className="mt-1 text-xs text-red" role="alert">
                  {erroDoValor ?? `O valor passa do que falta desta venda (${brl(links.falta)}).`}
                </p>
              ) : (
                <p className="mt-1 text-xs text-muted">
                  Falta desta venda: {brl(links.falta)}. A taxa do cartão é somada na página do pagamento.
                </p>
              )}
            </div>
            <p className="text-sm text-muted">
              O link vale até {formatDay(links.valido_ate_sugerido)} e aceita um pagamento só.
            </p>
            {outro && (
              <p className="rounded-md border border-line bg-surface-2 p-3 text-sm text-ink" role="status">
                Esta venda já tem um link de {brl(outro.valor)} aguardando pagamento. Ao gerar outro, o anterior é
                cancelado.
              </p>
            )}
            {gerar.isError && !erroDoValor && (
              <p className="rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
                {gerar.error?.message || "Não foi possível gerar o link. Tente novamente."}
              </p>
            )}
          </div>
        )}

        <DialogFooter>
          <Button variant="outline" size="sm" disabled={gerar.isPending} onClick={() => onOpenChange(false)}>
            {gerado ? "Fechar" : "Cancelar"}
          </Button>
          {!gerado && (
            <Button size="sm" loading={gerar.isPending} disabled={!(valor > 0) || acima} onClick={enviar}>
              {outro ? "Cancelar o anterior e gerar" : "Gerar link"}
            </Button>
          )}
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

/** O botão "Gerar link de cartão" com o diálogo. Não aparece sem a chave da InfinitePay configurada. */
export function GerarLinkCartao({ data }: { data: EventoDetalhe }) {
  const [aberto, setAberto] = useState(false);
  const links = data.links_cartao;
  if (!links?.pode_gerar) return null;
  return (
    <>
      <Button variant="outline" size="sm" onClick={() => setAberto(true)}>
        Gerar link de cartão
      </Button>
      <GerarLinkDialog open={aberto} onOpenChange={setAberto} eventId={data.event.id} links={links} />
    </>
  );
}

/**
 * Os links de cartão da venda (feature 382): os que aguardam pagamento, com copiar e cancelar; os encerrados
 * que pedem conferência; e, recolhido, o histórico. Some quando a venda nunca teve link.
 */
export function LinksCartao({ data }: { data: EventoDetalhe }) {
  const eventId = data.event.id;
  const queryClient = useQueryClient();
  const itens = data.links_cartao?.items ?? [];
  const aguardando = itens.filter((item) => item.situacao === "aguardando");
  const haAberto = aguardando.length > 0;

  useEffect(() => {
    if (!haAberto) return undefined;
    const relogio = setInterval(() => {
      if (document.visibilityState === "visible") {
        queryClient.invalidateQueries({ queryKey: ["event", eventId] });
      }
    }, RELER_MS);
    return () => clearInterval(relogio);
  }, [haAberto, eventId, queryClient]);

  if (itens.length === 0) return null;
  const encerrados = itens.filter((item) => item.situacao !== "aguardando");
  // O link pago e lançado já aparece na lista de pagamentos; aqui fica à vista só o que pede conferência.
  const paraConferir = encerrados.filter((item) => item.pendencia);
  const historico = encerrados.filter((item) => !item.pendencia);

  return (
    <section className="mb-3" aria-label="Links de cartão">
      <h4 className="mb-1 text-xs font-semibold uppercase text-muted">Links de cartão</h4>
      {haAberto && (
        <ul className="space-y-2">
          {aguardando.map((link) => (
            <LinkAberto key={link.id} link={link} eventId={eventId} />
          ))}
        </ul>
      )}
      {paraConferir.length > 0 && (
        <ul className="divide-y divide-line">
          {paraConferir.map((link) => (
            <LinkEncerrado key={link.id} link={link} />
          ))}
        </ul>
      )}
      {historico.length > 0 && (
        <details className="mt-1 text-sm">
          <summary className="cursor-pointer py-1 text-muted">
            {historico.length === 1 ? "1 link encerrado" : `${historico.length} links encerrados`}
          </summary>
          <ul className="divide-y divide-line">
            {historico.map((link) => (
              <LinkEncerrado key={link.id} link={link} />
            ))}
          </ul>
        </details>
      )}
    </section>
  );
}
