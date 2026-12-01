"""Integração com o Google Maps — fonte única (features 076 e 195).

Reutilizado pela calculadora de orçamento, pelo EducaManto e pelo formulário de eventos, evitando
duplicar a integração com a Distance Matrix API (`distance_km_ida`) e com a Places Autocomplete API
(`address_autocomplete`). A chave nunca sai do servidor: o frontend só fala com os endpoints
`/api/*` que chamam estas funções.
"""
import logging
import math
import os

logger = logging.getLogger(__name__)

#: Mínimo de caracteres antes de consultar o Places — evita queimar quota com 1–2 letras.
AUTOCOMPLETE_MIN_CHARS = 3
#: Teto de sugestões devolvidas ao frontend (o Places já devolve no máximo 5).
AUTOCOMPLETE_MAX_RESULTS = 5

#: Prazo de cada chamada ao Google, em segundos. SEM isto o `googlemaps.Client` nasce com
#: `timeout=None` e repassa `None` ao `requests`, ou seja **espera para sempre** — uma lentidão
#: do `maps.googleapis.com` seguraria threads do gunicorn indefinidamente (mesma assinatura do
#: incidente de 26/08/2026, sem envolver mídia nenhuma).
_GMAPS_TIMEOUT = 10
#: Teto do laço de retentativa da própria biblioteca (default dela: 60s).
_GMAPS_RETRY_TIMEOUT = 20


def _api_key() -> str:
    """Chave do Google Maps: ``SiteSetting.google_maps_api_key`` ou ``GOOGLE_MAPS_API_KEY``."""
    from app.models import SiteSetting

    setting = SiteSetting.query.get(1)
    return (setting.google_maps_api_key if setting else "") or os.getenv("GOOGLE_MAPS_API_KEY", "")


def distance_km_ida(endereco: str):
    """Distância de carro (só ida) do endereço-base da Manto até ``endereco``.

    Origem = ``SiteSetting.manto_address``; chave da API = ``SiteSetting.google_maps_api_key`` ou
    a variável de ambiente ``GOOGLE_MAPS_API_KEY``. O valor é arredondado para cima (km inteiro).

    Args:
        endereco: Endereço de destino informado pelo usuário.

    Returns:
        Tupla ``(km_ida, error, http_status)``. Em sucesso: ``(int, None, 200)``. Em erro:
        ``(None, "mensagem amigável", status_http)``.
    """
    from app.models import SiteSetting

    setting = SiteSetting.query.get(1)
    api_key = _api_key()
    if not api_key:
        return None, "Google Maps não configurado. Configure a API Key em Admin → Configurações.", 503

    origin = setting.manto_address if setting and setting.manto_address else ""
    if not origin:
        return None, "Endereço da Manto não configurado em Configurações.", 503

    endereco = (endereco or "").strip()
    if not endereco:
        return None, "Endereço não informado.", 400

    try:
        import googlemaps

        gmaps = googlemaps.Client(key=api_key, timeout=_GMAPS_TIMEOUT, retry_timeout=_GMAPS_RETRY_TIMEOUT)
        result = gmaps.distance_matrix(origin, endereco, mode="driving")
        element = result["rows"][0]["elements"][0]
        if element["status"] != "OK":
            return None, "Endereço não encontrado pelo Google Maps.", 400
        km_ida = math.ceil(element["distance"]["value"] / 1000)
        return km_ida, None, 200
    except ImportError:
        return None, "Biblioteca googlemaps não instalada.", 503
    except Exception as exc:  # noqa: BLE001 — vira mensagem amigável; erro real fica no retorno
        return None, f"Erro ao consultar Google Maps: {exc}", 500


def cidade_do_endereco(endereco: str) -> tuple[str | None, str | None]:
    """Município e UF de um endereço pelo Geocoding do Google (hotfix 239b).

    Existe porque a classificação "fora de SP" só sabia ler CEP (ViaCEP) ou a palavra "São Paulo"
    no texto — e endereço real de festa é "Buffet X - Alphaville" ou "Fazenda Y, Porto Feliz":
    55 dos 104 eventos futuros estavam "desconhecidos" em 02/09/2026, e o carrinho de transporte
    não aparecia neles. Município vem de ``administrative_area_level_2`` (é assim que o Google
    modela cidade no Brasil), com ``locality`` como segunda opção.

    Args:
        endereco: Endereço livre, como está no evento.

    Returns:
        ``(municipio, uf)`` — qualquer um pode ser ``None``; ``(None, None)`` quando não há chave,
        o Google não reconhece o endereço ou a resposta não traz cidade (ex.: só o estado).
    """
    termo = (endereco or "").strip()
    api_key = _api_key()
    if not termo or not api_key:
        return None, None
    try:
        import googlemaps

        gmaps = googlemaps.Client(key=api_key, timeout=_GMAPS_TIMEOUT, retry_timeout=_GMAPS_RETRY_TIMEOUT)
        resultados = gmaps.geocode(termo, region="br", language="pt-BR")
    except ImportError:
        return None, None
    except Exception as exc:  # noqa: BLE001 — classificação é opcional; o erro real vai para o log
        logger.warning("Falha no Geocoding para %r: %s", termo, exc)
        return None, None

    for resultado in resultados or []:
        componentes = resultado.get("address_components", [])
        cidade = _componente(componentes, "administrative_area_level_2") or _componente(
            componentes, "locality"
        )
        uf = _componente(componentes, "administrative_area_level_1", curto=True)
        if cidade:
            return cidade, uf
    return None, None


