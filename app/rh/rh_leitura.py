"""Montagem das leituras do ponto e do RH (feature 363).

"Meu ponto", o ponto de uma pessoa visto pelo RH, a equipe e a lista de pendências. Tudo é
calculado na hora a partir do que ``apuracao.carregar`` lê (uma consulta por tabela): não existe
coluna de saldo nem de pendência para envelhecer.
"""

from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime, timedelta
from typing import Any

from app import db
from app.models import (
    Ausencia,
    CalendarEvent,
    EventRole,
    JornadaTrabalho,
    PontoMarcacao,
    PontoPedidoAjuste,
    PontoTentativa,
    SalaryHistory,
    SiteSetting,
    Talent,
    User,
)
from app.rh import (
    apuracao,
    ausencia_ops,
    ferias_ops,
    geo,
    jornada_ops,
    lembrete_ops,
    ponto_calculo,
    ponto_ops,
    relogio,
)
from app.rh import constantes as K
from app.rh.apuracao import Periodo
from app.rh.ponto_calculo import Resultado
from app.utils import strip_accents_lower, unaccent_lower_sql

_COBERTURAS = (K.DIA_FERIAS, K.DIA_AUSENCIA, K.DIA_SEM_EXPEDIENTE)


# ── serializers ─────────────────────────────────────────────────────────────────────────────────


def _hhmm(quando: datetime | None) -> str | None:
    return quando.strftime("%H:%M") if quando else None


def serializar_marcacao(m: PontoMarcacao, *, para_o_rh: bool = False) -> dict[str, Any]:
    """A marcação como a tela mostra. A posição lida não sai: basta a distância, e só para o RH."""
    dados: dict[str, Any] = {
        "id": m.id,
        "tipo": m.tipo,
        "hora": _hhmm(m.marcado_em),
        "dia_seguinte": m.marcado_em.date() > m.dia,
        "origem": m.origem,
        "evento": (
            {"id": m.event_id, "titulo": m.evento_titulo} if m.event_id or m.evento_titulo else None
        ),
        "ajuste": {"motivo": m.motivo} if m.origem == K.ORIGEM_AJUSTE else None,
        # Feature 376: o motivo da batida fora do horário. Só a própria pessoa e o RH leem estas
        # leituras (FR-010).
        "justificativa": m.justificativa,
    }
    if para_o_rh:
        dados["distancia_m"] = m.distancia_m
        dados["precisao_m"] = m.precisao_m
        dados["revista"] = m.revista_em is not None
        dados["anulada"] = (
            {"em": m.anulada_em.isoformat(timespec="minutes"), "motivo": m.anulada_motivo}
            if m.anulada_em
            else None
        )
    return dados


def serializar_pedido(p: PontoPedidoAjuste) -> dict[str, Any]:
    return {
        "id": p.id,
        "dia": p.dia.isoformat(),
        "tipo": p.tipo,
        "hora": p.hora.strftime("%H:%M"),
        "motivo": p.motivo,
        "evento": {"id": p.event_id, "titulo": p.evento_titulo}
        if p.event_id or p.evento_titulo
        else None,
        "situacao": p.situacao,
        "motivo_recusa": p.motivo_recusa,
        "criado_em": p.created_at.isoformat(timespec="minutes"),
    }


def serializar_tentativa(t: PontoTentativa) -> dict[str, Any]:
    return {
        "hora": _hhmm(t.tentado_em),
        "tipo": t.tipo,
        "motivo_recusa": t.motivo_recusa,
        "distancia_m": t.distancia_m,
        "precisao_m": t.precisao_m,
    }


def _pendencias_do_dia(r: Resultado) -> list[str]:
    itens = [f"falta_{r.falta}"] if r.falta else []
    if r.falta_pendente:
        itens.append(K.PENDENCIA_DIA_SEM_BATIDA)
    return itens


def _ausencia_do_dia(periodo: Periodo, user_id: int, dia: date) -> Ausencia | None:
    """A ausência que mais importa mostrar no dia: a aceita, depois a que aguarda, depois a recusada."""
    ordem = {K.AUSENCIA_ACEITA: 0, K.AUSENCIA_A_DECIDIR: 1, K.AUSENCIA_RECUSADA: 2}
    candidatas = sorted(
        periodo.ausencias_do_dia(user_id, dia), key=lambda a: ordem.get(a.situacao, 9)
    )
    return candidatas[0] if candidatas else None


