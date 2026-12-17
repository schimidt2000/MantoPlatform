import { useState } from "react";
import { ChevronRight, ShieldCheck, UserX } from "lucide-react";
import { Card, ConfirmDialog, PageHeader } from "@manto/ui";
import { FaleComAManto, abrirFora } from "@manto/nativo";
import { dataCurta, usePedirExclusaoDaMinhaConta } from "../lib/exclusao";

const LINHA = "flex min-h-[56px] w-full items-center gap-3 px-4 py-3 text-left hover:bg-surface-2";

/**
 * "Minha conta" do Sistema (feature 386, Entrega 3): o que as lojas exigem à vista de quem usa o
 * aplicativo, no navegador também. Privacidade, Fale com a Manto e o pedido de exclusão da própria
 * conta, que vai para o Superadmin sem cortar o acesso (a conta é da empresa).
 */
export function MinhaContaPage() {
  const pedir = usePedirExclusaoDaMinhaConta();
  const [confirmando, setConfirmando] = useState(false);

  const confirmar = () =>
    pedir.mutate(undefined, {
      onSuccess: () => setConfirmando(false),
    });

  return (
    <div className="mx-auto max-w-2xl space-y-4 p-4 sm:p-6">
      <PageHeader title="Minha conta" className="mb-0" />

      <Card>
        <nav aria-label="Ajuda e privacidade" className="divide-y divide-line">
          <button
            type="button"
            className={LINHA}
            // A política mora no Portal; no aplicativo ela abre no navegador e não tira a pessoa do
            // Sistema.
            onClick={() => void abrirFora("/portal/privacidade")}
          >
            <ShieldCheck className="h-5 w-5 shrink-0 text-accent" aria-hidden="true" />
            <span className="min-w-0 flex-1">
              <span className="block text-sm font-medium text-ink">Privacidade</span>
              <span className="block text-sm text-muted">O que a Manto guarda e por quê</span>
            </span>
            <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </button>
          <FaleComAManto />
          <button
            type="button"
            className={LINHA}
            onClick={() => {
              pedir.reset();
              setConfirmando(true);
            }}
          >
            <UserX className="h-5 w-5 shrink-0 text-red" aria-hidden="true" />
            <span className="min-w-0 flex-1">
              <span className="block text-sm font-medium text-red">
                Solicitar exclusão da minha conta
              </span>
              <span className="block text-sm text-muted">O pedido vai para o Superadmin</span>
            </span>
            <ChevronRight className="h-5 w-5 shrink-0 text-muted" aria-hidden="true" />
          </button>
        </nav>
      </Card>

      {pedir.data && !confirmando && (
        <div className="rounded-md bg-green-soft px-4 py-3 text-sm text-green" role="status">
          Pedido de exclusão enviado ao Superadmin, com prazo até {dataCurta(pedir.data.prazo_em)}.
          O seu acesso continua até a conclusão.
        </div>
      )}

      <ConfirmDialog
        open={confirmando}
        title="Solicitar exclusão da sua conta?"
        description={
          <div className="space-y-2">
            <p>
              O pedido vai para o Superadmin, que conclui em até 30 dias. O seu acesso continua até
              lá.
            </p>
            <p>
              Ao concluir, saem o e-mail, a senha, a foto e a data de nascimento, e a conta é
              desativada. Ficam o nome, a chave Pix, as comissões, os salários e o registro de ponto,
              que a lei manda guardar.
            </p>
          </div>
        }
        confirmLabel="Solicitar exclusão"
        destructive
        pending={pedir.isPending}
        error={pedir.isError ? "Não foi possível enviar o pedido. Tente novamente." : null}
        onConfirm={confirmar}
        onOpenChange={setConfirmando}
      />
    </div>
  );
}
