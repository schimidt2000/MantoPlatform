import type { FormaDaMiniatura } from "./busca";

/**
 * "Recentes" da busca geral (feature 395): o que a pessoa abriu pela busca, guardado NESTE aparelho.
 *
 * Fica no `localStorage`, numa chave por usuário, e nunca vai ao servidor. Três cuidados, porque uma
 * linha pode trazer o nome de uma cliente:
 * - quem lê filtra pelos `tipos` que o servidor devolveu agora, e só vê o que foi gravado com os
 *   mesmos papéis de hoje (mudou o papel, a lista recomeça);
 * - com "Ver como" ligado não se lê nem se grava (o Superadmin não deixa rastro do papel real na
 *   tela simulada, nem o contrário);
 * - sair do sistema apaga (`limparRecentesDeTodos`, chamado no logout).
 */
export interface Recente {
  tipo: string;
  id: number | string;
  titulo: string;
  contexto: string;
  href: string;
  numero?: string | null;
  quando?: string | null;
  miniatura?: { forma: FormaDaMiniatura; url: string | null };
  /** Tela que abre fora do app (o catálogo público). */
  externo?: boolean;
}

/** O que fica gravado: o recente e os papéis de quem o abriu. */
interface Gravado extends Recente {
  papeis: string;
}

const PREFIXO = "manto.busca.recentes.";
const MAXIMO = 8;

function chave(userId: number): string {
  return `${PREFIXO}${userId}`;
}

function eGravado(valor: unknown): valor is Gravado {
  if (typeof valor !== "object" || valor === null) return false;
  const v = valor as Record<string, unknown>;
  return (
    typeof v.tipo === "string" &&
    (typeof v.id === "number" || typeof v.id === "string") &&
    typeof v.titulo === "string" &&
    typeof v.href === "string" &&
    typeof v.papeis === "string"
  );
}

function lerGravados(userId: number, papeis: string): Gravado[] {
  try {
    const bruto = window.localStorage.getItem(chave(userId));
    const lista: unknown = bruto ? JSON.parse(bruto) : [];
    if (!Array.isArray(lista)) return [];
    return lista.filter(eGravado).filter((item) => item.papeis === papeis).slice(0, MAXIMO);
  } catch {
    // Aba anônima, armazenamento bloqueado ou lixo: nenhum recente.
    return [];
  }
}

/**
 * Os recentes do usuário, do mais novo ao mais antigo. `papeis` são os papéis de hoje (ordenados e
 * juntos por vírgula): o que foi gravado com outros papéis não volta.
 */
export function lerRecentes(userId: number, papeis: string): Recente[] {
  return lerGravados(userId, papeis);
}

/** Põe o item no topo, sem repetir. */
export function gravarRecente(userId: number, papeis: string, item: Recente): void {
  const outros = lerGravados(userId, papeis).filter(
    (r) => !(r.tipo === item.tipo && r.id === item.id),
  );
  const lista: Gravado[] = [{ ...item, papeis }, ...outros].slice(0, MAXIMO);
  try {
    window.localStorage.setItem(chave(userId), JSON.stringify(lista));
  } catch {
    // Aba anônima ou armazenamento cheio: a busca funciona sem Recentes.
  }
}

export function limparRecentes(userId: number): void {
  try {
    window.localStorage.removeItem(chave(userId));
  } catch {
    // Nada a apagar.
  }
}

/** No logout: apaga os recentes de quem quer que tenha usado este navegador. */
export function limparRecentesDeTodos(): void {
  try {
    const chaves: string[] = [];
    for (let i = 0; i < window.localStorage.length; i += 1) {
      const nome = window.localStorage.key(i);
      if (nome?.startsWith(PREFIXO)) chaves.push(nome);
    }
    chaves.forEach((nome) => window.localStorage.removeItem(nome));
  } catch {
    // Nada a apagar.
  }
}