def serializar_dia(
    periodo: Periodo, user_id: int, r: Resultado, *, para_o_rh: bool = False
) -> dict[str, Any]:
    ausencia = _ausencia_do_dia(periodo, user_id, r.dia)
    feriado = periodo.sem_expediente.get(r.dia)
    return {
        "dia": r.dia.isoformat(),
        "situacao": r.situacao,
        "previsto_min": r.previsto_min,
        "feito_min": r.feito_min,
        "saldo_min": r.saldo_min,
        "em_evento_min": r.em_evento_min,
        "marcacoes": [
            serializar_marcacao(m, para_o_rh=para_o_rh) for m in periodo.vivas(user_id, r.dia)
        ],
        "pendencias": _pendencias_do_dia(r),
        "ausencia_id": ausencia.id if ausencia else None,
        "ausencia_tipo": ausencia.tipo if ausencia else None,
        "ausencia_situacao": ausencia.situacao if ausencia else None,
        "falta_descontada": r.falta_descontada,
        "sem_expediente": feriado.nome if feriado else None,
        "almoco_descontado_min": r.almoco_descontado_min,
    }


# ── o mês e a semana ────────────────────────────────────────────────────────────────────────────


def mes_de(ref: str | None, hoje: date) -> tuple[date, date]:
    """Primeiro e último dia do mês ``AAAA-MM``; referência ausente ou inválida = o mês corrente."""
    try:
        ano, mes = (int(parte) for parte in str(ref or "").split("-")[:2])
        primeiro = date(ano, mes, 1)
    except (ValueError, TypeError):
        primeiro = hoje.replace(day=1)
    proximo = (primeiro.replace(day=28) + timedelta(days=4)).replace(day=1)
    return primeiro, proximo - timedelta(days=1)


def _dia_da_semana(r: Resultado) -> dict[str, Any]:
    """Um dia no resumo da semana: só o que a conta precisa (as batidas ficam no mês)."""
    return {
        "dia": r.dia.isoformat(),
        "situacao": r.situacao,
        "previsto_min": r.previsto_min,
        "feito_min": r.feito_min,
        "saldo_min": r.saldo_min,
        "em_evento_min": r.em_evento_min,
        "pendencias": _pendencias_do_dia(r),
    }


def _semana_ao_vivo(periodo: Periodo, user_id: int, dia: date, saldo: int) -> dict[str, Any]:
    """O dia aberto projetado e a hora de saída que zera a semana (FR-016a).

    ``saldo`` é o dos dias já resolvidos. Sem projeção (dia fechado, sem entrada, em almoço), o
    saldo projetado é o próprio saldo.
    """
    agora = relogio.agora()
    ctx = apuracao.contexto(periodo, user_id, dia)
    referencia = ponto_calculo.saida_de_referencia(ctx, agora)
    projetado = ponto_calculo.projetar_hoje(ctx, agora)
    if referencia is None or projetado is None:
        return {"hoje_projetado": None, "saldo_projetado_min": saldo, "saida_para_zerar": None}
    de_hoje = projetado.saldo_min or 0
    para_zerar = ponto_calculo.saida_para_zerar(ctx, agora, saldo)
    return {
        "hoje_projetado": {
            "dia": dia.isoformat(),
            "saida": _hhmm(referencia),
            "saldo_min": de_hoje,
        },
        "saldo_projetado_min": saldo + de_hoje,
        "saida_para_zerar": _hhmm(para_zerar),
    }


def _semana(periodo: Periodo, user_id: int, dia: date) -> dict[str, Any]:
    """A semana de ``dia`` (segunda a domingo): os totais, cada dia e a projeção do dia aberto."""
    inicio = ponto_calculo.inicio_da_semana(dia)
    dias = apuracao.apurar(periodo, user_id, inicio, inicio + timedelta(days=6))
    totais = ponto_calculo.resumo(dias)
    return {
        "inicio": inicio.isoformat(),
        **totais,
        "dias": [_dia_da_semana(r) for r in dias],
        **_semana_ao_vivo(periodo, user_id, dia, totais["saldo_min"]),
    }


