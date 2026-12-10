import { useEffect, useState } from "react";
import {
  Badge,
  Button,
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  Skeleton,
} from "@manto/ui";
import type { EventoDetalhe } from "../../lib/agenda";
import { copyToClipboard } from "../../lib/clipboard";
import { horaDeIsoLocal } from "../../lib/horaLocal";
import {
  MINUTOS_DA_HORA_EXTRA,
  contaMudou,
  mensagemDoErro,
  tempoLabel,
  useAplicarHoraExtra,
  useContaDaHoraExtra,
  useElencoConfirmado,
  type ContaDaHoraExtra,
  type LinhaDaHoraExtra,
} from "../../lib/horaExtra";
import { DataRow, brl } from "./parts";

const TEMPO_PADRAO = 60;
const COPIADO_POR_MS = 2000;

/** "2026-12-07T15:40:00" → "07/12 às 15:40" — recorte, nunca `Date` (hora de parede de São Paulo). */
export function diaHora(iso: string | null | undefined): string {
  if (!iso) return "";
  const [, mes, dia] = iso.slice(0, 10).split("-");
  return `${dia}/${mes} às ${iso.slice(11, 16)}`;
}

const PAGAMENTO: Record<string, string> = {
  no_banco: "No banco",
  pago: "Paga",
  fora_do_banco: "Paga fora do banco",
};

export interface HoraExtraDialogProps {
  data: EventoDetalhe;
  aberto: boolean;
  onClose: () => void;
  onAviso: (mensagem: string) => void;
}

type Etapa = "conta" | "confirmar" | "feito";

function LinhaDaConta({
  linha,
  marcada,
  veCliente,
  onAlternar,
}: {
  linha: LinhaDaHoraExtra;
  marcada: boolean;
  veCliente: boolean;
  onAlternar: () => void;
}) {
  const pagamento = PAGAMENTO[linha.situacao_pagamento];
  const funcaoDifere =
    veCliente && linha.valor_funcao !== undefined && linha.valor_funcao !== linha.valor_a_mais;
  return (
    <li>
      <label className="flex cursor-pointer items-start gap-3 p-3">
        <input
          type="checkbox"
          className="mt-0.5 h-5 w-5 shrink-0 accent-accent"
          checked={marcada}
          onChange={onAlternar}
        />
        <span className="min-w-0 flex-1">
          <span className="block break-words text-sm font-medium text-ink">{linha.personagem}</span>
          <span className="block break-words text-sm text-muted">
            {linha.pessoa} · {linha.funcao}
          </span>
          {linha.cache_atual !== undefined && linha.cache_novo !== undefined && marcada && (
            <span className="block text-sm text-muted">
              Cachê: {brl(linha.cache_atual)} → {brl(linha.cache_novo)}
            </span>
          )}
          {linha.abaixo_da_tabela && (
            <span className="block text-xs text-muted">
              Cachê combinado abaixo da tabela: recebe pela hora de ator.
            </span>
          )}
          {linha.referencia === "padrao_ator" && (
            <span className="block text-xs text-muted">
              Personagem fora do orçamento: recebe pela hora de ator.
            </span>
          )}
          {funcaoDifere && (
            <span className="block text-xs text-muted">
              A cliente paga pela função vendida: {brl(linha.valor_funcao)}.
            </span>
          )}
          {pagamento && (
            <span className="mt-1 block">
              <Badge tone="gold">{pagamento}</Badge>
            </span>
          )}
        </span>
        <span className="shrink-0 text-right">
          <span className={`block text-sm font-semibold ${marcada ? "text-ink" : "text-muted"}`}>
            {marcada ? `+ ${brl(linha.valor_a_mais)}` : "Não fica"}
          </span>
          <span className="block text-xs text-muted">{brl(linha.valor_hora)} por hora</span>
        </span>
      </label>
    </li>
  );
}

