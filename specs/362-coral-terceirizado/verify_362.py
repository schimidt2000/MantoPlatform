"""Verificação da feature 362 — Coral terceirizado na calculadora de orçamentos.

Cenários da `spec.md`. Escrito ANTES do núcleo (Princípio VIII). A configuração de preços REAL do `manto_local`
é lida por conexão separada no início, recebe números fixos (markup 2,6/2,5/2,45/2,4, coordenador 250…, boneco
200…) e SEM o bloco `coral` (prova o padrão), e é RESTAURADA no `finally`, conferida por conexão separada.
Requisições FORA do `app.app_context()`; login só por `POST /api/auth/login` com usuários descartáveis
(prefixo `__v362_`). Nenhum evento é criado: o coral não toca o calendário.

Rodar contra o manto_local (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (gc .local-db-url -Raw).Trim()   # espelho próprio manto_362 (dump de 24/11)
    $env:FLASK_ENV = "development"; $env:MANTO_SEM_THREADS = "1"; $env:PYTHONUTF8 = "1"
    C:\\Users\\schim\\Desktop\\Manto_Platform\\.venv\\Scripts\\python.exe specs\\362-coral-terceirizado\\verify_362.py
"""

from __future__ import annotations

import copy
import json
import os
import sys
import traceback
from collections.abc import Callable
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from sqlalchemy import create_engine, text  # noqa: E402

from app import create_app, db, limiter  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402
from app.orcamento import settings as _cfg  # noqa: E402

PREFIX = "__v362_"
SENHA = "verify-362-senha"

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, str, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, "OK", ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — o verify registra e segue
        detalhe = f"{type(exc).__name__}: {exc}"
        resultados.append((nome, "FALHA", detalhe))
        print(f"  FALHA  {nome}\n         {detalhe}")
        if not isinstance(exc, AssertionError):
            traceback.print_exc()


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _iguais(a, b, msg: str, tol: float = 0.011) -> None:
    _garante(a is not None and b is not None, f"{msg}: {a} ≠ {b}")
    _garante(abs(float(a) - float(b)) <= tol, f"{msg}: {a} ≠ {b}")


