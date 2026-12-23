"""Verificação da 397 — ISS retido no comprovante: a venda fecha quando a cliente recolhe o imposto.

Cenários (os da spec):

 1. Venda simples, sem retenção: saldo, cobrança, "a receber", situação e DRE pela conta de sempre;
    o payload traz ISS retido zero.
 2. Inserir comprovante com ISS retido (Comercial): grava (conexão separada), quita a venda, tira-a
    das cobranças da Home, mostra o ISS retido no detalhe e cita-o no histórico.
 3. Recebido + ISS retido abaixo da venda: CONTINUA em aberto, com o saldo já descontado.
                                                                          (DEVE falhar: não quita)
 4. Venda em grupo: o comprovante com ISS retido num outro dia quita a venda do principal.
 5. Superadmin corrige o comprovante: informa, altera e retira; corrigir só o valor não mexe no ISS
    retido.
 6. Quem não pode e valor inválido: Comercial corrigindo → 403; negativo, texto, acima de 5% da
    venda (somando a venda), venda sem valor, cortesia e cancelado → 400 no campo.    (DEVE falhar)
 7. Venda com parcelas: a parcela paga com retenção fica coberta; o vencimento passa à próxima.
 8. Painel Financeiro e Dashboard Comercial: "a receber" cai o ISS retido; situação "Pago total";
    receita cheia; ISS retido do período na DRE; imposto só sobe na venda sem nota.
 9. Anexar o comprovante a um PIX que já entrou: o ISS retido digitado junto vai para o mesmo
    pagamento (não nasce outro) e quita a venda; acima do teto → 400 e nada é gravado. (DEVE falhar)
10. Limpeza.

Escreve só em eventos e usuários descartáveis (prefixo `__v397_`), em meses isolados de 2051.
Requisições FORA do `app_context`; toda escrita é conferida por conexão separada.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\397-iss-retido-no-comprovante\\verify_397.py
"""

from __future__ import annotations

import io
import os
import sys
import traceback
import uuid
from collections.abc import Callable
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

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
from app.constants import EVENT_PAYMENT_ORIGEM_PIX, RoleName  # noqa: E402
from app.models import (  # noqa: E402
    CalendarEvent,
    EventInstallment,
    EventPayment,
    Role,
    User,
)

PREFIX = "__v397_"
SENHA = "verify-397-senha"
DSN = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")
PDF = b"%PDF-1.4\n1 0 obj<<>>endobj\ntrailer<<>>\n%%EOF\n"

# Meses isolados: o da conta "de sempre" (sem retenção nenhuma) e o das retenções.
MES_LIMPO = (date(2051, 5, 1), date(2051, 5, 31))
MES_RETENCAO = (date(2051, 3, 1), date(2051, 3, 31))
MES_CANCELADO = datetime(2051, 7, 1, 12)

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {"eventos": {}, "pagamentos": {}}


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


def _reais(valor) -> Decimal:
    return Decimal(str(valor or 0)).quantize(Decimal("0.01"))


def _igual(obtido, esperado, msg: str) -> None:
    _garante(_reais(obtido) == _reais(esperado), f"{msg}: veio {obtido}, esperado {esperado}")


def _sql(consulta: str, *args):
    # Conexão separada: o autoflush da sessão do app esconderia falta de commit.
    with psycopg.connect(DSN, autocommit=True) as conn:
        cur = conn.execute(consulta, args)
        return cur.fetchall() if cur.description else None


def _pagamento_no_banco(pagamento_id: int) -> tuple[Decimal, Decimal | None]:
    linha = _sql("SELECT amount, iss_retido FROM event_payments WHERE id = %s", pagamento_id)
    _garante(bool(linha), f"comprovante {pagamento_id} não está no banco")
    return linha[0]


