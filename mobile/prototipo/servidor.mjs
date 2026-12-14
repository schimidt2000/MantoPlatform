// Servidor de teste da bancada (specs/386-app-celular/mac.md, Passos 1 e 2). Só para o Mac do dono:
// HTTPS na 443 (allowNavigation é host puro, sem porta), atendendo apenas o próprio Mac. O emulador do
// Android chega aqui por 10.0.2.2, que é o 127.0.0.1 do Mac visto de dentro dele. Apagado no P7.
//
// Subir: `cd mobile/prototipo && npx vite build && node servidor.mjs >> <log> 2>&1` (em segundo plano).
// Cada pedido vira uma linha no log com hora, método, caminho e o User-Agent inteiro.
//
// Rotas de controle (o Mac chama com `curl --cacert certs/ca.pem https://127.0.0.1/...`):
//   /controle/modo?valor=normal|502|pendurar|pendurar_documento
//                                             documentos HTML (/, /index.html, /portal/, /portal/*,
//                                              /pagina2.html) respondem 200 | 502 | nunca (a conexão
//                                              fica aberta, sem resposta) | 200 só para quem não tem
//                                              `MantoApp/` no User-Agent (a conferência da casca, pelo
//                                              HTTP nativo) e nunca para a WebView (o documento depois
//                                              do "segue", prova 18). As rotas /api e /controle
//                                              seguem respondendo em qualquer modo.
//   /controle/comando?alvo=site&id=<ação>     põe <ação> na fila da página de teste (src/site.ts).
//   /controle/estado                          modo atual e filas.
//   /api/log (POST)                           a página grava aqui; o corpo sai no log como "LOG ...".
//   /api/comando?alvo=site                    a página busca a próxima ação (uma por segundo).
//   /api/cookie/gravar|ver|apagar             cookie de teste `manto_teste` (prova do cookie).
//
// Ações da fila do site (ver `acoes` em src/site.ts; também são botões da página):
//   estado            regrava no log o retrato do carregamento (pathname, history.length, UA, plugins,
//                     manto.lado, manto.instalacao_id)
//   ladoSistema | ladoPortal | apagarLado              grava ou apaga Preferences["manto.lado"]
//   voltarCasca                                        location.replace da casca (sem apagar o lado)
//   apagarLadoEVoltar                                  apaga o lado e faz o mesmo replace
//   recarregar                                         location.reload() do documento (prova 16)
//   MantoCookies.flush                                 registerPlugin('MantoCookies').flush()
//   filesystemGravar | compartilhar                    Filesystem.writeFile em CACHE (+ Share.share)
//   clipboard                                          Clipboard.write + read
//   appLauncherPode | appLauncherAbrir                 AppLauncher.canOpenUrl | openUrl (example.org)
//   bioDisp | bioGravar | bioLerSeguro | bioLerComum | bioSalvo | bioApagar
//                                                      NativeBiometric (gravar com BIOMETRY_CURRENT_SET)
//   focarCampo | medirCampo                            campo do rodapé (16 px) e a medida contra o teclado
//   cookieGravar | cookieVer | cookieApagar | bordas | push | ouvirVoltar | pararVoltar | info | ua
//   link:<texto>  toca no link com esse texto · atraso:<texto>  o mesmo, 5 s depois
//   qualquer outro id: clica no elemento de mesmo id
import { createServer } from 'node:https';
import { readFileSync, existsSync } from 'node:fs';
import { extname, join, normalize } from 'node:path';

const raiz = import.meta.dirname;
const dist = join(raiz, 'dist');
const porta = Number(process.env.PORTA ?? 443);

// normal | 502 (como o Render na troca de container) | pendurar (servidor que aceita e não responde,
// para o prazo de 5 s da conferência da casca) | pendurar_documento (a conferência passa e o documento
// que a WebView pede depois do "segue" fica sem resposta: quanto tempo a casca fica em "Abrindo…").
const MODOS = ['normal', '502', 'pendurar', 'pendurar_documento'];
let modo = 'normal';
const filas = {};
// Respostas penduradas: ao sair do modo pendurar, a conexão é derrubada para não ficar aberta à toa.
const penduradas = new Set();

const tipos = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml',
};

function json(res, status, corpo, extras = {}) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...extras });
  res.end(JSON.stringify(corpo));
}

function lerCookie(req, nome) {
  const linha = req.headers.cookie ?? '';
  const par = linha.split(';').map((p) => p.trim()).find((p) => p.startsWith(`${nome}=`));
  return par ? decodeURIComponent(par.slice(nome.length + 1)) : null;
}

function registrar(req, url) {
  const ua = req.headers['user-agent'] ?? '(sem User-Agent)';
  console.log(
    `${new Date().toISOString()} ${req.method} ${url.pathname}${url.search} · modo=${modo} · cookie=${lerCookie(req, 'manto_teste') ? 'sim' : 'não'} · UA=${ua}`,
  );
}

