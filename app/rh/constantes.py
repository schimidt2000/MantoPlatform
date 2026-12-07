"""Vocabulário e limites do ponto, da ausência e das férias (feature 363).

Os códigos de recusa são identificadores: a tela compara o ``codigo``, nunca o texto.
"""

from datetime import time

# ── Batidas ─────────────────────────────────────────────────────────────────────────────────────
TIPO_ENTRADA = "entrada"
TIPO_ALMOCO_SAIDA = "almoco_saida"
TIPO_ALMOCO_VOLTA = "almoco_volta"
TIPO_SAIDA = "saida"
TIPOS_DE_BATIDA = (TIPO_ENTRADA, TIPO_ALMOCO_SAIDA, TIPO_ALMOCO_VOLTA, TIPO_SAIDA)
#: Só entrada e saída podem ser batidas no evento; o almoço é sempre da sede.
TIPOS_COM_EVENTO = (TIPO_ENTRADA, TIPO_SAIDA)

ORIGEM_BATIDA = "batida"
ORIGEM_AJUSTE = "ajuste"

# ── Situações ───────────────────────────────────────────────────────────────────────────────────
PEDIDO_A_DECIDIR = "a_decidir"
PEDIDO_ACEITO = "aceito"
PEDIDO_RECUSADO = "recusado"
PEDIDO_CANCELADO = "cancelado"

AUSENCIA_A_DECIDIR = "a_decidir"
AUSENCIA_ACEITA = "aceita"
AUSENCIA_RECUSADA = "recusada"
AUSENCIA_CANCELADA = "cancelada"

AUSENCIA_ATESTADO = "atestado"
AUSENCIA_COMBINADA = "combinada"
AUSENCIA_OUTRO = "outro"
#: Registrada pelo RH ao manter um dia sem batida como falta (FR-020a). A pessoa não cria este tipo.
AUSENCIA_FALTA = "falta"
AUSENCIA_TIPOS_DA_PESSOA = (AUSENCIA_ATESTADO, AUSENCIA_COMBINADA, AUSENCIA_OUTRO)

FERIAS_PERIODO = "periodo"
FERIAS_FALTA = "falta"
FERIAS_AJUSTE = "ajuste"

# ── Recusas (campo `codigo` do erro) ────────────────────────────────────────────────────────────
RECUSA_SEM_LOCALIZACAO = "sem_localizacao"
RECUSA_IMPRECISA = "imprecisa"
RECUSA_FORA_DO_LOCAL = "fora_do_local"
RECUSA_EVENTO_SEM_LOCAL = "evento_sem_local"
RECUSA_FORA_DO_HORARIO = "fora_do_horario_do_evento"
RECUSA_SEDE_NAO_DEFINIDA = "sede_nao_definida"
RECUSA_ORDEM = "ordem"
RECUSA_EVENTO_CANCELADO = "evento_cancelado"
RECUSA_NAO_ESCALADO = "nao_escalado"
RECUSA_SEM_JORNADA_NO_DIA = "sem_jornada_no_dia"
RECUSA_EVENTO_FORA_DO_DIA = "evento_fora_do_dia"
#: Feature 376: entrada ou saída na sede além do limite, sem o motivo. Não vira tentativa: a pessoa
#: está no lugar certo, só falta escrever por que o horário é outro.
RECUSA_JUSTIFICATIVA = "justificativa_obrigatoria"

#: As recusas que ficam guardadas como tentativa (FR-013). Escala, cancelamento e ordem são erro de
#: pedido: não provam que a pessoa tentou bater no lugar errado.
RECUSAS_QUE_VIRAM_TENTATIVA = (
    RECUSA_SEM_LOCALIZACAO,
    RECUSA_IMPRECISA,
    RECUSA_FORA_DO_LOCAL,
    RECUSA_EVENTO_SEM_LOCAL,
    RECUSA_FORA_DO_HORARIO,
)

# ── Local ───────────────────────────────────────────────────────────────────────────────────────
RAIO_SEDE_PADRAO_M = 300
RAIO_EVENTO_PADRAO_M = 500
RAIO_MINIMO_M = 50
RAIO_MAXIMO_M = 5000
#: "O mapa não achou" é reconsultado depois deste prazo: o endereço pode ter sido só mal resolvido.
REGEOCODE_HORAS = 24

# ── Cálculo do dia ──────────────────────────────────────────────────────────────────────────────
TOLERANCIA_MARCACAO_MIN = 5
TOLERANCIA_DIA_MIN = 10
#: Sem almoço batido, o intervalo previsto só é descontado de quem ficou mais do que isto.
CORTE_ALMOCO_MIN = 240
#: Antes desta hora, a batida fecha o dia anterior que ficou aberto.
VIRADA_DO_DIA_H = 6
#: O resumo da semana só sugere a hora de saída que zera a semana até este tanto além da saída de
#: referência: "saia às 20h" para pagar três horas não ajuda ninguém.
LIMITE_PARA_ZERAR_MIN = 120