# ── preparo ────────────────────────────────────────────────────────────────────────────────────
def _limpar() -> None:
    """Apaga tudo o que tem o prefixo: arquivos, eventos (satélites antes) e usuários."""
    from app.calendar.routes import _clear_event_side_tables
    from app.storage import delete_file

    with app.app_context():
        eventos = (
            CalendarEvent.query.filter(CalendarEvent.google_event_id.like(f"{PREFIX}%"))
            .order_by(CalendarEvent.group_leader_id.is_(None), CalendarEvent.id)
            .all()
        )
        for evento in eventos:
            for pagamento in EventPayment.query.filter_by(event_id=evento.id).all():
                if pagamento.file_path and PREFIX not in pagamento.file_path:
                    delete_file(pagamento.file_path)
            EventInstallment.query.filter_by(event_id=evento.id).delete()
            _clear_event_side_tables(evento.id)
            db.session.delete(evento)
            db.session.flush()
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _evento(
    rotulo: str,
    dia: date,
    *,
    venda: str | None,
    nota: bool = False,
    cortesia: bool = False,
    principal: str | None = None,
    cancelado: bool = False,
) -> int:
    """Evento de dinheiro pelo ORM, num mês isolado. Sem elenco (o sync apagaria vaga inventada)."""
    inicio = datetime.combine(dia, datetime.min.time()).replace(hour=19)
    with app.app_context():
        ev = CalendarEvent(
            title=f"(CORP) {PREFIX}{rotulo.upper()}",
            event_type="CORP",
            start_at=inicio,
            end_at=inicio + timedelta(hours=3),
            google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
            source="platform",
            location=f"{PREFIX}Shopping",
            is_outside_sp=False,
            sale_value=Decimal(venda) if venda is not None else None,
            with_invoice=nota,
            is_cortesia_permuta=cortesia,
            group_leader_id=estado["eventos"][principal] if principal else None,
            cancelled_at=MES_CANCELADO if cancelado else None,
        )
        db.session.add(ev)
        db.session.commit()
        estado["eventos"][rotulo] = ev.id
        return ev.id


def _comprovante(rotulo: str, evento: str, valor: str, *, pix: bool = False) -> int:
    """Comprovante semeado sem ISS retido (o que já existe em produção).

    Com `pix=True`, o pagamento que o aviso do banco criou: sem arquivo, à espera do comprovante.
    """
    with app.app_context():
        p = EventPayment(
            event_id=estado["eventos"][evento],
            file_path=None if pix else f"{PREFIX}{rotulo}.pdf",
            amount=Decimal(valor),
            **({"origem": EVENT_PAYMENT_ORIGEM_PIX} if pix else {}),
        )
        db.session.add(p)
        db.session.commit()
        estado["pagamentos"][rotulo] = p.id
        return p.id


