import { resolve } from 'node:path';
import { defineConfig } from 'vite';
import host from './host.cjs';

// Duas páginas: a casca (index.html) e a página de erro (offline.html, HTML puro, sem plugin).
export default defineConfig({
  define: {
    // O host entra no pacote pela mesma função que preenche o allowNavigation (host.cjs, C3).
    'import.meta.env.VITE_MANTO_HOST': JSON.stringify(host.resolverHost()),
  },
  build: {
    rolldownOptions: {
      input: {
        index: resolve(import.meta.dirname, 'index.html'),
        offline: resolve(import.meta.dirname, 'offline.html'),
      },
    },
  },
});
