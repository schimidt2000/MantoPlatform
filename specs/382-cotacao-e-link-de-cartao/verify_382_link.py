"""Verificação da feature 382, Entrega 2 — link de cartão da venda.

Cenários = lista do `tasks-entrega2.md`. DEVEM falhar como recusa: 5 (valor acima do que falta → 400),
6 (evento cancelado → 409), 7 (papel sem permissão → 403) e 9 (aviso com o segredo errado → 404, nada lançado).

**Nenhuma chamada sai para a InfinitePay.** O `_post` do cliente da operadora é trocado por um dublê que guarda o
que recebeu e responde o que o cenário manda; o módulo `requests` do cliente vira um objeto que estoura se alguém
o usar. A chave de API usada é um texto inventado, só para o código enxergar "há chave". A InfiniteTag e o
segredo do aviso do espelho são guardados no início, trocados por valores do verify e devolvidos no fim por
conexão separada.

Os eventos são descartáveis (2029, sem elenco). Toda asserção de escrita lê por conexão separada. Requisições
HTTP FORA do `app_context`.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim()
    $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs/382-cotacao-e-link-de-cartao/verify_382_link.py
"""

from __future__ import annotations

import os
import sys
import traceback
import types
import uuid
from collections.abc import Callable
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName, now_sp  # noqa: E402
from app.integracoes import infinitepay_client as ipc  # noqa: E402
from app.models import CalendarEvent, PixRecebido, Role, User  # noqa: E402

PREFIX = "__v382L_"
SENHA = "verify-382-link-senha"
CHAVE_INVENTADA = "chave-inventada-do-verify-382"
TAG_DO_VERIFY = "verify-382"
SEGREDO_DO_VERIFY = "v382L-segredo-do-verify"

app = create_app()
app.config["TESTING"] = True
app.config["VIRTUAIS_AVISO_SINCRONO"] = True  # o aviso é decidido na própria requisição
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── a operadora dublada ─────────────────────────────────────────────────────────────────────────


class Operadora:
    """Dublê de `infinitepay_client._post`: guarda cada chamada e responde o que o cenário pediu."""

    def __init__(self) -> None:
        self.chamadas: list[dict] = []
        self.link = "ok"  # "ok" | "fora"
        self.consulta: dict | str = "fora"  # corpo do payment_check, ou "fora"
        self.criados = 0

    def post(
        self, url: str, payload: dict, *, travada: bool = True, api_key: str | None = None
    ) -> dict:
        self.chamadas.append(
            {"url": url, "payload": payload, "travada": travada, "api_key": api_key}
        )
        if travada:
            raise ipc.InfinitePayTravada("Pagamento travado neste ambiente (cópia de teste).")
        if url == ipc.LINKS_ENDPOINT:
            if self.link == "fora":
                raise ipc.InfinitePayIndisponivel("A operadora não respondeu a tempo.")
            self.criados += 1
            return {
                "url": f"https://checkout.infinitepay.io/{TAG_DO_VERIFY}?lenc=dubl{self.criados}"
            }
        if self.consulta == "fora":
            raise ipc.InfinitePayIndisponivel("A operadora não respondeu a tempo.")
        return dict(self.consulta)

    def links_criados(self) -> list[dict]:
        return [c for c in self.chamadas if c["url"] == ipc.LINKS_ENDPOINT and not c["travada"]]


def _proibido(*_args, **_kwargs):
    raise AssertionError("o verify tentou falar com a InfinitePay de verdade")


operadora = Operadora()
ipc._post = operadora.post
ipc.requests = types.SimpleNamespace(
    post=_proibido, Timeout=TimeoutError, RequestException=RuntimeError
)


# ── utilitários ─────────────────────────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _escreve(sql: str, **params) -> None:
    with _externo.begin() as conn:
        conn.execute(text(sql), params)


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o relatório precisa de todos os cenários
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _email(chave: str) -> str:
    return f"{PREFIX}{chave}@manto.local"


def _usuario(chave: str, *papeis: str) -> int:
    user = User(name=f"{PREFIX}{chave}", email=_email(chave), is_active=True, has_access=True)
    user.set_password(SENHA)
    for p in papeis:
        user.roles.append(Role.query.filter_by(name=p).one())
    db.session.add(user)
    db.session.commit()
    return user.id


