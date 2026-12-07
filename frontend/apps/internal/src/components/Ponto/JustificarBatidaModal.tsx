import { useEffect, useRef, useState, type FormEvent } from "react";
import {
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@manto/ui";
import {
  erroDoCampo,
  foraDoHorarioDoErro,
  mensagemDoErro,
  type ForaDoHorario,
  type TipoDeBatida,
} from "../../lib/ponto";
import { ERRO, LABEL, TEXTAREA } from "./campos";
import { ROTULO_DA_BATIDA, VERBO_DA_BATIDA } from "./formatos";

/** O mesmo teto do servidor (`K.JUSTIFICATIVA_MAXIMO`): o campo não deixa passar, o erro de campo nem chega. */
const MAXIMO = 500;

interface Props {
  open: boolean;
  tipo: TipoDeBatida;
  fora: ForaDoHorario | null;
  enviando: boolean;
  /** O erro do reenvio com o motivo; o 409 que abriu o pedido não conta como erro. */
  erro: unknown;
  onConfirmar: (justificativa: string) => void;
  onCancelar: () => void;
}

function titulo(tipo: TipoDeBatida, fora: ForaDoHorario | null): string {
  const rotulo = ROTULO_DA_BATIDA[tipo];
  // Sem o sentido (extra ausente), o título ainda diz o que está acontecendo.
  return fora?.sentido ? `${rotulo} ${fora.sentido} do horário` : `${rotulo} fora do horário`;
}

function corpo(tipo: TipoDeBatida, fora: ForaDoHorario | null): string {
  const pedido = "Informe o motivo para registrar a batida.";
  if (!fora?.previsto || !fora.agora) return pedido;
  return `Sua ${ROTULO_DA_BATIDA[tipo].toLowerCase()} está prevista para as ${fora.previsto} e agora são ${fora.agora}. ${pedido}`;
}

/**
 * O pedido do motivo da batida fora do horário (feature 376, FR-011). Não é erro, é pergunta: a
 * batida espera aqui, com a posição já lida, e só é registrada quando a pessoa confirma com o
 * motivo. Cancelar não registra nada. Enquanto envia, o diálogo não fecha: fechar no meio deixaria
 * a pessoa sem saber se a batida entrou.
 */
export function JustificarBatidaModal({ open, tipo, fora, enviando, erro, onConfirmar, onCancelar }: Props) {
  const [texto, setTexto] = useState("");
  const campo = useRef<HTMLTextAreaElement>(null);
  const erroNoCampo = erroDoCampo(erro, "justificativa");
  // O 409 que pede o motivo (e o que volta igual) não é falha a mostrar; o erro do campo já aparece
  // sob o campo. Sobra o que não tem lugar próprio: rede, servidor fora.
  const erroGeral =
    erro && !foraDoHorarioDoErro(erro) && !erroNoCampo
      ? mensagemDoErro(erro, "Não foi possível bater o ponto. Tente novamente.")
      : null;
  const vazio = texto.trim().length === 0;

  useEffect(() => {
    if (open) setTexto("");
  }, [open]);

  // Erro de validação leva o foco ao campo (Princípio V), sem apagar o que foi escrito.
  useEffect(() => {
    if (erroNoCampo) campo.current?.focus();
  }, [erroNoCampo]);

  const enviar = (evento: FormEvent) => {
    evento.preventDefault();
    if (vazio || enviando) return;
    onConfirmar(texto.trim());
  };

  return (
    <Dialog
      open={open}
      onOpenChange={(aberto) => {
        if (!aberto && !enviando) onCancelar();
      }}
    >
      {/* O Radix leva o foco ao primeiro elemento focável ao abrir: o campo vem antes dos botões
          (e do "X", que o `DialogContent` põe por último) justamente para o foco cair nele. */}
      <DialogContent open={open}>
        <form onSubmit={enviar}>
          <DialogHeader>
            <DialogTitle>{titulo(tipo, fora)}</DialogTitle>
            <DialogDescription>{corpo(tipo, fora)}</DialogDescription>
          </DialogHeader>
          <div>
            <label className={LABEL} htmlFor="justificativa-motivo">
              Motivo
            </label>
            <textarea
              id="justificativa-motivo"
              ref={campo}
              className={TEXTAREA}
              rows={3}
              maxLength={MAXIMO}
              value={texto}
              placeholder="Ex.: consulta médica, combinado com o RH"
              aria-invalid={erroNoCampo ? true : undefined}
              aria-describedby={erroNoCampo ? "justificativa-erro" : undefined}
              onChange={(e) => setTexto(e.target.value)}
            />
            {erroNoCampo && (
              <p id="justificativa-erro" className={ERRO}>
                {erroNoCampo}
              </p>
            )}
          </div>
          {erroGeral && (
            <p className="mt-3 text-sm text-red" role="alert">
              {erroGeral}
            </p>
          )}
          <DialogFooter>
            <Button type="button" variant="outline" disabled={enviando} onClick={onCancelar}>
              Cancelar
            </Button>
            <Button type="submit" loading={enviando} disabled={vazio}>
              {VERBO_DA_BATIDA[tipo]}
            </Button>
          </DialogFooter>
        </form>
      </DialogContent>
    </Dialog>
  );
}
