"""Endpoints de ESCRITA do ponto de cada um (feature 363).

RBAC: usuário logado com jornada vigente (`app/rh/acesso.bate_ponto`), sempre sobre os próprios
dados. A pessoa bate, pede ajuste, avisa e cancela ausência; nunca edita nem apaga marcação
(FR-015). Recurso de outra pessoa devolve 404. A hora é sempre a do servidor: nenhum corpo aceita
hora de batida. Desde a 376 a pessoa também liga e desliga os próprios lembretes do ponto.
"""

from typing import Any

from flask import jsonify, request

from app.api import api_bp
from app.api.ponto_read import _eu, _require_ponto
from app.api_utils import api_login_required, json_recusa_rh
from app.rh import ausencia_ops, lembrete_ops, ponto_ops, rh_leitura
from app.rh.erros import RhRecusa, campo


def _inteiro(valor: Any) -> int | None:
    """Id vindo do corpo: aceita número ou texto numérico; o resto vira ``None``."""
    if isinstance(valor, bool):
        return None
    if isinstance(valor, int):
        return valor
    return int(valor) if isinstance(valor, str) and valor.isdigit() else None


@api_bp.route("/ponto/ciencia", methods=["POST"])
@api_login_required
def api_ponto_ciencia() -> Any:
    """Guarda que a pessoa leu o aviso de coleta da localização. Idempotente."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    quando = ponto_ops.dar_ciencia(_eu())
    return jsonify({"ciencia_em": quando.isoformat(timespec="minutes")})


@api_bp.route("/ponto/marcacoes", methods=["POST"])
@api_login_required
def api_ponto_bater() -> Any:
    """Bate o ponto. Fora do local, sem localização ou fora do horário do evento: 409 com `codigo`."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    dados = request.get_json(silent=True) or {}
    eu = _eu()
    try:
        marcacao, criada = ponto_ops.bater(
            eu,
            tipo=dados.get("tipo"),
            lat=dados.get("lat"),
            lng=dados.get("lng"),
            precisao_m=dados.get("precisao_m"),
            event_id=_inteiro(dados.get("event_id")) if dados.get("event_id") is not None else None,
            justificativa=dados.get("justificativa"),
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    corpo = {
        "marcacao": rh_leitura.serializar_marcacao(marcacao),
        "hoje": rh_leitura.hoje_de(eu),
    }
    return jsonify(corpo), 201 if criada else 200


@api_bp.route("/ponto/lembretes", methods=["PUT"])
@api_login_required
def api_ponto_lembretes() -> Any:
    """Liga ou desliga os lembretes do ponto no celular (feature 376). Só a preferência: os
    aparelhos registrados ficam como estão.

    RBAC: logado com jornada vigente (`_require_ponto`), sempre sobre si.
    """
    denied = _require_ponto()
    if denied is not None:
        return denied
    dados = request.get_json(silent=True) or {}
    ligado = dados.get("ligado") if isinstance(dados, dict) else None
    if not isinstance(ligado, bool):
        return json_recusa_rh(campo("ligado", "Escolha ligar ou desligar os lembretes."))
    return jsonify({"lembretes": {"ligado": lembrete_ops.ligar(_eu(), ligado)}})


@api_bp.route("/ponto/pedidos", methods=["POST"])
@api_login_required
def api_ponto_pedir_ajuste() -> Any:
    """Pede ao RH o ajuste de uma batida: o caminho de quem foi barrado ou esqueceu."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    dados = request.get_json(silent=True) or {}
    try:
        pedido = ponto_ops.pedir_ajuste(
            _eu(),
            dia=dados.get("dia"),
            tipo=dados.get("tipo"),
            hora=dados.get("hora"),
            motivo=dados.get("motivo"),
            event_id=_inteiro(dados.get("event_id")) if dados.get("event_id") is not None else None,
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"pedido": rh_leitura.serializar_pedido(pedido)}), 201


@api_bp.route("/ponto/pedidos/<int:pedido_id>", methods=["DELETE"])
@api_login_required
def api_ponto_cancelar_pedido(pedido_id: int) -> Any:
    """Cancela o próprio pedido enquanto o RH não decidiu."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    try:
        pedido = ponto_ops.cancelar_pedido(_eu(), pedido_id)
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"pedido": rh_leitura.serializar_pedido(pedido)})


@api_bp.route("/ponto/ausencias", methods=["POST"])
@api_login_required
def api_ponto_avisar_ausencia() -> Any:
    """Avisa uma ausência (multipart), com zero ou mais anexos."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    form = request.form
    try:
        ausencia = ausencia_ops.avisar(
            _eu(),
            tipo=form.get("tipo"),
            inicio=form.get("inicio"),
            fim=form.get("fim"),
            hora_inicio=form.get("hora_inicio"),
            hora_fim=form.get("hora_fim"),
            motivo=form.get("motivo"),
            arquivos=request.files.getlist("anexos"),
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(ausencia)}), 201


@api_bp.route("/ponto/ausencias/<int:ausencia_id>/anexos", methods=["POST"])
@api_login_required
def api_ponto_anexar(ausencia_id: int) -> Any:
    """Anexa o atestado depois, enquanto o RH não decidiu."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    try:
        ausencia = ausencia_ops.anexar(_eu(), ausencia_id, request.files.getlist("anexos"))
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(ausencia)}), 201


@api_bp.route("/ponto/ausencias/<int:ausencia_id>", methods=["DELETE"])
@api_login_required
def api_ponto_cancelar_ausencia(ausencia_id: int) -> Any:
    """Cancela a própria ausência enquanto o RH não decidiu."""
    denied = _require_ponto()
    if denied is not None:
        return denied
    try:
        ausencia = ausencia_ops.cancelar(_eu(), ausencia_id)
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(ausencia)})
