import { useMemo, useState } from "react";
import { useLocation, useSearchParams } from "react-router-dom";
import { ApiRequestError } from "@manto/api-client";
import { Badge, Button, Card, CardContent, PageHeader, Skeleton, useRestaurarRolagem } from "@manto/ui";
import { CancelarCobrancaDialog } from "../components/CobrancasMaterial/CancelarCobrancaDialog";
import { CobrancaDetalheDialog } from "../components/CobrancasMaterial/CobrancaDetalheDialog";
import { CobrancaFormDialog } from "../components/CobrancasMaterial/CobrancaFormDialog";
import { RegistrarPagamentoDialog } from "../components/CobrancasMaterial/RegistrarPagamentoDialog";
import {
  SITUACAO_LABEL,
  SITUACAO_TOM,
  SITUACOES,
  TIPO_LABEL,
  brl,
  rotuloDaForma,
  rotuloDoEvento,
  useCobrancas,
  type CobrancaMaterial,
  type SituacaoCobranca,
} from "../lib/cobrancasMaterial";
import { useChegouPeloHistorico } from "../lib/navegacao";
import { normalizeSearch } from "../lib/pagamentos";

const CAMPO =
  "h-11 w-full rounded-md border border-line-strong bg-panel px-3 text-sm text-ink " +
  "placeholder:text-muted focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring";

/** A lista sobe o que espera alguém: aprovar primeiro, receber depois; o encerrado fica embaixo. */
const ORDEM_DA_SITUACAO: Record<SituacaoCobranca, number> = {
  aguardando_aprovacao: 0,
  em_aberto: 1,
  quitada: 2,
  cancelada: 3,
};

function plural(n: number, um: string, varios: string): string {
  return n === 1 ? `1 ${um}` : `${n} ${varios}`;
}

/** Um total do topo, que também filtra a lista pela situação dele. */
function Total({
  rotulo,
  valor,
  quantidade,
  marcado,
  onClick,
}: {
  rotulo: string;
  valor: number;
  quantidade: number;
  marcado: boolean;
  onClick: () => void;
}) {
  return (
    <button
      type="button"
      aria-pressed={marcado}
      onClick={onClick}
      className={`min-w-0 rounded-lg border p-3 text-left transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring ${
        marcado ? "border-accent bg-accent-soft" : "border-line bg-panel hover:bg-surface-2"
      }`}
    >
      <div className="text-xs text-muted">{rotulo}</div>
      <div className="mt-0.5 truncate text-lg font-bold tabular-nums text-ink">{brl(valor)}</div>
      <div className="text-xs text-muted">{plural(quantidade, "cobrança", "cobranças")}</div>
    </button>
  );
}

function CartaoDaCobranca({ cobranca, onAbrir }: { cobranca: CobrancaMaterial; onAbrir: () => void }) {
  const evento = rotuloDoEvento(cobranca.evento_titulo, cobranca.evento_data);
  const encerrada = cobranca.situacao === "quitada" || cobranca.situacao === "cancelada";
  return (
    <li>
      <button
        type="button"
        onClick={onAbrir}
        aria-label={`Ver a cobrança de ${cobranca.talento_nome}: ${cobranca.material}`}
        className="block w-full rounded-lg border border-line bg-panel p-3 text-left transition-colors hover:bg-surface-2 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
      >
        <div className="flex flex-wrap items-start justify-between gap-x-2 gap-y-1">
          <span className="min-w-0 break-words text-sm font-semibold text-ink">{cobranca.talento_nome}</span>
          <Badge tone={SITUACAO_TOM[cobranca.situacao]}>{SITUACAO_LABEL[cobranca.situacao]}</Badge>
        </div>
        <p className="mt-1 break-words text-sm text-ink">
          {cobranca.material} · {TIPO_LABEL[cobranca.tipo]}
        </p>
        {evento && <p className="mt-0.5 break-words text-xs text-muted">{evento}</p>}
        <div className="mt-2 flex flex-wrap items-baseline justify-between gap-x-3 gap-y-0.5">
          <span className="text-sm tabular-nums text-ink">
            {encerrada ? (
              <>
                <strong>{brl(cobranca.quitado)}</strong> quitados de {brl(cobranca.valor)}
              </>
            ) : cobranca.quitado > 0 ? (
              <>
                Falta <strong>{brl(cobranca.saldo)}</strong> de {brl(cobranca.valor)}
              </>
            ) : (
              <strong>{brl(cobranca.valor)}</strong>
            )}
          </span>
          <span className="text-xs text-muted">{rotuloDaForma(cobranca.forma, cobranca.valor_por_cache)}</span>
        </div>
        {cobranca.situacao === "em_aberto" && cobranca.sem_cache_a_pagar && (
          <p className="mt-2 text-xs text-gold-ink">Sem cachê a pagar no momento.</p>
        )}
      </button>
    </li>
  );
}

