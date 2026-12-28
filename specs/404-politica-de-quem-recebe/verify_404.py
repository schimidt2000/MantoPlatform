"""Verificação da 404 — quem recebe cada novidade, por evidência.

Sem banco e sem rede: chama as funções de `scripts/novidades.py` e o próprio script contra o
histórico do repositório::

    PYTHONUTF8=1 python specs/404-politica-de-quem-recebe/verify_404.py

Saída: 0 = tudo OK; 1 = algum cenário falhou.
"""

from __future__ import annotations

import copy
import io
import json
import sys
import tempfile
from contextlib import redirect_stdout
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts"))

import novidades as nv  # noqa: E402

TABELA = {
    "itens": {
        "900-coisa": {
            "titulo": "Coisa", "peso": "muda", "evidencia": "_CAN_DELETE",
            "para": {"vendas": "video+texto", "maria-gabriella": "texto"},
        },
        "901-conserto": {
            "titulo": "Conserto", "peso": "correcao", "evidencia": "todo celular",
            "mais": {"titulo": "Conserto"}, "para": {"vendas": "mais", "maria-gabriella": "texto"},
        },
    }
}
LISTA = [{"num": "900", "titulo": "coisa"}, {"num": "901", "titulo": "conserto"}]


def _conferir(tabela: dict, lista: list[dict] = LISTA) -> list[str]:
    with tempfile.TemporaryDirectory() as pasta:
        arquivo = Path(pasta) / "d.json"
        arquivo.write_text(json.dumps(tabela), encoding="utf-8")
        with redirect_stdout(io.StringIO()):
            return nv.conferir(arquivo, lista)


def c1_papeis_da_spec() -> None:
    linhas = nv.rbac_da_spec(nv.pasta_da_spec("399"))
    assert nv.papeis_do_texto(linhas) == ["CASTING", "FIGURINO", "FINANCEIRO", "SUPERADMIN"], linhas
    assert nv.papeis_do_texto(["- toda pessoa com acesso ao sistema"]) == ["TODOS"]


def c2_portao_pelo_nome() -> None:
    assert nv.portoes()["_CAN_REQUEST_DELETE"] == {"COMERCIAL", "SUPERADMIN"}, nv.portoes()
    assert nv.papeis_dos_portoes("if not _can_request_delete():") == {"COMERCIAL", "SUPERADMIN"}
    assert nv.papeis_dos_portoes("_can_request_deletexyz") == set(), "casou com nome que só começa igual"


def c3_so_linha_nova() -> None:
    diff = "+++ b/app/x.py\n-    RoleName.MARKETING\n+    RoleName.CASTING\n+  hasRole(user, \"FIGURINO\", \"SUPERADMIN\")\n"
    assert nv.papeis_do_diff(diff) == ["CASTING", "FIGURINO", "SUPERADMIN"], nv.papeis_do_diff(diff)


def c4_historico_real() -> None:
    # a 392 (18/12) e o conserto 374b já publicados: a evidência sai do histórico, sem palpite
    lista = {i["num"]: i for i in nv.mudancas("f5752372", "0e2a18ca")}
    assert "392" in lista and lista["392"]["evidencia"]["destinos"], lista.keys()


def c5_tabela_boa() -> None:
    assert _conferir(TABELA) == []


def c6_deve_falhar() -> None:
    casos = {
        "não está na tabela": lambda t: t["itens"].pop("901-conserto"),
        "falta a evidência": lambda t: t["itens"]["900-coisa"].pop("evidencia"),
        "a Maria Gabriella recebe tudo": lambda t: t["itens"]["900-coisa"]["para"].pop("maria-gabriella"),
        "vídeo só para o que muda": lambda t: t["itens"]["900-coisa"].update(peso="ajuda"),
        "não existe": lambda t: t["itens"]["900-coisa"]["para"].update(financeiro="texto"),
        "não tem a linha": lambda t: t["itens"]["901-conserto"].pop("mais"),
        "nenhum vídeo": lambda t: t["itens"]["901-conserto"]["para"].update(casting="mais"),
    }
    for trecho, estraga in casos.items():
        tabela = copy.deepcopy(TABELA)
        estraga(tabela)
        problemas = _conferir(tabela)
        assert any(trecho in p for p in problemas), f"não acusou {trecho!r}: {problemas}"


def c7_tetos() -> None:
    tabela = copy.deepcopy(TABELA)
    for n in range(3):
        tabela["itens"][f"91{n}-v"] = {"titulo": f"V{n}", "peso": "muda", "evidencia": "x",
                                       "para": {"vendas": "video", "maria-gabriella": "video"}}
    problemas = _conferir(tabela)
    assert any("vendas: 4 vídeos" in p for p in problemas) and any("vendas: 4 itens" in p for p in problemas), problemas
    assert not any(p.startswith("maria-gabriella") for p in problemas), "a Maria Gabriella não tem teto"


CENARIOS = [
    ("1. papéis saem da seção RBAC da spec", c1_papeis_da_spec),
    ("2. portão citado pelo nome vira papel", c2_portao_pelo_nome),
    ("3. só a linha nova do diff conta", c3_so_linha_nova),
    ("4. evidência no histórico real", c4_historico_real),
    ("5. tabela certa passa", c5_tabela_boa),
    ("6. DEVE FALHAR: sete tabelas erradas", c6_deve_falhar),
    ("7. tetos por grupo", c7_tetos),
]

if __name__ == "__main__":
    falhas = 0
    for nome, cenario in CENARIOS:
        try:
            cenario()
            print(f"  OK     {nome}")
        except Exception as e:  # noqa: BLE001 — o verify conta a falha e segue
            falhas += 1
            print(f"  FALHA  {nome}: {type(e).__name__}: {e}")
    print(f"\n{len(CENARIOS) - falhas}/{len(CENARIOS)} cenários OK")
    raise SystemExit(1 if falhas else 0)
