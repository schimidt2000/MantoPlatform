"""Hora extra pedida no dia do evento (feature 374) — núcleo puro, sem `flask.request`.

O pedido nasceu do show de 06/12/2026: vendido por 2h, virou 4h no local, e ninguém sabia quanto
passar ao elenco nem quanto cobrar. A regra do dono:

- **a hora extra de uma função** = cachê de 4h da função na tabela ÷ 4 × ajuste, arredondado para
  cima de R$ 10 em R$ 10 (R$ 100 no ator de show, R$ 80 no de receptivo);
- **a pessoa** recebe a hora da função quando foi combinada no valor da tabela (ou acima); combinada
  abaixo, recebe pela linha de ator do tipo do evento;
- **o cliente** paga a soma das horas das funções vendidas × o markup da hora extra (1,5), para o
  real de cima — o cachê combinado com cada pessoa não muda o que o cliente paga.

Só vale a partir do dia do evento; antes disso a mudança de duração segue a tabela. O Casting calcula
e marca "Elenco confirmado"; Comercial ou Superadmin aplicam depois de a cliente confirmar. As views
(`app/api/hora_extra_{read,write}.py`) só validam o papel, chamam aqui, comitam e serializam.

A função de cada vaga sai da mesma conta que cria o limite de cachê (`_compute_performer_caches` +
`teto_ops._casar_vagas`), rodada sobre um orçamento "limpo" (sem noturno, sem fora de SP, sem show
customizado): sobra o cachê de tabela da função. Decisões em
`docs/decisoes/2026-12-07-hora-extra-no-dia-do-evento.md`.
"""

from __future__ import annotations

import copy
import hashlib
import json
import logging
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import ROUND_CEILING, Decimal
from typing import Any
from zoneinfo import ZoneInfo

from flask import current_app

from app.constants import EVENT_TYPE_SHOW, EVENT_TYPE_VIRTUAL, now_sp
from app.email_service import send_async, send_event_changed_email
from app.models import (
    CalendarEvent,
    CommissionPayment,
    EventAcrescimo,
    EventContract,
    EventInvoice,
    EventLog,
    HoraExtraDoEvento,
    HoraExtraLinha,
    OrcamentoHistory,
    db,
)
from app.money import format_brl

logger = logging.getLogger(__name__)

_TZ = ZoneInfo("America/Sao_Paulo")

#: Blocos de 30 minutos, de 30 minutos a 4 horas (FR-004).
MINUTOS_VALIDOS: tuple[int, ...] = tuple(range(30, 241, 30))

SIT_AGUARDANDO = "aguardando"
SIT_APLICADA = "aplicada"
SIT_DESCARTADA = "descartada"
SIT_DESFEITA = "desfeita"
SITUACAO_LABELS = {
    SIT_AGUARDANDO: "Aguardando a cliente",
    SIT_APLICADA: "Aplicada",
    SIT_DESCARTADA: "Descartada",
    SIT_DESFEITA: "Desfeita",
}

#: O tipo de acréscimo que a aplicação cria (já existe na lista das Configurações desde a 100).
TIPO_ACRESCIMO = "Hora extra"

REF_TABELA = "tabela"
REF_PADRAO_ATOR = "padrao_ator"

CODIGO_ANTES_DO_DIA = "antes_do_dia"
CODIGO_FORA_DO_ESCOPO = "fora_do_escopo"
CODIGO_CONTA_MUDOU = "conta_mudou"

MENSAGEM_ANTES_DO_DIA = (
    "A hora extra vale para pedido feito no dia do evento. "
    "Antes disso, a mudança de duração segue a tabela."
)

_SITUACOES_NO_BANCO = ("no_banco", "pago")
_UM_REAL = Decimal("1")
_DEZ = Decimal("10")


class HoraExtraRecusada(Exception):
    """A hora extra não pode ser calculada, guardada, aplicada ou desfeita — vira 409 (ou 400)."""

    def __init__(
        self, codigo: str, mensagem: str, *, status: int = 409, fields: dict | None = None
    ) -> None:
        super().__init__(mensagem)
        self.codigo = codigo
        self.mensagem = mensagem
        self.status = status
        self.fields = fields


class ContaMudou(Exception):
    """O evento mudou entre a tela e a gravação (FR-020): leva a conta refeita para a resposta."""

    def __init__(self, conta: Conta) -> None:
        super().__init__("A conta mudou")
        self.conta = conta


@dataclass
class Linha:
    """Uma vaga que entra na conta: a função vendida, a pessoa e os dois valores."""

    role: Any
    funcao: str
    referencia: str
    hora_funcao: Decimal
    hora_pessoa: Decimal
    marcada: bool = True
    valor_funcao: Decimal = Decimal("0")
    valor_pessoa: Decimal = Decimal("0")
    # Cachê combinado abaixo da tabela: a pessoa recebe pela hora de ator, menor que a da função.
    # Vai na resposta de todos os papéis (é fato de cachê, não de venda), para a tela explicar por
    # que duas pessoas na mesma função recebem horas diferentes.
    abaixo_da_tabela: bool = False

    @property
    def pessoa(self) -> str:
        return self.role.talent.full_name if self.role.talent else "—"

    @property
    def no_banco(self) -> bool:
        return (self.role.payment_status or "nao_pago") in _SITUACOES_NO_BANCO


@dataclass
class Conta:
    """A conta da hora extra de um evento para um tempo e um conjunto de pessoas marcadas."""

    event: Any
    minutos: int
    ajuste: Decimal
    markup: Decimal
    linhas: list[Linha] = field(default_factory=list)
    fora: list[dict] = field(default_factory=list)
    total_caches: Decimal = Decimal("0")
    total_funcoes: Decimal = Decimal("0")
    base: Decimal = Decimal("0")
    imposto: Decimal = Decimal("0")
    valor_cliente: Decimal = Decimal("0")
    com_nota: bool = False
    assinatura: str = ""

    @property
    def marcadas(self) -> list[Linha]:
        return [linha for linha in self.linhas if linha.marcada]

    @property
    def termino_novo(self) -> datetime | None:
        fim = self.event.end_at
        return fim + timedelta(minutes=self.minutos) if fim else None


@dataclass
class Resultado:
    """O que uma gravação deixou para depois do commit (e-mail e Google) e para a resposta."""

    registro: Any
    avisos: list[str] = field(default_factory=list)
    emails: list[tuple[Any, list[str]]] = field(default_factory=list)
    empurrar_ao_google: bool = False


# ── Texto ──────────────────────────────────────────────────────────────────────────────────────


def _dec(valor: Any) -> Decimal:
    return Decimal(str(valor if valor is not None else 0))


def _brl(valor: Any) -> str:
    return f"R$ {format_brl(valor or 0)}"


