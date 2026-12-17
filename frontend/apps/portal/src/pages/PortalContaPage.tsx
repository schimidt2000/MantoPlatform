import { Link } from "react-router-dom";
import { ChevronRight, KeyRound, ShieldCheck, UserX } from "lucide-react";
import { Button, Card } from "@manto/ui";
import { FaleComAManto, InterruptorDaEntradaDireta, InterruptorDosAvisos } from "@manto/nativo";
import { usePortalLogout } from "../lib/portalAuth";

/**
 * "Minha conta" do Portal (feature 386): o que é do acesso do artista, e não do cadastro dele.
 *
 * A senha, a entrada pelo rosto ou digital (só dentro do aplicativo, num celular com biometria), os
 * avisos deste celular (só dentro do aplicativo), e o que as lojas exigem à vista: "Privacidade",
 * "Fale com a Manto" e "Excluir minha conta" (Entrega 3). "Sair" fecha a tela.
 */
export function PortalContaPage() {
  const logout = usePortalLogout();

  return (
    <div className="space-y-4 p-4">
      <h1 className="text-lg font-semibold text-ink">Minha conta</h1>

      <Card>
        <nav aria-label="Acesso" className="divide-y divide-line">
          <Link
            to="/conta/senha"
            className="flex min-h-[56px] items-center gap-3 px-4 py-3 text-left hover:bg-surface-2"
          >
            <KeyRound className="h-5 w-5 shrink-0 text-accent" aria-hidden="true" />
            <span className="min-w-0 flex-1">
              <span className="block text-sm font-medium text-ink">Trocar a senha</span>
              <span className="block text-sm text-muted">Você vai precisar da senha atual</span>
            </span>
            <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </Link>
          {/* Fora do aplicativo o interruptor não desenha nada, e a linha some junto. */}
          <InterruptorDaEntradaDireta tom="claro" className="px-2 py-1.5" />
          <InterruptorDosAvisos
            descricao="Convites e mudanças na sua agenda"
            className="px-2 py-1.5"
          />
        </nav>
      </Card>

      <Card>
        <nav aria-label="Ajuda e privacidade" className="divide-y divide-line">
          <Link
            to="/privacidade"
            className="flex min-h-[56px] items-center gap-3 px-4 py-3 text-left hover:bg-surface-2"
          >
            <ShieldCheck className="h-5 w-5 shrink-0 text-accent" aria-hidden="true" />
            <span className="min-w-0 flex-1">
              <span className="block text-sm font-medium text-ink">Privacidade</span>
              <span className="block text-sm text-muted">O que a Manto guarda e por quê</span>
            </span>
            <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </Link>
          <FaleComAManto />
          <Link
            to="/conta/excluir"
            className="flex min-h-[56px] items-center gap-3 px-4 py-3 text-left hover:bg-surface-2"
          >
            <UserX className="h-5 w-5 shrink-0 text-red" aria-hidden="true" />
            <span className="min-w-0 flex-1">
              <span className="block text-sm font-medium text-red">Excluir minha conta</span>
              <span className="block text-sm text-muted">Encerra o seu acesso ao Portal</span>
            </span>
            <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </Link>
        </nav>
      </Card>

      <Button
        variant="outline"
        className="w-full"
        loading={logout.isPending}
        onClick={() => logout.mutate()}
      >
        Sair
      </Button>
    </div>
  );
}
