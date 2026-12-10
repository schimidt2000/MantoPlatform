"""Verificação da 384 — o "BV" aparecia duas vezes no tipo do acréscimo das calculadoras.

A causa: `GET /api/orcamento/opcoes` já manda o BV dentro de `acrescimo_tipos`
(`acrescimo_tipos_list()` = salvos + BV + Outro, sem repetição) e as duas calculadoras
(`OrcamentoCalculadoraPage`, `EducaMantoCalculadoraPage`) somavam `acrescimo_tipo_bv` de novo.
A correção é só de tela: a lista vai como o servidor manda. Este verify prova o contrato:

 1. Superadmin: `acrescimo_tipos` traz o BV exatamente uma vez, e o `acrescimo_tipo_bv` está nela.
 2. Mesmo com "BV" salvo na lista das Configurações (o caso do espelho), o BV segue uma vez só.
 3. As duas telas passam `acrescimo_tipos` sem acrescentar o BV (leitura do fonte).
 4. Figurino não abre as opções da calculadora (403).                              (DEVE falhar)
 5. Limpeza (usuários descartáveis; `--manter` os deixa para abrir a tela).

Somente leitura, exceto os usuários descartáveis. Requisições FORA do `app_context`.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\384-bv-duplicado-acrescimos\\verify_384.py [--manter]
"""

from __future__ import annotations

import os
import sys
import traceback
from collections.abc import Callable
from pathlib import Path
from unittest import mock

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

from app import create_app, db, limiter  # noqa: E402
from app.constants import ACRESCIMO_TIPO_BV, RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402
from app.orcamento import settings as cfg  # noqa: E402

PREFIX = "__v384_"
SENHA = "verify-384-senha"
MANTER = "--manter" in sys.argv

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []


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


def _limpar_usuarios() -> None:
    with app.app_context():
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()


def _preparar() -> None:
    _limpar_usuarios()
    with app.app_context():
        for papel in (RoleName.SUPERADMIN, RoleName.FIGURINO):
            user = User(
                name=f"{PREFIX}{papel}",
                email=f"{PREFIX}{papel.lower()}@manto.local",
                is_active=True,
                has_access=True,
                must_change_password=False,
            )
            user.set_password(SENHA)
            user.roles.append(Role.query.filter_by(name=papel).one())
            db.session.add(user)
        db.session.commit()


def _cliente(papel: str):
    client = app.test_client()
    resp = client.post(
        "/api/auth/login",
        json={"email": f"{PREFIX}{papel.lower()}@manto.local", "password": SENHA},
    )
    _garante(
        resp.status_code == 200,
        f"login {papel}: {resp.status_code} {resp.get_data(as_text=True)[:200]}",
    )
    return client


def c1_superadmin_bv_uma_vez() -> None:
    resp = _cliente(RoleName.SUPERADMIN).get("/api/orcamento/opcoes")
    _garante(resp.status_code == 200, f"status {resp.status_code}")
    corpo = resp.get_json()
    tipos = corpo["acrescimo_tipos"]
    _garante(
        tipos.count(ACRESCIMO_TIPO_BV) == 1, f"BV {tipos.count(ACRESCIMO_TIPO_BV)}× em {tipos}"
    )
    _garante(corpo["acrescimo_tipo_bv"] in tipos, "o tipo do BV não está na lista")
    _garante(len(tipos) == len(set(tipos)), f"tipo repetido: {tipos}")


def c2_bv_salvo_nas_configuracoes() -> None:
    # O espelho traz "BV" salvo em `acrescimo_tipos`: o helper não pode repeti-lo.
    with app.app_context():
        base = cfg.load()
        salvo = {
            **base,
            "acrescimo_tipos": ["Hora extra", ACRESCIMO_TIPO_BV, "Taxa", ACRESCIMO_TIPO_BV],
        }
        with mock.patch.object(cfg, "load", return_value=salvo):
            tipos = cfg.acrescimo_tipos_list()
    _garante(
        tipos.count(ACRESCIMO_TIPO_BV) == 1, f"BV {tipos.count(ACRESCIMO_TIPO_BV)}× em {tipos}"
    )


def c3_telas_nao_somam_o_bv() -> None:
    paginas = REPO_ROOT / "frontend" / "apps" / "internal" / "src" / "pages"
    for nome in ("OrcamentoCalculadoraPage.tsx", "EducaMantoCalculadoraPage.tsx"):
        fonte = (paginas / nome).read_text(encoding="utf-8")
        _garante(
            "acrescimo_tipos, opcoes.data.acrescimo_tipo_bv]" not in fonte,
            f"{nome} ainda soma o BV",
        )
        _garante(
            "tipos={opcoes.data.acrescimo_tipos}" in fonte, f"{nome} não passa a lista do servidor"
        )


def c4_figurino_barrado() -> None:
    resp = _cliente(RoleName.FIGURINO).get("/api/orcamento/opcoes")
    _garante(resp.status_code == 403, f"figurino abriu as opções: {resp.status_code}")


print("verify_384 — BV uma vez só no tipo do acréscimo")
_preparar()
cenario("1. Superadmin: BV uma vez em acrescimo_tipos", c1_superadmin_bv_uma_vez)
cenario("2. BV salvo nas Configurações não se repete", c2_bv_salvo_nas_configuracoes)
cenario("3. As duas calculadoras não somam o BV", c3_telas_nao_somam_o_bv)
cenario("4. Figurino barrado nas opções (DEVE falhar → 403)", c4_figurino_barrado)
if MANTER:
    print(f"  (--manter: usuários {PREFIX}* ficam; senha {SENHA})")
else:
    cenario("5. Limpeza", _limpar_usuarios)

falhas = [r for r in resultados if not r[1]]
print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} cenários OK")
sys.exit(1 if falhas else 0)
