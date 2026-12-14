import type { Config } from 'tailwindcss';
import mantoPreset from './src/tema/tailwind-preset';

// Mesmas cores das SPAs (cópia adaptada do preset de @manto/ui, ver src/tema/). Cobre as duas
// páginas: a casca e a offline.html.
export default {
  presets: [mantoPreset],
  content: ['./index.html', './offline.html', './src/**/*.ts'],
  // No toque o WebView do Android deixa o `:hover` preso no último botão tocado ("Sistema"
  // realçado depois de uma falha, "Fale com a Manto" sublinhado). Com a opção, `hover:` só vale em
  // aparelho com ponteiro de verdade.
  future: { hoverOnlyWhenSupported: true },
} satisfies Config;