/**
 * Hora extra no dia do evento (feature 374): a cliente pede mais tempo com o evento em andamento.
 *
 * A tela só escolhe o tempo (blocos de 30 minutos) e quem fica; a conta inteira vem do servidor e é
 * refeita a cada mudança. O Casting copia a lista para o WhatsApp e marca "Elenco confirmado" (a
 * conta fica guardada e a Comercial é avisada); a Comercial e o Superadmin veem também o que a
 * cliente paga e aplicam — uma etapa de conferência antes, porque aplicar mexe em venda e cachê.
 *
 * Com uma conta "aguardando" no evento, o diálogo abre nela (mesmo tempo, mesmas pessoas).
 */
export function HoraExtraDialog({ data, aberto, onClose, onAviso }: HoraExtraDialogProps) {
  const eventId = data.event.id;
  const resumo = data.hora_extra;
  const aguardando = resumo?.registros.find((r) => r.situacao === "aguardando");
  const veCliente = Boolean(resumo?.ve_cliente);
  const podeAplicar = Boolean(resumo?.pode_aplicar);
  // Quem aplica não precisa do passo do Casting: aplica direto.
  const soConfirmaElenco = Boolean(resumo?.pode_confirmar_elenco) && !podeAplicar;

  const [minutos, setMinutos] = useState(TEMPO_PADRAO);
  const [marcadas, setMarcadas] = useState<number[] | null>(null);
  const [etapa, setEtapa] = useState<Etapa>("conta");
  const [manterTermino, setManterTermino] = useState(false);
  const [refeita, setRefeita] = useState(false);
  const [copiado, setCopiado] = useState<"elenco" | "cliente" | null>(null);
  const [falhaAoCopiar, setFalhaAoCopiar] = useState(false);
  const [avisos, setAvisos] = useState<string[]>([]);

  const conta = useContaDaHoraExtra(eventId, minutos, marcadas, aberto && Boolean(resumo?.disponivel));
  const elenco = useElencoConfirmado(eventId);
  const aplicar = useAplicarHoraExtra(eventId);
  const gravando = elenco.isPending || aplicar.isPending;

  useEffect(() => {
    if (!aberto) return;
    setMinutos(aguardando?.minutos ?? TEMPO_PADRAO);
    setMarcadas(
      aguardando
        ? aguardando.linhas.map((l) => l.role_id).filter((id): id is number => id !== null)
        : null,
    );
    setEtapa("conta");
    setManterTermino(false);
    setRefeita(false);
    setCopiado(null);
    setFalhaAoCopiar(false);
    setAvisos([]);
    elenco.reset();
    aplicar.reset();
    // Só ao abrir: a conta guardada muda depois de gravar, e isso não pode reiniciar a tela.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [aberto]);

  useEffect(() => {
    if (!copiado) return;
    const espera = window.setTimeout(() => setCopiado(null), COPIADO_POR_MS);
    return () => window.clearTimeout(espera);
  }, [copiado]);

  const dados: ContaDaHoraExtra | undefined = conta.data;
  const idsNaConta = dados?.linhas.map((l) => l.role_id) ?? [];
  const idsMarcados = marcadas === null ? idsNaConta : idsNaConta.filter((id) => marcadas.includes(id));
  // A conta na tela tem de ser a do tempo e das pessoas escolhidos (a anterior fica de fundo
  // enquanto a nova chega) — só então a assinatura vale para gravar.
  const contaEmDia = Boolean(dados) && !conta.isPlaceholderData && !conta.isFetching;
  const podeGravar = contaEmDia && idsMarcados.length > 0 && !gravando;

  function alternar(roleId: number) {
    const atuais = new Set(idsMarcados);
    if (atuais.has(roleId)) atuais.delete(roleId);
    else atuais.add(roleId);
    setMarcadas([...atuais]);
    setRefeita(false);
  }

  async function copiar(qual: "elenco" | "cliente") {
    if (!dados) return;
    const texto = qual === "elenco" ? dados.texto_elenco : dados.cliente?.mensagem;
    if (!texto) return;
    setFalhaAoCopiar(false);
    if (await copyToClipboard(texto)) setCopiado(qual);
    else setFalhaAoCopiar(true);
  }

  function aoRecusar(erro: unknown) {
    // O evento mudou desde que a conta foi aberta: a conta refeita já está chegando; a pessoa
    // confere de novo antes de gravar.
    if (contaMudou(erro)) {
      setRefeita(true);
      setEtapa("conta");
    }
  }

  function confirmarElenco() {
    if (!dados) return;
    elenco.mutate(
      { minutos, role_ids: idsMarcados, assinatura: dados.assinatura },
      {
        onSuccess: () => {
          onAviso("Elenco confirmado. A Comercial foi avisada.");
          onClose();
        },
        onError: aoRecusar,
      },
    );
  }

  function aplicarConta() {
    if (!dados) return;
    aplicar.mutate(
      { minutos, role_ids: idsMarcados, assinatura: dados.assinatura, manter_termino: manterTermino },
      {
        onSuccess: (atualizado) => {
          const novos = atualizado.warnings ?? [];
          if (novos.length === 0) {
            onAviso("Hora extra aplicada.");
            onClose();
            return;
          }
          // Aviso que precisa ser lido (comissão já paga, nota emitida, Google) fica no diálogo.
          setAvisos(novos);
          setEtapa("feito");
        },
        onError: aoRecusar,
      },
    );
  }

  const erroDeGravar =
    elenco.error && !contaMudou(elenco.error)
      ? mensagemDoErro(elenco.error, "Não foi possível confirmar o elenco. Tente novamente.")
      : aplicar.error && !contaMudou(aplicar.error)
        ? mensagemDoErro(aplicar.error, "Não foi possível aplicar a hora extra. Tente novamente.")
        : null;
  const erroDaConta = conta.error
    ? mensagemDoErro(conta.error, "Não foi possível calcular a hora extra. Tente novamente.")
    : null;

  const cliente = dados?.cliente;
  const markupLabel = cliente ? String(cliente.markup).replace(".", ",") : "";
  const totalMarcadas = idsMarcados.length;
  const pessoas = totalMarcadas === 1 ? "1 pessoa recebe" : `${totalMarcadas} pessoas recebem`;

  return (
    <Dialog open={aberto} onOpenChange={(abrir) => !abrir && !gravando && onClose()}>
      <DialogContent open={aberto} className="max-w-lg">
        <DialogHeader>
          <DialogTitle>Hora extra no dia do evento</DialogTitle>
          <DialogDescription>
            {etapa === "confirmar"
              ? "Confira antes de aplicar. Aplique só depois de a cliente confirmar o valor."
              : etapa === "feito"
                ? "Hora extra aplicada."
                : resumo?.disponivel
                  ? "A cliente pediu mais tempo hoje. Selecione o tempo a mais e quem fica."
                  : "Para quando a cliente pede mais tempo com o evento em andamento."}
          </DialogDescription>
        </DialogHeader>

        {resumo && !resumo.disponivel && <p className="text-sm text-ink">{resumo.motivo}</p>}

        {resumo?.disponivel && etapa === "conta" && (
          <div className="space-y-4">
            {aguardando && (
              <p className="rounded-md border border-line bg-surface-2 p-3 text-sm text-ink">
                Elenco confirmado
                {aguardando.confirmado_por ? ` por ${aguardando.confirmado_por}` : ""}
                {aguardando.confirmado_em ? ` em ${diaHora(aguardando.confirmado_em)}` : ""}:{" "}
                {aguardando.tempo_label} a mais.{" "}
                {podeAplicar
                  ? "Falta a cliente confirmar o valor para aplicar."
                  : "A Comercial aplica depois de a cliente confirmar."}
              </p>
            )}

            <fieldset>
              <legend className="mb-2 text-sm text-muted">Tempo a mais</legend>
              <div className="grid grid-cols-4 gap-2">
                {MINUTOS_DA_HORA_EXTRA.map((m) => (
                  <Button
                    key={m}
                    type="button"
                    size="sm"
                    variant={m === minutos ? "default" : "outline"}
                    aria-pressed={m === minutos}
                    className="px-1"
                    disabled={gravando}
                    onClick={() => {
                      setMinutos(m);
                      setRefeita(false);
                    }}
                  >
                    {tempoLabel(m)}
                  </Button>
                ))}
              </div>
            </fieldset>

            {refeita && (
              <p className="rounded-md border border-line bg-gold-soft p-3 text-sm text-gold-ink" role="alert">
                O evento mudou desde que a conta foi aberta. Confira a conta refeita.
              </p>
            )}

            {erroDaConta ? (
              <p className="text-sm text-red" role="alert">
                {erroDaConta}
              </p>
            ) : !dados ? (
              <Skeleton className="h-48 w-full" />
            ) : (
              <div className={contaEmDia ? "" : "opacity-60"} aria-busy={!contaEmDia}>
                <ul className="divide-y divide-line rounded-md border border-line">
                  {dados.linhas.map((linha) => (
                    <LinhaDaConta
                      key={linha.role_id}
                      linha={linha}
                      marcada={idsMarcados.includes(linha.role_id)}
                      veCliente={veCliente}
                      onAlternar={() => alternar(linha.role_id)}
                    />
                  ))}
                </ul>

                {dados.fora.length > 0 && (
                  <div className="mt-3">
                    <p className="text-sm text-muted">Fora da conta</p>
                    <ul className="mt-1 space-y-1">
                      {dados.fora.map((f) => (
                        <li key={f.role_id} className="break-words text-sm text-muted">
                          <span className="text-ink">{f.personagem}</span>
                          {f.pessoa ? ` (${f.pessoa})` : ""}: {f.motivo}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                <div className="mt-3 border-t border-line pt-2">
                  <DataRow label="Cachês a mais">
                    <strong>{brl(dados.total_caches)}</strong>
                  </DataRow>
                  {dados.termino_atual && dados.termino_novo && (
                    <DataRow label="Término">
                      {horaDeIsoLocal(dados.termino_atual)} → {horaDeIsoLocal(dados.termino_novo)}
                    </DataRow>
                  )}
                </div>

                {cliente && (
                  <div className="mt-3 rounded-md border border-line bg-surface-2 p-3">
                    <p className="mb-1 text-sm text-muted">Para a cliente</p>
                    <DataRow label="Funções vendidas">{brl(cliente.total_funcoes)}</DataRow>
                    {/* Sem nota, a base já é o que a cliente paga: uma linha só. */}
                    {cliente.com_nota && (
                      <>
                        <DataRow label={`Com o markup (× ${markupLabel})`}>{brl(cliente.base)}</DataRow>
                        <DataRow label="Imposto da nota">{brl(cliente.imposto)}</DataRow>
                      </>
                    )}
                    <DataRow label={cliente.com_nota ? "A cliente paga" : `A cliente paga (× ${markupLabel})`}>
                      <strong>{brl(cliente.valor)}</strong>
                    </DataRow>
                    <DataRow label="Venda">
                      {brl(cliente.venda_atual)} → {brl(cliente.venda_nova)}
                    </DataRow>
                  </div>
                )}

                {totalMarcadas === 0 && (
                  <p className="mt-3 text-sm text-muted">Selecione pelo menos uma pessoa.</p>
                )}
              </div>
            )}
          </div>
        )}

        {resumo?.disponivel && etapa === "confirmar" && dados && (
          <div className="space-y-3 text-sm text-ink">
            <ul className="list-disc space-y-1 pl-5">
              {cliente && (
                <li>
                  A venda passa de {brl(cliente.venda_atual)} para {brl(cliente.venda_nova)}, com o
                  acréscimo "Hora extra" de {brl(cliente.valor)}.
                </li>
              )}
              <li>
                {pessoas} {brl(dados.total_caches)} a mais no cachê ({dados.tempo_label}); o limite
                de cada vaga sobe junto.
                <ul className="mt-1 space-y-0.5 text-muted">
                  {dados.linhas
                    .filter((linha) => idsMarcados.includes(linha.role_id))
                    .map((linha) => (
                      <li key={linha.role_id} className="flex items-baseline justify-between gap-3">
                        <span className="min-w-0 break-words">{linha.pessoa}</span>
                        <span className="shrink-0">+ {brl(linha.valor_a_mais)}</span>
                      </li>
                    ))}
                </ul>
              </li>
              {dados.termino_atual && dados.termino_novo && (
                <li>
                  {manterTermino
                    ? `O término fica em ${horaDeIsoLocal(dados.termino_atual)}.`
                    : `O término passa de ${horaDeIsoLocal(dados.termino_atual)} para ${horaDeIsoLocal(dados.termino_novo)}.`}
                </li>
              )}
            </ul>
            <label className="flex cursor-pointer items-start gap-3">
              <input
                type="checkbox"
                className="mt-0.5 h-5 w-5 shrink-0 accent-accent"
                checked={manterTermino}
                disabled={gravando}
                onChange={(e) => setManterTermino(e.target.checked)}
              />
              <span>O horário já está certo. Não alterar o término do evento.</span>
            </label>
            {dados.ja_no_banco.length > 0 && (
              <p className="rounded-md border border-line bg-gold-soft p-3 text-gold-ink">
                Cachê já no banco ou pago: {dados.ja_no_banco.join(", ")}. O valor a mais entra como
                alteração de cachê e o Financeiro é avisado.
              </p>
            )}
          </div>
        )}

        {etapa === "feito" && (
          <ul className="list-disc space-y-1 pl-5 text-sm text-ink">
            {avisos.map((aviso) => (
              <li key={aviso}>{aviso}</li>
            ))}
          </ul>
        )}

        {erroDeGravar && (
          <p className="mt-3 text-sm text-red" role="alert">
            {erroDeGravar}
          </p>
        )}
        {falhaAoCopiar && (
          <p className="mt-3 text-sm text-red" role="alert">
            Não foi possível copiar. Tente novamente.
          </p>
        )}

        {/* Em 390 px os botões não cabem numa linha: quebram em vez de sair da tela. */}
        <DialogFooter className="flex-wrap">
          {etapa === "confirmar" ? (
            <>
              <Button variant="ghost" onClick={() => setEtapa("conta")} disabled={gravando}>
                Voltar
              </Button>
              <Button onClick={aplicarConta} loading={aplicar.isPending} disabled={!podeGravar}>
                Aplicar hora extra
              </Button>
            </>
          ) : (
            <>
              <Button variant="ghost" onClick={onClose} disabled={gravando}>
                Fechar
              </Button>
              {resumo?.disponivel && etapa === "conta" && (
                <>
                  <Button variant="outline" onClick={() => copiar("elenco")} disabled={!contaEmDia || totalMarcadas === 0}>
                    {copiado === "elenco" ? "✓ Copiado" : "Copiar para o WhatsApp"}
                  </Button>
                  {cliente && (
                    <Button variant="outline" onClick={() => copiar("cliente")} disabled={!contaEmDia || totalMarcadas === 0}>
                      {copiado === "cliente" ? "✓ Copiado" : "Copiar mensagem para a cliente"}
                    </Button>
                  )}
                  {soConfirmaElenco && (
                    <Button onClick={confirmarElenco} loading={elenco.isPending} disabled={!podeGravar}>
                      Elenco confirmado
                    </Button>
                  )}
                  {podeAplicar && (
                    <Button onClick={() => setEtapa("confirmar")} disabled={!podeGravar}>
                      Revisar e aplicar
                    </Button>
                  )}
                </>
              )}
            </>
          )}
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}
