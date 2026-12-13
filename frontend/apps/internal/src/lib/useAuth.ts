import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { ApiRequestError, apiFetch } from "@manto/api-client";
import { aposLogin, dadosDoAparelho, noApp, sairDoApp } from "@manto/nativo";
import { desativarAoSair } from "./avisos";
import type { AuthUser } from "./types";

export const ME_KEY = ["auth", "me"] as const;

interface LoginCredentials {
  email: string;
  password: string;
}

/** Perfil restrito (feature 078): só REVENDEDOR_EDUCAMANTO — vê apenas Agenda e EducaManto. */
export function isRevendedorOnly(user: AuthUser | null | undefined): boolean {
  const roles = user?.roles ?? [];
  return roles.length === 1 && roles[0] === "REVENDEDOR_EDUCAMANTO";
}

/**
 * Para onde mandar o usuário depois do login. A Home não faz parte do perfil do revendedor — o
 * servidor recusa os dados dela —, então ele entra direto na Agenda, como já acontecia quando as
 * telas eram Jinja (`_revendedor_guard` redirecionava `/` para `/agenda`).
 */
export function rotaInicial(user: AuthUser | null | undefined): string {
  return isRevendedorOnly(user) ? "/agenda" : "/";
}

/**
 * Busca o usuário autenticado atual (/api/auth/me). `null` quando não há sessão.
 *
 * Só o **401** vira `null`. Erro de rede ou de servidor propaga (feature 386): antes o `catch`
 * engolia tudo, e o celular sem sinal mandava a pessoa para o login, onde ela digitava a senha à
 * toa. Agora o `RequireAuth` mostra "Tentar novamente", como o Portal faz desde a 294.
 */
export function useCurrentUser() {
  return useQuery<AuthUser | null>({
    queryKey: ME_KEY,
    queryFn: async () => {
      try {
        return await apiFetch<AuthUser>("/api/auth/me");
      } catch (erro) {
        if (erro instanceof ApiRequestError && erro.status === 401) return null;
        throw erro;
      }
    },
  });
}

/** Mutation de login; ao suceder, popula o cache do usuário atual. */
export function useLogin() {
  const queryClient = useQueryClient();
  return useMutation<AuthUser, Error, LoginCredentials>({
    mutationFn: async (credentials) => {
      // No aplicativo de celular o login leva `aparelho`: é o que prende a sessão a este celular
      // (feature 386). No navegador vem `null` e o corpo é o de sempre.
      const aparelho = await dadosDoAparelho();
      return apiFetch<AuthUser>("/api/auth/login", {
        method: "POST",
        body: JSON.stringify(aparelho ? { ...credentials, aparelho } : credentials),
      });
    },
    onSuccess: (user) => {
      queryClient.setQueryData(ME_KEY, user);
      // Lembra o lado, para o aplicativo abrir direto no Sistema da próxima vez.
      void aposLogin("sistema");
    },
  });
}

/** Mutation de logout; limpa o cache do usuário atual. */
export function useLogout() {
  const queryClient = useQueryClient();
  return useMutation<void, Error, void>({
    mutationFn: async () => {
      // Antes do logout: o DELETE do aparelho precisa da sessão (feature 332).
      await desativarAoSair();
      // No aplicativo, "Sair" também cancela este celular no servidor, apaga a chave da entrada
      // direta e volta para a escolha entre Sistema e Portal (feature 386).
      if (noApp()) return sairDoApp();
      return apiFetch<void>("/api/auth/logout", { method: "POST" });
    },
    onSuccess: () => {
      queryClient.setQueryData(ME_KEY, null);
    },
  });
}

/**
 * Ativa o "Ver como" (impersonação de papel — SUPERADMIN real, feature 173).
 * Invalida TODAS as queries no sucesso: qualquer dado sensível a RBAC refaz o
 * fetch sob a nova sessão.
 */
export function useImpersonate() {
  const queryClient = useQueryClient();
  return useMutation<AuthUser, Error, string>({
    mutationFn: (role) =>
      apiFetch<AuthUser>("/api/auth/impersonate", {
        method: "POST",
        body: JSON.stringify({ role }),
      }),
    onSuccess: (user) => {
      queryClient.setQueryData(ME_KEY, user);
      void queryClient.invalidateQueries();
    },
  });
}

/** Limpa o "Ver como" e volta ao papel real (idempotente no servidor). */
export function useImpersonateReset() {
  const queryClient = useQueryClient();
  return useMutation<AuthUser, Error, void>({
    mutationFn: () => apiFetch<AuthUser>("/api/auth/impersonate", { method: "DELETE" }),
    onSuccess: (user) => {
      queryClient.setQueryData(ME_KEY, user);
      void queryClient.invalidateQueries();
    },
  });
}
