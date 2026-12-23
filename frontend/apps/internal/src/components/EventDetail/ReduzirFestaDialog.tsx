import { useEffect, useRef, useState } from "react";
import {
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Input,
  Skeleton,
} from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import { MoneyInput } from "@manto/money";
import {
  usePedirReducao,
  usePreviaDaReducao,
  useReduzirFesta,
  type Credito,
  type CreditoDoEventoResposta,
  type ReducaoInput,
} from "../../lib/creditos";
import { CREDITO_VAZIO, CreditoBloco, restante, type CreditoState } from "../creditos/CreditoBloco";
import { brl } from "./parts";

const LABEL = "mb-1 block text-xs font-semibold uppercase text-muted";
const FIELD =
  "h-10 w-full rounded-md border border-line bg-panel px-3 text-sm text-ink focus:outline-none focus:ring-2 focus:ring-blue";

function Erro({ texto }: { texto?: string }) {
  if (!texto) return null;
  return (
    <p className="mt-1 text-xs text-red" role="alert">
      {texto}
    </p>
  );
}

export interface ReduzirFestaDialogProps {
  eventId: number;
  eventTitle: string;
  venda: number;
  info: CreditoDoEventoResposta;
  open: boolean;
  onOpenChange: (open: boolean) => void;
  /** O Superadmin reduziu: o crédito que nasceu (abre o certificado) e os avisos do servidor. */
  onReduzida: (credito: Credito | null, avisos: string[]) => void;
  onPedida: () => void;
}

/**
 * "Reduzir a festa" (feature 400): a cliente diminuiu a festa e o que ela pagou a mais vira crédito,
 * PIX ou os dois. O Comercial pede; o Superadmin faz direto ou decide o pedido, que abre preenchido.
 */
