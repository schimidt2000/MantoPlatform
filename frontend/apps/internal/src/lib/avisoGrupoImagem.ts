import { assetUrl } from "@manto/api-client";
import type { ConteudoDoAviso, PersonagemDoAviso } from "./avisoGrupo";

/**
 * Desenho da imagem do "Avisar grupo" (feature 392) num `<canvas>`, sem biblioteca.
 *
 * Por que canvas à mão (docs/decisoes/2026-12-18-imagem-do-aviso-no-navegador.md): o layout é fixo
 * (cabeçalho, linhas de informação, grade de fotos, caixas de observação) e precisa sair igual em
 * qualquer navegador; clonar o DOM (`html-to-image`) depende de fonte e CSS do momento e seria
 * dependência nova. As fotos são de `/uploads` e `/catalogo/midia`, da mesma origem do app, então
 * o canvas não fica "sujo" e pode virar PNG.
 */

const LARGURA = 1080;
const MARGEM = 56;
const VAO = 28;
const FONTE = '"Manrope", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif';

const COR = {
  roxo: "rgb(84, 69, 150)",
  roxoEscuro: "rgb(60, 49, 107)",
  dourado: "rgb(247, 216, 151)",
  douradoFundo: "rgb(253, 243, 220)",
  douradoBorda: "rgb(226, 182, 92)",
  tinta: "rgb(30, 27, 46)",
  suave: "rgb(104, 100, 122)",
  linha: "rgb(229, 226, 238)",
  fundo: "rgb(255, 255, 255)",
  fundoFoto: "rgb(244, 242, 249)",
};

export type FotosCarregadas = Map<string, HTMLImageElement | null>;

/** Carrega a foto pela miniatura de 640 px; se falhar, tenta o original; senão `null`. */
function carregarUma(url: string): Promise<HTMLImageElement | null> {
  const tentar = (src: string) =>
    new Promise<HTMLImageElement | null>((resolve) => {
      const img = new Image();
      img.crossOrigin = "anonymous";
      img.onload = () => resolve(img);
      img.onerror = () => resolve(null);
      img.src = src;
    });
  return tentar(assetUrl(url, { largura: 640 }) ?? url).then((img) => img ?? tentar(assetUrl(url) ?? url));
}

export async function carregarFotos(urls: string[], cache: FotosCarregadas): Promise<FotosCarregadas> {
  const faltam = [...new Set(urls)].filter((u) => !cache.has(u));
  const imgs = await Promise.all(faltam.map(carregarUma));
  faltam.forEach((u, i) => cache.set(u, imgs[i]));
  return cache;
}

/** Quebra o texto em linhas que cabem em `largura`, respeitando `\n` e palavra comprida. */
function quebrar(ctx: CanvasRenderingContext2D, texto: string, largura: number): string[] {
  const linhas: string[] = [];
  for (const paragrafo of texto.split("\n")) {
    if (!paragrafo.trim()) {
      linhas.push("");
      continue;
    }
    let atual = "";
    for (const palavra of paragrafo.split(/\s+/)) {
      const tentativa = atual ? `${atual} ${palavra}` : palavra;
      if (ctx.measureText(tentativa).width <= largura) {
        atual = tentativa;
        continue;
      }
      if (atual) linhas.push(atual);
      // Palavra maior que a linha (link do Drive): corta por caractere.
      let resto = palavra;
      while (ctx.measureText(resto).width > largura && resto.length > 1) {
        let n = resto.length - 1;
        while (n > 1 && ctx.measureText(resto.slice(0, n)).width > largura) n -= 1;
        linhas.push(resto.slice(0, n));
        resto = resto.slice(n);
      }
      atual = resto;
    }
    linhas.push(atual);
  }
  // Sem linha em branco sobrando no fim.
  while (linhas.length && !linhas[linhas.length - 1]) linhas.pop();
  return linhas;
}

interface Pincel {
  ctx: CanvasRenderingContext2D;
  /** Falso na passada de medida: calcula a altura sem pintar. */
  pintar: boolean;
}

function texto(
  p: Pincel,
  conteudo: string,
  x: number,
  y: number,
  largura: number,
  fonte: string,
  cor: string,
  alturaDaLinha: number,
): number {
  p.ctx.font = fonte;
  const linhas = quebrar(p.ctx, conteudo, largura);
  if (p.pintar) {
    p.ctx.fillStyle = cor;
    p.ctx.textBaseline = "top";
    linhas.forEach((l, i) => p.ctx.fillText(l, x, y + i * alturaDaLinha));
  }
  return linhas.length * alturaDaLinha;
}

function retangulo(p: Pincel, x: number, y: number, w: number, h: number, raio: number, cor: string, borda?: string) {
  if (!p.pintar) return;
  const { ctx } = p;
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, raio);
  ctx.fillStyle = cor;
  ctx.fill();
  if (borda) {
    ctx.lineWidth = 3;
    ctx.strokeStyle = borda;
    ctx.stroke();
  }
}

