import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  Badge,
  Button,
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  EnderecoNoMapa,
} from "@manto/ui";
import { assetUrl } from "@manto/api-client";
import { formatBRL } from "@manto/money";
import type { EventoDetalhe } from "../../lib/agenda";
import { copyToClipboard } from "../../lib/clipboard";
import { useCobrarContrato } from "../../lib/contratos";
import {
  buildCobrancaContratoMsg,
  buildCobrancaMsg,
  buildCobrancaReembolsoMsg,
  buildConfirmacaoMsg,
} from "../../lib/eventDetail";
import {
  useDeleteEvent,
  useDevolverAoGoogle,
  useRecusarPedido,
  useSyncEvent,
  useToggleConfirm,
} from "../../lib/eventOps";
import { useMarcarCiente } from "../../lib/notificacoes";
import { KebabMenu, type KebabMenuItem } from "../KebabMenu";
import { AvisarGrupoDialog } from "./AvisarGrupoDialog";
import { AvisosDoEvento } from "./AvisosDoEvento";
import { EditarMotivoDialog } from "./EditarMotivoDialog";
import { ExcluirEventoDialog } from "./ExcluirEventoDialog";
import { HoraExtraDialog } from "./HoraExtraDialog";
import { PedirCancelamentoDialog } from "./PedirCancelamentoDialog";
import { PosEventoDialog } from "./PosEventoDialog";
import { QuadroDoPedido } from "./QuadroDoPedido";
import { DevolverAoGoogleDialog, SumiuDoGoogleBanner } from "./SumiuDoGoogleBanner";
import { formatRange } from "./parts";
import { useRecusaDoCancelado } from "../../lib/recusaDoCancelado";
import { useCurrentUser } from "../../lib/useAuth";

/**
 * Evento marcado "Sumiu do Google Agenda" (features 303 e 306): devolva ao Google ou cancele. O
 * "Excluir ou cancelar" abre direto no cancelar (o servidor recusa só a exclusão).
 */
const MOTIVO_SO_DEVOLVER =
  "Este evento sumiu do Google Agenda: devolva-o ao Google Agenda ou cancele o evento.";

/** `dd/mm/aaaa` a partir de um ISO, sem passar por `toLocaleDateString` de data pura. */
function formatDataCurta(iso: string): string {
  const [ano, mes, dia] = iso.slice(0, 10).split("-");
  return dia && mes && ano ? `${dia}/${mes}/${ano}` : iso;
}

/** Rótulo e cor do badge de tipo do evento (mesmo mapa da tela antiga). */
const TYPE_LABELS: Record<string, { label: string; tone: "blue" | "gold" | "neutral" | "green" }> = {
  "R&I": { label: "Receptivo & Interativo", tone: "blue" },
  RI: { label: "Receptivo & Interativo", tone: "blue" },
  SHOW: { label: "Show", tone: "gold" },
  CORP: { label: "Corporativo", tone: "neutral" },
  VM: { label: "Visita Mágica", tone: "blue" },
  SOCIAL: { label: "Evento Social", tone: "green" },
};

/** Campos exportáveis do elenco, na ordem em que aparecem na linha gerada. */
const EXPORT_FIELDS = [
  { key: "personagem", label: "Personagem" },
  { key: "nome", label: "Nome completo" },
  { key: "birth", label: "Data de nascimento" },
  { key: "cpf", label: "CPF" },
  { key: "rg", label: "RG" },
  { key: "doc", label: "Link documento" },
  { key: "top", label: "Top" },
  { key: "bottom", label: "Bottom" },
  { key: "shoe", label: "Calçado" },
  { key: "height", label: "Altura" },
  { key: "whatsapp", label: "WhatsApp" },
  { key: "cache", label: "Cachê" },
] as const;

type ExportFieldKey = (typeof EXPORT_FIELDS)[number]["key"];

/**
 * O cachê só chega no payload para Casting e Superadmin (`show_casting`, RBAC em `_serialize_role`).
 * A Comercial também abre o modal, mas não recebe o valor — para ela a caixa nem aparece, em vez
 * de uma opção que sempre exporta vazio.
 */
const SO_CASTING: ReadonlySet<ExportFieldKey> = new Set(["cache"]);

/**
 * `YYYY-MM-DD` → `DD/MM/YYYY` sem passar por `new Date()`: a data de nascimento é uma data
 * pura, e `new Date("1998-03-12")` vira meia-noite UTC — que em São Paulo (UTC-3) volta um
 * dia e exportaria 11/03.
 */
