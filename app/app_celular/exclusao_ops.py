"""Exclusão de conta: o pedido, o bloqueio imediato e a conclusão pelo Superadmin (feature 386).

As duas lojas reprovam aplicativo que cria conta e não deixa excluir. O artista pede pelo Portal (com
a senha) e perde o acesso na hora; alguém da equipe pede pelo Sistema e continua entrando até o
Superadmin concluir, porque a conta é da empresa; quem já desinstalou o app pede pela página pública.

O pedido da página pública nunca bloqueia nem se liga sozinho a uma ficha: qualquer um pode digitar o
CPF de outra pessoa. Ele fica só com a identificação até o Superadmin conferir e ligar.

O que a conclusão apaga e o que guarda está em ``specs/386-app-celular/data-model.md`` §5 e nas listas
deste módulo. É premissa da decisão b do dono, ainda sem o parecer do contador ou do advogado.

Núcleo puro: não conhece ``flask.request``. Quem valida RBAC é ``app.api.conta_exclusao_write``.
"""

from __future__ import annotations

import logging
import re
from datetime import timedelta
from typing import Any

from sqlalchemy import func, text

from app import db
from app.app_celular import aparelho_ops
from app.app_celular import constantes as K
from app.conversas.relogio import agora_utc
from app.models import PedidoDeExclusao, Talent, TalentMedia, User
from app.utils import audit

logger = logging.getLogger(__name__)

ORIGEM_APP = "app"
ORIGEM_PAGINA = "pagina"
ABERTO = "aberto"
CONCLUIDO = "concluido"
RECUSADO = "recusado"
STATUS_DO_ARTISTA_EXCLUIDO = "excluido"
MOTIVO_MAXIMO = 300

_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# O que sai da ficha do artista na conclusão (data-model §5). Ficam: nome, CPF, estrangeiro, as chaves
# Pix (o que a Manto ainda deve continua sendo pago), o aceite dos termos, a origem e as datas.
_CAMPOS_DO_ARTISTA_APAGADOS = (
    "artistic_name",
    "phone",
    "email_contact",
    "email_verified_at",
    "email_verify_token",
    "email_verify_sent_at",
    "birth_date",
    "languages",
    "race",
    "tags",
    "skills",
    "height_cm",
    "clothing_size_top",
    "clothing_size_bottom",
    "shoe_size",
    "passport_status",
    "passport_visa_text",
    "has_visa",
    "rg",
    "photo_face_path",
    "photo_full_path",
    "cnh_file_path",
    "cnh_expiration",
    "car_model",
    "car_brand",
    "car_year",
    "car_plate",
    "gender",
    "doc_photo_path",
    "worked_before",
    "how_found_us",
    "notes",
    "warning_level",
    "password_hash",
    "password_reset_token",
    "password_reset_expires",
)
_ARQUIVOS_DO_ARTISTA = ("photo_face_path", "photo_full_path", "cnh_file_path", "doc_photo_path")

TEXTO_SENHA_ERRADA = "Senha incorreta."
TEXTO_IDENTIFICACAO = "Informe um CPF ou um e-mail válido."
TEXTO_TETO_DIARIO = "Recebemos muitos pedidos hoje. Tente amanhã ou fale com a Manto."
TEXTO_NAO_ABERTO = "Este pedido já foi concluído ou recusado."
TEXTO_SEM_DONO = "Ligue o pedido a uma ficha antes de concluir."
TEXTO_JA_TEM_DONO = "Este pedido já está ligado a uma ficha."
TEXTO_SO_DA_PAGINA = "Só pedido feito pela página pública é ligado a uma ficha."
TEXTO_PROPRIO_PEDIDO = "Outro Superadmin precisa concluir o seu pedido."
TEXTO_MOTIVO = "Informe o motivo da recusa."
TEXTO_FICHA = "Escolha a ficha de um artista ou de alguém da equipe."
TEXTO_FICHA_COM_PEDIDO = "Esta ficha já tem um pedido de exclusão aberto."
TEXTO_NAO_ACHADO = "Pedido não encontrado."


class ErroDaExclusao(Exception):
    """Recusa com o código HTTP que a rota devolve e, no 400, o campo a corrigir."""

    def __init__(self, mensagem: str, status: int = 400, campo: str | None = None) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status
        self.campo = campo


# ── Pedidos ──────────────────────────────────────────────────────────────────


def _aberto_de(**filtro: Any) -> PedidoDeExclusao | None:
    return PedidoDeExclusao.query.filter_by(situacao=ABERTO, **filtro).first()


