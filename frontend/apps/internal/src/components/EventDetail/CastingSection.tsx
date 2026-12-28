import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import { AvatarThumb, Badge, Button } from "@manto/ui";
import { assetUrl } from "@manto/api-client";
import { formatBRL, MoneyInput } from "@manto/money";
import { PRESENCA_CHARACTER } from "../../lib/agenda";
import type { EventoDetalhe, PaymentStatus, RoleItem } from "../../lib/agenda";
import {
  avisoDeCancelamentoNoWhatsApp,
  useAddRole,
  useAssignRole,
  useDeleteRole,
  useDismissRole,
  useRestoreRole,
  useSendInvite,
  useToggleTransporte,
} from "../../lib/casting";
import { buildConviteMsg, useSetPaymentStatus } from "../../lib/eventDetail";
import { gravarRascunho, lerRascunho } from "../../lib/rascunhoDoCasting";
import {
  brl,
  Empty,
  formatDay,
  formatTime,
  INPUT_CLASS,
  makeupLocationLabel,
  Panel,
} from "./parts";
import { MesmoPersonagem } from "./MesmoPersonagem";
import { TalentPicker } from "./TalentPicker";

const PAYMENT_LABELS: Record<PaymentStatus, string> = {
  nao_pago: "A pagar",
  pago: "Pago",
  no_banco: "No banco",
  fora_do_banco: "Fora do banco",
};

const INVITE_LABELS: Record<string, { text: string; tone: "green" | "gold" | "red" }> = {
  accepted: { text: "✓ Presença confirmada", tone: "green" },
  pending: { text: "⏳ Aguardando", tone: "gold" },
  rejected: { text: "✕ Recusado", tone: "red" },
};

/**
 * É a vaga "Técnico de Som (Presença)" (feature 239)? O servidor manda `is_presence`; a
 * comparação pelo nome fica como retaguarda para payload antigo em cache.
 */
function ehPresenca(role: RoleItem): boolean {
  return role.is_presence ?? role.character_name === PRESENCA_CHARACTER;
}

/**
 * É a vaga de Maquiador (equipe de apoio)? Mesmo critério do resumo `maquiagem` que o servidor
 * calcula (feature 239, decisão 17) — nome contendo "maquiad", case-insensitive.
 */
function ehVagaDeMaquiador(role: RoleItem): boolean {
  return role.role_type === "extra" && /maquiad/i.test(role.character_name);
}

/**
 * De onde veio a vaga ou o talento (feature 322) — complemento do nome, não rótulo: minúsculas,
 * menor e na cor de texto secundário, sem parênteses nem selo (o dono: "uma letra só um pouco
 * mais clara, para que não fique tão poluído"). Texto corrido, então o leitor de tela o lê
 * junto com o nome.
 */
function MarcaDeOrigem({ children }: { children: string }) {
  return (
    <span className="text-xs font-normal normal-case tracking-normal text-muted">{children}</span>
  );
}

/** Badge de atenção quando o talento tem outro compromisso na mesma data. */
function AvailabilityBadge({ role }: { role: RoleItem }) {
  const availability = role.availability;
  if (!availability || availability.status === "free") return null;
  const isConflict = availability.status === "conflict";
  return (
    <Badge tone={isConflict ? "red" : "gold"} className="max-w-full truncate">
      <span title={availability.info}>{isConflict ? "● Conflito" : "● Mesmo dia"}</span>
    </Badge>
  );
}

/** Seletor do status de pagamento do cachê — some para quem não pode editar o evento. */
function PaymentStatusSelect({
  role,
  eventId,
  canEdit,
}: {
  role: RoleItem;
  eventId: number;
  canEdit: boolean;
}) {
  const setStatus = useSetPaymentStatus(eventId);
  if (!role.talent) return null;
  // Feature 401: a vaga de um valor fechado é paga com as outras da pessoa, pela Planilha.
  if (!canEdit || role.valor_fechado) {
    return (
      <Badge tone={role.payment_status === "pago" ? "green" : "neutral"}>
        {PAYMENT_LABELS[role.payment_status]}
      </Badge>
    );
  }
  return (
    <span className="inline-flex max-w-full flex-col items-start gap-1">
      <label className="inline-flex items-center gap-1.5">
        <span className="sr-only">Situação de pagamento de {role.character_name}</span>
        <select
          className={`h-8 rounded-md border px-1.5 text-xs ${
            role.payment_status === "pago"
              ? "border-green bg-green-soft text-green"
              : "border-line bg-panel text-ink"
          }`}
          value={role.payment_status}
          disabled={setStatus.isPending}
          onChange={(e) =>
            setStatus.mutate({ roleId: role.role_id, payment_status: e.target.value as PaymentStatus })
          }
        >
          {(Object.keys(PAYMENT_LABELS) as PaymentStatus[]).map((status) => (
            <option key={status} value={status}>
              {PAYMENT_LABELS[status]}
            </option>
          ))}
        </select>
        {setStatus.isPending && <span className="text-xs text-muted">Salvando…</span>}
      </label>
      {/* Feature 399: o cachê com desconto de material só se marca pela Planilha de Pagamentos (o
          servidor recusa com 409 e diz por quê). Antes a recusa não aparecia: o seletor voltava
          ao valor anterior sem explicação. */}
      {setStatus.isError && (
        <span className="max-w-[18rem] whitespace-normal text-xs text-red" role="alert">
          {setStatus.error?.message || "Não foi possível salvar a situação. Tente novamente."}
        </span>
      )}
    </span>
  );
}