def _cliente(chave: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
    _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
    return c


def _evento(valor: str, *, cancelado: bool = False) -> int:
    inicio = datetime(2029, 3, 10, 15, 0)
    ev = CalendarEvent(
        title=f"(R&I) {PREFIX}LINK",
        event_type="R&I",
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source="platform",
        location=f"{PREFIX}Salão",
        is_outside_sp=False,
        seller_id=estado["comercial"],
        sale_value=Decimal(valor),
        payment_method="cartao",
    )
    if cancelado:
        ev.cancelled_at = datetime.utcnow()
    db.session.add(ev)
    db.session.commit()
    return ev.id


def _links(event_id: int) -> list:
    return _no_banco(
        "SELECT id, situacao, valor, pagamento_id, pendencia, parcelas, valor_pago, receipt_url, "
        "transaction_nsu, order_nsu, criado_por_id, cancelado_por_id, repasse_pix_id, valido_ate "
        "FROM links_cartao WHERE event_id = :e ORDER BY id",
        e=event_id,
    )


def _link(link_id: int):
    return _no_banco(
        "SELECT id, situacao, valor, pagamento_id, pendencia, parcelas, valor_pago, receipt_url, "
        "transaction_nsu, order_nsu, criado_por_id, cancelado_por_id, repasse_pix_id, valido_ate "
        "FROM links_cartao WHERE id = :i",
        i=link_id,
    )[0]


def _pagamentos(event_id: int) -> list:
    return _no_banco(
        "SELECT id, amount, origem, file_path, conta_id FROM event_payments WHERE event_id = :e ORDER BY id",
        e=event_id,
    )


def _avisos(order_nsu: str) -> list:
    return _no_banco(
        "SELECT id, outcome, state, secret_ok, transaction_nsu FROM virtual_payment_notifications "
        "WHERE order_nsu = :n ORDER BY id",
        n=order_nsu,
    )


def _gerar(cli, event_id: int, valor: str, *, chave: str | None = None, confirmar: bool = False):
    return cli.post(
        f"/api/events/{event_id}/links-cartao",
        json={"valor": valor, "chave": chave or uuid.uuid4().hex, "confirmar_outro": confirmar},
    )


def _codigo(resposta) -> str | None:
    return ((resposta.get_json() or {}).get("error") or {}).get("codigo")


def _corpo_do_aviso(order_nsu: str, tx: str, centavos: int, pago: int, parcelas: int = 6) -> dict:
    return {
        "invoice_slug": f"slug-{tx}",
        "amount": centavos,
        "paid_amount": pago,
        "installments": parcelas,
        "capture_method": "credit_card",
        "transaction_nsu": tx,
        "order_nsu": order_nsu,
        "receipt_url": f"https://recibo.infinitepay.io/{tx}",
        "items": [{"quantity": 1, "price": centavos, "description": "verify"}],
    }


def _consulta_paga(centavos: int, pago: int, parcelas: int = 6) -> dict:
    return {
        "success": True,
        "paid": True,
        "amount": centavos,
        "paid_amount": pago,
        "installments": parcelas,
        "capture_method": "credit_card",
    }


def _avisar(segredo: str, corpo: dict):
    return app.test_client().post(f"/api/webhooks/infinitepay/{segredo}", json=corpo)


def _detalhe(cli, event_id: int) -> dict:
    r = cli.get(f"/api/events/{event_id}")
    _garante(r.status_code == 200, f"detalhe do evento → {r.status_code}")
    return r.get_json()


def preparar() -> None:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "e-mail sem trava neste ambiente")
        limpar()
        estado["comercial"] = _usuario("comercial", RoleName.COMERCIAL)
        estado["financeiro"] = _usuario("financeiro", RoleName.FINANCEIRO)
        estado["ensaio"] = _usuario("ensaio", RoleName.ENSAIO)
        estado["evento"] = _evento("2000.00")
        estado["cancelado"] = _evento("1000.00", cancelado=True)
    antes = _no_banco(
        "SELECT infinitepay_handle, infinitepay_webhook_token FROM site_settings WHERE id = 1"
    )
    _garante(bool(antes), "site_settings sem a linha 1")
    estado["tag_antes"], estado["segredo_antes"] = antes[0]
    _escreve(
        "UPDATE site_settings SET infinitepay_handle = :h, infinitepay_webhook_token = :t WHERE id = 1",
        h=TAG_DO_VERIFY,
        t=SEGREDO_DO_VERIFY,
    )
    contas = _no_banco("SELECT id FROM contas_recebimento WHERE banco = 'infinitepay' ORDER BY id")
    _garante(bool(contas), "espelho sem a conta InfinitePay")
    estado["conta_infinitepay"] = contas[0][0]
    estado["conta_mei"] = _no_banco(
        "SELECT id FROM contas_recebimento WHERE apelido = 'Inter MEI'"
    )[0][0]
    app.config["INFINITEPAY_API_KEY"] = CHAVE_INVENTADA
    app.config["INFINITEPAY_SUPPRESS_CALLS"] = False  # o dublê está no lugar do `_post`


