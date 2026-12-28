/**
 * Desenho do certificado de crédito da cliente (feature 400) num `<canvas>`, pelo caminho do "Avisar
 * grupo" (docs/decisoes/2026-12-18-imagem-do-aviso-no-navegador.md): o servidor manda só os dados.
 *
 * A imagem vai para a cliente e pode ser encaminhada: nada de CPF, telefone, motivo do cancelamento
 * ou valor que ficou com a Manto. O tipo abaixo é a lista completa do que ela pode mostrar.
 */
export interface DadosDoCertificado {
  /** "CR-0001" */
  numero: string;
  cliente: string;
  /** Valores e datas prontos em pt-BR ("R$ 6.703,33", "22/12/2027"). */
  saldo: string;
  /** Só quando parte do crédito já foi usada: o valor de quando ele nasceu. */
  valorOriginal?: string | null;
  festaEm: string | null;
  emitidoEm: string;
  validade: string;
  /** Só quando parte já foi usada: a data em que este saldo foi conferido. */
  saldoEm?: string | null;
}

const L = 1080;
const A = 1350;
const FONTE = '"Manrope", ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif';
const COR = {
  roxo: "rgb(84, 69, 150)",
  roxoEscuro: "rgb(48, 38, 92)",
  dourado: "rgb(226, 182, 92)",
  douradoClaro: "rgb(247, 216, 151)",
  tinta: "rgb(30, 27, 46)",
  suave: "rgb(104, 100, 122)",
  linha: "rgb(229, 226, 238)",
  papel: "rgb(255, 253, 248)",
};

function carregarLogo(src: string): Promise<HTMLImageElement | null> {
  return new Promise((resolve) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => resolve(null);
    img.src = src;
  });
}

/** Diminui a fonte até o texto caber na largura (nome comprido não pode vazar da moldura). */
function centralizar(
  ctx: CanvasRenderingContext2D,
  texto: string,
  y: number,
  { peso, tamanho, cor, largura = L - 220 }: { peso: number; tamanho: number; cor: string; largura?: number },
) {
  let t = tamanho;
  do {
    ctx.font = `${peso} ${t}px ${FONTE}`;
    t -= 2;
  } while (ctx.measureText(texto).width > largura && t > 20);
  ctx.fillStyle = cor;
  ctx.textAlign = "center";
  ctx.textBaseline = "alphabetic";
  ctx.fillText(texto, L / 2, y);
}

export async function desenharCertificado(
  canvas: HTMLCanvasElement,
  d: DadosDoCertificado,
  logoSrc = "/icone-512.png",
): Promise<void> {
  if (document.fonts?.ready) await document.fonts.ready;
  const logo = await carregarLogo(logoSrc);
  const ctx = canvas.getContext("2d");
  if (!ctx) return;
  canvas.width = L;
  canvas.height = A;

  const fundo = ctx.createLinearGradient(0, 0, L, A);
  fundo.addColorStop(0, COR.roxo);
  fundo.addColorStop(1, COR.roxoEscuro);
  ctx.fillStyle = fundo;
  ctx.fillRect(0, 0, L, A);

  // Papel e moldura dourada.
  ctx.fillStyle = COR.papel;
  ctx.beginPath();
  ctx.roundRect(48, 48, L - 96, A - 96, 36);
  ctx.fill();
  ctx.strokeStyle = COR.dourado;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.roundRect(72, 72, L - 144, A - 144, 24);
  ctx.stroke();

  if (logo) {
    const lado = 148;
    ctx.save();
    ctx.beginPath();
    ctx.roundRect((L - lado) / 2, 116, lado, lado, 32);
    ctx.clip();
    ctx.drawImage(logo, (L - lado) / 2, 116, lado, lado);
    ctx.restore();
  }
  centralizar(ctx, "MANTO PRODUÇÕES", 316, { peso: 700, tamanho: 28, cor: COR.suave });
  centralizar(ctx, "Certificado de crédito", 390, { peso: 800, tamanho: 64, cor: COR.roxo });
  centralizar(ctx, `Nº ${d.numero}`, 438, { peso: 600, tamanho: 30, cor: COR.suave });

  centralizar(ctx, "Este crédito é de", 520, { peso: 500, tamanho: 30, cor: COR.suave });
  centralizar(ctx, d.cliente, 578, { peso: 800, tamanho: 50, cor: COR.tinta });

  // O valor, em destaque.
  ctx.fillStyle = COR.roxo;
  ctx.beginPath();
  ctx.roundRect(140, 630, L - 280, 216, 32);
  ctx.fill();
  centralizar(ctx, d.saldoEm ? `Saldo em ${d.saldoEm}` : "Valor do crédito", 690, {
    peso: 600,
    tamanho: 30,
    cor: COR.douradoClaro,
  });
  centralizar(ctx, d.saldo, 792, { peso: 800, tamanho: 92, cor: "rgb(255, 255, 255)", largura: L - 360 });
  if (d.valorOriginal) {
    centralizar(ctx, `Crédito inicial: ${d.valorOriginal}`, 888, { peso: 600, tamanho: 26, cor: COR.suave });
  }

  const linhas: [string, string][] = [
    ...(d.festaEm ? ([["Referente à festa de", d.festaEm]] as [string, string][]) : []),
    ["Emitido em", d.emitidoEm],
    ["Válido até", d.validade],
  ];
  let y = 932;
  for (const [rotulo, valor] of linhas) {
    ctx.textAlign = "left";
    ctx.font = `500 30px ${FONTE}`;
    ctx.fillStyle = COR.suave;
    ctx.fillText(rotulo, 160, y);
    ctx.textAlign = "right";
    ctx.font = `800 32px ${FONTE}`;
    ctx.fillStyle = COR.tinta;
    ctx.fillText(valor, L - 160, y);
    ctx.fillStyle = COR.linha;
    ctx.fillRect(160, y + 20, L - 320, 2);
    y += 64;
  }

  centralizar(ctx, "Quer marcar a próxima festa?", 1156, { peso: 800, tamanho: 34, cor: COR.roxo });
  centralizar(ctx, "Fale com a gente pelo WhatsApp e informe o número", 1198, {
    peso: 500,
    tamanho: 27,
    cor: COR.suave,
  });
  centralizar(ctx, "deste certificado. O crédito é pessoal.", 1234, { peso: 500, tamanho: 27, cor: COR.suave });
}
