"""Aviso ao grupo do WhatsApp (feature 392) — núcleo puro, sem `flask.request`.

A Comercial avisava os grupos (Casting, Figurino, Manto Produções) com uma captura da tela do
evento: a captura saía minúscula, carregava etiqueta de pagamento e o painel "Resumo para WhatsApp",
que é o formulário de pré-contrato com nome, CPF, e-mail e telefone da cliente. Logo vinham as
perguntas: "quais os personagens?", "qual Papai Noel vai?", "Kylo ou Darth?".

Este módulo monta as **opções** do aviso (personagens, sugestão de foto do figurino, texto sem dado
da cliente, local e data legíveis) e grava/serializa o aviso. A imagem é desenhada no navegador
(`docs/decisoes/2026-12-18-imagem-do-aviso-no-navegador.md`). Nenhum dado de dinheiro passa por
aqui — nem nas opções, nem no aviso gravado.
"""

from __future__ import annotations

import html
import re
from collections import OrderedDict
from datetime import datetime
from typing import Any

from app.figurino.drive_service import normalize_name
from app.models import (
    CalendarEvent,
    CatalogCharacter,
    CatalogItem,
    EventGroupNotice,
    FigurinoSheet,
    db,
)

# Limites do aviso (spec, Premissas). O frontend espelha os mesmos números.
TITULO_MAX = 80
SOBRE_MAX = 1500
OBSERVACAO_MAX = 300
PERSONAGENS_MAX = 30
AVISOS_NO_DETALHE = 10
TITULO_PADRAO = "Entrou evento"
FICHAS_PARECIDAS_MAX = 8
FOTOS_DO_CATALOGO_MAX = 8
_ORDEM_DA_ORIGEM = {"vaga": 0, "nome": 1, "parecido": 2}

FONTES = ("ficha", "catalogo", "nenhuma")
BLOCOS = ("personagens", "data", "local", "sobre", "observacao", "figurino")
BLOCOS_PADRAO = {
    "personagens": True,
    "data": True,
    "local": True,
    "sobre": True,
    "observacao": True,
    "figurino": False,
}
# Só foto servida pelo próprio app entra: é a que o canvas consegue desenhar (mesma origem) e
# impede gravar no aviso um link externo qualquer que o painel exibiria depois.
_PREFIXOS_DE_FOTO = ("/uploads/", "/catalogo/midia/")

_DIAS = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")


class AvisoGrupoErro(ValueError):
    """Payload do aviso recusado; `fields` vai para o `json_error`."""

    def __init__(self, mensagem: str, fields: dict[str, str]) -> None:
        super().__init__(mensagem)
        self.fields = fields


# ── Textos ────────────────────────────────────────────────────────────────────

# Início do formulário de pré-contrato colado na descrição pelo Kommo/Google Forms.
_MARCADORES_DO_FORMULARIO = re.compile(
    r"informa[cç][oõ]es para pr[eé]-?contrato|manto_contrato|dados do contratante",
    re.IGNORECASE,
)
# Do formulário, só estes campos interessam à equipe.
_CAMPOS_UTEIS = re.compile(
    r"^(tema do evento|nome do aniversariante|idade( do aniversariante)?|"
    r"quantidade de (convidados|crian[cç]as)|tipo de evento)\s*:",
    re.IGNORECASE,
)
_CPF = re.compile(r"\d{3}\.?\d{3}\.?\d{3}-?\d{2}")
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_TELEFONE = re.compile(r"(?:\d[\s().-]*){10,}")
_DINHEIRO = re.compile(r"r\$|\bvalor\b|\bpre[cç]o\b|\bpix\b|\bpagamento\b", re.IGNORECASE)
_DADO_PESSOAL = re.compile(
    r"\bcpf\b|\brg\b|e-?mail|whats|telefone|celular|\bcep\b|contratante",
    re.IGNORECASE,
)