def coordenadas_do_endereco(endereco: str):
    """Latitude e longitude de um endereço pelo Geocoding do Google (feature 363).

    Usada para saber onde fica o evento (batida do ponto no evento) e a sede. Mesmo cliente e mesma
    chave de ``cidade_do_endereco``; aqui o que interessa é a ``geometry.location`` do primeiro
    resultado. Quem chama guarda o resultado: não se consulta o mapa a cada batida.

    Args:
        endereco: Endereço livre, como está no evento ou nas configurações.

    Returns:
        ``(lat, lng)`` em ``Decimal`` com 6 casas, ou ``None`` quando não há chave, o Google não
        reconhece o endereço ou a consulta falha.
    """
    from decimal import Decimal

    termo = (endereco or "").strip()
    api_key = _api_key()
    if not termo or not api_key:
        return None
    try:
        import googlemaps

        gmaps = googlemaps.Client(key=api_key, timeout=_GMAPS_TIMEOUT, retry_timeout=_GMAPS_RETRY_TIMEOUT)
        resultados = gmaps.geocode(termo, region="br", language="pt-BR")
    except ImportError:
        return None
    except Exception as exc:  # noqa: BLE001 — sem posição a batida é recusada; o erro real vai para o log
        logger.warning("Falha no Geocoding (coordenadas) para %r: %s", termo, exc)
        return None

    for resultado in resultados or []:
        ponto = (resultado.get("geometry") or {}).get("location") or {}
        if "lat" in ponto and "lng" in ponto:
            casas = Decimal("0.000001")
            return Decimal(str(ponto["lat"])).quantize(casas), Decimal(str(ponto["lng"])).quantize(casas)
    return None


def _componente(componentes: list, tipo: str, *, curto: bool = False) -> str | None:
    """Nome (longo ou curto) do primeiro `address_component` que tem ``tipo`` em `types`."""
    for componente in componentes:
        if tipo in componente.get("types", []):
            return componente.get("short_name" if curto else "long_name") or None
    return None


def address_autocomplete(
    query: str,
    session_token: str | None = None,
) -> tuple[list[dict[str, str]] | None, str | None, int]:
    """Sugestões de endereço do Google Places Autocomplete, restritas ao Brasil (feature 195).

    Proxy de servidor: a ``google_maps_api_key`` fica no backend e o frontend só recebe a lista
    simplificada — nunca a chave. Consultas com menos de ``AUTOCOMPLETE_MIN_CHARS`` caracteres
    devolvem lista vazia sem chamar o Google (economia de quota), o que é sucesso, não erro.

    Args:
        query: Texto digitado pelo usuário.
        session_token: Token de sessão do Places (opcional), que agrupa as teclas digitadas de uma
            mesma busca em uma única cobrança no billing do Google.

    Returns:
        Tupla ``(sugestoes, error, http_status)``. Em sucesso:
        ``([{"description": ..., "place_id": ...}], None, 200)``. Em erro:
        ``(None, "mensagem amigável", status_http)``.
    """
    termo = (query or "").strip()
    if len(termo) < AUTOCOMPLETE_MIN_CHARS:
        return [], None, 200

    api_key = _api_key()
    if not api_key:
        return None, "Google Maps não configurado. Configure a API Key em Admin → Configurações.", 503

    try:
        import googlemaps

        gmaps = googlemaps.Client(key=api_key, timeout=_GMAPS_TIMEOUT, retry_timeout=_GMAPS_RETRY_TIMEOUT)
        predictions = gmaps.places_autocomplete(
            termo,
            session_token=session_token,
            language="pt-BR",
            components={"country": ["br"]},
        )
    except ImportError:
        return None, "Biblioteca googlemaps não instalada.", 503
    except Exception as exc:  # noqa: BLE001 — vira mensagem amigável; o erro real vai para o log
        logger.warning("Falha no Places Autocomplete para %r: %s", termo, exc)
        return None, "Não foi possível buscar endereços no Google Maps agora.", 502

    sugestoes = [
        {
            "description": p.get("description", ""),
            "place_id": p.get("place_id", ""),
        }
        for p in (predictions or [])
        if p.get("description")
    ]
    return sugestoes[:AUTOCOMPLETE_MAX_RESULTS], None, 200
