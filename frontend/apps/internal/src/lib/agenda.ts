import type { Credito } from "./creditos";
import { keepPreviousData, useQuery } from "@tanstack/react-query";
import { apiFetch } from "@manto/api-client";
import type { ContratoDaVenda } from "./contratos";
import type { DadosDaNotaDoEvento } from "./notaFiscal";
import type { HoraExtraDoEvento } from "./horaExtra";
import type { Event3DGift } from "./impressoes3d";
import type { AvisoFalho } from "./virtuais";
import type { AvisoGravado } from "./avisoGrupo";
import type { LinkDoPagamento, LinksCartao } from "./linkCartao";

/**
 * Situação única do evento (feature 303), com a precedência resolvida no servidor:
 * cancelado > sumiu do Google > cancelamento pedido (`exclusao_solicitada`, o código de antes). A tela lê
 * este valor e nunca recombina `cancelled_at`, a marca e o pedido de cancelamento.
 */
export type SituacaoEvento = "cancelado" | "sumiu_do_google" | "exclusao_solicitada";

/** Resumo de um evento na agenda (data-model.md: EventoResumo). Sem dado financeiro. */
export interface EventoResumo {
  id: number;
  title: string;
  event_type: string;
  start_at: string | null;
  end_at: string | null;
  location: string | null;
  characters: string[];
  is_satellite: boolean;
  group_name: string | null;
  confirmed: boolean;
  // Opcionais (303): backend e bundle sobem no mesmo push, em ordem não garantida — ausente é
  // "sem situação".
  situacao?: SituacaoEvento | null;
  /** ISO sem fuso, horário de parede de São Paulo. */
  situacao_desde?: string | null;
}

export interface AgendaMes {
  ym: string;
  events: EventoResumo[];
  by_day: Record<string, number[]>;
}

export interface AgendaDia {
  day: string;
  events: EventoResumo[];
}

/** Agenda de um mês (`ym` = "YYYY-MM"). */
export function useAgenda(ym: string) {
  return useQuery<AgendaMes>({
    queryKey: ["agenda", ym],
    queryFn: () => apiFetch<AgendaMes>(`/api/agenda?ym=${encodeURIComponent(ym)}`),
  });
}

/** Eventos de um dia (`date` = "YYYY-MM-DD"). */
export function useAgendaDia(date: string) {
  return useQuery<AgendaDia>({
    queryKey: ["agenda-dia", date],
    queryFn: () => apiFetch<AgendaDia>(`/api/agenda/day/${date}`),
    enabled: Boolean(date),
  });
}

/** Um ensaio agendado de um show, no painel de Ensaio do detalhe do evento. */
export interface EnsaioDoEvento {
  id: number;
  start_at: string | null;
  end_at: string | null;
  description: string | null;
  location: string | null;
}

/** Resultado da busca — resumo + cliente (nome/telefone `null` para papéis sem vendas). */
export interface EventoBusca extends EventoResumo {
  client_name: string | null;
  client_phone_display: string | null;
}

export interface AgendaBusca {
  q: string;
  items: EventoBusca[];
  total: number;
  limit: number;
}

/**
 * Busca textual de eventos (título, cliente, telefone). Só dispara com 2+ caracteres;
 * `keepPreviousData` evita a lista piscar a cada tecla (espelho de `useClientSearch`).
 *
 * `futuros` (336b): só eventos de hoje em diante, o mais próximo primeiro — para quem vincula
 * antes da festa (tag NFC). A busca por data ignora o filtro no servidor.
 */
export function useAgendaSearch(
  q: string,
  opts: { futuros?: boolean; soFestas?: boolean } = {},
) {
  const futuros = opts.futuros ?? false;
  // 336c: sem ensaio nem compromisso interno (🟧/🟠) — tag só se vincula a festa contratada.
  const soFestas = opts.soFestas ?? false;
  return useQuery<AgendaBusca>({
    queryKey: ["agenda-search", q, futuros, soFestas],
    queryFn: () =>
      apiFetch<AgendaBusca>(
        `/api/agenda/search?q=${encodeURIComponent(q)}${futuros ? "&futuros=1" : ""}${soFestas ? "&so_festas=1" : ""}`,
      ),
    enabled: q.trim().length >= 2,
    placeholderData: keepPreviousData,
  });
}

// ── Detalhe do evento (leitura) ──────────────────────────────────────────────
// Blocos financeiros são OPCIONAIS: só vêm no JSON conforme o papel (RBAC no servidor).