/** Rótulo em caixa alta + valor. Devolve a altura usada. */
function campo(p: Pincel, rotulo: string, valor: string, y: number): number {
  const largura = LARGURA - 2 * MARGEM;
  const h1 = texto(p, rotulo.toUpperCase(), MARGEM, y, largura, `800 22px ${FONTE}`, COR.roxo, 30);
  const h2 = texto(p, valor, MARGEM, y + h1 + 4, largura, `600 34px ${FONTE}`, COR.tinta, 46);
  return h1 + 4 + h2;
}

/** Caixa dourada de observação. Devolve a altura usada. */
function observacao(p: Pincel, conteudo: string, x: number, y: number, largura: number, tamanho: number): number {
  const pad = 20;
  const medir: Pincel = { ctx: p.ctx, pintar: false };
  const alturaTexto = texto(medir, conteudo, x + pad, 0, largura - 2 * pad, `700 ${tamanho}px ${FONTE}`, COR.tinta, tamanho * 1.35);
  const altura = alturaTexto + 2 * pad;
  retangulo(p, x, y, largura, altura, 16, COR.douradoFundo, COR.douradoBorda);
  texto(p, conteudo, x + pad, y + pad, largura - 2 * pad, `700 ${tamanho}px ${FONTE}`, COR.tinta, tamanho * 1.35);
  return altura;
}

export function nomeComQuantidade(p: Pick<PersonagemDoAviso, "nome" | "quantidade">): string {
  return p.quantidade > 1 ? `${p.quantidade}× ${p.nome}` : p.nome;
}

/** Foto em "contain" (a ficha inteira aparece), centralizada num quadro de fundo claro. */
function foto(p: Pincel, img: HTMLImageElement | null | undefined, x: number, y: number, w: number, h: number) {
  retangulo(p, x, y, w, h, 18, COR.fundoFoto);
  if (!p.pintar) return;
  const { ctx } = p;
  if (!img) {
    ctx.font = `600 26px ${FONTE}`;
    ctx.fillStyle = COR.suave;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("Foto indisponível", x + w / 2, y + h / 2);
    ctx.textAlign = "left";
    return;
  }
  const escala = Math.min(w / img.naturalWidth, h / img.naturalHeight);
  const dw = img.naturalWidth * escala;
  const dh = img.naturalHeight * escala;
  ctx.save();
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, 18);
  ctx.clip();
  ctx.drawImage(img, x + (w - dw) / 2, y + (h - dh) / 2, dw, dh);
  ctx.restore();
}

/** Cartão de um personagem com figurino. Devolve a altura. */
function cartao(p: Pincel, pers: PersonagemDoAviso, fotos: FotosCarregadas, x: number, y: number, w: number, alturaFoto: number): number {
  let h = 0;
  if (pers.fonte !== "nenhuma" && pers.foto_url) {
    foto(p, fotos.get(pers.foto_url), x, y, w, alturaFoto);
    h += alturaFoto + 16;
  }
  h += texto(p, nomeComQuantidade(pers), x, y + h, w, `800 34px ${FONTE}`, COR.tinta, 42);
  const legenda =
    pers.fonte === "ficha" && pers.ficha_nome
      ? `Figurino: ${pers.ficha_nome}`
      : pers.fonte === "catalogo"
        ? "Foto do catálogo"
        : "Sem foto do figurino";
  h += 4 + texto(p, legenda, x, y + h + 4, w, `600 24px ${FONTE}`, COR.suave, 32);
  if (pers.observacao.trim()) {
    h += 12 + observacao(p, pers.observacao.trim(), x, y + h + 12, w, 26);
  }
  return h;
}