def _preparar() -> None:
    _limpar()
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "o e-mail não está travado")
        for comeco, fim in (MES_LIMPO, MES_RETENCAO):
            alheios = CalendarEvent.query.filter(
                CalendarEvent.start_at >= datetime.combine(comeco, datetime.min.time()),
                CalendarEvent.start_at <= datetime.combine(fim, datetime.max.time()),
            ).count()
            _garante(alheios == 0, f"o mês {comeco:%m/%Y} não está vazio no espelho ({alheios})")
        for apelido, papel in (("sa", RoleName.SUPERADMIN), ("com", RoleName.COMERCIAL)):
            user = User(
                name=f"{PREFIX}{apelido}",
                email=f"{PREFIX}{apelido}@manto.local",
                is_active=True,
                has_access=True,
                must_change_password=False,
            )
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        db.session.commit()

    limpo, ret = MES_LIMPO[0], MES_RETENCAO[0]
    _evento("simples", limpo.replace(day=10), venda="10000.00", nota=True)
    _comprovante("simples", "simples", "4000.00")

    _evento("ret", ret.replace(day=5), venda="46640.00", nota=True)
    _evento("aberto", ret.replace(day=6), venda="150000.00", nota=True)
    _comprovante("aberto1", "aberto", "30000.00")
    _evento("grupo_p", ret.replace(day=7), venda="44800.00")
    _evento("grupo_s", ret.replace(day=8), venda=None, principal="grupo_p")
    _evento("cor", ret.replace(day=9), venda="10000.00")
    _comprovante("cor1", "cor", "9750.00")
    _comprovante("cor2", "cor", "1.00")
    _evento("parc", ret.replace(day=25), venda="20000.00")
    _comprovante("parc1", "parc", "9750.00")
    with app.app_context():
        for dia, valor in ((ret.replace(day=10), "10000.00"), (ret.replace(day=20), "10000.00")):
            db.session.add(
                EventInstallment(
                    event_id=estado["eventos"]["parc"], due_date=dia, amount=Decimal(valor)
                )
            )
        db.session.commit()
    _evento("fin_nota", ret.replace(day=12), venda="46640.00", nota=True)
    _comprovante("fin_nota", "fin_nota", "45474.00")
    _evento("fin_sem", ret.replace(day=13), venda="27000.00", nota=False)
    _comprovante("fin_sem", "fin_sem", "26325.00")
    _evento("sem_valor", ret.replace(day=14), venda=None)
    _evento("cortesia", ret.replace(day=15), venda="1000.00", cortesia=True)
    _evento("cancelado", ret.replace(day=16), venda="5000.00", cancelado=True)
    _evento("pix", ret.replace(day=17), venda="10000.00")
    _comprovante("pix1", "pix", "9750.00", pix=True)
    _evento("pix_teto", ret.replace(day=18), venda="10000.00")
    _comprovante("pix2", "pix_teto", "9000.00", pix=True)


# ── chamadas ───────────────────────────────────────────────────────────────────────────────────
def _cliente(apelido: str):
    client = app.test_client()
    resp = client.post(
        "/api/auth/login", json={"email": f"{PREFIX}{apelido}@manto.local", "password": SENHA}
    )
    _garante(resp.status_code == 200, f"login {apelido}: {resp.status_code}")
    return client


def _inserir(apelido: str, evento: str, valor: str, iss: str | None = None):
    dados = {"amount": valor, "file": (io.BytesIO(PDF), "comprovante.pdf"), "forcar_novo": "1"}
    if iss is not None:
        dados["iss_retido"] = iss
    return _cliente(apelido).post(
        f"/api/events/{estado['eventos'][evento]}/payments",
        data=dados,
        content_type="multipart/form-data",
    )


def _anexar(apelido: str, evento: str, pagamento: str, valor: str, iss: str | None = None):
    """O "Sim, anexar" da tela: o arquivo vai para o pagamento de PIX que já existe."""
    dados = {
        "amount": valor,
        "file": (io.BytesIO(PDF), "comprovante.pdf"),
        "anexar_a": str(estado["pagamentos"][pagamento]),
    }
    if iss is not None:
        dados["iss_retido"] = iss
    return _cliente(apelido).post(
        f"/api/events/{estado['eventos'][evento]}/payments",
        data=dados,
        content_type="multipart/form-data",
    )


def _corrigir(apelido: str, pagamento: str, corpo: dict):
    return _cliente(apelido).patch(f"/api/payments/{estado['pagamentos'][pagamento]}", json=corpo)


def _detalhe(evento: str) -> dict:
    resp = _cliente("sa").get(f"/api/events/{estado['eventos'][evento]}")
    _garante(resp.status_code == 200, f"GET evento {evento}: {resp.status_code}")
    return resp.get_json()


def _achar(obj, chave: str):
    """Primeira ocorrência da chave em qualquer profundidade do payload."""
    if isinstance(obj, dict):
        if chave in obj:
            return obj[chave]
        for valor in obj.values():
            achado = _achar(valor, chave)
            if achado is not None:
                return achado
    return None


def _home() -> tuple[dict[int, dict], dict]:
    resp = _cliente("sa").get("/api/dashboard")
    _garante(resp.status_code == 200, f"GET dashboard: {resp.status_code}")
    corpo = resp.get_json()
    linhas = _achar(corpo, "pending_payments")
    _garante(isinstance(linhas, list), "a Home não devolveu as cobranças")
    return {linha["event_id"]: linha for linha in linhas}, _achar(corpo, "cobrancas_resumo")