def tempo_label(minutos: int) -> str:
    """`30` → "30 min", `60` → "1h", `90` → "1h30"."""
    horas, resto = divmod(int(minutos), 60)
    if not horas:
        return f"{resto} min"
    return f"{horas}h{resto:02d}" if resto else f"{horas}h"


def _hora(dt: datetime | None) -> str:
    if dt is None:
        return "—"
    return f"{dt.hour}h{dt.minute:02d}" if dt.minute else f"{dt.hour}h"


def _pessoas(n: int) -> str:
    return "1 pessoa" if n == 1 else f"{n} pessoas"


def validar_minutos(raw: Any) -> int | None:
    """O tempo pedido em minutos, ou ``None`` quando não é um bloco de 30 minutos entre 30 e 240."""
    if isinstance(raw, bool) or not isinstance(raw, (int, float)):
        return None
    if isinstance(raw, float) and not raw.is_integer():
        return None
    minutos = int(raw)
    return minutos if minutos in MINUTOS_VALIDOS else None


# ── Quando vale ────────────────────────────────────────────────────────────────────────────────


def _snapshot_do_evento(event: Any) -> dict | None:
    from app.calendar.orcamento_evento_ops import snapshot_do_orcamento

    if not event.orcamento_history_id:
        return None
    entry = OrcamentoHistory.query.get(event.orcamento_history_id)
    return snapshot_do_orcamento(entry) if entry is not None else None


def _tem_cache(role: Any) -> bool:
    return role.cache_value is not None and _dec(role.cache_value) > 0


def elegibilidade(event: Any, hoje: date | None = None) -> tuple[str | None, str | None]:
    """A hora extra vale para este evento, hoje?

    Args:
        event: O `CalendarEvent`.
        hoje: O dia de hoje em São Paulo (testes); padrão `now_sp().date()`.

    Returns:
        `(None, None)` quando vale; `("fora_do_escopo", frase)` quando o evento não entra na regra (a
        ação nem aparece); `("antes_do_dia", frase)` quando entra, mas ainda não é o dia (a ação
        aparece e explica).
    """
    from app.calendar.casting_ops import e_vaga_de_presenca
    from app.calendar.event_ops import sem_valor_de_venda

    def fora(frase: str) -> tuple[str, str]:
        return CODIGO_FORA_DO_ESCOPO, frase

    if event.is_cancelled:
        return fora("Evento cancelado não recebe hora extra.")
    if event.is_satellite or event.is_group_leader:
        return fora(
            "Evento de grupo: a hora extra de venda com mais de um dia é combinada à parte."
        )
    if event.is_educamanto:
        return fora("Evento EducaManto não usa a hora extra do dia.")
    if event.event_type in (EVENT_TYPE_VIRTUAL, "ENSAIO"):
        return fora("A hora extra vale para show e receptivo.")
    if not event.start_at or not event.end_at:
        return fora("Evento sem horário de início e término.")
    if event.is_cortesia_permuta or sem_valor_de_venda(event.sale_value):
        return fora("Evento sem valor de venda: informe o valor antes de lançar hora extra.")
    snap = _snapshot_do_evento(event)
    if snap and (snap.get("produtos") or snap.get("coral")):
        return fora("Venda com produto de tabela ou coral: a hora extra é combinada à parte.")
    if not any(r.talent_id and _tem_cache(r) and not e_vaga_de_presenca(r) for r in event.roles):
        return fora("Ninguém escalado com cachê neste evento.")
    if (hoje or now_sp().date()) < event.start_at.date():
        return CODIGO_ANTES_DO_DIA, MENSAGEM_ANTES_DO_DIA
    return None, None


def _exigir_elegivel(event: Any) -> None:
    codigo, motivo = elegibilidade(event)
    if codigo:
        raise HoraExtraRecusada(codigo, motivo or "")


# ── A função de cada vaga ──────────────────────────────────────────────────────────────────────


def _teto10(valor: Decimal) -> Decimal:
    """Arredonda para cima de R$ 10 em R$ 10 — o que faz dos R$ 75 do receptivo os R$ 80 do dono."""
    return (valor / _DEZ).to_integral_value(rounding=ROUND_CEILING) * _DEZ


def hora_da_funcao(cache_4h: Any, ajuste: Decimal) -> Decimal:
    """A hora extra de uma função: cachê de 4h ÷ 4 × ajuste, de R$ 10 em R$ 10 para cima (FR-005)."""
    return _teto10(_dec(cache_4h) / 4 * ajuste)


def _descricao(item: dict, padrao: str) -> str:
    """O nome da função como a nota do limite a escreve ("Ator cara-limpa (show)", "Coordenador")."""
    nota = (item.get("cap_notes") or {}).get("cache_4h") or ""
    return nota.split(": base")[0].strip() or padrao


def _limpar_snapshot(snap: dict) -> dict:
    """Cópia do orçamento sem os adicionais fixos: sobra o cachê de tabela da função.

    Noturno, fora de São Paulo e show customizado somam um valor fixo ao cachê, que não escala com o
    tempo; a faixa de data especial fica, porque é a tabela daquele dia.
    """
    from app.calendar.teto_ops import MARCA_SEM_HORARIO

    limpo = copy.deepcopy(snap)
    limpo["event_time"] = ""
    limpo.pop(MARCA_SEM_HORARIO, None)
    limpo["fora_sp"] = False
    limpo["show_sosia_tipo"] = "predefinido"
    return limpo


def _linhas_padrao(show: bool, data_evento: str | None) -> dict[str, dict]:
    """Os itens de tabela de quem não casou com o orçamento: ator, coordenador e técnico de som.

    Saem da mesma conta do limite, sobre um orçamento de um ator só — a faixa de data especial e o
    show do coordenador vêm de graça, sem reescrever a regra aqui.
    """
    from app.calendar.routes import _compute_performer_caches
    from app.orcamento.pricing import get_tecnico_prices

    sintetico = {
        "performers": [{"type": "ator", "subtipo": "cara_limpa", "nome": "ator", "show": show}],
        "coordenador_qty": 1,
    }
    itens = _compute_performer_caches(sintetico, data_evento=data_evento)
    tecnico = get_tecnico_prices()
    return {
        "ator": next(i for i in itens if i.get("role_type") == "character"),
        "coordenador": next(i for i in itens if i.get("label") == "Coordenador"),
        "tecnico": {"cache_4h": tecnico[3], "cap_notes": {"cache_4h": "Técnico de Som: base 4h"}},
    }