def _carregar_mes(user_id: int, mes_ref: str | None, dia_atual: date) -> tuple[Periodo, date, date]:
    """Lê de uma vez o mês pedido, a semana corrente e a véspera (evento que virou a madrugada)."""
    primeiro, ultimo = mes_de(mes_ref, dia_atual)
    semana = ponto_calculo.inicio_da_semana(dia_atual)
    inicio = min(primeiro, semana, dia_atual - timedelta(days=1))
    fim = max(ultimo, semana + timedelta(days=6), dia_atual + timedelta(days=1))
    return apuracao.carregar([user_id], inicio, fim), primeiro, ultimo


# ── hoje ────────────────────────────────────────────────────────────────────────────────────────


def _situacao_de_hoje(
    periodo: Periodo, user_id: int, dia: date, *, para_o_rh: bool = False
) -> tuple[str, list[str]]:
    """``(situação, próximas batidas)`` do dia corrente da pessoa.

    No dia eventual ainda sem batida (363b) a pessoa segue podendo bater a entrada; para o RH esse
    dia é "sem jornada hoje", porque ninguém está devendo batida.
    """
    previsto = jornada_ops.previsto_em(periodo.jornada(user_id, dia), dia)
    if previsto is None:
        return K.HOJE_SEM_JORNADA, []
    tipos = [m.tipo for m in periodo.vivas(user_id, dia)]
    situacao = ponto_calculo.situacao_de_hoje(tipos)
    if situacao == K.HOJE_FALTA_ENTRADA:
        coberto = apuracao.apurar_dia(periodo, user_id, dia).situacao
        if coberto in _COBERTURAS:
            situacao = coberto
        elif previsto.eventual and para_o_rh:
            situacao = K.HOJE_SEM_JORNADA
    return situacao, ponto_calculo.proximas_batidas(tipos)


def _batidas_no_evento(
    periodo: Periodo, user_id: int, evento: CalendarEvent, agora: datetime
) -> list[str]:
    """O que o horário do evento e a ordem do dia permitem bater agora nele."""
    dia = evento.start_at.date()
    if jornada_ops.previsto_em(periodo.jornada(user_id, dia), dia) is None:
        return []
    vivas = periodo.vivas(user_id, dia)
    proximas = ponto_calculo.proximas_batidas([m.tipo for m in vivas])
    permitidas = []
    for tipo in K.TIPOS_COM_EVENTO:
        de, ate = ponto_ops.janela_do_evento(evento, tipo)
        na_ordem = tipo in proximas or (tipo == K.TIPO_SAIDA and not vivas)
        if de <= agora <= ate and na_ordem:
            permitidas.append(tipo)
    return permitidas


def _eventos_de_hoje(user: User, periodo: Periodo, agora: datetime) -> list[dict[str, Any]]:
    """Os eventos do dia em que a pessoa está na escala (e os de ontem, de madrugada)."""
    dias = [agora.date()]
    if agora.hour < K.VIRADA_DO_DIA_H:
        dias.insert(0, agora.date() - timedelta(days=1))
    eventos = [e for dia in dias for e in ponto_ops.eventos_do_dia(user, dia)]
    saida = [
        {
            "id": e.id,
            "titulo": e.title,
            "dia": e.start_at.date().isoformat(),
            "inicio": _hhmm(e.start_at),
            "fim": _hhmm(ponto_ops.fim_do_evento(e)),
            "endereco": e.location,
            "local_conferivel": geo.posicao_do_evento(e) is not None,
            "batidas": _batidas_no_evento(periodo, user.id, e, agora),
        }
        for e in eventos
    ]
    # A consulta ao mapa fica guardada (`evento_posicoes`): é o único efeito desta leitura.
    db.session.commit()
    return saida


def _hoje(user: User, periodo: Periodo, dia: date, agora: datetime) -> dict[str, Any]:
    situacao, proximas = _situacao_de_hoje(periodo, user.id, dia)
    previsto = jornada_ops.previsto_em(periodo.jornada(user.id, dia), dia)
    bloco: dict[str, Any] = {
        "dia": dia.isoformat(),
        "situacao": situacao,
        "proximas": proximas,
        "previsto": (
            {
                "entrada": jornada_ops.hhmm(previsto.entrada),
                "saida": jornada_ops.hhmm(previsto.saida),
                "intervalo_min": previsto.intervalo_min,
                "eventual": previsto.eventual,
            }
            if previsto
            else None
        ),
        "marcacoes": [serializar_marcacao(m) for m in periodo.vivas(user.id, dia)],
    }
    if user.talent_id:
        bloco["eventos"] = _eventos_de_hoje(user, periodo, agora)
    return bloco


