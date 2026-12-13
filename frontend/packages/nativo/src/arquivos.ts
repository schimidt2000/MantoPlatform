/**
 * Entregar um arquivo à pessoa (feature 386).
 *
 * No navegador, é o download de sempre. Dentro do aplicativo de celular um `<a download>` não faz
 * nada (o WebView não tem pasta de downloads), então o arquivo é gravado no cache do aplicativo e
 * a folha de compartilhar do aparelho abre: Salvar em Arquivos, WhatsApp, e-mail, imprimir.
 */
import { noApp, temPlugin } from "./ambiente";

/** Nome que serve para um arquivo no cache do aparelho. */
function nomeSeguro(nome: string): string {
  const limpo = nome
    .replace(/[\\/:*?"<>|]/g, "_")
    .split("")
    .filter((letra) => letra.charCodeAt(0) >= 32)
    .join("")
    .trim();
  return (limpo || "arquivo").slice(-120);
}

function emBase64(arquivo: Blob): Promise<string> {
  return new Promise((resolver, rejeitar) => {
    const leitor = new FileReader();
    leitor.onerror = () => rejeitar(leitor.error ?? new Error("leitura do arquivo"));
    leitor.onload = () => {
      const texto = typeof leitor.result === "string" ? leitor.result : "";
      // `data:<tipo>;base64,<conteúdo>`: o plugin quer só o conteúdo.
      resolver(texto.slice(texto.indexOf(",") + 1));
    };
    leitor.readAsDataURL(arquivo);
  });
}

function baixarPeloNavegador(arquivo: Blob, nome: string): void {
  const url = URL.createObjectURL(arquivo);
  const link = document.createElement("a");
  link.href = url;
  link.download = nome;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

/**
 * Baixa o arquivo (navegador) ou abre a folha de compartilhar do aparelho (aplicativo).
 *
 * Fechar a folha sem escolher nada não é erro. Se o aplicativo instalado for antigo e não tiver
 * os plugins, cai no download comum.
 */
export async function baixarOuCompartilhar(arquivo: Blob, nome: string): Promise<void> {
  if (!noApp() || !temPlugin("Filesystem") || !temPlugin("Share")) {
    baixarPeloNavegador(arquivo, nome);
    return;
  }

  let endereco: string;
  try {
    const { Directory, Filesystem } = await import("@capacitor/filesystem");
    const gravado = await Filesystem.writeFile({
      path: `compartilhar/${nomeSeguro(nome)}`,
      data: await emBase64(arquivo),
      directory: Directory.Cache,
      recursive: true,
    });
    endereco = gravado.uri;
  } catch {
    baixarPeloNavegador(arquivo, nome);
    return;
  }

  try {
    const { Share } = await import("@capacitor/share");
    await Share.share({ files: [endereco], dialogTitle: nome });
  } catch {
    // A pessoa fechou a folha sem escolher: não há o que avisar.
  }
}

/** Nome de arquivo tirado do fim de um endereço. */
function nomeDoEndereco(endereco: string): string {
  try {
    const partes = new URL(endereco, window.location.href).pathname.split("/");
    return decodeURIComponent(partes[partes.length - 1] ?? "") || "arquivo";
  } catch {
    return "arquivo";
  }
}

/**
 * Busca um arquivo do sistema pelo endereço e o entrega. Devolve `false` se não conseguiu buscar,
 * para quem chamou decidir o que fazer.
 */
export async function entregarDoEndereco(endereco: string, nome?: string): Promise<boolean> {
  try {
    const resposta = await fetch(endereco, { credentials: "same-origin" });
    if (!resposta.ok) return false;
    await baixarOuCompartilhar(await resposta.blob(), nome || nomeDoEndereco(endereco));
    return true;
  } catch {
    return false;
  }
}