def _itens_do_orcamento(event: Any, show: bool) -> tuple[list[dict], list[dict]] | None:
    """`(itens limpos, itens na conta cheia)` do orçamento ligado, na mesma ordem; `None` sem orçamento.

    Os limpos dão a hora da função; os cheios (com noturno, fora de SP e a régua acima de 4h) dão o
    cachê de tabela da duração vendida, que é com o que o cachê combinado se compara.
    """
    from app.calendar.orcamento_evento_ops import (
        _duracao_do_evento,
        data_do_evento,
        snapshot_do_orcamento,
    )
    from app.calendar.routes import _compute_performer_caches
    from app.calendar.teto_ops import _snapshot_com_show
    from app.orcamento.pricing import compute_show_pricing

    if not event.orcamento_history_id:
        return None
    entry = OrcamentoHistory.query.get(event.orcamento_history_id)
    if entry is None:
        return None
    snap = snapshot_do_orcamento(entry)
    vendeu_show, _ = compute_show_pricing(
        snap.get("performers", []), snap.get("show_sosia_tipo", "predefinido")
    )
    # O tipo do evento mudou depois do orçamento (339): a função é a do tipo de hoje.
    real = _snapshot_com_show(entry, show) if vendeu_show != show else copy.deepcopy(snap)
    data = data_do_evento(event)
    duracao = _duracao_do_evento(event)
    limpos = _compute_performer_caches(_limpar_snapshot(real), data_evento=data)
    cheios = _compute_performer_caches(
        real,
        horas_extra=duracao if duracao > 4 else None,
        data_evento=data,
        inicio_evento=event.start_at,
    )
    if len(limpos) != len(
        cheios
    ):  # mesma função, mesmos performers: só diverge por erro de programação
        logger.warning("[hora_extra] itens limpos e cheios divergem no evento %s", event.id)
        cheios = limpos
    return limpos, cheios


def _classificar(event: Any, ajuste: Decimal) -> tuple[list[Linha], list[dict]]:
    """Separa as vagas do evento em "entra na conta" (com função e valores) e "fora da conta"."""
    from app.calendar.casting_ops import e_vaga_de_presenca
    from app.calendar.orcamento_evento_ops import (
        _chave,
        _chave_cache,
        _duracao_do_evento,
        data_do_evento,
    )
    from app.calendar.routes import SOUND_TECH_CHARACTER
    from app.calendar.teto_ops import _casar_vagas

    show = event.event_type == EVENT_TYPE_SHOW
    padrao = _linhas_padrao(show, data_do_evento(event))
    hora_ator = hora_da_funcao(padrao["ator"]["cache_4h"], ajuste)
    tipo = "show" if show else "receptivo"

    # vaga → (item limpo, cachê de tabela da duração vendida)
    casadas: dict[int, tuple[dict, Any]] = {}
    itens = _itens_do_orcamento(event, show)
    if itens is not None:
        limpos, cheios = itens
        chave = _chave_cache(_duracao_do_evento(event))
        cheio_de = {id(limpo): cheio for limpo, cheio in zip(limpos, cheios, strict=True)}
        pares, _livres = _casar_vagas(event, limpos)
        for role, item in pares:
            casadas[role.id] = (item, cheio_de[id(item)].get(chave))

    linhas: list[Linha] = []
    fora: list[dict] = []

    def _fora(role: Any, motivo: str) -> None:
        fora.append(
            {
                "role_id": role.id,
                "personagem": role.character_name,
                "pessoa": role.talent.full_name if role.talent else None,
                "motivo": motivo,
            }
        )

    for role in sorted(event.roles, key=lambda r: r.id or 0):
        nome = _chave(role.character_name)
        apoio = role.role_type == "extra"
        if e_vaga_de_presenca(role):
            _fora(role, "A vaga de presença não tem cachê.")
            continue
        if not role.talent_id:
            _fora(role, "Vaga sem pessoa escalada.")
            continue
        casada = casadas.get(role.id)
        if apoio and "maquiad" in nome:
            _fora(role, "Maquiagem não é cobrada por hora.")
            continue
        if (
            apoio
            and casada is None
            and not (nome.startswith("coordenador") or nome == _chave(SOUND_TECH_CHARACTER))
        ):
            _fora(role, "Vaga de apoio sem valor de hora extra na tabela.")
            continue
        if not _tem_cache(role):
            _fora(role, "Pessoa sem cachê nesta vaga.")
            continue

        if casada is not None:
            item, tabela = casada
            hora_funcao = hora_da_funcao(item.get("cache_4h"), ajuste)
            funcao = _descricao(item, role.character_name)
            # Opção C do dono (07/12): combinada abaixo da tabela, a pessoa recebe pela linha de
            # ator; o cliente segue pagando pela função vendida.
            abaixo = tabela is not None and _dec(role.cache_value) < _dec(tabela)
            hora_pessoa = min(hora_funcao, hora_ator) if abaixo else hora_funcao
            linhas.append(
                Linha(
                    role,
                    funcao,
                    REF_TABELA,
                    hora_funcao,
                    hora_pessoa,
                    abaixo_da_tabela=hora_pessoa < hora_funcao,
                )
            )
        elif not apoio:
            # Personagem que o orçamento não conhece (ou evento sem orçamento): valor de ator.
            linhas.append(Linha(role, f"Ator ({tipo})", REF_PADRAO_ATOR, hora_ator, hora_ator))
        else:
            chave_padrao = "coordenador" if nome.startswith("coordenador") else "tecnico"
            item = padrao[chave_padrao]
            hora = hora_da_funcao(item.get("cache_4h"), ajuste)
            rotulo = _descricao(item, role.character_name)
            linhas.append(Linha(role, rotulo, REF_TABELA, hora, hora))
    return linhas, fora


# ── A conta ────────────────────────────────────────────────────────────────────────────────────


def _assinatura(
    event: Any, linhas: list[Linha], fora: list[dict], ajuste: Decimal, markup: Decimal
) -> str:
    """Impressão digital do que entra na conta (R7): mudou qualquer coisa, "Aplicar" recusa."""
    estado = {
        "evento": event.id,
        "termino": event.end_at.isoformat() if event.end_at else None,
        "venda": str(_dec(event.sale_value)),
        "nota": bool(event.with_invoice),
        "ajuste": str(ajuste),
        "markup": str(markup),
        "linhas": [
            [
                linha.role.id,
                linha.role.talent_id,
                str(_dec(linha.role.cache_value)),
                linha.role.payment_status or "nao_pago",
                str(linha.hora_funcao),
                str(linha.hora_pessoa),
            ]
            for linha in linhas
        ],
        "fora": sorted(f["role_id"] for f in fora),
    }
    return hashlib.sha1(json.dumps(estado, sort_keys=True).encode("utf-8")).hexdigest()  # noqa: S324