# ── a pessoa ────────────────────────────────────────────────────────────────────────────────────


def _pedidos_recentes(user_id: int, hoje: date) -> list[PontoPedidoAjuste]:
    desde = hoje - timedelta(days=K.JANELA_PENDENCIAS_DIAS)
    return (
        PontoPedidoAjuste.query.filter(
            PontoPedidoAjuste.user_id == user_id, PontoPedidoAjuste.dia >= desde
        )
        .order_by(PontoPedidoAjuste.created_at.desc())
        .all()
    )


def meu_ponto(user: User, mes_ref: str | None = None) -> dict[str, Any]:
    """Tudo o que a tela "Meu ponto" mostra (``contracts/api.md``)."""
    agora = relogio.agora()
    dia = ponto_ops.dia_corrente(user.id, agora)
    periodo, primeiro, ultimo = _carregar_mes(user.id, mes_ref, dia)
    dados: dict[str, Any] = {
        "ciencia_em": (
            user.ponto_ciencia_em.isoformat(timespec="minutes") if user.ponto_ciencia_em else None
        ),
        "sede_definida": ponto_ops.sede() is not None,
        "hoje": _hoje(user, periodo, dia, agora),
        "semana": _semana(periodo, user.id, dia),
        "mes": {
            "ref": primeiro.strftime("%Y-%m"),
            "dias": [
                serializar_dia(periodo, user.id, r)
                for r in apuracao.apurar(periodo, user.id, primeiro, ultimo)
            ],
        },
        "pedidos": [serializar_pedido(p) for p in _pedidos_recentes(user.id, agora.date())],
        "lembretes": {"ligado": lembrete_ops.ligado(user)},
    }
    ferias = ferias_ops.resumo(user)
    if ferias is not None:
        dados["ferias"] = ferias
    return dados


def eventos_para_ajuste(user: User, dia_texto: str | None) -> list[dict[str, Any]]:
    """Os eventos de ``dia`` em que a pessoa está na escala, para o pedido de ajuste vincular um
    deles. Dia ausente, inválido ou futuro: lista vazia."""
    dia = jornada_ops.data_de(dia_texto)
    if dia is None or dia > relogio.hoje():
        return []
    return [
        {
            "id": e.id,
            "titulo": e.title,
            "inicio": _hhmm(e.start_at),
            "fim": _hhmm(ponto_ops.fim_do_evento(e)),
        }
        for e in ponto_ops.eventos_do_dia(user, dia)
    ]


def hoje_de(user: User) -> dict[str, Any]:
    """Só o bloco ``hoje``, devolvido junto com a batida para a tela se atualizar sem outra ida."""
    agora = relogio.agora()
    dia = ponto_ops.dia_corrente(user.id, agora)
    periodo = apuracao.carregar([user.id], dia - timedelta(days=1), dia + timedelta(days=1))
    return _hoje(user, periodo, dia, agora)


# ── o RH: uma pessoa ────────────────────────────────────────────────────────────────────────────


def _foto_e_nome(talento: Talent | None) -> dict[str, Any] | None:
    if talento is None:
        return None
    return {
        "id": talento.id,
        "nome": talento.artistic_name or talento.full_name,
        "foto": talento.photo_face_path,
    }


def fichas_sugeridas(pessoa: User) -> list[dict[str, Any]]:
    """Fichas de artista que parecem ser da mesma pessoa: mesmo e-mail ou mesmo nome, sem
    diferença de maiúscula ou acento. É sugestão; quem liga é o RH."""
    criterios = [unaccent_lower_sql(Talent.full_name) == strip_accents_lower(pessoa.name)]
    if pessoa.email:
        criterios.append(db.func.lower(Talent.email_contact) == pessoa.email.lower())
    ligadas = db.session.query(User.talent_id).filter(
        User.talent_id.isnot(None), User.id != pessoa.id
    )
    achadas = (
        Talent.query.filter(db.or_(*criterios), Talent.id.notin_(ligadas))
        .order_by(Talent.full_name)
        .limit(5)
        .all()
    )
    return [_foto_e_nome(t) for t in achadas]


