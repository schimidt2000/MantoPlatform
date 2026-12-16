"""Lembretes do ponto no celular (feature 376).

O celular avisa a hora de bater: entrada, almoço, volta do almoço e saída. Um lembrete de cada tipo
por dia, no máximo, e nunca com mais de ``K.LEMBRETE_JANELA_MIN`` de atraso. A entrega é o Web Push da
feature 332 (``app/push``), com o público ``PUBLICO_PONTO``.

Núcleo puro: recebe a pessoa e os dados já lidos, nunca ``flask.request``. ``devidos`` não toca o
banco; ``ciclo`` é a passada da rotina de minuto (``app/__init__.py::_start_ponto_lembretes``).
"""

from __future__ import annotations

import logging
from collections.abc import Iterable
from datetime import date, datetime, time, timedelta

from sqlalchemy.dialects.postgresql import insert as pg_insert

from app import db
from app.models import (
    AppAparelho,
    JornadaTrabalho,
    PontoLembrete,
    PushAssinatura,
    SiteSetting,
    User,
)
from app.push import push_ops
from app.push.constantes import PUBLICO_PONTO, URGENCIA_MENSAGEM
from app.rh import apuracao, ponto_calculo, ponto_ops, relogio
from app.rh import constantes as K
from app.rh.ponto_calculo import Contexto

logger = logging.getLogger(__name__)

# Textos da research R-10 (Princípio XV, app interno). A notificação leva só o horário previsto da
# própria pessoa (FR-018): nada de nome, evento ou saldo na tela bloqueada.
_TITULOS = {
    K.LEMBRETE_ENTRADA: "Hora de bater o ponto",
    K.LEMBRETE_ALMOCO: "Vai almoçar?",
    K.LEMBRETE_ALMOCO_VOLTA: "Voltou do almoço?",
    K.LEMBRETE_SAIDA: "Hora de bater a saída",
}
_CORPOS_FIXOS = {
    K.LEMBRETE_ALMOCO: "Bata a saída para o almoço antes de sair.",
    K.LEMBRETE_ALMOCO_VOLTA: "Bata a volta do almoço.",
}
_CORPOS_COM_HORA = {
    K.LEMBRETE_ENTRADA: "Sua entrada está prevista para as {hora}.",
    K.LEMBRETE_SAIDA: "Sua saída está prevista para as {hora}.",
}
# Só por garantia: o ciclo sempre passa o previsto da entrada e da saída.
_CORPOS_SEM_HORA = {
    K.LEMBRETE_ENTRADA: "Bata a entrada.",
    K.LEMBRETE_SAIDA: "Bata a saída.",
}


def hora_do_almoco() -> time:
    """O horário único em que o celular lembra do almoço; o RH define na configuração."""
    cfg = db.session.get(SiteSetting, 1)
    if cfg is None or cfg.ponto_lembrete_almoco is None:
        return K.LEMBRETE_ALMOCO_PADRAO
    return cfg.ponto_lembrete_almoco


def ligado(user: User) -> bool:
    """A pessoa quer os lembretes do ponto. Só tem efeito com aparelho registrado."""
    return bool(user.ponto_lembretes)


def ligar(user: User, valor: bool) -> bool:
    """Grava a preferência da pessoa e devolve o valor gravado.

    Não toca nos aparelhos: quem atende as Conversas segue recebendo os avisos de lá.
    """
    user.ponto_lembretes = bool(valor)
    db.session.commit()
    return bool(user.ponto_lembretes)


# ── o que é devido (função pura, research R-6) ──────────────────────────────────────────────────


def _coberto(ctx: Contexto) -> bool:
    """Férias, dia sem expediente ou ausência aceita de dia inteiro: o dia não cobra batida, então
    não se lembra de nada (FR-013). Mesmo critério de ``ponto_calculo._cobertura``."""
    return (
        ctx.em_ferias
        or ctx.sem_expediente
        or any(a.aceita and a.dia_inteiro for a in ctx.ausencias)
    )


