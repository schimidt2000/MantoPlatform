"""Cachê alterado depois de ir ao banco (feature 368).

O que foi ao banco (ou já foi pago) é histórico para o Financeiro. Quando alguém da equipe muda o
cachê, troca ou tira a pessoa, ou exclui uma vaga nessa situação, a mudança continua permitida, mas
deixa rastro (`AlteracaoDeCache`), avisa os Superadmins no sino e devolve uma frase para quem salvou.
O caso que deu origem: no domingo das princesas (30/11/2026) o Casting trocou os cachês da Karen e da
Sambra depois de os dois terem ido ao banco, e o Financeiro só descobriu procurando a diferença.

Como as portas usam este módulo: tiram a `Foto` da vaga ANTES de mexer (`tirar_foto`) e, depois da
mudança e antes do commit, chamam `registrar(event, role_ou_None, foto, …)`. Quem decide se houve
alteração e de que tipo é este módulo; as portas não sabem de sino nem de Planilha.

Módulo puro no sentido da constituição: nada de `flask.request` nem `current_user` — o autor entra
por argumento. Nenhuma função comita: quem chama comita.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import update

from app import db
from app.constants import now_sp
from app.models import AlteracaoDeCache
from app.money import format_brl

#: Situações em que o dinheiro já saiu (ou está saindo) para a pessoa da vaga.
SITUACOES_QUE_AVISAM: frozenset[str] = frozenset({"no_banco", "pago"})

TIPO_VALOR = "valor_alterado"
TIPO_TROCA = "pessoa_trocada"
TIPO_TIRADA = "pessoa_tirada"
TIPO_EXCLUIDA = "vaga_excluida"

TIPO_LABELS: dict[str, str] = {
    TIPO_VALOR: "Valor alterado",
    TIPO_TROCA: "Pessoa trocada",
    TIPO_TIRADA: "Pessoa tirada da escala",
    TIPO_EXCLUIDA: "Vaga excluída",
}

SITUACAO_LABELS: dict[str, str] = {"no_banco": "No banco", "pago": "Pago"}

#: Tipo de entidade das notificações desta feature (`Notification.entity_type`).
ENTIDADE = "alteracao_de_cache"


class AlteracaoJaConferida(Exception):
    """Outro Superadmin conferiu primeiro — vira 409 `ja_conferida`."""


@dataclass(frozen=True)
class Foto:
    """A vaga como estava antes da mudança. Tirada pela porta, antes de mexer em qualquer campo."""

    role_id: int | None
    event_id: int | None
    situacao: str
    cache: Decimal | None
    talento_id: int | None
    talento_nome: str | None
    personagem: str
    presenca: bool
    # Feature 383: o que o item da vaga valia na Planilha (`cache_lancado`); None = o próprio cachê.
    lancado: Decimal | None = None


def tirar_foto(role: Any) -> Foto:
    """Guarda o estado da vaga que importa para o Financeiro (situação, cachê, pessoa).

    Args:
        role: O `EventRole` antes de qualquer alteração desta gravação.

    Returns:
        A `Foto` imutável que `registrar` compara com o estado depois.
    """
    from app.calendar.casting_ops import e_vaga_de_presenca

    talento = getattr(role, "talent", None)
    return Foto(
        role_id=role.id,
        event_id=role.event_id,
        situacao=role.payment_status or "nao_pago",
        cache=role.cache_value,
        talento_id=role.talent_id,
        talento_nome=talento.full_name if talento else None,
        personagem=role.character_name or "",
        presenca=e_vaga_de_presenca(role),
        lancado=getattr(role, "cache_lancado", None),
    )


def _mesmo_valor(a: Decimal | None, b: Decimal | None) -> bool:
    # "Sem valor" e R$ 0,00 são o mesmo dinheiro; o texto digitado nunca entra aqui, só o gravado.
    return Decimal(a or 0) == Decimal(b or 0)


def _tipo_da_mudanca(role: Any | None, foto: Foto) -> str | None:
    if foto.situacao not in SITUACOES_QUE_AVISAM or foto.talento_id is None or foto.presenca:
        return None
    if role is None:
        return TIPO_EXCLUIDA
    if role.talent_id is None:
        return TIPO_TIRADA
    if role.talent_id != foto.talento_id:
        return TIPO_TROCA
    if not _mesmo_valor(role.cache_value, foto.cache):
        return TIPO_VALOR
    return None


def _brl(valor: Decimal | None) -> str:
    return f"R$ {format_brl(valor or 0)}"


def _resumo(a: AlteracaoDeCache) -> str:
    """O antes → depois numa linha, para a lista da Planilha e o corpo do aviso."""
    if a.tipo == TIPO_VALOR:
        return f"{_brl(a.valor_antes)} → {_brl(a.valor_depois)}"
    if a.tipo == TIPO_TROCA:
        return (
            f"{a.talento_antes_nome} ({_brl(a.valor_antes)}) saiu; entrou {a.talento_depois_nome}"
        )
    if a.tipo == TIPO_TIRADA:
        return f"{a.talento_antes_nome} ({_brl(a.valor_antes)}) foi tirada da escala"
    return f"A vaga de {a.talento_antes_nome} ({_brl(a.valor_antes)}) foi excluída"


def _link_da_planilha(data_do_evento: date | None) -> str:
    if data_do_evento is None:
        return "/financeiro/pagamentos"
    return f"/financeiro/pagamentos?mes={data_do_evento:%Y-%m}"


def registrar(
    event: Any,
    role: Any | None,
    foto: Foto,
    *,
    autor_id: int | None,
    autor_nome: str,
    agora: datetime | None = None,
) -> AlteracaoDeCache | None:
    """Grava o rastro e avisa os Superadmins quando a vaga No banco/Paga mudou. Não comita.

    Args:
        event: O `CalendarEvent` da vaga (título e data entram como texto no rastro).
        role: O `EventRole` depois da mudança, ou `None` quando a vaga foi excluída.
        foto: O estado de antes (`tirar_foto`).
        autor_id: `User.id` de quem salvou — fica de fora do aviso.
        autor_nome: Nome de quem salvou, para o rastro e o aviso.
        agora: Hora de parede de SP (testes); padrão `now_sp()`.

    Returns:
        A alteração gravada, ou `None` quando não havia o que registrar (situação Não pago, vaga sem
        pessoa, mesma pessoa e mesmo valor).
    """
    from app.financeiro import cobranca_material_ops, diferenca_cache_ops

    # Feature 399: a pessoa saiu da vaga (trocada, tirada ou vaga excluída). O desconto de material
    # já gravado fica na cobrança de quem saiu e se desliga da vaga, para quem entra não herdar.
    # Roda em qualquer situação da vaga — o `tipo` abaixo só cobre No banco e Paga.
    if role is None or role.talent_id != foto.talento_id:
        cobranca_material_ops.soltar_da_vaga(foto.role_id)

    tipo = _tipo_da_mudanca(role, foto)
    agora = agora or now_sp()
    # Feature 383: antes do rastro, a diferença da vaga acompanha o cachê novo. Roda também sem rastro
    # (vaga Não pago que já tem `cache_lancado`), para o item da vaga absorver a mudança.
    diferenca = None
    if tipo is not None or (role is not None and role.cache_lancado is not None):
        diferenca = diferenca_cache_ops.depois_da_mudanca(
            event, role, foto, tipo, autor_id=autor_id, autor_nome=autor_nome, agora=agora
        )
    if tipo is None:
        return None
    from app.notificacoes.notificacoes_ops import notificar_cache_alterado_depois_do_banco

    talento_depois = getattr(role, "talent", None) if role is not None else None
    if (
        role is not None
        and role.talent_id
        and (talento_depois is None or talento_depois.id != role.talent_id)
    ):
        # A troca acabou de gravar o id; a relação ainda pode apontar para quem saiu.
        from app.models import Talent

        talento_depois = Talent.query.get(role.talent_id)
    data_do_evento = event.start_at.date() if getattr(event, "start_at", None) else None
    valor_antes = foto.cache
    if tipo != TIPO_VALOR and foto.lancado is not None:
        # 383: quem saiu recebeu o lançado mais as diferenças pagas, não o cachê que ainda faltava pagar.
        valor_antes = diferenca_cache_ops.ja_saiu(foto.lancado, foto.role_id)
    alteracao = AlteracaoDeCache(
        # Vaga excluída nasce sem o vínculo: o DELETE dela sai no mesmo flush.
        event_role_id=foto.role_id if role is not None else None,
        event_id=getattr(event, "id", None) or foto.event_id,
        tipo=tipo,
        situacao=foto.situacao,
        personagem=foto.personagem[:120],
        evento_titulo=(getattr(event, "title", None) or "")[:255] or None,
        evento_data=data_do_evento,
        valor_antes=valor_antes,
        valor_depois=role.cache_value if role is not None else None,
        talento_antes_id=foto.talento_id,
        talento_antes_nome=foto.talento_nome,
        talento_depois_id=role.talent_id if role is not None else None,
        talento_depois_nome=talento_depois.full_name if talento_depois else None,
        autor_id=autor_id,
        autor_nome=(autor_nome or "—")[:120],
        criado_em=agora,
    )
    db.session.add(alteracao)
    db.session.flush()
    # Não mapeado: só viaja até `frase_para_quem_salvou`, na mesma gravação.
    alteracao.diferenca_383 = diferenca

    situacao = SITUACAO_LABELS.get(foto.situacao, foto.situacao).lower()
    pessoa = foto.talento_nome or "—"
    titulo = f"Cachê alterado depois do banco: {foto.personagem} em {alteracao.evento_titulo or 'evento'}"
    if tipo == TIPO_VALOR:
        corpo = f"{pessoa}: {_resumo(alteracao)} ({situacao}). Alterado por {alteracao.autor_nome}."
    else:
        corpo = f"{_resumo(alteracao)} ({situacao}). Alterado por {alteracao.autor_nome}."
    if diferenca is not None and diferenca.valor:
        estado = "já aprovada" if diferenca.aprovada else "aguardando aprovação"
        corpo += f" Diferença de {_brl(diferenca.valor)} {estado} na Planilha."
    elif diferenca is not None and diferenca.pago_a_mais:
        corpo += f" Pago a mais: {_brl(diferenca.pago_a_mais)}."
    notificar_cache_alterado_depois_do_banco(
        alteracao,
        titulo=titulo,
        corpo=corpo,
        link_path=_link_da_planilha(data_do_evento),
        urgente=foto.situacao == "no_banco",
    )
    return alteracao


def frase_para_quem_salvou(alteracoes: list[AlteracaoDeCache | None]) -> str | None:
    """O aviso que a tela mostra a quem salvou (FR-007). Uma frase por gravação.

    Returns:
        A frase, ou `None` quando nenhuma vaga No banco/Paga mudou.
    """
    feitas = [a for a in alteracoes if a is not None]
    if not feitas:
        return None
    if len(feitas) > 1:
        com_diferenca = any(getattr(a, "diferenca_383", None) and a.diferenca_383.valor for a in feitas)
        return (
            f"{len(feitas)} pagamentos já estavam no banco ou pagos. "
            "Os Superadmins foram avisados das alterações."
            + (" As diferenças vão para a Planilha de Pagamentos." if com_diferenca else "")
        )
    onde = "pago" if feitas[0].situacao == "pago" else "no banco"
    diferenca = getattr(feitas[0], "diferenca_383", None)
    if diferenca is not None and diferenca.valor:
        if diferenca.aprovada:
            return (
                f"Este pagamento já estava {onde}. A diferença de {_brl(diferenca.valor)} já está na "
                "Planilha de Pagamentos."
            )
        return (
            f"Este pagamento já estava {onde}. A diferença de {_brl(diferenca.valor)} vai para a "
            "Planilha de Pagamentos depois da aprovação de um Superadmin."
        )
    if diferenca is not None and diferenca.pago_a_mais:
        return (
            f"Este pagamento já estava {onde}. Foram pagos {_brl(diferenca.pago_a_mais)} a mais. "
            "Os Superadmins foram avisados da alteração."
        )
    return f"Este pagamento já estava {onde}. Os Superadmins foram avisados da alteração."


# ── Leitura (Planilha de Pagamentos) ───────────────────────────────────────────────────────────


def pendentes() -> list[AlteracaoDeCache]:
    """Todas as alterações ainda não conferidas, de qualquer mês, mais recentes primeiro."""
    return (
        AlteracaoDeCache.query.filter(AlteracaoDeCache.conferido_em.is_(None))
        .order_by(AlteracaoDeCache.criado_em.desc(), AlteracaoDeCache.id.desc())
        .all()
    )


def _num(valor: Decimal | None) -> float | None:
    return float(valor) if valor is not None else None


def serializar(a: AlteracaoDeCache) -> dict:
    """Formato de `alteracoes_pendentes` em `GET /api/financeiro/pagamentos` (contracts/api.md)."""
    return {
        "id": a.id,
        "tipo": a.tipo,
        "tipo_label": TIPO_LABELS.get(a.tipo, a.tipo),
        "situacao": a.situacao,
        "situacao_label": SITUACAO_LABELS.get(a.situacao, a.situacao),
        "event_id": a.event_id,
        "event_role_id": a.event_role_id,
        "evento_titulo": a.evento_titulo,
        "evento_data": a.evento_data.isoformat() if a.evento_data else None,
        "personagem": a.personagem,
        "valor_antes": _num(a.valor_antes),
        "valor_depois": _num(a.valor_depois),
        "talento_antes_nome": a.talento_antes_nome,
        "talento_depois_nome": a.talento_depois_nome,
        "autor_nome": a.autor_nome,
        "criado_em": a.criado_em.isoformat() if a.criado_em else None,
        "resumo": _resumo(a),
    }


def anotar_itens(items: list[dict], lista: list[AlteracaoDeCache]) -> None:
    """Põe `alteracao` em cada item de cachê da Planilha que tem pendência (FR-008).

    O "era" é o da pendência MAIS ANTIGA da vaga: é o valor (e a pessoa) que estava quando o
    dinheiro foi ao banco — 390 → 890 → 700 mostra "era R$ 390,00". Muda o dicionário no lugar,
    depois de `_build_payment_items` e dos atrasados, sem tocar o builder que o Jinja e o CSV usam.
    """
    por_vaga: dict[int, list[AlteracaoDeCache]] = {}
    for a in lista:
        if a.event_role_id is not None:
            por_vaga.setdefault(a.event_role_id, []).append(a)
    if not por_vaga:
        return
    for item in items:
        if item.get("type") != "cache":
            continue
        da_vaga = por_vaga.get(item.get("id"))
        if not da_vaga:
            continue
        primeira = min(da_vaga, key=lambda a: (a.criado_em, a.id))
        item["alteracao"] = {
            "era_valor": _num(primeira.valor_antes),
            "era_pessoa": primeira.talento_antes_nome,
            "situacao": primeira.situacao,
            "desde": primeira.criado_em.isoformat() if primeira.criado_em else None,
            "quantidade": len(da_vaga),
        }


def conferir(alteracao_id: int, *, user_id: int) -> AlteracaoDeCache | None:
    """Marca a alteração como conferida e lê o aviso dela no sino de todos. Não comita.

    UPDATE condicional (`conferido_em IS NULL`): com dois Superadmins clicando juntos, quem conferiu
    primeiro fica.

    Returns:
        A alteração conferida, ou `None` se o id não existe.

    Raises:
        AlteracaoJaConferida: outro Superadmin conferiu antes.
    """
    alteracao = AlteracaoDeCache.query.get(alteracao_id)
    if alteracao is None:
        return None
    resultado = db.session.execute(
        update(AlteracaoDeCache)
        .where(AlteracaoDeCache.id == alteracao_id, AlteracaoDeCache.conferido_em.is_(None))
        .values(conferido_em=now_sp(), conferido_por=user_id)
        .execution_options(synchronize_session=False)
    )
    if not resultado.rowcount:
        raise AlteracaoJaConferida()
    from app.notificacoes.notificacoes_ops import (
        KIND_CACHE_ALTERADO_DEPOIS_DO_BANCO,
        marcar_lidas_por_entidade,
    )

    marcar_lidas_por_entidade(ENTIDADE, alteracao_id, KIND_CACHE_ALTERADO_DEPOIS_DO_BANCO)
    db.session.refresh(alteracao)
    return alteracao
