/**
 * A ponte de verdade: plugins do Capacitor. Cada plugin é importado na hora do uso, para o
 * navegador comum (que nunca chega aqui) não carregar código de aplicativo.
 */
import { temPlugin } from "./ambiente";
import { ErroDoCofre, type Cofre, type MotivoDoCofre, type Ponte, type Preferencias } from "./ponte";

/** Nome sob o qual a chave fica no cofre do aparelho. Igual na casca (`contracts/api.md` §4). */
const SERVIDOR_DO_COFRE = "mantoproducoes.app";
const USUARIO_DO_COFRE = "manto";

/** Quanto uma leitura do aparelho espera antes de ser repetida. */
const PRAZO_DA_LEITURA_MS = 2500;
const SEM_RESPOSTA = Symbol("sem resposta");

/**
 * Leitura do aparelho com prazo, repetida uma vez.
 *
 * No Android, a primeira chamada nativa de uma página pode ficar sem resposta para sempre: o
 * Capacitor 9.2 entrega a mensagem aos plugins antes de guardar o canal de resposta da página
 * nova, e a resposta sai pelo canal da anterior (protótipo do Mac: 7 em 40 aberturas a frio). A
 * casca aquece a ponte no início de cada página e fecha essa janela; isto é a segunda defesa, para
 * a WebView que não tem o recurso que o aquecimento usa. A chamada seguinte da mesma página sempre
 * respondeu, por isso uma repetição basta. Só leitura: repetir não muda nada no aparelho.
 */
async function lerComPrazo<T>(ler: () => Promise<T>): Promise<T> {
  for (const ultima of [false, true]) {
    let relogio: ReturnType<typeof setTimeout> | undefined;
    const prazo = new Promise<typeof SEM_RESPOSTA>((resolver) => {
      relogio = setTimeout(() => resolver(SEM_RESPOSTA), PRAZO_DA_LEITURA_MS);
    });
    try {
      const resposta = await Promise.race([ler(), prazo]);
      if (resposta !== SEM_RESPOSTA) return resposta;
    } finally {
      clearTimeout(relogio);
    }
    if (ultima) break;
  }
  throw new Error("ponte: o aparelho não respondeu");
}

const preferencias: Preferencias = {
  async ler(chave) {
    const { Preferences } = await import("@capacitor/preferences");
    return (await lerComPrazo(() => Preferences.get({ key: chave }))).value;
  },
  async gravar(chave, valor) {
    const { Preferences } = await import("@capacitor/preferences");
    await Preferences.set({ key: chave, value: valor });
  },
  async apagar(chave) {
    const { Preferences } = await import("@capacitor/preferences");
    await Preferences.remove({ key: chave });
  },
};

/**
 * Códigos de erro do plugin de biometria (`BiometricAuthError`), agrupados pelo que a tela faz
 * com eles. Código desconhecido conta como cancelamento: a pessoa pode tentar outra vez ou
 * entrar com a senha, e nada é apagado.
 */
const MOTIVO_POR_CODIGO: Record<number, MotivoDoCofre> = {
  1: "indisponivel", // sem sensor, ou sensor com defeito
  2: "bloqueado", // travado por tentativas
  3: "indisponivel", // nenhum rosto ou digital cadastrado
  4: "bloqueado", // travado por um tempo
  14: "indisponivel", // aparelho sem senha de tela
  21: "sem_chave", // nada guardado, ou a chave foi invalidada
};

function traduzir(erro: unknown): ErroDoCofre {
  const codigo = Number((erro as { code?: unknown } | null)?.code);
  return new ErroDoCofre(MOTIVO_POR_CODIGO[codigo] ?? "cancelado");
}

const cofre: Cofre = {
  async disponivel() {
    if (!temPlugin("NativeBiometric")) return false;
    try {
      const { NativeBiometric } = await import("@capgo/capacitor-native-biometric");
      const resposta = await NativeBiometric.isAvailable({ useFallback: false });
      // Só biometria forte: a chave fica presa ao hardware, e o Android não aceita o
      // reconhecimento de rosto fraco para isso.
      return resposta.isAvailable && resposta.strongBiometryIsAvailable;
    } catch {
      return false;
    }
  },
  async guardar(chave) {
    const { AccessControl, NativeBiometric } = await import("@capgo/capacitor-native-biometric");
    try {
      await NativeBiometric.setCredentials({
        server: SERVIDOR_DO_COFRE,
        username: USUARIO_DO_COFRE,
        password: chave,
        // Rosto ou digital nova cadastrada no aparelho invalida a chave: quem cadastra o próprio
        // dedo no celular de outra pessoa não herda a entrada direta. O aplicativo volta a pedir a
        // senha e oferece ligar de novo (research D5; `BIOMETRY_ANY` sobreviveria ao cadastro).
        accessControl: AccessControl.BIOMETRY_CURRENT_SET,
        title: "Confirme para ligar a entrada direta",
        negativeButtonText: "Cancelar",
      });
    } catch (erro) {
      throw traduzir(erro);
    }
  },
  async ler() {
    const { NativeBiometric } = await import("@capgo/capacitor-native-biometric");
    try {
      const guardado = await NativeBiometric.getSecureCredentials({
        server: SERVIDOR_DO_COFRE,
        reason: "Confirme para entrar",
        title: "Confirme para entrar",
        negativeButtonText: "Cancelar",
      });
      return guardado.password;
    } catch (erro) {
      throw traduzir(erro);
    }
  },
  async apagar() {
    if (!temPlugin("NativeBiometric")) return;
    try {
      const { NativeBiometric } = await import("@capgo/capacitor-native-biometric");
      await NativeBiometric.deleteCredentials({ server: SERVIDOR_DO_COFRE });
    } catch {
      // Já não havia chave.
    }
  },
};

export const ponteReal: Ponte = { preferencias, cofre };
