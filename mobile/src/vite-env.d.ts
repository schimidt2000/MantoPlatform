/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Host do site, definido pelo `vite.config.ts` a partir de `host.cjs` (sempre presente). */
  readonly VITE_MANTO_HOST: string;
}
