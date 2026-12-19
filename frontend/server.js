/**
 * Servidor estático único do monorepo `frontend/` (feature 186, US6; portal adicionado na 191).
 *
 * Substitui o `serve --single` anterior porque precisamos servir TRÊS SPAs a partir do mesmo
 * serviço Railway: `apps/internal/dist` (ERP, raiz), `apps/public/dist` (vitrine pública, sob
 * `/catalogo/*`) e `apps/portal/dist` (Portal do Artista, sob `/portal/*`). `serve --single` só
 * conhece um `index.html` de fallback — não dá para apontar três. `serve-handler` (biblioteca
 * por trás do `serve` que já rodava) é usado aqui de forma programática, uma vez por app, cada
 * um com seu próprio fallback de SPA — assim deep link/refresh funciona nos três (ex.:
 * `/portal/agenda` direto na barra de endereço).
 *
 * Requisições que começam com um prefixo montado são reescritas (prefixo removido de `req.url`)
 * antes de delegar ao `dist` correspondente — o prefixo só existe na URL pública, não na
 * estrutura de arquivos do build (o `base` do Vite cuida de gerar os links certos, ver
 * `apps/public/vite.config.ts` e `apps/portal/vite.config.ts`).
 *
 * ── Proxy reverso para o Flask (consolidação do React como interface primária) ────────────────
 * Este serviço agora é a ÚNICA porta de entrada da plataforma (`app.mantoproducoes.com.br`):
 * antes de qualquer SPA, as rotas que ainda pertencem ao backend são repassadas ao Flask. Os
 * filtros espelham os proxies de dev do Vite — o que funciona em `npm run dev:*` passa a
 * funcionar igual em produção, sem `VITE_API_BASE_URL` cross-origin e sem cookie de terceiro:
 *
 *   - `/api/*`              → API JSON (todas as chamadas do `@manto/api-client`)
 *   - `/uploads/*`          → mídia salva por `app/storage.py` (`assetUrl()` devolve esse path)
 *   - `/catalogo/midia/*`   → fotos públicas do catálogo (rota sem login, ver
 *                             `app/catalogo/importer.py:_rewrite_public_url`) — precisa vir ANTES
 *                             do mount `/catalogo`, senão a SPA pública engole a imagem
 *   - `/portal/photo/*`     → foto de figurino do portal (rota Jinja legada que checa a sessão do
 *                             talento; `GET /api/portal/events/<id>/figurino` devolve esse path) —
 *                             precisa vir ANTES do mount `/portal` pelo mesmo motivo
 *   - `/figurinos/<id>/print` → ficha de impressão, único Jinja que a SPA interna ainda linka.
 *                               Regex restrito ao sub-path: `/figurinos` puro é rota do React
 *                               Router (Banco de Figurinos) e um proxy amplo roubaria o deep link.
 */
import fs from "node:fs/promises";
import { readFileSync } from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";
import handler from "serve-handler";
import httpProxy from "http-proxy";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const INTERNAL_DIR = path.join(__dirname, "apps/internal/dist");
const PUBLIC_DIST = path.join(__dirname, "apps/public/dist");
const PORT = process.env.PORT || 3000;

/**
 * Normaliza a origem do Flask vinda de `BACKEND_URL`.
 *
 * Sem isto, um valor sem esquema (ex.: `mantoplatform.railway.internal`, que é como o painel do
 * Railway mostra o domínio privado) **derruba o processo**: `http-proxy` chama `requires-port`
 * com `protocol === null` e estoura `TypeError` de forma **síncrona**, dentro de `proxy.web` —
 * antes de qualquer callback de erro. O resultado em produção é o pior possível de diagnosticar:
 * a página abre normalmente e só as chamadas de API matam o servidor, uma a uma.
 *
 * O esquema é deduzido do host: rede privada do Railway, `localhost` e IP falam HTTP; o resto é
 * domínio público, que fala HTTPS.
 */
function resolveBackendUrl(raw) {
  const value = (raw ?? "").trim();
  if (!value) return "http://localhost:5000";

  let candidate = value;
  if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(candidate)) {
    const host = candidate.split("/")[0].split(":")[0];
    const isLocal =
      host === "localhost" || host.endsWith(".railway.internal") || /^[\d.]+$/.test(host);
    candidate = `${isLocal ? "http" : "https"}://${candidate}`;
    console.warn(
      `[server] BACKEND_URL="${value}" veio sem esquema — assumindo "${candidate}". ` +
        `Defina o esquema explicitamente na variável do serviço.`,
    );
  }

  try {
    const parsed = new URL(candidate);
    if (!parsed.hostname) throw new Error("sem host");
    return candidate.replace(/\/+$/, "");
  } catch {
    console.error(
      `[server] BACKEND_URL="${value}" é inválida — o proxy vai responder 502. ` +
        `Use algo como "https://<servico>.up.railway.app".`,
    );
    return null;
  }
}

/** Origem do Flask. Em produção, definir `BACKEND_URL` nas variáveis do serviço no Railway. */
const BACKEND_URL = resolveBackendUrl(process.env.BACKEND_URL);

/**
 * `changeOrigin: true` reescreve o `Host` para o do backend — mesmo ajuste dos três
 * `vite.config.ts`. Não é cosmético: com `BACKEND_URL` apontando para um domínio público do
 * Railway, preservar o `Host` original (`app.mantoproducoes.com.br`) faria o roteador de borda
 * devolver a requisição para ESTE serviço, em laço. `xfwd` envia os `X-Forwarded-*` para o Flask
 * enxergar o cliente original.
 */
const proxy = httpProxy.createProxyServer({ changeOrigin: true, xfwd: true });