def _no_minuto(quando: datetime) -> datetime:
    return quando.replace(second=0, microsecond=0)


Devido = tuple[str, datetime]  # (tipo do lembrete, hora em que ficou devido)


def _de_entrada(ctx: Contexto, janela: tuple[time, time]) -> Devido | None:
    # Dia "Nem toda semana" sem batida é folga, não falta; lembrar seria cobrar.
    if ctx.batidas or ctx.previsto.eventual:
        return None
    return K.LEMBRETE_ENTRADA, datetime.combine(ctx.dia, janela[0])


def _de_almoco(
    ctx: Contexto, situacao: str, tipos: list[str], janela: tuple[time, time], hora_almoco: time
) -> Devido | None:
    # O horário do RH só vale se cai no expediente previsto do dia; quem entra às 13h não recebe
    # "Vai almoçar?" ao meio-dia.
    entrada, saida = janela
    if (
        situacao == K.HOJE_EM_EXPEDIENTE
        and ctx.previsto.intervalo_min > 0
        and K.TIPO_ALMOCO_SAIDA not in tipos
        and entrada <= hora_almoco < saida
    ):
        return K.LEMBRETE_ALMOCO, datetime.combine(ctx.dia, hora_almoco)
    return None


def _de_volta(ctx: Contexto, situacao: str) -> Devido | None:
    # Conta da saída para o almoço batida, não do horário do lembrete.
    intervalo = ctx.previsto.intervalo_min
    if situacao != K.HOJE_EM_ALMOCO or intervalo <= 0:
        return None
    saiu = next(b.quando for b in ctx.batidas if b.tipo == K.TIPO_ALMOCO_SAIDA)
    return K.LEMBRETE_ALMOCO_VOLTA, _no_minuto(saiu) + timedelta(minutes=intervalo)


def _de_saida(ctx: Contexto, situacao: str, janela: tuple[time, time]) -> Devido | None:
    # Só em expediente. Em almoço falta a volta antes, e o lembrete de saída confundiria.
    if situacao != K.HOJE_EM_EXPEDIENTE:
        return None
    return K.LEMBRETE_SAIDA, datetime.combine(ctx.dia, janela[1])


def _lembretes_do_dia(ctx: Contexto, *, hora_almoco: time) -> list[Devido]:
    """Os lembretes que o dia comporta, pelas batidas de agora, com a hora de cada um, na ordem
    entrada, almoço, volta, saída. Ainda sem olhar a janela de 20 minutos."""
    if ctx.previsto is None or _coberto(ctx):
        return []
    janela = ponto_calculo.janela_prevista(ctx)
    if janela is None:
        return []
    tipos = [b.tipo for b in ctx.batidas]
    situacao = ponto_calculo.situacao_de_hoje(tipos)
    possiveis = (
        _de_entrada(ctx, janela),
        _de_almoco(ctx, situacao, tipos, janela, hora_almoco),
        _de_volta(ctx, situacao),
        _de_saida(ctx, situacao, janela),
    )
    return [p for p in possiveis if p is not None]


def _devidos_com_hora(
    ctx: Contexto, agora: datetime, *, hora_almoco: time, janela_min: int
) -> list[Devido]:
    """Os lembretes devidos em ``agora`` com a hora em que cada um ficou devido."""
    prazo = timedelta(minutes=janela_min)
    return [
        (tipo, em)
        for tipo, em in _lembretes_do_dia(ctx, hora_almoco=hora_almoco)
        if em <= agora < em + prazo
    ]