def _painel(mes: tuple[date, date]) -> dict:
    resp = _cliente("sa").get(
        f"/api/financeiro/dashboard?period=custom&start={mes[0].isoformat()}&end={mes[1].isoformat()}"
    )
    _garante(resp.status_code == 200, f"GET financeiro: {resp.status_code}")
    return resp.get_json()


def _situacao(painel: dict, evento: str) -> str:
    linha = next(e for e in painel["eventos"] if e["event_id"] == estado["eventos"][evento])
    return linha["status"]


def _campo_recusado(resp, rotulo: str) -> None:
    corpo = resp.get_json(silent=True) or {}
    campos = (corpo.get("error") or {}).get("fields") or {}
    _garante(resp.status_code == 400, f"{rotulo}: veio {resp.status_code}, esperado 400")
    _garante("iss_retido" in campos, f"{rotulo}: a recusa não aponta o campo ({corpo})")


# ── cenários ───────────────────────────────────────────────────────────────────────────────────
def c1_venda_simples() -> None:
    detalhe = _detalhe("simples")
    cobranca = detalhe["cobranca"]
    _igual(cobranca["outstanding"], "6000.00", "falta da venda simples")
    _igual(cobranca["recebido"], "4000.00", "recebido da venda simples")
    _igual(cobranca["iss_retido"], "0", "ISS retido da venda simples")
    _garante(cobranca["quitado"] is False, "venda simples apareceu quitada")
    item = detalhe["pagamentos"]["items"][0]
    _garante(item["iss_retido"] is None, f"comprovante sem retenção trouxe {item['iss_retido']}")
    _igual(detalhe["pagamentos"]["iss_retido_total"], "0", "total de ISS retido do evento")

    linhas, _resumo = _home()
    linha = linhas.get(estado["eventos"]["simples"])
    _garante(linha is not None, "a venda simples com saldo sumiu das cobranças")
    _igual(linha["saldo"], "6000.00", "saldo na Home")
    _igual(linha["received"], "4000.00", "recebido na Home")
    _igual(linha["iss_retido"], "0", "ISS retido na Home")

    painel = _painel(MES_LIMPO)
    dre = painel["dre"]["total"]
    aliquota = Decimal(str(painel["kpis"]["tax_rate"]))
    _igual(dre["receita_bruta"], "10000.00", "receita do mês sem retenção")
    _igual(dre["impostos"], Decimal("10000") * aliquota / 100, "imposto do mês sem retenção")
    _igual(dre["iss_retido"], "0", "ISS retido do mês sem retenção")
    _igual(painel["paineis"]["a_receber_clientes"], "6000.00", "a receber do mês sem retenção")
    _garante(_situacao(painel, "simples") == "parcial", "situação da venda simples")