def _novo_pedido(**campos: Any) -> PedidoDeExclusao:
    agora = agora_utc()
    pedido = PedidoDeExclusao(
        situacao=ABERTO,
        criado_em=agora,
        prazo_em=agora + timedelta(days=K.PRAZO_DA_EXCLUSAO_DIAS),
        **campos,
    )
    db.session.add(pedido)
    return pedido


def excluir_conta_do_artista(talento: Talent, senha: str) -> PedidoDeExclusao:
    """O artista confirma com a senha: perde o acesso na hora e o pedido fica para a equipe concluir.

    O bloqueio derruba as sessões de navegador (``current_talent`` recusa) e a revogação tira a
    entrada direta e os avisos de todos os celulares. Repetir devolve o pedido aberto.

    Raises:
        ErroDaExclusao: senha vazia ou errada (400, campo ``senha``); nada muda.
    """
    if not senha or not talento.check_password(senha):
        raise ErroDaExclusao(TEXTO_SENHA_ERRADA, campo="senha")
    pedido = _aberto_de(talent_id=talento.id)
    if pedido is None:
        pedido = _novo_pedido(talent_id=talento.id, nome=talento.full_name, origem=ORIGEM_APP)
    if talento.acesso_bloqueado_em is None:
        talento.acesso_bloqueado_em = agora_utc()
    aparelho_ops.revogar_todos(
        aparelho_ops.Dono(talent_id=talento.id), K.MOTIVO_EXCLUSAO, salvar=False
    )
    db.session.commit()
    return pedido


def pedir_pela_equipe(usuario: User) -> PedidoDeExclusao:
    """Alguém da equipe pede a exclusão da própria conta. O acesso continua até a conclusão."""
    pedido = _aberto_de(user_id=usuario.id)
    if pedido is None:
        pedido = _novo_pedido(user_id=usuario.id, nome=usuario.name, origem=ORIGEM_APP)
        db.session.commit()
    return pedido


def normalizar_identificacao(bruta: Any) -> str:
    """CPF só com dígitos (dígitos verificadores conferidos) ou e-mail em minúsculas.

    Raises:
        ErroDaExclusao: formato que não é nem CPF nem e-mail (400, campo ``identificacao``).
    """
    valor = bruta.strip() if isinstance(bruta, str) else ""
    if "@" in valor:
        email = valor.lower()
        if len(email) <= 160 and _EMAIL.match(email):
            return email
        raise ErroDaExclusao(TEXTO_IDENTIFICACAO, campo="identificacao")
    digitos = re.sub(r"\D", "", valor)
    if _cpf_valido(digitos):
        return digitos
    raise ErroDaExclusao(TEXTO_IDENTIFICACAO, campo="identificacao")


def _cpf_valido(digitos: str) -> bool:
    if len(digitos) != 11 or len(set(digitos)) == 1:
        return False
    numeros = [int(d) for d in digitos]
    for n in (9, 10):
        soma = sum(d * (n + 1 - i) for i, d in enumerate(numeros[:n]))
        if soma * 10 % 11 % 10 != numeros[n]:
            return False
    return True


def pedir_pela_pagina(bruta: Any) -> None:
    """Grava o pedido da página pública, sem procurar conta nenhuma.

    Nunca consulta fichas: a resposta e o trabalho são os mesmos exista a conta ou não. Pedido aberto
    com a mesma identificação não se repete; acima do teto diário a página recusa (429), para um robô
    não encher a lista do Superadmin.
    """
    identificacao = normalizar_identificacao(bruta)
    if _aberto_de(identificacao=identificacao, origem=ORIGEM_PAGINA) is not None:
        return
    desde = agora_utc() - timedelta(days=1)
    hoje = PedidoDeExclusao.query.filter(
        PedidoDeExclusao.origem == ORIGEM_PAGINA, PedidoDeExclusao.criado_em >= desde
    ).count()
    if hoje >= K.TETO_DIARIO_DA_PAGINA:
        raise ErroDaExclusao(TEXTO_TETO_DIARIO, status=429)
    _novo_pedido(identificacao=identificacao, origem=ORIGEM_PAGINA)
    db.session.commit()


# ── Lista do Superadmin ──────────────────────────────────────────────────────


def _quem(pedido: PedidoDeExclusao) -> str:
    if pedido.talent_id is not None:
        return "artista"
    if pedido.user_id is not None:
        return "equipe"
    return "pagina"


