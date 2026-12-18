"""Teto do cachê de uma vaga: efetivo, autorizado pelo Superadmin e recalculado (feature 339).

Fonte única das três perguntas que antes moravam espalhadas em `casting_ops.assign_role` e em
`agenda_read._serialize_role` (o mesmo `max` escrito duas vezes):

- **Qual é o limite desta vaga agora?** (`teto_efetivo`) — o maior entre o teto do orçamento com a
  parcela do carrinho (239), o teto que o Superadmin autorizou para a VAGA (339) e o cachê já salvo da
  pessoa atual (238: quem só reabre o card não vê o cachê de hoje rebaixado).
- **O Superadmin acabou de autorizar algo?** (`gravar_teto_autorizado`) — o valor acima do limite vira
  teto da vaga, com autor e data, e não depende mais do cachê da pessoa: tirar e pôr outro artista
  não o apaga (o caso do evento 1423).
- **O evento virou (ou deixou de ser) SHOW: qual o teto novo?** (`recalcular_tetos_pelo_tipo`) — a
  mesma conta da criação, com o "show" ligado ou desligado.

Módulo puro: nada de `flask.request` nem `current_user`; autor e relógio entram por parâmetro.
"""

from __future__ import annotations

import copy
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Any

from app.money import format_brl
from app.orcamento import turnos as _turnos

#: Tipos de performer cujo preço muda com o "show" na tabela. O "cantor" avulso é sempre show
#: (`_compute_performer_caches` força `show=True`), então não entra.
TIPOS_COM_SHOW = ("ator", "especial")

#: Hora de início (São Paulo) a partir da qual o evento é noturno, e quanto o limite da vaga ganha por isso.
#: A venda tem a sua cópia em `quote_ops` (`_is_noturno`, `_ADICIONAL_NOTURNO`) — dívida registrada no docs/05.
HORA_DO_NOTURNO = 19
ADICIONAL_NOTURNO_DO_TETO = 50

#: Chave do `form_snapshot` gravada quando a Comercial marca "Cliente não informou o horário" (375).
MARCA_SEM_HORARIO = "horario_nao_informado"


def sem_horario_informado(snapshot: dict | None) -> bool:
    """O orçamento foi feito com a caixa "Cliente não informou o horário" (feature 375)?"""
    return bool(snapshot) and snapshot.get(MARCA_SEM_HORARIO) is True


def noturno_do_teto(snapshot: dict, inicio_evento: datetime | None = None) -> int:
    """Quanto de adicional noturno entra no limite de cachê de cada vaga (feature 375).

    - Orçamento **com** a caixa "Cliente não informou o horário": a cliente pagou o noturno sem dizer o
      horário; o artista só o recebe se o evento de fato começar às 19h ou depois. Sem início conhecido
      (prefill do "Novo evento", evento sem `start_at`) o limite sai sem o adicional.
    - Orçamento **sem** a caixa: a regra de sempre, pelo horário gravado no orçamento.
    - Horários separados (feature 391): algum turno noturno dá o adicional a todas as vagas, porque a cliente
      pagou o de todos; o Casting decide se repassa.

    Args:
        snapshot: O `form_snapshot` do orçamento.
        inicio_evento: `CalendarEvent.start_at` (hora de parede de São Paulo), quando há evento.

    Returns:
        `ADICIONAL_NOTURNO_DO_TETO` ou `0`.
    """
    if sem_horario_informado(snapshot):
        if inicio_evento is not None and inicio_evento.hour >= HORA_DO_NOTURNO:
            return ADICIONAL_NOTURNO_DO_TETO
        return 0
    turnos = _turnos.ler_do_snapshot(snapshot)
    if turnos is not None and turnos.tem_noturno:
        return ADICIONAL_NOTURNO_DO_TETO
    horario = (snapshot.get("event_time") or "").strip()
    try:
        if horario and int(horario.split(":")[0]) >= HORA_DO_NOTURNO:
            return ADICIONAL_NOTURNO_DO_TETO
    except (ValueError, IndexError):
        pass
    return 0


