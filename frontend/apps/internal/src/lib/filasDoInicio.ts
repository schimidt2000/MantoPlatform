/**
 * Ordem das filas do Início (feature 367). Módulo puro, sem React: quem decide o que cada fila
 * conta continua sendo `computeSectionStats` (`DashboardPage`); aqui só se decide em que faixa a
 * fila aparece e qual abre sozinha. É o que o `verify_367.py` executa.
 */

/** Uma entrada da lista do Início. Os números vêm prontos de quem monta a lista. */
export interface FilaDoInicio {
  key: string;
  label: string;
  /** Marca visual da fila na lista (a mesma do título do painel). */
  emoji?: string;
  count: number;
  /** Subconjunto de `count` que pede ação imediata (selo vermelho). */
  urgent: number;
  /** Contexto numa linha ("R$ 12.400 em aberto"). */
  detail?: string | null;
  /**
   * "Em dia" explícito (feature 299): as filas comerciais contam só o que é para agir, então 0 com
   * linhas cinza NÃO é em dia. Ausente = `count === 0`.
   */
  emDia?: boolean;
  /** A lista não carregou: nunca é "em dia" e sobe para o topo, onde o aviso é visto. */
  falhou?: boolean;
  /** Entrada de consulta (Desempenho do período, Cargos dispensados): fica à parte, sem faixa. */
  consulta?: boolean;
}

export interface FilasOrganizadas {
  urgentes: FilaDoInicio[];
  pendentes: FilaDoInicio[];
  emDia: FilaDoInicio[];
  consulta: FilaDoInicio[];
}

/** A fila está em dia? Uma lista que falhou nunca está (ninguém sabe). */
export function estaEmDia(fila: FilaDoInicio): boolean {
  if (fila.falhou) return false;
  return fila.emDia ?? fila.count === 0;
}

/**
 * Separa as filas em faixas: urgentes (com urgência ou que não carregaram), pendentes e em dia.
 * Dentro de cada faixa vale a ordem de entrada — a lista não pode embaralhar a cada recarga.
 */
export function organizarFilas(filas: FilaDoInicio[]): FilasOrganizadas {
  const organizadas: FilasOrganizadas = { urgentes: [], pendentes: [], emDia: [], consulta: [] };
  for (const fila of filas) {
    if (fila.consulta) organizadas.consulta.push(fila);
    else if (fila.urgent > 0 || fila.falhou) organizadas.urgentes.push(fila);
    else if (!estaEmDia(fila)) organizadas.pendentes.push(fila);
    else organizadas.emDia.push(fila);
  }
  return organizadas;
}

/** A fila que abre sozinha: a primeira urgente; senão a primeira pendente; senão nenhuma. */
export function filaPadrao(filas: FilasOrganizadas): string | null {
  return filas.urgentes[0]?.key ?? filas.pendentes[0]?.key ?? null;
}

/**
 * A fila a mostrar para o `?fila=` do endereço. Chave que a pessoa não tem (link colado, papel
 * trocado, servidor antigo) não é erro: cai na padrão.
 */
export function filaEfetiva(parametro: string | null, filas: FilasOrganizadas): string | null {
  if (parametro) {
    const todas = [...filas.urgentes, ...filas.pendentes, ...filas.emDia, ...filas.consulta];
    if (todas.some((fila) => fila.key === parametro)) return parametro;
  }
  return filaPadrao(filas);
}