def limpar() -> None:
    """Apaga tudo o que o verify criou. Roda no início (sobra de execução anterior) e no fim."""
    db.session.rollback()
    eventos = [
        linha[0]
        for linha in db.session.execute(
            text("SELECT id FROM calendar_events WHERE google_event_id LIKE :p"),
            {"p": f"{PREFIX}%"},
        )
    ]
    usuarios = [u.id for u in User.query.filter(User.email.like(f"{PREFIX}%")).all()]
    pix = [
        linha[0]
        for linha in db.session.execute(
            text("SELECT id FROM pix_recebidos WHERE message_id LIKE :p"), {"p": f"{PREFIX}%"}
        )
    ]
    for pix_id in pix:
        db.session.execute(
            text("DELETE FROM notifications WHERE entity_type = 'pix_recebido' AND entity_id = :i"),
            {"i": pix_id},
        )
        db.session.execute(
            text("DELETE FROM notifications WHERE dedupe_key LIKE :d"), {"d": f"pix.%:{pix_id}"}
        )
    for event_id in eventos:
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'link_cartao' AND entity_id IN "
                "(SELECT id FROM links_cartao WHERE event_id = :e)"
            ),
            {"e": event_id},
        )
        db.session.execute(
            text("DELETE FROM virtual_payment_notifications WHERE order_nsu LIKE :n"),
            {"n": f"venda-{event_id}-%"},
        )
        db.session.execute(text("DELETE FROM links_cartao WHERE event_id = :e"), {"e": event_id})
        db.session.execute(text("DELETE FROM event_payments WHERE event_id = :e"), {"e": event_id})
        db.session.execute(text("DELETE FROM event_logs WHERE event_id = :e"), {"e": event_id})
    db.session.execute(
        text("DELETE FROM pix_recebidos WHERE message_id LIKE :p"), {"p": f"{PREFIX}%"}
    )
    for event_id in eventos:
        db.session.execute(text("DELETE FROM calendar_events WHERE id = :e"), {"e": event_id})
    for user_id in usuarios:
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": user_id})
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


# ── história 4: gerar ───────────────────────────────────────────────────────────────────────────


def cen_01_sem_chave() -> None:
    app.config["INFINITEPAY_API_KEY"] = ""
    try:
        cli = _cliente("comercial")
        bloco = _detalhe(cli, estado["evento"]).get("links_cartao")
        _garante(bloco is not None, "o detalhe não trouxe links_cartao")
        _garante(bloco["disponivel"] is False, "sem chave e disponivel não é falso")
        _garante(bloco["pode_gerar"] is False, "sem chave e pode_gerar não é falso")
        r = _gerar(cli, estado["evento"], "800.00")
        _garante(r.status_code == 409, f"sem chave → {r.status_code}")
        _garante(_codigo(r) == "link_indisponivel", f"código {_codigo(r)}")
        _garante(not _links(estado["evento"]), "gravou link sem chave")
        _garante(not operadora.chamadas, "chamou a operadora sem chave")
    finally:
        app.config["INFINITEPAY_API_KEY"] = CHAVE_INVENTADA


