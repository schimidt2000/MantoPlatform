"""Verificação da feature 368 — cachê alterado depois de ir ao banco avisa os Superadmins.

Cenários (spec §Verificação). Os marcados DEVEM falhar no código de antes da 368:
 1. Casting muda o cachê de vaga No banco pelo card: grava, a situação continua No banco e nasce a
    alteração pendente 390 → 890.                                          (DEVE falhar antes da 368)
 2. O mesmo, no sino: o Superadmin tem o aviso, o Casting (autor) não; a resposta traz a frase.
                                                                           (DEVE falhar antes da 368)
 3. Vaga Paga muda de valor: continua Paga; frase "já estava pago".         (DEVE falhar antes da 368)
 4. Salvar sem mudar nada em vaga No banco: continua No banco, sem alteração nem aviso.
                                                                           (DEVE falhar antes da 368)
 5. Planilha do mês do evento e do mês atual: lista do alto com a alteração; item marcado "era".
 6. Superadmin confere: some da lista e do item; quem/quando gravados; aviso lido.
 6b. Financeiro (não Superadmin) tenta conferir: 403 e continua pendente.  (cenário que DEVE recusar)
 7. Troca de pessoa em vaga No banco: alteração "pessoa_trocada"; quem entra fica Não pago.
 8. Tirar a pessoa (card) e excluir a vaga (DELETE): "pessoa_tirada" e "vaga_excluida" na lista.
 9. "Editar tudo" muda o cachê e troca a pessoa de vagas No banco: mesma regra; frase no `warnings`.
10. Limpeza.

Dublês: Google Agenda e Maps no-op; e-mail suprimido (conferido no início). Evento descartável da
plataforma (`google_event_id` com o prefixo), título com os personagens das vagas. Talentos: os ativos
do espelho, só neste evento de 2 meses à frente. Requisições FORA do `app_context`; toda escrita
conferida por conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\368-cache-alterado-no-banco\\verify_368.py
"""

from __future__ import annotations

import os
import sys
import traceback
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

from app import create_app, db, email_service, limiter, maps  # noqa: E402
from app.calendar import casting_ops  # noqa: E402
from app.calendar import routes as cal_routes  # noqa: E402
from app.calendar import service as cal_service  # noqa: E402
from app.constants import RoleName, now_sp  # noqa: E402
from app.models import CalendarEvent, EventRole, Role, Talent, User  # noqa: E402

PREFIX = "__v368_"
SENHA = "verify-368-senha"
TITULO = "(R&I) FLORISTA + RAPOSA + CERVO"
FRASE_BANCO = "Este pagamento já estava no banco. Os Superadmins foram avisados da alteração."
FRASE_PAGO = "Este pagamento já estava pago. Os Superadmins foram avisados da alteração."


def _tem(frase: str, avisos: list[str]) -> bool:
    """Feature 383: a frase da mudança de VALOR passou a citar a diferença (ou o pago a mais) depois
    do começo comum ("Este pagamento já estava …."); aqui se confere esse começo."""
    inicio = frase.split(". ")[0] + "."
    return any(a == frase or a.startswith(inicio) for a in avisos)

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)

# ── dublês ──────────────────────────────────────────────────────────────────────────────────────
maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_routes._lookup_sp_status = lambda _loc: False
cal_routes._mark_talents_worked = lambda: None
cal_service.insert_event = lambda *a, **k: {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}"}
cal_service.update_event = lambda *a, **k: None
cal_service.delete_event = lambda *a, **k: None
cal_routes.insert_event = cal_service.insert_event
email_service.send_removal_email = lambda *a, **k: True
casting_ops.send_removal_email = email_service.send_removal_email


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


def _evento() -> int:
    """Evento da plataforma com as três vagas do título, escaladas e com cachê."""
    inicio = datetime.combine(now_sp().date() + timedelta(days=60), datetime.min.time()).replace(
        hour=15
    )
    ev = CalendarEvent(
        title=TITULO,
        event_type="R&I",
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source="platform",
        location="Rua Teste 1, São Paulo",
        is_outside_sp=False,
        sale_value=Decimal("1000"),
        sale_value_gross=Decimal("1000"),
        seller_id=estado["com"],
    )
    db.session.add(ev)
    db.session.flush()
    t = estado["t"]
    for nome, tid, cache, cap in (
        ("Florista", t[0], "600", "600"),
        ("Raposa", t[1], "450", "450"),
        ("Cervo", t[2], "390", None),
    ):
        db.session.add(
            EventRole(
                event_id=ev.id,
                character_name=nome,
                role_type="character",
                talent_id=tid,
                cache_value=Decimal(cache),
                cache_cap=Decimal(cap) if cap else None,
                assigned_at=datetime(2026, 11, 1, 10, 0),
                invite_status="pending",
            )
        )
    db.session.commit()
    return ev.id


