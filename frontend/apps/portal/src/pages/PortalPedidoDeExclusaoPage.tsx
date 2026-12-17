import { useState, type FormEvent, type ReactNode } from "react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { ApiRequestError } from "@manto/api-client";
import { Button, Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { noApp, sairDoApp } from "@manto/nativo";
import { FormError, FormField } from "../components/FormField";
import { OQueSaiEOQueFica } from "../components/OQueSaiEOQueFica";
import { DIAS_PARA_CONCLUIR, dataDoPrazo, usePedidoPelaPagina } from "../lib/exclusao";

/** Moldura das páginas públicas de conta: coluna estreita, sem o menu do Portal. */
export function PaginaPublica({ children }: { children: ReactNode }) {
  return (
    <div className="min-h-screen bg-bg px-4 pb-[calc(env(safe-area-inset-bottom)+1.5rem)] pt-[calc(env(safe-area-inset-top)+1.5rem)]">
      <div className="mx-auto w-full max-w-lg space-y-4">{children}</div>
    </div>
  );
}

const LINK = "font-medium text-accent hover:underline";

/**
 * Página pública de exclusão de conta (feature 386, FR-042): `/portal/excluir-conta`, o endereço que
 * as lojas pedem para quem já desinstalou o app. Também é a confirmação de quem acabou de excluir a
 * conta pelo Portal (chega com o prazo no `state` da navegação).
 *
 * O pedido daqui não confirma se a conta existe, não bloqueia nada e não se liga sozinho a uma
 * ficha: qualquer um pode digitar o CPF de outra pessoa. A Manto confere antes de concluir.
 */
export function PortalPedidoDeExclusaoPage() {
  const location = useLocation();
  const prazo = (location.state as { prazo?: string } | null)?.prazo;
  return prazo ? <ContaEncerrada prazo={prazo} /> : <PedidoSemLogin />;
}

function ContaEncerrada({ prazo }: { prazo: string }) {
  const navigate = useNavigate();
  const [saindo, setSaindo] = useState(false);

  const fechar = () => {
    // No aplicativo, "Fechar" esquece este celular e volta para a escolha entre Sistema e Portal.
    if (noApp()) {
      setSaindo(true);
      void sairDoApp();
      return;
    }
    navigate("/login", { replace: true });
  };

  return (
    <PaginaPublica>
      <Card>
        <CardHeader>
          <CardTitle>Pedido de exclusão recebido</CardTitle>
        </CardHeader>
        <CardContent className="space-y-3 text-sm text-muted">
          <p>
            Seu acesso ao Portal foi encerrado neste aparelho e em qualquer outro. A Manto conclui a
            exclusão dos seus dados até {dataDoPrazo(prazo)}.
          </p>
          <p>Cachê que a Manto ainda deve a você continua sendo pago.</p>
          <Button className="w-full" loading={saindo} onClick={fechar}>
            Fechar
          </Button>
        </CardContent>
      </Card>
    </PaginaPublica>
  );
}

function PedidoSemLogin() {
  const pedir = usePedidoPelaPagina();
  const [identificacao, setIdentificacao] = useState("");
  const [erroDoCampo, setErroDoCampo] = useState<string | undefined>();
  const [erro, setErro] = useState<string | null>(null);
  const [recebido, setRecebido] = useState(false);

  const enviar = (evento: FormEvent) => {
    evento.preventDefault();
    setErro(null);
    if (!identificacao.trim()) {
      setErroDoCampo("Informe o CPF ou o e-mail da conta.");
      return;
    }
    setErroDoCampo(undefined);
    pedir.mutate(identificacao, {
      onSuccess: () => setRecebido(true),
      onError: (falha) => {
        if (falha instanceof ApiRequestError && falha.fields?.identificacao) {
          setErroDoCampo(falha.fields.identificacao);
          return;
        }
        setErro(falha.message || "Não foi possível enviar o pedido. Tente novamente.");
      },
    });
  };

  if (recebido) {
    return (
      <PaginaPublica>
        <Card>
          <CardHeader>
            <CardTitle>Pedido recebido</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3 text-sm text-muted">
            <p>
              Se existir uma conta com esses dados, a Manto confere o pedido, pode falar com você
              para confirmar e conclui a exclusão em até {DIAS_PARA_CONCLUIR} dias.
            </p>
            <p>
              <Link to="/privacidade" className={LINK}>
                Ver a política de privacidade
              </Link>
            </p>
          </CardContent>
        </Card>
      </PaginaPublica>
    );
  }

  return (
    <PaginaPublica>
      <Card>
        <CardHeader>
          <CardTitle>Excluir uma conta da Manto</CardTitle>
          <p className="text-sm text-muted">
            Para artistas do Portal e para a equipe que usa o Sistema da Manto Produções.
          </p>
        </CardHeader>
        <CardContent className="space-y-3 text-sm text-muted">
          <p>
            Consegue entrar? No Portal, abra Minha conta e toque em Excluir minha conta: o acesso é
            encerrado na hora.{" "}
            <Link to="/login" className={LINK}>
              Entrar no Portal
            </Link>
          </p>
          <p>Quem é da equipe pede pelo Sistema, em Minha conta.</p>
          <p>
            Sem acesso? Informe abaixo o CPF ou o e-mail da conta. A Manto confere o pedido e pode
            falar com você para confirmar.
          </p>
        </CardContent>
      </Card>

      <Card>
        <CardContent className="pt-6">
          <OQueSaiEOQueFica />
        </CardContent>
      </Card>

      <Card>
        <CardContent className="pt-6">
          <form onSubmit={enviar} noValidate className="space-y-4">
            <FormField
              label="CPF ou e-mail da conta"
              name="identificacao"
              autoComplete="username"
              inputMode="email"
              value={identificacao}
              onChange={(e) => setIdentificacao(e.target.value)}
              error={erroDoCampo}
            />
            <FormError>{erro}</FormError>
            <Button type="submit" loading={pedir.isPending} className="w-full">
              Pedir a exclusão
            </Button>
          </form>
        </CardContent>
      </Card>

      <p className="text-center text-sm">
        <Link to="/privacidade" className={LINK}>
          Política de privacidade
        </Link>
      </p>
    </PaginaPublica>
  );
}
