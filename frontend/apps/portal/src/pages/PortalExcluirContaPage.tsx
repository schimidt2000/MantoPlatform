import { useState, type FormEvent } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useQueryClient } from "@tanstack/react-query";
import { ApiRequestError } from "@manto/api-client";
import { Button, Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { FormError, FormField } from "../components/FormField";
import { OQueSaiEOQueFica } from "../components/OQueSaiEOQueFica";
import { useExcluirMinhaConta } from "../lib/exclusao";
import { ME_KEY } from "../lib/portalAuth";

/**
 * "Excluir minha conta" (feature 386, FR-038): a pessoa lê o que sai e o que fica e confirma com a
 * senha. O acesso acaba na hora, aqui e em qualquer outro aparelho; a Manto conclui a exclusão dos
 * dados no prazo. Com a senha errada nada muda e o campo aponta o erro.
 */
export function PortalExcluirContaPage() {
  const excluir = useExcluirMinhaConta();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const [senha, setSenha] = useState("");
  const [erroDaSenha, setErroDaSenha] = useState<string | undefined>();
  const [erro, setErro] = useState<string | null>(null);

  const enviar = (evento: FormEvent) => {
    evento.preventDefault();
    setErro(null);
    if (!senha) {
      setErroDaSenha("Informe a sua senha.");
      return;
    }
    setErroDaSenha(undefined);
    excluir.mutate(senha, {
      onSuccess: ({ prazo_em }) => {
        // A sessão já acabou no servidor: a confirmação fica numa tela sem login.
        navigate("/excluir-conta", { replace: true, state: { prazo: prazo_em } });
        queryClient.setQueryData(ME_KEY, null);
      },
      onError: (falha) => {
        if (falha instanceof ApiRequestError && falha.fields?.senha) {
          setErroDaSenha(falha.fields.senha);
          return;
        }
        setErro(falha.message || "Não foi possível excluir a conta. Tente novamente.");
      },
    });
  };

  return (
    <div className="space-y-4 p-4">
      <Card>
        <CardHeader>
          <CardTitle>Excluir minha conta</CardTitle>
          <p className="text-sm text-muted">
            Você perde o acesso ao Portal na hora, neste celular e em qualquer outro lugar.
          </p>
        </CardHeader>
        <CardContent>
          <OQueSaiEOQueFica />
        </CardContent>
      </Card>

      <Card>
        <CardContent className="pt-6">
          <form onSubmit={enviar} noValidate className="space-y-4">
            <FormField
              label="Confirme com a sua senha"
              name="senha"
              type="password"
              autoComplete="current-password"
              value={senha}
              onChange={(e) => setSenha(e.target.value)}
              error={erroDaSenha}
            />
            <FormError>{erro}</FormError>
            <Button
              type="submit"
              loading={excluir.isPending}
              className="w-full bg-red hover:bg-red/90"
            >
              Excluir minha conta
            </Button>
          </form>
        </CardContent>
      </Card>

      <Link
        to="/conta"
        className="inline-flex min-h-[44px] items-center px-2 text-sm font-medium text-accent hover:underline"
      >
        Voltar para Minha conta
      </Link>
    </div>
  );
}