@dataclass(frozen=True)
class MudancaDeTeto:
    """Um teto que o recálculo mudou — vai para o `EventLog` e para o texto do aviso."""

    role_id: int
    personagem: str
    antes: Decimal | None
    depois: Decimal


def _dec(valor: Any) -> Decimal:
    return valor if isinstance(valor, Decimal) else Decimal(str(valor or 0))


def teto_efetivo(role: Any, parcela: Decimal, *, mesma_pessoa: bool = True) -> Decimal | None:
    """O limite que a trava aplica e que a tela anuncia (sem o número, para o Casting).

    Args:
        role: O `EventRole`, **antes** de gravar o cachê novo (o `cache_value` é o da pessoa atual).
        parcela: A parcela do carrinho de transporte (239) — zero quando a vaga não leva carro.
        mesma_pessoa: `False` quando o "Salvar" troca o artista (converge, T045): o cachê salvo de
            quem sai não vira limite de quem entra — senão o Casting pagaria a B, sem Superadmin, o
            valor acima do limite que era de A. O que passa de uma pessoa para a outra é só o teto
            autorizado, que é da vaga.

    Returns:
        `None` quando a vaga não tem teto de orçamento (sem limite nenhum); senão o maior entre
        `cache_cap + parcela`, `teto_autorizado` e — com a mesma pessoa — o `cache_value` atual.
    """
    if role.cache_cap is None:
        return None
    return max(
        _dec(role.cache_cap) + parcela,
        _dec(role.teto_autorizado),
        _dec(role.cache_value) if mesma_pessoa else Decimal("0"),
    )


def teto_da_nota(role: Any, parcela: Decimal) -> Decimal | None:
    """O limite contra o qual o log diz "acima do cap — autorizado pelo admin".

    É o efetivo **sem** o cachê atual: o Casting salvando os R$ 400 já autorizados não é uma
    autorização nova. Calcule antes de `gravar_teto_autorizado`, senão a primeira autorização do
    Superadmin some da nota.
    """
    if role.cache_cap is None:
        return None
    return max(_dec(role.cache_cap) + parcela, _dec(role.teto_autorizado))


def gravar_teto_autorizado(
    role: Any, *, cache: Decimal | None, parcela: Decimal, autor_id: int | None, agora: datetime
) -> str | None:
    """Aplica a regra do teto autorizado depois de um "Salvar" do **Superadmin** no card.

    - Só vale para vaga com teto de orçamento, com pessoa escalada e cachê maior que zero: tirar a
      pessoa ou salvar sem cachê nunca mexe na autorização (FR-003).
    - Cachê acima de `cache_cap + parcela` → vira o teto autorizado da vaga (FR-001).
    - Cachê dentro do limite do orçamento → a autorização deixa de existir: o último valor do
      Superadmin manda (FR-004, corrige erro de digitação sem tela nova).

    Args:
        role: O `EventRole` já com o talento novo atribuído.
        cache: O cachê que acabou de ser salvo (já parseado).
        parcela: Parcela do carrinho da vaga.
        autor_id: `User.id` de quem salvou.
        agora: Hora de parede de São Paulo (`now_sp()`).

    Returns:
        A frase para o `EventLog`, ou `None` quando nada mudou.
    """
    if role.cache_cap is None or not role.talent_id or cache is None or cache <= 0:
        return None
    limite_do_orcamento = _dec(role.cache_cap) + parcela
    if cache > limite_do_orcamento:
        if role.teto_autorizado is not None and _dec(role.teto_autorizado) == cache:
            return None
        role.teto_autorizado = cache
        role.teto_autorizado_por = autor_id
        role.teto_autorizado_em = agora
        return f"Limite da vaga {role.character_name} autorizado em R$ {format_brl(cache)}"
    if role.teto_autorizado is None:
        return None
    role.teto_autorizado = None
    role.teto_autorizado_por = None
    role.teto_autorizado_em = None
    return f"Autorização acima do limite da vaga {role.character_name} retirada"