def cen_02_gerar() -> None:
    cli = _cliente("comercial")
    bloco = _detalhe(cli, estado["evento"])["links_cartao"]
    _garante(bloco["disponivel"] is True and bloco["pode_gerar"] is True, f"bloco {bloco}")
    _garante(bloco["falta"] == 2000.0, f"falta {bloco['falta']}")
    estado["k1"] = uuid.uuid4().hex
    r = _gerar(cli, estado["evento"], "800.00", chave=estado["k1"])
    _garante(r.status_code == 201, f"gerar → {r.status_code} {r.get_data(as_text=True)[:200]}")
    _garante(CHAVE_INVENTADA not in r.get_data(as_text=True), "a chave de API apareceu na resposta")
    linhas = _links(estado["evento"])
    _garante(len(linhas) == 1, f"esperava 1 link, há {len(linhas)}")
    link = linhas[0]
    estado["l1"] = link.id
    _garante(link.situacao == "aguardando" and link.valor == Decimal("800.00"), f"link {link}")
    _garante(link.criado_por_id == estado["comercial"], "autor errado")
    _garante(link.order_nsu.startswith(f"venda-{estado['evento']}-"), f"order_nsu {link.order_nsu}")
    # Evento em 2029: vale 7 dias, até as 23h59.
    esperado = (now_sp() + timedelta(days=7)).replace(hour=23, minute=59, second=0, microsecond=0)
    _garante(link.valido_ate == esperado, f"validade {link.valido_ate} ≠ {esperado}")

    chamada = operadora.links_criados()[-1]
    enviado = chamada["payload"]
    _garante(chamada["api_key"] == CHAVE_INVENTADA, "a chave não foi ao cliente da operadora")
    _garante(enviado["handle"] == TAG_DO_VERIFY, f"handle {enviado['handle']}")
    _garante(enviado["items"][0]["price"] == 80000, f"centavos {enviado['items'][0]['price']}")
    _garante(enviado["order_nsu"] == link.order_nsu, "order_nsu enviado ≠ gravado")
    opcoes = enviado.get("options") or {}
    _garante(opcoes.get("assured_installments") == 0, f"assured_installments {opcoes}")
    _garante(opcoes.get("single_payment") is True, f"single_payment {opcoes}")
    _garante(str(opcoes.get("valid_until", "")).endswith("-03:00"), f"valid_until {opcoes}")
    _garante(
        enviado["webhook_url"].endswith(f"/api/webhooks/infinitepay/{SEGREDO_DO_VERIFY}"),
        "webhook_url fora do endereço da caixa de avisos",
    )
    _garante("customer" not in enviado, "dado da cliente foi à operadora")
    _garante("redirect_url" not in enviado, "redirect_url enviado sem necessidade")

    item = r.get_json()["links_cartao"]["items"][0]
    _garante(item["situacao"] == "aguardando" and item["valor"] == 800.0, f"item {item}")
    _garante(item["url"] and item["url"] in item["mensagem"], "mensagem sem o link")
    _garante(item["criado_por"] == f"{PREFIX}comercial", f"criado_por {item['criado_por']}")
    _garante(item["pode_cancelar"] is True, "pode_cancelar falso")


def cen_03_dois_toques() -> None:
    cli = _cliente("comercial")
    antes = len(operadora.links_criados())
    r = _gerar(cli, estado["evento"], "800.00", chave=estado["k1"])
    _garante(r.status_code == 200, f"segundo toque → {r.status_code}")
    _garante(len(_links(estado["evento"])) == 1, "o segundo toque criou outro link")
    _garante(len(operadora.links_criados()) == antes, "o segundo toque chamou a operadora")


def cen_04_link_aberto() -> None:
    cli = _cliente("financeiro")
    r = _gerar(cli, estado["evento"], "800.00")
    _garante(r.status_code == 409 and _codigo(r) == "link_aberto", f"{r.status_code} {_codigo(r)}")
    _garante(r.get_json()["error"]["link"]["id"] == estado["l1"], "o 409 não disse qual link")
    _garante(len(_links(estado["evento"])) == 1, "criou link sem a confirmação")

    r = _gerar(cli, estado["evento"], "800.00", confirmar=True)
    _garante(r.status_code == 201, f"com confirmação → {r.status_code}")
    linhas = _links(estado["evento"])
    _garante(len(linhas) == 2, f"esperava 2 links, há {len(linhas)}")
    antigo, novo = linhas
    _garante(antigo.situacao == "cancelado", f"o anterior ficou {antigo.situacao}")
    _garante(antigo.cancelado_por_id == estado["financeiro"], "quem cancelou não ficou gravado")
    _garante(novo.situacao == "aguardando", f"o novo ficou {novo.situacao}")
    estado["l2"] = novo.id
    estado["nsu2"] = novo.order_nsu
    itens = r.get_json()["links_cartao"]["items"]
    cancelado = next(i for i in itens if i["id"] == estado["l1"])
    _garante(cancelado["situacao"] == "cancelado" and cancelado["url"] is None, f"item {cancelado}")


def cen_05_acima_do_que_falta() -> None:
    cli = _cliente("comercial")
    for valor, trecho in (
        ("2000.01", "passa do que falta"),
        ("0", "maior que zero"),
        ("0.50", "mínimo"),
    ):
        r = _gerar(cli, estado["evento"], valor, confirmar=True)
        _garante(r.status_code == 400, f"valor {valor} → {r.status_code}")
        campo = (r.get_json()["error"].get("fields") or {}).get("valor", "")
        _garante(trecho in campo, f"valor {valor}: fields.valor = {campo!r}")
    linhas = _links(estado["evento"])
    _garante(len(linhas) == 2, "valor recusado criou link")
    _garante(linhas[1].situacao == "aguardando", "valor recusado cancelou o link aberto")


