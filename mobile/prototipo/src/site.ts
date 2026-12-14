// Página remota da bancada (servida em /, /portal/ e /portal/*). Empacota a própria cópia de
// @capacitor/core e dos plugins, como as SPAs de produção: o JavaScript vem do site, a parte nativa
// vem da casca. Os plugins que a página não tem no npm (os novos da casca e o MantoCookies) são
// chamados por `registerPlugin` do core: a ponte nativa responde pelo nome, sem pacote novo.
import { Capacitor, registerPlugin, type PluginListenerHandle } from '@capacitor/core';
import { App } from '@capacitor/app';
import { Preferences } from '@capacitor/preferences';
import { AccessControl, NativeBiometric } from '@capgo/capacitor-native-biometric';

// Versão que a casca põe no fim do User-Agent (mobile/package.json, decisão C4).
const UA_ESPERADO = 'MantoApp/0.1.0';
const SERVIDOR_COFRE = 'mantoproducoes.app';
const CHAVE_DO_LADO = 'manto.lado';
const CHAVE_DA_INSTALACAO = 'manto.instalacao_id';
const PLUGINS = ['App', 'AppLauncher', 'Browser', 'Clipboard', 'Filesystem', 'Preferences', 'Share', 'NativeBiometric', 'MantoCookies'];
const casca = Capacitor.getPlatform() === 'android' ? 'https://localhost/' : 'capacitor://localhost/';

// Tipos mínimos dos plugins chamados por nome (só o que a bancada usa).
const MantoCookies = registerPlugin<{ flush(): Promise<void> }>('MantoCookies');
const Filesystem = registerPlugin<{
  writeFile(o: { path: string; data: string; directory: 'CACHE'; encoding: 'utf8' }): Promise<{ uri: string }>;
}>('Filesystem');
const Share = registerPlugin<{ share(o: { title?: string; text?: string; files?: string[] }): Promise<{ activityType?: string }> }>('Share');
const Clipboard = registerPlugin<{ write(o: { string: string }): Promise<void>; read(): Promise<{ value: string; type: string }> }>(
  'Clipboard',
);
const AppLauncher = registerPlugin<{
  canOpenUrl(o: { url: string }): Promise<{ value: boolean }>;
  openUrl(o: { url: string }): Promise<{ completed: boolean }>;
}>('AppLauncher');

const saida = document.getElementById('saida') as HTMLPreElement;

function escrever(rotulo: string, valor: unknown): void {
  const texto = typeof valor === 'string' ? valor : JSON.stringify(valor);
  const linha = `${new Date().toISOString().slice(11, 23)} ${rotulo}: ${texto}`;
  saida.textContent = `${linha}\n${saida.textContent ?? ''}`;
  // Cópia no log do servidor de teste: é a evidência da prova, sem depender da captura de tela.
  void fetch('/api/log', { method: 'POST', body: `[${Capacitor.getPlatform()} ${location.pathname}] ${linha}` }).catch(() => undefined);
}

async function tentar(rotulo: string, fazer: () => Promise<unknown>): Promise<void> {
  const inicio = performance.now();
  try {
    const r = await fazer();
    escrever(`${rotulo} ok (${Math.round(performance.now() - inicio)} ms)`, r ?? '');
  } catch (erro) {
    const e = erro as { code?: string; message?: string };
    escrever(`${rotulo} ERRO (${Math.round(performance.now() - inicio)} ms)`, { code: e.code, message: e.message });
  }
}

async function retrato(): Promise<void> {
  const ler = async (key: string): Promise<string | null> => {
    try {
      return (await Preferences.get({ key })).value;
    } catch {
      return '(erro ao ler)';
    }
  };
  const ua = navigator.userAgent;
  escrever('carregou', {
    pathname: location.pathname,
    historia: history.length,
    plataforma: Capacitor.getPlatform(),
    nativo: Capacitor.isNativePlatform(),
    ua,
    uaTerminaCom: ua.endsWith(` ${UA_ESPERADO}`) && !ua.endsWith(`  ${UA_ESPERADO}`),
    plugins: Object.fromEntries(PLUGINS.map((p) => [p, Capacitor.isPluginAvailable(p)])),
    lado: await ler(CHAVE_DO_LADO),
    instalacao: await ler(CHAVE_DA_INSTALACAO),
  });
}

function medirCampo(): void {
  const campo = document.getElementById('campo') as HTMLInputElement;
  const r = campo.getBoundingClientRect();
  const vv = window.visualViewport;
  escrever('campo', {
    focado: document.activeElement === campo,
    bottom: Math.round(r.bottom),
    vvAltura: vv ? Math.round(vv.height) : null,
    vvEscala: vv?.scale ?? null,
    innerHeight,
    acimaDoTeclado: vv ? r.bottom <= vv.height : null,
  });
}