def _candidatos(identificacao: str | None) -> list[dict[str, Any]]:
    """Fichas que batem com o que foi digitado na página, para o Superadmin conferir e ligar."""
    if not identificacao:
        return []
    achados: list[dict[str, Any]] = []
    if "@" in identificacao:
        talentos = Talent.query.filter(func.lower(Talent.email_contact) == identificacao).all()
        usuarios = User.query.filter(func.lower(User.email) == identificacao).all()
    else:
        talentos = Talent.query.filter(Talent.cpf == identificacao).all()
        usuarios = []
    for t in talentos:
        if t.status != STATUS_DO_ARTISTA_EXCLUIDO:
            achados.append({"tipo": "artista", "id": t.id, "nome": t.full_name})
    for u in usuarios:
        achados.append({"tipo": "equipe", "id": u.id, "nome": u.name})
    return achados


def _data(valor) -> str | None:
    return valor.isoformat() if valor else None


def listar() -> list[dict[str, Any]]:
    """Abertos primeiro (o prazo mais perto em cima); depois os 100 fechados mais recentes."""
    abertos = (
        PedidoDeExclusao.query.filter_by(situacao=ABERTO)
        .order_by(PedidoDeExclusao.prazo_em.asc())
        .all()
    )
    fechados = (
        PedidoDeExclusao.query.filter(PedidoDeExclusao.situacao != ABERTO)
        .order_by(PedidoDeExclusao.concluido_em.desc().nullslast(), PedidoDeExclusao.id.desc())
        .limit(100)
        .all()
    )
    agora = agora_utc()
    saida = []
    for p in abertos + fechados:
        item = {
            "id": p.id,
            "quem": _quem(p),
            "nome": p.nome,
            "identificacao": p.identificacao,
            "origem": p.origem,
            "situacao": p.situacao,
            "talent_id": p.talent_id,
            "user_id": p.user_id,
            "criado_em": _data(p.criado_em),
            "prazo_em": _data(p.prazo_em),
            "atrasado": p.situacao == ABERTO and p.prazo_em < agora,
            "concluido_em": _data(p.concluido_em),
            "motivo_recusa": p.motivo_recusa,
        }
        if p.situacao == ABERTO and p.talent_id is None and p.user_id is None:
            item["candidatos"] = _candidatos(p.identificacao)
        saida.append(item)
    return saida


def _pedido(pedido_id: int) -> PedidoDeExclusao:
    pedido = db.session.get(PedidoDeExclusao, pedido_id)
    if pedido is None:
        raise ErroDaExclusao(TEXTO_NAO_ACHADO, status=404)
    if pedido.situacao != ABERTO:
        raise ErroDaExclusao(TEXTO_NAO_ABERTO, status=409)
    return pedido


def ligar(pedido_id: int, talent_id: Any = None, user_id: Any = None) -> PedidoDeExclusao:
    """Liga um pedido da página à ficha que o Superadmin conferiu. Não bloqueia o acesso."""
    pedido = _pedido(pedido_id)
    if pedido.origem != ORIGEM_PAGINA:
        raise ErroDaExclusao(TEXTO_SO_DA_PAGINA, status=409)
    if pedido.talent_id is not None or pedido.user_id is not None:
        raise ErroDaExclusao(TEXTO_JA_TEM_DONO, status=409)
    talento = usuario = None
    if isinstance(talent_id, int) and not isinstance(talent_id, bool) and user_id is None:
        talento = db.session.get(Talent, talent_id)
    elif isinstance(user_id, int) and not isinstance(user_id, bool) and talent_id is None:
        usuario = db.session.get(User, user_id)
    if talento is None and usuario is None:
        raise ErroDaExclusao(TEXTO_FICHA, campo="ficha")
    filtro = {"talent_id": talento.id} if talento else {"user_id": usuario.id}
    if _aberto_de(**filtro) is not None:
        raise ErroDaExclusao(TEXTO_FICHA_COM_PEDIDO, status=409)
    if talento:
        pedido.talent_id, pedido.nome = talento.id, talento.full_name
    else:
        pedido.user_id, pedido.nome = usuario.id, usuario.name
    audit("edit", "pedido_exclusao", pedido.id, pedido.nome, "Pedido da página ligado à ficha")
    db.session.commit()
    return pedido


def recusar(pedido_id: int, motivo: Any) -> PedidoDeExclusao:
    """Recusa com motivo e devolve o acesso ao artista que tinha pedido pelo app."""
    texto = motivo.strip() if isinstance(motivo, str) else ""
    if not texto:
        raise ErroDaExclusao(TEXTO_MOTIVO, campo="motivo")
    pedido = _pedido(pedido_id)
    pedido.situacao = RECUSADO
    pedido.motivo_recusa = texto[:MOTIVO_MAXIMO]
    pedido.concluido_em = agora_utc()
    if pedido.talent_id is not None:
        talento = db.session.get(Talent, pedido.talent_id)
        if talento is not None:
            talento.acesso_bloqueado_em = None
    audit("edit", "pedido_exclusao", pedido.id, pedido.nome, f"Pedido recusado: {texto[:200]}")
    db.session.commit()
    return pedido