export function ReduzirFestaDialog({
  eventId,
  eventTitle,
  venda,
  info,
  open,
  onOpenChange,
  onReduzida,
  onPedida,
}: ReduzirFestaDialogProps) {
  const decide = info.pode_decidir;
  const pedido = info.reducao.pedido;
  const reduzir = useReduzirFesta(eventId);
  const pedir = usePedirReducao(eventId);
  const [vendaNova, setVendaNova] = useState(0);
  const [motivo, setMotivo] = useState("");
  const [credito, setCredito] = useState<CreditoState>(CREDITO_VAZIO);
  const [comPix, setComPix] = useState(false);
  const [pixValor, setPixValor] = useState(0);
  const [nome, setNome] = useState("");
  const [pix, setPix] = useState("");
  const [erros, setErros] = useState<Record<string, string>>({});
  const [erro, setErro] = useState("");
  // Até a pessoa digitar o crédito, ele acompanha a sobra que o servidor calcula.
  const [creditoEditado, setCreditoEditado] = useState(false);
  const preenchido = useRef(false);

  useEffect(() => {
    if (!open) {
      preenchido.current = false;
      return;
    }
    if (preenchido.current) return;
    preenchido.current = true;
    setVendaNova(pedido?.venda_nova ?? venda);
    setMotivo(pedido?.motivo ?? "");
    setCredito(
      pedido
        ? {
            ligado: pedido.credito > 0,
            valor: pedido.credito,
            validade: pedido.validade ?? info.validade_padrao,
          }
        : { ligado: Boolean(info.cliente), valor: 0, validade: info.validade_padrao },
    );
    setCreditoEditado(Boolean(pedido));
    setComPix((pedido?.devolucao ?? 0) > 0);
    setPixValor(pedido?.devolucao ?? 0);
    setNome(pedido?.nome ?? info.cliente?.nome ?? "");
    setPix(pedido?.pix ?? "");
    setErros({});
    setErro("");
  }, [open, pedido, venda, info]);

  const previa = usePreviaDaReducao(eventId, vendaNova, open && vendaNova > 0 && vendaNova <= venda);
  const conta = previa.emDia && previa.data?.valida ? previa.data : undefined;
  const sobra = conta?.sobra ?? 0;
  const devolve = comPix ? pixValor : 0;
  const maximo = conta ? restante(sobra, devolve) : null;

  useEffect(() => {
    if (maximo !== null && !creditoEditado) {
      setCredito((c) => (c.ligado && c.valor !== maximo ? { ...c, valor: maximo } : c));
    }
  }, [maximo, creditoEditado]);

  const deCredito = credito.ligado ? credito.valor : 0;
  const pendencia = (() => {
    if (vendaNova <= 0 || vendaNova > venda) return `Informe o novo valor da venda, até ${brl(venda)}.`;
    if (!motivo.trim()) return "Informe o motivo da redução.";
    if (previa.isError) return previa.error?.message ?? "Não foi possível conferir a conta. Tente novamente.";
    if (!conta) return "Conferindo a conta…";
    if (vendaNova === venda && sobra <= 0) return "Informe um valor menor que a venda de hoje.";
    if (credito.ligado && sobra > 0 && credito.valor <= 0) return "Informe o valor do crédito.";
    if (credito.ligado && credito.valor > 0 && !credito.validade) return "Informe a validade do crédito.";
    if (comPix && (pixValor <= 0 || !nome.trim() || !pix.trim())) return "Informe o valor da devolução, quem recebe e o PIX.";
    if (maximo !== null && (devolve > sobra || deCredito > maximo))
      return `Crédito e devolução somam mais do que sobra (${brl(sobra)}).`;
    if (Math.round((deCredito + devolve) * 100) < Math.round((conta.minimo_a_resolver ?? 0) * 100))
      return `Decida o destino de ${brl(conta.minimo_a_resolver)}: crédito, PIX ou os dois.`;
    return null;
  })();

  function enviar() {
    if (pendencia) return;
    setErros({});
    setErro("");
    const corpo: ReducaoInput = { venda_nova: vendaNova, motivo: motivo.trim(), venda_esperada: venda };
    if (deCredito > 0) corpo.credito = { valor: deCredito, validade: credito.validade };
    if (comPix) corpo.devolucao = { valor: pixValor, nome: nome.trim(), pix: pix.trim() };
    const onError = (e: ApiRequestError) => {
      if (e instanceof ApiRequestError && e.fields) setErros(e.fields);
      setErro(e.message);
    };
    if (decide) {
      reduzir.mutate(corpo, {
        onSuccess: (r) => {
          onOpenChange(false);
          onReduzida(r.credito, r.avisos);
        },
        onError,
      });
    } else {
      pedir.mutate(corpo, {
        onSuccess: () => {
          onOpenChange(false);
          onPedida();
        },
        onError,
      });
    }
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-xl">
        <DialogHeader>
          <DialogTitle>{decide ? "Reduzir a festa" : "Solicitar redução da festa"}</DialogTitle>
          <DialogDescription>“{eventTitle}”</DialogDescription>
        </DialogHeader>
        <div className="max-h-[65vh] space-y-3 overflow-y-auto pr-1">
          <div className="grid gap-3 sm:grid-cols-2">
            <div>
              <span className={LABEL}>Venda hoje</span>
              <p className="flex h-10 items-center text-sm font-semibold tabular-nums text-ink">{brl(venda)}</p>
            </div>
            <div>
              <label className={LABEL} htmlFor="reducao-venda-nova">
                Novo valor da venda
              </label>
              <MoneyInput
                id="reducao-venda-nova"
                className={FIELD}
                value={vendaNova}
                onValueChange={setVendaNova}
                aria-invalid={Boolean(erros.venda_nova)}
              />
              <Erro texto={erros.venda_nova} />
            </div>
          </div>

          <div>
            <label className={LABEL} htmlFor="reducao-motivo">
              Motivo
            </label>
            <Input
              id="reducao-motivo"
              value={motivo}
              onChange={(e) => setMotivo(e.target.value)}
              placeholder="Ex.: a cliente reduziu de seis para dois personagens"
              aria-invalid={Boolean(erros.motivo)}
            />
            <Erro texto={erros.motivo} />
          </div>

          {conta ? (
            <div className="rounded-md border border-line bg-surface-2 p-3 text-sm text-ink" aria-live="polite">
              <p>
                A cliente pagou <strong>{brl(conta.pago - conta.ja_devolvido)}</strong>.{" "}
                {sobra > 0 ? (
                  <>
                    Sobram <strong>{brl(sobra)}</strong>.
                  </>
                ) : (conta.falta_receber ?? 0) > 0 ? (
                  <>Ainda faltam {brl(conta.falta_receber)}; não há valor a virar crédito.</>
                ) : (
                  <>A festa fica quitada, sem sobra.</>
                )}
              </p>
              <p className="mt-1 text-muted">
                Comissão da venda: {brl(conta.comissao_antes)} → {brl(conta.comissao_depois)}. Se já foi paga, a
                diferença é descontada no próximo pagamento.
              </p>
              {(conta.bvs ?? []).map((b, i) => (
                <p key={i} className="text-muted">
                  BV{b.recebedor ? ` de ${b.recebedor}` : ""}: {brl(b.antes)} → {brl(b.depois)}.
                </p>
              ))}
            </div>
          ) : (
            previa.isFetching && <Skeleton className="h-16 w-full" />
          )}

          {sobra > 0 && (
            <>
              <CreditoBloco
                prefixo="reducao"
                state={credito}
                onChange={(patch) => {
                  if (patch.valor !== undefined && patch.ligado === undefined) setCreditoEditado(true);
                  setCredito((c) => ({ ...c, ...patch }));
                }}
                maximo={maximo}
                validadePadrao={info.validade_padrao}
                cliente={info.cliente?.nome}
                motivoBloqueio={
                  info.cliente ? null : "Associe a cliente ao evento, na aba Comercial, para deixar crédito."
                }
                erros={erros}
              />
              <fieldset className="rounded-md border border-line p-3">
                <legend className="px-1 text-xs font-semibold uppercase text-muted">Devolução por PIX</legend>
                <label className="flex min-h-11 cursor-pointer items-center gap-2 text-sm font-semibold text-ink">
                  <input
                    type="checkbox"
                    className="h-4 w-4"
                    checked={comPix}
                    onChange={(e) => setComPix(e.target.checked)}
                  />
                  Devolver uma parte por PIX
                </label>
                {comPix && (
                  <div className="mt-2 grid gap-3 sm:grid-cols-3">
                    <div>
                      <label className={LABEL} htmlFor="reducao-pix-valor">
                        Valor a devolver
                      </label>
                      <MoneyInput
                        id="reducao-pix-valor"
                        className={FIELD}
                        value={pixValor}
                        onValueChange={setPixValor}
                        aria-invalid={Boolean(erros.devolucao_valor)}
                      />
                      <Erro texto={erros.devolucao_valor} />
                    </div>
                    <div>
                      <label className={LABEL} htmlFor="reducao-nome">
                        Quem recebe
                      </label>
                      <Input
                        id="reducao-nome"
                        value={nome}
                        maxLength={200}
                        onChange={(e) => setNome(e.target.value)}
                        aria-invalid={Boolean(erros.devolucao_nome)}
                      />
                      <Erro texto={erros.devolucao_nome} />
                    </div>
                    <div>
                      <label className={LABEL} htmlFor="reducao-pix">
                        PIX
                      </label>
                      <Input
                        id="reducao-pix"
                        value={pix}
                        maxLength={120}
                        onChange={(e) => setPix(e.target.value)}
                        aria-invalid={Boolean(erros.devolucao_pix)}
                      />
                      <Erro texto={erros.devolucao_pix} />
                    </div>
                  </div>
                )}
              </fieldset>
            </>
          )}

          <p className="text-sm text-muted">
            O elenco e os personagens não mudam por esta tela: ajuste-os no evento.
            {!decide && " Nada muda na venda até o Superadmin aprovar."}
          </p>
          {(erro || pendencia) && (
            <p className={`text-sm ${erro ? "text-red" : "text-muted"}`} role={erro ? "alert" : undefined}>
              {erro || pendencia}
            </p>
          )}
        </div>
        <DialogFooter>
          <Button variant="outline" size="sm" onClick={() => onOpenChange(false)}>
            Voltar
          </Button>
          <Button
            size="sm"
            loading={reduzir.isPending || pedir.isPending}
            disabled={pendencia !== null}
            onClick={enviar}
          >
            {!decide ? "Enviar pedido" : pedido ? "Aprovar e reduzir" : "Reduzir a festa"}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