def _snapshot_com_show(entry: Any, show: bool) -> dict:
    """Cópia do snapshot do orçamento com o "show" ligado/desligado em quem tem preço de show."""
    from app.calendar.orcamento_evento_ops import snapshot_do_orcamento

    snap = copy.deepcopy(snapshot_do_orcamento(entry))
    for performer in snap.get("performers") or []:
        if isinstance(performer, dict) and performer.get("type") in TIPOS_COM_SHOW:
            performer["show"] = show
    return snap


def _aplicar(role: Any, item: dict, chave: str, mudancas: list[MudancaDeTeto]) -> None:
    from app.calendar.orcamento_evento_ops import _cap_e_nota

    cap, nota = _cap_e_nota(item, chave)
    if cap is None:
        return
    novo = _dec(cap)
    antes = role.cache_cap
    role.cache_cap_note = nota
    if antes is not None and _dec(antes) == novo:
        return
    role.cache_cap = novo
    mudancas.append(MudancaDeTeto(role.id, role.character_name, antes, novo))


def recalcular_tetos_pelo_tipo(event: Any, *, show: bool) -> tuple[list[MudancaDeTeto], list[str]]:
    """Refaz o teto das vagas pelo orçamento ligado, com o "show" ligado ou desligado (FR-007/008).

    É a conta da criação (`_compute_performer_caches`) na duração real do evento, só que com o show
    trocado em cada personagem de tabela; o coordenador acompanha sozinho (o `has_show` sai dos
    performers) e o Técnico de Som recebe o teto da tabela de som quando entra show. Casamento
    vaga × item por nome normalizado, cada item servindo uma vaga (a regra do vínculo 273). O teto
    autorizado pelo Superadmin não é tocado: ele fica por cima no `teto_efetivo`.

    Args:
        event: O `CalendarEvent` (com o tipo novo já gravado).
        show: `True` ao entrar em SHOW, `False` ao sair.

    Returns:
        `(mudancas, nao_recalculadas)`: os tetos que mudaram, e os nomes das vagas de personagem que
        têm teto mas não casaram com o orçamento (ou o evento não tem orçamento) — o aviso diz que
        esses não foram recalculados.
    """
    from app.calendar.orcamento_evento_ops import (
        _chave_cache,
        _duracao_do_evento,
        data_do_evento,
    )
    from app.calendar.routes import _compute_performer_caches
    from app.models import OrcamentoHistory

    personagens = [r for r in event.roles if r.role_type != "extra"]
    entry = (
        OrcamentoHistory.query.get(event.orcamento_history_id)
        if event.orcamento_history_id
        else None
    )
    if entry is None:
        return [], [r.character_name for r in personagens if r.cache_cap is not None]

    duracao = _duracao_do_evento(event)
    chave = _chave_cache(duracao)
    itens = _compute_performer_caches(
        _snapshot_com_show(entry, show),
        horas_extra=duracao if duracao > 4 else None,
        data_evento=data_do_evento(event),
        inicio_evento=event.start_at,
    )
    mudancas: list[MudancaDeTeto] = []
    pares, livres = _casar_vagas(event, itens)
    for role, item in pares:
        _aplicar(role, item, chave, mudancas)
    nao_recalculadas = [r.character_name for r in livres if r.cache_cap is not None]
    return mudancas, nao_recalculadas


