"""O relógio do RH: um ponto só, para o verify poder trocar a hora (feature 363).

Todo o domínio chama ``relogio.agora()`` pelo módulo, nunca ``now_sp()`` direto: a hora da batida é
a regra central (FR-008) e precisa ser testável sem esperar o relógio de parede.
"""

from datetime import date, datetime

from app.constants import now_sp


def agora() -> datetime:
    """Hora de parede de São Paulo, sem fuso anexado."""
    return now_sp()


def hoje() -> date:
    """O dia de São Paulo. Nunca ``date.today()``: o servidor roda em UTC."""
    return agora().date()
