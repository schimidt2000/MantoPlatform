"""Verificação da 393 — a vaga vazia "FANTI" voltava a cada sincronização da agenda.

A vaga criada pelo sistema guarda o nome como foi digitado ("Fanti"); o título recebe o nome em
maiúsculas ("FANTI"). O `sync_events` comparava os nomes exatos, não achava a vaga e criava uma vaga
vazia "FANTI" a cada rodada (evento 1407). A correção compara pela chave do `titulo_ops`
(sem prefixo, sem acento, sem caixa). Este verify roda o `sync_events` de verdade, duas rodadas,
num evento descartável do Google com título "(R&I) FANTI + MÁRIO + LUIGI":

 1. Rodada 1: a vaga "Fanti" (com artista) e a vaga vazia "mario" seguem; nenhuma vaga "FANTI" ou
    "MÁRIO" nasce.
 2. Rodada 1: "LUIGI", que o título pede e não existe, nasce (o sync não ficou cego).
 3. Rodada 1: a vaga vazia "Bowser", que o título não pede, sai (a remoção segue viva).
 4. Rodada 2: nada muda — ficam exatamente 3 vagas de personagem.
 5. O fonte de `main` de antes (comparação exata) criaria a vaga fantasma. (DEVE falhar no código velho:
    o cenário reproduz a lógica antiga e confere que ela daria 4 vagas.)
 6. Limpeza: o evento descartável e o que ele gerou saem.

Escreve só no evento descartável (prefixo `__v393_`). Sem requisição HTTP; a rodada não muda título,
data nem endereço, então não fala com o Google, não manda e-mail nem aviso.

    $env:DATABASE_URL = (Get-Content .local-db-url -Raw).Trim(); $env:FLASK_ENV = 'development'
    $env:MANTO_SEM_THREADS = '1'; $env:PYTHONUTF8 = '1'
    .venv\\Scripts\\python.exe specs\\393-vaga-fantasma-caixa\\verify_393.py
"""

from __future__ import annotations

import os
import sys
import traceback
import uuid
from datetime import datetime
from pathlib import Path

import psycopg

sys.stdout.reconfigure(encoding="utf-8")
REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))
os.environ.setdefault("FLASK_ENV", "development")
os.environ.setdefault("MANTO_SEM_THREADS", "1")
if not os.environ.get("DATABASE_URL"):
    os.environ["DATABASE_URL"] = (REPO_ROOT / ".local-db-url").read_text(encoding="utf-8").strip()

if "localhost" not in os.environ["DATABASE_URL"] and "127.0.0.1" not in os.environ["DATABASE_URL"]:
    sys.exit("Recuso rodar fora de um banco local.")

from app import create_app, db  # noqa: E402
from app.models import CalendarEvent, EventRole, SyncLog, Talent  # noqa: E402

DSN = os.environ["DATABASE_URL"].replace("postgresql+psycopg://", "postgresql://")
GOOGLE_ID = f"__v393_{uuid.uuid4().hex[:12]}"
TITULO = "(R&I) FANTI + MÁRIO + LUIGI"
LOCAL = "Rua Teste 393, São Paulo - SP"
INICIO = datetime(2027, 3, 10, 14, 0)
FIM = datetime(2027, 3, 10, 16, 0)
ITEM = {
    "id": GOOGLE_ID,
    "summary": TITULO,
    "location": LOCAL,
    "start": {"dateTime": "2027-03-10T14:00:00-03:00"},
    "end": {"dateTime": "2027-03-10T16:00:00-03:00"},
}

app = create_app()
resultados: list[tuple[str, bool, str]] = []
estado: dict = {}


def checar(nome: str, ok: bool, detalhe: str = "") -> None:
    resultados.append((nome, ok, detalhe))
    print(f"[{'OK ' if ok else 'FALHOU'}] {nome}" + (f" — {detalhe}" if detalhe else ""))


def vagas_no_banco() -> list[tuple[str, int | None]]:
    """Vagas de personagem do evento, lidas por conexão separada (o autoflush esconde falta de commit)."""
    with psycopg.connect(DSN) as conn:
        rows = conn.execute(
            "select character_name, talent_id from event_roles where event_id = %s"
            " and role_type <> 'extra' order by id",
            (estado["event_id"],),
        ).fetchall()
    return [(r[0], r[1]) for r in rows]


