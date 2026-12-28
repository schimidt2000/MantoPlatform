"""Valores fechados de cachê por pessoa (feature 401).

Leitura: Superadmin, Casting e Financeiro, que já veem cachê (limite, tabela e venda só para o
Superadmin; o corte é do núcleo). Escrita: só o Superadmin pelo papel real, então "Ver como" não dá
escrita. O endpoint confere o papel, chama ``app/financeiro/valor_fechado_ops.py``, audita e comita; os
convites saem depois do commit.
"""

from collections.abc import Callable
from typing import Any

from flask import current_app, jsonify, request
from flask_login import current_user
from sqlalchemy.exc import IntegrityError

from app import db
from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.constants import RoleName
from app.financeiro import valor_fechado_ops as ops
from app.money import format_brl
from app.utils import audit

_LEEM = (RoleName.SUPERADMIN, RoleName.CASTING, RoleName.FINANCEIRO)


def _tem_papel(*nomes: str) -> bool:
    alvo = {n.upper() for n in nomes}
    return any(r.name.upper() in alvo for r in current_user.roles)


def _pode_editar() -> bool:
    return _tem_papel(RoleName.SUPERADMIN)


def _exigir_leitura() -> Any:
    return None if _tem_papel(*_LEEM) else json_error("Sem permissão", 403)


def _exigir_escrita() -> Any:
    if _pode_editar():
        return None
    return json_error("Só o Superadmin altera valores fechados.", 403)


def erro_do_valor_fechado(erro: ops.ValorFechadoErro) -> Any:
    """Traduz a recusa do núcleo no envelope da API (também usada por outras rotas)."""
    db.session.rollback()
    extra = {"code": erro.codigo} if erro.codigo else {}
    return json_error(erro.mensagem, erro.status, erro.fields, **extra)


def _corpo() -> dict:
    dados = request.get_json(silent=True)
    return dados if isinstance(dados, dict) else {}


def _detalhe(pacote_id: int) -> dict:
    superadmin = _pode_editar()
    return {**ops.detalhar(pacote_id, superadmin=superadmin), "pode_editar": superadmin}


def _escrever(ato: Callable[[], Any], depois: Callable[[Any], Any]) -> Any:
    """Roda o ato numa transação e responde; recusa e corrida viram erro sem gravar nada."""
    negado = _exigir_escrita()
    if negado:
        return negado
    try:
        resultado = ato()
        db.session.commit()
    except ops.ValorFechadoErro as erro:
        return erro_do_valor_fechado(erro)
    except IntegrityError:
        db.session.rollback()
        return json_error("O pacote mudou enquanto você salvava. Recarregue a tela.", 409)
    return depois(resultado)


def _avisar(avisar: ops.Avisar) -> None:
    try:
        ops.mandar_avisos(avisar, autor_nome=current_user.name)
    except Exception:  # noqa: BLE001 — o e-mail nunca desfaz a gravação já comitada
        db.session.rollback()
        current_app.logger.exception("[401] falha ao avisar as pessoas do valor fechado")


def _autor() -> dict:
    return {"autor_id": current_user.id, "autor_nome": current_user.name}


@api_bp.route("/financeiro/valores-fechados")
@api_login_required
def api_valores_fechados() -> Any:
    """Os pacotes, do mais novo ao mais antigo. RBAC: Superadmin, Casting e Financeiro."""
    negado = _exigir_leitura()
    if negado:
        return negado
    ops.ressincronizar()
    return jsonify({"pode_editar": _pode_editar(), "pacotes": ops.listar()})


@api_bp.route("/financeiro/valores-fechados/<int:pacote_id>")
@api_login_required
def api_valor_fechado(pacote_id: int) -> Any:
    """Um pacote: pessoas, vagas, eventos do período e avisos. RBAC: o da lista."""
    negado = _exigir_leitura()
    if negado:
        return negado
    ops.ressincronizar()
    try:
        return jsonify(_detalhe(pacote_id))
    except ops.ValorFechadoErro as erro:
        return erro_do_valor_fechado(erro)


@api_bp.route("/financeiro/valores-fechados", methods=["POST"])
@api_login_required
def api_criar_valor_fechado() -> Any:
    """Cria o pacote. Corpo: ``{nome, inicio, fim, data_pagamento?}``. RBAC: Superadmin."""

    def ato() -> int:
        pacote = ops.criar_pacote(_corpo(), **_autor())
        audit("create", ops.ENTIDADE, pacote.id, pacote.nome, "Valor fechado criado (API)")
        return pacote.id

    return _escrever(ato, lambda pid: (jsonify(_detalhe(pid)), 201))


