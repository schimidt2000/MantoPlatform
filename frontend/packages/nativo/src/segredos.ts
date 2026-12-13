/**
 * De onde saem os segredos da entrada direta (feature 386).
 *
 * O cofre do aparelho guarda **uma chave** que nunca muda, presa ao rosto ou à digital. Os segredos
 * que vão ao servidor saem dela: `segredo = HMAC-SHA256(chave, sal)`. Os sais (o do segredo vigente
 * e o do próximo) ficam nas preferências comuns, porque sem a chave não servem para nada.
 *
 * Por que não guardar os próprios segredos no cofre: o servidor troca o segredo a cada entrada, e
 * no Android **gravar** no cofre preso à biometria pede o rosto ou a digital de novo. Seriam dois
 * pedidos por abertura. Assim é um só (a leitura da chave), e a troca só regrava os sais.
 *
 * O sal do próximo segredo é sorteado, não calculado: se alguém copiar o cofre, o segredo seguinte
 * do ladrão e o do dono saem diferentes, e é isso que deixa o servidor perceber a cópia.
 */

export interface Sais {
  /** Sal do segredo vigente. */
  a: string;
  /** Sal do próximo segredo. */
  n: string;
}

function emBase64Url(bytes: Uint8Array): string {
  let binario = "";
  for (const byte of bytes) binario += String.fromCharCode(byte);
  return btoa(binario).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

/** 32 bytes de acaso em base64url (43 caracteres): chave do cofre ou sal. */
export function acaso(): string {
  return emBase64Url(crypto.getRandomValues(new Uint8Array(32)));
}

/** O segredo que corresponde a um sal. Sempre 43 caracteres de base64url. */
export async function derivar(chave: string, sal: string): Promise<string> {
  const texto = new TextEncoder();
  const chaveDeAssinatura = await crypto.subtle.importKey(
    "raw",
    texto.encode(chave),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const assinatura = await crypto.subtle.sign("HMAC", chaveDeAssinatura, texto.encode(sal));
  return emBase64Url(new Uint8Array(assinatura));
}

/** Lê os sais guardados; `null` se faltam ou estão estragados. */
export function lerSais(texto: string | null): Sais | null {
  if (!texto) return null;
  try {
    const valor = JSON.parse(texto) as Partial<Sais> | null;
    if (valor && typeof valor.a === "string" && typeof valor.n === "string") {
      return { a: valor.a, n: valor.n };
    }
  } catch {
    // Texto que não é JSON conta como ausente.
  }
  return null;
}
