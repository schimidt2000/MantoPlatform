package br.com.mantoproducoes.app;

import android.net.Uri;
import android.os.Bundle;
import android.webkit.CookieManager;
import android.webkit.WebView;
import androidx.activity.EdgeToEdge;
import androidx.webkit.WebViewCompat;
import androidx.webkit.WebViewFeature;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.Logger;
import com.getcapacitor.WebViewListener;
import java.util.HashSet;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Tem de vir antes do super.onCreate: é ele que monta a ponte (BridgeActivity.load) com a lista de
        // plugins daquele momento; registrado depois, o MantoCookies não chegaria à página.
        registerPlugin(MantoCookiesPlugin.class);
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);

        // Sem WebView no aparelho o BridgeActivity mostra a tela de queda e não cria a ponte.
        if (bridge != null) {
            bridge.addWebViewListener(new LimparHistoricoNaCasca());
            aquecerPonte();
        }
    }

    @Override
    protected void load() {
        // A guarda dos avisos tem de entrar DEPOIS dos plugins do capacitor.plugins.json (o
        // BridgeActivity.onCreate os acrescenta antes de chamar load()) e antes de a ponte ser criada. A
        // ponte guarda um plugin por nome e fica com o último registrado (Bridge.registerPlugin), então a
        // AvisosPlugin substitui o PushNotifications original. Registrada como o MantoCookies, antes do
        // super.onCreate, seria ela a substituída.
        registerPlugin(AvisosPlugin.class);
        super.load();
    }

    /**
     * Aquecimento da ponte (C27). No Capacitor 9.2.0 o listener do `androidBridge`
     * (node_modules/@capacitor/android/capacitor/src/main/java/com/getcapacitor/MessageHandler.java:30-33)
     * entrega a mensagem à thread dos plugins ANTES de guardar o replyProxy do documento que a mandou. Na
     * primeira mensagem de um documento novo (casca -> site), um plugin que responde na hora (o
     * Preferences.get) pode responder pelo proxy do documento anterior, já descarregado: a promessa da
     * página nunca resolve. Este script manda, no início de cada documento das origens da ponte, uma
     * mensagem de um tipo sem interceptor (o MessageHandler a ignora, sem efeito nem log), só para o
     * listener guardar o proxy novo antes da primeira chamada de verdade. Conferir de novo ao atualizar
     * o Capacitor.
     */
    private static final String AQUECER_PONTE =
        "(function(){try{if(window===window.top&&window.androidBridge&&" +
        "typeof window.androidBridge.postMessage==='function'){" +
        "window.androidBridge.postMessage('{\"type\":\"manto.aquecer\"}');}}catch(e){}})();";

    private void aquecerPonte() {
        // Sem o listener de mensagens (ou com useLegacyBridge) o Capacitor usa o addJavascriptInterface,
        // que responde por evaluateJavascript: a corrida não existe. Sem o script de início de documento
        // (WebView antiga) não há como aquecer e a corrida continua possível.
        if (!WebViewFeature.isFeatureSupported(WebViewFeature.WEB_MESSAGE_LISTENER)) return;
        if (bridge.getConfig().isUsingLegacyBridge()) return;
        if (!WebViewFeature.isFeatureSupported(WebViewFeature.DOCUMENT_START_SCRIPT)) return;
        try {
            // As mesmas origens em que o Capacitor expõe a ponte (a casca e o allowNavigation), nunca "*".
            WebViewCompat.addDocumentStartJavaScript(
                bridge.getWebView(),
                AQUECER_PONTE,
                new HashSet<>(bridge.getAllowedOriginRules())
            );
        } catch (IllegalArgumentException e) {
            // Regras recusadas: o listener do Capacitor também caiu para o addJavascriptInterface.
            Logger.warn("MantoPonte", "aquecimento da ponte não registrado: " + e.getMessage());
        }
    }

    // A WebView só grava os cookies em disco de tempos em tempos (cerca de 30 s). Sem isto, o cookie do
    // login (ou a remoção dele no "Sair") se perde se o app for encerrado logo depois de ir para o segundo
    // plano (prova 4 do protótipo, specs/386-app-celular/prototipo.md).
    @Override
    public void onPause() {
        super.onPause();
        // Sem ponte não houve WebView, e o CookieManager lançaria exceção ao ir para o segundo plano.
        if (bridge != null) {
            CookieManager.getInstance().flush();
        }
    }

    /**
     * A casca é sempre a única entrada do histórico. O link "Tentar novamente" da offline.html (HTML puro,
     * sem script, C16) empilha a casca atrás da página de erro, que o errorPath carrega com um loadUrl novo;
     * depois o `location.replace` troca só a entrada da casca e o voltar na primeira tela do site cairia em
     * "Sem conexão". Limpando o histórico quando a casca termina de carregar, o site fica sozinho e o voltar
     * lá minimiza (contracts/api.md §4).
     *
     * A offline.html NÃO limpa: nela o listener de voltar da casca já morreu (bridge.reset() no
     * onPageStarted) e o callback do plugin App continua ligado, então o voltar só faz goBack() se houver
     * histórico. Mantido, o voltar reabre a página que falhou (volta ao site se a rede voltou, ou mostra a
     * offline.html de novo); limpo, o voltar não faria nada.
     */
    private static final class LimparHistoricoNaCasca extends WebViewListener {

        @Override
        public void onPageLoaded(WebView webView) {
            String endereco = webView.getUrl();
            if (endereco == null) return;
            Uri uri = Uri.parse(endereco);
            String caminho = uri.getPath();
            boolean ehCasca =
                "localhost".equals(uri.getHost()) &&
                (caminho == null || caminho.isEmpty() || "/".equals(caminho) || "/index.html".equals(caminho));
            if (ehCasca) {
                webView.clearHistory();
            }
        }
    }
}