def _html_para_texto(valor: str) -> str:
    """Mesma conversão do `descriptionToText` do frontend (ObservacoesSection)."""
    texto = re.sub(r"<br\s*/?>", "\n", valor or "", flags=re.IGNORECASE)
    texto = re.sub(r"</(p|div|li)>", "\n", texto, flags=re.IGNORECASE)
    texto = re.sub(r"<[^>]+>", "", texto)
    return html.unescape(texto)


def _sem_negrito(linha: str) -> str:
    return re.sub(r"\s+", " ", linha.replace("*", "")).strip(" —-")


def _linha_proibida(linha: str) -> bool:
    return bool(
        _CPF.search(linha)
        or _EMAIL.search(linha)
        or _TELEFONE.search(linha)
        or _DINHEIRO.search(linha)
        or _DADO_PESSOAL.search(linha)
    )


def limpar_descricao(descricao: str | None) -> str:
    """Texto "Sobre o evento": a descrição sem o formulário de pré-contrato nem dado da cliente.

    Antes do marcador do formulário ficam as observações soltas da vendedora; do formulário em
    diante, só os campos úteis à equipe (tema, aniversariante, idade, convidados). Qualquer linha
    com CPF, e-mail, telefone, valor ou rótulo de dado pessoal sai. É só o ponto de partida: a
    pessoa edita na janela.
    """
    linhas = _html_para_texto(descricao or "").split("\n")
    saida: list[str] = []
    no_formulario = False
    for bruta in linhas:
        if _MARCADORES_DO_FORMULARIO.search(bruta):
            no_formulario = True
            continue
        linha = _sem_negrito(bruta)
        if not linha:
            continue
        if no_formulario and not _CAMPOS_UTEIS.match(linha):
            continue
        if _linha_proibida(linha):
            continue
        saida.append(linha)
    texto = "\n".join(saida)
    return texto[:SOBRE_MAX]


_ROTULOS_DO_LOCAL = re.compile(
    r"\*?\s*(rua|endere[cç]o|n[uú]mero|complemento|bairro|cidade|estado|cep)\s*:\s*\*?",
    re.IGNORECASE,
)


def local_legivel(local: str | None) -> str:
    """`Rua X *Número:* 51 *Bairro:* Y *Cidade:* SP *Estado:* SP` → "Rua X, 51 — Y — SP/SP"."""
    bruto = (local or "").strip()
    if not bruto:
        return ""
    if not _ROTULOS_DO_LOCAL.search(bruto):
        return re.sub(r"\s+", " ", bruto.replace("*", "")).strip()
    partes: dict[str, str] = {}
    inicio = _ROTULOS_DO_LOCAL.split(bruto)
    # split com grupo: [antes, rótulo1, valor1, rótulo2, valor2, …]
    antes = _sem_negrito(inicio[0])
    for i in range(1, len(inicio) - 1, 2):
        rotulo = normalize_name(inicio[i])
        valor = _sem_negrito(inicio[i + 1]).strip(" ,")
        if valor:
            partes[rotulo] = valor
    rua = partes.get("rua") or partes.get("endereco") or antes
    if antes and rua != antes:
        rua = f"{antes} {rua}".strip()
    primeira = ", ".join(p for p in (rua, partes.get("numero")) if p)
    cidade = "/".join(p for p in (partes.get("cidade"), partes.get("estado")) if p)
    blocos = [primeira, partes.get("complemento"), partes.get("bairro"), cidade]
    return " — ".join(b for b in blocos if b)


def data_texto(inicio: datetime | None, fim: datetime | None) -> str:
    """ "Segunda, 20/12 · 13:00–14:00" — horário de parede de São Paulo, como está gravado."""
    if inicio is None:
        return ""
    texto = f"{_DIAS[inicio.weekday()]}, {inicio:%d/%m} · {inicio:%H:%M}"
    if fim is not None and fim > inicio:
        texto += f"–{fim:%H:%M}"
    return texto


# ── Fotos sugeridas ───────────────────────────────────────────────────────────


def _foto_local(url: str | None) -> str | None:
    return url if url and url.startswith(_PREFIXOS_DE_FOTO) else None