def cen_06_evento_cancelado() -> None:
    cli = _cliente("comercial")
    bloco = _detalhe(cli, estado["cancelado"])["links_cartao"]
    _garante(bloco["pode_gerar"] is False, "pode_gerar verdadeiro no cancelado")
    r = _gerar(cli, estado["cancelado"], "500.00")
    _garante(r.status_code == 409 and _codigo(r) == "cancelado", f"{r.status_code} {_codigo(r)}")
    _garante(not _links(estado["cancelado"]), "gravou link em evento cancelado")


def cen_07_sem_permissao() -> None:
    cli = _cliente("ensaio")
    r = _gerar(cli, estado["evento"], "100.00", confirmar=True)
    _garante(r.status_code == 403, f"Ensaio gera → {r.status_code}")
    r = cli.post(f"/api/links-cartao/{estado['l2']}/cancelar")
    _garante(r.status_code == 403, f"Ensaio cancela → {r.status_code}")
    r = app.test_client().post(
        f"/api/events/{estado['evento']}/links-cartao", json={"valor": "100.00"}
    )
    _garante(r.status_code == 401, f"sem sessão → {r.status_code}")
    _garante(_link(estado["l2"]).situacao == "aguardando", "a recusa mexeu no link")
    _garante(len(_links(estado["evento"])) == 2, "a recusa criou link")


def cen_08_operadora_fora_e_trava() -> None:
    cli = _cliente("comercial")
    operadora.link = "fora"
    try:
        r = _gerar(cli, estado["evento"], "800.00", confirmar=True)
    finally:
        operadora.link = "ok"
    _garante(r.status_code == 503, f"operadora fora → {r.status_code}")
    _garante(_codigo(r) == "operadora_indisponivel", f"código {_codigo(r)}")
    _garante(len(_links(estado["evento"])) == 2, "operadora fora e gravou link")
    _garante(
        _link(estado["l2"]).situacao == "aguardando", "operadora fora e cancelou o link aberto"
    )

    criados = len(operadora.links_criados())
    app.config["INFINITEPAY_SUPPRESS_CALLS"] = True
    try:
        r = _gerar(cli, estado["evento"], "800.00", confirmar=True)
    finally:
        app.config["INFINITEPAY_SUPPRESS_CALLS"] = False
    _garante(r.status_code == 503 and _codigo(r) == "travado", f"{r.status_code} {_codigo(r)}")
    _garante(len(operadora.links_criados()) == criados, "travado e a chamada saiu")
    _garante(len(_links(estado["evento"])) == 2, "travado e gravou link")


# ── história 5: o pagamento entra sozinho ───────────────────────────────────────────────────────


def cen_09_segredo_errado() -> None:
    operadora.consulta = _consulta_paga(80000, 88566)
    corpo = _corpo_do_aviso(estado["nsu2"], f"{PREFIX}tx-forjado", 80000, 88566)
    r = _avisar("segredo-errado", corpo)
    _garante(r.status_code == 404, f"segredo errado → {r.status_code}")
    _garante(not _pagamentos(estado["evento"]), "aviso forjado lançou pagamento")
    _garante(_link(estado["l2"]).situacao == "aguardando", "aviso forjado mudou o link")
    avisos = _avisos(estado["nsu2"])
    _garante(len(avisos) == 1 and avisos[0].secret_ok is False, f"registro do forjado: {avisos}")
    _garante(avisos[0].transaction_nsu is None, "o forjado ocupou o transaction_nsu")


