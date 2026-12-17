/**
 * Avisos pelo plugin do aparelho (feature 386, Entrega 2). Carregado só dentro do aplicativo, sob
 * demanda: o navegador comum nunca baixa este arquivo.
 *
 * O identificador que o servidor guarda é o do FCM, nos dois sistemas. No Android o plugin já o
 * entrega; no iPhone a casca troca o identificador da Apple pelo do FCM antes de entregá-lo
 * (`AppDelegate`, sessão do Mac).
 */
import { PushNotifications, type PermissionStatus } from "@capacitor/push-notifications";
import type { AvisosDoAparelho, Permissao } from "./avisos";

/** Canal do Android que o servidor manda usar (`channel_id`). Sem canal, o Android 8+ descarta o aviso. */
const CANAL = { id: "avisos", name: "Avisos", importance: 4 as const };
const ESPERA_DO_IDENTIFICADOR_MS = 15_000;

function traduzir(estado: PermissionStatus): Permissao {
  if (estado.receive === "granted") return "concedida";
  if (estado.receive === "denied") return "negada";
  return "perguntar";
}

export const avisosReais: AvisosDoAparelho = {
  async permissao() {
    return traduzir(await PushNotifications.checkPermissions());
  },
  async pedirPermissao() {
    return traduzir(await PushNotifications.requestPermissions());
  },
  async prepararCanal(android) {
    if (android) await PushNotifications.createChannel(CANAL);
  },
  identificador() {
    // O plugin entrega o identificador por evento, depois do `register()`.
    return new Promise<string>((resolve, reject) => {
      let acabou = false;
      const escutas = [
        PushNotifications.addListener("registration", ({ value }) => fim(() => resolve(value))),
        PushNotifications.addListener("registrationError", ({ error }) =>
          fim(() => reject(new Error(error))),
        ),
      ];
      const tempo = window.setTimeout(
        () => fim(() => reject(new Error("sem identificador"))),
        ESPERA_DO_IDENTIFICADOR_MS,
      );
      function fim(acao: () => void) {
        if (acabou) return;
        acabou = true;
        window.clearTimeout(tempo);
        for (const escuta of escutas) void escuta.then((e) => e.remove());
        acao();
      }
      void Promise.all(escutas)
        .then(() => PushNotifications.register())
        .catch((erro: unknown) => fim(() => reject(erro)));
    });
  },
  async limparEntregues() {
    await PushNotifications.removeAllDeliveredNotifications();
  },
  async desregistrar() {
    await PushNotifications.unregister();
  },
  aoTocar(aoTocar) {
    // O plugin guarda o toque que abriu o app até alguém escutar: a escuta pode chegar depois.
    const escuta = PushNotifications.addListener("pushNotificationActionPerformed", ({ notification }) =>
      aoTocar((notification.data ?? {}) as Record<string, unknown>),
    );
    return () => void escuta.then((e) => e.remove());
  },
};