def _cliente(papel: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": estado[papel]["email"], "password": SENHA})
    _garante(r.status_code == 200, f"login {papel} → {r.status_code}")
    return c


# ── configuração de preços ──────────────────────────────────────────────────────────────────────
def _config_real() -> str | None:
    rows = _no_banco("SELECT pricing_config FROM site_settings WHERE id = 1")
    return rows[0][0] if rows else None


def _gravar_config(cfg_txt: str | None) -> None:
    with _externo.begin() as conn:
        conn.execute(
            text("UPDATE site_settings SET pricing_config = :j WHERE id = 1"), {"j": cfg_txt}
        )


def _config_salva() -> dict:
    return json.loads(_no_banco("SELECT pricing_config FROM site_settings WHERE id = 1")[0][0])


def _config_de_teste(real: str | None) -> dict:
    cfg = json.loads(real) if real else copy.deepcopy(_cfg.DEFAULTS)
    cfg["markup"] = {"receptivo": [2.6, 2.5, 2.45, 2.4], "show": [2.6, 2.5, 2.45, 2.4]}
    cfg["coordenador"] = {"false": [250, 300, 325, 350], "true": [300, 350, 375, 400]}
    cfg.setdefault("ator", {})["boneco|false|false"] = [200, 250, 275, 300]
    cfg.pop("coral", None)
    return cfg


def _usuario(apelido: str, papel: str) -> dict:
    email = f"{PREFIX}{apelido}@manto.local"
    u = User(name=f"{PREFIX}{apelido}", email=email, is_active=True, has_access=True)
    u.set_password(SENHA)
    u.roles.append(Role.query.filter_by(name=papel).one())
    db.session.add(u)
    db.session.flush()
    return {"id": u.id, "email": email}


def limpar() -> None:
    db.session.execute(
        text("DELETE FROM orcamento_history WHERE client_name LIKE :p"), {"p": f"{PREFIX}%"}
    )
    db.session.commit()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


def preparar() -> None:
    estado["config_real"] = _config_real()
    _gravar_config(json.dumps(_config_de_teste(estado["config_real"]), ensure_ascii=False))
    with app.app_context():
        limpar()
        estado["sa"] = _usuario("sa", RoleName.SUPERADMIN)
        estado["com"] = _usuario("com", RoleName.COMERCIAL)
        db.session.commit()


BONECO = {"type": "ator", "subtipo": "boneco"}


def _payload(performers: list[dict], coral: dict | None = None, **extra) -> dict:
    corpo = {
        "performers": performers,
        "coordenador_qty": 1,
        "event_date": "2026-12-12",
        "event_time": "20:00",
        "client_name": f"{PREFIX}Cliente",
        "event_location": f"{PREFIX}Salão",
        "incluir_duracao": ["1h", "2h", "3h", "4h"],
        "modo_duracao": "horas",
    }
    if coral is not None:
        corpo["coral"] = coral
    corpo.update(extra)
    return corpo


def _calcular(corpo: dict, papel: str = "com", esperado: int = 200) -> dict:
    r = _cliente(papel).post("/api/orcamento/calcular", json=corpo)
    _garante(
        r.status_code == esperado, f"calcular → {r.status_code} {r.get_data(as_text=True)[:300]}"
    )
    return r.get_json()


def _totais(q: dict) -> list[float]:
    return [q["total_1h"], q["total_2h"], q["total_3h"], q["total_4h"]]


CORAL_12 = {"cantores": 12, "tecnica": "manto"}


# ── cenários ────────────────────────────────────────────────────────────────────────────────────
def cen_01_padrao_na_config() -> None:
    with app.app_context():
        coral = _cfg.load().get("coral")
    _garante(isinstance(coral, dict), f"load() sem bloco coral: {coral}")
    esperado = {
        "ativo": True,
        "cache_por_cantor": 600.0,
        "fixo_producao": 3500.0,
        "min_cantores": 8,
        "max_cantores": 14,
        "markup": 2.5,
        "microfone": 100.0,
        "pedestal": 40.0,
        "retorno": 180.0,
        "retornos_qtd": 3,
    }
    for k, v in esperado.items():
        _garante(coral.get(k) == v, f"coral.{k} = {coral.get(k)!r}, esperado {v!r}")


def cen_02_coral_sozinho_tecnica_nossa() -> None:
    res = _calcular(_payload([], CORAL_12))
    q = res["quote"]
    for i, t in enumerate(_totais(q)):
        _iguais(t, 32300.0, f"total col {i}")
    _garante(q.get("valor_unico") is True, "coral sozinho deveria ser valor único")
    _iguais(q["coral"]["preco"], 32300.0, "quote.coral.preco")
    _iguais(q["coral"]["custo"], 12920.0, "quote.coral.custo")
    _iguais(q["produtos_total"], 32300.0, "parte fixa (produtos_total)")
    labels = [linha["label"] for linha in q["memoria"]]
    _garante(
        not any(lbl.startswith("Coordenador") for lbl in labels),
        f"coordenador na memória: {labels}",
    )
    _garante(
        not any("noturno" in lbl.lower() for lbl in labels), f"noturno na memória (20h): {labels}"
    )
    _garante(
        not any("Técnico de som" == lbl for lbl in labels), f"técnico de som da fórmula: {labels}"
    )
    msg = q["message"]
    _garante("12 cantores" in msg, "mensagem sem '12 cantores'")
    _garante("2 horas" not in msg and "4 horas" not in msg, "coral sozinho listou durações")
    _garante(
        res["snapshot"]["coordenador_qty"] == 0,
        f"snapshot coordenador {res['snapshot']['coordenador_qty']}",
    )
    _garante(res["snapshot"]["coral"]["cantores"] == 12, "snapshot sem coral")


def cen_03_tecnica_da_contratante() -> None:
    q = _calcular(_payload([], {"cantores": 12, "tecnica": "cliente"}))["quote"]
    _iguais(q["total_1h"], 26750.0, "técnica da contratante")
    _garante(
        "por conta da contratante" in q["message"], "mensagem não avisa a técnica da contratante"
    )


def cen_04_limites() -> None:
    _iguais(
        _calcular(_payload([], {"cantores": 8, "tecnica": "manto"}))["quote"]["total_1h"],
        24900.0,
        "8 cantores",
    )
    _iguais(
        _calcular(_payload([], {"cantores": 14, "tecnica": "manto"}))["quote"]["total_1h"],
        36000.0,
        "14 cantores",
    )
    for n in (7, 15):
        r = _calcular(_payload([], {"cantores": n, "tecnica": "manto"}), esperado=400)
        campos = (r.get("error") or {}).get("fields") or {}
        _garante("coral" in campos, f"{n} cantores: erro sem campo coral: {r}")


def cen_05_com_personagens_fixo() -> None:
    sem = _calcular(_payload([BONECO]))["quote"]
    com = _calcular(_payload([BONECO], CORAL_12))["quote"]
    for i in range(4):
        _iguais(_totais(com)[i] - _totais(sem)[i], 32300.0, f"coral fixo na col {i}")
    _garante(com.get("valor_unico") is False, "com personagem não é valor único")
    # Duração extra (6h): o coral não escala.
    sem6 = _calcular(_payload([BONECO], duracao_custom=6))["quote"]["total_custom"]
    com6 = _calcular(_payload([BONECO], CORAL_12, duracao_custom=6))["quote"]["total_custom"]
    _iguais(com6 - sem6, 32300.0, "coral fixo na duração de 6h")
    # Nota fiscal incide sobre o coral.
    sem_nf = _calcular(_payload([BONECO], nota_fiscal=True))["quote"]["total_1h"]
    com_nf = _calcular(_payload([BONECO], CORAL_12, nota_fiscal=True))["quote"]["total_1h"]
    _iguais(com_nf - sem_nf, 32300.0 / 0.84, "NF sobre o coral", tol=0.03)


def cen_06_personalizado_multiplicador() -> None:
    corpo = _payload(
        [BONECO],
        CORAL_12,
        personalizado=True,
        personalizado_criterio="multiplicador",
        cust_mult_1h="2",
        cust_mult_2h="2",
        cust_mult_3h="2",
        cust_mult_4h="2",
    )
    q = _calcular(corpo)["quote"]
    base = q["cache_base"][0]
    _iguais(q["total_1h"], base * 2 + 32300.0, "multiplicador não multiplica o coral")


def cen_07_snapshot_e_historico() -> None:
    res = _calcular(_payload([BONECO], CORAL_12))
    r = _cliente("com").post("/api/orcamento/salvar", json=res)
    _garante(r.status_code == 201, f"salvar → {r.status_code}")
    oid = r.get_json()["id"]
    snap = json.loads(
        _no_banco("SELECT form_snapshot FROM orcamento_history WHERE id = :i", i=oid)[0][0]
    )
    _garante(
        snap.get("coral", {}).get("cantores") == 12, f"snapshot sem coral: {snap.get('coral')}"
    )
    _garante(snap["coral"].get("tecnica") == "manto", "snapshot sem a técnica")
    _iguais(snap["produtos_total"], 32300.0, "snapshot parte fixa")


def cen_08_sem_coral_neutro() -> None:
    a = _calcular(_payload([BONECO]))
    b = _calcular(_payload([BONECO], coral=None))
    _garante(_totais(a["quote"]) == _totais(b["quote"]), "sem coral muda o total")
    _garante(a["quote"].get("coral") is None, "quote.coral deveria ser None sem coral")
    _iguais(a["quote"]["produtos_total"], 0.0, "parte fixa zero sem coral")


def _corpo_coral(**mudar) -> dict:
    with app.app_context():
        base = copy.deepcopy(_cfg.load()["coral"])
    base.update(mudar)
    return base


def cen_09_salvar_config() -> None:
    sa = _cliente("sa")
    r = sa.post(
        "/api/orcamento/settings", json={"coral": _corpo_coral(cache_por_cantor=650, markup=2.4)}
    )
    _garante(
        r.status_code == 200, f"salvar coral → {r.status_code} {r.get_data(as_text=True)[:200]}"
    )
    salvo = _config_salva().get("coral") or {}
    _garante(
        salvo.get("cache_por_cantor") == 650 and salvo.get("markup") == 2.4, f"não gravou: {salvo}"
    )
    q = _calcular(_payload([], CORAL_12))["quote"]
    # (12×650 + 3500 + 12×140 + 540) × 2,4 = 13520 × 2,4 = 32448
    _iguais(q["total_1h"], 32448.0, "conta com a tabela editada")
    # DEVE falhar: mínimo acima do máximo e markup zero — nada gravado.
    r = sa.post("/api/orcamento/settings", json={"coral": _corpo_coral(min_cantores=15, markup=0)})
    _garante(r.status_code == 400, f"config inválida → {r.status_code}")
    campos = (r.get_json().get("error") or {}).get("fields") or {}
    _garante("coral.min_cantores" in campos and "coral.markup" in campos, f"campos: {campos}")
    _garante((_config_salva().get("coral") or {}).get("markup") == 2.4, "config inválida gravou")
    # DEVE falhar: Comercial não edita a tabela.
    r = _cliente("com").post("/api/orcamento/settings", json={"coral": _corpo_coral(markup=3)})
    _garante(r.status_code == 403, f"comercial salvou a tabela → {r.status_code}")


def cen_10_coral_desligado() -> None:
    r = _cliente("sa").post("/api/orcamento/settings", json={"coral": _corpo_coral(ativo=False)})
    _garante(r.status_code == 200, f"desligar → {r.status_code}")
    res = _calcular(_payload([], CORAL_12), esperado=400)
    _garante(
        "coral" in ((res.get("error") or {}).get("fields") or {}), f"desligado não recusou: {res}"
    )


def main() -> int:
    print("verify_362 — coral terceirizado")
    preparar()
    try:
        for nome, fn in (
            ("01 padrão do coral na config sem o bloco", cen_01_padrao_na_config),
            (
                "02 coral sozinho, técnica nossa = 32.300 valor único",
                cen_02_coral_sozinho_tecnica_nossa,
            ),
            ("03 técnica da contratante = 26.750", cen_03_tecnica_da_contratante),
            ("04 limites 8/14 e recusa 7/15", cen_04_limites),
            ("05 com personagem: fixo nas durações, 6h e NF", cen_05_com_personagens_fixo),
            (
                "06 personalizado multiplicador não multiplica o coral",
                cen_06_personalizado_multiplicador,
            ),
            ("07 snapshot no histórico", cen_07_snapshot_e_historico),
            ("08 sem coral = conta de hoje", cen_08_sem_coral_neutro),
            ("09 salvar tabela do coral (+ recusas)", cen_09_salvar_config),
            ("10 coral desligado recusa", cen_10_coral_desligado),
        ):
            cenario(nome, fn)
    finally:
        _gravar_config(estado.get("config_real"))
        with app.app_context():
            limpar()
        restaurou = _config_real() == estado.get("config_real")
        print(f"  {'OK   ' if restaurou else 'FALHA'}  config real restaurada (conexão separada)")
        if not restaurou:
            resultados.append(("config restaurada", "FALHA", ""))
    falhas = [r for r in resultados if r[1] == "FALHA"]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