def cen_10_aviso_verdadeiro() -> None:
    operadora.consulta = _consulta_paga(80000, 88566)
    estado["tx2"] = f"{PREFIX}tx-2"
    corpo = _corpo_do_aviso(estado["nsu2"], estado["tx2"], 80000, 88566)
    r = _avisar(SEGREDO_DO_VERIFY, corpo)
    _garante(r.status_code == 200, f"aviso → {r.status_code}")

    pagamentos = _pagamentos(estado["evento"])
    _garante(len(pagamentos) == 1, f"esperava 1 lançamento, há {len(pagamentos)}")
    pagamento = pagamentos[0]
    _garante(
        pagamento.amount == Decimal("800.00"), f"lançou {pagamento.amount}, não o valor do link"
    )
    _garante(pagamento.origem == "link_cartao" and pagamento.file_path is None, f"{pagamento}")
    _garante(pagamento.conta_id == estado["conta_infinitepay"], f"conta {pagamento.conta_id}")

    link = _link(estado["l2"])
    _garante(link.situacao == "pago" and link.pagamento_id == pagamento.id, f"link {link}")
    _garante(link.parcelas == 6 and link.valor_pago == Decimal("885.66"), f"link {link}")
    _garante(link.transaction_nsu == estado["tx2"], "transaction_nsu não gravado")
    _garante(link.receipt_url == corpo["receipt_url"], "recibo não gravado")
    _garante(link.pendencia is None, f"pendência {link.pendencia}")

    aviso = [a for a in _avisos(estado["nsu2"]) if a.transaction_nsu == estado["tx2"]][0]
    _garante(aviso.outcome == "efetivado" and aviso.state == "decidido", f"aviso {aviso}")

    cli = _cliente("comercial")
    detalhe = _detalhe(cli, estado["evento"])
    _garante(detalhe["cobranca"]["outstanding"] == 1200.0, f"falta {detalhe['cobranca']}")
    item = next(i for i in detalhe["pagamentos"]["items"] if i["id"] == pagamento.id)
    _garante(item["origem"] == "link_cartao" and item["file_path"] is None, f"item {item}")
    _garante(item["link_cartao"]["parcelas"] == 6, f"item {item}")
    _garante(item["link_cartao"]["recibo_url"] == corpo["receipt_url"], f"item {item}")
    pago = next(i for i in detalhe["links_cartao"]["items"] if i["id"] == estado["l2"])
    _garante(pago["situacao"] == "pago" and pago["url"] is None, f"item do link {pago}")
    _garante(pago["pode_cancelar"] is False, "link pago ainda cancelável")

    sino = _no_banco(
        "SELECT u.email FROM notifications n JOIN users u ON u.id = n.user_id "
        "WHERE n.kind = 'cartao.link_pago' AND n.entity_id = :l AND u.email LIKE :p",
        l=estado["l2"],
        p=f"{PREFIX}%",
    )
    emails = {linha[0] for linha in sino}
    _garante(_email("comercial") in emails, "a Comercial não foi avisada")
    _garante(_email("financeiro") in emails, "o Financeiro não foi avisado")
    _garante(_email("ensaio") not in emails, "o Ensaio foi avisado")

    r = cli.post(f"/api/links-cartao/{estado['l2']}/cancelar")
    _garante(
        r.status_code == 409 and _codigo(r) == "estado_mudou", f"cancelar pago → {r.status_code}"
    )


def cen_11_aviso_repetido() -> None:
    corpo = _corpo_do_aviso(estado["nsu2"], estado["tx2"], 80000, 88566)
    r = _avisar(SEGREDO_DO_VERIFY, corpo)
    _garante(r.status_code == 200, f"aviso repetido → {r.status_code}")
    _garante(len(_pagamentos(estado["evento"])) == 1, "o aviso repetido lançou de novo")
    # A trava do banco, sem a fila na frente: a efetivação chamada outra vez não lança.
    with app.app_context():
        from app.financeiro import link_cartao_ops

        consulta = ipc.consultar_pagamento(
            handle=TAG_DO_VERIFY, order_nsu=estado["nsu2"], travada=False, api_key=CHAVE_INVENTADA
        )
        desfecho = link_cartao_ops.efetivar(
            estado["l2"],
            consulta,
            {"transaction_nsu": estado["tx2"], "invoice_slug": "x", "receipt_url": "x"},
        )
        db.session.remove()
    _garante(desfecho == "duplicado", f"segunda efetivação → {desfecho}")
    _garante(len(_pagamentos(estado["evento"])) == 1, "a segunda efetivação lançou de novo")


