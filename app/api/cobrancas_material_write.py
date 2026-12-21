"""Escrita das cobranças de material perdido ou danificado (feature 399).

Registrar, alterar, excluir e anexar foto: Figurino, Casting, Financeiro e Superadmin (com o corte
por autor e por situação no núcleo). Aprovar e cancelar: só Superadmin — decisão do dono, 21/12/2026.
Pagamento direto: Financeiro e Superadmin. O endpoint confere o papel, chama o núcleo
(`app/financeiro/cobranca_material_ops.py`), audita e comita; o e-mail à pessoa sai depois do
commit, sem derrubar a resposta se falhar.
"""

from datetime import date
from typing import Any

from flask import jsonify, request
from flask_login import current_user
from werkzeug.utils import secure_filename

from app import db
from app.api import api_bp
from app.api.cobrancas_material_read import erro_da_cobranca, exigir_equipe, quem_age
from app.api_utils import api_login_required, json_error
from app.constants import RoleName, now_sp
from app.financeiro import cobranca_material_ops as ops
from app.models import CobrancaDeMaterial, Talent
from app.money import format_brl
from app.storage import (
    ALLOWED_DOCUMENT_EXTENSIONS,
    ALLOWED_IMAGE_EXTENSIONS,
    ImagemNaoConvertida,
    delete_file,
    is_allowed_extension,
    save_file,
)
from app.utils import audit

_TAMANHO_MAXIMO = 10 * 1024 * 1024


def _auditar(acao: str, cobranca: CobrancaDeMaterial, detalhe: str) -> None:
    audit(acao, ops.ENTIDADE, cobranca.id, cobranca.talento_nome, f"{detalhe} (API)")


def _resumo(cobranca: CobrancaDeMaterial) -> str:
    return f"{cobranca.material} · {format_brl(cobranca.valor, prefix=True)}"


def _corpo() -> dict:
    dados = request.get_json(silent=True)
    return dados if isinstance(dados, dict) else {}


def _avisar_a_pessoa(cobranca: CobrancaDeMaterial) -> None:
    """Manda o e-mail da cobrança aprovada. Depois do commit e sem derrubar a resposta."""
    from app import email_service

    talento = db.session.get(Talent, cobranca.talento_id) if cobranca.talento_id else None
    if talento is None or not talento.email_contact:
        return
    try:
        email_service.send_async(email_service.send_cobranca_material_email, talento, cobranca)
    except Exception:  # noqa: BLE001 — o aviso nunca desfaz a aprovação já comitada
        from flask import current_app

        current_app.logger.exception("[399] falha ao avisar a pessoa da cobrança %s", cobranca.id)


def _exigir(*papeis: str, mensagem: str) -> Any:
    alvo = {p.upper() for p in papeis}
    if not any(r.name.upper() in alvo for r in current_user.roles):
        return json_error(mensagem, 403)
    return None


def _arquivo(
    campo: str, permitidas: frozenset[str], formatos: str, falta: str = "Selecione o arquivo."
) -> tuple[Any, Any]:
    """Confere presença, extensão e tamanho do upload. Devolve `(arquivo, erro)`."""
    arquivo = request.files.get(campo)
    if not (arquivo and arquivo.filename):
        return None, json_error(falta, 400, {campo: "Obrigatório"})
    if not is_allowed_extension(arquivo.filename, permitidas):
        return None, json_error(f"Envie em {formatos}.", 400, {campo: "Formato não permitido"})
    arquivo.stream.seek(0, 2)
    tamanho = arquivo.stream.tell()
    arquivo.stream.seek(0)
    if tamanho > _TAMANHO_MAXIMO:
        return None, json_error("Arquivo acima de 10 MB.", 400, {campo: "Arquivo grande demais"})
    return arquivo, None