def _admissao_sugerida(user_id: int) -> str | None:
    """A data do primeiro salário registrado: o mais perto que o sistema tem da admissão."""
    primeira = (
        db.session.query(db.func.min(SalaryHistory.start_date)).filter_by(user_id=user_id).scalar()
    )
    return primeira.isoformat() if primeira else None


def _cabecalho(pessoa: User) -> dict[str, Any]:
    return {
        "id": pessoa.id,
        "nome": pessoa.name,
        "email": pessoa.email,
        "foto": pessoa.profile_photo,
        "tem_acesso": bool(pessoa.has_access and pessoa.is_active),
    }


def pessoa_detalhe(pessoa: User) -> dict[str, Any]:
    """O cadastro de RH de uma pessoa: jornadas, ficha de artista e regra de férias."""
    jornadas = jornada_ops.jornadas_de([pessoa.id])[pessoa.id]
    ficha = db.session.get(Talent, pessoa.talent_id) if pessoa.talent_id else None
    return {
        "pessoa": _cabecalho(pessoa),
        "jornadas": [jornada_ops.serializar(j) for j in jornadas],
        "ficha": _foto_e_nome(ficha),
        "fichas_sugeridas": [] if ficha else fichas_sugeridas(pessoa),
        "admitido_em": pessoa.admitido_em.isoformat() if pessoa.admitido_em else None,
        "admissao_sugerida": _admissao_sugerida(pessoa.id),
        "ferias_dias_por_ano": pessoa.ferias_dias_por_ano,
    }


def _tentativas(
    user_ids: list[int], inicio: date, fim: date
) -> dict[tuple[int, date], list[PontoTentativa]]:
    por_dia: dict[tuple[int, date], list[PontoTentativa]] = defaultdict(list)
    if not user_ids:
        return por_dia
    for t in (
        PontoTentativa.query.filter(
            PontoTentativa.user_id.in_(user_ids),
            PontoTentativa.dia >= inicio,
            PontoTentativa.dia <= fim,
        )
        .order_by(PontoTentativa.tentado_em)
        .all()
    ):
        por_dia[(t.user_id, t.dia)].append(t)
    return por_dia


def _anuladas(user_id: int, inicio: date, fim: date) -> dict[date, list[PontoMarcacao]]:
    por_dia: dict[date, list[PontoMarcacao]] = defaultdict(list)
    for m in (
        PontoMarcacao.query.filter(
            PontoMarcacao.user_id == user_id,
            PontoMarcacao.dia >= inicio,
            PontoMarcacao.dia <= fim,
            PontoMarcacao.anulada_em.isnot(None),
        )
        .order_by(PontoMarcacao.marcado_em)
        .all()
    ):
        por_dia[m.dia].append(m)
    return por_dia


def ponto_da_pessoa(pessoa: User, mes_ref: str | None = None) -> dict[str, Any]:
    """O mês de uma pessoa visto pelo RH: os dias, as tentativas recusadas e as marcações anuladas."""
    hoje = relogio.hoje()
    periodo, primeiro, ultimo = _carregar_mes(pessoa.id, mes_ref, hoje)
    tentativas = _tentativas([pessoa.id], primeiro, ultimo)
    anuladas = _anuladas(pessoa.id, primeiro, ultimo)
    rever = _a_rever(periodo, [pessoa])
    dias = []
    for r in apuracao.apurar(periodo, pessoa.id, primeiro, ultimo):
        dia = serializar_dia(periodo, pessoa.id, r, para_o_rh=True)
        dia["tentativas"] = [
            serializar_tentativa(t) for t in tentativas.get((pessoa.id, r.dia), [])
        ]
        dia["anuladas"] = [serializar_marcacao(m, para_o_rh=True) for m in anuladas.get(r.dia, [])]
        dia["rever"] = rever.get((pessoa.id, r.dia))
        dias.append(dia)
    mes = apuracao.apurar(periodo, pessoa.id, primeiro, ultimo)
    return {
        "pessoa": _cabecalho(pessoa),
        "semana": _semana(periodo, pessoa.id, hoje),
        "mes": {"ref": primeiro.strftime("%Y-%m"), "dias": dias, **ponto_calculo.resumo(mes)},
    }


# ── o RH: pendências ────────────────────────────────────────────────────────────────────────────