def cen_12_nao_sei_e_nao_pago() -> None:
    cli = _cliente("comercial")
    r = _gerar(cli, estado["evento"], "300.00")
    _garante(r.status_code == 201, f"gerar o terceiro → {r.status_code}")
    link = _links(estado["evento"])[-1]
    estado["l3"], estado["nsu3"] = link.id, link.order_nsu
    estado["tx3"] = f"{PREFIX}tx-3"

    operadora.consulta = "fora"
    r = _avisar(SEGREDO_DO_VERIFY, _corpo_do_aviso(estado["nsu3"], estado["tx3"], 30000, 33210))
    _garante(r.status_code == 200, f"aviso → {r.status_code}")
    aviso = _avisos(estado["nsu3"])[0]
    estado["aviso3"] = aviso.id
    _garante(aviso.outcome == "retido" and aviso.state == "pendente", f"não sei: {aviso}")
    _garante(len(_pagamentos(estado["evento"])) == 1, "não sei e lançou")
    _garante(_link(estado["l3"]).situacao == "aguardando", "não sei e mudou o link")

    operadora.consulta = {"success": True, "paid": False, "amount": 30000, "paid_amount": 0}
    with app.app_context():
        from app.marketing import virtuais_ops

        desfecho = virtuais_ops.processar_aviso(estado["aviso3"])
        db.session.remove()
    _garante(desfecho == "pendente_prova", f"não pago → {desfecho}")
    aviso = _avisos(estado["nsu3"])[0]
    _garante(aviso.state == "pendente", f"não pago fechou o aviso: {aviso}")
    _garante(len(_pagamentos(estado["evento"])) == 1, "não pago e lançou")


def cen_13_valor_menor() -> None:
    operadora.consulta = _consulta_paga(30000, 25000)
    with app.app_context():
        from app.marketing import virtuais_ops

        desfecho = virtuais_ops.processar_aviso(estado["aviso3"])
        db.session.remove()
    _garante(desfecho == "divergente", f"valor menor → {desfecho}")
    _garante(len(_pagamentos(estado["evento"])) == 1, "valor menor e lançou")
    link = _link(estado["l3"])
    _garante(link.situacao == "aguardando" and link.transaction_nsu is None, f"link {link}")
    sino = _no_banco(
        "SELECT 1 FROM notifications n JOIN users u ON u.id = n.user_id WHERE n.kind = "
        "'cartao.link_a_conferir' AND n.entity_id = :l AND u.email = :e",
        l=estado["l3"],
        e=_email("financeiro"),
    )
    _garante(bool(sino), "o Financeiro não foi avisado do valor divergente")


def cen_14_pago_depois_de_cancelado() -> None:
    cli = _cliente("comercial")
    r = cli.post(f"/api/links-cartao/{estado['l3']}/cancelar")
    _garante(r.status_code == 200, f"cancelar → {r.status_code}")
    _garante(_link(estado["l3"]).situacao == "cancelado", "o link não ficou cancelado")
    _garante(_link(estado["l3"]).cancelado_por_id == estado["comercial"], "quem cancelou?")

    operadora.consulta = _consulta_paga(30000, 33210, parcelas=3)
    tx = f"{PREFIX}tx-4"
    r = _avisar(SEGREDO_DO_VERIFY, _corpo_do_aviso(estado["nsu3"], tx, 30000, 33210, parcelas=3))
    _garante(r.status_code == 200, f"aviso → {r.status_code}")
    pagamentos = _pagamentos(estado["evento"])
    _garante(len(pagamentos) == 2, f"esperava 2 lançamentos, há {len(pagamentos)}")
    _garante(pagamentos[1].amount == Decimal("300.00"), f"lançou {pagamentos[1].amount}")
    link = _link(estado["l3"])
    _garante(link.situacao == "pago" and link.pagamento_id == pagamentos[1].id, f"link {link}")
    _garante(link.pendencia == "pago_apos_cancelar", f"pendência {link.pendencia}")
    detalhe = _detalhe(cli, estado["evento"])
    _garante(detalhe["cobranca"]["outstanding"] == 900.0, f"falta {detalhe['cobranca']}")


# ── história 6: o repasse ───────────────────────────────────────────────────────────────────────


def _repasse(sufixo: str, valor: str) -> int:
    from app.financeiro import pix_ops

    pix = PixRecebido(
        origem="email_inter",
        message_id=f"{PREFIX}repasse-{sufixo}",
        tipo="pix",
        conta_id=estado["conta_mei"],
        titular_lido="JOAO",
        valor=Decimal(valor),
        pagador_nome="PRIME DREAMS LTDA",
        pagador_norm=pix_ops.normalizar_nome("PRIME DREAMS LTDA"),
        recebido_em=now_sp(),
        autenticado=True,
    )
    db.session.add(pix)
    db.session.flush()
    vendas = [v for v in pix_ops.vendas_abertas() if v.principal.id == estado["evento"]]
    _garante(len(vendas) == 1, "a venda do verify não está entre as abertas")
    pix_ops.vincular(pix, vendas=vendas)
    db.session.commit()
    return pix.id