/* ── Ciclo de vida da conexão com o Flask (incidente de 10/09/2026, hotfix 263b) ─────────────
 *
 * O Render matou este contêiner por memória duas vezes (08/09 11:11 e 10/09 22:06) com o
 * processo Node em 85 MB de RSS. Os outros 432 MB do limite de 512 MB eram `sock` do cgroup —
 * buffer de recepção TCP no kernel — em 142 sockets deste processo com o backend, e a memória
 * subia em escada a cada vídeo que alguém abria e abandonava: a aba Vídeos de `/3d/tags` com dez
 * players, a barra arrastada no celular, a página `/nfc/<code>` fechada no meio.
 *
 * Mecanismo, reproduzido e medido localmente antes do conserto (5 aborts = 5 sockets presos aos
 * 200 s, zero linha de log): o http-proxy 1.18.1 só solta o upstream em `req.on('aborted')`. Em
 * Node moderno o `req` de um GET é consumido e destruído assim que o corpo (vazio) termina — no
 * primeiro tick —, então, quando o cliente some no meio da RESPOSTA, nada mais dispara em `req`.
 * O `proxyRes.pipe(res)` vê `res` fechar, faz `unpipe` e PAUSA `proxyRes`; pausado, o Node para
 * de ler o socket do Flask, o kernel enche a fila de recepção (até 6 MB) e ninguém a esvazia: o
 * socket fica em CLOSE_WAIT com os dados dentro até o processo morrer. Em rota normal o
 * `proxyTimeout` de 180 s (inatividade) limpava; em mídia, que tinha prazo 0, era para sempre.
 *
 * O único sinal confiável é `res 'close'` com `writableFinished === false`. Dois ganchos:
 *  - aqui, `proxyReq.destroy()` derruba a conexão com o Flask — cobre também o cliente que some
 *    DEPOIS de mandar o corpo inteiro e ANTES de o Flask responder, quando ainda não há `proxyRes`;
 *  - no handler do servidor, `res.on('pipe')` destrói QUALQUER origem pipada em `res`: o
 *    `proxyRes` do Flask e o `ReadStream` do serve-handler (27 descritores de `index.html` presos
 *    no mesmo incidente, mesmo padrão).
 * `destroy()` é idempotente: quando o `'aborted'` nativo também dispara (upload interrompido), a
 * segunda chamada é inofensiva. Um upload interrompido continua sendo tratado pelo http-proxy
 * como ECONNRESET, não como 502 — o `badGateway` abaixo não é chamado nesse caso.
 *
 * NÃO usar `req.on('close')` para isso: em Node ≥ 16 ele sai quando o CORPO termina de ser lido,
 * e mataria toda requisição no começo da resposta. NÃO confiar em `req.on('aborted')`: está
 * deprecado e é mudo depois de o corpo chegar inteiro.
 */
let clientesQueSumiram = 0;

/**
 * IP do cliente para o Flask (feature 310, R8). O Node é o único caminho público de `/api`; o
 * último item do `X-Forwarded-For` que ele recebe é o IP que a borda do Render viu conectar. Sem
 * isto o Flask enxergava o IP da infraestrutura e o limite "20 reservas por minuto" valia para a
 * loja INTEIRA (e o de login, para a empresa inteira). O cabeçalho que o cliente mandar com o
 * mesmo nome é sobrescrito aqui. Precisa ser lido ANTES de `proxy.web`: com `xfwd`, o http-proxy
 * acrescenta ao `X-Forwarded-For` o endereço do socket (a borda do Render) antes do `proxyReq`, e
 * o último item passava a ser a infraestrutura de novo. O Flask só aceita o IP junto com `X-Manto-Proxy-Secret` igual a
 * `MANTO_PROXY_SECRET` (mesmo valor nos dois serviços): o backend também tem URL pública.
 */
function ipDoCliente(req) {
  const xff = String(req.headers["x-forwarded-for"] ?? "")
    .split(",")
    .map((parte) => parte.trim())
    .filter(Boolean);
  return xff.length ? xff[xff.length - 1] : req.socket?.remoteAddress ?? "";
}

/**
 * O que não vai para o log: o segredo do aviso de pagamento (feature 310, R-13) e o termo da busca
 * geral (feature 395: quem busca digita nome, telefone e CPF de cliente).
 */