def _ficha_json(ficha: FigurinoSheet, origem: str) -> dict[str, Any]:
    return {
        "id": ficha.id,
        "nome": ficha.character_name,
        "foto_url": _foto_local(ficha.photo_url),
        "origem": origem,
    }


def _personagens_do_evento(event: CalendarEvent) -> list[dict[str, Any]]:
    """Vagas de personagem agrupadas por (nome, ficha): "2× Papai Noel" com a mesma ficha."""
    grupos: OrderedDict[tuple[str, int | None], dict[str, Any]] = OrderedDict()
    for role in event.roles:
        if role.role_type != "character" or not (role.character_name or "").strip():
            continue
        nome = role.character_name.strip()
        chave = (normalize_name(nome), role.figurino_sheet_id)
        grupo = grupos.setdefault(
            chave, {"nome": nome, "quantidade": 0, "ficha_da_vaga": role.figurino_sheet_id}
        )
        grupo["quantidade"] += 1
    if grupos:
        return list(grupos.values())
    # Evento sem vaga de personagem (importado e nunca editado): personagens do título.
    from app.calendar.routes import parse_characters

    contagem: OrderedDict[str, dict[str, Any]] = OrderedDict()
    for nome in parse_characters(event.title or ""):
        g = contagem.setdefault(
            normalize_name(nome), {"nome": nome, "quantidade": 0, "ficha_da_vaga": None}
        )
        g["quantidade"] += 1
    return list(contagem.values())