/** Talento escalado, já com o que o card de casting/figurino mostra (feature 190). */
export interface RoleTalent {
  id: number;
  name: string;
  artistic_name: string | null;
  /** Rosto do talento (feature 215) — mesmo caminho que a busca de casting usa. */
  photo_url: string | null;
  first_name: string;
  whatsapp: string | null;
  size_top: string | null;
  size_bottom: string | null;
  shoe_size: string | null;
  height_cm: number | null;
  /**
   * Documento e nascimento do "Exportar elenco". Opcionais de propósito: o servidor só manda
   * para Casting/Comercial/Superadmin (RBAC em `_serialize_talent`) — para os outros papéis a
   * chave nem existe no JSON.
   */
  birth_date?: string | null;
  cpf?: string | null;
  rg?: string | null;
  doc_photo_path?: string | null;
}

/** Estado da agenda do talento na janela do evento (feature 190). */
export interface RoleAvailability {
  status: "free" | "same_day" | "conflict";
  info: string;
}

/** Status de pagamento do cachê de um cargo (mesma lista aceita pelo servidor). */
export type PaymentStatus = "nao_pago" | "pago" | "no_banco" | "fora_do_banco";

/**
 * Nome da vaga "presença" do som — quem vai fisicamente ao evento (feature 239).
 *
 * Não confundir com a vaga "Técnico de Som" (a do PIX, do Nivaldo), que essa sim tem cachê.
 * A de presença nunca tem valor, é designada no painel de Ensaio e aparece no casting apenas
 * como leitura. Constante única para o nome não virar literal espalhado pelas telas — o
 * servidor manda `is_presence` em cada cargo, e isto aqui é só a retaguarda para payload antigo.
 */
export const PRESENCA_CHARACTER = "Técnico de Som (Presença)";

export interface RoleItem {
  role_id: number;
  character_name: string;
  /** "character" = personagem do evento; "extra" = equipe de apoio (coordenador, técnico…). */
  role_type: string;
  talent: RoleTalent | null;
  figurino_done: boolean;
  invite_status: string | null;
  dismissed: boolean;
  cache_value?: number | null; // só para casting/superadmin
  travel_cache?: number | null; // idem
  /**
   * Feature 401: a pessoa recebe por um valor fechado, e o `cache_value` é só a parte desta vaga na
   * divisão interna: não se altera aqui nem se mostra à pessoa.
   */
  valor_fechado?: { pacote_id: number; nome: string } | null;
  cache_cap?: number | null; // só para superadmin (feature 239)
  /**
   * Feature 239 — a conta do teto em valores ("Ator cara-limpa: base 2h R$ 300 + noturno
   * R$ 50 = R$ 350"), gravada na criação quando o evento nasceu de um orçamento. Só chega
   * para superadmin; `null` quando o papel foi criado sem orçamento vinculado.
   */
  cache_cap_note?: string | null;
  /** Feature 239 — este integrante leva um veículo no evento fora de SP ("carrinho"). */
  does_transport?: boolean;
  /** Parcela de UM veículo do orçamento; o mesmo valor para todos os papéis do evento. */
  transporte_valor?: number | null;
  /**
   * Teto já calculado pelo servidor: `max(cache_cap, cachê salvo)` + parcela do veículo quando
   * o carrinho está marcado. A tela não refaz essa conta — a regra mora no servidor.
   */
  cache_cap_efetivo?: number | null;
  figurino_sheet_id: number | null;
  figurino_sheet_name: string | null;
  figurino_done_at: string | null;
  /**
   * Manutenção aberta na ficha deste personagem (feature 225b), ou `null`.
   * `impede_uso` significa que a peça não pode ir para o evento até o conserto — é o que traz
   * um defeito relatado numa festa para a hora de separar o figurino da próxima.
   */
  figurino_manutencao: {
    abertas: number;
    impede_uso: boolean;
    titulos: string[];
  } | null;
  assigned_at: string | null;
  payment_status: PaymentStatus;
  availability: RoleAvailability | null;
  needs_makeup: boolean;
  is_singer: boolean;
  /**
   * Feature 239 — é a vaga "Técnico de Som (Presença)": somente leitura no casting (sem cachê,
   * sem convite, sem pagamento). O servidor nem manda os campos de dinheiro dela.
   */
  is_presence?: boolean;
  /**
   * Feature 322 — o que o casting precisa saber para fechar a vaga: o tipo que o orçamento
   * vendeu ("Cantor · show · com maquiagem") ou, sem orçamento, as marcas do formulário. Pronto
   * no servidor; `null` quando não há nada a dizer. Opcional: servidor antigo na janela do deploy.
   */
  perfil?: string | null;
  /** Feature 322 — a vaga nasceu de uma regra do sistema (coordenador, técnico, maquiador). */
  criada_pelo_sistema?: boolean;
  /** Feature 322 — o talento atual entrou pelo formulário do evento (a comercial). */
  escalado_pelo_comercial?: boolean;
  /**
   * Feature 339 — o título passou a pedir este personagem menos vezes e as vagas dele estão todas
   * ocupadas: `pedido` é o que o título pede, `vagas` o que há. `null` = nada sobrando.
   */
  sobrando?: {
    pedido: number;
    vagas: number;
    /** Feature 390 — nomes do título sem artista que esta vaga pode assumir ("É o mesmo personagem"). */
    nomes_novos?: string[];
  } | null;
  /** Feature 339 — teto que o Superadmin autorizou PARA A VAGA (só chega para Superadmin). */
  teto_autorizado?: number | null;
  /** Feature 339 — quem autorizou; `null` com valor = autorização anterior à 339. */
  teto_autorizado_por?: string | null;
  /** Feature 339 — quando (ISO de parede de São Paulo). */
  teto_autorizado_em?: string | null;
}

