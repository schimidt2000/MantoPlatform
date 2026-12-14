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
  // Um "Sair" feito sem rede ainda não chegou ao servidor: nada abre até ele responder.
  const [semRede, setSemRede] = useState(false);
  const [tentando, setTentando] = useState(false);

  const preparar = useCallback(async (estaVivo: () => boolean) => {
    const resposta = await prepararAbertura();
    if (!estaVivo()) return;
    setSemRede(resposta === "sem_rede");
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
      {semRede && (
        <div className="flex min-h-screen items-center justify-center bg-bg p-6">
          <div className="w-full max-w-sm space-y-4 text-center" role="alert">
            <h1 className="text-lg font-semibold text-ink">Sem conexão</h1>
            <p className="text-sm text-muted">Confira a internet e tente novamente.</p>
            <Button onClick={tentarNovamente} loading={tentando} className="w-full">
              Tentar novamente
            </Button>
          </div>
        </div>
      )}
      {!abriu && !travado && !semRede && <div className="min-h-screen bg-bg" aria-busy="true" />}
    </>
  );
}
