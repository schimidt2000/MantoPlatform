"""O cálculo do dia de ponto: funções puras, sem banco e sem HTTP (feature 363).

Entra o que se sabe do dia (o previsto pela jornada, as batidas vivas, as ausências, férias, dia sem
expediente); sai o previsto, o feito, o saldo, os minutos "em evento", a situação e o que ficou
pendente. Nada disso é gravado: é sempre recalculado. As regras numeradas são as de
``specs/363-ponto-digital/data-model.md`` §Regras de cálculo.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import date, datetime, time, timedelta

from app.rh import constantes as K


@dataclass(frozen=True)
class Previsto:
    """O que a jornada prevê para um dia da semana.

    ``eventual`` (363b) é o dia que não é de toda semana, como os dois sábados por mês: a batida é
    aceita, mas o dia só cobra o previsto quando há batida. Sem batida é folga, não falta.
    """

    entrada: time
    saida: time
    intervalo_min: int
    eventual: bool = False

    @property
    def minutos(self) -> int:
        """Minutos líquidos: saída menos entrada menos o intervalo."""
        return max(0, _minutos_entre(self.entrada, self.saida) - self.intervalo_min)


@dataclass(frozen=True)
class Batida:
    """Uma marcação viva do dia."""

    tipo: str
    quando: datetime
    event_id: int | None = None
    com_evento: bool = False


@dataclass(frozen=True)
class AusenciaNoDia:
    """Uma ausência decidida que toca o dia. ``hora_*`` nulos = dia inteiro."""

    aceita: bool
    hora_inicio: time | None = None
    hora_fim: time | None = None

    @property
    def dia_inteiro(self) -> bool:
        return self.hora_inicio is None or self.hora_fim is None


@dataclass
class Contexto:
    """Tudo o que o cálculo de um dia precisa."""

    dia: date
    hoje: date
    previsto: Previsto | None
    batidas: list[Batida] = field(default_factory=list)
    ausencias: list[AusenciaNoDia] = field(default_factory=list)
    em_ferias: bool = False
    sem_expediente: bool = False
    falta_descontada: bool = False


@dataclass
class Resultado:
    """O dia apurado. ``feito_min`` e ``saldo_min`` são ``None`` quando o dia não está resolvido."""

    dia: date
    situacao: str
    previsto_min: int = 0
    feito_min: int | None = None
    saldo_min: int | None = None
    em_evento_min: int = 0
    #: O que falta para o dia fechar: ``entrada`` | ``saida`` | ``almoco_volta``.
    falta: str | None = None
    #: Dia de jornada sem batida e sem cobertura (regra 5), descontado das férias ou não.
    e_falta: bool = False
    #: A falta ainda pede decisão do RH (não foi mantida nem descontada).
    falta_pendente: bool = False
    falta_descontada: bool = False
    #: Há batida num dia que não devia ter: ``dia_de_ferias`` | ``dia_de_ausencia`` | ``dia_sem_expediente``.
    rever: str | None = None
    #: Feature 376: minutos do intervalo previsto descontados sem o almoço batido (regra 2). Zero
    #: quando o almoço foi batido, quando o dia não fechou ou em dia de evento. Só informa: o saldo
    #: já leva o desconto.
    almoco_descontado_min: int = 0


@dataclass(frozen=True)
class ForaDoHorario:
    """A batida de entrada ou de saída comparada com o previsto do dia (feature 376)."""

    #: A entrada ou a saída prevista com que a batida foi comparada.
    previsto: datetime
    #: Minutos cheios, sempre positivo.
    diferenca_min: int
    #: ``K.SENTIDO_ANTES`` | ``K.SENTIDO_DEPOIS``.
    sentido: str


def _minutos_entre(inicio: time, fim: time) -> int:
    return (fim.hour * 60 + fim.minute) - (inicio.hour * 60 + inicio.minute)


def _minutos(delta: timedelta) -> int:
    return int(delta.total_seconds() // 60)


def proximas_batidas(tipos_vivos: list[str]) -> list[str]:
    """As batidas aceitas agora, na ordem da tela, dadas as marcações vivas do dia."""
    vivos = set(tipos_vivos)
    if K.TIPO_SAIDA in vivos:
        return []
    if K.TIPO_ENTRADA not in vivos:
        return [K.TIPO_ENTRADA]
    if K.TIPO_ALMOCO_SAIDA in vivos and K.TIPO_ALMOCO_VOLTA not in vivos:
        return [K.TIPO_ALMOCO_VOLTA]
    if K.TIPO_ALMOCO_VOLTA in vivos:
        return [K.TIPO_SAIDA]
    return [K.TIPO_ALMOCO_SAIDA, K.TIPO_SAIDA]


def situacao_de_hoje(tipos_vivos: list[str]) -> str:
    """Em que ponto do dia a pessoa está, pelas batidas que já fez."""
    vivos = set(tipos_vivos)
    if K.TIPO_SAIDA in vivos:
        return K.HOJE_FECHADO
    if K.TIPO_ALMOCO_SAIDA in vivos and K.TIPO_ALMOCO_VOLTA not in vivos:
        return K.HOJE_EM_ALMOCO
    if K.TIPO_ENTRADA in vivos:
        return K.HOJE_EM_EXPEDIENTE
    return K.HOJE_FALTA_ENTRADA


# ── previsto (regra 1) ──────────────────────────────────────────────────────────────────────────


def _trechos_aceitos(ctx: Contexto) -> list[tuple[time, time]]:
    return [
        (a.hora_inicio, a.hora_fim)
        for a in ctx.ausencias
        if a.aceita and not a.dia_inteiro and a.hora_inicio and a.hora_fim
    ]


def _tem_ausencia_inteira(ctx: Contexto, *, aceita: bool) -> bool:
    return any(a.dia_inteiro and a.aceita is aceita for a in ctx.ausencias)


def janela_prevista(ctx: Contexto) -> tuple[time, time] | None:
    """Entrada e saída previstas do dia, já deslocadas pela ausência de trecho que encosta numa
    das pontas da jornada (regra 3). ``None`` quando o dia não tem previsto.

    Pública desde a 376: a tolerância do saldo, o motivo da batida fora do horário e os lembretes
    leem o mesmo previsto, para nunca discordarem.
    """
    if ctx.previsto is None:
        return None
    entrada, saida = ctx.previsto.entrada, ctx.previsto.saida
    for inicio, fim in _trechos_aceitos(ctx):
        if inicio <= entrada < fim:
            entrada = min(fim, saida)
        if inicio < saida <= fim:
            saida = max(inicio, entrada)
    return entrada, saida


def previsto_do_dia(ctx: Contexto) -> int:
    """Minutos previstos: zero fora da jornada, em dia coberto e em dia eventual sem batida; a
    ausência de trecho abate o que cai dentro da janela da jornada."""
    if ctx.previsto is None or ctx.em_ferias or ctx.sem_expediente:
        return 0
    if ctx.previsto.eventual and not ctx.batidas:
        return 0
    if _tem_ausencia_inteira(ctx, aceita=True):
        return 0
    abatido = 0
    for inicio, fim in _trechos_aceitos(ctx):
        dentro_inicio = max(inicio, ctx.previsto.entrada)
        dentro_fim = min(fim, ctx.previsto.saida)
        abatido += max(0, _minutos_entre(dentro_inicio, dentro_fim))
    return max(0, ctx.previsto.minutos - abatido)


def _cobertura(ctx: Contexto) -> str | None:
    """Por que o dia não cobra batida: férias, sem expediente ou ausência aceita de dia inteiro."""
    if ctx.em_ferias:
        return K.DIA_FERIAS
    if ctx.sem_expediente:
        return K.DIA_SEM_EXPEDIENTE
    if _tem_ausencia_inteira(ctx, aceita=True):
        return K.DIA_AUSENCIA
    return None


_REVER_POR_COBERTURA = {
    K.DIA_FERIAS: K.REVER_DIA_DE_FERIAS,
    K.DIA_SEM_EXPEDIENTE: K.REVER_DIA_SEM_EXPEDIENTE,
    K.DIA_AUSENCIA: K.REVER_DIA_DE_AUSENCIA,
}


# ── a batida fora do horário (feature 376) ──────────────────────────────────────────────────────


def comparar_com_previsto(ctx: Contexto, tipo: str, quando: datetime) -> ForaDoHorario | None:
    """A diferença entre a batida e a entrada ou a saída prevista, sem limite nem cobertura.

    É a conta crua que o RH vê ao lado do motivo, mesmo que o limite tenha mudado depois. ``None``
    para o almoço e para o dia sem previsto. A hora é truncada no minuto: 16:45:59 está a 15
    minutos das 17:00, não a 14.
    """
    if tipo not in (K.TIPO_ENTRADA, K.TIPO_SAIDA):
        return None
    janela = janela_prevista(ctx)
    if janela is None:
        return None
    previsto = datetime.combine(ctx.dia, janela[0] if tipo == K.TIPO_ENTRADA else janela[1])
    batida = quando.replace(second=0, microsecond=0)
    sentido = K.SENTIDO_ANTES if batida < previsto else K.SENTIDO_DEPOIS
    return ForaDoHorario(previsto, abs(_minutos(batida - previsto)), sentido)


def fora_do_horario(
    ctx: Contexto, tipo: str, quando: datetime, limite_min: int
) -> ForaDoHorario | None:
    """A batida de entrada ou de saída que pede o motivo: diferença maior que ``limite_min``.

    ``None`` (não pede) para o almoço, para o dia sem previsto, para o dia coberto (férias, sem
    expediente, ausência aceita de dia inteiro: a batida já vira "a rever" pela cobertura) e para a
    diferença igual ou menor que o limite.
    """
    if _cobertura(ctx):
        return None
    comparada = comparar_com_previsto(ctx, tipo, quando)
    if comparada is None or comparada.diferenca_min <= limite_min:
        return None
    return comparada


# ── o dia ───────────────────────────────────────────────────────────────────────────────────────


def calcular_dia(ctx: Contexto) -> Resultado:
    """Apura um dia (regras 1 a 7)."""
    previsto = previsto_do_dia(ctx)
    if not ctx.batidas:
        return _dia_sem_batida(ctx, previsto)
    return _dia_com_batida(ctx, previsto)


def _dia_sem_batida(ctx: Contexto, previsto: int) -> Resultado:
    cobertura = _cobertura(ctx)
    if cobertura:
        return Resultado(ctx.dia, cobertura, 0, 0, 0)
    if ctx.previsto is None or ctx.previsto.eventual:
        # Dia eventual sem batida é folga em qualquer tempo (passado, hoje ou futuro): nunca falta.
        return Resultado(ctx.dia, K.DIA_FOLGA, 0, 0, 0)
    if ctx.dia > ctx.hoje:
        return Resultado(ctx.dia, K.DIA_FUTURO, previsto)
    if ctx.dia == ctx.hoje:
        # Regra 7: hoje nunca é falta nem pendência; o dia ainda está correndo.
        return Resultado(ctx.dia, K.DIA_HOJE, previsto)
    if previsto == 0:
        # A ausência de trecho cobriu a jornada inteira.
        return Resultado(ctx.dia, K.DIA_AUSENCIA, 0, 0, 0)
    return _falta(ctx, previsto)


def _falta(ctx: Contexto, previsto: int) -> Resultado:
    """Regra 5: dia de jornada, passado, sem marcação e sem cobertura."""
    mantida = _tem_ausencia_inteira(ctx, aceita=False)
    return Resultado(
        ctx.dia,
        K.DIA_FALTA,
        previsto,
        0,
        0 if ctx.falta_descontada else -previsto,
        e_falta=True,
        falta_pendente=not (mantida or ctx.falta_descontada),
        falta_descontada=ctx.falta_descontada,
    )


def _por_tipo(batidas: list[Batida]) -> dict[str, Batida]:
    return {b.tipo: b for b in batidas}


def _o_que_falta(marcadas: dict[str, Batida]) -> str | None:
    if K.TIPO_ENTRADA not in marcadas:
        return K.TIPO_ENTRADA
    if K.TIPO_ALMOCO_SAIDA in marcadas and K.TIPO_ALMOCO_VOLTA not in marcadas:
        return K.TIPO_ALMOCO_VOLTA
    if K.TIPO_SAIDA not in marcadas:
        return K.TIPO_SAIDA
    return None


def _dia_com_batida(ctx: Contexto, previsto: int) -> Resultado:
    marcadas = _por_tipo(ctx.batidas)
    cobertura = _cobertura(ctx)
    rever = _REVER_POR_COBERTURA.get(cobertura) if cobertura else None
    falta = _o_que_falta(marcadas)
    if falta:
        # Regra 6: o dia não fecha; feito e saldo ficam a resolver e não somam à semana.
        situacao = K.DIA_HOJE if ctx.dia >= ctx.hoje else K.DIA_INCOMPLETO
        pendente = falta if situacao == K.DIA_INCOMPLETO else None
        return Resultado(ctx.dia, situacao, previsto, falta=pendente, rever=rever)
    return _dia_fechado(ctx, previsto, marcadas, rever)


def _intervalo(ctx: Contexto, marcadas: dict[str, Batida], bruto: int) -> int:
    """Regra 2: o intervalo real quando o almoço foi batido; senão o previsto, e só para quem
    ficou mais de ``CORTE_ALMOCO_MIN`` entre a entrada e a saída."""
    saiu, voltou = marcadas.get(K.TIPO_ALMOCO_SAIDA), marcadas.get(K.TIPO_ALMOCO_VOLTA)
    if saiu and voltou:
        return max(0, _minutos(voltou.quando - saiu.quando))
    if ctx.previsto is not None and bruto > K.CORTE_ALMOCO_MIN:
        return ctx.previsto.intervalo_min
    return 0


def _em_evento(ctx: Contexto, entrada: Batida, saida: Batida, feito: int) -> int:
    """Regra 4: os minutos da saída no evento além da saída prevista, mais os da entrada no evento
    antes da entrada prevista. Sem jornada no dia, tudo o que foi feito é do evento."""
    if ctx.previsto is None:
        return feito
    minutos = 0
    if saida.com_evento:
        prevista = datetime.combine(ctx.dia, ctx.previsto.saida)
        minutos += max(0, _minutos(saida.quando - prevista))
    if entrada.com_evento:
        prevista = datetime.combine(ctx.dia, ctx.previsto.entrada)
        minutos += max(0, _minutos(prevista - entrada.quando))
    return minutos


def _dentro_da_tolerancia(ctx: Contexto, entrada: Batida, saida: Batida, saldo: int) -> bool:
    """Regra 3: entrada e saída a até 5 minutos do previsto, com saldo de até 10 minutos."""
    janela = janela_prevista(ctx)
    if janela is None or abs(saldo) > K.TOLERANCIA_DIA_MIN:
        return False
    limite = timedelta(minutes=K.TOLERANCIA_MARCACAO_MIN)
    entrada_prevista = datetime.combine(ctx.dia, janela[0])
    saida_prevista = datetime.combine(ctx.dia, janela[1])
    return (
        abs(entrada.quando - entrada_prevista) <= limite
        and abs(saida.quando - saida_prevista) <= limite
    )


def _dia_fechado(
    ctx: Contexto, previsto: int, marcadas: dict[str, Batida], rever: str | None
) -> Resultado:
    entrada, saida = marcadas[K.TIPO_ENTRADA], marcadas[K.TIPO_SAIDA]
    bruto = max(0, _minutos(saida.quando - entrada.quando))
    intervalo = _intervalo(ctx, marcadas, bruto)
    feito = max(0, bruto - intervalo)
    # Feature 376: o desconto presumido (sem o almoço batido) passa a ser dito na tela. A conta é a
    # mesma de `_intervalo`; aqui só se separa o que foi presumido do que foi batido.
    almoco_batido = K.TIPO_ALMOCO_SAIDA in marcadas and K.TIPO_ALMOCO_VOLTA in marcadas
    descontado = 0 if almoco_batido else intervalo
    if entrada.com_evento or saida.com_evento:
        # Regra 4: o dia conta como cumprido; o que passou do horário fica à parte, fora do saldo.
        return Resultado(
            ctx.dia,
            K.DIA_EM_EVENTO,
            previsto,
            previsto,
            0,
            em_evento_min=_em_evento(ctx, entrada, saida, feito),
            rever=rever,
        )
    saldo = feito - previsto
    if _dentro_da_tolerancia(ctx, entrada, saida, saldo):
        saldo = 0
    return Resultado(
        ctx.dia,
        K.DIA_FECHADO,
        previsto,
        feito,
        saldo,
        rever=rever,
        almoco_descontado_min=descontado,
    )


# ── a semana (regra 8) ──────────────────────────────────────────────────────────────────────────


def resumo(resultados: list[Resultado]) -> dict[str, int]:
    """Previsto do período inteiro; feito, saldo e "em evento" só dos dias resolvidos."""
    return {
        "previsto_min": sum(r.previsto_min for r in resultados),
        "feito_min": sum(r.feito_min or 0 for r in resultados),
        "saldo_min": sum(r.saldo_min or 0 for r in resultados),
        "em_evento_min": sum(r.em_evento_min for r in resultados),
    }


def inicio_da_semana(dia: date) -> date:
    """A segunda-feira da semana de ``dia``."""
    return dia - timedelta(days=dia.weekday())


# ── a semana ao vivo (regra 9, FR-016a) ─────────────────────────────────────────────────────────
# O dia de hoje só tem saldo depois da saída. Para a pessoa acompanhar a semana enquanto ainda dá
# para compensar, o dia aberto é projetado: calcula-se como se ela saísse na saída de referência.
# A projeção reusa `calcular_dia`, então tolerância, almoço e dia de evento valem do mesmo jeito.


def saida_de_referencia(ctx: Contexto, agora: datetime) -> datetime | None:
    """A saída com que o dia aberto é projetado: a prevista, ou agora se ela já passou.

    ``None`` quando não há o que projetar: dia sem jornada, sem entrada, já fechado, ou com a pessoa
    em almoço (sem a volta batida não se sabe quanto o intervalo vai durar).
    """
    janela = janela_prevista(ctx)
    marcadas = _por_tipo(ctx.batidas)
    if janela is None or K.TIPO_ENTRADA not in marcadas or K.TIPO_SAIDA in marcadas:
        return None
    if K.TIPO_ALMOCO_SAIDA in marcadas and K.TIPO_ALMOCO_VOLTA not in marcadas:
        return None
    return max(datetime.combine(ctx.dia, janela[1]), agora.replace(second=0, microsecond=0))


def _com_saida(ctx: Contexto, quando: datetime) -> Resultado:
    """O dia como ficaria com a saída batida em ``quando``."""
    batidas = [*ctx.batidas, Batida(K.TIPO_SAIDA, quando)]
    return calcular_dia(replace(ctx, batidas=batidas))


def projetar_hoje(ctx: Contexto, agora: datetime) -> Resultado | None:
    """O dia aberto como se a pessoa saísse na saída de referência; ``None`` sem projeção."""
    referencia = saida_de_referencia(ctx, agora)
    return _com_saida(ctx, referencia) if referencia else None


def saida_para_zerar(ctx: Contexto, agora: datetime, saldo_dos_outros_dias: int) -> datetime | None:
    """A hora de sair hoje que fecha a semana em dia.

    Procura minuto a minuto a partir da saída de referência, pelo próprio cálculo do dia: assim o
    resultado respeita a tolerância e o corte do almoço sem refazer a conta à mão. ``None`` quando
    não há débito, quando o dia não se projeta, ou quando zerar pediria mais que
    ``LIMITE_PARA_ZERAR_MIN`` além da referência (aí a frase da tela diz só quanto falta).
    """
    referencia = saida_de_referencia(ctx, agora)
    if referencia is None:
        return None
    for minutos in range(K.LIMITE_PARA_ZERAR_MIN + 1):
        quando = referencia + timedelta(minutes=minutos)
        if saldo_dos_outros_dias + (_com_saida(ctx, quando).saldo_min or 0) >= 0:
            return quando if minutos else None
    return None
