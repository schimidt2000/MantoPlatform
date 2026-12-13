import { copiarTexto } from "@manto/ui";

/**
 * Copia um texto e devolve se a área de transferência aceitou (o navegador pode recusar).
 *
 * Toda cópia do ERP passa por aqui. O `copiarTexto` do `@manto/ui` tenta o navegador e, dentro do
 * aplicativo de celular, o aparelho (feature 386).
 */
export function copyToClipboard(text: string): Promise<boolean> {
  return copiarTexto(text);
}