def _vagas(eid: int) -> dict:
    linhas = _no_banco(
        "SELECT id, character_name, talent_id, cache_value, payment_status FROM event_roles "
        "WHERE event_id = :i AND role_type = 'character' ORDER BY id",
        i=eid,
    )
    return {v.character_name: v for v in linhas}


def _situacao(eid: int, nome: str, situacao: str) -> None:
    _escreve(
        "UPDATE event_roles SET payment_status = :s WHERE event_id = :i AND character_name = :n",
        s=situacao,
        i=eid,
        n=nome,
    )


def _alteracoes(eid: int) -> list:
    return _no_banco(
        "SELECT id, tipo, situacao, personagem, valor_antes, valor_depois, event_role_id, "
        "talento_antes_id, talento_depois_id, autor_id, conferido_em, conferido_por "
        "FROM alteracoes_de_cache WHERE event_id = :i ORDER BY id",
        i=eid,
    )


def _avisos_de(user_id: int, alteracao_id: int) -> list:
    return _no_banco(
        "SELECT id, read_at, severity FROM notifications WHERE user_id = :u "
        "AND entity_type = 'alteracao_de_cache' AND entity_id = :a",
        u=user_id,
        a=alteracao_id,
    )


def _assign(chave: str, role_id: int, talent_id: int | None, cache) -> dict:
    r = _cliente(chave).post(
        f"/api/roles/{role_id}/assign", json={"talent_id": talent_id, "cache_value": cache}
    )
    _garante(
        r.status_code == 200, f"assign ({chave}) → {r.status_code} {r.get_data(as_text=True)[:200]}"
    )
    return r.get_json()


def _corpo(eid: int, characters: list[dict]) -> dict:
    with app.app_context():
        ev = CalendarEvent.query.get(eid)
        return {
            "title": ev.title,
            "event_type": ev.event_type,
            "date": ev.start_at.date().isoformat(),
            "start": ev.start_at.strftime("%H:%M"),
            "end": ev.end_at.strftime("%H:%M"),
            "location": ev.location or "",
            "description": ev.description or "",
            "needs_rehearsal": bool(ev.needs_rehearsal),
            "sale_value": float(ev.sale_value),
            "sale_value_gross": float(ev.sale_value_gross),
            "transport_value": 0,
            "acrescimo_value": 0,
            "with_invoice": False,
            "is_cortesia_permuta": False,
            "seller_id": ev.seller_id,
            "sale_date": None,
            "payment_method": None,
            "payment_installments": None,
            "payment_due_date": None,
            "characters": characters,
            "clients": [],
        }


def _personagens(eid: int, **troca: dict) -> list[dict]:
    linhas = []
    for nome, v in _vagas(eid).items():
        linha = {
            "role_id": v.id,
            "name": nome,
            "figurino_sheet_id": None,
            "needs_makeup": False,
            "is_singer": False,
            "talent_id": v.talent_id,
        }
        linha.update(troca.get(nome, {}))
        linhas.append(linha)
    return linhas


def _mes_do_evento(eid: int) -> str:
    with app.app_context():
        return CalendarEvent.query.get(eid).start_at.strftime("%Y-%m")


