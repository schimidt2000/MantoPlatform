"""Application-wide constants.

Centralises role name strings so they are defined once and imported
everywhere. Using the class attributes (e.g. ``RoleName.SUPERADMIN``)
means a typo becomes an ``AttributeError`` at import time instead of a
silent authorisation bypass at runtime.
"""

from datetime import date, datetime
from decimal import Decimal
from zoneinfo import ZoneInfo

# Feature 094: a partir desta data, salvar os dados de venda de um evento exige um cliente associado.
# Eventos com início ANTERIOR a esta data são grandfathered (podem ficar sem cliente).
CLIENT_REQUIRED_FROM = date(2026, 6, 29)


def event_requires_client(event) -> bool:
    """True se o evento exige cliente para salvar a venda (feature 094).

    Baseia-se na data de início do evento: eventos a partir de ``CLIENT_REQUIRED_FROM`` exigem cliente;
    passados/antigos (ou sem data) são isentos (grandfathering).
    """
    start = getattr(event, "start_at", None)
    if start is None:
        return False
    return start.date() >= CLIENT_REQUIRED_FROM


# Feature 109: eventos cujo título começa com este prefixo (case-insensitive) são EducaManto —
# cobre "(EDU)" e "(EDUCAMANTO)". A comissão da venda vai ao responsável EducaManto configurado.
EDUCAMANTO_TITLE_PREFIX = "(EDU"


# Feature 099: tipos de acréscimo do orçamento/evento. "BV" é um repasse (não é lucro nem comissão);
# "Outro" permite descrição livre. A lista é um ponto de partida ajustável.
ACRESCIMO_TIPO_BV = "BV"
ACRESCIMO_TIPO_OUTRO = "Outro"
ACRESCIMO_TIPOS = [
    "Taxa de urgência",
    "Deslocamento/Logística",
    "Domingo/Feriado",
    "Hora extra",
    ACRESCIMO_TIPO_BV,
    ACRESCIMO_TIPO_OUTRO,
]

# Feature 100: tipos de relação de um cliente com o evento (lista fixa). Usada na associação
# múltipla evento↔cliente. "Contratante" é o padrão da migração do vínculo único anterior.
CLIENT_RELATION_TIPOS = [
    "Contratante",
    "Assessora",
    "Mãe/Pai",
    "Familiar",
    "Outros",
]


# Feature 200: tipo de evento que recebe Presente 3D. Só eventos SHOW entram na Fila de Impressão.
EVENT_TYPE_SHOW = "SHOW"

# Feature 200: ciclo de vida de um `Event3DGift`, na ordem em que o Artista 3D o percorre.
# 'entregue' é o estado final — some da Fila de Impressão.
GIFT_3D_STATUS_PENDENTE   = "pendente"
GIFT_3D_STATUS_IMPRIMINDO = "imprimindo"
GIFT_3D_STATUS_FINALIZADO = "finalizado"
GIFT_3D_STATUS_ENTREGUE   = "entregue"
GIFT_3D_STATUSES = [
    GIFT_3D_STATUS_PENDENTE,
    GIFT_3D_STATUS_IMPRIMINDO,
    GIFT_3D_STATUS_FINALIZADO,
    GIFT_3D_STATUS_ENTREGUE,
]

# Feature 255: código das tags NFC das peças 3D (`<prefixo do item>-<sufixo aleatório>`).
# O sufixo é sorteado deste alfabeto SEM caracteres ambíguos (0/O, 1/I/L fora) porque a equipe
# confere o código a olho na etiqueta física. 31^6 ≈ 887 milhões de combinações por prefixo —
# o sufixo é, na prática, um token de acesso (a página pública terá conteúdo pessoal no futuro),
# por isso a geração usa `secrets` e nunca numeração sequencial.
NFC_SUFFIX_ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"
NFC_SUFFIX_LENGTH = 6
NFC_MAX_CODE_ATTEMPTS = 20

# Feature 255: destino do link da página pública das tags NFC. O conteúdo da página é decidido
# 100% pelo servidor (a URL gravada na tag é imutável) — até o link do Instagram viaja no payload.
MANTO_INSTAGRAM_URL = "https://www.instagram.com/mantoproducoes"

# Feature 261: entregas de vídeo anexadas a uma tag NFC. Subconjunto de
# `app.storage.ALLOWED_AV_EXTENSIONS` — só os formatos de vídeo que o player HTML5 toca sem
# plugin; o de áudio da allowlist geral não faz sentido aqui. Limite espelha
# `VIRTUAL_VIDEO_MAX_BYTES` da feature 205 (mesma natureza de arquivo, mesmo teto).
NFC_DELIVERY_VIDEO_EXTENSIONS = frozenset({".mp4", ".mov", ".webm", ".m4v"})
NFC_DELIVERY_VIDEO_MAX_BYTES = 250 * 1024 * 1024

# Feature 297: perfil da Manto no Spotify, botão do menu da página da tag. Mora aqui pelo mesmo
# motivo do Instagram acima — endereço público é constante de código, nunca variável de ambiente
# (Princípio XIV; foi variável de endereço no painel que pôs `localhost` em produção, hotfix 269b).
# O `?si=` que veio no link compartilhado foi retirado de propósito: é um token de rastreio de
# quem compartilhou, não faz parte do endereço do artista.
MANTO_SPOTIFY_URL = "https://open.spotify.com/intl-pt/artist/0z8ipgKyD5dqKjKniqM5Cn"

# Feature 297: conversão do vídeo da tag. Os arquivos crus da câmera chegavam com 4K e até
# 76 Mbps — 147 MB para 16 segundos — e nenhum celular em rede móvel conseguia assistir. Todo
# vídeo passa a ser reduzido a 1080 de largura com `crf 23`, que mede ~15 MB por 30 s (medição em
# `specs/297-nfc-moldura-e-menu/research.md`, decisão D3).
NFC_VIDEO_LARGURA_MAXIMA = 1080
NFC_VIDEO_CRF = 23
NFC_VIDEO_MAXRATE = "5M"
NFC_VIDEO_BUFSIZE = "10M"
NFC_VIDEO_AUDIO_BITRATE = "128k"
# Teto de tempo do ffmpeg por vídeo. Um vídeo de 40 s converte em poucos minutos dividindo a
# única CPU do contêiner com o ERP; 30 minutos é o ponto em que algo deu errado, não demora.
NFC_VIDEO_TIMEOUT_SEGUNDOS = 30 * 60
# Entrega presa em `processando` por mais que isto voltou a `pendente`: é o que acontece quando um
# deploy troca o contêiner no meio de uma conversão (o processo morre, a linha fica).
NFC_PROCESSAMENTO_PRESO_MINUTOS = 30

# Feature 297: a moldura é PNG e só PNG — ela precisa de canal alfa para vazar o meio do vídeo,
# e JPEG não tem. `imaging.tem_transparencia_real` recusa um PNG opaco, que cobriria a imagem
# inteira em vez de emoldurá-la.
NFC_MOLDURA_EXTENSOES = frozenset({".png"})

# Feature 297: recado que a cliente escreve na página da tag. O teto existe para o campo ser um
# recado e não um romance — e para o corpo da requisição pública ter tamanho previsível.
NFC_MENSAGEM_MAX_CHARS = 1000
NFC_MENSAGEM_AUTOR_MAX_CHARS = 120

# Feature 389: fotos da festa. As fotos moram numa pasta do Google Drive; a plataforma guarda só o
# link (entrega `kind="fotos"`) e lê a pasta na hora, com cache curto em memória. O teto de fotos
# protege a página e a chamada ao Drive; o teto por arquivo protege a thread que repassa o download.
NFC_FOTOS_KIND = "fotos"
NFC_FOTOS_MAX = 500
NFC_FOTO_MAX_BYTES = 60 * 1024 * 1024
NFC_FOTOS_CACHE_OK_SEGUNDOS = 10 * 60
NFC_FOTOS_CACHE_ERRO_SEGUNDOS = 60


# Feature 225b: o que a oficina está fazendo com a peça. `producao` cria algo que não existe;
# `manutencao` mexe no que já existe — conserto de defeito, ajuste para um evento, adaptação.
# A diferença não é cosmética: manutenção **não passa por aprovação** (ver FIGURINO_PROD_FLUXOS),
# porque a maior parte não tem compra nenhuma, é trabalho manual, e exigir um super admin para
# liberar uma costura mataria o registro — que é justamente o que se quer ganhar.
# Feature 225c: `compra` é o terceiro tipo — ninguém produz nem conserta, alguém precisa COMPRAR.
# Mora aqui, e não numa tabela nova, porque é o mesmo objeto: uma coisa a fazer, com prazo,
# responsável e vínculo opcional a uma ficha e a um evento. O que muda é o fluxo (ver
# FIGURINO_PROD_FLUXOS) e o fato de a ficha ser opcional, ao contrário da manutenção.
FIGURINO_KIND_PRODUCAO   = "producao"
FIGURINO_KIND_MANUTENCAO = "manutencao"
FIGURINO_KIND_COMPRA     = "compra"
# Feature 237: pedido para CRIAR a ficha de um personagem que a busca não encontrou — nasce do
# botão "Solicitar ficha" do FigurinoPicker. Sem valores nem compra; concluir exige vincular a
# ficha criada (validação em `producao_ops.mudar_status`).
FIGURINO_KIND_FICHA      = "ficha"
FIGURINO_KINDS = [
    FIGURINO_KIND_PRODUCAO, FIGURINO_KIND_MANUTENCAO, FIGURINO_KIND_COMPRA,
    FIGURINO_KIND_FICHA,
]
FIGURINO_KIND_LABELS = {
    FIGURINO_KIND_PRODUCAO:   "Produção",
    FIGURINO_KIND_MANUTENCAO: "Manutenção",
    FIGURINO_KIND_COMPRA:     "Compra",
    FIGURINO_KIND_FICHA:      "Ficha",
}