def _pessoas_com_jornada(inicio: date, fim: date) -> list[User]:
    ids = db.session.query(JornadaTrabalho.user_id).filter(
        JornadaTrabalho.inicio_em <= fim,
        db.or_(JornadaTrabalho.fim_em.is_(None), JornadaTrabalho.fim_em >= inicio),
    )
    return User.query.filter(User.id.in_(ids)).order_by(User.name).all()


def _escalas_validas(
    marcacoes: list[PontoMarcacao], pessoas: dict[int, User]
) -> set[tuple[int, int]]:
    """Os pares ``(evento, ficha)`` que continuam na escala, pelo critério único do R-7."""
    eventos = {m.event_id for m in marcacoes if m.event_id}
    fichas = {p.talent_id for p in pessoas.values() if p.talent_id}
    if not eventos or not fichas:
        return set()
    linhas = (
        db.session.query(EventRole.event_id, EventRole.talent_id)
        .join(CalendarEvent, EventRole.event_id == CalendarEvent.id)
        .filter(
            EventRole.event_id.in_(eventos),
            EventRole.talent_id.in_(fichas),
            db.or_(
                EventRole.invite_status.is_(None), EventRole.invite_status != K.CONVITE_RECUSADO
            ),
            CalendarEvent.cancelled_at.is_(None),
        )
        .all()
    )
    return {(evento, ficha) for evento, ficha in linhas}


def _motivo_do_evento(
    m: PontoMarcacao, pessoa: User, cancelados: set[int], validas: set
) -> str | None:
    if m.event_id is None:
        # O evento foi excluído depois da batida: resta o título copiado.
        return K.REVER_EVENTO_CANCELADO if m.evento_titulo else None
    if m.event_id in cancelados:
        return K.REVER_EVENTO_CANCELADO
    if (m.event_id, pessoa.talent_id) not in validas:
        return K.REVER_FORA_DA_ESCALA
    return None


def _justificativa_de(periodo: Periodo, m: PontoMarcacao) -> dict[str, Any]:
    """O motivo de uma batida, com a diferença para o previsto calculada agora (feature 376, R-4).

    A conta é a crua, sem o limite: se o RH mudou o limite depois, a diferença dita continua sendo
    a da batida. Sem previsto no dia (jornada alterada), ``previsto``, ``diferenca_min`` e
    ``sentido`` vêm nulos.
    """
    ctx = apuracao.contexto(periodo, m.user_id, m.dia)
    comparada = ponto_calculo.comparar_com_previsto(ctx, m.tipo, m.marcado_em)
    return {
        "marcacao_id": m.id,
        "tipo": m.tipo,
        "hora": _hhmm(m.marcado_em),
        "texto": m.justificativa,
        "previsto": _hhmm(comparada.previsto) if comparada else None,
        "diferenca_min": comparada.diferenca_min if comparada else None,
        "sentido": comparada.sentido if comparada else None,
    }


def _a_rever(periodo: Periodo, pessoas: list[User]) -> dict[tuple[int, date], dict[str, Any]]:
    """As batidas que pedem revisão do RH e ainda não foram vistas, por pessoa e dia (FR-034):
    evento cancelado, pessoa fora da escala, batida em dia coberto ou, desde a 376, batida com
    motivo de fora do horário.

    O motivo de evento ou de cobertura vem na frente do ``fora_do_horario``: é o que pede decisão.
    A lista ``justificativas`` acompanha o item sempre que alguma batida do dia trouxer motivo.
    """
    por_id = {p.id: p for p in pessoas}
    pendentes = [
        m
        for (uid, _), lista in periodo.marcacoes.items()
        if uid in por_id
        for m in lista
        if m.revista_em is None
    ]
    com_evento = [m for m in pendentes if m.event_id]
    ids = {m.event_id for m in com_evento}
    cancelados = (
        {
            e.id
            for e in CalendarEvent.query.filter(CalendarEvent.id.in_(ids)).all()
            if e.cancelled_at
        }
        if ids
        else set()
    )
    validas = _escalas_validas(com_evento, por_id)
    achados: dict[tuple[int, date], dict[str, Any]] = {}
    for m in pendentes:
        motivo = _motivo_do_evento(m, por_id[m.user_id], cancelados, validas)
        motivo = motivo or apuracao.apurar_dia(periodo, m.user_id, m.dia).rever
        if motivo is None and m.justificativa:
            motivo = K.REVER_FORA_DO_HORARIO
        if motivo is None:
            continue
        item = achados.setdefault((m.user_id, m.dia), {"motivo": motivo, "marcacao_ids": []})
        if item["motivo"] == K.REVER_FORA_DO_HORARIO and motivo != K.REVER_FORA_DO_HORARIO:
            item["motivo"] = motivo
        item["marcacao_ids"].append(m.id)
        if m.justificativa:
            item.setdefault("justificativas", []).append(_justificativa_de(periodo, m))
    return achados