/** Botão que copia a mensagem de convite do talento, com retorno visível no próprio botão. */
function CopyInviteButton({ role, data }: { role: RoleItem; data: EventoDetalhe }) {
  const [copied, setCopied] = useState(false);
  if (!role.talent) return null;

  const copy = async () => {
    const event = data.event;
    const texto = buildConviteMsg(
      role,
      {
        title: event.title,
        dateLabel: formatDay(event.start_at),
        timeLabel: [formatTime(event.start_at), formatTime(event.end_at)]
          .filter(Boolean)
          .join(" - "),
        location: event.location,
        makeupTime: event.makeup_time,
        // Traduzido AQUI, não no texto: o banco guarda o código, e a mensagem saía com
        // "📍 Local: manto" para o artista (feature 302).
        makeupLocation: event.makeup_location ? makeupLocationLabel(event.makeup_location) : null,
      },
      // 401: a parte da divisão é conta interna; a pessoa conhece o valor fechado.
      role.valor_fechado
        ? `valor fechado (${role.valor_fechado.nome})`
        : role.cache_value
          ? `R$ ${formatBRL(role.cache_value)}`
          : "",
    );
    try {
      await navigator.clipboard.writeText(texto);
      setCopied(true);
      setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard bloqueado (contexto não seguro) — nada a fazer além de não travar a tela.
    }
  };

  return (
    <Button variant="ghost" size="sm" onClick={copy}>
      {copied ? "✓ Copiado" : "📋 Copiar convite"}
    </Button>
  );
}

interface RoleCardProps {
  role: RoleItem;
  data: EventoDetalhe;
  canEdit: boolean;
  /** Feature 312 (Q10): no cancelado, Casting e Superadmin só tiram o artista da escala. */
  podeTirar?: boolean;
  /** Feature 339: avisos da remoção da vaga (falha do Google no título) sobem para a seção. */
  onAvisos?: (avisos: string[]) => void;
  /** Hotfix 356: o card conta à seção se tem alteração não salva (aviso e trava de saída). */
  onSujo?: (roleId: number, sujo: boolean) => void;
}

/** "autorizado por Fulano em 09/11" — a autorização da 339 na linha do teto do Superadmin. */
function textoDaAutorizacao(role: RoleItem): string {
  if (role.teto_autorizado == null) return "";
  if (!role.teto_autorizado_por) return " · autorizado antes da 339";
  const [, mes, dia] = (role.teto_autorizado_em ?? "").slice(0, 10).split("-");
  return ` · autorizado por ${role.teto_autorizado_por}${dia && mes ? ` em ${dia}/${mes}` : ""}`;
}

/**
 * Card de um cargo escalado — nome do personagem, talento, cachê e as ações inline
 * (convite, WhatsApp, status de pagamento, remover). Cada mutação coloca só o seu botão em
 * "Salvando…", nunca a tela inteira (Princípio V).
 *
 * No mobile o card vira uma pilha de linhas inteiras (`sm:` reabre em linha); a busca de
 * talento ocupa a largura toda e o cachê fica ao lado do botão Salvar — nada de campo de
 * 40px espremido entre botões.
 */
