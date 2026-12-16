package br.com.mantoproducoes.app;

import android.Manifest;
import com.capacitorjs.plugins.pushnotifications.PushNotificationsPlugin;
import com.getcapacitor.Logger;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.google.firebase.FirebaseApp;

/**
 * O plugin de avisos (@capacitor/push-notifications 9.0.2) com uma guarda para o app montado sem o
 * google-services.json, que fica fora do git. Sem o arquivo o plugin do Gradle não é aplicado, o
 * FirebaseApp não é iniciado e o register()/unregister() do plugin chamam FirebaseMessaging.getInstance(),
 * que lança IllegalStateException na thread dos plugins. O Capacitor 9.2.0 relança a exceção nessa thread
 * (Bridge.java, "Serious error executing plugin"): o app cai. Aqui a falha vira o evento
 * registrationError, o mesmo caminho de erro do plugin e do iPhone sem o GoogleService-Info.plist; a
 * página já trata esse evento (o interruptor mostra o recado de falha).
 *
 * Mesmo nome do plugin original: registrada por último (MainActivity.load), ocupa "PushNotifications" no
 * mapa da ponte, que guarda um plugin por nome e fica com o último. A anotação @CapacitorPlugin não é
 * herdada, por isso nome, permissão e alias ("receive", o PUSH_NOTIFICATIONS do pai, que não é público)
 * se repetem; os métodos sobrescritos precisam de @PluginMethod de novo, senão somem da página. Os outros
 * métodos (permissões, canais, avisos entregues) e o toque no aviso seguem os do pai.
 *
 * Efeito conhecido: o plugin original também é criado e carregado antes de ser trocado por este. Se havia
 * um aviso recebido guardado (processo vivo, tela ainda não criada), o load() dele o consome e emite
 * pushNotificationReceived para ninguém. A página não escuta esse evento; o toque no aviso passa por aqui.
 */
@CapacitorPlugin(
    name = "PushNotifications",
    permissions = @Permission(strings = { Manifest.permission.POST_NOTIFICATIONS }, alias = "receive")
)
public class AvisosPlugin extends PushNotificationsPlugin {

    static final String SEM_FIREBASE = "Avisos indisponíveis: este aplicativo foi montado sem a configuração do Firebase.";

    /** O FirebaseInitProvider só cria o FirebaseApp quando o google-services.json entrou no build. */
    private boolean semFirebase() {
        return FirebaseApp.getApps(getContext()).isEmpty();
    }

    @Override
    @PluginMethod
    public void register(PluginCall call) {
        if (semFirebase()) {
            Logger.warn("MantoAvisos", SEM_FIREBASE);
            // Resolve como o original (que também resolve antes de o identificador chegar) e entrega a falha
            // pelo evento, que é onde a página espera o resultado.
            call.resolve();
            sendError(SEM_FIREBASE);
            return;
        }
        super.register(call);
    }

    @Override
    @PluginMethod
    public void unregister(PluginCall call) {
        if (semFirebase()) {
            // Sem Firebase não há identificador para apagar.
            call.resolve();
            return;
        }
        super.unregister(call);
    }
}
