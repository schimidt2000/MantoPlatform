"""Gera `docs/specs/README.md`, o índice das pastas de `specs/` para o vault do Obsidian (feature 359).

As specs numeradas continuam na raiz (`specs/NNN-nome/`): é de lá que o Spec Kit lê e escreve,
e o `render.yaml` ignora a pasta no build. Este índice só aponta para elas, com título e data
tirados do próprio `spec.md`, para o vault ter um lugar de onde chegar a qualquer feature.

Uso (na raiz do repositório)::

    PYTHONUTF8=1 python scripts/indice_specs.py             # regrava o índice
    PYTHONUTF8=1 python scripts/indice_specs.py --conferir  # sai com 1 se o índice estiver velho

Rode ao criar uma pasta nova em `specs/` (o `verify_359` confere com `--conferir`).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PASTA_SPECS = RAIZ / "specs"
INDICE = RAIZ / "docs" / "specs" / "README.md"

# Prefixos de título que só repetem o que a coluna "Feature" já diz.
_PREFIXOS_TITULO = re.compile(
    r"^(Feature Specification:\s*|Feature\s+\S+\s+[—-]\s*|\S+\s+[—-]\s+)", re.IGNORECASE
)
_DATA = re.compile(r"\*\*Created\*\*:\s*(\d{4}-\d{2}-\d{2})")

CABECALHO = """# Specs — índice

> **Gerado** por `scripts/indice_specs.py` — não edite à mão; rode o script ao criar uma pasta em
> `specs/`. As specs moram na raiz do repositório (`specs/NNN-nome/`), onde o Spec Kit as lê e
> escreve; os links abaixo saem do vault, então abrem no editor ou no GitHub, não no Obsidian.
> Se a feature já foi entregue, quando e como está no [docs/03](../03_HISTORICO_MUTACOES.md).

## Planos que atravessam várias features

| Plano | Situação |
|---|---|
| [CRM próprio](PLANO_CRM_PROPRIO.md) | fases 325–335 em produção; falta a virada (fase 4) |
| [Remoção do Jinja](PLANO_REMOCAO_JINJA.md) | **pausado** — leia a [parada](../decisoes/PARADA_REMOCAO_JINJA.md) antes |
| [Extração do calendar](PLANO_EXTRACAO_CALENDAR.md) | **pausado** junto com a remoção do Jinja |
| [Backlog de setembro](PLANO_BACKLOG_SETEMBRO.md) | decisões D1–D36; os itens viraram as features 302–326 e o [backlog](../backlog/README.md) |

## Specs numeradas ({total} pastas, da mais nova para a mais antiga)

| Feature | Título | Criada |
|---|---|---|
"""


def _chave(nome: str) -> tuple[int, str]:
    """Ordena pelo número (desc) e, no mesmo número, pelo sufixo (`267`, `267b`, `267c`)."""
    numero = re.match(r"\d+", nome)
    return (int(numero.group(0)) if numero else 0, nome)


def _linha(pasta: Path) -> str:
    """Monta a linha da tabela de uma pasta de spec."""
    spec = pasta / "spec.md"
    if not spec.exists():
        return f"| [`{pasta.name}`](../../specs/{pasta.name}/) | (pasta sem `spec.md`) | — |"
    texto = spec.read_text(encoding="utf-8", errors="replace")
    titulo = next((ln[2:] for ln in texto.splitlines() if ln.startswith("# ")), pasta.name)
    titulo = _PREFIXOS_TITULO.sub("", titulo.strip()).replace("|", "/") or pasta.name
    data = _DATA.search(texto[:2000])
    criada = data.group(1) if data else "—"
    return f"| [`{pasta.name}`](../../specs/{pasta.name}/spec.md) | {titulo} | {criada} |"


def gerar() -> str:
    """Devolve o conteúdo completo do índice."""
    pastas = [p for p in PASTA_SPECS.iterdir() if p.is_dir() and re.match(r"\d", p.name)]
    pastas.sort(key=lambda p: _chave(p.name), reverse=True)
    linhas = [_linha(p) for p in pastas]
    return CABECALHO.format(total=len(pastas)) + "\n".join(linhas) + "\n"


def main(argv: list[str] | None = None) -> int:
    """Regrava o índice ou, com `--conferir`, só diz se ele está em dia."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--conferir", action="store_true", help="não grava; sai com 1 se velho")
    args = parser.parse_args(argv)
    novo = gerar()
    atual = INDICE.read_text(encoding="utf-8") if INDICE.exists() else ""
    if args.conferir:
        if atual.replace("\r\n", "\n") != novo:
            print("docs/specs/README.md está velho: rode scripts/indice_specs.py", file=sys.stderr)
            return 1
        return 0
    INDICE.write_text(novo, encoding="utf-8", newline="\n")
    print(f"docs/specs/README.md: {novo.count(chr(10) + '| [`')} specs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
