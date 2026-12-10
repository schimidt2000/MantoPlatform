import { useState } from "react";
import { Badge, Button, ConfirmDialog } from "@manto/ui";
import type { EventoDetalhe } from "../../lib/agenda";
import { horaDeIsoLocal } from "../../lib/horaLocal";
import {
  mensagemDoErro,
  useDescartarHoraExtra,
  useDesfazerHoraExtra,
  type RegistroDaHoraExtra,
  type SituacaoDaHoraExtra,
} from "../../lib/horaExtra";
import { HoraExtraDialog, diaHora } from "./HoraExtraDialog";
import { DataRow, Panel, brl } from "./parts";

const TOM: Record<SituacaoDaHoraExtra, "gold" | "green" | "neutral"> = {
  aguardando: "gold",
  aplicada: "green",
  descartada: "neutral",
  desfeita: "neutral",
};

function quemQuando(nome: string | null, em: string | null): string {
  if (!nome && !em) return "";
  return `${nome ?? ""}${em ? `${nome ? ", " : ""}${diaHora(em)}` : ""}`;
}

function Registro({
  registro,
  podeAplicar,
  ocupado,
  onAbrir,
  onDescartar,
  onDesfazer,
}: {
  registro: RegistroDaHoraExtra;
  podeAplicar: boolean;
  ocupado: boolean;
  onAbrir: () => void;
  onDescartar: () => void;
  onDesfazer: () => void;
}) {
  const encerrada = registro.situacao === "descartada" || registro.situacao === "desfeita";
  return (
    <li className="py-3 first:pt-0 last:pb-0">
      <div className="flex flex-wrap items-center gap-2">
        <span className="text-sm font-medium text-ink">{registro.tempo_label} a mais</span>
        <Badge tone={TOM[registro.situacao]}>{registro.situacao_label}</Badge>
      </div>

      <ul className="mt-2 space-y-1">
        {registro.linhas.map((linha, i) => (
          <li key={`${linha.role_id ?? "sem"}-${i}`} className="flex items-baseline justify-between gap-3 text-sm">
            <span className="min-w-0 break-words text-ink">
              {linha.personagem}
              <span className="text-muted">
                {linha.pessoa ? ` · ${linha.pessoa}` : ""} · {linha.funcao}
              </span>
            </span>
            <span className="shrink-0 text-ink">{brl(linha.valor_a_mais)}</span>
          </li>
        ))}
      </ul>

      <div className="mt-2 border-t border-line pt-1">
        <DataRow label="Cachês a mais">{brl(registro.total_caches)}</DataRow>
        {registro.valor_cliente !== undefined && (
          <>
            <DataRow label="Funções vendidas">{brl(registro.total_funcoes)}</DataRow>
            {(registro.imposto ?? 0) > 0 && (
              <DataRow label="Imposto da nota">{brl(registro.imposto)}</DataRow>
            )}
            <DataRow label={`A cliente paga (× ${String(registro.markup ?? "").replace(".", ",")})`}>
              <strong>{brl(registro.valor_cliente)}</strong>
            </DataRow>
          </>
        )}
        {registro.mexeu_no_termino && registro.termino_antes && registro.termino_depois && (
          <DataRow label="Término">
            {horaDeIsoLocal(registro.termino_antes)} → {horaDeIsoLocal(registro.termino_depois)}
          </DataRow>
        )}
        {registro.confirmado_em && (
          <DataRow label="Elenco confirmado">
            {quemQuando(registro.confirmado_por, registro.confirmado_em)}
          </DataRow>
        )}
        {registro.aplicado_em && (
          <DataRow label="Aplicada">{quemQuando(registro.aplicado_por, registro.aplicado_em)}</DataRow>
        )}
        {encerrada && registro.encerrado_em && (
          <DataRow label={registro.situacao === "desfeita" ? "Desfeita" : "Descartada"}>
            {quemQuando(registro.encerrado_por, registro.encerrado_em)}
          </DataRow>
        )}
      </div>

      {podeAplicar && registro.situacao === "aguardando" && (
        <div className="mt-2 flex flex-wrap justify-end gap-2">
          <Button variant="ghost" size="sm" onClick={onDescartar} disabled={ocupado}>
            Descartar
          </Button>
          <Button size="sm" onClick={onAbrir} disabled={ocupado}>
            Abrir conta
          </Button>
        </div>
      )}
      {podeAplicar && registro.situacao === "aplicada" && (
        <div className="mt-2 flex justify-end">
          <Button variant="outline" size="sm" onClick={onDesfazer} disabled={ocupado}>
            Desfazer
          </Button>
        </div>
      )}
    </li>
  );
}

