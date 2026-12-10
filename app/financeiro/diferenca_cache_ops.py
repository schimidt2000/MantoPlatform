"""Diferença de cachê já pago (feature 383).

Quando o cachê de uma vaga No banco ou Paga sobe, o que foi lançado não é reescrito: a vaga guarda o
valor lançado (`EventRole.cache_lancado`) e a falta vira uma linha própria (`DiferencaDeCache`), que
espera a aprovação de um Superadmin antes de entrar no fluxo de pagamento da Planilha. Nasceu dos
acertos de 03 a 05/12/2026 (Débora, Raul, Giovanny, Zentais), que chegaram por WhatsApp depois de o
pagamento sair e não tinham caminho no sistema.

Invariante: `cache_lancado + Σ diferenças da vaga = cache_value`, enquanto o cachê não ficar abaixo do
que já saiu (`cache_lancado + Σ diferenças No banco/Pagas`). Abaixo disso não há linha em aberto e
sobra o "pago a mais", que o Superadmin resolve fora do sistema e confere na lista da 368.

Quem chama a regra é só `alteracao_cache_ops.registrar` (feature 368): as portas que mexem no cachê
(card do Casting, "Remover vaga", "Editar tudo", hora extra da 374) já passam por ele. A diferença é
caixa, nunca custo: DRE, custo do evento e teto continuam lendo o `cache_value`.

Módulo puro: nada de `flask.request` nem `current_user`; o autor entra por argumento. Nada comita.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import func

from app import db
from app.constants import RoleName, now_sp
from app.models import AlteracaoDeCache, CalendarEvent, DiferencaDeCache, EventRole, Talent, User

#: Tipo do item na Planilha de Pagamentos (`item_type` do set-status).
TIPO_ITEM_PLANILHA = "diferenca_cache"
#: Situação do item enquanto nenhum Superadmin aprovou. Nunca é gravada: sai de `aprovada_em IS NULL`.
STATUS_AGUARDANDO = "aguardando_aprovacao"
ABERTA = "nao_pago"
FECHADAS: tuple[str, ...] = ("no_banco", "pago")
#: Situações da vaga em que o item dela já saiu (ou está saindo) para a pessoa.
SITUACOES_LANCADAS: frozenset[str] = frozenset(FECHADAS)

_ZERO = Decimal("0.00")


class DiferencaJaAprovada(Exception):
    """Outro Superadmin aprovou primeiro — vira 409 `ja_aprovada`."""


class ValorMudou(Exception):
    """O valor da tela não é mais o da linha (o cachê mudou no meio) — vira 409 `valor_mudou`."""


class AguardandoAprovacao(Exception):
    """Diferença não aprovada não muda de situação — vira 409 `aguardando_aprovacao`."""


class OutraEmAberto(Exception):
    """Voltar uma diferença a Não pago com outra já em aberto na vaga quebraria o índice único."""


@dataclass(frozen=True)
class Resultado:
    """O que a mudança fez com a diferença da vaga — vira a frase de quem salvou e o corpo do sino."""

    valor: Decimal | None  # a diferença em aberto depois da mudança (None = nenhuma)
    aprovada: bool
    pago_a_mais: Decimal | None


def _dinheiro(valor: Any) -> Decimal:
    return Decimal(valor or 0).quantize(Decimal("0.01"))


def _fechadas(role_id: int | None) -> Decimal:
    if role_id is None:
        return _ZERO
    total = (
        db.session.query(func.coalesce(func.sum(DiferencaDeCache.valor), 0))
        .filter(
            DiferencaDeCache.event_role_id == role_id,
            DiferencaDeCache.payment_status.in_(FECHADAS),
        )
        .scalar()
    )
    return _dinheiro(total)


def _aberta(role_id: int | None) -> DiferencaDeCache | None:
    if role_id is None:
        return None
    return DiferencaDeCache.query.filter_by(event_role_id=role_id, payment_status=ABERTA).first()


def ja_saiu(lancado: Decimal | None, role_id: int | None) -> Decimal | None:
    """O que já saiu para a pessoa da vaga: o lançado mais as diferenças No banco/Pagas.

    `None` quando a vaga nunca mudou depois do banco (`cache_lancado` NULL): aí o que saiu é o próprio
    cachê, e quem pergunta já sabe.
    """
    if lancado is None:
        return None
    return _dinheiro(lancado) + _fechadas(role_id)


def _e_superadmin(user_id: int | None) -> bool:
    if not user_id:
        return False
    user = db.session.get(User, user_id)
    return bool(user) and any(
        (r.name or "").upper() == RoleName.SUPERADMIN for r in (user.roles or [])
    )


def _nome_do_usuario(user_id: int | None, padrao: str) -> str:
    user = db.session.get(User, user_id) if user_id else None
    return ((user.name if user else None) or padrao or "—")[:120]


def apagar_abertas(role_ids: list[int]) -> int:
    """Apaga as diferenças em aberto das vagas (a vaga vai deixar de existir). Não comita."""
    if not role_ids:
        return 0
    return DiferencaDeCache.query.filter(
        DiferencaDeCache.event_role_id.in_(role_ids), DiferencaDeCache.payment_status == ABERTA
    ).delete(synchronize_session=False)


def apagar_abertas_do_evento(event_id: int) -> int:
    """Apaga as diferenças em aberto do evento que vai ser excluído; as fechadas ficam. Não comita."""
    return DiferencaDeCache.query.filter(
        DiferencaDeCache.event_id == event_id, DiferencaDeCache.payment_status == ABERTA
    ).delete(synchronize_session=False)


def _absorver_no_item(role: Any) -> None:
    """Vaga Não pago com `cache_lancado`: o item dela ainda não saiu, então absorve a mudança.

    Caso do Financeiro que desfez um "Pago" por engano: o item volta a valer o que falta da vaga
    (`cache − Σ fechadas`) e a diferença em aberto, se havia, some dentro dele.
    """
    aberta = _aberta(role.id)
    if aberta is not None:
        db.session.delete(aberta)
    fechadas = _fechadas(role.id)
    if fechadas == _ZERO:
        role.cache_lancado = None
    else:
        role.cache_lancado = max(_ZERO, _dinheiro(role.cache_value) - fechadas)


def depois_da_mudanca(
    event: Any,
    role: Any | None,
    foto: Any,
    tipo: str | None,
    *,
    autor_id: int | None,
    autor_nome: str,
    agora: datetime,
) -> Resultado | None:
    """Mantém a diferença em aberto da vaga coerente com o cachê novo. Não comita.

    Chamada por `alteracao_cache_ops.registrar` antes de gravar o rastro da 368.

    Args:
        event: O `CalendarEvent` da vaga.
        role: O `EventRole` depois da mudança, ou `None` (vaga excluída).
        foto: A `Foto` de antes (`alteracao_cache_ops.tirar_foto`).
        tipo: O tipo da 368 (`valor_alterado`, `pessoa_trocada`, …) ou `None` quando a 368 não
            registra nada (vaga Não pago).
        autor_id: Quem salvou; Superadmin gera a diferença já aprovada por ele.
        autor_nome: Nome de quem salvou.
        agora: Hora de parede de SP.

    Returns:
        O `Resultado` (diferença em aberto, aprovada ou não, pago a mais), ou `None` quando a mudança
        não mexe em diferença nenhuma.
    """
    from app.financeiro.alteracao_cache_ops import TIPO_VALOR

    # Pessoa trocada, tirada ou vaga excluída: a diferença em aberto era de quem saiu e ainda não
    # tinha sido paga; a fechada fica como histórico. Quem entra começa do zero (368).
    if tipo is not None and tipo != TIPO_VALOR:
        apagar_abertas([foto.role_id] if foto.role_id else [])
        if role is not None:
            role.cache_lancado = None
        return None
    if role is None or role.talent_id is None:
        return None

    if (role.payment_status or "nao_pago") not in SITUACOES_LANCADAS:
        if role.cache_lancado is not None:
            _absorver_no_item(role)
        return None
    if tipo is None and role.cache_lancado is None:
        return None
    if role.cache_lancado is None:
        # Primeira mudança depois do banco: o item da vaga congela no que foi lançado.
        role.cache_lancado = _dinheiro(foto.cache)

    fechadas = _fechadas(role.id)
    saiu = _dinheiro(role.cache_lancado) + fechadas
    falta = _dinheiro(role.cache_value) - saiu
    aberta = _aberta(role.id)

    if falta <= _ZERO:
        if aberta is not None:
            db.session.delete(aberta)
        if falta == _ZERO and fechadas == _ZERO:
            # O cachê voltou ao que foi lançado: a vaga volta a ser uma vaga comum.
            role.cache_lancado = None
        return Resultado(valor=None, aprovada=False, pago_a_mais=-falta if falta < _ZERO else None)

    superadmin = _e_superadmin(autor_id)
    nome = (autor_nome or "—")[:120]
    if aberta is None:
        talento = role.talent if role.talent and role.talent.id == role.talent_id else None
        talento = talento or db.session.get(Talent, role.talent_id)
        aberta = DiferencaDeCache(
            event_role_id=role.id,
            event_id=getattr(event, "id", None) or role.event_id,
            talento_id=role.talent_id,
            talento_nome=(talento.full_name if talento else None),
            personagem=(role.character_name or "")[:120],
            evento_titulo=(getattr(event, "title", None) or "")[:255] or None,
            evento_data=event.start_at.date() if getattr(event, "start_at", None) else None,
            valor=falta,
            payment_status=ABERTA,
            autor_id=autor_id,
            autor_nome=nome,
            criado_em=agora,
            atualizado_em=agora,
        )
        db.session.add(aberta)
        mudou = True
    else:
        mudou = _dinheiro(aberta.valor) != falta
        if mudou:
            aberta.valor = falta
            aberta.autor_id, aberta.autor_nome, aberta.atualizado_em = autor_id, nome, agora
    if mudou:
        # Valor novo pede aprovação nova (spec, premissa); o Superadmin que alterou já aprova.
        if superadmin:
            aberta.aprovada_em, aberta.aprovada_por = agora, autor_id
            aberta.aprovada_por_nome = _nome_do_usuario(autor_id, nome)
        else:
            aberta.aprovada_em = aberta.aprovada_por = aberta.aprovada_por_nome = None
    db.session.flush()
    return Resultado(valor=falta, aprovada=aberta.aprovada_em is not None, pago_a_mais=None)


# ── Aprovação e situação ───────────────────────────────────────────────────────────────────────


def aprovar(
    dif_id: int, valor: Any, *, user_id: int, user_nome: str
) -> tuple[DiferencaDeCache, int] | None:
    """Aprova a diferença e confere as alterações pendentes da vaga (FR-006). Não comita.

    Args:
        dif_id: A diferença.
        valor: O valor que a tela mostrou — se a linha mudou entretanto, recusa.
        user_id: O Superadmin que aprova.
        user_nome: Nome dele.

    Returns:
        A diferença e quantas alterações da 368 foram conferidas, ou `None` se o id não existe.

    Raises:
        DiferencaJaAprovada: outro Superadmin aprovou antes (ou ela já saiu de Não pago).
        ValorMudou: o valor da tela não é o da linha.
    """
    from app.financeiro import alteracao_cache_ops

    dif = (
        db.session.query(DiferencaDeCache)
        .filter(DiferencaDeCache.id == dif_id)
        .with_for_update()
        .first()
    )
    if dif is None:
        return None
    if dif.aprovada_em is not None or dif.payment_status != ABERTA:
        raise DiferencaJaAprovada()
    if _dinheiro(valor) != _dinheiro(dif.valor):
        raise ValorMudou()
    dif.aprovada_em = now_sp()
    dif.aprovada_por = user_id
    dif.aprovada_por_nome = (user_nome or "—")[:120]
    conferidas = 0
    if dif.event_role_id is not None:
        pendentes = AlteracaoDeCache.query.filter(
            AlteracaoDeCache.event_role_id == dif.event_role_id,
            AlteracaoDeCache.conferido_em.is_(None),
        ).all()
        for alteracao in pendentes:
            try:
                alteracao_cache_ops.conferir(alteracao.id, user_id=user_id)
                conferidas += 1
            except alteracao_cache_ops.AlteracaoJaConferida:
                continue
    return dif, conferidas


def marcar_situacao(dif: DiferencaDeCache, status: str) -> str:
    """Grava a situação de pagamento da diferença. Não comita.

    Returns:
        A situação anterior (para a auditoria).

    Raises:
        AguardandoAprovacao: a diferença ainda não foi aprovada.
        OutraEmAberto: voltar a Não pago com outra diferença já em aberto na mesma vaga.
    """
    if dif.aprovada_em is None:
        raise AguardandoAprovacao()
    anterior = dif.payment_status
    if status == ABERTA and anterior != ABERTA and dif.event_role_id is not None:
        outra = _aberta(dif.event_role_id)
        if outra is not None and outra.id != dif.id:
            raise OutraEmAberto()
    dif.payment_status = status
    return anterior


# ── Leitura (Planilha de Pagamentos) ───────────────────────────────────────────────────────────


def situacao_do_item(dif: DiferencaDeCache) -> str:
    if dif.payment_status == ABERTA and dif.aprovada_em is None:
        return STATUS_AGUARDANDO
    return dif.payment_status


def _num(valor: Any) -> float | None:
    return float(valor) if valor is not None else None


def diferencas_entre(
    desde: date, ate: date, situacoes: tuple[str, ...] | None = None
) -> list[DiferencaDeCache]:
    """As diferenças do mês do evento em [desde, ate), na ordem da Planilha.

    A em aberto só vale enquanto a vaga existe, com a mesma pessoa, num evento não cancelado (o mesmo
    corte de `_pagamentos_roles_entre`); a fechada é caixa que saiu e aparece sempre.
    """
    q = DiferencaDeCache.query.filter(
        DiferencaDeCache.evento_data >= desde, DiferencaDeCache.evento_data < ate
    )
    if situacoes is not None:
        q = q.filter(DiferencaDeCache.payment_status.in_(situacoes))
    difs = q.order_by(DiferencaDeCache.evento_data.asc(), DiferencaDeCache.id.asc()).all()
    abertas = [d.event_role_id for d in difs if d.payment_status == ABERTA and d.event_role_id]
    pessoa_da_vaga: dict[int, int | None] = {}
    if abertas:
        pessoa_da_vaga = dict(
            db.session.query(EventRole.id, EventRole.talent_id)
            .join(CalendarEvent)
            .filter(EventRole.id.in_(abertas), CalendarEvent.cancelled_at.is_(None))
            .all()
        )
    return [
        d
        for d in difs
        if d.payment_status != ABERTA
        or (d.event_role_id in pessoa_da_vaga and pessoa_da_vaga[d.event_role_id] == d.talento_id)
    ]


def itens_da_planilha(difs: list[DiferencaDeCache], hoje: date, agora: datetime) -> list[dict]:
    """As diferenças no formato do item da Planilha (`_build_payment_items`)."""
    del hoje  # o "futuro" sai do término do evento, como no cachê
    if not difs:
        return []
    roles = {
        r.id: r
        for r in EventRole.query.filter(
            EventRole.id.in_([d.event_role_id for d in difs if d.event_role_id])
        ).all()
    }
    eventos = {
        e.id: e
        for e in CalendarEvent.query.filter(
            CalendarEvent.id.in_([d.event_id for d in difs if d.event_id])
        ).all()
    }
    talentos = {
        t.id: t
        for t in Talent.query.filter(
            Talent.id.in_([d.talento_id for d in difs if d.talento_id])
        ).all()
    }
    itens = []
    for d in difs:
        role = roles.get(d.event_role_id)
        ev = eventos.get(d.event_id)
        talento = talentos.get(d.talento_id)
        fim = (ev.end_at or ev.start_at) if ev else None
        data = d.evento_data or date.min
        itens.append(
            {
                "type": TIPO_ITEM_PLANILHA,
                "id": d.id,
                "date": data,
                "event_title": d.evento_titulo or "—",
                "event_id": d.event_id,
                "copy_label": (f"{data:%d/%m/%Y}" if d.evento_data else "")
                + " - "
                + (d.evento_titulo or ""),
                "sublabel": f"{d.personagem} · diferença de cachê",
                "person_name": (talento.full_name if talento else None) or d.talento_nome or "—",
                "amount": d.valor,
                "pix_key": ((talento.pix_key or "").strip() if talento else ""),
                "pix_key_type": (talento.pix_key_type if talento else "") or "",
                "status": situacao_do_item(d),
                "is_future": bool(fim and fim > agora),
                "diferenca": {
                    "event_role_id": d.event_role_id,
                    "cache_atual": _num(role.cache_value) if role else None,
                    "ja_saiu": _num(ja_saiu(role.cache_lancado, role.id)) if role else None,
                    "autor_nome": d.autor_nome,
                    "criado_em": d.criado_em.isoformat() if d.criado_em else None,
                    "aprovada_em": d.aprovada_em.isoformat() if d.aprovada_em else None,
                    "aprovada_por_nome": d.aprovada_por_nome,
                },
            }
        )
    return itens


def anotar_itens(items: list[dict]) -> dict[int, float]:
    """Põe `cache_atual` e `pago_a_mais` no item de cachê das vagas com `cache_lancado` (FR-010).

    O `amount` do item já é o lançado (`_build_payment_items`); o "agora" da marca da 368 passa a ler
    `cache_atual`. Muda os dicionários no lugar.

    Returns:
        `{event_role_id: pago_a_mais}` das vagas que receberam a mais, para o bloco de alterações.
    """
    ids = [i["id"] for i in items if i.get("type") == "cache"]
    if not ids:
        return {}
    roles = {
        r.id: r
        for r in EventRole.query.filter(
            EventRole.id.in_(ids), EventRole.cache_lancado.isnot(None)
        ).all()
    }
    pago_a_mais: dict[int, float] = {}
    for item in items:
        role = roles.get(item.get("id")) if item.get("type") == "cache" else None
        if role is None:
            continue
        saiu = ja_saiu(role.cache_lancado, role.id) or _ZERO
        sobra = saiu - _dinheiro(role.cache_value)
        item["cache_atual"] = _num(_dinheiro(role.cache_value))
        item["pago_a_mais"] = _num(sobra) if sobra > _ZERO else None
        if sobra > _ZERO:
            pago_a_mais[role.id] = float(sobra)
    return pago_a_mais


# ── Portal do artista ──────────────────────────────────────────────────────────────────────────


def recebido_da_vaga(role: Any) -> tuple[Decimal, Decimal]:
    """O que a pessoa já recebeu e o que falta receber do cachê da vaga (História 5).

    Só "Pago" conta como recebido, como no portal de sempre; o adicional de viagem fica por conta de
    quem chama.

    Returns:
        `(recebido, a_receber)`.
    """
    cache = _dinheiro(role.cache_value)
    if role.cache_lancado is None:
        recebido = cache if role.payment_status == "pago" else _ZERO
    else:
        pagas = _dinheiro(
            db.session.query(func.coalesce(func.sum(DiferencaDeCache.valor), 0))
            .filter(
                DiferencaDeCache.event_role_id == role.id,
                DiferencaDeCache.payment_status == "pago",
            )
            .scalar()
        )
        recebido = (
            _dinheiro(role.cache_lancado) if role.payment_status == "pago" else _ZERO
        ) + pagas
    return recebido, max(_ZERO, cache - recebido)