function RoleCard({ role, data, canEdit, podeTirar = false, onAvisos, onSujo }: RoleCardProps) {
  const eventId = data.event.id;
  // Feature 368: "Este pagamento já estava no banco…" fica no próprio card, ao lado do Salvar que
  // o provocou — o banner da seção pode estar fora da tela numa lista longa.
  const [avisosDoPagamento, setAvisosDoPagamento] = useState<string[]>([]);
  const assign = useAssignRole(eventId, setAvisosDoPagamento);
  const remove = useDeleteRole(eventId, onAvisos);
  const invite = useSendInvite(eventId);
  const dismiss = useDismissRole(eventId);
  const restore = useRestoreRole(eventId);
  const transporte = useToggleTransporte(eventId);
  const baseTalentId = role.talent?.id ?? null;
  const baseCache = role.cache_value ?? 0;
  // Hotfix 356: o que foi digitado e não salvo volta quando o card remonta (troca de aba, outra
  // tela, app reaberto) — antes sumia sem aviso (ver `lib/rascunhoDoCasting.ts`).
  const [inicial] = useState(() =>
    canEdit ? lerRascunho(role.role_id, { talentId: baseTalentId, cache: baseCache }) : null,
  );
  const [talentId, setTalentId] = useState<number | null>(inicial?.talentId ?? baseTalentId);
  const [cache, setCache] = useState<number>(inicial?.cache ?? baseCache);

  const inviteInfo = role.invite_status ? INVITE_LABELS[role.invite_status] : undefined;
  const alerta = role.availability && role.availability.status !== "free";
  // Feature 239 (decisão 17): a vaga de Maquiador sem talento usa o mesmo destaque visual de
  // alerta já existente — sinaliza no card que falta fechar essa vaga.
  const maquiadorSemTalento = ehVagaDeMaquiador(role) && !role.talent;
  const cacheAlterado = cache !== baseCache;
  // Feature 401: com a mesma pessoa na vaga, o cachê é do pacote. Trocou a pessoa, volta a ser da vaga.
  const fechado = role.valor_fechado && talentId === baseTalentId ? role.valor_fechado : null;
  const sujo = talentId !== baseTalentId || cacheAlterado;

  // A vaga mudou no servidor (outro card, outra pessoa, o refetch ao voltar para a aba): o campo
  // que a pessoa NÃO tinha alterado acompanha o valor novo. Sem isto o card ficava com o número
  // velho, marcado como "não salvo", e um "Salvar" desfazia o que outra pessoa acabou de gravar.
  const baseAnterior = useRef({ talentId: baseTalentId, cache: baseCache });
  useEffect(() => {
    const antes = baseAnterior.current;
    baseAnterior.current = { talentId: baseTalentId, cache: baseCache };
    setTalentId((atual) => (atual === antes.talentId ? baseTalentId : atual));
    setCache((atual) => (atual === antes.cache ? baseCache : atual));
  }, [baseTalentId, baseCache]);

  useEffect(() => {
    if (!canEdit) return;
    gravarRascunho(role.role_id, sujo ? { talentId, cache } : null, {
      talentId: baseTalentId,
      cache: baseCache,
    });
  }, [canEdit, role.role_id, sujo, talentId, cache, baseTalentId, baseCache]);

  useEffect(() => {
    const ativo = canEdit && sujo;
    onSujo?.(role.role_id, ativo);
    return () => {
      if (ativo) onSujo?.(role.role_id, false);
    };
  }, [onSujo, role.role_id, canEdit, sujo]);

  const descartar = () => {
    setTalentId(baseTalentId);
    setCache(baseCache);
  };

  /**
   * Teto de cachê do orçamento (`cache_cap`, gravado na criação quando o evento nasce da
   * calculadora). O **valor** do teto é invisível para quem escala — o casting não negocia
   * contra um número exposto na tela; o que ele precisa saber é só que passou dele. Para o
   * superadmin (feature 239, decisão 18) o número aparece junto com a conta que o produziu
   * (`cache_cap_note`): quem autoriza acima do teto precisa saber de onde o teto saiu. O
   * servidor faz o mesmo corte — `cache_cap`/`cache_cap_note` nem chegam a quem não é SA.
   *
   * Sem este aviso, `assign_casting_role` rebaixava o valor para o teto em silêncio: quem
   * digitava acima via "✓ Salvo" e o número voltava sozinho, sem explicação (a tela Jinja
   * antiga avisava; a migração para o React perdeu isso).
   */
  // Feature 238: o teto efetivo considera o valor JÁ salvo no papel — se um superadmin o
  // subiu acima do cap, o casting pode usar até ele (o servidor aplica a mesma regra).
  // Feature 239: o servidor manda o teto pronto em `cache_cap_efetivo` (já com a parcela do
  // veículo de quem leva o carro). O cálculo local fica só como retaguarda para payload antigo.
  const tetoEfetivo =
    role.cache_cap_efetivo ??
    (role.cache_cap != null ? Math.max(role.cache_cap, role.cache_value ?? 0) : null);
  const acimaDoTeto = tetoEfetivo != null && cache > tetoEfetivo;
  const podeUltrapassar = Boolean(data.flags.is_superadmin);
  // O carrinho só existe fora de SP: dentro da cidade não há veículo a ratear (decisão 4).
  // "Desconhecido" (`null`) conta como fora (hotfix 239b): 55 dos 104 eventos futuros estavam
  // sem classificação e o botão sumia — quem escala é quem sabe se há carro; marcar em evento
  // desconhecido classifica o evento como fora de SP no servidor.
  const foraDeSP = data.event.travel?.is_outside_sp !== false;
  const fazTransporte = Boolean(role.does_transport);
  // A conta do teto (só superadmin). Papel criado à mão não tem nota: o teto existe, mas
  // ninguém o calculou de um orçamento — dizer isso é mais útil do que não dizer nada.
  const explicacaoTeto = role.cache_cap_note || "definido manualmente, sem orçamento vinculado";
  const parcelaCarrinho = fazTransporte
    ? role.transporte_valor
      ? ` + transporte ${brl(role.transporte_valor)} (carrinho)`
      : " — sem base de cálculo para o transporte"
    : "";
  // Regra da 238: um cachê que o superadmin já autorizou acima do orçamento vira o novo teto.
  // Sem esta ressalva o número exibido não bateria com a conta ao lado dele.
  // Feature 239: o carrinho (decisão 1) sobe o teto efetivo pela parcela do veículo — isso é a
  // soma normal, não uma autorização excepcional. O aviso só faz sentido quando o cachê salvo
  // ultrapassa o teto JÁ SOMADO ao carrinho (cache_cap + parcela), não o cap bruto do orçamento.
  const capComCarrinho = (role.cache_cap ?? 0) + (fazTransporte ? role.transporte_valor || 0 : 0);
  // Feature 339: a autorização é da vaga (`teto_autorizado`) e diz quem e quando; a frase antiga
  // da 238 fica só para o cachê acima do teto sem autorização registrada (carrinho, payload velho).
  const autorizacao = textoDaAutorizacao(role);
  // Feature 401: a parte do valor fechado não passa pelo teto da vaga nem o eleva. Mostra o do orçamento.
  const tetoExibido = role.valor_fechado
    ? role.cache_cap != null
      ? capComCarrinho
      : null
    : tetoEfetivo;
  const tetoElevado =
    !role.valor_fechado && !autorizacao && role.cache_cap != null && (role.cache_value ?? 0) > capComCarrinho
      ? " (teto elevado pelo cachê já autorizado)"
      : "";

  return (
    <li
      className={`rounded-md border p-3 ${
        alerta || maquiadorSemTalento || (canEdit && sujo)
          ? "border-gold bg-gold-soft/20"
          : "border-line bg-surface-2/40"
      }`}
    >
      <div className="flex items-start gap-2.5">
        {/* `AvatarThumb` é decorativo (aria-hidden, alt=""), então um link só em volta dele
            seria anunciado como "link" vazio — daí o aria-label. `flex-none` precisa vir no
            link, senão o flexbox comprime o avatar. */}
        {role.talent ? (
          <Link
            to={`/talents/${role.talent.id}`}
            aria-label={`Abrir ficha de ${role.talent.name}`}
            className="flex-none"
          >
            <AvatarThumb
              src={role.talent.photo_url ? assetUrl(role.talent.photo_url, { largura: 128 }) : null}
              name={role.talent.name}
              shape="circle"
              size="lg"
              fallbackIcon="🎭"
            />
          </Link>
        ) : (
          <AvatarThumb src={null} name={undefined} shape="circle" size="lg" fallbackIcon="🎭" />
        )}
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
            <span className="text-sm font-bold uppercase tracking-wide text-ink">
              {role.character_name}
            </span>
            {role.criada_pelo_sistema && <MarcaDeOrigem>adicionado pelo sistema</MarcaDeOrigem>}
            {role.needs_makeup && (
              <span title="Precisa de maquiagem" aria-label="Precisa de maquiagem">
                💄
              </span>
            )}
            {role.dismissed && <Badge>dispensado</Badge>}
            <AvailabilityBadge role={role} />
            {fazTransporte && (
              <Badge tone="gold">
                <span
                  title={
                    role.transporte_valor
                      ? `Leva um veículo — o teto do cachê sobe ${brl(role.transporte_valor)}`
                      : "Leva um veículo neste evento"
                  }
                >
                  🚗 Transporte
                </span>
              </Badge>
            )}
            {inviteInfo && (
              <Badge tone={inviteInfo.tone} className="sm:ml-auto">
                {inviteInfo.text}
              </Badge>
            )}
          </div>
          {/* Feature 322: o que foi vendido — quem procurar antes de olhar o nome de alguém. */}
          {role.perfil && <div className="text-xs font-medium text-ink">{role.perfil}</div>}
          {/* Feature 339: o título deixou de pedir esta vaga e todas estão ocupadas. */}
          {role.sobrando && (
            <div className="text-xs font-semibold text-gold-ink" role="note">
              {role.sobrando.pedido === 0
                ? "Saiu do título — remova o artista da escala."
                : `O título pede ${role.sobrando.pedido} — remova alguém da escala.`}
            </div>
          )}
          {/* Feature 390: ou diga que o nome novo do título é esta mesma vaga. */}
          {canEdit && role.sobrando?.nomes_novos?.length ? (
            <div className="text-xs">
              <MesmoPersonagem
                eventId={eventId}
                roleId={role.role_id}
                artista={role.talent?.name}
                nomes={role.sobrando.nomes_novos}
              />
            </div>
          ) : null}
          <div className="text-sm text-muted">
            {role.talent ? (
              <>
                <Link to={`/talents/${role.talent.id}`} className="hover:underline">
                  {role.talent.name}
                </Link>
                {role.escalado_pelo_comercial && (
                  <>
                    {" "}
                    <MarcaDeOrigem>inserido pelo comercial</MarcaDeOrigem>
                  </>
                )}
              </>
            ) : (
              "— sem talento —"
            )}
          </div>
          <div className="text-xs text-muted">
            {role.assigned_at && <span>Atribuído em {formatDay(role.assigned_at)}</span>}
            {role.cache_value != null && (
              <span className="ml-2 tabular-nums">
                {role.valor_fechado ? "Parte desta vaga" : "Cachê"}: {brl(role.cache_value)}
              </span>
            )}
          </div>
          {role.valor_fechado && (
            <div className="text-xs text-muted">
              Valor fechado:{" "}
              {data.flags.show_casting ? (
                <Link
                  to={`/financeiro/valores-fechados/${role.valor_fechado.pacote_id}`}
                  className="text-blue hover:underline"
                >
                  {role.valor_fechado.nome}
                </Link>
              ) : (
                role.valor_fechado.nome
              )}
            </div>
          )}
          {data.flags.is_superadmin && tetoExibido != null && (
            <div className="text-xs text-muted/80">
              <span className="tabular-nums">Teto: {brl(tetoExibido)}</span>
              <span> — {explicacaoTeto}</span>
              {parcelaCarrinho}
              {autorizacao}
              {tetoElevado}
            </div>
          )}
        </div>
      </div>

      {canEdit && (
        <div className="mt-2 space-y-2 sm:flex sm:items-center sm:gap-2 sm:space-y-0">
          <TalentPicker
            className="sm:min-w-48 sm:flex-1"
            eventId={eventId}
            value={talentId}
            onChange={(novo) => {
              setTalentId(novo);
              if (role.valor_fechado) setCache(novo === baseTalentId ? baseCache : 0);
            }}
            ariaLabel={`Talento de ${role.character_name}`}
          />
          <div className="flex items-center gap-2">
            <MoneyInput
              disabled={Boolean(fechado)}
              // Vermelho só enquanto o valor está pendente de decisão: um cachê acima do teto
              // que já foi gravado (autorizado pelo admin) é um estado legítimo, não um erro
              // — quem abre o card depois não pode ver o campo em alerta permanente.
              className={`h-11 w-28 rounded-md border bg-panel px-2 text-sm text-ink disabled:cursor-not-allowed disabled:opacity-50 ${
                acimaDoTeto && cacheAlterado ? "border-red" : "border-line"
              }`}
              value={cache}
              onValueChange={setCache}
              aria-label={`Cachê de ${role.character_name}`}
              aria-invalid={(acimaDoTeto && cacheAlterado) || undefined}
            />
            <Button
              className="h-11 flex-1 sm:h-9 sm:flex-none"
              size="sm"
              variant={sujo ? "default" : "outline"}
              loading={assign.isPending}
              onClick={() =>
                assign.mutate(
                  { roleId: role.role_id, talent_id: talentId, cache_value: cache },
                  {
                    // O servidor rebaixa o cachê ao teto quando quem salva não é superadmin.
                    // Sem reespelhar o valor devolvido, o campo continuaria exibindo o número
                    // recusado — a tela diria uma coisa e o banco teria outra.
                    onSuccess: (atualizado) => {
                      const salvo = (atualizado.elenco ?? []).find(
                        (r) => r.role_id === role.role_id,
                      );
                      if (salvo) setCache(salvo.cache_value ?? 0);
                    },
                  },
                )
              }
            >
              {assign.isSuccess && !sujo ? "✓ Salvo" : "Salvar"}
            </Button>
          </div>
        </div>
      )}

      {avisosDoPagamento.length > 0 && !sujo && (
        <div
          className="mt-1.5 flex items-start gap-3 rounded-md border border-gold/40 bg-gold-soft px-3 py-2 text-sm text-ink"
          role="status"
        >
          <div className="flex-1 space-y-1">
            {avisosDoPagamento.map((aviso, i) => (
              <p key={i}>{aviso}</p>
            ))}
          </div>
          <button
            type="button"
            className="text-xs text-muted hover:text-ink"
            onClick={() => setAvisosDoPagamento([])}
          >
            Fechar
          </button>
        </div>
      )}

      {canEdit && sujo && !assign.isPending && (
        <p className="mt-1.5 flex flex-wrap items-center gap-x-3 text-sm font-medium text-gold-ink" role="status">
          Alteração não salva.
          <button
            type="button"
            className="text-xs font-normal text-muted underline hover:text-ink"
            onClick={descartar}
          >
            Descartar
          </button>
        </p>
      )}

      {canEdit && acimaDoTeto && !fechado && (
        <p
          role="status"
          className={`mt-1.5 text-sm ${cacheAlterado ? "text-red" : "text-muted"}`}
        >
          {!cacheAlterado
            ? "Cachê autorizado acima do limite deste evento."
            : podeUltrapassar
              ? "Acima do limite deste evento. Como Superadmin você pode salvar assim mesmo — fica registrado no log."
              : "Acima do limite deste evento. Ao salvar, o valor volta para o limite."}
        </p>
      )}

      <div className="mt-2 flex flex-wrap items-center gap-2">
        <PaymentStatusSelect role={role} eventId={eventId} canEdit={canEdit} />
        {/* Fora de SP o botão aparece para marcar; se a marcação já existe ele continua
            aparecendo mesmo que o evento tenha voltado a ser dentro de SP — senão a marca
            ficaria presa no banco sem ninguém conseguir tirá-la da tela. */}
        {canEdit && (foraDeSP || fazTransporte) && (
          <Button
            variant={fazTransporte ? "outline" : "ghost"}
            size="sm"
            aria-pressed={fazTransporte}
            loading={transporte.isPending}
            title={
              role.transporte_valor
                ? `Parcela de um veículo: ${brl(role.transporte_valor)} acima do teto`
                : undefined
            }
            onClick={() =>
              transporte.mutate({ roleId: role.role_id, marcado: !fazTransporte })
            }
          >
            {fazTransporte ? "🚗 Leva o carro" : "🚗 Marcar transporte"}
          </Button>
        )}
        {canEdit && role.talent && (
          <>
            <Button
              variant="ghost"
              size="sm"
              loading={invite.isPending}
              onClick={() => invite.mutate(role.role_id)}
            >
              {role.invite_status === "pending" ? "Reenviar convite" : "Convidar"}
            </Button>
            <CopyInviteButton role={role} data={data} />
          </>
        )}
        {podeTirar && role.talent ? (
          // Feature 312 (FR-026): no cancelado, o mesmo aviso da Home — mensagem pronta, ou o recado
          // de que não há número para avisar.
          (() => {
            const zap = avisoDeCancelamentoNoWhatsApp({
              whatsapp: role.talent.whatsapp,
              nome: role.talent.name,
              evento: data.event.title,
              inicio: data.event.start_at,
              personagem: role.character_name,
            });
            return zap ? (
              <Button asChild variant="outline" size="sm">
                <a href={zap} target="_blank" rel="noopener noreferrer">
                  Avisar no WhatsApp
                </a>
              </Button>
            ) : (
              <span className="text-xs text-muted">sem WhatsApp no cadastro</span>
            );
          })()
        ) : (
          role.talent?.whatsapp && (
            <Button asChild variant="ghost" size="sm">
              <a
                href={`https://wa.me/${role.talent.whatsapp}`}
                target="_blank"
                rel="noopener noreferrer"
              >
                📱 WhatsApp
              </a>
            </Button>
          )
        )}
        {podeTirar && role.talent && (
          <Button
            variant="outline"
            size="sm"
            loading={assign.isPending}
            onClick={() => {
              if (
                window.confirm(
                  `Remover ${role.talent?.name ?? "o artista"} da escala de "${role.character_name}"? ` +
                    "Avise a pessoa pelo WhatsApp.",
                )
              ) {
                assign.mutate({ roleId: role.role_id, talent_id: null });
              }
            }}
          >
            Remover da escala
          </Button>
        )}
        {canEdit && data.flags.is_superadmin && !role.talent && (
          <Button
            variant="ghost"
            size="sm"
            loading={role.dismissed ? restore.isPending : dismiss.isPending}
            onClick={() =>
              role.dismissed ? restore.mutate(role.role_id) : dismiss.mutate(role.role_id)
            }
          >
            {role.dismissed ? "Restaurar" : "Dispensar"}
          </Button>
        )}
        {canEdit && (
          <Button
            variant="ghost"
            size="sm"
            className="ml-auto text-red"
            loading={remove.isPending}
            onClick={() => {
              const aviso =
                role.invite_status === "accepted"
                  ? " Atenção: a presença já foi confirmada."
                  : "";
              if (window.confirm(`Remover a vaga "${role.character_name}"?${aviso}`)) {
                remove.mutate(role.role_id);
              }
            }}
          >
            Remover vaga
          </Button>
        )}
      </div>

      {assign.isError && (
        <p className="mt-1 text-sm text-red">
          {assign.error?.message || "Não foi possível salvar. Tente novamente."}
        </p>
      )}
      {transporte.isError && (
        <p className="mt-1 text-sm text-red">
          {transporte.error?.message || "Não foi possível alterar o transporte."}
        </p>
      )}
      {remove.isError && <p className="mt-1 text-sm text-red">{remove.error?.message}</p>}
    </li>
  );
}