# Gravidade de uma manutenção. É a única informação que muda uma decisão de verdade: a peça pode
# ir para o próximo evento assim como está, ou não pode?
FIGURINO_SEV_IMPEDE  = "impede_uso"
FIGURINO_SEV_ESPERA  = "pode_esperar"
FIGURINO_SEVERIDADES = [FIGURINO_SEV_IMPEDE, FIGURINO_SEV_ESPERA]
FIGURINO_SEV_LABELS = {
    FIGURINO_SEV_IMPEDE: "Não pode ir para evento",
    FIGURINO_SEV_ESPERA: "Dá para usar assim",
}

# Feature 225: ciclo de vida de um `FigurinoProducao`, na ordem em que a oficina o percorre.
# 'pronto' é o estado final feliz; 'cancelado' é a saída (pedido recusado na aprovação ou
# abandonado depois) — aprovação sem recusa possível não seria aprovação.
FIGURINO_PROD_SOLICITADO  = "solicitado"
FIGURINO_PROD_APROVADO    = "aprovado"
FIGURINO_PROD_EM_PRODUCAO = "em_producao"
FIGURINO_PROD_PRONTO      = "pronto"
# Feature 225c — os dois estados que só o fluxo de compra percorre. `comprado` continua ABERTO
# de propósito: o dinheiro saiu, mas a coisa ainda não chegou, e é justamente esse intervalo que
# hoje se perde ("comprei, prometeram para sexta") — fechar aqui apagaria o que falta acompanhar.
FIGURINO_PROD_COMPRADO    = "comprado"
FIGURINO_PROD_RECEBIDO    = "recebido"
FIGURINO_PROD_CANCELADO   = "cancelado"
FIGURINO_PROD_STATUSES = [
    FIGURINO_PROD_SOLICITADO,
    FIGURINO_PROD_APROVADO,
    FIGURINO_PROD_EM_PRODUCAO,
    FIGURINO_PROD_COMPRADO,
    FIGURINO_PROD_PRONTO,
    FIGURINO_PROD_RECEBIDO,
    FIGURINO_PROD_CANCELADO,
]
#: Estados em que o pedido ainda dá trabalho a alguém — os que aparecem na fila e na home.
FIGURINO_PROD_ABERTOS = [
    FIGURINO_PROD_SOLICITADO,
    FIGURINO_PROD_APROVADO,
    FIGURINO_PROD_EM_PRODUCAO,
    FIGURINO_PROD_COMPRADO,
]
#: Rótulos em pt-BR. Fonte única: o React lê daqui via serialização, não redigita.
FIGURINO_PROD_LABELS = {
    FIGURINO_PROD_SOLICITADO:  "Solicitado",
    FIGURINO_PROD_APROVADO:    "Aprovado",
    FIGURINO_PROD_EM_PRODUCAO: "Em produção",
    FIGURINO_PROD_COMPRADO:    "Comprado",
    FIGURINO_PROD_PRONTO:      "Pronto",
    FIGURINO_PROD_RECEBIDO:    "Recebido",
    FIGURINO_PROD_CANCELADO:   "Cancelado",
}
#: O fluxo de cada tipo. Produção passa por aprovação (figurino é 70% do gasto extra da empresa);
#: manutenção não (ver FIGURINO_KIND_MANUTENCAO). Fonte única — o núcleo monta as transições
#: válidas a partir daqui, e a tela só desenha o que o servidor devolve.
FIGURINO_PROD_FLUXOS = {
    FIGURINO_KIND_PRODUCAO: [
        FIGURINO_PROD_SOLICITADO,
        FIGURINO_PROD_APROVADO,
        FIGURINO_PROD_EM_PRODUCAO,
        FIGURINO_PROD_PRONTO,
    ],
    FIGURINO_KIND_MANUTENCAO: [
        FIGURINO_PROD_SOLICITADO,
        FIGURINO_PROD_EM_PRODUCAO,
        FIGURINO_PROD_PRONTO,
    ],
    # Compra passa por aprovação pelo mesmo motivo da produção — é dinheiro saindo — mas o
    # trabalho depois da aprovação não é "produzir": é comprar e depois receber. São dois
    # momentos distintos e ambos precisam de registro (quem comprou, e se chegou).
    FIGURINO_KIND_COMPRA: [
        FIGURINO_PROD_SOLICITADO,
        FIGURINO_PROD_APROVADO,
        FIGURINO_PROD_COMPRADO,
        FIGURINO_PROD_RECEBIDO,
    ],
    # Ficha não passa por aprovação (não é dinheiro saindo — é trabalho de cadastro da oficina);
    # mesmo fluxo curto da manutenção.
    FIGURINO_KIND_FICHA: [
        FIGURINO_PROD_SOLICITADO,
        FIGURINO_PROD_EM_PRODUCAO,
        FIGURINO_PROD_PRONTO,
    ],
}

#: Tipos de anexo de um pedido de produção (feature 225).
FIGURINO_ANEXO_FOTO      = "foto"
FIGURINO_ANEXO_ORCAMENTO = "orcamento"
FIGURINO_ANEXO_KINDS = [FIGURINO_ANEXO_FOTO, FIGURINO_ANEXO_ORCAMENTO]

#: Chave que marca, no Google Agenda, um compromisso criado pela oficina de figurino
#: (`extendedProperties.private.manto_kind`). `sync_events` pula tudo que a carrega — sem isso
#: o prazo do figurino viraria um evento fantasma na plataforma.
GCAL_KIND_KEY = "manto_kind"
GCAL_KIND_FIGURINO_PRODUCAO = "figurino_producao"


# Feature 204: ciclo de vida de um `MarketingPost`, na ordem em que a equipe de marketing o
# percorre — é também a ordem das colunas do Kanban de `/marketing/painel`.
MARKETING_STATUS_IDEIA     = "ideia"
MARKETING_STATUS_PRODUCAO  = "producao"
MARKETING_STATUS_REVISAO   = "revisao"
MARKETING_STATUS_PRONTO    = "pronto"
MARKETING_STATUS_AGENDADO  = "agendado"
MARKETING_STATUS_PUBLICADO = "publicado"
MARKETING_STATUSES = [
    MARKETING_STATUS_IDEIA,
    MARKETING_STATUS_PRODUCAO,
    MARKETING_STATUS_REVISAO,
    MARKETING_STATUS_PRONTO,
    MARKETING_STATUS_AGENDADO,
    MARKETING_STATUS_PUBLICADO,
]

# Feature 204: plataformas de publicação aceitas em `MarketingPost.platform`. Lista fixa e curta
# (7 itens, abaixo do limite de 10 do Princípio X.1 — `<select>` nativo é legítimo na tela).
MARKETING_PLATFORMS = [
    "Instagram",
    "TikTok",
    "YouTube",
    "Facebook",
    "Kwai",
    "LinkedIn",
    "Outro",
]

# Feature 204: intervalo máximo aceito numa meta de frequência (5 anos em dias) — evita meta
# absurda por dígito digitado errado.
MARKETING_MAX_INTERVAL_DAYS = 1825


# ── Loja de Interações Virtuais (feature 205) ───────────────────────────────

# Fuso do negócio. A Plataforma grava datas de agenda como **naive São Paulo** — convenção que
# `app/calendar/service.py:parse_event_datetime` estabelece ao converter tudo que vem do Google.
TZ_SP = ZoneInfo("America/Sao_Paulo")


def now_sp() -> datetime:
    """O "agora" do negócio: horário de São Paulo, sem fuso anexado.

    Toda a feature 205 usa **só** este relógio — horários de slot, soft lock, janela do anti-abuso
    e carimbos de criação. Misturar com ``datetime.utcnow()`` custaria 3 horas de erro: horários
    das próximas 3h sumiriam da lista, o contador do soft lock mostraria minutos a mais, e a janela
    do teto por origem contaria pedidos do intervalo errado.

    Por isso as tabelas ``virtual_*`` usam esta função também em ``created_at``/``updated_at``, e
    não o ``datetime.utcnow`` do resto do sistema: dentro da feature, um relógio só.
    """
    return datetime.now(TZ_SP).replace(tzinfo=None)

# Tipo de evento das vendas do canal virtual. Existe para segregar essas vendas dos KPIs de
# eventos e do cálculo de comissão (FR-052/054) e para excluí-las da sincronização com o Google
# Calendar (FR-029a) — a venda é a fonte de verdade desses eventos, não a agenda externa.
EVENT_TYPE_VIRTUAL = "VIRTUAL"

VIRTUAL_MODALITY_AO_VIVO = "ao_vivo"
VIRTUAL_MODALITY_GRAVADO = "gravado"
VIRTUAL_MODALITIES = [VIRTUAL_MODALITY_AO_VIVO, VIRTUAL_MODALITY_GRAVADO]

VIRTUAL_CAMPAIGN_STATUS_RASCUNHO = "rascunho"
VIRTUAL_CAMPAIGN_STATUS_PUBLICADA = "publicada"
VIRTUAL_CAMPAIGN_STATUS_PAUSADA = "pausada"
VIRTUAL_CAMPAIGN_STATUSES = [
    VIRTUAL_CAMPAIGN_STATUS_RASCUNHO,
    VIRTUAL_CAMPAIGN_STATUS_PUBLICADA,
    VIRTUAL_CAMPAIGN_STATUS_PAUSADA,
]

VIRTUAL_SLOT_STATUS_LIVRE = "livre"
VIRTUAL_SLOT_STATUS_TRAVADO = "travado"
VIRTUAL_SLOT_STATUS_VENDIDO = "vendido"
# Feature 341c: tirado da venda à mão pela equipe (reserva combinada fora do site, pausa do artista).
# Sem pedido do lado de lá; só nasce de `livre` e só volta para `livre`. Na loja aparece riscado.
VIRTUAL_SLOT_STATUS_INDISPONIVEL = "indisponivel"
VIRTUAL_SLOT_STATUSES = [
    VIRTUAL_SLOT_STATUS_LIVRE,
    VIRTUAL_SLOT_STATUS_TRAVADO,
    VIRTUAL_SLOT_STATUS_VENDIDO,
    VIRTUAL_SLOT_STATUS_INDISPONIVEL,
]

