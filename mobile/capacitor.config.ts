import type { CapacitorConfig } from '@capacitor/cli';
// A CLI transpila este arquivo para CommonJS e o carrega com `require` (cli/dist/util/node.js):
// por isso o host vem de um ajudante `.cjs` e a versão de um `import` do JSON, nunca de `import.meta`.
import host from './host.cjs';
import pkg from './package.json';

// Host único (plano do Mac, C2): Sistema em https://<host>/ e Portal em https://<host>/portal/.
// Produção por padrão; `MANTO_HOST` troca só em desenvolvimento, sempre por `npm run sincronizar`.
const HOST = host.resolverHost();

const config: CapacitorConfig = {
  appId: 'br.com.mantoproducoes.app',
  appName: 'Manto',
  webDir: 'dist',
  // Sem espaço na frente: o Capacitor já põe um antes do acréscimo (C4). As SPAs leem a versão
  // daqui (`MantoApp/<versão>`), e a fonte única é a `version` do package.json.
  appendUserAgent: `MantoApp/${pkg.version}`,
  // Fundo nativo igual ao fundo escuro da casca (C6): nada de branco entre a abertura e a casca.
  backgroundColor: '#121016',
  server: {
    // Host puro, sem esquema nem porta: é assim que o Capacitor compara (C2).
    allowNavigation: [HOST],
    // HTML puro, sem plugin: no Android a página de erro não tem a ponte (C16).
    errorPath: 'offline.html',
  },
  plugins: {
    // Na 9.2 a dica fica no SystemBars do núcleo; só vale no Android (C5).
    SystemBars: {
      initialViewportFitValueHint: 'cover',
    },
    // Aviso com o app aberto (Entrega 2). O iOS do plugin 9.0.2 só reconhece banner, list, badge e sound
    // (PushNotificationsHandler.swift): "alert" seria ignorado e o aviso não apareceria com o app na
    // frente. No Android, banner ou list também fazem o plugin mostrar o aviso com o app aberto
    // (PushNotificationsPlugin.java), com o ícone, a cor e o canal do manifesto.
    PushNotifications: {
      presentationOptions: ['badge', 'sound', 'banner', 'list'],
    },
  },
};

export default config;
