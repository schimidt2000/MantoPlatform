import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { ApiRequestError, assetUrl } from "@manto/api-client";
import { MoneyInput } from "@manto/money";
import {
  Badge,
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
  Skeleton,
} from "@manto/ui";
import {
  ACEITA_FOTO,
  MAX_FOTOS,
  SITUACAO_LABEL,
  SITUACAO_TOM,
  TAMANHO_MAXIMO,
  TIPO_LABEL,
  brl,
  dataCurta,
  rotuloDaForma,
  rotuloDoEvento,
  useAprovarCobranca,
  useCobranca,
  useExcluirCobranca,
  useExcluirPagamento,
  useInserirFoto,
  useRemoverFoto,
  type CobrancaMaterial,
  type CobrancasResponse,
  type LancamentoCobranca,
} from "../../lib/cobrancasMaterial";
import { LinkDeArquivo } from "../ArquivoViewer";

const TITULO_DE_SECAO = "text-xs font-bold uppercase tracking-wide text-muted";

function mensagem(erro: unknown, padrao: string): string {
  return erro instanceof Error && erro.message ? erro.message : padrao;
}

function Linha({ rotulo, children }: { rotulo: string; children: React.ReactNode }) {
  return (
    <div className="flex flex-col gap-0.5 py-2 sm:flex-row sm:gap-3">
      <dt className="shrink-0 text-xs text-muted sm:w-32 sm:pt-0.5">{rotulo}</dt>
      <dd className="min-w-0 break-words text-sm text-ink">{children}</dd>
    </div>
  );
}

/** Aprovar com o valor conferido: quem aprova diz o número (o servidor exige o campo). */
function Aprovacao({ cobranca }: { cobranca: CobrancaMaterial }) {
  const aprovar = useAprovarCobranca();
  const [valor, setValor] = useState(cobranca.valor);
  const erroDoValor = aprovar.error instanceof ApiRequestError ? aprovar.error.fields?.valor : undefined;

  return (
    <section className="rounded-md border border-line bg-surface-2 p-3">
      <h3 className={TITULO_DE_SECAO}>Aprovar cobrança</h3>
      <p className="mt-1 text-sm text-ink">
        Confira o valor. Depois de aprovada,{" "}
        {cobranca.forma === "desconto_cache"
          ? "o desconto entra na Planilha de Pagamentos"
          : "o Financeiro pode registrar o pagamento"}{" "}
        e a pessoa é avisada pelo e-mail da ficha.
      </p>
      <div className="mt-3 flex flex-wrap items-end gap-2">
        <label className="min-w-0 flex-1 basis-40">
          <span className="mb-1 block text-sm text-muted">Valor aprovado</span>
          <MoneyInput
            className="h-11 w-full rounded-md border border-line-strong bg-panel px-3 text-sm text-ink focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring aria-[invalid=true]:border-red"
            value={valor}
            aria-label="Valor aprovado"
            aria-invalid={Boolean(erroDoValor)}
            disabled={aprovar.isPending}
            onValueChange={(v) => {
              setValor(v);
              if (aprovar.isError) aprovar.reset();
            }}
          />
        </label>
        <Button
          type="button"
          loading={aprovar.isPending}
          disabled={valor <= 0}
          onClick={() => aprovar.mutate({ id: cobranca.id, valor })}
        >
          Aprovar
        </Button>
      </div>
      {aprovar.isError && (
        <p className="mt-2 text-sm text-red" role="alert">
          {erroDoValor ?? mensagem(aprovar.error, "Não foi possível aprovar a cobrança. Tente novamente.")}
        </p>
      )}
    </section>
  );
}

