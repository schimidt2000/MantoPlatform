"""Endpoints de ESCRITA do RH (feature 363).

RBAC: Superadmin real (`app/rh/acesso.pode_gerir_rh`), por `_require_rh()` no início de cada view.
O RH cadastra jornada, sede e dias sem expediente, decide pedido de ajuste e ausência, corrige
marcação com motivo e lança férias. Nunca bate o ponto no lugar de ninguém (FR-044): toda correção
é ajuste identificado, com autor.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app import db
from app.api import api_bp
from app.api.rh_read import _pessoa, _require_rh
from app.api_utils import api_login_required, json_error, json_recusa_rh
from app.models import JornadaTrabalho, User
from app.rh import (
    ausencia_ops,
    cadastro_ops,
    ferias_ops,
    folgas_ops,
    jornada_ops,
    ponto_ops,
    rh_leitura,
)
from app.rh.erros import RhRecusa


def _autor() -> User:
    return current_user._get_current_object()  # noqa: SLF001


def _corpo() -> dict[str, Any]:
    dados = request.get_json(silent=True)
    return dados if isinstance(dados, dict) else {}


def _sem_pessoa() -> Any:
    return json_error("Pessoa não encontrada.", 404)


# ── a pessoa e a jornada ────────────────────────────────────────────────────────────────────────


@api_bp.route("/rh/pessoas/<int:pessoa_id>", methods=["PATCH"])
@api_login_required
def api_rh_atualizar_pessoa(pessoa_id: int) -> Any:
    """Liga a ficha de artista e define a regra de férias da pessoa."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    try:
        cadastro_ops.atualizar_pessoa(pessoa, _corpo())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify(rh_leitura.pessoa_detalhe(pessoa))


@api_bp.route("/rh/pessoas/<int:pessoa_id>/jornadas", methods=["POST"])
@api_login_required
def api_rh_criar_jornada(pessoa_id: int) -> Any:
    """Cadastra a jornada a partir de uma data e fecha a vigente na véspera."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    dados = _corpo()
    try:
        jornada = jornada_ops.criar_vigencia(
            pessoa, jornada_ops.data_de(dados.get("inicio_em")), dados.get("dias"), _autor().id
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"jornada": jornada_ops.serializar(jornada)}), 201


@api_bp.route("/rh/jornadas/<int:jornada_id>/encerrar", methods=["POST"])
@api_login_required
def api_rh_encerrar_jornada(jornada_id: int) -> Any:
    """Dá data de fim à jornada vigente."""
    denied = _require_rh()
    if denied is not None:
        return denied
    jornada = db.session.get(JornadaTrabalho, jornada_id)
    if jornada is None:
        return json_error("Jornada não encontrada.", 404)
    try:
        jornada_ops.encerrar(jornada, jornada_ops.data_de(_corpo().get("fim_em")))
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"jornada": jornada_ops.serializar(jornada)})


# ── ponto: pedidos e correções ──────────────────────────────────────────────────────────────────


@api_bp.route("/rh/pedidos/<int:pedido_id>/decidir", methods=["POST"])
@api_login_required
def api_rh_decidir_pedido(pedido_id: int) -> Any:
    """Aceita ou recusa um pedido de ajuste. Aceito, nasce a marcação de ajuste."""
    denied = _require_rh()
    if denied is not None:
        return denied
    dados = _corpo()
    try:
        pedido, marcacao = ponto_ops.decidir_pedido(
            pedido_id,
            aceitar=dados.get("aceitar") is True,
            motivo=dados.get("motivo"),
            autor=_autor(),
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    corpo: dict[str, Any] = {"pedido": rh_leitura.serializar_pedido(pedido)}
    if marcacao is not None:
        corpo["marcacao"] = rh_leitura.serializar_marcacao(marcacao, para_o_rh=True)
    return jsonify(corpo)


@api_bp.route("/rh/pessoas/<int:pessoa_id>/marcacoes", methods=["POST"])
@api_login_required
def api_rh_lancar_marcacao(pessoa_id: int) -> Any:
    """Lança ou corrige uma marcação direto, como ajuste com motivo e autor."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    dados = _corpo()
    evento = dados.get("event_id")
    try:
        marcacao = ponto_ops.lancar_marcacao(
            pessoa,
            dia=dados.get("dia"),
            tipo=dados.get("tipo"),
            hora=dados.get("hora"),
            motivo=dados.get("motivo"),
            autor=_autor(),
            event_id=evento if isinstance(evento, int) and not isinstance(evento, bool) else None,
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"marcacao": rh_leitura.serializar_marcacao(marcacao, para_o_rh=True)}), 201


@api_bp.route("/rh/pessoas/<int:pessoa_id>/faltas", methods=["POST"])
@api_login_required
def api_rh_manter_falta(pessoa_id: int) -> Any:
    """Mantém um dia sem batida como falta: o débito fica e o dia sai das pendências."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    dados = _corpo()
    try:
        falta = ausencia_ops.manter_falta(
            pessoa, dia=dados.get("dia"), motivo=dados.get("motivo"), autor=_autor()
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(falta)}), 201


@api_bp.route("/rh/marcacoes/<int:marcacao_id>/anular", methods=["POST"])
@api_login_required
def api_rh_anular_marcacao(marcacao_id: int) -> Any:
    """Anula uma marcação, com motivo. O registro fica."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        marcacao = ponto_ops.anular(marcacao_id, motivo=_corpo().get("motivo"), autor=_autor())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"marcacao": rh_leitura.serializar_marcacao(marcacao, para_o_rh=True)})


