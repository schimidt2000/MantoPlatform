"""Verify da feature 385 — no celular, o menu vira uma barra de ícones embaixo.

A feature não tem backend: o que pode quebrar é a regra de quais ícones cada pessoa vê, qual acende
e se o atalho do papel aponta para algo que o menu esconde. São funções puras de TypeScript em
`navigation.tsx`. Como o `verify_367.py`, este verify empacota o arquivo com o esbuild (que já vem
com o Vite), executa no Node para uma matriz de pessoas e confere o resultado aqui. Não usa banco
(plan.md, Rastreamento de complexidade).

Uso (da raiz do repositório)::

    PYTHONUTF8=1 python specs/385-barra-inferior-celular/verify_385.py
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
INTERNAL = RAIZ / "frontend" / "apps" / "internal"
TEMP = INTERNAL / ".verify_385"
ESBUILD = RAIZ / "frontend" / "node_modules" / "esbuild" / "bin" / "esbuild"

# data-model.md: o atalho esperado para quem tem um papel só (com os sinais que liberam a tela).
ATALHO_ESPERADO = {
    "SUPERADMIN": "novo-evento",
    "COMERCIAL": "novo-evento",
    "FINANCEIRO": "pagamentos",
    "CASTING": "talents",
    "FIGURINO": "figurinos",
    "MARKETING": "marketing-painel",
    "ARTISTA_3D": "3d-fila",
    "REVENDEDOR_EDUCAMANTO": "educamanto",
    "ENSAIO": None,
}

ENTRADA_JS = r"""
import * as menu from "../src/lib/navigation.tsx";

const PAPEIS = [
  ["SUPERADMIN"], ["COMERCIAL"], ["FINANCEIRO"], ["CASTING"], ["FIGURINO"], ["ENSAIO"],
  ["MARKETING"], ["ARTISTA_3D"], ["REVENDEDOR_EDUCAMANTO"],
  ["COMERCIAL", "FINANCEIRO"], ["COMERCIAL", "CASTING"], ["FINANCEIRO", "FIGURINO"],
  ["REVENDEDOR_EDUCAMANTO", "ENSAIO"], ["CASTING", "FIGURINO", "MARKETING"],
];
const VER_COMO = ["CASTING", "FIGURINO", "COMERCIAL", "FINANCEIRO", "ENSAIO", "MARKETING", "ARTISTA_3D"];
const BOOLS = [false, true];
const CAMINHOS = ["/", "/agenda", "/events/123", "/events/new", "/financeiro/pagamentos", "/talents",
  "/figurinos", "/admin/logs", "/educamanto", "/rota/que/nao/existe"];
const TERMOS = ["pagam", "agenda", "talent", "figur", "log"];

function pessoa(nome, roles, impersonating, f) {
  const real = roles.includes("SUPERADMIN");
  return {
    nome,
    user: {
      id: 1, name: nome, email: "x@x", roles,
      is_superadmin: real && !impersonating, is_real_superadmin: real, impersonating,
      is_educamanto_responsavel: f.educa, conversas_ligadas: f.conversas,
      bate_ponto: f.ponto, pode_gerir_rh: f.rh,
    },
  };
}

const pessoas = [];
for (const conversas of BOOLS) for (const ponto of BOOLS) for (const rh of BOOLS) for (const educa of BOOLS) {
  const f = { conversas, ponto, rh, educa };
  const sufixo = `c${+conversas}p${+ponto}r${+rh}e${+educa}`;
  for (const roles of PAPEIS) pessoas.push(pessoa(`${roles.join("+")}|${sufixo}`, roles, null, f));
  for (const alvo of VER_COMO) pessoas.push(pessoa(`SUPERADMIN como ${alvo}|${sufixo}`, ["SUPERADMIN"], alvo, f));
}

