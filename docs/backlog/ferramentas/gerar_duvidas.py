"""Gera docs/backlog/DUVIDAS.md a partir da seção 7 de cada plano em docs/backlog/.

Só leitura dos planos; a fonte de cada dúvida e de cada resposta continua sendo o plano (uma fonte
por fato). A resposta do dono vale na linha "**Resposta do dono:**" do plano; o que for escrito só
no DUVIDAS.md some na próxima geração. A ordem do bloco "Responda agora" vem de `proximas.txt`
(um código por linha, `#` comenta); as já respondidas saem dele sozinhas.

Regerar sempre que um plano mudar a seção 7. Uso (da raiz do repositório):
    PYTHONUTF8=1 .venv/Scripts/python.exe docs/backlog/ferramentas/gerar_duvidas.py
"""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PROXIMAS = Path(__file__).resolve().parent / "proximas.txt"
IGNORAR = {"MODELO.md", "README.md", "DUVIDAS.md", "ENCAVALAMENTO.md"}
EM_BRANCO = "_(em branco)_"

RE_Q = re.compile(r"^### (Q\d+)\s*[—-]\s*(.+?)\s*$")


def secao7(texto: str) -> str:
    inicio = texto.find("## 7.")
    if inicio < 0:
        return ""
    fim = texto.find("\n## 8.", inicio)
    return texto[inicio : fim if fim > 0 else len(texto)]


def paragrafo(bloco: str, rotulo: str) -> str:
    """Texto do parágrafo que começa em **rótulo:**, juntando as linhas até a linha em branco."""
    m = re.search(r"(?m)^\*\*" + re.escape(rotulo) + r":\*\*[ \t]*(.*)$", bloco)
    if not m:
        return ""
    linhas = [m.group(1).strip()]
    for ln in bloco[m.end() :].splitlines()[1:]:
        if not ln.strip():
            break
        linhas.append(ln.strip())
    return " ".join(x for x in linhas if x)


def duvidas(arquivo: Path):
    texto = arquivo.read_text(encoding="utf-8")
    titulo = next(
        (ln[2:].strip() for ln in texto.splitlines() if ln.startswith("# ")), arquivo.stem
    )
    titulo = titulo.replace(" — plano e dúvidas", "")
    saida = []
    for parte in re.split(r"(?m)^(?=### Q\d+)", secao7(texto)):
        m = RE_Q.match(parte.splitlines()[0]) if parte.strip() else None
        if not m:
            continue
        resposta = paragrafo(parte, "Resposta do dono")
        saida.append(
            {
                "id": m.group(1),
                "pergunta": m.group(2),
                "porque": paragrafo(parte, "Por que importa"),
                "recomendado": paragrafo(parte, "Recomendado"),
                "opcoes": [
                    ln.strip()
                    for ln in parte.splitlines()
                    if re.match(r"^\|\s*[A-E]\s*\|", ln.strip())
                ],
                "resposta": "" if resposta.startswith(EM_BRANCO) else resposta,
                "leitura": paragrafo(parte, "Leitura"),
            }
        )
    return titulo, saida


def proximas() -> list[str]:
    if not PROXIMAS.exists():
        return []
    codigos = []
    for ln in PROXIMAS.read_text(encoding="utf-8").splitlines():
        ln = ln.split("#", 1)[0].strip()
        if ln:
            codigos.append(ln)
    return codigos


itens = []
for arquivo in sorted(RAIZ.glob("*.md")):
    if arquivo.name in IGNORAR:
        continue
    titulo, lista = duvidas(arquivo)
    itens.append((arquivo.stem.split("-")[0], titulo, arquivo.name, lista))

todas = {f"{item}-{q['id']}": q for item, _, _, lista in itens for q in lista}
abertas = [c for c, q in todas.items() if not q["resposta"]]
respondidas = [c for c, q in todas.items() if q["resposta"]]

saida = [
    "# Dúvidas de implementação",
    "",
    "> **Gerado** a partir da seção 7 de cada plano em `docs/backlog/` — a fonte é o plano. Responda",
    '> no chat pelo código (`1c-Q1: A`; "ok" aceita o recomendado; pode explicar com as suas',
    '> palavras): a resposta é gravada na linha "Resposta do dono" do plano, e este arquivo é regerado.',
    "",
    f"**{len(todas)} dúvidas** em {len(itens)} itens: **{len(respondidas)} respondidas**,"
    f" **{len(abertas)} abertas**.",
    "",
]

fila = [c for c in proximas() if c in todas and not todas[c]["resposta"]]
desconhecidas = [c for c in proximas() if c not in todas]
if fila:
    saida += [
        "## Responda agora",
        "",
        "As que destravam as próximas noites da ordem recomendada (`ENCAVALAMENTO.md`, seção 7),",
        "na ordem. As outras abertas podem vir enquanto essas são construídas.",
        "",
    ]
    saida += [f"- **{c}** — {todas[c]['pergunta']}" for c in fila]
    saida.append("")
if desconhecidas:
    saida.append(f"_(códigos em `proximas.txt` que não existem mais: {', '.join(desconhecidas)})_")
    saida.append("")

saida += ["## Por item", ""]
for item, titulo, nome, lista in itens:
    n_resp = sum(1 for q in lista if q["resposta"])
    saida.append(
        f"- **{item}** — {titulo}: {len(lista) - n_resp} aberta(s), {n_resp} respondida(s)"
        f" → [{nome}]({nome})"
    )
saida.append("")

saida += ["## Abertas", ""]
for item, titulo, nome, lista in itens:
    abertas_item = [q for q in lista if not q["resposta"]]
    if not abertas_item:
        continue
    saida += [f"### {item} — {titulo}", "", f"Plano: [{nome}]({nome}) · seção 7", ""]
    for q in abertas_item:
        saida += [f"#### {item}-{q['id']} — {q['pergunta']}", ""]
        if q["porque"]:
            saida += [f"**Por que importa:** {q['porque']}", ""]
        if q["recomendado"]:
            saida += [f"**Recomendado:** {q['recomendado']}", ""]
        if q["opcoes"]:
            saida += ["| Opção | Descrição |", "|---|---|", *q["opcoes"], ""]

if respondidas:
    saida += ["## Respondidas", ""]
    for item, titulo, nome, lista in itens:
        resp_item = [q for q in lista if q["resposta"]]
        if not resp_item:
            continue
        saida += [f"### {item} — {titulo}", "", f"Plano: [{nome}]({nome}) · seção 7", ""]
        for q in resp_item:
            saida += [f"#### {item}-{q['id']} — {q['pergunta']}", ""]
            saida += [f"**Resposta:** {q['resposta']}", ""]
            if q["leitura"]:
                saida += [f"**Leitura:** {q['leitura']}", ""]

(RAIZ / "DUVIDAS.md").write_text("\n".join(saida).rstrip() + "\n", encoding="utf-8")
print(
    f"DUVIDAS.md: {len(todas)} dúvidas em {len(itens)} itens"
    f" ({len(respondidas)} respondidas, {len(abertas)} abertas; {len(fila)} na fila)"
)
