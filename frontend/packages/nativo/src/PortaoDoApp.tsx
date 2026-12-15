import { useCallback, useEffect, useState, type ReactNode } from "react";
import { Button } from "@manto/ui";
import { noApp, type Lado } from "./ambiente";
import { prepararAbertura, situacaoDaEntradaDireta, travar } from "./entrada";
import { EscolhaDeCamera } from "./EscolhaDeCamera";
import { aoVoltarParaAFrente } from "./frente";
import { TelaDestravar } from "./TelaDestravar";

export interface PortaoDoAppProps {
  /** O lado desta SPA. */
  lado: Lado;
  /** A entrada direta abriu a sessão: a SPA guarda o perfil no cache do "quem sou eu". */
  aoEntrar: (perfil: unknown) => void;
  /** A sessão foi encerrada e a pessoa vai digitar a senha: a SPA zera o "quem sou eu". */
  aoPedirSenha: () => void;
  children: ReactNode;
}

/** Tempo em segundo plano a partir do qual o aplicativo pede a conferência de novo. */
const FORA_ANTES_DE_TRAVAR_MS = 5 * 60_000;

/**
 * Portão das SPAs dentro do aplicativo de celular (feature 386). No navegador é transparente:
 * desenha os filhos na hora, sem esperar nada.
 *
 * Dentro do aplicativo, com a entrada direta ligada, as rotas só são desenhadas depois da
 * conferência do rosto ou da digital. Ao voltar do segundo plano depois de cinco minutos, a
 * conferência cobre a tela sem desmontar o que estava aberto: quem preenchia um formulário não
 * perde o que digitou.
 */
export function PortaoDoApp({ lado, aoEntrar, aoPedirSenha, children }: PortaoDoAppProps) {
  const [abriu, setAbriu] = useState(() => !noApp());
  const [travado, setTravado] = useState(false);
  // Por que nada abriu ainda: um "Sair" feito sem rede que não chegou ao servidor (`sem_rede`), ou
  // o aparelho não respondeu à leitura das preferências (`aparelho`). Nos dois, tentar de novo.
  const [parado, setParado] = useState<"sem_rede" | "aparelho" | null>(null);
  const [tentando, setTentando] = useState(false);

  const preparar = useCallback(async (estaVivo: () => boolean) => {
    let resposta: Awaited<ReturnType<typeof prepararAbertura>> | "aparelho";
    try {
      resposta = await prepararAbertura();
    } catch {
      // Sem isto a tela ficaria vazia para sempre, sem dizer nada.
      resposta = "aparelho";
    }
    if (!estaVivo()) return;
    setParado(resposta === "sem_rede" || resposta === "aparelho" ? resposta : null);
    if (resposta === "travado") setTravado(true);
    else if (resposta === "segue") setAbriu(true);
  }, []);

  useEffect(() => {
    if (!noApp()) return;
    let vivo = true;
    void preparar(() => vivo);
    const desligar = aoVoltarParaAFrente((foraPorMs) => {
      if (foraPorMs < FORA_ANTES_DE_TRAVAR_MS) return;
      void situacaoDaEntradaDireta().then((situacao) => {
        if (!vivo || !situacao.ligada) return;
        travar();
        setTravado(true);
      });
    });
    return () => {
      vivo = false;
      desligar();
    };
  }, [preparar]);

  const tentarNovamente = () => {
    setTentando(true);
    void preparar(() => true).finally(() => setTentando(false));
  };

  const abrir = () => {
    setTravado(false);
    setAbriu(true);
  };

  return (
    <>
      {abriu && (
        // `contents` para o invólucro não virar uma caixa a mais no layout das SPAs.
        <div style={{ display: travado ? "none" : "contents" }}>{children}</div>
      )}
      {/* Só age no aplicativo Android: "Tirar foto" ou "Escolher arquivo" nos campos de arquivo. */}
      <EscolhaDeCamera />
      {travado && (
        <TelaDestravar
          lado={lado}
          aoEntrar={(perfil) => {
            aoEntrar(perfil);
            abrir();
          }}
          aoPedirSenha={() => {
            aoPedirSenha();
            abrir();
          }}
        />
      )}
      {parado && (
        <div className="flex min-h-screen items-center justify-center bg-bg p-6">
          <div className="w-full max-w-sm space-y-4 text-center" role="alert">
            <h1 className="text-lg font-semibold text-ink">
              {parado === "sem_rede" ? "Sem conexão" : "Não foi possível abrir"}
            </h1>
            <p className="text-sm text-muted">
              {parado === "sem_rede"
                ? "Confira a internet e tente novamente."
                : "O aplicativo não respondeu. Tente novamente."}
            </p>
            <Button onClick={tentarNovamente} loading={tentando} className="w-full">
              Tentar novamente
            </Button>
          </div>
        </div>
      )}
      {!abriu && !travado && !parado && <div className="min-h-screen bg-bg" aria-busy="true" />}
    </>
  );
}
