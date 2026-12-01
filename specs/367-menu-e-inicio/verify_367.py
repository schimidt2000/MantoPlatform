"""Verify da feature 367 — menu lateral na ordem do fluxo e Início como caixa de entrada.

A feature não tem backend: o que pode quebrar é a regra de quem vê o quê no menu e a ordem das filas
do Início, que são funções puras de TypeScript. Este verify empacota com o esbuild (que já vem com
o Vite) o menu DE ANTES — lido do git, no commit-base da branch — e o menu NOVO, mais
`lib/filasDoInicio.ts`, executa os dois no Node para uma matriz de pessoas e confere o resultado
aqui. Não usa banco (plan.md, Rastreamento de complexidade).

Uso (da raiz do repositório)::

    PYTHONUTF8=1 python specs/367-menu-e-inicio/verify_367.py
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
INTERNAL = RAIZ / "frontend" / "apps" / "internal"
TEMP = INTERNAL / ".verify_367"
ESBUILD = RAIZ / "frontend" / "node_modules" / "esbuild" / "bin" / "esbuild"
MENU = "frontend/apps/internal/src/lib/navigation.tsx"
# Commit de onde a branch nasceu (363 com a `main` de 30/11). SHA fixo: segue existindo após o merge.
COMMIT_BASE = "c46ce20a"

# Endereços que o menu de antes não listava e que viraram aba: já eram atalho dentro da página-mãe,
# com o mesmo gate dela no servidor. Só valem para quem alcançava a mãe.
ABAS_QUE_ERAM_ATALHO = {"/clientes/parceiros": "/clientes", "/rh/configuracao": "/rh"}
# Feature 365 (mesmo lote): para quem vê "Gerenciar catálogo", a licença dos temas mora lá (visão
# Licença) e a aba "Temas" do Marketing sai do menu. Não é perda: o conteúdo mudou de casa. O menu
# de antes (COMMIT_BASE) ainda mostrava "Temas" ao Superadmin.
ABSORVIDOS_POR_OUTRA_TELA = {"/marketing/temas": "/admin/catalogo"}
# O catálogo público é outra SPA: não tem rota no app interno.
FORA_DO_APP = {"/catalogo/"}
GRUPOS_ESPERADOS = ["Comercial", "Elenco e produção", "Marketing", "Financeiro", "Sistema"]
# Palavras que mantêm maiúscula no meio do rótulo (nome próprio e termo de domínio).
MAIUSCULAS_PERMITIDAS = {"EducaManto", "PIX", "NFC", "RH", "3D"}
LIMITE_SUPERADMIN = 28
LIMITE_COMERCIAL = 19

ENTRADA_JS = r"""
import * as antes from "./menu_antes.tsx";
import * as novo from "../src/lib/navigation.tsx";
import * as filas from "../src/lib/filasDoInicio.ts";

const PAPEIS = [
  ["SUPERADMIN"], ["COMERCIAL"], ["FINANCEIRO"], ["CASTING"], ["FIGURINO"], ["ENSAIO"],
  ["MARKETING"], ["ARTISTA_3D"], ["REVENDEDOR_EDUCAMANTO"],
  ["COMERCIAL", "FINANCEIRO"], ["REVENDEDOR_EDUCAMANTO", "ENSAIO"],
];
const VER_COMO = ["CASTING", "FIGURINO", "COMERCIAL", "FINANCEIRO", "ENSAIO"];
const BOOLS = [false, true];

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

const TERMOS = ["logs", "historico", "painel financeiro", "pagamentos", "usuarios", "rh", "fin", "a"];
const CAMINHOS = ["/orcamento", "/virtuais/producao", "/clientes/123", "/gastos", "/marketing/painel"];

const saida = { pessoas: [], filas: {} };
for (const { nome, user } of pessoas) {
  const secoesAntes = antes.buildNavSections(user, "/");
  const secoes = novo.buildNavSections(user, "/");
  const linhas = novo.linhasDoMenu(user);
  saida.pessoas.push({
    nome,
    antes: secoesAntes.flatMap((s) => s.items.map((i) => i.href)),
    novo: novo.enderecosDoMenu(user),
    grupos: secoes.map((s) => s.label ?? null),
    itens: secoes.flatMap((s) => s.items.map((i) => ({ label: i.label, href: i.href }))),
    acao: novo.acaoNovoEvento(user, "/"),
    destaque: novo.itemEmDestaque(user, "/"),
    destaqueNoEvento: novo.itemEmDestaque(user, "/events/123")?.active ?? null,
    linhas: linhas.map((l) => ({ label: l.label, rotulo: l.rotulo, href: l.href })),
    busca: Object.fromEntries(TERMOS.map((t) => [t, novo.buscarNoMenu(user, t).map((r) => ({ label: r.label, href: r.href }))])),
    quatroLetras: linhas.filter((l) => !novo.buscarNoMenu(user, l.rotulo.slice(0, 4)).some((r) => r.href === l.href)).map((l) => l.label),
    abas: Object.fromEntries(CAMINHOS.map((c) => {
      const a = novo.abasDaPagina(user, c);
      return [c, a ? a.abas.map((x) => ({ label: x.label, href: x.href, active: x.active })) : null];
    })),
  });
}