# ── Batida fora do horário (feature 376) ────────────────────────────────────────────────────────
#: Acima desta diferença para o previsto a entrada e a saída na sede pedem o motivo. O RH muda o
#: valor em `site_settings.ponto_justificar_apos_min`; o piso é a tolerância da marcação.
JUSTIFICAR_APOS_PADRAO_MIN = 15
JUSTIFICAR_APOS_MINIMO = 5
JUSTIFICAR_APOS_MAXIMO = 120
JUSTIFICATIVA_MAXIMO = 500
SENTIDO_ANTES = "antes"
SENTIDO_DEPOIS = "depois"

# ── Lembretes no celular (feature 376) ──────────────────────────────────────────────────────────
LEMBRETE_ENTRADA = "entrada"
LEMBRETE_ALMOCO = "almoco"
LEMBRETE_ALMOCO_VOLTA = "almoco_volta"
LEMBRETE_SAIDA = "saida"
TIPOS_DE_LEMBRETE = (LEMBRETE_ENTRADA, LEMBRETE_ALMOCO, LEMBRETE_ALMOCO_VOLTA, LEMBRETE_SAIDA)
#: Lembrete atrasado mais do que isto não sai: avisar a entrada às 9h30 só atrapalha.
LEMBRETE_JANELA_MIN = 20
#: Por quanto tempo o serviço de avisos guarda o lembrete para o celular desligado. O aviso das
#: Conversas espera 24 horas; o lembrete da entrada que chega à tarde só confunde.
LEMBRETE_TTL_S = LEMBRETE_JANELA_MIN * 60
LEMBRETE_ALMOCO_PADRAO = time(12, 0)
#: De quanto em quanto tempo a rotina olha se há lembrete a mandar.
LEMBRETES_INTERVALO_S = 60

# ── Evento ──────────────────────────────────────────────────────────────────────────────────────
EVENTO_SAIDA_ANTES_MIN = 30
EVENTO_SAIDA_DEPOIS_MIN = 180
EVENTO_ENTRADA_ANTES_MIN = 120
#: Evento sem hora de término: vale o início mais isto.
EVENTO_DURACAO_PADRAO_MIN = 120
EVENTO_TIPO_ENSAIO = "ENSAIO"
CONVITE_RECUSADO = "rejected"

# ── Datas e listas ──────────────────────────────────────────────────────────────────────────────
DIAS_PARA_TRAS = 30
DIAS_PARA_FRENTE = 365
JANELA_PENDENCIAS_DIAS = 60

# ── Atestado ────────────────────────────────────────────────────────────────────────────────────
PASTA_ATESTADOS = "atestados"
ATESTADO_MAX_BYTES = 10 * 1024 * 1024

FERIAS_DIAS_PADRAO = 30

# ── Pendências do RH ────────────────────────────────────────────────────────────────────────────
PENDENCIA_PEDIDO = "pedido_ajuste"
PENDENCIA_AUSENCIA = "ausencia"
PENDENCIA_DIA_SEM_BATIDA = "dia_sem_batida"
PENDENCIA_DIA_INCOMPLETO = "dia_incompleto"
PENDENCIA_BATIDA_A_REVER = "batida_a_rever"

REVER_EVENTO_CANCELADO = "evento_cancelado"
REVER_FORA_DA_ESCALA = "fora_da_escala"
REVER_DIA_DE_FERIAS = "dia_de_ferias"
REVER_DIA_DE_AUSENCIA = "dia_de_ausencia"
REVER_DIA_SEM_EXPEDIENTE = "dia_sem_expediente"
#: Feature 376: a batida veio com justificativa e o RH ainda não marcou que viu.
REVER_FORA_DO_HORARIO = "fora_do_horario"

# ── Situação do dia ─────────────────────────────────────────────────────────────────────────────
DIA_FECHADO = "fechado"
DIA_INCOMPLETO = "incompleto"
DIA_FALTA = "falta"
DIA_FERIAS = "ferias"
DIA_AUSENCIA = "ausencia"
DIA_SEM_EXPEDIENTE = "sem_expediente"
DIA_FOLGA = "folga"
DIA_EM_EVENTO = "em_evento"
DIA_HOJE = "hoje"
DIA_FUTURO = "futuro"

HOJE_SEM_JORNADA = "sem_jornada_hoje"
HOJE_FALTA_ENTRADA = "falta_entrada"
HOJE_EM_EXPEDIENTE = "em_expediente"
HOJE_EM_ALMOCO = "em_almoco"
HOJE_FECHADO = "fechado"
