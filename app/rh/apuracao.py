"""A ponte entre o banco e o cálculo puro do dia (feature 363).

Carrega, numa consulta por tabela, tudo o que o cálculo precisa de um período para um conjunto de
pessoas, e monta o ``Contexto`` de cada dia. Quem usa: a leitura (``rh_leitura``), a falta mantida
(``ausencia_ops``) e o desconto das férias (``ferias_ops``). Sem ``N+1``: nenhum laço consulta.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta

from app.models import (
    Ausencia,
    DiaSemExpediente,
    FeriasLancamento,
    JornadaTrabalho,
    PontoMarcacao,
)
from app.rh import constantes as K
from app.rh import jornada_ops, relogio
from app.rh.ponto_calculo import AusenciaNoDia, Batida, Contexto, Resultado, calcular_dia


@dataclass
class Periodo:
    """O que se sabe de um período, já agrupado para consulta em memória."""

    inicio: date
    fim: date
    hoje: date
    jornadas: dict[int, list[JornadaTrabalho]] = field(default_factory=dict)
    marcacoes: dict[tuple[int, date], list[PontoMarcacao]] = field(default_factory=dict)
    ausencias: dict[int, list[Ausencia]] = field(default_factory=dict)
    ferias: dict[int, list[FeriasLancamento]] = field(default_factory=dict)
    sem_expediente: dict[date, DiaSemExpediente] = field(default_factory=dict)

    def jornada(self, user_id: int, dia: date) -> JornadaTrabalho | None:
        return next(
            (j for j in self.jornadas.get(user_id, []) if jornada_ops.vale_em(j, dia)), None
        )

    def vivas(self, user_id: int, dia: date) -> list[PontoMarcacao]:
        return self.marcacoes.get((user_id, dia), [])

    def ausencias_do_dia(self, user_id: int, dia: date) -> list[Ausencia]:
        return [a for a in self.ausencias.get(user_id, []) if a.inicio <= dia <= a.fim]

    def periodo_de_ferias(self, user_id: int, dia: date) -> FeriasLancamento | None:
        return next(
            (
                f
                for f in self.ferias.get(user_id, [])
                if f.tipo == K.FERIAS_PERIODO and f.inicio and f.fim and f.inicio <= dia <= f.fim
            ),
            None,
        )

    def falta_descontada(self, user_id: int, dia: date) -> FeriasLancamento | None:
        return next(
            (
                f
                for f in self.ferias.get(user_id, [])
                if f.tipo == K.FERIAS_FALTA and f.inicio == dia
            ),
            None,
        )


def carregar(user_ids: list[int], inicio: date, fim: date) -> Periodo:
    """Lê jornadas, marcações vivas, ausências decididas ou a decidir, férias vivas e dias sem
    expediente do período: uma consulta por tabela."""
    periodo = Periodo(inicio=inicio, fim=fim, hoje=relogio.hoje())
    if not user_ids:
        return periodo
    periodo.jornadas = jornada_ops.jornadas_de(user_ids)
    marcacoes: dict[tuple[int, date], list[PontoMarcacao]] = defaultdict(list)
    for m in (
        PontoMarcacao.query.filter(
            PontoMarcacao.user_id.in_(user_ids),
            PontoMarcacao.dia >= inicio,
            PontoMarcacao.dia <= fim,
            PontoMarcacao.anulada_em.is_(None),
        )
        .order_by(PontoMarcacao.marcado_em, PontoMarcacao.id)
        .all()
    ):
        marcacoes[(m.user_id, m.dia)].append(m)
    periodo.marcacoes = dict(marcacoes)
    ausencias: dict[int, list[Ausencia]] = defaultdict(list)
    for a in Ausencia.query.filter(
        Ausencia.user_id.in_(user_ids),
        Ausencia.inicio <= fim,
        Ausencia.fim >= inicio,
        Ausencia.situacao != K.AUSENCIA_CANCELADA,
    ).all():
        ausencias[a.user_id].append(a)
    periodo.ausencias = dict(ausencias)
    ferias: dict[int, list[FeriasLancamento]] = defaultdict(list)
    for f in FeriasLancamento.query.filter(
        FeriasLancamento.user_id.in_(user_ids), FeriasLancamento.removido_em.is_(None)
    ).all():
        ferias[f.user_id].append(f)
    periodo.ferias = dict(ferias)
    periodo.sem_expediente = {
        d.dia: d
        for d in DiaSemExpediente.query.filter(
            DiaSemExpediente.dia >= inicio, DiaSemExpediente.dia <= fim
        ).all()
    }
    return periodo


def batida_de(m: PontoMarcacao) -> Batida:
    """A marcação como o cálculo a enxerga. Evento excluído ainda conta como evento (título copiado)."""
    return Batida(
        tipo=m.tipo,
        quando=m.marcado_em,
        event_id=m.event_id,
        com_evento=m.event_id is not None or bool(m.evento_titulo),
    )


def contexto(periodo: Periodo, user_id: int, dia: date) -> Contexto:
    """O contexto de cálculo de um dia de uma pessoa."""
    decididas = [
        AusenciaNoDia(
            aceita=a.situacao == K.AUSENCIA_ACEITA, hora_inicio=a.hora_inicio, hora_fim=a.hora_fim
        )
        for a in periodo.ausencias_do_dia(user_id, dia)
        if a.situacao in (K.AUSENCIA_ACEITA, K.AUSENCIA_RECUSADA)
    ]
    return Contexto(
        dia=dia,
        hoje=periodo.hoje,
        previsto=jornada_ops.previsto_em(periodo.jornada(user_id, dia), dia),
        batidas=[batida_de(m) for m in periodo.vivas(user_id, dia)],
        ausencias=decididas,
        em_ferias=periodo.periodo_de_ferias(user_id, dia) is not None,
        sem_expediente=dia in periodo.sem_expediente,
        falta_descontada=periodo.falta_descontada(user_id, dia) is not None,
    )


def apurar_dia(periodo: Periodo, user_id: int, dia: date) -> Resultado:
    return calcular_dia(contexto(periodo, user_id, dia))


def dias_entre(inicio: date, fim: date) -> list[date]:
    return [inicio + timedelta(days=n) for n in range((fim - inicio).days + 1)]


def apurar(periodo: Periodo, user_id: int, inicio: date, fim: date) -> list[Resultado]:
    """Os dias de ``inicio`` a ``fim`` apurados, em ordem."""
    return [apurar_dia(periodo, user_id, dia) for dia in dias_entre(inicio, fim)]


def e_falta(user_id: int, dia: date) -> bool:
    """True se ``dia`` é uma falta da pessoa: dia de jornada, passado, sem marcação e sem cobertura
    (regra 5). Vale também para a falta que já foi mantida ou descontada."""
    return apurar_dia(carregar([user_id], dia, dia), user_id, dia).e_falta
