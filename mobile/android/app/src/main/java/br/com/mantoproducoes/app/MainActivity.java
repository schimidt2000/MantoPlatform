package br.com.mantoproducoes.app;

import android.os.Bundle;
import android.webkit.CookieManager;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Tem de vir antes do super.onCreate: é ele que monta a ponte (BridgeActivity.load) com a lista de
        // plugins daquele momento; registrado depois, o MantoCookies não chegaria à página.
        registerPlugin(MantoCookiesPlugin.class);
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
    }

    // A WebView só grava os cookies em disco de tempos em tempos (cerca de 30 s). Sem isto, o cookie do
    // login (ou a remoção dele no "Sair") se perde se o app for encerrado logo depois de ir para o segundo
    // plano (prova 4 do protótipo, specs/386-app-celular/prototipo.md).
    @Override
    public void onPause() {
        super.onPause();
        CookieManager.getInstance().flush();
    }
}
