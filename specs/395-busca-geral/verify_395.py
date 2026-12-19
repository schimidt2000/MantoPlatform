"""Verificação da 395 — Busca geral (`GET /api/busca`).

Os cenários seguem a tabela da spec (seção Verificação). A busca só lê, então o verify cria os
registros com uma marca única no nome, consulta como cada papel e apaga tudo no fim. O que ele
prova, em ordem de importância:

- cada papel recebe exatamente os tipos dele (cenário 7) — a tabela `ESPERADO` é escrita à mão a
  partir do FR-006, nunca importada de `app/busca/`;
- quem não vê cliente não encontra a cliente NEM a festa dela pelo nome, telefone, e-mail ou CPF
  (cenário 8), nem em "Ver como" (12);
- a regra de texto (acento, palavras fora de ordem, dígitos, número, data, curingas);
- o grupo Telas continua encontrando tudo o que o "Ir para…" encontrava (20 e 21), empacotando
  `navigation.tsx` com o esbuild, como o `verify_385.py`;
- o verify não passa verde sem testar: com o portão desligado por `mock.patch`, os cenários 8, 11
  e 12 acusam (33).

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs\\395-busca-geral\\verify_395.py

`--manter` só cria os registros (um usuário por papel, senha em `SENHA`) e sai, para conferir a tela;
`--limpar` os apaga.
"""

from __future__ import annotations

import dataclasses
import json
import os
import shutil
import subprocess
import sys
import time
import traceback
import uuid
from collections.abc import Callable
from datetime import date, datetime, timedelta
from pathlib import Path
from unittest import mock

import psycopg

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import (  # noqa: E402
    CalendarEvent,
    CatalogCharacter,
    CatalogItem,
    Client,
    Conversa,
    EventClient,
    FigurinoProducao,
    FigurinoSheet,
    FormResponse,
    Fornecedor,
    OrcamentoHistory,
    Role,
    Talent,
    User,
)

# Marcas: cada registro tem uma palavra que só ele tem, para um termo casar com um tipo só.
M_EV = "zqvev"  # eventos (título)
M_LOCAL = "zqvlocal"  # eventos (local)
M_CLI = "zqvcli"  # cliente
M_TAL = "zqvtal"  # talento
M_FIG = "zqvfig"  # ficha de figurino
M_ORC = "zqvorc"  # orçamento
M_FORM = "zqvform"  # pré-contrato
M_CONV = "zqvconv"  # conversa
M_TEMA = "zqvtema"  # tema do catálogo
M_PERS = "zqvpers"  # personagem do catálogo
M_FORN = "zqvforn"  # fornecedor
M_PED = "zqvped"  # pedido de figurino
M_USER = "zqvusr"  # usuários descartáveis
SENHA = "verify-395-senha"
DSN = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")

FONE_CLI = "5511900395001"
FONE_TAL = "5511900395002"
FONE_FORM = "5511900395003"
FONE_CONV = "5511900395004"
CPF_CLI = "39539539501"
CNPJ_CLI = "39539539000195"
CPF_TAL = "395.395.395-02"
PIX_TAL = "zqvpix-talento@pix.example"
EMAIL_CLI = "zqvcli.contato@example.com"

SEM_CLIENTE = (
    RoleName.CASTING,
    RoleName.FIGURINO,
    RoleName.ENSAIO,
    RoleName.MARKETING,
    RoleName.ARTISTA_3D,
    RoleName.REVENDEDOR_EDUCAMANTO,
)
INTERNO = ["eventos", "talentos", "figurinos", "pedidos"]
# FR-006, escrito à mão. Chave = papéis do usuário descartável; valor = tipos, na ordem do registro.
ESPERADO: dict[str, list[str]] = {
    RoleName.SUPERADMIN: [
        "eventos",
        "clientes",
        "talentos",
        "figurinos",
        "orcamentos",
        "pre_contratos",
        "conversas",
        "temas",
        "fornecedores",
        "usuarios",
        "pedidos",
    ],
    RoleName.COMERCIAL: [
        "eventos",
        "clientes",
        "talentos",
        "figurinos",
        "orcamentos",
        "pre_contratos",
        "conversas",
        "pedidos",
    ],
    RoleName.FINANCEIRO: [
        "eventos",
        "clientes",
        "talentos",
        "figurinos",
        "pre_contratos",
        "fornecedores",
        "usuarios",
        "pedidos",
    ],
    RoleName.CASTING: INTERNO,
    RoleName.FIGURINO: INTERNO,
    RoleName.ENSAIO: INTERNO,
    RoleName.MARKETING: INTERNO,
    RoleName.ARTISTA_3D: INTERNO,
    RoleName.REVENDEDOR_EDUCAMANTO: ["eventos"],
}
PROIBIDO_NA_LINHA = ("r$", CPF_CLI, CNPJ_CLI, "39539539502", PIX_TAL, "zqvpix")
CHAVES_PROIBIDAS = {
    "cpf",
    "cnpj",
    "rg",
    "pix",
    "pix_key",
    "salario",
    "salary",
    "cache_value",
    "valor",
}

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o verify relata a falha e segue para a limpeza
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _sql(consulta: str, *args):
    # Conexão separada: o que a sessão do app ainda não gravou não aparece aqui.
    with psycopg.connect(DSN, autocommit=True) as conn:
        cur = conn.execute(consulta, args)
        return cur.fetchall() if cur.description else None


def _email(papel: str) -> str:
    return f"{M_USER}.{papel.lower()}@manto.local"


