import { Dialog, DialogContent, DialogHeader, DialogTitle } from "@manto/ui";

/**
 * Foto em tamanho grande (feature 392): a ficha de figurino ou a foto do catálogo, para conferir
 * QUAL figurino vai ("Kylo ou Darth?") antes de mandar ao grupo. O `VisualizadorDeArquivo` decide
 * o tipo pela extensão, e as fotos do catálogo (`/catalogo/midia/<hash>`) não têm extensão.
 */
export function FotoAmpliada({ foto, onFechar }: { foto: { url: string; nome: string } | null; onFechar: () => void }) {
  const aberta = foto !== null;
  return (
    <Dialog open={aberta} onOpenChange={(v) => !v && onFechar()}>
      <DialogContent open={aberta} className="max-w-4xl">
        <DialogHeader>
          <DialogTitle>{foto?.nome ?? ""}</DialogTitle>
        </DialogHeader>
        {foto && (
          <img src={foto.url} alt={foto.nome} className="mx-auto max-h-[80vh] w-auto max-w-full rounded-md object-contain" />
        )}
      </DialogContent>
    </Dialog>
  );
}