function Fotos({ cobranca }: { cobranca: CobrancaMaterial }) {
  const inserir = useInserirFoto();
  const remover = useRemoverFoto();
  const [erroLocal, setErroLocal] = useState<string | null>(null);
  const [confirmando, setConfirmando] = useState<string | null>(null);
  const campo = useRef<HTMLInputElement | null>(null);
  const cabeMais = cobranca.pode_alterar && cobranca.fotos.length < MAX_FOTOS;

  if (!cobranca.fotos.length && !cobranca.pode_alterar) return null;

  const aoEscolher = (arquivo: File | undefined) => {
    setErroLocal(null);
    if (!arquivo) return;
    if (arquivo.size > TAMANHO_MAXIMO) return setErroLocal("A foto pode ter até 10 MB.");
    inserir.mutate(
      { id: cobranca.id, foto: arquivo },
      {
        onSettled: () => {
          if (campo.current) campo.current.value = "";
        },
      },
    );
  };

  return (
    <section>
      <h3 className={TITULO_DE_SECAO}>Fotos do material</h3>
      {cobranca.fotos.length === 0 ? (
        <p className="mt-1 text-sm text-muted">Nenhuma foto inserida.</p>
      ) : (
        <ul className="mt-2 grid grid-cols-3 gap-2">
          {cobranca.fotos.map((url, i) => (
            <li key={url} className="space-y-1">
              <LinkDeArquivo caminho={url} nome={`Foto ${i + 1} — ${cobranca.material}`} className="block">
                <img
                  src={assetUrl(url)}
                  alt={`Foto ${i + 1} do material`}
                  loading="lazy"
                  className="aspect-square w-full rounded-md border border-line object-cover"
                />
              </LinkDeArquivo>
              {cobranca.pode_alterar &&
                (confirmando === url ? (
                  <div className="flex flex-wrap gap-1">
                    <Button
                      type="button"
                      size="sm"
                      variant="ghost"
                      className="text-red"
                      loading={remover.isPending}
                      onClick={() =>
                        remover.mutate({ id: cobranca.id, url }, { onSettled: () => setConfirmando(null) })
                      }
                    >
                      Confirmar
                    </Button>
                    <Button
                      type="button"
                      size="sm"
                      variant="ghost"
                      disabled={remover.isPending}
                      onClick={() => setConfirmando(null)}
                    >
                      Cancelar
                    </Button>
                  </div>
                ) : (
                  <Button
                    type="button"
                    size="sm"
                    variant="ghost"
                    className="text-red"
                    aria-label={`Excluir a foto ${i + 1}`}
                    onClick={() => setConfirmando(url)}
                  >
                    Excluir
                  </Button>
                ))}
            </li>
          ))}
        </ul>
      )}
      {cabeMais && (
        <div className="mt-2">
          <input
            ref={campo}
            type="file"
            accept={ACEITA_FOTO}
            className="sr-only"
            aria-label="Inserir foto do material"
            onChange={(e) => aoEscolher(e.target.files?.[0])}
          />
          <Button
            type="button"
            size="sm"
            variant="outline"
            loading={inserir.isPending}
            onClick={() => campo.current?.click()}
          >
            Inserir foto
          </Button>
        </div>
      )}
      {(erroLocal || inserir.isError || remover.isError) && (
        <p className="mt-1 text-sm text-red" role="alert">
          {erroLocal ??
            mensagem(
              inserir.error ?? remover.error,
              "Não foi possível salvar a foto. Tente novamente.",
            )}
        </p>
      )}
    </section>
  );
}

function Lancamentos({ cobranca, lancamentos }: { cobranca: CobrancaMaterial; lancamentos: LancamentoCobranca[] }) {
  const excluir = useExcluirPagamento();
  const [confirmando, setConfirmando] = useState<number | null>(null);
  const podeExcluir = cobranca.situacao !== "cancelada";

  return (
    <section>
      <h3 className={TITULO_DE_SECAO}>Descontos e pagamentos</h3>
      {lancamentos.length === 0 ? (
        <p className="mt-1 text-sm text-muted">Nenhum desconto ou pagamento registrado ainda.</p>
      ) : (
        <ul className="mt-1 divide-y divide-line">
          {lancamentos.map((l) => {
            const desconto = l.tipo === "desconto";
            const origem = desconto
              ? [l.personagem, rotuloDoEvento(l.evento_titulo, l.evento_data)].filter(Boolean).join(" · ")
              : null;
            return (
              <li key={l.id} className="flex flex-wrap items-center gap-x-3 gap-y-1 py-2 text-sm">
                <span className="font-bold tabular-nums text-ink">{brl(l.valor)}</span>
                <Badge tone={desconto ? "blue" : "green"}>{desconto ? "Desconto em cachê" : "Pagamento direto"}</Badge>
                <span className="text-xs text-muted">{dataCurta(l.data)}</span>
                {origem &&
                  (l.event_id ? (
                    <Link to={`/events/${l.event_id}`} className="min-w-0 break-words text-xs text-blue hover:underline">
                      {origem}
                    </Link>
                  ) : (
                    <span className="min-w-0 break-words text-xs text-muted">{origem}</span>
                  ))}
                {l.comprovante && (
                  <LinkDeArquivo caminho={l.comprovante} className="text-xs text-blue hover:underline">
                    Ver comprovante
                  </LinkDeArquivo>
                )}
                {!desconto && podeExcluir && (
                  <span className="ml-auto flex items-center gap-1">
                    {confirmando === l.id ? (
                      <>
                        <Button
                          type="button"
                          size="sm"
                          variant="ghost"
                          className="text-red"
                          loading={excluir.isPending}
                          onClick={() =>
                            excluir.mutate(
                              { id: cobranca.id, lancamentoId: l.id },
                              { onSettled: () => setConfirmando(null) },
                            )
                          }
                        >
                          Confirmar
                        </Button>
                        <Button
                          type="button"
                          size="sm"
                          variant="ghost"
                          disabled={excluir.isPending}
                          onClick={() => setConfirmando(null)}
                        >
                          Cancelar
                        </Button>
                      </>
                    ) : (
                      <Button
                        type="button"
                        size="sm"
                        variant="ghost"
                        className="text-red"
                        onClick={() => setConfirmando(l.id)}
                      >
                        Excluir
                      </Button>
                    )}
                  </span>
                )}
              </li>
            );
          })}
        </ul>
      )}
      {lancamentos.some((l) => l.tipo === "desconto") && (
        <p className="mt-1 text-xs text-muted">
          Para desfazer um desconto, volte o cachê a “Não pago” na Planilha de Pagamentos.
        </p>
      )}
      {excluir.isError && (
        <p className="mt-1 text-sm text-red" role="alert">
          {mensagem(excluir.error, "Não foi possível excluir o pagamento. Tente novamente.")}
        </p>
      )}
    </section>
  );
}

