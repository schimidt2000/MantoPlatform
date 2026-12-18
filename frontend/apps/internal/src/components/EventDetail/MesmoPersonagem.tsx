import { useState } from "react";
import { Button } from "@manto/ui";
import { useMesmoPersonagem } from "../../lib/casting";

export interface MesmoPersonagemProps {
  eventId: number;
  /** A vaga marcada como sobrando que vai assumir o nome. */
  roleId: number;
  /** Quem está na vaga — a confirmação diz quem muda de personagem. */
  artista?: string | null;
  /** Nomes do título sem artista que a vaga pode assumir (servidor, feature 390). */
  nomes: string[];
}

/**
 * Feature 390 — "É o mesmo personagem": o título trocou o nome (PATO DONALD → PATO DONALD NATAL) e a
 * vaga ocupada assume o nome novo, com a mesma pessoa, cachê e convite. Sem isso o Casting tirava o
 * artista da escala e o escalava de novo. Dois toques: escolher o nome e confirmar.
 */
export function MesmoPersonagem({ eventId, roleId, artista, nomes }: MesmoPersonagemProps) {
  const [aberto, setAberto] = useState(false);
  const [escolhido, setEscolhido] = useState<string | null>(nomes.length === 1 ? nomes[0] : null);
  const trocar = useMesmoPersonagem(eventId);

  if (!nomes.length) return null;

  if (!aberto) {
    return (
      <Button size="sm" variant="outline" onClick={() => setAberto(true)}>
        É o mesmo personagem
      </Button>
    );
  }

  return (
    <div className="w-full space-y-2 rounded-md border border-line bg-surface p-2.5">
      {nomes.length > 1 && (
        <div className="flex flex-wrap gap-1.5" role="radiogroup" aria-label="Personagem novo">
          {nomes.map((nome) => (
            <Button
              key={nome}
              size="sm"
              variant={escolhido === nome ? "default" : "outline"}
              role="radio"
              aria-checked={escolhido === nome}
              onClick={() => setEscolhido(nome)}
            >
              {nome}
            </Button>
          ))}
        </div>
      )}
      {escolhido ? (
        <p className="text-ink">
          {artista ? <strong>{artista}</strong> : "A vaga"} passa a ser <strong>{escolhido}</strong>.
          Pessoa, cachê e convite continuam.
        </p>
      ) : (
        <p className="text-muted">Qual personagem do título é esta vaga?</p>
      )}
      {trocar.isError && <p className="text-xs text-red">{trocar.error.message}</p>}
      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          disabled={!escolhido}
          loading={trocar.isPending}
          onClick={() => escolhido && trocar.mutate({ roleId, nome: escolhido })}
        >
          Confirmar
        </Button>
        <Button
          size="sm"
          variant="ghost"
          disabled={trocar.isPending}
          onClick={() => {
            setAberto(false);
            trocar.reset();
          }}
        >
          Voltar
        </Button>
      </div>
    </div>
  );
}