VIRTUAL_ORDER_STATUS_RESERVADO = "reservado"
VIRTUAL_ORDER_STATUS_AGUARDANDO = "aguardando"
VIRTUAL_ORDER_STATUS_PAGO = "pago"
VIRTUAL_ORDER_STATUS_EXPIRADO = "expirado"
VIRTUAL_ORDER_STATUS_CANCELADO = "cancelado"
VIRTUAL_ORDER_STATUSES = [
    VIRTUAL_ORDER_STATUS_RESERVADO,
    VIRTUAL_ORDER_STATUS_AGUARDANDO,
    VIRTUAL_ORDER_STATUS_PAGO,
    VIRTUAL_ORDER_STATUS_EXPIRADO,
    VIRTUAL_ORDER_STATUS_CANCELADO,
]

# Ciclo de vida de uma entrega na Fila de Produção de Mídia. São os três únicos estados
# (FR-048a): enviar o vídeo é a AÇÃO que permite chegar a 'finalizado', nunca um estado próprio.
VIRTUAL_PRODUCTION_STATUS_PENDENTE = "pendente"
VIRTUAL_PRODUCTION_STATUS_GRAVANDO = "gravando"
VIRTUAL_PRODUCTION_STATUS_FINALIZADO = "finalizado"
VIRTUAL_PRODUCTION_STATUSES = [
    VIRTUAL_PRODUCTION_STATUS_PENDENTE,
    VIRTUAL_PRODUCTION_STATUS_GRAVANDO,
    VIRTUAL_PRODUCTION_STATUS_FINALIZADO,
]

VIRTUAL_REFUND_STATUS_PENDENTE = "pendente"
VIRTUAL_REFUND_STATUS_CONCLUIDA = "concluida"

# Origem do conflito que gerou a devolução (FR-018b). São dois casos com culpas opostas, e a
# equipe precisa saber qual é ao falar com a família: no primeiro a reserva simplesmente venceu; no
# segundo o sistema liberou o horário **sem conseguir confirmar** se havia pagamento, porque a
# operadora não respondeu — a família pode ter pago em dia e perdido o horário mesmo assim.
VIRTUAL_REFUND_REASON_CONFLITO = "conflito_horario"
VIRTUAL_REFUND_REASON_SEM_CONFIRMACAO = "conflito_sem_confirmacao"
# Feature 310: todo pagamento provado termina em venda ou numa devolução com motivo — nunca em
# dinheiro sem dono no sistema (spec R-01).
VIRTUAL_REFUND_REASON_PAGAMENTO_EM_DOBRO = "pagamento_em_dobro"
VIRTUAL_REFUND_REASON_SEM_PEDIDO_ATIVO = "pagamento_sem_pedido_ativo"
VIRTUAL_REFUND_REASON_HORARIO_PASSOU = "horario_passou"
VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO = "sem_vaga_de_video"
VIRTUAL_REFUND_REASON_DESISTENCIA = "desistencia"
VIRTUAL_REFUND_REASON_LABELS = {
    VIRTUAL_REFUND_REASON_CONFLITO: "Horário já vendido a outra família",
    VIRTUAL_REFUND_REASON_SEM_CONFIRMACAO: (
        "Horário liberado sem confirmação da operadora — a família pode ter pago no prazo"
    ),
    VIRTUAL_REFUND_REASON_PAGAMENTO_EM_DOBRO: "Segundo pagamento de um pedido já pago",
    VIRTUAL_REFUND_REASON_SEM_PEDIDO_ATIVO: "Pagamento de um pedido já cancelado",
    VIRTUAL_REFUND_REASON_HORARIO_PASSOU: "Pagamento chegou quando o horário já tinha começado",
    VIRTUAL_REFUND_REASON_SEM_VAGA_VIDEO: "Vídeos gravados esgotaram antes do pagamento",
    VIRTUAL_REFUND_REASON_DESISTENCIA: "Cancelado pela equipe (desistência da família)",
}

# Desfechos do aviso de pagamento (feature 310, R-06). Os finais encerram o aviso; os outros são
# reprocessados pela varredura até virarem final ou "a conferir".
VIRTUAL_AVISO_EFETIVADO = "efetivado"
VIRTUAL_AVISO_DEVOLUCAO = "devolucao_aberta"
VIRTUAL_AVISO_CONFLITO = "conflito"
VIRTUAL_AVISO_DUPLICADO = "duplicado"
VIRTUAL_AVISO_DIVERGENTE = "divergente"
VIRTUAL_AVISO_ORFAO = "orfao"
VIRTUAL_AVISO_RETIDO = "retido"
VIRTUAL_AVISO_PENDENTE_PROVA = "pendente_prova"
VIRTUAL_AVISO_RECUSADO_TOKEN = "token_invalido"
VIRTUAL_AVISO_FINAIS = frozenset({
    VIRTUAL_AVISO_EFETIVADO, VIRTUAL_AVISO_DEVOLUCAO, VIRTUAL_AVISO_CONFLITO,
    VIRTUAL_AVISO_DUPLICADO, VIRTUAL_AVISO_DIVERGENTE, VIRTUAL_AVISO_ORFAO,
    VIRTUAL_AVISO_RECUSADO_TOKEN,
})
VIRTUAL_AVISO_STATE_PENDENTE = "pendente"
VIRTUAL_AVISO_STATE_PROCESSANDO = "processando"
VIRTUAL_AVISO_STATE_DECIDIDO = "decidido"

# ── Destino do formulário (feature 298) ───────────────────────────────────────────────────────
# Corte padrão de "o que é tarefa": a data de início do sistema (`SiteSetting.release_date`) manda;
# esta constante só vale quando ela está vazia na configuração. Os formulários de 2023 a maio/2026
# foram importados de propósito como HISTÓRICO de cliente — antes deste corte, nada vira pendência.
CORTE_FORMULARIOS_PADRAO = date(2026, 6, 1)

# Motivos de encerramento. `FORM_CLOSE_REASON_LABELS` é a ÚNICA fonte dos textos: a API manda a
# lista pronta (`motivos_encerramento`) e a tela só desenha o que recebe — um motivo novo aqui
# aparece sozinho no diálogo (Princípio I; mesmo padrão de `status_labels` do figurino).
FORM_CLOSE_REASON_DESISTIU = "desistiu"
FORM_CLOSE_REASON_REPETIDO = "repetido"
FORM_CLOSE_REASON_ERRADO = "preenchido_errado"
FORM_CLOSE_REASON_TESTE = "teste"
FORM_CLOSE_REASON_OUTRO = "outro"  # exige frase
FORM_CLOSE_REASONS = (
    FORM_CLOSE_REASON_DESISTIU,
    FORM_CLOSE_REASON_REPETIDO,
    FORM_CLOSE_REASON_ERRADO,
    FORM_CLOSE_REASON_TESTE,
    FORM_CLOSE_REASON_OUTRO,
)
FORM_CLOSE_REASON_LABELS = {
    FORM_CLOSE_REASON_DESISTIU: "A cliente desistiu",
    FORM_CLOSE_REASON_REPETIDO: "Repetido",
    FORM_CLOSE_REASON_ERRADO: "Preenchido errado",
    FORM_CLOSE_REASON_TESTE: "Teste",
    FORM_CLOSE_REASON_OUTRO: "Outro",
}
FORM_CLOSE_NOTE_MAX = 300

# Janelas da lista da Home (decididas pelo dono no clarify de 10/09): sugestão de evento da mesma
# cliente a até 3 dias; vermelho de 0 a 7 dias; amarelo de 8 a 30 e em todo "já passou"; data
# informada mais de 2 anos à frente (ou antes da chegada) é suspeita.
FORM_SUGESTAO_JANELA_DIAS = 3
FORM_COR_VERMELHO_ATE_DIAS = 7
FORM_COR_AMARELO_ATE_DIAS = 30
FORM_DATA_SUSPEITA_ANOS = 2

# O tipo exibido na linha: "Pré-contrato" (o `form_type_label` antigo) vale para os dois tipos no
# vocabulário da feature — a linha diz "Festa" ou "Corporativo".
FORM_TIPO_ROTULOS = {"comum": "Festa", "corporativo": "Corporativo"}

# ── Sem valor e cobranças (feature 299) ───────────────────────────────────────────────────────
# Dois nomes para o mesmo R$ 1,00, de propósito: um diz o que é venda (abaixo disto é valor
# simbólico, o R$ 0,01 de "segurar a data") e o outro é a folga da cobrança (diferença abaixo disto
# é centavo, não dívida). Se o dono mudar um deles, o outro não muda junto por acidente.
VALOR_MINIMO_DE_VENDA = Decimal("1.00")
FOLGA_COBRANCA = Decimal("1.00")

# ── ISS retido pelo tomador (feature 397) ─────────────────────────────────────────────────────
# Teto do ISS retido de uma venda, em % do valor dela, somando os comprovantes do grupo. 5% é a
# alíquota máxima do ISS (LC 116/2003, art. 8º, II); o limite pega erro de digitação (R$ 11.660,00
# no lugar de R$ 1.166,00 quitaria uma venda que ainda deve), não confere a nota. É pela venda e
# não pelo comprovante porque a cliente às vezes desconta numa parcela a retenção de várias.
ISS_ALIQUOTA_MAXIMA = Decimal("5")
MSG_ISS_RETIDO_INVALIDO = "Informe um valor de ISS retido válido."
MSG_ISS_RETIDO_ACIMA_DO_TETO = (
    "O ISS retido desta venda passaria de {pct}% do valor dela ({teto}). "
    "Confira o valor na nota fiscal."
)
MSG_ISS_RETIDO_SEM_VENDA = "Defina o valor da venda antes de informar o ISS retido."
MSG_ISS_RETIDO_EM_CORTESIA = "Cortesia ou permuta não tem valor a receber: não há ISS retido a informar."
MSG_ISS_RETIDO_NO_CANCELADO = "Evento cancelado não recebe ISS retido."