/**
 * As horas extras do evento na aba Comercial (feature 374): a conta que o Casting deixou pronta e
 * as já aplicadas, com a conta inteira de cada uma — quem ficou, quanto recebeu a mais e quanto a
 * cliente pagou.
 *
 * "Desfazer" devolve venda, acréscimo, cachês e término; o servidor recusa com o motivo quando já
 * não dá (cachê no banco, venda mexida depois), e a frase dele aparece aqui.
 */
export function HorasExtrasPanel({ data }: { data: EventoDetalhe }) {
  const resumo = data.hora_extra;
  const eventId = data.event.id;
  const descartar = useDescartarHoraExtra(eventId);
  const desfazer = useDesfazerHoraExtra(eventId);
  const [contaAberta, setContaAberta] = useState(false);
  const [aDescartar, setADescartar] = useState<RegistroDaHoraExtra | null>(null);
  const [aDesfazer, setADesfazer] = useState<RegistroDaHoraExtra | null>(null);
  const [aviso, setAviso] = useState<string | null>(null);

  if (!resumo || resumo.registros.length === 0) return null;
  const ocupado = descartar.isPending || desfazer.isPending;

  return (
    <Panel title="Hora extra no dia do evento">
      {aviso && (
        <p className="mb-2 text-sm text-ink" role="status" aria-live="polite">
          {aviso}
        </p>
      )}
      <ul className="divide-y divide-line">
        {resumo.registros.map((registro) => (
          <Registro
            key={registro.id}
            registro={registro}
            podeAplicar={resumo.pode_aplicar}
            ocupado={ocupado}
            onAbrir={() => setContaAberta(true)}
            onDescartar={() => {
              descartar.reset();
              setADescartar(registro);
            }}
            onDesfazer={() => {
              desfazer.reset();
              setADesfazer(registro);
            }}
          />
        ))}
      </ul>

      <HoraExtraDialog
        data={data}
        aberto={contaAberta}
        onClose={() => setContaAberta(false)}
        onAviso={setAviso}
      />

      <ConfirmDialog
        open={aDescartar !== null}
        title="Descartar a hora extra?"
        description="A conta que o Casting deixou pronta deixa de valer. Nada foi cobrado nem pago; o Casting é avisado."
        confirmLabel="Descartar"
        pending={descartar.isPending}
        error={
          descartar.isError
            ? mensagemDoErro(descartar.error, "Não foi possível descartar. Tente novamente.")
            : null
        }
        onConfirm={() => {
          if (!aDescartar) return;
          descartar.mutate(aDescartar.id, {
            onSuccess: () => {
              setADescartar(null);
              setAviso("Hora extra descartada.");
            },
          });
        }}
        onOpenChange={(aberto) => {
          if (!aberto && !descartar.isPending) setADescartar(null);
        }}
      />

      <ConfirmDialog
        open={aDesfazer !== null}
        title="Desfazer a hora extra?"
        description={
          aDesfazer
            ? `A venda volta ao valor de antes, o acréscimo "Hora extra" sai, os cachês voltam${
                aDesfazer.mexeu_no_termino && aDesfazer.termino_antes
                  ? ` e o término volta para ${horaDeIsoLocal(aDesfazer.termino_antes)}`
                  : ""
              }.`
            : ""
        }
        confirmLabel="Desfazer"
        pending={desfazer.isPending}
        error={
          desfazer.isError
            ? mensagemDoErro(desfazer.error, "Não foi possível desfazer. Tente novamente.")
            : null
        }
        onConfirm={() => {
          if (!aDesfazer) return;
          desfazer.mutate(aDesfazer.id, {
            onSuccess: (atualizado) => {
              setADesfazer(null);
              const avisos = atualizado.warnings ?? [];
              setAviso(["Hora extra desfeita.", ...avisos].join(" "));
            },
          });
        }}
        onOpenChange={(aberto) => {
          if (!aberto && !desfazer.isPending) setADesfazer(null);
        }}
      />
    </Panel>
  );
}
