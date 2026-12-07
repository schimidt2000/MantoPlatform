"""Verify da feature 378 — CSV de Pix em lote do Cora na Planilha de Pagamentos (só front).

O botão monta o CSV no navegador com `frontend/apps/internal/src/lib/coraCsv.ts`. Este verify
empacota esse MESMO módulo com o esbuild do frontend (`cora_runner.ts`) e o roda no node.

Cenários:
  1. Chave Pix: telefone, CPF, CNPJ, e-mail e aleatória, com e sem o tipo gravado; chave
     impossível volta nula (DEVE falhar: CPF com dígito errado, texto solto, 9 dígitos).
  2. Valor: centavos → "12345.67", sem erro de ponto flutuante (0,10 + 0,20 = 0.30).
  3. Lote sintético: um Pix por chave, somado em centavos; pago, zerado, sem chave e chave
     inválida ficam de fora com o motivo; cabeçalho exato, CRLF, nome com vírgula entre aspas.
  4. O que entra: sem seleção, só os pendentes (No banco e futuro ficam fora); com seleção,
     a seleção inteira menos o que já está pago.
  5. Dados reais do manto_local: a planilha de cada mês (via API, como a tela) gera um lote
     em que toda chave tem forma de chave Pix, nenhuma chave se repete, o total bate com a soma
     dos itens que entraram e todo pendente está no arquivo OU na lista de fora.
  6. RBAC da fonte: sem papel financeiro, `GET /api/financeiro/pagamentos` é 403 (DEVE falhar).
  7. Gabarito (se o arquivo existir em Downloads): as chaves do lote do 13º de 05/12, montado
     à mão, saem iguais às que o módulo gera a partir do cadastro.

Rodar (da raiz do repo):
  $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'; $env:MANTO_SEM_THREADS = '1'
  .venv\\Scripts\\python.exe specs\\378-csv-pix-cora\\verify_378.py
"""

from __future__ import annotations

import csv
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import traceback
from collections.abc import Callable
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if "DATABASE_URL" not in os.environ:
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text().strip()

from app import create_app, db  # noqa: E402
from app.constants import RoleName  # noqa: E402
from app.models import Role, User  # noqa: E402

PREFIX = "__v378_"
SENHA = "verify-378-senha"
GABARITO = Path.home() / "Downloads" / "pix-lote-cora-05-12-2026.csv"
MESES_REAIS = ["2026-10", "2026-11", "2026-12"]

app = create_app()
app.config["TESTING"] = True
app.config["RATELIMIT_ENABLED"] = False

resultados: list[tuple[str, bool, str]] = []
_bundle: dict[str, Path] = {}


def cenario(nome: str, fn: Callable[[], None]) -> None:
    try:
        fn()
        resultados.append((nome, True, ""))
        print(f"  OK     {nome}")
    except Exception as exc:  # noqa: BLE001 — harness: registra e segue
        with app.app_context():
            db.session.rollback()
        resultados.append((nome, False, traceback.format_exc().strip().splitlines()[-1]))
        print(f"  FALHA  {nome}: {exc}")


