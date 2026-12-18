"""Horários separados (feature 391): o elenco em turnos, cada um com o seu horário.

Fonte única da leitura dos turnos para a venda (`quote_ops.calculate_quote`), para o limite das vagas
(`calendar.routes._compute_performer_caches`) e para o pré-preenchimento do Novo evento. Puro: sem Flask e sem
banco.

Regras do dono (18/12/2026): cada personagem é cobrado pelas horas do turno dele e o coordenador pelas do período
inteiro (do menor início ao maior fim); hora quebrada conta a hora cheia de cima (1h30 = 2h); o orçamento sai com
um valor só e o evento nasce cobrindo o período, com os turnos na descrição.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from typing import Any

# O noturno começa às 19h, como no resto da venda (`quote_ops._is_noturno`, `teto_ops.HORA_DO_NOTURNO`).
_INICIO_DO_NOTURNO = 19 * 60

# A tabela de cachês vai até 4h; período maior que isso fica com a régua de sempre (premissa P2 da spec).
HORAS_MAXIMAS = 4

_HORA = re.compile(r"^([01]?\d|2[0-3]):([0-5]\d)$")


class TurnosInvalidos(ValueError):
    """Os turnos do pedido não fecham; a mensagem é a que a comercial lê no campo."""


@dataclass(frozen=True)
class Turno:
    inicio: int  # minutos desde a meia-noite
    fim: int

    @property
    def horas(self) -> int:
        """Horas cobradas: a cheia de cima (decisão do dono: 1h30 conta 2h)."""
        return max(1, math.ceil((self.fim - self.inicio) / 60))

    @property
    def rotulo(self) -> str:
        return f"{texto_da_hora(self.inicio)} às {texto_da_hora(self.fim)}"


@dataclass(frozen=True)
class Turnos:
    turnos: tuple[Turno, ...]

    @property
    def periodo(self) -> Turno:
        """Do menor início ao maior fim: é o tempo do coordenador e do técnico."""
        return Turno(min(t.inicio for t in self.turnos), max(t.fim for t in self.turnos))

    @property
    def tem_noturno(self) -> bool:
        """Algum turno começa às 19h ou depois.

        Decisão do dono (18/12/2026): um turno noturno faz a cliente pagar o adicional de TODOS (elenco e
        coordenação), e o limite de cada vaga leva o adicional; o Casting decide se paga ou se fica de sobra.
        """
        return any(t.inicio >= _INICIO_DO_NOTURNO for t in self.turnos)

    def horas_do(self, indice: int) -> int:
        return self.turnos[indice].horas

    def rotulo_do(self, indice: int) -> str:
        return self.turnos[indice].rotulo

    def para_snapshot(self) -> list[dict[str, str]]:
        return [{"inicio": hhmm(t.inicio), "fim": hhmm(t.fim)} for t in self.turnos]

    def resumo(self) -> dict[str, Any]:
        """O que o quote leva para a tela, o PDF e o evento: os turnos e o período, com as horas cobradas."""
        p = self.periodo
        return {
            "turnos": [
                {"inicio": hhmm(t.inicio), "fim": hhmm(t.fim), "horas": t.horas}
                for t in self.turnos
            ],
            "inicio": hhmm(p.inicio),
            "fim": hhmm(p.fim),
            "horas": p.horas,
            "rotulo": p.rotulo,
        }


def _minutos(valor: Any, campo: str, n: int) -> int:
    m = _HORA.match(str(valor or "").strip())
    if not m:
        raise TurnosInvalidos(f"Informe o {campo} do {n}º turno (hora:minuto).")
    return int(m.group(1)) * 60 + int(m.group(2))


def hhmm(minutos: int) -> str:
    return f"{minutos // 60:02d}:{minutos % 60:02d}"


def texto_da_hora(minutos: int) -> str:
    """``17h`` ou ``16h15`` — a grafia da casa nas descrições dos eventos."""
    h, m = divmod(minutos, 60)
    return f"{h}h{m:02d}" if m else f"{h}h"


def ler(bruto: Any) -> Turnos | None:
    """Os turnos do pedido ou do snapshot; ``None`` quando o orçamento não usa o modo (menos de dois turnos).

    Raises:
        TurnosInvalidos: horário fora de ``HH:MM``, fim antes do início (turno que atravessa a meia-noite fica
            fora, premissa P3), turno ou período acima de 4h.
    """
    if not isinstance(bruto, list) or len(bruto) < 2:
        return None
    lidos: list[Turno] = []
    for n, t in enumerate(bruto, start=1):
        t = t if isinstance(t, dict) else {}
        inicio = _minutos(t.get("inicio"), "início", n)
        fim = _minutos(t.get("fim"), "fim", n)
        if fim <= inicio:
            raise TurnosInvalidos(f"O {n}º turno termina antes de começar — confira os horários.")
        turno = Turno(inicio, fim)
        if turno.horas > HORAS_MAXIMAS:
            raise TurnosInvalidos(f"O {n}º turno passa de {HORAS_MAXIMAS} horas.")
        lidos.append(turno)
    turnos = Turnos(tuple(lidos))
    if turnos.periodo.horas > HORAS_MAXIMAS:
        raise TurnosInvalidos(
            f"Do primeiro início ao último fim passa de {HORAS_MAXIMAS} horas — "
            "para isso, use a duração de sempre."
        )
    return turnos


def ler_do_snapshot(snapshot: dict) -> Turnos | None:
    """Leitura tolerante para quem lê um orçamento já salvo: turno estragado vira "sem turnos", nunca erro."""
    try:
        return ler(snapshot.get("turnos"))
    except TurnosInvalidos:
        return None


def turno_do_performer(performer: dict, turnos: Turnos) -> int:
    """O índice do turno do personagem avulso.

    Raises:
        TurnosInvalidos: personagem sem turno ou num turno que não existe.
    """
    indice = performer.get("turno")
    if (
        isinstance(indice, bool)
        or not isinstance(indice, int)
        or not 0 <= indice < len(turnos.turnos)
    ):
        nome = (performer.get("nome") or performer.get("personagem") or "").strip()
        quem = f'"{nome}"' if nome else "cada personagem"
        raise TurnosInvalidos(f"Escolha o turno de {quem}.")
    return indice


def indice_tolerante(performer: dict, turnos: Turnos) -> int | None:
    try:
        return turno_do_performer(performer, turnos)
    except TurnosInvalidos:
        return None


def texto_da_descricao(turnos: Turnos, nomes_por_turno: list[list[str]]) -> str:
    """O bloco que abre a descrição do evento (D4): um turno por linha, com quem está nele."""
    linhas = ["HORÁRIOS SEPARADOS"]
    for t, nomes in zip(turnos.turnos, nomes_por_turno, strict=True):
        quem = " + ".join(nomes) if nomes else "—"
        linhas.append(f"{t.rotulo}: {quem}")
    linhas.append(f"Coordenação: {turnos.periodo.rotulo}")
    return "\n".join(linhas)
