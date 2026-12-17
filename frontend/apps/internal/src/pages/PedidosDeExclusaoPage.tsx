import { useState } from "react";
import { Link } from "react-router-dom";
import { ApiRequestError } from "@manto/api-client";
import {
  Badge,
  Button,
  Card,
  ConfirmDialog,
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  PageHeader,
  Skeleton,
} from "@manto/ui";
import {
  dataCurta,
  useAcaoNoPedido,
  usePedidosDeExclusao,
  type PedidoDeExclusao,
  type QuemPediu,
} from "../lib/exclusao";

const QUEM: Record<QuemPediu, string> = {
  artista: "Artista",
  equipe: "Equipe",
  pagina: "Página pública",
};

const O_QUE_SAI: Record<"artista" | "equipe", string> = {
  artista:
    "Saem as fotos, os documentos, o telefone, o e-mail, a data de nascimento, as medidas, o carro e a CNH, a senha e os comentários das avaliações. Ficam o nome, o CPF, a chave Pix e os cachês, que a lei manda guardar.",
  equipe:
    "A conta é desativada. Saem o e-mail, a senha, a foto e a data de nascimento. Ficam o nome, a chave Pix, as comissões, os salários e o registro de ponto, que a lei manda guardar.",
};

function mensagem(erro: unknown, padrao: string): string {
  return erro instanceof ApiRequestError && erro.message ? erro.message : padrao;
}

/** CPF só com dígitos vira `123.456.789-09`; e-mail fica como veio. */
function identificacaoLegivel(valor: string | null): string {
  if (!valor) return "Sem identificação";
  if (/^\d{11}$/.test(valor)) {
    return `CPF ${valor.slice(0, 3)}.${valor.slice(3, 6)}.${valor.slice(6, 9)}-${valor.slice(9)}`;
  }
  return valor;
}

/**
 * Pedidos de exclusão de conta (feature 386, FR-040): só o Superadmin real. O pedido do Portal já
 * chega com o acesso do artista bloqueado; o da equipe, não. O da página pública chega sem dono:
 * confira os dados com a pessoa e ligue à ficha certa antes de concluir, porque qualquer um pode
 * digitar o CPF de outra pessoa.
 */
export function PedidosDeExclusaoPage() {
  const pedidos = usePedidosDeExclusao();
  const proibido = pedidos.error instanceof ApiRequestError && pedidos.error.status === 403;
  const abertos = (pedidos.data ?? []).filter((p) => p.situacao === "aberto");
  const fechados = (pedidos.data ?? []).filter((p) => p.situacao !== "aberto");

  return (
    <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
      <PageHeader title="Pedidos de exclusão" className="mb-0" />

      {pedidos.isLoading && (
        <div className="space-y-2">
          {[0, 1].map((i) => (
            <Skeleton key={i} className="h-28 w-full" />
          ))}
        </div>
      )}
      {pedidos.isError && (
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          {proibido
            ? "Só o Superadmin vê os pedidos de exclusão."
            : "Não foi possível carregar os pedidos. Tente novamente."}
        </div>
      )}

      {pedidos.data && (
        <>
          <section className="space-y-2">
            <h2 className="text-sm font-semibold text-ink">Em aberto ({abertos.length})</h2>
            {abertos.length === 0 ? (
              <p className="text-sm text-muted">Nenhum pedido em aberto.</p>
            ) : (
              abertos.map((p) => <PedidoAberto key={p.id} pedido={p} />)
            )}
          </section>

          {fechados.length > 0 && (
            <section className="space-y-2">
              <h2 className="text-sm font-semibold text-ink">Concluídos e recusados</h2>
              {fechados.map((p) => (
                <PedidoFechado key={p.id} pedido={p} />
              ))}
            </section>
          )}
        </>
      )}
    </div>
  );
}