function desenhar(p: Pincel, c: ConteudoDoAviso, fotos: FotosCarregadas): number {
  const largura = LARGURA - 2 * MARGEM;

  // Cabeçalho roxo: marca + título.
  const medir: Pincel = { ctx: p.ctx, pintar: false };
  const alturaTitulo = texto(medir, c.titulo, MARGEM, 0, largura, `800 58px ${FONTE}`, COR.fundo, 68);
  // O nome do evento na agenda ("(SHOW) TURMA DISNEY…") responde "é show?" sem pergunta de volta.
  const evento = (c.evento_titulo ?? "").trim();
  const alturaEvento = evento ? 12 + texto(medir, evento, MARGEM, 0, largura, `700 30px ${FONTE}`, COR.dourado, 40) : 0;
  const alturaCabecalho = 48 + 30 + 16 + alturaTitulo + alturaEvento + 48;
  retangulo(p, 0, 0, LARGURA, alturaCabecalho, 0, COR.roxoEscuro);
  texto(p, "MANTO PRODUÇÕES · AVISO PARA A EQUIPE", MARGEM, 48, largura, `800 22px ${FONTE}`, COR.dourado, 30);
  texto(p, c.titulo, MARGEM, 48 + 30 + 16, largura, `800 58px ${FONTE}`, COR.fundo, 68);
  if (evento) {
    texto(p, evento, MARGEM, 48 + 30 + 16 + alturaTitulo + 12, largura, `700 30px ${FONTE}`, COR.dourado, 40);
  }

  let y = alturaCabecalho + 44;
  const secao = (h: number) => {
    y += h + 36;
  };

  if (c.blocos.data && c.data_texto) secao(campo(p, "Quando", c.data_texto, y));
  if (c.blocos.local && c.local_texto) secao(campo(p, "Onde", c.local_texto, y));

  const personagens = c.personagens;
  if (c.blocos.figurino && personagens.length) {
    secao(texto(p, "PERSONAGENS E FIGURINO", MARGEM, y, largura, `800 22px ${FONTE}`, COR.roxo, 30) - 16);
    if (personagens.length === 1) {
      secao(cartao(p, personagens[0], fotos, MARGEM, y, largura, 1000));
    } else {
      // Grade de 2 colunas; cada linha tem a altura do cartão mais alto.
      const w = (largura - VAO) / 2;
      const alturaFoto = Math.round(w * 1.3);
      for (let i = 0; i < personagens.length; i += 2) {
        const par = personagens.slice(i, i + 2);
        const alturas = par.map((pers) => cartao(medir, pers, fotos, 0, 0, w, alturaFoto));
        par.forEach((pers, j) => cartao(p, pers, fotos, MARGEM + j * (w + VAO), y, w, alturaFoto));
        secao(Math.max(...alturas));
      }
    }
  } else if (c.blocos.personagens && personagens.length) {
    let h = texto(p, "PERSONAGENS", MARGEM, y, largura, `800 22px ${FONTE}`, COR.roxo, 30) + 8;
    for (const pers of personagens) {
      h += texto(p, `•  ${nomeComQuantidade(pers)}`, MARGEM, y + h, largura, `700 36px ${FONTE}`, COR.tinta, 48);
      if (pers.observacao.trim()) {
        h += 6 + observacao(p, pers.observacao.trim(), MARGEM + 40, y + h + 6, largura - 40, 26) + 10;
      }
    }
    secao(h);
  }

  if (c.blocos.sobre && c.sobre.trim()) secao(campo(p, "Sobre o evento", c.sobre.trim(), y));
  if (c.blocos.observacao && c.observacao.trim()) {
    const h1 = texto(p, "ATENÇÃO", MARGEM, y, largura, `800 22px ${FONTE}`, COR.roxo, 30);
    secao(h1 + 8 + observacao(p, c.observacao.trim(), MARGEM, y + h1 + 8, largura, 32));
  }

  // Rodapé discreto.
  if (p.pintar) {
    p.ctx.fillStyle = COR.linha;
    p.ctx.fillRect(MARGEM, y, largura, 2);
  }
  y += 20;
  y += texto(p, "Dúvidas? Pergunte no grupo antes do evento.", MARGEM, y, largura, `600 22px ${FONTE}`, COR.suave, 30);
  return y + 40;
}

/** Desenha o aviso no canvas dado (altura calculada). As fotos já devem estar em `fotos`. */
export async function renderizarAviso(
  canvas: HTMLCanvasElement,
  conteudo: ConteudoDoAviso,
  fotos: FotosCarregadas,
): Promise<void> {
  // A fonte da marca precisa estar pronta, senão a primeira imagem sai em fonte do sistema.
  if (document.fonts?.ready) await document.fonts.ready;
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  canvas.width = LARGURA;
  const altura = desenhar({ ctx, pintar: false }, conteudo, fotos);
  canvas.height = Math.ceil(altura);
  ctx.fillStyle = COR.fundo;
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  desenhar({ ctx, pintar: true }, conteudo, fotos);
}

export function canvasParaPng(canvas: HTMLCanvasElement): Promise<Blob> {
  return new Promise((resolve, reject) =>
    canvas.toBlob((b) => (b ? resolve(b) : reject(new Error("Falha ao gerar a imagem."))), "image/png"),
  );
}

function baixar(blob: Blob, nome: string) {
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = nome;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

/**
 * Copia o PNG para a área de transferência. O Safari só aceita o `ClipboardItem` com a PROMESSA do
 * blob criada dentro do clique — por isso recebe a promessa, não o blob pronto. Se o navegador
 * recusar, baixa a imagem.
 */
export async function copiarImagem(png: Promise<Blob>, nomeDoArquivo: string): Promise<"copiada" | "baixada"> {
  if (navigator.clipboard?.write && typeof ClipboardItem !== "undefined") {
    try {
      await navigator.clipboard.write([new ClipboardItem({ "image/png": png })]);
      return "copiada";
    } catch {
      // segue para o download
    }
  }
  baixar(await png, nomeDoArquivo);
  return "baixada";
}

/** No celular, abre o compartilhamento do aparelho (WhatsApp direto). `false` se não houver. */
export function podeCompartilharArquivo(): boolean {
  if (typeof navigator.canShare !== "function") return false;
  try {
    return navigator.canShare({ files: [new File([""], "a.png", { type: "image/png" })] });
  } catch {
    return false;
  }
}

export async function compartilharImagem(png: Promise<Blob>, nomeDoArquivo: string): Promise<boolean> {
  const arquivo = new File([await png], nomeDoArquivo, { type: "image/png" });
  try {
    await navigator.share({ files: [arquivo] });
    return true;
  } catch {
    return false;
  }
}
