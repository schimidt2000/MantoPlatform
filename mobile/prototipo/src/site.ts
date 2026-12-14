// Página remota do protótipo. Empacota a própria cópia de @capacitor/core e dos plugins, como as SPAs
// de produção vão fazer: o JavaScript dos plugins vem do site, a parte nativa vem da casca.
import { Capacitor, type PluginListenerHandle } from '@capacitor/core';
import { App } from '@capacitor/app';
import { Preferences } from '@capacitor/preferences';
import { AccessControl, NativeBiometric } from '@capgo/capacitor-native-biometric';

const SERVIDOR_COFRE = 'mantoproducoes.app';
const saida = document.getElementById('saida') as HTMLPreElement;

function escrever(rotulo: string, valor: unknown): void {
  const texto = typeof valor === 'string' ? valor : JSON.stringify(valor);
  const linha = `${new Date().toISOString().slice(11, 23)} ${rotulo}: ${texto}`;
  saida.textContent = `${linha}\n${saida.textContent ?? ''}`;
  // Cópia no terminal do servidor de teste, para registrar a prova sem depender da captura de tela.
  void fetch('/api/log', { method: 'POST', body: `[${Capacitor.getPlatform()}] ${linha}` }).catch(() => undefined);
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

function ao(id: string, fazer: () => void): void {
  document.getElementById(id)?.addEventListener('click', fazer);
}

const casca = Capacitor.getPlatform() === 'android' ? 'https://localhost/' : 'capacitor://localhost/';

escrever('carregou', {
  plataforma: Capacitor.getPlatform(),
  nativo: Capacitor.isNativePlatform(),
  plugins: ['App', 'Preferences', 'NativeBiometric'].map((p) => `${p}=${Capacitor.isPluginAvailable(p)}`).join(' '),
  historia: history.length,
});

ao('limpar', () => (saida.textContent = ''));

// 1 a 3
ao('info', () => void tentar('App.getInfo', () => App.getInfo()));
ao('prefs', () =>
  void tentar('Preferences', async () => {
    const { value: daCasca } = await Preferences.get({ key: 'manto.teste.casca' });
    const agora = new Date().toISOString();
    await Preferences.set({ key: 'manto.teste.site', value: agora });
    return { lido_manto_teste_casca: daCasca, gravado_manto_teste_site: agora };
  }),
);
ao('ua', () => escrever('userAgent', { ua: navigator.userAgent, terminaCom: navigator.userAgent.endsWith('MantoApp/0.0.1') }));

// 4
ao('cookieGravar', () => void tentar('cookie gravar', () => fetch('/api/cookie/gravar').then((r) => r.json())));
ao('cookieVer', () => void tentar('cookie ver', () => fetch('/api/cookie/ver').then((r) => r.json())));
ao('cookieApagar', () => void tentar('cookie apagar', () => fetch('/api/cookie/apagar').then((r) => r.json())));

// 6
ao('casca', () => (location.href = casca));
ao('cascaReplace', () => location.replace(casca));

// 7
ao('bioDisp', () => void tentar('isAvailable', () => NativeBiometric.isAvailable({ useFallback: false })));
ao('bioGravar', () =>
  void tentar('setCredentials', () =>
    NativeBiometric.setCredentials({
      username: 'manto',
      password: `chave-${Date.now()}`,
      server: SERVIDOR_COFRE,
      accessControl: AccessControl.BIOMETRY_ANY,
    }),
  ),
);
ao('bioLerSeguro', () =>
  void tentar('getSecureCredentials', () => NativeBiometric.getSecureCredentials({ server: SERVIDOR_COFRE, reason: 'Entrar na Manto' })),
);
ao('bioLerComum', () => void tentar('getCredentials', () => NativeBiometric.getCredentials({ server: SERVIDOR_COFRE })));
ao('bioSalvo', () => void tentar('isCredentialsSaved', () => NativeBiometric.isCredentialsSaved({ server: SERVIDOR_COFRE })));
ao('bioApagar', () => void tentar('deleteCredentials', () => NativeBiometric.deleteCredentials({ server: SERVIDOR_COFRE })));

// 9
ao('push', () => {
  history.pushState({ tela: 2 }, '', '#tela2');
  escrever('pushState', { historia: history.length, hash: location.hash });
});
window.addEventListener('popstate', () => escrever('popstate', { hash: location.hash, historia: history.length }));
let escuta: PluginListenerHandle | null = null;
ao('ouvirVoltar', async () => {
  if (escuta) return;
  escuta = await App.addListener('backButton', ({ canGoBack }) => {
    escrever('backButton', { canGoBack });
    if (canGoBack) history.back();
    else void App.minimizeApp().then(() => escrever('minimizeApp', 'chamado'));
  });
  escrever('backButton', 'registrado');
});
ao('pararVoltar', async () => {
  await escuta?.remove();
  escuta = null;
  escrever('backButton', 'removido');
});

// 10
for (const id of ['semCapture', 'comCapture', 'porScript']) {
  document.getElementById(id)?.addEventListener('change', (ev) => {
    const arquivos = (ev.target as HTMLInputElement).files;
    escrever(`arquivo ${id}`, arquivos?.length ? { nome: arquivos[0].name, tipo: arquivos[0].type, bytes: arquivos[0].size } : 'nenhum');
  });
}
ao('trocaCapture', () => {
  // Mesmo toque: troca o atributo e chama click(), como faria a folha "Tirar foto" (D11).
  const campo = document.getElementById('porScript') as HTMLInputElement;
  campo.setAttribute('capture', 'environment');
  campo.click();
  escrever('trocaCapture', 'click() chamado com capture=environment');
});

// Roteiro sem toque: a cada segundo pega um comando da fila do servidor de teste e "toca" no botão
// de mesmo id (ou no link, por `link:<texto>`). Não substitui o toque real onde o gesto importa
// (campo de arquivo): esses itens são feitos à mão.
setInterval(async () => {
  try {
    const { id } = (await (await fetch('/api/comando?alvo=site', { cache: 'no-store' })).json()) as { id: string | null };
    if (!id) return;
    escrever('comando', id);
    if (id.startsWith('atraso:')) {
      // espera 5 s antes de seguir o link: dá tempo de derrubar o servidor de teste (prova 5)
      const texto = id.slice(7);
      setTimeout(() => [...document.querySelectorAll('a')].find((a) => a.textContent?.includes(texto))?.click(), 5000);
    } else if (id.startsWith('link:')) {
      const texto = id.slice(5);
      [...document.querySelectorAll('a')].find((a) => a.textContent?.includes(texto))?.click();
    } else {
      document.getElementById(id)?.click();
    }
  } catch {
    // servidor fora (prova 5): segue tentando
  }
}, 1000);

// 12
ao('bordas', () => {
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
});