def _pendencias_dos_dias(
    periodo: Periodo, pessoas: list[User], inicio: date, ontem: date
) -> list[dict]:
    itens: list[dict[str, Any]] = []
    for pessoa in pessoas:
        quem = {"id": pessoa.id, "nome": pessoa.name}
        for r in apuracao.apurar(periodo, pessoa.id, inicio, ontem):
            if r.falta_pendente:
                itens.append(
                    {
                        "tipo": K.PENDENCIA_DIA_SEM_BATIDA,
                        "pessoa": quem,
                        "dia": r.dia.isoformat(),
                        "previsto_min": r.previsto_min,
                    }
                )
            if r.falta:
                itens.append(
                    {
                        "tipo": K.PENDENCIA_DIA_INCOMPLETO,
                        "pessoa": quem,
                        "dia": r.dia.isoformat(),
                        "falta": r.falta,
                    }
                )
    for (uid, dia), achado in _a_rever(periodo, pessoas).items():
        pessoa = next(p for p in pessoas if p.id == uid)
        itens.append(
            {
                "tipo": K.PENDENCIA_BATIDA_A_REVER,
                "pessoa": {"id": uid, "nome": pessoa.name},
                "dia": dia.isoformat(),
                "marcacao_id": achado["marcacao_ids"][0],
                "marcacao_ids": achado["marcacao_ids"],
                "motivo": achado["motivo"],
                **(
                    {"justificativas": achado["justificativas"]}
                    if "justificativas" in achado
                    else {}
                ),
            }
        )
    return sorted(itens, key=lambda i: i["dia"], reverse=True)


def _pedidos_a_decidir() -> list[dict[str, Any]]:
    pedidos = (
        PontoPedidoAjuste.query.filter_by(situacao=K.PEDIDO_A_DECIDIR)
        .order_by(PontoPedidoAjuste.created_at)
        .all()
    )
    if not pedidos:
        return []
    dias = [p.dia for p in pedidos]
    tentativas = _tentativas(list({p.user_id for p in pedidos}), min(dias), max(dias))
    return [
        {
            "tipo": K.PENDENCIA_PEDIDO,
            "pessoa": {"id": p.user_id, "nome": p.user.name if p.user else ""},
            "dia": p.dia.isoformat(),
            "pedido": serializar_pedido(p),
            "tentativas": [serializar_tentativa(t) for t in tentativas.get((p.user_id, p.dia), [])],
        }
        for p in pedidos
    ]


def _ausencias_a_decidir() -> list[dict[str, Any]]:
    ausencias = (
        Ausencia.query.filter_by(situacao=K.AUSENCIA_A_DECIDIR).order_by(Ausencia.created_at).all()
    )
    return [
        {
            "tipo": K.PENDENCIA_AUSENCIA,
            "pessoa": {"id": a.user_id, "nome": a.user.name if a.user else ""},
            "dia": a.inicio.isoformat(),
            "ausencia": ausencia_ops.serializar(a),
        }
        for a in ausencias
    ]


def pendencias() -> list[dict[str, Any]]:
    """Só o que pede decisão do RH: pedidos e ausências primeiro (os mais antigos na frente),
    depois os dias dos últimos ``JANELA_PENDENCIAS_DIAS``, do mais recente ao mais antigo."""
    hoje = relogio.hoje()
    inicio, ontem = hoje - timedelta(days=K.JANELA_PENDENCIAS_DIAS), hoje - timedelta(days=1)
    pessoas = _pessoas_com_jornada(inicio, ontem)
    periodo = apuracao.carregar([p.id for p in pessoas], inicio, ontem)
    return [
        *_pedidos_a_decidir(),
        *_ausencias_a_decidir(),
        *_pendencias_dos_dias(periodo, pessoas, inicio, ontem),
    ]


