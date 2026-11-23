"""Consulta SOMENTE LEITURA ao espelho `manto_local` — o atalho que os planos de `docs/backlog/` citam.

Uso (da raiz do repositório):
    .venv/Scripts/python.exe docs/backlog/ferramentas/sql_ro.py "SELECT ..."

A transação é aberta READ ONLY: INSERT/UPDATE/DELETE/DDL falham no próprio Postgres. Não chama
`create_app()`, então não sobem as threads de fundo nem há risco de escrever no Google Agenda ou
mandar e-mail a partir do espelho (que traz token e credenciais reais). Imprime no máximo 200
linhas. Para repetir uma contagem em PRODUÇÃO, rode a mesma consulta pelo Shell do Render, também
só leitura.
"""

import pathlib
import sys

import psycopg

RAIZ = pathlib.Path(__file__).resolve().parents[3]
URL_FILE = RAIZ / ".local-db-url"


def main() -> None:
    url = (
        URL_FILE.read_text(encoding="utf-8")
        .strip()
        .replace("postgresql+psycopg://", "postgresql://")
    )
    query = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    if not query.strip():
        sys.exit("consulta vazia")

    with psycopg.connect(url, autocommit=False) as conn:
        conn.read_only = True
        with conn.cursor() as cur:
            cur.execute("SET default_transaction_read_only = on")
            cur.execute(query)
            if cur.description:
                print(" | ".join(d.name for d in cur.description))
                rows = cur.fetchmany(200)
                for row in rows:
                    print(" | ".join("" if v is None else str(v) for v in row))
                extra = " (cortado em 200)" if len(rows) == 200 else ""
                print(f"-- {len(rows)} linha(s){extra}")
            else:
                print(f"-- sem resultado (rowcount={cur.rowcount})")
        conn.rollback()


if __name__ == "__main__":
    main()
