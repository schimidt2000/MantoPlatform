import type { Config } from 'tailwindcss';
import mantoPreset from './src/tema/tailwind-preset';

// Mesmas cores das SPAs (cópia adaptada do preset de @manto/ui, ver src/tema/). Cobre as duas
// páginas: a casca e a offline.html.
export default {
  presets: [mantoPreset],
  content: ['./index.html', './offline.html', './src/**/*.ts'],
} satisfies Config;
