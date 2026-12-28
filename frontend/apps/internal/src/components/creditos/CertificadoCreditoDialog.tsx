import { useEffect, useMemo, useRef, useState } from "react";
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
import { formatBRL } from "@manto/money";
import {
  canvasParaPng,
  compartilharImagem,
  copiarImagem,
  podeCompartilharArquivo,
} from "../../lib/avisoGrupoImagem";
import { desenharCertificado } from "../../lib/certificadoCreditoImagem";
import { copyToClipboard } from "../../lib/clipboard";
import { dataBr, type CertificadoDoCredito } from "../../lib/creditos";

interface CertificadoCreditoDialogProps {
  certificado: CertificadoDoCredito | null;
  open: boolean;
  onOpenChange: (open: boolean) => void;
  /** Aviso acima da imagem (ex.: o que o servidor disse ao gravar o ato que gerou o crédito). */
  aviso?: string | null;
}

/** A mensagem que acompanha a imagem no WhatsApp: tom de conversa da casa, sem dado além do certificado. */
function mensagem(c: CertificadoDoCredito): string {
  const primeiroNome = c.cliente.trim().split(/\s+/)[0] ?? "";
  return (
    `Oi, ${primeiroNome}! Seu crédito com a Manto está registrado: R$ ${formatBRL(c.saldo)}, ` +
    `certificado ${c.numero}. Ele vale para uma nova festa até ${dataBr(c.validade)}. ` +
    "Quando quiser marcar a data, é só chamar a gente por aqui."
  );
}

/**
 * O certificado do crédito em imagem (feature 400), para enviar à cliente. A imagem é desenhada no
 * navegador, com os dados que o servidor manda; o botão copia, compartilha ou baixa.
 */
export function CertificadoCreditoDialog({ certificado, open, onOpenChange, aviso }: CertificadoCreditoDialogProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const [imagem, setImagem] = useState<string | null>(null);
  const [falhou, setFalhou] = useState(false);
  const [status, setStatus] = useState("");
  const compartilhavel = useMemo(podeCompartilharArquivo, []);

  useEffect(() => {
    if (!open || !certificado) return;
    let cancelado = false;
    setImagem(null);
    setFalhou(false);
    setStatus("");
    const canvas = document.createElement("canvas");
    const usado = certificado.saldo < certificado.valor_original;
    desenharCertificado(canvas, {
      numero: certificado.numero,
      cliente: certificado.cliente,
      saldo: `R$ ${formatBRL(certificado.saldo)}`,
      valorOriginal: usado ? `R$ ${formatBRL(certificado.valor_original)}` : null,
      festaEm: certificado.festa_em ? dataBr(certificado.festa_em) : null,
      emitidoEm: dataBr(certificado.emitido_em),
      validade: dataBr(certificado.validade),
      saldoEm: usado ? dataBr(certificado.saldo_em) : null,
    })
      .then(() => {
        if (cancelado) return;
        canvasRef.current = canvas;
        setImagem(canvas.toDataURL("image/png"));
      })
      .catch(() => {
        if (!cancelado) setFalhou(true);
      });
    return () => {
      cancelado = true;
    };
  }, [open, certificado]);

  const arquivo = `certificado-${certificado?.numero ?? "credito"}.png`;

  // O PNG nasce do canvas já desenhado, dentro do clique: o Safari recusa a cópia fora do gesto.
  async function copiar() {
    if (!canvasRef.current) return;
    const resultado = await copiarImagem(canvasParaPng(canvasRef.current), arquivo);
    setStatus(
      resultado === "copiada"
        ? "Imagem copiada. Cole na conversa com a cliente."
        : "Não foi possível copiar a imagem. Ela foi baixada para você enviar pelo WhatsApp.",
    );
  }

  async function compartilhar() {
    if (!canvasRef.current) return;
    await compartilharImagem(canvasParaPng(canvasRef.current), arquivo);
  }

  async function copiarMensagem() {
    if (!certificado) return;
    setStatus((await copyToClipboard(mensagem(certificado))) ? "Mensagem copiada." : "Não foi possível copiar a mensagem.");
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-md">
        <DialogHeader>
          <DialogTitle>Certificado {certificado?.numero}</DialogTitle>
          <DialogDescription>Envie esta imagem para a cliente.</DialogDescription>
        </DialogHeader>
        {aviso && (
          <p className="rounded-md border border-gold/40 bg-gold-soft p-3 text-sm text-ink" role="note">
            {aviso}
          </p>
        )}
        <div className="flex justify-center">
          {imagem ? (
            <img
              src={imagem}
              alt={`Certificado de crédito ${certificado?.numero} de ${certificado?.cliente}`}
              className="max-h-[55vh] w-auto max-w-full rounded-md"
            />
          ) : falhou ? (
            <p className="p-4 text-sm text-red" role="alert">
              Não foi possível gerar a imagem. Feche e tente novamente.
            </p>
          ) : (
            <Skeleton className="aspect-[4/5] h-[55vh] max-w-full" />
          )}
        </div>
        <p aria-live="polite" className="min-h-[1.25rem] text-sm text-green">
          {status}
        </p>
        <DialogFooter className="flex-wrap gap-2">
          <Button variant="outline" size="sm" onClick={copiarMensagem} disabled={!certificado}>
            Copiar mensagem
          </Button>
          {compartilhavel && (
            <Button variant="outline" size="sm" onClick={compartilhar} disabled={!imagem}>
              Compartilhar
            </Button>
          )}
          <Button size="sm" onClick={copiar} disabled={!imagem}>
            Copiar imagem
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