const F = (key, count, urgent, extra = {}) => ({ key, label: key, count, urgent, ...extra });
const misto = [
  F("notas", 0, 0), F("casting", 9, 3), F("confirmacoes", 11, 0), F("figurino", 0, 0),
  F("comercial", 14, 5), F("contratos", 0, 0, { falhou: true }), F("sem_valor", 0, 0, { emDia: false }),
  F("formularios", 3, 0), F("desempenho", 0, 0, { consulta: true }),
];
const soPendentes = [F("figurino", 0, 0), F("confirmacoes", 2, 0), F("formularios", 1, 0)];
const tudoEmDia = [F("figurino", 0, 0), F("ensaio", 0, 0), F("dispensados", 4, 0, { consulta: true })];
const chaves = (o) => ({
  urgentes: o.urgentes.map((f) => f.key), pendentes: o.pendentes.map((f) => f.key),
  emDia: o.emDia.map((f) => f.key), consulta: o.consulta.map((f) => f.key),
});
const oMisto = filas.organizarFilas(misto);
const oPend = filas.organizarFilas(soPendentes);
const oDia = filas.organizarFilas(tudoEmDia);
saida.filas = {
  misto: chaves(oMisto), soPendentes: chaves(oPend), tudoEmDia: chaves(oDia),
  padraoMisto: filas.filaPadrao(oMisto), padraoPendentes: filas.filaPadrao(oPend), padraoEmDia: filas.filaPadrao(oDia),
  efetivaValida: filas.filaEfetiva("formularios", oMisto),
  efetivaEmDia: filas.filaEfetiva("figurino", oMisto),
  efetivaConsulta: filas.filaEfetiva("desempenho", oMisto),
  efetivaDesconhecida: filas.filaEfetiva("nao_existe", oMisto),
  efetivaDesconhecidaEmDia: filas.filaEfetiva("nao_existe", oDia),
  efetivaSemParametro: filas.filaEfetiva(null, oMisto),
};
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


def coletar() -> dict:
    """Empacota o menu de antes, o novo e as filas, executa no Node e devolve o JSON."""
    TEMP.mkdir(exist_ok=True)
    antes = rodar(["git", "show", f"{COMMIT_BASE}:{MENU}"], RAIZ)
    (TEMP / "menu_antes.tsx").write_text(antes, encoding="utf-8")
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


def perdas(antes: set[str], novo: set[str]) -> set[str]:
    """Endereços que a pessoa alcançava e deixou de alcançar (salvo o que outra tela dela absorveu)."""
    return {
        e
        for e in antes - novo
        if not (e in ABSORVIDOS_POR_OUTRA_TELA and ABSORVIDOS_POR_OUTRA_TELA[e] in novo)
    }


def sobras(antes: set[str], novo: set[str]) -> set[str]:
    """Endereços novos que não são aba de uma página-mãe que a pessoa já alcançava."""
    return {
        e
        for e in novo - antes
        if not (e in ABAS_QUE_ERAM_ATALHO and ABAS_QUE_ERAM_ATALHO[e] in antes)
    }


def pessoa(dados: dict, nome: str) -> dict:
    """Uma pessoa da matriz pelo nome exato."""
    return next(p for p in dados["pessoas"] if p["nome"] == nome)


def rotulo_em_caixa_de_frase(rotulo: str) -> bool:
    """Só a primeira palavra começa com maiúscula, salvo nome próprio e termo de domínio."""
    palavras = rotulo.split()
    return all(
        not palavra[:1].isupper() or palavra in MAIUSCULAS_PERMITIDAS for palavra in palavras[1:]
    )