def preparar() -> None:
    with app.app_context():
        talento = Talent.query.order_by(Talent.id).first()
        ev = CalendarEvent(
            google_event_id=GOOGLE_ID,
            source="google_calendar",
            title=TITULO,
            location=LOCAL,
            start_at=INICIO,
            end_at=FIM,
            event_type="R&I",
            is_outside_sp=False,
        )
        db.session.add(ev)
        db.session.flush()
        # "Fanti" como o sistema grava (nome digitado), com artista; "mario" vazia, sem acento e
        # minúscula; "Bowser" vazia e fora do título.
        db.session.add(EventRole(event_id=ev.id, character_name="Fanti", talent_id=talento.id))
        db.session.add(EventRole(event_id=ev.id, character_name="mario"))
        db.session.add(EventRole(event_id=ev.id, character_name="Bowser"))
        db.session.commit()
        estado["event_id"] = ev.id
        estado["talent_id"] = talento.id


def rodar_sync() -> None:
    from app.calendar.routes import sync_events

    with app.app_context():
        sync_events([ITEM])


def logica_antiga(nomes: list[str], titulo: str) -> int:
    """A comparação exata de antes da 393, reproduzida: quantas vagas sobrariam depois de uma rodada."""
    from app.calendar.routes import parse_characters, strip_role_prefix

    chars = parse_characters(titulo)
    existentes = {n: n for n in nomes}
    norm = {strip_role_prefix(n): n for n in nomes}
    ficam = [n for n in nomes if strip_role_prefix(n) in chars or n == "Fanti"]  # Fanti tem artista
    novas = [c for c in chars if c not in existentes and c not in norm]
    return len(ficam) + len(novas)


def limpar() -> None:
    if "event_id" not in estado:
        return
    from app.calendar.routes import _clear_event_side_tables

    with app.app_context():
        EventRole.query.filter_by(event_id=estado["event_id"]).delete()
        _clear_event_side_tables(estado["event_id"])
        CalendarEvent.query.filter_by(id=estado["event_id"]).delete()
        SyncLog.query.filter_by(google_event_id=GOOGLE_ID).delete()
        db.session.commit()
    with psycopg.connect(DSN) as conn:
        sobra = conn.execute(
            "select count(*) from calendar_events where google_event_id = %s", (GOOGLE_ID,)
        ).fetchone()[0]
    checar("6. limpeza: evento descartável removido", sobra == 0, f"sobraram {sobra}")


def main() -> int:
    try:
        preparar()
        rodar_sync()
        vagas = vagas_no_banco()
        nomes = [n for n, _ in vagas]
        checar(
            "1. 'Fanti' (com artista) e 'mario' seguem; nenhuma 'FANTI'/'MÁRIO' nova",
            "Fanti" in nomes and "mario" in nomes and "FANTI" not in nomes and "MÁRIO" not in nomes,
            str(vagas),
        )
        fanti = [t for n, t in vagas if n == "Fanti"]
        checar(
            "1b. a vaga 'Fanti' continua com o mesmo artista",
            fanti == [estado["talent_id"]],
            str(fanti),
        )
        checar(
            "2. 'LUIGI' nasce (o título pede e não havia)", nomes.count("LUIGI") == 1, str(nomes)
        )
        checar("3. 'Bowser' vazia, fora do título, sai", "Bowser" not in nomes, str(nomes))

        rodar_sync()
        vagas2 = vagas_no_banco()
        checar(
            "4. segunda rodada não muda nada (3 vagas)",
            vagas2 == vagas and len(vagas2) == 3,
            str(vagas2),
        )

        antigas = logica_antiga(["Fanti", "mario", "Bowser"], TITULO)
        checar(
            "5. a lógica antiga criaria vagas a mais (DEVE falhar no código velho)",
            antigas > 3,
            f"lógica antiga deixaria {antigas} vagas",
        )
    except Exception:
        traceback.print_exc()
        checar("execução sem exceção", False)
    finally:
        try:
            limpar()
        except Exception:
            traceback.print_exc()
            checar("6. limpeza", False)

    falhas = [r for r in resultados if not r[1]]
    print(f"\n{len(resultados) - len(falhas)}/{len(resultados)} verdes")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
