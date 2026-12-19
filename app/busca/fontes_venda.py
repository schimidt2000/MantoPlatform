"""Fontes do comercial na busca geral (feature 395): orçamentos, pré-contratos e conversas."""

from __future__ import annotations

from typing import Any

from sqlalchemy import and_, extract, literal, nullslast, select
from sqlalchemy.orm import joinedload

from app import db
from app.busca import texto
from app.busca.acesso import Leitor
from app.busca.base import Achados, Fonte, colher, juntar, linha, lista_com_termo
from app.busca.texto import Termo
from app.conversas import constantes as K
from app.conversas.leitura_ops import nome_da_conversa, telefone_legivel
from app.formularios.formularios_ops import tipo_rotulo
from app.models import Client, Conversa, FormResponse, OrcamentoHistory

# ── Orçamentos ────────────────────────────────────────────────────────────────


def _orcamentos(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    condicao = texto.casa(termo, (OrcamentoHistory.client_name, OrcamentoHistory.event_location))
    qualidade = texto.ordem(termo, OrcamentoHistory.client_name)
    achadas, total = colher(
        db.session.query(OrcamentoHistory).filter(condicao),
        qualidade,
        qualidade,
        OrcamentoHistory.created_at.desc(),
        OrcamentoHistory.id.desc(),
        limite=limite,
    )
    return [
        linha(
            "orcamentos",
            a[0].id,
            (a[0].client_name or "").strip() or "Orçamento sem nome",
            href=f"/orcamento/{a[0].id}",
            qualidade=a.qualidade,
            contexto=(a[0].event_location or "").strip(),
            # `event_date` é texto no formato AAAA-MM-DD; o front desenha como dia.
            quando=(a[0].event_date or None),
        )
        for a in achadas
    ], total


ORCAMENTOS = Fonte(
    tipo="orcamentos",
    rotulo="Orçamentos",
    pode=lambda leitor: leitor.ve_orcamentos,
    buscar=_orcamentos,
)

# ── Pré-contratos ─────────────────────────────────────────────────────────────


def _pre_contratos(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    if termo.data:
        dia, mes, ano = termo.data
        condicoes = [
            extract("day", FormResponse.event_date) == dia,
            extract("month", FormResponse.event_date) == mes,
        ]
        if ano is not None:
            condicoes.append(extract("year", FormResponse.event_date) == ano)
        condicao = and_(*condicoes)
        qualidade: Any = literal(texto.IGUAL)
    else:
        condicao = texto.casa(termo, (FormResponse.contact_name,), (FormResponse.contact_phone,))
        qualidade = texto.ordem(termo, FormResponse.contact_name)
    achadas, total = colher(
        db.session.query(FormResponse).filter(condicao),
        qualidade,
        qualidade,
        FormResponse.created_at.desc(),
        FormResponse.id.desc(),
        limite=limite,
    )
    return [
        linha(
            "pre_contratos",
            a[0].id,
            a[0].contact_name,
            href=f"/formularios?resposta={a[0].id}",
            qualidade=a.qualidade,
            contexto=juntar(
                tipo_rotulo(a[0].form_type),
                a[0].contact_phone_display or telefone_legivel(a[0].contact_phone),
            ),
            quando=a[0].event_date.isoformat() if a[0].event_date else None,
        )
        for a in achadas
    ], total


PRE_CONTRATOS = Fonte(
    tipo="pre_contratos",
    rotulo="Pré-contratos",
    pode=lambda leitor: leitor.ve_cliente,
    buscar=_pre_contratos,
    aceita_data=True,
)

# ── Conversas ─────────────────────────────────────────────────────────────────


def _conversas(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    # A conversa aparece na lista pelo nome da ficha quando tem ficha: tem de ser achada por ele.
    nome_da_ficha = (
        select(Client.name)
        .where(Client.id == Conversa.client_id)
        .correlate(Conversa)
        .scalar_subquery()
    )
    condicao = texto.casa(
        termo,
        (Conversa.nome_perfil, Conversa.usuario, nome_da_ficha),
        (Conversa.telefone,),
    )
    qualidade = texto.ordem(termo, Conversa.nome_perfil, nome_da_ficha)
    achadas, total = colher(
        db.session.query(Conversa).options(joinedload(Conversa.cliente)).filter(condicao),
        qualidade,
        qualidade,
        nullslast(Conversa.ultima_mensagem_em.desc()),
        Conversa.id.desc(),
        limite=limite,
    )
    return [_linha_conversa(a[0], a.qualidade) for a in achadas], total


def _linha_conversa(conversa: Conversa, qualidade: int) -> dict[str, Any]:
    if conversa.canal == K.CANAL_INSTAGRAM:
        contato = f"@{conversa.usuario}" if conversa.usuario else None
    else:
        contato = telefone_legivel(conversa.telefone)
    titulo = nome_da_conversa(conversa)
    return linha(
        "conversas",
        conversa.id,
        titulo,
        href=f"/conversas?c={conversa.id}",
        qualidade=qualidade,
        contexto=juntar(
            K.ROTULO_DO_CANAL.get(conversa.canal, conversa.canal),
            contato if contato != titulo else None,
        ),
        quando=(conversa.ultima_mensagem_em.isoformat() if conversa.ultima_mensagem_em else None),
    )


CONVERSAS = Fonte(
    tipo="conversas",
    rotulo="Conversas",
    pode=lambda leitor: leitor.usa_conversas,
    buscar=_conversas,
    ver_todos=lista_com_termo("/conversas", "busca"),
)