/**
 * Card SOMENTE LEITURA da vaga "Técnico de Som (Presença)" (feature 239, decisões 9/11).
 *
 * Ela continua visível na Equipe de apoio — quem abre o evento precisa ver quem vai ao show —
 * mas sem campo de cachê, sem convite, sem status de pagamento e sem remover: a vaga nunca tem
 * valor (quem recebe o PIX do som é a vaga "Técnico de Som") e a designação é tarefa do painel
 * de Ensaio. Antes desta feature ela era um card comum, e salvar um valor nele criava uma linha
 * na planilha de pagamentos.
 */
function PresencaCard({ role }: { role: RoleItem }) {
  return (
    <li className="rounded-md border border-line bg-surface-2/40 p-3">
      <div className="flex items-start gap-2.5">
        {role.talent ? (
          <Link
            to={`/talents/${role.talent.id}`}
            aria-label={`Abrir ficha de ${role.talent.name}`}
            className="flex-none"
          >
            <AvatarThumb
              src={role.talent.photo_url ? assetUrl(role.talent.photo_url) : null}
              name={role.talent.name}
              shape="circle"
              size="lg"
              fallbackIcon="🎧"
            />
          </Link>
        ) : (
          <AvatarThumb src={null} name={undefined} shape="circle" size="lg" fallbackIcon="🎧" />
        )}
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-x-2 gap-y-1">
            <span className="text-sm font-bold uppercase tracking-wide text-ink">
              {role.character_name}
            </span>
            {role.criada_pelo_sistema && <MarcaDeOrigem>adicionado pelo sistema</MarcaDeOrigem>}
            <Badge>somente leitura</Badge>
          </div>
          <div className="text-sm text-muted">
            {role.talent ? (
              <Link to={`/talents/${role.talent.id}`} className="hover:underline">
                {role.talent.name}
              </Link>
            ) : (
              "— ninguém designado —"
            )}
          </div>
          <div className="text-xs text-muted">
            {role.assigned_at && (
              <span className="mr-2">Designado em {formatDay(role.assigned_at)}</span>
            )}
            <span>Vaga sem cachê — designação no painel de Ensaio.</span>
          </div>
        </div>
      </div>
    </li>
  );
}