function formatBirthDate(iso: string): string {
  const [ano, mes, dia] = iso.slice(0, 10).split("-");
  return dia && mes && ano ? `${dia}/${mes}/${ano}` : iso;
}

/**
 * URL clicável do documento. `assetUrl()` já resolve links absolutos legados (Drive) e a base
 * do Flask em produção; em dev ele devolve o path puro, então a origem entra aqui — o texto
 * exportado sai da tela (WhatsApp, e-mail) e precisa funcionar fora do navegador.
 */
function docLink(path: string): string | null {
  const url = assetUrl(path);
  if (!url) return null;
  return /^https?:\/\//i.test(url) ? url : `${window.location.origin}${url}`;
}

interface ExportElencoDialogProps {
  data: EventoDetalhe;
  open: boolean;
  onOpenChange: (open: boolean) => void;
}

/** Modal "Exportar elenco": monta um texto com os campos escolhidos, pronto para copiar. */
function ExportElencoDialog({ data, open, onOpenChange }: ExportElencoDialogProps) {
  const [fields, setFields] = useState<ExportFieldKey[]>(["personagem", "nome"]);
  const [copied, setCopied] = useState(false);
  const escalados = (data.elenco ?? []).filter((r) => r.talent);
  const podeVerCache = Boolean(data.flags.show_casting);
  const camposVisiveis = EXPORT_FIELDS.filter((f) => podeVerCache || !SO_CASTING.has(f.key));

  const text = escalados
    .map((role) => {
      const talent = role.talent!;
      const partes: string[] = [];
      if (fields.includes("personagem")) partes.push(role.character_name);
      if (fields.includes("nome")) partes.push(talent.name);
      if (fields.includes("birth") && talent.birth_date)
        partes.push(`Nasc: ${formatBirthDate(talent.birth_date)}`);
      if (fields.includes("cpf") && talent.cpf) partes.push(`CPF: ${talent.cpf}`);
      if (fields.includes("rg") && talent.rg) partes.push(`RG: ${talent.rg}`);
      if (fields.includes("doc") && talent.doc_photo_path) {
        const url = docLink(talent.doc_photo_path);
        if (url) partes.push(`Doc: ${url}`);
      }
      if (fields.includes("top") && talent.size_top) partes.push(`Top: ${talent.size_top}`);
      if (fields.includes("bottom") && talent.size_bottom)
        partes.push(`Bottom: ${talent.size_bottom}`);
      if (fields.includes("shoe") && talent.shoe_size) partes.push(`Calçado: ${talent.shoe_size}`);
      if (fields.includes("height") && talent.height_cm) partes.push(`${talent.height_cm}cm`);
      // Dígitos com DDI (`Talent.whatsapp_number`); o "+" deixa o número discável e clicável
      // no WhatsApp de quem recebe o texto.
      if (fields.includes("whatsapp") && talent.whatsapp)
        partes.push(`WhatsApp: +${talent.whatsapp}`);
      // 401: quem recebe por valor fechado não tem cachê deste evento para informar.
      if (podeVerCache && fields.includes("cache") && role.valor_fechado) partes.push("Cachê: valor fechado");
      else if (podeVerCache && fields.includes("cache") && role.cache_value)
        partes.push(`Cachê: R$ ${formatBRL(role.cache_value)}`);
      return partes.join(" — ");
    })
    .join("\n");

  const toggle = (key: ExportFieldKey) =>
    setFields((prev) => (prev.includes(key) ? prev.filter((f) => f !== key) : [...prev, key]));

  const copy = async () => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard bloqueado: o texto segue visível no textarea para seleção manual.
    }
  };

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent open={open} className="max-w-lg">
        <DialogHeader>
          <DialogTitle>Exportar elenco</DialogTitle>
        </DialogHeader>
        {escalados.length === 0 ? (
          <p className="text-sm text-muted">Nenhum talento escalado ainda.</p>
        ) : (
          <>
            <p className="mb-3 text-sm text-muted">
              {escalados.length} pessoa(s) escalada(s). Selecione os campos:
            </p>
            <div className="mb-3 flex flex-wrap gap-x-4 gap-y-2">
              {camposVisiveis.map((field) => (
                <label key={field.key} className="flex items-center gap-2 text-sm text-ink">
                  <input
                    type="checkbox"
                    className="h-4 w-4"
                    checked={fields.includes(field.key)}
                    onChange={() => toggle(field.key)}
                  />
                  {field.label}
                </label>
              ))}
            </div>
            <textarea
              readOnly
              rows={8}
              value={text}
              aria-label="Texto do elenco"
              className="w-full rounded-md border border-line bg-surface-2 p-2 font-mono text-xs text-ink"
            />
          </>
        )}
        <DialogFooter>
          <Button size="sm" onClick={copy} disabled={!text}>
            {copied ? "✓ Copiado" : "Copiar texto"}
          </Button>
        </DialogFooter>
        <span aria-live="polite" className="sr-only">
          {copied ? "Elenco copiado" : ""}
        </span>
      </DialogContent>
    </Dialog>
  );
}

