import type {
  SituacaoDaAusencia,
  SituacaoDoDia,
  SituacaoDoPedido,
  TipoDeAusencia,
  TipoDeBatida,
} from "../../lib/ponto";

/**
 * Textos e formatos do ponto (feature 363), num lugar só para a pessoa e o RH lerem o mesmo.
 *
 * Datas e horas chegam como texto de São Paulo. Aqui tudo é recorte de texto ou data montada por
 * partes (`new Date(ano, mes, dia)`): nunca `new Date(iso)`, que leria como UTC.
 */

export const ROTULO_DA_BATIDA: Record<TipoDeBatida, string> = {
  entrada: "Entrada",
  almoco_saida: "Saída para o almoço",
  almoco_volta: "Volta do almoço",
  saida: "Saída",
};

export const VERBO_DA_BATIDA: Record<TipoDeBatida, string> = {
  entrada: "Bater entrada",
  almoco_saida: "Sair para o almoço",
  almoco_volta: "Voltar do almoço",
  saida: "Bater saída",
};

export const TIPOS_DE_BATIDA: TipoDeBatida[] = ["entrada", "almoco_saida", "almoco_volta", "saida"];

export const ROTULO_DO_DIA: Record<SituacaoDoDia, string> = {
  fechado: "Fechado",
  incompleto: "Incompleto",
  falta: "Falta",
  ferias: "Férias",
  ausencia: "Ausência aceita",
  sem_expediente: "Sem expediente",
  folga: "Folga",
  em_evento: "Em evento",
  hoje: "Hoje",
  futuro: "A vir",
};

export const COR_DO_DIA: Record<SituacaoDoDia, "neutral" | "green" | "red" | "gold" | "blue" | "accent"> = {
  fechado: "green",
  incompleto: "gold",
  falta: "red",
  ferias: "blue",
  ausencia: "blue",
  sem_expediente: "neutral",
  folga: "neutral",
  em_evento: "accent",
  hoje: "accent",
  futuro: "neutral",
};

export const ROTULO_DA_AUSENCIA: Record<TipoDeAusencia, string> = {
  atestado: "Atestado médico",
  combinada: "Falta combinada",
  outro: "Outro motivo",
  falta: "Falta registrada pelo RH",
};

export const ROTULO_DA_SITUACAO_DA_AUSENCIA: Record<SituacaoDaAusencia, string> = {
  a_decidir: "Aguardando o RH",
  aceita: "Aceita",
  recusada: "Recusada",
  cancelada: "Cancelada",
};

export const ROTULO_DO_PEDIDO: Record<SituacaoDoPedido, string> = {
  a_decidir: "Aguardando o RH",
  aceito: "Aceito",
  recusado: "Recusado",
  cancelado: "Cancelado",
};

export const COR_DA_DECISAO: Record<string, "neutral" | "green" | "red" | "gold"> = {
  a_decidir: "gold",
  aceita: "green",
  aceito: "green",
  recusada: "red",
  recusado: "red",
  cancelada: "neutral",
  cancelado: "neutral",
};

export const ROTULO_DA_PENDENCIA_DO_DIA: Record<string, string> = {
  falta_entrada: "Falta a entrada",
  falta_saida: "Falta a saída",
  falta_almoco_volta: "Falta a volta do almoço",
  dia_sem_batida: "Dia sem batida",
};

export const ROTULO_DA_RECUSA: Record<string, string> = {
  fora_do_local: "fora do local",
  sem_localizacao: "sem localização",
  imprecisa: "localização imprecisa",
  evento_sem_local: "endereço do evento não localizado",
  fora_do_horario_do_evento: "fora do horário do evento",
};

const DIAS_DA_SEMANA = ["dom", "seg", "ter", "qua", "qui", "sex", "sáb"];
const MESES = [
  "janeiro", "fevereiro", "março", "abril", "maio", "junho",
  "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
];

function partes(ymd: string): [number, number, number] {
  const [ano, mes, dia] = ymd.split("-").map(Number);
  return [ano, mes, dia];
}

/** "2026-11-25" → "25/11". */
export function diaMes(ymd: string | null | undefined): string {
  if (!ymd) return "";
  const [, mes, dia] = ymd.split("-");
  return `${dia}/${mes}`;
}

/** "2026-11-25" → "25/11/2026". */
export function diaMesAno(ymd: string | null | undefined): string {
  if (!ymd) return "";
  const [ano, mes, dia] = ymd.split("-");
  return `${dia}/${mes}/${ano}`;
}

/** Só a primeira letra maiúscula. A classe `capitalize` do CSS subiria também o "de" do mês. */
function inicialMaiuscula(texto: string): string {
  return texto.charAt(0).toUpperCase() + texto.slice(1);
}

/** "2026-11-25" → "Qua, 25/11". */
export function diaDaSemana(ymd: string): string {
  const [ano, mes, dia] = partes(ymd);
  return inicialMaiuscula(`${DIAS_DA_SEMANA[new Date(ano, mes - 1, dia).getDay()]}, ${diaMes(ymd)}`);
}

/** "2026-11" → "Novembro de 2026". */
export function mesPorExtenso(ref: string): string {
  const [ano, mes] = ref.split("-").map(Number);
  return inicialMaiuscula(`${MESES[mes - 1]} de ${ano}`);
}

/** Soma `passo` meses a uma referência "AAAA-MM". */
export function mesVizinho(ref: string, passo: number): string {
  const [ano, mes] = ref.split("-").map(Number);
  const alvo = new Date(ano, mes - 1 + passo, 1);
  return `${alvo.getFullYear()}-${String(alvo.getMonth() + 1).padStart(2, "0")}`;
}

/** "2026-11-25T10:01" → "25/11 às 10:01". */
export function quando(iso: string | null | undefined): string {
  if (!iso) return "";
  const [data, hora = ""] = iso.split("T");
  return hora ? `${diaMes(data)} às ${hora.slice(0, 5)}` : diaMes(data);
}

/** 365 → "6h05"; 60 → "1h"; 45 → "45 min"; 0 → "0h". */
export function horas(minutos: number): string {
  const total = Math.abs(Math.round(minutos));
  const h = Math.floor(total / 60);
  const m = total % 60;
  if (h === 0 && m > 0) return `${m} min`;
  return m === 0 ? `${h}h` : `${h}h${String(m).padStart(2, "0")}`;
}

/** Saldo com sinal: −20 → "−20 min"; 75 → "+1h15"; 0 → "0h". */
export function saldo(minutos: number): string {
  if (minutos === 0) return "0h";
  return `${minutos > 0 ? "+" : "−"}${horas(minutos)}`;
}

/** 412 → "412 m"; 2034 → "2,0 km". */
export function metros(valor: number | null | undefined): string {
  if (valor === null || valor === undefined) return "";
  return valor < 1000 ? `${valor} m` : `${(valor / 1000).toFixed(1).replace(".", ",")} km`;
}

/** "3 dias" / "1 dia", sem o sinal. */
export function dias(quantidade: number): string {
  const n = Math.abs(quantidade);
  return `${n} ${n === 1 ? "dia" : "dias"}`;
}

/** Período de uma ausência ou de férias: "25/11" ou "25/11 a 29/11". */
export function periodo(inicio: string | null, fim: string | null): string {
  if (!inicio) return "";
  return !fim || fim === inicio ? diaMes(inicio) : `${diaMes(inicio)} a ${diaMes(fim)}`;
}
