"""Verificação da 359 — `docs/` como vault do Obsidian e as proteções do git.

Não toca banco nem sobe o Flask: confere arquivos, links e o gancho de segredos.

Cenários (spec §Verificação):
 1. Todo link Markdown relativo de `docs/` abre (fora o registro histórico e os templates).
 2. Os arquivos movidos estão no lugar novo e nenhum arquivo vivo cita o caminho velho.
 3. As seções §1–§6 do docs/04 estão inteiras nas notas de regras de negócio e o 04 aponta para elas.
 4. O índice de specs está em dia com as pastas de `specs/` (`indice_specs.py --conferir`).
 5. Toda nota de decisão tem Contexto, Decisão e Consequências e está no índice de decisões.
 6. `00-inicio.md` chega a todas as pastas e notas novas.
 7. Templates de decisão e de spec existem com as seções.
 8. CLAUDE.md, docs/00 §10 e a constituição apontam para regras de negócio e decisões.
 9. `.gitignore`: segredo e estado do Obsidian ignorados; exemplo e config do vault versionados.
10. Claude não lê `.env`, tokens nem `.railway-db-url*` (deny no `.claude/settings.json`).
11. O gancho barra segredo de verdade num repositório descartável.                    (DEVE falhar)
12. O gancho deixa passar o que não é segredo (banco local, `<senha>`, `.env.example`).
13. `scripts/novidades.py` continua achando as entradas do docs/03.

Rodar (PowerShell, na raiz)::

    $env:PYTHONUTF8 = '1'; .venv\\Scripts\\python.exe specs\\359-docs-vault-obsidian\\verify_359.py
"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from collections.abc import Callable
from pathlib import Path
from urllib.parse import unquote

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[2]
DOCS = RAIZ / "docs"

# A `main` no momento em que a 359 saiu dela: a referência do docs/04 antes da divisão.
BASE_ANTES = "551dad44"

MOVIDOS = {
    "EspecificacoesEducamanto.md": "regras-de-negocio",
    "planos.md": "regras-de-negocio",
    "PARADA_REMOCAO_JINJA.md": "decisoes",
    "CONTINGENCIA_RENDER.md": "decisoes",
    "PLANO_REMOCAO_JINJA.md": "specs",
    "PLANO_EXTRACAO_CALENDAR.md": "specs",
    "PLANO_CRM_PROPRIO.md": "specs",
    "PLANO_BACKLOG_SETEMBRO.md": "specs",
}
REGRAS = {
    1: "agenda-e-eventos.md",
    2: "financeiro.md",
    3: "gastos.md",
    4: "loja-virtual.md",
    5: "portal-do-artista.md",
    6: "demais-dominios.md",
}
# Registro histórico (append-only), mensagens já enviadas e o blueprint de produção mantêm o
# caminho de quando foram escritos; a spec 296 narra a mudança de `docs/planos.md` daquela época.
HISTORICOS = (
    "docs/03_HISTORICO_MUTACOES.md",
    "docs/historico/",
    "docs/archive/",
    "docs/novidades/",
    "render.yaml",
    "specs/296-revisao-harness/spec.md",
    "specs/359-docs-vault-obsidian/",
)
SEM_CONFERIR_LINK = (
    "03_HISTORICO_MUTACOES.md",
    "historico/",
    "archive/",
    "novidades/",
    "templates/",
)
DECISOES_ANTIGAS = {"README.md", "PARADA_REMOCAO_JINJA.md", "CONTINGENCIA_RENDER.md"}

_LINK = re.compile(r"(?<!!)\[[^\]\n]*\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
_CERCA = re.compile(r"^\s*(```|~~~)")

resultados: list[tuple[str, bool, str]] = []


def cenario(nome: str) -> Callable[[Callable[[], None]], Callable[[], None]]:
    """Registra e executa um cenário, guardando OK/FALHA sem parar os demais."""

    def decorador(funcao: Callable[[], None]) -> Callable[[], None]:
        try:
            funcao()
            resultados.append((nome, True, ""))
            print(f"  OK     {nome}")
        except Exception as exc:  # noqa: BLE001 — o verify relata a falha e segue para o próximo
            resultados.append((nome, False, str(exc)))
            print(f"  FALHA  {nome}: {exc}")
            traceback.print_exc(limit=1)
        return funcao

    return decorador


def git(*args: str, cwd: Path = RAIZ, entrada: str | None = None) -> subprocess.CompletedProcess:
    """Roda git e devolve o processo (sem levantar no código de saída)."""
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", input=entrada
    )


def links_do_arquivo(caminho: Path) -> list[tuple[int, str]]:
    """Devolve (linha, alvo) dos links relativos fora de bloco e de trecho de código."""
    achados, na_cerca = [], False
    for numero, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        if _CERCA.match(linha):
            na_cerca = not na_cerca
            continue
        if na_cerca:
            continue
        sem_codigo = re.sub(r"`[^`]*`", "", linha)
        for alvo in _LINK.findall(sem_codigo):
            if re.match(r"^(https?:|mailto:|#|obsidian:)", alvo):
                continue
            achados.append((numero, alvo))
    return achados


@cenario("1. Todo link relativo de docs/ abre")
def _links() -> None:
    quebrados = []
    for md in DOCS.rglob("*.md"):
        rel = md.relative_to(DOCS).as_posix()
        if rel.startswith(SEM_CONFERIR_LINK) or rel.startswith(".obsidian"):
            continue
        for numero, alvo in links_do_arquivo(md):
            destino = (md.parent / unquote(alvo.split("#")[0])).resolve()
            if not destino.exists():
                quebrados.append(f"docs/{rel}:{numero} → {alvo}")
    assert not quebrados, f"{len(quebrados)} link(s) quebrado(s): " + "; ".join(quebrados[:8])


@cenario("2. Movidos no lugar novo; nenhum arquivo vivo cita o caminho velho")
def _movidos() -> None:
    for nome, pasta in MOVIDOS.items():
        assert (DOCS / pasta / nome).exists(), f"falta docs/{pasta}/{nome}"
        assert not (DOCS / nome).exists(), f"docs/{nome} ainda existe"
    velhos = "|".join(re.escape(n) for n in MOVIDOS)
    saida = git("grep", "-n", "-E", rf"(^|[^/A-Za-z_-])docs/({velhos})", "--", ".").stdout
    vivos = [ln for ln in saida.splitlines() if not ln.startswith(HISTORICOS)]
    assert not vivos, f"{len(vivos)} citação(ões) velha(s): " + "; ".join(vivos[:5])


@cenario("3. docs/04 §1–§6 inteiros nas notas e o 04 aponta para elas")
def _regras() -> None:
    antes = git("show", f"{BASE_ANTES}:docs/04_GUIA_DE_DOMINIOS.md").stdout.splitlines()
    inicio = {n: i for i, ln in enumerate(antes) for n in range(1, 8) if ln.startswith(f"## {n}. ")}
    original = {ln for ln in antes[inicio[1] : inicio[7]] if ln.strip() not in ("", "---")}
    notas = "\n".join(
        (DOCS / "regras-de-negocio" / a).read_text(encoding="utf-8") for a in REGRAS.values()
    )
    linhas_notas = set(notas.splitlines())
    # Linhas da tabela do §6 que features posteriores à base reescreveram na `main` (317c e 363); o
    # lote de 01/12 levou a versão nova para a nota. A linha nova tem de existir no lugar da antiga.
    # A 389 (lote de 18/12) reescreveu a de Impressões 3D direto na nota do domínio.
    reescritas = {
        "| **Contratos da ClickSign** (feature 317) |": "| **Contratos da ClickSign** (feature 317) |",
        "| **Impressões 3D** |": "| **Impressões 3D** |",
        "| **RH** | `app/rh/routes.py`": "| **RH: jornada, ponto, ausência e férias** (feature 363) |",
    }
    for nova in reescritas.values():
        assert any(ln.startswith(nova) for ln in linhas_notas), f"linha reescrita sem versão nova: {nova}"
    faltam = [
        ln
        for ln in original
        if ln not in linhas_notas
        and "§2, Estorno" not in ln
        and not ln.startswith(tuple(reescritas))
    ]
    assert not faltam, f"{len(faltam)} linha(s) do 04 sumiram: {faltam[:2]}"
    doc04 = (DOCS / "04_GUIA_DE_DOMINIOS.md").read_text(encoding="utf-8")
    for n, arquivo in REGRAS.items():
        assert f"](regras-de-negocio/{arquivo})" in doc04, f"04 §{n} sem link para {arquivo}"
        nota = (DOCS / "regras-de-negocio" / arquivo).read_text(encoding="utf-8")
        assert re.search(rf"^## {n}\. ", nota, re.M), f"{arquivo} sem o título '## {n}.'"
    for n in (0, 7, 8, 9):
        assert re.search(rf"^## {n}\. ", doc04, re.M), f"04 perdeu o §{n}"


@cenario("4. Índice de specs em dia com specs/")
def _indice() -> None:
    proc = subprocess.run(
        [sys.executable, str(RAIZ / "scripts" / "indice_specs.py"), "--conferir"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert proc.returncode == 0, proc.stderr.strip() or "índice velho"
    indice = (DOCS / "specs" / "README.md").read_text(encoding="utf-8")
    pastas = [p.name for p in (RAIZ / "specs").iterdir() if p.is_dir() and p.name[:1].isdigit()]
    faltam = [p for p in pastas if f"[`{p}`]" not in indice]
    assert not faltam, f"fora do índice: {faltam[:5]}"


@cenario("5. Decisões com Contexto/Decisão/Consequências e no índice")
def _decisoes() -> None:
    pasta = DOCS / "decisoes"
    indice = (pasta / "README.md").read_text(encoding="utf-8")
    notas = [p for p in pasta.glob("*.md") if p.name not in DECISOES_ANTIGAS]
    assert len(notas) >= 12, f"só {len(notas)} nota(s) de decisão"
    for nota in notas:
        assert re.match(r"\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$", nota.name), (
            f"nome fora do padrão: {nota.name}"
        )
        texto = nota.read_text(encoding="utf-8")
        for secao in ("## Contexto", "## Decisão", "## Consequências"):
            assert secao in texto, f"{nota.name} sem '{secao}'"
        assert f"]({nota.name})" in indice, f"{nota.name} fora do decisoes/README.md"
    for antiga in DECISOES_ANTIGAS - {"README.md"}:
        assert f"]({antiga})" in indice, f"{antiga} fora do decisoes/README.md"


@cenario("6. 00-inicio.md chega a tudo")
def _inicio() -> None:
    texto = (DOCS / "00-inicio.md").read_text(encoding="utf-8")
    alvos = [
        "00_MAPA_DO_SISTEMA.md",
        "01_SISTEMA_E_BANCO.md",
        "02_MAPA_DE_PAGINAS_E_UX.md",
        "03_HISTORICO_MUTACOES.md",
        "04_GUIA_DE_DOMINIOS.md",
        "05_DIVIDA_TECNICA.md",
        "decisoes/README.md",
        "specs/README.md",
        "backlog/README.md",
        "templates/decisao.md",
        "templates/spec.md",
    ] + [f"regras-de-negocio/{a}" for a in REGRAS.values()]
    faltam = [a for a in alvos if f"]({a})" not in texto]
    assert not faltam, f"00-inicio sem link para: {faltam}"


@cenario("7. Templates de decisão e de spec")
def _templates() -> None:
    decisao = (DOCS / "templates" / "decisao.md").read_text(encoding="utf-8")
    for secao in ("## Contexto", "## Decisão", "## Consequências"):
        assert secao in decisao, f"template de decisão sem '{secao}'"
    spec = (DOCS / "templates" / "spec.md").read_text(encoding="utf-8")
    for secao in (
        "**Branch**",
        "**Status**",
        "**Migration**",
        "## O pedido",
        "## O que muda",
        "## Verificação",
        "## Fora de escopo",
    ):
        assert secao in spec, f"template de spec sem '{secao}'"


@cenario("8. CLAUDE.md, docs/00 §10 e constituição apontam para o vault")
def _normas() -> None:
    claude = (RAIZ / "CLAUDE.md").read_text(encoding="utf-8")
    for trecho in ("docs/regras-de-negocio/", "docs/decisoes/", "docs/templates/decisao.md"):
        assert trecho in claude, f"CLAUDE.md sem '{trecho}'"
    mapa = (DOCS / "00_MAPA_DO_SISTEMA.md").read_text(encoding="utf-8")
    secao10 = mapa[mapa.index("## 10. Mapa dos documentos") :]
    for trecho in ("regras-de-negocio/", "decisoes/", "00-inicio.md"):
        assert trecho in secao10, f"docs/00 §10 sem '{trecho}'"
    constituicao = (RAIZ / ".specify" / "memory" / "constitution.md").read_text(encoding="utf-8")
    assert "docs/decisoes/" in constituicao and "docs/regras-de-negocio/" in constituicao
    assert "3.3.0" in constituicao, "constituição sem o bump para 3.3.0"


@cenario("9. .gitignore: segredo e estado do Obsidian fora; exemplo e config do vault dentro")
def _gitignore() -> None:
    fora = [
        ".env",
        ".env.local",
        ".env.production",
        "cert/manto-a1.pfx",
        "chave.pem",
        "x.key",
        "x.p12",
        ".marketing-agent-token.bak",
        ".railway-db-url.copia",
        "docs/.obsidian/workspace.json",
        "docs/.obsidian/appearance.json",
        "docs/.trash/x.md",
    ]
    dentro = [
        ".env.example",
        "docs/.obsidian/app.json",
        "docs/.obsidian/templates.json",
        "docs/.obsidian/core-plugins.json",
        "docs/00-inicio.md",
    ]
    for caminho in fora:
        assert git("check-ignore", "--no-index", "-q", caminho).returncode == 0, (
            f"{caminho} não é ignorado"
        )
    for caminho in dentro:
        assert git("check-ignore", "--no-index", "-q", caminho).returncode == 1, (
            f"{caminho} é ignorado"
        )


@cenario("10. Claude não lê .env, tokens nem .railway-db-url*")
def _deny() -> None:
    config = json.loads((RAIZ / ".claude" / "settings.json").read_text(encoding="utf-8"))
    deny = set(config["permissions"]["deny"])
    for regra in (
        "Read(**/.env)",
        "Read(**/.audit-agent-token*)",
        "Read(**/.marketing-agent-token*)",
        "Read(**/.railway-db-url*)",
    ):
        assert regra in deny, f"falta {regra}"
    assert not any(".local-db-url" in r for r in deny), (
        ".local-db-url não pode ser negado (verifies)"
    )


def _repo_descartavel() -> Path:
    """Repositório git temporário com o gancho da 359 instalado."""
    pasta = Path(tempfile.mkdtemp(prefix="verify359_"))
    git("init", "-q", cwd=pasta)
    git("config", "user.email", "verify@local", cwd=pasta)
    git("config", "user.name", "verify", cwd=pasta)
    git("config", "core.autocrlf", "false", cwd=pasta)
    (pasta / "scripts" / "hooks").mkdir(parents=True)
    for nome in ("pre-commit", "checar_segredos.py"):
        shutil.copy(RAIZ / "scripts" / "hooks" / nome, pasta / "scripts" / "hooks" / nome)
    shutil.copy(RAIZ / "scripts" / "hooks" / "pre-commit", pasta / ".git" / "hooks" / "pre-commit")
    git("add", "scripts", cwd=pasta)
    assert git("commit", "-q", "-m", "base", cwd=pasta).returncode == 0, "commit base falhou"
    return pasta


def _tenta_commit(pasta: Path, nome: str, conteudo: str) -> bool:
    """Tenta commitar um arquivo; devolve True se o gancho deixou passar."""
    (pasta / nome).write_text(conteudo, encoding="utf-8")
    git("add", "-f", nome, cwd=pasta)
    passou = git("commit", "-q", "-m", nome, cwd=pasta).returncode == 0
    if not passou:
        git("reset", "-q", "HEAD", nome, cwd=pasta)
    return passou


# Os segredos de teste são montados em pedaços: inteiros, este arquivo seria barrado pelo gancho.
_PG = "postgresql://manto:" + "Xk29dLq7Wm" + "@dpg-abc123.oregon-postgres.render.com/manto"
_ANTHROPIC = "sk-ant-" + "api03-" + "Q" * 30
_GITHUB = "gh" + "p_" + "a1B2" * 10
_PRIVADA = "-----BEGIN " + "RSA PRIVATE KEY-----"


@cenario("11. Gancho barra segredo de verdade (DEVE falhar)")
def _gancho_barra() -> None:
    pasta = _repo_descartavel()
    try:
        casos = {
            "remoto.py": f"URL = '{_PG}'",
            "chave.txt": _ANTHROPIC,
            "ci.yml": f"token: {_GITHUB}",
            "id_rsa.txt": _PRIVADA,
            ".env": "SECRET_KEY=abc",
            ".env.production": "SECRET_KEY=abc",
            "manto-a1.pfx": "binario",
            ".marketing-agent-token.bak": "abc",
        }
        passaram = [
            nome for nome, conteudo in casos.items() if _tenta_commit(pasta, nome, conteudo)
        ]
        assert not passaram, f"o gancho deixou passar: {passaram}"
    finally:
        shutil.rmtree(pasta, ignore_errors=True)


@cenario("12. Gancho deixa passar o que não é segredo")
def _gancho_libera() -> None:
    pasta = _repo_descartavel()
    try:
        casos = {
            "limpo.md": "texto comum sobre o Postgres",
            "local.py": "URL = 'postgresql://postgres:postgres123@localhost:5432/manto_local'",
            "exemplo.md": "postgresql://usuario:<senha>@host/banco",
            "variavel.py": "URL = 'postgresql://manto:${DB_PASSWORD}@db/manto'",
            ".env.example": "SECRET_KEY=troque-por-uma-chave",
        }
        barrados = [
            nome for nome, conteudo in casos.items() if not _tenta_commit(pasta, nome, conteudo)
        ]
        assert not barrados, f"o gancho barrou à toa: {barrados}"
    finally:
        shutil.rmtree(pasta, ignore_errors=True)


@cenario("13. novidades.py segue achando o docs/03")
def _novidades() -> None:
    spec = importlib.util.spec_from_file_location("novidades", RAIZ / "scripts" / "novidades.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    entradas = modulo.entradas_do_docs03()
    assert len(entradas) > 100, f"só {len(entradas)} entradas lidas do docs/03"


def main() -> int:
    """Imprime o placar e devolve 0 só com tudo verde."""
    ok = sum(1 for _, passou, _ in resultados if passou)
    print(f"\n{ok}/{len(resultados)} OK")
    for nome, passou, erro in resultados:
        if not passou:
            print(f"  ✗ {nome}: {erro}")
    return 0 if ok == len(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
