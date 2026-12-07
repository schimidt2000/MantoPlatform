"""Cadastro de RH: dados da pessoa, local de trabalho e dias sem expediente (feature 363).

Núcleo puro: recebe os dados já lidos do corpo. Só o RH chama (o gate fica na porta da API).
"""

from __future__ import annotations

import re
from datetime import time
from decimal import Decimal
from typing import Any

from sqlalchemy.exc import IntegrityError

from app import db, maps
from app.models import DiaSemExpediente, SiteSetting, Talent, User
from app.rh import constantes as K
from app.rh import geo, jornada_ops, relogio, rh_leitura
from app.rh.erros import RhRecusa, campo, nao_encontrado

_FERIAS_MAXIMO_POR_ANO = 60


# ── a pessoa ────────────────────────────────────────────────────────────────────────────────────


def _ligar_ficha(pessoa: User, talent_id: Any) -> None:
    """Liga a pessoa à própria ficha de artista (FR-027): uma ficha liga a uma pessoa só."""
    if talent_id is None:
        pessoa.talent_id = None
        return
    if isinstance(talent_id, bool) or not isinstance(talent_id, int):
        raise campo("talent_id", "Ficha inválida.")
    if db.session.get(Talent, talent_id) is None:
        raise campo("talent_id", "Ficha de artista não encontrada.")
    dona = User.query.filter(User.talent_id == talent_id, User.id != pessoa.id).first()
    if dona is not None:
        raise campo("talent_id", f"Esta ficha já está ligada a {dona.name}.")
    pessoa.talent_id = talent_id


def _definir_admissao(pessoa: User, valor: Any) -> None:
    if valor in (None, ""):
        pessoa.admitido_em = None
        return
    data = jornada_ops.data_de(valor)
    if data is None or data > relogio.hoje():
        raise campo("admitido_em", "Informe uma data de início que já passou.")
    pessoa.admitido_em = data


def _definir_dias_de_ferias(pessoa: User, valor: Any) -> None:
    if valor in (None, ""):
        pessoa.ferias_dias_por_ano = None
        return
    if (
        isinstance(valor, bool)
        or not isinstance(valor, int)
        or not 0 <= valor <= _FERIAS_MAXIMO_POR_ANO
    ):
        raise campo("ferias_dias_por_ano", f"Informe de 0 a {_FERIAS_MAXIMO_POR_ANO} dias por ano.")
    pessoa.ferias_dias_por_ano = valor


def atualizar_pessoa(pessoa: User, dados: dict[str, Any]) -> User:
    """Altera só as chaves presentes: ficha de artista, data de início e dias de férias. Comita."""
    if "talent_id" in dados:
        _ligar_ficha(pessoa, dados["talent_id"])
    if "admitido_em" in dados:
        _definir_admissao(pessoa, dados["admitido_em"])
    if "ferias_dias_por_ano" in dados:
        _definir_dias_de_ferias(pessoa, dados["ferias_dias_por_ano"])
    try:
        db.session.commit()
    except IntegrityError:
        # Duas ligações da mesma ficha ao mesmo tempo: a `UNIQUE` de `users.talent_id` decide.
        db.session.rollback()
        raise campo("talent_id", "Esta ficha já está ligada a outra pessoa.") from None
    return pessoa


# ── o local de trabalho ─────────────────────────────────────────────────────────────────────────


def _configuracao() -> SiteSetting:
    cfg = db.session.get(SiteSetting, 1)
    if cfg is None:
        cfg = SiteSetting(id=1)
        db.session.add(cfg)
    return cfg


def _raio(dados: dict[str, Any], chave: str, atual: int) -> int:
    valor = dados.get(chave, atual)
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise campo(chave, "Informe o raio em metros.")
    if not K.RAIO_MINIMO_M <= valor <= K.RAIO_MAXIMO_M:
        raise campo(chave, f"O raio vai de {K.RAIO_MINIMO_M} a {K.RAIO_MAXIMO_M} metros.")
    return valor


def definir_sede(dados: dict[str, Any]) -> SiteSetting:
    """Grava o ponto da sede no mapa e os dois raios (FR-004). Comita."""
    posicao = geo.posicao_valida(dados.get("lat"), dados.get("lng"))
    if posicao is None:
        raise campo("lat", "Posição inválida.")
    cfg = _configuracao()
    raio_sede = _raio(dados, "raio_sede_m", cfg.ponto_raio_sede_m or K.RAIO_SEDE_PADRAO_M)
    raio_evento = _raio(dados, "raio_evento_m", cfg.ponto_raio_evento_m or K.RAIO_EVENTO_PADRAO_M)
    cfg.ponto_sede_lat, cfg.ponto_sede_lng = posicao
    cfg.ponto_raio_sede_m, cfg.ponto_raio_evento_m = raio_sede, raio_evento
    db.session.commit()
    return cfg