def _casar_vagas(event: Any, itens: list[dict]) -> tuple[list[tuple[Any, dict]], list[Any]]:
    """Casa cada vaga do evento com o item do orçamento que lhe dá o teto (a regra do vínculo 273).

    Personagem por nome normalizado, cada item servindo uma vaga; coordenadores na ordem (os mais
    antigos primeiro); Técnico de Som pelo nome. A vaga de presença do som tem outro nome normalizado
    ("tecnico de som (presenca)") e nunca casa: ela não tem valor nem teto (239).

    Returns:
        `(pares, livres)`: os pares `(vaga, item)` na ordem personagens → coordenadores → técnico, e
        as vagas de personagem que não casaram com item nenhum.
    """
    from app.calendar.orcamento_evento_ops import _chave
    from app.calendar.routes import SOUND_TECH_CHARACTER

    pares: list[tuple[Any, dict]] = []
    livres = [r for r in event.roles if r.role_type != "extra"]
    for item in itens:
        if (item.get("role_type") or "character") != "character":
            continue
        alvo = next(
            (r for r in livres if _chave(r.character_name) == _chave(item.get("label"))), None
        )
        if alvo is not None:
            livres.remove(alvo)
            pares.append((alvo, item))

    extras = [i for i in itens if (i.get("role_type") or "character") == "extra"]
    apoio = sorted((r for r in event.roles if r.role_type == "extra"), key=lambda r: r.id or 0)
    coord_itens = [i for i in extras if _chave(i.get("label")).startswith("coordenador")]
    coord_vagas = [r for r in apoio if _chave(r.character_name).startswith("coordenador")]
    pares.extend((role, item) for item, role in zip(coord_itens, coord_vagas, strict=False))

    som = _chave(SOUND_TECH_CHARACTER)
    tecnico_item = next((i for i in extras if _chave(i.get("label")) == som), None)
    tecnico_vaga = next((r for r in apoio if _chave(r.character_name) == som), None)
    if tecnico_item is not None and tecnico_vaga is not None:
        pares.append((tecnico_vaga, tecnico_item))
    return pares, livres


#: O que a nota do limite ganha quando o ajuste pelo horário (375) não bate com a conta canônica — o
#: limite veio de outro caminho (troca de tipo, duração da criação) e só a parcela do noturno mudou.
_SUFIXO_COM_NOTURNO = " · noturno R$ 50 (início às 19h ou depois)"
_SUFIXO_SEM_NOTURNO = " · sem noturno R$ 50 (início antes das 19h)"


def recalcular_tetos_pelo_horario(
    event: Any, inicio_antigo: datetime | None
) -> tuple[list[MudancaDeTeto], bool]:
    """O início do evento cruzou as 19h: o limite das vagas ganha ou perde o adicional noturno (375).

    Só age em evento vivo, com orçamento marcado "Cliente não informou o horário": nesse orçamento a
    cliente pagou o noturno sem dizer o horário, e o artista só o recebe se o evento começar às 19h ou
    depois. Orçamento sem a marca não é tocado (o noturno dele vem do horário do orçamento, como sempre).

    O ajuste é por **diferença**, não um recálculo: o limite gravado depende do caminho (troca de tipo
    com o "show" forçado, duração do dia da criação), mas a parcela do noturno não escala com a duração
    nem muda com o show. A diferença sai da própria conta do teto, calculada à noite e de dia: R$ 50
    para personagem avulso e coordenador; zero para produto com noturno embutido, técnico e maquiador.

    Não toca `cache_value` (o cachê de quem está escalado nunca muda sozinho — regra da 339) nem
    `teto_autorizado` (fica por cima no `teto_efetivo`). Vaga sem limite continua sem limite.

    Args:
        event: O `CalendarEvent`, com o `start_at` novo já atribuído.
        inicio_antigo: O `start_at` de antes da edição.

    Returns:
        `(mudancas, subiu)`: os limites que mudaram e o sentido (`True` = passou a ser noturno).
    """
    from app.calendar.orcamento_evento_ops import (
        _cap_e_nota,
        _chave_cache,
        _duracao_do_evento,
        data_do_evento,
        snapshot_do_orcamento,
    )
    from app.calendar.routes import _compute_performer_caches
    from app.models import OrcamentoHistory

    inicio = event.start_at
    if inicio is None or inicio_antigo is None:
        return [], False
    subiu = inicio.hour >= HORA_DO_NOTURNO
    if subiu == (inicio_antigo.hour >= HORA_DO_NOTURNO):
        return [], subiu
    if event.is_cancelled or not event.orcamento_history_id:
        return [], subiu
    entry = OrcamentoHistory.query.get(event.orcamento_history_id)
    if entry is None:
        return [], subiu
    snap = snapshot_do_orcamento(entry)
    if not sem_horario_informado(snap):
        return [], subiu

    duracao = _duracao_do_evento(event)
    chave = _chave_cache(duracao)

    def _itens(hora: int) -> list[dict]:
        return _compute_performer_caches(
            snap,
            horas_extra=duracao if duracao > 4 else None,
            data_evento=data_do_evento(event),
            inicio_evento=inicio.replace(hour=hora),
        )

    de_noite, de_dia = _itens(HORA_DO_NOTURNO), _itens(0)
    # As duas listas saem da mesma função, na mesma ordem: o par dia × noite é posicional.
    par_de_dia = {id(noite): dia for noite, dia in zip(de_noite, de_dia, strict=True)}
    pares, _livres = _casar_vagas(event, de_noite)

    mudancas: list[MudancaDeTeto] = []
    for role, item_noite in pares:
        if role.cache_cap is None:
            continue
        item_dia = par_de_dia[id(item_noite)]
        cap_noite, nota_noite = _cap_e_nota(item_noite, chave)
        cap_dia, nota_dia = _cap_e_nota(item_dia, chave)
        if cap_noite is None or cap_dia is None:
            continue
        diferenca = _dec(cap_noite) - _dec(cap_dia)
        if diferenca <= 0:
            continue
        antes = _dec(role.cache_cap)
        depois = max(antes + diferenca if subiu else antes - diferenca, Decimal("0"))
        canonico, nota_canonica = (cap_noite, nota_noite) if subiu else (cap_dia, nota_dia)
        if depois == _dec(canonico):
            role.cache_cap_note = nota_canonica
        else:
            role.cache_cap_note = _nota_ajustada(role.cache_cap_note, subiu)
        role.cache_cap = depois
        mudancas.append(MudancaDeTeto(role.id, role.character_name, antes, depois))
    return mudancas, subiu