const servidor = createServer(
  { key: readFileSync(join(raiz, 'certs/servidor.key')), cert: readFileSync(join(raiz, 'certs/servidor.pem')) },
  (req, res) => {
    const url = new URL(req.url ?? '/', 'https://teste');

    // A página busca a fila a cada segundo: só entra no log quando há comando, senão o log afoga.
    if (url.pathname === '/api/comando') {
      const alvo = url.searchParams.get('alvo') ?? 'site';
      const id = (filas[alvo] ?? []).shift() ?? null;
      if (id !== null) registrar(req, url);
      return json(res, 200, { id }, { 'Access-Control-Allow-Origin': '*' });
    }
    registrar(req, url);

    if (url.pathname === '/api/log' && req.method === 'OPTIONS') {
      res.writeHead(204, { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST' });
      return res.end();
    }
    if (url.pathname === '/api/log' && req.method === 'POST') {
      let corpo = '';
      req.on('data', (parte) => (corpo += parte));
      req.on('end', () => {
        console.log(`  LOG ${corpo.slice(0, 4000)}`);
        json(res, 200, { ok: true }, { 'Access-Control-Allow-Origin': '*' });
      });
      return;
    }
    // Fila de comandos: o Mac enfileira e a página de teste busca uma por vez. Só existe para rodar o
    // roteiro sem tocar na tela.
    if (url.pathname === '/controle/comando') {
      const alvo = url.searchParams.get('alvo') ?? 'site';
      (filas[alvo] ??= []).push(url.searchParams.get('id') ?? '');
      return json(res, 200, { alvo, fila: filas[alvo] });
    }
    if (url.pathname === '/controle/modo') {
      const valor = url.searchParams.get('valor') ?? '';
      if (!MODOS.includes(valor)) return json(res, 400, { erro: `modo deve ser ${MODOS.join(' | ')}`, modo });
      modo = valor;
      if (modo !== 'pendurar' && modo !== 'pendurar_documento') {
        for (const r of penduradas) r.destroy();
        penduradas.clear();
      }
      return json(res, 200, { modo });
    }
    if (url.pathname === '/controle/estado') {
      return json(res, 200, { modo, filas, penduradas: penduradas.size });
    }
    if (url.pathname === '/api/cookie/gravar') {
      const valor = new Date().toISOString();
      // Cookie com validade (D7): Max-Age de 31 dias, HttpOnly, SameSite=Lax, como a sessão do app.
      return json(res, 200, { gravado: valor }, {
        'Set-Cookie': `manto_teste=${encodeURIComponent(valor)}; Max-Age=2678400; Path=/; HttpOnly; Secure; SameSite=Lax`,
      });
    }
    if (url.pathname === '/api/cookie/ver') {
      const valor = lerCookie(req, 'manto_teste');
      return json(res, 200, { chegou: valor !== null, valor });
    }
    if (url.pathname === '/api/cookie/apagar') {
      return json(res, 200, { apagado: true }, { 'Set-Cookie': 'manto_teste=; Max-Age=0; Path=/; HttpOnly; Secure; SameSite=Lax' });
    }

    // O Portal é a mesma página de teste: a SPA do Portal vive em /portal/ (contracts §4), e a prova
    // precisa da ponte e do pathname lá também.
    const ehPortal = url.pathname === '/portal' || url.pathname.startsWith('/portal/');
    let caminho = url.pathname === '/' || ehPortal ? '/index.html' : url.pathname;
    caminho = normalize(caminho).replace(/^(\.\.[/\\])+/, '');
    const arquivo = join(dist, caminho);
    if (!arquivo.startsWith(dist) || !existsSync(arquivo)) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      return res.end('não encontrado');
    }
    const tipo = tipos[extname(arquivo)] ?? 'application/octet-stream';
    if (tipo.startsWith('text/html')) {
      if (modo === '502') {
        res.writeHead(502, { 'Content-Type': 'text/html; charset=utf-8' });
        return res.end('<!doctype html><title>502</title><h1>502 Bad Gateway (servidor de teste)</h1>');
      }
      const daWebView = (req.headers['user-agent'] ?? '').includes('MantoApp/');
      if (modo === 'pendurar' || (modo === 'pendurar_documento' && daWebView)) {
        // Aceitou a conexão e leu o pedido; nunca responde. Quem desiste é o cliente (prazo de 5 s).
        penduradas.add(res.socket);
        res.socket?.once('close', () => penduradas.delete(res.socket));
        console.log(`  PENDURADO ${url.pathname}`);
        return;
      }
    }
    res.writeHead(200, { 'Content-Type': tipo, 'Cache-Control': 'no-store' });
    res.end(readFileSync(arquivo));
  },
);

// O macOS só deixa usuário comum abrir a 443 em todas as interfaces (0.0.0.0), não no 127.0.0.1. Por
// isso a conexão que não vem do próprio Mac é derrubada antes de qualquer resposta. O emulador do Android
// chega como 127.0.0.1 (o 10.0.2.2 é traduzido pelo próprio emulador).
servidor.on('connection', (socket) => {
  const origem = socket.remoteAddress ?? '';
  if (origem !== '127.0.0.1' && origem !== '::1' && origem !== '::ffff:127.0.0.1') {
    console.log(`conexão recusada de ${origem}`);
    socket.destroy();
  }
});

servidor.listen(porta, () => console.log(`servidor de teste em https://127.0.0.1:${porta}/ (só conexões do próprio Mac)`));
