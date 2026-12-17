import { useState } from "react";
import { ChevronRight, Copy, Flag, Mail, MessageCircle } from "lucide-react";
import { Button, FolhaDeBaixo, cn, copiarTexto } from "@manto/ui";
import { EMAIL_DE_CONTATO, MAILTO_CONTATO, MAILTO_DENUNCIA } from "./contato";

export interface FaleComAMantoProps {
  className?: string;
}

/**
 * "Fale com a Manto" (feature 386, FR-050 e FR-056): uma linha de lista que abre a folha com o
 * e-mail da Manto e a denúncia. Fica no "Minha conta" do Portal e do Sistema, no navegador e no
 * aplicativo. Sem aplicativo de e-mail o `mailto:` não faz nada; copiar o endereço sempre funciona.
 */
export function FaleComAManto({ className }: FaleComAMantoProps) {
  const [aberta, setAberta] = useState(false);
  const [recado, setRecado] = useState<string | null>(null);

  const abrir = () => {
    setRecado(null);
    setAberta(true);
  };

  const copiar = () => {
    void copiarTexto(EMAIL_DE_CONTATO).then((copiou) =>
      setRecado(copiou ? "E-mail copiado." : `Não foi possível copiar. O e-mail é ${EMAIL_DE_CONTATO}.`),
    );
  };

  return (
    <>
      <button
        type="button"
        onClick={abrir}
        className={cn(
          "flex min-h-[56px] w-full items-center gap-3 px-4 py-3 text-left hover:bg-surface-2",
          className,
        )}
      >
        <MessageCircle className="h-5 w-5 shrink-0 text-accent" aria-hidden="true" />
        <span className="min-w-0 flex-1">
          <span className="block text-sm font-medium text-ink">Fale com a Manto</span>
          <span className="block text-sm text-muted">Dúvida, problema ou denúncia</span>
        </span>
        <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
      </button>

      <FolhaDeBaixo
        aberta={aberta}
        onFechar={() => setAberta(false)}
        titulo="Fale com a Manto"
        className="bg-panel text-ink"
        alcaClassName="bg-line-strong"
      >
        <div className="space-y-4 px-6 pb-6 pt-2">
          <div className="space-y-1 text-center">
            <h2 className="text-lg font-semibold">Fale com a Manto</h2>
            <p className="break-words text-sm text-muted">{EMAIL_DE_CONTATO}</p>
          </div>
          <div className="flex flex-col gap-2">
            <Button size="lg" asChild>
              <a href={MAILTO_CONTATO}>
                <Mail className="h-4 w-4" aria-hidden="true" />
                Enviar e-mail
              </a>
            </Button>
            <Button size="lg" variant="outline" asChild>
              <a href={MAILTO_DENUNCIA} className="whitespace-normal text-center">
                <Flag className="h-4 w-4 shrink-0" aria-hidden="true" />
                Denunciar um conteúdo ou uma pessoa
              </a>
            </Button>
            <Button size="lg" variant="ghost" onClick={copiar}>
              <Copy className="h-4 w-4" aria-hidden="true" />
              Copiar e-mail
            </Button>
          </div>
          {recado && (
            <p className="text-center text-sm text-muted" role="status">
              {recado}
            </p>
          )}
        </div>
      </FolhaDeBaixo>
    </>
  );
}