/**
 * Faixa do evento com "Ciente" por pessoa (feature 339): o evento virou (ou deixou de ser) SHOW,
 * ou o título deixou de pedir uma vaga ocupada. Só chegam as da pessoa logada, ainda não
 * confirmadas.
 */
export interface AvisoDoEvento {
  id: number;
  kind: "evento.tipo_show" | "evento.vaga_sobrando" | string;
  title: string;
  body: string | null;
  severity: "info" | "urgent";
  created_at: string | null;
  dados: {
    entrou?: boolean;
    autor?: string | null;
    personagem?: string;
    pedido?: number;
    vagas?: number;
    /** Feature 390 — nomes do título sem artista que a vaga marcada pode assumir. */
    nomes_novos?: string[];
    /** Feature 390 — a vaga marcada que a ação da faixa renomeia (a primeira, por id). */
    vaga_id?: number;
    /** Feature 390 — quem está nessa vaga, para a confirmação dizer quem muda de personagem. */
    artista?: string | null;
  };
}

/** O que o orçamento vinculado vendeu (feature 273) — chips da aba Comercial e base do "Aplicar". */
export interface OrcamentoResumo {
  id: number;
  /** feature 301 — quem FEZ o orçamento. Não confundir com `venda.seller`, o vendedor do EVENTO. */
  autor: string;
  /**
   * feature 301 — o servidor diz se esta pessoa pode trocar, desvincular ou re-aplicar o vínculo.
   * A tela NUNCA deduz isso da ausência do orçamento no payload: com a visibilidade restaurada o
   * orçamento vem sempre, essa dedução seria eternamente falsa, e os botões apareceriam para todo
   * mundo — para o servidor recusar depois do clique.
   */
  pode_gerir: boolean;
  client_name: string;
  event_date: string;
  event_location: string;
  fora_sp: boolean;
  km_ida: number;
  deslocamento_cliente: boolean;
  coordenador_qty: number;
  maquiagens: number;
  cantores: number;
  personagens: string[];
  has_show: boolean;
  /** Feature 305 — o chip "BV 10%" (ou em reais) do painel Orçamento. */
  bv?: { percentual?: number; valor?: number } | null;
  total_1h: number;
  total_2h: number;
  total_3h: number;
  total_4h: number;
}

/** Relatório devolvido por `PATCH /api/events/<id>/orcamento` (feature 273). */
export interface RelatorioOrcamento {
  frase: string;
  nao_casados?: string[];
  valores_ignorados?: string;
  /** Feature 305 — o BV que nasceu no "Vincular e aplicar", ou por que não. */
  acrescimos_criados?: number;
  bv_total?: number;
  acrescimos_ignorados?: string;
  [chave: string]: unknown;
}

/** Estimativa de trajeto Manto → local do evento (cache do Google Maps). */
export interface EventTravel {
  time_minutes: number | null;
  distance_km: number | null;
  is_outside_sp: boolean | null;
  suggested_departure: string | null;
  maps_url: string | null;
}

export interface EventRatingItem {
  id: number;
  talent_name: string;
  score: number;
  comment: string | null;
  submitted_at: string | null;
  sub_ratings: {
    category: string;
    subject_name: string | null;
    score: number;
    comment: string | null;
  }[];
}

export interface ClientFeedbackItem {
  id: number;
  score: number;
  comment: string | null;
  client_name: string | null;
  tags: string[];
  submitted_at: string | null;
}

export interface EventMaterial {
  id: number;
  material_type: "file" | "link";
  label: string | null;
  url: string | null;
  file_path: string | null;
  created_at: string | null;
}

export interface EventGasto {
  id: number;
  description: string;
  category: string;
  amount: number | null;
  expense_date: string | null;
  receipt_path: string | null;
}

export interface EventAcrescimo {
  id: number;
  label: string;
  tipo: string;
  is_percent: boolean;
  value: number | null;
  amount_brl: number | null;
  is_bv: boolean;
  bv_recipient: string | null;
  bv_payment_status: string;
  /** Feature 305 — a origem ("10% no orçamento #N") e o PIX; o editor os devolve como estão. */
  descricao?: string | null;
  bv_pix?: string | null;
}