def _planilha(chave: str, mes: str) -> dict:
    r = _cliente(chave).get(f"/api/financeiro/pagamentos?month={mes}")
    _garante(r.status_code == 200, f"planilha ({chave}) → {r.status_code}")
    return r.get_json()


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def c1_valor_no_banco() -> None:
    eid = estado["ev"]
    _situacao(eid, "Cervo", "no_banco")
    v = _vagas(eid)["Cervo"]
    estado["resp1"] = _assign("cast", v.id, v.talent_id, 890)
    depois = _vagas(eid)["Cervo"]
    _garante(depois.cache_value == Decimal("890.00"), f"cachê {depois.cache_value}")
    _garante(depois.payment_status == "no_banco", f"situação virou {depois.payment_status}")
    alts = [a for a in _alteracoes(eid) if a.event_role_id == v.id]
    _garante(len(alts) == 1, f"{len(alts)} alterações da vaga")
    a = alts[0]
    _garante(a.tipo == "valor_alterado" and a.situacao == "no_banco", f"{a.tipo}/{a.situacao}")
    _garante(
        a.valor_antes == Decimal("390.00") and a.valor_depois == Decimal("890.00"),
        f"{a.valor_antes} → {a.valor_depois}",
    )
    _garante(a.autor_id == estado["cast"] and a.conferido_em is None, "autor/pendência")
    estado["alt1"] = a.id


def c2_sino_e_frase() -> None:
    a = estado["alt1"]
    avisos_sa = _avisos_de(estado["sa"], a)
    _garante(len(avisos_sa) == 1, f"Superadmin com {len(avisos_sa)} avisos")
    _garante(avisos_sa[0].severity == "urgent", f"severidade {avisos_sa[0].severity}")
    _garante(not _avisos_de(estado["cast"], a), "o autor (Casting) recebeu aviso")
    _garante(not _avisos_de(estado["fin"], a), "o Financeiro recebeu aviso (só Superadmin)")
    avisos = estado["resp1"].get("warnings") or []
    _garante(_tem(FRASE_BANCO, avisos), f"warnings = {avisos}")


def c3_valor_pago() -> None:
    eid = estado["ev"]
    _situacao(eid, "Raposa", "pago")
    v = _vagas(eid)["Raposa"]
    resp = _assign("cast", v.id, v.talent_id, 400)
    depois = _vagas(eid)["Raposa"]
    _garante(depois.payment_status == "pago", f"situação virou {depois.payment_status}")
    alts = [a for a in _alteracoes(eid) if a.event_role_id == v.id]
    _garante(len(alts) == 1 and alts[0].situacao == "pago", f"alterações: {alts}")
    _garante(_tem(FRASE_PAGO, resp.get("warnings") or []), f"warnings = {resp.get('warnings')}")
    _garante(_avisos_de(estado["sa"], alts[0].id)[0].severity == "info", "Pago deveria ser info")


def c4_salvar_sem_mudar() -> None:
    eid = estado["ev"]
    _situacao(eid, "Florista", "no_banco")
    v = _vagas(eid)["Florista"]
    antes = len(_alteracoes(eid))
    resp = _assign("cast", v.id, v.talent_id, 600)
    depois = _vagas(eid)["Florista"]
    _garante(depois.payment_status == "no_banco", f"situação virou {depois.payment_status}")
    _garante(len(_alteracoes(eid)) == antes, "nasceu alteração sem mudança")
    _garante(not (resp.get("warnings") or []), f"warnings = {resp.get('warnings')}")


def c5_planilha() -> None:
    eid = estado["ev"]
    cervo = _vagas(eid)["Cervo"]
    for chave, mes in (("fin", _mes_do_evento(eid)), ("sa", now_sp().strftime("%Y-%m"))):
        dados = _planilha(chave, mes)
        ids = {a["id"] for a in dados.get("alteracoes_pendentes", [])}
        _garante(estado["alt1"] in ids, f"lista do alto ({chave}, {mes}) sem a alteração")
    dados = _planilha("fin", _mes_do_evento(eid))
    _garante(dados.get("pode_conferir_alteracoes") is False, "Financeiro aparece podendo conferir")
    item = next((i for i in dados["items"] if i["type"] == "cache" and i["id"] == cervo.id), None)
    _garante(item is not None, "item do Cervo fora da Planilha")
    alt = item.get("alteracao") or {}
    _garante(alt.get("era_valor") == 390.0, f"item.alteracao = {alt}")
    _garante(_planilha("sa", _mes_do_evento(eid)).get("pode_conferir_alteracoes") is True, "SA")


