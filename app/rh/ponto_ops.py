"""Bater o ponto, pedir e decidir ajuste, corrigir marcação (feature 363).

Núcleo puro: recebe a pessoa e os dados já lidos do corpo, nunca ``flask.request``. A hora é sempre
a do servidor, em São Paulo (FR-008). Quem decide dentro ou fora do local é este módulo (FR-011):
a recusa por localização ou por horário do evento grava uma ``PontoTentativa`` e levanta
``RhRecusa`` com ``codigo``; a tela mostra o motivo e oferece o pedido de ajuste.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from decimal import Decimal
from typing import Any

from sqlalchemy.exc import IntegrityError

from app import db
from app.models import (
    CalendarEvent,
    EventRole,
    PontoMarcacao,
    PontoPedidoAjuste,
    PontoTentativa,
    SiteSetting,
    User,
)
from app.rh import apuracao, geo, jornada_ops, ponto_calculo, relogio
from app.rh import constantes as K
from app.rh.erros import RhRecusa, campo, nao_encontrado

_ROTULOS = {
    K.TIPO_ENTRADA: "entrada",
    K.TIPO_ALMOCO_SAIDA: "saída para o almoço",
    K.TIPO_ALMOCO_VOLTA: "volta do almoço",
    K.TIPO_SAIDA: "saída",
}


def rotulo(tipo: str) -> str:
    return _ROTULOS.get(tipo, tipo)


# ── consultas de apoio ──────────────────────────────────────────────────────────────────────────


def vivas_do_dia(user_id: int, dia: date) -> list[PontoMarcacao]:
    """As marcações não anuladas do dia, em ordem de hora."""
    return (
        PontoMarcacao.query.filter(
            PontoMarcacao.user_id == user_id,
            PontoMarcacao.dia == dia,
            PontoMarcacao.anulada_em.is_(None),
        )
        .order_by(PontoMarcacao.marcado_em, PontoMarcacao.id)
        .all()
    )


def dia_corrente(user_id: int, agora: datetime) -> date:
    """O dia do ponto a que uma batida de agora pertence: hoje, ou o dia anterior que ficou aberto
    (tem entrada e não tem saída) quando ainda não deu ``VIRADA_DO_DIA_H``."""
    hoje = agora.date()
    if agora.hour >= K.VIRADA_DO_DIA_H:
        return hoje
    ontem = hoje - timedelta(days=1)
    tipos = {m.tipo for m in vivas_do_dia(user_id, ontem)}
    aberto = K.TIPO_ENTRADA in tipos and K.TIPO_SAIDA not in tipos
    return ontem if aberto else hoje


def _filtro_da_escala(talent_id: int):
    """O critério único de "está na escala" (R-7): vaga da pessoa, convite não recusado, evento não
    cancelado, e que não seja ensaio. Recusar o convite não limpa o ``talent_id``, por isso o
    filtro por ``invite_status`` é obrigatório."""
    return (
        EventRole.talent_id == talent_id,
        db.or_(EventRole.invite_status.is_(None), EventRole.invite_status != K.CONVITE_RECUSADO),
        CalendarEvent.cancelled_at.is_(None),
        db.or_(
            CalendarEvent.event_type.is_(None), CalendarEvent.event_type != K.EVENTO_TIPO_ENSAIO
        ),
    )


def eventos_do_dia(user: User, dia: date) -> list[CalendarEvent]:
    """Os eventos que começam em ``dia`` em que a pessoa está na escala. Sem ficha ligada: nenhum."""
    if not user.talent_id:
        return []
    inicio = datetime.combine(dia, time.min)
    return (
        CalendarEvent.query.join(EventRole, EventRole.event_id == CalendarEvent.id)
        .filter(
            *_filtro_da_escala(user.talent_id),
            CalendarEvent.start_at >= inicio,
            CalendarEvent.start_at < inicio + timedelta(days=1),
        )
        .distinct()
        .order_by(CalendarEvent.start_at)
        .all()
    )


def esta_na_escala(user: User, event_id: int) -> bool:
    """True se a pessoa está na escala do evento (mesmo critério da lista do dia)."""
    if not user.talent_id:
        return False
    achou = (
        db.session.query(EventRole.id)
        .join(CalendarEvent, EventRole.event_id == CalendarEvent.id)
        .filter(EventRole.event_id == event_id, *_filtro_da_escala(user.talent_id))
        .first()
    )
    return achou is not None


def fim_do_evento(evento: CalendarEvent) -> datetime:
    """O término do evento; sem hora de término (ou com término antes do início), início + 2 h."""
    if evento.end_at and evento.start_at and evento.end_at > evento.start_at:
        return evento.end_at
    return evento.start_at + timedelta(minutes=K.EVENTO_DURACAO_PADRAO_MIN)


def janela_do_evento(evento: CalendarEvent, tipo: str) -> tuple[datetime, datetime]:
    """De quando até quando a batida no evento é aceita (FR-031)."""
    fim = fim_do_evento(evento)
    if tipo == K.TIPO_ENTRADA:
        return evento.start_at - timedelta(minutes=K.EVENTO_ENTRADA_ANTES_MIN), fim
    return (
        fim - timedelta(minutes=K.EVENTO_SAIDA_ANTES_MIN),
        fim + timedelta(minutes=K.EVENTO_SAIDA_DEPOIS_MIN),
    )


def _configuracao() -> SiteSetting | None:
    return db.session.get(SiteSetting, 1)


def raios() -> tuple[int, int]:
    """``(raio da sede, raio do evento)`` em metros."""
    cfg = _configuracao()
    if cfg is None:
        return K.RAIO_SEDE_PADRAO_M, K.RAIO_EVENTO_PADRAO_M
    return (
        cfg.ponto_raio_sede_m or K.RAIO_SEDE_PADRAO_M,
        cfg.ponto_raio_evento_m or K.RAIO_EVENTO_PADRAO_M,
    )


def sede() -> tuple[Decimal, Decimal] | None:
    """A posição da sede, ou ``None`` enquanto o RH não a definiu."""
    cfg = _configuracao()
    if cfg is None or cfg.ponto_sede_lat is None or cfg.ponto_sede_lng is None:
        return None
    return cfg.ponto_sede_lat, cfg.ponto_sede_lng


def limite_da_justificativa() -> int:
    """Acima de quantos minutos de diferença para o previsto a entrada e a saída pedem o motivo
    (feature 376). O RH define; sem a configuração vale o padrão."""
    cfg = _configuracao()
    if cfg is None or cfg.ponto_justificar_apos_min is None:
        return K.JUSTIFICAR_APOS_PADRAO_MIN
    return cfg.ponto_justificar_apos_min


# ── bater ───────────────────────────────────────────────────────────────────────────────────────


def dar_ciencia(user: User) -> datetime:
    """Guarda que a pessoa leu o aviso de coleta da localização (FR-010). Idempotente. Comita."""
    if user.ponto_ciencia_em is None:
        user.ponto_ciencia_em = relogio.agora()
        db.session.commit()
    return user.ponto_ciencia_em


def _evento_para_bater(user: User, event_id: Any, agora: datetime) -> CalendarEvent:
    """O evento da batida, já conferido (FR-029): existe, não está cancelado, a pessoa está na
    escala e ele começa hoje (ou ontem, de madrugada)."""
    evento = db.session.get(CalendarEvent, event_id) if isinstance(event_id, int) else None
    if evento is None or evento.start_at is None:
        raise nao_encontrado("Evento não encontrado.")
    if evento.cancelled_at is not None:
        raise RhRecusa("Este evento foi cancelado.", status=409, codigo=K.RECUSA_EVENTO_CANCELADO)
    if not esta_na_escala(user, evento.id):
        raise RhRecusa(
            "Você não está na escala deste evento.", status=403, codigo=K.RECUSA_NAO_ESCALADO
        )
    do_dia = [agora.date()]
    if agora.hour < K.VIRADA_DO_DIA_H:
        do_dia.append(agora.date() - timedelta(days=1))
    if evento.start_at.date() not in do_dia:
        raise RhRecusa("Este evento não é de hoje.", status=409, codigo=K.RECUSA_EVENTO_FORA_DO_DIA)
    return evento


def _recusar(
    user: User,
    dia: date,
    tipo: str,
    codigo: str,
    mensagem: str,
    leitura: dict[str, Any],
    evento: CalendarEvent | None,
    **extras: Any,
) -> None:
    """Guarda a tentativa (FR-013), comita e levanta a recusa. A tentativa fica mesmo com a
    batida recusada: é ela que o RH vê ao lado do pedido de ajuste."""
    db.session.add(
        PontoTentativa(
            user_id=user.id,
            dia=dia,
            tentado_em=relogio.agora(),
            tipo=tipo,
            lat=leitura.get("lat"),
            lng=leitura.get("lng"),
            precisao_m=leitura.get("precisao_m"),
            distancia_m=extras.get("distancia_m"),
            event_id=evento.id if evento else None,
            motivo_recusa=codigo,
        )
    )
    db.session.commit()
    raise RhRecusa(mensagem, status=409, codigo=codigo, **extras)


def _ler_posicao(lat: Any, lng: Any, precisao_m: Any) -> dict[str, Any]:
    """Normaliza o que o aparelho mandou. Posição ausente ou fora da faixa vira ``lat``/``lng`` nulos."""
    posicao = geo.posicao_valida(lat, lng)
    try:
        precisao = max(0, round(float(precisao_m))) if precisao_m is not None else None
    except (ValueError, TypeError):
        precisao = None
    return {
        "lat": posicao[0] if posicao else None,
        "lng": posicao[1] if posicao else None,
        "precisao_m": precisao,
    }


def _conferir_horario(
    user: User, dia: date, tipo: str, leitura: dict, evento: CalendarEvent
) -> None:
    agora = relogio.agora()
    de, ate = janela_do_evento(evento, tipo)
    if de <= agora <= ate:
        return
    cedo = agora < de
    if tipo == K.TIPO_SAIDA:
        mensagem = (
            "O evento ainda não terminou."
            if cedo
            else "Já passou o horário de bater a saída deste evento."
        )
    else:
        mensagem = (
            "Ainda é cedo para bater a entrada neste evento." if cedo else "O evento já terminou."
        )
    _recusar(
        user,
        dia,
        tipo,
        K.RECUSA_FORA_DO_HORARIO,
        mensagem,
        leitura,
        evento,
        a_partir_de=de.isoformat(timespec="minutes"),
        ate=ate.isoformat(timespec="minutes"),
    )


def _conferir_local(
    user: User,
    dia: date,
    tipo: str,
    leitura: dict,
    evento: CalendarEvent | None,
    alvo: tuple[Decimal, Decimal],
    raio: int,
) -> int:
    """Aplica, nesta ordem, sem posição → imprecisa → fora do local (R-5). Devolve a distância."""
    onde = "do evento" if evento else "de trabalho"
    if leitura["lat"] is None:
        _recusar(
            user,
            dia,
            tipo,
            K.RECUSA_SEM_LOCALIZACAO,
            "Não foi possível ler a sua localização.",
            leitura,
            evento,
        )
    precisao = leitura["precisao_m"]
    if precisao is not None and precisao > raio:
        _recusar(
            user,
            dia,
            tipo,
            K.RECUSA_IMPRECISA,
            "A localização do aparelho está imprecisa. Tente novamente em um lugar aberto.",
            leitura,
            evento,
            precisao_m=precisao,
            raio_m=raio,
        )
    distancia = geo.distancia_m(leitura["lat"], leitura["lng"], alvo[0], alvo[1])
    if distancia > raio:
        _recusar(
            user,
            dia,
            tipo,
            K.RECUSA_FORA_DO_LOCAL,
            f"Você não está no local {onde}.",
            leitura,
            evento,
            distancia_m=distancia,
            raio_m=raio,
        )
    return distancia


def _alvo(user: User, dia: date, tipo: str, leitura: dict, evento: CalendarEvent | None):
    """O local esperado da batida e o raio: o endereço do evento, ou a sede."""
    raio_sede, raio_evento = raios()
    if evento is None:
        posicao = sede()
        if posicao is None:
            raise RhRecusa(
                "O local de trabalho ainda não foi definido pelo RH.",
                status=409,
                codigo=K.RECUSA_SEDE_NAO_DEFINIDA,
            )
        return posicao, raio_sede
    posicao = geo.posicao_do_evento(evento)
    if posicao is None:
        _recusar(
            user,
            dia,
            tipo,
            K.RECUSA_EVENTO_SEM_LOCAL,
            "Não foi possível conferir o local deste evento pelo endereço.",
            leitura,
            evento,
        )
    return posicao, raio_evento


def _conferir_ordem(tipo: str, vivas: list[PontoMarcacao], evento: CalendarEvent | None) -> None:
    proximas = ponto_calculo.proximas_batidas([m.tipo for m in vivas])
    # A saída no evento vale mesmo sem entrada no dia: o dia fica com a pendência "Falta a entrada".
    saida_no_evento_sem_entrada = evento is not None and tipo == K.TIPO_SAIDA and not vivas
    if tipo in proximas or saida_no_evento_sem_entrada:
        return
    raise RhRecusa(
        f"Não é possível bater a {rotulo(tipo)} agora.",
        status=409,
        codigo=K.RECUSA_ORDEM,
        proximas=proximas,
    )


def _texto_da_justificativa(justificativa: Any) -> str:
    """O motivo enviado, sem espaços nas pontas. Ausente, só com espaços ou que não é texto: vazio."""
    return justificativa.strip() if isinstance(justificativa, str) else ""


def _conferir_justificativa(
    user: User, dia: date, tipo: str, quando: datetime, justificativa: Any
) -> str | None:
    """A regra do motivo da batida fora do horário (feature 376, R-1 e R-2). Devolve o motivo a
    guardar, ou ``None`` quando a batida não precisa dele (o enviado é descartado, FR-007).

    A recusa sai direto, nunca por ``_recusar``: a pessoa está no lugar certo, então não há
    tentativa a guardar (FR-001).
    """
    ctx = apuracao.contexto(apuracao.carregar([user.id], dia, dia), user.id, dia)
    fora = ponto_calculo.fora_do_horario(ctx, tipo, quando, limite_da_justificativa())
    if fora is None:
        return None
    texto = _texto_da_justificativa(justificativa)
    if not texto:
        raise RhRecusa(
            "Informe o motivo da batida fora do horário.",
            status=409,
            codigo=K.RECUSA_JUSTIFICATIVA,
            previsto=fora.previsto.strftime("%H:%M"),
            agora=quando.strftime("%H:%M"),
            diferenca_min=fora.diferenca_min,
            sentido=fora.sentido,
        )
    if len(texto) > K.JUSTIFICATIVA_MAXIMO:
        raise campo("justificativa", f"O motivo pode ter até {K.JUSTIFICATIVA_MAXIMO} caracteres.")
    return texto


def _gravar_batida(
    user: User,
    dia: date,
    tipo: str,
    leitura: dict,
    distancia: int,
    evento: CalendarEvent | None,
    justificativa: str | None = None,
) -> tuple[PontoMarcacao, bool]:
    """Insere a marcação. O índice parcial único é a idempotência (FR-014): o segundo toque esbarra
    na restrição e recebe a marcação que já existe."""
    agora = relogio.agora()
    nova = PontoMarcacao(
        user_id=user.id,
        dia=dia,
        tipo=tipo,
        marcado_em=agora,
        origem=K.ORIGEM_BATIDA,
        lat=leitura["lat"],
        lng=leitura["lng"],
        precisao_m=leitura["precisao_m"],
        distancia_m=distancia,
        event_id=evento.id if evento else None,
        evento_titulo=evento.title if evento else None,
        justificativa=justificativa,
        criado_por=user.id,
        created_at=agora,
    )
    try:
        with db.session.begin_nested():
            db.session.add(nova)
            db.session.flush()
    except IntegrityError:
        db.session.rollback()
        existente = next(m for m in vivas_do_dia(user.id, dia) if m.tipo == tipo)
        return existente, False
    db.session.commit()
    return nova, True


def bater(
    user: User,
    *,
    tipo: Any,
    lat: Any = None,
    lng: Any = None,
    precisao_m: Any = None,
    event_id: Any = None,
    justificativa: Any = None,
) -> tuple[PontoMarcacao, bool]:
    """Bate o ponto de ``user``. Devolve ``(marcação, criada)``; ``criada`` é False no reenvio.

    ``justificativa`` (feature 376) é o motivo da entrada ou da saída na sede além do limite;
    almoço e batida no evento o ignoram, e a batida dentro do limite o descarta.

    Raises:
        RhRecusa: tipo inválido (400), evento inexistente (404), fora da escala (403), motivo com
            mais de ``JUSTIFICATIVA_MAXIMO`` caracteres (400) e as recusas 409 de
            ``app/rh/constantes.py``. As de localização e de horário do evento gravam
            ``PontoTentativa`` antes de levantar; a do motivo não.
    """
    if tipo not in K.TIPOS_DE_BATIDA:
        raise campo("tipo", "Batida inválida.")
    if event_id is not None and tipo not in K.TIPOS_COM_EVENTO:
        raise campo("tipo", "No evento só se bate a entrada ou a saída.")
    agora = relogio.agora()
    evento = _evento_para_bater(user, event_id, agora) if event_id is not None else None
    dia = evento.start_at.date() if evento else dia_corrente(user.id, agora)
    if jornada_ops.previsto_em(jornada_ops.jornada_em(user.id, dia), dia) is None:
        raise RhRecusa(
            "Este dia não está na sua jornada.", status=409, codigo=K.RECUSA_SEM_JORNADA_NO_DIA
        )
    vivas = vivas_do_dia(user.id, dia)
    repetida = next((m for m in vivas if m.tipo == tipo), None)
    if repetida is not None:
        return repetida, False
    _conferir_ordem(tipo, vivas, evento)
    leitura = _ler_posicao(lat, lng, precisao_m)
    if evento is not None:
        _conferir_horario(user, dia, tipo, leitura, evento)
    alvo, raio = _alvo(user, dia, tipo, leitura, evento)
    distancia = _conferir_local(user, dia, tipo, leitura, evento, alvo, raio)
    # O motivo vem depois do local (FR-006): quem está longe recebe a recusa do local, que vira
    # tentativa, e nem chega a ser perguntado. No evento a janela do evento já é a regra.
    motivo = None
    if evento is None and tipo in (K.TIPO_ENTRADA, K.TIPO_SAIDA):
        motivo = _conferir_justificativa(user, dia, tipo, relogio.agora(), justificativa)
    return _gravar_batida(user, dia, tipo, leitura, distancia, evento, motivo)


# ── pedido de ajuste ────────────────────────────────────────────────────────────────────────────


def _evento_do_pedido(pessoa: User, event_id: Any, dia: date, tipo: str) -> CalendarEvent | None:
    """O evento de um pedido ou de um ajuste, com a escala conferida (FR-029 vale também aqui)."""
    if event_id is None:
        return None
    if tipo not in K.TIPOS_COM_EVENTO:
        raise campo("tipo", "No evento só se bate a entrada ou a saída.")
    evento = db.session.get(CalendarEvent, event_id) if isinstance(event_id, int) else None
    if evento is None or evento.start_at is None:
        raise campo("event_id", "Evento não encontrado.")
    if evento.start_at.date() != dia:
        raise campo("event_id", "Este evento não é do dia informado.")
    if evento.cancelled_at is not None:
        raise RhRecusa("Este evento foi cancelado.", status=409, codigo=K.RECUSA_EVENTO_CANCELADO)
    if not esta_na_escala(pessoa, evento.id):
        raise RhRecusa(
            "A pessoa não está na escala deste evento.", status=403, codigo=K.RECUSA_NAO_ESCALADO
        )
    return evento


def _dados_do_ajuste(dia: Any, tipo: Any, hora: Any, motivo: Any, *, limite_atras: bool):
    """Valida o que pedido e ajuste direto têm em comum. Devolve ``(dia, hora, motivo)``."""
    if tipo not in K.TIPOS_DE_BATIDA:
        raise campo("tipo", "Batida inválida.")
    data = dia if isinstance(dia, date) else jornada_ops.data_de(dia)
    hoje = relogio.hoje()
    if data is None or data > hoje:
        raise campo("dia", "Informe um dia que já passou ou o de hoje.")
    if limite_atras and data < hoje - timedelta(days=K.DIAS_PARA_TRAS):
        raise campo("dia", f"O ajuste vale para os últimos {K.DIAS_PARA_TRAS} dias.")
    horario = hora if isinstance(hora, time) else jornada_ops.hora_de(hora)
    if horario is None:
        raise campo("hora", "Informe a hora no formato 10:00.")
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    if not texto:
        raise campo("motivo", "Informe o motivo.")
    return data, horario, texto


def pedir_ajuste(
    user: User, *, dia: Any, tipo: Any, hora: Any, motivo: Any, event_id: Any = None
) -> PontoPedidoAjuste:
    """A pessoa pede o ajuste de uma batida (FR-018). O aviso ao RH nasce na mesma transação. Comita."""
    from app.notificacoes import notificacoes_ops

    data, horario, texto = _dados_do_ajuste(dia, tipo, hora, motivo, limite_atras=True)
    evento = _evento_do_pedido(user, event_id, data, tipo)
    repetido = PontoPedidoAjuste.query.filter_by(
        user_id=user.id, dia=data, tipo=tipo, situacao=K.PEDIDO_A_DECIDIR
    ).first()
    if repetido is not None:
        raise RhRecusa(
            "Você já pediu o ajuste desta batida. Aguarde a resposta do RH.",
            status=409,
            codigo="pedido_repetido",
        )
    pedido = PontoPedidoAjuste(
        user_id=user.id,
        dia=data,
        tipo=tipo,
        hora=horario,
        motivo=texto,
        event_id=evento.id if evento else None,
        evento_titulo=evento.title if evento else None,
        situacao=K.PEDIDO_A_DECIDIR,
        created_at=relogio.agora(),
    )
    db.session.add(pedido)
    db.session.flush()
    notificacoes_ops.notificar_pedido_de_ajuste(pedido, user)
    db.session.commit()
    _avisar_rh_no_celular(pedido, user)
    return pedido


def _avisar_rh_no_celular(pedido: PontoPedidoAjuste, pessoa: User) -> None:
    """Depois do commit, o aviso chega ao celular de quem gere o RH: quem foi barrado na porta
    depende de o RH ver o pedido logo. O push nunca derruba quem chamou (``push_ops.despachar``)."""
    from app.constants import RoleName
    from app.notificacoes import notificacoes_ops
    from app.push import push_ops

    destinos = [u.id for u in notificacoes_ops.resolver_destinatarios((RoleName.SUPERADMIN,))]
    aviso = push_ops.Aviso(
        titulo=f"Ajuste de ponto pedido — {pessoa.name}",
        corpo=f"{pedido.dia:%d/%m} · {rotulo(pedido.tipo)} às {pedido.hora:%H:%M}",
        link="/rh",
        tag=f"ponto-pedido-{pedido.id}",
    )
    push_ops.despachar(destinos, aviso)


def _pedido_travado(pedido_id: int) -> PontoPedidoAjuste | None:
    """Trava a linha e relê (docs/00 §6, item 26): dois cliques do RH não criam dois ajustes."""
    return (
        PontoPedidoAjuste.query.filter(PontoPedidoAjuste.id == pedido_id)
        .with_for_update()
        .populate_existing()
        .first()
    )


def cancelar_pedido(user: User, pedido_id: int) -> PontoPedidoAjuste:
    """A pessoa desiste do próprio pedido enquanto o RH não decidiu. Comita."""
    pedido = _pedido_travado(pedido_id)
    if pedido is None or pedido.user_id != user.id:
        raise nao_encontrado("Pedido não encontrado.")
    if pedido.situacao != K.PEDIDO_A_DECIDIR:
        raise RhRecusa("Este pedido já foi decidido.", status=409, codigo="ja_decidido")
    pedido.situacao = K.PEDIDO_CANCELADO
    db.session.commit()
    return pedido


def _instante(pessoa_id: int, dia: date, tipo: str, hora: time) -> datetime:
    """A hora informada no dia do ponto. Hora menor que a da entrada daquele dia é do dia seguinte:
    a saída depois da meia-noite pertence ao dia da entrada."""
    quando = datetime.combine(dia, hora)
    if tipo == K.TIPO_ENTRADA:
        return quando
    entrada = next((m for m in vivas_do_dia(pessoa_id, dia) if m.tipo == K.TIPO_ENTRADA), None)
    if entrada is not None and quando < entrada.marcado_em:
        return quando + timedelta(days=1)
    return quando


def _lancar_ajuste(
    pessoa_id: int,
    dia: date,
    tipo: str,
    hora: time,
    motivo: str,
    autor_id: int,
    *,
    pedido: PontoPedidoAjuste | None = None,
    evento: CalendarEvent | None = None,
) -> PontoMarcacao:
    """Cria a marcação de ajuste. Havendo marcação viva do mesmo tipo, anula a antiga e aponta para
    ela: correção nunca apaga (FR-020). Não comita."""
    agora = relogio.agora()
    antiga = next((m for m in vivas_do_dia(pessoa_id, dia) if m.tipo == tipo), None)
    if antiga is not None:
        antiga.anulada_em, antiga.anulada_por = agora, autor_id
        antiga.anulada_motivo = "Substituída por ajuste."
        # O índice parcial único só deixa entrar a nova depois que a antiga deixou de ser viva.
        db.session.flush()
    nova = PontoMarcacao(
        user_id=pessoa_id,
        dia=dia,
        tipo=tipo,
        marcado_em=_instante(pessoa_id, dia, tipo, hora),
        origem=K.ORIGEM_AJUSTE,
        event_id=evento.id if evento else None,
        evento_titulo=evento.title if evento else None,
        pedido_id=pedido.id if pedido else None,
        substitui_id=antiga.id if antiga else None,
        motivo=motivo,
        criado_por=autor_id,
        created_at=agora,
    )
    db.session.add(nova)
    db.session.flush()
    return nova


def decidir_pedido(
    pedido_id: int, *, aceitar: bool, motivo: Any, autor: User
) -> tuple[PontoPedidoAjuste, PontoMarcacao | None]:
    """O RH aceita ou recusa o pedido (FR-020). Aceito, nasce a marcação de ajuste. Comita."""
    from app.notificacoes import notificacoes_ops

    pedido = _pedido_travado(pedido_id)
    if pedido is None:
        raise nao_encontrado("Pedido não encontrado.")
    if pedido.situacao != K.PEDIDO_A_DECIDIR:
        raise RhRecusa("Este pedido já foi decidido.", status=409, codigo="ja_decidido")
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    marcacao = None
    if aceitar:
        evento = _evento_do_pedido(pedido.user, pedido.event_id, pedido.dia, pedido.tipo)
        marcacao = _lancar_ajuste(
            pedido.user_id,
            pedido.dia,
            pedido.tipo,
            pedido.hora,
            pedido.motivo,
            autor.id,
            pedido=pedido,
            evento=evento,
        )
    elif not texto:
        raise campo("motivo", "Informe o motivo da recusa.")
    pedido.situacao = K.PEDIDO_ACEITO if aceitar else K.PEDIDO_RECUSADO
    pedido.decidido_por, pedido.decidido_em = autor.id, relogio.agora()
    pedido.motivo_recusa = None if aceitar else texto
    notificacoes_ops.notificar_ajuste_decidido(pedido, autor)
    db.session.commit()
    return pedido, marcacao


# ── correções do RH ─────────────────────────────────────────────────────────────────────────────


def lancar_marcacao(
    pessoa: User, *, dia: Any, tipo: Any, hora: Any, motivo: Any, autor: User, event_id: Any = None
) -> PontoMarcacao:
    """O RH lança ou corrige uma marcação direto, com motivo (FR-020). Comita."""
    data, horario, texto = _dados_do_ajuste(dia, tipo, hora, motivo, limite_atras=False)
    evento = _evento_do_pedido(pessoa, event_id, data, tipo)
    marcacao = _lancar_ajuste(pessoa.id, data, tipo, horario, texto, autor.id, evento=evento)
    db.session.commit()
    return marcacao


def anular(marcacao_id: int, *, motivo: Any, autor: User) -> PontoMarcacao:
    """O RH anula uma marcação, com motivo. O registro fica (FR-020). Comita."""
    marcacao = (
        PontoMarcacao.query.filter(PontoMarcacao.id == marcacao_id)
        .with_for_update()
        .populate_existing()
        .first()
    )
    if marcacao is None:
        raise nao_encontrado("Marcação não encontrada.")
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    if not texto:
        raise campo("motivo", "Informe o motivo.")
    if marcacao.anulada_em is not None:
        raise RhRecusa("Esta marcação já foi anulada.", status=409, codigo="ja_anulada")
    marcacao.anulada_em, marcacao.anulada_por = relogio.agora(), autor.id
    marcacao.anulada_motivo = texto
    db.session.commit()
    return marcacao


def marcar_revista(marcacao_id: int, *, autor: User) -> PontoMarcacao:
    """O RH viu a batida que pedia revisão; ela sai das pendências. Idempotente. Comita."""
    marcacao = db.session.get(PontoMarcacao, marcacao_id)
    if marcacao is None:
        raise nao_encontrado("Marcação não encontrada.")
    if marcacao.revista_em is None:
        marcacao.revista_em, marcacao.revista_por = relogio.agora(), autor.id
        db.session.commit()
    return marcacao
