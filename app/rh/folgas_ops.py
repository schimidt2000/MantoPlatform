"""Quem está fora num intervalo de dias, para a agenda do Superadmin, e a folga lançada pelo RH
(feature 396).

"Fora" é o que o ponto já trata como dia coberto: período de férias vivo, ausência aceita de dia
inteiro e dia sem expediente. A leitura nunca leva o motivo da ausência: atestado é dado de saúde e
fica no RH. A folga que o RH lança é uma ausência "combinada" que já nasce aceita; não consome férias.
Núcleo puro.
"""

from __future__ import annotations

from datetime import date, timedelta
from typing import Any

from app import db
from app.models import Ausencia, DiaSemExpediente, FeriasLancamento, User
from app.rh import ausencia_ops, jornada_ops, relogio
from app.rh import constantes as K
from app.rh.erros import campo

#: Uma grade de mês tem 42 dias; 100 cobre isso com folga e barra pedido que varra o ano.
JANELA_MAXIMA_DIAS = 100

FOLGA_FERIAS = "ferias"
FOLGA_COMBINADA = "folga"
FOLGA_AUSENCIA = "ausencia"
FOLGA_SEM_EXPEDIENTE = "sem_expediente"


def _janela(inicio: Any, fim: Any) -> tuple[date, date]:
    data_inicio, data_fim = jornada_ops.data_de(inicio), jornada_ops.data_de(fim)
    if data_inicio is None:
        raise campo("inicio", "Informe o primeiro dia.")
    if data_fim is None or data_fim < data_inicio:
        raise campo("fim", "O último dia não pode ser antes do primeiro.")
    if data_fim - data_inicio > timedelta(days=JANELA_MAXIMA_DIAS):
        raise campo("fim", f"Peça no máximo {JANELA_MAXIMA_DIAS} dias de cada vez.")
    return data_inicio, data_fim


def _pessoa(user: User | None) -> dict[str, Any] | None:
    return {"id": user.id, "nome": user.name} if user is not None else None


def _linha(tipo: str, inicio: date, fim: date, user: User | None, nome: str | None = None) -> dict:
    return {
        "tipo": tipo,
        "inicio": inicio.isoformat(),
        "fim": fim.isoformat(),
        "pessoa": _pessoa(user),
        "nome": nome,
    }


def no_periodo(inicio: Any, fim: Any) -> list[dict[str, Any]]:
    """Cada período de férias, ausência aceita de dia inteiro e dia sem expediente que cruza a
    janela, ordenados por início (o dia sem expediente antes das pessoas) e pelo nome."""
    de, ate = _janela(inicio, fim)
    linhas: list[dict[str, Any]] = []

    ferias = FeriasLancamento.query.filter(
        FeriasLancamento.tipo == K.FERIAS_PERIODO,
        FeriasLancamento.removido_em.is_(None),
        FeriasLancamento.inicio <= ate,
        FeriasLancamento.fim >= de,
    ).all()
    ausencias = Ausencia.query.filter(
        Ausencia.situacao == K.AUSENCIA_ACEITA,
        Ausencia.hora_inicio.is_(None),
        Ausencia.tipo != K.AUSENCIA_FALTA,
        Ausencia.inicio <= ate,
        Ausencia.fim >= de,
    ).all()
    ids = {f.user_id for f in ferias} | {a.user_id for a in ausencias}
    pessoas = {u.id: u for u in User.query.filter(User.id.in_(ids)).all()} if ids else {}

    for f in ferias:
        linhas.append(_linha(FOLGA_FERIAS, f.inicio, f.fim, pessoas.get(f.user_id)))
    for a in ausencias:
        tipo = FOLGA_COMBINADA if a.tipo == K.AUSENCIA_COMBINADA else FOLGA_AUSENCIA
        linhas.append(_linha(tipo, a.inicio, a.fim, pessoas.get(a.user_id)))
    for d in DiaSemExpediente.query.filter(
        DiaSemExpediente.dia >= de, DiaSemExpediente.dia <= ate
    ).all():
        linhas.append(_linha(FOLGA_SEM_EXPEDIENTE, d.dia, d.dia, None, d.nome))

    linhas.sort(
        key=lambda x: (x["inicio"], x["pessoa"] is not None, (x["pessoa"] or {}).get("nome") or "")
    )
    return linhas


def lancar_folga(pessoa: User, *, inicio: Any, fim: Any, motivo: Any, autor: User) -> Ausencia:
    """O RH lança uma folga combinada para a pessoa: já nasce aceita, decidida pelo autor, e abona
    o dia no ponto. Mesmas regras de data da ausência avisada; recusada sobre férias. Comita."""
    data_inicio, data_fim = ausencia_ops._periodo(inicio, fim)  # noqa: SLF001
    jornada_ops.travar_pessoa(pessoa.id)
    ausencia_ops._conferir_ferias(  # noqa: SLF001
        pessoa.id, data_inicio, data_fim, "A pessoa está de férias nesse período."
    )
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    agora = relogio.agora()
    folga = Ausencia(
        user_id=pessoa.id,
        tipo=K.AUSENCIA_COMBINADA,
        inicio=data_inicio,
        fim=data_fim,
        motivo=texto or None,
        situacao=K.AUSENCIA_ACEITA,
        decidido_por=autor.id,
        decidido_em=agora,
        created_at=agora,
    )
    db.session.add(folga)
    db.session.commit()
    return folga