def _nota_ajustada(nota: str | None, subiu: bool) -> str:
    """A nota de um limite fora da conta canônica: desfaz o sufixo do sentido oposto ou acrescenta o seu."""
    texto = (nota or "").strip()
    oposto, proprio = (
        (_SUFIXO_SEM_NOTURNO, _SUFIXO_COM_NOTURNO) if subiu else (_SUFIXO_COM_NOTURNO, _SUFIXO_SEM_NOTURNO)
    )
    if oposto in texto:
        return texto.replace(oposto, "")
    if proprio in texto:
        return texto
    return f"{texto}{proprio}" if texto else proprio.removeprefix(" · ")


def frase_do_horario(event: Any, mudancas: list[MudancaDeTeto], subiu: bool) -> str:
    """A linha do histórico do evento para o ajuste pelo horário (375)."""
    inicio = event.start_at
    hora = f"{inicio.hour}h{inicio.minute:02d}"
    sentido = "com o adicional noturno" if subiu else "sem o adicional noturno"
    return (
        f"Horário de início passou para {hora}: limites de cachê recalculados {sentido}: "
        f"{frase_das_mudancas(mudancas)}."
    )


def aviso_do_horario(subiu: bool) -> str:
    """O aviso a quem editou o horário (375) — o mesmo texto nas duas portas de edição."""
    if subiu:
        return (
            "O evento passou a começar às 19h ou depois: o limite de cachê das vagas subiu com o "
            "adicional noturno. O cachê de quem já está escalado não foi alterado."
        )
    return (
        "O evento passou a começar antes das 19h: o limite de cachê das vagas desceu sem o adicional "
        "noturno. O cachê de quem já está escalado não foi alterado."
    )


def frase_das_mudancas(mudancas: list[MudancaDeTeto]) -> str:
    """ "Luke R$ 325 → R$ 425; Coordenador R$ 375 → R$ 425" — para o `EventLog` (FR-011)."""

    def _fmt(valor: Decimal | None) -> str:
        return "sem limite" if valor is None else f"R$ {format_brl(valor)}"

    return "; ".join(f"{m.personagem} {_fmt(m.antes)} → {_fmt(m.depois)}" for m in mudancas)