export interface EventHeaderProps {
  data: EventoDetalhe;
}

/**
 * Cabeçalho da tela: título, badges de tipo/confirmação, faixa horária e o menu
 * "⋯ Ferramentas" com as ações comerciais e operacionais do evento (feature 190).
 *
 * Toda ação que copia texto dá retorno imediato na própria tela ("✓ Copiado", com
 * `aria-live`) — nenhum item do menu fica "morto" ao clique (Princípio V).
 */
export function EventHeader({ data }: EventHeaderProps) {
  const navigate = useNavigate();
  const event = data.event;
  const sync = useSyncEvent(event.id);
  const confirm = useToggleConfirm(event.id);
  const remove = useDeleteEvent(event.id);
  const recusar = useRecusarPedido(event.id);
  const { data: usuario } = useCurrentUser();
  const [posEventoOpen, setPosEventoOpen] = useState(false);
  const [horaExtraOpen, setHoraExtraOpen] = useState(false);
  const cobrarContrato = useCobrarContrato(event.id);
  // A devolução mora aqui, não no banner: o banner some no sucesso, e callback de `mutate` não
  // dispara em componente desmontado (TanStack Query 5).
  const devolver = useDevolverAoGoogle(event.id);
  // Feature 339: o "Ciente" da faixa mora aqui pelo mesmo motivo — a faixa some no sucesso.
  const ciente = useMarcarCiente(event.id);
  const [exportOpen, setExportOpen] = useState(false);
  const [avisarOpen, setAvisarOpen] = useState(false);
  const [deleteOpen, setDeleteOpen] = useState(false);
  const [solicitarOpen, setSolicitarOpen] = useState(false);
  const [recusarOpen, setRecusarOpen] = useState(false);
  const [motivoRecusa, setMotivoRecusa] = useState("");
  const [devolverOpen, setDevolverOpen] = useState(false);
  const [motivoOpen, setMotivoOpen] = useState(false);
  const [aviso, setAviso] = useState("");
  const cancelado = Boolean(event.cancelled_at);
  const [recusa, dispensarRecusa] = useRecusaDoCancelado(event.id);
  const marcado = Boolean(event.sumiu_do_google);

  // `duracao` maior para frase longa (o resultado da devolução): 2,2 s não dá para ler.
  const anunciar = (mensagem: string, duracao = 2200) => {
    setAviso(mensagem);
    setTimeout(() => setAviso(""), duracao);
  };

  const abrirDevolver = () => {
    devolver.reset();
    setDevolverOpen(true);
  };

  const confirmarDevolver = () =>
    devolver.mutate(undefined, {
      onSuccess: (updated) => {
        setDevolverOpen(false);
        anunciar(
          updated.devolucao_google?.resultado === "reapareceu"
            ? "O evento já estava de volta no Google Agenda — a marca foi retirada."
            : "Evento devolvido ao Google Agenda.",
          6000,
        );
      },
      onError: (erro) => {
        // Erro de estado: a tela estava velha (o hook recarrega o evento) — o diálogo fecha e a
        // mensagem fica na linha de erro do cabeçalho. Os demais aparecem dentro do diálogo.
        const codigo = erro.details?.codigo;
        if (codigo === "nao_marcado" || codigo === "cancelado") setDevolverOpen(false);
      },
    });

  const copiar = async (texto: string, sucesso: string) =>
    anunciar((await copyToClipboard(texto)) ? sucesso : "Não foi possível copiar.");

  const mensagens = data.mensagens;
  const canComercial = Boolean(data.flags.can_confirm);
  const canCasting = Boolean(data.flags.show_casting);
  const canDelete = Boolean(data.flags.can_delete);
  // Mesmo gate do endpoint (`_can_edit_event`); no cancelado o servidor recusa (409).
  const podeAvisarGrupo = Boolean(data.flags.can_edit_event) && !cancelado;
  const reembolsosPendentes = data.reembolsos_pendentes_total ?? 0;
  const cobrancaLiberada = Boolean(data.cobranca?.enabled);
  // Feature 299: no outro evento do grupo a mensagem sairia com os personagens e a data DESTE
  // evento, mas quem cobra é o principal — o servidor já manda `enabled: false`; o título explica.
  const cobrancaNoPrincipal = data.cobranca?.escopo === "grupo_outro";

  const items: KebabMenuItem[] = [];
  // No evento marcado (303) o servidor manda o link nulo; o Sincronizar continua, para responder
  // que o evento não está mais no Google em vez de sumir do menu.
  if ((event.google_html_link || event.sumiu_do_google) && canCasting) {
    items.push({ label: "🔄 Sincronizar", onClick: () => sync.mutate() });
  }
  if (canCasting || canComercial) {
    items.push({ label: "📋 Exportar elenco", onClick: () => setExportOpen(true) });
  }
  // Feature 374: o item aparece em todo evento que entra na regra, mesmo antes do dia — o diálogo
  // explica que a hora extra só vale no dia do evento. Fora da regra (cancelado, grupo,
  // EducaManto, sem venda), o item some.
  if (data.hora_extra && data.hora_extra.codigo !== "fora_do_escopo" && !cancelado) {
    items.push({
      label: "⏱️ Calcular hora extra",
      title: "A cliente pediu mais tempo no dia do evento",
      onClick: () => setHoraExtraOpen(true),
    });
  }
  if (canComercial) {
    if (event.google_html_link) {
      items.push({
        label: "📅 Editar no Google Agenda",
        onClick: () => window.open(event.google_html_link!, "_blank", "noopener"),
      });
    }
    if (mensagens) {
      items.push({
        label: "✅ Confirmar dados do evento",
        title: "Copiar mensagem de confirmação do evento",
        onClick: () => copiar(buildConfirmacaoMsg(mensagens), "Mensagem copiada."),
      });
      items.push({
        label: "💰 Cobrança",
        disabled: !cobrancaLiberada,
        title: cobrancaNoPrincipal
          ? "A cobrança deste grupo está no evento principal"
          : cobrancaLiberada
            ? "Copiar mensagem de cobrança do valor em aberto"
            : "Sem valor em aberto para cobrar",
        onClick: () => copiar(buildCobrancaMsg(mensagens), "Mensagem de cobrança copiada."),
      });
      items.push({
        label: "💸 Cobrar reembolsos",
        disabled: reembolsosPendentes <= 0,
        title:
          reembolsosPendentes > 0
            ? `Copiar cobrança de R$ ${formatBRL(reembolsosPendentes)} em reembolsos`
            : "Nenhum reembolso pendente neste evento",
        onClick: () =>
          copiar(buildCobrancaReembolsoMsg(mensagens), "Mensagem de reembolso copiada."),
      });
      // Feature 317: só com o bloco do contrato (servidor novo, integração respondendo). Copia
      // primeiro (o navegador exige o gesto do clique) e depois registra quem cobrou.
      const contrato = data.contrato;
      if (contrato?.integracao_ligada) {
        const documento = contrato.documento;
        items.push({
          label: "📝 Cobrar contrato",
          disabled: !contrato.pode_cobrar || !documento,
          title: contrato.pode_cobrar
            ? "Copiar a mensagem que explica como assinar pela ClickSign"
            : (contrato.motivo_bloqueio ?? "Sem contrato para cobrar"),
          onClick: async () => {
            if (!documento) return;
            const copiou = await copyToClipboard(
              buildCobrancaContratoMsg(mensagens, documento.canal, mensagens.contrato_prazo),
            );
            if (!copiou) {
              anunciar("Não foi possível copiar.");
              return;
            }
            cobrarContrato.mutate(documento.id, {
              onSuccess: () => anunciar("Mensagem do contrato copiada. Cobrança registrada."),
              onError: () => anunciar("Mensagem copiada, mas a cobrança não foi registrada."),
            });
          },
        });
      }
    }
    // Feature 312: no cancelado não se confirma nem se pede avaliação (o servidor recusa).
    if (!cancelado) {
    items.push({
      label: event.confirmed ? "✓ Evento confirmado — desfazer" : "☐ Marcar evento como confirmado",
      onClick: () => confirm.mutate(),
    });
    // Feature 350: o "Pedir feedback" virou o pós-evento único — uma mensagem com fotos,
    // avaliação, indicação e o convite para receber novidades (copiar ou enviar pela conversa).
    items.push({
      label: "💬 Pós-evento (avaliação e indicação)",
      title:
        data.feedback_link_pendente === false
          ? "A cliente já avaliou; ainda é possível mandar fotos e o pedido de indicação"
          : "Mensagem do dia seguinte: fotos, avaliação, indicação e novidades",
      onClick: () => setPosEventoOpen(true),
    });
    }
  }
  // Desde a 210 os dados do evento são editados na própria aba onde aparecem; o formulário em
  // bloco continua aqui para quem quer mexer em elenco, clientes e valores de uma vez só —
  // deixou de ser o caminho obrigatório, então saiu da barra e virou item de menu.
  // Feature 306: no cancelado, a edição em bloco não corrige venda (o servidor recusa) — some.
  if (data.flags.can_edit_core && !cancelado) {
    items.push({
      label: "✏️ Editar tudo (formulário completo)",
      title: "Abrir o formulário em bloco — elenco, clientes e valores na mesma tela",
      onClick: () => navigate(`/events/${event.id}/edit`),
    });
  }
  // Excluir/cancelar é só do Superadmin (feature 224). O Comercial solicita e o Superadmin
  // decide — a ação mexe em dinheiro recebido, comissão paga e devolução ao cliente.
  if (!cancelado) {
    if (data.flags.can_delete) {
      items.push({
        label: marcado ? "🗑 Cancelar evento" : "🗑 Excluir ou cancelar",
        destructive: true,
        title: marcado ? MOTIVO_SO_DEVOLVER : undefined,
        onClick: () => setDeleteOpen(true),
      });
    } else if (data.flags.can_request_delete) {
      // Feature 315: o servidor diz por que este dia não recebe pedido (ensaio, cachê pago).
      const pedido = event.deletion_request;
      const bloqueio = event.pedido_bloqueado;
      items.push({
        label: "🗑 Solicitar cancelamento",
        destructive: true,
        disabled: Boolean(pedido || bloqueio),
        title: pedido
          ? pedido.requested_by
            ? `Pedido de ${pedido.requested_by} aguardando o Superadmin`
            : "Já existe um pedido aguardando o Superadmin"
          : bloqueio
            ? bloqueio.frase
            : "Pede ao Superadmin que cancele este evento — ele recebe o aviso no sino",
        onClick: () => setSolicitarOpen(true),
      });
    }
  }

  const typeInfo = TYPE_LABELS[event.event_type] ?? {
    label: event.event_type,
    tone: "neutral" as const,
  };
  const pendente =
    sync.isPending ||
    confirm.isPending ||
    remove.isPending ||
    cobrarContrato.isPending;

  return (
    <header className="mb-4">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div className="min-w-0">
          <h1 className="text-xl font-semibold text-ink sm:text-2xl">{event.title}</h1>
          <div className="mt-1.5 flex flex-wrap items-center gap-2 text-sm text-muted">
            {event.event_type && <Badge tone={typeInfo.tone}>{typeInfo.label}</Badge>}
            <span className="tabular-nums">{formatRange(event.start_at, event.end_at)}</span>
            {/* O ícone de local faz o papel do "•" de antes; sem endereço, não desenha nada. */}
            <EnderecoNoMapa endereco={event.location} />
            {event.confirmed && (
              <Badge tone="green">
                ✓ Confirmado{event.confirmed_by ? ` por ${event.confirmed_by}` : ""}
              </Badge>
            )}
          </div>
        </div>
        <div className="flex shrink-0 items-center gap-2">
          {pendente && <span className="text-sm text-muted">Salvando…</span>}
          {/* Feature 392: no lugar da captura da tela (que levava valor e dado da cliente). */}
          {podeAvisarGrupo && (
            <Button size="sm" onClick={() => setAvisarOpen(true)}>
              Avisar grupo
            </Button>
          )}
          {items.length > 0 && (
            <KebabMenu items={items} label="Ferramentas do evento" triggerLabel="Ferramentas" />
          )}
          <Button asChild variant="outline" size="sm">
            <Link to="/agenda">
              <span aria-hidden="true">←</span>
              <span className="hidden sm:inline">Voltar para a Agenda</span>
              <span className="sr-only sm:hidden">Voltar para a Agenda</span>
            </Link>
          </Button>
        </div>
      </div>

      {cancelado && (
        <div className="mt-3 rounded-md border border-red bg-red-soft p-3 text-sm" role="alert">
          <div className="flex flex-wrap items-start justify-between gap-2">
            <div className="min-w-0">
              <p className="font-semibold text-red">
                Evento cancelado
                {event.cancelled_at ? ` em ${formatDataCurta(event.cancelled_at)}` : ""}
              </p>
              {/* Feature 312 (Q9): motivo e autor só chegam a Comercial, Financeiro e Superadmin;
                  para os outros a linha não existe (nunca "Sem motivo registrado"). */}
              {(event.cancellation_reason || event.cancelled_by) && (
                <p className="mt-0.5 text-ink">
                  {event.cancellation_reason || "Sem motivo registrado."}
                  {event.cancelled_by ? ` — por ${event.cancelled_by}` : ""}
                </p>
              )}
            </div>
            {data.flags.can_edit_motivo_cancelado && (
              <Button variant="outline" size="sm" onClick={() => setMotivoOpen(true)}>
                Editar motivo
              </Button>
            )}
          </div>
          <p className="mt-1 text-muted">
            Saiu da agenda e das listas do sistema; permanece na página de Cancelamentos e no card
            “Cancelamentos do período”. Esta tela é somente para consulta; apenas os dados de venda
            (valores, comprovantes, devolução, multas) continuam editáveis, pelo Superadmin.
          </p>
          {recusa && (
            <div className="mt-2 flex flex-wrap items-start justify-between gap-2 rounded border border-red/40 bg-surface px-2 py-1.5">
              <p className="min-w-0 text-ink">
                <span className="font-medium">O que você pediu não foi feito:</span> {recusa}
              </p>
              <Button variant="ghost" size="sm" onClick={dispensarRecusa}>
                Entendi
              </Button>
            </div>
          )}
        </div>
      )}

      <AvisosDoEvento
        avisos={data.avisos ?? []}
        elenco={data.elenco ?? []}
        onCiente={(id) => ciente.mutate(id)}
        enviando={ciente.isPending ? (ciente.variables ?? null) : null}
        falhou={ciente.isError ? (ciente.variables ?? null) : null}
        eventId={event.id}
        podeTrocarPersonagem={Boolean(data.flags.show_casting) && !data.flags.somente_consulta}
      />

      {/* Antes do pedido de cancelamento: quando os dois existem, o sumiço é o que explica o resto. */}
      <SumiuDoGoogleBanner
        data={data}
        onDevolver={abrirDevolver}
        onCancelar={data.flags.can_delete ? () => setDeleteOpen(true) : undefined}
      />

      {event.deletion_request && (
        <QuadroDoPedido
          pedido={event.deletion_request}
          ehAutor={usuario?.id != null && event.deletion_request.requested_by_id === usuario.id}
          acoes={
            canDelete && (
              <div className="mt-2 flex flex-wrap gap-2">
                <Button
                  size="sm"
                  variant="outline"
                  title={marcado ? MOTIVO_SO_DEVOLVER : undefined}
                  onClick={() => setDeleteOpen(true)}
                >
                  Analisar e decidir
                </Button>
                <Button
                  size="sm"
                  variant="ghost"
                  onClick={() => {
                    recusar.reset();
                    setMotivoRecusa("");
                    setRecusarOpen(true);
                  }}
                >
                  Recusar pedido
                </Button>
              </div>
            )
          }
        />
      )}
      {!event.deletion_request && event.pedido_da_venda && (
        <div className="mt-3 rounded-md border border-gold/40 bg-gold-soft p-3 text-sm" role="status">
          <p className="font-semibold text-gold-ink">Cancelamento pedido — aguardando o Superadmin</p>
          <p className="mt-0.5 text-ink">
            Pedido feito no{" "}
            <Link className="underline" to={`/events/${event.pedido_da_venda.principal_id}`}>
              1º dia da venda
            </Link>{" "}
            em {formatDataCurta(event.pedido_da_venda.requested_at)}, para todos os dias.
          </p>
        </div>
      )}

      <p aria-live="polite" className="mt-2 min-h-[1.25rem] text-sm text-green">
        {aviso}
      </p>
      {sync.isError && <p className="text-sm text-red">{sync.error?.message}</p>}
      {remove.isError && <p className="text-sm text-red">{remove.error?.message}</p>}
      {devolver.isError && !devolverOpen && (
        <p className="text-sm text-red">{devolver.error?.message}</p>
      )}

      <ExportElencoDialog data={data} open={exportOpen} onOpenChange={setExportOpen} />
      {podeAvisarGrupo && (
        <AvisarGrupoDialog eventId={event.id} open={avisarOpen} onOpenChange={setAvisarOpen} />
      )}

      <DevolverAoGoogleDialog
        title={event.title}
        startAt={event.start_at}
        endAt={event.end_at}
        open={devolverOpen}
        pending={devolver.isPending}
        error={devolver.isError ? devolver.error?.message : null}
        onConfirm={confirmarDevolver}
        // O `ConfirmDialog` só trava o "Cancelar": Esc, clique fora e o X fechariam no meio.
        onOpenChange={(aberto) => {
          if (!devolver.isPending) setDevolverOpen(aberto);
        }}
      />

      <PosEventoDialog
        eventId={posEventoOpen ? event.id : null}
        onClose={() => setPosEventoOpen(false)}
        onAviso={(mensagem) => anunciar(mensagem, 3000)}
      />

      <HoraExtraDialog
        data={data}
        aberto={horaExtraOpen}
        onClose={() => setHoraExtraOpen(false)}
        onAviso={(mensagem) => anunciar(mensagem, 3000)}
      />

      <ExcluirEventoDialog
        eventId={event.id}
        eventTitle={event.title}
        open={deleteOpen}
        onOpenChange={setDeleteOpen}
        pedido={event.deletion_request}
      />
      <Dialog open={recusarOpen} onOpenChange={(aberto) => !recusar.isPending && setRecusarOpen(aberto)}>
        <DialogContent open={recusarOpen}>
          <DialogHeader>
            <DialogTitle>Recusar o pedido de cancelamento</DialogTitle>
          </DialogHeader>
          <p className="text-sm text-ink">
            O evento segue normal e quem pediu é avisado no sino, com o motivo abaixo.
          </p>
          <label className="mt-2 block text-xs font-semibold uppercase text-muted" htmlFor="motivo-recusa">
            Motivo (opcional)
          </label>
          <textarea
            id="motivo-recusa"
            rows={3}
            value={motivoRecusa}
            onChange={(e) => setMotivoRecusa(e.target.value)}
            className="w-full rounded-md border border-line bg-panel p-2 text-sm text-ink focus:outline-none focus:ring-2 focus:ring-blue"
          />
          {recusar.isError && (
            <p className="text-sm text-red" role="alert">
              {recusar.error?.message}
            </p>
          )}
          <DialogFooter>
            <Button variant="outline" size="sm" onClick={() => setRecusarOpen(false)} disabled={recusar.isPending}>
              Voltar
            </Button>
            <Button
              size="sm"
              loading={recusar.isPending}
              onClick={() =>
                recusar.mutate(
                  { motivo: motivoRecusa.trim() || undefined },
                  {
                    onSuccess: () => {
                      setRecusarOpen(false);
                      anunciar("Pedido recusado — quem pediu foi avisado.");
                    },
                    onError: (e) => {
                      if (e.details?.codigo === "sem_pedido") {
                        setRecusarOpen(false);
                        anunciar("Este pedido já foi decidido — o evento foi recarregado.", 6000);
                      }
                    },
                  },
                )
              }
            >
              Recusar pedido
            </Button>
          </DialogFooter>
        </DialogContent>
      </Dialog>
      {cancelado && data.flags.can_edit_motivo_cancelado && (
        <EditarMotivoDialog
          eventId={event.id}
          motivo={event.cancellation_reason ?? ""}
          open={motivoOpen}
          onOpenChange={setMotivoOpen}
        />
      )}
      {data.flags.can_request_delete && !data.flags.can_delete && (
        <PedirCancelamentoDialog
          data={data}
          open={solicitarOpen}
          onOpenChange={setSolicitarOpen}
          onEnviado={() => anunciar("Pedido enviado ao Superadmin.", 4000)}
          onRecusado={(mensagem) => anunciar(mensagem, 6000)}
        />
      )}
    </header>
  );
}