def calcular(event: Any, minutos: int, marcadas: set[int] | None = None) -> Conta:
    """A conta da hora extra, sem gravar nada (FR-015).

    Args:
        event: O `CalendarEvent` (a elegibilidade é de quem chama).
        minutos: Tempo a mais, já validado (`validar_minutos`).
        marcadas: Ids das vagas de quem fica; ``None`` = todas as que entram na conta.

    Returns:
        A `Conta` com as linhas, os totais, o valor do cliente e a assinatura.
    """
    from app.calendar.orcamento_evento_ops import divisor_da_nota
    from app.orcamento import settings as _cfg

    cfg = _cfg.hora_extra_cfg()
    ajuste, markup = _dec(cfg["ajuste"]), _dec(cfg["markup"])
    linhas, fora = _classificar(event, ajuste)
    fracao = Decimal(minutos) / 60
    for linha in linhas:
        linha.marcada = marcadas is None or linha.role.id in marcadas
        linha.valor_funcao = linha.hora_funcao * fracao
        linha.valor_pessoa = linha.hora_pessoa * fracao

    conta = Conta(
        event=event, minutos=minutos, ajuste=ajuste, markup=markup, linhas=linhas, fora=fora
    )
    conta.total_caches = sum((x.valor_pessoa for x in conta.marcadas), Decimal("0"))
    conta.total_funcoes = sum((x.valor_funcao for x in conta.marcadas), Decimal("0"))
    conta.base = (conta.total_funcoes * markup).quantize(_UM_REAL, rounding=ROUND_CEILING)
    conta.com_nota = bool(event.with_invoice)
    conta.valor_cliente = conta.base
    if conta.com_nota and conta.base > 0:
        # A mesma conta da calculadora de orçamento: o imposto entra por dentro (÷ 0,84).
        conta.valor_cliente = (conta.base / divisor_da_nota()).quantize(
            _UM_REAL, rounding=ROUND_CEILING
        )
    conta.imposto = conta.valor_cliente - conta.base
    conta.assinatura = _assinatura(event, linhas, fora, ajuste, markup)
    return conta


def _texto_do_elenco(conta: Conta) -> str:
    """A mensagem que o Casting copia para o WhatsApp: nomes e valores a mais, sem valor de venda."""
    event = conta.event
    cabecalho = [f"Hora extra · {event.title}", f"{tempo_label(conta.minutos)} a mais"]
    if event.end_at:
        cabecalho[1] += f" (até as {_hora(conta.termino_novo)})"
    corpo = [
        f"• {x.pessoa} ({x.role.character_name}): {_brl(x.valor_pessoa)}" for x in conta.marcadas
    ]
    return "\n".join([*cabecalho, "", *corpo, "", f"Total: {_brl(conta.total_caches)}"])


def _mensagem_para_a_cliente(conta: Conta) -> str:
    tempo = tempo_label(conta.minutos)
    ate = f", até as {_hora(conta.termino_novo)}" if conta.event.end_at else ""
    nota = " (já com a nota fiscal)" if conta.com_nota else ""
    return (
        f"Oi! Para estender o evento em {tempo}{ate}, o valor é {_brl(conta.valor_cliente)}{nota}. "
        "Posso confirmar com a equipe?"
    )


def serializar_conta(conta: Conta, flags: dict) -> dict:
    """A conta no formato do contrato, com o corte por papel (FR-030).

    Args:
        conta: O resultado de `calcular`.
        flags: `_role_flags(user, impersonate)`: `show_casting` libera o cachê inteiro de cada
            pessoa; `show_comercial`, o valor da função e o bloco do cliente. Sem a flag a chave
            não existe — não basta a tela esconder.
    """
    event = conta.event
    linhas = []
    for x in conta.linhas:
        linha: dict[str, Any] = {
            "role_id": x.role.id,
            "personagem": x.role.character_name,
            "pessoa": x.pessoa,
            "funcao": x.funcao,
            "referencia": x.referencia,
            "abaixo_da_tabela": x.abaixo_da_tabela,
            "valor_hora": float(x.hora_pessoa),
            "valor_a_mais": float(x.valor_pessoa),
            "marcada": x.marcada,
            "situacao_pagamento": x.role.payment_status or "nao_pago",
        }
        if flags.get("show_casting"):
            linha["cache_atual"] = float(_dec(x.role.cache_value))
            linha["cache_novo"] = float(_dec(x.role.cache_value) + x.valor_pessoa)
        if flags.get("show_comercial"):
            linha["valor_hora_funcao"] = float(x.hora_funcao)
            linha["valor_funcao"] = float(x.valor_funcao)
        linhas.append(linha)
    dados: dict[str, Any] = {
        "minutos": conta.minutos,
        "tempo_label": tempo_label(conta.minutos),
        "termino_atual": event.end_at.isoformat() if event.end_at else None,
        "termino_novo": conta.termino_novo.isoformat() if conta.termino_novo else None,
        "linhas": linhas,
        "fora": conta.fora,
        "total_caches": float(conta.total_caches),
        "texto_elenco": _texto_do_elenco(conta),
        "assinatura": conta.assinatura,
        "ja_no_banco": [x.pessoa for x in conta.marcadas if x.no_banco],
    }
    if flags.get("show_comercial"):
        venda = _dec(event.sale_value)
        dados["cliente"] = {
            "total_funcoes": float(conta.total_funcoes),
            "markup": float(conta.markup),
            "base": float(conta.base),
            "com_nota": conta.com_nota,
            "imposto": float(conta.imposto),
            "valor": float(conta.valor_cliente),
            "venda_atual": float(venda),
            "venda_nova": float(venda + conta.valor_cliente),
            "mensagem": _mensagem_para_a_cliente(conta),
        }
    return dados


# ── Gravar ─────────────────────────────────────────────────────────────────────────────────────


def _travar(event: Any) -> tuple[Any, bool, bool]:
    """Trava e relê o evento inteiro; devolve o "antes" da venda (o de `acompanhar_bv_da_venda`).

    `estado_da_venda` relê só a venda; o término e as vagas também entram na conta, e outra gravação
    pode tê-los mudado entre a leitura da view e a trava.
    """
    from app.calendar.comercial_ops import estado_da_venda

    antes = estado_da_venda(event)
    db.session.refresh(event)
    db.session.expire(event, ["roles"])
    return antes


def _conta_conferida(
    event: Any, minutos: int, role_ids: list[int] | None, assinatura: Any
) -> Conta:
    """A conta refeita sob a trava; recusa se o evento saiu da regra, mudou ou ninguém fica."""
    _exigir_elegivel(event)
    conta = calcular(event, minutos, set(role_ids) if role_ids is not None else None)
    if not conta.linhas:
        raise HoraExtraRecusada(
            CODIGO_FORA_DO_ESCOPO, "Ninguém neste evento entra na conta da hora extra."
        )
    if conta.assinatura != assinatura:
        raise ContaMudou(conta)
    if not conta.marcadas:
        raise HoraExtraRecusada(
            "ninguem_marcado",
            "Selecione pelo menos uma pessoa.",
            status=400,
            fields={"role_ids": "Selecione pelo menos uma pessoa."},
        )
    return conta