def _limpar() -> None:
    ev_ids = [
        r[0] for r in _sql("SELECT id FROM calendar_events WHERE title ILIKE %s", f"%{M_EV}%")
    ]
    if ev_ids:
        _sql("DELETE FROM event_clients WHERE event_id = ANY(%s)", ev_ids)
        _sql("DELETE FROM event_logs WHERE event_id = ANY(%s)", ev_ids)
        _sql("DELETE FROM calendar_events WHERE id = ANY(%s)", ev_ids)
    _sql("DELETE FROM figurino_producoes WHERE title ILIKE %s", f"%{M_PED}%")
    _sql("DELETE FROM orcamento_history WHERE client_name ILIKE %s", f"%{M_ORC}%")
    _sql("DELETE FROM form_responses WHERE contact_name ILIKE %s", f"%{M_FORM}%")
    _sql("DELETE FROM conversas WHERE nome_perfil ILIKE %s", f"%{M_CONV}%")
    _sql(
        "DELETE FROM catalog_characters WHERE catalog_item_id IN "
        "(SELECT id FROM catalog_items WHERE name ILIKE %s)",
        f"%{M_TEMA}%",
    )
    _sql("DELETE FROM catalog_items WHERE name ILIKE %s", f"%{M_TEMA}%")
    _sql("DELETE FROM fornecedores WHERE nome ILIKE %s", f"%{M_FORN}%")
    _sql("DELETE FROM figurino_sheets WHERE character_name ILIKE %s", f"%{M_FIG}%")
    _sql("DELETE FROM talents WHERE full_name ILIKE %s", f"%{M_TAL}%")
    _sql("DELETE FROM clients WHERE name ILIKE %s", f"%{M_CLI}%")
    with app.app_context():
        for user in User.query.filter(User.email.like(f"{M_USER}.%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _usuario(chave: str, papeis: tuple[str, ...]) -> User:
    user = User(
        name=f"Usuária {M_USER} {chave.title()}",
        email=_email(chave),
        is_active=True,
        has_access=True,
        must_change_password=False,
        pix_key="zqvpix-usuario@pix.example",
    )
    user.set_password(SENHA)
    for papel in papeis:
        user.roles.append(Role.query.filter_by(name=papel).one())
    db.session.add(user)
    return user


def _evento(
    titulo: str, inicio: datetime, *, local: str = "", cancelado: bool = False
) -> CalendarEvent:
    ev = CalendarEvent(
        title=titulo,
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{M_EV}-{uuid.uuid4().hex[:12]}",
        location=local,
        source="platform",
        cancelled_at=datetime.utcnow() if cancelado else None,
    )
    db.session.add(ev)
    return ev


def _preparar() -> None:
    _limpar()
    with app.app_context():
        for papel in ESPERADO:
            _usuario(papel, (papel,))
        comercial = User.query.filter_by(email=_email(RoleName.COMERCIAL)).one()
        _usuario("duplo", (RoleName.COMERCIAL, RoleName.CASTING))
        db.session.flush()

        cliente = Client(
            name=f"Marília {M_CLI.title()} Prâdo",
            phone=FONE_CLI,
            phone_display="(11) 90039-5001",
            email=EMAIL_CLI,
            company="Buffet Zqvempresa",
            cpf=CPF_CLI,
            cnpj=CNPJ_CLI,
        )
        db.session.add(cliente)
        db.session.flush()

        hoje = datetime.now().replace(hour=15, minute=0, second=0, microsecond=0)
        proximo = _evento(
            f"Aniversário Frózen {M_EV.title()}",
            hoje + timedelta(days=40),
            local=f"Rua {M_LOCAL.title()} 395, Vila Mariana",
        )
        proximo.client_id = cliente.id
        passado = _evento(f"Frozen {M_EV} passado", hoje - timedelta(days=40))
        cancelado = _evento(f"Frozen {M_EV} cancelado", hoje + timedelta(days=5), cancelado=True)
        de_data = _evento(f"Dia marcado {M_EV}", datetime(2031, 8, 22, 10, 0))
        for n in range(4):
            _evento(f"Lote {n} {M_EV}", hoje + timedelta(days=60 + n))
        db.session.flush()
        db.session.add(EventClient(event_id=proximo.id, client_id=cliente.id))

        talento = Talent(
            full_name=f"Júlia {M_TAL.title()} Andrade",
            artistic_name="Zqvjuju",
            phone=FONE_TAL,
            cpf=CPF_TAL,
            pix_key=PIX_TAL,
            status="active",
        )
        ficha = FigurinoSheet(
            character_name=f"Élsa {M_FIG.title()}",
            character_name_norm=f"elsa {M_FIG}",
            tags=json.dumps(["Zqvtag coroação"]),
        )
        orc = OrcamentoHistory(
            user_id=comercial.id,
            client_name=f"Colégio {M_ORC.title()} Clara",
            event_location="Av. Zqvorcloc 10",
            event_date="22/08/2031",
        )
        form = FormResponse(
            form_type="comum",
            data="{}",
            contact_name=f"Marília {M_FORM.title()}",
            contact_phone=FONE_FORM,
            contact_phone_display="(11) 90039-5003",
            event_date=date(2031, 8, 22),
        )
        conversa = Conversa(
            canal="whatsapp",
            contato_id=f"{M_CONV}-{uuid.uuid4().hex[:10]}",
            telefone=FONE_CONV,
            nome_perfil=f"Perfil {M_CONV.title()}",
        )
        tema = CatalogItem(name=f"Tema {M_TEMA.title()}", slug=f"{M_TEMA}-{uuid.uuid4().hex[:8]}")
        fornecedor = Fornecedor(
            nome=f"Gráfica {M_FORN.title()}", nome_normalizado=f"grafica {M_FORN}"
        )
        pedido = FigurinoProducao(title=f"Capa {M_PED.title()}", requested_by_id=comercial.id)
        db.session.add_all([talento, ficha, orc, form, conversa, tema, fornecedor, pedido])
        db.session.flush()
        db.session.add(
            CatalogCharacter(
                catalog_item_id=tema.id,
                name=f"Olaf {M_PERS.title()}",
                slug=f"{M_PERS}-{uuid.uuid4().hex[:8]}",
            )
        )
        db.session.commit()
        estado.update(
            cliente=cliente.id,
            proximo=proximo.id,
            passado=passado.id,
            cancelado=cancelado.id,
            de_data=de_data.id,
            talento=talento.id,
            ficha=ficha.id,
            orc=orc.id,
            form=form.id,
            conversa=conversa.id,
            tema=tema.id,
            fornecedor=fornecedor.id,
            pedido=pedido.id,
        )


_clientes: dict[str, object] = {}


def _cliente(chave: str):
    """Sessão logada de um usuário descartável (uma por papel, reaproveitada)."""
    if chave not in _clientes:
        client = app.test_client()
        resp = client.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
        _garante(resp.status_code == 200, f"login {chave}: {resp.status_code}")
        _clientes[chave] = client
    return _clientes[chave]


def busca(chave: str, q: str) -> dict:
    """A resposta de `/api/busca` para o usuário `chave`. Conversas ligadas, para a matriz não
    depender da configuração do espelho."""
    with mock.patch("app.conversas.configuracao.canais_ligados", return_value=["whatsapp"]):
        resp = _cliente(chave).get("/api/busca", query_string={"q": q})
    _garante(resp.status_code == 200, f"{chave} q={q!r}: {resp.status_code}")
    corpo = resp.get_json()
    _garante(isinstance(corpo, dict) and "grupos" in corpo, f"{chave} q={q!r}: corpo sem grupos")
    return corpo


def grupo(corpo: dict, tipo: str) -> dict | None:
    return next((g for g in corpo["grupos"] if g["tipo"] == tipo), None)


def ids(corpo: dict, tipo: str) -> list[int]:
    g = grupo(corpo, tipo)
    return [i["id"] for i in g["itens"]] if g else []


def linha(corpo: dict, tipo: str, ident: int) -> dict:
    g = grupo(corpo, tipo)
    achada = next((i for i in (g["itens"] if g else []) if i["id"] == ident), None)
    _garante(achada is not None, f"{tipo} {ident} não veio")
    return achada


# ── História 1: eventos ───────────────────────────────────────────────────────


def c1_titulo() -> None:
    for termo in ("frozen zqvev", "FRÓZEN ZQVEV", "  aniversario   frozen  zqvev "):
        _garante(estado["proximo"] in ids(busca(RoleName.CASTING, termo), "eventos"), termo)


def c2_numero() -> None:
    n = estado["proximo"]
    for termo in (f"#{n}", str(n)):
        corpo = busca(RoleName.CASTING, termo)
        _garante(bool(corpo["grupos"]), f"{termo}: sem grupos")
        primeiro = corpo["grupos"][0]
        _garante(primeiro["tipo"] == "eventos", f"{termo}: primeiro grupo é {primeiro['tipo']}")
        _garante(primeiro["itens"][0]["id"] == n, f"{termo}: primeiro item não é o evento")
        _garante(primeiro["itens"][0]["numero"] == f"#{n}", "numero ausente na linha")
    # Com o "#" é só o evento: nada de cliente cujo CPF ou telefone contém aqueles dígitos.
    corpo = busca(RoleName.SUPERADMIN, f"#{n}")
    _garante([g["tipo"] for g in corpo["grupos"]] == ["eventos"], f"#N trouxe {corpo['grupos']}")
    _garante(ids(corpo, "eventos") == [n], f"#N trouxe {ids(corpo, 'eventos')}")


def c3_data() -> None:
    for termo in ("22/08", "22/08/2031", "22-08"):
        _garante(estado["de_data"] in ids(busca(RoleName.ENSAIO, termo), "eventos"), termo)
    # Data não é texto nem telefone: tipos sem data não respondem.
    tipos = {g["tipo"] for g in busca(RoleName.SUPERADMIN, "22/08/2031")["grupos"]}
    _garante(tipos <= {"eventos", "pre_contratos"}, f"data trouxe {tipos}")


def c4_local_e_palavras() -> None:
    _garante(estado["proximo"] in ids(busca(RoleName.FIGURINO, "zqvlocal"), "eventos"), "local")
    # Duas palavras em campos diferentes (título e local), fora de ordem.
    corpo = busca(RoleName.FIGURINO, "mariana zqvev aniversario")
    _garante(ids(corpo, "eventos") == [estado["proximo"]], f"palavras: {ids(corpo, 'eventos')}")


def c5_ordem() -> None:
    # "zqvev frozen" não é o começo de nenhum título: os três empatam na qualidade, e o que decide
    # é o desempate do FR-023 (próximo, passado, cancelado).
    corpo = busca(RoleName.CASTING, "zqvev frozen")
    achados = ids(corpo, "eventos")
    _garante(
        len({i["qualidade"] for i in grupo(corpo, "eventos")["itens"]}) == 1,
        "qualidades diferentes",
    )
    # O cancelado fica por último mesmo quando casa melhor que os outros.
    melhor_cancelado = ids(busca(RoleName.CASTING, f"frozen {M_EV} cancelado"), "eventos")
    _garante(melhor_cancelado == [estado["cancelado"]], f"cancelado sozinho: {melhor_cancelado}")
    com_frase = ids(busca(RoleName.CASTING, f"frozen {M_EV}"), "eventos")
    _garante(com_frase[-1] == estado["cancelado"], f"cancelado não é o último: {com_frase}")
    _garante(
        achados == [estado["proximo"], estado["passado"], estado["cancelado"]],
        f"ordem: {achados}",
    )
    _garante(
        linha(corpo, "eventos", estado["cancelado"])["selos"] == ["Cancelado"], "selo do cancelado"
    )
    _garante(linha(corpo, "eventos", estado["proximo"])["selos"] == [], "selo indevido")
    _garante(
        linha(corpo, "eventos", estado["proximo"])["href"] == f"/events/{estado['proximo']}", "href"
    )


def c6_teto() -> None:
    g = grupo(busca(RoleName.CASTING, M_EV), "eventos")
    _garante(g is not None and len(g["itens"]) == 5, f"itens: {g and len(g['itens'])}")
    _garante(g["total"] == 8, f"total: {g['total']}")
    _garante(g["ver_todos"] == f"/agenda?q={M_EV}", f"ver_todos: {g['ver_todos']}")


# ── História 2: o papel limita ────────────────────────────────────────────────


def c7_matriz() -> None:
    for papel, tipos in ESPERADO.items():
        corpo = busca(papel, "")
        _garante(corpo["tipos"] == tipos, f"{papel}: {corpo['tipos']}")
        _garante(corpo["grupos"] == [], f"{papel}: termo vazio trouxe grupos")


def c8_cliente_escondida() -> None:
    termos = (
        M_CLI,
        "marilia zqvcli",
        FONE_CLI,
        "(11) 90039-5001",
        EMAIL_CLI,
        CPF_CLI,
        "zqvempresa",
    )
    for papel in SEM_CLIENTE:
        for termo in termos:
            corpo = busca(papel, termo)
            _garante(grupo(corpo, "clientes") is None, f"{papel} q={termo!r}: veio Clientes")
            _garante(
                estado["proximo"] not in ids(corpo, "eventos"),
                f"{papel} q={termo!r}: a festa veio pela cliente",
            )
            _garante(
                M_CLI not in json.dumps(corpo).lower().replace(termo.lower(), ""),
                f"{papel}: nome vazou",
            )


def c9_evento_sem_cliente() -> None:
    for papel in SEM_CLIENTE:
        item = linha(busca(papel, "frozen zqvev aniversario"), "eventos", estado["proximo"])
        _garante(M_CLI not in json.dumps(item).lower(), f"{papel}: cliente na linha do evento")


def c10_quem_ve_cliente() -> None:
    for papel in (RoleName.COMERCIAL, RoleName.FINANCEIRO, RoleName.SUPERADMIN):
        corpo = busca(papel, "marilia zqvcli")
        _garante(
            ids(corpo, "clientes") == [estado["cliente"]],
            f"{papel}: clientes {ids(corpo, 'clientes')}",
        )
        item = linha(corpo, "eventos", estado["proximo"])
        _garante(M_CLI in item["contexto"].lower(), f"{papel}: evento sem o nome da cliente")


def c11_cpf_do_talento() -> None:
    for termo in (CPF_TAL, "39539539502"):
        _garante(
            estado["talento"] in ids(busca(RoleName.CASTING, termo), "talentos"), f"Casting {termo}"
        )
        for papel in (RoleName.FIGURINO, RoleName.COMERCIAL, RoleName.FINANCEIRO):
            _garante(
                estado["talento"] not in ids(busca(papel, termo), "talentos"),
                f"{papel} encontrou o talento pelo CPF",
            )


def c12_ver_como() -> None:
    sa = _cliente(RoleName.SUPERADMIN)
    resp = sa.post("/api/auth/impersonate", json={"role": "CASTING"})
    _garante(resp.status_code == 200, f"impersonate: {resp.status_code}")
    try:
        _garante(
            busca(RoleName.SUPERADMIN, "")["tipos"] == ESPERADO[RoleName.CASTING],
            "tipos em Ver como",
        )
        for termo in (M_CLI, FONE_CLI, CPF_CLI):
            corpo = busca(RoleName.SUPERADMIN, termo)
            _garante(grupo(corpo, "clientes") is None, f"Ver como: veio Clientes ({termo})")
            _garante(
                estado["proximo"] not in ids(corpo, "eventos"), f"Ver como: veio a festa ({termo})"
            )
    finally:
        sa.delete("/api/auth/impersonate")
    _garante(
        busca(RoleName.SUPERADMIN, "")["tipos"] == ESPERADO[RoleName.SUPERADMIN], "saiu do Ver como"
    )


def c13_dois_papeis() -> None:
    esperado = ESPERADO[RoleName.COMERCIAL]
    _garante(busca("duplo", "")["tipos"] == esperado, f"duplo: {busca('duplo', '')['tipos']}")
    _garante(estado["talento"] in ids(busca("duplo", CPF_TAL), "talentos"), "duplo: CPF do talento")


def c14_sem_dinheiro_nem_documento() -> None:
    def varrer(no, caminho: str = "") -> None:
        if isinstance(no, dict):
            for chave, valor in no.items():
                _garante(
                    chave.lower() not in CHAVES_PROIBIDAS, f"chave proibida: {caminho}.{chave}"
                )
                varrer(valor, f"{caminho}.{chave}")
        elif isinstance(no, list):
            for item in no:
                varrer(item, caminho)
        elif isinstance(no, str):
            baixo = no.lower()
            for trecho in PROIBIDO_NA_LINHA:
                _garante(trecho not in baixo, f"{trecho!r} em {caminho}: {no!r}")

    for termo in (M_CLI, M_TAL, M_USER, M_ORC, M_FORN, M_EV, M_FORM):
        corpo = busca(RoleName.SUPERADMIN, termo)
        varrer(corpo["grupos"])


# ── História 3: cliente, talento, figurino ────────────────────────────────────


def c15_cliente_por_nome() -> None:
    for termo in ("marilia zqvcli", "PRADO MARÍLIA zqvcli", "zqvcli prado"):
        _garante(ids(busca(RoleName.COMERCIAL, termo), "clientes") == [estado["cliente"]], termo)


def c16_cliente_por_telefone() -> None:
    for termo in ("11900395001", "(11) 90039-5001", "+55 11 90039-5001", "90039 5001", "900395001"):
        _garante(estado["cliente"] in ids(busca(RoleName.COMERCIAL, termo), "clientes"), termo)


def c17_cliente_por_email_e_documento() -> None:
    for termo in (EMAIL_CLI, "zqvcli.contato", CPF_CLI, "395.395.395-01", CNPJ_CLI, "zqvempresa"):
        _garante(estado["cliente"] in ids(busca(RoleName.FINANCEIRO, termo), "clientes"), termo)
    item = linha(busca(RoleName.FINANCEIRO, CPF_CLI), "clientes", estado["cliente"])
    _garante(item.get("motivo") == "pelo CPF", f"motivo: {item.get('motivo')}")
    _garante(item["href"] == f"/clientes/{estado['cliente']}", "href da cliente")


def c18_talento() -> None:
    for termo in ("julia zqvtal", "ANDRADE zqvtal", "zqvjuju", FONE_TAL):
        corpo = busca(RoleName.ENSAIO, termo)
        _garante(estado["talento"] in ids(corpo, "talentos"), termo)
    item = linha(busca(RoleName.ENSAIO, "zqvjuju"), "talentos", estado["talento"])
    _garante(item["miniatura"]["forma"] == "redonda", "miniatura do talento")
    _garante(item["href"] == f"/talents/{estado['talento']}", "href do talento")


def c19_figurino() -> None:
    for termo in ("elsa zqvfig", "zqvtag"):
        _garante(estado["ficha"] in ids(busca(RoleName.CASTING, termo), "figurinos"), termo)
    de_quem_edita = linha(busca(RoleName.FIGURINO, M_FIG), "figurinos", estado["ficha"])
    de_quem_le = linha(busca(RoleName.CASTING, M_FIG), "figurinos", estado["ficha"])
    _garante(de_quem_edita["href"] == f"/figurinos/{estado['ficha']}/edit", de_quem_edita["href"])
    _garante(de_quem_le["href"].startswith("/figurinos?q="), de_quem_le["href"])
    _garante(de_quem_le["miniatura"]["forma"] == "quadrada", "miniatura da ficha")


# ── História 4: Telas (no navegador) ──────────────────────────────────────────

INTERNAL = REPO_ROOT / "frontend" / "apps" / "internal"
TEMP = INTERNAL / ".verify_395"
ENTRADA_JS = r"""
import * as menu from "../src/lib/navigation.tsx";

const PAPEIS = [["SUPERADMIN"], ["COMERCIAL"], ["FINANCEIRO"], ["CASTING"], ["FIGURINO"], ["ENSAIO"],
  ["MARKETING"], ["ARTISTA_3D"], ["REVENDEDOR_EDUCAMANTO"], ["COMERCIAL", "CASTING"]];
const TERMOS = ["pagam", "agenda", "talent", "figur", "log", "meu ponto", "ponto meu", "conv"];

// A regra de antes da 395, copiada: contém no rótulo cheio; quem começa pelo rótulo curto vem antes.
function antiga(user, termo) {
  const alvo = menu.normalizarBusca(termo);
  if (!alvo) return [];
  const achadas = menu.linhasDoMenu(user).filter((l) => menu.normalizarBusca(l.label).includes(alvo));
  const comecam = achadas.filter((l) => menu.normalizarBusca(l.rotulo).startsWith(alvo));
  return [...comecam, ...achadas.filter((l) => !comecam.includes(l))].map((l) => l.href);
}

const saida = [];
for (const roles of PAPEIS) {
  const real = roles.includes("SUPERADMIN");
  const user = { id: 1, name: "x", email: "x@x", roles, is_superadmin: real, is_real_superadmin: real,
    impersonating: null, is_educamanto_responsavel: false, conversas_ligadas: true, bate_ponto: true,
    pode_gerir_rh: real };
  const linhas = menu.linhasDoMenu(user);
  saida.push({
    nome: roles.join("+"),
    enderecos: linhas.map((l) => l.href),
    // SC-005 da 367: toda linha aparece com as quatro primeiras letras do rótulo.
    perdidas: linhas.filter((l) => !menu.buscarNoMenu(user, menu.normalizarBusca(l.rotulo).slice(0, 4))
      .some((r) => r.key === l.key)).map((l) => l.label),
    busca: Object.fromEntries(TERMOS.map((t) => [t, menu.buscarNoMenu(user, t).map((r) => r.href)])),
    antiga: Object.fromEntries(TERMOS.map((t) => [t, antiga(user, t)])),
    qualidades: menu.buscarTelas(user, "agenda").map((r) => r.qualidade),
  });
}
console.log(JSON.stringify(saida));
"""


def _esbuild() -> Path:
    """O esbuild do worktree; se o worktree não tem `node_modules`, o do checkout principal."""
    for raiz in (REPO_ROOT, Path(r"C:\Users\schim\Desktop\Manto_Platform")):
        caminho = raiz / "frontend" / "node_modules" / "esbuild" / "bin" / "esbuild"
        if caminho.exists():
            return caminho
    raise AssertionError("esbuild não encontrado")


def _rodar(comando: list[str]) -> str:
    feito = subprocess.run(comando, cwd=REPO_ROOT, capture_output=True, text=True, encoding="utf-8")
    _garante(feito.returncode == 0, f"{comando[1][-30:]}: {feito.stderr.strip()[-800:]}")
    return feito.stdout


def _telas() -> list[dict]:
    if "telas" not in estado:
        TEMP.mkdir(exist_ok=True)
        try:
            (TEMP / "entrada.mjs").write_text(ENTRADA_JS, encoding="utf-8")
            _rodar(
                [
                    "node",
                    str(_esbuild()),
                    str(TEMP / "entrada.mjs"),
                    "--bundle",
                    "--platform=node",
                    "--format=esm",
                    "--jsx=automatic",
                    "--log-level=error",
                    '--define:process.env.NODE_ENV="production"',
                    f"--outfile={TEMP / 'saida.mjs'}",
                ]
            )
            estado["telas"] = json.loads(_rodar(["node", str(TEMP / "saida.mjs")]))
        finally:
            shutil.rmtree(TEMP, ignore_errors=True)
    return estado["telas"]


def c20_telas_encontradas() -> None:
    for p in _telas():
        _garante(p["perdidas"] == [], f"{p['nome']}: telas que a busca perdeu: {p['perdidas']}")
        # As MESMAS telas da regra antiga (a ordem mudou: agora vem a melhor primeiro). Com mais de
        # uma palavra a regra nova acha tudo o que a antiga achava e pode achar mais.
        for termo in ("pagam", "agenda", "talent", "figur", "log", "meu ponto", "conv"):
            novas, antigas = set(p["busca"][termo]), set(p["antiga"][termo])
            _garante(
                antigas <= novas if " " in termo else antigas == novas,
                f"{p['nome']} q={termo!r}: {sorted(novas)} != {sorted(antigas)}",
            )
        # Palavras fora de ordem: a regra nova encontra o que a antiga não encontrava.
        _garante(
            set(p["antiga"]["meu ponto"]) <= set(p["busca"]["ponto meu"]), f"{p['nome']}: ponto meu"
        )
        _garante(
            p["qualidades"] == sorted(p["qualidades"]), f"{p['nome']}: qualidades fora de ordem"
        )


def c21_tela_escondida() -> None:
    for p in _telas():
        for termo, achadas in p["busca"].items():
            fora = [h for h in achadas if h not in p["enderecos"]]
            _garante(not fora, f"{p['nome']} q={termo!r}: tela fora do menu {fora}")
    casting = next(p for p in _telas() if p["nome"] == "CASTING")
    _garante(
        casting["busca"]["pagam"] == [],
        f"Casting encontrou Pagamentos: {casting['busca']['pagam']}",
    )


# ── História 5: orçamentos, pré-contratos, conversas ─────────────────────────


def c22_orcamento() -> None:
    corpo = busca(RoleName.COMERCIAL, "colegio zqvorc")
    _garante(ids(corpo, "orcamentos") == [estado["orc"]], f"orcamentos: {ids(corpo, 'orcamentos')}")
    _garante(
        linha(corpo, "orcamentos", estado["orc"])["href"] == f"/orcamento/{estado['orc']}", "href"
    )
    for papel in (RoleName.FINANCEIRO, RoleName.CASTING):
        _garante(grupo(busca(papel, M_ORC), "orcamentos") is None, f"{papel} recebeu orçamento")


def c23_pre_contrato() -> None:
    for papel in (RoleName.COMERCIAL, RoleName.FINANCEIRO):
        for termo in ("marilia zqvform", FONE_FORM, "22/08/2031"):
            _garante(
                estado["form"] in ids(busca(papel, termo), "pre_contratos"), f"{papel} {termo}"
            )
    item = linha(busca(RoleName.COMERCIAL, M_FORM), "pre_contratos", estado["form"])
    _garante(item["href"] == f"/formularios?resposta={estado['form']}", item["href"])
    for termo in (M_FORM, FONE_FORM):
        _garante(
            grupo(busca(RoleName.CASTING, termo), "pre_contratos") is None,
            "Casting recebeu pré-contrato",
        )


def c24_conversa() -> None:
    for termo in (M_CONV, FONE_CONV):
        corpo = busca(RoleName.COMERCIAL, termo)
        _garante(estado["conversa"] in ids(corpo, "conversas"), termo)
    item = linha(busca(RoleName.COMERCIAL, M_CONV), "conversas", estado["conversa"])
    _garante(item["href"] == f"/conversas?c={estado['conversa']}", item["href"])
    for papel in (RoleName.FINANCEIRO, RoleName.CASTING):
        _garante(grupo(busca(papel, M_CONV), "conversas") is None, f"{papel} recebeu conversa")
    # Sem canal ligado, ninguém recebe Conversas (é o que tira a tela do menu).
    with mock.patch("app.conversas.configuracao.canais_ligados", return_value=[]):
        resp = _cliente(RoleName.COMERCIAL).get("/api/busca", query_string={"q": M_CONV})
    _garante("conversas" not in resp.get_json()["tipos"], "conversas sem canal ligado")


# ── História 6: o resto ───────────────────────────────────────────────────────


def c25_fornecedor() -> None:
    corpo = busca(RoleName.FINANCEIRO, "grafica zqvforn")
    _garante(ids(corpo, "fornecedores") == [estado["fornecedor"]], f"{ids(corpo, 'fornecedores')}")
    _garante(
        linha(corpo, "fornecedores", estado["fornecedor"])["href"].startswith(
            "/gastos/fornecedores?busca="
        ),
        "href do fornecedor",
    )
    _garante(
        grupo(busca(RoleName.CASTING, M_FORN), "fornecedores") is None, "Casting recebeu fornecedor"
    )


def c26_tema() -> None:
    for termo in (M_TEMA, "olaf zqvpers"):
        corpo = busca(RoleName.SUPERADMIN, termo)
        _garante(ids(corpo, "temas") == [estado["tema"]], f"{termo}: {ids(corpo, 'temas')}")
    item = linha(busca(RoleName.SUPERADMIN, M_PERS), "temas", estado["tema"])
    _garante(M_PERS in item["contexto"].lower(), f"personagem fora do contexto: {item['contexto']}")
    _garante(grupo(busca(RoleName.COMERCIAL, M_TEMA), "temas") is None, "Comercial recebeu tema")


def c27_usuario() -> None:
    for papel in (RoleName.SUPERADMIN, RoleName.FINANCEIRO):
        g = grupo(busca(papel, f"{M_USER} casting"), "usuarios")
        _garante(g is not None and len(g["itens"]) == 1, f"{papel}: usuários {g}")
        _garante(g["itens"][0]["href"].startswith("/admin/usuarios/"), "href do usuário")
    _garante(
        grupo(busca(RoleName.COMERCIAL, M_USER), "usuarios") is None, "Comercial recebeu usuário"
    )


def c28_pedido() -> None:
    corpo = busca(RoleName.MARKETING, "capa zqvped")
    _garante(ids(corpo, "pedidos") == [estado["pedido"]], f"{ids(corpo, 'pedidos')}")
    _garante(
        linha(corpo, "pedidos", estado["pedido"])["href"]
        == f"/figurinos/producao/{estado['pedido']}",
        "href do pedido",
    )
    _garante(
        grupo(busca(RoleName.REVENDEDOR_EDUCAMANTO, M_PED), "pedidos") is None,
        "Revendedor recebeu pedido",
    )


# ── Transversais ──────────────────────────────────────────────────────────────


def c29_termos_estranhos() -> None:
    for termo in ("%", "%%", "__", "_", "   ", "a", "#", "\\", "'", '"; DROP', "x" * 300, "100%"):
        corpo = busca(RoleName.SUPERADMIN, termo)
        total = sum(g["total"] for g in corpo["grupos"])
        _garante(total < 50, f"q={termo[:10]!r} trouxe {total} resultados (curinga?)")
    _garante(busca(RoleName.SUPERADMIN, "a")["grupos"] == [], "um caractere consultou")
    _garante(busca(RoleName.SUPERADMIN, "%%")["grupos"] == [], "%% casou")
    # "_" não é "qualquer caractere": "zqv_v" não encontra "zqvev".
    _garante(grupo(busca(RoleName.SUPERADMIN, "zqv_v"), "eventos") is None, "_ virou curinga")


def c30_sem_sessao() -> None:
    resp = app.test_client().get("/api/busca", query_string={"q": M_EV})
    _garante(resp.status_code == 401, f"sem sessão: {resp.status_code}")
    _garante("error" in (resp.get_json() or {}), "401 fora do envelope")


def c31_revendedor() -> None:
    resp = _cliente(RoleName.REVENDEDOR_EDUCAMANTO).get("/api/busca", query_string={"q": M_EV})
    _garante(
        resp.status_code == 200 and resp.is_json,
        f"revendedor: {resp.status_code} json={resp.is_json}",
    )
    corpo = resp.get_json()
    _garante(corpo["tipos"] == ["eventos"], f"revendedor: {corpo['tipos']}")
    _garante(estado["proximo"] in ids(corpo, "eventos"), "revendedor sem o evento")


def c32_uma_fonte_falha() -> None:
    from app.busca import fontes

    def estoura(*_a, **_k):
        raise RuntimeError("fonte quebrada de propósito")

    trocadas = tuple(
        dataclasses.replace(f, buscar=estoura) if f.tipo == "talentos" else f for f in fontes.FONTES
    )
    with mock.patch.object(fontes, "FONTES", trocadas):
        corpo = busca(RoleName.SUPERADMIN, f"{M_EV}")
        tudo = busca(RoleName.SUPERADMIN, M_TAL)
    _garante(grupo(corpo, "eventos") is not None, "os outros grupos sumiram")
    _garante(grupo(tudo, "talentos") is None, "a fonte quebrada respondeu")


def c33_mutacoes() -> None:
    """Com o portão desligado, os cenários de autorização TÊM de acusar."""
    from app.busca import acesso

    def acusa(fn: Callable[[], None]) -> bool:
        try:
            fn()
        except AssertionError:
            return True
        return False

    with mock.patch.object(acesso.Leitor, "ve_cliente", property(lambda _s: True)):
        _garante(acusa(c8_cliente_escondida), "mutação ve_cliente: o cenário 8 não acusou")
    with mock.patch.object(acesso.Leitor, "ve_cpf_do_talento", property(lambda _s: True)):
        _garante(acusa(c11_cpf_do_talento), "mutação CPF: o cenário 11 não acusou")
    original = acesso.ler_leitor
    with mock.patch.object(
        acesso, "ler_leitor", lambda user, _imp, canais: original(user, None, canais)
    ):
        _garante(acusa(c12_ver_como), "mutação Ver como: o cenário 12 não acusou")
    _cliente(RoleName.SUPERADMIN).delete("/api/auth/impersonate")


def c34_tempo() -> None:
    termos = [M_EV, "frozen", "maria", "ana silva", "11 9", "julia", "#100", "22/08", "elsa", "rua",
              "colegio", "sao paulo", "papai noel", "a b c", "98888", "buffet", "joao", "festa",
              "capa", "zz"]  # fmt: skip
    busca(RoleName.SUPERADMIN, "aquece")
    pior = 0.0
    for termo in termos:
        inicio = time.perf_counter()
        busca(RoleName.SUPERADMIN, termo)
        pior = max(pior, time.perf_counter() - inicio)
    print(f"         pior resposta: {pior * 1000:.0f} ms")
    _garante(pior < 0.3, f"pior resposta {pior * 1000:.0f} ms")


def c0_nada_gravado(antes: int) -> Callable[[], None]:
    def conferir() -> None:
        depois = _sql("SELECT count(*) FROM audit_logs")[0][0]
        _garante(depois == antes, f"audit_logs: {antes} → {depois}")

    return conferir


def main() -> int:
    print("verify_395 — Busca geral")
    if "--limpar" in sys.argv:
        _limpar()
        print("  registros de teste apagados")
        return 0
    if "--manter" in sys.argv:
        _preparar()
        print(f"  registros criados; entre com {_email(RoleName.SUPERADMIN)} (um por papel)")
        print("  apague com --limpar")
        return 0
    try:
        _preparar()
        for papel in list(ESPERADO) + ["duplo"]:
            _cliente(papel)  # logins antes da contagem: o login pode gravar log
        antes = _sql("SELECT count(*) FROM audit_logs")[0][0]
        cenario("30. sem sessão → 401 (DEVE falhar)", c30_sem_sessao)
        cenario("1. evento por título, sem acento e em maiúsculas", c1_titulo)
        cenario("2. evento por #N e por N, primeiro da resposta", c2_numero)
        cenario("3. evento por data; data não casa texto", c3_data)
        cenario("4. evento por local e por palavras em campos diferentes", c4_local_e_palavras)
        cenario("5. ordem próximo → passado → cancelado, com selo", c5_ordem)
        cenario("6. teto de 5 com total e ver todos", c6_teto)
        cenario("7. matriz papel × tipo", c7_matriz)
        cenario(
            "8. quem não vê cliente não a encontra nem a festa dela (DEVE falhar)",
            c8_cliente_escondida,
        )
        cenario("9. evento pelo título vem sem dado de cliente", c9_evento_sem_cliente)
        cenario("10. Comercial, Financeiro e Superadmin veem cliente e festa", c10_quem_ve_cliente)
        cenario("11. CPF do talento só para Casting (DEVE falhar)", c11_cpf_do_talento)
        cenario("12. Ver como Casting = Casting (DEVE falhar)", c12_ver_como)
        cenario("13. dois papéis somam", c13_dois_papeis)
        cenario("14. nenhuma linha com dinheiro, PIX ou documento", c14_sem_dinheiro_nem_documento)
        cenario("15. cliente por nome, sem acento e fora de ordem", c15_cliente_por_nome)
        cenario("16. cliente por telefone, com e sem máscara", c16_cliente_por_telefone)
        cenario("17. cliente por e-mail, empresa e documento", c17_cliente_por_email_e_documento)
        cenario("18. talento por nome, nome artístico e telefone", c18_talento)
        cenario("19. ficha de figurino; destino conforme quem edita", c19_figurino)
        cenario("20. Telas: tudo o que o menu mostra é encontrado", c20_telas_encontradas)
        cenario("21. Telas: o que o menu esconde não aparece (DEVE falhar)", c21_tela_escondida)
        cenario("22. orçamento só Comercial e Superadmin (DEVE falhar)", c22_orcamento)
        cenario("23. pré-contrato só quem vê cliente (DEVE falhar)", c23_pre_contrato)
        cenario("24. conversa só quem usa Conversas (DEVE falhar)", c24_conversa)
        cenario("25. fornecedor só Financeiro e Superadmin (DEVE falhar)", c25_fornecedor)
        cenario("26. tema e personagem do catálogo", c26_tema)
        cenario("27. usuário só Superadmin e Financeiro (DEVE falhar)", c27_usuario)
        cenario("28. pedido de figurino; revendedor fora (DEVE falhar)", c28_pedido)
        cenario("29. termos estranhos não viram curinga nem erro", c29_termos_estranhos)
        cenario("31. revendedor-só recebe JSON com Telas e Eventos", c31_revendedor)
        cenario("32. uma fonte falha, as outras respondem", c32_uma_fonte_falha)
        cenario("33. mutações: portão desligado faz 8, 11 e 12 acusarem", c33_mutacoes)
        cenario("34. tempo de resposta", c34_tempo)
        cenario("0. a busca não grava nada (audit_logs)", c0_nada_gravado(antes))
    finally:
        try:
            _limpar()
            resultados.append(("35. limpeza", True, ""))
            print("  OK     35. limpeza")
        except Exception as exc:  # noqa: BLE001
            resultados.append(("35. limpeza", False, str(exc)))
            print(f"  FALHA  35. limpeza: {exc}")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
