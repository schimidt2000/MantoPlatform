"""Verificação da feature 382, Entrega 1 — cotação do cartão sem link.

Cenários = tabela "Verificação" da spec (numeração dela). DEVEM falhar como recusa: 6 (valor inválido → 400),
8 (taxa inválida → 400, nada gravado), 9 (Casting → 403; sem sessão → 401) e 10 (Comercial grava a tabela → 403).

Não há efeito externo: a cotação não fala com a operadora e não manda e-mail (`MAIL_SUPPRESS_SEND` conferido
mesmo assim). A única escrita é o `pricing_config`, guardado cru no início e devolvido no `finally` por conexão
separada. Requisições HTTP FORA do `app_context`.

Rodar (PowerShell, a partir do worktree)::

    $env:DATABASE_URL = (Get-Content C:\\Users\\schim\\Desktop\\Manto_Platform\\.local-db-url -Raw).Trim()
    $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    python specs/382-cotacao-e-link-de-cartao/verify_382.py
"""

from __future__ import annotations

import json
import os
import sys
import traceback
from collections.abc import Callable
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
from app.constants import RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402

PREFIX = "__v382_"
SENHA = "verify-382-senha"
URL = "/api/cartao/cotacao"
TAXAS = [4.2, 6.09, 7.01, 7.91, 8.8, 9.67, 12.59, 13.42, 14.25, 15.06, 15.87, 16.66]
# A parcela arredonda para CIMA (conferido pelo dono no app da InfinitePay em 09/12/2026): em 12x a soma mostrada
# fica até 12 centavos acima da conta exata, e nunca abaixo — a Manto não recebe menos que o valor.
FOLGA_POR_PARCELA = Decimal("0.01")
# A divisão em Decimal tem 28 dígitos: a volta (total × (1 − taxa)) pode ficar um fio abaixo do valor exato.
FIO = Decimal("0.000001")

app = create_app()
app.config["TESTING"] = True
limiter.enabled = False

resultados: list[tuple[str, bool, str]] = []
estado: dict = {}
_externo = create_engine(os.environ["DATABASE_URL"], future=True)


# ── utilitários ─────────────────────────────────────────────────────────────────────────────────


def _no_banco(sql: str, **params):
    with _externo.connect() as conn:
        return conn.execute(text(sql), params).fetchall()


def _config_crua() -> str | None:
    linhas = _no_banco("SELECT pricing_config FROM site_settings WHERE id = 1")
    return linhas[0][0] if linhas else None


def _taxas_no_banco() -> list | None:
    cru = _config_crua()
    bloco = (json.loads(cru) if cru else {}).get("cartao") or {}
    return bloco.get("taxas")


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


def _usuario(chave: str, *papeis: str) -> None:
    user = User(name=f"{PREFIX}{chave}", email=_email(chave), is_active=True, has_access=True)
    user.set_password(SENHA)
    for p in papeis:
        user.roles.append(Role.query.filter_by(name=p).one())
    db.session.add(user)
    db.session.commit()


def _cliente(chave: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": _email(chave), "password": SENHA})
    _garante(r.status_code == 200, f"login {chave} → {r.status_code}")
    return c


def _linha(corpo: dict, parcelas: int) -> dict:
    return next(linha for linha in corpo["linhas"] if linha["parcelas"] == parcelas)


def preparar() -> None:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "e-mail sem trava neste ambiente")
        limpar_usuarios()
        _usuario("comercial", RoleName.COMERCIAL)
        _usuario("financeiro", RoleName.FINANCEIRO)
        _usuario("super", RoleName.SUPERADMIN)
        _usuario("casting", RoleName.CASTING)
    estado["config_crua"] = _config_crua()
    estado["tinha_linha"] = bool(_no_banco("SELECT 1 FROM site_settings WHERE id = 1"))


def limpar_usuarios() -> None:
    db.session.rollback()
    for u in User.query.filter(User.email.like(f"{PREFIX}%")).all():
        db.session.execute(text("DELETE FROM notifications WHERE user_id = :u"), {"u": u.id})
        u.roles.clear()
        db.session.delete(u)
    db.session.commit()


# ── núcleo ──────────────────────────────────────────────────────────────────────────────────────


def cen_01_cotacao_de_2000() -> None:
    from app.orcamento import cartao

    linhas = cartao.cotar(Decimal("2000"), TAXAS)
    _garante(len(linhas) == 12, f"esperava 12 linhas, vieram {len(linhas)}")
    _garante(
        [linha["parcelas"] for linha in linhas] == list(range(1, 13)), "parcelas fora de ordem"
    )
    # 1x e 12x são os dois valores que o dono leu no app da InfinitePay para R$ 2.000,00 (09/12/2026).
    _garante(linhas[0]["parcela"] == Decimal("2087.69"), f"1x = {linhas[0]['parcela']}")
    _garante(linhas[0]["total"] == Decimal("2087.69"), f"total de 1x = {linhas[0]['total']}")
    _garante(linhas[1]["parcela"] == Decimal("1064.85"), f"2x = {linhas[1]['parcela']}")
    _garante(linhas[11]["parcela"] == Decimal("199.99"), f"12x = {linhas[11]['parcela']}")
    _garante(linhas[11]["total"] == Decimal("2399.88"), f"total de 12x = {linhas[11]['total']}")
    # Conta que já fecha no centavo não sobe: R$ 958,00 a 4,2% são R$ 1.000,00 cravados.
    _garante(
        cartao.cotar(Decimal("958"), TAXAS)[0]["parcela"] == Decimal("1000.00"),
        "conta exata subiu um centavo",
    )
    _garante(
        cartao.TAXAS_PADRAO == TAXAS,
        "a tabela padrão não é a do plano 'Em 1 dia útil' de 08/12/2026",
    )