def _sugestoes(personagens: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Fichas e fotos de catálogo de cada personagem, numa leitura de cada tabela (sem N+1)."""
    normas = {normalize_name(p["nome"]) for p in personagens}
    # Todas as fichas numa leitura (são centenas): a vaga, o nome igual e o nome parecido saem daqui.
    todas = FigurinoSheet.query.order_by(FigurinoSheet.character_name).all()
    fichas_por_id = {f.id: f for f in todas}
    fichas_por_norma: dict[str, list[FigurinoSheet]] = {}
    for f in todas:
        fichas_por_norma.setdefault(f.character_name_norm or "", []).append(f)

    # Catálogo: tabelas pequenas; a normalização do nome é em Python (não há coluna de norma).
    chars_por_ficha: dict[int, list[CatalogCharacter]] = {}
    chars_por_norma: dict[str, list[CatalogCharacter]] = {}
    for c in CatalogCharacter.query.filter(CatalogCharacter.photo_url.isnot(None)).all():
        if c.figurino_sheet_id:
            chars_por_ficha.setdefault(c.figurino_sheet_id, []).append(c)
        chars_por_norma.setdefault(normalize_name(c.name), []).append(c)
    itens_por_norma: dict[str, CatalogItem] = {}
    for item in CatalogItem.query.filter(CatalogItem.is_active.is_(True)).all():
        n = normalize_name(item.name)
        if n in normas and n not in itens_por_norma:
            itens_por_norma[n] = item

    saida = []
    for p in personagens:
        norma = normalize_name(p["nome"])
        fichas: list[dict[str, Any]] = []
        vistos: set[int] = set()
        da_vaga = fichas_por_id.get(p["ficha_da_vaga"]) if p["ficha_da_vaga"] else None
        if da_vaga is not None:
            fichas.append(_ficha_json(da_vaga, "vaga"))
            vistos.add(da_vaga.id)
        for f in fichas_por_norma.get(norma, []):
            if f.id not in vistos:
                fichas.append(_ficha_json(f, "nome"))
                vistos.add(f.id)
        exatas = [f for f in fichas if f["foto_url"]]
        # Nome parecido: "Mickey" acha "Mickey Tradicional (Novo)" e "Mickey Natal". É a pergunta
        # do grupo ("qual Papai Noel vai?"): as variações viram opção, nunca escolha automática.
        palavras = set(norma.split())
        parecidas = 0
        candidatas = [
            f
            for f in (todas if palavras else [])
            if f.id not in vistos and palavras <= set((f.character_name_norm or "").split())
        ]
        # A versão "Tradicional" é a que a cliente mais compra: vem antes das temáticas.
        candidatas.sort(key=lambda f: 0 if "tradicional" in (f.character_name_norm or "") else 1)
        for f in candidatas:
            if parecidas < FICHAS_PARECIDAS_MAX:
                fichas.append(_ficha_json(f, "parecido"))
                vistos.add(f.id)
                parecidas += 1

        catalogo: list[dict[str, Any]] = []
        urls: set[str] = set()
        candidatos = [c for fid in vistos for c in chars_por_ficha.get(fid, [])]
        candidatos += chars_por_norma.get(norma, [])
        for c in candidatos:
            url = _foto_local(c.photo_url)
            if url and url not in urls and len(catalogo) < FOTOS_DO_CATALOGO_MAX:
                catalogo.append({"nome": c.name, "foto_url": url})
                urls.add(url)
        item = itens_por_norma.get(norma)
        capa = item.cover_image if item is not None else None
        url_capa = _foto_local(capa.url) if capa is not None else None
        if url_capa and url_capa not in urls:
            catalogo.append({"nome": item.name, "foto_url": url_capa})

        # A ficha da vaga ou de nome igual manda; sem ela, a foto do catálogo (é o personagem certo,
        # mesmo sem dizer a roupa); só então a primeira ficha parecida com foto.
        fichas.sort(key=lambda f: (0 if f["foto_url"] else 1, _ORDEM_DA_ORIGEM[f["origem"]]))
        if exatas:
            sugestao = "ficha"
        elif catalogo:
            sugestao = "catalogo"
        elif any(f["foto_url"] for f in fichas):
            sugestao = "ficha"
        else:
            sugestao = "nenhuma"
        saida.append(
            {
                "nome": p["nome"],
                "quantidade": p["quantidade"],
                "sugestao": sugestao,
                "fichas": fichas,
                "catalogo": catalogo,
            }
        )
    return saida


def opcoes_do_aviso(event: CalendarEvent) -> dict[str, Any]:
    """Tudo que a janela "Avisar grupo" precisa numa requisição. Nenhum dado de dinheiro."""
    ultimo = (
        EventGroupNotice.query.filter_by(event_id=event.id)
        .order_by(EventGroupNotice.created_at.desc(), EventGroupNotice.id.desc())
        .first()
    )
    return {
        "titulo_padrao": TITULO_PADRAO,
        # O título do evento ("(SHOW) TURMA DISNEY…") responde "é show?" no próprio aviso.
        "evento_titulo": event.title or "",
        "data_texto": data_texto(event.start_at, event.end_at),
        "local_texto": local_legivel(event.location),
        "sobre_padrao": limpar_descricao(event.description),
        "cancelado": event.cancelled_at is not None,
        "personagens": _sugestoes(_personagens_do_evento(event)),
        "ultimo": serializar_aviso(ultimo) if ultimo is not None else None,
        "limites": {
            "titulo": TITULO_MAX,
            "sobre": SOBRE_MAX,
            "observacao": OBSERVACAO_MAX,
            "personagens": PERSONAGENS_MAX,
        },
    }


# ── Gravar e serializar ───────────────────────────────────────────────────────


def _texto(
    valor: Any, limite: int, campo: str, erros: dict[str, str], *, obrigatorio: bool = False
) -> str:
    texto = valor.strip() if isinstance(valor, str) else ""
    if obrigatorio and not texto:
        erros[campo] = "Obrigatório"
    elif len(texto) > limite:
        erros[campo] = f"Até {limite} caracteres"
    return texto


def validar_payload(dados: Any) -> dict[str, Any]:
    """Normaliza o corpo do POST; chave desconhecida sai. Levanta `AvisoGrupoErro` com `fields`."""
    if not isinstance(dados, dict):
        raise AvisoGrupoErro("Aviso inválido.", {"titulo": "Obrigatório"})
    erros: dict[str, str] = {}
    titulo = _texto(dados.get("titulo"), TITULO_MAX, "titulo", erros, obrigatorio=True)
    sobre = _texto(dados.get("sobre"), SOBRE_MAX, "sobre", erros)
    observacao = _texto(dados.get("observacao"), OBSERVACAO_MAX, "observacao", erros)
    data_txt = _texto(dados.get("data_texto"), 120, "data_texto", erros)
    evento_titulo = _texto(dados.get("evento_titulo"), 500, "evento_titulo", erros)
    local_txt = _texto(dados.get("local_texto"), 500, "local_texto", erros)

    blocos_in = dados.get("blocos") if isinstance(dados.get("blocos"), dict) else {}
    blocos = {b: bool(blocos_in.get(b, BLOCOS_PADRAO[b])) for b in BLOCOS}

    personagens: list[dict[str, Any]] = []
    lista = dados.get("personagens") if isinstance(dados.get("personagens"), list) else []
    if len(lista) > PERSONAGENS_MAX:
        erros["personagens"] = f"Até {PERSONAGENS_MAX} personagens"
    for item in lista[:PERSONAGENS_MAX]:
        if not isinstance(item, dict):
            erros["personagens"] = "Personagem inválido"
            continue
        nome = item.get("nome").strip() if isinstance(item.get("nome"), str) else ""
        fonte = item.get("fonte") if item.get("fonte") in FONTES else "nenhuma"
        foto = item.get("foto_url")
        if foto is not None and not (isinstance(foto, str) and foto.startswith(_PREFIXOS_DE_FOTO)):
            erros["personagens"] = "Foto fora da plataforma"
            foto = None
        obs = item.get("observacao") if isinstance(item.get("observacao"), str) else ""
        if len(obs.strip()) > OBSERVACAO_MAX:
            erros["personagens"] = f"Observação do personagem até {OBSERVACAO_MAX} caracteres"
        quantidade = item.get("quantidade")
        ficha_id = item.get("ficha_id")
        ficha_nome = item.get("ficha_nome")
        if not nome or len(nome) > 120:
            erros["personagens"] = "Nome do personagem inválido"
            continue
        personagens.append(
            {
                "nome": nome,
                "quantidade": quantidade
                if isinstance(quantidade, int) and 0 < quantidade < 100
                else 1,
                "fonte": fonte if foto or fonte == "nenhuma" else "nenhuma",
                "ficha_id": ficha_id if isinstance(ficha_id, int) else None,
                "ficha_nome": ficha_nome.strip()[:200] if isinstance(ficha_nome, str) else None,
                "foto_url": foto,
                "observacao": obs.strip()[:OBSERVACAO_MAX],
            }
        )
    if erros:
        raise AvisoGrupoErro("Revise os campos do aviso.", erros)
    return {
        "titulo": titulo,
        "blocos": blocos,
        "sobre": sobre,
        "observacao": observacao,
        "data_texto": data_txt,
        "evento_titulo": evento_titulo,
        "local_texto": local_txt,
        "personagens": personagens,
    }


def gravar_aviso(
    event: CalendarEvent, dados: Any, *, user_id: int | None, user_name: str | None
) -> EventGroupNotice:
    """Valida e adiciona o aviso à sessão (sem commit — o chamador commita)."""
    payload = validar_payload(dados)
    aviso = EventGroupNotice(
        event_id=event.id,
        payload=payload,
        created_by_user_id=user_id,
        created_by_name=(user_name or "")[:120] or None,
    )
    db.session.add(aviso)
    return aviso


def serializar_aviso(aviso: EventGroupNotice) -> dict[str, Any]:
    payload = aviso.payload if isinstance(aviso.payload, dict) else {}
    return {
        **payload,
        "id": aviso.id,
        "autor": aviso.created_by_name,
        "created_at": aviso.created_at.isoformat() if aviso.created_at else None,
    }


def avisos_do_evento(event_id: int) -> list[dict[str, Any]]:
    """Os últimos avisos do evento, mais novo primeiro — para o painel do detalhe."""
    avisos = (
        EventGroupNotice.query.filter_by(event_id=event_id)
        .order_by(EventGroupNotice.created_at.desc(), EventGroupNotice.id.desc())
        .limit(AVISOS_NO_DETALHE)
        .all()
    )
    return [serializar_aviso(a) for a in avisos]
