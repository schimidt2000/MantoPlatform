import { useState } from "react";
import { copyToClipboard } from "../lib/clipboard";
import { Link, useParams } from "react-router-dom";
import {
  Button,
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  Input,
  PageHeader,
  Skeleton,
} from "@manto/ui";
import { formatBRL } from "@manto/money";
import { ApiRequestError } from "@manto/api-client";
import { CotacaoCartaoDialog } from "../components/CotacaoCartaoDialog";
import { MemoriaDeCalculo } from "../components/MemoriaDeCalculo";
import { EnviarNaConversaDialog, type OrcamentoParaEnvio } from "../components/conversas/EnvioDoOrcamento";
import { IconeDoCanal } from "../components/conversas/IconeDoCanal";
import { ProdutoLinha } from "../components/orcamento/ProdutoLinha";
import { brutoDe, linhasDoBv, pixDe, temBv, temDesconto, type ColunaDoQuote } from "../lib/desconto";
import {
  useEnviarEmailOrcamento,
  useOrcamentoDetalhe,
  useOrcamentoPdf,
  type EnvioNaConversa,
  type Quote,
} from "../lib/orcamento";
import { useCurrentUser } from "../lib/useAuth";

/**
 * Orçamento gerado — sucessora React de `app/templates/orcamento/resultado.html`.
 *
 * É a tela para onde "Gerar Orçamento" leva depois de salvar: mensagem pronta para o WhatsApp,
 * detalhamento do transporte, resumo por duração, memória de cálculo, download do PDF e envio por
 * e-mail. A calculadora sozinha parava no "Orçamento salvo" e não dava saída nenhuma para
 * apresentar a proposta à cliente.
 */

function brl(v: number): string {
  return `R$ ${formatBRL(v)}`;
}

type LinhaDoResumo = { label: string; total: number; coluna: ColunaDoQuote; destaque?: boolean };

/** Durações marcadas no orçamento + a duração personalizada, quando houver. */
function duracoesVisiveis(quote: Quote): LinhaDoResumo[] {
  // Feature 309: só produto no orçamento = um valor, que não é "1 hora" — é o preço da tabela. O
  // servidor decide (`valor_unico`); quote salvo antes da chave cai na inferência pelos `show_*`.
  const valorUnico =
    quote.valor_unico ??
    ((quote.produtos?.length ?? 0) > 0 && quote.show_1h && !quote.show_2h && !quote.show_3h && !quote.show_4h);
  const linhas: LinhaDoResumo[] = (
    [
      { label: valorUnico ? "Preço de tabela" : "1 hora", total: quote.total_1h, coluna: "1h", mostrar: quote.show_1h },
      { label: "2 horas", total: quote.total_2h, coluna: "2h", mostrar: quote.show_2h },
      { label: "3 horas", total: quote.total_3h, coluna: "3h", mostrar: quote.show_3h },
      { label: "4 horas", total: quote.total_4h, coluna: "4h", mostrar: quote.show_4h },
    ] as const
  )
    .filter((l) => l.mostrar)
    .map(({ label, total, coluna }) => ({ label, total, coluna }));

  if (quote.total_custom) {
    linhas.push({ label: `${quote.duracao_custom} horas`, total: quote.total_custom, coluna: "custom", destaque: true });
  }
  return linhas;
}

function MensagemWhatsApp({ texto }: { texto: string }) {
  const [copiado, setCopiado] = useState(false);

  const copiar = async () => {
    if (await copyToClipboard(texto)) {
      setCopiado(true);
      setTimeout(() => setCopiado(false), 2000);
    } else {
      // Clipboard bloqueado (contexto inseguro / permissão negada): o <pre> é selecionável,
      // então o caminho manual continua disponível — não vale travar a tela por isso.
      setCopiado(false);
    }
  };

  return (
    <Card>
      <CardHeader className="flex-row items-center justify-between gap-2 space-y-0">
        <CardTitle>Mensagem para WhatsApp</CardTitle>
        <Button size="sm" onClick={copiar}>
          {copiado ? "Mensagem copiada" : "Copiar mensagem"}
        </Button>
      </CardHeader>
      <CardContent>
        <pre className="max-h-[26rem] overflow-y-auto whitespace-pre-wrap break-words rounded-md border border-line bg-surface-2 p-4 text-sm leading-relaxed text-ink">
          {texto}
        </pre>
      </CardContent>
    </Card>
  );
}

