import { useEffect, useState, type FormEvent } from "react";
import { ApiRequestError } from "@manto/api-client";
import { Button, Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle } from "@manto/ui";
import { brl, useCancelarCobranca, type CobrancaMaterial } from "../../lib/cobrancasMaterial";

export interface CancelarCobrancaDialogProps {
  cobranca: CobrancaMaterial | null;
  onClose: () => void;
}

/**
 * Cancelar a cobrança (feature 399) — só o Superadmin, com motivo.
 *
 * Cancelar não devolve dinheiro: o que já foi descontado ou pago fica no histórico da cobrança, e o
 * que falta deixa de ser cobrado. Por isso o diálogo diz o efeito com o número antes do botão.
 */
export function CancelarCobrancaDialog({ cobranca, onClose }: CancelarCobrancaDialogProps) {
  const cancelar = useCancelarCobranca();
  const [motivo, setMotivo] = useState("");
  const [erroLocal, setErroLocal] = useState<string | null>(null);
  const aberto = cobranca !== null;

  useEffect(() => {
    setMotivo("");
    setErroLocal(null);
    cancelar.reset();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [cobranca?.id]);

  const confirmar = (evento: FormEvent) => {
    evento.preventDefault();
    if (!cobranca) return;
    if (!motivo.trim()) return setErroLocal("Informe o motivo.");
    setErroLocal(null);
    cancelar.mutate({ id: cobranca.id, motivo: motivo.trim() }, { onSuccess: onClose });
  };

  const erroDoMotivo =
    erroLocal ?? (cancelar.error instanceof ApiRequestError ? cancelar.error.fields?.motivo : undefined);
  const erroGeral =
    cancelar.isError && !erroDoMotivo
      ? cancelar.error?.message || "Não foi possível cancelar a cobrança. Tente novamente."
      : null;

  return (
    <Dialog open={aberto} onOpenChange={(proximo) => !proximo && !cancelar.isPending && onClose()}>
      <DialogContent open={aberto} className="max-w-md">
        <DialogHeader>
          <DialogTitle>Cancelar cobrança</DialogTitle>
          <DialogDescription>
            {cobranca ? `${cobranca.talento_nome} · ${cobranca.material}` : ""}
          </DialogDescription>
        </DialogHeader>

        {cobranca && (
          <form onSubmit={confirmar} className="space-y-4" noValidate>
            <p className="rounded-md border border-line bg-surface-2 p-3 text-sm text-ink" role="note">
              {cobranca.situacao === "aguardando_aprovacao"
                ? "A cobrança ainda não foi aprovada: nenhum cachê foi descontado."
                : cobranca.quitado > 0
                  ? `Os ${brl(cobranca.quitado)} já quitados continuam no histórico e não são devolvidos pelo sistema. Os ${brl(cobranca.saldo)} que faltam deixam de ser cobrados.`
                  : `Os ${brl(cobranca.saldo)} deixam de ser cobrados e o desconto sai da Planilha de Pagamentos.`}{" "}
              O cancelamento não pode ser desfeito.
            </p>

            <div>
              <label className="mb-1 block text-sm text-muted" htmlFor="cancelar-cobranca-motivo">
                Motivo
              </label>
              <textarea
                id="cancelar-cobranca-motivo"
                rows={3}
                className="w-full rounded-md border border-line-strong bg-panel px-3 py-2 text-sm text-ink focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring aria-[invalid=true]:border-red"
                value={motivo}
                aria-invalid={Boolean(erroDoMotivo)}
                disabled={cancelar.isPending}
                onChange={(e) => {
                  setMotivo(e.target.value);
                  setErroLocal(null);
                }}
              />
              {erroDoMotivo && (
                <p className="mt-1 text-xs text-red" role="alert">
                  {erroDoMotivo}
                </p>
              )}
            </div>

            {erroGeral && (
              <p className="text-sm text-red" role="alert">
                {erroGeral}
              </p>
            )}

            <div className="flex flex-wrap justify-end gap-2">
              <Button type="button" variant="ghost" onClick={onClose} disabled={cancelar.isPending}>
                Voltar
              </Button>
              <Button type="submit" className="bg-red hover:bg-red/90" loading={cancelar.isPending}>
                Cancelar cobrança
              </Button>
            </div>
          </form>
        )}
      </DialogContent>
    </Dialog>
  );
}