/** Formulário de adicionar cargo (personagem ou apoio, conforme `roleType`). */
function AddRoleForm({
  eventId,
  roleType,
  label,
  onAvisos,
}: {
  eventId: number;
  roleType: "character" | "extra";
  label: string;
  /** Feature 339: avisos da inclusão (falha do Google no título) sobem para a seção. */
  onAvisos?: (avisos: string[]) => void;
}) {
  const add = useAddRole(eventId, onAvisos);
  const [open, setOpen] = useState(false);
  const [name, setName] = useState("");
  const [talentId, setTalentId] = useState<number | null>(null);
  const [cache, setCache] = useState(0);

  if (!open) {
    return (
      <Button variant="outline" size="sm" className="mt-3" onClick={() => setOpen(true)}>
        + {label}
      </Button>
    );
  }

  const submit = () => {
    if (!name.trim()) return;
    add.mutate(
      {
        character_name: name.trim(),
        talent_id: talentId,
        cache_value: cache,
        role_type: roleType,
      },
      {
        onSuccess: () => {
          setName("");
          setTalentId(null);
          setCache(0);
          setOpen(false);
        },
      },
    );
  };

  return (
    <div className="mt-3 space-y-2 rounded-md border border-line bg-surface-2/60 p-3">
      <div className="flex flex-col gap-2 sm:flex-row sm:items-center">
        <input
          className={`${INPUT_CLASS} sm:min-w-40 sm:flex-1`}
          placeholder={roleType === "character" ? "Personagem" : "Função (ex.: Coordenador)"}
          value={name}
          onChange={(e) => setName(e.target.value)}
          aria-label="Nome do cargo"
        />
        <TalentPicker
          className="sm:min-w-48 sm:flex-1"
          eventId={eventId}
          value={talentId}
          onChange={setTalentId}
          ariaLabel="Talento do novo cargo"
        />
      </div>
      <div className="flex items-center gap-2">
        <MoneyInput
          className="h-11 w-28 rounded-md border border-line bg-panel px-2 text-sm text-ink"
          value={cache}
          onValueChange={setCache}
          aria-label="Cachê"
        />
        <Button
          className="h-11 flex-1 sm:h-9 sm:flex-none"
          size="sm"
          loading={add.isPending}
          disabled={!name.trim()}
          onClick={submit}
        >
          Adicionar
        </Button>
        <Button
          className="h-11 sm:h-9"
          variant="ghost"
          size="sm"
          onClick={() => setOpen(false)}
        >
          Cancelar
        </Button>
      </div>
      {add.isError && <p className="text-sm text-red">Não foi possível adicionar.</p>}
    </div>
  );
}