def c2_inserir_com_iss() -> None:
    evento_id = estado["eventos"]["ret"]
    antes, _ = _home()
    _garante(evento_id in antes, "a venda ainda sem pagamento deveria estar nas cobranças")
    _igual(antes[evento_id]["saldo"], "46640.00", "saldo antes do comprovante")

    resp = _inserir("com", "ret", "45474.00", "1166.00")
    _garante(
        resp.status_code == 201, f"POST {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    banco = _sql("SELECT id, amount, iss_retido FROM event_payments WHERE event_id = %s", evento_id)
    _garante(len(banco) == 1, f"comprovantes no banco: {banco}")
    estado["pagamentos"]["ret"] = banco[0][0]
    _igual(banco[0][1], "45474.00", "valor gravado")
    _igual(banco[0][2], "1166.00", "ISS retido gravado")

    detalhe = _detalhe("ret")
    cobranca = detalhe["cobranca"]
    _garante(cobranca["quitado"] is True, f"a venda não quitou: {cobranca}")
    _igual(cobranca["outstanding"], "0", "falta depois do ISS retido")
    _igual(cobranca["recebido"], "45474.00", "o recebido tem de continuar sendo o dinheiro")
    _igual(cobranca["iss_retido"], "1166.00", "ISS retido da venda")
    _garante(cobranca["enabled"] is False, "a mensagem de cobrança continua liberada")
    _igual(detalhe["pagamentos"]["items"][0]["iss_retido"], "1166.00", "ISS retido no comprovante")
    _igual(detalhe["pagamentos"]["received_total"], "45474.00", "total recebido do evento")

    depois, _ = _home()
    _garante(evento_id not in depois, "a venda quitada pela retenção continua nas cobranças")
    logs = _sql("SELECT message FROM event_logs WHERE event_id = %s", evento_id)
    _garante(
        any("ISS retido" in (m[0] or "") for m in logs),
        f"o histórico não cita o ISS retido: {logs}",
    )


def c3_continua_em_aberto() -> None:
    evento_id = estado["eventos"]["aberto"]
    resp = _inserir("com", "aberto", "38250.00", "1750.00")
    _garante(
        resp.status_code == 201, f"POST {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    cobranca = _detalhe("aberto")["cobranca"]
    _garante(cobranca["quitado"] is False, "QUITOU uma venda que ainda deve R$ 80.000,00")
    _igual(cobranca["outstanding"], "80000.00", "falta (150.000 − 68.250 − 1.750)")
    _igual(cobranca["recebido"], "68250.00", "recebido")
    linhas, _ = _home()
    linha = linhas.get(evento_id)
    _garante(linha is not None, "a venda com saldo de verdade SAIU das cobranças")
    _igual(linha["saldo"], "80000.00", "saldo na Home")
    _igual(linha["iss_retido"], "1750.00", "ISS retido na Home")
    _igual(linha["received"], "68250.00", "recebido na Home")


def c4_grupo() -> None:
    principal = estado["eventos"]["grupo_p"]
    antes, _ = _home()
    _garante(principal in antes, "o grupo sem pagamento deveria estar nas cobranças")
    resp = _inserir("com", "grupo_s", "43680.00", "1120.00")
    _garante(
        resp.status_code == 201, f"POST {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    for rotulo in ("grupo_p", "grupo_s"):
        cobranca = _detalhe(rotulo)["cobranca"]
        _garante(cobranca["quitado"] is True, f"{rotulo}: o grupo não quitou ({cobranca})")
        _igual(cobranca["iss_retido"], "1120.00", f"{rotulo}: ISS retido da venda")
        _igual(cobranca["recebido"], "43680.00", f"{rotulo}: recebido da venda")
        _igual(cobranca["outstanding"], "0", f"{rotulo}: falta")
    depois, _ = _home()
    _garante(principal not in depois, "o grupo quitado pela retenção continua nas cobranças")


def c5_superadmin_corrige() -> None:
    pid = estado["pagamentos"]["cor1"]

    resp = _corrigir("sa", "cor1", {"iss_retido": 249})
    _garante(
        resp.status_code == 200, f"informar: {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    valor, iss = _pagamento_no_banco(pid)
    _igual(valor, "9750.00", "informar o ISS retido mexeu no valor")
    _igual(iss, "249.00", "ISS retido informado")
    _garante(_detalhe("cor")["cobranca"]["quitado"] is True, "9.751 + 249 = 10.000 não quitou")

    resp = _corrigir("sa", "cor1", {"iss_retido": "200.00"})
    _garante(resp.status_code == 200, f"alterar: {resp.status_code}")
    _igual(_pagamento_no_banco(pid)[1], "200.00", "ISS retido alterado")
    _igual(
        _detalhe("cor")["cobranca"]["outstanding"], "49.00", "falta depois de baixar o ISS retido"
    )

    # A tela antiga (bundle em cache) manda só o valor: o ISS retido gravado não pode se perder.
    resp = _corrigir("sa", "cor1", {"amount": 9799})
    _garante(resp.status_code == 200, f"corrigir só o valor: {resp.status_code}")
    valor, iss = _pagamento_no_banco(pid)
    _igual(valor, "9799.00", "valor corrigido")
    _igual(iss, "200.00", "corrigir só o valor apagou o ISS retido")

    resp = _corrigir("sa", "cor1", {"iss_retido": None})
    _garante(resp.status_code == 200, f"retirar: {resp.status_code}")
    _garante(_pagamento_no_banco(pid)[1] is None, "retirar não deixou a coluna vazia")
    cobranca = _detalhe("cor")["cobranca"]
    _garante(cobranca["quitado"] is False, "sem o ISS retido a venda deveria reabrir")
    _igual(cobranca["outstanding"], "200.00", "falta depois de retirar")

    resp = _corrigir("sa", "cor1", {"amount": "9750.00", "iss_retido": "0"})
    _garante(resp.status_code == 200, f"zero: {resp.status_code}")
    valor, iss = _pagamento_no_banco(pid)
    _igual(valor, "9750.00", "valor")
    _garante(iss is None, "zero tem de gravar vazio, não 0,00")

    resp = _corrigir("sa", "cor1", {})
    _garante(resp.status_code == 400, f"corpo vazio deveria ser 400, veio {resp.status_code}")


def c6_recusas() -> None:
    pid = estado["pagamentos"]["cor1"]
    antes = _pagamento_no_banco(pid)

    resp = _corrigir("com", "cor1", {"iss_retido": 100})
    _garante(resp.status_code == 403, f"Comercial CORRIGIU um comprovante: {resp.status_code}")
    _garante(_pagamento_no_banco(pid) == antes, "a recusa do Comercial mudou o banco")

    _campo_recusado(_corrigir("sa", "cor1", {"iss_retido": -1}), "negativo")
    _campo_recusado(_corrigir("sa", "cor1", {"iss_retido": "abc"}), "texto")
    # Venda de R$ 10.000: o teto é R$ 500,00, somando os comprovantes da venda.
    _campo_recusado(_corrigir("sa", "cor1", {"iss_retido": "500.01"}), "acima de 5%")
    _garante(_pagamento_no_banco(pid) == antes, "uma recusa mudou o banco")
    resp = _corrigir("sa", "cor1", {"iss_retido": "300.00"})
    _garante(resp.status_code == 200, f"300 dentro do teto: {resp.status_code}")
    _campo_recusado(_corrigir("sa", "cor2", {"iss_retido": "200.01"}), "soma da venda acima de 5%")
    resp = _corrigir("sa", "cor2", {"iss_retido": "200.00"})
    _garante(resp.status_code == 200, f"300 + 200 = teto exato: {resp.status_code}")
    # O próprio comprovante não entra duas vezes na soma ao ser regravado.
    resp = _corrigir("sa", "cor2", {"iss_retido": "200.00"})
    _garante(resp.status_code == 200, f"regravar o mesmo valor: {resp.status_code}")
    for rotulo in ("cor1", "cor2"):
        _garante(_corrigir("sa", rotulo, {"iss_retido": None}).status_code == 200, "limpar")

    for evento, apelido in (("sem_valor", "com"), ("cortesia", "com"), ("cancelado", "sa")):
        resp = _inserir(apelido, evento, "100.00", "2.00")
        _campo_recusado(resp, f"inserir em {evento}")
        quantos = _sql(
            "SELECT count(*) FROM event_payments WHERE event_id = %s", estado["eventos"][evento]
        )[0][0]
        _garante(quantos == 0, f"a recusa em {evento} deixou comprovante gravado")
    # Sem retenção, o lançamento em venda sem valor continua passando como hoje.
    resp = _inserir("com", "sem_valor", "100.00")
    _garante(resp.status_code == 201, f"sem retenção em venda sem valor: {resp.status_code}")


def c7_parcelas() -> None:
    ret = MES_RETENCAO[0]
    cobranca = _detalhe("parc")["cobranca"]
    _garante(
        cobranca["due"] == ret.replace(day=10).isoformat(), f"vencimento antes: {cobranca['due']}"
    )
    resp = _corrigir("sa", "parc1", {"iss_retido": "250.00"})
    _garante(
        resp.status_code == 200, f"PATCH {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    cobranca = _detalhe("parc")["cobranca"]
    _garante(
        cobranca["due"] == ret.replace(day=20).isoformat(),
        f"a parcela paga com retenção continua descoberta: vence {cobranca['due']}",
    )
    _igual(cobranca["outstanding"], "10000.00", "falta com a 1ª parcela coberta")
    with app.app_context():
        from app.financeiro import cobranca_ops, pix_ops

        venda = cobranca_ops.resumo_da_venda_do_evento(
            db.session.get(CalendarEvent, estado["eventos"]["parc"])
        )
        _igual(venda.coberto, "10000.00", "coberto da venda")
        _igual(venda.recebido_liquido, "9750.00", "recebido líquido não muda")
        parcelas = [v for motivo, v in pix_ops._alvos(venda) if motivo == "valor = parcela"]
        _garante(len(parcelas) == 1, f"o PIX esperado ainda conta a parcela paga: {parcelas}")


def c8_painel_financeiro() -> None:
    antes = _painel(MES_RETENCAO)
    _garante(_situacao(antes, "fin_nota") == "parcial", "situação antes (com nota)")
    _garante(_situacao(antes, "fin_sem") == "parcial", "situação antes (sem nota)")

    for rotulo, iss in (("fin_nota", "1166.00"), ("fin_sem", "675.00")):
        resp = _corrigir("sa", rotulo, {"iss_retido": iss})
        _garante(
            resp.status_code == 200,
            f"{rotulo}: {resp.status_code} {resp.get_data(as_text=True)[:300]}",
        )

    depois = _painel(MES_RETENCAO)
    a, d = antes["dre"]["total"], depois["dre"]["total"]
    _igual(
        Decimal(str(antes["paineis"]["a_receber_clientes"]))
        - Decimal(str(depois["paineis"]["a_receber_clientes"])),
        "1841.00",
        "queda do a receber (1.166 + 675)",
    )
    for rotulo in ("fin_nota", "fin_sem"):
        _garante(
            _situacao(depois, rotulo) == "pago_total",
            f"{rotulo}: situação {_situacao(depois, rotulo)}",
        )
    _igual(d["receita_bruta"], a["receita_bruta"], "a receita bruta mudou")
    _igual(
        Decimal(str(d["iss_retido"])) - Decimal(str(a["iss_retido"])),
        "1841.00",
        "ISS retido na DRE",
    )
    # Com nota, a provisão (alíquota × venda) já cobre o ISS; sem nota, o ISS retido é o imposto.
    _igual(Decimal(str(d["impostos"])) - Decimal(str(a["impostos"])), "675.00", "imposto a mais")
    _igual(
        Decimal(str(a["receita_liquida"])) - Decimal(str(d["receita_liquida"])),
        "675.00",
        "receita líquida",
    )

    resp = _cliente("sa").get(
        f"/api/vendas/pipeline?period=custom&start={MES_RETENCAO[0].isoformat()}"
        f"&end={MES_RETENCAO[1].isoformat()}"
    )
    _garante(resp.status_code == 200, f"GET pipeline: {resp.status_code}")
    vendas = {v["event_id"]: v for v in resp.get_json()["eventos"]}
    for rotulo in ("fin_nota", "fin_sem", "ret"):
        linha = vendas[estado["eventos"][rotulo]]
        _garante(
            linha["payment_status"] == "pago_total",
            f"Comercial, {rotulo}: {linha['payment_status']}",
        )
    _garante(
        vendas[estado["eventos"]["aberto"]]["payment_status"] == "parcial",
        "Comercial: a venda com saldo de verdade virou paga",
    )


def c9_anexar_ao_pix() -> None:
    evento_id = estado["eventos"]["pix"]
    pagamento_id = estado["pagamentos"]["pix1"]
    resp = _anexar("com", "pix", "pix1", "9750.00", "250.00")
    _garante(
        resp.status_code == 200, f"POST {resp.status_code} {resp.get_data(as_text=True)[:300]}"
    )
    valor, iss = _pagamento_no_banco(pagamento_id)
    _igual(valor, "9750.00", "o valor do PIX não muda")
    _igual(iss, "250.00", "ISS retido no pagamento de PIX")
    arquivo, quantos = _sql(
        "SELECT max(file_path), count(*) FROM event_payments WHERE event_id = %s", evento_id
    )[0]
    _garante(bool(arquivo), "o arquivo não foi anexado ao PIX")
    _garante(quantos == 1, f"anexar criou outro pagamento ({quantos})")
    cobranca = _detalhe("pix")["cobranca"]
    _garante(cobranca["quitado"] is True, f"a venda do PIX não quitou ({cobranca})")
    _igual(cobranca["recebido"], "9750.00", "recebido (só o dinheiro)")
    historico = _sql(
        "SELECT count(*) FROM event_logs WHERE event_id = %s AND message LIKE %s",
        evento_id,
        "%ISS retido R$ 250,00%",
    )[0][0]
    _garante(historico == 1, "o histórico não cita o ISS retido informado no anexo")

    # DEVE falhar: acima de 5% da venda. Nada é gravado — nem o arquivo, nem o ISS.
    recusa = _anexar("com", "pix_teto", "pix2", "9000.00", "600.00")
    _campo_recusado(recusa, "anexar acima do teto")
    arquivo, iss = _sql(
        "SELECT file_path, iss_retido FROM event_payments WHERE id = %s",
        estado["pagamentos"]["pix2"],
    )[0]
    _garante(arquivo is None, "a recusa deixou o arquivo anexado")
    _garante(iss is None, "a recusa gravou o ISS retido")
    # Anexar sem o campo segue como antes: arquivo no pagamento, sem ISS retido.
    resp = _anexar("com", "pix_teto", "pix2", "9000.00")
    _garante(resp.status_code == 200, f"anexar sem ISS: {resp.status_code}")
    arquivo, iss = _sql(
        "SELECT file_path, iss_retido FROM event_payments WHERE id = %s",
        estado["pagamentos"]["pix2"],
    )[0]
    _garante(bool(arquivo) and iss is None, "anexar sem ISS mudou o ISS retido")
    _garante(_detalhe("pix_teto")["cobranca"]["quitado"] is False, "quitou sem retenção")


print("verify_397 — ISS retido no comprovante")
cenario("0. Preparo (usuários e eventos em 2051)", _preparar)
if "cancelado" in estado["eventos"]:
    cenario("1. Venda simples: tudo como antes", c1_venda_simples)
    cenario("2. Inserir comprovante com ISS retido quita e tira das cobranças", c2_inserir_com_iss)
    cenario(
        "3. Abaixo da venda CONTINUA em aberto (DEVE falhar → não quita)", c3_continua_em_aberto
    )
    cenario("4. Venda em grupo fecha pelo comprovante de outro dia", c4_grupo)
    cenario("5. Superadmin informa, altera e retira; só o valor não mexe", c5_superadmin_corrige)
    cenario("6. Comercial barrado e valores inválidos (DEVE falhar → 403/400)", c6_recusas)
    cenario("7. Parcela paga com retenção fica coberta", c7_parcelas)
    cenario("8. Painel Financeiro, DRE e Dashboard Comercial", c8_painel_financeiro)
    cenario("9. Anexar ao PIX que já entrou leva o ISS retido junto", c9_anexar_ao_pix)
cenario("10. Limpeza", _limpar)

falhas = [r for r in resultados if not r[1]]
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
sys.exit(1 if falhas else 0)
