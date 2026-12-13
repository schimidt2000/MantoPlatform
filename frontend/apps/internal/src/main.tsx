import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { QueryClientProvider } from "@tanstack/react-query";
import { createQueryClient } from "@manto/api-client";
import { ligarApp, PortaoDoApp } from "@manto/nativo";
import { App } from "./App";
import { guardarRecusaDoCancelado } from "./lib/recusaDoCancelado";
import { ME_KEY } from "./lib/useAuth";
import "./index.css";

// Qualquer consulta que tome 401 significa que a sessão caiu. Zerar o usuário em cache manda a
// pessoa ao login em vez de deixá-la olhando "não foi possível carregar" numa casca logada —
// estado que o portal já não produzia (feature 294) mas que o ERP ainda produzia, e que custou
// várias rodadas de investigação em cima do servidor quando o cookie é que estava duplicado
// (feature 295). O `useCurrentUser` engole o 401 do próprio `/api/auth/me` e devolve `null`, então
// sem isto nenhuma tela do ERP tinha como saber que a sessão tinha morrido.
// Feature 312: a recusa com `codigo: "cancelado"` (o evento foi cancelado com a aba aberta)
// recarrega o detalhe — a tela passa a só consulta — e guarda a frase do servidor, que a caixa do
// cancelado mostra (o formulário onde a ação foi pedida pode ter desmontado com a recarga).
const queryClient = createQueryClient({
  aoPerderSessao: () => queryClient.setQueryData(ME_KEY, null),
  aoRecusarMutacao: (erro) => {
    if (erro.details?.codigo === "cancelado") {
      guardarRecusaDoCancelado(erro.message);
      void queryClient.invalidateQueries({ queryKey: ["event"] });
    }
  },
});

// Dentro do aplicativo de celular (feature 386): links que abririam outra aba, download, copiar,
// o voltar do Android e a atualização da tela ao voltar para a frente. No navegador não faz nada.
ligarApp({ aoVoltarDepoisDeUmTempo: () => void queryClient.invalidateQueries() });

const rootElement = document.getElementById("root");
if (!rootElement) {
  throw new Error("Elemento #root não encontrado no index.html");
}

createRoot(rootElement).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      {/* Dentro do aplicativo de celular, com a entrada direta ligada, as rotas só aparecem depois
          da conferência do rosto ou da digital (feature 386). No navegador o portão é transparente. */}
      <PortaoDoApp
        lado="sistema"
        aoEntrar={(perfil) => queryClient.setQueryData(ME_KEY, perfil)}
        aoPedirSenha={() => queryClient.setQueryData(ME_KEY, null)}
      >
        <App />
      </PortaoDoApp>
    </QueryClientProvider>
  </StrictMode>,
);
