"""Ausência avisada pela pessoa, atestado anexado e a decisão do RH (feature 363).

O atestado é dado de saúde: o arquivo vai para ``uploads/atestados`` e só abre para o dono da
ausência e para o RH (``app/__init__.py``, despacho de ``/uploads``). Núcleo puro: recebe os
arquivos já lidos da requisição, nunca ``flask.request``.
"""

from __future__ import annotations

import uuid
from datetime import date, time, timedelta
from typing import Any

from werkzeug.datastructures import FileStorage
from werkzeug.utils import secure_filename

from app import db
from app.models import Ausencia, AusenciaAnexo, FeriasLancamento, User
from app.rh import apuracao, jornada_ops, relogio
from app.rh import constantes as K
from app.rh.erros import RhRecusa, campo, nao_encontrado
from app.storage import (
    ALLOWED_DOCUMENT_EXTENSIONS,
    ImagemNaoConvertida,
    formatos_aceitos,
    is_allowed_extension,
    save_file,
)

_PREFIXO_UPLOADS = "/uploads/"


# ── leitura ─────────────────────────────────────────────────────────────────────────────────────


def serializar(ausencia: Ausencia, *, com_pessoa: bool = False) -> dict[str, Any]:
    dados: dict[str, Any] = {
        "id": ausencia.id,
        "tipo": ausencia.tipo,
        "inicio": ausencia.inicio.isoformat(),
        "fim": ausencia.fim.isoformat(),
        "hora_inicio": jornada_ops.hhmm(ausencia.hora_inicio),
        "hora_fim": jornada_ops.hhmm(ausencia.hora_fim),
        "motivo": ausencia.motivo,
        "situacao": ausencia.situacao,
        "motivo_recusa": ausencia.motivo_recusa,
        "criado_em": ausencia.created_at.isoformat(timespec="minutes"),
        "anexos": [
            {"id": a.id, "nome": a.nome_original or "Anexo", "url": f"{_PREFIXO_UPLOADS}{a.path}"}
            for a in ausencia.anexos
        ],
    }
    if com_pessoa:
        dados["pessoa"] = {
            "id": ausencia.user_id,
            "nome": ausencia.user.name if ausencia.user else "",
        }
    return dados


def da_pessoa(user_id: int) -> list[Ausencia]:
    """As ausências da pessoa, da mais recente para a mais antiga."""
    return (
        Ausencia.query.filter_by(user_id=user_id)
        .order_by(Ausencia.inicio.desc(), Ausencia.id.desc())
        .all()
    )


def listar(*, situacao: str | None = None, pessoa_id: int | None = None) -> list[Ausencia]:
    """As ausências de toda a equipe, para o RH."""
    consulta = Ausencia.query
    if situacao:
        consulta = consulta.filter(Ausencia.situacao == situacao)
    if pessoa_id:
        consulta = consulta.filter(Ausencia.user_id == pessoa_id)
    return consulta.order_by(Ausencia.inicio.desc(), Ausencia.id.desc()).limit(300).all()


# ── anexos ──────────────────────────────────────────────────────────────────────────────────────


def _tamanho(arquivo: FileStorage) -> int:
    arquivo.stream.seek(0, 2)
    tamanho = arquivo.stream.tell()
    arquivo.stream.seek(0)
    return tamanho


def validar_arquivos(arquivos: list[FileStorage]) -> list[FileStorage]:
    """Só foto ou PDF, até 10 MB cada. Valida TODOS antes de gravar qualquer um."""
    validos = [a for a in arquivos if a and a.filename]
    for arquivo in validos:
        if not is_allowed_extension(arquivo.filename, ALLOWED_DOCUMENT_EXTENSIONS):
            raise campo(
                "anexos", f"Envie foto ou PDF ({formatos_aceitos(ALLOWED_DOCUMENT_EXTENSIONS)})."
            )
        if _tamanho(arquivo) > K.ATESTADO_MAX_BYTES:
            raise campo("anexos", "Cada arquivo pode ter até 10 MB.")
    return validos


