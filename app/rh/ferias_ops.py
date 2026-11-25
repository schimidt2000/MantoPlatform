"""Controle de férias por pessoa (feature 363, FR-036 a FR-043).

Férias em dias corridos. O direito nasce a cada ano completo desde a data de início na empresa; o
saldo é o direito mais a soma dos lançamentos vivos, que já levam o sinal (período tirado e falta
descontada são negativos; ajuste, o que o RH informar). Só o RH lança. Núcleo puro.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from sqlalchemy.exc import IntegrityError

from app import db
from app.models import FeriasLancamento, User
from app.rh import apuracao, jornada_ops, relogio
from app.rh import constantes as K
from app.rh.erros import RhRecusa, campo, nao_encontrado

# ── contas puras ────────────────────────────────────────────────────────────────────────────────


def _aniversario(admitido_em: date, ano: int) -> date:
    """O aniversário de admissão em ``ano``; quem começou em 29/02 faz em 28/02 nos anos comuns."""
    try:
        return admitido_em.replace(year=ano)
    except ValueError:
        return admitido_em.replace(year=ano, day=28)


def anos_completos(admitido_em: date, hoje: date) -> int:
    """Quantos anos inteiros a pessoa já fechou na empresa."""
    if hoje < admitido_em:
        return 0
    anos = hoje.year - admitido_em.year
    return anos if hoje >= _aniversario(admitido_em, hoje.year) else anos - 1


def proximo_direito(admitido_em: date, hoje: date) -> date:
    """O próximo aniversário de admissão, quando nasce mais um lote de dias."""
    return _aniversario(admitido_em, admitido_em.year + anos_completos(admitido_em, hoje) + 1)


def tem_regra(pessoa: User) -> bool:
    """O controle de férias só existe com a data de início e os dias por ano (FR-036)."""
    return pessoa.admitido_em is not None and pessoa.ferias_dias_por_ano is not None


# ── leitura ─────────────────────────────────────────────────────────────────────────────────────


def _lancamentos(user_id: int, *, com_removidos: bool) -> list[FeriasLancamento]:
    consulta = FeriasLancamento.query.filter_by(user_id=user_id)
    if not com_removidos:
        consulta = consulta.filter(FeriasLancamento.removido_em.is_(None))
    return consulta.order_by(FeriasLancamento.created_at.desc(), FeriasLancamento.id.desc()).all()


def _serializar(lancamento: FeriasLancamento, *, para_o_rh: bool) -> dict[str, Any]:
    dados: dict[str, Any] = {
        "id": lancamento.id,
        "tipo": lancamento.tipo,
        "inicio": lancamento.inicio.isoformat() if lancamento.inicio else None,
        "fim": lancamento.fim.isoformat() if lancamento.fim else None,
        "dias": lancamento.dias,
        "motivo": lancamento.motivo,
    }
    if para_o_rh:
        dados["autor"] = lancamento.autor.name if lancamento.autor else None
        dados["criado_em"] = lancamento.created_at.isoformat(timespec="minutes")
        dados["removido_em"] = (
            lancamento.removido_em.isoformat(timespec="minutes") if lancamento.removido_em else None
        )
    return dados


def saldo_de(pessoa: User, vivos: list[FeriasLancamento], hoje: date) -> dict[str, Any]:
    """Direito, tirados, descontados, ajustes e saldo, a partir dos lançamentos vivos já lidos."""
    direito = pessoa.ferias_dias_por_ano * anos_completos(pessoa.admitido_em, hoje)
    soma = {
        tipo: sum(f.dias for f in vivos if f.tipo == tipo)
        for tipo in (K.FERIAS_PERIODO, K.FERIAS_FALTA, K.FERIAS_AJUSTE)
    }
    return {
        "dias_por_ano": pessoa.ferias_dias_por_ano,
        "admitido_em": pessoa.admitido_em.isoformat(),
        "direito": direito,
        "tirados": -soma[K.FERIAS_PERIODO],
        "descontados": -soma[K.FERIAS_FALTA],
        "ajustes": soma[K.FERIAS_AJUSTE],
        "saldo": direito + sum(soma.values()),
        "proximo_direito_em": proximo_direito(pessoa.admitido_em, hoje).isoformat(),
    }


def resumo(pessoa: User, *, para_o_rh: bool = False) -> dict[str, Any] | None:
    """O bloco de férias da pessoa; ``None`` sem regra de férias. O RH vê também os removidos."""
    if not tem_regra(pessoa):
        return None
    todos = _lancamentos(pessoa.id, com_removidos=para_o_rh)
    vivos = [f for f in todos if f.removido_em is None]
    dados = saldo_de(pessoa, vivos, relogio.hoje())
    dados["lancamentos"] = [_serializar(f, para_o_rh=para_o_rh) for f in todos]
    return dados


# ── escrita (só o RH) ───────────────────────────────────────────────────────────────────────────


def _exigir_regra(pessoa: User) -> None:
    if not tem_regra(pessoa):
        raise RhRecusa(
            "Informe a data de início e os dias de férias por ano antes de lançar.",
            status=409,
            codigo="sem_regra_de_ferias",
        )


def _novo(pessoa: User, tipo: str, dias: int, autor: User, **campos: Any) -> FeriasLancamento:
    lancamento = FeriasLancamento(
        user_id=pessoa.id,
        tipo=tipo,
        dias=dias,
        criado_por=autor.id,
        created_at=relogio.agora(),
        **campos,
    )
    db.session.add(lancamento)
    return lancamento


def lancar_periodo(
    pessoa: User, *, inicio: Any, fim: Any, confirmar: bool, autor: User
) -> FeriasLancamento:
    """Lança um período de férias tirado, em dias corridos (FR-038). Comita.

    Período que cruza outro é recusado apontando o conflito. Maior que o saldo pede confirmação
    (``passa_do_saldo``); confirmado, o saldo fica negativo.
    """
    _exigir_regra(pessoa)
    data_inicio, data_fim = jornada_ops.data_de(inicio), jornada_ops.data_de(fim)
    if data_inicio is None:
        raise campo("inicio", "Informe o primeiro dia das férias.")
    if data_fim is None or data_fim < data_inicio:
        raise campo("fim", "O último dia não pode ser antes do primeiro.")
    jornada_ops.travar_pessoa(pessoa.id)
    vivos = _lancamentos(pessoa.id, com_removidos=False)
    for outro in vivos:
        if outro.tipo == K.FERIAS_PERIODO and outro.inicio <= data_fim and outro.fim >= data_inicio:
            raise RhRecusa(
                "Esse período cruza outras férias já lançadas.",
                status=409,
                codigo="periodo_em_conflito",
                periodo={"inicio": outro.inicio.isoformat(), "fim": outro.fim.isoformat()},
            )
    dias = (data_fim - data_inicio).days + 1
    saldo = saldo_de(pessoa, vivos, relogio.hoje())["saldo"]
    if dias > saldo and not confirmar:
        raise RhRecusa(
            f"O período passa do saldo em {dias - saldo} dia(s).",
            status=409,
            codigo="passa_do_saldo",
            faltam=dias - saldo,
        )
    lancamento = _novo(pessoa, K.FERIAS_PERIODO, -dias, autor, inicio=data_inicio, fim=data_fim)
    db.session.commit()
    return lancamento


def descontar_falta(pessoa: User, *, dia: Any, autor: User) -> FeriasLancamento:
    """Desconta uma falta das férias: sai um dia do saldo e o dia deixa de pesar no saldo de horas
    (FR-040). Só vale para dia que é falta. Comita."""
    _exigir_regra(pessoa)
    data = jornada_ops.data_de(dia)
    if data is None:
        raise campo("dia", "Informe o dia da falta.")
    jornada_ops.travar_pessoa(pessoa.id)
    if not apuracao.e_falta(pessoa.id, data):
        raise campo(
            "dia", "Este dia não é uma falta: tem batida, não é de jornada ou está coberto."
        )
    try:
        with db.session.begin_nested():
            lancamento = _novo(pessoa, K.FERIAS_FALTA, -1, autor, inicio=data, fim=data)
            db.session.flush()
    except IntegrityError:
        raise RhRecusa(
            "Esta falta já foi descontada das férias.", status=409, codigo="falta_ja_descontada"
        ) from None
    db.session.commit()
    return lancamento


def lancar_ajuste(pessoa: User, *, dias: Any, motivo: Any, autor: User) -> FeriasLancamento:
    """Acerto de saldo, para mais ou para menos, com motivo (FR-041). Comita."""
    _exigir_regra(pessoa)
    if isinstance(dias, bool) or not isinstance(dias, int) or dias == 0 or abs(dias) > 365:
        raise campo("dias", "Informe quantos dias somar ou tirar do saldo.")
    texto = (motivo or "").strip() if isinstance(motivo, str) else ""
    if not texto:
        raise campo("motivo", "Explique o motivo do ajuste.")
    lancamento = _novo(pessoa, K.FERIAS_AJUSTE, dias, autor, motivo=texto)
    db.session.commit()
    return lancamento


def remover(lancamento_id: int, *, autor: User) -> FeriasLancamento:
    """Remove um lançamento: os dias voltam ao saldo e o registro fica (FR-043). Comita."""
    lancamento = (
        FeriasLancamento.query.filter(FeriasLancamento.id == lancamento_id)
        .with_for_update()
        .populate_existing()
        .first()
    )
    if lancamento is None:
        raise nao_encontrado("Lançamento não encontrado.")
    if lancamento.removido_em is not None:
        raise RhRecusa("Este lançamento já foi removido.", status=409, codigo="ja_removido")
    lancamento.removido_em, lancamento.removido_por = relogio.agora(), autor.id
    db.session.commit()
    return lancamento