# Política comercial: o saldo final vence 2 dias antes do evento, salvo data combinada.
SALDO_VENCE_DIAS_ANTES = 2

# Compromisso interno (visita técnica, gravação, ensaio de título fora do padrão) é marcado pela
# equipe com o laranja no começo do título — decisão do dono no specify da 299. O tipo vazio NÃO
# serve para isso: o evento 395 é uma venda de R$ 35 mil sem tipo.
MARCADORES_COMPROMISSO_INTERNO = ("🟧", "🟠")

# As três cores das listas comerciais da Home — as mesmas palavras que a 298 já manda na linha
# ("vermelho" = agir já, "amarelo" = atenção, "cinza" = informação, que não conta no total).
COR_VERMELHO = "vermelho"
COR_AMARELO = "amarelo"
COR_CINZA = "cinza"

# Régua de cor das cobranças (clarify da 299): o vermelho segue o prazo da política (2 dias) e o
# amarelo vai até 30. A lista "Sem valor" usa a régua da 298 (`FORM_COR_*`), mais larga de
# propósito: "se está sem valor de venda, precisa ter o quanto antes".
COBRANCA_COR_VERMELHO_ATE_DIAS = 2
COBRANCA_COR_AMARELO_ATE_DIAS = 30

# Selos da cobrança, prontos em pt-BR: o servidor manda o texto e a tela não traduz código (o
# `URGENT`/`WARN` cru na tela foi um dos motivos da feature).
SELO_ATRASADO = "Atrasado"
SELO_VENCE_HOJE = "Vence hoje"
SELO_VENCE_EM_1_DIA = "Vence em 1 dia"
SELO_VENCE_EM_N_DIAS = "Vence em {dias} dias"
SELO_SINAL_PENDENTE = "Sinal pendente"
NOTA_SEM_SINAL = "sem sinal"

# O que o campo de valor diz quando o valor não fecha uma venda (feature 299). No cadastro e na
# edição completa existe a marca "Valor a definir"; na aba Comercial, "a definir" é deixar vazio.
MENSAGEM_VALOR_A_DEFINIR = "Informe o valor de venda ou marque “Valor a definir”."
MENSAGEM_VALOR_SIMBOLICO = (
    "Valor abaixo de R$ 1,00 não é venda: deixe o campo vazio (a definir) ou informe o valor."
)

# Por que uma venda fica fora das duas listas comerciais — julgado sempre pelo principal.
MOTIVO_FORA_CANCELADO = "cancelado"
MOTIVO_FORA_ENSAIO = "ensaio"
MOTIVO_FORA_COMPROMISSO_INTERNO = "compromisso_interno"
MOTIVO_FORA_CORTESIA = "cortesia"
MOTIVO_FORA_LOJA_VIRTUAL = "loja_virtual"

# A marca na comissão cujo ciclo a 299 pôs no mês em que o valor chegou (R45). É ela que diz,
# nas sincronizações seguintes, que a data gravada é da 299 e fica; sem a marca, a data veio da
# EducaManto e não passa para o ramo comum. Aparece para o Financeiro nas notas da linha.
NOTA_CICLO_VALOR_TARDIO = "Ciclo: mês em que o valor foi posto"

# Feature 306: o dinheiro do cancelamento. Nomes da tabela única do data-model (§6.1).
# Regimes do cancelamento (`event_cancellations.regime`). `legado` é derivado — cancelado sem linha
# congelada, o de antes do deploy — e nunca é gravado.
REGIME_VENDA = "venda"
REGIME_SATELITE = "satelite"
REGIME_DIA = "dia"
REGIME_VIRTUAL = "virtual"
REGIME_LEGADO = "legado"
# Modo da devolução escolhido no ato (`refund_mode`). O modo corrente sai de pago × devolvido.
MODO_TUDO = "tudo"
MODO_PARTE = "parte"
MODO_NADA = "nada"
# Alcance num grupo (FR-055) e o que o ponto da 2a recebe (FR-062).
ALCANCE_TODOS = "todos"
ALCANCE_SO_ESTE_DIA = "so_este_dia"
# Dia do repasse das comissões (FR-031): até ele, o ciclo do mês anterior ainda está aberto. Os dois
# literais 5 da data do item de comissão da Planilha (`financeiro_read.py` e `financeiro/routes.py`)
# apontam para cá, sem refatorar.
DIA_DO_REPASSE = 5
# Planilha de Pagamentos (correção 331): o mês atual traz o que ficou em aberto nas planilhas de
# meses anteriores, mas só desde a primeira em que o Financeiro marcou pagamento (maio/2026). Antes
# dela há salários "não pagos" gerados por quem abriu janeiro e abril, e comissões de ciclos que
# nunca passaram pela planilha: trazidos, encheriam o mês com R$ 106 mil de atraso que não existe.
PLANILHA_ATRASADOS_DESDE = date(2026, 5, 1)
# Prefixo da nota da linha de comissão que o cancelamento, as correções e a exclusão escrevem
# (FR-033): uma constante por motivo, e o dict leva ao código do motivo que a 1e lê.
MOTIVO_AJUSTE_RETIDO = "Cancelamento: comissão do retido"
MOTIVO_AJUSTE_TROCA_DEVOLVE = "Cancelamento: vendedor trocado — devolve o já recebido"
MOTIVO_AJUSTE_TROCA_RETIDO = "Cancelamento: vendedor trocado — comissão do retido"
MOTIVO_AJUSTE_TAXA = "Cancelamento: taxa corrigida"
MOTIVO_AJUSTE_CORRECAO_VENDA = "Cancelamento: correção da venda"
MOTIVO_AJUSTE_CORTE_DE_DIA = "Corte de dia: venda diminuiu"
MOTIVO_AJUSTE_REDUCAO = "Redução da festa: venda diminuiu"  # feature 400
MOTIVO_AJUSTE_EXCLUSAO = "Exclusão do evento"
MOTIVO_AJUSTE_TROCA_DE_TIPO = "Troca de tipo"  # só declarado: a 2b usa
MOTIVOS_AJUSTE_COMISSAO = {
    MOTIVO_AJUSTE_RETIDO: "cancelamento",
    MOTIVO_AJUSTE_TROCA_DEVOLVE: "troca_de_vendedor",
    MOTIVO_AJUSTE_TROCA_RETIDO: "troca_de_vendedor",
    MOTIVO_AJUSTE_TAXA: "correcao",
    MOTIVO_AJUSTE_CORRECAO_VENDA: "correcao",
    MOTIVO_AJUSTE_CORTE_DE_DIA: "corte_de_dia",
    MOTIVO_AJUSTE_REDUCAO: "reducao",
    MOTIVO_AJUSTE_EXCLUSAO: "exclusao",
    MOTIVO_AJUSTE_TROCA_DE_TIPO: "troca_de_tipo",
}
# P-29: marca a comissão própria do novo principal na passagem da venda, no molde da
# `NOTA_CICLO_VALOR_TARDIO`. `_comissao_existente` e a reconciliação ignoram a linha marcada.
NOTA_COMISSAO_PROPRIA_DO_DIA = "Comissão própria do dia"

# Feature 338: a comissão do vendedor EducaManto — o valor que quem vende põe no preço pela
# calculadora e que vai inteiro para ele. É uma segunda linha no mesmo evento, separada da
# comissão do responsável pela coluna `commission_payments.source` (NULL = a comissão do evento).
ORIGEM_VENDEDOR_EDUCAMANTO = "vendedor_educamanto"
ROTULO_ORIGEM_VENDEDOR_EDUCAMANTO = "Comissão do vendedor (EducaManto)"
NOTA_SEM_COMISSAO_DO_VENDEDOR = "Cancelado: sem comissão do vendedor"
MSG_COMISSAO_VENDEDOR_INVALIDA = "Informe um valor válido para a comissão do vendedor."
MSG_COMISSAO_VENDEDOR_ACIMA_DA_VENDA = "A comissão do vendedor não pode passar do valor da venda."
MSG_COMISSAO_VENDEDOR_FORA_DO_EDUCAMANTO = "A comissão do vendedor só existe em evento EducaManto."
MSG_COMISSAO_VENDEDOR_DO_CANCELADO = (
    "A comissão do vendedor do evento cancelado é a do ato e não pode ser alterada."
)

# ── Contratos da ClickSign (feature 317) ──────────────────────────────────────────────────────
# O que é cada envelope da conta: só o de cliente liga a uma venda; o de artista (contrato de
# prestação de serviços) e os avulsos ficam fora das listas.
CLICKSIGN_TIPO_CLIENTE = "cliente"
CLICKSIGN_TIPO_ARTISTA = "artista"
CLICKSIGN_TIPO_OUTRO = "outro"
# Marca do contrato de artista no nome do envelope (depois de normalizar para NFC: a ClickSign
# devolve "Ç" decomposto, e sem normalizar a busca falha).
CLICKSIGN_MARCA_ARTISTA = "PRESTAÇÃO DE SERVIÇOS ARTÍSTICOS"

