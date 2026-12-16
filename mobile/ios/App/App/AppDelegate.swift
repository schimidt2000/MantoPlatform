import UIKit
import Capacitor
import FirebaseCore
import FirebaseMessaging

class AppDelegate: NSObject, UIApplicationDelegate {
    func application(_ application: UIApplication, didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        // O GoogleService-Info.plist fica fora do git e só entra no pacote se existir (fase de script do
        // projeto). Uma cópia sem ele tem de compilar e abrir: sem ele o Firebase não liga, e o pedido de
        // avisos devolve erro (abaixo) em vez de derrubar o app.
        if FirebaseApp.app() == nil,
           Bundle.main.path(forResource: "GoogleService-Info", ofType: "plist") != nil {
            FirebaseApp.configure()
        }
        return true
    }

    func application(
        _ application: UIApplication,
        configurationForConnecting connectingSceneSession: UISceneSession,
        options: UIScene.ConnectionOptions
    ) -> UISceneConfiguration {
        let configuration = UISceneConfiguration(name: nil, sessionRole: connectingSceneSession.role)
        configuration.delegateClass = SceneDelegate.self
        return configuration
    }

    func application(
        _ application: UIApplication,
        supportedInterfaceOrientationsFor window: UIWindow?
    ) -> UIInterfaceOrientationMask {
        ApplicationDelegateProxy.shared.application(application, supportedInterfaceOrientationsFor: window)
    }

    // Avisos (Entrega 2). O registro na Apple só chega ao delegate do app (a cena não tem equivalente); o
    // SwiftUI o repassa por @UIApplicationDelegateAdaptor (App.swift). O ApplicationDelegateProxy do
    // Capacitor não trata avisos: quem ouve são as duas notificações que o plugin observa. Com
    // FirebaseAppDelegateProxyEnabled = false no Info.plist, o Firebase não troca este delegate sozinho:
    // a entrega do token da Apple ao Messaging é feita aqui, à mão.
    func application(_ application: UIApplication, didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        // O servidor só aceita o identificador do FCM. O da Apple nunca vai para o plugin: ele o
        // transformaria em texto hexadecimal e a página o registraria como se fosse do FCM.
        guard FirebaseApp.app() != nil else {
            Self.avisarFalha(Self.erro("Avisos indisponíveis: este aplicativo foi montado sem a configuração do Firebase."))
            return
        }
        // FirebaseMessagingAutoInitEnabled = false no Info.plist: quem nunca ligou os avisos não ganha
        // identificador do FCM. Este método só roda depois do register() da página, isto é, quando a pessoa
        // liga os avisos; é aqui que a inicialização automática volta. O SDK grava o valor nas preferências
        // do app, e ele vale nas aberturas seguintes acima do Info.plist (até o app ser apagado). Vem antes
        // do apnsToken: ligada antes, o pedido de token que o SDK dispara na troca é recusado na hora, sem
        // rede, por ainda não haver token da Apple; ligada depois, viraria um terceiro pedido em paralelo.
        // A trava principal do iPhone continua sendo este método: sem o token da Apple, o SDK não pede o
        // do FCM; a chave do Info.plist é a segunda.
        Messaging.messaging().isAutoInitEnabled = true
        Messaging.messaging().apnsToken = deviceToken
        // `token(completion:)` está marcado como obsoleto na 13.x em favor do `register(completion:)`, que
        // entrega o ID de instalação, não o token do FCM que o servidor espera. Funciona enquanto
        // FirebaseMessagingInstallationIdEnabled ficar no padrão (NO): por isso a chave não está no Info.plist.
        Messaging.messaging().token { token, error in
            if let token, !token.isEmpty {
                // Texto: o plugin o entrega como está no evento `registration`.
                Self.avisar(.capacitorDidRegisterForRemoteNotifications, token)
            } else {
                Self.avisarFalha(error ?? Self.erro("O serviço de avisos não devolveu o identificador deste celular."))
            }
        }
    }

    func application(_ application: UIApplication, didFailToRegisterForRemoteNotificationsWithError error: Error) {
        Self.avisarFalha(error)
    }

    // O plugin só emite `registrationError` quando o objeto é um Error; outro tipo seria ignorado em
    // silêncio e a página só sairia pelo prazo dela (15 s).
    private static func avisarFalha(_ error: Error) {
        avisar(.capacitorDidFailToRegisterForRemoteNotifications, error)
    }

    private static func avisar(_ nome: Notification.Name, _ objeto: Any) {
        DispatchQueue.main.async {
            NotificationCenter.default.post(name: nome, object: objeto)
        }
    }

    private static func erro(_ mensagem: String) -> NSError {
        NSError(domain: "br.com.mantoproducoes.app.avisos", code: 1, userInfo: [NSLocalizedDescriptionKey: mensagem])
    }
}
