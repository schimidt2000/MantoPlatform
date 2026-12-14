package br.com.mantoproducoes.app;

import android.net.Uri;
import android.os.Bundle;
import android.webkit.CookieManager;
import android.webkit.WebView;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.WebViewListener;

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
