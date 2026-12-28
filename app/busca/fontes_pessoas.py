"""Fontes de gente da busca geral (feature 395): clientes, talentos e usuários."""

from __future__ import annotations

from typing import Any

from sqlalchemy import case

from app import db
from app.busca import texto
from app.busca.acesso import Leitor
from app.busca.base import Achados, Fonte, colher, juntar, linha, lista_com_termo
from app.busca.texto import Termo
from app.conversas.leitura_ops import telefone_legivel
from app.models import Client, Talent, User

# ── Clientes ──────────────────────────────────────────────────────────────────


def _clientes(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    condicao = texto.casa(
        termo,
        (Client.name, Client.email, Client.company),
        (Client.phone, Client.cpf, Client.cnpj),
    )
    qualidade = texto.ordem(termo, Client.name)
    achadas, total = colher(
        db.session.query(Client).filter(condicao),
        qualidade,
        qualidade,
        Client.name.asc(),
        Client.id.asc(),
        limite=limite,
    )
    return [_linha_cliente(a[0], a.qualidade, termo) for a in achadas], total


def _linha_cliente(cliente: Client, qualidade: int, termo: Termo) -> dict[str, Any]:
    pelo_nome = texto.contem(termo, cliente.name) or texto.contem_digitos(termo, cliente.phone)
    pelo_email = not pelo_nome and texto.contem(termo, cliente.email)
    motivo = None
    if not pelo_nome and not pelo_email:
        # Diz por onde casou sem mostrar o documento: a linha nunca traz CPF nem CNPJ.
        if texto.contem_digitos(termo, cliente.cpf):
            motivo = "pelo CPF"
        elif texto.contem_digitos(termo, cliente.cnpj):
            motivo = "pelo CNPJ"
        elif texto.contem(termo, cliente.company):
            motivo = "pela empresa"
    return linha(
        "clientes",
        cliente.id,
        cliente.name,
        href=f"/clientes/{cliente.id}",
        qualidade=qualidade,
        contexto=juntar(
            cliente.phone_display or telefone_legivel(cliente.phone),
            cliente.email if pelo_email else cliente.company,
        ),
        forma="redonda",
        motivo=motivo,
    )


CLIENTES = Fonte(
    tipo="clientes",
    rotulo="Clientes",
    pode=lambda leitor: leitor.ve_cliente,
    buscar=_clientes,
    ver_todos=lista_com_termo("/clientes"),
)

# ── Talentos ──────────────────────────────────────────────────────────────────


def _talentos(termo: Termo, leitor: Leitor, limite: int) -> Achados:
    digitaveis = [Talent.phone]
    if leitor.ve_cpf_do_talento:
        digitaveis.append(Talent.cpf)
    condicao = texto.casa(termo, (Talent.full_name, Talent.artistic_name), digitaveis)
    qualidade = texto.ordem(termo, Talent.full_name, Talent.artistic_name)
    achadas, total = colher(
        db.session.query(Talent).filter(condicao),
        qualidade,
        case((Talent.status == "active", 0), else_=1),
        qualidade,
        Talent.full_name.asc(),
        Talent.id.asc(),
        limite=limite,
    )
    return [_linha_talento(a[0], a.qualidade, termo, leitor) for a in achadas], total


def _linha_talento(talento: Talent, qualidade: int, termo: Termo, leitor: Leitor) -> dict[str, Any]:
    artistico = (talento.artistic_name or "").strip()
    pelo_cpf = (
        leitor.ve_cpf_do_talento
        and texto.contem_digitos(termo, talento.cpf)
        and not texto.contem_digitos(termo, talento.phone)
        and not texto.contem(termo, talento.full_name)
        and not texto.contem(termo, artistico)
    )
    return linha(
        "talentos",
        talento.id,
        talento.full_name,
        href=f"/talents/{talento.id}",
        qualidade=qualidade,
        contexto=artistico if artistico and artistico != talento.full_name else "",
        selos=[] if talento.status == "active" else ["Pendente"],
        forma="redonda",
        foto=talento.photo_face_path,
        motivo="pelo CPF" if pelo_cpf else None,
    )


TALENTOS = Fonte(
    tipo="talentos",
    rotulo="Talentos",
    pode=lambda leitor: leitor.interno,
    buscar=_talentos,
    ver_todos=lista_com_termo("/talents"),
)

# ── Usuários ──────────────────────────────────────────────────────────────────


def _usuarios(termo: Termo, _leitor: Leitor, limite: int) -> Achados:
    condicao = texto.casa(termo, (User.name, User.email))
    qualidade = texto.ordem(termo, User.name)
    achadas, total = colher(
        db.session.query(User).filter(condicao),
        qualidade,
        case((User.is_active.is_(True), 0), else_=1),
        qualidade,
        User.name.asc(),
        User.id.asc(),
        limite=limite,
    )
    return [
        linha(
            "usuarios",
            a[0].id,
            a[0].name,
            href=f"/admin/usuarios/{a[0].id}",
            qualidade=a.qualidade,
            contexto=a[0].email or "",
            selos=[] if a[0].is_active else ["Inativo"],
            forma="redonda",
        )
        for a in achadas
    ], total


USUARIOS = Fonte(
    tipo="usuarios",
    rotulo="Usuários",
    pode=lambda leitor: leitor.ve_usuarios,
    buscar=_usuarios,
)