def devidos(
    ctx: Contexto,
    agora: datetime,
    *,
    hora_almoco: time,
    janela_min: int = K.LEMBRETE_JANELA_MIN,
) -> list[str]:
    """Os tipos de lembrete (``K.LEMBRETE_*``) devidos em ``agora`` para o dia de ``ctx``.

    Pura (research R-6). Devido agora = ``devido_em <= agora < devido_em + janela_min``: passado o
    prazo, o lembrete é descartado (FR-014). Não conhece a agenda: o corte "dia com evento na
    escala" do lembrete de saída é do ``ciclo``.
    """
    return [
        tipo
        for tipo, _ in _devidos_com_hora(ctx, agora, hora_almoco=hora_almoco, janela_min=janela_min)
    ]


# ── o aviso (research R-10) ─────────────────────────────────────────────────────────────────────


def aviso_do_lembrete(tipo: str, dia: date, previsto: datetime | None) -> push_ops.Aviso:
    """O aviso de um lembrete: tocar abre "Meu ponto" (FR-017).

    A tag é por pessoa, tipo e dia: um lembrete repetido por engano substitui o anterior no celular
    em vez de empilhar. O prazo no serviço de avisos é o da janela (FR-014): celular desligado não
    recebe "Hora de bater o ponto" à tarde.
    """
    if tipo in _CORPOS_FIXOS:
        corpo = _CORPOS_FIXOS[tipo]
    elif previsto is not None:
        corpo = _CORPOS_COM_HORA[tipo].format(hora=previsto.strftime("%H:%M"))
    else:
        corpo = _CORPOS_SEM_HORA[tipo]
    return push_ops.Aviso(
        titulo=_TITULOS[tipo],
        corpo=corpo,
        link="/ponto",
        tag=f"ponto-{tipo}-{dia.isoformat()}",
        publico=PUBLICO_PONTO,
        ttl_s=K.LEMBRETE_TTL_S,
        # Urgência alta: com a normal, o celular em economia de bateria pode segurar o aviso além
        # do prazo de 20 minutos, e o serviço de avisos o descarta sem entregar.
        urgencia=URGENCIA_MENSAGEM,
    )


# ── a passada da rotina (research R-7) ──────────────────────────────────────────────────────────


def _candidatos(dia: date, user_ids: Iterable[int] | None) -> list[User]:
    """Quem pode receber lembrete hoje, numa consulta: ativo, com acesso, com jornada vigente no
    dia, com os lembretes ligados e com pelo menos um aparelho registrado: assinatura de navegador
    ou aparelho do aplicativo com avisos ligados (386)."""
    jornada_vigente = (
        db.session.query(JornadaTrabalho.id)
        .filter(
            JornadaTrabalho.user_id == User.id,
            JornadaTrabalho.inicio_em <= dia,
            db.or_(JornadaTrabalho.fim_em.is_(None), JornadaTrabalho.fim_em >= dia),
        )
        .exists()
    )
    com_aparelho = db.session.query(PushAssinatura.id).filter(PushAssinatura.user_id == User.id)
    com_app = db.session.query(AppAparelho.id).filter(
        AppAparelho.user_id == User.id,
        AppAparelho.revogado_em.is_(None),
        AppAparelho.aviso_token.isnot(None),
    )
    consulta = User.query.filter(
        User.is_active.is_(True),
        User.has_access.is_(True),
        User.ponto_lembretes.is_(True),
        jornada_vigente,
        db.or_(com_aparelho.exists(), com_app.exists()),
    )
    if user_ids is not None:
        ids = [int(uid) for uid in user_ids]
        if not ids:
            return []
        consulta = consulta.filter(User.id.in_(ids))
    return consulta.order_by(User.id).all()


def _reservar(user_id: int, dia: date, tipo: str) -> bool:
    """Grava a linha que trava o lembrete. True só para quem inseriu: os três processos do
    gunicorn rodam a mesma passada, e a restrição única decide quem manda (FR-015)."""
    inserido = db.session.execute(
        pg_insert(PontoLembrete)
        .values(user_id=user_id, dia=dia, tipo=tipo, enviado_em=relogio.agora())
        .on_conflict_do_nothing(constraint="uq_ponto_lembretes_pessoa_dia_tipo")
        .returning(PontoLembrete.id)
    ).scalar_one_or_none()
    return inserido is not None


