import { useEffect, useState } from "react";
import { copyToClipboard } from "../lib/clipboard";
import {
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Skeleton,
} from "@manto/ui";
import { MoneyInput, formatBRL } from "@manto/money";
import { ApiRequestError } from "@manto/api-client";
import { useCotacaoCartao } from "../lib/cartao";

const brl = (n: number) => `R$ ${formatBRL(n)}`;
const LABEL = "mb-1 block text-xs font-semibold uppercase text-muted";
const INPUT = "h-10 w-full rounded-md border border-line bg-panel px-3 text-base text-ink";
/** Espera sem digitação antes de pedir a cotação: o campo emite um valor por tecla. */
const ESPERA_MS = 400;
/** Abaixo disto a operadora pode não oferecer todas as parcelas (ela não publica o mínimo por parcela). */
const VALOR_PEQUENO = 100;

interface CotacaoCartaoDialogProps {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  /** Valor sugerido ao abrir, em reais. Zero ou ausente: o campo abre zerado e a tela pede o valor. */
  valorInicial?: number | null;
  /** No evento a pessoa cota o que falta, o sinal ou outro valor; no orçamento o valor é o da duração. */
  editavel?: boolean;
  /** De onde vem o valor sugerido ("o que falta desta venda", "3 horas"). */
  origem?: string;
}

/**
 * "Quanto fica no cartão" (feature 382): a tabela de 1x a 12x com a taxa da operadora por conta da cliente, e o
 * texto pronto para copiar. Não cria link nem grava nada. Um diálogo só, usado no resultado do orçamento e no
 * bloco de comprovantes do evento.
 */
export function CotacaoCartaoDialog({
  open,
  onOpenChange,
  valorInicial,
  editavel = false,
  origem,
}: CotacaoCartaoDialogProps) {
  const inicial = valorInicial && valorInicial > 0 ? valorInicial : 0;
  const [digitado, setDigitado] = useState(inicial);
  const [valor, setValor] = useState(inicial);
  const [copiado, setCopiado] = useState(false);

  // Cada abertura parte do valor sugerido naquele momento (o que falta muda quando entra um comprovante).
  useEffect(() => {
    if (open) {
      setDigitado(inicial);
      setValor(inicial);
      setCopiado(false);
    }
  }, [open, inicial]);

  useEffect(() => {
    const espera = setTimeout(() => setValor(digitado), ESPERA_MS);
    return () => clearTimeout(espera);
  }, [digitado]);

  const cotacao = useCotacaoCartao(valor, open);
  const dados = valor > 0 ? cotacao.data : undefined;
  const erroDoValor =
    cotacao.error instanceof ApiRequestError ? (cotacao.error.fields?.valor ?? null) : null;

  const copiar = async () => {
    if (!dados) return;
    if (await copyToClipboard(dados.mensagem)) {
      setCopiado(true);
      setTimeout(() => setCopiado(false), 2000);
    } else {
      // Clipboard bloqueado (permissão negada): a tabela continua na tela para ler ou selecionar.
      setCopiado(false);
    }
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-md">
        <DialogHeader>
          <DialogTitle>Quanto fica no cartão</DialogTitle>
          <DialogDescription>
            Valor que a cliente paga no cartão de crédito, com a taxa da operadora incluída. Nenhum link é criado.
          </DialogDescription>
        </DialogHeader>

        <div className="space-y-3">
          {editavel ? (
            <div>
              <label className={LABEL} htmlFor="cotacao-cartao-valor">
                Valor a cotar
              </label>
              <MoneyInput
                id="cotacao-cartao-valor"
                className={INPUT}
                value={digitado}
                onValueChange={setDigitado}
                aria-invalid={Boolean(erroDoValor)}
              />
              {erroDoValor ? (
                <p className="mt-1 text-xs text-red" role="alert">
                  {erroDoValor}
                </p>
              ) : (
                origem && inicial > 0 && <p className="mt-1 text-xs text-muted">Sugerido: {origem}.</p>
              )}
            </div>
          ) : (
            <p className="text-sm text-ink">
              <span className="text-muted">{origem ? `${origem}: ` : "Valor: "}</span>
              <span className="font-semibold tabular-nums">{brl(valor)}</span>
            </p>
          )}

          {valor <= 0 && !erroDoValor && (
            <p className="rounded-md border border-line bg-surface-2 p-3 text-sm text-muted">
              Informe o valor a cotar.
            </p>
          )}

          {valor > 0 && cotacao.isPending && (
            <div className="space-y-2" aria-busy="true">
              <Skeleton className="h-6 w-full" />
              <Skeleton className="h-6 w-full" />
              <Skeleton className="h-6 w-full" />
              <Skeleton className="h-6 w-full" />
            </div>
          )}

          {valor > 0 && cotacao.isError && !erroDoValor && (
            <div className="flex items-center justify-between gap-3 rounded-md border border-line p-3">
              <p className="text-sm text-red" role="alert">
                Não foi possível calcular. Tente novamente.
              </p>
              <Button variant="outline" size="sm" onClick={() => cotacao.refetch()}>
                Tentar novamente
              </Button>
            </div>
          )}

          {dados && !cotacao.isError && (
            <>
              <ul
                className={`divide-y divide-line rounded-md border border-line ${
                  cotacao.isPlaceholderData ? "opacity-60" : ""
                }`}
              >
                {dados.linhas.map((linha) => (
                  <li key={linha.parcelas} className="flex items-baseline justify-between gap-3 px-3 py-2">
                    <span className="whitespace-nowrap text-sm font-medium tabular-nums text-ink">
                      {linha.parcelas}x de {brl(linha.parcela)}
                    </span>
                    <span className="whitespace-nowrap text-xs tabular-nums text-muted">
                      {linha.parcelas > 1 ? `total ${brl(linha.total)}` : "à vista"}
                    </span>
                  </li>
                ))}
              </ul>
              <p className="text-xs text-muted">
                Estimativa pela tabela de taxas de hoje. O valor exato aparece para a cliente na hora do pagamento.
                {dados.valor < VALOR_PEQUENO &&
                  " Em valores baixos, a operadora pode não oferecer todas as parcelas."}
              </p>
            </>
          )}
        </div>

        <DialogFooter>
          <Button variant="outline" size="sm" onClick={() => onOpenChange(false)}>
            Fechar
          </Button>
          <Button size="sm" onClick={copiar} disabled={!dados || cotacao.isError || cotacao.isPlaceholderData}>
            {copiado ? "Valores copiados" : "Copiar valores do cartão"}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