# ── o RH: equipe e painel ───────────────────────────────────────────────────────────────────────


def _da_equipe() -> list[User]:
    """Quem tem salário vigente ou alguma jornada: é a lista de quem o RH acompanha."""
    com_salario = db.session.query(SalaryHistory.user_id).filter(SalaryHistory.end_date.is_(None))
    com_jornada = db.session.query(JornadaTrabalho.user_id)
    return (
        User.query.filter(db.or_(User.id.in_(com_salario), User.id.in_(com_jornada)))
        .order_by(User.name)
        .all()
    )


def _saldos_de_ferias(pessoas: list[User], periodo: Periodo, hoje: date) -> dict[int, int | None]:
    return {
        p.id: (
            ferias_ops.saldo_de(p, periodo.ferias.get(p.id, []), hoje)["saldo"]
            if ferias_ops.tem_regra(p)
            else None
        )
        for p in pessoas
    }


def _proxima_jornada(jornadas: list[JornadaTrabalho], hoje: date) -> JornadaTrabalho | None:
    """A jornada que começa depois de hoje, a mais próxima."""
    futuras = [j for j in jornadas if j.inicio_em > hoje]
    return min(futuras, key=lambda j: j.inicio_em) if futuras else None


def equipe() -> list[dict[str, Any]]:
    """A equipe para o RH: jornada, ficha de artista, saldo de férias, pendências e o dia de hoje."""
    hoje = relogio.hoje()
    pessoas = _da_equipe()
    periodo = apuracao.carregar([p.id for p in pessoas], hoje, hoje)
    fichas = {
        t.id: t
        for t in Talent.query.filter(
            Talent.id.in_([p.talent_id for p in pessoas if p.talent_id])
        ).all()
    }
    por_pessoa: dict[int, int] = defaultdict(int)
    for item in pendencias():
        por_pessoa[item["pessoa"]["id"]] += 1
    saldos = _saldos_de_ferias(pessoas, periodo, hoje)
    saida = []
    for p in pessoas:
        vigente = periodo.jornada(p.id, hoje)
        # Sem jornada valendo hoje, mostra a que começa depois (363b): o cadastro feito com data
        # futura não pode parecer que não foi feito.
        proxima = None if vigente else _proxima_jornada(periodo.jornadas.get(p.id, []), hoje)
        mostrada = vigente or proxima
        saida.append(
            {
                **_cabecalho(p),
                "jornada": (
                    {
                        "resumo": jornada_ops.resumo(mostrada.dias),
                        "carga_semanal_min": jornada_ops.carga_semanal_min(mostrada.dias),
                        "comeca_em": proxima.inicio_em.isoformat() if proxima else None,
                    }
                    if mostrada
                    else None
                ),
                "ficha": _foto_e_nome(fichas.get(p.talent_id)),
                "ferias_saldo": saldos[p.id],
                "pendencias": por_pessoa.get(p.id, 0),
                "hoje": (
                    _situacao_de_hoje(periodo, p.id, hoje, para_o_rh=True)[0] if vigente else None
                ),
            }
        )
    return saida


def regras() -> dict[str, Any]:
    """As regras do ponto que o RH define (feature 376): acima de quantos minutos a batida pede o
    motivo e a hora do lembrete do almoço."""
    return {
        "justificar_apos_min": ponto_ops.limite_da_justificativa(),
        "lembrete_almoco": jornada_ops.hhmm(lembrete_ops.hora_do_almoco()),
    }


def painel(pode_gerir_usuarios: bool) -> dict[str, Any]:
    """O topo da tela do RH: a sede, as regras do ponto e quantas pendências há."""
    cfg = db.session.get(SiteSetting, 1)
    raio_sede, raio_evento = ponto_ops.raios()
    posicao = ponto_ops.sede()
    return {
        "can_manage_users": pode_gerir_usuarios,
        "sede": {
            "definida": posicao is not None,
            "lat": float(posicao[0]) if posicao else None,
            "lng": float(posicao[1]) if posicao else None,
            "raio_sede_m": raio_sede,
            "raio_evento_m": raio_evento,
            "endereco": cfg.manto_address if cfg else None,
        },
        "regras": regras(),
        "pendencias_total": len(pendencias()),
    }
