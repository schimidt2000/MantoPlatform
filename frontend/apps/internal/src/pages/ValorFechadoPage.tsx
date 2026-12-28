import { useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { ApiRequestError, assetUrl } from "@manto/api-client";
import { formatBRL } from "@manto/money";
import {
  AvatarThumb,
  Badge,
  Button,
  Card,
  CardContent,
  ConfirmDialog,
  PageHeader,
  Skeleton,
  formatShortDate,
} from "@manto/ui";
import { PacoteFormDialog } from "../components/ValoresFechados/PacoteFormDialog";
import { PessoaFormDialog } from "../components/ValoresFechados/PessoaFormDialog";
import {
  SITUACAO_LABEL,
  SITUACAO_TOM,
  contar,
  quando,
  useExcluirPacote,
  useTirarPessoa,
  useValorFechado,
  type PacoteDetalhe,
  type PessoaDoPacote,
} from "../lib/valoresFechados";

function Numero({ rotulo, valor, nota }: { rotulo: string; valor: string; nota?: string }) {
  return (
    <div className="min-w-0 rounded-lg border border-line bg-panel p-3">
      <p className="text-xs text-muted">{rotulo}</p>
      <p className="mt-0.5 truncate text-lg font-bold tabular-nums text-ink">{valor}</p>
      {nota && <p className="text-xs text-muted">{nota}</p>}
    </div>
  );
}

/** Os números que o dono olha antes de fechar. Tabela e venda só vêm para o Superadmin. */
function Resumo({ pacote }: { pacote: PacoteDetalhe }) {
  const { total, eventos, tabela, venda, elenco } = pacote.resumo;
  return (
    <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
      <Numero
        rotulo="Total fechado"
        valor={`R$ ${formatBRL(total)}`}
        nota={`${contar(pacote.pessoas.length, "pessoa", "pessoas")} em ${contar(eventos, "evento", "eventos")}`}
      />
      {tabela !== undefined && (
        <Numero rotulo="Limite do orçamento" valor={`R$ ${formatBRL(tabela)}`} nota="só as vagas que têm limite" />
      )}
      {venda !== undefined && <Numero rotulo="Venda dos eventos" valor={`R$ ${formatBRL(venda)}`} />}
      {venda !== undefined && elenco !== undefined && (
        <Numero
          rotulo="Venda menos cachês"
          valor={`R$ ${formatBRL(venda - elenco)}`}
          nota="sem transporte e outros gastos"
        />
      )}
    </div>
  );
}

function CartaoDaPessoa({
  pessoa,
  locais,
  podeEditar,
  onAlterar,
  onTirar,
}: {
  pessoa: PessoaDoPacote;
  /** Endereço por evento: distingue as visitas da mesma noite, que repetem título e hora. */
  locais: Map<number, string>;
  podeEditar: boolean;
  onAlterar: () => void;
  onTirar: () => void;
}) {
  const vivas = pessoa.vagas.filter((v) => !v.cancelado);
  return (
    <li className="rounded-lg border border-line bg-panel p-3">
      <div className="flex items-start gap-3">
        <AvatarThumb
          src={pessoa.foto ? assetUrl(pessoa.foto, { largura: 128 }) : null}
          name={pessoa.nome}
          shape="circle"
        />
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-start justify-between gap-x-2 gap-y-1">
            <Link
              to={`/talents/${pessoa.talent_id}`}
              className="min-w-0 break-words text-sm font-semibold text-ink hover:underline"
            >
              {pessoa.nome}
            </Link>
            <span className="text-sm font-bold tabular-nums text-ink">R$ {formatBRL(pessoa.valor)}</span>
          </div>
          <div className="mt-0.5 flex flex-wrap items-center gap-x-2 gap-y-1 text-xs text-muted">
            <Badge tone={SITUACAO_TOM[pessoa.situacao]}>{SITUACAO_LABEL[pessoa.situacao]}</Badge>
            <span>{contar(vivas.length, "vaga", "vagas")}</span>
            {pessoa.data_pagamento && <span>· pagamento em {formatShortDate(pessoa.data_pagamento)}</span>}
          </div>
          {pessoa.observacao && <p className="mt-1 break-words text-xs text-ink">{pessoa.observacao}</p>}
          {pessoa.sem_pix && (
            <p className="mt-1 text-xs text-red">Sem chave PIX na ficha: não entra no lote do banco.</p>
          )}
          {(pessoa.pago_a_mais ?? 0) > 0 && (
            <p className="mt-1 text-xs text-red">Pago a mais: R$ {formatBRL(pessoa.pago_a_mais ?? 0)}</p>
          )}
        </div>
      </div>
      <details className="mt-1">
        <summary className="flex min-h-11 w-fit cursor-pointer select-none items-center text-sm font-medium text-blue">
          Ver vagas
        </summary>
        <ul className="space-y-1.5">
          {pessoa.vagas.map((v) => (
            <li
              key={v.role_id}
              className="flex items-baseline justify-between gap-3 border-t border-line pt-1.5 text-sm"
            >
              <span className="min-w-0 break-words">
                <Link to={`/events/${v.event_id}`} className="text-ink hover:underline">
                  {v.titulo}
                </Link>
                <span className="block text-xs text-muted">
                  {quando(v.inicio)} · {v.funcao}
                  {locais.has(v.event_id) && ` · ${locais.get(v.event_id)}`}
                </span>
              </span>
              <span className="shrink-0 text-right text-xs tabular-nums text-muted">
                {v.cancelado ? "Evento cancelado" : `R$ ${formatBRL(v.parte)}`}
              </span>
            </li>
          ))}
        </ul>
        <p className="mt-2 text-xs text-muted">
          A divisão é conta interna, para o custo de cada evento. A pessoa não vê.
        </p>
      </details>
      {podeEditar && (
        <div className="mt-1 flex flex-wrap gap-2">
          <Button type="button" variant="outline" className="h-11 flex-1 sm:h-9 sm:flex-none" onClick={onAlterar}>
            Alterar
          </Button>
          {pessoa.situacao === "nao_pago" && (
            <Button type="button" variant="ghost" className="h-11 sm:h-9" onClick={onTirar}>
              Tirar
            </Button>
          )}
        </div>
      )}
    </li>
  );
}

/** Um pacote de valores fechados (feature 401): resumo, avisos e as pessoas. */
export function ValorFechadoPage() {
  const id = Number(useParams().pacoteId);
  const navigate = useNavigate();
  const consulta = useValorFechado(id);
  const excluir = useExcluirPacote();
  const tirar = useTirarPessoa(id);

  const [formPacote, setFormPacote] = useState(false);
  const [formPessoa, setFormPessoa] = useState<{ pessoa: PessoaDoPacote | null } | null>(null);
  const [tirando, setTirando] = useState<PessoaDoPacote | null>(null);
  const [excluindo, setExcluindo] = useState(false);
  const [aviso, setAviso] = useState<string | null>(null);

  const pacote = consulta.data;
  const status = consulta.error instanceof ApiRequestError ? consulta.error.status : null;

  if (consulta.isLoading) {
    return (
      <div className="mx-auto max-w-3xl space-y-3 p-4 sm:p-6" aria-busy="true">
        <Skeleton className="h-10 w-2/3" />
        <Skeleton className="h-20 w-full" />
        <Skeleton className="h-28 w-full" />
        <Skeleton className="h-28 w-full" />
      </div>
    );
  }

  if (!pacote) {
    return (
      <div className="mx-auto max-w-3xl space-y-3 p-4 sm:p-6">
        <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          {status === 403
            ? "Esta tela é do Casting, do Financeiro e do Superadmin."
            : status === 404
              ? "Este valor fechado não existe mais."
              : "Não foi possível carregar o valor fechado."}
        </p>
        <Link to="/financeiro/valores-fechados" className="text-sm text-blue hover:underline">
          Ver todos os valores fechados
        </Link>
      </div>
    );
  }

  const podeEditar = pacote.pode_editar;
  const locais = new Map(pacote.eventos.flatMap((e) => (e.local ? [[e.id, e.local] as const] : [])));
  return (
    <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
      <Link to="/financeiro/valores-fechados" className="inline-flex min-h-11 items-center text-sm text-blue hover:underline">
        ‹ Valores fechados
      </Link>
      <PageHeader
        title={pacote.nome}
        subtitle={`${formatShortDate(pacote.inicio)} a ${formatShortDate(pacote.fim)} · pagamento ${
          pacote.data_pagamento
            ? `em ${formatShortDate(pacote.data_pagamento)}`
            : "no dia do último evento de cada pessoa"
        }`}
        actions={
          podeEditar && (
            <Button
              type="button"
              onClick={() => {
                setAviso(null);
                setFormPessoa({ pessoa: null });
              }}
            >
              Inserir pessoa
            </Button>
          )
        }
      />

      {aviso && (
        <p className="rounded-md bg-green-soft px-4 py-3 text-sm text-green" role="status">
          {aviso}
        </p>
      )}
      {pacote.avisos.length > 0 && (
        <ul className="space-y-1 rounded-md bg-gold-soft px-4 py-3 text-sm text-gold-ink" role="note">
          {pacote.avisos.map((texto) => (
            <li key={texto}>{texto}</li>
          ))}
        </ul>
      )}

      <Resumo pacote={pacote} />

      {pacote.pessoas.length === 0 ? (
        <Card>
          <CardContent className="p-6 text-center text-sm text-muted">
            Ninguém neste pacote ainda.{" "}
            {contar(pacote.eventos.length, "evento", "eventos")} no período.
          </CardContent>
        </Card>
      ) : (
        <ul className="space-y-2">
          {pacote.pessoas.map((p) => (
            <CartaoDaPessoa
              key={p.id}
              pessoa={p}
              locais={locais}
              podeEditar={podeEditar}
              onAlterar={() => {
                setAviso(null);
                setFormPessoa({ pessoa: p });
              }}
              onTirar={() => {
                setAviso(null);
                tirar.reset();
                setTirando(p);
              }}
            />
          ))}
        </ul>
      )}

      {podeEditar && (
        <div className="flex flex-wrap gap-2 border-t border-line pt-4">
          <Button type="button" variant="outline" onClick={() => setFormPacote(true)}>
            Alterar pacote
          </Button>
          <Button
            type="button"
            variant="ghost"
            className="text-red"
            onClick={() => {
              excluir.reset();
              setExcluindo(true);
            }}
          >
            Excluir pacote
          </Button>
        </div>
      )}

      {podeEditar && (
        <>
          <PacoteFormDialog
            open={formPacote}
            pacote={pacote}
            onClose={() => setFormPacote(false)}
            onSalvo={() => {
              setFormPacote(false);
              setAviso("Pacote alterado.");
            }}
          />
          <PessoaFormDialog
            open={formPessoa !== null}
            pacote={pacote}
            pessoa={formPessoa?.pessoa ?? null}
            onClose={() => setFormPessoa(null)}
            onSalva={(nome) => {
              setFormPessoa(null);
              setAviso(`Valor de ${nome} salvo.`);
            }}
          />
          <ConfirmDialog
            open={tirando !== null}
            title={`Tirar ${tirando?.nome ?? ""} do pacote`}
            description="A pessoa continua escalada, e cada vaga fica com a parte dela como cachê. Na Planilha volta a ser uma linha por evento."
            confirmLabel="Tirar"
            pending={tirar.isPending}
            error={tirar.error?.message}
            onConfirm={() => {
              if (!tirando) return;
              const { nome } = tirando;
              tirar.mutate(tirando.id, {
                onSuccess: () => {
                  setTirando(null);
                  setAviso(`${nome} saiu do pacote.`);
                },
              });
            }}
            onOpenChange={(aberto) => !aberto && !tirar.isPending && setTirando(null)}
          />
          <ConfirmDialog
            open={excluindo}
            destructive
            title={`Excluir ${pacote.nome}`}
            description={`O pacote de ${contar(pacote.pessoas.length, "pessoa", "pessoas")} (R$ ${formatBRL(pacote.resumo.total)}) deixa de existir. A escala e o cachê de cada vaga ficam como estão.`}
            confirmLabel="Excluir"
            pending={excluir.isPending}
            error={excluir.error?.message}
            onConfirm={() =>
              excluir.mutate(pacote.id, {
                onSuccess: () => navigate("/financeiro/valores-fechados", { replace: true }),
              })
            }
            onOpenChange={(aberto) => !aberto && !excluir.isPending && setExcluindo(false)}
          />
        </>
      )}
    </div>
  );
}