def _preencher(registro: Any, conta: Conta) -> None:
    """Escreve a conta no registro e refaz as linhas (uma por pessoa marcada)."""
    registro.minutos = conta.minutos
    registro.total_caches = conta.total_caches
    registro.total_funcoes = conta.total_funcoes
    registro.ajuste = conta.ajuste
    registro.markup = conta.markup
    registro.imposto_nota = conta.imposto
    registro.valor_cliente = conta.valor_cliente
    registro.linhas = [
        HoraExtraLinha(
            event_role_id=x.role.id,
            talento_id=x.role.talent_id,
            talento_nome=x.pessoa[:200],
            personagem=(x.role.character_name or "")[:120],
            funcao=x.funcao[:200],
            referencia=x.referencia,
            hora_funcao=x.hora_funcao,
            hora_pessoa=x.hora_pessoa,
            valor_funcao=x.valor_funcao,
            valor_pessoa=x.valor_pessoa,
        )
        for x in conta.marcadas
    ]


def _aguardando(event_id: int) -> Any | None:
    return HoraExtraDoEvento.query.filter_by(event_id=event_id, situacao=SIT_AGUARDANDO).first()


def _log(event: Any, autor_nome: str, papel: str, mensagem: str) -> None:
    db.session.add(
        EventLog(
            event_id=event.id,
            actor_name=(autor_nome or "—")[:120],
            actor_role=papel,
            message=mensagem,
            created_at=datetime.now(tz=_TZ),
        )
    )


def _avisar_elenco_confirmado(event: Any, registro: Any, autor_id: int | None) -> None:
    """Sino da Comercial e dos Superadmins: o elenco topou, falta a cliente (FR-022)."""
    from app.notificacoes import notificacoes_ops as n

    n.marcar_lidas_por_entidade("calendar_event", event.id, n.KIND_HORA_EXTRA_ELENCO)
    n.emitir(
        n.KIND_HORA_EXTRA_ELENCO,
        title=f"Hora extra em {event.title}: elenco confirmado",
        body=(
            f"{tempo_label(registro.minutos)} a mais, {_pessoas(len(registro.linhas))}. "
            f"Valor a cobrar da cliente: {_brl(registro.valor_cliente)}."
        ),
        link_path=f"/events/{event.id}",
        entidade=("calendar_event", event.id),
        dedupe_key=f"{n.KIND_HORA_EXTRA_ELENCO}:{registro.id}:{now_sp():%Y%m%d%H%M%S%f}",
        severity="urgent",
        destinatarios=n._sem_o_autor(n.KIND_HORA_EXTRA_ELENCO, autor_id),
    )


def _avisar_decisao(event: Any, registro: Any, autor_id: int | None) -> None:
    """Sino do Casting: a hora extra foi aplicada, descartada ou desfeita — sem valor de cliente."""
    from app.notificacoes import notificacoes_ops as n

    tempo = tempo_label(registro.minutos)
    quantas = _pessoas(len(registro.linhas))
    if registro.situacao == SIT_APLICADA:
        titulo = f"Hora extra aplicada: {event.title}"
        corpo = (
            f"{tempo} a mais, {quantas}. Cachês a mais: {_brl(registro.total_caches)}, já lançados."
        )
    elif registro.situacao == SIT_DESFEITA:
        titulo = f"Hora extra desfeita: {event.title}"
        corpo = f"Os cachês de {quantas} voltaram ao valor de antes da hora extra de {tempo}."
    else:
        titulo = f"Hora extra descartada: {event.title}"
        corpo = f"A conta de {tempo} a mais não foi aplicada. Nada mudou no evento."
    n.marcar_lidas_por_entidade("calendar_event", event.id, n.KIND_HORA_EXTRA_ELENCO)
    n.emitir(
        n.KIND_HORA_EXTRA_DECIDIDA,
        title=titulo,
        body=corpo,
        link_path=f"/events/{event.id}",
        entidade=("calendar_event", event.id),
        dedupe_key=f"{n.KIND_HORA_EXTRA_DECIDIDA}:{registro.id}:{registro.situacao}",
        destinatarios=n._sem_o_autor(n.KIND_HORA_EXTRA_DECIDIDA, autor_id),
    )


def confirmar_elenco(
    event: Any,
    *,
    minutos: int,
    role_ids: list[int] | None,
    assinatura: Any,
    autor_id: int | None,
    autor_nome: str,
) -> Any:
    """ "Elenco confirmado" (FR-021a): guarda a conta do Casting à espera da cliente. Sem commit.

    Não muda venda, cachê nem horário. Uma conta `aguardando` por evento: confirmar de novo regrava
    a mesma linha (o índice único parcial segura dois Castings ao mesmo tempo).

    Raises:
        HoraExtraRecusada: evento fora da regra, antes do dia ou ninguém marcado.
        ContaMudou: o evento mudou desde que a tela abriu.
    """
    _travar(event)
    conta = _conta_conferida(event, minutos, role_ids, assinatura)
    registro = _aguardando(event.id)
    if registro is None:
        registro = HoraExtraDoEvento(event_id=event.id, situacao=SIT_AGUARDANDO, criado_em=now_sp())
        db.session.add(registro)
    _preencher(registro, conta)
    registro.confirmado_por_id = autor_id
    registro.confirmado_por_nome = (autor_nome or "—")[:120]
    registro.confirmado_em = now_sp()
    db.session.flush()
    _log(
        event,
        autor_nome,
        "Casting",
        f"Hora extra de {tempo_label(minutos)}: elenco confirmado ({_pessoas(len(conta.marcadas))}, "
        f"cachês a mais {_brl(conta.total_caches)}). Aguardando a cliente.",
    )
    _avisar_elenco_confirmado(event, registro, autor_id)
    return registro


_SUFIXO_NOTA = " · hora extra "


def _avisos_do_que_nao_acompanha(event: Any) -> list[str]:
    """O que a venda maior não corrige sozinha (FR-019): comissão paga, nota emitida, contrato."""
    avisos = []
    paga = CommissionPayment.query.filter(
        CommissionPayment.event_id == event.id, CommissionPayment.status.in_(_SITUACOES_NO_BANCO)
    ).first()
    if paga is not None:
        avisos.append(
            "A comissão deste evento já foi paga ou está no banco: a parte da hora extra não entra sozinha."
        )
    if EventInvoice.query.filter_by(event_id=event.id).first() is not None:
        avisos.append("Já existe nota fiscal neste evento: a hora extra precisa de nota própria.")
    if EventContract.query.filter_by(event_id=event.id, is_signed=True).first() is not None:
        avisos.append("O contrato assinado não inclui a hora extra.")
    return avisos


