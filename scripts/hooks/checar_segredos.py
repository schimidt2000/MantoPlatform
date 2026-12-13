"""Barra o commit que leva segredo para o git (feature 359).

Chamado pelo gancho `scripts/hooks/pre-commit`. Olha só o que está no stage:

* **nome de arquivo** da lista de segredos — o `.gitignore` já esconde esses arquivos, mas um
  `git add -f` distraído passa por cima dele; aqui não passa;
* **linha nova** com cara de senha ou token (URL de Postgres com senha, chaves de API conhecidas,
  chave privada).

Sai com 1 e diz arquivo:linha quando acha algo; sai com 0 em silêncio quando não acha. Falso
positivo se corrige ajustando o padrão aqui, nunca com `git commit --no-verify`.
"""

from __future__ import annotations

import fnmatch
import re
import subprocess
import sys
from pathlib import PurePosixPath

# Nomes que nunca entram num commit (comparados com o nome do arquivo, sem a pasta).
NOMES_PROIBIDOS: tuple[str, ...] = (
    ".env",
    ".env.*",
    "*.env",
    "*.pfx",
    "*.p12",
    "*.pem",
    "*.key",
    "*.dump",
    "*.sql.gz",
    ".railway-db-url*",
    ".local-db-url*",
    ".audit-agent-token*",
    ".marketing-agent-token*",
    "token.json",
    "credentials.json",
    "client_secret*.json",
    "kommo_export_*.csv",
    # Aplicativo de celular (feature 386): chave de envio do Android, chave da Apple, perfil de
    # assinatura, configuração do Firebase (traz chave do Google) e o pacote compilado.
    "*.jks",
    "*.keystore",
    "*.p8",
    "*.mobileprovision",
    "keystore.properties",
    "local.properties",
    "google-services.json",
    "GoogleService-Info.plist",
    "*.apk",
    "*.aab",
    "*.ipa",
)
NOMES_LIBERADOS: tuple[str, ...] = (".env.example",)

# A senha de exemplo (`<senha>`, `${DB_PASSWORD}`, `...`) e o banco local não são segredo.
_SENHA_REAL = r"(?![<${*.])[^\s@'\"]{6,}"
_HOST_LOCAL = r"(?!localhost|127\.0\.0\.1|\[::1\])"
PADROES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "URL de Postgres com senha",
        re.compile(rf"postgres(?:ql)?(?:\+\w+)?://[^\s:/@]+:{_SENHA_REAL}@{_HOST_LOCAL}"),
    ),
    ("chave da Anthropic", re.compile(r"sk-ant-[A-Za-z0-9_-]{20,}")),
    ("chave do Google", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("token do GitHub", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}")),
    ("token da Meta", re.compile(r"\bEAA[A-Za-z0-9]{60,}")),
    ("chave de acesso AWS/R2", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("chave privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("chave secreta de pagamento", re.compile(r"\bsk_live_[A-Za-z0-9]{16,}")),
)

# Este próprio verificador traz os padrões no texto; lockfile traz hash que imita token.
CAMINHOS_ISENTOS: tuple[str, ...] = ("scripts/hooks/",)
NOMES_ISENTOS: tuple[str, ...] = ("package-lock.json", "*.lock")


def _git(*args: str) -> str:
    """Roda um comando git e devolve a saída em texto (UTF-8 tolerante)."""
    saida = subprocess.run(["git", *args], capture_output=True, check=True)
    return saida.stdout.decode("utf-8", errors="replace")


def _casa(nome: str, padroes: tuple[str, ...]) -> bool:
    """Diz se o nome de arquivo casa com algum padrão glob da lista."""
    return any(fnmatch.fnmatch(nome, padrao) for padrao in padroes)


def _isento(caminho: str) -> bool:
    """Arquivo cujo conteúdo não se confere (o verificador e os lockfiles)."""
    nome = PurePosixPath(caminho).name
    return caminho.startswith(CAMINHOS_ISENTOS) or _casa(nome, NOMES_ISENTOS)


def arquivos_proibidos(caminhos: list[str]) -> list[str]:
    """Devolve os caminhos do stage cujo nome está na lista de segredos."""
    achados = []
    for caminho in caminhos:
        nome = PurePosixPath(caminho).name
        if _casa(nome, NOMES_PROIBIDOS) and not _casa(nome, NOMES_LIBERADOS):
            achados.append(caminho)
    return achados


def linhas_adicionadas(diff: str) -> list[tuple[str, int, str]]:
    """Lê um `git diff -U0` e devolve (arquivo, número da linha, texto) de cada linha nova."""
    linhas: list[tuple[str, int, str]] = []
    arquivo, numero = "", 0
    for bruta in diff.splitlines():
        if bruta.startswith("+++ "):
            arquivo = bruta[6:] if bruta.startswith("+++ b/") else ""
        elif bruta.startswith("@@"):
            inicio = re.search(r"\+(\d+)", bruta)
            numero = int(inicio.group(1)) if inicio else 0
        elif bruta.startswith("+") and arquivo:
            linhas.append((arquivo, numero, bruta[1:]))
            numero += 1
    return linhas


def segredos_no_texto(linhas: list[tuple[str, int, str]]) -> list[str]:
    """Aplica os padrões às linhas novas e descreve cada achado com o trecho mascarado."""
    achados = []
    for arquivo, numero, texto in linhas:
        if _isento(arquivo):
            continue
        for rotulo, padrao in PADROES:
            casou = padrao.search(texto)
            if casou:
                trecho = casou.group(0)[:8] + "…"
                achados.append(f"{arquivo}:{numero} — {rotulo} ({trecho})")
    return achados


def main() -> int:
    """Confere o stage e devolve o código de saída do gancho."""
    caminhos = _git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split("\0")
    caminhos = [c for c in caminhos if c]
    diff = _git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff", "--diff-filter=ACMR")
    achados = [f"{c} — arquivo de segredo" for c in arquivos_proibidos(caminhos)]
    achados += segredos_no_texto(linhas_adicionadas(diff))
    if not achados:
        return 0
    print("[pre-commit] Commit barrado: parece segredo indo para o git.", file=sys.stderr)
    for achado in achados:
        print(f"[pre-commit]   {achado}", file=sys.stderr)
    print(
        "[pre-commit] Tire do stage (git restore --staged <arquivo>). Falso positivo: ajuste o "
        "padrão em scripts/hooks/checar_segredos.py — não use --no-verify.",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