/**
 * Feature 348 — a frente da venda (`frente_ops.frente_do_evento`). `definida` = alguém escolheu; sem isso,
 * vale a sugestão pelo título ou pelo formulário (369), e `sugestao_certa` diz se ela é certa (o resto cai na
 * festa infantil por exclusão).
 */
export interface FrenteDaVenda {
  frente: string;
  rotulo: string;
  definida: boolean;
  sugestao: string;
  sugestao_certa: boolean;
  /** Feature 369 — de onde veio a sugestão certa; nulo = caiu na festa infantil por exclusão. */
  sugestao_origem: "titulo" | "formulario" | null;
  opcoes: { slug: string; rotulo: string }[];
}

/** Feature 348 — de onde a venda veio (`origem_ops.origem_da_venda`); `contato` nulo = sem anúncio. */
export interface OrigemDaVenda {
  conversa_id: number;
  conversa_nome: string;
  canal: string;
  /** Quem lê usa as Conversas (o Financeiro vê o bloco comercial, mas não as conversas). */
  pode_abrir: boolean;
  contato: {
    tipo: "anuncio" | "publicacao" | "site" | string;
    titulo: string | null;
    anuncio_id: string | null;
    campanha: string | null;
    campanha_id: string | null;
    conjunto: string | null;
    codigo: string | null;
    quando: string | null;
  } | null;
}

/** Feature 305 (B9) — o orçamento tem BV e a venda foi digitada sem ele. */
export interface BvDoOrcamentoPendente {
  /** O BV proposto em reais (o do orçamento, na proporção da venda); nulo sem duração identificada. */
  valor: number | null;
  percentual: number | null;
  duracao: number | null;
}

/** Trechos fixos das mensagens de WhatsApp copiadas pela tela (feature 083). */
export interface EventMensagens {
  characters: string;
  date_line: string;
  location: string;
  cobranca_amount: string;
  cobranca_due: string;
  reembolso_lines: string[];
  /** Feature 317: por onde a ClickSign pediu a assinatura (`whatsapp`, `email`, `sms`). */
  contrato_canal?: string | null;
  /** Feature 317: prazo do contrato, "DD/MM". */
  contrato_prazo?: string;
}

// ── Feature 306: o resumo do cancelado (contracts §0) ─────────────────────────────────────
export type RegimeCancelamento = "venda" | "satelite" | "dia" | "virtual" | "legado";
export type ModoDevolucao = "tudo" | "parte" | "nada";
export type EstadoPagamento = "nao_pago" | "no_banco" | "pago";

export interface DevolucaoDoCancelado {
  /** `SpecialExpense.id`. */
  id: number;
  valor: number;
  nome: string | null;
  /** Só com `show_financeiro`. */
  pix?: string | null;
  estado: EstadoPagamento;
  /** `expense_date`, `AAAA-MM-DD`. */
  data: string | null;
  /** O dia a que está ligada (no grupo). */
  evento_id: number;
  observacao: string | null;
}

export interface EventoCurto {
  id: number;
  titulo: string;
  data: string | null;
}

export interface LinhaDeComissaoDoCancelado {
  id: number;
  seller_id: number;
  seller_nome: string | null;
  valor: number;
  status: "a_pagar" | "no_banco" | "pago" | "cancelado";
  tipo: "comissao" | "ajuste" | "estorno";
  /** `AAAA-MM`. */
  ciclo: string | null;
  motivo: string | null;
}

export interface ResumoCancelado {
  regime: RegimeCancelamento;
  /** O escolhido no ato; `null` em satélite, virtual e legado. */
  modo: ModoDevolucao | null;
  /** O de agora, de pago × devolvido. */
  modo_corrente: ModoDevolucao;
  venda: number | null;
  /** Do grupo inteiro, ao vivo. */
  pago: number;
  devolvido: number;
  /** Feature 400: o que virou crédito (o `pago` acima já o inclui) e os créditos que nasceram. */
  credito?: number;
  creditos?: Credito[];
  devolucoes: DevolucaoDoCancelado[];
  /** 0 em satélite, dia e virtual. */
  retido: number;
  com_nota: boolean;
  cancelado_em: string | null;
  principal?: EventoCurto | null;
  venda_passou_para?: EventoCurto | null;
  corte?: {
    venda_antes: number | null;
    venda_depois: number | null;
    cheio_antes: number | null;
    cheio_depois: number | null;
  } | null;
  // ── só com show_financeiro ──
  imposto?: number | null;
  taxa?: number | null;
  comissao?: {
    cheia: number;
    retido: number;
    beneficiario: { id: number; nome: string } | null;
    /** Pago + no banco. */
    liquidada: number;
    linhas: LinhaDeComissaoDoCancelado[];
  } | null;
  bvs?: {
    acrescimo_id: number;
    recebedor: string | null;
    pix?: string | null;
    cheio: number;
    /** O BV que conta (na Planilha); `null` = some. */
    conta: number | null;
    estado: EstadoPagamento;
    pago_no_ato: boolean;
  }[];
  // ── só com flags.can_edit_venda_cancelado ──
  /** `atual`: o total de que o Alterar parte — no `dia`, o daquele dia (não o do grupo). */
  limites_devolucao?: { piso: number; teto: number; atual?: number; refaz_retido?: boolean } | null;
  elenco?: {
    elenco_id: number;
    talent_id: number;
    artista: string;
    vaga: string;
    dia: { id: number; data: string | null };
    cache_referencia: number | null;
    na_vaga: boolean;
    talent_pix_informado: boolean;
    multa: { gasto_id: number; valor: number } | null;
  }[];
}