def _salvar(ausencia: Ausencia, arquivo: FileStorage) -> None:
    nome = secure_filename(arquivo.filename or "") or "anexo"
    unico = f"{relogio.agora():%Y%m%d%H%M%S}_{uuid.uuid4().hex[:6]}_{nome}"
    try:
        url = save_file(arquivo, K.PASTA_ATESTADOS, unico)
    except ImagemNaoConvertida:
        raise campo(
            "anexos", "Não foi possível ler esta imagem. Envie em JPG, PNG ou PDF."
        ) from None
    # A coluna guarda `atestados/<arquivo>` SEM o `/uploads/`: é a string que `/uploads/<path>`
    # compara para decidir se quem pede é o dono.
    caminho = url[len(_PREFIXO_UPLOADS) :] if url.startswith(_PREFIXO_UPLOADS) else url
    db.session.add(
        AusenciaAnexo(
            ausencia=ausencia,
            path=caminho,
            nome_original=(arquivo.filename or "")[:200],
            enviado_em=relogio.agora(),
        )
    )


# ── a pessoa ────────────────────────────────────────────────────────────────────────────────────


def _periodo(inicio: Any, fim: Any) -> tuple[date, date]:
    data_inicio, data_fim = jornada_ops.data_de(inicio), jornada_ops.data_de(fim or inicio)
    hoje = relogio.hoje()
    if data_inicio is None:
        raise campo("inicio", "Informe o primeiro dia.")
    if data_inicio < hoje - timedelta(days=K.DIAS_PARA_TRAS):
        raise campo("inicio", f"A ausência vale para até {K.DIAS_PARA_TRAS} dias atrás.")
    if data_inicio > hoje + timedelta(days=K.DIAS_PARA_FRENTE):
        raise campo("inicio", "Informe uma data de até um ano à frente.")
    if data_fim is None or data_fim < data_inicio:
        raise campo("fim", "O último dia não pode ser antes do primeiro.")
    if data_fim > data_inicio + timedelta(days=K.DIAS_PARA_FRENTE):
        raise campo("fim", "O período pode ter até um ano.")
    return data_inicio, data_fim


def _trecho(hora_inicio: Any, hora_fim: Any, um_dia: bool) -> tuple[time | None, time | None]:
    if not hora_inicio and not hora_fim:
        return None, None
    if not um_dia:
        raise campo("hora_inicio", "Trecho do dia só vale para ausência de um dia.")
    de, ate = jornada_ops.hora_de(hora_inicio), jornada_ops.hora_de(hora_fim)
    if de is None or ate is None or ate <= de:
        raise campo("hora_inicio", "Informe o horário de início e de fim do trecho.")
    return de, ate


def _conferir_ferias(
    user_id: int, inicio: date, fim: date, texto: str = "Você está de férias nesse período."
) -> None:
    """Ausência sobre dia de férias é recusada na hora, apontando o período. ``texto`` muda quando
    quem lança é o RH, não a própria pessoa (feature 396)."""
    cruza = FeriasLancamento.query.filter(
        FeriasLancamento.user_id == user_id,
        FeriasLancamento.tipo == K.FERIAS_PERIODO,
        FeriasLancamento.removido_em.is_(None),
        FeriasLancamento.inicio <= fim,
        FeriasLancamento.fim >= inicio,
    ).first()
    if cruza is not None:
        raise RhRecusa(
            texto,
            status=409,
            codigo="em_ferias",
            periodo={"inicio": cruza.inicio.isoformat(), "fim": cruza.fim.isoformat()},
        )


def avisar(
    user: User,
    *,
    tipo: Any,
    inicio: Any,
    fim: Any,
    hora_inicio: Any,
    hora_fim: Any,
    motivo: Any,
    arquivos: list[FileStorage],
) -> Ausencia:
    """A pessoa avisa a ausência, com ou sem anexo (FR-022). O aviso ao RH nasce junto. Comita."""
    from app.notificacoes import notificacoes_ops

    if tipo not in K.AUSENCIA_TIPOS_DA_PESSOA:
        raise campo("tipo", "Selecione o tipo da ausência.")
    data_inicio, data_fim = _periodo(inicio, fim)
    de, ate = _trecho(hora_inicio, hora_fim, data_inicio == data_fim)
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    if not texto:
        raise campo("motivo", "Informe o motivo da ausência.")
    _conferir_ferias(user.id, data_inicio, data_fim)
    validos = validar_arquivos(arquivos)
    ausencia = Ausencia(
        user_id=user.id,
        tipo=tipo,
        inicio=data_inicio,
        fim=data_fim,
        hora_inicio=de,
        hora_fim=ate,
        motivo=texto,
        situacao=K.AUSENCIA_A_DECIDIR,
        created_at=relogio.agora(),
    )
    db.session.add(ausencia)
    db.session.flush()
    for arquivo in validos:
        _salvar(ausencia, arquivo)
    notificacoes_ops.notificar_ausencia_nova(ausencia, user)
    db.session.commit()
    return ausencia