export interface CastingSectionProps {
  data: EventoDetalhe;
}

/**
 * Casting e equipe de apoio (feature 190). São duas listas com a mesma anatomia de card,
 * separadas por `role_type`: personagens do evento (`character`) e funções de suporte
 * (`extra` — coordenação, técnico de som, maquiagem).
 */
export function CastingSection({ data }: CastingSectionProps) {
  // Feature 312 (Q7 e Q10): no cancelado a escala é só consulta; Casting e Superadmin (a mesma
  // `show_casting`) ainda tiram cada artista e o avisam pelo WhatsApp, a pedido do sistema.
  const consulta = Boolean(data.flags.somente_consulta);
  const canEdit = Boolean(data.flags.show_casting) && !consulta;
  const podeTirar = Boolean(data.flags.show_casting) && consulta;
  const roles = data.elenco ?? [];
  const aAvisar = roles.filter(
    (r) => r.talent && !ehPresenca(r) && r.invite_status !== "rejected",
  ).length;
  const personagens = roles.filter((r) => r.role_type !== "extra");
  const apoio = roles.filter((r) => r.role_type === "extra");
  const comAlerta = roles.filter((r) => r.availability && r.availability.status !== "free");
  // Feature 239 (decisão 17): resumo de maquiador calculado pelo servidor — o mesmo critério do
  // `has_makeup_role` legado, agora exigindo talento atribuído para considerar "fechado".
  const maquiagem = data.maquiagem;
  // Feature 339: remover/acrescentar vaga ajusta o título no Google; se o Google recusar, a vaga já
  // foi gravada e o aviso fica aqui até a pessoa fechar (o card que pediu pode nem existir mais).
  const [avisosDoTitulo, setAvisosDoTitulo] = useState<string[]>([]);
  // Hotfix 356: vagas com alteração não salva. Cada card tem o próprio "Salvar"; com cinco cachês
  // digitados, salvar quatro e sair perdia o quinto sem ninguém perceber.
  const [sujos, setSujos] = useState<ReadonlySet<number>>(() => new Set());
  const marcarSujo = useCallback((roleId: number, sujo: boolean) => {
    setSujos((antes) => {
      if (antes.has(roleId) === sujo) return antes;
      const depois = new Set(antes);
      if (sujo) depois.add(roleId);
      else depois.delete(roleId);
      return depois;
    });
  }, []);
  // Fechar a aba ou recarregar com cachê digitado pede confirmação ao navegador. Dentro do app
  // (outra tela, outra aba do evento) o rascunho do card fica guardado e volta com o aviso.
  useEffect(() => {
    if (sujos.size === 0) return;
    const avisar = (e: BeforeUnloadEvent) => {
      e.preventDefault();
      e.returnValue = "";
    };
    window.addEventListener("beforeunload", avisar);
    return () => window.removeEventListener("beforeunload", avisar);
  }, [sujos.size]);

  const renderList = (items: RoleItem[]) =>
    items.length === 0 ? (
      <Empty>Nenhum cargo cadastrado.</Empty>
    ) : (
      <ul className="space-y-2">
        {items.map((role) =>
          // A vaga de presença fica visível, mas sem nenhuma ação de dinheiro (feature 239).
          ehPresenca(role) ? (
            <PresencaCard key={role.role_id} role={role} />
          ) : (
            <RoleCard
              key={role.role_id}
              role={role}
              data={data}
              canEdit={canEdit}
              podeTirar={podeTirar}
              onAvisos={setAvisosDoTitulo}
              onSujo={marcarSujo}
            />
          ),
        )}
      </ul>
    );

  return (
    <>
      <Panel
        title="Casting"
        actions={
          comAlerta.length > 0 || (maquiagem && maquiagem.precisa) ? (
            <div className="flex flex-wrap items-center gap-1.5">
              {comAlerta.length > 0 && (
                <Badge tone="gold" className="whitespace-nowrap">
                  {comAlerta.length} com conflito de agenda
                </Badge>
              )}
              {maquiagem?.precisa && (
                <Badge
                  tone={maquiagem.fechado ? "green" : "gold"}
                  className="whitespace-nowrap"
                >
                  💄 {maquiagem.fechado ? "Maquiador fechado" : "Falta maquiador"}
                </Badge>
              )}
            </div>
          ) : null
        }
      >
        {sujos.size > 0 && (
          <p
            className="mb-2 rounded-md border border-gold/40 bg-gold-soft px-3 py-2 text-sm text-ink"
            role="status"
          >
            {sujos.size === 1
              ? "1 vaga com alteração não salva."
              : `${sujos.size} vagas com alteração não salva.`}{" "}
            Use o Salvar de cada card.
          </p>
        )}
        {podeTirar && aAvisar > 0 && (
          <p className="mb-2 rounded-md bg-red-soft px-3 py-2 text-sm text-red" role="note">
            Evento cancelado: remova os escalados da escala e avise cada um pelo WhatsApp.
          </p>
        )}
        {avisosDoTitulo.length > 0 && (
          <div
            className="mb-2 flex items-start gap-3 rounded-md border border-gold/40 bg-gold-soft px-3 py-2 text-sm text-ink"
            role="status"
          >
            <div className="flex-1 space-y-1">
              {avisosDoTitulo.map((aviso, i) => (
                <p key={i}>{aviso}</p>
              ))}
            </div>
            <button
              type="button"
              className="text-xs text-muted hover:text-ink"
              onClick={() => setAvisosDoTitulo([])}
            >
              Fechar
            </button>
          </div>
        )}
        {renderList(personagens)}
        {canEdit && (
          <AddRoleForm
            eventId={data.event.id}
            roleType="character"
            label="Adicionar personagem"
            onAvisos={setAvisosDoTitulo}
          />
        )}
      </Panel>

      <Panel title="Equipe de apoio">
        {renderList(apoio)}
        {canEdit && (
          <AddRoleForm
            eventId={data.event.id}
            roleType="extra"
            label="Adicionar pessoa"
            onAvisos={setAvisosDoTitulo}
          />
        )}
      </Panel>
    </>
  );
}
