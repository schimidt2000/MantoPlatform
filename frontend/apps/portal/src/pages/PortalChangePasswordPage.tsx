import { useState } from "react";
import { Link } from "react-router-dom";
import { useForm, type Resolver } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { ApiRequestError } from "@manto/api-client";
import { Button, Card, CardContent, CardHeader, CardTitle } from "@manto/ui";
import { AuthCard } from "../components/AuthCard";
import { FormError, FormField, FormSuccess } from "../components/FormField";
import { PasswordChecklist } from "../components/PasswordChecklist";
import { useChangePassword } from "../lib/portalAccount";
import {
  changePasswordSchema,
  newPasswordSchema,
  type NewPasswordForm,
} from "../lib/passwordSchema";

/** A senha atual só existe na troca por escolha própria. */
type Formulario = NewPasswordForm & { senha_atual?: string };

const CAMPOS = ["senha_atual", "new_password", "confirm_password"] as const;

/**
 * Troca de senha do artista, em duas situações:
 *
 * - **Primeiro acesso** (padrão): etapa de onboarding servida pelo `OnboardingGate`, não uma rota
 *   que o talento alcança sozinho. Não pede a senha atual: quem chegou aqui acabou de recebê-la.
 * - **Por escolha própria** (`voluntaria`, em `/conta/senha`, feature 386): pede a senha atual. Sem
 *   ela, quem pegasse o celular destravado trocaria a senha e ficaria com a conta. Trocar a senha
 *   desconecta os outros celulares; o que está em uso continua.
 */
export function PortalChangePasswordPage({ voluntaria = false }: { voluntaria?: boolean }) {
  const changePassword = useChangePassword();
  const [formError, setFormError] = useState<string | null>(null);
  const [trocada, setTrocada] = useState(false);

  const {
    register,
    handleSubmit,
    watch,
    reset,
    setError,
    formState: { errors },
  } = useForm<Formulario>({
    resolver: zodResolver(
      voluntaria ? changePasswordSchema : newPasswordSchema,
    ) as Resolver<Formulario>,
  });

  const password = watch("new_password") ?? "";

  const onSubmit = handleSubmit((values) => {
    setFormError(null);
    setTrocada(false);
    changePassword.mutate(values, {
      // No primeiro acesso não há o que fazer aqui: o hook atualiza o cache do talento e o
      // `OnboardingGate` avança sozinho para a próxima etapa pendente (ou libera o app).
      onSuccess: () => {
        if (!voluntaria) return;
        reset();
        setTrocada(true);
      },
      onError: (error) => {
        // Erro de um campo (senha atual errada, senha fraca) aparece no próprio campo.
        if (error instanceof ApiRequestError && error.fields) {
          const doFormulario = CAMPOS.filter((campo) => error.fields?.[campo]);
          for (const campo of doFormulario) setError(campo, { message: error.fields[campo] });
          if (doFormulario.length > 0) return;
        }
        setFormError(error.message);
      },
    });
  });

  const campos = (
    <>
      {voluntaria && (
        <FormField
          label="Senha atual"
          type="password"
          autoComplete="current-password"
          error={errors.senha_atual?.message}
          {...register("senha_atual")}
        />
      )}
      <FormField
        label="Nova senha"
        type="password"
        autoComplete="new-password"
        error={errors.new_password?.message}
        {...register("new_password")}
      />
      <PasswordChecklist password={password} />
      <FormField
        label="Repita a nova senha"
        type="password"
        autoComplete="new-password"
        error={errors.confirm_password?.message}
        {...register("confirm_password")}
      />

      <FormError>{formError}</FormError>
    </>
  );

  if (voluntaria) {
    return (
      <div className="space-y-4 p-4">
        <Card>
          <CardHeader>
            <CardTitle>Trocar a senha</CardTitle>
            <p className="text-sm text-muted">
              Ao trocar, os outros celulares em que você entrou são desconectados. Este continua.
            </p>
          </CardHeader>
          <CardContent>
            <form onSubmit={onSubmit} noValidate className="space-y-4">
              {campos}
              <FormSuccess>{trocada && "Senha trocada."}</FormSuccess>
              <Button type="submit" loading={changePassword.isPending} className="w-full">
                Trocar a senha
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

  return (
    <AuthCard
      title="Crie sua senha"
      subtitle="Por segurança, defina uma senha própria antes de usar o portal."
    >
      <form onSubmit={onSubmit} noValidate className="space-y-4">
        {campos}
        <Button type="submit" loading={changePassword.isPending} className="w-full">
          Salvar e continuar
        </Button>
      </form>
    </AuthCard>
  );
}