def ciclo(agora: datetime | None = None, *, user_ids: Iterable[int] | None = None) -> int:
    """Uma passada: reserva e manda entregar os lembretes devidos agora. Devolve quantos mandou.

    - Sem push (sem chaves ou travado no local), sai com 0 sem tocar o banco (FR-020).
    - Sem ninguém a lembrar (nenhuma pessoa com jornada, lembretes ligados e aparelho), custa uma
      consulta.
    - A reserva é comitada ANTES da entrega: lembrete reservado cujo envio falha se perde, como todo
      aviso da 332; o contrário (entregar e não reservar) mandaria em dobro.
    - Uma chamada a ``push_ops.despachar_varios`` por passada: a 332 não quer uma thread por aviso.
    - Erro com uma pessoa é registrado e a passada segue com as outras (FR-019).

    ``user_ids`` restringe a passada a essas pessoas (o verify roda contra um espelho da produção,
    com jornadas e aparelhos reais).
    """
    if push_ops.parado():
        return 0
    agora = agora or relogio.agora()
    dia = agora.date()
    candidatos = _candidatos(dia, user_ids)
    if not candidatos:
        return 0
    lotes = _reservar_todos(_calcular_todos(candidatos, dia, agora), dia)
    if lotes:
        push_ops.despachar_varios(lotes)
    return len(lotes)


def _sem_saida_em_dia_de_evento(user: User, dia: date, devido: list[Devido]) -> list[Devido]:
    # Na escala de um evento do dia, a saída é batida no evento, na hora do evento: o lembrete da
    # saída prevista da jornada só atrapalharia (FR-013). A agenda só é lida quando a saída é devida.
    if any(t == K.LEMBRETE_SAIDA for t, _ in devido) and ponto_ops.eventos_do_dia(user, dia):
        return [(t, em) for t, em in devido if t != K.LEMBRETE_SAIDA]
    return devido


def _calcular_todos(
    candidatos: list[User], dia: date, agora: datetime
) -> list[tuple[int, list[Devido]]]:
    """Fase 1, só leitura: o que é devido a cada um. Roda inteira antes de qualquer commit, porque
    o commit expira os objetos já carregados e cada leitura depois dele voltaria ao banco."""
    periodo = apuracao.carregar([u.id for u in candidatos], dia, dia)
    hora_almoco = hora_do_almoco()
    a_reservar: list[tuple[int, list[Devido]]] = []
    for user in candidatos:
        try:
            ctx = apuracao.contexto(periodo, user.id, dia)
            devido = _devidos_com_hora(
                ctx, agora, hora_almoco=hora_almoco, janela_min=K.LEMBRETE_JANELA_MIN
            )
            devido = _sem_saida_em_dia_de_evento(user, dia, devido)
            if devido:
                a_reservar.append((user.id, devido))
        except Exception:  # noqa: BLE001 — uma pessoa com dado ruim não para os lembretes das outras
            db.session.rollback()
            logger.exception("[ponto-lembretes] falha ao calcular os lembretes de %s", user.id)
    return a_reservar


def _reservar_todos(a_reservar: list[tuple[int, list[Devido]]], dia: date) -> list[push_ops.Lote]:
    """Fase 2: reserva e commit por pessoa; só quem inseriu entra no lote."""
    lotes: list[push_ops.Lote] = []
    for user_id, devido in a_reservar:
        try:
            meus = [
                ([user_id], aviso_do_lembrete(tipo, dia, em))
                for tipo, em in devido
                if _reservar(user_id, dia, tipo)
            ]
            db.session.commit()
        except Exception:  # noqa: BLE001 — idem: segue com as outras pessoas
            db.session.rollback()
            logger.exception("[ponto-lembretes] falha ao reservar os lembretes de %s", user_id)
            continue
        lotes.extend(meus)
    return lotes
