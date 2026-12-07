"""Jornada de trabalho com vigência (feature 363, FR-001 e FR-002).

Mudar a jornada cria outra vigência a partir de uma data e fecha a anterior na véspera: o passado
segue calculado pela jornada da época. Núcleo puro: sem ``flask.request``.
"""

from __future__ import annotations

import json
from datetime import date, time, timedelta
from typing import Any

from app import db
from app.models import JornadaTrabalho, User
from app.rh import relogio
from app.rh.erros import RhRecusa, campo
from app.rh.ponto_calculo import Previsto

_NOMES_DOS_DIAS = ("seg", "ter", "qua", "qui", "sex", "sáb", "dom")
_INTERVALO_MAXIMO_MIN = 240


def hora_de(texto: Any) -> time | None:
    """``"HH:MM"`` → ``time``; ``None`` se não for uma hora válida."""
    try:
        hora, minuto = str(texto).strip().split(":")[:2]
        return time(int(hora), int(minuto))
    except (ValueError, TypeError):
        return None


def data_de(texto: Any) -> date | None:
    """``"AAAA-MM-DD"`` → ``date``; ``None`` se não for uma data válida."""
    try:
        return date.fromisoformat(str(texto).strip())
    except (ValueError, TypeError):
        return None


def hhmm(hora: time | None) -> str | None:
    return hora.strftime("%H:%M") if hora else None


# ── leitura ─────────────────────────────────────────────────────────────────────────────────────


def previsto_em(jornada: JornadaTrabalho | None, dia: date) -> Previsto | None:
    """O previsto da jornada para o dia da semana de ``dia``; ``None`` se a pessoa não trabalha."""
    if jornada is None:
        return None
    for item in jornada.dias:
        if item.get("dia") != dia.weekday():
            continue
        entrada, saida = hora_de(item.get("entrada")), hora_de(item.get("saida"))
        if entrada is None or saida is None or saida <= entrada:
            return None
        return Previsto(
            entrada, saida, int(item.get("intervalo_min") or 0), eventual=bool(item.get("eventual"))
        )
    return None


def vale_em(jornada: JornadaTrabalho, dia: date) -> bool:
    return jornada.inicio_em <= dia and (jornada.fim_em is None or jornada.fim_em >= dia)


def jornada_em(user_id: int, dia: date) -> JornadaTrabalho | None:
    """A jornada que vale para a pessoa em ``dia``."""
    return (
        JornadaTrabalho.query.filter(
            JornadaTrabalho.user_id == user_id,
            JornadaTrabalho.inicio_em <= dia,
            db.or_(JornadaTrabalho.fim_em.is_(None), JornadaTrabalho.fim_em >= dia),
        )
        .order_by(JornadaTrabalho.inicio_em.desc())
        .first()
    )


def jornadas_de(user_ids: list[int]) -> dict[int, list[JornadaTrabalho]]:
    """Todas as jornadas das pessoas, da mais nova para a mais antiga, numa consulta só."""
    por_pessoa: dict[int, list[JornadaTrabalho]] = {uid: [] for uid in user_ids}
    if not user_ids:
        return por_pessoa
    linhas = (
        JornadaTrabalho.query.filter(JornadaTrabalho.user_id.in_(user_ids))
        .order_by(JornadaTrabalho.inicio_em.desc())
        .all()
    )
    for linha in linhas:
        por_pessoa[linha.user_id].append(linha)
    return por_pessoa


def carga_semanal_min(dias: list[dict]) -> int:
    """Soma de ``saída − entrada − intervalo`` dos dias fixos: calculada, nunca gravada (FR-001).

    O dia eventual fica de fora: não é de toda semana, então não é carga da semana (363b).
    """
    total = 0
    for item in dias:
        if item.get("eventual"):
            continue
        entrada, saida = hora_de(item.get("entrada")), hora_de(item.get("saida"))
        if entrada and saida and saida > entrada:
            total += Previsto(entrada, saida, int(item.get("intervalo_min") or 0)).minutos
    return total


def _hora_curta(texto: str) -> str:
    hora, minuto = texto.split(":")
    return f"{int(hora)}h" if minuto == "00" else f"{int(hora)}h{minuto}"


def _trecho(dias: list[dict], depois_dos_dias: str = "") -> str:
    """``"seg a sex, 10h às 17h"`` para um grupo de dias já ordenado; horários diferentes viram
    "horários variados". ``depois_dos_dias`` entra logo depois dos nomes dos dias."""
    numeros = [d["dia"] for d in dias]
    seguidos = numeros == list(range(numeros[0], numeros[-1] + 1))
    if len(numeros) == 1:
        quando = _NOMES_DOS_DIAS[numeros[0]]
    elif seguidos:
        quando = f"{_NOMES_DOS_DIAS[numeros[0]]} a {_NOMES_DOS_DIAS[numeros[-1]]}"
    else:
        quando = ", ".join(_NOMES_DOS_DIAS[n] for n in numeros)
    quando += depois_dos_dias
    horarios = {(d.get("entrada"), d.get("saida")) for d in dias}
    if len(horarios) != 1:
        return f"{quando}, horários variados"
    entrada, saida = next(iter(horarios))
    return f"{quando}, {_hora_curta(entrada)} às {_hora_curta(saida)}"


