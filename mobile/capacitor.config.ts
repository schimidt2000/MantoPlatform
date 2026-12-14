import type { CapacitorConfig } from '@capacitor/cli';

// Protótipo de risco (specs/386-app-celular/mac.md, Passo 1). Os hosts de allowNavigation são os do
// servidor de teste no próprio Mac: 127.0.0.1 no simulador do iPhone (divide a rede do Mac) e 10.0.2.2
// no emulador do Android (o endereço do Mac visto de dentro dele). Host puro, sem esquema nem porta:
// por isso o servidor de teste escuta na 443.
const config: CapacitorConfig = {
  appId: 'br.com.mantoproducoes.app',
  appName: 'Manto',
  webDir: 'dist',
  appendUserAgent: ' MantoApp/0.0.1',
  server: {
    allowNavigation: ['127.0.0.1', '10.0.2.2'],
    errorPath: 'offline.html',
  },
  plugins: {
    // Na 9.2 a dica fica no SystemBars (embutido no núcleo), não em `android`; só vale no Android.
    SystemBars: {
      initialViewportFitValueHint: 'cover',
    },
  },
};

export default config;
