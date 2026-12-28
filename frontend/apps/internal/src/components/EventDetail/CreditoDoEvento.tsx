import { useState } from "react";
import { Link } from "react-router-dom";
import {
  Button,
  ConfirmDialog,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Input,
} from "@manto/ui";
import { MoneyInput } from "@manto/money";
import type { EventoDetalhe } from "../../lib/agenda";
import {
  dataBr,
  useCreditoDoEvento,
  useDesfazerUso,
  useRecusarReducao,
  useUsarCredito,
  type CertificadoDoCredito,
  type Credito,
  type UsoDoCredito,
} from "../../lib/creditos";
import { CertificadoCreditoDialog } from "../creditos/CertificadoCreditoDialog";
import { SituacaoDoCreditoBadge } from "../creditos/SituacaoDoCreditoBadge";
import { ReduzirFestaDialog } from "./ReduzirFestaDialog";
import { brl, Panel } from "./parts";

const FIELD =
  "h-10 w-full rounded-md border border-line bg-panel px-3 text-sm text-ink focus:outline-none focus:ring-2 focus:ring-blue";

function UsarCreditoDialog({
  eventId,
  credito,
  falta,
  onClose,
}: {
  eventId: number;
  credito: Credito | null;
  falta: number;
  onClose: () => void;
}) {
  const usar = useUsarCredito(eventId);
  const maximo = credito ? Math.min(credito.saldo, falta) : 0;
  const [valor, setValor] = useState(maximo);
  if (!credito) return null;
  return (
    <Dialog open onOpenChange={(aberto) => !aberto && onClose()}>
      <DialogContent open className="max-w-md">
        <DialogHeader>
          <DialogTitle>Usar o crédito {credito.numero}</DialogTitle>
          <DialogDescription>
            Saldo de {brl(credito.saldo)}, válido até {dataBr(credito.validade)}. Faltam {brl(falta)} nesta festa.
          </DialogDescription>
        </DialogHeader>
        <label className="mb-1 block text-xs font-semibold uppercase text-muted" htmlFor="usar-credito-valor">
          Valor a usar
        </label>
        <MoneyInput
          id="usar-credito-valor"
          className={FIELD}
          value={valor}
          onValueChange={setValor}
          aria-invalid={usar.isError || valor > maximo}
        />
        {valor > maximo && <p className="mt-1 text-xs text-red">Use até {brl(maximo)}.</p>}
        {usar.isError && (
          <p className="mt-1 text-sm text-red" role="alert">
            {usar.error.fields?.valor ?? usar.error.message}
          </p>
        )}
        <DialogFooter>
          <Button variant="outline" size="sm" onClick={onClose}>
            Voltar
          </Button>
          <Button
            size="sm"
            loading={usar.isPending}
            disabled={valor <= 0 || valor > maximo}
            onClick={() => usar.mutate({ creditoId: credito.id, valor }, { onSuccess: onClose })}
          >
            Usar crédito
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

/**
 * O crédito na página do evento (feature 400): o que entrou de crédito nesta festa, o que a cliente
 * tem para usar, o que nasceu daqui (com o certificado) e o "Reduzir a festa". Só Comercial e
 * Superadmin; para os outros o servidor recusa e o painel não aparece.
 */
export function CreditoDoEvento({ data }: { data: EventoDetalhe }) {
  const event = data.event;
  const pode = Boolean(data.flags.can_request_delete || data.flags.can_delete);
  const query = useCreditoDoEvento(event.id, pode);
  const desfazer = useDesfazerUso();
  const recusar = useRecusarReducao(event.id);
  const [usando, setUsando] = useState<Credito | null>(null);
  const [desfazendo, setDesfazendo] = useState<UsoDoCredito | null>(null);
  const [reduzindo, setReduzindo] = useState(false);
  const [recusando, setRecusando] = useState(false);
  const [motivoRecusa, setMotivoRecusa] = useState("");
  const [certificado, setCertificado] = useState<CertificadoDoCredito | null>(null);
  const [aviso, setAviso] = useState("");
  const info = query.data;
  if (!pode || !info) return null;

  const { pedido, motivo_de_nao_reduzir: bloqueio } = info.reducao;
  const cancelado = Boolean(event.cancelled_at);
  const venda = data.venda?.sale_value ?? 0;
  const podeUsar = info.falta_pagar > 0 && info.disponiveis.length > 0;
  const vazio =
    !podeUsar && !pedido && info.gerados.length === 0 && info.usos.length === 0 && info.vencidos.length === 0;
  // No cancelado sem crédito, e na festa sem venda, não há o que mostrar.
  if (vazio && (cancelado || Boolean(bloqueio))) return null;

  return (
    <Panel
      title="Crédito da cliente"
      actions={
        !cancelado && !pedido && !bloqueio ? (
          <Button variant="outline" size="sm" onClick={() => setReduzindo(true)}>
            {info.pode_decidir ? "Reduzir a festa" : "Solicitar redução"}
          </Button>
        ) : null
      }
    >
      <div className="space-y-3 text-sm">
        {aviso && (
          <p className="text-green" role="status">
            {aviso}
          </p>
        )}

        {pedido && (
          <div className="rounded-md border border-gold/40 bg-gold-soft p-3" role="status">
            <p className="font-semibold text-gold-ink">Redução pedida, aguardando o Superadmin</p>
            <p className="mt-0.5 text-ink">
              Venda de {brl(pedido.venda_antes)} para {brl(pedido.venda_nova)}
              {pedido.credito > 0 && `, com crédito de ${brl(pedido.credito)}`}
              {pedido.devolucao > 0 && `, devolução de ${brl(pedido.devolucao)} por PIX`}.
            </p>
            {pedido.motivo && <p className="mt-0.5 text-ink">{pedido.motivo}</p>}
            <p className="mt-0.5 text-xs text-muted">
              Pedido em {dataBr(pedido.pedido_em)}
              {pedido.pedido_por ? ` por ${pedido.pedido_por}` : ""}.
            </p>
            {info.pode_decidir && (
              <div className="mt-2 flex flex-wrap gap-2">
                <Button size="sm" onClick={() => setReduzindo(true)}>
                  Analisar e aprovar
                </Button>
                <Button
                  size="sm"
                  variant="ghost"
                  onClick={() => {
                    recusar.reset();
                    setMotivoRecusa("");
                    setRecusando(true);
                  }}
                >
                  Recusar pedido
                </Button>
              </div>
            )}
          </div>
        )}

        {info.falta_pagar > 0 &&
          info.disponiveis.map((c) => (
            <div
              key={c.id}
              className="flex flex-wrap items-center justify-between gap-2 rounded-md border border-line bg-surface-2 p-3"
            >
              <span className="min-w-0 text-ink">
                {c.cliente.nome} tem <strong className="tabular-nums">{brl(c.saldo)}</strong> de crédito ({c.numero},
                até {dataBr(c.validade)}).
              </span>
              <Button size="sm" onClick={() => setUsando(c)}>
                Usar nesta festa
              </Button>
            </div>
          ))}
        {info.vencidos.map((c) => (
          <p key={c.id} className="text-muted">
            O crédito {c.numero}, de {brl(c.saldo)}, venceu em {dataBr(c.validade)}.{" "}
            <Link to={`/clientes/creditos?credito=${c.id}`} className="text-blue underline">
              {info.pode_decidir ? "Prorrogar" : "Ver crédito"}
            </Link>
          </p>
        ))}

        {info.usos.length > 0 && (
          <ul className="divide-y divide-line">
            {info.usos.map((u) => (
              <li key={u.id} className="flex flex-wrap items-center justify-between gap-2 py-1.5">
                <span className="text-ink">
                  Usado aqui: <strong className="tabular-nums">{brl(u.valor)}</strong> do {u.numero}
                  <span className="block text-xs text-muted">
                    {dataBr(u.em)}
                    {u.por ? ` por ${u.por}` : ""}
                  </span>
                </span>
                {u.pode_desfazer && (
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={() => {
                      desfazer.reset();
                      setDesfazendo(u);
                    }}
                  >
                    Desfazer
                  </Button>
                )}
              </li>
            ))}
          </ul>
        )}

        {info.gerados.length > 0 && (
          <ul className="divide-y divide-line">
            {info.gerados.map((c) => (
              <li key={c.id} className="flex flex-wrap items-center justify-between gap-2 py-1.5">
                <span className="min-w-0 text-ink">
                  Crédito gerado:{" "}
                  <Link to={`/clientes/creditos?credito=${c.id}`} className="text-blue underline">
                    {c.numero}
                  </Link>{" "}
                  de <span className="tabular-nums">{brl(c.valor)}</span>
                  <span className="mt-0.5 flex flex-wrap items-center gap-2 text-xs text-muted">
                    Saldo {brl(c.saldo)} · até {dataBr(c.validade)} <SituacaoDoCreditoBadge credito={c} />
                  </span>
                </span>
                {c.saldo > 0 && (
                  <Button variant="outline" size="sm" onClick={() => setCertificado(c.certificado)}>
                    Ver certificado
                  </Button>
                )}
              </li>
            ))}
          </ul>
        )}

        {vazio && (
          <p className="text-muted">
            Se a cliente diminuir a festa, o que ela pagou a mais pode virar crédito para outra data.
          </p>
        )}
      </div>

      <UsarCreditoDialog
        key={usando?.id ?? "nenhum"}
        eventId={event.id}
        credito={usando}
        falta={info.falta_pagar}
        onClose={() => setUsando(null)}
      />
      <ConfirmDialog
        open={desfazendo !== null}
        title="Desfazer o uso do crédito?"
        description={
          desfazendo
            ? `${brl(desfazendo.valor)} voltam ao saldo do ${desfazendo.numero}, e a festa volta a dever esse valor.`
            : ""
        }
        confirmLabel="Desfazer uso"
        pending={desfazer.isPending}
        error={desfazer.isError ? desfazer.error.message : null}
        onConfirm={() => desfazendo && desfazer.mutate(desfazendo.id, { onSuccess: () => setDesfazendo(null) })}
        onOpenChange={(aberto) => !aberto && setDesfazendo(null)}
      />
      <ConfirmDialog
        open={recusando}
        title="Recusar o pedido de redução?"
        description={
          <span className="block space-y-2">
            <span className="block">A venda continua como está, e quem pediu é avisado no sino.</span>
            <Input
              aria-label="Motivo da recusa (opcional)"
              placeholder="Motivo da recusa (opcional)"
              value={motivoRecusa}
              onChange={(e) => setMotivoRecusa(e.target.value)}
            />
          </span>
        }
        confirmLabel="Recusar pedido"
        pending={recusar.isPending}
        error={recusar.isError ? recusar.error.message : null}
        onConfirm={() =>
          recusar.mutate(motivoRecusa.trim() ? { motivo: motivoRecusa.trim() } : {}, {
            onSuccess: () => setRecusando(false),
          })
        }
        onOpenChange={setRecusando}
      />
      <ReduzirFestaDialog
        eventId={event.id}
        eventTitle={event.title}
        venda={venda}
        info={info}
        open={reduzindo}
        onOpenChange={setReduzindo}
        onPedida={() => setAviso("Pedido enviado. O Superadmin foi avisado.")}
        onReduzida={(credito, avisos) => {
          setAviso(["Festa reduzida.", ...avisos].join(" "));
          if (credito) setCertificado(credito.certificado);
        }}
      />
      <CertificadoCreditoDialog
        certificado={certificado}
        open={certificado !== null}
        onOpenChange={(aberto) => !aberto && setCertificado(null)}
      />
    </Panel>
  );
}
