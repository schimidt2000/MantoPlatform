import { useEffect, useState } from "react";
import { AlertTriangle, ExternalLink, Images, Trash2 } from "lucide-react";
import {
  Badge,
  type BadgeProps,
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
import { ApiRequestError } from "@manto/api-client";
import {
  useRemoverFotosNfc,
  useSalvarFotosNfc,
  type NfcFotosSituacao,
  type NfcTag,
} from "../../lib/nfc";
import { fieldError } from "./helpers";

/**
 * Fotos da festa de uma tag (feature 389): colar o link da pasta do Drive, ver se a página da
 * cliente vai mostrar as fotos, trocar e remover.
 *
 * As fotos nunca sobem para a plataforma — ficam no Drive da Manto, e a página da luminária lê a
 * pasta na hora. Por isso o texto do diálogo explica a regra do compartilhamento, e "Remover" deixa
 * claro que a pasta no Drive continua intacta.
 */

export interface FotosDialogProps {
  tag: NfcTag | null;
  onClose: () => void;
}

/** Selo e frase da situação da pasta — a mesma tabela que a coluna "Fotos" da lista usa. */
export const SITUACAO_FOTOS: Record<
  NfcFotosSituacao,
  { selo: string; tone: NonNullable<BadgeProps["tone"]>; explicacao: string }
> = {
  ok: {
    selo: "com fotos",
    tone: "blue",
    explicacao: "A cliente vê as fotos ao encostar o celular na luminária.",
  },
  vazia: {
    selo: "pasta vazia",
    tone: "gold",
    explicacao: "Nenhuma foto encontrada na pasta. Coloque as fotos direto nela, sem subpastas.",
  },
  inacessivel: {
    selo: "inacessível",
    tone: "red",
    explicacao:
      "As fotos desta luminária não estão mais acessíveis no Drive. A pasta foi apagada, movida ou deixou de estar compartilhada. Cole o link de novo ou troque a pasta.",
  },
  erro: {
    selo: "sem resposta",
    tone: "gold",
    explicacao: "O Google Drive não respondeu agora. A situação é conferida de novo em alguns minutos.",
  },
};

export function FotosDialog({ tag, onClose }: FotosDialogProps) {
  const salvar = useSalvarFotosNfc();
  const remover = useRemoverFotosNfc();
  const [link, setLink] = useState("");
  const [confirmandoRemocao, setConfirmandoRemocao] = useState(false);
  const [salvoAgora, setSalvoAgora] = useState<number | null>(null);

  const tagId = tag?.id ?? null;
  const fotos = tag?.fotos ?? null;

  // Abrir para outra tag começa limpo; o rascunho de uma tag não vaza para a próxima.
  useEffect(() => {
    setLink("");
    setSalvoAgora(null);
    salvar.reset();
    remover.reset();
    // `salvar`/`remover` mudam de identidade a cada render; o reset só importa na troca de tag.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [tagId]);

  const erroDoCampo = fieldError(salvar.error, "link");
  // 502 (Drive fora do ar) e queda de rede não apontam campo: aparecem acima do botão.
  const erroGeral =
    salvar.error && !erroDoCampo
      ? salvar.error instanceof ApiRequestError
        ? salvar.error.message
        : "Não foi possível conferir a pasta. Tente novamente."
      : null;

  function handleSalvar() {
    if (!tag || !link.trim()) return;
    salvar.mutate(
      { tagId: tag.id, link: link.trim() },
      {
        onSuccess: (resposta) => {
          setLink("");
          setSalvoAgora(resposta.tag.fotos?.total ?? null);
        },
      },
    );
  }

  function handleRemover() {
    if (!tag) return;
    remover.mutate(tag.id, {
      onSuccess: () => {
        setConfirmandoRemocao(false);
        setSalvoAgora(null);
        // A recusa de um link anterior não vale mais depois que a pasta saiu.
        salvar.reset();
      },
    });
  }

  const situacao = fotos ? SITUACAO_FOTOS[fotos.situacao] : null;

  return (
    <>
      <Dialog open={tag !== null} onOpenChange={(open) => !open && onClose()}>
        <DialogContent open={tag !== null} className="max-w-lg">
          <DialogHeader>
            <DialogTitle>Fotos da festa — tag nº {tag?.sequence}</DialogTitle>
            <DialogDescription>
              As fotos ficam numa pasta do Google Drive, compartilhada como "Qualquer pessoa com o
              link". A cliente vê e baixa as fotos na página da luminária, sem abrir o Drive.
            </DialogDescription>
          </DialogHeader>

          {fotos && situacao && (
            <div className="space-y-2 rounded-md border border-line p-3">
              <div className="flex items-center justify-between gap-2">
                <span className="flex items-center gap-2 text-sm font-semibold text-ink">
                  <Images className="h-4 w-4 text-muted" aria-hidden="true" />
                  {fotos.situacao === "ok" && fotos.total !== null
                    ? `${fotos.total} ${fotos.total === 1 ? "foto" : "fotos"} na página da cliente`
                    : "Pasta ligada"}
                </span>
                <Badge tone={situacao.tone}>{situacao.selo}</Badge>
              </div>
              <p
                className={
                  fotos.situacao === "inacessivel"
                    ? "flex items-start gap-1.5 text-sm text-red"
                    : "text-sm text-muted"
                }
              >
                {fotos.situacao === "inacessivel" && (
                  <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
                )}
                {situacao.explicacao}
              </p>
              <a
                href={fotos.link}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-1 text-sm font-semibold text-accent hover:underline"
              >
                Ver a pasta no Drive
                <ExternalLink className="h-3.5 w-3.5" aria-hidden="true" />
              </a>
            </div>
          )}

          {salvoAgora !== null && (
            <p className="rounded-md bg-green-soft px-3 py-2 text-sm text-green" role="status">
              Pasta conferida: {salvoAgora} {salvoAgora === 1 ? "foto encontrada" : "fotos encontradas"}.
            </p>
          )}

          <div className="space-y-1.5">
            <label htmlFor="fotos-link" className="text-sm font-semibold text-ink">
              {fotos ? "Trocar a pasta" : "Link da pasta do Google Drive"}
            </label>
            <Input
              id="fotos-link"
              value={link}
              onChange={(e) => setLink(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === "Enter") handleSalvar();
              }}
              placeholder="https://drive.google.com/drive/folders/…"
              aria-invalid={erroDoCampo ? true : undefined}
              aria-describedby="fotos-link-ajuda"
            />
            <p id="fotos-link-ajuda" className={erroDoCampo ? "text-sm text-red" : "text-xs text-muted"}>
              {erroDoCampo ??
                "No Drive: Compartilhar → Acesso geral → Qualquer pessoa com o link → Copiar link. Use fotos já tratadas e sem o nome completo da criança no nome da pasta."}
            </p>
          </div>

          {erroGeral && (
            <p className="text-sm text-red" role="alert">
              {erroGeral}
            </p>
          )}

          <DialogFooter className="gap-2 sm:justify-between">
            {fotos ? (
              <Button
                variant="ghost"
                className="text-red"
                onClick={() => setConfirmandoRemocao(true)}
                disabled={salvar.isPending}
              >
                <Trash2 className="h-4 w-4" aria-hidden="true" />
                Remover fotos da luminária
              </Button>
            ) : (
              <span />
            )}
            <Button onClick={handleSalvar} loading={salvar.isPending} disabled={!link.trim()}>
              {salvar.isPending ? "Conferindo a pasta…" : "Salvar link das fotos"}
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>

      <ConfirmDialog
        open={confirmandoRemocao}
        title={`Remover as fotos da tag nº ${tag?.sequence}`}
        description="A cliente deixa de ver as fotos na página da luminária. A pasta e as fotos continuam no Google Drive."
        confirmLabel="Remover fotos"
        destructive
        pending={remover.isPending}
        error={remover.error?.message ?? null}
        onConfirm={handleRemover}
        onOpenChange={(open) => {
          setConfirmandoRemocao(open);
          if (!open) remover.reset();
        }}
      />
    </>
  );
}
