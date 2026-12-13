import { useState } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { motion, useReducedMotion } from "framer-motion";
import { useNavigate, useSearchParams } from "react-router-dom";
import { Button, Card, CardContent, CardHeader, CardTitle, Input } from "@manto/ui";
import { noApp, voltarParaAEscolha } from "@manto/nativo";
import { AuthLink } from "../components/AuthCard";
import { DESTINO_PARAM, destinoSeguro } from "../lib/destino";
import { usePortalLogin } from "../lib/portalAuth";

const loginSchema = z.object({
  login: z.string().min(1, "Informe seu CPF ou e-mail"),
  password: z.string().min(1, "Informe sua senha"),
});

type LoginForm = z.infer<typeof loginSchema>;

export function PortalLoginPage() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const destino = destinoSeguro(params.get(DESTINO_PARAM));
  const login = usePortalLogin();
  const reduceMotion = useReducedMotion();
  const [formError, setFormError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<LoginForm>({ resolver: zodResolver(loginSchema) });

  const onSubmit = handleSubmit((values) => {
    setFormError(null);
    login.mutate(values, {
      // Troca de senha e aceite de termos agora são telas deste app (feature 191): navega
      // para a agenda (ou para o destino pedido, feature 293) e deixa o `OnboardingGate`
      // interceptar se houver etapa pendente — quem nunca aceitou os termos aceita primeiro e
      // só então cai no destino.
      onSuccess: () => navigate(destino ?? "/agenda", { replace: true }),
      onError: (error) => setFormError(error.message),
    });
  });

  return (
    <div className="flex min-h-screen items-center justify-center bg-bg p-4">
      <motion.div
        initial={reduceMotion ? false : { opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.25, ease: "easeOut" }}
        className="w-full max-w-sm"
      >
        <Card>
          <CardHeader>
            <CardTitle>Portal do Artista</CardTitle>
            <p className="text-sm text-muted">Entre com seu CPF (ou e-mail) e senha.</p>
          </CardHeader>
          <CardContent>
            <form onSubmit={onSubmit} noValidate className="space-y-4">
              <div className="space-y-1">
                <label htmlFor="login" className="text-sm font-medium text-ink">
                  CPF ou e-mail
                </label>
                <Input
                  id="login"
                  type="text"
                  autoComplete="username"
                  inputMode="text"
                  aria-invalid={errors.login ? true : undefined}
                  {...register("login")}
                />
                {errors.login && (
                  <p className="text-sm text-red" role="alert">
                    {errors.login.message}
                  </p>
                )}
              </div>

              <div className="space-y-1">
                <label htmlFor="password" className="text-sm font-medium text-ink">
                  Senha
                </label>
                <Input
                  id="password"
                  type="password"
                  autoComplete="current-password"
                  aria-invalid={errors.password ? true : undefined}
                  {...register("password")}
                />
                {errors.password && (
                  <p className="text-sm text-red" role="alert">
                    {errors.password.message}
                  </p>
                )}
              </div>

              {formError && (
                <div className="rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
                  {formError}
                </div>
              )}

              <Button type="submit" loading={login.isPending} className="w-full">
                Entrar
              </Button>
            </form>
          </CardContent>
        </Card>

        <div className="mt-4 flex flex-col items-center text-sm text-muted">
          <AuthLink to="/forgot-password">Esqueci minha senha</AuthLink>
          <span>
            Primeiro acesso? <AuthLink to="/first-access">Criar minha senha</AuthLink>
          </span>
          {/* Só no aplicativo de celular (feature 386): quem escolheu o lado errado volta à escolha. */}
          {noApp() && (
            <button
              type="button"
              onClick={() => void voltarParaAEscolha()}
              className="mt-2 min-h-11 px-3 font-medium text-accent hover:underline"
            >
              Voltar para a escolha
            </button>
          )}
        </div>
      </motion.div>
    </div>
  );
}