let escuta: PluginListenerHandle | null = null;

// Ações por nome: a fila do servidor (/controle/comando?alvo=site&id=<nome>) e os botões usam a mesma
// tabela. A lista está repetida no topo do servidor.mjs para quem roda as provas.
const acoes: Record<string, () => void> = {
  estado: () => void retrato(),
  info: () => void tentar('App.getInfo', () => App.getInfo()),
  ua: () => escrever('userAgent', { ua: navigator.userAgent, terminaCom: navigator.userAgent.endsWith(` ${UA_ESPERADO}`) }),

  // Lado e volta para a casca (o que aposLogin, sairDoApp e voltarParaAEscolha fazem nas SPAs).
  ladoSistema: () => void tentar('lado=sistema', () => Preferences.set({ key: CHAVE_DO_LADO, value: 'sistema' })),
  ladoPortal: () => void tentar('lado=portal', () => Preferences.set({ key: CHAVE_DO_LADO, value: 'portal' })),
  apagarLado: () => void tentar('lado apagado', () => Preferences.remove({ key: CHAVE_DO_LADO })),
  voltarCasca: () => {
    escrever('voltarCasca', casca);
    location.replace(casca);
  },
  // Recarga do documento (prova 16): com o servidor em 502 ou fora, o errorPath troca a página pela
  // offline.html.
  recarregar: () => {
    escrever('recarregar', location.href);
    location.reload();
  },
  apagarLadoEVoltar: () =>
    void (async () => {
      await tentar('lado apagado', () => Preferences.remove({ key: CHAVE_DO_LADO }));
      escrever('voltarCasca', casca);
      location.replace(casca);
    })(),

  'MantoCookies.flush': () => void tentar('MantoCookies.flush', () => MantoCookies.flush()),

  // Uma chamada real por plugin novo da casca.
  filesystemGravar: () =>
    void tentar('Filesystem.writeFile', () =>
      Filesystem.writeFile({ path: 'bancada-manto.txt', data: `bancada ${new Date().toISOString()}`, directory: 'CACHE', encoding: 'utf8' }),
    ),
  compartilhar: () =>
    void tentar('Filesystem.writeFile + Share.share', async () => {
      const { uri } = await Filesystem.writeFile({
        path: 'bancada-manto.txt',
        data: `bancada ${new Date().toISOString()}`,
        directory: 'CACHE',
        encoding: 'utf8',
      });
      escrever('arquivo gravado', uri);
      return Share.share({ title: 'Bancada Manto', files: [uri] });
    }),
  clipboard: () =>
    void tentar('Clipboard.write + read', async () => {
      const valor = `bancada ${Date.now()}`;
      await Clipboard.write({ string: valor });
      const lido = await Clipboard.read();
      return { gravado: valor, lido: lido.value, igual: lido.value === valor };
    }),
  appLauncherPode: () => void tentar('AppLauncher.canOpenUrl', () => AppLauncher.canOpenUrl({ url: 'https://example.org/' })),
  appLauncherAbrir: () => void tentar('AppLauncher.openUrl', () => AppLauncher.openUrl({ url: 'https://example.org/' })),

  // Cofre com biometria: o mesmo controle de acesso que @manto/nativo usa (RW 2).
  bioDisp: () => void tentar('isAvailable', () => NativeBiometric.isAvailable({ useFallback: false })),
  bioGravar: () =>
    void tentar('setCredentials (BIOMETRY_CURRENT_SET)', () =>
      NativeBiometric.setCredentials({
        username: 'manto',
        password: `chave-${Date.now()}`,
        server: SERVIDOR_COFRE,
        accessControl: AccessControl.BIOMETRY_CURRENT_SET,
      }),
    ),
  bioLerSeguro: () =>
    void tentar('getSecureCredentials', () => NativeBiometric.getSecureCredentials({ server: SERVIDOR_COFRE, reason: 'Entrar na Manto' })),
  bioLerComum: () => void tentar('getCredentials', () => NativeBiometric.getCredentials({ server: SERVIDOR_COFRE })),
  bioSalvo: () => void tentar('isCredentialsSaved', () => NativeBiometric.isCredentialsSaved({ server: SERVIDOR_COFRE })),
  bioApagar: () => void tentar('deleteCredentials', () => NativeBiometric.deleteCredentials({ server: SERVIDOR_COFRE })),

  // Cookie (prova 10).
  cookieGravar: () => void tentar('cookie gravar', () => fetch('/api/cookie/gravar').then((r) => r.json())),
  cookieVer: () => void tentar('cookie ver', () => fetch('/api/cookie/ver').then((r) => r.json())),
  cookieApagar: () => void tentar('cookie apagar', () => fetch('/api/cookie/apagar').then((r) => r.json())),

  // Teclado (prova 13): foca e mede depois que o teclado tiver tido tempo de subir.
  focarCampo: () => {
    (document.getElementById('campo') as HTMLInputElement).focus();
    escrever('campo', 'focado');
    setTimeout(medirCampo, 1500);
  },
  medirCampo,

  push: () => {
    history.pushState({ tela: 2 }, '', '#tela2');
    escrever('pushState', { historia: history.length, hash: location.hash });
  },
  ouvirVoltar: () =>
    void (async () => {
      if (escuta) return;
      escuta = await App.addListener('backButton', ({ canGoBack }) => {
        escrever('backButton', { canGoBack });
        if (canGoBack) history.back();
        else void App.minimizeApp().then(() => escrever('minimizeApp', 'chamado'));
      });
      escrever('backButton', 'registrado');
    })(),
  pararVoltar: () =>
    void (async () => {
      await escuta?.remove();
      escuta = null;
      escrever('backButton', 'removido');
    })(),

  bordas: () => {
    const medir = (lado: string): string => {
      const el = document.createElement('div');
      el.style.cssText = `position:fixed;visibility:hidden;padding-top:env(safe-area-inset-${lado})`;
      document.body.appendChild(el);
      const v = getComputedStyle(el).paddingTop;
      el.remove();
      return v;
    };
    const css = (nome: string): string => getComputedStyle(document.documentElement).getPropertyValue(nome).trim();
    escrever('safe-area', {
      env: { top: medir('top'), bottom: medir('bottom'), left: medir('left'), right: medir('right') },
      varsCapacitor: { top: css('--safe-area-inset-top'), bottom: css('--safe-area-inset-bottom') },
      janela: `${innerWidth}x${innerHeight} @${devicePixelRatio}`,
    });
  },
};