def cenarios_do_menu(dados: dict) -> None:
    """Cenários 1 a 5 e 9: paridade, estrutura, rotas e busca."""
    todas = dados["pessoas"]
    print(f"\n1. Paridade por pessoa ({len(todas)} pessoas)")
    com_perda = {p["nome"]: sorted(perdas(set(p["antes"]), set(p["novo"]))) for p in todas}
    com_perda = {n: e for n, e in com_perda.items() if e}
    checar(not com_perda, f"ninguém perde endereço {dict(list(com_perda.items())[:3]) or ''}")
    so_marketing = [p for p in todas if p["nome"].startswith("MARKETING|")]
    checar(
        bool(so_marketing) and all("/marketing/temas" in p["novo"] for p in so_marketing),
        "365: quem é só do Marketing segue com a aba Temas",
    )
    superadmins = [p for p in todas if p["nome"].startswith("SUPERADMIN|")]
    checar(
        all("/marketing/temas" not in p["novo"] and "/admin/catalogo" in p["novo"] for p in superadmins),
        "365: o Superadmin acha a licença em Gerenciar catálogo, sem a aba Temas",
    )

    print("\n2. Nada a mais")
    com_sobra = {p["nome"]: sorted(sobras(set(p["antes"]), set(p["novo"]))) for p in todas}
    com_sobra = {n: e for n, e in com_sobra.items() if e}
    checar(not com_sobra, f"ninguém ganha endereço {dict(list(com_sobra.items())[:3]) or ''}")

    print("\n3. Cenários que DEVEM falhar")
    casting = pessoa(dados, "CASTING|c1p1r0e0")
    checar("/financeiro" not in casting["novo"], "Casting não alcança o Painel financeiro")
    checar(casting["busca"]["painel financeiro"] == [], "busca do Casting por 'painel financeiro' vem vazia")
    checar(casting["busca"]["pagamentos"] == [], "busca do Casting por 'pagamentos' vem vazia")
    sa = pessoa(dados, "SUPERADMIN|c1p1r1e0")
    mutado = set(sa["novo"]) - {"/admin/logs"}
    checar(perdas(set(sa["antes"]), mutado) == {"/admin/logs"}, "mutação: tirar /admin/logs do menu novo é acusado como perda")
    checar(sobras(set(sa["antes"]), set(sa["novo"]) | {"/rota/inventada"}) == {"/rota/inventada"}, "mutação: endereço inventado é acusado como sobra")

    print("\n4. Estrutura")
    comercial = pessoa(dados, "COMERCIAL|c1p1r0e0")
    checar(sa["grupos"] == [None, *GRUPOS_ESPERADOS], f"grupos do Superadmin na ordem do fluxo: {sa['grupos']}")
    # FR-014: o botão da Agenda conta como item; o "+" e a busca não.
    total_sa = len(sa["itens"]) + (1 if sa["destaque"] else 0)
    total_comercial = len(comercial["itens"]) + (1 if comercial["destaque"] else 0)
    checar(total_sa <= LIMITE_SUPERADMIN, f"Superadmin vê {total_sa} itens (≤ {LIMITE_SUPERADMIN})")
    checar(total_comercial <= LIMITE_COMERCIAL, f"Comercial vê {total_comercial} itens (≤ {LIMITE_COMERCIAL})")
    checar(comercial["grupos"][1] == "Comercial", "primeiro grupo com nome da Comercial é 'Comercial'")
    esperados = ["Conversas", "Orçamentos", "Vendas", "Clientes", "Formulários", "EducaManto", "Loja virtual", "Catálogo"]
    nomes = [i["label"] for i in comercial["itens"]]
    checar(all(e in nomes for e in esperados), "grupo Comercial traz os oito itens da spec")
    repetidos = [p["nome"] for p in todas if len({i["label"] for i in p["itens"]}) != len(p["itens"])]
    checar(not repetidos, f"nenhum rótulo repetido no mesmo menu {repetidos[:2] or ''}")
    rotulos = {linha["rotulo"] for p in todas for linha in p["linhas"]} | {i["label"] for p in todas for i in p["itens"]}
    fora_da_caixa = sorted(r for r in rotulos if not rotulo_em_caixa_de_frase(r))
    checar(not fora_da_caixa, f"rótulos em caixa de frase {fora_da_caixa or ''}")
    checar(sa["acao"] is not None and sa["acao"]["href"] == "/events/new", "Superadmin tem o '+' de 'Novo evento'")
    checar(casting["acao"] is None, "Casting não tem o '+' de 'Novo evento'")
    sem_destaque = [p["nome"] for p in todas if not p["destaque"] or p["destaque"]["href"] != "/agenda"]
    checar(not sem_destaque, f"o botão em destaque é a Agenda, para todo mundo {sem_destaque[:2] or ''}")
    agenda_repetida = [p["nome"] for p in todas if any(i["href"] == "/agenda" for i in p["itens"])]
    checar(not agenda_repetida, f"a Agenda não se repete na lista de itens {agenda_repetida[:2] or ''}")
    checar(sa["destaqueNoEvento"] is True, "dentro de um evento o botão da Agenda fica marcado")
    checar([a["label"] for a in sa["abas"]["/orcamento"]] == ["Calculadora", "Histórico", "Preços"], "Orçamentos: três abas para o Superadmin")
    checar([a["label"] for a in comercial["abas"]["/orcamento"]] == ["Calculadora", "Histórico"], "Orçamentos: duas abas para a Comercial")
    checar(casting["abas"]["/virtuais/producao"] is None, "Casting em Gravações: uma aba só, sem barra")
    checar(casting["abas"]["/gastos"] is None, "Casting em Gastos: sem barra de abas")
    checar(sa["abas"]["/clientes/123"] is None, "página de detalhe não tem barra de abas")
    ver_como = pessoa(dados, "SUPERADMIN como COMERCIAL|c1p1r1e0")
    nomes_ver_como = [i["label"] for i in ver_como["itens"]]
    checar("Meu ponto" in nomes_ver_como and "RH" in nomes_ver_como, "'Ver como' mantém Meu ponto e RH (papel real)")
    checar("Administração" not in nomes_ver_como, "'Ver como: Comercial' não mostra Administração")
    revendedor = pessoa(dados, "REVENDEDOR_EDUCAMANTO|c0p0r0e0")
    checar(sorted(set(revendedor["novo"])) == sorted(set(revendedor["antes"])), "revendedor: exatamente os endereços de antes")

    print("\n5. Rotas")
    rotas = set(re.findall(r'path="([^"]+)"', (INTERNAL / "src" / "App.tsx").read_text(encoding="utf-8")))
    usados = {e for p in todas for e in p["novo"]} - FORA_DO_APP
    checar(usados <= rotas, f"todo endereço do menu existe em App.tsx {sorted(usados - rotas) or ''}")

    print("\n9. Busca")
    achou = {r["label"]: r["href"] for r in sa["busca"]["logs"]}
    checar(achou.get("Administração › Logs") == "/admin/logs", "'logs' encontra 'Administração › Logs'")
    historicos = {r["label"] for r in comercial["busca"]["historico"]}
    checar({"Orçamentos › Histórico", "EducaManto › Histórico"} <= historicos, "'historico' (sem acento) encontra as duas abas")
    vazou = [p["nome"] for p in todas for r in sum(p["busca"].values(), []) if r["href"] not in p["novo"]]
    checar(not vazou, f"a busca nunca devolve o que a pessoa não vê {vazou[:2] or ''}")
    sem_quatro = {p["nome"]: p["quatroLetras"] for p in todas if p["quatroLetras"]}
    checar(not sem_quatro, f"todo item e aba aparece com as quatro primeiras letras {dict(list(sem_quatro.items())[:2]) or ''}")


