import { useMemo, useState } from "react";
import { Link } from "react-router-dom";
import { formatShortDate } from "@manto/ui";
import type { EventoResumo } from "../lib/agenda";
import {
  COR_DA_FOLGA,
  faixasDaSemana,
  rotuloDaFolga,
  type FaixaNaSemana,
  type Folga,
} from "../lib/folgas";
import { eventCategory } from "../lib/eventCategory";
import { SeloSituacao, textoDoPedido } from "./SeloSituacao";

export interface CalendarGridProps {
  ym: string;
  events: EventoResumo[];
  /** Clique no número do dia ou em área vazia da célula (fora dos eventos) — abre a visão Dia. */
  onDayClick?: (dateKey: string) => void;
  /**
   * Quem está fora (feature 396, só Superadmin). Sem a prop a grade desenha como antes; com ela, cada
   * semana ganha faixas que atravessam os dias, como um evento de vários dias do Google Agenda.
   */
  folgas?: Folga[];
}

const WEEKDAY_LABELS = ["Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"];
const MAX_VISIBLE_PER_DAY = 3;
/** Altura de uma faixa de folga e o respiro até a próxima (px). */
const FAIXA_PX = 18;
const PISTA_PX = FAIXA_PX + 2;
/** Onde a primeira faixa começa: `p-1.5` (6) + número do dia `h-6` (24) + `gap-1` (4). */
const FAIXAS_TOPO_PX = 34;

interface CalendarCell {
  date: Date;
  key: string;
  inCurrentMonth: boolean;
  isToday: boolean;
  events: EventoResumo[];
}

function toDayKey(date: Date): string {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
}

function buildWeeks(ym: string, events: EventoResumo[]): CalendarCell[][] {
  const [year, month] = ym.split("-").map(Number);
  const firstOfMonth = new Date(year, month - 1, 1);
  const lastOfMonth = new Date(year, month, 0);
  const gridStart = new Date(firstOfMonth);
  gridStart.setDate(gridStart.getDate() - gridStart.getDay());
  const gridEnd = new Date(lastOfMonth);
  gridEnd.setDate(gridEnd.getDate() + (6 - gridEnd.getDay()));

  const eventsByDay = new Map<string, EventoResumo[]>();
  for (const ev of events) {
    if (!ev.start_at) continue;
    const key = ev.start_at.slice(0, 10);
    const list = eventsByDay.get(key) ?? [];
    list.push(ev);
    eventsByDay.set(key, list);
  }

  const todayKey = toDayKey(new Date());
  const cells: CalendarCell[] = [];
  const cursor = new Date(gridStart);
  while (cursor <= gridEnd) {
    const key = toDayKey(cursor);
    cells.push({
      date: new Date(cursor),
      key,
      inCurrentMonth: cursor.getMonth() === month - 1,
      isToday: key === todayKey,
      events: eventsByDay.get(key) ?? [],
    });
    cursor.setDate(cursor.getDate() + 1);
  }

  const weeks: CalendarCell[][] = [];
  for (let i = 0; i < cells.length; i += 7) {
    weeks.push(cells.slice(i, i + 7));
  }
  return weeks;
}

function eventTime(ev: EventoResumo): string {
  if (!ev.start_at) return "";
  const dt = new Date(ev.start_at);
  if (dt.getHours() === 0 && dt.getMinutes() === 0) return "";
  return dt.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" });
}

/** Tooltip do chip: o selo inteiro não cabe nos ~80 px, então o texto da marca vai aqui (303). */
function chipTitle(ev: EventoResumo): string {
  if (ev.situacao === "exclusao_solicitada") return `${ev.title} — ${textoDoPedido(ev.situacao_desde)}`;
  if (ev.situacao !== "sumiu_do_google") return ev.title;
  const quando = ev.situacao_desde ? `, percebido em ${formatShortDate(ev.situacao_desde)}` : "";
  return `${ev.title} — Sumiu do Google Agenda${quando}`;
}

function DayCell({
  cell,
  onDayClick,
  pistas = 0,
}: {
  cell: CalendarCell;
  onDayClick?: (dateKey: string) => void;
  /** Pistas de faixas de folga desta semana: a célula reserva a altura antes dos eventos. */
  pistas?: number;
}) {
  const [expanded, setExpanded] = useState(false);
  const visible = expanded ? cell.events : cell.events.slice(0, MAX_VISIBLE_PER_DAY);
  const hidden = cell.events.length - visible.length;

  return (
    <div
      role={onDayClick ? "button" : undefined}
      tabIndex={onDayClick ? 0 : undefined}
      onClick={() => onDayClick?.(cell.key)}
      onKeyDown={(e) => {
        if (onDayClick && (e.key === "Enter" || e.key === " ")) {
          e.preventDefault();
          onDayClick(cell.key);
        }
      }}
      className={`flex min-h-[92px] flex-col gap-1 border-b border-r border-line-strong p-1.5 sm:min-h-[110px] ${
        cell.inCurrentMonth ? "bg-panel" : "bg-surface-2"
      } ${onDayClick ? "cursor-pointer hover:bg-surface-2" : ""}`}
    >
      {/* Pastilha do dia de hoje: `on-color` e não `text-white` — o acento clareia no tema
          escuro (#a78bfa) e o branco por cima cairia para 2.72:1, apagando o número do dia. */}
      <span
        className={`inline-flex h-6 w-6 items-center justify-center rounded-full text-xs font-medium ${
          cell.isToday
            ? "bg-accent text-on-color"
            : cell.inCurrentMonth
              ? "text-ink"
              : "text-muted"
        }`}
      >
        {cell.date.getDate()}
      </span>
      {pistas > 0 && <div aria-hidden style={{ height: pistas * PISTA_PX - 4 }} />}
      <div className="flex flex-col gap-1">
        {visible.map((ev) => {
          const cat = eventCategory(ev.event_type);
          return (
            <Link
              key={ev.id}
              to={`/events/${ev.id}`}
              title={chipTitle(ev)}
              onClick={(e) => e.stopPropagation()}
              className={`truncate rounded px-1.5 py-0.5 text-xs font-medium ${cat.bg} ${cat.fg} ${cat.border} hover:opacity-80`}
            >
              <SeloSituacao situacao={ev.situacao} desde={ev.situacao_desde} compacto />
              {eventTime(ev) && <span className="tabular-nums">{eventTime(ev)} </span>}
              {ev.title}
            </Link>
          );
        })}
        {hidden > 0 && (
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              setExpanded(true);
            }}
            className="truncate rounded px-1.5 py-0.5 text-left text-xs font-medium text-muted hover:underline"
          >
            +{hidden}
          </button>
        )}
      </div>
    </div>
  );
}