function Cabecalho({ pedido }: { pedido: PedidoDeExclusao }) {
  const ficha =
    pedido.talent_id != null
      ? `/talents/${pedido.talent_id}`
      : pedido.user_id != null
        ? `/admin/usuarios/${pedido.user_id}`
        : null;
  const nome = pedido.nome ?? identificacaoLegivel(pedido.identificacao);
  return (
    <div className="flex items-start justify-between gap-2">
      <div className="min-w-0">
        {ficha ? (
          <Link to={ficha} className="break-words font-medium text-accent hover:underline">
            {nome}
          </Link>
        ) : (
          <span className="break-words font-medium text-ink">{nome}</span>
        )}
        {pedido.origem === "pagina" && pedido.nome && (
          <p className="break-words text-xs text-muted">
            Pedido pela página com {identificacaoLegivel(pedido.identificacao)}
          </p>
        )}
      </div>
      <Badge tone={pedido.quem === "pagina" ? "gold" : "neutral"} className="shrink-0">
        {QUEM[pedido.quem]}
      </Badge>
    </div>
  );
}

function PedidoAberto({ pedido }: { pedido: PedidoDeExclusao }) {
  const acao = useAcaoNoPedido(pedido.id);
  const [concluindo, setConcluindo] = useState(false);
  const [recusando, setRecusando] = useState(false);
  const semDono = pedido.talent_id == null && pedido.user_id == null;
  const tipo = pedido.talent_id != null ? "artista" : "equipe";

  return (
    <Card className="space-y-3 p-4">
      <Cabecalho pedido={pedido} />
      <p className="flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-muted">
        <span>Pedido em {dataCurta(pedido.criado_em)}</span>
        <span>Prazo {dataCurta(pedido.prazo_em)}</span>
        {pedido.atrasado && <Badge tone="red">Prazo vencido</Badge>}
      </p>
      {pedido.quem === "artista" && pedido.origem === "app" && (
        <p className="text-sm text-muted">O acesso ao Portal já está bloqueado.</p>
      )}

      {semDono && (
        <Candidatos pedido={pedido} ligando={acao.isPending} aoLigar={(corpo) => acao.mutate(corpo)} />
      )}
      {acao.isError && !concluindo && !recusando && (
        <p className="rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="alert">
          {mensagem(acao.error, "Não foi possível ligar o pedido. Tente novamente.")}
        </p>
      )}

      <div className="flex flex-wrap gap-2">
        <Button
          size="sm"
          className="bg-red hover:bg-red/90"
          disabled={semDono}
          onClick={() => {
            acao.reset();
            setConcluindo(true);
          }}
        >
          Concluir exclusão
        </Button>
        <Button
          size="sm"
          variant="outline"
          onClick={() => {
            acao.reset();
            setRecusando(true);
          }}
        >
          Recusar
        </Button>
      </div>

      {!semDono && (
        <ConfirmDialog
          open={concluindo}
          title={`Concluir a exclusão de ${pedido.nome ?? "esta conta"}?`}
          description={<p>{O_QUE_SAI[tipo]} Não pode ser desfeito.</p>}
          confirmLabel="Concluir exclusão"
          destructive
          pending={acao.isPending}
          error={acao.isError ? mensagem(acao.error, "Não foi possível concluir. Tente novamente.") : null}
          onConfirm={() => acao.mutate({ acao: "concluir" }, { onSuccess: () => setConcluindo(false) })}
          onOpenChange={setConcluindo}
        />
      )}
      <DialogoDeRecusa
        aberto={recusando}
        pedido={pedido}
        pendente={acao.isPending}
        erro={acao.isError ? mensagem(acao.error, "Não foi possível recusar. Tente novamente.") : null}
        aoRecusar={(motivo) =>
          acao.mutate({ acao: "recusar", motivo }, { onSuccess: () => setRecusando(false) })
        }
        aoFechar={() => setRecusando(false)}
      />
    </Card>
  );
}