def cenarios_das_filas(dados: dict) -> None:
    """Cenários 6 a 8: ordem das filas, fila padrão e `?fila=` desconhecida."""
    f = dados["filas"]
    print("\n6. Ordem das filas")
    checar(f["misto"]["urgentes"] == ["casting", "comercial", "contratos"], f"urgentes e falhas primeiro, na ordem de entrada: {f['misto']['urgentes']}")
    checar(f["misto"]["pendentes"] == ["confirmacoes", "sem_valor", "formularios"], f"pendentes depois (0 que não é 'em dia' conta): {f['misto']['pendentes']}")
    checar(f["misto"]["emDia"] == ["notas", "figurino"], f"em dia por último: {f['misto']['emDia']}")
    checar(f["misto"]["consulta"] == ["desempenho"], "consulta fica à parte")

    print("\n7. Fila padrão")
    checar(f["padraoMisto"] == "casting", "com urgência: a primeira urgente")
    checar(f["padraoPendentes"] == "confirmacoes", "sem urgência: a primeira pendente")
    checar(f["padraoEmDia"] is None, "tudo em dia: nenhuma (consulta não abre sozinha)")

    print("\n8. ?fila=")
    checar(f["efetivaValida"] == "formularios", "fila pedida e existente é respeitada")
    checar(f["efetivaEmDia"] == "figurino", "fila em dia pode ser aberta pelo nome")
    checar(f["efetivaConsulta"] == "desempenho", "entrada de consulta pode ser aberta")
    checar(f["efetivaDesconhecida"] == "casting", "fila desconhecida cai na padrão")
    checar(f["efetivaDesconhecidaEmDia"] is None, "fila desconhecida com tudo em dia: nenhuma")
    checar(f["efetivaSemParametro"] == "casting", "sem parâmetro: a padrão")


def main() -> int:
    """Roda os nove cenários e devolve o código de saída."""
    try:
        dados = coletar()
        cenarios_do_menu(dados)
        cenarios_das_filas(dados)
    finally:
        shutil.rmtree(TEMP, ignore_errors=True)
    print(f"\n{'VERDE' if not _falhas else 'VERMELHO'}: {len(_falhas)} falha(s)")
    for texto in _falhas:
        print(f"  - {texto}")
    return 1 if _falhas else 0


if __name__ == "__main__":
    sys.exit(main())