function EnvioPorEmail({ entryId }: { entryId: number }) {
  const email = useEnviarEmailOrcamento();
  const [destinatario, setDestinatario] = useState("");
  const [erro, setErro] = useState<string | null>(null);
  const [enviado, setEnviado] = useState(false);

  const enviar = () => {
    const alvo = destinatario.trim();
    if (!alvo.includes("@")) {
      setErro("Informe um e-mail válido.");
      return;
    }
    setErro(null);
    email.mutate(
      { id: entryId, to: alvo },
      {
        onSuccess: () => setEnviado(true),
        onError: (err) =>
          setErro(err instanceof ApiRequestError ? err.message : "Não foi possível enviar o e-mail. Tente novamente."),
      },
    );
  };

  return (
    <Card>
      <CardHeader>
        <CardTitle>Enviar por e-mail</CardTitle>
      </CardHeader>
      <CardContent className="space-y-3">
        <p className="text-sm text-muted">
          O PDF segue como anexo, enviado por contato@mantoproducoes.com.br.
        </p>
        <div className="flex flex-col gap-2 sm:flex-row">
          <Input
            type="email"
            placeholder="cliente@email.com"
            value={destinatario}
            onChange={(e) => {
              setDestinatario(e.target.value);
              setEnviado(false);
            }}
            className="flex-1"
          />
          <Button onClick={enviar} loading={email.isPending} disabled={enviado}>
            {enviado ? "Enviado" : "Enviar"}
          </Button>
        </div>
        {erro && (
          <p className="text-sm text-red" role="alert">
            {erro}
          </p>
        )}
        {enviado && <p className="text-sm text-green">Orçamento enviado para {destinatario}.</p>}
      </CardContent>
    </Card>
  );
}

const QUANDO_DO_ENVIO = new Intl.DateTimeFormat("pt-BR", {
  timeZone: "America/Sao_Paulo",
  day: "2-digit",
  month: "2-digit",
  hour: "2-digit",
  minute: "2-digit",
});

/** O orçamento desta tela no formato do envio pela conversa (feature 333). */
function paraEnvio(
  entryId: number,
  quote: Quote,
  ficha: { id: number; nome: string } | null,
): OrcamentoParaEnvio {
  return {
    id: entryId,
    cliente: quote.client_name,
    data: quote.fmt_date,
    local: quote.event_location,
    totais: [
      { rotulo: "1 h", valor: quote.total_1h },
      { rotulo: "2 h", valor: quote.total_2h },
      { rotulo: "3 h", valor: quote.total_3h },
      { rotulo: "4 h", valor: quote.total_4h },
    ].filter((t) => t.valor > 0),
    ficha,
  };
}