# Estado do vínculo documento → venda (data-model §clicksign_documentos).
VINCULO_LIGADO = "ligado"
VINCULO_A_CONFERIR = "a_conferir"
VINCULO_DESCARTADO = "descartado"
VINCULO_FORA = "fora"
VINCULO_ORIGEM_AUTO = "auto"
VINCULO_ORIGEM_MANUAL = "manual"
# Por que o documento ficou para conferir; a tela traduz pelo dicionário abaixo.
CONFERIR_SEM_CANDIDATO = "sem_candidato"
CONFERIR_EMPATE = "empate"
CONFERIR_CANCELADA = "cancelada"
CONFERIR_TELEFONE_DIVERGE = "telefone_diverge"
CONFERIR_DATA_ILEGIVEL = "data_ilegivel"
CONFERIR_SEM_TELEFONE = "sem_telefone"
CONFERIR_DESLIGADO = "desligado"
CONFERIR_VENDA_EXCLUIDA = "venda_excluida"
CONFERIR_MOTIVOS = {
    CONFERIR_SEM_CANDIDATO: "Nenhuma venda com esta data e este telefone",
    CONFERIR_EMPATE: "Mais de uma venda com esta data e este telefone",
    CONFERIR_CANCELADA: "A venda desta data está cancelada",
    CONFERIR_TELEFONE_DIVERGE: "O telefone de quem assina não é o do nome do contrato",
    CONFERIR_DATA_ILEGIVEL: "Não foi possível ler a data no nome do contrato",
    CONFERIR_SEM_TELEFONE: "O nome do contrato não tem telefone",
    CONFERIR_DESLIGADO: "Desligado da venda por alguém da equipe",
    CONFERIR_VENDA_EXCLUIDA: "A venda ligada foi excluída",
}

# Situação do contrato da venda (FR-007), com o rótulo que a tela mostra.
CONTRATO_ASSINADO = "assinado"
CONTRATO_ASSINADO_MANUAL = "assinado_manual"
CONTRATO_AGUARDANDO = "aguardando"
CONTRATO_VENCIDO = "vencido"
CONTRATO_RECUSADO = "recusado"
CONTRATO_SEM_CONTRATO = "sem_contrato"
CONTRATO_ROTULOS = {
    CONTRATO_ASSINADO: "Assinado",
    CONTRATO_ASSINADO_MANUAL: "Assinado (marcado à mão)",
    CONTRATO_AGUARDANDO: "Aguardando assinatura",
    CONTRATO_VENCIDO: "Venceu sem assinatura",
    CONTRATO_RECUSADO: "Recusado pela cliente",
    CONTRATO_SEM_CONTRATO: "Sem contrato na ClickSign",
}
# Por que "Cobrar contrato" fica desativado (spec, História 2, cenário 3).
COBRAR_CONTRATO_BLOQUEIOS = {
    CONTRATO_ASSINADO: "Contrato já assinado",
    CONTRATO_ASSINADO_MANUAL: "Contrato já assinado",
    CONTRATO_VENCIDO: "O contrato venceu sem assinatura. Gere um novo na ClickSign.",
    CONTRATO_RECUSADO: "A cliente recusou o contrato. Gere um novo na ClickSign.",
    CONTRATO_SEM_CONTRATO: "Nenhum contrato na ClickSign para esta venda",
}
COBRAR_CONTRATO_BLOQUEIO_SATELITE = "A cobrança deste grupo está no evento principal"
COBRAR_CONTRATO_BLOQUEIO_CANCELADA = "O evento está cancelado"

# Régua do contrato (premissa 5 da spec, confirmada no clarify): vermelho quando o prazo da
# ClickSign vence hoje ou amanhã, amarelo em 2–3 dias; a distância do evento usa a régua da 298
# (`FORM_COR_*`), e vale a pior das duas.
CONTRATO_PRAZO_VERMELHO_ATE_DIAS = 1
CONTRATO_PRAZO_AMARELO_ATE_DIAS = 3
# "Venda sem contrato" só lista evento nos próximos 30 dias (clarify).
CONTRATO_SEM_CONTRATO_JANELA_DIAS = 30

# Autor do que a sincronização grava sozinha (histórico do evento e anexo do PDF assinado).
CLICKSIGN_AUTOR = "ClickSign (automático)"
CLICKSIGN_AUTOR_PAPEL = "Sistema"
# Folga do marco da sincronização incremental: relógios e atraso de gravação na ClickSign.
CLICKSIGN_CURSOR_FOLGA_MINUTOS = 10
# Quanto tempo o segredo anterior do aviso continua aceito depois de recadastrar (molde 310).
CLICKSIGN_SEGREDO_ANTERIOR_HORAS = 24
# Tamanho máximo do corpo do aviso da ClickSign (molde do aviso da InfinitePay da 310).
CLICKSIGN_AVISO_CORPO_MAXIMO = 64 * 1024
# Eventos que a Manto pede no cadastro do aviso: só servem de "algo mudou" (R-01).
CLICKSIGN_EVENTOS_DO_AVISO = (
    "add_signer",
    "upload",
    "sign",
    "close",
    "auto_close",
    "document_closed",
    "deadline",
    "cancel",
    "refusal",
)

VIRTUAL_NOTIFICATION_KIND_COMPRA = "compra_confirmada"
VIRTUAL_NOTIFICATION_KIND_VIDEO = "video_pronto"
VIRTUAL_NOTIFICATION_KIND_CANCELAMENTO = "cancelamento"
VIRTUAL_NOTIFICATION_KINDS = [
    VIRTUAL_NOTIFICATION_KIND_COMPRA,
    VIRTUAL_NOTIFICATION_KIND_VIDEO,
    VIRTUAL_NOTIFICATION_KIND_CANCELAMENTO,
]
# Rótulos em pt-BR dos avisos, para o painel dizer qual e-mail falhou sem expor o `kind` cru.
VIRTUAL_NOTIFICATION_LABELS = {
    VIRTUAL_NOTIFICATION_KIND_COMPRA: "Confirmação de compra",
    VIRTUAL_NOTIFICATION_KIND_VIDEO: "Vídeo pronto",
    VIRTUAL_NOTIFICATION_KIND_CANCELAMENTO: "Cancelamento e devolução",
}

# Feature 344: de onde veio a visita da loja. Lista FECHADA — o servidor reduz qualquer texto do
# link (`?origem=`/`utm_source`) a uma destas; o que não reconhece vira "outro", e a tabela de
# visitas nunca ganha origem nova por um link digitado errado.
VIRTUAL_ORIGEM_DIRETO = "direto"
VIRTUAL_ORIGEM_OUTRO = "outro"
VIRTUAL_ORIGENS_ROTULOS = {
    "instagram": "Instagram",
    "facebook": "Facebook",
    "whatsapp": "WhatsApp",
    "google": "Google",
    "tiktok": "TikTok",
    "email": "E-mail",
    # 355: o cartão do Papai Noel no menu da tag NFC das luminárias (`/nfc/<código>`). É a cliente
    # que já comprou da Manto; sem origem própria ela sumia dentro de "Outro".
    "luminaria": "Luminária",
    VIRTUAL_ORIGEM_OUTRO: "Outro",
    VIRTUAL_ORIGEM_DIRETO: "Direto",
}
VIRTUAL_ORIGENS = tuple(VIRTUAL_ORIGENS_ROTULOS)
# Apelidos aceitos no link além do nome da origem (o Meta Ads manda `utm_source=fb`/`ig`).
VIRTUAL_ORIGENS_APELIDOS = {
    "ig": "instagram", "fb": "facebook", "meta": "facebook", "wa": "whatsapp", "zap": "whatsapp",
    "e-mail": "email", "mail": "email", "tt": "tiktok",
}
# Versão do texto da caixinha "Quero receber novidades…" gravada com o aceite (LGPD, art. 8º §2º:
# o ônus da prova é de quem coleta). Mudou o texto da tela? Muda a versão junto.
VIRTUAL_ACEITE_VERSAO = "2026-11-16"
# O texto daquela caixinha, igual ao rótulo de `CampanhaVirtualPage.tsx` (feature 350: o histórico de
# consentimentos guarda o texto exibido). Mudou o rótulo? Muda os três juntos.
VIRTUAL_ACEITE_TEXTO = "Quero receber novidades da Manto Produções por WhatsApp e e-mail"
# Dias, contados da data de referência (chamada, prazo do vídeo, ou criação do pedido que não virou
# venda), até as dicas sobre quem recebe serem apagadas (LGPD, art. 15/16).
VIRTUAL_DICAS_RETENCAO_DIAS = 30
# `Client.source` da ficha que nasce de uma venda da loja (feature 344). Tem balde próprio ("loja")
# no gráfico de clientes novos (`client_ops.client_metrics`).
CLIENT_SOURCE_LOJA = "loja_virtual"

# Duração fixa de uma chamada ao vivo e janela do "soft lock" do horário (FR-017).
VIRTUAL_SLOT_MINUTES = 10
# 341b: distância entre o início de uma chamada e o da seguinte. A chamada dura até 10 min e o
# artista precisa de 5 de pausa (decisão do dono, 12/11/2026): 14h00, 14h15, 14h30…
VIRTUAL_SLOT_INTERVAL_MINUTES = 15
VIRTUAL_SOFT_LOCK_MINUTES = 15
# Feature 310. Reservar só até 2 h antes (decisão do dono, 19/10/2026: a equipe lê as dicas e o
# artista se prepara). No PAGAMENTO a folga é outra, 30 min: quem reservou 2h01 antes e pagou 15 min
# depois cumpriu a regra e não pode virar devolução (research R1.6).
VIRTUAL_ANTECEDENCIA_RESERVA_HORAS = 2
VIRTUAL_MIN_MINUTOS_NO_PAGAMENTO = 30
# Sala do Meet: depois das 3 tentativas da política, retenta a cada 10 min até o horário; faltando
# menos de 6 h sem sala, a equipe é avisada (R11).
VIRTUAL_SALA_RETRY_LONGO_MIN = 10
VIRTUAL_SALA_ALERTA_HORAS = 6
# Prazo (s) da criação do evento da venda no Google (feature 310, FR-016): o caminho do aviso e do
# retorno não pode ficar 60 s × 3 tentativas pendurado com a família esperando.
VIRTUAL_GOOGLE_TIMEOUT_S = 20
# Aviso de pagamento sem desfecho: reprocessado por até 48 h, depois vira "a conferir" (R-06).
VIRTUAL_AVISO_REPROCESSA_HORAS = 48
VIRTUAL_AVISO_RETRY_LONGO_MIN = 10
# Segredo anterior do aviso continua aceito por 24 h depois de regerar (R-12).
VIRTUAL_TOKEN_ANTERIOR_HORAS = 24
# Caixa de avisos (feature 340): o `manto-avisos` guarda o aviso e o backend drena.
# Linha reivindicada há mais que isto sem dreno = o processo morreu no meio (deploy) e ela volta
# a ser elegível — o mesmo critério do claim de `_reivindicar_aviso`.
VIRTUAL_CAIXA_ARRENDAMENTO_MIN = 5
# Sem dreno há mais que isto, a equipe é avisada: o caso normal leva segundos, e 1 h parada é
# defeito, não fila.
VIRTUAL_CAIXA_ALERTA_HORAS = 1
# Linhas por volta do dreno: a volta roda a cada 10 s, e o pico da campanha são dezenas por hora.
VIRTUAL_CAIXA_LOTE = 50

