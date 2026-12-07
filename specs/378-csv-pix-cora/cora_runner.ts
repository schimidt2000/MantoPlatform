/**
 * Ponte do verify_378.py para o módulo da tela (`frontend/apps/internal/src/lib/coraCsv.ts`).
 *
 * O verify empacota este arquivo com o esbuild do frontend e roda no node: assim ele confere as
 * MESMAS funções que o botão chama, não uma cópia em Python. Lê um JSON do stdin e devolve outro.
 */
import {
  csvDoLote,
  itensParaCora,
  montarLoteCora,
  normalizarChavePix,
  valorCora,
} from "../../frontend/apps/internal/src/lib/coraCsv";
import type { PagamentoItem } from "../../frontend/apps/internal/src/lib/financeiro";

interface Entrada {
  chaves?: Array<[string, string]>;
  valores?: number[];
  lote?: { selecionados: PagamentoItem[]; visiveis: PagamentoItem[] };
}

let bruto = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (parte) => (bruto += parte));
process.stdin.on("end", () => {
  const entrada = JSON.parse(bruto) as Entrada;
  const saida: Record<string, unknown> = {};
  if (entrada.chaves) {
    saida.chaves = entrada.chaves.map(([chave, tipo]) => normalizarChavePix(chave, tipo));
  }
  if (entrada.valores) saida.valores = entrada.valores.map(valorCora);
  if (entrada.lote) {
    const itens = itensParaCora(entrada.lote.selecionados, entrada.lote.visiveis);
    const lote = montarLoteCora(itens);
    saida.itens = itens.map((i) => `${i.type}-${i.id}`);
    saida.linhas = lote.linhas.map((l) => ({
      nome: l.nome,
      chave: l.chave,
      centavos: l.centavos,
      descricao: l.descricao,
      itens: l.itens.map((i) => `${i.type}-${i.id}`),
    }));
    saida.totalCentavos = lote.totalCentavos;
    saida.deFora = lote.deFora.map((f) => ({ item: `${f.item.type}-${f.item.id}`, motivo: f.motivo }));
    saida.csv = csvDoLote(lote);
  }
  process.stdout.write(JSON.stringify(saida));
});
