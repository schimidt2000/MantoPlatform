import type { PagamentoItem, PagamentoItemType } from "./financeiro";

/**
 * Lote de Pix do Cora a partir da Planilha de Pagamentos (feature 378).
 *
 * O Cora recebe o Pix em lote como CSV com as colunas `nome`, `chave` e `valor` (`descricao` é
 * opcional), até 100 lançamentos por arquivo — regra dita pelo assistente do próprio Cora Web em
 * 05/12/2026, quando o lote do 13º foi montado à mão. O cabeçalho é lido pelo NOME da coluna:
 * não traduza nem acentue (constituição XV, "o que nenhum ajuste de texto toca").
 *
 * Tudo aqui é puro (sem React, sem DOM) para o verify chamar as mesmas funções da tela. Por isso
 * não importa `./pagamentos`: ele puxa o `@manto/ui` (e o pdf.js), que não roda no node.
 */

/** Marcas de acento decompostas (bloco Unicode Combining Diacriticals). */
const DIACRITICS = new RegExp("[\\u0300-\\u036f]", "g");

/** A descrição do Pix sai sem acento, como no lote de 05/12. */
function semAcento(texto: string): string {
  return texto.normalize("NFD").replace(DIACRITICS, "");
}

/** Rótulo do tipo na descrição do Pix — os de `TYPE_LABELS` (`./pagamentos`), já sem acento. */
const ROTULO_PIX: Record<PagamentoItemType, string> = {
  cache: "Cache",
  salary: "Salario",
  expense: "Gasto",
  expense_parcela: "Gasto",
  bv: "BV",
  commission: "Comissao",
  recurring: "Recorrente",
  // Feature 383: para quem recebe, a diferença é cachê ("Cache 05/12"), somada na mesma chave Pix.
  diferenca_cache: "Cache",
  valor_fechado: "Cache",
};

export const CORA_LIMITE_LOTE = 100;

/** Teto da "informação ao pagador" do Pix (140 caracteres no padrão do Banco Central). */
const DESCRICAO_MAX = 140;

export type MotivoForaDoCora = "pago" | "sem_valor" | "sem_chave" | "chave_invalida";

export const MOTIVO_FORA_LABEL: Record<MotivoForaDoCora, string> = {
  pago: "já está pago",
  sem_valor: "valor zerado",
  sem_chave: "sem chave Pix",
  chave_invalida: "chave Pix inválida",
};

export interface LinhaCora {
  nome: string;
  chave: string;
  /** Soma em centavos: somar reais em ponto flutuante perderia centavo no lote. */
  centavos: number;
  descricao: string;
  itens: PagamentoItem[];
}

export interface ItemForaDoCora {
  item: PagamentoItem;
  motivo: MotivoForaDoCora;
}

export interface LoteCora {
  linhas: LinhaCora[];
  totalCentavos: number;
  deFora: ItemForaDoCora[];
}

// ─── Chave Pix ──────────────────────────────────────────────────────────────────────────────

type TipoChave = "telefone" | "cpf" | "cnpj" | "email" | "aleatoria";

const EMAIL_RE = /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+/;
const EVP_RE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
/** Pontuação que aparece em chave digitada à mão: "(11) 98617-7394", "123.456.789-00". */
const PONTUACAO_NUMERICA_RE = /^[\d\s().\-/+]+$/;

function digitos(texto: string): string {
  return texto.replace(/\D/g, "");
}

function todosIguais(d: string): boolean {
  return /^(\d)\1+$/.test(d);
}

export function cpfValido(d: string): boolean {
  if (d.length !== 11 || todosIguais(d)) return false;
  const dv = (base: string, pesoInicial: number) => {
    let soma = 0;
    for (let i = 0; i < base.length; i++) soma += Number(base[i]) * (pesoInicial - i);
    const resto = (soma * 10) % 11;
    return resto === 10 ? 0 : resto;
  };
  return dv(d.slice(0, 9), 10) === Number(d[9]) && dv(d.slice(0, 10), 11) === Number(d[10]);
}

export function cnpjValido(d: string): boolean {
  if (d.length !== 14 || todosIguais(d)) return false;
  const dv = (base: string) => {
    const pesos = base.length === 12 ? [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2] : [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2];
    const soma = pesos.reduce((acc, peso, i) => acc + Number(base[i]) * peso, 0);
    const resto = soma % 11;
    return resto < 2 ? 0 : 11 - resto;
  };
  return dv(d.slice(0, 12)) === Number(d[12]) && dv(d.slice(0, 13)) === Number(d[13]);
}