@api_bp.route("/financeiro/valores-fechados/<int:pacote_id>", methods=["PATCH"])
@api_login_required
def api_alterar_valor_fechado(pacote_id: int) -> Any:
    """Muda nome, período ou data do pagamento. RBAC: Superadmin."""

    def ato() -> None:
        pacote = ops.alterar_pacote(pacote_id, _corpo())
        quando = pacote.data_pagamento or "último evento de cada pessoa"
        audit(
            "update",
            ops.ENTIDADE,
            pacote.id,
            pacote.nome,
            f"Período {pacote.inicio} a {pacote.fim}; pagamento: {quando} (API)",
        )

    return _escrever(ato, lambda _: jsonify(_detalhe(pacote_id)))


@api_bp.route("/financeiro/valores-fechados/<int:pacote_id>", methods=["DELETE"])
@api_login_required
def api_excluir_valor_fechado(pacote_id: int) -> Any:
    """Exclui o pacote; escala e cachê da divisão ficam. 409 ``no_banco``. RBAC: Superadmin."""

    def ato() -> None:
        nome = ops.excluir_pacote(pacote_id, autor_nome=current_user.name)
        audit("delete", ops.ENTIDADE, pacote_id, nome, "Valor fechado excluído (API)")

    return _escrever(ato, lambda _: jsonify({"ok": True}))


@api_bp.route("/financeiro/valores-fechados/<int:pacote_id>/pessoas", methods=["POST"])
@api_login_required
def api_incluir_pessoa_no_valor_fechado(pacote_id: int) -> Any:
    """Inclui uma pessoa. Corpo: ``{talent_id, valor, observacao?, vagas}``. RBAC: Superadmin."""

    def ato() -> ops.Avisar:
        pessoa, avisar = ops.incluir_pessoa(pacote_id, _corpo(), **_autor())
        audit(
            "create",
            ops.ENTIDADE,
            pacote_id,
            pessoa.pacote.nome,
            f"{pessoa.talent.full_name}: {format_brl(pessoa.valor, prefix=True)} "
            f"em {pessoa.casas} vaga(s) (API)",
        )
        return avisar

    def depois(avisar: ops.Avisar) -> Any:
        _avisar(avisar)
        return jsonify(_detalhe(pacote_id)), 201

    return _escrever(ato, depois)


@api_bp.route(
    "/financeiro/valores-fechados/<int:pacote_id>/pessoas/<int:pessoa_id>", methods=["PATCH"]
)
@api_login_required
def api_alterar_pessoa_do_valor_fechado(pacote_id: int, pessoa_id: int) -> Any:
    """Muda valor, observação, vagas ou divisão da pessoa. RBAC: Superadmin."""

    def ato() -> ops.Avisar:
        pessoa, avisar = ops.alterar_pessoa(pacote_id, pessoa_id, _corpo(), **_autor())
        audit(
            "update",
            ops.ENTIDADE,
            pacote_id,
            pessoa.pacote.nome,
            f"{pessoa.talent.full_name}: {format_brl(pessoa.valor, prefix=True)} "
            f"em {pessoa.casas} vaga(s) (API)",
        )
        return avisar

    def depois(avisar: ops.Avisar) -> Any:
        _avisar(avisar)
        return jsonify(_detalhe(pacote_id))

    return _escrever(ato, depois)


@api_bp.route(
    "/financeiro/valores-fechados/<int:pacote_id>/pessoas/<int:pessoa_id>", methods=["DELETE"]
)
@api_login_required
def api_tirar_pessoa_do_valor_fechado(pacote_id: int, pessoa_id: int) -> Any:
    """Tira a pessoa do pacote; escala e cachê ficam. 409 ``no_banco``. RBAC: Superadmin."""

    def ato() -> None:
        nome = ops.tirar_pessoa(pacote_id, pessoa_id, autor_nome=current_user.name)
        audit("update", ops.ENTIDADE, pacote_id, nome, "Pessoa tirada do valor fechado (API)")

    return _escrever(ato, lambda _: jsonify(_detalhe(pacote_id)))