_HORA_HHMM = re.compile(r"^\d{2}:\d{2}$")


def _limite_da_justificativa(valor: Any) -> int:
    # bool é int no Python: `True` não pode virar "1 minuto".
    if (
        isinstance(valor, bool)
        or not isinstance(valor, int)
        or not K.JUSTIFICAR_APOS_MINIMO <= valor <= K.JUSTIFICAR_APOS_MAXIMO
    ):
        raise campo(
            "justificar_apos_min",
            f"Informe um número de {K.JUSTIFICAR_APOS_MINIMO} a {K.JUSTIFICAR_APOS_MAXIMO}.",
        )
    return valor


def _hora_do_lembrete(valor: Any) -> time:
    # Só "HH:MM": `hora_de` sozinho aceitaria "9:5" ou "11:30:00", que a tela nunca manda.
    hora = (
        jornada_ops.hora_de(valor)
        if isinstance(valor, str) and _HORA_HHMM.match(valor.strip())
        else None
    )
    if hora is None:
        raise campo("lembrete_almoco", "Informe a hora do lembrete, como 12:00.")
    return hora


def definir_regras(dados: dict[str, Any]) -> dict[str, Any]:
    """Grava as regras do ponto (feature 376): acima de quantos minutos a entrada e a saída pedem o
    motivo, e a hora do lembrete do almoço. Os dois são obrigatórios e são conferidos antes de
    qualquer gravação. Vale para as batidas seguintes. Comita.

    Returns:
        As regras como ``rh_leitura.regras()`` as devolve.
    """
    limite = _limite_da_justificativa(dados.get("justificar_apos_min"))
    almoco = _hora_do_lembrete(dados.get("lembrete_almoco"))
    cfg = _configuracao()
    cfg.ponto_justificar_apos_min, cfg.ponto_lembrete_almoco = limite, almoco
    db.session.commit()
    return rh_leitura.regras()


def sede_do_endereco() -> tuple[Decimal, Decimal]:
    """A posição do endereço cadastrado da empresa, pelo mapa. Não grava: a tela confirma depois."""
    cfg = db.session.get(SiteSetting, 1)
    endereco = (cfg.manto_address or "").strip() if cfg else ""
    achada = maps.coordenadas_do_endereco(endereco) if endereco else None
    if achada is None:
        raise RhRecusa(
            "Não foi possível localizar o endereço cadastrado. Use a sua posição atual.",
            status=409,
            codigo="endereco_nao_localizado",
        )
    return achada


# ── dias sem expediente ─────────────────────────────────────────────────────────────────────────


def _serializar_dia(d: DiaSemExpediente) -> dict[str, Any]:
    return {"id": d.id, "dia": d.dia.isoformat(), "nome": d.nome}


def dias_sem_expediente(ano: int | None) -> list[dict[str, Any]]:
    """Os feriados e recessos de ``ano`` (padrão: o ano corrente), em ordem."""
    alvo = ano or relogio.hoje().year
    linhas = (
        DiaSemExpediente.query.filter(db.extract("year", DiaSemExpediente.dia) == alvo)
        .order_by(DiaSemExpediente.dia)
        .all()
    )
    return [_serializar_dia(d) for d in linhas]


def criar_dia_sem_expediente(dia: Any, nome: Any, autor: User) -> dict[str, Any]:
    """Cadastra um dia sem expediente, que vale para toda a equipe (FR-005). Comita."""
    data = jornada_ops.data_de(dia)
    if data is None:
        raise campo("dia", "Informe o dia.")
    texto = (nome or "").strip() if isinstance(nome, str) else ""
    if not texto:
        raise campo("nome", "Informe o nome do dia (Ex.: Natal).")
    try:
        with db.session.begin_nested():
            novo = DiaSemExpediente(
                dia=data, nome=texto[:120], criado_por=autor.id, created_at=relogio.agora()
            )
            db.session.add(novo)
            db.session.flush()
    except IntegrityError:
        raise RhRecusa("Esse dia já está cadastrado.", status=409, codigo="dia_repetido") from None
    db.session.commit()
    return _serializar_dia(novo)


def remover_dia_sem_expediente(dia_id: int) -> None:
    """Remove o dia sem expediente; os dias voltam a cobrar batida. Comita."""
    linha = db.session.get(DiaSemExpediente, dia_id)
    if linha is None:
        raise nao_encontrado("Dia não encontrado.")
    db.session.delete(linha)
    db.session.commit()
