import type { Config } from 'tailwindcss';

// CÓPIA ADAPTADA de frontend/packages/ui/tailwind-preset.ts (design system Manto, feature 173),
// para a casca do aplicativo (feature 386). `mobile/` não importa pacote do workspace: ele é
// montado sozinho pelo Capacitor. Mudou a origem? Reveja esta cópia.
//
// Adaptação: `darkMode: 'media'` no lugar de `'class'`. Nas SPAs a pessoa escolhe o tema e um
// script carimba a classe `dark` no <html>; a casca roda em outra origem, não enxerga essa escolha
// e segue o tema do aparelho (`prefers-color-scheme`). Os VALORES moram em `./theme.css`.

/** Argumentos que o Tailwind passa para um valor de cor em forma de função. */
type ArgsAlfa = { opacityValue?: string; opacityVariable?: string };

/** Token de cor opaco: canal RGB na variável + `<alpha-value>` para o modificador de opacidade. */
const cor = (token: string): string => `rgb(var(--c-${token}) / <alpha-value>)`;

/** Token que já nasce translúcido: a opacidade padrão muda de tema e mora em `--a-<token>`. */
const corTranslucida =
  (token: string) =>
  ({ opacityValue, opacityVariable }: ArgsAlfa): string => {
    const usaPadrao = opacityVariable !== undefined || opacityValue === undefined;
    const alfa = usaPadrao ? `var(--a-${token})` : opacityValue;
    return `rgb(var(--c-${token}) / ${alfa})`;
  };

const cores = {
  bg: cor('bg'),
  panel: cor('panel'),
  ink: cor('ink'),
  muted: cor('muted'),
  line: cor('line'),
  'line-strong': cor('line-strong'),
  surface: cor('surface'),
  'surface-2': cor('surface-2'),
  accent: {
    DEFAULT: cor('accent'),
    dark: cor('accent-dark'),
    soft: corTranslucida('accent-soft'),
  },
  ring: cor('ring'),
  // Tinta sobre preenchimento saturado (`bg-accent text-on-color`): no escuro o acento clareia e
  // o branco reprova AA.
  'on-color': cor('on-color'),
  'on-gold': cor('on-gold'),
  green: { DEFAULT: cor('green'), soft: cor('green-soft'), 50: cor('green-50') },
  red: { DEFAULT: cor('red'), soft: cor('red-soft'), 50: cor('red-50') },
  blue: { DEFAULT: cor('blue'), soft: cor('blue-soft'), 50: cor('blue-50') },
  media: cor('media'),
  gold: {
    50: cor('gold-50'),
    100: cor('gold-100'),
    500: cor('gold'),
    600: cor('gold-600'),
    DEFAULT: cor('gold'),
    soft: corTranslucida('gold-soft'),
    ink: cor('gold-ink'),
  },
  sidebar: {
    bg: cor('sidebar-bg'),
    accent: cor('sidebar-accent'),
    line: cor('sidebar-line'),
  },
};

const mantoPreset: Partial<Config> = {
  // 'media' (e não 'class' como na origem): ver o comentário do topo.
  darkMode: 'media',
  theme: {
    extend: {
      // Os tokens translúcidos são FUNÇÕES (contrato do Tailwind para opacidade dinâmica).
      colors: cores as unknown as Record<string, string>,
      borderRadius: {
        sm: '6px',
        md: '10px',
        lg: '14px',
        xl: '20px',
      },
      boxShadow: {
        sm: 'var(--sombra-sm)',
        md: 'var(--sombra-md)',
        lg: 'var(--sombra-lg)',
      },
    },
  },
};

export default mantoPreset;
