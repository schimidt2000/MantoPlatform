"""Leitura das cobranças de material perdido ou danificado (feature 399).

Quem lê: Figurino, Casting, Financeiro e Superadmin — os mesmos papéis que registram. O histórico de
lançamentos e os comprovantes só saem para Financeiro e Superadmin (o corte é do núcleo, na
serialização). Regra de negócio: `app/financeiro/cobranca_material_ops.py`.
"""

from typing import Any

from flask import jsonify, request
from flask_login import current_user

from app.api import api_bp
from app.api_utils import api_login_required, json_error
from app.constants import RoleName
from app.financeiro import cobranca_material_ops as ops

#: Quem registra e lê as cobranças. O Comercial fica de fora: não cuida de material nem de cachê.
PAPEIS_EQUIPE: tuple[str, ...] = (
    RoleName.FIGURINO,
    RoleName.CASTING,
    RoleName.FINANCEIRO,
    RoleName.SUPERADMIN,
)


def _tem_papel(*nomes: str) -> bool:
    alvo = {n.upper() for n in nomes}
    return any(r.name.upper() in alvo for r in current_user.roles)


def quem_age() -> ops.Quem:
    """O usuário logado, no formato que o núcleo recebe."""
    return ops.Quem(
        user_id=current_user.id,
        nome=current_user.name or "—",
        superadmin=_tem_papel(RoleName.SUPERADMIN),
        financeiro=_tem_papel(RoleName.FINANCEIRO),
    )


def exigir_equipe() -> Any:
    if not _tem_papel(*PAPEIS_EQUIPE):
        return json_error("Sem permissão", 403)
    return None


def erro_da_cobranca(erro: ops.CobrancaErro) -> Any:
    """A recusa do núcleo no envelope de erro da API (`error.code` quando há código)."""
    extra = {"code": erro.codigo} if erro.codigo else {}
    return json_error(erro.mensagem, erro.status, erro.fields, **extra)


@api_bp.route("/cobrancas-de-material", methods=["GET"])
@api_login_required
def api_cobrancas_material_lista() -> Any:
    """Lista as cobranças, com os totais do topo e o que a pessoa logada pode fazer."""
    negado = exigir_equipe()
    if negado:
        return negado
    situacao = (request.args.get("situacao") or "").strip() or None
    if situacao is not None and situacao not in ops.SITUACOES:
        return json_error("Situação inválida.", 400, {"situacao": "Situação inválida."})
    return jsonify(
        ops.listar(
            quem_age(),
            situacao=situacao,
            talento_id=request.args.get("talento_id", type=int),
            q=request.args.get("q"),
        )
    )


@api_bp.route("/cobrancas-de-material/pessoas", methods=["GET"])
@api_login_required
def api_cobrancas_material_pessoas() -> Any:
    """Busca fichas de artista pelo nome, para o seletor do registro."""
    negado = exigir_equipe()
    if negado:
        return negado
    return jsonify({"items": ops.buscar_pessoas(request.args.get("q"))})


@api_bp.route("/cobrancas-de-material/pessoas/<int:talento_id>/eventos", methods=["GET"])
@api_login_required
def api_cobrancas_material_eventos(talento_id: int) -> Any:
    """Os eventos recentes em que a pessoa esteve escalada, para ligar a cobrança a um deles."""
    negado = exigir_equipe()
    if negado:
        return negado
    return jsonify({"items": ops.eventos_da_pessoa(talento_id)})


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>", methods=["GET"])
@api_login_required
def api_cobrancas_material_detalhe(cobranca_id: int) -> Any:
    """A cobrança; com o histórico de lançamentos para Financeiro e Superadmin."""
    negado = exigir_equipe()
    if negado:
        return negado
    dados = ops.detalhar(cobranca_id, quem_age())
    if dados is None:
        return json_error("Cobrança não encontrada.", 404)
    return jsonify(dados)
