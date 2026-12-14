import { resolve } from 'node:path';
import { defineConfig } from 'vite';

// Duas páginas: a casca (index.html) e a página de erro (offline.html, HTML puro, sem plugin).
export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        index: resolve(import.meta.dirname, 'index.html'),
        offline: resolve(import.meta.dirname, 'offline.html'),
      },
    },
  },
});