/**
 * Cobranças de material (feature 399): o que a equipe perdeu ou danificou e deve à Manto.
 *
 * Figurino, Casting e Financeiro registram; o Superadmin aprova e cancela; o Financeiro registra o
 * pagamento direto. A situação e a busca vivem no endereço (voltar devolve a mesma lista) e
 * `?cobranca=<id>` abre o detalhe — é o link da notificação "aguardando aprovação".
 */
export function CobrancasMaterialPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const location = useLocation();
  const voltou = useChegouPeloHistorico();

  const situacaoCrua = searchParams.get("situacao") as SituacaoCobranca | null;
  const situacao = situacaoCrua && SITUACOES.includes(situacaoCrua) ? situacaoCrua : null;
  const busca = searchParams.get("q") ?? "";
  const idCru = Number(searchParams.get("cobranca"));
  const detalheId = Number.isInteger(idCru) && idCru > 0 ? idCru : null;

  const [formulario, setFormulario] = useState<{ cobranca: CobrancaMaterial | null } | null>(null);
  const [pagando, setPagando] = useState<CobrancaMaterial | null>(null);
  const [cancelando, setCancelando] = useState<CobrancaMaterial | null>(null);
  const [aviso, setAviso] = useState<string | null>(null);

  const consulta = useCobrancas(situacao);
  useRestaurarRolagem(location.key, { restaurar: voltou, pronto: Boolean(consulta.data) });

  const mudar = (chave: string, valor: string | null) => {
    const proximo = new URLSearchParams(searchParams);
    if (valor) proximo.set(chave, valor);
    else proximo.delete(chave);
    setSearchParams(proximo, { replace: true });
  };

  const itens = useMemo(() => {
    const termo = normalizeSearch(busca.trim());
    const todos = (consulta.data?.items ?? []).filter(
      (c) =>
        !termo || normalizeSearch(`${c.talento_nome} ${c.material} ${c.evento_titulo ?? ""}`).includes(termo),
    );
    // O que pede ação vem primeiro. O `sort` é estável: dentro de cada situação fica a ordem do
    // servidor (a mais recente no alto).
    return todos.sort((a, b) => ORDEM_DA_SITUACAO[a.situacao] - ORDEM_DA_SITUACAO[b.situacao]);
  }, [consulta.data, busca]);

  const pode = consulta.data?.pode;
  const totais = consulta.data?.totais;
  const semAcesso = consulta.error instanceof ApiRequestError && consulta.error.status === 403;
  const filtrando = Boolean(situacao || busca.trim());

  return (
    <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Cobranças de material"
        subtitle="Material perdido ou danificado pela equipe: o que foi cobrado, o que já foi quitado e o que falta."
        actions={
          !semAcesso && (
            <Button
              type="button"
              onClick={() => {
                setAviso(null);
                setFormulario({ cobranca: null });
              }}
            >
              Nova cobrança
            </Button>
          )
        }
      />

      {aviso && (
        <p className="rounded-md bg-green-soft px-4 py-3 text-sm text-green" role="status">
          {aviso}
        </p>
      )}

      {semAcesso ? (
        <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Esta tela é do Figurino, do Casting, do Financeiro e do Superadmin.
        </p>
      ) : (
        <>
          <div className="grid grid-cols-2 gap-2">
            {totais ? (
              <>
                <Total
                  rotulo="Em aberto"
                  valor={totais.em_aberto}
                  quantidade={totais.quantidade_em_aberto}
                  marcado={situacao === "em_aberto"}
                  onClick={() => mudar("situacao", situacao === "em_aberto" ? null : "em_aberto")}
                />
                <Total
                  rotulo="Aguardando aprovação"
                  valor={totais.aguardando}
                  quantidade={totais.quantidade_aguardando}
                  marcado={situacao === "aguardando_aprovacao"}
                  onClick={() =>
                    mudar("situacao", situacao === "aguardando_aprovacao" ? null : "aguardando_aprovacao")
                  }
                />
              </>
            ) : (
              !consulta.isError && (
                <>
                  <Skeleton className="h-[86px] w-full" />
                  <Skeleton className="h-[86px] w-full" />
                </>
              )
            )}
          </div>

          <div className="flex flex-col gap-2 sm:flex-row">
            <input
              type="search"
              className={`${CAMPO} sm:flex-1`}
              value={busca}
              placeholder="Buscar por pessoa ou material…"
              aria-label="Buscar por pessoa ou material"
              onChange={(e) => mudar("q", e.target.value || null)}
            />
            <select
              className={`${CAMPO} sm:w-56`}
              value={situacao ?? ""}
              aria-label="Situação"
              onChange={(e) => mudar("situacao", e.target.value || null)}
            >
              <option value="">Todas as situações</option>
              {SITUACOES.map((s) => (
                <option key={s} value={s}>
                  {SITUACAO_LABEL[s]}
                </option>
              ))}
            </select>
          </div>

          {consulta.isLoading && (
            <div className="space-y-2" aria-busy="true">
              <Skeleton className="h-24 w-full" />
              <Skeleton className="h-24 w-full" />
              <Skeleton className="h-24 w-full" />
            </div>
          )}

          {consulta.isError && (
            <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
              <p>Não foi possível carregar as cobranças.</p>
              <Button type="button" size="sm" variant="outline" className="mt-2" onClick={() => consulta.refetch()}>
                Tentar novamente
              </Button>
            </div>
          )}

          {consulta.data && itens.length === 0 && (
            <Card>
              <CardContent className="p-6 text-center text-sm text-muted">
                {filtrando ? "Nenhuma cobrança encontrada." : "Nenhuma cobrança registrada ainda."}
              </CardContent>
            </Card>
          )}

          {itens.length > 0 && (
            <ul className="space-y-2">
              {itens.map((c) => (
                <CartaoDaCobranca
                  key={c.id}
                  cobranca={c}
                  onAbrir={() => {
                    setAviso(null);
                    mudar("cobranca", String(c.id));
                  }}
                />
              ))}
            </ul>
          )}
        </>
      )}

      <CobrancaDetalheDialog
        id={detalheId}
        escondido={Boolean(formulario || pagando || cancelando)}
        pode={pode}
        onClose={() => mudar("cobranca", null)}
        onAlterar={(c) => setFormulario({ cobranca: c })}
        onRegistrarPagamento={setPagando}
        onCancelar={setCancelando}
        onExcluida={() => {
          mudar("cobranca", null);
          setAviso("Cobrança excluída.");
        }}
      />

      <CobrancaFormDialog
        open={formulario !== null}
        cobranca={formulario?.cobranca ?? null}
        superadmin={Boolean(pode?.aprovar)}
        onClose={() => setFormulario(null)}
        onSalva={(salva, fotosComFalha) => {
          const nova = formulario?.cobranca === null;
          setFormulario(null);
          if (!nova) return;
          const partes = [
            salva.situacao === "aguardando_aprovacao"
              ? "Cobrança registrada. Ela aguarda a aprovação de um Superadmin."
              : "Cobrança registrada e aprovada.",
          ];
          if (fotosComFalha > 0) {
            partes.push(
              `${plural(fotosComFalha, "foto não foi salva", "fotos não foram salvas")}. Abra a cobrança e insira novamente.`,
            );
          }
          setAviso(partes.join(" "));
        }}
      />

      <RegistrarPagamentoDialog cobranca={pagando} onClose={() => setPagando(null)} />
      <CancelarCobrancaDialog cobranca={cancelando} onClose={() => setCancelando(null)} />
    </div>
  );
}
