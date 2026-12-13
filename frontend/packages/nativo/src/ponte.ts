/**
 * A ponte com o aparelho: o pouco que o resto do pacote precisa dele, atrás de uma interface.
 *
 * Existem duas pontes: a de verdade (`ponte-real.ts`, plugins do Capacitor carregados sob demanda,
 * para o navegador comum não baixar nada disso) e o dublê (`duble.ts`, só em desenvolvimento).
 */
import { dubleLigado, noApp, temPlugin } from "./ambiente";

/** Guarda pequena do aparelho (SharedPreferences no Android, UserDefaults no iPhone). */
export interface Preferencias {
  ler(chave: string): Promise<string | null>;
  gravar(chave: string, valor: string): Promise<void>;
  apagar(chave: string): Promise<void>;
}

/**
 * Por que o cofre não entregou a chave:
 * - `cancelado`: a pessoa cancelou ou o rosto/a digital não conferiu; pode tentar outra vez;
 * - `bloqueado`: tentativas demais, o aparelho travou a biometria por um tempo;
 * - `sem_chave`: não há chave guardada (foi apagada, ou a biometria do aparelho foi refeita);
 * - `indisponivel`: o aparelho não tem mais rosto nem digital cadastrados.
 */
export type MotivoDoCofre = "cancelado" | "bloqueado" | "sem_chave" | "indisponivel";

export class ErroDoCofre extends Error {
  readonly motivo: MotivoDoCofre;

  constructor(motivo: MotivoDoCofre) {
    super(`cofre: ${motivo}`);
    this.name = "ErroDoCofre";
    this.motivo = motivo;
  }
}

/** Cofre do aparelho, preso ao rosto ou à digital: só entrega a chave depois da conferência. */
export interface Cofre {
  /** O aparelho tem biometria forte cadastrada? Sem ela não há entrada direta. */
  disponivel(): Promise<boolean>;
  /** Guarda a chave. No Android pede o rosto ou a digital; levanta `ErroDoCofre`. */
  guardar(chave: string): Promise<void>;
  /** Pede o rosto ou a digital e devolve a chave; levanta `ErroDoCofre`. */
  ler(): Promise<string>;
  /** Apaga a chave. Não pede biometria e não falha se não havia chave. */
  apagar(): Promise<void>;
}

export interface Ponte {
  preferencias: Preferencias;
  cofre: Cofre;
}

/** A ponte com o aparelho, ou `null` no navegador (e na casca sem os plugins básicos). */
export async function ponte(): Promise<Ponte | null> {
  if (import.meta.env.DEV && dubleLigado()) {
    return (await import("./duble")).ponteDoDuble;
  }
  if (!noApp() || !temPlugin("Preferences")) return null;
  return (await import("./ponte-real")).ponteReal;
}