# Política única de retry para chamadas externas (FR-056): 3 tentativas nos minutos 0, 1 e 2.
# O intervalo curto é deliberado — protege contra vender horário já pago sem prender estoque no
# pico da campanha (pior caso de devolução de um slot: 17 minutos, SC-005).
VIRTUAL_RETRY_MAX_ATTEMPTS = 3
VIRTUAL_RETRY_INTERVAL_MIN = 1

# Teto de upload do vídeo gravado (FR-038d).
VIRTUAL_VIDEO_MAX_BYTES = 250 * 1024 * 1024
VIRTUAL_VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4v", ".webm"}

# Sessão de acesso da página do pedido, aberta após a validação dupla (FR-044c).
VIRTUAL_ACCESS_SESSION_MINUTES = 30

# Limites anti-abuso padrão de uma campanha nova (FR-020b/020d) — ajustáveis por campanha.
VIRTUAL_DEFAULT_MAX_RESERVATIONS_PER_ORIGIN = 5
VIRTUAL_DEFAULT_RESERVATION_WINDOW_MINUTES = 60


class RoleName:
    SUPERADMIN = "SUPERADMIN"
    CASTING    = "CASTING"
    FIGURINO   = "FIGURINO"
    COMERCIAL  = "COMERCIAL"
    FINANCEIRO = "FINANCEIRO"
    ENSAIO     = "ENSAIO"
    # Perfil restrito (feature 078): só agenda (visualização) + EducaManto.
    REVENDEDOR_EDUCAMANTO = "REVENDEDOR_EDUCAMANTO"
    # Equipe de marketing (feature 088): cria espaços de revisão de mídia.
    MARKETING  = "MARKETING"
    # Artista 3D (feature 200): gestão total do Acervo/Fila 3D + leitura dos eventos
    # (precisa do elenco e do formulário de pré-contrato para saber o que imprimir).
    ARTISTA_3D = "ARTISTA_3D"


# Papéis que executam a produção de figurino (feature 225): assumem o pedido, movem o status,
# anexam foto e orçamento. Abrir pedido é de qualquer papel interno — quem sabe que falta uma
# bermuda é quem vendeu o evento, não a oficina.
FIGURINO_PROD_EXEC_ROLES = [RoleName.FIGURINO, RoleName.SUPERADMIN]


# Papéis que podem gerir campanhas da Loja de Interações Virtuais (feature 205, FR-010).
# COMERCIAL monta e publica a oferta; SUPERADMIN tem acesso total, como em todo o sistema.
VIRTUAIS_ADMIN_ROLES = [RoleName.SUPERADMIN, RoleName.COMERCIAL]


# Papéis que um SUPERADMIN pode simular no "Ver como" (feature 173 — fonte única,
# usada pelas rotas Jinja /impersonate/* e pela API /api/auth/impersonate).
IMPERSONABLE_ROLES = [
    RoleName.CASTING,
    RoleName.FIGURINO,
    RoleName.COMERCIAL,
    RoleName.FINANCEIRO,
    RoleName.ENSAIO,
]


# ── Auditor de marketing (feature 256) ──────────────────────────────────────
# Plataformas que o agente mede. "Instagram" coincide com MARKETING_PLATFORMS (é a mesma
# plataforma do card do painel); "Meta Ads"/"Google Ads" são fontes de gasto, não de post.
MARKETING_AGENT_PLATFORMS = ["Instagram", "Meta Ads", "Google Ads"]
MARKETING_AD_PLATFORMS = ["Meta Ads", "Google Ads"]
# Tipos de arquivo reconhecidos na pasta de entrada.
MARKETING_IMPORT_KINDS = ["meta_content", "meta_account", "meta_ads", "google_ads", "unknown"]
# Códigos de achado da rodada (o texto em português é montado no relatório).
FINDING_ARQUIVO_REJEITADO = "arquivo_rejeitado"
FINDING_SEM_ARQUIVO = "sem_arquivo"
FINDING_GASTO_DIVERGENTE = "gasto_divergente"
FINDING_GASTO_MANUAL_EXISTENTE = "gasto_manual_existente"
FINDING_GASTO_SEM_COMPROVANTE = "gasto_sem_comprovante"
FINDING_PERIODO_SOBREPOSTO = "periodo_sobreposto"
FINDING_POST_NAO_VINCULADO = "post_nao_vinculado"
FINDING_MOEDA_NAO_BRL = "moeda_nao_brl"
FINDING_META_ATRASADA = "meta_atrasada"
FINDING_SEM_ATRIBUICAO = "sem_atribuicao"
FINDING_SEVERITIES = ["critico", "atencao", "info"]


# ── Marketing integrado (feature 345) ───────────────────────────────────────
# As frentes de negócio, por ocasião (feature 369, 01/12/2026). A ordem é a do painel e do seletor da
# aba Comercial. Em 16/11 (345) eram cinco, com "Social" juntando 15 anos e casamento e "Festas" juntando
# criança e adulto. O slug `festas` ficou para a festa infantil: as festas gravadas e as campanhas `FESTA`
# não mudam de lugar.
MARKETING_FRENTES = {
    "festas": "Festa infantil",
    "quinze_anos": "Festa de 15 anos",
    "casamento": "Casamento",
    "corporativo": "Corporativo",
    "adulta": "Festa adulta",
    "educamanto": "EducaManto",
    "loja": "Loja virtual",
}
# Primeira palavra do nome da campanha → frente. Convenção vale igual na Meta e no Google; a
# correção manual (`marketing_campanha_frentes`) vence o nome.
MARKETING_FRENTE_PREFIXOS = {
    "FESTA": "festas",
    "INFANTIL": "festas",
    "15ANOS": "quinze_anos",
    "CASAMENTO": "casamento",
    "CORP": "corporativo",
    "ADULTO": "adulta",
    "EDU": "educamanto",
    "LOJA": "loja",
}
# Formatos da peça pedida. O prefixo diz quem produz: foto/arte ou vídeo (responsáveis em
# `SiteSetting.marketing_resp_foto_id` / `marketing_resp_video_id`).
MARKETING_FORMATOS = {
    "foto_1x1": "Foto 1:1",
    "foto_4x5": "Foto 4:5 (feed)",
    "foto_9x16": "Foto 9:16 (story)",
    "video_9x16": "Vídeo 9:16 (reels/story)",
    "video_1x1": "Vídeo 1:1",
}
MARKETING_POST_TIPOS = ["post", "anuncio"]
MARKETING_POST_ORIGENS = ["pessoa", "rotina"]

# Licença do tema do catálogo: a origem é um fato, o "liberado" é a decisão de anunciar. O dono
# separou as duas em 16/11 ("Labubu pode... vamos vendo caso a caso").
LICENCA_AUTORAL = "autoral"
LICENCA_LICENCIADO = "licenciado"
LICENCA_NAO_CLASSIFICADO = "nao_classificado"
LICENCA_ORIGENS = [LICENCA_AUTORAL, LICENCA_LICENCIADO, LICENCA_NAO_CLASSIFICADO]
LIBERADO_SIM = "sim"
LIBERADO_NAO = "nao"
LIBERADO_NAO_DECIDIDO = "nao_decidido"
LIBERADO_VALORES = [LIBERADO_SIM, LIBERADO_NAO, LIBERADO_NAO_DECIDIDO]

PROPOSTA_TIPOS = ["ativar", "pausar", "verba", "publico"]
PROPOSTA_ALVOS = ["campanha", "conjunto", "anuncio"]
PROPOSTA_PENDENTE = "pendente"
PROPOSTA_APROVADA = "aprovada"
PROPOSTA_RECUSADA = "recusada"
PROPOSTA_EXPIRADA = "expirada"
PROPOSTA_EXECUTADA = "executada"
PROPOSTA_FALHOU = "falhou"
PROPOSTA_SITUACOES = [
    PROPOSTA_PENDENTE, PROPOSTA_APROVADA, PROPOSTA_RECUSADA,
    PROPOSTA_EXPIRADA, PROPOSTA_EXECUTADA, PROPOSTA_FALHOU,
]
# Proposta parada há mais que isso perdeu o contexto (o número que a sustentava já mudou).
PROPOSTA_VALIDADE_DIAS = 7

DIARIO_VEREDITOS = ["funcionou", "nao_funcionou", "inconclusivo"]
DIARIO_ORIGENS = ["proposta", "pessoa", "rotina"]
DIARIO_REAVALIAR_DIAS = 14

# Teto de custo por venda = esta fração da margem bruta mediana da frente (Clarification 3).
TETO_FRACAO_MARGEM = Decimal("0.25")
TETO_JANELA_DIAS = 365