def aplicar(
    event: Any,
    *,
    minutos: int,
    role_ids: list[int] | None,
    assinatura: Any,
    manter_termino: bool,
    autor_id: int | None,
    autor_nome: str,
    papel: str,
    sincronizar_comissao: Any,
) -> Resultado:
    """ "Aplicar hora extra" (FR-017): venda, acréscimo, cachês, limites, término e registro. Sem commit.

    Tudo na mesma transação, sob a trava do evento: ou muda tudo, ou a view desfaz. A linha de
    acréscimo é só informação; quem carrega o dinheiro para a cobrança, a comissão e o DRE é o valor
    da venda. Vaga No banco ou Paga não bloqueia: segue o caminho da 368 (`alteracao_cache_ops`).

    Args:
        event: O `CalendarEvent`.
        minutos: Tempo a mais, já validado.
        role_ids: Vagas de quem fica; ``None`` = todas.
        assinatura: A assinatura que a tela recebeu do cálculo.
        manter_termino: "O horário já está certo" — não estende o término.
        autor_id: `User.id` de quem aplica.
        autor_nome: Nome para o registro, o histórico e o rastro da 368.
        papel: "Comercial" ou "Superadmin", para o histórico.
        sincronizar_comissao: `_sync_commission_payment`, injetado pela view (a agenda não importa
            do financeiro).

    Returns:
        O `Resultado`, para a view comitar e chamar `depois_do_commit`.

    Raises:
        HoraExtraRecusada: evento fora da regra, antes do dia ou ninguém marcado.
        ContaMudou: o evento mudou desde que a tela abriu.
    """
    from app.calendar.casting_ops import _cache_changes
    from app.calendar.comercial_ops import acompanhar_bv_da_venda
    from app.financeiro import alteracao_cache_ops, valor_fechado_ops

    antes = _travar(event)
    conta = _conta_conferida(event, minutos, role_ids, assinatura)
    agora = now_sp()
    valor = conta.valor_cliente
    tempo = tempo_label(minutos)

    venda_antes = _dec(event.sale_value)
    event.sale_value = venda_antes + valor
    if event.sale_value_gross is not None:
        event.sale_value_gross = _dec(event.sale_value_gross) + valor
    db.session.add(
        EventAcrescimo(
            event_id=event.id,
            tipo=TIPO_ACRESCIMO,
            descricao=f"{tempo} a mais no dia do evento",
            is_percent=False,
            value=valor,
            amount_brl=valor,
            is_bv=False,
        )
    )

    registro = _aguardando(event.id)
    if registro is None:
        registro = HoraExtraDoEvento(event_id=event.id, criado_em=agora)
        db.session.add(registro)
    registro.situacao = SIT_APLICADA
    _preencher(registro, conta)
    por_vaga = {linha.event_role_id: linha for linha in registro.linhas}

    resultado = Resultado(registro=registro)
    alteracoes = []
    for x in conta.marcadas:
        role = x.role
        foto = alteracao_cache_ops.tirar_foto(role)
        cache_antes = _dec(role.cache_value)
        cap_antes = role.cache_cap
        role.cache_value = cache_antes + x.valor_pessoa
        # O limite sobe junto: a hora extra nunca esbarra no limite da vaga.
        if role.cache_cap is not None:
            role.cache_cap = _dec(role.cache_cap) + x.valor_pessoa
            role.cache_cap_note = f"{role.cache_cap_note or ''}{_SUFIXO_NOTA}{_brl(x.valor_pessoa)}"
        if role.teto_autorizado is not None:
            role.teto_autorizado = _dec(role.teto_autorizado) + x.valor_pessoa
        linha = por_vaga[role.id]
        linha.cache_antes, linha.cache_depois = cache_antes, role.cache_value
        linha.cap_antes, linha.cap_depois = cap_antes, role.cache_cap
        alteracoes.append(
            alteracao_cache_ops.registrar(
                event, role, foto, autor_id=autor_id, autor_nome=autor_nome, agora=agora
            )
        )
        # Feature 401: vaga coberta soma no valor fechado, e o e-mail cita o valor fechado, não a parte.
        fechado = valor_fechado_ops.somar_ao_valor(role, x.valor_pessoa)
        if role.invite_status == "accepted":
            antes_dela, depois_dela = fechado or (cache_antes, role.cache_value)
            mudancas = _cache_changes(
                antes_dela, depois_dela, role.travel_cache, role.travel_cache
            )
            role.event_changed_at = agora
            role.change_description = "\n".join(mudancas)
            resultado.emails.append((role, mudancas))

    registro.termino_antes = event.end_at
    registro.mexeu_no_termino = not manter_termino
    if not manter_termino:
        event.end_at = event.end_at + timedelta(minutes=minutos)
    registro.termino_depois = event.end_at
    registro.venda_antes, registro.venda_depois = venda_antes, event.sale_value
    registro.aplicado_por_id = autor_id
    registro.aplicado_por_nome = (autor_nome or "—")[:120]
    registro.aplicado_em = agora
    db.session.flush()
    db.session.expire(event, ["acrescimos"])

    aviso_bv = acompanhar_bv_da_venda(event, antes, actor_name=autor_nome, tz=_TZ)
    sincronizar_comissao(event)

    horario = (
        f"término {_hora(registro.termino_antes)} → {_hora(registro.termino_depois)}"
        if registro.mexeu_no_termino
        else "término mantido"
    )
    _log(
        event,
        autor_nome,
        papel,
        f"Hora extra de {tempo} aplicada: cliente {_brl(valor)} (venda {_brl(venda_antes)} → "
        f"{_brl(event.sale_value)}), cachês a mais {_brl(conta.total_caches)} "
        f"({_pessoas(len(conta.marcadas))}); {horario}.",
    )
    _avisar_decisao(event, registro, autor_id)

    frase_368 = alteracao_cache_ops.frase_para_quem_salvou(alteracoes)
    resultado.avisos = [a for a in (frase_368, aviso_bv, *_avisos_do_que_nao_acompanha(event)) if a]
    resultado.empurrar_ao_google = registro.mexeu_no_termino
    return resultado


def descartar(registro: Any, *, autor_id: int | None, autor_nome: str, papel: str) -> Any:
    """Descarta a conta que o Casting deixou pronta (a cliente não quis). Sem commit.

    Returns:
        O `CalendarEvent` do registro.

    Raises:
        HoraExtraRecusada: a conta já não está aguardando (`codigo="situacao"`).
    """
    event = CalendarEvent.query.get(registro.event_id)
    _travar(event)
    db.session.refresh(registro)
    if registro.situacao != SIT_AGUARDANDO:
        raise HoraExtraRecusada("situacao", "Esta conta já foi aplicada ou descartada.")
    registro.situacao = SIT_DESCARTADA
    registro.encerrado_por_id = autor_id
    registro.encerrado_por_nome = (autor_nome or "—")[:120]
    registro.encerrado_em = now_sp()
    db.session.flush()
    _log(
        event,
        autor_nome,
        papel,
        f"Conta de hora extra de {tempo_label(registro.minutos)} descartada.",
    )
    _avisar_decisao(event, registro, autor_id)
    return event