@api_bp.route("/rh/marcacoes/<int:marcacao_id>/revista", methods=["POST"])
@api_login_required
def api_rh_marcacao_revista(marcacao_id: int) -> Any:
    """Marca como vista a batida que pedia revisão. Idempotente."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        marcacao = ponto_ops.marcar_revista(marcacao_id, autor=_autor())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"marcacao": rh_leitura.serializar_marcacao(marcacao, para_o_rh=True)})


# ── ausência ────────────────────────────────────────────────────────────────────────────────────


@api_bp.route("/rh/ausencias/<int:ausencia_id>/decidir", methods=["POST"])
@api_login_required
def api_rh_decidir_ausencia(ausencia_id: int) -> Any:
    """Aceita (abona) ou recusa uma ausência."""
    denied = _require_rh()
    if denied is not None:
        return denied
    dados = _corpo()
    try:
        ausencia = ausencia_ops.decidir(
            ausencia_id,
            aceitar=dados.get("aceitar") is True,
            motivo=dados.get("motivo"),
            autor=_autor(),
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(ausencia, com_pessoa=True)})


@api_bp.route("/rh/pessoas/<int:pessoa_id>/folgas", methods=["POST"])
@api_login_required
def api_rh_lancar_folga(pessoa_id: int) -> Any:
    """O RH lança uma folga combinada para a pessoa, já aceita (feature 396)."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    dados = _corpo()
    try:
        folga = folgas_ops.lancar_folga(
            pessoa,
            inicio=dados.get("inicio"),
            fim=dados.get("fim"),
            motivo=dados.get("motivo"),
            autor=_autor(),
        )
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ausencia": ausencia_ops.serializar(folga, com_pessoa=True)}), 201


# ── férias ──────────────────────────────────────────────────────────────────────────────────────


def _lancar_ferias(pessoa: User, dados: dict[str, Any]) -> None:
    tipo = dados.get("tipo")
    if tipo == "periodo":
        ferias_ops.lancar_periodo(
            pessoa,
            inicio=dados.get("inicio"),
            fim=dados.get("fim"),
            confirmar=dados.get("confirmar") is True,
            autor=_autor(),
        )
    elif tipo == "falta":
        ferias_ops.descontar_falta(pessoa, dia=dados.get("dia"), autor=_autor())
    elif tipo == "ajuste":
        ferias_ops.lancar_ajuste(
            pessoa, dias=dados.get("dias"), motivo=dados.get("motivo"), autor=_autor()
        )
    else:
        raise RhRecusa(
            "Tipo de lançamento inválido.", fields={"tipo": "Tipo de lançamento inválido."}
        )


@api_bp.route("/rh/pessoas/<int:pessoa_id>/ferias", methods=["POST"])
@api_login_required
def api_rh_lancar_ferias(pessoa_id: int) -> Any:
    """Lança período de férias, falta descontada ou ajuste de saldo."""
    denied = _require_rh()
    if denied is not None:
        return denied
    pessoa = _pessoa(pessoa_id)
    if pessoa is None:
        return _sem_pessoa()
    try:
        _lancar_ferias(pessoa, _corpo())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ferias": ferias_ops.resumo(pessoa, para_o_rh=True)}), 201


@api_bp.route("/rh/ferias/<int:lancamento_id>", methods=["DELETE"])
@api_login_required
def api_rh_remover_ferias(lancamento_id: int) -> Any:
    """Remove um lançamento de férias: os dias voltam ao saldo e o registro fica."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        lancamento = ferias_ops.remover(lancamento_id, autor=_autor())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    pessoa = db.session.get(User, lancamento.user_id)
    return jsonify({"ferias": ferias_ops.resumo(pessoa, para_o_rh=True)})


# ── configuração ────────────────────────────────────────────────────────────────────────────────


@api_bp.route("/rh/sede", methods=["PUT"])
@api_login_required
def api_rh_definir_sede() -> Any:
    """Define o ponto da sede no mapa e os raios da sede e do evento."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        cadastro_ops.definir_sede(_corpo())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify(rh_leitura.painel(current_user.has_permission("user.manage")))


@api_bp.route("/rh/regras-do-ponto", methods=["PUT"])
@api_login_required
def api_rh_definir_regras_do_ponto() -> Any:
    """Define acima de quantos minutos a batida pede o motivo e a hora do lembrete do almoço.

    RBAC: Superadmin real (`_require_rh`), como toda a configuração do RH.
    """
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        regras = cadastro_ops.definir_regras(_corpo())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"regras": regras})


@api_bp.route("/rh/sede/do-endereco", methods=["POST"])
@api_login_required
def api_rh_sede_do_endereco() -> Any:
    """A posição do endereço cadastrado da empresa. Não grava: a tela confirma com o `PUT`."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        lat, lng = cadastro_ops.sede_do_endereco()
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"lat": float(lat), "lng": float(lng)})


@api_bp.route("/rh/dias-sem-expediente", methods=["POST"])
@api_login_required
def api_rh_criar_dia_sem_expediente() -> Any:
    """Cadastra um feriado ou recesso, que vale para toda a equipe."""
    denied = _require_rh()
    if denied is not None:
        return denied
    dados = _corpo()
    try:
        dia = cadastro_ops.criar_dia_sem_expediente(dados.get("dia"), dados.get("nome"), _autor())
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"dia": dia}), 201


@api_bp.route("/rh/dias-sem-expediente/<int:dia_id>", methods=["DELETE"])
@api_login_required
def api_rh_remover_dia_sem_expediente(dia_id: int) -> Any:
    """Remove um dia sem expediente."""
    denied = _require_rh()
    if denied is not None:
        return denied
    try:
        cadastro_ops.remover_dia_sem_expediente(dia_id)
    except RhRecusa as exc:
        return json_recusa_rh(exc)
    return jsonify({"ok": True})
