"""Valor fechado de cachê por pessoa (feature 401).

O combinado é do pacote e da pessoa; o custo continua na vaga. O Superadmin informa um valor por
pessoa e marca as vagas dela; aqui o valor é dividido e a parte de cada vaga é gravada em
``EventRole.cache_value``, que é o que custo, DRE, diferença depois do banco (383) e desconto de
material (399) já leem. O que o pacote muda é quem mexe no valor e como ele é pago e mostrado.

Regras que não podem se perder:

- Enquanto nada foi para o banco, a soma das partes nas casas vivas é igual ao valor fechado, ao
  centavo. Quem garante é ``recompor``: chamada pelas portas que mexem na escala e, como rede, por
  ``ressincronizar`` ao abrir a Planilha, o CSV e o pacote.
- O valor fechado nunca muda sozinho: casa cancelada só redistribui. A exceção é a hora extra (374).
- A parte é conta interna. Portal e convite mostram o valor fechado (``do_portal``), nunca a parte.
- A parte acima do limite não vira limite autorizado da vaga (339): quem entra no lugar volta ao
  limite do orçamento.

Módulo puro: autor por parâmetro, nada de ``flask.request``. Não comita, salvo ``ressincronizar``.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from decimal import ROUND_DOWN, Decimal, InvalidOperation
from typing import Any

from sqlalchemy import DateTime, and_, cast, func, or_, select
from sqlalchemy.orm import aliased, contains_eager, joinedload

from app import db
from app.constants import TZ_SP, now_sp
from app.models import (
    CalendarEvent,
    EventLog,
    EventRole,
    Talent,
    ValorFechado,
    ValorFechadoPessoa,
)
from app.money import format_brl

TIPO_ITEM_PLANILHA = "valor_fechado"
ENTIDADE = "valor_fechado"

#: O que o pacote fez para a pessoa estar na vaga — e por isso o que desmarcar a casa desfaz.
ORIGEM_CRIADA = "criada"
ORIGEM_ESCALADA = "escalada"

NAO_PAGO = "nao_pago"
NO_BANCO = "no_banco"
PAGO = "pago"

MAX_DIAS = 62
MAX_NOME = 80
MAX_OBSERVACAO = 300
MAX_FUNCAO = 120
_TETO_DO_CAMPO = Decimal("99999999.99")
_CENTAVO = Decimal("0.01")
_ZERO = Decimal("0.00")

#: Campo que não veio no corpo: diferente de ``None``, que apaga.
FALTA: Any = object()

MSG_NO_BANCO = "Este pagamento já foi para o banco. Só o valor e a observação podem mudar."


class ValorFechadoErro(Exception):
    """Recusa de regra de negócio; o endpoint traduz em ``json_error``.

    Attributes:
        mensagem: Texto pt-BR para a tela.
        status: Código HTTP.
        codigo: Código de máquina (``error.code``), quando a tela precisa agir.
        fields: Campo → mensagem, nos erros de validação.
    """

    def __init__(
        self,
        mensagem: str,
        status: int = 400,
        codigo: str | None = None,
        fields: dict[str, str] | None = None,
    ) -> None:
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status
        self.codigo = codigo
        self.fields = fields


@dataclass
class Avisar:
    """Os e-mails que saem depois do commit: convites novos e remoções."""

    convites: list[tuple[CalendarEvent, int, str]] = field(default_factory=list)
    remocoes: list[tuple[Talent, CalendarEvent, str]] = field(default_factory=list)


@dataclass(frozen=True)
class Pagamento:
    """Quando a pessoa recebe: a data do item na Planilha e se ela ainda está por vir."""

    data: date
    futuro: bool


# ── Leitura de entrada ─────────────────────────────────────────────────────────────────────────


def _campo(nome: str, mensagem: str) -> ValorFechadoErro:
    return ValorFechadoErro(mensagem, 400, None, {nome: mensagem})


def _dinheiro(valor: Any) -> Decimal:
    return Decimal(valor or 0).quantize(_CENTAVO)


def _brl(valor: Any) -> str:
    return f"R$ {format_brl(valor or 0)}"


def _ler_dinheiro(bruto: Any) -> Decimal | None:
    if bruto is None or isinstance(bruto, bool) or bruto == "":
        return None
    try:
        valor = Decimal(str(bruto))
    except InvalidOperation:
        return None
    return valor.quantize(_CENTAVO) if valor.is_finite() and abs(valor) <= _TETO_DO_CAMPO else None


def _ler_valor(bruto: Any) -> Decimal:
    valor = _ler_dinheiro(bruto)
    if valor is None or valor <= _ZERO:
        raise _campo("valor", "Informe o valor fechado.")
    return valor


def _ler_observacao(bruto: Any) -> str | None:
    texto = str(bruto or "").strip()
    if len(texto) > MAX_OBSERVACAO:
        raise _campo("observacao", f"Use até {MAX_OBSERVACAO} caracteres.")
    return texto or None


def _ler_data(bruto: Any, nome: str) -> date:
    try:
        return date.fromisoformat(str(bruto))
    except ValueError:
        raise _campo(nome, "Informe a data.") from None


def _ler_pacote(dados: dict) -> tuple[str, date, date, date | None]:
    nome = str(dados.get("nome") or "").strip()
    if not nome:
        raise _campo("nome", "Informe o nome.")
    if len(nome) > MAX_NOME:
        raise _campo("nome", f"Use até {MAX_NOME} caracteres.")
    inicio = _ler_data(dados.get("inicio"), "inicio")
    fim = _ler_data(dados.get("fim"), "fim")
    if fim < inicio:
        raise _campo("fim", "O fim não pode ser antes do início.")
    if (fim - inicio).days > MAX_DIAS:
        raise _campo("fim", f"O período vai até {MAX_DIAS} dias.")
    bruta = dados.get("data_pagamento")
    return nome, inicio, fim, _ler_data(bruta, "data_pagamento") if bruta else None


def _ler_vagas(bruto: Any) -> tuple[list[int], list[tuple[int, str]]]:
    """Separa as vagas que já existem (``role_id``) das de apoio a criar (``event_id`` + função)."""
    existentes: list[int] = []
    novas: list[tuple[int, str]] = []
    for item in bruto if isinstance(bruto, list) else []:
        if not isinstance(item, dict):
            raise _campo("vagas", "Vaga inválida.")
        try:
            if item.get("role_id") is not None:
                existentes.append(int(item["role_id"]))
                continue
            evento = int(item["event_id"])
        except (KeyError, TypeError, ValueError):
            raise _campo("vagas", "Vaga inválida.") from None
        funcao = " ".join(str(item.get("funcao") or "").split())[:MAX_FUNCAO]
        if not funcao:
            raise _campo("vagas", "Informe a função da pessoa no evento.")
        novas.append((evento, funcao))
    if len(set(existentes)) != len(existentes):
        raise _campo("vagas", "A mesma vaga foi marcada duas vezes.")
    return existentes, novas


# ── Divisão ────────────────────────────────────────────────────────────────────────────────────


def dividir(valor: Decimal, pesos: list[Decimal | None]) -> list[Decimal]:
    """Divide o valor pelos pesos; a sobra dos centavos vai para o último.

    Peso ``None`` (vaga sem limite) vale a média dos outros; sem nenhum peso, partes iguais.
    """
    conhecidos = [p for p in pesos if p is not None]
    media = sum(conhecidos, _ZERO) / len(conhecidos) if conhecidos else Decimal(1)
    completos = [media if p is None else p for p in pesos]
    total = sum(completos, _ZERO)
    if total <= 0:
        completos, total = [Decimal(1)] * len(pesos), Decimal(len(pesos))
    partes = [(valor * p / total).quantize(_CENTAVO, rounding=ROUND_DOWN) for p in completos]
    partes[-1] += valor - sum(partes, _ZERO)
    return partes


def _pesos(pessoa: ValorFechadoPessoa, vagas: list[EventRole]) -> list[Decimal | None]:
    if pessoa.divisao_manual:
        # As partes que o dono corrigiu são o peso; casa que acabou de entrar pesa a média.
        return [None if v.cache_value is None else _dinheiro(v.cache_value) for v in vagas]
    return [_dinheiro(v.cache_cap) if v.cache_cap else None for v in vagas]


def _viva(vaga: EventRole) -> bool:
    return vaga.event is not None and vaga.event.cancelled_at is None


def _no_banco(vagas: Iterable[EventRole]) -> bool:
    return any((v.payment_status or NAO_PAGO) != NAO_PAGO for v in vagas)


def _soma(vagas: Iterable[EventRole]) -> Decimal:
    return sum((_dinheiro(v.cache_value) for v in vagas), _ZERO)


def _vagas_de(pessoa_ids: Iterable[int]) -> dict[int, list[EventRole]]:
    """As vagas cobertas de cada pessoa, da primeira à última casa (canceladas inclusive)."""
    ids = list(pessoa_ids)
    if not ids:
        return {}
    por_pessoa: dict[int, list[EventRole]] = defaultdict(list)
    vagas = (
        EventRole.query.join(CalendarEvent, CalendarEvent.id == EventRole.event_id)
        .options(contains_eager(EventRole.event), joinedload(EventRole.talent))
        .filter(EventRole.valor_fechado_pessoa_id.in_(ids))
        .order_by(CalendarEvent.start_at.asc(), EventRole.id.asc())
        .all()
    )
    for vaga in vagas:
        por_pessoa[vaga.valor_fechado_pessoa_id].append(vaga)
    return por_pessoa


def _gravar_parte(
    vaga: EventRole, parte: Decimal | None, *, autor_id: int | None, autor_nome: str
) -> None:
    """Grava a parte pelo caminho da 368: depois do banco deixa rastro e gera a diferença (383)."""
    from app.financeiro import alteracao_cache_ops

    foto = alteracao_cache_ops.tirar_foto(vaga)
    vaga.cache_value = parte
    alteracao_cache_ops.registrar(
        vaga.event, vaga, foto, autor_id=autor_id, autor_nome=autor_nome, agora=now_sp()
    )


def _gravar_divisao(
    pessoa: ValorFechadoPessoa, vivas: list[EventRole], *, autor_id: int | None, autor_nome: str
) -> None:
    partes = dividir(_dinheiro(pessoa.valor), _pesos(pessoa, vivas))
    for vaga, parte in zip(vivas, partes, strict=True):
        if vaga.cache_value is None or _dinheiro(vaga.cache_value) != parte:
            _gravar_parte(vaga, parte, autor_id=autor_id, autor_nome=autor_nome)


def soltar(vaga: EventRole) -> None:
    """Tira a vaga do pacote. Não mexe em pessoa nem em cachê, e não refaz a divisão."""
    vaga.valor_fechado_pessoa_id = None
    vaga.valor_fechado_origem = None


def recompor(pessoa_ids: Iterable[int | None]) -> bool:
    """Põe as partes de volta em acordo com o valor fechado. Não comita.

    Vaga que passou para outra pessoa sai do pacote sem cachê (a parte nunca foi combinada com quem
    entrou). Quem já tem algo no banco não é redividido: dali em diante só o Superadmin muda.

    Returns:
        Se alguma coisa mudou.
    """
    ids = sorted({i for i in pessoa_ids if i})
    if not ids:
        return False
    db.session.flush()
    # A trava da pessoa segura duas leituras simultâneas que achariam a mesma soma errada.
    pessoas = (
        ValorFechadoPessoa.query.filter(ValorFechadoPessoa.id.in_(ids))
        .order_by(ValorFechadoPessoa.id.asc())
        .with_for_update()
        .all()
    )
    vagas = _vagas_de(ids)
    mudou = False
    for pessoa in pessoas:
        dela = []
        for vaga in vagas.get(pessoa.id, []):
            if vaga.talent_id == pessoa.talent_id:
                dela.append(vaga)
                continue
            soltar(vaga)
            if (vaga.payment_status or NAO_PAGO) == NAO_PAGO:
                vaga.cache_value = None
            mudou = True
        vivas = [v for v in dela if _viva(v)]
        if not vivas or _no_banco(vivas) or _soma(vivas) == _dinheiro(pessoa.valor):
            continue
        _gravar_divisao(pessoa, vivas, autor_id=pessoa.autor_id, autor_nome="Valor fechado")
        mudou = True
    db.session.flush()
    return mudou


def ressincronizar() -> None:
    """A rede das portas que não conhecem o pacote (sync do Google, exclusão de evento). Comita.

    Chamada ao abrir a Planilha, o CSV e o pacote, como ``_resync_pending_commissions``: são nove
    portas que excluem vaga e sete que trocam pessoa, e a soma tem de estar certa quando se paga.
    """
    linhas = (
        db.session.query(
            ValorFechadoPessoa.id,
            ValorFechadoPessoa.valor,
            ValorFechadoPessoa.talent_id,
            EventRole.talent_id,
            EventRole.cache_value,
            EventRole.payment_status,
        )
        .join(EventRole, EventRole.valor_fechado_pessoa_id == ValorFechadoPessoa.id)
        .join(CalendarEvent, CalendarEvent.id == EventRole.event_id)
        .filter(CalendarEvent.cancelled_at.is_(None))
        .all()
    )
    somas: dict[int, Decimal] = defaultdict(lambda: _ZERO)
    valores: dict[int, Decimal] = {}
    fechadas: set[int] = set()
    errados: set[int] = set()
    for pessoa_id, valor, dona, na_vaga, parte, situacao in linhas:
        valores[pessoa_id] = _dinheiro(valor)
        somas[pessoa_id] += _dinheiro(parte)
        if (situacao or NAO_PAGO) != NAO_PAGO:
            fechadas.add(pessoa_id)
        if na_vaga != dona:
            errados.add(pessoa_id)
    errados |= {p for p, v in valores.items() if p not in fechadas and somas[p] != v}
    if errados and recompor(errados):
        db.session.commit()


def pessoas_dos_eventos(event_ids: Iterable[int]) -> set[int]:
    """Quem tem valor fechado nestes eventos — guarde antes de mexer na escala, para ``recompor``."""
    ids = list(event_ids)
    if not ids:
        return set()
    linhas = (
        db.session.query(EventRole.valor_fechado_pessoa_id)
        .filter(EventRole.event_id.in_(ids), EventRole.valor_fechado_pessoa_id.isnot(None))
        .distinct()
        .all()
    )
    return {pid for (pid,) in linhas}


# ── Travas das outras portas ───────────────────────────────────────────────────────────────────


def nome_do_pacote(vaga: EventRole) -> str:
    """O nome do pacote que cobre a vaga ("" quando nenhum)."""
    pessoa = vaga.valor_fechado_pessoa if vaga.valor_fechado_pessoa_id else None
    return pessoa.pacote.nome if pessoa is not None else ""


def mensagem_da_trava(vaga: EventRole) -> str:
    """Por que o cachê desta vaga não muda por aqui."""
    return (
        f'O cachê desta vaga faz parte do valor fechado "{nome_do_pacote(vaga)}". '
        "Altere em Financeiro, Valores fechados."
    )


def recusar_cache_diferente(vaga: EventRole, novo: Decimal | None) -> None:
    """Levanta 409 quando outra porta tenta mudar o cachê de uma vaga coberta.

    Cachê ausente ou igual passa: o card e o formulário reenviam a vaga inteira.
    """
    if vaga.valor_fechado_pessoa_id is None or novo is None:
        return
    if _dinheiro(novo) != _dinheiro(vaga.cache_value):
        raise ValorFechadoErro(mensagem_da_trava(vaga), 409, TIPO_ITEM_PLANILHA)


def somar_ao_valor(vaga: EventRole, delta: Decimal) -> tuple[Decimal, Decimal] | None:
    """Hora extra (374) numa vaga coberta: o valor fechado sobe (ou desce) junto com a parte.

    Quem chama já mudou o ``cache_value`` da vaga; aqui só o combinado acompanha.

    Returns:
        ``(antes, depois)`` do valor fechado, para o e-mail nunca citar a parte; ``None`` quando a
        vaga não é coberta.
    """
    if vaga.valor_fechado_pessoa_id is None:
        return None
    pessoa = db.session.get(ValorFechadoPessoa, vaga.valor_fechado_pessoa_id)
    if pessoa is None:
        return None
    antes = _dinheiro(pessoa.valor)
    pessoa.valor = antes + _dinheiro(delta)
    pessoa.atualizado_em = now_sp()
    return antes, pessoa.valor


# ── Pacote ─────────────────────────────────────────────────────────────────────────────────────


def _travar(pacote_id: int) -> ValorFechado:
    pacote = db.session.get(ValorFechado, pacote_id, with_for_update=True)
    if pacote is None:
        raise ValorFechadoErro("Valor fechado não encontrado.", 404)
    return pacote


def _travar_pessoa(pacote_id: int, pessoa_id: int) -> ValorFechadoPessoa:
    _travar(pacote_id)
    pessoa = ValorFechadoPessoa.query.filter_by(id=pessoa_id, valor_fechado_id=pacote_id).first()
    if pessoa is None:
        raise ValorFechadoErro("Esta pessoa não está mais no pacote.", 404)
    return pessoa


def _log(event_id: int, autor_nome: str, mensagem: str) -> None:
    db.session.add(
        EventLog(
            event_id=event_id,
            actor_name=autor_nome,
            actor_role="Superadmin",
            message=mensagem,
            created_at=datetime.now(tz=TZ_SP),
        )
    )


def criar_pacote(dados: dict, *, autor_id: int | None, autor_nome: str) -> ValorFechado:
    """Cria o pacote, ainda sem ninguém. Não comita."""
    nome, inicio, fim, data_pagamento = _ler_pacote(dados)
    agora = now_sp()
    pacote = ValorFechado(
        nome=nome,
        inicio=inicio,
        fim=fim,
        data_pagamento=data_pagamento,
        criado_por=autor_id,
        criado_por_nome=(autor_nome or "—")[:120],
        criado_em=agora,
        atualizado_em=agora,
    )
    db.session.add(pacote)
    db.session.flush()
    return pacote


def alterar_pacote(pacote_id: int, dados: dict) -> ValorFechado:
    """Muda nome, período ou data do pagamento. Não comita.

    A data não muda depois que alguém do pacote foi para o banco: levaria uma linha paga de um mês
    da Planilha para outro.
    """
    pacote = _travar(pacote_id)
    atuais = {
        "nome": pacote.nome,
        "inicio": pacote.inicio,
        "fim": pacote.fim,
        "data_pagamento": pacote.data_pagamento,
    }
    nome, inicio, fim, data_pagamento = _ler_pacote({**atuais, **dados})
    if data_pagamento != pacote.data_pagamento:
        vagas = _vagas_de(p.id for p in pacote.pessoas)
        if any(_no_banco(v) for v in vagas.values()):
            raise ValorFechadoErro(
                "A data não muda depois que um pagamento do pacote foi para o banco.",
                409,
                NO_BANCO,
            )
    pacote.nome, pacote.inicio, pacote.fim = nome, inicio, fim
    pacote.data_pagamento = data_pagamento
    pacote.atualizado_em = now_sp()
    db.session.flush()
    return pacote


def _desligar(pessoa: ValorFechadoPessoa, vagas: list[EventRole], autor_nome: str) -> None:
    """Tira a pessoa do pacote sem desfazer nada: escala e cachê da divisão ficam."""
    if _no_banco(vagas):
        raise ValorFechadoErro(
            f"O pagamento de {_nome(pessoa.talent)} já foi para o banco. "
            "Para excluir, volte a situação para Não pago na Planilha.",
            409,
            NO_BANCO,
        )
    for vaga in vagas:
        _log(
            vaga.event_id,
            autor_nome,
            f"Valor fechado {pessoa.pacote.nome}: {_nome(pessoa.talent)} saiu do pacote; "
            f"o cachê de {vaga.character_name} fica em {_brl(vaga.cache_value)}",
        )
        soltar(vaga)
    db.session.flush()
    db.session.delete(pessoa)


def excluir_pacote(pacote_id: int, *, autor_nome: str) -> str:
    """Exclui o pacote; as vagas voltam ao cachê por vaga com o valor da divisão. Não comita."""
    pacote = _travar(pacote_id)
    recompor(p.id for p in pacote.pessoas)
    vagas = _vagas_de(p.id for p in pacote.pessoas)
    nome = pacote.nome
    for pessoa in list(pacote.pessoas):
        _desligar(pessoa, vagas.get(pessoa.id, []), autor_nome)
    db.session.flush()
    db.session.expire(pacote, ["pessoas"])
    db.session.delete(pacote)
    db.session.flush()
    return nome


def tirar_pessoa(pacote_id: int, pessoa_id: int, *, autor_nome: str) -> str:
    """Tira uma pessoa do pacote; a escala e o cachê da divisão ficam. Não comita."""
    pessoa = _travar_pessoa(pacote_id, pessoa_id)
    recompor([pessoa.id])
    nome = _nome(pessoa.talent)
    _desligar(pessoa, _vagas_de([pessoa.id]).get(pessoa.id, []), autor_nome)
    db.session.flush()
    db.session.expire(pessoa.pacote, ["pessoas"])
    return nome


# ── Pessoa e vagas ─────────────────────────────────────────────────────────────────────────────


def _nome(talento: Talent | None) -> str:
    return (talento.artistic_name or talento.full_name) if talento is not None else "—"


def _por_vir(evento: CalendarEvent) -> bool:
    fim = evento.end_at or evento.start_at
    return fim is None or fim >= now_sp()


def _conferir_vaga(vaga: EventRole, pessoa: ValorFechadoPessoa) -> None:
    """Recusa a vaga que não pode entrar no pacote desta pessoa."""
    from app.calendar.casting_ops import e_vaga_de_presenca

    onde = f"{vaga.character_name} em {vaga.event.title}"
    if not _viva(vaga):
        raise _campo("vagas", f"{onde}: o evento foi cancelado.")
    if e_vaga_de_presenca(vaga):
        raise _campo("vagas", f"{onde}: esta vaga não tem cachê.")
    if vaga.talent_id is not None and vaga.talent_id != pessoa.talent_id:
        raise ValorFechadoErro(f"{onde} já é de {_nome(vaga.talent)}.", 409, "vaga_ocupada")
    if vaga.valor_fechado_pessoa_id is not None:
        raise ValorFechadoErro(
            f'{onde} já está no valor fechado "{nome_do_pacote(vaga)}".', 409, "vaga_ocupada"
        )
    if _no_banco([vaga]):
        raise ValorFechadoErro(
            f"{onde}: o cachê já foi para o banco e não entra no valor fechado.", 409, NO_BANCO
        )


def _entrar(
    vaga: EventRole, pessoa: ValorFechadoPessoa, avisar: Avisar, *, autor_id: int, autor_nome: str
) -> None:
    from app.financeiro import alteracao_cache_ops

    foto = alteracao_cache_ops.tirar_foto(vaga)
    if vaga.talent_id is None:
        # O mesmo que o card faz ao pôr alguém na vaga (`assign_role`), sem o convite, que só sai
        # depois do commit e só para evento que ainda não aconteceu.
        vaga.talent_id = pessoa.talent_id
        vaga.assigned_at = datetime.now(tz=TZ_SP)
        vaga.payment_status = NAO_PAGO
        vaga.figurino_done_at = None
        vaga.invite_status = None
        vaga.escalado_pelo_comercial = None
        vaga.valor_fechado_origem = ORIGEM_ESCALADA
        avisar.convites.append((vaga.event, pessoa.talent_id, vaga.character_name))
    vaga.cache_value = None
    vaga.valor_fechado_pessoa_id = pessoa.id
    alteracao_cache_ops.registrar(
        vaga.event, vaga, foto, autor_id=autor_id, autor_nome=autor_nome, agora=now_sp()
    )


def _sair(vaga: EventRole, avisar: Avisar, *, autor_id: int, autor_nome: str) -> None:
    """Desmarca a casa: desfaz o que o pacote fez ali (``valor_fechado_origem``)."""
    from app.financeiro import alteracao_cache_ops

    foto = alteracao_cache_ops.tirar_foto(vaga)
    evento, origem = vaga.event, vaga.valor_fechado_origem
    desfaz_a_escala = origem in (ORIGEM_CRIADA, ORIGEM_ESCALADA)
    if desfaz_a_escala and vaga.invite_status in ("pending", "accepted") and _por_vir(evento):
        avisar.remocoes.append((vaga.talent, evento, vaga.character_name))
    soltar(vaga)
    vaga.cache_value = None
    if desfaz_a_escala:
        vaga.talent_id = None
        vaga.assigned_at = None
        vaga.invite_status = None
        vaga.figurino_done_at = None
    excluida = origem == ORIGEM_CRIADA
    alteracao_cache_ops.registrar(
        evento,
        None if excluida else vaga,
        foto,
        autor_id=autor_id,
        autor_nome=autor_nome,
        agora=now_sp(),
    )
    if excluida:
        if vaga in evento.roles:
            evento.roles.remove(vaga)
        db.session.delete(vaga)


def _trocar_vagas(
    pessoa: ValorFechadoPessoa,
    bruto: Any,
    atuais: list[EventRole],
    avisar: Avisar,
    *,
    autor_id: int,
    autor_nome: str,
) -> bool:
    """Deixa a pessoa exatamente nas vagas pedidas. Casa cancelada não entra na conta.

    Returns:
        Se o conjunto de vagas mudou.
    """
    pedidas, novas = _ler_vagas(bruto)
    vivas = [v for v in atuais if _viva(v)]
    canceladas = {v.id for v in atuais} - {v.id for v in vivas}
    pedidas = [i for i in pedidas if i not in canceladas]
    if not pedidas and not novas:
        raise _campo("vagas", "Marque pelo menos uma vaga.")
    ja = {v.id for v in vivas}
    entram = [i for i in pedidas if i not in ja]
    saem = [v for v in vivas if v.id not in set(pedidas)]
    if not entram and not saem and not novas:
        return False
    if _no_banco(vivas):
        raise ValorFechadoErro(MSG_NO_BANCO, 409, NO_BANCO)

    prefixo = f"Valor fechado {pessoa.pacote.nome}: {_nome(pessoa.talent)}"
    vagas = (
        EventRole.query.filter(EventRole.id.in_(entram))
        .order_by(EventRole.id.asc())
        .populate_existing()
        .with_for_update(of=EventRole)
        .all()
        if entram
        else []
    )
    if len(vagas) != len(entram):
        raise _campo("vagas", "Uma das vagas não existe mais. Recarregue a tela.")
    for vaga in vagas:
        _conferir_vaga(vaga, pessoa)
    ids_dos_eventos = {e for e, _f in novas}
    eventos = {
        e.id: e
        for e in CalendarEvent.query.filter(CalendarEvent.id.in_(ids_dos_eventos or {0})).all()
    }
    for event_id, _funcao in novas:
        evento = eventos.get(event_id)
        if evento is None or evento.cancelled_at is not None:
            raise _campo("vagas", "Um dos eventos não existe mais ou foi cancelado.")

    for vaga in saem:
        _log(vaga.event_id, autor_nome, f"{prefixo} saiu de {vaga.character_name}")
        _sair(vaga, avisar, autor_id=autor_id, autor_nome=autor_nome)
    for vaga in vagas:
        _entrar(vaga, pessoa, avisar, autor_id=autor_id, autor_nome=autor_nome)
        _log(vaga.event_id, autor_nome, f"{prefixo} entrou como {vaga.character_name}")
    for event_id, funcao in novas:
        vaga = EventRole(
            event_id=event_id,
            character_name=funcao,
            role_type="extra",
            talent_id=pessoa.talent_id,
            assigned_at=datetime.now(tz=TZ_SP),
            payment_status=NAO_PAGO,
            valor_fechado_pessoa_id=pessoa.id,
            valor_fechado_origem=ORIGEM_CRIADA,
        )
        db.session.add(vaga)
        avisar.convites.append((eventos[event_id], pessoa.talent_id, funcao))
        _log(event_id, autor_nome, f"{prefixo} entrou como {funcao} (vaga de apoio criada)")
    db.session.flush()
    return True


def incluir_pessoa(
    pacote_id: int, dados: dict, *, autor_id: int, autor_nome: str
) -> tuple[ValorFechadoPessoa, Avisar]:
    """Põe uma pessoa no pacote com o valor fechado e as vagas dela. Não comita."""
    pacote = _travar(pacote_id)
    try:
        talento = db.session.get(Talent, int(dados.get("talent_id")))
    except (TypeError, ValueError):
        talento = None
    if talento is None:
        raise _campo("talent_id", "Selecione a pessoa.")
    # A busca só traz ficha ativa. Rejeitar um cadastro pendente apaga a ficha, e o pagamento a prende.
    if talento.status != "active":
        raise _campo("talent_id", "Aprove o cadastro desta pessoa antes de inserir o valor.")
    valor = _ler_valor(dados.get("valor"))
    observacao = _ler_observacao(dados.get("observacao"))
    if ValorFechadoPessoa.query.filter_by(valor_fechado_id=pacote.id, talent_id=talento.id).first():
        raise ValorFechadoErro(f"{_nome(talento)} já está neste pacote.", 409, "ja_no_pacote")
    agora = now_sp()
    pessoa = ValorFechadoPessoa(
        pacote=pacote,
        talent_id=talento.id,
        talent=talento,
        valor=valor,
        observacao=observacao,
        autor_id=autor_id,
        criado_em=agora,
        atualizado_em=agora,
    )
    db.session.add(pessoa)
    db.session.flush()
    avisar = Avisar()
    _trocar_vagas(pessoa, dados.get("vagas"), [], avisar, autor_id=autor_id, autor_nome=autor_nome)
    vivas = _vagas_de([pessoa.id])[pessoa.id]
    _gravar_divisao(pessoa, vivas, autor_id=autor_id, autor_nome=autor_nome)
    pessoa.casas = len(vivas)
    db.session.flush()
    return pessoa, avisar


def _aplicar_divisao_manual(
    pessoa: ValorFechadoPessoa,
    vivas: list[EventRole],
    divisao: Any,
    *,
    autor_id: int,
    autor_nome: str,
) -> None:
    lidas = {
        str(k): _ler_dinheiro(v) for k, v in (divisao.items() if isinstance(divisao, dict) else [])
    }
    if set(lidas) != {str(v.id) for v in vivas} or any(
        p is None or p < _ZERO for p in lidas.values()
    ):
        raise _campo("divisao", "Informe a parte de cada casa.")
    total = sum(lidas.values(), _ZERO)
    if total != _dinheiro(pessoa.valor):
        raise _campo(
            "divisao",
            f"A soma das partes é {_brl(total)} e o valor fechado é {_brl(pessoa.valor)}.",
        )
    pessoa.divisao_manual = True
    for vaga in vivas:
        _gravar_parte(vaga, lidas[str(vaga.id)], autor_id=autor_id, autor_nome=autor_nome)


def _mudar_depois_do_banco(
    vivas: list[EventRole], delta: Decimal, *, autor_id: int, autor_nome: str
) -> None:
    """A mudança cai na última casa; a redução que não cabe nela desce para as anteriores."""
    for vaga in reversed(vivas):
        atual = _dinheiro(vaga.cache_value)
        novo = max(_ZERO, atual + delta)
        if novo != atual:
            _gravar_parte(vaga, novo, autor_id=autor_id, autor_nome=autor_nome)
        delta -= novo - atual
        if delta == _ZERO:
            return


def alterar_pessoa(
    pacote_id: int, pessoa_id: int, dados: dict, *, autor_id: int, autor_nome: str
) -> tuple[ValorFechadoPessoa, Avisar]:
    """Muda valor, observação, vagas ou divisão. Só o que veio no corpo muda. Não comita."""
    pessoa = _travar_pessoa(pacote_id, pessoa_id)
    recompor([pessoa.id])
    avisar = Avisar()
    valor = _ler_valor(dados["valor"]) if "valor" in dados else _dinheiro(pessoa.valor)
    if "observacao" in dados:
        pessoa.observacao = _ler_observacao(dados["observacao"])
    antes = _dinheiro(pessoa.valor)

    atuais = _vagas_de([pessoa.id]).get(pessoa.id, [])
    refazer = "vagas" in dados and _trocar_vagas(
        pessoa, dados["vagas"], atuais, avisar, autor_id=autor_id, autor_nome=autor_nome
    )
    vivas = [v for v in _vagas_de([pessoa.id]).get(pessoa.id, []) if _viva(v)]
    no_banco = _no_banco(vivas)

    if valor != antes:
        pessoa.valor = valor
        for event_id in dict.fromkeys(v.event_id for v in vivas):
            _log(
                event_id,
                autor_nome,
                f"Valor fechado {pessoa.pacote.nome} de {_nome(pessoa.talent)} "
                f"alterado de {_brl(antes)} para {_brl(valor)}",
            )
        if no_banco:
            _mudar_depois_do_banco(vivas, valor - antes, autor_id=autor_id, autor_nome=autor_nome)
        refazer = True
    if "divisao" in dados:
        if no_banco:
            raise ValorFechadoErro(MSG_NO_BANCO, 409, NO_BANCO)
        if dados["divisao"] is not None:
            _aplicar_divisao_manual(
                pessoa, vivas, dados["divisao"], autor_id=autor_id, autor_nome=autor_nome
            )
            refazer = False
        else:
            pessoa.divisao_manual = False
            refazer = True
    if refazer and vivas and not no_banco:
        _gravar_divisao(pessoa, vivas, autor_id=autor_id, autor_nome=autor_nome)
    # Quem salvou viu as casas de agora: o aviso de "tinha N casas" recomeça daqui.
    pessoa.casas = len(vivas)
    pessoa.autor_id = autor_id
    pessoa.atualizado_em = now_sp()
    db.session.flush()
    return pessoa, avisar


def mandar_avisos(avisar: Avisar, *, autor_nome: str) -> None:
    """Convites e remoções por e-mail. Chame depois do commit; comita a marca do convite."""
    from app.calendar.casting_ops import convidar_recem_escalados
    from app.email_service import send_async, send_removal_email

    por_evento: dict[int, tuple[CalendarEvent, list[tuple[int, str]]]] = {}
    for evento, talento_id, funcao in avisar.convites:
        por_evento.setdefault(evento.id, (evento, []))[1].append((talento_id, funcao))
    for evento, escalados in por_evento.values():
        convidar_recem_escalados(evento, escalados, actor_name=autor_nome, tz=TZ_SP)
    for talento, evento, funcao in avisar.remocoes:
        send_async(send_removal_email, talento, evento, funcao)


# ── Planilha de Pagamentos ─────────────────────────────────────────────────────────────────────


def no_periodo_da_planilha(start: datetime, end: datetime) -> Any:
    """O filtro de data da Planilha para uma vaga (``_pagamentos_roles_entre``).

    Vaga comum: a data do evento dela. Vaga coberta: a data em que a pessoa recebe — a escolhida no
    pacote ou a do último evento vivo dela —, para as casas de dois meses saírem num item só.
    """
    outra, evento = aliased(EventRole), aliased(CalendarEvent)
    ultimo = (
        select(func.max(evento.start_at))
        .join(outra, outra.event_id == evento.id)
        .where(
            outra.valor_fechado_pessoa_id == EventRole.valor_fechado_pessoa_id,
            evento.cancelled_at.is_(None),
        )
        .correlate(EventRole)
        .scalar_subquery()
    )
    escolhida = (
        select(cast(ValorFechado.data_pagamento, DateTime))
        .join(ValorFechadoPessoa, ValorFechadoPessoa.valor_fechado_id == ValorFechado.id)
        .where(ValorFechadoPessoa.id == EventRole.valor_fechado_pessoa_id)
        .correlate(EventRole)
        .scalar_subquery()
    )
    quando = func.coalesce(escolhida, ultimo)
    return or_(
        and_(
            EventRole.valor_fechado_pessoa_id.is_(None),
            CalendarEvent.start_at >= start,
            CalendarEvent.start_at < end,
        ),
        and_(EventRole.valor_fechado_pessoa_id.isnot(None), quando >= start, quando < end),
    )


def pagamentos_de(pessoa_ids: Iterable[int | None], agora: datetime) -> dict[int, Pagamento]:
    """Quando cada pessoa recebe, na mesma regra de ``no_periodo_da_planilha``."""
    ids = {i for i in pessoa_ids if i}
    if not ids:
        return {}
    linhas = (
        db.session.query(
            ValorFechadoPessoa.id,
            ValorFechado.data_pagamento,
            func.max(CalendarEvent.start_at),
            func.max(func.coalesce(CalendarEvent.end_at, CalendarEvent.start_at)),
        )
        .join(ValorFechado, ValorFechado.id == ValorFechadoPessoa.valor_fechado_id)
        .join(EventRole, EventRole.valor_fechado_pessoa_id == ValorFechadoPessoa.id)
        .join(CalendarEvent, CalendarEvent.id == EventRole.event_id)
        .filter(ValorFechadoPessoa.id.in_(ids), CalendarEvent.cancelled_at.is_(None))
        .group_by(ValorFechadoPessoa.id, ValorFechado.data_pagamento)
        .all()
    )
    pagamentos = {}
    for pessoa_id, escolhida, ultimo, termina in linhas:
        if escolhida is not None:
            pagamentos[pessoa_id] = Pagamento(escolhida, escolhida > agora.date())
        elif ultimo is not None:
            pagamentos[pessoa_id] = Pagamento(ultimo.date(), termina > agora)
    return pagamentos


def _somar_descontos(partes: list[dict]) -> dict | None:
    """Junta o desconto de material (399) das vagas num só, por cobrança."""
    descontos = [p["desconto_material"] for p in partes if p.get("desconto_material")]
    if not descontos:
        return None
    por_cobranca: dict[int, dict] = {}
    for desconto in descontos:
        for c in desconto["cobrancas"]:
            linha = por_cobranca.setdefault(c["id"], {**c, "valor": 0.0})
            linha["valor"] = round(linha["valor"] + c["valor"], 2)
    return {
        "valor": round(sum(d["valor"] for d in descontos), 2),
        "previsto": any(d["previsto"] for d in descontos),
        "cobrancas": list(por_cobranca.values()),
    }


def _descricao(pessoa: ValorFechadoPessoa, casas: int) -> str:
    quantas = f"{casas} evento" if casas == 1 else f"{casas} eventos"
    return f"{quantas} · {pessoa.observacao}" if pessoa.observacao else quantas


def _agrupado(pessoa: ValorFechadoPessoa, partes: list[dict]) -> dict:
    """Um item da Planilha a partir dos itens das vagas da pessoa, já anotados (368, 383, 399).

    ``partes`` chega na ordem da consulta da Planilha: pelo horário do evento.
    """
    primeiro = partes[0]
    situacoes = {p["status"] for p in partes}
    situacao = situacoes.pop() if len(situacoes) == 1 else NAO_PAGO
    item = {
        "type": TIPO_ITEM_PLANILHA,
        "id": pessoa.id,
        "date": primeiro["date"],
        "event_title": pessoa.pacote.nome,
        "event_id": None,
        "copy_label": f"{primeiro['date']:%d/%m/%Y} - {pessoa.pacote.nome}",
        "sublabel": _descricao(pessoa, len(partes)),
        "person_name": primeiro["person_name"],
        "amount": sum((_dinheiro(p["amount"]) for p in partes), _ZERO),
        "pix_key": primeiro["pix_key"],
        "pix_key_type": primeiro["pix_key_type"],
        "status": situacao,
        "is_future": primeiro["is_future"],
        "valor_fechado": {
            "pacote_id": pessoa.valor_fechado_id,
            "valor": float(pessoa.valor),
            "observacao": pessoa.observacao,
            "eventos": [
                {
                    "event_id": p["event_id"],
                    "titulo": p["event_title"],
                    "data": p["evento_data"].isoformat(),
                    "funcao": p["sublabel"],
                }
                for p in partes
            ],
        },
    }
    for chave in ("de_mes_anterior", "mes_origem", "dias_em_atraso"):
        if chave in primeiro:
            item[chave] = primeiro[chave]
    if any("cache_atual" in p for p in partes):
        item["cache_atual"] = float(pessoa.valor)
        item["pago_a_mais"] = round(sum(p.get("pago_a_mais") or 0 for p in partes), 2) or None
    alteradas = [p["alteracao"] for p in partes if p.get("alteracao")]
    if alteradas:
        # O "era" da pessoa é a soma: a parte de uma casa não diz nada a quem paga.
        era = sum(
            (
                _dinheiro(str(p["alteracao"]["era_valor"] or 0))
                if p.get("alteracao")
                else _dinheiro(str(p.get("cache_cheio", p["amount"]) or 0))
                for p in partes
            ),
            _ZERO,
        )
        item["alteracao"] = {
            **alteradas[-1],
            "era_valor": float(era),
            "quantidade": max(a["quantidade"] for a in alteradas),
        }
    desconto = _somar_descontos(partes)
    if desconto is not None:
        item["desconto_material"] = desconto
        item["cache_cheio"] = sum(
            (_dinheiro(p.get("cache_cheio", p["amount"])) for p in partes), _ZERO
        )
        item["role_descontos"] = [
            {"id": p["id"], "desconto_esperado": p["desconto_material"]["valor"]}
            for p in partes
            if p.get("desconto_material") and p["desconto_material"]["previsto"]
        ]
    return item


def agrupar_itens(items: list[dict]) -> list[dict]:
    """Troca os itens de cachê das vagas cobertas por um item por pessoa.

    Roda depois dos anotadores e antes dos totais: o item soma os ``amount`` já prontos, então os
    totais da Planilha não mudam.
    """
    grupos: dict[int, list[dict]] = {}
    for item in items:
        if item.get("fechado_id"):
            grupos.setdefault(item["fechado_id"], []).append(item)
    if not grupos:
        return items
    pessoas = {
        p.id: p
        for p in ValorFechadoPessoa.query.options(joinedload(ValorFechadoPessoa.pacote))
        .filter(ValorFechadoPessoa.id.in_(grupos))
        .all()
    }
    saida: list[dict] = []
    for item in items:
        pessoa = pessoas.get(item.get("fechado_id"))
        if pessoa is None:
            saida.append(item)
        elif grupos[pessoa.id][0] is item:
            saida.append(_agrupado(pessoa, grupos[pessoa.id]))
    return saida


@dataclass(frozen=True)
class LinhaDoCsv:
    """Um valor fechado no CSV da Planilha: quem, o que cobre e as vagas somadas."""

    data: date
    pacote: str
    descricao: str
    role_ids: tuple[int, ...]


def linhas_do_csv(roles: list[EventRole], agora: datetime) -> dict[int, LinhaDoCsv]:
    """O que o CSV escreve no lugar das vagas cobertas, por pessoa do pacote."""
    grupos: dict[int, list[EventRole]] = defaultdict(list)
    for role in roles:
        if role.valor_fechado_pessoa_id is not None:
            grupos[role.valor_fechado_pessoa_id].append(role)
    pagamentos = pagamentos_de(grupos, agora)
    return {
        pessoa_id: LinhaDoCsv(
            data=pagamentos[pessoa_id].data,
            pacote=vagas[0].valor_fechado_pessoa.pacote.nome,
            descricao=_descricao(vagas[0].valor_fechado_pessoa, len(vagas)),
            role_ids=tuple(v.id for v in vagas),
        )
        for pessoa_id, vagas in grupos.items()
        if pessoa_id in pagamentos
    }


def marcar(
    pessoa_id: int | None,
    status: str,
    *,
    valor_esperado: Any,
    esperados: dict[int, Any],
    autor_id: int | None,
    autor_nome: str,
) -> tuple[ValorFechadoPessoa, str, Decimal]:
    """Muda a situação de todas as vagas da pessoa, ou de nenhuma. Não comita.

    Args:
        pessoa_id: O id do item da Planilha.
        status: A situação nova.
        valor_esperado: O valor (sem desconto) que a Planilha mostrou; ``None`` não confere.
        esperados: O desconto de material que a Planilha mostrou, por vaga (399).
        autor_id: Quem marcou.
        autor_nome: Nome de quem marcou.

    Returns:
        A pessoa, a situação de antes e o desconto de material gravado ou desfeito.
    """
    from app.financeiro import cobranca_material_ops as cobranca_ops

    pessoa = db.session.get(ValorFechadoPessoa, pessoa_id) if pessoa_id else None
    if pessoa is None:
        raise ValorFechadoErro("Item não encontrado", 400)
    recompor([pessoa.id])
    vivas = [v for v in _vagas_de([pessoa.id]).get(pessoa.id, []) if _viva(v)]
    if not vivas:
        raise ValorFechadoErro("Este valor fechado está sem evento.", 409, "sem_evento")
    total = sum(
        (
            _dinheiro(v.cache_lancado if v.cache_lancado is not None else v.cache_value)
            for v in vivas
        ),
        _ZERO,
    )
    if valor_esperado is not None and _ler_dinheiro(valor_esperado) != total:
        raise ValorFechadoErro(
            f"O valor mudou para {_brl(total)}. Recarregue a Planilha de Pagamentos.",
            409,
            "valor_mudou",
        )
    anterior = _situacao(vivas)
    # Savepoint: a recusa de uma vaga desfaz as que já tinham sido marcadas, também no lote.
    with db.session.begin_nested():
        marcacoes = cobranca_ops.marcar_caches(
            [v.id for v in vivas],
            status,
            esperados=esperados,
            autor_id=autor_id,
            autor_nome=autor_nome,
            do_pacote=True,
        )
        recusa = next((m.recusa for m in marcacoes.values() if m.recusa), None)
        if recusa:
            raise ValorFechadoErro(cobranca_ops.mensagem_da_recusa(recusa), 409, recusa)
    desconto = sum((_dinheiro(m.desconto) for m in marcacoes.values()), _ZERO)
    return pessoa, anterior, desconto


# ── Leitura do pacote ──────────────────────────────────────────────────────────────────────────


def _situacao(vagas: list[EventRole]) -> str:
    situacoes = {v.payment_status or NAO_PAGO for v in vagas}
    if not situacoes or NAO_PAGO in situacoes:
        return NAO_PAGO
    return PAGO if situacoes == {PAGO} else NO_BANCO


def listar() -> list[dict]:
    """Os pacotes, do mais novo ao mais antigo, com total e situação."""
    pacotes = (
        ValorFechado.query.options(joinedload(ValorFechado.pessoas))
        .order_by(ValorFechado.inicio.desc(), ValorFechado.id.desc())
        .all()
    )
    vagas = _vagas_de(p.id for pac in pacotes for p in pac.pessoas)
    saida = []
    for pacote in pacotes:
        situacoes = {_situacao(vagas.get(p.id, [])) for p in pacote.pessoas}
        if not situacoes or NAO_PAGO in situacoes:
            situacao = NAO_PAGO
        else:
            situacao = PAGO if situacoes == {PAGO} else NO_BANCO
        saida.append(
            {
                **_cabecalho(pacote),
                "pessoas": len(pacote.pessoas),
                "total": float(sum((_dinheiro(p.valor) for p in pacote.pessoas), _ZERO)),
                "situacao": situacao,
            }
        )
    return saida


def _cabecalho(pacote: ValorFechado) -> dict:
    return {
        "id": pacote.id,
        "nome": pacote.nome,
        "inicio": pacote.inicio.isoformat(),
        "fim": pacote.fim.isoformat(),
        "data_pagamento": pacote.data_pagamento.isoformat() if pacote.data_pagamento else None,
    }


def _iso(quando: datetime | None) -> str | None:
    return quando.isoformat() if quando else None


def _eventos_do_periodo(pacote: ValorFechado, cobertos: set[int]) -> list[CalendarEvent]:
    """Os eventos vivos do período e os que já têm vaga no pacote, em ordem de data."""
    inicio = datetime.combine(pacote.inicio, datetime.min.time())
    fim = datetime.combine(pacote.fim + timedelta(days=1), datetime.min.time())
    return (
        CalendarEvent.query.options(joinedload(CalendarEvent.roles).joinedload(EventRole.talent))
        .filter(
            CalendarEvent.cancelled_at.is_(None),
            or_(
                and_(CalendarEvent.start_at >= inicio, CalendarEvent.start_at < fim),
                CalendarEvent.id.in_(cobertos or {0}),
            ),
        )
        .order_by(CalendarEvent.start_at.asc(), CalendarEvent.id.asc())
        .all()
    )


def _avisos(pacote: ValorFechado, vagas: dict[int, list[EventRole]], sem_pessoa: int) -> list[str]:
    avisos = []
    for pessoa in pacote.pessoas:
        vivas = [v for v in vagas.get(pessoa.id, []) if _viva(v)]
        nome, valor = _nome(pessoa.talent), _brl(pessoa.valor)
        if not vivas:
            avisos.append(f"{nome} ficou sem evento. O valor de {valor} não vai para a Planilha.")
        elif len(vivas) < pessoa.casas:
            avisos.append(
                f"{nome} tinha {pessoa.casas} vagas e agora tem {len(vivas)}. "
                f"O valor continua {valor}."
            )
    if sem_pessoa:
        avisos.append(
            "1 vaga dos eventos deste período está sem pessoa."
            if sem_pessoa == 1
            else f"{sem_pessoa} vagas dos eventos deste período estão sem pessoa."
        )
    return avisos


def detalhar(pacote_id: int, *, superadmin: bool) -> dict:
    """O pacote inteiro para a tela. Limite, tabela e venda só para o Superadmin."""
    from app.calendar.casting_ops import e_vaga_de_presenca

    pacote = (
        ValorFechado.query.options(
            joinedload(ValorFechado.pessoas).joinedload(ValorFechadoPessoa.talent)
        )
        .filter_by(id=pacote_id)
        .first()
    )
    if pacote is None:
        raise ValorFechadoErro("Valor fechado não encontrado.", 404)
    vagas = _vagas_de(p.id for p in pacote.pessoas)
    pagamentos = pagamentos_de((p.id for p in pacote.pessoas), now_sp())
    cobertas = [v for lista in vagas.values() for v in lista if _viva(v)]
    ids_cobertos = {v.event_id for v in cobertas}
    eventos = _eventos_do_periodo(pacote, ids_cobertos)
    do_pacote = {p.id for p in pacote.pessoas}
    sem_pessoa = 0
    linhas_de_evento = []
    for evento in eventos:
        linhas = []
        for vaga in sorted(evento.roles, key=lambda v: (v.role_type == "extra", v.id)):
            if e_vaga_de_presenca(vaga):
                continue
            if vaga.talent_id is None and vaga.dismissed_at is None:
                sem_pessoa += 1
            pessoa_id = vaga.valor_fechado_pessoa_id
            linhas.append(
                {
                    "role_id": vaga.id,
                    "funcao": vaga.character_name,
                    "apoio": vaga.role_type == "extra",
                    "talent_id": vaga.talent_id,
                    "talento": _nome(vaga.talent) if vaga.talent_id else None,
                    "cache": float(vaga.cache_value) if vaga.cache_value is not None else None,
                    "pessoa_id": pessoa_id if pessoa_id in do_pacote else None,
                    "outro_pacote": nome_do_pacote(vaga)
                    if pessoa_id and pessoa_id not in do_pacote
                    else None,
                    "situacao": vaga.payment_status or NAO_PAGO,
                }
            )
        linhas_de_evento.append(
            {
                "id": evento.id,
                "titulo": evento.title,
                "inicio": _iso(evento.start_at),
                "local": evento.location,
                "vagas": linhas,
            }
        )

    pessoas = []
    for pessoa in sorted(pacote.pessoas, key=lambda p: _nome(p.talent).lower()):
        dela = vagas.get(pessoa.id, [])
        vivas = [v for v in dela if _viva(v)]
        pagamento = pagamentos.get(pessoa.id)
        saiu_a_mais = _pago_a_mais(vivas)
        pessoas.append(
            {
                "id": pessoa.id,
                "talent_id": pessoa.talent_id,
                "nome": _nome(pessoa.talent),
                "foto": pessoa.talent.photo_face_path if pessoa.talent else None,
                "sem_pix": not (pessoa.talent and (pessoa.talent.pix_key or "").strip()),
                "valor": float(pessoa.valor),
                "observacao": pessoa.observacao,
                "situacao": _situacao(vivas or dela),
                "data_pagamento": pagamento.data.isoformat() if pagamento else None,
                "divisao_manual": bool(pessoa.divisao_manual),
                "soma": float(_soma(vivas)),
                "pago_a_mais": float(saiu_a_mais) if saiu_a_mais > _ZERO else None,
                "vagas": [
                    {
                        "role_id": v.id,
                        "event_id": v.event_id,
                        "titulo": v.event.title,
                        "inicio": _iso(v.event.start_at),
                        "funcao": v.character_name,
                        "parte": float(_dinheiro(v.cache_value)) if _viva(v) else 0.0,
                        "limite": float(v.cache_cap) if superadmin and v.cache_cap else None,
                        "cancelado": not _viva(v),
                        "criada": v.valor_fechado_origem == ORIGEM_CRIADA,
                    }
                    for v in dela
                ],
            }
        )

    resumo: dict[str, Any] = {
        "total": float(sum((_dinheiro(p.valor) for p in pacote.pessoas), _ZERO)),
        "eventos": len(ids_cobertos),
    }
    if superadmin:
        dos_cobertos = [e for e in eventos if e.id in ids_cobertos]
        resumo["tabela"] = float(sum((_dinheiro(v.cache_cap) for v in cobertas), _ZERO))
        resumo["venda"] = float(sum((_dinheiro(e.sale_value) for e in dos_cobertos), _ZERO))
        resumo["elenco"] = float(
            sum(
                (
                    _soma(v for v in e.roles if v.talent_id and not e_vaga_de_presenca(v))
                    for e in dos_cobertos
                ),
                _ZERO,
            )
        )
    return {
        **_cabecalho(pacote),
        "resumo": resumo,
        "pessoas": pessoas,
        "eventos": linhas_de_evento,
        "avisos": _avisos(pacote, vagas, sem_pessoa),
    }


def _pago_a_mais(vagas: list[EventRole]) -> Decimal:
    from app.financeiro.diferenca_cache_ops import ja_saiu

    total = _ZERO
    for vaga in vagas:
        saiu = ja_saiu(vaga.cache_lancado, vaga.id)
        if saiu is not None:
            total += max(_ZERO, saiu - _dinheiro(vaga.cache_value))
    return total


# ── O que a pessoa vê ──────────────────────────────────────────────────────────────────────────


def do_portal(pessoa_ids: Iterable[int | None], descontos: dict | None = None) -> dict[int, dict]:
    """O valor fechado como a pessoa o vê no Portal: um número só, sem a divisão.

    ``recebido`` e ``a_receber`` são do valor inteiro, na regra de ``_role_summary``: o desconto de
    material gravado sai do que ela recebeu (ou vai receber); o previsto só é anunciado.
    """
    from app.financeiro.diferenca_cache_ops import recebido_da_vaga

    ids = {i for i in pessoa_ids if i}
    if not ids:
        return {}
    pessoas = (
        ValorFechadoPessoa.query.options(joinedload(ValorFechadoPessoa.pacote))
        .filter(ValorFechadoPessoa.id.in_(ids))
        .all()
    )
    vagas = _vagas_de(ids)
    saida = {}
    for pessoa in pessoas:
        vivas = [v for v in vagas.get(pessoa.id, []) if _viva(v)]
        recebido = a_receber = descontado = previsto = _ZERO
        for vaga in vivas:
            dela, falta = recebido_da_vaga(vaga)
            desconto = (descontos or {}).get(vaga.id)
            if desconto is not None and desconto.previsto:
                previsto += desconto.valor
            elif desconto is not None:
                descontado += desconto.valor
                if vaga.payment_status == PAGO:
                    dela = max(_ZERO, dela - desconto.valor)
                else:
                    falta = max(_ZERO, falta - desconto.valor)
            recebido += dela
            a_receber += falta
        saida[pessoa.id] = {
            "id": pessoa.id,
            "nome": pessoa.pacote.nome,
            "valor": float(pessoa.valor),
            "observacao": pessoa.observacao,
            "eventos": len({v.event_id for v in vivas}),
            "situacao": _situacao(vivas),
            "recebido": float(recebido),
            "a_receber": float(a_receber),
            "descontado": float(descontado),
            "desconto_previsto": float(previsto),
        }
    return saida


def frase_do_convite(vaga: EventRole) -> str | None:
    """A linha do valor no e-mail de convite de uma vaga coberta: o valor fechado, nunca a parte."""
    dados = do_portal([vaga.valor_fechado_pessoa_id]).get(vaga.valor_fechado_pessoa_id)
    if dados is None:
        return None
    quantos = dados["eventos"]
    por = "por 1 evento" if quantos == 1 else f"por {quantos} eventos"
    return f"{dados['nome']}: {_brl(dados['valor'])} {por}"