def _garante(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


# ─── Ponte para o módulo TS ─────────────────────────────────────────────────────────────────


def _empacota() -> Path:
    if "js" in _bundle:
        return _bundle["js"]
    saida = Path(tempfile.mkdtemp(prefix="v378_")) / "cora_runner.mjs"
    esbuild = (
        REPO_ROOT
        / "frontend"
        / "node_modules"
        / ".bin"
        / ("esbuild.cmd" if os.name == "nt" else "esbuild")
    )
    r = subprocess.run(
        [
            str(esbuild),
            str(Path(__file__).with_name("cora_runner.ts")),
            "--bundle",
            "--platform=node",
            "--format=esm",
            f"--outfile={saida}",
            "--log-level=error",
        ],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT / "frontend",
    )
    _garante(r.returncode == 0, f"esbuild falhou: {r.stderr.strip()[:400]}")
    _bundle["js"] = saida
    return saida


def _roda(entrada: dict) -> dict:
    r = subprocess.run(
        ["node", str(_empacota())],
        input=json.dumps(entrada),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    _garante(r.returncode == 0, f"node falhou: {r.stderr.strip()[:400]}")
    return json.loads(r.stdout)


# ─── Referência em Python (independente do TS) ──────────────────────────────────────────────


def _cpf_ok(d: str) -> bool:
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for n in (9, 10):
        soma = sum(int(d[i]) * (n + 1 - i) for i in range(n))
        if (soma * 10) % 11 % 10 != int(d[n]):
            return False
    return True


CHAVE_OK = re.compile(
    r"^(\+55\d{10,11}|\d{11}|\d{14}|[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)+"
    r"|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$"
)


def _item(
    tipo: str,
    id_: int,
    valor: float,
    chave: str,
    tipo_chave: str = "",
    status: str = "nao_pago",
    futuro: bool = False,
    nome: str = "Fulana",
    data: str = "2026-12-05",
) -> dict:
    return {
        "type": tipo,
        "id": id_,
        "date": data,
        "event_title": None,
        "event_id": None,
        "copy_label": None,
        "sublabel": None,
        "person_name": nome,
        "amount": valor,
        "pix_key": chave,
        "pix_key_type": tipo_chave,
        "status": status,
        "is_future": futuro,
    }


# ─── Cenários ───────────────────────────────────────────────────────────────────────────────


def c1_chaves() -> None:
    _garante(_cpf_ok("12345678909"), "referência: 123.456.789-09 é CPF válido")
    celular = "11987654320"
    _garante(not _cpf_ok(celular), "referência: o celular de teste não pode ser CPF válido")
    casos = [
        (("11987654320", "Telefone"), "+5511987654320"),
        (("(11) 98765-4320", "Telefone"), "+5511987654320"),
        (("+55 11 98765-4320", ""), "+5511987654320"),
        (("5511987654320", ""), "+5511987654320"),
        ((celular, ""), "+5511987654320"),  # 11 dígitos sem tipo, CPF inválido, 3º dígito 9
        (("1133334444", ""), "+551133334444"),  # fixo
        (("123.456.789-09", "CPF"), "12345678909"),
        (("12345678909", ""), "12345678909"),  # 11 dígitos sem tipo, CPF válido → CPF
        (("11.222.333/0001-81", "CNPJ"), "11222333000181"),
        (("11222333000181", ""), "11222333000181"),
        (("Ana.Souza@Gmail.com ", "e-mail"), "ana.souza@gmail.com"),
        (("ana souza - ana@x.com.br", "E-mail"), "ana@x.com.br"),
        (
            ("1A2B3C4D-1A2B-4C3D-8E9F-0A1B2C3D4E5F", "Chave aleatória"),
            "1a2b3c4d-1a2b-4c3d-8e9f-0a1b2c3d4e5f",
        ),
        # Tipo gravado errado: "CPF" num celular — vale a forma da chave.
        ((celular, "CPF"), "+5511987654320"),
        # DEVEM falhar (nulas):
        (("123.456.789-00", "CPF"), None),
        (("12345678900", ""), None),
        (("pix no nome dela", ""), None),
        (("123456789", ""), None),
        (("", "CPF"), None),
    ]
    saida = _roda({"chaves": [list(c) for c, _ in casos]})["chaves"]
    erros = [
        f"{c!r} → {s!r} (esperado {e!r})" for (c, e), s in zip(casos, saida, strict=True) if s != e
    ]
    _garante(not erros, "; ".join(erros))


def c2_valores() -> None:
    saida = _roda({"valores": [0, 5, 30, 100, 2500000, 1234567, 748334]})["valores"]
    _garante(
        saida == ["0.00", "0.05", "0.30", "1.00", "25000.00", "12345.67", "7483.34"], f"{saida}"
    )
    # 0,10 + 0,20 em reais (ponto flutuante dá 0.30000000000000004) somado pelo lote.
    lote = _roda(
        {
            "lote": {
                "selecionados": [],
                "visiveis": [
                    _item("cache", 1, 0.1, "11987654320", "Telefone"),
                    _item("cache", 2, 0.2, "11987654320", "Telefone"),
                ],
            }
        }
    )
    _garante(lote["linhas"][0]["centavos"] == 30, f"{lote['linhas']}")
    _garante(lote["csv"].splitlines()[1].split(",")[2] == "0.30", lote["csv"])


def c3_lote_sintetico() -> None:
    visiveis = [
        _item("cache", 1, 300, "11987654320", "Telefone", nome="Ana, a Fada", data="2026-12-01"),
        _item("cache", 2, 250.5, "(11) 98765-4320", "", nome="Ana, a Fada", data="2026-12-03"),
        _item("salary", 3, 1725, "123.456.789-09", "CPF", nome="João Ninguém"),
        _item("cache", 4, 100, "", "", nome="Sem Chave"),
        _item("cache", 5, 100, "pix no nome dela", "", nome="Chave Ruim"),
        _item("salary", 6, 0, "12345678909", "CPF", nome="Todo Adiantado"),
    ]
    r = _roda({"lote": {"selecionados": [], "visiveis": visiveis}})
    _garante(len(r["linhas"]) == 2, f"esperava 2 Pix, veio {r['linhas']}")
    ana, joao = r["linhas"]
    _garante(ana["itens"] == ["cache-1", "cache-2"] and ana["centavos"] == 55050, f"{ana}")
    _garante(ana["descricao"] == "Cache 01/12 + 03/12", f"descrição {ana['descricao']!r}")
    _garante(joao["chave"] == "12345678909" and joao["descricao"] == "Salario 05/12", f"{joao}")
    _garante(r["totalCentavos"] == 55050 + 172500, f"total {r['totalCentavos']}")
    fora = {f["item"]: f["motivo"] for f in r["deFora"]}
    _garante(
        fora == {"cache-4": "sem_chave", "cache-5": "chave_invalida", "salary-6": "sem_valor"},
        f"{fora}",
    )

    texto = r["csv"]
    _garante(texto.startswith("nome,chave,valor,descricao\r\n"), "cabeçalho/CRLF")
    _garante(
        texto.endswith("\r\n") and "\n" not in texto.replace("\r\n", ""), "fim de linha só CRLF"
    )
    _garante(not texto.startswith("﻿"), "sem BOM")
    linhas = list(csv.reader(io.StringIO(texto)))
    _garante(
        linhas[1] == ["Ana, a Fada", "+5511987654320", "550.50", "Cache 01/12 + 03/12"],
        f"{linhas[1]}",
    )
    _garante(
        linhas[2] == ["João Ninguém", "12345678909", "1725.00", "Salario 05/12"], f"{linhas[2]}"
    )


def c4_o_que_entra() -> None:
    visiveis = [
        _item("cache", 1, 100, "11987654320", "Telefone"),
        _item("cache", 2, 100, "11987654321", "Telefone", status="no_banco"),
        _item("cache", 3, 100, "11987654322", "Telefone", futuro=True),
        _item("cache", 4, 100, "11987654323", "Telefone", status="pago"),
    ]
    sem_selecao = _roda({"lote": {"selecionados": [], "visiveis": visiveis}})
    _garante(sem_selecao["itens"] == ["cache-1"], f"sem seleção entrou {sem_selecao['itens']}")
    com_selecao = _roda({"lote": {"selecionados": visiveis[1:], "visiveis": visiveis}})
    _garante(
        [linha["itens"] for linha in com_selecao["linhas"]] == [["cache-2"], ["cache-3"]],
        f"{com_selecao['linhas']}",
    )
    _garante(
        com_selecao["deFora"] == [{"item": "cache-4", "motivo": "pago"}], f"{com_selecao['deFora']}"
    )


def _usuario(sufixo: str, papel: str | None) -> str:
    with app.app_context():
        email = f"{PREFIX}{sufixo}@manto.local"
        user = User.query.filter_by(email=email).first()
        if user is None:
            user = User(name=f"{PREFIX}{sufixo}", email=email, is_active=True, has_access=True)
            db.session.add(user)
        user.set_password(SENHA)
        user.roles.clear()
        if papel:
            user.roles.append(Role.query.filter_by(name=papel).one())
        db.session.commit()
        return email


def _cliente(email: str):
    c = app.test_client()
    r = c.post("/api/auth/login", json={"email": email, "password": SENHA})
    _garante(r.status_code == 200, f"login {email} → {r.status_code}")
    return c


def _planilha(c, mes: str) -> list[dict]:
    r = c.get(f"/api/financeiro/pagamentos?month={mes}")
    _garante(r.status_code == 200, f"planilha {mes} → {r.status_code}")
    return r.get_json()["items"]


def c5_dados_reais() -> None:
    c = _cliente(_usuario("fin", RoleName.FINANCEIRO))
    for mes in MESES_REAIS:
        itens = _planilha(c, mes)
        r = _roda({"lote": {"selecionados": [], "visiveis": itens}})
        por_chave = {f"{i['type']}-{i['id']}": i for i in itens}
        pendentes = {
            k for k, i in por_chave.items() if i["status"] == "nao_pago" and not i["is_future"]
        }
        no_arquivo = {k for linha in r["linhas"] for k in linha["itens"]}
        de_fora = {f["item"] for f in r["deFora"]}
        _garante(set(r["itens"]) == pendentes, f"{mes}: entrou algo que não é pendente")
        _garante(
            no_arquivo | de_fora == pendentes and not (no_arquivo & de_fora),
            f"{mes}: pendente sumiu",
        )
        chaves = [linha["chave"] for linha in r["linhas"]]
        _garante(len(chaves) == len(set(chaves)), f"{mes}: chave repetida")
        _garante(
            all(
                "," not in linha["descricao"] and len(linha["descricao"]) <= 140
                for linha in r["linhas"]
            ),
            f"{mes}: descrição com vírgula ou acima de 140 caracteres",
        )
        ruins = [ch for ch in chaves if not CHAVE_OK.match(ch)]
        _garante(not ruins, f"{mes}: chave com forma inválida {ruins[:3]}")
        cpfs_ruins = [ch for ch in chaves if len(ch) == 11 and ch.isdigit() and not _cpf_ok(ch)]
        _garante(not cpfs_ruins, f"{mes}: CPF com dígito errado")
        soma = sum(round(por_chave[k]["amount"] * 100) for k in no_arquivo)
        _garante(soma == r["totalCentavos"], f"{mes}: total {r['totalCentavos']} ≠ soma {soma}")
        _garante(
            len(list(csv.reader(io.StringIO(r["csv"])))) == len(r["linhas"]) + 1,
            f"{mes}: linhas do CSV",
        )
        motivos: dict[str, int] = {}
        for f in r["deFora"]:
            motivos[f["motivo"]] = motivos.get(f["motivo"], 0) + 1
        print(
            f"         {mes}: {len(pendentes)} pendentes → {len(r['linhas'])} Pix, "
            f"R$ {r['totalCentavos'] / 100:,.2f}; de fora: {motivos or 'nenhum'}"
        )


def c6_rbac() -> None:
    c = _cliente(_usuario("sem_papel", None))
    r = c.get("/api/financeiro/pagamentos?month=2026-12")
    _garante(r.status_code == 403, f"sem papel financeiro deveria ser 403, veio {r.status_code}")


def c7_gabarito() -> None:
    if not GABARITO.exists():
        print("         (gabarito de 05/12 ausente em Downloads: cenário sem conferência)")
        return
    with GABARITO.open(encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    _garante(
        list(linhas[0].keys()) == ["nome", "chave", "valor", "descricao"], "cabeçalho do gabarito"
    )
    c = _cliente(_usuario("fin", RoleName.FINANCEIRO))
    salarios = [
        i for i in _planilha(c, "2026-12") if i["type"] == "salary" and i["date"] == "2026-12-05"
    ]
    # Todos já estão pagos: seleciona como se fossem pendentes, só para comparar as chaves.
    for i in salarios:
        i["status"] = "nao_pago"
    r = _roda({"lote": {"selecionados": salarios, "visiveis": []}})
    geradas = {linha["chave"] for linha in r["linhas"]}
    faltando = [linha["nome"] for linha in linhas if linha["chave"] not in geradas]
    _garante(not faltando, f"chaves do gabarito que o módulo não gera: {len(faltando)}")
    print(f"         {len(linhas)} chaves do lote de 05/12 conferem com o cadastro")


def c_limpeza() -> None:
    with app.app_context():
        db.session.rollback()
        for user in User.query.filter(User.email.like(f"{PREFIX}%")).all():
            user.roles.clear()
            db.session.delete(user)
        db.session.commit()
        _garante(
            User.query.filter(User.email.like(f"{PREFIX}%")).count() == 0,
            "usuário descartável sobrou",
        )


def main() -> int:
    with app.app_context():
        _garante(app.config.get("MAIL_SUPPRESS_SEND") is True, "e-mail não está travado")
    print("verify_378 — CSV de Pix em lote do Cora")
    try:
        cenario("1. chave Pix normalizada (e chave impossível recusada)", c1_chaves)
        cenario("2. valor em centavos, sem erro de ponto flutuante", c2_valores)
        cenario(
            "3. lote sintético: agrupa, separa o que fica de fora, CSV exato", c3_lote_sintetico
        )
        cenario("4. o que entra: pendentes sem seleção, seleção menos pagos", c4_o_que_entra)
        cenario("5. planilha real do manto_local", c5_dados_reais)
        cenario("6. RBAC: sem papel financeiro, a planilha é 403", c6_rbac)
        cenario("7. gabarito: chaves do lote de 05/12", c7_gabarito)
    finally:
        cenario("limpeza", c_limpeza)
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