/** Telefone no formato que o Pix exige: +55 + DDD + número. */
function telefone(bruto: string): string | null {
  let d = digitos(bruto).replace(/^0+/, "");
  // "+55 11 9…" (13) ou fixo com país (12). DDD 55 existe (RS), por isso só corta com o país.
  if ((d.length === 13 || d.length === 12) && d.startsWith("55")) d = d.slice(2);
  if (d.length !== 10 && d.length !== 11) return null;
  if (d[0] === "0") return null;
  return `+55${d}`;
}

/**
 * O tipo gravado no cadastro vem de importação e de formulário livre: "Telefone", "CPF",
 * "e-mail", "E-mail", "Chave aleatória", "Aleatória"… Vazio em gasto, BV e conta recorrente.
 */
function tipoDeclarado(tipo: string): TipoChave | null {
  const t = semAcento(tipo || "").toLowerCase();
  if (!t.trim()) return null;
  if (t.includes("cnpj")) return "cnpj";
  if (t.includes("cpf")) return "cpf";
  if (t.includes("mail")) return "email";
  if (t.includes("tel") || t.includes("cel") || t.includes("fone")) return "telefone";
  if (t.includes("aleat") || t.includes("evp") || t.includes("random")) return "aleatoria";
  return null;
}

function comoTipo(bruto: string, tipo: TipoChave): string | null {
  switch (tipo) {
    case "telefone":
      return PONTUACAO_NUMERICA_RE.test(bruto) ? telefone(bruto) : null;
    case "cpf": {
      const d = digitos(bruto);
      return PONTUACAO_NUMERICA_RE.test(bruto) && cpfValido(d) ? d : null;
    }
    case "cnpj": {
      const d = digitos(bruto);
      return PONTUACAO_NUMERICA_RE.test(bruto) && cnpjValido(d) ? d : null;
    }
    case "email": {
      // Há cadastro com "fulano - fulano@x.com": vale o e-mail que estiver no texto.
      const m = bruto.match(EMAIL_RE);
      return m ? m[0].toLowerCase() : null;
    }
    case "aleatoria":
      return EVP_RE.test(bruto) ? bruto.toLowerCase() : null;
  }
}

/** Sem tipo gravado: deduz pela forma. 11 dígitos é CPF ou celular — decide o dígito verificador. */
function deduzir(bruto: string): string | null {
  if (bruto.includes("@")) return comoTipo(bruto, "email");
  if (EVP_RE.test(bruto)) return comoTipo(bruto, "aleatoria");
  if (!PONTUACAO_NUMERICA_RE.test(bruto)) return null;
  if (bruto.startsWith("+") || bruto.includes("(")) return telefone(bruto);
  const d = digitos(bruto);
  if (d.length === 14) return cnpjValido(d) ? d : null;
  if (d.length === 11) {
    if (cpfValido(d)) return d;
    return d[2] === "9" ? telefone(d) : null;
  }
  if (d.length === 10 || d.length === 13) return telefone(d);
  return null;
}

/**
 * Chave Pix no formato do DICT, ou `null` se não for uma chave possível.
 *
 * O tipo gravado manda; quando ele não bate com o valor (ex.: "CPF" com 13 dígitos), tenta-se
 * a dedução pela forma antes de recusar — o tipo vem de formulário livre e erra mais que a chave.
 */
export function normalizarChavePix(chave: string | null | undefined, tipo?: string | null): string | null {
  const bruto = (chave || "").trim();
  if (!bruto) return null;
  const declarado = tipoDeclarado(tipo || "");
  if (declarado) {
    const pelaDeclaracao = comoTipo(bruto, declarado);
    if (pelaDeclaracao) return pelaDeclaracao;
  }
  return deduzir(bruto);
}

// ─── Montagem do lote ───────────────────────────────────────────────────────────────────────

/** "2026-12-05" → "05/12"; a data mínima do backend ("0001-01-01") vira vazio. */
function diaMes(iso: string | null): string {
  if (!iso || iso.startsWith("0001")) return "";
  const m = iso.match(/^\d{4}-(\d{2})-(\d{2})/);
  return m ? `${m[2]}/${m[1]}` : "";
}