def _acrescimo_da_hora_extra(event_id: int, valor: Any) -> Any | None:
    """A linha "Hora extra" daquele valor. Sem FK de propósito: salvar a aba Comercial apaga e
    recria todas as linhas de acréscimo, e um id guardado morreria no primeiro salvar (R4)."""
    return (
        EventAcrescimo.query.filter(
            EventAcrescimo.event_id == event_id,
            EventAcrescimo.tipo == TIPO_ACRESCIMO,
            EventAcrescimo.is_bv.is_(False),
            EventAcrescimo.amount_brl == _dec(valor),
        )
        .order_by(EventAcrescimo.id.desc())
        .with_for_update()
        .first()
    )


def _sem_o_sufixo(nota: str | None, valor: Any) -> str | None:
    """Tira da nota do limite o " · hora extra R$ X" que a aplicação pôs (a última ocorrência)."""
    sufixo = f"{_SUFIXO_NOTA}{_brl(valor)}"
    if not nota or sufixo not in nota:
        return nota
    inicio = nota.rfind(sufixo)
    return (nota[:inicio] + nota[inicio + len(sufixo) :]) or None


def desfazer(
    registro: Any,
    *,
    autor_id: int | None,
    autor_nome: str,
    papel: str,
    sincronizar_comissao: Any,
) -> tuple[Any, Resultado]:
    """Desfaz uma hora extra aplicada (FR-026): venda, acréscimo, cachês, limites e término voltam.

    Recusa quando o que a hora extra deixou já não está lá (FR-027) — desfazer por cima de outra
    mudança devolveria um número que ninguém escolheu. Sem commit.

    Returns:
        `(evento, Resultado)`.

    Raises:
        HoraExtraRecusada: com `codigo` `situacao`, `cache_no_banco`, `cache_mudou`,
            `acrescimo_mudou` ou `venda_mudou`.
    """
    from app.calendar.casting_ops import _cache_changes
    from app.calendar.comercial_ops import acompanhar_bv_da_venda

    event = CalendarEvent.query.get(registro.event_id)
    antes = _travar(event)
    db.session.refresh(registro)
    if registro.situacao != SIT_APLICADA:
        frase = (
            "Esta hora extra já foi desfeita."
            if registro.situacao == SIT_DESFEITA
            else "Esta conta não foi aplicada."
        )
        raise HoraExtraRecusada("situacao", frase)
    if event.is_cancelled:
        raise HoraExtraRecusada(
            CODIGO_FORA_DO_ESCOPO, "Evento cancelado: a hora extra fica como está."
        )

    vagas = {r.id: r for r in event.roles}
    pares = [(linha, vagas.get(linha.event_role_id)) for linha in registro.linhas]
    no_banco = [
        linha.talento_nome or linha.personagem
        for linha, role in pares
        if role is not None and (role.payment_status or "nao_pago") in _SITUACOES_NO_BANCO
    ]
    if no_banco:
        raise HoraExtraRecusada(
            "cache_no_banco",
            f"Não é possível desfazer: o cachê de {', '.join(no_banco)} já está no banco ou pago.",
        )
    mudou = [
        linha.personagem
        for linha, role in pares
        if role is None
        or role.talent_id != linha.talento_id
        or _dec(role.cache_value) != _dec(linha.cache_depois)
    ]
    if mudou:
        raise HoraExtraRecusada(
            "cache_mudou",
            f"Não é possível desfazer: o cachê ou a pessoa de {', '.join(mudou)} mudou depois desta "
            "hora extra. Com mais de uma hora extra no evento, desfaça primeiro a mais nova.",
        )
    valor = _dec(registro.valor_cliente)
    acrescimo = _acrescimo_da_hora_extra(event.id, valor)
    if acrescimo is None:
        raise HoraExtraRecusada(
            "acrescimo_mudou",
            f'Não é possível desfazer: o acréscimo "Hora extra" de {_brl(valor)} não está mais no evento.',
        )
    if event.sale_value is None or _dec(event.sale_value) < valor:
        raise HoraExtraRecusada(
            "venda_mudou",
            "Não é possível desfazer: o valor da venda ficou menor que o da hora extra.",
        )

    from app.financeiro import valor_fechado_ops

    agora = now_sp()
    resultado = Resultado(registro=registro)
    event.sale_value = _dec(event.sale_value) - valor
    if event.sale_value_gross is not None and _dec(event.sale_value_gross) >= valor:
        event.sale_value_gross = _dec(event.sale_value_gross) - valor
    db.session.delete(acrescimo)

    for linha, role in pares:
        a_menos = _dec(linha.valor_pessoa)
        cache_antes = _dec(role.cache_value)
        role.cache_value = cache_antes - a_menos
        if role.cache_cap is not None and linha.cap_depois is not None:
            role.cache_cap = _dec(role.cache_cap) - a_menos
            role.cache_cap_note = _sem_o_sufixo(role.cache_cap_note, a_menos)
        if role.teto_autorizado is not None and _dec(role.teto_autorizado) >= a_menos:
            role.teto_autorizado = _dec(role.teto_autorizado) - a_menos
        # Feature 401: vaga coberta soma no valor fechado, e o e-mail cita o valor fechado, não a parte.
        fechado = valor_fechado_ops.somar_ao_valor(role, -a_menos)
        if role.invite_status == "accepted":
            antes_dela, depois_dela = fechado or (cache_antes, role.cache_value)
            mudancas = _cache_changes(
                antes_dela, depois_dela, role.travel_cache, role.travel_cache
            )
            role.event_changed_at = agora
            role.change_description = "\n".join(mudancas)
            resultado.emails.append((role, mudancas))

    if registro.mexeu_no_termino:
        if event.end_at == registro.termino_depois and registro.termino_antes is not None:
            event.end_at = registro.termino_antes
            resultado.empurrar_ao_google = True
        else:
            resultado.avisos.append(
                "O horário de término foi alterado depois da hora extra e ficou como está."
            )
    registro.situacao = SIT_DESFEITA
    registro.encerrado_por_id = autor_id
    registro.encerrado_por_nome = (autor_nome or "—")[:120]
    registro.encerrado_em = agora
    db.session.flush()
    db.session.expire(event, ["acrescimos"])

    aviso_bv = acompanhar_bv_da_venda(event, antes, actor_name=autor_nome, tz=_TZ)
    sincronizar_comissao(event)
    _log(
        event,
        autor_nome,
        papel,
        f"Hora extra de {tempo_label(registro.minutos)} desfeita: venda de volta a {_brl(event.sale_value)}, "
        f"cachês de {_pessoas(len(pares))} de volta ao valor anterior.",
    )
    _avisar_decisao(event, registro, autor_id)
    if aviso_bv:
        resultado.avisos.append(aviso_bv)
    resultado.avisos.extend(_avisos_do_que_nao_acompanha(event))
    return event, resultado


