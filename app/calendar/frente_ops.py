"""A frente de negócio do evento (features 348 e 369): a única leitura, em Python e em SQL.

A frente é campo do evento (``calendar_events.frente``, FK ``marketing_frentes``), escolhido na aba Comercial.
Sem ela, vale a **sugestão**. A primeira regra que vale decide:

1. pelo título (tipo vem do prefixo do título): ``(EDU`` ou tipo ``EDUCAMANTO`` → educamanto; tipo ``CORP`` →
   corporativo; tipo ``VM``/``VIRTUAL`` → loja; "15 anos" ou "debut" → quinze_anos; "casamento", "noiv" ou
   "bodas" → casamento;
2. pelo formulário ligado mais recente (369): formulário corporativo → corporativo; idade do aniversariante
   até 12 → festas (infantil), 15 → quinze_anos, 18 ou mais → adulta. Vale o primeiro número da resposta;
3. **por exclusão**: o resto → festas. Esta não é gravada sozinha: quem registra a venda escolhe. 13, 14, 16 e
   17 anos caem aqui de propósito: festa de adolescente pode ser de qualquer jeito.

As regras 1 e 2 são **certas** (a aba Comercial já abre marcada). Quem lê usa ``frente_do_evento`` (Python) ou
``frente_sql`` (SQL): a gravada, e na falta dela a sugestão. As duas têm de dar o mesmo em todo evento (o
verify da 369 compara). Consumidores: o painel da 345 (``comando_ops.frente_venda_sql``) e a venda atribuída
da 351.
"""

from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from typing import Any

from sqlalchemy import Integer, case, cast, func, or_, select

from app import db
from app.constants import MARKETING_FRENTES
from app.models import CalendarEvent, FormResponse

QUINZE_REGEX = "(15 anos|debut)"
CASAMENTO_REGEX = "(casamento|noiv|bodas)"
_QUINZE = re.compile(QUINZE_REGEX, re.IGNORECASE)
_CASAMENTO = re.compile(CASAMENTO_REGEX, re.IGNORECASE)
FRENTE_PADRAO = "festas"
ORIGEM_TITULO = "titulo"
ORIGEM_FORMULARIO = "formulario"

# A idade no formulário de pré-contrato. A chave estável é a da 123; as respostas anteriores (e as que vieram
# com outra chave) são achadas pelo rótulo, que nunca mudou.
CHAVE_IDADE = "idade_aniversariante"
ROTULO_IDADE = "Idade a Completar do Aniversariante"
IDADE_INFANTIL_ATE = 12
IDADE_ADULTA_DESDE = 18
# Mesma busca no texto do JSON (``data`` é gravado com ``ensure_ascii=False`` e ``", "`` entre os itens):
# o valor que vem depois da chave + rótulo, ou depois só do rótulo (resposta sem chave).
_IDADE_SQL = f'(?:"{CHAVE_IDADE}", "[^"]*"|"{ROTULO_IDADE}"), "([^"]*)"'
_NUMERO = re.compile(r"\d{1,3}")
_NUMERO_SQL = r"\d{1,3}"
TEXTO_FRENTE_INVALIDA = "Selecione uma frente da lista."
TEXTO_FRENTE_OBRIGATORIA = "Selecione a frente da venda."


class FrenteInvalida(ValueError):
    """A frente pedida não é uma das frentes."""


def opcoes() -> list[dict[str, str]]:
    """As frentes na ordem do painel (345), para o seletor da aba Comercial."""
    return [{"slug": slug, "rotulo": rotulo} for slug, rotulo in MARKETING_FRENTES.items()]


def _pelo_titulo(titulo: str | None, event_type: str | None) -> str | None:
    """Regra 1: a frente que o título (e o tipo, que vem do prefixo dele) diz com certeza, ou ``None``."""
    titulo = titulo or ""
    tipo = event_type or ""
    if titulo.lower().startswith("(edu") or tipo == "EDUCAMANTO":
        return "educamanto"
    if tipo == "CORP":
        return "corporativo"
    if tipo in ("VM", "VIRTUAL"):
        return "loja"
    if _QUINZE.search(titulo):
        return "quinze_anos"
    if _CASAMENTO.search(titulo):
        return "casamento"
    return None


def sugestao(titulo: str | None, event_type: str | None) -> tuple[str, bool]:
    """A frente só pelo título e se ela é certa (``False`` = caiu em festas por exclusão).

    É a regra da criação do evento (``gravar_na_criacao``): o formulário só se liga depois.
    """
    pelo_titulo = _pelo_titulo(titulo, event_type)
    if pelo_titulo:
        return pelo_titulo, True
    return FRENTE_PADRAO, False


def frente_pela_idade(texto: str | None) -> str | None:
    """Regra 2: a frente pela idade do aniversariante ("4 anos", "Chloe (6), Lucca (4)" → o primeiro número)."""
    achado = _NUMERO.search(texto or "")
    if not achado:
        return None
    idade = int(achado.group())
    if idade <= IDADE_INFANTIL_ATE:
        return "festas"
    if idade == 15:
        return "quinze_anos"
    if idade >= IDADE_ADULTA_DESDE:
        return "adulta"
    return None


def _idade_no_formulario(resposta: Any) -> str | None:
    """O texto da idade na resposta: pela chave da 123 ou, sem ela, pelo rótulo. O primeiro campo que casa vale."""
    for secao in resposta.data_sections:
        for campo in secao.get("campos", []) if isinstance(secao, dict) else []:
            if not isinstance(campo, (list, tuple)):
                continue
            if len(campo) >= 3 and (campo[0] == CHAVE_IDADE or campo[1] == ROTULO_IDADE):
                return str(campo[2] or "")
            if len(campo) == 2 and campo[0] == ROTULO_IDADE:
                return str(campo[1] or "")
    return None