def cen_02_a_cliente_paga_a_taxa_inteira() -> None:
    from app.orcamento import cartao

    for valor in (Decimal("2000"), Decimal("350.90"), Decimal("18750")):
        for linha in cartao.cotar(valor, TAXAS):
            liquido = linha["total"] * (1 - Decimal(str(linha["taxa_pct"])) / 100)
            folga = FOLGA_POR_PARCELA * linha["parcelas"]
            _garante(
                -FIO <= liquido - valor <= folga,
                f"{valor} em {linha['parcelas']}x: a Manto receberia {liquido:.2f}",
            )


def cen_03_centavos_e_tabela_ausente() -> None:
    from app.orcamento import cartao, settings

    for linha in cartao.cotar(Decimal("1234.57"), TAXAS):
        for chave in ("parcela", "total"):
            _garante(isinstance(linha[chave], Decimal), f"{chave} não é Decimal")
            _garante(
                linha[chave] == linha[chave].quantize(Decimal("0.01")),
                f"{chave} com mais de 2 casas",
            )
        _garante(linha["total"] == linha["parcela"] * linha["parcelas"], "total ≠ parcela × n")
    try:
        cartao.cotar(2000.0, TAXAS)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("float entrou na conta")
    # Config gravada antes da 382, ou com o bloco estragado: a leitura devolve a tabela padrão inteira.
    for antigo in (
        {},
        {"cartao": None},
        {"cartao": {"taxas": [4.2, 6.09]}},
        {"cartao": {"taxas": ["x"] * 12}},
    ):
        _garante(
            cartao.normalizar(antigo.get("cartao"))["taxas"] == TAXAS,
            f"normalizar({antigo}) ≠ padrão",
        )
    with app.app_context():
        _garante(
            len(settings.load()["cartao"]["taxas"]) == 12, "settings.load() sem o bloco cartao"
        )


# ── API: cotação ────────────────────────────────────────────────────────────────────────────────


def cen_04_comercial_cota() -> None:
    r = _cliente("comercial").get(f"{URL}?valor=2000")
    _garante(r.status_code == 200, f"status {r.status_code}: {r.get_data(as_text=True)[:200]}")
    corpo = r.get_json()
    _garante(corpo["valor"] == 2000, f"valor {corpo['valor']}")
    _garante(len(corpo["linhas"]) == 12, "não vieram 12 linhas")
    _garante(_linha(corpo, 1)["parcela"] == 2087.69, f"1x {_linha(corpo, 1)}")
    _garante(_linha(corpo, 12)["total"] == 2399.88, f"12x {_linha(corpo, 12)}")
    msg = corpo["mensagem"]
    _garante("R$ 2.000,00" in msg and "1x de R$ 2.087,69" in msg, "mensagem sem a base ou sem 1x")
    _garante("12x de R$ 199,99 (total R$ 2.399,88)" in msg, "mensagem sem a linha de 12x")
    r = _cliente("comercial").get(f"{URL}?valor=1.234,57")
    _garante(
        r.status_code == 200 and r.get_json()["valor"] == 1234.57, "valor com vírgula recusado"
    )


def cen_05_financeiro_e_superadmin_cotam() -> None:
    for chave in ("financeiro", "super"):
        r = _cliente(chave).get(f"{URL}?valor=900")
        _garante(r.status_code == 200, f"{chave} → {r.status_code}")
        _garante(len(r.get_json()["linhas"]) == 12, f"{chave}: linhas")


def cen_06_valor_invalido() -> None:
    c = _cliente("comercial")
    for consulta in ("", "?valor=", "?valor=0", "?valor=-5", "?valor=abc", "?valor=1000000.01"):
        r = c.get(f"{URL}{consulta}")
        _garante(r.status_code == 400, f"'{consulta}' → {r.status_code}")
        erro = r.get_json()["error"]
        _garante("valor" in (erro.get("fields") or {}), f"'{consulta}': sem o campo valor")


# ── API: tabela de taxas ────────────────────────────────────────────────────────────────────────


