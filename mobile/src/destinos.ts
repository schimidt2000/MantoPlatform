/**
 * Endereços que a casca abre. O host vem do `vite.config.ts` (host.cjs): o mesmo que entra no
 * `allowNavigation`, então a casca nunca navega para um host que o aplicativo não libera.
 */

/** Lado do site, com os mesmos valores de `Preferences["manto.lado"]` (contracts/api.md §4). */
export type Lado = 'sistema' | 'portal';

const HOST = import.meta.env.VITE_MANTO_HOST;

/** Raiz do site: é ela que a conferência antes de navegar consulta (C10). */
export const ENDERECO_DO_SITE = `https://${HOST}/`;

/** Sistema e Portal no mesmo host (C2; `frontend/server.js`). */
export const ENDERECO_DO_LADO: Record<Lado, string> = {
  sistema: `https://${HOST}/`,
  portal: `https://${HOST}/portal/`,
};

/**
 * Política de privacidade (D14). Abre no navegador dentro do aplicativo, nunca na WebView: o host
 * está no `allowNavigation` e a página carregaria no lugar da casca, sem volta (C13).
 */
export const ENDERECO_DA_PRIVACIDADE = `https://${HOST}/portal/privacidade`;

/**
 * Contato PROVISÓRIO do "Fale com a Manto" e da denúncia (C14): o e-mail que a Manto já dá à cliente
 * no rodapé do orçamento. O canal definitivo é decisão do dono; trocar é trocar só aqui.
 */
export const EMAIL_DE_CONTATO = 'contato@mantoproducoes.com.br';

function mailto(assunto: string, corpo?: string): string {
  const partes = [`subject=${encodeURIComponent(assunto)}`];
  if (corpo) partes.push(`body=${encodeURIComponent(corpo)}`);
  return `mailto:${EMAIL_DE_CONTATO}?${partes.join('&')}`;
}

export const MAILTO_CONTATO = mailto('Contato pelo aplicativo');

/** Denúncia de conteúdo ou pessoa (FR-056): o mesmo contato, com assunto e corpo preenchidos. */
export const MAILTO_DENUNCIA = mailto('Denúncia pelo aplicativo', 'Descreva o que aconteceu e onde.');
