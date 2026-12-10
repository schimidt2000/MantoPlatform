#!/usr/bin/env bash
# Recria o espelho descartável manto_365b (cópia do manto_380) e roda o verify_365b.
# Uso, da raiz da worktree: bash specs/365b-fotos-conferidas/ensaio.sh <caminho do .local-db-url> <python do .venv>
set -u
BASE=$(tr -d '\r\n' < "$1")
PY="$2"
PG=$(echo "$BASE" | sed 's#+psycopg##; s#/manto_local#/postgres#')
"$PY" -c "
import sys, psycopg
c = psycopg.connect(sys.argv[1], autocommit=True)
c.execute('DROP DATABASE IF EXISTS manto_365b')
c.execute('CREATE DATABASE manto_365b TEMPLATE manto_380')
" "$PG" || exit 1
export DATABASE_URL=$(echo "$BASE" | sed 's#/manto_local#/manto_365b#')
export FLASK_ENV=development MANTO_SEM_THREADS=1 PYTHONUTF8=1
"$PY" specs/365b-fotos-conferidas/verify_365b.py 2>&1 | grep -v "WARNING in\|INFO in" | tail -16