const saida = [];
for (const { nome, user } of pessoas) {
  saida.push({
    nome,
    enderecos: menu.enderecosDoMenu(user),
    chaves: menu.linhasDoMenu(user).map((l) => l.key),
    novoEvento: menu.acaoNovoEvento(user, "/") !== null,
    atalho: menu.atalhoDoPapel(user),
    barra: Object.fromEntries(CAMINHOS.map((c) => [c, menu.barraDoCelular(user, c)])),
    titulo: Object.fromEntries(CAMINHOS.map((c) => [c, menu.tituloDaPagina(user, c)])),
    secoes: menu.buildNavSections(user, "/").map((s) => ({ label: s.label ?? null, itens: s.items.map((i) => i.href) })),
    busca: Object.fromEntries(TERMOS.map((t) => [t, menu.buscarNoMenu(user, t).map((r) => r.href)])),
  });
}
console.log(JSON.stringify(saida));
"""

_falhas: list[str] = []


def checar(condicao: bool, texto: str) -> None:
    """Registra e imprime o resultado de uma asserção."""
    print(f"  [{'PASS' if condicao else 'FAIL'}] {texto}")
    if not condicao:
        _falhas.append(texto)


def rodar(comando: list[str], onde: Path) -> str:
    """Executa um comando e devolve a saída; falha de execução encerra o verify com o erro."""
    feito = subprocess.run(comando, cwd=onde, capture_output=True, text=True, encoding="utf-8")
    if feito.returncode != 0:
        print(f"FALHOU: {' '.join(comando[:3])} …\n{feito.stderr.strip()[-1500:]}")
        raise SystemExit(1)
    return feito.stdout


def coletar() -> list[dict]:
    """Empacota `navigation.tsx`, executa no Node e devolve o JSON por pessoa."""
    TEMP.mkdir(exist_ok=True)
    (TEMP / "entrada.mjs").write_text(ENTRADA_JS, encoding="utf-8")
    rodar(
        [
            "node",
            str(ESBUILD),
            str(TEMP / "entrada.mjs"),
            "--bundle",
            "--platform=node",
            "--format=esm",
            "--jsx=automatic",
            "--log-level=error",
            '--define:process.env.NODE_ENV="production"',
            f"--outfile={TEMP / 'saida.mjs'}",
        ],
        RAIZ,
    )
    return json.loads(rodar(["node", str(TEMP / "saida.mjs")], RAIZ))


def pessoa(dados: list[dict], nome: str) -> dict:
    """Uma pessoa da matriz pelo nome exato."""
    return next(p for p in dados if p["nome"] == nome)


def chaves_da_barra(p: dict, caminho: str = "/") -> list[str]:
    """As chaves dos itens da barra da pessoa no caminho dado."""
    return [i["key"] for i in p["barra"][caminho]]


def ativo(p: dict, caminho: str) -> list[str]:
    """As chaves acesas na barra da pessoa no caminho dado."""
    return [i["key"] for i in p["barra"][caminho] if i["active"]]


def atalho_fora_do_menu(p: dict) -> bool:
    """O atalho aponta para algo que o menu de hoje não mostra a essa pessoa?"""
    atalho = p["atalho"]
    if atalho is None:
        return False
    if atalho["key"] == "novo-evento":
        return not p["novoEvento"]
    return atalho["href"] not in p["enderecos"]


def cenarios(dados: list[dict]) -> None:
    """Os oito cenários da spec."""
    print(f"\n1. Início e Agenda ({len(dados)} pessoas)")
    sem = [
        p["nome"]
        for p in dados
        if ("home" in p["chaves"]) != ("home" in chaves_da_barra(p))
        or ("agenda" in p["chaves"]) != ("agenda" in chaves_da_barra(p))
    ]
    checar(not sem, f"Início e Agenda na barra quando o menu os mostra {sem[:2] or ''}")
    revendedor = pessoa(dados, "REVENDEDOR_EDUCAMANTO|c0p0r0e0")
    checar(
        "home" not in chaves_da_barra(revendedor),
        "revendedor (sem Início no menu) não tem Início na barra",
    )

    print("\n2. Buscar e Mais")
    sem = [
        p["nome"]
        for p in dados
        if [i.get("acao") for i in p["barra"]["/"]][-2:] != ["buscar", "mais"]
    ]
    checar(not sem, f"Buscar e Mais são sempre os dois últimos {sem[:2] or ''}")
    tamanhos = {len(p["barra"]["/"]) for p in dados}
    checar(tamanhos <= {4, 5}, f"a barra tem 4 ou 5 itens: {sorted(tamanhos)}")

    print("\n3. Item aceso")
    sa = pessoa(dados, "SUPERADMIN|c1p1r1e0")
    fin = pessoa(dados, "FINANCEIRO|c0p0r0e0")
    checar(
        ativo(sa, "/events/123") == ["agenda"],
        f"/events/123 acende a Agenda: {ativo(sa, '/events/123')}",
    )
    checar(ativo(sa, "/") == ["home"], "/ acende o Início")
    checar(
        ativo(fin, "/financeiro/pagamentos") == ["pagamentos"],
        "/financeiro/pagamentos acende o atalho do Financeiro",
    )
    checar(ativo(sa, "/admin/logs") == ["mais"], "/admin/logs (só no Mais) acende o Mais")
    checar(ativo(sa, "/events/new") == ["novo-evento"], "/events/new acende o '+' e não a Agenda")
    varios = [p["nome"] for p in dados for c in p["barra"] if len(ativo(p, c)) > 1]
    checar(not varios, f"no máximo um item aceso {varios[:2] or ''}")

    print("\n4. Atalho por papel (papel único)")
    for papel, esperado in ATALHO_ESPERADO.items():
        # Sinais ligados (e=educa, c=conversas): o revendedor só vê o EducaManto com `educa`.
        p = pessoa(dados, f"{papel}|c1p1r1e1")
        obtido = p["atalho"]["key"] if p["atalho"] else None
        checar(obtido == esperado, f"{papel} → {esperado} (veio {obtido})")
    ensaio = pessoa(dados, "ENSAIO|c0p0r0e0")
    checar(len(ensaio["barra"]["/"]) == 4, "Ensaio fica com 4 ícones, sem buraco")

    print("\n5. Precedência e 'Ver como'")
    casos = {
        "COMERCIAL+FINANCEIRO|c1p1r1e1": "novo-evento",
        "COMERCIAL+CASTING|c1p1r1e1": "novo-evento",
        "FINANCEIRO+FIGURINO|c1p1r1e1": "pagamentos",
        "CASTING+FIGURINO+MARKETING|c1p1r1e1": "talents",
        "SUPERADMIN como FIGURINO|c1p1r1e1": "figurinos",
        "SUPERADMIN como CASTING|c1p1r1e1": "talents",
        "SUPERADMIN como ENSAIO|c1p1r1e1": None,
    }
    for nome, esperado in casos.items():
        p = pessoa(dados, nome)
        obtido = p["atalho"]["key"] if p["atalho"] else None
        checar(obtido == esperado, f"{nome.split('|')[0]} → {esperado} (veio {obtido})")

    print("\n6. Atalho nunca abre o que o menu esconde (o controle DEVE ser pego)")
    fora = [p["nome"] for p in dados if atalho_fora_do_menu(p)]
    checar(not fora, f"todo atalho está no menu da pessoa {fora[:2] or ''}")
    casting = pessoa(dados, "CASTING|c0p0r0e0")
    mutado = {**casting, "atalho": {"key": "pagamentos", "href": "/financeiro/pagamentos"}}
    checar(atalho_fora_do_menu(mutado), "controle: Casting com atalho Pagamentos é acusado")
    barra_fora = [
        p["nome"]
        for p in dados
        for i in p["barra"]["/"]
        if i.get("href") and i["href"] not in p["enderecos"] and i["href"] != "/agenda"
    ]
    checar(
        not barra_fora, f"nenhum item da barra fora dos endereços do menu {barra_fora[:2] or ''}"
    )

    print("\n7. O Mais traz o menu inteiro")
    # A folha desenha o mesmo `buildNavSections` que a sidebar; basta que ele siga não vazio e que a
    # barra não tire nada de lá.
    vazias = [p["nome"] for p in dados if not p["secoes"]]
    checar(not vazias, f"toda pessoa tem menu no Mais {vazias[:2] or ''}")
    sumiu = [
        p["nome"]
        for p in dados
        if {h for s in p["secoes"] for h in s["itens"]} - set(p["enderecos"])
    ]
    checar(not sumiu, f"o Mais só mostra endereços do menu {sumiu[:2] or ''}")

    print("\n8. Busca e título")
    checar(
        sa["busca"]["pagam"][:1] == ["/financeiro/pagamentos"],
        f"'pagam' leva a Pagamentos: {sa['busca']['pagam']}",
    )
    checar(casting["busca"]["pagam"] == [], "Casting não acha Pagamentos")
    checar(sa["titulo"]["/"] == "Início", f"título de / = Início ({sa['titulo']['/']})")
    checar(sa["titulo"]["/agenda"] == "Agenda", "título de /agenda = Agenda")
    checar(sa["titulo"]["/events/123"] == "Agenda", "título de um evento = Agenda")
    checar(
        sa["titulo"]["/admin/logs"] == "Administração",
        f"título de /admin/logs = Administração ({sa['titulo']['/admin/logs']})",
    )
    checar(sa["titulo"]["/rota/que/nao/existe"] == "Manto", "rota desconhecida = Manto")


def main() -> int:
    """Roda os cenários e devolve o código de saída."""
    try:
        cenarios(coletar())
    finally:
        shutil.rmtree(TEMP, ignore_errors=True)
    print(f"\n{'VERDE' if not _falhas else 'VERMELHO'}: {len(_falhas)} falha(s)")
    for texto in _falhas:
        print(f"  - {texto}")
    return 1 if _falhas else 0


if __name__ == "__main__":
    sys.exit(main())