# ── Conclusão ────────────────────────────────────────────────────────────────


def concluir(pedido_id: int, ator: User) -> PedidoDeExclusao:
    """Apaga o que a seção 5 do data-model manda e fecha o pedido.

    Os arquivos saem do disco depois do ``commit``: se o banco falhar, nada some. Arquivo que não sai
    fica para a varredura de mídia órfã, e a linha já não aponta para ele.

    Raises:
        ErroDaExclusao: pedido fechado ou sem dono (409); o próprio pedido do Superadmin (409).
    """
    pedido = _pedido(pedido_id)
    if pedido.talent_id is None and pedido.user_id is None:
        raise ErroDaExclusao(TEXTO_SEM_DONO, status=409)
    if pedido.user_id is not None and pedido.user_id == ator.id:
        raise ErroDaExclusao(TEXTO_PROPRIO_PEDIDO, status=409)

    arquivos: list[str] = []
    if pedido.talent_id is not None:
        talento = db.session.get(Talent, pedido.talent_id)
        if talento is not None:
            arquivos = _limpar_artista(talento)
    else:
        usuario = db.session.get(User, pedido.user_id)
        if usuario is not None:
            arquivos = _limpar_usuario(usuario)
    pedido.situacao = CONCLUIDO
    pedido.concluido_em = agora_utc()
    pedido.concluido_por_id = ator.id
    audit("delete", "pedido_exclusao", pedido.id, pedido.nome, "Exclusão de conta concluída")
    db.session.commit()
    _apagar_arquivos(arquivos)
    return pedido


def _limpar_artista(talento: Talent) -> list[str]:
    arquivos = [getattr(talento, c) for c in _ARQUIVOS_DO_ARTISTA if getattr(talento, c)]
    for midia in TalentMedia.query.filter_by(talent_id=talento.id).all():
        if midia.file_path:
            arquivos.append(midia.file_path)
        db.session.delete(midia)
    for campo in _CAMPOS_DO_ARTISTA_APAGADOS:
        if hasattr(talento, campo):
            setattr(talento, campo, None)
    talento.must_change_password = True
    talento.status = STATUS_DO_ARTISTA_EXCLUIDO
    if talento.acesso_bloqueado_em is None:
        talento.acesso_bloqueado_em = agora_utc()
    parametros = {"t": talento.id}
    # A nota fica nas médias; o que a pessoa escreveu e o que escreveram sobre ela, não.
    db.session.execute(
        text(
            "UPDATE event_sub_ratings SET comment = NULL WHERE rating_id IN "
            "(SELECT id FROM event_ratings WHERE talent_id = :t)"
        ),
        parametros,
    )
    db.session.execute(
        text("UPDATE event_ratings SET comment = NULL WHERE talent_id = :t"), parametros
    )
    db.session.execute(
        text(
            "UPDATE event_sub_ratings SET subject_talent_id = NULL, comment = NULL "
            "WHERE subject_talent_id = :t"
        ),
        parametros,
    )
    db.session.execute(
        text("UPDATE virtual_campaigns SET talent_id = NULL WHERE talent_id = :t"), parametros
    )
    db.session.execute(text("DELETE FROM email_bounces WHERE talent_id = :t"), parametros)
    db.session.execute(text("DELETE FROM app_aparelhos WHERE talent_id = :t"), parametros)
    return arquivos


def _limpar_usuario(usuario: User) -> list[str]:
    arquivos = [usuario.profile_photo] if usuario.profile_photo else []
    usuario.is_active = False
    usuario.has_access = False
    usuario.email = None
    usuario.password_hash = None
    usuario.must_change_password = True
    usuario.birth_date = None
    usuario.profile_photo = None
    parametros = {"u": usuario.id}
    db.session.execute(text("DELETE FROM app_aparelhos WHERE user_id = :u"), parametros)
    db.session.execute(text("DELETE FROM push_assinaturas WHERE user_id = :u"), parametros)
    return arquivos


def _apagar_arquivos(arquivos: list[str]) -> None:
    from app.storage import delete_file

    for caminho in arquivos:
        try:
            delete_file(caminho)
        except Exception:  # noqa: BLE001 — um arquivo preso não desfaz a exclusão já gravada
            logger.warning("exclusão: arquivo não saiu do disco: %s", caminho)