def _travada(ausencia_id: int) -> Ausencia | None:
    return (
        Ausencia.query.filter(Ausencia.id == ausencia_id)
        .with_for_update()
        .populate_existing()
        .first()
    )


def _da_pessoa_a_decidir(user: User, ausencia_id: int) -> Ausencia:
    ausencia = _travada(ausencia_id)
    if ausencia is None or ausencia.user_id != user.id:
        raise nao_encontrado("Ausência não encontrada.")
    if ausencia.situacao != K.AUSENCIA_A_DECIDIR:
        raise RhRecusa("Esta ausência já foi decidida.", status=409, codigo="ja_decidida")
    return ausencia


def anexar(user: User, ausencia_id: int, arquivos: list[FileStorage]) -> Ausencia:
    """O anexo pode chegar depois, enquanto não houver decisão (FR-022). Comita."""
    ausencia = _da_pessoa_a_decidir(user, ausencia_id)
    validos = validar_arquivos(arquivos)
    if not validos:
        raise campo("anexos", "Escolha um arquivo.")
    for arquivo in validos:
        _salvar(ausencia, arquivo)
    db.session.commit()
    return ausencia


def cancelar(user: User, ausencia_id: int) -> Ausencia:
    """A pessoa cancela a própria ausência enquanto o RH não decidiu (FR-024). Comita."""
    ausencia = _da_pessoa_a_decidir(user, ausencia_id)
    ausencia.situacao = K.AUSENCIA_CANCELADA
    db.session.commit()
    return ausencia


# ── o RH ────────────────────────────────────────────────────────────────────────────────────────


def decidir(ausencia_id: int, *, aceitar: bool, motivo: Any, autor: User) -> Ausencia:
    """O RH aceita (abona) ou recusa a ausência (FR-023). Recusa pede motivo. Comita."""
    from app.notificacoes import notificacoes_ops

    ausencia = _travada(ausencia_id)
    if ausencia is None:
        raise nao_encontrado("Ausência não encontrada.")
    if ausencia.situacao != K.AUSENCIA_A_DECIDIR:
        raise RhRecusa("Esta ausência já foi decidida.", status=409, codigo="ja_decidida")
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    if not aceitar and not texto:
        raise campo("motivo", "Informe o motivo da recusa.")
    ausencia.situacao = K.AUSENCIA_ACEITA if aceitar else K.AUSENCIA_RECUSADA
    ausencia.decidido_por, ausencia.decidido_em = autor.id, relogio.agora()
    ausencia.motivo_recusa = None if aceitar else texto
    notificacoes_ops.notificar_ausencia_decidida(ausencia, autor)
    db.session.commit()
    return ausencia


def manter_falta(pessoa: User, *, dia: Any, motivo: Any, autor: User) -> Ausencia:
    """O RH mantém um dia sem batida como falta (FR-020a): o débito fica e o dia sai das pendências.

    É uma ausência ``tipo="falta"`` já nascida ``recusada``: o mesmo fato da ausência que o RH não
    abonou. Comita.
    """
    data = jornada_ops.data_de(dia)
    if data is None or data >= relogio.hoje():
        raise campo("dia", "Informe um dia que já passou.")
    jornada_ops.travar_pessoa(pessoa.id)
    if not apuracao.e_falta(pessoa.id, data):
        raise campo(
            "dia", "Este dia não é uma falta: tem batida, não é de jornada ou está coberto."
        )
    ja_tem = Ausencia.query.filter(
        Ausencia.user_id == pessoa.id,
        Ausencia.situacao == K.AUSENCIA_RECUSADA,
        Ausencia.hora_inicio.is_(None),
        Ausencia.inicio <= data,
        Ausencia.fim >= data,
    ).first()
    if ja_tem is not None:
        raise RhRecusa(
            "Este dia já está registrado como falta.", status=409, codigo="falta_ja_registrada"
        )
    agora = relogio.agora()
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    falta = Ausencia(
        user_id=pessoa.id,
        tipo=K.AUSENCIA_FALTA,
        inicio=data,
        fim=data,
        motivo=texto or None,
        situacao=K.AUSENCIA_RECUSADA,
        decidido_por=autor.id,
        decidido_em=agora,
        created_at=agora,
    )
    db.session.add(falta)
    db.session.commit()
    return falta