@api_bp.route("/cobrancas-de-material", methods=["POST"])
@api_login_required
def api_cobrancas_material_criar() -> Any:
    """Registra a cobrança. Nasce aguardando aprovação; por Superadmin, nasce aprovada."""
    negado = exigir_equipe()
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca = ops.criar(_corpo(), quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    aprovada = cobranca.aprovada_em is not None
    _auditar(
        "create",
        cobranca,
        f"Cobrança de material registrada{' e aprovada' if aprovada else ''}: {_resumo(cobranca)}",
    )
    db.session.commit()
    if aprovada:
        _avisar_a_pessoa(cobranca)
    return jsonify(ops.detalhar(cobranca.id, quem)), 201


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>", methods=["PATCH"])
@api_login_required
def api_cobrancas_material_alterar(cobranca_id: int) -> Any:
    """Altera a cobrança; o núcleo decide o que cada papel muda em cada situação."""
    negado = exigir_equipe()
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca, mudancas = ops.alterar(cobranca_id, _corpo(), quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    if mudancas:
        _auditar("update", cobranca, f"Cobrança de material alterada: {'; '.join(mudancas)}")
    db.session.commit()
    return jsonify(ops.detalhar(cobranca.id, quem))


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>", methods=["DELETE"])
@api_login_required
def api_cobrancas_material_excluir(cobranca_id: int) -> Any:
    """Exclui a cobrança que ainda aguarda aprovação (o autor ou o Superadmin)."""
    negado = exigir_equipe()
    if negado:
        return negado
    try:
        cobranca, arquivos = ops.excluir(cobranca_id, quem_age())
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    _auditar("delete", cobranca, f"Cobrança de material excluída: {_resumo(cobranca)}")
    db.session.commit()
    for url in arquivos:
        delete_file(url)
    return "", 204


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>/aprovar", methods=["POST"])
@api_login_required
def api_cobrancas_material_aprovar(cobranca_id: int) -> Any:
    """Aprova a cobrança com o valor conferido. Só Superadmin."""
    negado = _exigir(RoleName.SUPERADMIN, mensagem="Só o Superadmin aprova a cobrança.")
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca = ops.aprovar(cobranca_id, _corpo(), quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    _auditar("approve", cobranca, f"Cobrança de material aprovada: {_resumo(cobranca)}")
    db.session.commit()
    _avisar_a_pessoa(cobranca)
    return jsonify(ops.detalhar(cobranca.id, quem))


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>/cancelar", methods=["POST"])
@api_login_required
def api_cobrancas_material_cancelar(cobranca_id: int) -> Any:
    """Cancela a cobrança, com motivo. Só Superadmin."""
    negado = _exigir(RoleName.SUPERADMIN, mensagem="Só o Superadmin cancela a cobrança.")
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca = ops.cancelar(cobranca_id, _corpo().get("motivo"), quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    _auditar(
        "cancel",
        cobranca,
        f"Cobrança de material cancelada: {_resumo(cobranca)} | {cobranca.cancelamento_motivo}",
    )
    db.session.commit()
    return jsonify(ops.detalhar(cobranca.id, quem))


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>/pagamentos", methods=["POST"])
@api_login_required
def api_cobrancas_material_pagar(cobranca_id: int) -> Any:
    """Lança um pagamento direto, com comprovante. Financeiro e Superadmin."""
    negado = _exigir(
        RoleName.FINANCEIRO, RoleName.SUPERADMIN, mensagem="Só o Financeiro registra pagamento."
    )
    if negado:
        return negado
    quem = quem_age()
    try:
        dia = date.fromisoformat((request.form.get("data") or "").strip())
    except ValueError:
        dia = now_sp().date()
    if dia > now_sp().date():
        return json_error("A data do pagamento não pode ser futura.", 400, {"data": "Data futura."})
    try:
        # Valor e saldo são conferidos (com a cobrança travada) antes de olhar o arquivo: o erro
        # que a pessoa pode corrigir no campo vem primeiro, e nada vai ao disco numa recusa.
        cobranca, lancamento = ops.registrar_pagamento(
            cobranca_id, request.form.get("valor"), dia, quem
        )
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    arquivo, recusa = _arquivo(
        "comprovante",
        ALLOWED_DOCUMENT_EXTENSIONS,
        "PDF ou imagem (JPG, PNG, WEBP)",
        falta="Insira o comprovante do pagamento.",
    )
    if recusa is not None:
        db.session.rollback()
        return recusa
    nome = f"cobranca_{cobranca.id}_{lancamento.id}_{secure_filename(arquivo.filename)}"
    try:
        # O campo recebe o RETORNO de `save_file`: a imagem convertida muda de extensão.
        lancamento.comprovante = save_file(arquivo, ops.PASTA_COMPROVANTES, nome)
    except ImagemNaoConvertida:
        db.session.rollback()
        return json_error(
            "Não foi possível ler este comprovante. Envie em PDF, JPG ou PNG.",
            400,
            {"comprovante": "Arquivo ilegível"},
        )
    _auditar(
        "payment",
        cobranca,
        f"Pagamento direto de {format_brl(lancamento.valor, prefix=True)} em {dia:%d/%m/%Y}: "
        f"{cobranca.material}",
    )
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        delete_file(lancamento.comprovante)
        raise
    return jsonify(ops.detalhar(cobranca.id, quem)), 201


@api_bp.route(
    "/cobrancas-de-material/<int:cobranca_id>/pagamentos/<int:lancamento_id>", methods=["DELETE"]
)
@api_login_required
def api_cobrancas_material_excluir_pagamento(cobranca_id: int, lancamento_id: int) -> Any:
    """Exclui um pagamento direto lançado por engano. Financeiro e Superadmin."""
    negado = _exigir(
        RoleName.FINANCEIRO, RoleName.SUPERADMIN, mensagem="Só o Financeiro exclui pagamento."
    )
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca, lancamento = ops.excluir_pagamento(cobranca_id, lancamento_id)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    comprovante = lancamento.comprovante
    _auditar(
        "delete",
        cobranca,
        f"Pagamento direto excluído: {format_brl(lancamento.valor, prefix=True)} | "
        f"{cobranca.material}",
    )
    db.session.commit()
    delete_file(comprovante)
    return jsonify(ops.detalhar(cobranca.id, quem))


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>/fotos", methods=["POST"])
@api_login_required
def api_cobrancas_material_foto(cobranca_id: int) -> Any:
    """Anexa uma foto do material (até 6 por cobrança)."""
    negado = exigir_equipe()
    if negado:
        return negado
    quem = quem_age()
    try:
        cobranca = ops.conferir_pode_anexar(cobranca_id, quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    arquivo, recusa = _arquivo("foto", ALLOWED_IMAGE_EXTENSIONS, "JPG, PNG ou WEBP")
    if recusa is not None:
        db.session.rollback()
        return recusa
    try:
        url = save_file(arquivo, ops.PASTA_FOTOS)
    except ImagemNaoConvertida:
        db.session.rollback()
        return json_error(
            "Não foi possível ler esta foto. Envie em JPG ou PNG.",
            400,
            {"foto": "Arquivo ilegível"},
        )
    ops.adicionar_foto(cobranca, url)
    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        delete_file(url)
        raise
    return jsonify(ops.detalhar(cobranca.id, quem))


@api_bp.route("/cobrancas-de-material/<int:cobranca_id>/fotos", methods=["DELETE"])
@api_login_required
def api_cobrancas_material_remover_foto(cobranca_id: int) -> Any:
    """Remove uma foto da cobrança."""
    negado = exigir_equipe()
    if negado:
        return negado
    quem = quem_age()
    url = _corpo().get("url")
    try:
        cobranca = ops.remover_foto(cobranca_id, url, quem)
    except ops.CobrancaErro as erro:
        db.session.rollback()
        return erro_da_cobranca(erro)
    db.session.commit()
    delete_file(url)
    return jsonify(ops.detalhar(cobranca.id, quem))