export interface EventoDetalhe {
  event: {
    id: number;
    title: string;
    event_type: string;
    start_at: string | null;
    end_at: string | null;
    location: string | null;
    confirmed: boolean;
    confirmed_by: string | null;
    /**
     * Preenchido = evento cancelado (features 224 e 306): sai da agenda; o retido (pago − devolvido)
     * conta na DRE e no Comercial pelo mês do cancelamento.
     */
    cancelled_at: string | null;
    cancelled_by: string | null;
    cancellation_reason: string | null;
    /**
     * Pedido de cancelamento ainda não decidido pelo Superadmin (features 224 e 315). Todos veem a
     * data e o alcance; o resto vem só para quem trata do cancelamento (o servidor corta por papel:
     * motivo, autor e devolução com `show_comercial`; nome e PIX também com Financeiro ou para o
     * autor). Tudo além de `requested_at` é opcional: chave ausente = não mostrar.
     */
    deletion_request: {
      requested_at: string;
      /** `null` = pedido de antes da 315 (ou pelo caminho velho): vale como "todos". */
      alcance?: "todos" | "so_este_dia" | null;
      /** O alcance em texto pronto ("todos os 3 dias da venda"); ausente no evento avulso. */
      alcance_texto?: string;
      /** Pedido de antes do deploy ou pelo caminho velho, fora da venda virtual. */
      sem_devolucao_informada?: boolean;
      requested_by?: string | null;
      requested_by_id?: number | null;
      reason?: string | null;
      /** Valores em texto decimal ("600.00"). Sem `nome`/`pix` para quem não os lê. */
      devolucao?: { modo?: ModoDevolucao | null; valor?: string; nome?: string; pix?: string } | null;
      /** Feature 400: o crédito combinado, em texto decimal. */
      credito?: { valor: string; validade?: string } | null;
      venda_nova?: string | null;
    } | null;
    /** Feature 315: por que este dia não recebe pedido — o menu mostra a frase desabilitado. */
    pedido_bloqueado?: { codigo: "ensaio" | "cache_pago"; frase: string } | null;
    /** Feature 315: no 1º dia com outro dia vivo, os N dias e o dia que receberia a venda. */
    escolha_do_alcance?: { dias: number; proximo: { id: number; start_at: string | null } | null } | null;
    /** Feature 315: o 1º dia da venda tem pedido de "todos os dias" (este dia só o mostra). */
    pedido_da_venda?: { requested_at: string; principal_id: number } | null;
    /**
     * O resumo do cancelado (feature 306): só no evento cancelado e com `show_comercial`.
     * Opcional: sem ele (backend antigo), a aba Comercial mostra o `KpiGrid` de antes.
     */
    cancelamento?: ResumoCancelado | null;
    /** Situação única (feature 303). Opcional: bundle e backend sobem em ordem não garantida. */
    situacao?: SituacaoEvento | null;
    /**
     * Marca "Sumiu do Google Agenda" (feature 303): preenchida só quando o evento está marcado e
     * não cancelado. `desde` é ISO sem fuso, horário de parede de São Paulo.
     */
    sumiu_do_google?: { desde: string } | null;
    is_satellite: boolean;
    group_name: string | null;
    /**
     * Agrupamento comercial (feature 246). `role: "none"` é o evento avulso, e é o estado em que
     * a tela oferece o botão de agrupar.
     *
     * **Opcional de propósito**, embora o servidor atual mande sempre: um bundle em cache é mais
     * novo que o backend com frequência (e vice-versa), e um painel que assume a chave derruba a
     * página INTEIRA do evento com tela branca. Quem consome trata a ausência como "não sei" e
     * não renderiza — foi assim que este campo quebrou a tela na primeira verificação.
     *
     * A venda inteira mora no principal: agrupar zera os 14 campos comerciais do satélite e
     * desagrupar NÃO os devolve. O que existe é uma cópia gravada no histórico do evento, para
     * consulta e redigitação manual.
     */
    group?: {
      role: "leader" | "satellite" | "none";
      /** Nome dado ao grupo. Só existe no principal; `null` = ninguém nomeou. */
      group_name: string | null;
      /** Rótulo já resolvido: o nome do grupo, ou o título do principal. */
      display_name: string | null;
      /** O principal — preenchido só quando este evento é satélite. */
      leader: { id: number; title: string } | null;
      /** Os satélites, por data. Vazio quando este evento não é o principal. */
      satellites: {
        id: number;
        title: string;
        start_at: string | null;
        /** Feature 306: o dia cancelado não tem "Remover" (opcional: backend antigo). */
        cancelado?: boolean;
      }[];
    };
    characters: string[];
    is_ensaio: boolean;
    // Logística (feature 149)
    makeup_time: string | null;
    makeup_location: string | null;
    departure_time: string | null;
    departure_location: string | null;
    needs_rehearsal: boolean;
    // Detalhe do evento (feature 190)
    description: string | null;
    google_html_link: string | null;
    travel: EventTravel;
  };
  /**
   * Flags por papel. Desde a 306: `can_edit_venda_cancelado` (cancelado e Superadmin) e
   * `can_edit_pagamentos` (vivo: `can_edit_event`; cancelado: a anterior). O que já existia se
   * gata com `!== false` (janela de deploy); o que é só do cancelado, com truthy.
   */
  flags: Record<string, boolean>;
  /**
   * Feature 303 — só na resposta de `POST /api/events/<id>/devolver-ao-google`, e só o
   * `onSuccess` da devolução a lê (o próximo refetch do evento não a traz; nenhum componente deve
   * lê-la do cache depois). Opcional: backend e bundle sobem separados.
   */
  devolucao_google?: { resultado: "recriado" | "reapareceu" };
  /**
   * Ensaios agendados do show (pós-206) — presente em eventos não-ENSAIO. As ações de
   * escrita são gated por `flags.show_ensaio` (Ensaio/Casting/Superadmin).
   */
  ensaios?: EnsaioDoEvento[];
  /** Vaga "Técnico de Som (Presença)" — `null` quando o evento não tem a vaga. */
  presenca?: { role_id: number; talent_id: number | null; talent_name: string | null } | null;
  /** Só em eventos ENSAIO: show pai do ensaio (`null` = órfão, feature 057/063). */
  ensaio_pai?: { id: number; title: string } | null;
  /**
   * Log de atividades — o servidor só serializa a chave para SUPERADMIN (real, sem
   * impersonação); ausente para os demais papéis, mesmo padrão de `kpi?`/`venda?`.
   */
  logs?: { ts: string; actor_name: string; actor_role: string; message: string }[];
  /** Feature 339 — faixas "Ciente" desta pessoa neste evento. Opcional: servidor antigo no deploy. */
  avisos?: AvisoDoEvento[];
  /** Feature 339 — avisos não bloqueantes que algumas escritas devolvem (falha do Google no título). */
  warnings?: string[];
  /**
   * Feature 374 — hora extra no dia do evento: se a ação está disponível, o que o papel pode fazer
   * e as contas já guardadas. Ausente para quem não vê Casting nem Comercial (e no servidor antigo).
   */
  hora_extra?: HoraExtraDoEvento;
  elenco?: RoleItem[];
  /**
   * Resumo de maquiador para o badge do Casting (feature 239, decisão 17). `precisa` = algum
   * personagem com `needs_makeup`; `fechado` = existe vaga extra com nome ~"maquiad" e talento
   * atribuído — mesmo critério do `has_makeup_role` legado.
   */
  maquiagem?: { precisa: boolean; fechado: boolean };
  materiais?: EventMaterial[];
  /**
   * Presentes 3D do evento (feature 200) — só vem no payload quando o evento é do tipo SHOW;
   * a chave ausente é o sinal para não renderizar a seção.
   */
  presentes_3d?: Event3DGift[];
  /**
   * Venda da Loja de Interações Virtuais (feature 205) — só vem quando o evento é do tipo
   * `VIRTUAL`; a chave ausente é o sinal para não renderizar a seção. Traz a ficha que a família
   * preencheu e o acesso à sala, que é o que o talento escalado precisa para executar.
   */
  pedido_virtual?: {
    order_nsu: string;
    modality: "ao_vivo" | "gravado";
    child_name: string;
    child_age: number;
    behavior_notes: string | null;
    contact_phone_display: string | null;
    contact_email: string;
    delivery_address: string | null;
    /** Link da sala do Meet — distinto do link do evento no Google Calendar. */
    meet_url: string | null;
    meet_pending: boolean;
    campaign_title: string | null;
    /** Id do pedido — endereça as ações de reenvio de aviso e de regeração de sala. */
    id: number;
    /** Avisos automáticos que não chegaram à família (FR-039c). */
    avisos_falhos: AvisoFalho[];
    /** A política de retry da sala se esgotou: ninguém mais vai tentar sozinho (FR-056a). */
    meet_retry_esgotado: boolean;
    meet_attempts: number;
  };
  ratings?: { items: EventRatingItem[]; average: number | null; count: number };
  client_feedbacks?: ClientFeedbackItem[];
  gastos?: EventGasto[];
  acrescimos?: EventAcrescimo[];
  /**
   * Cronograma de parcelas (feature 065), por vencimento. Entrava no cálculo do KPI mas nunca
   * saía no payload — só o formulário Jinja conhecia (feature 253). `received` é marcado pela
   * planilha de pagamentos; a tela do evento mostra, não edita.
   */
  parcelas?: { id: number; due_date: string | null; amount: number | null; received: boolean }[];
  mensagens?: EventMensagens;
  reembolsos_pendentes_total?: number | null;
  feedback_link_pendente?: boolean;
  observations?: {
    id: number;
    obs_type: string;
    content: string | null;
    label: string | null;
    image_url?: string | null;
  }[];
  /** Avisos que foram aos grupos do WhatsApp (feature 392), mais novo primeiro; até 10. */
  avisos_grupo?: AvisoGravado[];
  venda?: {
    sale_value: number | null;
    sale_value_gross: number | null;
    transport_value: number | null;
    acrescimo_value: number | null;
    is_cortesia_permuta: boolean;
    with_invoice: boolean;
    /** Feature 323 — opcional: servidor antigo não manda. */
    nota?: DadosDaNotaDoEvento;
    seller: string | null;
    seller_id: number | null;
    sale_date: string | null;
    commission_rate: number | null;
    /** Hotfix 215b: só o Superadmin altera a taxa de comissão do evento. */
    pode_mudar_taxa?: boolean;
    /** Hotfix 215b: Financeiro e Superadmin trocam o vendedor; a Comercial só preenche o vazio. */
    pode_trocar_vendedor?: boolean;
    /**
     * Feature 338 — opcionais (servidor antigo não manda): a comissão do vendedor que entrou no
     * preço pela calculadora EducaManto, e se o card mostra o campo (EducaManto com responsável).
     */
    educamanto_seller_commission?: number | null;
    mostra_comissao_do_vendedor?: boolean;
    /** Feature 348 — opcionais (servidor antigo não manda): a frente e de onde a venda veio. */
    frente?: FrenteDaVenda;
    origem?: OrigemDaVenda | null;
    payment_method: string | null;
    payment_installments: number | null;
    payment_due_date: string | null;
    // feature 239, revista na 301 — vem preenchido para quem tem o módulo de Orçamento
    // (COMERCIAL ou SUPERADMIN), seja o orçamento de quem for: não há mais checagem de dono
    // na leitura. FINANCEIRO passa no gate do evento mas não tem o módulo, e recebe null.
    orcamento_history_id: number | null;
    /** feature 273 — há orçamento vinculado, visível ou não para quem lê (ver `orcamento`). */
    tem_orcamento: boolean;
    /** Feature 305 (B9) — o alerta "BV do orçamento pendente"; ausente com o backend antigo. */
    bv_do_orcamento_pendente?: BvDoOrcamentoPendente | null;
    /**
     * feature 273 — o que o orçamento vendeu. Mesma visibilidade de `orcamento_history_id`:
     * quem tem o módulo de Orçamento recebe, de quem quer que seja o orçamento. Quem pode
     * MEXER no vínculo é outra pergunta, e quem responde é `OrcamentoResumo.pode_gerir`.
     */
    orcamento: OrcamentoResumo | null;
    /** `google_calendar` | `platform` — o evento importado do Google entra sem venda nem orçamento. */
    source: string;
    clients: { client_id: number; name: string | null; relation: string }[];
    form_response: { id: number; name: string; form_type: string } | null;
    /**
     * Feature 299 — opcionais: o servidor antigo não manda (janela de deploy). `sem_valor` =
     * vazio, zero ou abaixo de R$ 1,00; `a_definir` = vazio ou zero; os três já vêm `false` na
     * cortesia, que não é "sem valor".
     */
    sem_valor?: boolean;
    a_definir?: boolean;
    valor_simbolico?: boolean;
  };
  /** feature 273 — só na resposta de `PATCH /api/events/<id>/orcamento`. */
  relatorio_orcamento?: RelatorioOrcamento;
  contratos?: { id: number; file_path: string; is_signed: boolean; created_at: string | null }[];
  /**
   * Feature 317: situação do contrato da ClickSign, julgada pela venda. Opcional (bundle em
   * cache); `null` = o bloco falhou no servidor (a tela mostra o aviso e segue).
   */
  contrato?: ContratoDaVenda | null;
  notas_fiscais?: {
    id: number;
    amount: number | null;
    issue_date: string | null;
    status: string;
    file: string | null;
    /** Feature 323 — quem pediu a emissão (legado: o vendedor); opcional no servidor antigo. */
    pedida_por?: string | null;
    pedida_em?: string | null;
  }[];
  /**
   * Cobrança da venda (feature 299: o grupo é uma venda só — a conta é a mesma da Home). As três
   * primeiras chaves são as de sempre; as outras são opcionais porque o servidor antigo não as
   * manda na janela de deploy, e a tela cai no texto de antes quando elas faltam.
   */
  cobranca?: {
    outstanding: number | null;
    due: string | null;
    enabled: boolean;
    valor?: number | null;
    recebido?: number | null;
    /** Feature 306: a devolução à cliente do grupo (o `outstanding` já a desconta). */
    devolvido?: number | null;
    /**
     * Feature 397: ISS que a cliente reteve nos comprovantes do grupo. Não é dinheiro recebido
     * (`recebido` não o inclui), mas o `outstanding` e o `quitado` já o descontam.
     */
    iss_retido?: number | null;
    quitado?: boolean;
    /** Cortesia ou permuta: não é venda — sem "falta" nem "Quitado". */
    cortesia?: boolean;
    sem_valor?: boolean;
    valor_simbolico?: boolean;
    sinal_pendente?: boolean;
    vencimento_origem?: "data_combinada" | "parcela" | "politica" | null;
    /** `grupo_outro` = este evento é parte de um grupo cuja venda mora no principal. */
    escopo?: "evento" | "grupo_principal" | "grupo_outro";
    grupo_tamanho?: number;
  };
  kpi?: {
    sale_value: number | null;
    cost: number | null;
    expenses_total: number | null;
    bv_total: number | null;
    commission: number | null;
    lucro: number | null;
    rate: number;
    /**
     * De onde veio `commission` (feature 267): `"linha"` = a comissão provisionada que o
     * Financeiro vai pagar; `"estimativa"` = ainda não há linha, o valor foi calculado pela
     * regra canônica. `rate` só descreve o número no caso `estimativa` — vindo da linha real
     * ele não é derivável de um percentual único (EducaManto incide sobre o lucro).
     */
    commission_source: "linha" | "estimativa";
    /**
     * Feature 338 — opcionais: a comissão do vendedor EducaManto, à parte de `commission` (que é
     * só a do evento, a do responsável no EducaManto), e quem a recebe.
     */
    seller_commission?: number | null;
    seller_commission_name?: string | null;
    /** Feature 338 — opcional: quem recebe `commission` (o responsável, no EducaManto). */
    commission_beneficiary?: string | null;
    group_size: number;
    seller: string | null;
  };
  pagamentos?: {
    items: {
      id: number;
      amount: number | null;
      /** Feature 318: `null` no pagamento de PIX ainda sem arquivo (a prova é o aviso do banco). */
      file_path: string | null;
      created_at: string | null;
      origem?: "comprovante" | "pix_email" | "link_cartao" | "credito";
      /** Feature 382: o link de cartão que originou o lançamento (parcelas e recibo). */
      link_cartao?: LinkDoPagamento | null;
      conta_id?: number | null;
      conta?: string | null;
      pix?: {
        id: number;
        pagador: string | null;
        recebido_em: string;
        automatico: boolean;
        decidido_por: string | null;
        conta: string | null;
      } | null;
      /** Feature 397: ISS retido pelo tomador neste pagamento; `null` sem retenção. */
      iss_retido?: number | null;
    }[];
    /** Feature 318: as contas para o campo opcional "Conta que recebeu". */
    contas?: { id: number; apelido: string }[];
    received_total: number | null;
    /** Feature 397: ISS retido dos comprovantes deste evento (o da venda está em `cobranca`). */
    iss_retido_total?: number | null;
    /**
     * Feature 299 — um resumo por evento dos comprovantes dos OUTROS eventos do grupo (no
     * satélite, inclui o principal), sem arquivo. Vazio no avulso; ausente no servidor antigo.
     */
    outros_do_grupo?: {
      event_id: number;
      event_title: string;
      start_at: string | null;
      total: number;
      quantidade: number;
    }[];
  };
  /** Feature 382: os links de cartão da venda (do principal do grupo). Ausente no servidor antigo. */
  links_cartao?: LinksCartao;
  reembolsos?: {
    items: {
      id: number;
      description: string;
      amount: number | null;
      invoice_file_path: string | null;
      is_collected: boolean;
      collected_amount: number | null;
      receipt_file_path: string | null;
      created_at: string | null;
    }[];
    pendentes_total: number | null;
  };
}

/** Detalhe de um evento (leitura). */
export function useEvent(id: number) {
  return useQuery<EventoDetalhe>({
    queryKey: ["event", id],
    queryFn: () => apiFetch<EventoDetalhe>(`/api/events/${id}`),
    enabled: Number.isFinite(id),
  });
}
