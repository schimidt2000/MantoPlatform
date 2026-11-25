import { MapPin } from "lucide-react";
import { Button } from "@manto/ui";

interface Props {
  salvando: boolean;
  erro: string | null;
  onCiente: () => void;
}

/**
 * Aviso de coleta da localização, mostrado uma vez antes da primeira batida (FR-010): o que é
 * coletado, quando e para quê. A ciência da pessoa fica registrada.
 */
export function AvisoDeLocalizacao({ salvando, erro, onCiente }: Props) {
  return (
    <div className="space-y-3 rounded-lg border border-line bg-surface-2 p-4">
      <div className="flex items-start gap-3">
        <MapPin className="mt-0.5 h-5 w-5 shrink-0 text-accent" aria-hidden />
        <div className="space-y-2 text-sm text-ink">
          <p className="font-semibold">O ponto usa a localização do seu celular</p>
          <p>
            A localização é lida só no instante em que você bate o ponto, para conferir que você está
            no local de trabalho ou no local do evento. O sistema não acompanha você ao longo do dia.
          </p>
          <p>
            Ficam guardadas a hora, a posição lida e a distância até o local. Só você e o RH veem
            esses dados.
          </p>
        </div>
      </div>
      {erro && <p className="text-sm text-red" role="alert">{erro}</p>}
      <Button size="lg" className="w-full sm:w-auto" loading={salvando} onClick={onCiente}>
        Entendi
      </Button>
    </div>
  );
}