def depois_do_commit(event: Any, resultado: Resultado) -> list[str]:
    """E-mail de cachê alterado e término no Google — só depois de a hora extra estar gravada.

    O push é a primeira edição de horário que nasce com a trava `CALENDAR_SUPPRESS_EVENT_WRITES`:
    processo local não escreve na agenda da empresa. Falha do Google não desfaz a hora extra (o
    dinheiro já mudou); vira aviso para quem aplicou acertar o horário por lá.

    Returns:
        Os avisos da gravação mais o do Google, se houver.
    """
    avisos = list(resultado.avisos)
    for role, mudancas in resultado.emails:
        send_async(send_event_changed_email, role, mudancas)
    if not resultado.empurrar_ao_google or not event.google_event_id or event.is_google_missing:
        return avisos
    if current_app.config.get("CALENDAR_SUPPRESS_EVENT_WRITES", True):
        logger.info(
            "[hora_extra] término do evento %s não enviado ao Google (trava ligada)", event.id
        )
        return avisos
    from app.calendar.event_ops import _push_cabecalho_ao_google

    try:
        _push_cabecalho_ao_google(event)
    except Exception:  # noqa: BLE001 — o Google fora do ar não pode derrubar a resposta de quem aplicou
        logger.exception("[hora_extra] falha ao enviar o término do evento %s ao Google", event.id)
        avisos.append(
            f"O término novo ({_hora(event.end_at)}) não foi enviado ao Google Agenda. Ajuste o horário por lá."
        )
    return avisos


# ── Leitura ────────────────────────────────────────────────────────────────────────────────────


def _serializar_registro(registro: Any, flags: dict) -> dict:
    def _iso(dt: datetime | None) -> str | None:
        return dt.isoformat(timespec="seconds") if dt else None

    dados: dict[str, Any] = {
        "id": registro.id,
        "situacao": registro.situacao,
        "situacao_label": SITUACAO_LABELS.get(registro.situacao, registro.situacao),
        "minutos": registro.minutos,
        "tempo_label": tempo_label(registro.minutos),
        "criado_em": _iso(registro.criado_em),
        "confirmado_por": registro.confirmado_por_nome,
        "confirmado_em": _iso(registro.confirmado_em),
        "aplicado_por": registro.aplicado_por_nome,
        "aplicado_em": _iso(registro.aplicado_em),
        "encerrado_por": registro.encerrado_por_nome,
        "encerrado_em": _iso(registro.encerrado_em),
        "termino_antes": _iso(registro.termino_antes),
        "termino_depois": _iso(registro.termino_depois),
        "mexeu_no_termino": bool(registro.mexeu_no_termino),
        "total_caches": float(registro.total_caches),
        "linhas": [],
    }
    for linha in registro.linhas:
        item: dict[str, Any] = {
            "role_id": linha.event_role_id,
            "personagem": linha.personagem,
            "pessoa": linha.talento_nome,
            "funcao": linha.funcao,
            "referencia": linha.referencia,
            "valor_hora": float(linha.hora_pessoa),
            "valor_a_mais": float(linha.valor_pessoa),
        }
        if flags.get("show_comercial"):
            item["valor_hora_funcao"] = float(linha.hora_funcao)
            item["valor_funcao"] = float(linha.valor_funcao)
        dados["linhas"].append(item)
    if flags.get("show_comercial"):
        dados.update(
            total_funcoes=float(registro.total_funcoes),
            markup=float(registro.markup),
            ajuste=float(registro.ajuste),
            imposto=float(registro.imposto_nota or 0),
            valor_cliente=float(registro.valor_cliente),
        )
    return dados


def resumo_do_evento(event: Any, flags: dict) -> dict | None:
    """O bloco `hora_extra` do detalhe do evento, ou ``None`` para quem não o vê.

    Args:
        event: O `CalendarEvent`.
        flags: `_role_flags(user, impersonate)` — o bloco segue o "Ver como" (FR-031).

    Returns:
        Disponibilidade da ação, o que o papel pode fazer e os registros do evento (mais novo
        primeiro), com o corte do Casting; ``None`` sem `show_casting` nem `show_comercial`.
    """
    if not (flags.get("show_casting") or flags.get("show_comercial")):
        return None
    codigo, motivo = elegibilidade(event)
    registros = (
        HoraExtraDoEvento.query.filter_by(event_id=event.id)
        .order_by(HoraExtraDoEvento.id.desc())
        .all()
    )
    return {
        "disponivel": codigo is None,
        "codigo": codigo,
        "motivo": motivo,
        "pode_confirmar_elenco": bool(flags.get("show_casting")),
        "pode_aplicar": bool(flags.get("can_confirm")),
        "ve_cliente": bool(flags.get("show_comercial")),
        "registros": [_serializar_registro(r, flags) for r in registros],
    }


def previa(ajuste: Any, markup: Any) -> list[dict]:
    """A hora extra das funções mais comuns com os números que a tela está testando (FR-028).

    A conta mora aqui para a tela não reescrever a regra em TypeScript.

    Args:
        ajuste: O ajuste do cachê (já validado).
        markup: O markup da hora extra (já validado).

    Returns:
        Uma linha por função: `funcao`, `valor_hora` (pessoa) e `cliente_hora`.
    """
    from app.orcamento.pricing import (
        get_ator_prices,
        get_cantor_prices,
        get_coordenador_prices,
        get_tecnico_prices,
    )

    aj, mk = _dec(ajuste), _dec(markup)
    funcoes = [
        ("Ator de receptivo", get_ator_prices("cara_limpa", False, False)[3]),
        ("Ator de show", get_ator_prices("cara_limpa", True, False)[3]),
        ("Cantor de show", get_cantor_prices(True, False)[3]),
        ("Coordenador de receptivo", get_coordenador_prices(False, 1)[3]),
        ("Coordenador de show", get_coordenador_prices(True, 1)[3]),
        ("Técnico de som", get_tecnico_prices()[3]),
    ]
    linhas = []
    for rotulo, cache_4h in funcoes:
        hora = hora_da_funcao(cache_4h, aj)
        cliente = (hora * mk).quantize(_UM_REAL, rounding=ROUND_CEILING)
        linhas.append({"funcao": rotulo, "valor_hora": float(hora), "cliente_hora": float(cliente)})
    return linhas