/** Feature 401: o valor fechado se identifica pelo nome do pacote ("Cache Natal 2026"), não por um dia. */
function referenciaDe(item: PagamentoItem): string {
  if (item.type === "valor_fechado") return (item.event_title ?? "").replace(/[",\r\n]+/g, " ").trim();
  return diaMes(item.date);
}

/**
 * "Cache 05/12", "Cache 01/12 + 03/12", "3 pagamentos (Cache + Salario)". Sem vírgula de
 * propósito: com ela o campo sai entre aspas, e um leitor de CSV simples partiria a coluna.
 */
function descricaoDe(itens: PagamentoItem[]): string {
  const tipos = Array.from(new Set(itens.map((i) => ROTULO_PIX[i.type])));
  let texto: string;
  if (itens.length === 1) {
    const dia = referenciaDe(itens[0]);
    texto = dia ? `${tipos[0]} ${dia}` : tipos[0];
  } else if (tipos.length === 1) {
    const dias = itens.map(referenciaDe).filter(Boolean);
    texto = dias.length ? `${tipos[0]} ${dias.join(" + ")}` : `${itens.length} pagamentos`;
  } else {
    texto = `${itens.length} pagamentos (${tipos.join(" + ")})`;
  }
  texto = semAcento(texto);
  return texto.slice(0, DESCRICAO_MAX);
}

function nomeDe(itens: PagamentoItem[]): string {
  const nome = itens.map((i) => (i.person_name || "").trim()).find((n) => n && n !== "—");
  return nome ?? "";
}

/**
 * Agrupa os itens em um Pix por chave: o talento com três cachês no mês recebe uma
 * transferência só (é como o financeiro paga, e cada Pix a mais é uma linha a conferir no Cora).
 *
 * Fica de fora — e a tela diz quem e por quê — item pago, com valor zerado (salário todo
 * adiantado, ou cachê todo descontado por cobrança de material — 399) ou sem chave Pix utilizável.
 * O cachê com desconto de material entra pelo `amount`, que já é o valor a pagar. A ordem das
 * linhas segue a ordem da planilha.
 */
export function montarLoteCora(itens: PagamentoItem[]): LoteCora {
  const deFora: ItemForaDoCora[] = [];
  const grupos = new Map<string, PagamentoItem[]>();

  for (const item of itens) {
    if (item.status === "pago") {
      deFora.push({ item, motivo: "pago" });
      continue;
    }
    if (Math.round(item.amount * 100) <= 0) {
      deFora.push({ item, motivo: "sem_valor" });
      continue;
    }
    if (!(item.pix_key || "").trim()) {
      deFora.push({ item, motivo: "sem_chave" });
      continue;
    }
    const chave = normalizarChavePix(item.pix_key, item.pix_key_type);
    if (!chave) {
      deFora.push({ item, motivo: "chave_invalida" });
      continue;
    }
    const grupo = grupos.get(chave);
    if (grupo) grupo.push(item);
    else grupos.set(chave, [item]);
  }

  const linhas: LinhaCora[] = Array.from(grupos.entries()).map(([chave, doGrupo]) => ({
    nome: nomeDe(doGrupo),
    chave,
    centavos: doGrupo.reduce((soma, i) => soma + Math.round(i.amount * 100), 0),
    descricao: descricaoDe(doGrupo),
    itens: doGrupo,
  }));

  return {
    linhas,
    totalCentavos: linhas.reduce((soma, l) => soma + l.centavos, 0),
    deFora,
  };
}

/**
 * Itens que entram no lote: a seleção, quando há; senão, o que está pendente na lista visível
 * (Não pago e já vencido). "No banco" fica fora do automático de propósito: ele já foi lançado
 * no banco, e exportar de novo é pagar duas vezes. Quem quiser, seleciona.
 */
export function itensParaCora(selecionados: PagamentoItem[], visiveis: PagamentoItem[]): PagamentoItem[] {
  if (selecionados.length > 0) return selecionados;
  return visiveis.filter((item) => item.status === "nao_pago" && !item.is_future);
}

/** 1234567 → "12345.67": ponto decimal e sem milhar, como no lote de 05/12. */
export function valorCora(centavos: number): string {
  const reais = Math.floor(centavos / 100);
  const resto = String(centavos % 100).padStart(2, "0");
  return `${reais}.${resto}`;
}

function campoCsv(valor: string): string {
  // Nome com vírgula ("Silva, Ana") ou aspas quebraria a coluna; o resto vai cru.
  return /[",\r\n]/.test(valor) ? `"${valor.replace(/"/g, '""')}"` : valor;
}

/** CSV do lote: cabeçalho fixo, UTF-8 sem BOM e fim de linha CRLF, igual ao arquivo de 05/12. */
export function csvDoLote(lote: LoteCora): string {
  const linhas = [
    "nome,chave,valor,descricao",
    ...lote.linhas.map((l) =>
      [campoCsv(l.nome), campoCsv(l.chave), valorCora(l.centavos), campoCsv(l.descricao)].join(","),
    ),
  ];
  return `${linhas.join("\r\n")}\r\n`;
}

/** `pix-lote-cora-2026-12-07.csv` — o dia em que o lote foi gerado, não o mês da planilha. */
export function nomeArquivoCora(hoje: Date): string {
  const p = (n: number) => String(n).padStart(2, "0");
  return `pix-lote-cora-${hoje.getFullYear()}-${p(hoje.getMonth() + 1)}-${p(hoje.getDate())}.csv`;
}
