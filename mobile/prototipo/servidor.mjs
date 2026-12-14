// Servidor de teste do protótipo (specs/386-app-celular/mac.md, Passo 1). Só para o Mac do dono:
// HTTPS na 443 (allowNavigation é host puro, sem porta), atendendo apenas o próprio Mac. O emulador do
// Android chega aqui por 10.0.2.2, que é o 127.0.0.1 do Mac visto de dentro dele.
import { createServer } from 'node:https';
import { readFileSync, existsSync } from 'node:fs';
import { extname, join, normalize } from 'node:path';

const raiz = import.meta.dirname;
const dist = join(raiz, 'dist');
const porta = Number(process.env.PORTA ?? 443);

// "normal" ou "502": no modo 502 todo documento responde 502, como o Render na troca de container.
let modo = 'normal';
const filas = {};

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

const servidor = createServer(
  { key: readFileSync(join(raiz, 'certs/servidor.key')), cert: readFileSync(join(raiz, 'certs/servidor.pem')) },
  (req, res) => {
    const url = new URL(req.url ?? '/', 'https://teste');
    const ua = req.headers['user-agent'] ?? '';
    console.log(
      `${new Date().toISOString()} ${req.method} ${url.pathname}${url.search} · cookie=${lerCookie(req, 'manto_teste') ? 'sim' : 'não'} · ${ua.slice(-40)}`,
    );

    if (url.pathname === '/api/log' && req.method === 'OPTIONS') {
      res.writeHead(204, { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST' });
      return res.end();
    }
    if (url.pathname === '/api/log' && req.method === 'POST') {
      let corpo = '';
      req.on('data', (parte) => (corpo += parte));
      req.on('end', () => {
        console.log(`  LOG ${corpo.slice(0, 2000)}`);
        json(res, 200, { ok: true }, { 'Access-Control-Allow-Origin': '*' });
      });
      return;
    }
    // Fila de comandos: o Mac enfileira (`/controle/comando?alvo=site&id=info`) e a casca ou a página
    // buscam um por vez. Só existe para rodar o roteiro sem tocar na tela.
    if (url.pathname === '/controle/comando') {
      const alvo = url.searchParams.get('alvo') ?? 'site';
      (filas[alvo] ??= []).push(url.searchParams.get('id') ?? '');
      return json(res, 200, { alvo, fila: filas[alvo] });
    }
    if (url.pathname === '/api/comando') {
      const alvo = url.searchParams.get('alvo') ?? 'site';
      const id = (filas[alvo] ?? []).shift() ?? null;
      return json(res, 200, { id }, { 'Access-Control-Allow-Origin': '*' });
    }
    if (url.pathname === '/controle/modo') {
      modo = url.searchParams.get('valor') === '502' ? '502' : 'normal';
      return json(res, 200, { modo });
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

    let caminho = url.pathname === '/' ? '/index.html' : url.pathname;
    caminho = normalize(caminho).replace(/^(\.\.[/\\])+/, '');
    const arquivo = join(dist, caminho);
    if (!arquivo.startsWith(dist) || !existsSync(arquivo)) {
      res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' });
      return res.end('não encontrado');
    }
    const tipo = tipos[extname(arquivo)] ?? 'application/octet-stream';
    if (modo === '502' && tipo.startsWith('text/html')) {
      res.writeHead(502, { 'Content-Type': 'text/html; charset=utf-8' });
      return res.end('<!doctype html><title>502</title><h1>502 Bad Gateway (servidor de teste)</h1>');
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