def cen_07_superadmin_troca_a_taxa() -> None:
    c = _cliente("super")
    novas = list(TAXAS)
    novas[2] = 7.5
    r = c.post("/api/orcamento/settings", json={"cartao": {"taxas": novas}})
    _garante(r.status_code == 200, f"salvar → {r.status_code}: {r.get_data(as_text=True)[:200]}")
    _garante(_taxas_no_banco() == novas, f"no banco: {_taxas_no_banco()}")
    corpo = c.get(f"{URL}?valor=2000").get_json()
    _garante(_linha(corpo, 3)["taxa_pct"] == 7.5, f"3x usa {_linha(corpo, 3)['taxa_pct']}")
    _garante(_linha(corpo, 3)["parcela"] == 720.73, f"3x = {_linha(corpo, 3)['parcela']}")
    _garante(_linha(corpo, 2)["parcela"] == 1064.85, "2x mudou junto")
    # Tela aberta desde antes do deploy salva sem a chave: a tabela gravada fica.
    r = c.post("/api/orcamento/settings", json={})
    _garante(r.status_code == 200, f"salvar sem a chave → {r.status_code}")
    _garante(_taxas_no_banco() == novas, "salvar sem a chave apagou a tabela")
    _garante(
        c.get("/api/orcamento/settings").get_json()["settings"]["cartao"]["taxas"] == novas,
        "GET sem a tabela",
    )


def cen_08_taxa_invalida() -> None:
    c = _cliente("super")
    antes = _config_crua()
    casos: list[tuple[object, str]] = []
    for ruim in (0, 50, -1, "abc", None):
        taxas: list = list(TAXAS)
        taxas[2] = ruim
        casos.append(({"taxas": taxas}, "cartao.taxas.3"))
    casos.append(({"taxas": TAXAS[:11]}, "cartao.taxas"))
    casos.append(({"taxas": "4,2"}, "cartao.taxas"))
    casos.append(("lixo", "cartao.taxas"))
    for bloco, campo in casos:
        r = c.post("/api/orcamento/settings", json={"cartao": bloco})
        _garante(r.status_code == 400, f"{bloco} → {r.status_code}")
        campos = r.get_json()["error"].get("fields") or {}
        _garante(campo in campos, f"{bloco}: esperava o campo {campo}, vieram {list(campos)}")
    _garante(_config_crua() == antes, "tabela inválida gravou alguma coisa")


# ── RBAC ────────────────────────────────────────────────────────────────────────────────────────


def cen_09_casting_e_anonimo() -> None:
    r = _cliente("casting").get(f"{URL}?valor=2000")
    _garante(r.status_code == 403, f"Casting → {r.status_code}")
    r = app.test_client().get(f"{URL}?valor=2000")
    _garante(r.status_code == 401, f"sem sessão → {r.status_code}")


def cen_10_comercial_nao_grava() -> None:
    antes = _config_crua()
    r = _cliente("comercial").post(
        "/api/orcamento/settings", json={"cartao": {"taxas": [1.0] * 12}}
    )
    _garante(r.status_code == 403, f"Comercial → {r.status_code}")
    _garante(_config_crua() == antes, "o 403 gravou")


# ── limpeza ─────────────────────────────────────────────────────────────────────────────────────


def cen_11_limpeza() -> None:
    with _externo.begin() as conn:
        if estado.get("tinha_linha"):
            conn.execute(
                text("UPDATE site_settings SET pricing_config = :c WHERE id = 1"),
                {"c": estado.get("config_crua")},
            )
    with app.app_context():
        limpar_usuarios()
    _garante(_config_crua() == estado.get("config_crua"), "pricing_config diferente do de antes")
    _garante(
        not _no_banco("SELECT 1 FROM users WHERE email LIKE :p", p=f"{PREFIX}%"), "sobrou usuário"
    )


def main() -> int:
    print("Feature 382 (Entrega 1) — cotação do cartão")
    preparar()
    passos = [
        ("1. R$ 2.000,00: doze linhas, 1x 2.087,69, 12x 12 × 199,99", cen_01_cotacao_de_2000),
        (
            "2. total × (1 − taxa) devolve o valor (a cliente paga a taxa)",
            cen_02_a_cliente_paga_a_taxa_inteira,
        ),
        ("3. centavos, só Decimal, tabela ausente = padrão", cen_03_centavos_e_tabela_ausente),
        ("4. Comercial cota pela API (linhas e mensagem)", cen_04_comercial_cota),
        ("5. Financeiro e Superadmin cotam", cen_05_financeiro_e_superadmin_cotam),
        (
            "6. valor ausente, zero, negativo, texto, acima do teto (DEVE falhar: 400)",
            cen_06_valor_invalido,
        ),
        (
            "7. Superadmin troca a taxa de 3x; a cotação segue; sem a chave mantém",
            cen_07_superadmin_troca_a_taxa,
        ),
        (
            "8. taxa 0, 50, texto, onze linhas (DEVE falhar: 400, nada gravado)",
            cen_08_taxa_invalida,
        ),
        ("9. Casting e sem sessão (DEVE falhar: 403 e 401)", cen_09_casting_e_anonimo),
        ("10. Comercial grava a tabela (DEVE falhar: 403)", cen_10_comercial_nao_grava),
    ]
    try:
        for nome, fn in passos:
            cenario(nome, fn)
    finally:
        cenario("11. limpeza", cen_11_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