/** Feature 333: cada envio pela conversa, do mais novo ao mais antigo, com o caminho até a conversa. */
function EnviosNaConversa({ envios }: { envios: EnvioNaConversa[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Envios na conversa</CardTitle>
      </CardHeader>
      <CardContent>
        <ul className="divide-y divide-line">
          {envios.map((e) => (
            <li key={e.id} className="flex flex-wrap items-center justify-between gap-2 py-2 text-sm">
              <span className="flex min-w-0 items-center gap-1.5">
                {e.canal ? <IconeDoCanal canal={e.canal} /> : null}
                <span className="truncate">
                  {e.conversa_nome ?? "Conversa"}
                  <span className="text-muted">
                    {e.quando ? ` · ${QUANDO_DO_ENVIO.format(new Date(e.quando))}` : ""}
                    {e.autor ? ` · por ${e.autor}` : ""}
                  </span>
                </span>
              </span>
              <Button variant="ghost" size="sm" asChild>
                <Link to={`/conversas?c=${e.conversa_id}`}>Abrir conversa</Link>
              </Button>
            </li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}

export function OrcamentoResultadoPage() {
  const { id } = useParams<{ id: string }>();
  const entryId = Number(id);
  const detalhe = useOrcamentoDetalhe(Number.isFinite(entryId) ? entryId : null);
  const pdf = useOrcamentoPdf();
  const usuario = useCurrentUser();
  const [naConversaAberto, setNaConversaAberto] = useState(false);
  // Feature 382: a duração cuja cotação do cartão está aberta (o diálogo é um só para as quatro colunas).
  // A duração fica guardada depois de fechar para o diálogo não trocar de texto enquanto some.
  const [cartaoDe, setCartaoDe] = useState<{ label: string; total: number } | null>(null);
  const [cartaoAberto, setCartaoAberto] = useState(false);

  if (detalhe.isLoading) {
    return (
      <div className="mx-auto max-w-4xl space-y-4 p-4 sm:p-6">
        <Skeleton className="h-10 w-2/3" />
        <Skeleton className="h-64 w-full" />
      </div>
    );
  }

  if (detalhe.isError || !detalhe.data) {
    return (
      <div className="mx-auto max-w-4xl p-4 sm:p-6">
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar este orçamento.
        </div>
      </div>
    );
  }

  const { quote } = detalhe.data;
  const transporte = quote.transport_breakdown;

  return (
    <div className="mx-auto max-w-4xl space-y-4 p-4 sm:p-6">
      <PageHeader
        title="Orçamento gerado"
        subtitle={[quote.client_name, quote.fmt_date, quote.event_location]
          .filter(Boolean)
          .join(" · ")}
        className="mb-0"
        actions={
          <div className="flex flex-wrap gap-2">
            <Button variant="ghost" size="sm" asChild>
              <Link to="/orcamento">Novo orçamento</Link>
            </Button>
            <Button variant="ghost" size="sm" asChild>
              <Link to={`/orcamento?recalcular_id=${entryId}`}>Recalcular</Link>
            </Button>
            <Button
              variant="outline"
              size="sm"
              loading={pdf.isPending}
              onClick={() => pdf.mutate({ id: entryId, clientName: quote.client_name })}
            >
              Baixar PDF
            </Button>
            {usuario.data?.conversas_ligadas ? (
              <Button variant="outline" size="sm" onClick={() => setNaConversaAberto(true)}>
                Enviar na conversa
              </Button>
            ) : null}
            {/* Esta é a tela onde o "sim" da cliente chega (WhatsApp, PDF, e-mail saem daqui),
                então o próximo passo mora aqui — e não só no histórico, que obrigava a voltar e
                reencontrar a linha. Variante sólida: é a única ação de avanço da barra. */}
            <Button size="sm" asChild>
              <Link to={`/events/new?orcamento_id=${entryId}`}>Criar evento</Link>
            </Button>
          </div>
        }
      />

      <MensagemWhatsApp texto={quote.message} />

      <Card>
        <CardHeader>
          <CardTitle>Resumo de valores</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
            {duracoesVisiveis(quote).map(({ label, total, coluna, destaque }) => {
              // Feature 313: o cheio riscado quando há desconto (quote antigo: `bruto ?? total`, nada riscado); o PIX
              // só quando o servidor mandou; o BV a repassar fica aqui, fora da mensagem, e só com desconto.
              const bruto = brutoDe(quote, coluna);
              const pix = pixDe(quote, coluna);
              const bv = temDesconto(quote) ? linhasDoBv(quote, coluna, brl) : [];
              return (
                <div
                  key={label}
                  className={`rounded-md p-3 text-center ${
                    destaque ? "border-2 border-gold bg-surface-2" : "border border-line"
                  }`}
                >
                  <p className="text-xs uppercase text-muted">{label}</p>
                  {bruto != null && Math.abs(bruto - total) >= 0.005 && (
                    <p className="text-xs text-muted line-through">{brl(bruto)}</p>
                  )}
                  <p className="whitespace-nowrap text-lg font-semibold text-ink">{brl(total)}</p>
                  {pix != null && <p className="text-xs text-muted">PIX à vista: {brl(pix)}</p>}
                  {bv.map((linha) => (
                    <p key={linha} className="text-xs text-muted">
                      {linha}
                    </p>
                  ))}
                  {/* Feature 382: a cotação do cartão é sobre o valor final da duração (com o desconto
                      negociado, sem o do PIX) e fica fora da mensagem e do PDF. */}
                  {total > 0 && (
                    <Button
                      variant="outline"
                      size="sm"
                      className="mt-2 w-full"
                      onClick={() => {
                        setCartaoDe({ label, total });
                        setCartaoAberto(true);
                      }}
                    >
                      Ver no cartão
                    </Button>
                  )}
                </div>
              );
            })}
          </div>
          {quote.desconto_pct_texto && (
            <p className="mt-3 text-sm text-muted">
              Desconto de {quote.desconto_pct_texto}% aplicado sobre o total.
              {temBv(quote) && " O BV a repassar já acompanha o desconto e não aparece para a cliente."}
            </p>
          )}
          {/* Feature 309: produtos de tabela vendidos (preço congelado no orçamento). */}
          {(quote.produtos ?? []).length > 0 && (
            <div className="mt-3 space-y-1">
              {(quote.produtos ?? []).map((p, i) => (
                <ProdutoLinha key={`${p.chave}-${i}`} produto={p} compacta />
              ))}
            </div>
          )}
          {(quote.avisos ?? []).length > 0 && (
            <div className="mt-3 space-y-1 rounded-md border border-gold bg-gold-soft p-3 text-sm" role="alert">
              {(quote.avisos ?? []).map((aviso) => (
                <p key={aviso} className="text-ink">
                  <span className="font-semibold text-gold-ink">⚠️ </span>
                  {aviso}
                </p>
              ))}
            </div>
          )}
          {quote.nota_fiscal && (
            <p className="mt-3 text-sm text-muted">🧾 Valores com Nota Fiscal inclusa.</p>
          )}
          {/* Feature 307: o orçamento caiu numa faixa de data especial (ex.: 24 e 25/12). */}
          {quote.data_especial && (
            <p className="mt-3 text-sm text-muted">
              🎄 Valores da data especial: {quote.data_especial.rotulo}.
            </p>
          )}
        </CardContent>
      </Card>

      {quote.fora_sp && transporte && (
        <Card>
          <CardHeader>
            <CardTitle>Detalhamento do transporte</CardTitle>
            {quote.deslocamento_responsavel === "cliente" && (
              <p className="text-xs text-muted">
                Deslocamento por conta da cliente — van/carro não incluído.
              </p>
            )}
          </CardHeader>
          <CardContent>
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
              {[
                // Modo "cliente": o veículo não foi vendido — só os adicionais da equipe.
                ...(quote.deslocamento_responsavel === "cliente"
                  ? []
                  : [["Veículo", transporte.transporte] as [string, number]]),
                ["Adicional fora de SP", transporte.adicional_fora_sp],
                ["Adicional show", transporte.adicional_show],
              ].map(([label, valor]) => (
                <div key={label as string} className="rounded-md border border-line p-3">
                  <p className="text-xs uppercase text-muted">{label}</p>
                  <p className="text-base font-semibold text-ink">{brl(valor as number)}</p>
                </div>
              ))}
            </div>
            <p className="mt-3 border-t border-line pt-3 text-center font-semibold text-ink">
              Total do transporte: {brl(transporte.total)}
            </p>
          </CardContent>
        </Card>
      )}

      <Card>
        <CardHeader>
          <CardTitle>Memória de cálculo</CardTitle>
        </CardHeader>
        <CardContent>
          {quote.personalizado && (
            <p className="mb-3 text-sm text-muted">
              Orçamento personalizado
              {quote.personalizado_criterio === "multiplicador"
                ? " por multiplicador sobre o cachê-base"
                : " com valor final definido manualmente"}
              . Transporte, Nota Fiscal e acréscimos não são somados.
            </p>
          )}
          <MemoriaDeCalculo linhas={quote.memoria} />
        </CardContent>
      </Card>

      {detalhe.data.envios?.length ? <EnviosNaConversa envios={detalhe.data.envios} /> : null}
      <EnvioPorEmail entryId={entryId} />
      <EnviarNaConversaDialog
        orcamento={paraEnvio(entryId, quote, detalhe.data.cliente ?? null)}
        open={naConversaAberto}
        onOpenChange={setNaConversaAberto}
      />
      <CotacaoCartaoDialog
        open={cartaoAberto}
        onOpenChange={setCartaoAberto}
        valorInicial={cartaoDe?.total}
        origem={cartaoDe?.label}
      />
    </div>
  );
}