function periodoPorExtenso(folga: Folga): string {
  const curta = (d: string) => `${d.slice(8, 10)}/${d.slice(5, 7)}`;
  return folga.inicio === folga.fim ? curta(folga.inicio) : `${curta(folga.inicio)} a ${curta(folga.fim)}`;
}

/** Uma faixa de folga: a de pessoa abre a ficha dela no RH; a de dia sem expediente não leva a lugar. */
function FaixaDeFolga({ faixa }: { faixa: FaixaNaSemana }) {
  const { folga } = faixa;
  const rotulo = rotuloDaFolga(folga);
  // Ponta reta onde o período continua na semana vizinha, como no Google Agenda.
  const cantos = `${faixa.continuaAntes ? "rounded-l-none" : "ml-0.5 rounded-l"} ${
    faixa.continuaDepois ? "rounded-r-none" : "mr-0.5 rounded-r"
  }`;
  const classe = `pointer-events-auto flex min-w-0 items-center truncate px-1.5 text-[11px] font-medium leading-none ${COR_DA_FOLGA[folga.tipo]} ${cantos}`;
  const estilo = {
    gridColumn: `${faixa.coluna + 1} / span ${faixa.colunas}`,
    gridRow: faixa.pista + 1,
    height: FAIXA_PX,
  };
  const titulo = `${rotulo} — ${periodoPorExtenso(folga)}`;
  if (!folga.pessoa) {
    return (
      <span className={classe} style={estilo} title={titulo}>
        {rotulo}
      </span>
    );
  }
  return (
    <Link
      to={`/rh/pessoas/${folga.pessoa.id}`}
      onClick={(e) => e.stopPropagation()}
      className={`${classe} hover:opacity-80`}
      style={estilo}
      title={titulo}
    >
      {rotulo}
    </Link>
  );
}

/** Grade mensal de calendário — feature 174 (substitui a listagem agrupada por dia). */
export function CalendarGrid({ ym, events, onDayClick, folgas }: CalendarGridProps) {
  const weeks = useMemo(() => buildWeeks(ym, events), [ym, events]);
  const faixasPorSemana = useMemo(
    () =>
      weeks.map((week) =>
        folgas && folgas.length > 0
          ? faixasDaSemana(folgas, week.map((c) => c.key))
          : { faixas: [], pistas: 0 },
      ),
    [weeks, folgas],
  );

  return (
    <div className="overflow-x-auto">
      {/* `line-strong` e não `line`: a grade é a ÚNICA estrutura do mês, então precisa dos
          3:1 da WCAG 1.4.11 — com o cinza decorativo (1.27:1) o calendário lia como uma
          mancha branca com textinhos soltos. */}
      <div className="min-w-[560px] overflow-hidden rounded-lg border-l border-t border-line-strong">
        <div className="grid grid-cols-7">
          {WEEKDAY_LABELS.map((label) => (
            <div
              key={label}
              className="border-b border-r border-line-strong bg-surface-2 px-1.5 py-1 text-center text-xs font-medium text-muted"
            >
              {label}
            </div>
          ))}
        </div>
        {weeks.map((week, i) => {
          const { faixas, pistas } = faixasPorSemana[i];
          return (
            <div key={week[0].key} className="relative grid grid-cols-7">
              {week.map((cell) => (
                <DayCell key={cell.key} cell={cell} onDayClick={onDayClick} pistas={pistas} />
              ))}
              {faixas.length > 0 && (
                // Camada por cima das células: só as faixas recebem clique; o resto passa para o dia.
                <div
                  className="pointer-events-none absolute inset-x-0 grid grid-cols-7"
                  style={{ top: FAIXAS_TOPO_PX, gridAutoRows: `${FAIXA_PX}px`, rowGap: PISTA_PX - FAIXA_PX }}
                  aria-label="Quem está fora nesta semana"
                >
                  {faixas.map((faixa) => (
                    <FaixaDeFolga
                      key={`${faixa.folga.tipo}-${faixa.folga.pessoa?.id ?? "equipe"}-${faixa.folga.inicio}`}
                      faixa={faixa}
                    />
                  ))}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