// Botão com `data-acao` chama a ação de mesmo nome.
for (const botao of document.querySelectorAll<HTMLButtonElement>('button[data-acao]')) {
  botao.addEventListener('click', () => acoes[botao.dataset.acao ?? '']?.());
}
document.getElementById('limpar')?.addEventListener('click', () => (saida.textContent = ''));
window.addEventListener('popstate', () => escrever('popstate', { hash: location.hash, historia: history.length }));

// Campo de arquivo (provas de toque do Passo 1): só registra o que voltou.
for (const id of ['semCapture', 'comCapture', 'porScript']) {
  document.getElementById(id)?.addEventListener('change', (ev) => {
    const arquivos = (ev.target as HTMLInputElement).files;
    escrever(`arquivo ${id}`, arquivos?.length ? { nome: arquivos[0].name, tipo: arquivos[0].type, bytes: arquivos[0].size } : 'nenhum');
  });
}
document.getElementById('trocaCapture')?.addEventListener('click', () => {
  // Mesmo toque: troca o atributo e chama click(), como faria a folha "Tirar foto" (D11).
  const campo = document.getElementById('porScript') as HTMLInputElement;
  campo.setAttribute('capture', 'environment');
  campo.click();
  escrever('trocaCapture', 'click() chamado com capture=environment');
});

void retrato();

// Roteiro sem toque: a cada segundo pega um comando da fila do servidor de teste e executa a ação de
// mesmo nome (ou toca no link, por `link:<texto>`, ou clica no elemento de mesmo id). Não substitui o
// toque real onde o gesto importa (campo de arquivo).
setInterval(async () => {
  try {
    const { id } = (await (await fetch('/api/comando?alvo=site', { cache: 'no-store' })).json()) as { id: string | null };
    if (!id) return;
    escrever('comando', id);
    const acharLink = (texto: string) => [...document.querySelectorAll('a')].find((a) => a.textContent?.includes(texto));
    if (id.startsWith('atraso:')) {
      // espera 5 s antes de seguir o link: dá tempo de derrubar o servidor de teste
      setTimeout(() => acharLink(id.slice(7))?.click(), 5000);
    } else if (id.startsWith('link:')) {
      acharLink(id.slice(5))?.click();
    } else if (acoes[id]) {
      acoes[id]();
    } else {
      const el = document.getElementById(id);
      if (el) el.click();
      else escrever('comando desconhecido', id);
    }
  } catch {
    // servidor fora: segue tentando
  }
}, 1000);
