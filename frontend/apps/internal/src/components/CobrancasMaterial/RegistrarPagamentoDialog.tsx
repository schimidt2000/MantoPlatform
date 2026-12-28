import { useEffect, useState, type FormEvent } from "react";
import { ApiRequestError } from "@manto/api-client";
import { formatBRL, MoneyInput } from "@manto/money";
import {
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  FileUpload,
  Input,
} from "@manto/ui";
import {
  ACEITA_COMPROVANTE,
  TAMANHO_MAXIMO,
  brl,
  useRegistrarPagamento,
  type CobrancaMaterial,
} from "../../lib/cobrancasMaterial";
import { todayIso } from "../../lib/pagamentos";

const CAMPO =
  "h-11 w-full rounded-md border border-line-strong bg-panel px-3 text-sm text-ink " +
  "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring aria-[invalid=true]:border-red";

function campo(erro: unknown, nome: string): string | undefined {
  return erro instanceof ApiRequestError ? erro.fields?.[nome] : undefined;
}

export interface RegistrarPagamentoDialogProps {
  cobranca: CobrancaMaterial | null;
  onClose: () => void;
}

/**
 * Pagamento direto da pessoa à Manto (feature 399): valor, data e comprovante.
 *
 * O valor nasce com o que falta e não passa dele — quem confere de verdade é o servidor, com a
 * cobrança travada, porque um desconto em cachê pode ter sido gravado enquanto o diálogo estava aberto.
 */
export function RegistrarPagamentoDialog({ cobranca, onClose }: RegistrarPagamentoDialogProps) {
  const registrar = useRegistrarPagamento();
  const [valor, setValor] = useState(0);
  const [data, setData] = useState(todayIso());
  const [comprovante, setComprovante] = useState<File | null>(null);
  const [erroLocal, setErroLocal] = useState<string | null>(null);
  const aberto = cobranca !== null;

  useEffect(() => {
    if (!cobranca) return;
    setValor(cobranca.saldo);
    setData(todayIso());
    setComprovante(null);
    setErroLocal(null);
    registrar.reset();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [cobranca?.id]);

  const enviar = (evento: FormEvent) => {
    evento.preventDefault();
    if (!cobranca) return;
    setErroLocal(null);
    if (valor <= 0) return setErroLocal("Informe o valor pago.");
    if (valor > cobranca.saldo) return setErroLocal(`Passa do que falta: ${brl(cobranca.saldo)}.`);
    if (!comprovante) return setErroLocal("Insira o comprovante do pagamento.");
    registrar.mutate(
      { id: cobranca.id, valor: formatBRL(valor), data, comprovante },
      { onSuccess: onClose },
    );
  };

  const erro =
    erroLocal ??
    (registrar.isError
      ? registrar.error?.message || "Não foi possível registrar o pagamento. Tente novamente."
      : null);

  return (
    <Dialog open={aberto} onOpenChange={(proximo) => !proximo && !registrar.isPending && onClose()}>
      <DialogContent open={aberto} className="max-w-md">
        <DialogHeader>
          <DialogTitle>Registrar pagamento</DialogTitle>
          <DialogDescription>
            {cobranca ? `${cobranca.talento_nome} · ${cobranca.material} · falta ${brl(cobranca.saldo)}` : ""}
          </DialogDescription>
        </DialogHeader>

        <form onSubmit={enviar} className="space-y-4" noValidate>
          <div className="flex flex-wrap gap-3">
            <label className="min-w-0 flex-1 basis-36">
              <span className="mb-1 block text-sm text-muted">Valor pago</span>
              <MoneyInput
                className={CAMPO}
                value={valor}
                aria-label="Valor pago"
                aria-invalid={Boolean(campo(registrar.error, "valor"))}
                disabled={registrar.isPending}
                onValueChange={(v) => {
                  setValor(v);
                  setErroLocal(null);
                  if (registrar.isError) registrar.reset();
                }}
              />
            </label>
            <label className="min-w-0 flex-1 basis-36">
              <span className="mb-1 block text-sm text-muted">Data do pagamento</span>
              <Input
                type="date"
                value={data}
                max={todayIso()}
                aria-label="Data do pagamento"
                aria-invalid={Boolean(campo(registrar.error, "data"))}
                disabled={registrar.isPending}
                onChange={(e) => setData(e.target.value)}
              />
            </label>
          </div>

          <FileUpload
            key={cobranca?.id ?? 0}
            label="Comprovante"
            required
            accept={ACEITA_COMPROVANTE}
            maxSizeBytes={TAMANHO_MAXIMO}
            error={campo(registrar.error, "comprovante")}
            onChange={(arquivo) => {
              setComprovante(arquivo);
              setErroLocal(null);
            }}
          />

          {erro && (
            <p className="text-sm text-red" role="alert">
              {erro}
            </p>
          )}

          <div className="flex flex-wrap justify-end gap-2">
            <Button type="button" variant="ghost" onClick={onClose} disabled={registrar.isPending}>
              Cancelar
            </Button>
            <Button type="submit" loading={registrar.isPending}>
              Registrar pagamento
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  );
}
