"""verify_366 — a ficha de figurino não corta a coluna M em nenhuma configuração de margem.

Renderiza `figurino_print.html` com fichas sintéticas (nenhuma escrita no banco), imprime em PDF
com o Chrome headless, rasteriza com PyMuPDF e mede a distância entre o primeiro traço da ficha e
a borda do papel A4.

Cenários:
  1. ficha normal (6 peças)            → borda esquerda e direita >= 11 mm
  2. ficha compacta (20 peças, nome de peça sem espaço e enorme) → idem, e uma folha só por ficha
  3. DEVE FALHAR: template antigo (origin/main) com o @page forçado a 0, que é o que o navegador
     faz com "Margens: Nenhuma" → a tabela encosta na borda (< 3 mm). Prova que a medida enxerga
     o defeito que a foto da equipe mostrou.

Rodar (PowerShell, na raiz da worktree):
  $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development';
  $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'; python specs/366-ficha-figurino-margem-segura/verify_366.py
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import fitz  # PyMuPDF

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from app import create_app  # noqa: E402

CHROME_CANDIDATOS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]
DPI = 150
MM_POR_PX = 25.4 / DPI
MARGEM_MIN_MM = 11.0

falhas: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("  OK   " if cond else "  FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def chrome() -> str:
    for c in CHROME_CANDIDATOS:
        if os.path.exists(c):
            return c
    raise SystemExit("Chrome/Edge não encontrado")


def ficha(nome: str, pecas: list[tuple[int, str]]) -> dict:
    sheet = SimpleNamespace(character_name=nome, photo_url=None)
    pieces = [SimpleNamespace(qty=q, name=n) for q, n in pecas]
    return {"sheet": sheet, "pieces": pieces, "role": None, "talent": None}


def renderizar(app, template_src: str | None, items: list[dict]) -> str:
    # Direto pelo jinja_env: os context processors do app consultam o banco (SiteSetting),
    # que a ficha não usa — assim o verify não depende do manto_local estar migrado.
    with app.test_request_context("/"):
        env = app.jinja_env
        tpl = (
            env.get_template("figurino_print.html")
            if template_src is None
            else env.from_string(template_src)
        )
        return tpl.render(items=items, event=None, title="v366")


def imprimir(html: str, pasta: Path, nome: str) -> Path:
    html_path = pasta / f"{nome}.html"
    pdf_path = pasta / f"{nome}.pdf"
    html_path.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            chrome(),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=60,
    )
    return pdf_path


def margens_mm(pdf_path: Path) -> list[tuple[float, float]]:
    """(esquerda, direita) em mm do primeiro/último pixel escuro de cada página."""
    out = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            pix = page.get_pixmap(dpi=DPI, colorspace=fitz.csGRAY)
            w, h, s = pix.width, pix.height, pix.samples
            esq, dir_ = w, -1
            for y in range(h):
                linha = s[y * w : (y + 1) * w]
                for x in range(w):
                    if linha[x] < 200:
                        esq = min(esq, x)
                        break
                for x in range(w - 1, -1, -1):
                    if linha[x] < 200:
                        dir_ = max(dir_, x)
                        break
            out.append((esq * MM_POR_PX, (w - 1 - dir_) * MM_POR_PX))
    return out


def main() -> None:
    app = create_app()
    normal = ficha(
        "Astronauta Teste",
        [
            (1, "Macacão Preto com Figuras Geométricas"),
            (1, "Malha Preta"),
            (1, "Chapéu Preto"),
            (1, "Par de Luvas"),
            (1, "Par de Botas"),
            (1, "Acessório de Bola com LED"),
        ],
    )
    compacta = ficha(
        "Personagem com muitas peças",
        [(1, "X" * 160)] + [(2, f"Peça número {i} com descrição comprida") for i in range(19)],
    )

    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)

        print("1–2. template novo, fichas normal e compacta")
        html = renderizar(app, None, [normal, compacta])
        check(
            "margin: 0; }" in html and "padding: 12mm 16mm !important" in html,
            "margem de segurança está no padding da ficha e o @page zerado",
        )
        paginas = margens_mm(imprimir(html, pasta, "novo"))
        check(len(paginas) == 2, f"2 fichas = 2 folhas (saiu {len(paginas)})")
        for i, (e, d) in enumerate(paginas, 1):
            check(e >= MARGEM_MIN_MM, f"folha {i}: borda esquerda {e:.1f} mm >= {MARGEM_MIN_MM}")
            check(d >= MARGEM_MIN_MM, f"folha {i}: borda direita {d:.1f} mm >= {MARGEM_MIN_MM}")

        print("3. DEVE FALHAR: template antigo com 'Margens: Nenhuma'")
        antigo = subprocess.run(
            ["git", "show", "origin/main:app/templates/figurino_print.html"],
            cwd=RAIZ,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        ).stdout
        antigo_sem_margem = re.sub(
            r"@page\s*\{[^}]*\}", "@page { size: A4 portrait; margin: 0; }", antigo, count=1
        )
        if "margin: 0; }" in antigo and "padding: 12mm 16mm" in antigo:
            print("  (origin/main já tem a 366 — cenário de controle não se aplica)")
        else:
            e, _ = margens_mm(
                imprimir(renderizar(app, antigo_sem_margem, [normal]), pasta, "antigo")
            )[0]
            check(e < 3.0, f"antigo encosta na borda: esquerda {e:.1f} mm < 3 (o defeito existe)")

    print()
    if falhas:
        print(f"FALHOU: {len(falhas)}")
        sys.exit(1)
    print("verify_366: tudo OK")


if __name__ == "__main__":
    main()