def pelo_formulario(respostas: Any) -> str | None:
    """Regra 2 em Python: o formulário ligado mais recente diz a frente, ou ``None``."""
    respostas = list(respostas or [])
    if not respostas:
        return None
    recente = max(respostas, key=lambda r: (r.created_at, r.id))
    if recente.form_type == "corporativo":
        return "corporativo"
    return frente_pela_idade(_idade_no_formulario(recente))


def _pelo_formulario_sql() -> Any:
    """Regra 2 em SQL: subconsulta no formulário ligado mais recente do evento (a mesma de ``pelo_formulario``)."""
    idade = cast(func.substring(func.substring(FormResponse.data, _IDADE_SQL), _NUMERO_SQL), Integer)
    frente = case(
        (FormResponse.form_type == "corporativo", "corporativo"),
        (idade <= IDADE_INFANTIL_ATE, "festas"),
        (idade == 15, "quinze_anos"),
        (idade >= IDADE_ADULTA_DESDE, "adulta"),
        else_=None,
    )
    return (
        select(frente)
        .where(FormResponse.event_id == CalendarEvent.id)
        .order_by(FormResponse.created_at.desc(), FormResponse.id.desc())
        .limit(1)
        .correlate(CalendarEvent)
        .scalar_subquery()
    )


def _regra_sql() -> Any:
    """A sugestão em SQL — a mesma de ``sugestao_do_evento`` (o verify compara as duas em todo evento)."""
    titulo = func.coalesce(CalendarEvent.title, "")
    tipo = func.coalesce(CalendarEvent.event_type, "")
    return case(
        (or_(titulo.ilike("(EDU%"), tipo == "EDUCAMANTO"), "educamanto"),
        (tipo == "CORP", "corporativo"),
        (tipo.in_(("VM", "VIRTUAL")), "loja"),
        (titulo.op("~*")(QUINZE_REGEX), "quinze_anos"),
        (titulo.op("~*")(CASAMENTO_REGEX), "casamento"),
        else_=func.coalesce(_pelo_formulario_sql(), FRENTE_PADRAO),
    )


def sugestao_do_evento(event: Any) -> tuple[str, bool, str | None]:
    """A sugestão completa: ``(frente, certa, origem)``, com origem ``titulo``, ``formulario`` ou ``None``."""
    pelo_titulo = _pelo_titulo(event.title, event.event_type)
    if pelo_titulo:
        return pelo_titulo, True, ORIGEM_TITULO
    pelo_form = pelo_formulario(getattr(event, "form_responses", None))
    if pelo_form:
        return pelo_form, True, ORIGEM_FORMULARIO
    return FRENTE_PADRAO, False, None


def frente_sql() -> Any:
    """Expressão SQL da frente do evento: a gravada ou, na falta dela, a sugestão.

    Não resolve o satélite (lê as colunas da própria linha): filtre ``group_leader_id IS NULL``, como a
    venda da 345 já faz.
    """
    return func.coalesce(CalendarEvent.frente, _regra_sql())


def frente_do_evento(event: Any) -> dict[str, Any]:
    """A frente do evento para a tela e para a 351.

    Returns:
        ``frente`` (slug), ``rotulo``, ``definida`` (alguém escolheu), ``sugestao``, ``sugestao_certa``,
        ``sugestao_origem`` (``titulo``, ``formulario`` ou ``None`` na exclusão; 369) e ``opcoes``. O satélite
        responde com o principal.
    """
    alvo = event
    if getattr(event, "group_leader_id", None):
        alvo = event.group_leader or db.session.get(CalendarEvent, event.group_leader_id) or event
    sugerida, certa, origem = sugestao_do_evento(alvo)
    frente = alvo.frente or sugerida
    return {
        "frente": frente,
        "rotulo": MARKETING_FRENTES.get(frente, frente),
        "definida": alvo.frente is not None,
        "sugestao": sugerida,
        "sugestao_certa": certa,
        "sugestao_origem": origem,
        "opcoes": opcoes(),
    }


def validar(valor: Any) -> str | None:
    """A frente do corpo: um slug das frentes, ou ``None`` (vazio).

    Raises:
        FrenteInvalida: texto fora da lista, ou valor que não é texto.
    """
    if valor is None or valor == "":
        return None
    if not isinstance(valor, str) or valor not in MARKETING_FRENTES:
        raise FrenteInvalida(TEXTO_FRENTE_INVALIDA)
    return valor


def falta_na_venda(frente: str | None, venda: Any, cortesia: bool) -> bool:
    """Venda de verdade (valor > 0, sem cortesia) sem frente nenhuma? Então a aba Comercial recusa."""
    if frente or cortesia:
        return False
    try:
        return Decimal(str(venda)) > 0
    except (InvalidOperation, ValueError):
        return False


def gravar_na_criacao(event: Any, frente: str | None) -> None:
    """Na criação do evento: a frente escolhida; sem ela, só a sugestão certa pelo título (FR-021). Não comita.

    A sugestão por exclusão ("festas") fica sem gravar: é ela que punha a festa adulta e o 15 anos sem a
    palavra certa na festa infantil. A aba Comercial pede a escolha. O formulário se liga depois da criação, e
    a sugestão por ele é lida na hora, nunca gravada sozinha (369).
    """
    if frente:
        event.frente = frente
        return
    sugerida, certa = sugestao(event.title, event.event_type)
    if certa:
        event.frente = sugerida
