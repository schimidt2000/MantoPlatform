package br.com.mantoproducoes.app;

import android.webkit.CookieManager;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

// Plugin local da casca (só Android). A SPA chama MantoCookies.flush() logo depois do login e do "Sair"
// (@manto/nativo, cookies.ts), porque a WebView só grava os cookies em disco de tempos em tempos (cerca de
// 30 s): sem isto, o cookie do login, ou a remoção dele, se perde se o app for encerrado logo em seguida.
// O iPhone não tem nada com este nome: lá o problema não aparece (prova 4, specs/386-app-celular/prototipo.md).
@CapacitorPlugin(name = "MantoCookies")
public class MantoCookiesPlugin extends Plugin {

    // O flush bloqueia até terminar a escrita em disco; as chamadas de plugin já rodam fora da linha
    // principal, então não trava a tela.
    @PluginMethod
    public void flush(PluginCall call) {
        CookieManager.getInstance().flush();
        call.resolve();
    }
}
