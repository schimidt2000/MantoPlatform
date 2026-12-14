import { Capacitor } from '@capacitor/core';
import { Preferences } from '@capacitor/preferences';

// Endereço do servidor de teste visto de cada plataforma (ver capacitor.config.ts).
const SITE = Capacitor.getPlatform() === 'android' ? 'https://10.0.2.2/' : 'https://127.0.0.1/';

const saida = document.getElementById('saida') as HTMLPreElement;

function escrever(linha: string): void {
  saida.textContent = `${linha}\n${saida.textContent ?? ''}`;
  // Cópia no servidor de teste (só no protótipo), para registrar a prova sem captura de tela.
  void fetch(`${SITE}api/log`, { method: 'POST', body: `[casca ${Capacitor.getPlatform()}] ${linha}` }).catch(() => undefined);
}

// Só no protótipo: comandos enfileirados pelo Mac no servidor de teste ("abrir", "preferencias").
setInterval(async () => {
  try {
    const r = await fetch(`${SITE}api/comando?alvo=casca`, { cache: 'no-store' });
    const { id } = (await r.json()) as { id: string | null };
    // "atraso:<id>" espera 5 s antes de tocar: dá tempo de derrubar o servidor de teste (prova 5).
    if (id?.startsWith('atraso:')) setTimeout(() => document.getElementById(id.slice(7))?.click(), 5000);
    else if (id) document.getElementById(id)?.click();
  } catch {
    // servidor fora: segue tentando
  }
}, 1000);

escrever(`casca carregada em ${Math.round(performance.now())} ms · ${location.href}`);

document.getElementById('abrir')?.addEventListener('click', () => {
  // replace: a primeira tela do site não pode ter a casca atrás dela na história (D11).
  location.replace(SITE);
});

// Prova 2: a casca grava um valor e lê o que a página remota gravou.
document.getElementById('preferencias')?.addEventListener('click', async () => {
  const agora = new Date().toISOString();
  await Preferences.set({ key: 'manto.teste.casca', value: agora });
  const { value: doSite } = await Preferences.get({ key: 'manto.teste.site' });
  escrever(`gravei manto.teste.casca=${agora}\nli manto.teste.site=${doSite ?? '(ausente)'}`);
});
