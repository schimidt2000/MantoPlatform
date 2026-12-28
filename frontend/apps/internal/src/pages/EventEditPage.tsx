import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { FormProvider, useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { motion, useReducedMotion } from "framer-motion";
import { TriangleAlert } from "lucide-react";
import { Button, Card, PageHeader, Skeleton } from "@manto/ui";
import { ApiRequestError } from "@manto/api-client";
import { useEvent } from "../lib/agenda";
import { dataDeIsoLocal, horaDeIsoLocal } from "../lib/horaLocal";
import {
  eventSchema,
  DEFAULT_EVENT_FORM_VALUES,
  FIELD_ORDER,
  SERVER_FIELD_MAP,
  camposDaNota,
  notaDoFormulario,
  primeiroCampoDoErro,
  type EventFormValues,
} from "../lib/eventFormSchema";
import { useDocDoContratante } from "../lib/notaFiscal";
import {
  useEventCreateOptions,
  useUpdateEvent,
  type CharacterInput,
  type ClientLinkInput,
  type EventUpdateInput,
  type ObservationInput,
  type PendingPaymentProof,
} from "../lib/eventCreate";
import { useAddPayment, useAddContract, useAddReimbursement } from "../lib/eventAttachments";
import { useAddImageObservation } from "../lib/observations";
import type { SelectedFormResponse } from "../components/FormResponsePicker";
import { ClienteBlock } from "../components/EventFormBlocks/ClienteBlock";
import { DadosEventoBlock } from "../components/EventFormBlocks/DadosEventoBlock";
import { ElencoBlock } from "../components/EventFormBlocks/ElencoBlock";
import { ValoresBlock } from "../components/EventFormBlocks/ValoresBlock";
import { AlertaBvDoOrcamento } from "../components/EventDetail/AlertaBvDoOrcamento";
import { PagamentoBlock } from "../components/EventFormBlocks/PagamentoBlock";
import { ContratoBlock } from "../components/EventFormBlocks/ContratoBlock";
import { ObservacoesBlock } from "../components/EventFormBlocks/ObservacoesBlock";
import {
  PendingAttachmentsPanel,
  type AttachmentUploadStatus,
} from "../components/PendingAttachmentsPanel";

type PendingAttachment =
  | { id: string; kind: "payment"; proof: PendingPaymentProof }
  | { id: string; kind: "contract"; file: File; signed: boolean }
  | { id: string; kind: "reimbursement"; description: string; amount: number; file: File | null }
  | { id: string; kind: "observation-image"; content: string; label: string; file: File };

/** Avisos não-bloqueantes do que a edição removeu automaticamente (feature 239, decisão 7 —
 * troca de tipo saindo de SHOW cancela ensaio e vagas de som). O evento já foi salvo quando
 * isto aparece; "Ver evento" segue para a página do evento como a navegação normal faria. */
function AvisosCard({ avisos, onVerEvento }: { avisos: string[]; onVerEvento: () => void }) {
  return (
    <Card className="mb-4 flex items-start gap-3 border-l-4 border-l-gold px-4 py-3">
      <TriangleAlert className="mt-0.5 h-4 w-4 shrink-0 text-gold-ink" aria-hidden="true" />
      <div className="flex-1 space-y-1 text-sm text-ink">
        {avisos.map((aviso, i) => (
          <p key={i}>{aviso}</p>
        ))}
      </div>
      <Button size="sm" onClick={onVerEvento}>
        Ver evento
      </Button>
    </Card>
  );
}

export function EventEditPage() {
  const params = useParams<{ id: string }>();
  const eventId = Number(params.id);
  const navigate = useNavigate();
  const reduceMotion = useReducedMotion();

  const eventQuery = useEvent(eventId);
  const options = useEventCreateOptions();
  const updateEvent = useUpdateEvent(eventId);

  const [serverError, setServerError] = useState<string | null>(null);
  // Avisos não-bloqueantes da troca de tipo saindo de SHOW (feature 239, decisão 7) — o evento
  // já foi salvo quando isto aparece; só segura a navegação automática até o usuário ver.
  const [avisos, setAvisos] = useState<string[]>([]);
  const [loaded, setLoaded] = useState(false);
  const [characters, setCharacters] = useState<CharacterInput[]>([]);
  // Hotfix 356: o cachê de cada vaga como a tela abriu — só o que mudou daqui vai no PATCH.
  const [cacheCarregado, setCacheCarregado] = useState<Record<number, number | null>>({});
  const [coordinatorTalentId, setCoordinatorTalentId] = useState<number | null>(null);
  const [clients, setClients] = useState<(ClientLinkInput & { name: string })[]>([]);
  // Feature 323: o documento do contratante que está na tela (trocar o cliente troca a sugestão).
  const docDoContratante = useDocDoContratante(clients);
  const [formResponse, setFormResponse] = useState<SelectedFormResponse | null>(null);
  const [hasReembolso, setHasReembolso] = useState(false);
  const [reembolsoDescription, setReembolsoDescription] = useState("");
  const [reembolsoAmount, setReembolsoAmount] = useState(0);
  const [reembolsoInvoiceFile, setReembolsoInvoiceFile] = useState<File | null>(null);
  const [paymentProofs, setPaymentProofs] = useState<PendingPaymentProof[]>([]);
  const [contractFile, setContractFile] = useState<File | null>(null);
  const [contractSigned, setContractSigned] = useState(false);
  const [observations, setObservations] = useState<ObservationInput[]>([]);

  const [attachments, setAttachments] = useState<PendingAttachment[]>([]);
  const [attachmentStatus, setAttachmentStatus] = useState<Record<string, AttachmentUploadStatus>>({});
  const [uploadingAttachments, setUploadingAttachments] = useState(false);

  const methods = useForm<EventFormValues>({
    resolver: zodResolver(eventSchema),
    mode: "onBlur",
    defaultValues: DEFAULT_EVENT_FORM_VALUES,
  });
  const { handleSubmit, setError, setFocus, reset, formState } = methods;
  const { errors, isSubmitting } = formState;
  // Hotfix 356: a mesma flag que faz o servidor mandar (ou não) o cachê de cada vaga.
  const cacheOculto = !eventQuery.data?.flags.show_casting;

  useEffect(() => {
    if (!eventQuery.data || loaded) return;
    const data = eventQuery.data;
    const cortesia = data.venda?.is_cortesia_permuta ?? false;
    const valorGravado = data.venda?.sale_value ?? null;
    const satelite = Boolean(data.event.is_satellite);
    reset({
      ...DEFAULT_EVENT_FORM_VALUES,
      title: data.event.title,
      event_type: data.event.event_type || "",
      // `start_at`/`end_at` são horário de parede de São Paulo, não instante UTC — recortar a
      // string (ver `lib/horaLocal.ts`). Passar por `new Date(...).toISOString()` deslocava o
      // formulário em +3h e regravava o evento errado no banco e no Google Agenda.
      date: dataDeIsoLocal(data.event.start_at),
      start: horaDeIsoLocal(data.event.start_at),
      end: horaDeIsoLocal(data.event.end_at),
      location: data.event.location || "",
      // A descrição vai inteira no PATCH: hidratar vazio apagava a descrição do evento (e a do
      // Google Agenda junto) a cada salvamento.
      description: data.event.description || "",
      needs_rehearsal: data.event.needs_rehearsal,
      is_cortesia_permuta: cortesia,
      // Feature 299: vazio ou zero abre com "Valor a definir" marcado (o evento importado do
      // Google salva o título sem pedir valor); o R$ 0,01 abre desmarcado, com o valor à mostra, e
      // os valores gravados vão junto para o Zod aceitar o mesmo valor simbólico (R32). No outro
      // evento de um grupo a marca vem marcada e travada: a venda mora no principal.
      valor_a_definir: satelite || (!cortesia && (valorGravado == null || valorGravado === 0)),
      valor_original: valorGravado,
      valor_original_bruto: data.venda?.sale_value_gross ?? null,
      satelite,
      sale_value: valorGravado ?? 0,
      sale_value_gross: data.venda?.sale_value_gross ?? 0,
      transport_value: data.venda?.transport_value ?? 0,
      acrescimo_value: data.venda?.acrescimo_value ?? 0,
      with_invoice: data.venda?.with_invoice ?? false,
      ...camposDaNota(data.venda?.nota),
      seller_id: data.venda?.seller_id ? String(data.venda.seller_id) : "",
      sale_date: data.venda?.sale_date || "",
      payment_method: data.venda?.payment_method || "",
      payment_installments: data.venda?.payment_installments
        ? String(data.venda.payment_installments)
        : "",
      payment_due_date: data.venda?.payment_due_date || "",
    });

    const roles = data.elenco ?? [];
    setCacheCarregado(
      Object.fromEntries(
        roles.filter((r) => r.role_type === "character").map((r) => [r.role_id, r.cache_value ?? null]),
      ),
    );
    setCharacters(
      roles
        .filter((r) => r.role_type === "character")
        .map((r) => ({
          role_id: r.role_id,
          name: r.character_name,
          figurino_sheet_id: r.figurino_sheet_id,
          cache_value: r.cache_value ?? null,
          needs_makeup: r.needs_makeup,
          is_singer: r.is_singer,
          talent_id: r.talent?.id ?? null,
          valor_fechado: r.valor_fechado
            ? { nome: r.valor_fechado.nome, talent_id: r.talent?.id ?? null }
            : null,
        })),
    );
    const coordinator = roles.find(
      (r) => r.role_type === "extra" && r.character_name === "Coordenador",
    );
    setCoordinatorTalentId(coordinator?.talent?.id ?? null);

    setClients(
      (data.venda?.clients ?? []).map((c) => ({
        client_id: c.client_id,
        relation: c.relation,
        name: c.name ?? "",
      })),
    );
    setFormResponse(data.venda?.form_response ?? null);

    setLoaded(true);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [eventQuery.data, loaded]);

  const addPayment = useAddPayment(eventId);
  const addContract = useAddContract(eventId);
  const addReimbursement = useAddReimbursement(eventId);
  const addImageObservation = useAddImageObservation(eventId);

  const uploadOne = async (item: PendingAttachment) => {
    setAttachmentStatus((s) => ({ ...s, [item.id]: "uploading" }));
    try {
      if (item.kind === "payment") {
        await addPayment.mutateAsync({ amount: item.proof.amount, file: item.proof.file });
      } else if (item.kind === "contract") {
        await addContract.mutateAsync({ file: item.file, is_signed: item.signed });
      } else if (item.kind === "reimbursement") {
        await addReimbursement.mutateAsync({
          description: item.description,
          amount: item.amount,
          file: item.file ?? undefined,
        });
      } else {
        await addImageObservation.mutateAsync({ file: item.file, label: item.label || undefined });
      }
      setAttachmentStatus((s) => ({ ...s, [item.id]: "success" }));
    } catch (erro) {
      // Feature 318: comprovante de valor igual a um PIX que já entrou — a decisão ("é o mesmo?")
      // é da página do evento; tentar de novo aqui só repetiria o 409.
      const duplicata = erro instanceof ApiRequestError && erro.details?.codigo === "possivel_duplicata";
      setAttachmentStatus((s) => ({ ...s, [item.id]: duplicata ? "duplicata_pix" : "error" }));
    }
  };

  const retryAttachment = (id: string) => {
    const item = attachments.find((a) => a.id === id);
    if (item) uploadOne(item);
  };

  const allResolved = attachments.length > 0 && attachments.every((a) => attachmentStatus[a.id] === "success");

  useEffect(() => {
    // Com avisos pendentes a navegação espera o clique em "Ver evento" no banner — o usuário
    // precisa ver o que a troca de tipo removeu antes de sair da tela (decisão 7).
    if (uploadingAttachments && attachments.length > 0 && allResolved && avisos.length === 0) {
      navigate(`/events/${eventId}`);
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [allResolved, uploadingAttachments, avisos.length]);

  // Ver EventCreatePage.tsx para o porquê deste efeito depender só de `submitCount` — evita a
  // closure desatualizada de `errors` que um `setTimeout` chamado de dentro do handler de erro
  // do `handleSubmit` teria.
  useEffect(() => {
    if (formState.submitCount === 0) return;
    for (const field of FIELD_ORDER) {
      if (errors[field]) {
        setFocus(field);
        document.getElementById(field as string)?.scrollIntoView({ behavior: "smooth", block: "center" });
        break;
      }
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [formState.submitCount]);

  const onSubmit = handleSubmit(
    (values) => {
      setServerError(null);
      // Feature 299: com "Valor a definir" a venda vai vazia; a cortesia vence a marca. No outro
      // evento de um grupo o servidor ignora a venda de qualquer jeito.
      const aDefinir = !values.is_cortesia_permuta && values.valor_a_definir;
      const payload: EventUpdateInput = {
        title: values.title,
        event_type: values.event_type,
        date: values.date,
        start: values.start,
        end: values.end,
        location: values.location,
        description: values.description,
        // "SHOW sempre pede ensaio" é regra do servidor (feature 239) — o cliente manda só o
        // que o usuário marcou, senão o `|| SHOW` daqui religava o flag do evento que acabou
        // de deixar de ser SHOW.
        needs_rehearsal: values.needs_rehearsal,
        sale_value: values.is_cortesia_permuta ? 0 : aDefinir ? null : values.sale_value,
        // O MoneyInput não tem "vazio": o bruto gravado vazio aparece como 0. Se ninguém mexeu,
        // volta vazio — senão trocar só o título gravaria 0 por cima do NULL.
        sale_value_gross: values.is_cortesia_permuta
          ? 0
          : aDefinir || (values.valor_original_bruto === null && values.sale_value_gross === 0)
            ? null
            : values.sale_value_gross,
        valor_a_definir: aDefinir,
        transport_value: values.transport_value,
        acrescimo_value: values.acrescimo_value,
        with_invoice: values.with_invoice,
        nota: notaDoFormulario(values),
        is_cortesia_permuta: values.is_cortesia_permuta,
        seller_id: values.seller_id ? Number(values.seller_id) : null,
        sale_date: values.sale_date || null,
        payment_method: values.payment_method || null,
        payment_installments: values.payment_installments
          ? Number(values.payment_installments)
          : null,
        payment_due_date: values.payment_due_date || null,
        coordinator_talent_id: coordinatorTalentId,
        form_response_id: formResponse?.id ?? null,
        characters: characters
          .filter((c) => c.name.trim().length > 0)
          .map(({ cache_value, valor_fechado: _soDaTela, ...resto }) =>
            // Hotfix 356: cachê intocado (ou escondido) não vai — o servidor mantém o gravado.
            cacheOculto || (resto.role_id != null && cache_value === cacheCarregado[resto.role_id])
              ? resto
              : { ...resto, cache_value },
          ),
        clients: clients.map(({ client_id, relation }) => ({ client_id, relation })),
      };

      updateEvent.mutate(payload, {
        onSuccess: (updated) => {
          setAvisos(updated.warnings ?? []);
          const pending: PendingAttachment[] = [
            ...paymentProofs.map((proof, i) => ({ id: `payment-${i}`, kind: "payment" as const, proof })),
            ...(contractFile
              ? [{ id: "contract", kind: "contract" as const, file: contractFile, signed: contractSigned }]
              : []),
            ...(hasReembolso && reembolsoDescription.trim() && reembolsoAmount > 0
              ? [
                  {
                    id: "reimbursement",
                    kind: "reimbursement" as const,
                    description: reembolsoDescription.trim(),
                    amount: reembolsoAmount,
                    file: reembolsoInvoiceFile,
                  },
                ]
              : []),
            ...observations
              .filter((o) => o.obs_type === "image" && o.file)
              .map((o, i) => ({
                id: `observation-${i}`,
                kind: "observation-image" as const,
                content: o.content,
                label: o.label,
                file: o.file as File,
              })),
          ];

          if (pending.length === 0) {
            // Com avisos, fica na tela para o usuário ver o banner — "Ver evento" navega.
            if ((updated.warnings?.length ?? 0) === 0) {
              navigate(`/events/${eventId}`);
            }
            return;
          }
          setAttachments(pending);
          setAttachmentStatus(Object.fromEntries(pending.map((p) => [p.id, "pending" as const])));
          setUploadingAttachments(true);
          pending.forEach((item) => uploadOne(item));
        },
        onError: (error) => {
          if (error instanceof ApiRequestError && error.fields) {
            const messages: string[] = [];
            for (const [field, message] of Object.entries(error.fields)) {
              messages.push(message);
              const rhfField = SERVER_FIELD_MAP[field];
              if (rhfField) setError(rhfField, { message });
            }
            setServerError(messages.join(" "));
            // O 400 do servidor também leva o foco até o campo (feature 299, Princípio V).
            const primeiro = primeiroCampoDoErro(error.fields);
            if (primeiro) {
              setFocus(primeiro);
              document.getElementById(primeiro)?.scrollIntoView({ behavior: "smooth", block: "center" });
            }
            return;
          }
          setServerError(error.message);
        },
      });
    },
    () => {
      setServerError("Existem campos obrigatórios não preenchidos. Verifique os destaques em vermelho.");
    },
  );

  if (eventQuery.isLoading || options.isLoading) {
    return (
      <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
        <Skeleton className="h-10 w-2/3" />
        <Skeleton className="h-64 w-full" />
      </div>
    );
  }

  if (eventQuery.isError || !eventQuery.data || options.isError || !options.data) {
    return (
      <div className="mx-auto max-w-3xl p-4 sm:p-6">
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Não foi possível carregar o evento para edição.
        </div>
      </div>
    );
  }

  if (!eventQuery.data.flags.can_edit_core) {
    return (
      <div className="mx-auto max-w-3xl p-4 sm:p-6">
        <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
          Você não tem permissão para editar este evento.
        </div>
      </div>
    );
  }

  const opts = options.data;
  const data = eventQuery.data;

  if (uploadingAttachments && attachments.length > 0) {
    return (
      <div className="mx-auto max-w-3xl space-y-4 p-4 sm:p-6">
        <PageHeader title="Salvando anexos" className="mb-0" />
        {avisos.length > 0 && (
          <AvisosCard avisos={avisos} onVerEvento={() => navigate(`/events/${eventId}`)} />
        )}
        <PendingAttachmentsPanel
          items={attachments.map((a) => ({
            id: a.id,
            label:
              a.kind === "payment"
                ? `Comprovante: ${a.proof.file.name}`
                : a.kind === "contract"
                  ? `Contrato: ${a.file.name}`
                  : a.kind === "reimbursement"
                    ? "Reembolso"
                    : `Foto: ${a.file.name}`,
            status: attachmentStatus[a.id] ?? "pending",
          }))}
          onRetry={retryAttachment}
        />
        {attachments.some((a) => attachmentStatus[a.id] === "error") && (
          <Button onClick={() => navigate(`/events/${eventId}`)} variant="outline">
            Ver o evento mesmo assim
          </Button>
        )}
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-3xl p-4 sm:p-6">
      <div className="mb-4 flex items-center justify-between">
        <Button asChild variant="ghost" size="sm">
          <Link to={`/events/${eventId}`}>‹ Evento</Link>
        </Button>
        <Button asChild variant="ghost" size="sm">
          <Link to={`/events/${eventId}`}>Cancelar</Link>
        </Button>
      </div>

      <motion.div
        initial={reduceMotion ? false : { opacity: 0, y: 8 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.22, ease: "easeOut" }}
      >
        <PageHeader title={`Editar — ${data.event.title}`} className="mb-0" />

        {avisos.length > 0 && (
          <div className="mt-4">
            <AvisosCard avisos={avisos} onVerEvento={() => navigate(`/events/${eventId}`)} />
          </div>
        )}

        {serverError && (
          <div className="mt-4 rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
            {serverError}
          </div>
        )}

        <FormProvider {...methods}>
          <form onSubmit={onSubmit} noValidate className="mt-4 space-y-4">
            <ClienteBlock
              clients={clients}
              onClientsChange={setClients}
              relationOptions={opts.client_relation_tipos}
              formResponse={formResponse}
              onFormResponseChange={setFormResponse}
            />

            <DadosEventoBlock
              hasReembolso={hasReembolso}
              onHasReembolsoChange={setHasReembolso}
              reembolsoDescription={reembolsoDescription}
              onReembolsoDescriptionChange={setReembolsoDescription}
              reembolsoAmount={reembolsoAmount}
              onReembolsoAmountChange={setReembolsoAmount}
              reembolsoInvoiceFile={reembolsoInvoiceFile}
              onReembolsoInvoiceFileChange={setReembolsoInvoiceFile}
              existingReembolsoNote={
                (data.reembolsos?.items.length ?? 0) > 0 && (
                  <p className="mb-2 text-xs text-muted">
                    {data.reembolsos!.items.length} reembolso(s) já registrado(s) —{" "}
                    <Link to={`/events/${eventId}`} className="text-blue underline">
                      gerenciar na página do evento
                    </Link>
                    .
                  </p>
                )
              }
            />

            <ElencoBlock
              characters={characters}
              onCharactersChange={setCharacters}
              coordinatorTalentId={coordinatorTalentId}
              onCoordinatorTalentIdChange={setCoordinatorTalentId}
              talents={opts.assignable_talents}
              maquiagemTravada={!data.flags.is_superadmin}
              cacheOculto={cacheOculto}
            />

            <ValoresBlock
              sellers={opts.sellers}
              docDoCliente={docDoContratante}
              notaDoFormulario={data.venda?.nota?.do_formulario ?? null}
              satelite={Boolean(data.event.is_satellite)}
              principal={data.event.group?.leader ?? null}
              vendedorTravado={
                data.venda?.seller_id && !data.venda.pode_trocar_vendedor
                  ? (data.venda.seller ?? "Vendedor definido")
                  : null
              }
            />

            {/* Feature 305 (B9): o orçamento tem BV e a venda foi digitada sem ele. */}
            <AlertaBvDoOrcamento
              pendente={data.venda?.bv_do_orcamento_pendente}
              lancarHref={`/events/${data.event.id}?aba=comercial&lancar=bv`}
            />

            <PagamentoBlock
              proofs={paymentProofs}
              onProofsChange={setPaymentProofs}
              satelite={Boolean(data.event.is_satellite)}
              existingNote={
                (data.pagamentos?.items.length ?? 0) > 0 && (
                  <p className="mb-2 text-xs text-muted">
                    {data.pagamentos!.items.length} comprovante(s) já anexado(s) —{" "}
                    <Link to={`/events/${eventId}`} className="text-blue underline">
                      gerenciar na página do evento
                    </Link>
                    .
                  </p>
                )
              }
            />

            <ContratoBlock
              contractFile={contractFile}
              onContractFileChange={setContractFile}
              contractSigned={contractSigned}
              onContractSignedChange={setContractSigned}
              existingNote={
                (data.contratos?.length ?? 0) > 0 && (
                  <p className="mb-2 text-xs text-muted">
                    {data.contratos!.length} contrato(s) já anexado(s) —{" "}
                    <Link to={`/events/${eventId}`} className="text-blue underline">
                      gerenciar na página do evento
                    </Link>
                    .
                  </p>
                )
              }
            />

            <ObservacoesBlock
              observations={observations}
              onObservationsChange={setObservations}
              existingNote={
                (data.observations?.length ?? 0) > 0 && (
                  <p className="mb-2 text-xs text-muted">
                    {data.observations!.length} observação(ões) já registrada(s) —{" "}
                    <Link to={`/events/${eventId}`} className="text-blue underline">
                      ver na página do evento
                    </Link>
                    .
                  </p>
                )
              }
            />

            {serverError && (
              <div className="rounded-md bg-red-soft px-4 py-3 text-sm text-red" role="alert">
                {serverError}
              </div>
            )}

            <div className="flex justify-end gap-2">
              <Button asChild variant="outline">
                <Link to={`/events/${eventId}`}>Cancelar</Link>
              </Button>
              <Button type="submit" loading={isSubmitting || updateEvent.isPending}>
                {updateEvent.isPending ? "Salvando…" : "Salvar alterações"}
              </Button>
            </div>
          </form>
        </FormProvider>
      </motion.div>
    </div>
  );
}