export interface CobrancaDetalheDialogProps {
  /** `null` = fechado. */
  id: number | null;
  /** Fica montado e escondido enquanto um diálogo de ação (alterar, pagamento, cancelar) está aberto. */
  escondido: boolean;
  pode: CobrancasResponse["pode"] | undefined;
  onClose: () => void;
  onAlterar: (cobranca: CobrancaMaterial) => void;
  onRegistrarPagamento: (cobranca: CobrancaMaterial) => void;
  onCancelar: (cobranca: CobrancaMaterial) => void;
  onExcluida: (cobranca: CobrancaMaterial) => void;
}

/**
 * A cobrança aberta (feature 399): o que foi, quanto falta, como é quitada, fotos, histórico e as
 * ações de cada papel. Lê direto da consulta — depois de aprovar ou registrar pagamento, o diálogo
 * mostra o estado novo sem fechar.
 */
export function CobrancaDetalheDialog({
  id,
  escondido,
  pode,
  onClose,
  onAlterar,
  onRegistrarPagamento,
  onCancelar,
  onExcluida,
}: CobrancaDetalheDialogProps) {
  const consulta = useCobranca(id);
  const excluir = useExcluirCobranca();
  const [confirmandoExclusao, setConfirmandoExclusao] = useState(false);
  const aberto = id !== null && !escondido;
  const c = consulta.data && consulta.data.id === id ? consulta.data : undefined;

  useEffect(() => {
    setConfirmandoExclusao(false);
    excluir.reset();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  const emAberto = c?.situacao === "em_aberto";
  const aguardando = c?.situacao === "aguardando_aprovacao";
  const evento = c ? rotuloDoEvento(c.evento_titulo, c.evento_data) : null;

  return (
    <Dialog open={aberto} onOpenChange={(proximo) => !proximo && onClose()}>
      <DialogContent open={aberto} className="max-w-lg">
        <DialogHeader>
          <DialogTitle>{c ? c.talento_nome : "Cobrança de material"}</DialogTitle>
          <DialogDescription>{c ? `${c.material} · ${TIPO_LABEL[c.tipo]}` : "Carregando…"}</DialogDescription>
        </DialogHeader>

        {consulta.isLoading && <Skeleton className="h-48 w-full" />}
        {consulta.isError && (
          <p className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
            {consulta.error instanceof ApiRequestError && consulta.error.status === 404
              ? "Cobrança não encontrada. Ela pode ter sido excluída."
              : "Não foi possível carregar a cobrança. Tente novamente."}
          </p>
        )}

        {c && (
          <div className="space-y-4">
            <div className="flex flex-wrap items-center gap-2">
              <Badge tone={SITUACAO_TOM[c.situacao]}>{SITUACAO_LABEL[c.situacao]}</Badge>
              {c.ciente_em && <Badge tone="green">Ciente em {dataCurta(c.ciente_em)}</Badge>}
            </div>

            <div className="grid grid-cols-3 gap-2 rounded-md border border-line bg-surface-2 p-3 text-center">
              <div>
                <div className="text-[11px] uppercase tracking-wide text-muted">Valor</div>
                <div className="text-sm font-bold tabular-nums text-ink">{brl(c.valor)}</div>
              </div>
              <div>
                <div className="text-[11px] uppercase tracking-wide text-muted">Quitado</div>
                <div className="text-sm font-bold tabular-nums text-green">{brl(c.quitado)}</div>
              </div>
              <div>
                <div className="text-[11px] uppercase tracking-wide text-muted">Falta</div>
                <div className="text-sm font-bold tabular-nums text-ink">{brl(c.saldo)}</div>
              </div>
            </div>

            {emAberto && c.sem_cache_a_pagar && (
              <p className="rounded-md border border-line bg-gold-soft p-3 text-sm text-gold-ink" role="note">
                A pessoa não tem cachê a pagar no momento. O desconto entra no próximo cachê dela.
              </p>
            )}

            {aguardando && pode?.aprovar && <Aprovacao key={c.id} cobranca={c} />}
            {aguardando && !pode?.aprovar && (
              <p className="rounded-md border border-line bg-surface-2 p-3 text-sm text-ink" role="note">
                Aguarda a aprovação de um Superadmin. Até lá, nenhum cachê é descontado.
              </p>
            )}

            <dl className="divide-y divide-line">
              <Linha rotulo="Como é quitada">{rotuloDaForma(c.forma, c.valor_por_cache)}</Linha>
              {evento && (
                <Linha rotulo="Evento">
                  {c.event_id ? (
                    <Link to={`/events/${c.event_id}`} className="text-blue hover:underline">
                      {evento}
                    </Link>
                  ) : (
                    evento
                  )}
                </Linha>
              )}
              {c.observacao && <Linha rotulo="Observação">{c.observacao}</Linha>}
              <Linha rotulo="Registrada por">
                {c.autor_nome}
                {c.criado_em ? ` em ${dataCurta(c.criado_em)}` : ""}
              </Linha>
              {c.aprovada_em && (
                <Linha rotulo="Aprovada por">
                  {c.aprovada_por_nome ?? "—"} em {dataCurta(c.aprovada_em)}
                </Linha>
              )}
              {c.aprovada_em && c.situacao !== "cancelada" && !c.ciente_em && (
                <Linha rotulo="Ciência">A pessoa ainda não marcou “Estou ciente” no Portal do Artista.</Linha>
              )}
              {c.cancelada_em && (
                <Linha rotulo="Cancelada por">
                  {c.cancelada_por_nome ?? "—"} em {dataCurta(c.cancelada_em)}
                  {c.cancelamento_motivo ? `. Motivo: ${c.cancelamento_motivo}` : ""}
                </Linha>
              )}
            </dl>

            <Fotos cobranca={c} />

            {c.lancamentos && <Lancamentos cobranca={c} lancamentos={c.lancamentos} />}

            {excluir.isError && (
              <p className="text-sm text-red" role="alert">
                {mensagem(excluir.error, "Não foi possível excluir a cobrança. Tente novamente.")}
              </p>
            )}

            <div className="flex flex-wrap justify-end gap-2 border-t border-line pt-4">
              {confirmandoExclusao ? (
                <>
                  <span className="mr-auto self-center text-sm text-ink">Excluir esta cobrança?</span>
                  <Button
                    type="button"
                    variant="ghost"
                    disabled={excluir.isPending}
                    onClick={() => setConfirmandoExclusao(false)}
                  >
                    Cancelar
                  </Button>
                  <Button
                    type="button"
                    className="bg-red hover:bg-red/90"
                    loading={excluir.isPending}
                    onClick={() => excluir.mutate(c.id, { onSuccess: () => onExcluida(c) })}
                  >
                    Excluir
                  </Button>
                </>
              ) : (
                <>
                  {c.pode_excluir && (
                    <Button
                      type="button"
                      variant="ghost"
                      className="mr-auto text-red"
                      onClick={() => setConfirmandoExclusao(true)}
                    >
                      Excluir
                    </Button>
                  )}
                  {pode?.cancelar && (aguardando || emAberto) && (
                    <Button type="button" variant="ghost" className="text-red" onClick={() => onCancelar(c)}>
                      Cancelar cobrança
                    </Button>
                  )}
                  {c.pode_alterar && (
                    <Button type="button" variant="outline" onClick={() => onAlterar(c)}>
                      Alterar
                    </Button>
                  )}
                  {pode?.registrar_pagamento && emAberto && (
                    <Button type="button" onClick={() => onRegistrarPagamento(c)}>
                      Registrar pagamento
                    </Button>
                  )}
                </>
              )}
            </div>
          </div>
        )}
      </DialogContent>
    </Dialog>
  );
}