function Candidatos({
  pedido,
  ligando,
  aoLigar,
}: {
  pedido: PedidoDeExclusao;
  ligando: boolean;
  aoLigar: (corpo: { acao: "ligar"; talent_id?: number; user_id?: number }) => void;
}) {
  const candidatos = pedido.candidatos ?? [];
  if (candidatos.length === 0) {
    return (
      <p className="text-sm text-muted">
        Nenhuma ficha encontrada com estes dados. Confira com a pessoa ou recuse informando o
        motivo.
      </p>
    );
  }
  return (
    <div className="space-y-2">
      <p className="text-sm text-muted">
        Fichas com estes dados. Confirme com a pessoa antes de ligar o pedido:
      </p>
      {candidatos.map((c) => (
        <div
          key={`${c.tipo}-${c.id}`}
          className="flex flex-wrap items-center justify-between gap-2 rounded-md border border-line px-3 py-2"
        >
          <span className="min-w-0 break-words text-sm text-ink">
            {c.nome} <span className="text-muted">({c.tipo === "artista" ? "artista" : "equipe"})</span>
          </span>
          <Button
            size="sm"
            variant="outline"
            loading={ligando}
            onClick={() =>
              aoLigar(
                c.tipo === "artista"
                  ? { acao: "ligar", talent_id: c.id }
                  : { acao: "ligar", user_id: c.id },
              )
            }
          >
            Ligar a esta ficha
          </Button>
        </div>
      ))}
    </div>
  );
}

function DialogoDeRecusa({
  aberto,
  pedido,
  pendente,
  erro,
  aoRecusar,
  aoFechar,
}: {
  aberto: boolean;
  pedido: PedidoDeExclusao;
  pendente: boolean;
  erro: string | null;
  aoRecusar: (motivo: string) => void;
  aoFechar: () => void;
}) {
  const [motivo, setMotivo] = useState("");
  const [faltaMotivo, setFaltaMotivo] = useState(false);
  const id = `motivo-recusa-${pedido.id}`;

  const recusar = () => {
    if (!motivo.trim()) {
      setFaltaMotivo(true);
      return;
    }
    setFaltaMotivo(false);
    aoRecusar(motivo.trim());
  };

  return (
    <Dialog open={aberto} onOpenChange={(abrir) => !abrir && aoFechar()}>
      <DialogContent open={aberto}>
        <DialogHeader>
          <DialogTitle>Recusar o pedido</DialogTitle>
        </DialogHeader>
        <div className="space-y-2 text-sm">
          {pedido.quem === "artista" && (
            <p className="text-muted">O artista volta a entrar no Portal.</p>
          )}
          <label htmlFor={id} className="block font-medium text-ink">
            Motivo
          </label>
          <textarea
            id={id}
            className="h-24 w-full resize-y rounded-md border border-line bg-panel px-3 py-2 text-sm text-ink"
            value={motivo}
            maxLength={300}
            aria-invalid={faltaMotivo || undefined}
            onChange={(e) => setMotivo(e.target.value)}
            placeholder="Ex.: a pessoa confirmou por telefone que o pedido foi engano."
          />
          {faltaMotivo && (
            <p className="text-red" role="alert">
              Informe o motivo da recusa.
            </p>
          )}
          {erro && (
            <p className="rounded-md bg-red-soft px-3 py-2 text-red" role="alert">
              {erro}
            </p>
          )}
        </div>
        <DialogFooter>
          <Button variant="outline" onClick={aoFechar} disabled={pendente}>
            Cancelar
          </Button>
          <Button loading={pendente} onClick={recusar}>
            Recusar o pedido
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

function PedidoFechado({ pedido }: { pedido: PedidoDeExclusao }) {
  const concluido = pedido.situacao === "concluido";
  return (
    <Card className="space-y-1.5 p-4">
      <Cabecalho pedido={pedido} />
      <p className="flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-muted">
        <Badge tone={concluido ? "green" : "neutral"}>{concluido ? "Concluído" : "Recusado"}</Badge>
        {pedido.concluido_em && <span>em {dataCurta(pedido.concluido_em)}</span>}
      </p>
      {pedido.motivo_recusa && (
        <p className="break-words text-sm text-muted">Motivo: {pedido.motivo_recusa}</p>
      )}
    </Card>
  );
}
