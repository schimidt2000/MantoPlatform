import { useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import {
  Button,
  Card,
  CardContent,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Input,
  PageHeader,
  Skeleton,
} from "@manto/ui";
import { formatBRL, MoneyInput } from "@manto/money";
import { CertificadoCreditoDialog } from "../components/creditos/CertificadoCreditoDialog";
import { SituacaoDoCreditoBadge } from "../components/creditos/SituacaoDoCreditoBadge";
import {
  dataBr,
  useCredito,
  useCreditos,
  useDesfazerUso,
  useDevolverCredito,
  useEncerrarCredito,
  useProrrogarCredito,
  type CertificadoDoCredito,
  type CreditoDetalhe,
  type MovimentoDoCredito,
} from "../lib/creditos";

const LABEL = "mb-1 block text-xs font-semibold uppercase text-muted";
const FIELD =
  "h-10 w-full rounded-md border border-line bg-panel px-3 text-sm text-ink focus:outline-none focus:ring-2 focus:ring-blue";

function brl(v: number): string {
  return `R$ ${formatBRL(v)}`;
}

function descreverMovimento(m: MovimentoDoCredito): string {
  switch (m.tipo) {
    case "criacao":
      return "Crédito criado";
    case "uso":
      return "Usado em festa";
    case "estorno_uso":
      return "Uso desfeito";
    case "devolucao":
      return "Devolvido por PIX";
    case "prorrogacao":
      return `Validade de ${dataBr(m.de)} para ${dataBr(m.ate)}`;
    case "encerramento":
      return "Encerrado sem uso";
    default:
      return m.tipo;
  }
}

type Acao = "prorrogar" | "devolver" | "encerrar";

/** O formulário da decisão do Superadmin, dentro do detalhe. */
function FormularioDaAcao({ credito, acao, onFim }: { credito: CreditoDetalhe; acao: Acao; onFim: (aviso?: string) => void }) {
  const prorrogar = useProrrogarCredito(credito.id);
  const devolver = useDevolverCredito(credito.id);
  const encerrar = useEncerrarCredito(credito.id);
  const [validade, setValidade] = useState("");
  const [valor, setValor] = useState(credito.saldo);
  const [nome, setNome] = useState(credito.cliente.nome);
  const [pix, setPix] = useState("");
  const [motivo, setMotivo] = useState("");
  const mutacao = { prorrogar, devolver, encerrar }[acao];
  const erros = mutacao.error?.fields ?? {};
  const pronto =
    acao === "prorrogar"
      ? Boolean(validade)
      : acao === "devolver"
        ? valor > 0 && valor <= credito.saldo && Boolean(nome.trim() && pix.trim())
        : Boolean(motivo.trim());

  function confirmar() {
    if (acao === "prorrogar") prorrogar.mutate({ validade }, { onSuccess: () => onFim("Validade alterada.") });
    if (acao === "devolver")
      devolver.mutate(
        { valor, nome: nome.trim(), pix: pix.trim(), ...(motivo.trim() ? { motivo: motivo.trim() } : {}) },
        { onSuccess: () => onFim("Devolução lançada na Planilha de Pagamentos.") },
      );
    if (acao === "encerrar") encerrar.mutate({ motivo: motivo.trim() }, { onSuccess: () => onFim("Crédito encerrado.") });
  }

  return (
    <div className="space-y-3 rounded-md border border-line bg-surface-2 p-3 text-sm">
      {acao === "prorrogar" && (
        <div>
          <label className={LABEL} htmlFor="credito-nova-validade">
            Nova validade
          </label>
          <Input id="credito-nova-validade" type="date" value={validade} onChange={(e) => setValidade(e.target.value)} />
        </div>
      )}
      {acao === "devolver" && (
        <div className="grid gap-3 sm:grid-cols-3">
          <div>
            <label className={LABEL} htmlFor="credito-devolver-valor">
              Valor a devolver
            </label>
            <MoneyInput id="credito-devolver-valor" className={FIELD} value={valor} onValueChange={setValor} />
          </div>
          <div>
            <label className={LABEL} htmlFor="credito-devolver-nome">
              Quem recebe
            </label>
            <Input id="credito-devolver-nome" value={nome} maxLength={200} onChange={(e) => setNome(e.target.value)} />
          </div>
          <div>
            <label className={LABEL} htmlFor="credito-devolver-pix">
              PIX
            </label>
            <Input id="credito-devolver-pix" value={pix} maxLength={120} onChange={(e) => setPix(e.target.value)} />
          </div>
        </div>
      )}
      {acao === "encerrar" && (
        <p className="text-ink">
          Os {brl(credito.saldo)} deixam de valer para a cliente e entram como receita da Manto.
          {credito.comissao_do_encerramento > 0
            ? ` Gera ${brl(credito.comissao_do_encerramento)} de comissão.`
            : " Não gera comissão."}{" "}
          Não pode ser desfeito.
        </p>
      )}
      {acao !== "prorrogar" && (
        <div>
          <label className={LABEL} htmlFor="credito-motivo">
            {acao === "encerrar" ? "Motivo" : "Motivo (opcional)"}
          </label>
          <Input id="credito-motivo" value={motivo} onChange={(e) => setMotivo(e.target.value)} />
        </div>
      )}
      {mutacao.isError && (
        <p className="text-red" role="alert">
          {Object.values(erros).join(" ") || mutacao.error?.message}
        </p>
      )}
      <div className="flex flex-wrap gap-2">
        <Button size="sm" loading={mutacao.isPending} disabled={!pronto} onClick={confirmar}>
          {acao === "prorrogar" ? "Salvar validade" : acao === "devolver" ? "Devolver por PIX" : "Encerrar crédito"}
        </Button>
        <Button size="sm" variant="ghost" onClick={() => onFim()}>
          Cancelar
        </Button>
      </div>
    </div>
  );
}

function DetalheDialog({ id, onClose }: { id: number | null; onClose: () => void }) {
  const query = useCredito(id);
  const desfazer = useDesfazerUso();
  const [acao, setAcao] = useState<Acao | null>(null);
  const [aviso, setAviso] = useState("");
  const [certificado, setCertificado] = useState<CertificadoDoCredito | null>(null);
  const credito = query.data;

  return (
    <Dialog open={id !== null} onOpenChange={(aberto) => !aberto && onClose()}>
      <DialogContent open={id !== null} className="max-w-xl">
        <DialogHeader>
          <DialogTitle>{credito ? `Crédito ${credito.numero}` : "Crédito"}</DialogTitle>
          <DialogDescription>
            {credito ? `${credito.cliente.nome} · saldo ${brl(credito.saldo)}` : "Saldo, validade e histórico."}
          </DialogDescription>
        </DialogHeader>
        {query.isLoading && <Skeleton className="h-40 w-full" />}
        {query.isError && (
          <p className="text-sm text-red" role="alert">
            Não foi possível carregar o crédito. Tente novamente.
          </p>
        )}
        {credito && (
          <div className="max-h-[65vh] space-y-3 overflow-y-auto pr-1 text-sm">
            <div className="flex flex-wrap items-center gap-2 text-muted">
              <SituacaoDoCreditoBadge credito={credito} />
              <span>
                {brl(credito.valor)} no início · válido até {dataBr(credito.validade)}
              </span>
            </div>
            <p className="text-ink">
              Veio {credito.tipo === "reducao" ? "da redução" : "do cancelamento"} de{" "}
              {credito.origem.id ? (
                <Link to={`/events/${credito.origem.id}?aba=comercial`} className="text-blue underline">
                  {credito.origem.titulo}
                </Link>
              ) : (
                credito.origem.titulo
              )}
              {credito.origem.data ? `, festa de ${dataBr(credito.origem.data)}` : ""}.{" "}
              <Link to={`/clientes/${credito.cliente.id}`} className="text-blue underline">
                Ver ficha da cliente
              </Link>
            </p>
            {aviso && (
              <p className="text-green" role="status">
                {aviso}
              </p>
            )}
            {credito.saldo > 0 && !acao && (
              <div className="flex flex-wrap gap-2">
                <Button size="sm" onClick={() => setCertificado(credito.certificado)}>
                  Ver certificado
                </Button>
                {credito.pode_decidir && (
                  <>
                    <Button size="sm" variant="outline" onClick={() => setAcao("prorrogar")}>
                      Alterar validade
                    </Button>
                    <Button size="sm" variant="outline" onClick={() => setAcao("devolver")}>
                      Devolver por PIX
                    </Button>
                    <Button size="sm" variant="ghost" className="text-red" onClick={() => setAcao("encerrar")}>
                      Encerrar
                    </Button>
                  </>
                )}
              </div>
            )}
            {acao && (
              <FormularioDaAcao
                key={acao}
                credito={credito}
                acao={acao}
                onFim={(texto) => {
                  setAcao(null);
                  setAviso(texto ?? "");
                }}
              />
            )}
            <div>
              <p className={LABEL}>Extrato</p>
              <ul className="divide-y divide-line">
                {credito.extrato.map((m) => (
                  <li key={m.id} className="flex flex-wrap items-start justify-between gap-2 py-2">
                    <span className="min-w-0 text-ink">
                      {descreverMovimento(m)}
                      {m.evento && (
                        <>
                          {": "}
                          <Link to={`/events/${m.evento.id}?aba=comercial`} className="text-blue underline">
                            {m.evento.titulo}
                          </Link>
                        </>
                      )}
                      <span className="block text-xs text-muted">
                        {dataBr(m.em)}
                        {m.por ? ` por ${m.por}` : ""}
                        {m.motivo ? ` · ${m.motivo}` : ""}
                        {m.comissao ? ` · comissão ${brl(m.comissao)}` : ""}
                      </span>
                    </span>
                    <span className="flex items-center gap-2">
                      {m.valor !== 0 && (
                        <span className="tabular-nums text-ink">
                          {m.valor > 0 ? "+" : "−"} {brl(Math.abs(m.valor))}
                        </span>
                      )}
                      {m.pode_desfazer && (
                        <Button
                          variant="ghost"
                          size="sm"
                          loading={desfazer.isPending && desfazer.variables === m.id}
                          onClick={() => desfazer.mutate(m.id, { onSuccess: () => setAviso("Uso desfeito.") })}
                        >
                          Desfazer
                        </Button>
                      )}
                    </span>
                  </li>
                ))}
              </ul>
              {desfazer.isError && (
                <p className="text-red" role="alert">
                  {desfazer.error.message}
                </p>
              )}
            </div>
          </div>
        )}
        <DialogFooter>
          <Button variant="outline" size="sm" onClick={onClose}>
            Fechar
          </Button>
        </DialogFooter>
        <CertificadoCreditoDialog
          certificado={certificado}
          open={certificado !== null}
          onOpenChange={(aberto) => !aberto && setCertificado(null)}
        />
      </DialogContent>
    </Dialog>
  );
}

/** Os créditos de todas as clientes (feature 400), os que vencem primeiro no topo. */
export function CreditosPage() {
  const [params, setParams] = useSearchParams();
  const [todos, setTodos] = useState(false);
  const lista = useCreditos(todos);
  const aberto = Number(params.get("credito")) || null;

  function abrir(id: number | null) {
    const novos = new URLSearchParams(params);
    if (id === null) novos.delete("credito");
    else novos.set("credito", String(id));
    setParams(novos, { replace: true });
  }

  const dados = lista.data;
  return (
    <div className="mx-auto max-w-[1000px] space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Créditos"
        subtitle={
          dados
            ? `${brl(dados.total_em_aberto)} em aberto · ${
                dados.quantidade_em_aberto === 1 ? "1 crédito" : `${dados.quantidade_em_aberto} créditos`
              }${dados.vencendo > 0 ? ` · ${dados.vencendo} perto de vencer` : ""}${
                dados.vencidos > 0 ? ` · ${dados.vencidos === 1 ? "1 vencido" : `${dados.vencidos} vencidos`}` : ""
              }`
            : "O que as clientes deixaram para outra festa"
        }
      />
      <label className="flex min-h-11 items-center gap-2 text-sm text-ink">
        <input type="checkbox" className="h-4 w-4" checked={todos} onChange={(e) => setTodos(e.target.checked)} />
        Mostrar também os que já não têm saldo
      </label>
      <Card>
        <CardContent className="pt-4">
          {lista.isLoading && <Skeleton className="h-40 w-full" />}
          {lista.isError && (
            <p className="text-sm text-red" role="alert">
              Não foi possível carregar os créditos. Tente novamente.
            </p>
          )}
          {dados && dados.itens.length === 0 && (
            <p className="text-sm text-muted">Nenhum crédito {todos ? "registrado" : "em aberto"}.</p>
          )}
          {dados && dados.itens.length > 0 && (
            <ul className="divide-y divide-line">
              {dados.itens.map((c) => (
                <li key={c.id}>
                  <button
                    type="button"
                    onClick={() => abrir(c.id)}
                    className="flex w-full items-start justify-between gap-3 py-3 text-left hover:bg-surface-2"
                  >
                    <span className="min-w-0">
                      <span className="block truncate font-medium text-ink">{c.cliente.nome}</span>
                      <span className="block truncate text-sm text-muted">
                        {c.numero} · {c.origem.titulo}
                      </span>
                      <span className="mt-1 flex flex-wrap items-center gap-2 text-xs text-muted">
                        <SituacaoDoCreditoBadge credito={c} /> até {dataBr(c.validade)}
                      </span>
                    </span>
                    <span className="shrink-0 text-right">
                      <span className="block font-semibold tabular-nums text-ink">{brl(c.saldo)}</span>
                      {c.saldo !== c.valor && (
                        <span className="block text-xs tabular-nums text-muted">de {brl(c.valor)}</span>
                      )}
                    </span>
                  </button>
                </li>
              ))}
            </ul>
          )}
        </CardContent>
      </Card>
      <DetalheDialog key={aberto ?? "nenhum"} id={aberto} onClose={() => abrir(null)} />
    </div>
  );
}