# ── Painel atribuído (feature 351) ──────────────────────────────────────────
# A venda conta para o último contato pago até 45 dias antes dela (pesquisa de 17/11, §9.3).
ATRIBUICAO_JANELA_DIAS = 45
# Antes de jun/2026 o evento quase nunca tem ficha de cliente: a atribuição daria zero falso.
ATRIBUICAO_DESDE = date(2026, 6, 1)
# Premissa declarada na tela: metade das vendas atribuídas teria acontecido sem o anúncio
# (a plataforma superestima o que causou — pesquisa §3.5 e §3.8). Vale até existir teste.
INCREMENTALIDADE_PREMISSA = Decimal("0.50")
# "No ar" = gastou num destes últimos dias com leitura da plataforma. O sistema não guarda a
# situação do anúncio na Meta; o gasto é o fato que existe.
ANUNCIO_NO_AR_DIAS = 3
# Impacto mensal de proposta: verba por dia × 30.
DIAS_NO_MES_DO_IMPACTO = 30
# Teste estruturado do diário: o que se mede e a janela (dias) antes e depois da mudança.
METRICAS_DO_TESTE = {
    "conversas": "Conversas",
    "custo_conversa": "Custo por conversa",
    "gasto": "Gasto",
    "cliques": "Cliques",
    "cadastros": "Cadastros",
}
JANELA_TESTE_PADRAO = 7
JANELA_TESTE_MIN = 3
JANELA_TESTE_MAX = 28
# Métrica que a entrada do diário herda da proposta executada, por tipo.
METRICA_DA_PROPOSTA = {
    "verba": "custo_conversa",
    "publico": "custo_conversa",
    "ativar": "conversas",
    "pausar": "conversas",
}
TEMAS_POR_PAGINA = 50
# Card de anúncio sem anúncio montado continua na fila da rotina mesmo se alguém o arrastou
# adiante (Agendado/Publicado não têm sentido para anúncio sem anúncio).
MARKETING_STATUS_FILA_ANUNCIO = ("pronto", "agendado", "publicado")
CONCEITO_MAX = 120

# Feature 302: local de saída padrão do evento. O literal já vivia em três lugares
# (o diff de `save_logistics`, o e-mail de convite e o formulário interno, que pré-preenche o
# campo com ele). Virou constante para o portal não acrescentar a quarta cópia — e para a
# divergência, se alguém mudar o nome da empresa, aparecer num lugar só.
DEPARTURE_DEFAULT_LOCATION = "Manto Produções"

# Feature 303: a situação única do evento, resolvida no servidor com precedência
# cancelado > sumiu do Google > exclusão solicitada, para nenhuma tela recombinar três campos
# (`cancelled_at`, `google_missing_since`, `deletion_requested_at`). Os valores vão no payload da
# agenda e do detalhe; não confundir com os "cancelado" de figurino e da Loja Virtual.
SITUACAO_CANCELADO = "cancelado"
SITUACAO_SUMIU_DO_GOOGLE = "sumiu_do_google"
SITUACAO_EXCLUSAO_SOLICITADA = "exclusao_solicitada"

# Feature 306: os códigos das recusas (P18), no `codigo` do envelope de `json_error`; a tela os lê
# pela união `CodigoRecusaCancelamento` (`lib/eventOps.ts`). Homônimos de outros fluxos — nunca
# comparar entre si: `sumico_ops.CODIGO_CANCELADO`, `MOTIVO_FORA_CANCELADO`, `SITUACAO_CANCELADO` e
# `MOTIVO_FORA_ENSAIO`.
CODIGO_EVENTO_CANCELADO = "cancelado"  # a regra única do cancelado (FR-047)
CODIGO_JA_CANCELADO = "ja_cancelado"
CODIGO_ENSAIO = "ensaio"
CODIGO_GRUPO_MUDOU = "grupo_mudou"
CODIGO_SEM_OUTRO_DIA_VIVO = "sem_outro_dia_vivo"
CODIGO_CACHE_PAGO = "cache_pago"
CODIGO_DEVOLUCAO_PENDENTE = "devolucao_pendente"
CODIGO_MAX_DEVOLUCAO_MUDOU = "max_devolucao_mudou"
CODIGO_TENTE_DE_NOVO = "tente_de_novo"
CODIGO_NAO_CANCELADO = "nao_cancelado"
CODIGO_REGIME_SEM_RETIDO = "regime_sem_retido"
CODIGO_ABAIXO_DO_PISO = "abaixo_do_piso"
CODIGO_ACIMA_DO_TETO = "acima_do_teto"
CODIGO_PAGO_ABAIXO_DO_DEVOLVIDO = "pago_abaixo_do_devolvido"
CODIGO_BV_NAO_ESTA_A_PAGAR = "bv_nao_esta_a_pagar"
CODIGO_VALOR_MUDOU = "valor_mudou"
CODIGO_DEVOLUCAO_TRAVADA = "devolucao_travada"
CODIGO_ESTADO_MUDOU = "estado_mudou"
CODIGOS_RECUSA_DO_CANCELAMENTO = frozenset({
    CODIGO_EVENTO_CANCELADO, CODIGO_JA_CANCELADO, CODIGO_ENSAIO, CODIGO_GRUPO_MUDOU,
    CODIGO_SEM_OUTRO_DIA_VIVO, CODIGO_CACHE_PAGO, CODIGO_DEVOLUCAO_PENDENTE,
    CODIGO_MAX_DEVOLUCAO_MUDOU, CODIGO_TENTE_DE_NOVO, CODIGO_NAO_CANCELADO,
    CODIGO_REGIME_SEM_RETIDO, CODIGO_ABAIXO_DO_PISO, CODIGO_ACIMA_DO_TETO,
    CODIGO_PAGO_ABAIXO_DO_DEVOLVIDO, CODIGO_BV_NAO_ESTA_A_PAGAR, CODIGO_VALOR_MUDOU,
    CODIGO_DEVOLUCAO_TRAVADA, CODIGO_ESTADO_MUDOU,
})

# Feature 315: as recusas do pedido de cancelamento (`app/calendar/solicitacao_ops.py`), lidas pela
# união `CodigoRecusaPedido` (`lib/eventOps.ts`). Reusa as do cancelar que valem para o pedido.
CODIGO_PEDIDO_PENDENTE = "pedido_pendente"
CODIGO_SEM_PEDIDO = "sem_pedido"
CODIGOS_RECUSA_DO_PEDIDO = frozenset({
    CODIGO_EVENTO_CANCELADO, CODIGO_ENSAIO, CODIGO_CACHE_PAGO, CODIGO_PEDIDO_PENDENTE, CODIGO_SEM_PEDIDO,
})
# Feature 318: PIX recebido lido do aviso por e-mail do Inter e ligado à venda.
# Origem do aviso e do comprovante. O comprovante de origem PIX pode existir sem arquivo: o aviso
# autenticado do banco é a prova (`EventPayment.file_path` NULL só nessa origem — CHECK no banco).
PIX_ORIGEM_EMAIL_INTER = "email_inter"
EVENT_PAYMENT_ORIGEM_COMPROVANTE = "comprovante"
EVENT_PAYMENT_ORIGEM_PIX = "pix_email"

# Tipos de aviso que o parser reconhece. Só `pix` é comparado com vendas.
PIX_TIPO_PIX = "pix"
PIX_TIPO_DEVOLUCAO = "devolucao"
PIX_TIPO_DESCONHECIDO = "desconhecido"

# Estados do PIX recebido (data-model.md). `ligado_*` ⇔ há pagamento ligado.
PIX_ESTADO_NOVO = "novo"
PIX_ESTADO_LIGADO_AUTO = "ligado_auto"
PIX_ESTADO_LIGADO_CONFIRMADO = "ligado_confirmado"
PIX_ESTADO_PARA_CONFERIR = "para_conferir"
PIX_ESTADO_SEM_VENDA = "sem_venda"
PIX_ESTADO_CONTA_PROPRIA = "conta_propria"
PIX_ESTADO_IGNORADO = "ignorado"
PIX_ESTADO_NAO_ENTENDIDO = "nao_entendido"
PIX_ESTADOS = frozenset({
    PIX_ESTADO_NOVO, PIX_ESTADO_LIGADO_AUTO, PIX_ESTADO_LIGADO_CONFIRMADO, PIX_ESTADO_PARA_CONFERIR,
    PIX_ESTADO_SEM_VENDA, PIX_ESTADO_CONTA_PROPRIA, PIX_ESTADO_IGNORADO, PIX_ESTADO_NAO_ENTENDIDO,
})
PIX_ESTADOS_LIGADOS = frozenset({PIX_ESTADO_LIGADO_AUTO, PIX_ESTADO_LIGADO_CONFIRMADO})

# Tipo da sugestão: venda comum, ou repasse da InfinitePay ("Prime Dreams" no MEI sem par na Prime)
# — este só Financeiro/Superadmin veem e nunca liga sozinho (decisão do dono, 22/10).
PIX_SUGESTAO_VENDA = "venda"
PIX_SUGESTAO_REPASSE = "repasse_infinitepay"

# Valor "forte" é igual ao centavo; o repasse da InfinitePay fica entre 88% e 100% do valor cobrado
# (a taxa) e pode juntar até 3 vendas; o par do repasse da Prime é procurado nos 3 dias anteriores.
PIX_TOLERANCIA_VALOR = Decimal("0.01")
PIX_REPASSE_FAIXA = (Decimal("0.88"), Decimal("1.00"))
PIX_REPASSE_MAX_VENDAS = 3
PIX_REPASSE_PRIME_DIAS = 3
PIX_REPASSE_PRIME_MAX_SOMA = 3
# PIX sem venda é comparado de novo por 7 dias: a cliente costuma pagar o sinal antes de a venda
# ser cadastrada (clarify de 22/10).
PIX_REAVALIAR_DIAS = 7
PIX_MAX_SUGESTOES = 3

# "Nome bate": termos normalizados de ≥ 3 letras, sem estas palavras de ligação/razão social;
# dois termos em comum (ou o único termo do nome curto), ou semelhança do nome inteiro ≥ 0,85.
PIX_NOME_STOPWORDS = frozenset({
    "ltda", "me", "mei", "eireli", "sa", "epp", "de", "da", "do", "das", "dos", "e", "cia",
})
PIX_NOME_SEMELHANCA = 0.85

# Saúde da leitura: sem rodada há mais disso, a tela mostra "leitura parada".
PIX_SAUDE_PARADA_MIN = 60
PIX_SAUDE_JANELA_DIAS = 7

