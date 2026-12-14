// Host do site que a casca abre (decisão C3 do plano do Mac; contracts/api.md §4).
//
// Uma função só, usada pelo `capacitor.config.ts` (allowNavigation) e pelo `vite.config.ts` (o host
// que vai dentro do pacote da casca): as duas leituras nunca divergem. É CommonJS de propósito: a
// CLI 9.2 do Capacitor transpila o `capacitor.config.ts` para CommonJS e o carrega com `require`
// (cli/dist/util/node.js, requireTS), e este arquivo precisa ser carregável por ali.
//
// Ordem: a variável de ambiente `MANTO_HOST`; na falta dela, a linha `MANTO_HOST=` de
// `mobile/.env.local` (o quickstart manda usar esse arquivo, e a CLI do Capacitor não lê `.env`);
// sem nenhum dos dois, produção. Para levar o host ao nativo use só `npm run sincronizar`.

const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const HOST_DE_PRODUCAO = 'app.mantoproducoes.com.br';

/** Valor de `MANTO_HOST=` no `.env.local` ao lado deste arquivo, ou `undefined`. */
function lerDoEnvLocal() {
  let texto;
  try {
    texto = readFileSync(join(__dirname, '.env.local'), 'utf8');
  } catch {
    return undefined;
  }
  let valor;
  for (const linha of texto.split(/\r?\n/)) {
    const achado = /^\s*(?:export\s+)?MANTO_HOST\s*=(.*)$/.exec(linha);
    // A última linha vence, como nos carregadores de .env.
    if (achado) valor = achado[1].trim().replace(/^(['"])(.*)\1$/, '$2');
  }
  return valor;
}

/**
 * Host puro (sem esquema, porta nem caminho) que entra no `allowNavigation` e no endereço do site.
 * Recusa com `throw` host com `:`, `/`, `*` ou espaço: o Capacitor compara só o host, e uma porta
 * ou um curinga fariam o site abrir fora do aplicativo ou liberar hosts demais.
 */
function resolverHost() {
  const doAmbiente = process.env.MANTO_HOST;
  const bruto = doAmbiente !== undefined && doAmbiente !== '' ? doAmbiente : lerDoEnvLocal();
  if (bruto === undefined || bruto === '') return HOST_DE_PRODUCAO;
  if (!/^[A-Za-z0-9.-]+$/.test(bruto)) {
    throw new Error(
      `MANTO_HOST inválido: "${bruto}". Use só o host (ex.: 10.0.2.2 ou 127.0.0.1), ` +
        'sem esquema, porta, caminho, curinga ou espaço.',
    );
  }
  return bruto.toLowerCase();
}

module.exports = { HOST_DE_PRODUCAO, resolverHost };
