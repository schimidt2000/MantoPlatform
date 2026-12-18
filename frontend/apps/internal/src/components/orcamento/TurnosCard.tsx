import { Button, Card, CardContent, CardHeader, CardTitle, Input } from "@manto/ui";
import type { TurnoInput, TurnosResumo } from "../../lib/orcamento";

/** Os dois turnos com que o modo nasce: a comercial troca os horários. */
export const TURNOS_INICIAIS: TurnoInput[] = [
  { inicio: "", fim: "" },
  { inicio: "", fim: "" },
];

/** "1º turno · 16:15 às 17:15" — o rótulo do turno na escolha de cada personagem. */
export function rotuloDoTurno(t: TurnoInput, i: number): string {
  const horario = t.inicio && t.fim ? ` · ${t.inicio} às ${t.fim}` : "";
  return `${i + 1}º turno${horario}`;
}

/**
 * Horários separados (feature 391): o cliente contrata personagens em horários diferentes (Grinch das 17h às 18h,
 * Papai Noel das 18h às 19h) e o coordenador fica o período inteiro. Cada personagem é cobrado pelas horas do turno
 * dele; o coordenador, do primeiro início ao último fim. Hora quebrada conta a cheia de cima. A conta é do
 * servidor: o card só mostra as horas que ele devolveu (`resumo`).
 */
export function TurnosCard({
  turnos,
  onChange,
  resumo,
}: {
  /** `null` = modo desligado (a duração de sempre). */
  turnos: TurnoInput[] | null;
  /** `removido`: o índice do turno tirado — quem chama reposiciona o turno dos personagens. */
  onChange: (turnos: TurnoInput[] | null, removido?: number) => void;
  /** O resumo do último cálculo do servidor (horas cobradas de cada turno e do período). */
  resumo?: TurnosResumo;
}) {
  const ligado = turnos !== null;
  const trocar = (i: number, campo: keyof TurnoInput, valor: string) =>
    onChange((turnos ?? []).map((t, idx) => (idx === i ? { ...t, [campo]: valor } : t)));
  return (
    <Card>
      <CardHeader>
        <CardTitle>Horários separados</CardTitle>
      </CardHeader>
      <CardContent className="space-y-3">
        <label className="flex min-h-[44px] items-center gap-2 text-sm text-ink">
          <input
            type="checkbox"
            checked={ligado}
            onChange={(e) => onChange(e.target.checked ? TURNOS_INICIAIS : null)}
          />
          Os personagens entram em horários diferentes
        </label>
        {ligado && (
          <>
            <p className="text-xs text-muted">
              Cada personagem é cobrado pelas horas do turno dele. O coordenador fica do primeiro início ao último
              fim. Hora quebrada conta a hora cheia de cima (1h30 = 2h). O orçamento sai com um valor só.
            </p>
            <ul className="space-y-2">
              {turnos.map((t, i) => {
                const horas = resumo?.turnos[i]?.horas;
                return (
                  <li key={i} className="flex flex-wrap items-end gap-2">
                    <span className="w-16 pb-2.5 text-sm font-medium text-ink">{i + 1}º turno</span>
                    <div>
                      <label className="mb-1 block text-xs text-muted" htmlFor={`turno-${i}-inicio`}>
                        Início
                      </label>
                      <Input
                        id={`turno-${i}-inicio`}
                        type="time"
                        className="w-[120px]"
                        value={t.inicio}
                        onChange={(e) => trocar(i, "inicio", e.target.value)}
                      />
                    </div>
                    <div>
                      <label className="mb-1 block text-xs text-muted" htmlFor={`turno-${i}-fim`}>
                        Fim
                      </label>
                      <Input
                        id={`turno-${i}-fim`}
                        type="time"
                        className="w-[120px]"
                        value={t.fim}
                        onChange={(e) => trocar(i, "fim", e.target.value)}
                      />
                    </div>
                    {horas != null && <span className="pb-2.5 text-xs text-muted">cobra {horas}h</span>}
                    {turnos.length > 2 && (
                      <Button
                        size="sm"
                        variant="ghost"
                        onClick={() => onChange(turnos.filter((_, idx) => idx !== i), i)}
                      >
                        Remover
                      </Button>
                    )}
                  </li>
                );
              })}
            </ul>
            <Button size="sm" variant="ghost" onClick={() => onChange([...turnos, { inicio: "", fim: "" }])}>
              + Turno
            </Button>
            {resumo && (
              <p className="rounded-md bg-surface-2 px-3 py-2 text-sm text-ink">
                Coordenador: {resumo.rotulo} · cobra {resumo.horas}h
              </p>
            )}
          </>
        )}
      </CardContent>
    </Card>
  );
}
