"""Fonte Eventos da busca geral (feature 395).

Todo logado encontra evento por título, local, número e data. Pelo nome ou telefone da cliente, só
quem vê cliente: para os outros essas colunas não entram na consulta, então digitar o telefone de
uma cliente não revela qual é a festa dela.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import and_, case, extract, func, literal, or_, select, union
from sqlalchemy.orm import selectinload

from app import db
from app.busca import texto
from app.busca.acesso import Leitor
from app.busca.base import Achados, Fonte, colher, juntar, linha, lista_com_termo
from app.busca.texto import Termo
from app.calendar.aviso_grupo_ops import local_legivel
from app.constants import now_sp
from app.models import CalendarEvent, Client, EventClient


def _das_clientes() -> Any:
    """Uma linha por evento com o nome e o telefone de todas as clientes dele, juntos.

    O vínculo tem dois caminhos (feature 100): ``event_clients`` e o ``client_id`` do evento. É uma
    tabela derivada, juntada uma vez só: como subconsulta por evento, a busca de quem vê cliente
    varria a base de clientes inteira a cada evento e passava de um segundo.
    """
    vinculos = union(
        select(EventClient.event_id.label("event_id"), EventClient.client_id.label("client_id")),
        select(CalendarEvent.id, CalendarEvent.client_id).where(
            CalendarEvent.client_id.isnot(None)
        ),
    ).subquery("vinculos")
    return (
        select(
            vinculos.c.event_id,
            func.string_agg(func.coalesce(Client.name, ""), " ").label("nomes"),
            func.string_agg(func.coalesce(Client.phone, ""), " ").label("telefones"),
        )
        .join(Client, Client.id == vinculos.c.client_id)
        .group_by(vinculos.c.event_id)
        .subquery("das_clientes")
    )


def _nomes_das_clientes(evento: CalendarEvent) -> list[str]:
    vistos: dict[int, str] = {}
    for vinculo in sorted(evento.event_clients, key=lambda v: v.id):
        if vinculo.client is not None:
            vistos.setdefault(vinculo.client.id, vinculo.client.name)
    if evento.client is not None:
        vistos.setdefault(evento.client.id, evento.client.name)
    return [nome for nome in vistos.values() if nome]


def _buscar(termo: Termo, leitor: Leitor, limite: int) -> Achados:
    ordem: list[Any] = []
    consulta = db.session.query(CalendarEvent)
    if termo.data:
        dia, mes, ano = termo.data
        condicoes = [
            extract("day", CalendarEvent.start_at) == dia,
            extract("month", CalendarEvent.start_at) == mes,
        ]
        if ano is not None:
            condicoes.append(extract("year", CalendarEvent.start_at) == ano)
        condicao = and_(*condicoes)
        qualidade: Any = literal(texto.IGUAL)
    else:
        textos = [CalendarEvent.title, CalendarEvent.location]
        digitaveis = []
        if leitor.ve_cliente:
            # Só aqui o nome e o telefone da cliente entram na consulta: para quem não vê cliente
            # a tabela nem é juntada, e o telefone dela não revela qual é a festa.
            das_clientes = _das_clientes()
            consulta = consulta.outerjoin(das_clientes, das_clientes.c.event_id == CalendarEvent.id)
            textos.append(das_clientes.c.nomes)
            digitaveis.append(das_clientes.c.telefones)
        condicao = texto.casa(termo, textos, digitaveis)
        qualidade = texto.ordem(termo, CalendarEvent.title)
        if termo.numero is not None:
            e_o_numero = CalendarEvent.id == termo.numero
            # Com o "#" é só o evento daquele número; sem ele, "1574" também pode ser um trecho
            # do título ou do telefone.
            condicao = e_o_numero if termo.so_evento else or_(e_o_numero, condicao)
            qualidade = case((e_o_numero, texto.NUMERO_EXATO), else_=qualidade)
            ordem.append(case((e_o_numero, 0), else_=1))

    hoje = now_sp().replace(hour=0, minute=0, second=0, microsecond=0)
    # Com cinco lugares por grupo, o cancelado não tira o lugar de um evento de pé. Depois a
    # qualidade, e no empate o próximo mais perto de hoje antes do passado mais recente.
    ordem += [
        case((CalendarEvent.cancelled_at.is_(None), 0), else_=1),
        qualidade,
        case((CalendarEvent.start_at >= hoje, 0), else_=1),
        func.abs(extract("epoch", CalendarEvent.start_at - hoje)),
        CalendarEvent.id.desc(),
    ]
    consulta = consulta.filter(condicao)
    if leitor.ve_cliente:
        consulta = consulta.options(
            selectinload(CalendarEvent.event_clients).selectinload(EventClient.client),
            selectinload(CalendarEvent.client),
        )
    achadas, total = colher(consulta, qualidade, *ordem, limite=limite)
    return [_linha(a[0], a.qualidade, leitor) for a in achadas], total


def _linha(evento: CalendarEvent, qualidade: int, leitor: Leitor) -> dict[str, Any]:
    cliente = None
    if leitor.ve_cliente:
        nomes = _nomes_das_clientes(evento)
        if nomes:
            cliente = nomes[0] if len(nomes) == 1 else f"{nomes[0]} e mais {len(nomes) - 1}"
    return linha(
        "eventos",
        evento.id,
        (evento.title or "").strip() or "Evento sem título",
        href=f"/events/{evento.id}",
        qualidade=qualidade,
        contexto=juntar(local_legivel(evento.location), cliente),
        quando=evento.start_at.isoformat() if evento.start_at else None,
        numero=f"#{evento.id}",
        selos=["Cancelado"] if evento.cancelled_at else [],
    )


EVENTOS = Fonte(
    tipo="eventos",
    rotulo="Eventos",
    pode=lambda _leitor: True,
    buscar=_buscar,
    ver_todos=lista_com_termo("/agenda"),
    aceita_data=True,
    tem_numero=True,
)