def cen_15_repasse() -> None:
    # O link de R$ 800,00 em 6x rende à Manto de 800,00 a 800,06: o repasse de 800,03 é dele.
    with app.app_context():
        primeiro = _repasse("1", "800.03")
        db.session.remove()
    pix = _no_banco(
        "SELECT estado, candidatos, motivo FROM pix_recebidos WHERE id = :i", i=primeiro
    )[0]
    _garante(pix.estado == "conta_propria", f"repasse do link ficou {pix.estado}")
    _garante(pix.candidatos == [{"links_cartao": [estado["l2"]]}], f"candidatos {pix.candidatos}")
    _garante(_link(estado["l2"]).repasse_pix_id == primeiro, "o link não guardou o repasse")
    _garante(len(_pagamentos(estado["evento"])) == 2, "o repasse lançou pagamento")

    # Mesmo valor de novo: o link já explicou um repasse. Volta o caminho de antes (sugere a venda).
    with app.app_context():
        segundo = _repasse("2", "800.03")
        db.session.remove()
    pix = _no_banco("SELECT estado, candidatos FROM pix_recebidos WHERE id = :i", i=segundo)[0]
    _garante(pix.estado == "para_conferir", f"sem link livre, o repasse ficou {pix.estado}")
    sugeridos = {i for c in pix.candidatos or [] for i in c.get("event_ids", [])}
    _garante(estado["evento"] in sugeridos, f"a venda não foi sugerida: {pix.candidatos}")


# ── limpeza ─────────────────────────────────────────────────────────────────────────────────────


def cen_16_limpeza() -> None:
    if "segredo_antes" in estado:
        _escreve(
            "UPDATE site_settings SET infinitepay_handle = :h, infinitepay_webhook_token = :t WHERE id = 1",
            h=estado["tag_antes"],
            t=estado["segredo_antes"],
        )
    with app.app_context():
        limpar()
    _garante(
        not _no_banco("SELECT 1 FROM users WHERE email LIKE :p", p=f"{PREFIX}%"), "sobrou usuário"
    )
    _garante(
        not _no_banco(
            "SELECT 1 FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
        ),
        "sobrou evento",
    )
    _garante(
        not _no_banco("SELECT 1 FROM pix_recebidos WHERE message_id LIKE :p", p=f"{PREFIX}%"),
        "sobrou PIX",
    )
    if "segredo_antes" in estado:
        agora = _no_banco(
            "SELECT infinitepay_handle, infinitepay_webhook_token FROM site_settings WHERE id = 1"
        )[0]
        _garante(
            tuple(agora) == (estado["tag_antes"], estado["segredo_antes"]),
            "InfiniteTag ou segredo do aviso diferentes dos de antes",
        )


def main() -> int:
    print("Feature 382 (Entrega 2) — link de cartão da venda")
    passos = [
        ("1. sem chave de API: bloco indisponível e 409 link_indisponivel", cen_01_sem_chave),
        ("2. gerar: link aguardando; taxa da cliente, um pagamento, validade", cen_02_gerar),
        ("3. dois toques com a mesma chave: um link só", cen_03_dois_toques),
        ("4. link aberto: 409; com confirmação, cancela o anterior", cen_04_link_aberto),
        (
            "5. valor acima do que falta, zero, abaixo do mínimo (DEVE falhar: 400)",
            cen_05_acima_do_que_falta,
        ),
        ("6. evento cancelado (DEVE falhar: 409)", cen_06_evento_cancelado),
        ("7. Ensaio e sem sessão (DEVE falhar: 403 e 401)", cen_07_sem_permissao),
        (
            "8. operadora fora: 503 e nada gravado; trava: nenhuma chamada",
            cen_08_operadora_fora_e_trava,
        ),
        ("9. aviso com o segredo errado (DEVE falhar: 404, nada lançado)", cen_09_segredo_errado),
        ("10. aviso verdadeiro: lança o valor do link, link pago, sino", cen_10_aviso_verdadeiro),
        ("11. aviso repetido e efetivação repetida: um lançamento só", cen_11_aviso_repetido),
        ("12. reconsulta 'não sei' retém; 'não pago' volta à fila", cen_12_nao_sei_e_nao_pago),
        ("13. valor pago menor que o do link: divergente, nada lançado", cen_13_valor_menor),
        (
            "14. link cancelado que é pago: lança e marca a pendência",
            cen_14_pago_depois_de_cancelado,
        ),
        ("15. repasse do link vira conta própria; sem link livre, sugere a venda", cen_15_repasse),
    ]
    try:
        preparar()
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        cenario("16. limpeza", cen_16_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