# Pagadores próprios (transferência entre contas da empresa). O Superadmin edita a lista na tela;
# este é só o valor inicial da migration.
PIX_PAGADORES_PROPRIOS_PADRAO = "Prime Dreams\nMonta Producoes"
# O nome com que o Inter Prime e a InfinitePay repassam ao MEI (normalizado).
PIX_PAGADOR_PRIME = "prime dreams"
# Saudação do aviso do Inter ("Olá, PRIME") que identifica a conta Prime antes do cadastro do número.
PIX_TITULAR_PRIME = "PRIME"

PIX_KIND_LIGADO = "pix.ligado"
PIX_KIND_PARA_CONFERIR = "pix.para_conferir"
PIX_KIND_REPASSE = "pix.repasse_infinitepay"
# Decisão do dono (23/10): o PIX entra como recebido, mas o comprovante oficial (PDF do banco) é
# tarefa de gente — o Financeiro é avisado, e Comercial/Financeiro/Superadmin anexam.
PIX_KIND_SEM_COMPROVANTE = "pix.sem_comprovante"
PIX_ENTIDADE_PAGAMENTO = "event_payment"

# ── Feature 382 (Entrega 2) — link de cartão da venda ─────────────────────────────────────────────
# O lançamento que nasce do link pago não tem arquivo: a prova é a reconsulta à InfinitePay, e o
# recibo dela fica no link. O CHECK de `event_payments` aceita NULL em `file_path` só nestas origens.
EVENT_PAYMENT_ORIGEM_LINK_CARTAO = "link_cartao"
# Feature 400: o crédito da cliente. Negativo na festa de origem, positivo na que o usou.
EVENT_PAYMENT_ORIGEM_CREDITO = "credito"
EVENT_PAYMENT_ORIGENS_SEM_ARQUIVO = frozenset({
    EVENT_PAYMENT_ORIGEM_PIX, EVENT_PAYMENT_ORIGEM_LINK_CARTAO, EVENT_PAYMENT_ORIGEM_CREDITO,
})

CREDITO_TIPO_CANCELAMENTO = "cancelamento"
CREDITO_TIPO_REDUCAO = "reducao"
CREDITO_CRIACAO = "criacao"
CREDITO_USO = "uso"
CREDITO_ESTORNO_USO = "estorno_uso"
CREDITO_DEVOLUCAO = "devolucao"
CREDITO_PRORROGACAO = "prorrogacao"
CREDITO_ENCERRAMENTO = "encerramento"
CREDITO_VALIDADE_MESES = 12
CREDITO_AVISO_DIAS = 30
# `CommissionPayment.source` da comissão do crédito encerrado: trilha própria, para a reconciliação do
# cancelado nunca a zerar.
ORIGEM_CREDITO_ENCERRADO = "credito_encerrado"
CODIGO_CREDITO = "credito"
REDUCAO_PENDENTE = "pendente"
REDUCAO_APROVADA = "aprovado"
REDUCAO_RECUSADA = "recusado"

# Situação gravada. "vencido" não se grava: é "aguardando" com a validade no passado (sem varredura).
LINK_CARTAO_AGUARDANDO = "aguardando"
LINK_CARTAO_PAGO = "pago"
LINK_CARTAO_CANCELADO = "cancelado"
LINK_CARTAO_VENCIDO = "vencido"  # só na leitura
LINK_CARTAO_SITUACOES = (LINK_CARTAO_AGUARDANDO, LINK_CARTAO_PAGO, LINK_CARTAO_CANCELADO)

# O pagamento provado nunca é descartado; quando entra fora do esperado, o link diz por quê.
LINK_CARTAO_PENDENCIA_APOS_CANCELAR = "pago_apos_cancelar"
LINK_CARTAO_PENDENCIA_APOS_VENCER = "pago_apos_vencer"
LINK_CARTAO_PENDENCIA_EVENTO_CANCELADO = "evento_cancelado"  # não lança: o núcleo recusa o "Sistema"
LINK_CARTAO_PENDENCIA_ACIMA = "acima_do_que_falta"

# Validade: 7 dias corridos ou a véspera do evento, o que vier primeiro (confirmada pelo dono, 09/12).
LINK_CARTAO_VALIDADE_DIAS = 7
# Mínimo da operadora por pagamento.
LINK_CARTAO_VALOR_MINIMO = Decimal("1.00")
LINK_CARTAO_PREFIXO_NSU = "venda-"

# Repasse da InfinitePay ao banco que corresponde a links já lançados: até 3 links pagos nos 15 dias
# anteriores. Com a taxa por conta da cliente a Manto recebe o valor do link mais a sobra do
# arredondamento da parcela (até 1 centavo por parcela); a folga cobre o arredondamento da taxa.
LINK_CARTAO_REPASSE_DIAS = 15
LINK_CARTAO_REPASSE_MAX_LINKS = 3
LINK_CARTAO_REPASSE_FOLGA = Decimal("0.02")
LINK_CARTAO_REPASSE_SOBRA_POR_PARCELA = Decimal("0.01")

LINK_CARTAO_KIND_PAGO = "cartao.link_pago"
LINK_CARTAO_KIND_A_CONFERIR = "cartao.link_a_conferir"
LINK_CARTAO_ENTIDADE = "link_cartao"

CODIGO_LINK_INDISPONIVEL = "link_indisponivel"
CODIGO_LINK_ABERTO = "link_aberto"
CODIGO_LINK_TRAVADO = "travado"
CODIGO_OPERADORA_INDISPONIVEL = "operadora_indisponivel"
CODIGO_OPERADORA_RECUSOU = "operadora_recusou"

# ── Feature 322 — o que o casting precisa saber para fechar a vaga ─────────────────────────────
# Separador do perfil de cada personagem ("Cantor · show · com maquiagem"). Uma fonte só para o
# que se grava (`calendar/routes._perfil_do_performer`) e o que se lê (`api/agenda_read._perfil_da_vaga`).
SEPARADOR_PERFIL = " · "

# ── Feature 350 — a base autorizada (LGPD) ────────────────────────────────────────────────────────
# Dois consentimentos separados (LGPD art. 8º e 14 §1º): receber novidades e guardar o aniversário da
# criança. O texto exibido vai inteiro para o histórico (`cliente_consentimentos`), com a versão —
# mudou o texto? Muda a versão junto, senão a prova aponta para um texto que a pessoa não viu.
CONSENTIMENTO_TIPO_NOVIDADES = "novidades"
CONSENTIMENTO_TIPO_ANIVERSARIO = "aniversario"
CONSENTIMENTO_ACAO_ACEITE = "aceite"
CONSENTIMENTO_ACAO_RETIRADA = "retirada"
CONSENTIMENTO_NOVIDADES_VERSAO = "2026-11-17"
CONSENTIMENTO_NOVIDADES_TEXTO = (
    "Quero receber novidades e lembretes da Manto Produções por WhatsApp e e-mail. "
    "Posso parar quando quiser respondendo SAIR."
)
CONSENTIMENTO_ANIVERSARIO_VERSAO = "2026-11-17"
CONSENTIMENTO_ANIVERSARIO_TEXTO = (
    "Autorizo a Manto Produções a guardar o primeiro nome e a data de aniversário da minha criança "
    "para me lembrar antes do próximo aniversário. Posso pedir para apagar quando quiser."
)
# Origens que a equipe escolhe (lista fechada: origem livre não prova nada) …
CONSENTIMENTO_ORIGEM_CONVERSA = "Conversa"
CONSENTIMENTO_ORIGEM_ORCAMENTO = "Resposta ao orçamento"
CONSENTIMENTO_ORIGEM_TELEFONE = "Telefone"
CONSENTIMENTO_ORIGEM_PESSOALMENTE = "Pessoalmente"
CONSENTIMENTO_ORIGENS_EQUIPE = (
    CONSENTIMENTO_ORIGEM_CONVERSA,
    CONSENTIMENTO_ORIGEM_ORCAMENTO,
    CONSENTIMENTO_ORIGEM_TELEFONE,
    CONSENTIMENTO_ORIGEM_PESSOALMENTE,
)
# … e as que o sistema grava sozinho.
CONSENTIMENTO_ORIGEM_POS_EVENTO = "Pós-evento (página de avaliação)"
CONSENTIMENTO_ORIGEM_PEDIU_PARA_PARAR = "Conversa: pediu para parar"
CONSENTIMENTO_ORIGEM_ERRO_WHATSAPP = "WhatsApp: pediu para não receber marketing"
CONSENTIMENTO_ORIGEM_LOJA = "Loja: {campanha}"
CONSENTIMENTO_ORIGEM_FICHA = "Removido na ficha pela equipe"
# Mensagem INTEIRA, normalizada (sem acento, minúscula, sem pontuação nem emoji nas pontas), que vale
# como pedido de saída. Comparar a mensagem inteira, nunca "contém": "vou sair às 15h" não é pedido.
# "parar promocoes" é o botão de saída que a Meta põe nos modelos de marketing.
PALAVRAS_DE_SAIDA = frozenset({
    "sair", "parar", "pare", "stop", "descadastrar", "cancelar inscricao",
    "nao quero mais receber", "nao quero receber", "parar promocoes",
})
# Erro da Meta: "o contato pediu para não receber mensagens de marketing" (constantes de conversas).
ERRO_WHATSAPP_PEDIU_PARA_NAO_RECEBER = 131050
CRIANCA_IDADE_MAXIMA = 17
CRIANCA_NOME_MAXIMO = 60

PARCEIRO_TIPOS = {
    "buffet": "Buffet",
    "assessoria": "Assessoria",
    "agencia": "Agência",
    "outro": "Outro",
}

POS_EVENTO_CANAL_COPIADO = "copiado"
POS_EVENTO_CANAL_CONVERSA = "conversa"
POS_EVENTO_DIAS = 7
ANIVERSARIOS_DIAS_PADRAO = 60
ANIVERSARIOS_DIAS_MAXIMO = 120
