import { useEffect, useState, type FormEvent } from "react";
import { ApiRequestError } from "@manto/api-client";
import {
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@manto/ui";
import { useSalvarPacote, type PacoteDetalhe, type PacoteInput } from "../../lib/valoresFechados";
import { CAMPO, ErroDoCampo, LABEL } from "./campos";

interface PacoteFormDialogProps {
  open: boolean;
  /** `null` = pacote novo. */
  pacote: PacoteDetalhe | null;
  onClose: () => void;
  onSalvo: (pacote: PacoteDetalhe) => void;
}

const EM_BRANCO: PacoteInput = { nome: "", inicio: "", fim: "", data_pagamento: null };

/** Nome, período e data do pagamento do pacote (feature 401). */
export function PacoteFormDialog({ open, pacote, onClose, onSalvo }: PacoteFormDialogProps) {
  const salvar = useSalvarPacote();
  const [valores, setValores] = useState<PacoteInput>(EM_BRANCO);
  const [erros, setErros] = useState<Record<string, string>>({});
  const [erroGeral, setErroGeral] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;
    setValores(
      pacote
        ? {
            nome: pacote.nome,
            inicio: pacote.inicio,
            fim: pacote.fim,
            data_pagamento: pacote.data_pagamento,
          }
        : EM_BRANCO,
    );
    setErros({});
    setErroGeral(null);
    // Só ao abrir: um refetch com o diálogo aberto não pode apagar o que foi digitado.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  const set = (chave: keyof PacoteInput, valor: string) => {
    setValores((v) => ({ ...v, [chave]: chave === "data_pagamento" ? valor || null : valor }));
    setErros(({ [chave]: _fora, ...resto }) => resto);
  };

  const enviar = (e: FormEvent) => {
    e.preventDefault();
    setErroGeral(null);
    salvar.mutate(
      { ...valores, nome: valores.nome.trim(), id: pacote?.id },
      {
        onSuccess: onSalvo,
        onError: (erro) => {
          if (erro instanceof ApiRequestError && erro.fields && Object.keys(erro.fields).length)
            setErros(erro.fields);
          else setErroGeral(erro.message || "Não foi possível salvar. Tente novamente.");
        },
      },
    );
  };

  return (
    <Dialog open={open} onOpenChange={(proximo) => !proximo && !salvar.isPending && onClose()}>
      <DialogContent open={open} className="max-w-md">
        <DialogHeader>
          <DialogTitle>{pacote ? "Alterar pacote" : "Novo pacote"}</DialogTitle>
          <DialogDescription>
            O pacote reúne os eventos de um período. Depois você insere as pessoas e o valor de cada uma.
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={enviar} className="space-y-4" noValidate>
          <div>
            <label className={LABEL} htmlFor="pacote-nome">
              Nome
            </label>
            <input
              id="pacote-nome"
              className={CAMPO}
              value={valores.nome}
              maxLength={80}
              placeholder="Natal 2026"
              aria-invalid={Boolean(erros.nome)}
              onChange={(e) => set("nome", e.target.value)}
            />
            <ErroDoCampo texto={erros.nome} />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div className="min-w-0">
              <label className={LABEL} htmlFor="pacote-inicio">
                Do dia
              </label>
              <input
                id="pacote-inicio"
                type="date"
                className={CAMPO}
                value={valores.inicio}
                aria-invalid={Boolean(erros.inicio)}
                onChange={(e) => set("inicio", e.target.value)}
              />
              <ErroDoCampo texto={erros.inicio} />
            </div>
            <div className="min-w-0">
              <label className={LABEL} htmlFor="pacote-fim">
                Até o dia
              </label>
              <input
                id="pacote-fim"
                type="date"
                className={CAMPO}
                value={valores.fim}
                aria-invalid={Boolean(erros.fim)}
                onChange={(e) => set("fim", e.target.value)}
              />
              <ErroDoCampo texto={erros.fim} />
            </div>
          </div>
          <div>
            <label className={LABEL} htmlFor="pacote-pagamento">
              Data do pagamento (opcional)
            </label>
            <input
              id="pacote-pagamento"
              type="date"
              className={CAMPO}
              value={valores.data_pagamento ?? ""}
              aria-invalid={Boolean(erros.data_pagamento)}
              onChange={(e) => set("data_pagamento", e.target.value)}
            />
            <p className="mt-1 text-xs text-muted">Sem data, vale o dia do último evento de cada pessoa.</p>
            <ErroDoCampo texto={erros.data_pagamento} />
          </div>
          {erroGeral && (
            <p className="rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
              {erroGeral}
            </p>
          )}
          <DialogFooter>
            <Button type="button" variant="outline" disabled={salvar.isPending} onClick={onClose}>
              Cancelar
            </Button>
            <Button type="submit" loading={salvar.isPending}>
              Salvar
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
}
