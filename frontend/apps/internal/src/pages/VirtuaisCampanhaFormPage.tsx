import { useEffect, useState } from "react";
import { copyToClipboard } from "../lib/clipboard";
import { useParams } from "react-router-dom";
import { motion, useReducedMotion } from "framer-motion";
import { CalendarPlus, Lock, LockOpen, Trash2 } from "lucide-react";
import {
  AvatarThumb,
  Badge,
  Button,
  Card,
  CardContent,
  CardHeader,
  CardTitle,
  Combobox,
  ConfirmDialog,
  Input,
  PageHeader,
  Skeleton,
  Table,
  TableCell,
  TableRow,
  type ComboboxOption,
} from "@manto/ui";
import { assetUrl } from "@manto/api-client";
import { MoneyInput, formatBRL } from "@manto/money";
import {
  apiMoneyToNumber,
  numberToApiMoney,
  useFunilCampanha,
  useGerarSlots,
  useMarcarSlotIndisponivel,
  useRemoverSlot,
  useSetVirtualCampaignAcervo,
  useSetVirtualCampaignStatus,
  useUpdateVirtualCampaign,
  useVirtualCampaign,
  VIRTUAL_CAMPAIGN_STATUS_LABELS,
  VIRTUAL_CAMPAIGN_STATUS_TONES,
  VIRTUAL_SLOT_STATUS_LABELS,
  type VirtualCampaignStatus,
  type VirtualFaqItem,
  type VirtualSlot,
} from "../lib/virtuais";

/** Cor do selo do horário (341c): livre neutro, indisponível azul (decisão da equipe), resto dourado. */
const TOM_DO_HORARIO: Record<VirtualSlot["status"], "neutral" | "blue" | "gold"> = {
  livre: "neutral",
  indisponivel: "blue",
  travado: "gold",
  vendido: "gold",
};

/**
 * Edição de uma campanha da Loja de Interações Virtuais (feature 205, US1).
 *
 * Reúne num lugar só o que define a oferta: textos públicos, os três preços, o estoque de horários
 * e as peças do Acervo 3D liberadas.
 *
 * Duas regras da constituição visíveis aqui:
 * - **dinheiro só por `@manto/money`** — `MoneyInput` para digitar, `formatBRL` para exibir;
 *   nenhuma máscara própria (Princípio IX);
 * - **erro da API nunca limpa o formulário** — a mensagem aparece no campo e o que foi digitado
 *   permanece (Princípio V).
 */

interface FieldErrors {
  [field: string]: string;
}

/** Extrai o mapa campo→mensagem do envelope de erro da API. */
function extractFieldErrors(error: unknown): FieldErrors {
  if (error && typeof error === "object" && "fields" in error) {
    const fields = (error as { fields?: unknown }).fields;
    if (fields && typeof fields === "object") return fields as FieldErrors;
  }
  return {};
}

function FieldError({ message }: { message?: string }) {
  if (!message) return null;
  return <p className="mt-1 text-[12px] text-red">{message}</p>;
}