function mascararUrl(url) {
  return String(url ?? "")
    .replace(/(\/webhooks\/infinitepay\/)[^/?#\s]+/g, "$1***")
    .replace(/(\/api\/busca)\?[^#\s]*/g, "$1?***");
}

const SEGREDO_DO_PROXY = (process.env.MANTO_PROXY_SECRET ?? "").trim();

proxy.on("proxyReq", (proxyReq, req, res) => {
  const ip = req.mantoClientIp;
  if (ip) proxyReq.setHeader("X-Manto-Client-Ip", ip);
  if (SEGREDO_DO_PROXY) proxyReq.setHeader("X-Manto-Proxy-Secret", SEGREDO_DO_PROXY);
  else proxyReq.removeHeader("X-Manto-Proxy-Secret");

  const soltar = () => {
    if (res.writableFinished) return;
    clientesQueSumiram += 1;
    proxyReq.destroy();
  };
  if (res.destroyed) soltar();
  else res.once("close", soltar);

  // O caminho inverso: quando é o FLASK que some antes de terminar (prazo de inatividade, worker
  // reciclado, deploy no meio de um download), o http-proxy destrói o `proxyRes` sem `end`, o
  // pipe nunca chama `res.end()` e o cliente fica MUDO — sem EOF nem erro, o player não refaz o
  // `Range` e a aba fica travada. Derrubar `res` é o sinal que falta. `writableEnded`, e não
  // `writableFinished`: resposta que o pipe já encerrou e ainda drena para um cliente lento não
  // pode ser derrubada (o Flask fecha a conexão logo depois do último byte — `connection: close`).
  proxyReq.once("close", () => {
    if (!res.writableEnded && !res.destroyed) res.destroy();
  });
});

const SPA_REWRITE = [{ source: "**", destination: "/index.html" }];

/**
 * Cache do navegador — o contrato padrão de SPA com assets versionados por hash.
 *
 * Sem isto o `serve-handler` não manda `Cache-Control` nenhum, e aí o navegador aplica cache
 * heurístico em cima do `Last-Modified`: **o `index.html` fica guardado** e continua apontando
 * para o bundle da versão anterior. O deploy sobe, a verificação em produção passa (o servidor
 * já entrega o arquivo novo) e mesmo assim o usuário segue rodando o JavaScript velho até dar
 * um refresh forçado. Foi assim que uma tela do catálogo apareceu sem um botão que já estava
 * publicado havia horas.
 *
 * - `index.html` (e qualquer HTML): `no-cache` = pode guardar, mas **revalida sempre** antes de
 *   usar. O arquivo tem menos de 1 KB e vira 304 quando nada mudou.
 * - `assets/*`: o nome já carrega o hash do conteúdo, então mudou o conteúdo = mudou a URL.
 *   Pode ser `immutable` por um ano com segurança.
 *
 * A regra de `assets` vem DEPOIS de propósito: o `serve-handler` percorre a lista inteira e a
 * última que casar vence.
 */
const CACHE_HEADERS = [
  { source: "**", headers: [{ key: "Cache-Control", value: "no-cache" }] },
  {
    source: "assets/**",
    headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }],
  },
];

/**
 * Opções do `serve-handler` compartilhadas pelos três apps.
 *
 * NÃO ligar `etag: true` sem tratar o 304: o serve-handler 6.1.7 abre o `ReadStream` do arquivo
 * ANTES de comparar o ETag e, no caminho 304, responde sem `pipe` e sem `destroy` — o gancho de
 * `res 'pipe'` do handler (hotfix 263b) não alcança esse stream, e cada 304 vazaria um descritor.
 * Com `etag` desligado (o padrão) o caminho não existe; o cache é por `Cache-Control` acima.
 */
const SERVE_OPTIONS = { rewrites: SPA_REWRITE, cleanUrls: false, headers: CACHE_HEADERS };

/** Apps montados sob um prefixo de URL, avaliados na ordem antes do app da raiz. */
const MOUNTED_APPS = [
  { prefix: "/catalogo", dir: PUBLIC_DIST },
  { prefix: "/portal", dir: path.join(__dirname, "apps/portal/dist") },
];

/**
 * Hosts dedicados ao Portal do Artista, onde a raiz é o portal e não o ERP interno.
 *
 * Sem isto, apontar `portal.mantoproducoes.com.br` para este serviço entrega
 * `apps/internal/dist` — o talento cairia na tela de login do staff. Espelha o
 * `portal_domain_routing` que o Flask já tinha para o mesmo host.
 */
const PORTAL_HOSTS = new Set(
  (process.env.PORTAL_HOSTS ?? "portal.mantoproducoes.com.br")
    .split(",")
    .map((host) => host.trim().toLowerCase())
    .filter(Boolean),
);

/**
 * Hosts dedicados à Loja de Interações Virtuais, onde a raiz é a campanha (feature 224d).
 *
 * `alo.mantoproducoes.com.br/<slug>` é o endereço que vai em story e link de bio — sem isto a
 * família teria que digitar `app.mantoproducoes.com.br/catalogo/v/<slug>`, que além de feio
 * expõe o ERP. Mesmo arranjo de `PORTAL_HOSTS`: um redirect que leva o caminho para dentro do
 * mount da SPA pública.
 */
const ALO_HOSTS = new Set(
  (process.env.ALO_HOSTS ?? "alo.mantoproducoes.com.br")
    .split(",")
    .map((host) => host.trim().toLowerCase())
    .filter(Boolean),
);

/**
 * Prefixos repassados ao Flask, avaliados antes de qualquer SPA.
 *
 * `/google` é o par connect/callback do OAuth do Google Calendar
 * (`app/calendar/routes.py`). Não é mídia nem API, mas precisa estar aqui: o `redirect_uri`
 * registrado no Google Console é um endereço fixo e, apontando para este domínio, o browser
 * volta do consentimento direto no fallback de SPA — a reconexão da agenda quebraria em
 * silêncio. Não há rota `/google` no React Router, então não sombreia nada.
 *
 * SUPERFÍCIES PÚBLICAS POR LINK (Jinja, sem login) — os links já distribuídos apontam para
 * este domínio e, sem estas entradas, caíam no fallback do ERP interno, que PEDE LOGIN:
 *   - `/avaliar/*`  avaliação da cliente por token (`feedback_bp`)
 *   - `/static/*`   CSS/JS que essas páginas Jinja referenciam (os bundles Vite usam
 *                   `/assets`, então não há colisão)
 * Nenhum desses prefixos existe como rota nos três React Routers (`/formularios` do ERP é
 * outra rota — o público é só `/f/*`).
 *
 * `/cadastro/*` SAIU desta lista: o formulário Jinja foi aposentado e o endereço agora é servido
 * pelo bundle da vitrine (ver CADASTRO_PREFIX). O que continua no Flask é só `/api/cadastro/*`.
 *
 * `/f/*` NÃO vai para o Flask: é o endereço canônico dos formulários públicos — impresso em
 * bio/integrações — e o formulário atual é o REACT da vitrine (`/catalogo/f/*`). Ver
 * PUBLIC_FORM_PREFIX abaixo: redirect 302 preservando caminho e query, para o link antigo
 * continuar sendo o único divulgado e sempre abrir o formulário novo (o Jinja de
 * `formularios_bp` fica aposentado como superfície).
 */
const BACKEND_PREFIXES = [
  "/api",
  "/uploads",
  "/catalogo/midia",
  // Miniatura da prévia de link (`app/catalogo/routes.py:og_image`). Mesmo motivo do `/midia`:
  // precisa vir ANTES do mount `/catalogo`, senão a SPA pública engole a imagem.
  "/catalogo/og",
  "/portal/photo",
  "/google",
  "/avaliar",
  "/static",
];

/** Endereço canônico curto dos formulários públicos → SPA pública sob /catalogo. */
const PUBLIC_FORM_PREFIX = "/f";

/**
 * Cadastro público de talento: URL curta na raiz do domínio, servida pelo bundle da vitrine.
 *
 * É o endereço divulgado para as artistas (`app.mantoproducoes.com.br/cadastro` e, pelo host
 * dedicado, `portal.mantoproducoes.com.br/cadastro`) e já estava em circulação apontando para o
 * formulário Jinja, agora aposentado. `/catalogo/cadastro` não serve como endereço público:
 * `/catalogo` é a vitrine de personagens, não o lugar onde alguém se candidata.
 *
 * Redirect não resolveria — a barra de endereço passaria a mostrar `/catalogo/cadastro`, que é
 * justamente o que se quer evitar. Então serve o bundle SEM reescrever `req.url`: o
 * `serve-handler` não acha `/cadastro` no `dist` e cai no fallback de SPA, e o roteador do bundle
 * detecta a URL para rodar sem o `basename` de `/catalogo` (`apps/public/src/App.tsx`).
 *
 * O HTML continua referenciando os assets em `/catalogo/assets/*` (o `base` do Vite), servidos
 * pelo mount de `/catalogo` — por isso esse mount precisa seguir alcançável nos dois hosts.
 */
const CADASTRO_PREFIX = "/cadastro";

/**
 * Página pública das tags NFC das peças 3D (feature 255): `/nfc/<code>` na raiz do domínio.
 *
 * MESMO mecanismo do `/cadastro` (servir o bundle da vitrine SEM reescrever `req.url`), mas com
 * uma restrição mais dura que a dele: esta URL está GRAVADA em tags NFC físicas dentro das
 * luminárias entregues às clientes — é imutável e eterna. Nunca renomear este prefixo; todo o
 * conteúdo da página evolui no servidor (`/api/nfc/<code>`), nunca na URL.
 */
const NFC_PREFIX = "/nfc";

/**
 * Política de privacidade do atendimento (feature 354): `/privacidade` na raiz do domínio, pelo
 * mesmo arranjo do `/cadastro` (bundle da vitrine sem reescrever `req.url`).
 *
 * A URL está gravada no cadastro do app "Manto Plataforma" na Meta, que só recebe mensagem de
 * verdade com a política publicada. Renomear o prefixo despublica o CRM sem sintoma aqui.
 */
const PRIVACIDADE_PREFIX = "/privacidade";

/** Rotas Jinja remanescentes, casadas por regex para não sombrear rotas do React Router. */
const BACKEND_PATTERNS = [
  /^\/figurinos\/\d+\/print(?:[/?]|$)/,
  // Impressão de todas as fichas de um evento (1 folha por personagem).
  /^\/figurinos\/print-event\/\d+(?:[/?]|$)/,
];

/* ── Prévia de link (Open Graph) das páginas do catálogo ─────────────────────────────────────
 *
 * O link que a equipe manda no WhatsApp é `/catalogo/<slug>` (produto) ou
 * `/catalogo/categoria/<slug>` (tema) — rotas da SPA pública. O WhatsApp (como todo crawler de
 * prévia) NÃO executa JavaScript: ele lê o HTML cru e para por aí. Servido do jeito padrão,
 * esse HTML é o `index.html` do bundle, igual para todas as páginas e sem nenhuma meta tag de
 * Open Graph — resultado: link cinza, sem miniatura e com o título genérico "Manto Produções".
 * Era a rota Jinja `/catalogo/<slug>` que gerava a prévia antes; ela continua existindo no
 * Flask, mas deixou de ser alcançável quando este servidor passou a montar a SPA pública nesse
 * mesmo endereço (feature 186, US6).
 *
 * Então a prévia volta a nascer no servidor: para uma navegação de página de produto ou de tema,
 * buscamos os dados na API do Flask e injetamos `<title>` + Open Graph no `<head>` do
 * `index.html` antes de responder. O bundle segue idêntico — a SPA assume normalmente no
 * navegador de gente de verdade, e o crawler já tem tudo que precisa no HTML inicial.
 *
 * Os dois tipos de página compartilham TODO o fluxo (cache, escape, injeção); a única coisa que
 * varia é qual endpoint responde e como ler o payload — isso mora em `OG_SOURCES`.
 *
 * A `og:image` aponta para `/catalogo/og/...` (miniatura reencodada, ver
 * `app/catalogo/og_ops.py`), nunca para a foto original: arquivo grande faz o WhatsApp entregar
 * o link sem imagem nenhuma.
 */

/** TTL do cache de metadados em memória — catálogo muda pouco; evita 1 request ao Flask por acesso. */
const OG_CACHE_TTL_MS = 5 * 60 * 1000;

/** Teto de entradas do cache, só para o mapa não crescer sem limite em pico de acesso. */
const OG_CACHE_MAX = 500;

/**
 * Timeout da chamada de metadados. Mais folgado que uma leitura JSON simples porque `?og=1` faz
 * o Flask resolver a miniatura (download + reencode) na primeira vez — o custo é pago aqui, uma
 * vez, em vez de ficar pendurado na requisição que o crawler faz à imagem.
 */
const OG_FETCH_TIMEOUT_MS = 8000;

/**
 * Primeiros segmentos de `/catalogo/*` que NÃO são slug de item — são outras telas da SPA.
 * Espelha `apps/public/src/App.tsx`; um nome a mais aqui só custa uma prévia genérica, um a
 * menos custa uma ida inútil à API (que responde 404 e cai no mesmo fallback).
 */
const OG_RESERVED_SEGMENTS = new Set([
  "categorias",
  "categoria",
  "lista-desejos",
  "cadastro",
  "f",
  "avaliar",
  "v",
  "midia",
  "og",
  "assets",
  "index.html",
  "favicon.ico",
]);

/** `"<tipo>:<slug>"` → `{ expires, meta }`. `meta === null` memoriza o 404 e evita martelar o Flask. */
const ogCache = new Map();

/** `index.html` do bundle público, lido uma vez por processo (deploy reinicia o processo). */
let publicIndexHtml = null;

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

/** Descrição do item em texto puro e truncada — `short_description_html` vem do WordPress. */
function plainDescription(html, maxLength = 200) {
  const text = String(html ?? "")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&#(\d+);/g, (_, code) => String.fromCharCode(Number(code)))
    .replace(/&quot;/gi, '"')
    .replace(/&#39;|&apos;/gi, "'")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&amp;/gi, "&")
    .replace(/\s+/g, " ")
    .trim();
  return text.length > maxLength ? `${text.slice(0, maxLength - 1)}…` : text;
}

/**
 * Página do catálogo que merece prévia: `{ kind, slug }`, ou `null` para qualquer outra URL.
 *
 * `kind` é a chave de `OG_SOURCES` — quem adiciona um tipo de página novo mexe só nos dois.
 */
/**
 * User-agents de robô de prévia de link — os que leem `og:*` e desenham o cartãozinho.
 *
 * `facebookexternalhit` cobre o WhatsApp em boa parte dos casos (a prévia do WhatsApp nasce na
 * infraestrutura da Meta), mas o app também busca com o próprio `WhatsApp/...`, então os dois
 * estão na lista. Um robô fora da lista só perde a miniatura — nunca quebra a página.
 */
const PREVIEW_CRAWLER_UA =
  /facebookexternalhit|whatsapp|twitterbot|slackbot|telegrambot|linkedinbot|discordbot|pinterest|skypeuripreview|googlebot|bingbot|embedly|redditbot|vkshare|applebot/i;

/** `true` quando a requisição veio de um robô de prévia de link. */
function isPreviewCrawler(userAgent) {
  return PREVIEW_CRAWLER_UA.test(String(userAgent ?? ""));
}

function catalogOgTarget(url) {
  const [pathname] = url.split("?");
  // Loja de conversas (feature 304): `/catalogo/v` e `/catalogo/v/<slug>` — para onde `alo.*`
  // redireciona. Prévia FIXA da estação, sem ida à API: a capa da campanha é a foto original
  // (pesada demais para o WhatsApp, ver o comentário de `OG_SOURCES`) e o título da loja já diz
  // tudo. A página do pedido fica de fora: é link particular de uma família, não de divulgação.
  if (pathname === "/catalogo/v" || pathname === "/catalogo/v/") {
    return { kind: "loja", slug: "/catalogo/v" };
  }
  if (pathname.startsWith("/catalogo/v/") && !pathname.startsWith("/catalogo/v/pedido/")) {
    const slug = decodeURIComponent(pathname.slice("/catalogo/v/".length).replace(/\/$/, ""));
    return slug && !slug.includes("/") && !slug.includes(".")
      ? { kind: "loja", slug: `/catalogo/v/${encodeURIComponent(slug)}` }
      : null;
  }
  if (!pathname.startsWith("/catalogo/")) return null;
  const segments = pathname.slice("/catalogo/".length).split("/").filter(Boolean);

  // O ponto no nome denuncia arquivo do bundle (`index.html`, `favicon.ico`), não slug.
  const isSlug = (value) => Boolean(value) && !value.includes(".");

  if (segments.length === 1) {
    const slug = decodeURIComponent(segments[0]);
    if (!isSlug(slug) || OG_RESERVED_SEGMENTS.has(slug)) return null;
    return { kind: "item", slug };
  }
  // Página de TEMA (a seção do catálogo, `CategoryDetailPage`): dois segmentos, o 1º fixo.
  if (segments.length === 2 && segments[0] === "categoria") {
    const slug = decodeURIComponent(segments[1]);
    return isSlug(slug) ? { kind: "categoria", slug } : null;
  }
  return null;
}

/**
 * O que muda de um tipo de página para o outro: endpoint da API, endereço público, endereço da
 * miniatura e como extrair título/descrição/imagem do payload. Tudo o mais (cache, escape,
 * injeção no `<head>`, fallback para a SPA) é comum aos dois.
 */
const OG_SOURCES = {
  item: {
    apiPath: (slug) => `/api/catalogo/${encodeURIComponent(slug)}`,
    pagePath: (slug) => `/catalogo/${encodeURIComponent(slug)}`,
    imagePath: (slug) => `/catalogo/og/${encodeURIComponent(slug)}.jpg`,
    toMeta: (payload) => ({
      title: payload.name,
      description:
        plainDescription(payload.description_html) ||
        `${payload.name} — personagem do catálogo da Manto Produções.`,
      hasImage: Array.isArray(payload.images) && payload.images.length > 0,
      imageSize: payload.og_image ?? null,
    }),
  },
  categoria: {
    apiPath: (slug) => `/api/catalogo/categoria/${encodeURIComponent(slug)}`,
    pagePath: (slug) => `/catalogo/categoria/${encodeURIComponent(slug)}`,
    imagePath: (slug) => `/catalogo/og/categoria/${encodeURIComponent(slug)}.jpg`,
    toMeta: (payload) => {
      const items = Array.isArray(payload.items) ? payload.items : [];
      const name = payload.category?.name ?? "";
      return {
        title: name,
        // Espelha o subtítulo da própria página ("N personagens nesta seção"), para a prévia
        // dizer a mesma coisa que a pessoa vê ao abrir o link.
        description: `${items.length} ${items.length === 1 ? "personagem" : "personagens"} no tema ${name} — catálogo da Manto Produções.`,
        // A capa do tema é a do primeiro item, mesma regra do card da grade de categorias.
        hasImage: Boolean(items[0]?.cover_image_url),
        imageSize: payload.og_image ?? null,
      };
    },
  },
  // Loja de conversas (feature 304). `slug` aqui é o caminho inteiro da página; a imagem é a arte
  // horizontal da estação, já em 1200×630 e ~140 KB, servida do próprio bundle público
  // (`apps/public/public/loja/`). Trocar de estação = trocar a imagem e estes textos, junto com
  // `apps/public/src/lib/lojaTema.ts`.
  //
  // 372: a loja está entre uma edição e outra. A arte do Natal (`og-natal.jpg`) diz "Reservas
  // abertas" e "Agende esse momento", então a prévia sai sem imagem até a próxima edição ter a
  // dela — o arquivo fica no bundle e `imagePath` continua apontando para ele.
  loja: {
    staticMeta: {
      title: "Alô: novas datas em breve",
      description:
        "A chamada de vídeo com personagens da Manto Produções. A edição de Natal terminou; o próximo tema e a próxima data saem no Instagram @mantoproducoes.",
      hasImage: false,
      imageSize: null,
    },
    pagePath: (slug) => slug,
    imagePath: () => "/catalogo/loja/og-natal.jpg",
  },
};

/** Origem pública desta requisição — a `og:image`/`og:url` precisam ser absolutas. */
function requestOrigin(req) {
  const host = (req.headers["x-forwarded-host"] ?? req.headers.host ?? "").split(",")[0].trim();
  const forwardedProto = (req.headers["x-forwarded-proto"] ?? "").split(",")[0].trim();
  const isLocal = /^(localhost|127\.0\.0\.1)(:|$)/.test(host);
  const proto = forwardedProto || (isLocal ? "http" : "https");
  return `${proto}://${host}`;
}

/** Metadados da página pela API do Flask, com cache curto. `null` = inexistente/inativa. */
async function fetchOgMeta(target) {
  if (OG_SOURCES[target.kind].staticMeta) return OG_SOURCES[target.kind].staticMeta;
  const key = `${target.kind}:${target.slug}`;
  const cached = ogCache.get(key);
  if (cached && cached.expires > Date.now()) return cached.meta;

  const source = OG_SOURCES[target.kind];
  let meta = null;
  if (BACKEND_URL) {
    // `?og=1` pede ao Flask as dimensões reais da miniatura (e, de quebra, aquece o cache dela).
    const response = await fetch(`${BACKEND_URL}${source.apiPath(target.slug)}?og=1`, {
      headers: { accept: "application/json" },
      signal: AbortSignal.timeout(OG_FETCH_TIMEOUT_MS),
    });
    if (response.ok) {
      meta = source.toMeta(await response.json());
    } else if (response.status !== 404) {
      // 5xx é indisponibilidade momentânea: não vale cachear como "não existe".
      throw new Error(`API respondeu ${response.status}`);
    }
  }

  if (ogCache.size >= OG_CACHE_MAX) ogCache.clear();
  ogCache.set(key, { expires: Date.now() + OG_CACHE_TTL_MS, meta });
  return meta;
}

/** Bloco `og:image` + `twitter` — só as dimensões variam entre ter e não ter cache da miniatura. */
function imageTags(imageUrl, imageSize, alt) {
  if (!imageUrl) return [`<meta name="twitter:card" content="summary" />`];
  return [
    `<meta property="og:image" content="${escapeHtml(imageUrl)}" />`,
    `<meta property="og:image:secure_url" content="${escapeHtml(imageUrl)}" />`,
    `<meta property="og:image:type" content="image/jpeg" />`,
    // Sem width/height o crawler baixa e decodifica a imagem inteira antes de decidir entre card
    // grande e miniatura quadrada — e às vezes desiste antes, entregando o link sem imagem.
    ...(imageSize
      ? [
          `<meta property="og:image:width" content="${escapeHtml(imageSize.width)}" />`,
          `<meta property="og:image:height" content="${escapeHtml(imageSize.height)}" />`,
        ]
      : []),
    `<meta property="og:image:alt" content="${escapeHtml(alt)}" />`,
    `<meta name="twitter:card" content="summary_large_image" />`,
    `<meta name="twitter:image" content="${escapeHtml(imageUrl)}" />`,
  ];
}

/** `index.html` do bundle público com `<title>` e Open Graph da página injetados no `<head>`. */
function renderOgHtml(template, target, meta, origin) {
  const source = OG_SOURCES[target.kind];
  const pageUrl = `${origin}${source.pagePath(target.slug)}`;
  const imageUrl = meta.hasImage ? `${origin}${source.imagePath(target.slug)}` : null;

  const tags = [
    `<title>${escapeHtml(`${meta.title} — Manto Produções`)}</title>`,
    `<meta name="description" content="${escapeHtml(meta.description)}" />`,
    // O template traz `noindex, nofollow`, e crawler de prévia do stack do Facebook (que é o do
    // WhatsApp) pode recusar montar o card com `nofollow`. Segue fora do índice, mas com a
    // prévia grande liberada. A tag original é removida abaixo para não ficarem duas.
    `<meta name="robots" content="noindex, follow, max-image-preview:large" />`,
    `<meta property="og:type" content="website" />`,
    `<meta property="og:site_name" content="Manto Produções" />`,
    `<meta property="og:locale" content="pt_BR" />`,
    `<meta property="og:title" content="${escapeHtml(meta.title)}" />`,
    `<meta property="og:description" content="${escapeHtml(meta.description)}" />`,
    `<meta property="og:url" content="${escapeHtml(pageUrl)}" />`,
    ...imageTags(imageUrl, meta.imageSize, meta.title),
    `<meta name="twitter:title" content="${escapeHtml(meta.title)}" />`,
    `<meta name="twitter:description" content="${escapeHtml(meta.description)}" />`,
  ].join("\n    ");

  // `String.replace` com literal não avisa quando não casa: sem esta checagem, um build que
  // mude o `<head>` faria a prévia voltar a ser genérica em silêncio, sem log nenhum.
  if (!template.includes("</head>")) {
    throw new Error("index.html do bundle público sem </head> — prévia não injetada");
  }
  // O `<title>` do template sai fora para não ficarem dois — alguns crawlers leem o primeiro.
  return template
    .replace(/<title>.*?<\/title>\s*/is, "")
    .replace(/<meta\s+name=["']robots["'][^>]*>\s*/i, "")
    .replace("</head>", `  ${tags}\n  </head>`);
}

/**
 * Responde a página com a prévia embutida. Qualquer falha (Flask fora do ar, timeout, slug
 * inexistente) cai no fluxo normal de SPA: pior prévia, nunca página quebrada.
 */
async function serveOgHtml(req, res, target, fallback) {
  try {
    const [meta, template] = await Promise.all([
      fetchOgMeta(target),
      publicIndexHtml ??
        fs.readFile(path.join(PUBLIC_DIST, "index.html"), "utf8").then((html) => {
          publicIndexHtml = html;
          return html;
        }),
    ]);
    if (!meta) return fallback();

    const body = Buffer.from(renderOgHtml(template, target, meta, requestOrigin(req)), "utf8");
    res.statusCode = 200;
    res.setHeader("content-type", "text/html; charset=utf-8");
    res.setHeader("cache-control", "no-cache");
    res.setHeader("content-length", body.byteLength);
    res.end(body);
  } catch (err) {
    console.error(`[og] ${req.url}: ${err.message}`);
    fallback();
  }
}

/** True se a URL pertence ao prefixo montado (exato, com `/` ou com query). */
function matchesPrefix(url, prefix) {
  return url === prefix || url.startsWith(`${prefix}/`) || url.startsWith(`${prefix}?`);
}

/* ── Prazo do proxy (incidente 26/08/2026; mídia revista no hotfix 263b, 11/09/2026) ───────
 *
 * O proxy nascia sem `proxyTimeout`: uma requisição presa no Flask segurava a conexão daqui
 * para sempre, e o usuário ficava com a ampulheta eterna. Agora há prazo — MAIOR para mídia,
 * que legitimamente leva minutos (vídeo de centenas de MB em 4G) e não pode ser cortada no meio.
 * O prazo é folgado de propósito: existe requisição pesada legítima (PDF, exportação, fan-out
 * para o Google Calendar), e cortar cedo trocaria um problema raro por um frequente.
 *
 * O que o prazo mede — e isto importa: `proxyTimeout` vira `proxyReq.setTimeout`, que é o
 * timeout de INATIVIDADE do socket com o Flask (rearmado a cada byte lido ou escrito), não a
 * duração total da requisição. Transferência que flui, por mais lenta que seja, nunca o dispara;
 * só dispara socket PARADO — cliente que sumiu sem avisar, vídeo pausado com o buffer cheio,
 * Flask que parou de responder. A isenção da mídia (prazo 0) nasceu lendo o prazo como duração
 * ("vídeo de centenas de MB leva minutos"), e a 297 estendeu a mesma leitura ao upload da tag;
 * foi esse zero que deixou os sockets de vídeo abandonados viverem para sempre (ver "Ciclo de
 * vida da conexão com o Flask"). Dez minutos parado é folga de sobra para celular trocando de
 * rede; abaixo de 120 s não seria. Vídeo pausado nem chega perto: medido no Chromium, o player
 * enche o buffer, para de ler e FECHA sozinho a conexão ociosa uns 15 s depois — ao dar play,
 * reabre com `Range` de onde parou. O prazo é rede de segurança para cliente que não faça isso, e
 * quando ele dispara o cliente é derrubado junto (gancho `proxyReq 'close'` acima), para o
 * player refazer o pedido em vez de ficar mudo.
 */
const PROXY_TIMEOUT_MS = 180_000;
const MEDIA_PROXY_TIMEOUT_MS = 600_000;

const MEDIA_PATTERNS = [
  /^\/uploads(?:[/?]|$)/,
  /^\/catalogo\/(?:midia|og)(?:[/?]|$)/,
  /^\/portal\/photo(?:[/?]|$)/,
  /\/(?:media|video|pdf)(?:[/?]|$)/,
  // Upload da entrega de tag NFC: SOBE arquivo de até 250 MB, e subida doméstica passa dos 180 s.
  // O padrão genérico acima isenta só o DOWNLOAD (a URL de leitura termina em `/media`); a rota de
  // envio termina em `/entregas` e herdava o prazo, então o proxy cortava o arquivo no meio.
  // O irmão da Loja Virtual (POST /api/virtuais/producao/<id>/video) já escapa, mas por
  // coincidência do nome — cai no `/video` do padrão genérico, não por regra pensada para upload.
  /^\/api\/3d\/nfc\/\d+\/entregas(?:[/?]|$)/,
];

/** True se a URL transporta arquivo — nestas vale o prazo de inatividade longo, nunca zero. */
function isMediaRequest(url) {
  return MEDIA_PATTERNS.some((pattern) => pattern.test(url));
}

/** True se a requisição é do backend Flask e não de um dos bundles SPA. */
function isBackendRequest(url) {
  return (
    BACKEND_PREFIXES.some((prefix) => matchesPrefix(url, prefix)) ||
    BACKEND_PATTERNS.some((pattern) => pattern.test(url))
  );
}

const server = http.createServer((req, res) => {
  // Ver "Ciclo de vida da conexão com o Flask": tudo que é `origem.pipe(res)` — o `proxyRes` do
  // Flask e o `ReadStream` do serve-handler — morre junto com `res` quando o cliente some antes
  // do fim. Sem isto o pipe só faz `unpipe`, pausa a origem e deixa socket/descritor abertos.
  res.on("pipe", (origem) => {
    const soltar = () => {
      if (!res.writableFinished) origem.destroy();
    };
    if (res.destroyed) soltar();
    else res.once("close", soltar);
  });

  // Regras de proxy para o backend Flask — antes dos SPAs, senão o fallback de `/catalogo` e
  // `/portal` devolveria `index.html` no lugar da mídia.
  if (req.url && isBackendRequest(req.url)) {
    /** Responde 502 sem derrubar o processo. `headersSent` cobre falha no meio do streaming. */
    const badGateway = (err) => {
      console.error(`[proxy] ${req.method} ${mascararUrl(req.url)} → ${BACKEND_URL}: ${err.message}`);
      if (res.headersSent) {
        res.destroy();
        return;
      }
      res.statusCode = 502;
      res.setHeader("content-type", "text/plain; charset=utf-8");
      res.end("Bad Gateway");
    };

    if (!BACKEND_URL) {
      badGateway(new Error("BACKEND_URL ausente ou inválida"));
      return;
    }
    // O try/catch não é decorativo: `proxy.web` estoura de forma SÍNCRONA para alvo malformado,
    // fora do callback de erro. Sem ele, a exceção sobe como uncaught e mata o servidor inteiro —
    // os três SPAs junto com o proxy.
    req.mantoClientIp = ipDoCliente(req);
    try {
      proxy.web(
        req,
        res,
        {
          target: BACKEND_URL,
          proxyTimeout: isMediaRequest(req.url) ? MEDIA_PROXY_TIMEOUT_MS : PROXY_TIMEOUT_MS,
        },
        badGateway,
      );
    } catch (err) {
      badGateway(err);
    }
    return;
  }

  // Cadastro público de talento na URL curta (ver CADASTRO_PREFIX). Precisa vir ANTES do bloco
  // de host do portal: sem isto, `portal.mantoproducoes.com.br/cadastro` seria empurrado para
  // `/portal/cadastro`, que não existe no bundle do Portal do Artista.
  if (req.url && matchesPrefix(req.url, CADASTRO_PREFIX)) {
    return handler(req, res, { public: PUBLIC_DIST, ...SERVE_OPTIONS });
  }

  // Página pública das tags NFC (ver NFC_PREFIX) — mesmo arranjo do cadastro: o bundle da
  // vitrine cai no fallback de SPA e o roteador detecta a superfície de raiz pela URL.
  if (req.url && matchesPrefix(req.url, NFC_PREFIX)) {
    return handler(req, res, { public: PUBLIC_DIST, ...SERVE_OPTIONS });
  }

  // Política de privacidade do atendimento (ver PRIVACIDADE_PREFIX) — mesmo arranjo do cadastro.
  // Antes do bloco do host do portal pelo mesmo motivo dele. No host da loja, `/privacidade`
  // segue indo para o aviso da loja (`/catalogo/v/privacidade`, bloco do ALO_HOSTS abaixo).
  if (
    req.url &&
    matchesPrefix(req.url, PRIVACIDADE_PREFIX) &&
    !ALO_HOSTS.has((req.headers.host ?? "").split(":")[0].toLowerCase())
  ) {
    return handler(req, res, { public: PUBLIC_DIST, ...SERVE_OPTIONS });
  }

  // Formulários públicos: o link curto `/f/<slug>` é o canônico (impresso em bio e
  // conectado em outros softwares) e abre o formulário React da vitrine. Redirect, não
  // reescrita: o bundle público usa `base`/`basename` = `/catalogo` e precisa ver o
  // prefixo na URL do browser. Query preservada (UTMs e afins).
  if (req.url && matchesPrefix(req.url, PUBLIC_FORM_PREFIX)) {
    res.statusCode = 302;
    res.setHeader("location", `/catalogo${req.url}`);
    res.end();
    return;
  }

  // Host dedicado ao portal: leva o caminho para dentro de `/portal` antes dos mounts.
  //
  // Precisa ser REDIRECT, não reescrita interna: o React Router do portal roda com
  // `basename="/portal/"` e lê a URL do browser. Reescrevendo só `req.url`, o bundle certo seria
  // servido mas o roteador não casaria nenhuma rota — tela em branco.
  //
  // E preserva o caminho: o link de redefinição de senha que sai por e-mail é
  // `<PORTAL_URL>/reset-password/<token>`; mandar tudo para `/portal/` descartaria o token.
  //
  // `/catalogo` é exceção junto com `/portal`: a página de cadastro servida acima carrega os
  // assets dela de `/catalogo/assets/*` (o `base` do bundle da vitrine). Sem a exceção, cada
  // asset viraria um 302 para `/portal/catalogo/assets/...` e a página abriria sem JavaScript.
  if (req.url && PORTAL_HOSTS.has((req.headers.host ?? "").split(":")[0].toLowerCase())) {
    if (!matchesPrefix(req.url, "/portal") && !matchesPrefix(req.url, "/catalogo")) {
      res.statusCode = 302;
      res.setHeader("location", `/portal${req.url === "/" ? "/" : req.url}`);
      res.end();
      return;
    }
  }

  // Host da Loja de Interações Virtuais: `alo.mantoproducoes.com.br/<slug>` vira
  // `/catalogo/v/<slug>`, `/pedido/<token>` vira `/catalogo/v/pedido/<token>`, e a **raiz vai
  // para a home da loja** (`/catalogo/v`).
  //
  // A raiz já apontou para `/catalogo/` — o catálogo de eventos —, e isso estava errado: quem
  // entra pelo endereço da loja de conversas recebia a grade de personagens para festa, que é
  // outro produto. Agora cai na vitrine das campanhas publicadas (feature 224e).
  //
  // Redirect pelo mesmo motivo do portal: o bundle público roda com `base`/`basename` =
  // `/catalogo` e lê a URL do browser — reescrever só `req.url` serviria o bundle certo com o
  // roteador sem casar rota nenhuma.
  if (req.url && ALO_HOSTS.has((req.headers.host ?? "").split(":")[0].toLowerCase())) {
    if (!matchesPrefix(req.url, "/catalogo")) {
      const alvo = req.url === "/" ? "/catalogo/v" : `/catalogo/v${req.url}`;
      res.statusCode = 302;
      res.setHeader("location", alvo);
      res.end();
      return;
    }
  }

  // Página de produto ou de tema da vitrine: HTML com Open Graph, para o link compartilhado no
  // WhatsApp abrir com miniatura e nome. Só navegação (GET/HEAD) — o resto segue o fluxo normal.
  //
  // A injeção só vale para CRAWLER. Gente de verdade não ganha nada com meta tag (a SPA monta a
  // página no browser) e pagaria caro por ela: em cache frio a resposta fica pendurada esperando
  // o Flask responder, e o catálogo é a porta de entrada do cliente. Quem não é crawler recebe o
  // bundle na hora, como sempre recebeu.
  const ogTarget =
    (req.method === "GET" || req.method === "HEAD") && isPreviewCrawler(req.headers["user-agent"])
      ? catalogOgTarget(req.url)
      : null;
  if (ogTarget) {
    const serveSpa = () => {
      req.url = req.url.slice("/catalogo".length) || "/";
      handler(req, res, { public: PUBLIC_DIST, ...SERVE_OPTIONS });
    };
    serveOgHtml(req, res, ogTarget, serveSpa);
    return;
  }

  // Fallback existente para os bundles SPA (público, portal, interno).
  for (const { prefix, dir } of MOUNTED_APPS) {
    if (req.url && matchesPrefix(req.url, prefix)) {
      req.url = req.url.slice(prefix.length) || "/";
      return handler(req, res, { public: dir, ...SERVE_OPTIONS });
    }
  }
  return handler(req, res, { public: INTERNAL_DIR, ...SERVE_OPTIONS });
});

/* ── Prazos do servidor HTTP de entrada (hotfix 263b) ────────────────────────────────────────
 *
 * `requestTimeout` é o prazo do Node para receber a REQUISIÇÃO INTEIRA (cabeçalhos + corpo) e
 * vale 5 min por padrão desde o Node 18: um upload de entrega NFC que leve mais que isso (250 MB
 * a 5 Mbps são ~7 min) recebia 408 no meio, por mais que o prazo do proxy estivesse isento — o
 * `proxyTimeout` só cuida do socket com o Flask, e este é o socket do CLIENTE. Trinta minutos
 * cobrem a pior subida doméstica plausível e continuam finitos; a defesa contra requisição lenta
 * maliciosa fica com o proxy do Render, que está na frente. `headersTimeout` fica explícito
 * porque precisa ser <= `requestTimeout`.
 */
server.requestTimeout = 30 * 60 * 1000;
server.headersTimeout = 60 * 1000;

/**
 * Sinal de vida a cada 5 min no log: conexões de entrada, clientes que sumiram no meio, RSS do
 * processo, recursos vivos por tipo e — no Linux — o `sock` e o total do cgroup, que é o número
 * que o gráfico de memória do Render mostra. É a linha que teria denunciado a escada de 29 h do
 * incidente de 10/09/2026 na primeira hora. Leitura que falhar (fora do Linux, sem cgroup v2) é
 * silenciosa; `unref()` para o timer não segurar o processo.
 */
function lerCgroup(arquivo) {
  try {
    return readFileSync(arquivo, "utf8");
  } catch {
    return null;
  }
}

function sinalDeVida() {
  const recursos = {};
  for (const tipo of process.getActiveResourcesInfo()) recursos[tipo] = (recursos[tipo] ?? 0) + 1;
  server.getConnections((err, conexoes) => {
    const memoria = [`rss=${Math.round(process.memoryUsage().rss / 1048576)}MB`];
    const atual = lerCgroup("/sys/fs/cgroup/memory.current");
    if (atual) memoria.push(`cgroup=${Math.round(Number(atual) / 1048576)}MB`);
    const sock = /^sock (\d+)$/m.exec(lerCgroup("/sys/fs/cgroup/memory.stat") ?? "");
    if (sock) memoria.push(`sock=${Math.round(Number(sock[1]) / 1048576)}MB`);
    console.log(
      `[vida] conexoes=${err ? "?" : conexoes} sumiram=${clientesQueSumiram} ${memoria.join(" ")} ` +
        `recursos=${JSON.stringify(recursos)}`,
    );
  });
}

setInterval(sinalDeVida, 5 * 60 * 1000).unref();

server.listen(PORT, () => {
  const mounts = MOUNTED_APPS.map(({ prefix }) => `${prefix}/*`).join(", ");
  console.log(`[server] apps/internal em / e apps montados em ${mounts} — porta ${PORT}`);
  console.log(
    BACKEND_URL
      ? `[server] proxy para ${BACKEND_URL}: ${BACKEND_PREFIXES.join(", ")}, /figurinos/<id>/print`
      : `[server] SEM BACKEND_URL válida — ${BACKEND_PREFIXES.join(", ")} e /figurinos/<id>/print responderão 502`,
  );
});