def c6_conferir() -> None:
    eid = estado["ev"]
    a = estado["alt1"]
    r = _cliente("sa").post(f"/api/financeiro/alteracoes-de-cache/{a}/conferido")
    _garante(r.status_code == 200, f"conferir → {r.status_code} {r.get_data(as_text=True)[:200]}")
    linha = next(x for x in _alteracoes(eid) if x.id == a)
    _garante(linha.conferido_em is not None and linha.conferido_por == estado["sa"], "quem/quando")
    _garante(all(n.read_at is not None for n in _avisos_de(estado["sa"], a)), "aviso não lido")
    dados = _planilha("sa", _mes_do_evento(eid))
    _garante(a not in {x["id"] for x in dados["alteracoes_pendentes"]}, "continua na lista")
    cervo = _vagas(eid)["Cervo"]
    item = next(i for i in dados["items"] if i["type"] == "cache" and i["id"] == cervo.id)
    _garante("alteracao" not in item, f"item ainda marcado: {item.get('alteracao')}")
    r2 = _cliente("sa").post(f"/api/financeiro/alteracoes-de-cache/{a}/conferido")
    _garante(r2.status_code == 409, f"segunda conferência → {r2.status_code}")


def c6b_financeiro_nao_confere() -> None:
    eid = estado["ev"]
    pendente = next(x for x in _alteracoes(eid) if x.conferido_em is None)
    r = _cliente("fin").post(f"/api/financeiro/alteracoes-de-cache/{pendente.id}/conferido")
    _garante(r.status_code == 403, f"Financeiro conferiu → {r.status_code}")
    linha = next(x for x in _alteracoes(eid) if x.id == pendente.id)
    _garante(linha.conferido_em is None, "ficou conferida")


def c7_troca_de_pessoa() -> None:
    eid = estado["ev"]
    _situacao(eid, "Cervo", "no_banco")
    v = _vagas(eid)["Cervo"]
    resp = _assign("cast", v.id, estado["t"][3], 890)
    depois = _vagas(eid)["Cervo"]
    _garante(depois.talent_id == estado["t"][3], "a troca não gravou")
    _garante(depois.payment_status == "nao_pago", f"quem entra ficou {depois.payment_status}")
    alt = [a for a in _alteracoes(eid) if a.event_role_id == v.id][-1]
    _garante(alt.tipo == "pessoa_trocada", f"tipo {alt.tipo}")
    _garante(
        alt.talento_antes_id == v.talent_id and alt.talento_depois_id == estado["t"][3],
        "antes/depois da pessoa",
    )
    _garante(_tem(FRASE_BANCO, resp.get("warnings") or []), f"warnings = {resp.get('warnings')}")


def c8_tirar_e_excluir() -> None:
    eid = estado["ev"]
    v = _vagas(eid)["Florista"]  # No banco desde o cenário 4
    _assign("cast", v.id, None, 600)
    alt = [a for a in _alteracoes(eid) if a.event_role_id == v.id][-1]
    _garante(alt.tipo == "pessoa_tirada", f"tipo {alt.tipo}")
    raposa = _vagas(eid)["Raposa"]  # Paga desde o cenário 3
    r = _cliente("cast").delete(f"/api/roles/{raposa.id}")
    _garante(r.status_code == 200, f"DELETE → {r.status_code} {r.get_data(as_text=True)[:200]}")
    _garante(_tem(FRASE_PAGO, r.get_json().get("warnings") or []), "frase na exclusão")
    excl = [a for a in _alteracoes(eid) if a.tipo == "vaga_excluida"]
    _garante(len(excl) == 1 and excl[0].event_role_id is None, f"exclusão: {excl}")
    _garante(excl[0].talento_antes_id == raposa.talent_id, "pessoa da vaga excluída")
    ids = {x["id"] for x in _planilha("sa", _mes_do_evento(eid))["alteracoes_pendentes"]}
    _garante(excl[0].id in ids and alt.id in ids, "lista do alto sem tirada/excluída")