def resumo(dias: list[dict]) -> str:
    """Texto curto da jornada: ``"seg a sex, 9h às 17h; sáb em algumas semanas, 8h às 16h"``.

    Os dias fixos vêm primeiro; os eventuais (363b), depois, com "em algumas semanas".
    """
    validos = sorted((d for d in dias if isinstance(d.get("dia"), int)), key=lambda d: d["dia"])
    if not validos:
        return "Sem dias cadastrados"
    fixos = [d for d in validos if not d.get("eventual")]
    eventuais = [d for d in validos if d.get("eventual")]
    partes = [_trecho(fixos)] if fixos else []
    if eventuais:
        partes.append(_trecho(eventuais, " em algumas semanas"))
    return "; ".join(partes)


def serializar(jornada: JornadaTrabalho) -> dict[str, Any]:
    dias = sorted(jornada.dias, key=lambda d: d.get("dia", 0))
    return {
        "id": jornada.id,
        "inicio_em": jornada.inicio_em.isoformat(),
        "fim_em": jornada.fim_em.isoformat() if jornada.fim_em else None,
        "dias": dias,
        "carga_semanal_min": carga_semanal_min(dias),
        "resumo": resumo(dias),
    }


# ── escrita ─────────────────────────────────────────────────────────────────────────────────────


def _validar_dia(item: Any) -> dict[str, Any]:
    if not isinstance(item, dict) or item.get("dia") not in range(7):
        raise campo("dias", "Dia da semana inválido.")
    entrada, saida = hora_de(item.get("entrada")), hora_de(item.get("saida"))
    if entrada is None or saida is None:
        raise campo("dias", "Informe a entrada e a saída de cada dia.")
    if saida <= entrada:
        raise campo("dias", "A saída precisa ser depois da entrada.")
    try:
        intervalo = int(item.get("intervalo_min") or 0)
    except (ValueError, TypeError):
        raise campo("dias", "Intervalo inválido.") from None
    bruto = (saida.hour * 60 + saida.minute) - (entrada.hour * 60 + entrada.minute)
    if intervalo < 0 or intervalo > _INTERVALO_MAXIMO_MIN or intervalo >= bruto:
        raise campo("dias", "O intervalo precisa ser menor que o período do dia.")
    eventual = item.get("eventual", False)
    if not isinstance(eventual, bool):
        raise campo("dias", "Dia da semana inválido.")
    normalizado = {
        "dia": item["dia"],
        "entrada": hhmm(entrada),
        "saida": hhmm(saida),
        "intervalo_min": intervalo,
    }
    if eventual:
        # A chave só existe no dia eventual: a jornada sem ele segue com o formato da 363.
        normalizado["eventual"] = True
    return normalizado


def validar_dias(bruto: Any) -> list[dict[str, Any]]:
    """Normaliza a lista de dias da jornada, ou recusa em ``fields.dias``."""
    if not isinstance(bruto, list) or not bruto:
        raise campo("dias", "Selecione pelo menos um dia de trabalho.")
    dias = [_validar_dia(item) for item in bruto]
    if len({d["dia"] for d in dias}) != len(dias):
        raise campo("dias", "Cada dia da semana só pode aparecer uma vez.")
    return sorted(dias, key=lambda d: d["dia"])


def travar_pessoa(user_id: int) -> None:
    """Trava a linha da pessoa: jornadas e férias conferem sobreposição com ela travada (R-8).

    Só a coluna ``id``: ``User.roles`` é carregado por junção externa, e o Postgres recusa
    ``FOR UPDATE`` sobre o lado nulo de uma junção externa.
    """
    db.session.execute(db.select(User.id).where(User.id == user_id).with_for_update())


def criar_vigencia(
    pessoa: User, inicio_em: date | None, dias: Any, autor_id: int
) -> JornadaTrabalho:
    """Cadastra a jornada a partir de ``inicio_em`` e fecha a vigente na véspera. Comita.

    Mesma data de início da vigente = correção daquela vigência (os dias são substituídos). Data
    anterior ao início da vigente, ou que caia dentro de uma vigência já encerrada, é recusada.
    """
    if inicio_em is None:
        raise campo("inicio_em", "Informe a partir de que dia a jornada vale.")
    normalizados = validar_dias(dias)
    travar_pessoa(pessoa.id)
    existentes = JornadaTrabalho.query.filter_by(user_id=pessoa.id).all()
    vigente = next((j for j in existentes if j.fim_em is None), None)
    if vigente is not None and inicio_em == vigente.inicio_em:
        vigente.dias_json = json.dumps(normalizados)
        db.session.commit()
        return vigente
    if vigente is not None and inicio_em < vigente.inicio_em:
        raise campo("inicio_em", "A data precisa ser depois do início da jornada atual.")
    if any(j.fim_em is not None and j.fim_em >= inicio_em for j in existentes):
        raise campo("inicio_em", "Já existe uma jornada encerrada que cobre essa data.")
    if vigente is not None:
        vigente.fim_em = inicio_em - timedelta(days=1)
        db.session.flush()
    nova = JornadaTrabalho(
        user_id=pessoa.id,
        inicio_em=inicio_em,
        dias_json=json.dumps(normalizados),
        criado_por=autor_id,
        created_at=relogio.agora(),
    )
    db.session.add(nova)
    db.session.commit()
    return nova


def encerrar(jornada: JornadaTrabalho, fim_em: date | None) -> JornadaTrabalho:
    """Dá data de fim à jornada vigente (a pessoa saiu ou deixou de bater ponto). Comita."""
    if fim_em is None:
        raise campo("fim_em", "Informe o último dia da jornada.")
    if jornada.fim_em is not None:
        raise RhRecusa("Esta jornada já foi encerrada.", status=409, codigo="ja_encerrada")
    if fim_em < jornada.inicio_em:
        raise campo("fim_em", "O último dia não pode ser antes do início da jornada.")
    jornada.fim_em = fim_em
    db.session.commit()
    return jornada