export function VirtuaisCampanhaFormPage() {
  const { id } = useParams<{ id: string }>();
  const campaignId = Number(id);
  const reduceMotion = useReducedMotion();

  const { data: campaign, isLoading } = useVirtualCampaign(
    Number.isFinite(campaignId) ? campaignId : null,
  );
  const updateCampaign = useUpdateVirtualCampaign(campaignId);
  const setStatus = useSetVirtualCampaignStatus(campaignId);
  const gerarSlots = useGerarSlots(campaignId);
  const removerSlot = useRemoverSlot(campaignId);
  const marcarSlot = useMarcarSlotIndisponivel(campaignId);
  // 341c: remover pede confirmação — sem ela, 7 horários saíram por engano em 19/11.
  const [slotParaRemover, setSlotParaRemover] = useState<VirtualSlot | null>(null);
  const setAcervo = useSetVirtualCampaignAcervo(campaignId);

  const [title, setTitle] = useState("");
  const [introHtml, setIntroHtml] = useState("");
  const [toleranceTerms, setToleranceTerms] = useState("");
  const [whatsappPhone, setWhatsappPhone] = useState("");
  const [priceLive, setPriceLive] = useState(0);
  const [priceRecorded, setPriceRecorded] = useState(0);
  const [priceGift, setPriceGift] = useState(0);
  const [recordedCapacity, setRecordedCapacity] = useState(0);
  const [deliveryDays, setDeliveryDays] = useState(7);
  const [deliveryUntil, setDeliveryUntil] = useState("");
  const [faq, setFaq] = useState<VirtualFaqItem[]>([]);
  const [acervoIds, setAcervoIds] = useState<number[]>([]);
  const [listada, setListada] = useState(true);
  const [errors, setErrors] = useState<FieldErrors>({});
  const [cover, setCover] = useState<File | null>(null);
  const [coverPreview, setCoverPreview] = useState<string | null>(null);

  const [slotDate, setSlotDate] = useState("");
  const [slotStart, setSlotStart] = useState("14:00");
  const [slotEnd, setSlotEnd] = useState("18:00");
  const [slotFeedback, setSlotFeedback] = useState<string | null>(null);

  // Carrega o estado do formulário a partir do servidor uma vez que a campanha chega.
  useEffect(() => {
    if (!campaign) return;
    setTitle(campaign.title);
    setIntroHtml(campaign.intro_html ?? "");
    setToleranceTerms(campaign.tolerance_terms ?? "");
    setWhatsappPhone(campaign.whatsapp_phone ?? "");
    setPriceLive(apiMoneyToNumber(campaign.price_live));
    setPriceRecorded(apiMoneyToNumber(campaign.price_recorded));
    setPriceGift(apiMoneyToNumber(campaign.price_gift));
    setRecordedCapacity(campaign.recorded_capacity);
    setDeliveryDays(campaign.recorded_delivery_days);
    setDeliveryUntil(campaign.recorded_delivery_until ?? "");
    setFaq(campaign.faq);
    setAcervoIds(campaign.acervo_item_ids);
    setListada(campaign.listada);
  }, [campaign]);

  const handleSave = () => {
    setErrors({});
    updateCampaign.mutate(
      {
        title,
        intro_html: introHtml,
        tolerance_terms: toleranceTerms,
        whatsapp_phone: whatsappPhone,
        price_live: numberToApiMoney(priceLive),
        price_recorded: numberToApiMoney(priceRecorded),
        price_gift: numberToApiMoney(priceGift),
        recorded_capacity: recordedCapacity,
        recorded_delivery_days: deliveryDays,
        recorded_delivery_until: deliveryUntil,
        faq,
        listada,
        ...(cover ? { cover } : {}),
      },
      {
        onSuccess: () => {
          // A capa já está no servidor; manter o File no estado reenviaria o arquivo a cada
          // salvamento seguinte. A prévia continua sendo a que veio da resposta.
          setCover(null);
          setCoverPreview(null);
        },
        onError: (error) => setErrors(extractFieldErrors(error)),
      },
    );
  };

  const handleStatus = (status: VirtualCampaignStatus) => {
    setErrors({});
    setStatus.mutate(status, { onError: (error) => setErrors(extractFieldErrors(error)) });
  };

  const handleGerarSlots = () => {
    setSlotFeedback(null);
    setErrors({});
    gerarSlots.mutate(
      { date: slotDate, start: slotStart, end: slotEnd },
      {
        onSuccess: (result) =>
          setSlotFeedback(
            `${result.created} horário(s) criado(s)` +
              (result.skipped > 0
                ? ` · ${result.skipped} pulado(s): já existiam ou ficariam sem a pausa de 5 min`
                : ""),
          ),
        onError: (error) => setErrors(extractFieldErrors(error)),
      },
    );
  };

  if (isLoading || !campaign) {
    return (
      <div className="mx-auto max-w-5xl space-y-3 p-4 sm:p-6">
        <Skeleton className="h-10 w-64" />
        <Skeleton className="h-48 w-full" />
      </div>
    );
  }

  // Só as peças ainda não liberadas viram opção — repetir seleção não faz sentido.
  const giftOptions: ComboboxOption[] = campaign.available_gift_items
    .filter((item) => !acervoIds.includes(item.id))
    .map((item) => ({
      value: String(item.id),
      label: item.name,
      imageUrl: assetUrl(item.photo_url),
      imageShape: "square" as const,
    }));

  return (
    <motion.div
      className="mx-auto max-w-5xl space-y-4 p-4 sm:p-6"
      initial={reduceMotion ? false : { opacity: 0, y: 8 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.2 }}
    >
      <PageHeader
        title={campaign.title}
        subtitle={campaign.character?.name ?? undefined}
        actions={
          <div className="flex items-center gap-2">
            <Badge tone={VIRTUAL_CAMPAIGN_STATUS_TONES[campaign.status]}>
              {VIRTUAL_CAMPAIGN_STATUS_LABELS[campaign.status]}
            </Badge>
            {campaign.status !== "publicada" ? (
              <Button
                variant="outline"
                loading={setStatus.isPending}
                onClick={() => handleStatus("publicada")}
              >
                Publicar
              </Button>
            ) : (
              <Button
                variant="outline"
                loading={setStatus.isPending}
                onClick={() => handleStatus("pausada")}
              >
                Pausar
              </Button>
            )}
            <Button loading={updateCampaign.isPending} onClick={handleSave}>
              Salvar
            </Button>
          </div>
        }
      />

      {/* A publicação valida a oferta inteira; quando falta algo, o motivo aparece aqui. */}
      {Object.keys(errors).length > 0 && (
        <div className="rounded-lg border border-red/30 bg-red-soft p-3 text-sm text-red">
          {Object.values(errors)[0]}
        </div>
      )}

      <FunilDaCampanha campaignId={campaign.id} />

      <div className="grid gap-4 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>Conteúdo público</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="title">
                Título
              </label>
              <Input id="title" value={title} onChange={(e) => setTitle(e.target.value)} />
              <FieldError message={errors.title} />
            </div>

            {/* A capa é obrigatória para publicar. Antes não havia como enviá-la por aqui, o
                que travava toda campanha no rascunho — o backend já aceitava o arquivo. */}
            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="cover">
                Foto de capa
              </label>
              <div className="flex items-start gap-3">
                {(coverPreview || campaign.cover_url) && (
                  <img
                    src={coverPreview ?? assetUrl(campaign.cover_url ?? undefined)}
                    alt="Capa da campanha"
                    className="h-24 w-24 shrink-0 rounded-lg border border-line object-cover"
                  />
                )}
                <div className="min-w-0 flex-1">
                  <input
                    id="cover"
                    type="file"
                    accept="image/jpeg,image/png,image/webp"
                    className="w-full text-[13px] text-ink"
                    onChange={(e) => {
                      const file = e.target.files?.[0] ?? null;
                      setCover(file);
                      setCoverPreview(file ? URL.createObjectURL(file) : null);
                    }}
                  />
                  <p className="mt-1 text-[12px] text-muted">
                    JPG, PNG ou WEBP. É o que a família vê no topo da página —{" "}
                    <strong>obrigatória para publicar</strong>.
                  </p>
                  <FieldError message={errors.cover ?? errors.cover_url} />
                </div>
              </div>
            </div>
            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="intro">
                Texto de apresentação
              </label>
              <textarea
                id="intro"
                className="min-h-24 w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                value={introHtml}
                onChange={(e) => setIntroHtml(e.target.value)}
              />
            </div>
            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="tolerance">
                Termos de tolerância
              </label>
              <textarea
                id="tolerance"
                className="min-h-20 w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                value={toleranceTerms}
                onChange={(e) => setToleranceTerms(e.target.value)}
              />
              <FieldError message={errors.tolerance_terms} />
            </div>
            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="whatsapp">
                WhatsApp de atendimento
              </label>
              <Input
                id="whatsapp"
                value={whatsappPhone}
                onChange={(e) => setWhatsappPhone(e.target.value)}
                placeholder="+55 11 99999-8888"
              />
            </div>

            {/* O FAQ já era carregado e reenviado no salvamento, mas não tinha editor — então
                ele saía sempre vazio na landing, que tem a seção pronta para exibi-lo. */}
            <div className="space-y-2">
              <p className="text-[12px] font-medium text-muted">Perguntas frequentes</p>
              {faq.length === 0 && (
                <p className="text-[12px] text-muted">
                  Nenhuma pergunta cadastrada ainda — a seção não aparece na página pública.
                </p>
              )}
              {faq.map((item, index) => (
                <div key={index} className="space-y-1.5 rounded-lg border border-line p-2.5">
                  <Input
                    aria-label={`Pergunta ${index + 1}`}
                    placeholder="Pergunta"
                    value={item.pergunta}
                    onChange={(e) =>
                      setFaq((prev) =>
                        prev.map((f, i) => (i === index ? { ...f, pergunta: e.target.value } : f)),
                      )
                    }
                  />
                  <textarea
                    aria-label={`Resposta ${index + 1}`}
                    placeholder="Resposta"
                    className="min-h-16 w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                    value={item.resposta}
                    onChange={(e) =>
                      setFaq((prev) =>
                        prev.map((f, i) => (i === index ? { ...f, resposta: e.target.value } : f)),
                      )
                    }
                  />
                  <Button
                    size="sm"
                    variant="ghost"
                    onClick={() => setFaq((prev) => prev.filter((_, i) => i !== index))}
                  >
                    Remover
                  </Button>
                </div>
              ))}
              <Button
                size="sm"
                variant="outline"
                onClick={() => setFaq((prev) => [...prev, { pergunta: "", resposta: "" }])}
              >
                + Adicionar pergunta
              </Button>
              <FieldError message={errors.faq} />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Preços e estoque</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            {/* Feature 310: campanha de teste publicada sem aparecer para o público. */}
            <label className="flex items-start gap-2 text-[13px] text-ink">
              <input
                type="checkbox"
                className="mt-0.5 h-4 w-4"
                checked={listada}
                onChange={(e) => setListada(e.target.checked)}
              />
              <span>
                <strong>Aparece na vitrine</strong>
                <span className="block text-[11px] text-muted">
                  Desmarcada, a campanha publicada só é achada por quem tem o link — use para
                  testes.
                </span>
              </span>
            </label>
            <div className="grid grid-cols-3 gap-2">
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="price-live">
                  Chamada ao vivo
                </label>
                <MoneyInput
                  id="price-live"
                  className="w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                  value={priceLive}
                  onValueChange={setPriceLive}
                />
                <FieldError message={errors.price_live} />
              </div>
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="price-recorded">
                  Vídeo gravado
                </label>
                <MoneyInput
                  id="price-recorded"
                  className="w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                  value={priceRecorded}
                  onValueChange={setPriceRecorded}
                />
                <FieldError message={errors.price_recorded} />
              </div>
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="price-gift">
                  Presente 3D
                </label>
                <MoneyInput
                  id="price-gift"
                  className="w-full rounded-lg border border-line bg-surface px-3 py-2 text-[13px] text-ink"
                  value={priceGift}
                  onValueChange={setPriceGift}
                />
                <FieldError message={errors.price_gift} />
              </div>
            </div>

            <div className="grid grid-cols-2 gap-2">
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="capacity">
                  Capacidade de vídeos
                </label>
                <Input
                  id="capacity"
                  type="number"
                  min={0}
                  value={recordedCapacity}
                  onChange={(e) => setRecordedCapacity(Number(e.target.value))}
                />
                <p className="mt-1 text-[11px] text-muted">
                  {campaign.recorded_used} de {campaign.recorded_capacity_total} já vendidos
                </p>
              </div>
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="delivery">
                  Prazo de entrega (dias)
                </label>
                <Input
                  id="delivery"
                  type="number"
                  min={1}
                  value={deliveryDays}
                  onChange={(e) => setDeliveryDays(Number(e.target.value))}
                />
                <FieldError message={errors.recorded_delivery_days} />
              </div>
            </div>

            <div>
              <label className="text-[12px] font-medium text-muted" htmlFor="delivery-until">
                Entrega dos vídeos até
              </label>
              <Input
                id="delivery-until"
                type="date"
                value={deliveryUntil}
                onChange={(e) => setDeliveryUntil(e.target.value)}
              />
              <p className="mt-1 text-[11px] text-muted">
                Preenchida, todo vídeo vendido até esta data tem ela como prazo, e a página mostra
                &quot;entregue até&quot; a data. Vazia, vale o prazo em dias.
              </p>
              <FieldError message={errors.recorded_delivery_until} />
            </div>

            <p className="text-[11px] text-muted">
              Faturado até agora: R$ {formatBRL(apiMoneyToNumber(campaign.revenue))} em{" "}
              {campaign.sold_count} venda(s).
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Estoque de horários</CardTitle>
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="grid grid-cols-3 gap-2">
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="slot-date">
                  Data
                </label>
                <Input
                  id="slot-date"
                  type="date"
                  value={slotDate}
                  onChange={(e) => setSlotDate(e.target.value)}
                />
                <FieldError message={errors.date} />
              </div>
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="slot-start">
                  Início
                </label>
                <Input
                  id="slot-start"
                  type="time"
                  value={slotStart}
                  onChange={(e) => setSlotStart(e.target.value)}
                />
              </div>
              <div>
                <label className="text-[12px] font-medium text-muted" htmlFor="slot-end">
                  Fim
                </label>
                <Input
                  id="slot-end"
                  type="time"
                  value={slotEnd}
                  onChange={(e) => setSlotEnd(e.target.value)}
                />
                <FieldError message={errors.end} />
              </div>
            </div>

            <Button
              variant="outline"
              loading={gerarSlots.isPending}
              disabled={!slotDate}
              onClick={handleGerarSlots}
            >
              <CalendarPlus className="size-4" />
              Gerar horários
            </Button>

            {slotFeedback && <p className="text-[12px] text-green">{slotFeedback}</p>}

            <p className="text-[11px] text-muted">
              {campaign.slots_available} disponível(is) de {campaign.slots_total} horário(s).
              Um horário a cada 15 min: a chamada dura 10 e o artista tem 5 de pausa. Gerar a mesma
              janela novamente não duplica horários.
            </p>

            {marcarSlot.error && (
              <p className="text-[12px] text-red">{marcarSlot.error.message}</p>
            )}

            {campaign.slots.length > 0 && (
              <div className="max-h-48 space-y-1 overflow-y-auto">
                {campaign.slots.map((slot) => (
                  <div
                    key={slot.id}
                    className="flex items-center justify-between rounded border border-line px-2 py-1 text-[12px]"
                  >
                    <span className="text-ink">
                      {new Date(slot.start_at).toLocaleString("pt-BR", {
                        day: "2-digit",
                        month: "2-digit",
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </span>
                    <div className="flex items-center gap-1">
                      <Badge tone={TOM_DO_HORARIO[slot.status]}>
                        {VIRTUAL_SLOT_STATUS_LABELS[slot.status]}
                      </Badge>
                      {/* 341c: reserva combinada fora do site — o horário sai da venda, mas
                          continua na loja, riscado. Só livre ↔ indisponível; o resto tem família. */}
                      {(slot.status === "livre" || slot.status === "indisponivel") && (
                        <button
                          type="button"
                          aria-label={
                            slot.status === "livre"
                              ? "Marcar como indisponível"
                              : "Liberar horário para venda"
                          }
                          title={
                            slot.status === "livre"
                              ? "Marcar como indisponível"
                              : "Liberar horário para venda"
                          }
                          disabled={marcarSlot.isPending}
                          className="rounded p-1.5 text-muted hover:bg-surface-2 hover:text-ink disabled:opacity-50"
                          onClick={() =>
                            marcarSlot.mutate({
                              slotId: slot.id,
                              indisponivel: slot.status === "livre",
                            })
                          }
                        >
                          {slot.status === "livre" ? (
                            <Lock className="size-3.5" />
                          ) : (
                            <LockOpen className="size-3.5" />
                          )}
                        </button>
                      )}
                      {(slot.status === "livre" || slot.status === "indisponivel") && (
                        <button
                          type="button"
                          aria-label="Remover horário"
                          title="Remover horário"
                          className="rounded p-1.5 text-muted hover:bg-surface-2 hover:text-red"
                          onClick={() => setSlotParaRemover(slot)}
                        >
                          <Trash2 className="size-3.5" />
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Presentes 3D liberados</CardTitle>
          </CardHeader>
          <CardContent className="space-y-2">
            {/* Seleção visual: miniatura quadrada ao lado do nome (Princípio XII.2). */}
            <Combobox
              options={giftOptions}
              value={null}
              onChange={(value) => {
                if (!value) return;
                const itemId = Number(value);
                if (acervoIds.includes(itemId)) return;
                const novos = [...acervoIds, itemId];
                setAcervoIds(novos);
                setAcervo.mutate(novos);
              }}
              placeholder="Buscar peça do Acervo 3D…"
              emptyMessage="Nenhuma peça encontrada"
              disabled={setAcervo.isPending}
            />

            {campaign.gift_items.length === 0 ? (
              <p className="text-[12px] text-muted">
                Nenhuma peça liberada — a etapa de presente não aparece no checkout.
              </p>
            ) : (
              <div className="flex flex-wrap gap-2">
                {campaign.gift_items.map((item) => (
                  <div
                    key={item.id}
                    className="flex items-center gap-2 rounded-lg border border-line px-2 py-1"
                  >
                    <AvatarThumb
                      src={assetUrl(item.photo_url)}
                      name={item.name}
                      shape="square"
                      size="sm"
                      fallbackIcon="🎁"
                    />
                    <span className="text-[12px] text-ink">{item.name}</span>
                    <button
                      type="button"
                      aria-label={`Remover ${item.name}`}
                      className="text-muted hover:text-red"
                      onClick={() => {
                        const novos = acervoIds.filter((existing) => existing !== item.id);
                        setAcervoIds(novos);
                        setAcervo.mutate(novos);
                      }}
                    >
                      <Trash2 className="size-3.5" />
                    </button>
                  </div>
                ))}
              </div>
            )}
            <p className="text-[11px] text-muted">
              Valor adicional do presente: R$ {formatBRL(priceGift)}.
            </p>
          </CardContent>
        </Card>
      </div>

      <ConfirmDialog
        open={slotParaRemover !== null}
        title="Remover este horário?"
        description={
          slotParaRemover
            ? `O horário de ${new Date(slotParaRemover.start_at).toLocaleString("pt-BR", {
                day: "2-digit",
                month: "2-digit",
                hour: "2-digit",
                minute: "2-digit",
              })} sai da loja. Para só tirar da venda e deixar aparecendo riscado, use o cadeado.`
            : ""
        }
        confirmLabel="Remover"
        destructive
        pending={removerSlot.isPending}
        error={removerSlot.isError ? removerSlot.error?.message || "Não foi possível remover." : null}
        onConfirm={() => {
          if (!slotParaRemover) return;
          removerSlot.mutate(slotParaRemover.id, { onSuccess: () => setSlotParaRemover(null) });
        }}
        onOpenChange={(aberto) => {
          if (!aberto) setSlotParaRemover(null);
        }}
      />
    </motion.div>
  );
}

/** "16/11" a partir de `AAAA-MM-DD`, pelo texto (sem `Date`, que em UTC volta um dia). */
function diaCurto(iso: string): string {
  const [, mes, dia] = iso.split("-");
  return `${dia}/${mes}`;
}

/** Botão "Copiar" com texto: a pessoa precisa ver que o link foi para a área de transferência. */
function BotaoCopiar({ valor, rotulo }: { valor: string; rotulo: string }) {
  const [copiado, setCopiado] = useState(false);
  const copiar = async () => {
    // Clipboard bloqueado: o link continua visível ao lado para selecionar à mão.
    if (!(await copyToClipboard(valor))) return;
    setCopiado(true);
    setTimeout(() => setCopiado(false), 1800);
  };
  return (
    <Button variant="outline" size="sm" onClick={copiar} aria-label={`Copiar link do ${rotulo}`}>
      {copiado ? "Copiado ✓" : "Copiar"}
    </Button>
  );
}

/**
 * Visitas e vendas da campanha (feature 344): quantas pessoas abriram a página, de onde vieram,
 * quantas reservaram e quantas pagaram — e os links prontos por canal. A contagem é anônima (sem
 * cookie): "visita" é uma abertura da página numa aba.
 */
function FunilDaCampanha({ campaignId }: { campaignId: number }) {
  const { data: funil, isLoading } = useFunilCampanha(campaignId);

  if (isLoading || !funil) {
    return <Skeleton className="h-40 w-full" />;
  }

  const diasComMovimento = [...funil.por_dia]
    .reverse()
    .filter((d) => d.visitas > 0 || d.reservas > 0 || d.vendas > 0);
  const numeros = [
    { rotulo: "Visitas", valor: String(funil.totais.visitas) },
    { rotulo: "Reservas", valor: String(funil.totais.reservas) },
    { rotulo: "Vendas", valor: String(funil.totais.vendas) },
    { rotulo: "Conversão", valor: `${funil.totais.conversao.toLocaleString("pt-BR")}%` },
  ];

  return (
    <Card>
      <CardHeader>
        <CardTitle>Visitas e vendas</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="grid grid-cols-2 gap-2 sm:grid-cols-4">
          {numeros.map((n) => (
            <div key={n.rotulo} className="rounded-lg border border-line px-3 py-2">
              <p className="text-[11px] font-bold uppercase tracking-wide text-muted">{n.rotulo}</p>
              <p className="mt-0.5 text-[22px] font-semibold tabular-nums text-ink">{n.valor}</p>
            </div>
          ))}
        </div>

        {funil.por_origem.length === 0 ? (
          <p className="text-[13px] text-muted">
            Nenhuma visita ainda. Divulgue um dos links abaixo: a contagem começa na primeira pessoa
            que abrir a página.
          </p>
        ) : (
          <Table>
            <thead>
              <TableRow head>
                <TableCell as="th">De onde</TableCell>
                <TableCell as="th" align="right">Visitas</TableCell>
                <TableCell as="th" align="right">Reservas</TableCell>
                <TableCell as="th" align="right">Vendas</TableCell>
                <TableCell as="th" align="right">Conversão</TableCell>
              </TableRow>
            </thead>
            <tbody>
              {funil.por_origem.map((linha) => (
                <TableRow key={linha.origem}>
                  <TableCell>{linha.rotulo}</TableCell>
                  <TableCell align="right" className="tabular-nums">{linha.visitas}</TableCell>
                  <TableCell align="right" className="tabular-nums">{linha.reservas}</TableCell>
                  <TableCell align="right" className="tabular-nums">{linha.vendas}</TableCell>
                  <TableCell align="right" className="tabular-nums">
                    {linha.conversao.toLocaleString("pt-BR")}%
                  </TableCell>
                </TableRow>
              ))}
            </tbody>
          </Table>
        )}

        {diasComMovimento.length > 0 && (
          <div>
            <p className="text-[11px] font-bold uppercase tracking-wide text-muted">
              Últimos 14 dias
            </p>
            <ul className="mt-1 divide-y divide-line text-[13px]">
              {diasComMovimento.map((d) => (
                <li key={d.dia} className="flex justify-between gap-3 py-1.5 tabular-nums">
                  <span className="text-ink">{diaCurto(d.dia)}</span>
                  <span className="text-muted">
                    {d.visitas} visita(s) · {d.reservas} reserva(s) · {d.vendas} venda(s)
                  </span>
                </li>
              ))}
            </ul>
          </div>
        )}

        <div>
          <p className="text-[11px] font-bold uppercase tracking-wide text-muted">
            Links para divulgar
          </p>
          <p className="mt-0.5 text-[12px] text-muted">
            Use um link por canal: é por ele que a visita aparece na linha certa da tabela.
          </p>
          <ul className="mt-2 space-y-1.5">
            {funil.links.map((link) => (
              <li key={link.origem} className="flex items-center gap-2">
                <span className="w-20 shrink-0 text-[13px] text-ink">{link.rotulo}</span>
                <span className="min-w-0 flex-1 truncate text-[12px] text-muted" title={link.url}>
                  {link.url}
                </span>
                <BotaoCopiar valor={link.url} rotulo={link.rotulo} />
              </li>
            ))}
          </ul>
        </div>
      </CardContent>
    </Card>
  );
}
