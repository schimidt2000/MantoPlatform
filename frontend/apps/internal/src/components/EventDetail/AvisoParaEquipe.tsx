import { useState } from "react";
import { AccordionRow } from "@manto/ui";
import { assetUrl } from "@manto/api-client";
import type { EventoDetalhe } from "../../lib/agenda";
import type { AvisoGravado } from "../../lib/avisoGrupo";
import { nomeComQuantidade } from "../../lib/avisoGrupoImagem";
import { FotoAmpliada } from "./FotoAmpliada";
import { Panel } from "./parts";

/** "18/12 às 15:02" a partir do ISO gravado em UTC pelo servidor. */
function quando(iso: string | null): string {
  if (!iso) return "";
  const data = new Date(iso.endsWith("Z") || iso.includes("+") ? iso : `${iso}Z`);
  if (Number.isNaN(data.getTime())) return "";
  const fmt = new Intl.DateTimeFormat("pt-BR", {
    timeZone: "America/Sao_Paulo",
    day: "2-digit",
    month: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  });
  return fmt.format(data).replace(", ", " às ");
}

function Assinatura({ aviso }: { aviso: AvisoGravado }) {
  const dia = quando(aviso.created_at);
  return (
    <span className="text-xs text-muted">
      {aviso.autor ? `Por ${aviso.autor}` : "Aviso"}
      {dia ? ` em ${dia}` : ""}
    </span>
  );
}

function Conteudo({ aviso, onAmpliar }: { aviso: AvisoGravado; onAmpliar: (url: string, nome: string) => void }) {
  return (
    <div className="space-y-3">
      <p className="text-base font-semibold text-ink">{aviso.titulo}</p>
      {aviso.observacao && (
        <p className="rounded-md border border-gold bg-gold-soft p-2 text-sm font-medium text-ink">{aviso.observacao}</p>
      )}
      {aviso.personagens.length > 0 && (
        <ul className="space-y-2">
          {aviso.personagens.map((p, i) => {
            const comFoto = aviso.blocos.figurino && p.fonte !== "nenhuma" && p.foto_url;
            return (
              <li key={`${p.nome}-${i}`} className="flex items-start gap-3">
                {comFoto && (
                  <button
                    type="button"
                    className="shrink-0"
                    aria-label={`Ver grande a foto de ${p.nome}`}
                    onClick={() => onAmpliar(assetUrl(p.foto_url) ?? (p.foto_url as string), p.ficha_nome ?? p.nome)}
                  >
                    <img
                      src={assetUrl(p.foto_url as string, { largura: 320 })}
                      alt=""
                      className="h-20 w-16 rounded bg-surface-2 object-contain"
                    />
                  </button>
                )}
                <div className="min-w-0 text-sm">
                  <p className="font-medium text-ink">{nomeComQuantidade(p)}</p>
                  {aviso.blocos.figurino && p.fonte === "ficha" && p.ficha_nome && (
                    <p className="text-xs text-muted">Figurino: {p.ficha_nome}</p>
                  )}
                  {p.observacao && <p className="mt-0.5 text-sm text-ink">{p.observacao}</p>}
                </div>
              </li>
            );
          })}
        </ul>
      )}
      {aviso.blocos.sobre && aviso.sobre && (
        <p className="whitespace-pre-wrap text-sm text-muted">{aviso.sobre}</p>
      )}
    </div>
  );
}

/**
 * Painel "Aviso para a equipe" (feature 392): o último aviso que foi aos grupos do WhatsApp, para
 * quem não estava no grupo ou chegou depois. Os anteriores ficam recolhidos.
 */
export function AvisoParaEquipe({ data, className }: { data: EventoDetalhe; className?: string }) {
  const [ampliada, setAmpliada] = useState<{ url: string; nome: string } | null>(null);
  const avisos = data.avisos_grupo ?? [];
  if (avisos.length === 0) return null;
  const [ultimo, ...anteriores] = avisos;
  const onAmpliar = (url: string, nome: string) => setAmpliada({ url, nome });
  return (
    <Panel title="Aviso para a equipe" actions={<Assinatura aviso={ultimo} />} className={`border-accent/40 ${className ?? ""}`}>
      <Conteudo aviso={ultimo} onAmpliar={onAmpliar} />
      {anteriores.length > 0 && (
        <div className="mt-4">
          <AccordionRow
            summary={
              <span className="text-sm text-muted">
                {anteriores.length === 1 ? "1 aviso anterior" : `${anteriores.length} avisos anteriores`}
              </span>
            }
          >
            <ul className="space-y-4">
              {anteriores.map((a) => (
                <li key={a.id} className="space-y-1 border-t border-line pt-3">
                  <Assinatura aviso={a} />
                  <Conteudo aviso={a} onAmpliar={onAmpliar} />
                </li>
              ))}
            </ul>
          </AccordionRow>
        </div>
      )}
      <FotoAmpliada foto={ampliada} onFechar={() => setAmpliada(null)} />
    </Panel>
  );
}
