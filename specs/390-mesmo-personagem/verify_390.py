"""Verificação da feature 390 — "É o mesmo personagem" na faixa de vaga a mais.

Cenários = tabela "Verificação" da spec. O 7 DEVE falhar como recusa (Comercial → 403).

Dublês (os mesmos da 339): Google Agenda grava as chamadas num `GoogleFalso`, Maps no-op, e-mail de
remoção espionado. Eventos descartáveis são da plataforma, no futuro, marcados pelo `google_event_id`
com o prefixo — o título fica limpo, porque é dele que o sistema conta personagens. O estado "vaga a
mais" nasce pelo caminho real: `PATCH /api/events/<id>/basico` trocando o título. Requisições FORA do
`app_context`; escrita conferida por conexão separada.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\390-mesmo-personagem\\verify_390.py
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
from app.models import CalendarEvent, EventRole, FigurinoSheet, Role, Talent, User  # noqa: E402
from app.notificacoes import notificacoes_ops as nops  # noqa: E402

PREFIX = "__v390_"
SENHA = "verify-390-senha"
ANTIGO = "PATO VERIFICA"
NOVO = "PATO VERIFICA NATAL"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── dublês ──────────────────────────────────────────────────────────────────────────────────────


class GoogleFalso:
    """Agenda de mentira: grava cada `update_event` (a 390 não pode chamar nenhum)."""

    def __init__(self) -> None:
        self.updates: list[tuple[str, str]] = []

    def update_event(self, _cal, google_id, title, *_a, **_k):
        self.updates.append((google_id, title))
        return {}


google = GoogleFalso()
cal_service.update_event = google.update_event
cal_service.insert_event = lambda *a, **k: {"id": f"{PREFIX}g{uuid.uuid4().hex[:10]}"}
cal_service.delete_event = lambda *a, **k: None
cal_routes.insert_event = cal_service.insert_event
maps.cidade_do_endereco = lambda _e: (None, None)
cal_routes._fetch_travel_data = lambda _ev, _s: {}
cal_routes._lookup_sp_status = lambda _loc: False
cal_routes._mark_talents_worked = lambda: None

remocoes: list[str] = []


def _espiao_remocao(_talent, _event, nome, *_a, **_k):
    remocoes.append(nome)
    return True


email_service.send_removal_email = _espiao_remocao
casting_ops.send_removal_email = _espiao_remocao


# ── utilitários ─────────────────────────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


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


def _evento(titulo: str, vagas: list[tuple[str, int | None]], *, fonte: str = "platform") -> int:
    inicio = datetime.combine(now_sp().date() + timedelta(days=40), datetime.min.time()).replace(
        hour=15
    )
    ev = CalendarEvent(
        title=titulo,
        event_type="R&I",
        start_at=inicio,
        end_at=inicio + timedelta(hours=2),
        google_event_id=f"{PREFIX}{uuid.uuid4().hex[:10]}",
        source=fonte,
        location="Rua Teste 1, São Paulo",
        is_outside_sp=False,
        sale_value=Decimal("1000"),
        sale_value_gross=Decimal("1000"),
    )
    db.session.add(ev)
    db.session.flush()
    for nome, talent_id in vagas:
        db.session.add(
            EventRole(
                event_id=ev.id,
                character_name=nome,
                talent_id=talent_id,
                cache_value=Decimal("250") if talent_id else None,
                cache_cap=Decimal("300"),
                assigned_at=now_sp() if talent_id else None,
                invite_status="pending" if talent_id else None,
            )
        )
    db.session.commit()
    return ev.id


def _trocar_titulo(eid: int, titulo: str) -> None:
    """O caminho real da 339: a edição do cabeçalho troca o título e marca a vaga que sobrou."""
    with app.app_context():
        ev = CalendarEvent.query.get(eid)
        corpo = {
            "title": titulo,
            "event_type": ev.event_type,
            "date": ev.start_at.date().isoformat(),
            "start": ev.start_at.strftime("%H:%M"),
            "end": ev.end_at.strftime("%H:%M"),
            "location": ev.location,
            "description": "",
        }
    r = _cliente("sa").patch(f"/api/events/{eid}/basico", json=corpo)
    _garante(
        r.status_code == 200, f"PATCH basico → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )


def _vagas(eid: int) -> list:
    return _no_banco(
        "SELECT id, character_name, talent_id, cache_value, cache_cap, payment_status, invite_status, "
        "assigned_at, sobrando_desde, figurino_sheet_id, figurino_done_at "
        "FROM event_roles WHERE event_id = :i AND role_type <> 'extra' ORDER BY id",
        i=eid,
    )


def _titulo(eid: int) -> str:
    return _no_banco("SELECT title FROM calendar_events WHERE id = :i", i=eid)[0][0]


def _logs(eid: int) -> list[str]:
    return [
        r[0]
        for r in _no_banco("SELECT message FROM event_logs WHERE event_id = :i ORDER BY id", i=eid)
    ]


def _detalhe(chave: str, eid: int) -> dict:
    r = _cliente(chave).get(f"/api/events/{eid}")
    _garante(r.status_code == 200, f"GET evento ({chave}) → {r.status_code}")
    return r.get_json()


def _faixa(chave: str, eid: int) -> dict | None:
    avisos = [
        a
        for a in _detalhe(chave, eid).get("avisos") or []
        if a["kind"] == nops.KIND_EVENTO_VAGA_SOBRANDO
    ]
    return avisos[0] if avisos else None


def _mesmo(chave: str, role_id: int, nome: str):
    return _cliente(chave).post(f"/api/roles/{role_id}/mesmo-personagem", json={"nome": nome})


def _cenario_base(
    *, fonte: str = "platform", vazia_nova: bool = False, paga: bool = False
) -> tuple[int, int]:
    """Evento com a vaga ocupada ANTIGO; o título troca para NOVO e a vaga fica marcada."""
    vagas: list[tuple[str, int | None]] = [(ANTIGO, estado["t"][0])]
    if vazia_nova:
        vagas.append((NOVO, None))
    with app.app_context():
        titulo = f"(R&I) {ANTIGO}" + (f" + {NOVO}" if vazia_nova else "")
        eid = _evento(titulo, vagas, fonte=fonte)
        if paga:
            role = EventRole.query.filter_by(event_id=eid, character_name=ANTIGO).one()
            role.payment_status = "pago"
            role.cache_lancado = Decimal("250")
            db.session.commit()
    _trocar_titulo(eid, f"(R&I) {NOVO}")
    marcada = [v for v in _vagas(eid) if v.character_name == ANTIGO]
    _garante(
        len(marcada) == 1 and marcada[0].sobrando_desde is not None,
        "preparo: vaga não ficou marcada",
    )
    return eid, marcada[0].id


# ── preparação e limpeza ────────────────────────────────────────────────────────────────────────


def preparar() -> None:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "MAIL_SUPPRESS_SEND desligado")
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["cast"] = _usuario("cast", RoleName.CASTING)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        talentos = [
            t.id for t in Talent.query.filter_by(status="active").order_by(Talent.id).limit(2).all()
        ]
        _garante(len(talentos) == 2, "o espelho precisa de 2 talentos ativos")
        estado["t"] = talentos
        ficha = FigurinoSheet(character_name=f"{PREFIX}ficha-antiga")
        nova = FigurinoSheet(character_name=NOVO)
        db.session.add_all([ficha, nova])
        db.session.commit()
        estado["ficha_antiga"], estado["ficha_nova"] = ficha.id, nova.id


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
                "DELETE FROM notifications WHERE entity_type = 'calendar_event' AND entity_id = :i"
            ),
            {"i": eid},
        )
        for tabela in ("alteracoes_de_cache", "diferencas_de_cache", "event_logs", "event_roles"):
            db.session.execute(text(f"DELETE FROM {tabela} WHERE event_id = :i"), {"i": eid})
        db.session.execute(text("DELETE FROM calendar_events WHERE id = :i"), {"i": eid})
    db.session.execute(
        text("DELETE FROM figurino_sheets WHERE character_name IN (:a, :b)"),
        {"a": f"{PREFIX}ficha-antiga", "b": NOVO},
    )
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


# ── cenários ────────────────────────────────────────────────────────────────────────────────────


def cen_01() -> None:
    eid, role_id = _cenario_base()
    estado["ev1"], estado["role1"] = eid, role_id
    faixa = _faixa("cast", eid)
    _garante(faixa is not None, "Casting não vê a faixa")
    _garante(
        faixa["dados"].get("nomes_novos") == [NOVO],
        f"nomes_novos = {faixa['dados'].get('nomes_novos')}",
    )
    _garante(faixa["dados"].get("vaga_id") == role_id, f"vaga_id = {faixa['dados'].get('vaga_id')}")
    card = {r["role_id"]: r for r in _detalhe("cast", eid)["elenco"]}[role_id]
    _garante(
        (card.get("sobrando") or {}).get("nomes_novos") == [NOVO], f"card: {card.get('sobrando')}"
    )


def cen_02() -> None:
    eid, role_id = estado["ev1"], estado["role1"]
    with app.app_context():
        role = EventRole.query.get(role_id)
        role.figurino_sheet_id = estado["ficha_antiga"]
        role.figurino_done_at = now_sp()
        db.session.commit()
    antes = _vagas(eid)[0]
    titulo_antes = _titulo(eid)
    google.updates.clear()
    remocoes.clear()
    r = _mesmo("cast", role_id, NOVO)
    _garante(r.status_code == 200, f"POST → {r.status_code} {r.get_data(as_text=True)[:300]}")
    vagas = _vagas(eid)
    _garante(len(vagas) == 1, f"vagas: {[v.character_name for v in vagas]}")
    v = vagas[0]
    _garante(v.id == role_id and v.character_name == NOVO, f"nome = {v.character_name!r}")
    for campo in (
        "talent_id",
        "cache_value",
        "cache_cap",
        "payment_status",
        "invite_status",
        "assigned_at",
    ):
        _garante(
            getattr(v, campo) == getattr(antes, campo),
            f"{campo} mudou: {getattr(antes, campo)} → {getattr(v, campo)}",
        )
    _garante(v.sobrando_desde is None, "marca ficou")
    _garante(v.figurino_sheet_id == estado["ficha_nova"], "ficha não trocou para a do nome novo")
    _garante(v.figurino_done_at is None, "figurino não voltou a pendente")
    _garante(_titulo(eid) == titulo_antes, f"título mudou: {_titulo(eid)}")
    _garante(not google.updates, f"Google chamado: {google.updates}")
    _garante(not remocoes, f"e-mail de remoção: {remocoes}")
    _garante(any(f"{ANTIGO} virou {NOVO}" in m for m in _logs(eid)), f"log: {_logs(eid)[-3:]}")
    _garante(_faixa("cast", eid) is None, "faixa segue pendente para o Casting")
    _garante(_faixa("sa", eid) is None, "faixa segue pendente para o Superadmin")


def cen_03() -> None:
    eid, role_id = _cenario_base(paga=True)
    r = _mesmo("sa", role_id, NOVO)
    _garante(r.status_code == 200, f"POST → {r.status_code} {r.get_data(as_text=True)[:300]}")
    v = _vagas(eid)[0]
    _garante(v.payment_status == "pago" and v.character_name == NOVO, f"vaga: {v}")
    alt = _no_banco("SELECT count(*) FROM alteracoes_de_cache WHERE event_id = :i", i=eid)[0][0]
    dif = _no_banco("SELECT count(*) FROM diferencas_de_cache WHERE event_id = :i", i=eid)[0][0]
    _garante(alt == 0 and dif == 0, f"alterações {alt}, diferenças {dif}")


def cen_04() -> None:
    eid, role_id = _cenario_base()
    _trocar_titulo(eid, "(R&I) OUTRO VERIFICA")
    r = _mesmo("cast", role_id, NOVO)
    _garante(r.status_code == 409, f"POST → {r.status_code}")
    _garante((r.get_json() or {}).get("error"), "sem motivo")
    v = [x for x in _vagas(eid) if x.id == role_id][0]
    _garante(v.character_name == ANTIGO and v.sobrando_desde is not None, f"mudou: {v}")


def cen_05() -> None:
    eid, role_id = _cenario_base(fonte="google", vazia_nova=True)
    faixa = _faixa("cast", eid)
    _garante(
        faixa and faixa["dados"].get("nomes_novos") == [NOVO], f"faixa: {faixa and faixa['dados']}"
    )
    r = _mesmo("cast", role_id, NOVO)
    _garante(r.status_code == 200, f"POST → {r.status_code} {r.get_data(as_text=True)[:300]}")
    vagas = _vagas(eid)
    _garante([(v.id, v.character_name) for v in vagas] == [(role_id, NOVO)], f"vagas: {vagas}")


def cen_06() -> None:
    with app.app_context():
        eid = _evento(
            f"(R&I) {ANTIGO} + {NOVO}", [(ANTIGO, estado["t"][0]), (NOVO, estado["t"][1])]
        )
    _trocar_titulo(eid, f"(R&I) {NOVO}")
    marcada = [v for v in _vagas(eid) if v.character_name == ANTIGO][0]
    faixa = _faixa("cast", eid)
    _garante(
        faixa and not faixa["dados"].get("nomes_novos"),
        f"nome atendido oferecido: {faixa and faixa['dados']}",
    )
    r = _mesmo("cast", marcada.id, NOVO)
    _garante(r.status_code == 409, f"POST → {r.status_code}")


def cen_06b() -> None:
    """O título só diminuiu a contagem (2 → 1) e outra vaga está vazia: não houve troca de nome."""
    with app.app_context():
        eid = _evento(
            f"(R&I) {ANTIGO} + {ANTIGO} + {NOVO}",
            [(ANTIGO, estado["t"][0]), (ANTIGO, estado["t"][1]), (NOVO, None)],
        )
    _trocar_titulo(eid, f"(R&I) {ANTIGO} + {NOVO}")
    marcadas = [v for v in _vagas(eid) if v.character_name == ANTIGO and v.sobrando_desde]
    _garante(len(marcadas) == 2, f"preparo: {len(marcadas)} marcadas")
    faixa = _faixa("cast", eid)
    _garante(
        faixa and "nomes_novos" not in faixa["dados"], f"ofereceu nome: {faixa and faixa['dados']}"
    )
    r = _mesmo("cast", marcadas[0].id, NOVO)
    _garante(r.status_code == 409, f"POST → {r.status_code}")


def cen_07() -> None:
    eid, role_id = _cenario_base()
    r = _mesmo("com", role_id, NOVO)
    _garante(r.status_code == 403, f"Comercial → {r.status_code} (DEVE ser 403)")
    v = [x for x in _vagas(eid) if x.id == role_id][0]
    _garante(v.character_name == ANTIGO, "a recusa mexeu na vaga")


def cen_08_limpeza() -> None:
    with app.app_context():
        limpar()
    _garante(
        not _no_banco(
            "SELECT 1 FROM calendar_events WHERE google_event_id LIKE :p", p=f"{PREFIX}%"
        ),
        "evento sobrou",
    )
    _garante(
        not _no_banco("SELECT 1 FROM users WHERE email LIKE :p", p=f"{PREFIX}%"), "usuário sobrou"
    )
    _garante(
        not _no_banco("SELECT 1 FROM figurino_sheets WHERE character_name = :n", n=NOVO),
        "ficha sobrou",
    )


def main() -> int:
    print("Feature 390 — É o mesmo personagem")
    preparar()
    passos = [
        ("1. faixa e card oferecem o nome novo", cen_01),
        (
            "2. renomeia: mesma pessoa, cachê, pagamento, convite; ficha nova; faixa some; título e Google intactos",
            cen_02,
        ),
        ("3. vaga Paga: sem alteração nem diferença de cachê", cen_03),
        ("4. título mudou de novo: 409 com motivo, nada muda", cen_04),
        ("5. evento do Google com a vaga vazia do nome novo: a vazia sai", cen_05),
        ("6. nome novo já ocupado por outra pessoa: não é opção, 409", cen_06),
        ("6b. título só diminuiu a contagem: sem oferta, 409", cen_06b),
        ("7. Comercial tenta (DEVE falhar como recusa → 403)", cen_07),
    ]
    try:
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        cenario("8. limpeza", cen_08_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