def c9_editar_tudo() -> None:
    eid = estado["ev"]
    _situacao(eid, "Cervo", "no_banco")
    antes = len(_alteracoes(eid))
    c = _cliente("sa")
    r = c.patch(
        f"/api/events/{eid}",
        json=_corpo(eid, _personagens(eid, Cervo={"cache_value": 999})),
    )
    _garante(r.status_code == 200, f"PATCH → {r.status_code} {r.get_data(as_text=True)[:300]}")
    depois = _vagas(eid)["Cervo"]
    _garante(depois.cache_value == Decimal("999.00"), f"cachê {depois.cache_value}")
    _garante(depois.payment_status == "no_banco", f"situação {depois.payment_status}")
    novas = _alteracoes(eid)[antes:]
    _garante(len(novas) == 1 and novas[0].tipo == "valor_alterado", f"novas: {novas}")
    _garante(_tem(FRASE_BANCO, r.get_json().get("warnings") or []), "frase no warnings")
    _garante(not _avisos_de(estado["sa"], novas[0].id), "o autor Superadmin recebeu aviso")
    # Troca de pessoa pelo formulário: quem entra fica Não pago.
    r = c.patch(
        f"/api/events/{eid}",
        json=_corpo(eid, _personagens(eid, Cervo={"talent_id": estado["t"][2]})),
    )
    _garante(r.status_code == 200, f"PATCH troca → {r.status_code}")
    depois = _vagas(eid)["Cervo"]
    _garante(depois.talent_id == estado["t"][2], "a troca pelo formulário não gravou")
    _garante(depois.payment_status == "nao_pago", f"quem entra ficou {depois.payment_status}")
    _garante(_alteracoes(eid)[-1].tipo == "pessoa_trocada", "tipo da troca pelo formulário")


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def limpar() -> None:
    ids = [
        r[0]
        for r in _no_banco(
            "SELECT id FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
        )
    ]
    for eid in ids:
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'alteracao_de_cache' AND entity_id IN "
                "(SELECT id FROM alteracoes_de_cache WHERE event_id = :i)"
            ),
            {"i": eid},
        )
        db.session.execute(text("DELETE FROM alteracoes_de_cache WHERE event_id = :i"), {"i": eid})
        # Feature 383: subir o cachê de vaga no banco gera diferença de cachê.
        db.session.execute(text("DELETE FROM diferencas_de_cache WHERE event_id = :i"), {"i": eid})
        db.session.execute(
            text(
                "DELETE FROM notifications WHERE entity_type = 'calendar_event' AND entity_id = :i"
            ),
            {"i": eid},
        )
        for tabela in ("commission_payments", "event_logs", "event_roles", "event_clients"):
            db.session.execute(text(f"DELETE FROM {tabela} WHERE event_id = :i"), {"i": eid})
    db.session.commit()
    for eid in ids:
        db.session.execute(text("DELETE FROM calendar_events WHERE id = :i"), {"i": eid})
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    with app.app_context():
        _garante(
            app.config.get("MAIL_SUPPRESS_SEND") is True,
            "MAIL_SUPPRESS_SEND desligado — convite iria a talento real",
        )
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        estado["fin"] = _usuario("fin", RoleName.FINANCEIRO)
        talentos = [
            t.id for t in Talent.query.filter_by(status="active").order_by(Talent.id).limit(4).all()
        ]
        _garante(len(talentos) == 4, "o espelho precisa de 4 talentos ativos")
        estado["t"] = talentos
        estado["ev"] = _evento()


def main() -> int:
    print("verify_368 — cachê alterado depois do banco")
    try:
        preparar()
        cenario("1  valor alterado em vaga No banco", c1_valor_no_banco)
        cenario("2  sino dos Superadmins e frase para quem salvou", c2_sino_e_frase)
        cenario("3  vaga Paga muda de valor", c3_valor_pago)
        cenario("4  salvar sem mudar não tira do banco", c4_salvar_sem_mudar)
        cenario("5  Planilha: lista do alto e item marcado", c5_planilha)
        cenario("6  Superadmin confere", c6_conferir)
        cenario("6b Financeiro não confere (403)", c6b_financeiro_nao_confere)
        cenario("7  troca de pessoa", c7_troca_de_pessoa)
        cenario("8  tirar a pessoa e excluir a vaga", c8_tirar_e_excluir)
        cenario("9  Editar tudo", c9_editar_tudo)
    finally:
        with app.app_context():
            limpar()
        resto = (
            _no_banco("SELECT count(*) FROM users WHERE email LIKE :p", p=f"{PREFIX}%")[0][0]
            + _no_banco(
                "SELECT count(*) FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
            )[0][0]
        )
        resultados.append(("10 limpeza", resto == 0, f"{resto} restos"))
        print(f"  {'OK   ' if resto == 0 else 'FALHA'}  10 limpeza")
    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
    for nome, _, msg in falhas:
        print(f"  ✗ {nome}: {msg}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
