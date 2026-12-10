"""Endpoints de LEITURA da hora extra no dia do evento (feature 374).

`POST` porque o corpo leva o tempo e as vagas marcadas, mas nenhum dos dois grava: a conta é refeita a
cada mudança na tela (FR-015). O núcleo é `app/calendar/hora_extra_ops.py`.

RBAC, pelo papel real, no início de cada view: o cálculo abre para Casting, Comercial, Financeiro e
Superadmin; a prévia das Configurações de Preços, só para o Superadmin. O que cada um recebe segue
`_role_flags` (e o "Ver como"): o Casting nunca recebe valor de cliente — a chave não existe na
resposta.
"""

from typing import Any

from flask import jsonify, request, session
from flask_login import current_user

from app.api import api_bp
from app.api.agenda_read import _role_flags
from app.api_utils import api_login_required, json_error
from app.calendar import hora_extra_ops
from app.constants import RoleName
from app.models import CalendarEvent
from app.orcamento import settings as _cfg

_PODEM_CALCULAR = (RoleName.CASTING, RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN)


def _tem_papel(*papeis: str) -> bool:
    return any(r.name.upper() in papeis for r in current_user.roles)


def flags_de_quem_pede() -> dict[str, bool]:
    """As flags de visibilidade do usuário atual, com o "Ver como" (FR-031)."""
    return _role_flags(current_user, session.get("impersonate_role"))


def ler_pedido(body: dict) -> tuple[int | None, list[int] | None, Any]:
    """`(minutos, role_ids, erro)` do corpo; `erro` é a resposta 400 pronta quando o corpo é inválido.

    `role_ids` ausente = todas as vagas que entram na conta; lista vazia = ninguém marcado.
    """
    minutos = hora_extra_ops.validar_minutos(body.get("minutos"))
    if minutos is None:
        frase = "Informe o tempo em blocos de 30 minutos, de 30 minutos a 4 horas."
        return None, None, json_error(frase, 400, fields={"minutos": frase})
    bruto = body.get("role_ids")
    if bruto is None:
        return minutos, None, None
    if not isinstance(bruto, list) or any(
        isinstance(i, bool) or not isinstance(i, int) for i in bruto
    ):
        frase = "Lista de pessoas inválida."
        return None, None, json_error(frase, 400, fields={"role_ids": frase})
    return minutos, bruto, None


def resposta_da_recusa(exc: hora_extra_ops.HoraExtraRecusada) -> Any:
    return json_error(exc.mensagem, exc.status, fields=exc.fields, codigo=exc.codigo)


@api_bp.route("/events/<int:event_id>/hora-extra/calcular", methods=["POST"])
@api_login_required
def api_hora_extra_calcular(event_id: int) -> Any:
    """Calcula a hora extra do evento, sem gravar. Corpo: `{"minutos": 120, "role_ids": [..]}`.

    409 `antes_do_dia` (a regra vale no dia do evento) ou `fora_do_escopo` (cancelado, grupo,
    EducaManto, sem valor de venda, produto de tabela, coral, ninguém com cachê).
    """
    if not _tem_papel(*_PODEM_CALCULAR):
        return json_error("Sem permissão", 403)
    event = CalendarEvent.query.get(event_id)
    if event is None:
        return json_error("Evento não encontrado", 404)
    minutos, role_ids, erro = ler_pedido(request.get_json(silent=True) or {})
    if erro is not None:
        return erro
    codigo, motivo = hora_extra_ops.elegibilidade(event)
    if codigo:
        return json_error(motivo, 409, codigo=codigo)
    conta = hora_extra_ops.calcular(event, minutos, set(role_ids) if role_ids is not None else None)
    return jsonify(hora_extra_ops.serializar_conta(conta, flags_de_quem_pede()))


@api_bp.route("/orcamento/hora-extra/previa", methods=["POST"])
@api_login_required
def api_hora_extra_previa() -> Any:
    """A hora extra das funções mais comuns com os números em teste nas Configurações de Preços.

    Corpo: `{"ajuste": 1.0, "markup": 1.5}`. Não grava; a faixa de cada número é a do salvar.
    """
    if not _tem_papel(RoleName.SUPERADMIN):
        return json_error("Sem permissão", 403)
    try:
        numeros = _cfg.validar_hora_extra(request.get_json(silent=True) or {})
    except _cfg.SettingsValidationError as exc:
        return json_error(exc.message, 400, fields=exc.fields)
    return jsonify({"linhas": hora_extra_ops.previa(numeros["ajuste"], numeros["markup"])})
