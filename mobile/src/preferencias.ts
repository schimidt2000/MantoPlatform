/**
 * O que a casca lê e grava no aparelho. As chaves são as de `contracts/api.md` §4 (e de
 * `@manto/nativo/preferencias.ts`): mudar um nome aqui é mudar lá.
 *
 * A casca só LÊ o lado (quem grava é a SPA depois do login; quem apaga é a SPA antes de voltar) e
 * só GERA o id da instalação. Nada de sais, entrada direta, oferta, "sair" pendente nem cofre.
 */
import { Preferences } from '@capacitor/preferences';
import type { Lado } from './destinos';

const CHAVE_DO_LADO = 'manto.lado';
const CHAVE_DA_INSTALACAO = 'manto.instalacao_id';

/** Lado lembrado, ou `null` (ausente ou valor desconhecido: a pessoa escolhe de novo). */
export async function lerLado(): Promise<Lado | null> {
  try {
    const { value } = await Preferences.get({ key: CHAVE_DO_LADO });
    return value === 'sistema' || value === 'portal' ? value : null;
  } catch {
    // Sem como ler, o caminho seguro é mostrar a escolha.
    return null;
  }
}

/** UUID v4. `randomUUID` só existe em WebView mais nova; o resto cai no `getRandomValues`. */
function novoUuid(): string {
  if (typeof crypto.randomUUID === 'function') return crypto.randomUUID();
  const b = crypto.getRandomValues(new Uint8Array(16));
  b[6] = (b[6] & 0x0f) | 0x40;
  b[8] = (b[8] & 0x3f) | 0x80;
  const h = Array.from(b, (x) => x.toString(16).padStart(2, '0')).join('');
  return `${h.slice(0, 8)}-${h.slice(8, 12)}-${h.slice(12, 16)}-${h.slice(16, 20)}-${h.slice(20)}`;
}

/**
 * Gera o id da instalação se faltar. Roda antes de qualquer navegação: a SPA o lê no login.
 * Uma vez gravado, nunca muda (reinstalar gera outro).
 */
export async function garantirInstalacao(): Promise<void> {
  try {
    const { value } = await Preferences.get({ key: CHAVE_DA_INSTALACAO });
    if (!value) await Preferences.set({ key: CHAVE_DA_INSTALACAO, value: novoUuid() });
  } catch {
    // Falhou a gravação: a SPA segue sem o id e a próxima abertura tenta de novo.
  }
}
