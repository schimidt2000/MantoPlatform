"""Distância e posição do evento (feature 363).

Quem decide "dentro ou fora do local" é o servidor: o navegador só informa a posição lida. A
posição da sede nunca sai daqui para quem bate ponto.
"""

from __future__ import annotations

import math
from datetime import timedelta
from decimal import Decimal

from sqlalchemy.exc import IntegrityError

from app import db, maps
from app.models import CalendarEvent, EventoPosicao
from app.rh import constantes as K
from app.rh import relogio

_RAIO_DA_TERRA_M = 6_371_000

Posicao = tuple[Decimal, Decimal]


def distancia_m(lat1: float, lng1: float, lat2: float, lng2: float) -> int:
    """Distância em metros entre dois pontos, pela fórmula de haversine."""
    f1, f2 = math.radians(float(lat1)), math.radians(float(lat2))
    df = f2 - f1
    dl = math.radians(float(lng2) - float(lng1))
    a = math.sin(df / 2) ** 2 + math.cos(f1) * math.cos(f2) * math.sin(dl / 2) ** 2
    return round(2 * _RAIO_DA_TERRA_M * math.asin(min(1.0, math.sqrt(a))))


def posicao_valida(lat: object, lng: object) -> Posicao | None:
    """``(lat, lng)`` em ``Decimal`` se os dois são números dentro da faixa; senão ``None``."""
    try:
        la, lo = Decimal(str(lat)), Decimal(str(lng))
    except (ArithmeticError, ValueError, TypeError):
        return None
    if not (la.is_finite() and lo.is_finite()):
        return None
    if not (-90 <= la <= 90 and -180 <= lo <= 180):
        return None
    return la.quantize(Decimal("0.000001")), lo.quantize(Decimal("0.000001"))


def posicao_do_evento(evento: CalendarEvent) -> Posicao | None:
    """A coordenada do endereço do evento, do cache ou do mapa. ``None`` = o mapa não achou.

    O resultado fica em ``evento_posicoes`` e vale enquanto o endereço não muda. "Não achou" é
    reconsultado depois de ``REGEOCODE_HORAS``. Não comita: quem chama comita.
    """
    endereco = (evento.location or "").strip()
    if not endereco:
        return None
    linha = db.session.get(EventoPosicao, evento.id)
    agora = relogio.agora()
    if linha is not None and (linha.endereco or "") == endereco:
        if linha.lat is not None and linha.lng is not None:
            return linha.lat, linha.lng
        if agora - linha.consultado_em < timedelta(hours=K.REGEOCODE_HORAS):
            return None
    achada = maps.coordenadas_do_endereco(endereco)
    _guardar(evento.id, endereco, achada, linha)
    return achada


def _guardar(
    event_id: int, endereco: str, achada: Posicao | None, linha: EventoPosicao | None
) -> None:
    lat, lng = achada if achada else (None, None)
    if linha is not None:
        linha.endereco, linha.lat, linha.lng = endereco[:500], lat, lng
        linha.consultado_em = relogio.agora()
        db.session.flush()
        return
    try:
        with db.session.begin_nested():
            db.session.add(
                EventoPosicao(
                    event_id=event_id,
                    endereco=endereco[:500],
                    lat=lat,
                    lng=lng,
                    consultado_em=relogio.agora(),
                )
            )
            db.session.flush()
    except IntegrityError:
        # Outra requisição consultou o mesmo evento primeiro: o resultado dela já vale.
        pass
