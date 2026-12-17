/**
 * Contato PROVISÓRIO do "Fale com a Manto" e da denúncia (feature 386, FR-050 e FR-056): o e-mail
 * que a Manto já dá à cliente no rodapé do orçamento. O canal definitivo é decisão do dono
 * (`specs/386-app-celular/pendencias-do-dono.md` §2.4). A tela de escolha da casca tem o mesmo
 * endereço em `mobile/src/destinos.ts`: trocar é trocar nos dois.
 */
export const EMAIL_DE_CONTATO = "contato@mantoproducoes.com.br";

function mailto(assunto: string, corpo?: string): string {
  const partes = [`subject=${encodeURIComponent(assunto)}`];
  if (corpo) partes.push(`body=${encodeURIComponent(corpo)}`);
  return `mailto:${EMAIL_DE_CONTATO}?${partes.join("&")}`;
}

export const MAILTO_CONTATO = mailto("Fale com a Manto");

/** O Google exige um caminho de denúncia dentro do app: o mesmo contato, com o assunto preenchido. */
export const MAILTO_DENUNCIA = mailto(
  "Denúncia de conteúdo ou pessoa",
  "Descreva o que aconteceu e onde.",
);
